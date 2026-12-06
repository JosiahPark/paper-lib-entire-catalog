# Buchi

Area `PaperLib.ModelTheory.Buchi` of DeepMind's PaperLib: 12 modules, 687 public theorems, 248 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Automata` | 56 | Base-`p` Automata, Recognizability, and Iterated-Exponential Bounds for Büchi Arithmetic |
| `AutomaticDefinability` | 21 | Constructive Büchi Definability of $b$-Automatic Sequences |
| `Decidability` | 16 | Synchronous Büchi Automaton Compiler and Decidability of Büchi Arithmetic |
| `DecidabilityExt` | 29 | Büchi–Bruyère Decidability of Base-`p` Büchi Arithmetic |
| `Definability` | 73 | Definability, the Büchi–Bruyère Theorem, and Haase–Różycki $\exists\forall$-Normal Form |
| `Exponent` | 44 | Undecidability of Büchi Exponent Arithmetic |
| `IntArithmetic` | 73 | Integer Büchi Arithmetic: Power Valuation, Language, and Standard Structures |
| `IntDecidability` | 9 | Effective Translation and Decidability of Integer Büchi Arithmetic |
| `IntDefinability` | 79 | Definable Arithmetic Combinators and Gödel-Code Closure in Integer Büchi Arithmetic |
| `IntTranslation` | 19 | Difference-Pair Translation of Integer Büchi Arithmetic and Effective Variable Lifting |
| `Language` | 136 | Büchi Arithmetic Language, Power-Valuation Function, and Non-Isolation Persistence |
| `TableDFA` | 132 | Executable Transition-Table DFAs (`TableDFA`) and Primitive-Recursive Closure |

### Base-`p` Automata, Recognizability, and Iterated-Exponential Bounds for Büchi Arithmetic

`PaperLib.ModelTheory.Buchi.Automata` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Buchi/Automata.lean) · 56 public theorems · 20 definitions · 1,315 lines

This module develops base-`p` finite-word digit encodings and `p`-recognizability for relations on `ℕ`, DFA projection and implication product constructions, explicit at-most-3-state atomic DFAs for Büchi arithmetic `(0, S, +, V_p)`, and the effective translation from bounded Büchi formulas to finite-state DFAs with an iterated-exponential state bound and existential witness bound.

**Main declarations**

- `Nat.evalDigitsWord`, `Nat.evalDigitsWord_def`, `Nat.evalDigitsWord_nil`, `Nat.evalDigitsWord_cons`, `Nat.evalDigitsWord_append`, `Nat.evalDigitsWord_lt_pow`, `Nat.exists_evalDigitsWord_eq_of_lt_pow`, `Nat.evalDigitsWord_append_replicate_zero`: least-significant-digit-first evaluation of `List (Fin p)`.
- `Nat.evalTupleWord`, `Nat.evalTupleWord_def`, `Nat.evalTupleWord_nil`, `Nat.evalTupleWord_cons`, `Nat.evalTupleWord_append`, `Nat.evalTupleWord_lt_pow`, `Nat.exists_evalTupleWord_eq_of_forall_lt_pow`, `Nat.evalTupleWord_map`, `Nat.evalTupleWord_append_replicate_zero`: tuple decoding of `List (Fin k → Fin p)`.
- `Nat.digitsWord`, `Nat.digitsWord_def`, `Nat.digitsWord_zero`, `Nat.evalDigitsWord_digitsWord`, `Nat.length_digitsWord_le_iff`: canonical base-`p` digit words.
- `Nat.buchiLanguage`, `Nat.buchiLanguage_def`, `Nat.mem_buchiLanguage_iff`, `Nat.IsPRecognizable`, `Nat.isPRecognizable_def`, `Nat.isPRecognizable_iff`, `Nat.isPRecognizable_iff_exists_nfa`: Büchi languages and `p`-recognizability via DFAs and NFAs.
- `DFA.exists_short_accepts`, `DFA.projectLastNFA`, `DFA.projectLast`, `DFA.projectLast_def`, `DFA.mem_projectLast_accepts_iff`, `DFA.projectLastTwoNFA`, `DFA.projectLastTwo`, `DFA.projectLastTwo_def`, `DFA.mem_projectLastTwo_accepts_iff`, `DFA.impProd`, `DFA.impProd_def`, `DFA.impProd_accepts`: short accepted words, existential coordinate projection with trailing-zero closure, and implication product automata.
- `FirstOrder.Buchi.eqDFA`, `FirstOrder.Buchi.eqDFA_accepts`, `FirstOrder.Buchi.zeroDFA`, `FirstOrder.Buchi.zeroDFA_accepts`, `FirstOrder.Buchi.succDFA`, `FirstOrder.Buchi.succDFA_accepts`, `FirstOrder.Buchi.addDFA`, `FirstOrder.Buchi.addDFA_accepts`, `FirstOrder.Buchi.vpDFA`, `FirstOrder.Buchi.vpDFA_accepts`: explicit at-most-3-state atomic DFAs.
- `FirstOrder.Buchi.termDFAStates`, `FirstOrder.Buchi.instFintypeTermDFAStates`, `FirstOrder.Buchi.unaryTermDFA`, `FirstOrder.Buchi.termDFA`, `FirstOrder.Buchi.termDFA_accepts`, `FirstOrder.Buchi.four_mul_card_termDFAStates_le`, `FirstOrder.Buchi.formulaDFAStates`, `FirstOrder.Buchi.instFintypeFormulaDFAStates`, `FirstOrder.Buchi.formulaDFA`, `FirstOrder.Buchi.formulaDFA_accepts`, `FirstOrder.Buchi.four_mul_card_formulaDFAStates_le`, `FirstOrder.Buchi.isPRecognizable_realize`, `FirstOrder.Buchi.exists_le_pow_iterate_of_realize_ex`: effective term and formula DFAs, iterated-exponential state bounds, and bounded existential witnesses.

**Literature-linked results**

- *theorem, exact match* — Every relation definable in base-p Büchi arithmetic (N, 0, S, +, V_p) is p-recognizable by an explicit finite-state DFA with iterated-exponential state and witness bounds. (9 declarations; Büchi 1960; Bruyère, Hansel, Michaux & Villemaire 1994; Allouche & Shallit 2003)

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Shallit 2022](https://doi.org/10.1017/9781108775267), *The Logical Approach to Automatic Sequences*; [Bruyère, Hansel, Michaux & Villemaire 1994](https://doi.org/10.36045/bbms/1103408547), *Logic and {$p$}-recognizable sets of integers*; [Büchi 1960](https://doi.org/10.1002/malq.19600060105), *Weak Second‐Order Arithmetic and Finite Automata*


### Constructive Büchi Definability of $b$-Automatic Sequences

`PaperLib.ModelTheory.Buchi.AutomaticDefinability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Buchi/AutomaticDefinability.lean) · 21 public theorems · 24 definitions · 970 lines

This module formalizes the constructive Bruyère–Hansel–Michaux–Villemaire correspondence between effective finite automata with output (`FirstOrder.Buchi.FinDFAO`) and first-order formulas in Büchi arithmetic $\langle \mathbb{N}, 0, S, +, V_b \rangle$ ($b \ge 2$) over `FirstOrder.Language.buchi`:

1. **Effective `FinDFAO` wrapper (`FinDFAO`)**: thin wrapper pairing `FinDFA (Fin b)` with a state output map `Fin dfa.stateCount → Δ`, embedding into `TauCeti.DFAO`, characterizing `TauCeti.IsAutomatic b`, and inheriting a canonical `Primcodable` instance via `FinDFA.equivTableCode`.
2. **Power and run-encoding formulas (`isPowFormula`, `digitFormula`, `digitFormulaAt`)**: first-order definitions of base-$b$ powers and accepting automaton runs built from `FirstOrder.Buchi.digitEqFormula`, `FirstOrder.Buchi.ltUnivFormula`, `FirstOrder.Buchi.leFormula`, and `FirstOrder.Language.BoundedFormula.exsN`, with soundness and completeness theorems `realize_digitFormula_iff` and `realize_digitFormulaAt_iff`.
3. **Effective Gödel coding (`computable_encodeBoundedFormula_digitFormula`, `computable_encodeBoundedFormula_digitFormulaAt`)**: computable (primitive recursive) synthesis of Gödel codes of `digitFormula` and `digitFormulaAt` directly from `FinDFAO b ℕ` table codes.

**Main declarations**

- `FirstOrder.Buchi.FinDFAO`, `FirstOrder.Buchi.FinDFAO.toDFAO`, `FirstOrder.Buchi.FinDFAO.toSeq`, `FirstOrder.Buchi.FinDFAO.equivFinDFAList`, `FirstOrder.Buchi.FinDFAO.instPrimcodable`, `FirstOrder.Buchi.FinDFAO.isAutomatic_toSeq`, `FirstOrder.Buchi.isAutomatic_iff_exists_finDFAO`.
- `FirstOrder.Buchi.isPowFormula`, `FirstOrder.Buchi.isPowFormula_def`, `FirstOrder.Buchi.realize_isPowFormula_iff`.
- `FirstOrder.Buchi.digitFormula`, `FirstOrder.Buchi.digitFormulaAt`, `FirstOrder.Buchi.digitFormulaAt_def`, `FirstOrder.Buchi.realize_digitFormula_iff`, `FirstOrder.Buchi.realize_digitFormulaAt_iff`.
- `FirstOrder.Buchi.computable_encodeBoundedFormula_digitFormula`, `FirstOrder.Buchi.computable_encodeBoundedFormula_digitFormulaAt`.
- Concrete witnesses: `FirstOrder.Buchi.realize_digitFormulaAt_const_one`, `FirstOrder.Buchi.not_realize_digitFormulaAt_const_zero`, `FirstOrder.Buchi.realize_digitFormulaAt_parity_three`.

**Literature-linked results**

- *theorem, exact match* — Constructive first-order definability in (N, 0, S, +, V_b) of every b-automatic sequence, with primitive-recursive synthesis of formula Gödel codes from DFAO tables. (7 declarations; Bruyère, Hansel, Michaux & Villemaire 1994; Allouche & Shallit 2003; Shallit 2022)

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Shallit 2022](https://doi.org/10.1017/9781108775267), *The Logical Approach to Automatic Sequences*; [Bruyère, Hansel, Michaux & Villemaire 1994](https://doi.org/10.36045/bbms/1103408547), *Logic and {$p$}-recognizable sets of integers*


### Synchronous Büchi Automaton Compiler and Decidability of Büchi Arithmetic

`PaperLib.ModelTheory.Buchi.Decidability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Buchi/Decidability.lean) · 16 public theorems · 37 definitions · 1,439 lines

Flags: 2 formalization caveats

Formalizes Büchi's automaton-based decidability theorem for the complete first-order theory `FirstOrder.Buchi.buchiTheory b` of $\langle \mathbb{N}, 0, S, +, V_b \rangle$ ($b \ge 2$) over `FirstOrder.Language.buchi`:

1. Positional base-$b$ digit extraction (`Nat.ofDigits_div_pow_mod`), fixed-length injectivity, and global surjectivity of `Nat.evalTupleWord`.
2. Explicit `ComputableLanguage Language.buchi` instance (`0 ↦ 0, S ↦ 1, + ↦ 2, V_b ↦ 3`).
3. Trailing-zero-invariant synchronous `FinDFA` formula compiler (`compileFormula`, `evalBool_compileFormula_iff`) recognizing `Nat.evalTupleWord b W` satisfying `φ`.
4. Primitive recursive compilation on Gödel codes yielding computable sentence decision procedures (`decideSentenceCode`, `decideSentence`, `computable_decideSentenceCode`, `computable_decideSentence`, `computablePred_realize_sentence`) and decidability of `buchiTheory b` (`isDecidable_buchiTheory`).

**Main declarations**

- `Nat.ofDigits_div_pow_mod`, `Nat.eq_of_evalTupleWord_eq_of_length_eq`, `Nat.exists_evalTupleWord_eq`
- `FirstOrder.Language.instComputableLanguageBuchi`, `FirstOrder.Language.encodeFunc_buchiZero`, `FirstOrder.Language.encodeFunc_buchiSucc`, `FirstOrder.Language.encodeFunc_buchiAdd`, `FirstOrder.Language.encodeFunc_buchiVp`
- `FirstOrder.Buchi.compileFormula`, `FirstOrder.Buchi.evalBool_compileFormula_iff`, `FirstOrder.Buchi.decideSentenceCode`, `FirstOrder.Buchi.decideSentence`, `FirstOrder.Buchi.decideSentence_def`, `FirstOrder.Buchi.decideSentence_eq_true_iff`, `FirstOrder.Buchi.computable_decideSentenceCode`, `FirstOrder.Buchi.computable_decideSentence`, `FirstOrder.Buchi.computablePred_realize_sentence`, `FirstOrder.Buchi.isDecidable_buchiTheory`, `FirstOrder.Buchi.decideSentence_two_vp_four`, `FirstOrder.Buchi.decideSentence_two_vp_false_example`

**Literature-linked results**

- *theorem, exact match* — Büchi–Bruyère decidability of the complete first-order theory of (N, 0, S, +, V_b) for every integer base b >= 2 via synchronous finite automata. (6 declarations; Büchi 1960; Bruyère, Hansel, Michaux & Villemaire 1994; Allouche & Shallit 2003)

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Shallit 2022](https://doi.org/10.1017/9781108775267), *The Logical Approach to Automatic Sequences*; [Büchi 1960](https://doi.org/10.1002/malq.19600060105), *Weak Second‐Order Arithmetic and Finite Automata*; [Bruyère, Hansel, Michaux & Villemaire 1994](https://doi.org/10.36045/bbms/1103408547), *Logic and {$p$}-recognizable sets of integers*


### Büchi–Bruyère Decidability of Base-`p` Büchi Arithmetic

`PaperLib.ModelTheory.Buchi.DecidabilityExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Buchi/DecidabilityExt.lean) · 29 public theorems · 11 definitions · 1,018 lines

Flags: 1 formalization caveat

This module registers a `ComputableLanguage` instance on `FirstOrder.Language.buchi`, compiles terms and bounded formulas directly to executable `TableDFA`s (`termTableDFA`, `formulaTableDFA`) and via well-founded strong recursion on Gödel codes (`compileBuchiCode`, `evalBuchiSentenceCode`), and establishes Büchi–Bruyère decidability of base-`p` Büchi arithmetic `buchiTheory p` (`buchiTheory_isDecidable`) for every integer `p ≥ 2` under standard Lean axioms, together with general decidability of computable families of Büchi sentences (`computablePred_realize_of_computable`) and concrete evaluation witnesses.

**Main declarations**

- `FirstOrder.Language.instComputableLanguageBuchi`, `FirstOrder.Language.encodeFunc_buchi_zero`, `FirstOrder.Language.encodeFunc_buchi_succ`, `FirstOrder.Language.encodeFunc_buchi_add`, `FirstOrder.Language.encodeFunc_buchi_vp`: computable Gödel encoding of the signature `(0, S, +, V_p)` of `Language.buchi`.
- `FirstOrder.Buchi.termTableDFA`, `FirstOrder.Buchi.valid_termTableDFA`, `FirstOrder.Buchi.accepts_termTableDFA`: direct compilation of Büchi terms to valid `TableDFA`s recognizing their graphs.
- `FirstOrder.Buchi.formulaTableDFA`, `FirstOrder.Buchi.valid_formulaTableDFA`, `FirstOrder.Buchi.accepts_formulaTableDFA`, `FirstOrder.Buchi.acceptsEmpty_formulaTableDFA_iff`: direct compilation of Büchi bounded formulas to valid `TableDFA`s and empty-word sentence acceptance equivalence.
- `FirstOrder.Buchi.compileBuchiCode`, `FirstOrder.Buchi.computable_compileBuchiCode`, `FirstOrder.Buchi.compileBuchiCode_encodeTerm`, `FirstOrder.Buchi.compileBuchiCode_encodeBoundedFormula`: computable Gödel-code compiler via paired recursion `Nat.pair (k + c) c`.
- `FirstOrder.Buchi.evalBuchiSentenceCode`, `FirstOrder.Buchi.evalBuchiSentenceCode_def`, `FirstOrder.Buchi.computable_evalBuchiSentenceCode`, `FirstOrder.Buchi.evalBuchiSentenceCode_encodeSentence`, `FirstOrder.Buchi.buchiTheory_isDecidable`, `FirstOrder.Buchi.computablePred_realize_of_computable`: computable sentence truth evaluator, Büchi–Bruyère decidability of `buchiTheory p` (`p ≥ 2`), and concrete witnesses.

**Literature-linked results**

- *theorem, exact match* — Correctness of TableDFA compilation and decidability of base-p Büchi arithmetic buchiTheory p and computably indexed sentence families for p >= 2. (9 declarations; Büchi 1960; Bruyère, Hansel, Michaux & Villemaire 1994; Allouche & Shallit 2003)

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Shallit 2022](https://doi.org/10.1017/9781108775267), *The Logical Approach to Automatic Sequences*; [Bruyère, Hansel, Michaux & Villemaire 1994](https://doi.org/10.36045/bbms/1103408547), *Logic and {$p$}-recognizable sets of integers*; [Büchi 1960](https://doi.org/10.1002/malq.19600060105), *Weak Second‐Order Arithmetic and Finite Automata*


### Definability, the Büchi–Bruyère Theorem, and Haase–Różycki $\exists\forall$-Normal Form

`PaperLib.ModelTheory.Buchi.Definability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Buchi/Definability.lean) · 73 public theorems · 18 definitions · 1,407 lines

Syntactic $\exists\forall$ formulas (`IsExistsForall`) and `IsUniversal` closure combinators (`universalInf`, `universalSup`, `universalConjFin`, `universalDisjFin`), Haase–Różycki's universal base-$p$ digit-extraction encoding of DFAs (`digitEqFormula`, `dfaExistsForallFormula`), parameter elimination and the Büchi–Bruyère theorem, Haase–Różycki $\exists\forall$ normal form for base-$p$ Büchi arithmetic, and concrete positive/negative witnesses.

**Main declarations**

- `FirstOrder.Language.BoundedFormula.IsExistsForall`, `isExistsForall_def`, `isExistsForall_iff`, `isExistsForall_ex_iff`, `exsN`, `realize_exsN`, `universalInf`, `universalSup`, `universalConjFin`, `universalDisjFin`: $\exists\forall$ formulas and `IsUniversal` combinators.
- `FirstOrder.Buchi.ltUnivFormula`, `FirstOrder.Buchi.leUnivFormula`, `FirstOrder.Buchi.digitEqFormula`, `FirstOrder.Buchi.realize_digitEqFormula_buchiStructureNat`, `FirstOrder.Buchi.notDigitEqFormula`, `FirstOrder.Buchi.dfaExistsForallFormula`, `FirstOrder.Buchi.isExistsForall_dfaExistsForallFormula`, `FirstOrder.Buchi.realize_dfaExistsForallFormula`, `FirstOrder.Buchi.mem_iff_realize_dfaExistsForallFormula`: universal digit-extraction and $\exists\forall$ formula encoding of finite-state DFAs.
- `FirstOrder.Buchi.definable_buchi_iff_definable_empty`, `FirstOrder.Buchi.definable_buchi_empty_iff_isPRecognizable`, `FirstOrder.Buchi.definable_buchi_iff_isPRecognizable`, `FirstOrder.Buchi.definable₁_buchi_iff_isPRecognizable`: parameter elimination and the Büchi–Bruyère theorem.
- `FirstOrder.Buchi.exists_isExistsForall_equiv_buchi`, `FirstOrder.Buchi.buchiTheory_entails_existsForall_iff`, `FirstOrder.Buchi.exists_isExistsForall_sentence_buchiTheory`: Haase–Różycki $\exists\forall$ normal form for Büchi arithmetic.
- Concrete witnesses: `isExistsForall_ex_all_witness`, `not_isExistsForall_all_ex_witness`, `realize_digitEqFormula_two_five_four_one`, `not_realize_digitEqFormula_two_five_four_zero`, `realize_dfaExistsForallFormula_vpDFA_three_six_three`, `isPRecognizable_powers_set`, `definable_buchi_powers`, `not_isPRecognizable_pow_graph`, `not_definable_buchi_pow_graph`.

**Literature-linked results**

- *theorem, exact match* — Büchi–Bruyère theorem equating first-order definability in (N, 0, S, +, V_p) (with or without parameters) with base-p finite-automaton recognizability, and undefinability of the graph of p^x. (7 declarations; Bruyère, Hansel, Michaux & Villemaire 1994; Allouche & Shallit 2003)
- *theorem, exact match* — Haase–Różycki normal form proving that every formula of base-p Büchi arithmetic is equivalent in (N, 0, S, +, V_p) to a Sigma_2 (exists-forall) formula. (8 declarations; Haase & Różycki 2021)

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Shallit 2022](https://doi.org/10.1017/9781108775267), *The Logical Approach to Automatic Sequences*; [Haase & Różycki 2021](https://doi.org/10.1007/978-3-030-71995-1_16), *On the Expressiveness of Büchi Arithmetic*; [Bruyère, Hansel, Michaux & Villemaire 1994](https://doi.org/10.36045/bbms/1103408547), *Logic and {$p$}-recognizable sets of integers*


### Undecidability of Büchi Exponent Arithmetic

`PaperLib.ModelTheory.Buchi.Exponent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Buchi/Exponent.lean) · 44 public theorems · 11 definitions · 1,030 lines

Flags: 2 formalization caveats

Formalizes the undecidability of the first-order theory of $\langle \mathbb{N}, 0, S, +, v_b \rangle$ over `FirstOrder.Language.buchi` for every integer base $b \ge 2$, where the base-$b$ power valuation $V_b(n) = b^{v_b(n)}$ (`Nat.powVal`) is replaced by the **exponent** function $v_b(n) = \max\{i : b^i \mid n\}$ (with $v_b(0) = 1$, and showing that the choice of value at $0$ is irrelevant):

1. **Base-$b$ exponent valuation (`buchiExp`)**: recursive definition, divisibility characterization `buchiExp_eq_iff`, power evaluation `buchiExp_pow`, and `Nat.powVal` link.
2. **First-order definability in `buchiExpStructure b`**: explicit `Language.buchi` formulas defining exponentiation $p = b^i$ (`powFormula`), base-$b$ digit $1$ (`bit1Formula`), divisibility $a \mid n$ (`dvdFormula`), least common multiple (`lcmFormula`), squaring $z = x^2$ (`sqFormula`), and multiplication $z = x \cdot y$ (`mulFormula`), proved invariantly under any convention for $v_b(0)$.
3. **Interpretation of $\mathsf{R}$ and undecidability**: `buchiExpInterpretation` interprets `FirstOrder.Arithmetic.theoryR` in `Language.completeTheory ℕ (buchiExpStructure b)`, yielding `isUndecidable_buchiExpTheory` via Tarski–Rosser incompleteness (`TarskiRosser`) and invariance under changing $v_b(0)$ (`buchiExp_zero_convention_irrelevant`).

**Main declarations**

- `FirstOrder.Buchi.buchiExp`, `FirstOrder.Buchi.buchiExp_def`, `FirstOrder.Buchi.buchiExp_zero`, `FirstOrder.Buchi.buchiExp_of_lt_two`, `FirstOrder.Buchi.buchiExp_of_pos`, `FirstOrder.Buchi.buchiExp_one`, `FirstOrder.Buchi.powVal_eq_pow_buchiExp`, `FirstOrder.Buchi.pow_buchiExp_dvd`, `FirstOrder.Buchi.not_pow_succ_buchiExp_dvd`, `FirstOrder.Buchi.buchiExp_eq_iff`, `FirstOrder.Buchi.buchiExp_pow`, `FirstOrder.Buchi.pow_le_of_buchiExp_eq`.
- `FirstOrder.Buchi.buchiExpStructure`, `FirstOrder.Buchi.powFormula`, `FirstOrder.Buchi.bit1Formula`, `FirstOrder.Buchi.dvdFormula`, `FirstOrder.Buchi.lcmFormula`, `FirstOrder.Buchi.sqFormula`, `FirstOrder.Buchi.mulFormula`, and their realization theorems.
- `FirstOrder.Buchi.buchiExpInterpretation`, `FirstOrder.Buchi.interprets_buchiExpStructure`, `FirstOrder.Buchi.completeTheory_buchiExpStructure_interpretsVia_theoryR`, `FirstOrder.Buchi.completeTheory_buchiExpStructure_interprets_theoryR`, `FirstOrder.Buchi.isUndecidable_buchiExpTheory`, `FirstOrder.Buchi.buchiExp_zero_convention_irrelevant`.

**Literature-linked results**

- *theorem, exact match* — First-order definability of multiplication in (N, 0, S, +, v_b), interpretation of Robinson's arithmetic R, and undecidability for every base b >= 2 regardless of the value assigned to v_b(0). (8 declarations; Bruyère, Hansel, Michaux & Villemaire 1994; Bès 1997; Büchi 1960)

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Shallit 2022](https://doi.org/10.1017/9781108775267), *The Logical Approach to Automatic Sequences*; [Bruyère, Hansel, Michaux & Villemaire 1994](https://doi.org/10.36045/bbms/1103408547), *Logic and {$p$}-recognizable sets of integers*; [Bès 1997](https://doi.org/10.2307/2275643), *Undecidable extensions of Büchi arithmetic and Cobham-Semënov Theorem*; [Büchi 1960](https://doi.org/10.1002/malq.19600060105), *Weak Second‐Order Arithmetic and Finite Automata*


### Integer Büchi Arithmetic: Power Valuation, Language, and Standard Structures

`PaperLib.ModelTheory.Buchi.IntArithmetic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Buchi/IntArithmetic.lean) · 73 public theorems · 25 definitions · 609 lines

Flags: 2 formalization caveats

Extends base-`p` Büchi arithmetic from `ℕ` to `ℤ`: defines `Int.powVal`, the first-order language `FirstOrder.Language.intBuchi` of $(\mathbb{Z}, 0, +, V_p, \ge)$ with computable Gödel encoding, ergonomic term and bounded-formula combinators in `FirstOrder.IntBuchi`, and the standard structures `buchiStructureInt p` and complete theories `intBuchiTheory p` under standard Lean axioms.

**Main declarations**

- `Int.powVal`, `Int.powVal_def`, `Int.powVal_zero`, `Int.powVal_natCast`, `Int.powVal_neg`, `Int.powVal_pos`, `Int.powVal_dvd_natAbs`, `Int.int_powVal_dvd`, `Int.powVal_eq_pow_iff`, `Int.powVal_eq_self_iff`, `Int.powVal_eq_natAbs_iff`, `Int.pow_dvd_iff_le_powVal`, `Int.powVal_two_neg_twelve`, `Int.powVal_three_neg_ten`: base-`p` power valuation on `ℤ`.
- `FirstOrder.intBuchiFunc`, `FirstOrder.intBuchiRel`, `FirstOrder.Language.intBuchi`, `FirstOrder.Language.intBuchi_def`, `FirstOrder.Language.instComputableLanguageIntBuchi`, `FirstOrder.Language.encodeFunc_intBuchi_zero`, `FirstOrder.Language.encodeFunc_intBuchi_add`, `FirstOrder.Language.encodeFunc_intBuchi_vp`, `FirstOrder.Language.encodeRel_intBuchi_ge`: language and computable signature of integer Büchi arithmetic.
- `FirstOrder.IntBuchi.zeroFunc`, `addFunc`, `vpFunc`, `geRel`, `zeroTerm`, `addTerm`, `vpTerm`, `nsmulTerm`, `geFormula`, `leFormula`, `ltFormula`, `gtFormula`, `conjFormula`, `disjFormula`, `exsN`, and their structural realization lemmas (`intBuchiZero`, `intBuchiAdd`, `intBuchiVp`, `intBuchiGe`, `realize_conjFormula`, `realize_disjFormula`, `realize_exsN`).
- `FirstOrder.Buchi.buchiStructureInt`, `FirstOrder.Buchi.intBuchiTheory`, `FirstOrder.Buchi.intBuchiTheory_isComplete`, `FirstOrder.Buchi.models_intBuchiTheory_int`, `FirstOrder.Buchi.realize_nsmulTerm_buchiStructureInt`, `FirstOrder.Buchi.realize_geFormula_buchiStructureInt`, `FirstOrder.Buchi.realize_leFormula_buchiStructureInt`, `FirstOrder.Buchi.realize_ltFormula_buchiStructureInt`, `FirstOrder.Buchi.realize_gtFormula_buchiStructureInt`.

**Literature-linked results**

- *theorem, close match* — Divisibility and sign-invariance properties of the integer base-p power valuation and completeness of the theory of (Z, 0, +, V_p, >=). (5 declarations; Bruyère, Hansel, Michaux & Villemaire 1994; Shallit 2022)

**Sources**: [Shallit 2022](https://doi.org/10.1017/9781108775267), *The Logical Approach to Automatic Sequences*; [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Bruyère, Hansel, Michaux & Villemaire 1994](https://doi.org/10.36045/bbms/1103408547), *Logic and {$p$}-recognizable sets of integers*


### Effective Translation and Decidability of Integer Büchi Arithmetic

`PaperLib.ModelTheory.Buchi.IntDecidability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Buchi/IntDecidability.lean) · 9 public theorems · 13 definitions · 707 lines

Flags: 1 formalization caveat

Internalizes the difference-pair translation `intToBuchiFormula` as a total primitive-recursive (and computable) Gödel-code translator `translateIntBuchiCode`, proves exact agreement with `Language.encodeTerm` and `Language.encodeBoundedFormula`, and deduces Büchi–Bruyère decidability of `intBuchiTheory p` (`intBuchiTheory_isDecidable`) together with computability of arbitrary computably indexed sentence families (`computablePred_realize_intBuchi_of_computable`) and concrete witnesses under standard Lean axioms.

**Main declarations**

- `FirstOrder.Buchi.translateIntBuchiCode`, `FirstOrder.Buchi.primrec_translateIntBuchiCode`, `FirstOrder.Buchi.computable_translateIntBuchiCode`: primitive-recursive simultaneous Gödel-code translator `(tCode, fCode)` over `Nat.pair (k + c) c`.
- `FirstOrder.Buchi.translateIntBuchiCode_encodeTerm`, `FirstOrder.Buchi.translateIntBuchiCode_encodeBoundedFormula`: exact Gödel-code correspondence for `intTermToBuchiGraph` and `intToBuchiFormula`.
- `FirstOrder.Buchi.intBuchiTheory_isDecidable`, `FirstOrder.Buchi.computablePred_realize_intBuchi_of_computable`: decidability of `intBuchiTheory p` and computably indexed `Language.intBuchi` sentence families for `2 ≤ p`.
- `FirstOrder.Buchi.mem_intBuchiTheory_two_total_order`, `FirstOrder.Buchi.mem_intBuchiTheory_two_exists_vp_four_neg`, `FirstOrder.Buchi.not_mem_intBuchiTheory_three_exists_vp_two`: positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Exact Gödel-code agreement of the difference-pair translation and decidability of the complete first-order theory of (Z, 0, +, V_p, >=) for p >= 2. (5 declarations; Bruyère, Hansel, Michaux & Villemaire 1994; Shallit 2022; Allouche & Shallit 2003)

**Sources**: [Shallit 2022](https://doi.org/10.1017/9781108775267), *The Logical Approach to Automatic Sequences*; [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Bruyère, Hansel, Michaux & Villemaire 1994](https://doi.org/10.36045/bbms/1103408547), *Logic and {$p$}-recognizable sets of integers*


### Definable Arithmetic Combinators and Gödel-Code Closure in Integer Büchi Arithmetic

`PaperLib.ModelTheory.Buchi.IntDefinability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Buchi/IntDefinability.lean) · 79 public theorems · 22 definitions · 768 lines

Provides first-order definable arithmetic predicates over `FirstOrder.Language.intBuchi` (`= 1`, constant multiplication `c * ·`, constant equality `= c`, absolute-value equality `= |·|`, and absolute-value inequality `|·| ≥ |·|`), together with their explicit pure-`ℕ` Gödel-code constructors, `Primrec` / `Computable` closure theorems, and concrete evaluation witnesses under standard Lean axioms.

**Main declarations**

- Definable formulas and semantic characterizations in `buchiStructureInt p`: `FirstOrder.IntBuchi.isOneFormula`, `intMulFormula`, `intConstEqFormula`, `intAbsEqFormula`, `intAbsGeFormula` (`realize_isOneFormula`, `realize_intMulFormula`, `realize_intConstEqFormula`, `realize_intAbsEqFormula`, `realize_intAbsGeFormula`).
- Pure-`ℕ` Gödel-code constructors and `Primrec` witnesses: `intZeroCode`, `intVarCode`, `intAddCode`, `intVpCode`, `nsmulTermCode`, `intGeCode`, `intLeCode`, `intLtCode`, `intGtCode`, `isOneCode`, `intMulCode`, `intConstEqCode`, `intAbsEqCode`, `intAbsGeCode`, `conjCode`, `disjCode`, `exsNCode`.
- Exact encoding equations and `Primrec` / `Computable` closure for term and formula combinators: `encodeTerm_var_intBuchi`, `encodeTerm_zero_intBuchi`, `encodeTerm_add_intBuchi`, `encodeTerm_vpTerm_intBuchi`, `encodeTerm_nsmulTerm`, `encodeBoundedFormula_geFormula`, `encodeBoundedFormula_leFormula`, `encodeBoundedFormula_ltFormula`, `encodeBoundedFormula_gtFormula`, `encodeBoundedFormula_isOneFormula`, `encodeBoundedFormula_intMulFormula`, `encodeBoundedFormula_intConstEqFormula`, `encodeBoundedFormula_intAbsEqFormula`, `encodeBoundedFormula_intAbsGeFormula`, `encodeBoundedFormula_conjFormula`, `encodeBoundedFormula_disjFormula`, `encodeBoundedFormula_exsN`, and `primrec_*` / `computable_*` closure theorems.
- Concrete witnesses: `realize_intConstEqFormula_neg_twelve`, `realize_intAbsGeFormula_witness`, `not_realize_isOneFormula_zero`.

**Literature-linked results**

- *theorem, close match* — Semantic correctness and primitive-recursive Gödel-code closure of arithmetic combinators in signed integer Büchi arithmetic. (9 declarations; Bruyère, Hansel, Michaux & Villemaire 1994; Shallit 2022)

**Sources**: [Shallit 2022](https://doi.org/10.1017/9781108775267), *The Logical Approach to Automatic Sequences*; [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Bruyère, Hansel, Michaux & Villemaire 1994](https://doi.org/10.36045/bbms/1103408547), *Logic and {$p$}-recognizable sets of integers*


### Difference-Pair Translation of Integer Büchi Arithmetic and Effective Variable Lifting

`PaperLib.ModelTheory.Buchi.IntTranslation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Buchi/IntTranslation.lean) · 19 public theorems · 7 definitions · 756 lines

Flags: 2 formalization caveats

Interprets terms and bounded formulas of `FirstOrder.Language.intBuchi` over signed integers as formulas of `FirstOrder.Language.buchi` over difference pairs `(x_{2i} - x_{2i+1}) : ℤ` in `ℕ`, proves semantic equivalence (`realize_intTermToBuchiGraph`, `realize_intToBuchiFormula`, `realize_intToBuchiSentence`), and formalizes primitive-recursive Gödel-code variable lifting (`liftAtTermCode`, `liftAtCode`) agreeing exactly with `Term.liftAt` and `BoundedFormula.liftAt` over any `ComputableLanguage L` under standard Lean axioms.

**Main declarations**

- `FirstOrder.Buchi.intTermToBuchiGraph`: graph translation of an integer Büchi term into a `Language.buchi` formula in `2 * k + 2` variables.
- `FirstOrder.Buchi.intToBuchiFormula`, `FirstOrder.Buchi.intToBuchiSentence`, `FirstOrder.Buchi.intToBuchiSentence_def`: difference-pair translation of bounded formulas and sentences from `Language.intBuchi` into `Language.buchi`.
- `FirstOrder.Buchi.realize_intTermToBuchiGraph`, `FirstOrder.Buchi.realize_intToBuchiFormula`, `FirstOrder.Buchi.realize_intToBuchiSentence`: exact semantic preservation between `buchiStructureNat p` and `buchiStructureInt p`.
- `FirstOrder.Buchi.liftAtTermCode`, `FirstOrder.Buchi.liftAtCode`, `FirstOrder.Buchi.primrec_liftAtTermCode`, `FirstOrder.Buchi.computable_liftAtTermCode`, `FirstOrder.Buchi.primrec_liftAtCode`, `FirstOrder.Buchi.computable_liftAtCode`, `FirstOrder.Buchi.encodeTerm_liftAt`, `FirstOrder.Buchi.encodeBoundedFormula_liftAt`: primitive-recursive Gödel-code lifting for `Term.liftAt` and `BoundedFormula.liftAt`.

**Literature-linked results**

- *theorem, close match* — Truth preservation of the difference-pair translation between buchiStructureInt p and buchiStructureNat p, and exact Gödel-code correspondence for bound-variable lifting. (7 declarations; Bruyère, Hansel, Michaux & Villemaire 1994; Shallit 2022)

**Sources**: [Shallit 2022](https://doi.org/10.1017/9781108775267), *The Logical Approach to Automatic Sequences*; [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Bruyère, Hansel, Michaux & Villemaire 1994](https://doi.org/10.36045/bbms/1103408547), *Logic and {$p$}-recognizable sets of integers*


### Büchi Arithmetic Language, Power-Valuation Function, and Non-Isolation Persistence

`PaperLib.ModelTheory.Buchi.Language` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Buchi/Language.lean) · 136 public theorems · 27 definitions · 1,051 lines

Flags: 2 formalization caveats

This module develops `Nat.powVal`, the algebraic first-order language `FirstOrder.Language.buchi` of Büchi arithmetic $(0, S, +, V_p)$, syntactic length and quantifier-count measures, standard base-$p$ structures `buchiStructureNat` and theories `buchiTheory`, semantics-preserving translation from `Language.presburger`, and general first-order non-isolation persistence.

**Main declarations**

- `Nat.powVal`, `Nat.powVal_def`, `Nat.powVal_zero`, `Nat.powVal_one`, `Nat.powVal_mul_left`, `Nat.powVal_eq_one_of_not_dvd`, `Nat.powVal_mul_add_of_lt`, `Nat.powVal_pos`, `Nat.powVal_dvd`, `Nat.powVal_eq_pow_iff`, `Nat.powVal_eq_self_iff`, `Nat.pow_dvd_iff_le_powVal`, `Nat.powVal_pow`, `Nat.powVal_eq_pow_multiplicity`.
- `FirstOrder.buchiFunc`, `FirstOrder.Language.buchi`, `FirstOrder.Language.buchi_def`, `FirstOrder.Language.instIsAlgebraicBuchi`, `FirstOrder.Language.buchiSymbolsEquiv`, `FirstOrder.Language.instFintypeBuchiSymbols`, `FirstOrder.Language.card_buchi`, `FirstOrder.Language.instCountableBuchiRelations`.
- `FirstOrder.Buchi.zeroTerm`, `FirstOrder.Buchi.succTerm`, `FirstOrder.Buchi.oneTerm`, `FirstOrder.Buchi.addTerm`, `FirstOrder.Buchi.vpTerm`, `FirstOrder.Buchi.termLength`, `FirstOrder.Buchi.formulaLength`, `FirstOrder.Language.BoundedFormula.numAll`, `FirstOrder.Buchi.leFormula`, `FirstOrder.Buchi.realize_leFormula`.
- `FirstOrder.Buchi.buchiZero`, `FirstOrder.Buchi.buchiSucc`, `FirstOrder.Buchi.buchiAdd`, `FirstOrder.Buchi.buchiVp`, `FirstOrder.Buchi.buchiStructureNat`, `FirstOrder.Buchi.buchiTheory`, `FirstOrder.Buchi.presburgerToBuchiTerm`, `FirstOrder.Buchi.presburgerToBuchiFormula`, `FirstOrder.Buchi.realize_presburgerToBuchiFormula`.
- `FirstOrder.Language.Theory.IsIsolatedType`, `FirstOrder.Language.Theory.isIsolatedType_def`, `FirstOrder.Language.Theory.isIsolatedType_iff`, `FirstOrder.Language.Theory.not_isIsolatedType_insert`.

**Literature-linked results**

- *theorem, close match* — Multiplicative and divisibility laws of V_p, completeness of base-p Büchi arithmetic, semantics-preserving embedding of Presburger arithmetic, and non-isolation of types. (6 declarations; Bruyère, Hansel, Michaux & Villemaire 1994; Allouche & Shallit 2003; Tent & Ziegler 2012)

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Shallit 2022](https://doi.org/10.1017/9781108775267), *The Logical Approach to Automatic Sequences*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Bruyère, Hansel, Michaux & Villemaire 1994](https://doi.org/10.36045/bbms/1103408547), *Logic and {$p$}-recognizable sets of integers*


### Executable Transition-Table DFAs (`TableDFA`) and Primitive-Recursive Closure

`PaperLib.ModelTheory.Buchi.TableDFA` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Buchi/TableDFA.lean) · 132 public theorems · 33 definitions · 1,455 lines

Flags: 2 formalization caveats

This module introduces `FirstOrder.Buchi.TableDFA`, a `Primcodable`, computable transition-table representation of deterministic finite automata over base-`p` digit tuples `Fin k → Fin p`, together with primitive-recursive closure operations (`falsum`, `compl`, `prodOp`, `prodInter`, `prodUnion`, `impProd`, `reindex`, `projectLast`), coordinate-lifting combinators (`liftSkipK`, `liftSkipKMid`, `liftSkipKLast`), at-most-3-state atomic relation tables (`eqCoord`, `zeroLast`, `succRelLast`, `vpRelLast`, `addRelLast`), and term-graph combinators (`unaryOp`, `unarySucc`, `unaryVp`, etc.), establishing exact validity (`TableDFA.Valid`) and semantic equivalence to `DFA (Fin k → Fin p) (Fin D.numStates)` and `Nat.buchiLanguage p`.

**Public declarations** (extracted from source; the module docstring lists none)

`tupleCode`, `tupleCode_def`, `tupleCode_zero`, `tupleCode_snoc`, `tupleCode_lt`, `tupleCode_init`, `tupleCode_last`, `tupleCode_digit`, `tupleCode_injective`, `tupleCode_const_zero`, `TableDFA`, `TableDFA.equivProd`, `TableDFA.equivProd_apply`, `TableDFA.equivProd_symm_apply`, `TableDFA.primrec_mk`, `TableDFA.primrec_numStates`, `TableDFA.primrec_start`, `TableDFA.primrec_accept`, `TableDFA.primrec_step`, `TableDFA.stepAt`, `TableDFA.acceptAt`, `TableDFA.acceptsEmpty`, `TableDFA.stepAt_def`, `TableDFA.acceptAt_def`, `TableDFA.acceptsEmpty_def`, `TableDFA.primrec_stepAt`, `TableDFA.primrec_acceptAt`, `TableDFA.primrec_acceptsEmpty`, `TableDFA.Valid`, `TableDFA.valid_iff`, `TableDFA.Valid.numStates_pos`, `TableDFA.Valid.start_lt`, `TableDFA.Valid.accept_length`, `TableDFA.Valid.step_length`, `TableDFA.Valid.row_length`, `TableDFA.Valid.stepAt_lt`, `TableDFA.toDFA`, `TableDFA.toDFA_def`, `TableDFA.toDFA_start`, `TableDFA.toDFA_step` …

**Literature-linked results**

- *theorem, close match* — Primitive recursiveness, structural validity preservation, and Büchi-language acceptance equivalence for Boolean operations, trailing-zero-closed subset projection, and atomic arithmetic TableDFAs. (11 declarations; Bruyère, Hansel, Michaux & Villemaire 1994; Allouche & Shallit 2003; Shallit 2022)

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Shallit 2022](https://doi.org/10.1017/9781108775267), *The Logical Approach to Automatic Sequences*; [Bruyère, Hansel, Michaux & Villemaire 1994](https://doi.org/10.36045/bbms/1103408547), *Logic and {$p$}-recognizable sets of integers*


