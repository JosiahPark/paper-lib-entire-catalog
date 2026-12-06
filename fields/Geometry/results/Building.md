# Building

Area `PaperLib.Geometry.Building` of DeepMind's PaperLib: 15 modules, 744 public theorems, 178 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ApartmentExtension` | 28 | Apartment Extension, Gallery Fellow-Traveller Transfer, Building Automorphisms, and Lattices |
| `CoxeterComplex` | 93 | The Coxeter Poset and the Abstract Simplicial Coxeter Complex |
| `Euclidean` | 49 | Kleiner--Leeb Euclidean Buildings, Conical Buildings, and the Anisotropy Map |
| `GateProjection` | 70 | Gate Projections, Apartments, Half-Apartments, and Spherical Opposition in Buildings |
| `LatticeBuilding` | 49 | Bruhat–Tits Lattice Buildings: Full-Rank Lattices, Homothety Vertices, and Adjacency |
| `LatticeSimplex` | 100 | Bruhat–Tits Lattice Buildings: Simplices, Adapted Bases, and Ultrametric Norm Classes |
| `PadicTree` | 7 | The Bruhat–Tits $p$-adic Tree: Connectedness, Projective-Line Neighbors, and Regularity |
| `PadicTreeAction` | 25 | Acyclicity of the Bruhat–Tits Tree, $\mathrm{PGL}_2(\mathbb{Q}_p)$-Action, and Graph Realizations |
| `ProductOfTrees` | 24 | Finite Products of Locally Finite Trees and Surface Group Actions |
| `SerreTree` | 35 | Serre's Tree Theorem for the Bruhat–Tits Lattice Building of `PGL_2(K)` |
| `Swiatkowski` | 12 | Biautomaticity of Uniform Lattices on Buildings (Świątkowski's Theorem) |
| `TitsBuilding` | 64 | The Tits Building of a Group with a $(B, N)$-Pair |
| `UnitaryTree` | 70 | Hermitian Lattice Duality, Unitary Tree Vertex Types, and Factor-Swap Non-Conjugacy |
| `WeylDistance` | 90 | Weyl-Distance Buildings, Galleries, Parabolic Residues, and Thin-Thick Classification |
| `ZeroHecke` | 28 | Left-Right Greedy Reflection Steps and the $0$-Hecke Monoid Multiplication |

### Apartment Extension, Gallery Fellow-Traveller Transfer, Building Automorphisms, and Lattices

`PaperLib.Geometry.Building.ApartmentExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Building/ApartmentExtension.lean) · 28 public theorems · 3 definitions · 1,211 lines

Let `cs : CoxeterSystem M W` be a Coxeter system with simple reflections indexed by `B`, and let `δ : C → C → W` be a Weyl-distance building of type `(W, S)` on a chamber set `C` (`cs.IsWeylBuilding δ`). Building on `PaperLib.Geometry.Building.GateProjection` and `PaperLib.AlgebraicGeometry.SphericalFlagVariety.RichardsonSpringer`, this module establishes four foundational pillars of combinatorial building theory:

1. **Abramenko–Brown Apartment Extension Theorem**: every partial Weyl isometry `α : A₀ → C` (`A₀ ⊆ W`) extends one simple step at a time (`exists_isWeylIsometryOn_insert_mul_simple`) and, via Zorn's Lemma on partial Weyl isometries, to a global Weyl isometry `β : W → C` (`exists_isWeylIsometry_extend`). In particular, any two chambers lie in a common apartment (`exists_isApartment_mem_pair`).
2. **Gallery Fellow-Traveller Transfer**: exact distance identities and triangular panel bounds for minimal strict galleries whose endpoints differ by a single right or left panel step, obtained by placing the relevant chambers into a common apartment and applying geodesic convexity.
3. **Building Automorphisms**: bijections `f : C ≃ C` intertwining `δ` with a lifted Coxeter diagram automorphism `cs.diagramAut hθ`, including uniqueness of `θ` on nonempty buildings, groupoid closure, chamber-distance invariance, and preservation of parabolic residues and panels.
4. **Uniform Building Lattices and Local Finiteness**: cocompact building-automorphism actions with finite spherical-residue stabilizers, proving finiteness of panels, chamber metric balls (for finite rank `B`), and chamber stabilizers, together with thin and thick non-vacuity witnesses.

**Main declarations**

- `CoxeterSystem.exists_isWeylIsometryOn_insert_mul_simple`, `CoxeterSystem.exists_isWeylIsometry_extend`, `CoxeterSystem.exists_isApartment_mem_pair`: one-step and global Abramenko–Brown apartment extension theorems and apartment coverage of pairs.
- `CoxeterSystem.chamberDist_getD_eq_of_isStrictGalleryChain_right_step`, `CoxeterSystem.chamberDist_getD_le_of_isStrictGalleryChain_right_panel`, `CoxeterSystem.chamberDist_getD_eq_of_isStrictGalleryChain_left_step`, `CoxeterSystem.chamberDist_getD_le_of_isStrictGalleryChain_left_panel`: gallery fellow-traveller transfer identities and panel bounds for minimal strict galleries.
- `CoxeterSystem.IsBuildingAut`, `CoxeterSystem.IsBuildingAut.unique_diagramAut`, `CoxeterSystem.IsBuildingAut.diagramEquiv`, `CoxeterSystem.IsBuildingAut.isDiagramAutomorphism_diagramEquiv`, `CoxeterSystem.IsBuildingAut.map_dist`, `CoxeterSystem.IsBuildingAut.chamberDist_eq`, `CoxeterSystem.IsBuildingAut.refl`, `CoxeterSystem.IsBuildingAut.symm`, `CoxeterSystem.IsBuildingAut.trans`, `CoxeterSystem.IsBuildingAut.image_buildingResidue`, `CoxeterSystem.IsBuildingAut.image_panel`: type-permuting building automorphisms and residue equivariance.
- `CoxeterSystem.IsUniformBuildingLattice`, `CoxeterSystem.IsUniformBuildingLattice.finite_panel`, `CoxeterSystem.IsUniformBuildingLattice.finite_chamberBall`, `CoxeterSystem.IsUniformBuildingLattice.finite_stabilizer`, `CoxeterSystem.isUniformBuildingLattice_thinDist`, `CoxeterSystem.isUniformBuildingLattice_rankOneThickDist`: uniform building lattices, local finiteness of panels and chamber balls, and thin/thick non-vacuity witnesses.

**Literature-linked results**

- *theorem, exact match* — Weyl-distance-preserving building automorphisms (up to diagram automorphism) and uniform (cocompact discrete) building lattices. (3 declarations; Abramenko & Brown 2008; Świątkowski 2006; Tits 1974)
- *theorem, exact match* — Extension of partial Weyl isometries to apartments, two-chamber apartment axiom, and local finiteness of uniform building lattices. (5 declarations; Abramenko & Brown 2008; Świątkowski 2006)

**Sources**: [Abramenko & Brown 2008](https://doi.org/10.1007/978-0-387-78835-7), *Buildings*; [Brown 1989](https://doi.org/10.1007/978-1-4612-1019-1), *Buildings*; [Weiss 2004](https://doi.org/10.1515/9780691216041), *The Structure of Spherical Buildings*; [Świątkowski 2006](https://doi.org/10.1007/s10711-005-9003-6), *Regular Path Systems and (Bi)automatic Groups*; [Tits 1974](https://doi.org/10.1007/bfb0057391), *Buildings of Spherical Type and Finite BN-Pairs*


### The Coxeter Poset and the Abstract Simplicial Coxeter Complex

`PaperLib.Geometry.Building.CoxeterComplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Building/CoxeterComplex.lean) · 93 public theorems · 21 definitions · 1,207 lines

Let `cs : CoxeterSystem M W` be a Coxeter system on a group `W` with simple reflections indexed by `B`. This module develops the parabolic coset poset `PaperLib.CoxeterSystem.CoxeterPoset cs` (`Σ(W, S)`, ordered by reverse coset inclusion as a bounded-below meet-semilattice with conditional joins and left `W`-action) and the abstract simplicial Coxeter complex `PaperLib.CoxeterSystem.coxeterComplex cs` (`Δ(W, S)` on colored vertices `PaperLib.CoxeterSystem.CoxeterVertex cs`, `B`-colorable for arbitrary `B` and order-isomorphic on faces to `{σ : CoxeterPoset cs // σ ≠ ⊥}` with pure chamber facets for `[Fintype B]`). All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.CoxeterSystem.parabolicCosetSetoid`, `PaperLib.CoxeterSystem.CoxeterPoset`, `PaperLib.CoxeterSystem.mkSimplex`: the parabolic coset poset `Σ(W, S)` ordered by reverse coset inclusion.
- `PaperLib.CoxeterSystem.CoxeterPoset.cotype`, `PaperLib.CoxeterSystem.CoxeterPoset.simplexType`, `PaperLib.CoxeterSystem.CoxeterPoset.cosetCarrier`: cotype, type, and underlying left coset of a simplex.
- `PaperLib.CoxeterSystem.coxeterPosetEquivSigma`, `PaperLib.CoxeterSystem.coxeterPosetEquivMinimalRep`: equivalences of `CoxeterPoset cs` with `Σ J : Set B, W ⧸ cs.parabolic J` and with minimal coset representatives.
- `PaperLib.CoxeterSystem.chamberSimplex`, `PaperLib.CoxeterSystem.panelSimplex`, `PaperLib.CoxeterSystem.vertexSimplex`, `PaperLib.CoxeterSystem.smulOrderIso`: chambers, `i`-panels, `i`-vertices, and left `W`-translation order automorphisms.
- `PaperLib.CoxeterSystem.CoxeterVertex`, `PaperLib.CoxeterSystem.vertexColor`, `PaperLib.CoxeterSystem.mkVertex`, `PaperLib.CoxeterSystem.vertexCoset`, `PaperLib.CoxeterSystem.coxeterComplex`: colored vertices and the abstract simplicial Coxeter complex `Δ(W, S)`.
- `PaperLib.CoxeterSystem.faceToPoset`, `PaperLib.CoxeterSystem.simplexVertices`, `PaperLib.CoxeterSystem.coxeterComplexFaceOrderIso`, `PaperLib.CoxeterSystem.chamberFacet`: face-poset isomorphism and chamber facets for `[Fintype B]`.

**Main results**

- `PaperLib.CoxeterSystem.cosetCarrier_injective`, `PaperLib.CoxeterSystem.mkSimplex_le_mkSimplex_iff`, `PaperLib.CoxeterSystem.mkSimplex_le_iff_minimalCosetRep`: coset-carrier injectivity and algebraic characterizations of the reverse-inclusion face order.
- `PaperLib.CoxeterSystem.mkSimplex_inf_mkSimplex`, `PaperLib.CoxeterSystem.bddAbove_pair_iff_inter_nonempty`, `PaperLib.CoxeterSystem.isLUB_mkSimplex_inter`: global meet formula and conditional joins.
- `PaperLib.CoxeterSystem.isMax_iff_cotype_eq_empty`, `PaperLib.CoxeterSystem.panelSimplex_le_chamberSimplex_iff`, `PaperLib.CoxeterSystem.exists_smul_eq_of_cotype_eq`, `PaperLib.CoxeterSystem.stabilizer_mkSimplex`: maximal-chamber characterization, panel-chamber incidence, fiber transitivity, and conjugate parabolic stabilizers.
- `PaperLib.CoxeterSystem.vertexColor_injOn_of_mem_coxeterComplex`, `PaperLib.CoxeterSystem.isPure_coxeterComplex`, `PaperLib.CoxeterSystem.isMax_face_coxeterComplex_iff`, `PaperLib.CoxeterSystem.chamberFacet_ridge_eq_iff`, `PaperLib.CoxeterSystem.chamberFacet_filter_ne_eq_iff`: `B`-colorability, purity, maximal chamber facets, codimension-one ridge adjacency, and the `S₃` 6-cycle realization `PaperLib.CoxeterSystem.coxeterComplex_permFinThree_sixCycle`.

**Literature-linked results**

- *theorem, exact match* — Coxeter poset of standard parabolic cosets ordered by reverse inclusion, chambers, panels, and vertices. (7 declarations; Tits 1974; Abramenko & Brown 2008; Brown 1989)
- *theorem, exact match* — Purity of the Coxeter complex, maximal-face chamber characterization, and thinness at codimension-one ridges. (4 declarations; Tits 1974; Abramenko & Brown 2008; Brown 1989)

**Sources**: [Abramenko & Brown 2008](https://doi.org/10.1007/978-0-387-78835-7), *Buildings*; [Brown 1989](https://doi.org/10.1007/978-1-4612-1019-1), *Buildings*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Tits 1974](https://doi.org/10.1007/bfb0057391), *Buildings of Spherical Type and Finite BN-Pairs*


### Kleiner--Leeb Euclidean Buildings, Conical Buildings, and the Anisotropy Map

`PaperLib.Geometry.Building.Euclidean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Building/Euclidean.lean) · 49 public theorems · 15 definitions · 1,451 lines

This module formalizes Kleiner--Leeb Euclidean buildings (`IsEuclideanBuilding`), the canonical anisotropy map $\theta_\Sigma : \Sigma_p X \to \Delta_{\mathrm{mod}}$ (`anisotropyMap`) from the space of directions at any point to the spherical model chamber, conical Euclidean buildings (`IsConicalBuilding`) with their radial scaling and direction API, and concrete `[Nontrivial]` positive and negative witnesses including flat Euclidean spaces $\mathbb{R}^{n+1}$ and a branching metric $3$-pod tree.

**Main declarations**

- **Kleiner--Leeb Euclidean Buildings**: `EuclideanGeometry.IsEuclideanBuilding`, `EuclideanGeometry.IsEuclideanBuilding.nonempty_atlas`, `EuclideanGeometry.IsEuclideanBuilding.exists_chart_mem_image_geodesicSegment`, `EuclideanGeometry.IsEuclideanBuilding.exists_chart_of_unitGeodesicGerm`.
- **Unit Directions & Linear-to-Affine Embedding**: `EuclideanGeometry.linearToIsometryEquiv`, `EuclideanGeometry.IsLinearReflectionGroup.isAffineReflectionGroup_map`, `EuclideanGeometry.unitSphereOfVec`, `EuclideanGeometry.euclideanDir`.
- **Canonical Anisotropy Map**: `EuclideanGeometry.anisotropyMap`, `EuclideanGeometry.anisotropyMap_comp_spaceOfDirectionsMap`, `EuclideanGeometry.dist_anisotropyMap_spaceOfDirectionsMap_le`, `EuclideanGeometry.dist_anisotropyMap_le_of_mem_range`.
- **Conical Euclidean Buildings**: `EuclideanGeometry.IsConicalBuilding`, `EuclideanGeometry.conicalToCone`, `EuclideanGeometry.conicalScale`, `EuclideanGeometry.conicalDir`, `EuclideanGeometry.conicalScale_chart`, `EuclideanGeometry.anisotropyMap_conicalDir_chart`, `EuclideanGeometry.dist_conicalDir_chart`, `EuclideanGeometry.isometry_conicalDir_sphere`.
- **Witnesses**: `EuclideanGeometry.isConicalBuilding_euclidean`, `EuclideanGeometry.TripodLink`, `EuclideanGeometry.tripodChart`, `EuclideanGeometry.tripodAtlas`, `EuclideanGeometry.instIsCATZeroSpaceTripod`, `EuclideanGeometry.isConicalBuilding_tripod`, `EuclideanGeometry.not_isEuclideanBuilding_rot120Group`, `EuclideanGeometry.not_isEuclideanBuilding_empty_atlas`, `EuclideanGeometry.not_isEuclideanBuilding_neg_chart`.

**Literature-linked results**

- *theorem, exact match* — Kleiner-Leeb Euclidean and conical building chart atlases, anisotropy/direction map, and explicit tripod cone witness. (6 declarations; Kleiner & Leeb 1997; Bruhat & Tits 1972; Abramenko & Brown 2008)
- *theorem, exact match* — Conical-building verification for the tripod and sharpness counterexamples for the reflection-group and atlas axioms. (4 declarations; Kleiner & Leeb 1997; Bridson & Haefliger 1999)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Abramenko & Brown 2008](https://doi.org/10.1007/978-0-387-78835-7), *Buildings*; [Garrett 1997](https://doi.org/10.1007/978-94-011-5340-9), *Buildings and Classical Groups*; [Kleiner & Leeb 1997](https://doi.org/10.1007/bf02698902), *Rigidity of quasi-isometries for symmetric spaces and Euclidean buildings*; [Bruhat & Tits 1972](https://doi.org/10.1007/bf02715544), *Groupes réductifs sur un corps local : I. Données radicielles valuées*


### Gate Projections, Apartments, Half-Apartments, and Spherical Opposition in Buildings

`PaperLib.Geometry.Building.GateProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Building/GateProjection.lean) · 70 public theorems · 12 definitions · 991 lines

Let `cs : CoxeterSystem M W` be a Coxeter system on a group `W` with simple reflections indexed by `B`, and let `δ : C → C → W` be a Weyl-distance building of type `(W, S)` on a chamber set `C` (`cs.IsWeylBuilding δ`). Building on `PaperLib.Geometry.Building.WeylDistance` and `TauCeti.GroupTheory.Coxeter.LongestElement`, this module develops gate projections onto parabolic `J`-residues and Weyl-isometric apartments, centered retractions, half-apartments, and spherical opposition without finiteness assumptions on `B`, `W`, or `C` (specializing to longest elements `cs.IsLongest w₀` for spherical opposition).

**Main declarations**

- `CoxeterSystem.IsGate`, `CoxeterSystem.IsGatedSet`, `CoxeterSystem.IsWeylIsometryOn`, `CoxeterSystem.IsWeylIsometry`, `CoxeterSystem.IsApartment`, `CoxeterSystem.apartmentRetract`, `CoxeterSystem.IsGeodesicallyConvex`, `CoxeterSystem.posHalfApartment`, `CoxeterSystem.negHalfApartment`, `CoxeterSystem.AreOpposite`.
- `CoxeterSystem.isGate_buildingResidue_iff_isMinimalCosetRep`, `CoxeterSystem.isGatedSet_buildingResidue`, `CoxeterSystem.residueGateProj`, `CoxeterSystem.dist_residueGateProj_eq_minimalCosetRep`, `CoxeterSystem.bruhatLE_dist_residueGateProj`, `CoxeterSystem.chamberDist_residueGateProj_le_chamberDist`.
- `CoxeterSystem.IsWeylIsometry.isGeodesicallyConvex_range`, `CoxeterSystem.IsApartment.isGeodesicallyConvex`, `CoxeterSystem.apartmentRetract_eq_of_range_eq`, `CoxeterSystem.bruhatLE_dist_apartmentRetract`, `CoxeterSystem.chamberDist_apartmentRetract_le`.
- `CoxeterSystem.posHalfApartment_union_negHalfApartment`, `CoxeterSystem.disjoint_posHalfApartment_negHalfApartment`, `CoxeterSystem.isGeodesicallyConvex_posHalfApartment`, `CoxeterSystem.isGeodesicallyConvex_negHalfApartment`, `CoxeterSystem.existsUnique_mem_apartment_areOpposite`, `CoxeterSystem.eq_of_isApartment_of_areOpposite`.

**Literature-linked results**

- *theorem, exact match* — Gated sets, residue gate projections, apartments, retractions, roots (half-apartments), and opposite chambers. (10 declarations; Tits 1974; Abramenko & Brown 2008; Weiss 2004)
- *theorem, exact match* — Uniqueness of opposite chambers inside an apartment and unique determination of an apartment by a pair of opposite chambers. (4 declarations; Tits 1974; Abramenko & Brown 2008)

**Sources**: [Abramenko & Brown 2008](https://doi.org/10.1007/978-0-387-78835-7), *Buildings*; [Brown 1989](https://doi.org/10.1007/978-1-4612-1019-1), *Buildings*; [Weiss 2004](https://doi.org/10.1515/9780691216041), *The Structure of Spherical Buildings*; [Tits 1974](https://doi.org/10.1007/bfb0057391), *Buildings of Spherical Type and Finite BN-Pairs*


### Bruhat–Tits Lattice Buildings: Full-Rank Lattices, Homothety Vertices, and Adjacency

`PaperLib.Geometry.Building.LatticeBuilding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Building/LatticeBuilding.lean) · 49 public theorems · 10 definitions · 774 lines

Let `𝒪` be a commutative ring, let `K` be a commutative `𝒪`-algebra (specializing to an integral domain `𝒪` with fraction field `K`), and let `n : ℕ`. This module constructs the lattice-theoretic vertex and incidence model of the Bruhat–Tits building of `GL (Fin n) K`:

1. **Standard and full-rank free `𝒪`-lattices** (`BruhatTits.stdSubmodule`, `BruhatTits.FullRankLattice`, `BruhatTits.stdLattice`): realizes `𝒪^n ⊆ K^n`, proves its coordinate-basis span identity, equips `FullRankLattice 𝒪 K n` with its transitive `GL (Fin n) K`-action, characterizes the stabilizer of `stdLattice 𝒪 K n` via integral matrix entries and via `GL (Fin n) 𝒪`, and deduces conjugacy of all lattice stabilizers in `GL (Fin n) K`.
2. **Homothety classes and Bruhat–Tits vertices** (`BruhatTits.Homothetic`, `BruhatTits.homotheticSetoid`, `BruhatTits.LatticeVertex`, `BruhatTits.LatticeVertex.mk`): passes modulo `Kˣ`-scalar matrices to the vertex set of `PGL_n(K)` with its transitive `GL (Fin n) K`-action and subgroup stabilizer conjugacy.
3. **Uniformizer `π`-adjacency and vertex graph** (`BruhatTits.IsAdjacent`, `BruhatTits.vertexGraph`): proves `GL (Fin n) K`-invariance, symmetry whenever `algebraMap 𝒪 K π` is a unit in `K` (in particular, nonzero in a field `K`), equivalence with strict sandwiched inclusions `π • L₁ < L₂ < L₁`, and `[Nontrivial]` positive and negative witnesses over `(ℤ, ℚ)` at `n = 2`, `π = 2`.

**Main declarations**

- `BruhatTits.stdSubmodule`, `BruhatTits.FullRankLattice`, `BruhatTits.stdLattice`: standard free `𝒪`-submodule `𝒪^n`, full-rank `𝒪`-lattices in `K^n`, and the standard full-rank lattice.
- `BruhatTits.stdSubmodule_eq_span`, `BruhatTits.instMulActionGLFullRankLattice`, `BruhatTits.instIsPretransitiveGLFullRankLattice`: basis-span identity and transitive `GL (Fin n) K`-action.
- `BruhatTits.smul_stdLattice_le_stdLattice_iff`, `BruhatTits.mem_stabilizer_stdLattice_iff`, `BruhatTits.mem_stabilizer_stdLattice_iff_exists_gl`, `BruhatTits.stabilizer_conj`: integral matrix and `GL (Fin n) 𝒪` characterizations of the standard lattice stabilizer, and conjugacy of full-rank lattice stabilizers.
- `BruhatTits.Homothetic`, `BruhatTits.homotheticSetoid`, `BruhatTits.LatticeVertex`, `BruhatTits.LatticeVertex.mk`, `BruhatTits.stabilizer_vertex_smul`, `BruhatTits.stabilizer_vertex_smul_subtype`: homothety quotient, transitive `GL (Fin n) K`-action, and subgroup stabilizer conjugacy.
- `BruhatTits.IsAdjacent`, `BruhatTits.isAdjacent_smul_iff`, `BruhatTits.IsAdjacent.symm`, `BruhatTits.isAdjacent_iff_lt`, `BruhatTits.vertexGraph`: `π`-adjacency, symmetry, strict inclusions, and the bundled `SimpleGraph`.
- `BruhatTits.instNontrivialLatticeVertexIntRatTwo`, `BruhatTits.isAdjacent_two_stdLattice_diagTwoOne`, `BruhatTits.not_isAdjacent_two_stdLattice_diagFourOne`: `[Nontrivial]` separation witnesses over `(ℤ, ℚ)` at `n = 2`, `π = 2`.

**Literature-linked results**

- *theorem, exact match* — Full-rank lattices over a discrete valuation ring, homothety classes as building vertices, and incidence/adjacency graph. (6 declarations; Bruhat & Tits 1972; Serre 1980; Abramenko & Brown 2008; Garrett 1997)
- *theorem, exact match* — Symmetry of lattice-class adjacency and explicit 2-adic adjacency/non-adjacency witnesses. (5 declarations; Bruhat & Tits 1972; Serre 1980; Garrett 1997)

**Sources**: [Abramenko & Brown 2008](https://doi.org/10.1007/978-0-387-78835-7), *Buildings*; [Garrett 1997](https://doi.org/10.1007/978-94-011-5340-9), *Buildings and Classical Groups*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Weiss 2008](https://doi.org/10.1515/9781400829057), *The Structure of Affine Buildings*; [Bruhat & Tits 1972](https://doi.org/10.1007/bf02715544), *Groupes réductifs sur un corps local : I. Données radicielles valuées*


### Bruhat–Tits Lattice Buildings: Simplices, Adapted Bases, and Ultrametric Norm Classes

`PaperLib.Geometry.Building.LatticeSimplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Building/LatticeSimplex.lean) · 100 public theorems · 29 definitions · 1,123 lines

Extending `PaperLib.Geometry.Building.LatticeBuilding`, this module develops the simplicial structure of the Bruhat–Tits building of `PGL_n(K)` and the Goldman–Iwahori space of ultrametric norms modulo homothety:

1. **Pointed `k`-simplices** (`BruhatTits.PointedSimplex`): strictly increasing cyclic lattice chains `π • M_k < M_0 < ⋯ < M_k`, vertex maps and vertex finsets, vertex injectivity under `[FaithfulSMul 𝒪 K]` and `Irreducible π`, `GL (Fin n) K`-action, and pairwise `π`-adjacency.
2. **Unpointed simplices, faces, and subcomplexes** (`BruhatTits.IsLatticeSimplex`, `BruhatTits.LatticeSimplex`, `BruhatTits.SimplicialSubcomplex`): dimension, vertices, maximal simplices, face partial order, downward closure, `GL (Fin n) K`-action, and connectedness.
3. **Standard simplices, adapted bases, and simplex types** (`BruhatTits.stdPointedVertex`, `BruhatTits.diagMatrix`, `BruhatTits.diagLattice`, `BruhatTits.stdMaximalSimplex`, `BruhatTits.stdTwoStepEdge`, `BruhatTits.IsAdaptedBasis`, `BruhatTits.simplexType`).
4. **Ultrametric norms modulo homothety** (`BruhatTits.UltrametricNorm`, `BruhatTits.UltrametricNorm.supNorm`, `BruhatTits.NormHomothetic`, `BruhatTits.NormClass`).
5. **Positive and negative witnesses** over `(ℤ, ℚ)` at `n = 2, π = 2` and over `ℚ_[p]`.

**Main declarations**

- `BruhatTits.PointedSimplex`, `BruhatTits.PointedSimplex.vertices`, `BruhatTits.PointedSimplex.vertexSet`, `BruhatTits.PointedSimplex.vertices_injective`, `BruhatTits.instMulActionGLPointedSimplex`, `BruhatTits.PointedSimplex.isAdjacent_of_ne_vertices`, `BruhatTits.PointedSimplex.isAdjacent_of_ne`.
- `BruhatTits.IsLatticeSimplex`, `BruhatTits.isLatticeSimplex_of_subset`, `BruhatTits.LatticeSimplex`, `BruhatTits.LatticeSimplex.dim`, `BruhatTits.LatticeSimplex.IsVertex`, `BruhatTits.LatticeSimplex.IsMaximal`, `BruhatTits.LatticeSimplex.IsFace`, `BruhatTits.instMulActionGLLatticeSimplex`, `BruhatTits.SimplicialSubcomplex`, `BruhatTits.SimplicialSubcomplex.IsConnected`.
- `BruhatTits.stdPointedVertex`, `BruhatTits.diagMatrix`, `BruhatTits.diagLattice`, `BruhatTits.stdMaximalSimplex`, `BruhatTits.stdTwoStepEdge`, `BruhatTits.IsAdaptedBasis`, `BruhatTits.simplexType`, `BruhatTits.sum_simplexType`.
- `BruhatTits.UltrametricNorm`, `BruhatTits.UltrametricNorm.supNorm`, `BruhatTits.instMulActionGLUltrametricNorm`, `BruhatTits.NormHomothetic`, `BruhatTits.normHomotheticSetoid`, `BruhatTits.NormClass`, `BruhatTits.NormClass.mk`, `BruhatTits.instMulActionGLNormClass`.
- `BruhatTits.stdMaximalSimplexIntRatTwo`, `BruhatTits.stdTwoStepEdgeIntRatTwo`, `BruhatTits.padicSupNorm`, `BruhatTits.not_isLatticeSimplex_two_nonAdjacent`, `BruhatTits.not_exists_ultrametricNorm_firstCoord`.

**Literature-linked results**

- *theorem, exact match* — Periodic lattice-chain simplices, maximal chambers, and simplicial subcomplexes of the Bruhat-Tits building. (6 declarations; Bruhat & Tits 1972; Bruhat & Tits 1984; Abramenko & Brown 2008; Garrett 1997)
- *theorem, exact match* — Simplex cardinality, homothety equivalence of ultrametric norms, and maximal 2-adic chamber witness. (4 declarations; Bruhat & Tits 1972; Garrett 1997)

**Sources**: [Abramenko & Brown 2008](https://doi.org/10.1007/978-0-387-78835-7), *Buildings*; [Garrett 1997](https://doi.org/10.1007/978-94-011-5340-9), *Buildings and Classical Groups*; [Weiss 2008](https://doi.org/10.1515/9781400829057), *The Structure of Affine Buildings*; [Bruhat & Tits 1972](https://doi.org/10.1007/bf02715544), *Groupes réductifs sur un corps local : I. Données radicielles valuées*; [Bruhat & Tits 1984](https://doi.org/10.1007/bf02700560), *Groupes réductifs sur un corps local : II. Schémas en groupes. Existence d'une donnée radicielle valuée*


### The Bruhat–Tits $p$-adic Tree: Connectedness, Projective-Line Neighbors, and Regularity

`PaperLib.Geometry.Building.PadicTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Building/PadicTree.lean) · 7 public theorems · 8 definitions · 1,276 lines

Let `p : ℕ` be a prime (`[Fact p.Prime]`). Building on `PaperLib.Geometry.Building.LatticeBuilding`, this module constructs the Bruhat–Tits $p$-adic tree of `PGL(2, ℚ_[p])` as a simple graph under standard Lean axioms and establishes its connectedness, projective-line vertex links, local finiteness, and `(p + 1)`-regularity:

1. **The Bruhat–Tits $p$-adic graph and connectedness** (`BruhatTits.padicTree`, `BruhatTits.stdVertex`, `BruhatTits.diagMatrixGL`, `BruhatTits.padicTree_connected`): specializes `BruhatTits.vertexGraph` to `(ℤ_[p], ℚ_[p])` in rank `2` with uniformizer `p` and proves connectedness via diagonal lattice operators and Smith normal form over `ℤ_[p]`.
2. **Projective-line neighborhoods and `(p + 1)`-regularity** (`BruhatTits.padicTreeNeighborStdEquiv`, `BruhatTits.padicTreeNeighborSmulEquiv`, `BruhatTits.instLocallyFinitePadicTree`, `BruhatTits.padicTree_isRegularOfDegree`): establishes an explicit bijection between `(padicTree p).neighborSet (stdVertex p)` and the projective line `ℙ (ZMod p) (Fin 2 → ZMod p)` over `𝔽_p`, proves `GL(2, ℚ_[p])`-equivariance of neighbor sets, and deduces local finiteness and `(p + 1)`-regularity. (Acyclicity `BruhatTits.padicTree_isTree` and the `PGL(2, ℚ_[p])`-action live in `PaperLib.Geometry.Building.PadicTreeAction`.)

**Main declarations**

- `BruhatTits.algebraMap_p_isUnit`, `BruhatTits.padicTree`, `BruhatTits.stdVertex`, `BruhatTits.diagMatrixGL`: unit property of `p` in `ℚ_[p]`, the Bruhat–Tits $p$-adic graph, its standard base vertex `[ℤ_[p]²]`, and diagonal operators `diag(p^a, p^b)` in `GL (Fin 2) ℚ_[p]`.
- `BruhatTits.padicTree_connected`: connectedness of `padicTree p` via Smith normal form.
- `BruhatTits.padicTreeNeighborStdEquiv`, `BruhatTits.padicTreeNeighborSmulEquiv`, `BruhatTits.instLocallyFinitePadicTree`, `BruhatTits.padicTree_isRegularOfDegree`: `ℙ¹(𝔽_p)` neighbor bijection at `stdVertex p`, `GL (Fin 2) ℚ_[p]` neighbor equivariance, local finiteness, and `(p + 1)`-regularity.

**Literature-linked results**

- *theorem, exact match* — The p-adic Bruhat-Tits graph and bijections between vertex neighborhoods and the finite projective line P^1(F_p). (5 declarations; Serre 1980; Bruhat & Tits 1972)
- *theorem, exact match* — Connectedness and (p + 1)-regularity of the p-adic Bruhat-Tits graph. (3 declarations; Serre 1980; Bruhat & Tits 1972)

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Abramenko & Brown 2008](https://doi.org/10.1007/978-0-387-78835-7), *Buildings*; [Garrett 1997](https://doi.org/10.1007/978-94-011-5340-9), *Buildings and Classical Groups*; [Bruhat & Tits 1972](https://doi.org/10.1007/bf02715544), *Groupes réductifs sur un corps local : I. Données radicielles valuées*


### Acyclicity of the Bruhat–Tits Tree, $\mathrm{PGL}_2(\mathbb{Q}_p)$-Action, and Graph Realizations

`PaperLib.Geometry.Building.PadicTreeAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Building/PadicTreeAction.lean) · 25 public theorems · 9 definitions · 1,103 lines

Building on `PaperLib.Geometry.Building.PadicTree`, this module completes the tree and group-action foundations for Bruhat–Tits $p$-adic trees and locally finite graph complexes under standard Lean axioms:

1. **Acyclicity and tree property** (`BruhatTits.padicTree_isAcyclic`, `BruhatTits.padicTree_isTree`, `BruhatTits.padicTree_isRegularOfDegree_isTree`): proves a strict-sandwich lemma over $\mathbb{F}_p$ for submodules strictly between $(p : \mathbb{Z}_p) L$ and $L$, deduces non-backtracking lattice descent along graph trails, and combines acyclicity with `BruhatTits.padicTree_connected` to show `padicTree p` is a `(p + 1)`-regular locally finite tree.
2. **Projective linear group action and stabilizers** (`BruhatTits.instMulActionPGLLatticeVertex`, `BruhatTits.instIsPretransitivePGLLatticeVertex`, `BruhatTits.padicTreeIsoOfPGL`, `BruhatTits.mem_stabilizer_stdVertex_pgl_iff`, `BruhatTits.diagMatrix_pgl_notMem_stabilizer_stdVertex`): descends the transitive `GL (Fin n) K`-action on `LatticeVertex 𝒪 K n` to `PGL(n, K)`, characterizes the stabilizer of `[𝒪^n]` in `PGL(n, K)` as the image of `PGL(n, 𝒪)` whenever `[FaithfulSMul 𝒪 K]`, and specializes to `padicTree p`.
3. **Geometric realizations of locally finite graph complexes and proper actions**: equips the geometric realization `AbstractSimplicialComplex.Realization (PaperLib.SimpleGraph.graphComplex G)` with continuous group actions from vertex graph actions (`SimpleGraph.IsGraphAction`, `SimpleGraph.smulGraphComplexMap`, `SimpleGraph.smulGraphRealizationMap`, `SimpleGraph.instMulActionRealizationGraphComplex`, `SimpleGraph.instContinuousConstSMulRealizationGraphComplex`), proves `LocallyCompactSpace (Realization (PaperLib.SimpleGraph.graphComplex G))` when `G.LocallyFinite` (`SimpleGraph.locallyCompactSpace_realization_graphComplex`), and characterizes `ProperlyDiscontinuousSMul` and `ProperSMul` on single graph complexes and products of two connected locally finite graph complexes in terms of finiteness of a single vertex(-pair) stabilizer.

**Main declarations**

- `BruhatTits.padicTree_isAcyclic`, `BruhatTits.padicTree_isTree`, `BruhatTits.padicTree_isRegularOfDegree_isTree`: `padicTree p` is an acyclic connected `(p + 1)`-regular tree.
- `BruhatTits.instMulActionPGLLatticeVertex`, `BruhatTits.LatticeVertex.pglMk_smul`, `BruhatTits.instIsPretransitivePGLLatticeVertex`, `BruhatTits.isAdjacent_pglSmul_iff`, `BruhatTits.padicTreeIsoOfPGL`, `BruhatTits.mem_stabilizer_stdVertex_pgl_iff`, `BruhatTits.mem_stabilizer_stdVertex_padic_iff`, `BruhatTits.diagMatrix_pgl_notMem_stabilizer_stdVertex`, `BruhatTits.instIsGraphActionPGLVertexGraph`, `BruhatTits.instIsGraphActionPGLPadicTree`, `BruhatTits.instLocallyCompactSpaceRealizationPadicTree`: transitive `PGL(n, K)`-action on lattice vertices, automorphisms of `padicTree p`, vertex-stabilizer characterization, non-stabilizer witness, and locally compact tree realizations.
- `SimpleGraph.IsGraphAction`, `SimpleGraph.smulGraphComplexMap`, `SimpleGraph.smulGraphRealizationMap`, `SimpleGraph.instMulActionRealizationGraphComplex`, `SimpleGraph.instContinuousConstSMulRealizationGraphComplex`, `SimpleGraph.smul_realization_graphComplex_val`, `SimpleGraph.smul_vertex_graphComplex`, `SimpleGraph.support_smul_realization_graphComplex`, `SimpleGraph.isGraphAction_compHom`, `SimpleGraph.Iso.graphComplexMap`, `SimpleGraph.Iso.realizationHomeomorph`, `SimpleGraph.finite_closedStar_graphComplex`, `SimpleGraph.locallyCompactSpace_realization_graphComplex`, `SimpleGraph.finite_stabilizer_vertex_of_properlyDiscontinuousSMul_graphComplex`, `SimpleGraph.finite_stabilizer_prod_vertex_of_properlyDiscontinuousSMul_graphComplex`, `SimpleGraph.finite_stabilizer_of_reachable_of_graphAction`, `SimpleGraph.finite_stabilizer_prod_of_reachable_of_graphAction`, `SimpleGraph.properlyDiscontinuousSMul_graphComplex_iff_finite_stabilizer`, `SimpleGraph.properSMul_graphComplex_iff_finite_stabilizer`, `SimpleGraph.properlyDiscontinuousSMul_prod_graphComplex_iff_finite_stabilizer`, `SimpleGraph.properSMul_prod_graphComplex_iff_finite_stabilizer`: continuous graph realization actions, local compactness, and properness equivalence via finite vertex stabilizers.

**Literature-linked results**

- *theorem, exact match* — Graph automorphisms induced by PGL_2(Q_p) and induced homeomorphisms on simplicial geometric realizations. (5 declarations; Serre 1980; Bridson & Haefliger 1999)
- *theorem, exact match* — Acyclicity/tree property of the p-adic Bruhat-Tits tree and equivalence of properness with finite vertex stabilizers on graph realizations and binary products. (5 declarations; Serre 1980; Bridson & Haefliger 1999)

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*


### Finite Products of Locally Finite Trees and Surface Group Actions

`PaperLib.Geometry.Building.ProductOfTrees` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Building/ProductOfTrees.lean) · 24 public theorems · 9 definitions · 637 lines

Flags: states conjecture(s)

Building on `PaperLib.Geometry.Building.PadicTreeAction`, this module develops proper group actions on finite products of locally finite graph and tree realizations, formulates the canonical open existence question for closed hyperbolic surface groups ($g \ge 2$) acting properly on finite products of locally finite trees, and proves unconditional properness in genera $g = 0$ and $g = 1$ showing sharpness of the genus bound $g \ge 2$, all under standard Lean axioms:

1. **Finite products of locally finite graph realizations** (`SimpleGraph`): proves `LocallyCompactSpace` on `∀ i : ι, Realization (PaperLib.SimpleGraph.graphComplex (G i))` for finite `ι` and locally finite `G i`, and characterizes `ProperlyDiscontinuousSMul` and discrete `ProperSMul` via finiteness of a single vertex-tuple stabilizer `H ⊓ MulAction.stabilizer Γ v`.
2. **Surface group tree-product open question** (`SimpleGraph.SurfaceGroupTreeProductConjecture`): states the open question of Fisher–Larsen–Spatzier–Stover (*Israel J. Math.* 225 (2018), 889–907) and Brody–Fisher–Mj–van Limbeek (*Expo. Math.* (2025)) for closed orientable surface groups `TauCeti.SurfaceGroup.Orientable g 0` ($g \ge 2$) acting properly on finite products of locally finite tree realizations, together with its finite-stabilizer reformulation.
3. **Sharpness in genera `g = 0` and `g = 1`**: proves triviality of `Orientable 0 0` and its proper action on `(⊥ : SimpleGraph Unit)`, proves `intLineGraph.IsRegularOfDegree 2` and `intLineGraph.IsTree`, establishes `Orientable 1 0 ≃* Multiplicative ℤ × Multiplicative ℤ`, and proves properness of `Orientable 1 0` on two copies of `Realization (PaperLib.SimpleGraph.graphComplex intLineGraph)`.

**Main declarations**

- `SimpleGraph.locallyCompactSpace_pi_realization_graphComplex`, `SimpleGraph.properlyDiscontinuousSMul_pi_graphComplex_iff_finite_stabilizer`, `SimpleGraph.properSMul_pi_graphComplex_iff_finite_stabilizer`, `SimpleGraph.properSMul_group_pi_graphComplex_iff_finite_stabilizer`: local compactness and vertex-tuple stabilizer criteria for proper actions on finite products of graph realizations.
- `SimpleGraph.SurfaceGroupTreeProductConjecture`, `SimpleGraph.surfaceGroupTreeProductConjecture_def`, `SimpleGraph.surfaceGroupTreeProductConjecture_iff`, `SimpleGraph.surfaceGroupTreeProductConjecture_iff_exists_finite_stabilizer`: open question on proper surface group ($g \ge 2$) actions on finite tree products and stabilizer equivalence.
- `SimpleGraph.botUnitLocallyFinite`, `SimpleGraph.bot_unit_isTree`, `SimpleGraph.neighborFinset_intLineGraph`, `SimpleGraph.intLineGraphLocallyFinite`, `SimpleGraph.intLineGraph_isRegularOfDegree`, `SimpleGraph.intLineGraph_isTree`: locally finite tree properties of `(⊥ : SimpleGraph Unit)` and `SimpleGraph.intLineGraph`.
- `TauCeti.SurfaceGroup.Orientable.subsingleton_zero_zero`, `TauCeti.SurfaceGroup.Orientable.commute_a_b_one_zero`, `TauCeti.SurfaceGroup.Orientable.genusOneMulEquiv`: low-genus group structure for `g = 0, 1`.
- `SimpleGraph.properSMul_orientable_zero_bot_unit`, `SimpleGraph.properSMul_orientable_one_intLineGraph_prod`, `SimpleGraph.exists_properSMul_treeProduct_of_lt_two`: unconditional proper tree-product actions for `g = 0` and `g = 1`, demonstrating sharpness of `2 ≤ g`.

**Literature-linked results**

- *conjecture, exact match* — Open question in geometric group theory asking whether a closed orientable hyperbolic surface group of genus g >= 2 can act properly on the geometric realization of a finite product of locally finite trees. (1 declaration; Fisher, Larsen, Spatzier & Stover 2018; Burger & Mozes 2000; Wise 2007)
- *theorem, exact match* — Locally finite tree witnesses and low-genus (g = 0, 1) surface group actions on finite products of trees. (4 declarations; Burger & Mozes 2000; Burger & Mozes 2000; Bridson & Haefliger 1999)
- *theorem, exact match* — Local compactness and finite-stabilizer properness criterion for finite products of locally finite trees, plus explicit proper actions for g &lt; 2. (5 declarations; Bridson & Haefliger 1999; Burger & Mozes 2000; Fisher, Larsen, Spatzier & Stover 2018)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Fisher, Larsen, Spatzier & Stover 2018](https://doi.org/10.1007/s11856-018-1683-3), *Character varieties and actions on products of trees*; [Burger & Mozes 2000](https://doi.org/10.1007/bf02698916), *Lattices in product of trees*; [Wise 2007](https://doi.org/10.4171/cmh/107), *Complete square complexes*; [Burger & Mozes 2000](https://doi.org/10.1007/bf02698915), *Groups acting on trees: from local to global structure*


### Serre's Tree Theorem for the Bruhat–Tits Lattice Building of `PGL_2(K)`

`PaperLib.Geometry.Building.SerreTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Building/SerreTree.lean) · 35 public theorems · 12 definitions · 1,279 lines

Over a DVR `𝒪` with fraction field `K` and uniformizer `π : 𝒪` (`Irreducible π`), proves Serre's theorem (*Trees*, Ch. II §1, Theorem 1) for `BruhatTits.vertexGraph` at `n = 2`: canonical Smith form & `invariantDist`, unique parent and neighbor dichotomy, `SimpleGraph.IsTree` and `dist = invariantDist`, `(q + 1)`-regularity via `ℙ¹(𝓀) ≃ Option 𝓀`, isometric `stdApartment`, and `p`-adic witnesses over `(ℤ_[p], ℚ_[p])`.

**Public declarations** (extracted from source; the module docstring lists none)

`isUnit_algebraMap_of_irreducible`, `diagOneZPow`, `diagOneZPow_def`, `diagOneZPow_coe`, `diagOneZPow_zero`, `diagOneZPow_add`, `diagOneZPow_inv`, `exists_homothetic_primitive_le_stdLattice`, `eq_map_mul_diagOneZPow_of_primitive`, `eq_of_homothetic_of_primitive`, `eq_of_map_mul_diagOneZPow_eq`, `invariantDist`, `invariantDist_spec`, `invariantDist_eq_iff`, `invariantDist_smul`, `invariantDist_symm`, `invariantDist_self`, `invariantDist_eq_zero_iff`, `invariantDist_std_diagOneZPow`, `isAdjacent_iff_invariantDist_eq_one`, `existsUnique_parent_of_invariantDist_pos`, `invariantDist_neighbor_cases`, `invariantDist_neighbor_eq_add_one_of_ne`, `smulGraphIso`, `dist_smul`, `vertexGraph_connected`, `vertexGraph_isAcyclic`, `vertexGraph_isTree`, `dist_vertexGraph_eq_invariantDist`, `neighborSetStdEquivOptionResidueField`, `locallyFiniteVertexGraph`, `degree_vertexGraph_eq`, `vertexGraph_isRegularOfDegree`, `stdApartment`, `stdApartment_apply`, `dist_stdApartment`, `stdApartment_injective`, `isAdjacent_stdApartment_add_one`, `padic_vertexGraph_isTree`, `padic_vertexGraph_isRegularOfDegree` …

**Literature-linked results**

- *theorem, exact match* — Smith-invariant distance, projective-line vertex link over the residue field, and bi-infinite geodesic standard apartment. (5 declarations; Serre 1980; Bruhat & Tits 1972)
- *theorem, exact match* — Isometric embedding of the standard apartment and tree/regularity theorem for the lattice building of PGL_2(K). (4 declarations; Serre 1980; Bruhat & Tits 1972)

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Abramenko & Brown 2008](https://doi.org/10.1007/978-0-387-78835-7), *Buildings*; [Garrett 1997](https://doi.org/10.1007/978-94-011-5340-9), *Buildings and Classical Groups*; [Bruhat & Tits 1972](https://doi.org/10.1007/bf02715544), *Groupes réductifs sur un corps local : I. Données radicielles valuées*


### Biautomaticity of Uniform Lattices on Buildings (Świątkowski's Theorem)

`PaperLib.Geometry.Building.Swiatkowski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Building/Swiatkowski.lean) · 12 public theorems · 5 definitions · 1,449 lines

Let `cs : CoxeterSystem M W` be a Coxeter system over a finite index set `B`, and let `(C, δ)` be a nonempty Weyl-distance building of type `(W, S)` admitting a uniform building lattice `Γ` (`cs.IsUniformBuildingLattice δ Γ`). This module formalizes Świątkowski's theorem (`Swiatkowski_2006, Thm 6.7`): every regular, geodesic, diagram-automorphism-invariant biautomatic language `L : Language B` for `(W, S)` transfers to a biautomatic structure on `Γ` over the finite symmetric generating set `Σ₀ = {g : Γ | cs.chamberDist δ x₀ (g • x₀) ≤ 2 * D₀ + 1}`.

**Main declarations**

- `CoxeterSystem.swiatkowskiOrbRep`, `CoxeterSystem.swiatkowskiOrbRadius`, `CoxeterSystem.swiatkowskiGenSet`: orbit representatives, maximum base distance `D₀`, and the finite symmetric generating set `Σ₀` of `Γ`.
- `CoxeterSystem.finite_swiatkowskiGenSet`, `CoxeterSystem.wordLength_le_of_swiatkowskiGenSet`: finiteness, symmetric generation, and word-length bound for `Σ₀`.
- `CoxeterSystem.swiatkowskiWordFSA`: the finite word-labeled finite state automaton `M_Γ` tracking `(d_DFA, orb_q, θ_cur, done)` over `Σ₀`.
- `CoxeterSystem.isBiautomaticStructure_swiatkowski`, `CoxeterSystem.isBiautomatic_of_isUniformBuildingLattice_of_diagramAut_invariant`: Świątkowski's biautomaticity transfer theorem for uniform building lattices.
- `CoxeterSystem.swiatkowski_rankOneThickDist_witness`, `CoxeterSystem.swiatkowski_infiniteDihedral_witness`: thick finite and infinite thin non-vacuity witnesses.

**Literature-linked results**

- *theorem, exact match* — Finite generating set, orbit-representative radius, and finite-state automaton for Świątkowski's regular path system on a building. (5 declarations; Świątkowski 2006; Epstein, Cannon, Holt et al. 1992)
- *theorem, exact match* — Świątkowski's theorem that every uniform lattice acting on a building with invariant diagram automorphisms is biautomatic. (4 declarations; Świątkowski 2006; Epstein, Cannon, Holt et al. 1992)

**Sources**: [Epstein, Cannon, Holt et al. 1992](https://doi.org/10.1201/9781439865699), *Word Processing in Groups*; [Abramenko & Brown 2008](https://doi.org/10.1007/978-0-387-78835-7), *Buildings*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Świątkowski 2006](https://doi.org/10.1007/s10711-005-9003-6), *Regular Path Systems and (Bi)automatic Groups*


### The Tits Building of a Group with a $(B, N)$-Pair

`PaperLib.Geometry.Building.TitsBuilding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Building/TitsBuilding.lean) · 64 public theorems · 15 definitions · 1,090 lines

Let `T : TauCeti.TitsSystem G` be a Tits system in a group `G` with Weyl group `T.WeylGroup`, Coxeter system `T.coxeterSystem`, Bruhat cells `T.bruhatCell w`, and standard parabolics `T.standardParabolic J`. This module constructs the Weyl-distance Tits building on `G ⧸ T.subgroupB`, the parabolic poset `T.ParabolicPoset`, the standard apartment system, and the `GL (Fin (m + 2)) k` realization of Coxeter type `A_{m+1}`.

**Main declarations**

- `TauCeti.TitsSystem.Chamber`, `TauCeti.TitsSystem.titsDist`, `PaperLib.TitsSystem.standardApartment`, `TauCeti.TitsSystem.ParabolicPoset`: chamber space `G ⧸ B`, Bruhat Weyl distance `δ_T`, standard apartment `Σ₀`, and parabolic poset `Δ(G, B)`.
- `TauCeti.TitsSystem.instIsWeylBuildingTitsDist`, `TauCeti.TitsSystem.buildingResidueEquivQuotient`, `TauCeti.TitsSystem.isThickBuilding_titsDist`: `(WD1)`–`(WD3)`, residue–parabolic bijection, face order, and unconditional thickness (`≥ 3`).
- `TauCeti.TitsSystem.standardApartmentFixer`, `TauCeti.TitsSystem.stabilizer_standardApartment`, `TauCeti.TitsSystem.exists_smul_standardApartment_and_chamber`: apartment stabilizers `K` and `N K = K N`, coverage, and strong transitivity.
- `TauCeti.glTitsSystem_coxeterMatrix_eq_A`, `TauCeti.encard_panel_glTitsSystem`, `TauCeti.glChamberEquivFlag`, `TauCeti.glTwoRat_thick_building_witness`: `GL (Fin (m + 2)) k` realization of type `A_{m+1}`, panel size `ENat.card k + 1 ≥ 4`, flag bijection, and `ℚ` witness.

**Literature-linked results**

- *theorem, exact match* — Chamber space G/B, Bruhat-decomposition Weyl distance, standard apartment, and parabolic simplex poset of a Tits system. (5 declarations; Tits 1974; Abramenko & Brown 2008; Brown 1989)
- *theorem, exact match* — G-equivariance of the Weyl distance, thickness of the GL_n Tits building, and equivariant identification of chambers with complete flags. (5 declarations; Tits 1974; Abramenko & Brown 2008)

**Sources**: [Tits 1974](https://doi.org/10.1007/bfb0057391), *Buildings of Spherical Type and Finite BN-Pairs*; [Abramenko & Brown 2008](https://doi.org/10.1007/978-0-387-78835-7), *Buildings*; [Brown 1989](https://doi.org/10.1007/978-1-4612-1019-1), *Buildings*; [Garrett 1997](https://doi.org/10.1007/978-94-011-5340-9), *Buildings and Classical Groups*


### Hermitian Lattice Duality, Unitary Tree Vertex Types, and Factor-Swap Non-Conjugacy

`PaperLib.Geometry.Building.UnitaryTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Building/UnitaryTree.lean) · 70 public theorems · 11 definitions · 1,285 lines

Building on `PaperLib.Geometry.Building.LatticeBuilding` and `TauCeti.LinearAlgebra.Matrix.SesquilinearForm`, this module develops Hermitian duality on full-rank `𝒪`-lattices, Type 1 (self-dual / hyperspecial) versus Type 2 (strictly sandwiched subdual) vertices of the Bruhat–Tits building of a unitary group `U(σ, H)` / `SU(σ, H)`, and factor-swap non-conjugacy across a product of two places:

1. **Hermitian pairing and unitary groups** (`BruhatTits.hermitianPairing`, `BruhatTits.sigmaTransposeGL`, `BruhatTits.unitaryGroup`, `BruhatTits.specialUnitaryGroup`): defines `⟨u, v⟩_{σ, H} = (σ ∘ u) ⬝ᵥ (H *ᵥ v)`, `U(σ, H) ≤ GL (Fin n) K`, and `SU(σ, H) ≤ GL (Fin n) K`, proving pairing invariance under `unitaryGroup σ H`.
2. **Hermitian dual lattices and vertex involution** (`BruhatTits.dualSubmodule`, `BruhatTits.dualLattice`, `BruhatTits.vertexDual`): proves the closed-form matrix formula `(g • stdLattice)♯ = (H⁻¹ * ((g.map σ)ᵀ)⁻¹) • stdLattice` without Noetherian or PID hypotheses, involutive duality `(L♯)♯ = L` when `σ² = id` and `(H.map σ)ᵀ = H`, `U(σ, H)`-equivariance, homothety covariance `(c • L)♯ = σ(c)⁻¹ • L♯`, and `π`-adjacency preservation by `vertexDual`.
3. **Type 1 and Type 2 vertices and unconditional disjointness** (`BruhatTits.IsSelfDualVertex`, `BruhatTits.IsStrictSubdualVertex`, `BruhatTits.not_isSelfDualVertex_and_isStrictSubdualVertex`): proves `U(σ, H)`-invariance of both vertex types, disjointness over any integral domain `𝒪` with fraction field `K` at any irreducible element `π : 𝒪`, and sharp determinant criteria for `stdLattice 𝒪 K n` (`H ∈ GL_n(𝒪)` yields Type 1, whereas `π • H = M` with `det M = u * π` for `n ≥ 2` yields Type 2).
4. **Product factor-swap automorphism and local parahoric non-conjugacy** (`BruhatTits.factorSwapEquiv`, `BruhatTits.exists_conj_prod_map_factorSwapEquiv_iff`, `BruhatTits.not_exists_conj_prod_stabilizer_specialUnitaryGroup_factorSwap`): characterizes when `P₁ × P₂` is conjugate in `G₁ × G₂` to its factor-swapped subgroup and specializes to Type 1 versus Type 2 vertex stabilizers in `specialUnitaryGroup`.
5. **Concrete `[Nontrivial]` witnesses** over `(ℤ, ℚ)` at `n = 3, π = 3` separating `H₁ = 1` (Type 1) from `H₂ = diag(1, 1/3, 1/3)` (Type 2) and separating factor-swap conjugacy on `SO(3, ℚ) × SO(3, ℚ)`.

**Main declarations**

- `BruhatTits.hermitianPairing`, `BruhatTits.sigmaTransposeGL`, `BruhatTits.unitaryGroup`, `BruhatTits.specialUnitaryGroup`: `σ`-sesquilinear pairing and unitary / special unitary subgroups of `GL (Fin n) K`.
- `BruhatTits.dualSubmodule`, `BruhatTits.dualLattice`, `BruhatTits.dualLattice_smul_stdLattice`, `BruhatTits.dualLattice_dualLattice`, `BruhatTits.dualLattice_smul_of_mem_unitaryGroup`, `BruhatTits.dualLattice_scalar_smul`, `BruhatTits.vertexDual`: Hermitian dual lattices, closed matrix formula, involution, unitary equivariance, and descended vertex involution.
- `BruhatTits.IsSelfDualVertex`, `BruhatTits.IsStrictSubdualVertex`, `BruhatTits.not_isSelfDualVertex_and_isStrictSubdualVertex`, `BruhatTits.isSelfDualVertex_stdLattice_of_exists_gl`, `BruhatTits.isStrictSubdualVertex_stdLattice_of_scaled_det_eq_unit_mul`: Type 1 and Type 2 vertices, disjointness, and integral determinant criteria.
- `BruhatTits.factorSwapEquiv`, `BruhatTits.exists_conj_prod_map_factorSwapEquiv_iff`, `BruhatTits.not_exists_conj_prod_map_factorSwapEquiv`, `BruhatTits.not_exists_conj_prod_stabilizer_specialUnitaryGroup_factorSwap`: product factor-swap automorphism and non-conjugacy of swapped parahoric stabilizers.
- `BruhatTits.isSelfDualVertex_stdLattice_intRat_three_one`, `BruhatTits.isStrictSubdualVertex_stdLattice_intRat_three_diag`, `BruhatTits.instNontrivialSpecialUnitaryGroupIntRatThreeOne`, `BruhatTits.exists_conj_and_not_conj_factorSwapEquiv_specialUnitaryGroup`: `[Nontrivial]` witnesses over `(ℤ, ℚ)` at `n = 3, π = 3`.

**Literature-linked results**

- *theorem, exact match* — Hermitian lattice duality, unitary and special unitary groups, self-dual vs strict subdual vertex types, and product factor-swap automorphism. (8 declarations; Bruhat & Tits 1972; Bruhat & Tits 1984; Garrett 1997)
- *theorem, exact match* — Non-conjugacy of type-I and type-II vertex stabilizers in SU and non-conjugacy under factor swap on products of unitary trees. (4 declarations; Bruhat & Tits 1972; Burger & Mozes 2000; Garrett 1997)

**Sources**: [Garrett 1997](https://doi.org/10.1007/978-94-011-5340-9), *Buildings and Classical Groups*; [Abramenko & Brown 2008](https://doi.org/10.1007/978-0-387-78835-7), *Buildings*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Bruhat & Tits 1972](https://doi.org/10.1007/bf02715544), *Groupes réductifs sur un corps local : I. Données radicielles valuées*; [Bruhat & Tits 1984](https://doi.org/10.1007/bf02700560), *Groupes réductifs sur un corps local : II. Schémas en groupes. Existence d'une donnée radicielle valuée*; [Burger & Mozes 2000](https://doi.org/10.1007/bf02698916), *Lattices in product of trees*


### Weyl-Distance Buildings, Galleries, Parabolic Residues, and Thin-Thick Classification

`PaperLib.Geometry.Building.WeylDistance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Building/WeylDistance.lean) · 90 public theorems · 16 definitions · 1,023 lines

Let `cs : CoxeterSystem M W` be a Coxeter system on a group `W` with simple reflections indexed by `B`. A chamber set `C` equipped with a `W`-valued Weyl-distance function `δ : C → C → W` is a building of type `(W, S)` when `δ` satisfies identity separation `(WD1)`, the rank-one right step dichotomy tracking right descents `(WD2)`, and right panel extension `(WD3)`. Building on `TauCeti.GroupTheory.Coxeter.DemazureProduct` (`CoxeterSystem.demazureProd`) and `PaperLib.Combinatorics.CoxeterPoset.WeakOrder` (`CoxeterSystem.parabolicSystem`), this module develops the metric, gallery, residue, and thinness theory of Weyl-distance buildings without finiteness assumptions on `B`, `W`, or `C`.

**Main declarations**

- `CoxeterSystem.IsWeylBuilding`, `CoxeterSystem.SimpleAdj`, `CoxeterSystem.PanelEquiv`, `CoxeterSystem.panel`, `CoxeterSystem.IsFirmBuilding`, `CoxeterSystem.IsThinBuilding`, `CoxeterSystem.IsThickBuilding`, `CoxeterSystem.chamberDist`, `CoxeterSystem.IsGalleryChain`, `CoxeterSystem.IsStrictGalleryChain`, `CoxeterSystem.ResidueEquiv`, `CoxeterSystem.buildingResidue`: Weyl-distance buildings, panels, `Set.encard` thickness, typed galleries, and parabolic `J`-residues.
- `CoxeterSystem.dist_symm`, `CoxeterSystem.dist_step_left`, `CoxeterSystem.dist_step_left_of_not_isLeftDescent`, `CoxeterSystem.exists_step_left`, `CoxeterSystem.isFirmBuilding`, `CoxeterSystem.residueDist`, `CoxeterSystem.isWeylBuilding_residueDist`: inversion symmetry, left-step laws, unconditional firmness, and restricted `cs.parabolicSystem J` residue buildings.
- `CoxeterSystem.bruhatLE_demazureProd_of_isGalleryChain`, `CoxeterSystem.existsUnique_galleryChain_of_isReduced`, `CoxeterSystem.existsUnique_strictGalleryChain_of_isReduced`, `CoxeterSystem.thinDist`, `CoxeterSystem.IsThinBuilding.equivGroup`, `CoxeterSystem.rankOneThickDist`: 0-Hecke Bruhat bound, unique minimal galleries, thin Coxeter classification, and `[Nontrivial]` witnesses.

**Literature-linked results**

- *theorem, exact match* — Weyl-distance building class, s-adjacency, panels, firm/thin/thick predicates, galleries, and J-residues. (9 declarations; Tits 1974; Abramenko & Brown 2008; Weiss 2004)
- *theorem, exact match* — Identification of thin buildings with the Coxeter group W and separation witnesses between thin and thick buildings. (4 declarations; Abramenko & Brown 2008; Weiss 2004)

**Sources**: [Abramenko & Brown 2008](https://doi.org/10.1007/978-0-387-78835-7), *Buildings*; [Weiss 2004](https://doi.org/10.1515/9780691216041), *The Structure of Spherical Buildings*; [Brown 1989](https://doi.org/10.1007/978-1-4612-1019-1), *Buildings*; [Tits 1974](https://doi.org/10.1007/bfb0057391), *Buildings of Spherical Type and Finite BN-Pairs*


### Left-Right Greedy Reflection Steps and the $0$-Hecke Monoid Multiplication

`PaperLib.Geometry.Building.ZeroHecke` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Building/ZeroHecke.lean) · 28 public theorems · 3 definitions · 297 lines

Let `cs : CoxeterSystem M W` be a Coxeter system on a group `W` with simple reflections indexed by `B`. Building on `TauCeti.GroupTheory.Coxeter.DemazureProduct` (`CoxeterSystem.demazureProd`), this module defines the left and right greedy $0$-Hecke reflection steps `cs.demazureLeftStep` and `cs.demazureRightStep` together with the binary $0$-Hecke multiplication `cs.demazureMul` on `W`, and proves single-step left-right associativity `(i ⋆ w) ⋆ j = i ⋆ (w ⋆ j)`, concatenation congruence `δ₀(ω ++ τ) = δ₀(ω) ⋆ δ₀(τ)`, monoid associativity, and identity and generator laws without finiteness or decidability assumptions on `B` or `W`.

**Main declarations**

- `CoxeterSystem.demazureLeftStep`, `CoxeterSystem.demazureRightStep`: left and right greedy $0$-Hecke reflection steps on `W`.
- `CoxeterSystem.demazureRightStep_demazureLeftStep`: left-right step associativity `cs.demazureRightStep (cs.demazureLeftStep i w) j =` `cs.demazureLeftStep i (cs.demazureRightStep w j)`.
- `CoxeterSystem.demazureMul`: binary $0$-Hecke multiplication on `W`.
- `CoxeterSystem.demazureProd_append_congr`, `CoxeterSystem.demazureProd_append`: dependence of `cs.demazureProd (ω ++ τ)` solely on `cs.demazureProd ω` and `cs.demazureProd τ`, and evaluation via `cs.demazureMul`.
- `CoxeterSystem.demazureMul_assoc`, `CoxeterSystem.one_demazureMul`, `CoxeterSystem.demazureMul_one`, `CoxeterSystem.simple_demazureMul`, `CoxeterSystem.demazureMul_simple`, `CoxeterSystem.simple_demazureMul_idem`: associative monoid laws, single-letter step agreement, and left simple-reflection idempotence, plus `[Nontrivial]` witnesses on `Equiv.Perm (Fin 3)`.

**Literature-linked results**

- *theorem, exact match* — Left/right greedy Demazure reflection steps and the associative 0-Hecke monoid product on a Coxeter group. (3 declarations; Norton 1979; Carter 1986; Abramenko & Brown 2008)
- *theorem, exact match* — Idempotence of simple generators and anti-automorphism property of inversion for the 0-Hecke Demazure product. (5 declarations; Norton 1979; Carter 1986)

**Sources**: [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Abramenko & Brown 2008](https://doi.org/10.1007/978-0-387-78835-7), *Buildings*; [Norton 1979](https://doi.org/10.1017/s1446788700012453), *0-Hecke algebras*; [Carter 1986](https://doi.org/10.1016/0021-8693(86)90238-3), *Representation theory of the 0-Hecke algebra*


