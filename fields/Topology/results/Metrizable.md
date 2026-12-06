# Metrizable

Area `PaperLib.Topology.Metrizable` of DeepMind's PaperLib: 18 modules, 892 public theorems, 169 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Bing` | 47 | Bing's Metrization Theorem, Strong Developments, and Chaber--Šneider Compactness |
| `CardinalInvariants` | 61 | Topological Cardinal Invariants and Fundamental Inequalities |
| `ClosedGluing` | 31 | The Hanai–Morita–Stone Theorem and Metrizability of Closed Adjunction Spaces |
| `CylinderDeformation` | 67 | Strong Deformation Retractions of Metrizable Mapping Cylinders and Cylinder Products |
| `DenseMetrizable` | 32 | Dense Metrizable Subspaces, $d$-Separability, and White's Theorem |
| `HilbertCube` | 26 | The Hilbert Cube and Urysohn's Embedding Theorem |
| `Join` | 21 | Metrizable Joins: Topology, Metric Independence, Embeddings, and Functoriality |
| `JoinMetric` | 51 | Join Metric and Bounded Metric Truncation for Metrizable Joins |
| `MappingCylinder` | 69 | Metrizable Mapping Cylinders: Topology, Embeddings, and Functoriality |
| `NagataSmirnov` | 31 | The Nagata–Smirnov Metrization Theorem |
| `PartialCylinder` | 78 | Partial Metrizable Mapping Cylinders: Topology, Gluing, and Subspace Functoriality |
| `PiBase` | 43 | $\pi$-Bases, $\sigma$-Disjoint Families, and Cocountable Counterexamples |
| `ProductWeight` | 14 | Topological Weight Bounds for Embeddings, Pseudometrizable Spaces, and Products |
| `RelativeCylinder` | 101 | Relative Metrizable Mapping Cylinders, Coercive Scales, and Negligibility |
| `SierpinskiRat` | 19 | Sierpiński's Topological Characterization of the Rational Numbers |
| `Stratifiable` | 88 | Stratifiable Spaces, Semi-Stratifiable Spaces, $\sigma$-Spaces, and $k$-Semistratifiable Spaces |
| `Submetrizable` | 60 | Diagonal Hierarchy and Submetrizable Topological Spaces |
| `TychonoffCube` | 53 | Cardinal Logarithms, Tychonoff Cubes, and the Hewitt--Marczewski--Pondiczery Theorem |

### Bing's Metrization Theorem, Strong Developments, and Chaber--Šneider Compactness

`PaperLib.Topology.Metrizable.Bing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Metrizable/Bing.lean) · 47 public theorems · 6 definitions · 938 lines

This module develops discrete and $\sigma$-discrete collections of sets in topological spaces (`TopologicalSpace.IsDiscreteCollection`, `TopologicalSpace.IsSigmaDiscreteCollection`), Bing's metrization theorem via Urysohn's lemma and continuous series of pseudometrics, strong developments (`TopologicalSpace.IsStrongDevelopment`) and the Morita--Arhangel'skii metrization theorem, and Chaber--Šneider compactness and metrizability of countably compact spaces with a regular $G_\delta$-diagonal, together with positive witnesses on $\mathbb{R}$ and counterexamples on `TopologicalSpace.FirstUncountableOrdinal` and `TopologicalSpace.CocountableSetNat`.

**Main declarations**

- `TopologicalSpace.IsDiscreteCollection`, `TopologicalSpace.isDiscreteCollection_def`, `TopologicalSpace.isDiscreteCollection_iff`, `TopologicalSpace.IsSigmaDiscreteCollection`, `TopologicalSpace.isSigmaDiscreteCollection_def`, `TopologicalSpace.isSigmaDiscreteCollection_iff`: discrete and $\sigma$-discrete collections, closure properties, locally finite closures, and `Homeomorph` transfer.
- `TopologicalSpace.normalSpace_of_regularSpace_isSigmaDiscrete_basis`, `TopologicalSpace.normalSpace_of_t3Space_isSigmaDiscrete_basis`, `TopologicalSpace.pseudoMetrizableSpace_of_normalSpace_isSigmaDiscrete_basis`, `TopologicalSpace.pseudoMetrizableSpace_of_regularSpace_isSigmaDiscrete_basis`, `TopologicalSpace.metrizableSpace_of_t3Space_isSigmaDiscrete_basis`: normality and Bing's metrization theorem.
- `TopologicalSpace.IsStrongDevelopment`, `TopologicalSpace.isStrongDevelopment_def`, `TopologicalSpace.isStrongDevelopment_iff`, `TopologicalSpace.t3Space_of_t0Space_isStrongDevelopment`, `TopologicalSpace.exists_isSigmaDiscreteCollection_isTopologicalBasis_of_isStrongDevelopment`, `TopologicalSpace.metrizableSpace_of_isStrongDevelopment`: strong developments and the Morita--Arhangel'skii metrization theorem.
- `TopologicalSpace.compactSpace_of_countablyCompactSpace_of_hasRegularGDeltaDiagonal`, `TopologicalSpace.metrizableSpace_of_countablyCompactSpace_of_hasRegularGDeltaDiagonal`: Chaber--Šneider compactness and metrization for regular $G_\delta$-diagonals.
- `TopologicalSpace.isStrongDevelopment_real`, `TopologicalSpace.exists_isSigmaDiscreteCollection_isTopologicalBasis_real`, `TopologicalSpace.not_isDiscreteCollection_open_nonempty_real`, `TopologicalSpace.not_isStrongDevelopment_const_univ_real`, `TopologicalSpace.not_hasRegularGDeltaDiagonal_firstUncountableOrdinal`, `TopologicalSpace.not_isSigmaDiscreteCollection_open_nonempty_cocountableSetNat`, `TopologicalSpace.not_exists_isSigmaDiscreteCollection_isTopologicalBasis_cocountableSetNat`, `TopologicalSpace.not_exists_isStrongDevelopment_cocountableSetNat`: positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves Bing's metrization theorem: every regular (or T3) space with a sigma-discrete topological basis is normal and pseudometrizable (respectively metrizable). (5 declarations; Bing 1951; Engelking 1989)
- *theorem, close match* — Proves the Morita-Arhangel'skii strong-development metrization theorem and Chaber-Sneider compactness and metrizability of countably compact spaces with a regular G-delta diagonal. (5 declarations; Gruenhage 1984; Engelking 1989)

**Sources**: Engelking 1989, *General Topology*; [Gruenhage 1984](https://doi.org/10.1016/b978-0-444-86580-9.50013-6), *Generalized Metric Spaces*; [Bing 1951](https://doi.org/10.4153/cjm-1951-022-3), *Metrization of Topological Spaces*


### Topological Cardinal Invariants and Fundamental Inequalities

`PaperLib.Topology.Metrizable.CardinalInvariants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Metrizable/CardinalInvariants.lean) · 61 public theorems · 6 definitions · 717 lines

This module defines the fundamental global cardinal invariants of a topological space $X$—the $\pi$-weight $\pi w(X)$ (`TopologicalSpace.piWeight`), the topological weight $w(X)$ (`TopologicalSpace.topologicalWeight`), the topological density $d(X)$ (`TopologicalSpace.topologicalDensity`), cellular families (`TopologicalSpace.IsCellularFamily`), the cellularity $c(X)$ (`TopologicalSpace.cellularity`), and the strict cellularity bound $\hat{c}(X)$ (`TopologicalSpace.cellularityHat`)—together with explicit `BddBelow`, `BddAbove`, and `Nonempty` guards for all five defining cardinal sets, attainment witnesses, fundamental cardinal inequalities, empty-space characterizations, homeomorphism invariance, and non-vacuity and non-tautology witnesses on $\mathbb{R}$ and `TopologicalSpace.CocountableSetNat`.

**Main declarations**

- `TopologicalSpace.piWeight`, `TopologicalSpace.topologicalWeight`, `TopologicalSpace.topologicalDensity`: the $\pi$-weight $\pi w(X)$, topological weight $w(X)$, and topological density $d(X)$ of a topological space $X$.
- `TopologicalSpace.IsCellularFamily`, `TopologicalSpace.cellularity`, `TopologicalSpace.cellularityHat`: cellular families of pairwise disjoint nonempty open subsets, cellularity $c(X)$, and the strict cellularity bound $\hat{c}(X)$.
- `TopologicalSpace.topologicalDensity_le_piWeight`, `TopologicalSpace.piWeight_le_topologicalWeight`, `TopologicalSpace.cellularity_le_cellularityHat`, `TopologicalSpace.cellularity_le_piWeight`: fundamental inequalities $d(X) \le \pi w(X) \le w(X)$, $c(X) \le \hat{c}(X)$, and $c(X) \le \pi w(X)$.
- `TopologicalSpace.exists_isCellularFamily_card_eq_of_lt_cellularityHat`, `TopologicalSpace.not_exists_isCellularFamily_card_eq_of_cellularityHat_le`: threshold characterization of $\hat{c}(X)$.
- `Homeomorph.isCellularFamily_image`, `Homeomorph.isTopologicalBasis_image`, `Homeomorph.piWeight_eq`, `Homeomorph.topologicalWeight_eq`, `Homeomorph.topologicalDensity_eq`, `Homeomorph.cellularity_eq`, `Homeomorph.cellularityHat_eq`: homeomorphism transfer of cellular families and topological bases, and homeomorphism invariance of $\pi w$, $w$, $d$, $c$, and $\hat{c}$.
- `TopologicalSpace.isCellularFamily_pair_real`, `TopologicalSpace.not_isCellularFamily_pair_real`, `TopologicalSpace.cellularity_cocountableSetNat`: domain-authentic witnesses on $\mathbb{R}$ and `TopologicalSpace.CocountableSetNat`.

**Literature-linked results**

- *theorem, exact match* — Establishes attainment witnesses, fundamental inequalities d(X) &lt;= pi-w(X) &lt;= w(X) and c(X) &lt;= pi-w(X), and homeomorphism invariance of the cardinal invariants. (12 declarations; Hodel 1984; Juhász 1980; Engelking 1989)

**Sources**: [Hodel 1984](https://doi.org/10.1016/b978-0-444-86580-9.50004-5), *Cardinal Functions I*; [Juhász 1980](https://openalex.org/W2117394616), *Cardinal functions in topology, ten years later*; Engelking 1989, *General Topology*; Willard 2004, *General topology*


### The Hanai–Morita–Stone Theorem and Metrizability of Closed Adjunction Spaces

`PaperLib.Topology.Metrizable.ClosedGluing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Metrizable/ClosedGluing.lean) · 31 public theorems · 7 definitions · 735 lines

This module establishes the Hanai–Morita–Stone theorem that proper continuous surjections (and closed continuous surjections with compact fibers) preserve paracompactness and metrizability, together with the closed adjunction space `TopologicalSpace.ClosedGluing i₁ i₂` ($M_1 \cup_L M_2$) along maps $i_1 : L \to M_1$ and $i_2 : L \to M_2$: universal property (`lift`), injectivity and seam characterizations, properness of the quotient projection, closed embeddings of the summands, and metrizability of $M_1 \cup_L M_2$ when $M_1, M_2$ are metrizable and $i_1, i_2$ are closed embeddings, under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `IsProperMap.paracompactSpace_of_metrizableSpace`, `IsProperMap.metrizableSpace_of_metrizableSpace`, `IsClosedMap.metrizableSpace_of_isCompact_preimage`, `IsProperMap.metrizableSpace_range`: the Hanai–Morita–Stone theorem for proper surjections and closed surjections with compact fibers.
- `TopologicalSpace.closedGluingSetoid`, `TopologicalSpace.ClosedGluing`, `TopologicalSpace.ClosedGluing.mk`, `TopologicalSpace.ClosedGluing.inl`, `TopologicalSpace.ClosedGluing.inr`, `TopologicalSpace.ClosedGluing.lift`, `TopologicalSpace.ClosedGluing.isProperMap_mk`, `TopologicalSpace.ClosedGluing.isClosedEmbedding_inl`, `TopologicalSpace.ClosedGluing.isClosedEmbedding_inr`, `TopologicalSpace.ClosedGluing.metrizableSpace`: closed adjunction spaces $M_1 \cup_L M_2$ along closed embeddings and their metrizability.
- `TopologicalSpace.metrizableSpace_closedGluing_real_unitInterval`, `TopologicalSpace.isClosedEmbedding_inl_closedGluing_real_unitInterval`: positive witnesses on $\mathbb{R} \cup_{\{0\}} [0, 1]$.

**Literature-linked results**

- *theorem, exact match* — Proves the Hanai-Morita-Stone theorem that closed continuous surjections with compact fibers (and proper continuous surjections) preserve metrizability, deducing metrizability of closed adjunction spaces along closed embeddings. (8 declarations; Morita & Hanai 1956; Stone 1956; Engelking 1989)

**Sources**: Engelking 1989, *General Topology*; Munkres 2000, *Topology*; [Morita & Hanai 1956](https://doi.org/10.3792/pja/1195525509), *Closed mappings and metric spaces*; [Stone 1956](https://doi.org/10.1090/s0002-9939-1956-0087078-6), *Metrizability of Decomposition Spaces*


### Strong Deformation Retractions of Metrizable Mapping Cylinders and Cylinder Products

`PaperLib.Topology.Metrizable.CylinderDeformation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Metrizable/CylinderDeformation.lean) · 67 public theorems · 8 definitions · 867 lines

This module constructs strong deformation retractions for Melikhov's metrizable mapping cylinder `TopologicalSpace.MetrizableCylinder` and its product with `unitInterval`, under standard Lean axioms: (1) `TopologicalSpace.MetrizableCylinder.deformation`, scaling height to $0$ while fixing `Set.range mkBase`, inducing `TopologicalSpace.MetrizableCylinder.homotopyEquiv` (`MetrizableCylinder f ≃ₕ N`), base retracts, and connectedness/path-connectedness inheritance; (2) `TopologicalSpace.unitSquareCornerRetraction` and `TopologicalSpace.unitSquareCornerDeformation`, radially projecting `[0, 1]²` from `(0, 2)` onto `({1} × [0, 1]) ∪ ([0, 1] × {0})`; and (3) `TopologicalSpace.MetrizableCylinder.prodDeformationZero` and `TopologicalSpace.MetrizableCylinder.prodDeformationOne`, lifting the corner deformation to `MetrizableCylinder f × [0, 1]` onto `(Set.range mkTop ×ˢ Set.univ) ∪ (Set.univ ×ˢ {0})` and `(Set.range mkTop ×ˢ Set.univ) ∪ (Set.univ ×ˢ {1})`.

**Main declarations**

- `TopologicalSpace.MetrizableCylinder.deformation`, `TopologicalSpace.MetrizableCylinder.homotopyEquiv`, `TopologicalSpace.MetrizableCylinder.isRetract_base`, `TopologicalSpace.MetrizableCylinder.isSubsetRetract_range_mkBase`.
- `TopologicalSpace.unitSquareCornerRetraction`, `TopologicalSpace.unitSquareCornerDeformation`.
- `TopologicalSpace.MetrizableCylinder.prodDeformationZero`, `TopologicalSpace.MetrizableCylinder.prodDeformationOne`.

**Literature-linked results**

- *theorem, close match* — Establishes strong subset retractions of the metrizable mapping cylinder onto its base and of its product with [0,1] onto the union of the top collar with either endpoint face. (5 declarations; Melikhov 2018; Sakai 2013; Hatcher 2002)

**Sources**: [Sakai 2013](https://doi.org/10.1007/978-4-431-54397-8), *Geometric Aspects of General Topology*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Melikhov 2018](https://doi.org/10.48550/arxiv.1808.10228), *Fine shape I*


### Dense Metrizable Subspaces, $d$-Separability, and White's Theorem

`PaperLib.Topology.Metrizable.DenseMetrizable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Metrizable/DenseMetrizable.lean) · 32 public theorems · 4 definitions · 525 lines

This module develops dense metrizable subspaces, $\sigma$-discrete subspaces, $d$-separability, maximal open extensions from subspaces, and White's theorem (forward direction for regular spaces), together with homeomorphism invariance, pseudometric and metrizable existence results, positive witnesses on $\mathbb{R}$, and non-tautology counterexamples on the uncountable cocountable space `TopologicalSpace.CocountableSetNat`.

**Main declarations**

- `TopologicalSpace.HasDenseMetrizableSubspace`, `TopologicalSpace.hasDenseMetrizableSubspace_iff`, `TopologicalSpace.MetrizableSpace.hasDenseMetrizableSubspace`: topological spaces admitting a dense metrizable subspace.
- `TopologicalSpace.IsSigmaDiscreteSubspace`, `TopologicalSpace.isSigmaDiscreteSubspace_iff`, `DiscreteTopology.isSigmaDiscreteSubspace`: $\sigma$-discrete subspaces of a topological space.
- `TopologicalSpace.IsDSeparable`, `TopologicalSpace.isDSeparable_iff`: $d$-separable topological spaces (admitting a dense $\sigma$-discrete subspace).
- `Homeomorph.discreteTopology_image_iff`, `Homeomorph.isSigmaDiscreteSubspace_image`, `Homeomorph.isSigmaDiscreteSubspace_image_iff`, `Homeomorph.isDSeparable_iff`, `Homeomorph.hasDenseMetrizableSubspace_iff`: homeomorphism transfer and invariance of discrete subspaces, $\sigma$-discrete subspaces, $d$-separability, and dense metrizable subspaces.
- `Metric.exists_maximal_separated_set`, `Metric.discreteTopology_of_pairwise_le_dist`, `Metric.isDSeparable`, `TopologicalSpace.PseudoMetrizableSpace.isDSeparable`, `TopologicalSpace.MetrizableSpace.isDSeparable`, `TopologicalSpace.HasDenseMetrizableSubspace.isDSeparable`: every pseudometric, pseudometrizable, or metrizable space, and every space with a dense metrizable subspace, is $d$-separable.
- `TopologicalSpace.maxOpenExtension`, `TopologicalSpace.mem_maxOpenExtension_iff`, `TopologicalSpace.preimage_subtypeVal_maxOpenExtension`, `TopologicalSpace.HasDenseMetrizableSubspace.hasSigmaDisjointPiBase`: maximal open extensions from a subspace and White's theorem (forward direction) for regular spaces.
- `TopologicalSpace.not_isSigmaDiscreteSubspace_univ_cocountableSetNat`, `TopologicalSpace.not_isDSeparable_cocountableSetNat`, `TopologicalSpace.not_hasDenseMetrizableSubspace_cocountableSetNat`: non-tautology witnesses on `TopologicalSpace.CocountableSetNat`.

**Literature-linked results**

- *theorem, exact match* — Proves that every space with a dense metrizable subspace is d-separable and (when regular) admits a sigma-disjoint pi-base by White's theorem via maximal open extensions. (7 declarations; White 1974; White 1974; Gruenhage 1984)

**Sources**: [White 1974](https://doi.org/10.1007/bfb0068507), *Topological spaces that are α-favorable for a player with perfect information*; [Gruenhage 1984](https://doi.org/10.1016/b978-0-444-86580-9.50013-6), *Generalized Metric Spaces*; Engelking 1989, *General Topology*; [White 1974](https://doi.org/10.1090/s0002-9939-1974-0341379-3), *Topological Spaces in Which Blumberg's Theorem Holds*


### The Hilbert Cube and Urysohn's Embedding Theorem

`PaperLib.Topology.Metrizable.HilbertCube` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Metrizable/HilbertCube.lean) · 26 public theorems · 5 definitions · 332 lines

This module develops the product topological, uniform, metrizable, and Polish space structures of the Hilbert cube $[0, 1]^{\mathbb{N}}$, Urysohn's explicit truncated-distance embedding for separable pseudo-metrizable and metrizable spaces, and the Polishness of compact Hausdorff second-countable spaces.

**Main declarations**

- `TopologicalSpace.HilbertCube`: the Hilbert cube $\mathbb{N} \to [0, 1]$ equipped with its canonical product topological, uniform, metrizable, and Polish space structures.
- `TopologicalSpace.hilbertCubeZero`, `TopologicalSpace.hilbertCubeOne`, `TopologicalSpace.instNontrivialHilbertCube`, `TopologicalSpace.nontrivial_hilbertCube`: canonical constant zero and one sequences witnessing nontriviality of the Hilbert cube.
- `TopologicalSpace.urysohnHilbertCubeCoord`, `TopologicalSpace.urysohnHilbertCubeMap`: explicit Urysohn truncated-distance map $x \mapsto (\min(\mathrm{dist}(x, d(n)), 1))_{n \in \mathbb{N}}$ into `TopologicalSpace.HilbertCube`.
- `TopologicalSpace.continuous_urysohnHilbertCubeMap`, `TopologicalSpace.isInducing_urysohnHilbertCubeMap`, `TopologicalSpace.injective_urysohnHilbertCubeMap`, `TopologicalSpace.isEmbedding_urysohnHilbertCubeMap`: continuity, topological inducing property, injectivity, and topological embedding property of `TopologicalSpace.urysohnHilbertCubeMap` associated with a dense sequence.
- `TopologicalSpace.secondCountable_of_separable_pseudoMetrizable`, `TopologicalSpace.secondCountable_of_separable_metrizable`, `TopologicalSpace.exists_isInducing_hilbertCube`, `TopologicalSpace.exists_isEmbedding_hilbertCube`: second-countability and Urysohn's Hilbert cube inducing and embedding theorems for separable pseudo-metrizable and metrizable spaces.
- `TopologicalSpace.polishSpace_of_compact_t2_secondCountable`, `TopologicalSpace.polishSpace_hilbertCube`: Polishness of compact Hausdorff second-countable spaces and of the Hilbert cube.
- `TopologicalSpace.exists_isEmbedding_hilbertCube_real`, `TopologicalSpace.not_exists_isEmbedding_hilbertCube_discrete_set_nat`: domain-authentic nontrivial positive and negative embedding witnesses on $\mathbb{R}$ and discrete $\mathcal{P}(\mathbb{N})$.

**Literature-linked results**

- *theorem, exact match* — Proves Urysohn's theorem that every separable metrizable space embeds topologically into the Hilbert cube, and establishes Polishness of the Hilbert cube and of compact Hausdorff second-countable spaces. (8 declarations; Urysohn 1925; Anderson 1967; Kechris 1995; Engelking 1989)

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; Engelking 1989, *General Topology*; [Urysohn 1925](https://doi.org/10.1007/bf01208661), *Zum Metrisationsproblem*; [Anderson 1967](https://doi.org/10.1090/s0002-9947-1967-0205212-3), *Topological Properties of the Hilbert Cube and the Infinite Product of Open Intervals*; Munkres 2000, *Topology*


### Metrizable Joins: Topology, Metric Independence, Embeddings, and Functoriality

`PaperLib.Topology.Metrizable.Join` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Metrizable/Join.lean) · 21 public theorems · 3 definitions · 888 lines

This module equips `TopologicalSpace.MetrizableJoin M N` with Melikhov's metrizable join topology, proves metric independence via sequence-convergence uniqueness for metrizable spaces, compares $M \star N$ with the classical topological join `TopJoin X Y` (including compact homeomorphism and a noncompact counterexample $\mathbb{N} *_{\mathrm{top}} \{0\}$ failing first countability), and establishes closed/open embeddings and functorial preservation laws.

**Main declarations**

- `TopologicalSpace.eq_of_tendsto_seq_iff`: two metrizable topologies with the same convergent sequences coincide.
- `TopologicalSpace.MetrizableJoin.instTopologicalSpace`, `TopologicalSpace.MetrizableJoin.topologicalSpace_eq_joinMetricSpace`, `TopologicalSpace.MetrizableJoin.metrizableSpace`: metrizable join topology and its independence of compatible metrics.
- `TopologicalSpace.MetrizableJoin.tendsto_left_iff_seq`, `TopologicalSpace.MetrizableJoin.tendsto_right_iff_seq`, `TopologicalSpace.MetrizableJoin.tendsto_mid_iff_seq`: topological sequence-convergence characterizations.
- `TopologicalSpace.MetrizableJoin.isClosedEmbedding_left`, `TopologicalSpace.MetrizableJoin.isClosedEmbedding_right`, `TopologicalSpace.MetrizableJoin.isOpenEmbedding_mid`: canonical endpoint and interior embeddings.
- `TopologicalSpace.MetrizableJoin.fromTopJoin`, `TopologicalSpace.MetrizableJoin.continuous_fromTopJoin`, `TopologicalSpace.MetrizableJoin.topJoinHomeomorph`: comparison with `TopJoin`.
- `TopologicalSpace.MetrizableJoin.continuous_map`, `TopologicalSpace.MetrizableJoin.isEmbedding_map`, `TopologicalSpace.MetrizableJoin.isClosedEmbedding_map`: functorial continuity and embedding preservation.
- `TopologicalSpace.MetrizableJoin.topJoinHomeomorphUnitInterval`, `TopologicalSpace.MetrizableJoin.not_firstCountableTopology_topJoin_nat_unit`, `TopologicalSpace.MetrizableJoin.not_metrizableSpace_topJoin_nat_unit`: compact agreement and noncompact failure of metrizability for `TopJoin`.

**Literature-linked results**

- *theorem, exact match* — Proves metric independence of the metrizable join topology via sequential convergence, closed endpoint embeddings and open interior embedding, functorial preservation of embeddings, and non-metrizability of the noncompact quotient join N *_top {0}. (11 declarations; Melikhov 2018; Engelking 1989)

**Sources**: [Sakai 2013](https://doi.org/10.1007/978-4-431-54397-8), *Geometric Aspects of General Topology*; Engelking 1989, *General Topology*; [Melikhov 2018](https://doi.org/10.48550/arxiv.1808.10228), *Fine shape I*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*


### Join Metric and Bounded Metric Truncation for Metrizable Joins

`PaperLib.Topology.Metrizable.JoinMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Metrizable/JoinMetric.lean) · 51 public theorems · 9 definitions · 867 lines

Flags: 2 formalization caveats

This module constructs Melikhov's four-branch join metric on the metrizable join $M \star N = M \sqcup (M \times (-1, 1) \times N) \sqcup N$ from unit-bounded metric truncations $d^{\le 1}(x, y) = \min(d(x, y), 1)$, proves its metric axioms and boundedness, and establishes the explicit metric convergence characterizations at the endpoints and interior.

**Main declarations**

- `Metric.unitBoundedDist`, `Metric.unitBoundedMetricSpace`: unit-bounded metric truncation preserving the metric topology.
- `TopologicalSpace.MetrizableJoin`, `TopologicalSpace.MetrizableJoin.left`, `TopologicalSpace.MetrizableJoin.mid`, `TopologicalSpace.MetrizableJoin.right`, `TopologicalSpace.MetrizableJoin.coord`, `TopologicalSpace.MetrizableJoin.map`, `TopologicalSpace.MetrizableJoin.leftProj`, `TopologicalSpace.MetrizableJoin.rightProj`: the join carrier, coordinate projections, and functorial map.
- `TopologicalSpace.MetrizableJoin.joinDist`, `TopologicalSpace.MetrizableJoin.joinMetricSpace`, `TopologicalSpace.MetrizableJoin.tendsto_joinMetric_left_iff`, `TopologicalSpace.MetrizableJoin.tendsto_joinMetric_right_iff`, `TopologicalSpace.MetrizableJoin.tendsto_joinMetric_mid_iff`: the four-branch join metric, its induced `MetricSpace`, and its sequence-convergence characterizations.

**Literature-linked results**

- *theorem, exact match* — Proves the triangle inequality and topological equivalence of sequence convergence for the unit-bounded metric min(d(x, y), 1). (2 declarations; Engelking 1989; Munkres 2000)
- *theorem, exact match* — Verifies the metric axioms and boundedness &lt;= 3 of Melikhov's four-branch join metric and characterizes sequence convergence at both endpoints and interior points solely in terms of the factor topologies. (6 declarations; Melikhov 2018; Sakai 2013)

**Sources**: Engelking 1989, *General Topology*; Munkres 2000, *Topology*; [Sakai 2013](https://doi.org/10.1007/978-4-431-54397-8), *Geometric Aspects of General Topology*; [Melikhov 2018](https://doi.org/10.48550/arxiv.1808.10228), *Fine shape I*


### Metrizable Mapping Cylinders: Topology, Embeddings, and Functoriality

`PaperLib.Topology.Metrizable.MappingCylinder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Metrizable/MappingCylinder.lean) · 69 public theorems · 19 definitions · 879 lines

This module develops Melikhov's metrizable mapping cylinder `TopologicalSpace.MetrizableCylinder` for a continuous map `f : C(M, N)` as a canonical subspace of the metrizable join $M \star N$, under standard Lean axioms: closedness in $M \star N$ and metrizability, structural inclusions (`mkTop`, `mkBase`, `mkCyl`, `mkPair`, `cylOpen`, `cylInterior`), continuous height and base projection, sequence-convergence criteria, closed and open embeddings, compact agreement with `TauCeti.MappingCylinder f`, functoriality preserving embeddings and closed embeddings, the canonical homotopy `mkTopHomotopy f`, and compact and noncompact witnesses.

**Main declarations**

- `TopologicalSpace.metrizableCylinderSet`, `TopologicalSpace.MetrizableCylinder`: canonical subset of `MetrizableJoin M N` and metrizable mapping cylinder type.
- `TopologicalSpace.isClosed_metrizableCylinderSet`, `TopologicalSpace.MetrizableCylinder.instMetrizableSpace`: closedness and metrizability.
- `TopologicalSpace.MetrizableCylinder.mkTop`, `TopologicalSpace.MetrizableCylinder.mkBase`, `TopologicalSpace.MetrizableCylinder.mkCyl`, `TopologicalSpace.MetrizableCylinder.mkPair`, `TopologicalSpace.MetrizableCylinder.height`, `TopologicalSpace.MetrizableCylinder.proj`: structural inclusions, height coordinate, and base projection.
- `TopologicalSpace.MetrizableCylinder.tendsto_mkTop_iff_seq`, `TopologicalSpace.MetrizableCylinder.tendsto_mkBase_iff_seq`, `TopologicalSpace.MetrizableCylinder.tendsto_mkCyl_iff_seq`: sequence-convergence criteria.
- `TopologicalSpace.MetrizableCylinder.isClosedEmbedding_mkTop`, `TopologicalSpace.MetrizableCylinder.isClosedEmbedding_mkBase`, `TopologicalSpace.MetrizableCylinder.isOpenEmbedding_cylOpen`, `TopologicalSpace.MetrizableCylinder.isOpenEmbedding_cylInterior`: canonical embeddings.
- `TopologicalSpace.MetrizableCylinder.fromTauCeti`, `TopologicalSpace.MetrizableCylinder.toTauCetiHomeomorph`, `TopologicalSpace.MetrizableCylinder.map`, `TopologicalSpace.MetrizableCylinder.mkTopHomotopy`, `TopologicalSpace.MetrizableCylinder.mkTop_homotopic_mkBase_comp`: comparison, functoriality, and top-to-base homotopy.

**Literature-linked results**

- *theorem, exact match* — Proves closedness of M_f inside M * N, sequence-convergence criteria, closed top and base embeddings, functorial preservation of embeddings and closed embeddings, and the canonical homotopy between mkTop and mkBase o f. (11 declarations; Melikhov 2018; Sakai 2013)

**Sources**: [Sakai 2013](https://doi.org/10.1007/978-4-431-54397-8), *Geometric Aspects of General Topology*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Melikhov 2018](https://doi.org/10.48550/arxiv.1808.10228), *Fine shape I*


### The Nagata–Smirnov Metrization Theorem

`PaperLib.Topology.Metrizable.NagataSmirnov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Metrizable/NagataSmirnov.lean) · 31 public theorems · 2 definitions · 580 lines

This module proves the Nagata–Smirnov metrization theorem under standard Lean axioms: a topological space $X$ is pseudometrizable if and only if it is regular and admits a $\sigma$-locally finite topological basis, and $X$ is metrizable if and only if it is $T_3$ and admits a $\sigma$-locally finite topological basis. Both collection-based (`TopologicalSpace.IsSigmaLocallyFiniteCollection`) and indexed-family-based (`IsSigmaLocallyFinite`) sufficiency criteria are provided, together with domain-authentic positive, negative, and hypothesis-sharpness witnesses on $\mathbb{R}$, discrete $\mathbb{Z}$ (and general discrete spaces), the Sorgenfrey line (`TopologicalSpace.SorgenfreyLine`), the three-point overlapping open-pair space (`TopologicalSpace.ThreePointOverlap`), and the indiscrete two-point space `(Bool, ⊤)`.

**Main declarations**

- `IsSigmaLocallyFinite.isSigmaLocallyFiniteCollection_range`: the range of a $\sigma$-locally finite indexed family $b : \iota \to \mathrm{Set}\,X$ is a $\sigma$-locally finite collection.
- `TopologicalSpace.pseudoMetrizableSpace_of_regularSpace_isSigmaLocallyFiniteCollection_basis`, `TopologicalSpace.pseudoMetrizableSpace_of_regularSpace_isSigmaLocallyFinite_basis`: Nagata–Smirnov sufficiency on regular spaces (`PseudoMetrizableSpace`).
- `TopologicalSpace.metrizableSpace_of_t3Space_isSigmaLocallyFiniteCollection_basis`, `TopologicalSpace.metrizableSpace_of_t3Space_isSigmaLocallyFinite_basis`: Nagata–Smirnov sufficiency on $T_3$ spaces (`MetrizableSpace`).
- `pseudoMetrizableSpace_iff_regularSpace_and_exists_isSigmaLocallyFiniteCollection_basis`, `pseudoMetrizableSpace_iff_exists_isSigmaLocallyFiniteCollection_basis`, `metrizableSpace_iff_t3Space_and_exists_isSigmaLocallyFiniteCollection_basis`, `metrizableSpace_iff_exists_isSigmaLocallyFiniteCollection_basis` (in `namespace TopologicalSpace`): full Nagata–Smirnov characterizations of pseudometrizable and metrizable spaces.
- `TopologicalSpace.t3Space_sorgenfreyLine`, `TopologicalSpace.not_exists_isTopologicalBasis_isSigmaLocallyFiniteCollection_sorgenfreyLine`, `TopologicalSpace.not_isSigmaLocallyFiniteCollection_sorgenfreyBasis`, `TopologicalSpace.exists_t3Space_not_exists_isSigmaLocallyFiniteCollection_basis`: negative and basis-sharpness witnesses on `TopologicalSpace.SorgenfreyLine`.
- `TopologicalSpace.isTopologicalBasis_open_threePointOverlap`, `TopologicalSpace.isSigmaLocallyFiniteCollection_open_threePointOverlap`, `TopologicalSpace.not_pseudoMetrizableSpace_threePointOverlap`: regularity-sharpness witnesses on `TopologicalSpace.ThreePointOverlap`.
- `TopologicalSpace.isTopologicalBasis_singleton_univ_top_bool`, `TopologicalSpace.isSigmaLocallyFiniteCollection_singleton_univ_top_bool`, `TopologicalSpace.regularSpace_top_bool`, `TopologicalSpace.pseudoMetrizableSpace_top_bool`, `TopologicalSpace.not_t0Space_top_bool`, `TopologicalSpace.not_t3Space_top_bool`, `TopologicalSpace.not_metrizableSpace_top_bool`, `TopologicalSpace.exists_regularSpace_isSigmaLocallyFiniteCollection_basis_not_metrizableSpace`: $T_0$/$T_3$-sharpness witnesses on the indiscrete two-point space `(Bool, ⊤)`.
- `TopologicalSpace.metrizableSpace_real`, `TopologicalSpace.locallyFinite_singleton_of_discreteTopology`, `TopologicalSpace.isTopologicalBasis_range_singleton_of_discreteTopology`, `TopologicalSpace.isSigmaLocallyFiniteCollection_range_singleton_of_discreteTopology`, `TopologicalSpace.isTopologicalBasis_range_singleton_int`, `TopologicalSpace.isSigmaLocallyFiniteCollection_range_singleton_int`, `TopologicalSpace.metrizableSpace_int`: positive witnesses on Euclidean $\mathbb{R}$, general discrete spaces, and discrete $\mathbb{Z}$.

**Literature-linked results**

- *theorem, exact match* — Proves the Nagata-Smirnov theorem that a topological space is metrizable (respectively pseudometrizable) if and only if it is T3 (respectively regular) and admits a sigma-locally finite basis, together with the Sorgenfrey line counterexample. (7 declarations; Nagata 1950; Smirnov 1953; Engelking 1989; Willard 2004)

**Sources**: Engelking 1989, *General Topology*; Munkres 2000, *Topology*; [Nagata 1950](https://openalex.org/W1572322870), *On a necessary and sufficient condition of metrizability*; [Smirnov 1953](https://openalex.org/W567449939), *On metrization of topological spaces*; Willard 2004, *General topology*


### Partial Metrizable Mapping Cylinders: Topology, Gluing, and Subspace Functoriality

`PaperLib.Topology.Metrizable.PartialCylinder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Metrizable/PartialCylinder.lean) · 78 public theorems · 17 definitions · 963 lines

This module develops the **partial metrizable mapping cylinder** `TopologicalSpace.PartialMetrizableCylinder` $MC_M(f)$ of a continuous map $f : C(L, N)$ defined on an arbitrary subset $L \subseteq M$, realized as a canonical subspace of the metrizable join $M \star N$ under standard Lean axioms: closedness in $M \star N$ when $L$ is closed and unconditional subspace metrizability, structural inclusions (`mkTop`, `mkBase`, `mkCyl`, `mkPair`, `inclCylinder`), continuous height and sequential convergence criteria, the restriction homotopy `mkTopRestrictHomotopy`, full-domain and closed-gluing homeomorphisms (`univHomeomorph`, `closedGluingHomeomorph`), subspace restriction embeddings (`restrictSubspace`, `subspaceMap`), and concrete sharpness and gluing witnesses.

**Main declarations**

- `TopologicalSpace.partialMetrizableCylinderSet`, `TopologicalSpace.PartialMetrizableCylinder`: canonical subset of `MetrizableJoin M N` and partial metrizable mapping cylinder type.
- `TopologicalSpace.isClosed_partialMetrizableCylinderSet`, `TopologicalSpace.PartialMetrizableCylinder.instMetrizableSpace`: closedness and metrizability.
- `TopologicalSpace.PartialMetrizableCylinder.mkTop`, `mkBase`, `mkCyl`, `mkPair`, `height`, `inclCylinder`, `tendsto_mkTop_iff_seq`, `tendsto_mkBase_iff_seq`, `tendsto_mkCyl_iff_seq`: structural inclusions, continuous height, cylinder embedding, and sequential convergence.
- `TopologicalSpace.PartialMetrizableCylinder.univHomeomorph`, `closedGluingHomeomorph`, `restrictSubspace`, `subspaceMap`, `isEmbedding_subspaceMap`, `isClosedEmbedding_subspaceMap`: full-domain and closed-gluing homeomorphisms and subspace restriction embeddings.

**Literature-linked results**

- *theorem, exact match* — Proves closedness of MC_M(f) in M * N when L is closed, closed top and base embeddings, topological/closed embedding of M_f and of restricted subspace cylinders, and the restriction homotopy on L. (9 declarations; Melikhov 2018; Sakai 2013)

**Sources**: [Sakai 2013](https://doi.org/10.1007/978-4-431-54397-8), *Geometric Aspects of General Topology*; [Chapman 1976](https://doi.org/10.1090/cbms/028), *Lectures on Hilbert Cube Manifolds*; [Melikhov 2018](https://doi.org/10.48550/arxiv.1808.10228), *Fine shape I*


### $\pi$-Bases, $\sigma$-Disjoint Families, and Cocountable Counterexamples

`PaperLib.Topology.Metrizable.PiBase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Metrizable/PiBase.lean) · 43 public theorems · 5 definitions · 617 lines

This module develops the general and set-theoretic topology of $\sigma$-disjoint set families, $\pi$-bases, and $\sigma$-disjoint $\pi$-bases on topological spaces, establishes their invariance under homeomorphisms and their existence in second-countable, pseudometric, pseudometrizable, and metrizable spaces, and constructs the cocountable topology on $\mathcal{P}(\mathbb{N})$ (`TopologicalSpace.CocountableSetNat`) providing canonical non-tautology counterexamples alongside positive witnesses on $\mathbb{R}$.

**Main declarations**

- `Set.IsSigmaDisjointFamily`, `Set.isSigmaDisjointFamily_iff`: $\sigma$-disjoint families of subsets of a type $X$.
- `TopologicalSpace.IsPiBase`, `TopologicalSpace.isPiBase_iff`: $\pi$-bases of nonempty open sets in a topological space $X$.
- `TopologicalSpace.IsSigmaDisjointPiBase`, `TopologicalSpace.isSigmaDisjointPiBase_iff`: $\sigma$-disjoint $\pi$-bases of $X$.
- `TopologicalSpace.HasSigmaDisjointPiBase`, `TopologicalSpace.hasSigmaDisjointPiBase_iff`: topological spaces admitting a $\sigma$-disjoint $\pi$-base.
- `TopologicalSpace.IsTopologicalBasis.isPiBase_sdiff_empty`, `TopologicalSpace.isPiBase_setOf_isOpen_and_nonempty`: removing $\emptyset$ from any topological basis yields a $\pi$-base; the family of all nonempty open sets is a $\pi$-base.
- `Homeomorph.isPiBase_image`, `Homeomorph.hasSigmaDisjointPiBase_iff`: homeomorphism transfer and invariance for $\pi$-bases and $\sigma$-disjoint $\pi$-bases.
- `TopologicalSpace.HasSigmaDisjointPiBase.of_secondCountableTopology`: every second-countable topological space has a $\sigma$-disjoint $\pi$-base.
- `Metric.hasSigmaDisjointPiBase`, `TopologicalSpace.PseudoMetrizableSpace.hasSigmaDisjointPiBase`, `TopologicalSpace.MetrizableSpace.hasSigmaDisjointPiBase`: every pseudometric, pseudometrizable, or metrizable space has a $\sigma$-disjoint $\pi$-base.
- `TopologicalSpace.CocountableSetNat`, `TopologicalSpace.not_discreteTopology_univ_cocountableSetNat`, `TopologicalSpace.not_hasSigmaDisjointPiBase_cocountableSetNat`, `TopologicalSpace.not_isSigmaDisjointFamily_open_nonempty_cocountableSetNat`: non-tautology witnesses on the uncountable cocountable space `TopologicalSpace.CocountableSetNat`.

**Literature-linked results**

- *theorem, exact match* — Proves that every second-countable, pseudometrizable, or metrizable space admits a sigma-disjoint pi-base, while the uncountable cocountable space on P(N) does not. (7 declarations; White 1974; Hodel 1984; Engelking 1989)

**Sources**: [Hodel 1984](https://doi.org/10.1016/b978-0-444-86580-9.50004-5), *Cardinal Functions I*; [White 1974](https://doi.org/10.1007/bfb0068507), *Topological spaces that are α-favorable for a player with perfect information*; [Juhász 1980](https://openalex.org/W2117394616), *Cardinal functions in topology, ten years later*; Engelking 1989, *General Topology*


### Topological Weight Bounds for Embeddings, Pseudometrizable Spaces, and Products

`PaperLib.Topology.Metrizable.ProductWeight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Metrizable/ProductWeight.lean) · 14 public theorems · 0 definitions · 265 lines

This module develops universe-polymorphic bounds on the topological weight $w(X)$ (`TopologicalSpace.topologicalWeight`) under topological embeddings, for pseudometrizable spaces, for binary Cartesian products, and for separable pseudometrizable spaces, together with an exact formula for discrete spaces and concrete witnesses on $\mathbb{R}$ and `Bool`.

**Main declarations**

- `TopologicalSpace.topologicalWeight_le_of_isInducing_lift`
- `TopologicalSpace.topologicalWeight_le_of_isEmbedding_lift`
- `TopologicalSpace.topologicalWeight_le_max_aleph0_card_of_pseudoMetrizableSpace`
- `TopologicalSpace.topologicalWeight_prod_le_mul_lift`
- `TopologicalSpace.topologicalWeight_prod_le_max_aleph0_lift`
- `TopologicalSpace.topologicalWeight_prod_le_max_aleph0`
- `TopologicalSpace.separableSpace_of_topologicalWeight_le_aleph0`
- `TopologicalSpace.topologicalWeight_le_aleph0_of_separableSpace`
- `TopologicalSpace.topologicalWeight_eq_card_of_discreteTopology`
- `TopologicalSpace.topologicalWeight_real`
- `TopologicalSpace.topologicalWeight_prod_real`
- `TopologicalSpace.topologicalWeight_bool`
- `TopologicalSpace.topologicalWeight_prod_bool`
- `TopologicalSpace.max_topologicalWeight_bool_lt_prod`

**Literature-linked results**

- *theorem, exact match* — Proves universe-polymorphic weight monotonicity along embeddings, w(X) &lt;= max(aleph_0, |X|) and w(X) &lt;= aleph_0 &lt;-> SeparableSpace X for pseudometrizable spaces, product weight bounds, and w(X) = |X| for discrete spaces. (7 declarations; Hodel 1984; Engelking 1989; Willard 2004)

**Sources**: [Hodel 1984](https://doi.org/10.1016/b978-0-444-86580-9.50004-5), *Cardinal Functions I*; [Juhász 1980](https://openalex.org/W2117394616), *Cardinal functions in topology, ten years later*; Engelking 1989, *General Topology*; Willard 2004, *General topology*


### Relative Metrizable Mapping Cylinders, Coercive Scales, and Negligibility

`PaperLib.Topology.Metrizable.RelativeCylinder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Metrizable/RelativeCylinder.lean) · 101 public theorems · 46 definitions · 1,468 lines

This module develops the **relative metrizable mapping cylinder** of `f : C(M, N)` relative to a closed subset `X : Set M` on which `X.domRestrict f` is proper, realized inside `MetrizableCylinder f` under standard Lean axioms.

**Main declarations**

- `TopologicalSpace.relativeMetrizableCylinderSet`, `TopologicalSpace.ScaledRelativeCylinder`: height-clamped closed subspace of `MetrizableCylinder f` and structural API.
- `TopologicalSpace.ScaledRelativeCylinder.cylinderDeformation`, `retractFromCylinder`, `homotopyEquivBase`: strong deformation retraction and base homotopy equivalence.
- `TopologicalSpace.IsCoerciveScale`, `canonicalScale`, `isCoerciveScale_canonicalScale`, `exists_isCoerciveScale`: coercive scales and canonical graph-distance scale.
- `TopologicalSpace.ScaledRelativeCylinder.scaleHomeomorph`, `isClosedEmbedding_inclDom`, `complHomeomorphCylinder`, `isDeformationNegligible_image_mkBase`, and `TopologicalSpace.RelativeMetrizableCylinder`: scale independence, closed embedding, complement homeomorphism, negligibility transfer, and canonical relative mapping cylinder.
- `TopologicalSpace.compactSpace_scaledRelativeCylinder_decaying`, `not_compactSpace_scaledRelativeCylinder_unit`, `isEmpty_homeomorph_scaledRelativeCylinder_nonCoercive`, `not_isEmbedding_inclDom_nonCoerciveDecayingScale`: sharpness counterexample.

**Literature-linked results**

- *theorem, exact match* — Proves existence of canonical coercive scales, closed domain embeddings under injectivity on X, preservation of deformation negligibility, and failure of scale invariance for non-coercive scales. (9 declarations; Melikhov 2018; Sakai 2013; Chapman 1976)

**Sources**: [Sakai 2013](https://doi.org/10.1007/978-4-431-54397-8), *Geometric Aspects of General Topology*; [Chapman 1976](https://doi.org/10.1090/cbms/028), *Lectures on Hilbert Cube Manifolds*; [Melikhov 2018](https://doi.org/10.48550/arxiv.1808.10228), *Fine shape I*


### Sierpiński's Topological Characterization of the Rational Numbers

`PaperLib.Topology.Metrizable.SierpinskiRat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Metrizable/SierpinskiRat.lean) · 19 public theorems · 7 definitions · 909 lines

This module formalizes Sierpiński's 1920 topological characterization of $\mathbb{Q}$: up to homeomorphism, $\mathbb{Q}$ is the unique nonempty countable metrizable topological space with no isolated points (`PerfectSpace`).

**Main declarations**

- `TopologicalSpace.perfectSpace_iff_forall_not_isOpen_singleton`, `PerfectSpace.not_isOpen_singleton`, `PerfectSpace.iff_forall_isOpen_nonempty_infinite`, `IsOpen.infinite_of_nonempty`, `TopologicalSpace.preperfect_iff_perfectSpace_subtype`, `Homeomorph.perfectSpace_iff`, `TopologicalSpace.perfectSpace_rat`: isolated-point characterizations of `PerfectSpace`, open-set infinitude in $T_1$ perfect spaces, subspace `Preperfect` equivalence, homeomorphism invariance, and `PerfectSpace ℚ`.
- `Metric.exists_isClopen_mem_ball_of_countable`, `Metric.exists_isClopen_mem_of_isOpen_of_countable`: in a countable metric space, every open ball (and hence every open neighborhood) of a point contains a clopen neighborhood of that point with arbitrarily small diameter.
- `TopologicalSpace.exists_linearOrder_orderTopology_of_countable_metrizable`: every nonempty countable metrizable space without isolated points admits a dense linear order without endpoints whose order topology coincides with the given topology.
- `TopologicalSpace.nonempty_homeomorph_rat_of_countable_metrizable`, `TopologicalSpace.nonempty_homeomorph_rat_iff`, `TopologicalSpace.nonempty_homeomorph_rat_iff_forall_not_isOpen_singleton`, `TopologicalSpace.nonempty_subtype_homeomorph_rat_iff`, `TopologicalSpace.nonempty_subtype_homeomorph_rat_iff_preperfect`: Sierpiński's topological characterization of $\mathbb{Q}$ and subspace characterizations in metrizable ambient spaces.
- `TopologicalSpace.nonempty_homeomorph_rat_self`, `TopologicalSpace.nonempty_ratInIooZeroOne_homeomorph_rat`, `TopologicalSpace.not_nonempty_nat_homeomorph_rat`, `TopologicalSpace.not_nonempty_real_homeomorph_rat`: concrete positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves Sierpinski's theorem that a topological space is homeomorphic to Q if and only if it is nonempty, countable, metrizable, and has no isolated points (PerfectSpace). (6 declarations; Sierpiński 1920; Kechris 1995; Engelking 1989)

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; Engelking 1989, *General Topology*; [Sierpiński 1920](https://doi.org/10.4064/fm-1-1-11-16), *Sur une propriété topologique des ensembles dénombrables denses en soi*


### Stratifiable Spaces, Semi-Stratifiable Spaces, $\sigma$-Spaces, and $k$-Semistratifiable Spaces

`PaperLib.Topology.Metrizable.Stratifiable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Metrizable/Stratifiable.lean) · 88 public theorems · 15 definitions · 1,447 lines

This module develops stratifiable spaces (Ceder--Borges), $k$-semistratifiable spaces (Lutzer), $\sigma$-spaces (Okuyama--Nagata), and semi-stratifiable spaces (Creede), together with $G_\delta$-diagonal sequences, $KG$-sequences, and their pullback theorems under proper mappings, proved under standard Lean axioms.

**Main declarations**

- `TopologicalSpace.IsSemistratification`, `TopologicalSpace.IsSemiStratifiable`, `TopologicalSpace.IsStratification`, `TopologicalSpace.IsStratifiable`, `TopologicalSpace.IsSigmaSpace`, `TopologicalSpace.IsKSemistratification`, `TopologicalSpace.IsKSemiStratifiable`: generalized metric space classes and `@[simp]` API.
- `TopologicalSpace.IsStratifiable.isKSemiStratifiable`, `TopologicalSpace.IsSigmaSpace.isSemiStratifiable`, `TopologicalSpace.IsStratifiable.paracompactSpace`, `TopologicalSpace.IsSemiStratifiable.compactSpace_of_countablyCompactSpace`, `TopologicalSpace.IsStratifiable.of_pseudoMetrizableSpace`, `TopologicalSpace.IsSigmaSpace.of_pseudoMetrizableSpace`: hierarchy, paracompactness, and pseudometrizable instances.
- `TopologicalSpace.IsGDeltaDiagonalSequence`, `TopologicalSpace.IsKGSequence`, `TopologicalSpace.IsSemiStratifiable.of_isProperMap_hasGDeltaDiagonal`, `TopologicalSpace.IsSigmaSpace.of_isProperMap_hasGDeltaDiagonal`, `TopologicalSpace.IsStratifiable.of_isProperMap_hasGDeltaDiagonal`, `TopologicalSpace.isKSemiStratifiable_iff_exists_isKGSequence_of_isProperMap`: diagonal cover sequences, Borges--Creede--Okuyama proper pullbacks, and Lin's $k$-semistratifiable theorem.

**Literature-linked results**

- *theorem, close match* — Proves the generalized-metric hierarchy, normality and paracompactness of stratifiable spaces, compactness of countably compact semi-stratifiable spaces, and pullback of generalized metric classes along proper maps under diagonal cover conditions. (11 declarations; Ceder 1961; Borges 1966; Creede 1970; Lutzer 1971)

**Sources**: [Gruenhage 1984](https://doi.org/10.1016/b978-0-444-86580-9.50013-6), *Generalized Metric Spaces*; Engelking 1989, *General Topology*; [Ceder 1961](https://doi.org/10.2140/pjm.1961.11.105), *Some generalizations of metric spaces*; [Borges 1966](https://doi.org/10.2140/pjm.1966.17.1), *On stratifiable spaces*; [Creede 1970](https://doi.org/10.2140/pjm.1970.32.47), *Concerning semi-stratifiable spaces*; [Lutzer 1971](https://doi.org/10.1016/0016-660x(71)90109-7), *Semimetrizable and stratifiable spaces*


### Diagonal Hierarchy and Submetrizable Topological Spaces

`PaperLib.Topology.Metrizable.Submetrizable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Metrizable/Submetrizable.lean) · 60 public theorems · 8 definitions · 852 lines

This module develops open neighborhoods of the diagonal $\Delta_X \subseteq X \times X$, the hierarchy of $G_\delta$-diagonals, regular $G_\delta$-diagonals, and zero-set diagonals, and submetrizable topological spaces together with continuous pseudometrics, functional Hausdorff separation, coarser-metrizable-topology and continuous-metric characterizations, and compact metrizability.

**Main declarations**

- `TopologicalSpace.openDiagonalNhds`, `TopologicalSpace.HasGDeltaDiagonal`, `TopologicalSpace.hasGDeltaDiagonal_iff_isGδ_diagonal`, `TopologicalSpace.HasRegularGDeltaDiagonal`, `TopologicalSpace.HasZeroSetDiagonal`: open neighborhoods of the diagonal $\Delta_X \subseteq X \times X$, $G_\delta$-diagonals (and their equivalence with `IsGδ (Set.diagonal X)`), regular $G_\delta$-diagonals, and zero-set diagonals.
- `TopologicalSpace.biInter_openDiagonalNhds_eq_diagonal`, `TopologicalSpace.t1Space_iff_biInter_openDiagonalNhds_eq_diagonal`, `TopologicalSpace.biInter_closure_openDiagonalNhds_eq_diagonal`, `TopologicalSpace.t25Space_iff_biInter_closure_openDiagonalNhds`: characterizations of $T_1$ and Urysohn ($T_{2\frac{1}{2}}$) separation via intersections of open diagonal neighborhoods and their closures.
- `TopologicalSpace.HasZeroSetDiagonal.hasRegularGDeltaDiagonal`, `TopologicalSpace.HasRegularGDeltaDiagonal.hasGDeltaDiagonal`, `TopologicalSpace.HasRegularGDeltaDiagonal.t25Space`, `TopologicalSpace.HasRegularGDeltaDiagonal.t2Space`, `TopologicalSpace.HasGDeltaDiagonal.t1Space`, `TopologicalSpace.HasZeroSetDiagonal.of_continuous_injective`, `TopologicalSpace.HasRegularGDeltaDiagonal.of_continuous_injective`, `TopologicalSpace.HasGDeltaDiagonal.of_continuous_injective`: implications and continuous-injection pullbacks along the diagonal hierarchy.
- `TopologicalSpace.IsSubmetrizableSpace`, `TopologicalSpace.IsContinuousPseudometric`, `TopologicalSpace.IsFunctionallyHausdorff`: submetrizable spaces, continuous pseudometrics, and functionally Hausdorff spaces.
- `TopologicalSpace.isSubmetrizableSpace_iff_exists_continuous_metric`, `TopologicalSpace.isSubmetrizableSpace_iff_exists_coarser_metrizable`, `TopologicalSpace.isSubmetrizableSpace_tfae`, `TopologicalSpace.IsSubmetrizableSpace.hasZeroSetDiagonal`, `TopologicalSpace.IsSubmetrizableSpace.hasRegularGDeltaDiagonal`, `TopologicalSpace.IsSubmetrizableSpace.hasGDeltaDiagonal`, `TopologicalSpace.IsSubmetrizableSpace.isFunctionallyHausdorff`, `TopologicalSpace.IsSubmetrizableSpace.t25Space`, `TopologicalSpace.IsSubmetrizableSpace.t2Space`, `TopologicalSpace.IsSubmetrizableSpace.metrizableSpace_of_compactSpace`: characterizations and consequences of submetrizability.
- `TopologicalSpace.isSubmetrizableSpace_real`, `TopologicalSpace.isContinuousPseudometric_real`, `TopologicalSpace.hasZeroSetDiagonal_real`, `TopologicalSpace.hasRegularGDeltaDiagonal_real`, `TopologicalSpace.hasGDeltaDiagonal_real`, `TopologicalSpace.isFunctionallyHausdorff_real`, `TopologicalSpace.not_hasGDeltaDiagonal_prod_induced_snd`, `TopologicalSpace.not_hasRegularGDeltaDiagonal_prod_induced_snd`, `TopologicalSpace.not_hasZeroSetDiagonal_prod_induced_snd`, `TopologicalSpace.not_isSubmetrizableSpace_prod_induced_snd`, `TopologicalSpace.not_isFunctionallyHausdorff_prod_induced_snd`, `TopologicalSpace.not_isContinuousPseudometric_induced_indicator_Ioi_real`: concrete positive and negative witnesses on $\mathbb{R}$ and $\mathbb{R} \times \mathbb{R}$.

**Literature-linked results**

- *theorem, exact match* — Proves diagonal characterizations of T1 and Urysohn separation, the four-way equivalence characterizing submetrizable spaces via coarser metrizable topologies and continuous metrics, and metrizability of compact submetrizable spaces. (10 declarations; Gruenhage 1984; Borges 1966; Engelking 1989)

**Sources**: [Gruenhage 1984](https://doi.org/10.1016/b978-0-444-86580-9.50013-6), *Generalized Metric Spaces*; Engelking 1989, *General Topology*; Willard 2004, *General topology*; [Borges 1966](https://doi.org/10.2140/pjm.1966.17.1), *On stratifiable spaces*


### Cardinal Logarithms, Tychonoff Cubes, and the Hewitt--Marczewski--Pondiczery Theorem

`PaperLib.Topology.Metrizable.TychonoffCube` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Metrizable/TychonoffCube.lean) · 53 public theorems · 2 definitions · 827 lines

This module develops the cardinal logarithm $\log \kappa = \inf\{\mu \mid \kappa \le 2^\mu\}$ (`Cardinal.log`), the fundamental cardinal bounds relating cardinality, topological weight (`TopologicalSpace.topologicalWeight`), and topological density (`TopologicalSpace.topologicalDensity`) across $T_0$, $T_2$, and regular spaces, topological weight bounds for subspaces, Tychonoff cubes $I \to [0, 1]$, and Cantor cubes $I \to \mathrm{Bool}$, Tychonoff's universal embedding theorem for $T_{3\frac{1}{2}}$ spaces into $I \to [0, 1]$, the Hewitt--Marczewski--Pondiczery theorem characterizing separability of arbitrary products up to $|I| \le \mathfrak{c}$, and domain-authentic positive and sharpness counterexamples.

**Main declarations**

- `Cardinal.log`, `Cardinal.log_def`, `Cardinal.bddBelow_log_set`, `Cardinal.nonempty_log_set`, `Cardinal.le_two_power_log`, `Cardinal.log_le_iff`, `Cardinal.lt_log_iff`, `Cardinal.gc_log_two_power`, `Cardinal.log_mono`, `Cardinal.log_zero`, `Cardinal.log_one`, `Cardinal.log_aleph0`, `Cardinal.aleph0_le_log_iff`, `Cardinal.log_two_power_le`, `Cardinal.log_le_continuum_of_le_two_power_continuum`: cardinal logarithm and its Galois connection with $2^\mu$.
- `TopologicalSpace.cardinalMk_le_two_power_topologicalWeight`, `TopologicalSpace.cardinalMk_le_two_power_two_power_topologicalDensity`, `TopologicalSpace.cardinalMk_le_two_power_continuum_of_separableSpace`, `TopologicalSpace.topologicalWeight_le_two_power_topologicalDensity`, `TopologicalSpace.topologicalWeight_le_continuum_of_separableSpace`: fundamental cardinal inequalities $\#X \le 2^{w(X)}$ ($T_0$), $\#X \le 2^{2^{d(X)}}$ ($T_2$), and $w(X) \le 2^{d(X)}$ (regular), together with separable corollaries and `Cardinal.log` forms.
- `TopologicalSpace.topologicalWeight_subtype_le`, `TopologicalSpace.topologicalWeight_pi_unitInterval_le`, `TopologicalSpace.topologicalWeight_pi_unitInterval_le_of_infinite`, `TopologicalSpace.topologicalWeight_pi_bool_le`, `TopologicalSpace.topologicalWeight_pi_bool_le_of_infinite`: subspace monotonicity and weight bounds for Tychonoff cubes $I \to [0, 1]$ and Cantor cubes $I \to \mathrm{Bool}$.
- `TopologicalSpace.exists_isEmbedding_pi_unitInterval`, `TopologicalSpace.exists_isEmbedding_pi_unitInterval_of_le`, `TopologicalSpace.exists_isClosedEmbedding_pi_unitInterval`, `TopologicalSpace.exists_isClosedEmbedding_pi_unitInterval_of_le`: Tychonoff's embedding theorem for $T_{3\frac{1}{2}}$ spaces (and closed embeddings for compact $T_{3\frac{1}{2}}$ spaces) into $I \to [0, 1]$.
- `TopologicalSpace.separableSpace_pi_of_cardinalMk_le_continuum`, `TopologicalSpace.separableSpace_pi_unitInterval_of_le_continuum`, `TopologicalSpace.separableSpace_pi_bool_of_le_continuum`, `TopologicalSpace.cardinalMk_le_continuum_of_separableSpace_pi`, `TopologicalSpace.cardinalMk_le_continuum_of_separableSpace_pi_unitInterval`, `TopologicalSpace.cardinalMk_le_continuum_of_separableSpace_pi_bool`: the Hewitt--Marczewski--Pondiczery product separability theorem and its converse for nontrivial Hausdorff factors.
- `TopologicalSpace.separableSpace_fun_nat_bool_unitInterval`, `TopologicalSpace.not_separableSpace_set_fun_nat_bool_bool`, `TopologicalSpace.exists_isEmbedding_real_fun_nat_unitInterval`, `TopologicalSpace.not_exists_isEmbedding_cocountableSetNat_pi_unitInterval`, `TopologicalSpace.not_cardinalMk_le_two_power_topologicalWeight_indiscrete_fin_three`, `TopologicalSpace.not_cardinalMk_le_two_power_two_power_topologicalDensity_cofinite`, `TopologicalSpace.not_topologicalWeight_le_continuum_cofinite_set_fun_nat_bool`: positive and sharpness counterexamples.

**Literature-linked results**

- *theorem, exact match* — Proves Pospišil-de Groot exponential cardinal bounds for T0, Hausdorff, and regular spaces together with Tychonoff's universal embedding theorem into [0,1]^I. (7 declarations; Tychonoff 1930; Engelking 1989; Willard 2004)
- *theorem, exact match* — Proves the Hewitt-Marczewski-Pondiczery theorem: a product of separable spaces (and in particular [0,1]^I or {0,1}^I) is separable up to |I| &lt;= c, with exact equivalence when each factor is Hausdorff with at least two points. (4 declarations; Pondiczery 1944; Hewitt 1946; Marczewski 1947; Engelking 1989)

**Sources**: Engelking 1989, *General Topology*; [Hodel 1984](https://doi.org/10.1016/b978-0-444-86580-9.50004-5), *Cardinal Functions I*; [Juhász 1980](https://openalex.org/W2117394616), *Cardinal functions in topology, ten years later*; [Tychonoff 1930](https://doi.org/10.1007/bf01782364), *Über die topologische Erweiterung von Räumen*; Willard 2004, *General topology*; [Pondiczery 1944](https://doi.org/10.1215/s0012-7094-44-01171-3), *Power problems in abstract spaces*; [Hewitt 1946](https://doi.org/10.1090/s0002-9904-1946-08613-9), *A remark on density characters*; [Marczewski 1947](https://doi.org/10.4064/fm-34-1-127-143), *Séparabilité et multiplication cartésienne des espaces topologiques*


