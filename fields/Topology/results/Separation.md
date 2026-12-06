# Separation

Area `PaperLib.Topology.Separation` of DeepMind's PaperLib: 27 modules, 1,178 public theorems, 221 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlmostPSpace` | 24 | Almost $P$-Spaces, Middle $P$-Spaces, and $z^\circ$-Ideals of Intermediate Rings |
| `BasicallyDisconnected` | 25 | Basically Disconnected Spaces, Stone $\sigma$-Completeness, and Dedekind $\sigma$-Completeness |
| `BingHanner` | 53 | $G_\delta$-Closed Spaces, Collectionwise Normality, and the Bing–Hanner Modification |
| `Concentric` | 22 | Concentric Topological Spaces |
| `DifferenceSet` | 39 | Difference Sets and the $D_0$, $D_1$, $D_2$ Separation Axioms |
| `EquivariantKuratowski` | 41 | Equivariant Kuratowski Separation, Invariant Urysohn Functions, and Maximal Orbit Types |
| `FiniteApproximation` | 72 | Finite $T_0$ Approximations of Compact Hausdorff Spaces |
| `HausdorffQuotient` | 44 | Universal Hausdorff Reflection and Maximal Hausdorff Quotient |
| `HausdorffReflection` | 88 | Separation Reflections and the Hausdorff Quotient |
| `HomogeneousSymmetry` | 8 | Homogeneous Topological Spaces and the Arkhangel'skiĭ–Motorov Symmetry Theorem |
| `KHausdorff` | 37 | $k_1$-Hausdorff, $k_2$-Hausdorff, Anticompact, and Hyperconnected Spaces |
| `LineWithOrigins` | 64 | The Line with $k$ Inseparable Origins |
| `LocallyHausdorff` | 33 | Locally Hausdorff Topological Spaces and the Line with Two Origins |
| `MoorePlane` | 22 | The Moore Plane (Niemytzky's Tangent Disc Topology) |
| `MysiorPlane` | 36 | Geometric Counterexamples in the Semiregular and Functional Separation Hierarchy |
| `NiemytzkyPlane` | 57 | The Niemytzky Plane (Moore Tangent-Disc Space) |
| `NormalMap` | 74 | $F_\sigma$-Sets and Pasynkov--Musaev Fiberwise Normal Mappings |
| `NowhereLocallyCompact` | 20 | Nowhere Locally Compact Spaces and Obstructions to Semi-Hausdorffness |
| `PKappaSpace` | 44 | $P_\kappa$-Points and $P_\kappa$-Spaces |
| `PSpace` | 70 | $P$-Points, $P$-Spaces, and Gillman--Jerison's Theorem on Function Rings |
| `PointSetEquivalences` | 29 | Point-Set Topology Equivalences and Separating Examples |
| `QuarterSeparation` | 97 | Quarter Separation Axioms, Quasi-Hausdorffness, and Spectral Stone Spaces |
| `RetractClosed` | 27 | Retract-Closed ($\mathrm{RC}$) Spaces |
| `Semiregular` | 57 | Regular Open Subsets and Semiregular Separation Axioms |
| `StronglyZeroDimensional` | 21 | Strongly Zero-Dimensional Spaces, Extremal Disconnectedness, and $C^*$-Embeddings |
| `Ultraspace` | 30 | Ultraspaces and the Steiner–Fröhlich Representation of $T_1$ Topologies |
| `ZEmbedded` | 44 | $C^*$-Embedded and $z$-Embedded Subspaces and Continuum-Discrete Obstructions |

### Almost $P$-Spaces, Middle $P$-Spaces, and $z^\circ$-Ideals of Intermediate Rings

`PaperLib.Topology.Separation.AlmostPSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Separation/AlmostPSpace.lean) · 24 public theorems · 2 definitions · 709 lines

This module develops the topological theory of almost $P$-spaces and middle $P$-spaces together with their ring-theoretic characterizations in $C(X, \mathbb{R})$ and intermediate rings $A \in \Sigma(X)$:

1. **Almost $P$-spaces (`TopologicalSpace.IsAlmostPSpace`)**: spaces in which every nonempty $G_\delta$ set has nonempty interior, closure under homeomorphisms, the implication `IsPSpace → IsAlmostPSpace`, the zero-set characterization on completely regular spaces (via `TopologicalSpace.exists_zeroSet_mem_subset_of_isGδ`), and nontrivial witnesses including the one-point Lindelöfication $L(\mathbb{R})$, the one-point compactification of an uncountable discrete space (separating almost $P$-spaces from $P$-spaces), and the negative witness $\mathbb{R}$.
2. **Azarpanah--Karamzadeh--Aliabad theorem (`ContinuousMap.isAlmostPSpace_tfae`)**: for a completely regular space $X$, equivalence between $X$ being an almost $P$-space, every maximal ideal of $C(X, \mathbb{R})$ being a $z^\circ$-ideal, and every ring $z$-ideal of $C(X, \mathbb{R})$ being a $z^\circ$-ideal.
3. **Bag--Acharyya--Mandal theorems (`ContinuousMap.IsIntermediateRing`)**: characterization of almost $P$-spaces via fixed maximal $z^\circ$-ideals of any intermediate ring $A \in \Sigma(X)$, existence of a maximal ideal failing to be a $z^\circ$-ideal in every proper intermediate ring $A \neq C(X, \mathbb{R})$ on any topological space $X$, and characterization of $A = C(X, \mathbb{R})$ among intermediate rings on completely regular almost $P$-spaces.
4. **Middle $P$-spaces (`TopologicalSpace.IsMiddlePSpace`)**: spaces in which every nonempty intersection of two proper zero sets covering $X$ has nonempty interior, the implication `IsAlmostPSpace → IsMiddlePSpace`, zero-product and disconnected-complement characterizations, homeomorphism invariance, and nontrivial witnesses on `Fin 2` and $\mathbb{R}$.

**Main declarations**

- `TopologicalSpace.IsAlmostPSpace`, `TopologicalSpace.isAlmostPSpace_iff`, `TopologicalSpace.IsAlmostPSpace.of_isPSpace`, `TopologicalSpace.IsAlmostPSpace.nonempty_interior_zeroSet`, `TopologicalSpace.exists_zeroSet_mem_subset_of_isGδ`, `TopologicalSpace.isAlmostPSpace_iff_forall_zeroSet_interior_nonempty`, `Homeomorph.isAlmostPSpace_iff`, `OnePoint.isAlmostPSpace_of_not_countable`, `TopologicalSpace.exists_compact_t2_isAlmostPSpace_not_isPSpace`, `Real.not_isAlmostPSpace`.
- `ContinuousMap.isAlmostPSpace_tfae`: Azarpanah--Karamzadeh--Aliabad three-way theorem.
- `ContinuousMap.IsIntermediateRing.isAlmostPSpace_iff_forall_fixedMaximalIdeal_isZZeroIdeal`, `ContinuousMap.IsIntermediateRing.exists_isMaximal_not_isZZeroIdeal_of_ne_top`, `ContinuousMap.IsIntermediateRing.eq_top_iff_forall_isMaximal_isZZeroIdeal`, `ContinuousMap.IsIntermediateRing.eq_top_iff_forall_isZIdeal_isZZeroIdeal`: Bag--Acharyya--Mandal theorems for intermediate rings.
- `TopologicalSpace.IsMiddlePSpace`, `TopologicalSpace.isMiddlePSpace_iff`, `TopologicalSpace.IsMiddlePSpace.of_isAlmostPSpace`, `TopologicalSpace.isMiddlePSpace_iff_forall_mul_eq_zero`, `TopologicalSpace.isMiddlePSpace_iff_forall_zeroSet_compl_disjoint_open`, `Homeomorph.isMiddlePSpace_iff`, `TopologicalSpace.isMiddlePSpace_fin_two`, `Real.not_isMiddlePSpace`.

**Literature-linked results**

- *theorem, close match* — Zero-set and z°-ideal characterizations of completely regular almost-P-spaces and compact Hausdorff almost-P-space witnesses that are not P-spaces. (6 declarations; Levy 1977; Gillman & Jerison 1960)

**Sources**: [Gillman & Jerison 1960](https://doi.org/10.1007/978-1-4615-7819-2), *Rings of Continuous Functions*; Engelking 1989, *General Topology*; [Levy 1977](https://doi.org/10.4153/cjm-1977-030-7), *Almost-P-Spaces*


### Basically Disconnected Spaces, Stone $\sigma$-Completeness, and Dedekind $\sigma$-Completeness

`PaperLib.Topology.Separation.BasicallyDisconnected` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Separation/BasicallyDisconnected.lean) · 25 public theorems · 6 definitions · 858 lines

Flags: 2 formalization caveats

This module develops basically disconnected topological spaces (`TopologicalSpace.IsBasicallyDisconnected`), their separation properties, their Stone duality with $\sigma$-complete Boolean algebras, clopen gluing lemmas, and the Nakano Dedekind $\sigma$-completeness theorem for $C(X, \mathbb{R})$:

1. **Basically disconnected spaces and separation hierarchy**: `TopologicalSpace.IsBasicallyDisconnected` (openness of closures of cozero sets), continuous-map characterization, clopenness of cozero closures, closure disjointness of disjoint cozero and open sets, implications from `ExtremallyDisconnected` and `TopologicalSpace.IsPSpace`, homeomorphism invariance, and zero-dimensionality and total separation in the completely regular / Tychonoff regimes, plus infinitude of `TopologicalSpace.Clopens X` for infinite $T_0$ zero-dimensional spaces.
2. **Boolean $\sigma$-completeness and Stone duality**: $\sigma$-completeness of `TopologicalSpace.Clopens X` on basically disconnected spaces (`TopologicalSpace.IsBasicallyDisconnected.isSigmaComplete_clopens`) and the converse Stone-spectrum theorem (`StoneSpectrum.isBasicallyDisconnected_of_isSigmaComplete`).
3. **Clopen gluing and Dedekind $\sigma$-completeness of $C(X, \mathbb{R})$**: finite and vanishing-at-infinity countable clopen gluing (`ContinuousMap.gluingFinset`, `ContinuousMap.gluingTendstoZero`), existence of least upper bounds for uniformly bounded sequences in $C(X, \mathbb{R})$ via upper semicontinuous regularization (`ContinuousMap.exists_isLUB_of_bddAbove_range`), compact-space Dedekind $\sigma$-completeness (`ContinuousMap.exists_isLUB_of_bddAbove_range_of_compactSpace`, `ContinuousMap.exists_isGLB_of_bddBelow_range_of_compactSpace`), and bounded countable clopen gluing (`ContinuousMap.gluing_of_isBasicallyDisconnected`).
4. **Positive and negative witnesses**: discrete spaces (`TopologicalSpace.isBasicallyDisconnected_of_discrete`), Stone--Čech compactifications of discrete spaces (`StoneCech.instExtremallyDisconnectedOfDiscrete`, `StoneCech.isBasicallyDisconnected_of_discrete`, `StoneCech.not_isPSpace_nat`), the one-point Lindelöfication (`TopologicalSpace.not_extremallyDisconnected_onePointLindelof_real`), and the unit interval (`TopologicalSpace.not_isBasicallyDisconnected_Icc_zero_one`).

**Main declarations**

- `TopologicalSpace.IsBasicallyDisconnected`, `TopologicalSpace.isBasicallyDisconnected_iff`, `TopologicalSpace.isBasicallyDisconnected_iff_forall_continuousMap`, `TopologicalSpace.IsBasicallyDisconnected.isClopen_closure_of_mem_cozeroSets`, `TopologicalSpace.IsBasicallyDisconnected.disjoint_closure_of_mem_cozeroSets`, `ExtremallyDisconnected.toIsBasicallyDisconnected`, `TopologicalSpace.IsPSpace.toIsBasicallyDisconnected`, `Homeomorph.isBasicallyDisconnected_iff`: basic disconnectedness and invariance.
- `TopologicalSpace.IsBasicallyDisconnected.zeroDimensionalSpace`, `TopologicalSpace.IsBasicallyDisconnected.totallySeparatedSpace`, `TopologicalSpace.Clopens.infinite_of_zeroDimensionalSpace`: zero-dimensionality, total separation, and infinitude of clopen algebras.
- `TopologicalSpace.IsBasicallyDisconnected.isSigmaComplete_clopens`, `StoneSpectrum.isBasicallyDisconnected_of_isSigmaComplete`, `StoneSpectrum.isBasicallyDisconnected_iff_isSigmaComplete`: $\sigma$-completeness of clopens and Stone duality.
- `ContinuousMap.gluingFinset`, `ContinuousMap.gluingFinset_empty`, `ContinuousMap.gluingFinset_apply_of_mem`, `ContinuousMap.gluingFinset_apply_of_notMem`, `ContinuousMap.gluingTendstoZero`, `ContinuousMap.gluingTendstoZero_apply_of_mem`, `ContinuousMap.gluingTendstoZero_apply_of_notMem`: finite and vanishing-at-infinity clopen gluing.
- `ContinuousMap.exists_isLUB_of_bddAbove_range`, `ContinuousMap.exists_isLUB_of_bddAbove_range_of_compactSpace`, `ContinuousMap.exists_isGLB_of_bddBelow_range_of_compactSpace`, `ContinuousMap.gluing_of_isBasicallyDisconnected`: Dedekind $\sigma$-completeness of $C(X, \mathbb{R})$ and bounded countable clopen gluing.
- `TopologicalSpace.isBasicallyDisconnected_of_discrete`, `StoneCech.instExtremallyDisconnectedOfDiscrete`, `StoneCech.isBasicallyDisconnected_of_discrete`, `StoneCech.not_isPSpace_nat`, `TopologicalSpace.not_extremallyDisconnected_onePointLindelof_real`, `TopologicalSpace.not_isBasicallyDisconnected_Icc_zero_one`: positive, separation, and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Stone duality equivalence between basic disconnectedness and σ-completeness of clopen algebras, together with Nakano's Dedekind σ-completeness theorem for C(X, ℝ). (6 declarations; Gillman & Jerison 1960; Stone 1937)

**Sources**: [Gillman & Jerison 1960](https://doi.org/10.1007/978-1-4615-7819-2), *Rings of Continuous Functions*; Engelking 1989, *General Topology*; [Stone 1937](https://doi.org/10.1090/s0002-9947-1937-1501905-7), *Applications of the theory of Boolean rings to general topology*


### $G_\delta$-Closed Spaces, Collectionwise Normality, and the Bing–Hanner Modification

`PaperLib.Topology.Separation.BingHanner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Separation/BingHanner.lean) · 53 public theorems · 8 definitions · 994 lines

$G_\delta$-closed spaces (`GDeltaClosedSpace`, Engelking's "perfect spaces"), collectionwise and hereditarily collectionwise normal spaces (`CollectionwiseNormalSpace`, `HereditarilyCollectionwiseNormalSpace`), and the Bing–Hanner discrete modification (`TopologicalSpace.bingHannerTopology`, `BingHanner`) isolating all points outside $A \subseteq X$:

1. **$G_\delta$-closed spaces**: open-$F_\sigma$ characterization (`PaperLib.Descriptive.IsBoldfaceSigma0`), `PerfectlyNormalSpace ↔ NormalSpace ∧ GDeltaClosedSpace`, and subspace/inducing permanence.
2. **Collectionwise normality**: discrete closed separation reusing `TopologicalSpace.IsDiscreteFamily`, implications to `NormalSpace` and `CompletelyNormalSpace`, and closed-embedding, embedding, subspace, and homeomorphism permanence.
3. **Bing–Hanner discrete modification**: `TopologicalSpace.bingHannerTopology A` and `BingHanner X A`, neighborhood openness criterion, separation inheritance, core homeomorphism on $A$, discrete open complement $X \setminus A$, and subspace compatibility.
4. **Pseudometric, metric, and descriptive properties**: hereditary collectionwise normality and paracompactness over `[PseudoMetricSpace X]`, total normality and covering-dimension `max` formulas over `[MetricSpace X]`, characterizations of `GDeltaClosedSpace`, `LindelofSpace`, and `SigmaCompactSpace` on `BingHanner X A`, and the Michael line `BingHanner ℝ (Set.range ((↑) : ℚ → ℝ))`.

**Main declarations**

- `GDeltaClosedSpace`, `gDeltaClosedSpace_iff`, `gDeltaClosedSpace_iff_forall_isOpen_fsigma`, `PerfectlyNormalSpace.toGDeltaClosedSpace`, `perfectlyNormalSpace_iff_normalSpace_and_gDeltaClosedSpace`, `Topology.IsInducing.gDeltaClosedSpace`, `Subtype.instGDeltaClosedSpace`, `Homeomorph.gDeltaClosedSpace_iff`.
- `CollectionwiseNormalSpace`, `collectionwiseNormalSpace_iff`, `CollectionwiseNormalSpace.exists_pairwiseDisjoint_isOpen`, `CollectionwiseNormalSpace.toNormalSpace`, `HereditarilyCollectionwiseNormalSpace`, `hereditarilyCollectionwiseNormalSpace_iff`, `HereditarilyCollectionwiseNormalSpace.toCollectionwiseNormalSpace`, `HereditarilyCollectionwiseNormalSpace.toCompletelyNormalSpace`, `Subtype.instCollectionwiseNormalSpace`, `Subtype.instHereditarilyCollectionwiseNormalSpace`, `Homeomorph.collectionwiseNormalSpace_iff`, `Homeomorph.hereditarilyCollectionwiseNormalSpace_iff`.
- `TopologicalSpace.bingHannerTopology`, `isOpen_bingHannerTopology_iff`, `isOpen_bingHannerTopology_iff_nhds`, `BingHanner`, `instTopologicalSpaceBingHanner`, `continuous_val_bingHanner`, `isClosed_preimage_bingHanner`, `isOpen_compl_bingHanner`, `isDiscrete_compl_bingHanner`, `bingHannerCoreHomeomorph`, `bingHannerSubspaceHomeomorph`.
- `instCollectionwiseNormalSpaceBingHanner`, `instHereditarilyCollectionwiseNormalSpaceBingHanner`, `instParacompactSpaceBingHanner`, `instTotallyNormalSpaceBingHanner`, `coveringDim_bingHanner`, `coveringDim_bingHanner_eq_max_zero`, `coveringDim_bingHanner_of_nonempty`, `gDeltaClosedSpace_bingHanner_iff`, `lindelofSpace_bingHanner_iff`, `sigmaCompactSpace_bingHanner_iff`.
- `hereditarilyCollectionwiseNormalSpace_michaelLine`, `paracompactSpace_michaelLine`, `totallyNormalSpace_michaelLine`, `not_gDeltaClosedSpace_michaelLine`, `not_lindelofSpace_michaelLine`, `not_sigmaCompactSpace_michaelLine`.

**Literature-linked results**

- *theorem, exact match* — Vedenissoff's characterization of perfectly normal spaces, covering dimension and paracompactness/collectionwise normality of Bing-Hanner modifications, and Michael's (1963) properties of the Michael line. (6 declarations; Bing 1951; Michael 1963; Engelking 1989)

**Sources**: Engelking 1989, *General Topology*; [Steen & Seebach 1978](https://doi.org/10.1007/978-1-4612-6290-9), *Counterexamples in Topology*; [Bing 1951](https://doi.org/10.4153/cjm-1951-022-3), *Metrization of Topological Spaces*; [Michael 1963](https://doi.org/10.1090/s0002-9904-1963-10931-3), *The product of a normal space and a metric space need not be normal*


### Concentric Topological Spaces

`PaperLib.Topology.Separation.Concentric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Separation/Concentric.lean) · 22 public theorems · 1 definitions · 494 lines

This module introduces concentric topological spaces (`TopologicalSpace.IsConcentricSpace`)—$T_1$ spaces in which every point admits a neighborhood basis of regular open sets linearly ordered by closure inclusion—establishes their separation hierarchy (`RegularSpace`, `T3Space`, `IsSemiregularSpace`, `IsSemiregularT1Space`), open-basis characterization, and permanence under open embeddings, topological embeddings, homeomorphisms, and disjoint unions, proves that every metric space (in particular $\mathbb{R}$ and `EuclideanSpace ℝ (Fin n)`) is concentric and that nonempty open balls in real normed spaces are regular open, and shows via the Cantor cube $\mathbb{R} \to \mathrm{Bool}$ that even compact Hausdorff ($T_3$) spaces need not be concentric.

**Main declarations**

- `TopologicalSpace.IsConcentricSpace`, `TopologicalSpace.IsConcentricSpace.t1Space`, `TopologicalSpace.isConcentricSpace_iff`, `TopologicalSpace.isConcentricSpace_def`: mixin class for concentric topological spaces and its unfolding characterizations.
- `TopologicalSpace.isConcentricSpace_iff_open_basis`, `TopologicalSpace.IsConcentricSpace.exists_isRegularOpen_closure_subset`: open concentric neighborhood basis characterization and regular open closure refinement.
- `TopologicalSpace.IsConcentricSpace.regularSpace`, `TopologicalSpace.IsConcentricSpace.t3Space`, `TopologicalSpace.IsConcentricSpace.isSemiregularT1Space`, `TopologicalSpace.IsConcentricSpace.isSemiregularSpace`: implications from concentricity to regularity, $T_3$, $T_{\frac{1}{2} 3}$, and semiregularity.
- `Topology.IsOpenEmbedding.isConcentricSpace`, `Topology.IsEmbedding.isConcentricSpace`, `Homeomorph.isConcentricSpace_iff`, `TopologicalSpace.isConcentricSpace_sigma`: permanence under open embeddings, arbitrary topological embeddings, homeomorphisms, and indexed disjoint unions.
- `TopologicalSpace.isConcentricSpace_of_metricSpace`, `TopologicalSpace.isRegularOpen_ball`, `TopologicalSpace.isConcentricSpace_real`, `TopologicalSpace.isConcentricSpace_euclideanSpace`, `TopologicalSpace.isConcentricSpace_of_discreteTopology`: concentricity of metric, Euclidean, and discrete spaces and regular openness of norm balls.
- `TopologicalSpace.not_isConcentricSpace_fun_real_bool`, `TopologicalSpace.exists_t3Space_not_isConcentricSpace`, `TopologicalSpace.not_isConcentricSpace_cofiniteTopology_nat`, `TopologicalSpace.not_isConcentricSpace_withTopology_top_nat`, `TopologicalSpace.not_isConcentricSpace_prop`: Cantor-cube ($T_3$), cofinite ($T_1$), indiscrete (regular), and Sierpiński ($T_0$) obstructions.

**Literature-linked results**

- *theorem, close match* — Implications from concentricity to T_3 regularity, concentricity of metric spaces via regular open balls in normed spaces, and failure of concentricity on the uncountable Cantor cube ℝ → Bool. (5 declarations; Engelking 1989)

**Sources**: Engelking 1989, *General Topology*; Munkres 2000, *Topology*


### Difference Sets and the $D_0$, $D_1$, $D_2$ Separation Axioms

`PaperLib.Topology.Separation.DifferenceSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Separation/DifferenceSet.lean) · 39 public theorems · 6 definitions · 606 lines

This module develops J. Tong's classical theory of topological difference sets ($D$-sets) and the associated separation axioms $D_0$, $D_1$, and $D_2$ situated between Kolmogorov ($T_0$) and Fréchet ($T_1$) separation (*Ann. Soc. Sci. Bruxelles* **96** (1982), 85–90):

1. **Difference sets (`TopologicalSpace.IsDSet`)**: subsets of the form $D = U \setminus V$ with $U, V \subseteq X$ open and $U \neq X$, properness ($D \neq X$), stability under proper open sets, open differences, open intersections, binary intersections, surjective continuous preimages, and homeomorphism preimages.
2. **Difference-set separation hierarchy (`IsD0Space`, `IsD1Space`, `IsD2Space`)**: unidirectional instances $T_1 \Rightarrow D_2 \Rightarrow D_1 \Rightarrow D_0$, equivalence $D_0 \iff T_0$, characterization of $D_1$-spaces among $T_0$-spaces via absence of points whose sole open neighborhood is $X$, and Tong's equivalence $D_1 \iff D_2$.
3. **Continuous bijection pullback and strict hierarchy witnesses**: pullback of $D_0$, $D_1$, and $D_2$ separation along continuous bijections, homeomorphism invariance, the Sierpiński space on $\mathrm{Bool}$ witnessing $T_0 \not\Rightarrow D_1$, and Tong's three-point space on $\mathrm{Fin}\,3$ witnessing $D_2 \not\Rightarrow T_1$.

**Main declarations**

- `TopologicalSpace.IsDSet`, `TopologicalSpace.isDSet_def`, `TopologicalSpace.isDSet_iff`: difference sets $D = U \setminus V$ ($U, V$ open, $U \neq X$) and their lattice/preimage API.
- `TopologicalSpace.IsD0Space`, `TopologicalSpace.IsD1Space`, `TopologicalSpace.IsD2Space`: Tong's $D_0$, $D_1$, and $D_2$ separation axiom classes.
- `TopologicalSpace.instIsD2SpaceOfT1Space`, `TopologicalSpace.instIsD1SpaceOfIsD2Space`, `TopologicalSpace.instIsD0SpaceOfIsD1Space`: unidirectional separation hierarchy instances.
- `TopologicalSpace.isD0Space_iff_t0Space`, `TopologicalSpace.IsD1Space.t0Space`, `TopologicalSpace.isD1Space_iff_t0Space_and_exists_isOpen_ne_univ`, `TopologicalSpace.isD1Space_iff_t0Space_of_nontrivial`, `TopologicalSpace.isD1Space_iff_isD2Space`: equivalence $D_0 \iff T_0$, proper-neighborhood characterization of $D_1$, and Tong's theorem $D_1 \iff D_2$.
- `TopologicalSpace.IsD1Space.of_bijective_continuous`, `TopologicalSpace.IsD2Space.of_bijective_continuous`, `TopologicalSpace.isD1Space_iff_of_homeomorph`, `TopologicalSpace.isD2Space_iff_of_homeomorph`: pullback along continuous bijections and homeomorphism invariance.
- `TopologicalSpace.sierpinskiBoolTopology`, `TopologicalSpace.tongThreeTopology`, `TopologicalSpace.exists_t0Space_not_isD1Space`, `TopologicalSpace.exists_isD1Space_not_t1Space`: finite witnesses for strictness of $T_0 \Leftarrow D_1 \Leftarrow T_1$.

**Literature-linked results**

- *theorem, close match* — Equivalences D_0 ↔ T_0 and D_1 ↔ D_2 together with strict separation witnesses between T_0, D_1, and T_1. (5 declarations; Tong 1986; Aull & Thron 1962)

**Sources**: Engelking 1989, *General Topology*; [Steen & Seebach 1978](https://doi.org/10.1007/978-1-4612-6290-9), *Counterexamples in Topology*; [Tong 1986](https://doi.org/10.1007/bf01949045), *A decomposition of continuity*; [Tong 1989](https://doi.org/10.1007/bf01950708), *On decomposition of continuity in topological spaces*; [Aull & Thron 1962](https://doi.org/10.1016/s1385-7258(62)50003-6), *Separation Axioms Between T0 and T1*


### Equivariant Kuratowski Separation, Invariant Urysohn Functions, and Maximal Orbit Types

`PaperLib.Topology.Separation.EquivariantKuratowski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Separation/EquivariantKuratowski.lean) · 41 public theorems · 5 definitions · 881 lines

Flags: 1 formalization caveat

This module develops invariant subsets and invariant maps under scalar actions, invariance of Boolean and topological operations under group actions, the equivariant Whyburn--Kuratowski clopen separation and compact partition theorems, open bounded $G$-invariant separating neighborhoods in isometric pseudo-metric and metric $G$-spaces, the explicit distance-ratio invariant Urysohn cutoff function, and orbit types under subgroup conjugation with exact isotropy preservation at maximal orbit types in a subset.

**Main declarations**

- `MulAction.IsInvariantSet.smul_set_eq`, `MulAction.isInvariantSet_iff_smul_set_eq`: pointwise set-translation characterization $g \cdot K = K$ of `PaperLib.MulAction.IsInvariantSet` (extending `PaperLib.Topology.Constructions.Quotient.GeometricQuotient`).
- `TopologicalSpace.exists_clopen_disjoint_connectedComponentIn`, `TopologicalSpace.exists_invariant_compact_partition_disjoint_connectedComponentIn`, `TopologicalSpace.exists_invariant_compact_partition_of_no_connecting_component`: Kuratowski clopen separation of connected components in compact Hausdorff spaces and equivariant compact partitions under compact topological group actions.
- `Metric.equivariant_kuratowski_separation`, `Metric.equivariant_kuratowski_lemma`, `Metric.exists_disjoint_invariant_open_of_isClosed`, `Metric.equivariant_kuratowski_two_set_lemma`: single-component and two-set equivariant Kuratowski neighborhood separation theorems in isometric pseudo-metric and metric $G$-spaces.
- `Metric.invariantUrysohn`, `Metric.invariantUrysohn_eq_one_of_mem`, `Metric.invariantUrysohn_eq_zero_of_mem`, `Metric.invariantUrysohn_mem_Icc`, `Metric.continuous_invariantUrysohn`, `Metric.isInvariantMap_invariantUrysohn`: piecewise infimal-distance-ratio Urysohn function taking values in $[0, 1]$, continuous and separating on disjoint closed sets, and $G$-invariant on isometric $G$-spaces, together with positive and negative reflection witnesses on $\mathbb{R}$ under $\mathbb{Z}^\times$.
- `MulAction.OrbitType`, `MulAction.OrbitType.mk`, `MulAction.orbitTypesInSet`, `MulAction.maximalOrbitTypesInSet`, `MulAction.stabilizer_eq_of_mem_maximalOrbitTypesInSet`: conjugacy classes of subgroups ordered by subconjugacy, maximal orbit types occurring in a subset, positive and negative reflection witnesses on $\mathbb{R}$ under $\mathbb{Z}^\times$, and exact stabilizer equality $G_x = H$ at points of $S \cap X^H$ when $(H)$ is maximal in $S$.

**Literature-linked results**

- *theorem, close match* — Equivariant Whyburn-Kuratowski clopen/invariant neighborhood separation for compact group actions, continuity and G-invariance of the distance-ratio Urysohn function, and exact isotropy preservation at maximal orbit types. (6 declarations; Bredon 1972; tom Dieck 1987; Engelking 1989)

**Sources**: [Bredon 1972](https://doi.org/10.1016/s0079-8169(08)x6007-6), *Introduction to Compact Transformation Groups*; [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; Engelking 1989, *General Topology*


### Finite $T_0$ Approximations of Compact Hausdorff Spaces

`PaperLib.Topology.Separation.FiniteApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Separation/FiniteApproximation.lean) · 72 public theorems · 16 definitions · 1,115 lines

This module formalizes the Kopperman--Wilson (1997) and Kopperman--Tkachuk--Wilson (2003, *Quaest. Math.* 26, 355--370) finite-$T_0$ inverse-limit approximation of compact Hausdorff topological spaces. Every topological space $X$ maps canonically to the directed inverse system of Kolmogorov ($T_0$) quotients $X / {\sim_S}$ of finite sub-topologies $X_S$ generated by finite subcollections $S \subseteq \mathcal{O}(X)$ of open subsets of $X$. When $X$ is compact Hausdorff, the directed inverse limit $L(X) = \varprojlim_S X / {\sim_S}$ is a compact $T_0$ space equipped with a canonical continuous retraction $r_X \colon L(X) \to X$ splitting the canonical section $s_X \colon X \to L(X)$ such that every thread $\xi \in L(X)$ specializes to $s_X(r_X(\xi))$, exhibiting $X$ as the universal Hausdorff (and $T_1$) reflection of $L(X)$, while $L(X)$ itself fails to be $T_1$ or Hausdorff whenever $X$ is non-discrete (in particular for $X = [0, 1]$).

**Main definitions**

- `TopologicalSpace.WithFinsetOpens`, `TopologicalSpace.WithFinsetOpens.equiv`, `TopologicalSpace.WithFinsetOpens.instTopologicalSpace`: type wrapper equipping $X$ with the sub-topology generated by a finite family $S \subseteq \mathcal{O}(X)$ of open sets.
- `TopologicalSpace.FiniteOpenApprox`, `TopologicalSpace.FiniteOpenApprox.mk`, `TopologicalSpace.FiniteOpenApprox.profile`, `TopologicalSpace.FiniteOpenApprox.evalMem`, `TopologicalSpace.FiniteOpenApprox.bond`: finite $T_0$ Kolmogorov quotients $X / {\sim_S}$, profile injection into $S \to \mathrm{Prop}$, open evaluation predicates, and functorial bonding maps.
- `TopologicalSpace.FiniteOpenApproxLimit`, `TopologicalSpace.FiniteOpenApproxLimit.proj`, `TopologicalSpace.FiniteOpenApproxLimit.sectionMap`, `TopologicalSpace.FiniteOpenApproxLimit.ofUltrafilter`, `TopologicalSpace.FiniteOpenApproxLimit.retract`, `TopologicalSpace.FiniteOpenApproxLimit.quotientKerRetractHomeomorph`, `TopologicalSpace.FiniteOpenApproxLimit.homeomorphOfDiscrete`, `TopologicalSpace.FiniteOpenApproxLimit.homeomorphBool`: the directed inverse limit $L(X) = \varprojlim_S X / {\sim_S}$, coordinate projections, canonical section $s_X \colon X \to L(X)$, ultrafilter-induced coherent threads, compact-Hausdorff retraction $r_X \colon L(X) \to X$, fibre-quotient homeomorphism, and discrete homeomorphisms.

**Main results**

- `TopologicalSpace.WithFinsetOpens.continuous_ofVal`, `TopologicalSpace.WithFinsetOpens.continuous_castLe`, `TopologicalSpace.WithFinsetOpens.exists_finset_subset_of_isOpen`, `TopologicalSpace.WithFinsetOpens.specializes_iff`, `TopologicalSpace.WithFinsetOpens.inseparable_iff`: continuity of identity transitions, finite-intersection neighborhood bases, and open-membership characterizations of specialization and topological inseparability in $X_S$.
- `TopologicalSpace.FiniteOpenApprox.instFinite`, `TopologicalSpace.FiniteOpenApprox.instCompactSpace`, `TopologicalSpace.FiniteOpenApprox.isOpen_setOf_evalMem`, `TopologicalSpace.FiniteOpenApprox.continuous_bond`, `TopologicalSpace.FiniteOpenApprox.bond_refl`, `TopologicalSpace.FiniteOpenApprox.bond_comp`, `TopologicalSpace.FiniteOpenApprox.evalMem_bond`: finiteness and compactness of $X / {\sim_S}$, openness of evaluation loci, and continuity, surjectivity, and functoriality of bonding maps.
- `TopologicalSpace.FiniteOpenApproxLimit.instT0Space`, `TopologicalSpace.FiniteOpenApproxLimit.isInducing_sectionMap`, `TopologicalSpace.FiniteOpenApproxLimit.isEmbedding_sectionMap_iff_t0Space`, `TopologicalSpace.FiniteOpenApproxLimit.evalMem_ofUltrafilter`, `TopologicalSpace.FiniteOpenApproxLimit.ofUltrafilter_pure`: $T_0$ separation of $L(X)$, inducing and embedding properties of $s_X$, and ultrafilter thread characterizations.
- `TopologicalSpace.FiniteOpenApproxLimit.existsUnique_limitPt`, `TopologicalSpace.FiniteOpenApproxLimit.retract_sectionMap`, `TopologicalSpace.FiniteOpenApproxLimit.surjective_retract`, `TopologicalSpace.FiniteOpenApproxLimit.isQuotientMap_retract`, `TopologicalSpace.FiniteOpenApproxLimit.retract_ofUltrafilter_of_le_nhds`: unique limit-point theorem and continuous quotient retraction $r_X \colon L(X) \to X$ for compact Hausdorff spaces $X$.
- `TopologicalSpace.FiniteOpenApproxLimit.specializes_sectionMap_retract`, `TopologicalSpace.FiniteOpenApproxLimit.instCompactSpace`, `TopologicalSpace.FiniteOpenApproxLimit.apply_eq_apply_sectionMap_retract`, `TopologicalSpace.FiniteOpenApproxLimit.existsUnique_continuous_comp_retract`, `TopologicalSpace.FiniteOpenApproxLimit.retract_ker_iff`: Kopperman--Tkachuk--Wilson specialization $\xi \rightsquigarrow s_X(r_X(\xi))$, compactness of $L(X)$, and universal factorization of continuous maps into $T_1$ and Hausdorff spaces through $r_X$.
- `TopologicalSpace.FiniteOpenApproxLimit.t1Space_iff_discreteTopology`, `TopologicalSpace.FiniteOpenApproxLimit.t2Space_iff_discreteTopology`, `TopologicalSpace.FiniteOpenApproxLimit.t2Space_iff_finite`, `TopologicalSpace.not_t1Space_finiteOpenApproxLimit_unitInterval`, `TopologicalSpace.not_t2Space_finiteOpenApproxLimit_unitInterval`: exact equivalence between $T_1$/$T_2$ separation of $L(X)$ and discreteness (finiteness) of compact Hausdorff $X$, and non-$T_1$ / non-Hausdorff sharpness witness on `unitInterval`.

**Literature-linked results**

- *theorem, close match* — Compactness of L(X), quotient retraction r_X : L(X) → X exhibiting compact Hausdorff X as the universal Hausdorff/T_1 reflection of L(X), and characterization of when L(X) is T_2. (6 declarations; Kopperman & Wilson 2003; Engelking 1989)

**Sources**: Engelking 1989, *General Topology*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Kopperman & Wilson 2003](https://doi.org/10.1016/s0166-8641(03)00181-0), *On the role of finite, hereditarily normal spaces and maps in the genesis of compact Hausdorff spaces*


### Universal Hausdorff Reflection and Maximal Hausdorff Quotient

`PaperLib.Topology.Separation.HausdorffQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Separation/HausdorffQuotient.lean) · 44 public theorems · 16 definitions · 805 lines

This module constructs the universal Hausdorff reflection (`PaperLib.TopologicalSpace.HausdorffQuotient`) of an arbitrary topological space $X : \mathrm{Type}\ u$ without bumping the universe level, establishes its unconditional Hausdorff ($T_2$) separation and quotient-map property, proves its universal property for continuous maps into any Hausdorff space $Z : \mathrm{Type}\ v$ in an arbitrary universe, develops functoriality, homeomorphism invariance, and topological permanence, and verifies canonical benchmarks on `LineWithTwoOrigins` and indiscrete spaces, all under standard Lean axioms.

**Main definitions**

- `PaperLib.TopologicalSpace.HausdorffQuotientIndex`, `PaperLib.TopologicalSpace.HausdorffQuotientIndex.setoid`, `PaperLib.TopologicalSpace.HausdorffQuotientIndex.topology`, `PaperLib.TopologicalSpace.HausdorffQuotientIndex.ofContinuousMap`: small indexing in $\mathrm{Type}\ u$ of Hausdorff quotients `(setoid, topology)` of $X$ and factoring of any continuous map $f : C(X, Z)$ ($Z : \mathrm{Type}\ v$ Hausdorff) through `Quotient (Setoid.ker f)`.
- `PaperLib.TopologicalSpace.hausdorffInseparableSetoid`: the Hausdorff inseparability equivalence relation on $X$.
- `PaperLib.TopologicalSpace.HausdorffQuotient`, `PaperLib.TopologicalSpace.hausdorffQuotientEval`, `PaperLib.TopologicalSpace.instTopologicalSpaceHausdorffQuotient`, `PaperLib.TopologicalSpace.hausdorffQuotientMk`, `PaperLib.TopologicalSpace.hausdorffQuotientEquivT2Quotient`: the universal Hausdorff reflection $X_{\mathrm{H}}$ with the initial topology induced by the canonical evaluation into the product of all small Hausdorff quotients, and its homeomorphism with Mathlib's `T2Quotient X`.
- `PaperLib.TopologicalSpace.hausdorffQuotientLift`, `PaperLib.TopologicalSpace.hausdorffQuotientContinuousMapEquiv`, `PaperLib.TopologicalSpace.hausdorffQuotientMap`, `PaperLib.TopologicalSpace.hausdorffQuotientHomeomorph`, `PaperLib.Homeomorph.hausdorffQuotientCongr`: universal lift, functoriality, homeomorphism transport, and canonical homeomorphism $X \simeq_t X_{\mathrm{H}}$ when $X$ is Hausdorff.
- `PaperLib.TopologicalSpace.lineWithTwoOriginsHausdorffQuotientHomeomorph`: explicit homeomorphism $L_{\mathrm{H}} \simeq_t \mathbb{R}$ for the line with two origins.
- `PaperLib.TopologicalSpace.homeoQuotientOfLift`: compact-to-Hausdorff quotient homeomorphism `Quotient s ≃ₜ Y` induced by a continuous surjection `f : X → Y` whose fibers equal the equivalence classes of `s`.

**Main results**

- `PaperLib.TopologicalSpace.eq_of_hausdorffInseparableSetoid`, `PaperLib.TopologicalSpace.instT2SpaceHausdorffQuotient`, `PaperLib.TopologicalSpace.hausdorffQuotientMk_surjective`, `PaperLib.TopologicalSpace.isQuotientMap_hausdorffQuotientMk`, `PaperLib.TopologicalSpace.hausdorffQuotientMk_eq_iff`: unconditional $T_2$ separation, quotient-map property of `hausdorffQuotientMk`, and characterization of identified points.
- `PaperLib.TopologicalSpace.hausdorffQuotient_ext`, `PaperLib.TopologicalSpace.existsUnique_continuousMap_comp_hausdorffQuotientMk`, `PaperLib.TopologicalSpace.hausdorffQuotientMap_id`, `PaperLib.TopologicalSpace.hausdorffQuotientMap_comp`: universal property for continuous maps into any Hausdorff space in any universe, epimorphism property, and functorial identities.
- `PaperLib.TopologicalSpace.instNonemptyHausdorffQuotient`, `PaperLib.TopologicalSpace.instCompactSpaceHausdorffQuotient`, `PaperLib.TopologicalSpace.instPreconnectedSpaceHausdorffQuotient`, `PaperLib.TopologicalSpace.instConnectedSpaceHausdorffQuotient`: preservation of topological properties under `HausdorffQuotient`.
- `PaperLib.TopologicalSpace.lineWithTwoOrigins_hausdorffQuotientMk_origins`, `PaperLib.TopologicalSpace.subsingleton_hausdorffQuotient_top`: collapse of the two origins of `LineWithTwoOrigins` and subsingleton collapse on indiscrete spaces.
- `PaperLib.TopologicalSpace.homeoQuotientOfLift_mk`: evaluation of the compact-to-Hausdorff quotient homeomorphism on `Quotient.mk s x`.

**Literature-linked results**

- *theorem, exact match* — Universal factorization property of the Hausdorff quotient for maps into arbitrary Hausdorff spaces, quotient-map property of the canonical projection, identification of the two origins on the line with two origins, and compact-to-Hausdorff quotient homeomorphism evaluation. (5 declarations; Bourbaki 1966; Sharpe, Beattie & Marsden 1966)

**Sources**: [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; Engelking 1989, *General Topology*; [Sharpe, Beattie & Marsden 1966](https://doi.org/10.4153/cmb-1966-027-3), *A Universal Factorization Theorem in Topology*


### Separation Reflections and the Hausdorff Quotient

`PaperLib.Topology.Separation.HausdorffReflection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Separation/HausdorffReflection.lean) · 88 public theorems · 26 definitions · 1,161 lines

This module develops general topological separation reflections following Morita and Nagata (*Topics in General Topology*, North-Holland, 1989) and constructs the Hausdorff reflection $X_H = X / R_3$ of an arbitrary topological space $X$ via the three-stage relation hierarchy $R_1 \subseteq R_2 \subseteq R_3$ of Sharpe, Beattie, and Marsden (*Canad. Math. Bull.* **9** (1966), 201–207), culminating in the categorical reflector and adjunction exhibiting Hausdorff spaces as a reflective full subcategory of `TopCat`.

**Main declarations**

- `TopologicalSpace.IsTopologicalReflection`, `TopologicalSpace.IsSurjectiveTopologicalReflection`, `TopologicalSpace.isSurjectiveTopologicalReflection_of_surjective`, `TopologicalSpace.IsTopologicalReflection.homeomorph`, `TopologicalSpace.IsTopologicalReflection.homeomorphUnique`, `TopologicalSpace.IsTopologicalReflection.existsUnique_homeomorph_comp_eq`: general topological $P$-reflections, surjective reflections, and canonical uniqueness up to a unique commuting homeomorphism.
- `TopologicalSpace.nhdsInseparable`, `TopologicalSpace.nhdsInseparable_iff_forall_mem_nhds`, `TopologicalSpace.nhdsInseparable_iff_forall_isOpen`, `TopologicalSpace.nhdsChainSetoid`, `TopologicalSpace.nhdsChainSetoid_r_iff_exists_isChain`, `TopologicalSpace.exists_nhdsInseparable_not_trans`, `TopologicalSpace.hausdorffSetoid`, `TopologicalSpace.hausdorffSetoid_apply_eq`, `TopologicalSpace.hausdorffSetoid_iff_forall_univ`, `TopologicalSpace.nhdsInseparable.hausdorffSetoid`, `TopologicalSpace.nhdsChain_le_hausdorffSetoid`, `Specializes.hausdorffSetoid`, `TopologicalSpace.hausdorffSetoid_eq_t2Setoid`: the Sharpe–Beattie–Marsden relations $R_1, R_2, R_3$, neighborhood and finite-chain characterizations, a 3-point witness to non-transitivity of $R_1$, universe-independent descent, containment $R_1 \subseteq R_2 \subseteq R_3$, and identification with `t2Setoid`.
- `TopologicalSpace.HausdorffReflection`, `TopologicalSpace.HausdorffReflection.mk`, `TopologicalSpace.HausdorffReflection.desc`, `TopologicalSpace.HausdorffReflection.instT2Space`, `TopologicalSpace.HausdorffReflection.isSurjectiveTopologicalReflection`, `TopologicalSpace.HausdorffReflection.homeomorphOfQuotientMap`, `TopologicalSpace.HausdorffReflection.homeomorphOfUniversal`: the Hausdorff reflection $X_H = X / R_3$, universal continuous descent into arbitrary Hausdorff spaces, $T_2$ separation, topological permanence, and quotient/universal recognition homeomorphisms.
- `TopologicalSpace.HausdorffReflection.map`, `Homeomorph.hausdorffReflectionCongr`, `TopologicalSpace.HausdorffReflection.homeomorphSelf`, `TopologicalSpace.HausdorffReflection.instDiscreteTopologyOfFinite`, `TopologicalSpace.LineWithTwoOrigins.hausdorffReflectionHomeomorphReal`: functoriality, homeomorphism $X_H \simeq_t X$ for Hausdorff $X$, discrete collapse on finite spaces, and explicit identification $L_H \simeq_t \mathbb{R}$ for the line with two origins.
- `TopCat.HausCat`, `TopCat.hausdorffInclusion`, `TopCat.hausdorffReflector`, `TopCat.hausdorffAdjunction`, `TopCat.instReflectiveHausdorffInclusion`: the full subcategory of Hausdorff spaces and its left-adjoint reflector from `TopCat`.

**Literature-linked results**

- *theorem, exact match* — Strictness of R_1 ⊂ R_2, identification of the Hausdorff reflection quotient X / R_3 as a surjective topological reflection, and collapse of the doubled origin to ℝ. (5 declarations; Sharpe, Beattie & Marsden 1966; Bourbaki 1966)

**Sources**: [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; Engelking 1989, *General Topology*; [Sharpe, Beattie & Marsden 1966](https://doi.org/10.4153/cmb-1966-027-3), *A Universal Factorization Theorem in Topology*


### Homogeneous Topological Spaces and the Arkhangel'skiĭ–Motorov Symmetry Theorem

`PaperLib.Topology.Separation.HomogeneousSymmetry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Separation/HomogeneousSymmetry.lean) · 8 public theorems · 1 definitions · 229 lines

A topological space $X$ is *homogeneous* (`TopologicalSpace.IsHomogeneous`) if its autohomeomorphism group acts transitively on $X$, i.e., for every $x, y \in X$ there exists a homeomorphism $e : X \simeqₜ X$ sending $x$ to $y$. Every semitopological group (and in particular every topological group) is homogeneous via left translations.

**Main declarations**

- `TopologicalSpace.IsHomogeneous`, `TopologicalSpace.isHomogeneous_iff`: topological homogeneity of a space via its autohomeomorphism group.
- `TopologicalSpace.IsHomogeneous.of_separatelyContinuousMul`, `TopologicalSpace.IsHomogeneous.of_isTopologicalGroup`, `Homeomorph.isHomogeneous_iff`: homogeneity of semitopological and topological groups and invariance under homeomorphisms.
- `TopologicalSpace.IsHomogeneous.r0Space`: Arkhangel'skiĭ's theorem that every homogeneous space with compact singleton closures is an $R_0$ space.
- `TopologicalSpace.IsHomogeneous.r0Space_of_compactSpace`: Motorov's theorem that every homogeneous compact space is an $R_0$ space.
- `TopologicalSpace.isHomogeneous_real`, `TopologicalSpace.not_isHomogeneous_sierpinski`: nontrivial positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Homogeneity of semitopological and topological groups and the Arkhangel'skii-Motorov theorem that homogeneous spaces with compact singleton closures (in particular compact homogeneous spaces) satisfy R_0. (5 declarations; Arhangel'skii & Tkachenko 2008)

**Sources**: [Arhangel'skii & Tkachenko 2008](https://doi.org/10.2991/978-94-91216-35-0), *Topological Groups and Related Structures*; Engelking 1989, *General Topology*


### $k_1$-Hausdorff, $k_2$-Hausdorff, Anticompact, and Hyperconnected Spaces

`PaperLib.Topology.Separation.KHausdorff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Separation/KHausdorff.lean) · 37 public theorems · 6 definitions · 824 lines

This module develops compactly tested separation properties lying between Hausdorff ($T_2$) and the $\mathrm{KC}$ and $\mathrm{US}$ separation axioms:

1. **$k_1$-closed subsets and $k_1$-Hausdorff spaces (`TopologicalSpace.IsK1Closed`, `TopologicalSpace.K1HausdorffSpace`)**: subsets whose trace on every compact subset is closed, spaces whose compact subsets are Hausdorff, Lawson--Madison's diagonal characterization (`TopologicalSpace.k1HausdorffSpace_iff_isK1Closed_diagonal`), the implication `K1HausdorffSpace → KCSpace`, pullback along continuous injections and embeddings, and homeomorphism invariance (`Homeomorph.k1HausdorffSpace_iff`).
2. **Anticompact and hyperconnected spaces (`TopologicalSpace.IsAnticompactSpace`, `TopologicalSpace.IsHyperconnectedSpace`)**: spaces whose compact subsets are finite, $T_1$ anticompact sufficiency for $k_1$-Hausdorffness, equivalence between hyperconnectedness, preirreducibility, and anti-Hausdorffness, failure of $T_2$ on nontrivial hyperconnected spaces, and cocountable topology instances on `WithTopology α (cocountableTopology α)`.
3. **$k_2$-Hausdorff spaces (`TopologicalSpace.UK2HausdorffSpace`, `TopologicalSpace.K2HausdorffSpace`)**: spaces whose diagonal is $k$-closed relative to `CompHaus.{u}`, Rezk's open-image separation equivalence (`TopologicalSpace.uK2HausdorffSpace_iff_rezk`), hierarchy implications `UWeakHausdorffSpace → UK2HausdorffSpace → USSpace` and `K1HausdorffSpace → UK2HausdorffSpace`, and permanence under embeddings and homeomorphisms.
4. **Alexandroff one-point compactification separation theorems for $\mathrm{KC}$-spaces**: Wilansky's theorem (`TopologicalSpace.KCSpace.onePoint_usSpace`), Clontz's lemma (`TopologicalSpace.KCSpace.onePoint_uK2HausdorffSpace`), compactly coherent $\mathrm{KC}$ preservation (`TopologicalSpace.KCSpace.onePoint_kcSpace_of_compactlyCoherentSpace`), and Wilansky's non-Hausdorff $\mathrm{KC}$ compactification criterion (`TopologicalSpace.KCSpace.onePoint_kcSpace_and_not_t2Space`).
5. **Ordinal smallness and separating `[Nontrivial]` witnesses**: smallness of `Set.Iic (Ordinal.omega.{0} 1)` (`Ordinal.small_Iic_omega_one`) and positive/negative witnesses on `ℝ`, `WithTopology ℝ (cocountableTopology ℝ)`, `OnePoint ℚ`, `OnePoint (WithTopology ℝ (cocountableTopology ℝ))`, and `Set.Iic (Ordinal.omega.{0} 1)`.

**Main declarations**

- `TopologicalSpace.IsK1Closed`, `TopologicalSpace.isK1Closed_def`, `TopologicalSpace.isK1Closed_iff`, `IsClosed.isK1Closed`, `TopologicalSpace.IsK1Closed.preimage`, `TopologicalSpace.K1HausdorffSpace`, `TopologicalSpace.k1HausdorffSpace_iff`, `TopologicalSpace.instK1HausdorffSpaceOfT2Space`, `TopologicalSpace.k1HausdorffSpace_iff_isK1Closed_diagonal`, `TopologicalSpace.instKCSpaceOfK1HausdorffSpace`, `TopologicalSpace.K1HausdorffSpace.of_continuous_injective`, `TopologicalSpace.K1HausdorffSpace.of_isEmbedding`, `Homeomorph.k1HausdorffSpace_iff`.
- `TopologicalSpace.IsAnticompactSpace`, `TopologicalSpace.isAnticompactSpace_iff`, `TopologicalSpace.K1HausdorffSpace.of_t1Space_isAnticompactSpace`, `TopologicalSpace.IsHyperconnectedSpace`, `TopologicalSpace.isHyperconnectedSpace_iff`, `TopologicalSpace.isHyperconnectedSpace_iff_preirreducibleSpace`, `TopologicalSpace.isHyperconnectedSpace_iff_antiHausdorffSpace`, `TopologicalSpace.IsHyperconnectedSpace.not_t2Space`, `TopologicalSpace.instT1SpaceWithTopologyCocountableTopology`, `TopologicalSpace.instIsAnticompactSpaceWithTopologyCocountableTopology`, `TopologicalSpace.instK1HausdorffSpaceWithTopologyCocountableTopology`, `TopologicalSpace.instIsHyperconnectedSpaceWithTopologyCocountableTopology`, `TopologicalSpace.not_t2Space_withTopology_cocountableTopology`.
- `TopologicalSpace.UK2HausdorffSpace`, `TopologicalSpace.K2HausdorffSpace`, `TopologicalSpace.uK2HausdorffSpace_iff`, `TopologicalSpace.k2HausdorffSpace_iff`, `TopologicalSpace.uK2HausdorffSpace_iff_rezk`, `TopologicalSpace.instUK2HausdorffSpaceOfUWeakHausdorffSpace`, `TopologicalSpace.UK2HausdorffSpace.of_k1HausdorffSpace`, `TopologicalSpace.instUSSpaceOfUK2HausdorffSpace`, `TopologicalSpace.UK2HausdorffSpace.of_continuous_injective`, `TopologicalSpace.UK2HausdorffSpace.of_isEmbedding`, `Homeomorph.uK2HausdorffSpace_iff`.
- `TopologicalSpace.KCSpace.onePoint_usSpace`, `TopologicalSpace.KCSpace.onePoint_uK2HausdorffSpace`, `TopologicalSpace.KCSpace.onePoint_kcSpace_of_compactlyCoherentSpace`, `TopologicalSpace.not_t2Space_onePoint_of_not_weaklyLocallyCompactSpace`, `TopologicalSpace.KCSpace.onePoint_kcSpace_and_not_t2Space`.
- `Ordinal.small_Iic_omega_one`, `TopologicalSpace.k1HausdorffSpace_real`, `TopologicalSpace.k1HausdorffSpace_withTopology_cocountableTopology_real`, `TopologicalSpace.not_k1HausdorffSpace_onePoint_rat`, `TopologicalSpace.not_t2Space_withTopology_cocountableTopology_real`, `TopologicalSpace.exists_nontrivial_k1Hausdorff_not_t2`, `TopologicalSpace.exists_nontrivial_weakHausdorff_kc_not_k1Hausdorff`, `TopologicalSpace.exists_nontrivial_uK2Hausdorff_not_kc`, `TopologicalSpace.compact_t2_Iic_omega_one`.

**Literature-linked results**

- *theorem, close match* — Diagonal characterization of k_1-Hausdorff spaces, equivalences for anticompact and hyperconnected spaces, and strict counterexamples separating T_2, k_1-Hausdorff, weak Hausdorff, KC, and k_2-Hausdorff spaces. (6 declarations; McCord 1969; Wilansky 1967; Bankston 1979)

**Sources**: Engelking 1989, *General Topology*; [Steen & Seebach 1978](https://doi.org/10.1007/978-1-4612-6290-9), *Counterexamples in Topology*; [McCord 1969](https://doi.org/10.1090/s0002-9947-1969-0251719-4), *Classifying Spaces and Infinite Symmetric Products*; [Wilansky 1967](https://doi.org/10.1080/00029890.1967.11999950), *Between T1 and T2*; [Bankston 1979](https://doi.org/10.1215/ijm/1256048236), *The total negation of a topological property*


### The Line with $k$ Inseparable Origins

`PaperLib.Topology.Separation.LineWithOrigins` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Separation/LineWithOrigins.lean) · 64 public theorems · 22 definitions · 1,105 lines

This module defines the $k$-branch line with $k$ inseparable origins `PaperLib.TopologicalSpace.LineWithOrigins k` ($\mathscr{L}_k^\sharp = (\mathbb{R} \times \mathrm{Fin}\,k) / {\sim}$ identifying $(x, i) \sim (x, j)$ for $x \neq 0$) on top of `PaperLib.Topology.Separation.LocallyHausdorff`, and establishes its separation, manifold, connectivity, pseudometric, symmetry, and fundamental-group properties unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Quotient geometry and manifold structure**: open quotient projection `mk`, open chart embeddings `chart i : ℝ → LineWithOrigins k`, open projection `proj`, homeomorphisms for $k = 0, 1, 2$, `ChartedSpace ℝ (LineWithOrigins k)`, `SecondCountableTopology`, `LocallyCompactSpace`, `IsLocallyHausdorff`, `T1Space`, `PathConnectedSpace`, and `ConnectedSpace`.
2. **Inseparable origins vs. discrete origin subspace**: when $2 \le k$, `LineWithOrigins k` is not Hausdorff (`not_t2Space`), its relation `lineWithOriginsSetoid k` is not closed, any two origins share intersecting neighborhoods (`not_disjoint_nhds_origin`) with `origin j ∈ closure N` for open `N ∋ origin i`, yet `Set.range (chart i)` misses `origin j` ($j \neq i$) so `𝓝 (origin i) ≠ 𝓝 (origin j)`; hence `Set.range origin` is discrete and maps from preconnected spaces into `Set.range origin` are constant (`eq_const_of_range_subset_origins`).
3. **Branch permutations and pseudometric obstruction**: `Equiv.Perm (Fin k)` acts continuously by homeomorphisms `permHomeomorph`; `projPseudoMetricSpace k` satisfies `dist p q = |proj p - proj q|`, whereas no pseudometric induces the quotient topology when $2 \le k$.
4. **Twisted $\mathbb{Z}$-covering and nontrivial fundamental group**: constructing a $\mathbb{Z}$-sheeted covering `LineTwistCover → LineWithTwoOrigins` (`LineTwistCover.isCoveringMap_proj`) and mapping `LineWithOrigins k` onto `LineWithTwoOrigins` shows that for all $k \ge 2$ and every `p`, `FundamentalGroup (LineWithOrigins k) p` is infinite (`infinite_fundamentalGroup`), so `LineWithOrigins k` is neither simply connected nor contractible, whereas `LineWithOrigins 1` is.

**Main definitions**

- `PaperLib.TopologicalSpace.lineWithOriginsSetoid`, `PaperLib.TopologicalSpace.LineWithOrigins`: defining equivalence relation and quotient space $\mathscr{L}_k^\sharp$.
- `PaperLib.TopologicalSpace.LineWithOrigins.mk`, `PaperLib.TopologicalSpace.LineWithOrigins.chart`, `PaperLib.TopologicalSpace.LineWithOrigins.origin`, `PaperLib.TopologicalSpace.LineWithOrigins.proj`: quotient map, $i$-th real chart, $i$-th origin, and coordinate projection to $\mathbb{R}$.
- `PaperLib.TopologicalSpace.LineWithOrigins.homeomorphEmpty`, `PaperLib.TopologicalSpace.LineWithOrigins.homeomorphReal`, `PaperLib.TopologicalSpace.LineWithOrigins.homeomorphLineWithTwoOrigins`: canonical homeomorphisms for $k = 0, 1, 2$.
- `PaperLib.TopologicalSpace.LineWithOrigins.permHomeomorph`, `PaperLib.TopologicalSpace.LineWithOrigins.projPseudoMetricSpace`: branch-permutation homeomorphisms and projection-induced pseudometric.
- `PaperLib.TopologicalSpace.lineTwistCoverSetoid`, `PaperLib.TopologicalSpace.LineTwistCover`, `PaperLib.TopologicalSpace.LineTwistCover.mk`, `PaperLib.TopologicalSpace.LineTwistCover.proj`: $\mathbb{Z}$-sheeted twisted cover over `LineWithTwoOrigins`.

**Main results**

- `PaperLib.TopologicalSpace.LineWithOrigins.isOpenEmbedding_chart`, `PaperLib.TopologicalSpace.LineWithOrigins.isOpenQuotientMap_mk`, `PaperLib.TopologicalSpace.LineWithOrigins.isOpenMap_proj`, `PaperLib.TopologicalSpace.LineWithOrigins.instChartedSpaceReal`: open chart embeddings, open quotient/projection maps, and 1-manifold atlas.
- `PaperLib.TopologicalSpace.not_isClosed_lineWithOriginsSetoid`, `PaperLib.TopologicalSpace.LineWithOrigins.not_t2Space`, `PaperLib.TopologicalSpace.LineWithOrigins.not_disjoint_nhds_origin`, `PaperLib.TopologicalSpace.LineWithOrigins.origin_mem_closure_of_isOpen`, `PaperLib.TopologicalSpace.LineWithOrigins.origin_notMem_range_chart`, `PaperLib.TopologicalSpace.LineWithOrigins.nhds_origin_ne`, `PaperLib.TopologicalSpace.LineWithOrigins.discreteTopology_range_origin`, `PaperLib.TopologicalSpace.LineWithOrigins.eq_const_of_range_subset_origins`: separation failures, non-disjoint origin neighborhoods, and discrete origin subspace.
- `PaperLib.TopologicalSpace.LineWithOrigins.projDist_eq_zero_iff`, `PaperLib.TopologicalSpace.LineWithOrigins.not_pseudoMetricSpace_toTopologicalSpace_eq`: zero-distance locus and non-pseudometrizability for $k \ge 2$.
- `PaperLib.TopologicalSpace.LineTwistCover.isCoveringMap_proj`, `PaperLib.TopologicalSpace.LineWithOrigins.infinite_fundamentalGroup`, `PaperLib.TopologicalSpace.LineWithOrigins.nontrivial_fundamentalGroup`, `PaperLib.TopologicalSpace.LineWithOrigins.not_simplyConnectedSpace`, `PaperLib.TopologicalSpace.LineWithOrigins.not_contractibleSpace`: covering-map structure and infinitude of $\pi_1(\mathscr{L}_k^\sharp)$ for $k \ge 2$.

**Literature-linked results**

- *theorem, close match* — Failure of Hausdorffness and pseudometrizability for k ≥ 2, discreteness of the origin subspace, covering-map structure of LineTwistCover, and infinitude of the fundamental group of the line with k ≥ 2 origins. (6 declarations; Lee 2012; Hatcher 2001)

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Hatcher 2001](https://openalex.org/W3040586665), *Algebraic Topology*; [Steen & Seebach 1978](https://doi.org/10.1007/978-1-4612-6290-9), *Counterexamples in Topology*


### Locally Hausdorff Topological Spaces and the Line with Two Origins

`PaperLib.Topology.Separation.LocallyHausdorff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Separation/LocallyHausdorff.lean) · 33 public theorems · 7 definitions · 429 lines

This module defines locally Hausdorff topological spaces (`TopologicalSpace.IsLocallyHausdorff`), establishes their $T_1$ point separation via `TauCeti.Topology.Separation.OpenEmbedding` and their permanence under Hausdorff separation, topological embeddings, subspaces, homeomorphisms, binary products, disjoint unions, and open Hausdorff covers, proves the indiscrete obstruction on nontrivial sets, and constructs the line with two origins (`TopologicalSpace.LineWithTwoOrigins`) as a canonical nontrivial locally Hausdorff ($T_1$) space that fails to be Hausdorff ($T_2$).

**Main declarations**

- `TopologicalSpace.IsLocallyHausdorff`, `TopologicalSpace.isLocallyHausdorff_iff`: mixin class asserting that every point of a topological space belongs to an open subset that is Hausdorff (`T2Space`) in the subspace topology.
- `TopologicalSpace.IsLocallyHausdorff.t1Space`, `TopologicalSpace.instIsLocallyHausdorffOfT2Space`, `TopologicalSpace.isLocallyHausdorff_of_t2Space`: $T_1$ point separation of locally Hausdorff spaces and local Hausdorffness of Hausdorff spaces.
- `TopologicalSpace.IsLocallyHausdorff.of_isEmbedding`, `TopologicalSpace.instIsLocallyHausdorffSubtype`, `TopologicalSpace.IsLocallyHausdorff.of_subspace`, `Homeomorph.isLocallyHausdorff_iff`: pullback along topological embeddings, subspace inheritance, and homeomorphism invariance.
- `TopologicalSpace.instIsLocallyHausdorffProd`, `TopologicalSpace.instIsLocallyHausdorffSigma`, `TopologicalSpace.isLocallyHausdorff_of_iUnion_isOpen`: preservation under binary products, indexed disjoint unions, and open Hausdorff covers.
- `TopologicalSpace.not_isLocallyHausdorff_top`, `TopologicalSpace.exists_nontrivial_isLocallyHausdorff`, `TopologicalSpace.exists_nontrivial_not_isLocallyHausdorff`: indiscrete obstruction on nontrivial carriers and positive/negative nontrivial witnesses.
- `TopologicalSpace.lineWithTwoOriginsSetoid`, `TopologicalSpace.LineWithTwoOrigins`, `TopologicalSpace.LineWithTwoOrigins.chart`, `TopologicalSpace.LineWithTwoOrigins.origin`, `TopologicalSpace.LineWithTwoOrigins.isOpenEmbedding_chart`, `TopologicalSpace.LineWithTwoOrigins.iUnion_range_chart`, `TopologicalSpace.LineWithTwoOrigins.not_t2Space`, `TopologicalSpace.exists_isLocallyHausdorff_not_t2Space`: the line with two origins as a locally Hausdorff, $T_1$, non-Hausdorff space.

**Literature-linked results**

- *theorem, exact match* — Every locally Hausdorff space is T_1, local Hausdorffness is detected by open covers, and the line with two origins is locally Hausdorff (hence T_1) but not Hausdorff. (5 declarations; Bourbaki 1966; Lee 2012)

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Steen & Seebach 1978](https://doi.org/10.1007/978-1-4612-6290-9), *Counterexamples in Topology*


### The Moore Plane (Niemytzky's Tangent Disc Topology)

`PaperLib.Topology.Separation.MoorePlane` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Separation/MoorePlane.lean) · 22 public theorems · 4 definitions · 568 lines

This module constructs the Moore plane (also known as Niemytzky's tangent disc topology on the closed upper half-plane $M = \{(x, y) \in \mathbb{R}^2 \mid y \ge 0\}$), formalized under standard Lean axioms:

1. **Carrier and tangent disc neighborhood bases (`TopologicalSpace.MoorePlane`)**: the closed upper half-plane equipped with open Euclidean discs in the interior $y > 0$ and open discs tangent to the horizontal axis at boundary points $y = 0$, together with countable local bases of radii $(n + 1)^{-1}$.
2. **Topological structure, first countability, and $T_3$ separation**: openness of basic tangent disc neighborhoods via the Euclidean triangle inequality, neighborhood filter bases and first countability, continuity of both real coordinate projections, Hausdorffness ($T_2$), the closure inclusion $\overline{B(p, r / 2)} \subseteq B(p, r)$, regularity, and the $T_3$ property.
3. **Closed discrete boundary axis, separability, non-normality, and non-metrizability**: closedness of every subset of the horizontal boundary axis $y = 0$, separability via rational points in the open upper half-plane, failure of normality via Jones's cardinality argument, and failure of metrizability.

**Main definitions**

- `TopologicalSpace.MoorePlane`, `TopologicalSpace.MoorePlane.origin`, `TopologicalSpace.MoorePlane.basicSet`, `TopologicalSpace.MoorePlane.localBase`: carrier, origin, positive-radius basic neighborhoods, and countable local bases.
- `TopologicalSpace.MoorePlane.instTopologicalSpace`: Niemytzky's tangent disc topology on `TopologicalSpace.MoorePlane`.

**Main results**

- `TopologicalSpace.MoorePlane.isOpen_iff`, `TopologicalSpace.MoorePlane.isOpen_basicSet`, `TopologicalSpace.MoorePlane.hasBasis_nhds_basicSet`, `TopologicalSpace.MoorePlane.hasCountableBasis_nhds_localBase`, `TopologicalSpace.MoorePlane.instFirstCountableTopology`: openness of basic tangent discs, neighborhood bases, and first countability.
- `TopologicalSpace.MoorePlane.continuous_x`, `TopologicalSpace.MoorePlane.continuous_y`, `TopologicalSpace.MoorePlane.instT2Space`, `TopologicalSpace.MoorePlane.closure_basicSet_half_subset`, `TopologicalSpace.MoorePlane.instRegularSpace`, `TopologicalSpace.MoorePlane.instT3Space`: coordinate continuity, Hausdorffness, regularity, and the $T_3$ separation axiom.
- `TopologicalSpace.MoorePlane.basicSet_inter_y_zero`, `TopologicalSpace.MoorePlane.isClosed_of_subset_y_zero`, `TopologicalSpace.MoorePlane.instSeparableSpace`, `TopologicalSpace.MoorePlane.not_normalSpace`, `TopologicalSpace.MoorePlane.not_metrizableSpace`: closedness of boundary subsets, separability, non-normality, and non-metrizability.

**Literature-linked results**

- *theorem, exact match* — First-countability, closedness of every subset of the boundary axis, non-normality (via Jones's lemma / cardinalities of continuous functions), and non-metrizability of the Moore plane. (4 declarations; Steen & Seebach 1978; Engelking 1989)

**Sources**: [Steen & Seebach 1978](https://doi.org/10.1007/978-1-4612-6290-9), *Counterexamples in Topology*; Engelking 1989, *General Topology*


### Geometric Counterexamples in the Semiregular and Functional Separation Hierarchy

`PaperLib.Topology.Separation.MysiorPlane` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Separation/MysiorPlane.lean) · 36 public theorems · 12 definitions · 981 lines

This module constructs three geometric topological spaces showing that none of the remaining implications among semi-Hausdorff ($T_{\frac{1}{2} 2}$), Hausdorff ($T_2$), functionally Hausdorff, semiregular ($\frac{1}{2}R$), regular ($R$), completely regular ($R\frac{1}{2}$), $T_{\frac{1}{2} 3}$, $T_3$, and Tychonoff ($T_{3\frac{1}{2}}$) spaces can be reversed:

- a countable three-ray space (`TopologicalSpace.threeRayTopology`) on $(\mathbb{N} \times \mathrm{Fin}\,3) \oplus \mathrm{Bool}$, which is $T_{\frac{1}{2} 3}$ (and hence semiregular and semi-Hausdorff) yet neither Hausdorff, $T_3$, nor regular;
- Smirnov's $K$-topology (`TopologicalSpace.realKTopology`) on $\mathbb{R}$, which is functionally Hausdorff (and hence Hausdorff and semi-Hausdorff) yet not semiregular, and hence neither $T_{\frac{1}{2} 3}$, regular, $T_3$, nor Tychonoff;
- a two-ended Mysior plane (`TopologicalSpace.mysiorTopology`) on $(\mathbb{R} \times \mathbb{R}) \oplus \mathrm{Bool}$, which is $T_1$ and regular (and hence $T_3$, Hausdorff, and $T_{\frac{1}{2} 3}$) yet identifies its two endpoints under every continuous real-valued map, refuting functional Hausdorffness, the Tychonoff property, and complete regularity.

**Main declarations**

- `TopologicalSpace.threeRayTopology`, `TopologicalSpace.isSemiregularT1Space_threeRay`, `TopologicalSpace.not_t2Space_threeRay`, `TopologicalSpace.not_regularSpace_threeRay`: countable three-ray $T_{\frac{1}{2} 3}$ non-Hausdorff non-regular space.
- `TopologicalSpace.realKSeq`, `TopologicalSpace.realKTopology`, `TopologicalSpace.isFunctionallyHausdorff_realK`, `TopologicalSpace.not_isSemiregularSpace_realK`, `TopologicalSpace.not_t35Space_realK`: Smirnov's $K$-topology functionally Hausdorff non-semiregular space.
- `TopologicalSpace.mysiorRay`, `TopologicalSpace.mysiorTopology`, `TopologicalSpace.t3Space_mysior`, `TopologicalSpace.continuous_apply_inr_eq_mysior`, `TopologicalSpace.not_isFunctionallyHausdorff_mysior`, `TopologicalSpace.not_t35Space_mysior`, `TopologicalSpace.not_completelyRegularSpace_mysior`: two-ended Mysior plane $T_3$ non-functionally-Hausdorff non-completely-regular space.

**Literature-linked results**

- *theorem, exact match* — Smirnov's K-topology is functionally Hausdorff yet not semiregular (hence not regular), and Mysior's (1981) space is T_3 yet neither functionally Hausdorff nor Tychonoff. (6 declarations; Munkres 2000; Mysior 1981)

**Sources**: [Steen & Seebach 1978](https://doi.org/10.1007/978-1-4612-6290-9), *Counterexamples in Topology*; Munkres 2000, *Topology*; Engelking 1989, *General Topology*; [Mysior 1981](https://doi.org/10.1090/s0002-9939-1981-0601748-4), *A regular space which is not completely regular*


### The Niemytzky Plane (Moore Tangent-Disc Space)

`PaperLib.Topology.Separation.NiemytzkyPlane` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Separation/NiemytzkyPlane.lean) · 57 public theorems · 12 definitions · 748 lines

This module constructs the Niemytzky plane (`TopologicalSpace.NiemytzkyPlane`), also known as the Moore tangent-disc space, on the closed upper half-plane $\Gamma = \{(u, v) \in \mathbb{R} \times \mathbb{R} \mid v \ge 0\}$. Points in the open upper half-plane $H_+ = \{p \in \Gamma \mid v(p) > 0\}$ carry Euclidean metric ball neighborhoods, while each boundary point $b(x) = (x, 0)$ on the horizontal axis $L = \{p \in \Gamma \mid v(p) = 0\}$ carries open tangent-disc neighborhoods $D(x, r) = \{b(x)\} \cup \{q \in \Gamma \mid v(q) > 0 \wedge (u(q) - x)^2 + v(q)^2 < 2 r v(q)\}$ ($r > 0$).

**Main declarations**

- `TopologicalSpace.NiemytzkyPlane`, `TopologicalSpace.niemytzkyBoundaryPt`, `TopologicalSpace.niemytzkyUpperHalfPlane`, `TopologicalSpace.niemytzkyAxis`, `TopologicalSpace.niemytzkyTangentDisc`: closed upper half-plane carrier, projection and constructor helpers, horizontal boundary axis, open upper half-plane, and open tangent discs.
- `TopologicalSpace.instTopologicalSpaceNiemytzkyPlane`, `TopologicalSpace.isOpen_niemytzkyPlane_iff`, `TopologicalSpace.continuous_val_niemytzkyPlane`, `TopologicalSpace.isOpen_niemytzkyTangentDisc`, `TopologicalSpace.hasBasis_nhds_of_snd_pos`, `TopologicalSpace.hasBasis_nhds_niemytzkyBoundaryPt`, `TopologicalSpace.instFirstCountableTopologyNiemytzkyPlane`, `TopologicalSpace.isSubmetrizableSpace_niemytzkyPlane`, `TopologicalSpace.not_continuous_niemytzkyBoundaryPt`, `TopologicalSpace.not_isInducing_val_niemytzkyPlane`: Niemytzky topology, openness of tangent discs, neighborhood bases, first-countability, submetrizability, and strict fineness over the Euclidean upper half-plane.
- `TopologicalSpace.instCompletelyRegularSpaceNiemytzkyPlane`, `TopologicalSpace.instT0SpaceNiemytzkyPlane`, `TopologicalSpace.instT35SpaceNiemytzkyPlane`, `TopologicalSpace.isFunctionallyHausdorff_niemytzkyPlane`: complete regularity, $T_0$, Tychonoff ($T_{3\frac{1}{2}}$), and functional Hausdorff separation.
- `TopologicalSpace.instSeparableSpaceNiemytzkyPlane`, `TopologicalSpace.isClosed_niemytzkyAxis`, `TopologicalSpace.instDiscreteTopologyNiemytzkyAxis`, `TopologicalSpace.mk_niemytzkyAxis`, `TopologicalSpace.instUncountableNiemytzkyAxis`, `TopologicalSpace.not_separableSpace_niemytzkyAxis`, `TopologicalSpace.not_normalSpace_niemytzkyPlane`, `TopologicalSpace.not_t4Space_niemytzkyPlane`, `TopologicalSpace.not_secondCountableTopology_niemytzkyPlane`, `TopologicalSpace.not_metrizableSpace_niemytzkyPlane`: separability, closed discrete continuum boundary axis, non-separability of the boundary axis, and non-normality, non-second-countability, and non-metrizability of the Niemytzky plane.

**Literature-linked results**

- *theorem, exact match* — Submetrizability, Tychonoff/functional Hausdorffness, and failure of normality, T_4 separation, second-countability, and metrizability on the Niemytzky plane. (6 declarations; Engelking 1989; Steen & Seebach 1978)

**Sources**: Engelking 1989, *General Topology*; [Steen & Seebach 1978](https://doi.org/10.1007/978-1-4612-6290-9), *Counterexamples in Topology*


### $F_\sigma$-Sets and Pasynkov--Musaev Fiberwise Normal Mappings

`PaperLib.Topology.Separation.NormalMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Separation/NormalMap.lean) · 74 public theorems · 21 definitions · 1,353 lines

This module develops the calculus of $F_\sigma$-sets (`PaperLib.TopologicalSpace.IsFσ`), ambient subspace closure/interior operators and base-restriction helpers (`PaperLib.TopologicalSpace.subspaceClosure`, `PaperLib.TopologicalSpace.subspaceInterior`, `PaperLib.TopologicalSpace.baseRestrict`), and the Pasynkov--Musaev and Liseev hierarchy of fiberwise normal mappings (`PaperLib.TopologicalSpace.IsMapSeparatedNhds`, `PaperLib.TopologicalSpace.IsPrenormalMap`, `PaperLib.TopologicalSpace.IsNormalMap`, `PaperLib.TopologicalSpace.IsHereditarilyNormalMap`, `PaperLib.TopologicalSpace.IsFsigmaSubmap`):

1. **$F_\sigma$-sets (`PaperLib.TopologicalSpace.IsFσ`)**: complement duality with `IsGδ`, countable closed union characterizations, permanence under countable unions, finite intersections, and continuous preimages, inheritance of `NormalSpace` by $F_\sigma$-subspaces, and the open-$F_\sigma$ characterization of `PerfectlyNormalSpace`.
2. **Subspace operators & base restrictions**: ambient subspace closure and interior formulas, closedness/openness criteria on subtypes, and continuity of `baseRestrict f O : f ⁻¹' O → O`.
3. **Fiberwise normal mappings**: neighborhood separation along maps, the small Urysohn shrinking characterization of prenormal and normal maps, Liseev's prenormal-restriction characterization of hereditarily normal maps, bridges to `id`, `NormalSpace`, `CompletelyNormalSpace`, and maps over `Unique` bases, and nontrivial separation witnesses (`ℝ × ℝ → ℝ`, a 3-point non-normal space whose identity map is hereditarily normal, and a 4-point normal space showing both that `IsHereditarilyNormalMap id` requires hereditary normality and that a continuous map out of a `NormalSpace` need not be a normal map).

**Main declarations**

- `PaperLib.TopologicalSpace.IsFσ`, `PaperLib.TopologicalSpace.isFσ_def`, `PaperLib.TopologicalSpace.isFσ_compl_iff`, `PaperLib.TopologicalSpace.isGδ_compl_iff`, `PaperLib.TopologicalSpace.isFσ_iff_eq_iUnion_nat`, `PaperLib.TopologicalSpace.IsFσ.of_isClosed`, `PaperLib.TopologicalSpace.IsFσ.normalSpace`, `PaperLib.TopologicalSpace.perfectlyNormalSpace_iff_normalSpace_and_forall_isOpen_isFσ`: $F_\sigma$-sets, `IsGδ` complement duality, normality of $F_\sigma$-subspaces, and the open-set characterization of perfectly normal spaces.
- `PaperLib.TopologicalSpace.subspaceClosure`, `PaperLib.TopologicalSpace.subspaceInterior`, `PaperLib.TopologicalSpace.baseRestrict`, `PaperLib.TopologicalSpace.continuous_baseRestrict`: subspace closure and interior viewed in the ambient space, and base restriction `f ⁻¹' O → O`.
- `PaperLib.TopologicalSpace.IsMapSeparatedNhds`, `PaperLib.TopologicalSpace.IsPrenormalMap`, `PaperLib.TopologicalSpace.IsNormalMap`, `PaperLib.TopologicalSpace.IsHereditarilyNormalMap`, `PaperLib.TopologicalSpace.IsFsigmaSubmap`: Pasynkov--Musaev fiberwise normal mappings and Liseev $F_\sigma$-submappings.
- `PaperLib.TopologicalSpace.isPrenormalMap_iff_exists_closure_subset`, `PaperLib.TopologicalSpace.IsNormalMap.exists_isOpen_subspaceClosure_subset`, `PaperLib.TopologicalSpace.isHereditarilyNormalMap_iff_forall_isPrenormalMap`: small Urysohn shrinking lemma and hereditary normality characterization.
- `PaperLib.TopologicalSpace.isPrenormalMap_id`, `PaperLib.TopologicalSpace.isNormalMap_id`, `PaperLib.TopologicalSpace.isHereditarilyNormalMap_id_of_completelyNormalSpace`, `PaperLib.TopologicalSpace.IsPrenormalMap.of_isClosedEmbedding`, `PaperLib.TopologicalSpace.IsNormalMap.of_isClosedEmbedding`, `PaperLib.TopologicalSpace.IsPrenormalMap.of_normalSpace`, `PaperLib.TopologicalSpace.IsNormalMap.of_normalSpace_of_perfectlyNormalSpace`, `PaperLib.TopologicalSpace.IsNormalMap.of_completelyNormalSpace`, `PaperLib.TopologicalSpace.IsHereditarilyNormalMap.of_completelyNormalSpace`, `PaperLib.TopologicalSpace.isPrenormalMap_const_iff_normalSpace`, `PaperLib.TopologicalSpace.isNormalMap_const_iff_normalSpace`, `PaperLib.TopologicalSpace.isHereditarilyNormalMap_const_iff_completelyNormalSpace`, `PaperLib.TopologicalSpace.isFsigmaSubmap_const_iff_isFσ`: identity, normal-domain, completely-normal-domain, and constant-mapping bridges.
- `PaperLib.TopologicalSpace.isHereditarilyNormalMap_prod_snd_real`, `PaperLib.TopologicalSpace.ThreePointVeeSpace`, `PaperLib.TopologicalSpace.FourPointTopExtSpace`, `PaperLib.TopologicalSpace.fourPointCollapse`: nontrivial positive and negative separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Calculus of Fσ-sets, Gδ complement duality, normality of Fσ-subspaces of normal spaces, Vedenissoff's characterization of perfectly normal spaces via open Fσ-sets, and ambient subspace closure/interior operators. (3 declarations; Engelking 1989)
- *theorem, exact match* — Calculus of Fσ-sets, Gδ complement duality, normality of Fσ-subspaces of normal spaces, Vedenissoff's characterization of perfectly normal spaces via open Fσ-sets, and ambient subspace closure/interior operators. (35 declarations; Engelking 1989)
- *theorem, close match* — Fiberwise neighborhood separation and the Pasynkov–Musaev hierarchy of prenormal, normal, and hereditarily normal continuous maps together with Fσ-submappings and finite-space counterexample witnesses. (14 declarations; James 1989)
- *theorem, close match* — Fiberwise neighborhood separation and the Pasynkov–Musaev hierarchy of prenormal, normal, and hereditarily normal continuous maps together with Fσ-submappings and finite-space counterexample witnesses. (39 declarations; James 1989)

**Sources**: Engelking 1989, *General Topology*; [James 1989](https://doi.org/10.1017/cbo9780511896835), *Fibrewise Topology*


### Nowhere Locally Compact Spaces and Obstructions to Semi-Hausdorffness

`PaperLib.Topology.Separation.NowhereLocallyCompact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Separation/NowhereLocallyCompact.lean) · 20 public theorems · 1 definitions · 285 lines

This module develops nowhere locally compact topological spaces (`TopologicalSpace.IsNowhereLocallyCompactSpace`), characterizes them via empty interiors and dense complements of compact subsets, establishes inheritance along open embeddings and homeomorphism invariance as well as incompatibility with weak local compactness and compactness on nonempty carriers, and derives two independent obstructions to the semi-Hausdorff separation axiom (`TopologicalSpace.IsSemiHausdorffSpace`):

1. **One-point compactifications of nowhere locally compact spaces**: $\mathbb{Q}$ is nowhere locally compact (`TopologicalSpace.instIsNowhereLocallyCompactSpaceRat`), and for any nowhere locally compact space $X$, every open neighborhood of $\infty$ in `OnePoint X` has $\mathrm{int}(\overline{U}) = \mathrm{univ}$ (`OnePoint.interior_closure_eq_univ_of_isNowhereLocallyCompactSpace`). Consequently, when $X$ is nonempty, `OnePoint X` fails to be semi-Hausdorff without any separation assumption on $X$ (`OnePoint.not_isSemiHausdorffSpace_of_isNowhereLocallyCompactSpace`), giving on `OnePoint ℚ` a compact $T_1$ non-preirreducible space that is not semi-Hausdorff.
2. **Preirreducible (hyperconnected) obstruction**: every nonempty regular open subset of a preirreducible space equals `Set.univ` (`PreirreducibleSpace.isRegularOpen_eq_univ`), so every preirreducible semi-Hausdorff space is a subsingleton (`PreirreducibleSpace.subsingleton_of_isSemiHausdorffSpace`).

**Main declarations**

- `TopologicalSpace.IsNowhereLocallyCompactSpace`, `TopologicalSpace.isNowhereLocallyCompactSpace_iff`, `TopologicalSpace.isNowhereLocallyCompactSpace_iff_interior_eq_empty`, `TopologicalSpace.IsNowhereLocallyCompactSpace.interior_eq_empty`, `TopologicalSpace.isNowhereLocallyCompactSpace_iff_dense_compl`, `Topology.IsOpenEmbedding.isNowhereLocallyCompactSpace`, `Homeomorph.isNowhereLocallyCompactSpace_iff`, `TopologicalSpace.IsNowhereLocallyCompactSpace.not_weaklyLocallyCompactSpace`, `TopologicalSpace.IsNowhereLocallyCompactSpace.not_compactSpace`: definition, characterizations, open-embedding and homeomorphism permanence, and incompatibility with weak local compactness and compactness on nonempty spaces.
- `TopologicalSpace.instIsNowhereLocallyCompactSpaceRat`, `OnePoint.interior_closure_eq_univ_of_isNowhereLocallyCompactSpace`, `OnePoint.not_isSemiHausdorffSpace_of_isNowhereLocallyCompactSpace`, `OnePoint.not_isNowhereLocallyCompactSpace`: rational witness and the one-point compactification obstruction to semi-Hausdorffness.
- `PreirreducibleSpace.isRegularOpen_eq_univ`, `PreirreducibleSpace.subsingleton_of_isSemiHausdorffSpace`, `PreirreducibleSpace.not_isSemiHausdorffSpace`: preirreducible obstruction to regular open separation and semi-Hausdorffness.
- `TopologicalSpace.not_isSemiHausdorffSpace_onePoint_rat`, `TopologicalSpace.not_preirreducibleSpace_onePoint_rat`, `TopologicalSpace.exists_compact_t1Space_not_isSemiHausdorffSpace`, `TopologicalSpace.not_isNowhereLocallyCompactSpace_real`, `TopologicalSpace.exists_nontrivial_isNowhereLocallyCompactSpace`, `TopologicalSpace.exists_nontrivial_not_isNowhereLocallyCompactSpace`: compact $T_1$ non-semi-Hausdorff witness on `OnePoint ℚ` and positive/negative nontrivial witnesses on $\mathbb{Q}$ and $\mathbb{R}$.

**Literature-linked results**

- *theorem, close match* — Empty-interior characterization of nowhere local compactness and failure of semi-Hausdorff separation on preirreducible spaces and on the one-point compactification OnePoint ℚ. (5 declarations; Steen & Seebach 1978; Porter & Woods 1988)

**Sources**: [Steen & Seebach 1978](https://doi.org/10.1007/978-1-4612-6290-9), *Counterexamples in Topology*; Engelking 1989, *General Topology*; [Porter & Woods 1988](https://doi.org/10.1007/978-1-4612-3712-9), *Extensions and Absolutes of Hausdorff Spaces*


### $P_\kappa$-Points and $P_\kappa$-Spaces

`PaperLib.Topology.Separation.PKappaSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Separation/PKappaSpace.lean) · 44 public theorems · 2 definitions · 567 lines

This module develops the general-cardinal theory of $P_\kappa$-points (`TopologicalSpace.IsPKappaPoint`) and $P_\kappa$-spaces (`TopologicalSpace.IsPKappaSpace`), extending $P$-points and $P$-spaces (`PaperLib.Topology.Separation.PSpace`) from countable intersections ($\kappa = \aleph_1$) to intersections of families of cardinality strictly below an arbitrary cardinal $\kappa$:

1. **$P_\kappa$-points (`TopologicalSpace.IsPKappaPoint`)**: neighborhood-filter intersections of cardinality $< \kappa$, equivalence with `CardinalInterFilter (𝓝 x) κ`, indexed and open neighborhood characterizations (`TopologicalSpace.isPKappaPoint_tfae`), universal validity at $\kappa = \aleph_0$, downward cardinal monotonicity, isolated-point sufficiency, and the exact bridge `IsPKappaPoint ℵ₁ x ↔ IsPPoint x`.
2. **$P_\kappa$-spaces (`TopologicalSpace.IsPKappaSpace`)**: six-way equivalence (`TopologicalSpace.isPKappaSpace_tfae`) among open set-family intersections, indexed open intersections, closed set-family unions, indexed closed unions, pointwise $P_\kappa$-points, and pointwise `CardinalInterFilter` neighborhood filters; downward monotonicity, $\aleph_0$, discrete, and indiscrete instances, and `IsPKappaSpace ℵ₁ X ↔ IsPSpace X`.
3. **Structural permanence and topological groups**: pullback along inducing maps (including subspaces), pushforward along quotient maps, homeomorphism invariance (`Homeomorph.isPKappaSpace_iff`), binary products, indexed disjoint unions, and identity-element characterizations on topological groups (`TopologicalSpace.isPKappaSpace_iff_isPKappaPoint_one`, `TopologicalSpace.isPKappaSpace_iff_cardinalInterFilter_nhds_one`).
4. **Small-subset closedness and discreteness in $T_1$ $P_\kappa$-spaces**: in a $T_1$ $P_\kappa$-space $X$, every subset $S \subseteq X$ with `#S < κ` is closed and discrete (`TopologicalSpace.IsPKappaSpace.isClosed_of_card_lt`, `TopologicalSpace.IsPKappaSpace.isDiscrete_of_card_lt`, `TopologicalSpace.IsPKappaSpace.discreteTopology_subtype_of_card_lt`), so a $T_1$ space with `#X < κ` is a $P_\kappa$-space iff it is discrete (`TopologicalSpace.isPKappaSpace_iff_discreteTopology_of_card_lt`).
5. **Nontrivial Tychonoff and sharpness witnesses**: the non-discrete Tychonoff $P_{\aleph_1}$-space `OnePointLindelof ℝ`, failure of $P_{\aleph_1}$ on Euclidean $\mathbb{R}$, failure of $P_{(|L(\mathbb{R})|)^+}$ and non-closedness of $\mathbb{R} \subseteq L(\mathbb{R})$ on `OnePointLindelof ℝ`, and indiscrete `Fin 2` demonstrating necessity of `T1Space`.

**Main declarations**

- `TopologicalSpace.IsPKappaPoint`, `TopologicalSpace.isPKappaPoint_iff`, `TopologicalSpace.isPKappaPoint_iff_cardinalInterFilter`, `TopologicalSpace.isPKappaPoint_iff_forall_iInter_mem_nhds`, `TopologicalSpace.isPKappaPoint_tfae`, `TopologicalSpace.isPKappaPoint_aleph0`, `TopologicalSpace.IsPKappaPoint.mono`, `TopologicalSpace.isPKappaPoint_aleph_one_iff_isPPoint`.
- `TopologicalSpace.IsPKappaSpace`, `TopologicalSpace.isPKappaSpace_iff`, `TopologicalSpace.IsPKappaSpace.isOpen_iInter_of_card_lt`, `TopologicalSpace.IsPKappaSpace.isClosed_sUnion_of_card_lt`, `TopologicalSpace.IsPKappaSpace.isClosed_iUnion_of_card_lt`, `TopologicalSpace.isPKappaSpace_iff_forall_isPKappaPoint`, `TopologicalSpace.isPKappaSpace_iff_forall_cardinalInterFilter_nhds`, `TopologicalSpace.isPKappaSpace_tfae`.
- `TopologicalSpace.IsPKappaSpace.mono`, `TopologicalSpace.instIsPKappaSpaceAleph0`, `TopologicalSpace.IsPKappaSpace.of_discreteTopology`, `TopologicalSpace.isPKappaSpace_aleph_one_iff_isPSpace`, `Topology.IsInducing.isPKappaSpace`, `Homeomorph.isPKappaSpace_iff`, `TopologicalSpace.isPKappaSpace_iff_isPKappaPoint_one`, `TopologicalSpace.isPKappaSpace_iff_cardinalInterFilter_nhds_one`.
- `TopologicalSpace.IsPKappaSpace.isClosed_of_card_lt`, `TopologicalSpace.IsPKappaSpace.discreteTopology_subtype_of_card_lt`, `TopologicalSpace.IsPKappaSpace.isDiscrete_of_card_lt`, `TopologicalSpace.isPKappaSpace_iff_discreteTopology_of_card_lt`.
- `TopologicalSpace.instIsPKappaSpaceAlephOneOnePointLindelof`, `TopologicalSpace.exists_t35Space_isPKappaSpace_aleph_one_not_discrete`, `TopologicalSpace.not_isPKappaSpace_aleph_one_real`, `TopologicalSpace.not_isPKappaSpace_succ_card_onePointLindelof_real`.

**Literature-linked results**

- *theorem, exact match* — Equivalence of P_{ℵ_1}-points/spaces with classical P-points/P-spaces, discreteness of subsets of cardinality &lt; κ in T_1 P_κ-spaces, and non-discrete Tychonoff P-space witnesses. (5 declarations; Comfort & Negrepontis 1974; Gillman & Jerison 1960)

**Sources**: [Comfort & Negrepontis 1974](https://doi.org/10.1007/978-3-642-65780-1), *The Theory of Ultrafilters*; [Gillman & Jerison 1960](https://doi.org/10.1007/978-1-4615-7819-2), *Rings of Continuous Functions*


### $P$-Points, $P$-Spaces, and Gillman--Jerison's Theorem on Function Rings

`PaperLib.Topology.Separation.PSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Separation/PSpace.lean) · 70 public theorems · 12 definitions · 975 lines

This module develops real zero sets (`ContinuousMap.zeroSet`, `TopologicalSpace.zeroSets`), $P$-points (`TopologicalSpace.IsPPoint`), $P$-spaces (`TopologicalSpace.IsPSpace`), and pseudocompact spaces (`TopologicalSpace.IsPseudocompact`), establishes isolation criteria, metrizable discreteness, Fort space witnesses (`OnePoint`), and the one-point Lindelöfication (`TopologicalSpace.OnePointLindelof`), develops von Neumann regular rings (`Ring.IsVonNeumannRegular`) with ring and zero-set $z$-ideals (`Ideal.IsZIdeal`, `ContinuousMap.IsZeroSetZIdeal`), and proves Gillman--Jerison's eight-way theorem on completely regular $P$-spaces and the finiteness of pseudocompact Tychonoff $P$-spaces and Tychonoff spaces with von Neumann regular `X →ᵇ ℝ`.

**Main declarations**

- `ContinuousMap.zeroSet`, `TopologicalSpace.zeroSets`: zero sets and the family $\mathcal{Z}(X)$.
- `TopologicalSpace.IsPPoint`, `TopologicalSpace.IsPSpace`, `TopologicalSpace.isPSpace_tfae`, `TopologicalSpace.isPPoint_iff_forall_zeroSet_mem_nhds`: $P$-points and $P$-spaces.
- `TopologicalSpace.isPSpace_iff_discreteTopology`, `Real.not_isPSpace`, `OnePoint.not_isPPoint_infty_of_infinite`, `TopologicalSpace.OnePointLindelof`, `TopologicalSpace.exists_t35Space_lindelof_isPSpace_not_discrete`, `TopologicalSpace.IsPseudocompact`: discreteness, Fort spaces, $L(D)$, and pseudocompactness.
- `Ring.IsVonNeumannRegular`, `Ideal.IsZIdeal`, `ContinuousMap.IsZeroSetZIdeal`, `Ring.isVonNeumannRegular_comm_tfae`, `ContinuousMap.instIsReduced`, `ContinuousMap.isZIdeal_iff_isZeroSetZIdeal`: von Neumann regular rings and $z$-ideal duality.
- `TopologicalSpace.isPSpace_tfae_of_completelyRegularSpace`, `TopologicalSpace.IsPSpace.finite_of_isPseudocompact`, `BoundedContinuousFunction.stoneCechContinuousMapRingEquiv`, `BoundedContinuousFunction.isVonNeumannRegular_iff_finite`: Gillman--Jerison's eight-way theorem, pseudocompact finiteness, Stone--Čech ring isomorphism, and bounded function ring finiteness.

**Literature-linked results**

- *theorem, exact match* — Gillman-Henriksen / Gillman-Jerison theorem characterizing completely regular P-spaces via von Neumann regularity of C(X, ℝ) and z-ideals, metrizable discreteness, and finiteness of pseudocompact Tychonoff P-spaces. (5 declarations; Gillman & Jerison 1960; Gillman & Henriksen 1954)

**Sources**: [Gillman & Jerison 1960](https://doi.org/10.1007/978-1-4615-7819-2), *Rings of Continuous Functions*; Engelking 1989, *General Topology*; [Gillman & Henriksen 1954](https://doi.org/10.1090/s0002-9947-1954-0063646-5), *Concerning Rings of Continuous Functions*


### Point-Set Topology Equivalences and Separating Examples

`PaperLib.Topology.Separation.PointSetEquivalences` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Separation/PointSetEquivalences.lean) · 29 public theorems · 5 definitions · 937 lines

This module collects classical characterizations and separating counterexamples in point-set topology, formulated on canonical `Mathlib` and `PaperLib` carriers under standard Lean axioms:

1. **Normal spaces**: the closed-open closure-sandwich characterization of normality for topological spaces (in particular, $T_1$ and $T_2$ spaces).
2. **Closed graphs**: the predicate `TopologicalSpace.HasClosedGraph`, the theorem that continuous maps into Hausdorff spaces have closed graphs, and a discontinuous real function with closed graph.
3. **Connectedness**: separated sets (`TopologicalSpace.AreSeparatedSets`) and a five-way equivalence (`TopologicalSpace.connectedSpace_tfae`) characterizing connected spaces.
4. **Sequential continuity**: convergence in the cocountable topology (`TopologicalSpace.cocountableTopology`, from `PaperLib.Topology.Cardinal.Tightness`), a sequentially continuous non-continuous map, and equivalence with continuity on first-countable spaces.
5. **Compactness vs. sequential compactness**: the product space `Set ℕ → Bool` is compact Hausdorff yet not sequentially compact.
6. **Cofinite topology on `ℚ`**: the rational numbers with the cofinite topology form a compact, locally compact, $T_1$ space that is neither Hausdorff nor a Baire space.
7. **Topologist's sine curve**: closedness, compactness, connectedness, failure of path-connectedness, and failure of local connectedness.
8. **Disjoint sum (`Sigma`) topology**: open-set characterization, open and closed embeddings of summands, universal property for continuous maps, and optimality as the finest topology making the inclusions continuous.

**Main declarations**

- `TopologicalSpace.normalSpace_iff_exists_open_closure_subset`
- `TopologicalSpace.HasClosedGraph`, `TopologicalSpace.Continuous.hasClosedGraph`, `TopologicalSpace.exists_hasClosedGraph_not_continuous`
- `TopologicalSpace.AreSeparatedSets`, `TopologicalSpace.connectedSpace_tfae`
- `TopologicalSpace.tendsto_atTop_cocountableTopology_iff`, `TopologicalSpace.exists_seqContinuous_not_continuous`, `TopologicalSpace.continuous_iff_seqContinuous_of_firstCountable`
- `TopologicalSpace.compactSpace_and_t2Space_setNat_to_bool`, `TopologicalSpace.not_seqCompactSpace_setNat_to_bool`, `TopologicalSpace.exists_compact_t2_not_seqCompact`
- `TopologicalSpace.cofiniteRat_compact_locallyCompact_t1_not_t2_not_baire`
- `TopologicalSpace.topologistSineSet`, `TopologicalSpace.TopologistSineCurve`, `TopologicalSpace.isClosed_topologistSineSet`, `TopologicalSpace.isCompact_topologistSineSet`, `TopologicalSpace.isConnected_topologistSineSet`, `TopologicalSpace.connectedSpace_topologistSineCurve`, `TopologicalSpace.not_pathConnectedSpace_topologistSineCurve`, `TopologicalSpace.not_locallyConnectedSpace_topologistSineCurve`
- `TopologicalSpace.isOpen_sigma_iff_forall_preimage`, `TopologicalSpace.sigmaMk_isOpenEmbedding_and_isClosedEmbedding`, `TopologicalSpace.continuous_sigma_iff_forall_comp`, `TopologicalSpace.sigma_topology_isFinest_continuous_mk`

**Literature-linked results**

- *theorem, exact match* — Closed-open sandwich criterion for normality, closed-graph theorem into Hausdorff targets and discontinuous counterexample on ℝ, five-way connectedness equivalence, sequential continuity on first-countable spaces, non-sequentially-compact Cantor cube 2^{𝒫(ℕ)}, and connectedness vs. non-path-connectedness of the topologist's sine curve. (8 declarations; Munkres 2000; Engelking 1989; Long 1969)

**Sources**: Munkres 2000, *Topology*; Engelking 1989, *General Topology*; [Steen & Seebach 1978](https://doi.org/10.1007/978-1-4612-6290-9), *Counterexamples in Topology*; [Long 1969](https://doi.org/10.1080/00029890.1969.12000374), *Functions with Closed Graphs*


### Quarter Separation Axioms, Quasi-Hausdorffness, and Spectral Stone Spaces

`PaperLib.Topology.Separation.QuarterSeparation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Separation/QuarterSeparation.lean) · 97 public theorems · 19 definitions · 1,337 lines

This module develops separation axioms lying between $T_0$, $T_1$, and $T_2$ together with their interactions with spectral and Stone spaces:

1. **Pointwise kernel, isolated, closed, and regular-open points**: the open kernel `TopologicalSpace.kerPoint` of a point, kerneled points (`TopologicalSpace.IsKerneledPoint`), isolated points (`TopologicalSpace.IsIsolatedPoint`), regular-open points (`TopologicalSpace.IsRegularOpenPoint`), and the associated subsets `TopologicalSpace.closedPoints`, `TopologicalSpace.kerneledPoints`, `TopologicalSpace.isolatedPoints`, and `TopologicalSpace.regularOpenPoints`.
2. **Separation classes, characterizations, and homeomorphism invariance**: quarter separation axioms `TopologicalSpace.TQuarterSpace` ($T_{\frac{1}{4}}$), `TopologicalSpace.THalfSpace` ($T_{\frac{1}{2}}$), and `TopologicalSpace.TThreeQuarterSpace` ($T_{\frac{3}{4}}$); open separation `TopologicalSpace.SeparatesOpen` and `TopologicalSpace.TFSpace` ($T_F$); `TopologicalSpace.QuasiHausdorffSpace`; `TopologicalSpace.AntiT2Space` (equivalent to nontrivial irreducibility); and `TopologicalSpace.IsStoneSpace` (compact, zero-dimensional, $T_0$).
3. **Hierarchy, Hochster's theorem, and Stone equivalences**: the chain `T1Space → TThreeQuarterSpace → THalfSpace → TQuarterSpace → T0Space`, equivalence `TQuarterSpace ↔ TFSpace`, `TopologicalSpace.t2Space_iff_t1Space_and_quasiHausdorffSpace`, spectrality of finite $T_0$ spaces (`Finite.spectralSpace`), Hochster's theorem that every spectral space is quasi-Hausdorff (`SpectralSpace.quasiHausdorffSpace`, proved directly via compactness of `WithConstructibleTopology X`), Hausdorffness of $T_1$ spectral spaces (`SpectralSpace.t2Space_of_t1Space`), the six-way zero-dimensional separation equivalence (`ZeroDimensionalSpace.separation_tfae`), and the six-way Stone--spectral equivalence (`TopologicalSpace.isStoneSpace_spectral_tfae`, including the $T_{1\frac{1}{2}}$ compact-closed condition).
4. **Concrete witnesses**: Sierpiński space (`Prop`), the cofinite topology on $\mathbb{N}$ (`CofiniteTopology ℕ`), the discrete two-point space `Bool`, and explicit countable and finite counterexamples separating $T_0$, $T_{\frac{1}{4}}$, $T_{\frac{1}{2}}$, $T_{\frac{3}{4}}$, $T_1$, compact-closedness, and $T_2$.

**Main declarations**

- `TopologicalSpace.kerPoint`, `TopologicalSpace.kerPoint_def`, `TopologicalSpace.mem_kerPoint_iff`, `TopologicalSpace.kerPoint_eq_nhds_ker`, `TopologicalSpace.mem_kerPoint_iff_specializes`, `TopologicalSpace.IsKerneledPoint`, `TopologicalSpace.isKerneledPoint_iff_forall_specializes`, `TopologicalSpace.IsIsolatedPoint`, `TopologicalSpace.IsIsolatedPoint.isKerneledPoint`, `TopologicalSpace.IsRegularOpenPoint`, `TopologicalSpace.IsRegularOpenPoint.isIsolatedPoint`, `TopologicalSpace.closedPoints`, `TopologicalSpace.kerneledPoints`, `TopologicalSpace.isolatedPoints`, `TopologicalSpace.regularOpenPoints`, `TopologicalSpace.regularOpenPoints_subset_isolatedPoints`, `TopologicalSpace.isolatedPoints_subset_kerneledPoints`.
- `TopologicalSpace.TQuarterSpace`, `TopologicalSpace.THalfSpace`, `TopologicalSpace.TThreeQuarterSpace`, `TopologicalSpace.SeparatesOpen`, `TopologicalSpace.TFSpace`, `TopologicalSpace.QuasiHausdorffSpace`, `TopologicalSpace.AntiT2Space`, `TopologicalSpace.IsStoneSpace`, together with elementwise and set-equality characterizations and `Homeomorph.*_iff` invariance theorems.
- `TopologicalSpace.tQuarterSpace_iff_tFSpace`, `TopologicalSpace.TQuarterSpace.toT0Space`, `TopologicalSpace.t2Space_iff_t1Space_and_quasiHausdorffSpace`, `TopologicalSpace.antiT2Space_iff_nontrivial_and_irreducibleSpace`, `TopologicalSpace.antiT2Space_iff_irreducibleSpace`, `Finite.spectralSpace`, `SpectralSpace.quasiHausdorffSpace`, `SpectralSpace.t2Space_of_t1Space`, `ZeroDimensionalSpace.separation_tfae`, `TopologicalSpace.IsStoneSpace.spectralSpace`, `TopologicalSpace.isStoneSpace_spectral_tfae`.
- Concrete witnesses on `Prop`, `CofiniteTopology ℕ`, `Bool`, `Option ℕ`, and `Fin 3`.

**Literature-linked results**

- *theorem, exact match* — Equivalence of T_{1/4} and Aull-Thron's T_F axiom, decomposition of T_2 into T_1 and quasi-Hausdorffness, quasi-Hausdorffness of spectral spaces, and Hochster's characterization of Stone spaces as T_1/T_2 spectral spaces. (5 declarations; Aull & Thron 1962; Hochster 1969)

**Sources**: Engelking 1989, *General Topology*; [Goubault-Larrecq 2013](https://doi.org/10.1017/cbo9781139524438), *Non-Hausdorff Topology and Domain Theory*; [Aull & Thron 1962](https://doi.org/10.1016/s1385-7258(62)50003-6), *Separation Axioms Between T0 and T1*; [Levine 1970](https://doi.org/10.1007/bf02843888), *Generalized closed sets in topology*; [Hochster 1969](https://doi.org/10.1090/s0002-9947-1969-0251026-x), *Prime ideal structure in commutative rings*


### Retract-Closed ($\mathrm{RC}$) Spaces

`PaperLib.Topology.Separation.RetractClosed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Separation/RetractClosed.lean) · 27 public theorems · 2 definitions · 501 lines

Flags: states conjecture(s)

This module develops **retract-closed** ($\mathrm{RC}$) topological spaces (`TopologicalSpace.IsRCSpace`), defined by requiring every subset retract (`IsSubsetRetract`) to be closed:

1. **Definition and separation hierarchy**: `IsRCSpace`, the unfolding characterization `isRCSpace_iff`, Hausdorff implies $\mathrm{RC}$ (`instIsRCSpaceOfT2Space`), singletons as subset retracts (`isSubsetRetract_singleton`), and $\mathrm{RC}$ implies $T_1$ (`IsRCSpace.t1Space`, `instT1SpaceOfIsRCSpace`).
2. **Permanence properties**: retract heredity (`IsRCSpace.of_isRetract`, `IsSubsetRetract.isRCSpace`), homeomorphism and `ULift` invariance (`Homeomorph.isRCSpace`, `Homeomorph.isRCSpace_iff`, `ULift.isRCSpace_iff`, `instIsRCSpaceULift`), and closure under indexed and binary disjoint unions (`instIsRCSpaceSigma`, `instIsRCSpaceSum`).
3. **Core theorems**: compact $\mathrm{KC}$-spaces are $\mathrm{RC}$-spaces (`isRCSpace_of_compactSpace_kcSpace`), the diagonal `Set.diagonal X` is a subset retract of `X × X` (`isSubsetRetract_diagonal_prod`), and `X` is Hausdorff if and only if `X × X` is $\mathrm{RC}$ (`t2Space_iff_isRCSpace_prod_self`, `not_isRCSpace_prod_self`).
4. **Cocountable topology**: every compact subset of `WithTopology α (cocountableTopology α)` is finite and hence closed (`kcSpace_cocountableTopology`), whereas for uncountable `α` the cocountable space is not $\mathrm{RC}$ (`not_isRCSpace_cocountable`).
5. **Separating witnesses**: `ℝ` (`isRCSpace_real`), `OnePoint ℚ` (`isRCSpace_onePoint_rat`, separating $\mathrm{RC}$ from $T_2$), `OnePoint ℚ × OnePoint ℚ` (`not_isRCSpace_prod_onePoint_rat`, refuting product closure and separating compact $T_1$ from $\mathrm{RC}$), and `WithTopology ℝ (cocountableTopology ℝ)` (`not_isRCSpace_cocountable_real`, separating $\mathrm{KC}$ from $\mathrm{RC}$).

**Main declarations**

- `TopologicalSpace.IsRCSpace`, `TopologicalSpace.isRCSpace_iff`: retract-closed space mixin class and unfolding equivalence.
- `TopologicalSpace.instIsRCSpaceOfT2Space`, `TopologicalSpace.IsRCSpace.t1Space`, `TopologicalSpace.instT1SpaceOfIsRCSpace`, `TopologicalSpace.isSubsetRetract_singleton`: separation hierarchy $T_2 \implies \mathrm{RC} \implies T_1$.
- `TopologicalSpace.IsRCSpace.of_isRetract`, `TopologicalSpace.IsSubsetRetract.isRCSpace`, `Homeomorph.isRCSpace`, `Homeomorph.isRCSpace_iff`, `ULift.isRCSpace_iff`, `TopologicalSpace.instIsRCSpaceULift`, `TopologicalSpace.instIsRCSpaceSigma`, `TopologicalSpace.instIsRCSpaceSum`: retract, homeomorphism, `ULift`, and disjoint-union permanence.
- `TopologicalSpace.isRCSpace_of_compactSpace_kcSpace`, `TopologicalSpace.ExistsCompactRCSpaceNotKCSpaceConjecture`, `TopologicalSpace.existsCompactRCSpaceNotKCSpaceConjecture_def`, `TopologicalSpace.existsCompactRCSpaceNotKCSpaceConjecture_iff`, `TopologicalSpace.not_existsCompactRCSpaceNotKCSpaceConjecture_iff`, `TopologicalSpace.isSubsetRetract_diagonal_prod`, `TopologicalSpace.not_isRCSpace_prod_self`, `TopologicalSpace.t2Space_iff_isRCSpace_prod_self`: compact $\mathrm{KC}$ sufficiency, the open conjecture on compact $\mathrm{RC}$ non-$\mathrm{KC}$ spaces, and the diagonal product criterion.
- `TopologicalSpace.kcSpace_cocountableTopology`, `TopologicalSpace.not_isRCSpace_cocountable`: $\mathrm{KC}$ property and failure of $\mathrm{RC}$ for uncountable cocountable spaces.
- `TopologicalSpace.isRCSpace_real`, `TopologicalSpace.kcSpace_onePoint_of_firstCountableTopology`, `TopologicalSpace.isRCSpace_onePoint_of_firstCountableTopology`, `TopologicalSpace.isRCSpace_onePoint_rat`, `TopologicalSpace.not_isRCSpace_prod_onePoint_rat`, `TopologicalSpace.not_isRCSpace_cocountable_real`, `TopologicalSpace.exists_nontrivial_isRCSpace_not_t2Space`, `TopologicalSpace.exists_nontrivial_not_isRCSpace`, `TopologicalSpace.exists_nontrivial_kcSpace_not_isRCSpace`, `TopologicalSpace.exists_nontrivial_compact_t1Space_not_isRCSpace`: separating witnesses.

**Literature-linked results**

- *theorem, exact match* — Hierarchy T_2 ⇒ RC ⇒ T_1, every compact KC-space is RC, X is Hausdorff iff X × X is RC, failure of RC on uncountable cocountable spaces, and OnePoint ℚ as a compact RC non-Hausdorff witness. (5 declarations; Bielas & Plewik 2018; Wilansky 1967)
- *conjecture, exact match* — Open problem (Bielas-Plewik 2018; Clontz 2026) asking whether there exists a compact RC-space that is not a KC-space. (1 declaration; Bielas & Plewik 2018; Clontz 2026)

**Sources**: Engelking 1989, *General Topology*; [Steen & Seebach 1978](https://doi.org/10.1007/978-1-4612-6290-9), *Counterexamples in Topology*; [Bielas & Plewik 2018](https://doi.org/10.1007/s40065-018-0233-5), *On RC-spaces*; [Clontz 2026](https://doi.org/10.4064/cm9556-4-2026), *Non-Hausdorff T1 properties*; [Wilansky 1967](https://doi.org/10.1080/00029890.1967.11999950), *Between T1 and T2*


### Regular Open Subsets and Semiregular Separation Axioms

`PaperLib.Topology.Separation.Semiregular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Separation/Semiregular.lean) · 57 public theorems · 4 definitions · 842 lines

This module develops regular open subsets (`TopologicalSpace.IsRegularOpen`) of a topological space together with their interior-closure calculus, introduces semi-Hausdorff (`TopologicalSpace.IsSemiHausdorffSpace`), semiregular (`TopologicalSpace.IsSemiregularSpace`), and $T_{\frac{1}{2} 3}$ (`TopologicalSpace.IsSemiregularT1Space`) spaces as `Prop` mixin classes, establishes regular open basis characterizations (`TopologicalSpace.isSemiregularSpace_tfae`) and permanence under homeomorphisms, open embeddings, binary products, arbitrary `Pi` products, and indexed disjoint unions, proves the separation hierarchy implications connecting $T_1$, semi-Hausdorff, $T_2$, functionally Hausdorff, semiregular, regular, completely regular, $T_{\frac{1}{2} 3}$, $T_3$, and Tychonoff ($T_{3\frac{1}{2}}$) spaces, and exhibits positive and negative witnesses on Euclidean $\mathbb{R}$, Sierpiński space `Prop`, the cofinite topology on $\mathbb{N}$, and the indiscrete topology on $\mathbb{N}$.

**Main declarations**

- `TopologicalSpace.IsRegularOpen`, `TopologicalSpace.isRegularOpen_def`, `TopologicalSpace.isRegularOpen_iff`: regular open subsets $U \subseteq X$ satisfying $\mathrm{int}(\overline{U}) = U$, together with openness, clopen inclusion, interior-closure idempotence, exterior regular openness, finite intersection closure, continuous open map preimages, homeomorphism transport, product closure, and interval witnesses (`TopologicalSpace.isRegularOpen_Ioo`, `TopologicalSpace.isRegularOpen_Ioo_zero_one`, `TopologicalSpace.not_isRegularOpen_Ioo_union_Ioo`).
- `TopologicalSpace.IsSemiHausdorffSpace`, `TopologicalSpace.isSemiHausdorffSpace_iff`, `TopologicalSpace.IsSemiregularSpace`, `TopologicalSpace.isSemiregularSpace_iff`, `TopologicalSpace.IsSemiregularT1Space`, `TopologicalSpace.isSemiregularT1Space_iff`: mixin classes for semi-Hausdorff ($T_{\frac{1}{2} 2}$), semiregular ($\frac{1}{2}R$), and $T_{\frac{1}{2} 3}$ topological spaces.
- `TopologicalSpace.isSemiHausdorffSpace_iff_exists_isRegularOpen`, `TopologicalSpace.t2Space_iff_exists_disjoint_isRegularOpen`, `TopologicalSpace.isFunctionallyHausdorff_iff_exists_continuous_Icc`, `TopologicalSpace.isSemiregularSpace_iff_exists_isRegularOpen`, `TopologicalSpace.isSemiregularSpace_iff_hasBasis_isRegularOpen`, `TopologicalSpace.isSemiregularSpace_iff_isTopologicalBasis_isRegularOpen`, `TopologicalSpace.isSemiregularSpace_tfae`: regular open separation, $[0, 1]$-valued functional Hausdorffness, and the four-way equivalence between semiregularity and regular open neighborhood/topological bases.
- `Homeomorph.isSemiHausdorffSpace_iff`, `Homeomorph.isSemiregularSpace_iff`, `Homeomorph.isSemiregularT1Space_iff`, `Topology.IsOpenEmbedding.isSemiHausdorffSpace`, `Topology.IsOpenEmbedding.isSemiregularSpace`, `Topology.IsOpenEmbedding.isSemiregularT1Space`, `TopologicalSpace.instIsSemiHausdorffSpaceProd`, `TopologicalSpace.instIsSemiregularSpaceProd`, `TopologicalSpace.instIsSemiregularT1SpaceProd`, `TopologicalSpace.instIsSemiHausdorffSpacePi`, `TopologicalSpace.instIsSemiregularSpacePi`, `TopologicalSpace.instIsSemiregularT1SpacePi`, `TopologicalSpace.instIsSemiHausdorffSpaceSigma`, `TopologicalSpace.instIsSemiregularSpaceSigma`, `TopologicalSpace.instIsSemiregularT1SpaceSigma`: permanence under homeomorphisms, open embeddings, binary and arbitrary products, and disjoint unions.
- `TopologicalSpace.IsSemiHausdorffSpace.t1Space`, `TopologicalSpace.instIsSemiHausdorffSpaceOfT2Space`, `TopologicalSpace.isSemiHausdorffSpace_of_t2Space`, `TopologicalSpace.IsFunctionallyHausdorff.isSemiHausdorffSpace`, `TopologicalSpace.isFunctionallyHausdorff_of_t35Space`, `TopologicalSpace.instIsSemiregularSpaceOfRegularSpace`, `TopologicalSpace.isSemiregularSpace_of_regularSpace`, `TopologicalSpace.instIsSemiHausdorffSpaceOfIsSemiregularT1Space`, `TopologicalSpace.IsSemiregularT1Space.isSemiHausdorffSpace`, `TopologicalSpace.instIsSemiregularT1SpaceOfT3Space`, `TopologicalSpace.isSemiregularT1Space_of_t3Space`: implications in the semiregular separation hierarchy.
- `TopologicalSpace.isSemiHausdorffSpace_real`, `TopologicalSpace.isSemiregularSpace_real`, `TopologicalSpace.isSemiregularT1Space_real`, `TopologicalSpace.not_isSemiHausdorffSpace_prop`, `TopologicalSpace.not_isSemiregularSpace_prop`, `TopologicalSpace.not_isSemiregularT1Space_prop`, `TopologicalSpace.interior_closure_eq_univ_of_mem_nhds_cofiniteTopology`, `TopologicalSpace.not_isSemiHausdorffSpace_cofiniteTopology_nat`, `TopologicalSpace.not_isSemiregularSpace_cofiniteTopology_nat`, `TopologicalSpace.not_isSemiregularT1Space_cofiniteTopology_nat`, `TopologicalSpace.completelyRegularSpace_of_indiscreteTopology`, `TopologicalSpace.isSemiregularSpace_withTopology_top_nat`, `TopologicalSpace.not_isSemiregularT1Space_withTopology_top_nat`: Euclidean, Sierpiński, cofinite, and indiscrete separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Interior-closure idempotence and finite-intersection stability of regular open sets, regular-open characterization of Hausdorffness, basis characterizations of semiregular spaces, and regularity implies semiregularity. (5 declarations; Stone 1937; Porter & Woods 1988; Bourbaki 1966)

**Sources**: [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Porter & Woods 1988](https://doi.org/10.1007/978-1-4612-3712-9), *Extensions and Absolutes of Hausdorff Spaces*; Engelking 1989, *General Topology*; [Stone 1937](https://doi.org/10.1090/s0002-9947-1937-1501905-7), *Applications of the theory of Boolean rings to general topology*


### Strongly Zero-Dimensional Spaces, Extremal Disconnectedness, and $C^*$-Embeddings

`PaperLib.Topology.Separation.StronglyZeroDimensional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Separation/StronglyZeroDimensional.lean) · 21 public theorems · 1 definitions · 462 lines

This module develops strongly zero-dimensional topological spaces (`TopologicalSpace.IsStronglyZeroDimensional`), their relation to zero-dimensionality and extremal disconnectedness, permanence of extremal disconnectedness under dense embeddings and Stone--Čech compactifications (building on `IsOpen.extremallyDisconnected` from `PaperLib.Topology.Algebra.Group.ExtremallyDisconnected`), inheritance of strong zero-dimensionality along $C^*$-embedded subsets (`TopologicalSpace.IsCStarEmbedded`, from `PaperLib.Topology.Separation.ZEmbedded`), and examples and non-examples.

**Main declarations**

- `TopologicalSpace.IsStronglyZeroDimensional`, `TopologicalSpace.isStronglyZeroDimensional_iff`, `TopologicalSpace.isStronglyZeroDimensional_iff_forall_zeroSet`, `TopologicalSpace.IsStronglyZeroDimensional.of_discreteTopology`, `TopologicalSpace.IsStronglyZeroDimensional.zeroDimensionalSpace_of_completelyRegularSpace`, `TopologicalSpace.IsStronglyZeroDimensional.zeroDimensionalSpace`, `Homeomorph.isStronglyZeroDimensional_iff`: strongly zero-dimensional spaces and basic API.
- `TopologicalSpace.IsStronglyZeroDimensional.of_extremallyDisconnected`, `IsDenseInducing.extremallyDisconnected_domain`, `IsDenseEmbedding.extremallyDisconnected_domain`, `TopologicalSpace.extremallyDisconnected_stoneCech_iff`, `StoneCech.extremallyDisconnected_nat`, `StoneCech.isStronglyZeroDimensional_nat`: extremal disconnectedness transfer and Stone--Čech corollaries.
- `TopologicalSpace.IsCStarEmbedded.of_isClosed`, `TopologicalSpace.isCStarEmbedded_range_stoneCechUnit`, `TopologicalSpace.IsCStarEmbedded.isStronglyZeroDimensional`, `TopologicalSpace.IsStronglyZeroDimensional.stoneCech`, `TopologicalSpace.IsStronglyZeroDimensional.of_compactSpace_zeroDimensionalSpace`, `TopologicalSpace.isStronglyZeroDimensional_stoneCech_iff`, `TopologicalSpace.isStronglyZeroDimensional_iff_zeroDimensionalSpace_stoneCech`: $C^*$-embeddings, heredity, and the Stone--Čech characterization of strong zero-dimensionality.
- `TopologicalSpace.not_isStronglyZeroDimensional_of_preconnectedSpace`, `Bool.isStronglyZeroDimensional`, `Int.isStronglyZeroDimensional`, `Real.not_isStronglyZeroDimensional`: examples and non-examples.

**Literature-linked results**

- *theorem, exact match* — Strong zero-dimensionality implies zero-dimensionality on Tychonoff spaces, inheritance along C*-embedded subsets, extremal disconnectedness of βℕ, and equivalence with zero-dimensionality of the Stone-Čech compactification βX. (5 declarations; Engelking 1989; Gillman & Jerison 1960)

**Sources**: Engelking 1989, *General Topology*; [Gillman & Jerison 1960](https://doi.org/10.1007/978-1-4615-7819-2), *Rings of Continuous Functions*


### Ultraspaces and the Steiner–Fröhlich Representation of $T_1$ Topologies

`PaperLib.Topology.Separation.Ultraspace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Separation/Ultraspace.lean) · 30 public theorems · 2 definitions · 456 lines

This module develops the theory of **ultraspaces** (maximal non-discrete topologies, or atoms of `TopologicalSpace X` in Mathlib's coarser-is-larger lattice order) and the **Steiner–Fröhlich representation theorem** for $T_1$ topologies under standard Lean axioms, following G. Fröhlich (1964) and A. K. Steiner (1966).

**Main declarations**

- `TopologicalSpace.ultraspace`: the ultraspace topology attached to a basepoint `x : X` and an ultrafilter `U : Ultrafilter X`, with open sets `{S : Set X | x ∈ S → S ∈ U}`.
- `TopologicalSpace.ultraspace_def`, `TopologicalSpace.isOpen_ultraspace_iff`, `TopologicalSpace.isClosed_ultraspace_iff`, `TopologicalSpace.isClosed_ultraspace_iff_mem_imp`, `TopologicalSpace.isOpen_singleton_ultraspace_of_ne`, `TopologicalSpace.isOpen_singleton_ultraspace_self_iff`, `TopologicalSpace.ultraspace_pure_self`, `TopologicalSpace.ultraspace_eq_bot_iff`, `TopologicalSpace.nhds_ultraspace_eq`, `TopologicalSpace.nhds_ultraspace_eq_pure_of_ne`, `TopologicalSpace.ultraspace_le_iff`: complete structural API for ultraspaces.
- `TopologicalSpace.eq_bot_or_eq_ultraspace_of_le`, `TopologicalSpace.bot_lt_ultraspace_of_ne_pure`, `TopologicalSpace.bot_lt_ultraspace_of_le_cofinite`, `TopologicalSpace.isAtom_ultraspace_of_ne_pure`, `TopologicalSpace.isAtom_ultraspace_of_le_cofinite`: atom property in `TopologicalSpace X`.
- `TopologicalSpace.IsFreeUltraspace`, `TopologicalSpace.isFreeUltraspace_def`, `TopologicalSpace.isFreeUltraspace_iff`, `TopologicalSpace.isFreeUltraspace_ultraspace_iff`, `TopologicalSpace.t1Space_ultraspace_of_le_cofinite`, `TopologicalSpace.t2Space_ultraspace_of_le_cofinite`, `TopologicalSpace.T1Space.of_isFreeUltraspace`, `TopologicalSpace.T2Space.of_isFreeUltraspace`, `TopologicalSpace.finite_not_isOpen_singleton_of_sSup_finite_ultraspace`, `TopologicalSpace.finite_not_isOpen_singleton_of_sSup_finite_isFreeUltraspace`: free ultraspaces, Hausdorff separation, and finite suprema.
- `TopologicalSpace.eq_sSup_ultraspace`, `TopologicalSpace.eq_sSup_isFreeUltraspace_of_t1Space`, `TopologicalSpace.t1Space_iff_eq_sSup_isFreeUltraspace`, `TopologicalSpace.nonempty_isFreeUltraspace_le_cofinite`, `TopologicalSpace.nonempty_isFreeUltraspace_le_cofiniteTopology_nat`: the Steiner–Fröhlich representation of $T_1$ topologies as suprema of free ultraspaces, together with non-vacuity witnesses for `TopologicalSpace.cofinite` on any infinite type and on `ℕ`.

**Literature-linked results**

- *theorem, exact match* — Atomicity of non-principal ultraspaces in the lattice of topologies, Hausdorffness of free ultraspaces, coatimistic/atomic representation of every topology as a supremum of ultraspaces, and the Steiner-Fröhlich characterization of T_1 topologies via free ultraspaces. (4 declarations; Steiner 1966)

**Sources**: [Comfort & Negrepontis 1974](https://doi.org/10.1007/978-3-642-65780-1), *The Theory of Ultrafilters*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Steiner 1966](https://doi.org/10.1090/s0002-9947-1966-0190893-2), *The Lattice of Topologies: Structure and Complementation*


### $C^*$-Embedded and $z$-Embedded Subspaces and Continuum-Discrete Obstructions

`PaperLib.Topology.Separation.ZEmbedded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Separation/ZEmbedded.lean) · 44 public theorems · 2 definitions · 602 lines

This module develops the Gillman--Jerison and Blair--Hager extension classes of $C^*$-embedded (`TopologicalSpace.IsCStarEmbedded`) and $z$-embedded (`TopologicalSpace.IsZEmbedded`) subsets of topological spaces together with Jones's and Mack's continuum-discrete obstructions:

1. **Zero-set trace API and pseudometric zero sets**: subspace trace stability for `TopologicalSpace.zeroSets` (`preimage_subtype_mem_zeroSets`) and equality of zero sets and closed sets in pseudometric spaces (`IsClosed.mem_zeroSets`, `mem_zeroSets_iff_isClosed`).
2. **Extension hierarchy and real witnesses**: clopen and homeomorphism invariance, bounded Tietze (`IsClosed.isCStarEmbedded`), clamping (`IsCStarEmbedded.isZEmbedded`), transitivity across $t \subseteq s \subseteq X$, universal $z$-embeddedness in pseudometric spaces, and interval witnesses $[0, 1]$ ($C^*$-embedded) vs. $(0, 1)$ ($z$-embedded yet not $C^*$-embedded in $\mathbb{R}$).
3. **Jones and Mack continuum-discrete obstructions**: `#C(X, ℝ) ≤ 𝔠` and `#(zeroSets X) ≤ 𝔠` on separable spaces, discrete power-set zero sets, non-$z$-embeddedness of discrete subsets of size $\ge \mathfrak{c}$, Jones's obstruction to `NormalSpace X`, Mack's separation-free obstruction to `CountablyParacompactSpace X`, and an explicit separable $T_0$ witness on `Option ℝ`.

**Main declarations**

- `TopologicalSpace.IsCStarEmbedded`, `TopologicalSpace.isCStarEmbedded_def`, `TopologicalSpace.isCStarEmbedded_iff`, `TopologicalSpace.IsZEmbedded`, `TopologicalSpace.isZEmbedded_def`, `TopologicalSpace.isZEmbedded_iff`, `TopologicalSpace.isZEmbedded_iff_forall_continuousMap`, `TopologicalSpace.isZEmbedded_iff_surjective_preimage`: $C^*$-embedded and $z$-embedded subsets.
- `TopologicalSpace.isCStarEmbedded_empty`, `TopologicalSpace.isCStarEmbedded_univ`, `TopologicalSpace.isZEmbedded_empty`, `TopologicalSpace.isZEmbedded_univ`, `Homeomorph.isCStarEmbedded_preimage_iff`, `Homeomorph.isCStarEmbedded_image_iff`, `Homeomorph.isZEmbedded_preimage_iff`, `Homeomorph.isZEmbedded_image_iff`: boundary cases and homeomorphism invariance.
- `IsClosed.isCStarEmbedded`, `TopologicalSpace.IsCStarEmbedded.isZEmbedded`, `IsClosed.isZEmbedded`, `IsClopen.isCStarEmbedded`, `IsClopen.isZEmbedded`, `TopologicalSpace.IsCStarEmbedded.trans`, `TopologicalSpace.IsZEmbedded.trans`, `TopologicalSpace.isZEmbedded_of_pseudoMetricSpace`: extension hierarchy and transitivity.
- `TopologicalSpace.isCStarEmbedded_Icc_real`, `TopologicalSpace.isZEmbedded_Icc_real`, `TopologicalSpace.isZEmbedded_Ioo_real`, `TopologicalSpace.not_isCStarEmbedded_Ioo_real`, `TopologicalSpace.exists_isZEmbedded_not_isCStarEmbedded_real`: real interval witnesses.
- `TopologicalSpace.card_continuousMap_real_le_continuum`, `TopologicalSpace.card_zeroSets_le_continuum`, `TopologicalSpace.zeroSets_eq_univ_of_discreteTopology`, `TopologicalSpace.not_isZEmbedded_of_isDiscrete_continuum_le`, `TopologicalSpace.not_isZEmbedded_of_isDiscrete_card_eq_continuum`, `TopologicalSpace.not_normalSpace_of_separable_isClosed_isDiscrete_continuum_le`, `TopologicalSpace.not_normalSpace_of_separable_isClosed_isDiscrete_card_eq_continuum`, `TopologicalSpace.not_countablyParacompactSpace_of_separable_isClosed_isDiscrete_continuum_le`, `not_countablyParacompactSpace_of_separable_isClosed_isDiscrete_card_eq_continuum`, `TopologicalSpace.exists_separable_t0_isClosed_isDiscrete_card_eq_continuum`: Jones and Mack continuum-discrete obstructions and concrete witness.

**Literature-linked results**

- *theorem, exact match* — Equality of zero sets and closed sets in pseudometric spaces, Tietze C*-embeddedness of closed subsets in normal spaces, universal z-embeddedness in pseudometric spaces, (0,1) ⊂ ℝ as z-embedded but not C*-embedded, and Jones's / Mack's continuum-discrete obstructions to normality and countable paracompactness. (7 declarations; Blair & Hager 1974; Gillman & Jerison 1960; Engelking 1989)

**Sources**: [Gillman & Jerison 1960](https://doi.org/10.1007/978-1-4615-7819-2), *Rings of Continuous Functions*; Engelking 1989, *General Topology*; [Blair & Hager 1974](https://doi.org/10.1007/bf01189255), *Extensions of zero-sets and of real-valued functions*; [Mandelker 1969](https://doi.org/10.2140/pjm.1969.28.615), *F′-spaces andz-embedded subspaces*


