# CW Complex

Area `PaperLib.Topology.CWComplex` of DeepMind's PaperLib: 32 modules, 976 public theorems, 503 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BarycentricRealization` | 15 | Barycentric Realization of Finite Regular CW Complexes |
| `BjornerSphere` | 15 | Björner's Sphere Recognition Theorem for Regular CW Complexes |
| `CancellingCellPair` | 2 | Cancelling `(2, 3)`-Cell Pairs |
| `ColimitCWType` | 1 | CW Type of Sequential Colimits of Cofibration Towers |
| `ComplexGrassmannian` | 18 | The Classical CW Structure on the Complex Grassmannian |
| `Connectedness` | 45 | Connected Components, One-Skeleton Graphs, and Cellular Dimension of CW Complexes |
| `ContractiveFlow` | 39 | Open Cones, Half-Spaces, and Contractive Flows on Stratified Links |
| `EquivariantCoveringHomotopy` | 2 | Palais's Equivariant Covering Homotopy Theorem for Smooth Compact Lie Group Actions |
| `EquivariantRestriction` | 6 | Equivariant CW Skeletons of Homogeneous Spaces Under Subgroup Restriction |
| `EquivariantSkeleton` | 24 | Equivariant CW Skeletons and Sequential Presentations |
| `EquivariantTriangulationLift` | 3 | Barycentric Subdivision Carrier Property and Equivariant CW Skeleton Assembly |
| `GraphRealization/Basic` | 76 | One-Dimensional CW Geometric Realization of Multigraphs |
| `GraphRealization/Cycle` | 6 | Cycle Multigraphs and Explicit Circle Homeomorphisms |
| `GraphRealization/Product` | 46 | Finite Indexed Products of CW Complexes and One-Dimensional Specializations |
| `IndexedJoin` | 94 | Symmetric Multi-Factor Topological Join |
| `Join` | 44 | Point-Set Topology, Embeddings, and Functoriality for Topological Joins |
| `JoinCW` | 50 | Finite CW Structures, Subjoins, Subcomplex Distributivity, and Endpoint HEP for `TopJoin` |
| `JoinSphere` | 30 | Associativity, Suspensions, Join Powers, and Spheres for Topological Joins |
| `LocalConnectivity` | 12 | Local connectivity, covering lifts, and extension for relative CW complexes |
| `LocalFiniteness` | 35 | Local Finiteness, Countability, Paracompactness, and Metrizability of CW Complexes |
| `MappingTelescope` | 23 | CW Structure, Separation, Compact Stage Factorization, and Base Rays of Double Mapping Telescopes |
| `Neighborhood` | 93 | Cell Adjacency, Combinatorial Stars, $k$-Neighborhoods, and Discrete Gradient Fields |
| `OneDimensional` | 18 | Classification, Free Fundamental Group, and Asphericity of One-Dimensional CW Complexes |
| `OneReduction` | 6 | Finite One-Reduction and Cell-by-Cell Mapping Cone Induction |
| `Paracompact` | 4 | Paracompactness of Hausdorff CW Complexes |
| `RegularCW` | 76 | Regular CW Complexes, Face Posets, Cell-Closure Decomposition, and Radial Coning |
| `Separation` | 29 | Perfect Normality, Complete Normality, and Cellular Tietze Extension for CW Complexes |
| `SequentialAttachment` | 70 | Sequential Cell Attachments and Finite CW Complex Realization |
| `SimplexOrbitLift` | 5 | Monotone-Orbit-Type Simplex Lifting for Compact Lie Group Actions |
| `SliceCoveringHomotopy` | 5 | Local Equivariant Covering Homotopy Inside a Riemannian Slice Tube |
| `SubcomplexCollapse` | 4 | CW Quotients by Subcomplexes and Zero-Cell Reduction |
| `SubcomplexLattice` | 80 | Complete Distributive Lattice of Subcomplexes, Generated Hulls, and Compact Absorption |

### Barycentric Realization of Finite Regular CW Complexes

`PaperLib.Topology.CWComplex.BarycentricRealization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CWComplex/BarycentricRealization.lean) · 15 public theorems · 9 definitions · 1,067 lines

Pure-proof under standard Lean axioms that every finite regular CW complex `C` in a Hausdorff space is homeomorphic to the geometric realization of the order complex of its face poset `FacePoset C`, together with the order isomorphism and order-complex realization bridge identifying `Set.Ioo (⊥ : WithTop (WithBot P)) ⊤` with `P`, and domain-authentic `[Nontrivial]` positive and negative sharpness witnesses.

**Main declarations**

- `Order.iooWithTopWithBotOrderIso`: canonical order isomorphism `Set.Ioo (⊥ : WithTop (WithBot P)) ⊤ ≃o P` for any partial order `P`.
- `Order.orderComplexHomeomorphOfOrderIso`: canonical homeomorphism `(orderComplex P).Realization ≃ₜ (orderComplex Q).Realization` induced by `P ≃o Q`.
- `Order.orderComplexIooWithTopWithBotHomeomorph`: canonical homeomorphism `(orderComplex (Set.Ioo (⊥ : WithTop (WithBot P)) ⊤)).Realization ≃ₜ` `(orderComplex P).Realization`.
- `Topology.CWComplex.nonempty_homeomorph_realization_orderComplex`: every finite Hausdorff regular CW complex `C` is homeomorphic to `(orderComplex (FacePoset C)).Realization`, proved by induction on finite lower sets of `FacePoset C` using quotient-cone radial extension.
- `Topology.CWComplex.nonempty_homeomorph_realization_orderComplex_iooWithTopWithBot`: bridge identifying `C` with the realization of the order complex of the proper part `Set.Ioo (⊥ : WithTop (WithBot (FacePoset C))) ⊤`.
- `Topology.CWComplex.nonempty_homeomorph_realization_orderComplex_unitInterval`: domain-authentic `[Nontrivial]` positive witness on `Icc (0 : ℝ) 1`.
- `Topology.CWComplex.not_nonempty_homeomorph_realization_orderComplex_unitCircle`: domain-authentic `[Nontrivial]` negative sharpness witness showing regularity cannot be dropped on `S¹` with its minimal CW decomposition (`TauCeti.sphereCWComplex`), even when `HasCellClosureProperty` holds.

**Sources**: [Lundell & Weingram 1969](https://doi.org/10.1007/978-1-4684-6254-8), *The Topology of CW Complexes*; [Fritsch & Piccinini 1990](https://doi.org/10.1017/cbo9780511983948), *Cellular Structures in Topology*; [Björner 1984](https://doi.org/10.1016/s0195-6698(84)80012-8), *Posets, Regular CW Complexes and Bruhat Order*


### Björner's Sphere Recognition Theorem for Regular CW Complexes

`PaperLib.Topology.CWComplex.BjornerSphere` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CWComplex/BjornerSphere.lean) · 15 public theorems · 2 definitions · 616 lines

Unconditional formalization under standard Lean axioms of Björner's sphere recognition theorem (1984): if `C` is a finite Hausdorff regular CW complex whose face poset `FacePoset C` becomes a thin graded bounded poset of rank `d + 2` with `d`-shellable proper-part order complex upon adjoining `⊥` and `⊤`, then `C` is homeomorphic to the Euclidean `d`-sphere `S^d` in all dimensions `d : ℕ`.

**Main declarations**

- `Topology.CWComplex.HasThinShellableFacePoset`: combinatorial thin shellability predicate on `WithTop (WithBot P)` in dimension `d : ℕ` (`hasThinShellableFacePoset_def`).
- `Topology.CWComplex.nonempty_of_hasThinShellableFacePoset`: nonemptiness of `P`.
- `Topology.CWComplex.hasThinShellableFacePoset_of_orderIso`: transport along `P ≃o Q`.
- `Topology.CWComplex.hasThinShellableFacePoset_of_dual`: order-duality invariance.
- `Topology.CWComplex.hasThinShellableFacePoset_twoAntichain`: `0`-dimensional thin shellability for two-element antichains.
- `Topology.CWComplex.isPseudomanifold_orderComplex_facePoset_of_thin_shellable`: strong and closed weak `d`-pseudomanifold structure of `orderComplex (Set.Ioo (⊥ : WithTop (WithBot P)) ⊤)`.
- `Topology.CWComplex.bjornerSphereRecognition`: unconditional (under standard Lean axioms) sphere recognition theorem `C ≃ₜ Metric.sphere (0 : EuclideanSpace ℝ (Fin (d + 1))) 1` for every finite Hausdorff regular CW complex satisfying `HasThinShellableFacePoset (FacePoset C) d`.
- Positive `[Nontrivial]` witnesses: `discretePairCWComplex_homeomorph_sphere_zero` (`d = 0` on a two-point discrete CW complex `S⁰`) and `hexagon_thinShellable_and_sphere` (`d = 1` on `S¹` via the thin shellable proper-part hexagon of `Finset (Fin 3)`).
- Negative sharpness witnesses: `not_hasThinShellableFacePoset_threePoints` (failing thin shellability on a 3-point `0`-dimensional regular CW complex) and `threeDiamond_not_thinShellableFacePoset` (non-thin 3-diamond poset).

**Sources**: [Fritsch & Piccinini 1990](https://doi.org/10.1017/cbo9780511983948), *Cellular Structures in Topology*; [Lundell & Weingram 1969](https://doi.org/10.1007/978-1-4684-6254-8), *The Topology of CW Complexes*; [Björner 1984](https://doi.org/10.1016/s0195-6698(84)80012-8), *Posets, Regular CW Complexes and Bruhat Order*; [Danaraj & Klee 1978](https://doi.org/10.1016/s0167-5060(08)70320-0), *Which Spheres are Shellable?*


### Cancelling `(2, 3)`-Cell Pairs

`PaperLib.Topology.CWComplex.CancellingCellPair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CWComplex/CancellingCellPair.lean) · 2 public theorems · 9 definitions · 614 lines

Given a topological space `W`, a loop `γ : ∂D² → W`, and a null-homotopy extension `g : D² → W` satisfying `g ∘ ∂D² = γ`, attaching a `2`-cell along `γ` to form `W₁ = W ∪_γ D²` and then attaching a `3`-cell along the northern/southern hemisphere map `ψ : ∂D³ → W₁` (sending the northern hemisphere onto the attached `2`-cell and the southern hemisphere into `W` via `g`) produces a space `W₂ = W₁ ∪_ψ D³` that strongly deformation retracts onto `W`.

**Main declarations**

- `Topology.CWComplex.singleDiskSet`, `Topology.CWComplex.singleDiskAdj`, `Topology.CWComplex.singleDiskAdj_inl_bdry`: `PUnit`-indexed single-disk adjunction space and its boundary identification lemma.
- `Topology.CWComplex.cancellingPairMap`: northern/southern hemisphere attaching map `∂D³ → W ∪_γ D²`.
- `Topology.CWComplex.cancellingPairHomotopyEquiv`: strong deformation retraction equivalence `W ≃ₕ (W ∪_γ D²) ∪_ψ D³`.

**Sources**: [Geoghegan 2008](https://doi.org/10.1007/978-0-387-74614-2), *Topological Methods in Group Theory*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*


### CW Type of Sequential Colimits of Cofibration Towers

`PaperLib.Topology.CWComplex.ColimitCWType` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CWComplex/ColimitCWType.lean) · 1 public theorems · 25 definitions · 1,410 lines

Any sequential colimit in `TopCat.{u}` of spaces having `TauCeti.CWType`, bonded along closed embeddings with the homotopy extension property (closed cofibrations), again has `TauCeti.CWType`.

**Main results**

- `PaperLib.Topology.CWComplex.cwType_of_isColimit_cofibrationTower`: sequential colimits of closed cofibration towers of `CWType` spaces again have `CWType`.

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [tom Dieck 2008](https://doi.org/10.4171/048), *Algebraic Topology*; [Milnor 1956](https://doi.org/10.2307/1970012), *Construction of Universal Bundles, II*


### The Classical CW Structure on the Complex Grassmannian

`PaperLib.Topology.CWComplex.ComplexGrassmannian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CWComplex/ComplexGrassmannian.lean) · 18 public theorems · 27 definitions · 1,465 lines

Flags: 1 formalization caveat

The finite complex Grassmannian `TauCeti.finiteGrassmannian ℂ k n` of `k`-dimensional subspaces of `ℂⁿ` carries a classical finite CW complex structure (`TauCeti.finiteGrassmannian.cwComplex`), following Milnor–Stasheff, *Characteristic Classes*, §6.

**Main declarations**

- `TauCeti.finiteGrassmannian.schubertCell`, `schubertCell_def`, `mem_schubertCell_iff`, `disjoint_schubertCell`, `iUnion_schubertCell`, `nonempty_schubertCell`: Schubert cell partition of `finiteGrassmannian ℂ k n`.
- `TauCeti.finiteGrassmannian.cellMap`, `cellMap_source`, `cellMap_target`, `image_cellMap_ball`, `cellMap_zero`, `continuousOn_cellMap`, `continuousOn_cellMap_symm`, `exists_lt_cellMap_mem_schubertCell`: characteristic maps and continuity/boundary properties.
- `TauCeti.finiteGrassmannian.cwComplex`, `cellEquiv`, `map_cwComplex`, `openCell_cwComplex`, `finite_cwComplex`, `nat_card_cell_cwComplex`, `nat_card_cell_cwComplex_of_le`, `nat_card_cell_cwComplex_of_lt`, `finiteCWType`: classical finite CW structure and `FiniteCWType` instance on `finiteGrassmannian ℂ k n`.

**Sources**: [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826), *Characteristic Classes*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*


### Connected Components, One-Skeleton Graphs, and Cellular Dimension of CW Complexes

`PaperLib.Topology.CWComplex.Connectedness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CWComplex/Connectedness.lean) · 45 public theorems · 7 definitions · 988 lines

Flags: 1 formalization caveat

This module establishes the topological and combinatorial connectivity properties of classical relative and absolute CW complexes together with the theory of cellular dimension in `WithBot ℕ∞`.

**Main declarations**

- `RelCWComplex.isPathConnected_openCell`, `RelCWComplex.isConnected_openCell`, `RelCWComplex.isPathConnected_closedCell`, `RelCWComplex.isConnected_closedCell`: path-connectedness and connectedness of open and closed cells.
- `CWComplex.pathComponent_eq_connectedComponent`, `CWComplex.isOpen_connectedComponent`: equality of path and connected components and openness of connected components in Hausdorff CW complexes.
- `CWComplex.componentSubcomplex`, `CWComplex.sigmaComponentHomeomorph`: connected-component subcomplexes and the topological sum homeomorphism `(Σ c, componentSubcomplex C c) ≃ₜ C`.
- `CWComplex.joined_zeroCell_iff_reachable`, `CWComplex.connectedComponentsEquivGraph`, `CWComplex.isConnected_tfae`: combinatorial `1`-skeleton reachability, component bijection, and four-way connectedness equivalence.
- `RelCWComplex.cellDim`, `RelCWComplex.cellDim_le_natCast_iff_skeleton_eq`, `RelCWComplex.Subcomplex.cellDim_mono`, `CWComplex.cellDim_sigma`, `CWComplex.cellDim_prod`: cellular dimension, skeletal stabilization, monotonicity, disjoint union law, and product dimension formula.
- `CWComplex.cellDim_univ_of_discreteTopology`, `CWComplex.cellDim_sphere`, `CWComplex.cellDim_realProjectiveSpace`, `CWComplex.cellDim_complexProjectiveSpace`, `CWComplex.cellDim_wedgeCircles_of_nonempty`, `CWComplex.cellDim_wedgeCircles_of_isEmpty`: cellular dimensions of standard CW complexes.

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Fritsch & Piccinini 1990](https://doi.org/10.1017/cbo9780511983948), *Cellular Structures in Topology*; [Lundell & Weingram 1969](https://doi.org/10.1007/978-1-4684-6254-8), *The Topology of CW Complexes*


### Open Cones, Half-Spaces, and Contractive Flows on Stratified Links

`PaperLib.Topology.CWComplex.ContractiveFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CWComplex/ContractiveFlow.lean) · 39 public theorems · 26 definitions · 1,397 lines

Flags: 1 formalization caveat

This module develops open cones, half-space and positive-orthant homeomorphisms, links of strata in normed spaces, and contractive `(0, ∞)`-flows:

1. **Open cones, half-spaces, and positive orthants**: `openConeRel`, `openConeSetoid`, `OpenCone`, `OpenCone.mk`, `OpenCone.isApex`, `OpenCone.congr`, `openConeClosedBallHomeomorphHalfSpace : OpenCone (closedBall 0 1) ≃ₜ ℝⁿ × ℝ≥0`, `quadrantHomeomorphHalfPlane`, `euclideanProdHomeomorph`, `halfSpaceProdHomeomorph`, `posRealHomeomorphReal`, `posOrthantHomeomorphEuclidean`, `posOrthantHomeomorphOpenBall`, and `posOrthantProdHomeomorph`.
2. **Links of strata and contractive `(0, ∞)`-flows**: `cellLink`, `IsContractiveFlow`, `contractiveHitTime`, `isContractiveFlow_smul`, `not_isContractiveFlow_const`, `contractiveProductHomeomorph`, `contractiveConeHomeomorph`, `linkStratifiedHomeomorph`, `linkStratifiedConeHomeomorph`, `unique_of_homeomorph_prod_Ioi`, `linkCellHomeomorphPosOrthant_of_dim_one`, and `linkCellHomeomorphPosOrthant`.

**Main declarations**

- `Topology.openConeRel`, `Topology.openConeSetoid`, `Topology.OpenCone`, `Topology.OpenCone.mk`, `Topology.OpenCone.isApex`, `Topology.OpenCone.congr`
- `Topology.openConeClosedBallHomeomorphHalfSpace`, `Topology.quadrantHomeomorphHalfPlane`, `Topology.euclideanProdHomeomorph`, `Topology.halfSpaceProdHomeomorph`, `Topology.posRealHomeomorphReal`, `Topology.posOrthantHomeomorphEuclidean`, `Topology.posOrthantHomeomorphOpenBall`, `Topology.posOrthantProdHomeomorph`
- `Topology.cellLink`, `Topology.IsContractiveFlow`, `Topology.contractiveHitTime`, `Topology.isContractiveFlow_smul`, `Topology.not_isContractiveFlow_const`
- `Topology.contractiveProductHomeomorph`, `Topology.contractiveConeHomeomorph`, `Topology.linkStratifiedHomeomorph`, `Topology.linkStratifiedConeHomeomorph`, `Topology.unique_of_homeomorph_prod_Ioi`, `Topology.linkCellHomeomorphPosOrthant_of_dim_one`, `Topology.linkCellHomeomorphPosOrthant`

**Sources**: [Fritsch & Piccinini 1990](https://doi.org/10.1017/cbo9780511983948), *Cellular Structures in Topology*; [Lundell & Weingram 1969](https://doi.org/10.1007/978-1-4684-6254-8), *The Topology of CW Complexes*; [Galashin, Karp & Lam 2021](https://doi.org/10.1016/j.aim.2021.108123), *The totally nonnegative Grassmannian is a ball*


### Palais's Equivariant Covering Homotopy Theorem for Smooth Compact Lie Group Actions

`PaperLib.Topology.CWComplex.EquivariantCoveringHomotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CWComplex/EquivariantCoveringHomotopy.lean) · 2 public theorems · 4 definitions · 894 lines

This module establishes Palais's equivariant covering homotopy theorem (with stationarity) for smooth actions of compact finite-dimensional real Lie groups on compact boundaryless smooth manifolds, together with its stabilizer-preserving section lifting corollary, unconditionally under standard Lean axioms.

**Main results**

- `PaperLib.Topology.exists_equivariant_covering_homotopy`: Palais's global stationary equivariant covering homotopy theorem for compact smooth `G`-manifolds, proved by strong induction on `dim M` using local slice-tube lifting from `PaperLib.Topology.CWComplex.SliceCoveringHomotopy` and a countable partition of unity on the paracompact orbit space `X / G`.
- `PaperLib.Topology.exists_section_covering_homotopy`: stabilizer-preserving section covering homotopy corollary obtained by pullback along an initial section `s₀ : Z → M`.

**Sources**: [Palais 1960](https://doi.org/10.1090/memo/0036), *The classification of G-spaces*; [Bredon 1972](https://doi.org/10.1016/s0079-8169(08)x6007-6), *Introduction to Compact Transformation Groups*; [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*


### Equivariant CW Skeletons of Homogeneous Spaces Under Subgroup Restriction

`PaperLib.Topology.CWComplex.EquivariantRestriction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CWComplex/EquivariantRestriction.lean) · 6 public theorems · 0 definitions · 307 lines

This module proves Illman's equivariant triangulation and finite CW skeleton theorem for homogeneous spaces `G ⧸ L` of compact finite-dimensional real Lie groups `G` restricted to a closed subgroup `H ≤ G`, together with direct base cases and a hypothesis-sharpness counterexample, all unconditionally under standard Lean axioms.

**Main declarations**

- `TopologicalSpace.illman_homogeneous_space_equivariantFiniteCWSkeleton`: for a compact finite-dimensional real Lie group `G` and closed subgroups `H, L ≤ G`, the homogeneous space `G ⧸ L` equipped with the restricted `H`-action admits a finite `H`-CW skeleton (`EquivariantFiniteCWSkeleton`).
- `TopologicalSpace.equivariantFiniteCWSkeleton_homogeneous_top_left`: `0`-skeleton when `H = ⊤`.
- `TopologicalSpace.equivariantFiniteCWSkeleton_homogeneous_top_right`: `0`-skeleton when `L = ⊤`.
- `TopologicalSpace.equivariantFiniteCWSkeleton_homogeneous_of_finite`: `0`-skeleton for any finite discrete group `G` and arbitrary subgroups `H, L ≤ G`.
- `TopologicalSpace.not_equivariantFiniteCWSkeleton_cantorGroup` and `TopologicalSpace.exists_compact_t2_group_not_equivariantFiniteCWSkeleton_restriction`: sharpness counterexamples showing that the Lie group hypothesis on `G` cannot be weakened to compact Hausdorff topological groups (witnessed by `TopologicalGroup.CantorGroup`).
- All results in this module are proved strictly under standard Lean axioms.

**Sources**: [Schwede 2018](https://doi.org/10.1017/9781108349161), *Global Homotopy Theory*; [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Illman 1983](https://doi.org/10.1007/bf01456063), *The equivariant triangulation theorem for actions of compact Lie groups*


### Equivariant CW Skeletons and Sequential Presentations

`PaperLib.Topology.CWComplex.EquivariantSkeleton` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CWComplex/EquivariantSkeleton.lean) · 24 public theorems · 21 definitions · 1,182 lines

This module develops finite equivariant CW skeletons (`EquivariantFiniteCWSkeleton`) and sequential equivariant CW presentations (`EquivariantCWPresentation`) for actions of a compact topological group `G`, using the canonical continuous equivariant map carrier `EquivariantMap`.

**Main declarations**

- `TopologicalSpace.EquivariantCW.toCont`: extract the underlying `ContinuousMap` of an `EquivariantMap` without synthesizing `SMul` instances.
- `TopologicalSpace.EquivariantCW.StdClosedBall`, `TopologicalSpace.EquivariantCW.StdSphere`, `TopologicalSpace.EquivariantCW.stdSphereToBall`, `TopologicalSpace.EquivariantCW.uliftSphereToBall`: standard Euclidean balls, spheres, and their universe-lifted closed boundary inclusions.
- `TopologicalSpace.EquivariantCW.prodLeftMulAction`, `TopologicalSpace.EquivariantCW.sigmaMulAction`: non-orphan `G`-actions on products (acting on the left factor) and sigma types (acting fiberwise), together with continuity proofs.
- `TopologicalSpace.EquivariantCW.isQuotientMap_pushout_sumElim`: for any pushout square in `TopCat`, the copairing `Sum.elim inl inr` is a quotient map.
- `TopologicalSpace.EquivariantFiniteCWSkeleton`: inductive skeleton presentation of a finite `G`-CW complex built from finite disjoint unions of closed-subgroup orbits `G ⧸ L j` by attaching finitely many equivariant cells `(G ⧸ L j) × D^{k+1}` along `(G ⧸ L j) × S^k` via pushouts in `TopCat`, with compactness, Hausdorffness, `UCGWHSpace`, `ContinuousSMul`, finiteness of connected components when `G` is subsingleton, and basic constructors (`empty`, `orbit`, `punit`, `equivariantHomeomorph`).
- `TopologicalSpace.EquivariantCWPresentation`: sequential colimit of finite `G`-CW complexes along `G`-equivariant closed embeddings, proved to be `UCGWHSpace` and `ContinuousSMul`, with compactness implying finite skeleton presentation (`equivariantFiniteCWSkeleton_of_compactSpace`) and embedding of finite skeletons (`ofFinite`).
- All results are proved under standard Lean axioms.

**Sources**: [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Schwede 2018](https://doi.org/10.1017/9781108349161), *Global Homotopy Theory*; [Illman 1983](https://doi.org/10.1007/bf01456063), *The equivariant triangulation theorem for actions of compact Lie groups*


### Barycentric Subdivision Carrier Property and Equivariant CW Skeleton Assembly

`PaperLib.Topology.CWComplex.EquivariantTriangulationLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CWComplex/EquivariantTriangulationLift.lean) · 3 public theorems · 8 definitions · 1,292 lines

This module proves the maximum-chain carrier property of the first barycentric subdivision homeomorphism, constructs the standard pair homeomorphism `(D^{k+1}, S^k) ≃ (Δ^{k+1}, ∂Δ^{k+1})`, and assembles lifted monotone-orbit-type simplices on the first barycentric subdivision of an orbit-stratified triangulation into a finite equivariant CW skeleton via pushouts in `TopCat`, unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Topology.stdClosedBallHomeomorphStdSimplex`: pair homeomorphism from the unit closed Euclidean `(k + 1)`-ball `TopologicalSpace.EquivariantCW.StdClosedBall k` onto the standard `(k + 1)`-simplex `Convexity.StdSimplex ℝ (Fin (k + 2))`.

**Main results**

- `PaperLib.Topology.support_barycentricSubdivisionRealizationHomeomorph`: the support of the image of a point under the barycentric subdivision homeomorphism equals the maximum face of its support chain.
- `PaperLib.Topology.stdClosedBallHomeomorphStdSimplex_mem_boundary_iff`: boundary characterization matching `‖u‖ = 1` on `D^{k+1}` with the vanishing of at least one barycentric coordinate on `Δ^{k+1}`.
- `PaperLib.Topology.exists_equivariantFiniteCWSkeleton_of_orbit_triangulation`: every compact smooth `G`-manifold whose orbit space admits a finite triangulation with subcomplex orbit-type strata admits a finite `G`-CW skeleton of some finite dimension `d`.

**Sources**: [Illman 1983](https://doi.org/10.1007/bf01456063), *The equivariant triangulation theorem for actions of compact Lie groups*; [Schwede 2018](https://doi.org/10.1017/9781108349161), *Global Homotopy Theory*; [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*


### One-Dimensional CW Geometric Realization of Multigraphs

`PaperLib.Topology.CWComplex.GraphRealization.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CWComplex/GraphRealization/Basic.lean) · 76 public theorems · 27 definitions · 1,214 lines

This module constructs the canonical topological `1`-dimensional classical CW geometric realization `PaperLib.Graph.Realization G` (`|G|`) of an arbitrary Mathlib multigraph `G : Graph V E` (retaining both loops and parallel edges as distinct `1`-cells), establishes its universal pushout property and cell-by-cell eliminators, identifies its `0`-cells, `1`-cells, cell frontiers, and `1`-skeleton with the combinatorics of `G`, and proves the connectivity equivalence, cellular finiteness and compactness characterizations, and the Euler characteristic formula `χ(|G|) = |V(G)| - |E(G)|`.

**Main definitions**

- `PaperLib.Graph.Vert`, `PaperLib.Graph.edgeSrc`, `PaperLib.Graph.edgeTgt`: discrete universe-lifted vertex carrier and canonical source/target endpoints of each multigraph edge.
- `PaperLib.Graph.Realization`, `PaperLib.Graph.instTopologicalSpaceRealization`, `PaperLib.Graph.instT2SpaceRealization`, `PaperLib.Graph.instCWComplexRealization`: topological `1`-dimensional CW geometric realization `|G|`.
- `PaperLib.Graph.vertexIncl`, `PaperLib.Graph.edgeCharMap`, `PaperLib.Graph.edgePath`, `PaperLib.Graph.Realization.lift`, `PaperLib.Graph.Realization.liftUnitInterval`, `PaperLib.Graph.Realization.homeomorphOfLift`, `PaperLib.Graph.Realization.homeomorphOfLiftUnitInterval`: vertex inclusion, edge characteristic and unit-interval maps, universal continuous eliminators, and compact-to-Hausdorff homeomorphism upgrades.
- `PaperLib.Graph.realizationCellZeroEquiv`, `PaperLib.Graph.realizationCellOneEquiv`, `PaperLib.Graph.oneSkeletonSimpleGraphIso`, `PaperLib.Graph.realizationConnectedComponentsEquiv`: cell-index bijections, `1`-skeleton graph isomorphism, and connected-component bijection.

**Main results**

- `PaperLib.Graph.isLink_edgeSrc_edgeTgt`, `PaperLib.Graph.Realization.hom_ext`: endpoint compatibility and uniqueness of continuous maps out of `PaperLib.Graph.Realization G`.
- `PaperLib.Graph.isEmpty_realizationCell_of_two_le`, `PaperLib.Graph.cellFrontier_one_eq_of_isLink`, `PaperLib.Graph.oneSkeletonGraph_realization_isLink_iff`: vanishing of higher cells, cell frontier formulas, and `1`-skeleton link equivalence.
- `PaperLib.Graph.isConnected_realization_univ_iff`, `PaperLib.Graph.connectedSpace_realization_iff`, `PaperLib.Graph.pathConnectedSpace_realization_iff`: topological-combinatorial connectivity equivalences.
- `PaperLib.Graph.instFiniteRealization`, `PaperLib.Graph.instCompactSpaceRealization`, `PaperLib.Graph.instFiniteCWTypeRealization`, `PaperLib.Graph.eulerChar_realization`, `PaperLib.Graph.bouquet_unit_vs_banana_bool`: cellular finiteness, compactness, `FiniteCWType`, Euler characteristic `|V(G)| - |E(G)|`, and separating bouquet and segment benchmarks.

**Literature-linked results**

- *theorem, close match* — Canonical 1-dimensional CW geometric realization |G| of a multigraph retaining loops and parallel edges, universal pushout lifts, and cellular equivalences. (31 declarations; Whitehead 1949)
- *theorem, close match* — Identification of 0-cells, 1-cells, frontiers, 1-skeleton, connected components, cellular finiteness/compactness, and Euler characteristic χ(|G|) = |V(G)| - |E(G)|. (76 declarations; Whitehead 1949)

**Sources**: [Whitehead 1949](https://doi.org/10.1090/s0002-9904-1949-09175-9), *Combinatorial homotopy. I*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Lundell & Weingram 1969](https://doi.org/10.1007/978-1-4684-6254-8), *The Topology of CW Complexes*


### Cycle Multigraphs and Explicit Circle Homeomorphisms

`PaperLib.Topology.CWComplex.GraphRealization.Cycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CWComplex/GraphRealization/Cycle.lean) · 6 public theorems · 6 definitions · 367 lines

For every integer `k ≥ 2`, this module constructs the canonical `k`-cycle multigraph `PaperLib.Graph.cycleMultigraph k` on `ZMod k` (including the digon `k = 2` with two parallel edges joining `0` and `1`), establishes its vertex/edge cardinalities, looplessness, multigraph connectedness, and vanishing Euler characteristic `χ(|C_k|) = 0`, and constructs the explicit topological homeomorphisms `|C_k| ≃ₜ AddCircle (k : ℝ)` and `|C_k| ≃ₜ Circle`.

**Main definitions**

- `PaperLib.Graph.cycleMultigraph`: canonical `k`-cycle multigraph on `ZMod k`.
- `PaperLib.Graph.cycleRealizationHomeomorphAddCircle`, `PaperLib.Graph.cycleRealizationHomeomorphCircle`: explicit homeomorphisms `|C_k| ≃ₜ AddCircle (k : ℝ)` and `|C_k| ≃ₜ Circle` for `k ≥ 2`.

**Main results**

- `PaperLib.Graph.vertexSet_cycleMultigraph`, `PaperLib.Graph.edgeSet_cycleMultigraph`, `PaperLib.Graph.isLink_cycleMultigraph_iff`: vertex/edge sets and link characterization of `C_k`.
- `PaperLib.Graph.loopless_cycleMultigraph`, `PaperLib.Graph.connected_cycleMultigraph`, `PaperLib.Graph.eulerChar_cycleMultigraph_realization`: looplessness, connectedness, and vanishing Euler characteristic of `C_k` for `k ≥ 2`.

**Literature-linked results**

- *theorem, close match* — Canonical k-cycle multigraph C_k on ZMod k (k ≥ 2) and explicit topological homeomorphisms |C_k| ≃ₜ AddCircle k ≃ₜ Circle. (3 declarations; Whitehead 1949)
- *theorem, close match* — Vertex and edge cardinalities, looplessness, connectedness, and vanishing Euler characteristic χ(|C_k|) = 0 of cycle multigraph realizations. (6 declarations; Whitehead 1949)

**Sources**: [Whitehead 1949](https://doi.org/10.1090/s0002-9904-1949-09175-9), *Combinatorial homotopy. I*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Massey 1991](https://doi.org/10.1007/978-1-4939-9063-4), *A Basic Course in Algebraic Topology*


### Finite Indexed Products of CW Complexes and One-Dimensional Specializations

`PaperLib.Topology.CWComplex.GraphRealization.Product` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CWComplex/GraphRealization/Product.lean) · 46 public theorems · 16 definitions · 1,077 lines

Given a finite classical CW complex `(Set.univ : Set X)` and a natural number `n : ℕ`, this module constructs the finite classical CW structure on the `n`-fold Cartesian power `(Set.univ : Set (Fin n → X))`, identifies its `d`-cells with multi-degree cell tuples summing to `d`, and develops the complete cell and subcomplex theory specialized to one-dimensional CW complexes (`∀ m, 2 ≤ m → IsEmpty (cell (Set.univ : Set X) m)`):

1. **Closed-embedding finiteness and tuple splitting**: transfer of `RelCWComplex.FiniteDimensional`, `RelCWComplex.FiniteType`, and `RelCWComplex.Finite` across `IsClosedEmbedding.relCWComplex`, together with `PaperLib.Fin.consHomeomorph` splitting `(Fin (n + 1) → X)` as `X × (Fin n → X)`.
2. **Indexed finite product CW complex on `Fin n → X`**: recursive construction `cwComplexPiFin` and finiteness theorem `finite_cwComplexPiFin`, the multi-degree cell equivalence `cellPiFinEquiv` onto `PiCellIndex X n d`, coordinatewise characterizations of open cells, closed cells, and cell frontiers (`openCell_cellPiFinEquiv_symm`, `closedCell_cellPiFinEquiv_symm`, `cellFrontier_cellPiFinEquiv_symm`), and the multi-degree cell-counting formula `nat_card_cell_piFin`.
3. **One-dimensional CW complex specialization**: when `(Set.univ : Set X)` has no cells in dimensions `≥ 2`, every `d`-cell of `(Set.univ : Set (Fin n → X))` corresponds via `oneDimCellPiFinEquiv` to a tuple `σ : Fin n → cell _ 0 ⊕ cell _ 1` with exactly `d` `1`-cell coordinates, yielding coordinatewise open/closed cell characterizations, vanishing above dimension `n` (`isEmpty_cell_piFin_of_gt`), and the closed-form count `nat_card_cell_piFin_of_oneDim`.
4. **Upward-closed zero-cell support subcomplexes**: for any `Monotone` predicate `P` on subsets of `0`-cells of `X`, selecting all product cells whose `0`-cell support satisfies `P` forms a cellularly closed cell family (`isCellularClosed_zeroCellSupportCellFamily`), cutting out a finite CW subcomplex `zeroCellSupportSubcomplex` with underlying carrier `{x : Fin n → X | P {v | map 0 v ![] ∈ Set.range x}}`, closedness in `Fin n → X`, `TauCeti.FiniteCWType`, and explicit cell equivalence `cellZeroCellSupportSubcomplexEquiv`.
5. **Domain-authentic witnesses**: verification on the figure-eight graph (wedge of two circles) confirming exact cell counts `(1, 4, 4, 0)` on its square and a nonempty proper vertex-anchored subcomplex with `0` `2`-cells.

**Main definitions**

- `PaperLib.Fin.consHomeomorph`: product-topology homeomorphism `(X 0 × ∀ i : Fin n, X i.succ) ≃ₜ (∀ i : Fin (n + 1), X i)`.
- `PaperLib.Topology.CWComplex.PiCellIndex`, `PaperLib.Topology.CWComplex.cwComplexPiFin`, `PaperLib.Topology.CWComplex.cellPiFinEquiv`: multi-degree cell index type, recursive product CW structure on `(Set.univ : Set (Fin n → X))`, and canonical cell bijection.
- `PaperLib.Topology.CWComplex.oneDimPiCellIndexEquiv`, `PaperLib.Topology.CWComplex.oneDimCellPiFinEquiv`: `0`/`1`-cell tuple indexing equivalences for powers of `1`-dimensional CW complexes.
- `PaperLib.Topology.CWComplex.oneDimZeroCellSupport`, `PaperLib.Topology.CWComplex.zeroCellRange`, `PaperLib.Topology.CWComplex.zeroCellSupportCellFamily`, `PaperLib.Topology.CWComplex.zeroCellSupportSubcomplex`, `PaperLib.Topology.CWComplex.cellZeroCellSupportSubcomplexEquiv`: upward-closed `0`-cell support subcomplex construction and cell equivalence.

**Main results**

- `PaperLib.Topology.IsClosedEmbedding.finiteDimensional_relCWComplex`, `PaperLib.Topology.IsClosedEmbedding.finiteType_relCWComplex`, `PaperLib.Topology.IsClosedEmbedding.finite_relCWComplex`: transfer of CW finiteness properties along a closed embedding.
- `PaperLib.Topology.CWComplex.finite_cwComplexPiFin`, `PaperLib.Topology.CWComplex.openCell_cellPiFinEquiv_symm`, `PaperLib.Topology.CWComplex.closedCell_cellPiFinEquiv_symm`, `PaperLib.Topology.CWComplex.cellFrontier_cellPiFinEquiv_symm`, `PaperLib.Topology.CWComplex.nat_card_cell_piFin`: finiteness, geometric cell formulas, and multi-degree cell-count decomposition on `Fin n → X`.
- `PaperLib.Topology.CWComplex.openCell_oneDimCellPiFinEquiv_symm`, `PaperLib.Topology.CWComplex.closedCell_oneDimCellPiFinEquiv_symm`, `PaperLib.Topology.CWComplex.isEmpty_cell_piFin_of_gt`, `PaperLib.Topology.CWComplex.nat_card_cell_piFin_of_oneDim`: geometric cell formulas and binomial cell counts for powers of `1`-dimensional CW complexes.
- `PaperLib.Topology.CWComplex.isCellularClosed_zeroCellSupportCellFamily`, `PaperLib.Topology.CWComplex.coe_zeroCellSupportSubcomplex`, `PaperLib.Topology.CWComplex.isClosed_setOf_zeroCellRange`, `PaperLib.Topology.CWComplex.finite_zeroCellSupportSubcomplex`, `PaperLib.Topology.CWComplex.finiteCWType_subtype_of_monotone_zeroCellRange`: upward-closed `0`-cell support subcomplex criterion, closedness, and `TauCeti.FiniteCWType`.

**Literature-linked results**

- *theorem, close match* — Finite indexed Cartesian product CW complex structure on Fin n → X, multi-degree cell equivalences, 1-dimensional binary cell-tuple indexing, and zero-cell-support subcomplexes. (11 declarations; Whitehead 1949)
- *theorem, close match* — Preservation of CW finiteness under closed embeddings and finite products, open/closed product cell formulas, 1-dimensional k-cell combinatorics, and subcomplex dimension bounds. (46 declarations; Whitehead 1949)

**Sources**: [Whitehead 1949](https://doi.org/10.1090/s0002-9904-1949-09175-9), *Combinatorial homotopy. I*; [Lundell & Weingram 1969](https://doi.org/10.1007/978-1-4684-6254-8), *The Topology of CW Complexes*; [Fritsch & Piccinini 1990](https://doi.org/10.1017/cbo9780511983948), *Cellular Structures in Topology*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*


### Symmetric Multi-Factor Topological Join

`PaperLib.Topology.CWComplex.IndexedJoin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CWComplex/IndexedJoin.lean) · 94 public theorems · 58 definitions · 1,466 lines

Defines `IndexedTopJoin X` as the quotient of `Σ s : {s : Finset ι // s.Nonempty},` `StdSimplex ℝ s.1 × (∀ i : s.1, X i)` by weights `ι → [0, 1]` and positive-weight coords.

**Main declarations**

- `IndexedTopJoin` (`mk`, `ind`, `desc`, `weight`, `coordOption`, `coord`, `support`, `inl`), functoriality (`map`, `homotopyEquivCongr`), splitting, `subjoin`, and CW complex structure.

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [tom Dieck 2008](https://doi.org/10.4171/048), *Algebraic Topology*; [Fritsch & Piccinini 1990](https://doi.org/10.1017/cbo9780511983948), *Cellular Structures in Topology*; [Milnor 1956](https://doi.org/10.2307/1970012), *Construction of Universal Bundles, II*


### Point-Set Topology, Embeddings, and Functoriality for Topological Joins

`PaperLib.Topology.CWComplex.Join` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CWComplex/Join.lean) · 44 public theorems · 14 definitions · 1,185 lines

This module develops the point-set topology, canonical closed/open embeddings, functoriality, homotopy invariance, symmetry, and contractibility criteria for `TopJoin`.

**Main declarations**

- `TopJoin.height`, `TopJoin.compactSpace`, `TopJoin.instT2Space`, `TopJoin.instPathConnectedSpace`, `TopJoin.isPathConnected_univ`, `TopJoin.isClosedEmbedding_inl`, `TopJoin.isClosedEmbedding_inr`, `TopJoin.segMid`, `TopJoin.isOpenEmbedding_segMid`, `TopJoin.range_segMid`.
- `TopJoin.homeomorphEmptyRight`, `TopJoin.homeomorphEmptyLeft`, `TopJoin.map`, `TopJoin.map_injective`, `TopJoin.isClosedEmbedding_map`, `TopJoin.congrHomeomorph`, `TopJoin.homotopyCongr`, `TopJoin.homotopyEquivCongr`, `TopJoin.commHomeomorph`, `TopJoin.uliftHomeomorph`, `TopJoin.contractibleSpace_punit_right`, `TopJoin.contractibleSpace_punit_left`, `TopJoin.contractibleSpace_of_contractibleSpace_right`, `TopJoin.contractibleSpace_of_contractibleSpace_left`.

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [tom Dieck 2008](https://doi.org/10.4171/048), *Algebraic Topology*; [Brown 2006](https://openalex.org/W649591061), *Topology and Groupoids*; [Milnor 1956](https://doi.org/10.2307/1970012), *Construction of Universal Bundles, II*


### Finite CW Structures, Subjoins, Subcomplex Distributivity, and Endpoint HEP for `TopJoin`

`PaperLib.Topology.CWComplex.JoinCW` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CWComplex/JoinCW.lean) · 50 public theorems · 25 definitions · 1,405 lines

This module develops CW-complex subtype lifting, subjoin subspaces and homeomorphisms, the finite CW-complex structure on `TopJoin X Y` for finite Hausdorff CW complexes `X` and `Y`, subcomplex distributivity for `TopJoin.subjoinSubcomplex`, `TauCeti.FiniteCWType` closure under joins and iterated suspensions, and the homotopy extension property for endpoint singletons.

**Main declarations**

- `Topology.RelCWComplex.{nonempty_cell_zero, exists_mem_skeletonLT_one}`, `Topology.CWComplex.{univOfSubtype, finite_univOfSubtype, hasHomotopyExtensionProperty_zeroCell}`.
- `TauCeti.HasHomotopyExtensionProperty.{of_homeomorph_singleton, nullhomotopic_of_contractible}`.
- `TopJoin.{subjoin, isClosed_subjoin, subjoinHomeomorph}`: subjoins and homeomorphism API.
- `TopJoin.{JoinCell, cwComplexUniv, finite_cwComplexUniv, subjoinSubcomplex, subjoinSubcomplexHomeomorph}`: finite CW structure on `TopJoin X Y` and subcomplex distributivity.
- `TauCeti.FiniteCWType.{topJoin, unreducedSuspension, joinPow, iterSuspension}`.
- `TopJoin.{hasHomotopyExtensionProperty_inl, hasHomotopyExtensionProperty_inr}`, `TopJoin.nontrivial_cwComplex_circle_join_witness`.

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Fritsch & Piccinini 1990](https://doi.org/10.1017/cbo9780511983948), *Cellular Structures in Topology*; [Lundell & Weingram 1969](https://doi.org/10.1007/978-1-4684-6254-8), *The Topology of CW Complexes*


### Associativity, Suspensions, Join Powers, and Spheres for Topological Joins

`PaperLib.Topology.CWComplex.JoinSphere` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CWComplex/JoinSphere.lean) · 30 public theorems · 41 definitions · 1,225 lines

This module establishes the associativity homeomorphism `TopJoin (TopJoin X Y) Z ≃ₜ TopJoin X (TopJoin Y Z)` for core-compact (in particular, compact Hausdorff) endpoint spaces `X` and `Z`, identifies `TopJoin X (ULift Bool)` with the unreduced suspension `TauCeti.UnreducedSuspension X`, proves the sphere-join formula `S^{m-1} * S^{n-1} ≃ₜ S^{m+n-1}` (with `S^{-1} = ∅`) for Euclidean unit spheres, and develops iterated join powers `TopJoin.joinPow` (`X^{*0} = ∅`, `X^{*1} = X`) and iterated unreduced suspensions `TopJoin.iterSuspension` (`Σ^r X ≃ₜ X * S^{r-1}`).

**Main declarations**

- `TopJoin.assocForward`, `TopJoin.assocHomeomorph`: associativity homeomorphism `TopJoin (TopJoin X Y) Z ≃ₜ TopJoin X (TopJoin Y Z)` under `[CoreCompactSpace X]` and `[CoreCompactSpace Z]`, with `@[simp, grind =]` endpoint and segment evaluations.
- `TopJoin.homeomorphUnreducedSuspension`, `TopJoin.homeomorphUnreducedSuspensionBool`: canonical homeomorphisms identifying `TopJoin X (ULift Bool)` and `TopJoin X Bool` with `TauCeti.UnreducedSuspension X`.
- `Metric.isEmpty_sphere_fin_zero`, `Metric.sphereZeroHomeomorphBool`, `Metric.sphereJoinHomeomorph`: emptiness of `S(ℝ⁰)`, identification `S(ℝ¹) ≃ₜ Bool`, and the join homeomorphism `S(ℝᵐ) * S(ℝⁿ) ≃ₜ S(ℝᵐ⁺ⁿ)` for all `m, n : ℕ`.
- `TopJoin.joinPow`, `TopJoin.joinPowSuccHomeomorph`, `TopJoin.joinPowAddHomeomorph`, `TopJoin.joinPowHomeomorphCongr`, `TopJoin.joinPowHomotopyCongr`, `TopJoin.joinPowSphereHomeomorph`: iterated join powers (`joinPow X 0 = PEmpty`, `joinPow X 1 = X`), additivity, homotopy congruence, and sphere power identification.
- `TopJoin.iterSuspension`, `TopJoin.iterSuspensionAddHomeomorph`, `TopJoin.iterSuspensionHomeomorphCongr`, `TopJoin.iterSuspensionHomotopyCongr`, `TopJoin.iterSuspensionHomeomorphJoinSphereULift`, `TopJoin.iterSuspensionHomeomorphJoinSphere`, `TopJoin.iterSuspensionSphereHomeomorph`, `TopJoin.iterSuspensionJoinLeftHomeomorph`, `TopJoin.iterSuspensionJoinRightHomeomorph`: iterated unreduced suspensions, sphere identification `Σ^r X ≃ₜ X * S^{r-1}`, join commutation, and a `[Nontrivial]` witness `S¹ * S¹ ≃ₜ S³ ≃ₜ Σ² S¹`.

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Brown 2006](https://openalex.org/W649591061), *Topology and Groupoids*; [tom Dieck 2008](https://doi.org/10.4171/048), *Algebraic Topology*


### Local connectivity, covering lifts, and extension for relative CW complexes

`PaperLib.Topology.CWComplex.LocalConnectivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CWComplex/LocalConnectivity.lean) · 12 public theorems · 11 definitions · 1,166 lines

This file establishes three foundational groups of results for arbitrary-dimensional Hausdorff relative CW complexes `(C, D)` in a topological space `X`:

1. **Local path-connectedness and semilocal simple connectivity** (Hatcher, Proposition A.4):
- `PaperLib.Topology.RelCWComplex.locallyPathConnectedSpace_of_base`: if the base `D` is locally path-connected, then so is `C`, via the quotient presentation of `C` as a quotient of `D` disjoint union with the closed unit balls.
- `PaperLib.Topology.RelCWComplex.semilocallySimplyConnectedSpace_of_base`: if the base `D` is semilocally simply connected, then so is `C`, with no dimension or local-finiteness assumption. Around each point `x ∈ C`, an open neighbourhood `U = ⋃ m, U_{k + m}` is built inductively across all skeleta using radial outer-shell collars compatible with `TauCeti.skeletonNeighborhoodHomotopy`; compact support of loops pulls any loop in `U` into a finite stage `U_{k + N}`, and finitely many radial pushes deform it into the initial stage `U_k` where it is null-homotopic in `C`.
- Corollaries for absolute CW complexes (`PaperLib.Topology.CWComplex.locallyPathConnectedSpace`, `PaperLib.Topology.CWComplex.semilocallySimplyConnectedSpace`) and ambient spaces carrying a relative CW structure over a CW base (`PaperLib.Topology.RelCWComplex.locallyPathConnectedSpace_univ_of_cwComplex_base`, `PaperLib.Topology.RelCWComplex.semilocallySimplyConnectedSpace_univ_of_cwComplex_base`).
2. **Lifting a relative CW structure along a covering map**:
- `PaperLib.Topology.RelCWComplex.relCWComplexPreimage`: for a covering map `p : E → B` over a Hausdorff space `B` and a relative CW complex `(C, D)` in `B`, `(p ⁻¹' C, p ⁻¹' D)` carries a lifted relative CW structure whose `n`-cells are pairs of an `n`-cell of `C` and a point of `E` over its centre (`PaperLib.Topology.RelCWComplex.cellPreimageEquiv`).
3. **Relative Whitehead, extension, contractibility, and pair-homotopy lemmas**:
- `PaperLib.Topology.RelCWComplex.exists_homotopyEquiv_subtypeVal_of_isWeakHomotopyEquivalence`: if the inclusion `B ↪ X` of the base of a relative CW complex `(univ, B)` is a weak homotopy equivalence, then it is the forward map of a homotopy equivalence `B ≃ₕ X`.
- `PaperLib.Topology.RelCWComplex.exists_extension_of_subsingleton_homotopyGroup`: every continuous map `D → Y` into a path-connected space `Y` with trivial positive homotopy groups extends over `C`.
- `RelCWComplex.contractibleSpace_of_cwComplex_base_of_subsingleton_homotopyGroup` (in `PaperLib.Topology`): a weakly contractible space `X` carrying a relative CW structure over a CW base `B` is contractible.
- `PaperLib.Topology.RelCWComplex.exists_pairHomotopy_of_contractible`: a homotopy on the base `B` between two maps of pairs `(X, B) → (Y, A)` into a contractible target `Y` extends to a homotopy of maps of pairs on all of `X`.

**Public declarations** (extracted from source; the module docstring lists none)

`locallyPathConnectedSpace_of_base`, `semilocallySimplyConnectedSpace_of_base`, `locallyPathConnectedSpace`, `semilocallySimplyConnectedSpace`, `locallyPathConnectedSpace_univ_of_cwComplex_base`, `semilocallySimplyConnectedSpace_univ_of_cwComplex_base`, `relCWComplexPreimage`, `cellPreimageEquiv`, `map_cellPreimageEquiv_symm_zero`, `apply_map_cellPreimageEquiv_symm`, `exists_homotopyEquiv_subtypeVal_of_isWeakHomotopyEquivalence`, `exists_extension_of_subsingleton_homotopyGroup`, `contractibleSpace_of_cwComplex_base_of_subsingleton_homotopyGroup`, `exists_pairHomotopy_of_contractible`

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Fritsch & Piccinini 1990](https://doi.org/10.1017/cbo9780511983948), *Cellular Structures in Topology*; [Lundell & Weingram 1969](https://doi.org/10.1007/978-1-4684-6254-8), *The Topology of CW Complexes*; [Whitehead 1949](https://doi.org/10.1090/s0002-9904-1949-09175-9), *Combinatorial homotopy. I*


### Local Finiteness, Countability, Paracompactness, and Metrizability of CW Complexes

`PaperLib.Topology.CWComplex.LocalFiniteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CWComplex/LocalFiniteness.lean) · 35 public theorems · 2 definitions · 1,011 lines

This module establishes the theory of locally finite and countable CW complexes, the Poincaré–Volterra countability theorem, paracompactness, and the full equivalence classes of metrizability and second-countability on Hausdorff CW complexes. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Topology.RelCWComplex.IsLocallyFinite`, `PaperLib.Topology.CWComplex.IsLocallyFinite`, `PaperLib.Topology.RelCWComplex.IsCountable`, `PaperLib.Topology.CWComplex.IsCountable`: locally finite and countable CW complex typeclasses with `iff` characterizations and subcomplex/finite instances.

**Main results**

- `PaperLib.Topology.CWComplex.isLocallyFinite_iff_locallyFinite_openCell`, `PaperLib.Topology.CWComplex.isLocallyFinite_iff_finite_inter_closedCell`, `PaperLib.Topology.CWComplex.isLocallyFinite_criteria_tfae`, `PaperLib.Topology.CWComplex.isClosed_biUnion_closedCell_of_isLocallyFinite`, `PaperLib.Topology.CWComplex.isClosed_iUnion_closedCell_of_isLocallyFinite`: equivalent formulations of local finiteness and closedness of arbitrary unions of closed cells.
- `PaperLib.Topology.CWComplex.sigmaCompactSpace_of_isCountable`, `PaperLib.Topology.CWComplex.lindelofSpace_of_isCountable`, `PaperLib.Topology.CWComplex.separableSpace_of_isCountable`, `PaperLib.Topology.CWComplex.paracompactSpace_of_isCountable`: topological consequences of cellular countability.
- `PaperLib.Topology.CWComplex.isCountable_of_isLocallyFinite_of_isPreconnected`, `PaperLib.Topology.CWComplex.isCountable_of_isLocallyFinite_of_isConnected`: Poincaré–Volterra countability theorem for locally finite preconnected/connected CW complexes.
- `PaperLib.Topology.CWComplex.paracompactSpace_of_isLocallyFinite`, `PaperLib.Topology.CWComplex.paracompactSpace_univ_of_isLocallyFinite`: paracompactness of arbitrary locally finite Hausdorff CW complexes.
- `PaperLib.Topology.CWComplex.isLocallyFinite_metrizableSpace_tfae`, `PaperLib.Topology.CWComplex.isLocallyFinite_iff_locallyCompactSpace`, `PaperLib.Topology.CWComplex.isLocallyFinite_iff_metrizableSpace`, `PaperLib.Topology.CWComplex.isLocallyFinite_iff_firstCountableTopology`: six-way equivalence of local finiteness, local compactness, metrizability, and first-countability.
- `PaperLib.Topology.CWComplex.isCountable_of_lindelofSpace`, `PaperLib.Topology.CWComplex.secondCountableTopology_tfae`, `PaperLib.Topology.CWComplex.secondCountableTopology_iff_isLocallyFinite_and_isCountable`: countability of Lindelöf CW complexes and four-way characterization of second-countability.
- `PaperLib.Topology.CWComplex.wedgeSum_circle_nat_countable_not_isLocallyFinite`, `PaperLib.Topology.CWComplex.int_univ_isLocallyFinite_secondCountable_not_compact`, `PaperLib.Topology.CWComplex.real_discrete_isLocallyFinite_not_isCountable`: sharp `[Nontrivial]` separating counterexamples.

**Sources**: [Fritsch & Piccinini 1990](https://doi.org/10.1017/cbo9780511983948), *Cellular Structures in Topology*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; Engelking 1989, *General Topology*


### CW Structure, Separation, Compact Stage Factorization, and Base Rays of Double Mapping Telescopes

`PaperLib.Topology.CWComplex.MappingTelescope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CWComplex/MappingTelescope.lean) · 23 public theorems · 29 definitions · 1,466 lines

Given topological spaces `X : ℤ → Type u` and continuous maps `f : ∀ k : ℤ, C(X k, X (k + 1))`, this module develops the point-set, homotopy, and CW geometry of `TauCeti.DoubleMappingTelescope f`:

1. **Height map, closed stage embeddings, Hausdorffness, and path-connectedness**: `(k, t) ↦ k + t` descends to `doubleTelescopeHeight f : C(DoubleMappingTelescope f, ℝ)`. Local retractions on the open bands `doubleTelescopeHeight f ⁻¹' Ioo (k - 1) (k + 1)` show that each `doubleTelescopeIncl f k` is a closed embedding onto `doubleTelescopeHeight f ⁻¹' {k}`, homotopic to `(doubleTelescopeIncl f (k + 1)).comp (f k)`, and transfer `T2Space` and `PathConnectedSpace`.
2. **Compact-image stage factorization**: Any `h : C(L, DoubleMappingTelescope f)` from compact `L` is homotopic to `(doubleTelescopeIncl f N).comp g` for some `N ≥ n₀` and `g : C(L, X N)`.
3. **Coherent base rays**: Coherent basepoints `f k (x₀ k) = x₀ (k + 1)` yield a section `doubleTelescopeRay f x₀ hx₀` of `doubleTelescopeHeight f`, `ℝ ≃ₜ range (doubleTelescopeRay f x₀ hx₀)`, and contractibility.
4. **Classical CW complex structure and cellular dimension bounds**: For Hausdorff CW stages and cellular `f k`, `cwComplexDoubleMappingTelescope f hf` equips the telescope with slice and prism cells via `(Fin (d + 1) → ℝ) ≃ᵢ (Fin d → ℝ) × (Fin 1 → ℝ)`, proving `cellDim ≤ (⨆ k, cellDim (X k)) + 1` and sharpness at dimension `2` on `Circle`.

**Main declarations**

- `doubleTelescopeHeight`, `doubleTelescopeIncl`, `doubleTelescopeIncl_homotopic_succ_comp`, `range_doubleTelescopeIncl`, `isClosedEmbedding_doubleTelescopeIncl`, `instT2SpaceDoubleMappingTelescope`, `instPathConnectedSpaceDoubleMappingTelescope`.
- `exists_homotopic_doubleTelescopeIncl_comp_of_le`, `exists_homotopic_doubleTelescopeIncl_comp`, `doubleTelescopeRay`, `doubleTelescopeRayHomeomorph`, `isClosed_range_doubleTelescopeRay`, `contractibleSpace_range_doubleTelescopeRay`.
- `cwComplexDoubleMappingTelescope`, `cellDoubleMappingTelescopeZeroEquiv`, `cellDoubleMappingTelescopeSuccEquiv`, `cwType_doubleMappingTelescope`, `isEmpty_cell_doubleMappingTelescope_zero`, `isEmpty_cell_doubleMappingTelescope`, `cellDim_doubleMappingTelescope_le_iSup_add_one`, `cellDim_doubleMappingTelescope_le`, `finiteDimensional_doubleMappingTelescope`, `cwComplexCircle`, `cellDim_circle`, `doubleMappingTelescope_circle_id_witness`.

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [tom Dieck 2008](https://doi.org/10.4171/048), *Algebraic Topology*; [Milnor 1956](https://doi.org/10.2307/1970012), *Construction of Universal Bundles, II*


### Cell Adjacency, Combinatorial Stars, $k$-Neighborhoods, and Discrete Gradient Fields

`PaperLib.Topology.CWComplex.Neighborhood` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CWComplex/Neighborhood.lean) · 93 public theorems · 29 definitions · 1,482 lines

Combinatorial neighborhood and discrete Morse theory on Hausdorff CW complexes:

1. **Cell Adjacency (`FacePoset.Adjacent`)** and common-face / `0`-cell characterizations under `HasCellClosureProperty C` (`FacePoset.exists_dim_zero_le`, `FacePoset.adjacent_iff_exists_dim_zero_le`).
2. **Combinatorial Stars, Iterated `k`-Neighborhoods, `k`-Borders, and Intrinsic Locality**: `Subcomplex.MemCell`, `FacePoset.star`, `Subcomplex.star`, `Subcomplex.nbhd`, `FacePoset.nbhd`, `Subcomplex.kBorder`, `Subcomplex.mapSubcomplex`, `Subcomplex.intrinsicNbhd`, zig-zag chains, two-patch separation (`Subcomplex.memCell_nbhd_one_of_notMem_nbhd`), and intrinsic locality (`Subcomplex.intrinsicNbhd_eq_of_notMem_nbhd`, `Subcomplex.intrinsicNbhd_inter_eq_of_mem_inter`).
3. **Discrete Vector Fields, Discrete Morse Functions, and Forman's Acyclicity Theorem**: `CellPair`, `DiscreteVectorField`, `DiscreteMorseFunction`, `DiscreteMorseFunction.vectorField`, `DiscreteMorseFunction.criticalCells`, `IsDiscreteGradientField`, `DiscreteVectorField.VPath`, `DiscreteVectorField.IsAcyclic`, and `DiscreteVectorField.isDiscreteGradientField_iff_isAcyclic`.
4. **Domain-Authentic `[Nontrivial]` Witnesses** on `[0, 1]` and `S¹`.

**Public declarations** (extracted from source; the module docstring lists none)

`Adjacent`, `adjacent_def`, `adjacent_self`, `Adjacent.symm`, `adjacent_comm`, `Adjacent.mono_left`, `Adjacent.mono_right`, `adjacent_of_le`, `adjacent_iff_exists_le`, `exists_dim_zero_le`, `adjacent_iff_exists_dim_zero_le`, `MemCell`, `memCell_def`, `MemCell.mono`, `le_iff_memCell`, `memCell_sup`, `memCell_inf`, `not_memCell_bot`, `memCell_iSup`, `memCell_top`, `toSubcomplexFace`, `facePosetEmbedding_toSubcomplexFace`, `toSubcomplexFace_facePosetEmbedding`, `memCell_iff_openCell_subset`, `memCell_iff_closedCell_subset`, `MemCell.of_le`, `mapSubcomplex`, `coe_mapSubcomplex`, `mapSubcomplex_I`, `mapSubcomplex_le_self`, `memCell_mapSubcomplex_iff`, `CWComplex.closedCellSubcomplex_memCell_iff`, `star`, `star_def`, `memCell_star_iff`, `memCell_star_iff_exists_le`, `self_memCell_star`, `star`, `nbhd`, `nbhd_zero` …

**Sources**: [Fritsch & Piccinini 1990](https://doi.org/10.1017/cbo9780511983948), *Cellular Structures in Topology*; [Lundell & Weingram 1969](https://doi.org/10.1007/978-1-4684-6254-8), *The Topology of CW Complexes*; [Forman 1998](https://doi.org/10.1006/aima.1997.1650), *Morse Theory for Cell Complexes*


### Classification, Free Fundamental Group, and Asphericity of One-Dimensional CW Complexes

`PaperLib.Topology.CWComplex.OneDimensional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CWComplex/OneDimensional.lean) · 18 public theorems · 15 definitions · 1,291 lines

This module proves the homotopy classification of connected Hausdorff CW complexes of cellular dimension at most `1`: every such complex in any universe `Type u` is homotopy equivalent to a wedge of circles `TauCeti.WedgeSum (fun _ : S ↦ (1 : Circle))`, and consequently is aspherical (`TauCeti.IsAspherical`) with free fundamental group (`IsFreeGroup`).

**Main declarations**

- `Topology.CWComplex.cellDim_le_one_iff_forall_isEmpty_cell`: characterization of `cellDim C ≤ (1 : ℕ∞)` by emptiness of `cell C n` for all `n ≥ 2`.
- `Topology.CWComplex.contractibleSpace_of_isTree_oneSkeletonGraph`: contractibility of Hausdorff `1`-dimensional CW complexes with simple tree `1`-skeleton.
- `Topology.CWComplex.exists_spanningTreeSubcomplex`: existence of a contractible spanning-tree `1`-subcomplex in any connected Hausdorff CW complex.
- `Topology.CWComplex.homeomorphWedgeCirclesOfUniqueZeroCell`: canonical homeomorphism from a single-vertex `1`-dimensional Hausdorff CW complex to a wedge of circles.
- `Topology.CWComplex.exists_homotopyEquiv_wedgeCircles_of_cellDim_le_one`, `Topology.CWComplex.exists_homotopyEquiv_wedgeCircles_of_cellDim_univ_le_one`: homotopy equivalence of any connected Hausdorff CW complex of dimension `≤ 1` with a wedge of circles.
- `Topology.CWComplex.isFreeGroup_fundamentalGroup_of_cellDim_le_one`, `Topology.CWComplex.isFreeGroup_fundamentalGroup_subspace_of_cellDim_le_one`: freeness of the fundamental group of a path-connected `1`-dimensional Hausdorff CW complex.
- `Topology.CWComplex.isAspherical_wedgeCircles`, `Topology.CWComplex.isEilenbergMacLaneSpaceOne_wedgeCircles`, `Topology.CWComplex.isAspherical_of_cellDim_le_one`, `Topology.CWComplex.isAspherical_subspace_of_cellDim_le_one`, `Topology.CWComplex.exists_isEilenbergMacLaneSpaceOne_freeGroup_of_cellDim_le_one`: universe-polymorphic asphericity and `K(F, 1)` classification of `1`-dimensional CW complexes.
- `Topology.CWComplex.wedgeCircles_fin_two_onedim_witness`, `Topology.CWComplex.sphere_two_cellDim_two_not_isAspherical`: positive non-abelian `1`-dimensional witness and `2`-dimensional sharpness counterexample (`S²`).

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Geoghegan 2008](https://doi.org/10.1007/978-0-387-74614-2), *Topological Methods in Group Theory*


### Finite One-Reduction and Cell-by-Cell Mapping Cone Induction

`PaperLib.Topology.CWComplex.OneReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CWComplex/OneReduction.lean) · 6 public theorems · 2 definitions · 900 lines

This module proves Geoghegan's one-dimensional cell trading lemma, the finite one-reduction theorem for finite simply connected CW complexes (and simply connected spaces of finite CW type), and the resulting cell-by-cell mapping cone decomposition and induction principle.

**Main declarations**

- `Topology.CWComplex.exists_finite_cwComplex_unique_zeroCell_isEmpty_oneCell`: every finite simply connected Hausdorff CW complex is homotopy equivalent to a finite Hausdorff CW complex with a single `0`-cell and no `1`-cells.
- `TauCeti.FiniteCWType.exists_cwComplex_unique_zeroCell_isEmpty_oneCell`: corresponding reduction for any simply connected space of `TauCeti.FiniteCWType`.
- `Topology.CWComplex.cellAttachingMap`, `Topology.CWComplex.mappingConeHomeomorphUnionClosedCell`: attaching a single `(m + 1)`-cell to a compact subcomplex is homeomorphic to `TauCeti.MappingCone` of the attaching map out of `Metric.sphere (0 : Fin (m + 1) → ℝ) 1`.
- `Topology.CWComplex.induction_of_unique_zeroCell_isEmpty_oneCell`: homotopy-invariant induction principle for finite Hausdorff CW complexes with one `0`-cell and no `1`-cells via iterated mapping cones of maps out of positive-dimensional spheres.
- `TauCeti.FiniteCWType.induction_of_simplyConnectedSpace`: homotopy-invariant induction principle for simply connected spaces of finite CW type.

**Sources**: [Geoghegan 2008](https://doi.org/10.1007/978-0-387-74614-2), *Topological Methods in Group Theory*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Wall 1965](https://doi.org/10.2307/1970382), *Finiteness Conditions for CW-Complexes*


### Paracompactness of Hausdorff CW Complexes

`PaperLib.Topology.CWComplex.Paracompact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CWComplex/Paracompact.lean) · 4 public theorems · 4 definitions · 905 lines

Every CW complex in a Hausdorff space is normal and paracompact (Miyazaki's theorem), proved unconditionally without countability or local finiteness assumptions via $\sigma$-locally finite open refinements constructed by radial collar extension across the skeletal filtration.

**Main declarations**

- `Topology.CWComplex.normalSpace_of_cwComplex`: every classical CW complex in a Hausdorff space is normal.
- `Topology.CWComplex.normalSpace_univ`: every Hausdorff space with a classical CW structure on `Set.univ` is normal.
- `Topology.CWComplex.paracompactSpace_of_cwComplex`: every classical CW complex in a Hausdorff space is paracompact (Miyazaki's theorem).
- `Topology.CWComplex.paracompactSpace_univ`: every Hausdorff space with a classical CW structure on `Set.univ` is paracompact.

**Sources**: [Fritsch & Piccinini 1990](https://doi.org/10.1017/cbo9780511983948), *Cellular Structures in Topology*; [Lundell & Weingram 1969](https://doi.org/10.1007/978-1-4684-6254-8), *The Topology of CW Complexes*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Miyazaki 1952](https://doi.org/10.2748/tmj/1178245380), *The paracompactness of CW-complexes*


### Regular CW Complexes, Face Posets, Cell-Closure Decomposition, and Radial Coning

`PaperLib.Topology.CWComplex.RegularCW` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CWComplex/RegularCW.lean) · 76 public theorems · 33 definitions · 1,467 lines

Theory of regular CW complexes, cell-closure (face) posets, the cell-closure property, and radial coning / ball-from-sphere gluing on Mathlib's `Topology.RelCWComplex` and `Topology.CWComplex`:

1. **Regularity (`RelCWComplex.IsRegular`, `CWComplex.IsRegular`)**: Characteristic maps restrict to topological embeddings on `closedBall (0 : Fin n → ℝ) 1`. Includes `disjoint_openCell_cellFrontier`, four-way Hausdorff TFAE (`isRegular_tfae`), sup-norm and Euclidean characteristic/frontier homeomorphisms, and stability under subcomplexes, closed embeddings, and discrete CW complexes.
2. **Face Poset (`RelCWComplex.FacePoset`)**: Unconditional `PartialOrder` ordered by closed-cell inclusion, strict dimension grading, well-foundedness, injective `closedCell`, finite principal ideals `finite_Iic`, Hausdorff open-cell/frontier characterizations, and downward-closed subcomplex embeddings.
3. **Cell-Closure Property & Lundell–Weingram Theorem (`HasCellClosureProperty`)**: Four-way Hausdorff TFAE (`CWComplex.hasCellClosureProperty_tfae`) and a direct proof under standard Lean axioms via invariance of domain and dimension (`CWComplex.IsRegular.instHasCellClosureProperty`).
4. **Radial Coning & Ball-from-Sphere Gluing**: `radialConeHomeomorphBetween`, `extendSphereHomeomorphToClosedBall`, `homeomorphClosedBallOfBijectiveOnBallAndSphere`, and `homeomorphClosedBallOfQuotientCone`.
5. **Domain-Authentic `[Nontrivial]` Witnesses**: Regular `[0, 1]` (`unitIntervalCWComplex`, `isRegular_unitInterval`), non-regular `S^{n+1}` (`hasCellClosureProperty_sphereCWComplex_not_isRegular`), and a finite 2-complex failing `HasCellClosureProperty` (`exists_nontrivial_not_hasCellClosureProperty`).

**Public declarations** (extracted from source; the module docstring lists none)

`IsRegular`, `isRegular_def`, `disjoint_openCell_cellFrontier`, `closedCell_diff_openCell`, `closedCell_diff_cellFrontier`, `injOn_map_closedBall`, `injOn_map_sphere`, `isEmbedding_restrict_map_sphere`, `injOn_map_closedBall_iff_injOn_sphere`, `isClosedEmbedding_restrict_map`, `isClosedEmbedding_restrict_map_sphere`, `isRegular_iff_injOn`, `isRegular_iff_injOn_sphere`, `isRegular_tfae`, `euclideanClosedBallHomeomorphClosedBall`, `euclideanBallHomeomorphBall`, `euclideanSphereHomeomorphSphere`, `coe_euclideanClosedBallHomeomorphClosedBall_apply`, `coe_euclideanBallHomeomorphBall_apply`, `coe_euclideanSphereHomeomorphSphere_apply`, `openCellHomeomorphEuclidean`, `coe_openCellHomeomorphEuclidean_apply`, `closedCellHomeomorph`, `coe_closedCellHomeomorph_apply`, `map_closedCellHomeomorph_symm`, `closedCellHomeomorph_symm_apply_map`, `closedCellHomeomorph_mem_openCell_iff`, `closedCellHomeomorph_mem_cellFrontier_iff`, `closedCellHomeomorph_eq_openCellHomeomorph`, `cellFrontierHomeomorph`, `coe_cellFrontierHomeomorph_apply`, `map_cellFrontierHomeomorph_symm`, `closedCellHomeomorph_eq_cellFrontierHomeomorph`, `closedCellHomeomorphEuclidean`, `coe_closedCellHomeomorphEuclidean_apply`, `closedCellHomeomorphEuclidean_mem_openCell_iff`, `closedCellHomeomorphEuclidean_mem_cellFrontier_iff`, `cellFrontierHomeomorphEuclidean`, `coe_cellFrontierHomeomorphEuclidean_apply`, `isRegular_of_isClosedEmbedding_iff` …

**Sources**: [Lundell & Weingram 1969](https://doi.org/10.1007/978-1-4684-6254-8), *The Topology of CW Complexes*; [Fritsch & Piccinini 1990](https://doi.org/10.1017/cbo9780511983948), *Cellular Structures in Topology*; [Björner 1984](https://doi.org/10.1016/s0195-6698(84)80012-8), *Posets, Regular CW Complexes and Bruhat Order*


### Perfect Normality, Complete Normality, and Cellular Tietze Extension for CW Complexes

`PaperLib.Topology.CWComplex.Separation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CWComplex/Separation.lean) · 29 public theorems · 2 definitions · 779 lines

This module establishes the separation and continuous extension properties of classical relative and absolute CW complexes in Hausdorff ambient spaces:

1. **Exact zero-set extension on metric spaces and closed Euclidean balls**: any continuous map $g \colon S \to [0, 1]$ on a closed subset $S$ of a pseudometric space $M$ whose zero set on $S$ equals $S \cap Z$ for a closed subset $Z \subseteq M$ extends to a continuous map $G \colon M \to [0, 1]$ with $G^{-1}(\{0\}) = Z$. Specializing to the boundary sphere $S^{n-1}$ inside the closed unit ball $\overline{B}^n$ yields the inductive step for Vedenissoff zero-set extensions across CW cells.
2. **Unconditional cellular Tietze extension**: for any relative CW complex $(C, D)$ in a Hausdorff space $X$ and any `TietzeExtension` target $Y$ (with no normality hypothesis on $D$ or $X$), every continuous map $D \to Y$, and more generally every continuous map $E \to Y$ on a subcomplex $E$ of $C$, extends continuously to $C$, preserving closed real intervals $[a, b]$.
3. **Relative normality**: if the base $D$ of a Hausdorff relative CW complex $(C, D)$ is normal, then $C$ is normal and $T_4$, with Urysohn separating maps extending cell by cell.
4. **Perfect ($T_6$) and complete ($T_5$) normality**: if $D$ is perfectly normal, then $C$ is perfectly normal and $T_6$. Consequently, every Hausdorff absolute CW complex $C$ (and every Hausdorff space $X$ carrying a CW structure on $\mathrm{univ}$) is unconditionally $T_6$ and $T_5$: every closed subset is a zero set and a $G_\delta$ set, every open subset is an $F_\sigma$ set, and every arbitrary subspace $S \subseteq C$ is $T_6$, $T_5$, and normal.
5. **Non-vacuity and non-tautology witnesses**: the countably infinite bouquet of circles `TauCeti.WedgeSum (fun _ : ℕ ↦ (1 : Circle))` is a nontrivial Hausdorff CW complex that is neither compact nor first-countable (hence non-metrizable and non-locally-finite), yet inherits $T_6$ and hereditary normality on its non-closed punctured subspace; conversely, `CofiniteTopology ℤ` is a nontrivial $T_1$ space that fails to be normal or $T_6$.

**Main declarations**

- `Topology.RelCWComplex.exists_zeroSet_extension_of_isClosed`: exact zero-set extension on a pseudometric space from a closed subset $S$ with prescribed closed zero set $Z$.
- `Topology.RelCWComplex.exists_closedBall_zeroSet_extension`: exact zero-set extension from `sphere (0 : Fin n → ℝ) 1` to `closedBall (0 : Fin n → ℝ) 1`.
- `Topology.RelCWComplex.exists_extension_base`, `Topology.RelCWComplex.exists_extension_base_Icc`: unconditional cellular Tietze extension from the base $D$ to $C$.
- `Topology.RelCWComplex.Subcomplex.exists_extension`, `Topology.CWComplex.Subcomplex.exists_extension`, `Topology.RelCWComplex.Subcomplex.exists_extension_Icc`, `Topology.CWComplex.Subcomplex.exists_extension_Icc`: unconditional cellular Tietze extension from any subcomplex $E$ to $C$.
- `Topology.RelCWComplex.exists_continuous_zero_one_of_isClosed`, `Topology.RelCWComplex.normalSpace`, `Topology.RelCWComplex.t4Space`: relative Urysohn separation and normality of $(C, D)$ over a normal base $D$.
- `Topology.RelCWComplex.exists_continuous_zeroSet_of_isClosed`, `Topology.RelCWComplex.perfectlyNormalSpace`, `Topology.RelCWComplex.isGδ_of_isClosed`, `Topology.RelCWComplex.exists_iUnion_isClosed_of_isOpen`, `Topology.RelCWComplex.t6Space_of_perfectlyNormalSpace`, `Topology.RelCWComplex.t6Space`: relative perfect normality and $T_6$ structure of $(C, D)$.
- `Topology.CWComplex.instPerfectlyNormalSpace`, `Topology.CWComplex.instT6Space`, `Topology.CWComplex.instPerfectlyNormalSpaceUniv`, `Topology.CWComplex.instT6SpaceUniv`: unconditional `PerfectlyNormalSpace` and `T6Space` instances for Hausdorff CW complexes.
- `Topology.CWComplex.exists_continuous_zeroSet_of_isClosed`, `Topology.CWComplex.isGδ_of_isClosed`, `Topology.CWComplex.exists_iUnion_isClosed_of_isOpen`, `Topology.CWComplex.t6Space_subtype`, `Topology.CWComplex.t5Space_subtype`, `Topology.CWComplex.normalSpace_subtype`: zero-set, $G_\delta$, $F_\sigma$, and hereditary subspace separation consequences for Hausdorff CW complexes.
- `Topology.CWComplex.nontrivial_wedgeSum_circle_nat`, `Topology.CWComplex.not_compactSpace_wedgeSum_circle_nat`, `Topology.CWComplex.not_firstCountableTopology_wedgeSum_circle_nat`, `Topology.CWComplex.not_metrizableSpace_wedgeSum_circle_nat`, `Topology.CWComplex.t6Space_wedgeSum_circle_nat`, `Topology.CWComplex.exists_punctured_nonClosed_t6Space_wedgeSum_circle_nat`, `Topology.CWComplex.not_normalSpace_cofiniteTopology_int`, `Topology.CWComplex.exists_nontrivial_t1Space_not_normalSpace`: positive and negative `[Nontrivial]` witnesses.

**Sources**: [Lundell & Weingram 1969](https://doi.org/10.1007/978-1-4684-6254-8), *The Topology of CW Complexes*; [Fritsch & Piccinini 1990](https://doi.org/10.1017/cbo9780511983948), *Cellular Structures in Topology*; Engelking 1989, *General Topology*; [Whitehead 1949](https://doi.org/10.1090/s0002-9904-1949-09175-9), *Combinatorial homotopy. I*


### Sequential Cell Attachments and Finite CW Complex Realization

`PaperLib.Topology.CWComplex.SequentialAttachment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CWComplex/SequentialAttachment.lean) · 70 public theorems · 23 definitions · 1,368 lines

This module develops finite sequential cell structures on Hausdorff spaces, identifies each intermediate skeleton $X^{(i)}$ with both the closed-ball adjunction space $D^{d_i} \cup_{\varphi_i} X^{(<i)}$ and the mapping cone $\mathrm{C}_{\varphi_i}$ of its attaching map $\varphi_i \colon S^{d_i - 1} \to X^{(<i)}$, bridges dimension-graded sequential cell structures to Mathlib's `Topology.CWComplex` and `TauCeti.FiniteCWType`, and exhibits a concrete two-vertex, one-edge sequential cell structure on the closed unit interval $[0, 1]$.

**Main declarations**

- `Topology.CWComplex.SequentialCellStructure`: finite ordered sequence of continuous characteristic maps $D^{d_i} \to X$ ($0 \le i \le N$) whose open cells partition $X$, restrict to topological embeddings on open balls, and attach each cell boundary into strictly earlier open cells.
- `Topology.CWComplex.SequentialCellStructure.openCell`, `closedCell`, `cellFrontier`, `skeleton`, `prevSkeleton`: open cells, closed cells, cell frontiers, skeletons $X^{(k)}$, and previous skeletons $X^{(<i)}$, with compact/closed skeleton theorems and closed-cell unions.
- `Topology.CWComplex.SequentialCellStructure.attachingMap` and `attachLiftMap`: attaching map $\varphi_i \colon S^{d_i - 1} \to X^{(<i)}$ and canonical continuous bijection $D^{d_i} \cup_{\varphi_i} X^{(<i)} \to X^{(i)}$.
- `Topology.CWComplex.SequentialCellStructure.skeletonHomeomorphClosedBallAdjunction`: canonical homeomorphism $X^{(i)} \simeqₜ D^{d_i} \cup_{\varphi_i} X^{(<i)}$ with explicit forward and inverse evaluation lemmas.
- `Topology.CWComplex.SequentialCellStructure.skeletonHomeomorphMappingCone`: canonical homeomorphism $X^{(i)} \simeqₜ \mathrm{C}_{\varphi_i}$ with explicit evaluation lemmas on the cone apex, cylinder, and base.
- `Topology.CWComplex.SequentialCellStructure.HasLowerDimFrontier`, `toCWComplex`, `finite_toCWComplex`, `finiteCWType`: realization of dimension-graded sequential cell structures as finite CW complexes and finite CW types.
- `Topology.CWComplex.unitIntervalSequentialCellStructure`: nontrivial sequential cell structure on `unitInterval` with two $0$-cells and one $1$-cell.

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Lundell & Weingram 1969](https://doi.org/10.1007/978-1-4684-6254-8), *The Topology of CW Complexes*; [Fritsch & Piccinini 1990](https://doi.org/10.1017/cbo9780511983948), *Cellular Structures in Topology*


### Monotone-Orbit-Type Simplex Lifting for Compact Lie Group Actions

`PaperLib.Topology.CWComplex.SimplexOrbitLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CWComplex/SimplexOrbitLift.lean) · 5 public theorems · 11 definitions · 1,474 lines

This module proves the monotone-orbit-type simplex lifting theorem for smooth actions of compact finite-dimensional real Lie groups on compact boundaryless smooth manifolds: any continuous map from the standard `k`-simplex `Convexity.StdSimplex ℝ (Fin (k + 1))` into the orbit space `M / G` whose orbit type depends only on the maximum positive barycentric coordinate index and is antitone (with respect to subconjugacy) in that index admits a continuous section `s : Δ^k → M` whose stabilizers form a descending chain of closed subgroups `H 0 ≥ H 1 ≥ ... ≥ H k` determined identically by the maximum support index, unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Topology.maxSupportIndex`: the largest index `i : Fin (k + 1)` where a point of the standard `k`-simplex `Convexity.StdSimplex ℝ (Fin (k + 1))` has strictly positive coordinate.

**Main results**

- `PaperLib.Topology.exists_monotone_simplex_lift`: monotone-orbit-type simplex lifting theorem for smooth compact Lie group actions on compact boundaryless smooth manifolds.

**Sources**: [Illman 1983](https://doi.org/10.1007/bf01456063), *The equivariant triangulation theorem for actions of compact Lie groups*; [Schwede 2018](https://doi.org/10.1017/9781108349161), *Global Homotopy Theory*; [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*


### Local Equivariant Covering Homotopy Inside a Riemannian Slice Tube

`PaperLib.Topology.CWComplex.SliceCoveringHomotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CWComplex/SliceCoveringHomotopy.lean) · 5 public theorems · 1 definitions · 1,130 lines

This module defines the same-orbit-type equivalence relation on orbit quotients and establishes the local stationary equivariant covering homotopy theorem inside a single swept Riemannian slice tube `G • exp_{x₀}(B_ε(W))` for smooth actions of compact finite-dimensional real Lie groups on compact boundaryless smooth manifolds, unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Topology.HasSameOrbitType`: equivalence relation on `MulAction.orbitRel.Quotient G M` asserting that all orbit representatives have conjugate stabilizers in `G`.

**Main results**

- `PaperLib.Topology.hasSameOrbitType_mk_iff`, `PaperLib.Topology.hasSameOrbitType_refl`, `PaperLib.Topology.hasSameOrbitType_symm`, `PaperLib.Topology.hasSameOrbitType_trans`: basic equivalence-relation API for `HasSameOrbitType`.
- `PaperLib.Topology.exists_equivariant_covering_homotopy_sliceTube`: local stationary equivariant covering homotopy inside a single Riemannian slice tube `G • exp_{x₀}(B_ε(W))`, reduced to a lower-dimensional orthogonal unit sphere via the fixed-orthogonal radial decomposition and twisted-product homeomorphism.

**Sources**: [Palais 1960](https://doi.org/10.1090/memo/0036), *The classification of G-spaces*; [Bredon 1972](https://doi.org/10.1016/s0079-8169(08)x6007-6), *Introduction to Compact Transformation Groups*; [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*


### CW Quotients by Subcomplexes and Zero-Cell Reduction

`PaperLib.Topology.CWComplex.SubcomplexCollapse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CWComplex/SubcomplexCollapse.lean) · 4 public theorems · 11 definitions · 590 lines

This module equips the unpointed subspace collapse `SubspaceCollapse (Subtype.val ⁻¹' E)` of a Hausdorff CW complex `C` by any nonempty subcomplex `E` with its canonical Hausdorff CW complex structure, identifies its cells in every dimension, proves finiteness preservation and contractible subcomplex collapse homotopy equivalence, and applies iterated edge collapse to reduce any finite connected CW complex to a homotopy-equivalent finite CW complex with a single `0`-cell.

**Main declarations**

- `Topology.CWComplex.Subcomplex.t2Space_collapse`: the quotient `C / E` is Hausdorff.
- `Topology.CWComplex.Subcomplex.cwComplexCollapse`: canonical CW structure on `C / E`.
- `Topology.CWComplex.Subcomplex.collapseCellZeroEquiv`, `Topology.CWComplex.Subcomplex.collapseCellSuccEquiv`: bijections describing the `0`-cells and `(n + 1)`-cells of `C / E`.
- `Topology.CWComplex.Subcomplex.finite_collapse`: finiteness of `C / E` when `C` is finite.
- `Topology.CWComplex.Subcomplex.collapseHomotopyEquiv`: homotopy equivalence `C ≃ₕ C / E` when `E` is contractible.
- `Topology.CWComplex.exists_finite_cwComplex_unique_zeroCell`: every finite connected Hausdorff CW complex is homotopy equivalent to a finite Hausdorff CW complex with a single `0`-cell.

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Lundell & Weingram 1969](https://doi.org/10.1007/978-1-4684-6254-8), *The Topology of CW Complexes*; [Fritsch & Piccinini 1990](https://doi.org/10.1017/cbo9780511983948), *Cellular Structures in Topology*


### Complete Distributive Lattice of Subcomplexes, Generated Hulls, and Compact Absorption

`PaperLib.Topology.CWComplex.SubcomplexLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CWComplex/SubcomplexLattice.lean) · 80 public theorems · 5 definitions · 937 lines

Flags: 1 formalization caveat

This module develops the order-theoretic, hull-theoretic, and compactness foundations of subcomplexes of classical relative and absolute CW complexes in Hausdorff ambient spaces:

1. **Complete and completely distributive subcomplex lattice**: extremal elements `⊥` and `⊤`, binary joins and meets `E ⊔ F` and `E ⊓ F`, arbitrary suprema and infima `sSup S` and `sInf S`, closedness of arbitrary unions `D ∪ ⋃ E ∈ S, (E : Set X)` via the weak topology, and the `CompleteLattice`, `CompletelyDistribLattice`, and `CompleteDistribLattice` instances on `Topology.RelCWComplex.Subcomplex C`.
2. **Cellularly closed cell families and generated subcomplex hulls**: the predicate `Topology.RelCWComplex.IsCellularClosed`, its closed-cell reformulation, the order isomorphism `Topology.RelCWComplex.subcomplexOrderIsoCellularClosed`, the generated subcomplex hull `Topology.RelCWComplex.Subcomplex.closure`, and the Galois insertion `Topology.RelCWComplex.Subcomplex.giClosure`.
3. **Finite subcomplex absorption and compactness criterion**: stability of relative cellular finiteness under finite suprema, Hatcher's theorem that every closed cell and every compact subset is absorbed by a relatively finite subcomplex, and the equivalence of compactness and cellular finiteness (`Topology.RelCWComplex.isCompact_iff_finite_of_isCompact_base` and `Topology.CWComplex.isCompact_iff_finite`).
4. **Domain-authentic witnesses**: non-compact infinite discrete CW structure on `ℤ` contrasted with compact finite generated subcomplex hulls, together with nontrivial positive and negative witnesses for `Topology.CWComplex.IsCellularClosed` on the unit circle in `EuclideanSpace ℝ (Fin 2)` equipped with `TauCeti.sphereCWComplex`.

**Main declarations**

- `Topology.RelCWComplex.Subcomplex.instCompleteLattice`, `Topology.RelCWComplex.Subcomplex.instCompletelyDistribLattice`: complete and completely distributive (hence `CompleteDistribLattice`) lattice structure on `Subcomplex C`.
- `Topology.RelCWComplex.IsCellularClosed`, `Topology.RelCWComplex.Subcomplex.ofIsCellularClosed`, `Topology.RelCWComplex.subcomplexOrderIsoCellularClosed`: cellularly closed cell-index families and their order isomorphism with `Subcomplex C`.
- `Topology.RelCWComplex.Subcomplex.closure`, `Topology.RelCWComplex.Subcomplex.giClosure`: generated subcomplex hull and Galois insertion with `Set C`.
- `Topology.RelCWComplex.exists_finite_subcomplex_closedCell`, `Topology.RelCWComplex.Subcomplex.finite_closure_of_isCompact`, `Topology.RelCWComplex.exists_finite_subcomplex_of_isCompact`: Hatcher's finite subcomplex absorption theorem.
- `Topology.RelCWComplex.isCompact_iff_finite_of_isCompact_base`, `Topology.CWComplex.isCompact_iff_finite`, `Topology.CWComplex.compactSpace_iff_finite`: equivalence of compactness and cellular finiteness.

**Sources**: [Lundell & Weingram 1969](https://doi.org/10.1007/978-1-4684-6254-8), *The Topology of CW Complexes*; [Fritsch & Piccinini 1990](https://doi.org/10.1017/cbo9780511983948), *Cellular Structures in Topology*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Whitehead 1949](https://doi.org/10.1090/s0002-9904-1949-09175-9), *Combinatorial homotopy. I*


