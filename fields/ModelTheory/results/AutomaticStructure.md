# Automatic Structure

Area `PaperLib.ModelTheory.AutomaticStructure` of DeepMind's PaperLib: 7 modules, 271 public theorems, 116 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Convolution` | 54 | Synchronous Word Convolution and Effective Finite-Automaton Closure |
| `Defs` | 59 | Automatic Presentations and Automatic First-Order Structures |
| `Diophantine` | 67 | Diophantine Definability and the Diophantine Problem over First-Order Structures |
| `FormulaTable` | 21 | Primitive-Recursive Term and Formula Transition-Table Compiler |
| `KhoussainovNerode` | 11 | The Khoussainov--Nerode Theorem and First-Order Decidability |
| `ProjTable` | 10 | Primitive-Recursive Projection Tables for Synchronous Finite Automata |
| `TableCompiler` | 49 | Primitive-Recursive Table Compiler for Synchronous Finite Automata |

### Synchronous Word Convolution and Effective Finite-Automaton Closure

`PaperLib.ModelTheory.AutomaticStructure.Convolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/AutomaticStructure/Convolution.lean) · 54 public theorems · 30 definitions · 1,215 lines

Flags: 1 formalization caveat

This module develops synchronous padding convolution of word tuples together with effective `FinDFA` constructions for synchronous automatic relations:

1. **Synchronous word convolution** (`List.tupleMaxLength`, `List.convolveTuple`, `List.deconvolveCoord`, `List.IsWellPaddedTupleWord`): right-padding an `n`-tuple of words `w : Fin n → List α` with `none` up to `List.tupleMaxLength w` over the product alphabet `Fin n → Option α`, coordinatewise recovery via `List.deconvolveCoord`, injectivity of `List.convolveTuple`, and the exact range characterization `List.mem_range_convolveTuple_iff`.
2. **Convolved languages** (`Language.convolveSet`): mapping `n`-ary word relations `S : Set (Fin n → List α)` to formal languages over `Fin n → Option α`, preserving empty sets, unions, intersections, and set differences by injectivity of `List.convolveTuple`.
3. **Effective `FinDFA` constructions** (`FinDFA.emptyLang`, `FinDFA.univLang`, `FinDFA.ofRegular`, `FinDFA.ofNFA`, `FinDFA.validDomainConv`, `FinDFA.diagEqConv`, `FinDFA.pullbackConv`, `FinDFA.projLastConv`): one-state empty and universal automata, conversion of regular languages to `FinDFA`, powerset determinization with inductive reachability (`FinDFA.NFAReaches`), cartesian-power domain convolution, binary word equality on a regular domain, coordinate pullback along `f : Fin m → Fin n`, and existential projection of the last coordinate over a finite alphabet.

**Main declarations**

- `List.tupleMaxLength`, `List.convolveTuple`, `List.deconvolveCoord`, `List.deconvolveCoord_convolveTuple`, `List.convolveTuple_injective`: synchronous tuple convolution, coordinate extraction, and injectivity.
- `List.IsWellPaddedTupleWord`, `List.isWellPaddedTupleWord_convolveTuple`, `List.convolveTuple_deconvolveCoord_of_isWellPaddedTupleWord`, `List.mem_range_convolveTuple_iff`: exact characterization of well-padded tuple words in the range of `List.convolveTuple`.
- `Language.convolveSet`, `Language.mem_convolveSet_iff`, `Language.convolveTuple_mem_convolveSet_iff`: synchronous convolution languages of `n`-ary word relations and their Boolean-operation preservation lemmas.
- `FinDFA.emptyLang`, `FinDFA.univLang`, `FinDFA.ofRegular`, `FinDFA.NFAReaches`, `FinDFA.ofNFA`, `FinDFA.mem_accepts_ofNFA_iff`: foundational `FinDFA` constructors and powerset determinization.
- `FinDFA.validDomainConv`, `FinDFA.accepts_validDomainConv`, `FinDFA.diagEqConv`, `FinDFA.accepts_diagEqConv`, `FinDFA.pullbackConv`, `FinDFA.accepts_pullbackConv`, `FinDFA.projLastConv`, `FinDFA.accepts_projLastConv`: effective `FinDFA` closure operations for domain powers, diagonal equality, coordinate reindexing, and existential projection.

**Sources**: [Khoussainov & Nerode 1995](https://doi.org/10.1007/3-540-60178-3_93), *Automatic presentations of structures*; [Blumensath & Grädel 2000](https://doi.org/10.1109/lics.2000.855755), *Automatic structures*; Hopcroft & Ullman 1979, *Introduction to automata theory, languages and computation*; [Rabin & Scott 1959](https://doi.org/10.1147/rd.32.0114), *Finite Automata and Their Decision Problems*


### Automatic Presentations and Automatic First-Order Structures

`PaperLib.ModelTheory.AutomaticStructure.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/AutomaticStructure/Defs.lean) · 59 public theorems · 19 definitions · 836 lines

This module formalizes automatic and injective automatic presentations of first-order structures over finite alphabets following Khoussainov and Nerode (1995) and Blumensath and Grädel (2000):

1. **Automatic and injective automatic presentations** (`FirstOrder.Language.AutomaticPresentation`, `FirstOrder.Language.InjectiveAutomaticPresentation`): regular naming languages, surjective or bijective naming maps onto an `L`-structure `M`, synchronous regularity of equality, function graphs, and relations, `FinDFA` accessors (`domainDFA`, `eqDFA`, `funcDFA`, `relDFA`), and promotion (`InjectiveAutomaticPresentation.toAutomaticPresentation`).
2. **Alphabet and isomorphism invariance** (`reindexAlphabet`, `mapEquiv`): transport along alphabet equivalences `α ≃ β` and first-order isomorphisms `M ≃[L] N`, with identity, composition, and promotion compatibility lemmas.
3. **Structure-level automaticity predicates** (`FirstOrder.Language.IsAutomaticStructure`, `FirstOrder.Language.IsInjectiveAutomaticStructure`): canonical `Prop` predicates indexed over `Fin k` alphabets, universe-polymorphic finite-alphabet characterizations (`isAutomaticStructure_iff_exists_fintype`, `isInjectiveAutomaticStructure_iff_exists_fintype`), inclusion of injective automaticity in automaticity, and invariance under `L`-isomorphisms.
4. **Finite-structure automaticity** (`InjectiveAutomaticPresentation.ofSelfAlphabet`, `AutomaticPresentation.ofSelfAlphabet`, `isInjectiveAutomaticStructure_of_fintype`, `isAutomaticStructure_of_fintype`): canonical length-`1` word presentation over `M` witnessing that every finite `L`-structure is both injective-automatic and automatic.

**Main declarations**

- `FirstOrder.Language.AutomaticPresentation`, `FirstOrder.Language.AutomaticPresentation.domainDFA`, `FirstOrder.Language.AutomaticPresentation.eqDFA`, `FirstOrder.Language.AutomaticPresentation.funcDFA`, `FirstOrder.Language.AutomaticPresentation.relDFA`: automatic presentations and their effective `FinDFA` accessors.
- `FirstOrder.Language.InjectiveAutomaticPresentation`, `FirstOrder.Language.InjectiveAutomaticPresentation.toAutomaticPresentation`: injective automatic presentations and their canonical promotion via `FinDFA.diagEqConv`.
- `FirstOrder.Language.AutomaticPresentation.reindexAlphabet`, `FirstOrder.Language.InjectiveAutomaticPresentation.reindexAlphabet`, `FirstOrder.Language.AutomaticPresentation.mapEquiv`, `FirstOrder.Language.InjectiveAutomaticPresentation.mapEquiv`: invariance under alphabet equivalences and `L`-isomorphisms.
- `FirstOrder.Language.IsAutomaticStructure`, `FirstOrder.Language.IsInjectiveAutomaticStructure`, `FirstOrder.Language.isAutomaticStructure_iff_exists_fintype`, `FirstOrder.Language.isInjectiveAutomaticStructure_iff_exists_fintype`, `FirstOrder.Language.IsAutomaticStructure.congr_equiv`, `FirstOrder.Language.IsInjectiveAutomaticStructure.congr_equiv`: structure-level automaticity predicates, finite-alphabet equivalences, and isomorphism invariance.
- `FirstOrder.Language.InjectiveAutomaticPresentation.ofSelfAlphabet`, `FirstOrder.Language.AutomaticPresentation.ofSelfAlphabet`, `FirstOrder.Language.isInjectiveAutomaticStructure_of_fintype`, `FirstOrder.Language.isAutomaticStructure_of_fintype`: length-`1` word presentations and automaticity of finite `L`-structures.

**Sources**: [Khoussainov & Nerode 1995](https://doi.org/10.1007/3-540-60178-3_93), *Automatic presentations of structures*; [Blumensath & Grädel 2000](https://doi.org/10.1109/lics.2000.855755), *Automatic structures*; [Blumensath & Grädel 2004](https://doi.org/10.1007/s00224-004-1133-y), *Finite Presentations of Infinite Structures: Automata and Interpretations*


### Diophantine Definability and the Diophantine Problem over First-Order Structures

`PaperLib.ModelTheory.AutomaticStructure.Diophantine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/AutomaticStructure/Diophantine.lean) · 67 public theorems · 16 definitions · 981 lines

Positive-existential atomic (*Diophantine*) and pure-equational Diophantine definability of relations on first-order `L`-structures, closure under conjunction, term preimage, and existential projection, and effective Gödel coding and Turing decidability of the Diophantine problem over `L`-structures in computable languages.

**Main declarations**

- `Atom`, `Atom.toBoundedFormula`, `Atom.Realize`, `Atom.relabelVars`: syntactic atomic formulas, bijection with `BoundedFormula.IsAtomic`, semantic realization, and variable substitution.
- `IsDiophantineDefinable`, `IsEqDiophantineDefinable`: Diophantine and pure-equational Diophantine definability, equivalence under `[L.IsAlgebraic]`, and closure API (`isEqDiophantineDefinable_univ`, `isDiophantineDefinable_univ`, `isEqDiophantineDefinable_equal`, `isDiophantineDefinable_equal`, `isDiophantineDefinable_rel`, `IsDiophantineDefinable.inter`, `IsEqDiophantineDefinable.inter`, `IsDiophantineDefinable.preimage_terms`, `IsEqDiophantineDefinable.preimage_terms`, `IsDiophantineDefinable.proj_append`, `IsEqDiophantineDefinable.proj_append`, `IsDiophantineDefinable.proj_last`, `IsEqDiophantineDefinable.proj_last`).
- `diophantineSentence`, `realize_diophantineSentence`, `encodeAtom`, `isAtomCode`, `computablePred_isAtomCode`: existential sentence compilation and computable Gödel coding.
- `diophantineSystemCodes`, `IsDecidableDiophantine`, `eqDiophantineSystemCodes`, `IsDecidableEqDiophantine`, `IsDecidableDiophantine.isDecidableEqDiophantine`, `isDecidableDiophantine_of_isDecidable_completeTheory`, `isDecidableEqDiophantine_of_isDecidable_completeTheory`, `isUndecidable_completeTheory_of_not_isDecidableDiophantine`, `isUndecidable_completeTheory_of_not_isDecidableEqDiophantine`.
- Witnesses: `isDecidableDiophantine_punit`, `not_isDiophantineDefinable_empty_of_language_empty`, `exists_isDiophantineDefinable_and_not_isEqDiophantineDefinable_nat`.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Davis 1973](https://doi.org/10.1080/00029890.1973.11993265), *Hilbert's Tenth Problem is Unsolvable*; Marker 2002, *Model theory: An introduction*


### Primitive-Recursive Term and Formula Transition-Table Compiler

`PaperLib.ModelTheory.AutomaticStructure.FormulaTable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/AutomaticStructure/FormulaTable.lean) · 21 public theorems · 9 definitions · 757 lines

Flags: 4 formalization caveats

This module constructs primitive-recursive transition tables (`FinDFA.TableTuple`) directly from Gödel codes of first-order terms (`FirstOrder.Language.encodeTerm`) and bounded formulas (`FirstOrder.Language.encodeBoundedFormula`) over finite alphabets `Fin a`:

1. **Table association-list lookup and iterated intersection/join-projection tables** (`FinDFA.lookupTable`, `FinDFA.prodInterListTable`, `FinDFA.applyJoinProjTable`): primitive-recursive association lookup by `(arity, symbolCode)`, folded conjunction tables, and coordinate-reindexed join-plus-prefix-projection tables over a domain table `DT`, together with `FinDFA.IsTableCode` preservation, `FinDFA.evalTable` characterization, and `Primrec` witnesses.
2. **Term transition-table compiler** (`FirstOrder.Language.termTable`): course-of-values primitive-recursive compilation of Gödel-coded terms `(k, c)` into `(a + 1) ^ (k + 1)`-letter tables, with `varCode`/`funcCode` rewrite equations (`termTable_varCode`, `termTable_funcCode`), `FinDFA.IsTableCode` invariance (`isTableCode_termTable`), and `Primrec` witness (`primrec_termTable`).
3. **Bounded-formula transition-table compiler** (`FirstOrder.Language.formulaTable`): course-of-values primitive-recursive compilation of Gödel-coded bounded formulas `(k, c)` into `(a + 1) ^ k`-letter tables, with case equations for `falsumCode`, `equalCode`, `relCode`, `impCode`, and `allCode`, `FinDFA.IsTableCode` invariance (`isTableCode_formulaTable`), and `Primrec` witness (`primrec_formulaTable`).

**Main declarations**

- `FinDFA.lookupTable`, `FinDFA.lookupTable_eq_of_mem_of_unique`, `FinDFA.primrec_lookupTable`: primitive-recursive association-list lookup for symbol transition tables.
- `FinDFA.prodInterListTable`, `FinDFA.isTableCode_prodInterListTable`, `FinDFA.evalTable_prodInterListTable`, `FinDFA.primrec_prodInterListTable`: iterated `FinDFA.prodInterTbl` fold from a base table `D₀`.
- `FinDFA.applyJoinProjTable`, `FinDFA.isTableCode_applyJoinProjTable`, `FinDFA.primrec_applyJoinProjTable`: joined symbol and argument-graph tables followed by existential projection of the `m` intermediate coordinates.
- `FirstOrder.Language.termTable`, `FirstOrder.Language.termTable_varCode`, `FirstOrder.Language.termTable_funcCode`, `FirstOrder.Language.isTableCode_termTable`, `FirstOrder.Language.primrec_termTable`: effective term-graph table compiler.
- `FirstOrder.Language.formulaTable`, `FirstOrder.Language.formulaTable_falsumCode`, `FirstOrder.Language.formulaTable_equalCode`, `FirstOrder.Language.formulaTable_relCode`, `FirstOrder.Language.formulaTable_impCode`, `FirstOrder.Language.formulaTable_allCode`, `FirstOrder.Language.isTableCode_formulaTable`, `FirstOrder.Language.primrec_formulaTable`: effective bounded-formula satisfaction table compiler.

**Sources**: [Khoussainov & Nerode 1995](https://doi.org/10.1007/3-540-60178-3_93), *Automatic presentations of structures*; [Blumensath & Grädel 2004](https://doi.org/10.1007/s00224-004-1133-y), *Finite Presentations of Infinite Structures: Automata and Interpretations*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; Hopcroft & Ullman 1979, *Introduction to automata theory, languages and computation*


### The Khoussainov--Nerode Theorem and First-Order Decidability

`PaperLib.ModelTheory.AutomaticStructure.KhoussainovNerode` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/AutomaticStructure/KhoussainovNerode.lean) · 11 public theorems · 9 definitions · 1,197 lines

This module formalizes the Khoussainov--Nerode theorem for automatic presentations of first-order structures over finite alphabets:

1. **Automata for first-order terms and formulas** (`FirstOrder.Language.AutomaticPresentation.termDFA`, `FirstOrder.Language.AutomaticPresentation.boundedFormulaDFA`): structural construction of effective `FinDFA`s over `(Fin (k + 1) → Option α)` and `(Fin k → Option α)` recognizing the synchronous graph $\Gamma_\nu(t)$ of every `L`-term `t : L.Term (Empty ⊕ Fin k)` and the synchronous satisfaction relation $\mathrm{Sat}_\nu(\varphi)$ of every bounded `L`-formula `φ : L.BoundedFormula Empty k` (`accepts_termDFA`, `accepts_boundedFormulaDFA`).
2. **Effective decidability of the complete theory** (`FirstOrder.Language.isDecidable_completeTheory_of_automatic`, `FirstOrder.Language.isDecidable_completeTheory_of_injectiveAutomatic`): by encoding the finite symbol tables of `[ComputableLanguage L]`, `[Finite (Σ n, L.Functions n)]`, and `[Finite (Σ n, L.Relations n)]` and compiling Gödel codes of bounded formulas into explicit `FinDFA` table codes via course-of-values recursion, the complete theory `L.completeTheory M` of any nonempty automatic `L`-structure `M` is computable (`Theory.IsDecidable`).
3. **Diophantine undecidability criteria and non-vacuity witnesses** (`FirstOrder.Language.not_isAutomaticStructure_of_isUndecidable_completeTheory`, `FirstOrder.Language.not_isAutomaticStructure_of_not_isDecidableDiophantine`, `FirstOrder.Language.not_isAutomaticStructure_of_not_isDecidableEqDiophantine`, `FirstOrder.Language.not_isInjectiveAutomaticStructure_of_not_isDecidableDiophantine`, `FirstOrder.Language.not_isInjectiveAutomaticStructure_of_not_isDecidableEqDiophantine`, `FirstOrder.Language.isDecidable_completeTheory_of_automatic_punit`, `FirstOrder.Language.isDecidable_completeTheory_of_automatic_fin_two`): contrapositive non-automaticity criteria connecting Khoussainov--Nerode with undecidable complete theories and undecidable Diophantine problems, together with concrete decidability witnesses on finite structures.

**Main declarations**

- `FirstOrder.Language.AutomaticPresentation.termDFA`, `FirstOrder.Language.AutomaticPresentation.accepts_termDFA`: explicit `FinDFA` accepting $\otimes(\Gamma_\nu(t))$ for every `L`-term `t`.
- `FirstOrder.Language.AutomaticPresentation.boundedFormulaDFA`, `FirstOrder.Language.AutomaticPresentation.accepts_boundedFormulaDFA`: explicit `FinDFA` accepting $\otimes(\mathrm{Sat}_\nu(\varphi))$ for every bounded `L`-formula `φ`.
- `FirstOrder.Language.isDecidable_completeTheory_of_automatic`, `FirstOrder.Language.isDecidable_completeTheory_of_injectiveAutomatic`: Khoussainov--Nerode decidability of `L.completeTheory M` for nonempty automatic and injective-automatic structures.
- `FirstOrder.Language.not_isAutomaticStructure_of_isUndecidable_completeTheory`, `FirstOrder.Language.not_isAutomaticStructure_of_not_isDecidableDiophantine`, `FirstOrder.Language.not_isAutomaticStructure_of_not_isDecidableEqDiophantine`, `FirstOrder.Language.not_isInjectiveAutomaticStructure_of_not_isDecidableDiophantine`, `FirstOrder.Language.not_isInjectiveAutomaticStructure_of_not_isDecidableEqDiophantine`: undecidability-based criteria refuting automaticity and injective automaticity.
- `FirstOrder.Language.isDecidable_completeTheory_of_automatic_punit`, `FirstOrder.Language.isDecidable_completeTheory_of_automatic_fin_two`: concrete positive non-vacuity witnesses.

**Sources**: [Khoussainov & Nerode 1995](https://doi.org/10.1007/3-540-60178-3_93), *Automatic presentations of structures*; [Blumensath & Grädel 2000](https://doi.org/10.1109/lics.2000.855755), *Automatic structures*; [Blumensath & Grädel 2004](https://doi.org/10.1007/s00224-004-1133-y), *Finite Presentations of Infinite Structures: Automata and Interpretations*; [Davis 1973](https://doi.org/10.1080/00029890.1973.11993265), *Hilbert's Tenth Problem is Unsolvable*


### Primitive-Recursive Projection Tables for Synchronous Finite Automata

`PaperLib.ModelTheory.AutomaticStructure.ProjTable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/AutomaticStructure/ProjTable.lean) · 10 public theorems · 14 definitions · 1,185 lines

This module constructs explicit primitive-recursive transition tables (`FinDFA.TableTuple`) for existential coordinate projection of synchronous finite-automaton relations over `Fin a`:

1. **Last-coordinate projection table** (`FinDFA.projLastTable`): given a base-`a` domain table `D` and an `(a + 1) ^ (n + 1)`-letter table `M`, computes a bitmask powerset determinization over `2 ^ (D.1 * 2 * M.1)` states together with a `D.1 * M.1`-step bounded backward reachability table for padded `Fin.snoc (fun _ ↦ none) (some y)` tails, intersected with `FinDFA.validDomainTable D a n` to match `FinDFA.projLastConv`.
2. **Block-prefix projection table** (`FinDFA.projPrefixTable`): iterates `FinDFA.projLastTable` over the trailing `m` coordinates from arity `n + m` down to arity `n`, preserving `FinDFA.IsTableCode`, soundness against `FinDFA.evalTable`, and primitive recursiveness.

**Main declarations**

- `FinDFA.projNFATable`, `FinDFA.projLastTable`, `FinDFA.projLastTable_def`, `FinDFA.isTableCode_projLastTable`, `FinDFA.projLastTable_evalTable`, `FinDFA.primrec_projLastTable`: primitive-recursive last-coordinate projection table, table-code invariant, and evaluation soundness.
- `FinDFA.projPrefixTable`, `FinDFA.projPrefixTable_def`, `FinDFA.projPrefixTable_zero`, `FinDFA.projPrefixTable_succ`, `FinDFA.isTableCode_projPrefixTable`, `FinDFA.projPrefixTable_evalTable`, `FinDFA.primrec_projPrefixTable`: iterated `m`-coordinate projection table, table-code invariant, and evaluation soundness.

**Sources**: [Khoussainov & Nerode 1995](https://doi.org/10.1007/3-540-60178-3_93), *Automatic presentations of structures*; [Blumensath & Grädel 2004](https://doi.org/10.1007/s00224-004-1133-y), *Finite Presentations of Infinite Structures: Automata and Interpretations*; [Rabin & Scott 1959](https://doi.org/10.1147/rd.32.0114), *Finite Automata and Their Decision Problems*; Hopcroft & Ullman 1979, *Introduction to automata theory, languages and computation*


### Primitive-Recursive Table Compiler for Synchronous Finite Automata

`PaperLib.ModelTheory.AutomaticStructure.TableCompiler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/AutomaticStructure/TableCompiler.lean) · 49 public theorems · 19 definitions · 1,451 lines

Flags: 2 formalization caveats

This module develops an explicit primitive-recursive table-tuple representation `FinDFA.TableTuple := ℕ × List (List ℕ) × ℕ × List Bool` for deterministic finite automata (`FinDFA`) and synchronous tuple-convolution automata over `Fin n → Option (Fin a)`:

1. **Base-`(a + 1)` tuple indexing** (`FinDFA.tupleOptEquivFin`, `FinDFA.tupleOptEquivFin_apply_snoc`, `FinDFA.tupleOptEquivFin_digit`, `FinDFA.tupleOptEquivFin_const_none`, `FinDFA.tupleOptEquivFin_eq_allNone_iff`, `FinDFA.tupleOptEquivFin_apply_comp`): an explicit bijection `(Fin n → Option (Fin a)) ≃ Fin ((a + 1) ^ n)` together with snoc, digit extraction, all-`none` characterization, and coordinate-composition recurrence formulas.
2. **Valid transition tables and direct `IsTableCode` evaluation** (`FinDFA.TableTuple`, `FinDFA.tblStep`, `FinDFA.tblAcc`, `FinDFA.evalTable`, `FinDFA.tableOfDFA`, `FinDFA.ValidTableFor`, `FinDFA.validTableFor_of_tableOfDFA`, `FinDFA.validTableFor_evalBool`): evaluation invariant matching raw table tuples `M` against `T : FinDFA γ`, together with primitive-recursive evaluation (`FinDFA.primrec_evalTable`).
3. **Primitive-recursive closure tables** (`FinDFA.emptyLangTable`, `FinDFA.prodTbl`, `FinDFA.prodInterTbl`, `FinDFA.prodUnionTbl`, `FinDFA.sdiffTbl`, `FinDFA.validDomainTable`, `FinDFA.pullbackTable`): explicit primitive-recursive table constructors matching `FinDFA.emptyLang`, `FinDFA.prod`, `FinDFA.prodInter`, `FinDFA.prodUnion`, `FinDFA.sdiff`, `FinDFA.validDomainConv`, and `FinDFA.pullbackConv`, with `FinDFA.IsTableCode` preservation, `evalTable` soundness theorems, and `Primrec` witnesses.

**Main declarations**

- `FinDFA.TableTuple`, `FinDFA.tblStep`, `FinDFA.tblAcc`, `FinDFA.evalTable`, `FinDFA.primrec_tblStep`, `FinDFA.primrec₂_tblAcc`, `FinDFA.primrec_evalTable`: primitive-recursive raw table representation and execution.
- `FinDFA.tupleOptEquivFin`, `FinDFA.tupleOptEquivFin_apply_snoc`, `FinDFA.tupleOptEquivFin_digit`, `FinDFA.tupleOptEquivFin_const_none`, `FinDFA.tupleOptEquivFin_eq_allNone_iff`, `FinDFA.tupleOptEquivFin_apply_comp`: explicit `Fin`-indexing of `(Fin n → Option (Fin a))`.
- `FinDFA.tableOfDFA`, `FinDFA.ValidTableFor`, `FinDFA.validTableFor_of_tableOfDFA`, `FinDFA.validTableFor_evalBool`: table-validation invariant and evaluation soundness.
- `FinDFA.emptyLangTable`, `FinDFA.prodTbl`, `FinDFA.prodInterTbl`, `FinDFA.prodUnionTbl`, `FinDFA.sdiffTbl`, `FinDFA.validDomainTable`, `FinDFA.pullbackTable`: primitive-recursive closure operations on synchronous DFA tables.

**Sources**: [Khoussainov & Nerode 1995](https://doi.org/10.1007/3-540-60178-3_93), *Automatic presentations of structures*; Hopcroft & Ullman 1979, *Introduction to automata theory, languages and computation*; [Rabin & Scott 1959](https://doi.org/10.1147/rd.32.0114), *Finite Automata and Their Decision Problems*


