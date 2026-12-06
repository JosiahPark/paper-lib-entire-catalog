# Distributed

Area `PaperLib.Computability.Distributed` of DeepMind's PaperLib: 10 modules, 324 public theorems, 117 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `LamportClockFischerLynch/VectorClockByzantine` | 48 | Lamport Causal Order, Mattern-Fidge/Charron-Bost Vector Clocks, and the Byzantine Threshold |
| `Linearizability` | 70 | Concurrent Execution Histories and Linearizability |
| `PerfectDetectorConsensus` | 10 | Perfect Failure Detector Consensus and Partial-Oracle FLP Impossibility |
| `Span` | 24 | Execution Spans and Monotonic Representative Clocks |
| `StackLinearizability` | 24 | Linearizability of Concurrent Stacks from Visibility-Style Axioms |
| `StackSeqEquiv` | 24 | Equivalence of Sequential Stack Specifications |
| `StackSpec` | 48 | Concurrent Stack Specifications |
| `TimestampedStack` | 40 | Timestamped Concurrent Stacks: Data Structures, Interval Stamping, and Invariants |
| `TimestampedStackBase` | 14 | Base-Domain Visibility Axioms for Timestamped Concurrent Stacks |
| `TimestampedStackReduction` | 22 | Atomic and Interval Timestamp Reductions for Timestamped Concurrent Stacks |

### Lamport Causal Order, Mattern-Fidge/Charron-Bost Vector Clocks, and the Byzantine Threshold

`PaperLib.Computability.Distributed.LamportClockFischerLynch.VectorClockByzantine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Distributed/LamportClockFischerLynch/VectorClockByzantine.lean) · 48 public theorems · 23 definitions · 1,446 lines

Flags: 2 formalization caveats

This module develops three foundational results of distributed computing under standard Lean axioms:

1. **Asynchronous message-passing histories and Lamport's happens-before causal order**: formalized via `MessagePassingHistory`, `HappensBeforeCausalOrder`, strict monotonicity of Lamport clocks (`lamportClock_strictMono_of_happensBefore`), canonical existence on finite histories (`exists_lamportClock_of_finite`), and a 2-process sharpness witness showing scalar clocks do not reflect causality (`lamportClock_converse_false_witness`).
2. **Mattern-Fidge vector clocks and the Charron-Bost dimension lower bound**: formalized via `vectorClock`, the self-coordinate and Mattern-Fidge update laws, the exact causal order-embedding theorem (`vectorClock_orderEmbedding_iff_causal`), and the crown-history lower bound (`charronBost_vectorClock_dimension_lowerBound`) proving that any order-embedding vector clock on `n` processes requires dimension at least `n`.
3. **Synchronous Byzantine agreement threshold (`n >= 3f + 1`)**: formalized via `SynchronousProtocol`, deterministic `byzantineState` evolution, and `SolvesByzantineAgreement`. We prove impossibility for `n = 2, f >= 1`, impossibility for `n = 3, f = 1` via the Fischer-Lynch-Merritt 6-node hexagon covering-graph proof, the general `n <= 3f` impossibility via 3-block simulation (`byzantineThreeGenerals_nLe3f_impossibility`), a trivial `n = 1` sharpness witness, the complete `(f + 1)`-round Exponential Information Gathering (EIG) protocol (`eigProtocol`) together with `eigProtocol_solvesByzantineAgreement`, and the exact threshold characterization `byzantineAgreement_solvable_iff`.

**Main declarations**

- `MessagePassingHistory`, `HappensBeforeCausalOrder`, `IsLamportClock`, `lamportClock_strictMono_of_happensBefore`, `exists_lamportClock_of_finite`, `lamportClock_converse_false_witness`, `vectorClock`, `vectorClock_self`, `vectorClock_orderEmbedding_iff_causal`, `charronBost_vectorClock_dimension_lowerBound`, `SynchronousProtocol`, `byzantineState`, `byzantineDecision`, `SolvesByzantineAgreement`, `byzantineThreeGenerals_nLe3f_impossibility`, `eigProtocol`, `eigProtocol_solvesByzantineAgreement`, and `byzantineAgreement_solvable_iff`.

**Sources**: [Lynch 1996](https://zbmath.org/?q=an:0877.68061), *Distributed Algorithms*; [Tel 2000](https://doi.org/10.1017/cbo9781139168724), *Introduction to Distributed Algorithms*; [Attiya & Ellen 2014](https://doi.org/10.2200/s00551ed1v01y201311dct012), *Impossibility Results for Distributed Computing*; [Lamport 1978](https://doi.org/10.1145/359545.359563), *Time, clocks, and the ordering of events in a distributed system*; [Charron-Bost 1991](https://doi.org/10.1016/0020-0190(91)90055-m), *Concerning the size of logical clocks in distributed systems*; [Pease, Shostak & Lamport 1980](https://doi.org/10.1145/322186.322188), *Reaching agreement in the presence of faults*; [Lamport, Shostak & Pease 1982](https://doi.org/10.1145/357172.357176), *The Byzantine generals problem*; [Bar-Noy, Dolev, Dwork & Strong 1992](https://doi.org/10.1016/0890-5401(92)90035-e), *Shifting gears: Changing algorithms on the fly to expedite Byzantine agreement*; [Fischer, Lynch & Merritt 1986](https://doi.org/10.1007/bf01843568), *Easy impossibility proofs for distributed consensus problems*


### Concurrent Execution Histories and Linearizability

`PaperLib.Computability.Distributed.Linearizability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Distributed/Linearizability.lean) · 70 public theorems · 20 definitions · 746 lines

This module formalizes concurrent execution histories with partial return observations, state-based sequential specifications, execution paths, and linearizability relative to auxiliary causal constraint relations.

**Main definitions**

- `Distributed.RelSome`, `Distributed.EqSome`: strict-definedness relation lifting and partial equality on `Option`.
- `Distributed.ConcurrentHistory`: a concurrent execution history assigning each event an operation, start time, optional end time, and optional output.
- `Distributed.ConcurrentHistory.returnsBefore`, `Distributed.ConcurrentHistory.returnsBeforeEq`: strict and reflexive real-time precedence relations induced by execution intervals.
- `Distributed.ConcurrentHistory.terminatedSet`, `Distributed.ConcurrentHistory.closedSet`: the set of completed events and its downward closure under a constraint relation.
- `Distributed.ConcurrentHistory.happensBeforeOn`, `Distributed.ConcurrentHistory.happensBeforeEqOn`: transitive happens-before relations on a subset of events.
- `Distributed.SequentialSpec`, `Distributed.ExecutionPath`: state-transition sequential specifications and finite valid execution traces, with `empty`, `snoc`, and `take`.
- `Distributed.MatchesPrefix`, `Distributed.SequentiallySound`, `Distributed.HistoryLinearizable`, `Distributed.ConcurrentImpl`, `Distributed.ConcurrentImpl.IsLinearizable`: linearizability definitions for concurrent histories and implementations.

**Main results**

- `Distributed.ConcurrentHistory.returnsBefore_interval_order`: real-time precedence forms a $(2 + 2)$-free interval order.
- `Distributed.ConcurrentHistory.transGen_closedSet_iff`: on the downward-closed set `H.closedSet C`, the transitive closure of the restricted relation coincides with the ambient transitive closure.
- `Distributed.historyLinearizable_of_isEmpty`: any history on an empty event type is linearizable for every sequential specification.

**Sources**: [Lynch 1996](https://zbmath.org/?q=an:0877.68061), *Distributed Algorithms*; [Herlihy, Kozlov & Rajsbaum 2014](https://zbmath.org/?q=an:1341.68004), *Distributed Computing Through Combinatorial Topology*; [Attiya & Ellen 2014](https://doi.org/10.2200/s00551ed1v01y201311dct012), *Impossibility Results for Distributed Computing*; [Chakraborty, Henzinger, Sezgin & Vafeiadis 2015](https://doi.org/10.2168/lmcs-11(1:20)2015), *Aspect-oriented linearizability proofs*; [Bouajjani, Emmi, Enea & Hamza 2013](https://doi.org/10.1007/978-3-642-37036-6_17), *Verifying concurrent programs against sequential specifications*; [Dodds, Haas & Kirsch 2015](https://doi.org/10.1145/2676726.2676963), *A scalable, correct time-stamped stack*; [Fishburn 1970](https://doi.org/10.1016/0022-2496(70)90062-3), *Intransitive indifference with unequal indifference intervals*


### Perfect Failure Detector Consensus and Partial-Oracle FLP Impossibility

`PaperLib.Computability.Distributed.PerfectDetectorConsensus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Distributed/PerfectDetectorConsensus.lean) · 10 public theorems · 7 definitions · 668 lines

Two complementary distributed-consensus results bridging Chandra–Toueg failure detectors (`Cslib.Distributed.FailureDetectors`) and the Fischer–Lynch–Paterson asynchronous message-passing model (`Cslib.FLP`), proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Unbounded-fault consensus under Perfect (`P`) and termination under Quasi-Perfect (`Q`)**: In the asynchronous-round failure-detector model `FDAsyncRoundProtocol`, a single-round broadcast protocol `perfectFDProtocol` solves `t`-resilient consensus under `StrongAccuracy` (and hence under `IsPerfect`) for **arbitrary** fault budgets `t : ℕ` (non-vacuously tolerating up to `|P| - 1` crashes, beating the `2t < |P|` resilience barrier of `◇P`), and terminates at subround `1` for every correct process over suspect-forwarding gossip (`gossipHistory`) under `IsQuasiPerfect`. The exact crash-status oracle `exactCrashDetector F` constructively witnesses `IsPerfect F` on every finite process set.
2. **Partial-oracle generalized FLP impossibility**: Given a finite process set `P` and a monitored subset `monitored : Finset P` with at least two unmonitored processes (`monitored.card + 2 ≤ Fintype.card P`), no deterministic `Cslib.FLP` algorithm on `P` can satisfy `SafeConsensus` and guarantee `ProcTermination` for all unmonitored processes (`p ∉ monitored`) on all `(monitored.card + 1)`-fault admissible runs.

**Main definitions**

- `PaperLib.Distributed.exactCrashDetector`: oracle detector history `fun _ t ↦ F t` reporting the exact crashed set at each global clock tick.
- `PaperLib.Distributed.perfectFDProtocol`: 1-subround deterministic `FDAsyncRoundProtocol` deciding the first delivered initial value in a process-enumeration list `procs`.
- `PaperLib.Distributed.restrictFLPAlgorithm`: restriction of a `Cslib.FLP.Algorithm P M S` to the unmonitored process subtype `{p : P // p ∉ monitored}`.

**Main results**

- `PaperLib.Distributed.isPerfect_exactCrashDetector`: `exactCrashDetector F` satisfies `IsPerfect F` on every finite process type `P`.
- `PaperLib.Distributed.solvesFDAsyncRoundConsensus_perfectFDProtocol_strongAccuracy`, `PaperLib.Distributed.solvesFDAsyncRoundConsensus_perfectFDProtocol`, `PaperLib.Distributed.exists_solvesFDAsyncRoundConsensus_perfect`: `perfectFDProtocol` solves `SolvesFDAsyncRoundConsensus t` under `StrongAccuracy` and `IsPerfect` for every `t : ℕ` (contrasting with `not_solvesFDAsyncRoundConsensus_eventuallyPerfect` when `2 ≤ |P| ≤ 2t`).
- `PaperLib.Distributed.perfectFDProtocol_terminates_of_isQuasiPerfect_gossip`: `perfectFDProtocol` terminates at subround `1` for all correct processes over gossip-boosted `IsQuasiPerfect` histories.
- `PaperLib.Distributed.not_exists_consensus_with_monitored_crashes`, `PaperLib.Distributed.not_exists_flp_consensus_succ_monitored`: generalized FLP impossibility for `SafeConsensus` with termination on all `(monitored.card + 1)`-fault admissible runs whenever `monitored.card + 2 ≤ Fintype.card P`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Perfect Failure Detector Consensus and Partial-Oracle FLP Impossibility. (10 declarations; Fischer, Lynch & Merritt 1986; Lynch 1996)

**Sources**: [Lynch 1996](https://zbmath.org/?q=an:0877.68061), *Distributed Algorithms*; [Attiya & Ellen 2014](https://doi.org/10.2200/s00551ed1v01y201311dct012), *Impossibility Results for Distributed Computing*; [Fischer, Lynch & Merritt 1986](https://doi.org/10.1007/bf01843568), *Easy impossibility proofs for distributed consensus problems*


### Execution Spans and Monotonic Representative Clocks

`PaperLib.Computability.Distributed.Span` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Distributed/Span.lean) · 24 public theorems · 5 definitions · 240 lines

This module formalizes closed execution intervals (`Span`) indexed by a totally or preordered type of representative time points, together with strictly monotone natural-number clocks (`RepClock`) embedding representative points into `ℕ`.

**Main definitions**

- `Distributed.RepClock`: a strictly monotone natural-number timestamp assignment on a linearly ordered type of representative points.
- `Distributed.Span`: a pair of start and end representative points describing an execution interval.
- `Distributed.Span.IsOrdered`: the endpoint-ordering predicate `startRep ≤ endRep`.
- `Distributed.Span.precedes`: the strict interval precedence relation `s₁.endRep < s₂.startRep`.
- `Distributed.Span.precedesEq`: the reflexive closure of `Span.precedes`.

**Main results**

- `Distributed.Span.precedes_irrefl`, `Distributed.Span.precedes_trans`, and `Distributed.Span.precedes_asymm`: strict partial order properties on ordered spans.
- `Distributed.Span.precedes_interval_order`: the $(2 + 2)$-free interval-order property over any linear order.
- `Distributed.Span.precedes_of_time_lt` and `Distributed.Span.time_lt_of_precedes`: equivalence between interval precedence and representative-clock inequalities.

**Sources**: [Fishburn 1985](https://zbmath.org/?q=an:0551.06001), *Interval Orders and Interval Graphs: A Study of Partially Ordered Sets*; [Lynch 1996](https://zbmath.org/?q=an:0877.68061), *Distributed Algorithms*; [Fishburn 1970](https://doi.org/10.1016/0022-2496(70)90062-3), *Intransitive indifference with unequal indifference intervals*; [Dodds, Haas & Kirsch 2015](https://doi.org/10.1145/2676726.2676963), *A scalable, correct time-stamped stack*


### Linearizability of Concurrent Stacks from Visibility-Style Axioms

`PaperLib.Computability.Distributed.StackLinearizability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Distributed/StackLinearizability.lean) · 24 public theorems · 4 definitions · 1,245 lines

This module proves that the concurrent visibility-style stack axioms (`StackVisAxiomsOn` and `StackVisAxioms`) imply sequential soundness of any linear extension of the combined happens-before relation, and hence imply linearizability of finite concurrent stack histories and concurrent stack implementations with respect to `stackSeqSpec`.

**Main definitions**

- `Distributed.Stack.returnsBeforeEqPartialOrder`: the partial order induced on events by reflexive real-time precedence `ConcurrentHistory.returnsBeforeEq`.
- `Distributed.Stack.happensBeforeEqOnPartialOrder`: the partial order induced on a subset `D` of events by reflexive happens-before `ConcurrentHistory.happensBeforeEqOn` under `StackVisAxiomsOn`.
- `Distributed.Stack.unpoppedPushesBelow`: the ordered list of values pushed before a given index bound that have not been observed by any pop event within a length-`n` prefix.

**Main results**

- `Distributed.Stack.constraintRel_acyclic`: under `StackVisAxiomsOn`, the constraint relation `constraintRel vis sep` is acyclic on `↥D`.
- `Distributed.Stack.returnsBeforeEq_isPartialOrder`: reflexive real-time precedence is a partial order on events.
- `Distributed.Stack.no_mixed_cycles`: no non-empty mixed path of constraint and real-time precedence edges can close against reflexive real-time precedence.
- `Distributed.Stack.happensBeforeOn_irrefl`: under `StackVisAxiomsOn`, the combined happens-before relation is irreflexive on `↥D`.
- `Distributed.Stack.closedSet_constraintRel_downward_closed`: the closure `H.closedSet (constraintRel vis sep)` is downward closed under `constraintRel vis sep`.
- `Distributed.Stack.stackTotalOrderProps_of_linearExtension`: any linear order on `↥D` extending reflexive happens-before satisfies `StackTotalOrderProps`.
- `Distributed.Stack.exists_linearOrder_stackTotalOrderProps`: under `StackVisAxiomsOn`, there exists a linear order on `↥D` extending both real-time precedence and `constraintRel vis sep` and satisfying `StackTotalOrderProps`.
- `Distributed.Stack.stackLemma_state`, `Distributed.Stack.stackLemma_active`, `Distributed.Stack.stackLemma_empty`: characterization of the stack state after any matching length-`n` prefix in terms of unpopped pushes.
- `Distributed.Stack.exists_matching_executionPath`: existence of a matching sequential stack execution path for every prefix length `n ≤ N`.
- `Distributed.Stack.sequentiallySound_of_stackTotalOrderProps`: sequential soundness of any linear order on a finite subset `↥D` satisfying `StackTotalOrderProps` and extending `vis`.
- `Distributed.Stack.historyLinearizable_of_stackVisAxioms`: any finite concurrent stack history admitting visibility and separation relations satisfying `StackVisAxioms` is linearizable.
- `Distributed.Stack.stackLinearizable_of_stackVisAxioms`: any concurrent stack implementation whose executions admit visibility and separation relations satisfying `StackVisAxioms` is linearizable.
- `Distributed.Stack.exists_stackLinearizable_of_visAxioms_witness`: unconditional non-vacuity witness of a linearizable concurrent stack implementation satisfying `StackVisAxioms`.

**Sources**: [Lynch 1996](https://zbmath.org/?q=an:0877.68061), *Distributed Algorithms*; [Herlihy, Kozlov & Rajsbaum 2014](https://zbmath.org/?q=an:1341.68004), *Distributed Computing Through Combinatorial Topology*; [Dodds, Haas & Kirsch 2015](https://doi.org/10.1145/2676726.2676963), *A scalable, correct time-stamped stack*; [Chakraborty, Henzinger, Sezgin & Vafeiadis 2015](https://doi.org/10.2168/lmcs-11(1:20)2015), *Aspect-oriented linearizability proofs*; [Bouajjani, Emmi, Enea & Hamza 2013](https://doi.org/10.1007/978-3-642-37036-6_17), *Verifying concurrent programs against sequential specifications*


### Equivalence of Sequential Stack Specifications

`PaperLib.Computability.Distributed.StackSeqEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Distributed/StackSeqEquiv.lean) · 24 public theorems · 8 definitions · 1,087 lines

This module formalizes the correspondence between the state-based sequential stack specification (`StackStep` / `stackSeqSpec`), the history-based sequential stack axioms (`StackSeqHistoryAxioms`), and the concurrent visibility-style stack axioms (`StackVisAxioms`) on sequential concurrent histories. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Distributed.Stack.IsSequentialHistory`: predicate characterizing concurrent histories in which every event has terminated and `ConcurrentHistory.returnsBefore` is total on distinct events.
- `Distributed.Stack.IsSequentialHistory.returnsBeforeEqLinearOrder`: the linear order on events induced by real-time precedence in a sequential history.
- `Distributed.Stack.indexStack`: inductively maintained stack of unpopped push indices along an ordered enumeration of events.
- `Distributed.Stack.executionVis`: canonical push-to-pop visibility relation induced by a sequential execution path matching an ordered enumeration of events.

**Main results**

- `Distributed.Stack.IsSequentialHistory.closedSet_eq_univ`: for any sequential history `H` and constraint relation `C`, the downward closure `H.closedSet C` equals `Set.univ`.
- `Distributed.Stack.stackVisAxioms_of_stackSeqHistoryAxioms`: on a sequential history `H` with typed visibility `vis`, `StackSeqHistoryAxioms H vis` implies `StackVisAxioms H vis H.returnsBefore`.
- `Distributed.Stack.stackSeqHistoryAxioms_of_stackVisAxioms`: on a sequential history `H`, `StackVisAxioms H vis H.returnsBefore` implies `StackSeqHistoryAxioms H vis`.
- `Distributed.Stack.stackSeqHistoryAxioms_iff_stackVisAxioms`: on a sequential history `H` with typed visibility `vis`, `StackSeqHistoryAxioms H vis ↔ StackVisAxioms H vis H.returnsBefore`.
- `Distributed.Stack.exists_executionPath_of_stackSeqHistoryAxioms`: every finite sequential history satisfying `StackSeqHistoryAxioms H vis` admits a valid execution path of `stackSeqSpec Val` matching its real-time order.
- `Distributed.Stack.historyLinearizable_of_stackSeqHistoryAxioms`: every finite sequential history satisfying `StackSeqHistoryAxioms H vis` is linearizable with respect to `stackSeqSpec Val`.
- `Distributed.Stack.stackSeqHistoryAxioms_of_executionPath`: conversely, if a sequential history `H` admits a valid execution path of `stackSeqSpec Val` matching its real-time order, then `executionVis` satisfies `StackSeqHistoryAxioms H`.
- `Distributed.Stack.exists_sequentialHistory_witness`: unconditional non-vacuity witness of a three-event sequential history satisfying `IsSequentialHistory`, `StackSeqHistoryAxioms`, and `StackVisAxioms`.

**Sources**: [Lynch 1996](https://zbmath.org/?q=an:0877.68061), *Distributed Algorithms*; [Herlihy, Kozlov & Rajsbaum 2014](https://zbmath.org/?q=an:1341.68004), *Distributed Computing Through Combinatorial Topology*; [Dodds, Haas & Kirsch 2015](https://doi.org/10.1145/2676726.2676963), *A scalable, correct time-stamped stack*; [Bouajjani, Emmi, Enea & Hamza 2013](https://doi.org/10.1007/978-3-642-37036-6_17), *Verifying concurrent programs against sequential specifications*; [Chakraborty, Henzinger, Sezgin & Vafeiadis 2015](https://doi.org/10.2168/lmcs-11(1:20)2015), *Aspect-oriented linearizability proofs*


### Concurrent Stack Specifications

`PaperLib.Computability.Distributed.StackSpec` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Distributed/StackSpec.lean) · 48 public theorems · 20 definitions · 782 lines

This module formalizes operations, outputs, and four complementary specifications for concurrent LIFO stacks over concurrent execution histories:

1. **State-based sequential specification**: `StackStep` and `stackSeqSpec`, modeling a stack as a `List Val` with deterministic push, non-empty pop, and empty pop transitions.
2. **History-based sequential specification**: `StackSeqHistoryAxioms`, capturing LIFO ordering, pop uniqueness, past dependence, and return-value conditions in terms of real-time precedence and a push-to-pop visibility relation.
3. **Concurrent visibility-style specification**: `StackVisAxiomsOn` and `StackVisAxioms`, formulated via a visibility relation `vis`, a separation relation `sep`, the reflexive closure `sepRefl`, and the postcondition predicate `stackPostPred`.
4. **Total-order stack properties**: `StackTotalOrderProps` and `stackPostPredTotal`, expressing LIFO ordering, push/pop uniqueness, and return completion relative to a linear order on a subset of events.

**Main definitions**

- `Distributed.Stack.StackOp`, `Distributed.Stack.StackOut`: stack operations and return values.
- `Distributed.Stack.isPushEvent`, `Distributed.Stack.isPopEvent`, `Distributed.Stack.pushInput`: event-level push/pop predicates on concurrent histories.
- `Distributed.Stack.StackStep`, `Distributed.Stack.stackSeqSpec`: state-based sequential stack specification.
- `Distributed.Stack.StackSeqHistoryAxioms`: history-based sequential stack axioms.
- `Distributed.Stack.sepRefl`, `Distributed.Stack.stackPostPred`, `Distributed.Stack.StackVisAxiomsOn`, `Distributed.Stack.StackVisAxioms`: concurrent visibility-style stack specification.
- `Distributed.Stack.stackPostPredTotal`, `Distributed.Stack.StackTotalOrderProps`: total-order stack specification properties.

**Main results**

- `Distributed.Stack.stackStep_deterministic`: the state-based sequential stack transition relation is deterministic.
- `Distributed.Stack.exists_stackVisAxioms_witness`: a concrete three-event history witnessing joint satisfiability of `StackSeqHistoryAxioms` and `StackVisAxioms`.
- `Distributed.Stack.exists_stackTotalOrderProps_witness`: a concrete three-event history witnessing satisfiability of `StackTotalOrderProps`.

**Sources**: [Lynch 1996](https://zbmath.org/?q=an:0877.68061), *Distributed Algorithms*; [Herlihy, Kozlov & Rajsbaum 2014](https://zbmath.org/?q=an:1341.68004), *Distributed Computing Through Combinatorial Topology*; [Dodds, Haas & Kirsch 2015](https://doi.org/10.1145/2676726.2676963), *A scalable, correct time-stamped stack*; [Chakraborty, Henzinger, Sezgin & Vafeiadis 2015](https://doi.org/10.2168/lmcs-11(1:20)2015), *Aspect-oriented linearizability proofs*; [Bouajjani, Emmi, Enea & Hamza 2013](https://doi.org/10.1007/978-3-642-37036-6_17), *Verifying concurrent programs against sequential specifications*


### Timestamped Concurrent Stacks: Data Structures, Interval Stamping, and Invariants

`PaperLib.Computability.Distributed.TimestampedStack` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Distributed/TimestampedStack.lean) · 40 public theorems · 21 definitions · 755 lines

Foundational data structures, non-atomic interval-timestamp generation specification, execution span/timestamp/elimination abstractions, visibility and separability relations, interval-order extension, and structural/key invariants for timestamped concurrent LIFO stacks:

1. **Timestamp aliases and pool nodes**: `AtomicStamp`, `IntervalStamp`, `TSNode`, and `TSNode.sentinel`.
2. **Non-atomic interval timestamp generation**: `NewStampCall`, proving strict interval ordering between sequential calls (`NewStampCall.result_lt_of_precedes`) and exhibiting overlapping calls returning equal singleton intervals (`NewStampCall.exists_overlapping_equal`).
3. **Timestamped stack event data and relations**: `TSStackTrace`, `absStampOf`, `elimPair`, `elimSet`, `PopTotal`, `misses`, `baseVis`, `baseSep`, `takenBefore`, and `intervalOrderExt`.
4. **Invariants and non-vacuity**: `TSStackStructuralInvariants`, `TSStackKeyInvariants`, `TSStackInvariants`, derived span-precedence lemmas, and `exists_tsStackInvariants_witness`.

**Public declarations** (extracted from source; the module docstring lists none)

`AtomicStamp`, `IntervalStamp`, `TSNode`, `TSNode.sentinel`, `TSNode.sentinel_def`, `TSNode.sentinel_val`, `TSNode.sentinel_stamp`, `TSNode.sentinel_next`, `TSNode.sentinel_taken`, `TSNode.sentinel_id`, `NewStampCall`, `lo_eq_counter_read₁`, `hi_lt_counter_end`, `result_lt_of_precedes`, `exists_overlapping_equal`, `TSStackTrace`, `absStampOf`, `absStampOf_def`, `absStampOf_eq_some_iff`, `absStampOf_isSome_iff`, `elimPair`, `elimPair_def`, `elimPair_iff`, `elimSet`, `elimSet_def`, `mem_elimSet_iff`, `not_mem_elimSet_push_imp`, `not_mem_elimSet_pop_imp`, `PopTotal`, `PopTotal_def`, `PopTotal_iff`, `misses`, `misses_def`, `misses_iff`, `baseVis`, `baseVis_def`, `baseVis_iff`, `baseSep`, `baseSep_def`, `baseSep_push_push_iff` …

**Sources**: [Lynch 1996](https://zbmath.org/?q=an:0877.68061), *Distributed Algorithms*; [Fishburn 1985](https://zbmath.org/?q=an:0551.06001), *Interval Orders and Interval Graphs: A Study of Partially Ordered Sets*; [Dodds, Haas & Kirsch 2015](https://doi.org/10.1145/2676726.2676963), *A scalable, correct time-stamped stack*


### Base-Domain Visibility Axioms for Timestamped Concurrent Stacks

`PaperLib.Computability.Distributed.TimestampedStackBase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Distributed/TimestampedStackBase.lean) · 14 public theorems · 4 definitions · 1,072 lines

Formalizes the base-level structural properties, transitive closure classification, span definedness, and concurrent visibility-style stack axioms on non-eliminated events `H.closedSet (constraintRel d.baseVis (d.baseSep R)) \ d.elimSet` for timestamped concurrent LIFO stacks:

1. **Elimination-pair symmetry and node-ID pairing**: `elimPair_not_push_pop_reversed` and `not_mem_elimSet_iff_of_eq_nodeId`.
2. **Timestamp equality from matching node identifiers**: `eq_id_implies_eq_timestamp` and `eq_id_implies_eq_timestamp_pop`.
3. **Pop totality for pop events**: `pop_totality_for_pops`.
4. **Negated miss characterization**: `negated_miss`.
5. **Base constraint closure**: `baseConstraintRel_not_mem_elimSet` and `base_transitive_closure`.
6. **Base-domain span definedness and real-time precedence**: `base_closed_implies_defined_span` and `base_closed_prec_implies_span_prec`.
7. **Base-domain visibility axioms**: `base_visAxiomsOn`, `base_visAxioms_of_disjoint`, and `base_visAxioms_of_elimSet_empty`.
8. **Positive non-vacuity witness**: `exists_base_visAxioms_witness`.

**Public declarations** (extracted from source; the module docstring lists none)

`elimPair_not_push_pop_reversed`, `not_mem_elimSet_iff_of_eq_nodeId`, `eq_id_implies_eq_timestamp`, `eq_id_implies_eq_timestamp_pop`, `pop_totality_for_pops`, `negated_miss`, `baseConstraintRel_not_mem_elimSet`, `base_transitive_closure`, `base_closed_implies_defined_span`, `base_closed_prec_implies_span_prec`, `base_visAxiomsOn`, `base_visAxioms_of_disjoint`, `base_visAxioms_of_elimSet_empty`, `exists_base_visAxioms_witness`

**Sources**: [Lynch 1996](https://zbmath.org/?q=an:0877.68061), *Distributed Algorithms*; [Herlihy, Kozlov & Rajsbaum 2014](https://zbmath.org/?q=an:1341.68004), *Distributed Computing Through Combinatorial Topology*; [Dodds, Haas & Kirsch 2015](https://doi.org/10.1145/2676726.2676963), *A scalable, correct time-stamped stack*


### Atomic and Interval Timestamp Reductions for Timestamped Concurrent Stacks

`PaperLib.Computability.Distributed.TimestampedStackReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Distributed/TimestampedStackReduction.lean) · 22 public theorems · 5 definitions · 959 lines

Formalizes the order-theoretic reductions from plain atomic and interval timestamp executions to full timestamped-stack key invariants and base-domain visibility axioms, proved under standard Lean axioms:

1. **Strict partial order on abstract timestamps**: irreflexivity and transitivity of `Order.AbstractTimestamp.lt`.
2. **Atomic timestamp reduction**: pop-totality, key invariants, full invariants, and base-domain visibility axioms for linearly ordered raw timestamps (including `AtomicStamp`) under per-push timestamp injectivity.
3. **Plain-to-abstract lifting**: lifting plain-timestamp miss and negative-transitivity hypotheses to abstract timestamps using `TSStackStructuralInvariants`.
4. **Interval timestamp reduction**: `TSIntervalStampProps`, strict partial order and pop-totality of `d.intervalOrderExt`, lifted key invariants, and base-domain visibility axioms.
5. **Non-vacuity witness**: a three-event `IntervalStamp` execution satisfying all structural, interval, and key invariants as well as `StackVisAxioms`, where `d.intervalOrderExt` strictly refines `Order.AbstractTimestamp.lt`.

**Main definitions**

- `Distributed.Stack.TSIntervalStampProps`: bundled plain-timestamp trace properties (disjoint-push monotonicity, late misses under `Order.AbstractTimestamp.lt`, and negative transitivity across pop end orderings).

**Main results**

- `Distributed.Stack.abstractTimestamp_lt_irrefl`, `Distributed.Stack.abstractTimestamp_lt_trans`: strict partial order on `Order.AbstractTimestamp`.
- `Distributed.Stack.atomic_popTotal`, `Distributed.Stack.atomic_keyInvariants`, `Distributed.Stack.atomic_invariants`, `Distributed.Stack.atomic_base_visAxioms_of_disjoint`, `Distributed.Stack.atomic_base_visAxioms`: atomic-timestamp reduction to `StackVisAxioms`.
- `Distributed.Stack.misses_abstract_of_plain`, `Distributed.Stack.negative_trans_of_plain`: plain-to-abstract lifting lemmas.
- `Distributed.Stack.intervalOrderExt_irrefl`, `Distributed.Stack.intervalOrderExt_trans`, `Distributed.Stack.intervalOrderExt_trans_of_props`, `Distributed.Stack.interval_popTotal`, `Distributed.Stack.interval_disjoint_push`, `Distributed.Stack.interval_misses_are_late`, `Distributed.Stack.interval_keyInvariants`, `Distributed.Stack.interval_invariants`, `Distributed.Stack.interval_base_visAxioms_of_disjoint`, `Distributed.Stack.interval_base_visAxioms`: interval-order extension reduction to `StackVisAxioms`.

**Sources**: [Lynch 1996](https://zbmath.org/?q=an:0877.68061), *Distributed Algorithms*; [Fishburn 1985](https://zbmath.org/?q=an:0551.06001), *Interval Orders and Interval Graphs: A Study of Partially Ordered Sets*; [Dodds, Haas & Kirsch 2015](https://doi.org/10.1145/2676726.2676963), *A scalable, correct time-stamped stack*


