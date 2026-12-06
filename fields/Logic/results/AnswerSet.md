# Answer Set

Area `PaperLib.Logic.AnswerSet` of DeepMind's PaperLib: 7 modules, 528 public theorems, 139 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 22 | Structural Properties of Answer Sets and Head-Cycle Freeness |
| `Choice` | 93 | Choice Rules and Cardinality Constraints in Answer Set Programming |
| `Defs` | 83 | Answer Set Programming: Disjunctive Logic Programs and Gelfond–Lifschitz Semantics |
| `DisjunctiveEmbedding` | 24 | Semantic Embedding of Normal ASP into Disjunctive ASP |
| `Learning` | 74 | Inductive Learning of Answer Set Programs |
| `Normal` | 109 | Normal Answer Set Programming and Stable Model Semantics |
| `Relational` | 123 | Relational Signatures, Terms, Atoms, Instances, Databases, and Homomorphisms |

### Structural Properties of Answer Sets and Head-Cycle Freeness

`PaperLib.Logic.AnswerSet.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/AnswerSet/Basic.lean) · 22 public theorems · 0 definitions · 358 lines

This module proves the core semantic theorems for propositional disjunctive logic programs under the Gelfond–Lifschitz answer-set semantics, together with concrete finite-atom separation witnesses.

**Main declarations**

- `AnswerSet.Program.IsModel.reduct_self`: every classical model of a program models its own Gelfond–Lifschitz reduct.
- `AnswerSet.Program.reduct_rules_antitone`: antimonotonicity of Gelfond–Lifschitz reduct rule sets with respect to interpretation inclusion.
- `AnswerSet.Program.IsAnswerSet.subset_atoms`: automatic atom-containment — every answer set of `P` is contained in `P.atoms`.
- `AnswerSet.Program.isAnswerSet_iff_minimal`, `AnswerSet.Program.isAnswerSet_iff_minimal_model_reduct`, `AnswerSet.Program.isAnswerSet_iff_forall_subset_reduct`: order-theoretic minimal-model characterizations of answer sets via `Minimal`.
- `AnswerSet.Program.isAntichain_answerSets`: the Gelfond–Lifschitz antichain property (`IsAntichain (· ⊆ ·) P.answerSets`).
- `AnswerSet.Program.isAnswerSet_iff_minimal_of_isPositive`, `AnswerSet.Program.answerSets_eq_minimal_of_isPositive`: answer sets of positive programs coincide with subset-minimal classical models.
- `AnswerSet.Program.posDepEdge_eq_empty_of_forall_posBody_eq_empty`, `AnswerSet.Program.not_transGen_posDepEdge_of_forall_posBody_eq_empty`, `AnswerSet.Program.IsHeadCycleFree.of_forall_posBody_eq_empty`, `AnswerSet.Program.isHeadCycleFree_of_forall_isFact`: emptiness of the positive dependency graph and head-cycle freeness for programs with empty positive bodies or fact-only programs.
- `AnswerSet.answerSets_selfNeg_nat`, `AnswerSet.answerSets_choicePair_nat`, `AnswerSet.isHeadCycleFree_disjAcyclic_nat`, `AnswerSet.isDisjunctive_disjAcyclic_nat`, `AnswerSet.not_isNormal_disjAcyclic_nat`, `AnswerSet.exists_posBody_ne_empty_disjAcyclic_nat`, `AnswerSet.not_isHeadCycleFree_disjCycle_nat`: concrete separation witnesses on `ℕ`.

**Literature-linked results**

- *theorem, exact match* — Order-theoretic minimal-model characterization of answer sets, subset-incomparability (antichain property), positive program minimality, and head-cycle-free witnesses. (7 declarations; Marek & Truszczyński 1999; Janhunen, Niemelä, Seipel et al. 2003; Fages 1994)

**Sources**: [Marek & Truszczyński 1999](https://doi.org/10.1007/978-3-642-60085-2_17), *Stable Models and an Alternative Logic Programming Paradigm*; [Fages 1994](https://openalex.org/W2399343913), *Consistency of Clark's completion and existence of stable models.*; [Janhunen, Niemelä, Seipel et al. 2003](https://doi.org/10.48550/arxiv.cs/0303009), *Unfolding Partiality and Disjunctions in Stable Model Semantics*; [Truszczyński 2010](https://doi.org/10.1017/s1471068410000463), *Trichotomy and dichotomy results on the complexity of reasoning with disjunctive logic programs*


### Choice Rules and Cardinality Constraints in Answer Set Programming

`PaperLib.Logic.AnswerSet.Choice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/AnswerSet/Choice.lean) · 93 public theorems · 18 definitions · 1,339 lines

This module extends normal Answer Set Programming (`PaperLib.Logic.AnswerSet.Normal`) over relational atoms (`PaperLib.Logic.AnswerSet.Relational`) with ground choice rules carrying lower and optional upper cardinality bounds, extended ASP programs pairing normal rules with choice rules, the extended Gelfond--Lifschitz reduct, and extended stable model semantics.

**Main declarations**

- `AnswerSet.ChoiceRule`: ground choice rules `(choices, lower, upper, posBody, negBody)` representing `lower { a₁ ; ... ; aₖ } upper ← posBody, not negBody`.
- `AnswerSet.ChoiceRule.chosenAtoms`, `AnswerSet.ChoiceRule.chosenFinset`, `AnswerSet.ChoiceRule.Satisfies`: classical and decidable cardinality satisfaction of choice rules.
- `AnswerSet.ExtendedProgram`: extended ASP programs `(normal, choice)` with constructors `ExtendedProgram.ofNormal`, `ExtendedProgram.union`, `ExtendedProgram.unionNormal`, modelhood `ExtendedProgram.IsModel`, reduct `ExtendedProgram.reduct`, stable models `ExtendedProgram.IsStableModel`, and answer-set collection `ExtendedProgram.answerSets`.
- `AnswerSet.ExtendedProgram.isStableModel_ofNormal_iff`, `AnswerSet.ExtendedProgram.IsStableModel.isModel`, `AnswerSet.ExtendedProgram.isStableModel_union_constraints_iff`, `AnswerSet.ExtendedProgram.IsStableModel.atom_support`: normal embedding, modelhood, constraint filtering, and atom support for extended stable models.
- `AnswerSet.exists_choice_exact_one_answerSets_example`, `AnswerSet.exists_choice_antichain_failure_example`, `AnswerSet.exists_choice_normal_and_constraint_example`, `AnswerSet.exists_choice_decidable_dedup_example`: choice-rule separation and multiplicity witnesses.

**Literature-linked results**

- *theorem, exact match* — Simons-Niemela-Soininen choice rules with cardinality bounds, constraint filtering, and demonstration that choice rules can violate the antichain property. (6 declarations; Simons 2000; Simons 1999; Pontelli, Son & Tu 2011)

**Sources**: [Simons 2000](https://doi.org/10.48550/arxiv.cs/0005010), *Extending and Implementing the Stable Model Semantics*; [Simons 1999](https://doi.org/10.1007/3-540-46767-x_22), *Extending the Stable Model Semantics with More Expressive Rules*; [Niemelä, Simons & Syrjänen 2000](https://doi.org/10.48550/arxiv.cs/0003033), *Smodels: A System for Answer Set Programming*; [Pontelli, Son & Tu 2011](https://doi.org/10.1613/jair.2171), *Answer Sets for Logic Programs with Arbitrary Abstract Constraint Atoms*


### Answer Set Programming: Disjunctive Logic Programs and Gelfond–Lifschitz Semantics

`PaperLib.Logic.AnswerSet.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/AnswerSet/Defs.lean) · 83 public theorems · 19 definitions · 626 lines

This module defines the foundational syntax and Gelfond–Lifschitz answer-set (stable-model) semantics for propositional disjunctive logic programs over an arbitrary atom type `α`.

**Main declarations**

- `AnswerSet.Rule`: disjunctive rules `a₁ ∨ … ∨ aₖ ← b₁, …, bₘ, not c₁, …, not cₙ` with finite `head`, `posBody`, and `negBody` atom sets.
- `AnswerSet.Rule.atoms`, `AnswerSet.Rule.reduct`, `AnswerSet.Rule.IsPositive`, `AnswerSet.Rule.IsNormal`, `AnswerSet.Rule.IsDisjunctive`, `AnswerSet.Rule.IsFact`, `AnswerSet.Rule.Satisfies`: rule atom set, positive rule reduct, syntactic fragments, and classical satisfaction.
- `AnswerSet.Rule.reduct_reduct`, `AnswerSet.Rule.satisfies_iff_forall`, `AnswerSet.Rule.satisfies_of_isPositive`, `AnswerSet.Rule.satisfies_of_isFact`, `AnswerSet.Rule.satisfies_iff_reduct_of_disjoint`: structural and satisfaction API for rules.
- `AnswerSet.Program`: logic programs represented by a set `rules : Set (Rule α)`, with `Membership (Rule α) (Program α)`.
- `AnswerSet.Program.atoms`, `AnswerSet.Program.IsModel`, `AnswerSet.Program.reduct`, `AnswerSet.Program.IsAnswerSet`, `AnswerSet.Program.answerSets`: program atoms, classical models, Gelfond–Lifschitz reduct, and answer sets (minimal models of the reduct).
- `AnswerSet.Program.IsPositive`, `AnswerSet.Program.IsNormal`, `AnswerSet.Program.IsDisjunctive`, `AnswerSet.Program.PosDepEdge`, `AnswerSet.Program.IsHeadCycleFree`: positive, normal, disjunctive, and head-cycle-free programs.
- `AnswerSet.Program.isPositive_reduct`, `AnswerSet.Program.isModel_reduct_iff`, `AnswerSet.Program.isAnswerSet_iff_minimal_reduct`, `AnswerSet.Program.IsNormal.isHeadCycleFree`, `AnswerSet.Program.IsAnswerSet.eq_of_subset`: core semantic properties of models, reducts, answer sets, and head-cycle-freeness.

**Literature-linked results**

- *theorem, exact match* — Disjunctive ASP rules, Gelfond-Lifschitz positive reduct, answer-set predicate, and Ben-Eliyahu-Dechter head-cycle freeness. (6 declarations; Marek & Truszczyński 1999; Janhunen, Niemelä, Seipel et al. 2003)
- *theorem, exact match* — Minimal-model characterization of disjunctive answer sets, reduct preservation of head-cycle freeness, and odd-loop unsolvability. (3 declarations; Marek & Truszczyński 1999; Truszczyński 2010)

**Sources**: [Marek & Truszczyński 1999](https://doi.org/10.1007/978-3-642-60085-2_17), *Stable Models and an Alternative Logic Programming Paradigm*; [Janhunen, Niemelä, Seipel et al. 2003](https://doi.org/10.48550/arxiv.cs/0303009), *Unfolding Partiality and Disjunctions in Stable Model Semantics*; [Truszczyński 2010](https://doi.org/10.1017/s1471068410000463), *Trichotomy and dichotomy results on the complexity of reasoning with disjunctive logic programs*; [Wang & Zhou 2005](https://doi.org/10.1145/1055686.1055690), *Comparisons and computation of well-founded semantics for disjunctive logic programs*


### Semantic Embedding of Normal ASP into Disjunctive ASP

`PaperLib.Logic.AnswerSet.DisjunctiveEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/AnswerSet/DisjunctiveEmbedding.lean) · 24 public theorems · 3 definitions · 249 lines

This module constructs the canonical semantic embedding from list-bodied normal logic programs (`AnswerSet.Normal.Program`) into finite-set disjunctive logic programs (`AnswerSet.Program`) whenever the ground atom type has decidable equality, and proves preservation of satisfaction, classical models, Gelfond--Lifschitz reducts, normality, head-cycle freeness, and stable models (answer sets).

**Main declarations**

- `AnswerSet.Normal.Head.toFinset`: embeds a normal rule head (`⊥` or atom) as a `Finset α` of cardinality at most `1`.
- `AnswerSet.Normal.Rule.toDisjunctive`: embeds a normal rule `(head, posBody, negBody)` into a disjunctive rule `AnswerSet.Rule α`.
- `AnswerSet.Normal.toDisjunctive`: embeds a normal program `Program α` into a disjunctive program `AnswerSet.Program α`.
- `AnswerSet.Normal.isNormal_toDisjunctive`, `AnswerSet.Normal.isHeadCycleFree_toDisjunctive`, `AnswerSet.Normal.Rule.satisfies_toDisjunctive_iff`, `AnswerSet.Normal.isModel_toDisjunctive_iff`, `AnswerSet.Normal.reduct_toDisjunctive`, `AnswerSet.Normal.isAnswerSet_toDisjunctive_iff`, `AnswerSet.Normal.answerSets_toDisjunctive`: full syntactic and semantic equivalence between normal stable models and disjunctive answer sets on the embedded image.

**Literature-linked results**

- *theorem, exact match* — Faithful embedding of normal logic programs into disjunctive logic programs preserving Gelfond-Lifschitz reducts and exact answer sets. (7 declarations; Marek & Truszczyński 1999; Janhunen, Niemelä, Seipel et al. 2003)

**Sources**: [Marek & Truszczyński 1999](https://doi.org/10.1007/978-3-642-60085-2_17), *Stable Models and an Alternative Logic Programming Paradigm*; [Janhunen, Niemelä, Seipel et al. 2003](https://doi.org/10.48550/arxiv.cs/0303009), *Unfolding Partiality and Disjunctions in Stable Model Semantics*; [Wang & Zhou 2005](https://doi.org/10.1145/1055686.1055690), *Comparisons and computation of well-founded semantics for disjunctive logic programs*


### Inductive Learning of Answer Set Programs

`PaperLib.Logic.AnswerSet.Learning` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/AnswerSet/Learning.lean) · 74 public theorems · 20 definitions · 1,074 lines

This module formalizes Context-Dependent Partial Interpretations (CDPIs), Inductive Learning of Answer Set Programs (ILASP) tasks, cost-optimal hypothesis selection, noisy weighted CDPI tasks, and the fundamental properties of ILASP coverage and noisy penalty finiteness.

**Main declarations**

- `AnswerSet.PartialInterp`, `AnswerSet.PartialInterp.Extends`: partial interpretations `(T, F)` of included and excluded ground atoms and the extension relation `T ⊆ I ∧ Disjoint F I`.
- `AnswerSet.CDPI`, `AnswerSet.CDPI.IsAcceptingAnswerSet`: Context-Dependent Partial Interpretations `⟨e_pi, C⟩` and accepting answer sets relative to a program `P`.
- `AnswerSet.ILASPTask`, `AnswerSet.ILASPTask.Covers`, `AnswerSet.hypothesisCost`, `AnswerSet.ILASPTask.IsOptimalHypothesis`: ILASP learning tasks `(B, E⁺, E⁻, H_M)`, task coverage, rule-cost sums (defaulting to `Rule.litCount`), and cost-optimal covering hypotheses.
- `AnswerSet.WeightedCDPI`, `AnswerSet.NoisyILASPTask`, `AnswerSet.NoisyILASPTask.posPenalty`, `AnswerSet.NoisyILASPTask.negPenalty`, `AnswerSet.NoisyILASPTask.totalPenalty`, `AnswerSet.NoisyILASPTask.totalScore`, `AnswerSet.NoisyILASPTask.IsOptimalHypothesis`: noisy weighted CDPI learning tasks with weights in `ℕ∞` and finite-penalty optimal hypotheses.
- `AnswerSet.CDPI.isAcceptingAnswerSet_empty_iff`, `AnswerSet.CDPI.exists_isAcceptingAnswerSet_empty_iff`, `AnswerSet.CDPI.isAcceptingAnswerSet_union_constraints_iff`, `AnswerSet.ILASPTask.covers_pos_empty_iff`, `AnswerSet.NoisyILASPTask.totalPenalty_ne_top_iff`, `AnswerSet.exists_optimal_constraint_hypothesis_example`, `AnswerSet.exists_optimal_noisy_hypothesis_example`: core coverage, constraint filtering, noisy penalty finiteness, and concrete optimal learning theorems.

**Literature-linked results**

- *theorem, exact match* — Defines CDPI examples, brave/cautious ILASP task coverage, cost-optimal hypotheses, and noisy weighted ILASP scoring. (7 declarations; Law, Russo & Broda 2018)
- *theorem, narrower than source* — Equivalence between zero noisy penalty and exact coverage, penalty finiteness conditions, and concrete optimal-hypothesis witnesses. (4 declarations; Law, Russo & Broda 2018)

**Sources**: [Law, Russo & Broda 2018](https://doi.org/10.48550/arxiv.1808.08441), *Inductive Learning of Answer Set Programs from Noisy Examples*; [Marek & Truszczyński 1999](https://doi.org/10.1007/978-3-642-60085-2_17), *Stable Models and an Alternative Logic Programming Paradigm*; [Simons 2000](https://doi.org/10.48550/arxiv.cs/0005010), *Extending and Implementing the Stable Model Semantics*


### Normal Answer Set Programming and Stable Model Semantics

`PaperLib.Logic.AnswerSet.Normal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/AnswerSet/Normal.lean) · 109 public theorems · 27 definitions · 1,141 lines

This module formalizes normal Answer Set Programming (ASP) over ground atoms and relational programs: rule heads (`⊥` or atom), normal rules `(head, posBody, negBody)`, ground instantiation, classical satisfaction, the Gelfond--Lifschitz reduct, stable models (answer sets), the monotone immediate consequence operator `T_P`, and the fundamental structural properties of stable models.

**Main declarations**

- `AnswerSet.Normal.Head`, `AnswerSet.Normal.Rule`, `AnswerSet.Normal.Program`, `AnswerSet.Normal.GroundProgram`, `AnswerSet.Normal.groundInstantiation`, `AnswerSet.Normal.groundInstantiationOver`: rule heads, normal rules, programs, and ground instantiation.
- `AnswerSet.Normal.Rule.Satisfies`, `AnswerSet.Normal.IsModel`, `AnswerSet.Normal.reduct`, `AnswerSet.Normal.IsStableModel`, `AnswerSet.Normal.answerSets`: satisfaction, modelhood, Gelfond--Lifschitz reduct `P^I`, and stable model semantics.
- `AnswerSet.Normal.immediateConsequence`, `AnswerSet.Normal.leastModel`: monotone immediate consequence operator `T_P` and its Knaster--Tarski least fixed point.
- `AnswerSet.Normal.IsStableModel.isModel`, `AnswerSet.Normal.IsStableModel.antichain`, `AnswerSet.Normal.isStableModel_iff_minimal_of_positive`, `AnswerSet.Normal.isStableModel_eq_lfp_of_positive_noConstraints`, `AnswerSet.Normal.isStableModel_union_constraints_iff`, `AnswerSet.Normal.IsStableModel.head_support`: core structural theorems for normal ASP.

**Literature-linked results**

- *theorem, exact match* — Ground instantiation of normal rules, Gelfond-Lifschitz reduct, stable models, and immediate consequence operator T_P. (5 declarations; Marek & Truszczyński 1999; Marek, Nerode & Remmel 1994)
- *theorem, exact match* — Antichain property, minimal-model and unique Knaster-Tarski least-fixed-point stable model of definite positive programs, and integrity-constraint filtering. (5 declarations; Marek & Truszczyński 1999; Fages 1994; Davey & Priestley 2002)

**Sources**: [Marek & Truszczyński 1999](https://doi.org/10.1007/978-3-642-60085-2_17), *Stable Models and an Alternative Logic Programming Paradigm*; [Fages 1994](https://openalex.org/W2399343913), *Consistency of Clark's completion and existence of stable models.*; [Marek, Nerode & Remmel 1994](https://doi.org/10.1016/s0743-1066(14)80008-3), *The Stable Models of a Predicate Logic Program*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Relational Signatures, Terms, Atoms, Instances, Databases, and Homomorphisms

`PaperLib.Logic.AnswerSet.Relational` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/AnswerSet/Relational.lean) · 123 public theorems · 52 definitions · 1,471 lines

Flags: 1 formalization caveat

This module provides a unified foundation for relational signatures, first-order relational atoms and terms, relational instances over constants and labelled nulls, finite ground databases, and constant-preserving homomorphisms and isomorphisms, serving both relational Answer Set Programming and finite/countable relational model theory under standard Lean axioms.

**Main definitions**

- `PaperLib.RelModelTheory.RelSignature`, `PaperLib.RelModelTheory.RelSignature.sigArity`, `PaperLib.RelModelTheory.RelSignature.IsBinary`: relational signatures `(Pred, arity)`, maximum signature arity, and binary-signature predicate.
- `PaperLib.RelModelTheory.RelAtom`, `PaperLib.RelModelTheory.RelAtom.map`, `PaperLib.RelModelTheory.RelAtom.toSum`, `PaperLib.RelModelTheory.RelAtom.IsGround`, `PaperLib.RelModelTheory.ExtAtom`: relational atoms (covering ground Herbrand atoms), functorial term mapping, constant lifting into `C ⊕ N`, and extended domain atoms.
- `PaperLib.AnswerSet.Term`, `PaperLib.AnswerSet.Term.equivSum`, `PaperLib.AnswerSet.Term.subst`, `PaperLib.AnswerSet.Term.map`, `PaperLib.AnswerSet.Term.consts`, `PaperLib.AnswerSet.Atom`, `PaperLib.AnswerSet.Atom.subst`, `PaperLib.AnswerSet.Atom.map`, `PaperLib.AnswerSet.Atom.consts`, `PaperLib.AnswerSet.Atom.toGround`, `PaperLib.RelModelTheory.RelAtom.toAtom`, `PaperLib.AnswerSet.Atom.emptyEquivRelAtom`: variable-or-constant terms, non-ground relational atoms, ground substitution into `RelAtom`, and the canonical bijection between closed atoms and ground `RelAtom`s.
- `PaperLib.RelModelTheory.RelInstance`, `PaperLib.RelModelTheory.RelInstance.activeDomainOfFacts`, `PaperLib.RelModelTheory.RelInstance.activeDomain`, `PaperLib.RelModelTheory.RelInstance.ofFacts`, `PaperLib.RelModelTheory.RelInstance.iUnion`, `PaperLib.RelModelTheory.RelInstance.sUnion`, `PaperLib.RelModelTheory.RelInstance.IsCountable`, `PaperLib.RelModelTheory.RelInstance.IsFinite`, `PaperLib.RelModelTheory.RelInstance.IsGround`, `PaperLib.RelModelTheory.RelInstance.restrictDomain`, `PaperLib.RelModelTheory.RelInstance.unaryReplace`: relational instances over `C ⊕ N` with tracked active domain, lattice/order API, countability, finiteness, and domain operations.
- `PaperLib.RelModelTheory.Database`, `PaperLib.RelModelTheory.Database.toRelInstance`: finite ground databases and their canonical instance embeddings.
- `PaperLib.RelModelTheory.RelInstance.Hom`, `PaperLib.RelModelTheory.RelInstance.Iso`, `PaperLib.RelModelTheory.RelInstance.Isomorphic`: constant-preserving homomorphisms and isomorphisms across arbitrary null universes.
- Concrete witnesses: `PaperLib.RelModelTheory.chainSig`, `PaperLib.RelModelTheory.chainInstance`, `PaperLib.RelModelTheory.singletonDatabase`.

**Main results**

- `PaperLib.RelModelTheory.RelSignature.arity_le_sigArity`, `PaperLib.RelModelTheory.RelSignature.isBinary_iff_sigArity_le_two`: signature arity bounds.
- `PaperLib.AnswerSet.Term.map_comp`, `PaperLib.AnswerSet.Term.subst_map`, `PaperLib.AnswerSet.Atom.mem_consts_iff`, `PaperLib.RelModelTheory.RelAtom.subst_toAtom`, `PaperLib.RelModelTheory.RelAtom.toGround_toAtom`, `PaperLib.AnswerSet.Atom.toAtom_toGround`: functoriality and grounding round-trips.
- `PaperLib.RelModelTheory.RelInstance.IsCountable.facts_countable`, `PaperLib.RelModelTheory.RelInstance.isFinite_ofFacts_iff`, `PaperLib.RelModelTheory.Database.toRelInstance_isFinite`, `PaperLib.RelModelTheory.Database.toRelInstance_isGround`, `PaperLib.RelModelTheory.RelInstance.Isomorphic.refl`, `PaperLib.RelModelTheory.RelInstance.Isomorphic.symm`, `PaperLib.RelModelTheory.RelInstance.Isomorphic.trans`: instance cardinality, database properties, and isomorphism equivalence/preservation laws.
- `PaperLib.RelModelTheory.chainInstance_isCountable`, `PaperLib.RelModelTheory.chainInstance_not_isFinite`, `PaperLib.RelModelTheory.singletonDatabase_isFinite_and_isGround`: separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Relational signatures, terms, non-ground and ground Herbrand atoms, and canonical bijection for closed atoms. (6 declarations; Marek, Nerode & Remmel 1994; Marek & Truszczyński 1999)
- *theorem, close match* — Signature arity bounds over finite signatures, active-domain inclusion, finiteness/groundness of database instances, and equivalence-relation properties of instance isomorphism. (7 declarations; Abiteboul, Hull & Vianu 1995; Fagin, Kolaitis, Miller & Popa 2005)

**Sources**: [Marek, Nerode & Remmel 1994](https://doi.org/10.1016/s0743-1066(14)80008-3), *The Stable Models of a Predicate Logic Program*; [Marek & Truszczyński 1999](https://doi.org/10.1007/978-3-642-60085-2_17), *Stable Models and an Alternative Logic Programming Paradigm*; Abiteboul, Hull & Vianu 1995, *Foundations of Databases*; [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*; [Ebbinghaus & Flum 1995](https://doi.org/10.1007/3-540-28788-4), *Finite Model Theory*; [Fagin, Kolaitis, Miller & Popa 2005](https://doi.org/10.1016/j.tcs.2004.10.033), *Data exchange: semantics and query answering*


