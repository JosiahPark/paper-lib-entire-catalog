# Temporal

Area `PaperLib.Logic.Temporal` of DeepMind's PaperLib: 20 modules, 840 public theorems, 259 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 145 | Bounded-Horizon Signal Temporal Logic: Syntax and Tarskian Trace Semantics |
| `BetwDichotomy` | 1 | Non-Betweenness Dichotomy for Expansions of $(\mathbb{Q}; <)$ |
| `BuchiTranslation` | 10 | Vardi–Wolper Büchi Automaton Construction for Propositional LTL |
| `CTLStar` | 123 | Propositional `CTL` and `CTL*`: Kripke Semantics, Linear Prefix Encodings, and Embedding |
| `CameronPermutations` | 1 | Symmetric-Group Closure for Temporal Structures Violating Cyclic Separation |
| `ClassificationPillar` | 7 | Classification Theorems for Temporal Structures |
| `EndomorphismClassification` | 2 | Endomorphism Classification for Temporal Structures |
| `EqualityDichotomy` | 2 | Equality-Language Dichotomy for Permutation-Invariant Temporal Structures |
| `GeneratingSets` | 4 | Tightened `mi`-Clauses and Relational Generating Set for `pp`-Preserved Temporal Relations |
| `GridRamsey` | 19 | Canonical Grid Behaviors of Order-Preserving Binary Operations on `ℚ` |
| `LTLCTLModelChecking/CTLFixpointBisimulation` | 97 | LTL Büchi Semantics, Emerson–Clarke Fixed Points, Finite CTL Model Checking, and Bisimulation |
| `LinearNormalForms` | 21 | Linear Normal Forms (`mx`, `ll`) and Polymorphism Profile of `J` |
| `Monitorability` | 55 | Runtime Verification Monitors, Pnueli–Zaks Monitorability, and Partial Monitors |
| `MxDichotomy` | 2 | Clone Characterization and Dichotomy for `opMx`-Preserved Temporal Structures |
| `NormalForms` | 21 | Syntactic Normal Forms for Temporal Relations Preserved by `pp`, `min`, and `mi` |
| `Operations` | 88 | Temporal Structures, Named Relations, and Canonical Polymorphisms over $(\mathbb{Q}; <)$ |
| `PpDichotomy` | 3 | Dichotomy for `pp`-Preserved Expansions of $(\mathbb{Q}; <)$ |
| `Robustness` | 69 | Quantitative Robustness Semantics and Dynamic-Programming Scans for Signal Temporal Logic |
| `SignalTemporalLogic/Basic` | 75 | Discrete-Time Signal Temporal Logic and Space Robustness |
| `Syntax` | 95 | Linear Temporal Logic: Syntax, Trace Operations, and Infinite-Trace Semantics |

### Bounded-Horizon Signal Temporal Logic: Syntax and Tarskian Trace Semantics

`PaperLib.Logic.Temporal.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Temporal/Basic.lean) · 145 public theorems · 17 definitions · 897 lines

This module develops bounded-horizon Signal Temporal Logic (STL) over an arbitrary atomic proposition type `P` and preordered time domain `(T, ≤)`:

- Nonempty closed order windows `IntervalWindow T` with degenerate point windows, full-horizon windows over bounded preorders, and finite support `Finset`s over locally finite preorders.
- Inductive temporal syntax `STLFormula P T` with Boolean connectives, windowed `eventually` and `always` modalities, causal prefix modalities (`alwaysBefore`, `eventuallyBefore`), future suffix modalities (`alwaysAfter`, `eventuallyAfter`), derived connectives (`imp`, `iff`, `xor`, `«until»`, `untilFull`), syntactic positivity (`IsPositive`), operator depth (`depth`), and covariant atomic renaming (`mapAtom`).
- Tarskian Boolean trace satisfaction `STLFormula.SatisfiesBool`, strict-positivity and nonnegativity signal threshold specializations `STLFormula.Satisfies` and `STLFormula.SatisfiesNonneg`, semantic equivalence `STLFormula.SemanticEquiv`, classical Boolean and temporal De Morgan equivalences, valuation monotonicity of positive formulas, and concrete two-step separation witnesses on `Fin 2`.

**Main declarations**

- `IntervalWindow`, `IntervalWindow.point`, `IntervalWindow.full`, `IntervalWindow.toFinset`: bounded closed interval windows $[I.\mathrm{lower}, I.\mathrm{upper}]$ on preorders and locally finite orders.
- `STLFormula`, `STLFormula.imp`, `STLFormula.iff`, `STLFormula.xor`, `STLFormula.«until»`, `STLFormula.untilFull`: primitive and derived bounded-horizon Signal Temporal Logic syntax.
- `STLFormula.IsPositive`, `STLFormula.depth`, `STLFormula.mapAtom`: negation-freeness, operator depth, and functorial atomic renaming.
- `STLFormula.SatisfiesBool`, `STLFormula.Satisfies`, `STLFormula.SatisfiesNonneg`, `STLFormula.SemanticEquiv`: Boolean and signal-threshold Tarskian trace semantics and semantic equivalence.
- `STLFormula.IsPositive.satisfiesBool_mono`, `STLFormula.Satisfies.satisfiesNonneg`: valuation monotonicity and strict-to-nonnegative threshold relaxation on the positive fragment.
- `STLFormula.not_semanticEquiv_alwaysBefore_alwaysAfter`, `STLFormula.not_semanticEquiv_untilFull_eventually_alwaysAfter`: concrete `Fin 2` witnesses separating past-prefix operators from future-suffix counterparts.

**Sources**: [Mehdipour, Vasile & Belta 2019](https://doi.org/10.23919/acc.2019.8814487), *Arithmetic-Geometric Mean Robustness for Control from Signal Temporal Logic Specifications*; [Ouaknine & Worrell 2007](https://doi.org/10.2168/lmcs-3(1:8)2007), *On the decidability and complexity of Metric Temporal Logic over finite words*; [Aksaray, Jones, Kong et al. 2016](https://doi.org/10.1109/cdc.2016.7799279), *Q-Learning for robust satisfaction of signal temporal logic specifications*


### Non-Betweenness Dichotomy for Expansions of $(\mathbb{Q}; <)$

`PaperLib.Logic.Temporal.BetwDichotomy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Temporal/BetwDichotomy.lean) · 1 public theorems · 2 definitions · 1,143 lines

This module proves unconditionally under standard Lean axioms that any temporal structure primitively positively defining `<` that is preserved by none of `opPp`, `dualOp opPp`, `opLl`, or `dualOp opLl` has every polymorphism preserving `relBetw`, and hence primitively positively defines `relBetw`.

**Main results**

- `PaperLib.Temporal.lt_not_pp_not_ll_implies_ppDef_betw`: `<`-defining temporal structures without `opPp`, `dualOp opPp`, `opLl`, or `dualOp opLl` primitively positively define `relBetw`.

**Sources**: [Bodirsky & Kára 2010](https://doi.org/10.1145/1667053.1667058), *The complexity of temporal constraint satisfaction problems*


### Vardi–Wolper Büchi Automaton Construction for Propositional LTL

`PaperLib.Logic.Temporal.BuchiTranslation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Temporal/BuchiTranslation.lean) · 10 public theorems · 10 definitions · 601 lines

This module constructs, for every propositional Linear Temporal Logic formula `φ : LTL.Formula AP` and an arbitrary state-to-proposition valuation `val : α → AP → Prop`, a finite-state nondeterministic Büchi automaton (`LTL.Formula.toNBA`) recognizing the exact infinite-trace language `LTL.Formula.language val φ`.

**Main declarations**

- `LTL.Formula.flipNeg`, `LTL.Formula.closure`: negation-closed subformula closure of an LTL formula with `card_closure_le : (closure φ).card ≤ 2 * φ.size`.
- `LTL.Formula.IsHintikka`, `LTL.Formula.HintikkaStep`: Hintikka atoms and one-step tableau transitions.
- `LTL.Formula.untilSubformulas`, `LTL.Formula.TableauState`, `LTL.Formula.toNBA`: finite-state degeneralized nondeterministic Büchi automaton recognizing `LTL.Formula.language val φ`.
- `LTL.Formula.language_toNBA`: exact language equivalence `(φ.toNBA val).language = LTL.Formula.language val φ`.
- `LTL.Formula.card_tableauState_le`: finite state-space bound on `TableauState φ`.

**Sources**: [Thomas 1990](https://doi.org/10.1016/b978-0-444-88074-1.50009-3), *Automata on Infinite Objects*; [Henriksen & Thiagarajan 1999](https://doi.org/10.1016/s0168-0072(98)00039-6), *Dynamic linear time temporal logic*; [Burgess & Gurevich 1985](https://doi.org/10.1305/ndjfl/1093870820), *The decision problem for linear temporal logic.*


### Propositional `CTL` and `CTL*`: Kripke Semantics, Linear Prefix Encodings, and Embedding

`PaperLib.Logic.Temporal.CTLStar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Temporal/CTLStar.lean) · 123 public theorems · 48 definitions · 1,455 lines

This module develops propositional Computation Tree Logic (`CTL`) and Full Computation Tree Logic (`CTL*`) over total Kripke structures (`CTL.KripkeStructure`) built on Mathlib's `SetRel` and infinite traces with `LTL.suffix`:

- **Part 1 (`CTL`)**: total Kripke structures (`CTL.KripkeStructure`), infinite paths (`IsPath`, `IsPathFrom`, `exists_pathFrom`), inductive `CTL.Formula` syntax with `EX`/`AX`/`EU`/`AU`/ `ER`/`AR`, Tarskian satisfaction (`CTL.Formula.Satisfies`), satisfiability (`CTLSat`), and linear-size prefix-token binary encoding (`CTL.encodeCTL`) with injective prefix decoder (`CTL.parseTokens`).
- **Part 2 (`CTL*`)**: mutual inductive state and path formulas (`CTLStar.StateFormula`, `CTLStar.PathFormula`), derived operators (`or`, `forallPath`, `release`, `always`, `eventually`), mutual Kripke satisfaction (`StateSatisfies`, `PathSatisfies`, `StateFormula.Satisfies`, `PathFormula.Satisfies`), satisfiability (`CTLStarSat`), and linear-size prefix-token binary encoding (`CTLStar.encodeCTLStar`) with mutual injective prefix decoders (`CTLStar.parseStateTokens`, `CTLStar.parsePathTokens`).
- **Part 3 (Standard-Axiom Embedding & Witnesses)**: the canonical embedding `CTL.Formula.toCTLStar`, exact semantic preservation (`CTL.Formula.satisfies_toCTLStar_iff`, `CTL.Formula.satisfiable_toCTLStar_iff`), nontrivial satisfiability/unsatisfiability witnesses (`CTL.exists_ex_top_satisfiable`), and a totality-sharpness counterexample on `(Unit, ∅)` (`CTL.exists_nonTotal_deadEnd_fails_ex_top`, `CTL.not_satisfiable_ax_bot`).

**Main declarations**

- `CTL.KripkeStructure`, `CTL.KripkeStructure.val`, `CTL.KripkeStructure.IsPath`, `CTL.KripkeStructure.IsPathFrom`, `CTL.KripkeStructure.exists_pathFrom`.
- `CTL.Formula`, `CTL.Formula.Satisfies`, `CTL.Formula.Satisfiable`, `CTL.CTLSat`, `CTL.toTokens`, `CTL.encodeCTL`, `CTL.parseTokens`, `CTL.encodeCTL_injective`.
- `CTLStar.StateFormula`, `CTLStar.PathFormula`, `CTLStar.StateSatisfies`, `CTLStar.PathSatisfies`, `CTLStar.StateFormula.Satisfies`, `CTLStar.PathFormula.Satisfies`, `CTLStar.StateFormula.Satisfiable`, `CTLStar.CTLStarSat`, `CTLStar.toStateTokens`, `CTLStar.toPathTokens`, `CTLStar.encodeCTLStar`, `CTLStar.parseStateTokens`, `CTLStar.parsePathTokens`, `CTLStar.encodeCTLStar_injective`.
- `CTL.Formula.toCTLStar`, `CTL.Formula.satisfies_toCTLStar_iff`, `CTL.Formula.satisfiable_toCTLStar_iff`, `CTL.exists_ex_top_satisfiable`, `CTL.exists_nonTotal_deadEnd_fails_ex_top`, `CTL.not_satisfiable_ax_bot`.

**Sources**: [Reynolds 2001](https://doi.org/10.2307/2695091), *An axiomatization of full Computation Tree Logic*; [Blackburn, de Rijke & Venema 2001](https://doi.org/10.1017/cbo9781107050884), *Modal Logic*; [Clarkson, Finkbeiner, Koleini et al. 2014](https://doi.org/10.1007/978-3-642-54792-8_15), *Temporal Logics for Hyperproperties*


### Symmetric-Group Closure for Temporal Structures Violating Cyclic Separation

`PaperLib.Logic.Temporal.CameronPermutations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Temporal/CameronPermutations.lean) · 1 public theorems · 4 definitions · 1,400 lines

This module proves the combinatorial permutation-generation core of Cameron's classification of first-order reducts of $(\mathbb{Q}; <)$: whenever a temporal structure $(L, \mathbb{Q})$ has only injective endomorphisms and admits an endomorphism violating the 4-ary cyclic separation relation `relSep`, its relations are preserved by all permutations of $\mathbb{Q}$.

**Main results**

- `PaperLib.Temporal.isPreservedByAllPermutations_of_not_relSep`: any temporal structure with only injective endomorphisms and an endomorphism violating `relSep` is preserved by all permutations of $\mathbb{Q}$.

**Sources**: [Cameron 1976](https://doi.org/10.1007/bf01214702), *Transitivity of permutation groups on unordered sets*; [Bodirsky & Kára 2010](https://doi.org/10.1145/1667053.1667058), *The complexity of temporal constraint satisfaction problems*


### Classification Theorems for Temporal Structures

`PaperLib.Logic.Temporal.ClassificationPillar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Temporal/ClassificationPillar.lean) · 7 public theorems · 0 definitions · 339 lines

This module exports the clone-theoretic classification theorems for temporal structures (first-order reducts of $(\mathbb{Q}; <)$), proved unconditionally under standard Lean axioms, together with sharpness theorems for the canonical boundary relations $T_3$ and $X$:

1. **Endomorphism classification** ([BK09], Theorem 20): every temporal structure either has a constant endomorphism, primitively positively defines one of $<, \mathrm{Cycl}, \mathrm{Betw}, \mathrm{Sep}$, or is preserved by all permutations of $\mathbb{Q}$.
2. **Binary witnesses against $\le$ and $\mathrm{pp}$-dichotomies** ([BK09], Lemmas 10, 35, 36 and Propositions 27, 29): any temporal structure with a polymorphism violating $\le$ has a binary polymorphism violating $\le$; a first-order expansion of $(\mathbb{Q}; <)$ preserved by `opPp` and a binary polymorphism violating $\le$ is preserved by `opMi` or `opMx`; and every first-order expansion of $(\mathbb{Q}; <)$ preserved by `opPp` either primitively positively defines $T_3$ or is preserved by `opMi`, `opMx`, or `opMin`.
3. **Clone of `opMx` and dichotomy for `opMx`-preserved structures** ([Ryd21], Lemma 4.1 and Theorem 5.2): the local clone generated by `opMx` and $\mathrm{Aut}(\mathbb{Q}; <)$ equals $\mathrm{Pol}(\mathbb{Q}; X)$, and every temporal structure preserved by `opMx` either primitively positively defines $X$ or is preserved by a constant operation or by `opMin`.

**Main results**

- `PaperLib.Temporal.isPolymorphism_opPp_relT3`, `PaperLib.Temporal.not_isPolymorphism_opMin_relT3`, `PaperLib.Temporal.not_isPolymorphism_opMi_relT3`, `PaperLib.Temporal.not_isPolymorphism_opMx_relT3`: sharpness properties of `relT3`.
- `PaperLib.Temporal.isPolymorphism_opMx_relX`, `PaperLib.Temporal.not_isPolymorphism_opMin_relX`: sharpness properties of `relX`.
- `PaperLib.Temporal.pp_not_ppDefinable_le_implies_mi_or_mx`: corollary deriving `opMi` or `opMx` from `opPp` and non-pp-definability of `≤`.
- Re-exported from `EndomorphismClassification`, `PpDichotomy`, and `MxDichotomy`: `PaperLib.Temporal.temporal_endomorphism_classification`, `PaperLib.Temporal.exists_binary_polymorphism_not_relLe`, `PaperLib.Temporal.pp_binary_not_relLe_implies_mi_or_mx`, `PaperLib.Temporal.pp_preserved_temporal_dichotomy`, `PaperLib.Temporal.mem_localClosure_opMx_iff_isPolymorphism_relX`, `PaperLib.Temporal.mx_preserved_temporal_dichotomy`.

**Sources**: [Dougherty, Gildea & Korban 2021](https://doi.org/10.1142/s0218196721500223), *Extending an established isomorphism between group rings and a subring of the n × n matrices*; [Bodirsky & Kára 2010](https://doi.org/10.1145/1667053.1667058), *The complexity of temporal constraint satisfaction problems*


### Endomorphism Classification for Temporal Structures

`PaperLib.Logic.Temporal.EndomorphismClassification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Temporal/EndomorphismClassification.lean) · 2 public theorems · 13 definitions · 1,063 lines

This module establishes Cameron's classification of first-order reducts of $(\mathbb{Q}; <)$ at the level of temporal endomorphisms and primitive positive definability (Bodirsky and Kára 2009, Theorem 20), proved unconditionally under standard Lean axioms:

1. **Signature-free Bodirsky–Nešetřil for temporal structures** (`isPPDefinable_iff_forall_polymorphism_of_temporal`): because every temporal relation of arity $k$ is determined by its weak-order profile subset, any temporal structure $(L, \mathbb{Q})$ (even over an uncountable signature $L$) has the same polymorphisms and primitively positively definable relations as a countable-signature quotient, removing the signature-countability hypothesis from `bodirsky_nesetril_iff`.
2. **Unary diagonal definability criterion**: if every endomorphism of $(L, \mathbb{Q})$ preserves a relation $R$ and $\mathrm{Aut}(L, \mathbb{Q})$ acts transitively on $R$, then $R$ is primitively positively definable in $(L, \mathbb{Q})$.
3. **Endomorphism classification** (`temporal_endomorphism_classification`): every temporal structure $(L, \mathbb{Q})$ either admits a constant endomorphism, primitively positively defines one of $<$, $\mathrm{Cycl}$, $\mathrm{Betw}$, $\mathrm{Sep}$, or is preserved by all permutations of $\mathbb{Q}$.

**Main results**

- `PaperLib.Temporal.isPPDefinable_iff_forall_polymorphism_of_temporal`: Bodirsky–Nešetřil characterization for arbitrary-signature temporal structures.
- `PaperLib.Temporal.temporal_endomorphism_classification`: Bodirsky–Kára Theorem 20 (Cameron's classification of temporal reducts).

**Sources**: [Cameron 1976](https://doi.org/10.1007/bf01214702), *Transitivity of permutation groups on unordered sets*; [Bodirsky & Kára 2010](https://doi.org/10.1145/1667053.1667058), *The complexity of temporal constraint satisfaction problems*


### Equality-Language Dichotomy for Permutation-Invariant Temporal Structures

`PaperLib.Logic.Temporal.EqualityDichotomy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Temporal/EqualityDichotomy.lean) · 2 public theorems · 0 definitions · 648 lines

This module proves the equality-language dichotomy of Bodirsky and Kára (2008) unconditionally under standard Lean axioms: every permutation-invariant temporal structure on `ℚ` admitting neither a constant endomorphism nor the binary injection `opLl` primitively positively defines disequality `≠` together with either a ternary relation `T` (`x = y ∨ y = z`, containing `(0,0,1)` and `(1,0,0)`) or a `4`-ary relation `T` (`x = y ∨ u = v`, containing `(0,0,1,2)` and `(1,2,0,0)`).

**Main results**

- `PaperLib.Temporal.isPPDefinable_relNe_of_perm_not_const`: any permutation-invariant temporal structure without a constant endomorphism primitively positively defines `≠`.
- `PaperLib.Temporal.equality_dichotomy_not_opLl`: non-Horn equality-language dichotomy.

**Sources**: [Bodirsky & Kára 2007](https://doi.org/10.1007/s00224-007-9083-9), *The Complexity of Equality Constraint Languages*


### Tightened `mi`-Clauses and Relational Generating Set for `pp`-Preserved Temporal Relations

`PaperLib.Logic.Temporal.GeneratingSets` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Temporal/GeneratingSets.lean) · 4 public theorems · 3 definitions · 600 lines

This module establishes:

1. **Tightened `MiClause` CNF (`exists_tightened_miClauses`)**: every temporal relation of positive arity preserved by `opMi` admits a conjunctive normal form of `MiClause`s in which every literal is irredundant and no $\ge$ literal can be tightened to $>$.
2. **Relational generating set for `opPp` ([Bod21], Theorem 12.7.4)**: a temporal relation of positive arity is preserved by `opPp` if and only if it is primitively positively definable in $(\mathbb{Q}; \neq, R^{\min}_{\le}, S^{\mathrm{mi}})$.

**Main definitions**

- `PaperLib.Temporal.PpGenRel`, `PaperLib.Temporal.PpGenLang`, `PaperLib.Temporal.ppGenStructure`: the three-relation generating template $(\mathbb{Q}; \neq, R^{\min}_{\le}, S^{\mathrm{mi}})$.

**Main results**

- `PaperLib.Temporal.exists_tightened_miClauses`: tightened CNF characterization for `opMi`.
- `PaperLib.Temporal.isPolymorphism_opPp_iff_isPPDefinable_ppGen`: a temporal relation is preserved by `opPp` iff it is primitively positively definable in $(\mathbb{Q}; \neq, R^{\min}_{\le}, S^{\mathrm{mi}})$.

**Sources**: [Bodirsky & Rydval 2022](https://doi.org/10.1145/3566051), *On the Descriptive Complexity of Temporal Constraint Satisfaction Problems*; [Bodirsky 2012](https://doi.org/10.48550/arxiv.1201.0856), *Complexity Classification in Infinite-Domain Constraint Satisfaction*


### Canonical Grid Behaviors of Order-Preserving Binary Operations on `ℚ`

`PaperLib.Logic.Temporal.GridRamsey` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Temporal/GridRamsey.lean) · 19 public theorems · 5 definitions · 649 lines

This module proves infinite and finite pair Ramsey theorems and classifies the canonical behavior of every `<`-preserving binary operation `g : (Fin 2 → ℚ) → ℚ` on finite product grids: on every product of an infinite increasing sequence and a sufficiently large finite (or infinite) increasing sequence, `g` induces one of the six canonical weak orders (`pi1`, `lex12`, `lex12Neg`, `pi2`, `lex21`, `lex21Neg`).

**Main definitions**

- `PaperLib.Temporal.GridType`, `PaperLib.Temporal.GridType.Le`: the six canonical `<`-preserving weak orders on `ℚ × ℚ`.

**Main results**

- `PaperLib.Temporal.infRamsey_of_finite`: infinite multicolor pair Ramsey theorem.
- `PaperLib.Temporal.finRamsey_of_finite`: finite multicolor pair Ramsey theorem.
- `PaperLib.Temporal.product_ramsey_lt_preserving_on`: product Ramsey classification with an explicit finite Ramsey threshold parameter.
- `PaperLib.Temporal.product_ramsey_lt_preserving_threshold`: canonical threshold form of the product Ramsey classification for `<`-preserving binary operations on `ℚ × ℚ`.
- `PaperLib.Temporal.product_ramsey_lt_preserving`: product Ramsey classification on a product of two infinite strictly increasing sequences in `ℚ`.

**Sources**: [Bodirsky & Kára 2010](https://doi.org/10.1145/1667053.1667058), *The complexity of temporal constraint satisfaction problems*


### LTL Büchi Semantics, Emerson–Clarke Fixed Points, Finite CTL Model Checking, and Bisimulation

`PaperLib.Logic.Temporal.LTLCTLModelChecking.CTLFixpointBisimulation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Temporal/LTLCTLModelChecking/CTLFixpointBisimulation.lean) · 97 public theorems · 27 definitions · 1,289 lines

This module develops the unified model-checking and fixed-point theory of propositional Linear Temporal Logic (`LTL`) and Computation Tree Logic (`CTL`) over total Kripke transition systems (`CTL.KripkeStructure`), built directly on canonical PaperLib and Mathlib carriers:

- **Part 1 (Kripke Transition Systems, Derived CTL Operators, and Preimage Transformers)**: canonical aliases `KripkeTransitionSystem`, `LTLFormula`, `CTLFormula`, derived temporal modalities `ctlEF`, `ctlAF`, `ctlEG`, `ctlAG`, state satisfaction sets `ctlSatSet`, and existential/universal preimage transformers `ctlPreExists` and `ctlPreAll`.
- **Part 2 (LTL One-Step Unfolding Laws and Vardi–Wolper Büchi Bridge)**: path-level and language-level unfolding identities for `untilOp`, `release`, `always`, and `eventually`, plus the Vardi–Wolper Büchi automaton language bridge and state-space bound.
- **Part 3 (Emerson–Clarke Knaster–Tarski Fixed-Point Characterizations)**: monotone predicate transformers and exact `PaperLib.Order.lfp`/`PaperLib.Order.gfp` (and `OrderHom.lfp`/`gfp`) characterizations of `EU`, `EG`, `AU`, `AG`, `ER`, `AR`, `EF`, and `AF` over arbitrary total Kripke structures.
- **Part 4 (Kleene Stabilization and Verified Finite-State Bottom-Up CTL Model Checking)**: finite-lattice Kleene stabilization in at most `Fintype.card W` iterations, exact Kleene–Tarski agreement, computable bottom-up `Finset W` labeling (`ctlEvalFinset`), computable decidability (`ctlDecideSatisfies`), and `ctl_finiteModelChecking_decidableCorrect`.
- **Part 5 (Bisimulation Invariance of LTL and CTL)**: infinite path lifting along `SetRel.IsBisimulationBetween`, `ltl_bisimulation_invariant`, and `ctl_bisimulation_invariant`.
- **Part 6 (Non-Vacuity, Strict Fixed-Point, Bisimulation, and Branching Separation Witnesses)**: concrete finite Kripke witnesses for strict `lfp < gfp`, cross-frame bisimulation, and branching CTL/LTL separation.

**Public declarations** (extracted from source; the module docstring lists none)

`KripkeTransitionSystem`, `LTLFormula`, `CTLFormula`, `KripkeTransitionSystem.IsPath`, `KripkeTransitionSystem.isPath_iff`, `KripkeTransitionSystem.IsPathFrom`, `KripkeTransitionSystem.isPathFrom_iff`, `KripkeTransitionSystem.exists_pathFrom`, `ltlSatisfies`, `ltlSatisfies_iff`, `ctlSatisfies`, `ctlSatisfies_iff`, `ctlSatSet`, `mem_ctlSatSet_iff`, `ctlSatSet_top`, `ctlSatSet_bot`, `ctlSatSet_atom`, `ctlSatSet_neg`, `ctlSatSet_and`, `ctlSatSet_or`, `ctlEF`, `ctlSatisfies_ef`, `ctlAF`, `ctlSatisfies_af`, `ctlEG`, `ctlSatisfies_eg`, `ctlAG`, `ctlSatisfies_ag`, `ctlPreExists`, `mem_ctlPreExists_iff`, `KripkeTransitionSystem.preExists`, `ctlPreAll`, `mem_ctlPreAll_iff`, `KripkeTransitionSystem.preAll`, `monotone_ctlPreExists`, `monotone_ctlPreAll`, `ctlPreExists_union`, `ctlPreAll_inter`, `ctlPreAll_eq_compl_ctlPreExists_compl`, `ctlPreExists_eq_compl_ctlPreAll_compl` …

**Sources**: [Tarski 1955](https://doi.org/10.2140/pjm.1955.5.285), *A lattice-theoretical fixpoint theorem and its applications*; [Reynolds 2001](https://doi.org/10.2307/2695091), *An axiomatization of full Computation Tree Logic*; [Thomas 1990](https://doi.org/10.1016/b978-0-444-88074-1.50009-3), *Automata on Infinite Objects*; [Gerbrandy 1999](https://openalex.org/W1497616999), *Bisimulations on Planet Kripke*; [Blackburn, de Rijke & Venema 2001](https://doi.org/10.1017/cbo9781107050884), *Modal Logic*


### Linear Normal Forms (`mx`, `ll`) and Polymorphism Profile of `J`

`PaperLib.Logic.Temporal.LinearNormalForms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Temporal/LinearNormalForms.lean) · 21 public theorems · 4 definitions · 1,209 lines

This module completes the syntactic normal form (`SNF`) theory for temporal relations preserved by `opMx` and `opLl`, and proves the polymorphism preservation and non-preservation properties of the benchmark ternary relation $J$:

1. **Minimum-indicator $\mathbb{F}_2$-linear algebra for `opMx`**: `minVal`, `minIndicator` ($\chi$), and `chiZero` ($\chi_0$), proving that $\chi_0(\pi_I(R))$ is a `ZMod 2`-submodule for every nonempty coordinate subset $I$ and that $R$ is temporal and preserved by `opMx` if and only if it is cut out by homogeneous `ZMod 2`-linear subspaces on nonempty coordinate subsets.
2. **Syntactic normal form for `opLl`**: `LlClause.isPolymorphism_opLl` and `isPolymorphism_opLl_iff_llClauses`.
3. **Polymorphism profile of `relJ`**: `relJ` is preserved by `opMin`, `opMi`, `opMx`, and `opPp`, and is not preserved by `opLex`, `opLl`, or `dualOp opLl`.

**Main definitions**

- `PaperLib.Temporal.minVal`, `PaperLib.Temporal.minIndicator`, `PaperLib.Temporal.chiZero`, `PaperLib.Temporal.coordProj`: minimum value, $\mathbb{F}_2$-valued minimum-coordinate indicator $\chi(t)$, $\chi_0(R) = \{0\} \cup \chi(R)$, and coordinate projection $\pi_I(R)$.

**Main results**

- `PaperLib.Temporal.isPolymorphism_opMx_iff_chiZero_subspace`: `SNF` characterization for `opMx`.
- `PaperLib.Temporal.isPolymorphism_opLl_iff_llClauses`: `SNF` characterization for `opLl`.
- `PaperLib.Temporal.isPolymorphism_opMin_relJ`, `PaperLib.Temporal.isPolymorphism_opMi_relJ`, `PaperLib.Temporal.isPolymorphism_opMx_relJ`, `PaperLib.Temporal.isPolymorphism_opPp_relJ`, `PaperLib.Temporal.not_isPolymorphism_opLex_relJ`, `PaperLib.Temporal.not_isPolymorphism_opLl_relJ`: polymorphism profile of `relJ`.

**Sources**: [Bodirsky 2012](https://doi.org/10.48550/arxiv.1201.0856), *Complexity Classification in Infinite-Domain Constraint Satisfaction*


### Runtime Verification Monitors, Pnueli–Zaks Monitorability, and Partial Monitors

`PaperLib.Logic.Temporal.Monitorability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Temporal/Monitorability.lean) · 55 public theorems · 22 definitions · 726 lines

This module develops the general theory of three-valued runtime verification monitors, Pnueli–Zaks monitorability classes (existential, universal, safety, co-safety, and non-monitorable properties), four-valued partial monitors with explicit give-up verdicts, and the Bauer–Leucker–Schallhart finite-state Moore-machine synthesis pipeline together with reachability-based partial-monitor synthesis.

**Main declarations**

- `MonitorVerdict3`, `MonitorVerdict4`.
- `LTL.IsGoodPrefix`, `LTL.IsBadPrefix`, `LTL.IsDecisivePrefix`, `LTL.IsMonitorableAt`, `LTL.IsUglyPrefix`.
- `LTL.standardMonitor`, `LTL.partialMonitor`.
- `LTL.IsExistentiallyPZMonitorable`, `LTL.IsUniversallyPZMonitorable`, `LTL.IsSafetyProperty`, `LTL.IsCoSafetyProperty`, `LTL.IsNonMonitorable`.
- `LTL.mooreMonitorOfNBAs`, `LTL.toPartialMooreMonitor`, `LTL.toPartialMooreMonitorComputable`, `LTL.toPartialMooreMonitorComputable_eq`, `LTL.Formula.mooreMonitor`, `LTL.Formula.partialMooreMonitor`, `LTL.toPartialMooreMonitor_output_eval_eq_partialMonitor`, `LTL.Formula.partialMooreMonitor_output_eval`.

**Sources**: [Aceto, Achilleos, Francalanza et al. 2019](https://doi.org/10.1145/3290365), *Adventures in monitorability: from branching to linear time and back again*; [Bauer 2010](https://arxiv.org/abs/1006.3638), *Monitorability of $\omega$-regular languages*; [Thomas 1990](https://doi.org/10.1016/b978-0-444-88074-1.50009-3), *Automata on Infinite Objects*


### Clone Characterization and Dichotomy for `opMx`-Preserved Temporal Structures

`PaperLib.Logic.Temporal.MxDichotomy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Temporal/MxDichotomy.lean) · 2 public theorems · 1 definitions · 1,263 lines

This module proves unconditionally under standard Lean axioms the two Rydval (2021) clone and definability theorems for the binary temporal operation `opMx` (Rydval 2021, Lemma 4.1 and Theorem 5.2):

1. **Clone characterization of `opMx`** (`mem_localClosure_opMx_iff_isPolymorphism_relX`): an operation $f : \mathbb{Q}^m \to \mathbb{Q}$ lies in the locally closed clone generated by `opMx` and $\mathrm{Aut}(\mathbb{Q}; <)$ if and only if $f$ preserves the ternary minimum-pair relation $X = \{(x, y, z) \mid x = y < z \lor x = z < y \lor y = z < x\}$.
2. **Dichotomy for `opMx`-preserved temporal structures** (`mx_preserved_temporal_dichotomy`): every temporal structure $(L, \mathbb{Q})$ preserved by `opMx` either primitively positively defines $X$, admits a constant endomorphism, or is preserved by `opMin`.

**Main results**

- `PaperLib.Temporal.mem_localClosure_opMx_iff_isPolymorphism_relX`: Rydval Lemma 4.1.
- `PaperLib.Temporal.mx_preserved_temporal_dichotomy`: Rydval Theorem 5.2.

**Sources**: [Dougherty, Gildea & Korban 2021](https://doi.org/10.1142/s0218196721500223), *Extending an established isomorphism between group rings and a subring of the n × n matrices*


### Syntactic Normal Forms for Temporal Relations Preserved by `pp`, `min`, and `mi`

`PaperLib.Logic.Temporal.NormalForms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Temporal/NormalForms.lean) · 21 public theorems · 11 definitions · 1,450 lines

This module establishes the order-invariance characterization of temporal relations over $(\mathbb{Q}; <)$ and the syntactic normal forms (`SNF`) for temporal relations preserved by the canonical binary operations $\mathrm{pp}$, $\min$, and $\mathrm{mi}$, together with reduced (tightened) conjunctive normal form witnesses for $\min$ and $\mathrm{mi}$:

1. **Order-invariance characterization of temporal relations**: a relation `R : Set (Fin n → ℚ)` is temporal (`IsTemporalRelation R`) if and only if membership in `R` depends only on the weak order profile `(a i ≤ a j)`.
2. **Clause syntaxes (`PpClause`, `MinClause`, `MiClause`, `LlClause`)**: normal-form clause syntax types over `Fin n` and their temporal definability.
3. **Syntactic normal forms for `opPp`, `opMin`, and `opMi`**: complete `↔` characterizations of temporal relations of positive arity preserved by `opPp`, `opMin`, and `opMi`, plus tightened CNF witnesses `exists_tightened_minClauses` and `exists_tightened_miClauses` in which no literal can be removed or strengthened from $\ge$ to $>$.

**Main definitions**

- `PaperLib.Temporal.SameOrderProfile`: weak-order profile equivalence on `Fin n → ℚ`.
- `PaperLib.Temporal.PpClause`, `PaperLib.Temporal.MinClause`, `PaperLib.Temporal.MiClause`, `PaperLib.Temporal.LlClause`: normal-form clause syntaxes over `Fin n`.

**Main results**

- `PaperLib.Temporal.isTemporalRelation_iff_orderInvariant`: `R : Set (Fin n → ℚ)` is temporal iff it is invariant under `SameOrderProfile`.
- `PaperLib.Temporal.isPolymorphism_opPp_iff_ppClauses`: `SNF` characterization for `opPp`.
- `PaperLib.Temporal.isPolymorphism_opMin_iff_minClauses`, `PaperLib.Temporal.exists_tightened_minClauses`: `SNF` and tightened CNF for `opMin`.
- `PaperLib.Temporal.isPolymorphism_opMi_iff_miClauses`: `SNF` characterization for `opMi`.

**Sources**: [Bodirsky 2012](https://doi.org/10.48550/arxiv.1201.0856), *Complexity Classification in Infinite-Domain Constraint Satisfaction*


### Temporal Structures, Named Relations, and Canonical Polymorphisms over $(\mathbb{Q}; <)$

`PaperLib.Logic.Temporal.Operations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Temporal/Operations.lean) · 88 public theorems · 50 definitions · 1,498 lines

This module defines temporal relations and temporal structures over $(\mathbb{Q}; <)$, the standard benchmark temporal relations ($\mathrm{Betw}$, $\mathrm{Cycl}$, $\mathrm{Sep}$, $X$, $T_3$, $J$, $R^{\min}_{\le}$, $S^{\mathrm{mi}}$), order-reversal duality (`dualRel`, `dualOp`), a general countable total-preorder realization lemma into $(\mathbb{Q}; \le)$ with prescribed values on finitely many points, and the canonical binary temporal polymorphisms ($\min$, $\mathrm{mi}$, $\mathrm{mx}$, $\mathrm{ll}$, $\mathrm{lex}$, $\mathrm{pp}$) together with their local-closure inclusions modulo $\mathrm{Aut}(\mathbb{Q}; <)$:

1. **Temporal relations and structures (`IsTemporalRelation`, `IsTemporalStructure`)**: relations first-order definable without parameters in $(\mathbb{Q}; \le)$ (equivalently $(\mathbb{Q}; <)$), transfer of oligomorphicity, $\omega$-categoricity, and `HasNoAlgebraicity` to all temporal structures, and first-order expansions of $(\mathbb{Q}; <)$ (`IsFOExpansionOfRatLt`).
2. **Duality and named temporal relations**: `dualRel`, `dualOp`, preservation equivalence `isPolymorphism_dualOp_dualRel_iff`, and temporal definability of `relLt`, `relLe`, `relNe`, `relBetw`, `relCycl`, `relSep`, `relX`, `relT3`, `relJ`, `relRMinLe`, and `relSMi`.
3. **Countable weak-linear-order realizer and canonical operations**: `exists_rat_realizer`, `opMin`, `opMi`, `opMx`, `opLl`, `opLex`, and `opPp`, proving their exact weak-linear-order laws, prescribed normalization values, preservation of `<`, injectivity of `opLl` and `opLex`, and the local-closure inclusions $\mathrm{pp} \in \overline{\langle \{m\} \cup \mathrm{Aut}(\mathbb{Q}; <)\rangle}$ for $m \in \{\min, \mathrm{mi}, \mathrm{mx}\}$ and $\mathrm{lex} \in \overline{\langle \{l\} \cup \mathrm{Aut}(\mathbb{Q}; <)\rangle}$ for $l \in \{\mathrm{ll}, \mathrm{dual\text{-}ll}\}$.

**Main definitions**

- `PaperLib.Temporal.IsTemporalRelation`, `PaperLib.Temporal.IsTemporalStructure`, `PaperLib.Temporal.HasStrictOrderSymbol`, `PaperLib.Temporal.IsFOExpansionOfRatLt`.
- `PaperLib.Temporal.dualRel`, `PaperLib.Temporal.dualOp`.
- `PaperLib.Temporal.relLt`, `PaperLib.Temporal.relLe`, `PaperLib.Temporal.relNe`, `PaperLib.Temporal.relBetw`, `PaperLib.Temporal.relCycl`, `PaperLib.Temporal.relSep`, `PaperLib.Temporal.relX`, `PaperLib.Temporal.relT3`, `PaperLib.Temporal.relJ`, `PaperLib.Temporal.relRMinLe`, `PaperLib.Temporal.relSMi`.
- `PaperLib.Temporal.opMin`, `PaperLib.Temporal.opMi`, `PaperLib.Temporal.opMx`, `PaperLib.Temporal.opLl`, `PaperLib.Temporal.opLex`, `PaperLib.Temporal.opPp`.

**Main results**

- `PaperLib.Temporal.IsTemporalStructure.isOmegaCategorical`, `PaperLib.Temporal.IsTemporalStructure.hasNoAlgebraicity`: every countable-signature temporal structure is $\omega$-categorical and has no algebraicity.
- `PaperLib.Temporal.isPolymorphism_dualOp_dualRel_iff`: `f` preserves `R` iff `dualOp f` preserves `dualRel R`.
- `PaperLib.Temporal.exists_rat_realizer`: every countable total preorder with finitely many strictly ordered anchor points admits an order-characterizing map into `ℚ` attaining prescribed strictly increasing rational values on those anchors.
- `PaperLib.Temporal.opPp_mem_localClosure_opMin`, `PaperLib.Temporal.opPp_mem_localClosure_opMi`, `PaperLib.Temporal.opPp_mem_localClosure_opMx`, `PaperLib.Temporal.opLex_mem_localClosure_opLl`, `PaperLib.Temporal.opLex_mem_localClosure_dualOp_opLl`: local-closure inclusions over $\mathrm{Aut}(\mathbb{Q}; <)$.

**Sources**: [Bodirsky 2012](https://doi.org/10.48550/arxiv.1201.0856), *Complexity Classification in Infinite-Domain Constraint Satisfaction*


### Dichotomy for `pp`-Preserved Expansions of $(\mathbb{Q}; <)$

`PaperLib.Logic.Temporal.PpDichotomy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Temporal/PpDichotomy.lean) · 3 public theorems · 3 definitions · 1,331 lines

This module proves unconditionally under standard Lean axioms the Bodirsky–Kára classification of binary polymorphisms violating $\le$ and first-order expansions of $(\mathbb{Q}; <)$ preserved by `opPp` (Bodirsky and Kára 2009, Lemmas 10, 35, 36 and Propositions 27, 29):

1. **Binary witness against $\le$** (`exists_binary_polymorphism_not_relLe`): if a temporal structure admits a polymorphism of any finite arity violating $\le$, it admits a binary polymorphism violating $\le$.
2. **`opPp`-gluing and `mi`/`mx` extraction** (`pp_binary_not_relLe_implies_mi_or_mx`): every first-order expansion of $(\mathbb{Q}; <)$ preserved by `opPp` and by a binary polymorphism violating $\le$ is preserved by `opMi` or `opMx`.
3. **`opPp`-dichotomy** (`pp_preserved_temporal_dichotomy`): every first-order expansion of $(\mathbb{Q}; <)$ preserved by `opPp` either primitively positively defines $T_3$ (`relT3`), or is preserved by `opMi`, `opMx`, or `opMin`.

**Main results**

- `PaperLib.Temporal.exists_binary_polymorphism_not_relLe`: Bodirsky–Kára Lemma 10.
- `PaperLib.Temporal.pp_binary_not_relLe_implies_mi_or_mx`: Bodirsky–Kára Lemma 35 and Propositions 27 and 29.
- `PaperLib.Temporal.pp_preserved_temporal_dichotomy`: Bodirsky–Kára Lemma 36.

**Sources**: [Bodirsky & Kára 2010](https://doi.org/10.1145/1667053.1667058), *The complexity of temporal constraint satisfaction problems*


### Quantitative Robustness Semantics and Dynamic-Programming Scans for Signal Temporal Logic

`PaperLib.Logic.Temporal.Robustness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Temporal/Robustness.lean) · 69 public theorems · 5 definitions · 936 lines

This module develops Donzé–Maler quantitative robustness semantics for bounded-horizon Signal Temporal Logic (`STLFormula`) together with linear-time dynamic-programming scan operators on finite discrete horizons `Fin (N + 1)`, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- Quantitative robustness `STLFormula.robustness` over locally finite bounded linearly ordered time domains `T` and linearly ordered abelian groups `R`, complete `@[simp, grind =]` evaluation APIs, quantitative derived-connective identities (`imp`, `iff`, `xor`, `«until»`, `untilFull`), the sign-product bi-implication formula over strict ordered commutative rings, and quantitative Boolean and temporal De Morgan dualities.
- Universal Donzé–Maler soundness (`STLFormula.satisfies_of_robustness_pos`, `STLFormula.not_satisfies_of_robustness_neg`), exactness on the positive fragment and on nonzero-margin signals, zero-margin boundary sharpness, and $1$-Lipschitz stability (`STLFormula.abs_robustness_sub_le`).
- Forward and backward dynamic-programming scans (`TemporalScan.prefixScan`, `TemporalScan.suffixScan`, `TemporalScan.windowedForwardScan`, `TemporalScan.windowedBackwardScan`) on `Fin (N + 1)`, recurrence uniqueness characterizations, extremal exactness, causal prefix collapse (`TemporalScan.prefixScan_max_prefixScan_min_eq_zero`), and forward-of-backward persistence exactness (`TemporalScan.prefixScan_max_suffixScan_min_last_eq_robustness`).

**Main definitions**

- `STLFormula.robustness`: quantitative Donzé–Maler robustness degree `ρ(μ, φ, t) ∈ R`.
- `TemporalScan.prefixScan`, `TemporalScan.suffixScan`: causal forward prefix scan and anticausal backward suffix scan on `Fin (N + 1)`.
- `TemporalScan.windowedForwardScan`, `TemporalScan.windowedBackwardScan`: windowed forward and backward dynamic-programming scans across an interval window `I : IntervalWindow (Fin (N + 1))`.

**Main results**

- `STLFormula.robustness_imp`, `STLFormula.robustness_iff`, `STLFormula.robustness_xor`, `STLFormula.robustness_until`, `STLFormula.robustness_untilFull`, `STLFormula.robustness_xor_eq_neg_robustness_iff`, `STLFormula.robustness_mapAtom`, `STLFormula.robustness_iff_eq_ite_mul_nonneg`: quantitative derived-connective, pullback, and sign-product identities.
- `STLFormula.robustness_neg_neg`, `STLFormula.robustness_neg_conj`, `STLFormula.robustness_neg_disj`, `STLFormula.robustness_neg_eventually`, `STLFormula.robustness_neg_always`, `STLFormula.robustness_neg_alwaysBefore`, `STLFormula.robustness_neg_alwaysAfter`, `STLFormula.robustness_neg_eventuallyBefore`, `STLFormula.robustness_neg_eventuallyAfter`: quantitative Boolean and temporal De Morgan dualities.
- `STLFormula.satisfies_of_robustness_pos`, `STLFormula.not_satisfies_of_robustness_neg`, `STLFormula.robustness_pos_iff_satisfies_of_isPositive`, `STLFormula.robustness_nonneg_iff_satisfiesNonneg_of_isPositive`, `STLFormula.robustness_ne_zero_of_ne_zero`, `STLFormula.robustness_pos_iff_satisfies_of_ne_zero`, `STLFormula.satisfies_neg_atom_of_eq_zero`, `STLFormula.satisfies_neg_atom_zero_margin`, `STLFormula.abs_robustness_sub_le`: Donzé–Maler soundness, positive and nonzero-margin exactness, zero-margin boundary sharpness, and $1$-Lipschitz uniform stability.
- `TemporalScan.eq_prefixScan_iff`, `TemporalScan.eq_suffixScan_iff`, `TemporalScan.eq_windowedForwardScan_iff`, `TemporalScan.eq_windowedBackwardScan_iff`: recurrence uniqueness characterizations for dynamic-programming scans.
- `TemporalScan.prefixScan_min_eq_inf'`, `TemporalScan.prefixScan_max_eq_sup'`, `TemporalScan.suffixScan_min_eq_inf'`, `TemporalScan.suffixScan_max_eq_sup'`, `TemporalScan.windowedForwardScan_min_last_eq_inf'`, `TemporalScan.windowedForwardScan_max_last_eq_sup'`, `TemporalScan.windowedBackwardScan_min_zero_eq_inf'`, `TemporalScan.windowedBackwardScan_max_zero_eq_sup'`, `TemporalScan.prefixScan_max_prefixScan_min_eq_zero`, `TemporalScan.prefixScan_max_suffixScan_min_last_eq_robustness`: extremal exactness, antitone prefix collapse, and forward-of-backward persistence exactness.

**Sources**: [Gilpin, Kurtz & Lin 2020](https://doi.org/10.1109/lcsys.2020.3001875), *A Smooth Robustness Measure of Signal Temporal Logic for Symbolic Control*; [Mehdipour, Vasile & Belta 2019](https://doi.org/10.23919/acc.2019.8814487), *Arithmetic-Geometric Mean Robustness for Control from Signal Temporal Logic Specifications*; [Aksaray, Jones, Kong et al. 2016](https://doi.org/10.1109/cdc.2016.7799279), *Q-Learning for robust satisfaction of signal temporal logic specifications*


### Discrete-Time Signal Temporal Logic and Space Robustness

`PaperLib.Logic.Temporal.SignalTemporalLogic.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Temporal/SignalTemporalLogic/Basic.lean) · 75 public theorems · 17 definitions · 1,103 lines

This module formalizes the syntax, Boolean semantics, finite-horizon locality, propositional reduction, and exact space robustness (D-SR) of discrete-time Signal Temporal Logic (STL) over arbitrary state spaces `E` and predicate index types `ι`.

**Main declarations**

- `PaperLib.SignalTemporalLogic.TimeInterval`: nonempty bounded discrete-time interval `[start, stop]` with `length`, `timeAt`, and `prefixInterval`.
- `PaperLib.SignalTemporalLogic.Formula`: recursive STL syntax with predicates, Boolean connectives (`neg`, `and`, `or`, `imp`), and bounded temporal operators (`eventually`, `always`, `until`), together with `Formula.horizon` and `Formula.IsPositive`.
- `PaperLib.SignalTemporalLogic.Satisfies`: Boolean satisfaction semantics `(x, k) ⊨ φ`.
- `PaperLib.SignalTemporalLogic.spaceRobustness`: exact discrete-time space robustness `ρ^φ(x, k)` defined via `min`/`max` and finite `Finset.inf'`/`Finset.sup'`.
- `PaperLib.SignalTemporalLogic.spaceRobustness_until_eq_sup'_min_always`: explicit expression of the `until` robustness in terms of prefix `always` robustness.
- `PaperLib.SignalTemporalLogic.satisfies_congr_on_horizon`, `PaperLib.SignalTemporalLogic.spaceRobustness_congr_on_horizon`: finite-horizon locality.
- `PaperLib.SignalTemporalLogic.satisfies_or_iff_neg_and_neg`, `PaperLib.SignalTemporalLogic.satisfies_imp_iff_neg_or`, `PaperLib.SignalTemporalLogic.satisfies_always_iff_neg_eventually_neg`, `PaperLib.SignalTemporalLogic.spaceRobustness_or_eq_neg_and_neg`, `PaperLib.SignalTemporalLogic.spaceRobustness_imp_eq_or_neg`, `PaperLib.SignalTemporalLogic.spaceRobustness_always_eq_neg_eventually_neg`: derived operator equivalences.
- `PaperLib.SignalTemporalLogic.GroundFormula`, `PaperLib.SignalTemporalLogic.GroundFormula.Satisfies`, `PaperLib.SignalTemporalLogic.exists_groundFormula_equiv`: reduction of every bounded discrete-time STL formula at a fixed time `k` to a time-indexed propositional formula built from predicates, negation, and conjunction.
- `PaperLib.SignalTemporalLogic.satisfies_of_spaceRobustness_pos`, `PaperLib.SignalTemporalLogic.not_satisfies_of_spaceRobustness_neg`, `PaperLib.SignalTemporalLogic.spaceRobustness_nonneg_of_satisfies`, `PaperLib.SignalTemporalLogic.satisfies_iff_spaceRobustness_nonneg_of_ne_zero`, `PaperLib.SignalTemporalLogic.satisfies_iff_spaceRobustness_nonneg_of_isPositive`: soundness and completeness of exact space robustness.
- `PaperLib.SignalTemporalLogic.exists_neg_spaceRobustness_zero_not_satisfies`: boundary sharpness witness showing that zero space robustness on a negated smooth predicate does not imply Boolean satisfaction.

**Sources**: [Mehdipour, Vasile & Belta 2019](https://doi.org/10.23919/acc.2019.8814487), *Arithmetic-Geometric Mean Robustness for Control from Signal Temporal Logic Specifications*; [Gilpin, Kurtz & Lin 2020](https://doi.org/10.1109/lcsys.2020.3001875), *A Smooth Robustness Measure of Signal Temporal Logic for Symbolic Control*; [Aksaray, Jones, Kong et al. 2016](https://doi.org/10.1109/cdc.2016.7799279), *Q-Learning for robust satisfaction of signal temporal logic specifications*; [Ouaknine & Worrell 2007](https://doi.org/10.2168/lmcs-3(1:8)2007), *On the decidability and complexity of Metric Temporal Logic over finite words*


### Linear Temporal Logic: Syntax, Trace Operations, and Infinite-Trace Semantics

`PaperLib.Logic.Temporal.Syntax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Temporal/Syntax.lean) · 95 public theorems · 17 definitions · 756 lines

This module develops propositional Linear Temporal Logic (LTL) over an arbitrary type of atomic propositions `AP` and infinite traces `ℕ → α` evaluated via an arbitrary state-to-proposition valuation `val : α → AP → Prop`.

**Main declarations**

- `LTL.concat`, `LTL.suffix`, `LTL.take`: finite-prefix/infinite-suffix concatenation, suffix shifting, and finite prefix extraction for infinite traces `ℕ → α`, with a complete `@[simp]` algebra (`concat_nil`, `concat_append`, `suffix_zero`, `suffix_add`, `suffix_concat_length`, `concat_take_suffix`, `take_concat_length`).
- `LTL.Formula`: inductive syntax of propositional LTL (`top`, `bot`, `atom`, `and`, `or`, `neg`, `next`, `untilOp`) together with derived operators `imp`, `release`, `always`, `eventually`, structural size `size`, and finite subformula sets `subformulas`.
- `LTL.Formula.Satisfies`, `LTL.Formula.SatisfiesEvent`, `LTL.Formula.language`, `LTL.Formula.eventLanguage`: infinite-trace satisfaction semantics, single-event specialization, and trace languages, together with equivalence characterizations for all derived operators (`satisfies_imp`, `satisfies_release`, `satisfies_always`, `satisfies_eventually`, `satisfies_always_eventually`, `satisfies_eventually_always`) and one-step temporal expansion laws (`satisfies_untilOp_iff_or_next`, `satisfies_always_iff_and_next`, `satisfies_eventually_iff_or_next`).

**Sources**: [Burgess & Gurevich 1985](https://doi.org/10.1305/ndjfl/1093870820), *The decision problem for linear temporal logic.*; [Thomas 1990](https://doi.org/10.1016/b978-0-444-88074-1.50009-3), *Automata on Infinite Objects*; [Henriksen & Thiagarajan 1999](https://doi.org/10.1016/s0168-0072(98)00039-6), *Dynamic linear time temporal logic*; [Clarkson, Finkbeiner, Koleini et al. 2014](https://doi.org/10.1007/978-3-642-54792-8_15), *Temporal Logics for Hyperproperties*


