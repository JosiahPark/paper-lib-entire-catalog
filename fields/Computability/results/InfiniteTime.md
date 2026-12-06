# Infinite Time

Area `PaperLib.Computability.InfiniteTime` of DeepMind's PaperLib: 24 modules, 1,136 public theorems, 284 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 104 | Transfinite Trajectories, Halting Semantics, and Infinite-Time Computability |
| `CoanalyticSemiDecidable` | 9 | Hamkins–Lewis $\Pi^1_1 \subseteq sD$ Inclusion for Infinite-Time Turing Machines |
| `Composition` | 40 | Composition, Pairing, Boolean Closure, and Preimage Closure for 3-Tape ITTMs |
| `ComputableClosure` | 28 | Algebraic Closure, Monotone-Limit Busy Beaver Computability, and Pointclass Helpers for ITTMs |
| `CounterArith` | 52 | Structured Register-Program Arithmetic Subroutines and Clean Computation API |
| `CounterMachine` | 69 | Tape-Counter Machines and Verified Compilation to 3-Tape ITTMs |
| `CounterProg` | 65 | Structured Register Programs and Frame-Preserving Compilation to Tape-Counter Machines |
| `Defs` | 88 | Infinite-Time Turing Machine Control States, Configurations, and Single-Step Dynamics |
| `Dovetailing` | 10 | Dovetailing Simultaneous Simulation, Existential Projection, and Graph Uniformization for ITTMs |
| `DovetailingEval` | 5 | Dovetailing Round Evaluation, Limit Semantics, and Graph Uniformization for ITTMs |
| `DovetailingInit` | 52 | Dovetailing Subroutines, Copy-Run Locality, and Phase-0 Initialization |
| `LimitComputable` | 37 | Monotone $\omega$-Limit Computability for 3-Tape Infinite-Time Turing Machines |
| `LimitConfig` | 61 | Boolean Filter Limits, Limit Configurations, and Transfinite Trajectories |
| `PartialFunction` | 105 | Partial Functions, Welch $\liminf$ Computability, Output-Tape Embeddings, and Semi-Decidability |
| `Primrec` | 21 | Register-Program and 3-Tape ITTM Computability of Classical Computable Functions |
| `Separation` | 49 | Spatial Locality, Trajectory Determination, and Blank-Tape Separation |
| `SigmaPointclass` | 14 | Moschovakis $\Sigma$-Pointclass Structure and $\Pi^1_1$-Recursive Characterization for ITTMs |
| `SimEngine` | 31 | Transfinite 3-Tape ITTM Simulation Engine on Tape-Counter Machines |
| `StatePadding` | 57 | State-Padding Embeddings and Cantor Diagonalization for ITTMs |
| `StrongLooping` | 35 | The Hamkins–Lewis Strong Looping Theorem and Clockable Ordinals |
| `TrackSimulation` | 13 | Unary-Doubling Track Simulation for $3$-Tape Infinite-Time Turing Machines |
| `TreePruningMachine` | 104 | Transfinite Leaf-Pruning Tape-Counter Machine Definitions and Helpers |
| `TreeWellFounded` | 2 | Transfinite Leaf-Pruning Semi-Decidability for Well-Founded Trees on `ITTM3` |
| `WelchDuality` | 85 | Welch's Limit-Inferior Trajectories and Bitwise Negation Duality |

### Transfinite Trajectories, Halting Semantics, and Infinite-Time Computability

`PaperLib.Computability.InfiniteTime.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/InfiniteTime/Basic.lean) · 104 public theorems · 15 definitions · 998 lines

This module develops $3$-tape filter limit configurations, transfinite ordinal execution trajectories, well-ordered first halting stages, canonical trajectory embeddings, and infinite-time computability classes for deterministic $1$-tape (`ITTM1`) and $3$-tape (`ITTM3`) Infinite-Time Turing Machines over one-way infinite binary tapes $\mathbb{N} \to \mathrm{Bool}$:

- Filter-based limit superior and limit inferior $3$-tape configurations (`ITTM3Config.limSupConfig`, `ITTM3Config.limInfConfig`) and the $3$-tape limit-configuration predicate (`ITTM3Config.IsLimitConfig`) with nontrivial positive and negative witnesses.
- Well-ordered least-ordinal uniqueness and existence characterizations (`ordinal_first_unique`, `ordinal_exists_first_iff`) underlying transfinite first-halting semantics.
- Hamkins–Lewis $\limsup$ ordinal trajectories, first-halting predicates, and eventual-halting predicates for $1$-tape machines (`ITTM1.evalConfig`, `ITTM1.FirstHaltsAt`, `ITTM1.Halts`) and $3$-tape machines (`ITTM3.evalConfigTapes`, `ITTM3.evalConfig`, `ITTM3.FirstHaltsAt`, `ITTM3.Halts`), together with computed partial functions (`ITTM3.evalPartFun`).
- Stage-by-stage trajectory and halting simulation along the canonical machine inclusions $\mathcal{M}_n \hookrightarrow \mathcal{M}^{(1)}_n \hookrightarrow \mathcal{M}^{(3)}_n$ (`FinitaryTM.evalConfig_toITTM1_natCast`, `FinitaryTM.haltsInStepsOnBlank_iff_toITTM1`, `FinitaryTM.firstHaltsAt_toITTM1_natCast_iff`, `ITTM1.evalConfig_toITTM3`, `ITTM1.firstHaltsAt_toITTM3_iff`, `ITTM1.halts_toITTM3_iff`).
- State-bounded and unrestricted infinite-time partial-function computability classes (`IsITTMComputableWithAtMostStates`, `IsITTMComputable`) and clean $1$-tape unary computability (`ITTM1.ComputesUnaryCleanly`, `IsOneTapeITTMComputableUnary`).

**Main declarations**

- `ITTM3Config.limSupConfig`, `ITTM3Config.limInfConfig`, `ITTM3Config.IsLimitConfig`: $3$-tape cellwise $\limsup$ and $\liminf$ limit configurations and limit-stage predicate.
- `ordinal_first_unique`, `ordinal_exists_first_iff`: uniqueness and existence of least ordinal witnesses in `Ordinal.{0}`.
- `ITTM1.evalConfig`, `ITTM1.FirstHaltsAt`, `ITTM1.Halts`: $1$-tape transfinite $\limsup$ trajectories and halting predicates.
- `FinitaryTM.evalConfig_toITTM1_natCast`, `FinitaryTM.haltsInStepsOnBlank_iff_toITTM1`, `FinitaryTM.firstHaltsAt_toITTM1_natCast_iff`: finite-stage trajectory and halting agreement for `FinitaryTM.toITTM1`.
- `ITTM3.evalConfigTapes`, `ITTM3.evalConfig`, `ITTM3.FirstHaltsAt`, `ITTM3.Halts`, `ITTM3.evalPartFun`: $3$-tape transfinite $\limsup$ trajectories, halting predicates, and computed partial function.
- `ITTM1.evalConfig_toITTM3`, `ITTM1.firstHaltsAt_toITTM3_iff`, `ITTM1.halts_toITTM3_iff`: transfinite trajectory and halting agreement for `ITTM1.toITTM3`.
- `IsITTMComputableWithAtMostStates`, `IsITTMComputable`, `ITTM1.ComputesUnaryCleanly`, `IsOneTapeITTMComputableUnary`: infinite-time computability predicates on binary tapes and unary functions.

**Sources**: [Sacks 1990](https://doi.org/10.1007/978-3-662-12013-2), *Higher Recursion Theory*; [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; [Hamkins & Lewis 2000](https://doi.org/10.2307/2586556), *Infinite time Turing machines*; [Hamkins & Seabold 2001](https://doi.org/10.1002/1521-3870(200105)47:2<271::aid-malq271>3.0.co;2-6), *Infinite Time Turing Machines With Only One Tape*; [Welch 2000](https://doi.org/10.1112/s0024609399006657), *The Length of Infinite Time Turing Machine Computations*


### Hamkins–Lewis $\Pi^1_1 \subseteq sD$ Inclusion for Infinite-Time Turing Machines

`PaperLib.Computability.InfiniteTime.CoanalyticSemiDecidable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/InfiniteTime/CoanalyticSemiDecidable.lean) · 9 public theorems · 2 definitions · 269 lines

This module establishes unconditionally Hamkins–Lewis's inclusion $\Pi^1_1 \subseteq sD$ on $\mathbb{N}$ and $\mathbb{N} \times \mathbb{N}$: every lightface coanalytic subset of $\mathbb{N}$ (respectively $\mathbb{N} \times \mathbb{N}$) is $3$-tape ITTM-semi-decidable (`IsITTMSemiDecidableNat`, respectively `IsITTMSemiDecidableRel`).

**Main declarations**

- `isITTMSemiDecidableNat_of_computable_tree_isWellFounded`: for any uniformly computable family of descriptive trees `T : ℕ → Descriptive.tree ℕ`, `{x : ℕ | Descriptive.Tree.IsWellFounded (T x)}` is ITTM-semi-decidable.
- `isITTMSemiDecidableNat_of_isLightfacePi11`: unconditional Hamkins–Lewis inclusion $\Pi^1_1 \subseteq sD$ on $\mathbb{N}$.
- `isITTMSemiDecidableRel_of_isLightfacePi11`: unconditional Hamkins–Lewis inclusion $\Pi^1_1 \subseteq sD$ on $\mathbb{N} \times \mathbb{N}$ via Cantor unpairing.
- `setOf_isLightfacePi11_subset_setOf_isITTMSemiDecidableNat` and `setOf_isLightfacePi11_subset_setOf_isITTMSemiDecidableRel`: pointclass subset formulations of $\Pi^1_1 \subseteq sD$.
- `isITTMSemiDecidableNat_of_isLightfaceDelta11`, `isITTMSemiDecidableRel_of_isLightfaceDelta11`, `isITTMSemiDecidableNat_compl_empty_jump`, and `exists_isITTMSemiDecidableNat_not_rePred`: $\Delta^1_1$ corollaries and non-vacuity separation witnesses beyond `REPred`.

**Sources**: [Moschovakis 2009](https://doi.org/10.1090/surv/155), *Descriptive Set Theory*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Sacks 1990](https://doi.org/10.1007/978-3-662-12013-2), *Higher Recursion Theory*; [Hamkins & Lewis 2000](https://doi.org/10.2307/2586556), *Infinite time Turing machines*; [Kleene 1955](https://doi.org/10.2307/2372632), *On the Forms of the Predicates in the Theory of Constructive Ordinals (Second Paper)*


### Composition, Pairing, Boolean Closure, and Preimage Closure for 3-Tape ITTMs

`PaperLib.Computability.InfiniteTime.Composition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/InfiniteTime/Composition.lean) · 40 public theorems · 20 definitions · 1,448 lines

This module establishes identity, sequential composition, input-preserving partial restriction, Cantor pairing composition, parallel conjunction, parallel disjunction, and computable-preimage closure for $3$-tape Infinite-Time Turing Machines (`ITTM3`) using the verified simulation engine in `SimEngine.lean` and structured register programs in `CounterProg.lean`.

**Main declarations**

- `idTCM`, `idITTM3`, `halts_idITTM3`, `unaryTape_mem_idITTM3_evalPartFun`: identity $3$-tape ITTM on unary tapes.
- `SeqTCMState`, `seqTCM`, `seqITTM3`, `seqHaltingITTM3`, `unaryTape_mem_seqITTM3_evalPartFun`, `halts_seqHaltingITTM3_iff`: $2$-phase sequential composition of `M₁ : ITTM3 C₁` followed by `M₂ : ITTM3 C₂` on `M₁`'s output tape in value-returning (`seqITTM3`) and halting (`seqHaltingITTM3`) modes.
- `KeepInputTCMState`, `keepInputTCM`, `keepInputITTM3`, `halts_keepInputITTM3_iff`, `unaryTape_mem_keepInputITTM3_evalPartFun`: input-preserving simulation returning `unaryTape x` iff `M.Halts (unaryTape x)`.
- `andITTM3`, `halts_andITTM3_iff`: sequential conjunction via `seqHaltingITTM3 (keepInputITTM3 M₁) M₂`.
- `ParOrTCMState`, `parOrTCM`, `parOrITTM3`, `halts_parOrITTM3_iff`: lockstep parallel disjunction halting on `unaryTape x` iff `M₁.Halts (unaryTape x) ∨ M₂.Halts (unaryTape x)`.
- `pairRegProg`, `pairTrackMap`, `PairTCMState`, `pairTCM`, `pairITTM3`, `unaryTape_mem_pairITTM3_evalPartFun`: $2$-phase pairing composition computing `unaryTape (Nat.pair y z)` whenever `M₁` outputs `unaryTape y` and `M₂` outputs `unaryTape z` on `unaryTape x`.
- `IsITTMComputableUnary.id`, `IsITTMComputableUnary.comp`, `IsITTMComputableUnary.comp_fun`, `IsITTMComputableUnary.natPair`: identity, composition, and Cantor-pairing closure of unary $3$-tape ITTM computability.
- `IsITTMSemiDecidableNat.inter`, `IsITTMSemiDecidableNat.union`, `IsITTMSemiDecidableNat.preimage_of_computableUnary`: closure of ITTM semi-decidable subsets of $\mathbb{N}$ under binary intersection, binary union, and computable unary preimages.
- `IsITTMSemiDecidableRel.inter`, `IsITTMSemiDecidableRel.union`, `IsITTMSemiDecidableRel.preimage_of_computableUnary`, `IsITTMSemiDecidableRel.preimage_of_computableCode`: closure of ITTM semi-decidable binary relations on $\mathbb{N} \times \mathbb{N}$ under intersection, union, and computable preimages.

**Sources**: [Sacks 1990](https://doi.org/10.1007/978-3-662-12013-2), *Higher Recursion Theory*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Hamkins & Lewis 2000](https://doi.org/10.2307/2586556), *Infinite time Turing machines*; [Welch 2000](https://doi.org/10.1112/s0024609399006657), *The Length of Infinite Time Turing Machine Computations*; [Moschovakis 2009](https://doi.org/10.1090/surv/155), *Descriptive Set Theory*


### Algebraic Closure, Monotone-Limit Busy Beaver Computability, and Pointclass Helpers for ITTMs

`PaperLib.Computability.InfiniteTime.ComputableClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/InfiniteTime/ComputableClosure.lean) · 28 public theorems · 0 definitions · 283 lines

This module combines the sequential/pairing composition engine (`PaperLib.Computability.InfiniteTime.Composition`), the classical `Computable`/`Primrec` register-program compiler (`PaperLib.Computability.InfiniteTime.Primrec`), the monotone $\omega$-limit evaluator (`PaperLib.Computability.InfiniteTime.LimitComputable`), and the primitive-recursive Busy Beaver approximation (`PaperLib.Computability.TMComputable.ComputableEval`) to establish:

1. **Unary and binary algebraic closure of `IsITTMComputableUnary`**: pre- and post-composition with classical `Computable`/`Primrec` functions, binary `Computable₂`/`Primrec₂` combination via Cantor pairing, constants, addition, truncated subtraction, multiplication, exponentiation, factorial, `max`, and `min`.
2. **Monotone $\omega$-limit computability from classical `Computable₂` approximations and Radó's Busy Beaver**: any attained supremum of a `Computable₂` (or `Primrec₂`) sequence is $3$-tape ITTM-computable on unary tapes, yielding unconditionally `IsITTMComputableUnary finitaryBusyBeaverSigma` and an explicit witness separating `IsITTMComputableUnary` from classical `IsUnaryTMComputable`.
3. **Semi-decidable pointclass closure helpers**: coordinate cylinders (`isITTMSemiDecidableRel_computable_snd`, `IsITTMSemiDecidableNat.fst_preimage`, `IsITTMSemiDecidableNat.snd_preimage`), vertical slicing (`IsITTMSemiDecidableRel.slice`), and pullbacks along classical computable maps (`IsITTMSemiDecidableNat.preimage_of_computable`, `IsITTMSemiDecidableRel.preimage_of_computable`).

**Main declarations**

- `IsITTMComputableUnary.const`, `IsITTMComputableUnary.comp_computable`, `IsITTMComputableUnary.computable_comp`, `IsITTMComputableUnary.comp_primrec`, `IsITTMComputableUnary.primrec_comp`, `IsITTMComputableUnary.comp₂_computable`, `IsITTMComputableUnary.comp₂_primrec`: composition and binary closure of unary $3$-tape ITTM computability with classical computable and primitive recursive functions.
- `IsITTMComputableUnary.add`, `IsITTMComputableUnary.sub`, `IsITTMComputableUnary.mul`, `IsITTMComputableUnary.pow`, `IsITTMComputableUnary.add_const`, `IsITTMComputableUnary.const_mul`, `IsITTMComputableUnary.factorial`, `IsITTMComputableUnary.max`, `IsITTMComputableUnary.min`: arithmetic closure of `IsITTMComputableUnary`.
- `isITTMComputableUnary_of_computable₂_monotone_limit`, `isITTMComputableUnary_of_primrec₂_monotone_limit`: monotone $\omega$-limit computability for attained suprema of classical `Computable₂` / `Primrec₂` sequences.
- `isITTMComputableUnary_finitaryBusyBeaverSigma`, `isITTMComputableUnary_finitaryBusyBeaverSigma_three_mul_add_one`, `exists_isITTMComputableUnary_not_isUnaryTMComputable`: unconditional $3$-tape ITTM computability of Radó's classical Busy Beaver function $\Sigma$ and strict separation from classical unary Turing computability.
- `isITTMSemiDecidableRel_rePred_snd`, `isITTMSemiDecidableRel_computable_snd`, `IsITTMSemiDecidableRel.slice`, `IsITTMSemiDecidableNat.fst_preimage`, `IsITTMSemiDecidableNat.snd_preimage`, `IsITTMSemiDecidableNat.preimage_of_computable`, `IsITTMSemiDecidableRel.preimage_of_computable`: semi-decidable cylinder, slice, and computable-preimage closure helpers for $\Sigma$-pointclass instantiation.

**Sources**: [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; [Sacks 1990](https://doi.org/10.1007/978-3-662-12013-2), *Higher Recursion Theory*; [Hamkins & Lewis 2000](https://doi.org/10.2307/2586556), *Infinite time Turing machines*; [Radó 1962](https://doi.org/10.1002/j.1538-7305.1962.tb00480.x), *On Non-Computable Functions*


### Structured Register-Program Arithmetic Subroutines and Clean Computation API

`PaperLib.Computability.InfiniteTime.CounterArith` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/InfiniteTime/CounterArith.lean) · 52 public theorems · 18 definitions · 1,091 lines

This module builds a verified library of arithmetic subroutines over structured finite-register programs (`RegProg K`) and defines the clean partial-function computation predicate `RegProg.ComputesClean` (input and output in register `0`, with all auxiliary registers starting and ending at `0`), preparing for full `Nat.Partrec.Code` compilation and classical-to-ITTM computability bridges.

**Main declarations**

- Basic arithmetic subroutines (`namespace RegProg`): `zeroReg`, `addConst`, `setReg`, `moveAdd`, `moveReg`, `subMove`, `isZero`, `copyAdd`, `copyReg`, `subSat`, `swapReg`, each with exact `RegProg.Eval` evaluation lemmas.
- Compound arithmetic and pairing subroutines (`namespace RegProg`): `ltReg`, `mulReg`, `sqReg`, `natPairReg`, `sqrtReg`, `natUnpairReg`, each preserving its inputs, zeroing all scratch registers, and preserving every untouched register.
- Clean partial-function computation (`namespace RegProg`): `ComputesClean`, `computesClean_def`, `computesClean_iff`, `ComputesClean.dom_iff`, `ComputesClean.eval_lift_iff`, `ComputesClean.eval_seq_lift_iff`, `ComputesClean.castLE`, `eval_seq_iff_of_left`, base constructors (`ComputesClean.zero`, `ComputesClean.succ`, `ComputesClean.left`, `ComputesClean.right`, `ComputesClean.comp`), ITTM bridges (`ComputesClean.isITTMComputableUnary`, `ComputesClean.isITTMSemiDecidableNat`), and positive / negative witnesses (`exists_computesClean`, `exists_not_computesClean`).

**Sources**: Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Minsky 1961](https://doi.org/10.2307/1970290), *Recursive Unsolvability of Post's Problem of "Tag" and other Topics in Theory of Turing Machines*; [Carneiro 2019](https://doi.org/10.4230/lipics.itp.2019.12), *Formalizing Computability Theory via Partial Recursive Functions*; [Hamkins & Lewis 2000](https://doi.org/10.2307/2586556), *Infinite time Turing machines*


### Tape-Counter Machines and Verified Compilation to 3-Tape ITTMs

`PaperLib.Computability.InfiniteTime.CounterMachine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/InfiniteTime/CounterMachine.lean) · 69 public theorems · 28 definitions · 1,480 lines

This module develops the Tape-Counter Machine (`TCMMachine N f Q`) abstraction and its verified compiler `TCMMachine.toITTM3` into $3$-tape Infinite-Time Turing Machines (`ITTM3`), providing composable finite-step, $\omega$-step, and limit-ordinal semantics over $N$ interleaved binary tracks and $f$ global Boolean flags.

**Main declarations**

- `tcmWallTape`, `tcmEncodedTape`, `tcmEncodedTape_injective`, `tcmEncodedTape_eq_iff`: left-wall sentinel (`unaryTape 1`) and interleaved scratch-tape encoding (cell $0$ blank, flags at $1 + j$, tracks at $f + 1 + N \cdot i + t$).
- `ITTM3.evalConfig_isSuccLimit_of_bounds`, `ITTM3.evalConfig_isSuccLimit_of_eventually_eq`: general limit-ordinal `limsup` evaluators for $3$-tape ITTM trajectories.
- `TCMInstr`, `TCMMachine`: instruction set (`halt`, `inc`, `dec`, `readBit`, `writeBit`, `readFlag`, `setFlag`, `flashFlag`, `sweepClear`) and machine bundle with `limDispatch`.
- `TCMRewindTarget`, `TCMWalkTarget`, `TCMMicroState`, `tcmStateCount`, `tcmMicroEquiv`, `tcmWork`, `tcmReadyState`: finite micro-state space and `Fin`-index encoding.
- `TCMMachine.toITTM3`, `TCMMachine.Matches`, `TCMMachine.exists_nat_startup`: verified compiler, ready-state invariant, and finite-time unary input startup into track $0$.
- `TCMMachine.step_inc`, `TCMMachine.step_dec_zero`, `TCMMachine.step_dec_pos`, `TCMMachine.step_readBit`, `TCMMachine.step_writeBit`, `TCMMachine.step_readFlag`, `TCMMachine.step_setFlag`, `TCMMachine.step_flashFlag`, `TCMMachine.step_halt`, `TCMMachine.step_sweepClear`, `TCMMachine.limDispatchSteps`, `TCMMachine.step_limDispatch`.

**Sources**: [Sacks 1990](https://doi.org/10.1007/978-3-662-12013-2), *Higher Recursion Theory*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Minsky 1961](https://doi.org/10.2307/1970290), *Recursive Unsolvability of Post's Problem of "Tag" and other Topics in Theory of Turing Machines*; [Hamkins & Lewis 2000](https://doi.org/10.2307/2586556), *Infinite time Turing machines*; [Koepke & Seyfferth 2009](https://doi.org/10.1016/j.apal.2009.01.005), *Ordinal machines and admissible recursion theory*


### Structured Register Programs and Frame-Preserving Compilation to Tape-Counter Machines

`PaperLib.Computability.InfiniteTime.CounterProg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/InfiniteTime/CounterProg.lean) · 65 public theorems · 15 definitions · 1,094 lines

This module develops structured finite-register programs (`RegProg K`), their deterministic big-step operational semantics (`RegProg.Eval`), and their verified frame-preserving compilation into Tape-Counter Machines (`TCMMachine`) and $3$-tape Infinite-Time Turing Machines (`ITTM3`).

**Main declarations**

- `RegProg`, `RegProg.seqList`, `RegProg.regs`, `RegProg.lift`, `RegProg.nontrivial`: structured register program AST (`skip`, `inc`, `dec`, `seq`, `whileDec`), sequential list composition, touched-register support, and register-reindexing lift.
- `RegProg.Eval`, `RegProg.Eval.unique`, `RegProg.Eval.eq_of_notMem_regs`, `RegProg.Eval.lift_of_injective`, `RegProg.Eval.lift_injective`, `RegProg.eval_lift_iff`: big-step evaluation relation, determinism, frame preservation on untouched registers, and exact invariance under injective register reindexing.
- `RegProg.State`, `RegProg.entryTarget`, `RegProg.compileInstr`, `RegProg.EmbeddedIn`: control-state tree of active instruction nodes, entry-state resolver, instruction compiler, and machine-embedding predicate into an arbitrary `TCMMachine N f Q`.
- `TCMMachine.run_regProg`, `TCMMachine.run_regProg_of_not_eval`: verified finite-step execution of terminating programs with untouched-track and global-flag cellwise frame guarantees for $\limsup$ compatibility, and finite-horizon non-halting for divergent programs.
- `initRegs`, `RegProg.PartialQ`, `RegProg.toPartialTCMMachine`, `RegProg.toPartialTCMMachine_halts_iff`, `RegProg.toPartialTCMMachine_evalPartFun`, `RegProg.isITTMComputableUnary_of_eval`, `RegProg.isITTMSemiDecidableNat_of_eval`: standalone compilation of $K$-register programs into partial `TCMMachine`s with a limit-stage self-loop, yielding exact transfinite halting equivalence across all ordinals and automatic `IsITTMComputableUnary` and `IsITTMSemiDecidableNat` bridges.

**Sources**: Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Sacks 1990](https://doi.org/10.1007/978-3-662-12013-2), *Higher Recursion Theory*; [Minsky 1961](https://doi.org/10.2307/1970290), *Recursive Unsolvability of Post's Problem of "Tag" and other Topics in Theory of Turing Machines*; [Carneiro 2019](https://doi.org/10.4230/lipics.itp.2019.12), *Formalizing Computability Theory via Partial Recursive Functions*; [Hamkins & Lewis 2000](https://doi.org/10.2307/2586556), *Infinite time Turing machines*


### Infinite-Time Turing Machine Control States, Configurations, and Single-Step Dynamics

`PaperLib.Computability.InfiniteTime.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/InfiniteTime/Defs.lean) · 88 public theorems · 18 definitions · 945 lines

This module develops the control state spaces, machine structures, configurations, single-step transition operators, and canonical machine embeddings for deterministic $1$-tape and $3$-tape Infinite-Time Turing Machines (ITTMs) over one-way infinite binary tapes $\mathbb{N} \to \mathrm{Bool}$:

- Transfinite control states (`ITTMState`) of cardinality $n + 2$ (`ITTMState.card`), consisting of the halting state `ITTMState.halt`, the limit state `ITTMState.limit` entered at limit ordinals, and $n$ working states `ITTMState.work` $i$ for $i \in \mathrm{Fin}\, n$, together with the injective inclusion `FinitaryTMState.toITTMState` of classical finitary control states.
- Active (non-halting) control states (`ITTMActiveState`) of cardinality $n + 1$ (`ITTMActiveState.card`) and their injective inclusion `ITTMActiveState.toState` into `ITTMState`.
- $1$-tape Infinite-Time Turing Machines (`ITTM1`) with $n$ working states, initial configurations (`ITTM1.initConfig`), single-step dynamics (`ITTM1.step`) with head/tape locality bounds (`ITTM1.step_head_le`, `ITTM1.step_tape_eq_of_ne_head`), and the injective single-step-commuting embedding `FinitaryTM.toITTM1` (`FinitaryTM.step_toITTM1`) of classical finitary machines.
- $3$-tape configurations (`ITTM3Config`) and $3$-tape Infinite-Time Turing Machines (`ITTM3`) with shared head position across input, scratch, and output tapes, initial configurations (`ITTM3.initConfigTapes`, `ITTM3.initConfig`), single-step dynamics (`ITTM3.step`) with locality bounds, and the canonical injective embedding `ITTM1.toITTM3` (`ITTM1.step_toITTM3`) preserving scratch and output tapes.

**Main declarations**

- `ITTMState`, `ITTMState.equivSum`, `ITTMState.card`, `ITTMState.nontrivial`: transfinite control state space of cardinality $n + 2$.
- `FinitaryTMState.toITTMState`, `FinitaryTMState.toITTMState_injective`: canonical inclusion of finitary control states into `ITTMState`.
- `ITTMActiveState`, `ITTMActiveState.equivOptionFin`, `ITTMActiveState.card`, `ITTMActiveState.toState`: active control states of cardinality $n + 1$ and state inclusion.
- `ITTM1`, `ITTM1.equivProd`, `ITTM1.initConfig`, `ITTM1.step`: $1$-tape ITTMs and single-step dynamics on `OneTapeTMConfig (ITTMState n)`.
- `FinitaryTM.toITTM1`, `FinitaryTM.toITTM1_injective`, `FinitaryTM.step_toITTM1`: canonical single-step-preserving embedding of `FinitaryTM n` into `ITTM1 n`.
- `ITTM3Config`, `ITTM3`, `ITTM3.equivUncurry`, `ITTM3.initConfigTapes`, `ITTM3.initConfig`, `ITTM3.step`: $3$-tape ITTM configurations, machines, and single-step dynamics.
- `ITTM1.toITTM3`, `ITTM1.toITTM3_injective`, `ITTM1.step_toITTM3`: canonical embedding of `ITTM1 n` into `ITTM3 n` acting on the input tape while fixing scratch and output tapes.

**Sources**: [Sacks 1990](https://doi.org/10.1007/978-3-662-12013-2), *Higher Recursion Theory*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Hamkins & Lewis 2000](https://doi.org/10.2307/2586556), *Infinite time Turing machines*; [Hamkins & Seabold 2001](https://doi.org/10.1002/1521-3870(200105)47:2<271::aid-malq271>3.0.co;2-6), *Infinite Time Turing Machines With Only One Tape*


### Dovetailing Simultaneous Simulation, Existential Projection, and Graph Uniformization for ITTMs

`PaperLib.Computability.InfiniteTime.Dovetailing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/InfiniteTime/Dovetailing.lean) · 10 public theorems · 32 definitions · 1,162 lines

This module constructs the dovetailing $3$-tape Infinite-Time Turing Machine `dovetailSearchITTM3 (M : ITTM3 C)` via the Tape-Counter Machine layer (`TCMMachine 11 3 (DovetailQ C)`), simulating `M` simultaneously on `unaryTape (Nat.pair x m)` for all $m \in \mathbb{N}$ in parallel ordinal rounds and halting with output `unaryTape m` for the least $m$ halting at the earliest halting ordinal stage.

**Main declarations**

- `DovetailPairStep`, `DovetailPairRet`, `DovetailQ`: finite control state spaces for the $11$-track, $3$-flag dovetailing Tape-Counter Machine, with `Fintype` instances.
- `dtX`, `dtIn`, `dtScr`, `dtOut`, `dtHead`, `dtState`, `dtM`, `dtLim`, `dtIdx`, `dtA`, `dtB`, `dfInited`, `dfWiping`, `dfMacro`, `dtMaskScratch`, `dtMaskLimit`: canonical track indices, global flag indices, and `sweepClear` wipe masks.
- `dovetailSearchTCM`, `dovetailStateCount`, `dovetailSearchITTM3`: the dovetailing `TCMMachine 11 3 (DovetailQ C)`, its compiled state budget, and the compiled `ITTM3`.
- `dovetailSearchITTM3_evalPartFun_witness`, `dovetailSearchITTM3_evalPartFun_of_existsUnique`: if some copy $m$ halts, `dovetailSearchITTM3 M` halts on `unaryTape x` and outputs `unaryTape m` for some halting copy $m$ (specifically the unique $m$ when $\exists! m$).
- `dovetailSearchITTM3_halts_iff`: exact halting equivalence `(dovetailSearchITTM3 M).Halts (unaryTape x) ↔ ∃ m : ℕ, M.Halts (unaryTape (Nat.pair x m))`.
- `IsITTMSemiDecidableRel.exists_nat`: unconditional existential projection closure of `IsITTMSemiDecidableRel` into `IsITTMSemiDecidableNat`.
- `isITTMComputableUnary_of_graph_mem_isITTMSemiDecidableRel`: unconditional type-$0$ uniformization (Graph Theorem) showing that any total $g : \mathbb{N} \to \mathbb{N}$ whose graph is ITTM-semi-decidable is ITTM-computable on unary tapes.

**Sources**: [Sacks 1990](https://doi.org/10.1007/978-3-662-12013-2), *Higher Recursion Theory*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Hamkins & Lewis 2000](https://doi.org/10.2307/2586556), *Infinite time Turing machines*; [Welch 2000](https://doi.org/10.1112/s0024609399006657), *The Length of Infinite Time Turing Machine Computations*


### Dovetailing Round Evaluation, Limit Semantics, and Graph Uniformization for ITTMs

`PaperLib.Computability.InfiniteTime.DovetailingEval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/InfiniteTime/DovetailingEval.lean) · 5 public theorems · 13 definitions · 1,474 lines

This module completes the transfinite correctness proof for the dovetailing $3$-tape Infinite-Time Turing Machine `dovetailSearchITTM3 (M : ITTM3 C)` defined in `PaperLib.Computability.InfiniteTime.Dovetailing`, building on the verified scratch subroutines, copy-run locality lemmas, and Phase-0 initialization theorem in `PaperLib.Computability.InfiniteTime.DovetailingInit`.

**Main declarations**

- `dovetailSearchITTM3_evalPartFun_witness`: if some simulated copy `m` halts on `unaryTape (Nat.pair x m)`, then `dovetailSearchITTM3 M` halts on `unaryTape x` and outputs `unaryTape m` for some halting copy `m`.
- `dovetailSearchITTM3_evalPartFun_of_existsUnique`: when a unique `m` halts on `unaryTape (Nat.pair x m)`, `unaryTape m ∈ (dovetailSearchITTM3 M).evalPartFun (unaryTape x)`.
- `dovetailSearchITTM3_halts_iff`: exact halting equivalence `(dovetailSearchITTM3 M).Halts (unaryTape x) ↔ ∃ m : ℕ, M.Halts (unaryTape (Nat.pair x m))`.
- `IsITTMSemiDecidableRel.exists_nat`: unconditional closure of `IsITTMSemiDecidableRel` under existential number projection into `IsITTMSemiDecidableNat`.
- `isITTMComputableUnary_of_graph_mem_isITTMSemiDecidableRel`: unconditional type-$0$ uniformization (Graph Theorem) showing that any total function `g : ℕ → ℕ` whose graph is ITTM-semi-decidable is ITTM-computable on unary tapes.

**Sources**: [Sacks 1990](https://doi.org/10.1007/978-3-662-12013-2), *Higher Recursion Theory*; [Moschovakis 2009](https://doi.org/10.1090/surv/155), *Descriptive Set Theory*; [Hamkins & Lewis 2000](https://doi.org/10.2307/2586556), *Infinite time Turing machines*; [Welch 2000](https://doi.org/10.1112/s0024609399006657), *The Length of Infinite Time Turing Machine Computations*


### Dovetailing Subroutines, Copy-Run Locality, and Phase-0 Initialization

`PaperLib.Computability.InfiniteTime.DovetailingInit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/InfiniteTime/DovetailingInit.lean) · 52 public theorems · 11 definitions · 1,477 lines

This module establishes the verified scratch-register subroutines, copy-local finite-step and $\omega$-loop invariants, and Phase-0 initialization theorem (`[0, ω + ω + d₀)`) for the dovetailing $3$-tape Infinite-Time Turing Machine `dovetailSearchTCM` defined in `PaperLib.Computability.InfiniteTime.Dovetailing`.

**Main declarations**

- `DovetailIsScratchCell`, `DovetailScratchRun`: scratch-only cell predicate and composable finite-step execution preserving tracks `0..5` and all flags.
- `dovetail_run_clear`, `dovetail_run_pairSub`, `dovetail_run_gotoLoadAndPair`: verified scratch-register subroutines for `dovetailSearchTCM`.
- `DovetailIsCopyCell`, `DovetailCopyAgreeExcept`, `DovetailCopySeg`, `DovetailCopyRun`: copy-$m$ locality predicate and composable finite-step execution keeping tracks `1..3` within initial/final endpoint values.
- `DovetailCopyMatches`, `DovetailScratchBlank`, `DovetailInitFlags`, `DovetailReadyFlags`: round-boundary track and flag invariants encoding all simulated copies simultaneously.
- `dovetail_omegaCopyLoop`: generic $\omega$-copy loop limit evaluator stabilizing every non-scratch cell before `α + ω`.
- `dovetail_phase0_init_to_round0`: full Phase-0 trajectory from stage $0$ through $\omega + \omega + d_0$, reaching `dovetailRoundEntry C` with all copies initialized to stage $0$ and scratch registers blank.

**Sources**: [Sacks 1990](https://doi.org/10.1007/978-3-662-12013-2), *Higher Recursion Theory*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Hamkins & Lewis 2000](https://doi.org/10.2307/2586556), *Infinite time Turing machines*


### Monotone $\omega$-Limit Computability for 3-Tape Infinite-Time Turing Machines

`PaperLib.Computability.InfiniteTime.LimitComputable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/InfiniteTime/LimitComputable.lean) · 37 public theorems · 11 definitions · 1,147 lines

This module proves the **Monotone $\omega$-Limit Computability Theorem** for $3$-tape Infinite-Time Turing Machines (`ITTM3`): any total function $G : \mathbb{N} \to \mathbb{N}$ that is the attained supremum of a `RegProg`-computable sequence $g : \mathbb{N} \to \mathbb{N} \to \mathbb{N}$ (meaning $\forall x\, t,\; g(x, t) \le G(x)$ and $\forall x,\; \exists t_0,\; G(x) \le g(x, t_0)$, such as Radó's Busy Beaver $\Sigma(n)$ approximated by bounded-time halting scores) is $3$-tape ITTM-computable on unary tapes (`IsITTMComputableUnary G`).

**Main declarations**

- `mlX`, `mlT`, `mlOut`, `mlReg`: canonical track indices for the $(K + 5)$-track monotone-limit Tape-Counter Machine.
- `MonotoneLimitQ`: finite control state space for `monotoneLimitTCM p outReg`, with `Inhabited`, `Nontrivial`, and `Fintype` instances.
- `monotoneLimitTCM`, `monotoneLimitStateCount`, `monotoneLimitITTM3`: the zero-flag `TCMMachine (K + 5) 0 (MonotoneLimitQ p)`, its compiled micro-state count, and the resulting `ITTM3`.
- `monotoneLimitITTM3_firstHaltsAt`, `monotoneLimitITTM3_evalPartFun`: pointwise halting at $\omega + 1 + k$ and partial-function output evaluation $\widehat{y} \in (\mathrm{monotoneLimitITTM3}\, p\, \mathrm{outReg}).\mathrm{evalPartFun}(\widehat{x})$.
- `isITTMComputableUnary_of_regProg_monotone_limit`: Monotone $\omega$-Limit Computability Theorem establishing `IsITTMComputableUnary G` for any attained supremum $G$ of a `RegProg`-computable two-argument sequence $g$.
- `isITTMComputableUnary_id_via_monotoneLimit`: concrete non-vacuity witness instantiating the theorem on `RegProg.skip` to compute `id : ℕ → ℕ`.

**Sources**: [Sacks 1990](https://doi.org/10.1007/978-3-662-12013-2), *Higher Recursion Theory*; [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; [Hamkins & Lewis 2000](https://doi.org/10.2307/2586556), *Infinite time Turing machines*; [Radó 1962](https://doi.org/10.1002/j.1538-7305.1962.tb00480.x), *On Non-Computable Functions*


### Boolean Filter Limits, Limit Configurations, and Transfinite Trajectories

`PaperLib.Computability.InfiniteTime.LimitConfig` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/InfiniteTime/LimitConfig.lean) · 61 public theorems · 6 definitions · 624 lines

This module develops filter-based Boolean limit calculus and configuration-level limit operators underlying Infinite-Time Turing Machines (ITTMs) over one-way infinite binary tapes $\mathbb{N} \to \mathrm{Bool}$:

- Filter characterizations of `Filter.limsup` and `Filter.liminf` on `Bool` (`bool_limsup_eq_true_iff`, `bool_liminf_eq_true_iff`), cofinal `Filter.atTop` specializations (`bool_limsup_atTop_eq_true_iff`, `bool_limsup_atTop_eq_false_iff`, `bool_liminf_atTop_eq_true_iff`, `bool_liminf_atTop_eq_false_iff`), eventual constancy (`bool_limsup_eq_of_eventually_eq`, `bool_liminf_eq_of_eventually_eq`), bitwise De Morgan dualities (`bool_liminf_not`, `bool_limsup_not`), and cofinal ordinal-shift invariance at limit ordinals (`bool_limsup_atTop_ordinal_add`, `bool_liminf_atTop_ordinal_add`).
- Indexed-supremum, limit-superior, and limit-inferior 1-tape configurations (`OneTapeTMConfig.iSupConfig`, `OneTapeTMConfig.limSupConfig`, `OneTapeTMConfig.limInfConfig`), the limit-stage invariant predicate (`OneTapeTMConfig.IsLimitConfig`), and finite-prefix tape truncation (`OneTapeTMConfig.truncate`) with idempotent min-composition (`OneTapeTMConfig.truncate_truncate`).
- General transfinite ordinal trajectories (`transfiniteTrajectory`) defined by transfinite recursion `Ordinal.limitRecOn` with `Filter.atTop` limit aggregation over initial segments `Set.Iio`, together with finite-stage iteration (`transfiniteTrajectory_natCast`) and fixed-point persistence across finite ordinal offsets (`transfiniteTrajectory_add_natCast_of_step_eq`).

**Main declarations**

- `bool_limsup_eq_true_iff`, `bool_liminf_eq_true_iff`, `bool_limsup_atTop_eq_true_iff`, `bool_limsup_atTop_eq_false_iff`, `bool_liminf_atTop_eq_true_iff`, `bool_liminf_atTop_eq_false_iff`: Boolean filter limit characterizations.
- `bool_limsup_eq_of_eventually_eq`, `bool_liminf_eq_of_eventually_eq`, `bool_liminf_not`, `bool_limsup_not`: eventual constancy and bitwise De Morgan dualities for Boolean filter limits.
- `bool_limsup_atTop_ordinal_add`, `bool_liminf_atTop_ordinal_add`: cofinal ordinal-shift invariance of Boolean filter limits at limit ordinals.
- `OneTapeTMConfig.iSupConfig`, `OneTapeTMConfig.limSupConfig`, `OneTapeTMConfig.limInfConfig`: cellwise supremum, $\limsup$, and $\liminf$ 1-tape limit configurations.
- `OneTapeTMConfig.IsLimitConfig`, `OneTapeTMConfig.truncate`: limit-configuration predicate and $B$-cell tape truncation operator.
- `transfiniteTrajectory`, `transfiniteTrajectory_of_isSuccLimit`, `transfiniteTrajectory_natCast`, `transfiniteTrajectory_add_natCast_of_step_eq`: general transfinite ordinal trajectories and stage equations.

**Sources**: [Sacks 1990](https://doi.org/10.1007/978-3-662-12013-2), *Higher Recursion Theory*; [Kleene 1952](https://openalex.org/W1483568252), *Introduction to Metamathematics*; [Hamkins & Lewis 2000](https://doi.org/10.2307/2586556), *Infinite time Turing machines*; [Welch 2000](https://doi.org/10.1112/s0024609399006657), *The Length of Infinite Time Turing Machine Computations*; [Welch 2000](https://doi.org/10.2307/2586695), *Eventually infinite time Turing machine degrees: infinite time decidable reals*


### Partial Functions, Welch $\liminf$ Computability, Output-Tape Embeddings, and Semi-Decidability

`PaperLib.Computability.InfiniteTime.PartialFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/InfiniteTime/PartialFunction.lean) · 105 public theorems · 12 definitions · 966 lines

Flags: 1 formalization caveat

This module develops reusable partial-function, $\liminf$-computability, finitary output-tape embedding, Busy Beaver halting-witness attainment, unary induced function, and ITTM semi-decidability APIs for deterministic $1$-tape (`ITTM1`) and $3$-tape (`ITTM3`) Infinite-Time Turing Machines over binary tapes $\mathbb{N} \to \mathrm{Bool}$:

- $1$-tape ITTM computed partial functions (`ITTM1.evalPartFun`), evaluation of `zeroCleanerITTM1` (`zeroCleanerITTM1_evalPartFun`), state-padding invariance (`ITTM1.evalPartFun_castLE`), and finite-step separation corollaries against `allZeroDetectorITTM3` (`ITTM1.evalPartFun_ne_allZeroDetector_of_firstHaltsAt_nat`, `exists_isITTMComputable_ne_ittm1_evalPartFun_of_firstHaltsAt_nat`).
- Bitwise-negated conjugation (`negTapeDual`) on partial binary-tape functions, $3$-tape Welch $\liminf$ computed partial functions (`ITTM3.evalPartFunLimInf`) using raw `ITTM3.evalConfigLimInf` trajectories, exact Welch duality (`ITTM3.mem_evalPartFunLimInf_toLimInfDual_iff`, `ITTM3.evalPartFunLimInf_toLimInfDual`), $\liminf$ computability classes (`IsITTMComputableWithAtMostStatesLimInf`, `IsITTMComputableLimInf`), duality equivalences (`isITTMComputableWithAtMostStates_iff_limInf_dual`, `isITTMComputable_iff_limInf_dual`), and positive/negative witnesses.
- Output-tape embedding `FinitaryTM.toITTM3Output` executing a classical finitary Turing machine on `ITTM3Config.outputTape` while keeping `inputTape` and `scratchTape` unchanged and looping in `ITTMState.limit` for $\alpha \ge \omega$, preserving both halting and non-halting across all ordinals (`FinitaryTM.halts_toITTM3Output_iff`), together with halting-witness attainment lemmas for Radó's classical Busy Beaver functions (`exists_haltsOnBlank_score_eq_finitaryBusyBeaverSigma`, `exists_haltsOnBlank_time_eq_finitaryBusyBeaverShift`, `exists_haltsOnBlankWithUnary_unaryScore_eq_unaryFinitaryBusyBeaverSigma`).
- Unary induced partial and totalized functions (`unaryInducedPartFun`, `IsUnaryInducedTotal`, `unaryInducedTotal`), $3$-tape ITTM-computable total unary functions (`IsITTMComputableUnary`), exact equivalence with `IsITTMComputable` (`isITTMComputableUnary_iff_exists_isITTMComputable`), and ITTM semi-decidability predicates on $\mathbb{N}$ (`IsITTMSemiDecidableNat`) and $\mathbb{N} \times \mathbb{N}$ via Cantor pairing (`IsITTMSemiDecidableRel`), with countability and positive/negative diagonalization witnesses.

**Main declarations**

- `ITTM1.evalPartFun`, `ITTM1.evalPartFun_dom_iff`, `ITTM1.evalPartFun_eq_some_of_firstHaltsAt`, `ITTM1.mem_evalPartFun_iff`, `zeroCleanerITTM1_evalPartFun`, `ITTM1.evalPartFun_ne_allZeroDetector_of_firstHaltsAt_nat`, `exists_isITTMComputable_ne_ittm1_evalPartFun_of_firstHaltsAt_nat`: $1$-tape computed partial functions and finite-step blank-detector separation.
- `negTapeDual`, `ITTM3.evalPartFunLimInf`, `ITTM3.evalPartFunLimInf_dom_iff`, `ITTM3.evalPartFunLimInf_eq_some_of_firstHaltsAtLimInf`, `ITTM3.mem_evalPartFunLimInf_iff`, `ITTM3.mem_evalPartFunLimInf_toLimInfDual_iff`, `IsITTMComputableWithAtMostStatesLimInf`, `IsITTMComputableLimInf`, `isITTMComputableWithAtMostStates_iff_limInf_dual`, `isITTMComputable_iff_limInf_dual`: Welch $\liminf$ partial-function semantics and duality.
- `FinitaryTM.toITTM3Output`, `FinitaryTM.toITTM3Output_injective`, `FinitaryTM.evalConfig_toITTM3Output_natCast`, `FinitaryTM.firstHaltsAt_toITTM3Output_natCast_iff`, `FinitaryTM.halts_toITTM3Output_iff`, `FinitaryTM.unaryTape_mem_evalPartFun_toITTM3Output_of_haltsOnBlankWithUnary`, `exists_haltsOnBlank_score_eq_finitaryBusyBeaverSigma`, `exists_haltsOnBlank_time_eq_finitaryBusyBeaverShift`, `exists_haltsOnBlankWithUnary_unaryScore_eq_unaryFinitaryBusyBeaverSigma`: output-tape finitary embedding and halting-witness attainment for classical Busy Beaver maxima.
- `unaryInducedPartFun`, `IsUnaryInducedTotal`, `unaryInducedTotal`, `IsITTMComputableUnary`, `isITTMComputableUnary_iff_exists_isITTMComputable`, `IsITTMSemiDecidableNat`, `IsITTMSemiDecidableRel`, `isITTMSemiDecidableRel_iff_exists_ittm3`: unary induced partial and total functions, ITTM unary computability, and ITTM semi-decidability on $\mathbb{N}$ and $\mathbb{N} \times \mathbb{N}$.

**Sources**: [Sacks 1990](https://doi.org/10.1007/978-3-662-12013-2), *Higher Recursion Theory*; [Moschovakis 2009](https://doi.org/10.1090/surv/155), *Descriptive Set Theory*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Hamkins & Lewis 2000](https://doi.org/10.2307/2586556), *Infinite time Turing machines*; [Welch 2000](https://doi.org/10.1112/s0024609399006657), *The Length of Infinite Time Turing Machine Computations*; [Welch 2000](https://doi.org/10.2307/2586695), *Eventually infinite time Turing machine degrees: infinite time decidable reals*; [Hamkins & Seabold 2001](https://doi.org/10.1002/1521-3870(200105)47:2<271::aid-malq271>3.0.co;2-6), *Infinite Time Turing Machines With Only One Tape*; [Radó 1962](https://doi.org/10.1002/j.1538-7305.1962.tb00480.x), *On Non-Computable Functions*


### Register-Program and 3-Tape ITTM Computability of Classical Computable Functions

`PaperLib.Computability.InfiniteTime.Primrec` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/InfiniteTime/Primrec.lean) · 21 public theorems · 5 definitions · 956 lines

This module completes the compilation of all classical partial recursive functions (`Nat.Partrec`) into structured finite-register programs (`RegProg K`) via the clean computation contract `RegProg.ComputesClean` from `PaperLib.Computability.InfiniteTime.CounterArith`, and derives the resulting register-program and $3$-tape Infinite-Time Turing Machine (`ITTM3`) computability and semi-decidability bridges for `Nat.Primrec`, `Nat.Partrec`, `Primrec`, `Computable`, `Primrec₂`, `Computable₂`, `ComputablePred`, and `REPred` on `ℕ` and `ℕ × ℕ`.

**Main declarations**

- `initRegs2`, `initRegs2_def`, `initRegs2_apply`, `initRegs2_zero`, `initRegs2_one`, `initRegs2_of_ge_two`: canonical two-input initial counter valuation placing `(x, y)` in registers `0` and `1` and `0` elsewhere.
- `RegProg.ComputesClean.pair`, `RegProg.ComputesClean.prec`, `RegProg.ComputesClean.rfind`: closure of `RegProg.ComputesClean` under Cantor pairing, primitive recursion, and unbounded minimization, completing the closure of `ComputesClean` under all constructors of `Nat.Partrec`.
- `exists_regProg_computesClean_of_natPartrec`, `exists_regProg_of_natPartrec`, `exists_regProg_of_natPrimrec`, `exists_regProg_of_primrec`, `exists_regProg_of_computable`, `exists_regProg_two_of_primrec₂`, `exists_regProg_two_of_computable₂`: compilation of unary and binary classical recursive functions into `RegProg`.
- `isITTMComputableUnary_of_primrec`, `isITTMComputableUnary_of_computable`, `isITTMSemiDecidableNat_of_computablePred`, `isITTMSemiDecidableNat_of_rePred`, `isITTMSemiDecidableRel_of_rePred`, `isITTMSemiDecidableRel_of_computablePred`: classical computability and semi-decidability bridges into $3$-tape ITTMs.

**Sources**: Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Kleene 1952](https://openalex.org/W1483568252), *Introduction to Metamathematics*; [Minsky 1961](https://doi.org/10.2307/1970290), *Recursive Unsolvability of Post's Problem of "Tag" and other Topics in Theory of Turing Machines*; [Carneiro 2019](https://doi.org/10.4230/lipics.itp.2019.12), *Formalizing Computability Theory via Partial Recursive Functions*; [Hamkins & Lewis 2000](https://doi.org/10.2307/2586556), *Infinite time Turing machines*


### Spatial Locality, Trajectory Determination, and Blank-Tape Separation

`PaperLib.Computability.InfiniteTime.Separation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/InfiniteTime/Separation.lean) · 49 public theorems · 2 definitions · 688 lines

This module develops the transfinite $1$-tape zero-cleaner (`zeroCleanerITTM1`), finite-stage spatial locality and prefix determination for $1$-tape Infinite-Time Turing Machines, Hamkins–Seabold ordinal-shift trajectory determination for $1$-tape and $3$-tape ITTMs, and the blank-tape detection separation (`allZeroDetectorITTM3`) between $3$-tape ITTMs and finite-time $1$-tape ITTMs.

**Main declarations**

- `zeroCleanerITTM1`, `zeroCleanerITTM1_firstHaltsAt`, `zeroCleanerITTM1_computesUnaryCleanly`, `isOneTapeITTMComputableUnary_const_zero`, `not_computesUnaryCleanly_zeroCleanerITTM1_succ`: the transfinite $1$-tape zero-cleaner machine and its clean-computability properties.
- `ITTM1.head_le_of_evalConfig_nat`, `ITTM1.tape_eq_of_evalConfig_nat`, `ITTM1.evalConfig_nat_truncate_eq_of_eq_lt`: finite-stage locality and finite-prefix determination for $1$-tape ITTMs.
- `ITTM1.transfiniteTrajectory_add_eq_of_eq`, `ITTM1.evalConfig_add_eq_of_evalConfig_eq`, `ITTM3.transfiniteTrajectory_add_eq_of_eq`, `ITTM3.evalConfigTapes_add_eq_of_evalConfigTapes_eq`, `ITTM3.evalConfig_add_eq_of_evalConfig_eq`: two-ordinal Hamkins–Seabold trajectory determination for $1$-tape and $3$-tape ITTMs.
- `allZeroDetectorITTM3`, `allZeroDetectorITTM3_firstHaltsAt_blank`, `allZeroDetectorITTM3_evalPartFun_blank`, `allZeroDetectorITTM3_evalPartFun_of_ne_blank`, `isITTMComputable_allZeroDetector`: the $2$-work-state $3$-tape blank-tape detector.
- `ITTM1.firstHaltsAt_update_blank_of_firstHaltsAt_nat`, `ITTM1.not_computes_allZeroDetector_in_finite_steps`: finite-time $1$-tape obstruction to blank-tape detection.

**Sources**: [Sacks 1990](https://doi.org/10.1007/978-3-662-12013-2), *Higher Recursion Theory*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Hamkins & Seabold 2001](https://doi.org/10.1002/1521-3870(200105)47:2<271::aid-malq271>3.0.co;2-6), *Infinite Time Turing Machines With Only One Tape*; [Hamkins & Lewis 2000](https://doi.org/10.2307/2586556), *Infinite time Turing machines*; [Welch 2000](https://doi.org/10.1112/s0024609399006657), *The Length of Infinite Time Turing Machine Computations*


### Moschovakis $\Sigma$-Pointclass Structure and $\Pi^1_1$-Recursive Characterization for ITTMs

`PaperLib.Computability.InfiniteTime.SigmaPointclass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/InfiniteTime/SigmaPointclass.lean) · 14 public theorems · 0 definitions · 230 lines

This module unites the $3$-tape ITTM closure infrastructure (`PartialFunction`, `Composition`, `ComputableClosure`, `DovetailingEval`, `CoanalyticSemiDecidable`) with Moschovakis's $\Sigma$-pointclass framework (`PaperLib.SetTheory.Descriptive.EffectiveDescriptive.Pointclass` and `FiberPointclass`) to establish unconditionally:

1. **Relational composition and $\Sigma$-pointclass structure**: the ITTM-semi-decidable sets and relations $(\{A \subseteq \mathbb{N} \mid \mathrm{IsITTMSemiDecidableNat}\, A\}, \{R \subseteq \mathbb{N} \times \mathbb{N} \mid \mathrm{IsITTMSemiDecidableRel}\, R\})$ are closed under relational composition (`IsITTMSemiDecidableRel.comp`, `IsITTMSemiDecidableRel.comp_computable`) and satisfy all eleven axioms of `PaperLib.Descriptive.IsSigmaPointclass` (`isSigmaPointclass_ittmSemiDecidable`).
2. **Exact graph and $sD$-recursive characterization of `IsITTMComputableUnary`**: a total function $g : \mathbb{N} \to \mathbb{N}$ is $3$-tape ITTM-computable on unary tapes if and only if its graph is ITTM-semi-decidable (`isITTMComputableUnary_iff_graph_mem_isITTMSemiDecidableRel`), if and only if $g$ is $\Gamma$-recursive with respect to the ITTM-semi-decidable $\Sigma$-pointclass (`isGammaRecursive_ittmSemiDecidable_iff_isITTMComputableUnary`).
3. **Every $\Pi^1_1$-recursive function is $sD$-recursive and ITTM-computable**: combining Hamkins–Lewis's inclusion $\Pi^1_1 \subseteq sD$ (`CoanalyticSemiDecidable`) with pointclass monotonicity of `PaperLib.Descriptive.IsGammaRecursive` shows every lightface $\Pi^1_1$ total function $g : \mathbb{N} \to \mathbb{N}$ is $sD$-recursive (`isGammaRecursive_ittmSemiDecidable_of_lightfacePi11`) and $3$-tape ITTM-computable on unary tapes (`isITTMComputableUnary_of_isGammaRecursive_lightfacePi11`).
4. **Non-vacuity witnesses**: Radó's Busy Beaver function `finitaryBusyBeaverSigma` is $sD$-recursive (`isGammaRecursive_ittmSemiDecidable_finitaryBusyBeaverSigma`), while by diagonalization there exists a total function $g : \mathbb{N} \to \mathbb{N}$ that is not $sD$-recursive (`exists_not_isGammaRecursive_ittmSemiDecidable`).

**Main declarations**

- `IsITTMSemiDecidableRel.comp`, `IsITTMSemiDecidableRel.comp_computable`: closure of `IsITTMSemiDecidableRel` under existential relational composition with an arbitrary ITTM-semi-decidable relation (and in particular with any computable binary relation).
- `isSigmaPointclass_ittmSemiDecidable`: the pair of ITTM-semi-decidable subsets of $\mathbb{N}$ and binary relations on $\mathbb{N} \times \mathbb{N}$ forms a Moschovakis $\Sigma$-pointclass (`PaperLib.Descriptive.IsSigmaPointclass`).
- `isITTMSemiDecidableRel_graph_of_isITTMComputableUnary`, `isITTMComputableUnary_iff_graph_mem_isITTMSemiDecidableRel`: exact equivalence between `IsITTMComputableUnary g` and `IsITTMSemiDecidableRel (Function.graph g)`.
- `isITTMComputableUnary_of_isGammaRecursive_ittmSemiDecidable`, `isGammaRecursive_ittmSemiDecidable_iff_isITTMComputableUnary`: exact equivalence between $sD$-recursiveness (`PaperLib.Descriptive.IsGammaRecursive`) and `IsITTMComputableUnary`.
- `isGammaRecursive_ittmSemiDecidable_of_lightfacePi11`, `isITTMComputableUnary_of_isGammaRecursive_lightfacePi11`: unconditional inclusion of lightface $\Pi^1_1$-recursive functions in $sD$-recursive and $3$-tape ITTM-computable unary functions.
- `isGammaRecursive_ittmSemiDecidable_finitaryBusyBeaverSigma`, `exists_not_isGammaRecursive_ittmSemiDecidable`: positive and negative non-vacuity witnesses for $sD$-recursiveness.

**Sources**: [Moschovakis 2009](https://doi.org/10.1090/surv/155), *Descriptive Set Theory*; [Moschovakis 1974](https://doi.org/10.1016/s0049-237x(08)x7092-2), *Elementary Induction on Abstract Structures*; [Sacks 1990](https://doi.org/10.1007/978-3-662-12013-2), *Higher Recursion Theory*; [Hamkins & Lewis 2000](https://doi.org/10.2307/2586556), *Infinite time Turing machines*; [Radó 1962](https://doi.org/10.1002/j.1538-7305.1962.tb00480.x), *On Non-Computable Functions*


### Transfinite 3-Tape ITTM Simulation Engine on Tape-Counter Machines

`PaperLib.Computability.InfiniteTime.SimEngine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/InfiniteTime/SimEngine.lean) · 31 public theorems · 11 definitions · 1,333 lines

This module provides a reusable, glitch-free simulation engine for running arbitrary $3$-tape Infinite-Time Turing Machines (`ITTM3 C`) inside a Tape-Counter Machine (`TCMMachine N f Q`) on four pairwise distinct interleaved tracks, handling finite-step micro-transitions, unary-tape copying, cofinal limit-flag flashing, $\omega$-sweep head resets, and transfinite ordinal clocks.

**Main declarations**

- `eq_tcmEncodedTape_of_zero_false`, `isSuccLimit_iSup_Iio`, `track_limsup_eq_of_bracket`, `forall_of_bracket`, `active_of_state_ne_halt`: reusable ordinal-bracket, track-`limsup`, and active-state helpers for transfinite `TCMMachine` simulations.
- `activeInit?`, `activeInit?_def`, `activeInit?_eq_none_iff`, `activeInit?_eq_some_iff`, `activeInit?_none`, `activeInit?_some`: extracts `Option (ITTMActiveState C)` from `M.initState`.
- `firstHaltsAt_of_tcm_halt`, `Seg`, `Seg_def`, `Seg.trans`, `readUnaryCopy_run`: halting lift, composable finite-step execution segments, and unary-track copy loop for `TCMMachine`.
- `ITTMSimStepState`, `ittmSimStepInstr`, `Distinct4`, `simTracks`, `StepTapeInv`, `simStep_run`: reusable single-step `TCMMachine` micro-gadget simulating one active transition of an `ITTM3 C` on four pairwise distinct tracks without intermediate tape glitches.
- `limReset_run`, `simClock_run`, `simPhase_run`: limit-ordinal dispatch and head-reset gadget, general transfinite ordinal clock induction, and complete single-phase `ITTM3` simulation theorem preserving both first-halting configurations and non-halting divergence.

**Sources**: [Sacks 1990](https://doi.org/10.1007/978-3-662-12013-2), *Higher Recursion Theory*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Hamkins & Lewis 2000](https://doi.org/10.2307/2586556), *Infinite time Turing machines*; [Koepke & Seyfferth 2009](https://doi.org/10.1016/j.apal.2009.01.005), *Ordinal machines and admissible recursion theory*


### State-Padding Embeddings and Cantor Diagonalization for ITTMs

`PaperLib.Computability.InfiniteTime.StatePadding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/InfiniteTime/StatePadding.lean) · 57 public theorems · 5 definitions · 635 lines

This module establishes functorial state-padding embeddings across working-state budgets $m \le n$ for $1$-tape (`ITTM1`) and $3$-tape (`ITTM3`) Infinite-Time Turing Machines, proves transfinite trajectory, halting, and partial-function invariance under state padding, characterizes $\le n$-state ITTM computability by exact $n$-state machines, and proves Cantor diagonalization uncomputability theorems over $IT\text{-}\mathcal{C}$ and clean $1$-tape unary computability.

**Main declarations**

- `ITTMState.castLE`, `FinitaryTMState.toITTMState_castLE`, `ITTMActiveState.castLE`, `ITTMActiveState.toState_castLE`: control-state and active-state padding inclusions.
- `ITTM1.castLE`, `ITTM1.step_castLE`, `ITTM1.evalConfig_castLE`, `ITTM1.firstHaltsAt_castLE_iff`, `ITTM1.halts_castLE_iff`: $1$-tape ITTM state padding.
- `ITTM3.castLE`, `ITTM3.step_castLE`, `ITTM3.evalConfigTapes_castLE`, `ITTM3.evalConfig_castLE`, `ITTM3.firstHaltsAt_castLE_iff`, `ITTM3.halts_castLE_iff`, `ITTM3.evalPartFun_castLE`: $3$-tape ITTM state padding.
- `isITTMComputableWithAtMostStates_iff`: exact $n$-state characterization of `IsITTMComputableWithAtMostStates`.
- `loopITTM3`, `loopITTM3_evalConfig_state_eq_limit`, `not_halts_loopITTM3`, `exists_not_isITTMComputable`, `exists_not_isITTMComputableWithAtMostStates`, `exists_not_isOneTapeITTMComputableUnary`: limit-looping machine and Cantor diagonalization.

**Sources**: [Sacks 1990](https://doi.org/10.1007/978-3-662-12013-2), *Higher Recursion Theory*; [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; [Hamkins & Lewis 2000](https://doi.org/10.2307/2586556), *Infinite time Turing machines*; [Hamkins & Seabold 2001](https://doi.org/10.1002/1521-3870(200105)47:2<271::aid-malq271>3.0.co;2-6), *Infinite Time Turing Machines With Only One Tape*


### The Hamkins–Lewis Strong Looping Theorem and Clockable Ordinals

`PaperLib.Computability.InfiniteTime.StrongLooping` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/InfiniteTime/StrongLooping.lean) · 35 public theorems · 3 definitions · 663 lines

This module establishes the unconditional Hamkins–Lewis countable stabilization and strong looping theorem for deterministic $1$-tape (`ITTM1`) and $3$-tape (`ITTM3`) Infinite-Time Turing Machines over one-way infinite binary tapes $\mathbb{N} \to \mathrm{Bool}$, together with the countable halting bound, the strong looping dichotomy, and the foundational theory of $1$-tape and $3$-tape clockable ordinals:

- Unconditional countable limit periodicity (`ITTM1.exists_countable_limit_strong_looping`, `ITTM3.exists_countable_limit_strong_looping_tapes`, `ITTM3.exists_countable_limit_strong_looping`): for every machine $M$ and input tape $x$, there exist countable limit ordinals $\delta_0 < \delta_1 < \omega_1$ such that the transfinite $\limsup$ trajectory satisfies $c_{\delta_0 + (\delta_1 - \delta_0) \cdot \xi + \eta}(M, x) = c_{\delta_0 + \eta}(M, x)$ for all ordinals $\xi$ and $\eta$.
- Countable halting bounds and the strong looping dichotomy (`ITTM1.FirstHaltsAt.lt_omega_one`, `ITTM1.halts_iff_exists_lt_omega_one`, `ITTM1.strong_looping_dichotomy`, `ITTM3.FirstHaltsAt.lt_omega_one`, `ITTM3.halts_iff_exists_lt_omega_one`, `ITTM3.strong_looping_dichotomy`): every halting computation halts strictly before $\omega_1$, and every computation either first halts at a unique countable ordinal $\alpha < \omega_1$ or never halts and repeats a countable limit cycle transfinitely forever.
- $1$-tape and $3$-tape clockable ordinals (`IsOneTapeClockableOrdinal`, `IsClockableOrdinal`), model inclusion (`IsOneTapeClockableOrdinal.isClockableOrdinal`), exclusion of limit ordinals (`not_isOneTapeClockableOrdinal_of_isSuccLimit`, `not_isClockableOrdinal_of_isSuccLimit`, `not_isOneTapeClockableOrdinal_omega0`, `not_isClockableOrdinal_omega0`), clockability of all finite ordinals and transfinite benchmarks (`isOneTapeClockableOrdinal_natCast`, `isClockableOrdinal_natCast`, `isOneTapeClockableOrdinal_omega0_add_one`, `isClockableOrdinal_omega0_add_one`, `isClockableOrdinal_omega0_add_omega0_add_one`), countability (`countable_setOf_isOneTapeClockableOrdinal`, `countable_setOf_isClockableOrdinal`), strict boundedness below $\omega_1$ (`exists_lt_omega_one_forall_isClockableOrdinal_lt`), and existence of countable non-clockable successor ordinals (`exists_lt_omega_one_add_one_not_isClockableOrdinal`).

**Main declarations**

- `ITTM1.exists_countable_limit_strong_looping`, `ITTM1.FirstHaltsAt.lt_omega_one`, `ITTM1.halts_iff_exists_lt_omega_one`, `ITTM1.strong_looping_dichotomy`: countable limit periodicity, $\omega_1$ halting bound, and strong looping dichotomy for $1$-tape ITTMs.
- `ITTM3.exists_countable_limit_strong_looping_tapes`, `ITTM3.exists_countable_limit_strong_looping`, `ITTM3.FirstHaltsAt.lt_omega_one`, `ITTM3.halts_iff_exists_lt_omega_one`, `ITTM3.strong_looping_dichotomy`: countable limit periodicity, $\omega_1$ halting bound, and strong looping dichotomy for $3$-tape ITTMs.
- `IsOneTapeClockableOrdinal`, `IsClockableOrdinal`, `IsOneTapeClockableOrdinal.isClockableOrdinal`: $1$-tape and $3$-tape clockable ordinals and canonical inclusion.
- `not_isOneTapeClockableOrdinal_of_isSuccLimit`, `not_isClockableOrdinal_of_isSuccLimit`, `isOneTapeClockableOrdinal_natCast`, `isClockableOrdinal_natCast`, `isOneTapeClockableOrdinal_omega0_add_one`, `isClockableOrdinal_omega0_add_one`, `isClockableOrdinal_omega0_add_omega0_add_one`: non-limit obstruction and explicit finite and transfinite clockable ordinals.
- `IsOneTapeClockableOrdinal.lt_omega_one`, `IsClockableOrdinal.lt_omega_one`, `countable_setOf_isOneTapeClockableOrdinal`, `countable_setOf_isClockableOrdinal`, `exists_lt_omega_one_forall_isClockableOrdinal_lt`, `exists_lt_omega_one_add_one_not_isClockableOrdinal`: countable bounds, countability, strict supremum horizon below $\omega_1$, and countable non-clockable successor ordinals.

**Sources**: [Sacks 1990](https://doi.org/10.1007/978-3-662-12013-2), *Higher Recursion Theory*; [Kleene 1952](https://openalex.org/W1483568252), *Introduction to Metamathematics*; [Hamkins & Lewis 2000](https://doi.org/10.2307/2586556), *Infinite time Turing machines*; [Welch 2000](https://doi.org/10.1112/s0024609399006657), *The Length of Infinite Time Turing Machine Computations*


### Unary-Doubling Track Simulation for $3$-Tape Infinite-Time Turing Machines

`PaperLib.Computability.InfiniteTime.TrackSimulation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/InfiniteTime/TrackSimulation.lean) · 13 public theorems · 19 definitions · 1,472 lines

This module constructs an explicit $3$-tape Infinite-Time Turing Machine (`doubleAndSimulateITTM3`) that, given any $M : \mathrm{ITTM3}\, C$ and any $n \in \mathbb{N}$, prepares the interleaved unary encoding of $n$ from `unaryTape 0` using only $\lfloor n / 2 \rfloor$ unary counter states plus a fixed overhead `doubleSimOverhead C` $= 21 C + 56$ independent of $n$, simulates $M$ on `unaryTape n` via a glitch-free $5$-micro-step $2$-cell track encoding ($\Phi(\alpha) = t_0 + 5 \alpha$), wipes the output tape in $\omega$ steps, and unpacks $M$'s unary output incremented by $1$.

**Main declarations**

- `DoubleSimFixedState`, `DoubleSimFixedState.equivFin`, `DoubleSimFixedState.card`, `DoubleSimFixedState.nontrivial`: the $23$ fixed control states shared across Phases 1, 3a, 3b.
- `doubleSimOverhead`, `doubleSimOverhead_def`: explicit overhead `21 * C + 56` independent of `n`.
- `DoubleSimAuxState`, `DoubleSimAuxState.equivFin`, `DoubleSimAuxState.card`, `DoubleSimAuxState.nontrivial`: auxiliary working states of cardinality `doubleSimOverhead C`.
- `doubleSimStateEquiv`, `doubleSimStateEquiv_def`: computable equivalence `Fin (n / 2) ⊕ DoubleSimAuxState C ≃ Fin (n / 2 + doubleSimOverhead C)`.
- `doubleSimTrans`: working-state transition table for `doubleAndSimulateITTM3`.
- `doubleAndSimulateITTM3`: explicit $3$-tape ITTM in `ITTM3 (n / 2 + doubleSimOverhead C)`.
- `unaryTape_succ_mem_doubleAndSimulateITTM3_evalPartFun`: main correctness theorem showing `unaryTape (k + 1) ∈ (doubleAndSimulateITTM3 M n).evalPartFun (unaryTape 0)` whenever `unaryTape k ∈ M.evalPartFun (unaryTape n)`.
- `div_two_add_doubleSimOverhead_le`, `exists_ittm3_evalPartFun_unaryTape_succ`: state-budget corollary for all $n \ge 2 \cdot \mathrm{doubleSimOverhead}(C)$ via `ITTM3.castLE`.

**Sources**: [Sacks 1990](https://doi.org/10.1007/978-3-662-12013-2), *Higher Recursion Theory*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Hamkins & Lewis 2000](https://doi.org/10.2307/2586556), *Infinite time Turing machines*; [Hamkins & Seabold 2001](https://doi.org/10.1002/1521-3870(200105)47:2<271::aid-malq271>3.0.co;2-6), *Infinite Time Turing Machines With Only One Tape*; [Koepke & Seyfferth 2009](https://doi.org/10.1016/j.apal.2009.01.005), *Ordinal machines and admissible recursion theory*


### Transfinite Leaf-Pruning Tape-Counter Machine Definitions and Helpers

`PaperLib.Computability.InfiniteTime.TreePruningMachine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/InfiniteTime/TreePruningMachine.lean) · 104 public theorems · 25 definitions · 1,294 lines

This module defines the $(K + 6)$-track, $4$-flag Tape-Counter Machine `treeWellFoundedTCM` and its compiled $3$-tape Infinite-Time Turing Machine `treeWellFoundedITTM3` for monotone transfinite leaf-pruning on `RegProg`-computable families of descriptive trees `T : ℕ → Descriptive.tree ℕ`, together with the abstract transfinite leaf-pruning recursion (`twDelAt`) and finite-segment frame combinators (`TWRun`, `RoundTrace`, `omegaLoop_exists`) used in `PaperLib.Computability.InfiniteTime.TreeWellFounded`.

**Main declarations**

- `twX`, `twDel`, `twHasChild`, `twU`, `twReg`, `tfInited`, `tfWiping`, `tfMarkDone`, `tfMacro`, `twMaskRound`, `twMaskMark`: canonical track indices (`Fin (K + 6)`), global flag indices (`Fin 4`), and `sweepClear` wipe masks for transfinite leaf-pruning.
- `TreeWFQ`, `TreeWFQ.instFintype`, `twRoundEntry`, `twClearRegsExit`: finite control state space and entry/exit resolvers.
- `treeWellFoundedTCM`, `treeWellFoundedStateCount`, `treeWellFoundedITTM3`: the leaf-pruning Tape-Counter Machine, its working-state budget, and compiled `ITTM3`.
- `twHasChildBool`, `twDelAt`: abstract transfinite leaf-pruning bitsets indexed by `Ordinal.{0}`, together with `exists_twDelAt_root_eq_true_of_isWellFounded` and `twDelAt_root_eq_false_of_not_isWellFounded`.
- `TWRun`, `twSetRegs`, `twRoundTracks`, `twMarkTracks`, `twFlags`, `RoundTrace`: finite-segment and monotone round-trace combinators for the operational soundness proof.

**Sources**: [Moschovakis 2009](https://doi.org/10.1090/surv/155), *Descriptive Set Theory*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Sacks 1990](https://doi.org/10.1007/978-3-662-12013-2), *Higher Recursion Theory*; [Hamkins & Lewis 2000](https://doi.org/10.2307/2586556), *Infinite time Turing machines*; [Kleene 1955](https://doi.org/10.2307/2372632), *On the Forms of the Predicates in the Theory of Constructive Ordinals (Second Paper)*


### Transfinite Leaf-Pruning Semi-Decidability for Well-Founded Trees on `ITTM3`

`PaperLib.Computability.InfiniteTime.TreeWellFounded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/InfiniteTime/TreeWellFounded.lean) · 2 public theorems · 2 definitions · 1,394 lines

This module proves the operational soundness of the $(K + 6)$-track, $4$-flag Tape-Counter Machine `treeWellFoundedTCM` and its compiled $3$-tape Infinite-Time Turing Machine `treeWellFoundedITTM3` (defined in `PaperLib.Computability.InfiniteTime.TreePruningMachine`), establishing unconditionally that well-foundedness of any uniformly `RegProg`-computable family of descriptive trees `T : ℕ → Descriptive.tree ℕ` is ITTM-semi-decidable (`IsITTMSemiDecidableNat`).

**Main declarations**

- `treeWellFoundedITTM3_halts_iff`: exact halting equivalence `(treeWellFoundedITTM3 ...).Halts (unaryTape x) ↔ Descriptive.Tree.IsWellFounded (T x)`.
- `isITTMSemiDecidableNat_of_regProg_tree_isWellFounded`: unconditional semi-decidability of `{x : ℕ | Descriptive.Tree.IsWellFounded (T x)}` for any `RegProg`-computable family of descriptive trees under an injective sequence coding `code : List ℕ → ℕ`.

**Sources**: [Moschovakis 2009](https://doi.org/10.1090/surv/155), *Descriptive Set Theory*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Sacks 1990](https://doi.org/10.1007/978-3-662-12013-2), *Higher Recursion Theory*; [Hamkins & Lewis 2000](https://doi.org/10.2307/2586556), *Infinite time Turing machines*; [Kleene 1955](https://doi.org/10.2307/2372632), *On the Forms of the Predicates in the Theory of Constructive Ordinals (Second Paper)*


### Welch's Limit-Inferior Trajectories and Bitwise Negation Duality

`PaperLib.Computability.InfiniteTime.WelchDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/InfiniteTime/WelchDuality.lean) · 85 public theorems · 11 definitions · 780 lines

This module develops Welch's limit-inferior ($\liminf$) transfinite execution trajectories, first-halting and eventual-halting predicates, and bitwise-negated dual machines for deterministic $1$-tape (`ITTM1`) and $3$-tape (`ITTM3`) Infinite-Time Turing Machines over one-way infinite binary tapes $\mathbb{N} \to \mathrm{Bool}$:

- Welch $\liminf$ ordinal trajectories (`ITTM1.evalConfigLimInf`, `ITTM3.evalConfigLimInfTapes`, `ITTM3.evalConfigLimInf`), initializing standard $3$-tape scratch and output tapes to the $\liminf$-neutral all-`true` tape $\neg \widehat{0}$ (`negTape (unaryTape 0)`), together with limit-stage characterizations, finite-stage iteration (`evalConfigLimInf_natCast`), and finite-offset halting persistence (`evalConfigLimInf_add_natCast_of_state_eq_halt`).
- Limit-inferior first-halting and eventual-halting predicates (`ITTM1.FirstHaltsAtLimInf`, `ITTM1.HaltsLimInf`, `ITTM3.FirstHaltsAtLimInf`, `ITTM3.HaltsLimInf`) with least-ordinal uniqueness and existence characterizations.
- Bitwise-negated dual machines (`ITTM1.toLimInfDual`, `ITTM3.toLimInfDual`), their involutivity, bijectivity, and bundled permutations (`ITTM1.toLimInfDualEquiv`, `ITTM3.toLimInfDualEquiv`).
- Welch's stage-by-stage trajectory and halting duality across all ordinals (`ITTM1.evalConfigLimInf_toLimInfDual`, `ITTM3.evalConfigLimInfTapes_toLimInfDual`, `ITTM3.evalConfigLimInf_toLimInfDual`, `ITTM1.firstHaltsAtLimInf_toLimInfDual_iff`, `ITTM1.haltsLimInf_toLimInfDual_iff`, `ITTM3.firstHaltsAtLimInf_toLimInfDual_iff`, `ITTM3.haltsLimInf_toLimInfDual_iff`), plus nontrivial positive and negative $\liminf$ halting witnesses on `ITTM1 1` and `ITTM3 1`.

**Main declarations**

- `ITTM1.evalConfigLimInf`, `ITTM1.FirstHaltsAtLimInf`, `ITTM1.HaltsLimInf`: $1$-tape transfinite $\liminf$ trajectories and halting predicates.
- `ITTM1.toLimInfDual`, `ITTM1.toLimInfDualEquiv`, `ITTM1.evalConfigLimInf_toLimInfDual`, `ITTM1.firstHaltsAtLimInf_toLimInfDual_iff`, `ITTM1.haltsLimInf_toLimInfDual_iff`: $1$-tape dual machine permutation and stage-by-stage $\liminf$ / $\limsup$ negation duality.
- `ITTM3.evalConfigLimInfTapes`, `ITTM3.evalConfigLimInf`, `ITTM3.FirstHaltsAtLimInf`, `ITTM3.HaltsLimInf`: $3$-tape general and standard $\liminf$ trajectories and halting predicates.
- `ITTM3.toLimInfDual`, `ITTM3.toLimInfDualEquiv`, `ITTM3.evalConfigLimInfTapes_toLimInfDual`, `ITTM3.evalConfigLimInf_toLimInfDual`, `ITTM3.firstHaltsAtLimInf_toLimInfDual_iff`, `ITTM3.haltsLimInf_toLimInfDual_iff`: $3$-tape dual machine permutation and stage-by-stage $\liminf$ / $\limsup$ negation duality.

**Sources**: [Sacks 1990](https://doi.org/10.1007/978-3-662-12013-2), *Higher Recursion Theory*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Welch 2000](https://doi.org/10.1112/s0024609399006657), *The Length of Infinite Time Turing Machine Computations*; [Welch 2000](https://doi.org/10.2307/2586695), *Eventually infinite time Turing machine degrees: infinite time decidable reals*; [Hamkins & Lewis 2000](https://doi.org/10.2307/2586556), *Infinite time Turing machines*


