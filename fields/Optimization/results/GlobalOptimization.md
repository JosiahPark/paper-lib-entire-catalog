# Global Optimization

Area `PaperLib.Optimization.GlobalOptimization` of DeepMind's PaperLib: 17 modules, 1,104 public theorems, 210 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Biogeography/Basic` | 102 | Biogeography-Based Optimization |
| `ConvexEnvelopeBnB/McCormickBnb` | 111 | McCormick Envelopes, Hausdorff Relaxation Gaps, and Spatial Branch-and-Bound |
| `GeneticAlgorithm/Basic` | 130 | Canonical Genetic Algorithms and Violation-Count Penalization |
| `IntegralGlobal/FalkOptimality` | 24 | Falk's Integral Global Optimality Theorem |
| `IntegralGlobal/LevelSetMoments` | 50 | Level-Set Mean, Variance, and Modified Variance Optimality |
| `IntegralGlobal/LevelSetRecursion` | 22 | Hong–Zheng Level-Set Mean Recursion |
| `IntegralGlobal/RobustSet` | 42 | Zheng's Robust Sets, Upper-Robust Functions, and Measure Positivity |
| `Lipschitz/PotentiallyOptimal` | 58 | Potentially Optimal Partitions in Lipschitz Global Optimization |
| `Lipschitz/SublevelVolume` | 10 | Sublevel-Set Homothetic Inclusion and Volume Bounds in Lipschitz Optimization |
| `ParticleSwarm` | 104 | Projected Particle Swarm Optimization |
| `Separability/Basic` | 76 | Coordinate Splicing and Objective Separability |
| `Separability/DifferentialGrouping` | 56 | Differential Grouping, Recursive Mixing, and Logarithmic Grouping |
| `SpatialBranchAndBound/Convergence` | 36 | Spatial Branch-and-Bound Convergence and Adaptive Node Tolerances |
| `SpatialBranchAndBound/Envelope` | 95 | Sign-Aware Bounds, Tangent--Secant Envelopes, and Breakpoint Partitions |
| `SpatialBranchAndBound/Hyperrectangle` | 92 | Axis-Aligned Hyperrectangles, Weighted Diagonal $L^2$ Extrema, and Longest-Edge Bisection |
| `SpatialBranchAndBound/PiecewiseEnvelope` | 26 | Piecewise-Linear Envelopes and Big-$M$ Disjunctive Segment Activation |
| `ZebraOptimization/Basic` | 70 | Zebra Optimization Algorithm and Block Coordinate Ascent |

### Biogeography-Based Optimization

`PaperLib.Optimization.GlobalOptimization.Biogeography.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GlobalOptimization/Biogeography/Basic.lean) · 102 public theorems · 21 definitions · 958 lines

Domain-agnostic theory of Biogeography-Based Optimization (BBO; D. Simon, *IEEE Transactions on Evolutionary Computation*, 12(6):702–713, 2008) over finite island populations `Fin N → H` and product Suitability Index Variable (SIV) spaces `S → α`:

1. **Emigration and immigration rate schedules**: unit-interval rate schedules `PaperLib.Optimization.Biogeography.IsRateSchedule`, complementary immigration rates `PaperLib.Optimization.Biogeography.immigrationRate`, order-duality laws, and the canonical linear suitability schedule `PaperLib.Optimization.Biogeography.linearEmigrationRate`.
2. **Cost-ranked sorting, best habitat, and sharp elitism**: deterministic stable cost-ranking permutations `PaperLib.Optimization.Biogeography.rankPerm`, sorted populations `PaperLib.Optimization.Biogeography.sortedPop`, empirical minimum cost `PaperLib.Optimization.Biogeography.popMinCost`, canonical best habitat `PaperLib.Optimization.Biogeography.bestHabitat`, elitist replacement `PaperLib.Optimization.Biogeography.replaceWorstWithElites`, the sharp minimum-cost formula `min (popMinCost cost x) (popMinCost cost z)` under `1 ≤ E` and `E < N`, and boundary counterexamples at `E = 0` and `E = N`.
3. **Feature-space migration and elitist BBO trajectories**: SIV-level migration `PaperLib.Optimization.Biogeography.migrateHabitat`, generational elitist transitions `PaperLib.Optimization.Biogeography.bboGenStep`, multi-generation trajectories `PaperLib.Optimization.Biogeography.bboTrajectory`, product-space migration-plus-mutation operators `PaperLib.Optimization.Biogeography.productBboEvolve`, antitone minimum-cost descent, invariant and box-feasibility persistence, homogeneous consensus fixed points, and an explicit two-generation strict-descent witness on `N = 3` habitats in `Fin 2 → ℝ` illustrating both pure-migration recombination and mutation-driven escape from coordinate consensus.

**Main declarations**

- `PaperLib.Optimization.Biogeography.immigrationRate`, `PaperLib.Optimization.Biogeography.IsRateSchedule`, `PaperLib.Optimization.Biogeography.isRateSchedule_immigrationRate_iff`, `PaperLib.Optimization.Biogeography.emigration_add_immigration`, `PaperLib.Optimization.Biogeography.immigrationRate_mono_of_antitone`, `PaperLib.Optimization.Biogeography.immigrationRate_strictMono_of_strictAnti`, `PaperLib.Optimization.Biogeography.linearEmigrationRate`, `PaperLib.Optimization.Biogeography.isRateSchedule_linearEmigrationRate`, `PaperLib.Optimization.Biogeography.strictAnti_linearEmigrationRate`, `PaperLib.Optimization.Biogeography.immigrationRate_linearEmigrationRate`.
- `PaperLib.Optimization.Biogeography.rankPerm`, `PaperLib.Optimization.Biogeography.monotone_cost_rankPerm`, `PaperLib.Optimization.Biogeography.sortedPop`, `PaperLib.Optimization.Biogeography.monotone_cost_sortedPop`, `PaperLib.Optimization.Biogeography.sortedPop_mem_range`, `PaperLib.Optimization.Biogeography.popMinCost`, `PaperLib.Optimization.Biogeography.popMinCost_sortedPop`, `PaperLib.Optimization.Biogeography.cost_sortedPop_zero_eq_popMinCost`, `PaperLib.Optimization.Biogeography.bestHabitat`, `PaperLib.Optimization.Biogeography.cost_bestHabitat_eq_popMinCost`, `PaperLib.Optimization.Biogeography.replaceWorstWithElites`, `PaperLib.Optimization.Biogeography.replaceWorstWithElites_preserves`, `PaperLib.Optimization.Biogeography.popMinCost_replaceWorstWithElites_le_left`, `PaperLib.Optimization.Biogeography.popMinCost_replaceWorstWithElites_le_right`, `PaperLib.Optimization.Biogeography.popMinCost_replaceWorstWithElites_eq_min`, `PaperLib.Optimization.Biogeography.exists_popMinCost_lt_replaceWorstWithElites_zero`, `PaperLib.Optimization.Biogeography.exists_popMinCost_lt_replaceWorstWithElites_self`.
- `PaperLib.Optimization.Biogeography.migrateHabitat`, `PaperLib.Optimization.Biogeography.migrateHabitat_const`, `PaperLib.Optimization.Biogeography.migrateHabitat_mem_feature_set`, `PaperLib.Optimization.Biogeography.bboGenStep`, `PaperLib.Optimization.Biogeography.bboTrajectory`, `PaperLib.Optimization.Biogeography.popMinCost_bboGenStep_le`, `PaperLib.Optimization.Biogeography.popMinCost_bboGenStep_eq_min`, `PaperLib.Optimization.Biogeography.antitone_popMinCost_bboTrajectory`, `PaperLib.Optimization.Biogeography.bboTrajectory_preserves`, `PaperLib.Optimization.Biogeography.bboGenStep_const_of_evolve_const`, `PaperLib.Optimization.Biogeography.productBboEvolve`, `PaperLib.Optimization.Biogeography.one_le_traceCost_migrateHabitat_step1`, `PaperLib.Optimization.Biogeography.tracePopMinCost_strict_descent`.

**Sources**: [Ergezer, Simon & Du 2009](https://doi.org/10.1109/icsmc.2009.5346043), *Oppositional biogeography-based optimization*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*


### McCormick Envelopes, Hausdorff Relaxation Gaps, and Spatial Branch-and-Bound

`PaperLib.Optimization.GlobalOptimization.ConvexEnvelopeBnB.McCormickBnb` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GlobalOptimization/ConvexEnvelopeBnB/McCormickBnb.lean) · 111 public theorems · 33 definitions · 1,448 lines

Exact McCormick convex/concave envelope characterizations (`Al-Khayyal–Falk`) for bounded bilinear products, quadratic `1/4` relaxation gaps and Hausdorff distance bounds between `mccormickPolyhedron` and `bilinearGraphOnBox`, Horst–Tuy abstract spatial branch-and-bound convergence on compact sets in metric spaces, and concrete 2D longest-edge bisection with McCormick bounds and explicit non-vacuity/sharpness witnesses under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`mccormickUnder`, `mccormickOver`, `mccormickUnder_eq_optimization`, `mccormickOver_eq_optimization`, `mccormickUnder_def`, `mccormickOver_def`, `mccormickUnder_le_mul`, `mul_le_mccormickOver`, `mccormickUnder_le_mccormickOver`, `convexOn_mccormickUnder_box`, `concaveOn_mccormickOver_box`, `mccormick_isExactConvexEnvelope_box`, `mccormick_isExactConcaveEnvelope_box`, `mccormickUnder_eq_sSup_convexMinorant`, `mccormickOver_eq_sInf_concaveMajorant`, `sSup_mul_sub_mccormickUnder_box`, `sSup_mccormickOver_sub_mul_box`, `sSup_mccormickOver_sub_mccormickUnder_box`, `hausdorffDist_mccormickPolyhedron_bilinearGraphOnBox_le`, `mccormick_midpoint_vertical_dist_eq`, `isClosed_bilinearGraphOnBox`, `isBounded_mccormickPolyhedron`, `isBounded_bilinearGraphOnBox`, `hausdorffEDist_mccormickPolyhedron_bilinearGraphOnBox_ne_top`, `hausdorffDist_mccormickPolyhedron_bilinearGraphOnBox_pos`, `SpatialBnBRun`, `IsBranchBoundRun`, `IsExhaustiveSubdivision`, `isExhaustiveSubdivision_def`, `IsConsistentBounding`, `isConsistentBounding_def`, `HasUniformLowerBoundGap`, `hasUniformLowerBoundGap_def`, `IsSampledIncumbent`, `isSampledIncumbent_def`, `IsBestBoundSelection`, `isBestBoundSelection_def`, `IsBoundImprovingSelection`, `isBoundImprovingSelection_def`, `IsNestedMonotoneLB` …

**Sources**: [Horst & Tuy 1992](https://openalex.org/W1499399028), *Global Optimization: Deterministic Approaches*; [Tawarmalani & Sahinidis 2002](https://doi.org/10.1007/978-1-4757-3532-1), *Convexification and Global Optimization in Continuous and Mixed-Integer Nonlinear Programming*; [McCormick 1976](https://doi.org/10.1007/bf01580665), *Computability of global solutions to factorable nonconvex programs: Part I — Convex underestimating problems*; [Al-Khayyal & Falk 1983](https://doi.org/10.1287/moor.8.2.273), *Jointly Constrained Biconvex Programming*; [Smith & Pantelides 1999](https://doi.org/10.1016/s0098-1354(98)00286-5), *A symbolic reformulation/spatial branch-and-bound algorithm for the global optimisation of nonconvex MINLPs*


### Canonical Genetic Algorithms and Violation-Count Penalization

`PaperLib.Optimization.GlobalOptimization.GeneticAlgorithm.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GlobalOptimization/GeneticAlgorithm/Basic.lean) · 130 public theorems · 25 definitions · 1,162 lines

Domain-agnostic evolutionary operators, elitist generational dynamics, and parameter-free constraint-violation count penalization on canonical `Mathlib` carriers:

1. **Tournament selection**: `PaperLib.GeneticAlgorithm.tournamentWinnerIdx`, `PaperLib.GeneticAlgorithm.bestPopIdx`, `PaperLib.GeneticAlgorithm.tournamentSelect`, and `PaperLib.GeneticAlgorithm.bestPopVal` over `[LinearOrder ι]`.
2. **Crossover and swap mutation**: `PaperLib.GeneticAlgorithm.crossoverLeft`, `PaperLib.GeneticAlgorithm.swapMutate`, `PaperLib.GeneticAlgorithm.crossoverRight`, and `PaperLib.GeneticAlgorithm.swapMutateEquiv` on `Fin L → α`.
3. **Elitist dynamics**: `PaperLib.GeneticAlgorithm.IsElitistTransition`, `PaperLib.GeneticAlgorithm.elitistSurvivor`, and `PaperLib.GeneticAlgorithm.gaTrajectory`, with antitone descent, sublevel persistence, and consensus.
4. **Violation-count penalization**: `PaperLib.GeneticAlgorithm.IsConstraintFeasible`, `PaperLib.GeneticAlgorithm.violationCount`, and `PaperLib.GeneticAlgorithm.penalizedFitness`, with feasibility persistence and `PaperLib.GeneticAlgorithm.isMinOn_penalizedFitness_iff`.
5. **Witnesses**: sharpness on `Fin 2 → Bool` and two-generation active GA trace on `Fin 4 → Bool`.

**Main declarations**

- `PaperLib.GeneticAlgorithm.tournamentWinnerIdx`, `PaperLib.GeneticAlgorithm.tournamentSelect`, `PaperLib.GeneticAlgorithm.bestPopIdx`, `PaperLib.GeneticAlgorithm.bestPopVal`, `PaperLib.GeneticAlgorithm.fit_tournamentSelect_eq_inf'`, `PaperLib.GeneticAlgorithm.fit_tournamentSelect_le`, `PaperLib.GeneticAlgorithm.fit_tournamentSelect_mono_bracket`, `PaperLib.GeneticAlgorithm.tournamentWinnerIdx_comp_strictMono`, `PaperLib.GeneticAlgorithm.tournamentSelect_comp_strictMono`, `PaperLib.GeneticAlgorithm.crossoverLeft`, `PaperLib.GeneticAlgorithm.crossoverRight`, `PaperLib.GeneticAlgorithm.crossoverRight_eq_crossoverLeft_swap`, `PaperLib.GeneticAlgorithm.crossoverLeft_crossoverLeft_crossoverRight`, `PaperLib.GeneticAlgorithm.sum_crossoverLeft_add_sum_crossoverRight`, `PaperLib.GeneticAlgorithm.card_true_crossoverLeft_add_crossoverRight`, `PaperLib.GeneticAlgorithm.swapMutate`, `PaperLib.GeneticAlgorithm.swapMutateEquiv`, `PaperLib.GeneticAlgorithm.swapMutate_swapMutate`, `PaperLib.GeneticAlgorithm.sum_swapMutate`, `PaperLib.GeneticAlgorithm.card_true_swapMutate`.
- `PaperLib.GeneticAlgorithm.IsElitistTransition`, `PaperLib.GeneticAlgorithm.elitistSurvivor`, `PaperLib.GeneticAlgorithm.gaTrajectory`, `PaperLib.GeneticAlgorithm.bestPopVal_elitistSurvivor_eq_min`, `PaperLib.GeneticAlgorithm.bestPopVal_elitistSurvivor_le_left`, `PaperLib.GeneticAlgorithm.bestPopVal_elitistSurvivor_le_offspring`, `PaperLib.GeneticAlgorithm.antitone_bestPopVal_gaTrajectory`, `PaperLib.GeneticAlgorithm.bestPopVal_gaTrajectory_lt_of_lt`, `PaperLib.GeneticAlgorithm.gaTrajectory_eq_initPop_of_consensus`, `PaperLib.GeneticAlgorithm.IsConstraintFeasible`, `PaperLib.GeneticAlgorithm.violationCount`, `PaperLib.GeneticAlgorithm.penalizedFitness`, `PaperLib.GeneticAlgorithm.violationCount_eq_zero_iff`, `PaperLib.GeneticAlgorithm.one_le_violationCount_iff`, `PaperLib.GeneticAlgorithm.violationCount_le_card`, `PaperLib.GeneticAlgorithm.penalizedFitness_of_isConstraintFeasible`, `PaperLib.GeneticAlgorithm.add_one_le_penalizedFitness_of_not_isConstraintFeasible`, `PaperLib.GeneticAlgorithm.penalizedFitness_lt_of_feasible_of_infeasible`, `PaperLib.GeneticAlgorithm.penalizedFitness_le_of_feasible_of_infeasible`, `PaperLib.GeneticAlgorithm.isConstraintFeasible_bestPopIdx_gaTrajectory`, `PaperLib.GeneticAlgorithm.f_bestPopIdx_gaTrajectory_antitone_from`, `PaperLib.GeneticAlgorithm.isMinOn_penalizedFitness_iff`, `PaperLib.GeneticAlgorithm.penalizedFitness_sharpFeas_eq_sharpInfeas`, `PaperLib.GeneticAlgorithm.isConstraintFeasible_traceOffspring_zero`, `PaperLib.GeneticAlgorithm.bestPopVal_tracePop_strict_descent`, `PaperLib.GeneticAlgorithm.isMinOn_traceObj_tracePop_two`.

**Sources**: [Storn & Price 1997](https://doi.org/10.1023/a:1008202821328), *Differential Evolution – A Simple and Efficient Heuristic for Global Optimization over Continuous Spaces*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Miettinen 1998](https://doi.org/10.1007/978-1-4615-5563-6), *Nonlinear Multiobjective Optimization*


### Falk's Integral Global Optimality Theorem

`PaperLib.Optimization.GlobalOptimization.IntegralGlobal.FalkOptimality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GlobalOptimization/IntegralGlobal/FalkOptimality.lean) · 24 public theorems · 1 definitions · 771 lines

This module develops Falk's $L^t$-type integral global optimality characterization on topological measure spaces equipped with open-positive measures (`MeasureTheory.Measure.IsOpenPosMeasure`) and robust feasible domains (`PaperLib.Optimization.IntegralGlobal.IsRobustSet`), building on `PaperLib.Optimization.GlobalOptimization.IntegralGlobal.RobustSet`:

1. **Falk's $L^t$-type optimality integral (`PaperLib.Optimization.IntegralGlobal.falkIntegral`)**: the extended nonnegative integral $\int_S \max(0, -f(x))^t \, d\mu(x)$, together with its definitional API, simplification for nonpositive and negative functions, and bridge to the Bochner real-valued integral $\int_S (-f(x))^t \, d\mu(x)$.
2. **Falk's integral global optimality theorem**: on a finite-measure domain, global minimization at $\bar{x} \in S$ with $f(\bar{x}) = -1$ forces convergence of both the Lebesgue and Bochner Falk integrals as $t \to +\infty$ to $\mu(\{x \in S \mid f(x) = -1\}) < \infty$; conversely, on a robust set with an open-positive measure, failure of global minimality for a continuous function forces divergence of the Lebesgue Falk integral to $+\infty$ (and of the Bochner integral to $+\infty$ when $S$ is compact in a Hausdorff space with $\mu$ finite on compacts), yielding full if-and-only-if characterizations.
3. **Shifted-ratio reformulation**: for any continuous function bounded strictly above by $M$ on a compact robust set $S$ and any candidate $\bar{x} \in S$, three-way `List.TFAE` equivalence of global minimality of $f$ at $\bar{x}$, global minimality of the normalized ratio $x \mapsto -((f(x) - M) / (f(\bar{x}) - M))$, and finite convergence of the shifted-ratio Lebesgue and Bochner Falk integrals.
4. **Sharpness counterexample**: a non-robust compact counterexample $S = [0, 1] \cup \{2\} \subseteq \mathbb{R}$ with nonempty interior where Falk's integral converges to $0$ at a non-minimizer $\bar{x} = 0$.

**Main declarations**

- `PaperLib.Optimization.IntegralGlobal.falkIntegral`, `PaperLib.Optimization.IntegralGlobal.falkIntegral_def`, `PaperLib.Optimization.IntegralGlobal.falkIntegral_apply`, `PaperLib.Optimization.IntegralGlobal.falkIntegral_eq_lintegral_of_nonpos`, `PaperLib.Optimization.IntegralGlobal.falkIntegral_eq_lintegral_of_neg`, `PaperLib.Optimization.IntegralGlobal.falkIntegral_eq_ofReal_integral`, `PaperLib.Optimization.IntegralGlobal.integral_falk_eq_toReal`.
- `PaperLib.Optimization.IntegralGlobal.tendsto_falkIntegral_of_isMinOn_of_nonpos`, `PaperLib.Optimization.IntegralGlobal.tendsto_falkIntegral_of_isMinOn`, `PaperLib.Optimization.IntegralGlobal.tendsto_integral_falk_of_isMinOn_of_nonpos`, `PaperLib.Optimization.IntegralGlobal.tendsto_integral_falk_of_isMinOn`, `PaperLib.Optimization.IntegralGlobal.tendsto_falkIntegral_atTop_of_not_isMinOn_of_nonpos`, `PaperLib.Optimization.IntegralGlobal.tendsto_falkIntegral_atTop_of_not_isMinOn`, `PaperLib.Optimization.IntegralGlobal.tendsto_integral_falk_atTop_of_not_isMinOn_of_nonpos`, `PaperLib.Optimization.IntegralGlobal.tendsto_integral_falk_atTop_of_not_isMinOn`.
- `PaperLib.Optimization.IntegralGlobal.isMinOn_iff_tendsto_falkIntegral_of_nonpos`, `PaperLib.Optimization.IntegralGlobal.isMinOn_iff_tendsto_falkIntegral`, `PaperLib.Optimization.IntegralGlobal.isMinOn_iff_tendsto_falkIntegral_eq_measure`, `PaperLib.Optimization.IntegralGlobal.isMinOn_iff_tendsto_integral_falk_of_nonpos`, `PaperLib.Optimization.IntegralGlobal.isMinOn_iff_tendsto_integral_falk`, `PaperLib.Optimization.IntegralGlobal.isMinOn_iff_tendsto_integral_falk_eq_measureReal`.
- `PaperLib.Optimization.IntegralGlobal.isMinOn_iff_isMinOn_shiftedRatio`, `PaperLib.Optimization.IntegralGlobal.isMinOn_iff_shiftedRatio_tendsto_falkIntegral`, `PaperLib.Optimization.IntegralGlobal.isMinOn_iff_shiftedRatio_tendsto_integral_falk`.
- `PaperLib.Optimization.IntegralGlobal.falk_nonrobust_counterexample`.

**Sources**: [Horst & Tuy 1996](https://doi.org/10.1007/978-3-662-03199-5), *Global Optimization*; [Chew & Zheng 1988](https://doi.org/10.1007/978-3-642-46623-6), *Integral Global Optimization*; [Pincus 1968](https://doi.org/10.1287/opre.16.3.690), *Letter to the Editor—A Closed Form Solution of Certain Programming Problems*; [Zheng & Zhuang 1995](https://doi.org/10.1007/bf01099651), *Integral global minimization: Algorithms, implementations and numerical tests*


### Level-Set Mean, Variance, and Modified Variance Optimality

`PaperLib.Optimization.GlobalOptimization.IntegralGlobal.LevelSetMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GlobalOptimization/IntegralGlobal/LevelSetMoments.lean) · 50 public theorems · 7 definitions · 1,426 lines

Flags: 3 formalization caveats

This module develops Q. Zheng's level-set moment characterization of global optimality for lower semicontinuous, upper-robust objective functions on topological measure spaces equipped with open-positive measures (`MeasureTheory.Measure.IsOpenPosMeasure`) and robust feasible domains (`PaperLib.Optimization.IntegralGlobal.IsRobustSet`), building on `PaperLib.Optimization.GlobalOptimization.IntegralGlobal.RobustSet`:

1. **Sublevel sets (`PaperLib.Optimization.IntegralGlobal.sublevelSet`)**: non-strict sublevel sets $H_c = \{x \in S \mid f(x) \le c\}$, their monotonicity, membership API, and inheritance of compactness and Borel measurability below a compact sublevel set $H_{c_{\max}}$ for lower semicontinuous $f$.
2. **Raw and right-limit level-set moments**: conditional expectation $M(c)$, variance $V(c)$, and modified variance $V_1(c)$ (`rawLevelMean`, `rawLevelVariance`, `rawLevelModifiedVariance`, `levelMean`, `levelVariance`, `levelModifiedVariance`) defined via right-hand limits $t \to c^+$ so that they remain well-defined and finite down to the global minimum level $c^* = \min_{x \in S} f(x)$ even when the argmin set has measure zero.
3. **Well-posedness, right-hand limits, and right-continuity**: attainment of the global minimum on $S$ when some $H_{c_{\max}}$ is nonempty and compact, positivity and finiteness of $\mu(H_c)$ for $c^* < c \le c_{\max}$, integrability of $g \circ f$ on $H_c$ for continuous $g : \mathbb{R} \to \mathbb{R}$, the parallel-axis identity $V_1(c) = V(c) + (c - M(c))^2$, exact evaluation of the right-hand limits, and right-continuity on $[c^*, c_{\max})$.
4. **Zheng's level-set optimality theorem**: for $\bar{x} \in S$ with $f(\bar{x}) < c_{\max}$, equivalence of global minimality $\mathrm{IsMinOn}\; f\; S\; \bar{x}$ with $M(f(\bar{x})) = f(\bar{x})$ and with $V_1(f(\bar{x})) = 0$, together with sufficiency of $V(f(\bar{x})) = 0$ when either $H_{f(\bar{x})}$ is robust and $f$ is continuous within $S$ at $\bar{x}$, or $S$ is connected and $f$ is continuous on $S$.
5. **Sharpness counterexample (`zheng_variance_counterexample`)**: a compact disconnected robust set $S = [-2, -1] \cup [1, 2] \subseteq \mathbb{R}$ and continuous function $f(x) = \max(0, x)^2$ where $M(1) = 0$ and $V(1) = 0$ at the non-minimizer $\bar{x} = 1$, whereas the modified variance $V_1(1) = 1 > 0$ correctly detects non-optimality.

**Main declarations**

- In `namespace PaperLib.Optimization.IntegralGlobal`:
- `sublevelSet`, `sublevelSet_def`, `mem_sublevelSet_iff`, `sublevelSet_mono`, `sublevelSet_subset`, `isCompact_sublevelSet_of_le`, `measurableSet_sublevelSet_of_le`.
- `rawLevelMean`, `rawLevelMean_def`, `rawLevelMean_apply`, `rawLevelVariance`, `rawLevelVariance_def`, `rawLevelVariance_apply`, `rawLevelModifiedVariance`, `rawLevelModifiedVariance_def`, `rawLevelModifiedVariance_apply`, `levelMean`, `levelMean_def`, `levelMean_apply`, `levelModifiedVariance`, `levelModifiedVariance_def`, `levelModifiedVariance_apply`, `levelVariance`, `levelVariance_def`, `levelVariance_apply`.
- `exists_isMinOn_of_isCompact_sublevelSet`, `measure_sublevelSet_pos_of_gt`, `measure_sublevelSet_lt_top_of_le`, `measureReal_sublevelSet_pos_of_gt`, `integrableOn_sublevelSet_of_le`, `rawLevelMean_ge_min`, `rawLevelMean_lt_of_gt`, `rawLevelModifiedVariance_pos_of_gt`, `rawLevelModifiedVariance_eq_rawLevelVariance_add_sq`.
- `tendsto_rawLevelMean_nhdsGT`, `levelMean_eq_rawLevelMean_of_gt`, `levelMean_eq_of_isMinOn`, `levelMean_ge_min`, `levelMean_lt_of_gt`, `continuousWithinAt_levelMean_Ici`, `tendsto_rawLevelModifiedVariance_nhdsGT`, `levelModifiedVariance_eq_rawLevelModifiedVariance_of_gt`, `levelModifiedVariance_eq_zero_of_isMinOn`, `levelModifiedVariance_pos_of_gt`, `levelModifiedVariance_nonneg`, `continuousWithinAt_levelModifiedVariance_Ici`, `tendsto_rawLevelVariance_nhdsGT`, `levelVariance_eq_rawLevelVariance_of_gt`, `levelVariance_eq_zero_of_isMinOn`, `levelVariance_nonneg`, `continuousWithinAt_levelVariance_Ici`, `levelModifiedVariance_eq_levelVariance_add_sq`.
- `isMinOn_iff_levelMean_eq`, `isMinOn_iff_levelModifiedVariance_eq_zero`, `isMinOn_of_levelVariance_eq_zero_of_isRobustSet_sublevelSet`, `isMinOn_of_levelVariance_eq_zero_of_isConnected`, `zheng_variance_counterexample`.

**Sources**: [Horst & Tuy 1996](https://doi.org/10.1007/978-3-662-03199-5), *Global Optimization*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Chew & Zheng 1988](https://doi.org/10.1007/978-3-642-46623-6), *Integral Global Optimization*; [Zheng & Zhuang 1995](https://doi.org/10.1007/bf01099651), *Integral global minimization: Algorithms, implementations and numerical tests*; [Pincus 1968](https://doi.org/10.1287/opre.16.3.690), *Letter to the Editor—A Closed Form Solution of Certain Programming Problems*


### Hong–Zheng Level-Set Mean Recursion

`PaperLib.Optimization.GlobalOptimization.IntegralGlobal.LevelSetRecursion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GlobalOptimization/IntegralGlobal/LevelSetRecursion.lean) · 22 public theorems · 1 definitions · 457 lines

This module develops the Hong–Zheng level-set mean recursion sequence $c_{k+1} = M(c_k)$ (`PaperLib.Optimization.IntegralGlobal.levelMeanSeq`) and proves its global convergence to the global minimum value $c^* = f(x_{\min})$ on topological measure spaces equipped with open-positive measures (`MeasureTheory.Measure.IsOpenPosMeasure`), building on `PaperLib.Optimization.GlobalOptimization.IntegralGlobal.LevelSetMoments`:

1. **Level-set mean recursion sequence (`PaperLib.Optimization.IntegralGlobal.levelMeanSeq`)**: iterative definition $c_0 \in \mathbb{R}$, $c_{k+1} = M(c_k)$ using Zheng's right-limit level-set mean `PaperLib.Optimization.IntegralGlobal.levelMean`, together with its definitional unfolding `levelMeanSeq_def` and `@[simp, grind =]` reduction lemmas `levelMeanSeq_zero` and `levelMeanSeq_succ`.
2. **Monotonicity, bounds, and strict descent**: for any lower semicontinuous, upper-robust objective $f : \alpha \to \mathbb{R}$ on $S \subseteq \alpha$ with compact sublevel set $H_{c_{\max}}$, global minimizer $x_{\min} \in S$, and initial level $f(x_{\min}) \le c_0 < c_{\max}$, the sequence satisfies $f(x_{\min}) \le c_{k+1} \le c_k \le c_0 < c_{\max}$ for every $k \in \mathbb{N}$, is antitone (`levelMeanSeq_antitone`), descends strictly whenever $f(x_{\min}) < c_k$ (`levelMeanSeq_strict_antitone_of_gt`), and remains stationary once $f(x_{\min})$ is reached (`levelMeanSeq_succ_eq_min_of_eq`).
3. **Global convergence, modified variance decay, and argmin intersection**: right-continuity of $M$ on $[f(x_{\min}), c_{\max})$ forces $\lim_{k \to \infty} c_k = f(x_{\min})$ (`tendsto_levelMeanSeq`), the modified level-set variance obeys $0 \le V_1(c_k) \le (c_k - f(x_{\min}))^2 \to 0$ (`levelModifiedVariance_levelMeanSeq_le`, `tendsto_levelModifiedVariance_levelMeanSeq`, `exists_levelModifiedVariance_levelMeanSeq_lt`), and the nested sublevel sets intersect to the nonempty global argmin locus $\bigcap_{k=0}^\infty H_{c_k} = H_{f(x_{\min})} = \{x \in S \mid f(x) = f(x_{\min})\}$ (`iInter_sublevelSet_levelMeanSeq`, `iInter_sublevelSet_levelMeanSeq_eq_argmin`).
4. **Nonempty sublevel initialization**: automatic verification of $f(x_{\min}) \le c_0$ from $(H_{c_0}).\mathrm{Nonempty}$, and specialization to continuous objectives on robust sets (`tendsto_levelMeanSeq_of_continuousOn`).

**Main declarations**

- `PaperLib.Optimization.IntegralGlobal.levelMeanSeq`, `PaperLib.Optimization.IntegralGlobal.levelMeanSeq_def`, `PaperLib.Optimization.IntegralGlobal.levelMeanSeq_zero`, `PaperLib.Optimization.IntegralGlobal.levelMeanSeq_succ`, `PaperLib.Optimization.IntegralGlobal.le_of_mem_sublevelSet`.
- `PaperLib.Optimization.IntegralGlobal.levelMeanSeq_ge_min`, `PaperLib.Optimization.IntegralGlobal.levelMeanSeq_succ_le`, `PaperLib.Optimization.IntegralGlobal.levelMeanSeq_antitone`, `PaperLib.Optimization.IntegralGlobal.levelMeanSeq_le_init`, `PaperLib.Optimization.IntegralGlobal.levelMeanSeq_lt_cMax`, `PaperLib.Optimization.IntegralGlobal.levelMeanSeq_strict_antitone_of_gt`, `PaperLib.Optimization.IntegralGlobal.levelMeanSeq_succ_eq_min_of_eq`.
- `PaperLib.Optimization.IntegralGlobal.tendsto_levelMeanSeq`, `PaperLib.Optimization.IntegralGlobal.levelModifiedVariance_le_sq_sub_min`, `PaperLib.Optimization.IntegralGlobal.levelModifiedVariance_levelMeanSeq_le`, `PaperLib.Optimization.IntegralGlobal.tendsto_levelModifiedVariance_levelMeanSeq`, `PaperLib.Optimization.IntegralGlobal.exists_levelModifiedVariance_levelMeanSeq_lt`, `PaperLib.Optimization.IntegralGlobal.sublevelSet_min_eq_argmin`, `PaperLib.Optimization.IntegralGlobal.sublevelSet_min_nonempty`, `PaperLib.Optimization.IntegralGlobal.iInter_sublevelSet_levelMeanSeq`, `PaperLib.Optimization.IntegralGlobal.iInter_sublevelSet_levelMeanSeq_eq_argmin`.
- `PaperLib.Optimization.IntegralGlobal.tendsto_levelMeanSeq_of_nonempty`, `PaperLib.Optimization.IntegralGlobal.tendsto_levelMeanSeq_of_continuousOn`.

**Sources**: [Horst & Tuy 1996](https://doi.org/10.1007/978-3-662-03199-5), *Global Optimization*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Chew & Zheng 1988](https://doi.org/10.1007/978-3-642-46623-6), *Integral Global Optimization*; [Zheng & Zhuang 1995](https://doi.org/10.1007/bf01099651), *Integral global minimization: Algorithms, implementations and numerical tests*


### Zheng's Robust Sets, Upper-Robust Functions, and Measure Positivity

`PaperLib.Optimization.GlobalOptimization.IntegralGlobal.RobustSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GlobalOptimization/IntegralGlobal/RobustSet.lean) · 42 public theorems · 2 definitions · 529 lines

This module develops Q. Zheng's notion of robust sets (`PaperLib.Optimization.IntegralGlobal.IsRobustSet`), upper-robust functions (`PaperLib.Optimization.IntegralGlobal.IsUpperRobustOn`), their calculus and semicontinuity bridges, the open-positive measure positivity principle (`IsRobustSet.measure_pos`), and concrete Euclidean and discrete benchmark results on `ℝ` and `ℤ`:

1. **Robust sets (`PaperLib.Optimization.IntegralGlobal.IsRobustSet`)**: subsets $s \subseteq \alpha$ of a topological space satisfying $\overline{s} = \overline{\mathrm{int}(s)}$ (equivalently $s \subseteq \overline{\mathrm{int}(s)}$). Empty set, whole space, open sets, regular closed sets, discrete spaces, closure characterization `IsClosed s ∧ IsRobustSet s ↔ IsRegularClosed s`, Zheng's calculus (arbitrary unions, open intersections, closures), nonempty interior, and homeomorphism invariance.
2. **Upper-robust functions (`PaperLib.Optimization.IntegralGlobal.IsUpperRobustOn`)**: functions $f : \alpha \to \beta$ whose strict sublevel sets $\{x \in X \mid f(x) < c\}$ are robust for every $c : \beta$. Constant functions, upper semicontinuous functions on robust sets, continuous functions on robust sets, and real affine invariance under translation and positive scaling.
3. **Open-positive measure positivity**: positivity of `μ s`, `μ {x ∈ X | f x < c}`, and `μ {x ∈ X | f x ≤ c}` under `MeasureTheory.Measure.IsOpenPosMeasure`.
4. **Concrete examples on `ℝ` and `ℤ`**: open intervals, nondegenerate closed intervals and rays, singletons and pairs in `ℝ` (non-robust) versus pairs in `ℤ` (robust), and a concrete lower semicontinuous, upper-robust, non-continuous function on $[-1, 1] \subseteq \mathbb{R}$.

**Main declarations**

- `PaperLib.Optimization.IntegralGlobal.IsRobustSet`, `PaperLib.Optimization.IntegralGlobal.isRobustSet_def`, `PaperLib.Optimization.IntegralGlobal.isRobustSet_iff`, `PaperLib.Optimization.IntegralGlobal.isRobustSet_iff_subset_closure_interior`.
- `PaperLib.Optimization.IntegralGlobal.isRobustSet_of_isOpen`, `PaperLib.Optimization.IntegralGlobal.isRobustSet_of_isRegularClosed`, `PaperLib.Optimization.IntegralGlobal.isRobustSet_sUnion`, `PaperLib.Optimization.IntegralGlobal.isRobustSet_iUnion`, `PaperLib.Optimization.IntegralGlobal.isRobustSet_biUnion`, `PaperLib.Optimization.IntegralGlobal.IsRobustSet.union`, `PaperLib.Optimization.IntegralGlobal.IsRobustSet.inter_isOpen`, `PaperLib.Optimization.IntegralGlobal.isOpen_inter_isRobustSet`, `PaperLib.Optimization.IntegralGlobal.IsRobustSet.closure`, `PaperLib.Optimization.IntegralGlobal.IsRobustSet.isRegularClosed_closure`, `PaperLib.Optimization.IntegralGlobal.IsRobustSet.interior_nonempty`, `PaperLib.Optimization.IntegralGlobal.isRobustSet_image_homeomorph`, `PaperLib.Optimization.IntegralGlobal.isRobustSet_preimage_homeomorph`.
- `PaperLib.Optimization.IntegralGlobal.IsUpperRobustOn`, `PaperLib.Optimization.IntegralGlobal.isUpperRobustOn_def`, `PaperLib.Optimization.IntegralGlobal.isUpperRobustOn_iff`, `PaperLib.Optimization.IntegralGlobal.IsRobustSet.isUpperRobustOn_of_upperSemicontinuousOn`, `PaperLib.Optimization.IntegralGlobal.IsRobustSet.isUpperRobustOn_of_continuousOn`, `PaperLib.Optimization.IntegralGlobal.IsUpperRobustOn.add_const`, `PaperLib.Optimization.IntegralGlobal.IsUpperRobustOn.sub_const`, `PaperLib.Optimization.IntegralGlobal.IsUpperRobustOn.const_mul_of_pos`, `PaperLib.Optimization.IntegralGlobal.isUpperRobustOn_const_mul_iff`.
- `PaperLib.Optimization.IntegralGlobal.IsRobustSet.measure_pos`, `PaperLib.Optimization.IntegralGlobal.IsUpperRobustOn.measure_strictSublevel_pos`, `PaperLib.Optimization.IntegralGlobal.IsUpperRobustOn.measure_sublevel_pos`.
- `PaperLib.Optimization.IntegralGlobal.isRobustSet_Ioo`, `PaperLib.Optimization.IntegralGlobal.not_isClosed_Ioo_zero_one`, `PaperLib.Optimization.IntegralGlobal.isRobustSet_Icc`, `PaperLib.Optimization.IntegralGlobal.isRobustSet_Ici`, `PaperLib.Optimization.IntegralGlobal.isRobustSet_Iic`, `PaperLib.Optimization.IntegralGlobal.not_isRobustSet_singleton_real`, `PaperLib.Optimization.IntegralGlobal.not_isRobustSet_pair_real`, `PaperLib.Optimization.IntegralGlobal.isRobustSet_pair_int`, `exists_lowerSemicontinuousOn_isUpperRobustOn_not_continuousOn` (in `PaperLib.Optimization.IntegralGlobal`).

**Sources**: [Horst & Tuy 1996](https://doi.org/10.1007/978-3-662-03199-5), *Global Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Chew & Zheng 1988](https://doi.org/10.1007/978-3-642-46623-6), *Integral Global Optimization*; [Zheng & Zhuang 1995](https://doi.org/10.1007/bf01099651), *Integral global minimization: Algorithms, implementations and numerical tests*


### Potentially Optimal Partitions in Lipschitz Global Optimization

`PaperLib.Optimization.GlobalOptimization.Lipschitz.PotentiallyOptimal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GlobalOptimization/Lipschitz/PotentiallyOptimal.lean) · 58 public theorems · 9 definitions · 865 lines

Flags: 2 formalization caveats

Theory of Jones–Perttunen–Stuckman (1993) potentially optimal partitioned cells for DIRECT-style Lipschitz global optimization, developed in natural generality over arbitrary index types `ι` (with `[Fintype ι]` where finite maxima/minima are formed), real cell objective values `val : ι → ℝ`, and cell sizes / half-diameters `size : ι → ℝ`.

**Main declarations**

- `PaperLib.LipschitzOpt.pairSlope`, `PaperLib.LipschitzOpt.improvementSlopeBound`, `PaperLib.LipschitzOpt.shorterCells`, `PaperLib.LipschitzOpt.longerCells`, `PaperLib.LipschitzOpt.exists_min_pairSlope_of_lt`: secant slopes, relative-improvement slope bounds, and strict size partitions.
- `PaperLib.LipschitzOpt.IsPotentiallyOptimalWith`, `PaperLib.LipschitzOpt.IsPotentiallyOptimal`, `PaperLib.LipschitzOpt.isPotentiallyOptimal_comp_equiv_iff`, `PaperLib.LipschitzOpt.isPotentiallyOptimal_const_mul_iff`, `PaperLib.LipschitzOpt.isPotentiallyOptimal_const_mul_inf'_iff`: potentially optimal cell predicates and invariance properties.
- `PaperLib.LipschitzOpt.val_le_of_isPotentiallyOptimal_of_size_eq`, `PaperLib.LipschitzOpt.isPotentiallyOptimalWith_iff_slope_bounds`, `PaperLib.LipschitzOpt.isPotentiallyOptimal_iff_slope_bounds`, `PaperLib.LipschitzOpt.isPotentiallyOptimal_iff_sup'_inf'`, `PaperLib.LipschitzOpt.isPotentiallyOptimal_iff_inf'_of_shorter_empty`, `PaperLib.LipschitzOpt.isPotentiallyOptimal_iff_of_longer_empty`: secant slope-envelope characterizations.
- `PaperLib.LipschitzOpt.criticalTranslationShift`, `PaperLib.LipschitzOpt.div_add_criticalTranslationShift_div_eq`, `PaperLib.LipschitzOpt.criticalTranslationShift_nonneg_of_isPotentiallyOptimal`, `PaperLib.LipschitzOpt.pairSlope_lt_improvementSlopeBound_add_const`, `PaperLib.LipschitzOpt.not_isPotentiallyOptimal_add_const`, `PaperLib.LipschitzOpt.not_isPotentiallyOptimal_add_const_of_isPotentiallyOptimal`, `PaperLib.LipschitzOpt.isPotentiallyOptimal_add_const_iff`: critical translation shift and translation-shift breakdown.
- `PaperLib.LipschitzOpt.IsPotentiallyOptimalSubintervalWith`, `PaperLib.LipschitzOpt.IsPotentiallyOptimalSubinterval`, `PaperLib.LipschitzOpt.not_isPotentiallyOptimalSubinterval_add_const`: one-dimensional subinterval specialization.
- `PaperLib.LipschitzOpt.exists_isPotentiallyOptimal_fin2`, `PaperLib.LipschitzOpt.exists_not_isPotentiallyOptimal_fin2`, `PaperLib.LipschitzOpt.exists_isPotentiallyOptimal_and_not_add_const_fin2`, `PaperLib.LipschitzOpt.exists_isPotentiallyOptimalSubinterval_and_not_add_const_fin2`: concrete `Fin 2` witnesses.

**Literature-linked results**

- *theorem, close match* — Proves positive-scale invariance, upper/lower secant-slope envelope characterizations of potentially optimal DIRECT cells, and non-invariance under positive additive objective shifts when epsilon > 0. (58 declarations; Jones, Perttunen & Stuckman 1993)

**Sources**: [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Tawarmalani & Sahinidis 2002](https://doi.org/10.1007/978-1-4757-3532-1), *Convexification and Global Optimization in Continuous and Mixed-Integer Nonlinear Programming*; [Jones, Perttunen & Stuckman 1993](https://doi.org/10.1007/bf00941892), *Lipschitzian optimization without the Lipschitz constant*


### Sublevel-Set Homothetic Inclusion and Volume Bounds in Lipschitz Optimization

`PaperLib.Optimization.GlobalOptimization.Lipschitz.SublevelVolume` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GlobalOptimization/Lipschitz/SublevelVolume.lean) · 10 public theorems · 1 definitions · 317 lines

For a convex feasible region `S` in a real normed space `E` of bounded diameter `≤ D` and an `L`-Lipschitz objective `f : E → ℝ` on `S`, every sublevel set `{x ∈ S | f x ≤ f x₀ + ε}` around a base point `x₀ ∈ S` (in particular a global minimizer) contains the homothetic contraction `x₀ +ᵥ (θ • ((-x₀) +ᵥ S))` for `θ = ε / (L * D)` whenever `0 ≤ ε ≤ L * D`.

**Main declarations**

- `PaperLib.LipschitzOpt.homotheticContract`: the homothetic contraction `x₀ +ᵥ ((ε / (L * D)) • ((-x₀) +ᵥ S))` centered at `x₀`.
- `PaperLib.LipschitzOpt.homotheticContract_subset_sublevel`: homothetic inclusion into `{x ∈ S | f x ≤ f x₀ + ε}` for convex `S` and `0 ≤ ε ≤ L * D`.
- `PaperLib.LipschitzOpt.homotheticContract_subset_sublevel_of_diam`: variant using `Metric.diam S ≤ D` on a bounded convex set.
- `PaperLib.LipschitzOpt.mul_pow_le_measure_sublevel`: `ENNReal` Haar measure lower bound on sublevel sets.
- `PaperLib.LipschitzOpt.pow_le_measureReal_sublevel_div`: real Haar volume ratio lower bound.
- `PaperLib.LipschitzOpt.log_measureReal_div_sublevel_le`: logarithmic volume-ratio bound linear in `Module.finrank ℝ E`.
- `PaperLib.LipschitzOpt.log_measureReal_div_sublevel_le_euclidean`: specialization to `EuclideanSpace ℝ (Fin d)`.
- `PaperLib.LipschitzOpt.exists_sublevel_volume_ratio_eq_euclidean`, `PaperLib.LipschitzOpt.exists_sublevel_volume_bound_fails_of_gt`: non-vacuity and `ε ≤ L * D` sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Proves that the epsilon-sublevel set of an L-Lipschitz function on a convex body of diameter D contains a (epsilon / (L D))-homothetic copy of S, yielding the (epsilon / (L D))^n volume ratio bound and logarithmic sample complexity. (10 declarations; Zabinsky & Smith 1992)

**Sources**: [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Zabinsky & Smith 1992](https://doi.org/10.1007/bf01585710), *Pure adaptive search in global optimization*


### Projected Particle Swarm Optimization

`PaperLib.Optimization.GlobalOptimization.ParticleSwarm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GlobalOptimization/ParticleSwarm.lean) · 104 public theorems · 26 definitions · 1,074 lines

Deterministic and Hilbert-projected Particle Swarm Optimization (PSO) over finite nonempty linearly ordered particle ensembles `ι` and real vector, normed, and inner product spaces `E`:

1. **Schedules and states**: `PaperLib.ParticleSwarm.SwarmCoeffs`, `PaperLib.ParticleSwarm.HasAdmissibleCoeffs`, and `PaperLib.ParticleSwarm.SwarmState`.
2. **Argmin and recursion**: `PaperLib.ParticleSwarm.bestParticleIdx`, `PaperLib.ParticleSwarm.swarmInit`, `PaperLib.ParticleSwarm.nextVel`, `PaperLib.ParticleSwarm.nextPos`, `PaperLib.ParticleSwarm.nextPBest`, `PaperLib.ParticleSwarm.nextGBest`, `PaperLib.ParticleSwarm.swarmStep`, `PaperLib.ParticleSwarm.swarmTrajectory`, `PaperLib.ParticleSwarm.swarmBestVal`, `PaperLib.ParticleSwarm.hilbertSwarmStep`, and `PaperLib.ParticleSwarm.hilbertSwarmTrajectory` via `GameTheory.hilbertProjection`.
3. **Invariants and termination**: antitone descent, dominance `f(gbest) ≤ f(pbest i) ≤ f(pos i)`, infimum attainment, feasibility persistence, consensus equilibrium, velocity/displacement bounds, and guarded termination `PaperLib.ParticleSwarm.IsTerminated` with `swarmBestVal` bridges.
4. **Witnesses**: admissibility on `Fin 2`, positive harmonic/plateau termination witnesses, and a two-step descending Hilbert-projected PSO trace on `[1, 2]² ⊂ EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- `PaperLib.ParticleSwarm.SwarmCoeffs`, `PaperLib.ParticleSwarm.HasAdmissibleCoeffs`, `PaperLib.ParticleSwarm.SwarmState`, `PaperLib.ParticleSwarm.bestParticleIdx`, `PaperLib.ParticleSwarm.swarmInit`, `PaperLib.ParticleSwarm.nextVel`, `PaperLib.ParticleSwarm.nextPos`, `PaperLib.ParticleSwarm.nextPBest`, `PaperLib.ParticleSwarm.nextGBest`, `PaperLib.ParticleSwarm.swarmStep`, `PaperLib.ParticleSwarm.swarmTrajectory`, `PaperLib.ParticleSwarm.swarmBestVal`, `PaperLib.ParticleSwarm.hilbertSwarmStep`, `PaperLib.ParticleSwarm.hilbertSwarmTrajectory`.
- `PaperLib.ParticleSwarm.f_bestParticleIdx_eq_inf'`, `PaperLib.ParticleSwarm.f_bestParticleIdx_le`, `PaperLib.ParticleSwarm.bestParticleIdx_eq_iff`, `PaperLib.ParticleSwarm.f_swarmTrajectory_pbest_antitone`, `PaperLib.ParticleSwarm.f_swarmTrajectory_gbest_antitone`, `PaperLib.ParticleSwarm.swarmBestVal_antitone`, `PaperLib.ParticleSwarm.f_swarmTrajectory_gbest_le_pbest`, `PaperLib.ParticleSwarm.f_swarmTrajectory_pbest_le_pos`, `PaperLib.ParticleSwarm.swarmTrajectory_exists_pbest_eq_gbest`, `PaperLib.ParticleSwarm.f_swarmTrajectory_gbest_eq_inf'`, `PaperLib.ParticleSwarm.swarmTrajectory_pos_mem`, `PaperLib.ParticleSwarm.hilbertSwarmTrajectory_pos_mem`, `PaperLib.ParticleSwarm.swarmStep_eq_self_of_consensus`, `PaperLib.ParticleSwarm.hilbertSwarmStep_eq_self_of_consensus`, `PaperLib.ParticleSwarm.norm_nextVel_le_inertia`, `PaperLib.ParticleSwarm.norm_nextVel_le`, `PaperLib.ParticleSwarm.norm_nextPos_hilbertProjection_sub_le`, `PaperLib.ParticleSwarm.IsTerminated`, `PaperLib.ParticleSwarm.isTerminated_iff_of_antitone`, `PaperLib.ParticleSwarm.isTerminated_swarmBestVal_iff`, `PaperLib.ParticleSwarm.sampleSwarmCoeffs`, `PaperLib.ParticleSwarm.harmonicPlusOne`, `PaperLib.ParticleSwarm.plateauSeq`, `PaperLib.ParticleSwarm.unitSquareBox`, `PaperLib.ParticleSwarm.hilbertProjection_unitSquareBox_eq`, `PaperLib.ParticleSwarm.traceBestVal_strict_descent`, `PaperLib.ParticleSwarm.hilbertSwarmStep_unitSquareBox_eq_self`.

**Sources**: [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Parsopoulos & Vrahatis 2002](https://doi.org/10.1023/a:1016568309421), *Recent approaches to global optimization problems through particle swarm optimization*; [Liang, Qin, Suganthan & Baskar 2006](https://doi.org/10.1109/tevc.2005.857610), *Comprehensive learning particle swarm optimizer for global optimization of multimodal functions*


### Coordinate Splicing and Objective Separability

`PaperLib.Optimization.GlobalOptimization.Separability.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GlobalOptimization/Separability/Basic.lean) · 76 public theorems · 8 definitions · 965 lines

Domain-agnostic structural and variational theory of coordinate splicing, coordinate-subset dependence, argmin separability, minimum-points-shift invariance, and additive, multiplicative, and composite objective decompositions on product spaces `∀ i : ι, α i`:

1. **Coordinate splicing and dependence**: `coordSplice`, `DependsOnlyOn`, algebraic/box identities, and closure under composition, sums, and products.
2. **Argmin separability and shift invariance**: `IsArgminSeparableOn`, `IsCoordSeparableOn`, `HasCoordMinShiftInvarianceOn`, univariate `Function.update` equivalence, and shift invariance from universal single-coordinate separability.
3. **Additive separability**: `IsAdditivelySeparableOn`, block-difference isolation, exact telescoping, argmin separability, and singleton shift invariance.
4. **Multiplicative separability**: `IsMultiplicativelySeparableOn`, logarithmic reduction for positive factors, constant-strict-sign argmin separability, and `Fin 2 → ℝ` sharpness witnesses.
5. **Composite separability**: `IsCompositelySeparableOn`, `MonotoneOn` minimizer preservation, `StrictMonoOn` argmin-separability equivalence, and `Fin 2 → ℝ` sharpness witness.

**Main declarations**

- `PaperLib.Optimization.coordSplice`, `PaperLib.Optimization.coordSplice_mem_pi`, `PaperLib.Optimization.DependsOnlyOn`, `PaperLib.Optimization.IsArgminSeparableOn`, `PaperLib.Optimization.IsCoordSeparableOn`, `PaperLib.Optimization.HasCoordMinShiftInvarianceOn`, `PaperLib.Optimization.hasCoordMinShiftInvarianceOn_of_forall_isCoordSeparableOn`.
- `PaperLib.Optimization.IsAdditivelySeparableOn`, `PaperLib.Optimization.IsMultiplicativelySeparableOn`, `PaperLib.Optimization.IsAdditivelySeparableOn.sub_eq_sum_coordSplice_sub`, `PaperLib.Optimization.IsAdditivelySeparableOn.isArgminSeparableOn`, `PaperLib.Optimization.IsAdditivelySeparableOn.hasCoordMinShiftInvarianceOn_of_singleton`, `PaperLib.Optimization.isAdditivelySeparableOn_log_of_pos_prod`, `PaperLib.Optimization.isArgminSeparableOn_prod_of_const_strict_sign`, `PaperLib.Optimization.not_isArgminSeparableOn_zero_absorption_fin_two`, `PaperLib.Optimization.not_isArgminSeparableOn_sign_changing_fin_two`.
- `PaperLib.Optimization.IsCompositelySeparableOn`, `PaperLib.Optimization.isMinOn_comp_of_monotoneOn`, `PaperLib.Optimization.isArgminSeparableOn_pi_comp_iff_of_strictMonoOn`, `PaperLib.Optimization.IsCompositelySeparableOn.isArgminSeparableOn`, `PaperLib.Optimization.not_isArgminSeparableOn_comp_monotone_max_fin_two`.

**Sources**: [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Hochbaum & Shanthikumar 1990](https://doi.org/10.1145/96559.96597), *Convex separable optimization is not much harder than linear optimization*; [Griewank & Toint 1982](https://doi.org/10.1007/bf01399316), *Partitioned variable metric updates for large structured optimization problems*


### Differential Grouping, Recursive Mixing, and Logarithmic Grouping

`PaperLib.Optimization.GlobalOptimization.Separability.DifferentialGrouping` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GlobalOptimization/Separability/DifferentialGrouping.lean) · 56 public theorems · 7 definitions · 691 lines

Flags: 2 formalization caveats

Algebraic and analytic foundations of finite-difference differential grouping (DG), set-to-set recursive differential grouping (RDG), and logarithmic dual differential grouping (DDG) for separable and partially separable optimization:

1. **Coordinate perturbations and mixed second differences**: single-coordinate shift `PaperLib.Optimization.coordShift`, single-coordinate replacement `PaperLib.Optimization.coordReplace`, forward difference `PaperLib.Optimization.coordForwardDiff`, pairwise DG cross-interaction residual `PaperLib.Optimization.dgCrossResidual`, and general vector second-order mixed difference `PaperLib.Optimization.rdgMixedDiff` over an `AddCommMonoid` with values in an `AddCommGroup`, together with symmetry, linearity, cocycle splitting `PaperLib.Optimization.rdgMixedDiff_add_right`, and the exact bridge `PaperLib.Optimization.dgCrossResidual_eq_rdgMixedDiff`.
2. **Exact additive-decomposition characterization and multi-block RDG**: exact equivalence `PaperLib.Optimization.exists_additive_split_iff_rdgMixedDiff_eq_zero` between an additive split `f x = φ x + ψ x` across `(S, Sᶜ)` and vanishing of `rdgMixedDiff` on perturbations supported in `S` and `Sᶜ`; multi-block RDG soundness, contrapositive block-intersection detection `PaperLib.Optimization.exists_block_inter_nonempty_of_rdgMixedDiff_ne_zero`, pairwise DG specialization `PaperLib.Optimization.exists_block_mem_of_dgCrossResidual_ne_zero`, pairwise-disjoint block isolation, and binary-split RDG dichotomy `PaperLib.Optimization.rdgMixedDiff_ne_zero_left_or_right`.
3. **Logarithmic DDG**: logarithmic forward difference `PaperLib.Optimization.logForwardDiff` and cross-residual `PaperLib.Optimization.ddgCrossResidual`, multiplicative-block vanishing and detection under strict positivity.

**Main declarations**

- `PaperLib.Optimization.coordShift`, `PaperLib.Optimization.coordReplace`, `PaperLib.Optimization.coordForwardDiff`, `PaperLib.Optimization.dgCrossResidual`, `PaperLib.Optimization.rdgMixedDiff`, `PaperLib.Optimization.rdgMixedDiff_comm`, `PaperLib.Optimization.rdgMixedDiff_add_right`, `PaperLib.Optimization.dgCrossResidual_eq_rdgMixedDiff`.
- `PaperLib.Optimization.exists_additive_split_iff_rdgMixedDiff_eq_zero`, `PaperLib.Optimization.rdgMixedDiff_eq_zero_of_forall_not_inter_nonempty`, `PaperLib.Optimization.exists_block_inter_nonempty_of_rdgMixedDiff_ne_zero`, `PaperLib.Optimization.rdgMixedDiff_eq_zero_of_pairwiseDisjoint`, `PaperLib.Optimization.exists_block_mem_of_dgCrossResidual_ne_zero`, `PaperLib.Optimization.dgCrossResidual_eq_zero_of_pairwiseDisjoint`, `PaperLib.Optimization.rdgMixedDiff_ne_zero_left_or_right`, `PaperLib.Optimization.exists_binary_split_rdgMixedDiff_ne_zero`, `PaperLib.Optimization.exists_block_inter_left_or_right_of_rdgMixedDiff_ne_zero`.
- `PaperLib.Optimization.logForwardDiff`, `PaperLib.Optimization.ddgCrossResidual`, `PaperLib.Optimization.ddgCrossResidual_eq_zero_of_forall_not_mem_both`, `PaperLib.Optimization.exists_block_mem_of_ddgCrossResidual_ne_zero`, `PaperLib.Optimization.ddgCrossResidual_eq_zero_of_pairwiseDisjoint`.

**Sources**: [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Zamuda, Brest, Boskovic & Zumer 2008](https://doi.org/10.1109/cec.2008.4631301), *Large Scale Global Optimization using Differential Evolution with self-adaptation and cooperative co-evolution*; [Griewank & Toint 1982](https://doi.org/10.1007/bf01399316), *Partitioned variable metric updates for large structured optimization problems*


### Spatial Branch-and-Bound Convergence and Adaptive Node Tolerances

`PaperLib.Optimization.GlobalOptimization.SpatialBranchAndBound.Convergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GlobalOptimization/SpatialBranchAndBound/Convergence.lean) · 36 public theorems · 10 definitions · 1,373 lines

Module `PaperLib.Optimization.GlobalOptimization.SpatialBranchAndBound.Convergence`.

**Main declarations**

- `PaperLib.Optimization.adaptiveNodeTol`, `PaperLib.Optimization.adaptiveNodeTol_def`, `PaperLib.Optimization.le_adaptiveNodeTol`, `PaperLib.Optimization.adaptiveNodeTol_le_of_le`, `PaperLib.Optimization.adaptiveNodeTol_mem_Icc`, `PaperLib.Optimization.min_sub_le_of_adaptiveNodeTol`, `PaperLib.Optimization.sub_le_of_adaptiveNodeTol`.
- `PaperLib.Optimization.konig_infinite_branch`.
- `PaperLib.Optimization.SBBNode`, `PaperLib.Optimization.SBBState`, `PaperLib.Optimization.SBBState.IsTerminated`, `PaperLib.Optimization.SBBState.minActiveLB`, `PaperLib.Optimization.IsBoxCover`, `PaperLib.Optimization.IsExhaustiveSplit`, `PaperLib.Optimization.isExhaustiveSplit_longestEdgeBisect`, `PaperLib.Optimization.IsSBBInit`, `PaperLib.Optimization.IsSBBStep`.
- `PaperLib.Optimization.sbb_bestVal_antitone`, `PaperLib.Optimization.sbb_soundness_incumbent`, `PaperLib.Optimization.sbb_soundness_invariant`, `PaperLib.Optimization.sbb_active_lb_le`, `PaperLib.Optimization.sbb_minActiveLB_le`, `PaperLib.Optimization.sbb_soundness`, `PaperLib.Optimization.sbb_soundness_exact`.
- `PaperLib.Optimization.sbb_finite_termination`, `PaperLib.Optimization.sbb_finite_termination_fixed_tol`, `PaperLib.Optimization.sbb_finite_termination_adaptive_tol`, `PaperLib.Optimization.sbb_finite_termination_longestEdgeBisect`.
- `PaperLib.Optimization.sbb_best_bound_convergence`, `PaperLib.Optimization.sbb_best_bound_convergence_dichotomy`.
- (A private two-dimensional spatial branch-and-bound execution witness on `[0, 1] × [0, 1]` is also proved internally.)

**Sources**: [Tawarmalani & Sahinidis 2002](https://doi.org/10.1007/978-1-4757-3532-1), *Convexification and Global Optimization in Continuous and Mixed-Integer Nonlinear Programming*; [Horst, Pardalos & Thoai 2000](https://doi.org/10.1007/978-1-4615-0015-5), *Introduction to Global Optimization*; [Smith & Pantelides 1999](https://doi.org/10.1016/s0098-1354(98)00286-5), *A symbolic reformulation/spatial branch-and-bound algorithm for the global optimisation of nonconvex MINLPs*; [Ryoo & Sahinidis 1996](https://doi.org/10.1007/bf00138689), *A branch-and-reduce approach to global optimization*


### Sign-Aware Bounds, Tangent--Secant Envelopes, and Breakpoint Partitions

`PaperLib.Optimization.GlobalOptimization.SpatialBranchAndBound.Envelope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GlobalOptimization/SpatialBranchAndBound/Envelope.lean) · 95 public theorems · 20 definitions · 1,129 lines

Flags: 1 formalization caveat

Reusable foundations on `ℝ` for sign-aware bilinear bounds, univariate tangent--secant and two-tangent envelopes, and strictly increasing breakpoint partitions (`PaperLib.Optimization.GlobalOptimization.SpatialBranchAndBound.Envelope`):

1. **Sign-aware linear bounds**: `PaperLib.Optimization.posPartReal`, `PaperLib.Optimization.negPartReal`, `PaperLib.Optimization.signAwareLower`, `PaperLib.Optimization.signAwareUpper`, decomposition identities, exact width `|α| * (kU - kL)`, endpoint attainment, and finite-sum extensions.
2. **Univariate tangent--secant and two-tangent envelopes**: `PaperLib.Optimization.intervalSecant`, `PaperLib.Optimization.tangentLine`, `PaperLib.Optimization.twoTangentLower`, `PaperLib.Optimization.twoTangentUpper`, convex and concave validity with endpoint interpolation, single-tangent validity at arbitrary interior points, monotone box-tightness, and uniform $O(b - a)$ gap estimates.
3. **Breakpoint partitions**: `PaperLib.Optimization.BreakpointPartition`, `PaperLib.Optimization.BreakpointPartition.uniform`, `PaperLib.Optimization.BreakpointPartition.insert`, `PaperLib.Optimization.BreakpointPartition.segIndex`, mesh-size bounds, and covering.

**Main declarations**

- `PaperLib.Optimization.posPartReal`, `PaperLib.Optimization.negPartReal`, `PaperLib.Optimization.signAwareLower`, `PaperLib.Optimization.signAwareUpper`, `PaperLib.Optimization.signAwareLower_le_mul`, `PaperLib.Optimization.mul_le_signAwareUpper`, `PaperLib.Optimization.signAwareUpper_sub_signAwareLower`, `PaperLib.Optimization.exists_mul_eq_signAwareLower`, `PaperLib.Optimization.exists_mul_eq_signAwareUpper`, `PaperLib.Optimization.sum_signAwareLower_le`, `PaperLib.Optimization.le_sum_signAwareUpper`, `PaperLib.Optimization.sum_signAwareUpper_sub_sum_signAwareLower`.
- `PaperLib.Optimization.intervalSecant`, `PaperLib.Optimization.tangentLine`, `PaperLib.Optimization.twoTangentLower`, `PaperLib.Optimization.twoTangentUpper`, `PaperLib.Optimization.tangentLine_le_of_convexOn`, `PaperLib.Optimization.twoTangentLower_le_of_convexOn`, `PaperLib.Optimization.le_intervalSecant_of_convexOn`, `PaperLib.Optimization.le_tangentLine_of_concaveOn`, `PaperLib.Optimization.le_twoTangentUpper_of_concaveOn`, `PaperLib.Optimization.intervalSecant_le_of_concaveOn`, `PaperLib.Optimization.boxTightness_of_convexOn`, `PaperLib.Optimization.boxTightness_of_concaveOn`, `PaperLib.Optimization.intervalSecant_sub_twoTangentLower_le`, `PaperLib.Optimization.convex_envelope_errors_le`, `PaperLib.Optimization.twoTangentUpper_sub_intervalSecant_le`, `PaperLib.Optimization.concave_envelope_errors_le`.
- `PaperLib.Optimization.BreakpointPartition`, `PaperLib.Optimization.BreakpointPartition.uniform`, `PaperLib.Optimization.BreakpointPartition.insert`, `PaperLib.Optimization.BreakpointPartition.insert_meshSize_le`, `PaperLib.Optimization.BreakpointPartition.insert_segIcc_subset_Icc`, `PaperLib.Optimization.BreakpointPartition.segIndex`, `PaperLib.Optimization.BreakpointPartition.mem_segIcc_segIndex`.

**Sources**: [Tawarmalani & Sahinidis 2002](https://doi.org/10.1007/978-1-4757-3532-1), *Convexification and Global Optimization in Continuous and Mixed-Integer Nonlinear Programming*; [Horst, Pardalos & Thoai 2000](https://doi.org/10.1007/978-1-4615-0015-5), *Introduction to Global Optimization*; [McCormick 1976](https://doi.org/10.1007/bf01580665), *Computability of global solutions to factorable nonconvex programs: Part I — Convex underestimating problems*; [Smith & Pantelides 1999](https://doi.org/10.1016/s0098-1354(98)00286-5), *A symbolic reformulation/spatial branch-and-bound algorithm for the global optimisation of nonconvex MINLPs*


### Axis-Aligned Hyperrectangles, Weighted Diagonal $L^2$ Extrema, and Longest-Edge Bisection

`PaperLib.Optimization.GlobalOptimization.SpatialBranchAndBound.Hyperrectangle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GlobalOptimization/SpatialBranchAndBound/Hyperrectangle.lean) · 92 public theorems · 19 definitions · 1,075 lines

Flags: 2 formalization caveats

Foundational geometric and combinatorial primitives for spatial branch-and-bound in `EuclideanSpace ℝ (Fin D)`:

1. **Axis-aligned hyperrectangles**: `PaperLib.Optimization.Hyperrectangle`, its carrier set `PaperLib.Optimization.Hyperrectangle.toSet`, strict non-degeneracy predicate `PaperLib.Optimization.Hyperrectangle.IsStrict`, coordinate side lengths `PaperLib.Optimization.Hyperrectangle.sideLength`, maximum side length `PaperLib.Optimization.Hyperrectangle.maxSideLength`, topological and convex permanence, and exact Euclidean diameter `PaperLib.Optimization.Hyperrectangle.diam_toSet_eq_norm`.
2. **Coordinatewise projection, farthest vertex, and weighted diagonal $L^2$ (ARD) extrema**: exact scalar interval distance extrema `PaperLib.Optimization.nearCoordGap` and `PaperLib.Optimization.farCoordGap`, box projection `PaperLib.Optimization.Hyperrectangle.nearestPoint`, farthest box vertex `PaperLib.Optimization.Hyperrectangle.farthestVertex`, diagonal inverse scaling `PaperLib.Optimization.diagInvScale`, weighted squared distance `PaperLib.Optimization.diagScaledDistSq` and weighted distance `PaperLib.Optimization.diagScaledDist`, exact box extrema `PaperLib.Optimization.Hyperrectangle.minScaledDistSq`, `PaperLib.Optimization.Hyperrectangle.maxScaledDistSq`, `PaperLib.Optimization.Hyperrectangle.minScaledDist`, `PaperLib.Optimization.Hyperrectangle.maxScaledDist`, subset monotonicity, strict separation on strict boxes, and uniform Lipschitz range bounds.
3. **Coordinate and longest-edge bisection with exhaustiveness**: `PaperLib.Optimization.Hyperrectangle.bisectAt`, `PaperLib.Optimization.Hyperrectangle.longestEdgeIndex`, `PaperLib.Optimization.Hyperrectangle.longestEdgeBisect`, exact partition and strictness preservation, the $D$-step halving bound `PaperLib.Optimization.longestEdgeBisect_maxSideLength_le_half`, the geometric decay bounds `PaperLib.Optimization.longestEdgeBisect_maxSideLength_le` and `PaperLib.Optimization.longestEdgeBisect_diam_le`, and vanishing diameters along every infinite longest-edge bisection branch `PaperLib.Optimization.tendsto_diam_longestEdgeBisect`.

**Main declarations**

- `PaperLib.Optimization.Hyperrectangle`, `PaperLib.Optimization.Hyperrectangle.toSet`, `PaperLib.Optimization.Hyperrectangle.IsStrict`, `PaperLib.Optimization.Hyperrectangle.sideLength`, `PaperLib.Optimization.Hyperrectangle.maxSideLength`, `PaperLib.Optimization.Hyperrectangle.diam_toSet_eq_norm`, `PaperLib.Optimization.Hyperrectangle.diam_toSet_le_sqrt_mul_maxSideLength`.
- `PaperLib.Optimization.nearCoordGap`, `PaperLib.Optimization.farCoordGap`, `PaperLib.Optimization.Hyperrectangle.nearestPoint`, `PaperLib.Optimization.Hyperrectangle.farthestVertex`, `PaperLib.Optimization.diagInvScale`, `PaperLib.Optimization.diagScaledDistSq`, `PaperLib.Optimization.diagScaledDist`, `PaperLib.Optimization.abs_diagScaledDist_sub_le`, `PaperLib.Optimization.Hyperrectangle.minScaledDistSq`, `PaperLib.Optimization.Hyperrectangle.maxScaledDistSq`, `PaperLib.Optimization.Hyperrectangle.minScaledDist`, `PaperLib.Optimization.Hyperrectangle.maxScaledDist`, `PaperLib.Optimization.Hyperrectangle.maxScaledDist_sub_minScaledDist_le`, `PaperLib.Optimization.Hyperrectangle.maxScaledDistSq_sub_minScaledDistSq_le`.
- `PaperLib.Optimization.Hyperrectangle.bisectAt`, `PaperLib.Optimization.Hyperrectangle.longestEdgeIndex`, `PaperLib.Optimization.Hyperrectangle.longestEdgeBisect`, `PaperLib.Optimization.longestEdgeBisect_maxSideLength_le_half`, `PaperLib.Optimization.longestEdgeBisect_maxSideLength_le`, `PaperLib.Optimization.longestEdgeBisect_diam_le`, `PaperLib.Optimization.tendsto_diam_longestEdgeBisect`.
- (A private two-dimensional anisotropic box non-vacuity witness is also proved internally.)

**Sources**: [Horst, Pardalos & Thoai 2000](https://doi.org/10.1007/978-1-4615-0015-5), *Introduction to Global Optimization*; [Tawarmalani & Sahinidis 2002](https://doi.org/10.1007/978-1-4757-3532-1), *Convexification and Global Optimization in Continuous and Mixed-Integer Nonlinear Programming*; [Ryoo & Sahinidis 1996](https://doi.org/10.1007/bf00138689), *A branch-and-reduce approach to global optimization*; [Smith & Pantelides 1999](https://doi.org/10.1016/s0098-1354(98)00286-5), *A symbolic reformulation/spatial branch-and-bound algorithm for the global optimisation of nonconvex MINLPs*


### Piecewise-Linear Envelopes and Big-$M$ Disjunctive Segment Activation

`PaperLib.Optimization.GlobalOptimization.SpatialBranchAndBound.PiecewiseEnvelope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GlobalOptimization/SpatialBranchAndBound/PiecewiseEnvelope.lean) · 26 public theorems · 7 definitions · 864 lines

Curvature-aware piecewise-linear envelopes over breakpoint partitions and Big-$M$ disjunctive segment-activation encodings on `ℝ` (`PaperLib.Optimization.GlobalOptimization.SpatialBranchAndBound.PiecewiseEnvelope`):

1. **Piecewise-linear envelopes**: `PaperLib.Optimization.segPWLLower`, `PaperLib.Optimization.segPWLUpper`, `PaperLib.Optimization.pwlLower`, `PaperLib.Optimization.pwlUpper`, segment continuity, endpoint agreement at interior breakpoints, continuity on `[P.left, P.right]`, envelope validity, monotone box-tightness, and uniform $O(\Delta(P))$ gap estimates.
2. **Big-$M$ disjunctive segment activation**: `PaperLib.Optimization.segMaxAffine`, `PaperLib.Optimization.segMinAffine`, `PaperLib.Optimization.IsSegmentActivationFeasible`, unconditional soundness, and sufficient/uniform Big-$M$ completeness.

**Main declarations**

- `PaperLib.Optimization.segPWLLower`, `PaperLib.Optimization.segPWLUpper`, `PaperLib.Optimization.pwlLower`, `PaperLib.Optimization.pwlUpper`, `PaperLib.Optimization.pwlLower_eq_segPWLLower_of_mem_segIcc`, `PaperLib.Optimization.pwlUpper_eq_segPWLUpper_of_mem_segIcc`, `PaperLib.Optimization.continuousOn_pwlLower`, `PaperLib.Optimization.continuousOn_pwlUpper`, `PaperLib.Optimization.pwlLower_le`, `PaperLib.Optimization.le_pwlUpper`, `PaperLib.Optimization.pwl_boxTightness`, `PaperLib.Optimization.pwlUpper_sub_pwlLower_le`, `PaperLib.Optimization.sSup_pwlUpper_sub_pwlLower_le`.
- `PaperLib.Optimization.segMaxAffine`, `PaperLib.Optimization.segMinAffine`, `PaperLib.Optimization.continuous_segMaxAffine`, `PaperLib.Optimization.continuous_segMinAffine`, `PaperLib.Optimization.IsSegmentActivationFeasible`, `PaperLib.Optimization.IsSegmentActivationFeasible.existsUnique_active`, `PaperLib.Optimization.isSegmentActivationFeasible_of_sufficient_bigM`, `PaperLib.Optimization.isSegmentActivationFeasible_of_uniform_bigM`.

**Sources**: [Tawarmalani & Sahinidis 2002](https://doi.org/10.1007/978-1-4757-3532-1), *Convexification and Global Optimization in Continuous and Mixed-Integer Nonlinear Programming*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Vielma, Ahmed & Nemhauser 2009](https://doi.org/10.1287/opre.1090.0721), *Mixed-Integer Models for Nonseparable Piecewise-Linear Optimization: Unifying Framework and Extensions*; [McCormick 1976](https://doi.org/10.1007/bf01580665), *Computability of global solutions to factorable nonconvex programs: Part I — Convex underestimating problems*; [Smith & Pantelides 1999](https://doi.org/10.1016/s0098-1354(98)00286-5), *A symbolic reformulation/spatial branch-and-bound algorithm for the global optimisation of nonconvex MINLPs*


### Zebra Optimization Algorithm and Block Coordinate Ascent

`PaperLib.Optimization.GlobalOptimization.ZebraOptimization.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GlobalOptimization/ZebraOptimization/Basic.lean) · 70 public theorems · 13 definitions · 926 lines

Flags: 1 formalization caveat

Reusable optimization infrastructure for the Zebra Optimization Algorithm (ZOA) and alternating two-block coordinate ascent over finite nonempty linearly ordered ensembles `ι` and real vector and normed spaces `E`:

1. **Schedules and states**: `PaperLib.Optimization.ZebraOptimization.ZebraCoeffs`, `PaperLib.Optimization.ZebraOptimization.IsAdmissibleSchedule`, and `PaperLib.Optimization.ZebraOptimization.ZebraState`.
2. **Phase 1 foraging and Phase 2 predator-defense operators**: `PaperLib.Optimization.ZebraOptimization.foragingUpdate`, `PaperLib.Optimization.ZebraOptimization.foragingUpdate_eq_add_smul`, `PaperLib.Optimization.ZebraOptimization.norm_foragingUpdate_le`, `PaperLib.Optimization.ZebraOptimization.norm_foragingUpdate_le_add_of_admissible`, `PaperLib.Optimization.ZebraOptimization.defenseUpdate`, `PaperLib.Optimization.ZebraOptimization.defenseUpdate_eq_self_of_iter_eq`, `PaperLib.Optimization.ZebraOptimization.norm_defenseUpdate_le_of_le_half`, and `PaperLib.Optimization.ZebraOptimization.norm_defenseUpdate_le_of_half_lt`.
3. **Canonical pioneer selection, feasible greedy updates, and population trajectories**: `PaperLib.Optimization.ZebraOptimization.bestZebraIdx`, `PaperLib.Optimization.ZebraOptimization.greedyMaximize`, `PaperLib.Optimization.ZebraOptimization.zebraInit`, `PaperLib.Optimization.ZebraOptimization.zebraStep`, `PaperLib.Optimization.ZebraOptimization.zebraTrajectory`, monotone ascent of pioneer and individual objectives, persistent feasibility, `ciSup` convergence (`PaperLib.Optimization.ZebraOptimization.tendsto_f_zebraTrajectory_pioneer`), and vanishing consecutive increments (`PaperLib.Optimization.ZebraOptimization.exists_zebraTrajectory_diff_le`).
4. **Alternating two-block coordinate ascent and concrete witnesses**: `PaperLib.Optimization.ZebraOptimization.bcdTrajectory`, monotone ascent, persistent feasibility, `ciSup` convergence (`PaperLib.Optimization.ZebraOptimization.tendsto_f_bcdTrajectory`), vanishing increments (`PaperLib.Optimization.ZebraOptimization.exists_bcdTrajectory_diff_le`), `PaperLib.Optimization.ZebraOptimization.foragingUpdate_unitInterval_escape`, `PaperLib.Optimization.ZebraOptimization.sampleZebraCoeffs`, and `PaperLib.Optimization.ZebraOptimization.coupledBlockLocalMax_lt_globalMax`.

**Main declarations**

- `PaperLib.Optimization.ZebraOptimization.ZebraCoeffs`, `PaperLib.Optimization.ZebraOptimization.IsAdmissibleSchedule`, `PaperLib.Optimization.ZebraOptimization.isAdmissibleSchedule_def`, `PaperLib.Optimization.ZebraOptimization.isAdmissibleSchedule_iff`, `PaperLib.Optimization.ZebraOptimization.ZebraState`.
- `PaperLib.Optimization.ZebraOptimization.foragingUpdate`, `PaperLib.Optimization.ZebraOptimization.foragingUpdate_def`, `PaperLib.Optimization.ZebraOptimization.foragingUpdate_eq_add_smul`, `PaperLib.Optimization.ZebraOptimization.foragingUpdate_zero_rand`, `PaperLib.Optimization.ZebraOptimization.foragingUpdate_self_one`, `PaperLib.Optimization.ZebraOptimization.norm_foragingUpdate_le`, `PaperLib.Optimization.ZebraOptimization.norm_foragingUpdate_le_add_of_admissible`.
- `PaperLib.Optimization.ZebraOptimization.defenseUpdate`, `PaperLib.Optimization.ZebraOptimization.defenseUpdate_def`, `PaperLib.Optimization.ZebraOptimization.defenseUpdate_of_le_half`, `PaperLib.Optimization.ZebraOptimization.defenseUpdate_of_half_lt`, `PaperLib.Optimization.ZebraOptimization.defenseUpdate_eq_self_of_iter_eq`, `PaperLib.Optimization.ZebraOptimization.norm_defenseUpdate_le_of_le_half`, `PaperLib.Optimization.ZebraOptimization.norm_defenseUpdate_le_of_half_lt`.
- `PaperLib.Optimization.ZebraOptimization.bestZebraIdx`, `PaperLib.Optimization.ZebraOptimization.f_bestZebraIdx_eq_sup'`, `PaperLib.Optimization.ZebraOptimization.le_f_bestZebraIdx`, `PaperLib.Optimization.ZebraOptimization.bestZebraIdx_eq_iff`, `PaperLib.Optimization.ZebraOptimization.greedyMaximize`, `PaperLib.Optimization.ZebraOptimization.greedyMaximize_def`, `PaperLib.Optimization.ZebraOptimization.f_le_f_greedyMaximize`, `PaperLib.Optimization.ZebraOptimization.feasible_greedyMaximize`, `PaperLib.Optimization.ZebraOptimization.zebraInit`, `PaperLib.Optimization.ZebraOptimization.zebraStep`, `PaperLib.Optimization.ZebraOptimization.zebraTrajectory`, `PaperLib.Optimization.ZebraOptimization.f_zebraTrajectory_pioneer_monotone`, `PaperLib.Optimization.ZebraOptimization.f_zebraTrajectory_pop_monotone`, `PaperLib.Optimization.ZebraOptimization.zebraTrajectory_feasible`, `PaperLib.Optimization.ZebraOptimization.tendsto_f_zebraTrajectory_pioneer`, `PaperLib.Optimization.ZebraOptimization.exists_zebraTrajectory_diff_le`.
- `PaperLib.Optimization.ZebraOptimization.bcdTrajectory`, `PaperLib.Optimization.ZebraOptimization.f_bcdTrajectory_monotone`, `PaperLib.Optimization.ZebraOptimization.bcdTrajectory_feasible`, `PaperLib.Optimization.ZebraOptimization.tendsto_f_bcdTrajectory`, `PaperLib.Optimization.ZebraOptimization.exists_bcdTrajectory_diff_le`, `PaperLib.Optimization.ZebraOptimization.foragingUpdate_unitInterval_escape`, `PaperLib.Optimization.ZebraOptimization.sampleZebraCoeffs`, `PaperLib.Optimization.ZebraOptimization.isAdmissibleSchedule_sampleZebraCoeffs`, `PaperLib.Optimization.ZebraOptimization.coupledBlockObj`, `PaperLib.Optimization.ZebraOptimization.coupledBlockLocalMax_lt_globalMax`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Optimization.GlobalOptimization.ZebraOptimization.Basic` covering population foraging and predator-defense operators of the Zebra Optimization Algorithm and monotone alternating two-block coordinate ascent. (70 declarations; Mohapatra & Mohapatra 2023; Tseng 2001; Xu & Yin 2013)

**Sources**: [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Mohapatra & Mohapatra 2023](https://doi.org/10.1038/s41598-023-31876-2), *American zebra optimization algorithm for global optimization problems*; [Tseng 2001](https://doi.org/10.1023/a:1017501703105), *Convergence of a Block Coordinate Descent Method for Nondifferentiable Minimization*; [Xu & Yin 2013](https://doi.org/10.1137/120887795), *A Block Coordinate Descent Method for Regularized Multiconvex Optimization with Applications to Nonnegative Tensor Factorization and Completion*


