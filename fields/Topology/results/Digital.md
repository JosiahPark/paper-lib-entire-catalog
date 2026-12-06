# Digital

Area `PaperLib.Topology.Digital` of DeepMind's PaperLib: 15 modules, 1,009 public theorems, 264 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Algebra` | 95 | Algebraic Digital Topology: Box Products, Digital Groups, Rings, and Fields |
| `Basic` | 91 | Digital Dominance, Normal Products, Digital Isomorphisms, and Digital Function Spaces |
| `BoxerHomotopy` | 71 | Boxer and Khalimsky Digital Homotopy, Deformation Retracts, and Homotopy Equivalence |
| `Category` | 59 | The Digital Topological Category and Lattice Cycle Realizations |
| `Cohomology` | 46 | Digital Simplicial Cohomology and Cup Product |
| `Cone` | 38 | Digital Cones, Digital Suspensions, and Finite Graph Lattice Embeddings |
| `Continuity` | 101 | Digital Continuity, Simple Digital Paths, and Combinatorial Neighborhoods |
| `CycleWinding` | 28 | Digital Cycle Winding Degree, Homotopy Lifting, and Contractibility Separation |
| `DigitalCircle` | 58 | 1D Contractibility, the 8-Point Digital Circle, Square Rigidity, and Covering Fibrations |
| `Fibration` | 51 | Digital Fibrations, Schwarz Genus, LS-Category, and Digital Topological Complexity |
| `GridAdjacency` | 105 | Digital $k(t, n)$-Adjacency Numbers and Grid Graphs on $\mathbb{Z}^n$ |
| `HomotopicDistance` | 63 | Digital Homotopic Distance, LS-Category, and Topological Complexity |
| `Homotopy` | 82 | Digital Homotopy, Path-Space Currying, Contractibility, and Fibrations |
| `LimitingSets` | 57 | Limiting Sets, Cold Sets, Freezing Sets, and Lattice Boundary Freezing |
| `LocalIsomorphism` | 64 | Digital Isomorphisms, Radius-$r$ Local Isomorphisms, and Cycle Wrapping |

### Algebraic Digital Topology: Box Products, Digital Groups, Rings, and Fields

`PaperLib.Topology.Digital.Algebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Digital/Algebra.lean) · 95 public theorems · 28 definitions · 1,386 lines

Reusable infrastructure for box-product (`SimpleGraph.boxProd`, $G_{k^*}$) continuity and neighborhoods, lattice embeddings of $G \mathbin{\square} G$ into $k(t, 2n)$-adjacent grids, digital-topological algebraic structures (`SimpleGraph.IsDigitalAddGroup`, `SimpleGraph.IsDigitalGroup`, `SimpleGraph.IsDigitalRing`, `SimpleGraph.IsDigitalField`, `SimpleGraph.IsPseudoDigitalRing`, `SimpleGraph.IsPseudoDigitalField`, digital subrings/subfields, and digital algebraic isomorphisms with transfer theorems), and concrete grid, cyclic, and binary hypercube algebraic realizations.

**Main declarations**

- **Box-product continuity & neighborhoods**: `SimpleGraph.boxProd_adj_iff_digitalNeighborhood`, `SimpleGraph.boxProd_digitalNeighborhood_one`, `SimpleGraph.ncard_boxProd_digitalNeighborhood_one`, `SimpleGraph.digitalContinuous_fst_boxProd`, `SimpleGraph.digitalContinuous_snd_boxProd`, `SimpleGraph.DigitalContinuous.boxProdMap`, `SimpleGraph.digitalContinuous_boxProd_left_iff`, `SimpleGraph.digitalContinuous_boxProd_right_iff`.
- **Lattice $G_{k^*}$ vs $k(t, 2n)$**: `DigitalTopology.pairToGrid`, `DigitalTopology.boxProd_digitalGridGraph_adj_imp`, `DigitalTopology.boxProd_digitalGridGraph_one_iff`, `DigitalTopology.boxProd_induce_digitalGridGraph_le`, `DigitalTopology.boxProd_induce_digitalGridGraph_one_iff`.
- **Digital algebraic classes & isomorphisms**: `SimpleGraph.IsDigitalAddGroup`, `SimpleGraph.IsDigitalGroup`, `SimpleGraph.IsDigitalRing`, `SimpleGraph.IsDigitalField`, `SimpleGraph.IsPseudoDigitalRing`, `SimpleGraph.IsPseudoDigitalField`, `SimpleGraph.IsDigitalSubring`, `SimpleGraph.IsConnectedDigitalSubring`, `SimpleGraph.IsDigitalSubfield`, `SimpleGraph.IsConnectedDigitalSubfield`, `SimpleGraph.IsDigitalGroupIso`, `SimpleGraph.IsDigitalAddGroupIso`, `SimpleGraph.IsDigitalRingIso`, `SimpleGraph.IsDigitalFieldIso`, and transfer theorems.
- **Grid, cyclic & binary cube instances**: `SimpleGraph.isDigitalAddGroup_digitalGridGraph_one`, `SimpleGraph.not_isDigitalRing_digitalGridGraph_one`, `SimpleGraph.zmodFinEquiv`, `SimpleGraph.cycleGraphZMod`, `SimpleGraph.isDigitalAddGroup_cycleGraphZMod`, `SimpleGraph.isPseudoDigitalRing_cycleGraphZMod`, `SimpleGraph.not_isDigitalRing_cycleGraphZMod`, `SimpleGraph.not_isDigitalField_cycleGraphZMod`, `DigitalTopology.binaryCubeCarrier`, `DigitalTopology.binaryCubeEquivZMod`, `DigitalTopology.isDigitalRing_induce_binaryCubeCarrier`, `DigitalTopology.isDigitalField_induce_binaryCubeCarrier_one`.

**Literature-linked results**

- *theorem, close match* — Neighborhood and slice-continuity characterizations for Cartesian box products of digital images. (8 declarations; Boxer 2006)
- *theorem, close match* — Comparison between the Cartesian box product of k(t, n)-adjacent integer grids and k(t, 2n)-grid adjacency, with exact coincidence at t = 1 and failure at t = 2. (5 declarations; Han 2005)
- *theorem, close match* — Translation and division continuity, isomorphism invariance, and integer-grid and modular-cycle realizations of digital topological groups. (9 declarations; Lee & Staecker 2023)
- *theorem, broader than source* — Classification of digital and pseudo-digital ring/field structures on Z^n, cyclic graphs C_m, and binary hypercubes {0, 1}^n. (7 declarations; Lee & Staecker 2023)

**Sources**: [Herman 1998](https://doi.org/10.1007/978-1-4612-4136-2), *Geometry of Digital Spaces*; Klette & Rosenfeld 2004, *Digital Geometry: Geometric Methods for Digital Picture Analysis*; [Boxer 2006](https://doi.org/10.1007/s10851-006-9698-5), *Digital Products, Wedges, and Covering Spaces*; [Han 2005](https://doi.org/10.1016/j.ins.2004.03.018), *Non-product property of the digital fundamental group*; [Han 2022](https://doi.org/10.3934/era.2022120), *Digitally topological groups*; [Lee & Staecker 2023](https://doi.org/10.1016/j.topol.2023.108644), *Digital topological groups*


### Digital Dominance, Normal Products, Digital Isomorphisms, and Digital Function Spaces

`PaperLib.Topology.Digital.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Digital/Basic.lean) · 91 public theorems · 29 definitions · 1,199 lines

This module develops the unified structural layer of graph-based digital topology on top of `PaperLib.Topology.Digital.GridAdjacency` (`SimpleGraph.digitalGridGraph`, `SimpleGraph.digitalIntervalGraph`) and `PaperLib.Topology.Digital.Continuity` (`SimpleGraph.DigitalContinuous`, `SimpleGraph.DigitalContinuousMap`, `SimpleGraph.IsDigitalConnected`):

1. **Adjacency dominance and $u$-normal / strong products**: `PaperLib.SimpleGraph.Digital.DigitalDominates`, `PaperLib.SimpleGraph.Digital.npProd`, `PaperLib.SimpleGraph.Digital.npProd_adj_iff_encard`, `PaperLib.SimpleGraph.Digital.not_npProd_adj_infinite`, `PaperLib.SimpleGraph.Digital.strongPi`, `PaperLib.SimpleGraph.Digital.finConcatEquiv`, `PaperLib.SimpleGraph.Digital.kongAdjStrongProd_le_comap`, `PaperLib.SimpleGraph.Digital.kongAdjStrongProdIso`, `PaperLib.SimpleGraph.Digital.kongAdjInduceStrongProdIso`, and the counterexample `PaperLib.SimpleGraph.Digital.not_kongAdj_two_one_strongProd_eq` showing that non-maximal `c_1` grid products fail to equal the strong product.
2. **Digital isomorphisms (bundled and unbundled)**: `PaperLib.SimpleGraph.Digital.DigitalIso`, its canonical equivalence `PaperLib.SimpleGraph.Digital.DigitalIso.equivIso : DigitalIso κ μ ≃ (κ ≃g μ)`, and the unified unbundled predicate `PaperLib.SimpleGraph.Digital.IsDigitalIso` with metric and neighborhood preservation.
3. **Digital function spaces and exponential law**: `PaperLib.SimpleGraph.Digital.digitalFnGraph` on `SimpleGraph.DigitalContinuousMap κ μ`, `PaperLib.SimpleGraph.Digital.DigitalContinuousMap.uncurry` / `PaperLib.SimpleGraph.Digital.DigitalContinuousMap.curry`, `PaperLib.SimpleGraph.Digital.digitalFnCurryIso`, `PaperLib.SimpleGraph.Digital.digitalFnCurryDigitalIso`, and evaluation/composition continuity.
4. **Digital interval path spaces**: `PaperLib.SimpleGraph.Digital.DigitalIntervalPath`, `PaperLib.SimpleGraph.Digital.pathSpaceGraph`, `PaperLib.SimpleGraph.Digital.constPath`, `PaperLib.SimpleGraph.Digital.reversePath`, `PaperLib.SimpleGraph.Digital.padPathRight`, `PaperLib.SimpleGraph.Digital.concatPath`, `PaperLib.SimpleGraph.Digital.mapPath`, and `PaperLib.SimpleGraph.Digital.exists_intervalPath_iff_reachable` / `PaperLib.SimpleGraph.Digital.connected_iff_exists_intervalPath`.

**Public declarations** (extracted from source; the module docstring lists none)

`DigitalDominates`, `digitalDominates_def`, `digitalDominates_iff`, `digitalDominates_iff_le`, `DigitalDominates.refl`, `DigitalDominates.trans`, `DigitalDominates.antisymm`, `digitalDominates_kongAdj_of_le`, `npProd`, `npProd_def`, `npProd_adj`, `npProd_adj_iff_encard`, `not_npProd_adj_of_infinite`, `not_npProd_adj_infinite`, `strongPi`, `strongPi_def`, `strongPi_adj`, `strongPi_adjOrEq_iff`, `npProd_mono`, `npProd_le_strongPi`, `npProd_eq_strongPi_of_card_le`, `npProd_fin_eq_strongPi`, `strongPiFinTwoIso`, `npProdOneFinTwoIso`, `finConcatEquiv`, `finConcatEquiv_apply`, `finConcatEquiv_apply_castAdd`, `finConcatEquiv_apply_natAdd`, `finConcatEquiv_symm_apply`, `kongAdjStrongProd_le_comap`, `kongAdjStrongProdIso`, `kongAdjInduceStrongProdIso`, `kongAdjInduceStrongProdIso_coe_apply`, `not_kongAdj_two_one_strongProd_eq`, `digitalContinuous_of_digitalDominates_right`, `digitalContinuous_of_digitalDominates_left`, `digitalContinuous_piMk`, `digitalContinuous_piEval`, `digitalContinuous_piMap`, `DigitalIso` …

**Literature-linked results**

- *theorem, close match* — Monotonicity, strong-product comparison, and infinite-coordinate exclusion for u-normal products, Kong product inclusion and maximal product isomorphisms, non-coincidence for non-maximal c_1 products, and metric/neighborhood invariance under digital isomorphisms. (13 declarations; Boxer 2006)
- *theorem, exact match* — Exponential law for digital function spaces under strong products, evaluation/composition continuity, and digital interval path-connectedness. (7 declarations; Lupton, Oprea & Scoville 2021)

**Sources**: [Herman 1998](https://doi.org/10.1007/978-1-4612-4136-2), *Geometry of Digital Spaces*; Klette & Rosenfeld 2004, *Digital Geometry: Geometric Methods for Digital Picture Analysis*; [Boxer 2006](https://doi.org/10.1007/s10851-006-9698-5), *Digital Products, Wedges, and Covering Spaces*; [Lupton, Oprea & Scoville 2021](https://doi.org/10.1007/s00454-021-00336-x), *Homotopy Theory in Digital Topology*


### Boxer and Khalimsky Digital Homotopy, Deformation Retracts, and Homotopy Equivalence

`PaperLib.Topology.Digital.BoxerHomotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Digital/BoxerHomotopy.lean) · 71 public theorems · 15 definitions · 856 lines

This module develops Cartesian-product (Boxer) and Khalimsky digital homotopy calculi on top of `PaperLib.Topology.Digital.Basic`, unifying both pointed/curried and uncurried/box-product formulations onto `SimpleGraph.IsBoxerHomotopic` and `SimpleGraph.IsBoxerHomotopy`, together with relative homotopy `SimpleGraph.IsDigitalHomotopicRel`, pointed and unpointed contractibility (`SimpleGraph.IsPointedDigitalContractible`, `SimpleGraph.IsBoxerContractible`, `SimpleGraph.IsBoxerContractibleIn`), strong digital deformation retracts, subset retractions, homotopic thinning, and digital homotopy equivalences (`SimpleGraph.IsDigitalHomotopyEquiv`, `SimpleGraph.IsBoxerHomotopyEquivMap`).

**Public declarations** (extracted from source; the module docstring lists none)

`IsKhalimskyHomotopic`, `isKhalimskyHomotopic_iff`, `IsBoxerHomotopic`, `IsPointedBoxerHomotopic`, `IsDigitalHomotopicRel`, `isDigitalHomotopicRel_iff_nonneg`, `isDigitalHomotopicRel_empty_iff`, `isDigitalHomotopicRel_singleton_iff`, `IsDigitalHomotopicRel.refl`, `IsDigitalHomotopicRel.symm`, `IsDigitalHomotopicRel.trans`, `IsBoxerHomotopic.refl`, `IsBoxerHomotopic.symm`, `IsBoxerHomotopic.trans`, `IsPointedBoxerHomotopic.refl`, `IsPointedBoxerHomotopic.symm`, `IsPointedBoxerHomotopic.trans`, `IsDigitalHomotopicRel.comp_left`, `IsDigitalHomotopicRel.comp_right`, `IsBoxerHomotopic.comp`, `IsPointedDigitalContractible`, `IsStrongDigitalDeformationRetract`, `IsStrongDigitalDeformationRetractablePoint`, `IsDigitalHomotopicThinning`, `IsDigitalHomotopyEquiv`, `IsDigitalHomotopyEquiv.refl`, `IsDigitalHomotopyEquiv.symm`, `IsDigitalHomotopyEquiv.trans`, `Iso.isDigitalHomotopyEquiv`, `Iso.isBoxerHomotopic_iff`, `Iso.isPointedDigitalContractible_iff`, `IsStrongDigitalDeformationRetract.isDigitalHomotopyEquiv`, `IsDigitalHomotopicThinning.isDigitalHomotopyEquiv`, `IsStrongDigitalDeformationRetract.of_pointedContractible`, `IsPointedDigitalContractible.isDigitalHomotopyEquiv_singleton`, `IsBoxerHomotopy`, `isBoxerHomotopy_def`, `isBoxerHomotopy_iff`, `isBoxerHomotopy_iff_boxProd`, `isBoxerHomotopic_iff_exists_isBoxerHomotopy` …

**Literature-linked results**

- *theorem, exact match* — Equivalence-relation and composition congruence laws for Boxer, pointed, and relative digital homotopies. (11 declarations; Boxer 1999)
- *theorem, close match* — Equivalence-relation properties of digital homotopy equivalence, invariance under deformation retraction and thinning, and non-contractibility of the digital 0-sphere. (7 declarations; Boxer 2005)

**Sources**: [Herman 1998](https://doi.org/10.1007/978-1-4612-4136-2), *Geometry of Digital Spaces*; Klette & Rosenfeld 2004, *Digital Geometry: Geometric Methods for Digital Picture Analysis*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Khalimsky, Kopperman & Meyer 1990](https://doi.org/10.1016/0166-8641(90)90031-v), *Computer graphics and connected topologies on finite ordered sets*; [Boxer 1999](https://doi.org/10.1023/a:1008370600456), *A Classical Construction for the Digital Fundamental Group*; [Boxer 2005](https://doi.org/10.1007/s10851-005-4780-y), *Properties of Digital Homotopy*


### The Digital Topological Category and Lattice Cycle Realizations

`PaperLib.Topology.Digital.Category` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Digital/Category.lean) · 59 public theorems · 20 definitions · 1,254 lines

This module formalizes the digital topological category $\mathrm{DTC}$ of lattice digital images `(X, k(t, n))` (`DigitalTopology.DigitalImage`), pointed digital images (`DigitalTopology.PointedDigitalImage`), and digital image pairs (`DigitalTopology.DigitalImagePair`), together with categorical isomorphism characterization via `PaperLib.SimpleGraph.Digital.IsDigitalIso`, contractibility and local-isomorphism wrapping transfers for arbitrary simple closed curves `SimpleGraph.IsSimpleClosedCurve`, and explicit lattice cycle realizations and non-existence obstructions in $\mathbb{Z}^n$.

**Main declarations**

- **Digital images and the category $\mathrm{DTC}$**: `DigitalTopology.DigitalImage`, `DigitalTopology.DigitalImage.graph`, `DigitalTopology.DigitalImage.graph_def`, `DigitalTopology.DigitalImage.graph_adj`, `DigitalTopology.DigitalImage.adjNum`, `DigitalTopology.DigitalImage.adjNum_def`, `DigitalTopology.DigitalImage.intLine`, `DigitalTopology.DigitalImage.intLineGraphEquiv`, `DigitalTopology.DigitalImage.Hom`, `DigitalTopology.DigitalImage.id_apply`, `DigitalTopology.DigitalImage.comp_apply`, `DigitalTopology.DigitalImage.isIso_iff_isDigitalIso`.
- **Pointed digital images and pairs**: `DigitalTopology.PointedDigitalImage`, `DigitalTopology.PointedDigitalImage.Hom`, `DigitalTopology.PointedDigitalImage.isIso_iff`, `DigitalTopology.DigitalImagePair`, `DigitalTopology.DigitalImagePair.Hom`.
- **Simple closed curve contractibility & wrapping transfer**: `DigitalTopology.isPointedDigitalContractible_of_isSimpleClosedCurve_four`, `DigitalTopology.not_isBoxerHomotopic_id_const_of_isSimpleClosedCurve`, `DigitalTopology.not_isPointedDigitalContractible_of_isSimpleClosedCurve`, `DigitalTopology.DigitalImage.ofSimpleClosedCurve`, `DigitalTopology.DigitalImage.ofSimpleClosedCurveWrap`, `DigitalTopology.isLocalDigitalIso_ofSimpleClosedCurveWrap`, `DigitalTopology.isRadiusTwoLocalDigitalIso_ofSimpleClosedCurveWrap`, `DigitalTopology.not_isRadiusTwoLocalDigitalIso_ofSimpleClosedCurveWrap_four`, `DigitalTopology.not_isRadiusTwoLocalDigitalIso_ofSimpleClosedCurveWrap_five`.
- **Lattice cycle realizations & planar $5$-cycle obstruction**: `DigitalTopology.scFourCycle`, `DigitalTopology.isSimpleClosedCurve_scFourCycle`, `DigitalTopology.isPointedDigitalContractible_scFourCycle`, `DigitalTopology.isPointedDigitalContractible_scFourCycle_max`, `DigitalTopology.even_length_of_isSimpleClosedCurve_digitalGridGraph_one`, `DigitalTopology.scFiveCycle3D`, `DigitalTopology.isSimpleClosedCurve_scFiveCycle3D`, `DigitalTopology.not_isPointedDigitalContractible_scFiveCycle3D`, `DigitalTopology.not_isRadiusTwoLocalDigitalIso_wrap_scFiveCycle3D`, `DigitalTopology.scSixCycle2D`, `DigitalTopology.isSimpleClosedCurve_scSixCycle2D`, `DigitalTopology.isRadiusTwoLocalDigitalIso_wrap_scSixCycle2D`, `DigitalTopology.not_isPointedDigitalContractible_scSixCycle2D`, `DigitalTopology.not_exists_isSimpleClosedCurve_digitalGridGraph_two_two_five`.

**Literature-linked results**

- *theorem, close match* — Characterization of categorical isomorphisms in DTC and pointed DTC as bijective adjacency-preserving digital isomorphisms. (2 declarations; Boxer 1994)
- *theorem, exact match* — Pointed contractibility of 4-cycles vs non-contractibility of l-cycles for l >= 5, radius-2 local isomorphism threshold l >= 6 for wrapping maps, and parity/planar obstructions for lattice simple closed curves. (7 declarations; Han 2005)

**Sources**: [Herman 1998](https://doi.org/10.1007/978-1-4612-4136-2), *Geometry of Digital Spaces*; Klette & Rosenfeld 2004, *Digital Geometry: Geometric Methods for Digital Picture Analysis*; [Boxer 1999](https://doi.org/10.1023/a:1008370600456), *A Classical Construction for the Digital Fundamental Group*; [Boxer 1994](https://doi.org/10.1016/0167-8655(94)90012-4), *Digitally continuous functions*; [Han 2005](https://doi.org/10.1016/j.ins.2004.03.018), *Non-product property of the digital fundamental group*


### Digital Simplicial Cohomology and Cup Product

`PaperLib.Topology.Digital.Cohomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Digital/Cohomology.lean) · 46 public theorems · 22 definitions · 1,081 lines

Reusable foundations for normalized digital simplicial cohomology on linearly ordered digital images `(Y, κ)` with coefficients in a commutative ring `F`: ordered digital `q`-simplices, degeneracy and simplicial face maps, Alexander–Whitney front and back faces, normalized digital cochains, the simplicial coboundary operator `δ` with `δ² = 0`, digital cocycles, coboundaries, and cohomology groups `H^q_κ(Y; F)`, the bilinear cup product satisfying the graded Leibniz rule, and contravariant functoriality along digitally continuous monotone maps.

**Main declarations**

- **Ordered digital simplices & faces**: `OrderedDigitalSimplex`, `OrderedDigitalSimplex.isDegenerate`, `OrderedDigitalSimplex.face`, `OrderedDigitalSimplex.frontFace`, `OrderedDigitalSimplex.backFace`, `OrderedDigitalSimplex.vertex`, `OrderedDigitalSimplex.map`.
- **Normalized digital cochains**: `DigitalCochain`, `DigitalCochain.map_of_isDegenerate`.
- **Coboundary & cohomology**: `digitalCoboundary`, `digitalCoboundary_comp_eq_zero`, `DigitalCocycle`, `DigitalCoboundary`, `digitalCoboundary_le_digitalCocycle`, `DigitalCohomology`, `cohomologyMk`, `cohomologyMk_eq_zero_iff`.
- **Cup product & naturality**: `digitalCupProductCochain`, `digitalCoboundary_cup`, `digitalCupProduct`, `digitalCupProduct_mk`, `pullbackDigitalCochain`, `pullbackDigitalCochain_coboundary`, `pullbackDigitalCochain_cup`, `pullbackDigitalCohomology`, `pullbackDigitalCohomology_cup`, `pullbackDigitalCohomology_id`, `pullbackDigitalCohomology_comp`.
- **Base cohomology theorems**: `digitalCoboundary_zero_eq_zero_iff_const_on_connected`, `subsingleton_digitalCohomology_punit`, `digitalCohomology_cup_zero_left`, `digitalCohomology_cup_zero_right`.

**Literature-linked results**

- *theorem, close match* — Nilpotency d^2 = 0 of the simplicial coboundary, the graded Leibniz rule for the Alexander-Whitney cup product, contravariant functoriality, and H^0 characterization via locally constant functions on connected components. (9 declarations; Hatcher 2002)

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Herman 1998](https://doi.org/10.1007/978-1-4612-4136-2), *Geometry of Digital Spaces*; [Ege & Karaca 2014](https://doi.org/10.36045/bbms/1420071856), *Applications of the Lefschetz Number to Digital Images*


### Digital Cones, Digital Suspensions, and Finite Graph Lattice Embeddings

`PaperLib.Topology.Digital.Cone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Digital/Cone.lean) · 38 public theorems · 3 definitions · 558 lines

This module develops reusable digital topology infrastructure for digital cones (`SimpleGraph.digitalCone`), digital suspensions (`SimpleGraph.digitalSuspension`), functoriality of both constructions under `SimpleGraph.DigitalContinuous`, connectedness and diameter-`2` bounds, and the Lupton--Oprea--Scoville lattice embedding of any finite nonempty simple graph on `n` vertices into `SimpleGraph.digitalGridGraph (n - 1) (n - 1)`. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `SimpleGraph.digitalCone`: the digital cone `G.completeJoin (⊥ : SimpleGraph PUnit)` on `V ⊕ PUnit`, adjoining an apex adjacent to every vertex of `G`.
- `SimpleGraph.digitalSuspension`: the digital suspension `G.completeJoin (⊥ : SimpleGraph Bool)` on `V ⊕ Bool`, adjoining two non-adjacent poles each adjacent to every vertex of `G`.

**Main results**

- `SimpleGraph.edist_digitalCone_inr_inl`, `SimpleGraph.edist_digitalCone_le_two`, `SimpleGraph.dist_digitalCone_le_two`, `SimpleGraph.connected_digitalCone`: unconditional connectedness and diameter-`2` bounds for digital cones.
- `SimpleGraph.DigitalContinuous.digitalConeMap`, `SimpleGraph.digitalContinuous_digitalConeMap_iff`: functoriality characterization of cone maps `Sum.map f id`.
- `SimpleGraph.edist_digitalSuspension_true_false`, `SimpleGraph.dist_digitalSuspension_true_false`, `SimpleGraph.edist_digitalSuspension_le_two`, `SimpleGraph.dist_digitalSuspension_le_two`, `SimpleGraph.connected_digitalSuspension`, `SimpleGraph.not_connected_digitalSuspension_of_isEmpty`, `SimpleGraph.connected_digitalSuspension_iff`: pole separation, diameter-`2` bounds, and connectedness characterization for digital suspensions.
- `SimpleGraph.DigitalContinuous.digitalSuspensionMap`, `SimpleGraph.digitalContinuous_digitalSuspensionMap_iff`: functoriality characterization of suspension maps `Sum.map f id`.
- `SimpleGraph.exists_embedding_digitalGridGraph_card_sub_one`, `SimpleGraph.exists_isDigitalIso_induce_digitalGridGraph`: Lupton--Oprea--Scoville lattice embedding of every finite nonempty simple graph on `n` vertices as an induced subgraph of `SimpleGraph.digitalGridGraph (n - 1) (n - 1)`.

**Literature-linked results**

- *theorem, close match* — Connectedness, diameter-2 bounds, and functoriality under digital continuity for digital cones and digital suspensions. (8 declarations; Boxer 2006)
- *theorem, close match* — Isomorphic realization of every finite nonempty n-vertex simple graph as an induced digital image in (Z^{n-1}, c_{n-1}). (2 declarations; Lupton, Oprea & Scoville 2021)

**Sources**: [Herman 1998](https://doi.org/10.1007/978-1-4612-4136-2), *Geometry of Digital Spaces*; Klette & Rosenfeld 2004, *Digital Geometry: Geometric Methods for Digital Picture Analysis*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Boxer 2006](https://doi.org/10.1007/s10851-005-3619-x), *Homotopy Properties of Sphere-Like Digital Images*; [Lupton, Oprea & Scoville 2021](https://doi.org/10.1007/s00454-021-00336-x), *Homotopy Theory in Digital Topology*


### Digital Continuity, Simple Digital Paths, and Combinatorial Neighborhoods

`PaperLib.Topology.Digital.Continuity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Digital/Continuity.lean) · 101 public theorems · 18 definitions · 1,140 lines

Flags: 1 formalization caveat

Reusable Layer-3 infrastructure for digital topology on arbitrary simple graphs `G : SimpleGraph V`: simple digital paths (`SimpleGraph.IsSimpleDigitalPath`), simple-path extended distance (`SimpleGraph.simplePathEdist`), combinatorial digital neighborhoods (`SimpleGraph.digitalNeighborhood`), digital connectedness (`SimpleGraph.IsDigitalConnected`), Rosenfeld's three-way equivalence for digital continuity (`SimpleGraph.DigitalContinuous`), and bundled digitally continuous maps (`SimpleGraph.DigitalContinuousMap`).

**Main declarations**

- **Simple digital paths & distance**: `SimpleGraph.IsSimpleDigitalPath`, `SimpleGraph.isSimpleDigitalPath_def`, `SimpleGraph.isSimpleDigitalPath_iff`, `SimpleGraph.IsSimpleDigitalPath.injective`, `SimpleGraph.IsSimpleDigitalPath.reverse`, `SimpleGraph.IsSimpleDigitalPath.injective_of_ne`, `SimpleGraph.isSimpleDigitalPath_of_ne`, `SimpleGraph.IsSimpleDigitalPath.injective_of_chordless_ne_two`, `SimpleGraph.isSimpleDigitalPath_of_chordless_ne_two`, `SimpleGraph.IsSimpleDigitalPath.toWalk`, `SimpleGraph.IsSimpleDigitalPath.length_toWalk`, `SimpleGraph.exists_isSimpleDigitalPath_of_edist_eq`, `SimpleGraph.simplePathEdist`, `SimpleGraph.simplePathEdist_def`, `SimpleGraph.simplePathEdist_self`, `SimpleGraph.simplePathEdist_eq_edist`.
- **Digital neighborhoods**: `SimpleGraph.digitalNeighborhood`, `SimpleGraph.digitalNeighborhood_def`, `SimpleGraph.mem_digitalNeighborhood_iff`, `SimpleGraph.mem_digitalNeighborhood_iff_edist`, `SimpleGraph.digitalNeighborhood_eq_metricBall`, `SimpleGraph.digitalNeighborhood_one`, `SimpleGraph.self_mem_digitalNeighborhood`, `SimpleGraph.digitalNeighborhood_zero`, `SimpleGraph.digitalNeighborhood_mono`, `SimpleGraph.Iso.image_digitalNeighborhood`, `SimpleGraph.digitalNeighborhood_induce_eq`.
- **Digital connectedness**: `SimpleGraph.IsDigitalConnected`, `SimpleGraph.isDigitalConnected_def`, `SimpleGraph.isDigitalConnected_iff_preconnected`, `SimpleGraph.IsDigitalConnected.of_subsingleton`, `SimpleGraph.isDigitalConnected_singleton`, `SimpleGraph.isDigitalConnected_pair_of_adj`.
- **Digital continuity (Rosenfeld's equivalence)**: `SimpleGraph.DigitalContinuous`, `SimpleGraph.digitalContinuous_def`, `SimpleGraph.digitalContinuous_iff`, `SimpleGraph.digitalContinuous_id`, `SimpleGraph.DigitalContinuous.comp`, `SimpleGraph.digitalContinuous_const`, `SimpleGraph.Hom.digitalContinuous`, `SimpleGraph.DigitalContinuous.induce`, `SimpleGraph.DigitalContinuous.edist_le`, `SimpleGraph.DigitalContinuous.mapsTo_digitalNeighborhood`, `SimpleGraph.digitalContinuous_iff_image_preconnected`, `SimpleGraph.digitalContinuous_iff_image_connected`, `SimpleGraph.digitalContinuous_iff_image_isDigitalConnected`, `SimpleGraph.digitalContinuous_iff_image_digitalNeighborhood_one`.
- **Bundled digitally continuous maps**: `SimpleGraph.DigitalContinuousMap`, `SimpleGraph.DigitalContinuousMap.ext`, `SimpleGraph.DigitalContinuousMap.coe_mk`, `SimpleGraph.DigitalContinuousMap.id`, `SimpleGraph.DigitalContinuousMap.comp`, `SimpleGraph.DigitalContinuousMap.const`, `SimpleGraph.DigitalContinuousMap.ofHom`, `SimpleGraph.DigitalContinuousMap.restrict`.
- **Witnesses**: `SimpleGraph.exists_isSimpleDigitalPath_pathGraph_four`, `SimpleGraph.not_isSimpleDigitalPath_top_fin_three`, `SimpleGraph.exists_not_injective_chordless_two`, `SimpleGraph.not_isSimpleDigitalPath_back_forth`, `SimpleGraph.isDigitalConnected_pathGraph_four`, `SimpleGraph.not_isDigitalConnected_bot_fin_two`, `SimpleGraph.exists_digitalContinuousMap_pathGraph_not_hom`, `SimpleGraph.not_digitalContinuous_pathGraph_to_bot`, `SimpleGraph.not_digitalContinuous_pathGraph_three`.

**Literature-linked results**

- *theorem, exact match* — Rosenfeld's equivalence characterizing digital continuity via preservation of connected subsets, preservation of radius-1 neighborhoods, and preservation of adjacency-or-equality. (8 declarations; Rosenfeld 1986)
- *theorem, exact match* — Categorical composition, restriction, product, and connected-image permanence properties of digitally continuous functions. (6 declarations; Boxer 1994)

**Sources**: [Herman 1998](https://doi.org/10.1007/978-1-4612-4136-2), *Geometry of Digital Spaces*; Klette & Rosenfeld 2004, *Digital Geometry: Geometric Methods for Digital Picture Analysis*; [Rosenfeld 1979](https://doi.org/10.1080/00029890.1979.11994873), *Digital Topology*; [Rosenfeld 1986](https://doi.org/10.1016/0167-8655(86)90017-6), *‘Continuous’ functions on digital pictures*; [Boxer 1994](https://doi.org/10.1016/0167-8655(94)90012-4), *Digitally continuous functions*


### Digital Cycle Winding Degree, Homotopy Lifting, and Contractibility Separation

`PaperLib.Topology.Digital.CycleWinding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Digital/CycleWinding.lean) · 28 public theorems · 9 definitions · 700 lines

Flags: 2 formalization caveats

This module establishes the discrete winding-degree and covering-lift obstruction on cycle graphs `SimpleGraph.cycleGraph l` for Boxer digital homotopy: pointed Boxer contractibility of `C_4`, discrete winding sums and homotopy lifting to `intLineGraph` proving non-contractibility of `C_l` for all `l ≥ 5`, the `C_4` diagonal-evasion witness, and separation / thinning witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`isPointedDigitalContractible_cycleGraph_four`, `cycleStepDelta`, `cycleStepDelta_dvd`, `cycleMapWindingSum`, `cycleMapDeg`, `cycleMapWindingSum_dvd`, `mul_cycleMapDeg`, `cycleMapDeg_id`, `cycleMapDeg_const`, `cycleMapLift`, `cycleMapLift_last_sub_zero`, `cycleHomotopyLiftAt`, `cycleHomotopyLift`, `cycleHomotopyLift_endpoint_invariant`, `cycleHomotopyLift_abs_spatial_step_le_one`, `cycleHomotopyLift_dvd`, `cycleHomotopyLift_spatial_digitalContinuous`, `cycleHomotopyLift_temporal_digitalContinuous`, `cycleMapDeg_eq_of_isBoxerHomotopic`, `not_isBoxerHomotopic_cycleGraph_id_const`, `not_isPointedDigitalContractible_cycleGraph`, `not_isDigitalHomotopyEquiv_cycleGraph_punit`, `c4_winding_obstruction_witness`, `exists_isKhalimskyHomotopic_not_isBoxerHomotopic`, `exists_isBoxerHomotopic_not_isPointedBoxerHomotopic`, `exists_isPointedBoxerHomotopic_not_isDigitalHomotopicRel`, `isStrongDigitalDeformationRetractablePoint_pathGraph_last`

**Literature-linked results**

- *theorem, exact match* — Pointed Boxer contractibility of C_4, homotopy invariance of the discrete winding degree for l >= 5 via lifting to Z, and non-contractibility of C_l for all l >= 5. (9 declarations; Boxer 1999)

**Sources**: [Herman 1998](https://doi.org/10.1007/978-1-4612-4136-2), *Geometry of Digital Spaces*; Klette & Rosenfeld 2004, *Digital Geometry: Geometric Methods for Digital Picture Analysis*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Boxer 1999](https://doi.org/10.1023/a:1008370600456), *A Classical Construction for the Digital Fundamental Group*


### 1D Contractibility, the 8-Point Digital Circle, Square Rigidity, and Covering Fibrations

`PaperLib.Topology.Digital.DigitalCircle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Digital/DigitalCircle.lean) · 58 public theorems · 17 definitions · 1,089 lines

Flags: 1 formalization caveat

Benchmark theorems in Rosenfeld–Kong–Boxer digital homotopy theory, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. Nullhomotopy of maps from finite $1$-dimensional Kong complexes $(P, c_1)$ into connected targets, and contractibility of nonempty digital intervals $[a, b]_{\mathbb{Z}}$.
2. The $8$-point Kong digital circle $C_8 \subseteq \mathbb{Z}^2$ under $c_1$-adjacency, its isomorphism with `zmodCycleGraph 8`, the homotopy-invariant discrete winding sum, non-contractibility of $(C_8, c_1)$, and an explicit two-arc nullhomotopic cover of $C_8$.
3. The $4$-point unit square $Q_4 = \{0, 1\}^2 \subseteq \mathbb{Z}^2$: $1$-step contractibility under $c_2$ contrasted with rigidity of $\mathrm{id}_{Q_4}$ and non-contractibility under $c_1$.
4. The periodic wrapping map $(\mathbb{Z}, c_1) \to (C_8, c_1)$ as a surjective digital covering fibration with unique homotopy lifts.

**Main definitions**

- **Cycle & 8-point digital circle**: `SimpleGraph.Digital.zmodCycleGraph`, `SimpleGraph.Digital.digitalCircleEightCoord`, `SimpleGraph.Digital.digitalCircleEight`, `SimpleGraph.Digital.digitalCircleEightGraph`, `SimpleGraph.Digital.digitalCircleEightBase`, `SimpleGraph.Digital.digitalCircleEightZModIso`, `SimpleGraph.Digital.zmodEightSignedDiff`, `SimpleGraph.Digital.digitalCircleEightWinding`, `SimpleGraph.Digital.digitalCircleEightArc`, `SimpleGraph.Digital.digitalCircleEightArcIso`, `SimpleGraph.Digital.digitalCircleEightCover`.
- **Unit square**: `SimpleGraph.Digital.digitalUnitSquare`, `SimpleGraph.Digital.digitalUnitSquareC1Graph`, `SimpleGraph.Digital.digitalUnitSquareC2Graph`, `SimpleGraph.Digital.digitalUnitSquareOrigin`.

**Main results**

- **1D Kong complexes**: `SimpleGraph.Digital.digitalNullhomotopic_of_intLineGraph_finset`, `SimpleGraph.Digital.digitalNullhomotopic_of_kongAdj_one_finset`.
- **8-point circle, winding & two-arc cover**: `SimpleGraph.Digital.connected_zmodCycleGraph`, `SimpleGraph.Digital.digitalCircleEightCoord_injective`, `SimpleGraph.Digital.digitalCircleEight_card`, `SimpleGraph.Digital.connected_digitalCircleEightGraph`, `SimpleGraph.Digital.eight_dvd_digitalCircleEightWinding`, `SimpleGraph.Digital.digitalCircleEightWinding_eq_of_forall_adjOrEq`, `SimpleGraph.Digital.digitalCircleEightWinding_eq_of_fnGraph_adjOrEq`, `SimpleGraph.Digital.DigitalHomotopic.digitalCircleEightWinding_eq`, `SimpleGraph.Digital.not_digitalHomotopic_id_const_digitalCircleEight`, `SimpleGraph.Digital.not_digitalContractible_digitalCircleEightGraph`, `SimpleGraph.Digital.digitalContractible_digitalCircleEightArc`, `SimpleGraph.Digital.digitalNullhomotopic_subtypeVal_digitalCircleEightArc`, `SimpleGraph.Digital.exists_two_arc_nullhomotopic_cover_digitalCircleEight`.
- **Unit square rigidity vs. contractibility**: `SimpleGraph.Digital.digitalUnitSquareC2Graph_eq_top`, `SimpleGraph.Digital.connected_digitalUnitSquareC1Graph`, `SimpleGraph.Digital.connected_digitalUnitSquareC2Graph`, `SimpleGraph.Digital.digitalHomotopic_id_const_digitalUnitSquareC2`, `SimpleGraph.Digital.digitalContractible_digitalUnitSquareC2Graph`, `SimpleGraph.Digital.eq_fst_of_digitalHomotopy_id_digitalUnitSquareC1`, `SimpleGraph.Digital.digitalHomotopic_id_iff_eq_digitalUnitSquareC1`, `SimpleGraph.Digital.not_digitalHomotopic_id_const_digitalUnitSquareC1`, `SimpleGraph.Digital.not_digitalContractible_digitalUnitSquareC1Graph`.
- **Periodic wrapping fibration**: `SimpleGraph.Digital.surjective_digitalCircleEightCover`, `SimpleGraph.Digital.digitalContinuous_digitalCircleEightCover`, `SimpleGraph.Digital.isDigitalFibration_digitalCircleEightCover`, `SimpleGraph.Digital.eq_of_isLift_digitalCircleEightCover`.

**Literature-linked results**

- *theorem, exact match* — 1D interval contractibility, winding obstruction and non-contractibility of (C_8, c_1), rigidity of id on (Q_4, c_1) vs contractibility of (Q_4, c_2), and unique homotopy lifting for the digital covering Z -> C_8. (9 declarations; Lupton, Oprea & Scoville 2021)

**Sources**: [Herman 1998](https://doi.org/10.1007/978-1-4612-4136-2), *Geometry of Digital Spaces*; Klette & Rosenfeld 2004, *Digital Geometry: Geometric Methods for Digital Picture Analysis*; [Kong, Roscoe & Rosenfeld 1992](https://doi.org/10.1016/0166-8641(92)90016-s), *Concepts of digital topology*; [Lupton, Oprea & Scoville 2021](https://doi.org/10.1007/s00454-021-00336-x), *Homotopy Theory in Digital Topology*


### Digital Fibrations, Schwarz Genus, LS-Category, and Digital Topological Complexity

`PaperLib.Topology.Digital.Fibration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Digital/Fibration.lean) · 51 public theorems · 23 definitions · 1,247 lines

Flags: 5 formalization caveats

Reusable foundations for Karaca–Vergili digital fiber bundles, Ege–Karaca digital fibrations and fibrational substitutes, digital fiber homotopy equivalence, unnormalized digital Schwarz genus, digital Lusternik–Schnirelmann category, and Karaca–Is digital topological complexity $\mathrm{TC}(Y, \kappa)$ on `SimpleGraph` carriers.

**Main declarations**

- **Bundles, fibrations & fiber homotopy**: `IsDigitalFiberBundle`, `IsBoxerFibration`, `isBoxerFibration_id`, `IsBoxerFibration.comp`, `isBoxerFibration_fst`, `isBoxerFibration_snd`, `IsDigitalFibrationalSubstitute`, `IsDigitalFiberHomotopy`, `DigitallyFiberHomotopic`, `IsDigitalFiberHomotopyEquiv`, `DigitallyFiberHomotopyEquivalent`.
- **Genus, LS-category & topological complexity**: `HasLocalSectionCover`, `digitalSchwarzGenus`, `digitalMapSchwarzGenus`, `digitalSchwarzGenus_eq_of_digitallyFiberHomotopyEquivalent`, `digitalMapSchwarzGenus_eq_of_isBoxerFibration`, `HasContractibleCover`, `digitalCat`, `HasMapContractibleCover`, `digitalMapCat`, `digitalMapCat_id`, `pathEndpointEval`, `isDigitallyContinuous_pathEndpointEval`, `digitalTCAt`, `digitalTC`, `digitalTCAt_anti`, `digitalTC_eq_sInf_variable_step`.
- **Structural theorems & digital circle benchmarks**: `digitalSchwarzGenus_le_digitalCat`, `digitalSchwarzGenus_eq_digitalCat_of_contractible`, `digitalCat_eq_one_iff`, `digitalCat_le_digitalTC`, `digitalTC_eq_one_of_contractible`, `digitalTC_eq_one_iff`, `digitalCat_le_of_domination`, `digitalTC_le_of_domination`, `digitalCat_eq_of_homotopyEquiv`, `digitalTC_eq_of_homotopyEquiv`, `digitalTC_eq_of_iso`, `isDigitallyContractible_digitalSphereGraph_one_c8`, `not_isDigitallyContractible_digitalSphereGraph_one_c4`, `two_le_digitalTC_digitalSphereGraph_one_c4`.

**Literature-linked results**

- *theorem, close match* — Identity, composition, and projection closure of digital fibrations and equivalence-relation laws for digital fiber homotopy. (7 declarations; Ege & Karaca 2016)
- *theorem, close match* — Comparison inequalities between digital Schwarz genus, digital LS-category, and digital topological complexity, homotopy invariance, characterization of TC = 1 by contractibility, and TC >= 2 on the 4-adjacent digital 1-sphere. (8 declarations; Karaca & İs 2018)

**Sources**: [Herman 1998](https://doi.org/10.1007/978-1-4612-4136-2), *Geometry of Digital Spaces*; Klette & Rosenfeld 2004, *Digital Geometry: Geometric Methods for Digital Picture Analysis*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Ege & Karaca 2016](https://doi.org/10.1007/s40010-016-0302-0), *Digital Fibrations*; [Borat & Vergili 2018](https://doi.org/10.3906/mat-1801-94), *Digital Lusternik–Schnirelmann category*; [Karaca & İs 2018](https://doi.org/10.3906/mat-1807-101), *Digital topological complexity numbers*


### Digital $k(t, n)$-Adjacency Numbers and Grid Graphs on $\mathbb{Z}^n$

`PaperLib.Topology.Digital.GridAdjacency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Digital/GridAdjacency.lean) · 105 public theorems · 24 definitions · 1,177 lines

This module formalizes the $n$-dimensional digital $k(t, n)$-adjacency numbers $k(t, n) = \sum_{i=1}^t 2^i \binom{n}{i}$ and the corresponding digital grid graphs on $\mathbb{Z}^n$ (`Fin n → ℤ`), reusing `Combinatorics.Grid.intLInfDist`, `Combinatorics.Grid.intL1Dist`, `Combinatorics.Grid.intLInfBall`, `SimpleGraph.intLatticeGraph`, and `SimpleGraph.intLineGraph`. It establishes coordinate adjacency characterizations, degree regularity of degree $k(t, n)$, lattice translation/negation/permutation automorphisms, the bipartite parity obstruction for $t = 1$, and separating witnesses between $t = 1$ and $t = 2$.

**Main declarations**

- `SimpleGraph.digitalAdjacencyNum`: the adjacency number $k(t, n) = \sum_{i=1}^t 2^i \binom{n}{i}$, with closed form $k(n, n) = 3^n - 1$, strict monotonicity on $t \le n$, injectivity for $t \le n$, lower bound $2n \le k(t, n)$, non-coincidence $k(t, n) \ne 3n - 1$ for $n \ge 2$, and exact values for $n \in \{4, 5, 6\}$.
- `SimpleGraph.digitalGridGraph`: the digital grid graph on $\mathbb{Z}^n$ with adjacency $p \ne q \wedge \|p - q\|_\infty \le 1 \wedge \|p - q\|_1 \le t$, coordinate characterization, edge cases $t = 0$ ($\bot$) and $t = 1$ (`SimpleGraph.intLatticeGraph`), monotonicity in $t$, and isomorphism `SimpleGraph.digitalGridGraphOneIsoIntLineGraph` with `SimpleGraph.intLineGraph`.
- `SimpleGraph.digitalGridNeighbors`, `SimpleGraph.card_digitalGridNeighbors`, `SimpleGraph.digitalGridGraph_degree`, `SimpleGraph.isRegularOfDegree_digitalGridGraph`: finite neighbor sets carved from `Combinatorics.Grid.intLInfBall` and $k(t, n)$-regularity.
- `SimpleGraph.digitalGridTranslateIso`, `SimpleGraph.digitalGridNegIso`, `SimpleGraph.digitalGridSwapCoordIso`: translation, central inversion, and coordinate-permutation automorphisms of `SimpleGraph.digitalGridGraph`.
- `SimpleGraph.even_sum_iff_not_even_sum_of_adj_digitalGridGraph_one`, `SimpleGraph.even_length_of_closed_walk_digitalGridGraph_one`: bipartite parity obstruction for closed walks at $t = 1$, contrasted with an odd closed walk in `digitalGridGraph 2 2`.

**Literature-linked results**

- *theorem, exact match* — Closed form k(n, n) = 3^n - 1, strict monotonicity, k(t, n)-regularity of Z^n, bipartite walk parity at t = 1, connectedness of digital intervals, and disconnectedness of the digital 0-sphere. (10 declarations; Han 2005)

**Sources**: [Herman 1998](https://doi.org/10.1007/978-1-4612-4136-2), *Geometry of Digital Spaces*; Klette & Rosenfeld 2004, *Digital Geometry: Geometric Methods for Digital Picture Analysis*; [Han 2005](https://doi.org/10.1016/j.ins.2004.03.018), *Non-product property of the digital fundamental group*


### Digital Homotopic Distance, LS-Category, and Topological Complexity

`PaperLib.Topology.Digital.HomotopicDistance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Digital/HomotopicDistance.lean) · 63 public theorems · 12 definitions · 873 lines

Flags: 4 formalization caveats

$\mathbb{N} \cup \{\infty\}$-valued (`ℕ∞`) digital homotopic distance and its unification of digital Lusternik–Schnirelmann category, Farber and higher digital topological complexity, Pavešić sectional map complexity on $E \times B$, and domain fiberwise complexity on $E^n$, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `SimpleGraph.Digital.HasDigitalHomotopicCover`: cover of `A` by `q + 1` subsets on each of which all maps `h i` are pairwise digitally homotopic.
- `SimpleGraph.Digital.digitalHigherDist`: higher digital homotopic distance $\mathrm{D}_{\kappa, \mu}(h_0, \dots, h_{n-1}) \in \mathbb{N} \cup \{\infty\}$.
- `SimpleGraph.Digital.digitalDist`: binary digital homotopic distance $\mathrm{D}_{\kappa, \mu}(h, k) \in \mathbb{N} \cup \{\infty\}$.
- `SimpleGraph.Digital.HasDigitalCatCover`: cover of `A` by `q + 1` subsets on each of which `h : A → B` is digitally nullhomotopic.
- `SimpleGraph.Digital.digitalMapCat`, `SimpleGraph.Digital.digitalCat`: digital Lusternik–Schnirelmann category $\mathrm{cat}(h; \kappa, \mu)$ of a map and $\mathrm{cat}(A, \kappa)$ of a digital image.
- `SimpleGraph.Digital.HasDigitalMapTCCover`, `SimpleGraph.Digital.digitalMapTC`, `SimpleGraph.Digital.digitalTC`: Pavešić sectional map complexity $\mathrm{TC}(h; \kappa, \mu)$ and Farber's digital topological complexity $\mathrm{TC}(A, \kappa)$.
- `SimpleGraph.Digital.digitalHigherTC`: higher digital topological complexity $n\text{-}\mathrm{TC}(A, \kappa)$ (normalized so `digitalHigherTC 1 κ = 1`).
- `SimpleGraph.Digital.digitalDomHigherMapTC`, `SimpleGraph.Digital.digitalDomMapTC`: higher and binary domain fiberwise complexities $n\text{-}\mathrm{TC}^{\mathrm{dom}}(h)$ and $\mathrm{TC}^{\mathrm{dom}}(h)$ on $E^n$ and $E \times E$.

**Main results**

- **Cover & zero-distance characterizations**: `digitalHigherDist_le_coe_iff`, `le_digitalHigherDist_iff`, `digitalHigherDist_eq_zero_iff`, `digitalHigherDist_eq_zero_of_isEmpty`, `digitalDist_le_coe_iff`, `digitalDist_eq_zero_iff`, `digitalDist_self`, `digitalDist_comm`.
- **Calculus & invariance**: `digitalHigherDist_comp_index_le`, `digitalHigherDist_perm`, `digitalHigherDist_congr`, `digitalDist_congr`, `digitalHigherDist_comp_left_le`, `digitalHigherDist_comp_right_const_le`, `digitalHigherDist_comp_right_le`, `digitalDist_comp_left_le`, `digitalDist_comp_right_le`, `digitalHigherDist_eq_of_homotopyEquiv`, `digitalHigherDist_le_of_digitalDominates_right`, `digitalHigherDist_le_of_digitalDominates_left`.
- **LS-category unification**: `digitalMapCat_le_coe_iff`, `digitalMapCat_eq_zero_iff`, `digitalMapCat_le_digitalDist_const`, `digitalMapCat_eq_digitalDist_const`, `digitalCat_le_coe_iff`, `digitalCat_eq_digitalDist_id_const`, `digitalCat_eq_zero_iff`, `digitalHigherDist_le_digitalCat`.
- **Topological complexity & fibration identity**: `digitalMapTC_le_coe_iff`, `digitalDist_fst_snd_le_digitalMapTC`, `IsDigitalFibration.digitalMapTC_eq_digitalDist`, `digitalTC_eq_digitalDist_fst_snd`, `digitalCat_le_digitalTC`, `digitalTC_le_digitalCat_prod`, `digitalHigherTC_one`, `digitalHigherTC_of_ne_one`, `digitalHigherTC_two`, `digitalHigherDist_le_digitalHigherTC`, `digitalDomHigherMapTC_two`, `digitalDomMapTC_id`, `digitalDomMapTC_le_digitalDist_fst_snd`, `digitalDomMapTC_le_digitalMapTC`.
- **Borat's singleton-cover finiteness**: `digitalHigherDist_le_card_sub_one_of_finite`, `digitalHigherDist_lt_top_of_finite`, `digitalDist_lt_top_of_finite`.

**Literature-linked results**

- *theorem, close match* — Homotopy invariance, composition subadditivity, and unification of LS-category cat(X) = D(id, const) and Farber topological complexity TC(X) = D(pr_1, pr_2) via homotopic distance. (10 declarations; Macías-Virgós & Mosquera-Lois 2021)
- *theorem, close match* — Higher digital topological complexity bounds, fibration equality with projection homotopic distance, and finiteness on finite digital images. (4 declarations; İs & Karaca 2020)

**Sources**: [Herman 1998](https://doi.org/10.1007/978-1-4612-4136-2), *Geometry of Digital Spaces*; Klette & Rosenfeld 2004, *Digital Geometry: Geometric Methods for Digital Picture Analysis*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Macías-Virgós & Mosquera-Lois 2021](https://doi.org/10.1017/s0305004121000116), *Homotopic distance between maps*; [Farber 2003](https://doi.org/10.1007/s00454-002-0760-9), *Topological Complexity of Motion Planning*; [Rudyak 2010](https://doi.org/10.1016/j.topol.2009.12.007), *On higher analogs of topological complexity*; [İs & Karaca 2020](https://doi.org/10.4995/agt.2020.13553), *The higher topological complexity in digital images*


### Digital Homotopy, Path-Space Currying, Contractibility, and Fibrations

`PaperLib.Topology.Digital.Homotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Digital/Homotopy.lean) · 82 public theorems · 27 definitions · 1,027 lines

Homotopy theory of Rosenfeld–Kong–Boxer digital images on `SimpleGraph` carriers: endpoints and base inclusions on $[0, z]_{\mathbb{Z}}$, $z$-step digital homotopies (`DigitalHomotopyIn`, `DigitalHomotopic`), slice continuity, step padding, equivalence-relation and whiskering calculus, product and dominance functoriality, Lupton–Oprea–Scoville path-space currying (`digitalPathEndpoints`, `digitalMapPathEndpoints`, `digitalHomotopyIn_iff_exists_pathMap`), nullhomotopy (`DigitalNullhomotopic`), contractibility (`DigitalContractible`), bundled homotopy and fiber homotopy equivalences (`DigitalHomotopyEquiv`, `DigitalFiberHomotopyEquiv`), and universe-independent Ege–Karaca digital fibrations (`HasDigitalHLP`, `IsDigitalFibration`).

**Main declarations**

- **Interval endpoints & base inclusion**: `SimpleGraph.Digital.digitalIntervalZero`, `SimpleGraph.Digital.digitalIntervalEnd`, `SimpleGraph.Digital.digitalIntervalBaseIncl`, `digitalContinuous_digitalIntervalBaseIncl`.
- **Digital homotopy & calculus**: `SimpleGraph.Digital.DigitalHomotopyIn`, `SimpleGraph.Digital.DigitalHomotopic`, `digitalContinuous_slice_left`, `digitalContinuous_slice_right`, `DigitalHomotopyIn.mono_steps`, `DigitalHomotopyIn.zero_of_eq`, `DigitalHomotopic.refl`, `DigitalHomotopic.of_eq`, `DigitalHomotopyIn.symm`, `DigitalHomotopic.symm`, `digitalHomotopic_comm`, `DigitalHomotopyIn.trans`, `DigitalHomotopic.trans`, `DigitalHomotopic.comp_left`, `DigitalHomotopic.comp_right`, `DigitalHomotopic.comp`, `DigitalHomotopic.restrict`, `DigitalHomotopic.prodMk`, `DigitalHomotopic.prodMap`, `DigitalHomotopic.piMk`, `DigitalHomotopic.piMap`, `DigitalHomotopic.of_digitalDominates_right`, `DigitalHomotopic.of_digitalDominates_left`, `digitalHomotopic_const_of_reachable`, `digitalHomotopic_const_of_preconnected`, `DigitalHomotopic.reachable_of_const`, `digitalHomotopic_of_isEmpty`.
- **Path-space currying bridge**: `SimpleGraph.Digital.digitalPathEndpoints`, `digitalContinuous_digitalPathEndpoints`, `SimpleGraph.Digital.digitalMapPathEndpoints`, `digitalContinuous_digitalMapPathEndpoints`, `digitalHomotopyIn_iff_exists_pathMap`, `digitalHomotopic_endpoints_of_pathMap`, `SimpleGraph.Digital.digitalConstPathZero`, `digitalContinuous_digitalConstPathZero`, `digitalPathEndpoints_digitalConstPathZero`.
- **Nullhomotopy, contractibility & homotopy equivalences**: `SimpleGraph.Digital.DigitalNullhomotopic`, `digitalNullhomotopic_const`, `DigitalNullhomotopic.digitalHomotopic_of_preconnected`, `SimpleGraph.Digital.DigitalContractible`, `DigitalContractible.preconnected`, `DigitalContractible.connected`, `DigitalContractible.digitalNullhomotopic_of_domain`, `DigitalContractible.digitalNullhomotopic_of_codomain`, `SimpleGraph.Digital.DigitalHomotopyEquiv`, `DigitalHomotopyEquiv.digitalContractible_iff`, `SimpleGraph.Digital.DigitalFiberHomotopyEquiv`.
- **Digital homotopy lifting & fibrations**: `SimpleGraph.Digital.HasDigitalHLP`, `SimpleGraph.Digital.IsDigitalFibration`, `IsDigitalFibration.hasDigitalHLP`, `isDigitalFibration_id`, `DigitalIso.isDigitalFibration`, `isDigitalFibration_fst`, `isDigitalFibration_snd`, `IsDigitalFibration.comp`.

**Literature-linked results**

- *theorem, exact match* — Equivalence-relation and product calculus of strong-product digital homotopy, Lupton-Oprea-Scoville path-space currying equivalence, and contractibility of digital intervals. (10 declarations; Lupton, Oprea & Scoville 2021)
- *theorem, close match* — Closure of digital fibrations under identities, digital isomorphisms, strong-product projections, and composition. (5 declarations; Ege & Karaca 2016)

**Sources**: [Herman 1998](https://doi.org/10.1007/978-1-4612-4136-2), *Geometry of Digital Spaces*; Klette & Rosenfeld 2004, *Digital Geometry: Geometric Methods for Digital Picture Analysis*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Lupton, Oprea & Scoville 2021](https://doi.org/10.1007/s00454-021-00336-x), *Homotopy Theory in Digital Topology*; [Ege & Karaca 2016](https://doi.org/10.1007/s40010-016-0302-0), *Digital Fibrations*


### Limiting Sets, Cold Sets, Freezing Sets, and Lattice Boundary Freezing

`PaperLib.Topology.Digital.LimitingSets` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Digital/LimitingSets.lean) · 57 public theorems · 9 definitions · 1,177 lines

Reusable digital topology theory of `(m, n)`-limiting sets (`SimpleGraph.IsLimitingSet`), `s`-cold sets (`SimpleGraph.IsSColdSet`), freezing sets (`SimpleGraph.IsFreezingSet`), and their minimal counterparts (`SimpleGraph.IsMinimalLimitingSet`, `SimpleGraph.IsMinimalSColdSet`, `SimpleGraph.IsMinimalFreezingSet`) on arbitrary simple graphs `G : SimpleGraph V`, together with the dominating-set limiting bound, the unique-shortest-walk fixed-point theorem, lattice coordinate projection continuity, pulling lemmas, lattice boundary freezing, and box corner freezing and minimality.

**Main declarations**

- **Limiting, `s`-cold, and freezing sets**: `SimpleGraph.IsLimitingSet`, `SimpleGraph.isLimitingSet_def`, `SimpleGraph.isLimitingSet_iff`, `SimpleGraph.IsLimitingSet.mono_left`, `SimpleGraph.IsLimitingSet.mono_params`, `SimpleGraph.isLimitingSet_univ_of_le`, `SimpleGraph.isLimitingSet_iff_dist`, `SimpleGraph.Iso.isLimitingSet_image_iff`, `SimpleGraph.IsMinimalLimitingSet`, `SimpleGraph.isMinimalLimitingSet_def`, `SimpleGraph.isMinimalLimitingSet_iff`, `SimpleGraph.Iso.isMinimalLimitingSet_image_iff`, `SimpleGraph.IsSColdSet`, `SimpleGraph.isSColdSet_def`, `SimpleGraph.isSColdSet_iff`, `SimpleGraph.isSColdSet_iff_isLimitingSet_zero`, `SimpleGraph.isSColdSet_iff_dist`, `SimpleGraph.Iso.isSColdSet_image_iff`, `SimpleGraph.IsMinimalSColdSet`, `SimpleGraph.isMinimalSColdSet_def`, `SimpleGraph.isMinimalSColdSet_iff`, `SimpleGraph.isMinimalSColdSet_iff_isMinimalLimitingSet_zero`, `SimpleGraph.Iso.isMinimalSColdSet_image_iff`, `SimpleGraph.IsFreezingSet`, `SimpleGraph.isFreezingSet_def`, `SimpleGraph.isFreezingSet_iff`, `SimpleGraph.isFreezingSet_iff_isLimitingSet_zero`, `SimpleGraph.isFreezingSet_iff_isSColdSet_zero`, `SimpleGraph.isFreezingSet_univ`, `SimpleGraph.IsFreezingSet.mono`, `SimpleGraph.Iso.isFreezingSet_image_iff`, `SimpleGraph.IsMinimalFreezingSet`, `SimpleGraph.isMinimalFreezingSet_def`, `SimpleGraph.isMinimalFreezingSet_iff`, `SimpleGraph.isMinimalFreezingSet_iff_isMinimalLimitingSet_zero`, `SimpleGraph.Iso.isMinimalFreezingSet_image_iff`.
- **Domination and unique shortest walk theorems**: `SimpleGraph.IsDominatingSet.isLimitingSet`, `SimpleGraph.Walk.mem_support_fix_of_unique_shortest`.
- **Lattice projections, pulling lemmas, and boundary/box freezing**: `SimpleGraph.digitalGridGraph_proj_digitalContinuous`, `SimpleGraph.digitalGridGraph_induce_proj_digitalContinuous`, `SimpleGraph.digitalGridGraph_induce_pulling_gt`, `SimpleGraph.digitalGridGraph_induce_pulling_lt`, `SimpleGraph.latticeBoundary`, `SimpleGraph.latticeBoundary_def`, `SimpleGraph.mem_latticeBoundary`, `SimpleGraph.isFreezingSet_latticeBoundary`, `SimpleGraph.boxSet`, `SimpleGraph.boxSet_def`, `SimpleGraph.mem_boxSet`, `SimpleGraph.boxCorners`, `SimpleGraph.boxCorners_def`, `SimpleGraph.mem_boxCorners`, `SimpleGraph.boxSet_fix_of_corners_fix`, `SimpleGraph.isFreezingSet_boxCorners`, `SimpleGraph.isMinimalFreezingSet_boxCorners_one`, `SimpleGraph.isMinimalFreezingSet_boxCorners_two`, `SimpleGraph.isMinimalFreezingSet_latticeBoundary_boxSet`.
- **Witnesses**: `SimpleGraph.isFreezingSet_pathGraph_three_endpoints`, `SimpleGraph.isMinimalFreezingSet_pathGraph_three_endpoints`, `SimpleGraph.not_isFreezingSet_pathGraph_three_zero`, `SimpleGraph.isSColdSet_cycleGraph_four_antipodal`, `SimpleGraph.not_isSColdSet_cycleGraph_four_antipodal_one`, `SimpleGraph.not_isSColdSet_cycleGraph_four_zero_one`, `SimpleGraph.isMinimalSColdSet_cycleGraph_six_antipodal`, `SimpleGraph.isMinimalLimitingSet_cycleGraph_six_antipodal`, `SimpleGraph.not_isFreezingSet_latticeBoundary_zero`.

**Literature-linked results**

- *theorem, exact match* — Hierarchy identifications among limiting, cold, and freezing sets, digital isomorphism invariance, dominating-set limiting bounds, and fixed-point propagation along unique shortest walks. (8 declarations; Boxer 2020)
- *theorem, exact match* — Coordinate pulling lemmas, freezing property of the lattice boundary under c_1-adjacency, and minimal freezing of box corners under c_n-adjacency and of the box boundary under c_1-adjacency. (7 declarations; Boxer 2021)

**Sources**: [Herman 1998](https://doi.org/10.1007/978-1-4612-4136-2), *Geometry of Digital Spaces*; Klette & Rosenfeld 2004, *Digital Geometry: Geometric Methods for Digital Picture Analysis*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Boxer 2020](https://doi.org/10.4995/agt.2020.12091), *Fixed point sets in digital topology, 1*; [Boxer 2021](https://doi.org/10.4995/agt.2021.14185), *Convexity and freezing sets in digital topology*


### Digital Isomorphisms, Radius-$r$ Local Isomorphisms, and Cycle Wrapping

`PaperLib.Topology.Digital.LocalIsomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Digital/LocalIsomorphism.lean) · 64 public theorems · 8 definitions · 958 lines

Reusable Layer-3 theory of digital isomorphisms (`SimpleGraph.IsDigitalIso`), radius-`r` local digital isomorphisms (`SimpleGraph.IsRadiusLocalDigitalIso`), local ($L$-)isomorphisms (`SimpleGraph.IsLocalDigitalIso`), radius-`2` local isomorphisms (`SimpleGraph.IsRadiusTwoLocalDigitalIso`), separated local-sheet strong coverings, simple closed curves (`SimpleGraph.IsSimpleClosedCurve`), cycle wrapping maps (`SimpleGraph.intCycleWrapMap`, `SimpleGraph.cycleWrapMap`), and strict non-reversibility witnesses for the local isomorphism hierarchy.

**Main declarations**

- **Digital isomorphisms**: `SimpleGraph.IsDigitalIso`, `SimpleGraph.isDigitalIso_def`, `SimpleGraph.Digital.isDigitalIso_iff_bijective_and_adj_iff`, `SimpleGraph.Digital.isDigitalIso_iff_exists_iso`, `SimpleGraph.Digital.isDigitalIso_of_iso`, `SimpleGraph.Digital.isDigitalIso_id`, `SimpleGraph.Digital.IsDigitalIso.comp`, `SimpleGraph.Digital.IsDigitalIso.digitalContinuous`, `SimpleGraph.Digital.IsDigitalIso.adj_iff`, `SimpleGraph.Digital.IsDigitalIso.edist_eq`, `SimpleGraph.Digital.IsDigitalIso.image_digitalNeighborhood`.
- **Radius-`r` local isomorphisms & separated local sheets**: `SimpleGraph.IsRadiusLocalDigitalIso`, `SimpleGraph.isRadiusLocalDigitalIso_def`, `SimpleGraph.isRadiusLocalDigitalIso_iff`, `SimpleGraph.IsLocalDigitalIso`, `SimpleGraph.IsRadiusTwoLocalDigitalIso`, `SimpleGraph.isRadiusLocalDigitalIso_iff_induce`, `SimpleGraph.isRadiusLocalDigitalIso_zero`, `SimpleGraph.isRadiusLocalDigitalIso_id`, `SimpleGraph.IsRadiusLocalDigitalIso.comp`, `SimpleGraph.Digital.IsDigitalIso.isRadiusLocalDigitalIso`, `SimpleGraph.IsRadiusLocalDigitalIso.anti_radius`, `SimpleGraph.IsRadiusLocalDigitalIso.isLocalDigitalIso`, `SimpleGraph.IsRadiusTwoLocalDigitalIso.isLocalDigitalIso`, `SimpleGraph.IsLocalDigitalIso.digitalContinuous`, `SimpleGraph.IsLocalDigitalIso.preimage_digitalNeighborhood_one`, `SimpleGraph.IsLocalDigitalIso.four_le_edist_of_ne_of_apply_eq`, `SimpleGraph.IsLocalDigitalIso.disjoint_digitalNeighborhood_one`, `SimpleGraph.IsLocalDigitalIso.not_adj_of_mem_digitalNeighborhood_one`, `SimpleGraph.IsLocalDigitalIso.isStrongCovering_of_surjective`, `SimpleGraph.IsLocalDigitalIso.surjective`, `SimpleGraph.IsLocalDigitalIso.isStrongCovering`.
- **Simple closed curves & cycle wrapping maps**: `SimpleGraph.IsSimpleClosedCurve`, `SimpleGraph.isSimpleClosedCurve_def`, `SimpleGraph.isSimpleClosedCurve_iff`, `SimpleGraph.injective_of_cycleGraph_adj_iff`, `SimpleGraph.IsSimpleClosedCurve.isoCycleGraph`, `SimpleGraph.IsSimpleClosedCurve.preconnected`, `SimpleGraph.IsSimpleClosedCurve.connected`, `SimpleGraph.intCycleWrapMap`, `SimpleGraph.intCycleWrapMap_def`, `SimpleGraph.val_intCycleWrapMap`, `SimpleGraph.intCast_val_intCycleWrapMap`, `SimpleGraph.intCycleWrapMap_surjective`, `SimpleGraph.isRadiusLocalDigitalIso_intCycleWrapMap`, `SimpleGraph.not_isRadiusLocalDigitalIso_intCycleWrapMap_of_lt`, `SimpleGraph.isRadiusLocalDigitalIso_intCycleWrapMap_iff`, `SimpleGraph.isLocalDigitalIso_intCycleWrapMap`, `SimpleGraph.isRadiusTwoLocalDigitalIso_intCycleWrapMap`, `SimpleGraph.not_isRadiusTwoLocalDigitalIso_intCycleWrapMap_four`, `SimpleGraph.not_isRadiusTwoLocalDigitalIso_intCycleWrapMap_five`, `SimpleGraph.isRadiusLocalDigitalIso_intCycleWrapMap_two_mul_add_four`, `SimpleGraph.not_isDigitalIso_intCycleWrapMap`, `SimpleGraph.not_isRadiusLocalDigitalIso_intCycleWrapMap_two_mul_add_two`, `SimpleGraph.cycleWrapMap`, `SimpleGraph.cycleWrapMap_def`, `SimpleGraph.cycleWrapMap_apply`, `SimpleGraph.cycleWrapMap_surjective`, `SimpleGraph.isRadiusLocalDigitalIso_cycleWrapMap`, `SimpleGraph.not_isRadiusLocalDigitalIso_cycleWrapMap_of_lt`, `SimpleGraph.isRadiusLocalDigitalIso_cycleWrapMap_iff`, `SimpleGraph.isLocalDigitalIso_cycleWrapMap`, `SimpleGraph.isRadiusTwoLocalDigitalIso_cycleWrapMap`, `SimpleGraph.isStrongCovering_cycleWrapMap`, `SimpleGraph.not_isRadiusTwoLocalDigitalIso_cycleWrapMap_four`, `SimpleGraph.not_isRadiusTwoLocalDigitalIso_cycleWrapMap_five`.
- **Witnesses**: `SimpleGraph.exists_digitalContinuous_not_isLocalDigitalIso`, `SimpleGraph.exists_isStrongCovering_not_isLocalDigitalIso`, `SimpleGraph.exists_isLocalDigitalIso_not_isRadiusTwoLocalDigitalIso`, `SimpleGraph.exists_isRadiusTwoLocalDigitalIso_not_isDigitalIso`, `SimpleGraph.exists_isLocalDigitalIso_not_surjective`, `SimpleGraph.exists_not_injective_cycleGraph_four_adj_iff`, `SimpleGraph.isSimpleClosedCurve_cycleGraph_id`.

**Literature-linked results**

- *theorem, exact match* — Radius monotonicity and composition of local digital isomorphisms, separated local sheets and strong-covering property on connected targets, and exact threshold l >= 2r + 2 for Z -> C_l. (9 declarations; Han 2005)
- *theorem, close match* — Strict separation witnesses for the hierarchy of digital continuity, local digital isomorphisms, radius-2 local digital isomorphisms, and global digital isomorphisms. (2 declarations; Boxer 2006)

**Sources**: [Herman 1998](https://doi.org/10.1007/978-1-4612-4136-2), *Geometry of Digital Spaces*; Klette & Rosenfeld 2004, *Digital Geometry: Geometric Methods for Digital Picture Analysis*; [Han 2005](https://doi.org/10.1016/j.ins.2004.03.018), *Non-product property of the digital fundamental group*; [Boxer 2006](https://doi.org/10.1007/s10851-006-9698-5), *Digital Products, Wedges, and Covering Spaces*


