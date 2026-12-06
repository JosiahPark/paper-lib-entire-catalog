# Godel

Area `PaperLib.Logic.Godel` of DeepMind's PaperLib: 5 modules, 251 public theorems, 97 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `InterpretabilityLogicILGLB/JaparidzeBimodalProvability` | 42 | Japaridze's Bimodal Provability Logic $\mathbf{GLB}$ and Ignatiev's Universal Frame |
| `InterpretabilityLogicILGLB/VeltmanInterpretabilityLogic` | 61 | Interpretability Logic $\mathbf{IL}$/$\mathbf{ILM}$ and $\mathbf{GL}$-Conservativity |
| `ProvabilityLob/DiagonalTarskiGL` | 34 | Diagonal Lemma, Tarski's Undefinability, Gödel–Rosser–Löb Theorems, and Provability Logic GL |
| `ProvabilityModalGLTree/TreeFixedPoint` | 47 | Gödel–Löb Frame Correspondence, Finite Tree FMP, Decidability, and de Jongh–Sambin Fixed Points |
| `RosserProvabilityBernays/RosserFixedPoint` | 67 | De Jongh–Sambin Fixed-Point Theorem, Hilbert–Bernays–Löb Provability, and Rosser's Trick |

### Japaridze's Bimodal Provability Logic $\mathbf{GLB}$ and Ignatiev's Universal Frame

`PaperLib.Logic.Godel.InterpretabilityLogicILGLB.JaparidzeBimodalProvability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Godel/InterpretabilityLogicILGLB/JaparidzeBimodalProvability.lean) · 42 public theorems · 12 definitions · 661 lines

This module formalizes Japaridze's bimodal provability logic $\mathbf{GLB}$, its syntactic embedding into polymodal provability logic $\mathbf{GLP}$, Beklemishev's ordinal topological semantics, and Beklemishev's reduction from $\mathbf{GLB}$ to the Kripke-complete subsystem $\mathbf{J}_2$ via Ignatiev's universal bimodal Kripke frame. All results are verified under standard Lean axioms.

**Main definitions**

- `PaperLib.Logic.WainerVeltmanAssemblies.glbToGLP`: syntactic embedding of bimodal formulas (`Fin 2`) into polymodal formulas (`ℕ`).
- `PaperLib.Logic.WainerVeltmanAssemblies.GLBBaseAxiom`, `PaperLib.Logic.WainerVeltmanAssemblies.DerivesGLB`: base axiom schemata and Hilbert derivability for Japaridze's bimodal provability logic $\mathbf{GLB}$.
- `PaperLib.Logic.WainerVeltmanAssemblies.ordinalGLBSatisfies`: Beklemishev's ordinal topological satisfaction for $\mathbf{GLB}$ over `Ordinal.{0}`.
- `PaperLib.Logic.WainerVeltmanAssemblies.IgnatievFrame2`, `PaperLib.Logic.WainerVeltmanAssemblies.ignRel0`, `PaperLib.Logic.WainerVeltmanAssemblies.ignRel1`, `PaperLib.Logic.WainerVeltmanAssemblies.ignRel`, `PaperLib.Logic.WainerVeltmanAssemblies.IgnatievFrame2.Satisfies`: Ignatiev's universal bimodal Kripke frame $\mathcal{I}_2$, its accessibility relations, and Kripke satisfaction.
- `PaperLib.Logic.WainerVeltmanAssemblies.J2BaseAxiom`, `PaperLib.Logic.WainerVeltmanAssemblies.DerivesJ2`, `PaperLib.Logic.WainerVeltmanAssemblies.IsMonoClosed`: Hilbert system for the Kripke-complete subsystem $\mathbf{J}_2$ and necessitated monotonicity closure.

**Main results**

- `PaperLib.Logic.WainerVeltmanAssemblies.derivesGLB_imp_iff`, `PaperLib.Logic.WainerVeltmanAssemblies.DerivesGLB.nec`, `PaperLib.Logic.WainerVeltmanAssemblies.DerivesGLB.toGLP`: deduction theorem, necessitation for both modalities, and embedding of $\mathbf{GLB}$ into $\mathbf{GLP}$.
- `PaperLib.Logic.WainerVeltmanAssemblies.DerivesGLB.sound_ordinalFrame`, `PaperLib.Logic.WainerVeltmanAssemblies.not_derivesGLB_bot`, `PaperLib.Logic.WainerVeltmanAssemblies.not_derivesGLB_boxOne_imp_boxZero`: soundness of $\mathbf{GLB}$ in Beklemishev's ordinal topological frame, consistency, and non-collapse of the two modalities.
- `PaperLib.Logic.WainerVeltmanAssemblies.sound_J2_ignatiev`, `PaperLib.Logic.WainerVeltmanAssemblies.derivesGLB_iff_exists_monoClosed_derivesJ2`, `PaperLib.Logic.WainerVeltmanAssemblies.not_derivesJ2_mono`, `PaperLib.Logic.WainerVeltmanAssemblies.japaridzeBimodalGLB_ignatievUniversalFrame`: soundness of $\mathbf{J}_2$ on $\mathcal{I}_2$, Beklemishev's reduction of $\mathbf{GLB}$ to $\mathbf{J}_2$ modulo necessitated monotonicity axioms, separation of monotonicity on $\mathcal{I}_2$, and the combined package.

**Literature-linked results**

- *theorem, exact match* — Defines the bimodal-to-polymodal formula embedding into GLP, Hilbert axiomatization and derivability for Japaridze's bimodal provability logic GLB, and Beklemishev's ordinal topological satisfaction. (4 declarations; Beklemishev 2009; Beklemishev 2004; Beklemishev, Joosten & Vervoort 2005)
- *theorem, exact match* — Proves the deduction theorem and necessitation for GLB, embedding into GLP, soundness over Beklemishev's ordinal topological frame, consistency, and non-collapse of the two modalities. (6 declarations; Beklemishev 2009; Beklemishev & Gabelaia 2011)
- *theorem, exact match* — Defines Ignatiev's universal bimodal Kripke frame over pairs of ordinals, the Kripke-complete subsystem J2, and necessitated monotonicity closure. (8 declarations; Ignatiev 1993; Beklemishev 2009)
- *theorem, exact match* — Proves soundness of J2 on Ignatiev's universal bimodal frame, Beklemishev's reduction of GLB to J2 modulo necessitated monotonicity axioms, and failure of monotonicity on Ignatiev's frame. (4 declarations; Beklemishev 2009; Ignatiev 1993)

**Sources**: [Beklemishev 2009](https://doi.org/10.1016/j.apal.2009.06.011), *Kripke semantics for provability logic GLP*; [Ignatiev 1993](https://doi.org/10.2307/2275337), *On strong provability predicates and the associated modal logics*; [Boolos 1984](https://doi.org/10.1017/cbo9780511625183), *The Logic of Provability*; [Beklemishev 2004](https://doi.org/10.1016/j.apal.2003.11.030), *Provability algebras and proof-theoretic ordinals, I*; [Beklemishev, Joosten & Vervoort 2005](https://doi.org/10.1093/logcom/exi038), *A Finitary Treatment of the Closed Fragment of Japaridze's Provability Logic*; [Beklemishev & Gabelaia 2011](https://doi.org/10.1007/978-3-642-22303-7_1), *Ordinal Completeness of Bimodal Provability Logic GLB*


### Interpretability Logic $\mathbf{IL}$/$\mathbf{ILM}$ and $\mathbf{GL}$-Conservativity

`PaperLib.Logic.Godel.InterpretabilityLogicILGLB.VeltmanInterpretabilityLogic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Godel/InterpretabilityLogicILGLB/VeltmanInterpretabilityLogic.lean) · 61 public theorems · 29 definitions · 1,381 lines

This module formalizes Visser's core interpretability logic $\mathbf{IL}$, its soundness and finite Veltman completeness (the de Jongh–Veltman theorem), strict separation from Montagna's logic $\mathbf{ILM}$, and conservativity of both $\mathbf{IL}$ and $\mathbf{ILM}$ over Gödel–Löb provability logic $\mathbf{GL}$. All results are verified under standard Lean axioms.

**Main definitions**

- `PaperLib.Logic.WainerVeltmanAssemblies.ILVeltmanFrame`, `PaperLib.Logic.WainerVeltmanAssemblies.ValuedILVeltmanFrame`, `PaperLib.Logic.WainerVeltmanAssemblies.ValuedILVeltmanFrame.Satisfies`, `PaperLib.Logic.WainerVeltmanAssemblies.ValuedILVeltmanFrame.Valid`: Veltman frames and valuations for Visser's core interpretability logic $\mathbf{IL}$, omitting Montagna's condition.
- `PaperLib.Logic.WainerVeltmanAssemblies.ILBaseAxiom`, `PaperLib.Logic.WainerVeltmanAssemblies.DerivesIL`, `PaperLib.Logic.WainerVeltmanAssemblies.IsConsistentIL`, `PaperLib.Logic.WainerVeltmanAssemblies.IsMaximalConsistentIL`: Hilbert calculus and maximal consistent sets for $\mathbf{IL}$.
- `PaperLib.Logic.WainerVeltmanAssemblies.montagnaFormula`, `PaperLib.Logic.WainerVeltmanAssemblies.montagnaSchema`: Montagna's axiom schema $\mathrm{M}$.
- `PaperLib.Logic.WainerVeltmanAssemblies.veltmanFrameOfTransIrrefl`: canonical $\mathbf{ILM}$ Veltman frame induced by a finite transitive irreflexive Kripke frame.

**Main results**

- `PaperLib.Logic.WainerVeltmanAssemblies.derivesIL_imp_iff`, `PaperLib.Logic.WainerVeltmanAssemblies.DerivesIL.nec`, `PaperLib.Logic.WainerVeltmanAssemblies.derivesIL_rhd_and_box_neg`, `PaperLib.Logic.WainerVeltmanAssemblies.exists_finset_equiv_ILn`: deduction theorem, necessitation, the de Jongh–Veltman principle, and local tabularity of $\mathbf{IL}_n$.
- `PaperLib.Logic.WainerVeltmanAssemblies.sound_IL_veltman`, `PaperLib.Logic.WainerVeltmanAssemblies.exists_fin_countermodel_of_not_derivesIL`, `PaperLib.Logic.WainerVeltmanAssemblies.complete_IL_finite_veltman`: soundness and finite Veltman completeness (de Jongh–Veltman theorem) for $\mathbf{IL}$.
- `PaperLib.Logic.WainerVeltmanAssemblies.DerivesIL.toILM`, `PaperLib.Logic.WainerVeltmanAssemblies.montagna_separated_single_var`, `PaperLib.Logic.WainerVeltmanAssemblies.montagnaSchema_separated`, `PaperLib.Logic.WainerVeltmanAssemblies.veltmanFrame_soundComplete_visserLogicIL`: embedding of $\mathbf{IL}$ into $\mathbf{ILM}$, strict separation of Montagna's schema, and the combined soundness/completeness/separation package.
- `PaperLib.Logic.WainerVeltmanAssemblies.DerivesGL.toIL`, `PaperLib.Logic.WainerVeltmanAssemblies.ilConservativelyExtends_godelLobGL_box`: syntactic embedding of $\mathbf{GL}$ into $\mathbf{IL}$ and conservativity of $\mathbf{IL}$ and $\mathbf{ILM}$ over $\mathbf{GL}$.

**Literature-linked results**

- *theorem, exact match* — Defines Veltman frames and valuations for core interpretability logic IL, Visser's Hilbert system IL, Montagna's principle M, and canonical Veltman frames over transitive irreflexive GL frames. (9 declarations; Visser 1996; de Jongh & Veltman 1990; Berarducci 1990)
- *theorem, exact match* — Proves the de Jongh-Veltman finite Veltman completeness theorem for IL, local tabularity of IL_n, strict separation of Montagna's axiom M over IL, and conservativity of IL and ILM over GL. (11 declarations; de Jongh & Veltman 1990; Visser 1996; Berarducci 1990)

**Sources**: [Visser 1996](https://openalex.org/W1517710889), *An Overview of Interpretability Logic.*; [de Jongh & Veltman 1990](https://doi.org/10.1007/978-1-4613-0609-2_3), *Provability Logics for Relative Interpretability*; [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Lindström 1997](https://doi.org/10.1007/978-3-662-21635-4), *Aspects of Incompleteness*; [Berarducci 1990](https://doi.org/10.2307/2274474), *The interpretability logic of Peano arithmetic*


### Diagonal Lemma, Tarski's Undefinability, Gödel–Rosser–Löb Theorems, and Provability Logic GL

`PaperLib.Logic.Godel.ProvabilityLob.DiagonalTarskiGL` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Godel/ProvabilityLob/DiagonalTarskiGL.lean) · 34 public theorems · 19 definitions · 1,183 lines

Formalization under standard Lean axioms of abstract diagonalizable Hilbert–Bernays–Löb (HBL) provability systems over canonical first-order languages (`FirstOrder.Language`), the Carnap–Gödel fixed-point lemma, Tarski's undefinability of truth, Löb's derivability and formalized theorems, Gödel's first and second incompleteness theorems and the abstract Rosser diagonal theorem, concrete Peano Arithmetic and inconsistent arithmetic instantiations (`peanoHBLSystem` and `inconsistentArithHBLSystem`), and the modal provability logic $\mathbf{GL}$ over canonical `UnimodalFormula.DerivesGL ∅`: Segerberg soundness and completeness on finite transitive irreflexive frames and finite irreflexive transitive rooted predecessor-linear trees via `KripkeFrame.RootedChain`, bounded-model counterexamples and decidability, concrete frame and consistency examples, and the de Jongh–Sambin explicit fixed-point theorem.

**Main definitions**

- `PaperLib.Logic.Godel.DiagonalizableTheory`, `PaperLib.Logic.Godel.HilbertBernaysLobSystem`: abstract diagonalizable first-order HBL provability systems over `FirstOrder.Language`.
- `PaperLib.Logic.Godel.HilbertBernaysLobSystem.Consistent`, `PaperLib.Logic.Godel.HilbertBernaysLobSystem.SigmaOneSound`: semantic consistency and abstract provability reflection ($T \models \Box \varphi \implies T \models \varphi$).
- `PaperLib.Logic.Godel.peanoHBLSystem`, `PaperLib.Logic.Godel.inconsistentArithHBLSystem`: concrete Peano Arithmetic and inconsistent arithmetic HBL systems.
- `PaperLib.Logic.Godel.decidableProvabilityGL`: constructive decision procedure for `UnimodalFormula.DerivesGL ∅` via bounded finite irreflexive transitive frames.
- `PaperLib.Logic.Godel.IsModalized`, `PaperLib.Logic.Godel.sambinFixedPoint`: modalized variable occurrences and Sambin's explicit modal fixed-point construction in $\mathbf{GL}$.

**Main results**

- `PaperLib.Logic.Godel.HilbertBernaysLobSystem.consistent_iff_isSatisfiable`, `PaperLib.Logic.Godel.HilbertBernaysLobSystem.consistent_iff_isSyntacticallyConsistent`: equivalence of semantic consistency, satisfiability, and syntactic consistency.
- `PaperLib.Logic.Godel.carnapGodel_fixedPoint`: Carnap–Gödel diagonal fixed-point lemma.
- `PaperLib.Logic.Godel.tarski_undefinability_of_truth`: Tarski's undefinability of truth.
- `PaperLib.Logic.Godel.lob_derivabilityTheorem`: Löb's rule and formalized Löb's theorem.
- `PaperLib.Logic.Godel.godel_first_incompleteness`, `PaperLib.Logic.Godel.godel_second_incompleteness`, `PaperLib.Logic.Godel.rosser_incompleteness`, `PaperLib.Logic.Godel.godel_firstSecond_incompleteness`: Gödel's first and second incompleteness theorems and the abstract Rosser diagonal theorem for a representable Rosser predicate.
- `PaperLib.Logic.Godel.peanoHBLSystem_consistent_sigmaOneSound`, `PaperLib.Logic.Godel.inconsistentArithHBLSystem_not_consistent`, `PaperLib.Logic.Godel.inconsistentArithHBLSystem_models_not_box_bot`: consistency and provability reflection of Peano Arithmetic, together with an inconsistent arithmetic example.
- `PaperLib.Logic.Godel.provabilityLogicGL_finiteIrreflTree_soundComplete`, `PaperLib.Logic.Godel.exists_bounded_fin_trans_irrefl_countermodel_of_not_derivesGL`: Segerberg finite-frame, finite-tree, and bounded-countermodel completeness for $\mathbf{GL}$.
- `PaperLib.Logic.Godel.deJonghSambin_fixedPoint_unique`, `PaperLib.Logic.Godel.deJonghSambin_fixedPoint_exists`: uniqueness and explicit existence of modalized fixed points in $\mathbf{GL}$.

**Literature-linked results**

- *theorem, exact match* — Defines abstract diagonalizable Hilbert-Bernays-Lob provability systems, their Peano arithmetic instantiation, modalized variable occurrences, and Sambin's explicit modal fixed-point operator. (7 declarations; Boolos 1984; Smoryński 1985; Hájek & Pudlák 1993)
- *theorem, exact match* — Proves the Carnap-Godel diagonal lemma, Tarski's undefinability of truth, Lob's theorem, Godel's first and second incompleteness theorems, and Rosser's consistency-only strengthening. (8 declarations; Löb 1955; Rosser 1936; Boolos 1984; Hájek & Pudlák 1993)
- *theorem, exact match* — Proves Segerberg's bounded finite-frame and finite-tree completeness for provability logic GL together with uniqueness and explicit existence of de Jongh-Sambin modal fixed points. (4 declarations; Solovay 1976; Bernardi 1976; Magari 1975; Boolos 1984)

**Sources**: [Boolos 1984](https://doi.org/10.1017/cbo9780511625183), *The Logic of Provability*; [Smoryński 1985](https://doi.org/10.1007/978-1-4613-8601-8), *Self-Reference and Modal Logic*; [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Löb 1955](https://doi.org/10.2307/2266895), *Solution of a problem of Leon Henkin*; [Rosser 1936](https://doi.org/10.2307/2269028), *Extensions of some theorems of Gödel and Church*; [Solovay 1976](https://doi.org/10.1007/bf02757006), *Provability interpretations of modal logic*; [Bernardi 1976](https://doi.org/10.1007/bf02123401), *The uniqueness of the fixed-point in every diagonalizable algebra*; [Magari 1975](https://doi.org/10.1007/bf02125226), *The fixed-point theorem for diagonalizable algebras*


### Gödel–Löb Frame Correspondence, Finite Tree FMP, Decidability, and de Jongh–Sambin Fixed Points

`PaperLib.Logic.Godel.ProvabilityModalGLTree.TreeFixedPoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Godel/ProvabilityModalGLTree/TreeFixedPoint.lean) · 47 public theorems · 18 definitions · 1,383 lines

This module develops the Kripke semantics, finite model property, decision procedure, and explicit modalized fixed-point theory of Gödel–Löb provability logic $\mathbf{GL}$ over `UnimodalFormula` and `UnimodalFormula.DerivesGL`. All results use standard Lean axioms.

**Main definitions**

- `PaperLib.Logic.ParsonsGLDialectica.loebSchema`: Löb's axiom schema $\Box(\Box\varphi \to \varphi) \to \Box\varphi$ for an arbitrary formula $\varphi$.
- `PaperLib.Logic.ParsonsGLDialectica.IsFiniteIrreflTransTree`: finite irreflexive transitive rooted Kripke trees with linearly ordered predecessor chains.
- `PaperLib.Logic.ParsonsGLDialectica.decideGL`: computable decision procedure for $\mathbf{GL}$ via bounded finite transitive irreflexive frames.
- `PaperLib.Logic.ParsonsGLDialectica.IsModalizedIn`: predicate stating that a propositional variable occurs only within the scope of $\Box$.
- `PaperLib.Logic.ParsonsGLDialectica.substMixed`: heterogeneous simultaneous variable substitution.
- `PaperLib.Logic.ParsonsGLDialectica.fixedPointFormula`: Sambin's explicit constructive fixed-point synthesis for formulas modalized in a variable.

**Main results**

- `PaperLib.Logic.ParsonsGLDialectica.frameValid_loebSchema_of_transitiveConvWF`, `PaperLib.Logic.ParsonsGLDialectica.modalGL_lobAxiom_iff_transitiveConvWF`, `PaperLib.Logic.ParsonsGLDialectica.modalGL_lobSchema_iff_transitiveConvWF`, `PaperLib.Logic.ParsonsGLDialectica.finite_trans_convWF_iff_finite_trans_irrefl`: frame correspondence for Löb's axiom and finite equivalence between transitive converse well-foundedness and transitive irreflexivity.
- `PaperLib.Logic.ParsonsGLDialectica.exists_segerberg_fin_trans_irrefl_countermodel_card_le`, `PaperLib.Logic.ParsonsGLDialectica.modalGL_finiteIrreflexiveTree_complete_fmp`, `PaperLib.Logic.ParsonsGLDialectica.decideGL_eq_true_iff`: Segerberg bounded completeness, finite irreflexive transitive tree completeness, strong finite model property, and decidability of $\mathbf{GL}$.
- `PaperLib.Logic.ParsonsGLDialectica.derivesGL_boxdot_iff_imp_subst_iff`, `PaperLib.Logic.ParsonsGLDialectica.derivesGL_box_iff_imp_subst_iff_of_modalized`, `PaperLib.Logic.ParsonsGLDialectica.uniqueness_of_modalized_fixedPoint`, `PaperLib.Logic.ParsonsGLDialectica.deJonghSambin_explicitModalized_fixedPoint`: Bernardi–Sambin substitution congruence, uniqueness of fixed points, and the de Jongh–Sambin explicit fixed-point theorem.
- `PaperLib.Logic.ParsonsGLDialectica.fixedPoint_godelSentence`, `PaperLib.Logic.ParsonsGLDialectica.fixedPoint_henkinSentence`, `PaperLib.Logic.ParsonsGLDialectica.fixedPoint_boxNeg`, `PaperLib.Logic.ParsonsGLDialectica.fixedPoint_twoBoxExample`, `PaperLib.Logic.ParsonsGLDialectica.no_fixedPoint_of_neg_var`: concrete computed fixed points and non-existence of a fixed point for $\neg p$.

**Literature-linked results**

- *theorem, exact match* — Defines the Lob schema, finite irreflexive transitive trees, the bounded GL decision procedure, modalized variable occurrences, and the explicit de Jongh-Sambin fixed-point formula. (5 declarations; Boolos 1984; Smoryński 1985)
- *theorem, exact match* — Establishes Kripke frame correspondence of Lob's axiom with transitive converse well-foundedness, Segerberg's finite tree completeness and exponential model bound, and decidability of GL. (6 declarations; Löb 1955; Solovay 1976; Boolos 1984)
- *theorem, exact match* — Proves Bernardi-Sambin boxed substitution congruence, uniqueness and explicit construction of modalized fixed points in GL, and specializations to the Godel and Henkin sentences. (7 declarations; Bernardi 1976; Magari 1975; Boolos 1984)

**Sources**: [Boolos 1984](https://doi.org/10.1017/cbo9780511625183), *The Logic of Provability*; [Smoryński 1985](https://doi.org/10.1007/978-1-4613-8601-8), *Self-Reference and Modal Logic*; [Boolos 1979](https://openalex.org/W1535389901), *The Unprovability of Consistency: An Essay in Modal Logic*; [Löb 1955](https://doi.org/10.2307/2266895), *Solution of a problem of Leon Henkin*; [Solovay 1976](https://doi.org/10.1007/bf02757006), *Provability interpretations of modal logic*; [Bernardi 1976](https://doi.org/10.1007/bf02123401), *The uniqueness of the fixed-point in every diagonalizable algebra*; [Magari 1975](https://doi.org/10.1007/bf02125226), *The fixed-point theorem for diagonalizable algebras*


### De Jongh–Sambin Fixed-Point Theorem, Hilbert–Bernays–Löb Provability, and Rosser's Trick

`PaperLib.Logic.Godel.RosserProvabilityBernays.RosserFixedPoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Godel/RosserProvabilityBernays/RosserFixedPoint.lean) · 67 public theorems · 19 definitions · 1,481 lines

This module develops three foundational theorems in provability logic and first-order arithmetic, proved strictly under standard Lean axioms without `sorry` or external axiomatic pillars:

1. **De Jongh–Sambin Explicit Modal Fixed-Point Theorem** in `UnimodalFormula.DerivesGL`, including $\boxdot$-congruence, modalized $\Box$-congruence, uniqueness via `DerivesGL.loeb_rule`, Sambin's single-box reduction, the full inductive construction over `boxWeight` via `Option P`, Gödel and Henkin specializations, and semantic characterization on finite irreflexive transitive trees.
2. **Abstract Hilbert–Bernays–Löb Provability** over an arbitrary first-order language `L : Language.{u, v}`, deriving formalized Löb's theorem, Löb's rule, abstract second incompleteness, and arithmetical soundness of `UnimodalFormula.DerivesGL ∅`, together with a concrete instantiation on any `ArithTheoryPresentation` extending `peanoTheory`.
3. **Rosser's Witness-Comparison Trick and Consistency-Only Incompleteness**, abstracting bounded proof/refutation witness predicates to derive semantic independence from syntactic consistency alone, then instantiating them concretely via ordered $\Delta_0$-predicates on extensions of `peanoTheory` (including the non-$\omega$-consistent theory `PA + ¬Con(PA)`).

**Main definitions**

- `PaperLib.Logic.EliasHajekSambin.IsModalizedIn`, `PaperLib.Logic.EliasHajekSambin.substVar`, `PaperLib.Logic.EliasHajekSambin.substMap`, `PaperLib.Logic.EliasHajekSambin.boxWeight`, `PaperLib.Logic.EliasHajekSambin.fixedPointFormula`: modalized variable occurrences, substitution, box-weight complexity, and explicit de Jongh–Sambin fixed-point formulas.
- `PaperLib.Logic.EliasHajekSambin.HilbertBernaysProvability`, `PaperLib.Logic.EliasHajekSambin.HilbertBernaysProvability.realizeModal`, `PaperLib.Logic.EliasHajekSambin.arithProvability`, `PaperLib.Logic.EliasHajekSambin.peanoHilbertBernaysProvability`: abstract HBL provability systems, modal realizations, and concrete arithmetical instances.
- `PaperLib.Logic.EliasHajekSambin.RosserProvability`, `PaperLib.Logic.EliasHajekSambin.posPrfDelta0`, `PaperLib.Logic.EliasHajekSambin.negProvFormula`, `PaperLib.Logic.EliasHajekSambin.negPrfDelta0`, `PaperLib.Logic.EliasHajekSambin.rosserProvFormula`, `PaperLib.Logic.EliasHajekSambin.arithRosserProvability`: abstract Rosser witness-comparison systems and their concrete $\Delta_0$-arithmetization in extensions of `peanoTheory`.

**Main results**

- `PaperLib.Logic.EliasHajekSambin.derivesGL_boxdot_iff_substVar`, `PaperLib.Logic.EliasHajekSambin.derivesGL_box_iff_substVar_of_isModalizedIn`, `PaperLib.Logic.EliasHajekSambin.derivesGL_unique_fixedPoint_of_isModalizedIn`, `PaperLib.Logic.EliasHajekSambin.sambin_singleBox_fixedPoint`, `PaperLib.Logic.EliasHajekSambin.deJonghSambin_modalizedUniqueFixedPoint`, `PaperLib.Logic.EliasHajekSambin.fixedPointFormula_neg_box_iff`, `PaperLib.Logic.EliasHajekSambin.fixedPointFormula_box_iff`, `PaperLib.Logic.EliasHajekSambin.fixedPointFormula_iff_forall_finite_trans_irrefl_tree`: explicit modal fixed-point theorem, uniqueness, specializations, and finite-tree characterization.
- `PaperLib.Logic.EliasHajekSambin.HilbertBernaysProvability.formalized_loeb`, `PaperLib.Logic.EliasHajekSambin.HilbertBernaysProvability.loeb_rule`, `PaperLib.Logic.EliasHajekSambin.HilbertBernaysProvability.godel2`, `PaperLib.Logic.EliasHajekSambin.HilbertBernaysProvability.arithmetical_soundness_GL`, `PaperLib.Logic.EliasHajekSambin.peanoHilbertBernaysProvability_consistent`: formalized Löb, abstract second incompleteness, arithmetical soundness of $\mathbf{GL}$, and consistency of the Peano instance.
- `PaperLib.Logic.EliasHajekSambin.RosserProvability.exists_semanticallyIndependent`, `PaperLib.Logic.EliasHajekSambin.rosserSentence_independent_consistentOnly`, `PaperLib.Logic.EliasHajekSambin.peano_not_conSentence_rosser_independent`: abstract and concrete Rosser first incompleteness without $\omega$-consistency.

**Literature-linked results**

- *theorem, exact match* — Defines modalized occurrences and box-weight, Sambin's inductive fixed-point formula, abstract Hilbert-Bernays-Lob provability systems, and Rosser witness-comparison provability in PA. (8 declarations; Boolos 1984; Hájek & Pudlák 1993; Rosser 1936)
- *theorem, exact match* — Proves uniqueness, Sambin's single-box reduction, and the full explicit de Jongh-Sambin modal fixed-point theorem in GL together with finite-tree semantic characterization. (8 declarations; Bernardi 1976; Magari 1975; Boolos 1984)
- *theorem, exact match* — Proves formalized Lob, Godel's second incompleteness theorem, arithmetical soundness of GL, and Rosser's first incompleteness theorem under simple syntactic consistency (including PA + not Con(PA)). (7 declarations; Rosser 1936; Löb 1955; Solovay 1976; Hájek & Pudlák 1993)

**Sources**: [Boolos 1984](https://doi.org/10.1017/cbo9780511625183), *The Logic of Provability*; [Smoryński 1985](https://doi.org/10.1007/978-1-4613-8601-8), *Self-Reference and Modal Logic*; [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Rosser 1936](https://doi.org/10.2307/2269028), *Extensions of some theorems of Gödel and Church*; [Bernardi 1976](https://doi.org/10.1007/bf02123401), *The uniqueness of the fixed-point in every diagonalizable algebra*; [Magari 1975](https://doi.org/10.1007/bf02125226), *The fixed-point theorem for diagonalizable algebras*; [Löb 1955](https://doi.org/10.2307/2266895), *Solution of a problem of Leon Henkin*; [Solovay 1976](https://doi.org/10.1007/bf02757006), *Provability interpretations of modal logic*


