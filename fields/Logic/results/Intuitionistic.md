# Intuitionistic

Area `PaperLib.Logic.Intuitionistic` of DeepMind's PaperLib: 34 modules, 3,212 public theorems, 578 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BaseExtension` | 57 | Base-Extension Semantics for Intuitionistic Propositional Logic |
| `BiIntuitionistic/CutCompleteness` | 12 | Syntactic Cut Admissibility and Completeness Equivalence for Bi-Intuitionistic Logic |
| `BiIntuitionistic/Invertibility` | 10 | Height-Preserving Invertibility and Contraction for Bi-Intuitionistic Labelled Sequents |
| `BiIntuitionistic/PropositionalSyntax` | 126 | Bi-Intuitionistic Propositional Syntax, Labelled Sequents, and Kripke Soundness |
| `BiIntuitionistic/Semantics` | 89 | Increasing- and Constant-Domain Kripke Semantics for First-Order Bi-Intuitionistic Logic |
| `BiIntuitionistic/Sequent` | 48 | Labelled Nested Sequent Calculus and Path Splitting for Bi-Intuitionistic Logic |
| `BiIntuitionistic/Syntax` | 233 | First-Order Bi-Intuitionistic Syntax, Simultaneous Substitution, and Variables |
| `BoundedBisimulation` | 113 | Finite Rooted Kripke Posets and Ghilardi Bounded Bisimulations |
| `Disjunction` | 42 | Aczel Cone Gluing, Harrop Formulas, and the Disjunction Property |
| `DnaLogic` | 231 | $\mathsf{DNA}$-Logics, $\mathsf{DNA}$-Varieties, Subdirect Generation, and Jankov Formulae |
| `FiltrationHarrop` | 84 | Intuitionistic Filtration, Finite Model Property, Harrop Disjunction Property, and KC |
| `G4ip` | 59 | Dyckhoff's Contraction-Free Sequent Calculus `G4ip` |
| `Glivenko` | 64 | Double-Negation Regularization, Glivenko's Theorem, and Negative Translations |
| `HereThere` | 42 | The Logic of Here-and-There ($\mathbf{HT}$), Three-Valued Semantics, and Hosoi–Jankov Maximality |
| `Hypersequent` | 103 | Propositional Hypersequent Calculi (`HLK`, `HLJ`, `HLJ'`, and Communication `(com)`) |
| `InteriorAlgebra` | 79 | Interior ($\mathbf{S4}$) Modal Algebras and McKinsey–Tarski Open Elements |
| `Intermediate` | 178 | Intermediate Logics, Heyting Varieties, Birkhoff–Lindenbaum Duality, and Medvedev Frames |
| `Kripke` | 110 | Persistent Kripke Semantics, Finite Model Property, and Frame Correspondence |
| `LaxLogic` | 67 | Judgmental Propositional Lax Logic and Heyting Nucleus Semantics |
| `Lindenbaum` | 183 | Intuitionistic Propositional Syntax, Deductive Calculus, and Lindenbaum–Tarski Completeness |
| `Modal/Basic` | 295 | Intuitionistic Modal Syntax, Positivity, Substitution, and Binary Length Bounds |
| `Modal/DiamondFree` | 32 | Diamond-Free Fragments and Conservativity over $\mathsf{CK}_{\Box}$ |
| `Modal/Kripke` | 113 | Birelational Fischer Servi and MIPC Kripke Semantics |
| `Modal/Semantics` | 108 | Birelational Kripke Semantics and Soundness for Constructive Modal Logic |
| `Modal/Syntax` | 204 | Intuitionistic Modal Calculi, Diamond Erasure, and Prime Theories |
| `ModalEmbedding` | 58 | The Gödel–McKinsey–Tarski Modal Embedding of Intuitionistic Logic into $\mathbf{S4}$ |
| `Predicate/Completeness` | 25 | Strong and Global Kripke Completeness of First-Order Intuitionistic Predicate Logic (`∀INT`) |
| `Predicate/Completeness/Conservativity` | 19 | Bound-Variable Permutation, Abstraction Generalization, and Variable Conservativity for `∀INT` |
| `Predicate/Hilbert` | 82 | Intuitionistic First-Order Hilbert Calculus |
| `Predicate/Kripke` | 65 | Intuitionistic First-Order Kripke Semantics |
| `Predicate/ModalEmbedding` | 44 | Gödel–McKinsey–Tarski Modal Embedding of First-Order Intuitionistic Logic into $\mathbf{QS4}$ |
| `Predicate/Syntax` | 186 | Intuitionistic First-Order Syntax |
| `TreeUnravel` | 28 | Tree Unraveling of Kripke Frames and Finite Forest-Poset Completeness |
| `UniformInterpolation` | 23 | Uniform Post-Interpolation for Intuitionistic and Classical Propositional Logic (Pitts's Theorem) |

### Base-Extension Semantics for Intuitionistic Propositional Logic

`PaperLib.Logic.Intuitionistic.BaseExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Intuitionistic/BaseExtension.lean) · 57 public theorems · 19 definitions · 1,037 lines

Sandqvist's inferentialist Base-Extension Semantics (B-eS) for Intuitionistic Propositional Logic (IPL) over an arbitrary universe-polymorphic propositional variable carrier `α : Type u`:

1. **Atomic Rules, Bases, and Atomic Derivability (`IntFormula.AtomicRule`, `IntFormula.AtomicBase`, `IntFormula.BaseDerives`)**: natural-deduction atomic rules `⟨concl, premises⟩` pairing a conclusion atom `p : α` with discharged premise pairs `(P_i, p_i) : Set α × α`, zero-premise axioms `IntFormula.AtomicRule.axiom`, general rules `IntFormula.AtomicRule.rule`, atomic bases `IntFormula.AtomicBase α := Set (AtomicRule α)`, inductive base derivability `IntFormula.BaseDerives B P p` (`P ⊢_B p`), monotonicity in assumptions and bases, atomic cut (`IntFormula.BaseDerives.cut`), and the axiom-adjunction equivalence `IntFormula.BaseDerives.union_axiom_iff`.
2. **Support and Base-Extension Entailment (`IntFormula.BaseSupports`, `IntFormula.BaseSupportsCtx`, `IntFormula.BaseEntailsIn`, `IntFormula.BaseEntails`)**: inductive support clauses on `IntFormula α` with atomic derivability on variables, universal atomic derivability on `⊥`, conjunction, higher-order atomic elimination on `∨`, and extension-quantified implication; monotonicity along base extensions (`IntFormula.BaseSupports.mono_base`); and general elimination rules for arbitrary conclusion formulas (`IntFormula.BaseSupports.elim_bot`, `IntFormula.BaseSupports.elim_or`).
3. **Sandqvist's Soundness and Completeness Theorems (`IntProvable.baseEntails`, `IntFormula.BaseEntails.intProvable`, `IntFormula.intProvable_iff_baseEntails`)**: soundness of `IntProvable` with respect to `IntFormula.BaseEntails`, completeness over finite contexts `Γ : Finset (IntFormula α)` when `[Infinite α]` via Sandqvist's canonical simulating base, and a `Fin 1` separation counterexample (`IntFormula.not_intProvable_empty_jankov_fin1` vs `IntFormula.baseEntails_empty_jankov_fin1`) demonstrating sharpness of `[Infinite α]`.

**Main declarations**

- `IntFormula.AtomicRule`, `IntFormula.AtomicRule.axiom`, `IntFormula.AtomicRule.rule`, `IntFormula.AtomicBase`, `IntFormula.BaseDerives`, `IntFormula.BaseDerives.mono_left`, `IntFormula.BaseDerives.mono_base`, `IntFormula.BaseDerives.cut`, `IntFormula.BaseDerives.union_axiom_iff`.
- `IntFormula.BaseSupports`, `IntFormula.BaseSupports.mono_base`, `IntFormula.BaseSupports.elim_bot`, `IntFormula.BaseSupports.elim_or`, `IntFormula.BaseSupports.intro_or_left`, `IntFormula.BaseSupports.intro_or_right`, `IntFormula.BaseSupportsCtx`, `IntFormula.BaseEntailsIn`, `IntFormula.BaseEntails`.
- `IntProvable.baseEntails`, `IntFormula.BaseEntails.intProvable`, `IntFormula.intProvable_iff_baseEntails`.
- `IntFormula.not_intProvable_empty_jankov_fin1`, `IntFormula.baseEntails_empty_jankov_fin1`.

**Literature-linked results**

- *theorem, exact match* — Defines natural-deduction atomic rules with discharged atomic hypotheses, atomic base derivability, and Sandqvist's inductive support and base-extension entailment relations for IPL. (7 declarations; Sandqvist 2023; Gheorghiu & Pym 2025; Schroeder‐Heister 1984)
- *theorem, exact match* — Proves atomic cut admissibility, base-extension persistence, generalized falsum and disjunction elimination, and Sandqvist's soundness and completeness theorem equating IPL provability with base-extension entailment. (10 declarations; Sandqvist 2023; Gheorghiu & Pym 2025; Schroeder‐Heister 1984)

**Sources**: [Sandqvist 2023](https://doi.org/10.18778/0138-0680.2023.16), *Definite Formulae, Negation-as-Failure, and the Base-Extension Semantics of Intuitionistic Propositional Logic*; [Gheorghiu & Pym 2025](https://doi.org/10.1007/s11225-024-10163-9), *From Proof-Theoretic Validity to Base-Extension Semantics for Intuitionistic Propositional Logic*; [Schroeder‐Heister 1984](https://doi.org/10.2307/2274279), *A natural extension of natural deduction*; [van Dalen 1980](https://doi.org/10.1007/978-1-4471-4558-5), *Logic and Structure*


### Syntactic Cut Admissibility and Completeness Equivalence for Bi-Intuitionistic Logic

`PaperLib.Logic.Intuitionistic.BiIntuitionistic.CutCompleteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Intuitionistic/BiIntuitionistic/CutCompleteness.lean) · 12 public theorems · 2 definitions · 1,098 lines

Syntactic cut elimination, Kripke soundness, Rauszer prime-theory completeness, and equivalence between Rauszer's Hilbert calculus `BiIntProvable` and the cut-free labelled nested sequent calculus `BiIntProves` ($\mathbf{LNS}_{\mathrm{BiInt}}$) over arbitrary universe-polymorphic propositional variable carriers `V : Type u` and infinite world-label carriers `L : Type w`:

1. **Atomic Persistence, Syntactic Cut Admissibility, and Full Persistence (`BiIntProvesAt.cut`, `BiIntProves.cut`, `BiIntProves.monLeft`, `BiIntProves.monRight`)**: height-preserving atomic persistence and constant erasure, followed by syntactic cut admissibility proved by strong induction on cut-formula complexity and structural induction on derivations, yielding full left and right formula persistence along `BiIntRelReach`.
2. **Labelled Sequent Kripke Soundness (`BiIntProves.sound`)**: soundness of cut-free labelled sequent derivations with respect to `BiIntSequentValid` on all preorder Kripke frames.
3. **Hilbert Translation, Prime-Theory Completeness, and Calculus Equivalence (`BiIntProvable.toBiIntProves`, `BiIntProvable.of_valid`, `biIntProvable_iff_valid`, `BiIntProves.toBiIntProvable`, `biIntProves_singleton_iff_biIntProvable`)**: simulation of Rauszer's Hilbert calculus inside `BiIntProves` via syntactic cut, Birkhoff-Lindenbaum prime extension and canonical prime-theory Kripke completeness under standard Lean axioms, and full equivalence of Hilbert provability, Kripke validity, and singleton labelled sequent derivability.

**Main declarations**

- `PaperLib.BiIntLogic.BiIntProvesAt.cut`, `PaperLib.BiIntLogic.BiIntProves.cut`: syntactic cut admissibility for labelled sequent derivations.
- `PaperLib.BiIntLogic.BiIntProves.monLeft`, `PaperLib.BiIntLogic.BiIntProves.monRight`: left and right formula persistence along reflexive-transitive reachability `BiIntRelReach`.
- `PaperLib.BiIntLogic.BiIntProves.sound`: Kripke soundness of `BiIntProves` with respect to `BiIntSequentValid`.
- `PaperLib.BiIntLogic.BiIntProvable.toBiIntProves`, `PaperLib.BiIntLogic.BiIntProvable.of_valid`, `PaperLib.BiIntLogic.biIntProvable_iff_valid`, `PaperLib.BiIntLogic.BiIntProves.toBiIntProvable`, `PaperLib.BiIntLogic.biIntProves_singleton_iff_biIntProvable`: equivalence among Hilbert provability, Kripke validity, and cut-free labelled sequent derivability.
- `PaperLib.BiIntLogic.not_biIntProves_em_nat`, `PaperLib.BiIntLogic.biIntProves_excl_imp_coNeg_imp`: separation and derivability witnesses for cut-free labelled sequents.

**Literature-linked results**

- *theorem, close match* — Syntactic cut admissibility, formula persistence, and Kripke soundness for cut-free labelled nested sequents for bi-intuitionistic logic. (5 declarations; Goré, Postniece & Tiu 2010)
- *theorem, exact match* — Rauszer's prime-theory Kripke completeness for bi-intuitionistic propositional logic (H-B) and full equivalence among Hilbert provability, Kripke validity, and cut-free labelled sequent derivability. (5 declarations; Rauszer 1974)
- *theorem, close match* — Cut-free nested/labelled sequent calculus completeness and equivalence with bi-intuitionistic validity. (2 declarations; Lyon, Tiu, Goré & Clouston 2020)

**Sources**: [Goré, Postniece & Tiu 2010](https://doi.org/10.48550/arxiv.1006.4793), *Cut-Elimination and Proof Search for Bi-Intuitionistic Tense Logic*; [Rauszer 1974](https://doi.org/10.4064/fm-83-3-219-249), *Semi-Boolean algebras and their applications to intuitionistic logic with dual operations*; [Lyon, Tiu, Goré & Clouston 2020](https://doi.org/10.4230/lipics.csl.2020.28), *Syntactic Interpolation for Tense Logics and Bi-Intuitionistic Logic via Nested Sequents*; Negri & von Plato 2001, *Structural Proof Theory*


### Height-Preserving Invertibility and Contraction for Bi-Intuitionistic Labelled Sequents

`PaperLib.Logic.Intuitionistic.BiIntuitionistic.Invertibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Intuitionistic/BiIntuitionistic/Invertibility.lean) · 10 public theorems · 2 definitions · 1,139 lines

Height-preserving rule invertibility and left/right contraction for the labelled nested sequent calculus `BiIntDeriv` ($\mathbf{LNS}_{\mathrm{BiInt}}$), proved by simultaneous lexicographic induction on formula complexity and derivation height:

- `BiIntProvesAt.invAndL`, `BiIntProvesAt.invAndR`, `BiIntProvesAt.invOrL`, `BiIntProvesAt.invOrR`, `BiIntProvesAt.invImpR`, `BiIntProvesAt.invExclL`: height-preserving invertibility for conjunction, disjunction, implication right, and exclusion left.
- `BiIntProvesAt.contractLeft`, `BiIntProves.contractLeft`, `BiIntProvesAt.contractRight`, `BiIntProves.contractRight`: height-preserving left and right contraction.

**Main declarations**

- `PaperLib.BiIntLogic.BiIntProvesAt.invAndL`, `PaperLib.BiIntLogic.BiIntProvesAt.invAndR`, `PaperLib.BiIntLogic.BiIntProvesAt.invOrL`, `PaperLib.BiIntLogic.BiIntProvesAt.invOrR`, `PaperLib.BiIntLogic.BiIntProvesAt.invImpR`, `PaperLib.BiIntLogic.BiIntProvesAt.invExclL`, `PaperLib.BiIntLogic.BiIntProvesAt.contractLeft`, `PaperLib.BiIntLogic.BiIntProves.contractLeft`, `PaperLib.BiIntLogic.BiIntProvesAt.contractRight`, `PaperLib.BiIntLogic.BiIntProves.contractRight`.

**Literature-linked results**

- *theorem, close match* — Height-preserving rule invertibility and left/right contraction admissibility in the cut-free labelled nested sequent calculus for bi-intuitionistic logic. (10 declarations; Goré, Postniece & Tiu 2010)

**Sources**: [Goré, Postniece & Tiu 2010](https://doi.org/10.48550/arxiv.1006.4793), *Cut-Elimination and Proof Search for Bi-Intuitionistic Tense Logic*; Negri & von Plato 2001, *Structural Proof Theory*


### Bi-Intuitionistic Propositional Syntax, Labelled Sequents, and Kripke Soundness

`PaperLib.Logic.Intuitionistic.BiIntuitionistic.PropositionalSyntax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Intuitionistic/BiIntuitionistic/PropositionalSyntax.lean) · 126 public theorems · 16 definitions · 1,190 lines

Foundational syntax, syntactic invariants, labelled relational sequent structures, persistent Kripke semantics, and Rauszer's Hilbert calculus for bi-intuitionistic propositional logic ($\mathbf{BiInt}$ / $\mathbf{H\text{-}B}$) over an arbitrary universe-polymorphic propositional variable carrier `V : Type u` and world-label carrier `L : Type w`:

1. **Bi-Intuitionistic Formula Syntax (`BiIntFormula`)**: inductive formulas generated by propositional variables (`var`), truth (`top`), falsum (`bot`), conjunction (`and`), disjunction (`or`), intuitionistic implication (`imp`), and co-intuitionistic exclusion / pseudo-difference (`excl`), together with derived negation (`neg`), co-negation (`coNeg`), bi-implication (`biimp`), strictly positive syntactic size (`BiIntFormula.size`), variable sets (`BiIntFormula.varSet`), and non-redundant finite list conjunctions and disjunctions (`BiIntFormula.conjList`, `BiIntFormula.disjList`).
2. **Labelled Relational Sequent Carriers (`BiIntRelAtom`, `LabelledBiIntFormula`)**: directed relational accessibility atoms `x ≤ y` (`BiIntRelAtom`), labelled formulas `x : φ` (`LabelledBiIntFormula`), finite sequent label extraction (`biIntSeqLabels`), and reflexive-transitive label reachability (`BiIntRelReach`).
3. **Persistent Kripke Semantics (`BiIntFormula.Forces`, `BiIntFormula.Valid`, `BiIntSequentValid`)**: persistent Kripke forcing on preorders with upward-closed valuations, heredity (`BiIntFormula.Forces.mono`), variable-set coincidence (`BiIntFormula.forces_congr`), global formula validity (`BiIntFormula.Valid`), and labelled sequent Kripke validity (`BiIntSequentValid`).
4. **Rauszer Hilbert Calculus (`BiIntProvable`) and Kripke Soundness (`BiIntProvable.sound`)**: Hilbert axiomatization extending intuitionistic propositional logic with co-intuitionistic exclusion axioms, the residuation rule, and co-necessitation, together with algebraic residuation (`BiIntProvable.res_iff`), Kripke soundness, consistency, and non-classical separation witnesses on finite posets.

**Main declarations**

- `PaperLib.BiIntLogic.BiIntFormula`, `PaperLib.BiIntLogic.BiIntFormula.neg`, `PaperLib.BiIntLogic.BiIntFormula.coNeg`, `PaperLib.BiIntLogic.BiIntFormula.biimp`, `PaperLib.BiIntLogic.BiIntFormula.size`, `PaperLib.BiIntLogic.BiIntFormula.one_le_size`, `PaperLib.BiIntLogic.BiIntFormula.varSet`, `PaperLib.BiIntLogic.BiIntFormula.conjList`, `PaperLib.BiIntLogic.BiIntFormula.disjList`, `PaperLib.BiIntLogic.BiIntFormula.varSet_conjList`, `PaperLib.BiIntLogic.BiIntFormula.varSet_disjList`: bi-intuitionistic syntax and syntactic invariants.
- `PaperLib.BiIntLogic.BiIntRelAtom`, `PaperLib.BiIntLogic.LabelledBiIntFormula`, `PaperLib.BiIntLogic.biIntSeqLabels`, `PaperLib.BiIntLogic.BiIntRelReach`, `PaperLib.BiIntLogic.BiIntRelReach.refl`, `PaperLib.BiIntLogic.BiIntRelReach.trans`, `PaperLib.BiIntLogic.BiIntRelReach.single`, `PaperLib.BiIntLogic.BiIntRelReach.mono`: labelled sequent atoms, label extraction, and reflexive-transitive reachability.
- `PaperLib.BiIntLogic.BiIntFormula.Forces`, `PaperLib.BiIntLogic.BiIntFormula.Forces.mono`, `PaperLib.BiIntLogic.BiIntFormula.forces_congr`, `PaperLib.BiIntLogic.BiIntFormula.Valid`, `PaperLib.BiIntLogic.BiIntSequentValid`, `PaperLib.BiIntLogic.BiIntRelReach.map_le`, `PaperLib.BiIntLogic.biIntSequentValid_singleton_iff_valid`: persistent Kripke semantics and sequent validity.
- `PaperLib.BiIntLogic.BiIntProvable`, `PaperLib.BiIntLogic.BiIntProvable.res_iff`, `PaperLib.BiIntLogic.BiIntProvable.sound`, `PaperLib.BiIntLogic.not_biIntProvable_bot`, `PaperLib.BiIntLogic.not_biIntProvable_em`, `PaperLib.BiIntLogic.not_biIntProvable_coDni`: Rauszer Hilbert calculus, Kripke soundness, and separation witnesses.

**Sources**: [Rauszer 1974](https://doi.org/10.4064/fm-83-3-219-249), *Semi-Boolean algebras and their applications to intuitionistic logic with dual operations*; [Kowalski & Ono 2016](https://doi.org/10.1017/s175502031600040x), *Analytic cut and interpolation for bi-intuitionistic logic*; Negri & von Plato 2001, *Structural Proof Theory*


### Increasing- and Constant-Domain Kripke Semantics for First-Order Bi-Intuitionistic Logic

`PaperLib.Logic.Intuitionistic.BiIntuitionistic.Semantics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Intuitionistic/BiIntuitionistic/Semantics.lean) · 89 public theorems · 18 definitions · 1,449 lines

Increasing-domain (`ID`) and constant-domain (`CD`) Kripke frames (`BiIntFrame`) and first-order bi-intuitionistic Kripke structures (`BiIntKripke`) over an arbitrary `FirstOrder.Language`, world-independent term evaluation (`BiIntKripke.evalTerm`) with domain preservation (`C₁` and `C₂`), persistent Kripke forcing (`BiIntBoundedFormula.Forces`) including backward-looking co-implication (`exc`), Kripke heredity (`Forces.mono`), free-variable coincidence (`Forces.congr`), simultaneous semantic substitution (`forces_bind` and specializations to `substFree`, `relabelFree`, `substSingle`, `instantiate`, `instantiate₀`, `closeVar`, and `allClosure`), validity and semantic entailment (`ValidInID`, `ValidInCD`, `SemanticEntailsID`, `SemanticEntailsCD`), the single-world bridge (`forces_toFirstOrderFormula_iff_realize`) to Mathlib's classical `BoundedFormula.Realize` on the `exc`-free intuitionistic fragment, and explicit separating witnesses under standard Lean axioms.

**Main declarations**

- `PaperLib.BiIntFirstOrder.BiIntFrame`, `PaperLib.BiIntFirstOrder.BiIntFrame.nonempty_U`, `PaperLib.BiIntFirstOrder.BiIntFrame.IsConstantDomain`, `PaperLib.BiIntFirstOrder.BiIntFrame.isConstantDomain_def`, `PaperLib.BiIntFirstOrder.BiIntFrame.isConstantDomain_iff`, `PaperLib.BiIntFirstOrder.BiIntFrame.IsConstantDomain.domain_eq_univ`, `PaperLib.BiIntFirstOrder.BiIntFrame.const`, `PaperLib.BiIntFirstOrder.BiIntFrame.isConstantDomain_const`.
- `PaperLib.BiIntFirstOrder.BiIntKripke`, `PaperLib.BiIntFirstOrder.BiIntKripke.funStructure`, `PaperLib.BiIntFirstOrder.BiIntKripke.toStructureAt`, `PaperLib.BiIntFirstOrder.BiIntKripke.evalTerm`, `PaperLib.BiIntFirstOrder.BiIntKripke.evalTerm_def`, `PaperLib.BiIntFirstOrder.BiIntKripke.evalTerm_var`, `PaperLib.BiIntFirstOrder.BiIntKripke.evalTerm_func`, `PaperLib.BiIntFirstOrder.BiIntKripke.evalTerm_relabel`, `PaperLib.BiIntFirstOrder.BiIntKripke.evalTerm_subst`, `PaperLib.BiIntFirstOrder.BiIntKripke.evalTerm_congr`, `PaperLib.BiIntFirstOrder.BiIntKripke.const_mem_domain`, `PaperLib.BiIntFirstOrder.BiIntKripke.evalTerm_mem_domain_iff`, `PaperLib.BiIntFirstOrder.BiIntKripke.ofStructure`, `PaperLib.BiIntFirstOrder.BiIntKripke.comapEquiv`.
- `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.Forces`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.Forces.mono`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.Forces.congr`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.forces_bind`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.forces_substFree`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.forces_relabelFree`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.forces_substSingle`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.forces_instantiate`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.forces_instantiate₀`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.forces_closeVar`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.forces_allClosure`.
- `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.ValidInID`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.ValidInCD`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.SemanticEntailsID`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.SemanticEntailsCD`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.ValidInID.validInCD`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.forces_toFirstOrderFormula_iff_realize`.
- `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.exclWitnessFormula`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.validInID_exists_exc_example`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.quantifierShiftFormula`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.validInCD_quantifierShift_of_not_mem`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.validInCD_quantifierShift`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.quantifierShiftCountermodel`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.exists_countermodel_quantifierShift_id`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.not_validInID_quantifierShift`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.not_validInID_quantifierShift_univ`.

**Literature-linked results**

- *theorem, exact match* — First-order bi-intuitionistic Kripke models with increasing vs. constant domains, backward-looking exclusion forcing, validity of constant-domain quantifier shift, and two-world increasing-domain refutation. (10 declarations; Rauszer 1977)

**Sources**: [Rauszer 1977](https://doi.org/10.1007/bf02121116), *Model theory for an extension of intuitionistic logic*; [Kripke 1965](https://zbmath.org/?q=an:0118.01305), *Semantical analysis of intuitionistic logic I*; [Troelstra & van Dalen 1988](https://doi.org/10.1016/s0049-237x(09)x7019-9), *Constructivism in Mathematics - An Introduction*


### Labelled Nested Sequent Calculus and Path Splitting for Bi-Intuitionistic Logic

`PaperLib.Logic.Intuitionistic.BiIntuitionistic.Sequent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Intuitionistic/BiIntuitionistic/Sequent.lean) · 48 public theorems · 7 definitions · 772 lines

Cut-free labelled nested sequent calculus `BiIntDeriv` ($\mathbf{LNS}_{\mathrm{BiInt}}$) for bi-intuitionistic propositional logic over an arbitrary world-label carrier `L : Type w` and propositional variable carrier `V : Type u`, together with its structural metatheory and path splitting:

1. **Labelled Sequent Calculus (`BiIntDeriv`, `BiIntProves`, `BiIntProvesAt`)**: G3-style labelled sequent derivations `BiIntDeriv R Γ Δ` with explicit reachability side conditions `BiIntRelReach` on `(id)`, `(→_L)`, and `(⥽_R)`, fresh eigenlabel side conditions on `(→_R)` and `(⥽_L)`, derivation height `BiIntDeriv.height`, and height-bounded derivability `BiIntProvesAt`.
2. **Height-Preserving Structural Rules and Path Splitting (`BiIntDeriv.substRelReach`)**: general reachability-preserving label substitution yielding height-preserving equivariance, weakening, arbitrary label substitution, reflexivity elimination (`elimRefl`), edge-to-path refinement (`edgeSplit`), shortcut elimination (`shortcutElim`), forward/backward bridge substitution (`bridgeSubstForward`, `bridgeSubstBackward`), and generalized identity (`BiIntProves.genId`).

**Main declarations**

- `PaperLib.BiIntLogic.BiIntRelAtom.map`, `PaperLib.BiIntLogic.LabelledBiIntFormula.map`: label-renaming maps on relational atoms and labelled formulas.
- `PaperLib.BiIntLogic.BiIntDeriv`, `PaperLib.BiIntLogic.BiIntDeriv.height`, `PaperLib.BiIntLogic.BiIntProves`, `PaperLib.BiIntLogic.BiIntProvesAt`, `PaperLib.BiIntLogic.BiIntProvesAt.mono_height`, `PaperLib.BiIntLogic.BiIntProvesAt.toBiIntProves`: cut-free labelled sequent derivations and height-bounded derivability.
- `PaperLib.BiIntLogic.BiIntDeriv.substRelReach`, `PaperLib.BiIntLogic.BiIntProvesAt.equivariance`, `PaperLib.BiIntLogic.BiIntProvesAt.weaken`, `PaperLib.BiIntLogic.BiIntProves.weaken`, `PaperLib.BiIntLogic.BiIntProvesAt.subst`, `PaperLib.BiIntLogic.BiIntProves.subst`, `PaperLib.BiIntLogic.BiIntProvesAt.elimRefl`, `PaperLib.BiIntLogic.BiIntProves.elimRefl`, `PaperLib.BiIntLogic.BiIntProvesAt.edgeSplit`, `PaperLib.BiIntLogic.BiIntProvesAt.shortcutElim`, `PaperLib.BiIntLogic.BiIntProvesAt.bridgeSubstForward`, `PaperLib.BiIntLogic.BiIntProvesAt.bridgeSubstBackward`, `PaperLib.BiIntLogic.BiIntProves.genId`: height-preserving structural transformations, path splitting, and generalized identity.

**Literature-linked results**

- *theorem, close match* — Cut-free G3-style labelled nested sequent calculus for bi-intuitionistic logic, height-preserving reachability substitution, weakening, path splitting, and generalized identity. (11 declarations; Goré, Postniece & Tiu 2010)
- *theorem, close match* — Relational bridge-substitution structural admissibility in labelled nested sequent calculi for bi-intuitionistic logic. (3 declarations; Lyon, Tiu, Goré & Clouston 2020)

**Sources**: [Goré, Postniece & Tiu 2010](https://doi.org/10.48550/arxiv.1006.4793), *Cut-Elimination and Proof Search for Bi-Intuitionistic Tense Logic*; [Lyon, Tiu, Goré & Clouston 2020](https://doi.org/10.4230/lipics.csl.2020.28), *Syntactic Interpolation for Tense Logics and Bi-Intuitionistic Logic via Nested Sequents*; Negri & von Plato 2001, *Structural Proof Theory*


### First-Order Bi-Intuitionistic Syntax, Simultaneous Substitution, and Variables

`PaperLib.Logic.Intuitionistic.BiIntuitionistic.Syntax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Intuitionistic/BiIntuitionistic/Syntax.lean) · 233 public theorems · 22 definitions · 1,409 lines

Locally nameless first-order bi-intuitionistic syntax (`BiIntBoundedFormula` and `BiIntFormula`) over an arbitrary `FirstOrder.Language`, featuring both intuitionistic implication (`imp`) and its dual co-implication / subtraction (`exc`), derived connectives (`neg`, `biimp`, `bigAnd`, `bigOr`), structural formula complexity (`complexity`), the intuitionistic (`exc`-free) fragment (`IsIntuitionistic`) with its bridge `toFirstOrderFormula` to Mathlib's `FirstOrder.Language.BoundedFormula`, free variable sets and finsets (`freeVarSet`, `freeVarFinset`), simultaneous capture-avoiding substitution (`bind`), free-variable substitution (`substFree`), free-variable relabelling (`relabelFree`), single-variable substitution (`substSingle`), bound variable instantiation (`instantiate`, `instantiate₀`), variable abstraction (`closeVar`), universal closure (`allClosure`), and the full substitution algebra.

**Main declarations**

- `PaperLib.BiIntFirstOrder.BiIntBoundedFormula`, `PaperLib.BiIntFirstOrder.BiIntFormula`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.instInhabited`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.neg`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.biimp`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.bigAnd`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.bigOr`.
- `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.complexity`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.IsIntuitionistic`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.exists_isIntuitionistic`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.exists_not_isIntuitionistic`.
- `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.termVarSet`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.termVarSetLeft`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.freeVarSet`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.freeVarFinset`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.mem_freeVarFinset_iff`.
- `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.liftTermStep`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.bind`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.substFree`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.relabelFree`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.substSingle`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.instantiate`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.instantiate₀`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.closeVar`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.allClosure`.
- `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.bind_var`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.bind_bind`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.bind_congr`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.substFree_var`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.substFree_substFree`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.substFree_congr`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.substSingle_self`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.substSingle_of_not_mem`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.substSingle_instantiate₀_var`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.substFree_instantiate`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.substFree_instantiate₀`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.instantiate_closeVar`, `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.instantiate₀_closeVar`.
- `PaperLib.BiIntFirstOrder.BiIntBoundedFormula.toFirstOrderFormula`.

**Sources**: [Rauszer 1977](https://doi.org/10.1007/bf02121116), *Model theory for an extension of intuitionistic logic*; [van Dalen 1980](https://doi.org/10.1007/978-1-4471-4558-5), *Logic and Structure*


### Finite Rooted Kripke Posets and Ghilardi Bounded Bisimulations

`PaperLib.Logic.Intuitionistic.BoundedBisimulation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Intuitionistic/BoundedBisimulation.lean) · 113 public theorems · 25 definitions · 1,474 lines

Finite rooted intuitionistic Kripke posets (`IntFormula.RootedKripkePoset`), generated submodels, substitution pullbacks, root-valuation updates, Aczel cone sums, frame-preserving equivalence and variant relations (`IsEquivOn`, `KripkeIso`, `IsVariantOn`, `IsVariant`), finite rooted Kripke completeness, Ghilardi's depth-bounded bisimulation (`BoundedBisim`) and sub-bisimulation (`BoundedSubBisim`), finite signature invariants (`SigType`, `sig`), depth-bounded formula preservation, finiteness of depth-bounded formulas up to provable bi-implication, and the characterization of `≤_n`-downward-closed classes of finite rooted Kripke posets as model classes of formulas of implication depth `≤ n` (for `1 ≤ n`, together with the sharp `n = 0` characterization and empty-valuation counterexample).

**Main declarations**

- `IntFormula.RootedKripkePoset`, `IntFormula.RootedKripkePoset.Forces`, `IntFormula.RootedKripkePoset.Valid`, `IntFormula.RootedKripkePoset.WeaklyValid`, `IntFormula.RootedKripkePoset.generated`, `IntFormula.RootedKripkePoset.card_generated_lt_of_ne_root`, `IntFormula.RootedKripkePoset.pullback`, `IntFormula.RootedKripkePoset.withRootVal`, `IntFormula.RootedKripkePoset.coneSum`: finite rooted intuitionistic Kripke posets and model constructions.
- `IntFormula.RootedKripkePoset.IsEquivOn`, `IntFormula.RootedKripkePoset.KripkeIso`, `IntFormula.RootedKripkePoset.IsVariantOn`, `IntFormula.RootedKripkePoset.IsVariant`, `IntFormula.RootedKripkePoset.withRootVal_isVariantOn`, `IntFormula.RootedKripkePoset.IsVariantOn.exists_withRootVal_iso`: order-isomorphic equivalence, isomorphism, and root-variant relations.
- `IntProvable.empty_iff_forall_rootedKripkePoset_valid`, `IntProvable.imp_iff_forall_rootedKripkePoset_valid`, `IntProvable.biimp_iff_forall_rootedKripkePoset_valid`: finite rooted Kripke completeness.
- `IntFormula.RootedKripkePoset.BoundedBisim`, `IntFormula.RootedKripkePoset.BoundedSubBisim`, `IntFormula.RootedKripkePoset.boundedBisim_iff_subBisim_and_subBisim`, `IntFormula.RootedKripkePoset.boundedSubBisim_generated_self`, `IntFormula.RootedKripkePoset.BoundedBisim.of_kripkeIso`: Ghilardi's depth-bounded bisimulation and sub-bisimulation hierarchy.
- `IntFormula.RootedKripkePoset.SigType`, `IntFormula.RootedKripkePoset.instFiniteSigType`, `IntFormula.RootedKripkePoset.sig`, `IntFormula.RootedKripkePoset.boundedBisim_iff_sig_eq`, `IntFormula.RootedKripkePoset.boundedSubBisim_zero_iff_sig_subset`, `IntFormula.RootedKripkePoset.boundedSubBisim_succ_iff_sig_subset`, `IntFormula.RootedKripkePoset.exists_finset_boundedBisim_reps`: finite signature invariants and finite representative extraction.
- `IntFormula.RootedKripkePoset.BoundedSubBisim.valid_of_impDepth_le`, `IntFormula.RootedKripkePoset.BoundedBisim.valid_iff_of_impDepth_le`: preservation and invariance of formulas of bounded implication depth.
- `IntFormula.RootedKripkePoset.IsStable`, `IntFormula.RootedKripkePoset.IsDownwardClosed`, `IntFormula.RootedKripkePoset.downwardClosure`, `IntFormula.RootedKripkePoset.exists_impDepth_le_and_mod_eq_iff`, `IntFormula.RootedKripkePoset.exists_impDepth_zero_and_mod_eq_iff`, `IntFormula.exists_not_valid_of_impDepth_eq_zero`, `IntFormula.RootedKripkePoset.not_exists_impDepth_zero_and_mod_eq_univ`, `IntFormula.exists_finset_biimp_of_impDepth_le`: stability, downward closure, `Mod(A)` characterization, `n = 0` sharpness, and finiteness of depth-bounded formulas modulo intuitionistic equivalence.

**Literature-linked results**

- *theorem, exact match* — Defines finite rooted intuitionistic Kripke posets, generated submodels, Aczel cone sums, Ghilardi's depth-n bounded bisimulation and sub-bisimulation hierarchy, and finite iterated-powerset signatures. (13 declarations; Ghilardi 1999; Visser 1996)
- *theorem, exact match* — Proves finite rooted Kripke completeness, finite signature characterization of bounded bisimulation, preservation of bounded-implication-depth formulas, Ghilardi's downward-closed definability theorem, and finiteness up to provable bi-implication. (9 declarations; Ghilardi 1999; Visser 1996)

**Sources**: [Ghilardi 1999](https://doi.org/10.2307/2586506), *Unification in intuitionistic logic*; [Visser 1996](https://doi.org/10.1007/978-3-662-21963-8_9), *Uniform Interpolation and Layered Bisimulation*; [Blackburn, de Rijke & Venema 2001](https://doi.org/10.1017/cbo9781107050884), *Modal Logic*


### Aczel Cone Gluing, Harrop Formulas, and the Disjunction Property

`PaperLib.Logic.Intuitionistic.Disjunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Intuitionistic/Disjunction.lean) · 42 public theorems · 8 definitions · 446 lines

Aczel cone gluing of families of preorders with saturated persistent valuations, Rasiowa–Harrop disjunction-free positive premise formulas (`IntFormula.IsHarrop`), Harrop root persistence, and the Harrop and pure Disjunction Properties of intuitionistic propositional logic (`IntProvable`) together with classical and non-Harrop separation witnesses over an arbitrary universe-polymorphic propositional variable carrier `P : Type u`.

**Main declarations**

- `Order.AczelCone`, `Order.AczelCone.inlPseudoEpimorphism`, `Order.saturatedConeValuation`: Aczel cone $\{\star\} \sqcup \bigsqcup_{i \in I} W_i$ realized canonically as `WithBot (Σ i, W i)`, pseudo-epimorphism summand inclusions, and saturated persistent cone valuations.
- `IntFormula.IsHarrop`, `IntFormula.isHarrop_top`, `IntFormula.isHarrop_neg`, `IntFormula.isHarrop_biimp_iff`: inductive predicate of Harrop formulas and closure properties.
- `IntFormula.forces_saturatedConeValuation_inl_iff`, `IntFormula.IsHarrop.forces_saturatedConeValuation_root`, `IntFormula.IsHarrop.validInKripke_saturatedConeValuation`: summand forcing transfer and Harrop root persistence on Aczel cones.
- `IntProvable.or_iff_of_forall_isHarrop`, `IntProvable.empty_or_iff`: the Harrop Disjunction Property and the pure Disjunction Property of intuitionistic propositional logic.
- `ClassicIntProvable.not_classicIntProvable_empty_var`, `ClassicIntProvable.not_classicIntProvable_empty_neg_var`, `ClassicIntProvable.disjunction_property_counterexample`, `IntProvable.non_harrop_disjunction_counterexample`: classical failure of the disjunction property and non-Harrop intuitionistic separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Defines the Aczel cone gluing of a family of preorders with a fresh root, saturated persistent cone valuations, and the inductive predicate of Rasiowa-Harrop formulas. (6 declarations; Aczel 1968; Harrop 1960)
- *theorem, exact match* — Proves summand forcing transfer and Harrop root persistence on Aczel cones, deducing the Harrop Disjunction Property and pure Disjunction Property of IPC alongside classical and non-Harrop counterexamples. (7 declarations; Aczel 1968; Harrop 1960; van Dalen 1980)

**Sources**: [Aczel 1968](https://doi.org/10.1016/s0049-237x(08)70515-9), *Saturated Intuitionistic Theories*; [Harrop 1960](https://doi.org/10.2307/2964334), *Concerning formulas of the types A→B ν C,A →(Ex)B(x) in intuitionistic formal systems*; [Troelstra & van Dalen 1988](https://doi.org/10.1016/s0049-237x(09)x7019-9), *Constructivism in Mathematics - An Introduction*; [van Dalen 1980](https://doi.org/10.1007/978-1-4471-4558-5), *Logic and Structure*


### $\mathsf{DNA}$-Logics, $\mathsf{DNA}$-Varieties, Subdirect Generation, and Jankov Formulae

`PaperLib.Logic.Intuitionistic.DnaLogic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Intuitionistic/DnaLogic.lean) · 231 public theorems · 43 definitions · 1,435 lines

Flags: 1 formalization caveat

Double-negation-on-atoms ($\mathsf{DNA}$) syntax translation (`IntFormula.dnaTrans`), negative variants (`IntermediateLogic.negVariant`), complete lattice of $\mathsf{DNA}$-logics (`DnaLogic`), schematic fragment (`DnaLogic.schematicFragment`, `IntermediateLogic.negVariantGI`), algebraic $\mathsf{DNA}$-semantics (`IsNegativeValuation`, `HeytingDnaValid`, `HeytingClassDnaValid`), regular-core extensions (`IsRegularCoreExtension`, `HeytingVariety.dnaUp`), bounded sublattice and complete lattice of $\mathsf{DNA}$-varieties (`DnaVariety`, `dnaVarietyOrderIsoRegGenVariety`), Birkhoff–Lindenbaum duality (`dnaLogicDnaVarietyDualIso : DnaLogicᵒᵈ ≃o DnaVariety`), RSI/RFSI generation (`DnaVariety.eq_closure_rsi`, `DnaVariety.eq_closure_rfsi_of_hasDnaFMP`), and canonical Jankov $\mathsf{DNA}$-formulae (`HeytingAlgebra.jankovDnaFormula`) without proxy structures, with antichain separation (`HeytingClass.dnaLogic_ne_of_isAntichain`, `DnaVariety.closure_ne_of_isAntichain`).

**Main declarations**

- `IntFormula.finAnd`, `IntFormula.dnaTrans`, `IntFormula.eval_dnaTrans`, `IsDnaLogic`, `DnaLogic`, `IntermediateLogic.negVariant`, `ipcDnaLogic`, `cpcDnaLogic`, `DnaLogic.closure`, `DnaLogic.schematicFragment`, `IntermediateLogic.negVariantGI`, `isDnaLogic_iff_closure_axioms`.
- `IsNegativeValuation`, `HeytingDnaValid`, `HeytingClassDnaValid`, `HeytAlg.dnaLogic`, `HeytingClass.dnaLogic`, `HeytingHom.restrictRegularClosure`, `IsRegularCoreExtension`, `HeytingVariety.dnaUp`, `IsDnaVariety`, `DnaVariety`, `DnaVariety.closure`, `dnaVarietyOrderIsoRegGenVariety`, `dnaLogicDnaVarietyDualIso`.
- `HasDnaFMP`, `DnaVariety.rsiClass`, `DnaVariety.rfsiClass`, `DnaVariety.eq_closure_rsi`, `DnaVariety.eq_closure_rfsi_of_hasDnaFMP`, `HeytingAlgebra.jankovDnaFormula`, `not_heytingDnaValid_jankovDnaFormula_iff`, `HeytingClass.dnaLogic_ne_of_isAntichain`.

**Literature-linked results**

- *theorem, close match* — Defines the atomic double-negation translation, DNA-logics and negative variants, DNA-validity and regular-core extensions of Heyting algebras, DNA-varieties, and canonical Jankov DNA-formulae (totalizing jankovDnaVal to bot outside regular in-range indices). (13 declarations; Rasiowa & Sikorski 1963; Esakia 2019; Jankov 1968)
- *theorem, close match* — Establishes the Galois insertion between negative variants and schematic fragments, regular-core invariance, dual lattice isomorphism between DNA-logics and DNA-varieties, RSI/RFSI subdirect generation, and the Jankov DNA-formula splitting/antichain theorems. (12 declarations; Rasiowa & Sikorski 1963; Esakia 2019; Jankov 1968; Ghilardi 2003)

**Sources**: [Rasiowa & Sikorski 1963](https://openalex.org/W1480405493), *The mathematics of metamathematics*; [Esakia 2019](https://doi.org/10.1007/978-3-030-12096-2), *Heyting Algebras*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; Birkhoff 1940, *Lattice Theory*; [Jankov 1968](https://doi.org/10.1070/im1968v002n05abeh000690), *THE CALCULUS OF THE WEAK "LAW OF EXCLUDED MIDDLE"*; [Ghilardi 2003](https://doi.org/10.1016/j.apal.2003.11.010), *Unification, finite duality and projectivity in varieties of Heyting algebras*


### Intuitionistic Filtration, Finite Model Property, Harrop Disjunction Property, and KC

`PaperLib.Logic.Intuitionistic.FiltrationHarrop` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Intuitionistic/FiltrationHarrop.lean) · 84 public theorems · 21 definitions · 1,216 lines

A self-contained development of intuitionistic propositional canonical Kripke completeness properties, quantitative subformula filtration with an explicit `2 ^ |Sub(φ)|` finite-model bound and computable finite decision procedure, Kleene–Aczel slash and the Harrop Disjunction Rule, and strict separation of Jankov–De Morgan logic `KC` between intuitionistic and classical propositional logic (`IPC ⊊ KC ⊊ CPC`), all proved under standard Lean axioms over an arbitrary universe-polymorphic propositional variable carrier `P : Type u`.

**Main definitions**

- `PaperLib.IntFormula.subformulaFinset`, `PaperLib.IntFormula.varFinset`: finite subformula closure and variable support of intuitionistic formulas.
- `PaperLib.IntFormula.filtrationSignature`, `PaperLib.IntFormula.FiltrationWorld`, `PaperLib.IntFormula.filtrationProj`, `PaperLib.IntFormula.filtrationValuation`: Kripke subformula filtration poset and persistent valuation.
- `PaperLib.IntFormula.IsPosetRel`, `PaperLib.IntFormula.IsPersistentVal`, `PaperLib.IntFormula.finForces`, `PaperLib.IntFormula.FinModelValid`: computable boolean poset forcing and bounded finite-model validity predicate.
- `PaperLib.IntProvable.decideEmpty`: computable boolean decision procedure for intuitionistic theoremhood `IntProvable ∅ φ`.
- `PaperLib.IntProvable.AczelSlash`: Kleene–Aczel slash relation for intuitionistic theories.
- `PaperLib.IntFormula.twoChainValuation`: persistent valuation on the two-element chain `Bool`.
- `PaperLib.JankovLogic.weakEMSet`, `PaperLib.JankovLogic.Provable`: axiom schema of weak excluded middle and provability in Jankov–De Morgan logic `KC`.

**Main results**

- `PaperLib.IntLindenbaum.validInKripke_spectrumValuation_iff_intProvable`, `PaperLib.IntProvable.iff_kripkeEntails_and_heytingEntails`, `PaperLib.IntFormula.heytingEntails_iff_kripkeEntails`: canonical prime-filter spectrum validity equivalence and four-way syntactic/Kripke/Heyting/spectrum equivalence.
- `PaperLib.IntFormula.KripkeEntails.mono`, `PaperLib.IntFormula.KripkeEntails.insert_iff`, `PaperLib.IntFormula.KripkeEntails.compactness`: structural and compactness laws for Kripke entailment.
- `PaperLib.IntFormula.mem_subformulaFinset_iff`, `PaperLib.IntFormula.filtration_truth_iff`, `PaperLib.IntFormula.card_filtrationWorld_le`: exact subformula characterization, Filtration Truth Lemma, and explicit `2 ^ |Sub(φ)|` filtered-poset cardinality bound.
- `PaperLib.IntProvable.exists_fin_poset_countermodel_card_le`, `PaperLib.IntProvable.exists_finite_kripke_countermodel_card_le`, `PaperLib.IntProvable.empty_iff_forall_card_le`, `PaperLib.IntProvable.empty_iff_finModelValid`, `PaperLib.IntProvable.decidableEmpty`, `PaperLib.IntProvable.finiteModelProperty_decidable`: quantitative Finite Model Property and decidability of intuitionistic propositional theoremhood.
- `PaperLib.IntProvable.aczelSlash_iff_intProvable_of_forall_isHarrop`, `PaperLib.IntProvable.harropRule_imp_or_iff`: Fundamental Theorem of Kleene–Aczel slash and Harrop's implication-disjunction rule.
- `PaperLib.JankovLogic.Provable.validInKripke_of_isUpwardDirectedAbove`, `PaperLib.JankovLogic.Provable.kripkeValidOn_of_orderTop`, `PaperLib.JankovLogic.strict_separation_ipc_kc_cpc`, `PaperLib.JankovLogic.not_disjunctionProperty`: upward-directed Kripke soundness, strict separation `IPC ⊊ KC ⊊ CPC`, and failure of the disjunction property in `KC`.

**Literature-linked results**

- *theorem, exact match* — Defines subformula filtration Kripke posets, computable finite-model validity and IPC decision procedure, the Kleene-Aczel slash relation, and Jankov's logic KC of weak excluded middle. (9 declarations; Aczel 1968; Jankov 1968; van Dalen 1980)
- *theorem, exact match* — Proves prime-filter Kripke completeness, the 2^|Sub(phi)| filtration bound and decidability of IPC, the Harrop Disjunction Rule via Kleene-Aczel slash, and strict separation IPC &lt; KC &lt; CPC with failure of the disjunction property in KC. (11 declarations; McKay 1968; Aczel 1968; Harrop 1960; Jankov 1968)

**Sources**: [Troelstra & van Dalen 1988](https://doi.org/10.1016/s0049-237x(09)x7019-9), *Constructivism in Mathematics - An Introduction*; [van Dalen 1980](https://doi.org/10.1007/978-1-4471-4558-5), *Logic and Structure*; [Esakia 2019](https://doi.org/10.1007/978-3-030-12096-2), *Heyting Algebras*; [Blackburn, de Rijke & Venema 2001](https://doi.org/10.1017/cbo9781107050884), *Modal Logic*; [Aczel 1968](https://doi.org/10.1016/s0049-237x(08)70515-9), *Saturated Intuitionistic Theories*; [Jankov 1968](https://doi.org/10.1070/im1968v002n05abeh000690), *THE CALCULUS OF THE WEAK "LAW OF EXCLUDED MIDDLE"*; [McKay 1968](https://doi.org/10.2307/2269871), *The decidability of certain intermediate propositional logics*; [Harrop 1960](https://doi.org/10.2307/2964334), *Concerning formulas of the types A→B ν C,A →(Ex)B(x) in intuitionistic formal systems*


### Dyckhoff's Contraction-Free Sequent Calculus `G4ip`

`PaperLib.Logic.Intuitionistic.G4ip` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Intuitionistic/G4ip.lean) · 59 public theorems · 13 definitions · 1,103 lines

Dyckhoff's contraction-free sequent calculus `IntFormula.G4ip` for intuitionistic propositional logic over multiset contexts `Γ : Multiset (IntFormula P)`, together with Dyckhoff's formula weight `IntFormula.g4Weight`, the Dershowitz–Manna well-founded ordering `IntFormula.G4OptionLT` on `(Γ, Option C)` pairs, left-reducibility classification (`IntFormula.LeftRedex`, `IntFormula.IsG4Irreducible`, `IntFormula.classifyG4Context`), Hilbert soundness (`IntFormula.G4ip.intProvable`), Kripke countermodel construction for unprovable sequents via `Order.AczelCone`, equivalence with `IntProvable` (`IntFormula.g4ip_iff_intProvable`), finite list conjunctions/disjunctions, and multiset-context cut rules.

**Main definitions**

- `IntFormula.g4Weight`: Dyckhoff's formula weight (`w ≥ 2`, `w (A ∧ B) = w A + w B + 2`, `w (A ∨ B) = w (A → B) = w A + w B + 1`).
- `IntFormula.g4OptionMeasure`, `IntFormula.G4OptionLT`: Dershowitz–Manna multiset measure and strict ordering on `(Γ, Option C)` pairs.
- `IntFormula.G4ip`: Dyckhoff's contraction-free intuitionistic sequent calculus.
- `IntFormula.multisetTheory`: underlying formula set `{φ | φ ∈ Γ}` of a multiset context `Γ`.
- `IntFormula.LeftRedex`, `IntFormula.IsG4Irreducible`, `IntFormula.classifyG4Context`: invertible left-redex witnesses and left-irreducibility classification of multiset contexts.
- `IntFormula.conjList`, `IntFormula.disjList`: finite conjunction and disjunction of formula lists.

**Main results**

- `IntFormula.two_le_g4Weight`, `IntFormula.g4OptionLT_wf`: lower bound on Dyckhoff's weight and well-foundedness of `IntFormula.G4OptionLT`.
- `IntFormula.G4ip.intProvable`, `IntFormula.G4ip.of_intProvable`, `IntFormula.g4ip_iff_intProvable`, `IntFormula.G4ip.transfer`: soundness, Kripke completeness, equivalence with `IntProvable`, and admissible context cut for `G4ip`.
- `IntFormula.isG4Irreducible_of_classifyG4Context_eq_none`: irreducibility characterization from `IntFormula.classifyG4Context`.

**Literature-linked results**

- *theorem, exact match* — Defines Dyckhoff's formula weight, the contraction-free intuitionistic sequent calculus G4ip over multiset contexts, invertible left-redex classification, and the Dershowitz-Manna termination ordering. (7 declarations; Dyckhoff 1992; Hudelmaier 1992)
- *theorem, exact match* — Proves well-foundedness of the G4ip multiset termination ordering, soundness and Kripke-countermodel completeness of G4ip with respect to Hilbert provability, and admissibility of multiset context replacement. (7 declarations; Dyckhoff 1992; Hudelmaier 1992)

**Sources**: [Dyckhoff 1992](https://doi.org/10.2307/2275431), *Contraction-free sequent calculi for intuitionistic logic*; [Hudelmaier 1992](https://doi.org/10.1007/bf01627506), *Bounds for cut elimination in intuitionistic propositional logic*; [Dyckhoff & Negri 2011](https://doi.org/10.1007/s00153-011-0254-7), *Proof analysis in intermediate logics*


### Double-Negation Regularization, Glivenko's Theorem, and Negative Translations

`PaperLib.Logic.Intuitionistic.Glivenko` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Intuitionistic/Glivenko.lean) · 64 public theorems · 4 definitions · 550 lines

Double-negation regularization `a ↦ aᶜᶜ` as a surjective Heyting homomorphism `Heyting.Regular.toRegularHeytingHom H` onto the Boolean algebra `Heyting.Regular H`, the syntactic Gödel–Gentzen (`IntFormula.goedelGentzen`), Kolmogorov (`IntFormula.kolmogorov`), and Kuroda (`IntFormula.kuroda`) negative translations over `P : Type u`, and Glivenko's theorem together with mutual intuitionistic equivalence and classical adequacy of all three negative translations.

**Main declarations**

- `Heyting.compl_compl_sup_compl_compl`, `Heyting.Regular.toRegularHeytingHom`, `Heyting.Regular.toRegularHeytingHom_surjective`, `IntFormula.coe_eval_toRegularHeytingHom`, `IntFormula.eval_toRegularHeytingHom_eq_top_iff`: surjective regularization `HeytingHom` and naturality of Heyting formula evaluation.
- `IntFormula.goedelGentzen`, `IntFormula.kolmogorov`, `IntFormula.kuroda`: syntactic negative translations on `IntFormula P`, naturality under `IntFormula.map`, variable-set preservation, and regular Heyting evaluation `(φ.eval v)ᶜᶜ`.
- `ClassicIntProvable.iff_intProvable_double_neg`, `ClassicIntProvable.iff_intProvable_neg_neg`, `ClassicIntProvable.iff_intProvable_neg`, `ClassicIntProvable.iff_intProvable_bot`: Glivenko's theorem, negated-formula conservativity, and coincidence of `⊥`-inconsistency.
- `IntProvable.double_neg_goedelGentzen_imp`, `IntProvable.goedelGentzen_biimp_kolmogorov`, `IntProvable.goedelGentzen_biimp_kuroda`, `ClassicIntProvable.biimp_goedelGentzen`, `ClassicIntProvable.iff_intProvable_goedelGentzen`, `ClassicIntProvable.iff_intProvable_kolmogorov`: double-negation stability, mutual intuitionistic bi-implication, classical adequacy, faithfulness, and nontrivial positive and negative separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Defines the surjective double-pseudocomplement Heyting homomorphism onto regular elements and the syntactic Godel-Gentzen, Kolmogorov, and Kuroda negative translations. (4 declarations; Kleene 1952; Troelstra & van Dalen 1988; Rasiowa & Sikorski 1963)
- *theorem, exact match* — Proves regular Heyting evaluation of negative translations, Glivenko's theorem and negated-formula conservativity of CPC over IPC, and mutual intuitionistic equivalence and classical adequacy of the Godel-Gentzen, Kolmogorov, and Kuroda translations. (13 declarations; Rasiowa & Sikorski 1963; Kleene 1952; Troelstra & van Dalen 1988; Cignoli & Torrens 2004)

**Sources**: [Kleene 1952](https://openalex.org/W1483568252), *Introduction to Metamathematics*; [Rasiowa & Sikorski 1963](https://openalex.org/W1480405493), *The mathematics of metamathematics*; [Troelstra & van Dalen 1988](https://doi.org/10.1016/s0049-237x(09)x7019-9), *Constructivism in Mathematics - An Introduction*; [van Dalen 1980](https://doi.org/10.1007/978-1-4471-4558-5), *Logic and Structure*; [Cignoli & Torrens 2004](https://doi.org/10.1002/malq.200310082), *Glivenko like theorems in natural expansions of BCK‐logic*


### The Logic of Here-and-There ($\mathbf{HT}$), Three-Valued Semantics, and Hosoi–Jankov Maximality

`PaperLib.Logic.Intuitionistic.HereThere` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Intuitionistic/HereThere.lean) · 42 public theorems · 9 definitions · 580 lines

The superintuitionistic logic of Here-and-There ($\mathbf{HT}$), generated by Smetanov's axiom $\mathrm{ht} \coloneqq p_0 \lor ((p_0 \to p_1) \lor \neg p_1)$: prime-filter spectrum characterization of Heyting algebras validating $\mathrm{ht}$ (height $\le 1$ and upward linearity), exact three-valued Heyting completeness $\mathbf{HT} = \mathrm{Log}(\mathbf{3})$ via canonical homomorphisms into `Fin 3`, Kripke frame completeness on the two-world chain `Bool`, strict separations $\mathrm{IPC} \subsetneq \mathbf{HT} \subsetneq \mathrm{CPC}$ (using `Order.ForkPoset` and Peirce's law `peirceFormula`), and Hosoi–Jankov maximality showing that $\mathbf{HT}$ is the unique coatom below $\mathrm{CPC}$ in `IntermediateLogic` (`htLogic ⋖ cpcLogic`).

**Main declarations**

- `htAxiom`, `htLogic`, `peirceFormula`: Smetanov's Here-and-There axiom, the intermediate logic $\mathbf{HT}$, and Peirce's classical law.
- `heytingValid_fin_three_htAxiom`, `not_heytingValid_fin_three_peirceFormula`, `peirceFormula_not_mem_htLogic`, `htAxiom_not_mem_ipcLogic`: algebraic validity of `htAxiom` and refutation of `peirceFormula` in `Fin 3`, and Kripke refutation of `htAxiom` on `Order.ForkPoset`.
- `HeytingSpectrum.not_lt_and_lt_of_heytingValid_htAxiom`, `HeytingSpectrum.le_or_le_of_le_of_heytingValid_htAxiom`, `HeytingSpectrum.homBoolOfIsMax`, `HeytingHom.boolToFinThree`, `HeytingSpectrum.homFinThreeOfIsMax`, `HeytingSpectrum.homFinThreeOfCovBy`: prime-filter spectrum characterization of `HeytingValid H htAxiom` and canonical `Fin 3` quotients.
- `mem_htLogic_iff_heytingValid_fin_three`, `htLogic_eq_logic_fin_three`, `OrderDual.upperSetBoolOrderIsoFinThree`, `mem_htLogic_iff_kripkeValidOn_bool`: three-valued Heyting completeness and two-world Kripke completeness of `htLogic`.
- `ipcLogic_lt_htLogic`, `htLogic_le_cpcLogic`, `htLogic_lt_cpcLogic`: strict inclusions `ipcLogic < htLogic < cpcLogic`.
- `HeytingAlgebra.homFinThreeOfSupComplNeTop`, `HeytingAlgebra.homFinThreeOfSupComplNeTop_injective`, `HeytingAlgebra.exists_injective_hom_fin_three_of_not_heytingValid_em`, `le_htLogic_of_lt_cpcLogic`, `lt_cpcLogic_iff_le_htLogic`, `covBy_htLogic_cpcLogic`: Hosoi–Jankov maximality of `htLogic` immediately below `cpcLogic`.

**Literature-linked results**

- *theorem, exact match* — Defines Smetanich's Here-and-There axiom, the intermediate logic HT, Peirce's law, prime-filter homomorphisms into the 3-element Heyting chain, and the isomorphism with upsets of the 2-world chain. (7 declarations; Balbiani & Diéguez 2016; Esakia 2019)
- *theorem, exact match* — Proves 3-valued Heyting completeness and 2-world Kripke completeness of HT, strict inclusions IPC &lt; HT &lt; CPC, and Hosoi-Jankov coatom maximality of HT below classical propositional logic. (11 declarations; Esakia 2019; Jankov 1968; Balbiani & Diéguez 2016)

**Sources**: [Esakia 2019](https://doi.org/10.1007/978-3-030-12096-2), *Heyting Algebras*; [Balbiani & Diéguez 2016](https://doi.org/10.1007/978-3-319-48758-8_6), *Temporal Here and There*; [van Dalen 1980](https://doi.org/10.1007/978-1-4471-4558-5), *Logic and Structure*; [Jankov 1968](https://doi.org/10.1070/im1968v002n05abeh000690), *THE CALCULUS OF THE WEAK "LAW OF EXCLUDED MIDDLE"*


### Propositional Hypersequent Calculi (`HLK`, `HLJ`, `HLJ'`, and Communication `(com)`)

`PaperLib.Logic.Intuitionistic.Hypersequent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Intuitionistic/Hypersequent.lean) · 103 public theorems · 40 definitions · 1,319 lines

Propositional hypersequent calculi and their syntactic, algebraic, and relational metatheory over `P : Type u` following Avron (1987, 1991, 1996): list sequents and hypersequents (`Sequent`, `Hypersequent`, `bigAndList`, `bigOrList`, `toFormula`), Gödel–Dummett logic (`GDProvable`, prelinear Heyting algebras, upward-linear and linear Kripke completeness via `HeytingSpectrum (IntLindenbaum (dummettSet P))`), parameterized calculi (`PropHyperRules`, `PropHyperDeriv`, `PropHyperProves`, `mono`, `cutImp`, `mp`), and soundness and completeness (`HLK` ↔ `CL`, `HLJ`/`HLJ'` ↔ `INT`, `HLJ + (com)`/`HLJ' + (com)` ↔ `GD`).

**Main declarations**

- `IntFormula.Sequent`, `IntFormula.Hypersequent`, `IntFormula.bigAndList`, `IntFormula.bigOrList`, `IntFormula.Sequent.toFormula`, `IntFormula.Hypersequent.toFormula`.
- `IntFormula.dummettSet`, `IntFormula.GDProvable`, `IntFormula.GDProvable.iff_forall_prelinear_eval_eq_top`, `IntFormula.GDProvable.iff_forall_upwardLinear_partialOrder_validInKripke`, `IntFormula.GDProvable.empty_iff_forall_upwardLinear_kripkeValidOn`, `IntFormula.GDProvable.iff_forall_linearOrder_validInKripke`, `IntFormula.GDProvable.empty_iff_forall_linearOrder_kripkeValidOn`, `IntFormula.GDProvable.kripkeValidOn`.
- `IntFormula.PropHyperRules`, `IntFormula.hlkRules`, `IntFormula.hljRules`, `IntFormula.hlj'Rules`, `IntFormula.hljComRules`, `IntFormula.hlj'ComRules`, `IntFormula.PropHyperDeriv`, `IntFormula.PropHyperProves`, `IntFormula.PropHyperDeriv.mono`, `IntFormula.PropHyperProves.mono`, `IntFormula.PropHyperDeriv.cutImp`, `IntFormula.PropHyperDeriv.mp`.
- `IntFormula.intProvable_to_propHyperProves`, `IntFormula.hlkDne`, `IntFormula.PropHyperDeriv.finishDummett`, `IntFormula.hljComDummett`, `IntFormula.PropHyperDeriv.eval_eq_top`.
- `IntFormula.hlk_sound`, `IntFormula.hlk_sound_bool`, `IntFormula.hlk_complete`, `IntFormula.hlk_complete_bool`, `IntFormula.hlk_proves_iff_classicIntProvable`, `IntFormula.hlk_proves_iff_heytingValid_bool`, `IntFormula.hlj_sound`, `IntFormula.hlj'_sound`, `IntFormula.hlj_complete`, `IntFormula.hlj'_complete`, `IntFormula.hlj_proves_iff_intProvable`, `IntFormula.hlj'_proves_iff_intProvable`, `IntFormula.hlj_proves_iff_forall_heytingValid`, `IntFormula.hlj_proves_iff_forall_kripkeValidOn`, `IntFormula.hlj'_proves_iff_forall_heytingValid`, `IntFormula.hlj'_proves_iff_forall_kripkeValidOn`, `IntFormula.hljCom_sound`, `IntFormula.hlj'Com_sound`, `IntFormula.hljCom_complete`, `IntFormula.hlj'Com_complete`, `IntFormula.hljCom_proves_iff_gdProvable`, `IntFormula.hlj'Com_proves_iff_gdProvable`, `IntFormula.hljCom_proves_iff_forall_upwardLinear_kripkeValidOn`, `IntFormula.hlj'Com_proves_iff_forall_upwardLinear_kripkeValidOn`.

**Literature-linked results**

- *theorem, exact match* — Defines propositional sequents and hypersequents, formula translations, Godel-Dummett Hilbert provability GDProvable, and parameterized hypersequent calculi HLK, HLJ, HLJ', and HLJ/HLJ' + (com). (14 declarations; Baaz, Ciabattoni & Fermüller 2000; Dummett 1959)
- *theorem, exact match* — Proves prelinear Heyting and upward-linear/linear Kripke completeness of Godel-Dummett logic together with soundness and completeness of HLK for CPC, HLJ/HLJ' for IPC, and HLJ/HLJ' + (com) for GD. (10 declarations; Dummett 1959; Baaz, Ciabattoni & Fermüller 2000; Ciabattoni, Galatos & Terui 2016)

**Sources**: [Baaz, Ciabattoni & Fermüller 2000](https://doi.org/10.1007/3-540-44622-2_12), *Hypersequents and the Proof Theory of Intuitionistic Fuzzy Logic*; [Dummett 1959](https://doi.org/10.2307/2964753), *A propositional calculus with denumerable matrix*; [Ciabattoni, Galatos & Terui 2016](https://doi.org/10.1016/j.apal.2016.10.012), *Algebraic proof theory: Hypersequents and hypercompletions*


### Interior ($\mathbf{S4}$) Modal Algebras and McKinsey–Tarski Open Elements

`PaperLib.Logic.Intuitionistic.InteriorAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Intuitionistic/InteriorAlgebra.lean) · 79 public theorems · 14 definitions · 746 lines

This module develops the algebraic theory of interior ($\mathbf{S4}$) modal algebras and their McKinsey–Tarski Heyting algebras of $\Box$-open elements: deflationary and idempotent interior modalities on normal modal algebras, the possibility closure operator on `A` and dual necessity closure operator on `Aᵒᵈ`, relational frame correspondence and nontrivial separation witnesses on Kripke complex algebras, the Heyting algebra `ModalAlgebra.OpenElem A` of $\Box$-fixed elements together with its interior Galois coinsertion and order isomorphism onto dual closed elements of `ModalAlgebra.boxDualClosureOperator A`, covariant functoriality along modal homomorphisms and modal isomorphisms, the order isomorphism between open elements of a preorder complex algebra and dual upper sets `OrderDual (UpperSet W)`, and the injective McKinsey–Tarski representation of any Heyting algebra into the open elements of the complex algebra over its prime filter spectrum `HeytingSpectrum H`.

**Main declarations**

- `ModalAlgebra.IsInteriorAlgebra`, `ModalAlgebra.box_bot`, `ModalAlgebra.box_box`, `ModalAlgebra.le_diamond`, `ModalAlgebra.diamond_diamond`, `ModalAlgebra.diamondClosureOperator`, `ModalAlgebra.boxDualClosureOperator`, `ModalEquiv.isInteriorAlgebra_iff`: interior ($\mathbf{S4}$) modal algebras, idempotence of $\Box$ and $\Diamond$, closure operator of $\Diamond$ on `A` and dual closure operator of $\Box$ on `Aᵒᵈ`, and invariance across modal isomorphisms.
- `KripkeFrame.ComplexAlgebra.instIsInteriorAlgebraPreorder`, `KripkeFrame.isInteriorAlgebra_complexAlgebra_iff`, `ModalAlgebra.exists_nontrivial_isInteriorAlgebra`, `ModalAlgebra.exists_nontrivial_not_isInteriorAlgebra`: preorder complex interior algebras, reflexive-transitive frame correspondence, and nontrivial positive and negative witnesses.
- `ModalAlgebra.IsOpenElem`, `ModalAlgebra.OpenElem`, `ModalAlgebra.OpenElem.instHeytingAlgebra`, `ModalAlgebra.toOpenElem`, `ModalAlgebra.OpenElem.gci`, `ModalAlgebra.OpenElem.orderIsoDualCloseds`: $\Box$-open elements, their induced Heyting algebra structure, the interior projection Galois coinsertion, and the order isomorphism onto `((boxDualClosureOperator A).Closeds)ᵒᵈ`.
- `ModalHom.openElemHom`, `ModalEquiv.openElemOrderIso`: covariant functoriality of open elements along modal homomorphisms and modal isomorphisms.
- `KripkeFrame.ComplexAlgebra.isOpenElem_preorder_iff`, `KripkeFrame.ComplexAlgebra.openElemOrderIsoUpperSetDual`: identification of $\Box_{\le}$-open subsets of a preorder with upper sets and order isomorphism onto `OrderDual (UpperSet W)`.
- `HeytingAlgebra.toComplexOpenElemHom`, `HeytingAlgebra.toComplexOpenElemHom_injective`: McKinsey–Tarski algebraic representation of any Heyting algebra into the open elements of the complex interior algebra over `HeytingSpectrum H`.

**Literature-linked results**

- *theorem, exact match* — Defines interior (S4) modal algebras, associated closure operators, the Heyting algebra OpenElem A of Box-fixed elements and its interior Galois coinsertion, functoriality, and prime-spectrum representation. (12 declarations; McKinsey & Tarski 1944; McKinsey & Tarski 1946; Rasiowa & Sikorski 1963)
- *theorem, exact match* — Proves idempotence of S4 modalities, reflexivity-transitivity frame correspondence on complex algebras, Box-implication formula on open elements, and injective McKinsey-Tarski representation of any Heyting algebra. (8 declarations; McKinsey & Tarski 1944; McKinsey & Tarski 1946; Rasiowa & Sikorski 1963)

**Sources**: [McKinsey & Tarski 1944](https://doi.org/10.2307/1969080), *The Algebra of Topology*; [McKinsey & Tarski 1946](https://doi.org/10.2307/1969038), *On Closed Elements in Closure Algebras*; [Rasiowa & Sikorski 1963](https://openalex.org/W1480405493), *The mathematics of metamathematics*; [Esakia 2019](https://doi.org/10.1007/978-3-030-12096-2), *Heyting Algebras*


### Intermediate Logics, Heyting Varieties, Birkhoff–Lindenbaum Duality, and Medvedev Frames

`PaperLib.Logic.Intuitionistic.Intermediate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Intuitionistic/Intermediate.lean) · 178 public theorems · 33 definitions · 1,437 lines

Algebraic validity in Heyting algebras (`HeytingValid`, `HeytingClassValid`), the complete lattice of superintuitionistic / intermediate logics (`IntermediateLogic`, `ipcLogic`, `cpcLogic`, `IntermediateLogic.closure`, `IntermediateLogic.IsConsistent`), the complete lattice of varieties of Heyting algebras (`IsHeytingVariety`, `HeytingVariety`, `HeytingVariety.closure`), algebraic completeness via `IntLindenbaum` and Birkhoff definability yielding the dual order isomorphism `logicVarietyDualIso : IntermediateLogicᵒᵈ ≃o HeytingVariety`, the $\mathbb{HS}$ divisibility quasiorder (`HeytingHSLe`), and concrete intermediate logics $\mathtt{ND}$, $\mathtt{KP}$, and Medvedev's logic $\mathtt{ML}$ over finite Medvedev frames (`MedvedevFrame`) with strict separation witnesses `ipcLogic < ndLogic < kpLogic ≤ mlLogic < cpcLogic < ⊤`.

**Main declarations**

- `ULift.instHImp`, `ULift.instHeytingAlgebra`: universe-lifted `HeytingAlgebra` on `ULift.{v} α`.
- `HeytingValid`, `HeytingClassValid`, `IntFormula.heytingValid_iff_map_idxOf`, `HeytingAlgebra.exists_surjective_hom_bool`, `heytingValid_bool_iff_classicIntProvable`.
- `IntermediateLogic`, `ipcLogic`, `cpcLogic`, `IntermediateLogic.IsConsistent`, `IntermediateLogic.closure`, `IntermediateLogic.gi`, `IntermediateLogic.mem_closure_iff_intProvable`, `HeytAlg.logic`, `HeytingClass.logic`, `IntermediateLogic.isConsistent_iff_le_cpcLogic`, `isCoatom_cpcLogic`.
- `IsHeytingVariety`, `HeytingVariety`, `HeytingVariety.closure`, `HeytingVariety.gi`, `IntermediateLogic.toVariety`, `HeytingVariety.toLogic`, `IntermediateLogic.mem_iff_heytingClassValid_toVariety`, `HeytingVariety.mem_iff_models_toLogic`, `logicVarietyDualIso`.
- `HeytingHSLe`, `HeytingHSLe.refl`, `HeytingHSLe.trans`, `HeytingHSLe.of_subalgebra_surjective`, `heytingHSLe_congr`: $\mathbb{HS}$ divisibility quasiorder (`SH ⊆ HS`).
- `MedvedevFrame`, `IntFormula.bigOr`, `ndAxiom`, `kpAxiom`, `ndLogic`, `kpLogic`, `mlLogic`, `ndLogic_le_kpLogic`, `kpLogic_le_mlLogic`, `mlLogic_le_cpcLogic`, `ipcLogic_lt_ndLogic`, `ndLogic_lt_kpLogic`, `mlLogic_lt_cpcLogic`.

**Literature-linked results**

- *theorem, exact match* — Defines algebraic Heyting validity, the complete lattices of intermediate logics and Heyting varieties, the Birkhoff-Lindenbaum dual isomorphism, Medvedev frames of finite problems, and the logics ND, KP, and ML. (18 declarations; Rasiowa & Sikorski 1963; Esakia 2019; Maksimova 1986; Gabbay 1970)
- *theorem, exact match* — Proves algebraic completeness and Birkhoff definability establishing the dual order isomorphism between intermediate logics and Heyting varieties, validity of KP on Medvedev frames, and strict chain separations IPC &lt; ND &lt; KP &lt;= ML &lt; CPC. (11 declarations; Rasiowa & Sikorski 1963; Esakia 2019; Birkhoff 1940; Maksimova 1986)

**Sources**: [Rasiowa & Sikorski 1963](https://openalex.org/W1480405493), *The mathematics of metamathematics*; [Esakia 2019](https://doi.org/10.1007/978-3-030-12096-2), *Heyting Algebras*; Birkhoff 1940, *Lattice Theory*; [Maksimova 1986](https://doi.org/10.1007/bf01881550), *On maximal intermediate logics with the disjunction property*; [Gabbay 1970](https://doi.org/10.2307/2270700), *The decidability of the Kreisel-Putnam system*; [Terwijn & Sorbi 2008](https://doi.org/10.1016/j.apal.2008.03.002), *Intermediate logics and factors of the Medvedev lattice*


### Persistent Kripke Semantics, Finite Model Property, and Frame Correspondence

`PaperLib.Logic.Intuitionistic.Kripke` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Intuitionistic/Kripke.lean) · 110 public theorems · 20 definitions · 1,025 lines

Persistent relational Kripke semantics, pseudo-epimorphism invariance, strong prime-filter Kripke completeness, the Diego–McKay finite Heyting and finite Kripke model property, and exact superintuitionistic frame correspondence over an arbitrary universe-polymorphic propositional variable carrier `P : Type u`.

**Main declarations**

- `PseudoEpimorphism.subtypeOfIsUpperSet`, `PseudoEpimorphism.subtypeIci`, `PseudoEpimorphism.fst`, `PseudoEpimorphism.snd`, `PseudoEpimorphismClass.fibration`: canonical preorder pseudo-epimorphism ($p$-morphism) constructors and upward fibration bridge.
- `IntFormula.Forces`, `IntFormula.Forces.mono`, `IntFormula.forcingUpperSet`, `IntFormula.eval_toDual_upperSet`, `IntFormula.mem_ofDual_eval_iff`: persistent Kripke forcing, heredity, and the dual upper-set Heyting evaluation bridge.
- `IntFormula.ValidInKripke`, `IntFormula.KripkeValidOn`, `IntFormula.KripkeEntails`, `IntFormula.forces_comap_iff`, `IntFormula.forcingUpperSet_comap`, `IntFormula.KripkeValidOn.of_surjective_pseudoEpimorphism`: model validity, frame validity, Kripke consequence, and pseudo-epimorphism invariance.
- `HeytingSpectrum.kripkeValuation`, `IntLindenbaum.spectrumValuation`, `IntLindenbaum.forces_spectrumValuation_iff`, `IntProvable.kripke_tfae`, `IntProvable.iff_kripkeEntails`, `IntProvable.iff_forall_partialOrder_validInKripke`: canonical spectrum Kripke model and strong Kripke completeness.
- `HeytingSpectrum.instFinite`, `IntProvable.exists_finite_heyting_countermodel_of_not_intProvable`, `IntProvable.exists_finite_kripke_countermodel_of_not_intProvable`, `IntProvable.iff_forall_finite_heyting_eval_eq_top`, `IntProvable.iff_forall_finite_poset_kripkeValidOn`, `IntProvable.fmp_tfae`: Diego–McKay finite Heyting and finite Kripke model property across `Type` and `Type v`.
- `Order.IsUpwardLinear`, `Order.IsUpwardDirectedAbove`, `IntFormula.dummett`, `IntFormula.weakEM`, `Order.isUpwardLinear_iff_forall_kripkeValidOn_dummett`, `Order.isUpwardDirectedAbove_iff_forall_kripkeValidOn_weakEM`, `IntFormula.symm_kripkeValidOn_tfae`, `Order.ForkPoset`: superintuitionistic frame correspondences and finite poset separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Defines persistent Kripke forcing and validity, prime-filter spectral valuations, upward-linear and upward-directed poset properties, Dummett and weak excluded-middle schemas, and the 3-element fork poset. (12 declarations; van Dalen 1980; Esakia 2019; Stone 1938)
- *theorem, exact match* — Proves p-morphism invariance, prime-filter Kripke completeness, the Diego-McKay finite Heyting and finite Kripke model property, and exact Kripke frame correspondences for Dummett's axiom, weak excluded middle, and classical logic. (12 declarations; McKay 1968; Dummett 1959; Jankov 1968; van Dalen 1980)

**Sources**: [Troelstra & van Dalen 1988](https://doi.org/10.1016/s0049-237x(09)x7019-9), *Constructivism in Mathematics - An Introduction*; [van Dalen 1980](https://doi.org/10.1007/978-1-4471-4558-5), *Logic and Structure*; [Esakia 2019](https://doi.org/10.1007/978-3-030-12096-2), *Heyting Algebras*; [Blackburn, de Rijke & Venema 2001](https://doi.org/10.1017/cbo9781107050884), *Modal Logic*; Stone 1938, *Topological representations of distributive lattices and Brouwerian logics*; [McKay 1968](https://doi.org/10.2307/2269871), *The decidability of certain intermediate propositional logics*; [Dummett 1959](https://doi.org/10.2307/2964753), *A propositional calculus with denumerable matrix*; [Jankov 1968](https://doi.org/10.1070/im1968v002n05abeh000690), *THE CALCULUS OF THE WEAK "LAW OF EXCLUDED MIDDLE"*


### Judgmental Propositional Lax Logic and Heyting Nucleus Semantics

`PaperLib.Logic.Intuitionistic.LaxLogic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Intuitionistic/LaxLogic.lean) · 67 public theorems · 12 definitions · 650 lines

This module develops the implicational-modal core of propositional lax logic and its judgmental natural deduction reconstruction, following Fairtlough and Mendler (1997), *Propositional Lax Logic*, Information and Computation 137(1):1–33, Pfenning and Davies (2001), *A judgmental reconstruction of modal logic*, Mathematical Structures in Computer Science 11(4):511–540, and Macnab (1981), *Modal operators on Heyting algebras*, Algebra Universalis 12(1):5–29.

**Main declarations**

- `LaxLogic.LaxFormula`, `LaxLogic.LaxFormula.size`, `LaxLogic.LaxFormula.map`, `LaxLogic.LaxFormula.bind`: syntax of implicational lax logic, formula size, variable renaming, and simultaneous substitution.
- `LaxLogic.JudgmentKind`, `LaxLogic.LaxCtx`, `LaxLogic.Derives`, `LaxLogic.Derives.hyp_head`: truth and lax judgment kinds, contexts, and Pfenning–Davies judgmental natural deduction.
- `LaxLogic.Derives.mono`, `LaxLogic.Derives.perm`, `LaxLogic.Derives.exchange`, `LaxLogic.Derives.weaken`, `LaxLogic.Derives.contract`, `LaxLogic.Derives.subst_true`, `LaxLogic.Derives.subst_true_lax`, `LaxLogic.Derives.subst_lax`, `LaxLogic.Derives.map`, `LaxLogic.Derives.bind`: structural rules, substitution principles, and functoriality.
- `LaxLogic.Derives.lax_true_iff_laxJ`, `LaxLogic.Derives.imp_true_iff`, `LaxLogic.Derives.lax_return`, `LaxLogic.Derives.lax_join`, `LaxLogic.Derives.lax_fmap`, `LaxLogic.Derives.lax_bind`, `LaxLogic.Derives.lax_ap`, `LaxLogic.Derives.imp_lax_iff`: judgmental inversion equivalences and the Fairtlough–Mendler modal principles.
- `LaxLogic.closedNucleus`, `LaxLogic.openNucleus`, `LaxLogic.LaxFormula.eval`, `LaxLogic.LaxCtx.evalInf`, `LaxLogic.JudgmentKind.eval`, `LaxLogic.Derives.sound_nucleus`, `LaxLogic.not_derives_empty_atom`, `LaxLogic.not_derives_lax_imp_self`, `LaxLogic.not_derives_lax_imp_self_lax`, `LaxLogic.not_derives_imp_lax_to_lax_imp`: closed and open Heyting nuclei, algebraic valuation semantics, soundness, and `Fin 3` non-collapse and independence benchmarks.

**Literature-linked results**

- *theorem, close match* — Defines implicational lax formulas with unary modality, judgmental natural deduction over truth and lax judgments, closed and open nuclei on Heyting algebras, and algebraic nucleus evaluation. (8 declarations; Macnab 1981; Vickers 1989; Mac Lane & Moerdijk 1992)
- *theorem, close match* — Proves the three judgmental substitution principles, modal return/join/functorial/Kleisli laws for the lax modality, soundness in Heyting nuclei, and Fin 3 nucleus countermodels separating lax truth from categorical truth. (13 declarations; Macnab 1981; Mac Lane & Moerdijk 1992)

**Sources**: [Macnab 1981](https://doi.org/10.1007/bf02483860), *Modal operators on Heyting algebras*; [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*; Vickers 1989, *Topology via Logic*


### Intuitionistic Propositional Syntax, Deductive Calculus, and Lindenbaum–Tarski Completeness

`PaperLib.Logic.Intuitionistic.Lindenbaum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Intuitionistic/Lindenbaum.lean) · 183 public theorems · 27 definitions · 1,209 lines

Intuitionistic propositional syntax (`IntFormula`), substitution, Heyting valuation semantics, intuitionistic and classical Hilbert calculi (`IntProvable`, `ClassicIntProvable`), syntactic compactness, `Fin 3` separation of excluded middle and double-negation elimination, and Lindenbaum–Tarski Heyting/Boolean quotient completeness (`IntLindenbaum`, `ClassicLindenbaum`) over an arbitrary universe-polymorphic propositional variable carrier `P : Type u`.

**Main declarations**

- `IntFormula`, `IntFormula.impDepth`, `IntFormula.varList`, `IntFormula.varSet`, `IntFormula.ImmediateSubformula`, `IntFormula.IsSubformula`, `IntFormula.map`, `IntFormula.mapEquiv`, `IntFormula.bind`.
- `IntFormula.eval`, `HeytingHomClass.map_intFormula_eval`, `IntFormula.eval_equiv_heytingAlgebra`, `IntFormula.ModelsTheory`, `IntFormula.HeytingEntails`.
- `IntProvable`, `ClassicIntProvable.dneSet`, `ClassicIntProvable`, `IntProvable.insert_iff`, `ClassicIntProvable.insert_iff`, `IntProvable.iff_exists_finset_subset`, `ClassicIntProvable.iff_exists_finset_subset`.
- `intLindenbaumSetoid`, `IntLindenbaum`, `IntLindenbaum.lift`, `IntLindenbaum.homEquiv`, `IntLindenbaum.freeHomEquiv`, `IntProvable.iff_forall_eval_eq_top`, `IntProvable.iff_forall_eval_eq_top_ulift`.
- `classicLindenbaumSetoid`, `ClassicLindenbaum`, `ClassicIntProvable.iff_forall_eval_eq_top`.

**Literature-linked results**

- *theorem, exact match* — Defines intuitionistic propositional formulas, Heyting valuation semantics, intuitionistic and classical Hilbert provability, and the universal Lindenbaum-Tarski Heyting and Boolean quotient algebras. (16 declarations; Rasiowa & Sikorski 1963; Troelstra & van Dalen 1988; van Dalen 1980)
- *theorem, exact match* — Proves the deduction and compactness theorems, Fin 3 refutation of excluded middle and double-negation elimination in IPC, and strong algebraic completeness of IPC over Heyting algebras and CPC over Boolean algebras. (11 declarations; Rasiowa & Sikorski 1963; Troelstra & van Dalen 1988; van Dalen 1980)

**Sources**: [Rasiowa & Sikorski 1963](https://openalex.org/W1480405493), *The mathematics of metamathematics*; [Troelstra & van Dalen 1988](https://doi.org/10.1016/s0049-237x(09)x7019-9), *Constructivism in Mathematics - An Introduction*; [van Dalen 1980](https://doi.org/10.1007/978-1-4471-4558-5), *Logic and Structure*; [Esakia 2019](https://doi.org/10.1007/978-3-030-12096-2), *Heyting Algebras*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Intuitionistic Modal Syntax, Positivity, Substitution, and Binary Length Bounds

`PaperLib.Logic.Intuitionistic.Modal.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Intuitionistic/Modal/Basic.lean) · 295 public theorems · 24 definitions · 1,261 lines

Foundational syntactic infrastructure for propositional intuitionistic modal logic over an arbitrary universe-polymorphic propositional variable carrier `P : Type u`:

- Primitive inductive syntax `IntModalFormula P` (`var`, `bot`, `and`, `or`, `imp`, `dia`, `box`) with derived connectives (`top`, `neg`, `biimp`), decidable equality, and nontriviality.
- Positivity predicate `IntModalFormula.IsPositive` (absence of `bot` occurrences) with a computable decision procedure (`instDecidablePredIsPositive`), finite conjunctions and disjunctions (`conjList`, `disjList`), and iterated/bounded modal prefixes (`diaIter`, `boxIter`, `diaLe`, `boxLe`).
- Modal nesting depth (`modalDepth`), occurring variable lists, sets, and finsets (`varList`, `varSet`, `vars`), and the reflexive-transitive subformula relation (`ImmediateSubformula`, `IsSubformula`) with monotonicity of depth, variable sets, and positivity.
- Functorial variable renaming (`map`, `mapEquiv`), monadic simultaneous substitution (`bind`), single-variable substitution (`subst`), and positive falsum replacement (`substBot`).
- Structural AST size (`astSize`), binary-encoded variable symbol length (`symbolLength`), and substitution and falsum-replacement length bounds (`symbolLength_bind_le`, `symbolLength_substBot_le`).

**Main definitions**

- `PaperLib.IntuitionisticModal.IntModalFormula`, `PaperLib.IntuitionisticModal.IntModalFormula.top`, `PaperLib.IntuitionisticModal.IntModalFormula.neg`, `PaperLib.IntuitionisticModal.IntModalFormula.biimp`, `PaperLib.IntuitionisticModal.IntModalFormula.IsPositive`, `PaperLib.IntuitionisticModal.IntModalFormula.instDecidablePredIsPositive`.
- `PaperLib.IntuitionisticModal.IntModalFormula.conjList`, `PaperLib.IntuitionisticModal.IntModalFormula.disjList`, `PaperLib.IntuitionisticModal.IntModalFormula.diaIter`, `PaperLib.IntuitionisticModal.IntModalFormula.boxIter`, `PaperLib.IntuitionisticModal.IntModalFormula.diaLe`, `PaperLib.IntuitionisticModal.IntModalFormula.boxLe`.
- `PaperLib.IntuitionisticModal.IntModalFormula.modalDepth`, `PaperLib.IntuitionisticModal.IntModalFormula.varList`, `PaperLib.IntuitionisticModal.IntModalFormula.varSet`, `PaperLib.IntuitionisticModal.IntModalFormula.vars`, `PaperLib.IntuitionisticModal.IntModalFormula.ImmediateSubformula`, `PaperLib.IntuitionisticModal.IntModalFormula.IsSubformula`.
- `PaperLib.IntuitionisticModal.IntModalFormula.map`, `PaperLib.IntuitionisticModal.IntModalFormula.mapEquiv`, `PaperLib.IntuitionisticModal.IntModalFormula.bind`, `PaperLib.IntuitionisticModal.IntModalFormula.subst`, `PaperLib.IntuitionisticModal.IntModalFormula.substBot`.
- `PaperLib.IntuitionisticModal.IntModalFormula.astSize`, `PaperLib.IntuitionisticModal.IntModalFormula.symbolLength`.

**Main results**

- `PaperLib.IntuitionisticModal.IntModalFormula.bot_ne_top`, `PaperLib.IntuitionisticModal.IntModalFormula.isPositive_conjList`, `PaperLib.IntuitionisticModal.IntModalFormula.isPositive_disjList`, `PaperLib.IntuitionisticModal.IntModalFormula.mem_varList_iff`, `PaperLib.IntuitionisticModal.IntModalFormula.mem_vars_iff`, `PaperLib.IntuitionisticModal.IntModalFormula.IsSubformula.isPositive`.
- `PaperLib.IntuitionisticModal.IntModalFormula.symbolLength_pos`, `PaperLib.IntuitionisticModal.IntModalFormula.two_le_symbolLength_var`, `PaperLib.IntuitionisticModal.IntModalFormula.symbolLength_bind_le`, `PaperLib.IntuitionisticModal.IntModalFormula.symbolLength_substBot_le`.
- Non-vacuity witnesses: `PaperLib.IntuitionisticModal.IntModalFormula.exists_isPositive`, `PaperLib.IntuitionisticModal.IntModalFormula.exists_not_isPositive`, `PaperLib.IntuitionisticModal.IntModalFormula.exists_isSubformula_ne`.

**Literature-linked results**

- *theorem, close match* — Defines intuitionistic modal formulas, positivity, positivity-preserving list conjunctions/disjunctions, iterated and bounded modalities, monadic substitution, falsum replacement, and AST/binary-encoded length measures. (17 declarations; Ono 1977; Wolter & Zakharyaschev 1999; Wijesekera 1990)
- *theorem, close match* — Proves positivity preservation under nonempty list connectives and falsum replacement, monadic substitution laws, and polynomial symbol-length bounds for bounded modal prefixes and substitutions. (10 declarations; Wolter & Zakharyaschev 1999; Ono 1977)

**Sources**: [Ono 1977](https://doi.org/10.2977/prims/1195189604), *On Some Intuitionistic Modal Logics*; [Wolter & Zakharyaschev 1999](https://doi.org/10.1007/978-94-017-2109-7_17), *Intuitionistic Modal Logic*; [Font 1986](https://doi.org/10.1305/ndjfl/1093636766), *Modality and possibility in some intuitionistic modal logics.*; [Wijesekera 1990](https://doi.org/10.1016/0168-0072(90)90059-b), *Constructive modal logics I*


### Diamond-Free Fragments and Conservativity over $\mathsf{CK}_{\Box}$

`PaperLib.Logic.Intuitionistic.Modal.DiamondFree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Intuitionistic/Modal/DiamondFree.lean) · 32 public theorems · 7 definitions · 467 lines

Axiomatic extensions $\mathsf{CK}_{\Box} \oplus \mathrm{Ax}_{\Box}$ of the box-only intuitionistic modal calculus (`CKBoxExtDerives`), inclusion and coincidence of diamond-free fragments (`IntModalFormula.DiamondFreeFragmentSub`, `IntModalFormula.SameDiamondFreeFragment`), conservative extensions over $\mathsf{CK}_{\Box}$ (`IntModalFormula.IsConservativeOverCKBox`), equivalence of consecution-level and theorem-level agreement on $\mathcal{L}_{\Box}(P)$, and finite axiomatizability of diamond-free fragments (`IntModalFormula.HasFinAxiomatizableBoxFragment`) under standard Lean axioms.

**Main definitions**

- `PaperLib.IntuitionisticModal.IntBoxFormula.substClosure`, `PaperLib.IntuitionisticModal.IntBoxFormula.IsSubstClosed`.
- `PaperLib.IntuitionisticModal.CKBoxExtDerives`.
- `PaperLib.IntuitionisticModal.IntModalFormula.DiamondFreeFragmentSub`, `PaperLib.IntuitionisticModal.IntModalFormula.SameDiamondFreeFragment`, `PaperLib.IntuitionisticModal.IntModalFormula.IsConservativeOverCKBox`, `PaperLib.IntuitionisticModal.IntModalFormula.HasFinAxiomatizableBoxFragment`.

**Main results**

- `PaperLib.IntuitionisticModal.IntBoxFormula.toIntModalFormula_mem_substClosure`, `PaperLib.IntuitionisticModal.IntBoxFormula.isSubstClosed_substClosure`.
- `PaperLib.IntuitionisticModal.CKBoxExtDerives.iff_exists_finset_subset`, `PaperLib.IntuitionisticModal.CKBoxExtDerives.insert_iff`, `PaperLib.IntuitionisticModal.CKBoxExtDerives.empty_iff`, `PaperLib.IntuitionisticModal.CKBoxExtDerives.toIntModalFormula`.
- `PaperLib.IntuitionisticModal.IntModalFormula.diamondFreeFragmentSub_iff_empty`, `PaperLib.IntuitionisticModal.IntModalFormula.sameDiamondFreeFragment_iff_empty`, `PaperLib.IntuitionisticModal.IntModalFormula.isConservativeOverCKBox_iff_empty`, `PaperLib.IntuitionisticModal.IntModalFormula.isConservativeOverCKBox_empty`, `PaperLib.IntuitionisticModal.IntModalFormula.IsConservativeOverCKBox.mono`, and `IntModalFormula.IsConservativeOverCKBox.hasFinAxiomatizableBoxFragment` (in `PaperLib.IntuitionisticModal`).

**Literature-linked results**

- *theorem, close match* — Defines axiomatic extensions CK_Box + Ax_Box of the diamond-free constructive modal calculus together with inclusion, coincidence, conservativity, and finite axiomatizability predicates on diamond-free fragments. (7 declarations; Wijesekera 1990; Wolter & Zakharyaschev 1999; Font 1986)
- *theorem, close match* — Proves deduction-detachment and compactness for CK_Box + Ax_Box, equivalence of consecution-level and theorem-level agreement on diamond-free fragments, conservativity of CK over CK_Box, and downward closure of conservativity. (9 declarations; Wijesekera 1990; Wolter & Zakharyaschev 1999; Font 1986)

**Sources**: [Wijesekera 1990](https://doi.org/10.1016/0168-0072(90)90059-b), *Constructive modal logics I*; [Wolter & Zakharyaschev 1999](https://doi.org/10.1007/978-94-017-2109-7_17), *Intuitionistic Modal Logic*; [Ono 1977](https://doi.org/10.2977/prims/1195189604), *On Some Intuitionistic Modal Logics*; [Font 1986](https://doi.org/10.1305/ndjfl/1093636766), *Modality and possibility in some intuitionistic modal logics.*


### Birelational Fischer Servi and MIPC Kripke Semantics

`PaperLib.Logic.Intuitionistic.Modal.Kripke` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Intuitionistic/Modal/Kripke.lean) · 113 public theorems · 18 definitions · 1,038 lines

Birelational domain-indexed Kripke semantics for intuitionistic modal logics $\mathbf{FS}$ (Fischer Servi) and $\mathbf{MIPC}$ (monadic intuitionistic predicate / Prior–Bull modal logic) over an arbitrary universe-polymorphic propositional variable carrier `P : Type u`:

- **Fischer Servi frames and $\mathbf{MIPC}$ frames**: `PaperLib.IntuitionisticModal.FSFrame W Δ` pairing a nonempty intuitionistic world poset `W` with monotone nonempty domains `domain : W → Set Δ` and a monotone accessibility relation `rel : W → Δ → Δ → Prop` supported in `domain w × domain w`, together with the total domain-relation specialization `PaperLib.IntuitionisticModal.FSFrame.IsMIPC`.
- **Persistent valuations**: `PaperLib.IntuitionisticModal.FSValuation F P` assigning monotone truth subsets `val w p ⊆ F.domain w`, with renaming precomposition (`PaperLib.IntuitionisticModal.FSValuation.comp`), pointwise update (`PaperLib.IntuitionisticModal.FSValuation.update`), and substitution pullback (`PaperLib.IntuitionisticModal.FSValuation.ofBind`).
- **Birelational forcing and modal iterations**: `PaperLib.IntuitionisticModal.IntModalFormula.Forces`, persistence along the world poset (`PaperLib.IntuitionisticModal.IntModalFormula.Forces.mono`), variable congruence (`PaperLib.IntuitionisticModal.IntModalFormula.forces_congr`), renaming (`PaperLib.IntuitionisticModal.IntModalFormula.forces_map`), substitution (`PaperLib.IntuitionisticModal.IntModalFormula.forces_ofBind_iff`, `PaperLib.IntuitionisticModal.IntModalFormula.forces_bind`, `PaperLib.IntuitionisticModal.IntModalFormula.forces_subst`), relational composition powers (`PaperLib.IntuitionisticModal.relPow`), and exact semantic characterizations of `diaIter`, `boxIter`, `diaLe`, and `boxLe`.
- **Validity and semantic logics**: model validity (`PaperLib.IntuitionisticModal.IntModalFormula.ValidInModel`), frame validity (`PaperLib.IntuitionisticModal.FSFrame.Valid`), normal and Fischer Servi validity principles, the semantic logics `PaperLib.IntuitionisticModal.fsLogic` and `PaperLib.IntuitionisticModal.mipcLogic` closed under modus ponens, necessitation, renaming, simultaneous substitution, and single-variable substitution, and strict separation `fsLogic P ⊂ mipcLogic P` witnessed by `◇⊤`, together with non-validity of excluded middle in `mipcLogic`.

**Main definitions**

- `PaperLib.IntuitionisticModal.FSFrame`, `PaperLib.IntuitionisticModal.FSFrame.IsMIPC`, `PaperLib.IntuitionisticModal.FSFrame.ofTotalMIPC`.
- `PaperLib.IntuitionisticModal.FSValuation`, `PaperLib.IntuitionisticModal.FSValuation.empty`, `PaperLib.IntuitionisticModal.FSValuation.univ`, `PaperLib.IntuitionisticModal.FSValuation.comp`, `PaperLib.IntuitionisticModal.FSValuation.update`, `PaperLib.IntuitionisticModal.FSValuation.ofBind`, `PaperLib.IntuitionisticModal.FSValuation.updateFormula`.
- `PaperLib.IntuitionisticModal.IntModalFormula.Forces`, `PaperLib.IntuitionisticModal.relPow`.
- `PaperLib.IntuitionisticModal.IntModalFormula.ValidInModel`, `PaperLib.IntuitionisticModal.FSFrame.Valid`, `PaperLib.IntuitionisticModal.fsLogic`, `PaperLib.IntuitionisticModal.mipcLogic`.

**Main results**

- `PaperLib.IntuitionisticModal.FSFrame.IsMIPC.rel_iff`, `PaperLib.IntuitionisticModal.FSFrame.exists_nontrivial_isMIPC`, `PaperLib.IntuitionisticModal.FSFrame.exists_nontrivial_not_isMIPC`.
- `PaperLib.IntuitionisticModal.IntModalFormula.Forces.mono`, `PaperLib.IntuitionisticModal.IntModalFormula.forces_congr`, `PaperLib.IntuitionisticModal.IntModalFormula.forces_map`, `PaperLib.IntuitionisticModal.IntModalFormula.forces_ofBind_iff`, `PaperLib.IntuitionisticModal.IntModalFormula.forces_bind`, `PaperLib.IntuitionisticModal.IntModalFormula.forces_subst`.
- `PaperLib.IntuitionisticModal.relPow_mono`, `PaperLib.IntuitionisticModal.relPow_add`, `PaperLib.IntuitionisticModal.FSFrame.relPow_mono`, `PaperLib.IntuitionisticModal.IntModalFormula.forces_diaIter_iff`, `PaperLib.IntuitionisticModal.IntModalFormula.forces_boxIter_iff`, `PaperLib.IntuitionisticModal.IntModalFormula.forces_diaLe_iff`, `PaperLib.IntuitionisticModal.IntModalFormula.forces_boxLe_iff`.
- `PaperLib.IntuitionisticModal.FSFrame.Valid.k_box`, `PaperLib.IntuitionisticModal.FSFrame.Valid.k_dia`, `PaperLib.IntuitionisticModal.FSFrame.Valid.fs_dia_imp`, `PaperLib.IntuitionisticModal.FSFrame.Valid.fs_imp_box`, `PaperLib.IntuitionisticModal.FSFrame.IsMIPC.valid_dia_top`, `PaperLib.IntuitionisticModal.FSFrame.IsMIPC.valid_t_box`, `PaperLib.IntuitionisticModal.FSFrame.IsMIPC.valid_t_dia`, `PaperLib.IntuitionisticModal.FSFrame.IsMIPC.valid_five_dia`, `PaperLib.IntuitionisticModal.FSFrame.IsMIPC.valid_five_box`.
- `PaperLib.IntuitionisticModal.fsLogic_subset_mipcLogic`, `PaperLib.IntuitionisticModal.fsLogic.mp`, `PaperLib.IntuitionisticModal.fsLogic.box`, `PaperLib.IntuitionisticModal.fsLogic.bind`, `PaperLib.IntuitionisticModal.fsLogic.subst`, `PaperLib.IntuitionisticModal.mipcLogic.mp`, `PaperLib.IntuitionisticModal.mipcLogic.box`, `PaperLib.IntuitionisticModal.mipcLogic.bind`, `PaperLib.IntuitionisticModal.mipcLogic.subst`.
- `PaperLib.IntuitionisticModal.bot_imp_mem_fsLogic`, `PaperLib.IntuitionisticModal.bot_not_mem_mipcLogic`, `PaperLib.IntuitionisticModal.em_not_mem_mipcLogic`, `PaperLib.IntuitionisticModal.dia_top_mem_mipcLogic`, `PaperLib.IntuitionisticModal.dia_top_not_mem_fsLogic`, `PaperLib.IntuitionisticModal.fsLogic_ssubset_mipcLogic`.

**Literature-linked results**

- *theorem, exact match* — Defines domain-indexed birelational Fischer Servi frames, total-relation MIPC frames, persistent valuations, birelational forcing, and the semantic logics FS and MIPC. (10 declarations; Wolter & Zakharyaschev 1999; Ono 1977; Bull 1997)
- *theorem, exact match* — Proves intuitionistic persistence, substitution and iterated-modality forcing characterizations, validity of Fischer Servi interaction axioms and S5-like MIPC laws, and strict inclusion FS &lt; MIPC. (13 declarations; Wolter & Zakharyaschev 1999; Ono 1977; Bull 1997; Bezhanishvili 1998)

**Sources**: [Ono 1977](https://doi.org/10.2977/prims/1195189604), *On Some Intuitionistic Modal Logics*; [Wolter & Zakharyaschev 1999](https://doi.org/10.1007/978-94-017-2109-7_17), *Intuitionistic Modal Logic*; [Bull 1997](https://doi.org/10.2307/2269696), *MIPC as the formalisation of an intuitionist concept of modality*; [Bezhanishvili 1998](https://doi.org/10.1023/a:1005073905902), *Varieties of Monadic Heyting Algebras. Part I*


### Birelational Kripke Semantics and Soundness for Constructive Modal Logic

`PaperLib.Logic.Intuitionistic.Modal.Semantics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Intuitionistic/Modal/Semantics.lean) · 108 public theorems · 23 definitions · 981 lines

Birelational Kripke frames (`PaperLib.IntuitionisticModal.CKFrame`) with a maximal exploding world, persistent valuations (`PaperLib.IntuitionisticModal.CKValuation`), intuitionistic modal forcing (`PaperLib.IntuitionisticModal.IntModalFormula.CKForces`, `PaperLib.IntuitionisticModal.IntBoxFormula.CKForces`), semantic consequence (`PaperLib.IntuitionisticModal.IntModalFormula.CKEntails`), soundness of $\mathsf{CK} \oplus \mathrm{Ax}$ and $\mathsf{CK}_{\Box}$ (`PaperLib.IntuitionisticModal.CKDerives.sound`, `PaperLib.IntuitionisticModal.CKBoxDerives.sound`), standard Fischer Servi and forward-confluence frame conditions (`PaperLib.IntuitionisticModal.CKFrame.SatisfiesNdSuff`, `PaperLib.IntuitionisticModal.CKFrame.SatisfiesCdStrong`, `PaperLib.IntuitionisticModal.CKFrame.SatisfiesIdbWeak`), and nontrivial finite witnesses.

**Main definitions**

- `PaperLib.IntuitionisticModal.CKFrame`, `PaperLib.IntuitionisticModal.CKFrame.toPreorder`, `PaperLib.IntuitionisticModal.CKFrame.mapEquiv`, `PaperLib.IntuitionisticModal.CKFrame.ulift`.
- `PaperLib.IntuitionisticModal.CKValuation`, `PaperLib.IntuitionisticModal.CKValuation.constUniv`, `PaperLib.IntuitionisticModal.CKValuation.mapEquiv`, `PaperLib.IntuitionisticModal.CKValuation.ulift`, `PaperLib.IntuitionisticModal.CKValuation.preimage`, `PaperLib.IntuitionisticModal.CKValuation.subst`.
- `PaperLib.IntuitionisticModal.IntModalFormula.CKForces`, `PaperLib.IntuitionisticModal.IntBoxFormula.CKForces`, `PaperLib.IntuitionisticModal.IntModalFormula.ValidInConseq`, `PaperLib.IntuitionisticModal.IntModalFormula.ValidOnFrameConseq`, `PaperLib.IntuitionisticModal.IntModalFormula.ValidOnFrame`, `PaperLib.IntuitionisticModal.IntModalFormula.ValidOnFrameAxioms`, `PaperLib.IntuitionisticModal.IntModalFormula.CKEntails`.
- `PaperLib.IntuitionisticModal.CKFrame.SatisfiesNdSuff`, `PaperLib.IntuitionisticModal.CKFrame.SatisfiesCdStrong`, `PaperLib.IntuitionisticModal.CKFrame.SatisfiesIdbWeak`, `PaperLib.IntuitionisticModal.CKFrame.boolIKFrame`.

**Main results**

- `PaperLib.IntuitionisticModal.IntModalFormula.CKForces.mono`, `PaperLib.IntuitionisticModal.IntModalFormula.ckForces_expl`, `PaperLib.IntuitionisticModal.IntModalFormula.ckForces_bind`, `PaperLib.IntuitionisticModal.IntModalFormula.ckForces_map`, `PaperLib.IntuitionisticModal.IntModalFormula.ckForces_mapEquiv`, `PaperLib.IntuitionisticModal.IntModalFormula.ckForces_ulift`, `PaperLib.IntuitionisticModal.IntBoxFormula.ckForces_toIntModalFormula_iff`.
- `PaperLib.IntuitionisticModal.IntModalFormula.ValidOnFrame.bind`, `PaperLib.IntuitionisticModal.IntModalFormula.ValidOnFrame.of_mem_substClosure`, `PaperLib.IntuitionisticModal.CKDerives.ckForces_of_forall_ckForces`, `PaperLib.IntuitionisticModal.CKDerives.sound`, `PaperLib.IntuitionisticModal.CKDerives.sound_empty`, `PaperLib.IntuitionisticModal.CKBoxDerives.sound`.
- `PaperLib.IntuitionisticModal.CKFrame.SatisfiesNdSuff.validOnFrame_axNdFormula`, `PaperLib.IntuitionisticModal.CKFrame.SatisfiesCdStrong.validOnFrame_axCdSchema`, `PaperLib.IntuitionisticModal.CKFrame.SatisfiesCdStrong.validOnFrame_axWCDSchema`, `PaperLib.IntuitionisticModal.CKFrame.SatisfiesIdbWeak.validOnFrame_axIdbSchema_of_cdStrong`, `PaperLib.IntuitionisticModal.CKFrame.exists_nontrivial_ckFrame_ik_conditions`.

**Literature-linked results**

- *theorem, close match* — Defines birelational CK-frames with a maximal exploding world, persistent valuations, constructive modal Kripke forcing and semantic consequence, and forward/backward confluence frame conditions. (9 declarations; Wijesekera 1990; Arisaka, Das & Straßburger 2015; Wolter & Zakharyaschev 1999)
- *theorem, close match* — Proves Kripke persistence, box-fragment forcing agreement, soundness of CK + Ax and CK_Box on birelational CK-frames, and validity of Nd, Cd, WCD, and Fischer Servi Idb schemas under relational confluence. (11 declarations; Wijesekera 1990; Wolter & Zakharyaschev 1999)

**Sources**: [Wijesekera 1990](https://doi.org/10.1016/0168-0072(90)90059-b), *Constructive modal logics I*; [Arisaka, Das & Straßburger 2015](https://doi.org/10.2168/lmcs-11(3:7)2015), *On Nested Sequents for Constructive Modal Logics*; [Wolter & Zakharyaschev 1999](https://doi.org/10.1007/978-94-017-2109-7_17), *Intuitionistic Modal Logic*; [Ono 1977](https://doi.org/10.2977/prims/1195189604), *On Some Intuitionistic Modal Logics*


### Intuitionistic Modal Calculi, Diamond Erasure, and Prime Theories

`PaperLib.Logic.Intuitionistic.Modal.Syntax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Intuitionistic/Modal/Syntax.lean) · 204 public theorems · 35 definitions · 1,409 lines

Diamond-free fragment predicate (`IntModalFormula.IsDiamondFree`), box-only syntax (`IntBoxFormula`), substitution closure, diamond-to-falsum erasure (`IntModalFormula.eraseDiaBot`), generalized Hilbert calculi for $\mathsf{CK}$ (`CKDerives`) and $\mathsf{CK}_{\Box}$ (`CKBoxDerives`), admissible rules, syntactic conservativity over $\mathsf{CK}_{\Box}$, canonical modal axioms, and the Pair Lindenbaum Extension Lemma for prime theories (`PrimeTheory`), built on the shared formula carrier `IntModalFormula` from `PaperLib.Logic.Intuitionistic.Modal.Basic`.

**Main definitions**

- `PaperLib.IntuitionisticModal.IntModalFormula.IsDiamondFree`, `PaperLib.IntuitionisticModal.IntModalFormula.substClosure`, `PaperLib.IntuitionisticModal.IntModalFormula.IsSubstClosed`, `PaperLib.IntuitionisticModal.IntModalFormula.boxImage`, `PaperLib.IntuitionisticModal.IntModalFormula.boxPreimage`, `PaperLib.IntuitionisticModal.IntModalFormula.diaImage`, `PaperLib.IntuitionisticModal.IntModalFormula.diaPreimage`, `PaperLib.IntuitionisticModal.IntModalFormula.ofIntFormula`, `PaperLib.IntuitionisticModal.IntModalFormula.instEncodable`, `PaperLib.IntuitionisticModal.IntModalFormula.instCountable`.
- `PaperLib.IntuitionisticModal.IntBoxFormula`, `PaperLib.IntuitionisticModal.IntBoxFormula.toIntModalFormula`, `PaperLib.IntuitionisticModal.IntModalFormula.eraseDiaBot`.
- `PaperLib.IntuitionisticModal.CKBoxDerives`, `PaperLib.IntuitionisticModal.CKDerives`, `PaperLib.IntuitionisticModal.CKPairDerives`, `PaperLib.IntuitionisticModal.IntModalFormula.axNdFormula`, `PaperLib.IntuitionisticModal.IntModalFormula.axCdFormula`, `PaperLib.IntuitionisticModal.IntModalFormula.axIdbFormula`, `PaperLib.IntuitionisticModal.IntModalFormula.axNdbFormula`, `PaperLib.IntuitionisticModal.IntModalFormula.axWCDFormula`, `PaperLib.IntuitionisticModal.IntModalFormula.ckAxiomSet`, `PaperLib.IntuitionisticModal.PrimeTheory`, `PaperLib.IntuitionisticModal.PrimeTheory.topTheory`.

**Main results**

- `PaperLib.IntuitionisticModal.IntModalFormula.isDiamondFree_map`, `PaperLib.IntuitionisticModal.IntModalFormula.eraseDiaBot_toIntModalFormula`, `PaperLib.IntuitionisticModal.IntBoxFormula.mem_range_toIntModalFormula_iff`.
- `PaperLib.IntuitionisticModal.CKBoxDerives.of_forall_derives`, `PaperLib.IntuitionisticModal.CKBoxDerives.mono`, `PaperLib.IntuitionisticModal.CKBoxDerives.subst`, `PaperLib.IntuitionisticModal.CKBoxDerives.iff_exists_finset_subset`, `PaperLib.IntuitionisticModal.CKBoxDerives.insert_iff`, `PaperLib.IntuitionisticModal.CKBoxDerives.not_derives_empty_bot`.
- `PaperLib.IntuitionisticModal.CKDerives.of_forall_derives`, `PaperLib.IntuitionisticModal.CKDerives.mono`, `PaperLib.IntuitionisticModal.CKDerives.subst`, `PaperLib.IntuitionisticModal.CKDerives.iff_exists_finset_subset`, `PaperLib.IntuitionisticModal.CKDerives.insert_iff`, `PaperLib.IntuitionisticModal.CKDerives.box_image`, `PaperLib.IntuitionisticModal.CKDerives.eraseDiaBot_ckDerives_empty`, `PaperLib.IntuitionisticModal.CKDerives.ckDerives_empty_toIntModalFormula_iff`, `PaperLib.IntuitionisticModal.CKDerives.not_derives_empty_bot`.
- `PaperLib.IntuitionisticModal.CKDerives.exists_primeTheory_superset_not_pairDerives`, `PaperLib.IntuitionisticModal.CKDerives.exists_primeTheory_superset_not_derives`.

**Literature-linked results**

- *theorem, exact match* — Defines the diamond-free syntax IntBoxFormula, diamond-to-falsum erasure, generalized Hilbert calculi CK_Box and CK + Ax, canonical modal axioms (Nd, Cd, Idb, Ndb, WCD), and prime theories. (15 declarations; Wijesekera 1990; Arisaka, Das & Straßburger 2015; Wolter & Zakharyaschev 1999; Font 1986)
- *theorem, exact match* — Proves deduction-detachment, compactness, and context necessitation for CK + Ax, syntactic conservativity of CK over CK_Box via diamond-to-falsum erasure, consistency, and the Pair Lindenbaum Extension Lemma. (10 declarations; Wijesekera 1990; Wolter & Zakharyaschev 1999; Ono 1977)

**Sources**: [Wijesekera 1990](https://doi.org/10.1016/0168-0072(90)90059-b), *Constructive modal logics I*; [Arisaka, Das & Straßburger 2015](https://doi.org/10.2168/lmcs-11(3:7)2015), *On Nested Sequents for Constructive Modal Logics*; [Wolter & Zakharyaschev 1999](https://doi.org/10.1007/978-94-017-2109-7_17), *Intuitionistic Modal Logic*; [Ono 1977](https://doi.org/10.2977/prims/1195189604), *On Some Intuitionistic Modal Logics*; [Font 1986](https://doi.org/10.1305/ndjfl/1093636766), *Modality and possibility in some intuitionistic modal logics.*


### The Gödel–McKinsey–Tarski Modal Embedding of Intuitionistic Logic into $\mathbf{S4}$

`PaperLib.Logic.Intuitionistic.ModalEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Intuitionistic/ModalEmbedding.lean) · 58 public theorems · 4 definitions · 817 lines

Gödel–McKinsey–Tarski modal box translation from intuitionistic propositional logic (`IntFormula P`) into unimodal syntax (`UnimodalFormula P`) over `P : Type u`, and its algebraic, relational, and finite-model faithfulness across interior ($\mathbf{S4}$) modal algebras and reflexive-transitive Kripke frames, all proved unconditionally under standard Lean axioms:

1. **Syntactic Translation (`PaperLib.IntFormula.toModalFormula`)**: prefixes `UnimodalFormula.box` to atomic variables and implications while translating falsum, conjunction, and disjunction homomorphically via classical modal connectives, and injects `IntFormula P` into `UnimodalFormula P`.
2. **Algebraic Evaluation Identity in Interior Algebras**: in any interior algebra `A`, modal evaluation of `PaperLib.IntFormula.toModalFormula χ` under `v : P → A` lies in `ModalAlgebra.OpenElem A` and equals Heyting evaluation of `χ` under `PaperLib.ModalAlgebra.openValuation v : P → ModalAlgebra.OpenElem A`.
3. **Relational Kripke Forcing Identity on Preorders**: on any preorder `(W, ≤)` and valuation `U : P → Set W`, modal satisfaction of `PaperLib.IntFormula.toModalFormula χ` coincides with intuitionistic forcing under `PaperLib.Order.interiorKripkeValuation U : P → UpperSet W`, equating `UnimodalFormula.FrameValid` of `PaperLib.IntFormula.toModalFormula χ` with `IntFormula.KripkeValidOn W χ`.
4. **Full Faithfulness and Finite $\mathbf{S4}$ Completeness**: equivalences (`List.TFAE` and pairwise `iff`s) of `IntProvable Γ φ` with semantic consequence across interior algebras, preorders, and partial orders; empty-context completeness across finite partially ordered $\mathbf{S4}$ frames and finite interior algebras; and `Fin 2` separation of raw classical excluded middle from its $\Box$-translated counterpart.

**Main definitions**

- `PaperLib.UnimodalFormula.map`: functorial variable renaming on `UnimodalFormula`.
- `PaperLib.IntFormula.toModalFormula`: Gödel–McKinsey–Tarski box translation from `IntFormula P` to `UnimodalFormula P`.
- `PaperLib.ModalAlgebra.openValuation`: $\Box$-open valuation `P → ModalAlgebra.OpenElem A` induced by a modal valuation in an interior algebra.
- `PaperLib.Order.interiorKripkeValuation`: persistent interior Kripke valuation `P → UpperSet W` on a preorder.
- `PaperLib.KripkeFrame.ComplexAlgebra.instFinite`: finiteness of the full complex algebra over a finite Kripke frame.

**Main results**

- `PaperLib.UnimodalFormula.map_id`, `PaperLib.UnimodalFormula.map_comp`, `PaperLib.UnimodalFormula.evalModalAlgebra_map`, `PaperLib.UnimodalFormula.satisfies_map`: functoriality and semantic naturality of variable renaming on `UnimodalFormula`.
- `PaperLib.IntFormula.toModalFormula_map`, `PaperLib.IntFormula.toModalFormula_injective`: naturality and syntactic injectivity of the Gödel–McKinsey–Tarski translation.
- `PaperLib.IntFormula.evalModalAlgebra_toModalFormula`, `PaperLib.IntFormula.isOpenElem_evalModalAlgebra_toModalFormula`, `PaperLib.IntFormula.toOpenElem_evalModalAlgebra_toModalFormula`, `PaperLib.IntFormula.evalModalAlgebra_toModalFormula_eq_top_iff`: algebraic evaluation identity in interior algebras.
- `PaperLib.IntFormula.satisfies_toModalFormula_iff`, `PaperLib.IntFormula.truthSet_toModalFormula`, `PaperLib.IntFormula.frameValid_toModalFormula_iff`: relational Kripke forcing and frame-validity bridge on preorders.
- `PaperLib.IntProvable.goedel_mckinsey_tarski_tfae`, `PaperLib.IntProvable.iff_forall_interiorAlgebra_evalModalAlgebra_eq_top`, `PaperLib.IntProvable.iff_forall_preorder_satisfies_toModalFormula`, `PaperLib.IntProvable.iff_forall_partialOrder_satisfies_toModalFormula`: strong faithfulness over an arbitrary intuitionistic theory `Γ`.
- `PaperLib.IntProvable.empty_iff_forall_finite_poset_frameValid_toModalFormula_univ`, `PaperLib.IntProvable.empty_iff_forall_finite_poset_frameValid_toModalFormula`, `PaperLib.IntProvable.empty_iff_forall_finite_interiorAlgebra_evalModalAlgebra_eq_top_univ`, `PaperLib.IntProvable.empty_iff_forall_finite_interiorAlgebra_evalModalAlgebra_eq_top`, `PaperLib.IntProvable.empty_goedel_mckinsey_tarski_tfae`, `PaperLib.UnimodalFormula.frameValid_em`, `PaperLib.IntFormula.not_frameValid_toModalFormula_em_fin2`, `PaperLib.IntFormula.exists_nontrivial_s4_frameValid_and_not_frameValid_toModalFormula`: finite $\mathbf{S4}$ frame and finite interior algebra completeness and `Fin 2` separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Defines the Godel-McKinsey-Tarski modal translation prefixing Box to atoms and implications alongside open-element and interior-upset valuation bridges. (4 declarations; McKinsey & Tarski 1948; Rasiowa & Sikorski 1963)
- *theorem, exact match* — Proves algebraic evaluation and Kripke forcing identities for the modal translation and full faithfulness of IPC across interior S4 modal algebras, preorders, partial orders, and finite poset frames. (12 declarations; McKinsey & Tarski 1948; Rasiowa & Sikorski 1963; Esakia 2019)

**Sources**: [McKinsey & Tarski 1948](https://doi.org/10.2307/2268135), *Some theorems about the sentential calculi of Lewis and Heyting*; [Rasiowa & Sikorski 1963](https://openalex.org/W1480405493), *The mathematics of metamathematics*; [Esakia 2019](https://doi.org/10.1007/978-3-030-12096-2), *Heyting Algebras*; [Blackburn, de Rijke & Venema 2001](https://doi.org/10.1017/cbo9781107050884), *Modal Logic*


### Strong and Global Kripke Completeness of First-Order Intuitionistic Predicate Logic (`∀INT`)

`PaperLib.Logic.Intuitionistic.Predicate.Completeness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Intuitionistic/Predicate/Completeness.lean) · 25 public theorems · 13 definitions · 1,499 lines

Establishes strong Kripke completeness and empty-context global Kripke completeness of first-order intuitionistic predicate logic (`∀INT`) over expanding-domain Kripke models on preorders, for an arbitrary first-order language `L : FirstOrder.Language.{u, v}` and an arbitrary (possibly empty, finite, or uncountable) free-variable type `V : Type u'` under standard Lean axioms:

1. **Open-Assumption `∀INT` Derivability and Prime Avoiding Extensions**: finite-conjunction open entailment `OpenDerivableIPC`, avoiding/deductively-closed/prime/`∃`-witnessed theories, open deduction (`openDerivableIPC_insert_iff`), and Zorn's-lemma prime avoiding extension (`exists_prime_avoiding_extension`).
2. **Polish-Prefix Cardinality Bounds and `ω`-Stage Henkin Saturation**: formula prefix injectivity over the layered witness tower (`VarTower L V k`, `LayerSubset L V k m`), conservativity retraction (`openDerivableIPC_relabel_inj`), and `ω`-stage Zorn–Henkin prime saturation (`henkin_extend_ipc`).
3. **Canonical Expanding-Domain Intuitionistic Term Kripke Model**: `CanonicalIntWorld`, `canonicalIntKripkeCarrier`, `IsIntKripke` validity, implication and universal witness lemmas (`canonical_imp_successor`, `canonical_all_successor`), and the truth lemma (`canonicalInt_truth_lemma`).
4. **Strong and Global Completeness**: `openDerivableIPC_iff_kripkeEntailsIPC`, `provable_iff_validInKripke`, and `intFOProvable_iff_validInKripke`.

**Main definitions**

- `PaperLib.IntuitionisticPredicate.OpenDerivableIPC`, `IsAvoiding`, `IsDeductivelyClosed`, `IsPrime`, `IsExistsWitnessed`, `KripkeEntailsIPC`
- `PaperLib.IntuitionisticPredicate.CanonicalIntWorld`, `canonicalIntKripkeCarrier`

**Main results**

- `PaperLib.IntuitionisticPredicate.openDerivableIPC_insert_iff`, `PaperLib.IntuitionisticPredicate.exists_prime_avoiding_extension`, `PaperLib.IntuitionisticPredicate.henkin_extend_ipc`
- `PaperLib.IntuitionisticPredicate.canonical_imp_successor`, `PaperLib.IntuitionisticPredicate.canonical_all_successor`, `PaperLib.IntuitionisticPredicate.canonicalInt_truth_lemma`
- `PaperLib.IntuitionisticPredicate.openDerivableIPC_iff_kripkeEntailsIPC`, `PaperLib.IntuitionisticPredicate.provable_iff_validInKripke`, `PaperLib.IntuitionisticPredicate.intFOProvable_iff_validInKripke`

**Literature-linked results**

- *theorem, exact match* — Open-assumption intuitionistic derivability, prime avoiding theories, existential witnessing, and the canonical intuitionistic Kripke term model. (8 declarations; Thomason 1968; Troelstra & van Dalen 1988)
- *theorem, exact match* — Prime avoiding extension, omega-stage Henkin saturation, implication/universal successor lemmas, canonical truth lemma, and strong/global Kripke completeness of first-order intuitionistic logic. (9 declarations; Thomason 1968; Troelstra & van Dalen 1988; Gabbay, Shehtman & Skvortsov 2009)

**Sources**: [Thomason 1968](https://doi.org/10.2307/2270047), *On the strong semantical completeness of the intuitionistic predicate calculus*; [Troelstra & van Dalen 1988](https://doi.org/10.1016/s0049-237x(09)x7019-9), *Constructivism in Mathematics - An Introduction*; [Gabbay, Shehtman & Skvortsov 2009](https://openalex.org/W641016999), *Quantification in Nonclassical Logic*


### Bound-Variable Permutation, Abstraction Generalization, and Variable Conservativity for `∀INT`

`PaperLib.Logic.Intuitionistic.Predicate.Completeness.Conservativity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Intuitionistic/Predicate/Completeness/Conservativity.lean) · 19 public theorems · 9 definitions · 1,497 lines

Establishes simultaneous bound-variable substitution admissibility (`provable_substBound_of_provable`), bound-variable permutation invariance (`provable_permBound`), vacuous-slot elimination (`provable_of_liftAt_one_zero`), depth-`m` abstraction generalization (`provable_abstractVar_all`), variable retraction along any injection (`provable_of_relabel_inj`), and arbitrary-type variable conservativity (`provable_of_relabel_inl`) for `IntBoundedFormula.Provable` over any language `L : FirstOrder.Language.{u, v}` under standard Lean axioms.

**Main definitions**

- `PaperLib.IntuitionisticPredicate.extendPerm`, `PaperLib.IntuitionisticPredicate.permBound`

**Main results**

- `PaperLib.IntuitionisticPredicate.provable_substBound_of_provable`, `provable_permBound`
- `PaperLib.IntuitionisticPredicate.provable_of_liftAt_one_zero`, `provable_abstractVar_all`
- `PaperLib.IntuitionisticPredicate.provable_of_relabel_inj`, `provable_of_relabel_inl`

**Literature-linked results**

- *theorem, exact match* — Bound-variable permutation, vacuous-slot elimination, depth-m abstraction generalization, infinite-supply retraction, and arbitrary-type variable extension conservativity for first-order intuitionistic predicate logic. (7 declarations; Gabbay, Shehtman & Skvortsov 2009; Thomason 1968)

**Sources**: [Gabbay, Shehtman & Skvortsov 2009](https://openalex.org/W641016999), *Quantification in Nonclassical Logic*; [Thomason 1968](https://doi.org/10.2307/2270047), *On the strong semantical completeness of the intuitionistic predicate calculus*


### Intuitionistic First-Order Hilbert Calculus

`PaperLib.Logic.Intuitionistic.Predicate.Hilbert` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Intuitionistic/Predicate/Hilbert.lean) · 82 public theorems · 12 definitions · 1,151 lines

Hilbert-style deductive calculus (`IntBoundedFormula.Provable`) for intuitionistic first-order logic over an arbitrary language `L : Language.{u, v}` and free-variable type `α : Type u'`, together with propositional combinators, propositional-tautology lifting (`IntFormula.provable_toFirstOrder`), syntactic compactness (`Provable.exists_finset_subset`), the closed-formula deduction theorem (`provable_imp_iff_provable_insert`, `provable_imp_of_finset_closed`), universal-closure equivalences (`provable_alls_iff`, `provable_univCloseList_iff`), `.alls`-closed canonical intermediate predicate schema sets (`linSchemas`, `cdSchemas`, `gdmSchemas`, `dneSchemas`) with `[Infinite α]` depth-`0` reductions, deductive provability predicates (`IntFOProvable`, `LinFOProvable`, `GdFOProvable`, `ClFOProvable`), and derived intermediate principles (Frobenius, generalized De Morgan, and classical double-negation elimination).

**Main declarations**

- `FirstOrder.Language.IntBoundedFormula.liftSentence`, `FirstOrder.Language.IntBoundedFormula.bigAnd`: lifting `0`-bound formulas past `n` bound quantifiers and finite-list conjunctions.
- `FirstOrder.Language.IntBoundedFormula.Provable`, `FirstOrder.Language.IntBoundedFormula.Provable.mono`, `FirstOrder.Language.IntBoundedFormula.Provable.of_forall_provable`, `FirstOrder.Language.IntBoundedFormula.Provable.exists_finset_subset`: intuitionistic first-order Hilbert provability, monotonicity, cut admissibility, and syntactic compactness.
- `FirstOrder.Language.IntBoundedFormula.Provable.imp_refl`, `FirstOrder.Language.IntBoundedFormula.Provable.imp_trans`, `FirstOrder.Language.IntBoundedFormula.Provable.top`, `FirstOrder.Language.IntBoundedFormula.Provable.and_intro`, `FirstOrder.Language.IntBoundedFormula.Provable.and_elim_left`, `FirstOrder.Language.IntBoundedFormula.Provable.and_elim_right`, `FirstOrder.Language.IntBoundedFormula.Provable.or_elim`, `FirstOrder.Language.IntBoundedFormula.Provable.or_imp_iff`, `FirstOrder.Language.IntBoundedFormula.Provable.imp_and_iff`, `FirstOrder.Language.IntBoundedFormula.Provable.and_imp_iff`, `FirstOrder.Language.IntBoundedFormula.Provable.liftSentence_of_provable`, `IntFormula.provable_toFirstOrder_of_intProvable`, `IntFormula.provable_toFirstOrder`: Hilbert combinators at arbitrary bound depth `n` and propositional embedding lifting.
- `FirstOrder.Language.IntBoundedFormula.provable_imp_liftSentence_of_insert`, `FirstOrder.Language.IntBoundedFormula.provable_imp_iff_provable_insert`, `FirstOrder.Language.IntBoundedFormula.provable_imp_of_finset_closed`, `FirstOrder.Language.IntBoundedFormula.provable_alls_iff`, `FirstOrder.Language.IntBoundedFormula.provable_univCloseList_iff`, `FirstOrder.Language.IntBoundedFormula.provable_all_openVar_imp`: closed-formula deduction theorem, finite-theory implication reduction, and universal-closure equivalences.
- `FirstOrder.Language.linSchemas`, `FirstOrder.Language.cdSchemas`, `FirstOrder.Language.gdmSchemas`, `FirstOrder.Language.dneSchemas`, `FirstOrder.Language.provable_linSchemas_of_depthZero`, `FirstOrder.Language.provable_cdSchemas_of_depthZero`, `FirstOrder.Language.provable_gdmSchemas_of_depthZero`, `FirstOrder.Language.provable_dneSchemas_of_depthZero`, `FirstOrder.Language.IntFOProvable`, `FirstOrder.Language.LinFOProvable`, `FirstOrder.Language.GdFOProvable`, `FirstOrder.Language.ClFOProvable`: `.alls`-closed intermediate and classical predicate axiom schemas, `[Infinite α]` depth-`0` reductions, and deductive provability predicates.
- `FirstOrder.Language.IntBoundedFormula.provable_frobenius`, `FirstOrder.Language.IntBoundedFormula.provable_gdmFormula_of_lin`, `FirstOrder.Language.IntBoundedFormula.provable_lin_of_gdm`, `FirstOrder.Language.IntBoundedFormula.provable_all_imp_substFree`, `FirstOrder.Language.IntBoundedFormula.provable_substFree_imp_ex`, `FirstOrder.Language.IntBoundedFormula.provable_cdFormulaVar_of_cd`: textbook quantifier and intermediate predicate derivations.

**Literature-linked results**

- *theorem, exact match* — Defines uniform bound-depth first-order intuitionistic Hilbert provability and universally closed schema sets for prelinear (LIN), constant-domain (CD), Godel-Dummett (GD = LIN + CD), and classical (DNE) predicate logics. (11 declarations; Gabbay, Shehtman & Skvortsov 2009; Troelstra & van Dalen 1988; Horn 1969)
- *theorem, exact match* — Proves cut admissibility, syntactic compactness, propositional tautology lifting, the closed-formula deduction theorem, universal-closure equivalences, the Frobenius quantifier law, and equivalence of LIN and GDM schemas. (9 declarations; Gabbay, Shehtman & Skvortsov 2009; Horn 1969; van Dalen 1980)

**Sources**: [Gabbay, Shehtman & Skvortsov 2009](https://openalex.org/W641016999), *Quantification in Nonclassical Logic*; [Troelstra & van Dalen 1988](https://doi.org/10.1016/s0049-237x(09)x7019-9), *Constructivism in Mathematics - An Introduction*; [van Dalen 1980](https://doi.org/10.1007/978-1-4471-4558-5), *Logic and Structure*; [Kleene 1952](https://openalex.org/W1483568252), *Introduction to Metamathematics*; [Horn 1969](https://doi.org/10.2307/2270905), *Logic with truth values in A linearly ordered heyting algebra*


### Intuitionistic First-Order Kripke Semantics

`PaperLib.Logic.Intuitionistic.Predicate.Kripke` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Intuitionistic/Predicate/Kripke.lean) · 65 public theorems · 19 definitions · 1,493 lines

Expanding-domain and constant-domain first-order intuitionistic Kripke models over a preorder frame `(W, ≤)` and an arbitrary first-order language `L : Language.{u, v}`, term realization, persistent Kripke forcing (`IntKripkeCarrier.Forces`), heredity (`Forces.mono`), substitution and abstraction lemmas, global validity (`IntKripkeCarrier.ValidInKripke`), soundness of `∀INT`, `∀INT + LIN`, `∀GD`, and `∀CL` (`Provable.validInKripke`, `IntFOProvable.validInKripke`, `LinFOProvable.validInKripke_of_isUpwardLinear`, `GdFOProvable.validInKripke_of_isUpwardLinear_of_isConstantDomain`, `ClFOProvable.validInKripke_of_symm`), and non-vacuous countermodel separations for `∀INT < ∀INT + LIN < ∀GD < ∀CL` and `∀INT + CD ⊉ ∀INT + LIN`.

**Main declarations**

- `FirstOrder.Language.IntKripkeCarrier`, `FirstOrder.Language.IsIntKripke`, `FirstOrder.Language.IsConstantDomain`: first-order intuitionistic Kripke carriers with expanding and constant domains.
- `FirstOrder.Language.IntKripkeCarrier.realizeTerm`, `FirstOrder.Language.IntKripkeCarrier.trans_realizeTerm`, `FirstOrder.Language.IntKripkeCarrier.realizeTerm_relabel`, `FirstOrder.Language.IntKripkeCarrier.realizeTerm_liftAt`, `FirstOrder.Language.IntKripkeCarrier.realizeTerm_subst`, `FirstOrder.Language.IntKripkeCarrier.realizeTerm_substBound`, `FirstOrder.Language.IntKripkeCarrier.realizeTerm_substIdx`: world-indexed term realization and functorial substitution laws.
- `FirstOrder.Language.IntKripkeCarrier.Forces`, `FirstOrder.Language.IntKripkeCarrier.Forces.mono`, `FirstOrder.Language.IntKripkeCarrier.forces_castLE`, `FirstOrder.Language.IntKripkeCarrier.forces_liftAt`, `FirstOrder.Language.IntKripkeCarrier.forces_relabel`, `FirstOrder.Language.IntKripkeCarrier.forces_subst`, `FirstOrder.Language.IntKripkeCarrier.forces_substFree`, `FirstOrder.Language.IntKripkeCarrier.forces_substBound`, `FirstOrder.Language.IntKripkeCarrier.forces_substIdx`, `FirstOrder.Language.IntKripkeCarrier.forces_substLast`, `FirstOrder.Language.IntKripkeCarrier.forces_openVar`, `FirstOrder.Language.IntKripkeCarrier.forces_abstractVar`, `IntFormula.forces_toFirstOrder_ici`, `IntFormula.forces_toFirstOrder`: persistent Kripke forcing, heredity, de Bruijn / free-variable substitution, abstraction, and propositional embedding bridge.
- `FirstOrder.Language.IntKripkeCarrier.ValidInKripke`, `FirstOrder.Language.IntKripkeCarrier.ValidInKripke.alls`, `FirstOrder.Language.IntBoundedFormula.Provable.validInKripke`, `FirstOrder.Language.IntFOProvable.validInKripke`, `FirstOrder.Language.validInKripke_linSchemas_of_isUpwardLinear`, `FirstOrder.Language.LinFOProvable.validInKripke_of_isUpwardLinear`, `FirstOrder.Language.validInKripke_cdFormula_of_isConstantDomain`, `FirstOrder.Language.validInKripke_cdSchemas_of_isConstantDomain`, `FirstOrder.Language.GdFOProvable.validInKripke_of_isUpwardLinear_of_isConstantDomain`, `FirstOrder.Language.validInKripke_dneSchemas_of_symm`, `FirstOrder.Language.ClFOProvable.validInKripke_of_symm`: global Kripke validity and soundness for intuitionistic, prelinear, Gödel–Dummett, and classical predicate logics.
- `FirstOrder.Language.cdCounterLang`, `FirstOrder.Language.cdCounterCarrier`, `FirstOrder.Language.not_linFOProvable_cdFormula`, `FirstOrder.Language.not_intFOProvable_cdFormula`, `FirstOrder.Language.gdFOProvable_cdFormula`, `FirstOrder.Language.forkCounterCarrier`, `FirstOrder.Language.not_provable_cdSchemas_dummett`, `FirstOrder.Language.not_intFOProvable_dummett`, `FirstOrder.Language.linFOProvable_dummett`, `FirstOrder.Language.dneCounterCarrier`, `FirstOrder.Language.not_gdFOProvable_dne`, `FirstOrder.Language.clFOProvable_dne`: concrete countermodel separations.

**Literature-linked results**

- *theorem, exact match* — Defines world-indexed expanding-domain first-order Kripke models with homomorphism transitions, surjective constant-domain Kripke models, term realization, and persistent first-order Kripke forcing. (6 declarations; Gabbay, Shehtman & Skvortsov 2009; Thomason 1968; Horn 1969)
- *theorem, exact match* — Proves Kripke heredity, soundness of first-order INT, INT+LIN, Horn's constant-domain upward-linear GD, and CL, and finite Kripke countermodels separating INT &lt; INT+LIN &lt; GD &lt; CL and INT+CD from LIN. (10 declarations; Gabbay, Shehtman & Skvortsov 2009; Horn 1969; Thomason 1968)

**Sources**: [Gabbay, Shehtman & Skvortsov 2009](https://openalex.org/W641016999), *Quantification in Nonclassical Logic*; [Troelstra & van Dalen 1988](https://doi.org/10.1016/s0049-237x(09)x7019-9), *Constructivism in Mathematics - An Introduction*; [van Dalen 1980](https://doi.org/10.1007/978-1-4471-4558-5), *Logic and Structure*; [Thomason 1968](https://doi.org/10.2307/2270047), *On the strong semantical completeness of the intuitionistic predicate calculus*; [Horn 1969](https://doi.org/10.2307/2270905), *Logic with truth values in A linearly ordered heyting algebra*


### Gödel–McKinsey–Tarski Modal Embedding of First-Order Intuitionistic Logic into $\mathbf{QS4}$

`PaperLib.Logic.Intuitionistic.Predicate.ModalEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Intuitionistic/Predicate/ModalEmbedding.lean) · 44 public theorems · 7 definitions · 1,035 lines

Formalizes the Gödel–McKinsey–Tarski modal box translation `gmt` from first-order intuitionistic bounded formulas (`L.IntBoundedFormula α n`) into quantified modal bounded formulas (`QuantifiedModal.BoundedFormula L α n`) over an arbitrary first-order language `L : FirstOrder.Language.{u, v}` and free-variable type `α : Type u'`, and proves full syntactic and semantic faithfulness (`⊢_QS4 g(φ) ↔ ⊢_∀INT φ`), all under standard Lean axioms:

1. **Syntactic Translation (`PaperLib.IntuitionisticPredicate.gmt`)**: prefixes `box` to atomic relations, implications, and universal quantifiers while mapping `falsum`, `and`, `or`, and `ex` homomorphically via classical modal connectives.
2. **Syntactic Naturality, Injectivity, and Conjunctions**: `freeVarFinset_gmt`, commutation with `castLE`, `liftAt`, `liftSentence`, `relabel`, `subst`, `substBound`, `substIdx`, `substLast`, `openVar`, and `abstractVar`, syntactic injectivity (`gmt_injective`), and finite conjunction bi-implication (`provable_gmt_bigAnd_biimp`).
3. **`QS4`-Persistence and Forward Translation**: `provableS4_gmt_imp_box` (`⊢_QS4 g(φ) → □g(φ)`), `provableS4_gmt_of_provable`, and `provableS4_gmt_of_empty`.
4. **Intuitionistic-to-`QS4` Kripke Bridge**: `toModalS4Carrier` turning an expanding-domain intuitionistic Kripke carrier into an expanding-domain `QS4` Kripke carrier (`IsQS4`) with the forcing-to-satisfaction identity `forces_iff_satisfies_toModalS4_gmt`.
5. **Full Faithfulness and Separation Witness**: `gmt_faithfulness_tfae` and pairwise equivalences at arbitrary bound depth `n`, open-assumption strong faithfulness (`openDerivableIPC_strong_faithfulness_tfae`), closed-sentence theory faithfulness (`provable_iff_provableS4_gmt_of_closed`), and a `propZeroLang` separation witness for classical excluded middle (`p ∨ ¬p`).

**Main definitions**

- `PaperLib.IntuitionisticPredicate.gmt`: Gödel–McKinsey–Tarski modal box translation.
- `PaperLib.IntuitionisticPredicate.toModalS4Carrier`: `QS4` carrier induced by a preorder intuitionistic Kripke carrier.
- `PaperLib.IntuitionisticPredicate.intPropZeroAtom`: intuitionistic `0`-ary proposition symbol `p` over `QuantifiedModal.propZeroLang`.

**Main results**

- `PaperLib.IntuitionisticPredicate.freeVarFinset_gmt`, `gmt_castLE`, `gmt_liftAt`, `gmt_liftSentence`, `gmt_relabel`, `gmt_subst`, `gmt_substBound`, `gmt_substIdx`, `gmt_substLast`, `gmt_openVar`, `gmt_abstractVar`, `gmt_injective`, `provable_gmt_bigAnd_biimp`: syntactic naturality, injectivity, and conjunction equivalence.
- `PaperLib.IntuitionisticPredicate.provableS4_gmt_imp_box`, `provableS4_gmt_of_provable`: `QS4`-persistence and forward derivation preservation.
- `PaperLib.IntuitionisticPredicate.forces_iff_satisfies_toModalS4_gmt`, `validInKripke_iff_validIn_toModalS4_gmt`: Kripke semantic bridge.
- `PaperLib.IntuitionisticPredicate.gmt_faithfulness_tfae`, `provable_iff_provableS4_gmt`, `openDerivableIPC_iff_openDerivableQS4_gmt`, `openDerivableIPC_strong_faithfulness_tfae`, `provable_iff_provableS4_gmt_of_closed`, `provableS4_propZero_em`, `not_provableS4_gmt_intPropZero_em`, `not_provable_intPropZero_em`: full faithfulness and excluded-middle separation.

**Literature-linked results**

- *theorem, exact match* — First-order Godel-McKinsey-Tarski modal translation gmt and intuitionistic-to-QS4 Kripke carrier bridge. (3 declarations; Troelstra & Schwichtenberg 2000)
- *theorem, exact match* — Syntactic naturality and injectivity of gmt, QS4 persistence, Kripke forcing-to-satisfaction identity, full syntactic/semantic faithfulness at arbitrary bound depth, open-assumption and closed-theory faithfulness (Theorem 9.2.8), and excluded-middle separation. (11 declarations; Troelstra & Schwichtenberg 2000)

**Sources**: [Troelstra & Schwichtenberg 2000](https://zbmath.org/?q=an%3A0957.03053), *Basic Proof Theory*; [McKinsey & Tarski 1948](https://doi.org/10.2307/2268135), *Some theorems about the sentential calculi of Lewis and Heyting*


### Intuitionistic First-Order Syntax

`PaperLib.Logic.Intuitionistic.Predicate.Syntax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Intuitionistic/Predicate/Syntax.lean) · 186 public theorems · 32 definitions · 1,427 lines

Syntax, free-variable supports, structural operations, de Bruijn bound-variable substitution, variable opening and abstraction, universal closure, propositional embeddings, and canonical intermediate predicate formulas for intuitionistic first-order logic over an arbitrary language `L : Language.{u, v}` and free-variable type `α : Type u'`.

**Main declarations**

- `FirstOrder.Language.IntBoundedFormula`, `FirstOrder.Language.IntFormula`, `FirstOrder.Language.IntSentence`: intuitionistic bounded formulas with primitive `falsum`, `rel`, `and`, `or`, `imp`, `all`, and `ex`, together with formulas and sentences.
- `FirstOrder.Language.IntBoundedFormula.top`, `FirstOrder.Language.IntBoundedFormula.neg`, `FirstOrder.Language.IntBoundedFormula.biimp`, `FirstOrder.Language.IntBoundedFormula.freeVarFinset`: derived intuitionistic connectives and finite free-variable supports.
- `FirstOrder.Language.IntBoundedFormula.mapTermRel`, `FirstOrder.Language.IntBoundedFormula.castLE`, `FirstOrder.Language.IntBoundedFormula.liftAt`, `FirstOrder.Language.IntBoundedFormula.relabel`, `FirstOrder.Language.IntBoundedFormula.relabelEquiv`, `FirstOrder.Language.IntBoundedFormula.subst`, `FirstOrder.Language.IntBoundedFormula.substFree`: functorial renaming, bound-level lifting, and free-variable substitution.
- `FirstOrder.Language.substBoundVar`, `FirstOrder.Language.Term.substBound`, `FirstOrder.Language.IntBoundedFormula.substBound`, `FirstOrder.Language.IntBoundedFormula.substIdx`, `FirstOrder.Language.IntBoundedFormula.substLast`, `FirstOrder.Language.IntBoundedFormula.openVar`, `FirstOrder.Language.IntBoundedFormula.abstractVar`: simultaneous and single-index de Bruijn bound-variable substitution, variable opening, and variable abstraction with roundtrip and freshness theorems (`openVar_abstractVar`, `abstractVar_openVar`, `substLast_abstractVar_eq_substFree`, `substIdx_liftAt_one_succ`).
- `FirstOrder.Language.IntBoundedFormula.alls`, `FirstOrder.Language.IntBoundedFormula.univCloseList`, `IntFormula.toFirstOrder`, `FirstOrder.Language.IntBoundedFormula.cdFormula`, `FirstOrder.Language.IntBoundedFormula.frobeniusFormula`, `FirstOrder.Language.IntBoundedFormula.dummettFormula`, `FirstOrder.Language.IntBoundedFormula.gdmFormula`, `FirstOrder.Language.IntBoundedFormula.cdFormulaVar`: universal closure, propositional embedding, and canonical intermediate predicate axioms.

**Literature-linked results**

- *theorem, exact match* — Defines locally nameless intuitionistic bounded formulas with primitive universal and existential quantifiers, de Bruijn bound/free substitutions, variable opening/abstraction, and the LIN, CD, Frobenius, and GDM predicate schemas. (19 declarations; Gabbay, Shehtman & Skvortsov 2009; van Dalen 1980; Horn 1969)
- *theorem, close match* — Establishes monadic substitution composition laws, locally nameless openVar/abstractVar roundtrip identities, and free-variable elimination under universal closure. (7 declarations; Gabbay, Shehtman & Skvortsov 2009; van Dalen 1980)

**Sources**: [Gabbay, Shehtman & Skvortsov 2009](https://openalex.org/W641016999), *Quantification in Nonclassical Logic*; [Troelstra & van Dalen 1988](https://doi.org/10.1016/s0049-237x(09)x7019-9), *Constructivism in Mathematics - An Introduction*; [van Dalen 1980](https://doi.org/10.1007/978-1-4471-4558-5), *Logic and Structure*; [Horn 1969](https://doi.org/10.2307/2270905), *Logic with truth values in A linearly ordered heyting algebra*


### Tree Unraveling of Kripke Frames and Finite Forest-Poset Completeness

`PaperLib.Logic.Intuitionistic.TreeUnravel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Intuitionistic/TreeUnravel.lean) · 28 public theorems · 7 definitions · 330 lines

Tree unraveling `Order.TreeUnravel W r₀` of a preordered Kripke frame `(W, ≤)` rooted at a world `r₀ : W` as nonempty strictly increasing finite paths starting at `r₀` ordered by list prefix (`<+:`), together with its `PartialOrder`, `OrderBot` (`root := [r₀]`), forest-poset structure (`Order.IsForestPoset`), finiteness whenever `W` is finite, the last-world projection `Order.TreeUnravel.last` forming a surjective `PseudoEpimorphism` onto `Set.Ici r₀` when `W` is a partial order, pullback forcing invariance, and the resulting Finite Forest-Poset Model Property of intuitionistic propositional logic (`IntProvable.iff_forall_finite_forest_poset_kripkeValidOn`).

**Main declarations**

- `Order.TreeUnravel`, `Order.TreeUnravel.root`, `Order.TreeUnravel.instPartialOrder`, `Order.TreeUnravel.instOrderBot`, `Order.TreeUnravel.isForestPoset`, `Order.TreeUnravel.instFinite`: rooted strict-chain tree unraveling, prefix partial order, least root, forest-poset property, and finiteness on finite preorders.
- `Order.TreeUnravel.last`, `Order.TreeUnravel.snoc`, `Order.TreeUnravel.lastIci`, `Order.TreeUnravel.lastPseudoEpimorphism`, `Order.TreeUnravel.lastPseudoEpimorphism_surjective`: last-element map, single-step strict extension, and surjective pseudo-epimorphism onto `Set.Ici r₀` for partial orders.
- `IntFormula.unravelValuation`, `IntFormula.forces_unravelValuation_iff`, `IntFormula.forces_unravelValuation_root_iff`, `IntFormula.KripkeValidOn.of_treeUnravel`: forcing transfer along tree unraveling.
- `IntProvable.exists_finite_forest_poset_kripke_countermodel_of_not_intProvable`, `IntProvable.iff_forall_finite_forest_poset_kripkeValidOn_univ`, `IntProvable.iff_forall_finite_forest_poset_kripkeValidOn`: finite forest-poset countermodels and finite forest-poset completeness for intuitionistic propositional logic.

**Literature-linked results**

- *theorem, exact match* — Defines strict-chain tree unraveling of a preorder at a root world, its prefix order and last-world p-morphism onto the principal upset, and pullback Kripke valuations. (7 declarations; Blackburn, de Rijke & Venema 2001; van Dalen 1980)
- *theorem, exact match* — Proves forest-poset structure and finiteness of strict-chain tree unravelings, Kripke forcing invariance along last-world projections, and finite forest-poset completeness of IPC. (8 declarations; Blackburn, de Rijke & Venema 2001; van Dalen 1980)

**Sources**: [Blackburn, de Rijke & Venema 2001](https://doi.org/10.1017/cbo9781107050884), *Modal Logic*; [van Dalen 1980](https://doi.org/10.1007/978-1-4471-4558-5), *Logic and Structure*; [Troelstra & van Dalen 1988](https://doi.org/10.1016/s0049-237x(09)x7019-9), *Constructivism in Mathematics - An Introduction*


### Uniform Post-Interpolation for Intuitionistic and Classical Propositional Logic (Pitts's Theorem)

`PaperLib.Logic.Intuitionistic.UniformInterpolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Intuitionistic/UniformInterpolation.lean) · 23 public theorems · 13 definitions · 1,404 lines

Uniform post-interpolation predicates (`IntFormula.IsIntUniformPostInterpolant`, `IntFormula.IsClassicUniformPostInterpolant`) with uniqueness up to provable bi-implication, transitivity, and congruence; semantic elimination for classical uniform post-interpolation (`ClassicIntProvable.exists_uniformPostInterpolant`); and a constructive proof of Pitts's Theorem (1992) establishing uniform post-interpolation for intuitionistic propositional logic (`IntProvable.exists_uniformPostInterpolant`) via Dyckhoff's contraction-free sequent calculus `IntFormula.G4ip`, Dershowitz–Manna multiset termination, and Pitts's mutually recursive existential/universal approximations, together with concrete witnesses separating intuitionistic and classical uniform post-interpolants.

**Main declarations**

- `IntFormula.IsIntUniformPostInterpolant`, `IntFormula.isIntUniformPostInterpolant_def`, `IntFormula.isIntUniformPostInterpolant_iff`, `IntFormula.IsIntUniformPostInterpolant.biimp`, `IntFormula.IsIntUniformPostInterpolant.trans`, `IntFormula.IsIntUniformPostInterpolant.of_biimp`, `IntFormula.IsIntUniformPostInterpolant.congr_biimp`, `IntFormula.IsIntUniformPostInterpolant.of_varSet_subset`.
- `IntFormula.IsClassicUniformPostInterpolant`, `IntFormula.isClassicUniformPostInterpolant_def`, `IntFormula.isClassicUniformPostInterpolant_iff`, `IntFormula.IsClassicUniformPostInterpolant.biimp`, `IntFormula.IsClassicUniformPostInterpolant.trans`, `IntFormula.IsClassicUniformPostInterpolant.of_biimp`, `IntFormula.IsClassicUniformPostInterpolant.congr_biimp`, `IntFormula.IsClassicUniformPostInterpolant.of_varSet_subset`.
- `ClassicIntProvable.exists_uniformPostInterpolant`, `IntFormula.classicUniformPostInterpolant`, `IntFormula.classicUniformPostInterpolant_spec`.
- `IntProvable.exists_uniformPostInterpolant`, `IntFormula.intUniformPostInterpolant`, `IntFormula.intUniformPostInterpolant_spec`.
- `IntFormula.isIntUniformPostInterpolant_and_left`, `IntFormula.isClassicUniformPostInterpolant_and_left`, `IntFormula.isIntUniformPostInterpolant_cases_doubleNeg`, `IntFormula.isClassicUniformPostInterpolant_cases`, `IntFormula.not_isIntUniformPostInterpolant_cases_var`.

**Literature-linked results**

- *theorem, exact match* — Defines intuitionistic and classical uniform post-interpolants (propositional existential quantifier elimination) over an allowed variable set S. (4 declarations; Pitts 1992; Gabbay & Maksimova 2005)
- *theorem, exact match* — Proves uniqueness up to provable bi-implication, classical uniform post-interpolation, Pitts's theorem on existence of intuitionistic uniform post-interpolants, and separation between intuitionistic and classical uniform interpolants. (8 declarations; Pitts 1992; Dyckhoff 1992; Iemhoff 2019; Gabbay & Maksimova 2005)

**Sources**: [Pitts 1992](https://doi.org/10.2307/2275175), *On an interpretation of second order quantification in first order intuitionistic propositional logic*; [Dyckhoff 1992](https://doi.org/10.2307/2275431), *Contraction-free sequent calculi for intuitionistic logic*; [Visser 1996](https://doi.org/10.1007/978-3-662-21963-8_9), *Uniform Interpolation and Layered Bisimulation*; [Gabbay & Maksimova 2005](https://openalex.org/W2090553806), *Interpolation and Definability: Modal and Intuitionistic Logic*; [Iemhoff 2019](https://doi.org/10.1016/j.apal.2019.05.008), *Uniform interpolation and the existence of sequent calculi*


