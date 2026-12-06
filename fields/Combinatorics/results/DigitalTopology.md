# Digital Topology

Area `PaperLib.Combinatorics.DigitalTopology` of DeepMind's PaperLib: 8 modules, 552 public theorems, 127 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 81 | Digital Topology Foundations: $c_u$-Adjacencies, Digital Continuity, Paths, and Retractions |
| `CycleRotation` | 12 | Cycle Rotations, Homotopy Rigidity, and $\Psi$-Isolation |
| `FunctionGraph` | 68 | Digital Function Graphs: Pointwise and Strong Function Spaces, Homotopy, and Retractions |
| `Homotopy` | 171 | Digital Topology Homotopy: Homotopies, Contractibility, and Deformation Retractions |
| `Hyperspace` | 106 | Digital Hyperspaces: Nonempty Finite Subsets, Hyperspace Graphs, Induced Maps, and Retractions |
| `HyperspaceConnectivity` | 17 | Connectedness in Digital Hyperspaces |
| `HyperspaceHomotopy` | 71 | Digital Hyperspace Homotopy: Induced Homotopies, Contractibility, and Deformation Retractions |
| `HyperspaceInvariants` | 26 | Cycles, Extended Circumference, Domination, and Diameter in Digital Hyperspaces |

### Digital Topology Foundations: $c_u$-Adjacencies, Digital Continuity, Paths, and Retractions

`PaperLib.Combinatorics.DigitalTopology.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DigitalTopology/Basic.lean) · 81 public theorems · 28 definitions · 1,004 lines

Reusable foundations for digital topology on integer lattices $\mathbb{Z}^n$ (`Fin n → ℤ`) and arbitrary simple graphs `SimpleGraph V`:

1. Integer-lattice $c_u$-adjacency relations and graphs (`Combinatorics.Grid.cuAdj`, `Combinatorics.Grid.cuAdjGraph`), their $\ell_\infty$-distance characterization, monotonicity, identifications with `SimpleGraph.intLatticeGraph` ($u = 1$) and `Combinatorics.Grid.intStarGraph` ($n \le u$), 1D intervals `Combinatorics.Grid.intInterval` isomorphic to `SimpleGraph.pathGraph`, and `SimpleGraph.DigitalImage` (`cuDigitalImage`, `intIntervalDigitalImage`).
2. Digital continuity `SimpleGraph.IsDigitalContinuous`, Rosenfeld's `AdjOrEq` theorem, bundled `SimpleGraph.DigitalMap`, digital isomorphisms `SimpleGraph.IsDigitalIso` (`≃g`), finite `SimpleGraph.DigitalPath` (reversal, concatenation, associativity, walk correspondence), digital retractions/retracts (`SimpleGraph.IsDigitalRetraction`, `SimpleGraph.IsDigitalRetract`), and concrete positive and negative witnesses.

**Main declarations**

- `Combinatorics.Grid`: `cuAdj`, `cuAdj_def`, `cuAdj_iff`, `cuAdj_symm`, `cuAdj_irrefl`, `cuAdj_iff_intLInfDist_eq_one_and_card_le`, `cuAdjGraph`, `cuAdjGraph_def`, `cuAdjGraph_adj`, `instDecidableRelCuAdjGraphAdj`, `cuAdjGraph_mono`, `cuAdjGraph_one_eq_intLatticeGraph`, `cuAdjGraph_eq_intStarGraph_of_le`, `intInterval`, `intInterval_def`, `mem_intInterval`, `intInterval_nonempty_iff`, `intInterval_finite`, `intIntervalIsoPathGraph`.
- `SimpleGraph` images & continuity: `DigitalImage`, `DigitalImage.ext`, `cuDigitalImage`, `intIntervalDigitalImage`, `intIntervalDigitalImage_connected`, `IsDigitalContinuous`, `isDigitalContinuous_def`, `isDigitalContinuous_iff_adjOrEq`, `isDigitalContinuous_iff_adjOrEq_of_adjOrEq`, `IsDigitalContinuous.adjOrEq`, `isDigitalContinuous_id`, `IsDigitalContinuous.comp`, `isDigitalContinuous_const`, `IsDigitalContinuous.preconnected_image`, `IsDigitalContinuous.connected_image`, `DigitalMap`, `DigitalMap.map_adjOrEq`, `DigitalMap.map_adjOrEq_of_adjOrEq`, `DigitalMap.isDigitalContinuous`, `DigitalMap.id`, `DigitalMap.comp`, `DigitalMap.const`, `Hom.toDigitalMap`, `DigitalMap.restrict`, `DigitalMap.subtypeVal`, `Iso.toDigitalMap`.
- `SimpleGraph` isomorphisms, paths & retractions: `IsDigitalIso`, `isDigitalIso_def`, `isDigitalIso_iff`, `isDigitalIso_iff_exists_iso`, `isDigitalIso_iff_bijective_and_adj_iff`, `Iso.isDigitalIso`, `DigitalPath`, `DigitalPath.toDigitalMap`, `DigitalPath.refl`, `DigitalPath.tail`, `DigitalPath.reverse`, `DigitalPath.concat`, `DigitalPath.concat_apply_le`, `DigitalPath.concat_apply_ge`, `DigitalPath.concat_assoc`, `Walk.toDigitalPath`, `DigitalPath.toWalk`, `reachable_iff_exists_digitalPath`, `preconnected_induce_iff_exists_digitalPath`, `IsDigitalRetraction`, `IsDigitalRetract`, `IsDigitalRetraction.isDigitalRetract`, `IsDigitalRetraction.idempotent`, `isDigitalRetract_iff_exists_endo`.
- Witnesses: `cuAdjGraph_two_one_vs_two_witness`, `isDigitalContinuous_pathGraph_proj_witness`, `not_isDigitalContinuous_jump_witness`, `intInterval_digitalImage_witness`.

**Literature-linked results**

- *theorem, close match* — `ℓ_∞` characterization of `c_u`-adjacency, integer interval path-graph isomorphism, Rosenfeld's `AdjOrEq` continuity theorem, path concatenation and walk extraction, and retraction properties. (81 declarations; Rosenfeld 1979; Rosenfeld 1986; Boxer 1999; Nogly & Schladt 1996)

**Sources**: [Herman 1996](https://doi.org/10.1007/978-1-4612-4136-2), *Geometry of Digital Spaces*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Rosenfeld 1979](https://doi.org/10.1080/00029890.1979.11994873), *Digital Topology*; [Rosenfeld 1986](https://doi.org/10.1016/0167-8655(86)90017-6), *Continuous functions on digital pictures*; [Boxer 1999](https://doi.org/10.1023/a:1008370600456), *A Classical Construction for the Digital Fundamental Group*; [Nogly & Schladt 1996](https://doi.org/10.1006/cviu.1996.0029), *Digital Topology on Graphs*


### Cycle Rotations, Homotopy Rigidity, and $\Psi$-Isolation

`PaperLib.Combinatorics.DigitalTopology.CycleRotation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DigitalTopology/CycleRotation.lean) · 12 public theorems · 1 definitions · 378 lines

Reusable digital topology theory for rotations on cycle graphs `SimpleGraph.cycleGraph n`:

1. Bundled digital cycle rotations `SimpleGraph.cycleRotate n j` (`i ↦ i + j`), composition and identity laws (`cycleRotate_zero`, `cycleRotate_add`), injectivity (`cycleRotate_inj`), and pairwise digital homotopy (`cycleRotate_digitalHomotopic`).
2. Cycle Rotation Rigidity (`4 < n`): every digital self-map pointwise `AdjOrEq` to a rotation is itself a rotation (`SimpleGraph.DigitalMap.exists_rotate_of_adjOrEq_rotate`), and every digital self-map digitally homotopic to the identity is a rotation (`SimpleGraph.DigitalMap.exists_rotate_of_digitalHomotopic_id`).
3. $\Psi$-isolation of distinct rotations (`4 < n`): distinct rotations fail the Lupton–Oprea– Scoville $\Psi$-adjacency condition (`SimpleGraph.not_psiAdj_cycleRotate_of_ne`), and any finite $\Psi$-chain starting at `cycleRotate n j` is constant (`SimpleGraph.eq_of_psiChain_cycleRotate`).
4. Sharpness witness at `n = 4` (`SimpleGraph.not_exists_rotate_of_digitalHomotopic_id_four_witness`): on `cycleGraph 4`, `![1, 1, 2, 2]` is `1`-step digitally homotopic to `id` yet is not a rotation.

**Main declarations**

- `SimpleGraph.cycleRotate`, `SimpleGraph.cycleRotate_def`, `SimpleGraph.cycleRotate_apply`, `SimpleGraph.cycleRotate_zero`, `SimpleGraph.cycleRotate_add`, `SimpleGraph.cycleRotate_inj`, `SimpleGraph.cycleRotate_digitalHomotopic`.
- `SimpleGraph.DigitalMap.exists_rotate_of_adjOrEq_rotate`, `SimpleGraph.DigitalMap.exists_rotate_of_digitalHomotopic_id`.
- `SimpleGraph.not_psiAdj_cycleRotate_of_ne`, `SimpleGraph.DigitalMap.eq_cycleRotate_of_psiAdj`, `SimpleGraph.eq_of_psiChain_cycleRotate`.
- `SimpleGraph.not_exists_rotate_of_digitalHomotopic_id_four_witness`.

**Literature-linked results**

- *theorem, close match* — Pairwise digital homotopy of cycle rotations, rotation rigidity of maps homotopic to the identity on `C_n` for `n > 4`, `Ψ`-isolation of distinct rotations, and `C_4` sharpness. (12 declarations; Lupton, Oprea & Scoville 2021; Boxer 1999; Boxer 2005)

**Sources**: [Herman 1996](https://doi.org/10.1007/978-1-4612-4136-2), *Geometry of Digital Spaces*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Lupton, Oprea & Scoville 2021](https://doi.org/10.1007/s00454-021-00336-x), *Homotopy Theory in Digital Topology*; [Boxer 1999](https://doi.org/10.1023/a:1008370600456), *A Classical Construction for the Digital Fundamental Group*; [Boxer 2005](https://doi.org/10.1007/s10851-005-4780-y), *Properties of Digital Homotopy*


### Digital Function Graphs: Pointwise and Strong Function Spaces, Homotopy, and Retractions

`PaperLib.Combinatorics.DigitalTopology.FunctionGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DigitalTopology/FunctionGraph.lean) · 68 public theorems · 31 definitions · 1,096 lines

Reusable Layer-3 theory of digital function graphs `(Y^X, \Phi)` and `(Y^X, \Psi)` on bundled digitally continuous maps `SimpleGraph.DigitalMap G H` over arbitrary simple graphs:

1. Pointwise ($\Phi$-)adjacency `SimpleGraph.phiAdj` / `SimpleGraph.phiGraph` and strong ($\Psi$-)adjacency `SimpleGraph.psiAdj` / `SimpleGraph.psiGraph`, their `AdjOrEq` characterizations, graph inclusion `SimpleGraph.psiGraph_le_phiGraph`, and induced graph isomorphism `SimpleGraph.Iso.phiGraph`.
2. One-step and multi-step homotopy characterizations in function graphs (`SimpleGraph.oneStep_iff_phiGraph_adjOrEq`, `SimpleGraph.digitalHomotopic_iff_reachable_phiGraph`, `SimpleGraph.oneStep_strong_iff_psiGraph_adjOrEq`, `SimpleGraph.strongDigitalHomotopic_iff_reachable_psiGraph`), induced-subgraph identification `SimpleGraph.phiGraphInduceIso`, induced retractions (`SimpleGraph.IsDigitalRetraction.phiGraph`, `SimpleGraph.IsDigitalRetract.phiGraph`), and hyperspace compatibility `SimpleGraph.phiGraph_adjOrEq_hyperspace`.
3. Postcomposition and precomposition maps (`DigitalMap.postcompPhi`, `DigitalMap.precompPhi`), homotopy pushforwards, fixed-exponent and endomorphism homotopy-equivalence transfers (`IsDigitalHomotopyEquiv.endoPhi`, `IsPointedDigitalHomotopyEquiv.endoPhi`, `IsStrongDigitalHomotopyEquiv.postcompPhi`, `IsPointedStrongDigitalHomotopyEquiv.postcompPhi`, `IsStrongDigitalHomotopyEquiv.endoPsi`, `IsPointedStrongDigitalHomotopyEquiv.endoPsi`), and endomorphism contractibility preservation (`IsDigitalContractible.endoPhi`, `IsStrongDigitalContractible.endoPhi`, `IsPointedDigitalContractible.endoPhi`, `IsPointedStrongDigitalContractible.endoPhi`).
4. Concrete witnesses: `SimpleGraph.phiGraph_vs_psiGraph_pathGraph_three_witness` separating `psiGraph` from `phiGraph` on `pathGraph 3`, and `SimpleGraph.not_isStrongDigitalHomotopyEquiv_endoPhi_witness` showing on finite connected $c_1$-digital images in $\mathbb{Z}^2$ that pointed strong digital homotopy equivalence of $G$ and $H$ does not imply strong digital homotopy equivalence of `phiGraph G G` and `phiGraph H H`.

**Main declarations**

- Function graphs: `phiAdj`, `phiGraph`, `phiGraph_def`, `phiGraph_adj`, `phiGraph_adjOrEq_iff`, `psiAdj`, `psiGraph`, `psiGraph_def`, `psiGraph_adj`, `psiGraph_adjOrEq_iff`, `psiGraph_le_phiGraph`, `Iso.phiGraph`.
- Homotopy, induced subgraphs, retractions & hyperspaces: `oneStep_iff_phiGraph_adjOrEq`, `digitalHomotopic_iff_reachable_phiGraph`, `digitalHomotopic_iff_connectedComponentMk_phiGraph_eq`, `oneStep_strong_iff_psiGraph_adjOrEq`, `strongDigitalHomotopic_iff_reachable_psiGraph`, `strongDigitalHomotopic_iff_connectedComponentMk_psiGraph_eq`, `phiGraphInduceIso`, `DigitalMap.phiGraphRetraction`, `IsDigitalRetraction.postcompPhi_fix`, `IsDigitalRetraction.phiGraph`, `IsDigitalRetract.phiGraph`, `phiGraph_adjOrEq_hyperspace`.
- Composition & homotopy preservation: `DigitalMap.postcompPhi`, `DigitalMap.precompPhi`, `DigitalHomotopy.postcompPhi`, `DigitalHomotopy.IsPointed.postcompPhi`, `DigitalHomotopy.precompPhi`, `StrongDigitalHomotopy.postcompPhi`, `StrongDigitalHomotopy.IsPointed.postcompPhi`, `DigitalHomotopic.postcompPhi`, `StrongDigitalHomotopic.postcompPhi`, `PointedDigitalHomotopic.postcompPhi`, `PointedStrongDigitalHomotopic.postcompPhi`, `IsDigitalHomotopyEquiv.postcompPhi`, `IsStrongDigitalHomotopyEquiv.postcompPhi`, `IsPointedDigitalHomotopyEquiv.postcompPhi`, `IsPointedStrongDigitalHomotopyEquiv.postcompPhi`, `IsDigitalHomotopyEquiv.endoPhi`, `IsPointedDigitalHomotopyEquiv.endoPhi`, `IsStrongDigitalHomotopyEquiv.endoPsi`, `IsPointedStrongDigitalHomotopyEquiv.endoPsi`, `IsStrongDigitalHomotopyEquiv.endoPhi_of_contractible`, `IsPointedStrongDigitalHomotopyEquiv.endoPhi_of_contractible`, `IsDigitalContractible.endoPhi`, `IsStrongDigitalContractible.endoPhi`, `IsPointedDigitalContractible.endoPhi`, `IsPointedStrongDigitalContractible.endoPhi`.
- Witnesses: `pathGraphThreeClampSucc`, `phiGraph_vs_psiGraph_pathGraph_three_witness`, `not_isStrongDigitalHomotopyEquiv_endoPhi_witness`.

**Literature-linked results**

- *theorem, close match* — Spanning subgraph inclusion `Ψ(G, H) <= Φ(G, H)` with strict `P_3` witness, reachability characterizations of standard and strong digital homotopy, induced retractions, and functoriality. (68 declarations; Lupton, Oprea & Scoville 2021; Boxer 2005)

**Sources**: [Herman 1996](https://doi.org/10.1007/978-1-4612-4136-2), *Geometry of Digital Spaces*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Lupton, Oprea & Scoville 2021](https://doi.org/10.1007/s00454-021-00336-x), *Homotopy Theory in Digital Topology*; [Boxer 2005](https://doi.org/10.1007/s10851-005-4780-y), *Properties of Digital Homotopy*


### Digital Topology Homotopy: Homotopies, Contractibility, and Deformation Retractions

`PaperLib.Combinatorics.DigitalTopology.Homotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DigitalTopology/Homotopy.lean) · 171 public theorems · 37 definitions · 1,264 lines

Reusable Layer-3 foundations for digital homotopy theory on simple graphs (`SimpleGraph V`):

1. Digital homotopies (`SimpleGraph.DigitalHomotopy`) and strong digital homotopies (`SimpleGraph.StrongDigitalHomotopy`) with time/space slices (`atTime`, `atPoint`), basepoint fixation (`IsPointed`), strong-product characterization (`toStrongProdDigitalMap`), `refl`, `symm`, `trans`, `compLeft`, `compRight`, and `ofOneStep`.
2. Homotopy relations (`DigitalHomotopic`, `StrongDigitalHomotopic`, `PointedDigitalHomotopic`, `PointedStrongDigitalHomotopic`), `oneStep_iff_adjOrEq`, homotopy equivalences (`IsDigitalHomotopyEquiv`, `IsStrongDigitalHomotopyEquiv`, `IsPointedDigitalHomotopyEquiv`, `IsPointedStrongDigitalHomotopyEquiv`), contractibility (`IsDigitalContractible`, `IsStrongDigitalContractible`, `IsPointedDigitalContractible`, `IsPointedStrongDigitalContractible`) with equivalences to `(⊥ : SimpleGraph Unit)`, and deformation retractions (`IsDigitalDeformRetraction`, `IsStrongHtpyDeformRetraction`, `IsFixedDeformRetraction`, `IsStrongFixedDeformRetraction`).
3. Witness: `pathGraph_three_contractible_witness` (pointed strong contractibility and fixed deformation retraction of `pathGraph 3`).

**Main declarations**

- `DigitalHomotopy`, `DigitalHomotopy.atTime`, `DigitalHomotopy.atPoint`, `DigitalHomotopy.IsPointed`, `DigitalHomotopy.refl`, `DigitalHomotopy.symm`, `DigitalHomotopy.trans`, `DigitalHomotopy.compLeft`, `DigitalHomotopy.compRight`, `DigitalHomotopy.ofOneStep`, `StrongDigitalHomotopy`, `StrongDigitalHomotopy.toDigitalHomotopy`, `StrongDigitalHomotopy.toStrongProdDigitalMap`, `StrongDigitalHomotopy.IsPointed`, `StrongDigitalHomotopy.refl`, `StrongDigitalHomotopy.symm`, `StrongDigitalHomotopy.trans`, `StrongDigitalHomotopy.compLeft`, `StrongDigitalHomotopy.compRight`.
- `DigitalHomotopic`, `StrongDigitalHomotopic`, `PointedDigitalHomotopic`, `PointedStrongDigitalHomotopic`, `oneStep_iff_adjOrEq`, `IsDigitalHomotopyEquiv`, `IsStrongDigitalHomotopyEquiv`, `IsPointedDigitalHomotopyEquiv`, `IsPointedStrongDigitalHomotopyEquiv`, `IsDigitalContractible`, `IsStrongDigitalContractible`, `IsPointedDigitalContractible`, `IsPointedStrongDigitalContractible`, `isDigitalContractible_iff_homotopyEquiv_unit`, `isStrongDigitalContractible_iff_strongHomotopyEquiv_unit`, `isPointedDigitalContractible_iff_pointedHomotopyEquiv_unit`, `isPointedStrongDigitalContractible_iff_pointedStrongHomotopyEquiv_unit`, `IsDigitalDeformRetraction`, `IsStrongHtpyDeformRetraction`, `IsFixedDeformRetraction`, `IsStrongFixedDeformRetraction`, `pathGraph_three_contractible_witness`.

**Literature-linked results**

- *theorem, close match* — Equivalence-relation and composition laws for digital homotopy, strong-product characterization `G boxtimes P_{m+1}`, unit-graph contractibility equivalence, and `P_3` contractibility witness. (171 declarations; Boxer 1999; Boxer 2005; Lupton, Oprea & Scoville 2021; Kong 1989)

**Sources**: [Herman 1996](https://doi.org/10.1007/978-1-4612-4136-2), *Geometry of Digital Spaces*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Boxer 1999](https://doi.org/10.1023/a:1008370600456), *A Classical Construction for the Digital Fundamental Group*; [Boxer 2005](https://doi.org/10.1007/s10851-005-4780-y), *Properties of Digital Homotopy*; [Lupton, Oprea & Scoville 2021](https://doi.org/10.1007/s00454-021-00336-x), *Homotopy Theory in Digital Topology*; [Kong 1989](https://doi.org/10.1016/0097-8493(89)90058-7), *A digital fundamental group*


### Digital Hyperspaces: Nonempty Finite Subsets, Hyperspace Graphs, Induced Maps, and Retractions

`PaperLib.Combinatorics.DigitalTopology.Hyperspace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DigitalTopology/Hyperspace.lean) · 106 public theorems · 22 definitions · 990 lines

Reusable Layer-3 foundations for digital hyperspaces `(2^X, \kappa')` and connected digital hyperspaces `K(X, \kappa')` over arbitrary simple graphs `SimpleGraph V`:

1. Nonempty finite subsets `SimpleGraph.NonemptyFinset V` (membership, extensionality, `toSet`, `singleton`, `image`, `union`, `insert`, `card`, `subtype`, canonical instances, and `SimpleGraph.card_nonemptyFinset`).
2. Digital hyperspaces `SimpleGraph.hyperspaceGraph` and `SimpleGraph.connectedHyperspace` with `AdjOrEq`, singleton, pair, and union characterizations.
3. Induced hyperspace maps, characterizations of digital continuity and isomorphism, bundled `DigitalMap` functoriality, induced-subgraph isomorphisms, and retraction preservation.
4. Concrete cardinality and `pathGraph 3` hyperspace witnesses.

**Main declarations**

- `NonemptyFinset`, `NonemptyFinset.ext`, `NonemptyFinset.toSet`, `NonemptyFinset.singleton`, `NonemptyFinset.image`, `NonemptyFinset.union`, `NonemptyFinset.insert`, `NonemptyFinset.card`, `NonemptyFinset.subtype`, `card_nonemptyFinset`.
- `hyperspaceAdj`, `hyperspaceGraph`, `hyperspaceGraph_def`, `hyperspaceGraph_adj`, `hyperspaceGraph_adjOrEq_iff`, `hyperspaceGraph_singleton_adj_iff`, `hyperspaceGraph_singleton_adjOrEq_iff`.
- `connectedSubset`, `mem_connectedSubset_iff`, `singleton_mem_connectedSubset`, `pair_mem_connectedSubset_of_adj`, `union_mem_connectedSubset_of_adjOrEq`, `connectedHyperspace`, `connectedHyperspace_def`, `connectedHyperspace_adj`, `connectedHyperspace_adjOrEq_iff`.
- `hyperspaceMapFun`, `isDigitalContinuous_hyperspaceMapFun_iff`, `IsDigitalContinuous.hyperspaceMapFun_mem_connectedSubset`, `DigitalMap.hyperspaceMapFun_mem_connectedSubset`, `isDigitalContinuous_connectedHyperspaceMapFun_iff`, `DigitalMap.hyperspaceMap`, `DigitalMap.connectedHyperspaceMap`, `hyperspaceMap_id`, `hyperspaceMap_comp`, `connectedHyperspaceMap_id`, `connectedHyperspaceMap_comp`, `Iso.hyperspace`, `Iso.connectedHyperspace`, `isDigitalIso_hyperspaceMapFun_iff`, `isDigitalIso_connectedHyperspaceMapFun_iff`, `image_subtypeVal_mem_connectedSubset_iff`, `hyperspaceInduceIso`, `connectedHyperspaceInduceIso`, `DigitalMap.hyperspaceRetraction`, `DigitalMap.connectedHyperspaceRetraction`, `IsDigitalRetraction.hyperspace`, `IsDigitalRetraction.connectedHyperspace`, `IsDigitalRetract.hyperspace`, `IsDigitalRetract.connectedHyperspace`, `IsDigitalRetraction.hyperspaceMap_fix`, `IsDigitalRetraction.connectedHyperspaceMap_fix`.
- `nonemptyFinset_fin_three_card_witness`, `hyperspaceGraph_pathGraph_three_witness`.

**Literature-linked results**

- *theorem, close match* — Cardinality `2^n - 1`, singleton isometric embedding, functoriality of induced digital maps, preservation of digital isomorphisms and retractions, and `P_3` hyperspace witnesses. (106 declarations; Lupton, Oprea & Scoville 2021; Boxer 1999; Rosenfeld 1986)

**Sources**: [Herman 1996](https://doi.org/10.1007/978-1-4612-4136-2), *Geometry of Digital Spaces*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Lupton, Oprea & Scoville 2021](https://doi.org/10.1007/s00454-021-00336-x), *Homotopy Theory in Digital Topology*; [Rosenfeld 1986](https://doi.org/10.1016/0167-8655(86)90017-6), *Continuous functions on digital pictures*; [Nogly & Schladt 1996](https://doi.org/10.1006/cviu.1996.0029), *Digital Topology on Graphs*; [Boxer 1999](https://doi.org/10.1023/a:1008370600456), *A Classical Construction for the Digital Fundamental Group*


### Connectedness in Digital Hyperspaces

`PaperLib.Combinatorics.DigitalTopology.HyperspaceConnectivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DigitalTopology/HyperspaceConnectivity.lean) · 17 public theorems · 0 definitions · 473 lines

Reusable Layer-3 connectedness theory for connected digital hyperspaces `K(X, \kappa')` (`SimpleGraph.connectedHyperspace`) over arbitrary simple graphs `SimpleGraph V`:

1. Amalgamation connectedness and vertex-level reachability (`preconnected_biUnion_of_preconnected_connectedHyperspace`, `connected_biUnion_of_connected_connectedHyperspace`, `reachable_of_reachable_connectedHyperspace`) and separation of distinct components (`not_reachable_connectedHyperspace_of_ne_component`).
2. Walks from singletons inside induced connected subsets and to the full vertex set (`univ_mem_connectedSubset`, `exists_walk_to_univ_connectedHyperspace`, `exists_walk_singleton_within_connectedHyperspace`, `exists_walk_singleton_connectedHyperspace`), connectedness for finite and arbitrary graphs (`connected_connectedHyperspace_of_finite`, `preconnected_connectedHyperspace_of_preconnected`, `preconnected_connectedHyperspace_iff`, `connected_connectedHyperspace_iff`), and connected-component decomposition (`connected_connectedHyperspace_induce_supp`, `connectedComponent_supp_connectedHyperspace`).
3. Disconnecting sets (`not_preconnected_connectedHyperspace_sdiff_of_not_preconnected_sdiff`) and concrete positive and negative witnesses (`connectedHyperspace_pathGraph_three_witness`, `not_connected_connectedHyperspace_bot_two_witness`).

**Main declarations**

- `preconnected_biUnion_of_preconnected_connectedHyperspace`, `connected_biUnion_of_connected_connectedHyperspace`, `reachable_of_reachable_connectedHyperspace`, `not_reachable_connectedHyperspace_of_ne_component`.
- `univ_mem_connectedSubset`, `exists_walk_to_univ_connectedHyperspace`, `exists_walk_singleton_within_connectedHyperspace`, `exists_walk_singleton_connectedHyperspace`.
- `connected_connectedHyperspace_of_finite`, `preconnected_connectedHyperspace_of_preconnected`, `connected_connectedHyperspace_induce_supp`, `connectedComponent_supp_connectedHyperspace`, `preconnected_connectedHyperspace_iff`, `connected_connectedHyperspace_iff`.
- `not_preconnected_connectedHyperspace_sdiff_of_not_preconnected_sdiff`.
- `connectedHyperspace_pathGraph_three_witness`, `not_connected_connectedHyperspace_bot_two_witness`.

**Literature-linked results**

- *theorem, close match* — Amalgamation connectedness, component separation, walks to the full vertex set, equivalence of connectedness between `G` and `connectedHyperspace G`, and disconnecting-set transfer. (17 declarations; Lupton, Oprea & Scoville 2021; Rosenfeld 1979; Nogly & Schladt 1996)

**Sources**: [Herman 1996](https://doi.org/10.1007/978-1-4612-4136-2), *Geometry of Digital Spaces*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Lupton, Oprea & Scoville 2021](https://doi.org/10.1007/s00454-021-00336-x), *Homotopy Theory in Digital Topology*; [Rosenfeld 1979](https://doi.org/10.1080/00029890.1979.11994873), *Digital Topology*; [Nogly & Schladt 1996](https://doi.org/10.1006/cviu.1996.0029), *Digital Topology on Graphs*


### Digital Hyperspace Homotopy: Induced Homotopies, Contractibility, and Deformation Retractions

`PaperLib.Combinatorics.DigitalTopology.HyperspaceHomotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DigitalTopology/HyperspaceHomotopy.lean) · 71 public theorems · 6 definitions · 968 lines

Reusable Layer-3 foundations transferring digital homotopies, homotopy equivalences, contractibility, and deformation retractions from simple graphs `SimpleGraph V` to their full digital hyperspaces `G.hyperspaceGraph` (`NonemptyFinset V`) and connected digital hyperspaces `G.connectedHyperspace` (`G.connectedSubset`):

1. Induced homotopies `DigitalHomotopy.hyperspace`, `DigitalHomotopy.connectedHyperspace`, `StrongDigitalHomotopy.hyperspace`, and `StrongDigitalHomotopy.connectedHyperspace`, together with time-slice, reflexivity, symmetry, transitivity, and basepoint-preservation APIs (`DigitalHomotopy.IsPointed.hyperspace`, `DigitalHomotopy.IsPointed.connectedHyperspace`, `StrongDigitalHomotopy.IsPointed.hyperspace`, `StrongDigitalHomotopy.IsPointed.connectedHyperspace`).
2. Transfer of homotopy relations (`DigitalHomotopic.hyperspace`, `DigitalHomotopic.connectedHyperspace`, `StrongDigitalHomotopic.hyperspace`, `StrongDigitalHomotopic.connectedHyperspace`, `PointedDigitalHomotopic.hyperspace`, `PointedDigitalHomotopic.connectedHyperspace`, `PointedStrongDigitalHomotopic.hyperspace`, `PointedStrongDigitalHomotopic.connectedHyperspace`).
3. Functoriality on constant digital maps (`hyperspaceMap_const`, `connectedHyperspaceMap_const`) and transfer of homotopy equivalences and contractibility (`IsDigitalHomotopyEquiv.hyperspace`, `IsDigitalHomotopyEquiv.connectedHyperspace`, `IsStrongDigitalHomotopyEquiv.hyperspace`, `IsStrongDigitalHomotopyEquiv.connectedHyperspace`, `IsPointedDigitalHomotopyEquiv.hyperspace`, `IsPointedDigitalHomotopyEquiv.connectedHyperspace`, `IsPointedStrongDigitalHomotopyEquiv.hyperspace`, `IsPointedStrongDigitalHomotopyEquiv.connectedHyperspace`, `IsDigitalContractible.hyperspace`, `IsDigitalContractible.connectedHyperspace`, `IsStrongDigitalContractible.hyperspace`, `IsStrongDigitalContractible.connectedHyperspace`, `IsPointedDigitalContractible.hyperspace`, `IsPointedDigitalContractible.connectedHyperspace`, `IsPointedStrongDigitalContractible.hyperspace`, `IsPointedStrongDigitalContractible.connectedHyperspace`).
4. Transfer of digital deformation retractions (`IsDigitalDeformRetraction.hyperspace`, `IsDigitalDeformRetraction.connectedHyperspace`, `IsStrongHtpyDeformRetraction.hyperspace`, `IsStrongHtpyDeformRetraction.connectedHyperspace`, `IsFixedDeformRetraction.hyperspace`, `IsFixedDeformRetraction.connectedHyperspace`, `IsStrongFixedDeformRetraction.hyperspace`, `IsStrongFixedDeformRetraction.connectedHyperspace`) onto subsets contained in `Y`.
5. Concrete witness `pathGraph_three_hyperspace_contractible_witness` on `pathGraph 3`.

**Main declarations**

- Induced homotopies & basepoints: `DigitalHomotopy.hyperspace`, `DigitalHomotopy.hyperspace_trans`, `DigitalHomotopy.connectedHyperspace`, `DigitalHomotopy.connectedHyperspace_trans`, `DigitalHomotopy.IsPointed.hyperspace`, `DigitalHomotopy.IsPointed.connectedHyperspace`, `DigitalHomotopy.hyperspace_isPointed_of_forall`, `DigitalHomotopy.connectedHyperspace_isPointed_of_forall`, `StrongDigitalHomotopy.hyperspace`, `StrongDigitalHomotopy.hyperspace_trans`, `StrongDigitalHomotopy.connectedHyperspace`, `StrongDigitalHomotopy.connectedHyperspace_trans`, `StrongDigitalHomotopy.IsPointed.hyperspace`, `StrongDigitalHomotopy.IsPointed.connectedHyperspace`, `StrongDigitalHomotopy.hyperspace_isPointed_of_forall`, `StrongDigitalHomotopy.connectedHyperspace_isPointed_of_forall`.
- Homotopy relations: `DigitalHomotopic.hyperspace`, `DigitalHomotopic.connectedHyperspace`, `StrongDigitalHomotopic.hyperspace`, `StrongDigitalHomotopic.connectedHyperspace`, `PointedDigitalHomotopic.hyperspace`, `PointedDigitalHomotopic.connectedHyperspace`, `PointedStrongDigitalHomotopic.hyperspace`, `PointedStrongDigitalHomotopic.connectedHyperspace`.
- Equivalences & contractibility: `hyperspaceMap_const`, `connectedHyperspaceMap_const`, `IsDigitalHomotopyEquiv.hyperspace`, `IsDigitalHomotopyEquiv.connectedHyperspace`, `IsStrongDigitalHomotopyEquiv.hyperspace`, `IsStrongDigitalHomotopyEquiv.connectedHyperspace`, `IsPointedDigitalHomotopyEquiv.hyperspace`, `IsPointedDigitalHomotopyEquiv.connectedHyperspace`, `IsPointedStrongDigitalHomotopyEquiv.hyperspace`, `IsPointedStrongDigitalHomotopyEquiv.connectedHyperspace`, `IsDigitalContractible.hyperspace`, `IsDigitalContractible.connectedHyperspace`, `IsStrongDigitalContractible.hyperspace`, `IsStrongDigitalContractible.connectedHyperspace`, `IsPointedDigitalContractible.hyperspace`, `IsPointedDigitalContractible.connectedHyperspace`, `IsPointedStrongDigitalContractible.hyperspace`, `IsPointedStrongDigitalContractible.connectedHyperspace`.
- Deformation retractions & witness: `subtypeVal_comp_hyperspaceRetraction`, `subtypeVal_comp_connectedHyperspaceRetraction`, `IsDigitalDeformRetraction.hyperspace`, `IsDigitalDeformRetraction.connectedHyperspace`, `IsStrongHtpyDeformRetraction.hyperspace`, `IsStrongHtpyDeformRetraction.connectedHyperspace`, `IsFixedDeformRetraction.hyperspace`, `IsFixedDeformRetraction.connectedHyperspace`, `IsStrongFixedDeformRetraction.hyperspace`, `IsStrongFixedDeformRetraction.connectedHyperspace`, `pathGraph_three_hyperspace_contractible_witness`.

**Literature-linked results**

- *theorem, close match* — Basepoint preservation and functorial transfer of digital homotopy equivalences, contractibility, and deformation retractions from `G` to `hyperspaceGraph G` and `connectedHyperspace G`. (71 declarations; Lupton, Oprea & Scoville 2021; Boxer 1999; Boxer 2005)

**Sources**: [Herman 1996](https://doi.org/10.1007/978-1-4612-4136-2), *Geometry of Digital Spaces*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Lupton, Oprea & Scoville 2021](https://doi.org/10.1007/s00454-021-00336-x), *Homotopy Theory in Digital Topology*; [Boxer 1999](https://doi.org/10.1023/a:1008370600456), *A Classical Construction for the Digital Fundamental Group*; [Boxer 2005](https://doi.org/10.1007/s10851-005-4780-y), *Properties of Digital Homotopy*


### Cycles, Extended Circumference, Domination, and Diameter in Digital Hyperspaces

`PaperLib.Combinatorics.DigitalTopology.HyperspaceInvariants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DigitalTopology/HyperspaceInvariants.lean) · 26 public theorems · 2 definitions · 639 lines

Flags: 1 formalization caveat

Graph invariants for full digital hyperspaces `(2^X, \kappa')` (`SimpleGraph.hyperspaceGraph`) and connected digital hyperspaces `K(X, \kappa')` (`SimpleGraph.connectedHyperspace`) over simple graphs `SimpleGraph V`:

1. Extended circumference `SimpleGraph.ecircumference` valued in `ℕ∞` (dual to Mathlib's `SimpleGraph.egirth`), avoiding unbounded-supremum truncation on infinite graphs, together with acyclicity characterization (`ecircumference_eq_zero_iff`, `ecircumference_eq_zero_of_isAcyclic`), finite vertex-cardinality upper bounds and attainment (`ecircumference_le_natCard`, `ecircumference_ne_top_of_finite`, `exists_isCycle_length_eq_ecircumference_of_finite`), subgraph-containment monotonicity (`IsContained.ecircumference_le`), and graph-isomorphism invariance (`Iso.ecircumference_eq`).
2. Existence of `3`-cycles and `6`-cycles in `SimpleGraph.connectedHyperspace` (`exists_isCycle_length_three_connectedHyperspace_iff`, `egirth_connectedHyperspace_eq_three_iff`, `girth_connectedHyperspace_eq_three_iff`, `exists_isCycle_length_six_connectedHyperspace`), non-adjacency of singletons for non-adjacent vertices (`not_connectedHyperspace_adj_singletons_of_not_adj`), and the resulting lower bounds on `ecircumference` (`six_le_ecircumference_connectedHyperspace`, `six_le_toNat_ecircumference_connectedHyperspace`).
3. Reflexive-adjacency characterization of dominating sets (`isDominatingSet_iff_forall_exists_adjOrEq`) and the equivalence between dominating `G` by `D` and dominating `G.hyperspaceGraph` by `{ A : NonemptyFinset V | (A.toSet ∩ D).Nonempty }` (`hyperspaceGraph_isDominatingSet_iff`).
4. Distance, eccentricity, radius, and diameter bounds in `G.connectedHyperspace` (`connectedHyperspace_dist_le_add_eccent`, `diam_connectedHyperspace_lt`, `diam_connectedHyperspace_le`) together with the singleton boundary sharpness witness on `Fin 1` (`not_diam_connectedHyperspace_lt_singleton_witness`) and a joint concrete witness on `pathGraph 3` (`connectedHyperspace_invariants_pathGraph_three_witness`).

**Main declarations**

- `ecircumference`, `ecircumference_def`, `ecircumference_le_iff`, `Walk.IsCycle.length_le_ecircumference`, `ecircumference_eq_zero_iff`, `ecircumference_eq_zero_of_isAcyclic`, `three_le_ecircumference`, `ecircumference_le_natCard`, `ecircumference_ne_top_of_finite`, `natCast_toNat_ecircumference_of_finite`, `exists_isCycle_length_eq_ecircumference_of_finite`, `IsContained.ecircumference_le`, `Iso.ecircumference_eq`.
- `exists_isCycle_length_three_connectedHyperspace_iff`, `egirth_connectedHyperspace_eq_three_iff`, `girth_connectedHyperspace_eq_three_iff`, `not_connectedHyperspace_adj_singletons_of_not_adj`, `exists_isCycle_length_six_connectedHyperspace`, `six_le_ecircumference_connectedHyperspace`, `six_le_toNat_ecircumference_connectedHyperspace`.
- `isDominatingSet_iff_forall_exists_adjOrEq`, `hyperspaceGraph_isDominatingSet_iff`.
- `connectedHyperspace_dist_le_add_eccent`, `diam_connectedHyperspace_lt`, `diam_connectedHyperspace_le`, `not_diam_connectedHyperspace_lt_singleton_witness`.
- `connectedHyperspace_invariants_pathGraph_three_witness`.

**Literature-linked results**

- *theorem, close match* — Acyclicity and finite attainment properties of `ecircumference`, `3`-cycles and `6`-cycles in `connectedHyperspace G`, dominating-set characterizations, and diameter bounds. (26 declarations; Lupton, Oprea & Scoville 2021; Nogly & Schladt 1996)

**Sources**: [Herman 1996](https://doi.org/10.1007/978-1-4612-4136-2), *Geometry of Digital Spaces*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Lupton, Oprea & Scoville 2021](https://doi.org/10.1007/s00454-021-00336-x), *Homotopy Theory in Digital Topology*; [Nogly & Schladt 1996](https://doi.org/10.1006/cviu.1996.0029), *Digital Topology on Graphs*


