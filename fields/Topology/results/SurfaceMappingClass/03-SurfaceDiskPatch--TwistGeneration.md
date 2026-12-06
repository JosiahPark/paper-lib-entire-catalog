# Surface Mapping Class — SurfaceDiskPatch – TwistGeneration

Area `PaperLib.Topology.SurfaceMappingClass` of DeepMind's PaperLib: 256 modules, 3,764 public theorems, 1,473 definitions. This file is part 3 of 4 (26 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `SurfaceDiskPatch` | 26 | Surface Graphs, Topological Disk Patches, and Vertex Subdivision |
| `SurfaceGraph` | 4 | Annulus Crossing for Embedded Surface Graphs and Face-in-Disk Theorem |
| `SurfaceGraphCore` | 8 | Planar Disk Covers and Embedded Surface Graphs |
| `SurfaceGroupSymplectic` | 21 | Algebraic Symplectic Representation of Closed Orientable Surface Groups |
| `SurfaceGroupTorelli` | 65 | Surface-Group Capped Homology, Peripheral Outer Automorphisms, and Torelli Rigidity |
| `SurfaceInteriorJordan` | 1 | Absorbing a Jordan Curve Inside a Single Cell |
| `SurfaceJordanCut` | 4 | Shortcutted Chart Jordan Curves and Crosscut Splitting on Surfaces |
| `SurfaceOrientation` | 1 | Orienting Unoriented Surface Triangulations via Homological Orientations |
| `SurfaceSphereAvoid` | 1 | Jordan-Curve-Avoiding Cell Refinement on Surfaces |
| `SwanTrace` | 10 | Swan Trace Vanishing, Hopf Trace Formula, Schanuel's Lemma, and Chain Comparison |
| `SymplecticGeneration` | 16 | Integral Symplectic Transvection Generation and Torelli Kernels |
| `SymplecticRepresentation` | 9 | Canonical Integral Symplectic Representation of Surface Mapping Class Groups |
| `TeichmullerInvariants` | 85 | Conjugacy Invariants, Intersection Angles, Simple Curves, and Collar Bounds on Teichmüller Space |
| `TeichmullerSpace` | 82 | Fuchsian Surface Representations and Teichmüller Space |
| `TorelliCongruence` | 38 | Homological Torelli, Symplectic Congruence Subgroups, Minkowski, and Serre Rigidity |
| `Torus` | 39 | Torus Coordinate Bouquet, Linear Splitting, Coordinate Twists, and Conditional DNB |
| `TorusBaer` | 2 | Unconditional Torus Dehn--Nielsen--Baer Theorem |
| `TorusBigon` | 11 | Planar Bigon and Collar Infrastructure for Curves on the Two-Torus |
| `TorusInnerBigon` | 1 | Innermost Right-Sided Bigon Selection on the Two-Torus |
| `TorusMeridian` | 1 | Polygonal Meridian Approximation and Core-Curve Isotopy on the Two-Torus |
| `TorusPants` | 4 | Classification of Essential Curves and Pants-Graph Connectivity on the Two-Torus |
| `TorusTaming` | 28 | Torus Cylinder Covering, Brick-Wall Taming, and Radial Winding Trichotomy |
| `TriangulationToDisk` | 3 | Oriented Triangulations and Reduction to a Single Disk Polygon |
| `TripleHandedness` | 6 | Handedness Dichotomy for Non-Separating Hyperbolic Triples |
| `TwistDeformation` | 17 | Fenchel–Nielsen Twist Deformations, Limit-Set Convergence, and Intersection Angle Variation |
| `TwistGeneration` | 9 | Dehn–Lickorish Finite Dehn Twist Generation Theorem |

### Surface Graphs, Topological Disk Patches, and Vertex Subdivision

`PaperLib.Topology.SurfaceMappingClass.SurfaceDiskPatch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SurfaceMappingClass/SurfaceDiskPatch.lean) · 26 public theorems · 4 definitions · 687 lines

This module defines finite embedded graphs (`SurfaceGraph`) and finite topological disk patches (`SurfaceDiskPatch`) on a Hausdorff topological space `S`, together with vertex subdivision and shared-edge matching:

1. **Structures and basic topology**: `SurfaceGraph`, `SurfaceDiskPatch`, compactness/closedness, edge-boundary dichotomy, and the fact that when `P.carrier = univ` every edge lies in two cells.
2. **Vertex subdivision and matching**: `SurfaceGraph.exists_subdivide_one`, `SurfaceDiskPatch.exists_subdivide_point`, `SurfaceDiskPatch.exists_subdivide_finset`, and `SurfaceGraph.edges_on_subset_eq_of_verts_eq`.

**Public declarations** (extracted from source; the module docstring lists none)

`SurfaceGraph`, `SurfaceGraph.locus`, `SurfaceGraph.locus_def`, `SurfaceGraph.mem_locus_iff`, `SurfaceGraph.verts_subset_locus`, `SurfaceGraph.isCompact_edge`, `SurfaceGraph.isClosed_edge`, `SurfaceGraph.isConnected_edge`, `SurfaceGraph.isCompact_locus`, `SurfaceGraph.isClosed_locus`, `SurfaceGraph.closure_edge_sdiff_verts`, `SurfaceGraph.edge_sdiff_verts_nonempty`, `SurfaceGraph.isConnected_edge_sdiff_verts`, `SurfaceDiskPatch`, `SurfaceDiskPatch.carrier`, `SurfaceDiskPatch.carrier_def`, `SurfaceDiskPatch.isCompact_cell`, `SurfaceDiskPatch.isClosed_cell`, `SurfaceDiskPatch.isCompact_carrier`, `SurfaceDiskPatch.isClosed_carrier`, `SurfaceDiskPatch.cell_eq_interior_union_frontier`, `SurfaceDiskPatch.closure_interior_cell`, `SurfaceDiskPatch.locus_subset_carrier`, `SurfaceDiskPatch.edge_subset_frontier_of_subset_cell`, `SurfaceDiskPatch.disjoint_edge_sdiff_verts_cell_of_not_subset`, `SurfaceDiskPatch.edge_two_cells_of_carrier_univ`, `SurfaceGraph.exists_subdivide_one`, `SurfaceDiskPatch.exists_subdivide_point`, `SurfaceDiskPatch.exists_subdivide_finset`, `SurfaceGraph.edges_on_subset_eq_of_verts_eq`

**Literature-linked results**

- *theorem, close match* — Planar annulus/Jordan-curve shortcutting, Schoenflies crosscut cell splitting, vertex sector decomposition, and global finite topological disk-patch decomposition of compact 2-manifolds. (26 declarations; Thomassen 1992; Moise 1977)

**Sources**: [Moise 1977](https://doi.org/10.1007/978-1-4612-9906-6), *Geometric Topology in Dimensions 2 and 3*; [Zieschang, Vogt & Coldewey 1980](https://doi.org/10.1007/bfb0089692), *Surfaces and Planar Discontinuous Groups*; Munkres 2000, *Topology*; [Thomassen 1992](https://doi.org/10.2307/2324180), *The Jordan-Schonflies Theorem and the Classification of Surface*


### Annulus Crossing for Embedded Surface Graphs and Face-in-Disk Theorem

`PaperLib.Topology.SurfaceMappingClass.SurfaceGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SurfaceMappingClass/SurfaceGraph.lean) · 4 public theorems · 2 definitions · 1,310 lines

Completes the cellular embedded graph construction on any compact Hausdorff 2-manifold:

- `TopologicalSpace.countable_localMinValues`, `TopologicalSpace.countable_localMaxValues`: a real-valued function on a second-countable space takes at most countably many local extremum values.
- `TopologicalSpace.exists_jordanCurve_avoiding_surfaceGraph`: Thomassen–brick-wall annulus crossing theorem for an `EmbeddedSurfaceGraph` in any planar chart `φ : ℂ → S`, producing a Jordan curve `Γ ⊆ openAnnulus 1 3` enclosing `closedBall 0 1` whose image meets `G.carrier` in finitely many points.
- `TopologicalSpace.exists_embeddedSurfaceGraph_faces_in_disks`: inductive construction of a finite embedded surface graph whose complementary faces each have closure inside a single planar chart disk `φ i '' ball 0 3`.

**Public declarations** (extracted from source; the module docstring lists none)

`countable_localMinValues`, `countable_localMaxValues`, `exists_jordanCurve_avoiding_surfaceGraph`, `exists_embeddedSurfaceGraph_faces_in_disks`

**Literature-linked results**

- *theorem, close match* — Planar annulus/Jordan-curve shortcutting, Schoenflies crosscut cell splitting, vertex sector decomposition, and global finite topological disk-patch decomposition of compact 2-manifolds. (4 declarations; Thomassen 1992; Moise 1977)

**Sources**: [Moise 1977](https://doi.org/10.1007/978-1-4612-9906-6), *Geometric Topology in Dimensions 2 and 3*; [Zieschang, Vogt & Coldewey 1980](https://doi.org/10.1007/bfb0089692), *Surfaces and Planar Discontinuous Groups*; Munkres 2000, *Topology*; [Thomassen 1992](https://doi.org/10.2307/2324180), *The Jordan-Schonflies Theorem and the Classification of Surface*


### Planar Disk Covers and Embedded Surface Graphs

`PaperLib.Topology.SurfaceMappingClass.SurfaceGraphCore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SurfaceMappingClass/SurfaceGraphCore.lean) · 8 public theorems · 6 definitions · 868 lines

Core definitions and graph-extension primitives for topological surfaces:

- `TopologicalSpace.exists_finite_openEmbedding_cover_complex`: every compact topological 2-manifold admits a finite cover by planar open embeddings `φ i : ℂ → S` whose unit disks `φ i '' ball 0 1` cover `S`.
- `TopologicalSpace.EmbeddedSurfaceGraph`: a finite topological graph embedded in `S` (finite vertex set and finite family of simple edge arcs meeting only at endpoints in `verts`).
- `TopologicalSpace.exists_extend_by_jordanCurve`: extending an `EmbeddedSurfaceGraph` along a planar Jordan curve `φ '' Γ` that meets `G.carrier` in finitely many points.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_finite_openEmbedding_cover_complex`, `EmbeddedSurfaceGraph`, `carrier`, `mem_carrier_iff`, `empty`, `empty_verts`, `empty_numEdges`, `empty_carrier`, `isCompact_carrier`, `isClosed_carrier`, `exists_extend_by_jordanCurve`

**Literature-linked results**

- *theorem, close match* — Planar annulus/Jordan-curve shortcutting, Schoenflies crosscut cell splitting, vertex sector decomposition, and global finite topological disk-patch decomposition of compact 2-manifolds. (8 declarations; Thomassen 1992; Moise 1977)

**Sources**: [Moise 1977](https://doi.org/10.1007/978-1-4612-9906-6), *Geometric Topology in Dimensions 2 and 3*; [Zieschang, Vogt & Coldewey 1980](https://doi.org/10.1007/bfb0089692), *Surfaces and Planar Discontinuous Groups*; Munkres 2000, *Topology*; [Thomassen 1992](https://doi.org/10.2307/2324180), *The Jordan-Schonflies Theorem and the Classification of Surface*


### Algebraic Symplectic Representation of Closed Orientable Surface Groups

`PaperLib.Topology.SurfaceMappingClass.SurfaceGroupSymplectic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SurfaceMappingClass/SurfaceGroupSymplectic.lean) · 21 public theorems · 18 definitions · 1,152 lines

This module constructs the canonical surjective integral symplectic representation on the orientation-preserving outer automorphism group of the closed orientable surface group $S^+(g, 0) = \langle a_1, b_1, \dots, a_g, b_g \mid \prod_{i=1}^g [a_i, b_i] = 1 \rangle$ for every genus $g \ge 1$, under standard Lean axioms:

1. **Abelianization and 2-step nilpotent central extension**: Identifying $S^+(g, 0)^{\mathrm{ab}} \simeq \mathbb{Z}^{2g}$ (`abelianizationFinMulEquiv`, `abelianizationFinAddEquiv`, transported from `Orientable.abelianizationMulEquiv`) and mapping $S^+(g, 0)$ into the $2$-step nilpotent quotient group $H_g = \mathbb{Z}^{2g} \times (\mathrm{Mat}_{2g}(\mathbb{Z}) / \mathbb{Z} \cdot J_g)$ shows that the abelianization matrix $M \in \mathrm{GL}_{2g}(\mathbb{Z})$ of every outer automorphism $x \in \mathrm{Out}(S^+(g, 0))$ satisfies $M J_g M^{\mathsf{T}} = \varepsilon(x) J_g$ and $M^{\mathsf{T}} J_g M = \varepsilon(x) J_g$ for a unique unit $\varepsilon(x) \in \mathbb{Z}^\times$ (`surfaceGroupSymplecticSign`).
2. **Oriented outer subgroup and surjectivity onto $\mathrm{Sp}_{2g}(\mathbb{Z})$**: The orientation-preserving subgroup `surfaceGroupOrientedOutSubgroup g hg := ker ε` carries a homomorphism `surfaceGroupSymplecticRep g hg` into `TauCeti.GLSymplecticFin g ℤ`. Explicit single-handle twists, adjacent handle swaps, and a two-handle mixing automorphism realize all elementary symplectic transvections, yielding `surjective_surfaceGroupSymplecticRep`.

**Main declarations**

- `TauCeti.SurfaceGroup.Orientable.abHom`, `TauCeti.SurfaceGroup.Orientable.abelianizationFinMulEquiv`, `TauCeti.SurfaceGroup.Orientable.abelianizationFinAddEquiv`, `TauCeti.SurfaceGroup.Orientable.abEnd`, `TauCeti.SurfaceGroup.Orientable.surfaceGroupAutMatrixHom`, `TauCeti.SurfaceGroup.Orientable.surfaceGroupAbMatrixHom`
- `TauCeti.SurfaceGroup.Orientable.surfaceGroupSymplecticSign`, `TauCeti.SurfaceGroup.Orientable.surfaceGroupAbMatrixHom_mul_JFin_mul_transpose`, `TauCeti.SurfaceGroup.Orientable.surfaceGroupSymplecticSign_eq_iff`, `TauCeti.SurfaceGroup.Orientable.transpose_mul_JFin_mul_surfaceGroupAbMatrixHom`
- `TauCeti.SurfaceGroup.Orientable.surfaceGroupOrientedOutSubgroup`, `TauCeti.SurfaceGroup.Orientable.surfaceGroupSymplecticRep`, `TauCeti.SurfaceGroup.Orientable.surjective_surfaceGroupSymplecticRep`, `TauCeti.SurfaceGroup.Orientable.nontrivial_surfaceGroupOrientedOutSubgroup`

**Literature-linked results**

- *theorem, exact match* — Preservation of the standard symplectic form up to `±1` by all automorphisms of `S⁺(g, 0)` (via a 2-step nilpotent central quotient) and surjectivity of `Out⁺(S⁺(g, 0)) → Sp_{2g}(ℤ)`. (21 declarations; Farb & Margalit 2011; Hua & Reiner 1949; Zieschang, Vogt & Coldewey 1980)

**Sources**: [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*; [Zieschang, Vogt & Coldewey 1980](https://doi.org/10.1007/bfb0089692), *Surfaces and Planar Discontinuous Groups*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Hua & Reiner 1949](https://doi.org/10.1090/s0002-9947-1949-0029942-0), *On the Generators of the Symplectic Modular Group*


### Surface-Group Capped Homology, Peripheral Outer Automorphisms, and Torelli Rigidity

`PaperLib.Topology.SurfaceMappingClass.SurfaceGroupTorelli` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SurfaceMappingClass/SurfaceGroupTorelli.lean) · 65 public theorems · 22 definitions · 963 lines

Under standard Lean axioms, algebraic infrastructure on `TauCeti.SurfaceGroup.Orientable g r` supporting Ivanov's Torelli torsion-freeness theorem and its boundary-component sharpness:

1. **General `MonoidHom.torelliSubgroup` rigidity**: torsion-freeness criteria and finite-subgroup elimination (`isMulTorsionFree_torelliSubgroup_iff_forall_isOfFinOrder`, `eq_bot_of_finite_subgroup_torelliSubgroup`, `inf_torelliSubgroup_eq_bot_of_finite`, `injective_domRestrict_of_finite_of_isMulTorsionFree_torelliSubgroup`).
2. **Peripheral outer automorphisms & boundary permutations**: `peripheralSubgroup`, `peripheralSubgroupFamily`, `peripheralOuterSubgroup`, `not_isConj_peripheral_of_ne`, `orientedPeripheralOuterSubgroup`, and `boundaryPermHom`.
3. **Capped homology representation & capped Torelli subgroup**: `cappedHomologyHom`, `cappedHomologyEnd`, `cappedHomologyRep`, and `cappedTorelliSubgroup`.
4. **Base cases & genus-2 infinitude witness**: torsion-freeness of `cappedTorelliSubgroup` at `(0, 0)`, `(0, 1)`, and `(1, 0)` (where it is `⊥`), plus the injective separating-waist twist `genusTwoWaistHom r` proving `Infinite (cappedTorelliSubgroup 2 r)` for all `r : ℕ`.
5. **Sharpness at `(g, r) = (1, 2)`**: the order-`2` boundary-swapping involution `twoHoledTorusSwapOut : cappedTorelliSubgroup 1 2`, proving `¬ IsMulTorsionFree (cappedTorelliSubgroup 1 2)`.

**Main declarations**

- `MonoidHom.isMulTorsionFree_torelliSubgroup_iff_forall_isOfFinOrder`, `MonoidHom.eq_bot_of_finite_subgroup_torelliSubgroup`, `MonoidHom.inf_torelliSubgroup_eq_bot_of_finite`, `MonoidHom.injective_domRestrict_of_finite_of_isMulTorsionFree_torelliSubgroup`
- `TauCeti.SurfaceGroup.Orientable.peripheralSubgroup`, `peripheralSubgroupFamily`, `peripheralOuterSubgroup`, `not_isConj_peripheral_of_ne`, `orientedPeripheralOuterSubgroup`, `orientedPeripheralOuterSubgroup_le_peripheralOuterSubgroup`, `boundaryPermHom`, `boundaryPermHom_spec`
- `TauCeti.SurfaceGroup.Orientable.cappedHomologyHom`, `cappedHomologyEnd`, `cappedHomologyRep`, `cappedTorelliSubgroup`
- `TauCeti.SurfaceGroup.Orientable.isMulTorsionFree_cappedTorelliSubgroup_zero_zero`, `isMulTorsionFree_cappedTorelliSubgroup_zero_one`, `cappedTorelliSubgroup_one_zero_eq_bot`, `isMulTorsionFree_cappedTorelliSubgroup_one_zero`, `genusTwoWaistAut`, `genusTwoWaistHom`, `infinite_cappedTorelliSubgroup_two`
- `TauCeti.SurfaceGroup.Orientable.twoHoledTorusSwapHom`, `twoHoledTorusSwapAut`, `twoHoledTorusSwapOut`, `orderOf_twoHoledTorusSwapOut`, `not_isMulTorsionFree_cappedTorelliSubgroup_one_two`

**Literature-linked results**

- *theorem, close match* — Finite-subgroup rigidity under torsion-free Torelli kernels, infinitude of the genus-2 capped Torelli subgroup via separating-waist Dehn twists, and order-2 torsion element `twoHoledTorusSwapOut` demonstrating failure of capped Torelli torsion-freeness on `Σ_{1, 2}`. (65 declarations; Ivanov 1992; Farb & Margalit 2011; McCarthy 1986)

**Sources**: [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*; [Ivanov 1992](https://doi.org/10.1090/mmono/115), *Subgroups of Teichmüller Modular Groups*; [McCarthy 1986](https://doi.org/10.1007/bf01388732), *Automorphisms of surface mapping class groups. A recent theorem of N. Ivanov*


### Absorbing a Jordan Curve Inside a Single Cell

`PaperLib.Topology.SurfaceMappingClass.SurfaceInteriorJordan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SurfaceMappingClass/SurfaceInteriorJordan.lean) · 1 public theorems · 0 definitions · 774 lines

Given a `SurfaceDiskPatch` `P` and a Jordan curve `K` contained inside a single disk cell `C ∈ P.cells` that meets `frontier C` in at most one point, we refine `P` (without changing `P.carrier`) into a `SurfaceDiskPatch` `P'` whose graph locus contains `K`, with no cell interior meeting `K` and every edge either contained in `K` or having its open interior disjoint from `K`.

**Public declarations** (extracted from source; the module docstring lists none)

`SurfaceDiskPatch.exists_split_along_interior_jordan`

**Literature-linked results**

- *theorem, close match* — Planar annulus/Jordan-curve shortcutting, Schoenflies crosscut cell splitting, vertex sector decomposition, and global finite topological disk-patch decomposition of compact 2-manifolds. (1 declaration; Thomassen 1992; Moise 1977)

**Sources**: [Moise 1977](https://doi.org/10.1007/978-1-4612-9906-6), *Geometric Topology in Dimensions 2 and 3*; [Zieschang, Vogt & Coldewey 1980](https://doi.org/10.1007/bfb0089692), *Surfaces and Planar Discontinuous Groups*; Munkres 2000, *Topology*; [Thomassen 1992](https://doi.org/10.2307/2324180), *The Jordan-Schonflies Theorem and the Classification of Surface*


### Shortcutted Chart Jordan Curves and Crosscut Splitting on Surfaces

`PaperLib.Topology.SurfaceMappingClass.SurfaceJordanCut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SurfaceMappingClass/SurfaceJordanCut.lean) · 4 public theorems · 0 definitions · 622 lines

This module prepares the geometric cut needed to extend a `SurfaceDiskPatch` across a coordinate chart `φ : V ≃ₜ ball (0 : ℂ) 3`:

1. `isPathConnected_ball_one_sdiff_closedBall_zero`: `ball (1 : ℂ) δ \ closedBall (0 : ℂ) 1` is path-connected for `0 < δ < 1` (used for local one-sidedness near boundary edges).
2. `exists_annulus_avoid_finset`: finds a closed annulus `Icc r₁ r₂ ⊆ Ioo 1 2` avoiding any finite set of radii.
3. `exists_circle_compl_arcs_of_disjoint_closed_connected`: decomposes the complement of finitely many pairwise-disjoint nonempty closed connected subsets of `Circle` (with union neither empty, singleton, nor all of `Circle`) into finitely many open simple arcs with distinct endpoints.
4. `Homeomorph.MappingClassGroup.SurfaceDiskPatch.exists_shortcut_chart_jordan`: constructs a shortcutted Jordan curve `J ⊆ ball (0 : ℂ) 2 \ closedBall (0 : ℂ) 1` enclosing `closedBall 0 1` and refines `P` to `P'` (preserving `P.carrier`) so `P'` has no cell interior crossing `φ⁻¹(J)` and `J \ φ(P'.graph.locus ∩ V)` is a finite disjoint union of exterior open arcs.

**Public declarations** (extracted from source; the module docstring lists none)

`isPathConnected_ball_one_sdiff_closedBall_zero`, `exists_annulus_avoid_finset`, `exists_circle_compl_arcs_of_disjoint_closed_connected`, `SurfaceDiskPatch.exists_split_crosscut_in_union`

**Literature-linked results**

- *theorem, close match* — Planar annulus/Jordan-curve shortcutting, Schoenflies crosscut cell splitting, vertex sector decomposition, and global finite topological disk-patch decomposition of compact 2-manifolds. (4 declarations; Thomassen 1992; Moise 1977)

**Sources**: [Moise 1977](https://doi.org/10.1007/978-1-4612-9906-6), *Geometric Topology in Dimensions 2 and 3*; [Zieschang, Vogt & Coldewey 1980](https://doi.org/10.1007/bfb0089692), *Surfaces and Planar Discontinuous Groups*; Munkres 2000, *Topology*; [Thomassen 1992](https://doi.org/10.2307/2324180), *The Jordan-Schonflies Theorem and the Classification of Surface*


### Orienting Unoriented Surface Triangulations via Homological Orientations

`PaperLib.Topology.SurfaceMappingClass.SurfaceOrientation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SurfaceMappingClass/SurfaceOrientation.lean) · 1 public theorems · 14 definitions · 1,291 lines

Given a connected Hausdorff 2-manifold `S` equipped with a homological orientation `o : TauCeti.HomologicalOrientation S E 2` (`finrank ℝ E = 2`) and a finite unoriented triangulation `f : T × stdTriangle → S` whose opposite darts always lie in distinct triangles, this module produces an `OrientedTriangulation T` whose quotient `TriangulationQuotient K` is homeomorphic to `S`.

**Main results**

- `TopologicalSpace.exists_orientedTriangulation_of_unoriented`: flips negatively oriented triangles via complex conjugation, proves every side gluing becomes orientation-reversing via open-diamond local homology comparison, and establishes dual face-adjacency connectivity by punctured 2-manifold connectedness.

**Literature-linked results**

- *theorem, exact match* — Homological orientation of unoriented surface triangulations, spanning-tree reduction of connected oriented triangulations to a single `DiskPolyQuotient`, and classification of closed orientable cellular surfaces into `S²`, `S¹ × S¹`, or `HyperbolicSurface g` (`g ≥ 2`). (1 declaration; Thomassen 1992; Massey 1991; Moise 1977)

**Sources**: [Massey 1991](https://doi.org/10.1007/978-1-4939-9063-4), *A Basic Course in Algebraic Topology*; [Moise 1977](https://doi.org/10.1007/978-1-4612-9906-6), *Geometric Topology in Dimensions 2 and 3*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Thomassen 1992](https://doi.org/10.2307/2324180), *The Jordan-Schonflies Theorem and the Classification of Surface*


### Jordan-Curve-Avoiding Cell Refinement on Surfaces

`PaperLib.Topology.SurfaceMappingClass.SurfaceSphereAvoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SurfaceMappingClass/SurfaceSphereAvoid.lean) · 1 public theorems · 0 definitions · 629 lines

This module proves `Homeomorph.MappingClassGroup.SurfaceDiskPatch.exists_split_avoid_chart_jordan`: given a coordinate chart `φ : V ≃ₜ ball (0 : ℂ) 3` and a planar Jordan curve `J ⊆ ball (0 : ℂ) 3` whose chart image `φ⁻¹(J)` avoids `P.graph.verts`, one can refine `P` (preserving `P.carrier`) so that no single cell of `P'` contains `φ⁻¹(J)`.

**Public declarations** (extracted from source; the module docstring lists none)

`SurfaceDiskPatch.exists_split_avoid_chart_jordan`

**Literature-linked results**

- *theorem, close match* — Planar annulus/Jordan-curve shortcutting, Schoenflies crosscut cell splitting, vertex sector decomposition, and global finite topological disk-patch decomposition of compact 2-manifolds. (1 declaration; Thomassen 1992; Moise 1977)

**Sources**: [Moise 1977](https://doi.org/10.1007/978-1-4612-9906-6), *Geometric Topology in Dimensions 2 and 3*; [Zieschang, Vogt & Coldewey 1980](https://doi.org/10.1007/bfb0089692), *Surfaces and Planar Discontinuous Groups*; Munkres 2000, *Topology*; [Thomassen 1992](https://doi.org/10.2307/2324180), *The Jordan-Schonflies Theorem and the Classification of Surface*


### Swan Trace Vanishing, Hopf Trace Formula, Schanuel's Lemma, and Chain Comparison

`PaperLib.Topology.SurfaceMappingClass.SwanTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SurfaceMappingClass/SwanTrace.lean) · 10 public theorems · 9 definitions · 742 lines

This module provides algebraic trace and homological comparison infrastructure supporting the Euler-characteristic vanishing argument in `SerreResolution.lean`: Swan's trace-vanishing theorem for projective `ℤ[ℤ/p]`-summands, the rational Hopf trace formula for bounded chain complexes, stable equivalence (`StEquiv`) and Schanuel's lemma, and projective chain-map lifting and semilinear homotopy comparison.

**Main declarations**

- `TauCeti.SurfaceGroup.Orientable.vecMulLin`, `vecMulLin_apply`, `exists_idempotent_matrix`: matrix representation of idempotent endomorphisms on finite free modules.
- `TauCeti.SurfaceGroup.Orientable.leftMulQ`, `TauCeti.SurfaceGroup.Orientable.trace_baseChange_eq_zero_of_summand`: Swan's trace vanishing for nontrivial prime-order group elements acting on a projective `ℤ[ℤ/p]`-summand.
- `TauCeti.SurfaceGroup.Orientable.hopf_trace_eq_of_homotopyEquiv`: Hopf trace equality between a finite-dimensional graded chain map and its induced map on homology across a chain homotopy equivalence.
- `TauCeti.SurfaceGroup.Orientable.StEquiv`, `stEquiv_of_equiv`, `stEquiv_step`, `projective_of_stEquiv`, `finite_of_stEquiv`: stable module equivalence and Schanuel's lemma.
- `TauCeti.SurfaceGroup.Orientable.chainMap_lift`, `TauCeti.SurfaceGroup.Orientable.semilinear_homotopy`: lifting of chain maps and semilinear homotopies between projective resolutions.

**Literature-linked results**

- *theorem, exact match* — Swan's theorem on vanishing rational trace of nontrivial prime-order group elements on projective `ℤ[ℤ/p]`-summands, Schanuel's lemma stability, projective chain-map lifting, and the Hopf trace formula under chain homotopy equivalence. (10 declarations; Swan 1960; Serre 1971; Brown 1976)

**Sources**: [Brown 1976](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Swan 1960](https://doi.org/10.2307/1969944), *Induced Representations and Projective Modules*; [Serre 1971](https://doi.org/10.1007/bfb0058710), *Cohomologie des groupes discrets*


### Integral Symplectic Transvection Generation and Torelli Kernels

`PaperLib.Topology.SurfaceMappingClass.SymplecticGeneration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SurfaceMappingClass/SymplecticGeneration.lean) · 16 public theorems · 13 definitions · 960 lines

This module develops the Torelli kernel of group representations and establishes the inductive Euclidean-algorithm generation theorem for the integral symplectic group $\mathrm{Sp}_{2m}(\mathbb{Z})$ (`TauCeti.GLSymplecticFin m ℤ`) across all ranks $m \ge 0$:

1. **Torelli kernels**:
- `MonoidHom.torelliSubgroup` and `TauCeti.GLSymplecticFin.torelliSubgroup`: the normal Torelli kernel $\mathcal{I}(\rho) = \ker(\rho) \trianglelefteq G$ of a group homomorphism $\rho : G \to Q$ (and of an integral symplectic representation $\rho : G \to \mathrm{Sp}_{2m}(\mathbb{Z})$), together with the first isomorphism theorem `MonoidHom.quotientTorelliMulEquivOfSurjective` and `TauCeti.GLSymplecticFin.quotientTorelliMulEquivOfSurjective` when $\rho$ is surjective.
2. **Elementary symplectic transvection generation**:
- `TauCeti.GLSymplecticFin.elementaryTransvectionSet`: the finite set $\mathcal{S}_m$ of parameter-$1$ symplectic transvections along $e_i$, $f_i$ ($0 \le i < m$), and $e_i + f_j$ ($0 \le i, j < m$, $i \ne j$), with `TauCeti.GLSymplecticFin.finite_elementaryTransvectionSet`.
- `TauCeti.GLSymplecticFin.closure_elementaryTransvectionSet_eq_top` and `TauCeti.GLSymplecticFin.closure_symplecticTransvection_int_eq_top`: inductive Euclidean generation of $\mathrm{Sp}_{2m}(\mathbb{Z})$ by $\mathcal{S}_m$ and by all integral symplectic transvections $\tau_{v, c}$.
- `TauCeti.GLSymplecticFin.surjective_iff_elementaryTransvectionSet_subset_range` and `TauCeti.GLSymplecticFin.quotientTorelliMulEquivOfElementaryTransvectionSetSubsetRange`: characterization of surjective homomorphisms $\rho : G \to \mathrm{Sp}_{2m}(\mathbb{Z})$ via realization of $\mathcal{S}_m$.

**Main declarations**

- `MonoidHom.torelliSubgroup`, `MonoidHom.quotientTorelliMulEquivOfSurjective`
- `TauCeti.GLSymplecticFin.torelliSubgroup`, `TauCeti.GLSymplecticFin.quotientTorelliMulEquivOfSurjective`
- `TauCeti.GLSymplecticFin.elementaryTransvectionSet`, `TauCeti.GLSymplecticFin.finite_elementaryTransvectionSet`, `TauCeti.GLSymplecticFin.closure_elementaryTransvectionSet_eq_top`, `TauCeti.GLSymplecticFin.closure_symplecticTransvection_int_eq_top`, `TauCeti.GLSymplecticFin.surjective_iff_elementaryTransvectionSet_subset_range`, `TauCeti.GLSymplecticFin.quotientTorelliMulEquivOfElementaryTransvectionSetSubsetRange`

**Literature-linked results**

- *theorem, exact match* — Inductive Euclidean-algorithm proof that `Sp_{2m}(ℤ)` is generated by `elementaryTransvectionSet` (and by all integral symplectic transvections) and transvection criterion for surjectivity onto `Sp_{2m}(ℤ)`. (16 declarations; Hua & Reiner 1949; Farb & Margalit 2011)

**Sources**: [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*; [Ivanov 1992](https://doi.org/10.1090/mmono/115), *Subgroups of Teichmüller Modular Groups*; [Hua & Reiner 1949](https://doi.org/10.1090/s0002-9947-1949-0029942-0), *On the Generators of the Symplectic Modular Group*


### Canonical Integral Symplectic Representation of Surface Mapping Class Groups

`PaperLib.Topology.SurfaceMappingClass.SymplecticRepresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SurfaceMappingClass/SymplecticRepresentation.lean) · 9 public theorems · 13 definitions · 1,288 lines

Flags: 1 formalization caveat

This module constructs the canonical surjective integral symplectic representation $\Phi : \mathrm{Mod}^+(S) \twoheadrightarrow \mathrm{Sp}_{2g}(\mathbb{Z})$ in Lean with standard axioms for every closed, connected, oriented topological $2$-manifold $S$ of genus $g \ge 1$:

1. **Nonzero cup product on closed oriented surfaces of positive genus**: On $S^1 \times S^1$, the cohomology cross-product pairing (`CrossProduct`) evaluates a cup product of degree-$1$ integral classes nontrivially on $[S^1 \times S^1]$. For every genus $g \ge 2$, an explicit continuous radial-angle pinch map $\mathrm{PolygonQuotient}(\mathrm{orientableWord}\, g) \to \mathrm{PolygonQuotient}(\mathrm{orientableWord}\, 1) \simeq S^1 \times S^1$ collapsing handles $2, \dots, g$ to the basepoint is a local homeomorphism on a neighborhood of the disk center with a one-point fiber, hence has homological degree $\pm 1$ (`degree_eq_one_or_eq_neg_one_of_isLocalHomeomorphOn`); pulling back the torus cup product gives a nonzero cup product on `HyperbolicSurface hg2`, and by surface classification on every closed oriented surface of genus $g \ge 1$.
2. **Unipotent rigidity and orientation-character identification**: Combining Hurewicz (`hurewiczHomologyAddEquiv`), the universal coefficient theorem (`singularKronecker_bijective_of_projective_homology_lt`), and (under standard Lean axioms) Dehn--Nielsen--Baer surjectivity, the cup-product alternating form $\Omega$ on $H^1(S; \mathbb{Z}) \simeq \mathbb{Z}^{2g}$ satisfies $\Omega(M^{\mathsf{T}} u, M^{\mathsf{T}} v) = \deg_{\mathfrak{o}}(f)\,\Omega(u, v)$. Evaluating on transvections $\tau_{v, 1}$ and $\tau_{v, 1}^2$ forces $\Omega = c \cdot \omega_0$ with $c \ne 0$, identifying the homological mapping degree with `surfaceGroupSymplecticSign` (`mappingClassOrientationHom_eq_surfaceGroupSymplecticSign`).
3. **Canonical surjective representation**: Exported as `symplecticRepOfMarking`, `surjective_symplecticRepOfMarking`, `symplecticRepOfSurface`, and `surjective_symplecticRepOfSurface`, together with concrete witnesses in genera $g = 1$ (`Circle × Circle`) and $g = 3$ (`HyperbolicSurface`).

**Main declarations**

- `TauCeti.HomologicalOrientation.mappingClassOrientationHom_eq_surfaceGroupSymplecticSign`
- `TauCeti.HomologicalOrientation.symplecticRepOfMarking`, `TauCeti.HomologicalOrientation.coe_symplecticRepOfMarking`, `TauCeti.HomologicalOrientation.surjective_symplecticRepOfMarking`
- `TauCeti.HomologicalOrientation.exists_fundamentalGroupMulEquiv_orientable`
- `TauCeti.HomologicalOrientation.symplecticRepOfSurface`, `TauCeti.HomologicalOrientation.symplecticRepOfSurface_def`, `TauCeti.HomologicalOrientation.surjective_symplecticRepOfSurface`, `TauCeti.HomologicalOrientation.nontrivial_orientedMappingClassSubgroup_of_surfaceGenus_pos`
- `TauCeti.HomologicalOrientation.exists_surjective_symplecticRep_torus`, `TauCeti.HomologicalOrientation.exists_surjective_symplecticRep_genus_three`

**Literature-linked results**

- *theorem, exact match* — Compatibility between topological orientation sign and `surfaceGroupSymplecticSign`, basepoint/marking independence, and surjectivity of `Mod⁺(S) → Sp_{2g}(ℤ)` for all closed oriented surfaces of genus `g ≥ 1`. (9 declarations; Farb & Margalit 2011; Ivanov 1992; Hatcher 2002)

**Sources**: [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Ivanov 1992](https://doi.org/10.1090/mmono/115), *Subgroups of Teichmüller Modular Groups*


### Conjugacy Invariants, Intersection Angles, Simple Curves, and Collar Bounds on Teichmüller Space

`PaperLib.Topology.SurfaceMappingClass.TeichmullerInvariants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SurfaceMappingClass/TeichmullerInvariants.lean) · 85 public theorems · 14 definitions · 1,482 lines

Flags: 2 formalization caveats

This module develops global geometric invariants on `Fuchsian.TeichmullerSpace` for closed orientable hyperbolic surfaces of genus `g ≥ 2`:

1. **Conjugacy-invariant functions on `TeichmullerSpace hg`**: `traceSq`, `absTrace`, `lengthFn`, and `commutatorTraceFn`, together with continuity, hyperbolic trace-length identities, and the projective Fricke relation.
2. **Boundary topological invariance of axis intersections and intersection angles**: `axesIntersect`, `axesIntersect_mk_iff_basepoint`, `axesIntersect_iff_basepoint`, oriented angle `angleFn ∈ (0, 2π)`, unoriented angle `unorientedAngleFn ∈ (0, π)`, sine-squared and trace-cosine formulas, continuity of `unorientedAngleFn`, and exact relations between `angleFn` and `unorientedAngleFn`.
3. **Simple closed geodesic elements, Buser's collar inequality, and thin parts**: `IsSimpleElt`, `isSimpleElt_iff_simpleAxis_rep`, simplicity of standard cuffs (`isSimpleElt_standardCuff`) and handle duals (`isSimpleElt_handleDual`), Buser's collar inequality `buserCollar_lengthFn`, `thinPart`, `buserCollar_of_mem_thinPart`, and explicit basepoint intersection witnesses `nonempty_angle_spectrum_basepoint`.

**Public declarations** (extracted from source; the module docstring lists none)

`traceSq`, `traceSq_def`, `traceSq_mk`, `traceSq_one`, `traceSq_inv`, `traceSq_conj`, `traceSq_mul_comm`, `four_lt_traceSq`, `four_le_traceSq`, `continuous_traceSq`, `absTrace`, `absTrace_def`, `absTrace_mk`, `absTrace_one`, `absTrace_inv`, `absTrace_sq`, `absTrace_conj`, `absTrace_nonneg`, `two_lt_absTrace`, `two_le_absTrace`, `continuous_absTrace`, `lengthFn`, `lengthFn_def`, `lengthFn_one`, `lengthFn_inv`, `lengthFn_conj`, `lengthFn_pos`, `lengthFn_nonneg`, `lengthFn_mk`, `lengthFn_mk_eq_pslTranslationLength`, `absTrace_eq_two_mul_cosh_half_lengthFn`, `traceSq_eq_four_mul_cosh_sq_half_lengthFn`, `traceSq_sub_four_eq_four_mul_sinh_sq_half_lengthFn`, `continuous_lengthFn`, `commutatorTraceFn`, `commutatorTraceFn_def`, `commutatorTraceFn_mk`, `commutatorTraceFn_swap`, `commutatorTraceFn_inv_left`, `commutatorTraceFn_inv_right` …

**Literature-linked results**

- *theorem, exact match* — Hyperbolic trace-length and commutator-angle trigonometric identities, topological invariance of `axesIntersect` across `TeichmullerSpace`, continuity of lengths and unoriented angles, and Buser's collar inequality `sinh(ℓ(a)/2) sinh(ℓ(b)/2) > 1` for intersecting simple closed geodesics. (85 declarations; Buser 2010; Kerckhoff 1983; Wolpert 1982; Imayoshi & Taniguchi 1992)

**Sources**: [Buser 2010](https://doi.org/10.1007/978-0-8176-4992-0), *Geometry and Spectra of Compact Riemann Surfaces*; [Imayoshi & Taniguchi 1992](https://doi.org/10.1007/978-4-431-68174-8), *An Introduction to Teichmüller Spaces*; [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*; [Kerckhoff 1983](https://doi.org/10.2307/2007076), *The Nielsen Realization Problem*; [Wolpert 1982](https://doi.org/10.2307/2007011), *The Fenchel-Nielsen Deformation*


### Fuchsian Surface Representations and Teichmüller Space

`PaperLib.Topology.SurfaceMappingClass.TeichmullerSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SurfaceMappingClass/TeichmullerSpace.lean) · 82 public theorems · 15 definitions · 1,362 lines

Flags: 3 formalization caveats

This module develops even `PSL(2, ℝ)` trace invariants, geodesic axis intersection angles, marked cocompact Fuchsian surface representations, and the Teichmüller space `Fuchsian.TeichmullerSpace` for closed orientable hyperbolic surfaces of genus `g ≥ 2`.

**Main declarations**

- **Even `PSL(2, ℝ)` trace and commutator invariants (`namespace Fuchsian`)**: `pslTraceSq`, `pslAbsTrace`, `pslCommutator`, `pslCommutatorTrace`, and `two_mul_pslCommutatorTrace_eq`.
- **Geodesic axis intersection angles and trace formulas (`namespace Fuchsian`)**: `AxesIntersect`, `geodesicAxisAngle`, `geodesicAxisIntersectionAngle`, `geodesicAxisUnorientedAngle`, `sin_sq_geodesicAxisAngle_eq_commutator_trace`, and `cos_geodesicAxisAngle_eq_traceSq_diff`.
- **Marked Fuchsian surface representations and Teichmüller space**: `IsFuchsianSurfaceRep`, `basepointRep`, `isFuchsianSurfaceRep_basepoint`, `not_isFuchsianSurfaceRep_pslConjJ_basepoint`, `TeichmullerSpace`, and its quotient topology.

**Literature-linked results**

- *theorem, exact match* — Fricke commutator-trace identity, hyperbolic translation-length and axis-angle cosine/sine formulas, discrete faithful cocompact properties of `IsFuchsianSurfaceRep`, nonemptiness via the regular `4g`-gon Fuchsian group, and quotient topology of `TeichmullerSpace`. (82 declarations; Imayoshi & Taniguchi 1992; Buser 2010; Beardon 1983)

**Sources**: [Imayoshi & Taniguchi 1992](https://doi.org/10.1007/978-4-431-68174-8), *An Introduction to Teichmüller Spaces*; [Buser 2010](https://doi.org/10.1007/978-0-8176-4992-0), *Geometry and Spectra of Compact Riemann Surfaces*; [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*; [Gardiner & Lakic 2000](https://doi.org/10.1090/surv/076), *Quasiconformal Teichmüller Theory*


### Homological Torelli, Symplectic Congruence Subgroups, Minkowski, and Serre Rigidity

`PaperLib.Topology.SurfaceMappingClass.TorelliCongruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SurfaceMappingClass/TorelliCongruence.lean) · 38 public theorems · 4 definitions · 532 lines

This module defines the basepoint-independent homological Torelli subgroup $\mathcal{I}(X)$ of a path-connected space $X$, develops principal level-$\ell$ congruence subgroups of $\mathrm{Sp}_{2m}(\mathbb{Z})$ on top of the $\mathrm{GL}_d(\mathbb{Z})$ congruence and Minkowski torsion-freeness infrastructure in `PaperLib.GroupTheory.ArithmeticLattice.Congruence`, proves symplectic Minkowski torsion-freeness at level $\ell \ge 3$ together with sharpness at $\ell = 2$, and establishes Serre's finite-subgroup rigidity and virtual torsion-freeness for homomorphisms into $\mathrm{Sp}_{2m}(\mathbb{Z})$ with torsion-free Torelli kernel:

0. **Homological Torelli subgroup**:
- `Homeomorph.MappingClassGroup.homologicalTorelliSubgroup`: the normal kernel $\mathcal{I}(X) = \ker(\rho^{\mathrm{ab}}_{x_0}) \trianglelefteq \mathrm{Mod}^\pm(X)$ of the abelianized Hurewicz action on a path-connected space $X$, proved independent of $x_0 \in X$ (`homologicalTorelliSubgroup_eq`) and illustrated on $S^1$ (`homologicalTorelliSubgroup_circle_eq_bot`, `one_mem_and_mk_conjHomeomorph_notMem_homologicalTorelliSubgroup`).
1. **Symplectic principal congruence subgroups**:
- `TauCeti.GLSymplecticFin.modHom`: entrywise modulo-$\ell$ reduction $\pi_\ell : \mathrm{Sp}_{2m}(\mathbb{Z}) \to \mathrm{Sp}_{2m}(\mathbb{Z}/\ell\mathbb{Z})$.
- `TauCeti.GLSymplecticFin.principalCongruenceSubgroup`: the principal level-$\ell$ congruence subgroup $\Gamma_{2m}(\ell) = \ker(\pi_\ell)$ of $\mathrm{Sp}_{2m}(\mathbb{Z})$, bridged to `Matrix.GeneralLinearGroup.principalCongruenceSubgroupZMod` via `principalCongruenceSubgroup_eq_comap_subtype`, with entrywise divisibility characterization $\ell \mid (A_{i j} - \delta_{i j})$, normality, level-divisibility antitonicity, least-common-multiple intersections, and finite-index / quotient-cardinality divisibility and bounds for $\ell \ne 0$.
2. **Symplectic Minkowski torsion-freeness and level-$2$ sharpness**:
- `TauCeti.GLSymplecticFin.eq_one_of_isOfFinOrder_of_mem_principalCongruenceSubgroup` and `TauCeti.GLSymplecticFin.isMulTorsionFree_principalCongruenceSubgroup`: torsion-freeness of $\Gamma_{2m}(\ell)$ for $\ell \ge 3$, deduced from `Matrix.GeneralLinearGroup.eq_one_of_mem_principalCongruenceSubgroupZMod_of_isOfFinOrder` and contrasted with level-$2$ sharpness in positive rank (`neg_one_mem_principalCongruenceSubgroup_two`, `orderOf_neg_one_principalCongruenceSubgroup_two`, `not_isMulTorsionFree_principalCongruenceSubgroup_two`).
3. **Serre finite-subgroup rigidity**:
- For any group homomorphism $\rho : G \to \mathrm{Sp}_{2m}(\mathbb{Z})$ whose Torelli subgroup `torelliSubgroup ρ` is torsion-free (`IsMulTorsionFree (torelliSubgroup ρ)`) and any $\ell \ge 3$, the level-$\ell$ preimage $G[\ell] = \rho^{-1}(\Gamma_{2m}(\ell))$ is normal, torsion-free, and of finite index dividing and bounded by $|\mathrm{Sp}_{2m}(\mathbb{Z}/\ell\mathbb{Z})|$, and every finite subgroup $K \le G$ embeds injectively into $\mathrm{Sp}_{2m}(\mathbb{Z}/\ell\mathbb{Z})$ with $|K| \mid |\mathrm{Sp}_{2m}(\mathbb{Z}/\ell\mathbb{Z})|$.

**Main declarations**

- `Homeomorph.MappingClassGroup.homologicalTorelliSubgroup`, `Homeomorph.MappingClassGroup.homologicalTorelliSubgroup_eq`, `Homeomorph.MappingClassGroup.homologicalTorelliSubgroup_circle_eq_bot`, `Homeomorph.MappingClassGroup.one_mem_and_mk_conjHomeomorph_notMem_homologicalTorelliSubgroup`
- `TauCeti.GLSymplecticFin.modHom`, `TauCeti.GLSymplecticFin.principalCongruenceSubgroup`, `TauCeti.GLSymplecticFin.principalCongruenceSubgroup_eq_comap_subtype`, `TauCeti.GLSymplecticFin.mem_principalCongruenceSubgroup_iff_dvd`, `TauCeti.GLSymplecticFin.index_principalCongruenceSubgroup_dvd_card`, `TauCeti.GLSymplecticFin.index_principalCongruenceSubgroup_le_card`
- `TauCeti.GLSymplecticFin.eq_one_of_isOfFinOrder_of_mem_principalCongruenceSubgroup`, `TauCeti.GLSymplecticFin.isMulTorsionFree_principalCongruenceSubgroup`, `TauCeti.GLSymplecticFin.neg_one_mem_principalCongruenceSubgroup_two`, `TauCeti.GLSymplecticFin.orderOf_neg_one_principalCongruenceSubgroup_two`, `TauCeti.GLSymplecticFin.not_isMulTorsionFree_principalCongruenceSubgroup_two`
- `TauCeti.GLSymplecticFin.isMulTorsionFree_comap_principalCongruenceSubgroup`, `TauCeti.GLSymplecticFin.injective_domRestrict_modHom_comp_of_finite`, `TauCeti.GLSymplecticFin.card_subgroup_dvd_card_zmod_of_isMulTorsionFree_torelliSubgroup`

**Literature-linked results**

- *theorem, exact match* — Finite index `|Sp_{2m}(ℤ) : Sp_{2m}(ℤ)[ℓ]| ∣ |Sp_{2m}(ℤ/ℓℤ)|`, Minkowski torsion-freeness of `Sp_{2m}(ℤ)[ℓ]` for `ℓ ≥ 3` (with `-I` order-2 sharpness at `ℓ = 2`), and Serre's theorem that finite subgroups embed into `Sp_{2m}(ℤ/ℓℤ)` whenever the Torelli subgroup is torsion-free. (38 declarations; Serre 1971; Ivanov 1992; Farb & Margalit 2011)

**Sources**: [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*; [Ivanov 1992](https://doi.org/10.1090/mmono/115), *Subgroups of Teichmüller Modular Groups*; [Brown 1976](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Serre 1971](https://doi.org/10.1007/bfb0058710), *Cohomologie des groupes discrets*


### Torus Coordinate Bouquet, Linear Splitting, Coordinate Twists, and Conditional DNB

`PaperLib.Topology.SurfaceMappingClass.Torus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SurfaceMappingClass/Torus.lean) · 39 public theorems · 10 definitions · 536 lines

This module establishes the Alexander coordinate-bouquet triviality, surjective linear $\mathrm{GL}_2(\mathbb{Z})$ splitting, coordinate meridian/longitude Dehn twists, and conditional Dehn--Nielsen--Baer upgrade on the two-torus $\mathbb{T}^2 = S^1 \times S^1$:

1. **Coordinate-bouquet Alexander triviality (`thm:smc-annulus-and-torus`(ii)(a))**:
- Every self-homeomorphism of `Circle × Circle` fixing `Circle.torusCoordBouquet` (`(S¹ × {1}) ∪ ({1} × S¹)`) pointwise belongs to `Homeomorph.relIsotopyIdentitySubgroup` via `Homeomorph.exists_ambientIsotopy_final_eq_of_apply_mk_one_eq`, making `Homeomorph.RelMappingClassGroup (Circle × Circle) Circle.torusCoordBouquet` trivial.
2. **Monomial `GL₂(ℤ)` splitting (`thm:smc-annulus-and-torus`(ii)(b))**:
- Assigning to each `h : Circle × Circle ≃ₜ Circle × Circle` its homotopy monomial matrix defines `Homeomorph.torusMatrixHom`, which vanishes on `isotopyIdentitySubgroup` and descends to the surjective homomorphism `Homeomorph.MappingClassGroup.torusGLHom` split by the injective monomial action `Matrix.GeneralLinearGroup.torusMappingClassHom`.
- Classes in `torusGLHom.ker` are represented by homeomorphisms homotopic to `id`, and vanish whenever ambiently isotopic to a homeomorphism fixing `Circle.torusCoordBouquet`.
3. **Meridian and longitude twists (`thm:smc-annulus-and-torus`(ii)(c))**:
- `Homeomorph.torusMeridianTwist` (`(a, b) ↦ (a * b, b)`) and `Homeomorph.torusLongitudeTwist` (`(a, b) ↦ (a, a * b)`) equal the monomial homeomorphisms of the elementary shear transvections in `SL(2, ℤ)`, satisfy the braid relation `D₁ * D₂⁻¹ * D₁ = D₂⁻¹ * D₁ * D₂⁻¹`, and generate the modular subgroup `(torusMappingClassHom.comp Matrix.SpecialLinearGroup.toGL).range`.
4. **Conditional Dehn--Nielsen--Baer isomorphism (`thm:smc-annulus-and-torus`(ii)(d))**:
- Under `Homeomorph.TorusDehnNielsenBaerProperty`, `torusGLHom` has trivial kernel and upgrades to `Homeomorph.TorusDehnNielsenBaerProperty.torusMappingClassMulEquiv` with inverse `torusMappingClassHom`, identifying `SL(2, ℤ)`'s preimage with the subgroup generated by `[torusMeridianTwist]` and `[torusLongitudeTwist]`.

**Main declarations**

- `Circle.torusCoordBouquet`, `Homeomorph.mem_relIsotopyIdentitySubgroup_torusCoordBouquet`, `Homeomorph.relIsotopyIdentitySubgroup_torusCoordBouquet_eq_top`, `Homeomorph.instSubsingletonRelMappingClassGroupTorusCoordBouquet`
- `Homeomorph.torusMatrixHom`, `Homeomorph.MappingClassGroup.torusGLHom`, `Matrix.GeneralLinearGroup.torusMappingClassHom`, `Homeomorph.MappingClassGroup.torusGLHom_comp_torusMappingClassHom`, `Homeomorph.MappingClassGroup.mem_ker_torusGLHom_mk_iff`, `Homeomorph.MappingClassGroup.mk_eq_one_of_ambientIsotopy_fixing_torusCoordBouquet`
- `Homeomorph.torusMeridianTwist`, `Homeomorph.torusLongitudeTwist`, `Homeomorph.torusMeridianSL`, `Homeomorph.torusLongitudeSL`, `Homeomorph.torusMeridianTwist_braid_torusLongitudeTwist`, `Homeomorph.closure_mk_torusMeridian_torusLongitude_eq_range`
- `Homeomorph.TorusDehnNielsenBaerProperty`, `Homeomorph.TorusDehnNielsenBaerProperty.ker_torusGLHom_eq_bot`, `Homeomorph.TorusDehnNielsenBaerProperty.bijective_torusGLHom`, `Homeomorph.TorusDehnNielsenBaerProperty.torusMappingClassMulEquiv`, `Homeomorph.TorusDehnNielsenBaerProperty.comap_sl2_torusGLHom_eq_closure`

**Literature-linked results**

- *theorem, exact match* — Alexander triviality of homeomorphisms fixing `torusCoordBouquet`, split surjectivity of `torusGLHom`, braid relation `D₁ D₂ D₁ = D₂ D₁ D₂` and generation of `SL₂(ℤ)`, and isomorphism `Mod(T²) ≃* GL₂(ℤ)` under `TorusDehnNielsenBaerProperty`. (39 declarations; Farb & Margalit 2011; Dehn 1987; Zieschang, Vogt & Coldewey 1980)

**Sources**: [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*; [Zieschang, Vogt & Coldewey 1980](https://doi.org/10.1007/bfb0089692), *Surfaces and Planar Discontinuous Groups*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Dehn 1987](https://doi.org/10.1007/978-1-4612-4668-8), *Papers on Group Theory and Topology*


### Unconditional Torus Dehn--Nielsen--Baer Theorem

`PaperLib.Topology.SurfaceMappingClass.TorusBaer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SurfaceMappingClass/TorusBaer.lean) · 2 public theorems · 1 definitions · 1,031 lines

This module completes the unconditional proof under standard Lean axioms of the torus Dehn--Nielsen--Baer theorem (`Homeomorph.torusDehnNielsenBaerProperty_proved`) and derives the unconditional bijectivity of `toOutFundamentalGroup` on `Circle × Circle` (`Homeomorph.MappingClassGroup.bijective_toOutFundamentalGroup_torus_proved`):

1. **Strip core-curve isotopy (`exists_ambientIsotopy_torus_strip_core`)**:
- Any simple `1`-quasi-periodic curve `α : ℝ → ℂ` strictly inside an open horizontal strip `{z | a < z.im ∧ z.im < b}` of height `b - a < 1` is ambiently isotopic in `Circle × Circle` to the midline `S¹ × {exp(2π i (a + b) / 2)}` via an isotopy supported in the strip, using `exists_ambientIsotopy_compactAnnulus_core` and `hasContinuousLogOn_sub_iff_notMem_filledHull`.
2. **Meridian-fixing isotopy reduction (`mem_isotopyIdentitySubgroup_of_fix_meridian`)**:
- Any `h : Circle × Circle ≃ₜ Circle × Circle` homotopic to `id` and fixing `S¹ × {1}` pointwise lifts to a `ℤ²`-equivariant `F : ℂ ≃ₜ ℂ` fixing `ℝ × {0}` and `ℝ × {1}` pointwise, restricts to a zero-twist boundary-fixing homeomorphism of `CompactAnnulus`, is ambiently isotopic to `id` rel `annulusBoundary` by `exists_ambientIsotopy_annulus_rel_boundary_of_zero_twist`, and descends back to an ambient isotopy on `Circle × Circle`.
3. **Unconditional Torus DNB (`Homeomorph.torusDehnNielsenBaerProperty_proved`)**:
- Combines Step 1a (`exists_polygonal_torus_meridian` + strip core isotopy), Step 1b (`exists_ambientIsotopy_torus_disjoint_horizontal`), Step 1c (vertical rotation + strip core isotopy + circle orientation-preserving isotopy on `S¹ × {1}`), and Step 2 to prove `Homeomorph.torusDehnNielsenBaerProperty_proved` and `Homeomorph.MappingClassGroup.bijective_toOutFundamentalGroup_torus_proved`.

**Public declarations** (extracted from source; the module docstring lists none)

`torusDehnNielsenBaerProperty_proved`, `bijective_toOutFundamentalGroup_torus_proved`

**Literature-linked results**

- *theorem, exact match* — Polygonal meridian approximation, innermost bigon elimination on `ℂ`, classification of essential curves by primitive slope, and unconditional proof of the torus Dehn–Nielsen–Baer theorem `Mod(T²) ≃* Out(π₁(T²)) ≃* GL₂(ℤ)`. (2 declarations; Baer 1928; Epstein 1966; Farb & Margalit 2011; Zieschang, Vogt & Coldewey 1980)

**Sources**: [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*; [Zieschang, Vogt & Coldewey 1980](https://doi.org/10.1007/bfb0089692), *Surfaces and Planar Discontinuous Groups*; [Moise 1977](https://doi.org/10.1007/978-1-4612-9906-6), *Geometric Topology in Dimensions 2 and 3*; [Baer 1928](https://doi.org/10.1515/crll.1928.159.101), *Isotopie von Kurven auf orientierbaren, geschlossenen Flächen und ihr Zusammenhang mit der topologischen Deformation der Flächen*; [Epstein 1966](https://doi.org/10.1007/bf02392203), *Curves on 2-manifolds and isotopies*


### Planar Bigon and Collar Infrastructure for Curves on the Two-Torus

`PaperLib.Topology.SurfaceMappingClass.TorusBigon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SurfaceMappingClass/TorusBigon.lean) · 11 public theorems · 1 definitions · 1,282 lines

Under standard Lean axioms, planar bigon, theta-graph circular-arc selection, extended-bigon filled-hull, and local collar-parametrization lemmas supporting the classification of essential simple closed curves on `Circle × Circle` in `PaperLib.Topology.SurfaceMappingClass.TorusPants`.

**Main declarations**

- `TopologicalSpace.isJordanCurve_bottom_bigon`
- `TopologicalSpace.bigon_props_of_not_mem_jordanInside`
- `TopologicalSpace.exists_circularArc_not_mem_jordanInside`
- `TopologicalSpace.filledHull_ext_subset_union_collar`
- `TopologicalSpace.exists_homeo_circleDegree_of_ambientIsotopic`
- `TopologicalSpace.exists_openArc_component_circle`
- `TopologicalSpace.collar_nhd_vertical`
- `TopologicalSpace.mem_exp_Ioo_of_ne`
- `TopologicalSpace.collar_arc_subset_openArc`
- `TopologicalSpace.exists_liftC_arc_path`
- `TopologicalSpace.polar_box_no_crossing_openArc`

**Literature-linked results**

- *theorem, exact match* — Polygonal meridian approximation, innermost bigon elimination on `ℂ`, classification of essential curves by primitive slope, and unconditional proof of the torus Dehn–Nielsen–Baer theorem `Mod(T²) ≃* Out(π₁(T²)) ≃* GL₂(ℤ)`. (11 declarations; Baer 1928; Epstein 1966; Farb & Margalit 2011; Zieschang, Vogt & Coldewey 1980)

**Sources**: [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*; [Zieschang, Vogt & Coldewey 1980](https://doi.org/10.1007/bfb0089692), *Surfaces and Planar Discontinuous Groups*; [Moise 1977](https://doi.org/10.1007/978-1-4612-9906-6), *Geometric Topology in Dimensions 2 and 3*; [Baer 1928](https://doi.org/10.1515/crll.1928.159.101), *Isotopie von Kurven auf orientierbaren, geschlossenen Flächen und ihr Zusammenhang mit der topologischen Deformation der Flächen*; [Epstein 1966](https://doi.org/10.1007/bf02392203), *Curves on 2-manifolds and isotopies*


### Innermost Right-Sided Bigon Selection on the Two-Torus

`PaperLib.Topology.SurfaceMappingClass.TorusInnerBigon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SurfaceMappingClass/TorusInnerBigon.lean) · 1 public theorems · 0 definitions · 739 lines

Given a simple `(-I)`-quasi-periodic curve `γ : ℝ → ℂ` satisfying `IsVertTorusCurve x₀ γ` with at least one vertical crossing in `[0, 1)`, this module selects an innermost right-sided excursion `(m₀, a₀, b₀)` (`a₀ < b₀ < a₀ + 1`) minimizing vertical endpoint separation `|(γ b₀).im - (γ a₀).im|`, and establishes:

- `TauCeti.exists_innermost_vertTorus_bigon`: the Jordan bigon `B₀ = filledHull (((γ · + m₀) '' Icc a₀ b₀) ∪ segment ℝ (γ a₀ + m₀) (γ b₀ + m₀))` lies in `{z | x₀ ≤ z.re < x₀ + 1}`, avoids all other curve points `γ t + m`, and is disjoint from all nonzero `ℤ²`-translates `B₀ + m + n * i`.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_innermost_vertTorus_bigon`

**Literature-linked results**

- *theorem, exact match* — Polygonal meridian approximation, innermost bigon elimination on `ℂ`, classification of essential curves by primitive slope, and unconditional proof of the torus Dehn–Nielsen–Baer theorem `Mod(T²) ≃* Out(π₁(T²)) ≃* GL₂(ℤ)`. (1 declaration; Baer 1928; Epstein 1966; Farb & Margalit 2011; Zieschang, Vogt & Coldewey 1980)

**Sources**: [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*; [Zieschang, Vogt & Coldewey 1980](https://doi.org/10.1007/bfb0089692), *Surfaces and Planar Discontinuous Groups*; [Moise 1977](https://doi.org/10.1007/978-1-4612-9906-6), *Geometric Topology in Dimensions 2 and 3*; [Baer 1928](https://doi.org/10.1515/crll.1928.159.101), *Isotopie von Kurven auf orientierbaren, geschlossenen Flächen und ihr Zusammenhang mit der topologischen Deformation der Flächen*; [Epstein 1966](https://doi.org/10.1007/bf02392203), *Curves on 2-manifolds and isotopies*


### Polygonal Meridian Approximation and Core-Curve Isotopy on the Two-Torus

`PaperLib.Topology.SurfaceMappingClass.TorusMeridian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SurfaceMappingClass/TorusMeridian.lean) · 1 public theorems · 4 definitions · 1,116 lines

Given a self-homeomorphism `h : Circle × Circle ≃ₜ Circle × Circle` homotopic to `id` with `ℤ²`-equivariant lift `F : ℂ ≃ₜ ℂ`, this module performs Step 1a of the torus Baer theorem:

1. **Simple `1`-quasi-periodic polygonal meridian (`exists_polygonal_torus_meridian`)**:
- Samples `F` along `[0, 1] × {0}` at fine mesh `1 / N` inside the bicollar tube `F '' {-1/4 < im < 1/4}`, eliminates self-intersections by finite polygonal shortcutting while tracking edge localization indices (preventing shifted intersections `|k₁ - k₂| ≥ N/4`), and chooses a generic horizontal level `y₀ ∈ (0, 1)` avoiding all vertex heights so the resulting piecewise-linear curve `γ : ℝ → ℂ` satisfies `IsTorusMeridianCurve y₀ γ`.
2. **Core-curve isotopy in the bicollar (`exists_ambientIsotopy_torus_meridian_to_polygonal`)**:
- Pulls `γ` back through `F` to a simple `1`-quasi-periodic curve inside the standard strip `{-1/4 < im < 1/4}`, embeds it as a Jordan curve in the complex annulus `1 < ‖z‖ < 2` enclosing `0` (proved via `hasContinuousLogOn_sub_iff_notMem_filledHull`), applies `exists_ambientIsotopy_compactAnnulus_core`, and pushes the resulting boundary-fixing annulus isotopy forward into `Circle × Circle` via `F` to isotope `h '' (S¹ × {1})` onto `torusCover '' range γ`.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_polygonal_torus_meridian`

**Literature-linked results**

- *theorem, exact match* — Polygonal meridian approximation, innermost bigon elimination on `ℂ`, classification of essential curves by primitive slope, and unconditional proof of the torus Dehn–Nielsen–Baer theorem `Mod(T²) ≃* Out(π₁(T²)) ≃* GL₂(ℤ)`. (1 declaration; Baer 1928; Epstein 1966; Farb & Margalit 2011; Zieschang, Vogt & Coldewey 1980)

**Sources**: [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*; [Zieschang, Vogt & Coldewey 1980](https://doi.org/10.1007/bfb0089692), *Surfaces and Planar Discontinuous Groups*; [Moise 1977](https://doi.org/10.1007/978-1-4612-9906-6), *Geometric Topology in Dimensions 2 and 3*; [Baer 1928](https://doi.org/10.1515/crll.1928.159.101), *Isotopie von Kurven auf orientierbaren, geschlossenen Flächen und ihr Zusammenhang mit der topologischen Deformation der Flächen*; [Epstein 1966](https://doi.org/10.1007/bf02392203), *Curves on 2-manifolds and isotopies*


### Classification of Essential Curves and Pants-Graph Connectivity on the Two-Torus

`PaperLib.Topology.SurfaceMappingClass.TorusPants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SurfaceMappingClass/TorusPants.lean) · 4 public theorems · 0 definitions · 1,397 lines

Under standard Lean axioms, classification of essential simple closed curves on `Circle × Circle` up to ambient isotopy, maximality of singletons among disjoint curve systems on `Circle × Circle`, and unconditional connectivity of the Hatcher--Thurston pants graph `pantsGraph (Circle × Circle)`.

**Main declarations**

- `TopologicalSpace.exists_primitiveSlope_ambientIsotopic_torusLinearCurve`
- `TopologicalSpace.surjective_torusLinearCurveClass`
- `TopologicalSpace.card_le_one_of_isDisjointCurveSystem_torus`
- `TopologicalSpace.connected_pantsGraph_torus_pure`

**Literature-linked results**

- *theorem, exact match* — Bijection between isotopy classes of essential simple closed curves on `S¹ × S¹` and primitive slopes, singleton bound on disjoint curve systems, and connectivity of `pantsGraph (Circle × Circle)`. (4 declarations; Hatcher & Thurston 1980; Farb & Margalit 2011; Baer 1928)

**Sources**: [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Hatcher & Thurston 1980](https://doi.org/10.1016/0040-9383(80)90009-9), *A presentation for the mapping class group of a closed orientable surface*; [Baer 1928](https://doi.org/10.1515/crll.1928.159.101), *Isotopie von Kurven auf orientierbaren, geschlossenen Flächen und ihr Zusammenhang mit der topologischen Deformation der Flächen*


### Torus Cylinder Covering, Brick-Wall Taming, and Radial Winding Trichotomy

`PaperLib.Topology.SurfaceMappingClass.TorusTaming` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SurfaceMappingClass/TorusTaming.lean) · 28 public theorems · 7 definitions · 1,237 lines

Flags: 1 formalization caveat

Builds the analytic and topological infrastructure needed for (under standard Lean axioms) classification of essential simple closed curves on `Circle × Circle`:

1. The exponential-polar cylinder map `expCyl : Circle × ℝ → ℂ`, the torus covering map `torusCover`, and the punctured-plane covering map `torusPlaneCover`.
2. The disjoint-from-meridian base case `isAmbientlyIsotopicSet_torusMeridianCurve_of_disjoint`.
3. Homological slope reduction `exists_gl_slope_zero_of_isEssential` and brick-wall taming `exists_tamed_brick_curve` with a uniform radial collar `HasUniformCollar`.
4. The radial winding-degree trichotomy `radialLoop_degree_trichotomy` and circular arc paths `circArcPath`.

**Public declarations** (extracted from source; the module docstring lists none)

`expCyl`, `expCyl_def`, `norm_expCyl`, `expCyl_ne_zero`, `expCyl_div_norm`, `continuous_expCyl`, `expCyl_injective`, `isOpen_image_expCyl`, `torusCover`, `torusCover_def`, `continuous_torusCover`, `isLocalHomeomorph_torusCover`, `injOn_torusCover_Ioo`, `torusCover_image_Ioo`, `torusPlaneCover`, `torusPlaneCover_expCyl`, `torusPlaneCover_of_ne_zero`, `continuousOn_torusPlaneCover`, `expCyl_image_Ioo`, `isOpenEmbedding_torusPlaneCover_of_injOn`, `isOpenEmbedding_torusPlaneCover_openAnnulus`, `isAmbientlyIsotopicSet_torusMeridianCurve_of_disjoint`, `HasUniformCollar`, `hasUniformCollar_iff`, `exists_gl_slope_zero_of_isEssential`, `exists_lift_of_circleDegree_eq_zero`, `exists_tamed_brick_curve`, `radialLoop`, `coe_radialLoop_apply`, `radialLoop_degree_trichotomy`, `circArcPath`, `circArcPath_apply`, `circArcPath_injective`, `circArcPath_range`

**Literature-linked results**

- *theorem, exact match* — Polygonal meridian approximation, innermost bigon elimination on `ℂ`, classification of essential curves by primitive slope, and unconditional proof of the torus Dehn–Nielsen–Baer theorem `Mod(T²) ≃* Out(π₁(T²)) ≃* GL₂(ℤ)`. (28 declarations; Baer 1928; Epstein 1966; Farb & Margalit 2011; Zieschang, Vogt & Coldewey 1980)

**Sources**: [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*; [Zieschang, Vogt & Coldewey 1980](https://doi.org/10.1007/bfb0089692), *Surfaces and Planar Discontinuous Groups*; [Moise 1977](https://doi.org/10.1007/978-1-4612-9906-6), *Geometric Topology in Dimensions 2 and 3*; [Epstein 1966](https://doi.org/10.1007/bf02392203), *Curves on 2-manifolds and isotopies*; [Baer 1928](https://doi.org/10.1515/crll.1928.159.101), *Isotopie von Kurven auf orientierbaren, geschlossenen Flächen und ihr Zusammenhang mit der topologischen Deformation der Flächen*


### Oriented Triangulations and Reduction to a Single Disk Polygon

`PaperLib.Topology.SurfaceMappingClass.TriangulationToDisk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SurfaceMappingClass/TriangulationToDisk.lean) · 3 public theorems · 12 definitions · 808 lines

Defines finite combinatorial oriented triangulations (`TopologicalSpace.OrientedTriangulation`) and their topological surface quotients (`TopologicalSpace.TriangulationQuotient`), and proves that every finite nonempty connected oriented triangulation quotient is homeomorphic to a single closed-disk `n`-gon quotient `TopologicalSpace.DiskPolyQuotient n p` (`n ≥ 3`) with a fixed-point-free involutive side-pairing `p`.

**Public declarations** (extracted from source; the module docstring lists none)

`OrientedTriangulation`, `stdTriangle`, `stdTriangle_eq`, `triangulationRel`, `triangulationSetoid`, `triangulationSetoid_r`, `TriangulationQuotient`, `triangulationQuotientHomeomorph`, `triangulation_exists_diskPolyQuotient`

**Literature-linked results**

- *theorem, exact match* — Homological orientation of unoriented surface triangulations, spanning-tree reduction of connected oriented triangulations to a single `DiskPolyQuotient`, and classification of closed orientable cellular surfaces into `S²`, `S¹ × S¹`, or `HyperbolicSurface g` (`g ≥ 2`). (3 declarations; Thomassen 1992; Massey 1991; Moise 1977)

**Sources**: [Massey 1991](https://doi.org/10.1007/978-1-4939-9063-4), *A Basic Course in Algebraic Topology*; [Moise 1977](https://doi.org/10.1007/978-1-4612-9906-6), *Geometric Topology in Dimensions 2 and 3*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Zieschang, Vogt & Coldewey 1980](https://doi.org/10.1007/bfb0089692), *Surfaces and Planar Discontinuous Groups*; [Thomassen 1992](https://doi.org/10.2307/2324180), *The Jordan-Schonflies Theorem and the Classification of Surface*


### Handedness Dichotomy for Non-Separating Hyperbolic Triples

`PaperLib.Topology.SurfaceMappingClass.TripleHandedness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SurfaceMappingClass/TripleHandedness.lean) · 6 public theorems · 0 definitions · 476 lines

This module proves the orientation dichotomy and translation-sign criterion for any non-separating triple `u * v * w = 1` of hyperbolic elements in `PSL(2, ℝ)`:

1. `isCCWInwardTriple_of_endpoints_eq` and `hyperbolicAxis_inv_endpoints`: endpoint invariance of `IsCCWInwardTriple` and reversal of ideal endpoints for `g⁻¹`.
2. `tau_neg_of_isCCWInwardTriple`: on any counterclockwise inward triple with `u * v * w = 1`, the translation parameters along the inwardly oriented axes are strictly negative.
3. `isCCWInwardTriple_mul_pslS_dichotomy`: either `(axis u * pslS, axis v * pslS, axis w * pslS)` is `IsCCWInwardTriple` or its reversed inverse triple is `IsCCWInwardTriple`, characterized by `attractingFixedPoint v ∈ boundaryLeftHalfPlane (axis u * pslS)`.

**Public declarations** (extracted from source; the module docstring lists none)

`isCCWInwardTriple_of_endpoints_eq`, `mem_boundaryLeftHalfPlane_mul_pslS_iff`, `hyperbolicAxis_inv_endpoints`, `boundaryLeftHalfPlane_hyperbolicAxis_inv_mul_pslS`, `tau_neg_of_isCCWInwardTriple`, `isCCWInwardTriple_mul_pslS_dichotomy`

**Literature-linked results**

- *theorem, close match* — Sign negativity of inward translation parameters on counterclockwise hyperbolic triples `u v w = 1` in `PSL(2, ℝ)` and cyclic handedness dichotomy between `(u, v, w)` and `(w⁻¹, v⁻¹, u⁻¹)`. (6 declarations; Buser 2010; Beardon 1983; Imayoshi & Taniguchi 1992)

**Sources**: [Buser 2010](https://doi.org/10.1007/978-0-8176-4992-0), *Geometry and Spectra of Compact Riemann Surfaces*; [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*; [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*; [Imayoshi & Taniguchi 1992](https://doi.org/10.1007/978-4-431-68174-8), *An Introduction to Teichmüller Spaces*


### Fenchel–Nielsen Twist Deformations, Limit-Set Convergence, and Intersection Angle Variation

`PaperLib.Topology.SurfaceMappingClass.TwistDeformation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SurfaceMappingClass/TwistDeformation.lean) · 17 public theorems · 1 definitions · 1,320 lines

This module develops Kerckhoff–Wolpert Fenchel–Nielsen twist deformations along simple closed geodesics on `Fuchsian.TeichmullerSpace` for closed orientable hyperbolic surfaces of genus `g ≥ 2`, proving every result unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Base-case and hypothesis-sharpness witnesses**:
- `tendsto_twistShear_smul_atTop_and_atBot`, `kerckhoff_twist_at_zero_witness`, and `not_exists_lengthPreserving_angle_tendsto_of_not_isSimpleElt`.
2. **Kerckhoff–Wolpert Fenchel–Nielsen twist theorem**:
- `kerckhoff_fenchelNielsenTwist`: continuous 1-parameter Fenchel–Nielsen left-twist curve on `TeichmullerSpace hg` along a simple element `a`, together with lifted representations and orientation-preserving equivariant boundary homeomorphisms fixing `regionStabilizer r P` and shearing every boundary edge of `P` (proved via the collar-smoothed earthquake construction in `PaperLib.LowDimTopology.MappingClassGroup.EarthquakeBoundaryShear`).
3. **Geometric corollaries**:
- `fnTwist`, `fnTwist_zero`, `continuous_fnTwist`, `exists_lift_fnTwist`, `lengthFn_fnTwist_self`.
- Ideal boundary convergence (`fnTwist_boundaryMap_eq_and_tendsto_limitSet`) and uniform hyperbolic distance divergence for separated geodesics (`fnTwist_tendsto_dist_of_areSeparatedGeodesics`).
- Full `(0, π)` angle range when twisting along an intersecting simple geodesic (`tendsto_unorientedAngleFn_fnTwist_zero_and_pi`, `range_unorientedAngleFn_fnTwist_eq_Ioo`, `range_unorientedAngleFn_eq_Ioo_of_isSimpleElt`).
- Generic intersection oscillation bound (`fnTwist_unorientedAngleFn_bounded_away_pi_or_zero`, `fnTwist_unorientedAngleFn_bounded_away_pi_up_to_inv`) and single-intersection rigidity (`eq_zero_and_simultaneous_conj_of_unorientedAngleFn_sub_const`).

**Public declarations** (extracted from source; the module docstring lists none)

`tendsto_twistShear_smul_atTop_and_atBot`, `kerckhoff_twist_at_zero_witness`, `not_exists_lengthPreserving_angle_tendsto_of_not_isSimpleElt`, `kerckhoff_fenchelNielsenTwist`, `fnTwist`, `fnTwist_def`, `fnTwist_zero`, `continuous_fnTwist`, `exists_lift_fnTwist`, `lengthFn_fnTwist_self`, `fnTwist_boundaryMap_eq_and_tendsto_limitSet`, `fnTwist_tendsto_dist_of_areSeparatedGeodesics`, `tendsto_unorientedAngleFn_fnTwist_zero_and_pi`, `range_unorientedAngleFn_fnTwist_eq_Ioo`, `range_unorientedAngleFn_eq_Ioo_of_isSimpleElt`, `fnTwist_unorientedAngleFn_bounded_away_pi_or_zero`, `fnTwist_unorientedAngleFn_bounded_away_pi_up_to_inv`, `eq_zero_and_simultaneous_conj_of_unorientedAngleFn_sub_const`

**Literature-linked results**

- *theorem, exact match* — Kerckhoff–Wolpert Fenchel–Nielsen twist theorem: invariance of cuff lengths, limit-set shear convergence to the twist axis endpoints, monotonic/surjective variation `(0, π)` of transverse intersection angles, and non-simple sharpness counterexample. (17 declarations; Kerckhoff 1983; Wolpert 1982; Wolpert 1981; Wolpert 1983)

**Sources**: [Imayoshi & Taniguchi 1992](https://doi.org/10.1007/978-4-431-68174-8), *An Introduction to Teichmüller Spaces*; [Buser 2010](https://doi.org/10.1007/978-0-8176-4992-0), *Geometry and Spectra of Compact Riemann Surfaces*; [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*; [Kerckhoff 1983](https://doi.org/10.2307/2007076), *The Nielsen Realization Problem*; [Wolpert 1982](https://doi.org/10.2307/2007011), *The Fenchel-Nielsen Deformation*; [Wolpert 1981](https://doi.org/10.1007/bf02566203), *An elementary formula for the Fenchel-Nielsen twist*; [Wolpert 1983](https://doi.org/10.2307/2007075), *On the Symplectic Geometry of Deformations of a Hyperbolic Surface*


### Dehn–Lickorish Finite Dehn Twist Generation Theorem

`PaperLib.Topology.SurfaceMappingClass.TwistGeneration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SurfaceMappingClass/TwistGeneration.lean) · 9 public theorems · 0 definitions · 234 lines

Pure-proof under standard Lean axioms establishing the Dehn–Lickorish theorem that the oriented mapping class group $\mathrm{Mod}^+(S)$ of any closed oriented topological surface $S$ is generated by finitely many Dehn twists, together with its standard corollaries:

1. **Main theorem (under standard Lean axioms)**:
- `Homeomorph.MappingClassGroup.lickorish_dehnTwist_generation`: existence of a finite set $F \subseteq \mathrm{dehnTwistGeneratorSet}(S)$ generating $\mathrm{Mod}^+(S)$, proved unconditionally in `TwistGenerationProof.TwistGenerationAssembly`.
2. **Standard consequences**:
- `Homeomorph.MappingClassGroup.closure_dehnTwistGeneratorSet_eq_orientedMappingClassSubgroup`: exact equality $\langle \mathrm{dehnTwistGeneratorSet}(S) \rangle = \mathrm{Mod}^+(S)$.
- `Homeomorph.MappingClassGroup.fg_orientedMappingClassSubgroup`, `Homeomorph.MappingClassGroup.group_fg_orientedMappingClassSubgroup`, and `Homeomorph.MappingClassGroup.group_fg_mappingClassGroup`: finite generation of both $\mathrm{Mod}^+(S)$ and the extended mapping class group $\mathrm{Mod}^\pm(S)$.
- `Homeomorph.MappingClassGroup.exists_finset_dehnTwist_insert_rev_closure_eq_top`: any orientation-reversing homeomorphism together with finitely many Dehn twists generates $\mathrm{Mod}^\pm(S)$.
- Pushforward along any homomorphism and surjectivity criterion for integral symplectic representations $\mathrm{Mod}^\pm(S) \to \mathrm{Sp}_{2m}(\mathbb{Z})$: `Homeomorph.MappingClassGroup.map_orientedMappingClassSubgroup_eq_closure_dehnTwistGeneratorSet` and `Homeomorph.MappingClassGroup.surjective_restrict_symplectic_iff_elementaryTransvectionSet_subset`.
- `Homeomorph.MappingClassGroup.exists_finset_dehnTwist_generation_piAddCircle`: explicit specialization on the canonical oriented $2$-torus $(\mathbb{R}/\mathbb{Z})^2$.

**Main declarations**

- `Homeomorph.MappingClassGroup.lickorish_dehnTwist_generation`, `Homeomorph.MappingClassGroup.closure_dehnTwistGeneratorSet_eq_orientedMappingClassSubgroup`, `Homeomorph.MappingClassGroup.fg_orientedMappingClassSubgroup`, `Homeomorph.MappingClassGroup.group_fg_orientedMappingClassSubgroup`, `Homeomorph.MappingClassGroup.group_fg_mappingClassGroup`, `Homeomorph.MappingClassGroup.exists_finset_dehnTwist_insert_rev_closure_eq_top`, `Homeomorph.MappingClassGroup.map_orientedMappingClassSubgroup_eq_closure_dehnTwistGeneratorSet`, `Homeomorph.MappingClassGroup.surjective_restrict_symplectic_iff_elementaryTransvectionSet_subset`, `Homeomorph.MappingClassGroup.exists_finset_dehnTwist_generation_piAddCircle`

**Literature-linked results**

- *theorem, exact match* — The Dehn–Lickorish theorem proving that `Mod⁺(S)` is generated by finitely many Dehn twists for every closed oriented surface `S`, finite generation of full `Mod(S)`, and symplectic surjectivity criterion on twist generators. (9 declarations; Dehn 1987; Lickorish 1964; Humphries 1979; Farb & Margalit 2011)

**Sources**: [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*; [Dehn 1987](https://doi.org/10.1007/978-1-4612-4668-8), *Papers on Group Theory and Topology*; [Ivanov 1992](https://doi.org/10.1090/mmono/115), *Subgroups of Teichmüller Modular Groups*; [Lickorish 1964](https://doi.org/10.1017/s030500410003824x), *A finite set of generators for the homeotopy group of a 2-manifold*; [Humphries 1979](https://doi.org/10.1007/bfb0063188), *Generators for the mapping class group*


