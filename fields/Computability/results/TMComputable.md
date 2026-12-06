# TM Computable

Area `PaperLib.Computability.TMComputable` of DeepMind's PaperLib: 8 modules, 521 public theorems, 87 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BusyBeaver` | 87 | Blank-Input Halting Scores and Radó's Busy Beaver Functions |
| `ComputableEval` | 113 | Primitive Recursive Coding, Bitmask Evaluation, and Busy Beaver Approximations |
| `FinitaryTM` | 98 | Classical Finitary One-Tape Turing Machines |
| `TwoWayBB` | 29 | Two-Way Busy Beaver Functions and the Marxen--Buntrock 5-State Champion |
| `TwoWayTM` | 85 | Two-Way Binary Turing Machines |
| `UnaryComputable` | 49 | Unary Turing-Machine Computability and Blank-Tape Input Simulation |
| `UnaryTape` | 39 | Unary Tape Coding and Bitwise Complementation |
| `Uncomputability` | 21 | Busy Beaver Domination and Uncomputability of Busy Beaver Growth Functions |

### Blank-Input Halting Scores and Radó's Busy Beaver Functions

`PaperLib.Computability.TMComputable.BusyBeaver` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TMComputable/BusyBeaver.lean) · 87 public theorems · 10 definitions · 752 lines

Flags: 3 formalization caveats

This module specializes classical $n$-work-state finitary 1-tape Turing machines (`FinitaryTM n`) to the blank input tape `unaryTape 0` and develops Radó's Busy Beaver functions:

- Blank-input halting predicates (`FinitaryTM.HaltsInStepsOnBlank`, `FinitaryTM.HaltsOnBlank`, `FinitaryTM.HaltsOnBlankWithUnary`), blank halting time (`FinitaryTM.time`), ones-count halting score (`FinitaryTM.score`), and unary output score (`FinitaryTM.unaryScore`).
- Cutoff-independent ones-count evaluation (`FinitaryTM.score_eq_card_filter_of_le`, `FinitaryTM.score_eq_card_filter_of_lt`), score comparisons (`FinitaryTM.unaryScore_le_score`, `FinitaryTM.score_le_time`, `FinitaryTM.unaryScore_le_time`), unary halting score evaluation (`FinitaryTM.score_eq_of_haltsInStepsOnBlank_unaryTape`, `FinitaryTM.unaryScore_eq_of_haltsInStepsOnBlank_unaryTape`), and invariance under state padding `FinitaryTM.castLE`.
- Explicit $n$-state unary writer (`finitaryWriteUnaryTM`) attaining halting time and scores equal to $n$, blank-input evaluations of `finitaryHaltTM` and `finitaryLoopTM`, and nontrivial separation witnesses (`exists_haltsOnBlank`, `exists_haltsOnBlankWithUnary`, `exists_not_haltsOnBlank`, `exists_not_haltsOnBlankWithUnary`).
- Radó's Busy Beaver functions (`finitaryBusyBeaverSigma`, `finitaryBusyBeaverShift`, `unaryFinitaryBusyBeaverSigma`), attainment over the nonempty finite carrier `FinitaryTM n`, pointwise comparisons, linear lower bounds $n \le \Sigma_{\mathrm{unary}}(n) \le \Sigma(n) \le S(n)$, and monotonicity.

**Main declarations**

- `FinitaryTM.HaltsInStepsOnBlank`, `FinitaryTM.HaltsOnBlank`, `FinitaryTM.HaltsOnBlankWithUnary`: blank-input step-bounded, eventual, and unary-output halting predicates.
- `FinitaryTM.time`, `FinitaryTM.score`, `FinitaryTM.unaryScore`: blank halting time $\tau(M)$, ones-count score $\sigma(M)$, and unary output score $\sigma_{\mathrm{unary}}(M)$.
- `finitaryWriteUnaryTM`: explicit $n$-work-state machine halting at step $n$ on blank input with unary tape $\widehat{n}$.
- `finitaryBusyBeaverSigma`, `finitaryBusyBeaverShift`, `unaryFinitaryBusyBeaverSigma`: Radó's Busy Beaver ones-count ($\Sigma$), shift ($S$), and unary ($\Sigma_{\mathrm{unary}}$) functions.
- `unaryFinitaryBusyBeaverSigma_le_finitaryBusyBeaverSigma`, `finitaryBusyBeaverSigma_le_finitaryBusyBeaverShift`, `le_unaryFinitaryBusyBeaverSigma`, `finitaryBusyBeaverSigma_mono`, `finitaryBusyBeaverShift_mono`, `unaryFinitaryBusyBeaverSigma_mono`: Busy Beaver comparisons, linear lower bounds, and monotonicity.

**Sources**: [Boolos, Burgess & Jeffrey 2007](https://doi.org/10.1017/cbo9780511804076), *Computability and Logic*; [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Radó 1962](https://doi.org/10.1002/j.1538-7305.1962.tb00480.x), *On Non-Computable Functions*; [Lin & Radó 1965](https://doi.org/10.1145/321264.321270), *Computer studies of Turing machine problems*


### Primitive Recursive Coding, Bitmask Evaluation, and Busy Beaver Approximations

`PaperLib.Computability.TMComputable.ComputableEval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TMComputable/ComputableEval.lean) · 113 public theorems · 22 definitions · 998 lines

Flags: 4 formalization caveats

Uniform primitive recursive natural-number indexing of all $n$-work-state classical finitary 1-tape Turing machines (`FinitaryTM n`), primitive recursive bitmask-tape simulation on blank input `unaryTape 0`, and the monotone primitive recursive step-bounded Busy Beaver approximation `finitaryBusyBeaverApprox`.

**Main declarations**

- `HeadDir.encodeNat`, `HeadDir.decodeNat`, `HeadDir.moveNat`: base-$3$ head-direction coding and primitive recursive head update.
- `FinitaryTMState.encodeNat`, `FinitaryTMState.decodeNat`: base-$(n + 1)$ control-state coding.
- `numEncodedFinitaryTM`, `FinitaryTM.encodeTransEntry`, `FinitaryTM.decodeTransEntry`, `FinitaryTM.transEntryNat`, `FinitaryTM.encodeTableNat`, `encodeFinitaryTM`, `decodeFinitaryTM`, `equivFinEncodedFinitaryTM`: explicit bijection `FinitaryTM n ≃ Fin (numEncodedFinitaryTM n)` with `numEncodedFinitaryTM n = (n + 1) * (6 * (n + 1)) ^ (2 * n) = Fintype.card (FinitaryTM n)` and `primrec_numEncodedFinitaryTM`.
- `FinitaryTM.setBitNat`, `FinitaryTM.initConfigNat`, `FinitaryTM.evalStepNat`, `FinitaryTM.evalStepsNat`, `FinitaryTM.evalStepsNat_eq`: primitive recursive Cantor-pair bitmask-tape simulator matching `(decodeFinitaryTM n code).evalSteps t (unaryTape 0)`.
- `FinitaryTM.haltsInStepsNat`, `FinitaryTM.countBitsBelow`, `FinitaryTM.scoreAtStepNat`: primitive recursive halting test and bounded ones-count evaluator matching `FinitaryTM.HaltsInStepsOnBlank` and `FinitaryTM.score`.
- `FinitaryTM.maxHaltingScoreBelow`, `finitaryBusyBeaverApprox`, `primrec_finitaryBusyBeaverApprox`, `finitaryBusyBeaverApprox_mono_right`, `finitaryBusyBeaverApprox_mono_left`, `finitaryBusyBeaverApprox_le_sigma`, `finitaryBusyBeaverApprox_eq_sigma_of_shift_le`, `exists_t_finitaryBusyBeaverApprox_eq_sigma`: monotone primitive recursive approximation stabilizing at `finitaryBusyBeaverSigma n` once `t ≥ finitaryBusyBeaverShift n`, with explicit witness `finitaryBusyBeaverApprox 1 1 = 1`.

**Sources**: Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; Cutland 1980, *Computability: An Introduction to Recursive Function Theory*; [Carneiro 2019](https://doi.org/10.4230/lipics.itp.2019.12), *Formalizing Computability Theory via Partial Recursive Functions*; [Turing 1937](https://doi.org/10.1112/plms/s2-42.1.230), *On Computable Numbers, with an Application to the Entscheidungsproblem*


### Classical Finitary One-Tape Turing Machines

`PaperLib.Computability.TMComputable.FinitaryTM` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TMComputable/FinitaryTM.lean) · 98 public theorems · 19 definitions · 985 lines

Flags: 3 formalization caveats

This module develops classical finitary deterministic 1-tape Turing machines over a one-way infinite binary tape $\mathbb{N} \to \mathrm{Bool}$ with $n$ working states and a distinguished halting state:

- Head movement directions (`HeadDir`) and their clamped step action `HeadDir.move` on cell indices in $\mathbb{N}$, satisfying $h - 1 \le d.\mathrm{move}(h) \le h + 1$.
- General 1-tape configurations (`OneTapeTMConfig`) and finite-step locality bounds (`OneTapeTMConfig.iterate_head_le`, `OneTapeTMConfig.iterate_tape_eq_of_ge`) for arbitrary single-step operators moving the head by at most $1$ and modifying the tape only at the scanned cell.
- Control states (`FinitaryTMState`) of an $n$-work-state machine, finite cardinality $n + 1$ via `FinitaryTMState.equivOptionFin`, and injective state embeddings (`FinitaryTMState.castLE`, `FinitaryTMState.addLeft`).
- $n$-work-state finitary Turing machines (`FinitaryTM`) of cardinality $(n + 1)(6(n + 1))^{2n}$ (`FinitaryTM.card`), single-step and $k$-step trajectories (`FinitaryTM.step`, `FinitaryTM.initConfig`, `FinitaryTM.evalSteps`), general-input halting predicates (`FinitaryTM.HaltsInSteps`, `FinitaryTM.Halts`), evaluation time and output tape functionals (`FinitaryTM.evalTime`, `FinitaryTM.outputTape`), and trajectory-preserving state padding (`FinitaryTM.castLE`).
- Explicit halting and non-halting witness machines (`finitaryHaltTM`, `finitaryLoopTM`) providing nontrivial separation witnesses (`exists_halts_all`, `exists_not_halts_of_one_le`, `exists_halts`, `exists_not_halts`) on `FinitaryTM n`.

**Main declarations**

- `HeadDir`, `HeadDir.move`: head movement directions (`left`, `stay`, `right`) and cell-index update.
- `OneTapeTMConfig`, `OneTapeTMConfig.iterate_head_le`, `OneTapeTMConfig.iterate_tape_eq_of_ge`: 1-tape machine configurations and finite-step head/tape locality bounds.
- `FinitaryTMState`, `FinitaryTMState.equivOptionFin`, `FinitaryTMState.castLE`, `FinitaryTMState.addLeft`: control state space of cardinality $n + 1$ and state embeddings.
- `FinitaryTM`, `FinitaryTM.card`, `FinitaryTM.step`, `FinitaryTM.initConfig`, `FinitaryTM.evalSteps`: $n$-work-state finitary Turing machines and $k$-step trajectories.
- `FinitaryTM.HaltsInSteps`, `FinitaryTM.Halts`, `FinitaryTM.evalTime`, `FinitaryTM.outputTape`: general-input halting predicates, least halting step, and output tape functional.
- `FinitaryTM.castLE`, `FinitaryTM.evalSteps_castLE`, `FinitaryTM.evalTime_castLE`, `FinitaryTM.outputTape_castLE`: state-padding embedding and trajectory invariance.
- `finitaryHaltTM`, `finitaryLoopTM`, `exists_halts_all`, `exists_not_halts_of_one_le`, `exists_halts`, `exists_not_halts`: explicit halting and looping machines and separation witnesses.

**Sources**: [Boolos, Burgess & Jeffrey 2007](https://doi.org/10.1017/cbo9780511804076), *Computability and Logic*; Sipser 2006, *Introduction to the Theory of Computation*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Turing 1937](https://doi.org/10.1112/plms/s2-42.1.230), *On Computable Numbers, with an Application to the Entscheidungsproblem*


### Two-Way Busy Beaver Functions and the Marxen--Buntrock 5-State Champion

`PaperLib.Computability.TMComputable.TwoWayBB` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TMComputable/TwoWayBB.lean) · 29 public theorems · 7 definitions · 790 lines

This module defines the Busy Beaver halting-time (shift) and ones-count functions on classical deterministic two-way infinite-tape binary Turing machines (`Turing.TwoWayBinaryTM n`), establishes their structural properties and small-state values, proves unconditionally under standard Lean axioms that the Marxen--Buntrock $5$-state champion machine halts in $47{,}176{,}870$ steps with $4{,}098$ ones on the blank tape, and formulates the corresponding $5$-state Busy Beaver upper-bound open conjecture under standard Lean axioms.

**Main declarations**

- `Turing.twoWayBusyBeaverShift`, `Turing.twoWayBusyBeaverSigma`: two-way Busy Beaver shift ($S_{\leftrightarrow}(n)$) and ones-count ($\Sigma_{\leftrightarrow}(n)$) functions over `Turing.TwoWayBinaryTM n`.
- `Turing.twoWayBusyBeaverShift_eq_sup_haltsOnBlank`, `Turing.twoWayBusyBeaverSigma_eq_sup_haltsOnBlank`, `Turing.twoWayBusyBeaverShift_le_iff`, `Turing.twoWayBusyBeaverSigma_le_iff`, `Turing.exists_time_eq_twoWayBusyBeaverShift`, `Turing.exists_score_eq_twoWayBusyBeaverSigma`: halting-restricted suprema, upper-bound characterizations, and attainment.
- `Turing.twoWayBusyBeaverSigma_le_twoWayBusyBeaverShift`, `Turing.twoWayBusyBeaverShift_mono`, `Turing.twoWayBusyBeaverSigma_mono`, `Turing.twoWayBusyBeaverShift_zero`, `Turing.twoWayBusyBeaverSigma_zero`, `Turing.twoWayBusyBeaverShift_one`, `Turing.twoWayBusyBeaverSigma_one`: score-to-shift comparison, monotonicity, and exact values at $n = 0$ and $n = 1$.
- `Turing.marxenBuntrockTM`, `Turing.marxenBuntrockTM_haltsInStepsOnBlank`, `Turing.marxenBuntrockTM_haltsOnBlank`, `Turing.marxenBuntrockTM_time`, `Turing.marxenBuntrockTM_score`, `Turing.le_twoWayBusyBeaverShift_five`, `Turing.le_twoWayBusyBeaverSigma_five`: the Marxen--Buntrock $5$-state machine achieving $\tau = 47{,}176{,}870$ and $\sigma = 4{,}098$ under standard Lean axioms.
- `Turing.TwoWayBusyBeaverFiveUpperBoundConjecture`, `Turing.twoWayBusyBeaverShift_five_eq_of_upperBoundConjecture`, `Turing.twoWayBusyBeaverFiveUpperBoundConjecture_iff_shift_eq`: canonical $5$-state two-way Busy Beaver upper-bound open conjecture (Aaronson 2020; unrefereed 2024 online `Coq-BB5` formalization), its unconditional equivalence to $S_{\leftrightarrow}(5) = 47{,}176{,}870$, and the conditional evaluation theorem.

**Sources**: [Boolos, Burgess & Jeffrey 2007](https://doi.org/10.1017/cbo9780511804076), *Computability and Logic*; [Radó 1962](https://doi.org/10.1002/j.1538-7305.1962.tb00480.x), *On Non-Computable Functions*; [Marxen & Buntrock 1990](https://zbmath.org/?q=an:0744.68043), *Attacking the busy beaver 5*; [Lin & Radó 1965](https://doi.org/10.1145/321264.321270), *Computer studies of Turing machine problems*; [Brady 1983](https://doi.org/10.1090/s0025-5718-1983-0689479-6), *The determination of the value of Rado's noncomputable function Σ(k) for four-state Turing machines*


### Two-Way Binary Turing Machines

`PaperLib.Computability.TMComputable.TwoWayTM` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TMComputable/TwoWayTM.lean) · 85 public theorems · 17 definitions · 974 lines

Flags: 2 formalization caveats

Classical deterministic two-way infinite-tape binary Turing machines on `Turing.Tape Bool` and `Turing.Dir`.

**Main declarations**

- `Turing.TwoWayTMConfig`, `Turing.TwoWayTMConfig.iterate_tape_nth_eq_false_of_lt`: two-way tape configurations over control state type $Q$ and finite-propagation tape locality.
- `Turing.TwoWayBinaryTM`, `Turing.TwoWayBinaryTM.equivFun`, `Turing.TwoWayBinaryTM.card`: $n$-work-state two-way binary Turing machines of cardinality $(4(n + 1))^{2n}$.
- `Turing.TwoWayBinaryTM.step`, `Turing.TwoWayBinaryTM.initConfig`, `Turing.TwoWayBinaryTM.evalSteps`, `Turing.TwoWayBinaryTM.evalSteps_tape_nth_eq_false_of_lt`: blank-tape transition semantics and spatial support bound $|i| \le k$.
- `Turing.TwoWayBinaryTM.HaltsInStepsOnBlank`, `Turing.TwoWayBinaryTM.HaltsOnBlank`, `Turing.TwoWayBinaryTM.time`, `Turing.TwoWayBinaryTM.score`, `Turing.TwoWayBinaryTM.castLE`: halting predicates, halting time $\tau(M)$, ones-count score $\sigma(M) \le \tau(M)$, and state padding for $0 < m \le n$.
- `Turing.haltZeroTwoWayTM`, `Turing.writeOneHaltTwoWayTM`, `Turing.loopRightTwoWayTM`, `Turing.writeOneRightTwoWayTM`, `Turing.exists_haltsOnBlank`, `Turing.exists_not_haltsOnBlank_of_one_le`, `Turing.TwoWayBinaryTM.SimulatesProcess`, `Turing.not_haltsOnBlank_of_simulatesProcess`, `Turing.writeOneRightTwoWayTM_simulatesProcess`, `Turing.writeOneHaltTwoWayTM_simulatesProcess`: witness machines, nontrivial separation, and non-halting by process simulation.

**Sources**: [Boolos, Burgess & Jeffrey 2007](https://doi.org/10.1017/cbo9780511804076), *Computability and Logic*; [Turing 1937](https://doi.org/10.1112/plms/s2-42.1.230), *On Computable Numbers, with an Application to the Entscheidungsproblem*; [Radó 1962](https://doi.org/10.1002/j.1538-7305.1962.tb00480.x), *On Non-Computable Functions*


### Unary Turing-Machine Computability and Blank-Tape Input Simulation

`PaperLib.Computability.TMComputable.UnaryComputable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TMComputable/UnaryComputable.lean) · 49 public theorems · 7 definitions · 694 lines

This module formalizes unary computability of total numerical functions $f : \mathbb{N} \to \mathbb{N}$ by classical finitary 1-tape Turing machines `FinitaryTM n`, constructs explicit machines for elementary arithmetic functions, and proves the quantitative blank-tape input simulation lemma:

- Unary computation by a fixed $n$-work-state machine (`FinitaryTM.ComputesUnary`), output-tape characterization (`FinitaryTM.computesUnary_iff_halts_and_outputTape`), determinism (`FinitaryTM.ComputesUnary.eq`), congruence (`FinitaryTM.ComputesUnary.congr`), state-padding invariance (`FinitaryTM.computesUnary_castLE_iff`, `FinitaryTM.ComputesUnary.castLE`), and the existential computability predicate (`IsUnaryTMComputable`).
- Explicit finitary machines computing the identity (`finitaryHaltTM_computesUnary_id`, `isUnaryTMComputable_id`), additive translations $x \mapsto x + c$ and successor (`finitaryAddConstTM`, `finitaryAddConstTM_computesUnary`, `isUnaryTMComputable_add_const`, `finitarySuccTM`, `finitarySuccTM_computesUnary`, `isUnaryTMComputable_succ`), and constant functions $x \mapsto c$ (`finitaryConstTM`, `finitaryConstTM_computesUnary`, `isUnaryTMComputable_const`), together with the non-computability of `finitaryLoopTM` (`not_computesUnary_finitaryLoopTM`).
- Blank-tape simulation via unary input prepending (`prependUnaryInputTM`), showing that for any $M \in \mathrm{FinitaryTM}\, m$ and $x \in \mathbb{N}$, the $(2x + m)$-work-state machine `prependUnaryInputTM M x` does not halt before step $2x$ on $\widehat{0}$ (`prependUnaryInputTM_not_haltsInSteps_of_lt`), matches the shifted trajectory of $M$ on $\widehat{x}$ from step $2x$ onward (`prependUnaryInputTM_evalSteps_two_mul_add`), preserves halting (`prependUnaryInputTM_haltsInSteps_two_mul_add_iff`, `prependUnaryInputTM_halts_iff`), and satisfies $\tau(P_x(M), \widehat{0}) = 2x + \tau(M, \widehat{x})$ and $\mathrm{out}(P_x(M), \widehat{0}) = \mathrm{out}(M, \widehat{x})$ whenever $M$ halts on $\widehat{x}$ (`prependUnaryInputTM_evalTime_of_halts`, `prependUnaryInputTM_outputTape_of_halts`).

**Main declarations**

- `FinitaryTM.ComputesUnary`, `IsUnaryTMComputable`: unary Turing-machine computation by a fixed machine $M \in \mathrm{FinitaryTM}\, n$ and unary computability over all state counts.
- `FinitaryTM.computesUnary_iff_halts_and_outputTape`, `FinitaryTM.ComputesUnary.eq`, `FinitaryTM.computesUnary_castLE_iff`: halting/output characterization, determinism, and state-padding invariance.
- `finitaryAddConstTM`, `finitarySuccTM`, `finitaryConstTM`: explicit machines computing $x \mapsto x + c$, `Nat.succ`, and $x \mapsto c$ in unary.
- `prependUnaryInputTM`, `prependUnaryInputTM_evalSteps_two_mul_add`, `prependUnaryInputTM_evalTime_of_halts`, `prependUnaryInputTM_outputTape_of_halts`: $(2x + m)$ blank-tape input-prepending simulation of $M$ on $\widehat{x}$.

**Sources**: [Boolos, Burgess & Jeffrey 2007](https://doi.org/10.1017/cbo9780511804076), *Computability and Logic*; Cutland 1980, *Computability: An Introduction to Recursive Function Theory*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Radó 1962](https://doi.org/10.1002/j.1538-7305.1962.tb00480.x), *On Non-Computable Functions*


### Unary Tape Coding and Bitwise Complementation

`PaperLib.Computability.TMComputable.UnaryTape` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TMComputable/UnaryTape.lean) · 39 public theorems · 5 definitions · 308 lines

This module develops unary tape encodings and bitwise tape complementation on one-way infinite binary tapes `ℕ → Bool`:

- Unary tape encoding (`unaryTape`), cell-level truth characterizations (`unaryTape_eq_true_iff`, `unaryTape_eq_false_iff`), the blank tape (`unaryTape_zero`), single-cell updates (`update_unaryTape_self`, `update_unaryTape_of_lt`, `update_unaryTape_false_self`, `update_unaryTape_false_of_le`), and bounded `true`-cell filter and cardinality identities (`filter_range_unaryTape_eq`, `card_filter_unaryTape_eq`).
- Strict monotonicity, injectivity, and pointwise order embedding of unary coding (`unaryTape_mono`, `unaryTape_strictMono`, `unaryTape_le_iff`, `unaryTape_lt_iff`, `unaryTape_injective`, `unaryTape_inj`, `unaryTapeOrderEmbedding`), together with the unary-tape predicate (`IsUnaryTape`), unique decoding (`IsUnaryTape.existsUnique`), and nontrivial positive and negative witnesses (`nontrivial_tape`, `exists_isUnaryTape`, `exists_not_isUnaryTape`).
- Bitwise tape complementation (`negTape`), agreement with the Boolean algebra complement (`negTape_eq_compl`), order reversal (`negTape_le_negTape_iff`), involutivity and injectivity (`negTape_negTape`, `negTape_involutive`, `negTape_injective`, `negTape_inj`), interaction with cell updates (`negTape_update`), and the bundled permutation (`negTapeEquiv`).

**Main declarations**

- `unaryTape`, `unaryTapeOrderEmbedding`: unary tape encoding $\widehat{n} : \mathbb{N} \to \mathrm{Bool}$ and its bundled order embedding $\mathbb{N} \hookrightarrow_o (\mathbb{N} \to \mathrm{Bool})$.
- `update_unaryTape_self`, `update_unaryTape_false_self`, `filter_range_unaryTape_eq`, `card_filter_unaryTape_eq`: cell-update transitions between $\widehat{n}$ and $\widehat{n + 1}$, and bounded `true`-cell filter and cardinality identities.
- `IsUnaryTape`, `IsUnaryTape.existsUnique`, `not_isUnaryTape_indicator_one`: unary-tape predicate, unique natural-number decoding, and non-unary indicator witness.
- `negTape`, `negTape_eq_compl`, `negTapeEquiv`: bitwise tape complementation, Boolean complement bridge, and involutive permutation of `ℕ → Bool`.

**Sources**: [Boolos, Burgess & Jeffrey 2007](https://doi.org/10.1017/cbo9780511804076), *Computability and Logic*; Cutland 1980, *Computability: An Introduction to Recursive Function Theory*; Sipser 2006, *Introduction to the Theory of Computation*


### Busy Beaver Domination and Uncomputability of Busy Beaver Growth Functions

`PaperLib.Computability.TMComputable.Uncomputability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TMComputable/Uncomputability.lean) · 21 public theorems · 0 definitions · 279 lines

This module connects unary Turing-machine computability (`FinitaryTM.ComputesUnary`, `IsUnaryTMComputable`) with Radó's blank-input Busy Beaver functions (`unaryFinitaryBusyBeaverSigma`, `finitaryBusyBeaverSigma`, `finitaryBusyBeaverShift`) via the $(2x + m)$-work-state input-prepending simulation `prependUnaryInputTM`:

- Blank-input halting, time, and score evaluations for `prependUnaryInputTM` (`prependUnaryInputTM_haltsOnBlank_iff`, `prependUnaryInputTM_time_of_halts`, `FinitaryTM.ComputesUnary.prependUnaryInputTM_haltsOnBlankWithUnary`, `FinitaryTM.ComputesUnary.prependUnaryInputTM_time`, `FinitaryTM.ComputesUnary.prependUnaryInputTM_score`, `FinitaryTM.ComputesUnary.prependUnaryInputTM_unaryScore`).
- Quantitative Busy Beaver domination bounds for unary computation (`FinitaryTM.ComputesUnary.le_unaryFinitaryBusyBeaverSigma`, `FinitaryTM.ComputesUnary.le_finitaryBusyBeaverSigma`, `FinitaryTM.ComputesUnary.two_mul_add_evalTime_le_finitaryBusyBeaverShift`, `FinitaryTM.ComputesUnary.le_finitaryBusyBeaverShift`) and existential domination corollaries for `IsUnaryTMComputable` (`IsUnaryTMComputable.exists_forall_le_unaryFinitaryBusyBeaverSigma`, `IsUnaryTMComputable.exists_forall_le_finitaryBusyBeaverSigma`, `IsUnaryTMComputable.exists_forall_le_finitaryBusyBeaverShift`).
- General growth-rate uncomputability criteria (`not_isUnaryTMComputable_of_forall_exists_gt_unaryFinitaryBusyBeaverSigma`, `not_isUnaryTMComputable_of_forall_exists_gt_finitaryBusyBeaverSigma`, `not_isUnaryTMComputable_of_forall_exists_gt_finitaryBusyBeaverShift`), explicit uncomputable functions $n \mapsto \Sigma_{\mathrm{unary}}(3n) + 1$, $n \mapsto \Sigma(3n) + 1$, and $n \mapsto S(3n) + 1$ (`not_isUnaryTMComputable_unaryFinitaryBusyBeaverSigma_three_mul_add_one`, `not_isUnaryTMComputable_finitaryBusyBeaverSigma_three_mul_add_one`, `not_isUnaryTMComputable_finitaryBusyBeaverShift_three_mul_add_one`), and nontrivial positive and negative witnesses separating `IsUnaryTMComputable` on $\mathbb{N} \to \mathbb{N}$ (`exists_isUnaryTMComputable`, `exists_not_isUnaryTMComputable`).

**Main declarations**

- `prependUnaryInputTM_haltsOnBlank_iff`, `prependUnaryInputTM_time_of_halts`, `FinitaryTM.ComputesUnary.prependUnaryInputTM_haltsOnBlankWithUnary`, `FinitaryTM.ComputesUnary.prependUnaryInputTM_time`, `FinitaryTM.ComputesUnary.prependUnaryInputTM_score`, `FinitaryTM.ComputesUnary.prependUnaryInputTM_unaryScore`: blank-input halting, time, and score evaluations of `prependUnaryInputTM M x`.
- `FinitaryTM.ComputesUnary.le_unaryFinitaryBusyBeaverSigma`, `FinitaryTM.ComputesUnary.le_finitaryBusyBeaverSigma`, `FinitaryTM.ComputesUnary.two_mul_add_evalTime_le_finitaryBusyBeaverShift`, `FinitaryTM.ComputesUnary.le_finitaryBusyBeaverShift`: Busy Beaver upper bounds at state count $2x + m$ for any $m$-state machine computing $f$ in unary.
- `IsUnaryTMComputable.exists_forall_le_unaryFinitaryBusyBeaverSigma`, `IsUnaryTMComputable.exists_forall_le_finitaryBusyBeaverSigma`, `IsUnaryTMComputable.exists_forall_le_finitaryBusyBeaverShift`: existential Busy Beaver domination of every unary Turing-machine computable function.
- `not_isUnaryTMComputable_of_forall_exists_gt_unaryFinitaryBusyBeaverSigma`, `not_isUnaryTMComputable_of_forall_exists_gt_finitaryBusyBeaverSigma`, `not_isUnaryTMComputable_of_forall_exists_gt_finitaryBusyBeaverShift`: growth-rate criteria ruling out unary Turing-machine computability.
- `not_isUnaryTMComputable_unaryFinitaryBusyBeaverSigma_three_mul_add_one`, `not_isUnaryTMComputable_finitaryBusyBeaverSigma_three_mul_add_one`, `not_isUnaryTMComputable_finitaryBusyBeaverShift_three_mul_add_one`, `exists_isUnaryTMComputable`, `exists_not_isUnaryTMComputable`: explicit Busy Beaver uncomputable functions and separation of `IsUnaryTMComputable` on $\mathbb{N} \to \mathbb{N}$.

**Sources**: [Boolos, Burgess & Jeffrey 2007](https://doi.org/10.1017/cbo9780511804076), *Computability and Logic*; [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Radó 1962](https://doi.org/10.1002/j.1538-7305.1962.tb00480.x), *On Non-Computable Functions*


