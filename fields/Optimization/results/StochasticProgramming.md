# Stochastic Programming

Area `PaperLib.Optimization.StochasticProgramming` of DeepMind's PaperLib: 19 modules, 844 public theorems, 191 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 79 | Two-Stage Stochastic Programming: Recourse, EVPI, Expected Value Problem, and VSS |
| `BlockSeparableDP` | 31 | Block-Separable Multi-Stage Dynamic Programming and Two-Stage Reformulation |
| `BlockSeparableReformulation` | 18 | Equivalence of Multi-Stage Block-Separable DP and Two-Stage Reformulation |
| `ClusterRelaxation` | 73 | Scenario-Cluster Decomposition, Conditional Scenario Weights, and Two-Stage Bounds |
| `HubFlowCorrelation` | 15 | Price of Correlation Lower Bounds for Hub-Capacity Flow and Submodular Cost Minimization |
| `IndependentScenarioTree` | 25 | Finite Independent Scenario Trees and Block-Separable Recourse Matrices |
| `PartitionJensen` | 57 | Partition-Refined Jensen Bounds and Stochastic Recourse Approximation |
| `PartitionTree` | 34 | Partition Refinement Trees and Recursive Leaf-Sum Evaluation |
| `PriceOfCorrelation` | 76 | Stochastic Programming Expectations, Multilinear Extensions, and Price of Correlation |
| `Recourse` | 44 | Two-Stage Stochastic Linear Programming with Fixed Recourse |
| `ScenarioGrouping` | 92 | Scenario-Grouping Decomposition, Coarsening Monotonicity, and Block Partitions |
| `ScenarioReduction` | 73 | Discrete Optimal Transport, Scenario Reduction, and Greedy Forward Selection |
| `ScenarioReductionExt` | 45 | Finite Scenario Reduction and Fast Forward Selection |
| `SetCoverCorrelation` | 3 | Price of Correlation in Two-Stage Stochastic Set Cover |
| `SupportRefinement` | 49 | Product-Space Support Partition Trees and Scenario Cells |
| `SupportTreeBounds` | 25 | Partition-Tree Probabilities, Conditional Expectations, and Jensen Bounds |
| `TemporalAggregation` | 46 | Chronological Finite-Horizon Temporal Aggregation, Block Telescoping, and Cluster Jensen |
| `TreeEpigraph` | 26 | Dynamic Tree-Epigraph Recursion and Leaf-Refinement Preservation |
| `ValueOfInformation` | 33 | Non-Anticipativity and Value of Information in Stochastic Programming |

### Two-Stage Stochastic Programming: Recourse, EVPI, Expected Value Problem, and VSS

`PaperLib.Optimization.StochasticProgramming.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/StochasticProgramming/Basic.lean) · 79 public theorems · 16 definitions · 937 lines

Flags: 3 formalization caveats

Reusable infrastructure over `ℝ` for finite-scenario two-stage stochastic optimization:

1. **Probability weights on finite scenario spaces (`Optimization.IsProbWeights`)**: nonnegativity and unit-mass normalization, upper bound `w ω ≤ 1`, automatic scenario nonemptiness, uniform weights (`Optimization.uniformWeights`), and Dirac point-mass weights (`Optimization.diracWeights`).
2. **Expected recourse and two-stage objectives (`Optimization.recourseObjective`, `Optimization.twoStageObjective`)**: specialization of `PaperLib.Optimization.weightedRecourse` from `PaperLib.Optimization.Benders.Basic` with additivity, scaling, constant expectation, monotonicity, convexity preservation, and exact reduction of uniform-weight recourse to `TauCeti.finiteMean` from `TauCeti.Analysis.Convex.FiniteMean`.
3. **Recourse optimum, Wait-and-See, and EVPI (`Optimization.recourseOptVal`, `Optimization.waitAndSeeVal`, `Optimization.evpi`, `Optimization.waitAndSeeWithCostVal`)**: infimal recourse characterization, feasible-set antitonicity via `PaperLib.Optimization.csInf_le_csInf_of_relaxation`, lower-boundedness, the perfect-information lower bound `waitAndSeeVal ≤ recourseOptVal`, nonnegativity of the Expected Value of Perfect Information (`0 ≤ evpi`), and the deterministic first-stage cost variant.
4. **Scenario expectations, Mean Value Problem, EEV, VSS, and the Birge--Louveaux chain (`Optimization.scenarioExpectation`, `Optimization.mvpObjective`, `Optimization.IsMVPOptimal`, `Optimization.expectedValueProblemVal`, `Optimization.eevVal`, `Optimization.vss`, `Optimization.relVss`)**: finite Jensen's inequality via `ConvexOn.map_sum_le`, nonnegativity of the Value of the Stochastic Solution (`0 ≤ vss`) and its relative normalization (`0 ≤ relVss ≤ 1` via `Optimization.relativeOptimalityGap`), convexity of the Wait-and-See value function via `PaperLib.Optimization.convexOn_infimalValue`, the Birge--Louveaux inequality chain `expectedValueProblemVal ≤ waitAndSeeVal ≤ recourseOptVal ≤ eevVal`, and collapse to equality under additively separable linear scenario dependence.
5. **Nontrivial witnesses**: an explicit two-scenario uniform-weight witness on `Set.Icc (0 : ℝ) 10` satisfying the strict Birge--Louveaux chain `expectedValueProblemVal < waitAndSeeVal < recourseOptVal < eevVal` (`0 < evpi` and `0 < vss`), and an affine-in-`ξ` witness where all four quantities coincide (`vss = 0`).

**Main declarations**

- **Probability weights**: `IsProbWeights`, `isProbWeights_def`, `isProbWeights_iff`, `IsProbWeights.nonneg`, `IsProbWeights.sum_eq_one`, `IsProbWeights.le_one`, `IsProbWeights.nonempty`, `uniformWeights`, `uniformWeights_def`, `uniformWeights_apply`, `isProbWeights_uniformWeights`, `diracWeights`, `diracWeights_def`, `diracWeights_apply`, `diracWeights_self`, `diracWeights_of_ne`, `isProbWeights_dirac`.
- **Recourse & two-stage objectives**: `recourseObjective`, `recourseObjective_def`, `recourseObjective_apply`, `recourseObjective_add`, `recourseObjective_const_mul`, `recourseObjective_const`, `recourseObjective_mono`, `convexOn_recourseObjective`, `recourseObjective_uniformWeights_eq_finiteMean`, `recourseObjective_diracWeights`, `twoStageObjective`, `twoStageObjective_def`, `twoStageObjective_apply`, `twoStageObjective_eq_recourseObjective`, `convexOn_twoStageObjective`.
- **Recourse optimum, Wait-and-See & EVPI**: `recourseOptVal`, `recourseOptVal_def`, `recourseOptVal_apply`, `recourseOptVal_le`, `le_recourseOptVal`, `recourseOptVal_eq_of_isMinOn`, `recourseOptVal_antitone`, `waitAndSeeVal`, `waitAndSeeVal_def`, `waitAndSeeVal_apply`, `evpi`, `evpi_def`, `evpi_apply`, `bddBelow_recourseObjective`, `waitAndSeeVal_le_recourseOptVal`, `evpi_nonneg`, `waitAndSeeWithCostVal`, `waitAndSeeWithCostVal_def`, `waitAndSeeWithCostVal_apply`, `waitAndSeeWithCostVal_le_recourseOptVal`, `waitAndSeeWithCostVal_le_sInf_twoStageObjective`.
- **Scenario expectations, MVP, EEV, VSS & Birge--Louveaux**: `scenarioExpectation`, `scenarioExpectation_def`, `scenarioExpectation_apply`, `scenarioExpectation_uniformWeights_eq_finiteMean`, `scenarioExpectation_diracWeights`, `scenarioExpectation_const`, `scenarioExpectation_mem_convex`, `mvpObjective`, `mvpObjective_def`, `mvpObjective_apply`, `IsMVPOptimal`, `isMVPOptimal_def`, `isMVPOptimal_iff`, `IsMVPOptimal.mem`, `IsMVPOptimal.isMinOn`, `expectedValueProblemVal`, `expectedValueProblemVal_def`, `expectedValueProblemVal_apply`, `expectedValueProblemVal_eq_of_isMVPOptimal`, `eevVal`, `eevVal_def`, `eevVal_apply`, `vss`, `vss_def`, `vss_apply`, `relVss`, `relVss_def`, `relVss_apply`, `relVss_eq_relativeOptimalityGap`, `recourseOptVal_le_eevVal`, `vss_nonneg`, `relVss_nonneg`, `relVss_le_one`, `finite_jensen_scenarioExpectation`, `convexOn_waitAndSee_inf`, `expectedValueProblemVal_le_waitAndSeeVal_of_convexOn_inf`, `expectedValueProblemVal_le_waitAndSeeVal`, `birge_louveaux_chain`, `birge_louveaux_chain_of_convexOn_inf`, `birge_louveaux_eq_of_add_linear`.
- **Witnesses**: `exists_strict_birge_louveaux_chain`, `exists_zero_vss_affine_recourse`.

**Literature-linked results**

- *theorem, exact match* — Convexity preservation of expected recourse, Jensen lower bound by the mean-value problem, nonnegativity of EVPI and VSS, and Birge–Louveaux ordering WS &lt;= RP &lt;= EEV. (79 declarations; Walkup & Wets 1967; Birge 1982; Huang, Ziemba & Ben-Tal 1977)

**Sources**: [Birge & Louveaux 2011](https://doi.org/10.1007/978-1-4614-0237-4), *Introduction to Stochastic Programming*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Walkup & Wets 1967](https://doi.org/10.1137/0115113), *Stochastic Programs with Recourse*; [Birge 1982](https://doi.org/10.1007/bf01585113), *The value of the stochastic solution in stochastic linear programs with fixed recourse*; [Huang, Ziemba & Ben-Tal 1977](https://doi.org/10.1287/opre.25.2.315), *Bounds on the Expectation of a Convex Function of a Random Variable: With Applications to Stochastic Programming*


### Block-Separable Multi-Stage Dynamic Programming and Two-Stage Reformulation

`PaperLib.Optimization.StochasticProgramming.BlockSeparableDP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/StochasticProgramming/BlockSeparableDP.lean) · 31 public theorems · 14 definitions · 611 lines

Reusable, universe-polymorphic theory of multi-stage stochastic programs with block-separable recourse over finite independent scenario trees, extending `PaperLib.Optimization.StochasticProgramming.IndependentScenarioTree` in `namespace Optimization`.

**Main declarations**

- **Model & policies**: `BlockSeparableDP`, `AggPolicy`, `aggPolicyState`, `aggPolicyState_zero`, `aggPolicyState_succ`, `parentState`, `parentState_def`, `parentState_append`, `IsNonAdaptivePolicy`, `isNonAdaptivePolicy_def`, `isNonAdaptivePolicy_iff`.
- **Recourse & DP**: `BlockSeparableDP.detRecourse`, `BlockSeparableDP.detRecourse_def`, `BlockSeparableDP.detRecourse_apply`, `BlockSeparableDP.dpValueFrom`, `BlockSeparableDP.dpStageStep`, `BlockSeparableDP.dpStageStep_def`, `BlockSeparableDP.dpStageStep_apply`, `BlockSeparableDP.dpValueFrom_top`, `BlockSeparableDP.dpValueFrom_lt`, `BlockSeparableDP.multiStageOptVal`, `BlockSeparableDP.multiStageOptVal_def`, `BlockSeparableDP.multiStageOptVal_apply`.
- **Reachability & feasibility**: `BlockSeparableDP.IsReachableState`, `BlockSeparableDP.isReachableState_zero_iff`, `BlockSeparableDP.isReachableState_succ_iff`, `BlockSeparableDP.IsFeasibleAggPolicy`, `BlockSeparableDP.isFeasibleAggPolicy_def`, `BlockSeparableDP.isFeasibleAggPolicy_iff`, `BlockSeparableDP.isReachableState_of_isFeasibleAggPolicy`.
- **Two-stage reformulation & theorems**: `BlockSeparableDP.twoStageReformObj`, `BlockSeparableDP.twoStageReformObj_def`, `BlockSeparableDP.twoStageReformObj_apply`, `BlockSeparableDP.twoStageReformOptVal`, `BlockSeparableDP.twoStageReformOptVal_def`, `BlockSeparableDP.twoStageReformOptVal_apply`, `BlockSeparableDP.nonAdaptiveOptVal`, `BlockSeparableDP.nonAdaptiveOptVal_def`, `BlockSeparableDP.nonAdaptiveOptVal_apply`, `BlockSeparableDP.dpStageStep_eq_sInf_agg_add_detRecourse`, `BlockSeparableDP.dpStageStep_split_of_preRealization`, `BlockSeparableDP.twoStageReformObj_eq_children_sum`, `BlockSeparableDP.bddBelow_twoStageReformObj`, `BlockSeparableDP.twoStageReformOptVal_le_eval`, `BlockSeparableDP.twoStageReformOptVal_le_nonAdaptive`.

**Literature-linked results**

- *theorem, close match* — Stagewise dynamic-programming Bellman equations, reachable aggregate-state characterizations, and unfolding of extensive-form two-stage and non-adaptive policy objectives. (31 declarations; Louveaux 1980; Birge 1985)

**Sources**: [Birge & Louveaux 2011](https://doi.org/10.1007/978-1-4614-0237-4), *Introduction to Stochastic Programming*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Louveaux 1980](https://doi.org/10.1287/opre.28.4.889), *A Solution Method for Multistage Stochastic Programs with Recourse with Application to an Energy Investment Problem*; [Birge 1985](https://doi.org/10.1287/opre.33.5.989), *Decomposition and Partitioning Methods for Multistage Stochastic Linear Programs*


### Equivalence of Multi-Stage Block-Separable DP and Two-Stage Reformulation

`PaperLib.Optimization.StochasticProgramming.BlockSeparableReformulation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/StochasticProgramming/BlockSeparableReformulation.lean) · 18 public theorems · 14 definitions · 1,493 lines

Reusable, universe-polymorphic theory establishing the exact equivalence between backward multi-stage dynamic programming (`Optimization.BlockSeparableDP.multiStageOptVal`) and the extensive-form two-stage block-separable reformulation (`Optimization.BlockSeparableDP.twoStageReformOptVal`) over finite independent scenario trees, extending `PaperLib.Optimization.StochasticProgramming.BlockSeparableDP` in `namespace Optimization`.

**Public declarations** (extracted from source; the module docstring lists none)

`BlockSeparableDP.IsFeasibleAggPolicyFrom`, `BlockSeparableDP.isFeasibleAggPolicyFrom_top`, `BlockSeparableDP.isFeasibleAggPolicyFrom_top_iff`, `BlockSeparableDP.isFeasibleAggPolicyFrom_lt`, `BlockSeparableDP.subPolicyCost`, `BlockSeparableDP.subPolicyCost_top`, `BlockSeparableDP.subPolicyCost_lt`, `BlockSeparableDP.isFeasibleAggPolicy_iff_isFeasibleAggPolicyFrom_zero`, `BlockSeparableDP.isFeasibleAggPolicyFrom_zero_iff`, `BlockSeparableDP.subPolicyCost_zero`, `sum_mul_sInf_eq_sInf_sum`, `BlockSeparableDP.dpValueFrom_eq_sInf_subPolicyCost`, `BlockSeparableDP.multiStageOptVal_eq_twoStageReformOptVal`, `BlockSeparableDP.multiStageOptVal_le_nonAdaptive`, `BlockSeparableDP.dpValueFrom_split_of_preRealization`, `BlockSeparableDP.twoStageReformOptVal_eq_nonAdaptive_of_preRealization`, `BlockSeparableDP.multiStageOptVal_eq_nonAdaptive_of_preRealization`, `exists_twoStage_blockSeparableDP_witness`

**Literature-linked results**

- *theorem, exact match* — Finite-sum infimum interchange, backward induction equality between dpValueFrom and infimal suffix policy cost, exact equivalence multiStageOptVal = twoStageReformOptVal, and non-adaptive upper bounds. (18 declarations; Louveaux 1980; Birge 1985)

**Sources**: [Birge & Louveaux 2011](https://doi.org/10.1007/978-1-4614-0237-4), *Introduction to Stochastic Programming*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Louveaux 1980](https://doi.org/10.1287/opre.28.4.889), *A Solution Method for Multistage Stochastic Programs with Recourse with Application to an Energy Investment Problem*; [Birge 1985](https://doi.org/10.1287/opre.33.5.989), *Decomposition and Partitioning Methods for Multistage Stochastic Linear Programs*


### Scenario-Cluster Decomposition, Conditional Scenario Weights, and Two-Stage Bounds

`PaperLib.Optimization.StochasticProgramming.ClusterRelaxation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/StochasticProgramming/ClusterRelaxation.lean) · 73 public theorems · 11 definitions · 1,366 lines

Flags: 1 formalization caveat

Domain-agnostic optimization infrastructure for scenario-cluster decomposition of two-stage stochastic programs over `ℝ`, built on `Optimization.IsProbWeights` (`PaperLib.Optimization.StochasticProgramming.Basic`), `Optimization.IsScenarioPartition`, `Optimization.groupWeight`, `Optimization.blockCount`, and `Optimization.consecBlock` (`PaperLib.Optimization.StochasticProgramming.ScenarioGrouping`):

1. **Cluster disjoint covers and two-step clustering**: `IsScenarioDisjointCover` (allowing empty clusters, with bridges from `Optimization.IsScenarioPartition`), canonical fiber covers (`fiberClusters`), disjoint-cover bridges for `Optimization.singletonPartition` and `Optimization.trivialPartition` (`isScenarioDisjointCover_singletonPartition`, `isScenarioDisjointCover_trivialPartition`), refinement compatibility (`IsScenarioRefinement`, `isScenarioRefinement_singletonPartition`), bounded-cardinality block chunking via `Optimization.consecBlock`, and two-step invariant-plus-bounded-cardinality clustering.
2. **Cluster and conditional scenario weights**: `clusterWeight` (`clusterWeight_eq_groupWeight`) and `condScenarioWeight`, simplex conservation (`isProbWeights_clusterWeight`), strict positivity on positive-weight nonempty clusters, and the unconditional two-level expectation tower identity under nonnegative weights.
3. **Scenario-cluster nonanticipativity relaxation lower bounds**: global two-stage objective and feasibility (`twoStageRecourseObj`, `TwoStageFeasible`, `twoStageFeasibleSet`), cluster subproblem objective and feasibility (`clusterObj`, `ClusterFeasible`, `clusterFeasibleSet`), pointwise and infimal cluster lower bounds, subset-restricted nonnegative first-stage cost domination, partition-refinement monotonicity, Wait-and-See singleton refinement dominance, and best-of-two lower-bound gap tightening.
4. **Fixed-first-stage scenario separability and optimality gap**: scenario-by-scenario decoupling of second-stage recourse for fixed first-stage decisions, exact infimal recourse decomposition, feasible upper bounding, support-pruned first-stage cost equality, and $\varepsilon$-optimality certification bridged to `Optimization.relativeOptimalityGap`.
5. **Non-vacuity and sharpness witnesses**: positive/negative disjoint-cover and probability-weight witnesses, a two-scenario (`Bool`) binary witness with Wait-and-See bound `0 < 1 / 2` global optimum, and a two-scenario, two-item (`Fin 2`) negative-omitted-cost counterexample (`activeSet c = {c}`, `cost i θ = -θ i`) where `-1 = clusterLB > -2 = optVal`.

**Main declarations**

- **Disjoint covers & clustering**: `IsScenarioDisjointCover`, `IsScenarioPartition.isScenarioDisjointCover`, `fiberClusters`, `isScenarioDisjointCover_singletonPartition`, `isScenarioDisjointCover_trivialPartition`, `IsScenarioRefinement`, `isScenarioRefinement_singletonPartition`, `exists_bounded_card_chunk_partition`, `exists_twoStep_bounded_scenario_partition`.
- **Cluster & conditional weights**: `clusterWeight`, `clusterWeight_eq_groupWeight`, `condScenarioWeight`, `sum_clusterWeight_eq_one`, `isProbWeights_clusterWeight`, `sum_condScenarioWeight_eq_one`, `clusterWeight_mul_condScenarioWeight`, `sum_clusterWeight_mul_condScenarioWeight`.
- **Two-stage & cluster lower bounds**: `twoStageRecourseObj`, `TwoStageFeasible`, `twoStageFeasibleSet`, `ClusterFeasible`, `clusterFeasibleSet`, `clusterObj`, `scenarioCluster_weighted_lb_le_twoStageRecourseObj`, `scenarioCluster_sInf_lb_le_twoStageRecourse_sInf`, `sum_clusterWeight_mul_subsum_le`, `scenarioCluster_sInf_lb_le_twoStageRecourse_sInf_of_subsetCost`, `scenarioCluster_sInf_refinement_le`, `waitAndSee_sInf_le_scenarioCluster_sInf`, `bestOfTwo_lowerBound_le_twoStageRecourse_sInf`, `relativeOptimalityGap_bestOfTwo_le`.
- **Fixed-first-stage separability & gap**: `isMinOn_twoStageRecourseObj_fixed_of_forall_isMinOn`, `twoStageRecourseObj_fixed_lb_of_forall_lb`, `twoStageRecourse_sInf_fixed_eq`, `twoStageRecourse_sInf_le_of_feasible`, `twoStageRecourseObj_eq_of_sum_subset`, `relativeOptimalityGap_twoStage_le`, `eps_optimal_twoStage_of_cluster_lb`.
- **Witnesses**: `exists_nontrivial_isProbWeights_and_disjointCover`, `exists_binary_twoStage_waitAndSee_strict_gap`, `exists_negative_inactive_cost_clusterLB_gt_optVal`.

**Literature-linked results**

- *theorem, close match* — Equivalence of nonempty disjoint covers and partitions, two-step bounded-cardinality cluster construction, conditional weight normalization, cluster relaxation lower bounds between WS and RP, and refinement monotonicity. (73 declarations; Rockafellar & Wets 1991; Crainic, Hewitt & Rei 2013)

**Sources**: [Birge & Louveaux 2011](https://doi.org/10.1007/978-1-4614-0237-4), *Introduction to Stochastic Programming*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Rockafellar & Wets 1991](https://doi.org/10.1287/moor.16.1.119), *Scenarios and Policy Aggregation in Optimization Under Uncertainty*; [Crainic, Hewitt & Rei 2013](https://doi.org/10.1016/j.cor.2013.08.020), *Scenario grouping in a progressive hedging-based meta-heuristic for stochastic network design*


### Price of Correlation Lower Bounds for Hub-Capacity Flow and Submodular Cost Minimization

`PaperLib.Optimization.StochasticProgramming.HubFlowCorrelation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/StochasticProgramming/HubFlowCorrelation.lean) · 15 public theorems · 4 definitions · 555 lines

Canonical two-stage stochastic combinatorial optimization models over correlated Boolean demand distributions and lower bounds on their Price of Correlation (Agrawal, Ding, Saberi, and Ye, *Operations Research* 60(1):150–162, 2012, Examples 1 and 3):

- **Two-stage hub-capacity minimum cost flow**: `Optimization.twoStageMinCostFlowLoss` models first-stage hub capacity reservation `z : ℕ` at cost `c1 z` and second-stage overflow routing of unmet demand `|{i | y i = true}| - z` at cost `c2`, with exponential `(1 / 4) * 2 ^ d` Price of Correlation (`Optimization.exists_twoStageMinCostFlow_exp_gap`).
- **Two-stage stochastic monotone submodular cost minimization**: `Optimization.twoStageSubmodularMinLoss` compares set cost `c {i | y i = true}` (`z = true`) against fallback penalty `C` (`z = false`), achieving Price of Correlation `1 / C → e / (e - 1)` (`Optimization.exists_submodularMin_gap`, `Optimization.tendsto_submodularMin_gap`).

**Public declarations** (extracted from source; the module docstring lists none)

`twoStageMinCostFlowLoss`, `twoStageMinCostFlowLoss_def`, `twoStageMinCostFlowLoss_apply`, `twoStageMinCostFlowLoss_of_card_le`, `twoStageMinCostFlowLoss_self`, `twoStageMinCostFlowLoss_nonneg`, `stochasticLoss_twoStageMinCostFlowLoss_self`, `exists_twoStageMinCostFlow_exp_gap`, `twoStageSubmodularMinLoss`, `twoStageSubmodularMinLoss_def`, `twoStageSubmodularMinLoss_apply`, `twoStageSubmodularMinLoss_true`, `twoStageSubmodularMinLoss_false`, `stochasticLoss_twoStageSubmodularMinLoss_false`, `stochasticLoss_twoStageSubmodularMinLoss_true`, `tendsto_submodularMin_gap`, `exists_submodularMin_gap`

**Literature-linked results**

- *theorem, close match* — Exponential Omega(2^d) Price of Correlation lower bound for two-stage hub-capacity flow and asymptotic e / (e - 1) Price of Correlation limit for monotone submodular cost minimization. (15 declarations; Yan 2011; Nemhauser, Wolsey & Fisher 1978)

**Sources**: [Birge & Louveaux 2011](https://doi.org/10.1007/978-1-4614-0237-4), *Introduction to Stochastic Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Yan 2011](https://doi.org/10.1137/1.9781611973082.56), *Mechanism Design via Correlation Gap*; [Nemhauser, Wolsey & Fisher 1978](https://doi.org/10.1007/bf01588971), *An analysis of approximations for maximizing submodular set functions—I*


### Finite Independent Scenario Trees and Block-Separable Recourse Matrices

`PaperLib.Optimization.StochasticProgramming.IndependentScenarioTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/StochasticProgramming/IndependentScenarioTree.lean) · 25 public theorems · 7 definitions · 329 lines

Reusable, universe-polymorphic theory of finite independent scenario trees and block-separable recourse matrix systems, extending `PaperLib.Optimization.StochasticProgramming.Basic` in `namespace Optimization`.

**Main declarations**

- **Scenario trees**: `ScenarioNode`, `scenarioRoot`, `scenarioRoot_eq_of_zero`, `scenarioParent`, `scenarioParent_def`, `scenarioParent_apply`, `scenarioLast`, `scenarioLast_def`, `scenarioLast_apply`, `scenarioAppend`, `scenarioAppend_def`, `scenarioAppend_castSucc`, `scenarioAppend_last`, `scenarioParent_append`, `scenarioLast_append`, `scenarioAppend_parent_last`, `scenarioEquivSucc`, `scenarioEquivSucc_apply`, `scenarioEquivSucc_symm_apply`, `scenarioProb`, `scenarioProb_def`, `scenarioProb_apply`, `scenarioProb_nonneg`, `scenarioProb_zero`, `scenarioProb_append`, `sum_scenarioNode_succ`, `sum_scenarioProb_eq_one`, `isProbWeights_scenarioProb`.
- **Block-separable matrices**: `blockTriangular_mulVec_eq_iff`, `blockSeparable_mulVec_eq_iff`, `blockTriangular_mulVec_le_iff`, `blockSeparable_mulVec_le_iff`.

**Literature-linked results**

- *theorem, close match* — Unit-mass normalization and recursive child summation of product scenario probabilities, together with block-triangular and block-separable matrix-vector decoupling equivalences. (25 declarations; Louveaux 1980; Birge 1985)

**Sources**: [Birge & Louveaux 2011](https://doi.org/10.1007/978-1-4614-0237-4), *Introduction to Stochastic Programming*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Louveaux 1980](https://doi.org/10.1287/opre.28.4.889), *A Solution Method for Multistage Stochastic Programs with Recourse with Application to an Energy Investment Problem*; [Birge 1985](https://doi.org/10.1287/opre.33.5.989), *Decomposition and Partitioning Methods for Multistage Stochastic Linear Programs*


### Partition-Refined Jensen Bounds and Stochastic Recourse Approximation

`PaperLib.Optimization.StochasticProgramming.PartitionJensen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/StochasticProgramming/PartitionJensen.lean) · 57 public theorems · 9 definitions · 854 lines

Flags: 2 formalization caveats

Reusable infrastructure for finite-support stochastic optimization under successive partition refinement (Huang–Ziemba–Ben-Tal 1977; Cormican–Morton–Wood 1998):

1. **Finite-support distributions and cell expectations**: nonnegative probability weights summing to `1` on a finite support `Ξ : Finset E`, cell probabilities `cellProb`, conditional cell expectations `cellMean` and `cellExpect`, and the partition-aggregated recourse functional `partitionBound`.
2. **Law of total expectation and convex-combination barycenters**: cellwise decomposition of expectations over any `Finpartition Ξ`, refinement subcell partitioning, and membership of cell means in any convex superset `S ⊇ Ξ`.
3. **Huang–Ziemba–Ben-Tal partition-refined Jensen bounds**: monotonic tightening of `partitionBound` under `Finpartition` refinement (`Φ₁ ≤ Φ₂`) for both convex lower bounds and concave upper bounds, exactness on the discrete singleton partition `⊥ : Finpartition Ξ`, and recovery of the mean-value recourse value on `Finpartition.indiscrete`.
4. **Minimax order preservation, cellwise approximation errors, and binary cell splits**: monotonicity of `sSup` and `sInf`/`sSup` minimax values under pointwise dominance and inner-set enlargement, probability-weighted cellwise error `cellApproxError` bounding the global gap (both by the cell sum and by `|Φ|` times a uniform cell error bound), and binary predicate refinement `refineBinary` producing a strict `Finpartition` refinement of cardinality `|Φ| + 1`.
5. **Non-vacuity and sharpness witnesses**: concrete two-point witnesses on `{0, 2} ⊆ ℝ` verifying strict tightening under refinement and necessity of convexity/concavity.

**Main declarations**

- `Optimization.IsFiniteProbDist`, `Optimization.cellProb`, `Optimization.cellMean`, `Optimization.finiteExpect`, `Optimization.cellExpect`, `Optimization.partitionBound`, `Optimization.IsStrictRefinement`.
- `Optimization.sum_cellProb_eq_one`, `Optimization.finiteExpect_eq_sum_cellProb_mul_cellExpect`, `Optimization.sum_subcell_cellProb`, `Optimization.sum_subcell_cellProb_smul_cellMean`, `Optimization.cellMean_mem_of_convex`.
- `Optimization.partitionBound_le_finiteExpect`, `Optimization.partitionBound_antitone_of_convexOn`, `Optimization.finiteExpect_le_partitionBound_of_concaveOn`, `Optimization.partitionBound_mono_of_concaveOn`, `Optimization.partitionBound_bot_eq_finiteExpect`, `Optimization.partitionBound_indiscrete_eq`.
- `Optimization.sSup_le_sSup_of_forall_le`, `Optimization.sInf_sSup_le_sInf_sSup_of_forall_le`, `Optimization.sInf_sSup_mono_inner`.
- `Optimization.cellApproxError`, `Optimization.cellApproxError_nonneg`, `Optimization.finiteExpect_sub_partitionBound_le_sum_cellApproxError`, `Optimization.sum_cellApproxError_le_card_mul_max`, `Optimization.refineBinary`, `Optimization.refineBinary_le`, `Optimization.isStrictRefinement_refineBinary`, `Optimization.card_parts_refineBinary`.
- `Optimization.exists_nontrivial_partitionBound_strict_tightening`, `Optimization.exists_nontrivial_concave_partitionBound_strict_tightening`, `Optimization.exists_nonconvex_partitionBound_refinement_fails`.

**Literature-linked results**

- *theorem, exact match* — Law of total expectation over Finpartition cells, convex-hull membership of conditional barycenters, Huang–Ziemba–Ben-Tal convex lower and concave upper bounds, and monotone tightening under partition refinement. (57 declarations; Huang, Ziemba & Ben-Tal 1977; Frauendorfer 1996)

**Sources**: [Birge & Louveaux 2011](https://doi.org/10.1007/978-1-4614-0237-4), *Introduction to Stochastic Programming*; [Infanger 2010](https://doi.org/10.1007/978-1-4419-1642-6), *Stochastic Programming*; [Huang, Ziemba & Ben-Tal 1977](https://doi.org/10.1287/opre.25.2.315), *Bounds on the Expectation of a Convex Function of a Random Variable: With Applications to Stochastic Programming*; [Frauendorfer 1996](https://doi.org/10.1007/bf02592156), *Barycentric scenario trees in convex multistage stochastic programming*


### Partition Refinement Trees and Recursive Leaf-Sum Evaluation

`PaperLib.Optimization.StochasticProgramming.PartitionTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/StochasticProgramming/PartitionTree.lean) · 34 public theorems · 5 definitions · 619 lines

Flags: 1 formalization caveat

Reusable multi-way cell-tree infrastructure for dynamic partition refinement in stochastic optimization:

1. **Partition refinement trees (`PartTree`)**: inductive cell trees with `.leaf cell` and `.node cell children`, `rootCell`, `leavesList`, structural partition validity `IsPartitionTree` (nonempty leaves, nonempty child lists on internal nodes, pairwise disjoint child root cells whose union equals each parent cell), convenient binary constructor `PartTree.branch`, and conversion `toPartition : Finpartition T.rootCell`.
2. **Conditional parent-to-child edge probabilities and recursive epigraph evaluation**: `condEdgeProb p Δ Δ' = cellProb p Δ' / cellProb p Δ` (totalized to `0` when `cellProb p Δ = 0`), the exact cancellation identity `condEdgeProb_mul_parentProb` valid on zero-probability cells, recursive tree-epigraph evaluation `treeEpiEval`, leafwise monotonicity `treeEpiEval_mono`, and the exact root-to-leaf probability-weighted sum identities `cellProb_mul_treeEpiEval` and `treeEpiEval_eq_sum_leaves`.
3. **Concrete two-leaf and multi-way partition tree witnesses**: `exists_nontrivial_partTree_leaf_sum` on `{0, 2}` and `exists_multiway_partTree_leaf_sum` on a 3-way branch.

**Main declarations**

- `Optimization.PartTree`, `Optimization.PartTree.branch`, `Optimization.PartTree.rootCell`, `Optimization.PartTree.IsPartitionTree`, `Optimization.PartTree.leavesList`, `Optimization.PartTree.toPartition`.
- `Optimization.PartTree.condEdgeProb`, `Optimization.PartTree.condEdgeProb_mul_parentProb`, `Optimization.PartTree.treeEpiEval`, `Optimization.PartTree.treeEpiEval_mono`, `Optimization.PartTree.cellProb_mul_treeEpiEval`, `Optimization.PartTree.treeEpiEval_eq_sum_leaves`.
- `Optimization.exists_nontrivial_partTree_leaf_sum`, `Optimization.exists_multiway_partTree_leaf_sum`.

**Literature-linked results**

- *theorem, close match* — Pairwise leaf disjointness and root-cell covering of valid PartTree instances, zero-safe parent-child probability cancellation, leafwise monotonicity, and exact agreement of recursive tree evaluation with leaf sums. (34 declarations; Frauendorfer 1996; Huang, Ziemba & Ben-Tal 1977)

**Sources**: [Birge & Louveaux 2011](https://doi.org/10.1007/978-1-4614-0237-4), *Introduction to Stochastic Programming*; [Infanger 2010](https://doi.org/10.1007/978-1-4419-1642-6), *Stochastic Programming*; [Frauendorfer 1996](https://doi.org/10.1007/bf02592156), *Barycentric scenario trees in convex multistage stochastic programming*; [Huang, Ziemba & Ben-Tal 1977](https://doi.org/10.1287/opre.25.2.315), *Bounds on the Expectation of a Convex Function of a Random Variable: With Applications to Stochastic Programming*


### Stochastic Programming Expectations, Multilinear Extensions, and Price of Correlation

`PaperLib.Optimization.StochasticProgramming.PriceOfCorrelation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/StochasticProgramming/PriceOfCorrelation.lean) · 76 public theorems · 17 definitions · 620 lines

Flags: 1 formalization caveat

Discrete scalar and vector expectations over probability mass functions, Bochner-integral compatibility with `PMF.toMeasure`, stochastic and deterministic-proxy optimality predicates, independent marginal product distributions and product-Bernoulli laws, Boolean multilinear extensions, and the Price of Correlation comparing independent-marginal surrogates against true correlated stochastic optima (Agrawal, Ding, Saberi, and Ye, *Operations Research* 60(1):150–162, 2012).

**Main declarations**

- `Optimization.pmfExpect`, `Optimization.pmfVecExpect`, `Optimization.integrable_toMeasure_of_finite_support`, `Optimization.integral_toMeasure_eq_pmfVecExpect`, `Optimization.integral_toMeasure_eq_pmfExpect`: discrete `PMF` expectations and Bochner bridges.
- `Optimization.stochasticLoss`, `Optimization.measureStochasticLoss`, `Optimization.IsStochasticOpt`, `Optimization.IsMeasureStochasticOpt`, `Optimization.IsProxyOpt`: expected losses and stochastic/proxy optimality.
- `Optimization.indepProductPMF`, `Optimization.bernoulliPMF`, `Optimization.bernoulliProdPMF`, `Optimization.boolMarginal`, `Optimization.prodMarginalPMF`: independent marginal products.
- `Optimization.priceOfCorrelation`, `Optimization.one_le_priceOfCorrelation`, `Optimization.boolMultilinearExtension`, `Optimization.boolMultilinearExtension_eq_pmfExpect_bernoulliProdPMF`, `Optimization.boolMultilinearExtension_eq_pmfExpect_indepProductPMF`, `Optimization.exists_boolean_priceOfCorrelation_gt_one`: Price of Correlation and Boolean gap.

**Literature-linked results**

- *theorem, close match* — Agreement of PMF expectations with Bochner integrals, product-Bernoulli expectation coinciding with the Boolean multilinear extension, lower bound PoC >= 1 at stochastic optima, and proxy-optimality transfer. (76 declarations; Yan 2011; Nemhauser, Wolsey & Fisher 1978)

**Sources**: [Birge & Louveaux 2011](https://doi.org/10.1007/978-1-4614-0237-4), *Introduction to Stochastic Programming*; [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Yan 2011](https://doi.org/10.1137/1.9781611973082.56), *Mechanism Design via Correlation Gap*; [Nemhauser, Wolsey & Fisher 1978](https://doi.org/10.1007/bf01588971), *An analysis of approximations for maximizing submodular set functions—I*


### Two-Stage Stochastic Linear Programming with Fixed Recourse

`PaperLib.Optimization.StochasticProgramming.Recourse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/StochasticProgramming/Recourse.lean) · 44 public theorems · 9 definitions · 949 lines

Flags: 1 formalization caveat

This module develops the duality, convexity, finite-scenario expectation, Jensen lower-bound, and Birge–Louveaux value-of-information and value-of-the-stochastic-solution theory for two-stage stochastic linear programs with fixed recourse over `ℝ`:

1. **Fixed-recourse value function and relatively complete recourse**: the second-stage optimal value function `Optimization.recourseValue` minimizing `a ⬝ᵥ v` subject to `LinearProgramming.IsIneqPrimalFeasible W (r - T *ᵥ x) v`, together with `Optimization.HasRelativelyCompleteRecourse` on first-stage and right-hand-side sets `(X, R)`.
2. **Second-stage LP strong duality and attainment**: dual feasibility of `0` under nonnegative recourse costs (`Optimization.isIneqDualFeasible_zero_of_nonneg`), primal and dual attainment of `recourseValue`, the dual `sSup` representation (`Optimization.recourseValue_eq_sSup_dual`), primal upper and dual lower bounds, and nonnegativity (`Optimization.recourseValue_nonneg`).
3. **Right-hand-side monotonicity and joint convexity**: coordinatewise monotonicity in `r` (`Optimization.recourseValue_mono_rhs`), conic combination preservation of primal feasibility (`Optimization.isIneqPrimalFeasible_combo`), joint convexity of `(x, r) ↦ recourseValue W T a x r` (`Optimization.convexOn_recourseValue_prod`), and separate convexity in `x` and `r` (`Optimization.convexOn_recourseValue_fst`, `Optimization.convexOn_recourseValue_snd`).
4. **Finite-scenario expectations, Jensen's inequality, and Birge–Louveaux values**: expected right-hand side (`Optimization.expectedRhs`, bridged to `Optimization.scenarioExpectation`), expected recourse (`Optimization.expectedRecourse`, bridged to `Optimization.recourseObjective`), two-stage objective (`Optimization.twoStageObj`, bridged to `Optimization.twoStageObjective`), Jensen's inequality (`Optimization.recourseValue_expectedRhs_le`), the Birge–Louveaux quantities `Optimization.evpVal`, `Optimization.fixedRecourseWaitAndSeeVal`, `Optimization.recourseProblemVal`, and `Optimization.fixedRecourseEevVal` satisfying `EV ≤ WS ≤ RP ≤ EEV`, and a concrete two-scenario `Fin 2` witness where `EV < WS < RP < EEV` and strict Jensen hold simultaneously (`Optimization.exists_fin_two_strict_jensen_and_vss`).

**Main declarations**

- **Fixed-recourse definitions**: `Optimization.recourseValue`, `Optimization.recourseValue_def`, `Optimization.HasRelativelyCompleteRecourse`, `Optimization.hasRelativelyCompleteRecourse_def`, `Optimization.hasRelativelyCompleteRecourse_iff`, `Optimization.HasRelativelyCompleteRecourse.exists_isIneqPrimalFeasible`.
- **Recourse attainment & strong duality**: `Optimization.isIneqDualFeasible_zero_of_nonneg`, `Optimization.isIneqPrimalOptimal_dotProduct_eq_recourseValue`, `Optimization.exists_isIneqPrimalOptimal_recourseValue`, `Optimization.exists_isIneqDualOptimal_recourseValue`, `Optimization.recourseValue_eq_sSup_dual`, `Optimization.recourseValue_le_dotProduct`, `Optimization.dotProduct_le_recourseValue`, `Optimization.recourseValue_nonneg`.
- **Monotonicity & convexity**: `Optimization.isIneqPrimalFeasible_mono_rhs`, `Optimization.recourseValue_mono_rhs`, `Optimization.isIneqPrimalFeasible_combo`, `Optimization.convexOn_recourseValue_prod`, `Optimization.convexOn_recourseValue_fst`, `Optimization.convexOn_recourseValue_snd`.
- **Expectations, Jensen & Birge–Louveaux hierarchy**: `Optimization.expectedRhs`, `Optimization.expectedRhs_def`, `Optimization.expectedRhs_eq_scenarioExpectation`, `Optimization.expectedRhs_apply`, `Optimization.expectedRecourse`, `Optimization.expectedRecourse_def`, `Optimization.expectedRecourse_eq_recourseObjective`, `Optimization.convexOn_expectedRecourse`, `Optimization.twoStageObj`, `Optimization.twoStageObj_def`, `Optimization.twoStageObj_eq_twoStageObjective`, `Optimization.twoStageObj_eq_sum`, `Optimization.convexOn_twoStageObj`, `Optimization.isIneqPrimalFeasible_expectedRhs`, `Optimization.exists_isIneqPrimalFeasible_expectedRhs`, `Optimization.recourseValue_expectedRhs_le`, `Optimization.evpVal`, `Optimization.evpVal_def`, `Optimization.evpVal_eq_of_isMinOn`, `Optimization.fixedRecourseWaitAndSeeVal`, `Optimization.fixedRecourseWaitAndSeeVal_def`, `Optimization.fixedRecourseWaitAndSeeVal_eq_waitAndSeeWithCostVal`, `Optimization.recourseProblemVal`, `Optimization.recourseProblemVal_def`, `Optimization.recourseProblemVal_eq_of_isMinOn`, `Optimization.fixedRecourseEevVal`, `Optimization.fixedRecourseEevVal_def`, `Optimization.evpVal_le_fixedRecourseWaitAndSeeVal`, `Optimization.evpVal_le_recourseProblemVal`, `Optimization.fixedRecourseWaitAndSeeVal_le_recourseProblemVal`, `Optimization.recourseProblemVal_le_fixedRecourseEevVal`.
- **Non-vacuity & strict-gap witnesses**: `Optimization.exists_fin_two_strict_jensen_and_vss`, `Optimization.exists_not_hasRelativelyCompleteRecourse_fin1`.

**Literature-linked results**

- *theorem, exact match* — Second-stage LP strong duality and dual attainment, piecewise-linear convexity of recourseValue in first-stage decisions and right-hand sides, Jensen EVP lower bound, and WS &lt;= RP &lt;= EEV inequalities. (44 declarations; Walkup & Wets 1967; Birge 1982; Huang, Ziemba & Ben-Tal 1977)

**Sources**: [Birge & Louveaux 2011](https://doi.org/10.1007/978-1-4614-0237-4), *Introduction to Stochastic Programming*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Walkup & Wets 1967](https://doi.org/10.1137/0115113), *Stochastic Programs with Recourse*; [Birge 1982](https://doi.org/10.1007/bf01585113), *The value of the stochastic solution in stochastic linear programs with fixed recourse*; [Huang, Ziemba & Ben-Tal 1977](https://doi.org/10.1287/opre.25.2.315), *Bounds on the Expectation of a Convex Function of a Random Variable: With Applications to Stochastic Programming*


### Scenario-Grouping Decomposition, Coarsening Monotonicity, and Block Partitions

`PaperLib.Optimization.StochasticProgramming.ScenarioGrouping` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/StochasticProgramming/ScenarioGrouping.lean) · 92 public theorems · 13 definitions · 1,113 lines

Flags: 2 formalization caveats

Reusable optimization infrastructure over `ℝ` for Scenario-Grouping Based Decomposition (SGBD) of finite-scenario two-stage stochastic programs:

1. **Finite scenario partitions and refinement (`Optimization.IsScenarioPartition`, `Optimization.RefinesPartition`)**: nonempty pairwise-disjoint covering families, unique group membership, index-set nonemptiness and cardinality bounds, disjoint-union sum decompositions, canonical endpoints (`Optimization.singletonPartition`, `Optimization.trivialPartition`), refinement preorder (`RefinesPartition.refl`, `RefinesPartition.trans`), and the unique fiber surjection (`Optimization.IsScenarioPartition.exists_fiber_map`, `Optimization.IsScenarioPartition.refinementMap`) with fiber sum identities.
2. **Group subproblems, SGBD bounds, and coarsening monotonicity (`Optimization.groupWeight`, `Optimization.groupRecourseObjective`, `Optimization.groupSubproblemVal`, `Optimization.partitionLowerBound`, `Optimization.sgbdUpperBound`)**: universal product identity `P_g * R_g(x) = ∑ ω ∈ G_g, w ω * q ω x` for nonnegative weights, bridge from uniform weights to `ProbabilityTheory.saaSubsampleExpectation`, lower-boundedness, the SGBD sandwich `waitAndSeeVal ≤ partitionLowerBound ≤ recourseOptVal ≤ sgbdUpperBound`, endpoint exactness, coarsening monotonicity `partitionLowerBound_mono_refinement`, zero-gap exactness certificates, and first-stage cost corollaries.
3. **Incremental centroids and consecutive block partitions (`Optimization.incrementalCentroid`, `Optimization.blockCount`, `Optimization.consecBlock`)**: online centroid recurrence bridged to `TauCeti.finiteMean_snoc`, ceiling identity `blockCount_eq_natCeil`, block cardinalities and last-block divisibility, nested block counts `blockCount_blockCount`, and coarsening refinement.
4. **Strict separation witness (`Optimization.exists_sgbd_strict_coarsening_witness`)**: explicit four-scenario uniform-weight witness separating `waitAndSeeVal = 1 / 2 < partitionLowerBound fine = 1 < recourseOptVal = 3 / 2 = sgbdUpperBound`, with an alternative partition at `3 / 2`.

**Main declarations**

- **Partitions & refinement**: `IsScenarioPartition`, `isScenarioPartition_def`, `isScenarioPartition_iff`, `IsScenarioPartition.nonempty_group`, `IsScenarioPartition.disjoint`, `IsScenarioPartition.exists_mem`, `IsScenarioPartition.existsUnique_mem`, `IsScenarioPartition.nonempty_index`, `IsScenarioPartition.disjiUnion_eq_univ`, `IsScenarioPartition.biUnion_eq_univ`, `IsScenarioPartition.sum_eq_sum`, `IsScenarioPartition.sum_card_eq`, `IsScenarioPartition.card_le`, `IsScenarioPartition.comp_equiv`, `singletonPartition`, `singletonPartition_def`, `singletonPartition_apply`, `isScenarioPartition_singletonPartition`, `trivialPartition`, `trivialPartition_def`, `trivialPartition_apply`, `isScenarioPartition_trivialPartition`, `RefinesPartition`, `refinesPartition_def`, `refinesPartition_iff`, `RefinesPartition.refl`, `RefinesPartition.trans`, `refinesPartition_singletonPartition`, `refinesPartition_trivialPartition`, `IsScenarioPartition.exists_fiber_map`, `IsScenarioPartition.refinementMap`, `IsScenarioPartition.refinementMap_spec`, `IsScenarioPartition.refinementMap_eq`, `IsScenarioPartition.fiber_disjiUnion_eq`, `IsScenarioPartition.fiber_biUnion_eq`, `IsScenarioPartition.sum_fiber_eq`.
- **SGBD bounds & monotonicity**: `groupWeight`, `groupWeight_def`, `groupWeight_apply`, `groupWeight_nonneg`, `groupWeight_empty`, `groupWeight_singleton`, `sum_groupWeight_eq_one`, `IsScenarioPartition.groupWeight_eq_sum_fiber`, `groupRecourseObjective`, `groupRecourseObjective_def`, `groupRecourseObjective_apply`, `groupWeight_mul_groupRecourseObjective`, `groupRecourseObjective_uniformWeights_eq_saaSubsampleExpectation`, `sum_groupWeight_mul_groupRecourseObjective`, `IsScenarioPartition.groupWeight_mul_groupRecourseObjective_eq_sum_fiber`, `bddBelow_groupRecourseObjective`, `groupSubproblemVal`, `groupSubproblemVal_def`, `groupSubproblemVal_apply`, `groupSubproblemVal_le`, `le_groupSubproblemVal`, `groupSubproblemVal_eq_of_isMinOn`, `partitionLowerBound`, `partitionLowerBound_def`, `partitionLowerBound_apply`, `waitAndSeeVal_le_partitionLowerBound`, `partitionLowerBound_le_recourseOptVal`, `partitionLowerBound_trivialPartition_eq_recourseOptVal`, `partitionLowerBound_singletonPartition_eq_waitAndSeeVal`, `partitionLowerBound_mono_refinement`, `sgbdUpperBound`, `sgbdUpperBound_def`, `sgbdUpperBound_apply`, `sgbdUpperBound_le`, `sgbdUpperBound_eq_inf'`, `exists_sgbdUpperBound_eq`, `recourseOptVal_le_sgbdUpperBound`, `sgbd_sandwich`, `sgbdUpperBound_eq_recourseOptVal_of_isMinOn`, `sgbd_exact_of_eq`, `partitionLowerBound_withCost_le_sInf_twoStageObjective`, `sInf_twoStageObjective_le_sgbdUpperBound_withCost`, `sgbd_withCost_sandwich`.
- **Centroids & consecutive blocks**: `incrementalCentroid`, `incrementalCentroid_def`, `incrementalCentroid_apply`, `incrementalCentroid_zero`, `incrementalCentroid_eq_add_smul_sub`, `incrementalCentroid_eq_finiteMean_snoc`, `incrementalCentroid_rec_eq_finiteMean`, `blockCount`, `blockCount_def`, `blockCount_apply`, `blockCount_zero_left`, `blockCount_zero_right`, `blockCount_pos`, `blockCount_eq_natCeil`, `blockCount_blockCount`, `consecBlock`, `consecBlock_def`, `mem_consecBlock_iff`, `isScenarioPartition_consecBlock`, `card_consecBlock_eq`, `card_consecBlock_le`, `card_consecBlock_eq_of_lt`, `card_consecBlock_last`, `card_consecBlock_last_eq_iff_dvd`, `refinesPartition_consecBlock_mul`.
- **Witness**: `exists_sgbd_strict_coarsening_witness`.

**Literature-linked results**

- *theorem, close match* — Unique fiber map between refined scenario partitions, coarsening monotonicity of partitionLowerBound, sandwiching WS &lt;= partitionLowerBound &lt;= RP &lt;= sgbdUpperBound, and endpoint exactness on singleton and trivial partitions. (92 declarations; Crainic, Hewitt & Rei 2013; Rockafellar & Wets 1991; Huang, Ziemba & Ben-Tal 1977)

**Sources**: [Birge & Louveaux 2011](https://doi.org/10.1007/978-1-4614-0237-4), *Introduction to Stochastic Programming*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Crainic, Hewitt & Rei 2013](https://doi.org/10.1016/j.cor.2013.08.020), *Scenario grouping in a progressive hedging-based meta-heuristic for stochastic network design*; [Rockafellar & Wets 1991](https://doi.org/10.1287/moor.16.1.119), *Scenarios and Policy Aggregation in Optimization Under Uncertainty*; [Huang, Ziemba & Ben-Tal 1977](https://doi.org/10.1287/opre.25.2.315), *Bounds on the Expectation of a Convex Function of a Random Variable: With Applications to Stochastic Programming*


### Discrete Optimal Transport, Scenario Reduction, and Greedy Forward Selection

`PaperLib.Optimization.StochasticProgramming.ScenarioReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/StochasticProgramming/ScenarioReduction.lean) · 73 public theorems · 10 definitions · 1,247 lines

Flags: 3 formalization caveats

This module develops minimum-cost discrete optimal transport over finite scenario sets, the Dupačová–Gröwe-Kuska–Römisch probability redistribution theorem for optimal scenario reduction, and the greedy Forward Selection algorithm for scenario subset selection:

1. **Minimum-cost discrete optimal transport**: `Optimization.discreteTransportDist` defines the infimum transportation cost between marginal weight vectors `p : ι → ℝ` and `q : κ → ℝ` over `MeasureTheory.IsDiscreteCoupling p q`. Compactness of the coupling polytope yields attainment (`Optimization.exists_isDiscreteCoupling_discreteTransportDist_eq`), greatest-lower-bound characterization, nonnegativity, zero self-cost, a direct bridge to `TauCeti.TransportMatrix.cost` (`Optimization.discreteTransportDist_pmf_eq_sInf_cost`), and an exact quadratic 2-Wasserstein identity (`Optimization.discreteTransportDist_dist_sq_eq_wassersteinEDist_two_sq`).
2. **Nearest-scenario assignment and probability redistribution**: `Optimization.scenarioReductionDist`, `Optimization.IsNearestAssign`, the canonical `LinearOrder`-tie-broken selector `Optimization.nearestAssign`, Voronoi clusters `Optimization.nearestCluster`, and redistributed scenario weights `Optimization.redistributedWeights`.
3. **Optimal probability redistribution and Dirac singletons**: `Optimization.isWeightVec_redistributedWeights`, the universal lower bound `Optimization.scenarioReductionDist_le_discreteTransportDist` over all probability laws supported on a nonempty retained subset `J` (requiring neither symmetry nor the triangle inequality on the ground cost), exact attainment `Optimization.discreteTransportDist_redistributedWeights_eq`, single-scenario formulas `Optimization.redistributedWeights_singleton`, `Optimization.scenarioReductionDist_singleton`, and `Optimization.discreteTransportDist_single_eq_sum`, and bridges to `Optimization.diracWeights` (`Optimization.diracWeights_eq_single`, `Optimization.isWeightVec_diracWeights`, `Optimization.redistributedWeights_singleton_eq_diracWeights`, `Optimization.finiteProbMeasure_diracWeights`, `Optimization.discreteTransportDist_diracWeights_eq_sum`).
4. **Greedy Forward Selection**: single-step optimality predicate `Optimization.IsForwardSelectionStep`, remaining-set formula `Optimization.scenarioReductionDist_insert_eq_sum_erase`, canonical iterated subset and weight constructors `Optimization.forwardSelectionSet` and `Optimization.forwardSelectionWeights`, cardinality, step-optimality, monotone cost-decrease, and full-cardinality recovery theorems, global optimality at `m = 1`, and an explicit `Fin 3` suboptimality witness at `m = 2` (`Optimization.exists_fin_three_forwardSelection_two_suboptimal`).

**Main declarations**

- `Optimization.discreteTransportDist`, `Optimization.discreteTransportDist_def`, `Optimization.discreteTransportDist_le_of_isDiscreteCoupling`, `Optimization.exists_isDiscreteCoupling_discreteTransportDist_eq`, `Optimization.le_discreteTransportDist_iff`, `Optimization.discreteTransportDist_nonneg`, `Optimization.discreteTransportDist_self_eq_zero`, `Optimization.discreteTransportDist_symm`, `Optimization.discreteTransportDist_pmf_eq_sInf_cost`, `Optimization.discreteTransportDist_dist_sq_eq_wassersteinEDist_two_sq`.
- `Optimization.scenarioReductionDist`, `Optimization.scenarioReductionDist_def`, `Optimization.scenarioReductionDist_of_nonempty`, `Optimization.scenarioReductionDist_empty`, `Optimization.scenarioReductionDist_univ`.
- `Optimization.IsNearestAssign`, `Optimization.isNearestAssign_def`, `Optimization.isNearestAssign_iff`, `Optimization.nearestAssign`, `Optimization.nearestAssign_def`, `Optimization.nearestAssign_of_mem`, `Optimization.isNearestAssign_nearestAssign`, `Optimization.c_nearestAssign_eq_inf'`, `Optimization.nearestAssign_le_of_cost_eq_inf'`.
- `Optimization.nearestCluster`, `Optimization.nearestCluster_def`, `Optimization.mem_nearestCluster_iff`, `Optimization.disjoint_nearestCluster`, `Optimization.pairwiseDisjoint_nearestCluster`, `Optimization.biUnion_nearestCluster_eq_sdiff`, `Optimization.redistributedWeights`, `Optimization.redistributedWeights_def`, `Optimization.redistributedWeights_of_mem`, `Optimization.redistributedWeights_of_notMem`, `Optimization.redistributedWeights_univ`.
- `Optimization.isWeightVec_redistributedWeights`, `Optimization.scenarioReductionDist_le_discreteTransportDist`, `Optimization.discreteTransportDist_redistributedWeights_eq`, `Optimization.discreteTransportDist_redistributedWeights_le`, `Optimization.isNearestAssign_const_singleton`, `Optimization.redistributedWeights_singleton`, `Optimization.scenarioReductionDist_singleton`, `Optimization.scenarioReductionDist_singleton_eq_sum`, `Optimization.discreteTransportDist_single_eq_sum`, `Optimization.diracWeights_eq_single`, `Optimization.diracWeights_nonneg`, `Optimization.isWeightVec_diracWeights`, `Optimization.redistributedWeights_singleton_eq_diracWeights`, `Optimization.finiteProbMeasure_diracWeights`, `Optimization.discreteTransportDist_diracWeights_eq_sum`.
- `Optimization.IsForwardSelectionStep`, `Optimization.isForwardSelectionStep_def`, `Optimization.isForwardSelectionStep_iff`, `Optimization.scenarioReductionDist_insert_eq_sum_erase`, `Optimization.forwardSelectionNext`, `Optimization.forwardSelectionNext_def`, `Optimization.forwardSelectionSet`, `Optimization.forwardSelectionSet_zero`, `Optimization.forwardSelectionSet_succ_of_nonempty`, `Optimization.forwardSelectionSet_succ_of_not_nonempty`, `Optimization.forwardSelectionWeights`, `Optimization.forwardSelectionWeights_def`, `Optimization.forwardSelectionWeights_zero`, `Optimization.forwardSelectionWeights_of_nonempty`, `Optimization.card_forwardSelectionSet`, `Optimization.card_forwardSelectionSet_of_le`, `Optimization.forwardSelectionSet_nonempty`, `Optimization.isWeightVec_forwardSelectionWeights`, `Optimization.isForwardSelectionStep_of_lt_card`, `Optimization.scenarioReductionDist_insert_le`, `Optimization.scenarioReductionDist_forwardSelectionSet_succ_le`, `Optimization.forwardSelectionSet_card_univ`, `Optimization.forwardSelectionWeights_card_univ`, `Optimization.scenarioReductionDist_singleton_le_of_isForwardSelectionStep_empty`, `Optimization.sum_mul_cost_le_of_isForwardSelectionStep_empty`, `Optimization.discreteTransportDist_single_le_of_isForwardSelectionStep_empty`, `Optimization.scenarioReductionDist_forwardSelectionSet_one_le`, `Optimization.discreteTransportDist_forwardSelectionWeights_one_le`, `Optimization.exists_fin_three_forwardSelection_two_suboptimal`.

**Literature-linked results**

- *theorem, exact match* — Attainment of discrete optimal transport, squared 2-Wasserstein equivalence, exact optimality of nearest-neighbor mass redistribution for scenario reduction, and monotonicity of greedy Forward Selection. (73 declarations; Dupačová, Gröwe-Kuska & Römisch 2003; Heitsch & Römisch 2003)

**Sources**: [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Dupačová, Gröwe-Kuska & Römisch 2003](https://doi.org/10.1007/s10107-002-0331-0), *Scenario reduction in stochastic programming*; [Heitsch & Römisch 2003](https://doi.org/10.1023/a:1021805924152), *Scenario Reduction Algorithms in Stochastic Programming*


### Finite Scenario Reduction and Fast Forward Selection

`PaperLib.Optimization.StochasticProgramming.ScenarioReductionExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/StochasticProgramming/ScenarioReductionExt.lean) · 45 public theorems · 9 definitions · 798 lines

This module develops finite-support scenario reduction and the Fast Forward Selection (FFS) algorithm of Heitsch and Römisch (*Scenario Reduction Algorithms in Stochastic Programming*, Computational Optimization and Applications 24 (2003), 187–206) over arbitrary pseudometric spaces and genuine discrete probability measures (`MeasureTheory.IsWeightVec`, `MeasureTheory.finiteProbMeasure`, and `TauCeti.wassersteinEDist 1`):

1. **Nearest-selected distances and optimal weight redistribution**: `StochasticProgramming.nearestSelectedDist`, `StochasticProgramming.IsNearestSelected`, `StochasticProgramming.canonicalNearestSelected`, and `StochasticProgramming.redistributeWeights`, preserving the probability simplex (`StochasticProgramming.isWeightVec_redistributeWeights`) and recovering the Heitsch–Römisch mass-redistribution rule (`StochasticProgramming.redistributeWeights_eq_add_unselected`).
2. **Kantorovich reduction functional and exact Wasserstein-1 optimality**: `StochasticProgramming.kantorovichReductionCost`, the exact identity `W₁(μ, μ_Ω) = ENNReal.ofReal (kantorovichReductionCost ξ p Ω hΩ)` (`StochasticProgramming.wassersteinEDist_one_redistribute_eq`), optimality of nearest-neighbor redistribution over all probability distributions supported on `Ω` (`StochasticProgramming.wassersteinEDist_one_redistribute_le_of_supported`), and quantitative Lipschitz expectation stability (`StochasticProgramming.abs_expected_sub_redistribute_le`).
3. **Fast Forward Selection (FFS)**: iterative distance-matrix updates (`StochasticProgramming.ffsUpdatedDist`, `StochasticProgramming.ffsUpdatedDist_insert`), weighted selection scores (`StochasticProgramming.ffsWeightedDist`), exact equivalence with one-step Kantorovich reduction cost (`StochasticProgramming.ffsWeightedDist_eq_kantorovichReductionCost`), greedy selection (`StochasticProgramming.ffsStep`, `StochasticProgramming.ffsSelect`), cardinality, monotonicity, step optimality, cost antitonicity, and exact collapse to zero error at full support.
4. **Concrete witness**: an explicit 3-scenario witness on `ℝ` (`StochasticProgramming.ffsSelect_fin3_witness`) verifying `ffsSelect` at `K = 1, 2, 3`, redistributed weights, and exact Kantorovich costs.

**Main declarations**

- `StochasticProgramming.nearestSelectedDist`, `StochasticProgramming.IsNearestSelected`, `StochasticProgramming.canonicalNearestSelected`, `StochasticProgramming.isNearestSelected_canonicalNearestSelected`, `StochasticProgramming.canonicalNearestSelected_of_mem`.
- `StochasticProgramming.redistributeWeights`, `StochasticProgramming.isWeightVec_redistributeWeights`, `StochasticProgramming.redistributeWeights_eq_add_unselected`.
- `StochasticProgramming.kantorovichReductionCost`, `StochasticProgramming.kantorovichReductionCost_eq_sum_unselected`, `StochasticProgramming.kantorovichReductionCost_antitone`, `StochasticProgramming.wassersteinEDist_one_redistribute_le`, `StochasticProgramming.kantorovichReductionCost_le_wassersteinEDist_one`, `StochasticProgramming.wassersteinEDist_one_redistribute_eq`, `StochasticProgramming.wassersteinEDist_one_redistribute_le_of_supported`, `StochasticProgramming.abs_expected_sub_redistribute_le`.
- `StochasticProgramming.ffsUpdatedDist`, `StochasticProgramming.ffsUpdatedDist_insert`, `StochasticProgramming.ffsWeightedDist`, `StochasticProgramming.ffsWeightedDist_eq_kantorovichReductionCost`, `StochasticProgramming.ffsStep`, `StochasticProgramming.ffsSelect`, `StochasticProgramming.card_ffsSelect`, `StochasticProgramming.ffsSelect_mono`, `StochasticProgramming.ffsStep_isMin`, `StochasticProgramming.kantorovichReductionCost_ffsSelect_step_le`, `StochasticProgramming.kantorovichReductionCost_ffsSelect_antitone`, `StochasticProgramming.kantorovichReductionCost_ffsSelect_eq_zero_of_card_le`, `StochasticProgramming.ffsSelect_fin3_witness`.

**Literature-linked results**

- *theorem, exact match* — Exact equality between kantorovichReductionCost and 1-Wasserstein distance under optimal nearest-scenario mass redistribution, monotone cost reduction under subset growth, and recursive distance-matrix update correctness of FFS. (45 declarations; Heitsch & Römisch 2003; Dupačová, Gröwe-Kuska & Römisch 2003)

**Sources**: [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Birge & Louveaux 2011](https://doi.org/10.1007/978-1-4614-0237-4), *Introduction to Stochastic Programming*; [Heitsch & Römisch 2003](https://doi.org/10.1023/a:1021805924152), *Scenario Reduction Algorithms in Stochastic Programming*; [Dupačová, Gröwe-Kuska & Römisch 2003](https://doi.org/10.1007/s10107-002-0331-0), *Scenario reduction in stochastic programming*


### Price of Correlation in Two-Stage Stochastic Set Cover

`PaperLib.Optimization.StochasticProgramming.SetCoverCorrelation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/StochasticProgramming/SetCoverCorrelation.lean) · 3 public theorems · 3 definitions · 659 lines

Two-stage min-max stochastic set cover objective and its $\Omega(\sqrt{d} \log(\log d) / \log d)$ Price of Correlation lower bound on $d = k^2$ elements partitioned into $k$ disjoint blocks of size $k$ under uniform block-correlated demand versus its independent product-Bernoulli marginal surrogate (Agrawal, Ding, Saberi, and Ye, *Operations Research* 60(1):150–162, 2012, Example 2).

**Main declarations**

- `Optimization.twoStageSetCoverLoss`, `Optimization.twoStageSetCoverLoss_def`, `Optimization.twoStageSetCoverLoss_apply`: first-stage set-selection cost plus second-stage recourse proportional to the maximum uncovered realized block load.
- `Optimization.exists_twoStageSetCover_gap`: explicit $d = k^2$ disjoint-block set cover instance whose independent-marginal surrogate covers at most $\frac{3}{4} k$ blocks and incurs Price of Correlation at least $\frac{1}{16} \sqrt{d} \log(\log d) / \log d$ for every $k \ge 16$.

**Literature-linked results**

- *theorem, close match* — Explicit d = k^2 disjoint-block correlated demand construction establishing an Omega(sqrt(d) log(log d) / log d) Price of Correlation lower bound against the independent-marginal surrogate. (3 declarations; Yan 2011; Nemhauser, Wolsey & Fisher 1978)

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Birge & Louveaux 2011](https://doi.org/10.1007/978-1-4614-0237-4), *Introduction to Stochastic Programming*; [Yan 2011](https://doi.org/10.1137/1.9781611973082.56), *Mechanism Design via Correlation Gap*; [Nemhauser, Wolsey & Fisher 1978](https://doi.org/10.1007/bf01588971), *An analysis of approximations for maximizing submodular set functions—I*


### Product-Space Support Partition Trees and Scenario Cells

`PaperLib.Optimization.StochasticProgramming.SupportRefinement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/StochasticProgramming/SupportRefinement.lean) · 49 public theorems · 24 definitions · 885 lines

Reusable optimization infrastructure over `ℝ` for hierarchical product-grid partitions `Fin n → Fin (K + 1)` embedded in the convex hypercube `supportBox n K ⊆ Fin n → ℝ`:

1. **Product probability weights and marginal expectations (`Optimization.prodProbWeights`, `Optimization.prodExpectation`, `Optimization.supportBox`)**: product laws `ξ ↦ ∏ i : Fin n, p i (ξ i)`, probability-weight closure `isProbWeights_prodProbWeights`, marginal expectation identity `scenarioExpectation_prodProbWeights`, and hypercube convexity and membership `prodExpectation_mem_box`.
2. **Product-space partition trees and refinement (`Optimization.SupportPartitionTree`, `Optimization.SupportLeaf`, `Optimization.SupportNode`, `Optimization.leafCell`, `Optimization.fullTree`): inductive `(K + 1)`-ary coordinate-splitting trees with path distinctness `SupportPartitionTree.PathDistinctFrom` / `SupportPartitionTree.IsPathDistinct`, finite leaf and node indices with canonical embedding `SupportLeaf.toNode`, leaf splitting `refineLeaf`, structural refinement partial order `SupportPartitionTree.Refines`, product-cylinder leaf cells forming a scenario partition `isScenarioPartition_leafCell`, refinement fiber equivalence `refinesPartition_of_refines`, and full-tree bijection `fullTreeLeafEquiv`.
3. **Distinctness witnesses (`Optimization.exists_pathDistinct_and_repeated_supportPartitionTree`)**: positive and negative `n = 2, K = 1` witnesses distinguishing distinct-coordinate paths from repeated-coordinate paths.

**Main declarations**

- **Product laws & support box**: `supportBox`, `supportBox_def`, `mem_supportBox_iff`, `convex_supportBox`, `gridPoint_mem_supportBox`, `prodProbWeights`, `prodProbWeights_def`, `prodProbWeights_apply`, `prodProbWeights_nonneg`, `sum_prodProbWeights_eq_one`, `isProbWeights_prodProbWeights`, `prodExpectation`, `prodExpectation_def`, `prodExpectation_apply`, `scenarioExpectation_prodProbWeights`, `prodExpectation_mem_box`.
- **Partition trees, leaves, nodes & cells**: `SupportPartitionTree`, `SupportPartitionTree.PathDistinctFrom`, `SupportPartitionTree.IsPathDistinct`, `SupportPartitionTree.isPathDistinct_def`, `SupportPartitionTree.isPathDistinct_iff`, `SupportPartitionTree.pathDistinctFrom_leaf`, `SupportPartitionTree.pathDistinctFrom_branch`, `SupportPartitionTree.isPathDistinct_leaf`, `SupportPartitionTree.isPathDistinct_branch`, `SupportLeaf`, `SupportNode`, `supportLeafEquivOption`, `supportNodeEquivSum`, `SupportLeaf.toNode`, `SupportLeaf.toNode_here`, `SupportLeaf.toNode_child`, `SupportLeaf.toNode_injective`, `SupportPartitionTree.refineLeaf`, `SupportPartitionTree.refineLeaf_leaf`, `SupportPartitionTree.refineLeaf_branch`, `SupportLeaf.fixedCoords`, `SupportLeaf.fixedCoords_here`, `SupportLeaf.fixedCoords_child`, `SupportPartitionTree.isPathDistinct_refineLeaf`, `SupportPartitionTree.Refines`, `SupportPartitionTree.Refines.refl`, `SupportPartitionTree.Refines.trans`, `SupportPartitionTree.refines_refineLeaf`, `SupportPartitionTree.IsPathDistinct.of_refines`, `leafCell`, `leafCell_def`, `leafCell_leaf`, `leafCell_branch`, `isScenarioPartition_leafCell`, `refinesPartition_of_refines`, `rootTree`, `rootTree_def`, `rootTree_eq`, `fullTreeSuffix`, `fullTree`, `fullTree_def`, `isPathDistinct_fullTree`, `castLeaf`, `castLeaf_def`, `castLeaf_apply`, `castLeaf_symm_apply`, `fullTreeSuffixEquiv`, `fullTreeLeafEquiv`, `leafCell_fullTreeLeafEquiv`, `exists_pathDistinct_and_repeated_supportPartitionTree`.

**Literature-linked results**

- *theorem, close match* — Probability-simplex closure and marginal-expectation factorization of prodProbWeights, disjoint hypercube-cell partitioning by path-distinct support trees, leaf-refinement preservation, and full-grid bijection at fullTree. (51 declarations; Huang, Ziemba & Ben-Tal 1977; Frauendorfer 1996)

**Sources**: [Birge & Louveaux 2011](https://doi.org/10.1007/978-1-4614-0237-4), *Introduction to Stochastic Programming*; [Infanger 2010](https://doi.org/10.1007/978-1-4419-1642-6), *Stochastic Programming*; [Huang, Ziemba & Ben-Tal 1977](https://doi.org/10.1287/opre.25.2.315), *Bounds on the Expectation of a Convex Function of a Random Variable: With Applications to Stochastic Programming*; [Frauendorfer 1996](https://doi.org/10.1007/bf02592156), *Barycentric scenario trees in convex multistage stochastic programming*


### Partition-Tree Probabilities, Conditional Expectations, and Jensen Bounds

`PaperLib.Optimization.StochasticProgramming.SupportTreeBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/StochasticProgramming/SupportTreeBounds.lean) · 25 public theorems · 6 definitions · 697 lines

Reusable optimization infrastructure over `ℝ` for computing closed-form leaf probabilities, conditional expectations, and monotone Jensen lower and upper bounds across product-space partition trees `Optimization.SupportPartitionTree`:

1. **Leaf probabilities and conditional expectations (`Optimization.leafProb`, `Optimization.leafCondExp`)**: path product probabilities summing to `1`, exact agreement with leaf-cell probability sums `leafProb_eq_sum_leafCell`, membership in `supportBox n K`, and the product-moment identity `leafProb_smul_leafCondExp_eq_sum_cell`.
2. **Partition-tree bounds and monotone tightening (`Optimization.partitionTreeLowerBound`, `Optimization.partitionTreeUpperBound`)**: branching and endpoint identities (`partitionTreeLowerBound_root`, `partitionTreeLowerBound_fullTree`), Jensen lower bounds `partitionTreeLowerBound_le_expectation`, monotone tightening under refinement `partitionTreeLowerBound_mono_refines`, and dual concave upper bounds `expectation_le_partitionTreeUpperBound` and `partitionTreeUpperBound_antitone_refines`.
3. **Two-dimensional strict separation witness (`Optimization.exists_strict_supportPartitionTree_chain`)**: explicit `n = 2`, `K = 1` witness with uniform product marginals and convex `(z 0 - z 1) ^ 2` realizing strict tightening across root, single-coordinate split, and full trees.

**Main declarations**

- **Branch/leaf sums & path moments**: `sum_supportLeaf_leaf`, `sum_supportLeaf_branch`, `leafProb`, `leafProb_def`, `leafProb_leaf`, `leafProb_branch`, `leafProb_nonneg`, `sum_leafProb_eq_one`, `leafProb_eq_sum_leafCell`, `leafCondExp`, `leafCondExp_def`, `leafCondExp_leaf`, `leafCondExp_branch`, `leafCondExp_mem_box`, `leafProb_smul_leafCondExp_eq_sum_cell`.
- **Bounds & monotonicity**: `partitionTreeLowerBound`, `partitionTreeLowerBound_def`, `partitionTreeLowerBound_apply`, `partitionTreeUpperBound`, `partitionTreeUpperBound_def`, `partitionTreeUpperBound_apply`, `partitionTreeLowerBound_branch`, `partitionTreeLowerBound_root`, `partitionTreeLowerBound_fullTree`, `partitionTreeLowerBound_le_expectation`, `partitionTreeLowerBound_mono_refines`, `expectation_le_partitionTreeUpperBound`, `partitionTreeUpperBound_antitone_refines`.
- **Witness**: `exists_strict_supportPartitionTree_chain`.

**Literature-linked results**

- *theorem, close match* — Exact agreement of path product probabilities and conditional expectations with cellwise sums, Jensen lower and upper expectation bounds, endpoint exactness at rootTree and fullTree, and monotone refinement tightening. (25 declarations; Huang, Ziemba & Ben-Tal 1977; Frauendorfer 1996)

**Sources**: [Birge & Louveaux 2011](https://doi.org/10.1007/978-1-4614-0237-4), *Introduction to Stochastic Programming*; [Infanger 2010](https://doi.org/10.1007/978-1-4419-1642-6), *Stochastic Programming*; [Huang, Ziemba & Ben-Tal 1977](https://doi.org/10.1287/opre.25.2.315), *Bounds on the Expectation of a Convex Function of a Random Variable: With Applications to Stochastic Programming*; [Frauendorfer 1996](https://doi.org/10.1007/bf02592156), *Barycentric scenario trees in convex multistage stochastic programming*


### Chronological Finite-Horizon Temporal Aggregation, Block Telescoping, and Cluster Jensen

`PaperLib.Optimization.StochasticProgramming.TemporalAggregation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/StochasticProgramming/TemporalAggregation.lean) · 46 public theorems · 4 definitions · 666 lines

Reusable infrastructure for chronological clustering of `Fin K` into `R` blocks `C : Fin R → Finset (Fin K)`:

1. **Chronological partitions & endpoints**: `Optimization.IsChronologicalPartition`, `Optimization.HasSingletonEndpoints`, unique membership, sum identities, `R ≤ K`.
2. **Cluster extrema & intervals**: `Optimization.clusterMinIdx`, `Optimization.clusterMaxIdx`, `Optimization.mem_iff_clusterMinIdx_le_le_clusterMaxIdx`, `Optimization.cluster_card_eq`, boundary endpoints, adjacency `clusterMinIdx r = clusterMaxIdx (r - 1) + 1`, singleton endpoints.
3. **Block telescoping & ramping averages**: `Optimization.sum_cluster_diff_eq_clusterMaxIdx_sub`, `Optimization.sum_cluster_diff_one_eq_sub_zero`, `Optimization.cluster_avg_sub_prev_sum_le`, `Optimization.prev_cluster_avg_sub_sum_le`.
4. **Cluster-weighted Jensen**: `Optimization.cluster_card_mul_convexOn_le`, `Optimization.sum_cluster_card_mul_convexOn_le`, `Optimization.cluster_card_mul_sq_mean_sub_le`, `Optimization.sum_cluster_card_mul_sq_mean_sub_le`.
5. **Witnesses**: `Optimization.exists_chronologicalPartition_strict_jensen_witness` and `Optimization.exists_clusterMinIdx_telescoping_failure` on `({0}, {1, 2}, {3})`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsChronologicalPartition`, `IsChronologicalPartition.nonempty`, `IsChronologicalPartition.disjoint`, `IsChronologicalPartition.exists_mem`, `IsChronologicalPartition.existsUnique_mem`, `IsChronologicalPartition.eq_of_mem`, `IsChronologicalPartition.lt_of_lt`, `IsChronologicalPartition.le_of_mem_le`, `IsChronologicalPartition.card_pos`, `IsChronologicalPartition.disjiUnion_eq_univ`, `IsChronologicalPartition.sum_eq_univ`, `IsChronologicalPartition.sum_card_eq`, `IsChronologicalPartition.card_le`, `HasSingletonEndpoints`, `HasSingletonEndpoints.card_eq_one_zero`, `HasSingletonEndpoints.card_eq_one_last`, `clusterMinIdx`, `clusterMaxIdx`, `clusterMinIdx_mem`, `clusterMaxIdx_mem`, `clusterMinIdx_le_of_mem`, `le_clusterMaxIdx_of_mem`, `clusterMinIdx_le_clusterMaxIdx`, `mem_iff_clusterMinIdx_le_le_clusterMaxIdx`, `cluster_card_eq`, `clusterMinIdx_zero_eq_zero`, `clusterMaxIdx_last_eq_last`, `clusterMinIdx_eq_clusterMaxIdx_pred_add_one`, `cluster_pos_of_pos`, `clusterMinIdx_eq_clusterMaxIdx_of_card_one`, `eq_singleton_zero_of_singletonEndpoints`, `eq_singleton_last_of_singletonEndpoints`, `sum_cluster_diff_eq_clusterMaxIdx_sub`, `sum_cluster_diff_one_eq_sub_zero`, `cluster_avg_sub_prev_sum_le`, `prev_cluster_avg_sub_sum_le`, `cluster_card_mul_convexOn_le`, `sum_cluster_card_mul_convexOn_le`, `cluster_card_mul_sq_mean_sub_le`, `sum_cluster_card_mul_sq_mean_sub_le` …

**Literature-linked results**

- *theorem, close match* — Contiguous discrete-interval characterization of chronological clusters, exact first-difference block telescoping, discrete ramping average bounds, and cluster-cardinality-weighted convex Jensen inequalities. (46 declarations; Zipkin 1980; Rogers, Plante, Wong & Evans 1991; Kotzur, Markewitz, Robinius & Stolten 2017)

**Sources**: [Taylor 2015](https://doi.org/10.1017/cbo9781139924672), *Convex Optimization of Power Systems*; [Dantzig 1963](https://doi.org/10.1515/9781400884179), *Linear Programming and Extensions*; [Zipkin 1980](https://doi.org/10.1287/opre.28.2.403), *Bounds on the Effect of Aggregating Variables in Linear Programs*; [Rogers, Plante, Wong & Evans 1991](https://doi.org/10.1287/opre.39.4.553), *Aggregation and Disaggregation Techniques and Methodology in Optimization*; [Kotzur, Markewitz, Robinius & Stolten 2017](https://doi.org/10.1016/j.renene.2017.10.017), *Impact of different time series aggregation methods on optimal energy system design*


### Dynamic Tree-Epigraph Recursion and Leaf-Refinement Preservation

`PaperLib.Optimization.StochasticProgramming.TreeEpigraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/StochasticProgramming/TreeEpigraph.lean) · 26 public theorems · 7 definitions · 780 lines

Reusable optimization infrastructure over `ℝ` for recursive node-wise epigraph formulations on product-space partition trees `Optimization.SupportPartitionTree`:

1. **Dynamic tree-epigraph feasibility and canonical attainment (`Optimization.SupportNode.rootNode`, `Optimization.IsTreeEpigraphFeasible`, `Optimization.canonicalTreeEpigraph`)**: recursive internal-node expectation inequalities and leaf lower-bound constraints, root lower bound `sum_leafProb_mul_le_root`, and exact bottom-up attainment `canonicalTreeEpigraph_root_eq`.
2. **Dynamic leaf-splitting preservation (`Optimization.liftRefineNode`, `Optimization.refinedChildLeaf`, `Optimization.refineLeaf_epigraph_equiv`)**: lifting nodes into a refined tree, child leaf probability and conditional expectation identities (`leafProb_refinedChildLeaf`, `leafCondExp_refinedChildLeaf`, `leafCondExp_of_notMem_fixedCoords`, `sum_smul_leafCondExp_refinedChildLeaf`), unsplit-leaf embedding `unsplitLeaf`, exact leaf-sum splitting under `refineLeaf` (`sum_supportLeaf_refineLeaf`), one-step leaf Jensen bounds, and preservation of the epigraph feasible set and optimal root value when retaining historical leaf constraints under `T.refineLeaf l i`.
3. **Tree-epigraph witness (`Optimization.exists_strict_treeEpigraph_refinement_witness`)**: explicit `n = 2`, `K = 1` witness verifying retained root constraints and canonical attainment at `1 / 4` after splitting coordinate `0`.

**Main declarations**

- **Tree-epigraph recursion**: `SupportNode.rootNode`, `SupportNode.rootNode_leaf`, `SupportNode.rootNode_branch`, `IsTreeEpigraphFeasible`, `isTreeEpigraphFeasible_def`, `isTreeEpigraphFeasible_leaf_iff`, `isTreeEpigraphFeasible_branch_iff`, `sum_leafProb_mul_le_root`, `canonicalTreeEpigraph`, `canonicalTreeEpigraph_def`, `canonicalTreeEpigraph_leaf`, `canonicalTreeEpigraph_branch_root`, `canonicalTreeEpigraph_branch_child`, `canonicalTreeEpigraph_root_eq`, `isTreeEpigraphFeasible_canonicalTreeEpigraph`.
- **Leaf refinement & constraint preservation**: `liftRefineNode`, `refinedChildLeaf`, `unsplitLeaf`, `liftRefineNode_rootNode`, `leafProb_refinedChildLeaf`, `leafCondExp_refinedChildLeaf`, `leafProb_unsplitLeaf`, `leafCondExp_unsplitLeaf`, `leafCondExp_of_notMem_fixedCoords`, `sum_smul_leafCondExp_refinedChildLeaf`, `le_sum_mul_refinedChildLeaf_of_convexOn`, `sum_mul_refinedChildLeaf_le_of_concaveOn`, `sum_supportLeaf_refineLeaf`, `refineLeaf_epigraph_equiv`, `exists_strict_treeEpigraph_refinement_witness`.

**Literature-linked results**

- *theorem, close match* — Root lower-bound validity and exact bottom-up attainment for recursive tree-epigraph constraints, conditional-expectation splitting identities, and retention of historical leaf cuts under convex refinement. (26 declarations; Frauendorfer 1996; Huang, Ziemba & Ben-Tal 1977)

**Sources**: [Birge & Louveaux 2011](https://doi.org/10.1007/978-1-4614-0237-4), *Introduction to Stochastic Programming*; [Infanger 2010](https://doi.org/10.1007/978-1-4419-1642-6), *Stochastic Programming*; [Frauendorfer 1996](https://doi.org/10.1007/bf02592156), *Barycentric scenario trees in convex multistage stochastic programming*; [Huang, Ziemba & Ben-Tal 1977](https://doi.org/10.1287/opre.25.2.315), *Bounds on the Expectation of a Convex Function of a Random Variable: With Applications to Stochastic Programming*


### Non-Anticipativity and Value of Information in Stochastic Programming

`PaperLib.Optimization.StochasticProgramming.ValueOfInformation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/StochasticProgramming/ValueOfInformation.lean) · 33 public theorems · 9 definitions · 484 lines

This module develops the finite-scenario theory of non-anticipativity constraints and value of information in maximization-form stochastic programming (Birge–Louveaux, *Introduction to Stochastic Programming*, Chapter 4):

1. **History equivalence classes and weighted non-anticipativity**: `StochasticProgramming.historyClass`, `StochasticProgramming.IsNonAnticipative`, and the Rockafellar–Wets weighted-average formulation `StochasticProgramming.SatisfiesWeightedNonAnticipativity`, together with their exact equivalence under nonzero class probabilities (`StochasticProgramming.satisfiesWeightedNonAnticipativity_iff_isNonAnticipative`, `StochasticProgramming.satisfiesWeightedNonAnticipativity_iff_isNonAnticipative_of_pos`) and a zero-weight sharpness counterexample (`StochasticProgramming.exists_satisfiesWeightedNonAnticipativity_not_isNonAnticipative`).
2. **Wait-and-See (WS), Recourse Problem (RP), EVPI, and VSS**: `StochasticProgramming.expectedObj`, `StochasticProgramming.scenarioFeasible`, `StochasticProgramming.wsValue`, `StochasticProgramming.rpValue`, `StochasticProgramming.evpi`, and `StochasticProgramming.vss`.
3. **Birge–Louveaux inequality chain and monotonicity**: exact identification of `wsValue` as the non-anticipativity-free supremum (`StochasticProgramming.wsValue_eq_sSup_scenarioFeasible`), nonnegativity of EVPI and VSS (`StochasticProgramming.evpi_nonneg`, `StochasticProgramming.vss_nonneg`), the chain `EEV ≤ RP ≤ WS` (`StochasticProgramming.expectedObj_le_rpValue_le_wsValue`), monotonicity under feasible-set enlargement (`StochasticProgramming.rpValue_mono_feasible`, `StochasticProgramming.wsValue_mono_feasible`), and collapse of EVPI when non-anticipativity is absent (`StochasticProgramming.evpi_eq_zero_of_univ`).
4. **Strict separation witness**: a concrete two-scenario newsvendor instance on `Fin 2` (`StochasticProgramming.evpi_vss_strict_witness`) proving `EEV = 1 / 2 < RP = 1 < WS = 2`, hence `VSS = 1 / 2 > 0` and `EVPI = 1 > 0`.

**Main declarations**

- `StochasticProgramming.historyClass`, `StochasticProgramming.historyClass_def`, `StochasticProgramming.mem_historyClass`, `StochasticProgramming.historyClass_eq_of_rel`, `StochasticProgramming.IsNonAnticipative`, `StochasticProgramming.SatisfiesWeightedNonAnticipativity`, `StochasticProgramming.IsNonAnticipative.satisfiesWeightedNonAnticipativity`, `StochasticProgramming.satisfiesWeightedNonAnticipativity_iff_isNonAnticipative`, `StochasticProgramming.satisfiesWeightedNonAnticipativity_iff_isNonAnticipative_of_pos`, `StochasticProgramming.exists_satisfiesWeightedNonAnticipativity_not_isNonAnticipative`.
- `StochasticProgramming.expectedObj`, `StochasticProgramming.scenarioFeasible`, `StochasticProgramming.wsValue`, `StochasticProgramming.rpValue`, `StochasticProgramming.evpi`, `StochasticProgramming.vss`, `StochasticProgramming.bddAbove_expectedObj_scenarioFeasible`, `StochasticProgramming.bddAbove_expectedObj_image`, `StochasticProgramming.wsValue_eq_sSup_scenarioFeasible`, `StochasticProgramming.rpValue_le_wsValue`, `StochasticProgramming.evpi_nonneg`, `StochasticProgramming.expectedObj_le_rpValue`, `StochasticProgramming.vss_nonneg`, `StochasticProgramming.expectedObj_le_rpValue_le_wsValue`, `StochasticProgramming.evpi_add_vss_eq`, `StochasticProgramming.rpValue_mono_feasible`, `StochasticProgramming.wsValue_mono_feasible`, `StochasticProgramming.evpi_eq_zero_of_univ`, `StochasticProgramming.evpi_vss_strict_witness`.

**Literature-linked results**

- *theorem, exact match* — Equivalence of pairwise and weighted-average non-anticipativity on positive-probability history classes, zero-weight counterexample, and nonnegativity of EVPI and VSS. (33 declarations; Rockafellar & Wets 1991; Birge 1982; Walkup & Wets 1967)

**Sources**: [Birge & Louveaux 2011](https://doi.org/10.1007/978-1-4614-0237-4), *Introduction to Stochastic Programming*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Rockafellar & Wets 1991](https://doi.org/10.1287/moor.16.1.119), *Scenarios and Policy Aggregation in Optimization Under Uncertainty*; [Birge 1982](https://doi.org/10.1007/bf01585113), *The value of the stochastic solution in stochastic linear programs with fixed recourse*; [Walkup & Wets 1967](https://doi.org/10.1137/0115113), *Stochastic Programs with Recourse*


