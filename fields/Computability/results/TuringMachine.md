# Turing Machine

Area `PaperLib.Computability.TuringMachine` of DeepMind's PaperLib: 41 modules, 1,100 public theorems, 621 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Alternating` | 74 | Strictly Alternating Bounded-Space Turing Machines |
| `DyadicEncoding` | 34 | Dyadic Rational Encoding of Binary Turing Tapes |
| `Fractran` | 48 | FRACTRAN Programs, Encodings, and Operational Semantics |
| `OraclePriorityInterop/SingleOracleUseTuringDegreeBridge` | 47 | Single-Oracle Use Principles, Priority Stabilization, and Turing-Degree Bridges |
| `Perturbed` | 114 | Space- and Time-Perturbed Bi-Infinite Turing Machines |
| `PostCorrespondence/Basic` | 133 | Effective Encodings, Free Subsemigroup Generation, and Post Correspondence Foundations |
| `PostCorrespondence/Defs` | 20 | Post Correspondence Problem and $\omega$-Post Correspondence Problem |
| `PostCorrespondence/FloydReduction` | 53 | Floyd's Reduction and Unary Sharpness for the Post Correspondence Problem |
| `PostCorrespondence/TM0Reduction` | 4 | Reduction from Finitary `TM0` Non-Halting to $\omega$PCP |
| `PostCorrespondence/Undecidability` | 25 | Binary Alphabet Encoding and Undecidability of $\omega$PCP |
| `ProbabilisticComputability` | 47 | Probabilistic Computability and the de Leeuw–Moore–Shannon–Shapiro Theorems |
| `TimeSpaceSavitchImmerman/BinaryTapePrimitives` | 42 | Primitive Register Programs, Tape Lifting, and Fenced Binary Codings |
| `TimeSpaceSavitchImmerman/BinaryTapeSubroutines` | 10 | Verified Binary Counter, Zero-Test, and Copy Subroutines in `RegProg` |
| `TimeSpaceSavitchImmerman/ClockedDiagonalSim` | 61 | Binary Tape Codings and Register-Equipped Structured Programs (`RegProg`) |
| `TimeSpaceSavitchImmerman/ConfigSpaceSetup` | 3 | Space-Constructible Setup Subroutine for Configuration-Word Simulations |
| `TimeSpaceSavitchImmerman/ConfigStepAlgebra` | 25 | Lockstep Prefix Invariants for Configuration-Word Acceptance and Step Verification |
| `TimeSpaceSavitchImmerman/ConfigStepVerifier` | 4 | Configuration Step Verifier and Acceptance Checker (`isAcceptCfgWord`, `checkEqOrStepCfgWord`) |
| `TimeSpaceSavitchImmerman/ConfigTapeEncoding` | 54 | Fixed-Length Configuration Tape Encoding and `SimSym` Lifting |
| `TimeSpaceSavitchImmerman/ConfigWordSubroutines` | 11 | Configuration-Word Subroutines: Initialization, Copy, Equality, and Base-`B` Increment |
| `TimeSpaceSavitchImmerman/ConstructibleBounds` | 15 | Amortized `RegProg` Loop Combinators and Constructible Time/Space Bounds |
| `TimeSpaceSavitchImmerman/ExactTimeCompression` | 1 | Exact Linear Time Compression for Multi-Tape Turing Machines |
| `TimeSpaceSavitchImmerman/ImmermanMachine` | 1 | Turing-Machine-Level Immerman–Szelepcsényi Theorem |
| `TimeSpaceSavitchImmerman/ImmermanTapePrimitives` | 33 | Nondeterministic Tape Primitives and `ExecSpec` for Immerman–Szelepcsényi |
| `TimeSpaceSavitchImmerman/MultiTapeMachine` | 100 | Multi-Tape Turing Machines, Configuration Digraphs, and Structured Programs |
| `TimeSpaceSavitchImmerman/MultiTapeSpeedup` | 1 | Hartmanis–Stearns Multi-Tape Linear Time Speedup |
| `TimeSpaceSavitchImmerman/MultiTapeTime` | 5 | Deterministic Multi-Tape Time Complexity (`InMultiTapeDTIME`) |
| `TimeSpaceSavitchImmerman/NondetRegProg` | 29 | Nondeterministic Structured Register Programs (`NRegProg`) |
| `TimeSpaceSavitchImmerman/NondetSpaceCompression` | 1 | Nondeterministic Linear Space Compression |
| `TimeSpaceSavitchImmerman/SavitchImmerman` | 8 | Savitch Middle-First Reachability Stack and Immerman–Szelepcsényi Inductive Counting |
| `TimeSpaceSavitchImmerman/SavitchMachine` | 1 | Turing-Machine-Level Savitch's Theorem (`NSPACE(S) ⊆ DSPACE(S^2)`) |
| `TimeSpaceSavitchImmerman/SavitchStackPrimitives` | 12 | Bit-Stack and Configuration-Word Stack Primitives for Savitch Simulation |
| `TimeSpaceSavitchImmerman/SingleTapeReduction` | 4 | Multi-Tape to Single-Tape Reduction in Quadratic Time and Linear Space |
| `TimeSpaceSavitchImmerman/SpaceCompression` | 11 | Sequential Composition and Linear Space Compression of Multi-Tape Machines |
| `TimeSpaceSavitchImmerman/SpaceHierarchy` | 2 | Deterministic Space Hierarchy Theorem |
| `TimeSpaceSavitchImmerman/TapeNormalization` | 1 | Single-Tape Binary Normalization of Multi-Tape Turing Machines |
| `TimeSpaceSavitchImmerman/TimeHierarchy` | 2 | Deterministic Time Hierarchy Theorem |
| `TimeSpaceSavitchImmerman/UniversalClockContract` | 26 | Tape Invariants, Table Splitting, and Abstract Clock-Tick Contract for Universal Simulation |
| `TimeSpaceSavitchImmerman/UniversalCodeScanner` | 11 | Universal Code-Tape Scanners for Normalized Turing Machines |
| `TimeSpaceSavitchImmerman/UniversalSimulation` | 17 | Prefix Binary Coding and Clocked Universal Evaluation of `NormTM1` |
| `TimeSpaceSavitchImmerman/UniversalStepMachine` | 4 | Universal Single-Step Simulator for Normalized Single-Work-Tape Turing Machines |
| `TimeSpaceSavitchImmerman/UniversalTableLookup` | 6 | Universal Transition-Table Lookup for Normalized Single-Work-Tape Turing Machines |

### Strictly Alternating Bounded-Space Turing Machines

`PaperLib.Computability.TuringMachine.Alternating` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TuringMachine/Alternating.lean) · 74 public theorems · 27 definitions · 1,073 lines

This module develops a model of strictly alternating, $2$-branching Turing machines operating in bounded space (`Turing.AlternatingTM`), together with an exponential-space ($2^{|w|}$) specialization and a concrete finite-state representation (`Turing.FinAlternatingTM`) suited for syntactic encodings and complexity-theoretic reductions.

**Main definitions**

- `Turing.AltQuantifier`, `Turing.AltQuantifier.flip`: universal (`univ`) and existential (`exist`) control-state quantifier modes and duality involution.
- `Turing.isLRMove`, `Turing.moveFin`: non-stationary head movement predicate on `HeadDir` and clamped bounded-tape head update on `Fin S`.
- `Turing.AltTransition`, `Turing.AlternatingTM`, `Turing.AlternatingTM.IsWellFormed`: transition records, strictly alternating $2$-branching machine records, and normal-form well-formedness invariants (universal initial state, $0$-or-$2$ branching, non-stationary moves, strict alternation).
- `Turing.SpaceConfig`, `Turing.SpaceConfig.read`, `Turing.SpaceConfig.quant`, `Turing.SpaceConfig.step`, `Turing.SpaceConfig.IsStep`, `Turing.AlternatingTM.initConfigInSpace`, `Turing.AlternatingTM.initConfig`: bounded-tape configurations of size $S$, single-step transition semantics, initial configurations in arbitrary positive space $S$, and the exponential-space specialization $S = 2^{|w|}$.
- `Turing.AlternatingTM.IsAcceptingTree`, `Turing.AlternatingTM.AcceptsFrom`, `Turing.AlternatingTM.AcceptsInSpace`, `Turing.AlternatingTM.AcceptsLangInSpace`, `Turing.AlternatingTM.Accepts`, `Turing.AlternatingTM.AcceptsLang`: infinite computation-tree acceptance semantics and recognized languages in arbitrary or exponential space.
- `Turing.altLoopAcceptTM`, `Turing.altRejectTM`, `Turing.altHeadTrueTM`: explicit $2$-state well-formed Boolean alternating Turing machine witnesses.
- `Turing.FinAlternatingTM`, `Turing.FinAlternatingTM.toAlternatingTM`, `Turing.FinAlternatingTM.IsWellFormed`, `Turing.FinAlternatingTM.AcceptsInSpace`, `Turing.FinAlternatingTM.AcceptsLangInSpace`, `Turing.FinAlternatingTM.Accepts`, `Turing.FinAlternatingTM.AcceptsLang`: concrete finite-alphabet alternating Turing machine backed by `Fin numQ` and `Fin numΓ`.

**Main results**

- `Turing.AltQuantifier.flip_flip`, `Turing.AltQuantifier.flip_ne_self`, `Turing.AltQuantifier.flip_inj`: involution, fixed-point-freeness, and injectivity of `AltQuantifier.flip`.
- `Turing.moveFin_left_of_pos`, `Turing.moveFin_right_of_lt`, `Turing.pred_le_moveFin_val`, `Turing.moveFin_val_le_succ`, `Turing.moveFin_val_eq_move_of_lt`: clamped bounded-head bounds and agreement with `HeadDir.move`.
- `Turing.AlternatingTM.AcceptsFrom.unfold`, `Turing.AlternatingTM.acceptsFrom_univ_iff`, `Turing.AlternatingTM.acceptsFrom_exist_iff`, `Turing.AlternatingTM.not_acceptsFrom_of_trans_empty`: root unfolding, universal and existential one-step characterizations, and empty-transition rejection.
- `Turing.AlternatingTM.AcceptsFrom.exists_strict_tree`, `Turing.AlternatingTM.IsWellFormed.quant_of_prefixClosed_tree`: prefix-closed strict existential strategy extraction and strict quantifier-mode alternation along paths.
- `Turing.altLoopAcceptTM_isWellFormed`, `Turing.altLoopAcceptTM_accepts`, `Turing.altRejectTM_isWellFormed`, `Turing.not_altRejectTM_accepts`, `Turing.altHeadTrueTM_isWellFormed`, `Turing.altHeadTrueTM_accepts_singleton_true`, `Turing.not_altHeadTrueTM_accepts_singleton_false`: well-formedness, universal acceptance, universal rejection, and non-constant language separation witnesses.

**Sources**: [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; [Holt, Rees & Röver 2017](https://doi.org/10.1017/9781316588246), *Groups, languages and automata*


### Dyadic Rational Encoding of Binary Turing Tapes

`PaperLib.Computability.TuringMachine.DyadicEncoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TuringMachine/DyadicEncoding.lean) · 34 public theorems · 11 definitions · 649 lines

This module establishes the canonical bijection between finitely supported binary Turing machine tapes `Turing.Tape Bool` (an infinite two-way sequence of binary cells with finitely many `true` entries and a distinguished head cell) and the nonnegative dyadic rationals `{ q : Dyadic // 0 ≤ q }`.

**Main definitions**

- `PaperLib.Computability.listBlankToNat`: binary natural-number encoding of a left half-tape.
- `PaperLib.Computability.natToListBlank`: binary decoding of a natural number to a left half-tape.
- `PaperLib.Computability.listBlankToDyadicFrac`: fractional dyadic encoding in `[0, 1)` of a right half-tape.
- `PaperLib.Computability.tapeToDyadic`: the dyadic coordinate of a binary `Turing.Tape Bool`.
- `PaperLib.Computability.tapeToDyadicEquiv`: the bijection `Turing.Tape Bool ≃ { q : Dyadic // 0 ≤ q }`.

**Main results**

- `PaperLib.Computability.tapeToDyadic_move_left`: moving the head left halves the dyadic value.
- `PaperLib.Computability.tapeToDyadic_move_right`: moving the head right doubles the dyadic value.
- `PaperLib.Computability.tapeToDyadic_write_true`: marking an empty head cell adds `1`.
- `PaperLib.Computability.tapeToDyadic_write_false`: erasing a marked head cell subtracts `1`.
- `PaperLib.Computability.head_eq_true_iff_floor_mod_two`: reading the head cell corresponds to checking `⌊q.toRat⌋ % 2 = 1`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Dyadic Rational Encoding of Binary Turing Tapes. (34 declarations; Post 1936; Kisil 2010)

**Sources**: [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; [Holt, Rees & Röver 2017](https://doi.org/10.1017/9781316588246), *Groups, languages and automata*; [Post 1936](https://doi.org/10.2307/2269031), *Finite combinatory processes—formulation*; [Kisil 2010](https://doi.org/10.1063/1.3431506), *Computation and Dynamics: Classical and Quantum*


### FRACTRAN Programs, Encodings, and Operational Semantics

`PaperLib.Computability.TuringMachine.Fractran` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TuringMachine/Fractran.lean) · 48 public theorems · 18 definitions · 854 lines

Flags: 2 formalization caveats

This module establishes the foundational definitions, effective encodings, and deterministic small-step operational semantics for Conway's FRACTRAN register-machine language under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Positive rationals (`PosRat`)**: extensional structure of strictly positive rationals, its reduced coprime-pair bijection `posRatEquivCoprime`, constructive `Primcodable` and `Denumerable` encodings, and primitive recursiveness of rational construction (`PosRat.mkPos`) and numerator/denominator extraction.
2. **FRACTRAN programs (`FractranProgram`)**: finite lists of positive rational fractions with extensionality, list bijection `fractranProgramEquivList`, `Primcodable` instance, and primitive recursive constructors/destructors.
3. **Operational semantics**: single-fraction multiplication `PosRat.tryMul`, deterministic step functions `FractranProgram.step` and `FractranProgram.stepOrZero`, iterated execution `FractranProgram.trajectory`, halting predicates `FractranProgram.Halts` and `FractranProgram.UniversalHalts`, primitive recursiveness of step and trajectory evaluation, and ceiling-based step upper bounds `FractranProgram.ceilBound`.
4. **Canonical benchmarks**: the universally halting empty program `emptyFractran`, the diverging unit-loop program `loopFractran`, and Conway's 7-fraction Hamming-weight program `hammingWeightFractran` on input `8 = 2 ^ 3` reaching `169 = 13 ^ 2` in 9 steps.

**Main declarations**

- `PaperLib.Computability.PosRat`, `PaperLib.Computability.posRat_val_eq_div`, `PaperLib.Computability.posRatEquivCoprime`, `PaperLib.Computability.instPrimcodablePosRat`, `PaperLib.Computability.posRatDenumerable`, `PaperLib.Computability.PosRat.mkPos`, `PaperLib.Computability.PosRat.mkPos_val`, `PaperLib.Computability.primrec₂_posRat_mkPos`, `PaperLib.Computability.primrec_posRat_numNat`, `PaperLib.Computability.primrec_posRat_den`.
- `PaperLib.Computability.FractranProgram`, `PaperLib.Computability.fractranProgramEquivList`, `PaperLib.Computability.instPrimcodableFractranProgram`, `PaperLib.Computability.primrec_fractranProgram_mk`, `PaperLib.Computability.primrec_fractranProgram_fractions`.
- `PaperLib.Computability.PosRat.tryMul`, `PaperLib.Computability.PosRat.tryMul_def`, `PaperLib.Computability.PosRat.tryMul_eq_some_iff`, `PaperLib.Computability.PosRat.tryMul_pos`, `PaperLib.Computability.primrec₂_posRat_tryMul`, `PaperLib.Computability.FractranProgram.step`, `PaperLib.Computability.FractranProgram.step_def`, `PaperLib.Computability.FractranProgram.step_zero`, `PaperLib.Computability.FractranProgram.step_of_pos`, `PaperLib.Computability.FractranProgram.step_pos`, `PaperLib.Computability.primrec₂_fractranProgram_step`, `PaperLib.Computability.FractranProgram.stepOrZero`, `PaperLib.Computability.FractranProgram.stepOrZero_def`, `PaperLib.Computability.FractranProgram.stepOrZero_zero`, `PaperLib.Computability.FractranProgram.stepOrZero_eq_of_step`, `PaperLib.Computability.FractranProgram.stepOrZero_eq_zero_of_step_none`, `PaperLib.Computability.FractranProgram.stepOrZero_eq_zero_iff`, `PaperLib.Computability.primrec₂_fractranProgram_stepOrZero`, `PaperLib.Computability.FractranProgram.trajectory`, `PaperLib.Computability.FractranProgram.trajectory_def`, `PaperLib.Computability.FractranProgram.trajectory_zero`, `PaperLib.Computability.FractranProgram.trajectory_succ`, `PaperLib.Computability.FractranProgram.trajectory_add`, `PaperLib.Computability.FractranProgram.trajectory_eq_zero_of_le`, `PaperLib.Computability.primrec_fractranProgram_trajectory`, `PaperLib.Computability.primrec_fractranProgram_trajectory_eval`, `PaperLib.Computability.FractranProgram.Halts`, `PaperLib.Computability.FractranProgram.halts_def`, `PaperLib.Computability.FractranProgram.halts_zero`, `PaperLib.Computability.FractranProgram.halts_iff_trajectory_eq_zero`, `PaperLib.Computability.FractranProgram.UniversalHalts`, `PaperLib.Computability.FractranProgram.universalHalts_def`, `PaperLib.Computability.FractranProgram.ceilBound`, `PaperLib.Computability.FractranProgram.ceilBound_def`, `PaperLib.Computability.FractranProgram.one_le_ceilBound`, `PaperLib.Computability.FractranProgram.le_ceilBound_of_mem`, `PaperLib.Computability.FractranProgram.stepOrZero_le_mul_ceilBound`, `PaperLib.Computability.FractranProgram.stepOrZero_lt_mul_ceilBound_add_one`.
- `PaperLib.Computability.emptyFractran`, `PaperLib.Computability.emptyFractran_universalHalts`, `PaperLib.Computability.loopFractran`, `PaperLib.Computability.loopFractran_not_halts_one`, `PaperLib.Computability.loopFractran_not_universalHalts`, `PaperLib.Computability.hammingWeightFractran`, `PaperLib.Computability.hammingWeightFractran_trajectory_nine`, `PaperLib.Computability.hammingWeightFractran_step_169`, `PaperLib.Computability.hammingWeightFractran_halts_eight`.

**Literature-linked results**

- *theorem, close match* — Primitive recursiveness of FRACTRAN single-step and k-step evaluation, one-step multiplicative ceiling bound, and concrete halting/non-halting program witnesses. (8 declarations; Endrullis, Grabmayer & Hendriks 2009; Czerwiński & Orlikowski 2021; Carneiro 2019)

**Sources**: [Endrullis, Grabmayer & Hendriks 2009](https://doi.org/10.48550/arxiv.0903.4366), *Complexity of Fractran and Productivity*; [Czerwiński & Orlikowski 2021](https://doi.org/10.4230/lipics.fscd.2021.18), *Synthetic Undecidability of MSELL via FRACTRAN Mechanised in Coq*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Carneiro 2019](https://doi.org/10.4230/lipics.itp.2019.12), *Formalizing Computability Theory via Partial Recursive Functions*


### Single-Oracle Use Principles, Priority Stabilization, and Turing-Degree Bridges

`PaperLib.Computability.TuringMachine.OraclePriorityInterop.SingleOracleUseTuringDegreeBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TuringMachine/OraclePriorityInterop/SingleOracleUseTuringDegreeBridge.lean) · 47 public theorems · 1 definitions · 902 lines

This module bridges three components of the computability stack under standard Lean axioms: single-oracle bounded evaluation and stage-use semantics (`TauCeti.Oracle.Single.Code`), finite-injury priority agreement and restraint bookkeeping (`TauCeti.Priority`), and the upper semilattice of partial and total Turing degrees (`TuringDegree`).

**Main results**

- **Bounded-stage oracle use principles**:
- `Computability.OraclePriorityInterop.evaln_eq_of_agreesAt_stageUse`, `Computability.OraclePriorityInterop.evaln_eq_of_isSome_stageUse`, `Computability.OraclePriorityInterop.agreesAt_of_agreesAt_stageUse`, `Computability.OraclePriorityInterop.stageUse_eq_of_agreesAt_stageUse`, `Computability.OraclePriorityInterop.evalHalt_eq_of_agreesAt_stageUse`, `Computability.OraclePriorityInterop.evalUse_eq_of_agreesAt_stageUse`, `Computability.OraclePriorityInterop.eval_eq_of_agreesAt_stageUse`, `Computability.OraclePriorityInterop.evalStage_eq_of_agreesAt_stageUse`, `Computability.OraclePriorityInterop.evaln_setAnswers_eq_of_mem_iff_lt_stageUse`, `Computability.OraclePriorityInterop.evaln_eq_of_zero_stageUse`, and `Computability.OraclePriorityInterop.agreesAt_iff_evalHalt_mem`: agreement of oracle answer tables below `stageUse` preserves bounded runs, normalized stage runs, unbounded halting records, partial use functionals, and agreement predicates.
- **Single-oracle code reductions and Turing degrees**:
- `Computability.OraclePriorityInterop.oracleComputable_implies_turingDegree_le`, `Computability.OraclePriorityInterop.codeEval_set_implies_turingDegree_le`, `Computability.OraclePriorityInterop.codeEval_fun_implies_turingDegree_le`, `Computability.OraclePriorityInterop.turingDegree_ofPFun_le_iff_exists_code`, `Computability.OraclePriorityInterop.turingDegree_ofSet_le_iff_exists_code`, `Computability.OraclePriorityInterop.turingDegree_ofPFun_le_sup_of_codes`, `Computability.OraclePriorityInterop.turingDegree_ofSet_sup_le_of_codes`, `Computability.OraclePriorityInterop.turingDegree_ofSet_le_ofSet_of_forall_agreesAt`, `Computability.OraclePriorityInterop.turingDegree_ofPFun_eq_bot_of_use_zero`, and `Computability.OraclePriorityInterop.turingDegree_ofSet_eq_bot_of_queryFree`: soundness and completeness of single-oracle code evaluation for `TuringDegree` inequalities, suprema, and the computable degree `⊥`.
- **Restraint-guarded agreement monotonicity and finite-injury stabilization**:
- `Computability.OraclePriorityInterop.agreementLength_mono_in_restraint`, `Computability.OraclePriorityInterop.agreementRestraint_mono_in_restraint`, `Computability.OraclePriorityInterop.agreementLength_mono_of_injuriesAt_eq_empty_Ico`, `Computability.OraclePriorityInterop.eventually_le_agreementLength_of_frequently_le`, `Computability.OraclePriorityInterop.liminf_agreementLength_eq_limsup_agreementLength`, `Computability.OraclePriorityInterop.eval_stageLimit_eq_of_unbounded_agreementLength`, `Computability.OraclePriorityInterop.unbounded_agreementLength_implies_turingDegree_le`, `Computability.OraclePriorityInterop.unbounded_agreementLength_implies_turingDegree_eq_bot`, and `Computability.OraclePriorityInterop.eventually_agreementLength_eq_of_not_turingDegree_le`: preservation of agreement lengths and restraints on injury-free intervals, collapse of `liminf` and `limsup` under finite injury, Turing-degree translation of unbounded agreement, and stabilization under non-reducibility.
- **Concrete non-vacuity and sharpness witnesses**:
- `Computability.OraclePriorityInterop.oracleCode_stageUse_witness`, `Computability.OraclePriorityInterop.succCode_zero_stageUse_witness`, `Computability.OraclePriorityInterop.turingDegree_ofSet_sup_reduction_witness`, and `Computability.OraclePriorityInterop.finiteInjury_agreementLength_stabilization_witness`.

**Sources**: [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Soare 2016](https://doi.org/10.1007/978-3-642-31933-4), *Turing Computability: Theory and Applications*; [Shoenfield 1959](https://doi.org/10.2307/1970028), *On Degrees of Unsolvability*; [Sacks 1963](https://doi.org/10.2307/1970214), *On the Degrees Less than 0'*


### Space- and Time-Perturbed Bi-Infinite Turing Machines

`PaperLib.Computability.TuringMachine.Perturbed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TuringMachine/Perturbed.lean) · 114 public theorems · 41 definitions · 1,401 lines

Flags: 2 formalization caveats

This module develops a paper-independent theory of bi-infinite tape Turing machines under spatial and temporal perturbations, finite radius-`n` window abstractions, and trajectory-length languages associated with polynomial-time metrics, all under standard Lean axioms:

1. **Three-way head directions** (`Turing.Dir3`, `Turing.Dir3.toInt`, `Turing.Dir3.equivFin3`).
2. **Bi-infinite tape Turing machines** (`Turing.BiInfiniteTM`, `Turing.BiInfiniteTM.IsDeterministic`, `Turing.BiInfiniteTM.Cfg`, `Turing.BiInfiniteTM.initTape`, `Turing.BiInfiniteTM.initCfg`, `Turing.BiInfiniteTM.applyMove`, `Turing.BiInfiniteTM.Step`, `Turing.BiInfiniteTM.Reaches`, `Turing.BiInfiniteTM.Accepts`, `Turing.BiInfiniteTM.Rejects`, `Turing.BiInfiniteTM.acceptedLang`, `Turing.BiInfiniteTM.rejectedLang`, `Turing.BiInfiniteTM.AlwaysHalts`).
3. **Space-perturbed Turing machines** (`Turing.BiInfiniteTM.PerturbOutside`, `Turing.BiInfiniteTM.SpacePerturbedStep`, `Turing.BiInfiniteTM.SpacePerturbedReaches`, `Turing.BiInfiniteTM.spacePerturbedLang`, `Turing.BiInfiniteTM.omegaSpacePerturbedLang`, `Turing.BiInfiniteTM.funSpacePerturbedLang`), monotonicity, and always-halting robustness (`Turing.BiInfiniteTM.IsDeterministic.omegaSpacePerturbedLang_eq_acceptedLang`).
4. **Finite radius-`n` window abstractions** (`Turing.BiInfiniteTM.WindowCfg`, `Turing.BiInfiniteTM.card_windowCfg`, `Turing.BiInfiniteTM.windowProj`, `Turing.BiInfiniteTM.windowLift`, `Turing.BiInfiniteTM.windowDigraph`, `Turing.BiInfiniteTM.windowDigraph_adj_iff`, `Turing.BiInfiniteTM.spacePerturbedAccepts_iff_windowDigraph_reaches`, `Turing.BiInfiniteTM.mem_spacePerturbedLang_congr_take`).
5. **Time-perturbed Turing machines and time-metric distances** (`Turing.BiInfiniteTM.TimePerturbedStep`, `Turing.BiInfiniteTM.TimePerturbedReaches`, `Turing.BiInfiniteTM.timePerturbedLang`, `Turing.BiInfiniteTM.omegaTimePerturbedLang`, `Turing.BiInfiniteTM.funTimePerturbedLang`, `Turing.BiInfiniteTM.IsDeterministic.omegaTimePerturbedLang_eq_acceptedLang`, `Turing.BiInfiniteTM.IsTimeMetric`, `Turing.BiInfiniteTM.trajLength`, `Turing.BiInfiniteTM.IsRun`, `Turing.BiInfiniteTM.lengthLang`, `Turing.BiInfiniteTM.funLengthLang`).
6. **Non-vacuity witnesses** (`Turing.headTrueTM`, `Turing.rightScanTrueTM`).

**Public declarations** (extracted from source; the module docstring lists none)

`Dir3`, `Dir3.equivFin3`, `Dir3.equivFin3_left`, `Dir3.equivFin3_stay`, `Dir3.equivFin3_right`, `Dir3.equivFin3_symm_zero`, `Dir3.equivFin3_symm_one`, `Dir3.equivFin3_symm_two`, `Dir3.card_eq`, `Dir3.toInt`, `Dir3.toInt_def`, `Dir3.toInt_left`, `Dir3.toInt_stay`, `Dir3.toInt_right`, `Dir3.abs_toInt_le_one`, `BiInfiniteTM`, `IsDeterministic`, `isDeterministic_def`, `isDeterministic_iff`, `Cfg`, `initTape`, `initTape_def`, `initTape_apply`, `initCfg`, `initCfg_def`, `initCfg_state`, `initCfg_tape`, `applyMove`, `applyMove_def`, `applyMove_apply`, `Step`, `step_def`, `step_iff`, `IsDeterministic.step_unique`, `Reaches`, `reaches_iff`, `reaches_accept_closed`, `reaches_reject_closed`, `Accepts`, `accepts_iff` …

**Sources**: Hopcroft & Ullman 1979, *Introduction to Automata Theory, Languages, and Computation*; Sipser 2006, *Introduction to the Theory of Computation*; [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*


### Effective Encodings, Free Subsemigroup Generation, and Post Correspondence Foundations

`PaperLib.Computability.TuringMachine.PostCorrespondence.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TuringMachine/PostCorrespondence/Basic.lean) · 133 public theorems · 25 definitions · 1,470 lines

Foundational infrastructure for the Post Correspondence Problem (PCP) and algorithmic freeness of finitely generated subsemigroups:

1. Canonical `Primcodable` encodings and primitive recursive / computable operations on `FreeSemigroup α` (including `IsComputableMul` and `PaperLib.FreeSemigroup.primrec_toFreeMonoid` for Mathlib's `FreeSemigroup.toFreeMonoid`), `Finset α` (via strictly `Encodable.encode`-sorted lists without `[DecidableEq α]`), and `Matrix (Fin m) (Fin n) α`.
2. Subsemigroup freeness over a generating set (`PaperLib.Subsemigroup.IsFreeOver`, `PaperLib.Subsemigroup.liftToClosure`, invariance, indecomposability characterization, and positive/separating witnesses).
3. Post Correspondence Problem over `FreeMonoid A × FreeMonoid A` (`PaperLib.Computability.PostCorrespondence.IsSolution`, `PaperLib.Computability.PostCorrespondence.HasSolution`, `PaperLib.Computability.PostCorrespondence.IsNontrivial`, `PaperLib.Computability.PostCorrespondence.IsSymmetric`, `PaperLib.Computability.PostCorrespondence.coordSet`, `PaperLib.Computability.PostCorrespondence.diagExt`, `PaperLib.Computability.PostCorrespondence.HasDiagAugmentedSolution`), list and closure-diagonal characterizations, homomorphism invariance, and concrete witnesses.
4. Canonical free-monoid and free-group embeddings (`PaperLib.FreeMonoid.bitStringOfNat`, `PaperLib.FreeMonoid.fixedLengthBinaryCode`, `PaperLib.FreeMonoid.fixedLengthBinaryHom`, `PaperLib.FreeMonoid.finTwoToAlphaHom`, `PaperLib.FreeMonoid.finFourToFinTwoHom`, `PaperLib.FreeMonoid.toFreeGroupHom`).

**Main declarations**

- `PaperLib.FreeSemigroup.equivProdList`, `PaperLib.FreeSemigroup.instPrimcodable`, `PaperLib.FreeSemigroup.primrec_of`, `PaperLib.FreeSemigroup.primrec_head`, `PaperLib.FreeSemigroup.primrec_tail`, `PaperLib.FreeSemigroup.primrec_toList`, `PaperLib.FreeSemigroup.primrec₂_mul`, `PaperLib.FreeSemigroup.instIsComputableMul`, `PaperLib.FreeSemigroup.primrec_toFreeMonoid`, `PaperLib.FreeSemigroup.lift_eq_prod_toList_map`.
- `PaperLib.Finset.IsEncodeSorted`, `PaperLib.Finset.primrecPred_isEncodeSorted`, `PaperLib.Finset.toEncodeSortedList`, `PaperLib.Finset.equivEncodeSortedList`, `PaperLib.Finset.instPrimcodable`, `PaperLib.Finset.primrec_toEncodeSortedList`, `PaperLib.Finset.primrec_list_toFinset`, `PaperLib.Finset.computable_list_toFinset`, `PaperLib.Finset.primrec_card`, `PaperLib.Finset.primrecPred_mem`, `PaperLib.Finset.primrecPred_nonempty`, `PaperLib.Finset.primrec_image`, `PaperLib.Finset.computable_image`, `PaperLib.Finset.primrec₂_union`, `PaperLib.Finset.computable₂_union`, `PaperLib.Finset.primrec₂_insert`, `PaperLib.Finset.computable₂_insert`, `PaperLib.Finset.primrecPred_forall_mem`, `PaperLib.Finset.computablePred_forall_mem`, `PaperLib.Finset.primrecPred_exists_mem`, `PaperLib.Finset.computablePred_exists_mem`.
- `PaperLib.Matrix.instPrimcodable`, `PaperLib.Matrix.primrec_of`, `PaperLib.Matrix.primrec_entry`, `PaperLib.Matrix.primrec_of_entries`.
- `PaperLib.Subsemigroup.IsFreeOver`, `PaperLib.Subsemigroup.isFreeOver_iff_no_nontrivial_relation`, `PaperLib.Subsemigroup.liftToClosure`, `PaperLib.Subsemigroup.isFreeOver_iff_bijective_liftToClosure`, `PaperLib.Subsemigroup.isFreeOver_empty`, `PaperLib.Subsemigroup.isFreeOver_mono`, `PaperLib.Subsemigroup.isFreeOver_image_of_injective`, `PaperLib.Subsemigroup.isFreeOver_iff_of_mulEquiv_closure`, `PaperLib.Subsemigroup.IsFreeOver.nonempty_mulEquiv_closure`, `PaperLib.Subsemigroup.isFreeOver_of_mulEquiv_freeSemigroup_of_indecomposable`, `PaperLib.Subsemigroup.isFreeOver_freeMonoid_range_of`, `PaperLib.Subsemigroup.nonempty_mulEquiv_freeSemigroup_and_not_isFreeOver`.
- `PaperLib.Computability.PostCorrespondence.IsSolution`, `PaperLib.Computability.PostCorrespondence.HasSolution`, `PaperLib.Computability.PostCorrespondence.IsNontrivial`, `PaperLib.Computability.PostCorrespondence.IsSymmetric`, `PaperLib.Computability.PostCorrespondence.coordSet`, `PaperLib.Computability.PostCorrespondence.diagExt`, `PaperLib.Computability.PostCorrespondence.HasDiagAugmentedSolution`, `PaperLib.Computability.PostCorrespondence.hasSolution_iff_exists_list`, `PaperLib.Computability.PostCorrespondence.hasSolution_iff_closure_inter_diagonal`, `PaperLib.Computability.PostCorrespondence.hasSolution_of_subset`, `PaperLib.Computability.PostCorrespondence.HasSolution.hasDiagAugmentedSolution`, `PaperLib.Computability.PostCorrespondence.IsSymmetric.swap_solution`, `PaperLib.Computability.PostCorrespondence.hasSolution_image_map_iff`, `PaperLib.Computability.PostCorrespondence.hasDiagAugmentedSolution_image_map_iff`, `PaperLib.Computability.PostCorrespondence.isNontrivial_image_map_iff`, `PaperLib.Computability.PostCorrespondence.isSymmetric_image_map_iff`, `PaperLib.Computability.PostCorrespondence.exists_nontrivial_hasSolution_finTwo`, `PaperLib.Computability.PostCorrespondence.exists_nonempty_not_hasSolution_finTwo`.
- `PaperLib.FreeMonoid.primrec_lift`, `PaperLib.FreeMonoid.lift_injective_of_fixed_length`, `PaperLib.FreeMonoid.bitStringOfNat`, `PaperLib.FreeMonoid.primrec₂_bitStringOfNat`, `PaperLib.FreeMonoid.fixedLengthBinaryCode`, `PaperLib.FreeMonoid.fixedLengthBinaryHom`, `PaperLib.FreeMonoid.fixedLengthBinaryHom_injective`, `PaperLib.FreeMonoid.primrec_fixedLengthBinaryHom`, `PaperLib.FreeMonoid.finTwoToAlphaHom`, `PaperLib.FreeMonoid.finTwoToAlphaHom_injective`, `PaperLib.FreeMonoid.primrec_finTwoToAlphaHom`, `PaperLib.FreeMonoid.finFourToFinTwoCode`, `PaperLib.FreeMonoid.finFourToFinTwoHom`, `PaperLib.FreeMonoid.finFourToFinTwoHom_injective`, `PaperLib.FreeMonoid.primrec_finFourToFinTwoHom`, `PaperLib.FreeMonoid.toFreeGroupHom`, `PaperLib.FreeMonoid.toFreeGroupHom_injective`, `PaperLib.FreeMonoid.primrec_toFreeGroupHom`.

**Literature-linked results**

- *theorem, exact match* — Characterizations of subsemigroup freeness via absence of nontrivial relations and bijectivity of the free-semigroup lift. (2 declarations; Howie 1995)
- *theorem, close match* — List and subsemigroup-diagonal characterizations of PCP solvability, homomorphism invariance, and injectivity of binary coding and free-group embeddings. (5 declarations; Post 1946)

**Sources**: [Post 1946](https://doi.org/10.1090/s0002-9904-1946-08555-9), *A variant of a recursively unsolvable problem*; Hopcroft & Ullman 1979, *Introduction to Automata Theory, Languages, and Computation*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Holt, Rees & Röver 2017](https://doi.org/10.1017/9781316588246), *Groups, languages and automata*; [Carneiro 2019](https://doi.org/10.4230/lipics.itp.2019.12), *Formalizing Computability Theory via Partial Recursive Functions*


### Post Correspondence Problem and $\omega$-Post Correspondence Problem

`PaperLib.Computability.TuringMachine.PostCorrespondence.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TuringMachine/PostCorrespondence/Defs.lean) · 20 public theorems · 16 definitions · 666 lines

This module defines word tiles, finite instances of the Post Correspondence Problem (PCP) and infinite ($\omega$-)Post Correspondence Problem ($\omega$PCP) over an arbitrary alphabet $\Gamma$, primitive-codable encodings (`Primcodable`) for computable reductions, prefix-comparability characterizations of $\omega$-solutions, periodic embedding of finite PCP solutions into $\omega$-solutions, block-wise construction of $\omega$-solutions, and concrete non-vacuity and separation witnesses over $\mathrm{Fin}\,2$.

**Main declarations**

- `PaperLib.PostCorrespondence.Tile`, `PaperLib.PostCorrespondence.Instance`: word tiles $(v, w)$ of non-empty finite words over $\Gamma$ and finite instances $\mathcal{P} = [(v_1, w_1), \dots, (v_k, w_k)]$, with `DecidableEq` and `Primcodable` instances.
- `PaperLib.PostCorrespondence.wordSeqAt`, `PaperLib.PostCorrespondence.topWord`, `PaperLib.PostCorrespondence.botWord`: infinite concatenation $u_0 u_1 u_2 \dots : \mathbb{N} \to \Gamma$ of a sequence of non-empty words and the upper and lower $\omega$-words generated by a tile sequence $f : \mathbb{N} \to \mathrm{Tile}\,\Gamma$.
- `PaperLib.PostCorrespondence.Instance.HasFiniteSolution`, `PaperLib.PostCorrespondence.Instance.HasOmegaSolution`: solvability predicates for PCP and $\omega$PCP.
- `PaperLib.PostCorrespondence.topWord_eq_botWord_iff_prefix`: characterization of $\omega$-word equality via finite-prefix comparability at every stage $m \in \mathbb{N}$.
- `PaperLib.PostCorrespondence.Instance.HasFiniteSolution.hasOmegaSolution`: periodic repetition of any finite PCP solution yields an $\omega$PCP solution.
- `PaperLib.PostCorrespondence.Instance.HasOmegaSolution.of_blocks`: block-wise invariant criterion for constructing $\omega$PCP solutions from finite tile blocks.
- `PaperLib.PostCorrespondence.exists_hasOmegaSolution_not_hasFiniteSolution`, `PaperLib.PostCorrespondence.exists_not_hasOmegaSolution`: concrete separation between $\omega$PCP and finite PCP (via the Thue–Morse substitution) and negative non-vacuity witness over $\mathrm{Fin}\,2$.

**Literature-linked results**

- *theorem, close match* — Prefix-comparability characterization of omega-word equality, periodic embedding of finite PCP solutions into omega-solutions, blockwise omega-solution construction, and separation of omega-PCP from finite PCP. (4 declarations; Halava, Harju & Karhumäki 2003)

**Sources**: [Post 1946](https://doi.org/10.1090/s0002-9904-1946-08555-9), *A variant of a recursively unsolvable problem*; [Halava, Harju & Karhumäki 2003](https://doi.org/10.1016/s0166-218x(03)00330-5), *Decidability of the binary infinite Post Correspondence Problem*; [Finkel 2012](https://doi.org/10.1142/s0129054112400606), *THREE APPLICATIONS TO RATIONAL RELATIONS OF THE HIGH UNDECIDABILITY OF THE INFINITE POST CORRESPONDENCE PROBLEM IN A REGULAR ω-LANGUAGE*; Hopcroft & Ullman 1979, *Introduction to Automata Theory, Languages, and Computation*


### Floyd's Reduction and Unary Sharpness for the Post Correspondence Problem

`PaperLib.Computability.TuringMachine.PostCorrespondence.FloydReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TuringMachine/PostCorrespondence/FloydReduction.lean) · 53 public theorems · 14 definitions · 1,378 lines

Direct reduction from the word problem of a finite symmetric semigroup presentation $\langle B \mid R \rangle$ to a bounded nontrivial instance of the Post Correspondence Problem following Floyd (1966), together with effective complexity classifications of PCP predicates and primitive-recursive decidability over alphabets of cardinality at most $1$:

1. Effective complexity of PCP predicates on `Finset (FreeMonoid A × FreeMonoid A)`: `primrecPred_isNontrivial`, `primrecPred_isSymmetric`, `rePred_hasSolution`, and `rePred_hasDiagAugmentedSolution`.
2. Floyd's alphabet `FloydSym B` ($\{\llcorner, \lrcorner, \circ, \overline{\circ}\} \sqcup B \sqcup \overline{B}$), word homomorphisms `floydUnbarHom`, `floydBarHom`, `floydUnbarProj`, and the bounded nontrivial PCP instance `floydPCP R x y`.
3. Floyd's reduction theorem: nontriviality, uniform cardinality bound `2 * Fintype.card B + 2 * R.card + 4`, injectivity and primitive recursiveness of `(x, y) ↦ floydPCP R x y`, the five-case sweep-cut soundness proof against diagonal-augmented solutions, and equivalence of semigroup word congruence, PCP solvability, and diagonal-augmented PCP solvability for symmetric `R` (with sharpness when `R` is asymmetric).
4. Sharpness in alphabet size: explicit characterizations and primitive-recursive decidability of `HasSolution` whenever `Fintype.card A ≤ 1`.

**Main declarations**

- `PaperLib.Computability.PostCorrespondence.hasDiagAugmentedSolution_iff_exists_list`, `PaperLib.Computability.PostCorrespondence.primrecPred_isNontrivial`, `PaperLib.Computability.PostCorrespondence.primrecPred_isSymmetric`, `PaperLib.Computability.PostCorrespondence.rePred_hasSolution`, `PaperLib.Computability.PostCorrespondence.rePred_hasDiagAugmentedSolution`.
- `PaperLib.Computability.PostCorrespondence.FloydSym`, `PaperLib.Computability.PostCorrespondence.floydSymEquiv`, `PaperLib.Computability.PostCorrespondence.instFintypeFloydSym`, `PaperLib.Computability.PostCorrespondence.instPrimcodableFloydSym`, `PaperLib.Computability.PostCorrespondence.instDecidableEqFreeMonoidFloydSym`, `PaperLib.Computability.PostCorrespondence.card_floydSym`, `PaperLib.Computability.PostCorrespondence.floydUnbarHom`, `PaperLib.Computability.PostCorrespondence.floydBarHom`, `PaperLib.Computability.PostCorrespondence.floydUnbarProj`, `PaperLib.Computability.PostCorrespondence.floydPCP`, `PaperLib.Computability.PostCorrespondence.mem_floydPCP_iff`.
- `PaperLib.Computability.PostCorrespondence.nonempty_floydPCP`, `PaperLib.Computability.PostCorrespondence.isNontrivial_floydPCP`, `PaperLib.Computability.PostCorrespondence.card_floydPCP_le`, `PaperLib.Computability.PostCorrespondence.floydPCP_injective`, `PaperLib.Computability.PostCorrespondence.primrec_floydPCP`, `PaperLib.Computability.PostCorrespondence.con_of_hasDiagAugmentedSolution_floydPCP`, `PaperLib.Computability.PostCorrespondence.hasSolution_floydPCP_of_con`, `PaperLib.Computability.PostCorrespondence.tfae_floydPCP`, `PaperLib.Computability.PostCorrespondence.con_iff_hasSolution_floydPCP`, `PaperLib.Computability.PostCorrespondence.con_iff_hasDiagAugmentedSolution_floydPCP`, `PaperLib.Computability.PostCorrespondence.hasSolution_floydPCP_iff_hasDiagAugmentedSolution`, `PaperLib.Computability.PostCorrespondence.con_and_not_hasSolution_floydPCP_asymmetric`.
- `PaperLib.Computability.PostCorrespondence.hasSolution_iff_of_subsingleton`, `PaperLib.Computability.PostCorrespondence.hasSolution_iff_nonempty_of_isEmpty`, `PaperLib.Computability.PostCorrespondence.hasSolution_iff_of_card_eq_one`, `PaperLib.Computability.PostCorrespondence.hasSolution_iff_of_card_le_one`, `PaperLib.Computability.PostCorrespondence.primrecPred_hasSolution_of_card_le_one`, `PaperLib.Computability.PostCorrespondence.computablePred_hasSolution_of_card_le_one`.

**Literature-linked results**

- *theorem, close match* — Computable enumerability of PCP and soundness, cardinality bound, primitive recursiveness, and exact equivalence of Floyd reduction from symmetric semigroup word congruence to PCP. (9 declarations; Hopcroft & Ullman 1979)
- *theorem, exact match* — Explicit characterization and primitive-recursive decidability of the Post Correspondence Problem over alphabets of cardinality at most 1. (3 declarations; Post 1946)

**Sources**: [Post 1946](https://doi.org/10.1090/s0002-9904-1946-08555-9), *A variant of a recursively unsolvable problem*; Hopcroft & Ullman 1979, *Introduction to Automata Theory, Languages, and Computation*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Holt, Rees & Röver 2017](https://doi.org/10.1017/9781316588246), *Groups, languages and automata*; [Myasnikov, Nikolaev & Ushakov 2014](https://doi.org/10.1515/jgth-2014-0022), *The Post correspondence problem in groups*


### Reduction from Finitary `TM0` Non-Halting to $\omega$PCP

`PaperLib.Computability.TuringMachine.PostCorrespondence.TM0Reduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TuringMachine/PostCorrespondence/TM0Reduction.lean) · 4 public theorems · 18 definitions · 1,286 lines

This module constructs an explicit, computable reduction `PaperLib.PostCorrespondence.tm0ToOmegaPCP` from the halting problem for deterministic single-tape Turing machines (`Turing.TM0.Machine`) over finite alphabets $\Gamma$ and finite state spaces $\Lambda$ to the $\omega$-Post Correspondence Problem (`PaperLib.PostCorrespondence.Instance.HasOmegaSolution`), proving that the constructed instance admits an $\omega$-solution if and only if the Turing machine diverges on the given input.

**Main declarations**

- `PaperLib.PostCorrespondence.TM0PCPSym`: finite encoding alphabet with initialization marker, parity-tagged left/right tape boundary markers, tape cell symbols, and head-state symbols, equipped with `DecidableEq`, `Nontrivial`, `Fintype`, and `Primcodable` instances.
- `PaperLib.PostCorrespondence.tm0ToOmegaPCP`: construction of the $\omega$PCP instance $\mathcal{P}(M, w)$ simulating a finitary `Turing.TM0.Machine` $M$ on input $w$.
- `PaperLib.PostCorrespondence.not_tm0_eval_dom_iff_exists_run`: characterization of `Turing.TM0.eval` non-halting via infinite step-by-step execution traces.
- `PaperLib.PostCorrespondence.hasOmegaSolution_tm0ToOmegaPCP_iff`: exact equivalence `(tm0ToOmegaPCP M input).HasOmegaSolution ↔ ¬ (Turing.TM0.eval M input).Dom`.

**Literature-linked results**

- *theorem, exact match* — Characterization of TM0 non-halting via infinite execution traces and exact equivalence between omega-PCP solvability and TM0 divergence. (2 declarations; Finkel 2012)

**Sources**: [Finkel 2012](https://doi.org/10.1142/s0129054112400606), *THREE APPLICATIONS TO RATIONAL RELATIONS OF THE HIGH UNDECIDABILITY OF THE INFINITE POST CORRESPONDENCE PROBLEM IN A REGULAR ω-LANGUAGE*; [Halava, Harju & Karhumäki 2003](https://doi.org/10.1016/s0166-218x(03)00330-5), *Decidability of the binary infinite Post Correspondence Problem*; Hopcroft & Ullman 1979, *Introduction to Automata Theory, Languages, and Computation*; [Carneiro 2019](https://doi.org/10.4230/lipics.itp.2019.12), *Formalizing Computability Theory via Partial Recursive Functions*


### Binary Alphabet Encoding and Undecidability of $\omega$PCP

`PaperLib.Computability.TuringMachine.PostCorrespondence.Undecidability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TuringMachine/PostCorrespondence/Undecidability.lean) · 25 public theorems · 26 definitions · 1,118 lines

This module establishes the undecidability and non-computable-enumerability of the $\omega$-Post Correspondence Problem ($\omega$PCP) over the binary alphabet $\mathrm{Fin}\,2$. It constructs a primitive recursive alphabet-reduction encoding `PaperLib.PostCorrespondence.encodeInstanceBinary` from arbitrary decidable alphabets $\Gamma$ into $\mathrm{Fin}\,2$, proves finitary subtype restriction `PaperLib.PostCorrespondence.restrictTM0` for supported `Turing.TM0.Machine`s, compiles a universal partial recursive program evaluator into a fixed finitary `TM0` machine, and obtains a computable many-one reduction `PaperLib.PostCorrespondence.codeToOmegaPCP` from the halting problem for `Nat.Partrec.Code` to the complement of $\omega$PCP solvability over $\mathrm{Fin}\,2$.

**Main declarations**

- `PaperLib.PostCorrespondence.encodeSymBinary`, `PaperLib.PostCorrespondence.instanceAlphabet`, `PaperLib.PostCorrespondence.encodeWordBinary`, `PaperLib.PostCorrespondence.encodeTileBinary`, `PaperLib.PostCorrespondence.encodeInstanceBinary`: primitive recursive binary alphabet encoding $s \mapsto 0\,1^{\mathrm{idx}(s)+1}$ mapping $\omega$PCP instances over any decidable alphabet $\Gamma$ to $\omega$PCP instances over $\mathrm{Fin}\,2$.
- `PaperLib.PostCorrespondence.hasOmegaSolution_encodeInstanceBinary_iff`: exact solvability preservation `(encodeInstanceBinary P).HasOmegaSolution ↔ P.HasOmegaSolution`.
- `PaperLib.PostCorrespondence.primrec_encodeInstanceBinary`: primitive recursiveness of `encodeInstanceBinary` for any `[Primcodable Γ] [DecidableEq Γ]`.
- `PaperLib.PostCorrespondence.restrictTM0`, `PaperLib.PostCorrespondence.tm0_eval_restrictTM0_dom`: restriction of a supported `Turing.TM0.Machine` to its finite state support subtype `↥S`, preserving termination domains.
- `PaperLib.PostCorrespondence.codeToOmegaPCP`, `PaperLib.PostCorrespondence.computable_codeToOmegaPCP`, `PaperLib.PostCorrespondence.hasOmegaSolution_codeToOmegaPCP_iff`: computable reduction from `Nat.Partrec.Code × ℕ` to binary $\omega$PCP instances such that `(codeToOmegaPCP q)` admits an $\omega$-solution if and only if `q.1` diverges on `q.2`.
- `PaperLib.PostCorrespondence.manyOneReducible_pairedHaltingSet_not_hasOmegaSolution`, `PaperLib.PostCorrespondence.manyOneReducible_haltingSet_not_hasOmegaSolution`, `PaperLib.PostCorrespondence.manyOneReducible_compl_pairedHaltingSet_hasOmegaSolution`, `PaperLib.PostCorrespondence.manyOneReducible_compl_haltingSet_hasOmegaSolution`, `PaperLib.PostCorrespondence.not_computablePred_hasOmegaSolution`, `PaperLib.PostCorrespondence.not_rePred_hasOmegaSolution`: many-one reducibility of the halting problem to $\omega$PCP non-solvability (and of the co-c.e. non-halting problem to $\omega$PCP solvability) over $\mathrm{Fin}\,2$, showing that binary $\omega$PCP is neither computable (`ComputablePred`) nor computably enumerable (`REPred`).

**Literature-linked results**

- *theorem, exact match* — Primitive recursiveness and exact solvability preservation of the binary alphabet reduction for omega-PCP. (2 declarations; Hopcroft & Ullman 1979)
- *theorem, exact match* — Computable many-one reduction from the complement of the halting problem to binary omega-PCP, establishing undecidability and non-computable-enumerability of omega-PCP over Fin 2. (8 declarations; Finkel 2012)

**Sources**: [Finkel 2012](https://doi.org/10.1142/s0129054112400606), *THREE APPLICATIONS TO RATIONAL RELATIONS OF THE HIGH UNDECIDABILITY OF THE INFINITE POST CORRESPONDENCE PROBLEM IN A REGULAR ω-LANGUAGE*; [Halava, Harju & Karhumäki 2003](https://doi.org/10.1016/s0166-218x(03)00330-5), *Decidability of the binary infinite Post Correspondence Problem*; [Post 1946](https://doi.org/10.1090/s0002-9904-1946-08555-9), *A variant of a recursively unsolvable problem*; Hopcroft & Ullman 1979, *Introduction to Automata Theory, Languages, and Computation*; [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; [Carneiro 2019](https://doi.org/10.4230/lipics.itp.2019.12), *Formalizing Computability Theory via Partial Recursive Functions*


### Probabilistic Computability and the de Leeuw–Moore–Shannon–Shapiro Theorems

`PaperLib.Computability.TuringMachine.ProbabilisticComputability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TuringMachine/ProbabilisticComputability.lean) · 47 public theorems · 18 definitions · 1,155 lines

Flags: 1 formalization caveat

This module formalizes probabilistic Turing computability in the model of de Leeuw, Moore, Shannon, and Shapiro (1956), using single-oracle partial recursive programs (`TauCeti.Oracle.Single.Code`) equipped with an independent Bernoulli coin-tossing tape (`MeasureTheory.cantorBernoulliMeasure`) accessed via `Computability.boolTapeOracle`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- **Coin-toss tape oracle and finite-stage cylinders**: `boolTapeOracle`, `boolListAnswers`, `probMachineEvent`, `probMachineStageEvent`, `probMachineAcceptWords`, cylinder decomposition, measurability, stage monotonicity, and mutual disjointness across distinct outputs.
- **Bernoulli output probabilities and rational stage approximation**: `probMachineOutputProb`, `probMachineStageProb`, monotone limit `probMachineOutputProb_eq_iSup`, uniqueness above `1 / 2`, `wordBernoulliWeightRat`, `probMachineStageProbRat`, and explicit stage error bounds.
- **Computable-bias equivalence (Theorems 1–2)**: recursive enumerability of `{(n, m) | r < P(n ↦ m)}` for computable bias `p ≤ 1` and computable threshold `r`, partial and total computability above `1 / 2`, and equivalence with `Nat.Partrec` and `Computable`.
- **Non-computable bias separation (Theorem 3)**: a single fixed machine encoding arbitrary binary sequences `φ : ℕ → Bool` into a Bernoulli bias `p ≤ 1` with success probability `≥ 2 / 3`, computing non-computable sets when the bias is non-computable.

**Main definitions**

- `Computability.boolTapeOracle`: coin-tossing tape oracle `ℕ → ℕ` induced by `ω : ℕ → Bool`.
- `Computability.boolListAnswers`: finite prefix answer function induced by `w : List Bool`.
- `Computability.probMachineEvent`, `Computability.probMachineStageEvent`: full and stage-`s` halting events of a probabilistic machine on input `n` with output `m`.
- `Computability.probMachineAcceptWords`: duplicate-free list of length-`s` accepting prefix words.
- `Computability.probMachineOutputProb`, `Computability.probMachineStageProb`: exact full and stage-`s` Bernoulli output probabilities under `MeasureTheory.cantorBernoulliMeasure p`.
- `Computability.wordBernoulliWeightRat`, `Computability.probMachineStageProbRat`: rational Bernoulli word weights and stage-`s` output probabilities.

**Main results**

- `Computability.probMachineStageEvent_eq_biUnion_wordCylinder`, `Computability.measurableSet_probMachineEvent`, `Computability.disjoint_probMachineEvent`: cylinder decomposition, Borel measurability, and pairwise disjointness of output events.
- `Computability.probMachineOutputProb_eq_iSup`, `Computability.eq_of_half_lt_probMachineOutputProb`, `Computability.computable_probMachineStageProbRat`, `Computability.abs_probMachineStageProb_sub_rat_le`: monotone stage limit, uniqueness above `1 / 2`, computability of rational stage probabilities, and explicit stage approximation error.
- `Computability.rePred_probMachineOutputProb_gt_of_isComputablePoint`, `Computability.rePred_probMachineOutputProb_gt`: recursive enumerability above computable thresholds for computable bias `p ≤ 1`.
- `Computability.partrec_of_probMachine_gt_half`, `Computability.computable_of_probMachine_gt_half`, `Computability.partrec_iff_exists_probMachine`, `Computability.computable_iff_exists_probMachine`: equivalence between computable-bias probabilistic machines (threshold `> 1 / 2`) and partial recursive / computable functions.
- `Computability.exists_probMachine_encoding_boolSeq`, `Computability.exists_incomputable_of_probMachine_noncomputable_bias`: universal bias-encoding machine and separation for non-computable biases.

**Sources**: [Shannon & McCarthy 1956](https://doi.org/10.1515/9781400882618), *Automata Studies. (AM-34)*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of modern probability*; [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*


### Primitive Register Programs, Tape Lifting, and Fenced Binary Codings

`PaperLib.Computability.TuringMachine.TimeSpaceSavitchImmerman.BinaryTapePrimitives` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TuringMachine/TimeSpaceSavitchImmerman/BinaryTapePrimitives.lean) · 42 public theorems · 16 definitions · 1,124 lines

Foundational building blocks over `RegProg` and `SimSym` (`bit b | sep`) under standard Lean axioms: simulation register `SimReg`, cross-tape frame predicates `OnlyModifies`/`OnlyModifies₂`, fresh-tape lifting `RegProg.liftFresh`, open/fenced binary tape codings, ripple-carry addition, and verified clear/scan primitives.

**Main definitions**

- `PaperLib.Computability.SchaeferHolantKernel.SimReg`, `PaperLib.Computability.SchaeferHolantKernel.OnlyModifies`, `PaperLib.Computability.SchaeferHolantKernel.OnlyModifies₂`: simulation register and frame predicates.
- `PaperLib.Computability.SchaeferHolantKernel.RegProg.actOne`, `PaperLib.Computability.SchaeferHolantKernel.RegProg.liftFresh`: single-tape updates and fresh upper-tape lifting.
- `PaperLib.Computability.SchaeferHolantKernel.HasBinAt`, `PaperLib.Computability.SchaeferHolantKernel.HasFencedBinAt`, `PaperLib.Computability.SchaeferHolantKernel.initSepBin`, `PaperLib.Computability.SchaeferHolantKernel.walkBackSep`, `PaperLib.Computability.SchaeferHolantKernel.clearBin`: binary tape encodings and primitives.

**Main results**

- `PaperLib.Computability.SchaeferHolantKernel.RegProg.Exec.actOne`, `PaperLib.Computability.SchaeferHolantKernel.RegProg.Exec.liftFresh`: soundness of single-tape actions and fresh-tape lifting.
- `PaperLib.Computability.SchaeferHolantKernel.bitsVal_addBitsAux`, `PaperLib.Computability.SchaeferHolantKernel.bitsVal_incFencedBits`: ripple-carry addition and fenced increment arithmetic.
- `PaperLib.Computability.SchaeferHolantKernel.exec_initSepBin`, `PaperLib.Computability.SchaeferHolantKernel.exec_walkBackSep`, `PaperLib.Computability.SchaeferHolantKernel.exec_clearBin`: step-bounded tape primitives.

**Sources**: [Hartmanis & Stearns 1965](https://doi.org/10.1090/s0002-9947-1965-0170805-7), *On the Computational Complexity of Algorithms*; [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*


### Verified Binary Counter, Zero-Test, and Copy Subroutines in `RegProg`

`PaperLib.Computability.TuringMachine.TimeSpaceSavitchImmerman.BinaryTapeSubroutines` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TuringMachine/TimeSpaceSavitchImmerman/BinaryTapeSubroutines.lean) · 10 public theorems · 7 definitions · 938 lines

Formalization under standard Lean axioms of high-level `RegProg` subroutines built on `BinaryTapePrimitives`: unbounded binary increment (`incBin`), decrement-or-zero (`decOrZeroBin`), bounded fenced increment (`incFencedBin`), zero-testing (`isZeroBin`), and two-tape copying (`copyBin`) with exact amortized step bounds and frame preservation.

**Main definitions**

- `PaperLib.Computability.SchaeferHolantKernel.incBin`, `PaperLib.Computability.SchaeferHolantKernel.decOrZeroBin`, `PaperLib.Computability.SchaeferHolantKernel.incFencedBin`: binary counter programs.
- `PaperLib.Computability.SchaeferHolantKernel.isZeroBin`, `PaperLib.Computability.SchaeferHolantKernel.copyBin`: binary zero-test and two-tape copy programs.

**Main results**

- `PaperLib.Computability.SchaeferHolantKernel.exec_incBin`, `PaperLib.Computability.SchaeferHolantKernel.exec_decOrZeroBin`: amortized `4 * onesCount`/ `4 * zerosCount` counter step bounds.
- `PaperLib.Computability.SchaeferHolantKernel.exec_incFencedBin`, `PaperLib.Computability.SchaeferHolantKernel.exec_isZeroBin`, `PaperLib.Computability.SchaeferHolantKernel.exec_copyBin`: fenced increment, zero-test, and copy execution theorems.

**Sources**: [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*


### Binary Tape Codings and Register-Equipped Structured Programs (`RegProg`)

`PaperLib.Computability.TuringMachine.TimeSpaceSavitchImmerman.ClockedDiagonalSim` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TuringMachine/TimeSpaceSavitchImmerman/ClockedDiagonalSim.lean) · 61 public theorems · 21 definitions · 753 lines

Formalization under standard Lean axioms of LSB-first binary tape codings (`SimSym`, `bitsVal`, `natToBits`, `incBits`, `decBits`, `encodeBits`) with amortized carry/borrow telescoping bounds, and the register-equipped structured program calculus (`RegProg`) with big-step `Exec` semantics and potential-bounded while-loop termination (`RegProg.Exec.while_potential`).

**Main definitions**

- `PaperLib.Computability.SchaeferHolantKernel.SimSym`: three-symbol simulation alphabet (`bit b` and `sep`).
- `PaperLib.Computability.SchaeferHolantKernel.bitsVal`, `PaperLib.Computability.SchaeferHolantKernel.natToBits`, `PaperLib.Computability.SchaeferHolantKernel.encodeBits`: LSB-first binary codings and counts.
- `PaperLib.Computability.SchaeferHolantKernel.RegProg`, `PaperLib.Computability.SchaeferHolantKernel.RegProg.Exec`: register-equipped structured programs and verified space/time operational semantics.

**Main results**

- `PaperLib.Computability.SchaeferHolantKernel.onesCount_incBits_add_trailingOnes`, `PaperLib.Computability.SchaeferHolantKernel.zerosCount_decBits_add_trailingZeros`: exact carry/borrow telescoping identities.
- `PaperLib.Computability.SchaeferHolantKernel.RegProg.Exec.while_potential`: potential-bounded while-loop termination.
- `PaperLib.Computability.SchaeferHolantKernel.RegProg.Exec.acceptsInSpace`, `PaperLib.Computability.SchaeferHolantKernel.RegProg.Exec.acceptsInTime`: soundness for compiled register programs.

**Sources**: [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*


### Space-Constructible Setup Subroutine for Configuration-Word Simulations

`PaperLib.Computability.TuringMachine.TimeSpaceSavitchImmerman.ConfigSpaceSetup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TuringMachine/TimeSpaceSavitchImmerman/ConfigSpaceSetup.lean) · 3 public theorems · 9 definitions · 670 lines

Formalization under standard Lean axioms of the setup phase `setupSpaceAndLen` for space-bounded configuration-graph simulations (Savitch's theorem and Immerman–Szelepcsényi): given a deterministic space-constructible machine `M_S : MultiTapeTM kS Bool SimSym` computing `natToBits (S input.length)` on tape `0` within space `C_S * S input.length`, runs `M_S` while tracking `inPos`, rewinds `inPos` to `0`, computes `natToBits input.length` on tape `kS`, rewinds `inPos` to `0` again, and erases the scratch tracking tape back to blank within space `(C_S + 8) * S input.length + 4`.

**Main definitions**

- `PaperLib.Computability.SchaeferHolantKernel.liftCfgReg`: embeds a `CfgReg M` program into product register `CfgReg M × Q`.
- `PaperLib.Computability.SchaeferHolantKernel.setupSpaceAndLen`: verified setup program producing `natToBits (S input.length)` on `sT = 0`, `natToBits input.length` on `nT = kS`, `inPos = 0`, and blank workspace on all tapes `j ≥ kS + 1`.

**Main results**

- `PaperLib.Computability.SchaeferHolantKernel.exec_liftCfgReg`: execution lifting into product registers `CfgReg M × Q`.
- `PaperLib.Computability.SchaeferHolantKernel.exec_setupSpaceAndLen`: exact execution soundness and space bound `(C_S + 8) * S input.length + 4` of `setupSpaceAndLen`.

**Sources**: [Immerman 1988](https://doi.org/10.1137/0217058), *Nondeterministic Space is Closed under Complementation*; [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; [Savitch 1970](https://doi.org/10.1016/s0022-0000(70)80006-x), *Relationships between nondeterministic and deterministic tape complexities*


### Lockstep Prefix Invariants for Configuration-Word Acceptance and Step Verification

`PaperLib.Computability.TuringMachine.TimeSpaceSavitchImmerman.ConfigStepAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TuringMachine/TimeSpaceSavitchImmerman/ConfigStepAlgebra.lean) · 25 public theorems · 15 definitions · 926 lines

Formalization under standard Lean axioms of the pure prefix-scan state machines and algebraic characterizations linking single-pass finite-register scans of length-`(2 * s + 1)` configuration words to `IsAcceptCfgIdx` and `(wordDigraph M input s).Adj`.

**Main definitions**

- `PaperLib.Computability.SchaeferHolantKernel.bitGtStep`, `PaperLib.Computability.SchaeferHolantKernel.bitGtPrefix`: LSB-first unsigned bit-list strict-greater scan state.
- `PaperLib.Computability.SchaeferHolantKernel.satInc3`, `PaperLib.Computability.SchaeferHolantKernel.headCountPrefix`, `PaperLib.Computability.SchaeferHolantKernel.headQPrefix`: saturated work-head counter and latched head state.
- `PaperLib.Computability.SchaeferHolantKernel.headRelStep`, `PaperLib.Computability.SchaeferHolantKernel.headRelPrefix`, `PaperLib.Computability.SchaeferHolantKernel.workAgreePrefix`, `PaperLib.Computability.SchaeferHolantKernel.wAtHead1Prefix`, `PaperLib.Computability.SchaeferHolantKernel.wAtHead2Prefix`, `PaperLib.Computability.SchaeferHolantKernel.inEqPrefix`, `PaperLib.Computability.SchaeferHolantKernel.inZeroPrefix`, `PaperLib.Computability.SchaeferHolantKernel.inSuccState`: single-pass lockstep scan state for verifying Turing-machine transition edges.

**Main results**

- `PaperLib.Computability.SchaeferHolantKernel.isAcceptCfgIdx_iff_prefix`: characterizes `IsAcceptCfgIdx M input s (cfgWordToFin M w hw)` by the prefix-scan outputs.
- `PaperLib.Computability.SchaeferHolantKernel.adj_wordDigraph_iff_prefix`: characterizes `(wordDigraph M input s).Adj (cfgWordToFin M w₁ hw₁) (cfgWordToFin M w₂ hw₂)` by the lockstep prefix-scan outputs.

**Sources**: [Immerman 1988](https://doi.org/10.1137/0217058), *Nondeterministic Space is Closed under Complementation*; [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; [Savitch 1970](https://doi.org/10.1016/s0022-0000(70)80006-x), *Relationships between nondeterministic and deterministic tape complexities*


### Configuration Step Verifier and Acceptance Checker (`isAcceptCfgWord`, `checkEqOrStepCfgWord`)

`PaperLib.Computability.TuringMachine.TimeSpaceSavitchImmerman.ConfigStepVerifier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TuringMachine/TimeSpaceSavitchImmerman/ConfigStepVerifier.lean) · 4 public theorems · 10 definitions · 1,309 lines

Formalization under standard Lean axioms of the verified `RegProg` subroutines over `CfgSym M := SimSym ⊕ CfgCell M` checking acceptance and one-step transitions on fenced configuration words:

1. `isAcceptCfgWord`: single-pass acceptance check verifying `IsAcceptCfgIdx M input s` directly from a fenced configuration word and the binary input-length tape `nT`.
2. `checkEqOrStepCfgWord`: verifies `w₁ = w₂ ∨ (wordDigraph M input s).Adj u₁ u₂` using one scratch binary tape `tmpT` to move the read-only input head to `inPos₁`, latch `input[inPos₁]?`, restore `inPos = 0`, and check all work-tape, head-displacement, and input-head carry invariants in a single lockstep pass over `t₁` and `t₂`.

**Main definitions**

- `PaperLib.Computability.SchaeferHolantKernel.isAcceptCfgWord`: single-pass acceptance checker.
- `PaperLib.Computability.SchaeferHolantKernel.checkEqOrStepCfgWord`: equality-or-step verifier.

**Main results**

- `PaperLib.Computability.SchaeferHolantKernel.exec_isAcceptCfgWord`: exact execution soundness and workspace bound of `isAcceptCfgWord`.
- `PaperLib.Computability.SchaeferHolantKernel.exec_checkEqOrStepCfgWord`: exact execution soundness and workspace bound of `checkEqOrStepCfgWord`.

**Sources**: [Immerman 1988](https://doi.org/10.1137/0217058), *Nondeterministic Space is Closed under Complementation*; [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; [Savitch 1970](https://doi.org/10.1016/s0022-0000(70)80006-x), *Relationships between nondeterministic and deterministic tape complexities*


### Fixed-Length Configuration Tape Encoding and `SimSym` Lifting

`PaperLib.Computability.TuringMachine.TimeSpaceSavitchImmerman.ConfigTapeEncoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TuringMachine/TimeSpaceSavitchImmerman/ConfigTapeEncoding.lean) · 54 public theorems · 30 definitions · 1,365 lines

Formalization under standard Lean axioms of fixed-length tape encodings for space-bounded offline Turing machines `SpaceTM Bool`, the induced configuration word digraph `wordDigraph`, and generic lifting of `SimSym` register programs into `CfgSym M := SimSym ⊕ CfgCell M`.

**Main definitions**

- `PaperLib.Computability.SchaeferHolantKernel.CfgCell`, `PaperLib.Computability.SchaeferHolantKernel.cfgBase`, `PaperLib.Computability.SchaeferHolantKernel.cfgWordEquiv`: cell alphabet and little-endian base-`B` bijection between length-`L` configuration words and `Fin ((cfgBase M) ^ L)`.
- `PaperLib.Computability.SchaeferHolantKernel.cfgEncode`, `PaperLib.Computability.SchaeferHolantKernel.IsValidCfgWord`, `PaperLib.Computability.SchaeferHolantKernel.cfgDecode`, `PaperLib.Computability.SchaeferHolantKernel.wordDigraph`: bijection with `M.SpaceCfg input s` and induced configuration transition digraph on `Fin ((cfgBase M) ^ (2 * s + 1))`.
- `PaperLib.Computability.SchaeferHolantKernel.CfgSym`, `PaperLib.Computability.SchaeferHolantKernel.CfgReg`, `PaperLib.Computability.SchaeferHolantKernel.HasSimBinAt`, `PaperLib.Computability.SchaeferHolantKernel.HasCfgWordAt`, `PaperLib.Computability.SchaeferHolantKernel.liftSimProg`: tape alphabet, finite control register, tape invariants, and generic `SimSym` program lifting.

**Main results**

- `PaperLib.Computability.SchaeferHolantKernel.acceptsInSpace_iff_wordDigraph_reaches`: space-bounded acceptance is equivalent to reachability in `wordDigraph`.
- `PaperLib.Computability.SchaeferHolantKernel.card_wordDigraph_le_two_pow`: exponential configuration-count bound `(cfgBase M) ^ (2 * s + 1) ≤ 2 ^ (cfgDepthConst M * s)`.
- `PaperLib.Computability.SchaeferHolantKernel.exec_liftSimProg`, `PaperLib.Computability.SchaeferHolantKernel.exec_lift_initSepBin`, `PaperLib.Computability.SchaeferHolantKernel.exec_lift_copyBin`, `PaperLib.Computability.SchaeferHolantKernel.exec_lift_clearBin`, `PaperLib.Computability.SchaeferHolantKernel.exec_lift_decOrZeroBin`, `PaperLib.Computability.SchaeferHolantKernel.exec_lift_incBin`: generic and primitive lifted execution theorems.

**Sources**: [Immerman 1988](https://doi.org/10.1137/0217058), *Nondeterministic Space is Closed under Complementation*; [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; [Savitch 1970](https://doi.org/10.1016/s0022-0000(70)80006-x), *Relationships between nondeterministic and deterministic tape complexities*


### Configuration-Word Subroutines: Initialization, Copy, Equality, and Base-`B` Increment

`PaperLib.Computability.TuringMachine.TimeSpaceSavitchImmerman.ConfigWordSubroutines` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TuringMachine/TimeSpaceSavitchImmerman/ConfigWordSubroutines.lean) · 11 public theorems · 10 definitions · 1,327 lines

Formalization under standard Lean axioms of the core fenced configuration-word `RegProg` subroutines over `CfgSym M := SimSym ⊕ CfgCell M`: left-sentinel walking (`walkBackCfgSep`), binary countdown loops (`countDownCfgLoop`, `repeatCfgS`), initialization of the all-zero and initial space-`s` configuration words (`initZeroCfgWord`, `initStartCfgWord`), copying (`copyCfgWord`), equality checking (`eqCfgWord`), and little-endian base-`cfgBase M` increment (`incCfgWord`).

**Main definitions**

- `PaperLib.Computability.SchaeferHolantKernel.walkBackCfgSep`, `PaperLib.Computability.SchaeferHolantKernel.countDownCfgLoop`, `PaperLib.Computability.SchaeferHolantKernel.repeatCfgS`: configuration-tape loop combinators.
- `PaperLib.Computability.SchaeferHolantKernel.initZeroCfgWord`, `PaperLib.Computability.SchaeferHolantKernel.initStartCfgWord`, `PaperLib.Computability.SchaeferHolantKernel.copyCfgWord`, `PaperLib.Computability.SchaeferHolantKernel.eqCfgWord`, `PaperLib.Computability.SchaeferHolantKernel.incCfgWord`: verified configuration-word programs.

**Main results**

- `PaperLib.Computability.SchaeferHolantKernel.exec_initZeroCfgWord`, `PaperLib.Computability.SchaeferHolantKernel.exec_initStartCfgWord`, `PaperLib.Computability.SchaeferHolantKernel.exec_copyCfgWord`, `PaperLib.Computability.SchaeferHolantKernel.exec_eqCfgWord`, `PaperLib.Computability.SchaeferHolantKernel.exec_incCfgWord`: exact execution soundness and workspace bounds for all configuration-word subroutines.

**Sources**: [Immerman 1988](https://doi.org/10.1137/0217058), *Nondeterministic Space is Closed under Complementation*; [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; [Savitch 1970](https://doi.org/10.1016/s0022-0000(70)80006-x), *Relationships between nondeterministic and deterministic tape complexities*


### Amortized `RegProg` Loop Combinators and Constructible Time/Space Bounds

`PaperLib.Computability.TuringMachine.TimeSpaceSavitchImmerman.ConstructibleBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TuringMachine/TimeSpaceSavitchImmerman/ConstructibleBounds.lean) · 15 public theorems · 6 definitions · 1,164 lines

Formalization under standard Lean axioms of verified `RegProg` loop combinators (`seqN`, `scanInputToCount`, `countDownLoop`), space- and time-constructibility predicates (`IsSpaceConstructible`, `IsTimeConstructible`), and concrete constructibility witnesses for `n + 2`, `(n + 2)^2`, and `(n + 2)^3`.

**Main definitions**

- `PaperLib.Computability.SchaeferHolantKernel.seqN`, `PaperLib.Computability.SchaeferHolantKernel.scanInputToCount`, `PaperLib.Computability.SchaeferHolantKernel.countDownLoop`: amortized `RegProg` combinators.
- `PaperLib.Computability.SchaeferHolantKernel.IsSpaceConstructible`, `PaperLib.Computability.SchaeferHolantKernel.IsTimeConstructible`: constructible bounds.

**Main results**

- `PaperLib.Computability.SchaeferHolantKernel.exec_seqN`, `PaperLib.Computability.SchaeferHolantKernel.exec_scanInputToCount`, `PaperLib.Computability.SchaeferHolantKernel.exec_countDownLoop`: step-bounded combinator theorems.
- `PaperLib.Computability.SchaeferHolantKernel.isSpaceConstructible_succ`, `PaperLib.Computability.SchaeferHolantKernel.isSpaceConstructible_sq_succ`, `PaperLib.Computability.SchaeferHolantKernel.isTimeConstructible_cube_succ`: concrete constructibility theorems.

**Sources**: [Hartmanis & Stearns 1965](https://doi.org/10.1090/s0002-9947-1965-0170805-7), *On the Computational Complexity of Algorithms*; [Stearns, Hartmanis & Lewis 1965](https://doi.org/10.1109/focs.1965.11), *Hierarchies of memory limited computations*


### Exact Linear Time Compression for Multi-Tape Turing Machines

`PaperLib.Computability.TuringMachine.TimeSpaceSavitchImmerman.ExactTimeCompression` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TuringMachine/TimeSpaceSavitchImmerman/ExactTimeCompression.lean) · 1 public theorems · 1 definitions · 361 lines

Formalization under standard Lean axioms of exact linear time compression (`exists_multiTapeTM_exact_time_of_linear`), eliminating multiplicative and additive overhead from `InMultiTapeDTIME id (fun n ↦ c * T n + d)` whenever `T n ≥ n + 1` and `T` eventually dominates `3 * n + 3 * N₀ + 20`.

**Main results**

- `PaperLib.Computability.SchaeferHolantKernel.exists_multiTapeTM_exact_time_of_linear`: eliminates constant linear overhead from multi-tape deterministic time bounds.

**Sources**: [Hartmanis & Stearns 1965](https://doi.org/10.1090/s0002-9947-1965-0170805-7), *On the Computational Complexity of Algorithms*; [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*


### Turing-Machine-Level Immerman–Szelepcsényi Theorem

`PaperLib.Computability.TuringMachine.TimeSpaceSavitchImmerman.ImmermanMachine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TuringMachine/TimeSpaceSavitchImmerman/ImmermanMachine.lean) · 1 public theorems · 11 definitions · 1,060 lines

Formalization under standard Lean axioms of the genuine Turing-machine-level Immerman–Szelepcsényi Theorem (`immermanSzelepcsenyi_nspace_compl`): for every space-constructible function `S : ℕ → ℕ` with `Nat.clog 2 (n + 2) ≤ S n`, nondeterministic space `NSPACE(S)` is closed under complementation (`InNSPACE id S L → InNSPACE id S Lᶜ`).

**Main results**

- `PaperLib.Computability.SchaeferHolantKernel.immermanSzelepcsenyi_nspace_compl`: `InNSPACE id S L → IsSpaceConstructible S → (∀ n, Nat.clog 2 (n + 2) ≤ S n) → InNSPACE id S Lᶜ`.

**Sources**: [Szelepcs�nyi 1988](https://doi.org/10.1007/bf00299636), *The method of forced enumeration for nondeterministic automata*; [Immerman 1988](https://doi.org/10.1137/0217058), *Nondeterministic Space is Closed under Complementation*; [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*


### Nondeterministic Tape Primitives and `ExecSpec` for Immerman–Szelepcsényi

`PaperLib.Computability.TuringMachine.TimeSpaceSavitchImmerman.ImmermanTapePrimitives` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TuringMachine/TimeSpaceSavitchImmerman/ImmermanTapePrimitives.lean) · 33 public theorems · 19 definitions · 860 lines

Formalization under standard Lean axioms of the control-flag register (`ImmFlags`, `ImmReg`), unified forward/backward nondeterministic execution specification (`ExecSpec`), value-indexed configuration-word tape invariants (`HasVal`, `ImmInv`, `PreservesBelow`), invariant-preserving deterministic subroutine wrappers (`immCopy`, `immEq`, `immInc`, `immCheckStep`, `immIsAccept`), and the nondeterministic configuration-word guesser (`guessCfgWord`, `execSpec_guessVal`) used to implement the Turing-machine-level Immerman–Szelepcsényi theorem.

**Main definitions**

- `PaperLib.Computability.SchaeferHolantKernel.ImmFlags`, `PaperLib.Computability.SchaeferHolantKernel.ImmReg`: finite control flags and combined register.
- `PaperLib.Computability.SchaeferHolantKernel.ExecSpec`: unified forward/backward specification combinator for nondeterministic register programs.
- `PaperLib.Computability.SchaeferHolantKernel.HasVal`, `PaperLib.Computability.SchaeferHolantKernel.ImmInv`, `PaperLib.Computability.SchaeferHolantKernel.PreservesBelow`: value-indexed tape invariants.
- `PaperLib.Computability.SchaeferHolantKernel.guessCfgWord`: nondeterministic configuration-word guesser.

**Main results**

- `PaperLib.Computability.SchaeferHolantKernel.ExecSpec.whileLoop`: bounded loop induction rule.
- `PaperLib.Computability.SchaeferHolantKernel.immCopy`, `PaperLib.Computability.SchaeferHolantKernel.immEq`, `PaperLib.Computability.SchaeferHolantKernel.immInc`, `PaperLib.Computability.SchaeferHolantKernel.immCheckStep`, `PaperLib.Computability.SchaeferHolantKernel.immIsAccept`: invariant-preserving tape operations.
- `PaperLib.Computability.SchaeferHolantKernel.execSpec_guessVal`: forward/backward correctness of `guessCfgWord`.

**Sources**: [Szelepcs�nyi 1988](https://doi.org/10.1007/bf00299636), *The method of forced enumeration for nondeterministic automata*; [Immerman 1988](https://doi.org/10.1137/0217058), *Nondeterministic Space is Closed under Complementation*


### Multi-Tape Turing Machines, Configuration Digraphs, and Structured Programs

`PaperLib.Computability.TuringMachine.TimeSpaceSavitchImmerman.MultiTapeMachine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TuringMachine/TimeSpaceSavitchImmerman/MultiTapeMachine.lean) · 100 public theorems · 37 definitions · 1,077 lines

Formalization under standard Lean axioms of offline `k`-work-tape Turing machines `MultiTapeTM`, exact space-bounded configuration counts, space/time configuration digraphs, the `SpaceTM` `RelIso` bridge, deterministic halting-time bounds, and the compositional `MultiTapeProg` DSL.

**Main definitions**

- `PaperLib.Computability.SchaeferHolantKernel.MultiTapeTM`: offline `k`-work-tape Turing machines.
- `PaperLib.Computability.SchaeferHolantKernel.MultiTapeTM.SpaceCfg`, `PaperLib.Computability.SchaeferHolantKernel.MultiTapeTM.configDigraph`: space-bounded configuration digraphs.
- `PaperLib.Computability.SchaeferHolantKernel.MultiTapeProg`: compositional structured program calculus compiling into deterministic multi-tape machines.

**Main results**

- `PaperLib.Computability.SchaeferHolantKernel.MultiTapeTM.card_spaceCfg`: exact cardinality of space-`S` configurations.
- `PaperLib.Computability.SchaeferHolantKernel.spaceTMConfigRelIso`: `RelIso` bridge to `SpaceTM`.
- `PaperLib.Computability.SchaeferHolantKernel.MultiTapeTM`: `deterministic_halting_time_le_card_spaceCfg` gives the pigeonhole halting-time bound.
- `PaperLib.Computability.SchaeferHolantKernel.MultiTapeProg.Exec.toMultiTapeTM`: soundness of compiled `MultiTapeProg` execution.

**Sources**: Papadimitriou 1994, *Computational Complexity*; [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*


### Hartmanis–Stearns Multi-Tape Linear Time Speedup

`PaperLib.Computability.TuringMachine.TimeSpaceSavitchImmerman.MultiTapeSpeedup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TuringMachine/TimeSpaceSavitchImmerman/MultiTapeSpeedup.lean) · 1 public theorems · 17 definitions · 1,366 lines

Formalization under standard Lean axioms of the Hartmanis–Stearns linear time speedup theorem (`exists_multiTapeTM_time_compress`) compressing any deterministic `k`-work-tape Turing machine by any integer factor `B ≥ 1` into a deterministic `(k + 1)`-work-tape machine running in `2 * x.length + 7 * (T / B) + 12` steps.

**Main results**

- `PaperLib.Computability.SchaeferHolantKernel.exists_multiTapeTM_time_compress`: deterministic multi-tape linear time compression theorem.

**Sources**: [Hartmanis & Stearns 1965](https://doi.org/10.1090/s0002-9947-1965-0170805-7), *On the Computational Complexity of Algorithms*; [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*


### Deterministic Multi-Tape Time Complexity (`InMultiTapeDTIME`)

`PaperLib.Computability.TuringMachine.TimeSpaceSavitchImmerman.MultiTapeTime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TuringMachine/TimeSpaceSavitchImmerman/MultiTapeTime.lean) · 5 public theorems · 1 definitions · 166 lines

Formalization under standard Lean axioms of the deterministic multi-tape time complexity class `InMultiTapeDTIME`, together with monotonicity in the time bound, closure under complementation, and membership of the empty language.

**Main definitions**

- `PaperLib.Computability.SchaeferHolantKernel.InMultiTapeDTIME`: languages decided by a deterministic `MultiTapeTM` within time bound `T`.

**Main results**

- `PaperLib.Computability.SchaeferHolantKernel.InMultiTapeDTIME.mono`: time-bound monotonicity.
- `PaperLib.Computability.SchaeferHolantKernel.InMultiTapeDTIME.compl`: complementation closure.
- `PaperLib.Computability.SchaeferHolantKernel.InMultiTapeDTIME.empty`: empty language membership.

**Sources**: [Hartmanis & Stearns 1965](https://doi.org/10.1090/s0002-9947-1965-0170805-7), *On the Computational Complexity of Algorithms*; [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*


### Nondeterministic Structured Register Programs (`NRegProg`)

`PaperLib.Computability.TuringMachine.TimeSpaceSavitchImmerman.NondetRegProg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TuringMachine/TimeSpaceSavitchImmerman/NondetRegProg.lean) · 29 public theorems · 12 definitions · 725 lines

Formalization under standard Lean axioms of nondeterministic structured register programs (`NRegProg`), extending `RegProg` with binary nondeterministic choice (`ndBranch`) and dead-end rejection (`abort`), together with compilation to `MultiTapeTM`, bounded-space and unbounded-space execution relations (`ExecBound`, `ExecAny`), introduction and inversion lemmas, deterministic uniqueness, and semantic bridges to `MultiTapeTM.AcceptsInSpace` / `MultiTapeTM.Accepts`.

**Main definitions**

- `PaperLib.Computability.SchaeferHolantKernel.NRegProg`, `PaperLib.Computability.SchaeferHolantKernel.RegProg.toNRegProg`, `PaperLib.Computability.SchaeferHolantKernel.NRegProg.toMultiTapeTM`, `PaperLib.Computability.SchaeferHolantKernel.NRegProg.ExecBound`, `PaperLib.Computability.SchaeferHolantKernel.NRegProg.ExecAny`.

**Main results**

- `PaperLib.Computability.SchaeferHolantKernel.NRegProg.ExecBound.acceptsInSpace`, `PaperLib.Computability.SchaeferHolantKernel.NRegProg.accepts_imp_execAny`, `PaperLib.Computability.SchaeferHolantKernel.NRegProg.execAny_ofDet_unique`.

**Sources**: [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*


### Nondeterministic Linear Space Compression

`PaperLib.Computability.TuringMachine.TimeSpaceSavitchImmerman.NondetSpaceCompression` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TuringMachine/TimeSpaceSavitchImmerman/NondetSpaceCompression.lean) · 1 public theorems · 21 definitions · 1,119 lines

Formalization under standard Lean axioms of nondeterministic linear space compression (`exists_nondet_spaceTM_compress`), compressing any `k`-work-tape `MultiTapeTM k αΓ Γ` over finite `Γ` running in space `c * S + d` into a single-work-tape `SpaceTM αΓ` running in exact space `S`, preserving determinism and unbounded acceptance/rejection soundness.

**Main results**

- `PaperLib.Computability.SchaeferHolantKernel.exists_nondet_spaceTM_compress`: two-stage multi-tape-to-single-tape and block-packing linear space compression.

**Sources**: [Stearns, Hartmanis & Lewis 1965](https://doi.org/10.1109/focs.1965.11), *Hierarchies of memory limited computations*; [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*


### Savitch Middle-First Reachability Stack and Immerman–Szelepcsényi Inductive Counting

`PaperLib.Computability.TuringMachine.TimeSpaceSavitchImmerman.SavitchImmerman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TuringMachine/TimeSpaceSavitchImmerman/SavitchImmerman.lean) · 8 public theorems · 13 definitions · 548 lines

Formalization under standard Lean axioms of the abstract deterministic middle-first Savitch reachability stack evaluator (`savitchStep_eval_frame`, `savitchStackEval_eq_true_iff_acceptsInSpace`) and Immerman–Szelepcsényi inductive counting certificates (`inductiveCount_exact`, `immermanSzelepcsenyi_inductiveCounting_compl`) over finite directed graphs and `SpaceTM` configuration digraphs. The genuine Turing-machine-level theorems (`savitch_nspace_quadratic_dspace` and `immermanSzelepcsenyi_nspace_compl`) are proved in `SavitchMachine` and `ImmermanMachine`.

**Main definitions**

- `PaperLib.Computability.SchaeferHolantKernel.SavitchStackFrame`, `PaperLib.Computability.SchaeferHolantKernel.SavitchStackState`, `PaperLib.Computability.SchaeferHolantKernel.savitchStep`: deterministic middle-first Savitch reachability stack evaluator.
- `PaperLib.Computability.SchaeferHolantKernel.reachBall`, `PaperLib.Computability.SchaeferHolantKernel.InductiveCounterAcceptingRun`: inductive counting certificates.

**Main results**

- `PaperLib.Computability.SchaeferHolantKernel.savitchStep_eval_frame`, `PaperLib.Computability.SchaeferHolantKernel.savitchStackEval_eq_true_iff_acceptsInSpace`: correctness and logarithmic stack-depth bound for the Savitch middle-first evaluator.
- `PaperLib.Computability.SchaeferHolantKernel.inductiveCount_exact`, `PaperLib.Computability.SchaeferHolantKernel.immermanSzelepcsenyi_inductiveCounting_compl`: Immerman–Szelepcsényi inductive counting theorem for non-reachability.

**Sources**: [Szelepcs�nyi 1988](https://doi.org/10.1007/bf00299636), *The method of forced enumeration for nondeterministic automata*; [Immerman 1988](https://doi.org/10.1137/0217058), *Nondeterministic Space is Closed under Complementation*; [Savitch 1970](https://doi.org/10.1016/s0022-0000(70)80006-x), *Relationships between nondeterministic and deterministic tape complexities*


### Turing-Machine-Level Savitch's Theorem (`NSPACE(S) ⊆ DSPACE(S^2)`)

`PaperLib.Computability.TuringMachine.TimeSpaceSavitchImmerman.SavitchMachine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TuringMachine/TimeSpaceSavitchImmerman/SavitchMachine.lean) · 1 public theorems · 24 definitions · 1,388 lines

Formalization under standard Lean axioms of Savitch's theorem directly at the offline work-tape Turing machine level (`Computability.InNSPACE` to `Computability.InWorkDSPACE`): every language `L : Set (List Bool)` accepted by a nondeterministic `SpaceTM Bool` in space `S n` for a space-constructible bound `S` with `Nat.clog 2 (n + 2) ≤ S n` is decided by a deterministic single-work-tape `SpaceTM Bool` in exact work space `(S n) ^ 2`.

**Main results**

- `PaperLib.Computability.SchaeferHolantKernel.savitch_nspace_quadratic_dspace`: genuine Turing-machine-level Savitch's theorem `InNSPACE id S L → InWorkDSPACE id (fun n ↦ S n ^ 2) L`.

**Sources**: [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; [Savitch 1970](https://doi.org/10.1016/s0022-0000(70)80006-x), *Relationships between nondeterministic and deterministic tape complexities*


### Bit-Stack and Configuration-Word Stack Primitives for Savitch Simulation

`PaperLib.Computability.TuringMachine.TimeSpaceSavitchImmerman.SavitchStackPrimitives` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TuringMachine/TimeSpaceSavitchImmerman/SavitchStackPrimitives.lean) · 12 public theorems · 11 definitions · 724 lines

Formalization under standard Lean axioms of the multi-tape register-program stack primitives used to implement Savitch's deterministic middle-first reachability algorithm on offline Turing machines: a unary/Boolean bit stack (`encodeBitStack`, `HasBitStackAt`, `pushBit`, `popBit`, `setTopBit`) and a delimited stack of fixed-length configuration words (`encodeWordStack`, `HasWordStackAt`, `pushCfgWord`, `popCfgWord`), together with exact space-bounded execution specifications.

**Main definitions**

- `PaperLib.Computability.SchaeferHolantKernel.encodeBitStack`, `PaperLib.Computability.SchaeferHolantKernel.HasBitStackAt`, `PaperLib.Computability.SchaeferHolantKernel.pushBit`, `PaperLib.Computability.SchaeferHolantKernel.popBit`, `PaperLib.Computability.SchaeferHolantKernel.setTopBit`: tape-encoded Boolean stack primitives.
- `PaperLib.Computability.SchaeferHolantKernel.encodeWordStack`, `PaperLib.Computability.SchaeferHolantKernel.HasWordStackAt`, `PaperLib.Computability.SchaeferHolantKernel.pushCfgWord`, `PaperLib.Computability.SchaeferHolantKernel.popCfgWord`: delimited configuration-word stack primitives.

**Main results**

- `PaperLib.Computability.SchaeferHolantKernel.exec_pushBit`, `PaperLib.Computability.SchaeferHolantKernel.exec_popBit`, `PaperLib.Computability.SchaeferHolantKernel.exec_setTopBit`: exact execution and space bounds for bit-stack operations.
- `PaperLib.Computability.SchaeferHolantKernel.exec_pushCfgWord`, `PaperLib.Computability.SchaeferHolantKernel.exec_popCfgWord`: exact execution and space bounds for configuration-word stack push and pop.

**Sources**: [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; [Savitch 1970](https://doi.org/10.1016/s0022-0000(70)80006-x), *Relationships between nondeterministic and deterministic tape complexities*


### Multi-Tape to Single-Tape Reduction in Quadratic Time and Linear Space

`PaperLib.Computability.TuringMachine.TimeSpaceSavitchImmerman.SingleTapeReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TuringMachine/TimeSpaceSavitchImmerman/SingleTapeReduction.lean) · 4 public theorems · 6 definitions · 767 lines

Formalization under standard Lean axioms of the standard quadratic-time, linear-space multi-tape to single-tape Turing machine simulation (`exists_singleTapeDet_sim`), compressing any deterministic `k`-work-tape Turing machine over an arbitrary input alphabet and a finite work alphabet into a deterministic `1`-work-tape machine with `+1` additive space overhead and `n * (4 * S + 6) + 1` step overhead.

**Main results**

- `PaperLib.Computability.TuringMachine.TimeSpaceSavitchImmerman.reachesExact_step_usesSpace`: time-`T` computations remain inside space `T`.
- `PaperLib.Computability.TuringMachine.TimeSpaceSavitchImmerman.exists_singleTapeDet_sim`: deterministic `k`-work-tape to `1`-work-tape simulation over an arbitrary input alphabet in space `S + 1` and time `n * (4 * S + 6) + 1`.
- Compatibility aliases in `PaperLib.Computability.SchaeferHolantKernel` are retained for existing importers.

**Sources**: [Hennie & Stearns 1966](https://doi.org/10.1145/321356.321362), *Two-tape simulation of multitape Turing machines*; [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*


### Sequential Composition and Linear Space Compression of Multi-Tape Machines

`PaperLib.Computability.TuringMachine.TimeSpaceSavitchImmerman.SpaceCompression` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TuringMachine/TimeSpaceSavitchImmerman/SpaceCompression.lean) · 11 public theorems · 6 definitions · 750 lines

Formalization under standard Lean axioms of the single-tape `SpaceTM` embedding bridges, sequential composition (`MultiTapeTM.seqCompose`) preserving determinism across runs, and linear space compression (`exists_spaceTM_compress`) reducing space `c * S + d` to exact `SpaceTM` space `S`.

**Main definitions**

- `PaperLib.Computability.SchaeferHolantKernel.MultiTapeTM.seqCompose`: sequential composition of a `k₁`-tape machine and a `(k₁ + k₂)`-tape machine.
- `PaperLib.Computability.SchaeferHolantKernel.seqLiftCfg₁`, `PaperLib.Computability.SchaeferHolantKernel.seqLiftCfg₂`: lifted configurations for sequential composition.

**Main results**

- `PaperLib.Computability.SchaeferHolantKernel.isDeterministic_spaceTMToMultiTapeTM`, `PaperLib.Computability.SchaeferHolantKernel.rejectsInSpace_spaceTMToMultiTapeTM_iff`: determinism and rejection bridges for `spaceTMToMultiTapeTM`.
- `PaperLib.Computability.SchaeferHolantKernel.MultiTapeTM.seqCompose_isDeterministic`, `PaperLib.Computability.SchaeferHolantKernel.seqCompose_run`, `PaperLib.Computability.SchaeferHolantKernel.seqCompose_run_step`: correctness of sequential composition.
- `PaperLib.Computability.SchaeferHolantKernel.exists_spaceTM_compress`: linear space compression into exact `SpaceTM` space `S`.

**Sources**: [Stearns, Hartmanis & Lewis 1965](https://doi.org/10.1109/focs.1965.11), *Hierarchies of memory limited computations*; [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*


### Deterministic Space Hierarchy Theorem

`PaperLib.Computability.TuringMachine.TimeSpaceSavitchImmerman.SpaceHierarchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TuringMachine/TimeSpaceSavitchImmerman/SpaceHierarchy.lean) · 2 public theorems · 17 definitions · 1,363 lines

Formalization under standard Lean axioms of the Stearns–Hartmanis–Lewis deterministic Space Hierarchy Theorem separating `InWorkDSPACE id s` from `InWorkDSPACE id S` whenever `S` is space-constructible with `Nat.clog 2 (n + 2) ≤ S n` and `s(n) = o(S(n))`.

**Main results**

- `PaperLib.Computability.SchaeferHolantKernel.spaceHierarchy_diagonalSeparation`: deterministic multi-tape/work-space diagonal separation theorem.
- `PaperLib.Computability.SchaeferHolantKernel.spaceHierarchy_linear_lt_quadratic`: linear space `n + 2` is strictly contained in quadratic space `(n + 2) ^ 2`.

**Sources**: [Stearns, Hartmanis & Lewis 1965](https://doi.org/10.1109/focs.1965.11), *Hierarchies of memory limited computations*; [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*


### Single-Tape Binary Normalization of Multi-Tape Turing Machines

`PaperLib.Computability.TuringMachine.TimeSpaceSavitchImmerman.TapeNormalization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TuringMachine/TimeSpaceSavitchImmerman/TapeNormalization.lean) · 1 public theorems · 7 definitions · 902 lines

Formalization under standard Lean axioms of unary-block alphabet compression from a deterministic single-work-tape machine into canonical normalized binary `NormTM1` machines with linear space overhead and quadratic time overhead (`exists_normTM1_sim`).

**Main definitions**

- `PaperLib.Computability.SchaeferHolantKernel.NormTM1`: canonical normalized `1`-work-tape binary Turing machine with start state `0`, accept state `1`, and reject state `2`.
- `PaperLib.Computability.SchaeferHolantKernel.NormTM1.toTM`: embedding into `MultiTapeTM 1`.

**Main results**

- `PaperLib.Computability.SchaeferHolantKernel.exists_normTM1_sim`: linear-space and quadratic-time binary normalization of any deterministic `MultiTapeTM`.

**Sources**: [Hennie & Stearns 1966](https://doi.org/10.1145/321356.321362), *Two-tape simulation of multitape Turing machines*; [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*


### Deterministic Time Hierarchy Theorem

`PaperLib.Computability.TuringMachine.TimeSpaceSavitchImmerman.TimeHierarchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TuringMachine/TimeSpaceSavitchImmerman/TimeHierarchy.lean) · 2 public theorems · 9 definitions · 1,054 lines

Formalization under standard Lean axioms of the Hartmanis–Stearns deterministic multi-tape Time Hierarchy Theorem, combining time-constructible clock initialization, linear-time clocked universal simulation of normalized single-work-tape Turing machines, and exact linear time compression.

**Main results**

- `PaperLib.Computability.SchaeferHolantKernel.timeHierarchy_diagonalSeparation`: deterministic multi-tape diagonal time separation theorem.
- `PaperLib.Computability.SchaeferHolantKernel.timeHierarchy_linear_lt_cubic`: linear time `n + 1` is strictly contained in cubic time `(n + 2) ^ 3`.

**Sources**: [Hartmanis & Stearns 1965](https://doi.org/10.1090/s0002-9947-1965-0170805-7), *On the Computational Complexity of Algorithms*; [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*


### Tape Invariants, Table Splitting, and Abstract Clock-Tick Contract for Universal Simulation

`PaperLib.Computability.TuringMachine.TimeSpaceSavitchImmerman.UniversalClockContract` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TuringMachine/TimeSpaceSavitchImmerman/UniversalClockContract.lean) · 26 public theorems · 19 definitions · 749 lines

This module defines the unary-state, code-tape, and work-tape invariants (`HasUnaryAt`, `HasCodeAt`, `HasWorkAt`, `HasFencedWorkAt`), row-major table splitting for canonical `encodeNormTM1`, the abstract clock-tick contract `TickContract` (instantiated by both zero-cost `RegProg.skip` for space-bounded simulation and amortized binary countdown `tickClock` for time-bounded simulation), slack-based step budgets (`StepBudget`), and the halted-state inspector `checkHaltedState`.

**Main definitions**

- `PaperLib.Computability.SchaeferHolantKernel.encodeUnaryTape`, `PaperLib.Computability.SchaeferHolantKernel.HasUnaryAt`, `PaperLib.Computability.SchaeferHolantKernel.HasCodeAt`, `PaperLib.Computability.SchaeferHolantKernel.HasWorkAt`, `PaperLib.Computability.SchaeferHolantKernel.HasFencedWorkAt`: simulator tape invariants.
- `PaperLib.Computability.SchaeferHolantKernel.normTM1TableEntries`: row-major transition table entries.
- `PaperLib.Computability.SchaeferHolantKernel.TickContract`, `PaperLib.Computability.SchaeferHolantKernel.StepBudget`, `PaperLib.Computability.SchaeferHolantKernel.tickSkipContract`, `PaperLib.Computability.SchaeferHolantKernel.tickClock`, `PaperLib.Computability.SchaeferHolantKernel.tickClockContract`: clock-tick contracts.
- `PaperLib.Computability.SchaeferHolantKernel.checkHaltedState`: halted-state detector.

**Main results**

- `PaperLib.Computability.SchaeferHolantKernel.encodeNormTM1_split`: row-major table splitting theorem around entry `(q, a, w)`.
- `PaperLib.Computability.SchaeferHolantKernel.stepBudget_seq`: sequential composition of slack-based step budgets.
- `PaperLib.Computability.SchaeferHolantKernel.tickClockContract_spec`: amortized binary countdown contract witness.
- `PaperLib.Computability.SchaeferHolantKernel.exec_checkHaltedState`: bounded halted-state check on unary state tapes.

**Sources**: [Hartmanis & Stearns 1965](https://doi.org/10.1090/s0002-9947-1965-0170805-7), *On the Computational Complexity of Algorithms*; [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*


### Universal Code-Tape Scanners for Normalized Turing Machines

`PaperLib.Computability.TuringMachine.TimeSpaceSavitchImmerman.UniversalCodeScanner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TuringMachine/TimeSpaceSavitchImmerman/UniversalCodeScanner.lean) · 11 public theorems · 5 definitions · 841 lines

This module defines and verifies the elementary code-tape scanning primitives (`tickActOne`, `skipUnaryCode`, `readOptBoolCode`, `readHeadMoveCode`, `skipEntryCode`) parameterized by any local clock-tick contract (`TickContract`) under standard Lean axioms.

**Main definitions**

- `PaperLib.Computability.SchaeferHolantKernel.tickActOne`: guarded tick-then-action combinator.
- `PaperLib.Computability.SchaeferHolantKernel.skipUnaryCode`: unary prefix code-tape scanner.
- `PaperLib.Computability.SchaeferHolantKernel.readOptBoolCode`: optional Boolean decoder.
- `PaperLib.Computability.SchaeferHolantKernel.readHeadMoveCode`: two-bit head-move decoder.
- `PaperLib.Computability.SchaeferHolantKernel.skipEntryCode`: complete transition-entry scanner.

**Main results**

- `PaperLib.Computability.SchaeferHolantKernel.exec_skipUnaryCode`, `PaperLib.Computability.SchaeferHolantKernel.exec_readOptBoolCode`, `PaperLib.Computability.SchaeferHolantKernel.exec_readHeadMoveCode`, `PaperLib.Computability.SchaeferHolantKernel.exec_skipEntryCode`: unconditional termination and exact prefix decoding theorems on arbitrary binary strings.

**Sources**: [Hartmanis & Stearns 1965](https://doi.org/10.1090/s0002-9947-1965-0170805-7), *On the Computational Complexity of Algorithms*; [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*


### Prefix Binary Coding and Clocked Universal Evaluation of `NormTM1`

`PaperLib.Computability.TuringMachine.TimeSpaceSavitchImmerman.UniversalSimulation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TuringMachine/TimeSpaceSavitchImmerman/UniversalSimulation.lean) · 17 public theorems · 37 definitions · 1,335 lines

Formalization under standard Lean axioms of canonical prefix binary coding (`encodeNormTM1`, `decodeNormTM1`) for normalized single-tape binary Turing machines (`NormTM1`), together with typed step/run evaluators (`normTM1UnivEvalInSpace`, `normTM1UnivEvalInTime`) and finite-window raw tuple-table evaluators (`normTM1RawEvalSpaceBool`, `normTM1RawEvalTimeBool`).

**Main definitions**

- `PaperLib.Computability.SchaeferHolantKernel.encodeNormTM1`, `PaperLib.Computability.SchaeferHolantKernel.decodeNormTM1`: canonical prefix-free binary coding for normalized single-work-tape machines.
- `PaperLib.Computability.SchaeferHolantKernel.normTM1UnivEvalInTime`, `PaperLib.Computability.SchaeferHolantKernel.normTM1UnivEvalInSpace`: clocked typed universal evaluators.
- `PaperLib.Computability.SchaeferHolantKernel.normTM1RawEvalTimeBool`, `PaperLib.Computability.SchaeferHolantKernel.normTM1RawEvalSpaceBool`: finite-window raw evaluators.

**Main results**

- `PaperLib.Computability.SchaeferHolantKernel.decodeNormTM1_encodeNormTM1`, `PaperLib.Computability.SchaeferHolantKernel.encodeNormTM1_prefixFree`: prefix-free round-trip and injectivity of `encodeNormTM1`.
- `PaperLib.Computability.SchaeferHolantKernel.normTM1RawEvalSpaceBool_eq`, `PaperLib.Computability.SchaeferHolantKernel.normTM1RawEvalTimeBool_eq`: equivalence of raw windowed evaluation and typed acceptance/rejection.

**Sources**: [Hartmanis & Stearns 1965](https://doi.org/10.1090/s0002-9947-1965-0170805-7), *On the Computational Complexity of Algorithms*; [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*


### Universal Single-Step Simulator for Normalized Single-Work-Tape Turing Machines

`PaperLib.Computability.TuringMachine.TimeSpaceSavitchImmerman.UniversalStepMachine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TuringMachine/TimeSpaceSavitchImmerman/UniversalStepMachine.lean) · 4 public theorems · 3 definitions · 847 lines

This module completes the parameterized single-step universal simulator `simStepProg` for normalized single-work-tape Turing machines (`NormTM1`) by adding `rewindCodeTape` and `applySimMoves`, and proves the unified execution theorem `exec_simStepProg` covering both unconditional arbitrary-code termination with potential-decreasing step budgets and exact single-step simulation in both open (`fenced = false`) and space-fenced (`fenced = true`) modes.

**Main definitions**

- `PaperLib.Computability.SchaeferHolantKernel.rewindCodeTape`: tick-metered code-tape rewinder.
- `PaperLib.Computability.SchaeferHolantKernel.applySimMoves`: open/fenced simulated move updater.
- `PaperLib.Computability.SchaeferHolantKernel.simStepProg`: complete single-step universal simulator.

**Main results**

- `PaperLib.Computability.SchaeferHolantKernel.exec_rewindCodeTape`, `PaperLib.Computability.SchaeferHolantKernel.exec_applySimMoves`: correctness of rewinding and move application.
- `PaperLib.Computability.SchaeferHolantKernel.exec_simStepProg`: unified termination and exact single-step simulation theorem.

**Sources**: [Hartmanis & Stearns 1965](https://doi.org/10.1090/s0002-9947-1965-0170805-7), *On the Computational Complexity of Algorithms*; [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*


### Universal Transition-Table Lookup for Normalized Single-Work-Tape Turing Machines

`PaperLib.Computability.TuringMachine.TimeSpaceSavitchImmerman.UniversalTableLookup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TuringMachine/TimeSpaceSavitchImmerman/UniversalTableLookup.lean) · 6 public theorems · 6 definitions · 1,071 lines

Formalization under standard Lean axioms of the transition-table lookup subroutines for normalized single-work-tape Turing machines over multi-tape register programs: reading current symbols (`readCurrentSyms`), erasing the unary state while skipping `9 * q` entries (`eraseStateAndSkip9`), advancing across symbol-pair offsets (`skipOffsetCode`), and reading the target transition entry (`readUnaryToState`, `readEntryCode`).

**Main definitions**

- `PaperLib.Computability.SchaeferHolantKernel.readCurrentSyms`: buffered input/work reader.
- `PaperLib.Computability.SchaeferHolantKernel.eraseStateAndSkip9`, `PaperLib.Computability.SchaeferHolantKernel.skipOffsetCode`: table-prefix skipping routines.
- `PaperLib.Computability.SchaeferHolantKernel.readUnaryToState`, `PaperLib.Computability.SchaeferHolantKernel.readEntryCode`: transition-entry decoders.

**Main results**

- `PaperLib.Computability.SchaeferHolantKernel.exec_eraseStateAndSkip9`, `PaperLib.Computability.SchaeferHolantKernel.exec_skipOffsetCode`: unconditional termination and exact row-major index positioning.
- `PaperLib.Computability.SchaeferHolantKernel.exec_readUnaryToState`, `PaperLib.Computability.SchaeferHolantKernel.exec_readEntryCode`: slack-bounded entry decoding.

**Sources**: [Hartmanis & Stearns 1965](https://doi.org/10.1090/s0002-9947-1965-0170805-7), *On the Computational Complexity of Algorithms*; [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*


