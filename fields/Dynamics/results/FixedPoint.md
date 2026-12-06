# Fixed Point

Area `PaperLib.Dynamics.FixedPoint` of DeepMind's PaperLib: 11 modules, 551 public theorems, 125 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BooleanNetwork` | 42 | Boolean Networks, Interaction Graphs, and Fixed-Point Dynamics |
| `BooleanNetwork/Basic` | 50 | Threshold Boolean Networks, Interaction Graphs, and Signed Cycles |
| `BooleanNetwork/Dynamics` | 28 | Update Graphs, Monotonicity, DAG Convergence, and Positive Cycles |
| `BooleanNetwork/Schedule` | 54 | Update Schedules, Block-Parallel Modes, and Anteriority Partial Orders |
| `BooleanNetwork/TuringSimulation` | 74 | Bounded-Time Turing Machine Simulation by Threshold Boolean Networks |
| `BooleanNetworkCycles` | 12 | Cycle Structure, Subdivisions, and Product Dynamics of Boolean Networks |
| `HomogeneousGreenGauge` | 63 | Euler Homogeneity and Homogeneous Dynamical Green's Gauges |
| `MonotoneMap/DancerHess` | 19 | The Dancer–Hess Basin Dichotomy on Orthant Order Intervals |
| `MonotoneMap/OrthantOrder` | 107 | Discrete Basins, Generalized-Quadrant Orderings, and Monotone Box Convergence |
| `MonotoneMap/QuadraticJury` | 93 | Quadratic Jury Root Location and Planar Fixed-Point Stability |
| `PowerTwoCycles` | 9 | Power-of-Two Limit Cycles for Vertex-Disjoint Cycle Digraphs |

### Boolean Networks, Interaction Graphs, and Fixed-Point Dynamics

`PaperLib.Dynamics.FixedPoint.BooleanNetwork` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoint/BooleanNetwork.lean) · 42 public theorems · 28 definitions · 1,327 lines

This module develops foundational definitions and theorems for Boolean networks on finite vertex sets, including essential dependency, interaction graphs, Robert's theorem for acyclic interaction graphs, and chordless cycle contexts with their dynamical trichotomy.

**Main definitions**

- `PaperLib.BooleanNetwork.DependsEssentially`: essential dependence of component `v` on `u`.
- `PaperLib.BooleanNetwork.interactionGraph`: the interaction digraph `G_f` of a Boolean network.
- `PaperLib.BooleanNetwork.NetworksOver`, `ZeroFixingNetworks`, `UniqueFixedPointZero`: sets of Boolean networks realizing a given interaction digraph `G`.
- `PaperLib.BooleanNetwork.IsUFPDynamic`: existence of a network over `G` with a unique fixed point.
- `PaperLib.BooleanNetwork.IsFixedBy`, `ConvergesTo`: partial configuration invariance and convergence.
- `PaperLib.BooleanNetwork.IsChordlessCycle`, `IsCycleDigraph`: chordless cycles and cycle digraphs.
- `PaperLib.BooleanNetwork.IsAcyclicContext`, `IsPositiveContext`, `IsNegativeContext`: contexts for a chordless cycle.

**Main results**

- `PaperLib.BooleanNetwork.depends_only_on_inNeighbors`: local functions depend only on their in-neighbors in the interaction graph.
- `PaperLib.BooleanNetwork.exists_mem_zeroFixingNetworks` and `PaperLib.BooleanNetwork.exists_mem_uniqueFixedPointZero_of_isUFPDynamic`: normalization of fixed points to the all-zero configuration.
- `PaperLib.BooleanNetwork.robert_local` and `PaperLib.BooleanNetwork.robert_global`: local and global forms of Robert's theorem for acyclic interaction graphs.
- `PaperLib.BooleanNetwork.context_trichotomy`, `acyclicContext_fixed_and_converges`, `positiveContext_two_fixed`, `negativeContext_period`: dynamical classification of contexts of a chordless cycle.

**Sources**: [Mehlhorn 1984](https://doi.org/10.1007/978-3-642-69900-9), *Data Structures and Algorithms 3*; [Demongeot, Noual & Sené 2012](https://doi.org/10.1016/j.dam.2011.11.005), *Combinatorics of Boolean automata circuits dynamics*; [Robert 1986](https://doi.org/10.1007/978-3-642-61607-5), *Discrete Iterations*


### Threshold Boolean Networks, Interaction Graphs, and Signed Cycles

`PaperLib.Dynamics.FixedPoint.BooleanNetwork.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoint/BooleanNetwork/Basic.lean) · 50 public theorems · 17 definitions · 916 lines

This module develops the algebraic and graph-theoretic foundations of Boolean networks on arbitrary and finite node types `V`:

1. **Heaviside step function and threshold Boolean networks**: `PaperLib.Dynamics.heaviside`, `PaperLib.Dynamics.ThresholdNetwork`, and the induced threshold transition map `PaperLib.Dynamics.ThresholdNetwork.eval`, together with characterization lemmas (`heaviside_eq_true_iff`, `heaviside_eq_false_iff`, `heaviside_monotone`, `ThresholdNetwork.eval_apply_eq_true_iff`, `ThresholdNetwork.eval_apply_eq_false_iff`).
2. **Block and atomic updates**: `PaperLib.Dynamics.updateBlock` and `PaperLib.Dynamics.updateNode`, with membership/non-membership evaluation rules, empty/universal block identities, and fixed-point preservation (`updateBlock_empty`, `updateBlock_univ`, `updateBlock_eq_self_of_fixed`).
3. **Essential dependency and interaction digraphs**: `PaperLib.Dynamics.DependsOn`, `PaperLib.Dynamics.dependencyDigraph`, and `PaperLib.Dynamics.ThresholdNetwork.interactionDigraph`.
4. **Interaction signs and signed digraphs**: `PaperLib.Dynamics.InteractionSign` (as a two-element commutative group), `PaperLib.Dynamics.SignedDigraph` with subgraph ordering, underlying unsigned projection `SignedDigraph.toDigraph`, simple signed cycles `SignedDigraph.IsSimpleCycle`, and `SignedDigraph.HasPositiveCycle` / `SignedDigraph.HasNegativeCycle`.
5. **Signed interaction graphs and basic structural results**: `PaperLib.Dynamics.signedInteractionGraph`, `PaperLib.Dynamics.ThresholdNetwork.signedInteractionGraph`, dependency locality (`PaperLib.Dynamics.eval_eq_of_not_dependsOn`), threshold graph inclusions and unsigned projections, finite-orbit preperiodicity via `Dynamics.singlePreperiodicSet`, and signed 3-cycle witnesses on `Fin 3`.

**Main declarations**

- `PaperLib.Dynamics.heaviside`, `PaperLib.Dynamics.ThresholdNetwork`, `PaperLib.Dynamics.ThresholdNetwork.eval`
- `PaperLib.Dynamics.updateBlock`, `PaperLib.Dynamics.updateNode`, `PaperLib.Dynamics.updateBlock_empty`, `PaperLib.Dynamics.updateBlock_univ`, `PaperLib.Dynamics.updateBlock_eq_self_of_fixed`
- `PaperLib.Dynamics.DependsOn`, `PaperLib.Dynamics.dependencyDigraph`, `PaperLib.Dynamics.ThresholdNetwork.interactionDigraph`
- `PaperLib.Dynamics.InteractionSign`, `PaperLib.Dynamics.SignedDigraph`, `PaperLib.Dynamics.SignedDigraph.toDigraph`, `PaperLib.Dynamics.SignedDigraph.IsSimpleCycle`, `PaperLib.Dynamics.SignedDigraph.HasPositiveCycle`, `PaperLib.Dynamics.SignedDigraph.HasNegativeCycle`
- `PaperLib.Dynamics.signedInteractionGraph`, `PaperLib.Dynamics.ThresholdNetwork.signedInteractionGraph`
- `PaperLib.Dynamics.eval_eq_of_not_dependsOn`, `PaperLib.Dynamics.ThresholdNetwork.dependencyDigraph_le`, `PaperLib.Dynamics.ThresholdNetwork.signedInteractionGraph_le`, `PaperLib.Dynamics.signedInteractionGraph_toDigraph`, `PaperLib.Dynamics.ThresholdNetwork.signedInteractionGraph_toDigraph`, `PaperLib.Dynamics.finite_mem_singlePreperiodicSet`, `PaperLib.Dynamics.exists_iterate_isPeriodicPt`, `PaperLib.Dynamics.exists_fin_three_threshold_pos_cycle_no_neg`, `PaperLib.Dynamics.exists_fin_three_threshold_neg_cycle_no_pos`

**Literature-linked results**

- *theorem, close match* — Proves threshold evaluation characterizations, monotonicity, and basic graph-theoretic properties of signed interaction graphs. (45 declarations; Robert 1986; Thomas 1978; Aracena 2008)

**Sources**: [Robert 1986](https://doi.org/10.1007/978-3-642-61607-5), *Discrete Iterations*; [Thomas 1978](https://doi.org/10.1016/0022-5193(78)90127-3), *Logical analysis of systems comprising feedback loops*; [Aracena 2008](https://doi.org/10.1007/s11538-008-9304-7), *Maximum Number of Fixed Points in Regulatory Boolean Networks*


### Update Graphs, Monotonicity, DAG Convergence, and Positive Cycles

`PaperLib.Dynamics.FixedPoint.BooleanNetwork.Dynamics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoint/BooleanNetwork/Dynamics.lean) · 28 public theorems · 4 definitions · 1,353 lines

This module develops the four classical dynamical theorems linking Boolean network update schedules and signed/unsigned interaction graphs on arbitrary and finite node types `V`:

1. **Update labels and update graphs**: `PaperLib.Dynamics.UpdateLabel`, `PaperLib.Dynamics.PeriodicSchedule.updateLabel`, and `PaperLib.Dynamics.UpdateGraphEq`, with monotonicity, reflexivity, symmetry, and transitivity.
2. **Aracena's update-graph invariance theorem**: the prefix-evaluation formula `PaperLib.Dynamics.PeriodicSchedule.globalTransition_blockSequential_apply` on arbitrary node types `V`, and global transition equality `PaperLib.Dynamics.globalTransition_eq_of_updateGraphEq` and `PaperLib.Dynamics.ThresholdNetwork.globalTransition_eq_of_updateGraphEq` for block-sequential schedules sharing the same update graph on `dependencyDigraph f` or `N.interactionDigraph`.
3. **Goles–Martínez fixed-point theorem**: monotonicity of fixed points `PaperLib.Dynamics.isFixedPt_globalTransition_of_isFixedPt` for arbitrary periodic schedules, exact fixed-point invariance `PaperLib.Dynamics.isFixedPt_globalTransition_iff_of_isBlockSequential` for block-sequential schedules on arbitrary node types, and a three-node positive-cycle witness `PaperLib.Dynamics.exists_fin_three_fair_fixed_not_parallel_fixed` showing strict failure for non-sequential fair schedules (`2` parallel fixed points vs `4` under `[{1, 2}, {0, 2}, {0, 1}]`).
4. **Robert's DAG unique-attractor theorem and fairness sharpness**: unique fixed point `PaperLib.Dynamics.existsUnique_isFixedPt_of_isAcyclic`, global finite-time convergence `PaperLib.Dynamics.iterate_globalTransition_eq_of_isAcyclic` in `Fintype.card V` steps, unique fixed point of `δ.globalTransition f`, elimination of nontrivial periodic orbits `PaperLib.Dynamics.isPeriodicPt_eq_of_isAcyclic`, threshold specializations under `N.interactionDigraph.IsAcyclic`, and the two-node non-fair sharpness witness `PaperLib.Dynamics.exists_fin_two_threshold_acyclic_not_isFair_two_fixed`.
5. **Thomas's positive-cycle theorem and schedule-family sharpness**: existence of a simple positive cycle in `signedInteractionGraph f` from two distinct fixed points (`PaperLib.Dynamics.hasPositiveCycle_of_two_fixedPoints`), block-sequential and threshold forms, and sharpness witnesses on `Fin 2` (general fair schedules) and `Fin 5` (block-parallel schedules) showing multistationarity without positive cycles outside block-sequential schedules.

**Main declarations**

- `PaperLib.Dynamics.UpdateLabel`, `PaperLib.Dynamics.PeriodicSchedule.updateLabel`, `PaperLib.Dynamics.UpdateGraphEq`
- `PaperLib.Dynamics.PeriodicSchedule.globalTransition_blockSequential_apply`, `PaperLib.Dynamics.globalTransition_eq_of_updateGraphEq`, `PaperLib.Dynamics.ThresholdNetwork.globalTransition_eq_of_updateGraphEq`
- `PaperLib.Dynamics.isFixedPt_globalTransition_of_isFixedPt`, `PaperLib.Dynamics.isFixedPt_globalTransition_iff_of_isBlockSequential`, `PaperLib.Dynamics.exists_fin_three_fair_fixed_not_parallel_fixed`
- `PaperLib.Dynamics.existsUnique_isFixedPt_of_isAcyclic`, `PaperLib.Dynamics.iterate_globalTransition_eq_of_isAcyclic`, `PaperLib.Dynamics.existsUnique_isFixedPt_globalTransition_of_isAcyclic`, `PaperLib.Dynamics.isPeriodicPt_eq_of_isAcyclic`, `PaperLib.Dynamics.ThresholdNetwork.existsUnique_isFixedPt_of_isAcyclic`, `PaperLib.Dynamics.ThresholdNetwork.iterate_globalTransition_eq_of_isAcyclic`, `PaperLib.Dynamics.ThresholdNetwork.existsUnique_isFixedPt_globalTransition_of_isAcyclic`, `PaperLib.Dynamics.ThresholdNetwork.isPeriodicPt_eq_of_isAcyclic`, `PaperLib.Dynamics.exists_fin_two_threshold_acyclic_not_isFair_two_fixed`
- `PaperLib.Dynamics.hasPositiveCycle_of_two_fixedPoints`, `PaperLib.Dynamics.hasPositiveCycle_of_two_fixedPoints_blockSequential`, `PaperLib.Dynamics.ThresholdNetwork.hasPositiveCycle_of_two_fixedPoints`, `PaperLib.Dynamics.ThresholdNetwork.hasPositiveCycle_of_two_fixedPoints_blockSequential`, `PaperLib.Dynamics.exists_fin_two_threshold_neg_cycle_no_pos_fair_four_fixed`, `PaperLib.Dynamics.exists_fin_five_threshold_neg_cycle_no_pos_blockParallel_two_fixed`

**Literature-linked results**

- *theorem, exact match* — Proves Aracena's update-graph invariance theorem showing block-sequential schedules with identical update graphs induce identical global transitions. (10 declarations; Aracena, Demongeot, Fanchon & Montalva 2013; Goles & Noual 2010)
- *theorem, exact match* — Proves fixed-point invariance across block-sequential schedules and fair-schedule separation counterexamples. (3 declarations; Robert 1986; Aracena, Demongeot, Fanchon & Montalva 2013)
- *theorem, exact match* — Proves Robert's discrete-iteration theorem that acyclic Boolean networks converge in finite time to a unique global fixed point under every fair schedule. (9 declarations; Robert 1986)
- *theorem, exact match* — Proves Thomas's first rule (Aracena / Remy–Ruet–Thieffry) that multiple fixed points require a positive cycle in the signed interaction graph, with sharpness counterexamples. (6 declarations; Thomas 1978; Aracena 2008; Remy, Ruet & Thieffry 2008)

**Sources**: [Robert 1986](https://doi.org/10.1007/978-3-642-61607-5), *Discrete Iterations*; [Aracena, Demongeot, Fanchon & Montalva 2013](https://doi.org/10.1016/j.mbs.2013.01.007), *On the number of different dynamics in Boolean networks with deterministic update schedules*; [Goles & Noual 2010](https://doi.org/10.46298/dmtcs.2762), *Block-sequential update schedules and Boolean automata circuits*; [Thomas 1978](https://doi.org/10.1016/0022-5193(78)90127-3), *Logical analysis of systems comprising feedback loops*; [Aracena 2008](https://doi.org/10.1007/s11538-008-9304-7), *Maximum Number of Fixed Points in Regulatory Boolean Networks*; [Remy, Ruet & Thieffry 2008](https://doi.org/10.1016/j.aam.2007.11.003), *Graphic requirements for multistability and attractive cycles in a Boolean dynamical framework*


### Update Schedules, Block-Parallel Modes, and Anteriority Partial Orders

`PaperLib.Dynamics.FixedPoint.BooleanNetwork.Schedule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoint/BooleanNetwork/Schedule.lean) · 54 public theorems · 20 definitions · 1,262 lines

This module develops the theory of update schedules for Boolean networks on arbitrary and finite node types `V`:

1. **Periodic and fair schedules**: `PaperLib.Dynamics.PeriodicSchedule`, period `PaperLib.Dynamics.PeriodicSchedule.period`, ordered global transition `PaperLib.Dynamics.PeriodicSchedule.globalTransition`, transition digraph `PaperLib.Dynamics.PeriodicSchedule.transitionDigraph`, guarded step trajectory `PaperLib.Dynamics.PeriodicSchedule.completeTrajectory`, fairness `PaperLib.Dynamics.PeriodicSchedule.IsFair`, empty schedule `PaperLib.Dynamics.emptySchedule`, strong ergodicity `PaperLib.Dynamics.IsStrongErgodic`, and the characterization `PaperLib.Dynamics.isFair_iff_isStrongErgodic`.
2. **Block-sequential, parallel, and sequential schedules**: `PaperLib.Dynamics.PeriodicSchedule.IsBlockSequential`, unique block-index map `PaperLib.Dynamics.PeriodicSchedule.blockIdx`, the parallel schedule `PaperLib.Dynamics.parallelSchedule`, sequential schedules `PaperLib.Dynamics.PeriodicSchedule.IsSequential` and `PaperLib.Dynamics.sequentialSchedule`, the equivalence `PaperLib.Dynamics.sequentialScheduleEquiv`, `Fintype` instance `PaperLib.Dynamics.instFintypeSubtypeIsSequential`, and the factorial count `PaperLib.Dynamics.card_isSequential_eq_factorial`.
3. **Block-parallel schedules, anteriorities, and intersection**: `PaperLib.Dynamics.BlockParallelSchedule`, canonical LCM period `PaperLib.Dynamics.BlockParallelSchedule.canonicalPeriod`, periodic realization `PaperLib.Dynamics.BlockParallelSchedule.toPeriodicSchedule`, `PaperLib.Dynamics.PeriodicSchedule.IsBlockParallel`, the acyclic anteriority digraph `PaperLib.Dynamics.BlockParallelSchedule.anteriorityDigraph` and partial order `PaperLib.Dynamics.BlockParallelSchedule.anteriorityOrder`, cardinality bounds and extremal characterizations, the exact intersection theorem `PaperLib.Dynamics.isBlockParallel_and_isBlockSequential_iff`, and strict-inclusion witnesses showing block-sequential and block-parallel schedules form a proper subfamily of fair schedules whenever `3 ≤ Fintype.card V`.

**Main declarations**

- `PaperLib.Dynamics.PeriodicSchedule`, `PaperLib.Dynamics.PeriodicSchedule.period`, `PaperLib.Dynamics.PeriodicSchedule.globalTransition`, `PaperLib.Dynamics.PeriodicSchedule.transitionDigraph`, `PaperLib.Dynamics.PeriodicSchedule.completeTrajectory`, `PaperLib.Dynamics.PeriodicSchedule.IsFair`, `PaperLib.Dynamics.emptySchedule`, `PaperLib.Dynamics.IsStrongErgodic`, `PaperLib.Dynamics.isFair_iff_isStrongErgodic`
- `PaperLib.Dynamics.PeriodicSchedule.IsBlockSequential`, `PaperLib.Dynamics.PeriodicSchedule.blockIdx`, `PaperLib.Dynamics.parallelSchedule`, `PaperLib.Dynamics.eq_parallelSchedule_of_period_eq_one`, `PaperLib.Dynamics.PeriodicSchedule.IsSequential`, `PaperLib.Dynamics.sequentialSchedule`, `PaperLib.Dynamics.sequentialScheduleEquiv`, `PaperLib.Dynamics.instFintypeSubtypeIsSequential`, `PaperLib.Dynamics.card_isSequential_eq_factorial`
- `PaperLib.Dynamics.BlockParallelSchedule`, `PaperLib.Dynamics.BlockParallelSchedule.canonicalPeriod`, `PaperLib.Dynamics.BlockParallelSchedule.toPeriodicSchedule`, `PaperLib.Dynamics.PeriodicSchedule.IsBlockParallel`, `PaperLib.Dynamics.BlockParallelSchedule.anteriorityDigraph`, `PaperLib.Dynamics.BlockParallelSchedule.isAcyclic_anteriorityDigraph`, `PaperLib.Dynamics.BlockParallelSchedule.anteriorityOrder`, `PaperLib.Dynamics.BlockParallelSchedule.one_le_card_sequences`, `PaperLib.Dynamics.BlockParallelSchedule.card_sequences_le_card`, `PaperLib.Dynamics.BlockParallelSchedule.card_sequences_eq_one_iff_isSequential`, `PaperLib.Dynamics.BlockParallelSchedule.card_sequences_eq_card_iff_eq_parallelSchedule`, `PaperLib.Dynamics.isBlockParallel_and_isBlockSequential_iff`, `PaperLib.Dynamics.exists_isBlockParallel_and_isBlockSequential`, `PaperLib.Dynamics.exists_fin_three_isFair_not_isBlockSequential_not_isBlockParallel`, `PaperLib.Dynamics.exists_isFair_not_isBlockSequential_not_isBlockParallel_of_three_le_card`

**Literature-linked results**

- *theorem, exact match* — Proves strong ergodicity characterizations, sequential schedule bijections, anteriority partial order properties, and the block-sequential/block-parallel intersection theorem. (53 declarations; Robert 1986; Goles & Noual 2010; Demongeot & Sené 2020; Aracena, Demongeot, Fanchon & Montalva 2013)

**Sources**: [Robert 1986](https://doi.org/10.1007/978-3-642-61607-5), *Discrete Iterations*; [Goles & Noual 2010](https://doi.org/10.46298/dmtcs.2762), *Block-sequential update schedules and Boolean automata circuits*; [Demongeot & Sené 2020](https://doi.org/10.1007/s11047-019-09779-x), *About block-parallel Boolean networks: a position paper*; [Aracena, Demongeot, Fanchon & Montalva 2013](https://doi.org/10.1016/j.mbs.2013.01.007), *On the number of different dynamics in Boolean networks with deterministic update schedules*


### Bounded-Time Turing Machine Simulation by Threshold Boolean Networks

`PaperLib.Dynamics.FixedPoint.BooleanNetwork.TuringSimulation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoint/BooleanNetwork/TuringSimulation.lean) · 74 public theorems · 10 definitions · 1,101 lines

This module formalizes the bounded-time simulation of deterministic single-tape finitary Turing machines (`FinitaryTM n`) by explicit bipartite threshold Boolean networks (`ThresholdNetwork`) under both parallel updating and a two-block block-sequential update schedule:

1. **Bipartite node architecture and network weights**: `PaperLib.Dynamics.TuringNode`, separating the configuration layer (`st`, `hd`, `tp`) and the rule layer (`fire`, `haltLatch`, `hhd`, `pres`), with explicit finiteness (`Fintype`), layer finsets (`turingConfigLayer`, `turingRuleLayer`), and integer weights in `{-1, 0, 1, 2}` and thresholds in `{1, 2, 3}` (`PaperLib.Dynamics.turingWeight`, `PaperLib.Dynamics.turingThreshold`, `PaperLib.Dynamics.turingNetwork`).
2. **Exact evaluation and canonical configuration encoding**: coordinatewise evaluation laws on the rule and configuration layers (`PaperLib.Dynamics.turingNetwork_eval_fire_true`, `PaperLib.Dynamics.turingNetwork_eval_fire_false`, `PaperLib.Dynamics.turingNetwork_eval_haltLatch`, `PaperLib.Dynamics.turingNetwork_eval_hhd`, `PaperLib.Dynamics.turingNetwork_eval_pres`, `PaperLib.Dynamics.turingNetwork_eval_config_eq_true_iff`), layer decoupling, and the canonical encoding `PaperLib.Dynamics.turingEncode`.
3. **Single-step and multi-step trajectory correspondence**: exact agreement of two parallel steps (`((parallelSchedule _).globalTransition N.eval)^[2]`) and one block-sequential step (`(turingSchedule n T).globalTransition N.eval`) with `M.step` for all head positions `< T` (`PaperLib.Dynamics.turingNetwork_iterate_two_turingEncode`, `PaperLib.Dynamics.globalTransition_turingSchedule_turingEncode`), multi-step trajectory agreement up to horizon `T` (`PaperLib.Dynamics.turingNetwork_iterate_two_mul_evalSteps`, `PaperLib.Dynamics.iterate_turingSchedule_evalSteps`), halting readout at `st .halt`, fixed-point persistence once halted, and explicit halting and non-halting `1`-work-state witnesses (`PaperLib.Dynamics.turingNetwork_finitaryHaltTM`, `PaperLib.Dynamics.turingNetwork_finitaryLoopTM`).

**Main declarations**

- `PaperLib.Dynamics.TuringNode`, `PaperLib.Dynamics.TuringNode.equivSum`, `PaperLib.Dynamics.TuringNode.isConfigLayer`, `PaperLib.Dynamics.turingConfigLayer`, `PaperLib.Dynamics.turingRuleLayer`
- `PaperLib.Dynamics.turingWeight`, `PaperLib.Dynamics.turingThreshold`, `PaperLib.Dynamics.turingNetwork`, `PaperLib.Dynamics.turingWeight_mem`, `PaperLib.Dynamics.turingThreshold_mem`, `PaperLib.Dynamics.turingSchedule`, `PaperLib.Dynamics.isBlockSequential_turingSchedule`, `PaperLib.Dynamics.turingEncode`
- `PaperLib.Dynamics.turingNetwork_iterate_two_turingEncode`, `PaperLib.Dynamics.globalTransition_parallelSchedule_iterate_two_turingEncode`, `PaperLib.Dynamics.globalTransition_turingSchedule_turingEncode`, `PaperLib.Dynamics.turingNetwork_iterate_two_mul_evalSteps`, `PaperLib.Dynamics.iterate_parallelSchedule_turingNetwork_two_mul_evalSteps`, `PaperLib.Dynamics.iterate_turingSchedule_evalSteps`, `PaperLib.Dynamics.haltsInSteps_iff_turingNetwork_parallel`, `PaperLib.Dynamics.haltsInSteps_iff_turingNetwork_turingSchedule`, `PaperLib.Dynamics.isFixedPt_turingNetwork_of_haltsInSteps`, `PaperLib.Dynamics.turingNetwork_finitaryHaltTM`, `PaperLib.Dynamics.turingNetwork_finitaryLoopTM`

**Literature-linked results**

- *theorem, close match* — Proves faithful bounded-time Turing machine simulation by explicit bipartite threshold Boolean networks under both parallel and two-block block-sequential updates. (74 declarations; Siegelmann & Sontag 1991; Robert 1986)

**Sources**: [Robert 1986](https://doi.org/10.1007/978-3-642-61607-5), *Discrete Iterations*; [Siegelmann & Sontag 1991](https://doi.org/10.1016/0893-9659(91)90080-f), *Turing computability with neural nets*


### Cycle Structure, Subdivisions, and Product Dynamics of Boolean Networks

`PaperLib.Dynamics.FixedPoint.BooleanNetworkCycles` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoint/BooleanNetworkCycles.lean) · 12 public theorems · 4 definitions · 1,499 lines

This module extends `PaperLib.Dynamics.FixedPoint.BooleanNetwork` with structural and periodic-orbit theorems for Boolean networks and finite transformations:

- The ear-decomposition characterization of UFP-dynamic strongly connected digraphs.
- Invariance of UFP-dynamics under arc subdivision.
- The exact product formula for limit-cycle multiplicities of finite transformations, together with lower-bound and preservation lemmas for products of transformations.

**Main definitions**

- `PaperLib.BooleanNetwork.subdivideArc`: subdivide a single directed arc `(a, b)` in a digraph.
- `PaperLib.BooleanNetwork.limitCycleCount`: the number `n_ℓ(f)` of limit cycles of length `ℓ`.
- `PaperLib.BooleanNetwork.prodTransform`: the coordinatewise product of a finite family of transformations.

**Main results**

- `PaperLib.BooleanNetwork.isUFPDynamic_iff_not_isCycleDigraph`: a finite strongly connected digraph is UFP-dynamic if and only if it is not a cycle digraph.
- `PaperLib.BooleanNetwork.isUFPDynamic_subdivideArc_iff`: subdividing an arc preserves UFP-dynamics.
- `PaperLib.BooleanNetwork.product_periodic_count_eq`, `PaperLib.BooleanNetwork.two_copies_limit_cycles`, `PaperLib.BooleanNetwork.unique_copy_limit_cycles`: limit-cycle multiplicity identities and bounds for products of finite transformations.

**Sources**: [Bang‐Jensen & Gutin 2008](https://doi.org/10.1007/978-1-84800-998-1), *Digraphs*; [Demongeot, Noual & Sené 2012](https://doi.org/10.1016/j.dam.2011.11.005), *Combinatorics of Boolean automata circuits dynamics*


### Euler Homogeneity and Homogeneous Dynamical Green's Gauges

`PaperLib.Dynamics.FixedPoint.HomogeneousGreenGauge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoint/HomogeneousGreenGauge.lean) · 63 public theorems · 4 definitions · 1,315 lines

Flags: 1 formalization caveat

Building on `PaperLib.Dynamics.DiscreteStability.Basic`, this module develops global dynamics of positively homogeneous maps on cones and the nonnegative orthant, proved unconditionally under standard Lean axioms:

1. **$\ell^1$ gauge, nonnegative orthant, and simplex criterion (`PaperLib.Dynamics.l1Norm`, `PaperLib.Dynamics.nonnegOrthant`, `PaperLib.Dynamics.IsPosHomogeneousOn`, `PaperLib.Dynamics.simplexCrit`)**: $\ell^1$ gauge and norm equivalence on `Fin n → ℝ`, degree-$d$ positive homogeneity, vanishing at $0$, and two-sided degree-$d$ bounds ($d > 0$) via the unit $\ell^1$-simplex.
2. **Euler homogeneity and non-attraction (`PaperLib.Dynamics.hasFDerivAt_smul_eq_of_isPosHomogeneous`, `PaperLib.Dynamics.mem_complexifiedSpectrum_of_isFixedPt_of_isPosHomogeneous`, `PaperLib.Dynamics.not_isDiscreteAttractingPt_of_isPosHomogeneous`, `PaperLib.Dynamics.isDiscreteNonhyperbolicPt_of_isFixedPt_of_isPosHomogeneous_one`)**: Euler's identity $D F(x)(x) = d \, F(x)$, spectral inclusion $d \in \sigma_{\mathbb{C}}(D F(x)_{\mathbb{C}})$, and non-attraction for $d \ge 1$.
3. **Homogeneous degree-$d$ Green's gauge (`PaperLib.Dynamics.homogGreenGauge`)**: for any real degree $d > 1$, the logarithmic telescoping gauge $\Phi_{d, F}(x) = \lim_{m \to \infty} \|F^m(x)\|_1^{d^{-m}}$, uniform convergence, two-sided linear bounds $a^{1/(d-1)} \|x\|_1 \le \Phi_{d, F}(x) \le b^{1/(d-1)} \|x\|_1$, continuity, degree-$1$ homogeneity, $\Phi_{d, F}(F(x)) = \Phi_{d, F}(x)^d$, basin trichotomy, compact invariant $\Sigma_1$, envelope monotonicity, comparison, and sub- and super-solution criteria.

**Main definitions**

- `PaperLib.Dynamics.l1Norm`, `PaperLib.Dynamics.nonnegOrthant`, `PaperLib.Dynamics.IsPosHomogeneousOn`, `PaperLib.Dynamics.homogGreenGauge`.

**Main results**

- `PaperLib.Dynamics.norm_le_l1Norm`, `PaperLib.Dynamics.l1Norm_le_mul_norm`, `PaperLib.Dynamics.l1Norm_euclidean_bounds`, `PaperLib.Dynamics.apply_zero_of_continuousOn_nonnegOrthant`, `PaperLib.Dynamics.simplexCrit`.
- `PaperLib.Dynamics.hasFDerivAt_smul_eq_of_isPosHomogeneousReal`, `PaperLib.Dynamics.hasFDerivAt_smul_eq_of_isPosHomogeneous`, `PaperLib.Dynamics.real_mem_complexifiedSpectrum_of_apply_eq_smul`, `PaperLib.Dynamics.mem_complexifiedSpectrum_of_isFixedPt_of_isPosHomogeneousReal`, `PaperLib.Dynamics.mem_complexifiedSpectrum_of_isFixedPt_of_isPosHomogeneous`, `PaperLib.Dynamics.not_isDiscreteAttractingPt_of_isPosHomogeneousReal`, `PaperLib.Dynamics.not_isDiscreteAttractingPt_of_isPosHomogeneous`, `PaperLib.Dynamics.isDiscreteNonhyperbolicPt_of_isFixedPt_of_isPosHomogeneous_one`.
- `PaperLib.Dynamics.tendsto_l1Norm_rpow_homogGreenGauge`, `PaperLib.Dynamics.dist_rescaledLog_le_of_le`, `PaperLib.Dynamics.tendstoUniformlyOn_rescaledLog`, `PaperLib.Dynamics.homogGreenGauge_bounds`, `PaperLib.Dynamics.homogGreenGauge_pos`, `PaperLib.Dynamics.continuousOn_homogGreenGauge`, `PaperLib.Dynamics.homogGreenGauge_smul`, `PaperLib.Dynamics.homogGreenGauge_apply`, `PaperLib.Dynamics.homogGreenGauge_iterate`, `PaperLib.Dynamics.tendsto_zero_iff_homogGreenGauge_lt_one`, `PaperLib.Dynamics.tendsto_norm_atTop_iff_one_lt_homogGreenGauge`, `PaperLib.Dynamics.isCompact_homogGreenGauge_eq_one`, `PaperLib.Dynamics.mapsTo_homogGreenGauge_eq_one`, `PaperLib.Dynamics.homogGreenGauge_eq_one_iff_not_tendsto`, `PaperLib.Dynamics.homogGreenGauge_apply_eq_one_iff`, `PaperLib.Dynamics.l1Norm_iterate_bounds_of_homogGreenGauge_eq_one`, `PaperLib.Dynamics.homogGreenGauge_eq_one_of_isPeriodicPt`, `PaperLib.Dynamics.homogGreenGauge_smul_eq_one_iff`, `PaperLib.Dynamics.envelope_lower_mono`, `PaperLib.Dynamics.envelope_upper_antitone`, `PaperLib.Dynamics.envelope_sandwich`, `PaperLib.Dynamics.homogGreenGauge_mono_of_monoOn`, `PaperLib.Dynamics.homogGreenGauge_lt_of_lt_of_monoOn`, `PaperLib.Dynamics.homogGreenGauge_le_of_le_fun`, `PaperLib.Dynamics.homogGreenGauge_le_of_apply_le_smul`, `PaperLib.Dynamics.tendsto_zero_of_apply_le_smul_lt_one`, `PaperLib.Dynamics.le_homogGreenGauge_of_smul_le_apply`, `PaperLib.Dynamics.tendsto_norm_atTop_of_one_lt_smul_le_apply`.

**Literature-linked results**

- *theorem, close match* — Simplex criterion for degree d > 0, uniform rescaled logarithmic convergence, continuity, degree-1 homogeneity, functional equation Φ_{d,F}(F(x)) = Φ_{d,F}(x)^d, basin trichotomy ({Φ_{d,F} &lt; 1}, compact invariant {Φ_{d,F} = 1}, {Φ_{d,F} > 1}), and monotone comparison for homogeneous degree d > 1 cone maps. (57 declarations; Lemmens & Nussbaum 2012)
- *theorem, close match* — Euler radial derivative identity DF(x)(x) = d F(x), eigenvalue inclusion d ∈ σ_ℂ(DF(x)) at nonzero fixed points, and non-attraction for d ≥ 1. (6 declarations; Wiggins 2003)

**Sources**: [Lemmens & Nussbaum 2012](https://doi.org/10.1017/cbo9781139026079), *Nonlinear Perron–Frobenius Theory*; [Wiggins 2003](https://doi.org/10.1007/b97481), *Introduction to Applied Nonlinear Dynamical Systems and Chaos*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*


### The Dancer–Hess Basin Dichotomy on Orthant Order Intervals

`PaperLib.Dynamics.FixedPoint.MonotoneMap.DancerHess` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoint/MonotoneMap/DancerHess.lean) · 19 public theorems · 1 definitions · 970 lines

This module establishes the finite-dimensional Dancer–Hess order-interval basin dichotomy for discrete-time monotone dynamical systems on `Fin n → ℝ` and planar cooperative and competitive systems on `ℝ × ℝ`:

1. **Unit-cube clamping retraction and fixed-point index calculations**: the coordinatewise retraction `PaperLib.Dynamics.unitCubeRetract` onto `Set.Icc 0 1`, fixed-point preservation for the clamped extension `T ∘ unitCubeRetract`, fixed-point index evaluations equal to `1` on `(-1, 2)^n`, `(-δ, δ)^n` (in the absence of small nonzero subsolutions), and `(1 - δ, 1 + δ)^n` (in the absence of close non-unit supersolutions), and the resulting existence of arbitrarily small nonzero subsolutions near `0` or arbitrarily close non-unit supersolutions near `1`.
2. **Dancer–Hess basin dichotomy on the unit cube and orthant intervals**: if a continuous order-preserving map fixes the endpoints of an order interval and admits no other fixed points in that interval, then the entire open interior of the order interval lies either in the discrete basin of attraction of the lower endpoint or in the discrete basin of attraction of the upper endpoint (`PaperLib.Dynamics.openUnitCube_subset_discreteBasin_or`, `PaperLib.Dynamics.interior_orthantInterval_subset_discreteBasin_or`).
3. **Planar cooperative and competitive specializations**: North-East cooperative and South-East competitive rectangle dichotomies on `ℝ × ℝ` (`PaperLib.Dynamics.interior_northEastInterval_subset_discreteBasin_or`, `PaperLib.Dynamics.Ioo_prod_subset_discreteBasin_or_of_isCooperativeOn`, `PaperLib.Dynamics.interior_southEastInterval_subset_discreteBasin_or`, `PaperLib.Dynamics.Ioo_prod_subset_discreteBasin_or_of_isCompetitiveOn`).
4. **Sharpness counterexamples on the planar unit square**: failure of the basin dichotomy when an interior fixed point `(1/2, 1/2)` is present (`PaperLib.Dynamics.exists_isCooperativeOn_unitSquare_three_fixedPts_split_interior`) and failure without order preservation even when `{(0, 0), (1, 1)}` are the sole fixed points; see `PaperLib.Dynamics.exists_continuousOn_unitSquare_two_fixedPts_split_interior_not_cooperative`.

**Main definitions**

- `PaperLib.Dynamics.unitCubeRetract`: coordinatewise clamping retraction onto `Set.Icc (0 : Fin n → ℝ) 1`.

**Main results**

- `PaperLib.Dynamics.fixedPoints_comp_unitCubeRetract_eq`, `PaperLib.Dynamics.fixedPointIndex_comp_unitCubeRetract_univ_pi_Ioo`, `PaperLib.Dynamics.fixedPointIndex_comp_unitCubeRetract_zero_Ioo`, `PaperLib.Dynamics.fixedPointIndex_comp_unitCubeRetract_one_Ioo`, `PaperLib.Dynamics.exists_subsolution_near_zero_or_supersolution_near_one`: subsolution and supersolution fixed-point index calculations and dichotomy on `Set.Icc (0 : Fin n → ℝ) 1`.
- `PaperLib.Dynamics.openUnitCube_subset_discreteBasin_or`: Dancer–Hess basin dichotomy on the unit cube.
- `PaperLib.Dynamics.interior_orthantInterval_subset_discreteBasin_or`: Dancer–Hess basin dichotomy on generalized-quadrant order intervals `orthantInterval σ z₁ z₂`.
- `PaperLib.Dynamics.interior_northEastInterval_subset_discreteBasin_or`, `PaperLib.Dynamics.Ioo_prod_subset_discreteBasin_or_of_isCooperativeOn`, `PaperLib.Dynamics.interior_southEastInterval_subset_discreteBasin_or`, `PaperLib.Dynamics.Ioo_prod_subset_discreteBasin_or_of_isCompetitiveOn`: planar cooperative and competitive basin dichotomies.
- `PaperLib.Dynamics.exists_isCooperativeOn_unitSquare_three_fixedPts_split_interior`, `PaperLib.Dynamics.exists_continuousOn_unitSquare_two_fixedPts_split_interior_not_cooperative`: sharpness witnesses for the interior fixed-point exclusion and monotonicity hypotheses.

**Literature-linked results**

- *theorem, close match* — Discrete-time Dancer-Hess order-interval basin dichotomy via fixed-point index on orthant intervals, together with planar North-East cooperative and South-East competitive specializations. (5 declarations; Dancer & Hess 1991)

**Sources**: [Smith 2008](https://doi.org/10.1090/surv/041), *Monotone Dynamical Systems: An Introduction to the Theory of Competitive and Cooperative Systems*; [Dancer & Hess 1991](https://doi.org/10.1515/crll.1991.419.125), *Stability of fixed points for order-preserving discrete-time dynamical systems*


### Discrete Basins, Generalized-Quadrant Orderings, and Monotone Box Convergence

`PaperLib.Dynamics.FixedPoint.MonotoneMap.OrthantOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoint/MonotoneMap/OrthantOrder.lean) · 107 public theorems · 20 definitions · 1,213 lines

This module develops discrete basins of attraction, absorbing sets, generalized-quadrant (orthant) partial orderings on finite-dimensional Euclidean coordinate spaces `Fin n → ℝ`, planar cooperative and competitive specializations on `ℝ × ℝ`, and global monotone box convergence:

1. **Discrete basins of attraction and absorbing sets**: `PaperLib.Dynamics.discreteBasin W z`, iterate invariance, uniqueness of basin limits in Hausdorff spaces, and relative absorbing sets `PaperLib.Dynamics.IsAbsorbingSetOn W S A` with fixed-point containment and basin reduction equivalences.
2. **Generalized-quadrant cones, partial orders, and order intervals**: sign scalars `PaperLib.Dynamics.orthantSign`, closed convex orthant cones `PaperLib.Dynamics.orthantCone σ` and their open interiors, induced orders (`PaperLib.Dynamics.OrthantLE`, `PaperLib.Dynamics.OrthantLT`, `PaperLib.Dynamics.OrthantStrongLT`), compact convex order intervals `PaperLib.Dynamics.orthantInterval σ z₁ z₂`, the coordinatewise affine homeomorphism `PaperLib.Dynamics.orthantCubeHomeomorph`, and monotonicity predicates (`PaperLib.Dynamics.IsOrthantMonotoneOn`, `PaperLib.Dynamics.IsStrictlyOrthantMonotoneOn`, `PaperLib.Dynamics.IsStronglyOrthantMonotoneOn`).
3. **Planar North-East and South-East orderings**: `PaperLib.Dynamics.NorthEastLE`, `PaperLib.Dynamics.SouthEastLE`, `PaperLib.Dynamics.northEastInterval`, `PaperLib.Dynamics.southEastInterval`, `PaperLib.Dynamics.IsCooperativeOn`, `PaperLib.Dynamics.IsStronglyCooperativeOn`, `PaperLib.Dynamics.IsCompetitiveOn`, and the coordinate homeomorphism `PaperLib.Dynamics.planarVecEquiv : (Fin 2 → ℝ) ≃ₜ ℝ × ℝ`.
4. **Monotone box global convergence and hypothesis sharpness**: global existence, uniqueness, and attractivity of fixed points on compact boxes under coordinatewise monotonicity and at-most-one fixed point (`PaperLib.Dynamics.existsUnique_fixedPt_and_tendsto_of_monotoneOn_Icc`, `PaperLib.Dynamics.existsUnique_fixedPt_and_tendsto_of_isCooperativeOn_box`, `PaperLib.Dynamics.existsUnique_fixedPt_and_tendsto_prod_of_monotoneOn_box`), plus planar sharpness counterexamples on the unit square.

**Main definitions**

- `PaperLib.Dynamics.discreteBasin`, `PaperLib.Dynamics.IsAbsorbingSetOn`: discrete basins of attraction and relative absorbing sets for discrete-time self-maps.
- `PaperLib.Dynamics.orthantSign`, `PaperLib.Dynamics.orthantCone`, `PaperLib.Dynamics.OrthantLE`, `PaperLib.Dynamics.OrthantLT`, `PaperLib.Dynamics.OrthantStrongLT`, `PaperLib.Dynamics.orthantInterval`: generalized-quadrant cones, partial orderings, strong orderings, and compact convex order intervals on `Fin n → ℝ`.
- `PaperLib.Dynamics.orthantCubeHomeomorph`: affine homeomorphism `(Fin n → ℝ) ≃ₜ (Fin n → ℝ)` identifying `Set.Icc 0 1` and its open cube interior with `orthantInterval σ z₁ z₂` and its interior when `OrthantStrongLT σ z₁ z₂`.
- `PaperLib.Dynamics.IsOrthantMonotoneOn`, `PaperLib.Dynamics.IsStrictlyOrthantMonotoneOn`, `PaperLib.Dynamics.IsStronglyOrthantMonotoneOn`: generalized-quadrant monotonicity predicates on subsets of `Fin n → ℝ`.
- `PaperLib.Dynamics.NorthEastLE`, `PaperLib.Dynamics.SouthEastLE`, `PaperLib.Dynamics.northEastInterval`, `PaperLib.Dynamics.southEastInterval`, `PaperLib.Dynamics.IsCooperativeOn`, `PaperLib.Dynamics.IsStronglyCooperativeOn`, `PaperLib.Dynamics.IsCompetitiveOn`, `PaperLib.Dynamics.planarVecEquiv`: planar cooperative and competitive orders, intervals, map predicates, and coordinate equivalence with `Fin 2 → ℝ`.

**Main results**

- `PaperLib.Dynamics.orthantCubeHomeomorph_image_Icc`, `PaperLib.Dynamics.orthantCubeHomeomorph_image_openCube`: affine identification of orthant order intervals and their interiors with the unit cube and open unit cube.
- `PaperLib.Dynamics.existsUnique_fixedPt_and_tendsto_of_monotoneOn_Icc`, `PaperLib.Dynamics.existsUnique_fixedPt_and_tendsto_of_isCooperativeOn_box`, `PaperLib.Dynamics.existsUnique_fixedPt_and_tendsto_prod_of_monotoneOn_box`: global convergence of iterates on compact boxes under coordinatewise monotonicity and at-most-one fixed point.
- `PaperLib.Dynamics.exists_isCooperativeOn_unitSquare_two_fixedPts_not_same_limit`, `PaperLib.Dynamics.exists_continuousOn_unitSquare_unique_fixedPt_not_convergent`: sharpness witnesses on the planar unit square.

**Literature-linked results**

- *theorem, close match* — Affine cube identification of generalized-quadrant order intervals and global fixed-point convergence on compact boxes under monotonicity and uniqueness of fixed points. (3 declarations; Smith 2008; Dancer & Hess 1991)

**Sources**: [Elaydi 2005](https://doi.org/10.1007/0-387-27602-5), *An Introduction to Difference Equations*; [Smith 2008](https://doi.org/10.1090/surv/041), *Monotone Dynamical Systems: An Introduction to the Theory of Competitive and Cooperative Systems*; [Dancer & Hess 1991](https://doi.org/10.1515/crll.1991.419.125), *Stability of fixed points for order-preserving discrete-time dynamical systems*


### Quadratic Jury Root Location and Planar Fixed-Point Stability

`PaperLib.Dynamics.FixedPoint.MonotoneMap.QuadraticJury` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoint/MonotoneMap/QuadraticJury.lean) · 93 public theorems · 13 definitions · 1,207 lines

This module formalizes the classical Jury root-location classification for real monic quadratic polynomials $F(\lambda) = \lambda^2 + B \lambda + C$ relative to the complex unit circle $|\lambda| = 1$, together with the $2 \times 2$ Jacobian matrix, characteristic polynomial, and linearized fixed-point stability classification (hyperbolic, attracting, repelling, saddle, and semi-attracting equilibria) for planar maps $W : \mathbb{R} \times \mathbb{R} \to \mathbb{R} \times \mathbb{R}$.

**Main definitions**

- `PaperLib.Dynamics.monicQuadraticEval`, `PaperLib.Dynamics.monicQuadraticPoly`, `PaperLib.Dynamics.IsQuadraticRootPair`: pointwise evaluation, polynomial representation, and Vieta root-pair relation for $\lambda^2 + B \lambda + C$.
- `PaperLib.Dynamics.planarJacobianMatrix`, `PaperLib.Dynamics.planarCharPolyB`, `PaperLib.Dynamics.planarCharPolyC`, `PaperLib.Dynamics.IsPlanarJacobianEigenvalue`: genuine $2 \times 2$ Jacobian matrix from `fderiv ℝ W z`, its trace/determinant coefficients, and complex characteristic roots.
- `PaperLib.Dynamics.IsPlanarHyperbolicFixedPt`, `PaperLib.Dynamics.IsPlanarAttractingFixedPt`, `PaperLib.Dynamics.IsPlanarRepellingFixedPt`, `PaperLib.Dynamics.IsPlanarSaddleFixedPt`, `PaperLib.Dynamics.IsPlanarSemiAttractingFixedPt`: differentiability-guarded planar equilibrium stability predicates.

**Main results**

- `PaperLib.Dynamics.jury_norm_lt_one_iff`, `PaperLib.Dynamics.jury_neg_one_single_root_iff`, `PaperLib.Dynamics.jury_saddle_roots_of_pos_iff`, `PaperLib.Dynamics.jury_norm_gt_one_of_pos_iff`, `PaperLib.Dynamics.jury_nonreal_unit_circle_iff`, `PaperLib.Dynamics.jury_neg_one_double_root_iff`, `PaperLib.Dynamics.jury_one_root_other_eq`, `PaperLib.Dynamics.jury_real_roots_of_neg`, `PaperLib.Dynamics.jury_norm_gt_one_of_neg_iff`, `PaperLib.Dynamics.jury_saddle_roots_of_neg_iff`: complete Jury root-location classification across $F(1) > 0$, $F(1) = 0$, and $F(1) < 0$.
- `PaperLib.Dynamics.isPlanarAttractingFixedPt_iff_jury`, `PaperLib.Dynamics.isPlanarSemiAttractingFixedPt_iff_jury`, `PaperLib.Dynamics.isPlanarSaddleFixedPt_iff_of_eval_one_neg`, `PaperLib.Dynamics.not_isPlanarHyperbolicFixedPt_iff_of_eval_one_neg`, `PaperLib.Dynamics.isPlanarRepellingFixedPt_iff_of_eval_one_neg`: Jury characterizations of planar equilibrium types, together with canonical linear witnesses at $(0, 0)$.

**Literature-linked results**

- *theorem, close match* — Complete Jury root-location criteria for monic real quadratics relative to the unit circle |lambda| = 1 and resulting trace-determinant Jury characterizations of attracting, saddle, repelling, and semi-attracting planar fixed points. (7 declarations; Elaydi 2005; Raible 1974)

**Sources**: [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Elaydi 2005](https://doi.org/10.1007/0-387-27602-5), *An Introduction to Difference Equations*; [Raible 1974](https://doi.org/10.1109/tac.1974.1100574), *A simplification of Jury's tabular form*


### Power-of-Two Limit Cycles for Vertex-Disjoint Cycle Digraphs

`PaperLib.Dynamics.FixedPoint.PowerTwoCycles` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/FixedPoint/PowerTwoCycles.lean) · 9 public theorems · 4 definitions · 1,221 lines

This module proves that if a finite digraph `G` has vertex-disjoint directed cycles whose lengths are all powers of two, then every periodic configuration of every Boolean network `f ∈ F(G)` has minimal period a power of two.

**Main definitions**

- `PaperLib.BooleanNetwork.digraphSquare`: the two-step digraph `G^2`.
- `PaperLib.BooleanNetwork.outNeSelf`: vertices with an out-neighbor distinct from themselves.
- `PaperLib.BooleanNetwork.IsPowTwo`, `SCCSet`, `HasDisjointPowTwoCycles`: vertex-disjoint power-of-two cycle structure.

**Main results**

- `PaperLib.BooleanNetwork.pow_two_periods_of_iterate_two`: if every periodic point of `f^[2]` has power-of-two minimal period, then so does every periodic point of `f`.
- `PaperLib.BooleanNetwork.hasDisjointPowTwoCycles_square`: `G^2` inherits vertex-disjoint power-of-two cycles and `N(G^2) ⊆ N(G)`.
- `PaperLib.BooleanNetwork.interactionGraph_iterate_two_le_square`: `G_{f^[2]} ≤ G_f^2`.
- `PaperLib.BooleanNetwork.periodic_length_pow_two_of_disjoint_pow_two_cycles`: every periodic configuration of every `f ∈ F(G)` has minimal period a power of two.

**Sources**: [Demongeot, Noual & Sené 2012](https://doi.org/10.1016/j.dam.2011.11.005), *Combinatorics of Boolean automata circuits dynamics*


