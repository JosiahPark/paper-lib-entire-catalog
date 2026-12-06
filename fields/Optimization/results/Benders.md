# Benders

Area `PaperLib.Optimization.Benders` of DeepMind's PaperLib: 9 modules, 346 public theorems, 62 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 49 | Generalized Benders Decomposition, Infimal Value Convexity, and Capital Recovery |
| `IntegerLShaped` | 38 | Integer L-Shaped Cuts, Monotone Cuts, and Finite Cutting-Plane Termination |
| `LogicBenders` | 70 | Logic-Based Benders Decomposition and Finite-Domain Convergence |
| `MagnantiWong` | 49 | Copy-Variable Lagrangian Cuts, Magnanti–Wong Core-Point Cuts, and Strengthened Dominance |
| `ParetoCut` | 58 | Pareto-Optimal Benders Cuts, Zero-Support Strengthening, and Extreme-Point Attainment |
| `PolyhedralCuts` | 11 | Line-Free Polyhedral Vertices and Benders Optimality Cuts |
| `PolyhedralDual` | 36 | Polyhedral Dual Decomposition and Finite LP Benders Convergence |
| `PolyhedralMasterAttainment` | 13 | Polyhedral and Compact Master Problem Attainment |
| `RecourseRegularity` | 22 | Parametric Inequality-Form LP Recourse Continuity and Lipschitz Regularity |

### Generalized Benders Decomposition, Infimal Value Convexity, and Capital Recovery

`PaperLib.Optimization.Benders.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Benders/Basic.lean) · 49 public theorems · 11 definitions · 761 lines

Reusable optimization infrastructure over `ℝ` under standard Lean axioms:

1. **General relaxation bounding**: monotonicity of infimal objective values under feasible-set enlargement and exactness when a relaxation minimizer lies in the original feasible set.
2. **Convexity of infimal value (recourse / marginal value) functions**: projection convexity of jointly convex feasible sets, convexity of the partial minimization function `infimalValue C f x = sInf ((fun y ↦ f (x, y)) '' {y | (x, y) ∈ C})`, and supporting affine optimality cuts.
3. **Generalized Benders decomposition (Geoffrion 1972)**: scenario-weighted recourse aggregation, Benders optimality cut validity (`IsBendersCut`, `IsBendersCutFamily`), master relaxation feasibility and lower bounds, cut-monotone tightening, upper-bound incumbent updates, exactness on tight cuts, and $\varepsilon$-optimality termination bridged directly to `Optimization.relativeOptimalityGap` from `PaperLib.Optimization.IntegerProgramming.BlockFixing`.
4. **Capital recovery factor and present-value annuity amortization**: positivity, lower bound by the discount rate, the present-value annuity identity, lifetime antitonicity, and amortized per-period investment cost.
5. **Non-vacuity and sharpness witnesses**: nontrivial one-dimensional Benders cut tightening and exactness witnesses, and a nonconvex-domain counterexample showing convexity of `C` is essential for convexity of `infimalValue C f`.

**Main declarations**

- **General relaxation bounding**: `PaperLib.Optimization.csInf_le_csInf_of_relaxation`, `PaperLib.Optimization.isMinOn_of_relaxation_exact`, `PaperLib.Optimization.sInf_eq_of_relaxation_exact`, `PaperLib.Optimization.sInf_eq_value_of_isMinOn`.
- **Infimal value functions & supporting cuts**: `PaperLib.Optimization.infimalValue`, `PaperLib.Optimization.infimalValue_apply`, `PaperLib.Optimization.infimalValue_le`, `PaperLib.Optimization.le_infimalValue`, `PaperLib.Optimization.convex_fst_image_of_convex`, `PaperLib.Optimization.convexOn_infimalValue`, `PaperLib.Optimization.supportingAffine_exact`.
- **Generalized Benders decomposition**: `PaperLib.Optimization.weightedRecourse`, `PaperLib.Optimization.weightedRecourse_apply`, `PaperLib.Optimization.weightedRecourse_add`, `PaperLib.Optimization.weightedRecourse_smul_weight`, `PaperLib.Optimization.weightedRecourse_mono`, `PaperLib.Optimization.convexOn_weightedRecourse`, `PaperLib.Optimization.IsBendersCut`, `PaperLib.Optimization.isBendersCut_iff`, `PaperLib.Optimization.IsBendersCutFamily`, `PaperLib.Optimization.isBendersCutFamily_iff`, `PaperLib.Optimization.BendersMasterFeasible`, `PaperLib.Optimization.bendersMasterFeasible_iff`, `PaperLib.Optimization.bendersMasterObj`, `PaperLib.Optimization.bendersMasterObj_apply`, `PaperLib.Optimization.bendersMasterFeasibleSet`, `PaperLib.Optimization.mem_bendersMasterFeasibleSet_iff`, `PaperLib.Optimization.bendersMasterLowerBound`, `PaperLib.Optimization.bendersMasterLowerBound_apply`, `PaperLib.Optimization.bendersMasterFeasible_self`, `PaperLib.Optimization.isMinOn_bendersMaster_le_true_obj`, `PaperLib.Optimization.bendersMasterLowerBound_le_true_obj`, `PaperLib.Optimization.bendersMasterLowerBound_le_sInf_true_obj`, `PaperLib.Optimization.bendersMasterLowerBound_mono_cuts`, `PaperLib.Optimization.bendersMasterLowerBound_le_of_insert_cut`, `PaperLib.Optimization.bendersUpperBoundUpdate`, `PaperLib.Optimization.bendersUpperBoundUpdate_apply`, `PaperLib.Optimization.relativeOptimalityGap_eq_one_sub_div`, `PaperLib.Optimization.eps_optimal_of_relativeOptimalityGap_le`, `PaperLib.Optimization.benders_exact_of_tight_cut`.
- **Capital recovery & annuity amortization**: `PaperLib.Optimization.capitalRecoveryFactor`, `PaperLib.Optimization.capitalRecoveryFactor_apply`, `PaperLib.Optimization.one_lt_one_add_pow`, `PaperLib.Optimization.capitalRecoveryFactor_pos`, `PaperLib.Optimization.lt_capitalRecoveryFactor`, `PaperLib.Optimization.sum_capitalRecoveryFactor_discounted`, `PaperLib.Optimization.capitalRecoveryFactor_antitone_lifetime`, `PaperLib.Optimization.amortizedPeriodCost`, `PaperLib.Optimization.amortizedPeriodCost_apply`, `PaperLib.Optimization.amortizedPeriodCost_zero`, `PaperLib.Optimization.amortizedPeriodCost_add`, `PaperLib.Optimization.amortizedPeriodCost_smul`, `PaperLib.Optimization.amortizedPeriodCost_nonneg`, `PaperLib.Optimization.amortizedPeriodCost_mono_budget`, `PaperLib.Optimization.amortizedPeriodCost_strictMono_budget`.
- **Non-vacuity & sharpness witnesses**: `PaperLib.Optimization.exists_nontrivial_isBendersCut`, `PaperLib.Optimization.exists_nontrivial_not_isBendersCut`, `PaperLib.Optimization.exists_nontrivial_benders_cut_strict_improvement`, `PaperLib.Optimization.exists_nontrivial_benders_tight_cut_exact`, `PaperLib.Optimization.exists_nonconvex_infimalValue_not_convexOn`.

**Literature-linked results**

- *theorem, exact match* — Infimal value functions, weighted recourse, Benders cut families, master lower bounds, and capital recovery factors. (6 declarations; Geoffrion 1972; Benders 1962)
- *theorem, exact match* — Relaxation monotonicity, optimality of exact relaxations, and convexity of the infimal value function. (6 declarations; Geoffrion 1972; Rockafellar 1970)

**Sources**: [Birge & Louveaux 2011](https://doi.org/10.1007/978-1-4614-0237-4), *Introduction to Stochastic Programming*; [Rahmaniani, Crainic, Gendreau & Rei 2016](https://doi.org/10.1016/j.ejor.2016.12.005), *The Benders decomposition algorithm: A literature review*; [Geoffrion 1972](https://doi.org/10.1007/bf00934810), *Generalized Benders decomposition*; [Benders 1962](https://doi.org/10.1007/bf01386316), *Partitioning procedures for solving mixed-variables programming problems*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*


### Integer L-Shaped Cuts, Monotone Cuts, and Finite Cutting-Plane Termination

`PaperLib.Optimization.Benders.IntegerLShaped` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Benders/IntegerLShaped.lean) · 38 public theorems · 5 definitions · 701 lines

Optimization infrastructure over `ℝ` for binary two-stage integer L-shaped methods (Laporte–Louveaux 1993) and finite cutting-plane convergence:

1. **Binary Hamming gap & directional exclusion sums**: `binaryHammingDist`, `binaryUpperExclusionSum`, and `binaryLowerExclusionSum` on `ι → ℝ` (`[Fintype ι]`), establishing nonnegativity on `[0, 1]^ι`, exact zero characterization, Balas binary no-good and dominance exclusion thresholds (`1 ≤ ...`), and the exact partition identity `binaryUpperExclusionSum w₀ w + binaryLowerExclusionSum w₀ w = binaryHammingDist w₀ w`.
2. **Laporte–Louveaux integer L-shaped & monotone optimality cuts**: `integerOptimalityCut` and `monotoneOptimalityCut`, exactness at `w₀`, strict cut dominance `integerOptimalityCut ≤ monotoneOptimalityCut` on `[0, 1]^ι`, and Benders cut validity (`IsBendersCut`) for general bounded binary recourse and antitone binary recourse.
3. **Finite convergence of binary integer L-shaped loops**: finiteness of `{w : ι → ℝ | IsBinaryVec w}`, the cardinality bound `≤ 2 ^ Fintype.card ι`, and finite termination with global optimality certifying non-repetition of non-terminal iterates (`integerLShaped_finite_termination`).
4. **Finite polyhedral extreme points & abstract cutting-plane termination**: finiteness of `Set.extremePoints ℝ (A.halfspacePolyhedron b)` via active-constraint injectivity, finiteness over finite unions of half-space polyhedra, and finite termination of abstract cutting-plane loops over any finite cut pool (`cuttingPlane_finite_termination`).
5. **Non-vacuity & sharpness witnesses on `Fin 2 → ℝ`**: positive and negative witnesses for `one_le_binaryHammingDist_iff` and `one_le_binaryUpperExclusionSum_iff`, strict dominance of the monotone cut over the integer L-shaped cut, and a concrete 2D polyhedron `extremePoints` witness.

**Main declarations**

- **Binary Hamming & exclusion sums**: `binaryHammingDist`, `binaryHammingDist_def`, `binaryHammingDist_apply`, `binaryHammingDist_self_of_isBinaryVec`, `binaryHammingDist_nonneg`, `binaryHammingDist_eq_zero_iff`, `one_le_binaryHammingDist_iff`, `binaryUpperExclusionSum`, `binaryUpperExclusionSum_def`, `binaryUpperExclusionSum_apply`, `binaryUpperExclusionSum_nonneg`, `one_le_binaryUpperExclusionSum_iff`, `binaryUpperExclusionSum_le_binaryHammingDist`, `binaryLowerExclusionSum`, `binaryLowerExclusionSum_def`, `binaryLowerExclusionSum_apply`, `binaryLowerExclusionSum_nonneg`, `one_le_binaryLowerExclusionSum_iff`, `binaryLowerExclusionSum_le_binaryHammingDist`, `binaryUpperExclusionSum_add_lowerExclusionSum_eq`.
- **Integer L-shaped & monotone optimality cuts**: `integerOptimalityCut`, `integerOptimalityCut_def`, `integerOptimalityCut_apply`, `integerOptimalityCut_self`, `integerOptimalityCut_le_of_ne`, `isBendersCut_integerOptimalityCut`, `monotoneOptimalityCut`, `monotoneOptimalityCut_def`, `monotoneOptimalityCut_apply`, `monotoneOptimalityCut_self`, `integerOptimalityCut_le_monotoneOptimalityCut`, `isBendersCut_monotoneOptimalityCut`.
- **Finite binary L-shaped convergence**: `finite_isBinaryVec`, `ncard_isBinaryVec_le`, `integerLShaped_finite_termination`.
- **Finite polyhedral vertices & cutting-plane termination**: `finite_extremePoints_halfspacePolyhedron`, `finite_extremePoints_iUnion_halfspacePolyhedron`, `cuttingPlane_finite_termination`.
- **Non-vacuity & sharpness witnesses**: `exists_nontrivial_one_le_binaryHammingDist_pos_neg`, `exists_nontrivial_one_le_binaryUpperExclusionSum_pos_neg`, `exists_nontrivial_integerOptimalityCut_lt_monotoneOptimalityCut`, `exists_nontrivial_extremePoints_halfspacePolyhedron`.

**Sources**: [Birge & Louveaux 2011](https://doi.org/10.1007/978-1-4614-0237-4), *Introduction to Stochastic Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Laporte & Louveaux 1993](https://doi.org/10.1016/0167-6377(93)90002-x), *The integer L-shaped method for stochastic integer programs with complete recourse*


### Logic-Based Benders Decomposition and Finite-Domain Convergence

`PaperLib.Optimization.Benders.LogicBenders` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Benders/LogicBenders.lean) · 70 public theorems · 15 definitions · 1,021 lines

Reusable optimization infrastructure over `ℝ` for Hooker–Ottosson (2003) Logic-Based Benders Decomposition (LBBD) of two-group discrete and hybrid constraint-scheduling problems:

1. **Two-group problem $\mathcal{P}$, master relaxation $\mathcal{M}$, and subproblem $\mathcal{S}(\bar{x})$**: joint feasibility `IsLBBDFullFeasible`, separable objective `lbbdFullObj`, optimal value `lbbdFullOpt`, initial epigraph master relaxation `IsLBBDMasterFeasible` / `lbbdMasterOpt`, and trial-restricted subproblem `IsLBBDSubFeasible` / `lbbdSubOpt` bridged to `PaperLib.Optimization.infimalValue`.
2. **Relaxation lower bound, subproblem upper bound, and optimality gap**: master feasibility of `(x, a x + b y)` under nonnegative second-stage costs, lower-bound validity of master minimizers and `lbbdMasterOpt`, upper-bound validity of `lbbdSubOpt`, and relative gap dominance via `Optimization.relativeOptimalityGap`.
3. **Logic optimality cuts, logic feasibility cuts, and cut-augmented master problems**: implication cuts `IsLogicOptCut` (including finite coordinate-agreement characterization), no-good cuts `IsLogicFeasCut`, soundness from subproblem lower bounds and subproblem infeasibility, cut-augmented master feasibility `IsLBBDMasterCutFeasible`, monotone lower-bound tightening under cut accumulation, and preservation of all jointly feasible solutions.
4. **Exact finite-domain LBBD convergence**: finite-time global convergence and non-repetition of non-terminal iterates for pure-optimality LBBD (`lbbd_finite_domain_convergence`) and general mixed feasible/infeasible LBBD (`lbbd_finite_domain_convergence_with_feasibility`), together with finite infeasibility-step bounds (`lbbd_infeasible_step_bound`).
5. **Concrete discrete LBBD witnesses**: explicit multi-step LBBD traces on `Fin 3` exhibiting strict lower-bound tightening across successive logic cuts and exact zero-gap termination.

**Main declarations**

- **Two-group partition**: `IsLBBDFullFeasible`, `isLBBDFullFeasible_def`, `isLBBDFullFeasible_iff`, `lbbdFullSet`, `lbbdFullObj`, `lbbdFullOpt`, `IsLBBDMasterFeasible`, `isLBBDMasterFeasible_def`, `isLBBDMasterFeasible_iff`, `lbbdMasterSet`, `lbbdMasterOpt`, `IsLBBDSubFeasible`, `isLBBDSubFeasible_def`, `isLBBDSubFeasible_iff`, `lbbdSubSet`, `lbbdSubOpt`, `isLBBDFullFeasible_iff_master_and_sub`, `lbbdSubOpt_eq_infimalValue`.
- **Bounds & optimality gap**: `mem_lbbdMasterSet_of_mem_lbbdFullSet`, `bddBelow_lbbdMasterSet_of_nonneg`, `bddBelow_lbbdFullObj_of_nonneg`, `isMinOn_lbbdMaster_le_full_obj`, `isMinOn_lbbdMaster_le_lbbdFullOpt`, `lbbdMasterOpt_le_lbbdFullOpt_of_bddBelow`, `lbbdMasterOpt_le_lbbdFullOpt`, `lbbdFullOpt_le_sub_obj`, `lbbdFullOpt_le_lbbdSubOpt`, `lbbdMasterOpt_le_lbbdFullOpt_le_lbbdSubOpt`, `relativeOptimalityGap_true_le_master`, `lbbd_relativeOptimalityGap_bounds`, `lbbd_zero_gap_exact`.
- **Logic cuts & cut-augmented master**: `IsLogicOptCut`, `isLogicOptCut_def`, `isLogicOptCut_iff`, `IsLogicFeasCut`, `isLogicFeasCut_def`, `isLogicFeasCut_iff`, `sum_ite_eq_card_iff_eq`, `isLogicOptCut_iff_sum_ite_eq_card`, `isLogicOptCut_of_subproblem_lb`, `isLogicOptCut_lbbdSubOpt`, `isLogicFeasCut_of_subproblem_empty`, `IsLBBDMasterCutFeasible`, `isLBBDMasterCutFeasible_def`, `isLBBDMasterCutFeasible_iff`, `lbbdMasterCutSet`, `lbbdMasterCutOpt`, `lbbdMasterCutSet_antitone`, `lbbdMasterCutOpt_mono_of_bddBelow`, `lbbdMasterCutOpt_mono`, `lbbdMasterCutOpt_le_insert_optCut`, `lbbdMasterCutOpt_le_insert_feasCut`, `isLBBDMasterCutFeasible_of_mem_lbbdFullSet`, `isLBBDMasterCutFeasible_range_of_mem_lbbdFullSet`, `isMinOn_lbbdMasterCut_le_full_obj`, `lbbdMasterCutOpt_le_lbbdFullOpt_of_bddBelow`, `lbbdMasterCutOpt_le_lbbdFullOpt`.
- **Finite-domain convergence**: `lbbd_finite_domain_convergence_with_feasibility`, `lbbd_finite_domain_convergence`, `lbbd_infeasible_step_bound`.
- **Discrete witnesses**: `exists_fin3_lbbd_trace_strict_tightening_and_exact`, `exists_fin3_lbbd_feasibility_and_optimality_trace`.

**Sources**: [Rahmaniani, Crainic, Gendreau & Rei 2016](https://doi.org/10.1016/j.ejor.2016.12.005), *The Benders decomposition algorithm: A literature review*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Hooker & Ottosson 2003](https://doi.org/10.1007/s10107-003-0375-9), *Logic-based Benders decomposition*


### Copy-Variable Lagrangian Cuts, Magnanti–Wong Core-Point Cuts, and Strengthened Dominance

`PaperLib.Optimization.Benders.MagnantiWong` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Benders/MagnantiWong.lean) · 49 public theorems · 9 definitions · 1,247 lines

Domain-agnostic optimization theory over `ℝ` for copy-constrained Benders decomposition, Lagrangian / strengthened optimality cuts (Zou–Ahmed–Sun 2019), Papadakos core-point updates (Papadakos 2008), and Magnanti–Wong secondary dual cuts (Magnanti–Wong 1981):

1. **Copy-variable subproblems, Lagrangian relaxation, and strengthened cuts**: `copySubproblemVal`, `copyLagrangianVal`, and `strengthenedAffineCut`, proving global Benders cut validity, exactness of binary-state fibers under convexification, closed-form Lagrangian exactness for pure binary copy variables, and zero Lagrangian duality gap at binary states for rational polyhedral mixed-integer subproblems via Meyer's mixed-integer hull theorem and affine Farkas duality.
2. **Papadakos convex-combination core-point updates**: `corePointUpdate`, preserving convex domains, unit-hypercube bounds, and strict open-hypercube interiority `(0, 1)^ι` for `0 ≤ lam < 1`.
3. **Copy-linked LP duality, Magnanti–Wong secondary cuts, and strengthened cut dominance**: `coreAffineCut`, `copyLPFeasibleSet`, `IsCopyLPDualFeasible`, `copyLPDualObj`, and `IsMagnantiWongDualOptimal`, establishing the fundamental weak-duality Lagrangian bound, Benders cut validity over arbitrary subsets of the LP relaxation, exactness of the LP dual objective at `yCore` with the shifted LP Lagrangian value, and single-block and scenario-weighted dominance of strengthened cuts over core-point LP cuts together with the exact strict-dominance characterization.
4. **Two-dimensional sharpness and non-vacuity witnesses**: explicit `Fin 2` copy-linked LP and mixed-binary subproblems certifying strict strengthened-cut dominance when the Lagrangian has a positive integrality gap, and equality when the LP relaxation admits both fractional and integer optimal solutions.

**Main declarations**

- **Copy-variable subproblems & Lagrangian cuts**: `copySubproblemVal`, `copySubproblemVal_def`, `copySubproblemVal_apply`, `copySubproblemVal_le`, `le_copySubproblemVal`, `copySubproblemVal_le_of_subset`, `copyLagrangianVal`, `copyLagrangianVal_def`, `copyLagrangianVal_apply`, `copyLagrangianVal_le`, `le_copyLagrangianVal`, `le_copyLagrangianVal_of_subset`, `strengthenedAffineCut`, `strengthenedAffineCut_def`, `strengthenedAffineCut_apply`, `strengthenedAffineCut_le_copySubproblemVal`, `isBendersCut_strengthenedAffineCut`, `convexHull_fiber_eq_of_isBinaryVec`, `sInf_convexHull_fiber_eq_of_isBinaryVec`, `sInf_convexHull_fiber_eq_of_isBinaryVec_of_convex_fiber`, `exists_convexOn_sInf_convexHull_fiber_lt`, `exists_multiplier_binaryCopy_exact`, `exists_multiplier_mixedIntCopy_exact`.
- **Papadakos core-point updates**: `corePointUpdate`, `corePointUpdate_def`, `corePointUpdate_apply`, `corePointUpdate_mem_of_convex`, `isUnitIntervalVec_corePointUpdate`, `mem_Ioo_corePointUpdate`, `mem_Ioo_corePointUpdate_half`.
- **Copy-linked LP duality & Magnanti–Wong dominance**: `coreAffineCut`, `coreAffineCut_def`, `coreAffineCut_apply`, `coreAffineCut_self`, `strengthenedAffineCut_sub_coreAffineCut`, `copyLPFeasibleSet`, `copyLPFeasibleSet_def`, `mem_copyLPFeasibleSet_iff`, `IsCopyLPDualFeasible`, `isCopyLPDualFeasible_def`, `isCopyLPDualFeasible_iff`, `copyLPDualObj`, `copyLPDualObj_def`, `copyLPDualObj_apply`, `coreAffineCut_copyLPDualObj_eq`, `copyLPDualObj_sub_le_lagrangian`, `copyLPDualObj_le_dotProduct`, `isBendersCut_coreAffineCut_of_subset`, `IsMagnantiWongDualOptimal`, `isMagnantiWongDualOptimal_def`, `isMagnantiWongDualOptimal_iff`, `magnantiWong_eq_copyLagrangianVal`, `coreAffineCut_le_strengthenedAffineCut`, `weightedRecourse_coreAffineCut_le_strengthenedAffineCut`, `weightedRecourse_coreAffineCut_le_strengthenedAffineCut_of_dualFeasible`, `weightedRecourse_coreAffineCut_lt_strengthenedAffineCut_iff`.
- **Base-case & sharpness witnesses**: `exists_nontrivial_coreAffineCut_lt_strengthenedAffineCut`, `exists_nontrivial_fractional_lpOpt_eq_strengthenedAffineCut`.

**Sources**: [Rahmaniani, Crainic, Gendreau & Rei 2016](https://doi.org/10.1016/j.ejor.2016.12.005), *The Benders decomposition algorithm: A literature review*; [Birge & Louveaux 2011](https://doi.org/10.1007/978-1-4614-0237-4), *Introduction to Stochastic Programming*; [Magnanti & Wong 1981](https://doi.org/10.1287/opre.29.3.464), *Accelerating Benders Decomposition: Algorithmic Enhancement and Model Selection Criteria*; [Zou, Ahmed & Sun 2018](https://doi.org/10.1007/s10107-018-1249-5), *Stochastic dual dynamic integer programming*; [Papadakos 2008](https://doi.org/10.1016/j.orl.2008.01.005), *Practical enhancements to the Magnanti–Wong method*


### Pareto-Optimal Benders Cuts, Zero-Support Strengthening, and Extreme-Point Attainment

`PaperLib.Optimization.Benders.ParetoCut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Benders/ParetoCut.lean) · 58 public theorems · 7 definitions · 996 lines

Reusable optimization infrastructure over `ℝ` for Benders cut selection, polyhedral subproblem attainment, and column-generation Lagrangian lower bounding:

1. **Linear-objective and extreme-point attainment on line-free half-space polyhedra**: equivalence between transposed standard-form LP dual feasibility/optimality and linear maximization over `Matrix.halfspacePolyhedron`, unconditional attainment under nonemptiness and boundedness above via `Matrix.farkas_affine` and strong LP duality, active-constraint purification to an extreme point on line-free polyhedra, and supremum/epigraph-infimum identities over extreme points.
2. **Magnanti–Wong (1981) Pareto-optimal Benders cuts and Cesàro core-point updates**: strict pointwise-and-strict dominance of cuts (`CutDominates`), Pareto-optimal cuts (`IsParetoOptimalCut`), algebraic relative-interior core points (`IsCorePoint`) with symmetric and finite uniform-barycenter constructors, the Magnanti–Wong core-point maximization theorem over full and tight affine cut families, and convex-hull-preserving Cesàro core-point averaging (`cesaroCoreUpdate`, `cesaroCoreSeq`).
3. **Zero-support (open–close) Benders cut strengthening**: invariance at a reference point off its active support (`zeroSupportEval_eq`), global cut tightening under nonnegative coefficients (`zeroSupportCut_le`, `zeroSupportCut_lt`), and strict `CutDominates` certification (`cutDominates_zeroSupport`).
4. **Desrosiers–Lübbecke column-generation pricing and Lagrangian lower bounds**: shifted block dual multipliers (`cgDualShift`), reduced-cost Lagrangian lower bounds (`cgLagrangianLowerBound`), dual feasibility of shifted multipliers, weak-duality master lower bounds, and zero-reduced-cost dual optimality (`cgPricingOptimality`).
5. **Non-vacuity and sharpness witnesses on `Fin 2 → ℝ` and `Fin 1 → ℝ`**: a two-dimensional degenerate Benders subproblem on `[0, 1]^2` where the Magnanti–Wong cut strictly dominates an alternative optimal cut, a two-dimensional zero-support strengthening witness, and a line-containing polyhedron showing sharpness of line-freeness for extreme-point attainment.

**Main declarations**

- **Polyhedral LP & extreme-point attainment**: `isDualFeasible_transpose_iff_mem_halfspacePolyhedron`, `isDualOptimal_transpose_iff_isMaxOn_halfspacePolyhedron`, `exists_isMaxOn_halfspacePolyhedron_of_bddAbove`, `exists_mem_extremePoints_halfspacePolyhedron_isMaxOn`, `exists_mem_extremePoints_halfspacePolyhedron_isMaxOn_of_bddAbove`, `sSup_halfspacePolyhedron_eq_sSup_extremePoints`, `sInf_epigraph_extremePoints_eq_sSup_halfspacePolyhedron`.
- **Pareto-optimal cuts & core points**: `CutDominates`, `cutDominates_def`, `cutDominates_iff`, `CutDominates.le`, `CutDominates.exists_lt`, `cutDominates_irrefl`, `CutDominates.asymm`, `CutDominates.trans`, `IsParetoOptimalCut`, `isParetoOptimalCut_def`, `isParetoOptimalCut_iff`, `IsParetoOptimalCut.mem`, `IsParetoOptimalCut.isBendersCut`, `IsParetoOptimalCut.not_cutDominates`, `IsCorePoint`, `isCorePoint_def`, `isCorePoint_iff`, `isCorePoint_of_sub_mem`, `isCorePoint_uniformBarycenter`, `lt_at_isCorePoint_of_cutDominates`, `isParetoOptimalCut_of_isCorePoint_max`, `isParetoOptimalCut_of_isCorePoint_tight_max`, `isParetoOptimalCut_dotProduct_of_isCorePoint_tight_max`.
- **Cesàro core-point updates**: `cesaroCoreUpdate`, `cesaroCoreUpdate_def`, `cesaroCoreUpdate_apply`, `cesaroCoreUpdate_zero`, `cesaroCoreUpdate_one`, `cesaroCoreUpdate_of_one_lt`, `cesaroCoreUpdate_mem_convexHull_of_mem`, `cesaroCoreUpdate_mem_convexHull`, `cesaroCoreSeq`, `cesaroCoreSeq_zero`, `cesaroCoreSeq_succ`, `cesaroCoreSeq_eq_barycenter`, `cesaroCoreSeq_mem_convexHull`.
- **Zero-support cut strengthening**: `zeroSupportEval_eq`, `zeroSupportCut_le`, `zeroSupportCut_lt`, `cutDominates_zeroSupport`.
- **Column-generation pricing & Lagrangian bounds**: `cgDualShift`, `cgDualShift_def`, `cgDualShift_apply`, `cgDualShift_le_penalty`, `cgDualShift_le_minReducedObj`, `cgLagrangianLowerBound`, `cgLagrangianLowerBound_def`, `cgLagrangianLowerBound_apply`, `cgLagrangianLowerBound_eq_min`, `cgLagrangianLowerBound_le_dualShift_obj`, `cgDualShift_dualFeasible`, `cgPricingOptimality`, `cgDualShift_le_primalObj`, `cgLagrangianLowerBound_le_primalObj`, `cgLagrangianLowerBound_le_sInf_primalObj`.
- **Non-vacuity & sharpness witnesses**: `exists_nontrivial_paretoOptimalCut_strictly_dominates`, `exists_nontrivial_zeroSupportCut_strict_improvement`, `exists_halfspacePolyhedron_not_lineFree_empty_extremePoints`.

**Sources**: [Rahmaniani, Crainic, Gendreau & Rei 2016](https://doi.org/10.1016/j.ejor.2016.12.005), *The Benders decomposition algorithm: A literature review*; [Bertsimas & Tsitsiklis 1997](https://openalex.org/W1762430620), *Introduction to Linear Optimization*; [Magnanti & Wong 1981](https://doi.org/10.1287/opre.29.3.464), *Accelerating Benders Decomposition: Algorithmic Enhancement and Model Selection Criteria*; [Papadakos 2008](https://doi.org/10.1016/j.orl.2008.01.005), *Practical enhancements to the Magnanti–Wong method*


### Line-Free Polyhedral Vertices and Benders Optimality Cuts

`PaperLib.Optimization.Benders.PolyhedralCuts` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Benders/PolyhedralCuts.lean) · 11 public theorems · 2 definitions · 418 lines

Optimization infrastructure over `ℝ` establishing extreme-point existence and linear objective attainment on unbounded line-free halfspace polyhedra, together with exact finite Benders optimality-cut equivalence for parameterized inequality-form linear programs:

1. **Line-free halfspace polyhedra**: `Optimization.IsLineFreePolyhedron`, active constraint sets `Optimization.activeConstraints`, coordinate-wise sufficiency criteria, and active-constraint-maximization existence of extreme points (`Optimization.exists_mem_extremePoints_of_isLineFree`).
2. **Exposed-face vertex attainment**: attainment of any attained linear objective maximum on a line-free halfspace polyhedron at an extreme point (`Optimization.exists_mem_extremePoints_isMaxOn_of_isLineFree`).
3. **Benders vertex-cut equivalence**: strong LP duality combined with line-free polyhedral vertex attainment, showing that the recourse value of a feasible bounded-below inequality LP is attained at a vertex of any line-free dual polyhedron (`Optimization.benders_vertex_attainment`) and characterizing the epigraph `recourseVal ≤ η` by the finite family of vertex Benders cuts (`Optimization.benders_vertex_cut_iff`).
4. **Non-vacuity and sharpness witnesses**: existence of a line-free polyhedron on `Fin 2 → ℝ` with extreme-point attainment (witnessed by the unbounded nonnegative orthant), and of a non-line-free halfspace with empty extreme-point set.

**Main declarations**

- `Optimization.IsLineFreePolyhedron`, `Optimization.isLineFreePolyhedron_def`, `Optimization.isLineFreePolyhedron_iff`, `Optimization.isLineFreePolyhedron_of_coord`, `Optimization.activeConstraints`, `Optimization.activeConstraints_def`, `Optimization.mem_activeConstraints_iff`, `Optimization.exists_mem_extremePoints_of_isLineFree`, `Optimization.exists_mem_extremePoints_isMaxOn_of_isLineFree`.
- `Optimization.benders_vertex_attainment`, `Optimization.benders_vertex_cut_iff`.
- `Optimization.exists_nontrivial_unbounded_lineFree_vertex_attainment`, `Optimization.exists_non_lineFree_empty_extremePoints`.

**Sources**: [Bertsimas & Tsitsiklis 1997](https://openalex.org/W1762430620), *Introduction to Linear Optimization*; [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*; [Benders 1962](https://doi.org/10.1007/bf01386316), *Partitioning procedures for solving mixed-variables programming problems*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*


### Polyhedral Dual Decomposition and Finite LP Benders Convergence

`PaperLib.Optimization.Benders.PolyhedralDual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Benders/PolyhedralDual.lean) · 36 public theorems · 7 definitions · 870 lines

Polyhedral decomposition of inequality-form linear programming duals and finite convergence of multi-scenario LP Benders decomposition with arbitrary master domains and monotone risk aggregators:

1. **Inequality-form dual polyhedron and Farkas recession cone**: `ineqDualPolyhedron M c` and `farkasRecessionCone M`, proving convexity, `farkasRecessionCone M = ineqDualPolyhedron M 0`, and conic closure under addition and nonnegative scalar multiplication.
2. **Minkowski–Weyl decomposition of the dual polyhedron**: finite generator pools `ineqDualVertices M c` and `farkasRayPool M` (depending only on `M`) over any linearly ordered field `K`, constructed via homogenized half-space cutting and cone-slice normalization so that `PointedCone.hull K (farkasRayPool M) = farkasRecessionCone M` and `ineqDualPolyhedron M c = convexHull K (ineqDualVertices M c) + farkasRecessionCone M`.
3. **Finite-pool Farkas feasibility and vertex optimality cuts**: primal feasibility equivalences via `farkasRecessionCone M` and `farkasRayPool M`, dual attainment on `ineqDualVertices M c` with strong LP duality, and validity/exactness of dual Benders cuts for `lpRecourseVal`.
4. **Finite convergence of multi-scenario LP Benders decomposition**: violated ray/vertex cut dichotomy on `lpRecourseFeasibleDom M b`, iteration bound `≤ ∑ ω, ((R ω).card + (V ω).card)`, and global optimality of converged iterates for coordinatewise-monotone master aggregators.
5. **Two-dimensional LP Benders and Farkas witness**: explicit `Fin 2` witness on `Set.Icc (0 : ℝ) 2` certifying interior minimization at `1 / 2` and Farkas ray separation.

**Main declarations**

- **Dual polyhedron & Farkas cone**: `ineqDualPolyhedron`, `ineqDualPolyhedron_def`, `mem_ineqDualPolyhedron_iff`, `convex_ineqDualPolyhedron`, `zero_mem_ineqDualPolyhedron_of_nonneg`, `farkasRecessionCone`, `farkasRecessionCone_def`, `mem_farkasRecessionCone_iff`, `farkasRecessionCone_eq_ineqDualPolyhedron_zero`, `zero_mem_farkasRecessionCone`, `add_mem_farkasRecessionCone`, `smul_mem_farkasRecessionCone`.
- **Minkowski–Weyl dual decomposition**: `homogenizedDualGenerators`, `homogenizedDualGenerators_def`, `ineqDualVertices`, `ineqDualVertices_def`, `farkasRayPool`, `farkasRayPool_def`, `ineqDualVertices_subset_ineqDualPolyhedron`, `farkasRayPool_subset_farkasRecessionCone`, `pointedCone_hull_farkasRayPool_eq`, `ineqDualPolyhedron_eq_convexHull_add_cone`, `ineqDualVertices_nonempty_of_nonempty`, `exists_finset_minkowski_weyl_ineqDualPolyhedron`.
- **Finite-pool Farkas & Benders LP cuts**: `exists_isIneqPrimalFeasible_iff_farkasRecessionCone`, `exists_isIneqPrimalFeasible_iff_farkasRayPool`, `not_exists_isIneqPrimalFeasible_iff_exists_farkasRayPool`, `exists_mem_ineqDualVertices_isIneqDualOptimal`, `lpRecourseVal`, `lpRecourseVal_def`, `lpRecourseVal_apply`, `exists_mem_ineqDualVertices_lpRecourseVal_eq`, `isBendersCut_ineqDual`, `ineqDual_cut_exact`.
- **Multi-scenario LP Benders finite convergence**: `lpRecourseFeasibleDom`, `lpRecourseFeasibleDom_def`, `mem_lpRecourseFeasibleDom_iff`, `lpBenders_violated_cut_dichotomy`, `lpBenders_finite_termination`, `lpBenders_finite_termination_canonical`, `lpBenders_global_optimality_of_monotone`, `lpBenders_global_optimality_cuts`.
- **Two-dimensional LP Benders witness**: `exists_nontrivial_polyhedral_lp_benders_witness`.

**Sources**: [Bertsimas & Tsitsiklis 1997](https://openalex.org/W1762430620), *Introduction to Linear Optimization*; [Birge & Louveaux 2011](https://doi.org/10.1007/978-1-4614-0237-4), *Introduction to Stochastic Programming*; [Benders 1962](https://doi.org/10.1007/bf01386316), *Partitioning procedures for solving mixed-variables programming problems*; [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*


### Polyhedral and Compact Master Problem Attainment

`PaperLib.Optimization.Benders.PolyhedralMasterAttainment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Benders/PolyhedralMasterAttainment.lean) · 13 public theorems · 0 definitions · 350 lines

Global minimizer existence for linear objectives over convex polyhedra, coupled polyhedral master-cut sets, compact intersections with closed constraints, and Benders lower-cut and budget-constrained cutting-plane master relaxations, with non-vacuity and sharpness witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`isConvexPolyhedron_iff_exists_halfspacePolyhedron`, `exists_isMinOn_dotProduct_halfspacePolyhedron`, `exists_isMinOn_dotProduct_of_isConvexPolyhedron`, `exists_isMinOn_prod_dotProduct_of_isConvexPolyhedron`, `exists_isMinOn_dotProduct_inter_isClosed_of_isCompact`, `exists_isMinOn_dotProduct_of_isBounded_isConvexPolyhedron`, `exists_isMinOn_dotProduct_inter_isClosed_of_isBounded_isConvexPolyhedron`, `exists_isMinOn_prod_dotProduct_lowerCut_of_isCompact`, `exists_isMinOn_prod_dotProduct_lowerCut_of_isBounded_isConvexPolyhedron`, `exists_isMinOn_prod_budget_cut_of_isCompact`, `exists_isMinOn_prod_budget_cut_of_isBounded_isConvexPolyhedron`, `exists_nontrivial_compact_master_attainment_witness`, `exists_nontrivial_unbounded_no_attainment_witness`

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Bertsimas & Tsitsiklis 1997](https://openalex.org/W1762430620), *Introduction to Linear Optimization*


### Parametric Inequality-Form LP Recourse Continuity and Lipschitz Regularity

`PaperLib.Optimization.Benders.RecourseRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Benders/RecourseRegularity.lean) · 22 public theorems · 6 definitions · 535 lines

Regularity of the parametric inequality-form linear programming recourse value function `lpRecourseVal M c b = sInf ((c ⬝ᵥ ·) '' {z | M *ᵥ z ≥ b ∧ z ≥ 0})` and its composition with an affine right-hand side map `x ↦ b₀ + B *ᵥ x` over `ℝ`, proved under standard Lean axioms:

1. **Feasible right-hand side domain**: `lpRecourseFeasibleRhs M` is a convex subset of `m → ℝ`.
2. **Vertex-supremum representation and convexity**: whenever `ineqDualPolyhedron M c` is nonempty, `lpRecourseVal M c b` equals the finite vertex supremum over `ineqDualVertices M c` on `lpRecourseFeasibleRhs M`, and `lpRecourseVal M c` is convex on `lpRecourseFeasibleRhs M`.
3. **Explicit Lipschitz bounds and continuity**: `dualVertLInfBound M c` and `dualVertL1Bound M c` give explicit $\ell_1$ and $\ell_\infty$ Lipschitz estimates on `lpRecourseFeasibleRhs M`, yielding `LipschitzOnWith (dualVertL1Bound M c) (lpRecourseVal M c) (lpRecourseFeasibleRhs M)` and `ContinuousOn (lpRecourseVal M c) (lpRecourseFeasibleRhs M)`.
4. **Affine composition regularity**: `affineRecourseVal M c a₀ d b₀ B` is convex, explicitly $\ell_1$-Lipschitz, and continuous on `affineRecourseFeasibleDom M b₀ B`.
5. **Non-vacuity and boundary discontinuity witness**: explicit `Fin 2` instance demonstrating non-constancy, Lipschitz continuity on `lpRecourseFeasibleRhs M`, and discontinuity at the feasibility boundary when extended outside the feasible domain by `sInf ∅ = 0`.

**Main declarations**

- **Feasible RHS domain**: `lpRecourseFeasibleRhs`, `lpRecourseFeasibleRhs_def`, `mem_lpRecourseFeasibleRhs_iff`, `convex_lpRecourseFeasibleRhs`.
- **Vertex-supremum formula & convexity**: `lpRecourseVal_eq_sup'_ineqDualVertices`, `convexOn_lpRecourseVal`.
- **Lipschitz bounds & continuity**: `dualVertLInfBound`, `dualVertLInfBound_def`, `dualVertLInfBound_apply`, `dualVertL1Bound`, `dualVertL1Bound_def`, `dualVertL1Bound_apply`, `abs_lpRecourseVal_sub_le_l1`, `abs_lpRecourseVal_sub_le_sup`, `lipschitzOnWith_lpRecourseVal`, `continuousOn_lpRecourseVal`.
- **Affine RHS composition**: `affineRecourseVal`, `affineRecourseVal_def`, `affineRecourseVal_apply`, `affineRecourseFeasibleDom`, `affineRecourseFeasibleDom_def`, `mem_affineRecourseFeasibleDom_iff`, `convex_affineRecourseFeasibleDom`, `abs_affineRecourseVal_sub_le_l1`, `continuousOn_affineRecourseVal`, `convexOn_affineRecourseVal`.
- **Non-vacuity & sharpness witness**: `exists_nontrivial_lpRecourseVal_lipschitz_and_boundary_discontinuity`.

**Sources**: [Birge & Louveaux 2011](https://doi.org/10.1007/978-1-4614-0237-4), *Introduction to Stochastic Programming*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Benders 1962](https://doi.org/10.1007/bf01386316), *Partitioning procedures for solving mixed-variables programming problems*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*


