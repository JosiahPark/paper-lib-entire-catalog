# Topological Space

Area `PaperLib.Topology.TopologicalSpace` of DeepMind's PaperLib: 43 modules, 2,746 public theorems, 510 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Bases/BundledOpens` | 22 | Bundled Open Bases, Cartesian Products, and Functoriality |
| `Bases/ClosedSubbasis/Basic` | 42 | Closed-Subbasis Topologies: Definitions, Bases, and Separation |
| `Bases/ClosedSubbasis/Compactness` | 31 | Closed-Subbasis Compactness, Sobriety, and Disconnectedness |
| `Bases/ClosedSubbasis/Maps` | 14 | Maps Between Closed-Subbasis Spaces |
| `Bases/MultiplicativeBasis` | 31 | Multiplicative Topological Bases |
| `Bases/MultiplicativeClosure` | 31 | Multiplicative Basis Closure and Subbases |
| `Bases/OpenBasis` | 27 | Bundled Multiplicative Open Bases and Basis Coverages |
| `Basic/BarySubdivPrismHomotInterop/SubdivisionPrismBridge` | 63 | Singular Barycentric Subdivision and Telescopic Prism Chain Homotopy Bridge |
| `Basic/KuratowskiSpecialization/KuratowskiAlexandroffSobriety` | 73 | Kuratowski's 14-Set Theorem, Alexandroff Specialization, and Sobriety |
| `Basic/SimplicialNbhdRetractInterop/NeighborhoodEdgePath` | 111 | Open Simplicial Neighborhood, Barycentric Subdivision, and Edge-Path Bridge |
| `BishopSpace/Basic` | 175 | Bishop Neighborhood Spaces, Bishop Topologies, Morphisms, and Products |
| `BishopSpace/Constructions` | 58 | Induced, Relative, Product, and Pointwise Exponential Bishop Spaces |
| `BishopSpace/Neighborhood` | 139 | Positivity Neighborhoods, `F`-Complement, and Point Separation in Bishop Spaces |
| `BishopSpace/Setoid` | 108 | Bishop Sets (Bundled Setoids), Functions, Embeddings, and Subsets |
| `BishopSpace/SetoidTopology` | 133 | Bishop Topologies, Bishop Spaces, Inductive Closure, and Morphisms |
| `BishopSpace/SubgroupClosure` | 69 | Subgroup Closure, Normalizers, Centralizers, Open/Closed Subgroups, and Sharpness Witnesses |
| `BishopSpace/TopologicalGroup` | 173 | Bishop Topological Groups, Translations, Morphism Groups, and Real Homomorphisms |
| `BitopologicalSpace/Basic` | 143 | Bitopological Spaces, Pairwise Continuity, Paths, and Pairwise $P$-Spaces |
| `BitopologicalSpace/RegularOpen` | 99 | Bitopological Regular-Open Sets, Regularization, and Regular-Open Selection Principles |
| `BitopologicalSpace/Selection` | 37 | Bitopological Covering Families and Selection Principles |
| `BitopologicalSpace/Separation` | 53 | Bitopological Separation Axioms, Local Compactness, and Raghavan--Reilly's Theorem |
| `ComplementPolyhedralProduct/DiscreteCone` | 59 | Discrete Cones, Pair Homotopies, and Cube Boundary Spheres |
| `ComplementPolyhedralProduct/FlagAsphericity` | 6 | Flag Asphericity for Discrete-Cone Polyhedral Products |
| `ComplementPolyhedralProduct/UniversalCoverPair` | 2 | Universal-cover pair reduction for aspherical CW pairs |
| `EllentuckGalvinPrikry/CompletelyRamseyBaire` | 19 | Ellentuck Topology, Completely Ramsey Sets, and Galvin–Prikry Baire Corollaries |
| `GeneralizedTopology/Base` | 19 | Generalized Topology Bases, Canonical Extremes, and Homeomorphisms |
| `GeneralizedTopology/Basic` | 36 | Generalized Topological Spaces |
| `GeneralizedTopology/Continuity` | 18 | Continuity, Connectedness, and Separation for Generalized Topological Spaces |
| `GeneralizedTopology/Interior` | 22 | Generalized Interior Operator and Closure-Interior Duality |
| `GeneralizedTopology/Separation` | 45 | Separation Axioms and Convergence in Generalized Topological Spaces |
| `LoopHomotopyPullbackInterop/LoopPullbackOrient` | 74 | Loop-Space, Homotopy-Pullback, and Vector-Bundle Orientation Bridge |
| `Relational/Basic` | 110 | Relational Alexandroff Topologies, Reachability Closures, and the $wR_0$ Axiom |
| `Semitopology/Basic` | 116 | Semitopologies, Continuity, Topens, Separation, and Regularity |
| `Semitopology/Closure` | 124 | Closures, Closed Neighborhoods, Intertwinedness, and Regular Partitions in Semitopologies |
| `Semitopology/QuorumSets` | 44 | Nonempty Open Interiors, All-but-$f$-many Semitopologies, and $n$-Twined Quorum Spaces |
| `Sequences/FrechetUrysohn` | 73 | Pointwise, Strongly, and Strictly Fréchet–Urysohn Spaces and Strong $\alpha_4$-Spaces |
| `Sequences/InverseFiber` | 81 | Inverse Fiber Properties, Closed-Map Lifting, and Hausdorff Non-Regular Counterexamples |
| `Sequences/KappaFrechetUrysohn` | 69 | $\varkappa$-Fréchet–Urysohn, Strongly $\varkappa$-Fréchet–Urysohn, and Sequence Absorption |
| `Sequences/OmegaBase` | 71 | $\omega^{\omega}$-Bases, Gabriyelyan–Kąkol–Leiderman Slices, and Local $cs^*$-Character |
| `SimpleExtension/Basic` | 51 | Simple Extensions, Submaximal Spaces, and Maximal Topologies |
| `SimpleExtension/MaximalCompact` | 35 | Maximal Compact Topologies |
| `SimpleExtension/MaximalConnected` | 16 | Maximal Connected Topological Spaces and Simple Extensions |
| `SimpleExtension/Submaximal` | 24 | RO-Equivalence, RO-Maximality, Submaximal Spaces, and Resolvable Spaces |

### Bundled Open Bases, Cartesian Products, and Functoriality

`PaperLib.Topology.TopologicalSpace.Bases.BundledOpens` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalSpace/Bases/BundledOpens.lean) · 22 public theorems · 0 definitions · 293 lines

This module develops the theory of topological bases of bundled open sets (`TopologicalSpace.Opens.IsBasis`) on top of `TauCeti.Topology.Sets.Opens`. We establish the two-way characterization between unbundled topological bases (`TopologicalSpace.IsTopologicalBasis`) and bundled open bases, deduce second-countability transfers and countable basis extraction for `Opens.IsBasis`, equip `TopologicalSpace.Opens` with the heterogeneous Cartesian product `U ×ˢ V` (`SProd`), and prove functoriality under homeomorphisms (`Homeomorph.opensCongr`), inducing continuous pullbacks (`Opens.comap`), and binary products, together with concrete positive and negative witnesses on `ℤ`.

**Main declarations**

- `PaperLib.TopologicalSpace.isTopologicalBasis_iff_isBasis_opens`: a family of sets is a topological basis if and only if every member is open and the corresponding bundled opens form an `Opens.IsBasis`.
- `PaperLib.TopologicalSpace.Opens.isBasis_setOf_mem_iff_of_isOpen`: for a family of open sets, bundled open basis membership is equivalent to `IsTopologicalBasis`.
- `PaperLib.TopologicalSpace.Opens.IsBasis.secondCountableTopology`: a countable bundled open basis implies `SecondCountableTopology`.
- `PaperLib.TopologicalSpace.Opens.IsBasis.exists_countable`: every bundled open basis on a second-countable space admits a countable sub-basis.
- `PaperLib.TopologicalSpace.Opens.exists_countable_isBasis`: every second-countable space admits a countable bundled open basis excluding `⊥`.
- `PaperLib.TopologicalSpace.Opens.instSProd`: Cartesian product `U ×ˢ V : Opens (X × Y)` of bundled opens, with `PaperLib.TopologicalSpace.Opens.sprod_def`, `PaperLib.TopologicalSpace.Opens.coe_prod`, `PaperLib.TopologicalSpace.Opens.mem_prod`, `PaperLib.TopologicalSpace.Opens.top_prod_top`, `PaperLib.TopologicalSpace.Opens.bot_prod`, `PaperLib.TopologicalSpace.Opens.prod_bot`, `PaperLib.TopologicalSpace.Opens.prod_inf_prod`, and `PaperLib.TopologicalSpace.Opens.prod_mono`.
- `PaperLib.Homeomorph.isBasis_opensCongr_image` and `PaperLib.Homeomorph.isBasis_opensCongr_image_iff`: invariance of `Opens.IsBasis` under `Homeomorph.opensCongr`.
- `PaperLib.TopologicalSpace.Opens.IsBasis.comap_image_of_isInducing`: pullback of a bundled open basis along an inducing continuous map via `Opens.comap`.
- `PaperLib.TopologicalSpace.Opens.IsBasis.prod`: binary Cartesian product of bundled open bases.
- `PaperLib.TopologicalSpace.Opens.isBasis_singletons_int`, `PaperLib.TopologicalSpace.Opens.singletons_int_ne_univ`, `PaperLib.TopologicalSpace.Opens.exists_nontrivial_isBasis`, `PaperLib.TopologicalSpace.Opens.not_isBasis_pair_bot_top_int`, and `PaperLib.TopologicalSpace.Opens.exists_nontrivial_not_isBasis`: concrete non-vacuity and non-tautology witnesses on `ℤ`.

**Sources**: Engelking 1989, *General Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; Munkres 2000, *Topology*


### Closed-Subbasis Topologies: Definitions, Bases, and Separation

`PaperLib.Topology.TopologicalSpace.Bases.ClosedSubbasis.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalSpace/Bases/ClosedSubbasis/Basic.lean) · 42 public theorems · 5 definitions · 563 lines

This module introduces the topology generated by declaring a family `𝒮 : Set (Set X)` to be a closed subbasis (`PaperLib.TopologicalSpace.closedSubbasisTopology 𝒮`), constructs its generated closed basis of finite unions (`PaperLib.TopologicalSpace.closedBasisOfSubbasis 𝒮`) and dual open topological basis, computes singleton closures (`PaperLib.TopologicalSpace.closure_singleton_eq_sInter_of_closedSubbasis`) and specialization preorders (`PaperLib.TopologicalSpace.specializes_iff_of_closedSubbasis`), characterizes the $T_0$, $R_0$, and $T_1$ separation axioms, and provides canonical separation and subbasis witnesses on `Fin 2` and `CofiniteTopology`.

**Main declarations**

- `PaperLib.TopologicalSpace.closedSubbasisTopology`, `PaperLib.TopologicalSpace.closedSubbasisTopology_def`, `PaperLib.TopologicalSpace.closedSubbasisTopology_empty`, `PaperLib.TopologicalSpace.closedSubbasisTopology_univ`, `PaperLib.TopologicalSpace.closedSubbasisTopology_singleton_empty`, `PaperLib.TopologicalSpace.closedSubbasisTopology_singleton_univ`, `PaperLib.TopologicalSpace.closedSubbasisTopology_mono`, `PaperLib.TopologicalSpace.induced_closedSubbasisTopology`, `PaperLib.TopologicalSpace.isOpen_compl_of_mem_closedSubbasis`, `PaperLib.TopologicalSpace.isClosed_of_mem_closedSubbasis`, `PaperLib.TopologicalSpace.isClosed_sInter_of_closedSubbasis`, `PaperLib.TopologicalSpace.isClosed_sUnion_of_finite_closedSubbasis`: closed-subbasis topologies and basic open/closed/pullback calculus.
- `PaperLib.TopologicalSpace.closedBasisOfSubbasis`, `PaperLib.TopologicalSpace.closedBasisOfSubbasis_def`, `PaperLib.TopologicalSpace.mem_closedBasisOfSubbasis_iff`, `PaperLib.TopologicalSpace.empty_mem_closedBasisOfSubbasis`, `PaperLib.TopologicalSpace.subset_closedBasisOfSubbasis`, `PaperLib.TopologicalSpace.mem_closedBasisOfSubbasis_of_mem`, `PaperLib.TopologicalSpace.union_mem_closedBasisOfSubbasis`, `PaperLib.TopologicalSpace.sUnion_mem_closedBasisOfSubbasis`, `PaperLib.TopologicalSpace.isClosed_of_mem_closedBasisOfSubbasis`, `PaperLib.TopologicalSpace.inter_mem_closedBasisOfSubbasis`, `PaperLib.TopologicalSpace.inter_mem_closedBasisOfSubbasis_of_mem_inter`, `PaperLib.TopologicalSpace.isClosed_eq_sInter_closedBasisOfSubbasis`, `PaperLib.TopologicalSpace.closure_eq_sInter_closedBasisOfSubbasis`, `PaperLib.TopologicalSpace.isTopologicalBasis_compl_closedBasisOfSubbasis`: generated closed basis of finite unions and dual open topological basis.
- `PaperLib.TopologicalSpace.closure_singleton_eq_sInter_of_closedSubbasis`, `PaperLib.TopologicalSpace.specializes_iff_of_closedSubbasis`, `PaperLib.TopologicalSpace.inseparable_iff_of_closedSubbasis`, `PaperLib.TopologicalSpace.t0Space_iff_of_closedSubbasis`, `PaperLib.TopologicalSpace.r0Space_iff_of_closedSubbasis`, `PaperLib.TopologicalSpace.t1Space_iff_of_closedSubbasis`: singleton closures, specialization preorder, and separation characterizations.
- `PaperLib.TopologicalSpace.discreteFin2ClosedSubbasis`, `PaperLib.TopologicalSpace.mem_discreteFin2ClosedSubbasis_iff`, `PaperLib.TopologicalSpace.closedSubbasisTopology_discreteFin2ClosedSubbasis`, `PaperLib.TopologicalSpace.t1Space_fin2_discrete`, `PaperLib.TopologicalSpace.not_t0Space_withTopology_top_fin2`, `PaperLib.TopologicalSpace.cofiniteSingletons`, `PaperLib.TopologicalSpace.mem_cofiniteSingletons_iff`, `PaperLib.TopologicalSpace.cofiniteTopology_eq_closedSubbasisTopology`, `PaperLib.TopologicalSpace.t1Space_cofiniteTopology_of_closedSubbasis`, `PaperLib.TopologicalSpace.sierpinskiFin2Topology`, `PaperLib.TopologicalSpace.sierpinskiFin2Topology_def`, `PaperLib.TopologicalSpace.isClosed_sierpinskiFin2Topology_singleton_one`, `PaperLib.TopologicalSpace.topology_withTopology_sierpinskiFin2`, `PaperLib.TopologicalSpace.t0Space_sierpinskiFin2`, `PaperLib.TopologicalSpace.not_t1Space_sierpinskiFin2`: canonical subbasis and separation witnesses.

**Sources**: [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; Engelking 1989, *General Topology*; Willard 2004, *General topology*


### Closed-Subbasis Compactness, Sobriety, and Disconnectedness

`PaperLib.Topology.TopologicalSpace.Bases.ClosedSubbasis.Compactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalSpace/Bases/ClosedSubbasis/Compactness.lean) · 31 public theorems · 1 definitions · 613 lines

This module establishes compactness, sobriety, and disconnectedness criteria for closed-subbasis topologies (`PaperLib.TopologicalSpace.closedSubbasisTopology 𝒮`), building on `PaperLib.Topology.TopologicalSpace.Bases.ClosedSubbasis.Basic`:

1. Alexander's closed-subbasis compactness theorem in subset, space, and finite-intersection forms (`PaperLib.TopologicalSpace.isCompact_of_closedSubbasis`, `PaperLib.TopologicalSpace.compactSpace_of_closedSubbasis`, `PaperLib.TopologicalSpace.compactSpace_iff_closedSubbasis`, `PaperLib.TopologicalSpace.compactSpace_iff_closedSubbasis_fip`);
2. Closed-subbasis quasi-sobriety criteria (`PaperLib.TopologicalSpace.quasiSober_of_closedSubbasis`, `PaperLib.TopologicalSpace.quasiSober_iff_of_closedSubbasis`, `PaperLib.TopologicalSpace.quasiSober_iff_of_closedSubbasis_sInter`);
3. Strong disconnectedness (`PaperLib.TopologicalSpace.StronglyDisconnectedBy`) and its equivalence with failure of preconnectedness and connectedness for compact closed bases closed under binary intersections (see `PaperLib.TopologicalSpace.not_preconnectedSpace_iff_stronglyDisconnectedBy_of_compact_closedBasis` and `PaperLib.TopologicalSpace.not_preconnectedSpace_iff_stronglyDisconnectedBy_closedBasisOfSubbasis` below); and
4. Compactness, sobriety, connectedness, and disconnectedness sharpness witnesses on discrete and indiscrete `Fin 2`, `CofiniteTopology ℕ`, Sierpiński `Fin 2`, and discrete `Fin 3`.

**Main declarations**

- `PaperLib.TopologicalSpace.isCompact_of_closedSubbasis`, `PaperLib.TopologicalSpace.compactSpace_of_closedSubbasis`, `PaperLib.TopologicalSpace.compactSpace_iff_closedSubbasis`, `PaperLib.TopologicalSpace.compactSpace_iff_closedSubbasis_fip`: Alexander's closed-subbasis compactness theorems.
- `PaperLib.TopologicalSpace.quasiSober_of_closedSubbasis`, `PaperLib.TopologicalSpace.quasiSober_iff_of_closedSubbasis`, `PaperLib.TopologicalSpace.quasiSober_iff_of_closedSubbasis_sInter`: closed-subbasis quasi-sobriety criteria.
- `PaperLib.TopologicalSpace.StronglyDisconnectedBy`, `PaperLib.TopologicalSpace.stronglyDisconnectedBy_def`, `PaperLib.TopologicalSpace.stronglyDisconnectedBy_iff`, `PaperLib.TopologicalSpace.not_stronglyDisconnectedBy_empty`, `PaperLib.TopologicalSpace.stronglyDisconnectedBy_mono`, `PaperLib.TopologicalSpace.not_preconnectedSpace_of_stronglyDisconnectedBy`, `PaperLib.TopologicalSpace.not_preconnectedSpace_of_stronglyDisconnectedBy_of_closedSubbasis`, `PaperLib.TopologicalSpace.not_connectedSpace_of_stronglyDisconnectedBy`: strong disconnectedness and basic properties.
- Compact closed-basis partition equivalences: `PaperLib.TopologicalSpace.not_preconnectedSpace_iff_stronglyDisconnectedBy_of_compact_closedBasis` and `PaperLib.TopologicalSpace.not_connectedSpace_iff_stronglyDisconnectedBy_of_compact_closedBasis` for general compact closed bases, together with `PaperLib.TopologicalSpace.not_preconnectedSpace_iff_stronglyDisconnectedBy_closedBasisOfSubbasis` and `PaperLib.TopologicalSpace.not_connectedSpace_iff_stronglyDisconnectedBy_closedBasisOfSubbasis` for `closedBasisOfSubbasis`.
- `PaperLib.TopologicalSpace.stronglyDisconnectedBy_discreteFin2ClosedSubbasis`, `PaperLib.TopologicalSpace.not_connectedSpace_fin2_discrete`, `PaperLib.TopologicalSpace.compactSpace_withTopology_top_fin2`, `PaperLib.TopologicalSpace.connectedSpace_withTopology_top_fin2`, `PaperLib.TopologicalSpace.quasiSober_withTopology_top_fin2`, `PaperLib.TopologicalSpace.compactSpace_cofiniteTopology_of_closedSubbasis`, `PaperLib.TopologicalSpace.irreducibleSpace_cofiniteTopology_nat`, `PaperLib.TopologicalSpace.connectedSpace_cofiniteTopology_nat`, `PaperLib.TopologicalSpace.not_quasiSober_cofiniteTopology_nat`, `PaperLib.TopologicalSpace.quasiSober_sierpinskiFin2`, `PaperLib.TopologicalSpace.compactSpace_sierpinskiFin2`, `PaperLib.TopologicalSpace.connectedSpace_sierpinskiFin2`, `PaperLib.TopologicalSpace.exists_compact_not_preconnected_not_stronglyDisconnectedBy`: compactness, sobriety, connectedness, and disconnectedness sharpness witnesses.

**Sources**: Engelking 1989, *General Topology*; Willard 2004, *General topology*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A compendium of continuous lattices*; [Alexander 1939](https://doi.org/10.1073/pnas.25.6.296), *Ordered Sets, Complexes and the Problem of Compactification*


### Maps Between Closed-Subbasis Spaces

`PaperLib.Topology.TopologicalSpace.Bases.ClosedSubbasis.Maps` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalSpace/Bases/ClosedSubbasis/Maps.lean) · 14 public theorems · 0 definitions · 303 lines

This module develops closed-subbasis criteria for continuous maps, closed maps, closed embeddings, and dense-range maps on topologies generated by closed subbases (`PaperLib.TopologicalSpace.closedSubbasisTopology`), building on `PaperLib.Topology.TopologicalSpace.Bases.ClosedSubbasis.Basic`, together with sharp counterexamples demonstrating the necessity of the closed-range and closed-basis hypotheses:

1. Continuity via preimages of subbasic closed sets (`PaperLib.TopologicalSpace.continuous_iff_of_closedSubbasis`, `PaperLib.TopologicalSpace.continuous_of_closedSubbasis`, `PaperLib.TopologicalSpace.continuous_of_preimage_mem_closedSubbasis`);
2. Closed-map and closed-embedding criteria for injective maps (`PaperLib.TopologicalSpace.isClosedMap_of_injective_of_closedSubbasis`, `PaperLib.TopologicalSpace.isClosedMap_of_injective_of_closedSubbasis_of_univ_mem`, `PaperLib.TopologicalSpace.isClosedEmbedding_of_closedSubbasis`, `PaperLib.TopologicalSpace.isClosedEmbedding_of_closedSubbasis_of_univ_mem`);
3. Dense-range characterizations via `PaperLib.TopologicalSpace.closedBasisOfSubbasis` in general and via subbasic closed sets directly when the image is irreducible (`PaperLib.TopologicalSpace.dense_range_iff_of_closedSubbasis`, `PaperLib.TopologicalSpace.dense_range_iff_sInter_closedBasisOfSubbasis`, `PaperLib.TopologicalSpace.dense_range_iff_of_closedSubbasis_of_isIrreducible`, `PaperLib.TopologicalSpace.dense_range_iff_sInter_closedSubbasis_of_isIrreducible`, `PaperLib.TopologicalSpace.dense_range_iff_of_closedSubbasis_of_irreducibleSpace`); and
4. Sharpness witnesses (`PaperLib.TopologicalSpace.not_isClosedMap_some_cofiniteTopology` and `PaperLib.TopologicalSpace.exists_not_denseRange_forall_subbasis_eq_univ`).

**Main declarations**

- `PaperLib.TopologicalSpace.continuous_iff_of_closedSubbasis`, `PaperLib.TopologicalSpace.continuous_of_closedSubbasis`, `PaperLib.TopologicalSpace.continuous_of_preimage_mem_closedSubbasis`, `PaperLib.TopologicalSpace.isClosedMap_of_injective_of_closedSubbasis`, `PaperLib.TopologicalSpace.isClosedMap_of_injective_of_closedSubbasis_of_univ_mem`, `PaperLib.TopologicalSpace.isClosedEmbedding_of_closedSubbasis`, `PaperLib.TopologicalSpace.isClosedEmbedding_of_closedSubbasis_of_univ_mem`, `PaperLib.TopologicalSpace.dense_range_iff_of_closedSubbasis`, `PaperLib.TopologicalSpace.dense_range_iff_sInter_closedBasisOfSubbasis`, `PaperLib.TopologicalSpace.dense_range_iff_of_closedSubbasis_of_isIrreducible`, `PaperLib.TopologicalSpace.dense_range_iff_sInter_closedSubbasis_of_isIrreducible`, `PaperLib.TopologicalSpace.dense_range_iff_of_closedSubbasis_of_irreducibleSpace`: map and dense-range criteria.
- `PaperLib.TopologicalSpace.not_isClosedMap_some_cofiniteTopology`, `PaperLib.TopologicalSpace.exists_not_denseRange_forall_subbasis_eq_univ`: sharpness witnesses for closed maps and dense range.

**Sources**: [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; Engelking 1989, *General Topology*; Willard 2004, *General topology*


### Multiplicative Topological Bases

`PaperLib.Topology.TopologicalSpace.Bases.MultiplicativeBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalSpace/Bases/MultiplicativeBasis.lean) · 31 public theorems · 1 definitions · 456 lines

This module defines the predicate `PaperLib.TopologicalSpace.IsMultiplicativeBasis` asserting that a family $\mathcal{B} \subseteq \mathcal{P}(X)$ of subsets of a topological space $X$ is a topological basis containing the whole space $X$ and the empty set $\emptyset$ and closed under binary intersections. We establish closure under finite intersections, compatibility with `FiniteInter`, functorial constructions along inducing maps, induced topologies, subspaces, infima of topologies, binary products, and homeomorphisms, a characterization of zero-dimensional spaces via clopen multiplicative bases, and explicit non-vacuity and non-tautology witnesses on Alexandrov lower-set spaces.

**Main declarations**

- `PaperLib.TopologicalSpace.IsMultiplicativeBasis`, `PaperLib.TopologicalSpace.isMultiplicativeBasis_iff`: predicate asserting that a family $\mathcal{B} \subseteq \mathcal{P}(X)$ is a topological basis containing $X$ and $\emptyset$ and closed under binary intersections.
- `PaperLib.TopologicalSpace.IsMultiplicativeBasis.finiteInter`, `PaperLib.TopologicalSpace.isMultiplicativeBasis_iff_isTopologicalBasis_and_finiteInter`, `PaperLib.TopologicalSpace.IsMultiplicativeBasis.finset_inf_mem`, `PaperLib.TopologicalSpace.IsMultiplicativeBasis.inf_finset_mem`, `PaperLib.TopologicalSpace.IsMultiplicativeBasis.sInter_mem`: finite-intersection closure and `FiniteInter` characterization of multiplicative topological bases.
- `PaperLib.Topology.IsInducing.isMultiplicativeBasis`, `PaperLib.TopologicalSpace.IsMultiplicativeBasis.induced`, `PaperLib.TopologicalSpace.IsMultiplicativeBasis.subtype`, `PaperLib.TopologicalSpace.IsMultiplicativeBasis.inf`, `PaperLib.TopologicalSpace.IsMultiplicativeBasis.prod`: functoriality under inducing maps, induced and subspace topologies, infima of topologies, and binary products.
- `PaperLib.TopologicalSpace.zeroDimensionalSpace_iff_isMultiplicativeBasis_isClopen`, `PaperLib.TopologicalSpace.isMultiplicativeBasis_isClopen`: characterization of `ZeroDimensionalSpace` via the clopen multiplicative basis.
- `PaperLib.Homeomorph.isMultiplicativeBasis_image`, `PaperLib.Homeomorph.isMultiplicativeBasis_preimage`, `PaperLib.Homeomorph.isMultiplicativeBasis_image_iff`, `PaperLib.Homeomorph.isMultiplicativeBasis_preimage_iff`: transport and equivalence invariance of multiplicative topological bases along homeomorphisms.
- `PaperLib.TopologicalSpace.isMultiplicativeBasis_withLowerSet_insert_range_Iic`, `PaperLib.TopologicalSpace.insert_range_Iic_withLowerSet_prod_nat_ne_setOf_isOpen`, `PaperLib.TopologicalSpace.exists_nontrivial_isMultiplicativeBasis`, `PaperLib.TopologicalSpace.not_isMultiplicativeBasis_pair_empty_univ_withLowerSet_nat`, `PaperLib.TopologicalSpace.exists_nontrivial_not_isMultiplicativeBasis`: positive proper-basis and negative binary-intersection-closed witnesses on Alexandrov lower-set spaces.

**Sources**: Engelking 1989, *General Topology*; [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*; Vickers 1989, *Topology via Logic*


### Multiplicative Basis Closure and Subbases

`PaperLib.Topology.TopologicalSpace.Bases.MultiplicativeClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalSpace/Bases/MultiplicativeClosure.lean) · 31 public theorems · 2 definitions · 485 lines

This module defines `PaperLib.TopologicalSpace.multiplicativeBasisClosure`, sending any family $\mathcal{S} \subseteq \mathcal{P}(X)$ of subsets of a set $X$ to the hull $\mathrm{mcl}(\mathcal{S}) = \{\emptyset\} \cup \mathcal{C}(\mathcal{S})$ obtained by adjoining $\emptyset$ to the finite-intersection closure of $\mathcal{S}$. We characterize membership in `FiniteInter.finiteInterClosure` and `PaperLib.TopologicalSpace.multiplicativeBasisClosure` via finite set-indexed intersections, prove monotonicity, the hull universal property, idempotence, and commutation with setwise preimages, establish that $\mathrm{mcl}(\mathcal{S})$ is a multiplicative topological basis of $(X, t)$ if and only if $\mathcal{S}$ generates $t$ as a subbasis, show that countability is preserved under $\mathrm{mcl}$, and construct the coordinate-slice subbasis witness on discrete $\mathbb{Z} \times \mathbb{Z}$.

**Main declarations**

- `PaperLib.TopologicalSpace.multiplicativeBasisClosure`, `PaperLib.TopologicalSpace.multiplicativeBasisClosure_def`: the multiplicative basis closure $\mathrm{mcl}(\mathcal{S}) = \{\emptyset\} \cup \mathcal{C}(\mathcal{S})$ of a family of subsets.
- `PaperLib.FiniteInter.mem_finiteInterClosure_iff_exists_finite_sInter`, `PaperLib.TopologicalSpace.mem_multiplicativeBasisClosure_iff`: explicit membership characterizations as intersections of finite subcollections of $\mathcal{S}$ (together with $\emptyset$).
- `PaperLib.TopologicalSpace.empty_mem_multiplicativeBasisClosure`, `PaperLib.TopologicalSpace.univ_mem_multiplicativeBasisClosure`, `PaperLib.TopologicalSpace.subset_multiplicativeBasisClosure`, `PaperLib.TopologicalSpace.mem_multiplicativeBasisClosure_of_mem`, `PaperLib.TopologicalSpace.inter_mem_multiplicativeBasisClosure`, `PaperLib.TopologicalSpace.finiteInter_multiplicativeBasisClosure`, `PaperLib.TopologicalSpace.finset_inf_mem_multiplicativeBasisClosure`, `PaperLib.TopologicalSpace.sInter_mem_multiplicativeBasisClosure`: basic membership and finite-intersection closure properties of $\mathrm{mcl}(\mathcal{S})$.
- `PaperLib.TopologicalSpace.multiplicativeBasisClosure_mono`, `PaperLib.TopologicalSpace.multiplicativeBasisClosure_subset_iff`, `PaperLib.TopologicalSpace.multiplicativeBasisClosure_idem`, `PaperLib.TopologicalSpace.preimage_multiplicativeBasisClosure`: monotonicity, hull universal property, idempotence, and commutation with setwise preimages.
- `PaperLib.TopologicalSpace.generateFrom_multiplicativeBasisClosure`, `PaperLib.TopologicalSpace.isMultiplicativeBasis_multiplicativeBasisClosure_iff`, `PaperLib.TopologicalSpace.IsTopologicalBasis.isMultiplicativeBasis_multiplicativeBasisClosure`, `PaperLib.TopologicalSpace.IsMultiplicativeBasis.multiplicativeBasisClosure_eq`, `PaperLib.TopologicalSpace.IsTopologicalBasis.multiplicativeBasisClosure_eq_iff`: subbasis characterization and fixed-point characterization of multiplicative topological bases.
- `PaperLib.Set.Countable.multiplicativeBasisClosure`, `PaperLib.TopologicalSpace.exists_countable_isMultiplicativeBasis`: preservation of countability under $\mathrm{mcl}$ and existence of countable multiplicative topological bases on second-countable spaces.
- `PaperLib.TopologicalSpace.intProdSlices`, `PaperLib.TopologicalSpace.intProdSlices_def`, `PaperLib.TopologicalSpace.mem_intProdSlices_iff`, `PaperLib.TopologicalSpace.generateFrom_intProdSlices_eq_bot`, `PaperLib.TopologicalSpace.not_isTopologicalBasis_intProdSlices`, `PaperLib.TopologicalSpace.intProdSlices_ssubset_multiplicativeBasisClosure`, `PaperLib.TopologicalSpace.multiplicativeBasisClosure_intProdSlices_ssubset_univ`, `PaperLib.TopologicalSpace.countable_multiplicativeBasisClosure_intProdSlices`, `PaperLib.TopologicalSpace.isMultiplicativeBasis_multiplicativeBasisClosure_intProdSlices`, `PaperLib.TopologicalSpace.exists_nontrivial_subbasis_multiplicativeBasisClosure`: discrete $\mathbb{Z} \times \mathbb{Z}$ coordinate-slice subbasis witness separating subbases, multiplicative basis closures, and full power sets.

**Sources**: [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; Engelking 1989, *General Topology*; Willard 2004, *General topology*


### Bundled Multiplicative Open Bases and Basis Coverages

`PaperLib.Topology.TopologicalSpace.Bases.OpenBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalSpace/Bases/OpenBasis.lean) · 27 public theorems · 2 definitions · 443 lines

This module develops the theory of bundled multiplicative open bases (`PaperLib.TopologicalSpace.Opens.IsMultiplicativeBasis`), defined as a transparent compatibility alias applying the canonical unbundled predicate `PaperLib.TopologicalSpace.IsMultiplicativeBasis` to the image of underlying open subsets `((↑) : Opens X → Set X) '' B` (matching Mathlib's `TopologicalSpace.Opens.IsBasis`). We characterize bundled multiplicative open bases internally in the frame `TopologicalSpace.Opens X` via `Opens.IsBasis` and finite-meet stability (`⊤`, `⊥`, and binary infima `U ⊓ V`), establish the two-way equivalence with `PaperLib.TopologicalSpace.IsMultiplicativeBasis`, prove invariance under homeomorphisms (`Homeomorph.opensCongr` and `Opens.comap`), pullbacks along inducing continuous maps, and binary Cartesian products, exhibit proper positive and binary-meet-closed negative witnesses on Alexandrov lower-set spaces (`Topology.WithLowerSet`), and connect bundled multiplicative open bases to `TauCeti` basis coverages, sheaf descent criteria, and strict non-shrinking pullback stability of basis covers along basis inclusions.

**Main declarations**

- `PaperLib.TopologicalSpace.Opens.IsMultiplicativeBasis` and `PaperLib.TopologicalSpace.Opens.isMultiplicativeBasis_iff`: transparent compatibility alias wrapping `PaperLib.TopologicalSpace.IsMultiplicativeBasis (((↑) : Opens X → Set X) '' B)` and its internal frame characterization (`Opens.IsBasis`, `⊤ ∈ B`, `⊥ ∈ B`, and closure under `U ⊓ V`), together with projections `PaperLib.TopologicalSpace.Opens.IsMultiplicativeBasis.isBasis`, `PaperLib.TopologicalSpace.Opens.IsMultiplicativeBasis.top_mem`, `PaperLib.TopologicalSpace.Opens.IsMultiplicativeBasis.bot_mem`, `PaperLib.TopologicalSpace.Opens.IsMultiplicativeBasis.inf_mem`, finite-meet closure `PaperLib.TopologicalSpace.Opens.IsMultiplicativeBasis.finset_inf_mem`, and universal witness `PaperLib.TopologicalSpace.Opens.isMultiplicativeBasis_univ`.
- `PaperLib.TopologicalSpace.Opens.isMultiplicativeBasis_coe_image_iff`, `PaperLib.TopologicalSpace.IsMultiplicativeBasis.opens`, and `PaperLib.TopologicalSpace.isMultiplicativeBasis_iff_opens`: unbundled-to-bundled equivalence between `PaperLib.TopologicalSpace.IsMultiplicativeBasis` and `PaperLib.TopologicalSpace.Opens.IsMultiplicativeBasis`.
- `PaperLib.TopologicalSpace.Opens.IsMultiplicativeBasis.comap_image_of_isInducing`, `PaperLib.Homeomorph.isMultiplicativeBasis_opensCongr_image`, `PaperLib.Homeomorph.isMultiplicativeBasis_opensCongr_image_iff`, `PaperLib.Homeomorph.isMultiplicativeBasis_comap_image`, `PaperLib.Homeomorph.isMultiplicativeBasis_comap_image_iff`, and `PaperLib.TopologicalSpace.Opens.IsMultiplicativeBasis.prod`: functoriality along inducing continuous maps, homeomorphisms, and binary Cartesian products.
- `PaperLib.TopologicalSpace.Opens.isMultiplicativeBasis_withLowerSet_insert_range_Iic`, `PaperLib.TopologicalSpace.Opens.withLowerSet_insert_range_Iic_prod_nat_ne_univ`, `PaperLib.TopologicalSpace.Opens.exists_nontrivial_isMultiplicativeBasis`, `PaperLib.TopologicalSpace.Opens.not_isMultiplicativeBasis_pair_bot_top_withLowerSet_nat`, and `PaperLib.TopologicalSpace.Opens.exists_nontrivial_not_isMultiplicativeBasis`: positive proper-basis and negative binary-meet-closed witnesses on `Topology.WithLowerSet`.
- `PaperLib.TopologicalSpace.Opens.IsMultiplicativeBasis.basisCoverage_toGrothendieck`, `PaperLib.TopologicalSpace.Opens.IsMultiplicativeBasis.isSheaf_iff_isSheafFor_basisCoverage`, `PaperLib.TopologicalSpace.Opens.IsMultiplicativeBasis.isSheaf_iff_isSheafFor_basisCoverage_comp`, `PaperLib.TopologicalSpace.Opens.basisPullbackPresieve`, `PaperLib.TopologicalSpace.Opens.basisPullbackPresieve_def`, `PaperLib.TopologicalSpace.Opens.mem_basisPullbackPresieve_iff`, and `PaperLib.TopologicalSpace.Opens.IsMultiplicativeBasis.isBasisCover_basisPullbackPresieve`: Grothendieck topology generation, sheaf criteria, and strict pullback stability of basis covers.

**Sources**: [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*; Vickers 1989, *Topology via Logic*


### Singular Barycentric Subdivision and Telescopic Prism Chain Homotopy Bridge

`PaperLib.Topology.TopologicalSpace.Basic.BarySubdivPrismHomotInterop.SubdivisionPrismBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalSpace/Basic/BarySubdivPrismHomotInterop/SubdivisionPrismBridge.lean) · 63 public theorems · 7 definitions · 837 lines

This module bridges affine barycentric subdivision and prism operators (`TauCeti.AffineChain.subdivision`, `TauCeti.AffineChain.prism`, `TauCeti.AffineChain.prismModel`, and `TauCeti.BarycentricSubdivision.vertex`) with iterated singular barycentric subdivision and telescopic chain homotopies (`TauCeti.singularSubdivisionX`, `TauCeti.singularPrismX`, and `TauCeti.singularSubdivisionHomotopy`).

**Main Definitions**

- `PaperLib.AlgebraicTopology.SubdivAugGroupHomInterop.iteratedAffineSubdiv`: the `m`-fold iterated barycentric subdivision operator `S^m` on affine `k`-chains in a real convex space `E`.
- `PaperLib.AlgebraicTopology.SubdivAugGroupHomInterop.iteratedAffinePrism`: the telescopic `m`-fold affine prism operator `P^(m) = ∑_{j < m} P ∘ S^j` providing a chain homotopy from `id` to `S^m`.
- `PaperLib.AlgebraicTopology.SubdivAugGroupHomInterop.iteratedSingularSubdivisionX`: the degree-`n` `m`-fold iterated singular barycentric subdivision endomorphism on singular chains with coefficients in an object `R` of a preadditive category with coproducts.
- `PaperLib.AlgebraicTopology.SubdivAugGroupHomInterop.iteratedSingularSubdivisionChainMap`: the `m`-fold iterated singular barycentric subdivision chain map.
- `PaperLib.AlgebraicTopology.SubdivAugGroupHomInterop.iteratedSingularSubdivision`: the natural endomorphism of the singular chain complex functor given by `m`-fold iterated subdivision.
- `PaperLib.AlgebraicTopology.SubdivAugGroupHomInterop.iteratedSingularPrismX`: the telescopic `m`-fold singular prism operator `∑_{j < m} S^j ≫ P`.
- `PaperLib.AlgebraicTopology.SubdivAugGroupHomInterop.iteratedSingularSubdivisionHomotopy`: the explicit chain homotopy from `𝟙 _` to `iteratedSingularSubdivisionChainMap R X m`.

**Main Theorems**

- `PaperLib.AlgebraicTopology.SubdivAugGroupHomInterop.affineChain_iteratedSubdiv_boundary_comm`: iterated affine barycentric subdivision commutes with the simplicial boundary operator `∂`.
- `PaperLib.AlgebraicTopology.SubdivAugGroupHomInterop.affinePrism_iteratedSubdiv_chainHomotopy`: telescopic prism chain-homotopy identity `∂ (P^(m) c) + P^(m) (∂ c) = c - S^m c`.
- `PaperLib.AlgebraicTopology.SubdivAugGroupHomInterop.singularChain_iteratedAffinePrism`: push-forward along a singular simplex intertwines `iteratedAffinePrism` with `iteratedSingularPrismX`.
- Singular homology identity (`homologyMap_iteratedSingularSubdivisionChainMap`, i.e. PaperLib.AlgebraicTopology.SubdivAugGroupHomInterop.homologyMap_iteratedSingularSubdivisionChainMap ): `m`-fold iterated barycentric subdivision induces the identity on singular homology.

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Spanier 1990](https://openalex.org/W3107709063), *Algebraic Topology*


### Kuratowski's 14-Set Theorem, Alexandroff Specialization, and Sobriety

`PaperLib.Topology.TopologicalSpace.Basic.KuratowskiSpecialization.KuratowskiAlexandroffSobriety` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalSpace/Basic/KuratowskiSpecialization/KuratowskiAlexandroffSobriety.lean) · 73 public theorems · 17 definitions · 1,121 lines

This module formalizes three foundational chapters of point-set and order-theoretic topology under standard Lean axioms:

1. **Kuratowski's closure-complement theorem**: the monoid reduction identities `closure_interior_closure_interior` and `interior_closure_interior_closure`, the 7-set closure-interior family and 14-set closure-complement orbit with cardinality bounds `≤ 7` and `≤ 14`, and an explicit sharpness witness in `ℝ` attaining all 14 distinct sets.
2. **Alexandroff spaces and specialization preorders**: the canonical bijection between Alexandroff topologies and preorders on `X`, its functorial correspondence between continuous maps and order homomorphisms, its restriction to `T₀` Alexandroff topologies and partial orders, and concrete separating witnesses.
3. **Sobriety, DCPO specialization, Hofmann–Mislove duality, and soberification**: the hierarchy `T₂ → Sober → T₀` with strict separating witnesses (the Sierpiński space and cofinite `ℕ`), directed suprema in the specialization poset of a sober space, the Hofmann–Mislove order-anti-isomorphism between compact saturated sets and Scott-open filters, and the universal soberification reflection on irreducible closed sets.

**Public declarations** (extracted from source; the module docstring lists none)

`closure_interior_closure_interior`, `interior_closure_interior_closure`, `kuratowskiSevenSet`, `kuratowskiSevenSet_def`, `mem_kuratowskiSevenSet_iff`, `mem_kuratowskiSevenSet_self`, `closure_mem_kuratowskiSevenSet`, `interior_mem_kuratowskiSevenSet`, `kuratowskiSevenSet_finite`, `kuratowskiClosureInterior_maxSeven`, `kuratowskiFourteenSet`, `kuratowskiFourteenSet_def`, `mem_kuratowskiFourteenSet_iff`, `mem_kuratowskiFourteenSet_self`, `compl_mem_kuratowskiFourteenSet`, `closure_mem_kuratowskiFourteenSet`, `interior_mem_kuratowskiFourteenSet`, `KuratowskiOrbit`, `KuratowskiOrbit.interior`, `kuratowskiOrbit_eq_kuratowskiFourteenSet`, `kuratowskiFourteenSet_minimal`, `kuratowskiFourteenSet_finite`, `kuratowskiClosureInterior_maxFourteen`, `kuratowskiFourteenSet_empty_ncard`, `kuratowskiRealSet`, `kuratowskiRealSet_def`, `closure_kuratowskiRealSet`, `interior_kuratowskiRealSet`, `closure_interior_kuratowskiRealSet`, `interior_closure_kuratowskiRealSet`, `closure_interior_closure_kuratowskiRealSet`, `interior_closure_interior_kuratowskiRealSet`, `kuratowskiRealSet_seven_ncard_eq_seven`, `kuratowskiRealSet_ncard_eq_fourteen`, `upperSetSpecializationPreorder`, `upperSetSpecializationPreorder_le_iff`, `alexandroffTopologyEquivPreorder`, `alexandroffTopologyEquivPreorder_apply`, `alexandroffTopologyEquivPreorder_symm_coe`, `specializationWithUpperSetOrderIso` …

**Sources**: Engelking 1989, *General Topology*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A compendium of continuous lattices*; [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*; Vickers 1989, *Topology via Logic*; [Kuratowski 1922](https://doi.org/10.4064/fm-3-1-182-199), *Sur l'opération Ā de l'Analysis Situs*; [Hofmann & Mislove 1981](https://doi.org/10.1007/bfb0089908), *Local compactness and continuous lattices*


### Open Simplicial Neighborhood, Barycentric Subdivision, and Edge-Path Bridge

`PaperLib.Topology.TopologicalSpace.Basic.SimplicialNbhdRetractInterop.NeighborhoodEdgePath` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalSpace/Basic/SimplicialNbhdRetractInterop/NeighborhoodEdgePath.lean) · 111 public theorems · 31 definitions · 1,387 lines

This module bridges combinatorial edge-path theory (`AbstractSimplicialComplex.EdgePath`, `AbstractSimplicialComplex.EdgePathClass`, and `AbstractSimplicialComplex.EdgePathGroup`) with barycentric subdivision maps (`barycentricSubdivisionMap`) and the open simplicial neighborhood deformation retraction (`openSimplicialNeighborhood`, `openSimplicialNeighborhoodRetraction`, `openSimplicialNeighborhoodDeformation`).

**Main declarations**

- `PaperLib.AlgebraicTopology.SubdivEdgePathDGInterop.simplicialMapEdgePath`, `PaperLib.AlgebraicTopology.SubdivEdgePathDGInterop.simplicialMapEdgePathClass`, `PaperLib.AlgebraicTopology.SubdivEdgePathDGInterop.simplicialMapEdgePathGroup`: functoriality of edge paths, homotopy classes, and edge-path groups under simplicial maps.
- `PaperLib.AlgebraicTopology.SubdivEdgePathDGInterop.subcomplexEdgePath`, `PaperLib.AlgebraicTopology.SubdivEdgePathDGInterop.subcomplexEdgePathClass`, `PaperLib.AlgebraicTopology.SubdivEdgePathDGInterop.subcomplexEdgePathGroup`: functoriality along subcomplex inclusions `L ≤ K`.
- `PaperLib.AlgebraicTopology.SubdivEdgePathDGInterop.subdivisionMapEdgePath` and `PaperLib.AlgebraicTopology.SubdivEdgePathDGInterop.subdivisionMap_preservesEdgePath`: functoriality of edge paths in the barycentric subdivision under `barycentricSubdivisionMap`.
- `PaperLib.AlgebraicTopology.SubdivEdgePathDGInterop.edgePathToBarycentricSubdivision` and `PaperLib.AlgebraicTopology.SubdivEdgePathDGInterop.edgePathGroupToBarycentricSubdivision`: canonical 2-step subdivision sending an edge `(u, v)` to `{u} — {u, v} — {v}`, preserving combinatorial homotopy and descending to a group homomorphism.
- `PaperLib.AlgebraicTopology.SubdivEdgePathDGInterop.openSimplicialNbhd_retraction_idempotent`, `PaperLib.AlgebraicTopology.SubdivEdgePathDGInterop.openSimplicialNbhdHomotopyEquiv`, `PaperLib.AlgebraicTopology.SubdivEdgePathDGInterop.openSimplicialNbhdZerothHomotopyEquiv`, `PaperLib.AlgebraicTopology.SubdivEdgePathDGInterop.openSimplicialNbhd_pathConnectedSpace_iff`: idempotence, homotopy equivalence, and path-component invariance for open simplicial neighborhoods.
- Edge-path connectedness: `pathConnectedSpace_openSimplicialNbhd_of_edgePath` implies path connectedness of both the polyhedron of a subcomplex `L ≤ K` and its open simplicial neighborhood in `K.Realization`.

**Sources**: [Spanier 1990](https://openalex.org/W3107709063), *Algebraic Topology*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*


### Bishop Neighborhood Spaces, Bishop Topologies, Morphisms, and Products

`PaperLib.Topology.TopologicalSpace.BishopSpace.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalSpace/BishopSpace/Basic.lean) · 175 public theorems · 38 definitions · 1,147 lines

This module develops the foundational theory of Bishop neighborhood spaces and Bishop function spaces (Bishop topologies), following Bishop (1967) and Bridges and Petrakis.

**Main declarations**

- `PaperLib.BishopNeighborhoodSpace`, `PaperLib.BishopNeighborhoodSpace.IsOpen`, `PaperLib.BishopNeighborhoodSpace.closure`, `PaperLib.BishopNeighborhoodSpace.IsClosed`, `PaperLib.BishopNeighborhoodSpace.IsContinuous`, `PaperLib.BishopNeighborhoodSpace.toTopologicalSpace`
- `PaperLib.BishopTopology.UniformApproxWithin`, `PaperLib.BishopTopology.UniformApproxBy`, `PaperLib.BishopTopology.bicRealSet`, `PaperLib.BishopTopology.mem_bicRealSet_iff_continuous`
- `PaperLib.BishopTopology`, `PaperLib.BishopSpace`, `PaperLib.BishopTopology.IsMor`, `PaperLib.BishopTopology.IsOpenMor`, `PaperLib.BishopHom`, `PaperLib.BishopEquiv`
- `PaperLib.BishopTopology.bicReal`, `PaperLib.BishopTopology.toSubalgebra`, `PaperLib.BishopTopology.bounded`, `PaperLib.BishopTopology.const`, `PaperLib.BishopTopology.top`, `PaperLib.BishopTopology.instCompleteLattice`
- `PaperLib.BishopTopology.IndGenerate`, `PaperLib.BishopTopology.generate`, `PaperLib.BishopTopology.giGenerate`, `PaperLib.BishopTopology.coinduced`, `PaperLib.BishopTopology.induced`, `PaperLib.BishopTopology.subspace`, `PaperLib.BishopTopology.prod`

**Literature-linked results**

- *theorem, exact match* — Fundamental properties of open sets, positive closure, closed sets, and neighborhood-continuous maps in Bishop neighborhood spaces. (20 declarations; Bishop & Bridges 1985; Ishihara 2013; Petrakis 2015; Petrakis 2015)

**Sources**: [Bishop & Bridges 1985](https://doi.org/10.1007/978-3-642-61667-9), *Constructive Analysis*; [Bridges & Vîță 2006](https://doi.org/10.1007/978-0-387-38147-3), *Techniques of Constructive Analysis*; [Ishihara 2013](https://doi.org/10.1016/j.apal.2012.10.009), *Relating Bishop's function spaces to neighbourhood spaces*; [Petrakis 2015](https://doi.org/10.5282/edoc.18822), *Constructive Topology of Bishop Spaces*; [Petrakis 2015](https://doi.org/10.1007/978-3-319-20028-6_31), *Completely Regular Bishop Spaces*


### Induced, Relative, Product, and Pointwise Exponential Bishop Spaces

`PaperLib.Topology.TopologicalSpace.BishopSpace.Constructions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalSpace/BishopSpace/Constructions.lean) · 58 public theorems · 19 definitions · 622 lines

This module develops standard constructions on Bishop topologies and Bishop spaces: general pullback lifting of inductive Bishop closures, induced and relative Bishop topologies and spaces, binary products of Bishop topologies and spaces with universal morphisms and product isomorphisms, and pointwise exponential Bishop topologies and spaces.

**Main declarations**

- `PaperLib.Topology.BishopTopology.bishopClosure_iUnion_pullback_eq`, `PaperLib.Topology.BishopTopology.bishopClosure_pullback_eq`: general pullback lifting of closures.
- `PaperLib.Topology.BishopTopology.induced`, `PaperLib.Topology.BishopTopology.induced_def`, `PaperLib.Topology.BishopTopology.comp_mem_induced`, `PaperLib.Topology.BishopTopology.induced_le_iff`, `PaperLib.Topology.BishopTopology.induced_mono`, `PaperLib.Topology.BishopTopology.induced_bishopClosure`, `PaperLib.Topology.BishopTopology.induced_id`, `PaperLib.Topology.BishopTopology.induced_comp`, `PaperLib.Topology.BishopSpace.induced`, `PaperLib.Topology.BishopSpace.inducedHom`, `PaperLib.Topology.BishopHom.toInduced_iff`, `PaperLib.Topology.BishopHom.toInduced`, `PaperLib.Topology.BishopSpace.relative`, `PaperLib.Topology.BishopSpace.relative_topology_bishopClosure`, `PaperLib.Topology.BishopSpace.relativeEmbHom`, `PaperLib.Topology.BishopSpace.relative_topology_le_iff`: induced and relative Bishop topologies and spaces.
- `PaperLib.Topology.BishopTopology.prod`, `PaperLib.Topology.BishopTopology.prod_def`, `PaperLib.Topology.BishopTopology.comp_fst_mem_prod`, `PaperLib.Topology.BishopTopology.comp_snd_mem_prod`, `PaperLib.Topology.BishopTopology.prod_le_iff`, `PaperLib.Topology.BishopTopology.prod_mono`, `PaperLib.Topology.BishopTopology.prod_bishopClosure`, `PaperLib.Topology.BishopSpace.prod`, `PaperLib.Topology.BishopSpace.fstHom`, `PaperLib.Topology.BishopSpace.sndHom`, `PaperLib.Topology.BishopSpace.prodMk_isHom_iff`, `PaperLib.Topology.BishopSpace.prodMkHom`, `PaperLib.Topology.BishopSpace.prodMapHom`, `PaperLib.Topology.BishopIso.prod`: product Bishop topologies, spaces, and isomorphisms.
- `PaperLib.Topology.BishopHom.evalAt`, `PaperLib.Topology.BishopHom.evalReal`, `PaperLib.Topology.BishopHom.evalReal_eq_comp_eval`, `PaperLib.Topology.BishopTopology.exp`, `PaperLib.Topology.BishopTopology.exp_def`, `PaperLib.Topology.BishopTopology.evalReal_mem_exp`, `PaperLib.Topology.BishopTopology.exp_le_iff`, `PaperLib.Topology.BishopTopology.exp_bishopClosure`, `PaperLib.Topology.BishopSpace.exp`, `PaperLib.Topology.BishopSpace.evalAtHom`: pointwise exponential Bishop topologies and spaces.
- `PaperLib.Topology.BishopFun.realAdd`, `PaperLib.Topology.BishopTopology.realAdd_mem_prod`, `PaperLib.Topology.BishopSpace.evalAtHom_real_id_zero`, `PaperLib.Topology.BishopSpace.relative_real_nonneg_id_mem`: concrete non-degenerate witnesses.

**Literature-linked results**

- *theorem, exact match* — General pullback lifting, subbase lifting, functoriality, and universal property theorems for induced, relative, and product Bishop spaces. (20 declarations; Petrakis 2015; Petrakis 2020; Bishop & Bridges 1985)

**Sources**: [Bishop & Bridges 1985](https://doi.org/10.1007/978-3-642-61667-9), *Constructive Analysis*; [Bridges & Vîță 2006](https://doi.org/10.1007/978-0-387-38147-3), *Techniques of Constructive Analysis*; [Petrakis 2015](https://doi.org/10.5282/edoc.18822), *Constructive Topology of Bishop Spaces*; [Petrakis 2020](https://doi.org/10.1093/logcom/exaa015), *Embeddings of Bishop spaces*


### Positivity Neighborhoods, `F`-Complement, and Point Separation in Bishop Spaces

`PaperLib.Topology.TopologicalSpace.BishopSpace.Neighborhood` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalSpace/BishopSpace/Neighborhood.lean) · 139 public theorems · 11 definitions · 1,025 lines

This module develops the canonical point-set neighborhood and separation theory associated with a Bishop topology `F : BishopTopology X`, following Bishop (1967) and Bridges and Petrakis.

**Main declarations**

- `PaperLib.BishopTopology.posSet`, `PaperLib.BishopTopology.zeroSet`, `PaperLib.BishopTopology.IsOpen`, `PaperLib.BishopTopology.closure`, `PaperLib.BishopTopology.IsClosed`
- `PaperLib.BishopTopology.FNotMemWitness`, `PaperLib.BishopTopology.fCompl`
- `PaperLib.BishopTopology.Apart`, `PaperLib.BishopTopology.IsSeparating`
- `PaperLib.BishopTopology.toNeighborhoodSpace`, `PaperLib.BishopTopology.toTopologicalSpace`
- `PaperLib.BishopTopology.bicReal_isOpen_iff`, `PaperLib.BishopTopology.bicReal_closure_eq`, `PaperLib.BishopTopology.bicReal_isClosed_iff`
- `PaperLib.BishopTopology.IsMor.isContinuous_toNeighborhoodSpace`, `PaperLib.BishopTopology.IsMor.isOpen_preimage`, `PaperLib.BishopTopology.IsMor.image_closure_subset`, `PaperLib.BishopTopology.IsMor.isClosed_preimage`
- `PaperLib.BishopEquiv.image_closure_eq`, `PaperLib.BishopEquiv.preimage_closure_eq`, `PaperLib.BishopEquiv.isOpen_image_iff`, `PaperLib.BishopEquiv.isClosed_image_iff`, `PaperLib.BishopEquiv.isSeparating_iff`
- `PaperLib.BishopTopology.isClosed_compl_posSet`, `PaperLib.BishopTopology.isClosed_zeroSet`
- `PaperLib.BishopTopology.isOpen_fCompl`, `PaperLib.BishopTopology.fCompl_subset_compl`, `PaperLib.BishopTopology.subset_fCompl_of_isOpen_subset_compl`, `PaperLib.BishopTopology.IsClosed.fCompl_eq_compl`
- `PaperLib.BishopTopology.apart_iff_exists_unit_sep`, `PaperLib.BishopTopology.isSeparating_tfae`, `PaperLib.BishopTopology.t2Space_toTopologicalSpace_of_isSeparating`
- `PaperLib.BishopTopology.closure_prod_subset`, `PaperLib.BishopTopology.closure_prod_eq`, `PaperLib.BishopTopology.IsClosed.prod`, `PaperLib.BishopTopology.IsSeparating.prod`

**Literature-linked results**

- *theorem, exact match* — Basic characterizations and set-theoretic calculus for positivity sets, zero sets, F-openness, F-closure, F-closedness, affirmative F-complements, and F-apartness. (20 declarations; Ishihara 2013; Petrakis 2015; Petrakis 2015)

**Sources**: [Bishop & Bridges 1985](https://doi.org/10.1007/978-3-642-61667-9), *Constructive Analysis*; [Bridges & Vîță 2006](https://doi.org/10.1007/978-0-387-38147-3), *Techniques of Constructive Analysis*; [Ishihara 2013](https://doi.org/10.1016/j.apal.2012.10.009), *Relating Bishop's function spaces to neighbourhood spaces*; [Petrakis 2015](https://doi.org/10.5282/edoc.18822), *Constructive Topology of Bishop Spaces*; [Petrakis 2015](https://doi.org/10.1007/978-3-319-20028-6_31), *Completely Regular Bishop Spaces*


### Bishop Sets (Bundled Setoids), Functions, Embeddings, and Subsets

`PaperLib.Topology.TopologicalSpace.BishopSpace.Setoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalSpace/BishopSpace/Setoid.lean) · 108 public theorems · 39 definitions · 831 lines

This module develops the foundational setoid layer of Bishop set theory ($\mathrm{BST}$): bundled Bishop sets (`BishopSet`), equality-preserving Bishop functions (`BishopFun`), embeddings and surjections, pointwise real-valued function operations, Bishop isomorphisms (`BishopEquiv` and `BishopSet.Equiv`), Bishop subsets (`BishopSubset`), and the subset-equivalence theorem showing that mutually witnessing subset inclusions induce a Bishop isomorphism.

**Main declarations**

- `PaperLib.Topology.BishopSet`, `PaperLib.Topology.BishopSet.ofType`, `PaperLib.Topology.BishopSet.real`, `PaperLib.Topology.BishopSet.nat`, `PaperLib.Topology.BishopSet.prod`, `PaperLib.Topology.BishopSet.IsExtensional`, `PaperLib.Topology.BishopSet.extSubset`, `PaperLib.Topology.BishopSet.diagonal`, `PaperLib.Topology.BishopSet.isExtensional_equiv`, `PaperLib.Topology.BishopSet.opSet`, `PaperLib.Topology.BishopSet.depOpSet`, `PaperLib.Topology.BishopSet.funSet`, `PaperLib.Topology.BishopSet.Equiv`: bundled setoids and canonical constructions.
- `PaperLib.Topology.BishopFun`, `PaperLib.Topology.BishopFun.id`, `PaperLib.Topology.BishopFun.comp`, `PaperLib.Topology.BishopFun.constFun`, `PaperLib.Topology.BishopFun.fst`, `PaperLib.Topology.BishopFun.snd`, `PaperLib.Topology.BishopFun.prodMk`, `PaperLib.Topology.BishopFun.prodMap`, `PaperLib.Topology.BishopFun.extSubtypeVal`, `PaperLib.Topology.BishopFun.IsEmbedding`, `PaperLib.Topology.BishopFun.IsSurjective`: equality-preserving maps and combinators.
- `PaperLib.Topology.BishopFun.ofType_equiv_iff_eq`, `PaperLib.Topology.BishopFun.real_equiv_iff_eq`, `PaperLib.Topology.BishopFun.const`, `PaperLib.Topology.BishopFun.compReal`, `PaperLib.Topology.BishopFun.absFun`, `PaperLib.Topology.BishopFun.maxFun`, `PaperLib.Topology.BishopFun.minFun`: real-valued Bishop functions and pointwise algebraic/lattice operations.
- `PaperLib.Topology.BishopEquiv`, `PaperLib.Topology.BishopEquiv.refl`, `PaperLib.Topology.BishopEquiv.symm`, `PaperLib.Topology.BishopEquiv.trans`: Bishop isomorphisms and equivalence of Bishop sets.
- `PaperLib.Topology.BishopSubset`, `PaperLib.Topology.BishopSubset.ofExtSubset`, `PaperLib.Topology.BishopSubset.SubsetInclusion`, `PaperLib.Topology.BishopSubset.SubsetEquiv`, `PaperLib.Topology.BishopSubset.isEmbedding_of_subsetMap`, `PaperLib.Topology.BishopSubset.subsetMap_unique`, `PaperLib.Topology.BishopSubset.equivOfWitnesses`, `PaperLib.Topology.BishopSubset.equiv_of_subsetEquiv`: subsets of Bishop sets and subset equivalence.
- `PaperLib.Topology.BishopSet.intModTwo`, `PaperLib.Topology.BishopFun.intModTwoParity`: concrete non-degenerate witnesses on `ℤ`.

**Literature-linked results**

- *theorem, exact match* — Core equivalence characterizations, extensionality, and functorial composition identities for Bishop sets and Bishop functions. (20 declarations; Bishop & Bridges 1985; Bridges & Vîță 2006; Petrakis 2015)

**Sources**: [Bishop & Bridges 1985](https://doi.org/10.1007/978-3-642-61667-9), *Constructive Analysis*; [Bridges & Vîță 2006](https://doi.org/10.1007/978-0-387-38147-3), *Techniques of Constructive Analysis*; [Petrakis 2015](https://doi.org/10.5282/edoc.18822), *Constructive Topology of Bishop Spaces*


### Bishop Topologies, Bishop Spaces, Inductive Closure, and Morphisms

`PaperLib.Topology.TopologicalSpace.BishopSpace.SetoidTopology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalSpace/BishopSpace/SetoidTopology.lean) · 133 public theorems · 35 definitions · 1,136 lines

Function-theoretic core of Bishop topology: `BishopContinuous` on $\mathbb{R}$, uniform closeness and boundedness (`BishopFun.UniformClose`, `BishopFun.uniformClosure`, `BishopFun.IsBoundedRealFun`, `BishopFun.boundedPart`), `BishopTopology` and `BishopSpace` with complete-lattice structure, inductive closures (`BishopClosurePred`, `BishopTopology.bishopClosure`) with Galois insertion, and morphisms, $\bigvee$-lifting, open morphisms, and isomorphisms (`BishopHom`, `BishopHom.IsOpen`, `BishopIso`, `BishopSpace.Iso`).

**Main declarations**

- `PaperLib.Topology.BishopContinuous`, `PaperLib.Topology.bishopContinuous_iff_continuous`, `PaperLib.Topology.bishopContinuous_id`, `PaperLib.Topology.bishopContinuous_const`, `PaperLib.Topology.BishopContinuous.add`, `PaperLib.Topology.BishopContinuous.mul`, `PaperLib.Topology.BishopContinuous.abs`, `PaperLib.Topology.BishopContinuous.comp`, `PaperLib.Topology.BishopFun.UniformClose`, `PaperLib.Topology.BishopFun.uniformClosure`, `PaperLib.Topology.BishopFun.IsBoundedRealFun`, `PaperLib.Topology.BishopFun.boundedPart`, `PaperLib.Topology.BishopFun.uniformClosure_idempotent`, `PaperLib.Topology.BishopFun.isBoundedRealFun_of_mem_uniformClosure`.
- `PaperLib.Topology.BishopTopology`, `PaperLib.Topology.BishopTopology.ofComp`, `PaperLib.Topology.BishopTopology.trivial`, `PaperLib.Topology.BishopTopology.discrete`, `PaperLib.Topology.BishopTopology.bounded`, `PaperLib.Topology.BishopTopology.bicReal`, `PaperLib.Topology.BishopTopology.instCompleteLattice`, `PaperLib.Topology.BishopTopology.strict_chain_real`, `PaperLib.Topology.BishopSpace`, `PaperLib.Topology.BishopSpace.real`, `PaperLib.Topology.BishopSpace.bounded`, `PaperLib.Topology.BishopSpace.trivial`, `PaperLib.Topology.BishopSpace.discrete`, `PaperLib.Topology.BishopSpace.topologySet`, `PaperLib.Topology.BishopClosurePred`, `PaperLib.Topology.BishopTopology.bishopClosure`, `PaperLib.Topology.BishopTopology.bishopClosure_induction`, `PaperLib.Topology.BishopTopology.bishopClosure_le_iff`, `PaperLib.Topology.BishopTopology.bishopClosureGI`, `PaperLib.Topology.BishopTopology.bishopClosure_eq_sInf`, `PaperLib.Topology.BishopHom`, `PaperLib.Topology.BishopHom.spaceSet`, `PaperLib.Topology.BishopHom.pullbackMap`, `PaperLib.Topology.BishopHom.realEquivTopology`, `PaperLib.Topology.bishopHom_real_equiv_topology`, `PaperLib.Topology.bishopHom_vee_lifting`, `PaperLib.Topology.BishopHom.IsOpen`, `PaperLib.Topology.BishopIso`, `PaperLib.Topology.BishopSpace.Iso`, `PaperLib.Topology.BishopHom.isOpen_iff_exists_iso_of_bishopEquiv`.

**Literature-linked results**

- *theorem, exact match* — Equivalence of Bishop continuity with Euclidean continuity on ℝ, closure properties of BishopContinuous, and uniform closeness/closure theorems. (20 declarations; Petrakis 2015; Petrakis 2020; Bishop & Bridges 1985)

**Sources**: [Bishop & Bridges 1985](https://doi.org/10.1007/978-3-642-61667-9), *Constructive Analysis*; [Bridges & Vîță 2006](https://doi.org/10.1007/978-0-387-38147-3), *Techniques of Constructive Analysis*; [Petrakis 2015](https://doi.org/10.5282/edoc.18822), *Constructive Topology of Bishop Spaces*; [Petrakis 2020](https://doi.org/10.1093/logcom/exaa015), *Embeddings of Bishop spaces*


### Subgroup Closure, Normalizers, Centralizers, Open/Closed Subgroups, and Sharpness Witnesses

`PaperLib.Topology.TopologicalSpace.BishopSpace.SubgroupClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalSpace/BishopSpace/SubgroupClosure.lean) · 69 public theorems · 10 definitions · 824 lines

This module establishes the subgroup structure and separation-dependent invariants of Bishop topological groups, open/closed/clopen subgroup characterizations, and non-vacuity and hypothesis-sharpness witnesses, following Bishop (1967) and Bridges and Petrakis.

**Main declarations**

- `PaperLib.BishopTopology.commutatorMap`, `PaperLib.BishopTopology.commutatorLeft`, `PaperLib.BishopTopology.isMor_commutatorMap`, `PaperLib.BishopTopology.isMor_commutatorLeft`, `PaperLib.BishopTopology.conjBy`, `PaperLib.BishopTopology.conjAt`, `PaperLib.BishopTopology.isMor_conjBy`, `PaperLib.BishopTopology.isMor_conjAt`, `PaperLib.BishopTopology.isMor_subspace_conjBy`, `PaperLib.BishopTopology.isMor_subspace_conjAt`
- `PaperLib.Subgroup.bishopClosure`, `PaperLib.Subgroup.bishopClosure_mul_comm`, `PaperLib.Subgroup.bishopClosure_normal`, `PaperLib.AddSubgroup.bishopClosure`, `PaperLib.AddSubgroup.bishopClosure_add_comm`, `PaperLib.AddSubgroup.bishopClosure_normal`
- `PaperLib.BishopTopology.conjTransporter`, `PaperLib.BishopTopology.IsClosed.conjTransporter`, `PaperLib.BishopTopology.isClosed_normalizer`, `PaperLib.BishopTopology.isClosed_centralizer`, `PaperLib.BishopTopology.isClosed_subgroupCentralizer`, `PaperLib.BishopGroupHom.isClosed_ker`, `PaperLib.BishopAddGroupHom.isClosed_ker`
- `PaperLib.BishopTopology.subgroup_isClosed_iff_exists_open_inter_closed`, `PaperLib.BishopTopology.subgroup_isOpen_iff_exists_open_nonempty_subset`, `PaperLib.BishopTopology.compl_eq_fCompl_and_clopen_of_compl_subgroup`, `PaperLib.BishopTopology.subgroup_isClopen_of_open_nonempty_subset`
- `PaperLib.BishopTopology.Sym3RealGroup`, `PaperLib.BishopTopology.sym3RealTopology`, `PaperLib.BishopTopology.sym3RatSubgroup`, `PaperLib.BishopTopology.coe_bishopClosure_sym3RatSubgroup`, `PaperLib.BishopTopology.not_isOpen_sym3RatSubgroup`, `PaperLib.BishopTopology.not_isClosed_sym3RatSubgroup`, `PaperLib.BishopTopology.centralizer_sym3FirstFactor_eq`, `PaperLib.BishopTopology.exists_mul_ne_in_const_closure_zpowers_swap_perm_fin3`

**Literature-linked results**

- *theorem, close match* — Morphism properties of commutators and conjugations, subgroup Bishop closure properties, preservation of commutativity (under separation) and normality, and additive subgroup closure characterizations. (20 declarations; Bishop & Bridges 1985; Petrakis 2015; Bourbaki 1966)

**Sources**: [Bishop & Bridges 1985](https://doi.org/10.1007/978-3-642-61667-9), *Constructive Analysis*; [Bridges & Vîță 2006](https://doi.org/10.1007/978-0-387-38147-3), *Techniques of Constructive Analysis*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Folland 2016](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Petrakis 2015](https://doi.org/10.5282/edoc.18822), *Constructive Topology of Bishop Spaces*


### Bishop Topological Groups, Translations, Morphism Groups, and Real Homomorphisms

`PaperLib.Topology.TopologicalSpace.BishopSpace.TopologicalGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalSpace/BishopSpace/TopologicalGroup.lean) · 173 public theorems · 35 definitions · 1,310 lines

This module develops the theory of multiplicative and additive Bishop topological groups and bundled Bishop group homomorphisms, following Bishop (1967) and Bridges and Petrakis.

**Main declarations**

- `PaperLib.IsBishopGroup`, `PaperLib.IsAddBishopGroup`
- `PaperLib.BishopTopology.toMultiplicative`, `PaperLib.BishopTopology.toAdditive`, `PaperLib.BishopTopology.ofAddEquiv`, `PaperLib.BishopTopology.ofMulEquiv`, `PaperLib.BishopTopology.isAddBishopGroup_iff_isBishopGroup_toMultiplicative`, `PaperLib.BishopTopology.isBishopGroup_iff_isAddBishopGroup_toAdditive`
- `PaperLib.BishopGroupHom`, `PaperLib.BishopAddGroupHom`
- `PaperLib.BishopTopology.isBishopGroup_iff_isMor_div`, `PaperLib.BishopTopology.isAddBishopGroup_iff_isMor_sub`
- `PaperLib.BishopTopology.invEquiv`, `PaperLib.BishopTopology.prodInvRightEquiv`, `PaperLib.BishopTopology.mulLeftEquiv`, `PaperLib.BishopTopology.mulRightEquiv`, `PaperLib.BishopTopology.negEquiv`, `PaperLib.BishopTopology.prodNegRightEquiv`, `PaperLib.BishopTopology.addLeftEquiv`, `PaperLib.BishopTopology.addRightEquiv`
- `PaperLib.BishopTopology.closure_inv`, `PaperLib.BishopTopology.closure_image_mulLeft`, `PaperLib.BishopTopology.closure_image_mulRight`, `PaperLib.BishopTopology.isSeparating_iff_isClosed_one`, `PaperLib.BishopTopology.isClosed_of_isOpen_subgroup`
- `PaperLib.BishopHom.instGroup`, `PaperLib.BishopHom.instCommGroup`, `PaperLib.BishopHom.homSubgroup`, `PaperLib.BishopHom.instAddGroup`, `PaperLib.BishopHom.instAddCommGroup`, `PaperLib.BishopHom.addHomSubgroup`
- `PaperLib.BishopTopology.instIsBishopGroupProd`, `PaperLib.BishopTopology.instIsAddBishopGroupProd`, `PaperLib.BishopGroupHom.fst`, `PaperLib.BishopGroupHom.snd`, `PaperLib.BishopGroupHom.prodMk`, `PaperLib.BishopAddGroupHom.fst`, `PaperLib.BishopAddGroupHom.snd`, `PaperLib.BishopAddGroupHom.prodMk`
- `PaperLib.BishopTopology.instIsBishopGroupConst`, `PaperLib.BishopTopology.instIsAddBishopGroupConst`, `PaperLib.BishopTopology.top_prod_top_of_finite`, `PaperLib.BishopTopology.instIsBishopGroupTop`, `PaperLib.BishopTopology.instIsAddBishopGroupTop`
- `PaperLib.BishopTopology.instIsAddBishopGroupBicReal`, `PaperLib.BishopAddGroupHom.smulReal`, `PaperLib.BishopAddGroupHom.eq_smulReal_apply_one`, `PaperLib.BishopTopology.isAddBishopGroupHom_bicReal_iff`

**Literature-linked results**

- *theorem, close match* — Invariance of Bishop morphisms, open morphisms, open sets, closures, closed sets, F-complements, apartness, and separation under Multiplicative/Additive transport and product equivalences. (20 declarations; Bishop & Bridges 1985; Petrakis 2015; Bourbaki 1966)

**Sources**: [Bishop & Bridges 1985](https://doi.org/10.1007/978-3-642-61667-9), *Constructive Analysis*; [Bridges & Vîță 2006](https://doi.org/10.1007/978-0-387-38147-3), *Techniques of Constructive Analysis*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Folland 2016](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Petrakis 2015](https://doi.org/10.5282/edoc.18822), *Constructive Topology of Bishop Spaces*


### Bitopological Spaces, Pairwise Continuity, Paths, and Pairwise $P$-Spaces

`PaperLib.Topology.TopologicalSpace.BitopologicalSpace.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalSpace/BitopologicalSpace/Basic.lean) · 143 public theorems · 19 definitions · 671 lines

This module introduces Kelly's bitopological spaces $(X, \tau_1, \tau_2)$ as a bundled structure `PaperLib.Topology.BitopologicalSpace` carrying two `TopologicalSpace` structures on the same carrier type, together with duality (`swap`), diagonal/discrete/indiscrete, product, and unit-interval constructions, per-topology open/closed/closure/neighborhood APIs, pairwise continuity, pairwise homeomorphisms, bitopological paths, and pairwise $P$-spaces.

**Main definitions**

- `PaperLib.Topology.BitopologicalSpace`: bundled bitopological space $(X, \tau_1, \tau_2)$.
- `PaperLib.Topology.BitopologicalSpace.swap`, `PaperLib.Topology.BitopologicalSpace.ofTopologicalSpace`, `PaperLib.Topology.BitopologicalSpace.discrete`, `PaperLib.Topology.BitopologicalSpace.indiscrete`, `PaperLib.Topology.BitopologicalSpace.prod`, `PaperLib.Topology.BitopologicalSpace.unitInterval`: standard bitopological constructions.
- `PaperLib.Topology.BitopologicalSpace.IsOpen₁`, `PaperLib.Topology.BitopologicalSpace.IsOpen₂`, `PaperLib.Topology.BitopologicalSpace.IsClosed₁`, `PaperLib.Topology.BitopologicalSpace.IsClosed₂`, `PaperLib.Topology.BitopologicalSpace.closure₁`, `PaperLib.Topology.BitopologicalSpace.closure₂`, `PaperLib.Topology.BitopologicalSpace.nhds₁`, `PaperLib.Topology.BitopologicalSpace.nhds₂`: per-topology predicates and operators.
- `PaperLib.Topology.BitopologicalSpace.IsPairwiseContinuous`, `PaperLib.Topology.BitopologicalSpace.IsPairwiseHomeomorph`, `PaperLib.Topology.BitopologicalSpace.IsBitopologicalPath`: pairwise morphisms, equivalences, and paths.
- `PaperLib.Topology.BitopologicalSpace.IsPairwisePSpace`: pairwise $P$-spaces.

**Main results**

- `PaperLib.Topology.BitopologicalSpace.isPairwiseContinuous_iff_isOpen_preimage`: open-preimage characterization of pairwise continuity, along with closure under identity, composition, constants, product projections, and pairings.
- `PaperLib.Topology.BitopologicalSpace.IsPairwiseHomeomorph.refl`, `PaperLib.Topology.BitopologicalSpace.IsPairwiseHomeomorph.symm`, `PaperLib.Topology.BitopologicalSpace.IsPairwiseHomeomorph.trans`: equivalence-relation properties of pairwise homeomorphisms.
- `PaperLib.Topology.BitopologicalSpace.isPairwisePSpace_iff_forall_isClosed_iUnion`: countable closed union characterization of pairwise $P$-spaces, and `PaperLib.Topology.BitopologicalSpace.isPairwisePSpace_discrete`.

**Sources**: Engelking 1989, *General Topology*; Munkres 2000, *Topology*; [Kelly 1963](https://doi.org/10.1112/plms/s3-13.1.71), *Bitopological Spaces*; [Saegrove 1973](https://doi.org/10.1112/jlms/s2-7.2.286), *Pairwise Complete Regularity and Compactification in Bitopological Spaces*


### Bitopological Regular-Open Sets, Regularization, and Regular-Open Selection Principles

`PaperLib.Topology.TopologicalSpace.BitopologicalSpace.RegularOpen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalSpace/BitopologicalSpace/RegularOpen.lean) · 99 public theorems · 23 definitions · 841 lines

This module develops per-topology interiors (`interior₁`, `interior₂`), bi-regular and pairwise regular open and closed sets, binary intersection closure, regularization identities and regularized cover operators (`regularizedCover₁₂`, `regularizedCover₂₁`), regular-open, $\omega$-open, and almost $\gamma$-cover collections, and full regular-open equivalences for $(\tau_1, \tau_2)$-almost Menger spaces and $(1, 2)$-almost $\gamma$-sets.

**Main definitions**

- `PaperLib.Topology.BitopologicalSpace.interior₁`, `PaperLib.Topology.BitopologicalSpace.interior₂` (with unfolding lemmas `PaperLib.Topology.BitopologicalSpace.interior₁_def` and `PaperLib.Topology.BitopologicalSpace.interior₂_def`): per-topology interior operators.
- `PaperLib.Topology.BitopologicalSpace.IsRegularOpen₁₂`, `PaperLib.Topology.BitopologicalSpace.IsRegularOpen₂₁`, `PaperLib.Topology.BitopologicalSpace.IsRegularClosed₁₂`, `PaperLib.Topology.BitopologicalSpace.IsRegularClosed₂₁`, `PaperLib.Topology.BitopologicalSpace.IsPairwiseRegularOpen`, `PaperLib.Topology.BitopologicalSpace.IsPairwiseRegularClosed`: bi-regular and pairwise regular open/closed predicates.
- `PaperLib.Topology.BitopologicalSpace.regularOpenCovers₁₂`, `PaperLib.Topology.BitopologicalSpace.regularOpenCovers₂₁`, `PaperLib.Topology.BitopologicalSpace.regularizedCover₁₂`, `PaperLib.Topology.BitopologicalSpace.regularizedCover₂₁`, `PaperLib.Topology.BitopologicalSpace.omegaOpenCovers₁`, `PaperLib.Topology.BitopologicalSpace.omegaOpenCovers₂`, `PaperLib.Topology.BitopologicalSpace.regularOpenOmegaCovers₁₂`, `PaperLib.Topology.BitopologicalSpace.regularOpenOmegaCovers₂₁`, `PaperLib.Topology.BitopologicalSpace.IsAlmostGammaCover₁₂`, `PaperLib.Topology.BitopologicalSpace.almostGammaCovers₁₂`: regular-open, $\omega$-open, and almost $\gamma$-cover families.
- `PaperLib.Topology.BitopologicalSpace.IsRegularOpenAlmostMenger₁₂`, `PaperLib.Topology.BitopologicalSpace.IsAlmostGammaSet₁₂`, `PaperLib.Topology.BitopologicalSpace.IsRegularOpenAlmostGammaSet₁₂`: regular-open selection principles.

**Main results**

- `PaperLib.Topology.BitopologicalSpace.IsRegularOpen₁₂.isOpen₁`, `PaperLib.Topology.BitopologicalSpace.IsRegularClosed₁₂.isClosed₁`, `PaperLib.Topology.BitopologicalSpace.closure₂_interior₁_closure₂_of_isOpen₁`, `PaperLib.Topology.BitopologicalSpace.isRegularOpen₁₂_interior₁_closure₂_of_isOpen₁`, `PaperLib.Topology.BitopologicalSpace.IsRegularOpen₁₂.inter`: structural and regularization properties of bi-regular open sets.
- `PaperLib.Topology.BitopologicalSpace.isAlmostMenger₁₂_iff_isRegularOpenAlmostMenger₁₂`: equivalence of $(\tau_1, \tau_2)$-almost Menger and $(1, 2)$-regular-open almost Menger.
- `PaperLib.Topology.BitopologicalSpace.isAlmostGammaSet₁₂_iff_seq`, `PaperLib.Topology.BitopologicalSpace.isAlmostGammaSet₁₂_iff_isRegularOpenAlmostGammaSet₁₂`: sequence characterization and regular-open equivalence for $(1, 2)$-almost $\gamma$-sets.

**Sources**: Engelking 1989, *General Topology*; [Kelly 1963](https://doi.org/10.1112/plms/s3-13.1.71), *Bitopological Spaces*; [Özçağ & Eysen 2016](https://doi.org/10.1007/s11253-016-1268-4), *Almost Menger Property in Bitopological Spaces*; [Eysen & Özçağ 2018](https://doi.org/10.2989/16073606.2017.1415996), *Weaker forms of the Menger property in bitopological spaces*


### Bitopological Covering Families and Selection Principles

`PaperLib.Topology.TopologicalSpace.BitopologicalSpace.Selection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalSpace/BitopologicalSpace/Selection.lean) · 37 public theorems · 11 definitions · 402 lines

This module develops bitopological covering collections ($\mathcal{O}_1$, $\mathcal{O}_2$, $\mathcal{O}_{12}^D$, $\mathcal{O}_{21}^D$, $\overline{\mathcal{O}_{12}}$, $\overline{\mathcal{O}_{21}}$), classical bitopological selection properties ($\delta_2$-Menger, $(\tau_1, \tau_2)$-weakly Menger, $(\tau_1, \tau_2)$-almost Menger, and $(1, 2)$-almost Rothberger), and reusable structural lemmas on relative closure refinements and countable closures in pairwise $P$-spaces.

**Main definitions**

- `PaperLib.Topology.BitopologicalSpace.openCovers₁`, `PaperLib.Topology.BitopologicalSpace.openCovers₂`, `PaperLib.Topology.BitopologicalSpace.weakOpenCovers₁₂`, `PaperLib.Topology.BitopologicalSpace.weakOpenCovers₂₁`, `PaperLib.Topology.BitopologicalSpace.almostOpenCovers₁₂`, `PaperLib.Topology.BitopologicalSpace.almostOpenCovers₂₁`: bitopological cover collections.
- `PaperLib.Topology.BitopologicalSpace.IsDelta2MengerOneSided`, `PaperLib.Topology.BitopologicalSpace.IsDelta2Menger`, `PaperLib.Topology.BitopologicalSpace.IsWeaklyMenger₁₂`, `PaperLib.Topology.BitopologicalSpace.IsAlmostMenger₁₂`, `PaperLib.Topology.BitopologicalSpace.IsAlmostRothberger₁₂`: bitopological selection principles.

**Main results**

- `PaperLib.Topology.BitopologicalSpace.openCovers₁_subset_almostOpenCovers₁₂`, `PaperLib.Topology.BitopologicalSpace.almostOpenCovers₁₂_subset_weakOpenCovers₁₂`: cover hierarchy inclusions.
- `PaperLib.Topology.BitopologicalSpace.isWeaklyMenger₁₂_iff_closure₂_iUnion`, `PaperLib.Topology.BitopologicalSpace.isAlmostMenger₁₂_iff_iUnion_closure₂`, `PaperLib.Topology.BitopologicalSpace.isAlmostRothberger₁₂_iff_iUnion_closure₂`: explicit union/closure characterizations, together with `IsAlmostRothberger₁₂.isAlmostMenger₁₂` and `IsAlmostMenger₁₂.isWeaklyMenger₁₂`.
- `PaperLib.Topology.BitopologicalSpace.IsRegularWRT.exists_open₁_closure₂_refinement`: $\tau_2$-closure refinement of $\tau_1$-open covers under relative regularity.
- `PaperLib.Topology.BitopologicalSpace.IsPairwisePSpace.closure₂_iUnion_subset_iUnion_closure₂`, `PaperLib.Topology.BitopologicalSpace.IsPairwisePSpace.closure₂_iUnion_eq_iUnion_closure₂`, `PaperLib.Topology.BitopologicalSpace.IsPairwisePSpace.closure₂_iUnion_sUnion_subset_of_finite`: commutation of $\tau_2$-closure with countable unions in pairwise $P$-spaces.

**Sources**: Engelking 1989, *General Topology*; [Scheepers 1996](https://doi.org/10.1016/0166-8641(95)00067-4), *Combinatorics of open covers I: Ramsey theory*; [Kočinac 2012](https://doi.org/10.48550/arxiv.1201.1576), *Selected results on selection principles*; [Özçağ & Eysen 2016](https://doi.org/10.1007/s11253-016-1268-4), *Almost Menger Property in Bitopological Spaces*; [Eysen & Özçağ 2018](https://doi.org/10.2989/16073606.2017.1415996), *Weaker forms of the Menger property in bitopological spaces*


### Bitopological Separation Axioms, Local Compactness, and Raghavan--Reilly's Theorem

`PaperLib.Topology.TopologicalSpace.BitopologicalSpace.Separation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalSpace/BitopologicalSpace/Separation.lean) · 53 public theorems · 9 definitions · 513 lines

This module formalizes Kelly's pairwise separation axioms (`IsPairwiseT1`, `IsPairwiseT2`, `IsRegularWRT`, `IsPairwiseRegular`, `IsPairwiseT3`), Reilly's three-way characterization of relative regularity (`isRegularWRT_tfae`), Raghavan--Reilly's relative local compactness (`IsLocallyCompactWRT`, `IsLocallyCountablyCompactWRT`, `IsPairwiseLocallyCompact`), the Raghavan--Reilly topology comparison and coincidence theorems (`IsPairwiseT2.isOpen₂_of_isOpen₁_of_isLocallyCompactWRT`, `IsPairwiseT2.top₁_eq_top₂_of_isPairwiseLocallyCompact`, `IsPairwiseT3.top₁_eq_top₂_of_isPairwiseLocallyCompact`), and concrete separation and asymmetry examples on discrete spaces and $(\mathbb{R}, \tau_{\mathrm{Euc}}, \tau_{\mathrm{disc}})$.

**Main definitions**

- `PaperLib.Topology.BitopologicalSpace.IsPairwiseT1`, `PaperLib.Topology.BitopologicalSpace.IsPairwiseT2`: pairwise $T_1$ and pairwise Hausdorff separation axioms.
- `PaperLib.Topology.BitopologicalSpace.IsRegularWRT`, `PaperLib.Topology.BitopologicalSpace.IsPairwiseRegular`, `PaperLib.Topology.BitopologicalSpace.IsPairwiseT3`: relative regularity, pairwise regularity, and pairwise $T_3$ spaces.
- `PaperLib.Topology.BitopologicalSpace.IsLocallyCompactWRT`, `PaperLib.Topology.BitopologicalSpace.IsLocallyCountablyCompactWRT`, `PaperLib.Topology.BitopologicalSpace.IsPairwiseLocallyCompact`: relative and pairwise local (countable) compactness.
- `PaperLib.Topology.BitopologicalSpace.realEuclideanDiscrete`: the asymmetric bitopological space $(\mathbb{R}, \tau_{\mathrm{Euc}}, \tau_{\mathrm{disc}})$.

**Main results**

- `PaperLib.Topology.BitopologicalSpace.isPairwiseT1_iff_t1Space`, `PaperLib.Topology.BitopologicalSpace.IsPairwiseT2.isPairwiseT1`, `PaperLib.Topology.BitopologicalSpace.IsPairwiseT3.isPairwiseT2`: separation equivalences and implications.
- `PaperLib.Topology.BitopologicalSpace.isRegularWRT_tfae`: Reilly's three-way characterization of relative regularity.
- `PaperLib.Topology.BitopologicalSpace.IsPairwiseT2.isOpen₂_of_isOpen₁_of_isLocallyCompactWRT`, `PaperLib.Topology.BitopologicalSpace.IsPairwiseT2.top₂_le_top₁_of_isLocallyCompactWRT`, `PaperLib.Topology.BitopologicalSpace.IsPairwiseT2.top₁_eq_top₂_of_isPairwiseLocallyCompact`, `PaperLib.Topology.BitopologicalSpace.IsPairwiseT3.top₁_eq_top₂_of_isPairwiseLocallyCompact`: Raghavan--Reilly comparison and coincidence theorems.

**Sources**: Engelking 1989, *General Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Kelly 1963](https://doi.org/10.1112/plms/s3-13.1.71), *Bitopological Spaces*; [Saegrove 1973](https://doi.org/10.1112/jlms/s2-7.2.286), *Pairwise Complete Regularity and Compactification in Bitopological Spaces*; [Raghavan & Reilly 1977](https://doi.org/10.1112/jlms/s2-15.1.169), *Metrizability of Quasi-Metric Spaces*


### Discrete Cones, Pair Homotopies, and Cube Boundary Spheres

`PaperLib.Topology.TopologicalSpace.ComplementPolyhedralProduct.DiscreteCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalSpace/ComplementPolyhedralProduct/DiscreteCone.lean) · 59 public theorems · 25 definitions · 1,242 lines

This module defines the discrete cone `PaperLib.TopologicalSpace.DiscreteCone Λ` over an arbitrary index type `Λ` as the quotient of `Λ × unitInterval` collapsing `Λ × {0}` to a single apex, equipped with the quotient topology induced by the discrete topology on `Λ`.

**Main Definitions and Results**

- `PaperLib.TopologicalSpace.DiscreteCone`: the discrete cone carrier, with constructors `mk`, `apex`, `base`, subspace `baseSet`, radius map `radius`, radial contraction `scale`, and ray extractor `rayOfRadiusPos`.
- `PaperLib.TopologicalSpace.DiscreteCone.isOpen_iff`, `continuous_iff`, `continuous_lift`, and `continuous_prod_lift`: raywise continuity criteria on `DiscreteCone Λ` and on products `A × DiscreteCone Λ` with a locally compact factor `A`.
- `PaperLib.TopologicalSpace.DiscreteCone.instT2Space`, `instContractibleSpace`, `contractibleSpace_radius_lt_one`, `rayHomeomorphIoc`, and `radiusPosHomeomorph`: separation, contractibility, and punctured-cone product structure.
- `PaperLib.TopologicalSpace.DiscreteCone.finite_rays_of_isCompact`: every compact subset of `DiscreteCone Λ` meets only finitely many positive rays.
- `PaperLib.TopologicalSpace.DiscreteCone.map`, `homeomorphOfEquiv`, `finTwoHomeomorphIcc`, and `exists_pairRetract_icc_of_nontrivial`: functoriality, identification of `DiscreteCone (Fin 2)` with `([-1, 1], {-1, 1})`, and pair retracts for nontrivial `Λ`.
- `PaperLib.TopologicalSpace.DiscreteCone.exists_pairHomotopy_id`: any self-map of `DiscreteCone Λ` fixing every base point is homotopic to the identity through maps preserving `baseSet Λ`.
- `polyhedralProductUnitIntervalBoundaryPreSimplexBoundaryHomeomorphSphere` and `polyhedralProductUnitIntervalBoundarySimplexBoundaryHomeomorphSphere` (in `PaperLib.TopologicalSpace`): homeomorphism between the polyhedral product of `([-1, 1], {-1, 1})` over the simplex boundary and the Euclidean unit sphere.

**Sources**: [Buchstaber & Panov 2015](https://doi.org/10.1090/surv/204), *Toric Topology*; [Bahri, Bendersky, Cohen & Gitler 2010](https://doi.org/10.1016/j.aim.2010.03.026), *The polyhedral product functor: A method of decomposition for moment-angle complexes, arrangements and related spaces*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*


### Flag Asphericity for Discrete-Cone Polyhedral Products

`PaperLib.Topology.TopologicalSpace.ComplementPolyhedralProduct.FlagAsphericity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalSpace/ComplementPolyhedralProduct/FlagAsphericity.lean) · 6 public theorems · 5 definitions · 1,482 lines

For a finite abstract simplicial complex $K$ on vertex set $\iota$ and a family of nonempty discrete sets $(\Lambda_i)_{i \in \iota}$, this module proves that the polyhedral product $(C(\Lambda), B(\Lambda))^K$ of discrete cones modulo their discrete bases is aspherical whenever $K$ is a flag complex, using only standard Lean axioms.

**Main results**

- `PaperLib.TopologicalSpace.pathConnectedSpace_polyhedralProduct`: every polyhedral product over a finite simplicial complex with path-connected ambient factors and nonempty base subsets is path-connected.
- `PaperLib.TopologicalSpace.discreteTopology_baseSet`: the base subspace $B(\Lambda) \subseteq C(\Lambda)$ carries the discrete topology.
- `PaperLib.TopologicalSpace.locallyPathConnectedSpace_polyhedralProduct_discreteCone`: local path-connectedness of $(C(\Lambda), B(\Lambda))^K$.
- `PaperLib.TopologicalSpace.semilocallySimplyConnectedSpace_polyhedralProduct_discreteCone`: semilocal simple connectivity of $(C(\Lambda), B(\Lambda))^K$.
- `PaperLib.TopologicalSpace.isAspherical_polyhedralProduct_discreteCone_of_isFlag_type0`: asphericity of $(C(\Lambda), B(\Lambda))^K$ in universe `Type 0` by induction on vertex cardinality via Whitehead's open-cover gluing theorem.
- `PaperLib.TopologicalSpace.isAspherical_polyhedralProduct_discreteCone_of_isFlag`: universe-polymorphic asphericity of $(C(\Lambda), B(\Lambda))^K$ via compact ray-finiteness reduction to `Type 0`.

**Sources**: [Davis 2011](https://doi.org/10.1007/s10711-011-9654-4), *Right-angularity, flag complexes, asphericity*; [Buchstaber & Panov 2015](https://doi.org/10.1090/surv/204), *Toric Topology*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*


### Universal-cover pair reduction for aspherical CW pairs

`PaperLib.Topology.TopologicalSpace.ComplementPolyhedralProduct.UniversalCoverPair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalSpace/ComplementPolyhedralProduct/UniversalCoverPair.lean) · 2 public theorems · 2 definitions · 668 lines

This module establishes the reduction of the universal cover of a Hausdorff relative CW pair `(X, B)` with aspherical total space `X`, higher-aspherical CW base `B`, and `π₁`-injective inclusion `B ↪ X` to the discrete cone pair `(DiscreteCone Λ, DiscreteCone.baseSet Λ)` indexed by the path components `Λ = ZerothHomotopy (proj ⁻¹' B)` of the lifted base:

1. `PaperLib.TopologicalSpace.cwComplexPathComponent`: every path component of a Hausdorff CW complex `B` inherits a CW complex structure from the cells of `B` whose centres lie in that component.
2. `PaperLib.TopologicalSpace.exists_pairHomotopyEquiv_universalCover_discreteCone`: the lifted pair `(UniversalCover x₀, proj ⁻¹' B)` is pair-homotopy-equivalent to `(DiscreteCone Λ, DiscreteCone.baseSet Λ)` with `Λ` nonempty.
3. `PaperLib.TopologicalSpace.nontrivial_zerothHomotopy_preimage_of_not_homotopyEquiv`: when the base inclusion `B ↪ X` is not a homotopy equivalence, `proj ⁻¹' B` has at least two path components.

**Public declarations** (extracted from source; the module docstring lists none)

`cwComplexPathComponent`, `exists_pairHomotopyEquiv_universalCover_discreteCone`, `nontrivial_zerothHomotopy_preimage_of_not_homotopyEquiv`

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Buchstaber & Panov 2015](https://doi.org/10.1090/surv/204), *Toric Topology*


### Ellentuck Topology, Completely Ramsey Sets, and Galvin–Prikry Baire Corollaries

`PaperLib.Topology.TopologicalSpace.EllentuckGalvinPrikry.CompletelyRamseyBaire` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalSpace/EllentuckGalvinPrikry/CompletelyRamseyBaire.lean) · 19 public theorems · 0 definitions · 328 lines

This module develops supplementary neighborhood, closure, `σ`-algebra, `σ`-ideal, Baire-category, and finite-coloring partition corollaries for the canonical Ellentuck topology (`Descriptive.InfSubNat.ellentuckTopology`) and completely Ramsey / Ramsey-null sets (`Descriptive.IsCompletelyRamsey`, `Descriptive.IsRamseyNull`) on `[ℕ]^∞` (`Descriptive.InfSubNat`), building on `PaperLib.SetTheory.Descriptive.EllentuckTopology` and `PaperLib.SetTheory.Descriptive.GalvinPrikry` under standard Lean axioms.

**Main results**

- `ellentuckSet_inter_basic`, `isOpen_ellentuckTopology_iff`: basic neighborhood intersection refinement and pointwise basis characterization for `Descriptive.InfSubNat.ellentuckTopology`.
- `not_isRamseyNull_ellentuckSet`: no nonempty basic Ellentuck set `[s, A]` (`s < A`) is Ramsey-null.
- `isCompletelyRamsey_ellentuckSet`, `isCompletelyRamsey_of_isClosed_ellentuckTopology`: basic Ellentuck sets and Ellentuck-closed sets are completely Ramsey.
- `Descriptive.IsCompletelyRamsey.symmDiff`, `Descriptive.IsCompletelyRamsey.biUnion_countable`, `Descriptive.IsCompletelyRamsey.biInter_countable`, `Descriptive.IsRamseyNull.biUnion_countable`: closure lemmas in `Descriptive` (enabling dot-notation) for symmetric difference and countable indexed unions/intersections.
- `isCompletelyRamsey_sigmaAlgebra`: bundled 9-operation `σ`-algebra closure summary for completely Ramsey sets.
- `not_isMeagre_ellentuckSet`, `ellentuckSet_inter_countable_dense_open_nonempty`: non-meagerness of `[s, A]` (`s < A`) and intersection with countable families of dense open sets in the Ellentuck topology.
- `completelyRamsey_finiteColoring_homogeneous`, `borel_finiteColoring_homogeneous_basic`, `borel_finiteColoring_homogeneous`: finite-coloring homogeneous partition corollaries for completely Ramsey and Borel colorings.

**Literature-linked results**

- *theorem, exact match* — Basic neighborhood intersection refinement, open-set characterization, basic/closed completely Ramsey sets, indexed countable and 9-operation σ-algebra closure, indexed countable σ-ideal closure, non-meagerness and dense-open Baire intersections, and finite-coloring homogeneous partition theorems. (15 declarations; Ellentuck 1974; Galvin & Prikry 1973; Kechris 1995; Todorcevic 2010)

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Todorcevic 2010](https://openalex.org/W568265359), *Introduction to Ramsey Spaces*; [Ellentuck 1974](https://doi.org/10.2307/2272356), *A new proof that analytic sets are Ramsey*; [Galvin & Prikry 1973](https://doi.org/10.2307/2272055), *Borel sets and Ramsey's theorem*


### Generalized Topology Bases, Canonical Extremes, and Homeomorphisms

`PaperLib.Topology.TopologicalSpace.GeneralizedTopology.Base` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalSpace/GeneralizedTopology/Base.lean) · 19 public theorems · 6 definitions · 341 lines

This module extends `PaperLib.Topology.TopologicalSpace.GeneralizedTopology.Basic` and `PaperLib.Topology.TopologicalSpace.GeneralizedTopology.Continuity` with canonical extreme generalized topologies, base-generated generalized topologies, generalized homeomorphisms, and existential separating results.

**Main definitions**

- `PaperLib.GeneralizedTopology.botGT`, `PaperLib.GeneralizedTopology.topGT`: coarsest (`{∅}`) and discrete (`Set.univ`) generalized topologies on a type.
- `PaperLib.GeneralizedTopology.ofBase`: generalized topology generated by a base `ℬ : Set (Set X)`.
- `PaperLib.GeneralizedTopology.IsGHomeomorph`: generalized homeomorphisms (bijective maps continuous in both directions).

**Main results**

- `PaperLib.GeneralizedTopology.isOpen_biUnion`, `PaperLib.GeneralizedTopology.not_isStrong_botGT`, `PaperLib.GeneralizedTopology.isStrong_topGT`: bounded-union closure and strongness of canonical extremes.
- `PaperLib.GeneralizedTopology.mem_ofBase_iff`, `PaperLib.GeneralizedTopology.subset_ofBase`, `PaperLib.GeneralizedTopology.isStrong_ofBase_iff`, `PaperLib.GeneralizedTopology.ofBase_le_iff`, `PaperLib.GeneralizedTopology.continuous_ofBase_iff`: base generation, strongness, minimality, and continuity criterion.
- `PaperLib.GeneralizedTopology.isGHomeomorph_iff_exists_equiv`, `PaperLib.GeneralizedTopology.isGHomeomorph_iff_equiv_invFun`, `PaperLib.GeneralizedTopology.isGHomeomorph_id`, `PaperLib.GeneralizedTopology.IsGHomeomorph.comp`, `PaperLib.GeneralizedTopology.IsGHomeomorph.symm`, `PaperLib.GeneralizedTopology.isGHomeomorph_ofTopologicalSpace_iff`: characterizations, groupoid closure, and topological compatibility of generalized homeomorphisms.
- `PaperLib.GeneralizedTopology.exists_not_isStrong`, `PaperLib.GeneralizedTopology.exists_isStrong_not_isOpen_inter`: existential separating examples distinguishing generalized topologies from strong generalized topologies and topologies.

**Literature-linked results**

- *theorem, close match* — Characterization of base-generated generalized open sets, strongness criteria, base test for generalized continuity, generalized homeomorphism groupoid laws, and existential separating examples. (19 declarations; Császár 2002; Min 2005)

**Sources**: [Császár 2002](https://doi.org/10.1023/a:1019713018007), *Generalized topology, generalized continuity*; [Min 2005](https://doi.org/10.1007/s10474-005-0218-7), *Some results on generalized topological spaces and generalized systems*; Engelking 1989, *General Topology*; Munkres 2000, *Topology*


### Generalized Topological Spaces

`PaperLib.Topology.TopologicalSpace.GeneralizedTopology.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalSpace/GeneralizedTopology/Basic.lean) · 36 public theorems · 8 definitions · 400 lines

This module defines Császár's generalized topologies (`PaperLib.GeneralizedTopology X`) as families of subsets of a type `X` closed under arbitrary unions, together with strong generalized topologies (`PaperLib.GeneralizedTopology.IsStrong`), closed sets, the generalized closure operator (`PaperLib.GeneralizedTopology.closure`), subspace generalized topologies (`PaperLib.GeneralizedTopology.induce`), generated topologies (`PaperLib.GeneralizedTopology.generatedTopology`), and embeddings from ordinary `TopologicalSpace` structures (`PaperLib.GeneralizedTopology.ofTopologicalSpace`).

**Main definitions**

- `PaperLib.GeneralizedTopology`: structure of a generalized topology on `X` (`carrier`, `sUnion_mem'`), with open-set predicate `PaperLib.GeneralizedTopology.IsOpen`.
- `PaperLib.GeneralizedTopology.IsStrong`: predicate that `Set.univ` is `μ`-open.
- `PaperLib.GeneralizedTopology.IsClosed`, `PaperLib.GeneralizedTopology.closure`: `μ`-closed sets and closure.
- `PaperLib.GeneralizedTopology.induce`: subspace generalized topology on `A : Set X`.
- `PaperLib.GeneralizedTopology.generatedTopology`: ordinary topology $\tau(\mu)$ generated by `μ`.
- `PaperLib.GeneralizedTopology.ofTopologicalSpace`: embedding of a `TopologicalSpace` as a strong generalized topology.

**Main results**

- `PaperLib.GeneralizedTopology.mem_carrier_iff`, `PaperLib.GeneralizedTopology.ext_iff_isOpen`, `PaperLib.GeneralizedTopology.isOpen_sUnion`, `PaperLib.GeneralizedTopology.isOpen_empty`, `PaperLib.GeneralizedTopology.isOpen_iUnion`, `PaperLib.GeneralizedTopology.isClosed_sInter`: extensionality and union/intersection stability of `μ`-open and `μ`-closed sets.
- `PaperLib.GeneralizedTopology.closure_eq_iff_isClosed`, `PaperLib.GeneralizedTopology.closure_closure`, `PaperLib.GeneralizedTopology.mem_closure_iff`: calculus and pointwise characterization of generalized closure.
- `PaperLib.GeneralizedTopology.isOpen_generatedTopology_iff`, `PaperLib.GeneralizedTopology.generatedTopology_ofTopologicalSpace`, `PaperLib.GeneralizedTopology.induce_ofTopologicalSpace`: generated topology basis and compatibility with ordinary topological spaces.

**Literature-linked results**

- *theorem, close match* — Union/intersection stability of μ-open and μ-closed sets, monotonicity and idempotence of generalized closure, and compatibility with classical topological spaces. (36 declarations; Császár 2002; Császár 2005)

**Sources**: [Császár 2002](https://doi.org/10.1023/a:1019713018007), *Generalized topology, generalized continuity*; [Császár 2005](https://doi.org/10.1007/s10474-005-0005-5), *Generalized open sets in generalized topologies*; Engelking 1989, *General Topology*; Bourbaki 1966, *Elements of Mathematics. General Topology. Chapters 1–4*


### Continuity, Connectedness, and Separation for Generalized Topological Spaces

`PaperLib.Topology.TopologicalSpace.GeneralizedTopology.Continuity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalSpace/GeneralizedTopology/Continuity.lean) · 18 public theorems · 5 definitions · 333 lines

This module develops continuity (`PaperLib.GeneralizedTopology.Continuous`, `PaperLib.GeneralizedTopology.ContinuousAt`), connectedness (`PaperLib.GeneralizedTopology.IsConnected`), Hausdorff separation (`PaperLib.GeneralizedTopology.IsT2`), and normality (`PaperLib.GeneralizedTopology.IsNormal`) for Császár generalized topological spaces, together with their compatibility with generated topologies and ordinary topological spaces.

**Main definitions**

- `PaperLib.GeneralizedTopology.Continuous`, `PaperLib.GeneralizedTopology.ContinuousAt`: global and pointwise $\langle \mu_X, \mu_Y \rangle$-continuity.
- `PaperLib.GeneralizedTopology.IsConnected`: connectedness of a generalized topological space.
- `PaperLib.GeneralizedTopology.IsT2`, `PaperLib.GeneralizedTopology.IsNormal`: Hausdorff and normal generalized topological spaces.

**Main results**

- `PaperLib.GeneralizedTopology.continuous_id`, `PaperLib.GeneralizedTopology.Continuous.comp`, `PaperLib.GeneralizedTopology.continuous_const`: identity, composition, and constant maps.
- `PaperLib.GeneralizedTopology.continuous_iff_continuousAt`, `PaperLib.GeneralizedTopology.continuous_iff_isClosed`, `PaperLib.GeneralizedTopology.continuous_ofTopologicalSpace_iff`, `PaperLib.GeneralizedTopology.Continuous.continuous_generatedTopology`: pointwise, closed-set, and generated-topology characterizations of generalized continuity.
- `PaperLib.GeneralizedTopology.isConnected_iff_clopen`, `PaperLib.GeneralizedTopology.IsConnected.induce_range`, `PaperLib.GeneralizedTopology.IsConnected.isPreconnected_range`: clopen characterization and preservation of connectedness under generalized continuity.
- `PaperLib.GeneralizedTopology.isNormal_of_not_isStrong`, `PaperLib.GeneralizedTopology.isNormal_ofTopologicalSpace_iff`: vacuous normality of non-strong spaces and agreement with `NormalSpace` on ordinary topologies.

**Literature-linked results**

- *theorem, close match* — Identity, composition, pointwise, and closed-preimage characterizations of generalized continuity, image connectedness, and compatibility of GT normality with classical spaces. (18 declarations; Császár 2002; Császár 2004; Min 2009)

**Sources**: [Császár 2002](https://doi.org/10.1023/a:1019713018007), *Generalized topology, generalized continuity*; [Császár 2004](https://doi.org/10.1023/b:amhu.0000034362.97008.c6), *Separation axioms for generalized topologies*; [Min 2009](https://doi.org/10.1007/s10474-009-9037-6), *Generalized continuous functions defined by generalized open sets on generalized topological spaces*; Engelking 1989, *General Topology*; Munkres 2000, *Topology*


### Generalized Interior Operator and Closure-Interior Duality

`PaperLib.Topology.TopologicalSpace.GeneralizedTopology.Interior` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalSpace/GeneralizedTopology/Interior.lean) · 22 public theorems · 2 definitions · 315 lines

This module develops Császár's generalized interior operator (`PaperLib.GeneralizedTopology.interior`) on a generalized topological space `(X, μ)`, establishing its order-theoretic characterization as the largest `μ`-open subset of a set, De Morgan duality with `PaperLib.GeneralizedTopology.closure`, unilateral compatibility with binary intersections and unions, agreement with the classical topological interior and closure on `PaperLib.GeneralizedTopology.ofTopologicalSpace`, and sharpness results showing that even in a strong generalized topology, binary intersections need not commute with `μ.interior` and binary unions need not commute with `μ.closure`.

**Main definitions**

- `PaperLib.GeneralizedTopology.interior`: the `μ`-interior of `A : Set X`, defined as the union of all `μ`-open subsets of `A`.
- `PaperLib.GeneralizedTopology.twoOverlapStrongGT`: the strong generalized topology on `Fin 3` with open sets `∅`, `{0, 1}`, `{1, 2}`, and `Set.univ`.

**Main results**

- `PaperLib.GeneralizedTopology.mem_interior_iff`, `PaperLib.GeneralizedTopology.interior_eq_iff_isOpen`, `PaperLib.GeneralizedTopology.interior_interior`: pointwise characterization, fixed-point criterion, and idempotence of `μ.interior`.
- `PaperLib.GeneralizedTopology.interior_eq_compl_closure_compl`, `PaperLib.GeneralizedTopology.closure_eq_compl_interior_compl`: complement duality between `μ.interior` and `μ.closure`.
- `PaperLib.GeneralizedTopology.interior_ofTopologicalSpace`, `PaperLib.GeneralizedTopology.closure_ofTopologicalSpace`: agreement with topological `interior` and `closure` when `μ` arises from an ordinary `TopologicalSpace`.
- `PaperLib.GeneralizedTopology.twoOverlapStrongGT_interior_inter_ne`, `PaperLib.GeneralizedTopology.twoOverlapStrongGT_closure_union_ne`, `PaperLib.GeneralizedTopology.exists_isStrong_interior_inter_ne`, `PaperLib.GeneralizedTopology.exists_isStrong_closure_union_ne`: explicit and existential sharpness results for `interior_inter_subset` and `closure_union_subset` on strong generalized topologies.

**Literature-linked results**

- *theorem, close match* — Maximality, idempotence, and De Morgan closure-interior duality for generalized interior, agreement on classical topologies, and failure of binary intersection/union distributivity. (18 declarations; Császár 2002; Császár 2005)

**Sources**: [Császár 2002](https://doi.org/10.1023/a:1019713018007), *Generalized topology, generalized continuity*; [Császár 2005](https://doi.org/10.1007/s10474-005-0005-5), *Generalized open sets in generalized topologies*; Engelking 1989, *General Topology*; Bourbaki 1966, *Elements of Mathematics. General Topology. Chapters 1–4*


### Separation Axioms and Convergence in Generalized Topological Spaces

`PaperLib.Topology.TopologicalSpace.GeneralizedTopology.Separation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalSpace/GeneralizedTopology/Separation.lean) · 45 public theorems · 8 definitions · 441 lines

This module develops separation axioms (`PaperLib.GeneralizedTopology.IsGT0`, `PaperLib.GeneralizedTopology.IsGT1`, `PaperLib.GeneralizedTopology.IsSeparatedGT0`, `PaperLib.GeneralizedTopology.IsSeparatedGT1`) and generalized topological filter/sequential convergence and cluster points (`PaperLib.GeneralizedTopology.GTTendsto`, `PaperLib.GeneralizedTopology.GTConvergesTo`, `PaperLib.GeneralizedTopology.GTClusterPt`, `PaperLib.GeneralizedTopology.IsGTClusterPt`) for Császár generalized topologies.

**Main definitions**

- `PaperLib.GeneralizedTopology.IsSeparatedGT0`, `PaperLib.GeneralizedTopology.IsSeparatedGT1`: unstrong $T_0$ and $T_1$ point-separation predicates.
- `PaperLib.GeneralizedTopology.IsGT0`, `PaperLib.GeneralizedTopology.IsGT1`: strong $\mu$-$T_0$ and $\mu$-$T_1$ generalized topological spaces.
- `PaperLib.GeneralizedTopology.GTTendsto`, `PaperLib.GeneralizedTopology.GTConvergesTo`: filter and sequential convergence in a generalized topology.
- `PaperLib.GeneralizedTopology.GTClusterPt`, `PaperLib.GeneralizedTopology.IsGTClusterPt`: filter and sequential cluster points in a generalized topology.

**Main results**

- `PaperLib.GeneralizedTopology.IsGT1.isGT0`, `PaperLib.GeneralizedTopology.IsGT1.isClosed_singleton`, `PaperLib.GeneralizedTopology.isGT1_iff_isStrong_forall_isClosed_singleton`: separation hierarchy and closed-singleton characterization of $\mu$-$T_1$ spaces.
- `PaperLib.GeneralizedTopology.isGT0_ofTopologicalSpace_iff`, `PaperLib.GeneralizedTopology.isGT1_ofTopologicalSpace_iff`: agreement with `T0Space` and `T1Space` on ordinary topologies.
- `PaperLib.GeneralizedTopology.IsGHomeomorph.isGT0`, `PaperLib.GeneralizedTopology.IsGHomeomorph.isGT1`: invariance under generalized homeomorphisms.
- `PaperLib.GeneralizedTopology.gtConvergesTo_iff_eventually`, `PaperLib.GeneralizedTopology.isGTClusterPt_iff_frequently`, `PaperLib.GeneralizedTopology.GTConvergesTo.isGTClusterPt`, `PaperLib.GeneralizedTopology.gtConvergesTo_ofTopologicalSpace_iff`, `PaperLib.GeneralizedTopology.isGTClusterPt_ofTopologicalSpace_iff`: characterizations, continuity preservation, and topological compatibility of generalized convergence and cluster points.

**Literature-linked results**

- *theorem, close match* — Closed-singleton characterization of μ-T₁ spaces, separation hierarchy T₂ ⟹ T₁ ⟹ T₀, uniqueness of generalized limits under T₂, and preservation under generalized continuous maps. (45 declarations; Sarsak 2011; Császár 2004)

**Sources**: [Sarsak 2011](https://doi.org/10.1007/s10474-010-0066-y), *New separation axioms in generalized topological spaces*; [Császár 2004](https://doi.org/10.1023/b:amhu.0000034362.97008.c6), *Separation axioms for generalized topologies*; Engelking 1989, *General Topology*; Bourbaki 1966, *Elements of Mathematics. General Topology. Chapters 1–4*


### Loop-Space, Homotopy-Pullback, and Vector-Bundle Orientation Bridge

`PaperLib.Topology.TopologicalSpace.LoopHomotopyPullbackInterop.LoopPullbackOrient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalSpace/LoopHomotopyPullbackInterop/LoopPullbackOrient.lean) · 74 public theorems · 10 definitions · 1,326 lines

Interoperability theorems connecting pointed homotopy pullbacks, path and loop spaces, `ZerothHomotopy` and higher homotopy groups under index equivalences, `commHomotopy` and `compCommHomotopy` identities, and coherent `TauCeti.VectorBundleOrientation` pullbacks along `HomotopyPullback.fst` and `HomotopyPullback.snd`, using standard Lean axioms.

**Main definitions**

- `homotopyPullbackUniqueHomeomorphPath`, `homotopyPullbackPointEquivLoopSpace`: explicit homeomorphisms from pointed homotopy pullbacks over singleton domains to `Path x₀ y₀` and `Ω X x₀`.
- `loopSpaceMap`, `homotopyPullbackPointMap`, `zerothHomotopyMap`: functorial maps induced by based and unbased continuous maps on loop spaces, pointed homotopy pullbacks, and `ZerothHomotopy`.
- `homotopyPullbackPointZerothEquivFundamentalGroup`, `zerothHomotopyLoopSpaceEquivCongr`, `homotopyPullbackPointHomotopyGroupShiftOfEq`, `homotopyPullbackPointHomotopyGroupShift`: equivalences and dimension-shifting group isomorphisms connecting `ZerothHomotopy` and `HomotopyGroup M` of pointed homotopy pullbacks to `FundamentalGroup X x₀` and `HomotopyGroup (M ⊕ Fin 1) X x₀`.
- `unitAddCircleWindingOneLoop`: standard winding-number-one loop in `Ω UnitAddCircle 0`.

**Main results**

- `homotopyPullbackPointEquivLoopSpace_natural`, `homotopyPullbackPointEquivLoopSpace_symm_natural`, `homotopyPullbackPointZerothEquivFundamentalGroup_natural`, `homotopyPullbackPointHomotopyGroupShift_natural`: naturality of the loop-space homeomorphism, fundamental-group equivalence, and dimension-shifting homotopy-group isomorphism.
- `vectorBundleOrientation_homotopyPullback_trivial_compat`, `vectorBundleOrientation_homotopyPullback_compat`, `vectorBundleOrientation_homotopyPullback_chart_compat`, `vectorBundleOrientation_commHomotopy_compat`, `vectorBundleOrientation_fromPullback_compat`: coherence of pulled-back `TauCeti.VectorBundleOrientation` sections across connecting paths, commuting homotopies, universal lifts, and strict pullbacks.
- `fundamentalGroup_unitAddCircleWindingOneLoop_ne_one`, `nontrivial_homotopyPullback_zerothHomotopy_unitAddCircle`: nontriviality of the winding-number-one loop and of `ZerothHomotopy` of the pointed homotopy pullback over `UnitAddCircle`.

**Literature-linked results**

- *theorem, close match* — Pointed homotopy pullback–loop space homeomorphism, functorial loop and π₀ maps, π₀(* ×^h_X *) ≃ π₁(X, x₀) equivalence, and higher homotopy group shift isomorphisms. (8 declarations; Hatcher 2001; Spanier 1981)
- *theorem, close match* — Naturality of the loop-space homotopy group shift, compatibility of pulled-back vector bundle orientations across homotopy pullbacks, and winding-one witness on ℝ/ℤ. (5 declarations; Hatcher 2001; Spanier 1981)

**Sources**: [Hatcher 2001](https://openalex.org/W3040586665), *Algebraic Topology*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*


### Relational Alexandroff Topologies, Reachability Closures, and the $wR_0$ Axiom

`PaperLib.Topology.TopologicalSpace.Relational.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalSpace/Relational/Basic.lean) · 110 public theorems · 15 definitions · 1,236 lines

This module develops general-topological infrastructure for relational Alexandroff topologies induced by arbitrary binary transition relations $R : X \to X \to \mathrm{Prop}$, reachability closures under `Relation.ReflTransGen R`, global singleton-closure cores $\bigcap_{x \in X} \overline{\{x\}}$, and Di Maio's $wR_0$ separation axiom, together with concrete nontrivial separation and connectedness witnesses.

**Main declarations**

- `PaperLib.TopologicalSpace.relPreimage`, `PaperLib.TopologicalSpace.IsForwardInvariant`, `PaperLib.TopologicalSpace.IsBackwardInvariant`: relational predecessor operator $R^{-1}(A) = \{x \in X \mid \exists y \in A,\, R\,x\,y\}$ and forward/backward $R$-invariance predicates on subsets of $X$, with complete-lattice stability and `Relation.ReflTransGen` extension.
- `PaperLib.Topology.relational`, `PaperLib.Topology.IsRelationalTopology`, `PaperLib.Topology.WithRelational`: the relational Alexandroff topology constructor, Prop-valued mixin class, and type synonym equipping a carrier with `PaperLib.Topology.relational R`, with `AlexandrovDiscrete`, reachability closure, specialization, singleton open/closed/clopen, and continuity characterizations.
- `PaperLib.TopologicalSpace.singletonClosureCore`: the global singleton-closure core $\bigcap_{x \in X} \overline{\{x\}}$ of an arbitrary topological space, characterized as the set of points belonging to every nonempty closed subset.
- `PaperLib.TopologicalSpace.WR0Space`: Di Maio's $wR_0$ separation axiom requiring $\bigcap_{x \in X} \overline{\{x\}} = \emptyset$, with homeomorphism invariance, nontrivial $T_1$ inclusion, nonempty subsingleton refutation, connectedness of non-$wR_0$ spaces (`PaperLib.TopologicalSpace.connectedSpace_of_singletonClosureCore_nonempty`, `PaperLib.TopologicalSpace.connectedSpace_of_not_wr0Space`), and relational global-reachability `List.TFAE` characterization (`PaperLib.Topology.IsRelationalTopology.singletonClosureCore_nonempty_tfae`).
- `PaperLib.TopologicalSpace.absorbingFin3Rel`, `PaperLib.TopologicalSpace.branchingFin3Rel`: concrete 3-state absorbing and branching transition systems on `Fin 3`, alongside indiscrete and discrete `Bool` relational spaces witnessing sharpness of the separation and connectedness implications.

**Literature-linked results**

- *theorem, close match* — Reachability-closure and Alexandroff-discreteness characterizations for relational topologies together with connectedness and relational core TFAE results for Di Maio's wR_0 axiom (digitized 2015 OpenAlex record for Di Maio 1985). (12 declarations; Alexandroff 1937; Di Maio 2015; Stong 1966; Reilly 1992)

**Sources**: Engelking 1989, *General Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Alexandroff 1937](http://mathnet.ru/eng/msb/v44/i3/p501), *Diskrete Räume*; [Di Maio 2015](https://openalex.org/W7005778472), *A Separation Axiom Weaker Than R0*; [Stong 1966](https://doi.org/10.1090/s0002-9947-1966-0195042-2), *Finite Topological Spaces*; [Reilly 1992](https://doi.org/10.1016/0166-8641(92)90106-a), *On non-Hausdorff spaces*


### Semitopologies, Continuity, Topens, Separation, and Regularity

`PaperLib.Topology.TopologicalSpace.Semitopology.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalSpace/Semitopology/Basic.lean) · 116 public theorems · 39 definitions · 1,047 lines

This module develops the axiomatic theory of **semitopologies** (`PaperLib.Semitopology`): collections of open subsets containing `∅` and `Set.univ` and closed under arbitrary unions, without requiring closure under finite intersections. It covers generated and extremal semitopologies, the inclusion partial order, continuity and local constancy, bundled continuous maps, transitive sets, topens, maximal topens, intertwinedness, $T_0$/$T_1$/$T_2$ separation, interior and communities, the regularity hierarchy and unconflictedness, discreteness of quasiregular $T_2$ spaces, and finite witnesses under standard Lean axioms.

**Main definitions**

- `PaperLib.Semitopology`, `PaperLib.Semitopology.IsOpen`, `PaperLib.Semitopology.ofTopologicalSpace`, `PaperLib.Semitopology.opens`, `PaperLib.Semitopology.nonemptyOpens`, `PaperLib.Semitopology.discrete`, `PaperLib.Semitopology.indiscrete`, `PaperLib.Semitopology.generateFrom`, `PaperLib.Semitopology.instPartialOrder`.
- `PaperLib.Semitopology.Continuous`, `PaperLib.Semitopology.ContinuousAt`, `PaperLib.Semitopology.ContinuousOn`, `PaperLib.Semitopology.IsLocallyConstantAt`, `PaperLib.Semitopology.IsLocallyConstant`, `PaperLib.Semitopology.ContinuousMap`.
- `PaperLib.Semitopology.IsTransitive`, `PaperLib.Semitopology.IsTopen`, `PaperLib.Semitopology.IsMaximalTopen`, `PaperLib.Semitopology.Intertwined`, `PaperLib.Semitopology.intertwinedSet`, `PaperLib.Semitopology.TopIndistinguishable`, `PaperLib.Semitopology.T0Space`, `PaperLib.Semitopology.T1Space`, `PaperLib.Semitopology.T2Space`.
- `PaperLib.Semitopology.interior`, `PaperLib.Semitopology.community`, `PaperLib.Semitopology.communitySet`, `PaperLib.Semitopology.IsQuasiregularPoint`, `PaperLib.Semitopology.IsWeaklyRegularPoint`, `PaperLib.Semitopology.IsRegularPoint`, `PaperLib.Semitopology.IsRegularSpace`, `PaperLib.Semitopology.IsWeaklyRegularSpace`, `PaperLib.Semitopology.IsQuasiregularSpace`, `PaperLib.Semitopology.IsUnconflictedPoint`, `PaperLib.Semitopology.IsConflictedPoint`.

**Main results**

- `PaperLib.Semitopology.ext`, `PaperLib.Semitopology.isOpen_iUnion`, `PaperLib.Semitopology.isOpen_union`, `PaperLib.Semitopology.generateFrom_le_iff`.
- `PaperLib.Semitopology.continuous_iff_forall_continuousAt`, `PaperLib.Semitopology.isLocallyConstant_iff_continuous_discrete`.
- `PaperLib.Semitopology.IsTopen.existsUnique_isMaximalTopen`, `PaperLib.Semitopology.t2Space_iff_forall_intertwinedSet_eq_singleton`.
- `PaperLib.Semitopology.isRegularPoint_tfae`, `PaperLib.Semitopology.eq_discrete_of_isQuasiregularSpace_t2Space`.

**Literature-linked results**

- *theorem, exact match* — Maximal topen decomposition, T_2 intertwined characterization, and regular/quasiregular separation theorems. (6 declarations; Gabbay 2024; Gabbay 2026; Engelking 1989)

**Sources**: Engelking 1989, *General Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Gabbay 2024](https://doi.org/10.48550/arxiv.2402.03253), *Semitopology: distributed collaborative action via topology, algebra, and logic*; [Gabbay 2026](https://doi.org/10.1017/s096012952510042x), *Semiframes: the algebra of semitopologies and actionable coalitions*


### Closures, Closed Neighborhoods, Intertwinedness, and Regular Partitions in Semitopologies

`PaperLib.Topology.TopologicalSpace.Semitopology.Closure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalSpace/Semitopology/Closure.lean) · 124 public theorems · 12 definitions · 987 lines

This module develops the closed-set and closure theory of **semitopologies** (`PaperLib.Semitopology`): the neighborhood-intersection closure operator, closed and clopen sets, complement duality between `PaperLib.Semitopology.interior` and `PaperLib.Semitopology.closure`, closed neighborhoods and minimal closed neighborhoods, irreducible closed sets, density, regular open and regular closed sets, frontiers, closure characterizations of continuity, transitive sets, topens, maximal topens, and intertwined sets, weak-regularity and regularity characterizations via closed neighborhoods, clopen singletons in Hausdorff spaces, clopen community partitions of regular semitopological spaces, and finite witnesses illustrating failure of finite-union closedness and overlapping community frontiers.

**Main definitions**

- `PaperLib.Semitopology.closure`, `PaperLib.Semitopology.IsClosed`, `PaperLib.Semitopology.closeds`, `PaperLib.Semitopology.IsClopen`, `PaperLib.Semitopology.Dense`, `PaperLib.Semitopology.IsRegularOpen`, `PaperLib.Semitopology.IsRegularClosed`, `PaperLib.Semitopology.frontier`.
- `PaperLib.Semitopology.IsClosedNbhdOf`, `PaperLib.Semitopology.IsClosedNbhd`, `PaperLib.Semitopology.IsMinimalClosedNbhd`, `PaperLib.Semitopology.IsIrreducibleClosed`.

**Main results**

- `PaperLib.Semitopology.isClosed_iff_isOpen_compl`, `PaperLib.Semitopology.isOpen_iff_isClosed_compl`, `PaperLib.Semitopology.isClosed_sInter`, `PaperLib.Semitopology.closure_eq_sInter_isClosed`, `PaperLib.Semitopology.interior_compl`, `PaperLib.Semitopology.closure_compl`, `PaperLib.Semitopology.continuous_tfae`, `PaperLib.Semitopology.isRegularOpen_interior_closure`, `PaperLib.Semitopology.isRegularClosed_closure_interior`.
- `PaperLib.Semitopology.intertwined_iff_forall_mem_closure`, `PaperLib.Semitopology.intertwinedSet_eq_sInter_closure_opens`, `PaperLib.Semitopology.intertwinedSet_eq_sInter_isClosedNbhdOf`, `PaperLib.Semitopology.isClosed_intertwinedSet`, `PaperLib.Semitopology.isWeaklyRegularPoint_tfae`, `PaperLib.Semitopology.IsWeaklyRegularPoint.closure_community_eq_intertwinedSet`, `PaperLib.Semitopology.isRegularPoint_iff_weaklyRegular_and_forall_intertwinedSet_eq`, `PaperLib.Semitopology.IsRegularPoint.isMinimalClosedNbhd_intertwinedSet`, `PaperLib.Semitopology.isRegularPoint_of_isMinimalClosedNbhd_intertwinedSet_of_quasiregular`, `PaperLib.Semitopology.IsRegularPoint.isClopen_singleton_of_t2`.
- `PaperLib.Semitopology.IsTopen.closure_eq_intertwinedSet`, `PaperLib.Semitopology.IsTopen.isMaximalTopen_interior_closure`, `PaperLib.Semitopology.t1Space_iff_forall_isClosed_singleton`, `PaperLib.Semitopology.t0Space_iff_injective_closure_singleton`, `PaperLib.Semitopology.IsRegularPoint.not_isRegularPoint_of_mem_frontier_community`, `PaperLib.Semitopology.IsRegularSpace.equivalence_intertwined`.

**Literature-linked results**

- *theorem, exact match* — Duality between interior and closure, regular-open communities, closed-neighborhood intertwinedness, and clopen partition of regular spaces. (8 declarations; Gabbay 2024; Gabbay 2026; Engelking 1989)

**Sources**: Engelking 1989, *General Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Gabbay 2024](https://doi.org/10.48550/arxiv.2402.03253), *Semitopology: distributed collaborative action via topology, algebra, and logic*; [Gabbay 2026](https://doi.org/10.1017/s096012952510042x), *Semiframes: the algebra of semitopologies and actionable coalitions*


### Nonempty Open Interiors, All-but-$f$-many Semitopologies, and $n$-Twined Quorum Spaces

`PaperLib.Topology.TopologicalSpace.Semitopology.QuorumSets` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalSpace/Semitopology/QuorumSets.lean) · 44 public theorems · 3 definitions · 753 lines

This module develops quorum-intersection properties on semitopological spaces (`PaperLib.Semitopology`): subsets with nonempty open interior and their complement duality with `PaperLib.Semitopology.Dense`, the all-but-`f`-many semitopology `PaperLib.Semitopology.allBut` on `Fin N` (together with its open-interior, density, discrete, indiscrete, and intersection-closure characterizations), and `n`-twined semitopologies (`PaperLib.Semitopology.IsNTwined`), including monotonicity in `n`, characterizations via density of finite intersections and `PaperLib.Semitopology.IsTopen`, the exact `n * f < N` threshold for `PaperLib.Semitopology.allBut`, and concrete sharpness and non-topological witnesses.

**Main definitions**

- `PaperLib.Semitopology.HasNonemptyOpenInterior`, `PaperLib.Semitopology.allBut`, `PaperLib.Semitopology.IsNTwined`.

**Main results**

- `PaperLib.Semitopology.hasNonemptyOpenInterior_def`, `PaperLib.Semitopology.hasNonemptyOpenInterior_iff`, `PaperLib.Semitopology.hasNonemptyOpenInterior_iff_interior_nonempty`, `PaperLib.Semitopology.dense_iff_not_hasNonemptyOpenInterior_compl`, `PaperLib.Semitopology.hasNonemptyOpenInterior_iff_not_dense_compl`, `PaperLib.Semitopology.Dense.mono`, `PaperLib.Semitopology.dense_univ`, `PaperLib.Semitopology.dense_empty_iff`.
- `PaperLib.Semitopology.isOpen_allBut_iff`, `PaperLib.Semitopology.allBut_def`, `PaperLib.Semitopology.mem_nonemptyOpens_allBut_iff`, `PaperLib.Semitopology.mem_nonemptyOpens_allBut_iff_of_lt`, `PaperLib.Semitopology.hasNonemptyOpenInterior_allBut_iff`, `PaperLib.Semitopology.hasNonemptyOpenInterior_allBut_iff_of_lt`, `PaperLib.Semitopology.dense_allBut_iff`, `PaperLib.Semitopology.dense_allBut_of_eq`, `PaperLib.Semitopology.allBut_eq_discrete_iff`, `PaperLib.Semitopology.allBut_eq_indiscrete_iff`, `PaperLib.Semitopology.forall_isOpen_inter_allBut_iff`.
- `PaperLib.Semitopology.isNTwined_def`, `PaperLib.Semitopology.isNTwined_iff`, `PaperLib.Semitopology.isNTwined_zero_iff`, `PaperLib.Semitopology.isNTwined_one`, `PaperLib.Semitopology.isNTwined_two_iff`, `PaperLib.Semitopology.isNTwined_three_iff`, `PaperLib.Semitopology.isNTwined_two_iff_isTopen_univ`, `PaperLib.Semitopology.IsNTwined.mono_of_pos`, `PaperLib.Semitopology.IsNTwined.mono`, `PaperLib.Semitopology.isNTwined_succ_iff_inter_dense`, `PaperLib.Semitopology.isNTwined_two_iff_forall_nonemptyOpens_dense`, `PaperLib.Semitopology.isNTwined_succ_iff_hasNonemptyOpenInterior_dense`, `PaperLib.Semitopology.isNTwined_allBut_of_mul_lt`, `PaperLib.Semitopology.isNTwined_allBut_iff`, `PaperLib.Semitopology.isNTwined_allBut_iff_of_lt`, and concrete witnesses (`PaperLib.Semitopology.allBut_zero_zero_isNTwined`, `PaperLib.Semitopology.allBut_one_one_isNTwined`, `PaperLib.Semitopology.allBut_four_one_isNTwined_three`, `PaperLib.Semitopology.not_isNTwined_four_allBut_four_one`, `PaperLib.Semitopology.not_forall_isOpen_inter_allBut_four_one`).

**Literature-linked results**

- *theorem, exact match* — Complement duality with density and tight n-twined quorum bounds for allBut(N, f). (6 declarations; Gabbay 2024; Gabbay 2026)

**Sources**: Engelking 1989, *General Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Gabbay 2024](https://doi.org/10.48550/arxiv.2402.03253), *Semitopology: distributed collaborative action via topology, algebra, and logic*; [Gabbay 2026](https://doi.org/10.1017/s096012952510042x), *Semiframes: the algebra of semitopologies and actionable coalitions*


### Pointwise, Strongly, and Strictly Fréchet–Urysohn Spaces and Strong $\alpha_4$-Spaces

`PaperLib.Topology.TopologicalSpace.Sequences.FrechetUrysohn` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalSpace/Sequences/FrechetUrysohn.lean) · 73 public theorems · 11 definitions · 764 lines

This module extends `Mathlib.Topology.Sequences` with pointwise and global sequential convergence properties between first-countability and the Fréchet–Urysohn property, together with the strong $\alpha_4$ property and the sequential fan separation witness $S_\omega$.

**Main definitions**

- `PaperLib.FrechetUrysohnAt`: pointwise Fréchet–Urysohn property at a point $x \in X$.
- `PaperLib.StronglyFrechetUrysohnAt`, `PaperLib.StronglyFrechetUrysohnSpace`: pointwise and global strongly Fréchet–Urysohn (countably bi-sequential) properties.
- `PaperLib.StrictlyFrechetUrysohnAt`, `PaperLib.StrictlyFrechetUrysohnSpace`: pointwise and global strictly Fréchet–Urysohn properties.
- `PaperLib.StrongAlpha4At`, `PaperLib.StrongAlpha4Space`: pointwise and global strong $\alpha_4$ sheaf-amalgamation properties.
- `PaperLib.SeqFan`: the sequential fan $S_\omega$ on $(\mathbb{N} \times \mathbb{N}) \oplus \mathrm{Unit}$ with its topology `PaperLib.instTopologicalSpaceSeqFan`, fan points `PaperLib.SeqFan.pt`, apex `PaperLib.SeqFan.apex`, and basic neighborhoods `PaperLib.SeqFan.basicNbhd`.

**Main results**

- **Permanence**: `PaperLib.Topology.IsInducing.*`, `PaperLib.Homeomorph.*_iff`, and `PaperLib.Subtype.inst*` for strictly/strongly Fréchet–Urysohn and strong $\alpha_4$-spaces.
- **Implication chain**: `PaperLib.FirstCountableTopology.strictlyFrechetUrysohnSpace`, `PaperLib.StrictlyFrechetUrysohnSpace.toStronglyFrechetUrysohnSpace`, `PaperLib.StronglyFrechetUrysohnSpace.toFrechetUrysohnSpace`, `PaperLib.StronglyFrechetUrysohnSpace.toStrongAlpha4Space`, and the equivalence `PaperLib.stronglyFrechetUrysohnSpace_iff_frechetUrysohnSpace_and_strongAlpha4Space`.
- **Witnesses**: positive witnesses on $\mathbb{R}$ (`PaperLib.strictlyFrechetUrysohnSpace_real`, `PaperLib.stronglyFrechetUrysohnSpace_real`, `PaperLib.strongAlpha4Space_real`), and separation via `PaperLib.SeqFan` (`PaperLib.instT2SpaceSeqFan`, `PaperLib.instFrechetUrysohnSpaceSeqFan`, `PaperLib.SeqFan.not_strongAlpha4At_apex`, `PaperLib.not_strongAlpha4Space_seqFan`, `PaperLib.not_stronglyFrechetUrysohnSpace_seqFan`, `PaperLib.not_strictlyFrechetUrysohnSpace_seqFan`, `PaperLib.not_firstCountableTopology_seqFan`, `PaperLib.exists_t2Space_frechetUrysohnSpace_not_strongAlpha4Space`).

**Literature-linked results**

- *theorem, exact match* — Characterization of strongly Fréchet-Urysohn spaces as Fréchet-Urysohn strong α_4-spaces and failure of the α_4 and strong Fréchet-Urysohn properties on the Hausdorff Fréchet-Urysohn sequential fan S_ω. (5 declarations; Siwiec 1971; Nyikos 1981; Nyikos 1992)

**Sources**: Engelking 1989, *General Topology*; [Arhangel'skii & Tkachenko 2008](https://doi.org/10.2991/978-94-91216-35-0), *Topological Groups and Related Structures*; [Siwiec 1971](https://doi.org/10.1016/0016-660x(71)90120-6), *Sequence-covering and countably bi-quotient mappings*; [Nyikos 1981](https://doi.org/10.1090/s0002-9939-1981-0630057-2), *Metrizability and the Fréchet-Urysohn property in topological groups*; [Nyikos 1992](https://doi.org/10.1016/0166-8641(92)90021-q), *Subsets of ωω and the Fréchet-Urysohn and αi-properties*


### Inverse Fiber Properties, Closed-Map Lifting, and Hausdorff Non-Regular Counterexamples

`PaperLib.Topology.TopologicalSpace.Sequences.InverseFiber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalSpace/Sequences/InverseFiber.lean) · 81 public theorems · 14 definitions · 1,188 lines

This module develops inverse fiber properties for surjective continuous maps between Hausdorff spaces, proves closedness and sequential-convergence lifting theorems, and constructs a genuine Hausdorff non-regular counterexample demonstrating the necessity of regularity.

**Main definitions**

- `PaperLib.TopologicalSpace.IsInverseFiberProperty`, `PaperLib.TopologicalSpace.IsCompactInverseFiberProperty`, `PaperLib.TopologicalSpace.IsCountablyCompactInverseFiberProperty`, `PaperLib.TopologicalSpace.IsSeqCompactInverseFiberProperty`, `PaperLib.TopologicalSpace.IsRegularInverseFiberProperty`, `PaperLib.TopologicalSpace.IsRegularCompactInverseFiberProperty`, `PaperLib.TopologicalSpace.IsRegularCountablyCompactInverseFiberProperty`, `PaperLib.TopologicalSpace.IsRegularSeqCompactInverseFiberProperty`: inverse fiber transfer properties across compact, countably compact, sequentially compact, and regular Hausdorff domains.
- `PaperLib.TopologicalSpace.OmegaSeqSplitSpace`: the split-apex ordinal space $\Omega_{\mathrm{seq}} = (\Omega_0 \times \mathrm{OnePoint}\,\mathbb{N}) \oplus \mathrm{Unit}$ with its topology `PaperLib.TopologicalSpace.instTopologicalSpaceOmegaSeqSplitSpace`, canonical inclusion `PaperLib.TopologicalSpace.OmegaSeqSplitSpace.inl`, apex `PaperLib.TopologicalSpace.OmegaSeqSplitSpace.apex`, basic neighborhoods `PaperLib.TopologicalSpace.OmegaSeqSplitSpace.basicNbhd`, and projection `PaperLib.TopologicalSpace.OmegaSeqSplitSpace.proj`.

**Main results**

- **Closedness and inverse-fiber preservation**: `PaperLib.TopologicalSpace.isSeqCompact_inter_isClosed`, `PaperLib.TopologicalSpace.isCountablyCompact_inter_isClosed`, `PaperLib.TopologicalSpace.mem_of_mem_closure_of_isClosed_fiber_of_isClosed_image`, `PaperLib.TopologicalSpace.isClosed_of_isSeqCompact_of_forall_sequentialSpace`, `PaperLib.TopologicalSpace.isClosed_of_isCountablyCompact_of_forall_frechetUrysohnSpace`, `PaperLib.TopologicalSpace.isCompact_of_isSeqCompact_inverseFiber`, `PaperLib.TopologicalSpace.isClosed_of_isSeqCompact_regularInverseFiber`, `PaperLib.TopologicalSpace.isClosed_of_isCountablyCompact_regularInverseFiber`, `PaperLib.TopologicalSpace.firstCountableTopology_of_compact_inverseFiber`, `PaperLib.TopologicalSpace.firstCountableTopology_of_countablyCompact_regularInverseFiber`, `PaperLib.TopologicalSpace.firstCountableTopology_of_seqCompact_regularInverseFiber`.
- **Closed-map lifting and positive witnesses**: `PaperLib.TopologicalSpace.stronglyFrechetUrysohnSpace_of_isClosedMap_firstCountable_fibers`, `PaperLib.TopologicalSpace.strictlyFrechetUrysohnSpace_of_isClosedMap_firstCountable_fibers`, `PaperLib.TopologicalSpace.positiveWitness_unitInterval_prod`, `PaperLib.TopologicalSpace.positiveWitness_real_prod`.
- **Counterexample**: `PaperLib.TopologicalSpace.instT2SpaceOmegaSeqSplitSpace`, `PaperLib.TopologicalSpace.not_regularSpace_omegaSeqSplitSpace`, `PaperLib.TopologicalSpace.instSeqCompactSpaceOmegaSeqSplitSpace`, `PaperLib.TopologicalSpace.instCountablyCompactSpaceOmegaSeqSplitSpace`, `PaperLib.TopologicalSpace.OmegaSeqSplitSpace.continuous_proj`, `PaperLib.TopologicalSpace.OmegaSeqSplitSpace.surjective_proj`, `PaperLib.TopologicalSpace.OmegaSeqSplitSpace.isClosedMap_proj`, `PaperLib.TopologicalSpace.OmegaSeqSplitSpace.firstCountableTopology_fiber`, `PaperLib.TopologicalSpace.OmegaSeqSplitSpace.not_firstCountableTopology`, `PaperLib.TopologicalSpace.OmegaSeqSplitSpace.isSeqCompact_range_inl`, `PaperLib.TopologicalSpace.OmegaSeqSplitSpace.not_isClosed_range_inl`, `PaperLib.TopologicalSpace.OmegaSeqSplitSpace.not_sequentialSpace`, `PaperLib.TopologicalSpace.not_isCountablyCompactInverseFiberProperty_firstCountableTopology`, `PaperLib.TopologicalSpace.not_isSeqCompactInverseFiberProperty_firstCountableTopology`, `PaperLib.TopologicalSpace.not_isSeqCompactInverseFiberProperty_isClosed_of_isSeqCompact`, and the countably compact closedness counterexample (`not_isCountablyCompactInverseFiberProperty_isClosed_of_isCountablyCompact` in `PaperLib.TopologicalSpace`).

**Literature-linked results**

- *theorem, close match* — Lifting of first-countability and strong/strict Fréchet-Urysohn properties along closed maps with first-countable compact/regular-countably-compact fibers, and failure without regularity on OmegaSeqSplitSpace. (5 declarations; Arhangel'skii & Tkachenko 2008; Engelking 1989)

**Sources**: [Arhangel'skii & Tkachenko 2008](https://doi.org/10.2991/978-94-91216-35-0), *Topological Groups and Related Structures*; Engelking 1989, *General Topology*; [Gabriyelyan & Ka̧kol 2015](https://doi.org/10.1016/j.topol.2015.04.015), *On topological spaces and topological groups with certain local countable networks*


### $\varkappa$-Fréchet–Urysohn, Strongly $\varkappa$-Fréchet–Urysohn, and Sequence Absorption

`PaperLib.Topology.TopologicalSpace.Sequences.KappaFrechetUrysohn` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalSpace/Sequences/KappaFrechetUrysohn.lean) · 69 public theorems · 9 definitions · 1,100 lines

This module develops $\varkappa$-Fréchet–Urysohn spaces, strongly $\varkappa$-Fréchet–Urysohn spaces, and families of subsets absorbing convergent sequences, together with their permanence properties, topological group theorems, inductive-limit and hemicompact absorption criteria, and Hausdorff separation witnesses.

**Main definitions**

- `PaperLib.KappaFrechetUrysohnAt`, `PaperLib.KappaFrechetUrysohnSpace`: pointwise and global $\varkappa$-Fréchet–Urysohn properties (approximating closure points of open sets by sequences).
- `PaperLib.StronglyKappaFrechetUrysohnAt`, `PaperLib.StronglyKappaFrechetUrysohnSpace`: pointwise and global strongly $\varkappa$-Fréchet–Urysohn properties (diagonalizing antitone sequences of open sets).
- `PaperLib.AbsorbsConvergentSeqs`, `PaperLib.AbsorbsConvergentSeqsIndexed`: unindexed and indexed families of subsets absorbing all convergent sequences.
- `PaperLib.ArensFort`: the countable Hausdorff Arens–Fort space on $\mathbb{N} \times \mathbb{N}$ with points `PaperLib.ArensFort.pt`, non-isolated origin `PaperLib.ArensFort.origin`, and topology `PaperLib.instTopologicalSpaceArensFort`.

**Main results**

- **Implication hierarchy**: `PaperLib.FrechetUrysohnSpace.toKappaFrechetUrysohnSpace`, `PaperLib.StronglyFrechetUrysohnSpace.toStronglyKappaFrechetUrysohnSpace`, and `PaperLib.StronglyKappaFrechetUrysohnSpace.toKappaFrechetUrysohnSpace`.
- **Permanence**: `PaperLib.Topology.IsInducing.*`, `PaperLib.Topology.IsOpenEmbedding.*`, `PaperLib.IsOpen.*`, `PaperLib.IsOpenMap.*`, `PaperLib.Topology.IsDenseInducing.*`, and `PaperLib.Homeomorph.*_iff`.
- **Subsequence extraction**: `PaperLib.StronglyKappaFrechetUrysohnAt.exists_strictMono_tendsto`.
- **Topological groups**: `PaperLib.TopologicalGroup.stronglyKappaFrechetUrysohnSpace_of_kappaFrechetUrysohnSpace`, `PaperLib.TopologicalGroup.stronglyKappaFrechetUrysohnSpace_iff_kappaFrechetUrysohnSpace`, and `PaperLib.TopologicalGroup.exists_mem_nhds_one_of_absorbsConvergentSeqs` (with additive `PaperLib.TopologicalAddGroup.*` counterparts via `@[to_additive]`).
- **Sequence absorption**: `PaperLib.AbsorbsConvergentSeqs.mono_topology`, `PaperLib.AbsorbsConvergentSeqs.inter_subtype`, `PaperLib.absorbsConvergentSeqsIndexed_of_inductiveLimit`, and `PaperLib.HemicompactSpace.absorbsConvergentSeqsIndexed`.
- **Witnesses**: `PaperLib.kappaFrechetUrysohnSpace_real`, `PaperLib.stronglyKappaFrechetUrysohnSpace_real`, `PaperLib.CountableIntervalStar.absorbsConvergentSeqsIndexed_finBouquet`, `PaperLib.instKappaFrechetUrysohnSpaceSeqFan`, `PaperLib.not_stronglyKappaFrechetUrysohnSpace_seqFan`, `PaperLib.exists_t2Space_kappaFrechetUrysohnSpace_not_stronglyKappaFrechetUrysohnSpace`, `PaperLib.instT2SpaceArensFort`, `PaperLib.not_kappaFrechetUrysohnSpace_arensFort`, and `PaperLib.exists_t2Space_countable_not_kappaFrechetUrysohnSpace`.

**Literature-linked results**

- *theorem, close match* — Equivalence of κ-Fréchet-Urysohn and strongly κ-Fréchet-Urysohn in topological groups, sequence absorption on hemicompact spaces, κ-FU vs. non-strong-κ-FU separation on S_ω, and failure of κ-FU at the origin of the Arens-Fort space. (4 declarations; Sakai 2006; Arhangel'skii & Tkachenko 2008; Steen & Seebach 1978)

**Sources**: [Arhangel'skii & Tkachenko 2008](https://doi.org/10.2991/978-94-91216-35-0), *Topological Groups and Related Structures*; [Steen & Seebach 1978](https://doi.org/10.1007/978-1-4612-6290-9), *Counterexamples in Topology*; [Sakai 2006](https://doi.org/10.1016/j.topol.2005.10.014), *κ-Fréchet Urysohn property of Ck(X)*


### $\omega^{\omega}$-Bases, Gabriyelyan–Kąkol–Leiderman Slices, and Local $cs^*$-Character

`PaperLib.Topology.TopologicalSpace.Sequences.OmegaBase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalSpace/Sequences/OmegaBase.lean) · 71 public theorems · 7 definitions · 859 lines

Flags: 1 formalization caveat

This module develops the general-topological theory of $\omega^{\omega}$-bases (also known as $\mathfrak{G}$-bases), the index-slice intersections $I_k(\alpha)$ and $D_k(\alpha)$ together with the Gabriyelyan–Kąkol–Leiderman (GKL) dominance lemma, local $cs^*$-networks and local $cs^*$-character, and domain-authentic positive and negative witnesses.

**Main definitions**

- `PaperLib.TopologicalSpace.HasOmegaOmegaBaseAt`, `PaperLib.TopologicalSpace.HasOmegaOmegaBase`: local and global $\omega^{\omega}$-bases indexed by the pointwise order on $\mathbb{N} \to \mathbb{N}$.
- `PaperLib.TopologicalSpace.omegaBaseIndexSlice`, `PaperLib.TopologicalSpace.omegaBaseSliceInter`: index slices $I_k(\alpha) = \{\beta \mid \forall i < k,\, \beta(i) = \alpha(i)\}$ and slice intersections $D_k(\alpha) = \bigcap_{\beta \in I_k(\alpha)} U(\beta)$.
- `PaperLib.TopologicalSpace.IsCsStarNetworkAt`, `PaperLib.TopologicalSpace.csStarCharacterAt`, `PaperLib.TopologicalSpace.HasCountableCsStarCharacterAt`: local $cs^*$-networks, the local $cs^*$-character cardinal invariant, and countable local $cs^*$-character.

**Main results**

- Filter-basis and open-neighborhood characterizations (`PaperLib.TopologicalSpace.hasOmegaOmegaBaseAt_iff_exists_hasAntitoneBasis`, `PaperLib.TopologicalSpace.hasOmegaOmegaBaseAt_iff_exists_isOpen`, `PaperLib.TopologicalSpace.hasOmegaOmegaBaseAt_iff_exists_isOpen_subset`), inducing-map pullback (`PaperLib.Topology.IsInducing.hasOmegaOmegaBaseAt`, `PaperLib.Topology.IsInducing.hasOmegaOmegaBase`), subspace heredity (`PaperLib.TopologicalSpace.HasOmegaOmegaBaseAt.subtype`, `PaperLib.TopologicalSpace.HasOmegaOmegaBase.subtype`), homeomorphism invariance (`PaperLib.Homeomorph.hasOmegaOmegaBaseAt_iff`, `PaperLib.Homeomorph.hasOmegaOmegaBase_iff`), and existence on first-countable spaces (`PaperLib.TopologicalSpace.HasOmegaOmegaBaseAt.of_firstCountableTopology`, `PaperLib.TopologicalSpace.HasOmegaOmegaBase.of_firstCountableTopology`).
- Slice monotonicity (`PaperLib.TopologicalSpace.omegaBaseSliceInter_mono`), inclusion (`PaperLib.TopologicalSpace.omegaBaseSliceInter_subset`), countability of the slice family (`PaperLib.TopologicalSpace.countable_range_omegaBaseSliceInter`, `PaperLib.TopologicalSpace.countable_range_omegaBaseSliceInter_pos`, `PaperLib.TopologicalSpace.countable_setOf_omegaBaseSliceInter_succ`), and the GKL dominance lemma (`PaperLib.TopologicalSpace.exists_le_of_forall_pos_mem_omegaBaseIndexSlice`, `PaperLib.TopologicalSpace.exists_le_of_forall_mem_omegaBaseIndexSlice`).
- Local $cs^*$-character bounds and invariance: `BddBelow` and `Nonempty` guards (`PaperLib.TopologicalSpace.bddBelow_csStarCharacterAt_set`, `PaperLib.TopologicalSpace.nonempty_csStarCharacterAt_set`), attainment (`PaperLib.TopologicalSpace.exists_isCsStarNetworkAt_card_eq`), positivity (`PaperLib.TopologicalSpace.one_le_csStarCharacterAt`, `PaperLib.TopologicalSpace.csStarCharacterAt_pos`), inducing-map and homeomorphism invariance (`PaperLib.Topology.IsInducing.isCsStarNetworkAt_preimage`, `PaperLib.Topology.IsInducing.csStarCharacterAt_le`, `PaperLib.Topology.IsInducing.hasCountableCsStarCharacterAt`, `PaperLib.Homeomorph.csStarCharacterAt_eq`), first-countable existence (`PaperLib.TopologicalSpace.HasCountableCsStarCharacterAt.of_firstCountableTopology`), and countable $cs^*$-character from an $\omega^{\omega}$-base (`PaperLib.TopologicalSpace.isCsStarNetworkAt_omegaBaseSliceInter`, `PaperLib.TopologicalSpace.csStarCharacterAt_le_aleph0_of_hasOmegaOmegaBaseAt`, `PaperLib.TopologicalSpace.HasOmegaOmegaBaseAt.hasCountableCsStarCharacterAt`).
- Positive and negative witnesses: `PaperLib.TopologicalSpace.hasOmegaOmegaBase_real`, `PaperLib.TopologicalSpace.hasCountableCsStarCharacterAt_real`, `PaperLib.TopologicalSpace.isCsStarNetworkAt_univ_real`, `PaperLib.TopologicalSpace.not_isCsStarNetworkAt_singleton_Ioo_real`, `PaperLib.TopologicalSpace.not_hasOmegaOmegaBaseAt_onePoint_infty`, `PaperLib.TopologicalSpace.not_hasOmegaOmegaBase_onePoint`, `PaperLib.TopologicalSpace.not_hasOmegaOmegaBaseAt_onePoint_discrete_set_real`, `PaperLib.TopologicalSpace.not_hasOmegaOmegaBase_onePoint_discrete_set_real`, `PaperLib.TopologicalSpace.not_hasOmegaOmegaBaseAt_cofiniteTopology`, `PaperLib.TopologicalSpace.not_hasOmegaOmegaBase_cofiniteTopology_set_real`.

**Literature-linked results**

- *theorem, exact match* — Gabriyelyan-Kąkol-Leiderman slice dominance lemma, construction of countable cs*-networks from ω^ω-bases (yielding countable local cs*-character), and non-ω^ω-base witnesses. (4 declarations; Gabriyelyan, Kąkol & Leiderman 2015; Banakh 2019)

**Sources**: [Arhangel'skii & Tkachenko 2008](https://doi.org/10.2991/978-94-91216-35-0), *Topological Groups and Related Structures*; Engelking 1989, *General Topology*; [Gabriyelyan, Kąkol & Leiderman 2015](https://doi.org/10.4064/fm229-2-3), *On topological groups with a small base and metrizability*; [Banakh 2019](https://doi.org/10.4064/dm762-4-2018), *Topological spaces with an ω^ω-base*


### Simple Extensions, Submaximal Spaces, and Maximal Topologies

`PaperLib.Topology.TopologicalSpace.SimpleExtension.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalSpace/SimpleExtension/Basic.lean) · 51 public theorems · 6 definitions · 686 lines

This module establishes foundational general-topological infrastructure for simple extensions of topologies (`TopologicalSpace.simpleExtension`), submaximal topological spaces (`TopologicalSpace.IsSubmaximalSpace`), and topologies maximal with respect to a topological property (`TopologicalSpace.IsMaximalWith`), specialized to maximal compact (`TopologicalSpace.IsMaximalCompact`) and maximal connected (`TopologicalSpace.IsMaximalConnected`) topologies.

**Main declarations**

- `PaperLib.TopologicalSpace.simpleExtension`, `PaperLib.TopologicalSpace.simpleExtension_def`, `PaperLib.TopologicalSpace.isOpen_simpleExtension_iff`, `PaperLib.TopologicalSpace.simpleExtension_le`, `PaperLib.TopologicalSpace.isOpen_simpleExtension_self`, `PaperLib.TopologicalSpace.IsOpen.simpleExtension`, `PaperLib.TopologicalSpace.simpleExtension_le_iff`, `PaperLib.TopologicalSpace.simpleExtension_eq_self_iff`, `PaperLib.TopologicalSpace.simpleExtension_lt_iff`, `PaperLib.TopologicalSpace.simpleExtension_lt_of_not_isOpen`, `PaperLib.TopologicalSpace.simpleExtension_empty`, `PaperLib.TopologicalSpace.simpleExtension_univ`, `PaperLib.TopologicalSpace.simpleExtension_idem`, `PaperLib.TopologicalSpace.simpleExtension_mono_left`, `PaperLib.TopologicalSpace.simpleExtension_induced`, `PaperLib.TopologicalSpace.simpleExtension_subtype`, `PaperLib.TopologicalSpace.simpleExtension_subtype_image`, `PaperLib.TopologicalSpace.simpleExtension_subtype_of_subset`, `PaperLib.TopologicalSpace.simpleExtension_subtype_compl_of_subset`, `PaperLib.TopologicalSpace.simpleExtension_subtype_of_disjoint`, `PaperLib.TopologicalSpace.isClosed_simpleExtension_iff`, `PaperLib.TopologicalSpace.IsClosed.simpleExtension`, `PaperLib.TopologicalSpace.isClosed_simpleExtension_compl_self`: simple extension of a topology by a subset and its open/closed/order/induced/subspace API.
- `PaperLib.TopologicalSpace.IsSubmaximalSpace`, `PaperLib.TopologicalSpace.isSubmaximalSpace_def`, `PaperLib.TopologicalSpace.isSubmaximalSpace_iff`, `PaperLib.TopologicalSpace.IsSubmaximalSpace.isOpen_of_dense`, `PaperLib.TopologicalSpace.Homeomorph.isSubmaximalSpace_iff`: submaximal topological spaces and homeomorphism invariance.
- `PaperLib.TopologicalSpace.IsMaximalWith`, `PaperLib.TopologicalSpace.isMaximalWith_def`, `PaperLib.TopologicalSpace.isMaximalWith_iff`, `PaperLib.TopologicalSpace.IsMaximalWith.prop`, `PaperLib.TopologicalSpace.IsMaximalWith.not_prop_of_lt`, `PaperLib.TopologicalSpace.IsMaximalWith.eq_of_le`: general `Γ`-maximality in the lattice of topologies.
- `PaperLib.TopologicalSpace.IsMaximalCompact`, `PaperLib.TopologicalSpace.isMaximalCompact_def`, `PaperLib.TopologicalSpace.isMaximalCompact_iff`, `PaperLib.TopologicalSpace.IsMaximalCompact.compactSpace`, `PaperLib.TopologicalSpace.IsMaximalCompact.not_compactSpace_of_lt`, `PaperLib.TopologicalSpace.IsMaximalCompact.eq_of_le`, `PaperLib.TopologicalSpace.Homeomorph.isMaximalCompact_iff`: maximal compact topologies and homeomorphism invariance.
- `PaperLib.TopologicalSpace.IsMaximalConnected`, `PaperLib.TopologicalSpace.isMaximalConnected_def`, `PaperLib.TopologicalSpace.isMaximalConnected_iff`, `PaperLib.TopologicalSpace.IsMaximalConnected.connectedSpace`, `PaperLib.TopologicalSpace.IsMaximalConnected.not_connectedSpace_of_lt`, `PaperLib.TopologicalSpace.IsMaximalConnected.eq_of_le`, `PaperLib.TopologicalSpace.Homeomorph.isMaximalConnected_iff`: maximal connected topologies and homeomorphism invariance.
- `PaperLib.TopologicalSpace.isMaximalCompact_bool_discrete`, `PaperLib.TopologicalSpace.not_isMaximalCompact_bool_indiscrete`, `PaperLib.TopologicalSpace.isMaximalConnected_bool_sierpinski`, `PaperLib.TopologicalSpace.not_isMaximalConnected_bool_discrete`, `PaperLib.TopologicalSpace.not_isMaximalConnected_bool_indiscrete`, `PaperLib.TopologicalSpace.isSubmaximalSpace_bool_discrete`, `PaperLib.TopologicalSpace.isSubmaximalSpace_bool_sierpinski`, `PaperLib.TopologicalSpace.not_isSubmaximalSpace_bool_indiscrete`: nontrivial positive and negative concrete witnesses on `Bool`.

**Literature-linked results**

- *theorem, exact match* — Levine's (1964) explicit open-set and closed-set formulas U ∪ (V ∩ A) and K ∩ (L ∪ Aᶜ) for simple extensions, subspace compatibility, and idempotence. (4 declarations; Levine 1964)

**Sources**: [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Steen & Seebach 1978](https://doi.org/10.1007/978-1-4612-6290-9), *Counterexamples in Topology*; [Levine 1964](https://doi.org/10.1080/00029890.1964.11992195), *Simple Extensions of Topologies*; [Smythe & Wilkins 1963](https://doi.org/10.1017/s1446788700027907), *Minimal Hausdorff and maximal compact spaces*; [Thomas 1968](https://doi.org/10.1017/s1446788700006510), *Maximal connected topologies*


### Maximal Compact Topologies

`PaperLib.Topology.TopologicalSpace.SimpleExtension.MaximalCompact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalSpace/SimpleExtension/MaximalCompact.lean) · 35 public theorems · 3 definitions · 544 lines

This module develops the general theory of maximal compact topological spaces via simple extensions (`PaperLib.TopologicalSpace.simpleExtension`), establishes their characterizations in terms of compact-versus-closed subsets and continuous bijections, proves that every maximal compact space is $T_1$ and every compact Hausdorff space is maximal compact, and supplies nontrivial infinite positive and negative witnesses.

**Main declarations**

- `PaperLib.TopologicalSpace.simpleExtension_compactSpace_iff`: compactness of `simpleExtension t A` is equivalent to compactness of `Aᶜ` when `t` is compact.
- `PaperLib.TopologicalSpace.IsMaximalCompact.isClosed_of_isCompact`, `PaperLib.TopologicalSpace.IsMaximalCompact.isCompact_iff_isClosed`, `PaperLib.TopologicalSpace.isMaximalCompact_iff_isCompact_iff_isClosed`: maximal compact topologies coincide with compact spaces in which every compact subset is closed (equivalently, spaces in which compact sets and closed sets coincide).
- `PaperLib.TopologicalSpace.IsMaximalCompact.t1Space`: every maximal compact space is `T1Space`.
- `PaperLib.TopologicalSpace.IsMaximalCompact.isClosedMap_of_continuous`, `PaperLib.TopologicalSpace.IsMaximalCompact.isOpenMap_of_continuous_bijective`, `PaperLib.TopologicalSpace.Continuous.isOpenMap_of_bijective_of_compactSpace_of_isMaximalCompact`, `PaperLib.TopologicalSpace.IsMaximalCompact.isHomeomorph_of_continuous_bijective`, `PaperLib.TopologicalSpace.homeomorphOfContinuousBijective`, `PaperLib.TopologicalSpace.Continuous.homeoOfEquivCompactToMaximalCompact`: continuous maps from compact spaces to maximal compact spaces are closed, and continuous bijections are open maps and homeomorphisms.
- `PaperLib.TopologicalSpace.isMaximalCompact_iff_continuous_bijective_isOpenMap`, `PaperLib.TopologicalSpace.isMaximalCompact_iff_continuous_bijective_isHomeomorph`, `PaperLib.TopologicalSpace.isMaximalCompact_iff_continuous_equiv_symm`, `PaperLib.TopologicalSpace.isMaximalCompact_tfae`: equivalence between maximal compactness, equality of compact and closed families, and the continuous-bijection homeomorphism property for compact spaces.
- `PaperLib.TopologicalSpace.isMaximalCompact_of_compactSpace_t2Space`: every compact Hausdorff space is maximal compact.
- `PaperLib.TopologicalSpace.alexandroffTopology`, `PaperLib.TopologicalSpace.alexandroffTopology_def`, `PaperLib.TopologicalSpace.isOpen_alexandroffTopology_iff`, `PaperLib.TopologicalSpace.isClosed_alexandroffTopology_iff`, `PaperLib.TopologicalSpace.compactSpace_alexandroffTopology`, `PaperLib.TopologicalSpace.t2Space_alexandroffTopology`, `PaperLib.TopologicalSpace.t1Space_alexandroffTopology`, `PaperLib.TopologicalSpace.isMaximalCompact_alexandroffTopology`, `PaperLib.TopologicalSpace.isMaximalCompact_alexandroffTopology_nat`, `PaperLib.TopologicalSpace.t1Space_alexandroffTopology_nat`, `PaperLib.TopologicalSpace.t2Space_alexandroffTopology_nat`, `PaperLib.TopologicalSpace.isMaximalCompact_unitInterval`, `PaperLib.TopologicalSpace.isMaximalCompact_onePoint_nat`, `PaperLib.TopologicalSpace.not_isMaximalCompact_nat_discrete`, `PaperLib.TopologicalSpace.vacuous_continuous_bijective_nat_discrete`, `PaperLib.TopologicalSpace.not_isMaximalCompact_nat_cofinite`, `PaperLib.TopologicalSpace.not_isMaximalCompact_cofiniteTopology_onePoint_nat`: Alexandroff compact Hausdorff topologies and infinite positive/negative sharpness witnesses on `Set.Icc (0 : ℝ) 1`, `ℕ`, and `OnePoint ℕ`.

**Literature-linked results**

- *theorem, exact match* — Levine's criterion (τ(A) is compact iff Aᶜ is τ-compact) and Smythe-Wilkins (1963) characterizations of maximal compact spaces (compact subsets coincide with closed subsets; continuous bijections from compact spaces are homeomorphisms; compact Hausdorff implies maximal compact). (6 declarations; Smythe & Wilkins 1963; Levine 1964)

**Sources**: [Steen & Seebach 1978](https://doi.org/10.1007/978-1-4612-6290-9), *Counterexamples in Topology*; Engelking 1989, *General Topology*; [Smythe & Wilkins 1963](https://doi.org/10.1017/s1446788700027907), *Minimal Hausdorff and maximal compact spaces*; [Levine 1964](https://doi.org/10.1080/00029890.1964.11992195), *Simple Extensions of Topologies*


### Maximal Connected Topological Spaces and Simple Extensions

`PaperLib.Topology.TopologicalSpace.SimpleExtension.MaximalConnected` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalSpace/SimpleExtension/MaximalConnected.lean) · 16 public theorems · 2 definitions · 680 lines

This module develops the general theory of maximal connected topological spaces (`PaperLib.TopologicalSpace.IsMaximalConnected`) using simple extensions (`PaperLib.TopologicalSpace.simpleExtension`) and submaximality (`PaperLib.TopologicalSpace.IsSubmaximalSpace`).

**Main declarations**

- `PaperLib.TopologicalSpace.simpleExtension_connectedSpace_of_dense`: extending a connected topology by a dense subset preserves connectedness.
- `PaperLib.TopologicalSpace.IsMaximalConnected.isSubmaximalSpace`: every maximal connected space is submaximal.
- `PaperLib.TopologicalSpace.IsMaximalConnected.t0Space`: every maximal connected space is a `T0Space`.
- `PaperLib.TopologicalSpace.IsMaximalConnected.isOpen_or_isOpen_compl_of_isConnected`: if `Y` and `Yᶜ` are both connected in a maximal connected space, then either `Y` or `Yᶜ` is open.
- `PaperLib.TopologicalSpace.IsMaximalConnected.subtype_of_isOpen`: open connected subspaces of a maximal connected space are maximal connected.
- `PaperLib.TopologicalSpace.IsMaximalConnected.subtype_of_isClosed`: closed connected subspaces of a maximal connected space are maximal connected.
- `PaperLib.TopologicalSpace.IsMaximalConnected.subtype`: every connected subspace of a maximal connected space is maximal connected.
- `PaperLib.TopologicalSpace.particularPoint`, `PaperLib.TopologicalSpace.particularPoint_def`, `PaperLib.TopologicalSpace.isOpen_particularPoint_iff`, `PaperLib.TopologicalSpace.isClosed_particularPoint_iff`, `PaperLib.TopologicalSpace.isMaximalConnected_particularPoint`: particular point topology on any nonempty type and proof that it is maximal connected.
- `PaperLib.TopologicalSpace.excludedPoint`, `PaperLib.TopologicalSpace.excludedPoint_def`, `PaperLib.TopologicalSpace.isOpen_excludedPoint_iff`, `PaperLib.TopologicalSpace.isClosed_excludedPoint_iff`, `PaperLib.TopologicalSpace.isMaximalConnected_excludedPoint`: excluded point topology on any nonempty type and proof that it is maximal connected.
- `PaperLib.TopologicalSpace.not_isMaximalConnected_fin3_chain`: sharpness counterexample on `Fin 3` showing that `IsOpen Y`, `IsConnected Y`, and `IsConnected Yᶜ` do not suffice for maximal connectedness.

**Literature-linked results**

- *theorem, exact match* — Levine's dense simple-extension connectedness lemma and Thomas's (1968) theorems that every maximal connected space is submaximal and T_0, connected subsets of maximal connected spaces inherit maximal connectedness, and particular/excluded point topologies are maximal connected. (7 declarations; Thomas 1968; Levine 1964)

**Sources**: [Steen & Seebach 1978](https://doi.org/10.1007/978-1-4612-6290-9), *Counterexamples in Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Thomas 1968](https://doi.org/10.1017/s1446788700006510), *Maximal connected topologies*; [Levine 1964](https://doi.org/10.1080/00029890.1964.11992195), *Simple Extensions of Topologies*


### RO-Equivalence, RO-Maximality, Submaximal Spaces, and Resolvable Spaces

`PaperLib.Topology.TopologicalSpace.SimpleExtension.Submaximal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalSpace/SimpleExtension/Submaximal.lean) · 24 public theorems · 3 definitions · 420 lines

This module develops preopen density/residual properties, regular-open equivalence and RO-maximality with respect to Stone's semiregularization `TopologicalSpace.deltaTopology`, the Bourbaki / Mioduszewski--Rudolf / Arhangel'skiĭ--Collins characterizations of submaximal spaces, and resolvable spaces in general topology:

1. **Preopen density and residual interior**: `PaperLib.TopologicalSpace.Dense.isPreopen` (every dense subset is preopen), `PaperLib.TopologicalSpace.interior_closure_sdiff_eq_empty` ($\mathrm{int}(\overline{s} \setminus s) = \emptyset$ for every subset $s$), and `PaperLib.TopologicalSpace.IsPreopen.interior_sdiff_eq_empty` ($\mathrm{int}(\mathrm{int}(\overline{s}) \setminus s) = \emptyset$ for every preopen set $s$).
2. **RO-equivalence, RO-maximality, and submaximality**: `PaperLib.TopologicalSpace.IsROEquivalent`, `PaperLib.TopologicalSpace.IsROMaximal`, identification of RO-equivalence with equality of `TopologicalSpace.deltaTopology` (`PaperLib.TopologicalSpace.isROEquivalent_iff_deltaTopology_eq`), and the three-way equivalence between submaximality (`PaperLib.TopologicalSpace.IsSubmaximalSpace`), openness of every dense subset, openness of every preopen subset, and RO-maximality (`PaperLib.TopologicalSpace.isSubmaximalSpace_iff_forall_isPreopen_isOpen`, `PaperLib.TopologicalSpace.isSubmaximalSpace_iff_forall_dense_isOpen`, `PaperLib.TopologicalSpace.isROMaximal_iff_forall_dense_isOpen`, `PaperLib.TopologicalSpace.isROMaximal_iff_isSubmaximalSpace`).
3. **Resolvable spaces and witnesses**: `PaperLib.TopologicalSpace.IsResolvableSpace` (existence of two disjoint dense subsets), incompatibility of resolvability and submaximality on nonempty spaces (`PaperLib.TopologicalSpace.IsResolvableSpace.not_isSubmaximalSpace`), and concrete witnesses on discrete spaces and Euclidean $\mathbb{R}$.

**Main declarations**

- `PaperLib.TopologicalSpace.Dense.isPreopen`, `PaperLib.TopologicalSpace.interior_closure_sdiff_eq_empty`, `PaperLib.TopologicalSpace.IsPreopen.interior_sdiff_eq_empty`: preopenness of dense sets and empty interior of $\overline{s} \setminus s$ and $\mathrm{int}(\overline{s}) \setminus s$.
- `PaperLib.TopologicalSpace.IsROEquivalent`, `PaperLib.TopologicalSpace.isROEquivalent_def`, `PaperLib.TopologicalSpace.isROEquivalent_iff`, `PaperLib.TopologicalSpace.IsROEquivalent.refl`, `PaperLib.TopologicalSpace.IsROEquivalent.symm`, `PaperLib.TopologicalSpace.IsROEquivalent.trans`, `PaperLib.TopologicalSpace.isROEquivalent_deltaTopology`, `PaperLib.TopologicalSpace.isROEquivalent_iff_deltaTopology_eq`, `PaperLib.TopologicalSpace.IsROMaximal`, `PaperLib.TopologicalSpace.isROMaximal_def`, `PaperLib.TopologicalSpace.isROMaximal_iff`: regular-open equivalence, semiregularization invariant, and RO-maximality.
- `PaperLib.TopologicalSpace.IsSubmaximalSpace.isOpen_of_isPreopen`, `PaperLib.TopologicalSpace.isSubmaximalSpace_of_forall_isPreopen_isOpen`, `PaperLib.TopologicalSpace.isSubmaximalSpace_iff_forall_isPreopen_isOpen`, `PaperLib.TopologicalSpace.isSubmaximalSpace_of_forall_dense_isOpen`, `PaperLib.TopologicalSpace.isSubmaximalSpace_iff_forall_dense_isOpen`, `PaperLib.TopologicalSpace.isROMaximal_iff_forall_dense_isOpen`, `PaperLib.TopologicalSpace.isROMaximal_iff_isSubmaximalSpace`: submaximal spaces and their equivalence with preopen-openness, dense-openness, and RO-maximality.
- `PaperLib.TopologicalSpace.IsResolvableSpace`, `PaperLib.TopologicalSpace.isResolvableSpace_iff`, `PaperLib.TopologicalSpace.IsResolvableSpace.not_isSubmaximalSpace`, `PaperLib.TopologicalSpace.isSubmaximalSpace_of_discreteTopology`, `PaperLib.TopologicalSpace.isResolvableSpace_real`, `PaperLib.TopologicalSpace.not_isSubmaximalSpace_real`: resolvable spaces and witnesses.

**Literature-linked results**

- *theorem, exact match* — Bourbaki / Arhangel'skii-Collins (1995) equivalences among submaximality, openness of preopen sets, and RO-maximality, together with Hewitt's (1943) incompatibility between resolvability and submaximality. (5 declarations; Hewitt 1943; Arhangel'skii & Collins 1995; Bourbaki 1966)

**Sources**: [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Porter & Woods 1988](https://doi.org/10.1007/978-1-4612-3712-9), *Extensions and Absolutes of Hausdorff Spaces*; [Hewitt 1943](https://doi.org/10.1215/s0012-7094-43-01029-4), *A problem of set-theoretic topology*; [Arhangel'skii & Collins 1995](https://doi.org/10.1016/0166-8641(94)00093-i), *On submaximal spaces*


