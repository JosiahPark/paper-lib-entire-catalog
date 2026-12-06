# Baire

Area `PaperLib.Topology.Baire` of DeepMind's PaperLib: 43 modules, 1,578 public theorems, 229 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BaireClassOne` | 55 | Baire Class One Maps and Osgood's Theorems |
| `BanachCategory` | 60 | Banach's Category Theorem, the Meagre Kernel, and Scheeffer–Kuratowski Category Support |
| `BanachMazurGame` | 24 | Banach–Mazur Games for Comeagre Sets and Metric Open-Ball Strategies |
| `CantorBaireStationary` | 37 | Cantor–Baire Stationary Principle and Discontinuity Loci |
| `CantorCubeIdeal` | 30 | Critical and Block-Avoidance Ideals on Cantor Cubes |
| `CategoryBase` | 72 | Category Bases |
| `CategoryQuantifier` | 41 | Baire Decomposition, Multi-Translate Overlap, and the Category Quantifier |
| `ChoquetGame` | 32 | Choquet and Banach–Mazur Topological Games |
| `CompactSuslinCategory` | 29 | Baire Category Theorem for Compact Suslin Spaces under Martin's Axiom |
| `CountableFMetric` | 27 | Countable Sum F-Metrics, Cofinal Seminorm Towers, and Topological Vector Space Structure |
| `DevelopabilityBaire` | 64 | Developability Number, Novák Number, and CDP-Baire Spaces |
| `DiagonalBaire` | 39 | $\Delta(\mathfrak{Q})$-Baire and $\Delta(\mathfrak{Q})$-Nonmeager Spaces |
| `DiagonalBaireFamily` | 44 | $\Delta(\mathcal{P}; \mathfrak{Q})$-Baire and |
| `GDeltaSigma` | 4 | Topological Invariance of $G_{\delta\sigma}$ Sets |
| `Lavrentiev` | 5 | Kuratowski's and Lavrentiev's $G_\delta$-Extension Theorems |
| `LebesgueHausdorff` | 22 | The Transfinite Lebesgue–Hausdorff–Jayne Theorem and Concrete Separation Witnesses |
| `Mycielski` | 14 | Generalized $\sigma$-Cantor Mycielski Theorem and Dense Independent Sets |
| `Namioka` | 12 | Namioka's Joint Continuity Theorem |
| `NormalSquareFunctor` | 45 | Partible Relation Families, P-Automorphisms, and Normal Square Functors |
| `Pettis` | 96 | Pettis's Theorem, Baire-Measurable Subgroups, and Automatic Continuity |
| `PiCompatible` | 41 | $\pi$-Compatible Topologies and Admissible Extensions |
| `PolishGroupExtension` | 5 | Polish Group Open Mapping Theorem and Splitting of Central Circle Extensions |
| `PolishGroupMetric` | 3 | Kelley–Urysohn Two-Sided Complete Metric on Polish Topological Groups |
| `ProductBaire` | 10 | Banach Category Baire Kernel, White's Product Baire Theorem, and Calbrix–Troallic's Theorem |
| `PseudoComplete` | 54 | Oxtoby Pseudo-Completeness, Feebly Open Maps, and Aarts–Lutzer Invariance |
| `Pseudocomplete` | 40 | Pseudocomplete Spaces, Oxtoby's Product Theorem, and Complete Uniformities |
| `Quasicontinuous` | 44 | Quasiopen Sets, Quasicontinuous Maps, and Selections of Irreducible Surjections |
| `RegularOpen` | 95 | Complete Boolean Algebra of Regular Open Sets and Sikorski–Loomis Baire Isomorphism |
| `ResolvableSpace` | 27 | Resolvable, Irresolvable, and Strongly Irresolvable Spaces |
| `SemiNbhdDiag` | 121 | Semi-Neighborhoods of the Diagonal and Relation Family Operators |
| `SemiregularCDPBaire` | 20 | Semiregular Characterizations and Diagonal Section Properties of CDP Spaces |
| `SigmaDiscreteFamily` | 44 | $\sigma$-Discrete Set Families, Hansell's Borel Union Theorems, and Stone--Montgomery Refinements |
| `SigmaDiscreteMap` | 33 | Hansell Function Bases, Normed-Space Uniform Limits, and the Fosgerau--Rogers and Stegall Criteria |
| `SigmaProduct` | 50 | Local-to-Global Residuality, Open Surjections, Hereditarily Baire Spaces, and $\Sigma$-Products |
| `SiskakiUnbounded` | 9 | Siskaki and Nestoridis–Thirios Generic Unboundedness Theorems |
| `SorgenfreyBaire` | 9 | Hereditarily Baire Property of the Sorgenfrey Line |
| `StrongChoquet` | 16 | Strong Choquet Topological Games and Strong Choquet Spaces |
| `TopologicalGames` | 21 | Generalized Banach--Mazur Games, Open-Dense Games, and Sequential Classes |
| `TransfiniteBorel` | 55 | Transfinite Borel Hierarchy, Subspace Trace Invariance, and the Perfectly Normal Bridge |
| `TransfiniteClasses` | 40 | Transfinite Baire Function Classes and Ambiguous Set Indicators |
| `Typical` | 12 | Baire Typicality and Residual Sets |
| `VectorSpace` | 24 | Baire Category and Baire Class One Maps on Topological Vector Spaces |
| `ZeroSetHierarchy` | 53 | Transfinite Baire Zero-Set Hierarchy and Kuratowski–Srivastava Separation |

### Baire Class One Maps and Osgood's Theorems

`PaperLib.Topology.Baire.BaireClassOne` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Baire/BaireClassOne.lean) · 55 public theorems · 1 definitions · 960 lines

This module develops pointwise metric oscillation, Baire class one maps (`IsBaireClassOne`), Baire's generic continuity theorem, and Osgood's local boundedness and generic equicontinuity theorems:

1. **Oscillation semicontinuity and $G_\delta$ loci**: upper semicontinuity of `oscillationWithin` and `oscillation`, open strict sublevel sets, and $G_\delta$ zero-oscillation continuity loci.
2. **Baire class one maps (`IsBaireClassOne`)**: sequential pointwise limits of continuous maps, with composition, indexed product (`pi`), binary pairing (`prodMk`), lattice (`sup`/`inf`), and algebraic closure (`mul`/`add`, `inv`/`neg`, `div`/`sub`, `smul`/`vadd`).
3. **Baire's generic continuity and measurability**: $F_\sigma$ open preimages, Baire and Borel measurability, and unconditional comeagre (`∈ residual X`) continuity loci into `PseudoMetrizableSpace` targets (dense $G_\delta$ when `[BaireSpace X]`).
4. **Osgood's theorems**: open comeagre (dense on Baire spaces) local boundedness for pointwise bounded continuous families, metric invariance of `EquicontinuousAt` for convergent sequences, and comeagre $G_\delta$ `EquicontinuousAt` loci for pointwise convergent continuous sequences.
5. **Separation witnesses**: `{0}`-indicator on `ℝ`, Dirichlet's rational indicator on `ℝ`, and an explicit finite-sum Baire class one map `ℚ → ℝ` with empty `ContinuousAt` locus.

**Main declarations**

- `isOpen_setOf_oscillationWithin_lt`, `isOpen_setOf_oscillation_lt`, `upperSemicontinuous_oscillationWithin`, `upperSemicontinuous_oscillation`, `isClosed_setOf_le_oscillationWithin`, `isClosed_setOf_le_oscillation`, `isGδ_setOf_oscillationWithin_eq_zero`, `isGδ_setOf_oscillation_eq_zero`, `inter_setOf_oscillationWithin_eq_zero`, `setOf_oscillation_eq_zero`.
- `IsBaireClassOne`, `isBaireClassOne_def`, `isBaireClassOne_iff`, `Continuous.isBaireClassOne`, `isBaireClassOne_const`, `isBaireClassOne_id`, `isBaireClassOne_id'`, `IsBaireClassOne.comp_continuous`, `Continuous.comp_isBaireClassOne`, `IsBaireClassOne.pi`, `IsBaireClassOne.prodMk`, `IsBaireClassOne.mul`, `IsBaireClassOne.add`, `IsBaireClassOne.inv`, `IsBaireClassOne.neg`, `IsBaireClassOne.div`, `IsBaireClassOne.sub`, `IsBaireClassOne.smul`, `IsBaireClassOne.vadd`, `IsBaireClassOne.sup`, `IsBaireClassOne.inf`.
- `isGδ_setOf_equicontinuousAt`, `isGδ_setOf_equicontinuousAt_pseudoMetrizable`, `equicontinuousAt_iff_of_tendsto_nat`, `mem_residual_equicontinuousAt_of_tendsto_nat`, `dense_setOf_equicontinuousAt_of_tendsto_nat`, `mem_residual_equicontinuousAt_pseudoMetrizable`, `dense_setOf_equicontinuousAt_pseudoMetrizable`.
- `IsBaireClassOne.exists_isClosed_iUnion_eq_preimage`, `IsBaireClassOne.baireMeasurableSet_preimage`, `IsBaireClassOne.measurable`, `IsBaireClassOne.borel_measurable`, `IsBaireClassOne.mem_residual_continuousAt`, `IsBaireClassOne.eventually_residual_continuousAt`, `IsBaireClassOne.dense_setOf_continuousAt`, `IsBaireClassOne.nonempty_setOf_continuousAt`.
- `Metric.isOpen_setOf_exists_nhds_isBounded_iUnion_image`, `Metric.mem_residual_setOf_exists_nhds_isBounded_iUnion_image`, `Metric.dense_setOf_exists_nhds_isBounded_iUnion_image`, `Metric.isOpen_setOf_exists_nhds_forall_dist_le`, `Metric.mem_residual_setOf_exists_nhds_forall_dist_le`, `Metric.dense_setOf_exists_nhds_forall_dist_le`.
- `isBaireClassOne_indicator_singleton_zero`, `not_continuousAt_indicator_singleton_zero`, `not_continuous_indicator_singleton_zero`, `exists_isBaireClassOne_not_continuous_real`, `measurable_indicator_rat_range`, `not_isBaireClassOne_indicator_rat_range`, `exists_not_isBaireClassOne_real`, `exists_isBaireClassOne_rat_real_continuousAt_empty`.

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Oxtoby 1980](https://doi.org/10.1007/978-1-4684-9339-9), *Measure and Category*; Engelking 1989, *General Topology*; [Srivastava 1998](https://doi.org/10.1007/b98956), *A Course on Borel Sets*


### Banach's Category Theorem, the Meagre Kernel, and Scheeffer–Kuratowski Category Support

`PaperLib.Topology.Baire.BanachCategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Baire/BanachCategory.lean) · 60 public theorems · 3 definitions · 709 lines

This module develops locally meagre subsets of an arbitrary topological space, proves Banach's category theorem asserting that arbitrary unions of open meagre sets are meagre without any countability hypothesis on the index family, deduces the relative Banach category theorem identifying locally meagre sets with meagre sets, introduces the open meagre kernel (`meagreInterior`) and Scheeffer–Kuratowski category support (`meagreSupport`) together with their regular-open, Boolean, and residual-congruence calculus, establishes the six-way Baire category characterization (`baireSpace_tfae`), and exhibits domain-authentic positive and negative category witnesses on Euclidean $\mathbb{R}$ and the rational space $\mathbb{Q}$.

**Main declarations**

- `IsLocallyMeagre`, `isLocallyMeagre_def`, `isLocallyMeagre_iff`, `isLocallyMeagre_iff_exists_isOpen`, `isLocallyMeagre_empty`, `IsLocallyMeagre.mono`, `IsLocallyMeagre.union`, `IsMeagre.isLocallyMeagre`: locally meagre subsets $s \subseteq X$ admitting a relatively meagre neighborhood at every point of $s$, together with monotonicity, finite-union closure, and global-to-local implication.
- `isMeagre_sUnion_of_isOpen`, `isMeagre_iUnion_of_isOpen`, `isMeagre_biUnion_of_isOpen`, `IsLocallyMeagre.isMeagre`, `isLocallyMeagre_iff_isMeagre`: Banach's category theorem for arbitrary unions of open meagre sets and the relative Banach category theorem identifying locally meagre sets with meagre sets in every topological space.
- `meagreInterior`, `meagreInterior_def`, `mem_meagreInterior_iff`, `isOpen_meagreInterior`, `isMeagre_meagreInterior_inter`, `subset_meagreInterior_of_isOpen`, `meagreInterior_eq_univ_iff`, `meagreInterior_empty`, `meagreInterior_antitone`, `meagreInterior_union`, `meagreInterior_congr`, `isRegularOpen_meagreInterior`: the open meagre kernel $\bigcup \{U \subseteq X \mid U \text{ open and } U \cap s \text{ meagre}\}$, its meagreness on $s$, maximality among open sets meeting $s$ in a meagre set, regular openness, and invariance under residual eventual equality `=ᵇ`.
- `meagreSupport`, `meagreSupport_def`, `mem_meagreSupport_iff`, `isClosed_meagreSupport`, `isMeagre_diff_meagreSupport`, `meagreSupport_eq_empty_iff`, `meagreSupport_mono`, `meagreSupport_empty`, `meagreSupport_subset_closure`, `meagreSupport_union`, `meagreSupport_idem`, `meagreSupport_congr`, `closure_interior_meagreSupport_eq`, `meagreSupport_residualEq_of_isOpen`: the Scheeffer–Kuratowski category support $(\mathrm{meagreInterior}(s))^c$ consisting of points at which $s$ is locally of second category, its operator idempotence $\mathrm{meagreSupport}(\mathrm{meagreSupport}(s)) = \mathrm{meagreSupport}(s)$ and regular-closed identity $\overline{\mathrm{int}(\mathrm{meagreSupport}(s))} = \mathrm{meagreSupport}(s)$, additivity over binary unions, and congruence under `=ᵇ`.
- `baireSpace_tfae`, `baireSpace_iff_forall_isOpen_nonempty_not_isMeagre`, `baireSpace_iff_forall_isMeagre_interior_eq_empty`, `baireSpace_iff_forall_mem_residual_dense`, `baireSpace_iff_meagreInterior_univ`, `baireSpace_iff_meagreSupport_univ`: category characterizations of `BaireSpace X` via nonempty open sets, interiors of meagre sets, density of residual sets, vanishing of `meagreInterior Set.univ`, and full category support `meagreSupport Set.univ = Set.univ`.
- `isMeagre_range_ratCast_real`, `isLocallyMeagre_range_ratCast_real`, `meagreInterior_range_ratCast_real`, `meagreSupport_range_ratCast_real`, `not_isMeagre_Ioo_zero_one_real`, `not_isLocallyMeagre_Ioo_zero_one_real`, `meagreSupport_Ioo_real`, `meagreSupport_Ioo_zero_one_real`, `meagreInterior_Ioo_real`, `meagreInterior_Ioo_zero_one_real`, `meagreInterior_univ_real`, `meagreSupport_univ_real`, `exists_nontrivial_isLocallyMeagre`, `exists_nontrivial_not_isLocallyMeagre`, `isMeagre_univ_rat`, `not_baireSpace_rat`, `meagreInterior_univ_rat`, `meagreSupport_univ_rat`: domain-authentic category witnesses on $\mathbb{R}$ and $\mathbb{Q}$.

**Sources**: [Oxtoby 1980](https://doi.org/10.1007/978-1-4684-9339-9), *Measure and Category*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54002), *Elements of Mathematics. General Topology. Part 2*; [Banach 1930](https://doi.org/10.4064/fm-16-1-395-398), *Théorème sur les ensembles de première catégorie*


### Banach–Mazur Games for Comeagre Sets and Metric Open-Ball Strategies

`PaperLib.Topology.Baire.BanachMazurGame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Baire/BanachMazurGame.lean) · 24 public theorems · 7 definitions · 643 lines

This module formalizes the Banach–Mazur game $G^{**}(H)$ for an arbitrary target subset $H$ of a topological space $T$, building directly on `TopologicalSpace.ChoquetPlayerTwoStrategy` from `PaperLib.Topology.Baire.ChoquetGame`. Players I and II alternate nonempty open sets $U_0 \supseteq V_0 \supseteq U_1 \supseteq V_1 \supseteq \cdots$, and Player II wins for $H$ when $\bigcap_{n \in \mathbb{N}} V_n \subseteq H$. We prove the Oxtoby–Kechris theorem characterizing residual (comeagre) sets $H \in \mathcal{R}(T)$ by the existence of a winning Player II strategy for $H$, establish its equivalence with the open-ball Banach–Mazur game on any pseudometric space together with a round-indexed ball-strategy criterion, prove the shrinking closed-ball singleton intersection lemma on complete metric spaces, and exhibit nontrivial positive and negative witnesses on $\mathbb{R}$.

**Main declarations**

- `TopologicalSpace.ChoquetPlayerTwoStrategy.IsWinningFor`, `TopologicalSpace.ChoquetPlayerTwoStrategy.isWinningFor_iff_iInter_subset`, `TopologicalSpace.ChoquetPlayerTwoStrategy.IsWinningFor.mono`: Player II winning condition for a target set $H$.
- `TopologicalSpace.HasWinningBanachMazurStrategyII`, `TopologicalSpace.HasWinningBanachMazurStrategyII.mono`: existence of a Player II winning strategy for $H$.
- `TopologicalSpace.mem_residual_iff_hasWinningBanachMazurStrategyII`: Oxtoby–Kechris theorem characterizing comeagre subsets of an arbitrary topological space via Player II strategies.
- `TopologicalSpace.MetricBanachMazurStrategyII`, `TopologicalSpace.MetricBanachMazurStrategyII.IsWinningFor`, `TopologicalSpace.HasWinningMetricBanachMazurStrategyII`: open-ball Banach–Mazur strategies on a pseudometric space.
- `TopologicalSpace.mem_residual_iff_hasWinningMetricBanachMazurStrategyII`, `TopologicalSpace.mem_residual_of_ball_strategy`: equivalence of comeagreness with open-ball winning strategies and round-indexed ball-strategy criterion.
- `Metric.exists_iInter_closedBall_eq_singleton`, `Metric.exists_iInter_ball_eq_singleton_of_closedBall_subset`: shrinking closed-ball singleton intersection lemmas on complete metric spaces.
- `TopologicalSpace.hasWinningBanachMazurStrategyII_compl_singleton_real`, `TopologicalSpace.hasWinningMetricBanachMazurStrategyII_compl_singleton_real`, `TopologicalSpace.not_hasWinningBanachMazurStrategyII_singleton_real`, `TopologicalSpace.not_hasWinningMetricBanachMazurStrategyII_singleton_real`: nontrivial positive and negative witnesses on $\mathbb{R}$.

**Sources**: [Oxtoby 1980](https://doi.org/10.1007/978-1-4684-9339-9), *Measure and Category*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; Engelking 1989, *General Topology*


### Cantor–Baire Stationary Principle and Discontinuity Loci

`PaperLib.Topology.Baire.CantorBaireStationary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Baire/CantorBaireStationary.lean) · 37 public theorems · 2 definitions · 573 lines

This module develops foundational structural results in descriptive set theory and Baire category:

1. **Cantor–Baire Stationary Principle (`TopologicalSpace`)**: in any second-countable topological space `X`, every antitone transfinite family `E : Ordinal → Set X` of closed subsets stabilizes strictly below the first uncountable ordinal `ω₁ = Ordinal.omega 1` (there exists `α < ω₁` such that `E β = E α` for all `α ≤ β < ω₁`), and dually every monotone transfinite family of open subsets stabilizes below `ω₁`. Full-ordinal (`Antitone` / `Monotone`), bounded-ordinal (`< ω₁`), subtype (`{α : Ordinal // α < ω₁}`), and one-step (`α + 1`) formulations are provided.
2. **Metric Discontinuity Locus and Oscillation Stratification (`Metric`)**: for any map `f : X → Y` between pseudometric spaces, the discontinuity set `Metric.discontinuitySet f` coincides with `{x : X | ¬ ContinuousAt f x}` and decomposes as the monotone countable union `⋃ n : ℕ, Metric.oscillationGeSet f n` of closed oscillation threshold sets `Metric.oscillationGeSet f n`, showing that `Metric.discontinuitySet f` is $F_\sigma$ and its complement is $G_\delta$.
3. **Baire Class One Discontinuity Structure (`IsBaireClassOne`)**: for any Baire class one map `f : X → Y` between pseudometric spaces, `Metric.discontinuitySet f` and every threshold set `Metric.oscillationGeSet f n` are unconditionally meagre; when `X` is a Baire space, `interior (Metric.discontinuitySet f) = ∅` and every `Metric.oscillationGeSet f n` has empty interior and is closed nowhere dense.
4. **Examples and Hypothesis Sharpness**: explicit computation of `Metric.discontinuitySet` and `Metric.oscillationGeSet` for constant maps, the `{0}`-indicator on `ℝ`, and Dirichlet's rational indicator on `ℝ`, together with sharpness witnesses on `ℚ` (failing `[BaireSpace X]`) and on discrete `Set.Iio (Ordinal.omega 1)` (failing `[SecondCountableTopology X]`).

**Main definitions**

- `Metric.discontinuitySet`: the metric discontinuity locus of `f : X → Y`, together with `Metric.discontinuitySet_def` and `Metric.mem_discontinuitySet_iff`.
- `Metric.oscillationGeSet`: the `n`-th metric oscillation threshold set of `f : X → Y`, together with `Metric.oscillationGeSet_def` and `Metric.mem_oscillationGeSet_iff`.

**Main results**

- `TopologicalSpace.exists_ordinal_lt_omega1_eq_of_antitoneOn_isClosed`, `TopologicalSpace.exists_ordinal_lt_omega1_eq_of_antitone_isClosed`, `TopologicalSpace.exists_ordinal_lt_omega1_eq_of_monotoneOn_isOpen`, `TopologicalSpace.exists_ordinal_lt_omega1_eq_of_monotone_isOpen`, `TopologicalSpace.exists_lt_omega1_eq_of_antitone_isClosed`, `TopologicalSpace.exists_lt_omega1_eq_of_monotone_isOpen`, `TopologicalSpace.exists_add_one_eq_of_antitone_isClosed`, `TopologicalSpace.exists_add_one_eq_of_monotone_isOpen`: Cantor–Baire stationary principles on second-countable topological spaces.
- `Metric.mem_discontinuitySet_iff_not_continuousAt`, `Metric.discontinuitySet_eq_compl_continuousAt`, `Metric.compl_discontinuitySet_eq_continuousAt`, `Metric.isClosed_oscillationGeSet`, `Metric.monotone_oscillationGeSet`, `Metric.iUnion_oscillationGeSet_eq_discontinuitySet`, `Metric.oscillationGeSet_subset_discontinuitySet`, `Metric.exists_isClosed_iUnion_eq_discontinuitySet`, `Metric.isGδ_compl_discontinuitySet`: metric discontinuity locus and its closed oscillation threshold stratification.
- `IsBaireClassOne.compl_discontinuitySet_mem_residual`, `IsBaireClassOne.isMeagre_discontinuitySet`, `IsBaireClassOne.isMeagre_oscillationGeSet`, `IsBaireClassOne.interior_discontinuitySet_eq_empty`, `IsBaireClassOne.interior_oscillationGeSet_eq_empty`, `IsBaireClassOne.isNowhereDense_oscillationGeSet`, `IsBaireClassOne.dense_compl_discontinuitySet`, `IsBaireClassOne.dense_compl_oscillationGeSet`: category and nowhere-dense structure of discontinuity loci of Baire class one maps.
- `Metric.discontinuitySet_const`, `Metric.oscillationGeSet_const`, `Continuous.discontinuitySet_eq_empty`, `Metric.discontinuitySet_indicator_singleton_zero`, `Metric.oscillationGeSet_indicator_singleton_zero`, `Metric.discontinuitySet_indicator_rat_range`, `Metric.exists_isBaireClassOne_rat_real_discontinuitySet_univ`, `TopologicalSpace.exists_antitone_isClosed_not_stabilizing_lt_omega1`: benchmark discontinuity loci and sharpness witnesses.

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Srivastava 1998](https://doi.org/10.1007/b98956), *A Course on Borel Sets*; Engelking 1989, *General Topology*; [Oxtoby 1980](https://doi.org/10.1007/978-1-4684-9339-9), *Measure and Category*


### Critical and Block-Avoidance Ideals on Cantor Cubes

`PaperLib.Topology.Baire.CantorCubeIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Baire/CantorCubeIdeal.lean) · 30 public theorems · 12 definitions · 740 lines

This module defines the hierarchy of topological and combinatorial ideals on the Cantor cube `κ → Bool` equipped with the product topology: the countable-support cylinder ideal $\tau_\kappa$ (`CantorCube.criticalIdeal`), its countable-set subideal $\tau_\kappa^\diamond$ (`CantorCube.countableCriticalIdeal`), the disjoint-block avoidance ideal $\mathsf{nwd}_\divideontimes(\kappa)$ (`CantorCube.blockIdeal`) generated by avoidance sets of strictly increasing finite block sequences (`CantorCube.DisjointBlockSeq`), and the ideal $\mathsf{nwd}(\kappa)$ (`CantorCube.nowhereDenseIdeal`) of nowhere dense subsets.

**Main declarations**

- `CantorCube.prebasicSet`, `CantorCube.prebasicSet_def`, `CantorCube.mem_prebasicSet_iff`: one-coordinate cylinder sets $\{x \in 2^\kappa \mid x(\alpha) = i\}$.
- `CantorCube.cylinder`, `CantorCube.cylinder_def`, `CantorCube.mem_cylinder_iff`: partial-function cylinders $[f] = \{x \in 2^\kappa \mid \forall \alpha \in A,\, x(\alpha) = f(\alpha)\}$.
- `CantorCube.criticalIdeal`, `CantorCube.criticalIdeal_def`, `CantorCube.cylinder_mem_criticalIdeal`, `CantorCube.countableCriticalIdeal`, `CantorCube.countableCriticalIdeal_def`: the ideals $\tau_\kappa$ and $\tau_\kappa^\diamond$.
- `CantorCube.DisjointBlockSeq`, `CantorCube.avoidBlockSet`, `CantorCube.avoidBlockSet_def`, `CantorCube.mem_avoidBlockSet_iff`, `CantorCube.blockIdeal`, `CantorCube.blockIdeal_def`, `CantorCube.avoidBlockSet_mem_blockIdeal`, `CantorCube.nowhereDenseIdeal`: disjoint-block sequences $\vec{\nu} \in \mathcal{C}_\kappa$, block-avoidance sets $X_{\vec{\nu}}$, the ideal $\mathsf{nwd}_\divideontimes(\kappa)$, and $\mathsf{nwd}(\kappa)$.
- `CantorCube.countableCriticalIdeal_le_criticalIdeal`, `CantorCube.exists_disjointBlockSeq_cylinder_subset`, `CantorCube.criticalIdeal_le_blockIdeal`, `CantorCube.isNowhereDense_avoidBlockSet`, `CantorCube.blockIdeal_le_nowhereDenseIdeal`, `CantorCube.isProper_nowhereDenseIdeal`, `CantorCube.isProper_blockIdeal`: the ideal inclusion chain and properness.
- `CantorCube.countableCriticalIdeal_katetovLe_criticalIdeal`, `CantorCube.criticalIdeal_katetovLe_blockIdeal`, `CantorCube.blockIdeal_katetovLe_nowhereDenseIdeal`: the Katětov reducibility chain.
- `CantorCube.countableCriticalIdeal_nat_katetovLe_nowhereDenseIdeal`, `CantorCube.isProper_criticalIdeal_nat`, `CantorCube.isProper_countableCriticalIdeal_nat`, `CantorCube.evenFalseCylinder_mem_criticalIdeal`, `CantorCube.evenFalseCylinder_mem_blockIdeal`, `CantorCube.isNowhereDense_evenFalseCylinder`, `CantorCube.not_criticalIdeal_le_countableCriticalIdeal_nat`, `CantorCube.not_blockIdeal_le_criticalIdeal_nat`, `CantorCube.not_katetovLe_top_blockIdeal`: non-vacuity and strict separation witnesses on `ℕ`.

**Sources**: [Bartoszyński & Judah 1995](https://openalex.org/W2141123860), *Set Theory: On the Structure of the Real Line*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; Engelking 1989, *General Topology*; [Hrušák 2011](https://doi.org/10.1090/conm/533/10503), *Combinatorics of filters and ideals*


### Category Bases

`PaperLib.Topology.Baire.CategoryBase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Baire/CategoryBase.lean) · 72 public theorems · 15 definitions · 1,380 lines

This module formalizes J. C. Morgan II's theory of category bases (`TopologicalSpace.CategoryBase`), which unifies Baire category in topological spaces, measure-zero ideals, and Marczewski sets within a single axiomatic framework:

1. **Category bases, regions, singular, meager, abundant, and Baire sets**: A category base `(X, 𝒞)` on a nonempty type `X` consists of a family `𝒞 : Set (Set X)` covering `X` whose nonempty members (*regions*) satisfy Morgan's disjoint-family dichotomy. We define regions (`IsRegion`), singular sets (`IsSingular`), meager sets (`IsMeager`), abundant sets (`IsAbundant`), sets abundant everywhere in a region (`IsAbundantEverywhereIn`), Baire sets (`IsBaireSet`), Baire bases (`IsBaireBase`), pseudobases (`IsPseudobase`), local countable pseudobases (`HasCountablePseudobaseOn`), Baire functions (`IsBaireFunction`), and smallness of pairwise disjoint families of regions (`HasSmallDisjointRegions`), together with complete `@[simp, grind =]` / `_def` / `_iff` APIs.
2. **Ideal, $\sigma$-ideal, Fundamental Theorem, and Baire-set structure**: We establish closure of singular sets under subsets and finite unions, $\sigma$-ideal closure of meager sets, union theorems for singular and meager sets supported on pairwise disjoint regions, Morgan's Fundamental Theorem (`CategoryBase.IsAbundant.exists_isAbundantEverywhereIn`), $\sigma$-algebra closure of Baire sets (`CategoryBase.IsBaireSet.iUnion`), the representation $E = (M \setminus F) \cup T$ of Baire sets modulo meager sets (`CategoryBase.IsBaireSet.exists_repr`), non-separability by Baire sets of two sets abundant everywhere in a common region (`CategoryBase.not_baireSeparable_of_isAbundantEverywhereIn`), and Borel preimage measurability of Baire functions (`CategoryBase.IsBaireFunction.isBaireSet_preimage_measurableSet`).
3. **Canonical models**: We instantiate and characterize the discrete category base (`discreteCategoryBase`), the topological open-set category base (`opensCategoryBase`), and the Marczewski perfect-set category base (`marczewskiCategoryBase`).

**Main declarations**

- `TopologicalSpace.CategoryBase`, `TopologicalSpace.CategoryBase.ext`: Morgan category base structure and extensionality.
- `TopologicalSpace.CategoryBase.IsRegion`, `TopologicalSpace.CategoryBase.IsSingular`, `TopologicalSpace.CategoryBase.IsMeager`, `TopologicalSpace.CategoryBase.IsAbundant`, `TopologicalSpace.CategoryBase.IsAbundantEverywhereIn`, `TopologicalSpace.CategoryBase.IsBaireSet`, `TopologicalSpace.CategoryBase.IsBaireBase`, `TopologicalSpace.CategoryBase.IsPseudobase`, `TopologicalSpace.CategoryBase.HasCountablePseudobaseOn`, `TopologicalSpace.CategoryBase.IsBaireFunction`, `TopologicalSpace.CategoryBase.HasSmallDisjointRegions`: core predicates and `@[simp]` API.
- `TopologicalSpace.CategoryBase.IsMeager.iUnion`, `TopologicalSpace.CategoryBase.isSingular_iUnion_of_pairwiseDisjoint`, `TopologicalSpace.CategoryBase.isMeager_iUnion_of_pairwiseDisjoint`, `TopologicalSpace.CategoryBase.IsAbundant.exists_isAbundantEverywhereIn`, `TopologicalSpace.CategoryBase.IsBaireSet.iUnion`, `TopologicalSpace.CategoryBase.IsBaireSet.exists_repr`, `TopologicalSpace.CategoryBase.not_baireSeparable_of_isAbundantEverywhereIn`: $\sigma$-ideal, Fundamental Theorem, $\sigma$-algebra, and non-separability theorems.
- `TopologicalSpace.discreteCategoryBase`, `TopologicalSpace.opensCategoryBase`, `TopologicalSpace.marczewskiCategoryBase`: canonical discrete, topological, and Marczewski category bases.

**Sources**: [Morgan 1990](https://openalex.org/W6983829214), *Point Set Theory*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Morgan 1983](https://doi.org/10.2140/pjm.1983.105.207), *On equivalent category bases*


### Baire Decomposition, Multi-Translate Overlap, and the Category Quantifier

`PaperLib.Topology.Baire.CategoryQuantifier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Baire/CategoryQuantifier.lean) · 41 public theorems · 1 definitions · 797 lines

This module establishes four structural pillars of Baire category and descriptive set theory:

1. **$G_\delta$ kernels of Baire-measurable sets and Borel meagre envelopes**: every meagre set is covered by a countable union of closed nowhere dense sets (hence by a Borel meagre set in any `BorelSpace`), and every `BaireMeasurableSet` decomposes as $G \cup M$ for a $G_\delta$ kernel $G \subseteq s$ and a meagre remainder $M = s \setminus G$ (and dually as $F \setminus M$ for a countable union of closed sets $F \supseteq s$).
2. **Simultaneous multi-translate Piccard--Pettis overlap and progressions**: in any Baire topological group $G$, for every non-meagre `BaireMeasurableSet` $A \subseteq G$ and $k \in \mathbb{N}$, there exists a symmetric open neighborhood $V$ of $1$ such that $A \cap \bigcap_{i : \mathrm{Fin}\, k} u_i \cdot A$ remains non-meagre whenever all $u_i \in V$; consequently, for every $n \in \mathbb{N}$ there is a neighborhood $V \in \mathcal{N}(1)$ such that every $h \in V$ admits $x \in A$ with $x h^j \in A$ for all $j \le n$ (and additively $x + j \cdot h \in A$).
3. **The Novikov--Montgomery category quantifier theorem**: for Borel subsets $D \subseteq X \times Y$ of a Borel space $X$ and a second-countable Baire Borel space $Y$, localized meagreness $\{x \in X \mid \mathrm{IsMeagre}(U \cap D_x)\}$ ($U \subseteq Y$ open), section meagreness, section non-meagreness, and the category quantifier $\{x \in X \mid \forall^b y \in Y,\; (x, y) \in D\}$ are Borel in $X$, with symmetric vertical-section counterparts.
4. **Oxtoby's measure--category decomposition of $\mathbb{R}$ and concrete witnesses**: $\mathbb{R}$ splits into a meagre Borel set $A$ and a disjoint dense $G_\delta$ Lebesgue null set $B$, complemented by positive and sharpness witnesses on $\mathbb{R}$, $\mathbb{Q}$, and $\mathbb{R} \times \mathbb{R}$.

**Main declarations**

- `IsMeagre.exists_closed_isNowhereDense_iUnion_superset`, `IsMeagre.exists_measurableSet_superset`, `BaireMeasurableSet.exists_isGδ_subset_isMeagre_sdiff`, `BaireMeasurableSet.iff_exists_isGδ_union_isMeagre`, `BaireMeasurableSet.exists_iUnion_isClosed_superset_isMeagre_sdiff`, `BaireMeasurableSet.iff_exists_iUnion_isClosed_sdiff_isMeagre`, `BaireMeasurableSet.exists_isGδ_subset_not_isMeagre`: Borel meagre covers and Oxtoby's $G_\delta$ and $F_\sigma$ characterizations of `BaireMeasurableSet`.
- `BaireMeasurableSet.exists_isOpen_symm_not_isMeagre_inter_iInter_smul`, `BaireMeasurableSet.exists_mem_nhds_one_forall_exists_mem_mul_pow`: `@[to_additive]` simultaneous multi-translate Piccard--Pettis overlap and progression neighborhoods.
- `BaireMeasurableSet.not_isMeagre_sdiff_iff_exists_countableBasis`, `BaireMeasurableSet.isMeagre_sdiff_iff_forall_countableBasis`, `MeasurableSet.isMeagre_inter_prodMk_left`, `MeasurableSet.not_isMeagre_inter_prodMk_left`, `MeasurableSet.isMeagre_prodMk_left`, `MeasurableSet.not_isMeagre_prodMk_left`, `MeasurableSet.eventually_residual_prodMk_left`, `MeasurableSet.isMeagre_inter_prodMk_right`, `MeasurableSet.not_isMeagre_inter_prodMk_right`, `MeasurableSet.isMeagre_prodMk_right`, `MeasurableSet.not_isMeagre_prodMk_right`, `MeasurableSet.eventually_residual_prodMk_right`: the Novikov--Montgomery category quantifier theorem for horizontal and vertical sections.
- `MeasureTheory.exists_dense_isGDelta_mem_residual_volume_zero` (with backward-compatible alias `MeasureTheory.exists_dense_isGδ_mem_residual_volume_zero`), `MeasureTheory.exists_disjoint_isGδ_isMeagre_and_volume_zero_univ`, `MeasureTheory.exists_disjoint_borel_isMeagre_and_volume_zero_univ`: Oxtoby's disjoint Borel measure--category decomposition of $\mathbb{R}$.
- `TopologicalSpace.isGδ_Ioo_sdiff_ratCast_range`, `TopologicalSpace.not_isMeagre_Ioo_sdiff_ratCast_range`, `TopologicalSpace.baireMeasurableSet_Ioo_sdiff_ratCast_union_singleton`, `TopologicalSpace.not_isOpen_Ioo_sdiff_ratCast_union_singleton`, `TopologicalSpace.not_isClosed_Ioo_sdiff_ratCast_union_singleton`, `TopologicalSpace.progression_mem_Ioo_union_singleton_of_abs_lt`, `TopologicalSpace.not_exists_progression_step_one_Ioo_union_singleton`, `TopologicalSpace.categoryQuantifierWitness`, `TopologicalSpace.categoryQuantifierWitness_def`, `TopologicalSpace.mem_categoryQuantifierWitness_iff`, `TopologicalSpace.measurableSet_categoryQuantifierWitness`, `TopologicalSpace.setOf_isMeagre_section_categoryQuantifierWitness`, `TopologicalSpace.setOf_not_isMeagre_section_categoryQuantifierWitness`, `TopologicalSpace.setOf_eventually_residual_section_categoryQuantifierWitness`, `TopologicalSpace.isMeagre_rat_subset`, `TopologicalSpace.exists_countableBasis_rat_not_iff_not_isMeagre_sdiff`, `TopologicalSpace.setOf_not_isMeagre_section_open_strip_rat_eq_empty`: concrete witnesses and sharpness checks on $\mathbb{R}$, $\mathbb{Q}$, and $\mathbb{R} \times \mathbb{R}$.

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Oxtoby 1980](https://doi.org/10.1007/978-1-4684-9339-9), *Measure and Category*; [Srivastava 1998](https://doi.org/10.1007/b98956), *A Course on Borel Sets*


### Choquet and Banach–Mazur Topological Games

`PaperLib.Topology.Baire.ChoquetGame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Baire/ChoquetGame.lean) · 32 public theorems · 9 definitions · 816 lines

This module formalizes the Choquet (Banach–Mazur) game $G_X$ and Choquet spaces on an arbitrary topological space $X$. Players I and II alternate nonempty open sets $U_0 \supseteq V_0 \supseteq U_1 \supseteq V_1 \supseteq \cdots$; Player II wins when $\bigcap_{n \in \mathbb{N}} V_n \neq \emptyset$, and Player I wins otherwise. We prove Oxtoby's theorem characterizing Baire spaces by the nonexistence of a Player I winning strategy in $G_X$, deduce that every Choquet space is Baire, establish permanence under homeomorphisms, open subspaces, and dense $G_\delta$ subspaces, and give nontrivial witnesses on $\mathbb{Z}$ and $\mathbb{Q}$.

**Main declarations**

- `TopologicalSpace.ChoquetPlayerOneStrategy`, `TopologicalSpace.ChoquetPlayerOneStrategy.IsWinning`: Player I strategies and winning condition.
- `TopologicalSpace.ChoquetPlayerTwoStrategy`, `TopologicalSpace.ChoquetPlayerTwoStrategy.IsWinning`: Player II strategies and winning condition.
- `TopologicalSpace.IsChoquetSpace`, `TopologicalSpace.instIsChoquetSpaceOfIsEmpty`: Choquet space class and empty-space instance.
- `TopologicalSpace.baireSpace_iff_not_exists_winning_choquetPlayerOneStrategy`, `TopologicalSpace.IsChoquetSpace.baireSpace`: Oxtoby's theorem and the Baire property of Choquet spaces.
- `TopologicalSpace.choquetScanMoves`, `TopologicalSpace.choquetScanMoves_ofFn`, `TopologicalSpace.liftSubspaceOpen`, `TopologicalSpace.comap_liftSubspaceOpen`: move-history scanning and canonical ambient open lifting for subspace strategy transfer.
- `Homeomorph.mapChoquetPlayerTwoStrategy`, `Homeomorph.isChoquetSpace_iff`, `IsOpen.isChoquetSpace`, `IsGδ.isChoquetSpace_of_dense`: permanence of Choquet spaces.
- `TopologicalSpace.isChoquetSpace_int`, `TopologicalSpace.exists_winning_choquetPlayerOneStrategy_rat`, `TopologicalSpace.not_isChoquetSpace_rat`: nontrivial witnesses on $\mathbb{Z}$ and $\mathbb{Q}$.

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Oxtoby 1980](https://doi.org/10.1007/978-1-4684-9339-9), *Measure and Category*; [Choquet 1969](https://openalex.org/W618809067), *Lectures on analysis*


### Baire Category Theorem for Compact Suslin Spaces under Martin's Axiom

`PaperLib.Topology.Baire.CompactSuslinCategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Baire/CompactSuslinCategory.lean) · 29 public theorems · 1 definitions · 780 lines

This module develops the Baire category theorem for compact Hausdorff spaces satisfying the Suslin property (`TopologicalSpace.HasSuslinProperty`, i.e., countable cellularity $c(X) \le \aleph_0$) under Martin's Axiom `Cardinal.MartinsAxiom κ` (`MA(κ)`) and full Martin's Axiom `Cardinal.MartinsAxiomFull` (`MA`), formalized unconditionally under standard Lean axioms:

1. **Dense-open intersections and nowhere-dense unions under `MA(κ)`**: For any compact Hausdorff space `X : Type u` with `TopologicalSpace.HasSuslinProperty X`, any cardinal `κ : Cardinal.{u}` satisfying `Cardinal.MartinsAxiom κ`, and any index family `ι : Type u` with `#ι ≤ κ`, every `ι`-indexed family of dense open subsets of `X` has dense intersection (and nonempty intersection when `[Nonempty X]`), and no `ι`-indexed family of nowhere dense subsets covers `X`—in fact, the union of their closures has empty interior and differs from `Set.univ` when `[Nonempty X]`. The forcing proof works on the poset of nonempty open refinements `V` with `closure V ⊆ W` inside an arbitrary nonempty open set `W`, establishing the countable chain condition from `HasSuslinProperty X` and downward density of `{V | closure V ⊆ U}` from regularity of compact Hausdorff spaces.
2. **Closed-interior, set-family, `MA(ℵ₁)`, and `MA` specializations**: Convenient variants for closed sets with empty interior, `Set (Set X)` families (`sInter` / `sUnion`), uncountable `MA(ℵ₁)` specializations, and `< 𝔠` consequences of `Cardinal.MartinsAxiomFull`.
3. **Concrete `[Nontrivial]` positive witnesses and sharpness counterexamples**: Positive witnesses on the unit interval `unitInterval` and Cantor space `ℕ → Bool`, paired with sharpness counterexamples showing that (a) `IsNowhereDense` cannot be weakened to proper closed subsets on `unitInterval`, (b) the `#ι ≤ κ` bound cannot be pushed to `𝔠` on `unitInterval` or `ℕ → Bool`, and (c) `TopologicalSpace.HasSuslinProperty` cannot be dropped—exhibiting both an uncountable discrete one-point compactification failing `HasSuslinProperty` and a universe- polymorphic compact Hausdorff space `ℕ → OnePoint (WithTopology I ⊥)` failing `HasSuslinProperty` that is unconditionally covered by `ℵ₁` closed nowhere dense sets (whose complements are `ℵ₁` dense open sets with empty intersection).

**Main results**

- `PaperLib.Cardinal.MartinsAxiom.dense_iInter_of_isOpen_of_compactSpace_hasSuslinProperty`, `PaperLib.Cardinal.MartinsAxiom.nonempty_iInter_of_isOpen_of_compactSpace_hasSuslinProperty`, `PaperLib.Cardinal.MartinsAxiom.interior_iUnion_eq_empty_of_compactSpace_of_isNowhereDense`, `PaperLib.Cardinal.MartinsAxiom.exists_forall_notMem_closure_of_compactSpace_of_isNowhereDense`, `PaperLib.Cardinal.MartinsAxiom.iUnion_ne_univ_of_compactSpace_hasSuslinProperty_of_isClosed`, and their closure-union, `Set.sInter`, and `Set.sUnion` counterparts: Baire category theorem for compact Hausdorff Suslin spaces under `MA(κ)`.
- `PaperLib.Cardinal.MartinsAxiom.dense_iInter_of_isOpen_of_compactSpace_aleph_one`, `PaperLib.Cardinal.MartinsAxiom.nonempty_iInter_of_isOpen_of_compactSpace_aleph_one`, `PaperLib.Cardinal.MartinsAxiom.iUnion_ne_univ_of_compactSpace_of_isNowhereDense_aleph_one`, `PaperLib.Cardinal.MartinsAxiom.iUnion_ne_univ_of_compactSpace_of_isClosed_aleph_one`, and the closure-union form: uncountable `MA(ℵ₁)` specializations.
- `PaperLib.Cardinal.MartinsAxiomFull.dense_iInter_of_isOpen_of_compactSpace_hasSuslinProperty`, `PaperLib.Cardinal.MartinsAxiomFull.nonempty_iInter_of_isOpen_of_compactSpace_hasSuslinProperty`, `PaperLib.Cardinal.MartinsAxiomFull.iUnion_closure_ne_univ_of_compactSpace_of_isNowhereDense`, `PaperLib.Cardinal.MartinsAxiomFull.iUnion_ne_univ_of_compactSpace_hasSuslinProperty_of_isClosed`, and the nowhere-dense form: `< 𝔠` Baire category theorems under full Martin's Axiom `MA`.
- `PaperLib.TopologicalSpace.hasSuslinProperty_unitInterval`, `PaperLib.TopologicalSpace.hasSuslinProperty_cantorSpace`, `PaperLib.TopologicalSpace.iUnion_ne_univ_unitInterval_of_martinsAxiom`, `PaperLib.TopologicalSpace.dense_iInter_cantorSpace_of_martinsAxiom_aleph_one`: `[Nontrivial]` positive witnesses on `[0, 1]` and `ℕ → Bool`.
- `PaperLib.TopologicalSpace.exists_proper_closed_iUnion_eq_univ_unitInterval`, `PaperLib.TopologicalSpace.exists_closed_isNowhereDense_iUnion_eq_univ_continuum_unitInterval`, `PaperLib.TopologicalSpace.exists_closed_isNowhereDense_iUnion_eq_univ_continuum_cantorSpace`, `PaperLib.TopologicalSpace.exists_nontrivial_compact_t2_not_hasSuslinProperty_onePoint`, and the `ℵ₁`-covered countable-power counterexample: sharpness for nowhere density, the `< 𝔠` cardinality bound, and the Suslin property.

**Sources**: [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Bartoszyński & Judah 1995](https://openalex.org/W2141123860), *Set Theory: On the Structure of the Real Line*; Engelking 1989, *General Topology*; [Martin & Solovay 1970](https://doi.org/10.1016/0003-4843(70)90009-4), *Internal Cohen extensions*


### Countable Sum F-Metrics, Cofinal Seminorm Towers, and Topological Vector Space Structure

`PaperLib.Topology.Baire.CountableFMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Baire/CountableFMetric.lean) · 27 public theorems · 2 definitions · 673 lines

Flags: 1 formalization caveat

Given a countable family of pseudometrics `d : ℕ → X → X → ℝ` separating points of `X`, the Fréchet–Urysohn bounded-sum distance `countableSumDist d x y = ∑' n : ℕ, (1 / 2 : ℝ) ^ (n + 1) * (d n x y / (1 + d n x y))` endows `X` with a canonical metric `countableSumMetricSpace` of diameter at most `1` whose convergence, Cauchy sequences, completeness, and topological vector space operations are governed termwise by `d`:

1. **Scalar helper and bounded-sum metric**: `div_one_add_le_div_one_add_add` establishes the triangle inequality for `t ↦ t / (1 + t)` on `[0, ∞)`, yielding nonnegativity, `[0, 1]` bounds, symmetry, point-separation, the triangle inequality, and the `@[instance_reducible]` metric structure `countableSumMetricSpace` (kept non-instance to avoid typeclass diamonds).
2. **Convergence, cofinal towers, and completeness**: `tendsto_countableSumMetric_iff` characterizes filter convergence as `d n (u i) x → 0` for all `n`, `tendsto_countableSumMetric_of_cofinal` extends this to monotone preorder-indexed families `M : ι → X → X → ℝ` along any cofinal sequence `p : ℕ → ι`, `countableSumMetricSpace_uniformSpace_eq_of_cofinal` and `countableSumMetricSpace_topologicalSpace_eq_of_cofinal` show that any two cofinal sequences induce the same uniform and topological structures, and `cauchySeq_countableSumMetric_iff` and `completeSpace_countableSumMetric` characterize Cauchy sequences and completeness.
3. **Topological vector space structure**: under translation invariance `d n (x + z) (y + z) = d n x y`, `isTopologicalAddGroup_countableSumMetric` and `continuousAdd_countableSumMetric` establish continuous addition and negation, and `continuousSMul_countableSumMetric` establishes `ContinuousSMul` over any `NormedField 𝕜` from continuity of `d n (c • x) 0` at `(0, 0)`, along `c → 0`, and along `x → 0`.
4. **Witnesses**: on `ℕ → ℝ` with `d n x y = |x n - y n|`, `countableSumMetricSpace` is complete and forms a topological vector space over `ℝ`, while on `ℝ × ℝ` with `d _ x y = |x.1 - y.1|`, distinct points have `countableSumDist d x y = 0` without `hd_eq`.

**Main declarations**

- `Metric.div_one_add_le_div_one_add_add`.
- `Metric.countableSumDist`, `Metric.countableSumDist_def`, `Metric.countableSumDist_summable`, `Metric.countableSumDist_self`, `Metric.countableSumDist_nonneg`, `Metric.countableSumDist_le_one`, `Metric.countableSumDist_comm`, `Metric.term_le_countableSumDist`, `Metric.countableSumDist_eq_zero_iff`, `Metric.countableSumDist_triangle`, `Metric.countableSumDist_le_add_pow`.
- `Metric.countableSumMetricSpace`, `Metric.countableSumMetricSpace_def`, `Metric.countableSumMetricSpace_dist_eq`.
- `Metric.tendsto_countableSumMetric_iff`, `Metric.eq_of_cofinal_eq_zero`, `Metric.tendsto_countableSumMetric_of_cofinal`, `Metric.countableSumMetricSpace_uniformSpace_eq_of_cofinal`, `Metric.countableSumMetricSpace_topologicalSpace_eq_of_cofinal`.
- `Metric.cauchySeq_countableSumMetric_iff`, `Metric.completeSpace_countableSumMetric`.
- `Metric.isTopologicalAddGroup_countableSumMetric`, `Metric.continuousAdd_countableSumMetric`, `Metric.continuousSMul_countableSumMetric`.
- `Metric.completeSpace_countableSumMetric_piReal`, `Metric.continuousAdd_countableSumMetric_piReal`, `Metric.continuousSMul_countableSumMetric_piReal`, `Metric.exists_ne_countableSumDist_eq_zero`.

**Sources**: Rudin 1991, *Functional Analysis*; [Bourbaki 1987](https://doi.org/10.1007/978-3-642-61715-7), *Topological Vector Spaces. Chapters 1–5*; Engelking 1989, *General Topology*


### Developability Number, Novák Number, and CDP-Baire Spaces

`PaperLib.Topology.Baire.DevelopabilityBaire` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Baire/DevelopabilityBaire.lean) · 64 public theorems · 15 definitions · 1,091 lines

This module defines star collections and point stars, open partitions, the developability number $\mathrm{dev}(X)$, the Novák number $\mathrm{Nov}(Y, X)$, the classes of $\mathrm{CDP}$-spaces, $\mathrm{CDP}_0$-spaces, $\mathrm{CDP}$-nonmeager spaces, and $\mathrm{CDP}$-Baire spaces, absolute $G_\tau$ spaces, and Tall's Baire category theorem under Martin's Axiom.

**Main declarations**

- `TopologicalSpace.coverStarPoint`, `TopologicalSpace.coverStarUnion`, `TopologicalSpace.IsOpenPartition`, `TopologicalSpace.devBaseLocus`, `TopologicalSpace.developabilityNumber`, `TopologicalSpace.novakNumberOn`, `TopologicalSpace.novakNumber`: star neighborhoods, developability number, and Novák number.
- `TopologicalSpace.IsCDPSpace`, `TopologicalSpace.IsCDPZeroSpace`, `TopologicalSpace.IsCDPNonmeager`, `TopologicalSpace.IsCDPBaire`: countable developability properties and their Baire/nonmeager variants.
- `TopologicalSpace.IsGCardinalSet`, `TopologicalSpace.IsAbsoluteGCardinal`, `TopologicalSpace.continuum_le_novakNumber_of_isAbsoluteGCardinal`, `TopologicalSpace.isCDPSpace_of_isAbsoluteGCardinal`, `TopologicalSpace.isCDPSpace_pi_real_of_card_lt_continuum`: absolute $G_\tau$ spaces and Tall's theorem under `Cardinal.MartinsAxiomFull`.

**Sources**: Engelking 1989, *General Topology*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Reznichenko 2025](https://doi.org/10.1016/j.topol.2025.109556), *Classes of Baire spaces defined by semi-neighborhoods of the diagonal*; [Martin & Solovay 1970](https://doi.org/10.1016/0003-4843(70)90009-4), *Internal Cohen extensions*


### $\Delta(\mathfrak{Q})$-Baire and $\Delta(\mathfrak{Q})$-Nonmeager Spaces

`PaperLib.Topology.Baire.DiagonalBaire` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Baire/DiagonalBaire.lean) · 39 public theorems · 18 definitions · 1,241 lines

This module defines $\Delta(\mathsf{O}(\mathfrak{S}(X)); \mathfrak{Q})$-nonmeager and $\Delta(\mathsf{O}(\mathfrak{S}(X)); \mathfrak{Q})$-Baire spaces together with their standard specializations ($\Delta$, $\Delta_h$, $\Delta_s$, ${}^v\Delta$, ${}^c\Delta$, ${}^c\Delta_+$, ${}^+\Delta_\alpha$, and ${}^c\Delta_\alpha$), characterizes them via open Baire subspaces and homogeneity, characterizes meager quasi-regular spaces via refining open covers and nowhere-dense diagonal semi-neighborhood sequences, deduces nonmeagerness and Baireness on quasi-regular spaces, and establishes dense-subspace permanence theorems.

**Main declarations**

- `IsDiagOpNonmeager`, `IsDiagOpBaire`, `IsDiagNonmeager`, `IsDiagBaire`, `IsDiagHNonmeager`, `IsDiagHBaire`, `IsDiagSNonmeager`, `IsDiagSBaire`, `IsDiagVertNonmeager`, `IsDiagVertBaire`, `IsDiagClosNonmeager`, `IsDiagClosBaire`, `IsDiagPlusClosNonmeager`, `IsDiagPlusClosBaire`, `IsDiagOrdinalNonmeager`, `IsDiagOrdinalBaire`, `IsDiagClosOrdinalNonmeager`, `IsDiagClosOrdinalBaire`.
- `isDiagOpNonmeager_diagPlus_iff_two`, `isDiagOpBaire_diagPlus_iff_two`, `isDiagOpNonmeager_id_iff_exists_isOpen_isDiagOpBaire`, `isDiagOpBaire_id_iff_isDiagOpNonmeager_of_isTopologicallyHomogeneous`, `isDiagOpNonmeager_diagIter_nat_iff_exists_isOpen_isDiagOpBaire`, `isDiagOpBaire_diagIter_nat_iff_isDiagOpNonmeager_of_isTopologicallyHomogeneous`, `isDiagOpNonmeager_iff_exists_isOpen_isDiagOpBaire_of_isQuasiregularSpace`, `isDiagOpBaire_iff_isDiagOpNonmeager_of_isQuasiregularSpace_of_isTopologicallyHomogeneous`.
- `isMeagre_iff_exists_disjoint_closure_disjoint_pointwiseFinite_seq`, `exists_isNowhereDense_semiNbhdDiag_seq_of_isMeagre`, `isDiagFamilyNonmeager_imp_not_isMeagre_of_isQuasiregularSpace`, `isDiagFamilyBaire_imp_baireSpace_of_isQuasiregularSpace`.
- `IsDiagNonmeager.of_dense`, `IsDiagVertNonmeager.of_dense`, `IsDiagClosNonmeager.of_dense`, `IsDiagPlusClosNonmeager.of_dense`, `IsDiagOrdinalNonmeager.of_dense`, `IsDiagClosOrdinalNonmeager.of_dense`, `IsRegularOpen.subset_of_dense_slice`, `IsDiagSNonmeager.of_dense_of_forall_isSemiregularAt`, `IsDiagSNonmeager.of_dense_of_isSemiregularSpace`.

**Sources**: Engelking 1989, *General Topology*; [Oxtoby 1980](https://doi.org/10.1007/978-1-4684-9339-9), *Measure and Category*; [Reznichenko 2025](https://doi.org/10.1016/j.topol.2025.109556), *Classes of Baire spaces defined by semi-neighborhoods of the diagonal*


### $\Delta(\mathcal{P}; \mathfrak{Q})$-Baire and

`PaperLib.Topology.Baire.DiagonalBaireFamily` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Baire/DiagonalBaireFamily.lean) · 44 public theorems · 8 definitions · 864 lines

$\Delta(\mathcal{P}; \mathfrak{Q})$-Nonmeager Spaces

**Main declarations**

- `TopologicalSpace.IsDiagFamilyNonmeager`, `TopologicalSpace.IsDiagFamilyBaire`, `TopologicalSpace.diagWinOpenSet`, `TopologicalSpace.diagWinUnion`, `TopologicalSpace.diagBaireOpenSet`, `TopologicalSpace.diagBaireUnion`.
- `TopologicalSpace.diagDiagram2_nonmeager`, `TopologicalSpace.diagDiagram2_baire`, `TopologicalSpace.diagDiagram4_nonmeager`, `TopologicalSpace.diagDiagram4_baire`.
- `TopologicalSpace.isDiagFamilyNonmeager_iff_diagBaireUnion_nonempty_of_isPartibleDiagFamily`, `TopologicalSpace.isDiagFamilyBaire_iff_isDiagFamilyNonmeager_of_isPartibleDiagFamily`.
- `TopologicalSpace.IsDiagFamilyNonmeager.of_dense_nsfDense`, `TopologicalSpace.IsDiagFamilyNonmeager.of_dense_nsfSection`.

**Sources**: Engelking 1989, *General Topology*; [Oxtoby 1980](https://doi.org/10.1007/978-1-4684-9339-9), *Measure and Category*; [Reznichenko 2025](https://doi.org/10.1016/j.topol.2025.109556), *Classes of Baire spaces defined by semi-neighborhoods of the diagonal*


### Topological Invariance of $G_{\delta\sigma}$ Sets

`PaperLib.Topology.Baire.GDeltaSigma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Baire/GDeltaSigma.lean) · 4 public theorems · 0 definitions · 236 lines

This module establishes the topological invariance of $G_{\delta\sigma}$ sets (countable unions of $G_\delta$ subsets) under homeomorphisms between subsets of completely metrizable spaces, deduced from Lavrentiev's $G_\delta$-homeomorphism extension theorem (`exists_isGδ_homeomorph_extension` in `PaperLib.Topology.Baire.Lavrentiev`), together with stability under relatively closed subsets in perfectly normal spaces and the closed-copy obstruction criterion.

**Main results**

- `PaperLib.Topology.Baire.exists_isGδ_iUnion_of_homeomorph`: topological invariance of $G_{\delta\sigma}$ sets across homeomorphisms between subsets of completely metrizable spaces.
- `PaperLib.Topology.Baire.exists_isGδ_iUnion_iff_of_homeomorph`: symmetric equivalence of the $G_{\delta\sigma}$ property under homeomorphisms between subsets of completely metrizable spaces.
- `PaperLib.Topology.Baire.exists_isGδ_iUnion_of_isClosed_subtype`: closed-in-subspace stability of $G_{\delta\sigma}$ sets in perfectly normal spaces.
- `PaperLib.Topology.Baire.not_exists_isGδ_iUnion_of_closed_homeomorph_copy`: obstruction criterion ruling out $G_{\delta\sigma}$ supersets containing a closed homeomorphic copy of a non-$G_{\delta\sigma}$ set.

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; Engelking 1989, *General Topology*; [Srivastava 1998](https://doi.org/10.1007/b98956), *A Course on Borel Sets*; [Lavrentieff 1924](https://doi.org/10.4064/fm-6-1-149-160), *Contribution à la théorie des ensembles homéomorphes*


### Kuratowski's and Lavrentiev's $G_\delta$-Extension Theorems

`PaperLib.Topology.Baire.Lavrentiev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Baire/Lavrentiev.lean) · 5 public theorems · 0 definitions · 309 lines

This module establishes Kuratowski's continuous $G_\delta$-extension theorem and Lavrentiev's homeomorphism $G_\delta$-extension theorem via the zero-oscillation continuity locus developed in `PaperLib.Topology.Baire.BaireClassOne`:

1. **Kuratowski's $G_\delta$-extension theorem**: any continuous map from a subset `A ⊆ X` whose closure `closure A` is $G_\delta$ in `X` (automatic when `X` is pseudometrizable or perfectly normal) into a completely metrizable space `Y` extends via `extendFrom A f` to an intermediate $G_\delta$ subset `A ⊆ G ⊆ closure A`.
2. **Lavrentiev's homeomorphism $G_\delta$-extension theorem**: any homeomorphism `e : A ≃ₜ B` between arbitrary subsets `A ⊆ X` and `B ⊆ Y` of completely metrizable spaces extends to a homeomorphism `ehat : U ≃ₜ V` between $G_\delta$ subsets `A ⊆ U ⊆ closure A` and `B ⊆ V ⊆ closure B` (comeagre dense $G_\delta$ subsets when `A` and `B` are dense).
3. **Nontrivial witness on `ℝ`**: extending rational inversion `x ↦ x⁻¹` on `ℚ \ {0} ⊆ ℝ` to a homeomorphism `U ≃ₜ V` between comeagre dense $G_\delta$ subsets satisfying `(ℚ \ {0}) ⊂ U ⊂ ℝ`.

**Main declarations**

- `ContinuousOn.exists_isGδ_extension`: Kuratowski's $G_\delta$-extension theorem (`ContinuousOn` form via `extendFrom`).
- `Continuous.exists_isGδ_subtype_extension`: Kuratowski's $G_\delta$-extension theorem (subtype `Continuous` form, handling `A = ∅` cleanly).
- `exists_isGδ_homeomorph_extension`: Lavrentiev's $G_\delta$-homeomorphism extension theorem.
- `exists_dense_isGδ_homeomorph_extension`: Lavrentiev's comeagre dense $G_\delta$ extension corollary for dense subsets.
- `exists_strict_isGδ_homeomorph_extension_inv_rat`: nontrivial witness on `ℝ` extending rational inversion on `ℚ \ {0}` strictly beyond `ℚ \ {0}` while strictly omitting the pole at `0`.

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; Engelking 1989, *General Topology*; Willard 2004, *General topology*; [Lavrentieff 1924](https://doi.org/10.4064/fm-6-1-149-160), *Contribution à la théorie des ensembles homéomorphes*


### The Transfinite Lebesgue–Hausdorff–Jayne Theorem and Concrete Separation Witnesses

`PaperLib.Topology.Baire.LebesgueHausdorff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Baire/LebesgueHausdorff.lean) · 22 public theorems · 0 definitions · 570 lines

This module establishes the transfinite Lebesgue–Hausdorff–Jayne measurability characterization identifying the Baire function classes $\mathcal{B}_\alpha(X, \mathbb{R})$ (`IsBaireClass α f`) on arbitrary topological spaces `X` with the functions whose closed (respectively open) preimages belong to `BaireZeroSet α` (respectively `BaireCozeroSet α`), together with its Borel specialization on perfectly normal spaces and concrete separation witnesses on `ℝ`:

1. **Unconditional preimage measurability**: for any `[TopologicalSpace X]`, any `α : Ordinal.{0}`, and any `f : X → ℝ` with `IsBaireClass α f`, preimages of closed sets belong to `BaireZeroSet α` and preimages of open sets belong to `BaireCozeroSet α`. At level `1`, every `BaireZeroSet 1` set is unconditionally $G_\delta$, so preimages of closed subsets under `IsBaireClassOne` maps are unconditionally $G_\delta$.
2. **Tietze–Sierpiński uniform approximation and bounded sufficiency**: for `1 ≤ α` and any bounded `f : X → ℝ` (`|f x| ≤ C`) whose closed preimages lie in `BaireZeroSet α`, iterative Kuratowski–Srivastava separation constructs ambiguous sets `H n` in `BaireAmbiguousSet α` yielding uniform geometric series convergence `C * ∑ n, (2 / 3) ^ (n + 1) * (1 / 2 - 1_{H n})` to `f`, whence `IsBaireClass α f`.
3. **General unbounded Lebesgue–Hausdorff–Jayne characterization**: conjugating by `Real.arctan` and `Real.tan` via `IsBaireClass.comp_continuousOn_Ioo` removes boundedness completely, yielding the unconditional equivalences `IsBaireClass α f ↔ ∀ F, IsClosed F → BaireZeroSet α (f ⁻¹' F)` and `IsBaireClass α f ↔ ∀ U, IsOpen U → BaireCozeroSet α (f ⁻¹' U)`.
4. **Perfectly normal Borel specializations**: under `[PerfectlyNormalSpace X]`, `IsBaireClass α f` is equivalent to `IsBorelPi (α + 1)` preimages of closed sets (and `IsBorelSigma (α + 1)` preimages of open sets), and `_root_.IsBaireClassOne f` is equivalent to $G_\delta$ preimages of closed sets and $F_\sigma$ preimages of open sets.
5. **Concrete separation witnesses on `ℝ`**: `{0} ∈ 𝒜_1(ℝ) \ 𝒜_0(ℝ)` with `1_{0} ∈ ℬ_1(ℝ, ℝ) \ ℬ_0(ℝ, ℝ)`, and `ℚ ∈ 𝒜_2(ℝ) \ 𝒜_1(ℝ)` (specifically `ℚ ∈ CZ_1(ℝ) \ Z_1(ℝ)` by the Baire category theorem) with `1_ℚ ∈ ℬ_2(ℝ, ℝ) \ ℬ_1(ℝ, ℝ)`.

**Main results**

- `TopologicalSpace.IsBaireClass.baireZeroSet_preimage`, `TopologicalSpace.IsBaireClass.baireCozeroSet_preimage`, `TopologicalSpace.BaireZeroSet.isGδ_of_one`, `TopologicalSpace.IsBaireClassOne.isGδ_preimage`: unconditional zero/cozero preimage measurability and level-$1$ $G_\delta$ preimages.
- `TopologicalSpace.exists_baireAmbiguousSet_tsum_of_bounded`, `TopologicalSpace.isBaireClass_of_forall_isClosed_baireZeroSet_of_bounded`: Tietze–Sierpiński uniform approximation and bounded sufficiency.
- `TopologicalSpace.isBaireClass_iff_forall_isClosed_baireZeroSet`, `TopologicalSpace.isBaireClass_iff_forall_isOpen_baireCozeroSet`: general unbounded Lebesgue–Hausdorff–Jayne characterization.
- `TopologicalSpace.isBaireClass_iff_forall_isClosed_isBorelPi_succ`, `TopologicalSpace.isBaireClass_iff_forall_isOpen_isBorelSigma_succ`, `TopologicalSpace.isBaireClassOne_iff_forall_isClosed_isGδ`, `TopologicalSpace.isBaireClassOne_iff_forall_isOpen_exists_isClosed_iUnion`: perfectly normal Borel specializations.
- `TopologicalSpace.baireAmbiguousSet_one_singleton_zero`, `TopologicalSpace.not_baireAmbiguousSet_zero_singleton_zero`, `TopologicalSpace.isBaireClass_one_indicator_singleton_zero`, `TopologicalSpace.not_isBaireClass_zero_indicator_singleton_zero`, `TopologicalSpace.baireCozeroSet_one_rat_range`, `TopologicalSpace.baireAmbiguousSet_two_rat_range`, `TopologicalSpace.not_baireZeroSet_one_rat_range`, `TopologicalSpace.not_baireAmbiguousSet_one_rat_range`, `TopologicalSpace.isBaireClass_two_indicator_rat_range`, `TopologicalSpace.not_isBaireClass_one_indicator_rat_range`: concrete separation witnesses on `ℝ`.

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Srivastava 1998](https://doi.org/10.1007/b98956), *A Course on Borel Sets*; Engelking 1989, *General Topology*; [Jayne 1974](https://doi.org/10.5802/aif.531), *Space of Baire functions. I*


### Generalized $\sigma$-Cantor Mycielski Theorem and Dense Independent Sets

`PaperLib.Topology.Baire.Mycielski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Baire/Mycielski.lean) · 14 public theorems · 1 definitions · 619 lines

This module develops $\sigma$-Cantor sets (`TopologicalSpace.IsSigmaCantor`), proves a generalized $\sigma$-Cantor version of Mycielski's theorem (`TopologicalSpace.mycielski_sigmaCantor`) placing countably many pairwise disjoint Cantor copies inside prescribed nonempty open sets while jointly avoiding countably many meagre finitary relations, deduces binary and dense $\sigma$-Cantor corollaries for comeagre and dense $G_\delta$ subsets of `X × X`, and supplies concrete positive and sharpness witnesses on `ℝ` and `ℕ`. All results are proved under standard Lean axioms.

**Main definitions**

- `TopologicalSpace.IsSigmaCantor`: a subset of a topological space that is a countable union of Cantor sets (`Descriptive.IsCantorSet`).

**Main results**

- `TopologicalSpace.IsSigmaCantor.nonempty`, `TopologicalSpace.IsSigmaCantor.not_countable`, `TopologicalSpace.isSigmaCantor_of_isCantorSet`, `TopologicalSpace.IsSigmaCantor.image_homeomorph`, `TopologicalSpace.isSigmaCantor_iUnion_range_of_continuous_injective`: basic closure properties and generation of $\sigma$-Cantor sets from sequences of continuous injections of `ℕ → Bool` into a Hausdorff space.
- `TopologicalSpace.mycielski_sigmaCantor`: generalized $\sigma$-Cantor Mycielski theorem for a countable family of meagre finitary relations and a sequence of nonempty open target sets in a perfect completely metrizable space.
- `TopologicalSpace.exists_isSigmaCantor_prod_of_mem_residual`, `TopologicalSpace.exists_isSigmaCantor_prod_of_isGδ_dense`, `TopologicalSpace.exists_dense_isSigmaCantor_prod_of_mem_residual`, `TopologicalSpace.exists_dense_isSigmaCantor_prod_of_isGδ_dense`: binary and dense $\sigma$-Cantor independent sets for residual and dense $G_\delta$ subsets of `X × X`.
- `TopologicalSpace.exists_dense_isSigmaCantor_ratDiff_real`, `TopologicalSpace.not_exists_isSigmaCantor_nat`: positive witness on `ℝ` avoiding rational differences and sharpness witness on `ℕ`.

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Srivastava 1998](https://doi.org/10.1007/b98956), *A Course on Borel Sets*; [Mycielski 1964](https://doi.org/10.4064/fm-55-2-139-147), *Independent sets in topological algebras*; [Kuratowski 1973](https://doi.org/10.4064/fm-81-1-65-72), *Applications of the Baire-category method to the problem of independent sets*


### Namioka's Joint Continuity Theorem

`PaperLib.Topology.Baire.Namioka` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Baire/Namioka.lean) · 12 public theorems · 3 definitions · 1,285 lines

This module establishes Namioka's joint continuity theorem for separately continuous real-valued functions on products $A \times X$ where $A$ is locally compact Hausdorff and $X$ is a compact topological space, together with concrete positive and sharpness witnesses under standard Lean axioms.

**Main declarations**

- `Topology.jointContinuityPoints`, `Topology.isGδ_jointContinuityPoints`, `Topology.dense_jointContinuityPoints_of_separatelyContinuous`: the set of joint continuity points of a separately continuous map $A \times X \to \mathbb{R}$ contains a dense $G_\delta$ product subset $D \times X$.
- `Topology.exists_continuousAt_of_separatelyContinuous`, `Topology.exists_dense_continuousAt_of_separatelyContinuous`: Namioka's joint continuity point existence theorem (and density on open sets).
- `Topology.namiokaCounterexample`: sharpness witness $2xy/(x^2 + y^2)$ showing Namioka's theorem fails when $X$ is not compact.

**Sources**: [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54002), *Elements of Mathematics. General Topology. Part 2*; Engelking 1989, *General Topology*; [Namioka 1974](https://doi.org/10.2140/pjm.1974.51.515), *Separate continuity and joint continuity*


### Partible Relation Families, P-Automorphisms, and Normal Square Functors

`PaperLib.Topology.Baire.NormalSquareFunctor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Baire/NormalSquareFunctor.lean) · 45 public theorems · 12 definitions · 950 lines

This module develops partible families of semi-neighborhoods of the diagonal, preservation of partibility under relational composition and closure/iteration operators (on quasi-regular spaces), the automorphism group $\mathrm{Aut}_{\mathcal{P}}(X)$ and $\mathcal{P}$-homogeneity, and normal square functors $\mathfrak{Q}$ with the standard examples $\mathfrak{Q}_d, \mathfrak{Q}_v, \mathfrak{Q}_h, \mathfrak{Q}_s, \mathfrak{Q}_a$ and increment $\mathfrak{Q}^+$.

**Main declarations**

- `TopologicalSpace.IsPartibleDiagFamily`, `TopologicalSpace.isPartibleDiagFamily_semiNbhdDiagSet`, `TopologicalSpace.isPartibleDiagFamily_comp`, `TopologicalSpace.IsQuasiregularSpace.exists_disjoint_open_closure_subset_dense`, `TopologicalSpace.exists_closure_diagImage_subset_of_isPartibleDiagFamily`, and partibility preservation lemmas.
- `TopologicalSpace.diagAutGroup`, `TopologicalSpace.IsDiagHomogeneous`, monotonicity under diagonal operators, and `TopologicalSpace.diagAutGroup_semiNbhdDiagSet`.
- `TopologicalSpace.NormalSquareFunctor`, `TopologicalSpace.nsfDense`, `TopologicalSpace.nsfVert`, `TopologicalSpace.nsfHoriz`, `TopologicalSpace.nsfSection`, `TopologicalSpace.nsfAll`, `TopologicalSpace.NormalSquareFunctor.succ`, local characterizations, and order inequalities.

**Sources**: Engelking 1989, *General Topology*; [Reznichenko 2025](https://doi.org/10.1016/j.topol.2025.109556), *Classes of Baire spaces defined by semi-neighborhoods of the diagonal*


### Pettis's Theorem, Baire-Measurable Subgroups, and Automatic Continuity

`PaperLib.Topology.Baire.Pettis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Baire/Pettis.lean) · 96 public theorems · 0 definitions · 984 lines

This module develops the interaction between Baire category, sets with the property of Baire (`BaireMeasurableSet`), and topological group operations.

**Main declarations**

- `Set.sdiff_inv`, `Set.symmDiff_inv`, `Set.image_mul_left_symmDiff`, `Set.image_mul_right_symmDiff`: `@[to_additive]` equivariance of `\` and `∆` under inversion and translations.
- `Homeomorph.isNowhereDense_image`, `Homeomorph.isNowhereDense_preimage`, `Homeomorph.mem_residual_image`, `Homeomorph.mem_residual_preimage`, `Homeomorph.isMeagre_image`, `Homeomorph.isMeagre_preimage`, `Homeomorph.residualEq_image`, `Homeomorph.residualEq_preimage`, `Homeomorph.baireMeasurableSet_image`, `Homeomorph.baireMeasurableSet_preimage`: invariance of `IsNowhereDense`, residuality, meagreness, `=ᵇ`, and `BaireMeasurableSet` under homeomorphisms.
- `IsNowhereDense.smul_set`, `isNowhereDense_smul_set_iff`, `IsNowhereDense.inv`, `IsNowhereDense.iff_inv`, `isNowhereDense_image_mul_left_iff`, `isNowhereDense_image_mul_right_iff`, `Filter.map_smul_residual`, `IsMeagre.smul_set`, `isMeagre_smul_set_iff`, `BaireMeasurableSet.smul_set`, `baireMeasurableSet_smul_set_iff`, `Filter.map_inv_residual`, `IsMeagre.inv`, `IsMeagre.iff_inv`, `BaireMeasurableSet.inv`, `BaireMeasurableSet.iff_inv`, `Filter.map_mul_left_residual`, `Filter.map_mul_right_residual`, `IsMeagre.image_mul_left`, `IsMeagre.image_mul_right`, `BaireMeasurableSet.image_mul_left`, `BaireMeasurableSet.image_mul_right`: `@[to_additive]` invariance under group actions, inversion, and left/right translations.
- `div_subset_div_of_residualEq_isOpen`, `inv_mul_subset_inv_mul_of_residualEq_isOpen`, `mul_subset_mul_of_residualEq_isOpen`, `BaireMeasurableSet.nonempty_interior_div`, `BaireMeasurableSet.nonempty_interior_inv_mul`, `BaireMeasurableSet.one_mem_interior_div_self`, `BaireMeasurableSet.div_self_mem_nhds_one`, `BaireMeasurableSet.one_mem_interior_inv_mul_self`, `BaireMeasurableSet.inv_mul_self_mem_nhds_one`: Pettis's difference and product theorems and neighborhood-of-identity corollaries (`@[to_additive]`).
- `Subgroup.isOpen_of_baireMeasurableSet_of_not_isMeagre`, `Subgroup.isClopen_of_baireMeasurableSet_of_not_isMeagre`, `Subgroup.isMeagre_or_isClopen_of_baireMeasurableSet`, `Subgroup.not_isMeagre_of_countable_quotient`, `Subgroup.isClopen_of_baireMeasurableSet_of_countable_quotient`, `Subgroup.isOpen_of_baireMeasurableSet_of_countable_quotient`: openness and clopenness of non-meagre or countable-index Baire-measurable subgroups (`@[to_additive]`).
- `MonoidHom.continuous_of_baireMeasurable_preimage`, `MonoidHom.continuous_of_measurable`: automatic continuity of Baire-measurable and Borel group homomorphisms (`@[to_additive]`).
- `not_isOpen_Ioo_union_singleton`, `not_isClosed_Ioo_union_singleton`, `baireMeasurableSet_Ioo_union_singleton`, `not_isMeagre_Ioo_union_singleton`, `sub_self_Ioo_union_singleton_eq`, `zero_mem_interior_sub_self_Ioo_union_singleton`, `isMeagre_ratCast_range`, `baireMeasurableSet_ratCast_range`, `interior_ratCast_range_eq_empty`, `not_isOpen_ratCast_range`, `baireMeasurableSet_preimage_forcedDiscrete_rat`, `measurable_forcedDiscrete_rat`, `not_continuousAt_forcedDiscrete_rat`, `not_continuous_forcedDiscrete_rat`: domain-authentic positive and sharpness witnesses on $\mathbb{R}$ and $\mathbb{Q}$.

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Arhangel'skii & Tkachenko 2008](https://doi.org/10.2991/978-94-91216-35-0), *Topological Groups and Related Structures*; [Dales 2001](https://doi.org/10.1093/oso/9780198500131.001.0001), *Banach Algebras and Automatic Continuity*; [Pettis 1950](https://doi.org/10.2307/1969471), *On Continuity and Openness of Homomorphisms in Topological Groups*


### $\pi$-Compatible Topologies and Admissible Extensions

`PaperLib.Topology.Baire.PiCompatible` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Baire/PiCompatible.lean) · 41 public theorems · 4 definitions · 669 lines

This module develops the theory of $\pi$-networks between topologies, $\pi$-compatible topologies, and admissible extensions of topologies on an arbitrary type $X$. Two topologies $\tau$ and $\sigma$ on $X$ are $\pi$-compatible when each forms a $\pi$-network for the other; $\sigma$ is an admissible extension of $\tau$ when $\sigma \le \tau$ (every $\tau$-open set is $\sigma$-open) and $\tau$ is a $\pi$-network for $\sigma$.

**Main declarations**

- `TopologicalSpace.IsPiNetwork`, `TopologicalSpace.PiCompatible`, `TopologicalSpace.equivalence_piCompatible`: $\pi$-network relation and the equivalence relation of $\pi$-compatibility on `TopologicalSpace X`.
- `TopologicalSpace.IsAdmissibleExtension`, `TopologicalSpace.IsAdmissibleExtension.piCompatible`, `TopologicalSpace.IsAdmissibleExtension.of_le`, `TopologicalSpace.IsAdmissibleExtension.mono_right`: admissible extensions and their order-theoretic permanence properties.
- `TopologicalSpace.density`, `TopologicalSpace.PiCompatible.dense_iff`, `TopologicalSpace.PiCompatible.density_eq`: topological density and its invariance under $\pi$-compatibility.
- `TopologicalSpace.PiCompatible.isNowhereDense_iff`, `TopologicalSpace.PiCompatible.isMeagre_iff`, `TopologicalSpace.PiCompatible.exists_isOpen_union_isNowhereDense`, `TopologicalSpace.PiCompatible.baireMeasurableSet_iff`, `TopologicalSpace.PiCompatible.baireSpace_iff`, `TopologicalSpace.PiCompatible.exists_isGδ_subset_closure`: invariance of nowhere dense sets, meagre sets, sets with the Baire property, Baire spaces, and common $G_\delta$ $\pi$-networks under $\pi$-compatibility.
- `TopologicalSpace.PiCompatible.pi`, `TopologicalSpace.PiCompatible.baireSpace_pi_iff`: stability of $\pi$-compatibility, density, and the Baire property under arbitrary and finite products.
- `TopologicalSpace.IsAdmissibleExtension.exists_isOpen_subset_closure`, `TopologicalSpace.IsAdmissibleExtension.t0Space`, `TopologicalSpace.IsAdmissibleExtension.t1Space`, `TopologicalSpace.IsAdmissibleExtension.t2Space`, `TopologicalSpace.IsAdmissibleExtension.isFunctionallyHausdorff`: semi-openness of admissible extensions and preservation of $T_0$, $T_1$, $T_2$, and functional Hausdorffness.

**Sources**: Engelking 1989, *General Topology*; [Oxtoby 1980](https://doi.org/10.1007/978-1-4684-9339-9), *Measure and Category*; [Tall 1976](https://doi.org/10.2140/pjm.1976.62.275), *The density topology*; [Aarts & Lutzer 1974](https://openalex.org/W1585427119), *Completeness properties designed for recognizing Baire spaces*; [Oxtoby 1961](https://doi.org/10.4064/fm-49-2-157-166), *Cartesian products of Baire spaces*


### Polish Group Open Mapping Theorem and Splitting of Central Circle Extensions

`PaperLib.Topology.Baire.PolishGroupExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Baire/PolishGroupExtension.lean) · 5 public theorems · 2 definitions · 1,067 lines

This module develops two foundational structural results for Polish topological groups:

1. **Polish group open mapping theorem and compactness of extensions**: every continuous surjective homomorphism $f : G \to* K$ between Polish topological groups is an open map, proved via Pettis's theorem (`BaireMeasurableSet.div_self_mem_nhds_one`) and a successive-approximation scheme in a compatible complete metric on $G$. Via the generalized tube lemma, an extension of a compact group by a compact kernel along an open surjective continuous homomorphism is compact.
2. **Splitting of central `Circle`-extensions in compact abelian Polish groups**: if $G$ is a compact abelian Polish group, $p : G \to* \mathrm{Circle}$ is a continuous surjective homomorphism, and $\iota : \mathrm{Circle} \to* G$ is a continuous injective homomorphism with $\mathrm{range}(\iota) = \ker(p)$, then there exists a continuous homomorphism $s : \mathrm{Circle} \to* G$ with $p \circ s = \mathrm{id}$.
3. **Concrete witnesses on `Circle`**: non-degenerate instantiations on the central extension `MonoidHom.fst Circle Circle : Circle × Circle →* Circle`.

**Main declarations**

- `TopologicalGroup.isOpenMap_of_continuous_surjective_hom`
- `TopologicalGroup.isCompact_of_isCompact_ker_of_surjective`
- `TopologicalGroup.exists_continuous_section_of_central_circle_extension`
- `TopologicalGroup.isOpenMap_fst_circle`, `TopologicalGroup.exists_continuous_section_prod_circle`

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Arhangel'skii & Tkachenko 2008](https://doi.org/10.2991/978-94-91216-35-0), *Topological Groups and Related Structures*; [Pettis 1950](https://doi.org/10.2307/1969471), *On Continuity and Openness of Homomorphisms in Topological Groups*


### Kelley–Urysohn Two-Sided Complete Metric on Polish Topological Groups

`PaperLib.Topology.Baire.PolishGroupMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Baire/PolishGroupMetric.lean) · 3 public theorems · 0 definitions · 610 lines

This module constructs, for every Polish topological group $G$, a symmetric subadditive pre-norm $N \colon G \to [0, \infty)$ inducing the topology of $G$ via the left-invariant metric $d_L(x, y) = N(x^{-1} y)$ (obtained from Birkhoff–Kakutani metrization via `TopologicalGroup.exists_leftInvariant_metricSpace`) and the two-sided complete compatible metric $d(x, y) = N(x^{-1} y) + N(x y^{-1})$ (the Kelley–Urysohn construction). All results are proved under standard Lean axioms.

**Main declarations**

- `TopologicalGroup.exists_twoSidedMetric_of_polishGroup`: existence of the Kelley–Urysohn pre-norm and two-sided complete compatible metric on any Polish topological group.
- `TopologicalGroup.exists_twoSidedMetric_real`, `TopologicalGroup.exists_twoSidedMetric_circle`: concrete non-degenerate instantiations on `Multiplicative ℝ` and `Circle`.

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Arhangel'skii & Tkachenko 2008](https://doi.org/10.2991/978-94-91216-35-0), *Topological Groups and Related Structures*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54002), *Elements of Mathematics. General Topology. Part 2*


### Banach Category Baire Kernel, White's Product Baire Theorem, and Calbrix–Troallic's Theorem

`PaperLib.Topology.Baire.ProductBaire` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Baire/ProductBaire.lean) · 10 public theorems · 0 definitions · 674 lines

This module develops three foundational Baire-category theorems driving joint continuity of separately continuous maps:

1. **Banach-category nonempty open residual Baire kernel**: whenever a topological space $S$ is not meagre in itself, the interior of its Scheeffer–Kuratowski support $B := \mathrm{interior}(\mathrm{meagreSupport}(\mathrm{univ}))$ is open, nonempty, residual in $S$, and a Baire subspace (`TopologicalSpace.exists_nonempty_isOpen_baireSpace_of_not_isMeagre`).
2. **White's 1974 product Baire theorem**: the binary Cartesian product $X \times B$ (and symmetrically $B \times X$) of a Choquet space $X$ (`TopologicalSpace.IsChoquetSpace`) and an arbitrary Baire space $B$ (`BaireSpace`) is a Baire space (`TopologicalSpace.IsChoquetSpace.baireSpace_prod` and `TopologicalSpace.IsChoquetSpace.baireSpace_prod_right`), proved by Zorn's lemma construction of trees of pairwise disjoint open refinements guided by a winning Player II strategy in the Choquet game $G_X$.
3. **Calbrix–Troallic's 1979 joint continuity theorem**: for any separately continuous map $f : G \to Y \to Z$ into a pseudometrizable space $Z$ and any point $b \in Y$ with countably generated neighborhood filter $\mathcal{N}(b)$, the locus $\{x \in G \mid \mathrm{ContinuousAt}\ (\mathrm{uncurry}\ f)\ (x, b)\}$ is residual in $G$ (`TopologicalSpace.residual_continuousAt_of_separatelyContinuous`); when $G$ is a nonempty Baire space, this locus is dense in $G$ and in particular nonempty (`TopologicalSpace.dense_continuousAt_of_separatelyContinuous_of_baireSpace` and `TopologicalSpace.exists_continuousAt_of_separatelyContinuous_of_baireSpace`).

**Main results**

- `TopologicalSpace.nonempty_interior_meagreSupport_univ`, `TopologicalSpace.interior_meagreSupport_univ_mem_residual`, `TopologicalSpace.baireSpace_interior_meagreSupport_univ`, `TopologicalSpace.exists_nonempty_isOpen_baireSpace_of_not_isMeagre`: Banach-category open residual Baire kernel.
- `TopologicalSpace.IsChoquetSpace.baireSpace_prod`, `TopologicalSpace.IsChoquetSpace.baireSpace_prod_right`: White's 1974 product Baire theorem.
- `TopologicalSpace.residual_continuousAt_of_separatelyContinuous`, `TopologicalSpace.dense_continuousAt_of_separatelyContinuous_of_baireSpace`, `TopologicalSpace.exists_continuousAt_of_separatelyContinuous_of_baireSpace`: Calbrix–Troallic 1979 joint continuity theorem.
- `TopologicalSpace.not_baireSpace_real_prod_rat`, `TopologicalSpace.exists_separatelyContinuous_rat_real_nowhere_continuousAt_zero`: sharpness counterexamples on $\mathbb{Q}$.

**Sources**: [Oxtoby 1980](https://doi.org/10.1007/978-1-4684-9339-9), *Measure and Category*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; Engelking 1989, *General Topology*; [Oxtoby 1961](https://doi.org/10.4064/fm-49-2-157-166), *Cartesian products of Baire spaces*; [Krom 1974](https://doi.org/10.1090/s0002-9939-1974-0334138-9), *Cartesian Products of Metric Baire Spaces*; [Aarts & Lutzer 1974](https://openalex.org/W1585427119), *Completeness properties designed for recognizing Baire spaces*; [Banach 1930](https://doi.org/10.4064/fm-16-1-395-398), *Théorème sur les ensembles de première catégorie*; [Namioka 1974](https://doi.org/10.2140/pjm.1974.51.515), *Separate continuity and joint continuity*


### Oxtoby Pseudo-Completeness, Feebly Open Maps, and Aarts–Lutzer Invariance

`PaperLib.Topology.Baire.PseudoComplete` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Baire/PseudoComplete.lean) · 54 public theorems · 5 definitions · 929 lines

This module develops quasi-regular spaces, nested-closure $\pi$-base sequences, Oxtoby pseudo-complete spaces, and feebly open maps on general topological spaces, following Oxtoby (1961) and Aarts–Lutzer (1973, 1974). All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `TopologicalSpace.IsQuasiRegularSpace`: quasi-regular topological spaces.
- `TopologicalSpace.HasPseudoCompletePiBases`: spaces admitting a nested-closure sequence of $\pi$-bases.
- `TopologicalSpace.IsPseudoCompleteSpace`: Oxtoby pseudo-complete spaces (quasi-regular spaces admitting a nested-closure sequence of $\pi$-bases).
- `TopologicalSpace.IsFeeblyOpenMap`: feebly (somewhat) open maps between topological spaces.
- `TopologicalSpace.CofiniteNat`: $\mathbb{N}$ equipped with the cofinite topology, used to separate nested-closure $\pi$-base sequences from quasi-regularity and the Baire property.

**Main results**

- `TopologicalSpace.HasPseudoCompletePiBases.baireSpace_of_isQuasiRegularSpace`, `TopologicalSpace.IsPseudoCompleteSpace.baireSpace`: Oxtoby's theorem that every pseudo-complete space is a Baire space.
- `TopologicalSpace.IsPseudoCompleteSpace.of_completeSpace_pseudoMetricSpace`, `TopologicalSpace.IsPseudoCompleteSpace.of_isCompletelyPseudoMetrizableSpace`, `TopologicalSpace.IsPseudoCompleteSpace.of_isCompletelyMetrizableSpace`, `TopologicalSpace.IsPseudoCompleteSpace.of_polishSpace`, `TopologicalSpace.IsPseudoCompleteSpace.of_weaklyLocallyCompactSpace_regularSpace`, `TopologicalSpace.IsPseudoCompleteSpace.of_locallyCompactSpace_r1Space`, `TopologicalSpace.IsPseudoCompleteSpace.of_locallyCompactSpace_t2Space`: fundamental metric and locally compact sources of pseudo-complete spaces.
- `IsOpen.isQuasiRegularSpace`, `IsOpen.hasPseudoCompletePiBases`, `IsOpen.isPseudoCompleteSpace`, `TopologicalSpace.IsQuasiRegularSpace.prod`, `TopologicalSpace.HasPseudoCompletePiBases.prod`, `TopologicalSpace.IsPseudoCompleteSpace.prod`, `Homeomorph.isQuasiRegularSpace_iff`, `Homeomorph.hasPseudoCompletePiBases_iff`, `Homeomorph.isPseudoCompleteSpace_iff`: permanence under empty spaces, open subspaces, binary Cartesian products, and homeomorphisms.
- `TopologicalSpace.IsIrreducibleMap.closure_smallImage_eq_image_closure`, `TopologicalSpace.IsIrreducibleMap.isQuasiRegularSpace_iff`, `TopologicalSpace.IsIrreducibleMap.hasPseudoCompletePiBases_iff`, `TopologicalSpace.IsIrreducibleMap.isPseudoCompleteSpace_iff`, `TopologicalSpace.IsIrreducibleMap.isPseudoCompleteSpace_iff_of_compactSpace_t2Space`: Aarts–Lutzer invariance along continuous closed irreducible surjections without compactness or Hausdorff assumptions.
- `TopologicalSpace.IsFeeblyOpenMap.comp`, `TopologicalSpace.IsFeeblyOpenMap.dense_preimage`, `TopologicalSpace.IsFeeblyOpenMap.baireSpace`, `TopologicalSpace.IsFeeblyOpenMap.hasPseudoCompletePiBases_of_completelyPseudoMetrizable`, `TopologicalSpace.IsFeeblyOpenMap.isQuasiRegularSpace_of_weaklyLocallyCompact_surjective`, `TopologicalSpace.IsFeeblyOpenMap.isPseudoCompleteSpace_of_locallyCompact_polish_bijective`: transfer of Baireness, quasi-regularity, and pseudo-completeness along feebly open maps.
- `TopologicalSpace.isPseudoCompleteSpace_real`, `TopologicalSpace.isPseudoCompleteSpace_real_prod_real`, `TopologicalSpace.not_hasPseudoCompletePiBases_rat`, `TopologicalSpace.hasPseudoCompletePiBases_cofiniteNat`, `TopologicalSpace.not_isQuasiRegularSpace_cofiniteNat`, `TopologicalSpace.not_baireSpace_cofiniteNat`: concrete witnesses on $\mathbb{R}$, $\mathbb{R} \times \mathbb{R}$, $\mathbb{Q}$, and `TopologicalSpace.CofiniteNat`.

**Sources**: [Oxtoby 1980](https://doi.org/10.1007/978-1-4684-9339-9), *Measure and Category*; Engelking 1989, *General Topology*; [Oxtoby 1961](https://doi.org/10.4064/fm-49-2-157-166), *Cartesian products of Baire spaces*; [Aarts & Lutzer 1973](https://doi.org/10.2140/pjm.1973.48.1), *Pseudo-completeness and the product of Baire spaces*; [Aarts & Lutzer 1974](https://openalex.org/W1585427119), *Completeness properties designed for recognizing Baire spaces*


### Pseudocomplete Spaces, Oxtoby's Product Theorem, and Complete Uniformities

`PaperLib.Topology.Baire.Pseudocomplete` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Baire/Pseudocomplete.lean) · 40 public theorems · 2 definitions · 837 lines

This module develops Oxtoby's theory of pseudocomplete topological spaces (`TopologicalSpace.IsPseudocompleteSpace`), locally countable $\pi$-bases (`TopologicalSpace.IsLocallyCountablePiBase`), Oxtoby's Baire category theorem for pseudocomplete spaces, subspace permanence for open and dense $G_\delta$ subsets under local countable compactness, pseudocompleteness of completely pseudometrizable spaces, locally compact regular spaces, regular feebly compact and countably compact spaces, and completely regular pseudocompact spaces, Oxtoby's arbitrary Cartesian product theorem via tail-extendable $\pi$-base sequences, pseudocompleteness of complete uniform spaces with countably generated or totally bounded uniformities, and domain-authentic positive and negative witnesses on $\mathbb{R}$, $[0, 1]$, $\mathbb{R} \to \mathbb{R}$, $\mathbb{Q}$, and `CofiniteTopology ℕ`.

**Main declarations**

- `TopologicalSpace.IsLocallyCountablePiBase`, `TopologicalSpace.isLocallyCountablePiBase_def`, `TopologicalSpace.isLocallyCountablePiBase_iff`, `TopologicalSpace.IsLocallyCountablePiBase.isPiBase`, `TopologicalSpace.IsLocallyCountablePiBase.countable_subset`, `TopologicalSpace.IsPiBase.isLocallyCountablePiBase`, `Homeomorph.isLocallyCountablePiBase_image`, `Homeomorph.isLocallyCountablePiBase_image_iff`: locally countable $\pi$-bases and homeomorphism invariance.
- `TopologicalSpace.IsPseudocompleteSpace`, `TopologicalSpace.isPseudocompleteSpace_iff`, `TopologicalSpace.IsPseudocompleteSpace.isQuasiregular`, `TopologicalSpace.instIsPseudocompleteSpaceOfIsEmpty`, `Homeomorph.isPseudocompleteSpace`, `Homeomorph.isPseudocompleteSpace_iff`: pseudocomplete spaces, empty-space instance, and homeomorphism invariance.
- `TopologicalSpace.IsPseudocompleteSpace.toBaireSpace`: Oxtoby's Baire theorem for pseudocomplete spaces.
- `TopologicalSpace.IsQuasiregularSpace.of_dense`, `IsOpen.isQuasiregularSpace`, `IsOpen.isPseudocompleteSpace`, `TopologicalSpace.IsPseudocompleteSpace.of_isGδ_of_dense_of_countablyCompact`: quasiregularity and pseudocompleteness of open and dense $G_\delta$ subspaces.
- `TopologicalSpace.IsPseudocompleteSpace.of_completelyPseudoMetrizable`, `TopologicalSpace.IsPseudocompleteSpace.of_regularSpace_locallyCompactSpace`, `TopologicalSpace.IsPseudocompleteSpace.of_regularSpace_feeblyCompactSpace`, `TopologicalSpace.IsPseudocompleteSpace.of_regularSpace_countablyCompactSpace`, `BaireSpace.of_regularSpace_countablyCompactSpace`, `TopologicalSpace.IsPseudocompleteSpace.of_completelyRegularSpace_isPseudocompact`, `BaireSpace.of_completelyRegularSpace_isPseudocompact`: fundamental classes of pseudocomplete spaces and Baire corollaries.
- `TopologicalSpace.IsQuasiregularSpace.pi`, `TopologicalSpace.exists_tail_pseudocomplete_piBase`, `TopologicalSpace.IsPseudocompleteSpace.pi`, `TopologicalSpace.instIsPseudocompleteSpacePi`, `baireSpace_pi_of_isPseudocompleteSpace`, `baireSpace_pi_of_completelyPseudoMetrizable`: Oxtoby's arbitrary Cartesian product theorem and Baire product corollaries.
- `UniformSpace.isPiBase_open_entourage_ball_diam`, `UniformSpace.IsPseudocompleteSpace.of_completeSpace_isCountablyGenerated`, `UniformSpace.baireSpace_of_completeSpace_isCountablyGenerated`, `UniformSpace.IsPseudocompleteSpace.of_completeSpace_totallyBounded`, `UniformSpace.baireSpace_of_completeSpace_totallyBounded`: complete uniform space criteria.
- `TopologicalSpace.isLocallyCountablePiBase_countableBasis_sdiff_empty_real`, `TopologicalSpace.not_isLocallyCountablePiBase_empty_real`, `TopologicalSpace.isPseudocompleteSpace_real`, `TopologicalSpace.isPseudocompleteSpace_unitInterval`, `TopologicalSpace.isPseudocompleteSpace_real_fun_real`, `baireSpace_real_fun_real`, `TopologicalSpace.not_isPseudocompleteSpace_rat`, `TopologicalSpace.not_isPseudocompleteSpace_cofiniteNat`: positive and negative witnesses.

**Sources**: [Oxtoby 1980](https://doi.org/10.1007/978-1-4684-9339-9), *Measure and Category*; Engelking 1989, *General Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54002), *Elements of Mathematics. General Topology. Part 2*; [Oxtoby 1961](https://doi.org/10.4064/fm-49-2-157-166), *Cartesian products of Baire spaces*; [Aarts & Lutzer 1974](https://openalex.org/W1585427119), *Completeness properties designed for recognizing Baire spaces*; [Aarts & Lutzer 1973](https://doi.org/10.2140/pjm.1973.48.1), *Pseudo-completeness and the product of Baire spaces*


### Quasiopen Sets, Quasicontinuous Maps, and Selections of Irreducible Surjections

`PaperLib.Topology.Baire.Quasicontinuous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Baire/Quasicontinuous.lean) · 44 public theorems · 2 definitions · 468 lines

A subset $A$ of a topological space $X$ is **quasiopen** (or *semi-open*, Kempisty 1932; Levine

**Main definitions**

- `TopologicalSpace.IsQuasiopen`: a subset $A \subseteq X$ satisfying $A \subseteq \mathrm{cl}(\mathrm{int}(A))$.
- `TopologicalSpace.IsQuasicontinuous`: a map $f : X \to Y$ whose preimage of every open subset of $Y$ is quasiopen in $X$.

**Main results**

- `IsOpen.isQuasiopen`, `TopologicalSpace.IsQuasiopen.closure_eq_closure_interior`, `TopologicalSpace.IsQuasiopen.mono_closure`, `TopologicalSpace.isQuasiopen_iff_exists_isOpen_subset_closure`, `TopologicalSpace.isQuasiopen_sUnion`, `IsOpen.inter_isQuasiopen`, `TopologicalSpace.IsQuasiopen.preimage_of_isOpenMap`: calculus of quasiopen sets, Levine's closure-sandwich permanence, arbitrary union stability, Kempisty's open-intersection lemma, and stability under preimages of continuous open maps.
- `Continuous.isQuasicontinuous`, `TopologicalSpace.isQuasicontinuous_iff_forall_open_nhds`, `TopologicalSpace.IsQuasicontinuous.comp_continuous`, `TopologicalSpace.IsQuasicontinuous.comp_isOpenMap`, `Topology.IsOpenEmbedding.isQuasicontinuous_comp`, `TopologicalSpace.IsQuasicontinuous.domRestrict_isOpen`, `TopologicalSpace.IsQuasicontinuous.eq_of_continuous_of_eqOn_dense`: pointwise open-neighborhood characterization, composition and open-restriction permanence, and Hausdorff dense uniqueness against continuous maps.
- `TopologicalSpace.IsIrreducibleMap.isQuasicontinuous_of_rightInverse`, `TopologicalSpace.IsIrreducibleMap.isQuasicontinuous_surjInv`, `TopologicalSpace.IsIrreducibleMap.exists_isQuasicontinuous_rightInverse`: every right inverse of an irreducible continuous surjection from a compact space onto a Hausdorff space is quasicontinuous.
- `TopologicalSpace.isQuasiopen_Ico_zero_one`, `TopologicalSpace.not_isOpen_Ico_zero_one`, `TopologicalSpace.not_isQuasiopen_singleton_zero_real`, `TopologicalSpace.isQuasicontinuous_ite_le_zero`, `TopologicalSpace.not_continuous_ite_le_zero`, `TopologicalSpace.not_isQuasicontinuous_indicator_singleton_zero`, `TopologicalSpace.isQuasicontinuous_of_rightInverse_gluedIntervalMap`, `TopologicalSpace.not_continuous_of_rightInverse_gluedIntervalMap`: concrete separating witnesses on $\mathbb{R}$ and on `TopologicalSpace.gluedIntervalMap`.

**Sources**: Engelking 1989, *General Topology*; [Levine 1963](https://doi.org/10.1080/00029890.1963.11990039), *Semi-Open Sets and Semi-Continuity in Topological Spaces*; [Neubrunn 1988](https://doi.org/10.2307/44151947), *Quasi-continuity*


### Complete Boolean Algebra of Regular Open Sets and Sikorski–Loomis Baire Isomorphism

`PaperLib.Topology.Baire.RegularOpen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Baire/RegularOpen.lean) · 95 public theorems · 9 definitions · 962 lines

Regularizing joins via $U \vee V = \mathrm{int}(\overline{U \cup V})$, complements via $U^c = (\overline{U})^c = \mathrm{int}(X \setminus U)$, arbitrary joins via $\bigvee \mathcal{S} = \mathrm{int}(\overline{\bigcup \mathcal{S}})$, and arbitrary meets via $\bigwedge \mathcal{S} = \mathrm{int}(\bigcap \mathcal{S})$ equips `TopologicalSpace.RegularOpen X` with a canonical `CompleteBooleanAlgebra` structure. Every open set $U \subseteq X$ satisfies $U =_b \mathrm{int}(\overline{U})$ modulo meagre sets, so every `BaireMeasurableSet` admits a regular-open representative, and the Boolean and countable lattice operations on `TopologicalSpace.RegularOpen X` agree modulo meagre sets with the set-theoretic operations. Passing to `TopologicalSpace.BaireMeasurableQuotient X` yields a surjective Boolean homomorphism `TopologicalSpace.RegularOpen.toBaireMeasurableQuotient` preserving countable suprema and infima, which upgrades on any `BaireSpace` to the Sikorski–Loomis order isomorphism `TopologicalSpace.regularOpenOrderIsoBaireMeasurableQuotient` with explicit inverse $[s] \mapsto \mathrm{int}(\mathrm{meagreSupport}(s))$, equipping `TopologicalSpace.BaireMeasurableQuotient X` with a `CompleteBooleanAlgebra` structure.

**Main declarations**

- `TopologicalSpace.isRegularOpen_interior_sInter`, `TopologicalSpace.isRegularOpen_interior_iInter`, `TopologicalSpace.RegularOpen`, `TopologicalSpace.RegularOpen.ofSet`, `TopologicalSpace.RegularOpen.instCompleteBooleanAlgebra`.
- `IsOpen.isNowhereDense_interior_closure_diff`, `IsOpen.residualEq_interior_closure`, `BaireMeasurableSet.exists_isRegularOpen_residualEq`, `BaireMeasurableSet.iff_residualEq_isRegularOpen`, `BaireMeasurableSet.iff_exists_regularOpen_residualEq`, `BaireMeasurableSet.regularOpenRep`.
- `TopologicalSpace.IsRegularOpen.residualEq_iff_eq`, `TopologicalSpace.RegularOpen.coe_residualEq_iff_eq`, `BaireMeasurableSet.existsUnique_regularOpen_residualEq`, `IsOpen.meagreSupport_eq_closure`, `BaireMeasurableSet.coe_regularOpenRep_eq_interior_meagreSupport`, `TopologicalSpace.baireSpace_iff_forall_regularOpen_residualEq_imp_eq`.
- `TopologicalSpace.BaireMeasurableSubtype`, `TopologicalSpace.BaireMeasurableQuotient`, `TopologicalSpace.BaireMeasurableQuotient.instBooleanAlgebra`, `TopologicalSpace.RegularOpen.toBaireMeasurableQuotient`, `TopologicalSpace.RegularOpen.toBaireMeasurableQuotient_iSup_eq_mk`, `TopologicalSpace.RegularOpen.toBaireMeasurableQuotient_iInf_eq_mk`, `TopologicalSpace.RegularOpen.isLUB_range_toBaireMeasurableQuotient`, `TopologicalSpace.RegularOpen.isGLB_range_toBaireMeasurableQuotient`, `TopologicalSpace.regularOpenOrderIsoBaireMeasurableQuotient`, `TopologicalSpace.coe_regularOpenOrderIsoBaireMeasurableQuotient_symm_mk`, `TopologicalSpace.BaireMeasurableQuotient.instCompleteBooleanAlgebra`.
- `TopologicalSpace.RegularOpen.Ioo`, `TopologicalSpace.RegularOpen.ssubset_coe_sup_Ioo_zero_one_two`, `TopologicalSpace.RegularOpen.union_Ioo_residualEq_Ioo_zero_two`, `TopologicalSpace.RegularOpen.bot_ne_top_rat`, `TopologicalSpace.RegularOpen.coe_bot_residualEq_coe_top_rat`, `TopologicalSpace.RegularOpen.not_injective_toBaireMeasurableQuotient_rat`.

**Sources**: [Sikorski 1969](https://doi.org/10.1007/978-3-642-85820-8), *Boolean Algebras*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Oxtoby 1980](https://doi.org/10.1007/978-1-4684-9339-9), *Measure and Category*


### Resolvable, Irresolvable, and Strongly Irresolvable Spaces

`PaperLib.Topology.Baire.ResolvableSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Baire/ResolvableSpace.lean) · 27 public theorems · 2 definitions · 545 lines

A topological space $X$ is *irresolvable* (`TopologicalSpace.IsIrresolvable`) if every two dense subsets of $X$ intersect, and *strongly irresolvable* (`TopologicalSpace.IsStronglyIrresolvable`) if $X$ is nonempty and every nonempty open subset of $X$ is irresolvable (equivalently, $X$ is nonempty and the intersection of any two dense subsets of $X$ is dense). Resolvability is the negation of irresolvability: $X$ admits a partition into two disjoint dense subsets.

**Main definitions**

- `TopologicalSpace.IsIrresolvable`: predicate asserting that every two dense subsets of a topological space intersect.
- `TopologicalSpace.IsStronglyIrresolvable`: predicate asserting that a topological space is nonempty and every nonempty open subset is irresolvable.

**Main results**

- `TopologicalSpace.isIrresolvable_def`, `TopologicalSpace.isIrresolvable_iff`, `TopologicalSpace.IsIrresolvable.nonempty`, `TopologicalSpace.not_isIrresolvable_iff_exists_disjoint_dense`: definitional API, nonemptiness, and disjoint dense set characterization of resolvability.
- `TopologicalSpace.isStronglyIrresolvable_def`, `TopologicalSpace.isStronglyIrresolvable_iff`, `TopologicalSpace.IsStronglyIrresolvable.nonempty`, `TopologicalSpace.IsStronglyIrresolvable.isIrresolvable`, `TopologicalSpace.IsStronglyIrresolvable.open_subtype`: definitional API and stability under nonempty open subspaces.
- `TopologicalSpace.IsStronglyIrresolvable.nonempty_interior_of_notMem_nowhereDenseIdeal`, `TopologicalSpace.IsStronglyIrresolvable.card_le_of_isModAntichain_nowhereDenseIdeal`, `TopologicalSpace.IsStronglyIrresolvable.isSaturated_succ_nowhereDenseIdeal`, `TopologicalSpace.IsStronglyIrresolvable.isSaturated_aleph_one_nowhereDenseIdeal`: interior criterion and `(#X)⁺`-saturation (hence `ℵ₁`-saturation in the countable case) of the nowhere dense ideal.
- `TopologicalSpace.IsStronglyIrresolvable.mem_complFilter_nowhereDenseIdeal_iff_dense`, `TopologicalSpace.IsStronglyIrresolvable.dense_inter`, `TopologicalSpace.isStronglyIrresolvable_iff_forall_dense_inter`: identification of the dual filter with dense sets and characterization of strong irresolvability via density of binary intersections of dense sets.
- `TopologicalSpace.not_isIrresolvable_of_iUnion_eq_univ`, `TopologicalSpace.IsIrresolvable.exists_isOpen_nonempty_isStronglyIrresolvable`: the Comfort–Feng union theorem and existence of a nonempty open strongly irresolvable subspace.
- `TopologicalSpace.isStronglyIrresolvable_discrete`, `TopologicalSpace.isStronglyIrresolvable_subsingleton`, `TopologicalSpace.isStronglyIrresolvable_unit`, `TopologicalSpace.isStronglyIrresolvable_nat_discrete`, `TopologicalSpace.not_isIrresolvable_of_isEmpty`, `TopologicalSpace.not_isIrresolvable_empty`, `TopologicalSpace.not_isIrresolvable_indiscrete`, `TopologicalSpace.not_isIrresolvable_indiscrete_bool`, `TopologicalSpace.not_isIrresolvable_real`: positive and negative witnesses.

**Sources**: Engelking 1989, *General Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Hewitt 1943](https://doi.org/10.1215/s0012-7094-43-01029-4), *A problem of set-theoretic topology*


### Semi-Neighborhoods of the Diagonal and Relation Family Operators

`PaperLib.Topology.Baire.SemiNbhdDiag` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Baire/SemiNbhdDiag.lean) · 121 public theorems · 24 definitions · 1,032 lines

This module develops relational calculus on $X \times X$, semi-neighborhoods of the diagonal, the refinement preorder and upper closure on relation families, composition and closure operators, transfinite iterates, and open/clopen subspace restriction equivalences.

**Main declarations**

- `TopologicalSpace.diagSlice`, `TopologicalSpace.diagImage`, `TopologicalSpace.diagRestrict`, `TopologicalSpace.diagComp`, `TopologicalSpace.vertClosure`, `TopologicalSpace.IsSemiOpenRel`, `TopologicalSpace.IsSemiNbhdDiag`, `TopologicalSpace.semiNbhdDiagSet`, `TopologicalSpace.diagSlice_closure_eq_biInter_nhds`, `TopologicalSpace.closure_eq_biInter_vertClosure_diagComp`.
- `TopologicalSpace.RelFamilyLE`, `TopologicalSpace.RelFamilyEquiv`, `TopologicalSpace.diagId`, `TopologicalSpace.diagFamilyRestrict`, `TopologicalSpace.diagUpper`, `TopologicalSpace.diagPlus`, `TopologicalSpace.diagVert`, `TopologicalSpace.diagClos`, `TopologicalSpace.diagPlusClos`, `TopologicalSpace.diagSeqEval`, `TopologicalSpace.diagIter`, `TopologicalSpace.diagClosSeqEval`, `TopologicalSpace.diagClosIter`, and subspace equivalences.

**Sources**: Engelking 1989, *General Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Reznichenko 2025](https://doi.org/10.1016/j.topol.2025.109556), *Classes of Baire spaces defined by semi-neighborhoods of the diagonal*


### Semiregular Characterizations and Diagonal Section Properties of CDP Spaces

`PaperLib.Topology.Baire.SemiregularCDPBaire` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Baire/SemiregularCDPBaire.lean) · 20 public theorems · 3 definitions · 1,052 lines

This module characterizes $\mathrm{CDP}$-nonmeager and $\mathrm{CDP}$-Baire spaces in the presence of semiregularity and $\pi$-semiregularity, establishes lifting and metrizable-subspace criteria, proves the diagonal section properties of $\mathrm{CDP}$-nonmeager and $\mathrm{CDP}$-Baire spaces, and constructs separating witnesses on $\mathbb{R}$, $\mathbb{Q}$, and $\mathbb{R} \oplus \mathbb{Q}$.

**Main declarations**

- `TopologicalSpace.IsPiSemiregularSpace`, `TopologicalSpace.IsSemiregularAt`: $\pi$-semiregularity and pointwise semiregularity.
- `TopologicalSpace.IsCDPNonmeager.exists_isOpen_dense_isCDPZeroSpace`, `TopologicalSpace.isCDPNonmeager_of_isCDPZeroSpace_of_isSemiregularAt`, `TopologicalSpace.isCDPNonmeager_of_isCDPBaire_of_isSemiregularAt`, `TopologicalSpace.isCDPNonmeager_tfae`, `TopologicalSpace.isCDPBaire_tfae`, `TopologicalSpace.isCDPNonmeager_of_metrizableSpace_not_isMeagre_subspace`: semiregular characterizations and metrizable-subspace criterion.
- `TopologicalSpace.IsCDPNonmeager.exists_isOpen_dense_prod_subset`, `TopologicalSpace.IsCDPBaire.exists_isOpen_subset_dense_prod_subset`: diagonal section properties for almost-neighborhoods of the diagonal.
- `TopologicalSpace.isCDPBaire_real`, `TopologicalSpace.not_isCDPNonmeager_rat`, `TopologicalSpace.isCDPNonmeager_and_not_isCDPBaire_real_sum_rat`: concrete witnesses.

**Sources**: Engelking 1989, *General Topology*; [Reznichenko 2025](https://doi.org/10.1016/j.topol.2025.109556), *Classes of Baire spaces defined by semi-neighborhoods of the diagonal*


### $\sigma$-Discrete Set Families, Hansell's Borel Union Theorems, and Stone--Montgomery Refinements

`PaperLib.Topology.Baire.SigmaDiscreteFamily` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Baire/SigmaDiscreteFamily.lean) · 44 public theorems · 3 definitions · 895 lines

This module develops indexed $\sigma$-discrete families (`TopologicalSpace.IsSigmaDiscreteFamily`), unindexed discrete and $\sigma$-discrete collections of subsets (`TopologicalSpace.IsDiscreteSetFamily`, `TopologicalSpace.IsSigmaDiscreteSetFamily`), Hansell's $F_\sigma$ ($\boldsymbol{\Sigma}^0_2$) and $G_\delta$ ($\boldsymbol{\Pi}^0_2$) union theorems, Stone's $\sigma$-discrete open refinement theorem and small-extended-diameter open covers, Montgomery's pairwise disjoint $\sigma$-discrete $F_\sigma$ partition refinement lemma, and concrete integer and rational singleton witnesses on $\mathbb{R}$.

**Main declarations**

- `TopologicalSpace.IsSigmaDiscreteFamily`, `TopologicalSpace.isSigmaDiscreteFamily_def`, `TopologicalSpace.isSigmaDiscreteFamily_iff`, `TopologicalSpace.IsDiscreteFamily.isSigmaDiscreteFamily`, `TopologicalSpace.IsSigmaDiscreteFamily.mono`, `TopologicalSpace.IsDiscreteFamily.isDiscreteSetFamily_range`, `TopologicalSpace.IsSigmaDiscreteFamily.isSigmaDiscreteSetFamily_range`: indexed $\sigma$-discrete families and passage to range collections.
- `TopologicalSpace.IsDiscreteSetFamily`, `TopologicalSpace.isDiscreteSetFamily_def`, `TopologicalSpace.isDiscreteSetFamily_iff`, `TopologicalSpace.isDiscreteSetFamily_iff_isDiscreteFamily_coe`, `TopologicalSpace.isDiscreteSetFamily_empty`, `TopologicalSpace.isDiscreteSetFamily_singleton`, `TopologicalSpace.IsDiscreteSetFamily.mono`, `TopologicalSpace.IsDiscreteSetFamily.pairwiseDisjoint`, `TopologicalSpace.IsDiscreteSetFamily.image_closure`, `TopologicalSpace.IsDiscreteSetFamily.image_inter`, `TopologicalSpace.IsDiscreteSetFamily.image_preimage_subtypeVal`, `TopologicalSpace.IsDiscreteSetFamily.image_diff`, `TopologicalSpace.IsDiscreteSetFamily.isClosed_sUnion`: discrete collections of subsets and permanence properties.
- `TopologicalSpace.IsSigmaDiscreteSetFamily`, `TopologicalSpace.isSigmaDiscreteSetFamily_def`, `TopologicalSpace.isSigmaDiscreteSetFamily_iff`, `TopologicalSpace.IsDiscreteSetFamily.isSigmaDiscreteSetFamily`, `TopologicalSpace.isSigmaDiscreteSetFamily_empty`, `TopologicalSpace.isSigmaDiscreteSetFamily_singleton`, `Set.Countable.isSigmaDiscreteSetFamily`, `TopologicalSpace.IsSigmaDiscreteSetFamily.mono`, `TopologicalSpace.IsSigmaDiscreteSetFamily.iUnion_nat`, `TopologicalSpace.IsSigmaDiscreteSetFamily.iUnion`, `TopologicalSpace.IsSigmaDiscreteSetFamily.union`, `TopologicalSpace.IsSigmaDiscreteSetFamily.image_closure`, `TopologicalSpace.IsSigmaDiscreteSetFamily.image_inter`, `TopologicalSpace.IsSigmaDiscreteSetFamily.image_preimage_subtypeVal`, `TopologicalSpace.IsSigmaDiscreteSetFamily.image_diff`: $\sigma$-discrete collections of subsets and countable-union, subfamily, closure, trace, pullback, and difference permanence.
- `TopologicalSpace.IsDiscreteSetFamily.isBoldfaceSigma0_two_sUnion`, `TopologicalSpace.IsSigmaDiscreteSetFamily.isBoldfaceSigma0_two_sUnion`, `TopologicalSpace.IsDiscreteSetFamily.isGδ_sUnion`: Hansell's $F_\sigma$ union theorem on arbitrary topological spaces and $G_\delta$ union theorem on pseudometrizable spaces.
- `TopologicalSpace.exists_isSigmaDiscreteFamily_isOpen_refinement`, `TopologicalSpace.exists_isSigmaDiscreteSetFamily_isOpen_refinement`, `TopologicalSpace.exists_isSigmaDiscreteSetFamily_isOpen_ediam_lt`: Stone's $\sigma$-discrete open refinement theorem on pseudo-extended-metric spaces and small-diameter $\sigma$-discrete open covers on pseudometric spaces.
- `TopologicalSpace.exists_isDiscreteFamily_isBoldfaceSigma0_two_refinement_wellFoundedLT`, `TopologicalSpace.exists_isDiscreteFamily_isBoldfaceSigma0_two_partition_refinement`, `TopologicalSpace.exists_isSigmaDiscreteSetFamily_isBoldfaceSigma0_two_partition_refinement`: Montgomery's pairwise disjoint $\sigma$-discrete $F_\sigma$ partition refinement lemma.
- `TopologicalSpace.isDiscreteSetFamily_singleton_int_real`, `TopologicalSpace.isSigmaDiscreteSetFamily_singleton_rat_real`, `TopologicalSpace.not_isDiscreteSetFamily_singleton_rat_real`: concrete discrete and non-discrete $\sigma$-discrete singleton collections on $\mathbb{R}$.

**Sources**: Engelking 1989, *General Topology*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Srivastava 1998](https://doi.org/10.1007/b98956), *A Course on Borel Sets*; [Hansell 1971](https://doi.org/10.1090/s0002-9947-1971-0288228-1), *Borel Measurable Mappings for Nonseparable Metric Spaces*; [Stone 1948](https://doi.org/10.1090/s0002-9904-1948-09118-2), *Paracompactness and product spaces*


### Hansell Function Bases, Normed-Space Uniform Limits, and the Fosgerau--Rogers and Stegall Criteria

`PaperLib.Topology.Baire.SigmaDiscreteMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Baire/SigmaDiscreteMap.lean) · 33 public theorems · 4 definitions · 938 lines

This module develops Hansell function bases (`TopologicalSpace.IsFunctionBase`) and $\sigma$-discrete maps (`TopologicalSpace.IsSigmaDiscreteMap`), the Rolewicz--Stegall uniform limit theorem for Baire class one maps into arbitrary real seminormed spaces, the Fosgerau--Rogers--Hansell characterization of Baire class one maps via $F_\sigma$-measurability and $\sigma$-discrete bases, Stegall's closed-set small-oscillation criterion, and concrete step-function and separation witnesses on $\mathbb{R}$.

**Main declarations**

- `TopologicalSpace.IsFunctionBase`, `TopologicalSpace.isFunctionBase_def`, `TopologicalSpace.isFunctionBase_iff`, `TopologicalSpace.isFunctionBase_iff_sUnion_subset`, `TopologicalSpace.isFunctionBase_univ`, `TopologicalSpace.IsFunctionBase.mono`, `TopologicalSpace.isFunctionBase_const`, `Continuous.comp_isFunctionBase`, `TopologicalSpace.IsFunctionBase.preimage_comp`, `TopologicalSpace.isFunctionBase_of_const_on_cover`: Hansell bases for maps into topological spaces and permanence properties.
- `TopologicalSpace.IsSigmaDiscreteMap`, `TopologicalSpace.isSigmaDiscreteMap_def`, `TopologicalSpace.isSigmaDiscreteMap_iff`, `TopologicalSpace.isSigmaDiscreteMap_const`, `Continuous.comp_isSigmaDiscreteMap`, `TopologicalSpace.IsSigmaDiscreteMap.comp_continuous`, `TopologicalSpace.isSigmaDiscreteMap_of_secondCountableTopology`, `TopologicalSpace.isBaireOne_of_isSigmaDiscreteSetFamily_isFunctionBase`, `TopologicalSpace.isBaireOne_and_isSigmaDiscreteMap_of_const_on_sigmaDiscrete_cover`: $\sigma$-discrete maps, automatic $\sigma$-discreteness into second-countable codomains, and Hansell's $F_\sigma$-measurability bridge.
- `IsBaireClassOne.of_tendstoUniformly`, `IsBaireClassOne.of_forall_norm_sub_le`: Rolewicz--Stegall uniform limit theorem for Baire class one maps from arbitrary topological spaces into real seminormed spaces.
- `Descriptive.IsBaireOne.isBaireClassOne_of_isSigmaDiscreteMap`: Fosgerau--Rogers--Hansell theorem deducing `IsBaireClassOne` from $F_\sigma$-measurability (`Descriptive.IsBaireOne`) and a $\sigma$-discrete Hansell base on any pseudometric domain.
- `isBaireClassOne_of_forall_isClosed_exists_isOpen_ediam_lt`: Stegall's point-free closed-set small-oscillation criterion for Baire class one maps from pseudometric spaces into real seminormed spaces.
- `not_continuousAt_floor_intCast_real`, `not_continuousAt_floor_zero_real`, `TopologicalSpace.isSigmaDiscreteSetFamily_Ico_int_real`, `TopologicalSpace.isFunctionBase_Ico_int_floor_real`, `isBaireOne_floor_real`, `TopologicalSpace.isSigmaDiscreteMap_floor_real`, `isBaireClassOne_floor_real`, `exists_isOpen_ediam_lt_floor_real`, `TopologicalSpace.isFunctionBase_indicator_rat_range`, `TopologicalSpace.isSigmaDiscreteMap_indicator_rat_range`, `one_le_ediam_image_indicator_rat_range_of_isOpen`, `not_forall_isClosed_exists_isOpen_ediam_lt_indicator_rat_range`: concrete floor-function and Dirichlet rational-indicator witnesses on $\mathbb{R}$.

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Srivastava 1998](https://doi.org/10.1007/b98956), *A Course on Borel Sets*; Engelking 1989, *General Topology*; [Hansell 1971](https://doi.org/10.1090/s0002-9947-1971-0288228-1), *Borel Measurable Mappings for Nonseparable Metric Spaces*; [Fosgerau 1993](https://doi.org/10.4064/fm-143-2-137-152), *When are Borel functions Baire functions?*; [Stegall 1991](https://doi.org/10.1090/s0002-9939-1991-1019283-7), *Functions of the First Baire Class with Values in Banach Spaces*


### Local-to-Global Residuality, Open Surjections, Hereditarily Baire Spaces, and $\Sigma$-Products

`PaperLib.Topology.Baire.SigmaProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Baire/SigmaProduct.lean) · 50 public theorems · 8 definitions · 1,423 lines

This module develops four pillars of infinite-dimensional Baire category theory:

1. **Local-to-global residuality and dense-$G_\delta$ gluing** (`mem_residual_of_forall_exists_open`, `exists_isGδ_dense_subset_of_open_cover`): via `isLocallyMeagre_iff_isMeagre`, open-neighborhood residuality implies global residuality, and locally dense $G_\delta$ subsets along an open cover of a Baire space patch into a global dense $G_\delta$ subset.
2. **Open continuous surjections and Hausdorff–Sierpiński $G_\delta$ selection** (`IsOpenMap.baireSpace`, `IsOpenMap.exists_isGδ_dense_subset_of_preimage`, `IsOpenMap.exists_isGδ_dense_subset_of_preimage_t0`): open continuous surjections preserve `BaireSpace` and push dense $G_\delta$ preimages in completely pseudometrizable domains down to dense $G_\delta$ subsets of `Inseparable`-saturated sets in regular targets.
3. **Hereditarily Baire spaces, Choquet products, and Chaber–Pol $\Sigma$-products** (`TopologicalSpace.IsHereditarilyBaireSpace`, `BaireSpace.prod_of_isChoquetSpace`, `TopologicalSpace.IsStrongChoquetSpace.pi`, `TopologicalSpace.IsStrongChoquetSpace.corsonSigmaProduct`, `TopologicalSpace.IsHereditarilyBaireSpace.corsonSigmaProduct_of_completelyPseudoMetrizable`): products of Baire spaces with Choquet spaces are Baire; products and Corson $\Sigma$-products of strong Choquet spaces are strong Choquet; and closed subspaces of Corson $\Sigma$-products of completely pseudometrizable spaces are strong Choquet (Chaber–Pol, 2005), hence Baire.
4. **Linear and locally convex $\Sigma$-products** (`Submodule.sigmaProduct`, `Submodule.sigmaProductProj`, `Submodule.sigmaProductSingle`): the countable-support submodule $\Sigma_{i \in \iota} E_i \subseteq \prod_{i \in \iota} E_i$ admits open coordinate projections, von Neumann bounded lifting, local convexity, and strong Choquet / hereditarily Baire permanence, witnessed on $\Sigma_{t \in \mathbb{R}} \mathbb{R} \subsetneq \mathbb{R}^\mathbb{R}$ and contrasted with counterexamples on $\mathbb{Q}$ and $\mathbb{R}^2$.

**Main declarations**

- `mem_residual_of_forall_exists_open`, `exists_isGδ_dense_subset_of_open_cover`, `IsOpenMap.baireSpace`, `IsOpenMap.exists_isGδ_dense_subset_of_preimage`, `IsOpenMap.exists_isGδ_dense_subset_of_preimage_t0`.
- `TopologicalSpace.IsHereditarilyBaireSpace`, `BaireSpace.prod_of_isChoquetSpace`, `TopologicalSpace.isStrongChoquetSpace_of_countable_diff`, `TopologicalSpace.IsStrongChoquetSpace.pi`, `TopologicalSpace.IsStrongChoquetSpace.corsonSigmaProduct`, `IsClosed.isStrongChoquetSpace_corsonSigmaProduct`, `TopologicalSpace.IsHereditarilyBaireSpace.corsonSigmaProduct_of_completelyPseudoMetrizable`.
- `Submodule.sigmaProduct`, `Submodule.sigmaProductProj`, `Submodule.sigmaProductSingle`, `Submodule.isOpenMap_sigmaProductProj`, `Submodule.isVonNBounded_image_sigmaProductSingle`, `Submodule.locallyConvexSpace_sigmaProduct`, `Submodule.instIsStrongChoquetSpaceSigmaProduct`, `Submodule.instIsHereditarilyBaireSpaceSigmaProduct`.

**Sources**: Engelking 1989, *General Topology*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Corson 1959](https://doi.org/10.2307/2372929), *Normality in Subsets of Product Spaces*; [Chaber & Pol 2004](https://doi.org/10.1016/j.topol.2004.04.011), *On hereditarily Baire spaces, σ-fragmentability of mappings and Namioka property*


### Siskaki and Nestoridis–Thirios Generic Unboundedness Theorems

`PaperLib.Topology.Baire.SiskakiUnbounded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Baire/SiskakiUnbounded.lean) · 9 public theorems · 0 definitions · 376 lines

This module develops Siskaki's general dichotomy for pointwise norm-unboundedness loci of families of maps `T : V → X → Y` on topological modules and topological vector spaces, together with the `M = 1` Nestoridis–Thirios specialization, a homogeneous lower-bound criterion, and positive and sharpness witnesses:

1. **Unconditional $G_\delta$ locus (`TopologicalSpace.isGδ_setOf_not_bddAbove_norm`)**: assuming only continuity of each coordinate map `f ↦ T f x`, the unboundedness locus `S = {f : V | ¬ BddAbove (Set.range fun x : X ↦ ‖T f x‖)}` equals `⋂ n : ℕ, ⋃ x : X, {f : V | (n : ℝ) < ‖T f x‖}` and is therefore a $G_\delta$ subset of `V` without any countability hypothesis on `X`, linearity on `T`, or Baire hypothesis on `V`.
2. **Density when nonempty (`TopologicalSpace.dense_setOf_not_bddAbove_of_nonempty`)**: on a topological module `V` over a topological semiring `𝕜`, under a subadditive difference bound `‖T (f - g) x‖ ≤ M * (‖T f x‖ + ‖T g x‖)` (`0 ≤ M`) and preservation of unboundedness under some null sequence `lam : ℕ → 𝕜` (`lam n → 0`), nonemptiness of `S` forces `Dense S`.
3. **Dichotomy and corollaries (`TopologicalSpace.empty_or_isGδ_and_dense_setOf_not_bddAbove`, `TopologicalSpace.nestoridisThirios_empty_or_isGδ_and_dense`, `TopologicalSpace.empty_or_isGδ_and_dense_of_smul_lower`)**: either `S = ∅` or `S` is both $G_\delta$ and dense in `V`; the scaling hypothesis follows whenever every nonzero scalar `c : 𝕜` satisfies a lower bound `δ * ‖T f x‖ ≤ ‖T (c • f) x‖` (`δ > 0`), using powers of a nonzero contracting scalar `0 < ‖ϖ‖ < 1`.
4. **Witnesses and sharpness**: `T f n = (n : ℝ) * f` on `ℝ` provides a positive witness; `T f n = (n : ℝ) * max (1 - |f|) 0` on `ℝ` shows dropping the subadditive difference bound invalidates density while preserving continuity, null-sequence scaling, and `S.Nonempty`; and `T f n = if ‖f‖ ≤ 1 then 0 else (n : ℝ)` on `ℚ_[2]` shows dropping the scalar dilation condition invalidates density while preserving continuity, the `M = 1` difference bound, and `S.Nonempty`.

**Main results**

- `TopologicalSpace.isGδ_setOf_not_bddAbove_norm`: unconditional $G_\delta$ characterization of the pointwise norm-unboundedness locus.
- `TopologicalSpace.dense_setOf_not_bddAbove_of_nonempty`: density of a nonempty unboundedness locus under subadditive differences and null-sequence scaling.
- `TopologicalSpace.empty_or_isGδ_and_dense_setOf_not_bddAbove`, `TopologicalSpace.nestoridisThirios_empty_or_isGδ_and_dense`, `TopologicalSpace.empty_or_isGδ_and_dense_of_smul_lower`: Siskaki's dichotomy, the `M = 1` Nestoridis–Thirios specialization, and the homogeneous lower-bound criterion.
- `TopologicalSpace.isGδ_and_dense_setOf_not_bddAbove_mul_nat_real`, `TopologicalSpace.not_dense_setOf_not_bddAbove_sub_dropped_real`, `TopologicalSpace.exists_not_dense_setOf_not_bddAbove_without_subadd`, `TopologicalSpace.exists_not_dense_setOf_not_bddAbove_without_scale`: positive witness on `ℝ` and sharpness counterexamples separating the subadditive and scalar-dilation hypotheses.

**Sources**: Rudin 1991, *Functional Analysis*; [Bourbaki 1987](https://doi.org/10.1007/978-3-642-61715-7), *Topological Vector Spaces. Chapters 1–5*; [Cobzaş & Muntean 1981](https://doi.org/10.1016/0021-9045(81)90038-1), *Condensation of singularities and divergence results in approximation theory*


### Hereditarily Baire Property of the Sorgenfrey Line

`PaperLib.Topology.Baire.SorgenfreyBaire` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Baire/SorgenfreyBaire.lean) · 9 public theorems · 1 definitions · 321 lines

This module proves that the Sorgenfrey line `TopologicalSpace.SorgenfreyLine` is a hereditarily Baire space (`TopologicalSpace.SorgenfreyLine.instIsHereditarilyBaireSpace`), and establishes basic Baire-category properties of the embedded rationals inside `TopologicalSpace.SorgenfreyLine`.

**Main definitions**

- `TopologicalSpace.SorgenfreyLine.ratCastRange`: the image of `ℚ` in `TopologicalSpace.SorgenfreyLine` under `SorgenfreyLine.ofReal ∘ ((↑) : ℚ → ℝ)`.

**Main results**

- `TopologicalSpace.SorgenfreyLine.instIsHereditarilyBaireSpace`: every closed subspace of `TopologicalSpace.SorgenfreyLine` is a `BaireSpace`.
- `TopologicalSpace.SorgenfreyLine.countable_ratCastRange`: the embedded rationals are countable.
- `TopologicalSpace.SorgenfreyLine.dense_ratCastRange`: the embedded rationals are dense.
- `TopologicalSpace.SorgenfreyLine.isNowhereDense_singleton`: every singleton in the Sorgenfrey line is nowhere dense.
- `TopologicalSpace.SorgenfreyLine.isMeagre_ratCastRange`: the embedded rationals are meagre.
- `TopologicalSpace.SorgenfreyLine.dense_compl_ratCastRange`: the embedded irrationals are dense.
- `PaperLib.not_isGδ_of_dense_of_isMeagre`: no dense meagre subset of a nonempty Baire space is a $G_\delta$ set.
- `TopologicalSpace.SorgenfreyLine.not_isGδ_ratCastRange`: the embedded rationals are not a $G_\delta$ subset of `TopologicalSpace.SorgenfreyLine`.

**Sources**: Engelking 1989, *General Topology*; Willard 2004, *General topology*; [Sorgenfrey 1947](https://doi.org/10.1090/s0002-9904-1947-08858-3), *On the topological product of paracompact spaces*; [van Douwen & Pfeffer 1979](https://doi.org/10.2140/pjm.1979.81.371), *Some properties of the Sorgenfrey line and related spaces*; [Lutzer 1972](https://openalex.org/W2598276743), *Another property of the Sorgenfrey line*; [Heath & Michael 1971](https://openalex.org/W2732247486), *A property of the Sorgenfrey line*


### Strong Choquet Topological Games and Strong Choquet Spaces

`PaperLib.Topology.Baire.StrongChoquet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Baire/StrongChoquet.lean) · 16 public theorems · 4 definitions · 576 lines

This module formalizes the strong Choquet game $G_X^s$ and strong Choquet spaces on an arbitrary topological space $X$.

**Main declarations**

- `TopologicalSpace.StrongChoquetStrategy`, `TopologicalSpace.StrongChoquetStrategy.IsWinning`: Player II strategies and winning condition in the strong Choquet game $G_X^s$.
- `TopologicalSpace.IsStrongChoquetSpace`, `TopologicalSpace.instIsStrongChoquetSpaceOfIsEmpty`: strong Choquet topological space mixin class and empty-space instance.
- `TopologicalSpace.IsStrongChoquetSpace.isChoquetSpace`, `TopologicalSpace.IsStrongChoquetSpace.of_completelyPseudoMetrizable`, `TopologicalSpace.IsStrongChoquetSpace.of_r1Space_locallyCompactSpace`, `TopologicalSpace.IsStrongChoquetSpace.prod`: hierarchy and fundamental strong Choquet instances.
- `Homeomorph.mapStrongChoquetStrategy`, `Homeomorph.isStrongChoquetSpace`, `Homeomorph.isStrongChoquetSpace_iff`, `IsGδ.isStrongChoquetSpace`, `IsOpen.isStrongChoquetSpace`: permanence of `TopologicalSpace.IsStrongChoquetSpace`.
- `TopologicalSpace.isStrongChoquetSpace_real_prod_real`, `TopologicalSpace.isChoquetSpace_real_prod_real`, `TopologicalSpace.nontrivial_Ioo_zero_one`, `TopologicalSpace.isStrongChoquetSpace_Ioo_zero_one`, `TopologicalSpace.isChoquetSpace_Ioo_zero_one`, `TopologicalSpace.not_isStrongChoquetSpace_rat`: domain-authentic nontrivial witnesses on $\mathbb{R} \times \mathbb{R}$, $(0, 1)$, and $\mathbb{Q}$.

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Choquet 1969](https://openalex.org/W618809067), *Lectures on analysis*


### Generalized Banach--Mazur Games, Open-Dense Games, and Sequential Classes

`PaperLib.Topology.Baire.TopologicalGames` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Baire/TopologicalGames.lean) · 21 public theorems · 36 definitions · 1,223 lines

This module develops generalized Banach--Mazur games $BM(X, \mathfrak{V})$ and $MB(X, \mathfrak{V})$, open-dense games $OD(X, \mathcal{N}, \mathfrak{W})$ and $DO(X, \mathcal{N}, \mathfrak{W})$, the Banach--Oxtoby game characterization of Baire and nonmeager spaces, the standard classes $\Gamma_r^{\mathrm{BM}}$ ($r \in \{o, p, f, k\}$) and $\Gamma_{t,q}^{\mathrm{OD}}$ ($t \in \{o, p\}$, $q \in \{l, k\}$), $q_t$-points, and Baire inheritance for $\Gamma$-spaces.

**Main declarations**

- `TopologicalSpace.IsPiNet`, `TopologicalSpace.IsOuterBase`, `TopologicalSpace.seqLimsup`, `TopologicalSpace.mem_seqLimsup_of_tendsto`, `TopologicalSpace.exists_tendsto_of_compactSpace_t2Space`, `TopologicalSpace.IsCDense`: auxiliary topological notions for sequential games (building on `TopologicalSpace.seqSetLimsup`).
- `TopologicalSpace.OpenDescSeq`, `TopologicalSpace.OpenAndSetSeq`, `TopologicalSpace.IsBMNonmeager`, `TopologicalSpace.IsBMBaire`, `TopologicalSpace.IsBMSpace`, `TopologicalSpace.ODAlphaStrategy`, `TopologicalSpace.ODBetaStrategy`, `TopologicalSpace.IsODNonmeager`, `TopologicalSpace.IsODBaire`, `TopologicalSpace.IsODSpace`: generalized Banach--Mazur and open-dense games and their favorability predicates.
- `TopologicalSpace.bmOpenSeqSet`, `TopologicalSpace.bmPointSeqSet`, `TopologicalSpace.bmFirstCountableSeqSet`, `TopologicalSpace.bmCompactOuterBaseSeqSet`, `TopologicalSpace.odEmptySeqSet`, `TopologicalSpace.odLimsupSeqSet`, `TopologicalSpace.odUltrafilterSeqSet`: standard sequence classes and $\pi$-nets.
- `TopologicalSpace.baireSpace_iff_isBMBaire_nonemptyInterSeqSet`, `TopologicalSpace.not_isMeagre_univ_iff_isBMNonmeager_nonemptyInterSeqSet`, `TopologicalSpace.exists_isQPointType_of_isBMNonmeager`, `TopologicalSpace.dense_isQPointType_of_isBMBaire`, `TopologicalSpace.isBMBaire_of_isBMSpace_of_baireSpace`: Banach--Oxtoby theorem, $q_t$-point existence, and Baire inheritance.

**Sources**: [Oxtoby 1980](https://doi.org/10.1007/978-1-4684-9339-9), *Measure and Category*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; Engelking 1989, *General Topology*; [Reznichenko 2025](https://doi.org/10.1016/j.topol.2025.109556), *Classes of Baire spaces defined by semi-neighborhoods of the diagonal*


### Transfinite Borel Hierarchy, Subspace Trace Invariance, and the Perfectly Normal Bridge

`PaperLib.Topology.Baire.TransfiniteBorel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Baire/TransfiniteBorel.lean) · 55 public theorems · 1 definitions · 829 lines

This module develops the ambiguous boldface Borel pointclass `TopologicalSpace.IsBorelDelta` and connects `TopologicalSpace.IsBorelSigma` / `TopologicalSpace.IsBorelPi` (from `PaperLib.ModelTheory.Infinitary.VaughtTransform`) with the transfinite Baire zero-set hierarchy (`TopologicalSpace.BaireZeroSet`, `TopologicalSpace.BaireCozeroSet`, `TopologicalSpace.BaireAmbiguousSet` from `PaperLib.Topology.Baire.ZeroSetHierarchy`):

1. **Ambiguous boldface Borel sets (`TopologicalSpace.IsBorelDelta`)**: level-$1$ identification with clopen sets, complement symmetry, monotonicity, continuous preimages, Borel measurability, and cumulativity from lower $\boldsymbol{\Sigma}^0_\beta$ / $\boldsymbol{\Pi}^0_\beta$ levels.
2. **Level-$2$ identifications**: unconditional characterizations of `IsBorelSigma 2` and `IsBorelPi 2`, `IsGδ.isBorelPi_two`, and exact identifications with $F_\sigma$ and $G_\delta$ sets under `[PerfectlyNormalSpace X]`, together with a Sierpiński-space counterexample showing why perfect normality (or $G_\delta$-closedness) cannot be omitted.
3. **Inducing-map and subspace trace invariance**: transport of `IsBorelSigma`, `IsBorelPi`, and `IsBorelDelta` along arbitrary `Topology.IsInducing` maps, subtype trace characterizations, unconditional $\boldsymbol{\Pi}^0_\alpha$ transitivity (`IsBorelPi.of_subtype`), and a $\{0, 1\} \subseteq \mathbb{R}$ witness showing that single $\boldsymbol{\Delta}^0_1$ ambient lifts need not exist in general.
4. **Perfectly normal closure and the exact $\alpha + 1$ Borel--Baire bridge**: $F_\sigma$ decomposition of open sets, level decomposition and Boolean algebra closure under `[PerfectlyNormalSpace X]`, Vedenissoff's level-$0$ equivalence, the exact $\alpha + 1$ identifications `BaireZeroSet α ↔ IsBorelPi (α + 1)`, `BaireCozeroSet α ↔ IsBorelSigma (α + 1)`, and `BaireAmbiguousSet α ↔ IsBorelDelta (α + 1)` across all countable and limit ordinals, Kuratowski separation for `IsBorelPi β` at every `2 ≤ β`, and `BaireZeroSet` subspace transfer.

**Main declarations**

- `TopologicalSpace.IsBorelDelta`, `TopologicalSpace.isBorelDelta_def`, `TopologicalSpace.isBorelDelta_iff`, `TopologicalSpace.isBorelDelta_one_iff`, `IsClopen.isBorelDelta`.
- `TopologicalSpace.isBorelSigma_two_iff`, `TopologicalSpace.isBorelPi_two_iff`, `IsGδ.isBorelPi_two`, `TopologicalSpace.isBorelSigma_two_iff_exists_isClosed`, `TopologicalSpace.isBorelPi_two_iff_isGδ`.
- `Topology.IsInducing.isBorelSigma_iff`, `Topology.IsInducing.isBorelPi_iff`, `Topology.IsInducing.isBorelDelta_iff`, `TopologicalSpace.isBorelSigma_subtype_iff`, `TopologicalSpace.isBorelPi_subtype_iff`, `TopologicalSpace.IsBorelPi.of_subtype`.
- `TopologicalSpace.isOpen_exists_eq_iUnion_isClosed_of_perfectlyNormal`, `TopologicalSpace.IsBorelSigma.exists_eq_iUnion_isBorelPi_lt_of_perfectlyNormal`, `TopologicalSpace.IsBorelSigma.inter_of_perfectlyNormal`, `TopologicalSpace.IsBorelPi.union_of_perfectlyNormal`, `TopologicalSpace.IsBorelDelta.union_of_perfectlyNormal`, `TopologicalSpace.IsBorelDelta.inter_of_perfectlyNormal`, `TopologicalSpace.IsBorelDelta.sdiff_of_perfectlyNormal`.
- `IsClosed.baireZeroSet_zero`, `TopologicalSpace.baireZeroSet_zero_iff_isClosed`, `TopologicalSpace.baireCozeroSet_zero_iff_isOpen`, `TopologicalSpace.baireAmbiguousSet_zero_iff_isClopen`, `TopologicalSpace.baireZeroSet_iff_isBorelPi_succ`, `TopologicalSpace.baireCozeroSet_iff_isBorelSigma_succ`, `TopologicalSpace.baireAmbiguousSet_iff_isBorelDelta_succ`, `TopologicalSpace.exists_isBorelDelta_separating`, `TopologicalSpace.BaireZeroSet.of_perfectlyNormal_subtype`.

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Srivastava 1998](https://doi.org/10.1007/b98956), *A Course on Borel Sets*; Engelking 1989, *General Topology*


### Transfinite Baire Function Classes and Ambiguous Set Indicators

`PaperLib.Topology.Baire.TransfiniteClasses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Baire/TransfiniteClasses.lean) · 40 public theorems · 1 definitions · 927 lines

This module develops Baire's transfinite hierarchy of function classes $\mathcal{B}_\alpha(X, Y)$ (`TopologicalSpace.IsBaireClass`) indexed by `α : Ordinal.{0}` between arbitrary topological spaces `X` and `Y`:

1. **Transfinite definition and level characterizations**: `TopologicalSpace.IsBaireClass`, agreement with `Continuous` at `0` and `IsBaireClassOne` at `1`, ordinal monotonicity (`of_lt`, `of_le`), successor characterization (`isBaireClass_succ_iff`), and basic constructions (`IsBaireClass.of_continuous`, `isBaireClass_const`, `isBaireClass_id`).
2. **Functorial, algebraic, lattice, and open-interval closure**: composition with continuous maps, domain restriction (`domRestrict`, `restrict`), binary products (`prodMk`), finite indexed products (`pi` for `[Finite ι]`), algebraic and lattice operations (`add`, `sub`, `neg`, `mul`, `inv`, `div`, `smul`, `vadd`, `const_smul`, `const_mul`, `sup`, `inf`, `abs`, `finset_sum`, `finset_prod`), continuous postcomposition on open real intervals (`comp_continuousOn_Ioo`), and pointwise reciprocals (`inv_of_pos`, `inv_of_ne_zero`).
3. **Uniform convergence closure**: `IsBaireClass.of_tendstoUniformly` via clamped telescoping series, plus `tsum_of_tendstoUniformly` and `tsum_of_norm_le`.
4. **Stabilization at $\omega_1$**: `IsBaireClass.exists_lt_omega_one` and `isBaireClass_of_omega_one_le` via regularity of $\omega_1$.
5. **Ambiguous set indicator theorem**: `BaireAmbiguousSet.isBaireClass_indicator` proving that for every `1 ≤ α` and every `H` with `BaireAmbiguousSet α H`, every scaled indicator `H.indicator (fun _ ↦ c)` belongs to `IsBaireClass α`.

**Main declarations**

- `TopologicalSpace.IsBaireClass`, `TopologicalSpace.isBaireClass_zero_iff`, `TopologicalSpace.isBaireClass_iff_of_pos`, `TopologicalSpace.isBaireClass_one_iff`, `TopologicalSpace.IsBaireClass.of_lt`, `TopologicalSpace.IsBaireClass.of_le`, `TopologicalSpace.isBaireClass_succ_iff`, `TopologicalSpace.IsBaireClass.of_continuous`, `TopologicalSpace.isBaireClass_const`, `TopologicalSpace.isBaireClass_id`, `TopologicalSpace.isBaireClass_id'`.
- `TopologicalSpace.IsBaireClass.comp_continuous`, `TopologicalSpace.IsBaireClass.continuous_comp`, `TopologicalSpace.IsBaireClass.domRestrict`, `TopologicalSpace.IsBaireClass.restrict`, `TopologicalSpace.IsBaireClass.prodMk`, `TopologicalSpace.IsBaireClass.pi`, `TopologicalSpace.IsBaireClass.add`, `TopologicalSpace.IsBaireClass.sub`, `TopologicalSpace.IsBaireClass.neg`, `TopologicalSpace.IsBaireClass.mul`, `TopologicalSpace.IsBaireClass.smul`, `TopologicalSpace.IsBaireClass.const_mul`, `TopologicalSpace.IsBaireClass.sup`, `TopologicalSpace.IsBaireClass.inf`, `TopologicalSpace.IsBaireClass.abs`, `TopologicalSpace.IsBaireClass.finset_sum`, `TopologicalSpace.IsBaireClass.comp_continuousOn_Ioo`, `TopologicalSpace.IsBaireClass.inv_of_pos`, `TopologicalSpace.IsBaireClass.inv_of_ne_zero`.
- `TopologicalSpace.IsBaireClass.of_tendstoUniformly`, `TopologicalSpace.IsBaireClass.tsum_of_tendstoUniformly`, `TopologicalSpace.IsBaireClass.tsum_of_norm_le`.
- `TopologicalSpace.IsBaireClass.exists_lt_omega_one`, `TopologicalSpace.IsBaireClass.to_omega_one`, `TopologicalSpace.isBaireClass_of_omega_one_le`.
- `TopologicalSpace.BaireAmbiguousSet.isBaireClass_indicator_one`, `TopologicalSpace.BaireAmbiguousSet.isBaireClass_indicator`, `TopologicalSpace.isBaireClassOne_indicator_of_baireAmbiguousSet`.

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Srivastava 1998](https://doi.org/10.1007/b98956), *A Course on Borel Sets*; Engelking 1989, *General Topology*; [Jayne 1974](https://doi.org/10.5802/aif.531), *Space of Baire functions. I*


### Baire Typicality and Residual Sets

`PaperLib.Topology.Baire.Typical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Baire/Typical.lean) · 12 public theorems · 1 definitions · 135 lines

This module defines Baire typicality `TopologicalSpace.IsTypical` (containment of a dense $G_\delta$ subset), establishes its calculus under supersets and binary/countable intersections in Baire spaces, proves equivalence with `residual` and nonemptiness in nonempty spaces, and gives separation witnesses on `ℝ`, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `TopologicalSpace.IsTypical`: a subset containing a dense $G_\delta$ subset.

**Main results**

- `TopologicalSpace.isTypical_univ`, `TopologicalSpace.isTypical_of_isGδ_of_dense`, `TopologicalSpace.isTypical_of_isOpen_of_dense`, `TopologicalSpace.IsTypical.mono`: basic constructors and upward closure of typicality.
- `TopologicalSpace.IsTypical.inter`, `TopologicalSpace.IsTypical.iInter`, `TopologicalSpace.isTypical_iff_mem_residual`, `TopologicalSpace.IsTypical.nonempty`: binary and countable intersection stability in Baire spaces, equivalence with `residual`, and nonemptiness in nonempty spaces.
- `TopologicalSpace.isTypical_compl_range_ratCast_real`, `TopologicalSpace.not_isTypical_range_ratCast_real`: separation witnesses on `ℝ` showing that the irrationals are typical while the rationals are not.

**Sources**: [Oxtoby 1980](https://doi.org/10.1007/978-1-4684-9339-9), *Measure and Category*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*


### Baire Category and Baire Class One Maps on Topological Vector Spaces

`PaperLib.Topology.Baire.VectorSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Baire/VectorSpace.lean) · 24 public theorems · 4 definitions · 598 lines

This module develops Baire category arguments and Baire class one stability tools for topological vector spaces over a nontrivially normed field:

1. **Filter limits and positive reciprocals of Baire class one maps**: countably generated non-trivial filter limits of continuous maps are Baire class one (`IsBaireClassOne.of_tendsto_filter`), and positive reciprocals `x ↦ (f x)⁻¹` and shifted reciprocals `x ↦ (M - A x)⁻¹` preserve `IsBaireClassOne` (`IsBaireClassOne.inv_of_pos`, `IsBaireClassOne.inv_sub_of_lt`).
2. **Simultaneous non-vanishing on Baire topological vector spaces**: closed proper submodules of a topological module over a ring where zero is a limit of units are nowhere dense, so a countable family of nonzero continuous linear maps avoids simultaneous vanishing on a residual set (`mem_residual_setOf_forall_apply_ne_zero`), yielding a simultaneous non-vanishing point on any Baire topological vector space (`exists_forall_apply_ne_zero_of_baireSpace`, `exists_forall_clm_apply_ne_zero_of_baireSpace`).
3. **Boundedness and maximum attainment for ultrametric scale-invariant Baire class one maps**: any Baire class one function `A : X → ℝ` satisfying `A (x - y) ≤ max (A x) (A y)` and nonzero scale invariance `A (c • x) = A x` attains its global maximum at every continuity point (`isMaxOn_univ_of_continuousAt_of_sub_le_max`), hence on a residual set, and is therefore bounded above and attains a global maximum when `X` is a Baire space (`bddAbove_range_of_isBaireClassOne_sub_le_max`, `exists_isMaxOn_univ_of_isBaireClassOne_sub_le_max`).
4. **Sharpness and `[Nontrivial]` witnesses**: on the finite-support subspace `Submodule.finiteSupport ℕ ℝ ℝ` with the product subspace topology, Baireness fails (`not_baireSpace_finiteSupportReal`), coordinate projections refute simultaneous non-vanishing (`exists_not_exists_forall_proj_ne_zero_finiteSupportReal`), and `maxSupportPlusOne` refutes boundedness (`exists_isBaireClassOne_sub_le_max_not_bddAbove`), complemented by positive `[Nontrivial]` witnesses on `ℝ`.

**Main declarations**

- `IsBaireClassOne.of_tendsto_filter`, `IsBaireClassOne.inv_of_pos`, `IsBaireClassOne.inv_sub_of_lt`.
- `Submodule.mem_residual_setOf_forall_notMem_of_isClosed`, `mem_residual_setOf_forall_apply_ne_zero`, `exists_forall_apply_ne_zero_of_baireSpace`, `mem_residual_setOf_forall_clm_apply_ne_zero`, `exists_forall_clm_apply_ne_zero_of_baireSpace`.
- `isMaxOn_univ_of_continuousAt_of_sub_le_max`, `mem_residual_setOf_isMaxOn_univ_of_isBaireClassOne_sub_le_max`, `exists_isMaxOn_univ_of_isBaireClassOne_sub_le_max`, `exists_forall_le_of_isBaireClassOne_sub_le_max`, `bddAbove_range_of_isBaireClassOne_sub_le_max`.
- `Submodule.finiteSupport`, `Submodule.finiteSupport_def`, `Submodule.mem_finiteSupport_iff`, `Submodule.instNontrivialFiniteSupport`, `not_baireSpace_finiteSupportReal`, `exists_not_exists_forall_proj_ne_zero_finiteSupportReal`, `exists_clm_ne_zero_not_exists_forall_apply_ne_zero`, `exists_isBaireClassOne_sub_le_max_not_bddAbove_finiteSupportReal`, `exists_isBaireClassOne_sub_le_max_not_bddAbove`, `exists_nontrivial_forall_clm_apply_ne_zero_real`, `isBaireClassOne_ite_eq_zero`, `not_continuous_ite_eq_zero`, `exists_nontrivial_isMaxOn_univ_ite_eq_zero_real`.

**Sources**: [Bourbaki 1987](https://doi.org/10.1007/978-3-642-61715-7), *Topological Vector Spaces. Chapters 1–5*; Rudin 1991, *Functional Analysis*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*


### Transfinite Baire Zero-Set Hierarchy and Kuratowski–Srivastava Separation

`PaperLib.Topology.Baire.ZeroSetHierarchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Baire/ZeroSetHierarchy.lean) · 53 public theorems · 3 definitions · 680 lines

This module develops the transfinite Baire zero-set, cozero-set, and ambiguous set hierarchies ($Z_\alpha(X)$, $CZ_\alpha(X)$, $\mathcal{A}_\alpha(X)$) indexed by `Ordinal.{0}` on arbitrary topological spaces, establishes level-zero lattice closure, ordinal monotonicity, general lattice and Boolean algebra closure, successor characterizations, and continuous preimage invariance, and proves countable reduction and the Kuratowski–Srivastava separation theorem at every positive ordinal level `1 ≤ α`.

**Main declarations**

- `TopologicalSpace.BaireZeroSet`, `TopologicalSpace.BaireCozeroSet`, `TopologicalSpace.BaireAmbiguousSet`: transfinite Baire zero-set, cozero-set, and ambiguous pointclasses on any `[TopologicalSpace X]`, with characterizations at `0` and `0 < α`.
- `TopologicalSpace.BaireZeroSet.empty`, `TopologicalSpace.BaireZeroSet.univ`, `TopologicalSpace.BaireZeroSet.isClosed`, `TopologicalSpace.BaireZeroSet.isGδ`, `TopologicalSpace.BaireCozeroSet.isOpen`, `TopologicalSpace.BaireZeroSet.union`, `TopologicalSpace.BaireZeroSet.inter`, `TopologicalSpace.BaireZeroSet.iInter_nat`, `TopologicalSpace.BaireCozeroSet.iUnion_nat`: level-zero and general lattice/countable closures.
- `TopologicalSpace.BaireZeroSet.of_lt`, `TopologicalSpace.BaireCozeroSet.of_lt`, `TopologicalSpace.BaireZeroSet.of_le`, `TopologicalSpace.BaireCozeroSet.of_le`, `TopologicalSpace.BaireAmbiguousSet.of_le`: cumulative ordinal monotonicity.
- `TopologicalSpace.baireZeroSet_succ_iff`, `TopologicalSpace.baireCozeroSet_succ_iff`, `TopologicalSpace.BaireZeroSet.preimage`, `TopologicalSpace.BaireCozeroSet.preimage`, `TopologicalSpace.BaireAmbiguousSet.preimage`: successor characterizations and continuous preimage closure.
- `TopologicalSpace.exists_pairwise_disjoint_baireCozeroSet`, `TopologicalSpace.exists_baireAmbiguousSet_separating`: countable reduction in $CZ_\alpha(X)$ and Kuratowski–Srivastava separation of disjoint $Z_\alpha(X)$ sets by an ambiguous set in $\mathcal{A}_\alpha(X)$ for every `1 ≤ α`.

**Sources**: Engelking 1989, *General Topology*; [Srivastava 1998](https://doi.org/10.1007/b98956), *A Course on Borel Sets*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Jayne 1974](https://doi.org/10.5802/aif.531), *Space of Baire functions. I*


