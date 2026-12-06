# Causal

Area `PaperLib.Statistics.Causal` of DeepMind's PaperLib: 43 modules, 2,505 public theorems, 566 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AncestralGraph` | 83 | Ancestral Graphs, Inducing Paths, Maximal Ancestral Graphs, and Canonical DAGs |
| `AridClosureReachability` | 21 | Arid Projection Reachability, Markov Blankets, and Intrinsic Closure Fixing |
| `AridDistrictTelescoping` | 6 | Arid-Projection Laminarity and Multiset District Telescoping |
| `AridProjection` | 95 | Intrinsic Closures, Arid Mixed Graphs, Densely Connected Pairs, and Maximal Arid Projections |
| `BackdoorAdjustment` | 26 | Back-Door Adjustment in Finite Causal Bayesian Networks |
| `BackdoorIdentification/BackdoorFrontdoor` | 66 | Causal Identification, Pearl's do-Calculus, and Back-Door / Front-Door Adjustment |
| `CausalSpace` | 50 | Measure-Theoretic Causal Spaces, Interventions, Causal Effects, and Sources |
| `CounterfactualHarm` | 66 | Counterfactual Harm, Safety Labels, Fréchet--Hoeffding Bounds, and Welfare--Harm Ratios |
| `CyclicSCM` | 52 | Cyclic Structural Causal Models, Interventions, and Twin Networks |
| `DSeparation` | 113 | Causal Directed Acyclic Graphs, Moralization, and $d$-Separation |
| `DirectedMixedGraph` | 243 | Directed Mixed Graphs, Familial Relations, and Districts |
| `DynamicTreatment` | 58 | Sequential Potential Outcomes and Dynamic Treatment Regimes |
| `DynamicTreatmentRegime` | 86 | Multi-Stage Dynamic Treatment Regimes |
| `DynamicTreatmentRegime/Defs` | 47 | Dynamic Treatment Regimes: Causal Processes, Filtrations, and Arm Expectations |
| `DynamicTreatmentRegime/Histories` | 23 | Dynamic Treatment Regimes: Prefix Histories and Measurable Policies |
| `DynamicTreatmentRegime/Identification` | 17 | Dynamic Treatment Regimes: Sequential-Ignorability Identification and AIPW Unbiasedness |
| `DynamicTreatmentRegime/RegimeValues` | 36 | Dynamic Treatment Regimes: Policy Values, Q-Functions, AIPW Scores, and Bounds |
| `FinitePopulation` | 96 | Finite-Population Causal OLS Algebra and Asymptotic Variance Ordering |
| `InstrumentalVariable` | 72 | Instrumental Variables, Principal Stratification, and Local Average Treatment Effects |
| `Intervention` | 53 | Interventional Markov Kernels, $g$-Computation, and Back-Door and Front-Door Identification |
| `LatentProjection` | 54 | Latent Projection of Directed Mixed Graphs |
| `MSeparation` | 216 | Polarized Mixed Walks, Colliders, Ancestral Unblocking, and $m$-Separation |
| `Mediation` | 69 | Counterfactual Causal Mediation Analysis, Sequential Ignorability, and Structural Decomposition |
| `MissingCovariates` | 121 | Missing-Covariate Patterns, Imputation, and Column-Space Hierarchy |
| `MixedGraph` | 202 | Mixed Graphs, Acyclic Directed Mixed Graphs, Canonical DAGs, and Graph Fixing |
| `NestedAridEquivalence` | 8 | Maximal Arid Equivalence of Discrete Nested Markov Models |
| `NestedKernelReconstruction` | 10 | Reconstruction of Discrete Nested Markov Models from Intrinsic Kernels |
| `NestedMarkov` | 44 | Discrete CADMG Kernels, Nested Markov Models, and Sequential Kernel Fixing |
| `PairwiseNestedConstraints` | 25 | Pairwise Nested Markov Factorizations, Realizations, and Independence Constraints |
| `PotentialOutcome` | 61 | Potential Outcomes, Confounding Bias, and Propensity Score Sufficiency |
| `PrincipalStratification` | 57 | Principal Stratification and Nonparametric Identification |
| `ProbabilityOfCausation` | 24 | Probabilities of Causation, Partial Identification Bounds, and Stratified Tightening |
| `ProximalCausal` | 29 | Proximal Causal Inference |
| `ProximalCausalCharacterization` | 6 | Characterizations of Proximal Causal Inference Bridges |
| `RecursiveSCM` | 32 | Recursive Structural Causal Models and Pearl Causal Hierarchy Valuations |
| `RegressionAdjustment` | 40 | Population Limits and Variance Ordering for Causal Regression Adjustment |
| `RegressionAdjustmentCLT` | 21 | Asymptotic Normality and Consistency for Causal Regression Adjustment |
| `RegressionAdjustmentEHW` | 7 | Eicker–Huber–White Variance Consistency for Causal Regression Adjustment |
| `ResidualWeakLaws` | 18 | Within-Arm Linear Residual and Leverage Weak Laws Under Complete Randomization |
| `StructuralCausalModel` | 20 | Structural Causal Models, Interventions, and Counterfactual Exogeneity |
| `StructuralMarkov` | 61 | Nonparametric Structural Mechanisms, Interventions, and Fixing Kernels |
| `SurrogateValue` | 41 | Multi-Stage Surrogate Value Functionals and DTR Fisher Consistency |
| `TwinConcordance` | 30 | Twin Concordance Measures and Propensity Variance Bounds |

### Ancestral Graphs, Inducing Paths, Maximal Ancestral Graphs, and Canonical DAGs

`PaperLib.Statistics.Causal.AncestralGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Causal/AncestralGraph.lean) · 83 public theorems · 13 definitions · 1,108 lines

This module extends `Statistics.DirectedMixedGraph` (`PaperLib.Statistics.Causal.MSeparation`) with the theory of ancestral graphs, maximal ancestral graphs (MAGs without undirected edges), canonical latent-confounder DAG expansions, Spirtes–Glymour–Scheines inducing paths and Theorem 6.1, inducing path graphs, and finite separating witnesses on arbitrary universe-polymorphic vertex types `V : Type*`, following Spirtes–Glymour–Scheines (2000), Richardson–Spirtes (2002), Zhang (2008), and Evans (2023). All results are proved under standard Lean axioms.

**Main declarations**

- `Statistics.DirectedMixedGraph.AreAdjacent`, `Statistics.DirectedMixedGraph.HasAlmostDirectedCycle`, `Statistics.DirectedMixedGraph.IsAncestral`, `Statistics.DirectedMixedGraph.IsOrdinary`, `Statistics.DirectedMixedGraph.IsAncestral.isOrdinary`, `Statistics.DirectedMixedGraph.IsDAG.isAncestral`
- `Statistics.DirectedMixedGraph.bidirEdgePred`, `Statistics.DirectedMixedGraph.canonicalDAG`, `Statistics.DirectedMixedGraph.isSource_canonicalDAG_inr`, `Statistics.DirectedMixedGraph.bidirected_adj_iff_exists_canonicalDAG_common_parent`, `Statistics.DirectedMixedGraph.isAcyclic_canonicalDAG_iff`
- `Statistics.DirectedMixedGraph.Walk.IsInducing`, `Statistics.DirectedMixedGraph.HasInducingPath`, `Statistics.DirectedMixedGraph.HasInducingPath.exists_walk_isAncestrallyUnblocked`, `Statistics.DirectedMixedGraph.HasInducingPath.mConnected`, `Statistics.DirectedMixedGraph.HasInducingPath.not_isMSeparated`, `Statistics.DirectedMixedGraph.HasInducingPath.not_isMSeparated_of_subset_diff`
- `Statistics.DirectedMixedGraph.inducingPathGraph`, `Statistics.DirectedMixedGraph.IsADMG.isAncestral_inducingPathGraph`, `Statistics.DirectedMixedGraph.IsMAG`, `Statistics.DirectedMixedGraph.IsDAG.isMAG`, `Statistics.DirectedMixedGraph.isMAG_pureDirected_iff`, `Statistics.DirectedMixedGraph.IsMAG.inducingPathGraph_univ_eq`
- `Statistics.DirectedMixedGraph.threeVertexMAG`, `Statistics.DirectedMixedGraph.almostDirectedCycleFinThree`, `Statistics.DirectedMixedGraph.nonMaximalAncestralFinFour`

**Sources**: [Richardson & Spirtes 2002](https://doi.org/10.1214/aos/1031689015), *Ancestral graph Markov models*; [Spirtes, Glymour & Scheines 1993](https://doi.org/10.1007/978-1-4612-2748-9), *Causation, Prediction, and Search*; [Zhang 2008](https://doi.org/10.1016/j.artint.2008.08.001), *On the completeness of orientation rules for causal discovery in the presence of latent confounders and selection bias*


### Arid Projection Reachability, Markov Blankets, and Intrinsic Closure Fixing

`PaperLib.Statistics.Causal.AridClosureReachability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Causal/AridClosureReachability.lean) · 21 public theorems · 0 definitions · 773 lines

Reachability and fixing preservation between `G` and `G.aridProjection`, district and Markov-blanket decompositions of `G.fixSet Sᶜ`, `G.closure D = ⋃ d ∈ D, G.vertexClosure d` for intrinsic sets `D` of `G.aridProjection`, and downward fixing from `G.closure D` to `G.closure D \ D` in finite ADMGs (`ProbabilityTheory.MixedGraph.IsADMG`) on `V : Type*`, under standard Lean axioms.

**Main results**

- `PaperLib.ProbabilityTheory.MixedGraph.IsFixableIn.mono_subset`, `PaperLib.ProbabilityTheory.MixedGraph.IsReachableSet.exists_isFixingSeqFrom_inter`, `PaperLib.ProbabilityTheory.MixedGraph.isBidirectedConnected_closure_pair_iff`, `PaperLib.ProbabilityTheory.MixedGraph.parentSet_vertexClosure_of_mem_ne`, `PaperLib.ProbabilityTheory.MixedGraph.mem_vertexClosure_of_isBidirectedConnected_closure_pair`, `PaperLib.ProbabilityTheory.MixedGraph.mem_parentSet_and_vertexClosure_of_not_arid_bidir`, `PaperLib.ProbabilityTheory.MixedGraph.IsBidirectedConnected.closure_of_aridProjection`, `PaperLib.ProbabilityTheory.MixedGraph.aridProjection_parentSet_eq_of_isReachableSet`, `PaperLib.ProbabilityTheory.MixedGraph.IsReachableSet.isFixableIn_aridProjection`, `PaperLib.ProbabilityTheory.MixedGraph.IsReachableSet.aridProjection`: relative fixability, reachability, and parent-set transfer between `G` and `G.aridProjection`.
- `PaperLib.ProbabilityTheory.MixedGraph.inducedDistricts_aridProjection_eq_biUnion`, `PaperLib.ProbabilityTheory.MixedGraph.disjoint_inducedDistricts_aridProjection_of_ne`, `PaperLib.ProbabilityTheory.MixedGraph.district_fixSet_compl_eq_biUnion_vertexClosure`, `PaperLib.ProbabilityTheory.MixedGraph.markovBlanket_fixSet_compl_aridProjection_eq`: induced district refinement and Markov-blanket equality on `G.fixSet Sᶜ`.
- `PaperLib.ProbabilityTheory.MixedGraph.IsADMG.closure_eq_biUnion_vertexClosure_of_arid`, `PaperLib.ProbabilityTheory.MixedGraph.IsADMG.isIntrinsicSet_closure_of_arid`, `PaperLib.ProbabilityTheory.MixedGraph.IsADMG.not_aridProjection_bidir_of_mem_sdiff_closure`, `PaperLib.ProbabilityTheory.MixedGraph.IsADMG.mem_vertexClosure_of_mem_closure_sdiff_of_bidir`, `PaperLib.ProbabilityTheory.MixedGraph.not_dir_adj_closure_of_sink_aridProjection`, `PaperLib.ProbabilityTheory.MixedGraph.IsADMG.exists_isFixingSeqFrom_closure_sdiff`, `PaperLib.ProbabilityTheory.MixedGraph.IsADMG.isReachableSet_closure_sdiff`: intrinsic closure identity and downward fixing sequences from `G.closure D` to `G.closure D \ D`.

**Sources**: [Richardson, Evans, Robins & Shpitser 2023](https://doi.org/10.1214/22-aos2253), *Nested Markov properties for acyclic directed mixed graphs*; [Shpitser, Evans & Richardson 2018](https://openalex.org/W2809098319), *Acyclic Linear SEMs Obey the Nested Markov Property.*


### Arid-Projection Laminarity and Multiset District Telescoping

`PaperLib.Statistics.Causal.AridDistrictTelescoping` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Causal/AridDistrictTelescoping.lean) · 6 public theorems · 2 definitions · 635 lines

Laminarity of `G.closure` across induced districts of `G.aridProjection`, additive splitting of `G.inducedDistricts` across isolated bidirected-connected blocks, and the multiset district telescoping identity linking `G.inducedDistricts M` to `G.inducedDistricts (M \ R)` in finite ADMGs (`ProbabilityTheory.MixedGraph.IsADMG`) on `V : Type*`, under standard Lean axioms.

**Main results**

- `PaperLib.ProbabilityTheory.MixedGraph.IsADMG.laminar_closure_of_mem_inducedDistricts_arid`
- `PaperLib.ProbabilityTheory.MixedGraph.inducedDistricts_sdiff_eq_add_sum_of_isolated_bidirected`
- `PaperLib.ProbabilityTheory.MixedGraph.inducedDistricts_eq_add_of_isolated_bidirected`
- `PaperLib.ProbabilityTheory.MixedGraph.IsADMG.multiset_inducedDistricts_telescoping`
- `PaperLib.ProbabilityTheory.MixedGraph.IsADMG.multiset_inducedDistricts_univ_aridProjection`
- `PaperLib.ProbabilityTheory.MixedGraph.IsADMG.multiset_inducedDistricts_sink_aridProjection`

**Sources**: [Richardson, Evans, Robins & Shpitser 2023](https://doi.org/10.1214/22-aos2253), *Nested Markov properties for acyclic directed mixed graphs*; [Shpitser, Evans & Richardson 2018](https://openalex.org/W2809098319), *Acyclic Linear SEMs Obey the Nested Markov Property.*


### Intrinsic Closures, Arid Mixed Graphs, Densely Connected Pairs, and Maximal Arid Projections

`PaperLib.Statistics.Causal.AridProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Causal/AridProjection.lean) · 95 public theorems · 12 definitions · 1,392 lines

This module develops alternating district-ancestor closures (`IsDistAncClosed`, `closure`, `closureDistStep`, `closureAncStep`, `closureIter`, `vertexClosure`), their exact correspondence with conditional graph fixing and intrinsic sets on finite acyclic directed mixed graphs, the structural fixing dichotomy for non-densely-connected vertex pairs, arid mixed graphs (`IsArid`), densely connected vertex pairs (`DenselyConnected`), maximal mixed graphs (`IsMaximal`), and the maximal arid projection (`aridProjection`), together with a concrete five-vertex ADMG witness (`nonAridGraphFinFive`), on arbitrary universe-polymorphic vertex types `V : Type*` under standard Lean axioms (Shpitser, Evans, and Richardson 2018, *Proc. 34th UAI*, pp. 735–745; Richardson, Evans, Robins, and Shpitser 2023, *Ann. Statist.* 51(1):334–361).

**Main declarations**

- `ProbabilityTheory.MixedGraph.IsDistAncClosed`, `ProbabilityTheory.MixedGraph.closure`, `ProbabilityTheory.MixedGraph.closureDistStep`, `ProbabilityTheory.MixedGraph.closureAncStep`, `ProbabilityTheory.MixedGraph.closureIter`, `ProbabilityTheory.MixedGraph.vertexClosure`
- `ProbabilityTheory.MixedGraph.isDistAncClosed_closure`, `ProbabilityTheory.MixedGraph.closure_idem`, `ProbabilityTheory.MixedGraph.closure_induce_eq_preimage`, `ProbabilityTheory.MixedGraph.closureIter_two_mul_card_eq_closure`, `ProbabilityTheory.MixedGraph.iInter_closureIter`
- `ProbabilityTheory.MixedGraph.not_isFixableIn_of_isBidirectedConnected`, `ProbabilityTheory.MixedGraph.closure_subset_of_isReachableSet`, `ProbabilityTheory.MixedGraph.vertexClosure_subset_of_isReachableSet`, `ProbabilityTheory.MixedGraph.exists_isReachableSet_forall_not_isFixableIn`, `ProbabilityTheory.MixedGraph.IsADMG.isDistAncClosed_of_forall_not_isFixableIn`, `ProbabilityTheory.MixedGraph.IsADMG.isIntrinsicSet_closure_iff`, `ProbabilityTheory.MixedGraph.IsADMG.isIntrinsicSet_vertexClosure`
- `ProbabilityTheory.MixedGraph.IsArid`, `ProbabilityTheory.MixedGraph.DenselyConnected`, `ProbabilityTheory.MixedGraph.IsMaximal`, `ProbabilityTheory.MixedGraph.aridProjection`, `ProbabilityTheory.MixedGraph.IsADMG.pair_dichotomy_of_not_denselyConnected`, `ProbabilityTheory.MixedGraph.IsADMG.transGen_of_children_nonempty_of_not_denselyConnected`
- `ProbabilityTheory.MixedGraph.aridProjection_adj_iff_denselyConnected`, `ProbabilityTheory.MixedGraph.IsADMG.aridProjection`, `ProbabilityTheory.MixedGraph.isArid_aridProjection`, `ProbabilityTheory.MixedGraph.isMaximal_aridProjection`, `ProbabilityTheory.MixedGraph.aridProjection_eq_self_of_isArid_of_isMaximal`, `ProbabilityTheory.MixedGraph.aridProjection_idem`, `ProbabilityTheory.MixedGraph.nonAridGraphFinFive`

**Sources**: [Richardson, Evans, Robins & Shpitser 2023](https://doi.org/10.1214/22-aos2253), *Nested Markov properties for acyclic directed mixed graphs*; [Shpitser, Evans & Richardson 2018](https://openalex.org/W2809098319), *Acyclic Linear SEMs Obey the Nested Markov Property.*


### Back-Door Adjustment in Finite Causal Bayesian Networks

`PaperLib.Statistics.Causal.BackdoorAdjustment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Causal/BackdoorAdjustment.lean) · 26 public theorems · 12 definitions · 1,256 lines

Causal intervention surgery on conditional probability tables, interventional joint distributions, graph-structural $d$-separation properties under subdigraph inclusion, vertex induction, and Pearl's regime-augmented digraph `Digraph.augDigraph`, culminating in Pearl's (1995, Theorem 1) back-door adjustment formula (`ProbabilityTheory.backdoor_adjustment`) and non-vacuity and confounding-bias witnesses on `Fin 3`.

**Main declarations**

- `Digraph.isDSeparated_anti`, `Digraph.IsBackDoorSet.anti`, `Digraph.deleteInEdges_isDSeparated_anti`, `Digraph.isDSeparated_induce`, `Digraph.IsBackDoorSet.induce`, `Digraph.IsAcyclic.isDSeparated_iff_dSeparated`
- `Digraph.augDigraph`, `Digraph.augDigraph_isAcyclic`, `Digraph.augDigraph_isDSeparated_none_of_isBackDoorSet`
- `ProbabilityTheory.interveneCPT`, `ProbabilityTheory.interventionalJointDist`, `ProbabilityTheory.isCondProbTableFamily_interveneCPT`, `ProbabilityTheory.isProbDist_interventionalJointDist`
- `ProbabilityTheory.nonAncestor_interventional_eq`, `ProbabilityTheory.backdoorConfig`, `ProbabilityTheory.backdoor_adjustment`
- `ProbabilityTheory.exists_fin_three_backdoor_adjustment_witness`, `ProbabilityTheory.exists_fin_three_not_backdoor_adjustment_counterexample`

**Sources**: [Pearl 1995](https://doi.org/10.1093/biomet/82.4.669), *Causal diagrams for empirical research*; [Pearl 2009](https://doi.org/10.1017/cbo9780511803161), *Causality*


### Causal Identification, Pearl's do-Calculus, and Back-Door / Front-Door Adjustment

`PaperLib.Statistics.Causal.BackdoorIdentification.BackdoorFrontdoor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Causal/BackdoorIdentification/BackdoorFrontdoor.lean) · 66 public theorems · 17 definitions · 1,478 lines

Flags: 1 formalization caveat

This module formalizes interventional distributions and causal effect identification on finite directed acyclic graphical models (`Digraph V`) over finite state spaces:

1. Coordinate patching (`patchOn`), discrete conditional cylinder probabilities (`condProb`), and truncated interventional `do(X = x₀)` factorizations (`doCPT`, `doDist`, `doDist_apply`, `isProbDist_doDist`, `isDirectedGlobalMarkov_doDist`, `doDist_union`).
2. Pearl's three rules of `do`-calculus (`doCalculus_rule1`, `doCalculus_rule2`, `doCalculus_rule3`) on finite strictly positive Bayesian networks via an augmented DAG with intervention indicators.
3. Pearl's back-door and front-door identification criteria and adjustment formulas (`IsBackDoorAdmissible`, `pearlBackdoor_doIntervention_adjustment`, `IsFrontDoorAdmissible`, `pearlFrontdoor_identification_formula`).
4. Concrete non-vacuity and confounding-bias witnesses on `Fin 3` (`confounderDigraphFinThree`) and `Fin 4` (`frontdoorDigraphFinFour`), culminating in `exists_nontrivial_backdoor_frontdoor_witnesses`.

**Public declarations** (extracted from source; the module docstring lists none)

`patchOn`, `patchOn_of_mem`, `patchOn_of_notMem`, `patchOn_eq_on_compl`, `patchOn_comm`, `patchOn_self`, `patchOn_empty`, `condProb`, `dependsOn_condProb`, `condProb_empty_right`, `condProb_nonneg`, `condProb_eq_of_configCondIndep`, `sum_cylinderMarginal_patchOn`, `condProb_eq_sum_mul`, `doCPT`, `doCPT_of_mem`, `doCPT_of_notMem`, `doDist`, `doDist_apply`, `doDist_apply_of_eq_on`, `doDist_eq_zero_of_exists_ne`, `doDist_congr_target`, `doDist_empty`, `cylinderMarginal_doDist_union_subset`, `cylinderMarginal_doDist_union_right`, `doDist_union`, `condProb_doDist_union_subset`, `condProb_doDist_union_left`, `condProb_doDist_union_right`, `isCondProbTableFamily_doCPT`, `isProbDist_doDist`, `hasBayesianFactorization_doDist`, `isDirectedGlobalMarkov_doDist`, `doDist_pos_of_eq_on`, `cylinderMarginal_doDist_self`, `le_cylinderMarginal_self`, `doCalculus_rule1`, `doCalculus_rule2`, `doCalculus_rule3`, `coreDSeparated_iff_digraphDSeparated` …

**Sources**: [Pearl 1995](https://doi.org/10.1093/biomet/82.4.669), *Causal diagrams for empirical research*; [Pearl 2009](https://doi.org/10.1017/cbo9780511803161), *Causality*


### Measure-Theoretic Causal Spaces, Interventions, Causal Effects, and Sources

`PaperLib.Statistics.Causal.CausalSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Causal/CausalSpace.lean) · 50 public theorems · 19 definitions · 899 lines

This module develops the measure-theoretic axiomatization of interventional causality due to Park, Buchholz, Schölkopf, and Muandet (2023) and Buchholz, Park, Schölkopf, and Muandet (2024) on arbitrary product measurable spaces `∀ t : T, E t` equipped with `MeasurableSpace.pi` and coordinate cylinder sub-$\sigma$-algebras `MeasureTheory.cylinderEvents S`.

**Main declarations**

- `ProbabilityTheory.cylinderEvents_empty`, `ProbabilityTheory.cylinderEvents_union`, `ProbabilityTheory.cylinderEvents_eq_comap_domRestrict`, `ProbabilityTheory.mem_of_measurableSet_cylinderEvents`, `ProbabilityTheory.patchConfig_mem_cylinderEvents_iff`, `ProbabilityTheory.indicator_patchConfig_of_measurableSet_cylinderEvents`, `ProbabilityTheory.kernel_apply_eq_of_eqOn_cylinderEvents`, `ProbabilityTheory.measurable_patchConfig_cylinderEvents`: coordinate invariance of cylinder events and cylinder-measurable kernels, and joint measurability of `patchConfig`.
- `ProbabilityTheory.CausalSpace`, `ProbabilityTheory.CausalSpace.ofObs`: causal spaces $(\Omega, \mathscr{H}, \mathbb{P}, \mathbb{K})$ satisfying the trivial-intervention and interventional-determinism axioms, together with the canonical clamp-and-resample constructor.
- `ProbabilityTheory.CausalSpace.interveneObs`, `ProbabilityTheory.CausalSpace.interveneKernel`, `ProbabilityTheory.CausalSpace.intervene`, `ProbabilityTheory.CausalSpace.interveneObs_trim_eq`, `ProbabilityTheory.CausalSpace.interveneObs_dirac`: stochastic and hard Dirac interventions on $\mathscr{H}_U$ and preservation of the causal-space axioms.
- `ProbabilityTheory.CausalSpace.marginalize`: marginalization of a causal space onto any subset of coordinates $R \subseteq T$.
- `ProbabilityTheory.CausalSpace.HasNoCausalEffect`, `ProbabilityTheory.CausalSpace.HasActiveCausalEffect`, `ProbabilityTheory.CausalSpace.HasDormantCausalEffect`, `ProbabilityTheory.CausalSpace.HasNoCausalEffectSigma`, `ProbabilityTheory.CausalSpace.HasActiveCausalEffectSigma`, `ProbabilityTheory.CausalSpace.HasDormantCausalEffectSigma`, `ProbabilityTheory.CausalSpace.HasActiveCondCausalEffect`, `ProbabilityTheory.CausalSpace.HasNoCondCausalEffect`: unconditional and conditional causal effects and their mutually exclusive, exhaustive trichotomy.
- `ProbabilityTheory.CausalSpace.CausallyIndepSet`, `ProbabilityTheory.CausalSpace.CausallyIndep`: kernel-level causal independence on $\mathscr{H}_U$.
- `ProbabilityTheory.CausalSpace.IsLocalSource`, `ProbabilityTheory.CausalSpace.IsSourceOn`, `ProbabilityTheory.CausalSpace.IsGlobalSource`, `ProbabilityTheory.CausalSpace.intervene_kernel_self`, `ProbabilityTheory.CausalSpace.isGlobalSource_intervene`: local and global sources and the fundamental theorem of causal spaces showing that intervening on $\mathscr{H}_U$ leaves $K_U$ invariant and makes $\mathscr{H}_U$ a global source of the intervened causal space.

**Sources**: [Park, Buchholz, Schölkopf & Muandet 2023](https://doi.org/10.60882/cispa.25195631), *A Measure-Theoretic Axiomatisation of Causality.*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Counterfactual Harm, Safety Labels, Fréchet--Hoeffding Bounds, and Welfare--Harm Ratios

`PaperLib.Statistics.Causal.CounterfactualHarm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Causal/CounterfactualHarm.lean) · 66 public theorems · 10 definitions · 698 lines

Flags: 1 formalization caveat

Measure-theoretic foundations for counterfactual harm in binary potential-outcome models on arbitrary measurable spaces: individual harm (`isHarmed`), policy harm events and rates (`harmEvent`, `harmRate`), threshold policies (`thresholdPolicy`), oracle and observable proxy safety labels (`oracleSafetyLabel`, `proxySafetyLabel`), policy welfare and power (`policyWelfare`, `policyPower`), sharp Fréchet--Hoeffding partial-identification bounds (`frechetHarmUpperBound`, `condExp_harm_ae_le_frechetHarmUpperBound`, `harmRate_le_integral_frechetHarmUpperBound`, `exists_binaryPotentialOutcome_attaining_frechetHarmUpperBound`), the extended-real welfare-to-harm ratio (`welfareHarmRatio`), and non-degenerate witnesses (`exists_harmRate_and_proxy_witness`).

**Main definitions**

- `ProbabilityTheory.isHarmed`: counterfactual harm predicate `Y true ω < Y false ω`.
- `ProbabilityTheory.harmEvent`, `ProbabilityTheory.harmRate`: policy-induced harm event and its real-valued measure.
- `ProbabilityTheory.thresholdPolicy`: deterministic threshold policy `p ω ≤ α`.
- `ProbabilityTheory.oracleSafetyLabel`, `ProbabilityTheory.proxySafetyLabel`: oracle and observable proxy safety labels.
- `ProbabilityTheory.policyWelfare`, `ProbabilityTheory.policyPower`: policy welfare and treatment power.
- `ProbabilityTheory.frechetHarmUpperBound`: sharp Fréchet--Hoeffding harm upper bound `min (1 - μ₁ x) (μ₀ x)`.
- `ProbabilityTheory.welfareHarmRatio`: extended-real welfare-to-harm ratio in `EReal`.

**Main results**

- `ProbabilityTheory.proxySafetyLabel_le_oracleSafetyLabel`: pointwise dominance of the proxy safety label by the oracle safety label under consistency.
- `ProbabilityTheory.policyWelfare_eq_add_integral_cate`: conditional treatment-effect decomposition of policy welfare.
- `ProbabilityTheory.measureReal_harm_le_min`, `ProbabilityTheory.condExp_harm_ae_le_frechetHarmUpperBound`, `ProbabilityTheory.harmRate_le_integral_frechetHarmUpperBound`: marginal, conditional, and policy-level Fréchet--Hoeffding upper bounds on counterfactual harm.
- `ProbabilityTheory.exists_binaryPotentialOutcome_attaining_frechetHarmUpperBound`: sharpness of the binary Fréchet--Hoeffding upper bound.
- `ProbabilityTheory.welfareHarmRatio_lt_coe_iff`, `ProbabilityTheory.welfareHarmRatio_le_coe_iff`: threshold equivalences for the extended-real welfare-to-harm ratio.

**Sources**: [Kallus 2022](https://doi.org/10.52202/068431-1164), *What's the Harm? Sharp Bounds on the Fraction Negatively Affected by Treatment*; [Tian & Pearl 2000](https://doi.org/10.1023/a:1018912507879), *Probabilities of causation: Bounds and identification*; [Imbens & Rubin 2015](https://doi.org/10.1017/cbo9781139025751), *Causal Inference for Statistics, Social, and Biomedical Sciences*


### Cyclic Structural Causal Models, Interventions, and Twin Networks

`PaperLib.Statistics.Causal.CyclicSCM` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Causal/CyclicSCM.lean) · 52 public theorems · 29 definitions · 1,458 lines

This module formalizes general (possibly cyclic) structural causal models following Bongers, Forré, Peters, and Mooij (2021): finite endogenous and exogenous variable families over measurable spaces, solutions on common probability spaces, interventionally invariant parent sets, unique solvability with respect to subsets of endogenous variables, simple structural causal models, hard $\mathrm{do}$-interventions, twin networks, and counterfactual distributions.

**Main declarations**

- `ProbabilityTheory.CyclicSCM`: cyclic structural causal model over finite endogenous index type `ι` and exogenous index type `J`, with value families `Val : ι → Type*` and `Ex : J → Type*`, jointly measurable structural mechanism `mech`, and exogenous probability measure `exMeasure`.
- `ProbabilityTheory.CyclicSCM.IsProductExogenous`, `ProbabilityTheory.CyclicSCM.ofProduct`: product-measure exogenous structure $\mathbb{P}_{\mathcal{E}} = \prod_{j \in \mathcal{J}} \mathbb{P}_{\mathcal{E}_j}$.
- `ProbabilityTheory.CyclicSCM.IsSolution`, `ProbabilityTheory.CyclicSCM.Solves`: random-variable solutions $(\mathbf{X}, \mathbf{E})$ satisfying $\mathbf{E} \sim \mathbb{P}_{\mathcal{E}}$ and $\mathbf{X} = f(\mathbf{X}, \mathbf{E})$ almost surely.
- `ProbabilityTheory.CyclicSCM.IsEndoParent`, `ProbabilityTheory.CyclicSCM.IsExoParent`, `ProbabilityTheory.CyclicSCM.IsParent`, `ProbabilityTheory.CyclicSCM.parents`, `ProbabilityTheory.CyclicSCM.endoParents`, `ProbabilityTheory.CyclicSCM.exoParents`: parent relation via absence of coordinate-independent measurable equivalents.
- `ProbabilityTheory.CyclicSCM.IsUniquelySolvable`, `ProbabilityTheory.CyclicSCM.IsSimple`: unique solvability on subsets $\mathcal{O} \subseteq \mathcal{I}$ and simplicity.
- `ProbabilityTheory.CyclicSCM.doIntervene`, `ProbabilityTheory.CyclicSCM.twinVal`, `ProbabilityTheory.CyclicSCM.twin`, `ProbabilityTheory.CyclicSCM.twinConst`, `ProbabilityTheory.CyclicSCM.counterfactualLaw`: surgical $\mathrm{do}$-interventions, twin models, and counterfactual distributions.
- `ProbabilityTheory.CyclicSCM.isSimple_doIntervene`, `ProbabilityTheory.CyclicSCM.isSimple_twin`, `ProbabilityTheory.CyclicSCM.isSimple_twinConst`, `ProbabilityTheory.CyclicSCM.IsSimple.of_measurableEquiv`: closure of simple structural causal models under hard interventions, twin-network construction, and coordinate equivalences.
- `ProbabilityTheory.CyclicSCM.exists_solutionMap_of_isUniquelySolvable_univ`, `ProbabilityTheory.CyclicSCM.solution_ae_eq_solutionMap`, `ProbabilityTheory.CyclicSCM.isSolution_solutionMap`, `ProbabilityTheory.CyclicSCM.exists_dummy_endo_exo_of_not_isParent`: canonical measurable solution map and Fubini non-parent coordinate reduction under product exogenous measures.
- `ProbabilityTheory.exists_cyclicSCM_isSimple_witness`: concrete two-variable cyclic structural causal model on $\mathbb{R}^2$ witnessing simplicity and solution existence.

**Sources**: [Bongers, Forré, Peters & Mooij 2021](https://doi.org/10.1214/21-aos2064), *Foundations of structural causal models with cycles and latent variables*; [Pearl 2009](https://doi.org/10.1017/cbo9780511803161), *Causality*


### Causal Directed Acyclic Graphs, Moralization, and $d$-Separation

`PaperLib.Statistics.Causal.DSeparation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Causal/DSeparation.lean) · 113 public theorems · 17 definitions · 1,143 lines

This module develops ancestral hulls (`Digraph.ancestorSet`, `Digraph.descendantSet`, `Digraph.IsAncestralSet`), surgical graph mutilations (`Digraph.deleteInEdges`, `Digraph.deleteOutEdges`), moral graphs (`Digraph.moralGraph`), ancestral moral separation (`Digraph.IsMoralSeparated`), polarised signed walks (`Digraph.SignedWalk`), Pearl's $d$-separation (`Digraph.IsDSeparated`), the Lauritzen–Dawid–Larsen–Leimer equivalence theorem (`Digraph.isDSeparated_iff_isMoralSeparated`), the semi-graphoid axioms, Berkson's collider phenomenon (`Digraph.colliderDigraphFinThree`), directed local Markov separation (`Digraph.IsAcyclic.isDSeparated_singleton_nonDescendant`), and Pearl's graphical back-door criterion (`Digraph.IsBackDoorSet`) on arbitrary universe-polymorphic vertex types `V : Type*`. Overlapping query sets require neither finiteness nor disjointness (`\label{rem:d_separation_generality}`), satisfying `D.IsDSeparated X X Z ↔ X ⊆ Z` (`Digraph.isDSeparated_self_iff_subset`).

**Main declarations**

- `Digraph.ancestorSet`, `Digraph.descendantSet`, `Digraph.IsAncestralSet`, `Digraph.deleteInEdges`, `Digraph.deleteOutEdges`
- `Digraph.moralGraph`, `Digraph.IsMoralSeparated`, `Digraph.SignedWalk`, `Digraph.SignedWalk.IsActive`, `Digraph.SignedWalk.HasFwdStepFrom`, `Digraph.SignedWalk.exists_fin_two_hasFwdStepFrom_and_not_hasFwdStepFrom`, `Digraph.exists_fin_three_isActive_and_not_isActive`, `Digraph.IsDSeparated`
- `Digraph.isDSeparated_iff_isMoralSeparated`, `Digraph.isDSeparated_self_iff_subset`
- `Digraph.isDSeparated_comm`, `Digraph.IsDSeparated.mono`, `Digraph.IsDSeparated.weak_union`, `Digraph.IsDSeparated.contraction`, `Digraph.colliderDigraphFinThree`
- `Digraph.IsAcyclic.isDSeparated_singleton_nonDescendant`, `Digraph.isDSeparated_deleteInEdges_empty`, `Digraph.IsBackDoorSet`, `Digraph.IsBackDoorSet.isDSeparated_deleteInEdges_empty`, `Digraph.IsBackDoorSet.hasFwdStepFrom_of_isActive`, `Digraph.IsBackDoorSet.exists_outEdge_of_isActive`

**Sources**: [Pearl 2009](https://doi.org/10.1017/cbo9780511803161), *Causality*; [Lauritzen, Dawid, Larsen & Leimer 1990](https://doi.org/10.1002/net.3230200503), *Independence properties of directed markov fields*; [Pearl 1995](https://doi.org/10.1093/biomet/82.4.669), *Causal diagrams for empirical research*


### Directed Mixed Graphs, Familial Relations, and Districts

`PaperLib.Statistics.Causal.DirectedMixedGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Causal/DirectedMixedGraph.lean) · 243 public theorems · 30 definitions · 1,125 lines

This module develops the foundational lattice algebra, acyclicity hierarchy, surgical mutilations, familial closure calculus, converse duality, and bidirected district partitions of directed mixed graphs (`Statistics.DirectedMixedGraph V`) on arbitrary universe-polymorphic vertex types `V : Type*` without finiteness or decidability assumptions:

1. **Directed mixed graphs, Boolean algebra structure, subgraphs, surgical mutilation, and converse**: `Statistics.DirectedMixedGraph V` pairing `directed : Digraph V` with `bidirected : SimpleGraph V`; its `CompleteAtomicBooleanAlgebra` lattice and order isomorphism `prodOrderIso` with `Digraph V × SimpleGraph V`; canonical embeddings `pureDirected` and `pureBidirected`; induced subgraphs `induce`; outgoing-arc surgical mutilation `deleteOutEdges`; directed-arc converse `reverse` ($G^{\mathrm{op}}$) and `reverseOrderIso`; and acyclicity predicates `IsADMG` and `IsDAG`.
2. **Familial sets, strict and reflexive ancestry, and ancestral sets**: `parents`, `children`, `strictAncestors`, `strictDescendants`, `ancestors`, `descendants`, `parentSet`, `childSet`, `strictAncestorSet`, `strictDescendantSet`, `ancestorSet`, `descendantSet`, `IsAncestralSet`, digraph bridges `ancestorSet_eq_digraph_ancestorSet` and `descendantSet_eq_digraph_descendantSet`, idempotence, union distributivity, monotonicity, converse duality, and ADMG irreflexivity/asymmetry laws.
3. **Districts ($c$-components) and finite witnesses**: `SameDistrict`, `district`, `sameDistrictSetoid`, partition and restriction properties, singleton collapse on DAGs, and finite witnesses `bowADMGFinTwo`, `chainBidirectedADMGFinThree`, and `directedCycleFinThree`.

**Main declarations**

- `Statistics.DirectedMixedGraph`, `Statistics.DirectedMixedGraph.prodOrderIso`, `Statistics.DirectedMixedGraph.pureDirected`, `Statistics.DirectedMixedGraph.pureBidirected`, `Statistics.DirectedMixedGraph.induce`, `Statistics.DirectedMixedGraph.deleteOutEdges`, `Statistics.DirectedMixedGraph.reverse`, `Statistics.DirectedMixedGraph.reverseOrderIso`
- `Statistics.DirectedMixedGraph.IsADMG`, `Statistics.DirectedMixedGraph.IsDAG`
- `Statistics.DirectedMixedGraph.parents`, `Statistics.DirectedMixedGraph.children`, `Statistics.DirectedMixedGraph.strictAncestors`, `Statistics.DirectedMixedGraph.strictDescendants`, `Statistics.DirectedMixedGraph.ancestors`, `Statistics.DirectedMixedGraph.descendants`, `Statistics.DirectedMixedGraph.parentSet`, `Statistics.DirectedMixedGraph.childSet`, `Statistics.DirectedMixedGraph.strictAncestorSet`, `Statistics.DirectedMixedGraph.strictDescendantSet`, `Statistics.DirectedMixedGraph.ancestorSet`, `Statistics.DirectedMixedGraph.descendantSet`, `Statistics.DirectedMixedGraph.IsAncestralSet`
- `Statistics.DirectedMixedGraph.SameDistrict`, `Statistics.DirectedMixedGraph.district`, `Statistics.DirectedMixedGraph.sameDistrictSetoid`, `Statistics.DirectedMixedGraph.bowADMGFinTwo`, `Statistics.DirectedMixedGraph.chainBidirectedADMGFinThree`, `Statistics.DirectedMixedGraph.directedCycleFinThree`

**Sources**: [Richardson 2003](https://doi.org/10.1111/1467-9469.00323), *Markov Properties for Acyclic Directed Mixed Graphs*; [Richardson, Evans, Robins & Shpitser 2023](https://doi.org/10.1214/22-aos2253), *Nested Markov properties for acyclic directed mixed graphs*; [Verma & Pearl 2013](https://doi.org/10.48550/arxiv.1304.1108), *On the Equivalence of Causal Models*


### Sequential Potential Outcomes and Dynamic Treatment Regimes

`PaperLib.Statistics.Causal.DynamicTreatment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Causal/DynamicTreatment.lean) · 58 public theorems · 21 definitions · 990 lines

Flags: 1 formalization caveat

This module develops the sequential Neyman--Rubin potential-outcomes framework for dynamic treatment regimes over discrete stages `v : ℕ` on universe-polymorphic history spaces `H : ℕ → Type*` and action spaces `A : Type*`, proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `ProbabilityTheory.FeasiblePolicy`, `ProbabilityTheory.obsActionPrefix`: feasible deterministic sequential policies and finite observed action prefixes.
- `ProbabilityTheory.SequentialPotentialOutcomes`, `ProbabilityTheory.inducedActionPrefix`, `ProbabilityTheory.inducedHistory`, `ProbabilityTheory.inducedAction`, `ProbabilityTheory.inducedOutcome`, `ProbabilityTheory.inducedCost`: sequential potential-outcome models and recursively defined policy-induced trajectories.
- `ProbabilityTheory.budgetStoppingTime`, `ProbabilityTheory.budgetActiveIndicator`, `ProbabilityTheory.historyValueFn`, `ProbabilityTheory.IsOptimalSequentialPolicy`: budget-constrained stopping times, active indicators, kernel-integrated history value functions, and policy optimality.
- `ProbabilityTheory.potentialOutcomeSigma`, `ProbabilityTheory.IsSequentialStronglyIgnorable`, `ProbabilityTheory.IsSequentialConsistent`, `ProbabilityTheory.IsSequentialPositive`: potential-outcome σ-algebra, sequential strong ignorability, sequential consistency, and sequential positivity.

**Main results**

- `ProbabilityTheory.inducedActionPrefix_unique_match`, `ProbabilityTheory.inducedHistory_eq_sum_indicator`, `ProbabilityTheory.inducedHistory_eq_sum_prod_indicator`, `ProbabilityTheory.inducedOutcome_eq_sum_prod_indicator`, `ProbabilityTheory.inducedCost_eq_sum_prod_indicator`: Rubin--Robins switching and finite indicator-product sum representations of policy-induced trajectories.
- `ProbabilityTheory.budgetActiveIndicator_zero`, `ProbabilityTheory.budgetActiveIndicator_nonneg`, `ProbabilityTheory.budgetActiveIndicator_le_one`, `ProbabilityTheory.budgetActiveIndicator_antitone`, `ProbabilityTheory.budgetActiveIndicator_eq_zero_of_ge_budgetStoppingTime`, `ProbabilityTheory.budgetActiveIndicator_eq_one_of_lt_budgetStoppingTime`, `ProbabilityTheory.sum_budgetActiveIndicator_mul_le`, `ProbabilityTheory.historyValueFn_nonneg`, `ProbabilityTheory.historyValueFn_le`: monotonicity and uniform bounds for budget-truncated cumulative rewards and value functions.
- `ProbabilityTheory.plugin_regret_le_two_mul`, `ProbabilityTheory.plugin_regret_le_two_sup`, `ProbabilityTheory.IsOptimalSequentialPolicy.plugin_regret_le_two_mul`, `ProbabilityTheory.IsOptimalSequentialPolicy.plugin_regret_le_two_sup`: general and sequential plug-in policy regret bounds.
- `ProbabilityTheory.obs_eq_induced_of_followPolicy`: trajectory consistency theorem equating observed and policy-induced prefixes, histories, outcomes, and costs.
- `ProbabilityTheory.exists_sequentialIdentification_nontrivial`: joint nontrivial witness for regular conditional disintegrations, identification assumptions, value optimality, and exact budget exhaustion.

**Sources**: [Robins 1986](https://doi.org/10.1016/0270-0255(86)90088-6), *A new approach to causal inference in mortality studies with a sustained exposure period—application to control of the healthy worker survivor effect*; [Murphy 2003](https://doi.org/10.1111/1467-9868.00389), *Optimal Dynamic Treatment Regimes*; [Chakraborty & Moodie 2013](https://doi.org/10.1007/978-1-4614-7428-9), *Statistical Methods for Dynamic Treatment Regimes*


### Multi-Stage Dynamic Treatment Regimes

`PaperLib.Statistics.Causal.DynamicTreatmentRegime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Causal/DynamicTreatmentRegime.lean) · 86 public theorems · 39 definitions · 1,177 lines

Flags: 2 formalization caveats

Reusable measure-theoretic framework for multi-stage Dynamic Treatment Regimes (DTRs) with `T` decision stages and `k t` categorical treatments at each stage `t : Fin T`.

**Main definitions**

- `Statistics.Causal.DynamicTreatmentSpace`: carrier-parameterized, universe-polymorphic `T`-stage DTR probability space on `(Ω, P)` with stagewise history spaces `H t`, causal filtration monotonicity, categorical actions `action t : Ω → Fin (k t)`, rewards `reward t : Ω → ℝ`, and propensity scores `propensity t : H t → Fin (k t) → ℝ`.
- `Statistics.Causal.DynamicTreatmentSpace.SatisfiesPositivity`, `RewardBoundedAbove`, `SatisfiesRewardPositivity`, `SatisfiesRewardNonneg`, `SatisfiesStandardAssumptions`, `SatisfiesRelaxedAssumptions`: standing regularity assumptions for inverse probability weighting.
- `Statistics.Causal.DynamicTreatmentSpace.Policy`, `IsMeasurablePolicy`, `ClassScore`, `IsMeasurableClassScore`, `policyOfScore`, `RelClassScore`, `IsMeasurableRelClassScore`, `embedRelClassScore`, `relDiffClassScore`: policies, class-score functions, and reduced relative class-score parameterizations.
- `Statistics.Causal.DynamicTreatmentSpace.totalReward`, `propensityProd`, `ipwWeight`, `policyIndicator`, `valueFun`, `scoreValueFun`, `optimalValue`: IPW value functionals and bounds.
- `Statistics.Causal.DynamicTreatmentSpace.IsCondExpGivenHistoryAction`, `IsOptimalQFunctions`, `canonicalOptimalPolicy`, `SatisfiesSmallNoise`, `Statistics.Causal.blipFun`: conditional expectations given `(H_t, A_t)`, optimal Q-functions, blip functions, and Tsybakov small-noise margin conditions using `Statistics.Classification.marginGap`.
- `Statistics.Causal.DynamicTreatmentSpace.ulift`: universe lifting preserving standing assumptions, small-noise conditions, and value functionals.

**Sources**: [Murphy 2003](https://doi.org/10.1111/1467-9868.00389), *Optimal Dynamic Treatment Regimes*; [Chakraborty & Murphy 2013](https://doi.org/10.1146/annurev-statistics-022513-115553), *Dynamic Treatment Regimes*; [Chakraborty & Moodie 2013](https://doi.org/10.1007/978-1-4614-7428-9), *Statistical Methods for Dynamic Treatment Regimes*


### Dynamic Treatment Regimes: Causal Processes, Filtrations, and Arm Expectations

`PaperLib.Statistics.Causal.DynamicTreatmentRegime.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Causal/DynamicTreatmentRegime/Defs.lean) · 47 public theorems · 12 definitions · 693 lines

Flags: 1 formalization caveat

This module defines finite-horizon dynamic treatment regime probability processes over arbitrary measurable state spaces and finite stagewise action spaces, together with their induced filtrations and Doob--Dynkin conditional expectations:

1. **DTR processes and observable filtrations**: `DtrProcess`, `DtrProcess.obsActPrefix`, `DtrProcess.obsStatePrefix`, `DtrProcess.obsHist`, `DtrProcess.potHist`, `DtrProcess.mHist`, `DtrProcess.mHistAct`, and `DtrProcess.mFuturePath`.
2. **Doob--Dynkin conditional expectations, propensities, and arm expectations**: `DtrProcess.histCondExp`, `DtrProcess.propensity`, `DtrProcess.ae_propensity_pos_self`, and `DtrProcess.armCondExp` with characterization `DtrProcess.armCondExp_ae_eq_condExp_mHistAct`.

**Public declarations** (extracted from source; the module docstring lists none)

`DtrProcess`, `obsActPrefix`, `obsActPrefix_apply`, `obsActPrefix_def`, `measurable_obsActPrefix`, `obsStatePrefix`, `obsStatePrefix_apply`, `obsStatePrefix_def`, `measurable_obsStatePrefix`, `obsHist`, `obsHist_fst`, `obsHist_snd`, `obsHist_def`, `measurable_obsHist`, `potHist`, `potHist_fst`, `potHist_snd`, `potHist_def`, `measurable_potHist`, `potHist_obsActPrefix`, `mHist`, `mHist_def`, `mHistAct`, `mHistAct_def`, `mHist_le`, `mHist_mono`, `mHist_le_mHistAct`, `mHistAct_le`, `mHistAct_le_mHist_of_lt`, `mFuturePath`, `mFuturePath_def`, `mFuturePath_le`, `mHist_obsHist_measurable`, `ite_act_eq_indicator`, `integrable_ite_act`, `histCondExp`, `histCondExp_def`, `stronglyMeasurable_histCondExp`, `measurable_histCondExp`, `histCondExp_comp_obsHist` …

**Sources**: [Robins 1986](https://doi.org/10.1016/0270-0255(86)90088-6), *A new approach to causal inference in mortality studies with a sustained exposure period—application to control of the healthy worker survivor effect*; [Chakraborty & Moodie 2013](https://doi.org/10.1007/978-1-4614-7428-9), *Statistical Methods for Dynamic Treatment Regimes*; [Chakraborty & Murphy 2013](https://doi.org/10.1146/annurev-statistics-022513-115553), *Dynamic Treatment Regimes*


### Dynamic Treatment Regimes: Prefix Histories and Measurable Policies

`PaperLib.Statistics.Causal.DynamicTreatmentRegime.Histories` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Causal/DynamicTreatmentRegime/Histories.lean) · 23 public theorems · 9 definitions · 211 lines

This module develops finite-horizon prefix histories and stagewise decision rules over arbitrary action and state spaces:

1. **Prefix types (`ActPrefix`, `StatePrefix`, `Hist`, `PolicySeq`)**: zero-cast dependent action prefixes `A_{< k}`, state prefixes `S_{\le k}`, observable histories `H_t = (A_{< t}, S_{\le t})`, and dynamic treatment regimes `π`.
2. **Prefix operations and measurability**: `restrictActPrefix`, `extendActPrefix`, `restrictStatePrefix`, `truncHist`, and `PolicyMeasurable`, together with projection, extension, truncation, and product-measurability APIs.

**Public declarations** (extracted from source; the module docstring lists none)

`ActPrefix`, `StatePrefix`, `Hist`, `PolicySeq`, `restrictActPrefix`, `restrictActPrefix_apply`, `restrictActPrefix_def`, `restrictActPrefix_refl`, `restrictActPrefix_trans`, `measurable_restrictActPrefix`, `extendActPrefix`, `extendActPrefix_def`, `extendActPrefix_lt`, `extendActPrefix_self`, `restrictActPrefix_extendActPrefix`, `extendActPrefix_restrictActPrefix`, `measurable_extendActPrefix`, `restrictStatePrefix`, `restrictStatePrefix_apply`, `restrictStatePrefix_def`, `measurable_restrictStatePrefix`, `truncHist`, `truncHist_fst`, `truncHist_snd`, `truncHist_def`, `measurable_truncHist`, `measurable_comp_truncHist`, `truncHist_refl`, `truncHist_truncHist`, `PolicyMeasurable`, `policyMeasurable_def`, `policyMeasurable_iff`

**Sources**: [Chakraborty & Moodie 2013](https://doi.org/10.1007/978-1-4614-7428-9), *Statistical Methods for Dynamic Treatment Regimes*; [Chakraborty & Murphy 2013](https://doi.org/10.1146/annurev-statistics-022513-115553), *Dynamic Treatment Regimes*


### Dynamic Treatment Regimes: Sequential-Ignorability Identification and AIPW Unbiasedness

`PaperLib.Statistics.Causal.DynamicTreatmentRegime.Identification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Causal/DynamicTreatmentRegime/Identification.lean) · 17 public theorems · 2 definitions · 949 lines

This module establishes sequential-ignorability identification for finite-horizon dynamic treatment regimes on canonical `DtrProcess` models, under standard Lean axioms.

**Main definitions**

- `ProbabilityTheory.DtrProcess.IsSequentialIgnorable`: sequential exchangeability of stage-`t` observed actions and future potential paths given observed histories `M.mHist t`.
- `ProbabilityTheory.HasPolicyOverlap`: uniform positivity `η > 0` of the stagewise policy propensity along `π`.

**Main results**

- `ProbabilityTheory.DtrProcess.armCondExp_eq_histCondExp_of_condIndep`, `ProbabilityTheory.DtrProcess.armCondExp_cfOutcomeSum_ae_eq`: conditional-independence collapse of arm-specific conditional expectations to history conditional expectations.
- `ProbabilityTheory.DtrProcess.qFunc_ae_eq_condPolicyValue`, `ProbabilityTheory.DtrProcess.qFunc_ae_eq_condPolicyValue_of_overlap`, `ProbabilityTheory.DtrProcess.integral_qFunc_eq_policyValue`, `ProbabilityTheory.DtrProcess.integral_qFunc_zero_eq_welfare`: backward-induction Q-function identification of conditional and unconditional policy values and welfare.
- `ProbabilityTheory.DtrProcess.condExp_oracleAIPWScore_ae_eq`, `ProbabilityTheory.DtrProcess.condExp_oracleAIPWScore_ae_eq_condPolicyValue`, `ProbabilityTheory.DtrProcess.integral_oracleAIPWScore_eq_policyValue`, `ProbabilityTheory.DtrProcess.integral_oracleAIPWScore_zero_eq_welfare`: conditional and unconditional unbiasedness of the recursive oracle AIPW score.
- `ProbabilityTheory.exists_dtrIdentification_witness`, `ProbabilityTheory.exists_confounded_dtr_nonidentification`: non-degenerate positive and confounded finite-space witnesses.

**Sources**: [Robins 1986](https://doi.org/10.1016/0270-0255(86)90088-6), *A new approach to causal inference in mortality studies with a sustained exposure period—application to control of the healthy worker survivor effect*; [Murphy 2003](https://doi.org/10.1111/1467-9868.00389), *Optimal Dynamic Treatment Regimes*; [Chakraborty & Moodie 2013](https://doi.org/10.1007/978-1-4614-7428-9), *Statistical Methods for Dynamic Treatment Regimes*


### Dynamic Treatment Regimes: Policy Values, Q-Functions, AIPW Scores, and Bounds

`PaperLib.Statistics.Causal.DynamicTreatmentRegime.RegimeValues` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Causal/DynamicTreatmentRegime/RegimeValues.lean) · 36 public theorems · 13 definitions · 700 lines

This module defines policy value functionals (`DtrProcess.welfare`, `DtrProcess.policyValue`, `DtrProcess.futurePolicySum`, `DtrProcess.condPolicyValue`), backward-induction Q-functions (`DtrProcess.qFunc`), and the recursive oracle AIPW score (`DtrProcess.oracleAIPWScore`), together with recursion/measurability APIs, uniform outcome bounds (`IsBoundedOutcome`) and score bounds, the inverse-propensity conditional expectation identity (`DtrProcess.condExp_ipw_mul_ae_eq`), and the counterfactual slice decomposition (`DtrProcess.cfOutcomeTerm`, `DtrProcess.cfOutcomeSum`).

**Public declarations** (extracted from source; the module docstring lists none)

`welfare`, `welfare_def`, `policyValue`, `policyValue_def`, `policyValue_zero_eq_welfare`, `futurePolicySum`, `futurePolicySum_def`, `condPolicyValue`, `condPolicyValue_def`, `measurable_condPolicyValue`, `qFunc`, `qFunc_def`, `qFunc_last`, `qFunc_step`, `measurable_qFunc`, `oracleAIPWScore`, `oracleAIPWScore_def`, `oracleAIPWScore_last`, `oracleAIPWScore_step`, `measurable_eval_hist`, `measurable_eval_mHist`, `measurable_oracleAIPWScore`, `IsBoundedOutcome`, `isBoundedOutcome_def`, `isBoundedOutcome_iff`, `obsOutcome_ae_bounded`, `integrable_obsOutcome`, `integrable_futurePolicySum`, `integral_condPolicyValue`, `qFunc_ae_bounded`, `integrable_qFunc_eval`, `oracleAIPWScore_ae_bounded`, `condExp_ipw_mul_ae_eq`, `extendToHorizon`, `extendToHorizon_def`, `restrictActPrefix_extendToHorizon`, `cfOutcomeTerm`, `cfOutcomeTerm_def`, `cfOutcomeSum`, `cfOutcomeSum_def` …

**Sources**: [Murphy 2003](https://doi.org/10.1111/1467-9868.00389), *Optimal Dynamic Treatment Regimes*; [Chakraborty & Moodie 2013](https://doi.org/10.1007/978-1-4614-7428-9), *Statistical Methods for Dynamic Treatment Regimes*


### Finite-Population Causal OLS Algebra and Asymptotic Variance Ordering

`PaperLib.Statistics.Causal.FinitePopulation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Causal/FinitePopulation.lean) · 96 public theorems · 40 definitions · 1,454 lines

Flags: 1 formalization caveat

Finite-population potential-outcome quantities under a completely randomized experiment (CRE), exact SRSWOR unbiasedness and Neyman variance of the difference-in-means estimator, exact finite-sample algebraic identities for the Neyman, Fisher (additive covariate-adjusted), and Lin (fully interacted covariate-adjusted) OLS treatment-effect estimators, residuals, and Eicker–Huber–White (HC0) variance estimators, and finite-population asymptotic variance ordering and covariate column-space monotonicity under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`observedOutcome`, `observedOutcome_def`, `observedOutcome_apply`, `observedOutcome_of_mem`, `observedOutcome_of_notMem`, `treatmentInd`, `treatmentInd_def`, `treatmentInd_apply`, `treatmentInd_of_mem`, `treatmentInd_of_notMem`, `indivTreatmentEffect`, `indivTreatmentEffect_def`, `indivTreatmentEffect_apply`, `finPopATE`, `finPopATE_def`, `finPopATE_apply`, `observedDiffInMeans`, `observedDiffInMeans_def`, `observedDiffInMeans_apply`, `creDiffInMeans`, `creDiffInMeans_def`, `creDiffInMeans_apply`, `finPopATE_eq_finPopMean_indivTreatmentEffect`, `observedDiffInMeans_observedOutcome`, `integral_diffInMeans_uniformSubsetMeasure`, `variance_diffInMeans_uniformSubsetMeasure`, `neymanDesign`, `neymanDesign_def`, `neymanDesign_apply_zero`, `neymanDesign_apply_one`, `neymanEstimate`, `neymanEstimate_def`, `neymanEstimate_apply`, `neymanEhwVar`, `neymanEhwVar_def`, `neymanEhwVar_apply`, `neymanEhwStdError`, `neymanEhwStdError_def`, `neymanEhwStdError_apply`, `isUnit_det_gramMatrix_neymanDesign` …

**Sources**: [Lin 2013](https://doi.org/10.1214/12-aoas583), *Agnostic notes on regression adjustments to experimental data: Reexamining Freedman’s critique*; [Freedman 2007](https://doi.org/10.1016/j.aam.2006.12.003), *On regression adjustments to experimental data*; [Imbens & Rubin 2015](https://doi.org/10.1017/cbo9781139025751), *Causal Inference for Statistics, Social, and Biomedical Sciences*; [Li & Ding 2017](https://doi.org/10.1080/01621459.2017.1295865), *General Forms of Finite Population Central Limit Theorems with Applications to Causal Inference*


### Instrumental Variables, Principal Stratification, and Local Average Treatment Effects

`PaperLib.Statistics.Causal.InstrumentalVariable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Causal/InstrumentalVariable.lean) · 72 public theorems · 13 definitions · 923 lines

Flags: 1 formalization caveat

This module develops instrumental-variable causal identification in linear constant-effect structural equations and in the nonparametric Angrist–Imbens–Rubin principal-stratification framework for heterogeneous binary treatment effects, together with a six-atom sign-reversal witness under defiance and Manski's nonparametric bounds on the average treatment effect.

**Main declarations**

- `ProbabilityTheory.memLp_structuralOutcome`, `ProbabilityTheory.covariance_structuralOutcome`, `ProbabilityTheory.covariance_structuralOutcome_div_sub`, `ProbabilityTheory.covariance_structuralOutcome_div_eq_iff`, `ProbabilityTheory.IndepFun.covariance_structuralOutcome_div_eq`: square-integrability, structural covariance identity, endogeneity-bias decomposition, and Wald covariance ratio identification for linear structural outcomes `ω ↦ α + β * X ω + ε ω`.
- `ProbabilityTheory.complierSet`, `ProbabilityTheory.defierSet`, `ProbabilityTheory.alwaysTakerSet`, `ProbabilityTheory.neverTakerSet`, `ProbabilityTheory.IsMonotoneInstrument`: principal compliance strata of binary potential treatments `D : Bool → Ω → Bool` and almost-everywhere instrument monotonicity, with measurability, pairwise disjointness, exhaustiveness, ENNReal and real measure first-stage identities, and `ProbabilityTheory.isMonotoneInstrument_iff_measure_defierSet_eq_zero`.
- `ProbabilityTheory.reducedFormOutcome`, `ProbabilityTheory.waldRatio`, `ProbabilityTheory.localAvgTreatmentEffect`, `ProbabilityTheory.integral_reducedFormOutcome_true_sub_false`, `ProbabilityTheory.waldRatio_eq_localAvgTreatmentEffect`, `ProbabilityTheory.waldRatio_ite_eq_localAvgTreatmentEffect`: reduced-form potential outcomes, observable Wald ratio, complier local average treatment effect, the intent-to-treat complier–defier decomposition, and the Angrist–Imbens–Rubin LATE theorem.
- `ProbabilityTheory.defianceSignReversalMeasure`, `ProbabilityTheory.defiancePotentialTreatment`, `ProbabilityTheory.defiancePotentialOutcome`, `ProbabilityTheory.waldRatio_defianceSignReversal_eq_neg_two`, `ProbabilityTheory.exists_waldRatio_lt_zero_of_not_isMonotoneInstrument`: six-atom product probability witness on `Bool × Fin 3` where unit causal effects are at least `1` everywhere and the first stage is strictly positive, yet defiance drives the Wald ratio to `-2`.
- `ProbabilityTheory.manskiLowerBound`, `ProbabilityTheory.manskiUpperBound`, `ProbabilityTheory.manskiLowerBound_le_integral_sub`, `ProbabilityTheory.integral_sub_le_manskiUpperBound`, `ProbabilityTheory.manskiUpperBound_sub_manskiLowerBound`: Manski's nonparametric lower and upper bounds on `∫ ω, (Y₁ ω - Y₀ ω) ∂μ` for bounded outcomes and their exact interval width `b - a`.

**Sources**: [Imbens & Angrist 1994](https://doi.org/10.2307/2951620), *Identification and Estimation of Local Average Treatment Effects*; [Angrist, Imbens & Rubin 1996](https://doi.org/10.1080/01621459.1996.10476902), *Identification of Causal Effects Using Instrumental Variables*; [Manski 1989](https://openalex.org/W1605552950), *NONPARAMETRIC BOUNDS ON TREATMENT EFFECTS*; [Imbens & Rubin 2015](https://doi.org/10.1017/cbo9781139025751), *Causal Inference for Statistics, Social, and Biomedical Sciences*


### Interventional Markov Kernels, $g$-Computation, and Back-Door and Front-Door Identification

`PaperLib.Statistics.Causal.Intervention` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Causal/Intervention.lean) · 53 public theorems · 12 definitions · 918 lines

Measure-theoretic causal interventions on canonical `MeasureTheory.Measure` and `ProbabilityTheory.Kernel` carriers across arbitrary measurable spaces: fixed-action slice kernels and single-stage / front-door adjustment laws; surgical Dirac truncation and normed-space Bochner $g$-computation; Bayesian-inverse disintegrations and latent-confounder back-door and front-door identification; Robins's sequential two-stage $g$-computation formula; and Simpson's confounding sign reversal between observational and interventional risk contrasts.

**Main declarations**

- `ProbabilityTheory.sliceActionKernel`, `ProbabilityTheory.backdoorMeasure`, `ProbabilityTheory.mediatorMarginalKernel`, `ProbabilityTheory.frontdoorMeasure`, `ProbabilityTheory.snd_compProd_const_dirac_compProd`, `ProbabilityTheory.integral_backdoorMeasure`
- `ProbabilityTheory.IsBayesianInverse`, `ProbabilityTheory.isBayesianInverse_id`, `ProbabilityTheory.isBayesianInverse_posterior`, `ProbabilityTheory.obsBackdoorOutcomeKernel`, `ProbabilityTheory.backdoorMeasure_comap_snd`, `ProbabilityTheory.map_obs_marginal_backdoor`, `ProbabilityTheory.backdoorMeasure_latent_eq_obs`
- `ProbabilityTheory.latentFrontdoorLaw`, `ProbabilityTheory.obsFrontdoorOutcomeKernel`, `ProbabilityTheory.map_obs_marginal_frontdoor`, `ProbabilityTheory.mediatorMarginalKernel_obsFrontdoorOutcomeKernel`, `ProbabilityTheory.frontdoorMeasure_obsFrontdoorOutcomeKernel`, `ProbabilityTheory.exists_frontdoor_nonMarkov_counterexample`
- `ProbabilityTheory.snd_sequential_two_stage_g_formula`, `ProbabilityTheory.simpsonPriorZ`, `ProbabilityTheory.simpsonTrtKernel`, `ProbabilityTheory.simpsonOutKernel`, `ProbabilityTheory.simpson_sign_reversal`, `ProbabilityTheory.exists_simpson_sign_reversal`

**Sources**: [Pearl 2009](https://doi.org/10.1017/cbo9780511803161), *Causality*; [Robins 1986](https://doi.org/10.1016/0270-0255(86)90088-6), *A new approach to causal inference in mortality studies with a sustained exposure period—application to control of the healthy worker survivor effect*; [Pearl 1995](https://doi.org/10.1093/biomet/82.4.669), *Causal diagrams for empirical research*


### Latent Projection of Directed Mixed Graphs

`PaperLib.Statistics.Causal.LatentProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Causal/LatentProjection.lean) · 54 public theorems · 5 definitions · 1,037 lines

This module develops the Verma–Pearl–Evans **latent projection** (marginalization) operator `Statistics.DirectedMixedGraph.latentProjection` on directed mixed graphs over arbitrary universe-polymorphic vertex types `V : Type*` without finiteness or decidability hypotheses, all proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Collider-free walk monotonicity and polarity**: subwalk inheritance for `Walk.IsPath` and `Walk.IsColliderFree`, forward-directedness of any collider-free walk lacking an initial arrowhead (`Walk.IsColliderFree.isDirected_of_hasInitHead_eq_false`), and reverse-directedness of any collider-free walk lacking a terminal arrowhead (`Walk.IsColliderFree.isReverseDirected_of_hasTermHead_eq_false`).
2. **Latent projection, monotonicity, induced subgraphs, and ancestral sets**: `G.latentProjection S` encoding marginalized directed arcs via interior-latent directed paths and marginalized bidirected confounding edges via interior-latent collider-free paths with arrowheads at both endpoints; monotonicity in `G`; comparison `G.induce S ≤ G.latentProjection S` on ADMGs; and the identity `G.latentProjection A = G.induce A` whenever `G` is an ADMG and `A` is ancestral in `G` (including `Set.univ` and `G.ancestorSet S`).
3. **Directed reachability, ADMG closure, and familial ancestry preservation**: equivalence of positive-length and reflexive-transitive directed reachability in `G.latentProjection S` and `G` on ADMGs (`IsADMG.transGen_latentProjection_directed_iff`, `IsADMG.reflTransGen_latentProjection_directed_iff`), closure of `IsADMG` under arbitrary latent projection (`IsADMG.latentProjection`), and exact preservation of vertex-level and set-level strict and reflexive ancestors and descendants.
4. **Functoriality of iterated latent projections**: edge-level directed and bidirected equivalences identifying `(G.latentProjection S₁).latentProjection T` with `G.latentProjection (Subtype.val '' T)` (and preimage form for `S₂ ⊆ S₁`) on any ADMG `G`.
5. **Finite separating witnesses on `Fin 3`**: the latent-confounder fork DAG `forkDAGFinThree` ($0 \leftarrow 2 \rightarrow 1$), whose latent projection onto `{0, 1}` is the purely bidirected ADMG $0 \leftrightarrow 1$ (showing that `IsDAG` is not closed under latent projection while `IsADMG` is), and the mediating chain DAG `chainDAGFinThree` ($0 \to 2 \to 1$), whose latent projection onto `{0, 1}` synthesizes the direct arc $0 \to 1$ with empty bidirected component.

**Main definitions**

- `Statistics.DirectedMixedGraph.latentProjection`: latent projection `G(S)` of a directed mixed graph onto `S : Set V`.
- `Statistics.DirectedMixedGraph.forkDAGFinThree`: canonical three-vertex common-cause fork DAG $0 \leftarrow 2 \rightarrow 1$ on `Fin 3`.
- `Statistics.DirectedMixedGraph.chainDAGFinThree`: canonical three-vertex mediating chain DAG $0 \to 2 \to 1$ on `Fin 3`.

**Main results**

- In `Statistics.DirectedMixedGraph.Walk`: `IsSubwalk.isPath`, `IsSubwalk.isColliderFree`, `IsColliderFree.isDirected_of_hasInitHead_eq_false`, `IsColliderFree.isReverseDirected_of_hasTermHead_eq_false`.
- `Statistics.DirectedMixedGraph.latentProjection_directed_adj`, `Statistics.DirectedMixedGraph.latentProjection_bidirected_adj`, `Statistics.DirectedMixedGraph.latentProjection_mono`, `Statistics.DirectedMixedGraph.IsADMG.induce_le_latentProjection`, `Statistics.DirectedMixedGraph.IsADMG.latentProjection_eq_induce_of_isAncestralSet`, `Statistics.DirectedMixedGraph.IsADMG.latentProjection_univ`.
- `Statistics.DirectedMixedGraph.transGen_latentProjection_directed_le`, `Statistics.DirectedMixedGraph.IsADMG.transGen_latentProjection_directed_iff`, `Statistics.DirectedMixedGraph.IsADMG.reflTransGen_latentProjection_directed_iff`, `Statistics.DirectedMixedGraph.IsADMG.latentProjection`, `Statistics.DirectedMixedGraph.IsADMG.mem_strictAncestors_latentProjection_iff`, `Statistics.DirectedMixedGraph.IsADMG.mem_strictDescendants_latentProjection_iff`, `Statistics.DirectedMixedGraph.IsADMG.mem_ancestors_latentProjection_iff`, `Statistics.DirectedMixedGraph.IsADMG.mem_descendants_latentProjection_iff`.
- In `Statistics.DirectedMixedGraph.IsADMG`: `latentProjection_latentProjection_directed_adj_iff`, `latentProjection_latentProjection_bidirected_adj_iff`, `latentProjection_preimage_directed_adj_iff`, `latentProjection_preimage_bidirected_adj_iff`.
- `Statistics.DirectedMixedGraph.not_isDAG_forkDAGFinThree_latentProjection`, `Statistics.DirectedMixedGraph.isDAG_chainDAGFinThree_latentProjection`.

**Sources**: [Verma & Pearl 2013](https://doi.org/10.48550/arxiv.1304.1108), *On the Equivalence of Causal Models*; [Evans 2015](https://doi.org/10.1111/sjos.12194), *Graphs for Margins of Bayesian Networks*; [Richardson 2003](https://doi.org/10.1111/1467-9469.00323), *Markov Properties for Acyclic Directed Mixed Graphs*


### Polarized Mixed Walks, Colliders, Ancestral Unblocking, and $m$-Separation

`PaperLib.Statistics.Causal.MSeparation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Causal/MSeparation.lean) · 216 public theorems · 42 definitions · 1,333 lines

This module develops polarized mixed steps (`Statistics.DirectedMixedGraph.Step`), mixed walks (`Statistics.DirectedMixedGraph.Walk`), interior colliders and non-colliders, textbook walk and path classes, Richardson's ancestral unblocking and $m$-separation (`MConnected`, `IsMSeparated`), the ADMG walk-to-path reduction theorem, equivalence of $m$-separation on purely directed graphs with Pearl's $d$-separation (`Digraph.IsDSeparated`), Pearl's surgical and pathwise back-door criteria (`IsBackDoorSet`, `IsPairBackDoorSet`), and Berkson's mixed collider activation witness on arbitrary universe-polymorphic vertex types `V : Type*`.

**Main declarations**

- `Statistics.DirectedMixedGraph.Step`, `Statistics.DirectedMixedGraph.Step.hasInitHead`, `Statistics.DirectedMixedGraph.Step.hasTermHead`, `Statistics.DirectedMixedGraph.Step.reverse`, `Statistics.DirectedMixedGraph.Step.reverseEquiv`, `Statistics.DirectedMixedGraph.IsADMG.step_ne`
- `Statistics.DirectedMixedGraph.Walk`, `Statistics.DirectedMixedGraph.Walk.length`, `Statistics.DirectedMixedGraph.Walk.support`, `Statistics.DirectedMixedGraph.Walk.interiorSupport`, `Statistics.DirectedMixedGraph.Walk.append`, `Statistics.DirectedMixedGraph.Walk.reverse`, `Statistics.DirectedMixedGraph.Walk.IsSubwalk`
- `Statistics.DirectedMixedGraph.Walk.hasInitHead`, `Statistics.DirectedMixedGraph.Walk.hasTermHead`, `Statistics.DirectedMixedGraph.Walk.colliders`, `Statistics.DirectedMixedGraph.Walk.nonColliders`
- `Statistics.DirectedMixedGraph.Walk.IsPath`, `Statistics.DirectedMixedGraph.Walk.IsDirected`, `Statistics.DirectedMixedGraph.Walk.IsReverseDirected`, `Statistics.DirectedMixedGraph.Walk.IsBidirected`, `Statistics.DirectedMixedGraph.Walk.IsColliderFree`, `Statistics.DirectedMixedGraph.Walk.IsArc`
- `Statistics.DirectedMixedGraph.Walk.IsAncestrallyUnblocked`, `Statistics.DirectedMixedGraph.Walk.IsActive`, `Statistics.DirectedMixedGraph.MConnected`, `Statistics.DirectedMixedGraph.IsMSeparated`, `Statistics.DirectedMixedGraph.IsADMG.exists_isPath_isAncestrallyUnblocked`, `Statistics.DirectedMixedGraph.IsADMG.isMSeparated_iff_not_mConnected`, `Statistics.DirectedMixedGraph.isMSeparated_pureDirected_iff`
- `Statistics.DirectedMixedGraph.IsBackDoorSet`, `Statistics.DirectedMixedGraph.IsPairBackDoorSet`, `Statistics.DirectedMixedGraph.IsADMG.isPairBackDoorSet_iff_isBackDoorSet`, `Statistics.DirectedMixedGraph.berksonColliderADMGFinThree`

**Sources**: [Richardson 2003](https://doi.org/10.1111/1467-9469.00323), *Markov Properties for Acyclic Directed Mixed Graphs*; [Pearl 2009](https://doi.org/10.1017/cbo9780511803161), *Causality*; [Zhang 2008](https://openalex.org/W2099925654), *Causal Reasoning with Ancestral Graphs*


### Counterfactual Causal Mediation Analysis, Sequential Ignorability, and Structural Decomposition

`PaperLib.Statistics.Causal.Mediation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Causal/Mediation.lean) · 69 public theorems · 10 definitions · 1,371 lines

Counterfactual causal mediation analysis on measurable spaces and real Banach spaces:

1. **Counterfactual mediation functionals**: `naturalDirectEffect`, `avgNaturalDirectEffect`, `naturalIndirectEffect`, `avgNaturalIndirectEffect`, `totalMediationEffect`, `avgTotalMediationEffect`, and bridges to `individualEffect`, `avgTreatmentEffect`, and `realizedOutcome`.
2. **Nonparametric decomposition and interaction symmetry**: exact additive decompositions `totalMediationEffect_eq_add`, `totalMediationEffect_eq_add_symm`, `avgTotalMediationEffect_eq_add`, `avgTotalMediationEffect_eq_add_symm`, expected-contrast symmetry across arms, and `HasNoMediatorInteraction` invariance theorems.
3. **Sequential ignorability and nonparametric identification**: `IsSequentialIgnorable`, design-satisfaction theorems (`isSequentialIgnorable_of_deterministic_assignment`, `isSequentialIgnorable_of_baseline_mediator`, `isSequentialIgnorable_of_indep_noise`, `isSequentialIgnorable_of_indepFun`), outcome--mediator independence (`IsSequentialIgnorable.indepFun_outcome_mediator`), and Pearl's mediation formulas (`IsSequentialIgnorable.avgNaturalDirectEffect_eq_obs_sum`, `IsSequentialIgnorable.avgNaturalIndirectEffect_eq_obs_sum`).
4. **Linear structural causal mediation**: `linearSem_naturalDirectEffect`, `linearSem_naturalIndirectEffect`, `linearSem_avgNaturalDirectEffect`, `linearSem_avgNaturalIndirectEffect`, `linearSem_avgTotalMediationEffect`, `linearSem_integral_nested`, `linearSem_avgNaturalIndirectEffect_of_armNoise`, and `linearSem_avgTotalMediationEffect_of_armNoise`.
5. **Nontrivial separation witnesses**: `exists_nonzero_mediation_effects`, `exists_masked_totalMediationEffect_zero`, `exists_mediatorInteraction_asymmetry`, `exists_isSequentialIgnorable_nontrivial`, and `exists_not_isSequentialIgnorable_of_randomized_treatment`.

**Public declarations** (extracted from source; the module docstring lists none)

`naturalDirectEffect`, `naturalDirectEffect_def`, `naturalDirectEffect_apply`, `naturalDirectEffect_eq_individualEffect`, `avgNaturalDirectEffect`, `avgNaturalDirectEffect_def`, `avgNaturalDirectEffect_eq_sub`, `naturalIndirectEffect`, `naturalIndirectEffect_def`, `naturalIndirectEffect_apply`, `avgNaturalIndirectEffect`, `avgNaturalIndirectEffect_def`, `avgNaturalIndirectEffect_eq_sub`, `totalMediationEffect`, `totalMediationEffect_def`, `totalMediationEffect_apply`, `totalMediationEffect_eq_individualEffect`, `totalMediationEffect_eq_individualEffect_fun`, `avgTotalMediationEffect`, `avgTotalMediationEffect_def`, `avgTotalMediationEffect_eq_avgTreatmentEffect`, `avgTotalMediationEffect_eq_sub`, `realizedOutcome_mediation_eq`, `totalMediationEffect_eq_add`, `totalMediationEffect_eq_add_symm`, `avgTotalMediationEffect_eq_add`, `avgTotalMediationEffect_eq_add_symm`, `avgTotalMediationEffect_eq_add_of_integrable`, `avgTotalMediationEffect_eq_add_symm_of_integrable`, `avgNaturalDirectEffect_true_eq_false_of_indirect`, `avgNaturalIndirectEffect_true_eq_false_of_direct`, `avgNaturalDirectEffect_true_eq_false_iff`, `HasNoMediatorInteraction`, `hasNoMediatorInteraction_def`, `hasNoMediatorInteraction_iff`, `hasNoMediatorInteraction_of_pointwise`, `avgNaturalIndirectEffect_true_eq_false_of_pointwise`, `avgNaturalDirectEffect_true_eq_false_of_pointwise`, `HasNoMediatorInteraction.avgNaturalIndirectEffect_eq`, `HasNoMediatorInteraction.avgNaturalDirectEffect_eq` …

**Sources**: [Imai, Keele & Yamamoto 2010](https://doi.org/10.1214/10-sts321), *Identification, Inference and Sensitivity Analysis for Causal Mediation Effects*; [Pearl 2022](https://doi.org/10.1145/3501714.3501736), *Direct and Indirect Effects*; [Pearl 2009](https://doi.org/10.1017/cbo9780511803161), *Causality*


### Missing-Covariate Patterns, Imputation, and Column-Space Hierarchy

`PaperLib.Statistics.Causal.MissingCovariates` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Causal/MissingCovariates.lean) · 121 public theorems · 27 definitions · 1,159 lines

Flags: 2 formalization caveats

Finite-population algebra for missing covariates on an arbitrary finite unit set `U` and finite covariate index set `J` (possibly empty), developed under standard Lean axioms. We define binary missingness indicators, complete-case and complete-covariate subsets, missingness-pattern counts and proportions, five standard covariate representations (complete-covariate, constant-imputed, zero-imputed, missingness-indicator method, pattern-available, and non-redundant pattern-aggregate), invertible shift-reparametrization matrices for the missingness-indicator and pattern-aggregate representations, the Boolean-lattice Möbius transformation relating pattern indicators to monomial pattern factors, explicit matrix column-space inclusions across the representation hierarchy, and concrete specializations to one and two covariates together with a four-unit witness exhibiting all four missingness patterns.

**Public declarations** (extracted from source; the module docstring lists none)

`boolInd`, `boolInd_def`, `boolInd_apply`, `boolInd_true`, `boolInd_false`, `boolInd_sq`, `boolInd_mul_self`, `boolInd_mul_one_sub`, `boolInd_nonneg`, `boolInd_le_one`, `obsMissingness`, `obsMissingness_def`, `obsMissingness_apply`, `obsMissingness_of_mem`, `obsMissingness_of_notMem`, `completeCaseInd`, `completeCaseInd_def`, `completeCaseInd_apply`, `availInd`, `availInd_def`, `availInd_apply`, `availInd_nonneg`, `availInd_le_one`, `availInd_sq`, `availInd_mul_boolInd`, `completeCaseSet`, `completeCaseSet_def`, `mem_completeCaseSet`, `completeCovSet`, `completeCovSet_def`, `mem_completeCovSet`, `patternSet`, `patternSet_def`, `mem_patternSet`, `patternCount`, `patternCount_def`, `patternCount_apply`, `presentPatterns`, `presentPatterns_def`, `mem_presentPatterns` …

**Sources**: [Little & Rubin 2002](https://doi.org/10.1002/9781119013563), *Statistical Analysis with Missing Data*; [Lin 2013](https://doi.org/10.1214/12-aoas583), *Agnostic notes on regression adjustments to experimental data: Reexamining Freedman’s critique*; [Rosenbaum & Rubin 1983](https://doi.org/10.1093/biomet/70.1.41), *The central role of the propensity score in observational studies for causal effects*


### Mixed Graphs, Acyclic Directed Mixed Graphs, Canonical DAGs, and Graph Fixing

`PaperLib.Statistics.Causal.MixedGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Causal/MixedGraph.lean) · 202 public theorems · 31 definitions · 1,497 lines

This module develops causal mixed graphs (`ProbabilityTheory.MixedGraph`), acyclic directed mixed graphs (`ProbabilityTheory.MixedGraph.IsADMG`), genealogical hulls and bidirected districts (`parents`, `parentSet`, `children`, `childSet`, `ancestors`, `descendants`, `siblings`, `district`, `districtSet`, `IsBidirectedConnected`), the canonical directed acyclic graph representation (`canonicalDAG`) on `V ⊕ G.bidir.edgeSet`, conditional graph fixing (`IsFixable`, `IsFixableIn`, `markovBlanket`, `fixSet`, `IsFixingSeqFrom`, `IsFixingSeq`, `IsReachableSet`, `IsIntrinsicSet`), latent projection (`latentProjection`) onto `↥(Lᶜ)`, and concrete finite ADMG witnesses (`ivMixedGraphFinThree`, `vermaMixedGraphFinFour`) on arbitrary universe-polymorphic vertex types `V : Type*`, under standard Lean axioms (Verma and Pearl 1990; Richardson 2003, *Scand. J. Stat.* 30(1):145–157; Richardson, Evans, Robins, and Shpitser 2023, *Ann. Statist.* 51(1):334–361).

**Main declarations**

- `ProbabilityTheory.MixedGraph`, `ProbabilityTheory.MixedGraph.ofDigraph`, `ProbabilityTheory.MixedGraph.ofSimpleGraph`, `ProbabilityTheory.MixedGraph.induce`, `ProbabilityTheory.MixedGraph.deleteVertices`, `ProbabilityTheory.MixedGraph.IsADMG`, `ProbabilityTheory.MixedGraph.Adj`, `ProbabilityTheory.MixedGraph.HasBow`
- `ProbabilityTheory.MixedGraph.parents`, `ProbabilityTheory.MixedGraph.parentSet`, `ProbabilityTheory.MixedGraph.children`, `ProbabilityTheory.MixedGraph.childSet`, `ProbabilityTheory.MixedGraph.compl_parentSet_univ_eq_sinks`, `ProbabilityTheory.MixedGraph.ancestors`, `ProbabilityTheory.MixedGraph.descendants`, `ProbabilityTheory.MixedGraph.siblings`, `ProbabilityTheory.MixedGraph.district`, `ProbabilityTheory.MixedGraph.districtSet`, `ProbabilityTheory.MixedGraph.IsBidirectedConnected`
- `ProbabilityTheory.MixedGraph.canonicalDAG`, `ProbabilityTheory.MixedGraph.isSource_canonicalDAG_inr`, `ProbabilityTheory.MixedGraph.outNeighborSet_canonicalDAG_inr`, `ProbabilityTheory.MixedGraph.isAcyclic_canonicalDAG_iff`, `ProbabilityTheory.MixedGraph.IsADMG.isAcyclic_canonicalDAG`
- `ProbabilityTheory.MixedGraph.IsFixable`, `ProbabilityTheory.MixedGraph.IsFixableIn`, `ProbabilityTheory.MixedGraph.markovBlanket`, `ProbabilityTheory.MixedGraph.fixSet`, `ProbabilityTheory.MixedGraph.fixSet_union`, `ProbabilityTheory.MixedGraph.induce_fixSet_compl`, `ProbabilityTheory.MixedGraph.isFixableIn_iff_isFixable_fixSet_compl`, `ProbabilityTheory.MixedGraph.IsFixingSeqFrom`, `ProbabilityTheory.MixedGraph.IsFixingSeq`, `ProbabilityTheory.MixedGraph.IsReachableSet`, `ProbabilityTheory.MixedGraph.IsIntrinsicSet`
- `ProbabilityTheory.MixedGraph.latentDirRel`, `ProbabilityTheory.MixedGraph.latentProjection`, `ProbabilityTheory.MixedGraph.reflTransGen_latentProjection_dir_iff`, `ProbabilityTheory.MixedGraph.IsADMG.latentProjection`, `ProbabilityTheory.MixedGraph.ivMixedGraphFinThree`, `ProbabilityTheory.MixedGraph.vermaMixedGraphFinFour`

**Sources**: [Richardson 2003](https://doi.org/10.1111/1467-9469.00323), *Markov Properties for Acyclic Directed Mixed Graphs*; [Verma & Pearl 2013](https://doi.org/10.48550/arxiv.1304.1108), *On the Equivalence of Causal Models*; [Richardson, Evans, Robins & Shpitser 2023](https://doi.org/10.1214/22-aos2253), *Nested Markov properties for acyclic directed mixed graphs*; [Evans 2015](https://doi.org/10.1111/sjos.12194), *Graphs for Margins of Bayesian Networks*


### Maximal Arid Equivalence of Discrete Nested Markov Models

`PaperLib.Statistics.Causal.NestedAridEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Causal/NestedAridEquivalence.lean) · 8 public theorems · 1 definitions · 552 lines

This module proves the maximal arid equivalence theorem `ProbabilityTheory.MixedGraph.isNestedMarkov_aridProjection_iff` for finite acyclic directed mixed graphs under standard Lean axioms, derives its directional consequences for nested Markov membership and pairwise nested constraints, and establishes the acyclicity-sharpness counterexample `ProbabilityTheory.MixedGraph.cyclicBowGraphFinTwo_sharpness`.

**Main definitions**

- `ProbabilityTheory.MixedGraph.cyclicBowGraphFinTwo`

**Main results**

- `ProbabilityTheory.MixedGraph.isNestedMarkov_aridProjection_iff`, `ProbabilityTheory.MixedGraph.IsNestedMarkov.aridProjection`, `ProbabilityTheory.MixedGraph.IsNestedMarkov.of_aridProjection`, `ProbabilityTheory.MixedGraph.IsADMG.hasNestedConstraint_iff_not_aridProjection_adj`, `ProbabilityTheory.MixedGraph.IsADMG.hasNestedConstraint_iff_not_denselyConnected`
- `ProbabilityTheory.MixedGraph.aridProjection_eq_self_of_bidir_eq_bot`, `ProbabilityTheory.MixedGraph.isNestedMarkov_aridProjection_iff_of_bidir_eq_bot`, `ProbabilityTheory.MixedGraph.cyclicBowGraphFinTwo_sharpness`

**Sources**: [Richardson, Evans, Robins & Shpitser 2023](https://doi.org/10.1214/22-aos2253), *Nested Markov properties for acyclic directed mixed graphs*; [Shpitser, Evans & Richardson 2018](https://openalex.org/W2809098319), *Acyclic Linear SEMs Obey the Nested Markov Property.*


### Reconstruction of Discrete Nested Markov Models from Intrinsic Kernels

`PaperLib.Statistics.Causal.NestedKernelReconstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Causal/NestedKernelReconstruction.lean) · 10 public theorems · 1 definitions · 599 lines

This module establishes cylinder-marginal tower, sum-update, and product-factorization identities (`PaperLib.ProbabilityTheory.cylinderMarginal_eq_cylinderMarginal_sum_update`, `PaperLib.ProbabilityTheory.dependsOn_finset_prod`, `PaperLib.ProbabilityTheory.sum_update_mul_of_dependsOn_compl`), induced district decomposition under single-vertex removal (`PaperLib.ProbabilityTheory.MixedGraph.inducedDistricts_sdiff_singleton_of_mem`), and the general intrinsic-kernel reconstruction theorem for discrete acyclic directed mixed graphs (`PaperLib.ProbabilityTheory.MixedGraph.IsADMG.isNestedMarkov_of_intrinsicKernels`) on arbitrary universe-polymorphic finite vertex and state types under standard Lean axioms.

**Main results**

- `PaperLib.ProbabilityTheory.dependsOn_finset_prod`, `PaperLib.ProbabilityTheory.sum_update_mul_of_dependsOn_compl`, `PaperLib.ProbabilityTheory.sum_update_finset_prod`, `PaperLib.ProbabilityTheory.cylinderMarginal_mul_left_of_dependsOn`, `PaperLib.ProbabilityTheory.cylinderMarginal_split_notMem`, `PaperLib.ProbabilityTheory.cylinderMarginal_update_eq_of_dependsOn_compl`, `PaperLib.ProbabilityTheory.cylinderMarginal_mul_of_dependsOn_insert`, `PaperLib.ProbabilityTheory.cylinderMarginal_eq_cylinderMarginal_sum_update`: coordinate-locality, sum-update, and product-factorization identities for cylinder marginals.
- `PaperLib.ProbabilityTheory.MixedGraph.inducedDistricts_sdiff_singleton_of_mem`, `PaperLib.ProbabilityTheory.MixedGraph.IsADMG.isNestedMarkov_of_intrinsicKernels`: induced-district splitting under single-vertex removal and intrinsic-kernel reconstruction.

**Sources**: [Richardson, Evans, Robins & Shpitser 2023](https://doi.org/10.1214/22-aos2253), *Nested Markov properties for acyclic directed mixed graphs*; [Shpitser, Evans & Richardson 2018](https://openalex.org/W2809098319), *Acyclic Linear SEMs Obey the Nested Markov Property.*


### Discrete CADMG Kernels, Nested Markov Models, and Sequential Kernel Fixing

`PaperLib.Statistics.Causal.NestedMarkov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Causal/NestedMarkov.lean) · 44 public theorems · 10 definitions · 674 lines

Flags: 1 formalization caveat

This module develops discrete conditional acyclic directed mixed graph (CADMG) kernels (`ProbabilityTheory.IsCADMGKernel`, `ProbabilityTheory.IsPositiveCADMGKernel`), induced district partitions and their intrinsic reachability (`ProbabilityTheory.MixedGraph.inducedDistricts`), guarded one-step and sequential kernel fixing (`ProbabilityTheory.MixedGraph.fixKernel`, `ProbabilityTheory.MixedGraph.fixSeqKernel`), the discrete nested Markov model (`ProbabilityTheory.MixedGraph.IsNestedMarkov`), and unconditional sequential kernel uniqueness and product/arid-maximal base cases on arbitrary universe-polymorphic finite vertex and state types (Shpitser, Evans, and Richardson 2018, *Proc. 34th UAI*, pp. 735–745; Richardson, Evans, Robins, and Shpitser 2023, *Ann. Statist.* 51(1):334–361).

**Main declarations**

- `ProbabilityTheory.le_cylinderMarginal_self`, `ProbabilityTheory.cylinderMarginal_pos_of_pos`
- `ProbabilityTheory.IsCADMGKernel`, `ProbabilityTheory.IsPositiveCADMGKernel`
- `ProbabilityTheory.MixedGraph.inducedDistricts`, `ProbabilityTheory.MixedGraph.disjoint_of_mem_inducedDistricts`, `ProbabilityTheory.MixedGraph.biUnion_inducedDistricts`, `ProbabilityTheory.MixedGraph.inducedDistricts_eq_singleton_of_isBidirectedConnected`, `ProbabilityTheory.MixedGraph.IsADMG.isIntrinsicSet_of_mem_inducedDistricts`, `ProbabilityTheory.MixedGraph.IsADMG.isReachableSet_of_mem_inducedDistricts`
- `ProbabilityTheory.MixedGraph.fixKernel`, `ProbabilityTheory.MixedGraph.fixSeqKernel`, `ProbabilityTheory.MixedGraph.IsNestedMarkov`
- `ProbabilityTheory.MixedGraph.IsNestedMarkov.eq_fixSeqKernel_of_pos`, `ProbabilityTheory.MixedGraph.IsNestedMarkov.fixSeqKernel_eq_of_pos`, `ProbabilityTheory.prodDist`, `ProbabilityTheory.uniformConfigDist`, `ProbabilityTheory.MixedGraph.isNestedMarkov_prodDist`, `ProbabilityTheory.MixedGraph.isNestedMarkov_uniformConfigDist`, `ProbabilityTheory.MixedGraph.isNestedMarkov_aridProjection_iff_of_isArid_of_isMaximal`

**Sources**: [Richardson, Evans, Robins & Shpitser 2023](https://doi.org/10.1214/22-aos2253), *Nested Markov properties for acyclic directed mixed graphs*; [Shpitser, Evans & Richardson 2018](https://openalex.org/W2809098319), *Acyclic Linear SEMs Obey the Nested Markov Property.*; [Richardson 2003](https://doi.org/10.1111/1467-9469.00323), *Markov Properties for Acyclic Directed Mixed Graphs*


### Pairwise Nested Markov Factorizations, Realizations, and Independence Constraints

`PaperLib.Statistics.Causal.PairwiseNestedConstraints` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Causal/PairwiseNestedConstraints.lean) · 25 public theorems · 12 definitions · 1,003 lines

This module develops discrete pairwise independent-complement binary distributions (`ProbabilityTheory.indepPairDist`, `ProbabilityTheory.correlatedBoolPairDist`), unconditional nested Markov realizability along adjacent vertex pairs (`ProbabilityTheory.MixedGraph.IsADMG.isNestedMarkov_indepPairDist_of_adj`), unconditional independence factorization for non-densely-connected pairs (`ProbabilityTheory.MixedGraph.IsADMG.indep_of_not_denselyConnected`), and pairwise nested Markov constraints (`ProbabilityTheory.MixedGraph.HasNestedConstraint`) on arbitrary universe-polymorphic finite vertex types under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.indepPairDist`, `ProbabilityTheory.isProbDist_indepPairDist`, `ProbabilityTheory.indepPairDist_pos`
- `ProbabilityTheory.correlatedBoolPairDist`, `ProbabilityTheory.isProbDist_correlatedBoolPairDist`, `ProbabilityTheory.correlatedBoolPairDist_pos`
- `ProbabilityTheory.MixedGraph.HasNestedConstraint`
- `ProbabilityTheory.MixedGraph.IsADMG.isNestedMarkov_indepPairDist_of_adj`, `ProbabilityTheory.MixedGraph.IsADMG.not_hasNestedConstraint_of_adj`
- `ProbabilityTheory.MixedGraph.IsADMG.indep_of_not_denselyConnected`, `ProbabilityTheory.MixedGraph.IsADMG.hasNestedConstraint_of_not_denselyConnected`, `ProbabilityTheory.MixedGraph.IsADMG.hasNestedConstraint_of_not_aridProjection_adj`, `ProbabilityTheory.MixedGraph.IsADMG.hasNestedConstraint_iff_not_adj_of_isArid_of_isMaximal`, `ProbabilityTheory.MixedGraph.IsADMG.hasNestedConstraint_aridProjection_iff`, `ProbabilityTheory.MixedGraph.directedEdgeGraphFinTwo`, `ProbabilityTheory.MixedGraph.correlatedFinTwoDist`, `ProbabilityTheory.MixedGraph.directedEdgeGraphFinTwo_not_isNestedMarkov_bot`

**Sources**: [Richardson, Evans, Robins & Shpitser 2023](https://doi.org/10.1214/22-aos2253), *Nested Markov properties for acyclic directed mixed graphs*; [Evans 2018](https://doi.org/10.1214/17-aos1631), *Margins of discrete Bayesian networks*


### Potential Outcomes, Confounding Bias, and Propensity Score Sufficiency

`PaperLib.Statistics.Causal.PotentialOutcome` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Causal/PotentialOutcome.lean) · 61 public theorems · 9 definitions · 904 lines

Flags: 1 formalization caveat

This module develops the Neyman--Rubin potential-outcomes framework for binary treatments on arbitrary measurable spaces with Banach-space-valued and real-valued potential outcomes: consistency (`realizedOutcome`), individual/marginal/conditional causal effects, Rubin--Heckman selection-bias and heterogeneity decompositions, randomized identification (`IndepFun`), propensity scores (`propensityScore`), balancing sub-$\sigma$-algebras (`IsBalancingSigma`), conditional unconfoundedness (`IsUnconfounded`), Rosenbaum--Rubin balancing `iff` and propensity sufficiency, conditional regression factorizations, Horvitz--Thompson IPW identification under strict overlap, and `[Nontrivial]` separation witnesses.

**Main declarations**

- `ProbabilityTheory.realizedOutcome`, `ProbabilityTheory.individualEffect`, `ProbabilityTheory.avgTreatmentEffect`, `ProbabilityTheory.condAvgTreatmentEffect`.
- `ProbabilityTheory.propensityScore`, `ProbabilityTheory.IsBalancingSigma`, `ProbabilityTheory.IsUnconfounded`, `ProbabilityTheory.horvitzThompsonContrast`.
- `ProbabilityTheory.isBalancingSigma_iff_propensityScore_ae_eq`, `ProbabilityTheory.IsUnconfounded.of_isBalancingSigma`, `ProbabilityTheory.IsUnconfounded.comap_propensityScore`.
- `ProbabilityTheory.condExp_horvitzThompsonContrast_ae_eq`, `ProbabilityTheory.integral_horvitzThompsonContrast`.

**Sources**: [Rubin 1974](https://doi.org/10.1037/h0037350), *Estimating causal effects of treatments in randomized and nonrandomized studies.*; [Rosenbaum & Rubin 1983](https://doi.org/10.1093/biomet/70.1.41), *The central role of the propensity score in observational studies for causal effects*; [Imbens & Rubin 2015](https://doi.org/10.1017/cbo9781139025751), *Causal Inference for Statistics, Social, and Biomedical Sciences*


### Principal Stratification and Nonparametric Identification

`PaperLib.Statistics.Causal.PrincipalStratification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Causal/PrincipalStratification.lean) · 57 public theorems · 15 definitions · 1,118 lines

This module develops the Frangakis--Rubin principal-stratification framework for post-treatment variables and heterogeneous causal effects on general measurable spaces under standard Lean axioms. Given binary potential post-treatment responses $P_0, P_1 : \Omega \to \alpha$ and potential outcomes $Y_0, Y_1 : \Omega \to E$, principal strata classify units by their joint potential post-treatment pair $(P_0(\omega), P_1(\omega))$, inducing the canonical trichotomy into dissociative ($P_1 = P_0$), positive associative ($P_0 < P_1$), and negative associative ($P_1 < P_0$) subpopulations as well as functional variants determined by a comparison map $g : \alpha \times \alpha \to \beta$.

**Main declarations**

- `ProbabilityTheory.principalStratumSet`, `ProbabilityTheory.principalStratumBySet`, `ProbabilityTheory.dissociativeStratumSet`, `ProbabilityTheory.posAssociativeStratumSet`, `ProbabilityTheory.negAssociativeStratumSet`, `ProbabilityTheory.dissociativeStratumBySet`, `ProbabilityTheory.posAssociativeStratumBySet`, `ProbabilityTheory.negAssociativeStratumBySet`: joint and functional principal strata together with measurability, pairwise disjointness, and trichotomy partition theorems.
- `ProbabilityTheory.principalCausalEffect`, `ProbabilityTheory.principalCausalEffectBy`, `ProbabilityTheory.principalCausalEffect_eq_sub`, `ProbabilityTheory.principalCausalEffectBy_eq_sub`, `ProbabilityTheory.avgTreatmentEffect_eq_add_principalCausalEffectBy_trichotomy`: principal causal effects, set-average linearity, and probability-weighted trichotomy decomposition of the average treatment effect.
- `ProbabilityTheory.IsJointlyUnconfounded`, `ProbabilityTheory.IsJointlyUnconfounded.isUnconfounded_postTreatment`, `ProbabilityTheory.IsJointlyUnconfounded.isUnconfounded_outcome`, `ProbabilityTheory.IsJointlyUnconfounded.isUnconfounded_sup_postTreatment`: joint conditional unconfoundedness, marginal projections, and weak union onto $m_X \vee \sigma(P_0, P_1)$.
- `ProbabilityTheory.setAverage_realizedOutcome_inter_stratum_eq`, `ProbabilityTheory.setAverage_realizedOutcome_inter_stratum_fiber_eq`, `ProbabilityTheory.principalCausalEffectBy_eq_sum_covariate_cells`, `ProbabilityTheory.principalCausalEffectBy_eq_setAverage_sub_of_isJointlyUnconfounded_bot`: nonparametric identification of within-stratum observed-arm means and finite-covariate standardization formulas for principal causal effects.
- `ProbabilityTheory.exists_principalStratification_identification_witness`: concrete six-atom probability witness on `Bool × Fin 3` satisfying joint unconfoundedness with positive-probability dissociative and positive associative strata and distinct PCEs.

**Sources**: [Frangakis & Rubin 2002](https://doi.org/10.1111/j.0006-341x.2002.00021.x), *Principal Stratification in Causal Inference*; [Imbens & Rubin 2015](https://doi.org/10.1017/cbo9781139025751), *Causal Inference for Statistics, Social, and Biomedical Sciences*


### Probabilities of Causation, Partial Identification Bounds, and Stratified Tightening

`PaperLib.Statistics.Causal.ProbabilityOfCausation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Causal/ProbabilityOfCausation.lean) · 24 public theorems · 6 definitions · 860 lines

This module formalizes Pearl's counterfactual Probabilities of Causation for binary treatments and binary outcomes on arbitrary probability spaces (`Ω : Type*`):

- `ProbabilityTheory.probNecessitySufficiency` ($\mathrm{PNS} := P(Z_1 = 1, Z_0 = 0)$), `ProbabilityTheory.probNecessity` ($\mathrm{PN} := P(Z_0 = 0 \mid X = 1, Z = 1)$), and `ProbabilityTheory.probSufficiency` ($\mathrm{PS} := P(Z_1 = 1 \mid X = 0, Z = 0)$).
- **Pearl's identification under exogeneity and monotonicity** (`probNecessity_eq_div_of_indepFun`, `probSufficiency_eq_div_of_indepFun`, `probNecessitySufficiency_eq_of_monotone`): quotient formulas relating $\mathrm{PN}, \mathrm{PS}, \mathrm{PNS}$ under counterfactual exogeneity, and point identification under monotonicity $Z_0 \le Z_1$ a.e.
- **Fréchet–Hoeffding and Tian–Pearl bounds** (`probNecessitySufficiency_nonneg`, `sub_le_probNecessitySufficiency`, `probNecessitySufficiency_le_true`, `probNecessitySufficiency_le_false`, `tianPearl_bounds_of_indepFun`): universal counterfactual envelope and observational Tian–Pearl bounds $\max(0, p_{11} - p_{10}) \le \mathrm{PNS} \le \min(p_{11}, p_{00})$ under treatment exogeneity.
- **Dawid–Musio–Murtas stratified bounds** (`dawidLowerBound`, `dawidUpperDefect`, `dawid_bounds_of_condExog`, `dawid_bounds_of_exog`, `tianPearl_le_dawidLowerBound`, `dawidUpper_le_tianPearl`, `exists_dawid_strictly_tighter_tianPearl`): stratified lower and upper bounds given an auxiliary covariate/treatment $Y$, containment inside the Tian–Pearl interval, and an explicit non-degenerate witness showing strict tightening.

**Main declarations**

- `ProbabilityTheory.probNecessitySufficiency`, `ProbabilityTheory.probNecessity`, `ProbabilityTheory.probSufficiency`
- `ProbabilityTheory.probNecessity_eq_div_of_indepFun`, `ProbabilityTheory.probSufficiency_eq_div_of_indepFun`, `ProbabilityTheory.probNecessitySufficiency_eq_of_monotone`
- `ProbabilityTheory.tianPearl_bounds_of_indepFun`
- `ProbabilityTheory.dawidLowerBound`, `ProbabilityTheory.dawidUpperDefect`, `ProbabilityTheory.dawid_bounds_of_condExog`, `ProbabilityTheory.dawid_bounds_of_exog`
- `ProbabilityTheory.tianPearl_le_dawidLowerBound`, `ProbabilityTheory.dawidUpper_le_tianPearl`, `ProbabilityTheory.exists_dawid_strictly_tighter_tianPearl`

**Sources**: [Tian & Pearl 2000](https://doi.org/10.1023/a:1018912507879), *Probabilities of causation: Bounds and identification*; [Dawid, Musio & Murtas 2017](https://doi.org/10.1093/lpr/mgx012), *The probability of causation1*; [Pearl 2009](https://doi.org/10.1017/cbo9780511803161), *Causality*


### Proximal Causal Inference

`PaperLib.Statistics.Causal.ProximalCausal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Causal/ProximalCausal.lean) · 29 public theorems · 9 definitions · 889 lines

This module develops the measure-theoretic framework of proximal causal inference (PCI) for causal effect and policy evaluation under unmeasured confounding with negative control actions and negative control outcomes. Moment restrictions, propensity-inverse characterizations, and a non-degenerate confounded binary witness are provided in `PaperLib.Statistics.Causal.ProximalCausalCharacterization`.

**Main Definitions**

- `ProbabilityTheory.factualOutcome`, `ProbabilityTheory.targetOutcome`, `ProbabilityTheory.targetIndicator`: factual outcomes, counterfactual target outcomes, and action-target match indicators.
- `ProbabilityTheory.condPropensity`: conditional action propensity `P(A = a | X)`.
- `ProbabilityTheory.IsLatentActionBridge`, `ProbabilityTheory.IsObservedActionBridge`: latent and observed action (confounding) bridge functions.
- `ProbabilityTheory.IsLatentOutcomeBridge`, `ProbabilityTheory.IsObservedOutcomeBridge`: latent and observed outcome bridge functions.
- `ProbabilityTheory.doublyRobustBridge`: the doubly robust proximal estimating functional.

**Main Results**

- `ProbabilityTheory.isObservedActionBridge_of_isLatentActionBridge` and `ProbabilityTheory.isObservedOutcomeBridge_of_isLatentOutcomeBridge`: latent bridge functions are observed bridge functions under negative-control conditional independence.
- `ProbabilityTheory.integral_actionBridge_mul_target_eq`, `ProbabilityTheory.integral_outcomeBridge_sum_eq`, `ProbabilityTheory.integral_observedActionBridge_mul_outcome_eq_sum`, `ProbabilityTheory.integral_action_mul_observedOutcomeBridge_eq`, `ProbabilityTheory.integral_actionBridge_mul_target_eq_sum_outcomeBridge`, `ProbabilityTheory.integral_observedActionBridge_mul_target_eq`, `ProbabilityTheory.integral_observedOutcomeBridge_sum_eq`, `ProbabilityTheory.integral_doublyRobustBridge_eq`, and `ProbabilityTheory.integral_doublyRobustBridge_eq_of_latent`: importance-sampling, regression, cross-bridge orthogonality, observed-bridge, and doubly robust identification theorems.

**Sources**: [Miao, Geng & Tchetgen 2018](https://doi.org/10.1093/biomet/asy038), *Identifying causal effects with proxy variables of an unmeasured confounder*; [Tchetgen, Ying, Cui et al. 2024](https://doi.org/10.1214/23-sts911), *An Introduction to Proximal Causal Inference*; [Cui, Pu, Shi et al. 2023](https://doi.org/10.1080/01621459.2023.2191817), *Semiparametric Proximal Causal Inference*


### Characterizations of Proximal Causal Inference Bridges

`PaperLib.Statistics.Causal.ProximalCausalCharacterization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Causal/ProximalCausalCharacterization.lean) · 6 public theorems · 0 definitions · 566 lines

This module establishes moment-restriction and conditional-expectation / inverse-propensity characterizations of observed action and outcome bridge functions in proximal causal inference.

**Main Results**

- `ProbabilityTheory.integral_actionBridge_test_eq_zero` and `ProbabilityTheory.isObservedActionBridge_iff_forall_integral_eq_zero`: moment restrictions and characterization of observed action bridges via bounded measurable test functions.
- `ProbabilityTheory.isObservedOutcomeBridge_iff_condExp` and `ProbabilityTheory.condExp_outcomeBridge_sub_eq_zero`: conditional-expectation and residual characterizations of observed outcome bridges.
- `ProbabilityTheory.isObservedActionBridge_iff_condExp` and `ProbabilityTheory.isObservedActionBridge_iff_condExp_of_pos`: equivalence of observed action bridges with positivity of conditional propensities and the inverse-propensity formula.

**Sources**: [Miao, Geng & Tchetgen 2018](https://doi.org/10.1093/biomet/asy038), *Identifying causal effects with proxy variables of an unmeasured confounder*; [Tchetgen, Ying, Cui et al. 2024](https://doi.org/10.1214/23-sts911), *An Introduction to Proximal Causal Inference*; [Cui, Pu, Shi et al. 2023](https://doi.org/10.1080/01621459.2023.2191817), *Semiparametric Proximal Causal Inference*


### Recursive Structural Causal Models and Pearl Causal Hierarchy Valuations

`PaperLib.Statistics.Causal.RecursiveSCM` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Causal/RecursiveSCM.lean) · 32 public theorems · 13 definitions · 585 lines

This module formalizes universe-polymorphic recursive structural causal models (`ProbabilityTheory.RecursiveSCM`), induced causal diagrams, canonical solutions by well-founded recursion, surgical $\mathrm{do}$-intervention submodels, potential outcomes, Pearl's consistency theorem, finite-exogenous associational, interventional, and counterfactual valuations of the Pearl Causal Hierarchy, and concrete two-variable Boolean models witnessing confounding separation and cross-world counterfactual non-factorization, proved under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.RecursiveSCM`: recursive structural causal model over an endogenous index type `ι`, value family `Val : ι → Type*`, and exogenous background space `U`.
- `ProbabilityTheory.RecursiveSCM.causalDiagram`, `ProbabilityTheory.RecursiveSCM.isAcyclic_causalDiagram`, `ProbabilityTheory.RecursiveSCM.sol`, `ProbabilityTheory.RecursiveSCM.sol_eq`, `ProbabilityTheory.RecursiveSCM.sol_unique`: induced directed acyclic causal diagram and unique structural fixed-point solution.
- `ProbabilityTheory.RecursiveSCM.intervene`, `ProbabilityTheory.RecursiveSCM.intervene_parents`, `ProbabilityTheory.RecursiveSCM.causalDiagram_intervene_eq_deleteInEdges`, `ProbabilityTheory.RecursiveSCM.potentialOutcome`, `ProbabilityTheory.RecursiveSCM.potentialOutcome_eq_sol_of_eq`: surgical $\mathrm{do}$-intervention submodels, incoming-edge deletion identity, potential outcomes, and Pearl's consistency theorem.
- `ProbabilityTheory.scmAssociationalValuation`, `ProbabilityTheory.scmInterventionalValuation`, `ProbabilityTheory.scmCounterfactualValuation`: associational, interventional, and multi-world counterfactual valuations over a finite exogenous space, together with submodel/hierarchy reductions and `[0, 1]` probability bounds under `ProbabilityTheory.IsProbDist`.
- `ProbabilityTheory.exists_scm_interventional_ne_associational`, `ProbabilityTheory.exists_scm_counterfactual_ne_product`: concrete two-variable Boolean models separating interventional from associational valuations and joint counterfactual valuations from products of interventional marginals.

**Sources**: [Pearl 2009](https://doi.org/10.1017/cbo9780511803161), *Causality*; [Bongers, Forré, Peters & Mooij 2021](https://doi.org/10.1214/21-aos2064), *Foundations of structural causal models with cycles and latent variables*


### Population Limits and Variance Ordering for Causal Regression Adjustment

`PaperLib.Statistics.Causal.RegressionAdjustment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Causal/RegressionAdjustment.lean) · 40 public theorems · 8 definitions · 864 lines

Limiting regression slopes, adjusted potential-outcome variances, finite-population CRE variance identities and ordering (`v_L ≤ v_F`, `v_L ≤ v_N`), convergence of finite-population CRE parameters, nonnegativity of limiting variances, and covariate column-space monotonicity under standard Lean axioms. All declarations are universe-polymorphic over filter indices `ι`, finite populations `U k`, and finite covariate indices `J` (including empty `J`).

**Main declarations**

- `ProbabilityTheory.limOlsSlope`, `ProbabilityTheory.limFisherSlope`, `ProbabilityTheory.limAdjustedVar`, `ProbabilityTheory.limTauVar`, `ProbabilityTheory.limAdjustedTauVar`, `ProbabilityTheory.limCreVarNeyman`, `ProbabilityTheory.limCreVarFisher`, `ProbabilityTheory.limCreVarLin`: limiting slopes, adjusted variances, and asymptotic CRE variances, with `_def` and `@[simp]` `_apply` APIs.
- `ProbabilityTheory.finPopVar_adjustedOutcome`, `ProbabilityTheory.finPopCov_adjustedOutcome`, `ProbabilityTheory.finPopVar_indivTreatmentEffect_eq_limTauVar`, `ProbabilityTheory.finPopVar_indivTreatmentEffect_adjustedOutcome`, `ProbabilityTheory.finPopCreVar_eq_limCreVarNeyman`, `ProbabilityTheory.finPopCreVarFisher_eq_limCreVarFisher`, `ProbabilityTheory.finPopCreVarLin_eq_limCreVarLin`, `ProbabilityTheory.limAdjustedVar_limOlsSlope`, `ProbabilityTheory.limCreVarFisher_sub_limCreVarLin`, `ProbabilityTheory.limCreVarLin_le_limCreVarNeyman`, `ProbabilityTheory.limCreVarLin_le_limCreVarFisher`: exact finite-population representations and algebraic variance-ordering theorems.
- `ProbabilityTheory.tendsto_popOlsSlope`, `ProbabilityTheory.tendsto_popFisherSlope`, `ProbabilityTheory.tendsto_finPopCreVar`, `ProbabilityTheory.tendsto_finPopCreVarFisher`, `ProbabilityTheory.tendsto_finPopCreVarLin`, `ProbabilityTheory.limTauVar_nonneg_of_tendsto`, `ProbabilityTheory.limAdjustedTauVar_nonneg_of_tendsto`, `ProbabilityTheory.limCreVarNeyman_nonneg_of_tendsto`, `ProbabilityTheory.limCreVarFisher_nonneg_of_tendsto`, `ProbabilityTheory.limCreVarLin_nonneg_of_tendsto`, `ProbabilityTheory.limCreVarLin_le_of_colSpace_le`, `ProbabilityTheory.range_mulVecLin_le_iff_exists_mul`, `ProbabilityTheory.limCreVarLin_le_of_range_mulVecLin_le`: convergence, nonnegativity, and asymptotic covariate column-space monotonicity.

**Sources**: [Lin 2013](https://doi.org/10.1214/12-aoas583), *Agnostic notes on regression adjustments to experimental data: Reexamining Freedman’s critique*; [Freedman 2007](https://doi.org/10.1016/j.aam.2006.12.003), *On regression adjustments to experimental data*; [Li & Ding 2017](https://doi.org/10.1080/01621459.2017.1295865), *General Forms of Finite Population Central Limit Theorems with Applications to Causal Inference*


### Asymptotic Normality and Consistency for Causal Regression Adjustment

`PaperLib.Statistics.Causal.RegressionAdjustmentCLT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Causal/RegressionAdjustmentCLT.lean) · 21 public theorems · 0 definitions · 1,454 lines

Mean-free SRSWOR weak laws of large numbers, asymptotic Gram invertibility, sample slope consistency, and central limit theorems for the Neyman, Fisher (additive), and Lin (interacted) treatment-effect estimators under completely randomized experiments (CRE) and standard Lean axioms. All declarations are universe-polymorphic over `ι`, `U k`, and `J` (including empty `J`).

**Main declarations**

- `ProbabilityTheory.tendstoInProb.congr_inProb`, `ProbabilityTheory.tendstoInProb_zero_of_tendstoInDistribution_zero`, `ProbabilityTheory.tendstoInProb_subCov_uniformSubsetMeasure_of_fourth_moment_bdd`, `ProbabilityTheory.tendstoInProb_subCov_compl_uniformSubsetMeasure_of_fourth_moment_bdd`, `ProbabilityTheory.tendstoInProb_pooledSubVecCov`: congruence in probability, portmanteau transfer at `0`, and mean-free SRSWOR weak laws for empirical covariances and pooled Gram matrices.
- `ProbabilityTheory.tendsto_measureReal_not_isUnit_det_pooledSubVecCov`, `ProbabilityTheory.tendsto_measureReal_not_isUnit_det_subVecCov`, `ProbabilityTheory.tendsto_measureReal_not_isUnit_det_subVecCov_compl`, `ProbabilityTheory.tendstoInProb_subOlsSlope_treated`, `ProbabilityTheory.tendstoInProb_subOlsSlope_control`, `ProbabilityTheory.tendstoInProb_fisherSampleSlope`, `ProbabilityTheory.tendstoInProb_linSampleSlope`: asymptotic Gram invertibility and slope consistency for within-arm OLS, Fisher, and Lin estimators.
- `ProbabilityTheory.tendstoInProb_subMean_sub_finPopMean`, `ProbabilityTheory.tendstoInProb_subMean_compl_sub_finPopMean`, `ProbabilityTheory.tendstoInProb_subVecMean_sub_compl`: mean-free SRSWOR mean-deviation WLLNs.
- `ProbabilityTheory.creAsyVar_limAdjustedVar_nonneg_of_tendsto`, `ProbabilityTheory.tendstoInDistribution_diffInMeans_sub_dotProduct`, `ProbabilityTheory.tendstoInDistribution_neymanEstimate`, `ProbabilityTheory.tendstoInDistribution_fisherEstimate`, `ProbabilityTheory.tendstoInDistribution_linEstimate`: master CRE CLT with consistent slopes and asymptotic normality of the Neyman, Fisher, and Lin estimators.
- `ProbabilityTheory.exists_regressionAdjustmentCLT_witness`: unconditional non-vacuity witness with `S_xx.PosDef`, `0 < v_L < v_N`, `v_L < v_F`, and all three Gaussian limits.

**Sources**: [Li & Ding 2017](https://doi.org/10.1080/01621459.2017.1295865), *General Forms of Finite Population Central Limit Theorems with Applications to Causal Inference*; [Lin 2013](https://doi.org/10.1214/12-aoas583), *Agnostic notes on regression adjustments to experimental data: Reexamining Freedman’s critique*; [Freedman 2007](https://doi.org/10.1016/j.aam.2006.12.003), *On regression adjustments to experimental data*


### Eicker–Huber–White Variance Consistency for Causal Regression Adjustment

`PaperLib.Statistics.Causal.RegressionAdjustmentEHW` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Causal/RegressionAdjustmentEHW.lean) · 7 public theorems · 0 definitions · 1,214 lines

Asymptotic consistency and conservative variance estimation of the Eicker–Huber–White (HC0) sandwich standard errors for the Neyman, Fisher (additive), and Lin (fully interacted) OLS treatment-effect estimators under completely randomized experiments (CRE) and standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.tendstoInProb_neymanEhwVar`, `ProbabilityTheory.tendstoInProb_neymanEhwStdError_sq`, `ProbabilityTheory.tendstoInProb_fisherEhwVar`, `ProbabilityTheory.tendstoInProb_fisherEhwStdError_sq`, `ProbabilityTheory.tendstoInProb_linEhwVar`, `ProbabilityTheory.tendstoInProb_linEhwStdError_sq`: Eicker–Huber–White HC0 variance and squared standard-error consistency `N * se_md^2 - v_md →ₚ S_{τ, md}^2` for Neyman, Fisher, and Lin.
- `ProbabilityTheory.exists_regressionAdjustmentEHW_witness`: unconditional non-vacuity witness on `Fin (4 * (k + 2))` with `J = Fin 2`, `0 < S_{τ, N}^2`, `0 ≤ S_{τ, L}^2`, and all three HC0 standard-error limits verified.

**Sources**: [Lin 2013](https://doi.org/10.1214/12-aoas583), *Agnostic notes on regression adjustments to experimental data: Reexamining Freedman’s critique*; [Freedman 2007](https://doi.org/10.1016/j.aam.2006.12.003), *On regression adjustments to experimental data*; [Li & Ding 2017](https://doi.org/10.1080/01621459.2017.1295865), *General Forms of Finite Population Central Limit Theorems with Applications to Causal Inference*


### Within-Arm Linear Residual and Leverage Weak Laws Under Complete Randomization

`PaperLib.Statistics.Causal.ResidualWeakLaws` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Causal/ResidualWeakLaws.lean) · 18 public theorems · 1 definitions · 1,103 lines

Within-arm linear regression residuals, quadratic variance expansion, exact identification with Neyman, Fisher (additive), and Lin (fully interacted) OLS residuals, Markov `O_P(1) * o_P(1)` product bounds, subset fourth-moment inequalities, and within-arm empirical residual second-moment and leverage-moment weak laws of large numbers (WLLN) under completely randomized experiments (CRE) and standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.armLinResidual`, `ProbabilityTheory.armLinResidual_def`, `ProbabilityTheory.armLinResidual_apply`, `ProbabilityTheory.subMean_sq_armLinResidual`, `ProbabilityTheory.neymanResidual_eq_armLinResidual_mem`, `ProbabilityTheory.neymanResidual_eq_armLinResidual_notMem`, `ProbabilityTheory.fisherResidual_eq_armLinResidual_mem`, `ProbabilityTheory.fisherResidual_eq_armLinResidual_notMem`, `ProbabilityTheory.linResidual_eq_armLinResidual_mem`, `ProbabilityTheory.linResidual_eq_armLinResidual_notMem`: within-arm linear regression residual, quadratic variance representation, and exact identification with Neyman, Fisher, and Lin OLS residuals on treated and control arms.
- `ProbabilityTheory.tendstoInProb_zero_of_abs_le_mul`, `ProbabilityTheory.subMean_centered_pow_four_le`, `ProbabilityTheory.finPopVar_le_of_fourth_moment_bdd`: `O_P(1) * o_P(1) = o_P(1)` Markov product lemma, centered fourth-moment subset bound, and second-moment bound from fourth moments.
- `ProbabilityTheory.tendstoInProb_subMean_sq_armLinResidual_treated`, `ProbabilityTheory.tendstoInProb_subMean_sq_armLinResidual_control`, `ProbabilityTheory.tendstoInProb_subMean_sq_armLinResidual_mul_dotProduct_sq_treated`, `ProbabilityTheory.tendstoInProb_subMean_sq_armLinResidual_mul_dotProduct_sq_control`, `ProbabilityTheory.tendstoInProb_subMean_sq_armLinResidual_mul_dotProduct_treated`, `ProbabilityTheory.tendstoInProb_subMean_sq_armLinResidual_mul_dotProduct_control`: within-arm empirical residual second-moment and leverage-moment WLLNs.

**Sources**: [Lin 2013](https://doi.org/10.1214/12-aoas583), *Agnostic notes on regression adjustments to experimental data: Reexamining Freedman’s critique*; [Li & Ding 2017](https://doi.org/10.1080/01621459.2017.1295865), *General Forms of Finite Population Central Limit Theorems with Applications to Causal Inference*


### Structural Causal Models, Interventions, and Counterfactual Exogeneity

`PaperLib.Statistics.Causal.StructuralCausalModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Causal/StructuralCausalModel.lean) · 20 public theorems · 9 definitions · 547 lines

This module formalizes Pearl's Structural Causal Models (SCMs) $\langle U, V, \mathcal{F}, P \rangle$ on finite endogenous vertex types `V : Type*` over arbitrary universe levels:

- `ProbabilityTheory.StructuralSCM`: acyclic causal digraph `graph : Digraph V`, acyclicity certificate `acyclic`, and structural mechanisms `mech` indexed by `graph.inNeighborSet`.
- `ProbabilityTheory.StructuralSCM.eval`: unique endogenous evaluation solved recursively along `graph.Adj`, with recursion equation `eval_eq`, source reduction `eval_source`, and ancestral locality `eval_eq_of_eqOn_ancestorSet`.
- `ProbabilityTheory.StructuralSCM.intervene`, `ProbabilityTheory.StructuralSCM.doVertex`, `ProbabilityTheory.StructuralSCM.potentialResponse`, and `ProbabilityTheory.StructuralSCM.doVertexResponse`: mutilated submodels $\mathcal{M}_S$ and $\mathcal{M}_{x := a}$ via `Digraph.deleteInEdges`, effectiveness, non-descendant invariance, Pearl's consistency axiom (`potentialResponse_eq_eval_of_eq`, `doVertexResponse_eq_eval_of_eq`), and connection to `ProbabilityTheory.realizedOutcome`.
- `ProbabilityTheory.StructuralSCM.indepFun_ancestral_potentialResponse` and `ProbabilityTheory.StructuralSCM.indepFun_source_doVertexResponse`: exogeneity of counterfactual responses with respect to ancestral sets and source interventions under mutual exogenous independence (`iIndepFun`).
- `ProbabilityTheory.StructuralSCM.exists_nontrivial_colliderSCM`: non-degenerate three-vertex collider SCM witness on `Digraph.colliderDigraphFinThree` with independent `Bool` noise.

**Main declarations**

- `ProbabilityTheory.StructuralSCM`, `ProbabilityTheory.StructuralSCM.eval`
- `ProbabilityTheory.StructuralSCM.intervene`, `ProbabilityTheory.StructuralSCM.doVertex`
- `ProbabilityTheory.StructuralSCM.potentialResponse`, `ProbabilityTheory.StructuralSCM.doVertexResponse`
- `ProbabilityTheory.StructuralSCM.potentialResponse_eq_eval_of_eq`, `ProbabilityTheory.StructuralSCM.eval_eq_realizedOutcome`
- `ProbabilityTheory.StructuralSCM.indepFun_ancestral_potentialResponse`, `ProbabilityTheory.StructuralSCM.indepFun_source_doVertexResponse`
- `ProbabilityTheory.StructuralSCM.exists_nontrivial_colliderSCM`

**Sources**: [Pearl 2009](https://doi.org/10.1017/cbo9780511803161), *Causality*; [Bongers, Forré, Peters & Mooij 2021](https://doi.org/10.1214/21-aos2064), *Foundations of structural causal models with cycles and latent variables*


### Nonparametric Structural Mechanisms, Interventions, and Fixing Kernels

`PaperLib.Statistics.Causal.StructuralMarkov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Causal/StructuralMarkov.lean) · 61 public theorems · 11 definitions · 1,235 lines

This module develops nonparametric structural equation models (functional causal mechanisms) on finite acyclic directed graphs (`Digraph V`), surgical causal interventions, the nonparametric structural Markov property, interactive sub-$\sigma$-algebra conditional independence, ancestral bipartition conditional independence, and the one-step interventional fixing kernel identity.

**Main declarations**

- `ProbabilityTheory.StructuralMechanism`, `ProbabilityTheory.StructuralMechanism.IsSolution`, `ProbabilityTheory.StructuralMechanism.eval`, `ProbabilityTheory.StructuralMechanism.measurable_eval`, `ProbabilityTheory.StructuralMechanism.eval_eq_of_isAncestralSet`: nonparametric structural mechanisms on `Digraph V`, uniqueness of solutions on finite acyclic digraphs, recursive evaluation, joint measurability, and ancestral locality.
- `ProbabilityTheory.singletonConfig`, `ProbabilityTheory.extendInsert`, `ProbabilityTheory.StructuralMechanism.intervene`, `ProbabilityTheory.StructuralMechanism.measurable_eval_intervene`, `ProbabilityTheory.StructuralMechanism.eval_intervene_insert_eq_of_notMem_descendantSet`, `ProbabilityTheory.StructuralMechanism.eval_intervene_insert_self`, `ProbabilityTheory.StructuralMechanism.eval_intervene_singleton_intervene`: surgical `do`-interventions on `D.deleteInEdges R`, joint measurability in `(z, e)`, non-descendant invariance, consistency on observed values, and sequential composition.
- `ProbabilityTheory.IsStructuralMarkov`, `ProbabilityTheory.IsStructuralMarkov.of_model`, `ProbabilityTheory.IsStructuralMarkov.of_type0_noise`, `ProbabilityTheory.IsStructuralMarkov.of_state_noise`, `ProbabilityTheory.IsStructuralMarkov.mono`, `ProbabilityTheory.IsStructuralMarkov.iIndepFun_bot`: nonparametric structural Markov property on finite DAGs, universe-polymorphic constructors, spanning-DAG monotonicity, and mutual independence on the empty digraph.
- `ProbabilityTheory.subsigmaCondIndep_bot_iff_indep`, `ProbabilityTheory.SubsigmaCondIndep.sup_self_left`, `ProbabilityTheory.SubsigmaCondIndep.sup_cond_of_le`, `ProbabilityTheory.subsigmaCondIndep_of_interactive_seq`, `ProbabilityTheory.StructuralMechanism.subsigmaCondIndep_ancestral_bipartition`: interactive sub-$\sigma$-algebra conditional independence and ancestral DAG bipartition conditional independence.
- `ProbabilityTheory.StructuralMechanism.fixingKernel`, `ProbabilityTheory.StructuralMechanism.indepFun_eval_nonDescendant_and_compl_noise`, `ProbabilityTheory.StructuralMechanism.map_eval_prod_compl_eq_compProd_fixingKernel`, `ProbabilityTheory.StructuralMechanism.ae_eq_map_intervene_singleton_of_indepFun`, `ProbabilityTheory.StructuralMechanism.ae_eq_map_intervene_singleton_of_indepFun_self`: interventional fixing Markov kernel, unconditional independence under root-non-descendant independence, composition-product joint law factorization, and almost-everywhere fixing invariance on standard Borel state spaces.
- `ProbabilityTheory.directedEdgeFinTwo`, `ProbabilityTheory.boolDiagMeasure`, `ProbabilityTheory.isStructuralMarkov_directedEdgeFinTwo_boolDiagMeasure`, `ProbabilityTheory.indepFun_of_isStructuralMarkov_bot_finTwo`, `ProbabilityTheory.not_isStructuralMarkov_bot_boolDiagMeasure`: concrete two-vertex positive and negative witnesses separating `0 → 1` from `⊥`.

**Sources**: [Pearl 2009](https://doi.org/10.1017/cbo9780511803161), *Causality*; [Lauritzen, Dawid, Larsen & Leimer 1990](https://doi.org/10.1002/net.3230200503), *Independence properties of directed markov fields*


### Multi-Stage Surrogate Value Functionals and DTR Fisher Consistency

`PaperLib.Statistics.Causal.SurrogateValue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Causal/SurrogateValue.lean) · 41 public theorems · 16 definitions · 930 lines

Flags: 1 formalization caveat

Reusable measure-theoretic framework for multi-stage surrogate value functionals, empirical IPW and surrogate estimators, relative-margin reductions, single-stage IPW surrogate risk identities, and Fisher consistency for Dynamic Treatment Regimes (DTRs), built on `PaperLib.Statistics.Causal.DynamicTreatmentRegime` and `PaperLib.Statistics.Classification.RelativeMargin`.

**Main definitions**

- `Statistics.Causal.MultiStageSurrogate`, `separableSurrogate`, `discontinuousMultiSurrogate`, `IsRelativeMarginMultiSurrogate`: multi-stage surrogate functions, separable products of stagewise surrogates, the discontinuous multi-stage indicator surrogate, and shift-invariant relative-margin multi-stage surrogates.
- `Statistics.Causal.DynamicTreatmentSpace.surrogateValueFun`, `optimalSurrogateValue`, `optimalSurrogateValueReal`, `relSurrogateValueFun`, `optimalRelSurrogateValue`: population IPW surrogate value functionals and their relative-margin reductions.
- `Statistics.Causal.DynamicTreatmentSpace.empiricalValueFun`, `empiricalScoreValueFun`, `empiricalSurrogateValueFun`, `empiricalRelSurrogateValueFun`: finite-sample empirical IPW and surrogate value estimators.
- `Statistics.Causal.DynamicTreatmentSpace.IsFisherConsistentAt`, `Statistics.Causal.IsDTRFisherConsistent`, `Statistics.Causal.IsSingleStageFisherConsistent`: sequential DTR Fisher consistency at a space, across a model class, and in the single-stage specialization.

**Sources**: [Murphy 2003](https://doi.org/10.1111/1467-9868.00389), *Optimal Dynamic Treatment Regimes*; [Tewari & Bartlett 2005](https://doi.org/10.1007/11503415_10), *On the Consistency of Multiclass Classification Methods*; [Bartlett, Jordan & McAuliffe 2006](https://doi.org/10.1198/016214505000000907), *Convexity, Classification, and Risk Bounds*


### Twin Concordance Measures and Propensity Variance Bounds

`PaperLib.Statistics.Causal.TwinConcordance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Causal/TwinConcordance.lean) · 30 public theorems · 8 definitions · 390 lines

Flags: 2 formalization caveats

This module defines classical twin-study concordance and prevalence statistics—including unaffected twin pair counts, probandwise concordance, pairwise concordance, homogeneous twin pair proportion, and twin trait prevalence—and proves the Allen–Harvald–Shields (1967) conversion identities relating probandwise and pairwise concordance rates.

**Public declarations** (extracted from source; the module docstring lists none)

`unaffectedTwinPairs`, `unaffectedTwinPairs_def`, `unaffectedTwinPairs_apply`, `probandwiseConcordance`, `probandwiseConcordance_def`, `probandwiseConcordance_apply`, `pairwiseConcordance`, `pairwiseConcordance_def`, `pairwiseConcordance_apply`, `homogeneousTwinProportion`, `homogeneousTwinProportion_def`, `homogeneousTwinProportion_apply`, `twinTraitPrevalence`, `twinTraitPrevalence_def`, `twinTraitPrevalence_apply`, `one_sub_pairwiseConcordance_div_one_add`, `one_sub_pairwiseConcordance_div_eq_one_sub_probandwiseConcordance`, `probandwiseConcordance_eq_of_pairwiseConcordance`, `pairwiseConcordance_eq_of_probandwiseConcordance`, `homogeneousTwinProportion_eq_one_sub_div`, `homogeneousTwinProportion_eq_one_sub_two_mul_twinTraitPrevalence`, `finitePopMean`, `finitePopMean_def`, `finitePopMean_apply`, `finitePopVariance`, `finitePopVariance_def`, `finitePopVariance_apply`, `finiteMeanHomozygosity`, `finiteMeanHomozygosity_def`, `finiteMeanHomozygosity_apply`, `finitePopVariance_eq_mean_sq_sub_sq`, `finiteMeanHomozygosity_eq_two_mul_variance_sub`, `finitePopVariance_le_of_homozygosity_le`, `finitePopVariance_le_of_twinCounts`, `finitePopMean_le_probandwiseConcordance`, `integral_homozygosity_eq_two_mul_variance_sub`, `integral_sq_sub_le_of_homozygosity_le`, `exists_twinConcordance_nontrivial`

**Sources**: [Hannah, Hopper & Mathews 1983](https://doi.org/10.1017/s0001566000006413), *Twin Concordance for a Binary Trait. I. Statistical Models Illustrated With Data on Drinking Status*


