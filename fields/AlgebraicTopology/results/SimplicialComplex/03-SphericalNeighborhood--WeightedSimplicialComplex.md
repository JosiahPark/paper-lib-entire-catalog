# Simplicial Complex — SphericalNeighborhood – WeightedSimplicialComplex

Area `PaperLib.AlgebraicTopology.SimplicialComplex` of DeepMind's PaperLib: 228 modules, 8,008 public theorems, 2,463 definitions. This file is part 3 of 3 (44 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `SphericalNeighborhood/Basic` | 24 | Combinatorial Spheres, Balls, Metric Spheres, and Collapsibility |
| `SphericalNeighborhood/CohomDimGluing` | 15 | Cohomological Dimension Gluing and Spherical Neighborhood Witnesses |
| `SphericalNeighborhood/Homotopy` | 0 | Homotopy Equivalence Between Metric and Combinatorial Spheres |
| `StackedSphere/Basic` | 80 | Stacked Balls, Stacked Spheres, Dual Graphs, and Linear Stackings |
| `StackedSphere/DualTree` | 50 | Dual Trees, Support Convexity, Tree-Growing Reorderings, and Leaf Apices |
| `StackedSphere/FacetHypergraph` | 82 | Facet Hypergraphs, Simplicial Transversals, and Facet Deletion |
| `StackedSphere/Linear` | 30 | Linear Stackings: Path Duality, Reversal, Slicing, and Boundary Splits |
| `StackedSpherePseudomanifold` | 41 | Stacked Spheres, Simplicial Pseudomanifold Circuits, and Cycle Decomposition |
| `StrongCollapse` | 47 | Strong Collapses and One-Dimensional Trees |
| `SubcomplexCount` | 67 | Ordered and Unordered Subcomplex Copy Counts |
| `SubcomplexNerve` | 19 | Active Subcomplexes, Subcomplex Nerve Theorems, and One-Dimensional Betti Formulas |
| `SubdivisionChainMap` | 51 | Natural Barycentric Subdivision Chain Map |
| `SubdivisionCollapse` | 34 | Cone Collapses and Kozlov's Subdivision Collapse Theorem |
| `SubdivisionPseudomanifold` | 7 | Barycentric Subdivision of Combinatorial Pseudomanifolds |
| `SurfaceTriangulation/Barnette` | 4 | Barnette's Classification of Irreducible $\mathbb{RP}^2$ Triangulations |
| `SurfaceTriangulation/Basic` | 79 | Combinatorial Surface Triangulations and Vertex Links |
| `SurfaceTriangulation/Cables` | 58 | Nonfacial Triangles, Boundary Edges, Combinatorial Rods, Cables, and Pylonic Vertices |
| `SurfaceTriangulation/CornerSplit` | 11 | Corner Splitting on Closed Surface Triangulations |
| `SurfaceTriangulation/CutDisk` | 65 | Pinched Cut-Disk Spheres for Irreducible $\chi = 1$ Surface Triangulations |
| `SurfaceTriangulation/CycleCut` | 12 | Cutting Closed Surface Triangulations Along Nonfacial Triangles |
| `SurfaceTriangulation/EdgeShrink` | 42 | Edge Shrinking on Surface Triangulations |
| `SurfaceTriangulation/Generation` | 11 | Finite Generation of Closed Surface Triangulations by Corner Splitting |
| `SurfaceTriangulation/LinkCycle` | 23 | Cyclic Enumeration of Link Cycles and `ofTriangles` Link Helpers |
| `SurfaceTriangulation/Models` | 20 | Standard Combinatorial Surface Triangulation Models and Separation Witnesses |
| `SurfaceTriangulation/Orientability` | 21 | Order-Free Combinatorial Orientability, Surface Types, and the Euler Bound |
| `SurfaceTriangulation/Patch` | 36 | Patch Restoration and Patch Removal on Surface Triangulations |
| `SurfaceTriangulation/Pylonic` | 6 | Pylonic Patch Structure on Surface Triangulations |
| `SurfaceTriangulation/ShrinkReconstruction` | 6 | Edge-Shrink Reconstruction, Corner-Split Invariance, and Cable Propagation |
| `SurfaceTriangulation/Shrinkability` | 7 | Shrinkability and Combinatorial Cables on Surface Triangulations |
| `SurfaceTriangulation/SplitCore` | 45 | Vertex-Splitting Core and Link Surgery on Surface Triangulations |
| `SurfaceTriangulation/SteinitzSphere` | 9 | Steinitz–Barnette Uniqueness on $S^2$ and Closed-Triangulation Rigidity |
| `SurfaceTriangulation/TruncatedSplit` | 13 | Truncated Corner Splitting on Surface Triangulations |
| `SuspensionHomology` | 4 | Simplicial Suspension and the Simplicial Suspension Isomorphism |
| `TopologicalRadon` | 19 | Closed Face Subspaces and the Bajmóczy–Bárány Topological Radon Theorem |
| `TriangulatedManifold/CombinatorialBoundary` | 26 | Combinatorial Boundaries, Stellar Euler Invariance, and Closed Manifold Boundaries |
| `TriangulatedManifold/LinkHomology` | 30 | Face-Link Homology and Combinatorial Link Euler Characteristics of Triangulated Manifolds |
| `TriangulatedManifold/ManifoldSemiEulerian` | 9 | Semi-Eulerian Structure and Boundary Reciprocity for Triangulated and Combinatorial Manifolds |
| `TriangulatedManifold/SemiEulerian` | 32 | Semi-Eulerian Simplicial Complexes and Dehn–Sommerville Reciprocity |
| `TripleExactSequence` | 13 | Short Exact and Long Exact Sequences of a Simplicial Triple |
| `UpLaplacian` | 23 | Simplicial Up-Laplacians and Second Spectral Moments |
| `VertexDecomposable` | 47 | Vertex-Decomposable Simplicial Complexes, Shedding Vertices, and Shellability |
| `VertexDecomposableJoin` | 8 | Stability of Vertex Decomposability under Links and Joins |
| `Wedge` | 74 | Simplicial Wedges, Seed Complexes, and Minimal Non-Face Color Sequences |
| `WeightedSimplicialComplex` | 108 | Weighted Simplicial Complexes, Group Actions, and Tree Complexes |

### Combinatorial Spheres, Balls, Metric Spheres, and Collapsibility

`PaperLib.AlgebraicTopology.SimplicialComplex.SphericalNeighborhood.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/SphericalNeighborhood/Basic.lean) · 24 public theorems · 10 definitions · 535 lines

Defines geometric realizations of simplicial precomplexes, the combinatorial `1`-sphere `Ŝ(σ, K)`, the combinatorial `1`-ball `B̂(σ, K)`, and the metric `1/2`-sphere `S(σ, K)` centered at a face `σ` of an abstract simplicial complex `K`. Under Gromov's flag-no-square condition (`AbstractSimplicialComplex.IsFlagNoSquare`), proves the join description of `Ŝ(σ, K)`, the simplicial collapse of `B̂(σ, K)` onto `simplex σ`, and the contractibility of `|B̂(σ, K)|`.

**Main declarations**

- `PreAbstractSimplicialComplex.Realization`, `PreAbstractSimplicialComplex.inclusion`, `PreAbstractSimplicialComplex.Realization.homeomorphSubtype`, `PreAbstractSimplicialComplex.Realization.homeomorphAbstract`: subspace realizations of simplicial precomplexes and canonical homeomorphisms.
- `AbstractSimplicialComplex.combSphereVertices`, `AbstractSimplicialComplex.combSphere`, `AbstractSimplicialComplex.combBall`, `AbstractSimplicialComplex.metricSphere`: the combinatorial `1`-sphere `Ŝ(σ, K)`, combinatorial `1`-ball `B̂(σ, K)`, and metric `1/2`-sphere `S(σ, K)`.
- `AbstractSimplicialComplex.describe_combSphere`, `AbstractSimplicialComplex.combSphere_le_combBall`, `AbstractSimplicialComplex.mem_combBall_iff_subset_union`: join description of `Ŝ(σ, K)` and full-subcomplex characterization of `B̂(σ, K)` under `IsFlagNoSquare`.
- `AbstractSimplicialComplex.collapsesTo_combBall_simplex`, `AbstractSimplicialComplex.collapsible_combBall`, `AbstractSimplicialComplex.exists_strong_deformation_retraction_combBall`, `AbstractSimplicialComplex.contractibleSpace_combBall_realization`, `AbstractSimplicialComplex.contractibleSpace_combBall_realization_of_finite`: simplicial collapse, collapsibility, strong deformation retraction, and contractibility of `|B̂(σ, K)|`.

**Literature-linked results**

- *theorem, close match* — Under Gromov's flag-no-square condition, the combinatorial 1-ball around a simplex σ collapses simplicially onto σ (hence has contractible realization) and its combinatorial 1-sphere admits an explicit join description. (6 declarations; Gromov 1987; Januszkiewicz & Świątkowski 2006; Bridson & Haefliger 1999)

**Sources**: [Gromov 1987](https://doi.org/10.1007/978-1-4613-9586-7_3), *Hyperbolic Groups*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Januszkiewicz & Świątkowski 2006](https://doi.org/10.1007/s10240-006-0038-5), *Simplicial nonpositive curvature*; [Davis 2008](https://zbmath.org/1142.20020), *The geometry and topology of Coxeter groups*


### Cohomological Dimension Gluing and Spherical Neighborhood Witnesses

`PaperLib.AlgebraicTopology.SimplicialComplex.SphericalNeighborhood.CohomDimGluing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/SphericalNeighborhood/CohomDimGluing.lean) · 15 public theorems · 7 definitions · 479 lines

Defines integral singular cohomological dimension bounds `TopCat.HasCohomDimLE` on `TopCat.{u}`, proves homotopy-equivalence and homeomorphism invariance, establishes Mayer–Vietoris open-cover and simplicial cohomological dimension gluing (including `n = 1`), and provides positive and sharpness witnesses for combinatorial spheres, combinatorial balls, and cohomological dimension.

**Main declarations**

- `TopCat.HasCohomDimLE`, `TopCat.hasCohomDimLE_def`, `TopCat.hasCohomDimLE_iff`, `TopCat.hasCohomDimLE_iff_isZero`: integral singular cohomological dimension at most `n`.
- `TopCat.HasCohomDimLE.mono`, `TopCat.HasCohomDimLE.of_homotopyEquiv`, `TopCat.HasCohomDimLE.homotopyEquiv_iff`, `TopCat.HasCohomDimLE.of_homeomorph`, `TopCat.HasCohomDimLE.homeomorph_iff`, `TopCat.hasCohomDimLE_of_contractibleSpace`, `TopCat.hasCohomDimLE_of_isEmpty`: monotonicity, homotopy and homeomorphism invariance, and base bounds for contractible and empty spaces.
- `TopCat.HasCohomDimLE.of_openCover_gluing`: open-cover Mayer–Vietoris cohomological dimension gluing (for all `n ≥ 1`).
- `AbstractSimplicialComplex.hasCohomDimLE_gluing_of_contractible`: simplicial cohomological dimension gluing via open simplicial neighborhoods.
- `AbstractSimplicialComplex.witness_top_fin_three_combBall`, `AbstractSimplicialComplex.witness_cycleGraph_four_not_describe_combSphere`, `AbstractSimplicialComplex.witness_hasCohomDimLE_punit_and_sphere_one`: positive and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Homotopy invariance and Mayer-Vietoris open-cover/subcomplex gluing bounds for singular cohomological dimension. (4 declarations; Hatcher 2002; Spanier 1981; Davis 2008)

**Sources**: Hatcher 2002, *Algebraic topology*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*; [Davis 2008](https://zbmath.org/1142.20020), *The geometry and topology of Coxeter groups*


### Homotopy Equivalence Between Metric and Combinatorial Spheres

`PaperLib.AlgebraicTopology.SimplicialComplex.SphericalNeighborhood.Homotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/SphericalNeighborhood/Homotopy.lean) · 0 public theorems · 12 definitions · 643 lines

Constructs an explicit homotopy equivalence (`ContinuousMap.HomotopyEquiv`) `K.metricSphere σ ≃ₕ (K.combSphere σ).Realization` for any flag-no-square abstract simplicial complex `K` on a finite vertex type `ι` and any face `σ ∈ K`, via radial projection and barycentric-subdivision slicing.

**Main declarations**

- `AbstractSimplicialComplex.metricSphereHomotopyEquivCombSphere`: homotopy equivalence between the metric `1/2`-sphere `S(σ, K)` and the geometric realization `|Ŝ(σ, K)|` of the combinatorial `1`-sphere under `IsFlagNoSquare` and `[Finite ι]`.

**Literature-linked results**

- *theorem, close match* — Homotopy equivalence between the metric sphere S(σ, K) and the realization |Ŝ(σ, K)| of the combinatorial sphere in a finite flag-no-square simplicial complex. (1 declaration; Bridson & Haefliger 1999; Januszkiewicz & Świątkowski 2006)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Januszkiewicz & Świątkowski 2006](https://doi.org/10.1007/s10240-006-0038-5), *Simplicial nonpositive curvature*; [Gromov 1987](https://doi.org/10.1007/978-1-4613-9586-7_3), *Hyperbolic Groups*


### Stacked Balls, Stacked Spheres, Dual Graphs, and Linear Stackings

`PaperLib.AlgebraicTopology.SimplicialComplex.StackedSphere.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/StackedSphere/Basic.lean) · 80 public theorems · 10 definitions · 1,481 lines

Stacking sequences of dimension $d$, stacked $d$-balls, stacked $d$-spheres, sequence and intrinsic facet dual graphs $G_d(\sigma)$ and $G_d(K)$, and linear stackings on arbitrary ambient vertex types without `[DecidableEq ι]` or finiteness assumptions in the definitions, together with the general boundary-ridge stellar-subdivision transition and the full structure theorem for stacked balls and stacked spheres across all dimensions $d \ge 0$.

**Main declarations**

- **Definitions & APIs**: `IsStackingSeq`, `IsStackedBall`, `IsStackedSphere`, `seqDualGraph`, `facetDualGraph`, `IsLinearStackingSeq`, `IsLinearStackedBall`, `IsLinearStackedSphere` in `PreAbstractSimplicialComplex`, with `_def`, `@[simp, grind =]` `_iff` / `_adj`, `_iff_finset`, and helper-accessor lemmas.
- **Boundary-ridge stellar transition**: `facets_pseudomanifoldBoundary_sup_simplex_insert` and `pseudomanifoldBoundary_sup_simplex_insert` for all $d \in \mathbb{N}$ (including $d = 0$).
- **Stacked-ball structure**: `IsStackingSeq.eq_one_of_zero`, `IsStackingSeq.existsUnique_fresh_apex`, `IsStackingSeq.ncard_vertices_ofFacets`, `IsStackedBall.ncard_vertices`, `IsStackingSeq.isShellingOrder`, `IsStackingSeq.injective`, `IsStackingSeq.facets_ofFacets`, `IsStackingSeq.ncard_facets_ofFacets`, `IsStackingSeq.finite_faces_ofFacets`, `IsStackingSeq.isFinite_ofFacets`, `IsStackingSeq.isPure_ofFacets`, `IsStackingSeq.isShellable_ofFacets`, `IsStackingSeq.collapsesTo_point_ofFacets`, `IsStackingSeq.isPseudomanifold_ofFacets`, and `IsStackedBall.*` equivalents.
- **Stacked-sphere & combinatorial/topological structure**: `IsStackedBall.pseudomanifoldBoundary_sup_simplex_insert`, `IsStackedSphere.isCombinatorialSphere`, `IsStackedSphere.finite_faces`, `IsStackedSphere.isFinite`, `IsStackedSphere.isPure`, `IsStackedSphere.isClosedWeakPseudomanifold`, `IsStackedSphere.isPseudomanifold`, `IsStackedSphere.nonempty_homeomorph_sphere_realization`, `IsStackingSeq.ncard_facets_pseudomanifoldBoundary`, `IsStackingSeq.skeleton_pseudomanifoldBoundary_eq`, `IsStackingSeq.vertices_pseudomanifoldBoundary_eq`, `IsStackingSeq.ncard_vertices_pseudomanifoldBoundary`, `IsStackedSphere.ncard_vertices_zero`.
- **Relabeling invariance**: `ofFacets_image`, `isStackingSeq_image_iff`, `isLinearStackingSeq_image_iff`, `seqDualGraph_image`, `pseudomanifoldBoundary_map`, `facetDualGraphMapIso`, `isStackedBall_map_iff`, `isLinearStackedBall_map_iff`, `isStackedSphere_map_iff`, `isLinearStackedSphere_map_iff`.

**Literature-linked results**

- *theorem, exact match* — Definitions and structure theory of stacked d-balls and stacked d-spheres (boundaries of stacked (d + 1)-balls), including shellability, stellar boundary transitions, and sphere homeomorphism. (6 declarations; Walkup 1970; Kalai 1987; Bagchi & Datta 2013)

**Sources**: [Walkup 1970](https://doi.org/10.1007/bf02392331), *The lower bound conjecture for 3- and 4-manifolds*; [Kalai 1987](https://doi.org/10.1007/bf01405094), *Rigidity and the lower bound theorem 1*; [Bagchi & Datta 2013](https://doi.org/10.1016/j.disc.2013.06.010), *On k-stellated and k-stacked spheres*


### Dual Trees, Support Convexity, Tree-Growing Reorderings, and Leaf Apices

`PaperLib.AlgebraicTopology.SimplicialComplex.StackedSphere.DualTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/StackedSphere/DualTree.lean) · 50 public theorems · 6 definitions · 1,241 lines

Dual-tree structure of stacking sequences and stacked balls, vertex-support connectedness and path-walk intersection convexity, tree-growing permutation invariance, arbitrary root placement via graph distance, and the one-skeleton / leaf--apex bijection for stacked $d$-spheres in dimensions $d \ge 2$, across arbitrary ambient vertex types without `[DecidableEq ι]` or finiteness hypotheses in the statements. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `SimpleGraph.IsTreeGrowing`: predicate asserting that every prefix `{ψ k | k ≤ j}` of a bijection `ψ : Fin m ≃ V` induces a connected subgraph of `G`.
- `PreAbstractSimplicialComplex.IsStackingSeq.seqDualGraphIso`: canonical graph isomorphism `seqDualGraph d σ ≃g (ofFacets σ).facetDualGraph d`.
- `PreAbstractSimplicialComplex.facetSupport`: the set `{i : Fin m | x ∈ σ i}` of facet indices containing `x`.
- `PreAbstractSimplicialComplex.IsStackingSeq.leafApex`: unique apex vertex of a leaf `i` of `seqDualGraph (d + 1) σ`.
- `PreAbstractSimplicialComplex.IsStackingSeq.leafApexEquiv`, `PreAbstractSimplicialComplex.IsStackingSeq.leafApexDegreeEquiv`: leaf--apex bijections onto degree-`(d + 1)` vertices of the boundary `1`-skeleton for `2 ≤ d` and `2 ≤ m`.

**Main results**

- **Tree-growing permutations**: `SimpleGraph.isTreeGrowing_iff_exists_lt_adj`, `SimpleGraph.IsTree.isTreeGrowing_iff_existsUnique_lt_adj`, `SimpleGraph.IsTree.isTreeGrowing_iff_exists_lt_adj`.
- **Dual-graph tree structure**: `PreAbstractSimplicialComplex.IsStackingSeq.existsUnique_parent_of_pos`, `PreAbstractSimplicialComplex.IsStackingSeq.isTree_seqDualGraph`, `PreAbstractSimplicialComplex.IsStackedBall.isTree_facetDualGraph`.
- **Vertex supports and path-walk convexity**: `PreAbstractSimplicialComplex.IsStackingSeq.preconnected_induce_facetSupport`, `PreAbstractSimplicialComplex.IsStackingSeq.connected_induce_facetSupport`, `PreAbstractSimplicialComplex.IsStackingSeq.isTree_induce_facetSupport`, `PreAbstractSimplicialComplex.IsStackingSeq.inter_subset_of_mem_support_path`, `PreAbstractSimplicialComplex.IsStackingSeq.inter_subset_of_mem_support_path_finset`.
- **Tree-growing reorderings and root placement**: `PreAbstractSimplicialComplex.ofFacets_comp_equiv`, `PreAbstractSimplicialComplex.IsStackingSeq.isStackingSeq_comp_of_isTreeGrowing`, `PreAbstractSimplicialComplex.IsStackingSeq.exists_dist_monotone_equiv`, `PreAbstractSimplicialComplex.IsStackingSeq.apply_zero_of_dist_monotone`, `PreAbstractSimplicialComplex.IsStackingSeq.isTreeGrowing_of_dist_monotone`, `PreAbstractSimplicialComplex.IsStackingSeq.isStackingSeq_comp_of_dist_monotone`, `PreAbstractSimplicialComplex.IsStackedBall.exists_stackingSeq_head_eq`, `PreAbstractSimplicialComplex.IsStackedSphere.exists_stackingSeq_head_contains`.
- **One-skeleton and leaf--apex bijection (`2 ≤ d`, in `PreAbstractSimplicialComplex`)**: `IsStackingSeq.oneSkeleton_pseudomanifoldBoundary_eq`, `IsStackingSeq.le_ncard_neighborSet_oneSkeleton`, `IsStackingSeq.ncard_neighborSet_oneSkeleton_eq_iff_facetSupport_eq_singleton`, `IsStackingSeq.le_degree_oneSkeleton`, `IsStackingSeq.degree_oneSkeleton_eq_iff_facetSupport_eq_singleton`.

**Literature-linked results**

- *theorem, close match* — Tree structure of the facet dual graph of a stacked ball (Kalai 1987; Bagchi-Datta 2013), tree-growing shellings from any root facet, and bijection between dual-tree leaves and degree-(d + 1) apices. (4 declarations; Kalai 1987; Bagchi & Datta 2013)

**Sources**: [Kalai 1987](https://doi.org/10.1007/bf01405094), *Rigidity and the lower bound theorem 1*; [Walkup 1970](https://doi.org/10.1007/bf02392331), *The lower bound conjecture for 3- and 4-manifolds*; [Bagchi & Datta 2013](https://doi.org/10.1016/j.disc.2013.06.010), *On k-stellated and k-stacked spheres*


### Facet Hypergraphs, Simplicial Transversals, and Facet Deletion

`PaperLib.AlgebraicTopology.SimplicialComplex.StackedSphere.FacetHypergraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/StackedSphere/FacetHypergraph.lean) · 82 public theorems · 7 definitions · 905 lines

Facet structure, free faces, facet hypergraphs, vertex-transversal numbers, and facet-deletion subcomplexes for `PreAbstractSimplicialComplex`, together with the exact vertex-cover number of the complete `r`-uniform hypergraph $\binom{s}{r}$ on a finite ground set `s`.

**Main declarations**

- `Hypergraph.completeUniformSubset`, `Hypergraph.isUniform_completeUniformSubset`, `Hypergraph.hasNonemptyEdges_completeUniformSubset`, `Hypergraph.vertexCoverNum_completeUniformSubset`: the complete `r`-uniform hypergraph on `s : Set V` and its exact extended vertex-cover number `((s.ncard - r + 1 : ℕ) : ℕ∞)` for finite `s` with `1 ≤ r ≤ s.ncard`.
- `PreAbstractSimplicialComplex.facets`, `PreAbstractSimplicialComplex.IsFreeFace`: the set of inclusion-maximal faces (`PreAbstractSimplicialComplex.IsFacet` from `FaceDeletion`) and faces contained in a unique facet (free faces), without `[DecidableEq ι]` or `[Fintype ι]`.
- `PreAbstractSimplicialComplex.IsPure.isFacet_iff`, `PreAbstractSimplicialComplex.IsPure.facets_eq`, `PreAbstractSimplicialComplex.IsPure.isFreeFace_and_card_eq_iff_isBoundaryRidge`, `PreAbstractSimplicialComplex.facets_pseudomanifoldBoundary`, `PreAbstractSimplicialComplex.IsPure.facets_pseudomanifoldBoundary_eq_freeFaces`, `PreAbstractSimplicialComplex.facets_simplex`, `PreAbstractSimplicialComplex.facets_simplexBoundary`: bridges between facets, codimension-one free faces, boundary ridges, $\partial_d K$, $\Delta(V)$, and $\partial\Delta(V)$.
- `PreAbstractSimplicialComplex.facetHypergraph`, `PreAbstractSimplicialComplex.IsTransversal`, `PreAbstractSimplicialComplex.transversalNum`, `PreAbstractSimplicialComplex.IsFinite.exists_isTransversal_ncard_eq`, `PreAbstractSimplicialComplex.IsFinite.add_transversalNum_le_of_disjoint`: the facet hypergraph on active vertices, simplicial transversals, minimum transversal cardinality, finiteness and optimality characterizations, and vertex-disjoint superadditivity.
- `PreAbstractSimplicialComplex.deleteFacets`, `PreAbstractSimplicialComplex.facets_deleteFacets`, `PreAbstractSimplicialComplex.edgeSet_facetHypergraph_deleteFacets`, `PreAbstractSimplicialComplex.transversalNum_deleteFacets_eq_vertexCoverNum_deleteEdges`: the facet-deletion subcomplex $K - F$, unconditional facet-set identity `(K.deleteFacets F).facets = K.facets \ F`, bridge to `Hypergraph.deleteEdges`, injective `map` invariance, and standard simplex / simplex-boundary benchmarks.

**Literature-linked results**

- *theorem, close match* — Facet hypergraph of a simplicial complex and exact vertex-cover (transversal) number |S| - r + 1 of the complete r-uniform hypergraph and simplex boundary. (5 declarations; Berge 1989)

**Sources**: [Berge 1989](https://doi.org/10.1016/s0924-6509(08)x7007-2), *Hypergraphs - Combinatorics of Finite Sets*; [Bagchi & Datta 2013](https://doi.org/10.1016/j.disc.2013.06.010), *On k-stellated and k-stacked spheres*


### Linear Stackings: Path Duality, Reversal, Slicing, and Boundary Splits

`PaperLib.AlgebraicTopology.SimplicialComplex.StackedSphere.Linear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/StackedSphere/Linear.lean) · 30 public theorems · 5 definitions · 1,269 lines

Characterization of linear stacking sequences via equality with `SimpleGraph.pathGraph m`, reversal invariance, re-indexing of path-tree stacked balls and spheres into consecutive linear stacking sequences, contiguous sub-interval slicing, boundary facet decomposition across splits, and concrete eight-vertex linear versus branched $2$-sphere models.

**Main declarations**

- **Path-graph duality & reversal**: `PreAbstractSimplicialComplex.IsLinearStackingSeq.seqDualGraph_eq_pathGraph`, `PreAbstractSimplicialComplex.isLinearStackingSeq_iff_seqDualGraph_eq_pathGraph`, `PreAbstractSimplicialComplex.IsLinearStackingSeq.rev`, `PreAbstractSimplicialComplex.isLinearStackingSeq_comp_rev_iff`.
- **Consecutive linear stacking sequences**: `PreAbstractSimplicialComplex.IsLinearStackingSeq.isLinearStackedBall`, `PreAbstractSimplicialComplex.IsLinearStackingSeq.isLinearStackedSphere`, `PreAbstractSimplicialComplex.isLinearStackedBall_iff_exists_linearStackingSeq`, `PreAbstractSimplicialComplex.isLinearStackedSphere_iff_exists_linearStackingSeq`.
- **Contiguous slicing & boundary split decomposition**: `PreAbstractSimplicialComplex.IsLinearStackingSeq.slice`, `PreAbstractSimplicialComplex.IsLinearStackingSeq.vertices_ofFacets_left_inter_right`, `PreAbstractSimplicialComplex.IsLinearStackingSeq.facets_pseudomanifoldBoundary_split`, `PreAbstractSimplicialComplex.IsLinearStackingSeq.pseudomanifoldBoundary_eq_sup_deleteFacets`.
- **Eight-vertex linear versus branched $2$-sphere witnesses**: `PreAbstractSimplicialComplex.slidingWindow8`, `PreAbstractSimplicialComplex.isLinearStackedSphere_slidingWindow8`, `PreAbstractSimplicialComplex.starBranched8`, `PreAbstractSimplicialComplex.isStackedSphere_starBranched8`, `PreAbstractSimplicialComplex.not_isLinearStackedSphere_starBranched8`, `PreAbstractSimplicialComplex.midpointReordered8_not_isLinearStackingSeq`.

**Literature-linked results**

- *theorem, close match* — Path-graph dual-tree characterization of linear stackings and separation between general tree-stacked and path-stacked 2-spheres. (4 declarations; Bagchi & Datta 2013; Kalai 1987)

**Sources**: [Bagchi & Datta 2013](https://doi.org/10.1016/j.disc.2013.06.010), *On k-stellated and k-stacked spheres*; [Kalai 1987](https://doi.org/10.1007/bf01405094), *Rigidity and the lower bound theorem 1*; [Walkup 1970](https://doi.org/10.1007/bf02392331), *The lower bound conjecture for 3- and 4-manifolds*


### Stacked Spheres, Simplicial Pseudomanifold Circuits, and Cycle Decomposition

`PaperLib.AlgebraicTopology.SimplicialComplex.StackedSpherePseudomanifold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/StackedSpherePseudomanifold.lean) · 41 public theorems · 8 definitions · 970 lines

This module develops standard sphere complexes (`completeComplexOn`, `completeComplex`, `octahedralComplex`), single-facet stellar subdivision (`barycentricSubdivision`) and stacked $k$-spheres (`IsStackedSphere`), $M$-connectivity (`IsMConnected`), the bridge from closed strong $k$-pseudomanifolds (`PreAbstractSimplicialComplex` and `AbstractSimplicialComplex`) to simplicial $k$-circuits, and finite circuit decomposition of nonempty $k$-cycles.

**Main definitions**

- `SimplicialMulticomplex.completeComplexOn`, `SimplicialMulticomplex.completeComplex`: the complete $k$-complex $\mathcal{K}_k$ on a $(k + 2)$-element finset or finite type.
- `SimplicialMulticomplex.octahedralComplex`: the $(k + 3)$-vertex $k$-dimensional bipyramid $S^0 * \partial\Delta^k$ on `Fin (k + 3)` (coinciding with the $1$-dimensional octahedral/cross-polytope $4$-cycle at $k = 1$; for $k \ge 2$ it has $k + 3$ vertices and $2(k + 1)$ facets rather than the $2(k + 1)$ vertices and $2^{k + 1}$ facets of the $k$-dimensional cross-polytope).
- `SimplicialMulticomplex.barycentricSubdivision`, `SimplicialMulticomplex.IsStackedSphere`: single-facet stellar subdivision (stacking move across a fresh vertex, rather than the full barycentric subdivision of a complex) and inductively defined stacked $k$-spheres.
- `SimplicialMulticomplex.IsMConnected`: $M$-connectivity of simple $k$-multicomplexes via common $k$-circuit sub-multicomplexes.
- `PreAbstractSimplicialComplex.toSimplicialMulticomplex`, `AbstractSimplicialComplex.toSimplicialMulticomplex`: extraction of the simple $k$-multicomplex of $k$-simplices from a finite simplicial complex.

**Main results**

- `SimplicialMulticomplex.completeComplexOn_isCircuit`, `SimplicialMulticomplex.completeComplex_isCircuit`, `SimplicialMulticomplex.octahedralComplex_isCircuit`: complete complexes and the $(k + 3)$-vertex bipyramid `octahedralComplex` are simple $k$-circuits.
- `SimplicialMulticomplex.IsCircuit.barycentricSubdivision`, `SimplicialMulticomplex.IsStackedSphere.isCircuit`: single-facet stellar subdivision preserves simple $k$-circuits, and every stacked $k$-sphere is a simple $k$-circuit.
- `SimplicialMulticomplex.IsCircuit.isMConnected`: every simple $k$-circuit is $M$-connected.
- `SimplicialMulticomplex.exists_isCircuit_le_of_isCycle`, `SimplicialMulticomplex.isCycle_partition_into_circuits`: every nonempty $k$-cycle contains a $k$-circuit and decomposes as a nonempty multiset sum of $k$-circuits.
- `PreAbstractSimplicialComplex.isCircuit_of_isPseudomanifold`, `AbstractSimplicialComplex.isCircuit_of_isPseudomanifold`: the $k$-simplices of a nonempty finite closed strong $k$-pseudomanifold ($k \ge 1$) form a simplicial $k$-circuit.

**Sources**: [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Stanley 1996](https://doi.org/10.1007/b139094), *Combinatorics and Commutative Algebra*; [Kozlov 2008](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*; [Walkup 1970](https://doi.org/10.1007/bf02392331), *The lower bound conjecture for 3- and 4-manifolds*; [Kalai 1987](https://doi.org/10.1007/bf01405094), *Rigidity and the lower bound theorem 1*; [Munkres 2018](https://doi.org/10.1201/9780429493911), *Elements of Algebraic Topology*


### Strong Collapses and One-Dimensional Trees

`PaperLib.AlgebraicTopology.SimplicialComplex.StrongCollapse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/StrongCollapse.lean) · 47 public theorems · 5 definitions · 847 lines

Vertex domination, elementary strong collapses, strong collapsibility via strong collapses to a point, one-dimensional graph complexes `PaperLib.SimpleGraph.graphComplex`, and the equivalence between strong collapsibility and trees for finite one-dimensional simplicial complexes.

**Main declarations**

- `PaperLib.PreAbstractSimplicialComplex.IsDominatedBy`, `PaperLib.PreAbstractSimplicialComplex.isDominatedBy_def`, `PaperLib.PreAbstractSimplicialComplex.isDominatedBy_iff`, `PaperLib.PreAbstractSimplicialComplex.IsFinite.isDominatedBy_iff_maximal`, `PaperLib.PreAbstractSimplicialComplex.isDominatedBy_iff_isCone_link`, `PaperLib.PreAbstractSimplicialComplex.isDominatedBy_of_areContiguous_id`.
- `PaperLib.PreAbstractSimplicialComplex.ElementaryStrongCollapsesTo`, `PaperLib.PreAbstractSimplicialComplex.StrongCollapsesTo`, `PaperLib.PreAbstractSimplicialComplex.ElementaryStrongCollapsesTo.sameStrongHomotopyType`, `PaperLib.PreAbstractSimplicialComplex.ElementaryStrongCollapsesTo.collapsesTo`, `PaperLib.PreAbstractSimplicialComplex.StrongCollapsesTo.sameStrongHomotopyType`, `PaperLib.PreAbstractSimplicialComplex.StrongCollapsesTo.collapsesTo`.
- `PaperLib.PreAbstractSimplicialComplex.IsFinite.strongCollapsesTo_point_iff_isStronglyCollapsible`
- `PaperLib.SimpleGraph.graphComplex`, `PaperLib.SimpleGraph.mem_graphComplex_iff`, `PaperLib.SimpleGraph.oneSkeleton_graphComplex`, `PaperLib.SimpleGraph.isConnected_graphComplex_iff`.
- `PaperLib.PreAbstractSimplicialComplex.isStronglyCollapsible_iff_isTree_of_card_le_two`, `isAcyclic_oneSkeleton_of_isStronglyCollapsible_of_card_le_two` (in `PaperLib.PreAbstractSimplicialComplex`), and `PaperLib.SimpleGraph.isStronglyCollapsible_graphComplex_iff_isTree`.
- Concrete `Fin 2` and `Fin 3` witnesses: `PaperLib.SimpleGraph.isStronglyCollapsible_graphComplex_pathGraph_three`, `PaperLib.SimpleGraph.not_isStronglyCollapsible_graphComplex_cycleGraph_three`, `PaperLib.SimpleGraph.not_isStronglyCollapsible_graphComplex_bot_fin_two`, `PaperLib.PreAbstractSimplicialComplex.isStronglyCollapsible_top_fin_three`, `PaperLib.PreAbstractSimplicialComplex.isDominatedBy_top_fin_three_zero_one`.

**Literature-linked results**

- *theorem, exact match* — Equivalence between vertex domination and link cones, invariance of strong homotopy type and Whitehead collapsibility under strong collapse, equivalence between strong collapsibility and `StrongCollapsesTo` a vertex for finite complexes, and concrete `Fin 3` witnesses. (31 declarations; Barmak & Minian 2011; Barmak 2011)
- *theorem, exact match* — Properties of the one-dimensional graph complex, equivalence between strong collapsibility and trees for finite one-dimensional complexes and graph complexes, and concrete `P_3`, `C_3`, and edgeless `Fin 2` witnesses. (16 declarations; Fernández-Ternero, Macías-Virgós, Minuz & Vilches 2019; Barmak & Minian 2011)

**Sources**: [Barmak & Minian 2011](https://doi.org/10.1007/s00454-011-9357-5), *Strong Homotopy Types, Nerves and Collapses*; [Barmak 2011](https://doi.org/10.1007/978-3-642-22003-6), *Algebraic Topology of Finite Topological Spaces and Applications*; [Fernández-Ternero, Macías-Virgós, Minuz & Vilches 2019](https://doi.org/10.5565/publmat6311909), *Simplicial Lusternik-Schnirelmann category*


### Ordered and Unordered Subcomplex Copy Counts

`PaperLib.AlgebraicTopology.SimplicialComplex.SubcomplexCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/SubcomplexCount.lean) · 67 public theorems · 8 definitions · 872 lines

Decidability-free embedding pushforwards of simplicial precomplexes, active-vertex face-count and dimension preservation, ordered and unordered subcomplex copy sets and counts $n_o(F, G)$ and $n(F, G)$, the automorphism orbit–stabilizer identity $n_o(F, G) = |\mathrm{Aut}(G)| \cdot n(F, G)$, equivalence invariance, face-count obstructions, skeleton truncation invariance, and exact evaluations on complete skeletons $K_{k,n}$ and standard $j$-simplices $\sigma_j$.

**Main declarations**

- `PreAbstractSimplicialComplex.mapEmb`, `PreAbstractSimplicialComplex.faceCount_mapEmb`, `PreAbstractSimplicialComplex.dimension_mapEmb`, `PreAbstractSimplicialComplex.faceCount_activeComplex`, `PreAbstractSimplicialComplex.dimension_activeComplex`, `PreAbstractSimplicialComplex.card_activeVertices_eq_faceCount_zero`, `AbstractSimplicialComplex.faceCount_zero`: embedding pushforward and active-vertex count/dimension preservation.
- `PreAbstractSimplicialComplex.orderedCopySet`, `PreAbstractSimplicialComplex.orderedCopyCount`, `PreAbstractSimplicialComplex.unorderedCopySet`, `PreAbstractSimplicialComplex.unorderedCopyCount`, `PreAbstractSimplicialComplex.mem_unorderedCopySet_iff_exists_simplicialEquiv`, `AbstractSimplicialComplex.orderedCopyCount`, `AbstractSimplicialComplex.unorderedCopyCount`: ordered and unordered subcomplex copy sets and counts.
- `PreAbstractSimplicialComplex.orderedCopyCount_eq_card_aut_mul_unorderedCopyCount`, `PreAbstractSimplicialComplex.unorderedCopyCount_le_orderedCopyCount`, `PreAbstractSimplicialComplex.card_simplicialAut_pos`, `PreAbstractSimplicialComplex.card_simplicialAut_le_factorial`, `PreAbstractSimplicialComplex.orderedCopyCount_congr`, `PreAbstractSimplicialComplex.unorderedCopyCount_congr`: orbit–stabilizer identity, automorphism bounds, and invariance under `SimplicialEquiv`.
- `PreAbstractSimplicialComplex.orderedCopyCount_eq_zero_of_lt_faceCount`, `PreAbstractSimplicialComplex.unorderedCopyCount_eq_zero_of_lt_faceCount`, `PreAbstractSimplicialComplex.orderedCopyCount_le_descFactorial`, `PreAbstractSimplicialComplex.orderedCopyCount_skeleton_eq`, `PreAbstractSimplicialComplex.unorderedCopyCount_skeleton_eq`, `AbstractSimplicialComplex.orderedCopyCount_skeleton_eq`, `AbstractSimplicialComplex.unorderedCopyCount_skeleton_eq`, `AbstractSimplicialComplex.completeSkeleton`, `AbstractSimplicialComplex.faceCount_completeSkeleton`, `AbstractSimplicialComplex.orderedCopyCount_completeSkeleton`, `AbstractSimplicialComplex.card_simplicialAut_top_fin`, `PreAbstractSimplicialComplex.unorderedCopyCount_top_fin`, `PreAbstractSimplicialComplex.orderedCopyCount_top_fin`: obstructions, bounds, skeleton truncation, complete skeletons $K_{k,n}$, and standard simplices.
- `AbstractSimplicialComplex.unorderedCopyCount_top_fin_three_top_fin_two`, `AbstractSimplicialComplex.orderedCopyCount_top_fin_three_top_fin_two`, `AbstractSimplicialComplex.unorderedCopyCount_standardSuccSimplexBoundary_one_top_fin_three`, `AbstractSimplicialComplex.unorderedCopyCount_standardSuccSimplexBoundary_one_top_fin_two`: concrete positive and negative witnesses on `Fin 3`.

**Sources**: [Kozlov 2008](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*; [Jonsson 2007](https://doi.org/10.1007/978-3-540-75859-4), *Simplicial Complexes of Graphs*


### Active Subcomplexes, Subcomplex Nerve Theorems, and One-Dimensional Betti Formulas

`PaperLib.AlgebraicTopology.SimplicialComplex.SubcomplexNerve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/SubcomplexNerve.lean) · 19 public theorems · 13 definitions · 921 lines

Develops active-vertex abstract simplicial complexes for simplicial precomplexes, indexed nerves of set families, simplex-cover and subcomplex-cover nerve theorems via barycentric realizations and open simplicial neighborhoods, and reduced Betti formulas for one-dimensional simplicial complexes under standard Lean axioms.

**Main declarations**

- `PreAbstractSimplicialComplex.ActiveVertex`, `PreAbstractSimplicialComplex.toActiveComplex`, `PreAbstractSimplicialComplex.toActiveComplex_def`, `PreAbstractSimplicialComplex.mem_toActiveComplex_iff`, `PreAbstractSimplicialComplex.mem_toActiveComplex_insert_of_isCone`, `PreAbstractSimplicialComplex.toActiveComplex_isCone_of_isCone`, `PreAbstractSimplicialComplex.toActiveComplexReducedHomologyEquiv`, `PreAbstractSimplicialComplex.toActiveComplex_orderFreeReducedBetti_eq_of_isAbstract`.
- `PreAbstractSimplicialComplex.indexedNerve`, `PreAbstractSimplicialComplex.indexedNerve_def`, `PreAbstractSimplicialComplex.mem_indexedNerve_iff`.
- `AbstractSimplicialComplex.simplexCoverHomotopyEquiv`, `AbstractSimplicialComplex.simplexCoverHomologyIso`, `AbstractSimplicialComplex.simplexCover_orderFreeReducedBetti_eq`.
- `AbstractSimplicialComplex.maxCoordVertices`, `AbstractSimplicialComplex.mem_maxCoordVertices_iff`, `AbstractSimplicialComplex.maxCoordVertices_nonempty`, `AbstractSimplicialComplex.mem_openSimplicialNeighborhood_iff_maxCoordVertices`, `AbstractSimplicialComplex.biInter_openSimplicialNeighborhood`, `AbstractSimplicialComplex.openSimplicialNeighborhoodHomotopyEquiv`, `AbstractSimplicialComplex.contractibleSpace_polyhedron_of_isCone`, `AbstractSimplicialComplex.subcomplexCoverHomologyIso`, `AbstractSimplicialComplex.subcomplexCover_orderFreeReducedBetti_eq`.
- `AbstractSimplicialComplex.orderFreeReducedBetti_one_add_card_of_oneDimensional`, `AbstractSimplicialComplex.orderFreeReducedBetti_one_of_oneDimensional`, `AbstractSimplicialComplex.orderFreeReducedBetti_one_of_connected_cycle`, `AbstractSimplicialComplex.orderFreeReducedBetti_one_of_tree`.
- `AbstractSimplicialComplex.simplexCover_fin3_triangle_witness`.

**Sources**: [Kozlov 2008](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*; Hatcher 2002, *Algebraic topology*; [Munkres 2018](https://doi.org/10.1201/9780429493911), *Elements of Algebraic Topology*; [Borsuk 1948](https://doi.org/10.4064/fm-35-1-217-234), *On the imbedding of systems of compacta in simplicial complexes*


### Natural Barycentric Subdivision Chain Map

`PaperLib.AlgebraicTopology.SimplicialComplex.SubdivisionChainMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/SubdivisionChainMap.lean) · 51 public theorems · 16 definitions · 1,288 lines

This module constructs the canonical natural barycentric subdivision chain map $\mathrm{Sd}_{\#} : C_{\#}(K; R) \longrightarrow C_{\#}(\mathrm{Bd}\, K; R)$ on ordered simplicial chain complexes over an arbitrary (not necessarily commutative) ring $R$ (following Munkres, *Elements of Algebraic Topology*, §17, and Bredon, *Topology and Geometry*, Ch. IV, §17), proves that it commutes with the simplicial boundary operator, establishes full naturality for arbitrary simplicial maps (including non-injective and non-monotone maps) and equivariance under simplicial group actions, and develops the iterated $k$-th barycentric subdivision complex and iterated subdivision chain map $\mathrm{Sd}^k_{\#}$.

**Main declarations**

- **Subdivision flags, tuple chains, and chain map**:
- `AbstractSimplicialComplex.sdFlag`, `AbstractSimplicialComplex.sdFlag_val`, `AbstractSimplicialComplex.sdFlag_subset_of_le`, `AbstractSimplicialComplex.image_sdFlag_mem`, `AbstractSimplicialComplex.sdFlag_congr_proof`: barycentric flag simplex associated with a vertex tuple and permutation.
- `AbstractSimplicialComplex.sdTuple`, `AbstractSimplicialComplex.sdTuple_def`, `AbstractSimplicialComplex.sdTuple_comp_perm`, `AbstractSimplicialComplex.sdTuple_eq_zero_of_not_injective`: alternating sum of flag chains over permutations, equivariance under tuple permutation, and vanishing on degenerate tuples in arbitrary characteristic.
- `AbstractSimplicialComplex.sdMap`, `AbstractSimplicialComplex.sdMap_def`, `AbstractSimplicialComplex.sdMap_single`, `AbstractSimplicialComplex.sdMap_tupleChain`, `AbstractSimplicialComplex.boundary_comp_sdMap`, `AbstractSimplicialComplex.sdChainComplexMap`, `AbstractSimplicialComplex.sdChainComplexMap_f`: natural barycentric subdivision linear map and chain complex morphism.
- **Naturality and equivariance**:
- `AbstractSimplicialComplex.simplicialMapCast`, `AbstractSimplicialComplex.coe_simplicialMapCast`, `AbstractSimplicialComplex.sdMap_comp_map`, `AbstractSimplicialComplex.sdChainComplexMap_naturality`: full naturality of `sdMap` and `sdChainComplexMap` under arbitrary simplicial maps.
- `AbstractSimplicialComplex.barycentricSubdivisionMap_smulSimplicialMap`, `AbstractSimplicialComplex.sdMap_smul`, `AbstractSimplicialComplex.sdChainComplexMap_smul`: equivariance under simplicial group actions.
- **Iterated barycentric subdivision**:
- `AbstractSimplicialComplex.faceLinearOrder`: canonical lexicographic linear order on the face poset of a complex with linearly ordered vertices.
- `AbstractSimplicialComplex.iterBdVertex`, `AbstractSimplicialComplex.iterBdVertex_zero`, `AbstractSimplicialComplex.iterBdVertex_succ`, `AbstractSimplicialComplex.iterBd`, `AbstractSimplicialComplex.iterBd_zero`, `AbstractSimplicialComplex.iterBd_succ`, `AbstractSimplicialComplex.iterBdLinearOrder`, `AbstractSimplicialComplex.iterBdLinearOrder_zero`, `AbstractSimplicialComplex.iterBdLinearOrder_succ`: $k$-th iterated barycentric subdivision complex and its induced vertex linear order.
- `AbstractSimplicialComplex.iterSdMap`, `AbstractSimplicialComplex.iterSdMap_zero`, `AbstractSimplicialComplex.iterSdMap_succ`, `AbstractSimplicialComplex.boundary_comp_iterSdMap`, `AbstractSimplicialComplex.iterSdChainComplexMap`, `AbstractSimplicialComplex.iterSdChainComplexMap_zero`, `AbstractSimplicialComplex.iterSdChainComplexMap_succ`, `AbstractSimplicialComplex.iterSdChainComplexMap_f`: iterated subdivision chain map.
- `AbstractSimplicialComplex.iterBdMap`, `AbstractSimplicialComplex.iterBdMap_zero`, `AbstractSimplicialComplex.iterBdMap_succ`, `AbstractSimplicialComplex.coe_iterBdMap_succ`, `AbstractSimplicialComplex.iterBdMap_id`, `AbstractSimplicialComplex.iterBdMap_comp`, `AbstractSimplicialComplex.iterSdMap_comp_map`, `AbstractSimplicialComplex.iterSdChainComplexMap_naturality`: functoriality and naturality of iterated subdivision.
- `AbstractSimplicialComplex.iterBdMulAction`, `AbstractSimplicialComplex.isSimplicialAction_iterBd`, `AbstractSimplicialComplex.iterBdMap_smulSimplicialMap`, `AbstractSimplicialComplex.iterSdMap_smul`, `AbstractSimplicialComplex.iterSdChainComplexMap_smul`, `AbstractSimplicialComplex.IsSimplicialAction.eq_one_of_smul_face_eq_iterBd`, `AbstractSimplicialComplex.IsSimplicialAction.smul_face_ne_of_ne_one_iterBd`, `AbstractSimplicialComplex.IsSimplicialAction.smul_ne_of_ne_one_iterBd`, `AbstractSimplicialComplex.IsSimplicialAction.isFreeSimplicialAction_iterBd`: iterated group actions, equivariance, preservation of trivial simplex stabilizers, and freeness from the second subdivision onward.
- **Concrete witnesses**:
- `AbstractSimplicialComplex.sdMap_vertex`, `AbstractSimplicialComplex.sdMap_finTwo_one`, `AbstractSimplicialComplex.isFreeSimplicialAction_iterBd_bot_int`, `AbstractSimplicialComplex.sdTuple_finTwo_repeat`: explicit evaluation of `sdMap` on $0$-simplices and the standard $1$-simplex on `Fin 2`, iterated free action witness, and degenerate-tuple vanishing witness.

**Sources**: [Munkres 2018](https://doi.org/10.1201/9780429493911), *Elements of Algebraic Topology*; Hatcher 2002, *Algebraic topology*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*; [Bredon 1972](https://doi.org/10.1016/s0079-8169(08)x6007-6), *Introduction to Compact Transformation Groups*; [Eilenberg & Steenrod 1952](https://doi.org/10.1515/9781400877492), *Foundations of Algebraic Topology*


### Cone Collapses and Kozlov's Subdivision Collapse Theorem

`PaperLib.AlgebraicTopology.SimplicialComplex.SubdivisionCollapse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/SubdivisionCollapse.lean) · 34 public theorems · 4 definitions · 1,135 lines

Cone-attachment collapse characterizations and Kozlov's / Whitehead's barycentric-subdivision collapse theorem on `PreAbstractSimplicialComplex` and `AbstractSimplicialComplex`, proved under standard Lean axioms.

**Main definitions**

- `PreAbstractSimplicialComplex.coneOn`: ambient-vertex cone attachment `K.coneOn x` on a simplicial precomplex `K`.
- `PreAbstractSimplicialComplex.coneOnEmb`: vertex embedding sending `x` to the abstract cone apex and all other vertices into the base.
- `PreAbstractSimplicialComplex.subdivisionSubcomplex`: the subcomplex of the first barycentric subdivision of `K` consisting of chains of faces lying in `P`.
- `PreAbstractSimplicialComplex.faceInclusion`: canonical face embedding induced by `K₁ ≤ K₂`.

**Main results**

- `PreAbstractSimplicialComplex.isCone_coneOn`, `PreAbstractSimplicialComplex.map_coneOnEmb_coneOn`, `PreAbstractSimplicialComplex.collapsible_coneOn_iff_cone`: cone structure on `K.coneOn x` and its identification with `K.cone` when `{x} ∉ K`.
- `PreAbstractSimplicialComplex.collapsesTo_sup_coneOn_iff`, `PreAbstractSimplicialComplex.collapsesTo_coneOn_iff`: relative and absolute cone-collapse characterizations relating collapses of `K₁ ⊔ K₂.coneOn x` and `K.coneOn x` to collapsibility of the base.
- `PreAbstractSimplicialComplex.finite_faces_barycentricSubdivision`, `PreAbstractSimplicialComplex.ElementaryCollapsesTo.barycentricSubdivision`, `PreAbstractSimplicialComplex.CollapsesTo.barycentricSubdivision`, `PreAbstractSimplicialComplex.CollapsesTo.barycentricSubdivision_map`, `PreAbstractSimplicialComplex.Collapsible.barycentricSubdivision`: finiteness of first barycentric subdivisions and Kozlov's theorem that simplicial collapses induce collapses on first barycentric subdivisions.
- `AbstractSimplicialComplex.collapsesTo_subdivisionSubcomplex`: lift of relative barycentric subdivision collapse to `AbstractSimplicialComplex`.

**Sources**: [Kozlov 2008](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*; [Rourke & Sanderson 1972](https://doi.org/10.1007/978-3-642-81735-9), *Introduction to Piecewise-Linear Topology*; [Whitehead 1962](https://doi.org/10.1016/b978-0-08-009870-8.50018-x), *Simplicial spaces, nuclei and m-groups*


### Barycentric Subdivision of Combinatorial Pseudomanifolds

`PaperLib.AlgebraicTopology.SimplicialComplex.SubdivisionPseudomanifold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/SubdivisionPseudomanifold.lean) · 7 public theorems · 1 definitions · 1,052 lines

Purity, weak and closed weak pseudomanifold structure, and strong ridge-gallery connectivity of first barycentric subdivisions of combinatorial $d$-pseudomanifolds (`PreAbstractSimplicialComplex` and `AbstractSimplicialComplex`), proved unconditionally under standard Lean axioms for all $d \in \mathbb{N}$.

**Main results**

- `PreAbstractSimplicialComplex.IsPure.barycentricSubdivision`: purity of dimension $d$ is preserved under first barycentric subdivision.
- `PreAbstractSimplicialComplex.IsWeakPseudomanifold.barycentricSubdivision`: weak $d$-pseudomanifold structure is preserved under first barycentric subdivision.
- `PreAbstractSimplicialComplex.IsClosedWeakPseudomanifold.barycentricSubdivision`: closed weak $d$-pseudomanifold structure is preserved under first barycentric subdivision.
- `PreAbstractSimplicialComplex.IsPseudomanifold.barycentricSubdivision`: strong $d$-pseudomanifold structure (ridge-gallery connectivity) is preserved under first barycentric subdivision.
- `AbstractSimplicialComplex.IsWeakPseudomanifold.barycentricSubdivision`, `AbstractSimplicialComplex.IsClosedWeakPseudomanifold.barycentricSubdivision`, `AbstractSimplicialComplex.IsPseudomanifold.barycentricSubdivision`: lifts to `AbstractSimplicialComplex`.

**Sources**: [Munkres 2018](https://doi.org/10.1201/9780429493911), *Elements of Algebraic Topology*; [Rourke & Sanderson 1972](https://doi.org/10.1007/978-3-642-81735-9), *Introduction to Piecewise-Linear Topology*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*


### Barnette's Classification of Irreducible $\mathbb{RP}^2$ Triangulations

`PaperLib.AlgebraicTopology.SimplicialComplex.SurfaceTriangulation.Barnette` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/SurfaceTriangulation/Barnette.lean) · 4 public theorems · 0 definitions · 1,098 lines

Purely combinatorial classification of combinatorially irreducible closed surface triangulations with Euler characteristic $\chi(K) = 1$ as simplicially equivalent to $P_1$ (on $6$ vertices) or $P_2$ (on $7$ vertices), together with uniqueness of the six-vertex triangulation of $\mathbb{RP}^2$.

**Main declarations**

- `AbstractSimplicialComplex.PinchedDisk.IsPinchedSphere.exists_wheel_in_fourCycle`: chordless $4$-cycle wheel lemma in the coned cut-disk sphere.
- Inside `AbstractSimplicialComplex.IsClosedSurfaceTriangulation`:
- `exists_simplicialEquiv_P1_or_P2_of_eulerChar_eq_one`: every combinatorially irreducible closed surface triangulation `K` with $\chi(K) = 1$ is simplicially equivalent to $P_1$ or $P_2$.
- `exists_simplicialEquiv_P1_of_natCard_eq_six`: every closed surface triangulation `K` with $\chi(K) = 1$ on $6$ vertices is simplicially equivalent to $P_1$.
- Inside `AbstractSimplicialComplex.IsProjectivePlaneTriangulation`:
- `exists_simplicialEquiv_P1_or_P2_of_irreducible`: every combinatorially irreducible real projective plane triangulation is simplicially equivalent to $P_1$ or $P_2$.

**Literature-linked results**

- *theorem, exact match* — Barnette's theorem (1982): every irreducible triangulation of the projective plane (closed surface triangulation with χ = 1) is isomorphic to the 6-vertex model P₁ or the 7-vertex model P₂. (3 declarations; Barnette 1982; Mohar & Thomassen 2001)

**Sources**: [Barnette 1982](https://doi.org/10.1016/0095-8956(82)90041-7), *Generating the triangulations of the projective plane*; [Mohar & Thomassen 2001](https://openalex.org/W594463866), *Graphs on Surfaces*


### Combinatorial Surface Triangulations and Vertex Links

`PaperLib.AlgebraicTopology.SimplicialComplex.SurfaceTriangulation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/SurfaceTriangulation/Basic.lean) · 79 public theorems · 11 definitions · 865 lines

Foundational theory of finite two-dimensional combinatorial surface triangulations (with or without boundary) on `PreAbstractSimplicialComplex` and `AbstractSimplicialComplex`: $1$-dimensional link cycle/path predicates, decidability-free vertex links, interior and boundary vertices, surface triangulations, purity and strong $2$-pseudomanifold structure, handshaking and Euler characteristic identities, vertex lower bounds, and `SimplicialEquiv` transport.

**Main declarations**

- `PreAbstractSimplicialComplex.IsLinkCycle`, `PreAbstractSimplicialComplex.IsLinkPath`, `PreAbstractSimplicialComplex.not_isLinkCycle_and_isLinkPath`.
- `AbstractSimplicialComplex.vertexLink`, `AbstractSimplicialComplex.IsInteriorVertex`, `AbstractSimplicialComplex.IsBoundaryVertex`, `AbstractSimplicialComplex.IsSurfaceTriangulation`, `AbstractSimplicialComplex.IsClosedSurfaceTriangulation`, `AbstractSimplicialComplex.IsOncePuncturedSurfaceTriangulation`.
- `AbstractSimplicialComplex.IsSurfaceTriangulation.isPure_two`, `AbstractSimplicialComplex.IsSurfaceTriangulation.isWeakPseudomanifold_two`, `AbstractSimplicialComplex.IsSurfaceTriangulation.isPseudomanifold_two`.
- `AbstractSimplicialComplex.IsClosedSurfaceTriangulation` handshaking identity (`two_mul_faceCount_one_eq_three_mul_faceCount_two`), `AbstractSimplicialComplex.IsSurfaceTriangulation.eulerChar_eq`, `AbstractSimplicialComplex.IsClosedSurfaceTriangulation.six_le_natCard_of_eulerChar_le_one`.

**Sources**: [Mohar & Thomassen 2001](https://openalex.org/W594463866), *Graphs on Surfaces*; [Munkres 1984](https://zbmath.org/0673.55001), *Elements of algebraic topology*; Hatcher 2002, *Algebraic topology*


### Nonfacial Triangles, Boundary Edges, Combinatorial Rods, Cables, and Pylonic Vertices

`PaperLib.AlgebraicTopology.SimplicialComplex.SurfaceTriangulation.Cables` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/SurfaceTriangulation/Cables.lean) · 58 public theorems · 12 definitions · 630 lines

Decidability-free theory of nonfacial triangles, boundary edges/chords, combinatorial rods and cables, the cable subgraph, combinatorially irreducible triangulations, pylonic vertices, and disjoint cables on `AbstractSimplicialComplex`, with `SimplicialEquiv` transport, closed and once-punctured characterizations, degree bounds, pylonic uniqueness, and degree handshaking.

**Main declarations**

- `AbstractSimplicialComplex.IsNonfacialTriangle`, `AbstractSimplicialComplex.InNonfacialTriangle`, `AbstractSimplicialComplex.IsBoundaryEdge`, `AbstractSimplicialComplex.IsBoundaryChord`, `AbstractSimplicialComplex.IsBoundaryThreeCycle`.
- `AbstractSimplicialComplex.IsCombinatorialRod`, `AbstractSimplicialComplex.IsCombinatorialCable`, `AbstractSimplicialComplex.cableSubgraph`, `AbstractSimplicialComplex.IsCombinatoriallyIrreducible`, `AbstractSimplicialComplex.IsPylonicVertex`, `AbstractSimplicialComplex.IsPylonicTriangulation`, `AbstractSimplicialComplex.HasDisjointCables`.
- `AbstractSimplicialComplex.IsClosedSurfaceTriangulation` rod, degree, and handshaking theorems, `AbstractSimplicialComplex.IsOncePuncturedSurfaceTriangulation.isCombinatorialRod_iff`, `AbstractSimplicialComplex.IsPylonicVertex.unique_of_two_cables`, `AbstractSimplicialComplex.HasDisjointCables.not_isPylonicTriangulation`.

**Literature-linked results**

- *theorem, close match* — Nonfacial-triangle obstruction criteria for edge contractibility on surface triangulations, minimum degree 4 in nontrivial irreducible closed triangulations, and Euler degree bounds. (5 declarations; Barnette 1982; Barnette & Edelson 1989; Mohar & Thomassen 2001)

**Sources**: [Barnette & Edelson 1989](https://doi.org/10.1007/bf02764905), *All 2-manifolds have finitely many minimal triangulations*; [Barnette 1982](https://doi.org/10.1016/0095-8956(82)90041-7), *Generating the triangulations of the projective plane*; [Mohar & Thomassen 2001](https://openalex.org/W594463866), *Graphs on Surfaces*


### Corner Splitting on Closed Surface Triangulations

`PaperLib.AlgebraicTopology.SimplicialComplex.SurfaceTriangulation.CornerSplit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/SurfaceTriangulation/CornerSplit.lean) · 11 public theorems · 3 definitions · 1,340 lines

Closed-surface theorems for `AbstractSimplicialComplex.cornerSplit`: preservation of `IsClosedSurfaceTriangulation`, Euler characteristic, combinatorial orientability, sphere and real projective plane triangulations, contractibility (`IsCombinatorialCable`) of the newly created edge `{none, some v}`, the canonical inverse simplicial equivalence `edgeShrinkCornerSplitEquiv` (`sh ∘ sp ≃ id`), and non-vacuity / separation witnesses on `Fin 4`.

**Main declarations**

- `AbstractSimplicialComplex.IsClosedSurfaceTriangulation.isClosedSurfaceTriangulation_cornerSplit`, `AbstractSimplicialComplex.IsClosedSurfaceTriangulation.eulerChar_cornerSplit`, `AbstractSimplicialComplex.isCombinatoriallyOrientable_cornerSplit_iff`, `AbstractSimplicialComplex.IsClosedSurfaceTriangulation.isCombinatorialCable_cornerSplit`.
- `IsProjectivePlaneTriangulation.isProjectivePlaneTriangulation_cornerSplit`, `IsSphereTriangulation.isSphereTriangulation_cornerSplit`.
- `AbstractSimplicialComplex.edgeShrinkCornerSplitEquiv`.
- `AbstractSimplicialComplex.exists_isCorner_and_not_fin_four`, `AbstractSimplicialComplex.exists_isLinkArc_and_not_fin_four`.

**Literature-linked results**

- *theorem, exact match* — Vertex splitting along a pair of incident edges in a closed surface triangulation preserves homeomorphism/combinatorial surface invariants and has edge contraction as left inverse. (4 declarations; Barnette 1982; Barnette & Edelson 1989; Mohar & Thomassen 2001)

**Sources**: [Barnette 1982](https://doi.org/10.1016/0095-8956(82)90041-7), *Generating the triangulations of the projective plane*; [Barnette & Edelson 1989](https://doi.org/10.1007/bf02764905), *All 2-manifolds have finitely many minimal triangulations*; [Mohar & Thomassen 2001](https://openalex.org/W594463866), *Graphs on Surfaces*


### Pinched Cut-Disk Spheres for Irreducible $\chi = 1$ Surface Triangulations

`PaperLib.AlgebraicTopology.SimplicialComplex.SurfaceTriangulation.CutDisk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/SurfaceTriangulation/CutDisk.lean) · 65 public theorems · 6 definitions · 1,458 lines

Structure and combinatorial properties of the coned cut-disk sphere $S = D^\ast$ obtained by cutting a combinatorially irreducible closed surface triangulation $K$ with $\chi(K) = 1$ along a nonfacial triangle $\{a, b, c\}$:

- **(D1)** No boundary chords (`PinchedDisk.IsPinchedSphere.v_adj_iff`).
- **(D2)** No antipodal domination by interior vertices (`PinchedDisk.IsPinchedSphere.no_common_int_neighbor`, `PinchedDisk.IsPinchedSphere.proj_v_antipodal`).
- **(D3)** Every $3$-cycle in $S$ is facial (`PinchedDisk.IsPinchedSphere.not_isNonfacialTriangle_S`).
- **(D4)** Antipodal-bridge law for interior edges (`PinchedDisk.IsPinchedSphere.antipodal_bridge`).
- **(D5)** Boundary-neighbor cardinality bounds $2 \le |B(x)| \le 3$ (`PinchedDisk.IsPinchedSphere.bdryN_bounds`).

**Main declarations**

- `AbstractSimplicialComplex.PinchedDisk`, `AbstractSimplicialComplex.PinchedDisk.IsPinchedSphere`, `AbstractSimplicialComplex.exists_pinchedDisk`, `AbstractSimplicialComplex.exists_isPinchedSphere_projectivePlaneP1`, `AbstractSimplicialComplex.not_exists_isPinchedSphere_sphereTetrahedron`.
- `AbstractSimplicialComplex.PinchedDisk.proj`, `AbstractSimplicialComplex.PinchedDisk.shift`, `AbstractSimplicialComplex.PinchedDisk.z`, `AbstractSimplicialComplex.PinchedDisk.bdryN`, `AbstractSimplicialComplex.PinchedDisk.IsPinchedSphere.shift`.
- `AbstractSimplicialComplex.PinchedDisk.IsPinchedSphere.v_adj_iff`, `AbstractSimplicialComplex.PinchedDisk.IsPinchedSphere.no_common_int_neighbor`, `AbstractSimplicialComplex.PinchedDisk.IsPinchedSphere.proj_v_antipodal`, `AbstractSimplicialComplex.PinchedDisk.IsPinchedSphere.not_isNonfacialTriangle_S`, `AbstractSimplicialComplex.PinchedDisk.IsPinchedSphere.lift_int_edge`, `AbstractSimplicialComplex.PinchedDisk.IsPinchedSphere.deg_S_inl_ge_four`, `AbstractSimplicialComplex.PinchedDisk.IsPinchedSphere.antipodal_bridge`, `AbstractSimplicialComplex.PinchedDisk.IsPinchedSphere.bdryN_bounds`, `AbstractSimplicialComplex.PinchedDisk.IsPinchedSphere.facial_of_S_clique3`, `AbstractSimplicialComplex.PinchedDisk.IsPinchedSphere.facial_bdry2_int`, `AbstractSimplicialComplex.PinchedDisk.IsPinchedSphere.facial_bdry_int2`, `AbstractSimplicialComplex.PinchedDisk.IsPinchedSphere.facial_int3`.

**Literature-linked results**

- *theorem, close match* — Cut-disk planar/spherical reduction for irreducible projective-plane triangulations along a non-separating 1-sided nonfacial 3-cycle: absence of chords and nonfacial triangles in the coned sphere. (3 declarations; Barnette 1982; Mohar & Thomassen 2001)

**Sources**: [Barnette 1982](https://doi.org/10.1016/0095-8956(82)90041-7), *Generating the triangulations of the projective plane*; [Mohar & Thomassen 2001](https://openalex.org/W594463866), *Graphs on Surfaces*


### Cutting Closed Surface Triangulations Along Nonfacial Triangles

`PaperLib.AlgebraicTopology.SimplicialComplex.SurfaceTriangulation.CycleCut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/SurfaceTriangulation/CycleCut.lean) · 12 public theorems · 2 definitions · 1,474 lines

Purely combinatorial cutting of closed surface triangulations along nonfacial $3$-cycles: the cut dual graph `cutDualGraph`, the two-component dichotomy (separating vs.\ non-separating), the separating decomposition `exists_separating_decomp` with its Euler characteristic identity $\chi(K_A) + \chi(K_B) = \chi(K) + 2$ and cable inheritance, and the non-separating dichotomy `exists_cap2_or_pinch_of_connected` yielding either $\chi(K) \le 0$ ($2$-sided) or a closed pinched surface triangulation with $\chi(S) = \chi(K) + 1$ ($1$-sided).

**Main declarations**

- `AbstractSimplicialComplex.cutDualGraph`, `AbstractSimplicialComplex.IsClosedSurfaceTriangulation.exists_separating_decomp`, `AbstractSimplicialComplex.pinchProj`, `AbstractSimplicialComplex.IsClosedSurfaceTriangulation.exists_cap2_or_pinch_of_connected`.

**Literature-linked results**

- *theorem, close match* — Cutting a closed surface triangulation along a nonfacial triangle either separates it with χ(K_A) + χ(K_B) = χ(K) + 2 or yields a non-separating 2-sided (χ ≤ 0) or 1-sided pinched surface (χ(S) = χ(K) + 1). (3 declarations; Mohar & Thomassen 2001; Barnette & Edelson 1989)

**Sources**: [Mohar & Thomassen 2001](https://openalex.org/W594463866), *Graphs on Surfaces*; [Barnette 1982](https://doi.org/10.1016/0095-8956(82)90041-7), *Generating the triangulations of the projective plane*; [Barnette & Edelson 1989](https://doi.org/10.1007/bf02764905), *All 2-manifolds have finitely many minimal triangulations*


### Edge Shrinking on Surface Triangulations

`PaperLib.AlgebraicTopology.SimplicialComplex.SurfaceTriangulation.EdgeShrink` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/SurfaceTriangulation/EdgeShrink.lean) · 42 public theorems · 10 definitions · 1,290 lines

Combinatorial edge shrinking (`edgeShrink`) on `AbstractSimplicialComplex`, the non-colliding and shrinkability predicates (`IsNonCollidingShrink`, `IsShrinkableClosed`, `IsShrinkableOncePunctured`), face-count and Euler characteristic formulas under `edgeShrink`, vertex-link preservation lemmas away from the contracted edge, and nontrivial positive and negative separation witnesses.

**Main declarations**

- `AbstractSimplicialComplex.edgeShrinkMap`, `AbstractSimplicialComplex.edgeShrink`, `AbstractSimplicialComplex.IsNonCollidingShrink`, `AbstractSimplicialComplex.IsShrinkableClosed`, `AbstractSimplicialComplex.IsShrinkableOncePunctured`.
- `AbstractSimplicialComplex.edgeShrink_faceCount_one`, `AbstractSimplicialComplex.edgeShrink_faceCount_two`, `AbstractSimplicialComplex.edgeShrink_eulerChar_eq_iff`.
- `AbstractSimplicialComplex.edgeShrink_deg_val`, `AbstractSimplicialComplex.edgeShrink_vertexLink_isPure_one`, `AbstractSimplicialComplex.edgeShrink_link_ne`.
- `AbstractSimplicialComplex.exists_isNonCollidingShrink_and_not_fin_four`, `AbstractSimplicialComplex.exists_isShrinkableClosed_and_not`, `AbstractSimplicialComplex.exists_isShrinkableOncePunctured_and_not`.

**Literature-linked results**

- *theorem, close match* — Simplicial edge contraction on 2-dimensional surface triangulations, tracking vertex/edge/triangle counts, Euler characteristic preservation, and vertex links. (4 declarations; Barnette & Edelson 1989; Mohar & Thomassen 2001)

**Sources**: [Mohar & Thomassen 2001](https://openalex.org/W594463866), *Graphs on Surfaces*; [Barnette 1982](https://doi.org/10.1016/0095-8956(82)90041-7), *Generating the triangulations of the projective plane*; [Barnette & Edelson 1989](https://doi.org/10.1007/bf02764905), *All 2-manifolds have finitely many minimal triangulations*


### Finite Generation of Closed Surface Triangulations by Corner Splitting

`PaperLib.AlgebraicTopology.SimplicialComplex.SurfaceTriangulation.Generation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/SurfaceTriangulation/Generation.lean) · 11 public theorems · 3 definitions · 255 lines

Every closed surface triangulation `K` is obtained from a combinatorially irreducible closed surface triangulation `B` of the same Euler characteristic and orientability by applying finitely many corner splits (`AbstractSimplicialComplex.cornerSplit`), up to simplicial equivalence.

**Main declarations**

- `AbstractSimplicialComplex.IsGeneratedByCornerSplits`: inductive closure relation asserting that a complex `K` is obtained from a base complex `B` by finitely many corner splits along valid link arcs (modulo `SimplicialEquiv`).
- `AbstractSimplicialComplex.IsGeneratedByCornerSplits.refl`, `AbstractSimplicialComplex.IsGeneratedByCornerSplits.trans_equiv`, `AbstractSimplicialComplex.IsGeneratedByCornerSplits.of_equiv_left`, `AbstractSimplicialComplex.IsGeneratedByCornerSplits.trans`, `AbstractSimplicialComplex.IsGeneratedByCornerSplits.of_cornerSplit`.
- Preservation along corner-split generation: `AbstractSimplicialComplex.IsGeneratedByCornerSplits.isClosedSurfaceTriangulation`, `AbstractSimplicialComplex.IsGeneratedByCornerSplits.eulerChar_eq`, `AbstractSimplicialComplex.IsGeneratedByCornerSplits.isCombinatoriallyOrientable_iff`, `AbstractSimplicialComplex.IsGeneratedByCornerSplits.hasDisjointCables`.
- `IsClosedSurfaceTriangulation.exists_irreducible_isGeneratedByCornerSplits` and `IsClosedSurfaceTriangulation.exists_fin_irreducible_isGeneratedByCornerSplits`: finite splitting generation from a combinatorially irreducible closed surface triangulation (either on a vertex type in the same universe or on `Fin n`).

**Literature-linked results**

- *theorem, exact match* — Inductive generation of closed surface triangulations from minimal/irreducible triangulations by finitely many vertex splittings preserving Euler characteristic and orientability. (3 declarations; Barnette & Edelson 1989; Barnette & Edelson 1988; Mohar & Thomassen 2001)

**Sources**: [Barnette & Edelson 1989](https://doi.org/10.1007/bf02764905), *All 2-manifolds have finitely many minimal triangulations*; [Barnette & Edelson 1988](https://doi.org/10.1007/bf02767355), *All orientable 2-manifolds have finitely many minimal triangulations*; [Barnette 1982](https://doi.org/10.1016/0095-8956(82)90041-7), *Generating the triangulations of the projective plane*; [Mohar & Thomassen 2001](https://openalex.org/W594463866), *Graphs on Surfaces*


### Cyclic Enumeration of Link Cycles and `ofTriangles` Link Helpers

`PaperLib.AlgebraicTopology.SimplicialComplex.SurfaceTriangulation.LinkCycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/SurfaceTriangulation/LinkCycle.lean) · 23 public theorems · 8 definitions · 1,242 lines

Cyclic enumeration of finite $1$-dimensional link cycles (`IsLinkCycle`) via `Fin m` with modular adjacency `cycAdj`, reverse characterization `isLinkCycle_of_cyclic_enum`, basepoint rotation `IsLinkCycle.exists_cyclic_enum_at`, and `ofTriangles` link/face-count helpers for combinatorial surface triangulations.

**Main declarations**

- `PreAbstractSimplicialComplex.cycAdj`, `PreAbstractSimplicialComplex.cycNext`, `PreAbstractSimplicialComplex.cycPrev`.
- `PreAbstractSimplicialComplex.isLinkCycle_of_cyclic_enum`, `PreAbstractSimplicialComplex.IsLinkCycle.exists_cyclic_enum`, `PreAbstractSimplicialComplex.IsLinkCycle.exists_cyclic_enum_at`.
- `AbstractSimplicialComplex.ofTriangles_faceCount_two`, `AbstractSimplicialComplex.ofTriangles_vertexLink_isPure_one`, `AbstractSimplicialComplex.ofTriangles_vertexLink_mem_vertices`, `AbstractSimplicialComplex.ofTriangles_vertexLink_adj`, `AbstractSimplicialComplex.ofTriangles_vertexLink_isLinkCycle_of_wheel`, `AbstractSimplicialComplex.ofTriangles_connected_of_overlap`, `AbstractSimplicialComplex.IsClosedSurfaceTriangulation.exists_two_triangles_of_edge`, `AbstractSimplicialComplex.IsClosedSurfaceTriangulation.exists_nonfacialTriangle_halfStar`.

**Literature-linked results**

- *theorem, close match* — Cyclic Fin m parametrization of 1-dimensional link cycles and two-incident-triangles ridge property in closed surface triangulations. (4 declarations; Mohar & Thomassen 2001)

**Sources**: [Mohar & Thomassen 2001](https://openalex.org/W594463866), *Graphs on Surfaces*; [Munkres 1984](https://zbmath.org/0673.55001), *Elements of algebraic topology*


### Standard Combinatorial Surface Triangulation Models and Separation Witnesses

`PaperLib.AlgebraicTopology.SimplicialComplex.SurfaceTriangulation.Models` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/SurfaceTriangulation/Models.lean) · 20 public theorems · 22 definitions · 863 lines

Explicit triangle-list construction `ofTriangles`, finite-domain verification helpers, and standard combinatorial surface triangulation models: the single-triangle disk $D^2_3$, the tetrahedral sphere $S^2_4$, the six- and seven-vertex real projective planes $P_1, P_2$ (with an explicit simplicial equivalence $P_1 \simeq \mathbb{RP}^2_6$), the seven-vertex torus $T^2_7$, the five-vertex Möbius band $M_5$, and nontrivial positive/negative separation witnesses.

**Main declarations**

- `AbstractSimplicialComplex.ofTriangles`, `AbstractSimplicialComplex.diskSingleTriangle`, `AbstractSimplicialComplex.sphereTetrahedron`, `AbstractSimplicialComplex.projectivePlaneP1`, `AbstractSimplicialComplex.projectivePlaneP2`, `AbstractSimplicialComplex.torusK7`, `AbstractSimplicialComplex.mobiusFive`.
- `AbstractSimplicialComplex.isDiskTriangulation_diskSingleTriangle`, `AbstractSimplicialComplex.isSphereTriangulation_sphereTetrahedron`, `AbstractSimplicialComplex.isProjectivePlaneTriangulation_projectivePlaneP1`, `AbstractSimplicialComplex.isProjectivePlaneTriangulation_projectivePlaneP2`, `AbstractSimplicialComplex.isTorusTriangulation_torusK7`, `AbstractSimplicialComplex.isMobiusBandTriangulation_mobiusFive`.
- `AbstractSimplicialComplex.nonempty_simplicialEquiv_projectivePlaneP1_rp2Six`, `AbstractSimplicialComplex.exists_isSurfaceTriangulation_and_not_fin_three`.

**Sources**: [Mohar & Thomassen 2001](https://openalex.org/W594463866), *Graphs on Surfaces*; [Barnette 1982](https://doi.org/10.1016/0095-8956(82)90041-7), *Generating the triangulations of the projective plane*; [Brehm & Kühnel 1987](https://doi.org/10.1016/0040-9383(87)90042-5), *Combinatorial manifolds with few vertices*; Hatcher 2002, *Algebraic topology*


### Order-Free Combinatorial Orientability, Surface Types, and the Euler Bound

`PaperLib.AlgebraicTopology.SimplicialComplex.SurfaceTriangulation.Orientability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/SurfaceTriangulation/Orientability.lean) · 21 public theorems · 9 definitions · 733 lines

Order-free combinatorial orientability for abstract simplicial complexes, its equivalence with `IsOrientablePseudomanifold 2` on linearly ordered surface triangulations, combinatorial surface-type predicates (sphere, disk, projective plane, Möbius band, torus), and the (Lean with standard axioms) spanning-tree/dual-graph proof that every closed surface triangulation satisfies $\chi(K) \le 2$.

**Main declarations**

- `AbstractSimplicialComplex.IsCombinatoriallyOrientable`, `AbstractSimplicialComplex.isCombinatoriallyOrientable_iff_isOrientablePseudomanifold`.
- `AbstractSimplicialComplex.IsSphereTriangulation`, `AbstractSimplicialComplex.IsDiskTriangulation`, `AbstractSimplicialComplex.IsProjectivePlaneTriangulation`, `AbstractSimplicialComplex.IsMobiusBandTriangulation`, `AbstractSimplicialComplex.IsTorusTriangulation`.
- `AbstractSimplicialComplex.IsClosedSurfaceTriangulation.eulerChar_le_two`.

**Literature-linked results**

- *theorem, exact match* — Coherent triangle-orientation characterization of orientability for combinatorial surfaces and spanning-tree / dual-graph proof that every closed surface triangulation has Euler characteristic χ ≤ 2. (3 declarations; Mohar & Thomassen 2001; Munkres 1984)

**Sources**: [Mohar & Thomassen 2001](https://openalex.org/W594463866), *Graphs on Surfaces*; [Munkres 1984](https://zbmath.org/0673.55001), *Elements of algebraic topology*; Hatcher 2002, *Algebraic topology*


### Patch Restoration and Patch Removal on Surface Triangulations

`PaperLib.AlgebraicTopology.SimplicialComplex.SurfaceTriangulation.Patch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/SurfaceTriangulation/Patch.lean) · 36 public theorems · 8 definitions · 1,330 lines

Combinatorial patch restoration $T \mapsto T^*$ (`patchCone`) and patch removal $R \mapsto R - p$ (`vertexDelete`) on `AbstractSimplicialComplex`, round-trip simplicial equivalences, and preservation of Euler characteristic, combinatorial orientability, and surface type.

**Main declarations**

- Boundary helpers: `oneSkeleton_pseudomanifoldBoundary_adj_iff`, `mem_vertices_pseudomanifoldBoundary_iff`, `IsSurfaceTriangulation.isBoundaryEdge_iff_vertexLink_deg_one`, `IsSurfaceTriangulation.isBoundaryVertex_iff_exists_isBoundaryEdge`, `IsSurfaceTriangulation.isBoundaryVertex_iff_mem_vertices_pseudomanifoldBoundary`.
- `patchCone`, `patchConeEquiv`, `IsOncePuncturedSurfaceTriangulation.isClosedSurfaceTriangulation_patchCone`, `IsOncePuncturedSurfaceTriangulation.eulerChar_patchCone`, `IsOncePuncturedSurfaceTriangulation.isCombinatoriallyOrientable_patchCone_iff`, `IsMobiusBandTriangulation.isProjectivePlaneTriangulation_patchCone`, `IsDiskTriangulation.isSphereTriangulation_patchCone`.
- `vertexDelete`, `vertexDeleteEquiv`, `vertexDeletePatchConeEquiv`, `patchConeVertexDeleteEquiv`, `IsClosedSurfaceTriangulation.isBoundaryEdge_vertexDelete_iff`, `IsClosedSurfaceTriangulation.isOncePuncturedSurfaceTriangulation_vertexDelete`, `IsClosedSurfaceTriangulation.eulerChar_vertexDelete`, `IsClosedSurfaceTriangulation.isCombinatoriallyOrientable_vertexDelete_iff`, `IsProjectivePlaneTriangulation.isMobiusBandTriangulation_vertexDelete`, `IsSphereTriangulation.isDiskTriangulation_vertexDelete`.
- Witnesses: `exists_patchCone_isClosedSurfaceTriangulation_and_not`, `exists_vertexDelete_isOncePuncturedSurfaceTriangulation_and_not`.

**Literature-linked results**

- *theorem, close match* — Mutual inverse correspondence (up to simplicial equivalence) between once-punctured surface triangulations and pointed closed surface triangulations via boundary coning and star deletion, relating χ, orientability, S² ↔ D², and ℝP² ↔ Möbius band. (6 declarations; Mohar & Thomassen 2001; Barnette & Edelson 1989)

**Sources**: [Mohar & Thomassen 2001](https://openalex.org/W594463866), *Graphs on Surfaces*; [Barnette & Edelson 1989](https://doi.org/10.1007/bf02764905), *All 2-manifolds have finitely many minimal triangulations*


### Pylonic Patch Structure on Surface Triangulations

`PaperLib.AlgebraicTopology.SimplicialComplex.SurfaceTriangulation.Pylonic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/SurfaceTriangulation/Pylonic.lean) · 6 public theorems · 0 definitions · 286 lines

Characterization of combinatorially irreducible once-punctured surface triangulations with $\chi(K) \le 0$ via patch restoration `patchCone` and patch removal `vertexDelete`, including the incidence of every combinatorial cable of $K^*$ on the central patch vertex `none` and uniqueness of the pylonic vertex when $K^*$ has at least two distinct combinatorial cables.

**Main declarations**

- Inside `AbstractSimplicialComplex.IsOncePuncturedSurfaceTriangulation`: `patchCone_cable_incident_none`, `isPylonicVertex_none_of_not_irreducible`, `isPylonicVertex_iff_eq_none_of_two_cables`, `isCombinatoriallyIrreducible_iff_patchCone`.
- Inside `AbstractSimplicialComplex.IsClosedSurfaceTriangulation`: `irreducible_vertexDelete_of_irreducible`, `irreducible_vertexDelete_of_isPylonicVertex`.

**Literature-linked results**

- *theorem, close match* — Characterization of edge-contraction irreducibility on once-punctured surface triangulations in terms of contractible edges incident to the coned boundary apex in the closed completion. (3 declarations; Barnette & Edelson 1989; Mohar & Thomassen 2001)

**Sources**: [Mohar & Thomassen 2001](https://openalex.org/W594463866), *Graphs on Surfaces*; [Barnette & Edelson 1989](https://doi.org/10.1007/bf02764905), *All 2-manifolds have finitely many minimal triangulations*


### Edge-Shrink Reconstruction, Corner-Split Invariance, and Cable Propagation

`PaperLib.AlgebraicTopology.SimplicialComplex.SurfaceTriangulation.ShrinkReconstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/SurfaceTriangulation/ShrinkReconstruction.lean) · 6 public theorems · 5 definitions · 1,191 lines

Reconstruction and invariance theorems connecting edge shrinking and corner splitting on closed surface triangulations:

- **Shrink-split inverse reconstruction (`sp ∘ sh ≃ id`)**: shrinking a combinatorial cable `{a, b}` of a closed surface triangulation `K` produces a triangulation `K'` such that `K` is simplicially equivalent to a corner split of `K'` at the contracted vertex `⟨a, hab⟩`.
- **Corner-split symmetry, arc-choice invariance, and equivalence transport**: swapping the two split vertices `some v ↔ none` corresponds to complementing the link arc `E₁`; any two link arcs between `u` and `w` in a link cycle yield simplicially equivalent corner splits; and simplicial equivalences transport `IsLinkArc` and `cornerSplit`.
- **Disjoint-cables propagation (`HasDisjointCables`)**: if shrinking a combinatorial cable `{a, b}` of a closed surface triangulation `K` yields a complex with vertex-disjoint combinatorial cables, then `K` itself has vertex-disjoint combinatorial cables; consequently, corner splitting preserves `HasDisjointCables`.

**Main declarations**

- `AbstractSimplicialComplex.IsClosedSurfaceTriangulation.exists_cornerSplit_equiv_of_edgeShrink`.
- `AbstractSimplicialComplex.cornerSplit_simplicialEquiv_swap`, `AbstractSimplicialComplex.cornerSplit_simplicialEquiv_of_isLinkArc`, `AbstractSimplicialComplex.cornerSplit_congr_simplicialEquiv`.
- `AbstractSimplicialComplex.IsClosedSurfaceTriangulation.hasDisjointCables_of_edgeShrink`, `AbstractSimplicialComplex.IsClosedSurfaceTriangulation.hasDisjointCables_cornerSplit`.

**Literature-linked results**

- *theorem, exact match* — Contracting a shrinkable edge on a closed surface triangulation is inverted up to simplicial isomorphism by vertex splitting at the contracted vertex. (3 declarations; Barnette 1982; Barnette & Edelson 1989; Mohar & Thomassen 2001)

**Sources**: [Barnette 1982](https://doi.org/10.1016/0095-8956(82)90041-7), *Generating the triangulations of the projective plane*; [Barnette & Edelson 1989](https://doi.org/10.1007/bf02764905), *All 2-manifolds have finitely many minimal triangulations*; [Mohar & Thomassen 2001](https://openalex.org/W594463866), *Graphs on Surfaces*


### Shrinkability and Combinatorial Cables on Surface Triangulations

`PaperLib.AlgebraicTopology.SimplicialComplex.SurfaceTriangulation.Shrinkability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/SurfaceTriangulation/Shrinkability.lean) · 7 public theorems · 0 definitions · 1,284 lines

Preservation of closed and once-punctured surface triangulations and combinatorial orientability under shrinking a combinatorial cable, together with the fundamental shrinkability characterizations equating shrinkable edges with combinatorial cables for both closed and once-punctured surface triangulations.

**Main declarations**

- `IsSurfaceTriangulation.isNonCollidingShrink_of_isCombinatorialCable`, `IsClosedSurfaceTriangulation.edgeShrink_of_isCombinatorialCable`, `IsOncePuncturedSurfaceTriangulation.edgeShrink_of_isCombinatorialCable`, `IsSurfaceTriangulation.edgeShrink_isCombinatoriallyOrientable_iff`.
- `IsClosedSurfaceTriangulation.isCombinatorialCable_of_edgeShrink`, `IsClosedSurfaceTriangulation.isShrinkableClosed_iff_isCombinatorialCable`, `IsOncePuncturedSurfaceTriangulation.isShrinkable_iff_isCombinatorialCable`.

**Literature-linked results**

- *theorem, close match* — Link-chord / nonfacial-3-cycle characterization of edges whose contraction preserves the combinatorial surface triangulation and orientability. (3 declarations; Barnette 1982; Barnette & Edelson 1989; Mohar & Thomassen 2001)

**Sources**: [Barnette 1982](https://doi.org/10.1016/0095-8956(82)90041-7), *Generating the triangulations of the projective plane*; [Barnette & Edelson 1989](https://doi.org/10.1007/bf02764905), *All 2-manifolds have finitely many minimal triangulations*; [Mohar & Thomassen 2001](https://openalex.org/W594463866), *Graphs on Surfaces*


### Vertex-Splitting Core and Link Surgery on Surface Triangulations

`PaperLib.AlgebraicTopology.SimplicialComplex.SurfaceTriangulation.SplitCore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/SurfaceTriangulation/SplitCore.lean) · 45 public theorems · 8 definitions · 1,401 lines

Shared $1$-dimensional link-surgery lemmas, corner and link-decomposition definitions, and the unified vertex-splitting complex `AbstractSimplicialComplex.splitComplex` underlying both `cornerSplit` and `truncatedCornerSplit` on `Option ι`.

**Main declarations**

- Link surgery: `AbstractSimplicialComplex.mem_vertices_iff_exists_adj`, `AbstractSimplicialComplex.embL`, `embL_adj`, `embL_pure`, `emb_core`, `embL_endpoints`, `isLinkCycle_of_emb`, `isLinkPath_of_emb`, `isLinkPath_singleEdge`, `isLinkCycle_closeLinkPath`, `isLinkPath_attachEdge`, `isLinkCycle_splitVertex`, `isLinkPath_splitVertex`, `isLinkCycle_subdivideEdge`.
- Corners and splits: `AbstractSimplicialComplex.IsCorner`, `AbstractSimplicialComplex.IsTruncatedCorner`, `AbstractSimplicialComplex.IsLinkArc`, `AbstractSimplicialComplex.IsTruncatedLinkSplit`, `AbstractSimplicialComplex.cornerSplit`, `AbstractSimplicialComplex.truncatedCornerSplit`.
- Unified splitting core: `AbstractSimplicialComplex.splitComplex`, `cornerSplit_eq_splitComplex`, `truncatedCornerSplit_eq_splitComplex`, `mem_splitComplex_none_v_t`, `mem_splitComplex_none_xy`, `mem_splitComplex_v_xy`, `mem_splitComplex_xyz`, `splitComplex_vertexLink_isPure_one`, `splitComplex_connected`, `splitComplex_faceCount_two`, `splitComplex_orientable_mp`, `orient_along_walk`.

**Sources**: [Barnette 1982](https://doi.org/10.1016/0095-8956(82)90041-7), *Generating the triangulations of the projective plane*; [Barnette & Edelson 1989](https://doi.org/10.1007/bf02764905), *All 2-manifolds have finitely many minimal triangulations*; [Mohar & Thomassen 2001](https://openalex.org/W594463866), *Graphs on Surfaces*


### Steinitz–Barnette Uniqueness on $S^2$ and Closed-Triangulation Rigidity

`PaperLib.AlgebraicTopology.SimplicialComplex.SurfaceTriangulation.SteinitzSphere` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/SurfaceTriangulation/SteinitzSphere.lean) · 9 public theorems · 4 definitions · 545 lines

Combinatorial irreducibility of the canonical model triangulations $S^2_4$, $P_1$, and $P_2$, Steinitz–Barnette uniqueness of the combinatorially irreducible $2$-sphere triangulation $S^2_4$, non-separation of nonfacial $3$-cycles in irreducible $\chi = 1$ triangulations, and simplicial rigidity of injective facet-preserving maps out of closed model triangulations.

**Main declarations**

- `AbstractSimplicialComplex.isCombinatoriallyIrreducible_sphereTetrahedron`, `AbstractSimplicialComplex.isCombinatoriallyIrreducible_projectivePlaneP1`, `AbstractSimplicialComplex.isCombinatoriallyIrreducible_projectivePlaneP2`.
- Inside `AbstractSimplicialComplex.IsClosedSurfaceTriangulation`:
- `exists_cable_avoiding_triangle_of_eulerChar_eq_two`: facial-avoiding cable existence on sphere triangulations with at least five vertices.
- `exists_equiv_sphereTetrahedron_of_irreducible`: Steinitz–Barnette uniqueness of the irreducible $2$-sphere triangulation $S^2_4$.
- `cutDualGraph_connected_of_eulerChar_eq_one`: in any combinatorially irreducible closed surface triangulation with $\chi(K) = 1$, cutting along a nonfacial triangle leaves `cutDualGraph` connected.
- `nonempty_simplicialEquiv_ofTriangles_of_injective`, `nonempty_equiv_projectivePlaneP1_of_injective`, `nonempty_equiv_projectivePlaneP2_of_injective`: facet-preserving injective vertex maps from closed model triangulations into closed surface triangulations induce simplicial equivalences.

**Literature-linked results**

- *theorem, exact match* — Steinitz's theorem that the tetrahedron S²₄ is the unique irreducible triangulation of the 2-sphere (χ = 2), together with combinatorial irreducibility of Barnette's ℝP² models P₁ and P₂. (4 declarations; Grünbaum 2003; Barnette 1982; Mohar & Thomassen 2001)

**Sources**: [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Barnette 1982](https://doi.org/10.1016/0095-8956(82)90041-7), *Generating the triangulations of the projective plane*; [Mohar & Thomassen 2001](https://openalex.org/W594463866), *Graphs on Surfaces*


### Truncated Corner Splitting on Surface Triangulations

`PaperLib.AlgebraicTopology.SimplicialComplex.SurfaceTriangulation.TruncatedSplit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/SurfaceTriangulation/TruncatedSplit.lean) · 13 public theorems · 9 definitions · 1,148 lines

Combinatorial boundary vertex splitting (`truncatedCornerSplit`) along `IsTruncatedLinkSplit`: boundary-edge creation, preservation of surface / once-punctured / Möbius / disk triangulations, Euler characteristic, orientability, right-inverse equivalence ($\mathrm{sh} \circ \mathrm{sp} \simeq \mathrm{id}$), and `Fin 3` witnesses.

**Main declarations**

- `isBoundaryEdge_truncatedCornerSplit`, `edgeShrinkTruncatedCornerSplitEquiv`, `IsSurfaceTriangulation.isSurfaceTriangulation_truncatedCornerSplit`, `IsOncePuncturedSurfaceTriangulation.truncatedCornerSplit`, `IsSurfaceTriangulation.eulerChar_truncatedCornerSplit`, `isCombinatoriallyOrientable_truncatedCornerSplit_iff`, `IsOncePuncturedSurfaceTriangulation.isMobiusBand_truncatedCornerSplit_iff`, `IsMobiusBandTriangulation.isMobiusBandTriangulation_truncatedCornerSplit`, `IsDiskTriangulation.isDiskTriangulation_truncatedCornerSplit`, `exists_isTruncatedLinkSplit_fin_three`, `exists_isTruncatedCorner_and_not_fin_three`.

**Literature-linked results**

- *theorem, close match* — Boundary vertex splitting along a link path in a surface triangulation with boundary preserves surface topology, Euler characteristic, and orientability, with boundary edge contraction as left inverse. (5 declarations; Mohar & Thomassen 2001; Barnette & Edelson 1989)

**Sources**: [Mohar & Thomassen 2001](https://openalex.org/W594463866), *Graphs on Surfaces*; [Barnette & Edelson 1989](https://doi.org/10.1007/bf02764905), *All 2-manifolds have finitely many minimal triangulations*


### Simplicial Suspension and the Simplicial Suspension Isomorphism

`PaperLib.AlgebraicTopology.SimplicialComplex.SuspensionHomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/SuspensionHomology.lean) · 4 public theorems · 18 definitions · 752 lines

This module constructs the simplicial suspension `K.suspension` on `AbstractSimplicialComplex` and establishes the simplicial suspension isomorphism in canonical reduced simplicial homology and `ℤ`-indexed augmented simplicial homology over an arbitrary ring `R`, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `AbstractSimplicialComplex.suspension`: simplicial suspension `ΣK` of an abstract simplicial complex `K` on `Bool ⊕ ι`.

**Main results**

- `AbstractSimplicialComplex.suspension_def`, `AbstractSimplicialComplex.suspension_toPreAbstractSimplicialComplex`, `AbstractSimplicialComplex.mem_suspension_iff`: definitional equation and face membership characterization for `AbstractSimplicialComplex.suspension`.
- `AbstractSimplicialComplex.subsingleton_reducedSimplicialHomology_suspension_zero`: vanishing of degree-`0` canonical reduced simplicial homology for the suspension of a nonempty complex.
- `AbstractSimplicialComplex.reducedSimplicialHomologySuspensionSucc`: canonical simplicial suspension isomorphism `H̃_{k+1}(ΣK; R) ≃ₗ[R] H̃_k(K; R)` for all `k : ℕ`.
- `AbstractSimplicialComplex.augmentedSimplicialHomologySuspensionEquiv`: `ℤ`-indexed augmented simplicial suspension isomorphism `H̃_k(ΣK; R) ≃ₗ[R] H̃_{k-1}(K; R)` for nonempty `ι` and all `k : ℕ`.

**Sources**: Hatcher 2002, *Algebraic topology*; [Munkres 2018](https://doi.org/10.1201/9780429493911), *Elements of Algebraic Topology*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*; [Kozlov 2008](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*; [Eilenberg & Steenrod 1952](https://doi.org/10.1515/9781400877492), *Foundations of Algebraic Topology*


### Closed Face Subspaces and the Bajmóczy–Bárány Topological Radon Theorem

`PaperLib.AlgebraicTopology.SimplicialComplex.TopologicalRadon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/TopologicalRadon.lean) · 19 public theorems · 5 definitions · 605 lines

This module develops closed face subspaces `AbstractSimplicialComplex.closedSimplex` inside weak geometric realizations `K.Realization` and proves the Bajmóczy–Bárány Topological Radon Theorem (1979) under standard Lean axioms, together with all-dimension vertex-bound sharpness witnesses and a concrete `d = 1` non-vacuity witness.

**Main definitions**

- All public declarations live in `namespace AbstractSimplicialComplex`:
- `closedSimplex`, `closedSimplex_def`, `mem_closedSimplex_iff`: closed face subspaces `{x | x.1.support ⊆ σ}` in `K.Realization`.

**Main results**

- `closedSimplex_empty`, `closedSimplex_mono`, `closedSimplex_inter`, `disjoint_closedSimplex`, `range_faceInclusion_eq_closedSimplex`, `closedSimplex_nonempty_of_mem`, `isClosed_closedSimplex`, `isCompact_closedSimplex`, `closedSimplex_top_univ`: monotonicity, disjointness, closedness, and compactness of closed face subspaces.
- `topological_radon_eq_support`, `topological_radon`, `topological_radon_inter_nonempty`, `topological_radon_fin`, `topological_radon_finrank`: Bajmóczy–Bárány Topological Radon Theorem for continuous maps out of finite simplices into `EuclideanSpace ℝ (Fin d)` and finite-dimensional real normed spaces.
- `exists_continuous_injective_top_fin_succ`, `not_topological_radon_fin_succ`, `exists_topological_radon_witness_one`: all-dimension sharpness of the vertex bound `d + 2` and a concrete `d = 1` non-vacuity witness.

**Sources**: [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [Kozlov 2008](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*; [Munkres 2018](https://doi.org/10.1201/9780429493911), *Elements of Algebraic Topology*; [Bajmóczy & Bárány 1979](https://doi.org/10.1007/bf01896131), *On a common generalization of Borsuk's and Radon's theorem*


### Combinatorial Boundaries, Stellar Euler Invariance, and Closed Manifold Boundaries

`PaperLib.AlgebraicTopology.SimplicialComplex.TriangulatedManifold.CombinatorialBoundary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/TriangulatedManifold/CombinatorialBoundary.lean) · 26 public theorems · 2 definitions · 1,262 lines

Stellar-subdivision and relabeling invariance of the combinatorial Euler characteristic, reflection of combinatorial balls under injective relabelings, face-link permanence for combinatorial balls and combinatorial manifolds, weak pseudomanifold structure of combinatorial manifolds, commutation of pseudomanifold boundaries with links and stellar subdivisions, the combinatorial $(m - 1)$-sphere boundary theorem for combinatorial $m$-balls ($m \ge 1$), and the closed $(d - 1)$-manifold structure of $\partial_d K$ ($\partial_{d - 1}(\partial_d K) = \bot$). All results are proved unconditionally under standard Lean axioms.

**Main results**

- Inside `PaperLib.PreAbstractSimplicialComplex`:
- `eulerChar_stellarSubdivision`, `StellarEquivalent.eulerChar_eq`, `StellarEquivalentUpToRelabeling.eulerChar_eq`, `IsCombinatorialBall.eulerChar_eq_one`, `IsCombinatorialSphere.eulerChar_eq`: invariance of `eulerChar` under stellar subdivisions and intrinsic stellar equivalence, with Euler characteristics of combinatorial balls and spheres.
- `IsCombinatorialBall.of_map`, `isCombinatorialBall_map_iff`, `IsCombinatorialBall.link_isCombinatorialSphere_or_isCombinatorialBall`, `IsCombinatorialBall.isCombinatorialManifold`, `IsCombinatorialManifold.link_isCombinatorialSphere_or_isCombinatorialBall`: relabeling reflection for combinatorial balls and face-link permanence for combinatorial balls and combinatorial manifolds.
- `IsCombinatorialManifold.isWeakPseudomanifold`, `IsCombinatorialBall.isWeakPseudomanifold`, `link_pseudomanifoldBoundary_eq`, `map_pseudomanifoldBoundary`, `pseudomanifoldBoundary_stellarSubdivision`, `pseudomanifoldBoundary_stellarSubdivision_of_notMem`, `IsCombinatorialBall.isCombinatorialSphere_pseudomanifoldBoundary`, `IsCombinatorialManifold.mem_pseudomanifoldBoundary_iff_isCombinatorialBall_link`, `IsCombinatorialManifold.notMem_pseudomanifoldBoundary_iff_isCombinatorialSphere_link`, `IsCombinatorialManifold.isCombinatorialManifold_pseudomanifoldBoundary`, `IsCombinatorialManifold.pseudomanifoldBoundary_pseudomanifoldBoundary`, `IsCombinatorialManifold.isClosedWeakPseudomanifold_pseudomanifoldBoundary`: weak pseudomanifold structure, boundary--link commutation, spherical boundaries of balls, boundary vs. interior face-link classification, and closed combinatorial manifold structure of $\partial_d K$.
- Inside `PaperLib.AbstractSimplicialComplex`:
- `isWeakPseudomanifold_of_isCombinatorialManifold`, `isCombinatorialManifold_pseudomanifoldBoundary`, `pseudomanifoldBoundary_pseudomanifoldBoundary`, `isClosedWeakPseudomanifold_pseudomanifoldBoundary`: abstract simplicial complex lifts.

**Literature-linked results**

- *theorem, exact match* — Stellar-equivalence invariance of Euler characteristic, link permanence in PL balls/manifolds, and d(dM) = emptyset for combinatorial manifolds. (7 declarations; Rourke & Sanderson 1972)

**Sources**: [Rourke & Sanderson 1972](https://doi.org/10.1007/978-3-642-81735-9), *Introduction to Piecewise-Linear Topology*; [Galewski & Stern 1980](https://doi.org/10.2307/1971215), *Classification of Simplicial Triangulations of Topological Manifolds*


### Face-Link Homology and Combinatorial Link Euler Characteristics of Triangulated Manifolds

`PaperLib.AlgebraicTopology.SimplicialComplex.TriangulatedManifold.LinkHomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/TriangulatedManifold/LinkHomology.lean) · 30 public theorems · 24 definitions · 1,276 lines

Local homology desuspension across Cartesian products with $\mathbb{R}$, general-coefficient local homology manifold points, radial product decompositions of punctured open vertex stars, and the Lefschetz--Galewski--Stern face-link homology theorem under standard Lean axioms: in any finite simplicial triangulation of a topological $d$-manifold (or homology $d$-manifold), the underlying complex is pure of dimension $d$, every proper $n$-face link has the reduced and ordinary singular homology of $S^{d - n - 1}$, and every $n$-face link has combinatorial Euler characteristic $1 - (-1)^{d + n}$.

**Main definitions**

- `PaperLib.TopologicalSpace.IsLocalHomologyManifoldAt`: `R`-coefficient local homology `d`-manifold point predicate (`H_d(X, X \ {x}; R) ≅ R` and `H_k(X, X \ {x}; R) = 0` for `k ≠ d`).
- `PaperLib.TopologicalSpace.iooZeroOneHomeomorphReal`: explicit radial homeomorphism `(0, 1) ≃ₜ ℝ`.
- `PaperLib.PreAbstractSimplicialComplex.activeComplexMapRealizationHomeomorph`: homeomorphism between realizations of active-vertex complexes induced by an injective vertex map.
- `PaperLib.AbstractSimplicialComplex.puncturedOpenStarHomeomorph`: radial homeomorphism `st°_|K|(v) \ {v} ≃ₜ L_v × (0, 1)` on punctured open vertex stars.
- `PaperLib.AbstractSimplicialComplex.geometricLinkHomeomorphActiveComplex`: homeomorphism between the geometric vertex link `K.geometricLink v` and `|(link K {v}).activeComplex|`.
- `PaperLib.AbstractSimplicialComplex.puncturedOpenStarHomeomorphLinkProdReal`: radial product decomposition `st°_|K|(v) \ {v} ≃ₜ |(link K {v}).activeComplex| × ℝ`.

**Main results**

- `PaperLib.TopologicalSpace.isZero_localHomology_prod_real_zero`, `PaperLib.TopologicalSpace.localHomologyProdRealSuccIso`, `PaperLib.TopologicalSpace.not_isHomologyInteriorPoint_prod_real_zero`, `PaperLib.TopologicalSpace.isHomologyInteriorPoint_prod_real_iff`: local homology desuspension across `Y × ℝ` via relative Mayer--Vietoris on half-rays.
- `PaperLib.TopologicalSpace.isLocalHomologyManifoldAt_def`, `PaperLib.TopologicalSpace.isLocalHomologyManifoldAt_iff`, `PaperLib.TopologicalSpace.IsLocalHomologyManifoldAt.eq_of_not_isZero`, `PaperLib.Topology.IsOpenEmbedding.isLocalHomologyManifoldAt_iff`, `PaperLib.Homeomorph.isLocalHomologyManifoldAt_iff`, `PaperLib.TopologicalSpace.not_isLocalHomologyManifoldAt_prod_real_zero`, `PaperLib.TopologicalSpace.isLocalHomologyManifoldAt_prod_real_iff`, `PaperLib.TopologicalSpace.isLocalHomologyManifoldAt_ulift_int_iff`, `PaperLib.TopologicalSpace.isLocalHomologyManifoldAt_of_openPartialHomeomorph`, `PaperLib.TopologicalSpace.isLocalHomologyManifoldAt_of_chartedSpace`, `PaperLib.TopologicalSpace.isLocalHomologyManifoldAt_realization_of_homeomorph_chartedSpace`: invariance, desuspension, integral specialization, and chart properties of `IsLocalHomologyManifoldAt`.
- `PaperLib.PreAbstractSimplicialComplex.finite_faces_activeComplex`, `PaperLib.PreAbstractSimplicialComplex.eulerChar_activeComplex`, `PaperLib.AbstractSimplicialComplex.finite_vertices_of_finite_faces`, `PaperLib.AbstractSimplicialComplex.contractibleSpace_openStarRealization`: finiteness and Euler preservation for active-vertex complexes and contractibility of open vertex stars.
- `PaperLib.AbstractSimplicialComplex.localHomologyVertexSuccIsoReducedLink`, `PaperLib.AbstractSimplicialComplex.link_singleton_eq_bot_of_isLocalHomologyManifoldAt_zero`, `PaperLib.AbstractSimplicialComplex.link_singleton_ne_bot_of_isLocalHomologyManifoldAt_succ`, `PaperLib.AbstractSimplicialComplex.isLocalHomologyManifoldAt_link_singleton_of_succ`, `PaperLib.AbstractSimplicialComplex.reducedSingularHomologyVertexLinkIsoSphere`, `PaperLib.AbstractSimplicialComplex.singularHomologyVertexLinkIsoSphere`: vertex-link local homology inheritance and sphere homology.
- `PaperLib.AbstractSimplicialComplex.isPure_of_isLocalHomologyManifoldAt`, `PaperLib.AbstractSimplicialComplex.card_le_of_isLocalHomologyManifoldAt`, `PaperLib.AbstractSimplicialComplex.link_ne_bot_of_isLocalHomologyManifoldAt`, `PaperLib.AbstractSimplicialComplex.isLocalHomologyManifoldAt_link_of_lt`, `PaperLib.AbstractSimplicialComplex.reducedSingularHomologyLinkIsoSphere`, `PaperLib.AbstractSimplicialComplex.singularHomologyLinkIsoSphere`, `PaperLib.AbstractSimplicialComplex.isPure_of_homeomorph_chartedSpace`, `PaperLib.AbstractSimplicialComplex.reducedSingularHomologyLinkIsoSphereOfChartedSpace`, `PaperLib.AbstractSimplicialComplex.singularHomologyLinkIsoSphereOfChartedSpace`, `PaperLib.AbstractSimplicialComplex.eulerChar_link_of_homeomorph_chartedSpace`, `PaperLib.AbstractSimplicialComplex.isPure_of_homeomorph_isHomologyManifold`, `PaperLib.AbstractSimplicialComplex.reducedSingularHomologyLinkIsoSphereOfIsHomologyManifold`, `PaperLib.AbstractSimplicialComplex.singularHomologyLinkIsoSphereOfIsHomologyManifold`: the Galewski--Stern face-link homology theorem, purity, and exact link Euler characteristics for triangulated topological and homology manifolds.
- `PaperLib.AbstractSimplicialComplex.eulerChar_link_standardSuccSimplexBoundary`, `PaperLib.AbstractSimplicialComplex.not_exists_homeomorph_chartedSpace_top_fin_succ`: boundary-simplex link Euler characteristic and non-triangulability of a closed simplex of dimension `≥ 1`.

**Literature-linked results**

- *theorem, exact match* — Local homology manifold points, radial homeomorphism of punctured vertex stars, and isomorphism between link reduced homology and spheres. (5 declarations; Munkres 2018; Galewski & Stern 1980)
- *theorem, exact match* — Purity of triangulated topological manifolds, local homology manifold preservation on links, and chi(|Lk(sigma)|) = 1 + (-1)^{n - |sigma|}. (4 declarations; Munkres 2018; Galewski & Stern 1980)

**Sources**: [Munkres 2018](https://doi.org/10.1201/9780429493911), *Elements of Algebraic Topology*; [Galewski & Stern 1980](https://doi.org/10.2307/1971215), *Classification of Simplicial Triangulations of Topological Manifolds*


### Semi-Eulerian Structure and Boundary Reciprocity for Triangulated and Combinatorial Manifolds

`PaperLib.AlgebraicTopology.SimplicialComplex.TriangulatedManifold.ManifoldSemiEulerian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/TriangulatedManifold/ManifoldSemiEulerian.lean) · 9 public theorems · 0 definitions · 379 lines

Bridge uniting the enumerative Dehn--Sommerville theory of semi-Eulerian complexes, the face-link and pseudomanifold boundary theory of combinatorial manifolds, and the Galewski--Stern link homology of triangulated manifolds under standard Lean axioms:

- every finite triangulation of a closed topological $d$-manifold (or division-ring local homology $d$-manifold) is semi-Eulerian of dimension $d$, forcing $\chi(K) = \chi(M) = 0$ in odd dimension $d$;
- every finite closed combinatorial $d$-manifold ($\partial_d K = \bot$) is semi-Eulerian of dimension $d$, and for $d \ge 1$ the boundary $\partial_d K$ of any finite combinatorial $d$-manifold is semi-Eulerian of dimension $d - 1$, forcing $\chi(\partial_d K) = 0$ for all even $d \in \mathbb{N}$;
- every finite combinatorial $d$-manifold ($d \in \mathbb{N}$) satisfies Grünbaum--Macdonald boundary polynomial reciprocity relative to $\partial_d K$.

**Main results**

- Inside `PaperLib.AbstractSimplicialComplex`:
- `isSemiEulerian_of_isLocalHomologyManifoldAt`, `isSemiEulerian_of_homeomorph_chartedSpace`, `toPreAbstractSimplicialComplex_isSemiEulerian_of_homeomorph_chartedSpace`, `eulerChar_eq_zero_of_homeomorph_chartedSpace_of_odd`: semi-Eulerian structure and odd-dimensional Euler vanishing for triangulated manifolds.
- Inside `PaperLib.TopologicalSpace`:
- `eulerChar_eq_zero_of_homeomorph_chartedSpace_of_odd`: topological odd-dimensional Euler vanishing for finite-triangulated manifolds.
- Inside `PaperLib.PreAbstractSimplicialComplex`:
- `IsCombinatorialManifold.isSemiEulerian_of_pseudomanifoldBoundary_eq_bot`, `IsCombinatorialManifold.isSemiEulerian_pseudomanifoldBoundary`, `IsCombinatorialManifold.eulerChar_pseudomanifoldBoundary_eq_zero_of_even`: semi-Eulerian structure of closed combinatorial manifolds and manifold boundaries, with even-dimensional boundary Euler vanishing.
- `IsCombinatorialManifold.sum_faceCount_neg_one_sub_X_pow`: Grünbaum--Macdonald boundary polynomial reciprocity for finite combinatorial $d$-manifolds.

**Literature-linked results**

- *theorem, exact match* — Triangulated homology/topological manifolds are semi-Eulerian, chi(M) = 0 in odd dimensions, and relative Dehn-Sommerville boundary reciprocity for PL manifolds. (6 declarations; Klee 1964; Novik & Swartz 2009; Galewski & Stern 1980)

**Sources**: [Klee 1964](https://doi.org/10.4153/cjm-1964-053-0), *A Combinatorial Analogue of Poincaré's Duality Theorem*; [Galewski & Stern 1980](https://doi.org/10.2307/1971215), *Classification of Simplicial Triangulations of Topological Manifolds*; [Novik & Swartz 2009](https://doi.org/10.1007/s00454-009-9187-x), *Applications of Klee’s Dehn–Sommerville Relations*


### Semi-Eulerian Simplicial Complexes and Dehn–Sommerville Reciprocity

`PaperLib.AlgebraicTopology.SimplicialComplex.TriangulatedManifold.SemiEulerian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/TriangulatedManifold/SemiEulerian.lean) · 32 public theorems · 3 definitions · 836 lines

Semi-Eulerian simplicial precomplexes and abstract simplicial complexes of dimension $d$, comparison with Eulerian sphere complexes, the coface generating-polynomial identity, Grünbaum–Macdonald relative polynomial reciprocity in the presence of a boundary subcomplex, Klee's combinatorial Poincaré Euler vanishing in odd dimension, Novik–Swartz $h$-polynomial and $h$-vector reciprocity, the codimension-one ridge identity $2 f_{d - 1}(K) = (d + 1) f_d(K)$, and concrete separation witnesses, formalized under standard Lean axioms.

**Main definitions**

- `PaperLib.PreAbstractSimplicialComplex.IsSemiEulerian`: semi-Eulerian predicate for simplicial precomplexes of dimension `d` (finite faces, pure of dimension `d`, and `χ(\mathrm{lk}_K(σ)) = 1 - (-1)^{d + n}` for every `n`-face `σ`).
- `PaperLib.AbstractSimplicialComplex.IsSemiEulerian`: semi-Eulerian predicate for abstract simplicial complexes of dimension `d` via the underlying precomplex.
- `PaperLib.PreAbstractSimplicialComplex.disjointTwoSpheres`: vertex-disjoint union of two tetrahedral `2`-spheres on `Fin 4 ⊕ Fin 4`.

**Main results**

- `PaperLib.PreAbstractSimplicialComplex.isSemiEulerian_def`, `PaperLib.PreAbstractSimplicialComplex.isSemiEulerian_iff`, `PaperLib.PreAbstractSimplicialComplex.IsSemiEulerian.finite_faces`, `PaperLib.PreAbstractSimplicialComplex.IsSemiEulerian.isPure`, `PaperLib.PreAbstractSimplicialComplex.IsSemiEulerian.eulerChar_link`, `PaperLib.PreAbstractSimplicialComplex.IsSemiEulerian.card_le`, `PaperLib.PreAbstractSimplicialComplex.IsSemiEulerian.dimension_eq`, `PaperLib.PreAbstractSimplicialComplex.isSemiEulerian_iff_one_sub_eulerChar_link`, `PaperLib.PreAbstractSimplicialComplex.IsSemiEulerian.one_sub_eulerChar_link`, `PaperLib.PreAbstractSimplicialComplex.isSemiEulerian_bot`, `PaperLib.PreAbstractSimplicialComplex.IsEulerianSphere.isSemiEulerian_of_isPure`, `PaperLib.PreAbstractSimplicialComplex.IsSemiEulerian.isEulerianSphere_iff`, `PaperLib.PreAbstractSimplicialComplex.isSemiEulerian_simplexBoundary`, `PaperLib.PreAbstractSimplicialComplex.eulerChar_map_of_injective`, `PaperLib.PreAbstractSimplicialComplex.isSemiEulerian_map_iff`, `PaperLib.AbstractSimplicialComplex.isSemiEulerian_def`, `PaperLib.AbstractSimplicialComplex.isSemiEulerian_iff`, `PaperLib.AbstractSimplicialComplex.toPreAbstractSimplicialComplex_isSemiEulerian`: foundational characterizations, relabeling invariance, and comparison with Eulerian spheres.
- `PaperLib.PreAbstractSimplicialComplex.sum_faceCount_neg_one_sub_X_pow`, `PaperLib.PreAbstractSimplicialComplex.sum_faceCount_neg_one_sub_X_pow_of_boundary_links`, `PaperLib.PreAbstractSimplicialComplex.IsSemiEulerian.sum_faceCount_neg_one_sub_X_pow`: coface generating-polynomial identity and Grünbaum–Macdonald boundary polynomial reciprocity.
- `PaperLib.PreAbstractSimplicialComplex.IsSemiEulerian.eulerChar_eq_zero_of_odd`, `PaperLib.PreAbstractSimplicialComplex.IsSemiEulerian.hNumber_sub_eq`, `PaperLib.PreAbstractSimplicialComplex.IsSemiEulerian.two_mul_faceCount_pred_eq`, `PaperLib.PreAbstractSimplicialComplex.IsSemiEulerian` (`sum_augFaceCount_X_sub_one_pow_sub_hPolynomial`): Klee's odd-dimensional Euler vanishing, Novik–Swartz `h`-polynomial and `h`-vector reciprocity, and the codimension-one ridge identity.
- `PaperLib.PreAbstractSimplicialComplex.eulerChar_map_inl_sup_map_inr`, `PaperLib.PreAbstractSimplicialComplex.IsSemiEulerian.map_inl_sup_map_inr`, `PaperLib.PreAbstractSimplicialComplex.disjointTwoSpheres_def`, `PaperLib.PreAbstractSimplicialComplex.isSemiEulerian_disjointTwoSpheres`, `PaperLib.PreAbstractSimplicialComplex.eulerChar_disjointTwoSpheres`, `PaperLib.PreAbstractSimplicialComplex.not_isEulerianSphere_disjointTwoSpheres`, `PaperLib.PreAbstractSimplicialComplex.not_isSemiEulerian_twoEdgePath`: disjoint-union stability and concrete separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Klee's semi-Eulerian predicate (pure d-complex with link Euler characteristics matching spheres) and disjoint two-sphere separation witness. (3 declarations; Klee 1964; Novik & Swartz 2009)
- *theorem, exact match* — Klee's Dehn-Sommerville reciprocity, h_{d+1-i} - h_i binomial identity, odd-dimensional Euler characteristic vanishing, and boundary link reciprocity. (6 declarations; Klee 1964; Grünbaum 2003; Bayer & Billera 1985)

**Sources**: [Klee 1964](https://doi.org/10.4153/cjm-1964-053-0), *A Combinatorial Analogue of Poincaré's Duality Theorem*; [Bayer & Billera 1985](https://doi.org/10.1007/bf01388660), *Generalized Dehn-Sommerville relations for polytopes, spheres and Eulerian partially ordered sets*; [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Novik & Swartz 2009](https://doi.org/10.1007/s00454-009-9187-x), *Applications of Klee’s Dehn–Sommerville Relations*


### Short Exact and Long Exact Sequences of a Simplicial Triple

`PaperLib.AlgebraicTopology.SimplicialComplex.TripleExactSequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/TripleExactSequence.lean) · 13 public theorems · 10 definitions · 460 lines

For any nested triple `J ≤ L ≤ K` of abstract simplicial precomplexes (`PreAbstractSimplicialComplex ι`) on a linearly ordered vertex type `ι` and any associative unital ring `R`, this module establishes the degreewise split short exact sequence of relative ordered chain complexes `0 ⟶ C_*(L, J; R) ⟶ C_*(K, J; R) ⟶ C_*(K, L; R) ⟶ 0`, extracts the induced homology morphisms `tripleα`, `tripleβ` and connecting homomorphisms `tripleδ` of the long exact sequence of the triple `(K, L, J)`, and proves their exactness and naturality with respect to vertex maps preserving `K`, `L`, and `J`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PreAbstractSimplicialComplex.relInclusionChainMap`, `PreAbstractSimplicialComplex.relQuotientChainMap`: inclusion `C_*(L, J; R) ⟶ C_*(K, J; R)` and quotient `C_*(K, J; R) ⟶ C_*(K, L; R)` chain maps induced by `J ≤ L ≤ K`.
- `PreAbstractSimplicialComplex.tripleShortComplex`, `PreAbstractSimplicialComplex.tripleShortComplexDegreewiseSplitting`: short complex of the simplicial triple `(K, L, J)` and its degreewise `R`-linear splitting.
- `PreAbstractSimplicialComplex.tripleα`, `PreAbstractSimplicialComplex.tripleβ`, `PreAbstractSimplicialComplex.tripleδ`: homology morphisms `H_k(L, J; R) →ₗ[R] H_k(K, J; R)`, `H_k(K, J; R) →ₗ[R] H_k(K, L; R)`, and connecting homomorphisms `H_{k + 1}(K, L; R) →ₗ[R] H_k(L, J; R)`.

**Main results**

- `PreAbstractSimplicialComplex.shortExact_tripleShortComplex`: short exactness of `tripleShortComplex R K L J hJL hLK` in `ChainComplex (ModuleCat R) ℕ`.
- `PreAbstractSimplicialComplex.triple_exact_α_β`, `PreAbstractSimplicialComplex.triple_exact_β_δ`, `PreAbstractSimplicialComplex.triple_exact_δ_α`, `PreAbstractSimplicialComplex.surjective_tripleβ_zero`: exactness of the long exact homology sequence of `(K, L, J)` and surjectivity in degree `0`.
- `PreAbstractSimplicialComplex.tripleα_naturality`, `PreAbstractSimplicialComplex.tripleβ_naturality`, `PreAbstractSimplicialComplex.tripleδ_naturality`: naturality of `tripleα`, `tripleβ`, and `tripleδ` with respect to vertex maps preserving `K`, `L`, and `J`.

**Sources**: [Eilenberg & Steenrod 1952](https://doi.org/10.1515/9781400877492), *Foundations of Algebraic Topology*; Hatcher 2002, *Algebraic topology*; [Munkres 2018](https://doi.org/10.1201/9780429493911), *Elements of Algebraic Topology*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*


### Simplicial Up-Laplacians and Second Spectral Moments

`PaperLib.AlgebraicTopology.SimplicialComplex.UpLaplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/UpLaplacian.lean) · 23 public theorems · 4 definitions · 843 lines

Weighted and unweighted simplicial up-Laplacians `L_d^{\mathrm{up},(w)}(K) = ∂_d^{(w)} (∂_d^{(w)})*` on real `ℓ²`-chain spaces `ℋ_d(K)` of finite abstract simplicial complexes, relation to Eckmann's full Hodge Laplacian, standard cell orthonormal bases `hilbertOrthonormalBasis`, positivity, self-adjointness, diagonal entries via combinatorial up-degrees, and exact closed-form combinatorial trace and second-moment formulas in terms of `(d + 1)`-cell counts and ridge-adjacent pairs.

**Main declarations**

- `AbstractSimplicialComplex.upLaplacian`, `AbstractSimplicialComplex.upLaplacian_def`, `AbstractSimplicialComplex.unitUpLaplacian`, `AbstractSimplicialComplex.unitUpLaplacian_def`, `AbstractSimplicialComplex.hodgeLaplacian_zero_eq_upLaplacian`, `AbstractSimplicialComplex.hodgeLaplacian_succ_eq_upLaplacian_add`.
- `AbstractSimplicialComplex.isPositive_upLaplacian`, `AbstractSimplicialComplex.isSelfAdjoint_upLaplacian`, `AbstractSimplicialComplex.isSymmetric_upLaplacian`, `AbstractSimplicialComplex.inner_upLaplacian_self`, `AbstractSimplicialComplex.inner_unitUpLaplacian_hilbertBasis`.
- `AbstractSimplicialComplex.hilbertOrthonormalBasis`, `AbstractSimplicialComplex.hilbertOrthonormalBasis_apply`, `AbstractSimplicialComplex.finrank_hilbertChain`, `AbstractSimplicialComplex.ridgeAdjacentCellPairs`, `AbstractSimplicialComplex.eigenvalues_unitUpLaplacian_nonneg`, `AbstractSimplicialComplex.sum_eigenvalues_unitUpLaplacian`, `AbstractSimplicialComplex.sum_posEigenvalues_unitUpLaplacian`, `AbstractSimplicialComplex.sum_eigenvalues_sq_unitUpLaplacian`, `AbstractSimplicialComplex.sum_posEigenvalues_sq_unitUpLaplacian`.
- `AbstractSimplicialComplex.sum_posEigenvalues_sq_unitUpLaplacian_top_fin_three_one` and hollow-triangle / filled-triangle second-moment witnesses on `Fin 3`.

**Sources**: [Kozlov 2008](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*; [Eckmann 1944](https://doi.org/10.1007/bf02566245), *Harmonische Funktionen und Randwertaufgaben in einem Komplex*; [Horak & Jost 2013](https://doi.org/10.1016/j.aim.2013.05.007), *Spectra of combinatorial Laplace operators on simplicial complexes*


### Vertex-Decomposable Simplicial Complexes, Shedding Vertices, and Shellability

`PaperLib.AlgebraicTopology.SimplicialComplex.VertexDecomposable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/VertexDecomposable.lean) · 47 public theorems · 7 definitions · 1,221 lines

Combinatorial theory of shedding vertices, facet adjacency, and pure and non-pure vertex decomposability for `PreAbstractSimplicialComplex` and `AbstractSimplicialComplex`: characterization of pure shedding vertices via adjacent facets across the closed star and deletion, finiteness and relabeling invariance, the pure Wachs shelling recursion (`IsVertexDecomposable → IsShellable`), link permanence and `1`-skeleton connectivity of shellable complexes, and positive, negative, and non-pure separation witnesses.

**Main declarations**

- `PreAbstractSimplicialComplex.IsSheddingVertex`, `isSheddingVertex_def`, `isSheddingVertex_iff`, `IsSheddingVertex.mem_vertices`, `IsSheddingVertex.deletion_ne_bot`, `IsSheddingVertex.maximal_of_maximal_deletion`, `IsSheddingVertex.not_isCone`, `IsSheddingVertex.map_iff`, `IsPure.deletion_of_isSheddingVertex`.
- `PreAbstractSimplicialComplex.IsFacetAdjacent`, `isFacetAdjacent_def`, `isFacetAdjacent_iff`, `IsFacetAdjacent.symm`, `IsFacetAdjacent.ne`, `isFacetAdjacent_iff_exists_insert_erase`, `IsPure.isSheddingVertex_iff_forall_isFacetAdjacent`.
- `PreAbstractSimplicialComplex.IsVertexDecomposable`, `IsDecomposingVertex`, `isDecomposingVertex_def`, `isDecomposingVertex_iff`, `isVertexDecomposable_iff`, `isVertexDecomposable_bot`, `isVertexDecomposable_point`, `isVertexDecomposable_simplexBoundary`, `IsVertexDecomposable.finite_faces`, `IsVertexDecomposable.map`, `isVertexDecomposable_map_iff`, `AbstractSimplicialComplex.IsVertexDecomposable`, `isVertexDecomposable_def`, `toPreAbstractSimplicialComplex_isVertexDecomposable`, `AbstractSimplicialComplex.isVertexDecomposable_standardSuccSimplexBoundary`.
- `PreAbstractSimplicialComplex.IsPure.isShellable_of_deletion_of_link`, `isShellable_of_isPure_of_isSheddingVertex`, `IsVertexDecomposable.isShellable`, `AbstractSimplicialComplex.IsVertexDecomposable.isShellable`, `IsShellable.link`, `IsShellable.isConnected`, `IsShellable.oneSkeleton_reachable`, `IsShellable.connected_induce_oneSkeleton`, `IsShellable.connected_oneSkeleton`, `AbstractSimplicialComplex.IsShellable.isConnected`, `AbstractSimplicialComplex.IsShellable.connected_oneSkeleton`.
- `PreAbstractSimplicialComplex.isVertexDecomposable_simplexBoundary_fin_three`, `not_isVertexDecomposable_disjointTwoEdges`, `triangleWithPendantEdge`, `triangleWithPendantEdge_def`, `mem_triangleWithPendantEdge`, `isSheddingVertex_triangleWithPendantEdge`, `isShellable_deletion_triangleWithPendantEdge`, `isShellable_link_triangleWithPendantEdge`, `isVertexDecomposable_triangleWithPendantEdge`, `not_isPure_triangleWithPendantEdge`, `not_isShellable_triangleWithPendantEdge`.

**Sources**: [Stanley 1996](https://doi.org/10.1007/b139094), *Combinatorics and Commutative Algebra*; [Kozlov 2008](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*; [Provan & Billera 1980](https://doi.org/10.1287/moor.5.4.576), *Decompositions of Simplicial Complexes Related to Diameters of Convex Polyhedra*; [Björner & Wachs 1997](https://doi.org/10.1090/s0002-9947-97-01838-2), *Shellable nonpure complexes and posets. II*; [Woodroofe 2009](https://doi.org/10.1090/s0002-9939-09-09981-x), *Vertex decomposable graphs and obstructions to shellability*


### Stability of Vertex Decomposability under Links and Joins

`PaperLib.AlgebraicTopology.SimplicialComplex.VertexDecomposableJoin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/VertexDecomposableJoin.lean) · 8 public theorems · 2 definitions · 680 lines

This module establishes under standard Lean axioms that vertex decomposability is preserved by taking arbitrary links (`PaperLib.PreAbstractSimplicialComplex.IsVertexDecomposable.link`, Provan–Billera Proposition 2.4) and that the join of two simplicial precomplexes or abstract simplicial complexes is vertex decomposable if and only if both factors are vertex decomposable (`PaperLib.PreAbstractSimplicialComplex.isVertexDecomposable_join_iff` and `PaperLib.AbstractSimplicialComplex.isVertexDecomposable_join_iff`, Jonsson Theorem 3.30).

**Main results**

- `PaperLib.PreAbstractSimplicialComplex.IsVertexDecomposable.map_of_injective`, `PaperLib.PreAbstractSimplicialComplex.IsVertexDecomposable.of_map_of_injective`: injective vertex-relabeling invariance and reflection for vertex decomposability.
- `PaperLib.PreAbstractSimplicialComplex.join_simplex_eq_disjSum`: join of two simplices as the simplex on the disjoint sum of their vertex sets.
- `PaperLib.PreAbstractSimplicialComplex.IsVertexDecomposable.join_simplex_left`, `PaperLib.PreAbstractSimplicialComplex.IsVertexDecomposable.join`: preservation of vertex decomposability under joins.
- `PaperLib.PreAbstractSimplicialComplex.IsVertexDecomposable.link`: link stability of vertex decomposability.
- `PaperLib.PreAbstractSimplicialComplex.isVertexDecomposable_join_iff`, `PaperLib.AbstractSimplicialComplex.isVertexDecomposable_join_iff`: characterization of vertex decomposability for joins of simplicial precomplexes and abstract simplicial complexes.

**Sources**: [Stanley 1996](https://doi.org/10.1007/b139094), *Combinatorics and Commutative Algebra*; [Kozlov 2008](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*; [Provan & Billera 1980](https://doi.org/10.1287/moor.5.4.576), *Decompositions of Simplicial Complexes Related to Diameters of Convex Polyhedra*; [Björner & Wachs 1997](https://doi.org/10.1090/s0002-9947-97-01838-2), *Shellable nonpure complexes and posets. II*; [Woodroofe 2009](https://doi.org/10.1090/s0002-9939-09-09981-x), *Vertex decomposable graphs and obstructions to shellability*


### Simplicial Wedges, Seed Complexes, and Minimal Non-Face Color Sequences

`PaperLib.AlgebraicTopology.SimplicialComplex.Wedge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/Wedge.lean) · 74 public theorems · 13 definitions · 1,211 lines

Develops the simplicial wedge `K.wedge v` (doubling `v` into twins `some v`, `none`), proves the edge-subdivision = suspension identity and preservation of purity and combinatorial spheres, characterizes minimal finite non-faces of wedges, proves the seedness criterion via explicit unwedging, and develops MNF color sequences for simplicial isomorphism testing.

**Main declarations**

- `SimplicialEquiv.map_eq`, `ofMapEq`, `nonempty_simplicialEquiv_iff_exists_map_eq`, `SimplicialEquiv.isMinimalNonFace_iff`, `isCombinatorialSphere_iff`, `map_eq_iff_forall_isMinimalNonFace_iff`.
- `PreAbstractSimplicialComplex.wedge`, `AbstractSimplicialComplex.wedge`, `mem_wedge_iff`, `link_wedge_none`, `link_wedge_some`, `wedgeSuspensionEquiv`, `stellarSubdivision_wedge_eq_map_join`, `isPure_wedge`, `IsCombinatorialSphere.wedge`.
- `AbstractSimplicialComplex.toPre_isMinimalNonFace_iff`, `isMinimalNonFace_wedge_iff`, `IsWedgePair`, `IsSeedCondition`, `unwedge`, `unwedgeEquiv`, `map_unwedge_wedge_eq`, `isSeedCondition_iff_not_exists_wedge`.
- `mnfFinset`, `mnfColorSeq`, `mnfColorList`, `mnfColorSeq_map`, `map_mnfColorSeq_univ_eq`, `exists_equiv_map_eq_iff_exists_colorSeq_mnf_bij`, and nontrivial `Fin 2`/`Fin 3` witnesses.

**Sources**: [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Kozlov 2008](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*; [Provan & Billera 1980](https://doi.org/10.1287/moor.5.4.576), *Decompositions of Simplicial Complexes Related to Diameters of Convex Polyhedra*; [Bahri, Bendersky, Cohen & Gitler 2015](https://doi.org/10.4310/hha.2015.v17.n2.a8), *Operations on polyhedral products and a new topological construction of infinite families of toric manifolds*


### Weighted Simplicial Complexes, Group Actions, and Tree Complexes

`PaperLib.AlgebraicTopology.SimplicialComplex.WeightedSimplicialComplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/WeightedSimplicialComplex.lean) · 108 public theorems · 36 definitions · 1,304 lines

This module develops finite weighted simplicial complexes over a finite vertex type `V`, facet-copy carriers and adjacency relations, equivariant and external group actions, canonical examples (full simplices, cycles, and paths), and tree-structured complexes.

**Main declarations**

- `AlgebraicTopology.WeightedSimplicialComplex`, `WeightedSimplicialComplex.IsSimplex`, `WeightedSimplicialComplex.simplexes`, `WeightedSimplicialComplex.IsFacet`, `WeightedSimplicialComplex.facets`, `WeightedSimplicialComplex.incidentFacets`, `WeightedSimplicialComplex.FacetCopy`, `WeightedSimplicialComplex.collapse`, `WeightedSimplicialComplex.IncidentCopy`, `WeightedSimplicialComplex.restrict`, `WeightedSimplicialComplex.Adjacent`, `WeightedSimplicialComplex.Connected`.
- `AlgebraicTopology.WSCAction`, `WSCAction.actIncident`, `WSCAction.actFun`, `WSCAction.actIncidentFun`, `WSCAction.restrict_actFun`, `WSCAction.IsEquivariant`, `WSCAction.IsExternal`, `AlgebraicTopology.trivialWSCAction`.
- `AlgebraicTopology.fullSimplexWSC`, `AlgebraicTopology.permWSCAction`, `AlgebraicTopology.cycleWSC`, `AlgebraicTopology.cycleWSCFacetsEquivFin`, `AlgebraicTopology.cyclicWSCAction`, `AlgebraicTopology.pathWSC`, `AlgebraicTopology.pathWSCFacetsEquivFin`.
- `AlgebraicTopology.WeightedSimplicialComplex.primalGraph`, `AlgebraicTopology.WeightedSimplicialComplex.IsTree`, `AlgebraicTopology.reflectionActionPathWSCThree`, `AlgebraicTopology.nonExternal_reflection_pathWSC_three`.

**Sources**: [Kozlov 2008](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*; [Bredon 1972](https://doi.org/10.1016/s0079-8169(08)x6007-6), *Introduction to Compact Transformation Groups*


