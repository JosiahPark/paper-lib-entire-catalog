# Surface

Area `PaperLib.Topology.Surface` of DeepMind's PaperLib: 25 modules, 600 public theorems, 275 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 34 | Topological Surfaces, Local Homeomorphisms, and Connected Sums |
| `BorderedExhaustion` | 8 | Canonical Exhaustions of Topological Surfaces by Compact Bordered Subsurfaces |
| `BorderedSubsurface` | 14 | Compact Bordered Subsurfaces and Boundary Collars |
| `BorderedSubsurfaceBicollar` | 3 | Exterior Bordered Manifolds, Two-Sided Bicollars, and Complementary Components |
| `CappedSurface` | 14 | Capping Compact Bordered Surfaces with Closed Disks |
| `CappedSurfaceHomeomorph` | 1 | Homeomorphisms of Capped Bordered Surfaces |
| `ClosedSurfacePunctures` | 9 | Rational Homology of Punctured Closed Surfaces and Planarity Obstructions |
| `EdgeSurgery` | 38 | Face Symmetries, Vertex-Link Suppression, and Walk-Surgery Primitives |
| `EulerGenus` | 48 | Homological Surface Genus, Covering Constraints, and Topological Riemann--Hurwitz |
| `GluingGraph` | 21 | Closed Surface Euler--Genus Identity and Multigraph Gluing Genus Formulas |
| `KleinBottle/Basic` | 17 | The Topological Klein Bottle, Orientation Double Cover, and Fundamental Group |
| `KleinBottle/DoubleCover` | 29 | Two-Sheeted Unwrapping Covers of Mapping Tori |
| `KleinBottle/MoebiusDouble` | 18 | The Closed Möbius Band and Its Schottky Double |
| `NoncompactClassification` | 26 | Noncompact Surface Genus, Planar Ends, and the Kerékjártó–Richards Classification |
| `NoncompactInvariants` | 17 | Capped Subsurface Invariants, Richards Genus, and Four-Way Orientability |
| `OrientabilityEnds` | 42 | Orientability, Planarity, and Nested End Spaces of Topological Surfaces |
| `PatchVertexCut` | 1 | Cell Unpinching Along Vertex Neighborhoods in Surface Disk Patches |
| `PolygonCrosscapHomology` | 15 | Rational Homology and Distinctness of Non-Orientable Polygonal Surface Quotients |
| `PolygonalModel` | 61 | Closed Polygonal Surface Models, Handshake Bounds, and Canonical Surface Polygons |
| `SimpleEmbedding` | 77 | Closed Cellular Surface Embeddings of Simple Graphs and Discharging Foundations |
| `SphereRecognition` | 34 | Homological Recognition and Jordan--Schoenflies Separation of the Two-Sphere |
| `SubgraphClosure` | 3 | Single-Edge Deletion Surgery, Universal Euler Bound, and Subgraph Closure |
| `SurfaceGluingHomology` | 10 | Surface Gluing Homology, Complementary Pieces, and Planar Caps |
| `SurfaceGroup` | 57 | Algebraic Structure and Rigidity of Surface Fundamental Groups |
| `SurfacePatchUnpinch` | 3 | Boundary Vertex Unpinching for Topological Surface Disk Patches |

### Topological Surfaces, Local Homeomorphisms, and Connected Sums

`PaperLib.Topology.Surface.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Surface/Basic.lean) · 34 public theorems · 1 definitions · 616 lines

This module develops the point-set topological theory of two-dimensional manifolds without boundary (`IsTopologicalSurface`), establishing equivalent normed-plane and charted-space characterizations, local compactness and local path-connectedness, subspace and coproduct permanence, transfer along local homeomorphisms and countable-fiber covering maps, dimensional and boundary non-surface obstructions via invariance of domain, standard planar, spherical, toroidal, and real projective models, and connected sums along two-dimensional Euclidean coordinate balls.

**Main declarations**

- `IsTopologicalSurface`, `isTopologicalSurface_iff`: Hausdorff, second-countable topological spaces locally homeomorphic to the Cartesian plane `ℝ × ℝ`.
- `isTopologicalSurface_iff_euclideanSpace`, `isTopologicalSurface_iff_normedSpace`, `IsTopologicalSurface.of_chartedSpace`: equivalence with open partial homeomorphisms into `EuclideanSpace ℝ (Fin 2)` or any real normed space of `Module.finrank` `2`, and sufficiency of a two-dimensional `ChartedSpace` atlas.
- `IsTopologicalSurface.instLocallyCompactSpace`, `IsTopologicalSurface.instLocallyPathConnectedSpace`, `IsTopologicalSurface.regularSpace`, `IsTopologicalSurface.locallyConnectedSpace`, `IsTopologicalSurface.connectedSpace_iff_pathConnectedSpace`, `IsTopologicalSurface.isOpen_connectedComponent`, `IsTopologicalSurface.isClopen_connectedComponent`: point-set regularity, local compactness, local path-connectedness, and clopen path-connected components.
- `Homeomorph.isTopologicalSurface_iff`, `Homeomorph.isTopologicalSurface`, `Topology.IsOpenEmbedding.isTopologicalSurface`, `IsOpen.isTopologicalSurface`, `IsTopologicalSurface.instOpens`, `IsClosed.isTopologicalSurface_compl`, `Set.Finite.isTopologicalSurface_compl`, `IsTopologicalSurface.instSum`, `IsTopologicalSurface.instSigma`: permanence under homeomorphisms, open embeddings, open subsets, closed and finite punctures, binary sums, and countable coproducts.
- `IsLocalHomeomorph.isTopologicalSurface_domain`, `IsLocalHomeomorph.isTopologicalSurface_codomain`, `IsCoveringMap.t2Space_of_isTopologicalSurface`, `IsCoveringMap.secondCountableTopology`, `IsCoveringMap.isTopologicalSurface`, `IsCoveringMap.t2Space_and_secondCountable_and_isTopologicalSurface`: transfer of surface structure along local homeomorphisms and countable-fiber covering maps.
- `IsTopologicalSurface.infinite_of_isOpen_nonempty`, `IsTopologicalSurface.infinite`, `not_isTopologicalSurface_of_discreteTopology`, `not_isTopologicalSurface_bool`, `not_isTopologicalSurface_real`, `not_isTopologicalSurface_upperHalfPlane`, `exists_nontrivial_isTopologicalSurface`, `exists_nontrivial_not_isTopologicalSurface`: cardinality, dimensional, and half-plane boundary obstructions and `[Nontrivial]` witnesses.
- `IsTopologicalSurface.instProdReal`, `IsTopologicalSurface.instComplex`, `IsTopologicalSurface.instEuclideanSpaceFinTwo`, `IsTopologicalSurface.instSphereFinThree`, `IsTopologicalSurface.instOnePointComplex`, `IsTopologicalSurface.instProdCircle`, `IsTopologicalSurface.of_prod_addCircle`, `IsTopologicalSurface.instProdAddCircle`, `IsTopologicalSurface.instRealProjectiveSpaceTwo`: standard planar, spherical, toroidal, and projective surface models.
- `TauCeti.ConnectedSum.secondCountableTopology`, `TauCeti.ConnectedSum.isTopologicalSurface`, `TauCeti.ConnectedSum.compactSpace_of_isTopologicalSurface`, `TauCeti.ConnectedSum.pathConnectedSpace`, `TauCeti.ConnectedSum.connectedSpace_and_pathConnectedSpace`: surface structure, compactness, connectedness, and path-connectedness of `TauCeti.ConnectedSum e₁ e₂`.

**Sources**: [Lee 2011](https://doi.org/10.1007/978-1-4419-7940-7), *Introduction to Topological Manifolds*; [Massey 1991](https://doi.org/10.1007/978-1-4939-9063-4), *A Basic Course in Algebraic Topology*; Munkres 2000, *Topology*; [Brouwer 1911](https://doi.org/10.1007/bf01456931), *Über Abbildung von Mannigfaltigkeiten*


### Canonical Exhaustions of Topological Surfaces by Compact Bordered Subsurfaces

`PaperLib.Topology.Surface.BorderedExhaustion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Surface/BorderedExhaustion.lean) · 8 public theorems · 1 definitions · 675 lines

This module defines `PaperLib.CanonicalSurfaceExhaustion` and proves Richards's canonical compact exhaustion theorem (`PaperLib.exists_canonicalSurfaceExhaustion`): every nonempty connected topological $2$-manifold without boundary admits an exhaustion `K₀ ⊆ interior K₁ ⊆ K₁ ⊆ interior K₂ ⊆ ⋯` by compact bordered subsurfaces whose complementary connected components all have noncompact closure.

**Main declarations**

- `PaperLib.CanonicalSurfaceExhaustion`
- `PaperLib.exists_compactBorderedSubsurface_superset`
- `PaperLib.exists_canonicalSurfaceExhaustion`

**Sources**: [Richards 1963](https://doi.org/10.1090/s0002-9947-1963-0143186-0), *On the Classification of Noncompact Surfaces*; [Lee 2011](https://doi.org/10.1007/978-1-4419-7940-7), *Introduction to Topological Manifolds*


### Compact Bordered Subsurfaces and Boundary Collars

`PaperLib.Topology.Surface.BorderedSubsurface` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Surface/BorderedSubsurface.lean) · 14 public theorems · 3 definitions · 754 lines

This module defines compact bordered subsurfaces `PaperLib.CompactBorderedSubsurface` inside a topological `2`-manifold without boundary and develops their intrinsic boundary theory:

1. Identification of `Subtype.val manifoldBoundary2 ↥P.carrier` with `frontier P.carrier` and of `(manifoldBoundary2 ↥P.carrier)ᶜ` with `interior P.carrier`.
2. Local `ℝ`-chart neighborhoods along `manifoldBoundary2 M`, finiteness of boundary connected components, and `Circle` homeomorphism type of each boundary component.
3. Brown's interior boundary collar theorem (`exists_boundaryCollar`) and density of the interior (`closure_interior_carrier`).

**Public declarations** (extracted from source; the module docstring lists none)

`CompactBorderedSubsurface`, `ext`, `isClosed_carrier`, `notMem_manifoldBoundary2_iff_mem_interior`, `val_manifoldBoundary2_eq_frontier`, `val_compl_manifoldBoundary2_eq_interior`, `closure_compl_manifoldBoundary2`, `exists_openEmbedding_real_boundary`, `locallyConnectedSpace_manifoldBoundary2`, `connectedComponent_boundary_homeomorph_circle`, `finite_connectedComponents_boundary`, `exists_collar_of_isSurfaceWithBoundary`, `exists_boundaryCollar`, `exists_boundaryCollar_interior`, `closure_interior_carrier`

**Sources**: [Richards 1963](https://doi.org/10.1090/s0002-9947-1963-0143186-0), *On the Classification of Noncompact Surfaces*; [Lee 2011](https://doi.org/10.1007/978-1-4419-7940-7), *Introduction to Topological Manifolds*


### Exterior Bordered Manifolds, Two-Sided Bicollars, and Complementary Components

`PaperLib.Topology.Surface.BorderedSubsurfaceBicollar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Surface/BorderedSubsurfaceBicollar.lean) · 3 public theorems · 0 definitions · 1,467 lines

This module proves that for any compact bordered subsurface `P` of a topological surface `S` without boundary:

1. `S \ interior P.carrier` is a topological `2`-manifold with boundary (`isSurfaceWithBoundary_compl_interior`).
2. `manifoldBoundary2 ↥P.carrier` admits a two-sided open bicollar embedding in `S` (`exists_boundaryBicollar`).
3. When `S` is connected, `P.carrierᶜ` has finitely many connected components (`finite_connectedComponents_compl`).

**Public declarations** (extracted from source; the module docstring lists none)

`isSurfaceWithBoundary_compl_interior`, `exists_boundaryBicollar`, `finite_connectedComponents_compl`

**Sources**: [Richards 1963](https://doi.org/10.1090/s0002-9947-1963-0143186-0), *On the Classification of Noncompact Surfaces*


### Capping Compact Bordered Surfaces with Closed Disks

`PaperLib.Topology.Surface.CappedSurface` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Surface/CappedSurface.lean) · 14 public theorems · 18 definitions · 1,220 lines

This module constructs the closed topological surface `PaperLib.CappedBorderedSurface P` obtained by capping every boundary circle component of a compact bordered subsurface `P : PaperLib.CompactBorderedSubsurface S` with a closed unit disk, equips it with its compact connected Hausdorff quotient topology, and proves that it is a topological $2$-manifold without boundary.

**Main declarations**

- `PaperLib.CappedBorderedSurface`: the closed surface $\widehat{P}$ obtained by capping all boundary circles of `P` with closed unit disks.
- `PaperLib.CappedBorderedSurface.centers`, `PaperLib.CappedBorderedSurface.centers_def`, `PaperLib.CappedBorderedSurface.finite_centers`: the finite set of disk centers in $\widehat{P}$.
- `PaperLib.CappedBorderedSurface.isTopologicalSurface`: $\widehat{P}$ is a compact connected topological $2$-manifold without boundary.

**Sources**: [Richards 1963](https://doi.org/10.1090/s0002-9947-1963-0143186-0), *On the Classification of Noncompact Surfaces*; [Lee 2011](https://doi.org/10.1007/978-1-4419-7940-7), *Introduction to Topological Manifolds*


### Homeomorphisms of Capped Bordered Surfaces

`PaperLib.Topology.Surface.CappedSurfaceHomeomorph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Surface/CappedSurfaceHomeomorph.lean) · 1 public theorems · 13 definitions · 956 lines

This module establishes two homeomorphism properties of `PaperLib.CappedBorderedSurface P` for a compact bordered subsurface `P`:

1. `PaperLib.CappedBorderedSurface.complCentersHomeomorphInterior`: removing the finite set of capping disk centers from `CappedBorderedSurface P` yields a space homeomorphic to `interior P.carrier`.
2. `PaperLib.CappedBorderedSurface.homeomorphOfBorderedHomeomorph` and `PaperLib.CappedBorderedSurface.homeomorphOfBorderedHomeomorph_image_centers`: every homeomorphism `e : ↥P.carrier ≃ₜ ↥Q.carrier` extends via radial cone extensions on the capping disks to a homeomorphism `CappedBorderedSurface P ≃ₜ CappedBorderedSurface Q` mapping `centers P` onto `centers Q`.

**Main declarations**

- `PaperLib.CappedBorderedSurface.complCentersHomeomorphInterior`
- `PaperLib.CappedBorderedSurface.homeomorphOfBorderedHomeomorph`
- `PaperLib.CappedBorderedSurface.homeomorphOfBorderedHomeomorph_image_centers`

**Sources**: [Richards 1963](https://doi.org/10.1090/s0002-9947-1963-0143186-0), *On the Classification of Noncompact Surfaces*; [Lee 2011](https://doi.org/10.1007/978-1-4419-7940-7), *Introduction to Topological Manifolds*


### Rational Homology of Punctured Closed Surfaces and Planarity Obstructions

`PaperLib.Topology.Surface.ClosedSurfacePunctures` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Surface/ClosedSurfacePunctures.lean) · 9 public theorems · 12 definitions · 1,328 lines

This module develops finite-coproduct and Mayer--Vietoris formulas for rational Betti numbers (`PaperLib.rationalBetti`) and the surface rational Euler characteristic (`PaperLib.rationalEulerChar`), proves Betti finiteness, top-degree vanishing, and exact genus/orientability bounds on closed connected topological surfaces, establishes path-connectedness and the finite-puncture subtraction formula `χ_ℚ(M \ F) = χ_ℚ(M) - |F|`, and proves a transverse circle-bicollar obstruction to planarity showing that a finitely punctured closed connected surface is planar only when the underlying closed surface is a `2`-sphere. All proofs compile under standard Lean axioms.

**Main declarations**

- `PaperLib.rationalBetti_sigma_finite`, `PaperLib.rationalEulerChar_sigma_finite`: finite-coproduct additivity of rational Betti numbers and surface rational Euler characteristic.
- `PaperLib.finite_singularHomology_of_mayerVietoris_left`, `PaperLib.rationalEulerChar_mayerVietoris`: Mayer--Vietoris finite-dimensionality transfer and surface rational Euler characteristic inclusion-exclusion identity.
- `PaperLib.pathConnectedSpace_compl_finite`: path-connectedness of any connected topological surface punctured at a finite subset.
- `PaperLib.closedSurface_rationalEulerChar`: finite-dimensionality, vanishing in degrees `n ≥ 3`, nonnegativity of `2 - χ_ℚ(M)`, orientable genus formula `χ_ℚ(M) = 2 - 2g(M)`, and non-orientable bound `χ_ℚ(M) ≤ 1` for every closed connected topological surface `M`.
- `PaperLib.rationalEulerChar_compl_finite`: finite-dimensionality, degree `≥ 3` vanishing, and puncture formula `χ_ℚ(M \ F) = χ_ℚ(M) - |F|` for finitely punctured closed connected surfaces.
- `PaperLib.not_isPlanarSurface_of_transverse_circle_bicollar`, `PaperLib.nonempty_homeomorph_sphereWord_of_isPlanarSurface_compl_finite`: Jordan-curve transverse bicollar planarity obstruction and sphere recognition for planar finitely punctured closed surfaces.

**Sources**: [Richards 1963](https://doi.org/10.1090/s0002-9947-1963-0143186-0), *On the Classification of Noncompact Surfaces*; [Massey 1991](https://doi.org/10.1007/978-1-4939-9063-4), *A Basic Course in Algebraic Topology*; [Lee 2011](https://doi.org/10.1007/978-1-4419-7940-7), *Introduction to Topological Manifolds*


### Face Symmetries, Vertex-Link Suppression, and Walk-Surgery Primitives

`PaperLib.Topology.Surface.EdgeSurgery` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Surface/EdgeSurgery.lean) · 38 public theorems · 17 definitions · 1,106 lines

Combinatorial primitives for single-edge deletion surgery on `TauCeti.SerreGraph`s, `TauCeti.PolygonalComplex`es, and `TauCeti.SurfaceModel`s: degree-`2` vertex-link suppression, geometric-edge deletion and dart-closed subgraph induction, the one-edge closed loopless sphere base case, cyclic face rotation and face reorientation preserving surface links, walk-attached complexes after edge deletion, and connected-component splitting of closed polygonal complexes.

**Main declarations**

- `TauCeti.SerreGraph.connected_of_vertexSuppression`, `TauCeti.SerreGraph.deleteEdge`, `TauCeti.SerreGraph.deleteEdgeOn`, `TauCeti.SerreGraph.inducedSubgraph`, `TauCeti.SerreGraph.natCard_geomEdge_deleteEdge`, `TauCeti.SerreGraph.natCard_geomEdge_deleteEdgeOn`, `TauCeti.SerreGraph.natCard_geomEdge_inducedSubgraph_add`.
- `TauCeti.SurfaceModel.IsClosed.natCard_V_eq_two_of_card_geomEdge_eq_one`, `TauCeti.SurfaceModel.IsClosed.natCard_face_eq_one_of_card_geomEdge_eq_one`, `TauCeti.SurfaceModel.IsClosed.eulerChar_eq_two_of_card_geomEdge_eq_one`.
- `TauCeti.SurfaceModel.rotateFaces`, `TauCeti.SurfaceModel.rotateFaces_isClosed_iff`, `TauCeti.SurfaceModel.rotateFaces_eulerChar`, `TauCeti.SurfaceModel.reorientFaces`, `TauCeti.SurfaceModel.reorientFaces_isClosed_iff`, `TauCeti.SurfaceModel.reorientFaces_eulerChar`.
- `TauCeti.SurfaceModel.revWalk`, `TauCeti.SurfaceModel.IsWalk`, `TauCeti.SurfaceModel.IsClosedWalk`, `TauCeti.SurfaceModel.ofWalksOn`, `TauCeti.SurfaceModel.ofWalksOn_sideCount`, `TauCeti.SurfaceModel.ofWalksOn_link_consec`, `TauCeti.SurfaceModel.ofWalksOn_link_wrap`, `TauCeti.SurfaceModel.surfaceLink_ofWalksOn`.
- `TauCeti.SurfaceModel.restrictComponentComplex`, `TauCeti.SurfaceModel.restrictComponentLinkIso`, `TauCeti.SurfaceModel.restrictClosedModel`, `TauCeti.SurfaceModel.restrictClosedModel_isClosed`, `TauCeti.SurfaceModel.eulerChar_split_components`, `TauCeti.SurfaceModel.deleteEdge_reach_or`.

**Sources**: [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Stillwell 1993](https://doi.org/10.1007/978-1-4612-4372-4), *Classical Topology and Combinatorial Group Theory*


### Homological Surface Genus, Covering Constraints, and Topological Riemann--Hurwitz

`PaperLib.Topology.Surface.EulerGenus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Surface/EulerGenus.lean) · 48 public theorems · 5 definitions · 948 lines

This module develops homotopy invariance and canonical evaluations of the rational homological surface genus (`TauCeti.surfaceGenus`), the Euler characteristic of real projective spaces (`TauCeti.RealProjectiveSpace`), the closed homologically oriented Euler--genus inequality and puncture formula, finite-sheeted covering divisibility, self-covering rigidity, Kneser's covering genus inequality, and the topological Riemann--Hurwitz formula for finite-locus branched surface maps:

1. **Homological surface genus (`surfaceGenus`)**: homotopy and homeomorphism invariance, vanishing on empty and subsingleton spaces, higher-dimensional spheres (`n ≥ 2`), the Riemann sphere `OnePoint ℂ`, and all real projective spaces `RealProjectiveSpace n`, together with exact torus evaluations `surfaceGenus (ι → Circle) = Nat.card ι / 2`, `surfaceGenus (Circle × Circle) = 1`, `surfaceGenus (Fin (2 * m) → Circle) = m`, and realization of every natural number on compact connected Hausdorff `[Nontrivial]` spaces.
2. **Real projective Euler characteristics**: `2 * eulerChar (RealProjectiveSpace n) = 1 + (-1) ^ n` and the parity formulas `eulerChar (RealProjectiveSpace (2 * k)) = 1`, `eulerChar (RealProjectiveSpace 2) = 1`, and `eulerChar (RealProjectiveSpace (2 * k + 1)) = 0`.
3. **Closed oriented surface Euler--genus bound and punctures**: for a compact connected Hausdorff surface `M` of finite CW type charted on a two-dimensional real normed space `E` with a homological orientation `o`, `eulerChar M ≤ 2 - 2 * surfaceGenus M` with equality iff `b₁(M)` is even, `eulerChar M = 2 ↔ b₁(M) = 0`, and puncturing any Hausdorff two-dimensional charted space at a finite set `S` satisfies `eulerChar ↥Sᶜ = eulerChar X - S.ncard`.
4. **Finite-sheeted covering constraints and Kneser's inequality**: finite CW lifting, multiplicativity and divisibility of `eulerChar`, exact sign trichotomy preservation, non-existence of finite-fiber covering maps `ℝP² → S²`, `S¹ × S¹ → S²`, and `S² → S¹ × S¹`, self-covering Euler rigidity (`χ(E) = χ(B) ≠ 0 → d = 1` and `d = 1 → IsHomeomorph p`), and Kneser's genus relation `(g_E : ℤ) - 1 = d * ((g_B : ℤ) - 1)` with `g_B ≤ g_E` (`g_B ≥ 1`) and `g_B < g_E` (`g_B ≥ 2`, `d ≥ 2`).
5. **Topological Riemann--Hurwitz formula**: for a continuous map `f : X → Y` between Hausdorff spaces of finite CW type charted on two-dimensional real normed spaces that restricts outside a finite locus `B ⊆ Y` (with `f ⁻¹' B` finite) to a `d`-sheeted finite-fiber covering map, `eulerChar X = d * eulerChar Y - (d * B.ncard - (f ⁻¹' B).ncard)` and, under local multiplicity summation `∑ᶠ x ∈ f ⁻¹' {y}, e x = d` (`e x ≥ 1`), `eulerChar X = d * eulerChar Y - ∑ᶠ x ∈ f ⁻¹' B, (e x - 1)`, witnessed by a concrete branched double cover of `OnePoint ℂ`.

**Main declarations**

- `ContinuousMap.HomotopyEquiv.surfaceGenus_eq`, `Homeomorph.surfaceGenus_eq`: homotopy and homeomorphism invariance of `TauCeti.surfaceGenus`.
- `TauCeti.surfaceGenus_of_isEmpty`, `TauCeti.surfaceGenus_of_subsingleton`, `TauCeti.surfaceGenus_sphere_of_two_le`, `TauCeti.surfaceGenus_onePoint_complex`, `TauCeti.surfaceGenus_realProjectiveSpace`: genus-zero evaluations.
- `TauCeti.surfaceGenus_pi_circle`, `TauCeti.surfaceGenus_fin_circle`, `TauCeti.surfaceGenus_circle_prod_circle`, `TauCeti.surfaceGenus_fin_two_mul_circle`, `TauCeti.exists_compact_connected_nontrivial_surfaceGenus_eq`: torus genus formulas and all-`ℕ` realization.
- `TauCeti.RealProjectiveSpace.two_mul_eulerChar`, `TauCeti.RealProjectiveSpace.eulerChar_two_mul`, `TauCeti.RealProjectiveSpace.eulerChar_two`, `TauCeti.RealProjectiveSpace.eulerChar_two_mul_add_one`, `TauCeti.RealProjectiveSpace.eulerChar_eq_ite`: Euler characteristics of `ℝPⁿ`.
- `TauCeti.HomologicalOrientation.eulerChar_le_two_sub_two_mul_surfaceGenus`, `TauCeti.HomologicalOrientation.eulerChar_eq_two_sub_two_mul_surfaceGenus_iff`, `TauCeti.HomologicalOrientation.eulerChar_eq_two_iff`, `TauCeti.HomologicalOrientation.surfaceGenus_eq_zero_of_eulerChar_eq_two`, `TauCeti.eulerChar_compl_of_finite_of_finrank_eq_two`, `TauCeti.HomologicalOrientation.eulerChar_compl_le_two_sub_two_mul_surfaceGenus_sub`: closed oriented Euler--genus inequality, parity criterion, and puncture formulas.
- `TauCeti.eulerChar_dvd_of_isCoveringMap`, `TauCeti.eulerChar_pos_iff_of_isCoveringMap`, `TauCeti.eulerChar_eq_zero_iff_of_isCoveringMap`, `TauCeti.eulerChar_neg_iff_of_isCoveringMap`, `TauCeti.not_exists_isCoveringMap_realProjectiveSpace_two_sphere`, `TauCeti.not_exists_isCoveringMap_torus_sphere`, `TauCeti.not_exists_isCoveringMap_sphere_torus`: covering divisibility, sign trichotomy, and covering non-existence theorems.
- `TauCeti.degree_eq_one_of_isCoveringMap_of_eulerChar_eq`, `TauCeti.bijective_of_natCard_fiber_eq_one`, `TauCeti.homeomorphOfIsCoveringMapOfNatCardEqOne`, `TauCeti.isHomeomorph_of_isCoveringMap_of_natCard_eq_one`: self-covering Euler rigidity.
- `TauCeti.kneser_genus_sub_one_eq_mul`, `TauCeti.kneser_genus_le_of_isCoveringMap`, `TauCeti.kneser_genus_lt_of_isCoveringMap`: Kneser's covering genus identity and inequalities.
- `TauCeti.finiteCWType_compl_preimage_of_isCoveringMap`, `TauCeti.eulerChar_eq_of_isCoveringMap_compl`, `TauCeti.ncard_preimage_le_mul_ncard_of_finsum_eq`, `TauCeti.finsum_sub_one_eq_mul_ncard_sub_ncard`, `TauCeti.eulerChar_riemannHurwitz_of_isCoveringMap_compl`, `TauCeti.exists_nontrivial_riemannHurwitz_branched_witness`: topological Riemann--Hurwitz formula and non-vacuity witness.

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Massey 1991](https://doi.org/10.1007/978-1-4939-9063-4), *A Basic Course in Algebraic Topology*; [Stillwell 1993](https://doi.org/10.1007/978-1-4612-4372-4), *Classical Topology and Combinatorial Group Theory*; [Kneser 1930](https://doi.org/10.1007/bf01455699), *Die kleinste Bedeckungszahl innerhalb einer Klasse von Flächenabbildungen*


### Closed Surface Euler--Genus Identity and Multigraph Gluing Genus Formulas

`PaperLib.Topology.Surface.GluingGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Surface/GluingGraph.lean) · 21 public theorems · 6 definitions · 527 lines

This module proves the unconditional Euler--genus identity `χ(S) = 2 - 2g(S)` for closed connected oriented two-manifolds, introduces the first Betti number (cycle rank) `TauCeti.SerreGraph.bettiOne` of a finite Serre multigraph admitting parallel edges and self-loops, establishes the punctured Euler--characteristic multigraph genus formula `g(C_Γ) = ∑_v g(C_v) + b₁(Γ)` for connected gluing multigraphs, constructs star gluing multigraphs `TauCeti.SerreGraph.starGraph` for relative and simultaneous block surface sums, and provides a disconnected sharpness counterexample.

**Main declarations**

- `TauCeti.HomologicalOrientation.finiteCWType_of_closed_surface`, `TauCeti.HomologicalOrientation.even_finrank_singularHomology_one_of_closed_surface`, `TauCeti.HomologicalOrientation.finrank_singularHomology_one_eq_two_mul_surfaceGenus`, `TauCeti.HomologicalOrientation.eulerChar_eq_two_sub_two_mul_surfaceGenus`, `TauCeti.HomologicalOrientation.eulerChar_eq_two_sub_two_mul_surfaceGenus_of_smooth`: every closed connected homologically oriented topological (or smooth) `2`-manifold has finite CW type, even first rational Betti number `2 * surfaceGenus S`, and Euler characteristic `eulerChar S = 2 - 2 * (surfaceGenus S : ℤ)`.
- `TauCeti.SerreGraph.bettiOne`, `TauCeti.SerreGraph.bettiOne_def`, `TauCeti.SerreGraph.bettiOne_add_card_eq`, `TauCeti.SerreGraph.bettiOne_add_card_eq_of_connected`, `TauCeti.SerreGraph.intCast_bettiOne_eq_of_connected`: first Betti number of a finite Serre multigraph and its connected cycle-rank formula.
- `TauCeti.SerreGraph.surfaceGenus_eq_sum_add_bettiOne`: punctured-surface multigraph genus formula `g(C_Γ) = ∑ v, g(C_v) + b₁(Γ, O)` for connected gluing multigraphs.
- `TauCeti.SerreGraph.disconnectedTwoVertexGraph`, `TauCeti.SerreGraph.isOrientation_empty_disconnectedTwoVertexGraph`, `TauCeti.SerreGraph.not_connected_disconnectedTwoVertexGraph`, `TauCeti.SerreGraph.bettiOne_disconnectedTwoVertexGraph`, `TauCeti.SerreGraph.intCast_bettiOne_disconnectedTwoVertexGraph_ne`: edgeless two-vertex counterexample showing connectedness is necessary for `b₁ = |O| - |V| + 1`.
- `TauCeti.SerreGraph.starGraph`, `TauCeti.SerreGraph.instFintypeStarGraphV`, `TauCeti.SerreGraph.starOrientation`, `TauCeti.SerreGraph.isOrientation_starOrientation`, `TauCeti.SerreGraph.starOrientationEquiv`, `TauCeti.SerreGraph.card_starOrientation`, `TauCeti.SerreGraph.card_starGraph_V`, `TauCeti.SerreGraph.connected_supportGraph_starGraph`, `TauCeti.SerreGraph.bettiOne_starGraph`, `TauCeti.SerreGraph.surfaceGenus_star_of_eulerChar_punctured`, `TauCeti.SerreGraph.surfaceGenus_block_of_eulerChar_punctured`: star gluing multigraphs (`b₁ = m - |I|`) and single-hub / block-partition genus formulas.

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*


### The Topological Klein Bottle, Orientation Double Cover, and Fundamental Group

`PaperLib.Topology.Surface.KleinBottle.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Surface/KleinBottle/Basic.lean) · 17 public theorems · 9 definitions · 363 lines

This module develops the topological Klein bottle (`TauCeti.KleinBottle`) as the mapping torus of complex inversion on `Circle`, establishes its two-sheeted torus orientation double cover and topological surface structure, computes its non-abelian torsion-free fundamental group `ℤ ⋊_{-1} ℤ`, proves homotopy and homeomorphism non-equivalence with `S¹ × S¹` and `ℝP²`, and defines its horizontal reflection involution.

**Main declarations**

- `TauCeti.circleInvHomeomorph`, `TauCeti.circleInvHomeomorph_def`, `TauCeti.circleInvHomeomorph_apply`, `TauCeti.KleinBottle`, `TauCeti.KleinBottle.basepoint`, `TauCeti.KleinBottle.basepoint_def`, `TauCeti.KleinBottle.torusDoubleCover`, `TauCeti.KleinBottle.isDoubleCover_torusDoubleCover`, `TauCeti.KleinBottle.instSecondCountableTopology`, `TauCeti.KleinBottle.instIsTopologicalSurface`: topological Klein bottle `M_ι`, its surface structure, and its two-sheeted torus cover `Circle × UnitAddCircle → KleinBottle`.
- `TauCeti.KleinBottle.fundamentalGroupMulEquiv`, `TauCeti.KleinBottle.exists_mul_ne_mul_fundamentalGroup`, `TauCeti.KleinBottle.instIsMulTorsionFreeFundamentalGroup`, `TauCeti.KleinBottle.eq_one_of_isOfFinOrder_fundamentalGroup`, `TauCeti.KleinBottle.isEmpty_homotopyEquiv_torus`, `TauCeti.KleinBottle.isEmpty_homeomorph_torus`, `TauCeti.KleinBottle.isEmpty_homotopyEquiv_realProjectiveSpaceTwo`, `TauCeti.KleinBottle.isEmpty_homeomorph_realProjectiveSpaceTwo`: semidirect-product presentation `π₁(K, x₀) ≃* FreeByCyclic (Multiplicative ℤ) (MulEquiv.inv (Multiplicative ℤ))`, non-abelianness, torsion-freeness, and homotopy/homeomorphism non-equivalence with `S¹ × S¹` and `ℝP²`.
- `TauCeti.KleinBottle.horizontalReflect`, `TauCeti.KleinBottle.horizontalReflect_apply_mk`: involutive horizontal reflection on `KleinBottle`.

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Massey 1991](https://doi.org/10.1007/978-1-4939-9063-4), *A Basic Course in Algebraic Topology*; [Lee 2011](https://doi.org/10.1007/978-1-4419-7940-7), *Introduction to Topological Manifolds*


### Two-Sheeted Unwrapping Covers of Mapping Tori

`PaperLib.Topology.Surface.KleinBottle.DoubleCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Surface/KleinBottle/DoubleCover.lean) · 29 public theorems · 5 definitions · 445 lines

This module constructs the universal two-sheeted unwrapping cover `MappingTorus (φ ^ (2 : ℤ)) → MappingTorus φ` and its involutive specialization `F × UnitAddCircle → MappingTorus φ` on arbitrary topological spaces without separation assumptions.

**Main declarations**

- `TauCeti.MappingTorus.doubleCoverMap`, `TauCeti.MappingTorus.doubleCoverMap_def`, `TauCeti.MappingTorus.doubleCoverMap_mk`, `TauCeti.MappingTorus.halfPeriodInvolution`, `TauCeti.MappingTorus.halfPeriodInvolution_def`, `TauCeti.MappingTorus.halfPeriodInvolution_apply_mk`, `TauCeti.MappingTorus.isQuotientCoveringMap_doubleCoverMap`, `TauCeti.MappingTorus.isDoubleCover_doubleCoverMap`, `TauCeti.MappingTorus.finite_and_natCard_fiber_doubleCoverMap`, `TauCeti.MappingTorus.sheetSwapHomeomorph_doubleCoverMap`: universal two-sheeted unwrapping cover `M_{φ²} → M_φ` and its fixed-point-free half-period deck involution.
- `TauCeti.MappingTorus.involutiveHomeomorph`, `TauCeti.MappingTorus.involutiveProductCover`, `TauCeti.MappingTorus.involutiveProductCover_def`, `TauCeti.MappingTorus.involutiveProductCover_coe`, `TauCeti.MappingTorus.isDoubleCover_involutiveProductCover`, `TauCeti.MappingTorus.finite_and_natCard_fiber_involutiveProductCover`, `TauCeti.MappingTorus.involutiveDeckHomeomorph`, `TauCeti.MappingTorus.sheetSwapHomeomorph_involutiveProductCover`: product double cover `F × (ℝ/ℤ) → M_φ` and its deck involution when `φ` is involutive.

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Lee 2011](https://doi.org/10.1007/978-1-4419-7940-7), *Introduction to Topological Manifolds*


### The Closed Möbius Band and Its Schottky Double

`PaperLib.Topology.Surface.KleinBottle.MoebiusDouble` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Surface/KleinBottle/MoebiusDouble.lean) · 18 public theorems · 18 definitions · 589 lines

This module constructs the closed Möbius band (`TauCeti.ClosedMoebiusBand`) as the mapping torus of reflection on `[-1, 1]`, establishes its homotopy equivalence with `UnitAddCircle`, identifies its connected compact boundary circle, and proves that its canonical Schottky double (`TauCeti.DoubleAlong`) along the boundary is sheet-equivariantly homeomorphic to `TauCeti.KleinBottle`.

**Main declarations**

- `TauCeti.moebiusInterval`, `TauCeti.moebiusReflectHomeomorph`, `TauCeti.ClosedMoebiusBand`, `TauCeti.ClosedMoebiusBand.instSecondCountableTopology`, `TauCeti.ClosedMoebiusBand.corePoint`, `TauCeti.ClosedMoebiusBand.coreSection`, `TauCeti.ClosedMoebiusBand.circleHomotopyEquiv`: closed Möbius band and its homotopy equivalence with `UnitAddCircle`.
- `TauCeti.ClosedMoebiusBand.boundary`, `TauCeti.ClosedMoebiusBand.isClosed_boundary`, `TauCeti.ClosedMoebiusBand.topEndpoint`, `TauCeti.ClosedMoebiusBand.boundaryHomeomorph`, `TauCeti.ClosedMoebiusBand.instCompactSpaceBoundary`, `TauCeti.ClosedMoebiusBand.instConnectedSpaceBoundary`: connected compact boundary circle of `ClosedMoebiusBand`.
- `TauCeti.ClosedMoebiusBand.SchottkyDouble`, `TauCeti.ClosedMoebiusBand.rightSemicircle`, `TauCeti.ClosedMoebiusBand.leftSemicircle`, `TauCeti.ClosedMoebiusBand.doubleHomeomorphKleinBottle`, `TauCeti.ClosedMoebiusBand.doubleHomeomorphKleinBottle_inl_mk`, `TauCeti.ClosedMoebiusBand.doubleHomeomorphKleinBottle_inr_mk`, `TauCeti.ClosedMoebiusBand.doubleHomeomorphKleinBottle_swap`: canonical `TauCeti.DoubleAlong` pushout double of `ClosedMoebiusBand` along `boundary` and its sheet-equivariant homeomorphism with `KleinBottle`.

**Sources**: [Lee 2011](https://doi.org/10.1007/978-1-4419-7940-7), *Introduction to Topological Manifolds*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Massey 1991](https://doi.org/10.1007/978-1-4939-9063-4), *A Basic Course in Algebraic Topology*


### Noncompact Surface Genus, Planar Ends, and the Kerékjártó–Richards Classification

`PaperLib.Topology.Surface.NoncompactClassification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Surface/NoncompactClassification.lean) · 26 public theorems · 14 definitions · 510 lines

Flags: **1 megatheorem** (stated, not proved) · 1 result depend on megatheorems

Topological invariants and classification theory for connected orientable boundaryless surfaces of finite or infinite topological type:

1. **Embedded simple loops, nonseparating multicurves, and `noncompactSurfaceGenus`**: `TopologicalSpace.EmbeddedSimpleLoop`, `TopologicalSpace.IsNonseparatingLoopFamily`, and the `ℕ∞`-valued supremum genus `TopologicalSpace.noncompactSurfaceGenus`, with homeomorphism invariance (`Homeomorph.noncompactSurfaceGenus_eq`) and subsingleton vanishing (`TopologicalSpace.noncompactSurfaceGenus_eq_zero_of_subsingleton`).
2. **Planar vs. genus-accumulated ends (`planarEnds`, `nonPlanarEnds`)**: openness of `TopologicalSpace.planarEnds` and closedness/compactness of `TopologicalSpace.nonPlanarEnds` in `TauCeti.EndComponents`, cofinal preconnected-complement criterion for at most one end (`TopologicalSpace.subsingleton_endComponents_of_cofinal_compl`), and full homeomorphism invariance of the nested end pair (`Homeomorph.endComponentsHomeomorph`, `Homeomorph.image_nonPlanarEnds_eq`).
3. **Famous infinite-type surface classes and pairwise mutual exclusivity**: `TopologicalSpace.IsLochNessMonster`, `TopologicalSpace.IsJacobsLadder`, `TopologicalSpace.IsCantorTree`, and `TopologicalSpace.IsBloomingCantorTree`, proved pairwise mutually exclusive under standard Lean axioms (`TopologicalSpace.famous_surfaces_disjoint`).
4. **Kerékjártó–Richards classification (`megatheorem`) and Loch Ness uniqueness**: `TopologicalSpace.kerekjarto_richards_classification` (Richards 1963, *Trans. Amer. Math. Soc.* 106, 259–269, Theorem 1) and `@[megatheorem_corollary]` uniqueness up to homeomorphism of each famous infinite-type surface class (`Homeomorph.nonempty_of_isLochNessMonster`).

**Megatheorems (literature results taken as axioms)**

- `kerekjarto_richards_classification` — Kerékjártó–Richards Classification of Orientable Surfaces [Richards 1963; von Kerékjártó 1923]

**Public declarations** (extracted from source; the module docstring lists none)

`EmbeddedSimpleLoop`, `image`, `image_def`, `isCompact_image`, `image_nonempty`, `mapHomeomorph`, `image_mapHomeomorph`, `mapHomeomorph_symm_mapHomeomorph`, `Isotopic`, `isotopic_refl`, `isotopic_symm`, `isotopic_trans`, `isotopic_mapHomeomorph`, `isotopic_mapHomeomorph_iff`, `IsNonseparatingLoopFamily`, `IsNonseparatingLoopFamily.mapHomeomorph`, `noncompactSurfaceGenus`, `noncompactSurfaceGenus_def`, `_root_.Homeomorph.noncompactSurfaceGenus_eq`, `noncompactSurfaceGenus_eq_zero_of_subsingleton`, `IsPlanarEnd`, `planarEnds`, `nonPlanarEnds`, `mem_planarEnds_iff`, `mem_nonPlanarEnds_iff`, `isOpen_planarEnds`, `isClosed_nonPlanarEnds`, `isCompact_nonPlanarEnds`, `subsingleton_endComponents_of_cofinal_compl`, `_root_.Homeomorph.endComponentsHomeomorph`, `_root_.Homeomorph.endComponentsHomeomorph_apply`, `_root_.Homeomorph.endComponentsHomeomorph_symm`, `_root_.Homeomorph.image_nonPlanarEnds_eq`, `IsLochNessMonster`, `IsJacobsLadder`, `IsCantorTree`, `IsBloomingCantorTree`, `card_ne_one_and_ne_two_of_homeomorph_cantorSet`, `famous_surfaces_disjoint`, `kerekjarto_richards_classification` …

**Sources**: [von Kerékjártó 1923](https://doi.org/10.1007/978-3-642-50825-7), *Vorlesungen über Topologie*; [Stillwell 1993](https://doi.org/10.1007/978-1-4612-4372-4), *Classical Topology and Combinatorial Group Theory*; [Richards 1963](https://doi.org/10.1090/s0002-9947-1963-0143186-0), *On the Classification of Noncompact Surfaces*; [Ghys 1995](https://doi.org/10.2307/2118526), *Topologie des feuilles génériques*


### Capped Subsurface Invariants, Richards Genus, and Four-Way Orientability

`PaperLib.Topology.Surface.NoncompactInvariants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Surface/NoncompactInvariants.lean) · 17 public theorems · 10 definitions · 1,089 lines

This module defines the capped invariants of compact bordered subsurfaces `P` of a topological surface `S`, introduces Richards's genus `PaperLib.richardsGenus` and the four-way orientability classification `PaperLib.orientabilityClass`, characterizes the infinitely non-orientable class via `PaperLib.nonOrientableEndSet`, proves parity stabilization and finite-genus bounds from `PaperLib.nonPlanarEndSet`, and establishes full homeomorphism invariance.

**Main declarations**

- `PaperLib.CompactBorderedSubsurface.cappedIsOrientable`, `PaperLib.CompactBorderedSubsurface.cappedEulerChar`, `PaperLib.CompactBorderedSubsurface.cappedGenus`, `PaperLib.CompactBorderedSubsurface.mapHomeomorph`, `PaperLib.CompactBorderedSubsurface.cappedIsOrientable_iff_interior`, `PaperLib.CompactBorderedSubsurface.cappedGenus_mono`.
- `PaperLib.richardsGenus`, `PaperLib.SurfaceOrientabilityClass`, `PaperLib.orientabilityClass`, `PaperLib.cappedEulerChar_mod_two_eq_of_isOrientable_compl`, `PaperLib.orientabilityClass_infinitelyNonorientable_iff`, `PaperLib.cappedEulerChar_parity_stabilizes`, `PaperLib.richardsGenus_lt_top_of_nonPlanarEndSet_empty`, `PaperLib.Homeomorph.richardsGenus_eq`, `PaperLib.Homeomorph.orientabilityClass_eq`.

**Sources**: [Richards 1963](https://doi.org/10.1090/s0002-9947-1963-0143186-0), *On the Classification of Noncompact Surfaces*; [von Kerékjártó 1923](https://doi.org/10.1007/978-3-642-50825-7), *Vorlesungen über Topologie*; [Massey 1991](https://doi.org/10.1007/978-1-4939-9063-4), *A Basic Course in Algebraic Topology*


### Orientability, Planarity, and Nested End Spaces of Topological Surfaces

`PaperLib.Topology.Surface.OrientabilityEnds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Surface/OrientabilityEnds.lean) · 42 public theorems · 15 definitions · 968 lines

This module develops intrinsic topological orientability (absence of embedded open Möbius bands), planarity (topological embeddability into the unit $2$-sphere), and the nested closed end subspaces $E''(S) \subseteq E'(S) \subseteq E(S)$ of non-orientable and non-planar Freudenthal ends on topological $2$-manifolds without boundary, together with their invariance under arbitrary homeomorphisms. All proofs compile under standard Lean axioms.

**Main declarations**

- `PaperLib.IsTopologicalSurface.metrizableSpace`, `PaperLib.IsTopologicalSurface.separableSpace`, `PaperLib.IsTopologicalSurface.sigmaCompactSpace`, `PaperLib.IsTopologicalSurface.chartedSpacePlane`, `PaperLib.IsTopologicalSurface.isTopologicalSurface_connectedComponent`: point-set metrizability, separability, $\sigma$-compactness, canonical `ChartedSpace (ℝ × ℝ)` atlas, and connected component permanence for topological surfaces.
- `PaperLib.IsOrientableSurface`, `PaperLib.IsPlanarSurface`, `PaperLib.isOrientableSurface_def`, `PaperLib.isOrientableSurface_iff`, `PaperLib.isPlanarSurface_def`, `PaperLib.isPlanarSurface_iff`: intrinsic orientability (no topological embedding of the open Möbius strip) and planarity (topological embeddability into the $2$-sphere).
- `PaperLib.IsOrientableSurface.homeomorph_iff`, `PaperLib.IsOrientableSurface.of_embedding`, `PaperLib.IsOrientableSurface.of_homologicalOrientation`, `PaperLib.IsOrientableSurface.iff_homologicalOrientation_of_compact`, `PaperLib.IsOrientableSurface.compl_finite_iff`, `PaperLib.IsPlanarSurface.homeomorph_iff`, `PaperLib.IsPlanarSurface.of_embedding`, `PaperLib.IsPlanarSurface.isOrientableSurface`: homeomorphism invariance, embedding heredity, invariance-of-domain implication from homological orientation, equivalence with homological orientation on closed connected surfaces, invariance under removing a finite subset, and planarity implies orientability.
- `PaperLib.IsPlanarEnd`, `PaperLib.IsOrientableEnd`, `PaperLib.planarEndSet`, `PaperLib.nonPlanarEndSet`, `PaperLib.orientableEndSet`, `PaperLib.nonOrientableEndSet`, `PaperLib.isOpen_planarEndSet`, `PaperLib.isClosed_nonPlanarEndSet`, `PaperLib.isCompact_nonPlanarEndSet`, `PaperLib.isOpen_orientableEndSet`, `PaperLib.isClosed_nonOrientableEndSet`, `PaperLib.isCompact_nonOrientableEndSet`, `PaperLib.nonOrientableEndSet_subset_nonPlanarEndSet`, `PaperLib.Homeomorph.image_nonPlanarEndSet_eq`, `PaperLib.Homeomorph.image_nonOrientableEndSet_eq`: nested Freudenthal end subspaces $E''(S) \subseteq E'(S) \subseteq E(S)$, their openness/closedness/compactness, and homeomorphism invariance.
- `PaperLib.isPlanarSurface_onePoint_complex`, `PaperLib.isPlanarSurface_real_prod_real`, `PaperLib.not_isOrientableSurface_openMoebius`, `PaperLib.not_isPlanarSurface_openMoebius`: concrete planar and non-orientable surface witnesses.

**Sources**: [Richards 1963](https://doi.org/10.1090/s0002-9947-1963-0143186-0), *On the Classification of Noncompact Surfaces*; [von Kerékjártó 1923](https://doi.org/10.1007/978-3-642-50825-7), *Vorlesungen über Topologie*; [Lee 2011](https://doi.org/10.1007/978-1-4419-7940-7), *Introduction to Topological Manifolds*


### Cell Unpinching Along Vertex Neighborhoods in Surface Disk Patches

`PaperLib.Topology.Surface.PatchVertexCut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Surface/PatchVertexCut.lean) · 1 public theorems · 1 definitions · 1,499 lines

This module isolates the single-cell planar crosscut geometry used to unpinch boundary vertices of a finite `SurfaceDiskPatch S`:

- `PaperLib.CompactBorderedSubsurface.surfaceGraphToEmbedded`: converts a `SurfaceGraph S` into an `EmbeddedSurfaceGraph S` with the same vertex finset, edge count, and locus.
- `PaperLib.CompactBorderedSubsurface.cell_sdiff_vertexDisk_homeomorph_closedBall`: around any boundary vertex `v` on the frontier of a cell `C`, removing a small vertex-crossing Jordan disk cuts off a boundary corner of `C` via a crosscut and leaves `C \ intD_v` homeomorphic to a closed disk.

**Public declarations** (extracted from source; the module docstring lists none)

`surfaceGraphToEmbedded`, `cell_sdiff_vertexDisk_homeomorph_closedBall`

**Sources**: [Richards 1963](https://doi.org/10.1090/s0002-9947-1963-0143186-0), *On the Classification of Noncompact Surfaces*; [Lee 2011](https://doi.org/10.1007/978-1-4419-7940-7), *Introduction to Topological Manifolds*


### Rational Homology and Distinctness of Non-Orientable Polygonal Surface Quotients

`PaperLib.Topology.Surface.PolygonCrosscapHomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Surface/PolygonCrosscapHomology.lean) · 15 public theorems · 18 definitions · 1,497 lines

Computes `H_n(PolygonQuotient (crosscapWord k); ℚ)` (`n = 0, 1, 2`) for `k ≥ 1`, proving `dim_ℚ H₁ = k - 1`, `H₂ = 0`, and rational Euler characteristic `b₀ - b₁ + b₂ = 2 - k`, and deduces pairwise non-homeomorphism and uniqueness of closed polygonal surface normal forms (`sphereWord`, `orientableWord g` for `g ≥ 1`, `crosscapWord k` for `k ≥ 1`) under standard Lean axioms.

**Main declarations**

- `PaperLib.rationalBetti`, `PaperLib.rationalEulerChar`, `PaperLib.crosscapBoundary`.
- `PaperLib.Homeomorph.rationalBetti_eq`, `PaperLib.Homeomorph.rationalEulerChar_eq`.
- `PaperLib.finrank_singularHomology_one_crosscapBoundary`, `PaperLib.finrank_singularHomology_one_crosscapWord`, `PaperLib.isZero_singularHomology_two_crosscapWord`, `PaperLib.rationalEulerChar_crosscapWord`.
- `PaperLib.crosscapWord_homeomorph_iff`, `PaperLib.not_nonempty_homeomorph_sphereWord_crosscapWord`, `PaperLib.not_nonempty_homeomorph_orientableWord_crosscapWord`, `PaperLib.normalForm_homeomorph_unique`.

**Literature-linked results**

- *theorem, exact match* — Homeomorphism invariance and contractible-space values of rational Betti numbers and Euler characteristic, `dim_ℚ H₁(crosscapBoundary k; ℚ) = k`, `dim_ℚ H₁(PolygonQuotient (crosscapWord k); ℚ) = k - 1`, `H₂(PolygonQuotient (crosscapWord k); ℚ) = 0`, `rationalEulerChar = 2 - k`, and pairwise non-homeomorphism / uniqueness of closed polygonal surface normal forms. (12 declarations; Massey 1991; Stillwell 1993; Hatcher 2002)

**Sources**: [Massey 1991](https://doi.org/10.1007/978-1-4939-9063-4), *A Basic Course in Algebraic Topology*; [Stillwell 1993](https://doi.org/10.1007/978-1-4612-4372-4), *Classical Topology and Combinatorial Group Theory*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*


### Closed Polygonal Surface Models, Handshake Bounds, and Canonical Surface Polygons

`PaperLib.Topology.Surface.PolygonalModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Surface/PolygonalModel.lean) · 61 public theorems · 10 definitions · 1,038 lines

This module develops the global combinatorics of polygonal surface models (`TauCeti.SurfaceModel`) and constructs the canonical closed polygonal presentations realizing all compact connected surface Euler characteristics:

1. **Closedness and boundary dart parity**: closed surface models (`SurfaceModel.IsClosed`, defined by `S.boundaryDarts = ∅`), their three-way equivalence with uniform link degree `2` and uniform two-sided edge incidence, the fixed-point-free dart-reversal involution `SurfaceModel.boundaryDartRevEquiv` on `S.boundaryDarts`, evenness of boundary dart cardinality, and evaluations on `sphere`, `torus`, `projectivePlane`, and `disc`.
2. **Corner--dart double counting and triangulation bounds**: the corner cardinality formulas `|Corner| = ∑ᶠ f, sides f = ∑ᶠ e, sideCount e`, the Serre-graph dart identity `|E| = 2 |GeomEdge|`, the boundary-weighted handshake identity `2 |Corner| + |boundaryDarts| = 4 |GeomEdge|`, and Euler triangulation identities and linear edge bounds `|GeomEdge| ≤ 3 |V| - 3 χ(S)` (and `≤ 3 |V| - 6` when `χ(S) = 2`).
3. **The Klein bottle and canonical orientable / non-orientable polygon families**: the one-vertex Klein bottle `a b a b⁻¹` (`SurfaceModel.kleinBottle`), the orientable genus-`g` family `SurfaceModel.orientableGenus g` (`χ = 2 - 2g`), the non-orientable `k`-crosscap family `SurfaceModel.nonorientableCrosscap k hk` (`χ = 2 - k`), and exact Euler-characteristic realization and injectivity theorems.

**Main declarations**

- `TauCeti.SerreGraph.geomEdgeBoolEquiv`, `TauCeti.SerreGraph.natCard_dart_eq_two_mul_geomEdge`: noncomputable equivalence `Γ.GeomEdge × Bool ≃ Γ.E` and identity `Nat.card Γ.E = 2 * Nat.card Γ.GeomEdge`.
- `TauCeti.SurfaceModel.IsClosed`, `TauCeti.SurfaceModel.isClosed_tfae`: closed polygonal surface models (`S.boundaryDarts = ∅`) and equivalences with link degree `2` and edge multiplicity `2`.
- `TauCeti.SurfaceModel.boundaryDartRevEquiv`, `TauCeti.SurfaceModel.even_ncard_boundaryDarts`: fixed-point-free reversal involution on `S.boundaryDarts` and parity of `S.boundaryDarts.ncard`.
- `TauCeti.SurfaceModel.natCard_corner_eq_finsum_sides`, `TauCeti.SurfaceModel.natCard_corner_eq_finsum_sideCount`, `TauCeti.SurfaceModel.two_mul_natCard_corner_add_ncard_boundaryDarts`: corner--dart double-counting identities.
- `TauCeti.SurfaceModel.IsClosed.natCard_corner_eq_two_mul_geomEdge`, `TauCeti.SurfaceModel.IsClosed.three_mul_natCard_face_eq_two_mul_geomEdge`, `TauCeti.SurfaceModel.IsClosed.natCard_geomEdge_eq_of_forall_sides_eq_three`, `TauCeti.SurfaceModel.IsClosed.natCard_face_eq_of_forall_sides_eq_three`, `TauCeti.SurfaceModel.IsClosed.three_mul_natCard_face_le_two_mul_geomEdge`, `TauCeti.SurfaceModel.IsClosed.natCard_geomEdge_le_of_forall_three_le_sides`, `TauCeti.SurfaceModel.IsClosed.natCard_geomEdge_le_three_mul_vert_sub_six`: closed handshake, triangulation identities, and planar/surface edge bounds.
- `TauCeti.SurfaceModel.kleinBottle`, `TauCeti.SurfaceModel.torus_and_kleinBottle_separation`: combinatorial Klein bottle `a b a b⁻¹` and orientability separation from `torus` at `χ = 0`.
- `TauCeti.SurfaceModel.orientableGenusWord`, `TauCeti.SurfaceModel.orientableGenus`, `TauCeti.SurfaceModel.nonorientableCrosscapWord`, `TauCeti.SurfaceModel.nonorientableCrosscap`: canonical closed orientable genus-`g` and non-orientable `k`-crosscap surface models.
- `TauCeti.SurfaceModel.exists_orientableGenus_eulerChar_iff`, `TauCeti.SurfaceModel.exists_nonorientableCrosscap_eulerChar_iff`, `TauCeti.SurfaceModel.eulerChar_orientableGenus_eq_iff`, `TauCeti.SurfaceModel.eulerChar_nonorientableCrosscap_eq_iff`: Euler realization and injectivity.

**Sources**: [Stillwell 1993](https://doi.org/10.1007/978-1-4612-4372-4), *Classical Topology and Combinatorial Group Theory*; [Massey 1991](https://doi.org/10.1007/978-1-4939-9063-4), *A Basic Course in Algebraic Topology*; [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*


### Closed Cellular Surface Embeddings of Simple Graphs and Discharging Foundations

`PaperLib.Topology.Surface.SimpleEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Surface/SimpleEmbedding.lean) · 77 public theorems · 25 definitions · 1,423 lines

Combinatorial surface embeddings of simple graphs on canonical `TauCeti.SurfaceModel` and `TauCeti.SerreGraph` carriers, local corner and triangular-face incidence bounds, weighted Euler threshold identities in `ℤ` and `ℝ`, general discharging charge conservation, and verified complete-graph triangulations ($K_3, K_4, K_6, K_7, K_9$).

**Main declarations**

- `TauCeti.SerreGraph.Iso.vertexDegree_eq`, `natCard_V_eq`, `natCard_E_eq`, `natCard_geomEdge_eq` (extending `TauCeti.SerreGraph.Iso`).
- `SimpleGraph.Iso.toSerreGraphIso`, `SimpleGraph.toSerreGraph_vertexDegree`, `SimpleGraph.toSerreGraph_loopless`, `SimpleGraph.toSerreGraph_simple`, `SimpleGraph.toSerreGraph_connected_iff`.
- `TauCeti.SurfaceModel.transportGraph`, `TauCeti.SurfaceModel.reindexFace`.
- `SimpleGraph.HasClosedSurfaceEmbedding`, `hasClosedSurfaceEmbedding_of_surfaceModel`, `hasClosedSurfaceEmbedding_iff_exists_graph_eq`, `Iso.hasClosedSurfaceEmbedding_iff`, `HasClosedSurfaceEmbedding.finite`, `HasClosedSurfaceEmbedding.connected`, `not_hasClosedSurfaceEmbedding_bot_fin2`.
- `TauCeti.SurfaceModel.two_le_sides`, `three_le_sides_of_two_le_vertexDegree`, `three_le_sides_of_three_le_natCard_V`, `pairwise_ne_of_sides_eq_three`, `SimpleGraph.exists_ordered_vertices_of_sides_eq_three`, `cornersAt`, `IsClosed.natCard_cornersAt_eq_vertexDegree`, `incidentThreeFaces`, `IsClosed.ncard_incidentThreeFaces_le_vertexDegree`, `edgeIncidentThreeFaces`, `mem_edgeIncidentThreeFaces_iff_exists_corners`, `IsClosed.ncard_edgeIncidentThreeFaces_le_two`, `IsClosed.ncard_commonThreeFaces_le_two`.
- `TauCeti.SurfaceModel.IsClosed.sum_vertexDegree_sub_six_add_sum_two_mul_sides_sub_six`, `sum_vertexDegree_sub_six_le`, `sum_vertexDegree_sub_six_add_sum_two_mul_sides_sub_six_real`, `sum_vertexDegree_sub_six_le_real`, `sum_vertexDegree_sub_four_add_sum_sides_sub_four`, `sum_vertexDegree_sub_four_add_sum_sides_sub_four_real`.
- `Finset.dischargedWeight`, `Finset.sum_dischargedWeight`, `Fintype.dischargedVertexWeight`, `Fintype.dischargedFaceWeight`, `Fintype.sum_dischargedVertexWeight_add_sum_dischargedFaceWeight`.
- `TauCeti.SurfaceModel.ofCompleteGraphTriangles`, `completeGraph3Sphere`, `completeGraph4Sphere`, `completeGraph6ProjectivePlane`, `not_isOrientable_completeGraph6ProjectivePlane`, `completeGraph7Torus`, `completeGraph9N5`, `hasClosedSurfaceEmbedding_completeGraph_fin3`, `hasClosedSurfaceEmbedding_completeGraph_fin4`, `hasClosedSurfaceEmbedding_completeGraph_fin6`, `hasClosedSurfaceEmbedding_completeGraph_fin7`, `hasClosedSurfaceEmbedding_completeGraph_fin9`, `SimpleGraph.exists_nontrivial_hasClosedSurfaceEmbedding_and_not`.

**Sources**: [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Ringel 1974](https://doi.org/10.1007/978-3-642-65759-7), *Map Color Theorem*


### Homological Recognition and Jordan--Schoenflies Separation of the Two-Sphere

`PaperLib.Topology.Surface.SphereRecognition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Surface/SphereRecognition.lean) · 34 public theorems · 9 definitions · 1,137 lines

Under standard Lean axioms, recognition theorems characterizing `Metric.sphere (0 : EuclideanSpace ℝ (Fin 3)) 1` among closed topological `2`-manifolds, together with the Jordan--Schoenflies trichotomy and closure-nullhomotopy theorem for open subsets bounded by a Jordan curve:

1. **Hyperbolic surface Euler characteristic**: `HyperbolicSurface g hg` (`g ≥ 2`) has `TauCeti.FiniteCWType` and `TauCeti.eulerChar (HyperbolicSurface g hg) = 2 - 2 * g`.
2. **Closed `2`-sphere recognition**: for a compact connected Hausdorff `2`-manifold `S` (`ChartedSpace E S`, `Module.finrank ℝ E = 2`), `S ≃ₜ S²` iff `S` is homologically oriented with `TauCeti.surfaceGenus S = 0`, iff `IsHomologySphere ℤ 2 S` (no orientability assumed), and iff `SimplyConnectedSpace S`, plus the oriented `H₁(S; ℤ) = 0` criterion.
3. **Equatorial hemispheres and punctured `2`-spheres**: `S² \ E₀ = H_+ ∪ H_-` into disjoint open connected hemispheres with `closure H_± ≃ₜ Metric.closedBall (0 : EuclideanSpace ℝ (Fin 2)) 1`, and stereographic homeomorphisms `{x : S² // x ≠ q} ≃ₜ EuclideanSpace ℝ (Fin 2)`.
4. **Jordan--Schoenflies trichotomy and closure-nullhomotopy**: for `C ⊆ S²` homeomorphic to `Circle` (or `Metric.sphere (0 : EuclideanSpace ℝ (Fin 2)) 1`) and open `U ⊆ S²` with `Disjoint U C` and `frontier U ⊆ C`, either `U = ∅`, `closure U ≃ₜ closedBall 0 1`, or `U = Cᶜ` (`closure U = Set.univ`), and for `U.Nonempty` the inclusion `U → closure U` is nullhomotopic; plus transport along `M ≃ₜ S²` and `[Nontrivial]` witnesses.

**Main declarations**

- `TopologicalSpace.instFiniteCWTypeHyperbolicSurface`, `TopologicalSpace.eulerChar_hyperbolicSurface`
- `TopologicalSpace.homeomorph_sphere_two_of_oriented_surfaceGenus_eq_zero`, `TopologicalSpace.nonempty_homeomorph_sphere_two_iff_oriented_surfaceGenus_eq_zero`, `TopologicalSpace.homeomorph_sphere_two_of_oriented_isZero_singularHomology_one`
- `TopologicalSpace.isHomologySphere_sphere_two`, `TopologicalSpace.homeomorph_sphere_two_of_isHomologySphere`, `TopologicalSpace.nonempty_homeomorph_sphere_two_iff_isHomologySphere`
- `TopologicalSpace.homeomorph_sphere_two_of_simplyConnectedSpace`, `TopologicalSpace.nonempty_homeomorph_sphere_two_iff_simplyConnectedSpace`
- `TopologicalSpace.sphereTwoEquator`, `TopologicalSpace.sphereTwoUpperHemisphere`, `TopologicalSpace.sphereTwoLowerHemisphere`, `TopologicalSpace.sphereTwoClosedUpperHemisphereHomeomorph`, `TopologicalSpace.sphereTwoClosedLowerHemisphereHomeomorph`, `TopologicalSpace.sphereTwo_compl_equator_components`
- `TopologicalSpace.sphereTwoComplSingletonHomeomorph`, `TopologicalSpace.contractibleSpace_sphereTwo_compl_singleton`, `TopologicalSpace.sphereTwo_compl_singleton_contractible`
- `TopologicalSpace.sphereTwo_open_nullhomotopic_in_closure_of_frontier_subset`, `TopologicalSpace.sphereTwo_open_nullhomotopic_in_closure_of_frontier_subset_of_sphere`, `TopologicalSpace.open_nullhomotopic_in_closure_of_homeomorph_sphereTwo`, `TopologicalSpace.open_nullhomotopic_in_closure_of_homeomorph_sphereTwo_of_sphere`, `TopologicalSpace.open_nullhomotopic_in_closure_of_isHomologySphere_two`

**Sources**: [Moise 1977](https://doi.org/10.1007/978-1-4612-9906-6), *Geometric Topology in Dimensions 2 and 3*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Lee 2011](https://doi.org/10.1007/978-1-4419-7940-7), *Introduction to Topological Manifolds*; [Thomassen 1992](https://doi.org/10.1080/00029890.1992.11995820), *The Jordan-Schönflies Theorem and the Classification of Surfaces*


### Single-Edge Deletion Surgery, Universal Euler Bound, and Subgraph Closure

`PaperLib.Topology.Surface.SubgraphClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Surface/SubgraphClosure.lean) · 3 public theorems · 7 definitions · 1,482 lines

Single-edge deletion surgery on loopless closed `TauCeti.SurfaceModel`s, the universal Euler characteristic upper bound `S.eulerChar ≤ 2` for loopless closed polygonal surface models, and Euler-nondecreasing component extraction after edge deletion.

**Main declarations**

- `TauCeti.SurfaceModel.IsClosed.exists_deleteEdge_surgery`: single-edge deletion trichotomy on loopless closed `SurfaceModel`s with at least `2` geometric edges.
- `TauCeti.SurfaceModel.IsClosed.eulerChar_le_two_of_loopless`: universal bound `S.eulerChar ≤ 2`.
- `TauCeti.SurfaceModel.IsClosed.exists_component_of_deleteEdge`: Euler-nondecreasing component extraction after deleting a geometric edge.

**Sources**: [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*


### Surface Gluing Homology, Complementary Pieces, and Planar Caps

`PaperLib.Topology.Surface.SurfaceGluingHomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Surface/SurfaceGluingHomology.lean) · 10 public theorems · 18 definitions · 1,233 lines

This module establishes three core results for compact bordered subsurfaces `P` inside a topological `2`-manifold without boundary (`IsTopologicalSurface S`):

1. **Planar interior implies spherical cap**: if `interior P.carrier` is planar, then `CappedBorderedSurface P` is homeomorphic to `PolygonQuotient sphereWord` and has rational Euler characteristic `2`.
2. **Complementary bordered pieces**: for nested compact bordered subsurfaces `P ⊆ interior P'`, `P'.carrier \ interior P.carrier` is a compact `2`-manifold with boundary having finitely many connected components `diffPiece hS hPP' c`, each a compact bordered subsurface, bounded in number by `Nat.card (ConnectedComponents (manifoldBoundary2 ↥P.carrier))`.
3. **Mayer--Vietoris Euler characteristic gluing law**: `rationalEulerChar (CappedBorderedSurface P')` equals `rationalEulerChar (CappedBorderedSurface P)` plus the sum of `rationalEulerChar` of the capped complementary pieces minus `2 * b_P`, implying monotonicity `2 - rationalEulerChar (CappedBorderedSurface P) ≤ 2 - rationalEulerChar (CappedBorderedSurface P')`.

**Main declarations**

- `PaperLib.CappedBorderedSurface.nonempty_homeomorph_sphereWord_of_isPlanarSurface_interior`
- `PaperLib.CappedBorderedSurface.rationalEulerChar_eq_two_of_isPlanarSurface_interior`
- `PaperLib.CompactBorderedSubsurface.isSurfaceWithBoundary_sdiff_interior`
- `PaperLib.CompactBorderedSubsurface.finite_connectedComponents_sdiff_interior`
- `PaperLib.CompactBorderedSubsurface.diffPiece`
- `PaperLib.CompactBorderedSubsurface.diffPiece_carrier_def`
- `PaperLib.CompactBorderedSubsurface.diffPiece_carrier_subset`
- `PaperLib.CompactBorderedSubsurface.diffPiece_interior_subset`
- `PaperLib.CompactBorderedSubsurface.card_diffPieces_le_card_boundary`
- `PaperLib.CompactBorderedSubsurface.cappedEulerChar_gluing`
- `PaperLib.CompactBorderedSubsurface.two_sub_cappedEulerChar_mono`

**Sources**: [Richards 1963](https://doi.org/10.1090/s0002-9947-1963-0143186-0), *On the Classification of Noncompact Surfaces*; [Massey 1991](https://doi.org/10.1007/978-1-4939-9063-4), *A Basic Course in Algebraic Topology*; [Lee 2011](https://doi.org/10.1007/978-1-4419-7940-7), *Introduction to Topological Manifolds*


### Algebraic Structure and Rigidity of Surface Fundamental Groups

`PaperLib.Topology.Surface.SurfaceGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Surface/SurfaceGroup.lean) · 57 public theorems · 38 definitions · 1,036 lines

This module establishes the algebraic structure, abelianizations, complete isomorphism rigidity, and low-genus presentations of compact orientable and non-orientable surface groups `TauCeti.SurfaceGroup.Orientable` and `TauCeti.SurfaceGroup.Nonorientable`:

1. **Freeness of bordered surface groups (`Orientable.borderedEquivFreeGroup`, `Nonorientable.borderedEquivFreeGroup`)**: for every $g, m \in \mathbb{N}$, the bordered orientable surface group $S^+(g, m + 1)$ is freely generated by $a_0, \dots, a_{g - 1}, b_0, \dots, b_{g - 1}, p_0, \dots, p_{m - 1}$ of rank $2g + m$, and the bordered non-orientable surface group $S^-(g, m + 1)$ is freely generated by $c_0, \dots, c_{g - 1}, p_0, \dots, p_{m - 1}$ of rank $g + m$.
2. **Abelianizations of closed surface groups (`Orientable.closedCommHomEquiv`, `Orientable.abelianizationMulEquiv`, `Nonorientable.abelianizationMulEquiv`)**: for every $g \in \mathbb{N}$, $S^+(g, 0)^{\mathrm{ab}} \simeq^* \mathrm{Multiplicative} (\mathrm{Fin}\,g \oplus \mathrm{Fin}\,g \to \mathbb{Z})$, and for every $k \in \mathbb{N}$, $S^-(k + 1, 0)^{\mathrm{ab}} \simeq^* \mathrm{Multiplicative} ((\mathrm{Fin}\,k \to \mathbb{Z}) \times \mathbb{Z}/2\mathbb{Z})$.
3. **Complete isomorphism classification (`Orientable.nonempty_mulEquiv_iff`, `Nonorientable.nonempty_mulEquiv_iff`, `Orientable.isEmpty_mulEquiv_nonorientable`)**: closed surface groups $S^+(g, 0)$ and $S^-(k + 1, 0)$ are pairwise non-isomorphic across distinct genera and orientability classes.
4. **Klein bottle semidirect form and Dyck's handle–crosscap isomorphism (`Nonorientable.kleinBottleSemidirectEquiv`, `DyckSurfaceGroup`, `dyckSurfaceGroupEquiv`)**: $S^-(2, 0) \simeq^* \mathbb{Z} \rtimes_{-1} \mathbb{Z}$ via `FreeByCyclic`, and the one-handle one-crosscap group $D = \langle a, b, c \mid a^{-1} b^{-1} a b c^2 = 1 \rangle$ is isomorphic to $S^-(3, 0)$.

**Main declarations**

- `Orientable.borderedEquivFreeGroup`, `Orientable.borderedBasis`, `Orientable.instIsFreeGroupSucc`, `Orientable.borderedEquivFreeGroupFin`
- `Nonorientable.borderedEquivFreeGroup`, `Nonorientable.borderedBasis`, `Nonorientable.instIsFreeGroupSucc`, `Nonorientable.borderedEquivFreeGroupFin`
- `Orientable.closedCommHomEquiv`, `Orientable.abelianizationMulEquiv`, `Nonorientable.prod_of_c_sq`, `Nonorientable.abelianizationMulEquiv`
- `Orientable.nonempty_mulEquiv_iff`, `Nonorientable.nonempty_mulEquiv_iff`, `Orientable.isEmpty_mulEquiv_nonorientable`, `Orientable.not_nonempty_mulEquiv_nonorientable`
- `TauCeti.SurfaceGroup.Nonorientable.kleinBottleSemidirectEquiv`
- `TauCeti.SurfaceGroup.DyckGenerator`, `TauCeti.SurfaceGroup.dyckRelator`, `TauCeti.SurfaceGroup.DyckSurfaceGroup`, `TauCeti.SurfaceGroup.DyckSurfaceGroup.lift`, `TauCeti.SurfaceGroup.DyckSurfaceGroup.hom_ext`, `TauCeti.SurfaceGroup.DyckSurfaceGroup.instNontrivial`, `TauCeti.SurfaceGroup.dyckSurfaceGroupEquiv`

**Sources**: [Stillwell 1993](https://doi.org/10.1007/978-1-4612-4372-4), *Classical Topology and Combinatorial Group Theory*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Massey 1991](https://doi.org/10.1007/978-1-4939-9063-4), *A Basic Course in Algebraic Topology*; [von Dyck 1888](https://doi.org/10.1007/bf01443580), *Beiträge zur Analysis situs*


### Boundary Vertex Unpinching for Topological Surface Disk Patches

`PaperLib.Topology.Surface.SurfacePatchUnpinch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Surface/SurfacePatchUnpinch.lean) · 3 public theorems · 2 definitions · 620 lines

This module proves that given a finite topological disk patch `P : SurfaceDiskPatch S` on a topological $2$-manifold without boundary and a compact connected nonempty set `M ⊆ interior P.carrier`, removing small pairwise disjoint open vertex disks around the boundary vertices `P.graph.verts \ interior P.carrier` and taking the connected component containing `M` yields a compact bordered subsurface `P₀ : CompactBorderedSubsurface S` with `M ⊆ interior P₀.carrier` and `P₀.carrier ⊆ P.carrier`.

**Main declarations**

- `PaperLib.CompactBorderedSubsurface.isSurfaceWithBoundary_of_homeomorph_closedBall`
- `PaperLib.CompactBorderedSubsurface.isSurfaceWithBoundary_of_local_agree`
- `PaperLib.CompactBorderedSubsurface.exists_of_surfaceDiskPatch`

**Sources**: [Richards 1963](https://doi.org/10.1090/s0002-9947-1963-0143186-0), *On the Classification of Noncompact Surfaces*; [Lee 2011](https://doi.org/10.1007/978-1-4419-7940-7), *Introduction to Topological Manifolds*


