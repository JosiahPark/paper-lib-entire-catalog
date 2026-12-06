# Scheduling

Area `PaperLib.Optimization.Scheduling` of DeepMind's PaperLib: 30 modules, 1,467 public theorems, 429 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BatchFeasibility` | 24 | Condotta Parallel-Batch Deadline Feasibility Algorithm |
| `CapacityWorkload` | 23 | Cumulative Resource Capacity, Parallel-Slot Coloring, and Workload Makespan Bounds |
| `EarlyWork` | 21 | Parallel-Machine Early Work Scheduling with a Common Due Date |
| `Interval` | 80 | Continuous-Time Interval Variables, CP Global Constraints, and Cumulative Coloring |
| `IntervalHelly` | 34 | One-Dimensional Helly Property for Half-Open Execution Intervals |
| `MakespanComplexity` | 45 | Computational Complexity of Uniform Parallel-Machine Makespan Scheduling |
| `Malleable` | 78 | Malleable Job Scheduling and Fractional Assignment LP Relaxations |
| `NoWait` | 60 | Unit-Processing-Time No-Wait Job-Shop Scheduling |
| `ParallelBatch` | 45 | Equal-Length Bounded Parallel-Batch Scheduling |
| `ParallelMachine` | 91 | Identical Parallel Machine Makespan Scheduling |
| `ParallelServer` | 45 | Parallel-Machine Interval Coloring and Shared-Server Scheduling |
| `Preemptive/Basic` | 38 | Continuous-Time Preemptive Single-Machine Schedules and Non-Intersecting Optima |
| `Preemptive/DiscreteReduction` | 4 | Discrete Unit-Slot Reduction and Divisibility Between Consecutive Executions |
| `Preemptive/EarliestDeadlineFirst` | 13 | Horn's Preemptive Unit-Slot Earliest Deadline First Algorithm |
| `Preemptive/IntegerPreemptions` | 11 | Integer-Preemption Theorem (Theorem 1) |
| `Preemptive/IntervalSplit` | 43 | Unit-Interval Refinement and Local Gap Accounting |
| `Preemptive/MonotonePreemptions` | 2 | Constructive Unit-Preemption Reduction for Monotone Objectives |
| `ReleaseDate` | 75 | Single-Machine Permutation Scheduling with Release Dates and Chain Precedences |
| `RouteTiming` | 77 | Fixed-Sequence Route Timing and Prefix-Bounded Waiting-Time Minimization |
| `Sequencing` | 112 | Immediate-Precedence Flow Conservation, General-Precedence Sequencing, and Subadditive Dominance |
| `SequentialSlot` | 77 | Sequential Fixed-Order Slot Scheduling and MILP Equivalence |
| `SingleMachine` | 107 | Single-Machine Non-Preemptive Permutation Scheduling |
| `StepComplexity` | 6 | Polynomial-Time Reduction and $\mathrm{NP}$-Completeness of Step-Deteriorating $\sum C_j$ |
| `StepDeterioration` | 120 | Single-Machine Step-Deteriorating Scheduling |
| `StepEncoding` | 54 | Binary `ArrayMachine` Arithmetic and `StepDetSymbol` Polynomial-Time Decoding |
| `StepReduction` | 4 | Cheng–Ding Paired-Job Reduction from Partition to Step-Deteriorating $\sum C_j$ |
| `StepVerification` | 2 | Polynomial-Time Certificate Verification for Step-Deteriorating Scheduling |
| `TimeWindow` | 88 | Time-Window Discretization, Big-$M$ Timing Constraints, and Transition Feasibility |
| `UniformMachine` | 40 | Uniform Parallel-Machine Makespan Scheduling |
| `WeightedCompletion` | 48 | Weighted Completion Time, Smith's Rule, and Eastman–Even–Isaacs Bounds |

### Condotta Parallel-Batch Deadline Feasibility Algorithm

`PaperLib.Optimization.Scheduling.BatchFeasibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Scheduling/BatchFeasibility.lean) · 24 public theorems · 22 definitions · 1,334 lines

Reusable Layer 3 algorithm and exact correctness theory for the Condotta–Knust–Shakhlevich (2010) deadline-feasibility procedure on a bounded single parallel-batching machine with equal batch processing times, release dates, and deadlines ($1 \mid p\text{-batch},\, b \le N,\, r_j,\, p_j = \delta,\, d_j \mid -$):

- **Forbidden intervals and dual boundary operators**: `Scheduling.InForbidden`, forward interval skipping `Scheduling.skipF`, backward deadline tightening `Scheduling.backF`, Galois adjunctions outside forbidden intervals (`Scheduling.skipF_le_iff_of_not_inForbidden`, `Scheduling.le_backF_iff_of_not_inForbidden`), and valid forbidden-interval invariants (`Scheduling.IsForbiddenIntervalValid`).
- **Batch bottleneck obstruction**: cardinality counting of full Earliest-Deadline-First (EDF) batches yields both valid forbidden intervals `(D - δ, R)` and direct infeasibility certificates.
- **Condotta feasibility algorithm**: `Scheduling.condottaFindFeasible` and iteration counter `Scheduling.condottaSteps`, proving full soundness (`Scheduling.condottaFindFeasible_spec`), completeness (`Scheduling.isSome_condottaFindFeasible_iff_exists_isDeadlineFeasible`), and the quadratic iteration bound `Scheduling.condottaSteps_le_sq` via strict reduction of surviving points in `Scheduling.canonicalGrid`.
- **Non-vacuity and sharpness witnesses**: concrete positive, infeasible, and interval-refining witnesses on `Fin 3` and `Fin 2`.

**Main declarations**

- `Scheduling.InForbidden`, `Scheduling.skipF`, `Scheduling.backF`, `Scheduling.bwdStep`, `Scheduling.IsForbiddenIntervalValid`.
- `Scheduling.condottaFindFeasible`, `Scheduling.condottaSteps`, `Scheduling.condottaFindFeasible_spec`, `Scheduling.isSome_condottaFindFeasible_iff_exists_isDeadlineFeasible`, `Scheduling.condottaSteps_le_sq`.

**Literature-linked results**

- *theorem, close match* — Soundness, completeness, and O(N^2) iteration bound for the bounded single-machine parallel-batch deadline feasibility algorithm. (4 declarations; Tian, Fu & Yuan 2014)

**Sources**: [Tian, Fu & Yuan 2014](https://doi.org/10.1007/s40305-014-0060-0), *Online Over Time Scheduling on Parallel-Batch Machines: A Survey*; [Horn 1974](https://doi.org/10.1002/nav.3800210113), *Some simple scheduling algorithms*


### Cumulative Resource Capacity, Parallel-Slot Coloring, and Workload Makespan Bounds

`PaperLib.Optimization.Scheduling.CapacityWorkload` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Scheduling/CapacityWorkload.lean) · 23 public theorems · 1 definitions · 563 lines

Reusable scheduling infrastructure building on `PaperLib.Optimization.Scheduling.IntervalHelly` for cumulative resource capacity feasibility `Scheduling.RespectsCapacity`, forbidden `(c + 1)`-subset separation characterizations, `c`-parallel-slot interval-graph coloring equivalence, and real cumulative workload lower bounds on makespan.

**Main declarations**

- **Cumulative capacity predicate**: `Scheduling.RespectsCapacity`, `Scheduling.respectsCapacity_def`, `Scheduling.respectsCapacity_iff`, `Scheduling.RespectsCapacity.mono_capacity`, `Scheduling.RespectsCapacity.mono_subset`, `Scheduling.respectsCapacity_empty`, and `Scheduling.respectsCapacity_of_card_le`.
- **Forbidden `(c + 1)`-subset characterizations**: `Scheduling.respectsCapacity_of_forall_card_succ`, `Scheduling.respectsCapacity_of_forall_card_succ_disjoint`, `Scheduling.respectsCapacity_iff_forall_card_succ_disjoint_of_pos`, `Scheduling.respectsCapacity_one_iff_disjoint`, `Scheduling.respectsCapacity_iff_forall_card_succ`, `Scheduling.respectsCapacity_iff_forall_card_succ_disjoint`, `Scheduling.respectsCapacity_one_iff`, and `Scheduling.respectsCapacity_zero_iff`.
- **Parallel-slot interval partitioning**: `Scheduling.respectsCapacity_of_slotAssign`, `Scheduling.exists_slotAssign_of_respectsCapacity`, and `Scheduling.respectsCapacity_iff_exists_slotAssign`.
- **Real cumulative workload makespan bounds**: `Scheduling.sum_procTime_le_capacity_mul_sub`, `Scheduling.sum_procTime_le_capacity_mul_makespan`, and `Scheduling.div_capacity_le_makespan`.
- **Concrete witnesses and sharpness counterexamples**: `Scheduling.respectsCapacity_fin3_witness`, `Scheduling.sharpness_zero_procTime_capacity`, and `Scheduling.sharpness_zero_capacity_disjoint`.

**Literature-linked results**

- *theorem, close match* — Forbidden (c + 1)-subset characterizations of cumulative capacity feasibility and the classical workload-over-capacity makespan lower bound. (4 declarations; Graham 1969)

**Sources**: [Graham 1969](https://doi.org/10.1137/0117039), *Bounds on Multiprocessing Timing Anomalies*; [Sousa & Wolsey 1992](https://doi.org/10.1007/bf01586059), *A time indexed formulation of non-preemptive single machine scheduling problems*


### Parallel-Machine Early Work Scheduling with a Common Due Date

`PaperLib.Optimization.Scheduling.EarlyWork` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Scheduling/EarlyWork.lean) · 21 public theorems · 4 definitions · 268 lines

Foundational theory for non-preemptive early work maximization on parallel machines with a common due date `d` (`P \mid d_j = d \mid \max(X)`): single-job early work `Scheduling.earlyWork d C p = min p (max 0 (d - (C - p)))`, cumulative early work along a non-preemptive single-machine job sequence without idle time, equivalence between the sum of per-job early works on a machine and the capped machine load `min (makespan p π) d`, total early work `Scheduling.parallelEarlyWork` across a finite parallel machine system, and the fundamental upper bound `min (∑ j, p j) (Fintype.card M • d)`.

**Main declarations**

- **Single-job early work**: `Scheduling.earlyWork`, `Scheduling.earlyWork_def`, `Scheduling.earlyWork_apply`, `Scheduling.earlyWork_eq_proc_of_le`, `Scheduling.earlyWork_eq_sub_of_lt_of_lt`, `Scheduling.earlyWork_eq_zero_of_le`, `Scheduling.earlyWork_nonneg`, `Scheduling.earlyWork_le_proc`, and `Scheduling.earlyWork_le_max_sub`.
- **Single-machine sequence early work**: `Scheduling.sequenceEarlyWorkAux`, `Scheduling.sequenceEarlyWork`, `Scheduling.sequenceEarlyWorkAux_nil`, `Scheduling.sequenceEarlyWorkAux_cons`, `Scheduling.sequenceEarlyWork_def`, `Scheduling.sequenceEarlyWork_nil`, `Scheduling.sequenceEarlyWork_cons`, `Scheduling.sequenceEarlyWorkAux_eq_min_makespanAux_sub`, and `Scheduling.sequenceEarlyWork_eq_min_makespan`.
- **Parallel-machine total early work**: `Scheduling.parallelEarlyWork`, `Scheduling.parallelEarlyWork_def`, `Scheduling.parallelEarlyWork_apply`, `Scheduling.parallelEarlyWork_nonneg`, `Scheduling.parallelEarlyWork_le_sum`, `Scheduling.parallelEarlyWork_le_card_nsmul`, and `Scheduling.parallelEarlyWork_le_min_sum_card_nsmul`.

**Literature-linked results**

- *theorem, close match* — Single-machine early-work identity min(d, makespan) and sharp parallel-machine upper bound min(sum p_j, m * d). (4 declarations; Sterna & Czerniachowska 2017)

**Sources**: [Sterna & Czerniachowska 2017](https://doi.org/10.1007/s10957-017-1147-7), *Polynomial Time Approximation Scheme for Two Parallel Machines Scheduling with a Common Due Date to Maximize Early Work*


### Continuous-Time Interval Variables, CP Global Constraints, and Cumulative Coloring

`PaperLib.Optimization.Scheduling.Interval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Scheduling/Interval.lean) · 80 public theorems · 13 definitions · 975 lines

Reusable constraint-based scheduling infrastructure over `ℝ` modeling continuous-time interval variables (`Scheduling.TimeInterval`), optional interval variables (`Option TimeInterval`), CP Optimizer global scheduling relations (`presenceOf`, `startAtEnd`, `endBeforeStart`, `alternative`, `noOverlap`), cumulative pulse resource constraints (`pulse`, `IsCumulativeFeasible`), horizon load bounds for pairwise disjoint and parallel-machine interval families, and greedy interval-graph subset coloring transforming integer-demand cumulative schedules into explicit disjoint worker-subset assignments.

**Main declarations**

- **Continuous-time intervals**: `Scheduling.TimeInterval`, `Scheduling.TimeInterval.duration`, `Scheduling.TimeInterval.toIco`, `Scheduling.TimeInterval.toIco_eq_empty_iff`, `Scheduling.TimeInterval.toIco_nonempty_iff`, `Scheduling.TimeInterval.ofStartDuration`, `Scheduling.TimeInterval.point`, `Scheduling.TimeInterval.shrinkRight`, `Scheduling.TimeInterval.finish_shrinkRight_le`, and `Scheduling.TimeInterval.toIco_shrinkRight_subset`.
- **Optional interval variables and CP global constraints**: `Scheduling.presenceOf`, `Scheduling.startAtEnd`, `Scheduling.startAtEnd_neg_iff`, `Scheduling.endBeforeStart`, `Scheduling.endBeforeStart_shrinkRight_left`, `Scheduling.alternative`, `Scheduling.alternative_some_unique`, `Scheduling.alternative_of_unique_choice`, `Scheduling.sum_presenceOf_of_alternative`, `Scheduling.noOverlap`, `Scheduling.disjoint_toIco_iff_of_pos`, `Scheduling.noOverlap_mono_subset`, and `Scheduling.noOverlap_shrinkRight`.
- **Pulse step functions and cumulative resource feasibility**: `Scheduling.pulse`, `Scheduling.pulse_nonneg`, `Scheduling.pulse_mono_subset`, `Scheduling.IsCumulativeFeasible`, `Scheduling.IsCumulativeFeasible.mono_cap`, `Scheduling.IsCumulativeFeasible.mono_height`, `Scheduling.IsCumulativeFeasible.mono_subset`, `Scheduling.IsCumulativeFeasible.shrinkRight`, and `Scheduling.isCumulativeFeasible_one_iff_noOverlap`.
- **Horizon load bounds and greedy cumulative subset coloring**: `Scheduling.sum_sub_le_of_pairwiseDisjoint_Ico`, `Scheduling.sum_duration_le_of_noOverlap`, `Scheduling.sum_duration_le_card_mul_of_stage_noOverlap`, `Scheduling.exists_worker_subsets_of_isCumulativeFeasible`, `Scheduling.isCumulativeFeasible_of_worker_subsets`, and `Scheduling.exists_worker_subsets_iff_isCumulativeFeasible`.
- **Non-vacuity and sharpness witnesses**: `Scheduling.disjoint_toIco_zero_duration_sharpness`, `Scheduling.interval_relations_positive_witness_fin2`, `Scheduling.noOverlap_load_tight_witness_fin2`, `Scheduling.noOverlap_load_violation_witness_fin2`, `Scheduling.cumulative_coloring_witness_fin3`, and `Scheduling.cumulative_coloring_sharpness_witness_fin2`.

**Literature-linked results**

- *theorem, close match* — Equivalence between cumulative resource feasibility of continuous-time intervals and existence of parallel worker-subset assignments (interval graph coloring). (3 declarations; Sousa & Wolsey 1992)

**Sources**: [Sousa & Wolsey 1992](https://doi.org/10.1007/bf01586059), *A time indexed formulation of non-preemptive single machine scheduling problems*; [Graham 1969](https://doi.org/10.1137/0117039), *Bounds on Multiprocessing Timing Anomalies*


### One-Dimensional Helly Property for Half-Open Execution Intervals

`PaperLib.Optimization.Scheduling.IntervalHelly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Scheduling/IntervalHelly.lean) · 34 public theorems · 3 definitions · 378 lines

Reusable scheduling infrastructure for half-open execution intervals `[s, s + p)` over linearly ordered additive structures (`ℕ`, `ℤ`, `ℚ`, `ℝ`, and abstract linearly ordered cancellative abelian monoids or groups), active operation sets, cumulative active load, and the constructive one-dimensional Helly intersection theorem with maximum start time as witness.

**Main declarations**

- **Execution intervals and pairwise separation**: `Scheduling.execInterval`, `Scheduling.execInterval_def`, `Scheduling.mem_execInterval_iff`, `Scheduling.disjoint_execInterval_of_le`, `Scheduling.lt_add_of_not_disjoint_execInterval`, `Scheduling.execInterval_eq_empty_of_nonpos`, `Scheduling.execInterval_zero`, `Scheduling.execInterval_nonempty_iff`, `Scheduling.start_mem_execInterval_of_pos`, `Scheduling.execInterval_eq_empty_iff`, `Scheduling.not_disjoint_execInterval_iff`, and `Scheduling.disjoint_execInterval_iff`.
- **Active set and cumulative active load**: `Scheduling.activeSet`, `Scheduling.activeSet_def`, `Scheduling.mem_activeSet_iff`, `Scheduling.mem_activeSet_iff_execInterval`, `Scheduling.activeSet_subset`, `Scheduling.activeSet_mono_subset`, `Scheduling.activeSet_empty`, `Scheduling.activeLoad`, `Scheduling.activeLoad_def`, `Scheduling.activeLoad_empty`, `Scheduling.activeLoad_mono_subset`, `Scheduling.activeLoad_le_card`, `Scheduling.activeLoad_eq_zero_iff`, `Scheduling.activeLoad_eq_zero_of_lt`, `Scheduling.activeLoad_eq_zero_of_ge`, and `Scheduling.activeLoad_congr`.
- **One-dimensional Helly property**: `Scheduling.mem_execInterval_sup'_of_pairwise_overlap`, `Scheduling.subset_activeSet_sup'_of_pairwise_overlap`, `Scheduling.card_le_activeLoad_sup'_of_pairwise_overlap`, `Scheduling.exists_mem_forall_execInterval_iff_pairwise`, `Scheduling.exists_mem_forall_execInterval_iff_lt_all`, `Scheduling.exists_mem_forall_execInterval_iff_lt`, and `Scheduling.exists_mem_forall_execInterval_iff_pairwise_ne`.
- **Concrete witnesses and sharpness counterexamples**: `Scheduling.helly_fin3_overlap_witness` and `Scheduling.sharpness_zero_procTime_disjoint_and_helly`.

**Literature-linked results**

- *theorem, close match* — Constructive one-dimensional Helly theorem for half-open execution intervals and active-load bound at the maximum start time. (4 declarations; Rockafellar 1970)

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*


### Computational Complexity of Uniform Parallel-Machine Makespan Scheduling

`PaperLib.Optimization.Scheduling.MakespanComplexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Scheduling/MakespanComplexity.lean) · 45 public theorems · 24 definitions · 1,499 lines

Exact combinatorial characterizations and complexity classification for deterministic uniform parallel-machine makespan scheduling ($Q \mid p_j = p \mid C_{\max}$, $P_2 \mid \mid C_{\max}$, and $Q \mid \mid C_{\max}$) built on `Scheduling.optimalUniformMakespan` and multi-stack Turing machine polynomial-time complexity (`Computability.InP`, `Computability.InNP`, `Computability.IsNPHard`, `Computability.IsNPComplete`).

**Main declarations**

- **Combinatorial makespan bridges**: `Scheduling.optimalUniformMakespan_le_iff`, `Scheduling.optimalUniformMakespan_const_proc_le_iff`, `Scheduling.optimalUniformMakespan_two_unit_eq_sum_sub_twoWayPartitionVal`, `Scheduling.optimalUniformMakespan_two_unit_le_half_sum_iff`, and `Scheduling.optimalUniformMakespan_two_unit_le_half_sum_iff_exists_finset`.
- **LSB-first binary division**: `Scheduling.binDiv`, `Scheduling.binVal_binDiv`, `Scheduling.length_binDiv_le`, and `Scheduling.computableInPolyTime_binDiv`.
- **Tractability of $Q \mid p_j = p \mid C_{\max}$**: `Scheduling.UniformIdenticalMakespanInstance`, `Scheduling.encodeUniformIdenticalMakespan`, `Scheduling.uniformIdenticalMakespanLanguage`, `Scheduling.mem_uniformIdenticalMakespanLanguage_iff_capacity_sum`, `Scheduling.inP_uniformIdenticalMakespanLanguage`, and `Scheduling.inP_eq_inNP_of_isNPHard_uniformIdenticalMakespan`.
- **Unconditional $\mathrm{NP}$-completeness of $P_2 \mid \mid C_{\max}$ and $Q \mid \mid C_{\max}$**: `Scheduling.UniformMakespanInstance`, `Scheduling.encodeUniformMakespan`, `Scheduling.uniformMakespanLanguage`, `Scheduling.twoIdenticalMakespanLanguage`, `Scheduling.partitionToUniformMakespan`, `Scheduling.inNP_uniformMakespanLanguage`, `Scheduling.inNP_twoIdenticalMakespanLanguage`, `Scheduling.isNPComplete_twoIdenticalMakespanLanguage`, `Scheduling.isNPComplete_uniformMakespanLanguage`, `Scheduling.inP_twoIdenticalMakespanLanguage_iff_eq`, `Scheduling.inP_uniformMakespanLanguage_iff_eq`, `Scheduling.uniformIdenticalMakespan_witness_separation`, and `Scheduling.uniformMakespan_witness_separation`.

**Literature-linked results**

- *theorem, close match* — NP-completeness of two-identical-machine and general uniform parallel-machine makespan scheduling via reduction from Partition. (5 declarations; Karp 2009)

**Sources**: [Karp 2009](https://doi.org/10.1007/978-3-540-68279-0_8), *Reducibility Among Combinatorial Problems*; [Graham 1969](https://doi.org/10.1137/0117039), *Bounds on Multiprocessing Timing Anomalies*


### Malleable Job Scheduling and Fractional Assignment LP Relaxations

`PaperLib.Optimization.Scheduling.Malleable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Scheduling/Malleable.lean) · 78 public theorems · 20 definitions · 968 lines

Flags: 1 formalization caveat

This module develops reusable continuous-time malleable job scheduling infrastructure over `ℝ` in `namespace Scheduling`. Each operation `o : Op` is assigned a nonempty subset of workers `Q : Finset ω` of cardinality at most `wMax o` and executes non-preemptively in unison across all workers in `Q` with duration `p o Q.card`. Under non-increasing processing times on `[1, wMax o]` and monotone (non-decreasing) total work `w * p o w`, a fractional worker-assignment linear program yields a valid lower bound on the makespan of every feasible malleable schedule, and its optimal value admits an exact closed-form expression attained by uniform worker allocation.

**Main declarations**

- **Processing-time properties and linear speedup**: `Scheduling.IsNonIncreasingOnCount`, `Scheduling.IsNonIncreasingProcTime`, `Scheduling.IsMonotoneWork`, `Scheduling.IsNonIncreasingSetProc`, `Scheduling.IsMonotoneSetWork`, subset-to-count bridge equivalences (`Scheduling.isNonIncreasingSetProc_card_iff`, `Scheduling.isNonIncreasingOnCount_iff_set_card_le`, `Scheduling.isMonotoneWork_on_card_iff_set_card_le`), and linear speedup profiles `Scheduling.linearSpeedup` and `Scheduling.linearSpeedupCount` with monotonicity theorems (`Scheduling.isNonIncreasingSetProc_linearSpeedup`, `Scheduling.isMonotoneSetWork_linearSpeedup`, `Scheduling.isNonIncreasingProcTime_linearSpeedupCount`, `Scheduling.isMonotoneWork_linearSpeedupCount`).
- **Malleable schedule carrier and fractional LP**: `Scheduling.MalleableSchedule`, per-worker interval-telescoping load bound `Scheduling.MalleableSchedule.sum_worker_load_le_cMax`, fractional LP feasibility predicate `Scheduling.IsMalleableLPFeasible`, feasible objective set `Scheduling.malleableLPObjSet`, and optimal LP value `Scheduling.malleableLPOpt`.
- **LP makespan lower bound and closed-form optimum**: induced fractional schedule assignment `Scheduling.MalleableSchedule.lpFraction`, feasibility theorem `Scheduling.MalleableSchedule.isMalleableLPFeasible_lpFraction`, general makespan lower bound `Scheduling.malleableLPOpt_le_cMax`, unconditional linear-speedup specialization `Scheduling.malleableLPOpt_linearSpeedupCount_le_cMax`, closed-form expression `Scheduling.malleableLPClosedForm`, uniform assignment `Scheduling.uniformMalleableAssignment`, and exact LP value identity `Scheduling.malleableLPOpt_eq_malleableLPClosedForm`.
- **Benchmark and hypothesis-sharpness witnesses**: tight positive multi-operation multi-worker witness `Scheduling.benchmarkMalleableSchedule` / `Scheduling.malleableLPOpt_benchmark_pos_and_tight`, worker-cap sharpness `Scheduling.sharpness_workers_card_le`, and monotone-work sharpness under superlinear speedup `Scheduling.sharpness_isMonotoneWork`.

**Literature-linked results**

- *theorem, close match* — Monotonicity of malleable processing times, tightness of the fractional LP relaxation benchmark, and sharpness of worker-cap and monotone-work hypotheses. (4 declarations; Graham 1969)

**Sources**: [Graham 1969](https://doi.org/10.1137/0117039), *Bounds on Multiprocessing Timing Anomalies*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Unit-Processing-Time No-Wait Job-Shop Scheduling

`PaperLib.Optimization.Scheduling.NoWait` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Scheduling/NoWait.lean) · 60 public theorems · 8 definitions · 814 lines

This module develops foundational theory for unit-processing-time no-wait job-shop scheduling ($J_m \mid p_{i, j} = 1, \mathrm{nwt} \mid C_{\max}$) over an arbitrary job index type `ι` and `m : ℕ` machines: discrete and continuous-time schedule predicates, pairwise offset compatibility, floor rounding from real-valued to integer schedules, time-reversal duality, machine-load and identical-route makespan bounds, closed-form optimal makespan for simple identical-route flow shops, and an injective finite-alphabet encoding of the canonical decision language compatible with `PaperLib.Computability.Complexity.KarpReduction`.

**Main declarations**

- **Schedule and makespan predicates**: `Scheduling.IsNoWaitNatSchedule`, `Scheduling.IsNoWaitRealSchedule`, `Scheduling.MeetsNatMakespan`, `Scheduling.MeetsRealMakespan`, `Scheduling.IsNoWaitOffset`, together with `_def`/`_iff` APIs, unit-interval disjointness equivalences `Scheduling.disjoint_Ico_unit_iff` and `Scheduling.disjoint_Ico_unit_iff_abs`, equivalence/shift invariances, and time-reversal duality (`Scheduling.exists_isNoWaitNatSchedule_reverse_iff`).
- **Real-to-integer floor rounding**: `Scheduling.IsNoWaitRealSchedule.floor`, `Scheduling.MeetsRealMakespan.floor`, `Scheduling.MeetsRealMakespan.floor_real`, `Scheduling.IsNoWaitNatSchedule.ofNatCast`, `Scheduling.MeetsNatMakespan.ofNatCast`, `Scheduling.exists_isNoWaitRealSchedule_iff_nat`, and `Scheduling.exists_isNoWaitRealSchedule_iff_nat_floor`.
- **Makespan bounds and identical-route flow shops**: `Scheduling.MeetsNatMakespan.sum_count_le`, `Scheduling.exists_isNoWaitNatSchedule_sum_length`, `Scheduling.IsNoWaitNatSchedule.identical_lower_bound`, `Scheduling.exists_isNoWaitNatSchedule_identical_nodup_iff`, `Scheduling.exists_isNoWaitRealSchedule_identical_nodup_iff`, `Scheduling.exists_isNoWaitNatSchedule_identical_mul`, and the non-nodup sharpness counterexample `Scheduling.not_exists_isNoWaitNatSchedule_revisit_three` / `Scheduling.exists_isNoWaitNatSchedule_revisit_iff`.
- **Canonical decision language and encoding**: `Scheduling.NoWaitDecision`, `Scheduling.noWaitLanguage`, `Scheduling.encodeNoWaitDecision`, `Scheduling.encodeNoWaitDecision_length`, `Scheduling.encodeNoWaitDecision_injective`, general non-degeneracy (`Scheduling.noWaitLanguage_ne_empty`, `Scheduling.noWaitLanguage_ne_univ`), and concrete three-machine (`J_3`) positive and negative witnesses (`Scheduling.noWaitLanguage_three_ne_empty`, `Scheduling.noWaitLanguage_three_ne_univ`).

**Literature-linked results**

- *theorem, close match* — Pairwise offset-compatibility characterization of discrete and continuous unit-time no-wait job-shop schedules and concrete 3-machine threshold witnesses. (4 declarations; Schuster 2006)

**Sources**: [Schuster 2006](https://doi.org/10.1007/s00186-005-0056-y), *No-wait Job Shop Scheduling: Tabu Search and Complexity of Subproblems*; [Adiri & Pohoryles 1982](https://doi.org/10.1002/nav.3800290311), *Flowshop/no-idle or no-wait scheduling to minimize the sum of completion times*


### Equal-Length Bounded Parallel-Batch Scheduling

`PaperLib.Optimization.Scheduling.ParallelBatch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Scheduling/ParallelBatch.lean) · 45 public theorems · 15 definitions · 1,284 lines

Reusable Layer 3 optimization and scheduling infrastructure for single-machine equal-processing-time bounded parallel-batch scheduling ($1 \mid p\text{-batch},\, b \le N,\, r_j,\, p_j = \delta \mid \dots$):

- **Batch schedules and feasibility predicates**: `Scheduling.BatchSchedule`, start/end times (`BatchSchedule.jobStart`, `BatchSchedule.jobEnd`), batch loads (`BatchSchedule.batchLoad`), non-overlapping capacity/release feasibility (`Scheduling.IsBatchFeasible`), and deadline feasibility (`Scheduling.IsDeadlineFeasible`).
- **Canonical ordering and left-shift grid reduction**: reindexing arbitrary disjoint non-empty batches chronologically (`Scheduling.exists_ordered_nonempty_of_disjoint`), canonical grid $\mathcal{T}(r, \delta) = \{ r_j + k \delta \mid j \in J,\, 0 \le k < |J| \}$ (`Scheduling.canonicalGrid`), and left-shift grid reduction (`Scheduling.exists_isDeadlineFeasible_mem_canonicalGrid`) preserving all deadlines without increasing any job start time.
- **Greedy Earliest-Deadline-First (EDF) assignment**: priority queue step `Scheduling.takeReady`, multi-batch assignment `Scheduling.edfAssignBatches`, and exact assignability equivalence for fixed sorted batch start times (`Scheduling.exists_listAssign_iff_edfAssignBatches`).
- **Big-$M$ MILP correspondence**: `Scheduling.SatisfiesBatchMILP`, exact forward and backward correspondence with fixed-batch-count schedules (`Scheduling.IsBatchFeasible.toSatisfiesBatchMILP` and `Scheduling.SatisfiesBatchMILP.toBatchSchedule`).
- **Discrete binary search minimization**: `Scheduling.binarySearchMin` and `Scheduling.binarySearchMinSteps`, exact minimality under monotone feasibility (`Scheduling.binarySearchMin_isMin`), and logarithmic iteration bound (`Scheduling.binarySearchMinSteps_le_clog`).
- **Non-vacuity and sharpness witnesses**: positive and negative witnesses on `Fin 3` separating capacity $N = 2$ from $N = 1$, plus discrete binary search evaluation.

**Main declarations**

- `Scheduling.BatchSchedule`, `Scheduling.BatchSchedule.jobStart`, `Scheduling.BatchSchedule.jobEnd`, `Scheduling.BatchSchedule.batchLoad`, `Scheduling.BatchSchedule.totalJobEnd`, `Scheduling.IsBatchFeasible`, `Scheduling.IsDeadlineFeasible`.
- `Scheduling.exists_ordered_nonempty_of_disjoint`, `Scheduling.canonicalGrid`, `Scheduling.card_canonicalGrid_le`, `Scheduling.exists_isDeadlineFeasible_mem_canonicalGrid`.
- `Scheduling.takeReady`, `Scheduling.edfAssignBatches`, `Scheduling.exists_listAssign_iff_edfAssignBatches`.
- `Scheduling.SatisfiesBatchMILP`, `Scheduling.IsBatchFeasible.toSatisfiesBatchMILP`, `Scheduling.SatisfiesBatchMILP.toBatchSchedule`.
- `Scheduling.binarySearchMin`, `Scheduling.binarySearchMinSteps`, `Scheduling.binarySearchMin_isMin`, `Scheduling.binarySearchMinSteps_le_clog`.

**Literature-linked results**

- *theorem, close match* — MILP-to-schedule extraction for bounded parallel batching and logarithmic correctness guarantees for minimum-objective binary search. (5 declarations; Tian, Fu & Yuan 2014)

**Sources**: [Tian, Fu & Yuan 2014](https://doi.org/10.1007/s40305-014-0060-0), *Online Over Time Scheduling on Parallel-Batch Machines: A Survey*; [Sousa & Wolsey 1992](https://doi.org/10.1007/bf01586059), *A time indexed formulation of non-preemptive single machine scheduling problems*


### Identical Parallel Machine Makespan Scheduling

`PaperLib.Optimization.Scheduling.ParallelMachine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Scheduling/ParallelMachine.lean) · 91 public theorems · 11 definitions · 1,471 lines

Foundational theory for deterministic non-preemptive scheduling on `m` identical parallel machines ($P_m \parallel C_{\max}$): machine load vectors, parallel makespan, optimal parallel makespan, fiber nonemptiness of optimal assignments (existential for arbitrary `m`, universal for `m = 2` under strictly positive durations, and sharp at `m = 3`), the two-machine binary indicator bridge, Graham's deterministic minimum-load list scheduling algorithm, coordinatewise monotonicity of sorted machine loads along list schedules, Graham's non-idling and `(2 - 1 / m)` bounds, and exact list-scheduling realizability of `optParallelMakespan`.

**Main declarations**

- **Machine loads and parallel makespan**: `Scheduling.machineLoad`, `Scheduling.parallelMakespan`, `Scheduling.sum_machineLoad_eq_sum`, `Scheduling.machineLoad_mono`, `Scheduling.machineLoad_smul`, `Scheduling.le_machineLoad_of_nonneg`, `Scheduling.machineLoad_le_parallelMakespan`, `Scheduling.parallelMakespan_le_iff`, `Scheduling.exists_machineLoad_eq_parallelMakespan`, `Scheduling.sum_le_nsmul_parallelMakespan`, `Scheduling.sum_div_le_parallelMakespan`, `Scheduling.le_parallelMakespan_of_nonneg`, `Scheduling.parallelMakespan_mono`, `Scheduling.parallelMakespan_mul_nonneg`.
- **Optimal parallel makespan, nonempty fibers, and two-machine binary bridge**: `Scheduling.optParallelMakespan`, `Scheduling.optParallelMakespan_le_parallelMakespan`, `Scheduling.le_optParallelMakespan_iff`, `Scheduling.exists_parallelMakespan_eq_optParallelMakespan`, `Scheduling.sum_div_le_optParallelMakespan`, `Scheduling.le_optParallelMakespan_of_nonneg`, `Scheduling.optParallelMakespan_mono`, `Scheduling.optParallelMakespan_mul_nonneg`, `Scheduling.parallelMakespan_mul_eq_optParallelMakespan`, `Scheduling.exists_parallelMakespan_eq_optParallelMakespan_and_nonempty_fibers`, `Scheduling.nonempty_fiber_of_parallelMakespan_eq_optParallelMakespan`, `Scheduling.assignOfBinary`, `Scheduling.binaryOfAssign`, `Scheduling.machineLoad_assignOfBinary_zero`, `Scheduling.machineLoad_assignOfBinary_one`, `Scheduling.parallelMakespan_assignOfBinary`, `Scheduling.max_sum_binaryOfAssign_eq_parallelMakespan`.
- **Deterministic Graham list scheduling, monotonicity, and non-idling bounds**: `Scheduling.listMinMachine`, `Scheduling.loads_listMinMachine_eq_inf'`, `Scheduling.loads_listMinMachine_le`, `Scheduling.le_of_loads_eq_loads_listMinMachine`, `Scheduling.listScheduleStep`, `Scheduling.listScheduleLoadsAux`, `Scheduling.listScheduleLoads`, `Scheduling.listScheduleAssign`, `Scheduling.listScheduleMakespan`, `Scheduling.machineLoad_listScheduleAssign_eq_listScheduleLoads`, `Scheduling.parallelMakespan_listScheduleAssign_eq`, `Scheduling.forall₂_le_mergeSort_listScheduleLoads`, `Scheduling.listScheduleMakespan_mono`, `Scheduling.inf'_listScheduleLoads_mono`, `Scheduling.parallelMakespan_le_sum_erase_div_add`, `Scheduling.parallelMakespan_two_le_sum_div_two_add_half`, `Scheduling.exists_job_listScheduleMakespan_le`, `Scheduling.listScheduleMakespan_le_two_sub_inv_mul_optParallelMakespan`.
- **Exact optimality realizability and concrete benchmark witnesses**: `Scheduling.exists_list_listScheduleMakespan_eq_optParallelMakespan`, `Scheduling.exists_perm_listScheduleMakespan_eq_optParallelMakespan`, `Scheduling.fin3_m3_empty_fiber_witness`, `Scheduling.fin4_listSchedule_witness`, `Scheduling.fin3_graham_tight_witness`.

**Literature-linked results**

- *theorem, close match* — Graham's (2 - 1/m) list-scheduling makespan bound, existence of an optimal job ordering for list scheduling, and tight 3-machine witness. (4 declarations; Graham 1969)

**Sources**: [Graham 1969](https://doi.org/10.1137/0117039), *Bounds on Multiprocessing Timing Anomalies*


### Parallel-Machine Interval Coloring and Shared-Server Scheduling

`PaperLib.Optimization.Scheduling.ParallelServer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Scheduling/ParallelServer.lean) · 45 public theorems · 11 definitions · 986 lines

Foundational theory for non-preemptive parallel-machine interval scheduling ($P_m \mid \mid C_{\max}$) and no-wait loading–processing–unloading shared-server scheduling ($P_m, S_1 \mid s_j, t_j \mid C_{\max}$ and $P_m, S_2 \mid s_j, t_j \mid C_{\max}$) over an arbitrary job index type `ι` and `m : ℕ` machines:

1. **Half-open interval disjointness and Lebesgue idle complement**: exact endpoint disjointness, integer-slot characterizations, pairwise-disjoint total-duration bounds, and Lebesgue measure of the uncovered complement inside `[0, C)`.
2. **Parallel-machine schedules, Lebesgue idle time, and greedy interval coloring**: `Scheduling.IsParallelSchedule`, `Scheduling.MeetsParallelMakespan`, genuine geometric busy/idle sets and Lebesgue idle time (`Scheduling.machineBusySet`, `Scheduling.machineIdleSet`, `Scheduling.machineIdleTime`), machine load and idle-time conservation, and the greedy $m$-machine interval-load coloring equivalence.
3. **No-wait loading–processing–unloading server schedules**: `Scheduling.jobLength`, stage intervals (`Scheduling.loadInterval`, `Scheduling.procInterval`, `Scheduling.unloadInterval`), `Scheduling.IsSingleServerSchedule`, `Scheduling.IsTwoServerSchedule`, real-to-natural floor rounding, the single-server service lower bound, the two-machine boundary staggering lower bound, and sequential non-overlap criteria when processing time is dominated by loading or unloading.
4. **Non-vacuity and sharpness witnesses**: `Fin 3` ($m = 2$) server-count separation (`6` vs. `≥ 7`) and a 3-interval overlap failure for 2-machine interval coloring.

**Main declarations**

- `Scheduling.disjoint_Ico_iff`, `Scheduling.disjoint_Ico_natCast_iff`, `Scheduling.disjoint_Ico_natCast_iff_le`, `Scheduling.sum_le_of_pairwiseDisjoint_Ico`, `Scheduling.measureReal_diff_biUnion_Ico`.
- `Scheduling.IsParallelSchedule`, `Scheduling.MeetsParallelMakespan`, `Scheduling.machineBusySet`, `Scheduling.machineIdleSet`, `Scheduling.machineIdleTime`, `Scheduling.machineLoad_le_makespan`, `Scheduling.machineIdleTime_eq`, `Scheduling.sum_machineIdleTime_eq`, `Scheduling.exists_mach_isParallelSchedule_natCast_iff`.
- `Scheduling.jobLength`, `Scheduling.loadInterval`, `Scheduling.procInterval`, `Scheduling.unloadInterval`, `Scheduling.disjoint_loadInterval_unloadInterval_self`, `Scheduling.IsSingleServerSchedule`, `Scheduling.IsTwoServerSchedule`, `Scheduling.IsSingleServerSchedule.toIsTwoServerSchedule`, `Scheduling.IsSingleServerSchedule.floor`, `Scheduling.IsTwoServerSchedule.floor`, `Scheduling.MeetsParallelMakespan.floor_real`, `Scheduling.IsSingleServerSchedule.sum_load_add_unload_le`, `Scheduling.IsTwoServerSchedule.two_machine_staggered_lower_bound`, `Scheduling.IsSingleServerSchedule.two_machine_staggered_lower_bound`, `Scheduling.IsSingleServerSchedule.sum_jobLength_le_of_proc_lt_load`, `Scheduling.IsSingleServerSchedule.sum_jobLength_le_of_proc_lt_unload`.
- `Scheduling.exists_isTwoServerSchedule_fin3_six`, `Scheduling.not_exists_isSingleServerSchedule_fin3_lt_seven`, `Scheduling.not_exists_mach_isParallelSchedule_three_overlap`.

**Literature-linked results**

- *theorem, close match* — Staggered two-machine makespan lower bounds for single- and two-server shared-server scheduling and concrete 3-job separation witnesses. (5 declarations; Graham 1969)

**Sources**: [Graham 1969](https://doi.org/10.1137/0117039), *Bounds on Multiprocessing Timing Anomalies*; [Adiri & Pohoryles 1982](https://doi.org/10.1002/nav.3800290311), *Flowshop/no-idle or no-wait scheduling to minimize the sum of completion times*


### Continuous-Time Preemptive Single-Machine Schedules and Non-Intersecting Optima

`PaperLib.Optimization.Scheduling.Preemptive.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Scheduling/Preemptive/Basic.lean) · 38 public theorems · 18 definitions · 1,461 lines

Reusable foundation for deterministic preemptive single-machine scheduling ($1 \mid \mathrm{pmtn}; r_j; p_j \mid \gamma$):

- **Piecewise-constant preemptive schedules**: `PreemptiveSlot`, `PreemptiveSchedule` (finite ordered list of pairwise non-overlapping half-open execution intervals `[start, stop)`), `activeJob`, `procTime`, `completionTime`, `IsPreemptiveFeasible`, `OnlyIntegerPreemptions`, `Intersects`, `AreIntersecting`, and `IsOptimalPreemptiveSchedule`.
- **No-intersecting-jobs theorem and nested-interval corollary**: for any componentwise strictly increasing completion-time objective, every optimal schedule has no pair of intersecting jobs (`not_areIntersecting_of_isOptimalPreemptiveSchedule`), and any job executed between two points of another is executed entirely between them (`fully_processed_between_of_intersects`).
- **Discrete unit-slot schedules**: conversion `ofUnitList` from `List (Option J)` (and `Fin T → J`) to `PreemptiveSchedule J`, preserving feasibility, processing times, completion times, and intersections, with automatic `OnlyIntegerPreemptions`.
- **Non-vacuity and sharpness witnesses**: concrete schedules on `Fin 3` exhibiting feasibility, intersection, and unit-time preemption.

**Main declarations**

- `PreemptiveScheduling.PreemptiveSlot`, `PreemptiveScheduling.PreemptiveSchedule`.
- `PreemptiveScheduling.PreemptiveSchedule.activeJob`, `PreemptiveScheduling.PreemptiveSchedule.procTime`, `PreemptiveScheduling.PreemptiveSchedule.completionTime`.
- `PreemptiveScheduling.IsPreemptiveFeasible`, `PreemptiveScheduling.OnlyIntegerPreemptions`, `PreemptiveScheduling.Intersects`, `PreemptiveScheduling.AreIntersecting`, `PreemptiveScheduling.StrictMonoCoord`, `PreemptiveScheduling.IsOptimalPreemptiveSchedule`.
- `PreemptiveScheduling.not_areIntersecting_of_isOptimalPreemptiveSchedule`, `PreemptiveScheduling.fully_processed_between_of_intersects`.
- `PreemptiveScheduling.ofUnitList`, `PreemptiveScheduling.ofNoIdleMap`, `PreemptiveScheduling.unitCompletionSlot`.

**Literature-linked results**

- *theorem, close match* — Basic feasibility properties and exact processing-time and completion-time formulas for discrete unit-slot preemptive schedules. (5 declarations; Horn 1974)

**Sources**: [Horn 1974](https://doi.org/10.1002/nav.3800210113), *Some simple scheduling algorithms*


### Discrete Unit-Slot Reduction and Divisibility Between Consecutive Executions

`PaperLib.Optimization.Scheduling.Preemptive.DiscreteReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Scheduling/Preemptive/DiscreteReduction.lean) · 4 public theorems · 2 definitions · 908 lines

Reduces continuous-time preemptive scheduling with nonnegative integer release dates `r : J → ℕ` and integer processing requirements `p : J → ℕ` to discrete unit-slot schedules without intersecting jobs or internal idle time, and proves the divisibility condition on gaps between consecutive executions of a job when all jobs have equal processing time `p` and no two jobs intersect, under standard Lean axioms:

- **Internal-Idle-Free Predicate (`NoInternalIdle`)**: no job `j` has an idle slot strictly between two slots in which `j` is processed.
- **Discrete Non-Intersecting & Internal-Idle-Free Reduction (`exists_unitList_no_areIntersecting_le`)**: every feasible preemptive schedule `S` can be transformed into a discrete unit-slot list `u : List (Option J)` such that `ofUnitList u` is feasible, has no intersecting pair of jobs (`∀ i j, ¬ AreIntersecting (ofUnitList u) i j`), satisfies `NoInternalIdle u`, and achieves `(unitCompletionSlot u j : ℝ) ≤ S.completionTime j` for every job `j`.
- **Consecutive-Execution Divisibility (`dvd_sub_of_no_areIntersecting_equal_proc`)**: in a no-idle discrete schedule `f : Fin T → J` where every job has processing time `p` and no two jobs intersect, the number `t₂ - t₁ - 1` of slots strictly between consecutive occurrences `t₁ < t₂` of any job `j` is divisible by `p`.

**Main declarations**

- `PreemptiveScheduling.NoInternalIdle`, `PreemptiveScheduling.noInternalIdle_def`, `PreemptiveScheduling.noInternalIdle_iff`.
- `PreemptiveScheduling.exists_unitList_no_areIntersecting_le`.
- `PreemptiveScheduling.dvd_sub_of_no_areIntersecting_equal_proc`.

**Literature-linked results**

- *theorem, close match* — Reduction of feasible continuous-time preemptive schedules with integer data to non-intersecting unit-slot schedules and gap divisibility for equal-length jobs. (3 declarations; Horn 1974)

**Sources**: [Horn 1974](https://doi.org/10.1002/nav.3800210113), *Some simple scheduling algorithms*


### Horn's Preemptive Unit-Slot Earliest Deadline First Algorithm

`PaperLib.Optimization.Scheduling.Preemptive.EarliestDeadlineFirst` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Scheduling/Preemptive/EarliestDeadlineFirst.lean) · 13 public theorems · 11 definitions · 968 lines

Formalizes W. A. Horn's (1974) preemptive unit-slot Earliest Deadline First (EDF) algorithm for single-machine deadline feasibility ($1 \mid \mathrm{pmtn}; r_j, p_j, D_j \mid -$) in the presence of a finite set of blocked/unavailable unit time slots $B \subset \mathbb{N}$:

- **Deadline-and-blocked-slot feasibility (`IsDeadlineFeasibleAvoiding`)**: every blocked slot $t \in B$ is idle (`none`), each job $j$ receives exact processing $p_j$, and every slot assigned to $j$ satisfies $r_j \le t < D_j$.
- **Online slot-by-slot EDF (`hornEdfSchedule`, `hornEdfSucceeds`)**: sweeps slots $t = 0, 1, \dots, H - 1$ sequentially, leaving $t \in B$ idle and otherwise scheduling an eligible unfinished job minimizing $(D_j, j)$ lexicographically.
- **Deadline-order earliest-slot EDF (`hornEdfDeadlineOrder`) & equivalence (`hornEdfOnline_eq_deadlineOrder`)**: iterates over jobs sorted in ascending lexicographic order of $(D_j, j)$ and assigns each job $j$ to its $p_j$ earliest unblocked free slots in $[r_j, \min(H, D_j))$, producing the exact same schedule as online EDF.
- **Soundness and completeness (`horn_edf_sound`, `horn_edf_complete`, `horn_edf_iff`)**: proves under standard Lean axioms that when $\forall j,\, D_j \le H$, a feasible schedule avoiding $B$ exists if and only if `hornEdfSucceeds` holds, in which case `hornEdfSchedule` is feasible.

**Main declarations**

- `PreemptiveScheduling.IsDeadlineFeasibleAvoiding`, `PreemptiveScheduling.isDeadlineFeasibleAvoiding_def`, `PreemptiveScheduling.isDeadlineFeasibleAvoiding_iff`.
- `PreemptiveScheduling.isPreemptiveFeasible_ofUnitList_of_isDeadlineFeasibleAvoiding`.
- `PreemptiveScheduling.edfSortedJobs`, `PreemptiveScheduling.hornEdfSchedule`, `PreemptiveScheduling.hornEdfSucceeds`, `PreemptiveScheduling.hornEdfSucceeds_def`, `PreemptiveScheduling.hornEdfSucceeds_iff`.
- `PreemptiveScheduling.hornEdfDeadlineOrder`, `PreemptiveScheduling.hornEdfOnline_eq_deadlineOrder`.
- `PreemptiveScheduling.horn_edf_sound`, `PreemptiveScheduling.horn_edf_complete`, `PreemptiveScheduling.horn_edf_iff`.

**Literature-linked results**

- *theorem, close match* — Equivalence of online and deadline-ordered EDF and soundness and completeness of Horn's preemptive EDF algorithm. (4 declarations; Horn 1974)

**Sources**: [Horn 1974](https://doi.org/10.1002/nav.3800210113), *Some simple scheduling algorithms*


### Integer-Preemption Theorem (Theorem 1)

`PaperLib.Optimization.Scheduling.Preemptive.IntegerPreemptions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Scheduling/Preemptive/IntegerPreemptions.lean) · 11 public theorems · 5 definitions · 925 lines

Proves Theorem 1 for preemptive single-machine scheduling ($1 \mid \mathrm{pmtn}; r_j; p_j \mid F(C_j)$) when release dates `r : J → ℤ` and processing requirements `p : J → ℕ` are integers, under standard Lean axioms:

- **Integer Preemption Theorem (`onlyIntegerPreemptions_of_isOptimalPreemptiveSchedule`)**: for any componentwise strictly increasing completion-time objective `F`, every optimal preemptive schedule has unit-time preemptions only.
- **Mid-interval transition primitives (`fillGapStep`, `swapMidLast`)**: single-step gap-filling and mid-to-tail slot-exchange operators preserving feasibility and strictly decreasing the completion time of the moved job, reused in `MonotonePreemptions`.

**Main declarations**

- `PreemptiveScheduling.exists_min_midSlot`, `PreemptiveScheduling.activeJob_const_of_one_le_midProc`.
- `PreemptiveScheduling.fillGapStep`, `PreemptiveScheduling.mem_fillGapStep_slots`, `PreemptiveScheduling.fillGapStep_feasible_and_ct`.
- `PreemptiveScheduling.swapMidLast`, `PreemptiveScheduling.mem_swapMidLast_slots`, `PreemptiveScheduling.swapMidLast_feasible_and_ct`.
- `PreemptiveScheduling.onlyIntegerPreemptions_of_isOptimalPreemptiveSchedule`.

**Literature-linked results**

- *theorem, close match* — Feasibility and completion-time improvement of gap-filling and swapping moves, proving the integer-preemption property for strictly increasing completion-time objectives. (3 declarations; Horn 1974)

**Sources**: [Horn 1974](https://doi.org/10.1002/nav.3800210113), *Some simple scheduling algorithms*


### Unit-Interval Refinement and Local Gap Accounting

`PaperLib.Optimization.Scheduling.Preemptive.IntervalSplit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Scheduling/Preemptive/IntervalSplit.lean) · 43 public theorems · 11 definitions · 1,267 lines

Provides continuous-time splitting, integer-interval overlap counting, local `[m₀, m₀ + 1)` partitioning, and idle-gap detection for preemptive single-machine schedules:

- **Monotone completion-time objectives**: `MonotoneCoord` and `StrictMonoCoord.monotoneCoord`.
- **Schedule splitting (`splitAt`)**: splits slots straddling a real threshold `x` while preserving `activeJob`, `procTime`, `completionTime`, and `IsPreemptiveFeasible`.
- **Local `[m₀, m₀ + 1)` analysis (`midSlots`, `afterSlots`, `beforeProc`, `midProc`, `afterProc`)**: relates integer constancy before `m₀` to integer accumulated processing (`sum_proc_before_eq_nat`) and extracts a post-`m₀ + 1` completion tail whenever a job executes for duration `< 1` inside `[m₀, m₀ + 1)` (`exists_after_slot_of_mid_lt_one`).
- **Idle-gap search and counting (`findIdleGap`, `gapCount`)**: finds an uncovered subinterval `[g₁, g₂)` inside `[cur, hi)` or certifies full coverage (`gapCount = 0`), with strict gap-count decrease upon filling a gap (`gapCount_insert_spec`).

**Main declarations**

- `PreemptiveScheduling.MonotoneCoord`, `PreemptiveScheduling.StrictMonoCoord.monotoneCoord`.
- `PreemptiveScheduling.splitAt`, `PreemptiveScheduling.splitAt_activeJob`, `PreemptiveScheduling.splitAt_procTime`, `PreemptiveScheduling.splitAt_completionTime`, `PreemptiveScheduling.splitAt_feasible`.
- `PreemptiveScheduling.exists_lower_int_bound`, `PreemptiveScheduling.exists_upper_int_bound`.
- `PreemptiveScheduling.midSlots`, `PreemptiveScheduling.afterSlots`, `PreemptiveScheduling.beforeProc`, `PreemptiveScheduling.midProc`, `PreemptiveScheduling.afterProc`, `PreemptiveScheduling.sum_proc_before_eq_nat`, `PreemptiveScheduling.exists_after_slot_of_mid_lt_one`.
- `PreemptiveScheduling.findIdleGap`, `PreemptiveScheduling.gapCount`, `PreemptiveScheduling.findIdleGap_spec`, `PreemptiveScheduling.findIdleGap_eq_none_implies`, `PreemptiveScheduling.gapCount_eq_zero_of_covered`, `PreemptiveScheduling.gapCount_pos_iff_isSome`, `PreemptiveScheduling.gapCount_insert_spec`.

**Literature-linked results**

- *theorem, close match* — Exact boundary-splitting invariants and idle-gap counting specifications on unit integer intervals. (4 declarations; Horn 1974)

**Sources**: [Horn 1974](https://doi.org/10.1002/nav.3800210113), *Some simple scheduling algorithms*


### Constructive Unit-Preemption Reduction for Monotone Objectives

`PaperLib.Optimization.Scheduling.Preemptive.MonotonePreemptions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Scheduling/Preemptive/MonotonePreemptions.lean) · 2 public theorems · 3 definitions · 745 lines

Extends Theorem 1 (`IntegerPreemptions`) from componentwise strictly increasing objectives to all componentwise nondecreasing completion-time objectives $F(C_1, \dots, C_n)$ on $1 \mid \mathrm{pmtn}; r_j; p_j \mid F(C_j)$ when release dates `r : J → ℤ` and processing requirements `p : J → ℕ` are integers, under standard Lean axioms:

- **Constructive Unit-Preemption Reduction (`exists_onlyIntegerPreemptions_le_of_feasible`)**: every feasible preemptive schedule `S` can be transformed into a feasible schedule `S'` having unit-time preemptions only with `S'.completionTime j ≤ S.completionTime j` for every job `j`.
- **Monotone-Objective Unit-Preemption Optimality (`exists_isOptimalPreemptiveSchedule_onlyIntegerPreemptions`)**: for any componentwise nondecreasing objective `F`, if an optimal preemptive schedule exists then there exists an optimal preemptive schedule having unit-time preemptions only.

**Main declarations**

- `PreemptiveScheduling.exists_onlyIntegerPreemptions_le_of_feasible`.
- `PreemptiveScheduling.exists_isOptimalPreemptiveSchedule_onlyIntegerPreemptions`.

**Literature-linked results**

- *theorem, close match* — Constructive transformation of any feasible preemptive schedule to an integer-preemption schedule without increasing any job completion time, yielding integer-preemption optima for all nondecreasing objectives. (2 declarations; Horn 1974)

**Sources**: [Horn 1974](https://doi.org/10.1002/nav.3800210113), *Some simple scheduling algorithms*


### Single-Machine Permutation Scheduling with Release Dates and Chain Precedences

`PaperLib.Optimization.Scheduling.ReleaseDate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Scheduling/ReleaseDate.lean) · 75 public theorems · 19 definitions · 989 lines

This module extends `PaperLib.Optimization.Scheduling.SingleMachine` to single-machine non-preemptive permutation scheduling with job release dates and chain precedence constraints ($1 \mid r_j \mid \gamma$ and $1 \mid \text{chains}, p_j = p, r_j \mid \gamma$) over arbitrary linearly ordered abelian monoids and groups:

1. **Release-date schedule recurrences**: earliest-start schedule start times (`releaseStartTimesAux`, `releaseStartTimes`), completion times (`releaseCompletionTimesAux`, `releaseCompletionTimes`), makespan (`releaseMakespanAux`, `releaseMakespan`), total completion time (`releaseTotalCompletionTimeAux`, `releaseTotalCompletionTime`), total weighted completion time (`releaseTotalWeightedCompletionTimeAux`, `releaseTotalWeightedCompletionTime`), total tardiness (`releaseTotalTardinessAux`, `releaseTotalTardiness`), and total weighted tardiness (`releaseTotalWeightedTardinessAux`, `releaseTotalWeightedTardiness`), with `_def`/`_nil`/ `_cons`/`_append` identities and initial-time monotonicity lemmas.
2. **Chain precedences and non-decreasing release-date optimality**: chain order preservation (`IsChainOrdered`), chain-monotone release dates (`IsChainMonotone`), stable release-date insertion sorting (`stableReleaseSort`), pointwise completion-time dominance for equal processing times (`releaseCompletionTimes_forall₂_le_of_pairwise`), and global optimality of `stableReleaseSort` for $1 \mid \text{chains}, p_j = p, r_j \mid \sum C_j$ under chain-monotone release dates (`stableReleaseSort_optimal_for_chains`).
3. **Active-schedule completion-time grid**: the finite candidate completion-time set $\Theta = \{r_i + l \cdot p \mid i \in J,\, 1 \le l \le |J|\}$ (`completionTimeGrid`) with cardinality bound $|\Theta| \le |J|^2$ (`card_completionTimeGrid_le`) and membership of every completion time in any active permutation schedule (`mem_completionTimeGrid_of_mem_releaseCompletionTimes`).
4. **Non-vacuity and sharpness witnesses**: a finite witness on `Fin 2` demonstrating that chain-monotone release dates are necessary for a chain-feasible schedule to process jobs in non-decreasing order of release dates.

**Main declarations**

- **Schedule recurrences**: `Scheduling.releaseStartTimesAux`, `Scheduling.releaseStartTimes`, `Scheduling.releaseCompletionTimesAux`, `Scheduling.releaseCompletionTimes`, `Scheduling.releaseMakespanAux`, `Scheduling.releaseMakespan`, `Scheduling.releaseTotalCompletionTimeAux`, `Scheduling.releaseTotalCompletionTime`, `Scheduling.releaseTotalWeightedCompletionTimeAux`, `Scheduling.releaseTotalWeightedCompletionTime`, `Scheduling.releaseTotalTardinessAux`, `Scheduling.releaseTotalTardiness`, `Scheduling.releaseTotalWeightedTardinessAux`, `Scheduling.releaseTotalWeightedTardiness`.
- **Monotonicity**: `Scheduling.releaseMakespanAux_mono_start`, `Scheduling.releaseCompletionTimesAux_forall₂_le`, `Scheduling.releaseTotalCompletionTimeAux_mono_start`, `Scheduling.releaseTotalWeightedCompletionTimeAux_mono_start`, `Scheduling.releaseTotalTardinessAux_mono_start`, `Scheduling.releaseTotalWeightedTardinessAux_mono_start`.
- **Chains & release-date sorting**: `Scheduling.IsChainOrdered`, `Scheduling.IsChainMonotone`, `Scheduling.stableReleaseInsert`, `Scheduling.stableReleaseSort`, `Scheduling.stableReleaseSort_perm`, `Scheduling.stableReleaseSort_pairwise`, `Scheduling.isChainOrdered_stableReleaseSort_of_isChainMonotone`, `Scheduling.releaseCompletionTimes_forall₂_le_of_pairwise`, `Scheduling.releaseTotalCompletionTime_le_of_pairwise`, `Scheduling.stableReleaseSort_optimal_for_chains`.
- **Completion-time grid**: `Scheduling.completionTimeGrid`, `Scheduling.card_completionTimeGrid_le`, `Scheduling.mem_completionTimeGrid_of_mem_releaseCompletionTimes`.
- **Sharpness witness**: `Scheduling.exists_chain_decreasing_release_no_sorted_schedule`.

**Literature-linked results**

- *theorem, close match* — Optimality of stable earliest-release-date sorting for equal-length chain-precedence jobs and quadratic cardinality bound for the canonical completion-time grid. (4 declarations; Belouadah, Posner & Potts 1992)

**Sources**: [Hariri & Potts 1983](https://doi.org/10.1016/0166-218x(83)90019-7), *An algorithm for single machine sequencing with release dates to minimize total weighted completion time*; [Belouadah, Posner & Potts 1992](https://doi.org/10.1016/0166-218x(92)90255-9), *Scheduling with release dates on a single machine to minimize total weighted completion time*


### Fixed-Sequence Route Timing and Prefix-Bounded Waiting-Time Minimization

`PaperLib.Optimization.Scheduling.RouteTiming` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Scheduling/RouteTiming.lean) · 77 public theorems · 21 definitions · 1,439 lines

Reusable optimization and scheduling theory on `Fin (m + 1)` for fixed-sequence route timing with node time windows, waiting-time reparameterization, Abel-summation primal-dual weak duality, and a constructive primal-dual greedy algorithm for prefix-bounded linear waiting-time minimization:

1. **Consecutive timing feasibility and time-window tightening**: given arrival lower bounds `arr : Fin (m + 1) → ℝ`, departure upper bounds `dep : Fin (m + 1) → ℝ`, and consecutive step durations `step : Fin m → ℝ`, we define `IsRouteTimeFeasible` together with forward earliest starts (`earliestStart`) and backward latest starts (`latestStart`), proving tightened-window equivalence (`isRouteTimeFeasible_iff_tightened`) and exact feasibility characterization (`exists_isRouteTimeFeasible_iff`).
2. **Waiting-time parameterization and cumulative bounds**: we define cumulative step durations `cumStep`, cumulative waiting times `cumWait`, and the explicit affine bijection `scheduleWaitEquiv` between waiting-time vectors `w` and start-time vectors `T` (`scheduleOfWait` / `waitOfSchedule`). Tightened time windows translate equivalently to monotone cumulative waiting-time bounds `minCumWait` and `maxCumWait` via `IsPrefixWaitFeasible` (`isRouteTimeFeasible_scheduleOfWait_iff`, `isPrefixWaitFeasible_waitOfSchedule_iff`).
3. **Primal-dual duality and greedy chain-polymatroid optimization**: via discrete Abel summation (`sum_mul_eq_sum_sub_mul_cumWait`), we establish LP weak duality (`dualBound_le_sum_mul`) and complementary-slackness optimality (`sum_mul_le_of_complementary_slackness`). We then construct the prefix-scanning greedy algorithm (`greedyPrefixWait`, `greedyPrefixWaitDual`, `greedyPrefixWaitSteps`) and prove feasibility (`isPrefixWaitFeasible_greedyPrefixWait`), exact total wait (`sum_greedyPrefixWait_eq`), global optimality for nonnegative linear waiting costs (`greedyPrefixWait_optimal`), and the unconditional `2 * (m + 1)` inner-step bound (`greedyPrefixWaitSteps_le`).
4. **Concrete non-vacuity and sharpness witnesses**: explicit `Fin 3` witnesses demonstrating strict-slack feasible route timing with non-trivial backward tightening, a non-monotone cost instance achieving exact optimal cost `26`, and an infeasible instance with nonempty local windows where `earliestStart i > latestStart i`.

**Main declarations**

- **Fixed-sequence timing & tightening**: `Scheduling.IsRouteTimeFeasible`, `Scheduling.earliestStart`, `Scheduling.latestStart`, `Scheduling.le_earliestStart`, `Scheduling.earliestStart_step_le`, `Scheduling.earliestStart_le_of_feasible`, `Scheduling.latestStart_le`, `Scheduling.latestStart_step_le`, `Scheduling.le_latestStart_of_feasible`, `Scheduling.isRouteTimeFeasible_iff_tightened`, `Scheduling.isRouteTimeFeasible_earliestStart_of_le`, `Scheduling.isRouteTimeFeasible_latestStart_of_le`, `Scheduling.exists_isRouteTimeFeasible_iff`.
- **Waiting-time parameterization**: `Scheduling.cumStep`, `Scheduling.cumStep_sub_eq_sum`, `Scheduling.cumWait`, `Scheduling.cumWait_last`, `Scheduling.cumWait_mono`, `Scheduling.cumWait_sub_eq_sum`, `Scheduling.cumWait_update_add`, `Scheduling.scheduleOfWait`, `Scheduling.waitOfSchedule`, `Scheduling.scheduleWaitEquiv`, `Scheduling.scheduleOfWait_waitOfSchedule`, `Scheduling.waitOfSchedule_scheduleOfWait`, `Scheduling.waitOfSchedule_nonneg_iff`, `Scheduling.minCumWait`, `Scheduling.maxCumWait`, `Scheduling.minCumWait_mono`, `Scheduling.minCumWait_nonneg`, `Scheduling.maxCumWait_mono`, `Scheduling.minCumWait_le_maxCumWait_iff`, `Scheduling.IsPrefixWaitFeasible`, `Scheduling.isRouteTimeFeasible_scheduleOfWait_iff`, `Scheduling.isPrefixWaitFeasible_waitOfSchedule_iff`, `Scheduling.minCumWait_last_le_sum`.
- **Primal-dual duality & greedy optimization**: `Scheduling.dualPotentialNext`, `Scheduling.sum_mul_eq_sum_sub_mul_cumWait`, `Scheduling.dualBound_le_sum_mul`, `Scheduling.sum_mul_le_of_complementary_slackness`, `Scheduling.greedyUnsatIndices`, `Scheduling.greedyFillPrefix`, `Scheduling.greedyPrefixWaitState`, `Scheduling.greedyPrefixWait`, `Scheduling.greedyPrefixWaitDual`, `Scheduling.greedyPrefixWaitSteps`, `Scheduling.isPrefixWaitFeasible_greedyPrefixWait`, `Scheduling.sum_greedyPrefixWait_eq`, `Scheduling.greedyPrefixWait_optimal`, `Scheduling.greedyPrefixWaitSteps_le`.
- **Witnesses**: `Scheduling.routeTiming_feasible_witness_fin3`, `Scheduling.greedyPrefixWait_nonmonotone_witness_fin3`, `Scheduling.routeTiming_infeasible_witness_fin3`.

**Literature-linked results**

- *theorem, close match* — Feasibility, primal-dual strong duality, and global optimality of the constructive greedy prefix-bounded waiting-time algorithm. (4 declarations; Boyd & Vandenberghe 2004)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Sousa & Wolsey 1992](https://doi.org/10.1007/bf01586059), *A time indexed formulation of non-preemptive single machine scheduling problems*


### Immediate-Precedence Flow Conservation, General-Precedence Sequencing, and Subadditive Dominance

`PaperLib.Optimization.Scheduling.Sequencing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Scheduling/Sequencing.lean) · 112 public theorems · 17 definitions · 1,452 lines

Reusable Layer 3 combinatorial optimization theory comparing immediate-precedence directed path-flow formulations against general-precedence disjunctive sequencing formulations over arbitrary finite task types `J`:

1. **Immediate-precedence directed path flow on `Bool ⊕ J`**: source/sink endpoints (`sourceNode`, `sinkNode`), flow conservation (`IsImmediateFlow`) and its pure arc-flow reformulation (`outFlow`, `inFlow`, `IsPureArcFlow`), binary degree uniqueness, cut-based acyclic subtour elimination and single-chain path extraction (`chainNodes`, `IsChainArc`, `xOfChain`, `yOfChain`, `chainToFlow`, `IsImmediateFlow.exists_chain`), plus sharp `Fin 2` subtour and `Fin 3` figure-8 counterexamples.
2. **General-precedence disjunctive sequencing and subadditive transition dominance**: unconditional (`IsUncondGeneralPrec`), quadratic tight (`IsTightGeneralPrec`), and McCormick linearized (`IsTightGeneralPrecLinear`) formulations, exact binary equivalence, LP tightening and zero-forcing, induced chain precedence (`chainGeneralPrec`), exact transition counts (`m - 1` vs. `Nat.choose m 2`), triangle-subadditive timing equivalence (`IsTriangleSubadditive`), strict maneuver-cost overcounting for chains of length `≥ 3`, and a `Fin 3` sharpness counterexample when subadditivity fails.

**Main declarations**

- **Immediate-precedence flows**: `Scheduling.sourceNode`, `Scheduling.sinkNode`, `Scheduling.sum_network`, `Scheduling.IsImmediateFlow`, `Scheduling.outFlow`, `Scheduling.inFlow`, `Scheduling.IsPureArcFlow`, `Scheduling.isPureArcFlow_iff_isImmediateFlow_outFlow`, `Scheduling.IsImmediateFlow.isBinary_x_of_le_one`, `Scheduling.IsImmediateFlow.existsUnique_out_sourceNode`, `Scheduling.IsImmediateFlow.existsUnique_in_sinkNode`, `Scheduling.IsImmediateFlow.existsUnique_out_task`, `Scheduling.IsImmediateFlow.existsUnique_in_task`.
- **Chain flows & acyclic extraction**: `Scheduling.chainNodes`, `Scheduling.IsChainArc`, `Scheduling.xOfChain`, `Scheduling.yOfChain`, `Scheduling.chainToFlow`, `Scheduling.isImmediateFlow_chainToFlow`, `Scheduling.IsImmediateFlow.isBinary_x_of_acyclic`, `Scheduling.IsImmediateFlow.exists_chain`, `Scheduling.IsImmediateFlow.exists_chainToFlow`.
- **General-precedence sequencing**: `Scheduling.IsUncondGeneralPrec`, `Scheduling.IsTightGeneralPrec`, `Scheduling.IsTightGeneralPrecLinear`, `Scheduling.isTightGeneralPrecLinear_iff_isTightGeneralPrec_of_nonneg`, `Scheduling.isTightGeneralPrecLinear_iff_isTightGeneralPrec`, `Scheduling.IsTightGeneralPrecLinear.add_le_one`, `Scheduling.IsTightGeneralPrecLinear.eq_zero_of_x_eq_zero`, `Scheduling.chainGeneralPrec`, `Scheduling.isTightGeneralPrec_chainGeneralPrec`, `Scheduling.isTightGeneralPrecLinear_chainGeneralPrec`, `Scheduling.isUncondGeneralPrec_chainGeneralPrec`.
- **Subadditive dominance & overcounting**: `Scheduling.IsTriangleSubadditive`, `Scheduling.isTriangleSubadditive_of_triangle_of_nonneg`, `Scheduling.allPairs_timing_iff_consecutive_of_isTriangleSubadditive`, `Scheduling.chainGeneralPrec_timing_iff_yOfChain_of_isTriangleSubadditive`, `Scheduling.sum_yOfChain_tasks`, `Scheduling.sum_chainGeneralPrec`, `Scheduling.immediateCost_le_generalPrecCost`, `Scheduling.immediateCost_eq_generalPrecCost_of_length_le_two`, `Scheduling.immediateCost_lt_generalPrecCost`.
- **Non-vacuity & sharpness witnesses**: `Scheduling.exists_isImmediateFlow_subtour_fin2`, `Scheduling.exists_isImmediateFlow_not_isBinary_x_fin3`, `Scheduling.generalPrec_witnesses_fin2`, `Scheduling.exists_triangleSubadditive_failure_fin3`.

**Literature-linked results**

- *theorem, close match* — Subadditive cost dominance between immediate-precedence and general-precedence sequencing formulations, equality up to two tasks, and subtour counterexample. (4 declarations; Sousa & Wolsey 1992)

**Sources**: [Sousa & Wolsey 1992](https://doi.org/10.1007/bf01586059), *A time indexed formulation of non-preemptive single machine scheduling problems*


### Sequential Fixed-Order Slot Scheduling and MILP Equivalence

`PaperLib.Optimization.Scheduling.SequentialSlot` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Scheduling/SequentialSlot.lean) · 77 public theorems · 15 definitions · 857 lines

Foundational theory for deterministic single-server sequential fixed-order slot scheduling over discrete time slots `{0, ..., m - 1}` of duration `τ : ℝ` with earliest allowable slots `a : Fin n → ℕ`, service durations `d : Fin n → ℝ`, and session horizon `H : ℝ`. Given a strictly increasing slot assignment `x : Fin n → ℕ`, jobs execute in index order `0, 1, ..., n - 1` without preemption, starting at the maximum of their scheduled slot time `τ * x p` and the previous job's completion time.

**Main declarations**

- **Feasible slot schedules & slot times**: `Scheduling.IsSlotScheduleFeasible`, `Scheduling.isSlotScheduleFeasible_iff_succ_le`, `Scheduling.isSlotScheduleFeasible_succ_iff`, `Scheduling.card_le_of_isSlotScheduleFeasible`, `Scheduling.finite_isSlotScheduleFeasible`, `Scheduling.slotTime`, `Scheduling.slotTime_nonneg`, `Scheduling.slotTime_mono`, and `Scheduling.slotTime_strictMono`.
- **Recursive schedule dynamics**: `Scheduling.seqStartTime`, `Scheduling.seqWaitTime`, `Scheduling.seqIdleTime`, `Scheduling.seqCompletionTime`, `Scheduling.seqMakespan`, and `Scheduling.seqOvertime`, with boundary/step equations, nonnegativity, and start-time monotonicity (`Scheduling.seqStartTime_mono`).
- **Telescopic & conservation identities**: `Scheduling.seqCompletionTime_eq_sum_Iic`, `Scheduling.seqStartTime_last_add_eq`, `Scheduling.sum_seqIdleTime_eq`, `Scheduling.sum_seqIdleTime_succ_eq`, and `Scheduling.seqOvertime_eq_max_sum_idle`.
- **LP / MILP epigraph equivalence**: `Scheduling.IsSlotScheduleLP`, `Scheduling.isSlotScheduleLP_seqStartTime`, `Scheduling.seqStartTime_le_of_isSlotScheduleLP`, `Scheduling.seqOvertime_le_of_isSlotScheduleLP`, `Scheduling.sum_seqWaitTime_le_of_isSlotScheduleLP`, `Scheduling.sum_seqIdleTime_le_of_isSlotScheduleLP`, `Scheduling.seqWeightedObj`, `Scheduling.seqLPWeightedObj`, `Scheduling.isGLB_seqWeightedObj_iff_milp`, `Scheduling.sInf_seqWeightedObj_eq_milp`, `Scheduling.exists_min_seqWeightedObj_and_milp_eq`, `Scheduling.seqWorstCaseObj`, `Scheduling.IsSlotScheduleRobustEpigraph`, `Scheduling.isGLB_seqWorstCaseObj_iff_epigraph`, `Scheduling.sInf_seqWorstCaseObj_eq_epigraph`, and `Scheduling.exists_min_seqWorstCaseObj_and_epigraph_eq`.
- **Non-vacuity & sharpness witnesses**: positive and negative witnesses on `n = 2, m = 3` for `Scheduling.IsSlotScheduleFeasible`, `Scheduling.IsSlotScheduleLP` (with strict LP slack and simultaneously positive wait, idle, and overtime), and `Scheduling.IsSlotScheduleRobustEpigraph`.

**Literature-linked results**

- *theorem, close match* — Finiteness and monotonicity characterization of sequential slot schedules and idle-time LP relaxation inequalities. (3 declarations; Sousa & Wolsey 1992)

**Sources**: [Sousa & Wolsey 1992](https://doi.org/10.1007/bf01586059), *A time indexed formulation of non-preemptive single machine scheduling problems*; [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*


### Single-Machine Non-Preemptive Permutation Scheduling

`PaperLib.Optimization.Scheduling.SingleMachine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Scheduling/SingleMachine.lean) · 107 public theorems · 17 definitions · 847 lines

This module develops foundational theory for single-machine non-preemptive permutation scheduling without idle time over arbitrary linearly ordered abelian monoids and groups: single-job tardiness, start times, completion times, makespan (`C_{\max}`), total completion time (`\sum C_j`), total tardiness (`\sum T_j`), the Earliest Due Date (EDD) ordering predicate and sorting procedure, the precedence relation along a job sequence, Emmons's pairwise exchange dominance inequality, and Pinedo's dominance theorem for total tardiness minimization.

**Main declarations**

- **Single-job tardiness**: `Scheduling.tardiness`, together with `Scheduling.tardiness_def`, `Scheduling.tardiness_apply`, `Scheduling.tardiness_nonneg`, `Scheduling.tardiness_eq_zero_of_le`, `Scheduling.tardiness_eq_zero_iff`, `Scheduling.tardiness_eq_sub_of_le`, `Scheduling.tardiness_mono`, `Scheduling.tardiness_anti_dueDate`, `Scheduling.tardiness_zero_eq_of_nonneg`, and the two-job rearrangement inequality `Scheduling.tardiness_add_tardiness_le_swap`.
- **Sequence schedule objectives**: `Scheduling.startTimesAux`, `Scheduling.startTimes`, `Scheduling.completionTimesAux`, `Scheduling.completionTimes`, `Scheduling.makespanAux`, `Scheduling.makespan`, `Scheduling.totalCompletionTimeAux`, `Scheduling.totalCompletionTime`, `Scheduling.tardinessesAux`, `Scheduling.tardinesses`, `Scheduling.totalTardinessAux`, and `Scheduling.totalTardiness`, with `_def`/`_nil`/`_cons`/`_append` equations, permutation invariance `Scheduling.makespan_perm`, shortest-processing-time swap `Scheduling.totalCompletionTime_swap_le`, monotonicity in the initial start time `Scheduling.totalTardinessAux_mono_start`, and the zero-due-date specialization `Scheduling.totalTardiness_zero_eq_totalCompletionTime`.
- **Earliest Due Date (EDD) rule**: `Scheduling.IsEDD` and `Scheduling.eddSort`, with `Scheduling.eddSort_perm`, `Scheduling.length_eddSort`, `Scheduling.mem_eddSort`, `Scheduling.nodup_eddSort_iff`, `Scheduling.isEDD_eddSort`, and uniqueness under strictly increasing due dates `Scheduling.eddSort_eq_of_strict_pairwise`.
- **Precedence and total-tardiness dominance**: `Scheduling.Precedes`, `Scheduling.IsMinTotalTardiness`, `Scheduling.precedes_or_precedes`, `Scheduling.precedes_xor_of_nodup`, `Scheduling.exists_isMinTotalTardiness`, the pairwise exchange inequality `Scheduling.totalTardiness_exchange_le_of_le_of_le`, and the dominance theorems `Scheduling.exists_isMinTotalTardiness_precedes_of_le_of_le` and `Scheduling.exists_isMinTotalTardiness_precedes_not_precedes_of_nodup`.
- **Non-vacuity and non-tautology witnesses**: positive and negative witnesses on `Fin 2` and `ℤ` for `Scheduling.IsEDD`, `Scheduling.Precedes`, and `Scheduling.IsMinTotalTardiness`.

**Literature-linked results**

- *theorem, close match* — Monotonicity properties of single-job tardiness and existence of minimum total-tardiness permutations satisfying dominance rules. (4 declarations; Sousa & Wolsey 1992)

**Sources**: [Hariri & Potts 1983](https://doi.org/10.1016/0166-218x(83)90019-7), *An algorithm for single machine sequencing with release dates to minimize total weighted completion time*; [Sousa & Wolsey 1992](https://doi.org/10.1007/bf01586059), *A time indexed formulation of non-preemptive single machine scheduling problems*


### Polynomial-Time Reduction and $\mathrm{NP}$-Completeness of Step-Deteriorating $\sum C_j$

`PaperLib.Optimization.Scheduling.StepComplexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Scheduling/StepComplexity.lean) · 6 public theorems · 28 definitions · 787 lines

Polynomial-time `ArrayMachine` realization of the paired-job Karp reduction `Scheduling.partitionToStepDetCompletion` from `Computability.posPartitionLanguage` (`Computability.encodeBinaryNatList`) to `Scheduling.stepDetCompletionLanguage` (`Scheduling.encodeStepDetCompletion`). Combining this Karp reduction with the polynomial-time certificate verifier `Scheduling.inNP_stepDetCompletionLanguage` and the 3-SAT-to-Partition reduction `Computability.polyTimeManyOneReducible_threeSAT_posPartition` establishes unconditional standard Lean axioms $\mathrm{NP}$-hardness, $\mathrm{NP}$-completeness, and the Cook–Karp $\mathrm{P} = \mathrm{NP}$ collapse equivalence for $1 \mid \mathrm{step\text{-}det} \mid \sum C_j$.

**Main declarations**

- `Scheduling.computableInPolyTime_partitionToStepDetCompletion`: deterministic polynomial-time computability of `partitionToStepDetCompletion` from `encodeBinaryNatList` to `encodeStepDetCompletion`.
- `Scheduling.polyTimeManyOneReducible_posPartition_stepDetCompletion` and `Scheduling.polyTimeManyOneReducible_threeSAT_stepDetCompletion`: polynomial-time many-one (Karp) reductions from `posPartitionLanguage` and `threeSATLanguage` to `stepDetCompletionLanguage`.
- `Scheduling.isNPHard_stepDetCompletionLanguage`, `Scheduling.isNPComplete_stepDetCompletionLanguage`, and `Scheduling.inP_stepDetCompletionLanguage_iff_eq`: unconditional $\mathrm{NP}$-hardness, $\mathrm{NP}$-completeness, and $\mathrm{P} = \mathrm{NP}$ collapse equivalence.

**Literature-linked results**

- *theorem, close match* — Polynomial-time computability of the paired-job reduction from Partition and full NP-completeness of single-machine step-deteriorating total completion time scheduling. (6 declarations; Mosheiov 2002)

**Sources**: [Mosheiov 2002](https://doi.org/10.1016/s0166-218x(00)00385-1), *Complexity analysis of job-shop scheduling with deteriorating jobs*; [Karp 2009](https://doi.org/10.1007/978-3-540-68279-0_8), *Reducibility Among Combinatorial Problems*


### Single-Machine Step-Deteriorating Scheduling

`PaperLib.Optimization.Scheduling.StepDeterioration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Scheduling/StepDeterioration.lean) · 120 public theorems · 24 definitions · 1,070 lines

Foundational theory for single-machine non-preemptive scheduling with step-deteriorating processing times over linearly ordered abelian monoids and groups. Each job `j` has basic processing time `a j`, penalty `b j`, and threshold `h j`; starting at time `s`, its processing time is `a j` if `s ≤ h j` and `a j + b j` otherwise.

**Main declarations**

- **Step-deteriorating processing time**: `Scheduling.stepProcTime` with `_def`, `_apply`, `stepProcTime_of_le`, `stepProcTime_of_gt`, `stepProcTime_zero_penalty`, `stepProcTime_mono`, `le_stepProcTime`, `stepProcTime_le_add`, `stepProcTime_nonneg`, `stepProcTime_pos`, and `stepProcTime_natCast`.
- **Recursive no-idle schedules**: `Scheduling.stepStartTimesAux`, `Scheduling.stepStartTimes`, `Scheduling.stepCompletionTimesAux`, `Scheduling.stepCompletionTimes`, `Scheduling.stepMakespanAux`, `Scheduling.stepMakespan`, `Scheduling.stepTotalCompletionTimeAux`, `Scheduling.stepTotalCompletionTime`, `Scheduling.stepTardinessesAux`, `Scheduling.stepTardinesses`, `Scheduling.stepTotalTardinessAux`, and `Scheduling.stepTotalTardiness`, with `_def`/`_nil`/`_cons`/`_append` laws, `zipWith`/sum formulas, positional `getElem` recurrences, start-time monotonicity, makespan bounds, zero-due-date collapse, and `ℕ`-to-`ℤ` cast invariance.
- **Left-shift dominance & optimality**: `Scheduling.stepStartTimesAux_le_of_chain`, `Scheduling.stepCompletionTimesAux_le_of_chain`, `Scheduling.stepTotalCompletionTimeAux_le_of_chain`, `Scheduling.stepTotalTardinessAux_le_of_chain`, `Scheduling.stepTotalTardiness_le_of_chain`, `Scheduling.IsMinStepTotalTardiness`, and `Scheduling.exists_isMinStepTotalTardiness`.
- **Binary-encoded decision languages**: `Scheduling.StepDetSymbol`, `Scheduling.encodeNatBin`, `Scheduling.encodeIntBin`, `Scheduling.StepDetCompletionDecision`, `Scheduling.StepDetTardinessDecision`, `Scheduling.stepDetCompletionLanguage`, `Scheduling.stepDetTardinessLanguage`, `Scheduling.encodeStepDetCompletion`, `Scheduling.encodeStepDetTardiness`, injectivity theorems, and two-job non-degeneracy witnesses.

**Literature-linked results**

- *theorem, close match* — Threshold piecewise evaluation and monotonicity of step-deteriorating processing times and nontriviality of the completion-time decision language. (5 declarations; Guo, Cheng & Wang 2015)

**Sources**: [Mosheiov 2002](https://doi.org/10.1016/s0166-218x(00)00385-1), *Complexity analysis of job-shop scheduling with deteriorating jobs*; [Guo, Cheng & Wang 2015](https://doi.org/10.1080/0305215x.2014.982634), *Parallel machine scheduling with step-deteriorating jobs and setup times by a hybrid discrete cuckoo search algorithm*; [Yang & Yang 2010](https://doi.org/10.1016/j.camwa.2010.08.003), *Minimizing the total completion time in single-machine scheduling with aging/deteriorating effects and deteriorating maintenance activities*


### Binary `ArrayMachine` Arithmetic and `StepDetSymbol` Polynomial-Time Decoding

`PaperLib.Optimization.Scheduling.StepEncoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Scheduling/StepEncoding.lean) · 54 public theorems · 34 definitions · 1,059 lines

Polynomial-time LSB-first unsigned and signed-magnitude binary integer arithmetic over `List Bool` together with a 3-bit `FinTM2` symbol-triplet decoder for `Scheduling.StepDetSymbol`. These primitives underpin both the polynomial-time certificate verifiers in `PaperLib.Optimization.Scheduling.StepVerification` and the Cheng–Ding Karp reduction in `PaperLib.Optimization.Scheduling.StepComplexity`.

**Main declarations**

- **Unsigned LSB-first binary `ArrayMachine` arithmetic**: `Scheduling.binVal`, `Scheduling.binAdd`, `Scheduling.binLe`, `Scheduling.binSub`, `Scheduling.binMul`, `Scheduling.binOfUnary`, `Scheduling.binTrim`, with `@[simp]` evaluation laws, length bounds, and `ComputableInPolyTime` proofs.
- **Signed magnitude-and-sign binary `ArrayMachine` arithmetic**: `Scheduling.sgnVal`, `Scheduling.sgnMk`, `Scheduling.sgnAdd`, `Scheduling.sgnNeg`, `Scheduling.sgnSub`, `Scheduling.sgnNonneg`, `Scheduling.sgnLe`, `Scheduling.sgnMaxZero`, with `@[simp]` evaluation laws, length bounds, and `ComputableInPolyTime` proofs.
- **`StepDetSymbol` 3-bit `FinTM2` triplet encoding and decoding**: `Scheduling.symToRevTriplet`, `Scheduling.revDecode`, `Scheduling.binEncodeNatRevTriplets`, `Scheduling.revDecode_flatMap_reverse`, `Scheduling.computableInPolyTime_revDecode`, and `Scheduling.computableInPolyTime_binEncodeNatRevTriplets`.

**Literature-linked results**

- *theorem, close match* — Binary integer value bounds and polynomial-time computability of symbol-triplet encoding and decoding for step-deteriorating scheduling instances. (4 declarations; Karp 2009)

**Sources**: [Karp 2009](https://doi.org/10.1007/978-3-540-68279-0_8), *Reducibility Among Combinatorial Problems*


### Cheng–Ding Paired-Job Reduction from Partition to Step-Deteriorating $\sum C_j$

`PaperLib.Optimization.Scheduling.StepReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Scheduling/StepReduction.lean) · 4 public theorems · 25 definitions · 1,383 lines

Combinatorial construction and exact membership equivalence for the paired-job reduction `Scheduling.partitionToStepDetCompletion` from positive binary `Partition` (`Computability.posPartitionLanguage`) to single-machine step-deteriorating total completion time (`Scheduling.stepDetCompletionLanguage`), following Cheng and Ding (2001).

**Main declarations**

- `Scheduling.partitionToStepDetCompletion`: paired-job reduction mapping `List ℕ` to `Scheduling.StepDetCompletionDecision`.
- `Scheduling.partitionToStepDetCompletion_def`: definitional unfolding of `partitionToStepDetCompletion`.
- `Scheduling.partitionToStepDetCompletion_mem_iff`: exact decision equivalence `partitionToStepDetCompletion ds ∈ stepDetCompletionLanguage ↔ ds ∈ posPartitionLanguage`.
- `Scheduling.partitionToStepDetCompletion_yes_mem` and `Scheduling.partitionToStepDetCompletion_no_notMem`: concrete yes/no witnesses on `[5, 5, 2, 2]` and `[4, 3, 3]`.

**Literature-linked results**

- *theorem, close match* — Exact yes/no membership equivalence for the Cheng-Ding paired-job reduction from Partition to step-deteriorating total completion time. (3 declarations; Mosheiov 2002)

**Sources**: [Mosheiov 2002](https://doi.org/10.1016/s0166-218x(00)00385-1), *Complexity analysis of job-shop scheduling with deteriorating jobs*; [Karp 2009](https://doi.org/10.1007/978-3-540-68279-0_8), *Reducibility Among Combinatorial Problems*


### Polynomial-Time Certificate Verification for Step-Deteriorating Scheduling

`PaperLib.Optimization.Scheduling.StepVerification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Scheduling/StepVerification.lean) · 2 public theorems · 19 definitions · 1,180 lines

Unconditional standard Lean axioms membership in $\mathrm{NP}$ for the single-machine step-deteriorating scheduling decision languages `Scheduling.stepDetTardinessLanguage` (under `Scheduling.encodeStepDetTardiness`) and `Scheduling.stepDetCompletionLanguage` (under `Scheduling.encodeStepDetCompletion`).

**Main declarations**

- `Scheduling.inNP_stepDetTardinessLanguage`: unconditional membership of `stepDetTardinessLanguage` in $\mathrm{NP}$ under `encodeStepDetTardiness`.
- `Scheduling.inNP_stepDetCompletionLanguage`: unconditional membership of `stepDetCompletionLanguage` in $\mathrm{NP}$ under `encodeStepDetCompletion`.

**Literature-linked results**

- *theorem, close match* — Unconditional membership in NP for single-machine step-deteriorating total tardiness and total completion time decision languages. (2 declarations; Karp 2009)

**Sources**: [Karp 2009](https://doi.org/10.1007/978-3-540-68279-0_8), *Reducibility Among Combinatorial Problems*; [Guo, Cheng & Wang 2015](https://doi.org/10.1080/0305215x.2014.982634), *Parallel machine scheduling with step-deteriorating jobs and setup times by a hybrid discrete cuckoo search algorithm*


### Time-Window Discretization, Big-$M$ Timing Constraints, and Transition Feasibility

`PaperLib.Optimization.Scheduling.TimeWindow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Scheduling/TimeWindow.lean) · 88 public theorems · 11 definitions · 959 lines

Reusable Layer 3 optimization and scheduling infrastructure over `ℝ` for continuous time-window feasibility, Big-$M$ versus variable-upper-bound (VUB) mixed-integer linearizations, active variable-duration imaging windows, local pairwise transition compatibility with sorted chain extraction and triangle-subadditive equivalence, and global uniform time-grid discretization.

**Main declarations**

- **Continuous time windows, Big-$M$, and VUB formulations**: `Scheduling.IsInTimeWindow`, `Scheduling.isInTimeWindow_iff_mem_Icc`, `Scheduling.IsInTimeWindow.nonneg_of_nonneg`, `Scheduling.exists_isInTimeWindow_iff`, `Scheduling.SatisfiesWindowBigM`, `Scheduling.SatisfiesWindowVUB`, `Scheduling.satisfiesWindowVUB_iff_of_isBinary`, `Scheduling.satisfiesWindowBigM_sub_iff_satisfiesWindowVUB`, `Scheduling.SatisfiesWindowVUB.toBigM`, `Scheduling.SatisfiesWindowBigM.mul_toVUB`, `Scheduling.exists_satisfiesWindowVUB_iff_exists_satisfiesWindowBigM`, `Scheduling.exists_nonneg_satisfiesWindowVUB_iff_exists_nonneg_satisfiesWindowBigM`, and the unconditional strict LP relaxation gap theorem `Scheduling.exists_windowBigM_lp_gap`.
- **Variable-duration active window linearizations**: `Scheduling.SatisfiesDurationBounds`, `Scheduling.SatisfiesDurationBounds.mul_self_eq`, `Scheduling.SatisfiesDurationBounds.self_mul_eq`, `Scheduling.SatisfiesActiveWindowBigM`, `Scheduling.SatisfiesActiveWindowVUB`, `Scheduling.satisfiesActiveWindowVUB_iff_of_isBinary`, `Scheduling.satisfiesActiveWindowVUB_iff_bilinear_of_isBinary`, `Scheduling.SatisfiesActiveWindowVUB.toBilinear`, `Scheduling.SatisfiesActiveWindowVUB.toBigM`, `Scheduling.SatisfiesActiveWindowBigM.mul_toVUB`, `Scheduling.exists_activeWindowVUB_iff_activeWindowBigM`, `Scheduling.exists_nonneg_activeWindowVUB_iff_activeWindowBigM`, and `Scheduling.exists_activeWindowBigM_lp_gap`.
- **Pairwise transition compatibility, sorted chain extraction, and triangle subadditivity**: `Scheduling.IsCompatibleOrder`, `Scheduling.IsPairwiseTransitionFeasible`, `Scheduling.IsTemporalOrderFeasible`, `Scheduling.IsTriangleTransition`, `Scheduling.isPairwiseTransitionFeasible_iff_isTemporalOrderFeasible`, `Scheduling.not_isPairwiseTransitionFeasible_of_eq_start`, `Scheduling.exists_sorted_chain_of_pairwiseTransitionFeasible`, `Scheduling.IsTriangleTransition.trans`, `Scheduling.IsTriangleTransition.pairwise_of_consecutive`, and `Scheduling.pairwiseTransitionFeasible_iff_exists_compatible_chain`.
- **Global time discretization grid**: `Scheduling.gridTime`, `Scheduling.gridTime_strictMono`, `Scheduling.isInTimeWindow_gridTime_iff`, `Scheduling.exists_isInTimeWindow_gridTime_iff`, `Scheduling.exists_isInTimeWindow_gridTime_iff_of_le`, and `Scheduling.exists_isInTimeWindow_gridTime_of_slack`.
- **Non-vacuity and sharpness witnesses**: concrete positive and negative witnesses on `ℝ`, `Fin 2`, and `Fin 3` for all predicates, explicit LP relaxation gap witnesses, the `ows m = ows m'` zero-width tie-breaking counterexample, the 3-task non-triangle sharpness counterexample, and a nonempty window missing every unit-grid point.

**Literature-linked results**

- *theorem, close match* — Interval characterization of continuous time windows, Big-M/VUB equivalence witnesses, and triangle-inequality transition compatibility. (5 declarations; Sousa & Wolsey 1992)

**Sources**: [Sousa & Wolsey 1992](https://doi.org/10.1007/bf01586059), *A time indexed formulation of non-preemptive single machine scheduling problems*


### Uniform Parallel-Machine Makespan Scheduling

`PaperLib.Optimization.Scheduling.UniformMachine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Scheduling/UniformMachine.lean) · 40 public theorems · 5 definitions · 799 lines

Foundational theory for deterministic uniform parallel-machine makespan scheduling ($Q \mid \mid C_{\max}$), where a finite set of jobs `J` with processing times `p : J → ℝ` is assigned to a nonempty finite set of parallel machines `M` running at speeds `v : M → ℝ` via a job-to-machine allocation `φ : J → M`. Machine `i` incurs load `uniformMachineLoad v p φ i = (∑_{φ(j) = i} p j) / v i`, and the schedule makespan is `uniformMakespan v p φ = max_{i ∈ M} uniformMachineLoad v p φ i`.

**Main declarations**

- **Machine load & makespan**: `Scheduling.uniformMachineLoad`, `Scheduling.uniformMachineLoad_def`, `Scheduling.uniformMachineLoad_apply`, `Scheduling.uniformMachineLoad_eq_filter`, `Scheduling.uniformMachineLoad_nonneg`, `Scheduling.sum_mul_uniformMachineLoad`, `Scheduling.uniformMakespan`, `Scheduling.uniformMakespan_def`, `Scheduling.uniformMakespan_apply`, `Scheduling.uniformMachineLoad_le_uniformMakespan`, `Scheduling.uniformMakespan_le_iff`, `Scheduling.lt_uniformMakespan_iff`, `Scheduling.uniformMakespan_nonneg`, `Scheduling.uniformMakespan_eq_zero_of_isEmpty`, `Scheduling.uniformMakespan_mono_proc`, `Scheduling.uniformMakespan_antitone_speed`, and `Scheduling.uniformMakespan_congr`.
- **Optimal allocation & optimal makespan**: `Scheduling.IsOptimalUniformAlloc`, `Scheduling.isOptimalUniformAlloc_def`, `Scheduling.isOptimalUniformAlloc_iff`, `Scheduling.IsOptimalUniformAlloc.le`, `Scheduling.exists_isOptimalUniformAlloc`, `Scheduling.optimalUniformMakespan`, `Scheduling.optimalUniformMakespan_def`, `Scheduling.optimalUniformMakespan_le`, `Scheduling.le_optimalUniformMakespan_iff`, `Scheduling.IsOptimalUniformAlloc.uniformMakespan_eq`, `Scheduling.exists_uniformMakespan_eq_optimalUniformMakespan`, `Scheduling.optimalUniformMakespan_nonneg`, `Scheduling.optimalUniformMakespan_mono_proc`, and `Scheduling.optimalUniformMakespan_antitone_speed`.
- **Total-work lower bound & single-job exchange upper bound**: `Scheduling.sum_div_sum_le_uniformMakespan`, `Scheduling.sum_div_sum_le_optimalUniformMakespan`, `Scheduling.exists_uniformMakespan_le_sum_div_sum_add`, and `Scheduling.optimalUniformMakespan_le_sum_div_sum_add`.
- **Identical-job & uniform-bound inequalities**: `Scheduling.ceilDiv_mul_le_uniformMakespan`, `Scheduling.card_div_card_mul_le_optimalUniformMakespan`, `Scheduling.exists_uniformMakespan_le_ceilDiv_mul`, `Scheduling.optimalUniformMakespan_le_ceilDiv_mul`, `Scheduling.optimalUniformMakespan_le_card_div_card_add_one_mul`, and `Scheduling.optimalUniformMakespan_const`.
- **Active non-vacuity, sharpness & non-monotonicity witnesses**: `Scheduling.exists_heterogeneous_optimalUniformMakespan_eq_three`, `Scheduling.exists_single_job_exchange_gap_sharp`, and `Scheduling.exists_total_load_lt_and_optimalUniformMakespan_gt`.

**Literature-linked results**

- *theorem, close match* — Speed-weighted load conservation, equal-processing-time optimal makespan formula, and worst-case ratio bounds for uniform parallel machines. (4 declarations; Graham 1969)

**Sources**: [Graham 1969](https://doi.org/10.1137/0117039), *Bounds on Multiprocessing Timing Anomalies*


### Weighted Completion Time, Smith's Rule, and Eastman–Even–Isaacs Bounds

`PaperLib.Optimization.Scheduling.WeightedCompletion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Scheduling/WeightedCompletion.lean) · 48 public theorems · 12 definitions · 972 lines

This module develops the theory of weighted total completion time (`∑ w_j C_j`) for single-machine and identical parallel-machine scheduling (`1 || ∑ w_j C_j` and `P_M || ∑ w_j C_j`):

1. **Weighted Shortest Processing Time (WSPT / Smith's rule) ordering**: `Scheduling.IsWSPT`, characterizing job sequences ordered by `w_j p_h ≤ w_h p_j` for `h ≤ j` (and its ratio form `p_h / w_h ≤ p_j / w_j` for positive weights), together with the diagonal weighted processing cost `Scheduling.diagWeightedCompletion`, the sequential start and completion times `Scheduling.strictPrefixProcSum` and `Scheduling.prefixProcSum`, and the single-machine weighted completion objective `Scheduling.singleMachineCost`.
2. **Pairwise symmetric decomposition and Smith's optimality theorem (W. E. Smith, 1956)**: the triangular decomposition `Scheduling.singleMachineCost_eq_diag_add_sum_lt`, the symmetric pairwise minimum identities `Scheduling.singleMachineCost_eq_diag_add_sum_min_of_isWSPT` and `Scheduling.singleMachineCost_eq_half_diag_add_half_sum_min_of_isWSPT`, the exact reindexed permutation expansion `Scheduling.singleMachineCost_comp_perm_eq`, Smith's permutation optimality inequality `Scheduling.singleMachineCost_le_comp_perm` (`Scheduling.smith_rule`), and the lower bound `Scheduling.singleMachineCost_le_of_perm_prefix_le` for any completion-time vector dominating sequential prefix sums along a permutation.
3. **Eastman–Even–Isaacs parallel-machine bounds (Eastman, Even, and Isaacs, 1964)**:
- the volume-preservation lower bound `Scheduling.one_div_mul_singleMachineCost_le_of_perm_prefix_le`;
- the machine-partition weighted completion objective `Scheduling.machinePartitionCost`, its sum-of-squares telescoping decomposition via `Scheduling.deltaQ`, and the Eastman–Even–Isaacs (1964, Theorem 1) Cauchy–Schwarz lower bounds `Scheduling.eastman_machinePartition_sub_half_diag_lower_bound`, `Scheduling.eastman_machinePartition_lower_bound_with_diag_corr`, and `Scheduling.eastman_machinePartition_lower_bound`;
- the Eastman–Even–Isaacs WSPT parallel-machine upper bounds `Scheduling.weightedSum_le_diag_add_strictPrefix_div` and `Scheduling.weightedSum_le_diag_add_singleMachineCost_div`.
4. **Concrete benchmark witnesses**: explicit two-job and three-job instances verifying WSPT optimality, strict suboptimality of non-WSPT permutations, and strict positivity of the Eastman–Even–Isaacs diagonal correction term.

**Main declarations**

- **WSPT order and single-machine cost**: `Scheduling.IsWSPT`, `Scheduling.isWSPT_def`, `Scheduling.isWSPT_iff`, `Scheduling.isWSPT_iff_div_le`, `Scheduling.diagWeightedCompletion`, `Scheduling.diagWeightedCompletion_nonneg`, `Scheduling.diagWeightedCompletion_comp_perm`, `Scheduling.prefixProcSum`, `Scheduling.strictPrefixProcSum`, `Scheduling.prefixProcSum_eq_strictPrefixProcSum_add`, `Scheduling.strictPrefixProcSum_le_prefixProcSum`, `Scheduling.singleMachineCost`, `Scheduling.singleMachineCost_nonneg`, `Scheduling.diagWeightedCompletion_le_singleMachineCost`.
- **Smith's rule and pairwise decomposition**: `Scheduling.sum_fin_sq_eq_diag_add_lt`, `Scheduling.singleMachineCost_eq_diag_add_strictPrefix`, `Scheduling.singleMachineCost_eq_diag_add_sum_lt`, `Scheduling.singleMachineCost_eq_diag_add_sum_min_of_isWSPT`, `Scheduling.singleMachineCost_eq_half_diag_add_half_sum_min_of_isWSPT`, `Scheduling.singleMachineCost_comp_perm_eq`, `Scheduling.singleMachineCost_le_comp_perm`, `Scheduling.smith_rule`, `Scheduling.singleMachineCost_le_of_perm_prefix_le`.
- **Eastman–Even–Isaacs parallel-machine bounds**: `Scheduling.one_div_mul_singleMachineCost_le_of_perm_prefix_le`, `Scheduling.machinePartitionCost`, `Scheduling.machinePartitionCost_eq_sum_machines`, `Scheduling.deltaQ`, `Scheduling.deltaQ_nonneg`, `Scheduling.sum_deltaQ_eq_div`, `Scheduling.two_mul_machinePartitionCost_sub_diag_eq_sum_sq`, `Scheduling.two_mul_singleMachineCost_sub_diag_eq_sum_sq`, `Scheduling.eastman_machinePartition_sub_half_diag_lower_bound`, `Scheduling.eastman_machinePartition_lower_bound_with_diag_corr`, `Scheduling.eastman_machinePartition_lower_bound`, `Scheduling.weightedSum_le_diag_add_strictPrefix_div`, `Scheduling.weightedSum_le_diag_add_singleMachineCost_div`.

**Literature-linked results**

- *theorem, close match* — WSPT ratio ordering characterization, permutation invariance of diagonal weights, adjacent-swap optimality witness, and Eastman-Even-Isaacs parallel-machine benchmark. (4 declarations; Weiss 1992)

**Sources**: [Weiss 1992](https://doi.org/10.1287/moor.17.2.255), *Turnpike Optimality of Smith's Rule in Parallel Machines Stochastic Scheduling*; [Belouadah, Posner & Potts 1992](https://doi.org/10.1016/0166-218x(92)90255-9), *Scheduling with release dates on a single machine to minimize total weighted completion time*


