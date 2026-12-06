# Sequential Theory

Area `PaperLib.ModelTheory.SequentialTheory` of DeepMind's PaperLib: 42 modules, 1,533 public theorems, 577 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ArithDelta0Sat` | 19 | Uniform $\Delta_0$-Satisfaction in $\mathrm{I}\Delta_0 + \mathsf{Exp}$ |
| `ArithDelta0Table` | 40 | Bounded $\Delta_0$-Satisfaction Tables in $\mathrm{I}\Delta_0 + \mathsf{Exp}$ |
| `ArithExpCoding` | 75 | Arithmetic Syntax Coding and Environment Tuples in $\mathrm{I}\Delta_0 + \mathsf{Exp}$ |
| `ArithSigmaTruth` | 22 | Definable $\Sigma_n$ Partial Truth Predicates in $\mathrm{I}\Delta_0 + \mathsf{Exp}$ |
| `ArithTermEval` | 29 | Bounded Term Evaluation in $\mathrm{I}\Delta_0 + \mathsf{Exp}$ |
| `CraigMorleyization` | 60 | Craig's Trick and First-Order Morleyization (Atomization) |
| `ExpCoding` | 26 | Bit-Vectors, Base-$2^m$ Sequence Coding, and Separation Witnesses |
| `FactF` | 26 | Partial Satisfaction and Truth Predicates for $\Sigma_n^* / \Pi_n^*$ in Sequential Theories |
| `FactFArray` | 10 | Solovay Cut Helper and Finite Array Concatenation |
| `FactFBase` | 78 | Arithmetic Code Formulas, Cut Intersection, and Tuple Coding Helpers |
| `FactFClauses` | 16 | Inductive Satisfaction Cut and Compositional Clauses |
| `FactFCut` | 18 | Finite-Language Computability, Nelson–Solovay Cut Shortening, and Pairing in $\mathsf{PA}^-$ |
| `FactFDepth` | 10 | Definable Cut for Visser's Quantifier-Alternation Depth `starDepthCode` |
| `FactFQf` | 20 | Quantifier-Free Satisfaction and Partial Truth Predicate |
| `FactFSat` | 19 | Witness Tables and Signed Partial Satisfaction |
| `FactFTable` | 12 | Quantifier-Free Satisfaction Tables and Inductive Cut Construction |
| `FactFTerm` | 15 | Definable Cut and Bounded Evaluation Table for First-Order Terms |
| `FirstOrderZFC` | 73 | First-Order Language Equivalence and Axiomatization of $\mathsf{ZFC}$ |
| `Hierarchy` | 211 | Syntactic Formula Hierarchies for First-Order Theories |
| `HierarchyCoding` | 21 | Effective Gödel Coding for Bounded-Quantifier Formula Hierarchies |
| `IDelta0Exp` | 64 | Bounded Arithmetic $\mathrm{I}\Delta_0$ and Exponentiation $\mathsf{Exp}$ |
| `ISigma1` | 22 | Fragment $\mathrm{I}\Sigma_1$ and Sequentiality via Gödel's $\beta$-Function |
| `InternalOmega` | 17 | Internal Von Neumann Ordinals and Natural Numbers in Models of $\mathsf{ZFC}$ |
| `IteratedTruth` | 26 | Iterated Compositional Truth $\mathsf{CT}_\omega^-[T]$ and Infinite-Language Counterexamples |
| `IteratedTruthExamples` | 17 | $\mathsf{CT}_\omega^-[\mathrm{I}\Sigma_1] + \mathsf{Int}$ and Infinite-Language Counterexamples |
| `IteratedTruthLang` | 47 | Iterated Compositional Truth Language, Stage Embeddings, and Coding Formulas |
| `KripkePlatek` | 32 | Kripke–Platek Set Theory $\mathsf{KP}$, Internal Satisfaction, and Lévy Partial Truth |
| `KripkePlatekCoding` | 46 | Tuple Coding, Environments, and Bounded Syntax-Code Predicates in $\mathsf{KP}$ |
| `KripkePlatekOrdinals` | 70 | Set-Theoretic Formulas, Transitive Supersets, and Finite-Ordinal Arithmetic in $\mathsf{KP}$ |
| `KripkePlatekR` | 21 | Interpretation of $\mathsf{Q}$ and $\mathsf{R}$ on Finite Ordinals in $\mathsf{KP}$ |
| `KripkePlatekSat` | 10 | Internal Set Satisfaction for $\Delta_0^{\mathrm{Levy}}$-Formulas in $\mathsf{KP}$ |
| `KripkePlatekTruth` | 15 | Definable $\Sigma_n^{\mathrm{Levy}}$ Partial Truth Predicates in $\mathsf{KP}$ |
| `MorleySequential` | 10 | Sequentiality and Infinite-Signature Counterexamples via First-Order Morleyization |
| `PaMinusSequential` | 12 | Sequentiality of $\mathsf{PA}^-$ Without Induction |
| `RecursiveInseparability` | 34 | Smullyan's Recursive Inseparability Theorem and Theory Interpretability |
| `Sequential` | 40 | Pudlák Sequential Theories, Finite Tuple Coding, and Solovay Cut Shortening |
| `TarskiRosser` | 37 | Tarski's Undefinability of Truth and Abstract Rosser Incompleteness |
| `TheoryR` | 78 | Robinson's $\mathsf{Q}$, Tarski–Mostowski–Robinson's $\mathsf{R}$, and Theory Interpretations |
| `TheoryTN` | 57 | Visser's Theory $\mathsf{TN}$, Pure $\Sigma_1$ Bracket Theories, and Essential Undecidability |
| `TheoryTNCompiler` | 30 | Normal-Form Compiler from $\Sigma_1$ Arithmetic and C.E. Predicates to Pure $\Sigma_1$ |
| `ZFCModels` | 18 | Models of $\mathsf{ZFC}$, Constructible Universe $L$, Well-Ordering Schema, and Countable Models |
| `ZFCTheory` | 30 | First-Order ZFC Set Theory: Axiomatization, Soundness, and Effective Enumerability |

### Uniform $\Delta_0$-Satisfaction in $\mathrm{I}\Delta_0 + \mathsf{Exp}$

`PaperLib.ModelTheory.SequentialTheory.ArithDelta0Sat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/SequentialTheory/ArithDelta0Sat.lean) · 19 public theorems · 4 definitions · 1,378 lines

This module defines the uniform $\Sigma_1$ $\Delta_0$-satisfaction formula `arithDelta0SatFormula` over `Language.arithmetic` and proves its correctness (`realize_arithDelta0SatFormula_iff`) inside any compatible model of `FirstOrder.Arithmetic.iDelta0ExpTheory`. Completeness of bounded $\Delta_0$-satisfaction tables (`exists_bdDelta0SatTable_of_isOrderDelta0`) is proved without $\Sigma_1$-collection by bounded $\Delta_0$-induction (`realize_delta0_induction`) concatenating evaluation tables along bounded quantifier ranges.

**Main declarations**

- `FirstOrder.Arithmetic.delta0BoundDeg`, `FirstOrder.Arithmetic.delta0Depth`, `FirstOrder.Arithmetic.delta0MaxLen`: syntactic degree, quantifier-nesting depth, and table-length bounds for bounded formulas.
- `FirstOrder.Arithmetic.arithDelta0SatFormula`, `FirstOrder.Arithmetic.arithDelta0SatFormula_def`, `FirstOrder.Arithmetic.isOrderSigma1_arithDelta0SatFormula`: uniform $\Sigma_1$ $\Delta_0$-satisfaction formula over `IsArithEnv` environments.
- `FirstOrder.Arithmetic.realize_arithDelta0SatFormula_iff`: uniform $\Delta_0$-satisfaction equivalence in models of `iDelta0ExpTheory`.
- `FirstOrder.Arithmetic.realize_arithDelta0SatFormula_bot_iff`: refutation of code `0` (`⊥`) under any `IsArithEnv` environment.
- `FirstOrder.Arithmetic.nat_realize_arithDelta0SatFormula_bdAll`, `FirstOrder.Arithmetic.nat_not_realize_arithDelta0SatFormula_bot`: `[Nontrivial]` positive and negative witnesses on `ℕ`.

**Literature-linked results**

- *theorem, close match* — Syntactic value-bound degree, quantifier-nesting depth, table-length bound, and uniform Sigma_1 Delta_0-satisfaction formula over I*Delta_0 + Exp. (1 declaration; Hájek & Pudlák 1993; Kaye 1991)
- *theorem, close match* — Completeness of bounded Delta_0-satisfaction tables by Delta_0-induction (without Sigma_1-collection) and uniform Delta_0 Tarski satisfaction equivalence in models of I*Delta_0 + Exp. (3 declarations; Hájek & Pudlák 1993; Kaye 1991; Gaifman & Dimitracopoulos 1982)

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*; [Krajíček 1995](https://doi.org/10.1017/cbo9780511529948), *Bounded Arithmetic, Propositional Logic and Complexity Theory*; [Gaifman & Dimitracopoulos 1982](https://mathscinet.ams.org/mathscinet-getitem?mr=MR0675955), *Fragments of Peano's arithmetic and the MRDP theorem*


### Bounded $\Delta_0$-Satisfaction Tables in $\mathrm{I}\Delta_0 + \mathsf{Exp}$

`PaperLib.ModelTheory.SequentialTheory.ArithDelta0Table` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/SequentialTheory/ArithDelta0Table.lean) · 40 public theorems · 8 definitions · 1,270 lines

This module defines the internal bounded $\Delta_0$-satisfaction-table formulas (`quadPackFormula`, `tableEntryFormula`, `atomSatBranch`, `impSatBranch`, `bdQuantSatBranch`, `bdDelta0SatStepFormula`, `bdDelta0SatTableFormula`, `bdDelta0SatFormula`) in `FirstOrder.Language.arithmetic` for compatible models of `FirstOrder.Arithmetic.iDelta0ExpTheory`, establishes their realization characterizations, proves table soundness (`bdDelta0SatTableFormula_sound`), and provides table concatenation and zero-padding combinators (`bdDelta0SatTableFormula_concat`, `bdDelta0SatTableFormula_pad`).

**Main declarations**

- `FirstOrder.Arithmetic.quadPackFormula`, `FirstOrder.Arithmetic.tableEntryFormula`: bounded $\Delta_0$ quadruple packing and satisfaction-table entry extraction.
- `FirstOrder.Arithmetic.atomSatBranch`, `FirstOrder.Arithmetic.impSatBranch`, `FirstOrder.Arithmetic.bdQuantSatBranch`, `FirstOrder.Arithmetic.bdDelta0SatStepFormula`, `FirstOrder.Arithmetic.bdDelta0SatTableFormula`, `FirstOrder.Arithmetic.bdDelta0SatFormula`: bounded $\Delta_0$ satisfaction-table formulas.
- `FirstOrder.Arithmetic.bdDelta0SatTableFormula_sound`: soundness of bounded $\Delta_0$-satisfaction tables on `IsOrderDelta0` formulas.
- `FirstOrder.Arithmetic.bdDelta0SatTableFormula_concat`, `FirstOrder.Arithmetic.bdDelta0SatTableFormula_pad`: combinators for concatenating and zero-padding bounded satisfaction tables.

**Literature-linked results**

- *theorem, close match* — Soundness of bounded Delta_0 satisfaction tables on IsOrderDelta0 formulas and table concatenation and padding lemmas in I*Delta_0 + Exp. (3 declarations; Hájek & Pudlák 1993; Kaye 1991)

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*; [Krajíček 1995](https://doi.org/10.1017/cbo9780511529948), *Bounded Arithmetic, Propositional Logic and Complexity Theory*


### Arithmetic Syntax Coding and Environment Tuples in $\mathrm{I}\Delta_0 + \mathsf{Exp}$

`PaperLib.ModelTheory.SequentialTheory.ArithExpCoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/SequentialTheory/ArithExpCoding.lean) · 75 public theorems · 17 definitions · 900 lines

Flags: 1 formalization caveat

This module provides $\Delta_0$-definable syntactic predicates for `FirstOrder.Language.arithmetic` term and formula Gödel codes, bounded base-$2^m$ sequence extraction (`bdSeqAtFormula`), and canonical base-$2^m$ environment coding (`IsArithEnv`, `arithExtendEnvFormula`) inside compatible models of `FirstOrder.Arithmetic.iDelta0ExpTheory`.

**Main declarations**

- `FirstOrder.Arithmetic.isVarCodeArithFormula`, `FirstOrder.Arithmetic.isZeroCodeArithFormula`, `FirstOrder.Arithmetic.isOneCodeArithFormula`, `FirstOrder.Arithmetic.isAddCodeArithFormula`, `FirstOrder.Arithmetic.isMulCodeArithFormula`, `FirstOrder.Arithmetic.isLeCodeArithFormula`, `FirstOrder.Arithmetic.isEqCodeArithFormula`, `FirstOrder.Arithmetic.isImpCodeArithFormula`, `FirstOrder.Arithmetic.isAllCodeArithFormula`, `FirstOrder.Arithmetic.isBdAllCodeArithFormula`, `FirstOrder.Arithmetic.isBdExCodeArithFormula`: $\Delta_0$ syntax-code predicates.
- `FirstOrder.Arithmetic.bdSeqAtFormula`, `FirstOrder.Arithmetic.realize_bdSeqAtFormula_iff`: bounded base-$2^m$ digit extraction relative to an `expWitnessFormula` witness.
- `FirstOrder.Arithmetic.IsArithEnv`, `FirstOrder.Arithmetic.arithExtendEnvFormula`, `FirstOrder.Arithmetic.realize_arithExtendEnvFormula_iff`, `FirstOrder.Arithmetic.exists_arithExtendEnvFormula`: canonical environment coding.

**Literature-linked results**

- *theorem, close match* — Bounded base-2^m sequence extraction relative to an exponential witness and canonical finite environment coding and extension in I*Delta_0 + Exp. (3 declarations; Hájek & Pudlák 1993; Gaifman & Dimitracopoulos 1982)

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*; [Gaifman & Dimitracopoulos 1982](https://mathscinet.ams.org/mathscinet-getitem?mr=MR0675955), *Fragments of Peano's arithmetic and the MRDP theorem*; [Gödel 1931](https://doi.org/10.1007/bf01700692), *Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I*


### Definable $\Sigma_n$ Partial Truth Predicates in $\mathrm{I}\Delta_0 + \mathsf{Exp}$

`PaperLib.ModelTheory.SequentialTheory.ArithSigmaTruth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/SequentialTheory/ArithSigmaTruth.lean) · 22 public theorems · 13 definitions · 1,370 lines

This module constructs uniform definable partial satisfaction and truth predicates for the arithmetical hierarchy (`FirstOrder.Language.BoundedFormula.IsArithSigma`) over `IsOrderDelta0` inside models of `FirstOrder.Arithmetic.iDelta0ExpTheory`:

1. **Base-$2^m$ sequence concatenation and quadruple lookup**: `exists_base2mSeqFormula_concat` and `hasArithQuadFormula` (`realize_hasArithQuadFormula_iff`) over `base2mSeqFormula` and `quadPackFormula`.
2. **Computable $\Sigma_n / \Pi_n$ code recognizers and negation code**: universe-polymorphic `isArithSigmaCodeFormula`, `isArithPiCodeFormula`, and `negArithCodeFormula` over `theoryR` (and hence in all models of `iDelta0ExpTheory`).
3. **Uniform $\Sigma_n$ partial satisfaction (`arithSigmaSatFormula`)**: built inductively from `arithDelta0SatFormula` (`n = 0`) using bounded base-$2^m$ witness tables `isArithWitnessTableFormula` for $\Sigma_{n+1} / \Pi_{n+1}$ implication and universal-quantifier decompositions (`realize_arithSigmaSatFormula_iff`).
4. **Uniform $\Sigma_n$ partial truth (`arithTrueSigmaFormula`)**: satisfies `(SyntacticInterpretation.id Language.arithmetic).IsExtensional` (`isExtensional_arithTrueSigmaFormula`), the Tarski biconditional across all models and extensions of `iDelta0ExpTheory` (`models_iff_atNumeral_arithTrueSigmaFormula`, `entails_iff_atNumeral_arithTrueSigmaFormula`), `Theory.HasTruthPredicateFor` (`hasTruthPredicateFor_isArithSigma_of_entails_iDelta0Exp`, `iDelta0ExpTheory_hasTruthPredicateFor_isArithSigma`), and `[Nontrivial]` positive and negative witnesses on `ℕ` and `NonnegIntPoly`.

**Main declarations**

- `FirstOrder.Arithmetic.hasArithQuadFormula`, `FirstOrder.Arithmetic.realize_hasArithQuadFormula_iff`: quadruple membership predicate over `base2mSeqFormula` and `quadPackFormula`.
- `FirstOrder.Arithmetic.isArithSigmaCodeFormula`, `FirstOrder.Arithmetic.isArithPiCodeFormula`, `FirstOrder.Arithmetic.negArithCodeFormula`: representability of $\Sigma_n / \Pi_n$ depth and negation coding.
- `FirstOrder.Arithmetic.arithSigmaSatFormula`, `FirstOrder.Arithmetic.realize_arithSigmaSatFormula_iff`: uniform $\Sigma_n$ partial satisfaction over `IsArithEnv` in `iDelta0ExpTheory`.
- `FirstOrder.Arithmetic.arithTrueSigmaFormula`, `FirstOrder.Arithmetic.realize_arithTrueSigmaFormula_iff`, `FirstOrder.Arithmetic.realize_atNumeral_id_arith_iff`, `FirstOrder.Arithmetic.isExtensional_arithTrueSigmaFormula`, `FirstOrder.Arithmetic.models_iff_atNumeral_arithTrueSigmaFormula`, `FirstOrder.Arithmetic.entails_iff_atNumeral_arithTrueSigmaFormula`, `FirstOrder.Arithmetic.hasTruthPredicateFor_isArithSigma_of_entails_iDelta0Exp`, `FirstOrder.Arithmetic.iDelta0ExpTheory_hasTruthPredicateFor_isArithSigma`: uniform $\Sigma_n$ partial truth predicate for arithmetical $\Sigma_n$-sentences in $\mathrm{I}\Delta_0 + \mathsf{Exp}$.

**Literature-linked results**

- *theorem, exact match* — Uniform Sigma_n partial satisfaction and Tarski biconditionals for Sigma_n sentences in all models and extensions of I*Delta_0 + Exp. (6 declarations; Hájek & Pudlák 1993; Kaye 1991)
- *theorem, exact match* — Kaye's nonstandard polynomial semiring Z[X]^+ models PA^- while refuting I*Delta_0 + Exp. (1 declaration; Kaye 1991)

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*; [Smoryński 1977](https://doi.org/10.1016/s0049-237x(08)71123-6), *The Incompleteness Theorems*


### Bounded Term Evaluation in $\mathrm{I}\Delta_0 + \mathsf{Exp}$

`PaperLib.ModelTheory.SequentialTheory.ArithTermEval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/SequentialTheory/ArithTermEval.lean) · 29 public theorems · 7 definitions · 1,242 lines

This module defines internal bounded term evaluation (`bdTermTableStepFormula`, `bdTermTableFormula`, `bdTermEvalFormula`, `arithTermEvalFormula`) for `Language.arithmetic` terms inside compatible models of `FirstOrder.Arithmetic.iDelta0ExpTheory`, and proves compositionality (`realize_arithTermEvalFormula_iff`).

**Main declarations**

- `FirstOrder.Arithmetic.binOpTermBranch`, `FirstOrder.Arithmetic.bdTermTableStepFormula`, `FirstOrder.Arithmetic.bdTermTableFormula`, `FirstOrder.Arithmetic.bdTermEvalFormula`: bounded $\Delta_0$ term-evaluation table formulas.
- `FirstOrder.Arithmetic.arithTermEvalFormula`, `FirstOrder.Arithmetic.realize_arithTermEvalFormula_iff`: uniform $\Sigma_1$ term evaluation over `IsArithEnv` environments.

**Literature-linked results**

- *theorem, close match* — Polynomial value bounds, existence and soundness of bounded term-evaluation tables, and uniform Sigma_1 term evaluation in I*Delta_0 + Exp. (4 declarations; Hájek & Pudlák 1993; Kaye 1991)

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*; [Gaifman & Dimitracopoulos 1982](https://mathscinet.ams.org/mathscinet-getitem?mr=MR0675955), *Fragments of Peano's arithmetic and the MRDP theorem*


### Craig's Trick and First-Order Morleyization (Atomization)

`PaperLib.ModelTheory.SequentialTheory.CraigMorleyization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/SequentialTheory/CraigMorleyization.lean) · 60 public theorems · 18 definitions · 919 lines

This module develops two foundational syntactic and model-theoretic constructions:

1. **Craig's Trick (`FirstOrder.Language.Theory.craigAxiomatization`)**: Given any RE theory `T` over a computable language `L : Language.{0, 0}`, padding each `φ ∈ T` by `craigTautPow L n ⊓ φ` for primitive-recursive witnesses `n` yields a computably axiomatized (`ComputablePred`) theory with the same models, semantic consequences, satisfiability, and completeness as `T`.
2. **First-Order Morleyization (`FirstOrder.Language.foMorleyize`)**: Adjoining an `n`-ary relation symbol `foMorleyRel φ` for each `φ : L.BoundedFormula Empty n` produces an infinite-signature expansion `L.foMorleyize` with canonical expansion `foMorleyExpansion L M`, inductive `Π₂` axioms `morleyizationAxioms L`, recursive back-translation `unFoMorleyize` yielding quantifier elimination, and a conservative, satisfiability- and completeness-preserving `Π₂` extension `foMorleyTheory T`.

**Public declarations** (extracted from source; the module docstring lists none)

`craigTautPow`, `craigTautPow_zero`, `craigTautPow_succ`, `realize_craigTautPow`, `craigPad`, `craigPad_def`, `realize_craigPad_iff`, `craigPad_injective`, `craigTautPowCode`, `craigTautPowCode_zero`, `craigTautPowCode_succ`, `primrec_craigTautPowCode`, `encodeSentence_craigTautPow`, `craigPadCode`, `craigPadCode_def`, `primrec₂_craigPadCode`, `encodeSentence_craigPad`, `craigAxiomatization`, `mem_craigAxiomatization_imp`, `exists_craigPad_mem_craigAxiomatization`, `model_craigAxiomatization_iff`, `computablePred_theoryCodes_craigAxiomatization`, `models_craigAxiomatization_iff`, `isSatisfiable_craigAxiomatization_iff`, `isComplete_craigAxiomatization_iff`, `isRE_craigAxiomatization`, `foMorleyize`, `foMorleyRel`, `infinite_symbols_foMorleyize`, `lhomFoMorleyize`, `lhomFoMorleyize_onFunction`, `lhomFoMorleyize_onRelation`, `lhomFoMorleyize_injective`, `foMorleyExpansion`, `foMorleyExpansion_funMap`, `foMorleyExpansion_relMap_inl`, `foMorleyExpansion_relMap_foMorleyRel`, `reduct_foMorleyExpansion`, `IsMorleyizationAxiom`, `morleyizationAxioms` …

**Literature-linked results**

- *theorem, exact match* — Craig's trick: every recursively enumerable first-order theory admits a semantically equivalent computable axiomatization via tautological conjunction padding. (5 declarations; Craig 1953; Hodges 1993; Hájek & Pudlák 1993)
- *theorem, exact match* — First-order Morleyization adjoining relation symbols for all bounded formulas, canonical expansion, Pi_2 axiomatization, quantifier elimination, and conservativity. (6 declarations; Morley 1965; Hodges 1993; Hodges 1997; Tent & Ziegler 2012)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Craig 1953](https://doi.org/10.2307/2266324), *On axiomatizability within a system*; [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Morley 1965](https://doi.org/10.1090/s0002-9947-1965-0175782-0), *Categoricity in power*; Hodges 1997, *A Shorter Model Theory*


### Bit-Vectors, Base-$2^m$ Sequence Coding, and Separation Witnesses

`PaperLib.ModelTheory.SequentialTheory.ExpCoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/SequentialTheory/ExpCoding.lean) · 26 public theorems · 4 definitions · 638 lines

Develops internal bit extraction `bitVal`, finite $\Delta_0$ bit-vector comprehension (`exists_bitVector_of_isOrderDelta0`), polynomial pairing `polyPairFormula`, Cantor unpairing in $\mathrm{I}\Delta_0$ (`existsUnique_unpair_of_models_iDelta0`), base-$2^m$ sequence coding (`digitAtFormula`, `base2mSeqFormula`, `exists_base2mSeqFormula_extend`), and nontrivial model separation witnesses (`ℕ` and `NonnegIntPoly`).

**Main declarations**

- `bitVal`, `bitVal_lt_two`, `bitVal_eq_zero_or_one`, `bitVal_of_lt`, `bitVal_add_pow2_of_lt`, `bitVal_add_pow2_self`, `digitAtFormula`, `realize_digitAtFormula_iff`, `exists_bitVector_of_isOrderDelta0`.
- `polyPairFormula`, `polyPairFormula_le`, `polyPairFormula_injective`, `existsUnique_unpair_of_models_iDelta0`, `base2mSeqFormula`, `realize_base2mSeqFormula_iff`, `base2mSeqFormula_unique`, `exists_base2mSeqFormula_extend`.
- `realize_paritySentence_of_models_iDelta0Theory`, `NonnegIntPoly.not_models_iDelta0Theory`, `NonnegIntPoly.not_models_iDelta0ExpTheory`, `iDelta0Theory_ne_paMinusTheory`, `not_entails_iDelta0Theory_paMinusTheory`.

**Literature-linked results**

- *theorem, close match* — Bit extraction, bounded Delta_0 bit-vector comprehension, Cantor pairing/unpairing in I*Delta_0, and extensible base-2^m sequence coding in I*Delta_0 + Exp. (3 declarations; Hájek & Pudlák 1993; Kaye 1991; Gaifman & Dimitracopoulos 1982)
- *theorem, exact match* — Strict separation of I*Delta_0 and I*Delta_0 + Exp from PA^- via parity failure in Kaye's polynomial semiring Z[X]^+. (5 declarations; Kaye 1991)

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*; [Gaifman & Dimitracopoulos 1982](https://mathscinet.ams.org/mathscinet-getitem?mr=MR0675955), *Fragments of Peano's arithmetic and the MRDP theorem*


### Partial Satisfaction and Truth Predicates for $\Sigma_n^* / \Pi_n^*$ in Sequential Theories

`PaperLib.ModelTheory.SequentialTheory.FactF` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/SequentialTheory/FactF.lean) · 26 public theorems · 4 definitions · 783 lines

This module constructs partial truth predicates `seqTrueFormula L I β n` (for $\Sigma_n^*$) and `seqTruePiFormula L I β n` (for $\Pi_n^*$) in any sequential theory `T` over a finite computable language `L : Language.{0, 0}` (`[Finite L.Symbols] [ComputableLanguage L]`), establishing partial satisfaction and partial truth predicates for $\Sigma_n^*$ and $\Pi_n^*$ formulas.

**Main declarations**

- `FirstOrder.Language.seqTrueFormula`, `FirstOrder.Language.seqTrueFormula_def`, `FirstOrder.Language.realize_seqTrueFormula_zero_iff`, `FirstOrder.Language.realize_seqTrueFormula_iff`, `FirstOrder.Language.isExtensional_seqTrueFormula`: unary `L`-formula defining partial truth for $\Sigma_n^*$ sentences via `seqSatSigmaF L I β n`.
- `FirstOrder.Language.seqTruePiFormula`, `FirstOrder.Language.seqTruePiFormula_def`, `FirstOrder.Language.realize_seqTruePiFormula_zero_iff`, `FirstOrder.Language.realize_seqTruePiFormula_iff`, `FirstOrder.Language.isExtensional_seqTruePiFormula`: dual unary `L`-formula defining partial truth for $\Pi_n^*$ sentences via `seqSatPiF L I β n`.
- `FirstOrder.Language.realize_seqSatSigmaF_encodeBoundedFormula_iff`, `FirstOrder.Language.realize_seqSatPiF_encodeBoundedFormula_iff`, `FirstOrder.Language.realize_seqTrueFormula_encodeSentence_iff`, `FirstOrder.Language.realize_seqTruePiFormula_encodeSentence_iff`: semantic correctness on standard $\Sigma_n^*$ and $\Pi_n^*$ formulas and sentences in every model of `T`.
- `FirstOrder.Language.hasTruthPredicateFor_seqTrueFormula_isSigmaStar`, `FirstOrder.Language.hasTruthPredicateFor_seqTrueFormula_succ_isPiStar`, `FirstOrder.Language.hasTruthPredicateFor_seqTruePiFormula_isPiStar`: partial truth predicates over `T` relative to a `paMinusTheory`-interpretation `I` with `pudlakSeqExtensionSentence I β`.
- `FirstOrder.Language.hasTruthPredicateFor_isSigmaStar_of_isSequentialVia`, `FirstOrder.Language.hasTruthPredicateFor_isPiStar_of_isSequentialVia`, `FirstOrder.Language.hasTruthPredicateFor_isSigmaStar_of_isSequential`, `FirstOrder.Language.hasTruthPredicateFor_isPiStar_of_isSequential`, `FirstOrder.Language.hasTruthPredicateFor_isSigmaStar_of_entails_sequential`, `FirstOrder.Language.exists_computable_hasTruthPredicateFor_isSigmaStar_of_isSequential`, `FirstOrder.Language.exists_computable_hasTruthPredicateFor_isSigmaStar_of_entails_sequential`: every sequential theory `T` (and any theory entailing it) admits partial truth predicates for $\Sigma_n^*$ and $\Pi_n^*$ sentences relative to its arithmetic interpretation `I`.
- `FirstOrder.Language.seqSatSigmaF_nat_witness`, `FirstOrder.Language.seqTrueFormula_nat_witness`, `FirstOrder.Language.hasTruthPredicateFor_seqTrueFormula_nat_witness`: `[Nontrivial]` positive and negative witnesses on `ℕ` over `peanoTheory`.

**Literature-linked results**

- *theorem, close match* — Extensional unary partial truth formulas for Sigma_n^* and Pi_n^* sentences in sequential theories over finite computable languages. (2 declarations; Pudlák 1985; Hájek & Pudlák 1993)
- *theorem, close match* — Every sequential theory over a finite signature admits definable partial satisfaction and partial truth predicates for Sigma_n^* and Pi_n^* formulas and sentences. (10 declarations; Pudlák 1985; Hájek & Pudlák 1993; Visser 1993)

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Pudlák 1985](https://doi.org/10.2307/2274231), *Cuts, consistency statements and interpretations*; [Visser 1993](https://doi.org/10.1007/bf01387407), *The unprovability of small inconsistency*


### Solovay Cut Helper and Finite Array Concatenation

`PaperLib.ModelTheory.SequentialTheory.FactFArray` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/SequentialTheory/FactFArray.lean) · 10 public theorems · 7 definitions · 747 lines

This module provides explicit Solovay cut shortening (`solovayCutF`) and an array coding layer (`isSeqArrayF`, `inSeqArrayF`) with a $T$-provable definable cut `seqCutConcatF` over any sequential theory `T` interpreting `paMinusTheory`:

1. **Solovay cut helper (`solovayCutF`)**: explicit unary cut-shortening formula whose definable-cut property and reduction are proved without introducing proof terms inside syntax.
2. **Array representation and concatenation (`isSeqArrayF`, `inSeqArrayF`, `seqCutConcatF`)**: provably in `T`, finite arrays indexed by `0 .. len - 1` with `len ∈ seqCutConcatF` support singleton creation (`exists_seqArray_singleton`), single-element extension (`exists_seqArray_extend`), and arbitrary-length concatenation (`exists_seqArray_concat`) using only `paMinusTheory` and `pudlakSeqExtensionSentence` (with zero induction axioms).

**Main declarations**

- `FirstOrder.Language.Theory.InterpretsVia.to_robinsonQ_of_paMinus`: downgrades `T.InterpretsVia paMinusTheory I` to `T.InterpretsVia robinsonQ I`.
- `FirstOrder.Language.solovayCutF`, `FirstOrder.Language.isDefinableCut_solovayCutF`: explicit Solovay cut-shortening formula and verification theorem.
- `FirstOrder.Language.isSeqArrayF`, `FirstOrder.Language.inSeqArrayF`, `FirstOrder.Language.seqCutConcatF`, `FirstOrder.Language.isDefinableCut_seqCutConcatF`: array predicates and concatenation definable cut.
- `FirstOrder.Language.exists_seqArray_singleton`, `FirstOrder.Language.exists_seqArray_extend`, `FirstOrder.Language.exists_seqArray_concat`: singleton, extension, and concatenation lemmas.
- `FirstOrder.Language.seqCutConcatF_nat_witness`: `[Nontrivial]` witness on `ℕ`.

**Literature-linked results**

- *theorem, close match* — Explicit Solovay cut-shortening construction and T-provable definable cut supporting singleton, extension, and concatenation operations on coded finite arrays. (6 declarations; Pudlák 1985; Hájek & Pudlák 1993; Nelson 1986)

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Nelson 1986](https://doi.org/10.1515/9781400858927), *Predicative Arithmetic*; [Pudlák 1985](https://doi.org/10.2307/2274231), *Cuts, consistency statements and interpretations*


### Arithmetic Code Formulas, Cut Intersection, and Tuple Coding Helpers

`PaperLib.ModelTheory.SequentialTheory.FactFBase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/SequentialTheory/FactFBase.lean) · 78 public theorems · 32 definitions · 1,364 lines

This module provides reusable building blocks for partial satisfaction in sequential theories:

1. **Arithmetic syntax-code formulas (`FirstOrder.Arithmetic`)**: bounded arithmetic formulas `varCodeF`, `falsumCodeF`, `equalCodeF`, `impCodeF`, `allCodeF`, `funcCodeF`, `relCodeF`, `maxF`, `isOneF`, `succF`, `max1F`, `max1SuccF`, together with uniqueness, disjointness, and strict subcode descent inequalities over `paMinusTheory`.
2. **Cut intersection and truth-predicate lifting**: `FirstOrder.Language.SyntacticInterpretation.IsDefinableCut.inf`, `FirstOrder.Language.SyntacticInterpretation.IsDefinableCut.evalNumeral_mem`, and `FirstOrder.Language.Theory.HasTruthPredicateFor.of_restrictCut`.
3. **Bounded quantifier, substitution, tuple, and environment-extension combinators**: `exsN`, `allsN`, `conjFin`, `disjFin`, `subst1`..`subst4`, `domTerm`, `eqTerms`, `transArith1`..`transArith4`, `seqEntryAt`, `isEnvExtendF`, `isTuple2F`, `isTuple4F`, together with complete realization characterizations and sequential existence theorems.

**Public declarations** (extracted from source; the module docstring lists none)

`varCodeF`, `falsumCodeF`, `pair2CodeF`, `equalCodeF`, `impCodeF`, `allCodeF`, `taggedTripleCodeF`, `funcCodeF`, `relCodeF`, `maxF`, `isOneF`, `succF`, `max1F`, `max1SuccF`, `realize_varCodeF_iff`, `realize_falsumCodeF_iff`, `realize_pair2CodeF_iff`, `realize_equalCodeF_iff`, `realize_impCodeF_iff`, `realize_allCodeF_iff`, `realize_taggedTripleCodeF_iff`, `realize_funcCodeF_iff`, `realize_relCodeF_iff`, `realize_maxF_iff`, `realize_isOneF_iff`, `realize_succF_iff`, `realize_max1F_iff`, `realize_max1SuccF_iff`, `realize_varCodeF_nat`, `realize_falsumCodeF_nat`, `realize_equalCodeF_nat`, `realize_impCodeF_nat`, `realize_allCodeF_nat`, `realize_funcCodeF_nat`, `realize_relCodeF_nat`, `two_mul_add_one_inj_paMinus`, `existsUnique_pair2CodeF_of_paMinus`, `existsUnique_taggedTripleCodeF_of_paMinus`, `pair2CodeF_inj_of_paMinus`, `taggedTripleCodeF_inj_of_paMinus` …

**Literature-linked results**

- *theorem, close match* — Closure of definable cuts under intersection, lifting of partial truth predicates from restricted cuts, and sequential tuple and environment extension lemmas. (6 declarations; Pudlák 1985; Hájek & Pudlák 1993)

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*; [Pudlák 1985](https://doi.org/10.2307/2274231), *Cuts, consistency statements and interpretations*


### Inductive Satisfaction Cut and Compositional Clauses

`PaperLib.ModelTheory.SequentialTheory.FactFClauses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/SequentialTheory/FactFClauses.lean) · 16 public theorems · 6 definitions · 1,482 lines

This module defines the $T$-provable definable cut `seqCutSat L I β hI hSeq n` on which the signed witness-table formulas `seqSatSigmaF` and `seqSatPiF` agree on $\Sigma_n^* \cap \Pi_n^*$ and satisfy all Tarskian compositional clauses for formula codes in `seqCutSat`.

**Main declarations**

- `FirstOrder.Language.seqCutSat`, `FirstOrder.Language.isDefinableCut_seqCutSat`: $T$-provable definable cut refining `seqCutQF` (`seqCutSat_imp_seqCutQF`, `seqCutSat_imp_seqCutDepth`, `seqCutSat_imp_seqCutTerm`).
- `FirstOrder.Language.seqCutSat_realize_of_proj_eq`, `FirstOrder.Language.seqCutSat_downward_of_lt`: quotient extensionality and downward closure.
- `FirstOrder.Language.seqSatSigmaF_iff_seqSatPiF_of_mem_seqCutSat`, `FirstOrder.Language.seqSat_falsum_of_mem_seqCutSat`, `FirstOrder.Language.seqSat_equal_of_mem_seqCutSat`, `FirstOrder.Language.seqSat_rel_of_mem_seqCutSat`, `FirstOrder.Language.seqSatSigmaF_imp_of_mem_seqCutSat`, `FirstOrder.Language.seqSatPiF_imp_of_mem_seqCutSat`, `FirstOrder.Language.seqSatPiF_all_of_mem_seqCutSat`, `FirstOrder.Language.seqSatSigmaF_all_of_mem_seqCutSat`: Tarskian compositional clauses for `seqSatSigmaF` and `seqSatPiF` on `seqCutSat`.
- `FirstOrder.Language.seqCutSat_nat_witness`: `[Nontrivial]` positive and negative witnesses on `ℕ` over `peanoTheory`.

**Literature-linked results**

- *theorem, close match* — Definable satisfaction cut on which Sigma_n^* and Pi_n^* partial satisfaction agree on their intersection and satisfy Tarskian compositional laws. (9 declarations; Pudlák 1985; Hájek & Pudlák 1993)

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Pudlák 1985](https://doi.org/10.2307/2274231), *Cuts, consistency statements and interpretations*


### Finite-Language Computability, Nelson–Solovay Cut Shortening, and Pairing in $\mathsf{PA}^-$

`PaperLib.ModelTheory.SequentialTheory.FactFCut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/SequentialTheory/FactFCut.lean) · 18 public theorems · 17 definitions · 1,461 lines

This module provides the arithmetic and coding foundations for partial satisfaction in sequential theories:

1. **Finite-language computability witness**: `FirstOrder.Language.nonempty_computableLanguage_of_finite`.
2. **Nelson–Solovay cut shortening from $\mathsf{Q}$ to $\mathsf{PA}^-$**: `FirstOrder.Language.SyntacticInterpretation.restrictCut`, `FirstOrder.Language.SyntacticInterpretation.paCutFormula`, `FirstOrder.Language.SyntacticInterpretation.isDefinableCut_paCut`, `FirstOrder.Language.Theory.InterpretsVia.restrictCut_paCut`, `FirstOrder.Language.Theory.IsSequentialVia.restrictCut_paCut`, and `FirstOrder.Language.SyntacticInterpretation.IsDefinableCut.of_restrictCut`.
3. **Cantor pairing and syntax-code formulas in $\mathsf{PA}^-$**: totality, uniqueness, injectivity, and strict subterm/subformula bounds for `pairFormula`, together with bounded arithmetic formulas for Gödel syntax constructors (`varCodeF`, `funcCodeF`, `falsumCodeF`, `equalCodeF`, `relCodeF`, `impCodeF`, `allCodeF`, `listCodeF`).

**Public declarations** (extracted from source; the module docstring lists none)

`nonempty_computableLanguage_of_finite`, `SyntacticInterpretation.restrictCut`, `SyntacticInterpretation.restrictCut_def`, `SyntacticInterpretation.restrictCut_eqFormula`, `SyntacticInterpretation.restrictCut_funFormula`, `SyntacticInterpretation.restrictCut_relFormula`, `SyntacticInterpretation.mem_domSet_restrictCut_iff`, `SyntacticInterpretation.paCutFormula`, `SyntacticInterpretation.isDefinableCut_paCut`, `Theory.InterpretsVia.restrictCut_paCut`, `Theory.IsSequentialVia.restrictCut_paCut`, `SyntacticInterpretation.IsDefinableCut.of_restrictCut`, `existsUnique_pairFormula_of_paMinus`, `pairFormula_le_of_paMinus`, `pairFormula_inj_of_paMinus`, `lt_pairFormula_of_one_le`, `add_two_lt_pairFormula_of_three_le`, `listCodeFormula`, `listCodeFormula_lt_of_paMinus`, `realize_listCodeFormula_nat`, `listCodeFormula_inj_of_paMinus`

**Literature-linked results**

- *theorem, exact match* — Nelson-Solovay definable cut shortening an interpretation of Robinson's Q to an interpretation of PA^- while preserving Pudlák sequentiality. (4 declarations; Nelson 1986; Pudlák 1985; Hájek & Pudlák 1993; Ferreira & Ferreira 2013)
- *theorem, close match* — Totality, injectivity, and subcode inequalities for Cantor pairing and fixed-length list coding over PA^-. (4 declarations; Kaye 1991; Hájek & Pudlák 1993)

**Sources**: [Nelson 1986](https://doi.org/10.1515/9781400858927), *Predicative Arithmetic*; [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Pudlák 1985](https://doi.org/10.2307/2274231), *Cuts, consistency statements and interpretations*; [Ferreira & Ferreira 2013](https://doi.org/10.1017/s1079898600010660), *Interpretability in Robinson's Q*; [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*


### Definable Cut for Visser's Quantifier-Alternation Depth `starDepthCode`

`PaperLib.ModelTheory.SequentialTheory.FactFDepth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/SequentialTheory/FactFDepth.lean) · 10 public theorems · 12 definitions · 1,440 lines

This module constructs an arithmetic definable cut `seqCutDepth` on which Visser's quantifier-alternation depths `(sigmaStarDepthCode, piStarDepthCode)` are uniquely computed by formulas `sigmaDepthAt` and `piDepthAt` over any sequential theory `T` interpreting `paMinusTheory`.

**Main declarations**

- `FirstOrder.Language.seqLookupF`: `I`-extensional lookup predicate `seqLookupF I β` (`![d, c, w]`) via `extSeqFormula I β`.
- `FirstOrder.Language.sigmaDepthAt`, `FirstOrder.Language.piDepthAt`: binary formulas computing `sigmaStarDepthCode` and `piStarDepthCode` on bounded depth tables.
- `FirstOrder.Language.seqCutDepth`, `FirstOrder.Language.isDefinableCut_seqCutDepth`: a `T`-provable definable cut of `I` on which `sigmaDepthAt` and `piDepthAt` are total, `I`-extensional, uniquely functional, satisfy the syntactic depth recurrences for `impCodeF`, `allCodeF`, and atomic codes, and agree with `sigmaStarDepthCode` and `piStarDepthCode` on all standard numerals.

**Literature-linked results**

- *theorem, close match* — Definable cut on which internal depth tables uniquely evaluate Sigma^* and Pi^* quantifier-alternation depths and agree with standard syntactic depth. (3 declarations; Pudlák 1985; Hájek & Pudlák 1993)

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Pudlák 1985](https://doi.org/10.2307/2274231), *Cuts, consistency statements and interpretations*


### Quantifier-Free Satisfaction and Partial Truth Predicate

`PaperLib.ModelTheory.SequentialTheory.FactFQf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/SequentialTheory/FactFQf.lean) · 20 public theorems · 3 definitions · 672 lines

This module constructs level-0 (quantifier-free) satisfaction (`qfSatF`), quantifier-free truth (`qfTrueF`), and a $T$-provable definable cut `seqCutQF` for any sequential theory `T` over a finite computable language `L : Language.{0, 0}` (`[Finite L.Symbols] [ComputableLanguage L]`) interpreting `paMinusTheory`. Term subgoals are delegated directly to `seqTermValF` on `seqCutTerm` from `PaperLib.ModelTheory.SequentialTheory.FactFTerm`.

**Main declarations**

- `FirstOrder.Language.qfSatF`: binary `L`-formula `![c, env]` deciding quantifier-free formula code `c` under variable environment `env`.
- `FirstOrder.Language.qfTrueF`, `FirstOrder.Language.qfTrueF_def`, `FirstOrder.Language.isExtensional_qfTrueF`, `FirstOrder.Language.realize_qfTrueF_iff`: unary `L`-formula for quantifier-free truth.
- `FirstOrder.Language.seqCutQF`, `FirstOrder.Language.isDefinableCut_seqCutQF`, `FirstOrder.Language.seqCutQF_imp_seqCutTerm`, `FirstOrder.Language.seqCutQF_imp_seqCutDepth`, `FirstOrder.Language.seqCutQF_realize_of_proj_eq`: $T$-provable definable cut refining `seqCutTerm ⊓ seqCutDepth` on which `qfSatF` satisfies the Tarskian compositional clauses (`falsum`, `equal`, `rel`, `imp`) and agrees with `BoundedFormula.Realize` on all standard quantifier-free formulas (`realize_qfSatF_encodeBoundedFormula_iff`).
- `FirstOrder.Language.hasTruthPredicateFor_qfTrueF`, `FirstOrder.Language.hasTruthPredicateFor_qfTrueF_isSigmaStar_zero`, `FirstOrder.Language.hasTruthPredicateFor_qfTrueF_isPiStar_zero`: partial truth predicate `T.HasTruthPredicateFor I Γ (qfTrueF L I β)` for quantifier-free ($\Sigma_0^* / \Pi_0^*$) sentences.
- `FirstOrder.Language.qfSatF_nat_witness`, `FirstOrder.Language.qfTrueF_nat_witness`, `FirstOrder.Language.hasTruthPredicateFor_qfTrueF_nat_witness`: `[Nontrivial]` positive and negative witnesses on `ℕ` over `peanoTheory`.

**Literature-linked results**

- *theorem, close match* — Compositional quantifier-free satisfaction on a T-provable definable cut and partial truth predicate for quantifier-free (Sigma_0^* / Pi_0^*) sentences. (6 declarations; Pudlák 1985; Hájek & Pudlák 1993)

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Pudlák 1985](https://doi.org/10.2307/2274231), *Cuts, consistency statements and interpretations*


### Witness Tables and Signed Partial Satisfaction

`PaperLib.ModelTheory.SequentialTheory.FactFSat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/SequentialTheory/FactFSat.lean) · 19 public theorems · 14 definitions · 833 lines

This module defines the level-`n` $\Sigma_n^*$ and $\Pi_n^*$ partial satisfaction formulas `seqSatSigmaF` and `seqSatPiF` for any sequential theory `T` in a finite computable language `L : Language.{0, 0}` interpreting `paMinusTheory`:

1. **Bounded-depth predicates (`sigmaDepthLeF`, `piDepthLeF`)**: unary `L`-formulas bounding the $\Sigma^*$- and $\Pi^*$-alternation depth of a formula code inside `I.domFormula`.
2. **Signed witness tables (`hasQuadPolF`, `seqPosClauseF`, `seqNegClauseF`, `IsSeqWitnessTable`)**: `seqCutConcatF`-bounded finite arrays encoding 4-tuples `(c', k', e', pol')` witnessing positive/negative partial satisfaction steps.
3. **Partial satisfaction (`seqSatSigmaF`, `seqSatPiF`)**: mutually recursive $\Sigma_n^*$ and $\Pi_n^*$ partial satisfaction formulas (`![c, k, e]`), `I`-extensionality, and witness-table extension lemmas used to build `seqCutSat` in `FactFClauses`.

**Main declarations**

- `FirstOrder.Language.sigmaDepthLeF`, `FirstOrder.Language.piDepthLeF`, `FirstOrder.Language.sigmaDepthLeF_congr`, `FirstOrder.Language.piDepthLeF_congr`: depth-bound predicates and `I`-extensionality.
- `FirstOrder.Language.hasQuadPolF`, `FirstOrder.Language.seqPosClauseF`, `FirstOrder.Language.seqNegClauseF`, `FirstOrder.Language.IsSeqWitnessTable`: signed witness table predicates and extension lemmas (`isSeqWitnessTable_singleton`, `isSeqWitnessTable_extend`, `isSeqWitnessTable_concat_extend`).
- `FirstOrder.Language.seqSatSigmaF`, `FirstOrder.Language.seqSatPiF`, `FirstOrder.Language.seqSatSigmaF_congr`, `FirstOrder.Language.seqSatPiF_congr`: level-`n` $\Sigma_n^*$ and $\Pi_n^*$ partial satisfaction formulas (`![c, k, e]`).

**Literature-linked results**

- *theorem, close match* — Singleton, extension, and concatenation closure of signed witness tables and I-extensionality of Sigma_n^* and Pi_n^* partial satisfaction. (5 declarations; Pudlák 1985; Hájek & Pudlák 1993)

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Pudlák 1985](https://doi.org/10.2307/2274231), *Cuts, consistency statements and interpretations*


### Quantifier-Free Satisfaction Tables and Inductive Cut Construction

`PaperLib.ModelTheory.SequentialTheory.FactFTable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/SequentialTheory/FactFTable.lean) · 12 public theorems · 15 definitions · 986 lines

This module defines the quantifier-free satisfaction cell and table predicates (`isQfTableF`, `IsQfTable`, `SatCellProp`, `qfInductiveF`, `QfInductiveProp`) and proves extensionality, zero, and successor closure (`qfInductiveF_ind`) needed to build `seqCutQF` and `qfSatF` in `PaperLib.ModelTheory.SequentialTheory.FactFQf`.

**Public declarations** (extracted from source; the module docstring lists none)

`isZeroF`, `realize_isZeroF_iff`, `taggedWithListF`, `realize_taggedWithListF_iff`, `taggedWithListF_lt_of_paMinus`, `taggedWithListF_inj_of_paMinus`, `taggedWithListF_ne_falsumCode_of_paMinus`, `taggedWithListF_ne_pair2Code_of_paMinus`, `transArithVec`, `relSymEquiv`, `hasRelCodeF`, `hasPair2CodeF`, `equalSatBranch`, `impSatBranch`, `relSatBranch`, `satCellCond`, `SatCellProp`, `isQfTableF`, `IsQfTable`, `isQfTable_iff`, `realize_isQfTableF_iff`, `qfInductiveF`, `QfInductiveProp`, `realize_qfInductiveF_iff`, `seqCutTerm_downward`, `satCellProp_uniq`, `qfInductiveF_ind`

**Literature-linked results**

- *theorem, close match* — Uniqueness and successor closure of quantifier-free satisfaction tables up to a code bound over sequential theories interpreting PA^-. (2 declarations; Pudlák 1985; Hájek & Pudlák 1993)

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Pudlák 1985](https://doi.org/10.2307/2274231), *Cuts, consistency statements and interpretations*


### Definable Cut and Bounded Evaluation Table for First-Order Terms

`PaperLib.ModelTheory.SequentialTheory.FactFTerm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/SequentialTheory/FactFTerm.lean) · 15 public theorems · 16 definitions · 1,424 lines

This module constructs an arithmetic definable cut `seqCutTerm` and a ternary term-evaluation formula `seqTermValF` (`![t, env, v]`) over any sequential theory `T` in a finite computable language `L` (`[Finite L.Symbols] [ComputableLanguage L]`) interpreting `paMinusTheory`.

**Main declarations**

- `FirstOrder.Language.encode_inr_fin`: Gödel encoding `2 * j.1 + 1` of `Sum.inr j`.
- `FirstOrder.Language.varOddCodeF`, `FirstOrder.Language.varOddCodeF_def`, `FirstOrder.Language.realize_varOddCodeF_iff`, `FirstOrder.Language.realize_varOddCodeF_nat`: arithmetic formula recognizing odd variable codes `varCode (2 * v + 1)`.
- `FirstOrder.Language.seqTermValF`: ternary formula evaluating term code `t` under environment `env` to ambient element `v` using finite evaluation tables via `extSeqFormula`.
- `FirstOrder.Language.seqCutTerm`, `FirstOrder.Language.isDefinableCut_seqCutTerm`, `FirstOrder.Language.seqCutTerm_realize_of_proj_eq`: `T`-provable definable cut of `I` on which `seqTermValF` is `I`-extensional, total, uniquely functional in `M`, satisfies the Tarskian recursion clauses for variables and function symbols, and agrees with `Term.realize` on every standard term `t : L.Term (Empty ⊕ Fin k)`.
- `FirstOrder.Language.varOddCodeF_nat_witness`, `FirstOrder.Language.seqCutTerm_nat_witness`, `FirstOrder.Language.seqTermValF_nat_witness`: `[Nontrivial]` positive and negative witnesses on `ℕ`.

**Literature-linked results**

- *theorem, close match* — Existence, uniqueness, Tarskian recursion clauses, and soundness on standard term codes for term evaluation on a T-provable definable cut. (5 declarations; Pudlák 1985; Hájek & Pudlák 1993)

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Pudlák 1985](https://doi.org/10.2307/2274231), *Cuts, consistency statements and interpretations*


### First-Order Language Equivalence and Axiomatization of $\mathsf{ZFC}$

`PaperLib.ModelTheory.SequentialTheory.FirstOrderZFC` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/SequentialTheory/FirstOrderZFC.lean) · 73 public theorems · 19 definitions · 878 lines

This module establishes the canonical isomorphism between `FirstOrder.Language.set` and `FirstOrder.Language.setTheory` ($\mathcal{L}_\in$) and develops `FirstOrder.SetTheory.ZFC.zfcTheory`:

1. **Language equivalence (`Language.set` vs `Language.setTheory`)**: `setToSetTheory`, `setTheoryToSet`, `setEquivSetTheory`, `IsExpansionOn` compatibility, and realization transport across `ZFSet`, `ZFClass`, `ZFSet.classSubstructure`, and arbitrary structures.
2. **Formula combinators**: `setMemFormula`, `setBdAllMem`, `setBdExMem`, `setSubstBound`, and `zfcPairFormula` (Kuratowski ordered pair) with full realization characterizations.
3. **First-order $\mathsf{ZFC}$ axioms (`ZFC.zfcTheory`)**: `zfcExtensionality`, `zfcEmptySet`, `zfcPairing`, `zfcUnion`, `zfcFoundation`, `zfcPowerset`, `zfcInfinity`, `zfcSeparationSentence`, `zfcReplacementSentence`, `zfcChoice`, and `zfcTheory`, realization equivalences, derived rules (`zfc_ext` through `zfc_mem_asym`), and the finite nontrivial negative witness `exists_nontrivial_not_models_zfcTheory`.

**Public declarations** (extracted from source; the module docstring lists none)

`setToSetTheory`, `setToSetTheory_def`, `setTheoryToSet`, `setTheoryToSet_def`, `setToSetTheory_onRelation`, `setTheoryToSet_onRelation`, `setToSetTheory_comp_setTheoryToSet`, `setTheoryToSet_comp_setToSetTheory`, `setToSetTheory_injective`, `setTheoryToSet_injective`, `setEquivSetTheory`, `setEquivSetTheory_def`, `setEquivSetTheory_toLHom`, `setEquivSetTheory_invLHom`, `isExpansionOn_setToSetTheory_of_relMap`, `isExpansionOn_setTheoryToSet_of_relMap`, `realize_onBoundedFormula_setToSetTheory`, `realize_onBoundedFormula_setTheoryToSet`, `realize_onSentence_setToSetTheory`, `realize_onSentence_setTheoryToSet`, `realize_onBoundedFormula_setToSetTheory_classSubstructure`, `realize_onBoundedFormula_setTheoryToSet_classSubstructure`, `realize_setToSetTheory_classSubstructure_iff`, `realize_setTheoryToSet_classSubstructure_iff`, `setMemFormula`, `setMemFormula_def`, `realize_setMemFormula`, `setBdAllMem`, `setBdAllMem_def`, `realize_setBdAllMem`, `setBdExMem`, `setBdExMem_def`, `realize_setBdExMem`, `setSubstBound`, `realize_setSubstBound`, `zfcPairFormula`, `zfcPairFormula_def`, `realize_zfcPairFormula_iff`, `zfcExtensionality`, `zfcExtensionality_def` …

**Literature-linked results**

- *theorem, exact match* — Derived set-theoretic rules and well-foundedness consequences (irreflexivity and asymmetry of membership) in models of first-order ZFC. (8 declarations; Jech 2003; Kunen 1980)

**Sources**: [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*


### Syntactic Formula Hierarchies for First-Order Theories

`PaperLib.ModelTheory.SequentialTheory.Hierarchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/SequentialTheory/Hierarchy.lean) · 211 public theorems · 23 definitions · 1,389 lines

Flags: 3 formalization caveats

This module develops three syntactic quantifier-alternation hierarchies on `FirstOrder.Language.BoundedFormula` for sequential theories, bounded arithmetic, and Kripke–Platek / Zermelo–Fraenkel set theory, together with Gödel-code computability for the unbounded alternation hierarchy $\Sigma_n^* / \Pi_n^*$:

1. **Quantifier-alternation depth hierarchy $\Sigma_n^* / \Pi_n^*$**: `starDepth`, `sigmaStarDepth`, `piStarDepth`, `IsSigmaStar`, `IsPiStar`, level-`0` characterization as `IsQF`, closure, duality, inclusion of prenex `IsSigma` and `IsPi`, primitive recursive `starDepthCode`, `computablePred_theoryCodes_of_depth`, `computablePred_isSigmaStar_codes`, and `computablePred_isPiStar_codes`.
2. **Collapsing-depth combinator and arithmetical hierarchy $\Sigma_n / \Pi_n$ over $\Delta_0$**: `collapseDepth`, `arithDepth`, `arithSigmaDepth`, `arithPiDepth`, `IsArithSigma`, `IsArithPi` over `[L.IsOrdered]`, characterization of level `0` as `IsOrderDelta0`, closure, duality, and sharpness separation `exists_isOrderSigma1_not_isArithSigma_one` from `IsOrderSigma1`.
3. **Lévy hierarchy $\Delta_0^{\mathrm{Levy}} / \Sigma_n^{\mathrm{Levy}} / \Pi_n^{\mathrm{Levy}}$**: `instComputableLanguageSetTheory`, `bdAllMem`, `bdExMem`, `IsLevyDelta0`, `levyDepth`, `levySigmaDepth`, `levyPiDepth`, `IsLevySigma`, `IsLevyPi`, characterization of level `0` as `IsLevyDelta0`, closure, and duality.
4. **Strict hierarchy separation and nontriviality witnesses**: `instNontrivialBoundedFormula`, `altDepthWitness`, and level-by-level positive and negative separation witnesses `exists_isSigmaStar_and_not_isSigmaStar`, `exists_isArithSigma_and_not_isArithSigma`, and `exists_isLevySigma_and_not_isLevySigma`.

**Main declarations**

- `FirstOrder.Language.BoundedFormula.starDepth`, `FirstOrder.Language.BoundedFormula.sigmaStarDepth`, `FirstOrder.Language.BoundedFormula.piStarDepth`, `FirstOrder.Language.BoundedFormula.IsSigmaStar`, `FirstOrder.Language.BoundedFormula.IsPiStar`, `FirstOrder.Language.starDepthCode`, `FirstOrder.Language.sigmaStarDepthCode`, `FirstOrder.Language.piStarDepthCode`, `FirstOrder.Language.computablePred_theoryCodes_of_depth`, `FirstOrder.Language.computablePred_isSigmaStar_codes`, `FirstOrder.Language.computablePred_isPiStar_codes`: Visser quantifier-alternation depth hierarchy and effective code recognizers.
- `FirstOrder.Language.BoundedFormula.collapseDepth`, `FirstOrder.Language.BoundedFormula.arithDepth`, `FirstOrder.Language.BoundedFormula.arithSigmaDepth`, `FirstOrder.Language.BoundedFormula.arithPiDepth`, `FirstOrder.Language.BoundedFormula.IsArithSigma`, `FirstOrder.Language.BoundedFormula.IsArithPi`, `FirstOrder.Language.BoundedFormula.exists_isOrderSigma1_not_isArithSigma_one`: arithmetical hierarchy over `IsOrderDelta0` and separation from `IsOrderSigma1`.
- `FirstOrder.Language.instComputableLanguageSetTheory`, `FirstOrder.Language.BoundedFormula.bdAllMem`, `FirstOrder.Language.BoundedFormula.bdExMem`, `FirstOrder.Language.BoundedFormula.IsLevyDelta0`, `FirstOrder.Language.BoundedFormula.levyDepth`, `FirstOrder.Language.BoundedFormula.levySigmaDepth`, `FirstOrder.Language.BoundedFormula.levyPiDepth`, `FirstOrder.Language.BoundedFormula.IsLevySigma`, `FirstOrder.Language.BoundedFormula.IsLevyPi`: Lévy hierarchy on `Language.setTheory`.
- `FirstOrder.Language.BoundedFormula.instNontrivialBoundedFormula`, `FirstOrder.Language.BoundedFormula.altDepthWitness`, `FirstOrder.Language.BoundedFormula.exists_isSigmaStar_and_not_isSigmaStar`, `FirstOrder.Language.BoundedFormula.exists_isArithSigma_and_not_isArithSigma`, `FirstOrder.Language.BoundedFormula.exists_isLevySigma_and_not_isLevySigma`: nontriviality and strict hierarchy separation witnesses across all three hierarchies.

**Literature-linked results**

- *theorem, close match* — Simultaneous non-prenex quantifier-alternation depth hierarchy Sigma_n^*/Pi_n^* and primitive recursive Gödel-code recognizers. (2 declarations; Hájek & Pudlák 1993; Pudlák 1985; Visser 1993)
- *theorem, close match* — Syntactic arithmetical quantifier hierarchy Sigma_n/Pi_n collapsing bounded Delta_0 formulas to depth 0 over ordered languages. (2 declarations; Hájek & Pudlák 1993; Kaye 1991; Kleene 1943)
- *theorem, exact match* — Lévy hierarchy Delta_0 / Sigma_n / Pi_n of set-theoretic formulas with bounded membership quantifiers. (1 declaration; Lévy 1965; Barwise 1975; Jech 2003)

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Lévy 1965](https://doi.org/10.1090/memo/0057), *A hierarchy of formulas in set theory*; [Barwise 1975](https://doi.org/10.1007/978-3-662-11035-5), *Admissible Sets and Structures*; [Pudlák 1985](https://doi.org/10.2307/2274231), *Cuts, consistency statements and interpretations*; [Visser 1993](https://doi.org/10.1007/bf01387407), *The unprovability of small inconsistency*; [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*; [Kleene 1943](https://doi.org/10.1090/s0002-9947-1943-0007371-8), *Recursive Predicates and Quantifiers*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Effective Gödel Coding for Bounded-Quantifier Formula Hierarchies

`PaperLib.ModelTheory.SequentialTheory.HierarchyCoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/SequentialTheory/HierarchyCoding.lean) · 21 public theorems · 14 definitions · 857 lines

Flags: 6 formalization caveats

This module constructs primitive recursive Gödel-code evaluators and `ComputablePred` sentence-code recognizers for bounded-quantifier syntactic hierarchies on `FirstOrder.Language.BoundedFormula` introduced in `PaperLib.ModelTheory.SequentialTheory.Hierarchy`:

1. **Arithmetical hierarchy $\Sigma_n / \Pi_n$ over $\Delta_0$**: binary primitive recursive `arithDepthCode`, `arithSigmaDepthCode`, `arithPiDepthCode` recognizing bounded quantifiers `bdAllLe` and `bdExLe` at every bound-variable scope `k`, soundness theorem `arithDepthCode_encodeBoundedFormula`, and sentence-code computability theorems `computablePred_isArithSigma_codes_of`, `computablePred_isArithPi_codes_of`, `computablePred_isArithSigma_codes`, and `computablePred_isArithPi_codes`.
2. **Lévy hierarchy $\Sigma_n^{\mathrm{Levy}} / \Pi_n^{\mathrm{Levy}}$ over $\Delta_0^{\mathrm{Levy}}$**: binary primitive recursive `levyDepthCode`, `levySigmaDepthCode`, `levyPiDepthCode` recognizing `bdAllMem` at bound-variable scope `k`, soundness theorem `levyDepthCode_encodeBoundedFormula`, and sentence-code computability theorems `computablePred_isLevySigma_codes` and `computablePred_isLevyPi_codes`.
3. **Nontrivial Gödel-code separation witnesses**: level-by-level positive and negative sentence code witnesses `exists_mem_and_notMem_isSigmaStar_codes`, `exists_mem_and_notMem_isArithSigma_codes`, and `exists_mem_and_notMem_isLevySigma_codes` on `ℕ`.

**Main declarations**

- `FirstOrder.Language.arithDepthCode`, `FirstOrder.Language.arithSigmaDepthCode`, `FirstOrder.Language.arithPiDepthCode`, `FirstOrder.Language.primrec₂_arithDepthCode`, `FirstOrder.Language.arithDepthCode_encodeBoundedFormula`, `FirstOrder.Language.arithSigmaDepthCode_encodeBoundedFormula`, `FirstOrder.Language.arithPiDepthCode_encodeBoundedFormula`, `FirstOrder.Language.computablePred_isArithSigma_codes_of`, `FirstOrder.Language.computablePred_isArithPi_codes_of`, `FirstOrder.Language.computablePred_isArithSigma_codes`, `FirstOrder.Language.computablePred_isArithPi_codes`: primitive recursive evaluators and computable sentence-code sets for the arithmetical hierarchy over `IsOrderDelta0`.
- `FirstOrder.Language.levyDepthCode`, `FirstOrder.Language.levySigmaDepthCode`, `FirstOrder.Language.levyPiDepthCode`, `FirstOrder.Language.primrec₂_levyDepthCode`, `FirstOrder.Language.levyDepthCode_encodeBoundedFormula`, `FirstOrder.Language.levySigmaDepthCode_encodeBoundedFormula`, `FirstOrder.Language.levyPiDepthCode_encodeBoundedFormula`, `FirstOrder.Language.computablePred_isLevySigma_codes`, `FirstOrder.Language.computablePred_isLevyPi_codes`: primitive recursive evaluators and computable sentence-code sets for the Lévy hierarchy on `Language.setTheory`.
- `FirstOrder.Language.exists_mem_and_notMem_isSigmaStar_codes`, `FirstOrder.Language.exists_mem_and_notMem_isArithSigma_codes`, `FirstOrder.Language.exists_mem_and_notMem_isLevySigma_codes`: strict sentence-code separation witnesses across every level `n : ℕ`.

**Literature-linked results**

- *theorem, close match* — Primitive recursive computation of arithmetical Sigma_n/Pi_n depth on Gödel codes and computability of Sigma_n and Pi_n sentence-code sets. (4 declarations; Hájek & Pudlák 1993; Kaye 1991)
- *theorem, close match* — Primitive recursive computation of Lévy Sigma_n/Pi_n depth on set-theoretic Gödel codes and computability of Lévy hierarchy sentence codes. (4 declarations; Lévy 1965; Barwise 1975)

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Barwise 1975](https://doi.org/10.1007/978-3-662-11035-5), *Admissible Sets and Structures*; [Lévy 1965](https://doi.org/10.1090/memo/0057), *A hierarchy of formulas in set theory*; [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*


### Bounded Arithmetic $\mathrm{I}\Delta_0$ and Exponentiation $\mathsf{Exp}$

`PaperLib.ModelTheory.SequentialTheory.IDelta0Exp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/SequentialTheory/IDelta0Exp.lean) · 64 public theorems · 29 definitions · 1,413 lines

Flags: 2 formalization caveats

Formalizes `FirstOrder.Arithmetic.iDelta0Theory` ($\mathrm{I}\Delta_0$) and `FirstOrder.Arithmetic.iDelta0ExpTheory` ($\mathrm{I}\Delta_0 + \mathsf{Exp}$) over `FirstOrder.Language.arithmetic`: soundness on `ℕ` and `peanoTheory`, interpretability of `robinsonQ` and `theoryR`, computable enumerability (`Theory.IsRE`), $\Delta_0$-induction, Euclidean division (`divM`, `modM`), and internal exponentiation `pow2`.

**Main declarations**

- `delta0InductionSchema`, `iDelta0Theory`, `betaRemFormula`, `expWitnessFormula`, `expGraphFormula`, `expSentence`, `iDelta0ExpTheory`.
- `Nat.models_iDelta0Theory`, `Nat.models_iDelta0ExpTheory`, `models_iDelta0ExpTheory_of_models_peanoTheory`, `iDelta0Theory_interpretsVia_robinsonQ`, `iDelta0ExpTheory_interpretsVia_robinsonQ`, `iDelta0ExpTheory_interpretsVia_theoryR`, `delta0InductionSchema_isRE`, `iDelta0Theory_isRE`, `iDelta0ExpTheory_isRE`.
- `realize_delta0_induction`, `existsUnique_divMod_of_models_iDelta0`, `divM`, `modM`, `betaRemFormula_exists`, `betaRemFormula_unique`, `expGraphFormula_zero_iff`, `expGraphFormula_unique`, `expGraphFormula_succ_iff`, `expGraphFormula_nat_iff`.
- `pow2`, `pow2_zero`, `pow2_succ`, `pow2_pos`, `pow2_add`, `pow2_strictMono`, `lt_pow2`, `pow2_natCast`, `pow2_le_of_expWitness`.

**Literature-linked results**

- *theorem, exact match* — Delta_0-induction, existence and uniqueness of Euclidean division in I*Delta_0, and functionality and algebraic laws of 2^x in I*Delta_0 + Exp. (9 declarations; Gaifman & Dimitracopoulos 1982; Hájek & Pudlák 1993; Kaye 1991)

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*; [Gaifman & Dimitracopoulos 1982](https://mathscinet.ams.org/mathscinet-getitem?mr=MR0675955), *Fragments of Peano's arithmetic and the MRDP theorem*; [Krajíček 1995](https://doi.org/10.1017/cbo9780511529948), *Bounded Arithmetic, Propositional Logic and Complexity Theory*; [Parikh 1971](https://doi.org/10.2307/2269958), *Existence and feasibility in arithmetic*


### Fragment $\mathrm{I}\Sigma_1$ and Sequentiality via Gödel's $\beta$-Function

`PaperLib.ModelTheory.SequentialTheory.ISigma1` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/SequentialTheory/ISigma1.lean) · 22 public theorems · 2 definitions · 692 lines

This module formalizes the first-order arithmetic fragment `FirstOrder.Arithmetic.iSigma1Theory` ($\mathrm{I}\Sigma_1$) over `FirstOrder.Language.arithmetic`, serving as the sequential base theory for iterated compositional truth extensions $\mathsf{CT}_\omega^-[\mathrm{I}\Sigma_1] + \mathsf{Int}$:

1. **Axiomatization and subtheory hierarchy**: defines `sigma1InductionSchema` (parametric induction for `IsArithSigma 1` formulas) and `iSigma1Theory` (`paMinusTheory ∪ sigma1InductionSchema`), proves `iDelta0Theory ⊆ iSigma1Theory ⊆ peanoTheory`, sound modeling on `ℕ`, and uniform arithmetical complexity bound `isArithSigma_four_of_mem_iSigma1Theory`.
2. **Coding and Pudlák sequentiality**: proves $\Pi_1$-induction, the $\Sigma_1$ least-number principle, Bézout's identity and two-modulus Chinese Remainder Theorem, totality and uniqueness of Gödel's `betaFormula` (`existsUnique_betaFormula_of_models_iSigma1`), $\beta$-base and $\beta$-sequence extension (`exists_betaFormula_base_of_models_iSigma1`, `exists_betaFormula_extend_of_models_iSigma1`), and sequentiality (`iSigma1Theory_isSequential`).
3. **Nontrivial separation witnesses**: establishes `Nat.models_iSigma1Theory` (`ℕ ⊨ iSigma1Theory`) and refutes `iSigma1Theory` on Kaye's nonstandard polynomial semiring `NonnegIntPoly` (`NonnegIntPoly.not_models_iSigma1Theory`, `not_entails_iSigma1Theory_paMinusTheory`).

**Main declarations**

- `FirstOrder.Arithmetic.sigma1InductionSchema`, `FirstOrder.Arithmetic.sigma1InductionSchema_def`, `FirstOrder.Arithmetic.mem_sigma1InductionSchema_iff`, `FirstOrder.Arithmetic.delta0InductionSchema_subset_sigma1InductionSchema`, `FirstOrder.Arithmetic.sigma1InductionSchema_subset_peanoInductionSchema`.
- `FirstOrder.Arithmetic.iSigma1Theory`, `FirstOrder.Arithmetic.iSigma1Theory_def`, `FirstOrder.Arithmetic.mem_iSigma1Theory_iff`, `FirstOrder.Arithmetic.models_iSigma1Theory_iff`, `FirstOrder.Arithmetic.iDelta0Theory_subset_iSigma1Theory`, `FirstOrder.Arithmetic.iSigma1Theory_subset_peanoTheory`, `FirstOrder.Arithmetic.isArithSigma_four_of_mem_iSigma1Theory`.
- `FirstOrder.Arithmetic.existsUnique_betaFormula_of_models_iSigma1`, `FirstOrder.Arithmetic.exists_betaFormula_base_of_models_iSigma1`, `FirstOrder.Arithmetic.exists_betaFormula_extend_of_models_iSigma1`, `FirstOrder.Arithmetic.iSigma1Theory_isSequential`.
- `Nat.models_iSigma1Theory`, `FirstOrder.Arithmetic.NonnegIntPoly.not_models_iSigma1Theory`, `FirstOrder.Arithmetic.iSigma1Theory_ne_paMinusTheory`, `FirstOrder.Arithmetic.not_entails_iSigma1Theory_paMinusTheory`.

**Literature-linked results**

- *theorem, exact match* — Axiomatization of I*Sigma_1 as PA^- plus parametric Sigma_1-induction and subtheory inclusions between I*Delta_0, I*Sigma_1, and PA. (3 declarations; Hájek & Pudlák 1993; Kaye 1991)
- *theorem, exact match* — Totality and one-step sequence extension of Gödel's beta-function in I*Sigma_1, Pudlák sequentiality of I*Sigma_1, and failure in Kaye's Z[X]^+. (6 declarations; Gödel 1931; Hájek & Pudlák 1993; Kaye 1991; Pudlák 1985)

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*; [Gödel 1931](https://doi.org/10.1007/bf01700692), *Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I*; [Pudlák 1985](https://doi.org/10.2307/2274231), *Cuts, consistency statements and interpretations*


### Internal Von Neumann Ordinals and Natural Numbers in Models of $\mathsf{ZFC}$

`PaperLib.ModelTheory.SequentialTheory.InternalOmega` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/SequentialTheory/InternalOmega.lean) · 17 public theorems · 2 definitions · 399 lines

This module defines the first-order formulas `FirstOrder.SetTheory.isOrdFormula` (transitive and $\in$-connected sets) and `FirstOrder.SetTheory.isNatFormula` (finite von Neumann ordinals) in `FirstOrder.Language.setTheory` and develops the theory of $\omega^M$ in any model `M ⊨ zfcTheory`:

1. **Formula definitions and semantics**: `isOrdFormula`, `isNatFormula`, and their realization characterizations `realize_isOrdFormula_iff` and `realize_isNatFormula_iff`.
2. **Closure, strict linear ordering, and predecessors**: `isOrd_empty`, `isNat_empty`, `isOrd_of_mem`, `isNat_of_mem`, `isOrd_succ`, `isNat_succ`, `isOrd_mem_trichotomous`, `isNat_mem_irrefl`, `isNat_mem_trans`, `isNat_mem_trichotomous`, and `isNat_pred_of_nonempty`.
3. **Existence of $\omega^M$ and definable least-element schema**: `exists_omega_set_of_models_zfcTheory` (constructing the internal set collecting all finite ordinals) and `isNat_least_of_models_zfcTheory` (for any parameter-rich formula $\psi$).

**Public declarations** (extracted from source; the module docstring lists none)

`isOrdFormula`, `isOrdFormula_def`, `realize_isOrdFormula_iff`, `isNatFormula`, `isNatFormula_def`, `realize_isNatFormula_iff`, `isOrd_empty`, `isNat_empty`, `isOrd_succ`, `isNat_succ`, `isNat_mem_trans`, `isOrd_of_mem`, `isNat_of_mem`, `isOrd_mem_trichotomous`, `isNat_mem_irrefl`, `isNat_mem_trichotomous`, `exists_omega_set_of_models_zfcTheory`, `isNat_pred_of_nonempty`, `isNat_least_of_models_zfcTheory`

**Literature-linked results**

- *theorem, exact match* — First-order membership formulas defining transitive epsilon-connected von Neumann ordinals and finite von Neumann ordinals. (2 declarations; Jech 2003; Kunen 1980)
- *theorem, exact match* — Strict linear ordering of internal ordinals, existence of the set omega^M of finite ordinals, predecessors, and definable least-element schema in models of ZFC. (7 declarations; Jech 2003; Kunen 1980)

**Sources**: [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*


### Iterated Compositional Truth $\mathsf{CT}_\omega^-[T]$ and Infinite-Language Counterexamples

`PaperLib.ModelTheory.SequentialTheory.IteratedTruth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/SequentialTheory/IteratedTruth.lean) · 26 public theorems · 9 definitions · 1,085 lines

Formalizes the $\omega$-iterated compositional truth theory $\mathsf{CT}_\omega^-[T]$ over a computable first-order language `L : Language.{0, 0}` with arithmetic interpretation `I` and sequence-coding formula `β`, building on `PaperLib.ModelTheory.SequentialTheory.IteratedTruthLang`:

1. **Compositional Truth Axioms & Sequentiality**: `IsCtOmegaAxiom`, `ctOmegaAxioms`, `ctOmegaTheory`, and preservation of `Theory.IsSequentialVia` / `Theory.IsSequential`.
2. **$\Sigma_n^*$ Complexity Bounds**: uniform `IsSigmaStar` bounds for `ctOmegaAxioms`, `ctOmegaTheory`, and `ctTruthSentence` (`isSigmaStar_ctOmegaAxioms_of_isQF`, `isSigmaStar_ctOmegaTheory_of_isQF`, `exists_isSigmaStar_ctOmegaAxioms`, `exists_isSigmaStar_ctOmegaTheory`).
3. **Tarski Biconditionals, `HasTruthPredicateFor`, and Completeness**: `realize_ctSatAtFormula_iff_of_models_ctOmegaTheory`, `models_ctOmegaTheory_iff_ctTruthSentence`, `hasTruthPredicateFor_ctOmegaTheory`, `ctOmegaTheory_union_ctTruthSentences_entails_iff`, and `exists_axiomatization_isSigmaStar_of_isComplete_ctOmegaTheory`.
4. **`[Nontrivial]` Positive & Negative Witnesses**: standard model `ctOmegaNatStructure` on `ℕ`, `nat_models_ctOmegaAxioms`, `exists_nontrivial_complete_ctOmegaTheory_model`, `exists_nontrivial_complete_bounded_ctOmega_extension`, `exists_nontrivial_not_models_ctOmegaAxioms`, and `not_isSequential_ctOmegaCompleteTheory_fin_two`.

**Main declarations**

- `FirstOrder.Language.IsCtOmegaAxiom`, `FirstOrder.Language.ctOmegaAxioms`, `FirstOrder.Language.ctOmegaTheory`, `FirstOrder.Language.Theory.IsSequentialVia.ctOmegaTheory`, `FirstOrder.Language.Theory.IsSequential.ctOmegaTheory`.
- `FirstOrder.Language.isSigmaStar_ctOmegaAxioms_of_isQF`, `FirstOrder.Language.isSigmaStar_ctOmegaTheory_of_isQF`, `FirstOrder.Language.isSigmaStar_ctTruthSentence_of_isQF`, `FirstOrder.Language.exists_isSigmaStar_ctOmegaAxioms`, `FirstOrder.Language.exists_isSigmaStar_ctOmegaTheory`.
- `FirstOrder.Language.realize_ctSatAtFormula_iff_of_models_ctOmegaTheory`, `FirstOrder.Language.models_ctOmegaTheory_iff_ctTruthSentence`, `FirstOrder.Language.hasTruthPredicateFor_ctOmegaTheory`, `FirstOrder.Language.ctOmegaTheory_union_truthEntailed_entails_iff`, `FirstOrder.Language.ctOmegaTheory_union_ctTruthSentences_entails_iff`, `FirstOrder.Language.exists_axiomatization_isSigmaStar_of_isComplete_ctOmegaTheory`.
- `FirstOrder.Language.ctOmegaNatStructure`, `FirstOrder.Language.nat_models_ctOmegaAxioms`, `FirstOrder.Language.exists_nontrivial_complete_ctOmegaTheory_model`, `FirstOrder.Language.exists_nontrivial_complete_bounded_ctOmega_extension`, `FirstOrder.Language.exists_nontrivial_not_models_ctOmegaAxioms`, `FirstOrder.Language.not_isSequential_ctOmegaCompleteTheory_fin_two`.

**Literature-linked results**

- *theorem, close match* — Typed omega-stage compositional truth axioms CT_omega^-[T] over a base theory T with arithmetic interpretation I and sequence-coding formula beta. (2 declarations; Halbach 2011; Leigh 2015; Kotlarski, Krajewski & Lachlan 1981)
- *theorem, close match* — Uniform Tarski biconditionals at every finite truth stage, bounded quantifier-alternation complexity of CT_omega^-[T], and complete bounded-depth sequential extensions in infinite languages. (8 declarations; Halbach 2011; Leigh 2015)

**Sources**: Halbach 2011, *Axiomatic Theories of Truth*; [Leigh 2015](https://doi.org/10.1017/jsl.2015.27), *Conservativity for theories of compositional truth via cut elimination*; [Kotlarski, Krajewski & Lachlan 1981](https://doi.org/10.4153/cmb-1981-045-3), *Construction of Satisfaction Classes for Nonstandard Models*


### $\mathsf{CT}_\omega^-[\mathrm{I}\Sigma_1] + \mathsf{Int}$ and Infinite-Language Counterexamples

`PaperLib.ModelTheory.SequentialTheory.IteratedTruthExamples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/SequentialTheory/IteratedTruthExamples.lean) · 17 public theorems · 3 definitions · 970 lines

This module constructs complete bounded-complexity sequential theories in infinite signatures over the $\omega$-iterated compositional truth framework `PaperLib.ModelTheory.SequentialTheory.IteratedTruth` and `PaperLib.ModelTheory.SequentialTheory.ISigma1`:

1. **Ordered-language & hierarchy bridges**: equips `ctExtendLanguage L Idx` with `Language.IsOrdered`, bridges `BoundedFormula.IsSigmaStar` to `BoundedFormula.IsArithSigma`, shows `lhomBaseCtOmega` preserves `IsArithSigma`, and records `isSequentialVia_iSigma1Theory` for `(SyntacticInterpretation.id Language.arithmetic, ctNatBeta)`.
2. **Internal induction $\mathsf{Int}$ and $\mathsf{CT}_\omega^-[\mathrm{I}\Sigma_1] + \mathsf{Int}$**: defines `internalHoldsAt`, `internalInductionSentence`, and `ctOmegaISigma1Int`, proves `ctOmegaISigma1Int_isSequential`, `ctOmegaISigma1Int_isArithSigma`, and `exists_bounded_axiomatization_of_isComplete_ctOmegaISigma1Int`.
3. **Semantic realization, $\mathsf{PA}$ entailment, and `[Nontrivial]` witnesses**: proves `realize_internalHoldsAt_iff`, `ctOmegaISigma1Int_entails_peanoTheory`, `nat_models_ctOmegaISigma1Int`, `ctOmegaISigma1Int_isSatisfiable`, and `[Nontrivial]` negative separation witnesses on `ℕ` (everywhere-false truth predicates) and `NonnegIntPoly`.

**Main declarations**

- `FirstOrder.Language.instIsOrderedCtExtend`, `FirstOrder.Language.BoundedFormula.IsSigmaStar.isArithSigma`, `FirstOrder.Language.BoundedFormula.IsArithSigma.onLHom_lhomBaseCtOmega`, `FirstOrder.Language.isSequentialVia_iSigma1Theory`.
- `FirstOrder.Language.internalHoldsAt`, `FirstOrder.Language.internalHoldsAt_def`, `FirstOrder.Language.internalInductionSentence`, `FirstOrder.Language.internalInductionSentence_def`, `FirstOrder.Language.ctOmegaISigma1Int`, `FirstOrder.Language.ctOmegaISigma1Int_def`, `FirstOrder.Language.mem_ctOmegaISigma1Int_iff`, `FirstOrder.Language.ctOmegaISigma1Int_isSequential`, `FirstOrder.Language.ctOmegaISigma1Int_isArithSigma`, `FirstOrder.Language.exists_bounded_axiomatization_of_isComplete_ctOmegaISigma1Int`.
- `FirstOrder.Language.realize_internalHoldsAt_iff`, `FirstOrder.Language.nat_models_ctOmegaISigma1Int`, `FirstOrder.Language.ctOmegaISigma1Int_isSatisfiable`, `FirstOrder.Language.ctOmegaISigma1Int_entails_peanoTheory`, `FirstOrder.Language.exists_nontrivial_not_models_ctOmegaISigma1Int_falsePred`, `FirstOrder.Language.nonnegIntPoly_not_models_ctOmegaISigma1Int`.

**Literature-linked results**

- *theorem, close match* — Entailment of full Peano Arithmetic from CT_omega^-[I*Sigma_1] + Int via internal truth induction, standard model soundness on Nat, and bounded-depth axiomatizability of extensions. (6 declarations; Halbach 2011; Leigh 2015; Łełyk & Wcisło 2017)

**Sources**: Halbach 2011, *Axiomatic Theories of Truth*; [Łełyk & Wcisło 2017](https://doi.org/10.1017/s1755020316000368), *Notes on bounded induction for the compositional truth predicate*; [Leigh 2015](https://doi.org/10.1017/jsl.2015.27), *Conservativity for theories of compositional truth via cut elimination*


### Iterated Compositional Truth Language, Stage Embeddings, and Coding Formulas

`PaperLib.ModelTheory.SequentialTheory.IteratedTruthLang` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/SequentialTheory/IteratedTruthLang.lean) · 47 public theorems · 26 definitions · 1,037 lines

This module defines the $\omega$-iterated truth language hierarchy `ctOmegaLanguage L`, stage sublanguages `ctStageLanguage L n`, `ComputableLanguage` instances preserving Gödel codes, and the compositional coding formulas used by `PaperLib.ModelTheory.SequentialTheory.IteratedTruth`:

1. **$\omega$-Stage Language Hierarchy & `ComputableLanguage`**: `ctExtendRelations`, `ctExtendLanguage`, `ctStageLanguage`, `ctOmegaLanguage`, unary truth predicates `ctTruthPred`, embeddings `lhomBaseCtOmega` / `lhomCtStage`, `infinite_relations_ctOmegaLanguage`, `ctExtendStructure`, `exists_ctStageLanguage_of_sentence`, and `ComputableLanguage` instances.
2. **Coding & Truth Formulas**: `ctCode`, `ctSeqEntryFormula`, `ctSeqAtNumeral`, `ctHasCodeFormula`, `ctSatAtFormula`, `ctSeqExtendFormula`, `ctTruthFormula`, and `ctTruthSentence`, together with their semantic characterization lemmas.
3. **$\Sigma_n^*$ Depth Infrastructure**: `CtStarBounded` and sharp `sigmaStarDepth` / `piStarDepth` bounds for `SyntacticInterpretation` translations and compositional coding formulas.

**Main declarations**

- `FirstOrder.Language.ctExtendRelations`, `FirstOrder.Language.ctExtendLanguage`, `FirstOrder.Language.ctStageLanguage`, `FirstOrder.Language.ctOmegaLanguage`, `FirstOrder.Language.ctTruthPred`, `FirstOrder.Language.lhomBaseCtOmega`, `FirstOrder.Language.lhomCtStage`, `FirstOrder.Language.infinite_relations_ctOmegaLanguage`, `FirstOrder.Language.ctExtendStructure`, `FirstOrder.Language.exists_ctStageLanguage_of_sentence`, `FirstOrder.Language.instComputableLanguageCtStage`, `FirstOrder.Language.instComputableLanguageCtOmega`.
- `FirstOrder.Language.ctCode`, `FirstOrder.Language.ctSeqEntryFormula`, `FirstOrder.Language.ctSeqAtNumeral`, `FirstOrder.Language.ctHasCodeFormula`, `FirstOrder.Language.ctSatAtFormula`, `FirstOrder.Language.ctSeqExtendFormula`, `FirstOrder.Language.ctTruthFormula`, `FirstOrder.Language.ctTruthSentence`.

**Literature-linked results**

- *theorem, close match* — Factorization of ctOmegaLanguage formulas through finite stages, Gödel-code invariance along stage inclusions, and uniform Sigma_n^* depth bounds. (5 declarations; Halbach 2011; Leigh 2015)

**Sources**: Halbach 2011, *Axiomatic Theories of Truth*; [Leigh 2015](https://doi.org/10.1017/jsl.2015.27), *Conservativity for theories of compositional truth via cut elimination*


### Kripke–Platek Set Theory $\mathsf{KP}$, Internal Satisfaction, and Lévy Partial Truth

`PaperLib.ModelTheory.SequentialTheory.KripkePlatek` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/SequentialTheory/KripkePlatek.lean) · 32 public theorems · 21 definitions · 1,267 lines

This module formalizes Kripke–Platek set theory without Infinity and with $\Pi_1^{\mathrm{Levy}}$-Foundation (`FirstOrder.SetTheory.kripkePlatekTheory`, $\mathsf{KP}$), establishes its effective enumerability (`kripkePlatekTheory_isRE`), soundness in the hereditarily finite sets $H_{\aleph_0} = V_\omega$, and nontriviality separation, and derives bound-variable substitution closure, $\Sigma_1^{\mathrm{Levy}}$-$\in$-induction, and $\Sigma_1^{\mathrm{Levy}}$-Collection in arbitrary models of $\mathsf{KP}$. Set-theoretic formulas, transitive-closure containment, finite-ordinal arithmetic interpreting $\mathsf{Q}$ and $\mathsf{R}$, internal set satisfaction $\mathrm{Sat}_{\mathrm{set}}$, and $\Sigma_n^{\mathrm{Levy}}$ partial truth predicates are developed in `PaperLib.ModelTheory.SequentialTheory.KripkePlatekSat`.

**Main declarations**

- `FirstOrder.SetTheory.kpExtensionality`, `kpEmptySet`, `kpPairing`, `kpUnion`, `kpSeparationSentence`, `kpCollectionSentence`, `kpFoundationSentence`, `kripkePlatekTheory`: axiomatization of $\mathsf{KP}$ without Infinity and with $\Pi_1^{\mathrm{Levy}}$-Foundation.
- `FirstOrder.SetTheory.kripkePlatekTheory_isRE`, `FirstOrder.SetTheory.hereditarilyFinite_models_kripkePlatekTheory`, `FirstOrder.SetTheory.kripkePlatekTheory_isSatisfiable`, `FirstOrder.SetTheory.exists_nontrivial_not_models_kripkePlatekTheory`: RE axiomatization, model in $V_\omega = H_{\aleph_0}$, and `[Nontrivial]` countermodel on `Fin 2`.
- `FirstOrder.SetTheory.isLevyDelta0_substBound`, `isLevySigma_substBound`, `isLevyPi_substBound`: closure of the Lévy hierarchy under bound-variable substitution.
- `FirstOrder.SetTheory.kp_ext`, `kp_empty`, `kp_upair`, `kp_union`, `kp_binUnion`, `kp_succ`, `kp_sep`, `kp_coll`, `kp_found`, `mem_irrefl`, `mem_asym`, `FirstOrder.SetTheory.sigma1_induction_of_models_kripkePlatekTheory`, `FirstOrder.SetTheory.sigma1_collection_of_models_kripkePlatekTheory`: derived set-theoretic principles, $\Sigma_1^{\mathrm{Levy}}$-$\in$-induction, and $\Sigma_1^{\mathrm{Levy}}$-Collection.

**Literature-linked results**

- *theorem, exact match* — Delta_0-absoluteness for transitive classes, modelhood of hereditarily finite sets H_{aleph_0} = V_omega, and derivation of Sigma_1-epsilon-induction and Sigma_1-Collection in KP. (6 declarations; Barwise 1975; Devlin 1984)

**Sources**: [Barwise 1975](https://doi.org/10.1007/978-3-662-11035-5), *Admissible Sets and Structures*; [Devlin 1984](https://doi.org/10.1007/978-3-662-21723-8), *Constructibility*; [Rathjen 1993](https://doi.org/10.1017/cbo9780511896262.011), *Fragments of Kripke-Platek set theory with infinity*; [Jäger 1980](https://doi.org/10.1007/bf02297652), *Zur Beweistheorie Der Kripke-Platek-Mengenlehre Über Den Natürlichen Zahlen*


### Tuple Coding, Environments, and Bounded Syntax-Code Predicates in $\mathsf{KP}$

`PaperLib.ModelTheory.SequentialTheory.KripkePlatekCoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/SequentialTheory/KripkePlatekCoding.lean) · 46 public theorems · 24 definitions · 1,208 lines

This module builds bounded tuple coding, environment manipulation, and bounded syntax-code predicates inside models of `FirstOrder.SetTheory.kripkePlatekTheory`:

1. **Tuple coding and bounded $n$-tuple quantifiers**: `isTripleFormula`, `isQuadFormula`, `hasQuadPairFormula`, `isExtendEnvFormula`, `encodeTuple`, `bdExLeOrd`, `forallQuadMem`, and `existsQuadMem` (all `IsLevyDelta0`).
2. **Bounded finite-ordinal arithmetic and syntax-code predicates**: `inSetAddFormula`, `inSetMulFormula`, `inSetPairFormula`, `isNatConst`, `inSetConsFormula`, `isVarCodeFormula`, `isEqCodeFormula`, `isMemCodeFormula`, `isImpCodeFormula`, `isBdAllCodeFormula`, and `isAllCodeFormula` (all `IsLevyDelta0`).

**Main declarations**

- `FirstOrder.SetTheory.isQuadFormula`, `FirstOrder.SetTheory.hasQuadPairFormula`, `FirstOrder.SetTheory.isExtendEnvFormula`, `FirstOrder.SetTheory.encodeTuple`, `FirstOrder.SetTheory.forallQuadMem`, `FirstOrder.SetTheory.existsQuadMem`: bounded tuple and environment coding in $\mathsf{KP}$.
- `FirstOrder.SetTheory.arithTableCovers`, `FirstOrder.SetTheory.exists_arithTableSet`, `FirstOrder.SetTheory.isEqCodeFormula`, `FirstOrder.SetTheory.isMemCodeFormula`, `FirstOrder.SetTheory.isImpCodeFormula`, `FirstOrder.SetTheory.isBdAllCodeFormula`, `FirstOrder.SetTheory.isAllCodeFormula`: $\Delta_0^{\mathrm{Levy}}$ syntax-code predicates.

**Literature-linked results**

- *theorem, close match* — Existence of finite-ordinal tuple-encoding functions and bounded finite-ordinal arithmetic witness tables in models of KP. (3 declarations; Barwise 1975; Devlin 1984)

**Sources**: [Barwise 1975](https://doi.org/10.1007/978-3-662-11035-5), *Admissible Sets and Structures*; [Devlin 1984](https://doi.org/10.1007/978-3-662-21723-8), *Constructibility*


### Set-Theoretic Formulas, Transitive Supersets, and Finite-Ordinal Arithmetic in $\mathsf{KP}$

`PaperLib.ModelTheory.SequentialTheory.KripkePlatekOrdinals` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/SequentialTheory/KripkePlatekOrdinals.lean) · 70 public theorems · 22 definitions · 1,418 lines

This module develops foundational internal set-theoretic predicates and finite-ordinal arithmetic inside models of `FirstOrder.SetTheory.kripkePlatekTheory`:

1. **Syntactic $\Delta_0^{\mathrm{Levy}}$ set-theoretic formulas**: `isEmptyFormula`, `subsetFormula`, `isSingletonFormula`, `isUpairFormula`, `isKuratowskiPairFormula`, `hasPairFormula`, `isBinUnionFormula`, `isSuccFormula`, `isTransitiveFormula`, `isOrdinalFormula`, `isFiniteOrdinalFormula`, `isFunctionFormula`, and `isAppFormula`.
2. **Transitive closure containment**: `exists_isTransitive_superset` and `exists_isTransitive_superset_tuple` via $\Sigma_1^{\mathrm{Levy}}$-$\in$-induction and $\Sigma_1^{\mathrm{Levy}}$-Collection.
3. **Finite-ordinal induction and arithmetic**: `finiteOrdinal_sigma1_induction`, $\Delta_0^{\mathrm{Levy}}$ recursion-table formulas `isAddTableFormula` and `isMulTableFormula`, and $\Sigma_1^{\mathrm{Levy}}$ graphs `addFormula` and `mulFormula` with existence, uniqueness, recursion equations, and order characterization.

**Main declarations**

- `FirstOrder.SetTheory.isEmptyFormula`, `subsetFormula`, `isSingletonFormula`, `isUpairFormula`, `isKuratowskiPairFormula`, `hasPairFormula`, `isBinUnionFormula`, `isSuccFormula`, `isTransitiveFormula`, `isOrdinalFormula`, `isFiniteOrdinalFormula`, `isFunctionFormula`, `isAppFormula`: syntactic $\Delta_0^{\mathrm{Levy}}$ set-theoretic predicates.
- `FirstOrder.SetTheory.exists_isTransitive_superset`, `FirstOrder.SetTheory.exists_isTransitive_superset_tuple`: transitive closure containment.
- `FirstOrder.SetTheory.finiteOrdinal_sigma1_induction`, `FirstOrder.SetTheory.isAddTableFormula`, `FirstOrder.SetTheory.addFormula`, `FirstOrder.SetTheory.isMulTableFormula`, `FirstOrder.SetTheory.mulFormula`: finite-ordinal $\Sigma_1^{\mathrm{Levy}}$-induction and definable addition and multiplication.

**Literature-linked results**

- *theorem, exact match* — Containment of every set and finite tuple in a transitive set via Sigma_1-recursion/Collection, Sigma_1-induction on finite ordinals, and totality/uniqueness of finite-ordinal arithmetic in KP. (7 declarations; Barwise 1975; Devlin 1984)

**Sources**: [Barwise 1975](https://doi.org/10.1007/978-3-662-11035-5), *Admissible Sets and Structures*; [Devlin 1984](https://doi.org/10.1007/978-3-662-21723-8), *Constructibility*


### Interpretation of $\mathsf{Q}$ and $\mathsf{R}$ on Finite Ordinals in $\mathsf{KP}$

`PaperLib.ModelTheory.SequentialTheory.KripkePlatekR` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/SequentialTheory/KripkePlatekR.lean) · 21 public theorems · 14 definitions · 1,203 lines

This module constructs `FirstOrder.SetTheory.finOrdinalInterp`, the canonical syntactic interpretation of `Language.arithmetic` on the finite von Neumann ordinals inside models of `FirstOrder.SetTheory.kripkePlatekTheory`:

1. **Interpretation of Robinson's $\mathsf{Q}$ and $\mathsf{R}$**: `kripkePlatekTheory_interpretsVia_robinsonQ`, `kripkePlatekTheory_interpretsVia_theoryR`, and `kripkePlatekTheory_interprets_theoryR`.
2. **Canonical finite ordinals**: `evalFinOrd M n` in any model `M ⊨ kripkePlatekTheory`, matching `Arithmetic.evalNumeral` on the interpreted quotient (`proj_evalFinOrd_eq_evalNumeral`), injectivity `evalFinOrd_inj`, and membership characterization `mem_evalFinOrd_iff`.
3. **Universe-polymorphic strong and functional representability**: `repPred1`, `repPred2`, `repPred3`, and `repFun1` translating computable predicates and functions via `finOrdinalInterp` into `Language.setTheory` formulas over `isFiniteOrdinalFormula`.

**Main declarations**

- `FirstOrder.SetTheory.finOrdinalInterp`, `FirstOrder.SetTheory.mem_domSet_finOrdinalInterp_iff`: canonical interpretation of `Language.arithmetic` on finite ordinals.
- `FirstOrder.SetTheory.kripkePlatekTheory_interpretsVia_robinsonQ`, `FirstOrder.SetTheory.kripkePlatekTheory_interpretsVia_theoryR`, `FirstOrder.SetTheory.kripkePlatekTheory_interprets_theoryR`: interpretability of $\mathsf{Q}$ and $\mathsf{R}$ in $\mathsf{KP}$.
- `FirstOrder.SetTheory.evalFinOrd`, `FirstOrder.SetTheory.evalFinOrd_inj`, `FirstOrder.SetTheory.mem_evalFinOrd_iff`: standard finite von Neumann ordinals in $\mathsf{KP}$.
- `FirstOrder.SetTheory.repPred1`, `FirstOrder.SetTheory.repPred2`, `FirstOrder.SetTheory.repPred3`, `FirstOrder.SetTheory.repFun1`: universe-polymorphic strong and functional representability of computable predicates and functions in $\mathsf{KP}$.

**Literature-linked results**

- *theorem, close match* — Relative interpretability of Robinson's Q and theory R on finite ordinals in KP (without Infinity) and strong/functional representability of computable predicates and functions. (8 declarations; Barwise 1975; Tarski, Mostowski & Robinson 1953)

**Sources**: [Barwise 1975](https://doi.org/10.1007/978-3-662-11035-5), *Admissible Sets and Structures*; [Tarski, Mostowski & Robinson 1953](https://openalex.org/W7025277305), *Undecidable theories*


### Internal Set Satisfaction for $\Delta_0^{\mathrm{Levy}}$-Formulas in $\mathsf{KP}$

`PaperLib.ModelTheory.SequentialTheory.KripkePlatekSat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/SequentialTheory/KripkePlatekSat.lean) · 10 public theorems · 10 definitions · 1,314 lines

This module constructs internal set satisfaction (`satSetFormula`) and absolute $\Delta_0^{\mathrm{Levy}}$-satisfaction (`satSetAtTransFormula`) inside models of `FirstOrder.SetTheory.kripkePlatekTheory`, building on the bounded tuple coding and syntax-code predicates of `PaperLib.ModelTheory.SequentialTheory.KripkePlatekCoding`:

- **Satisfaction table clauses**: `satEqClause`, `satMemClause`, `satImpClause`, `satBdAllClause`, and `isSatTableFormula` (all `IsLevyDelta0`).
- **Internal set satisfaction (`satSetFormula`, `satSetAtTransFormula`)**: uniform satisfaction for `IsLevyDelta0`-formulas over transitive sets (`realize_satSetFormula_iff`) and absolute satisfaction (`realize_satSetAtTransFormula_iff`) via `exists_isTransitive_superset_tuple`.

**Main declarations**

- `FirstOrder.SetTheory.satEqClause`, `FirstOrder.SetTheory.satMemClause`, `FirstOrder.SetTheory.satImpClause`, `FirstOrder.SetTheory.satBdAllClause`, `FirstOrder.SetTheory.isSatTableFormula`: $\Delta_0^{\mathrm{Levy}}$ satisfaction-table clauses.
- `FirstOrder.SetTheory.satSetFormula`, `FirstOrder.SetTheory.realize_satSetFormula_iff`: definable $\Delta_0^{\mathrm{Levy}}$-satisfaction over transitive sets.
- `FirstOrder.SetTheory.satSetAtTransFormula`, `FirstOrder.SetTheory.realize_satSetAtTransFormula_iff`: absolute $\Delta_0^{\mathrm{Levy}}$-satisfaction in $\mathsf{KP}$.

**Literature-linked results**

- *theorem, exact match* — Sigma_1 definability and correctness of internal set satisfaction on transitive sets and absolute Delta_0 satisfaction in models of KP. (5 declarations; Barwise 1975; Devlin 1984)

**Sources**: [Barwise 1975](https://doi.org/10.1007/978-3-662-11035-5), *Admissible Sets and Structures*; [Devlin 1984](https://doi.org/10.1007/978-3-662-21723-8), *Constructibility*


### Definable $\Sigma_n^{\mathrm{Levy}}$ Partial Truth Predicates in $\mathsf{KP}$

`PaperLib.ModelTheory.SequentialTheory.KripkePlatekTruth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/SequentialTheory/KripkePlatekTruth.lean) · 15 public theorems · 9 definitions · 928 lines

This module constructs uniform definable partial satisfaction and truth predicates for the Lévy hierarchy (`FirstOrder.Language.BoundedFormula.IsLevySigma`) inside models of `FirstOrder.SetTheory.kripkePlatekTheory`:

1. **Computable Lévy-complexity and negation-code formulas**: `isLevySigmaCodeFormula`, `isLevyPiCodeFormula`, and `negCodeFormula` over `evalFinOrd`.
2. **Uniform $\Sigma_n^{\mathrm{Levy}}$ partial satisfaction (`levySatSigmaFormula`)**: built inductively from `satSetAtTransFormula` (`n = 0`) using finite witness tables `isLevyWitnessTableFormula` for `Σ_{n+1}` / `Π_{n+1}` Boolean and universal-quantifier decompositions (`realize_levySatSigmaFormula_iff`).
3. **Uniform $\Sigma_n^{\mathrm{Levy}}$ partial truth (`levyTrueFormula`)**: satisfies `finOrdinalInterp.IsExtensional` (`isExtensional_levyTrueFormula`) and the biconditional `σ ⇔ finOrdinalInterp.atNumeral (levyTrueFormula n) (encodeSentence σ)` in every model and extension of `kripkePlatekTheory` (`models_iff_atNumeral_levyTrueFormula`, `entails_iff_atNumeral_levyTrueFormula`), together with `[Nontrivial]` positive and negative witnesses in $V_\omega = H_{\aleph_0}$.

**Main declarations**

- `FirstOrder.SetTheory.isLevySigmaCodeFormula`, `FirstOrder.SetTheory.isLevyPiCodeFormula`, `FirstOrder.SetTheory.negCodeFormula`: finite-ordinal representability of Lévy depth and negation coding.
- `FirstOrder.SetTheory.levySatSigmaFormula`, `FirstOrder.SetTheory.realize_levySatSigmaFormula_iff`: uniform $\Sigma_n^{\mathrm{Levy}}$ partial satisfaction in $\mathsf{KP}$.
- `FirstOrder.SetTheory.levyTrueFormula`, `FirstOrder.SetTheory.realize_levyTrueFormula_iff`, `FirstOrder.SetTheory.realize_atNumeral_finOrdinalInterp_iff`, `FirstOrder.SetTheory.isExtensional_levyTrueFormula`, `FirstOrder.SetTheory.models_iff_atNumeral_levyTrueFormula`, `FirstOrder.SetTheory.entails_iff_atNumeral_levyTrueFormula`: uniform $\Sigma_n^{\mathrm{Levy}}$ partial truth predicate for $\Sigma_n^{\mathrm{Levy}}$-sentences in $\mathsf{KP}$.

**Literature-linked results**

- *theorem, close match* — Uniform Sigma_n^{Levy} partial satisfaction and partial truth formulas satisfying the Tarski biconditional across all models and extensions of KP. (5 declarations; Barwise 1975; Devlin 1984; Lévy 1965)

**Sources**: [Barwise 1975](https://doi.org/10.1007/978-3-662-11035-5), *Admissible Sets and Structures*; [Devlin 1984](https://doi.org/10.1007/978-3-662-21723-8), *Constructibility*; [Lévy 1965](https://doi.org/10.1090/memo/0057), *A hierarchy of formulas in set theory*


### Sequentiality and Infinite-Signature Counterexamples via First-Order Morleyization

`PaperLib.ModelTheory.SequentialTheory.MorleySequential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/SequentialTheory/MorleySequential.lean) · 10 public theorems · 0 definitions · 188 lines

This module bridges first-order Morleyization (`FirstOrder.Language.foMorleyTheory`) with Pudlák sequentiality (`FirstOrder.Language.Theory.IsSequential`) and the quantifier-alternation depth hierarchy (`FirstOrder.Language.BoundedFormula.IsSigmaStar`), showing that the finite-signature hypothesis for the incompleteness of bounded-complexity sequential theories cannot be dropped.

**Main declarations**

- `FirstOrder.Language.Theory.IsSequentialVia.foMorleyTheory`, `FirstOrder.Language.Theory.IsSequential.foMorleyTheory`: Morleyization preserves Pudlák sequentiality.
- `FirstOrder.Language.BoundedFormula.IsPi.isSigmaStar_succ`, `FirstOrder.Language.isSigmaStar_three_of_mem_foMorleyTheory`: every `Πₘ` formula is `Σ*_{m + 1}`, so every sentence in `foMorleyTheory T` satisfies `IsSigmaStar 3`.
- `FirstOrder.Language.infinite_relations_foMorleyize`: `L.foMorleyize` always has infinitely many relation symbols.
- `FirstOrder.Language.isSequential_completeTheory_arithmetic_nat`, `FirstOrder.Language.isSequential_foMorleyTheory_completeTheory_nat`, `FirstOrder.Language.exists_complete_isSequential_bounded_of_infinite_language`, `FirstOrder.Language.exists_mem_morleyizationAxioms_not_isSigmaStar_two`, `FirstOrder.Language.not_isSequential_foMorleyTheory_completeTheory_fin_two`: infinite-signature counterexample witness, sharpness of the `Σ₃*` complexity bound, and negative witness for Morleyization sequentiality.

**Literature-linked results**

- *theorem, close match* — First-order Morleyization preserves sequentiality and completeness while axiomatizing true arithmetic in Pi_2 (Sigma_3^*) over an infinite relational signature, showing finite signature is essential for Vaught/Pudlák bounded-complexity non-axiomatizability. (9 declarations; Morley 1965; Pudlák 1985; Vaught 1967)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Morley 1965](https://doi.org/10.1090/s0002-9947-1965-0175782-0), *Categoricity in power*; [Pudlák 1985](https://doi.org/10.2307/2274231), *Cuts, consistency statements and interpretations*; [Vaught 1967](https://doi.org/10.2307/2270175), *Axiomatizability by a schema*


### Sequentiality of $\mathsf{PA}^-$ Without Induction

`PaperLib.ModelTheory.SequentialTheory.PaMinusSequential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/SequentialTheory/PaMinusSequential.lean) · 12 public theorems · 12 definitions · 998 lines

Flags: 1 formalization caveat

This module proves that the finite base theory `FirstOrder.Arithmetic.paMinusTheory` ($\mathsf{PA}^-$) of discrete canonically ordered commutative semirings is sequential (`FirstOrder.Arithmetic.paMinusTheory_isSequential`), following Jeřábek's sequence-encoding construction without induction:

1. **Totalized Gödel $\beta$-coding over polynomial pairing (`paMinusBetaFormula`)**: combines `polyPairFormula` (`w = (a + b)^2 + a`) with bounded Euclidean remainder extraction modulo `1 + (i + 1) * b`, defaulting to `0` whenever `a` admits no remainder modulo `1 + (i + 1) * b`, so every `(i, w)` determines a unique value `y ≤ w` in any model of `paMinusTheory`.
2. **Inductive Chinese Remainder cut via Solovay cut shortening (`paSeqCutFormula`)**: proves that the class of indices `k` admitting a common multiple `D > 0` of `1, ..., k + 1` and pairwise-coprime Chinese Remainder lifts for `1 + (i + 1) * b` contains `0` and is closed under successor `x ↦ x + 1`, then applies `SyntacticInterpretation.exists_isDefinableCut_of_inductive` to obtain a definable cut `paSeqCutFormula` on which `paMinusTheory` interprets `robinsonQ` and satisfies `pudlakSeqExtensionSentence`.
3. **`[Nontrivial]` positive and negative witnesses**: verifies `paMinusTheory.IsSequential` on `ℕ` and `NonnegIntPoly` (`ℕ` and `NonnegIntPoly` both model `paMinusTheory` and satisfy `paSeqCutFormula` on standard numerals while `Fin 2` in `Language.empty` is not sequential).

**Main declarations**

- `FirstOrder.Arithmetic.paMinusBetaFormula`, `FirstOrder.Arithmetic.paMinusBetaFormula_def`, `FirstOrder.Arithmetic.isOrderDelta0_paMinusBetaFormula`, `FirstOrder.Arithmetic.realize_paMinusBetaFormula_iff`, `FirstOrder.Arithmetic.paMinusBetaFormula_le`, `FirstOrder.Arithmetic.paMinusBetaFormula_unique`, `FirstOrder.Arithmetic.existsUnique_paMinusBetaFormula`, `FirstOrder.Arithmetic.realize_paMinusBetaFormula_polyPair`: totalized sequence decoding in models of `paMinusTheory`.
- `FirstOrder.Arithmetic.paSeqCutFormula`, `FirstOrder.Arithmetic.paSeqInterp`, `FirstOrder.Arithmetic.isDefinableCut_paSeqCutFormula`, `FirstOrder.Arithmetic.paMinusTheory_isSequentialVia`, `FirstOrder.Arithmetic.paMinusTheory_isSequential`: Jeřábek's definable cut and proof that `paMinusTheory` is sequential.
- `FirstOrder.Arithmetic.paMinusTheory_sequential_witnesses`: `[Nontrivial]` positive and negative witnesses on `ℕ`, `NonnegIntPoly`, and `Fin 2`.

**Literature-linked results**

- *theorem, exact match* — Totalized Delta_0 Gödel beta-coding formula over polynomial pairing and Solovay-shortened Chinese Remainder definable cut in PA^-. (2 declarations; Jeřábek 2012; Kaye 1991)
- *theorem, exact match* — Jeřábek's theorem: PA^- is sequential without any induction axioms. (4 declarations; Jeřábek 2012)

**Sources**: [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*; [Jeřábek 2012](https://doi.org/10.1002/malq.201200013), *Sequence encoding without induction*


### Smullyan's Recursive Inseparability Theorem and Theory Interpretability

`PaperLib.ModelTheory.SequentialTheory.RecursiveInseparability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/SequentialTheory/RecursiveInseparability.lean) · 34 public theorems · 1 definitions · 524 lines

This module develops refutation Gödel codes `Theory.refutationCodes` for first-order theories over computable languages, establishes transitivity of syntactic theory interpretability `Theory.InterpretsVia` and `Theory.Interprets`, proves Smullyan's recursive inseparability theorem for satisfiable theories interpreting `FirstOrder.Arithmetic.theoryR` (with corollaries for $\Delta^0_1$-inseparability, `robinsonQ`, `paMinusTheory`, subtheories, and language homomorphisms), proves the decidability converse, and records concrete examples of decidable and computably inseparable theories.

**Main declarations**

- `FirstOrder.Language.Theory.refutationCodes`, `refutationCodes_def`, `refutationCodes_iff`, `refutationCodes_encodeSentence_iff`, `refutationCodes_iff_consequenceCodes_negCode`, `consequenceCodes_congr`, `refutationCodes_congr`, `consequenceCodes_iff_provable`, `refutationCodes_iff_provable`, `disjoint_consequenceCodes_refutationCodes_of_isSatisfiable`, `isRE_refutationCodes_of_isRE`, `isSigma_one_consequenceCodes_of_isRE`, `isSigma_one_refutationCodes_of_isRE`: refutation Gödel codes, proof-theoretic bridges, satisfiable disjointness, and $\Sigma^0_1$/RE classification.
- `FirstOrder.Language.Theory.InterpretsVia.comp`, `FirstOrder.Language.Theory.Interprets.trans`, `FirstOrder.Language.Theory.Interprets.of_interprets_robinsonQ`, `FirstOrder.Language.Theory.Interprets.of_interprets_paMinusTheory`: transitivity of syntactic theory interpretability and reductions to `theoryR`.
- `FirstOrder.Language.Theory.` `computablyInseparable_consequenceCodes_refutationCodes_of_interpretsVia_theoryR`, `computablyInseparable_consequenceCodes_refutationCodes`, `isDeltaInseparable_consequenceCodes_refutationCodes`, `computablyInseparable_consequenceCodes_refutationCodes_of_interprets_robinsonQ`, `computablyInseparable_consequenceCodes_refutationCodes_of_interprets_paMinusTheory`, `computablyInseparable_consequenceCodes_refutationCodes_of_theoryR_subset`, `computablyInseparable_consequenceCodes_refutationCodes_of_robinsonQ_subset`, `computablyInseparable_consequenceCodes_refutationCodes_of_paMinusTheory_subset`, `computablyInseparable_consequenceCodes_refutationCodes_of_onLHom_theoryR_subset`, `FirstOrder.Arithmetic.theoryR_computablyInseparable`, `FirstOrder.Arithmetic.robinsonQ_computablyInseparable`, `FirstOrder.Arithmetic.paMinusTheory_computablyInseparable`: Smullyan's recursive inseparability theorem and arithmetic specializations.
- `FirstOrder.Language.Theory.IsDecidable.computablePred_consequenceCodes`, `IsDecidable.computablePred_refutationCodes`, `IsDecidable.not_computablyInseparable_consequenceCodes_refutationCodes`, `IsDecidable.not_isDeltaInseparable_consequenceCodes_refutationCodes`, `FirstOrder.Arithmetic.exists_isRE_computablyInseparable_theories`, `FirstOrder.Language.Theory.not_computablyInseparable_completeTheory_punit`: decidability separation barriers and concrete examples.

**Literature-linked results**

- *theorem, exact match* — Refutation Gödel-code predicates and composition/transitivity of syntactic relative interpretability. (6 declarations; Tarski, Mostowski & Robinson 1953; Hájek & Pudlák 1993)
- *theorem, exact match* — Smullyan's recursive inseparability theorem: every satisfiable theory interpreting Tarski-Mostowski-Robinson's R (and in particular R, Q, and PA^-) has computably inseparable theorem and refutation code sets. (9 declarations; Smullyan 1961; Putnam 1957; Hájek & Pudlák 1993)

**Sources**: [Smullyan 1961](https://doi.org/10.1515/9781400882007), *Theory of Formal Systems*; [Tarski, Mostowski & Robinson 1953](https://openalex.org/W7025277305), *Undecidable theories*; [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Putnam 1957](https://doi.org/10.2307/2964057), *Decidability and essential undecidability*


### Pudlák Sequential Theories, Finite Tuple Coding, and Solovay Cut Shortening

`PaperLib.ModelTheory.SequentialTheory.Sequential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/SequentialTheory/Sequential.lean) · 40 public theorems · 11 definitions · 1,031 lines

This module formalizes Pudlák's notion of a sequential first-order theory (`FirstOrder.Language.Theory.IsSequentialVia`, `FirstOrder.Language.Theory.IsSequential`) via Robinson's arithmetic $\mathsf{Q}$ (`FirstOrder.Arithmetic.robinsonQ`) and Pudlák's sequence-extension axiom (`FirstOrder.Language.pudlakSeqExtensionSentence`), establishes extensionalization of the coding formula (`FirstOrder.Language.extSeqFormula`) and finite tuple coding in arbitrary models of sequential theories (`FirstOrder.Language.exists_seqCode_extend`, `FirstOrder.Language.exists_seqCode_of_tuple`), defines definable cuts of arithmetic interpretations (`FirstOrder.Language.SyntacticInterpretation.IsDefinableCut`), proves Solovay's three-step cut-shortening theorem (`FirstOrder.Language.SyntacticInterpretation.exists_isDefinableCut_of_inductive`), and provides `[Nontrivial]` positive and negative witnesses (`FirstOrder.Arithmetic.peanoTheory_isSequential`, `FirstOrder.Language.not_isSequential_completeTheory_fin_two`, `FirstOrder.Language.SyntacticInterpretation.isDefinableCut_top_paMinusTheory`, `FirstOrder.Language.SyntacticInterpretation.not_isDefinableCut_bot_paMinusTheory`).

**Main declarations**

- `FirstOrder.Language.pudlakSeqExtensionSentence`, `FirstOrder.Language.realize_pudlakSeqExtensionSentence_iff`, `FirstOrder.Language.Theory.IsSequentialVia`, `FirstOrder.Language.Theory.IsSequential`, `FirstOrder.Language.Theory.IsSequentialVia.interpretsVia_robinsonQ`, `FirstOrder.Language.Theory.IsSequentialVia.interpretsVia_theoryR`, `FirstOrder.Language.Theory.IsSequential.interprets_robinsonQ`, `FirstOrder.Language.Theory.IsSequential.interprets_theoryR`, `FirstOrder.Language.Theory.IsSequentialVia.of_entails`, `FirstOrder.Language.Theory.IsSequentialVia.mono`, `FirstOrder.Language.Theory.IsSequential.of_entails`, `FirstOrder.Language.Theory.IsSequential.mono`, `FirstOrder.Language.Theory.IsSequentialVia.onLHom`, `FirstOrder.Language.Theory.IsSequential.onLHom`: Pudlák sequentiality and functoriality.
- `FirstOrder.Language.extSeqFormula`, `FirstOrder.Language.realize_extSeqFormula_iff`, `FirstOrder.Language.Theory.IsSequentialVia.extSeq`, `FirstOrder.Language.exists_seqCode_extend`, `FirstOrder.Language.exists_seqCode_of_tuple`: index-extensional sequence coding and finite tuple coding.
- `FirstOrder.Language.SyntacticInterpretation.cutSubsetDomSentence`, `FirstOrder.Language.SyntacticInterpretation.cutClosedSuccSentence`, `FirstOrder.Language.SyntacticInterpretation.cutClosedAddSentence`, `FirstOrder.Language.SyntacticInterpretation.cutClosedMulSentence`, `FirstOrder.Language.SyntacticInterpretation.cutDownwardClosedSentence`, `FirstOrder.Language.SyntacticInterpretation.IsDefinableCut`, `FirstOrder.Language.SyntacticInterpretation.isDefinableCut_iff_forall_model`, `FirstOrder.Language.SyntacticInterpretation.exists_isDefinableCut_of_inductive`: definable cuts and Solovay's three-step cut shortening.
- `FirstOrder.Arithmetic.peanoTheory_isSequential`, `FirstOrder.Language.not_isSequential_completeTheory_fin_two`, `FirstOrder.Language.SyntacticInterpretation.isDefinableCut_top_paMinusTheory`, `FirstOrder.Language.SyntacticInterpretation.not_isDefinableCut_bot_paMinusTheory`: `[Nontrivial]` positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Finite tuple coding in models of sequential theories, Solovay's three-step cut-shortening construction closing an inductive formula under +, *, and &lt;=, and sequentiality of Peano Arithmetic. (6 declarations; Pudlák 1985; Hájek & Pudlák 1993; Nelson 1986)

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Nelson 1986](https://doi.org/10.1515/9781400858927), *Predicative Arithmetic*; [Pudlák 1985](https://doi.org/10.2307/2274231), *Cuts, consistency statements and interpretations*; [Pudlák 1983](https://doi.org/10.1090/s0002-9947-1983-0712260-2), *Some Prime Elements in the Lattice of Interpretability Types*


### Tarski's Undefinability of Truth and Abstract Rosser Incompleteness

`PaperLib.ModelTheory.SequentialTheory.TarskiRosser` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/SequentialTheory/TarskiRosser.lean) · 37 public theorems · 13 definitions · 1,331 lines

This module develops partial truth predicates relative to syntactic interpretations of arithmetic, proves Tarski's Undefinability of Truth over any satisfiable theory interpreting `FirstOrder.Arithmetic.theoryR`, formalizes Rosser provability from `T₀^{Craig} + (Γ ∩ τ)` (promoting a partial truth predicate on `Γ` to a full truth predicate on `Set.univ` when `T` is complete), and deduces the abstract Rosser incompleteness theorem together with Rosser's First Incompleteness Theorem for recursively enumerable theories interpreting `theoryR`.

**Main declarations**

- `FirstOrder.Language.Theory.HasTruthPredicateFor`, `FirstOrder.Language.Theory.hasTruthPredicateFor_iff_forall_model`, `FirstOrder.Language.Theory.HasTruthPredicateFor.of_entails`, `FirstOrder.Language.Theory.HasTruthPredicateFor.mono_theory`, `FirstOrder.Language.Theory.HasTruthPredicateFor.mono_set`, `FirstOrder.Language.Theory.hasTruthPredicateFor_empty`: partial truth predicate interface for a set of sentences `Γ` relative to an arithmetic interpretation `I`.
- `FirstOrder.Language.primrec_encodeBoundedFormula_numeralFormula`, `FirstOrder.Language.atNumeralCode`, `FirstOrder.Language.diagCode`, `FirstOrder.Language.computable_diagCode`, `FirstOrder.Language.Theory.not_exists_truthPredicate_of_interpretsVia_theoryR`, `FirstOrder.Language.Theory.not_hasTruthPredicateFor_univ_of_interpretsVia_theoryR`: computability of interpreted numeral and diagonal substitution codes and Tarski's Undefinability of Truth (without requiring extensionality of the candidate truth formula).
- `FirstOrder.Language.Theory.prfFormula`, `FirstOrder.Language.Theory.rosserTruthFormula`, `FirstOrder.Language.Theory.exists_rosser_truthPredicate`: Rosser provability from `T₀^{Craig} + (Γ ∩ τ)` and promotion of partial truth predicates for complete theories.
- `FirstOrder.Language.Theory.not_isComplete_of_interpretsVia_theoryR_of_hasTruthPredicateFor`, `Theory.not_isComplete_union_of_interpretsVia_theoryR_of_hasTruthPredicateFor`, `FirstOrder.Language.Theory.not_isComplete_of_isRE_of_interprets_theoryR`, `FirstOrder.Language.Theory.exists_undecided_of_interpretsVia_theoryR_of_hasTruthPredicateFor`, `FirstOrder.Language.Theory.exists_undecided_of_isRE_of_interprets_theoryR`: abstract Rosser incompleteness, Rosser's First Incompleteness Theorem, and existence of undecided sentences.
- `FirstOrder.Language.Theory.paMinusTheory_hasTruthPredicateFor_singleton_top`, `FirstOrder.Language.Theory.not_paMinusTheory_hasTruthPredicateFor_univ`, `FirstOrder.Arithmetic.not_isComplete_robinsonQ`, `FirstOrder.Arithmetic.not_isComplete_paMinusTheory`: `[Nontrivial]` positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Tarski's Undefinability of Truth for satisfiable theories interpreting Tarski-Mostowski-Robinson's theory R via computable diagonal substitution. (4 declarations; Tarski, Mostowski & Robinson 1953; Hájek & Pudlák 1993)
- *theorem, close match* — Rosser provability/truth-promotion from RE + partial-truth axiomatizations and Rosser's First Incompleteness Theorem for recursively enumerable theories interpreting R. (8 declarations; Rosser 1936; Feferman 1960; Smoryński 1977; Hájek & Pudlák 1993)

**Sources**: [Tarski, Mostowski & Robinson 1953](https://openalex.org/W7025277305), *Undecidable theories*; [Smoryński 1977](https://doi.org/10.1016/s0049-237x(08)71123-6), *The Incompleteness Theorems*; [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Rosser 1936](https://doi.org/10.2307/2269028), *Extensions of some theorems of Gödel and Church*; [Feferman 1960](https://doi.org/10.4064/fm-49-1-35-92), *Arithmetization of metamathematics in a general setting*


### Robinson's $\mathsf{Q}$, Tarski–Mostowski–Robinson's $\mathsf{R}$, and Theory Interpretations

`PaperLib.ModelTheory.SequentialTheory.TheoryR` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/SequentialTheory/TheoryR.lean) · 78 public theorems · 15 definitions · 1,474 lines

Formalizes `FirstOrder.Arithmetic.robinsonQ` ($\mathsf{Q}$) and `FirstOrder.Arithmetic.theoryR` ($\mathsf{R}$), proves $\Delta_0$-absoluteness, $\Sigma_1$-completeness, Rosser strong representability, and functional representability over `theoryR`, and develops `ValidIn`, `validityTheory`, `Theory.InterpretsVia`, `Theory.Interprets`, `onLHom`, `IsExtensional`, `numeralFormula`, `atNumeral`, and `[Nontrivial]` witnesses.

**Main declarations**

- `FirstOrder.Arithmetic.evalNumeral`, `FirstOrder.Arithmetic.robinsonQ`, `robinsonQ_finite`, `Nat.models_robinsonQ`, `models_robinsonQ_of_models_paMinusTheory`: numerals and $\mathsf{Q}$.
- `FirstOrder.Arithmetic.theoryR`, `Nat.models_theoryR`, `models_theoryR_of_models_robinsonQ`, `evalNumeral_one`, `evalNumeral_add`, `evalNumeral_mul`, `evalNumeral_injective`, `relMap_le_evalNumeral_iff`, `relMap_lt_evalNumeral_iff`, `relMap_le_evalNumeral_or`, `evalNumeral_le_evalNumeral_iff`: theory $\mathsf{R}$ and numeral laws.
- `realize_isOrderDelta0_evalNumeral_iff`, `realize_isOrderSigma1_evalNumeral`, `exists_strong_rep_entails_of_computablePred`, `exists_strong_rep_of_computablePred`, `exists_strong_rep₂_of_computablePred`, `exists_strong_rep₃_of_computablePred`, `exists_functional_rep_of_computable`, `exists_functional_rep₂_of_computable₂`: representability.
- `FirstOrder.Language.SyntacticInterpretation.ValidIn`, `ValidIn.quotientStructure`, `ValidIn.interprets_quotient`, `validityTheory`, `models_validityTheory_iff`, `FirstOrder.Language.Theory.InterpretsVia`, `FirstOrder.Language.Theory.Interprets`, `onLHom`, `extensionalitySentence`, `IsExtensional`, `numeralFormula`, `atNumeral`, and witnesses.

**Literature-linked results**

- *theorem, exact match* — Definitions of Robinson's finite arithmetic Q, Tarski-Mostowski-Robinson's theory R, and syntactic relative interpretability of first-order theories. (1 declaration; Tarski, Mostowski & Robinson 1953; Hájek & Pudlák 1993)
- *theorem, exact match* — Subtheory chain PA^- -> Q -> R, Delta_0-absoluteness, Sigma_1-completeness, and strong/functional representability of all computable predicates and functions in theory R. (10 declarations; Tarski, Mostowski & Robinson 1953; Hájek & Pudlák 1993)

**Sources**: [Tarski, Mostowski & Robinson 1953](https://openalex.org/W7025277305), *Undecidable theories*; [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Kaye 1991](https://doi.org/10.1093/oso/9780198532132.001.0001), *Models of Peano Arithmetic*


### Visser's Theory $\mathsf{TN}$, Pure $\Sigma_1$ Bracket Theories, and Essential Undecidability

`PaperLib.ModelTheory.SequentialTheory.TheoryTN` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/SequentialTheory/TheoryTN.lean) · 57 public theorems · 36 definitions · 1,331 lines

This module formalizes Visser's finite theory $\mathsf{TN}$ of a number over the signature `Language.tn` (`(0, \mathsf{S}, +, \cdot, <)`), proves that both `ℕ` and the truncated finite initial segments `Fin (m + 1)` model `theoryTN`, introduces pure $\Delta_0$-formulas (`BoundedFormula.IsPureDelta0`) and pure $\Sigma_1$-sentences (`PureSigma1Sentence`), constructs the bracket theory `σ.bracketTheory := insert σ.bracketAxiom theoryTN` ($[\sigma]$), and proves:

1. If `ℕ ⊨ σ.toSentence`, then `σ.bracketTheory` has a finite model `Fin (m + 1)`.
2. If `¬ (ℕ ⊨ σ.toSentence)`, then `σ.bracketTheory` interprets `FirstOrder.Arithmetic.theoryR` along `tnToArithInterp` (and is therefore essentially undecidable whenever satisfiable).
3. Every satisfiable theory interpreting `theoryR` is undecidable and essentially undecidable, every unsatisfiable theory trivially interprets any theory, and `theoryR` itself is essentially undecidable (`theoryR_isEssentiallyUndecidable`).

**Main declarations**

- `FirstOrder.TNFunc`, `FirstOrder.TNRel`, `FirstOrder.Language.tn`, `FirstOrder.Language.instComputableLanguageTN`: signature `(0, S, +, *, <)` and computable encoding.
- `FirstOrder.Arithmetic.theoryTN`, `FirstOrder.Arithmetic.theoryTN_finite`, `FirstOrder.Arithmetic.theoryTN_isRE`, `FirstOrder.Arithmetic.nat_models_theoryTN`, `FirstOrder.Arithmetic.finSucc_models_theoryTN`, `FirstOrder.Arithmetic.exists_nontrivial_not_models_theoryTN`: axioms of $\mathsf{TN}$, soundness on `ℕ` and `Fin (m + 1)`, and a non-model witness on `ℤ`.
- `FirstOrder.Language.BoundedFormula.IsPureDelta0`, `FirstOrder.Language.BoundedFormula.IsPureDelta0.substBound_var`, `FirstOrder.Arithmetic.PureSigma1Sentence`, `FirstOrder.Arithmetic.PureSigma1Sentence.bracketAxiom`, `FirstOrder.Arithmetic.PureSigma1Sentence.bracketTheory`, `FirstOrder.Arithmetic.realize_isPureDelta0_finSucc_iff`, `FirstOrder.Arithmetic.exists_finSucc_models_bracketTheory_of_nat_models`, `FirstOrder.Arithmetic.PureSigma1Sentence.nat_models_bracketTheory_iff`: pure $\Delta_0$ and pure $\Sigma_1$ syntax, finite initial-segment transfer, and finite models for true pure $\Sigma_1$-sentences.
- `FirstOrder.Arithmetic.tnToArithInterp`, `FirstOrder.Arithmetic.tnArithStructure`, `FirstOrder.Arithmetic.tnToArithInterp_interprets`, `FirstOrder.Arithmetic.tnArithStructure_models_theoryR_of_models_bracketTheory`, `FirstOrder.Arithmetic.PureSigma1Sentence.bracketTheory_interpretsVia_theoryR_of_not_nat_models`: interpretation of `theoryR` in $[\sigma]$ when $\mathbb{N} \not\models \sigma$.
- `FirstOrder.Language.Theory.isUndecidable_of_isSatisfiable_of_interprets_theoryR`, `FirstOrder.Language.Theory.isEssentiallyUndecidable_of_interprets_theoryR`, `FirstOrder.Language.Theory.interprets_of_not_isSatisfiable`, `FirstOrder.Arithmetic.theoryR_isEssentiallyUndecidable`: essential undecidability transfer and essential undecidability of `theoryR`.

**Literature-linked results**

- *theorem, exact match* — Signature (0, S, +, *, &lt;) and finite axiomatization of Visser's theory TN, pure Delta_0 formulas, pure Sigma_1 sentences, and bracket theories [sigma] = TN + [sigma]. (1 declaration; Visser 2017)
- *theorem, exact match* — Visser's bracket-theory dichotomy: if Nat models a pure Sigma_1 sentence sigma then [sigma] has a truncated finite model Fin(m + 1), whereas if Nat refutes sigma then [sigma] interprets theory R. (6 declarations; Visser 2017)
- *theorem, exact match* — Tarski-Mostowski-Robinson essential undecidability of theory R and transfer of essential undecidability along relative interpretations. (3 declarations; Tarski, Mostowski & Robinson 1953; Putnam 1957)

**Sources**: [Tarski, Mostowski & Robinson 1953](https://openalex.org/W7025277305), *Undecidable theories*; [Visser 2017](https://doi.org/10.1007/s00500-016-2341-5), *On Q*; [Putnam 1957](https://doi.org/10.2307/2964057), *Decidability and essential undecidability*


### Normal-Form Compiler from $\Sigma_1$ Arithmetic and C.E. Predicates to Pure $\Sigma_1$

`PaperLib.ModelTheory.SequentialTheory.TheoryTNCompiler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/SequentialTheory/TheoryTNCompiler.lean) · 30 public theorems · 35 definitions · 1,459 lines

Flags: 2 formalization caveats

Formalizes Visser's pure-$\Sigma_1$ normal form compiler over `Language.tn`: constructive `IsOrderSigma1` to `IsOrderDelta0` reduction (`orderSigma1ToDelta0`), witness-tower compilation of `IsOrderDelta0` formulas (`compileOrderDelta0Body`, `compileOrderSigma1`), and computable bracket axiom families for `IsOrderSigma1` / `REPred` predicates (`tnNumeralFormulaAt`, `pureSigma1Family`).

**Public declarations** (extracted from source; the module docstring lists none)

`isOrderDelta0Bool`, `isOrderDelta0Bool_eq_true_iff`, `orderSigma1ToDelta0`, `isOrderDelta0_orderSigma1ToDelta0`, `realize_orderSigma1ToDelta0_iff`, `isZeroFormula`, `isZeroFormula_def`, `isPureDelta0_isZeroFormula`, `realize_isZeroFormula_iff`, `isOneFormula`, `isOneFormula_def`, `isPureDelta0_isOneFormula`, `realize_isOneFormula_iff`, `termRelFormula`, `isPureDelta0_termRelFormula`, `SubtermsLt`, `realize_termRelFormula_iff`, `arithTermHeight`, `IsWitnessTower`, `isWitnessTower_def`, `delta0TowerDepth`, `compileOrderDelta0Body`, `isPureDelta0_compileOrderDelta0Body`, `realize_compileOrderDelta0Body_iff`, `towerFormula`, `isPureDelta0_towerFormula`, `realize_towerFormula_iff`, `compileOrderSigma1`, `compileOrderSigma1_def`, `compileOrderSigma1_nat_models_iff`, `tnNumeralFormulaAt`, `tnNumeralFormulaAt_zero`, `tnNumeralFormulaAt_succ`, `isPureDelta0_tnNumeralFormulaAt`, `realize_tnNumeralFormulaAt_iff`, `liftAt_one_zero_tnNumeralFormulaAt`, `primrec_encodeBoundedFormula_tnNumeralFormulaAt`, `pureSigma1FamilyBody`, `isPureDelta0_pureSigma1FamilyBody`, `pureSigma1Family` …

**Literature-linked results**

- *theorem, close match* — Soundness and completeness on Nat of pure-Sigma_1 compilation and computable bracket-axiom representation of arbitrary c.e. predicates (including the diagonal halting set). (8 declarations; Visser 2017)

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Visser 2017](https://doi.org/10.1007/s00500-016-2341-5), *On Q*


### Models of $\mathsf{ZFC}$, Constructible Universe $L$, Well-Ordering Schema, and Countable Models

`PaperLib.ModelTheory.SequentialTheory.ZFCModels` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/SequentialTheory/ZFCModels.lean) · 18 public theorems · 6 definitions · 788 lines

This module bridges `FirstOrder.SetTheory.ZFC.zfcTheory` with cumulative-stage and inner-model set theory, together with downward Löwenheim–Skolem:

1. **Semantic equivalence on `ZFSet` substructures**: `ZFSet.satisfiesZFC_iff_models_zfcTheory` identifies `M.SatisfiesZFC` with `M.toSubstructure ⊨ FirstOrder.SetTheory.ZFC.zfcTheory`, with negative witnesses at $V_\omega$ and $V_{\omega + \omega}$.
2. **Inner models of $\mathsf{ZFC}$ and $L$**: `ZFClass.IsInnerModelZFC.models_zfcTheory` and `ZFSet.constructibleClass_models_zfcTheory` prove that every inner model of $\mathsf{ZFC}$ — in particular Gödel's constructible universe $L$ — models `zfcTheory`.
3. **First-order well-ordering schema and countable models**: `FirstOrder.SetTheory.strictLinearOrderSentence`, `FirstOrder.SetTheory.wellOrderLeastSentence`, and `FirstOrder.SetTheory.wellOrderTheory` axiomatize strict well-ordering schemas in $\mathcal{L}_\in$. Using `ZFSet.phiGlobalWL`, `ZFSet.constructibleClass_models_wellOrder_schema` and `ZFSet.constructibleClass_wellOrder_and_zfc` prove that $L$ satisfies both `zfcTheory` and the full well-ordering schema for $<_L$. Applying the downward Löwenheim–Skolem theorem yields `FirstOrder.SetTheory.exists_countable_zfc_model_with_wellOrder` and `FirstOrder.SetTheory.ZFC.zfcTheory_isSatisfiable`.

**Public declarations** (extracted from source; the module docstring lists none)

`strictLinearOrderSentence`, `strictLinearOrderSentence_def`, `realize_strictLinearOrderSentence_iff`, `wellOrderLeastSentence`, `wellOrderLeastSentence_def`, `realize_wellOrderLeastSentence_iff`, `wellOrderTheory`, `wellOrderTheory_def`, `mem_wellOrderTheory_iff`, `strictLinearOrderSentence_mem_wellOrderTheory`, `wellOrderLeastSentence_mem_wellOrderTheory`, `realize_wellOrderTheory_iff`, `satisfiesZFC_iff_models_zfcTheory`, `not_models_zfcTheory_vonNeumann_omega0`, `not_models_zfcTheory_vonNeumann_omega0_add_omega0`, `IsInnerModelZFC.models_zfcTheory`, `constructibleClass_models_zfcTheory`, `constructibleClass_models_wellOrder_schema`, `constructibleClass_wellOrder_and_zfc`, `exists_countable_zfc_model_with_wellOrder`, `zfcTheory_isSatisfiable`

**Literature-linked results**

- *theorem, exact match* — Gödel's constructible universe L models both first-order ZFC and the parameter-free global definable well-ordering schema &lt;_L. (4 declarations; Gödel 1940; Devlin 1984; Jech 2003)
- *theorem, exact match* — Failure of ZFC in V_omega and V_{omega+omega}, satisfiability of ZFC, and existence of countable ZFC models with a definable global well-ordering by downward Löwenheim-Skolem. (5 declarations; Jech 2003; Kunen 1980)

**Sources**: [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Gödel 1940](https://doi.org/10.1515/9781400881635), *The Consistency of the Continuum Hypothesis*; [Devlin 1984](https://doi.org/10.1007/978-3-662-21723-8), *Constructibility*


### First-Order ZFC Set Theory: Axiomatization, Soundness, and Effective Enumerability

`PaperLib.ModelTheory.SequentialTheory.ZFCTheory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/SequentialTheory/ZFCTheory.lean) · 30 public theorems · 24 definitions · 1,140 lines

This module formalizes full first-order Zermelo–Fraenkel set theory with Choice ($\mathrm{ZFC}$) in the relational membership language `FirstOrder.Language.setTheory` on top of Kripke–Platek set theory (`FirstOrder.SetTheory.kripkePlatekTheory`), characterizes the realization of every $\mathrm{ZFC}$ axiom and schema in arbitrary `Language.setTheory`-structures, establishes soundness on induced substructures of uncountable Grothendieck universes and universe-lifted von Neumann stages (`V_ Ordinal.univ.{u, u + 1}`), deduces satisfiability and syntactic consistency (`not_provable_bot_zfcTheory`), proves recursive enumerability (`zfcTheory_isRE`), and records membership and $V_\omega$ separation witnesses under standard Lean axioms.

**Main declarations**

- `FirstOrder.SetTheory.zfcPowerset`, `FirstOrder.SetTheory.zfcInfinity`, `FirstOrder.SetTheory.zfcSeparationSentence`, `FirstOrder.SetTheory.zfcCollectionSentence`, `FirstOrder.SetTheory.zfcReplacementSentence`, `FirstOrder.SetTheory.zfcFoundationSentence`, `FirstOrder.SetTheory.relKuratowskiPairFormula`, `FirstOrder.SetTheory.zfcChoice`, `FirstOrder.SetTheory.zfcTheory`, `FirstOrder.SetTheory.mem_zfcTheory_iff`, `FirstOrder.SetTheory.kripkePlatekTheory_subset_zfcTheory`: first-order $\mathrm{ZFC}$ sentences, axiom schemas, and Kuratowski ordered-pair formula.
- `FirstOrder.SetTheory.realize_zfcPowerset_iff`, `FirstOrder.SetTheory.realize_zfcInfinity_iff`, `FirstOrder.SetTheory.realize_zfcSeparationSentence_iff`, `FirstOrder.SetTheory.realize_zfcCollectionSentence_iff`, `FirstOrder.SetTheory.realize_zfcReplacementSentence_iff`, `FirstOrder.SetTheory.realize_zfcFoundationSentence_iff`, `FirstOrder.SetTheory.realize_relKuratowskiPairFormula_iff`, `FirstOrder.SetTheory.realize_relKuratowskiPairFormula_substructure`, `FirstOrder.SetTheory.realize_zfcChoice_iff`: realization equivalences on arbitrary `Language.setTheory`-structures and set-induced substructures.
- `FirstOrder.SetTheory.models_zfcTheory_of_isGrothendieckUniverse`, `FirstOrder.SetTheory.vonNeumann_univ_models_zfcTheory`, `FirstOrder.SetTheory.zfcTheory_isSatisfiable`, `FirstOrder.SetTheory.not_provable_bot_zfcTheory`, `FirstOrder.SetTheory.zfcTheory_isRE`: Grothendieck-universe and von Neumann soundness, satisfiability, syntactic consistency, and recursive enumerability.
- Positive and negative witnesses: `FirstOrder.SetTheory.zfcPowerset_mem_zfcTheory`, `FirstOrder.SetTheory.zfcInfinity_mem_zfcTheory`, `FirstOrder.SetTheory.zfcChoice_mem_zfcTheory`, `FirstOrder.SetTheory.not_vonNeumann_omega0_models_zfcInfinity`, `FirstOrder.SetTheory.not_vonNeumann_omega0_models_zfcTheory`.

**Literature-linked results**

- *theorem, exact match* — Axiomatization of full first-order ZFC set theory in Language.setTheory extending Kripke-Platek set theory. (1 declaration; Jech 2003; Kunen 1980)
- *theorem, exact match* — Soundness of first-order ZFC in uncountable Grothendieck universes (and universe-lifted von Neumann stages), syntactic consistency, recursive enumerability, and failure of Infinity in V_omega. (7 declarations; Artin, Grothendieck & Verdier 1972; Jech 2003; Kunen 1980)

**Sources**: [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Séminaire de géométrie algébrique du Bois-Marie 1963–1964: Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 1*


