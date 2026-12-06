# Counting Complexity

Area `PaperLib.Computability.CountingComplexity` of DeepMind's PaperLib: 14 modules, 433 public theorems, 288 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BPOddP` | 9 | The Randomized Parity Complexity Operator $\mathrm{BP}\cdot\oplus\mathrm{P}$ |
| `Basic` | 64 | Counting Complexity Classes (`#P`, `GapP`, `C_=P`, `PP`) and Parsimonious Reductions |
| `CircuitCompile` | 50 | Straight-Line Boolean Circuit Synthesis and Micro-Machine Circuit Compilation |
| `CountingProblems` | 67 | Canonical Counting Problems (`#CircuitSAT`, `#1-in-3SAT`, `#3DM`) and Unary Encodings |
| `Oracle` | 57 | Oracle Multi-Stack Turing Machines |
| `OracleClasses` | 73 | Relativized Complexity Classes, Oracle Combinators, and the Polynomial Hierarchy |
| `OracleTranscript` | 27 | Deterministic Query-Transcript Verification for Oracle Turing Machines |
| `Parsimonious3DM` | 14 | Parsimonious Reduction `#1-in-3SAT → Covering #3DM` and Full Chain |
| `ParsimoniousCookLevin` | 4 | Parsimonious Cook--Levin Theorem (`#P → #CircuitSAT → Covering #3DM`) |
| `ParsimoniousSAT` | 8 | Direct Parsimonious Reduction `#CircuitSAT → #1-in-3SAT` |
| `Stockmeyer` | 19 | Stockmeyer's Theorem and the Alternating Quantifier Polynomial Hierarchy |
| `Tarui` | 29 | Toda's Part 1, Modulus-Amplifying Polynomials, and Tarui's Theorem |
| `Toda` | 6 | Toda's Theorem and $\mathrm{PP}$-Hardness Transfer |
| `ValiantVazirani` | 6 | The Valiant--Vazirani Isolation Lemma over $\mathbb{F}_2$ |

### The Randomized Parity Complexity Operator $\mathrm{BP}\cdot\oplus\mathrm{P}$

`PaperLib.Computability.CountingComplexity.BPOddP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/CountingComplexity/BPOddP.lean) · 9 public theorems · 6 definitions · 1,437 lines

This module introduces the two-sided-error randomized parity operator $\mathrm{BP}\cdot\oplus\mathrm{P}$ (`Computability.HasBPOddP`) over finite-alphabet encodings in pure natural-number counting form and establishes its core closure properties using the combinatorial Valiant--Vazirani isolation theorem from `PaperLib.Computability.CountingComplexity.ValiantVazirani`:

- **Operator definition**: `Computability.HasBPOddP`, `Computability.hasBPOddP_def`, `Computability.hasBPOddP_iff`.
- **Closure properties**: inclusion of $\oplus\mathrm{P}$ (`Computability.HasBPOddP.of_inOddP`) and $\mathrm{P}$ (`Computability.HasBPOddP.of_inP`), complement closure (`Computability.HasBPOddP.compl`), existential bit-string quantifier elimination (`Computability.HasBPOddP.exists_bits`) via Valiant--Vazirani isolation, error amplification from error $1/8$ (`Computability.HasBPOddP.of_one_eighth_error`), and downward closure under polynomial-time many-one reductions (`Computability.HasBPOddP.of_manyOneReducible`).
- **Concrete non-vacuity witness**: `Computability.exists_hasBPOddP_witness`.

**Main declarations**

- **Operator**: `Computability.HasBPOddP`, `Computability.hasBPOddP_def`, `Computability.hasBPOddP_iff`.
- **Closure laws**: `Computability.HasBPOddP.of_inOddP`, `Computability.HasBPOddP.of_inP`, `Computability.HasBPOddP.compl`, `Computability.HasBPOddP.exists_bits`, `Computability.HasBPOddP.of_one_eighth_error`, `Computability.HasBPOddP.of_manyOneReducible`.
- **Witness**: `Computability.exists_hasBPOddP_witness`.

**Sources**: [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; [Hemaspaandra & Ogihara 2002](https://zbmath.org/?q=an:0993.68042), *The Complexity Theory Companion*; [Goldreich 2008](https://doi.org/10.1017/cbo9780511804106), *Computational Complexity: A Conceptual Perspective*; [Schöning 1989](https://doi.org/10.1016/0022-0000(89)90020-2), *Probabilistic complexity classes and lowness*; [Papadimitriou & Zachos 1982](https://zbmath.org/?q=an:0506.68039), *Two remarks on the power of counting*; [Toda 1991](https://doi.org/10.1137/0220053), *PP is as hard as the polynomial-time hierarchy*; [Valiant & Vazirani 1986](https://doi.org/10.1016/0304-3975(86)90135-0), *NP is as easy as detecting unique solutions*


### Counting Complexity Classes (`#P`, `GapP`, `C_=P`, `PP`) and Parsimonious Reductions

`PaperLib.Computability.CountingComplexity.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/CountingComplexity/Basic.lean) · 64 public theorems · 14 definitions · 1,489 lines

This module develops the core theory of counting complexity over finite-alphabet encodings `ea : α → List αΓ` in Mathlib's multi-stack Turing machine model (`Turing.FinTM2`), building on the polynomial-time combinator toolkit in `ArrayMachine` and the polynomial-hierarchy classes in `PolynomialHierarchy`:

- **Definitions & canonical equivalences**: `#P` (`Computability.InExactSharpP`) with fixed-length, `Fin`-indexed (`inSharpP_iff_fin`), and bounded-length (`inSharpP_iff_le`) witness characterizations; `GapP` (`Computability.InExactGapP`); exact counting `C_=P` (`Computability.InCeqP`); probabilistic polynomial time `PP` (`Computability.InPP`); completeness and cross-encoding universal hardness (`IsCeqPHard`, `IsCeqPComplete`, `IsUniversalCeqPHard`, `IsPPHard`, `IsPPComplete`, `IsUniversalPPHard`); and parsimonious reducibility (`Computability.ParsimoniousReducible`).
- **Relationships with $\mathrm{P}$, $\mathrm{NP}$, and $\mathrm{coNP}$**: indicator functions of polynomial-time predicates lie in `#P`, `InNP` / `InCoNP` characterizations via positive / zero `#P` functions, `InCoNP.inCeqP`, `InExactSharpP.inGapP`, and the strict-positivity threshold characterization `inPP_iff_exists_inGapP_pos`.
- **Closure properties**: closure of `InExactSharpP` under extensionality, constants, polynomial-time precomposition, addition, multiplication, constant powers, exponential bit-string sums, and polynomial-range sums and products; closure of `InExactGapP` under extensionality, constants, negation, addition, subtraction, multiplication, squaring, polynomial-time precomposition, exponential bit-string sums, and polynomial-range sums and products; downward Karp closure of `InCeqP` and `InPP`, complement closure of `InPP`, and upward transfer of completeness.
- **Concrete non-vacuity witnesses**: positive and negative witnesses for `InExactSharpP`, `InExactGapP`, `InCeqP`, and `InPP`.

**Main declarations**

- **Counting classes & reductions**: `Computability.InExactSharpP`, `Computability.inSharpP_iff_fin`, `Computability.inSharpP_iff_le`, `Computability.InExactGapP`, `Computability.InCeqP`, `Computability.InPP`, `Computability.IsCeqPHard`, `Computability.IsCeqPComplete`, `Computability.IsUniversalCeqPHard`, `Computability.IsPPHard`, `Computability.IsPPComplete`, `Computability.IsUniversalPPHard`, `Computability.ParsimoniousReducible`.
- **Relationships**: `Computability.inSharpP_indicator`, `Computability.inNP_iff_exists_inSharpP_pos`, `Computability.inCoNP_iff_exists_inSharpP_zero`, `Computability.InCoNP.inCeqP`, `Computability.InExactSharpP.inGapP`, `Computability.inPP_iff_exists_inGapP_pos`.
- **Closure properties**: `Computability.InExactSharpP.of_eq`, `Computability.InExactSharpP.const`, `Computability.InExactSharpP.comp`, `Computability.InExactSharpP.add`, `Computability.InExactSharpP.mul`, `Computability.InExactSharpP.pow_const`, `Computability.InExactSharpP.sum_bits`, `Computability.InExactSharpP.sum_range`, `Computability.InExactSharpP.prod_range`, `Computability.InExactGapP.of_eq`, `Computability.InExactGapP.const`, `Computability.InExactGapP.neg`, `Computability.InExactGapP.add`, `Computability.InExactGapP.sub`, `Computability.InExactGapP.mul`, `Computability.InExactGapP.sq`, `Computability.InExactGapP.comp`, `Computability.InExactGapP.sum_bits`, `Computability.InExactGapP.sum_range`, `Computability.InExactGapP.prod_range`, `Computability.InCeqP.of_manyOneReducible`, `Computability.InPP.of_manyOneReducible`, `Computability.InPP.compl`, `Computability.IsCeqPComplete.of_manyOneReducible`, `Computability.IsPPComplete.of_manyOneReducible`.
- **Witnesses**: `Computability.inSharpP_length_bool`, `Computability.exists_inSharpP_witness`, `Computability.exists_inGapP_witness`, `Computability.exists_inCeqP_witness`, `Computability.exists_inPP_witness`.

**Sources**: [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; Papadimitriou 1994, *Computational Complexity*; [Hemaspaandra & Ogihara 2002](https://zbmath.org/?q=an:0993.68042), *The Complexity Theory Companion*; [Valiant 1979](https://doi.org/10.1016/0304-3975(79)90044-6), *The Complexity of Computing the Permanent*; [Valiant 1979](https://doi.org/10.1137/0208032), *The Complexity of Enumeration and Reliability Problems*; [Fenner, Fortnow & Kurtz 1994](https://doi.org/10.1016/s0022-0000(05)80024-8), *Gap-definable counting classes*; [Wagner 1986](https://doi.org/10.1007/bf00289117), *The complexity of combinatorial problems with succinct input representation*; [Gill 1977](https://doi.org/10.1137/0206049), *Computational Complexity of Probabilistic Turing Machines*


### Straight-Line Boolean Circuit Synthesis and Micro-Machine Circuit Compilation

`PaperLib.Computability.CountingComplexity.CircuitCompile` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/CountingComplexity/CircuitCompile.lean) · 50 public theorems · 49 definitions · 1,435 lines

Formalizes universal Shannon-expansion De Morgan Boolean circuit synthesis (`synthCircuit`), multi-output buffered circuit templates (`CircuitTemplate`), and a straight-line Boolean circuit compiler (`microSimCircuit`) from uniform finite-stack micro-machines (`Computability.MicroCompiled`) to `#CircuitSAT`, proving exact simulation soundness (`microSimCircuit_eval`).

**Main declarations**

- **Binary codecs & universal Boolean circuit synthesis**: `natToFinBits`, `finBitsToNat`, `bitsToNat_natToBits`, `binaryBitWidth`, `binaryBitWidth_pos`, `lt_two_pow_binaryBitWidth`, `synthSize`, `synthSize_zero`, `synthSize_succ`, `synthOut`, `synthGates`, `synthCircuit`, `synthCircuit_size`, `synthCircuit_eval`.
- **Multi-output buffered circuit templates**: `CircuitTemplate`, `CircuitTemplate.ofFun`, `CircuitTemplate.ofFun_coreSize`, `CircuitTemplate.wireSubst`, `CircuitTemplate.gateSubst`, `CircuitTemplate.wireSubst_evalVal`, `CircuitTemplate.gateSubst_evalVal`, `CircuitTemplate.gateVal_ofFun`, `wireTokPair`, `wireTokPair_castLE`, `CircuitTemplate.substWireTok`, `CircuitTemplate.substGateBits`, `CircuitTemplate.encodeBits`, `CircuitTemplate.wireTokens_subst_castLE`, `CircuitTemplate.gateTokens_subst_castLE`.
- **Micro-machine straight-line circuit compiler**: `optFinToNat`, `natToOptFin`, `natToOptFin_optFinToNat`, `MicroCompiled.bCtrl`, `MicroCompiled.bSym`, `MicroCompiled.encodeSym`, `MicroCompiled.decodeSym`, `MicroCompiled.encodeCtrl`, `MicroCompiled.decodeCtrl`, `MicroCompiled.ctrlTemplate`, `MicroCompiled.cellTemplate`, `MicroCompiled.acceptTemplate`, `microSimCircuit`, `microSimCircuit_numInputs`, `microSimCircuit_eval`.

**Sources**: [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; [Vollmer 1998](https://zbmath.org/?q=an:0931.68055), *Introduction to Circuit Complexity: A Uniform Approach*; Wegener 1987, *The Complexity of Boolean Functions*; [Jukna 2012](https://doi.org/10.1007/978-3-642-24508-4), *Boolean Function Complexity: Advances and Frontiers*; Papadimitriou 1994, *Computational Complexity*; [Cook 1971](https://doi.org/10.1145/800157.805047), *The Complexity of Theorem-Proving Procedures*


### Canonical Counting Problems (`#CircuitSAT`, `#1-in-3SAT`, `#3DM`) and Unary Encodings

`PaperLib.Computability.CountingComplexity.CountingProblems` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/CountingComplexity/CountingProblems.lean) · 67 public theorems · 30 definitions · 919 lines

Flags: 1 formalization caveat

Formalizes self-contained prefix-free unary token coding (`encodeUnaryToken`, `decodeUnaryToken`, `nthUnaryTok`) together with the canonical counting problems `#CircuitSAT` (`CircuitSATInstance`, `countCircuitSAT`), `#1-in-3SAT` (`OneInThreeLiteral`, `OneInThreeClause`, `OneInThreeSATInstance`, `countOneInThreeSAT`), and `#3DM` (`ThreeDMHypergraph`, `ThreeDMHypergraph.IsMatching`, `ThreeDMHypergraph.Covers`, `countThreeDM`), their injective prefix-free unary encodings, and polynomial-time token extractors.

**Main declarations**

- **Prefix-free unary token coding**: `encodeUnaryToken`, `length_encodeUnaryToken`, `decodeUnaryToken`, `decodeUnaryToken_encodeUnaryToken_append`, `nthUnaryTok`, `nthUnaryTok_encodeUnaryToken_append`, `nthUnaryTok_flatMap_encodeUnaryToken`, `computableInPolyTime_encodeUnaryToken`, `computableInPolyTime_nthUnaryTok`.
- **`#CircuitSAT`**: `CircuitSATInstance`, `CircuitSATInstance.eval`, `countCircuitSAT`, `wireTokens`, `wireTokens_length`, `gateTokens`, `gateTokens_length`, `circuitSATTokens`, `encodeCircuitSAT`, `nthUnaryTok_encodeCircuitSAT`, `circuitSATTokens_gate_getD`, `encodeCircuitSAT_injective`, `circuitSAT_encode_id`, `computableInPolyTime_numInputs_circuitSAT`, `computableInPolyTime_size_circuitSAT`.
- **`#1-in-3SAT`**: `OneInThreeLiteral`, `OneInThreeClause`, `OneInThreeClause.Satisfies`, `OneInThreeSATInstance`, `countOneInThreeSAT`, `oneInThreeSATTokens`, `encodeOneInThreeSAT`, `nthUnaryTok_encodeOneInThreeSAT`, `encodeOneInThreeSAT_injective`, `oneInThreeSAT_encode_id`, `computableInPolyTime_numVars_oneInThreeSAT`, `computableInPolyTime_numClauses_oneInThreeSAT`, `oneInThreeLit1Var`, `oneInThreeLit1Pol`, `oneInThreeLit2Var`, `oneInThreeLit2Pol`, `oneInThreeLit3Var`, `oneInThreeLit3Pol`, and their `ComputableInPolyTime` extractors.
- **`#3DM`**: `ThreeDMHypergraph`, `ThreeDMHypergraph.IsMatching`, `ThreeDMHypergraph.Covers`, `countThreeDM`, `countThreeDM_eq_card_perm_pair`, `encodeThreeDMHypergraph`, `encodeThreeDMHypergraph_injective`.

**Sources**: [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; Papadimitriou 1994, *Computational Complexity*; Sipser 2006, *Introduction to the Theory of Computation*; [Valiant 1979](https://doi.org/10.1137/0208032), *The Complexity of Enumeration and Reliability Problems*; [Schaefer 1978](https://doi.org/10.1145/800133.804350), *The complexity of satisfiability problems*; [Karp 2009](https://doi.org/10.1007/978-3-540-68279-0_8), *Reducibility Among Combinatorial Problems*


### Oracle Multi-Stack Turing Machines

`PaperLib.Computability.CountingComplexity.Oracle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/CountingComplexity/Oracle.lean) · 57 public theorems · 40 definitions · 1,479 lines

This module defines deterministic polynomial-time multi-stack Turing machines with decision oracles (`Turing.BoolOracleFinTM2`, `Computability.OracleComputableInPolyTime`) and function oracles (`Turing.FuncOracleFinTM2`, `Computability.FuncOracleComputableInPolyTime`), establishes syntactic stack-growth and polynomial output-length envelopes for both machine models, and provides internal unified statement-lifting, stack-transfer, and sequential machine composition primitives used by downstream oracle-class and transcript modules.

**Main declarations**

- **Decision-oracle machines**: `Turing.OracleTM2.Stmt`, `Turing.OracleTM2.stepAux`, `Turing.OracleTM2.step`, `Turing.OracleTM2.Stmt.pushBound`, `Turing.OracleTM2.Stmt.length_stepAux_stk_le`, `Turing.BoolOracleFinTM2`, `Turing.BoolOracleFinTM2.Cfg`, `Turing.BoolOracleFinTM2.step`, `Turing.BoolOracleFinTM2.initList`, `Turing.BoolOracleFinTM2.haltList`, `Turing.BoolOracleFinTM2.stepPushBound`, `Turing.BoolOracleFinTM2.pushBound_le_stepPushBound`, `Turing.BoolOracleFinTM2.length_step_stk_le`, `Turing.BoolOracleFinTM2.length_iterate_step_stk_le`, `Turing.BoolOracleTM2OutputsInTime`, `Turing.BoolOracleTM2OutputsInTime.mono`, `Turing.BoolOracleTM2OutputsInTime.length_le`, `Turing.BoolOracleTM2ComputableInPolyTime`, `Turing.BoolOracleTM2ComputableInPolyTime.outputBoundPoly`, `Turing.BoolOracleTM2ComputableInPolyTime.length_output_le`, `Computability.OracleComputableInPolyTime`, `Computability.OracleComputableInPolyTime.of_eq`.
- **Function-oracle machines**: `Turing.FuncOracleTM2.Stmt`, `Turing.FuncOracleTM2.stepAux`, `Turing.FuncOracleTM2.step`, `Turing.FuncOracleTM2.Stmt.pushBound`, `Turing.FuncOracleFinTM2`, `Turing.FuncOracleFinTM2.Cfg`, `Turing.FuncOracleFinTM2.step`, `Turing.FuncOracleFinTM2.initList`, `Turing.FuncOracleFinTM2.haltList`, `Turing.FuncOracleFinTM2.stepPushBound`, `Turing.FuncOracleTM2OutputsInTime`, `Turing.FuncOracleTM2OutputsInTime.mono`, `Turing.FuncOracleTM2ComputableInPolyTime`, `Turing.FuncOracleTM2ComputableInPolyTime.outputBoundPoly`, `Turing.FuncOracleTM2ComputableInPolyTime.length_output_le`, `Computability.FuncOracleComputableInPolyTime`, `Computability.FuncOracleComputableInPolyTime.of_eq`.

**Sources**: [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; Papadimitriou 1994, *Computational Complexity*; Sipser 2006, *Introduction to the Theory of Computation*; [Baker, Gill & Solovay 1975](https://doi.org/10.1137/0204037), *Relativizations of the P =? NP question*; [Carneiro 2019](https://arxiv.org/abs/1810.08380), *Formalizing Computability Theory via Partial Recursive Functions*


### Relativized Complexity Classes, Oracle Combinators, and the Polynomial Hierarchy

`PaperLib.Computability.CountingComplexity.OracleClasses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/CountingComplexity/OracleClasses.lean) · 73 public theorems · 33 definitions · 1,492 lines

Flags: 1 formalization caveat

Develops the polynomial-time combinator calculus for decision-oracle and function-oracle multi-stack Turing machines (`OracleComputableInPolyTime`, `FuncOracleComputableInPolyTime`), defines relativized decision classes (`InPOracle`, `InNPOracle`, `InPOracleClass`, `InNPOracleClass`), polynomial-time Turing reductions (`PolyTimeTuringReducible`, `FuncPolyTimeTuringReducible`), and the recursive oracle polynomial hierarchy (`InSigmaP`, `InPiP`, `InPH`, `IsPHHardTuring`), proving composition, pairing, inlining ($\mathrm{P}^{\mathrm{P}^A} = \mathrm{P}^A$, $\mathrm{NP}^{\mathrm{P}^A} = \mathrm{NP}^A$), complement invariance, monotonicity, downward Karp closure, and non-vacuity witnesses.

**Main declarations**

- **Oracle combinators**: `ComputableInPolyTime.{toOracle,toFuncOracle}`, `OracleComputableInPolyTime.{of_oracle_eq,comp,prodMk,singleQuery,inline,comp_not_oracle}`, `OracleComputableInPolyTime.{not,and,or,ite}`, `FuncOracleComputableInPolyTime.{of_oracle_eq,comp,prodMk,singleQuery}`.
- **Relativized classes & $\mathrm{PH}$**: `setOracle`, `langOracle`, `funcOracle`, `InPOracle`, `InNPOracle`, `inNPOracle_iff_le`, `InPOracleClass`, `InNPOracleClass`, `PolyTimeTuringReducible`, `FuncPolyTimeTuringReducible`, `InSigmaP`, `InPiP`, `InPH`, `IsPHHardTuring`.
- **Closure, transfer & witnesses**: `InPOracle.{of_inP,trans,compl,compl_oracle,of_manyOneReducible,inNPOracle}`, `InNPOracle.{compl_oracle,of_inPOracle_oracle,of_inP,of_inNP,of_manyOneReducible}`, `PolyTimeTuringReducible.{of_manyOneReducible,trans}`, `IsPHHardTuring.{of_turingReducible,of_manyOneReducible}`, `inSigmaP_one_iff_inNP`, `inSigmaP_mono`, `inSigmaP_of_manyOneReducible`, `inPH_of_manyOneReducible`, `inPOracle_self`, `inSigmaP_zero_empty`, `inPH_empty`, `exists_inPOracle_witness`.

**Sources**: [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; Papadimitriou 1994, *Computational Complexity*; [Goldreich 2008](https://doi.org/10.1017/cbo9780511804106), *Computational Complexity: A Conceptual Perspective*; [Baker, Gill & Solovay 1975](https://doi.org/10.1137/0204037), *Relativizations of the P =? NP question*; [Stockmeyer 1976](https://doi.org/10.1016/0304-3975(76)90061-x), *The polynomial-time hierarchy*; [Stockmeyer & Meyer 1973](https://zbmath.org/0359.68050), *Word problems requiring exponential time: Preliminary report*


### Deterministic Query-Transcript Verification for Oracle Turing Machines

`PaperLib.Computability.CountingComplexity.OracleTranscript` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/CountingComplexity/OracleTranscript.lean) · 27 public theorems · 36 definitions · 1,484 lines

Flags: 3 formalization caveats

Establishes deterministic query-transcript verification for polynomial-time decision-oracle multi-stack Turing machines (`Turing.BoolOracleFinTM2`). Every machine is normalized to an atomic normal form executing at most one stack or oracle operation per step, and a fixed-width binary transcript format packs the claimed output bit together with `Q(n)` fixed-width slots encoding `(active, answer, boundedQuery)`. A deterministic polynomial-time verifier reconstructs the query stream and simulates the atomic machine step-by-step against the transcript without oracle access.

**Main declarations**

- **Fixed-width transcript layout**: `Computability.firstTrueIndex`, `Computability.transcriptSlotWidth`, `Computability.transcriptLength`, `Computability.encodeBoundedQuery`, `Computability.decodeBoundedQuery`, `Computability.encodeTranscriptSlot`, `Computability.encodeTranscript`, `Computability.extractTranscriptOut`, `Computability.extractTranscriptActive`, `Computability.extractTranscriptAns`, `Computability.extractTranscriptQuery`.
- **Polynomial-time extractors & verification**: `Computability.computableInPolyTime_extractTranscriptOut`, `Computability.computableInPolyTime_extractTranscriptActive`, `Computability.computableInPolyTime_extractTranscriptAns`, `Computability.computableInPolyTime_extractTranscriptQuery`, `Computability.exists_transcript_verifier`, `Computability.exists_bool_transcript_verifier`.

**Sources**: [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; Papadimitriou 1994, *Computational Complexity*; [Goldreich 2008](https://doi.org/10.1017/cbo9780511804106), *Computational Complexity: A Conceptual Perspective*; [Stockmeyer 1976](https://doi.org/10.1016/0304-3975(76)90061-x), *The polynomial-time hierarchy*


### Parsimonious Reduction `#1-in-3SAT → Covering #3DM` and Full Chain

`PaperLib.Computability.CountingComplexity.Parsimonious3DM` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/CountingComplexity/Parsimonious3DM.lean) · 14 public theorems · 15 definitions · 1,009 lines

Formalizes the parsimonious reduction `oneInThreeSATToThreeDM` from `#1-in-3SAT` to covering `#3DM` (`ThreeDMHypergraph.Covers`) and composes it with `ParsimoniousSAT` to obtain the parsimonious polynomial-time chain `#CircuitSAT → #1-in-3SAT → Covering #3DM`.

**Main declarations**

- **Step 2 (`#1-in-3SAT → Covering #3DM`)**: `equiv3DM`, `is3DMEdgePred`, `oneInThreeSATToThreeDM`, `oneInThreeSATToThreeDM_k`, `oneInThreeSATToThreeDM_k_pos`, `oneInThreeSATToThreeDM_covers`, `countThreeDM_oneInThreeSATToThreeDM`, `computableInPolyTime_oneInThreeSATToThreeDM`.
- **Composed chain & witnesses**: `circuitSATToThreeDM`, `circuitSATToThreeDM_k`, `circuitSATToThreeDM_k_pos`, `circuitSATToThreeDM_covers`, `countThreeDM_circuitSATToThreeDM`, `computableInPolyTime_circuitSATToThreeDM`, `idCircuitSATWitness`, `orCircuitSATWitness`, `idCircuitSATWitness_counts`, `orCircuitSATWitness_counts`.

**Sources**: [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; Papadimitriou 1994, *Computational Complexity*; [Karp 2009](https://doi.org/10.1007/978-3-540-68279-0_8), *Reducibility Among Combinatorial Problems*; [Valiant 1979](https://doi.org/10.1137/0208032), *The Complexity of Enumeration and Reliability Problems*


### Parsimonious Cook--Levin Theorem (`#P → #CircuitSAT → Covering #3DM`)

`PaperLib.Computability.CountingComplexity.ParsimoniousCookLevin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/CountingComplexity/ParsimoniousCookLevin.lean) · 4 public theorems · 0 definitions · 801 lines

Proves polynomial-time computability of the straight-line micro-machine circuit compiler (`computableInPolyTime_microSimCircuit`) and combines it with the parsimonious reduction chain `#CircuitSAT → #1-in-3SAT → Covering #3DM` to establish the parsimonious Cook--Levin completeness theorems for `#CircuitSAT`, `#3DM`, and covering `#3DM`.

**Main declarations**

- **Polynomial-time circuit compilation**: `computableInPolyTime_microSimCircuit`.
- **Parsimonious Cook--Levin theorems**: `inSharpP_parsimoniousReducible_circuitSAT`, `inSharpP_parsimoniousReducible_threeDM`, `inSharpP_parsimoniousReducible_covering_threeDM`.

**Sources**: [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; Papadimitriou 1994, *Computational Complexity*; [Goldreich 2008](https://doi.org/10.1017/cbo9780511804106), *Computational Complexity: A Conceptual Perspective*; [Cook 1971](https://doi.org/10.1145/800157.805047), *The Complexity of Theorem-Proving Procedures*; [Levin 1973](https://zbmath.org/?q=an:0313.02026), *Universal problems of full search*; [Simon 1977](https://zbmath.org/?q=an:0364.68066), *On the difference between one and many*; [Valiant 1979](https://doi.org/10.1016/0304-3975(79)90044-6), *The Complexity of Computing the Permanent*; [Valiant 1979](https://doi.org/10.1137/0208032), *The Complexity of Enumeration and Reliability Problems*; [Karp 2009](https://doi.org/10.1007/978-3-540-68279-0_8), *Reducibility Among Combinatorial Problems*


### Direct Parsimonious Reduction `#CircuitSAT → #1-in-3SAT`

`PaperLib.Computability.CountingComplexity.ParsimoniousSAT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/CountingComplexity/ParsimoniousSAT.lean) · 8 public theorems · 13 definitions · 622 lines

Formalizes a direct parsimonious polynomial-time reduction `circuitSATToOneInThreeSAT` from `#CircuitSAT` to `#1-in-3SAT` using three auxiliary variables and three exact-1-in-3 clauses per De Morgan gate (`gateOneInThreeClauses`), together with the concrete counterexample (`schaeferGadget_not_parsimonious`) showing that Schaefer's 3-clause gadget is not parsimonious.

**Main declarations**

- **Direct reduction `#CircuitSAT → #1-in-3SAT`**: `negLit`, `wireToLit`, `gateOneInThreeClauses`, `circuitSATToOneInThreeSAT`, `countOneInThreeSAT_circuitSATToOneInThreeSAT`, `computableInPolyTime_circuitSATToOneInThreeSAT`.
- **Non-parsimoniousness of Schaefer's gadget**: `schaeferGadgetClauses`, `schaeferGadget_not_parsimonious`.

**Sources**: [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; Papadimitriou 1994, *Computational Complexity*; [Schaefer 1978](https://doi.org/10.1145/800133.804350), *The complexity of satisfiability problems*; [Valiant 1979](https://doi.org/10.1137/0208032), *The Complexity of Enumeration and Reliability Problems*


### Stockmeyer's Theorem and the Alternating Quantifier Polynomial Hierarchy

`PaperLib.Computability.CountingComplexity.Stockmeyer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/CountingComplexity/Stockmeyer.lean) · 19 public theorems · 18 definitions · 1,291 lines

Formalizes the alternating bounded-quantifier characterization of the polynomial hierarchy (`Computability.InSigmaPAlt`, `Computability.InPiPAlt`), proves its closure and structural properties (downward Karp closure, monotonicity, Boolean closure, bounded-length witness equivalence, existential witness absorption, bounded universal Skolemization via fixed-width bit-slices, and alphabet-to-binary pushforward via step-clocked `FinTM2` simulation), and establishes Stockmeyer's equivalence theorem between the recursive oracle hierarchy (`InSigmaP`, `InPiP`) and the alternating quantifier hierarchy (`InSigmaPAlt`, `InPiPAlt`), together with second-level bridges to `InSigma2P` and $\mathrm{NP}^{\mathrm{coNP}}$.

**Main declarations**

- **Alternating polynomial hierarchy**: `Computability.InSigmaPAlt`, `Computability.inSigmaPAlt_zero`, `Computability.inSigmaPAlt_succ`, `Computability.InPiPAlt`, `Computability.inPiPAlt_def`, `Computability.inPiPAlt_iff`.
- **Closure & structural theorems**: `Computability.InSigmaPAlt.of_manyOneReducible`, `Computability.InSigmaPAlt.of_inP`, `Computability.InSigmaPAlt.mono`, `Computability.InSigmaPAlt.and`, `Computability.InSigmaPAlt.or`, `Computability.inSigmaPAlt_iff_le`, `Computability.InSigmaPAlt.exists_bits`, `Computability.InSigmaPAlt.forall_lt`, `Computability.InP.exists_bool_pushforward`, `Computability.InSigmaPAlt.exists_bool_pushforward`.
- **Stockmeyer's theorem, bridges & witness**: `Computability.inSigmaP_iff_inSigmaPAlt`, `Computability.inPiP_iff_inPiPAlt`, `Computability.inSigmaP_two_iff_inSigma2P`, `Computability.inNPOracleClass_coNP_iff_inSigmaP_two`, `Computability.exists_inSigmaPAlt_witness`.

**Sources**: [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; Papadimitriou 1994, *Computational Complexity*; Sipser 2006, *Introduction to the Theory of Computation*; [Stockmeyer 1976](https://doi.org/10.1016/0304-3975(76)90061-x), *The polynomial-time hierarchy*; [Chandra, Kozen & Stockmeyer 1981](https://doi.org/10.1145/322234.322243), *Alternation*


### Toda's Part 1, Modulus-Amplifying Polynomials, and Tarui's Theorem

`PaperLib.Computability.CountingComplexity.Tarui` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/CountingComplexity/Tarui.lean) · 29 public theorems · 19 definitions · 1,481 lines

Flags: 2 formalization caveats

This module proves Toda's randomized parity inclusion ($\mathrm{PH} \subseteq \mathrm{BP}\cdot\oplus\mathrm{P}$), develops Toda's modulus-amplifying polynomial $P(y) = 3 y^4 + 4 y^3$ and the closure of `#P` under $O(\log n)$-fold iteration of $P$ via breadth-first 4-ary witness trees, constructs the `#P` representation of MSB-first binary values `valMSB` and a polynomial-time binary pair codec, and establishes **Tarui's theorem** ($\mathrm{PH} \subseteq \mathrm{NP}^{\mathrm{C}_{=}\mathrm{P}}$) together with its collapse corollary ($\mathrm{C}_{=}\mathrm{P} \subseteq \mathrm{coNP} \implies \mathrm{PH} = \Sigma_2^{\mathrm{p}}$). All results are proved under standard Lean axioms.

**Main declarations**

- **Toda Part 1**: `Computability.inSigmaPAlt_hasBPOddP`, `Computability.inPH_hasBPOddP`.
- **Modulus amplification**: `Computability.todaPoly`, `Computability.todaPoly_def`, `Computability.todaPoly_zero`, `Computability.todaPoly_dvd_of_dvd`, `Computability.todaPoly_succ_dvd_of_succ_dvd`, `Computability.todaPoly_iter_even`, `Computability.todaPoly_iter_odd`, `Computability.exists_toda_sharpP_witness`.
- **Binary values & pair codec**: `Computability.valMSB`, `Computability.valMSB_def`, `Computability.valMSB_nil`, `Computability.valMSB_cons`, `Computability.valMSB_append`, `Computability.valMSB_replicate_false`, `Computability.valMSB_append_replicate_false`, `Computability.valMSB_lt_two_pow`, `Computability.exists_valMSB_eq`, `Computability.valMSB_div_pow_mod_two`, `Computability.valMSB_inj_of_length_eq`, `Computability.inSharpP_valMSB`, `Computability.encPairBool`, `Computability.encPairBool_def`, `Computability.decPairBoolFst`, `Computability.decPairBoolSnd`, `Computability.decPairBoolFst_encPairBool`, `Computability.decPairBoolSnd_encPairBool`, `Computability.computableInPolyTime_encPairBool`, `Computability.computableInPolyTime_decPairBoolFst`, `Computability.computableInPolyTime_decPairBoolSnd`.
- **Tarui's theorem, collapse & witness**: `Computability.inPH_inNPOracleClass_CeqP`, `Computability.inPH_iff_inSigmaP_two_of_ceqP_sub_coNP`, `Computability.exists_tarui_witness`.

**Sources**: [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; [Hemaspaandra & Ogihara 2002](https://zbmath.org/?q=an:0993.68042), *The Complexity Theory Companion*; [Goldreich 2008](https://doi.org/10.1017/cbo9780511804106), *Computational Complexity: A Conceptual Perspective*; [Toda 1991](https://doi.org/10.1137/0220053), *PP is as hard as the polynomial-time hierarchy*; [Tarui 1993](https://doi.org/10.1016/0304-3975(93)90214-e), *Probabilistic polynomials, AC^0 functions and the polynomial-time hierarchy*; [Toda & Ogiwara 1992](https://doi.org/10.1137/0221023), *Counting classes are at least as hard as the polynomial-time hierarchy*


### Toda's Theorem and $\mathrm{PP}$-Hardness Transfer

`PaperLib.Computability.CountingComplexity.Toda` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/CountingComplexity/Toda.lean) · 6 public theorems · 12 definitions · 1,093 lines

This module develops a bounded unary iteration combinator for polynomial-time decision-oracle multi-stack Turing machines (`Computability.OracleComputableInPolyTime.iterate_unary`), applies it to perform binary search against a $\mathrm{PP}$ oracle over the modulus-amplified $\#\mathrm{P}$ witness from `Tarui.lean` to prove **Toda's theorem** ($\mathrm{PH} \subseteq \mathrm{P}^{\mathrm{PP}}$), and derives the $\mathrm{PP}$-hardness to $\mathrm{PH}$-Turing-hardness transfer theorems (both for universal $\mathrm{PP}$-hardness over injective binary encodings and for same-encoding $\mathrm{PP}$-hardness over bijective binary encodings, including `id`). All results are proved strictly under standard Lean axioms.

**Main declarations**

- **Oracle iteration combinator**: `Computability.OracleComputableInPolyTime.iterate_unary`.
- **Toda's theorem**: `Computability.inPH_inPOracleClass_PP`.
- **Hardness transfer**: `Computability.isUniversalPPHard_isPHHardTuring`, `Computability.isPPHard_isPHHardTuring`, `Computability.isPPHard_id_isPHHardTuring`.
- **Non-vacuity witness**: `Computability.exists_toda_witness`.

**Sources**: [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; Papadimitriou 1994, *Computational Complexity*; [Hemaspaandra & Ogihara 2002](https://zbmath.org/?q=an:0993.68042), *The Complexity Theory Companion*; [Toda 1991](https://doi.org/10.1137/0220053), *PP is as hard as the polynomial-time hierarchy*


### The Valiant--Vazirani Isolation Lemma over $\mathbb{F}_2$

`PaperLib.Computability.CountingComplexity.ValiantVazirani` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/CountingComplexity/ValiantVazirani.lean) · 6 public theorems · 3 definitions · 346 lines

This module establishes the combinatorial Valiant--Vazirani isolation theorem over $\mathbb{F}_2$ via pairwise-independent affine linear hash families:

- **Affine $\mathbb{F}_2$-linear hashes**: `Computability.boolDot` and `Computability.affineHashEval`, with unapplied definitional lemmas `Computability.boolDot_def` and `Computability.affineHashEval_def`.
- **Exact uniformity and pairwise independence**: `Computability.affineHashEval_uniform` and `Computability.affineHashEval_pairwise`.
- **Quantitative and existential $1/8$-isolation**: `Computability.valiantVazirani_isolation` and `Computability.valiantVazirani_isolation_exists`.

**Main declarations**

- `Computability.boolDot`, `Computability.boolDot_def`
- `Computability.affineHashEval`, `Computability.affineHashEval_def`
- `Computability.affineHashEval_uniform`, `Computability.affineHashEval_pairwise`
- `Computability.valiantVazirani_isolation`, `Computability.valiantVazirani_isolation_exists`

**Sources**: [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; [Goldreich 2008](https://doi.org/10.1017/cbo9780511804106), *Computational Complexity: A Conceptual Perspective*; [Hemaspaandra & Ogihara 2002](https://zbmath.org/?q=an:0993.68042), *The Complexity Theory Companion*; [Valiant & Vazirani 1986](https://doi.org/10.1016/0304-3975(86)90135-0), *NP is as easy as detecting unique solutions*


