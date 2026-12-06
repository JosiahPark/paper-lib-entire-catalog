# Linear Logic

Area `PaperLib.Logic.LinearLogic` of DeepMind's PaperLib: 11 modules, 973 public theorems, 215 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AffineAlgebra` | 212 | Affine Algebras and Affine Sets |
| `Antithesis` | 95 | Antithesis Translation and Complemented Subsets |
| `BaseExtension` | 57 | Base-Extension Semantics for IMALL |
| `Calculus` | 85 | First-Order Intuitionistic Linear Logic: Syntax and Sequent Calculus |
| `CographFormula` | 37 | Cograph Formulas, ACU Structural Equivalence, and Duffin's Characterization |
| `GraphOpenDeduction` | 99 | Open Deduction and Deep Inference on Finite Vertex-Labeled Graphs |
| `IMELL` | 91 | Intuitionistic Multiplicative--Exponential Linear Logic ($\mathrm{IMELL}$) |
| `MALL` | 89 | Multiplicative--Additive Classical Linear Logic ($\mathrm{MALL}$) |
| `PhaseSpace` | 49 | Intuitionistic Phase Spaces and Phase Closure Operators |
| `ProbabilisticCoherence` | 70 | Probabilistic Coherence Spaces and Total Coherence Spaces |
| `Semantics` | 89 | Phase, Residuated, and Kripke Semantics for First-Order ILL |

### Affine Algebras and Affine Sets

`PaperLib.Logic.LinearLogic.AffineAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/LinearLogic/AffineAlgebra.lean) · 212 public theorems · 24 definitions · 1,465 lines

This module develops the order-theoretic algebraic semantics of classical affine logic—complete affine algebras (`LinearLogic.AffineAlgebra`) and affine-valued subsets (`LinearLogic.AffineSet`)— following Girard (1987) and Shulman (2022, *Bull. Symb. Log.* 28(3)).

**Main declarations**

- `LinearLogic.AffineAlgebra`: typeclass of complete affine algebras.
- `LinearLogic.AffineAlgebra.mor`, `LinearLogic.AffineAlgebra.whynot`, `LinearLogic.AffineAlgebra.liniff`, `LinearLogic.AffineAlgebra.Valid`, `LinearLogic.AffineAlgebra.ofBool`, `LinearLogic.AffineAlgebra.bigMand`, `LinearLogic.AffineAlgebra.bigMor`: derived operations and complete algebraic calculus, including `iSup_mand_distrib`, `sup_mand_distrib`, `le_neg_iff_le_neg`, `neg_le_iff_neg_le`, `linimp_neg`, `linimp_neg_comm`, `le_iff_linimp_eq_top`, `mand_mor_le`, `ofCourse_mand`, `mand_ofCourse_whynot_le`, `whynot_mor`, and `bigMor_append`.
- `LinearLogic.AffineSet.subset`, `LinearLogic.AffineSet.compl`, `LinearLogic.AffineSet.mcap`, `LinearLogic.AffineSet.mcup`, `LinearLogic.AffineSet.acap`, `LinearLogic.AffineSet.acup`, `LinearLogic.AffineSet.bang`, `LinearLogic.AffineSet.whynotSet`, `LinearLogic.AffineSet.iInterFam`, `LinearLogic.AffineSet.iUnionFam`, `LinearLogic.AffineSet.univ`, `LinearLogic.AffineSet.empty`, `LinearLogic.AffineSet.bigMcap`, `LinearLogic.AffineSet.bigMcup`, `LinearLogic.AffineSet.isDecidable`: `Ω`-valued subset operations and internal inclusion/complement/decidability calculus (`bigMcup_snoc`, `bigMcup_append`).
- `LinearLogic.AffineAlgebra.ofCompleteBooleanAlgebra`, `LinearLogic.AffineAlgebra.instAffineAlgebraBool` (`bool_excluded_middle`, `bool_mand_eq_inf`), `LinearLogic.AffineAlgebra.instAffineAlgebraProp`, `LinearLogic.AffineAlgebra.instAffineAlgebraFin3`, `LinearLogic.AffineAlgebra.exists_not_boolean_fin3`: Boolean models and three-element separation witness.

**Literature-linked results**

- *theorem, close match* — Order-theoretic calculus of classical affine logic, De Morgan and exponential laws, internal inclusion and decidability properties of affine subsets, and separation of multiplicative from additive connectives on Fin 3. (28 declarations; Shulman 2022)

**Sources**: [Shulman 2022](https://doi.org/10.1017/bsl.2022.28), *Affine logic for constructive mathematics*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Antithesis Translation and Complemented Subsets

`PaperLib.Logic.LinearLogic.Antithesis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/LinearLogic/Antithesis.lean) · 95 public theorems · 20 definitions · 812 lines

This module formalizes Shulman's antithesis translation from affine linear logic into intuitionistic/constructive logic, together with the corresponding calculus of complemented subsets.

**Main definitions**

- `PaperLib.LinearLogic.AntithesisProp`: pairs `(pos, neg)` with `pos → ¬ neg`, with `ofProp`, `CompleteLattice`, and `AffineAlgebra` instances.
- `PaperLib.LinearLogic.ComplementedSet`: pairs `(pos, neg)` of subsets of `X` with `∀ x, x ∈ pos → x ∉ neg`, equipped with `subset`, `compl`, `mcap`, `mcup`, `acap`, `acup`, `bang`, `whynotSet`, `univ`, `empty`, `iInterFam`, `iUnionFam`, `bigMcap`, `bigMcup`, and the equivalence `equivFun : ComplementedSet X ≃ (X → AntithesisProp)`.

**Main results**

- `PaperLib.LinearLogic.AntithesisProp.instCompleteLattice`, `PaperLib.LinearLogic.AntithesisProp.instAffineAlgebra`: constructive complete lattice and affine algebra instances on `AntithesisProp`.
- `PaperLib.LinearLogic.AntithesisProp.valid_iff`, `PaperLib.LinearLogic.AntithesisProp.valid_linimp_iff`, `PaperLib.LinearLogic.AntithesisProp.valid_linimp_whynot_iff`, coordinate `@[simp]` lemmas (`pos_*`, `neg_*`), and non-Boolean separation witnesses `exists_not_boolean` and `exists_ofCourse_lt`.
- `PaperLib.LinearLogic.ComplementedSet.subset_iff_valid_affineSet`, `equivFun_*`, `neg_bigMcup`, `valid_subset_whynot_iff`, and `valid_subset_whynot_complemented_iff`: transport of all complemented-subset operations into `LinearLogic.AffineSet`.

**Literature-linked results**

- *theorem, close match* — Constructive affine-algebra soundness of AntithesisProp without excluded middle, non-Boolean separation witnesses, and equivalence between ComplementedSet X and X -> AntithesisProp. (21 declarations; Shulman 2022)

**Sources**: [Shulman 2022](https://doi.org/10.1017/bsl.2022.28), *Affine logic for constructive mathematics*; [Blass 1992](https://doi.org/10.1016/0168-0072(92)90073-9), *A game semantics for linear logic*


### Base-Extension Semantics for IMALL

`PaperLib.Logic.LinearLogic.BaseExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/LinearLogic/BaseExtension.lean) · 57 public theorems · 18 definitions · 1,404 lines

This module formalizes the syntax, natural deduction calculus, substructural atomic bases, and base-extension semantics (B-eS) of Intuitionistic Multiplicative-Additive Linear Logic (IMALL), and proves the Soundness and Completeness theorems under standard Lean axioms.

**Main declarations**

- `LinearLogic.IMALLFormula`: inductive syntax of IMALL formulas over atomic propositions `α`, with `varFinset`, `subformulas`, and functorial variable renaming `map`.
- `LinearLogic.IMALLDeriv`: natural deduction calculus `Γ ⊢ φ` for IMALL (`id`, `lolliIntro`, `lolliElim`, `tensorIntro`, `tensorElim`, `plusInl`, `plusInr`, `plusElim`, `withIntro`, `withFst`, `withSnd`, `oneIntro`, `oneElim`, `zeroElim`), together with derived `IMALLDeriv.cut` and `IMALLDeriv.map`.
- `LinearLogic.LinearAtomicRule`, `LinearLogic.LinearAtomicBase`, `LinearLogic.LinearBaseDerives`: grouped atomic natural deduction rules (`axiomRule`, `rule`), atomic bases, and linear base derivability `S ⊢_B p`, with monotonicity (`LinearBaseDerives.mono_base`) and list-indexed rule application (`LinearBaseDerives.ruleAppList`).
- `LinearLogic.IMALLFormula.BaseSupports`, `LinearLogic.IMALLFormula.BaseSupportsCtx`, `LinearLogic.IMALLFormula.BaseEntailsIn`, `LinearLogic.IMALLFormula.BaseEntails`: resource-indexed base-extension support and semantic entailment.
- `LinearLogic.IMALLDeriv.baseEntails`: Soundness of IMALL natural deduction with respect to base-extension entailment, plus `LinearLogic.IMALLFormula.not_sound_atomicZero_clause` establishing sharpness of surrounding-resource quantification in the additive-zero clause.
- `LinearLogic.IMALLFormula.BaseEntails.imallDeriv`, `LinearLogic.IMALLFormula.imallDeriv_iff_baseEntails`: Completeness and exact equivalence for infinite atomic types `[Infinite α]`.

**Literature-linked results**

- *theorem, close match* — Derived cut (substitution), functorial variable renaming, and additive-falsum elimination with surrounding multiset context in IMALL natural deduction. (3 declarations; Negri 2002)
- *theorem, close match* — Monotonicity under base extension, soundness and completeness of IMALL natural deduction with respect to base-extension semantics over infinite atom carriers, and sharpness of surrounding-resource quantification in the additive-zero clause. (8 declarations; Gheorghiu, Gu & Pym 2023; Gheorghiu, Gu & Pym 2024)

**Sources**: [Negri 2002](https://doi.org/10.1007/s001530100136), *A normalizing system of natural deduction for intuitionistic linear logic*; [Gheorghiu, Gu & Pym 2023](https://doi.org/10.48550/arxiv.2306.05106), *Proof-theoretic Semantics for Intuitionistic Multiplicative Linear Logic (Extended Abstract)*; [Gheorghiu, Gu & Pym 2024](https://doi.org/10.46298/entics.14727), *Inferentialist Resource Semantics*; [Troelstra 1995](https://doi.org/10.1016/0168-0072(93)e0078-3), *Natural deduction for intuitionistic linear logic*


### First-Order Intuitionistic Linear Logic: Syntax and Sequent Calculus

`PaperLib.Logic.LinearLogic.Calculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/LinearLogic/Calculus.lean) · 85 public theorems · 11 definitions · 1,094 lines

This module develops the syntax and Gentzen sequent calculus for first-order intuitionistic linear logic ($\mathrm{ILL}$) over an arbitrary `FirstOrder.Language`, using locally nameless binding via `Option α` for quantified formulas:

1. **Formulas and derived connectives (`LinearLogic.ILLFormula`)**: atomic formulas `atom R ts`, constants `zero`, `one`, `top`, multiplicatives `tensor` ($\otimes$) and `lolli` ($\multimap$), additives `awith` ($\mathbin{\&}$) and `oplus` ($\oplus$), exponential `bang` ($\oc$), and locally nameless quantifiers `all` and `ex`, together with linear negation `ILLFormula.neg` and linear equivalence `ILLFormula.lequiv`.
2. **Variable relabelling, substitution, and instantiation**: `ILLFormula.relabel`, `ILLFormula.liftSubst`, `ILLFormula.subst`, and `ILLFormula.inst`, with algebraic simplification lemmas (`relabel_id`, `relabel_comp`, `subst_var`, `subst_comp`, `relabel_subst`, `subst_relabel`, `relabel_inst`, `subst_inst`).
3. **Sequent calculus and structural/congruence theory (`LinearLogic.ILLDeriv`)**: multiset-context derivations `ILLDeriv L Ax Γ C` parameterized by a polymorphic single-premise axiom schema `Ax`, provability `ILLProves`, linear equivalence `ILLEquiv`, relabelling closure `IsRelabelClosed`, monotonicity and relabelling of derivations, equivalence and full congruence laws for `ILLEquiv`, and core pure-$\mathrm{ILL}$ derivations and equivalences.

**Main declarations**

- `LinearLogic.ILLFormula`, `LinearLogic.ILLFormula.neg`, `LinearLogic.ILLFormula.lequiv`: first-order $\mathrm{ILL}$ formulas and derived linear negation and equivalence.
- `LinearLogic.ILLFormula.relabel`, `LinearLogic.ILLFormula.liftSubst`, `LinearLogic.ILLFormula.subst`, `LinearLogic.ILLFormula.inst`: capture-avoiding variable renaming, simultaneous term substitution, and single-variable instantiation.
- `LinearLogic.ILLDeriv`, `LinearLogic.ILLProves`, `LinearLogic.ILLEquiv`, `LinearLogic.IsRelabelClosed`: first-order $\mathrm{ILL}$ sequent calculus, theoremhood, linear equivalence, and relabelling closure of axiom schemas.
- `LinearLogic.ILLDeriv.mono`, `LinearLogic.ILLDeriv.relabel`, `LinearLogic.ILLDeriv.mp`, `LinearLogic.ILLDeriv.cut1`, `LinearLogic.ILLDeriv.of_lequiv`, `LinearLogic.ILLDeriv.lequiv_of_both`, `LinearLogic.ILLDeriv.weaken_zero`, `LinearLogic.ILLDeriv.weaken_neg`: structural and derived sequent rules.
- `LinearLogic.ILLEquiv.refl`, `LinearLogic.ILLEquiv.symm`, `LinearLogic.ILLEquiv.trans`, `LinearLogic.ILLEquiv.mp`, `LinearLogic.ILLEquiv.mpr`, `LinearLogic.ILLEquiv.replace_left`, `LinearLogic.ILLEquiv.replace_right`, and the congruence theorems (`tensor_congr`, `awith_congr`, `oplus_congr`, `lolli_congr`, `neg_congr`, `bang_congr`, `all_congr`, `ex_congr`).
- `LinearLogic.ILLDeriv.to_neg_neg`, `LinearLogic.ILLDeriv.neg_contrapose`, `LinearLogic.ILLDeriv.neg_neg_mono`, `LinearLogic.ILLDeriv.neg_neg_neg_lequiv_neg`, `LinearLogic.ILLDeriv.bang_mono`, `LinearLogic.ILLDeriv.bang_bang_lequiv_bang`, `LinearLogic.ILLDeriv.zero_lequiv_bang_zero`, `LinearLogic.ILLDeriv.one_lequiv_bang_one`, `LinearLogic.ILLDeriv.bang_lolli_bang_of_single`: core $\mathrm{ILL}$ derivations and equivalences.

**Literature-linked results**

- *theorem, close match* — Structural, relabelling, congruence, contraposition, triple-negation, and exponential comonad laws in first-order intuitionistic linear logic. (26 declarations; Okada & Terui 1999)

**Sources**: [Okada & Terui 1999](https://doi.org/10.2307/2586501), *The finite model property for various fragments of intuitionistic linear logic*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*; Hodges 1997, *A Shorter Model Theory*


### Cograph Formulas, ACU Structural Equivalence, and Duffin's Characterization

`PaperLib.Logic.LinearLogic.CographFormula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/LinearLogic/CographFormula.lean) · 37 public theorems · 12 definitions · 1,005 lines

This PaperLib module develops propositional literals with involutive duality, unit-par-tensor cograph formulas over an arbitrary label type `L : Type u`, their associative-commutative-unital (ACU) structural equivalence, and their semantics as finite vertex-labeled simple graphs `SimpleGraph.FinVertexLabeledGraph L`.

**Main definitions**

- `LinearLogic.Literal`, `LinearLogic.Literal.dual`: propositional literals with involutive duality.
- `LinearLogic.CographFormula`, `LinearLogic.CographFormula.neg`, `LinearLogic.CographFormula.IsUnitFree`, `LinearLogic.CographFormula.atomCount`: unit-par-tensor cograph formulas, De Morgan negation, unit-freeness, and atom count.
- `LinearLogic.CographFormula.Equiv`: associative-commutative-unital (ACU) structural equivalence on cograph formulas.
- `LinearLogic.CographFormula.toGraph`, `LinearLogic.CographFormula.toGraphNegIso`: finite vertex-labeled graph semantics of cograph formulas and canonical De Morgan duality isomorphism.

**Main results**

- `LinearLogic.Literal.dual_involutive`, `LinearLogic.Literal.dual_ne_self`: involutive and fixed-point-free properties of literal duality.
- `LinearLogic.CographFormula.neg_neg`, `LinearLogic.CographFormula.isUnitFree_neg`, `LinearLogic.CographFormula.atomCount_neg`, `LinearLogic.CographFormula.IsUnitFree.atomCount_pos`: involutivity of De Morgan negation, preservation of unit-freeness and atom count, and positivity of atom count for unit-free formulas.
- `LinearLogic.CographFormula.Equiv.unit_par`, `LinearLogic.CographFormula.Equiv.unit_tens`, `LinearLogic.CographFormula.Equiv.neg`, `LinearLogic.CographFormula.Equiv.atomCount_eq`: left-unit laws, negation congruence, and atom-count invariance under ACU equivalence.
- `LinearLogic.CographFormula.toGraph_card`, `LinearLogic.CographFormula.toGraph_neg`, `LinearLogic.CographFormula.toGraph_isCograph`: vertex cardinality, strict De Morgan duality, and cograph (`P₄`-free) property of `φ.toGraph`.
- `LinearLogic.CographFormula.equiv_unit_of_atomCount_eq_zero`, `LinearLogic.CographFormula.exists_isUnitFree_equiv`, `LinearLogic.CographFormula.Equiv.toGraph_equiv`, `LinearLogic.CographFormula.equiv_iff_toGraph_equiv`: unit elimination and exact soundness and completeness of ACU structural equivalence with respect to labeled graph isomorphism.
- `LinearLogic.CographFormula.exists_toGraph_equiv_iff_isCograph`: Duffin's representation theorem characterizing finite vertex-labeled cographs by cograph formulas.

**Sources**: [Blass 1992](https://doi.org/10.1016/0168-0072(92)90073-9), *A game semantics for linear logic*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*


### Open Deduction and Deep Inference on Finite Vertex-Labeled Graphs

`PaperLib.Logic.LinearLogic.GraphOpenDeduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/LinearLogic/GraphOpenDeduction.lean) · 99 public theorems · 44 definitions · 1,231 lines

This module develops the graph-theoretic open-deduction framework for multiplicative linear logic with graphical formulas represented as finite vertex-labeled simple graphs `SimpleGraph.FinVertexLabeledGraph L` over an arbitrary label type `L : Type u`, including $n$-ary parallel and tensor connectives, linear implication, involutive rule dualization, open-deduction derivation trees closed under context composition, canonical deep-inference rules, and standard graph proof systems (`GS`, `SGS↓`, `SGS↑`, `SGS`, `GS+`). All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `LinearLogic.graphBigPar`, `LinearLogic.graphBigTens`, `LinearLogic.graphImp`: $n$-ary parallel and tensor modular compositions into `⊥` and `⊤`, and linear implication `(G.dual inv).par H`.
- `LinearLogic.graphBigParZeroIso`, `LinearLogic.graphBigTensZeroIso`, `LinearLogic.graphBigParOneIso`, `LinearLogic.graphBigTensOneIso`, `LinearLogic.graphBigParTwoIso`, `LinearLogic.graphBigTensTwoIso`, `LinearLogic.graphBigParSuccIso`, `LinearLogic.graphBigTensSuccIso`: canonical labeled graph isomorphisms for $n$-ary compositions at arities `0`, `1`, `2`, and `n + 1`.
- `LinearLogic.GraphRule`, `LinearLogic.RuleSystem`, `LinearLogic.GraphRule.dual`: single-premise, single-conclusion graph inference rules, rule systems, and involutive rule dualization.
- `LinearLogic.OpenDeriv`, `LinearLogic.OpenDeriv.length`, `LinearLogic.OpenDeriv.AllGraphs`, `LinearLogic.OpenDeriv.mono`, `LinearLogic.OpenDeriv.dual`, `LinearLogic.OpenDeriv.isoLeft`, `LinearLogic.OpenDeriv.isoRight`, `LinearLogic.OpenDeriv.par`, `LinearLogic.OpenDeriv.tens`, `LinearLogic.OpenDeriv.plug`: open-deduction derivation trees, length, universal graph predicates, system monotonicity, dualization, and derived context-closure combinators.
- `LinearLogic.OpenDerives`, `LinearLogic.OpenProves`, `LinearLogic.RuleDerivable`, `LinearLogic.RuleAdmissible`: propositional derivability, provability, rule derivability, and rule admissibility.
- `LinearLogic.ruleAidr`, `LinearLogic.ruleAiur`, `LinearLogic.ruleIdr`, `LinearLogic.ruleIur`, `LinearLogic.ruleSsdr`, `LinearLogic.ruleSsur`, `LinearLogic.ruleSwir`, `LinearLogic.rulePdr`, `LinearLogic.rulePur`, `LinearLogic.ruleGdr`, `LinearLogic.ruleGur`: canonical deep-inference atomic identity/cut, general identity/cut, super-switch, classical switch, prime, and general graph rules.
- `LinearLogic.systemGS`, `LinearLogic.systemSGSd`, `LinearLogic.systemSGSu`, `LinearLogic.systemSGS`, `LinearLogic.systemGSplus`: cut-free, symmetric, and intermediate graphical proof systems.

**Main results**

- `LinearLogic.dual_graphBigPar`, `LinearLogic.dual_graphBigTens`, `LinearLogic.dual_graphImp`: De Morgan duality identities for $n$-ary parallel/tensor compositions and linear implication.
- `LinearLogic.GraphRule.dual_dual`: involutivity of rule dualization under involutive label maps.
- `LinearLogic.OpenDeriv.AllGraphs.premise`, `LinearLogic.OpenDeriv.AllGraphs.conclusion`, `LinearLogic.OpenDeriv.AllGraphs.mono`, `LinearLogic.OpenDeriv.length_mono`, `LinearLogic.OpenDeriv.length_dual`, `LinearLogic.OpenDeriv.length_isoLeft`, `LinearLogic.OpenDeriv.length_isoRight`, `LinearLogic.OpenDeriv.length_par`, `LinearLogic.OpenDeriv.length_tens`, `LinearLogic.OpenDeriv.length_plug`: universal-predicate and length-preservation theorems for derivation combinators.
- `LinearLogic.OpenDerives.refl`, `LinearLogic.OpenDerives.of_iso`, `LinearLogic.OpenDerives.of_step`, `LinearLogic.OpenDerives.trans`, `LinearLogic.OpenDerives.mono`, `LinearLogic.OpenDerives.par`, `LinearLogic.OpenDerives.tens`, `LinearLogic.OpenDerives.plug`, `LinearLogic.OpenDerives.compose`, `LinearLogic.OpenProves.of_iso`, `LinearLogic.OpenProves.mono`, `LinearLogic.RuleDerivable.of_mem`, `LinearLogic.RuleAdmissible.of_derivable`, `LinearLogic.RuleAdmissible.of_mem`: structural closure of derivability, provability, and admissibility.
- `LinearLogic.rulePdr_imp_ruleGdr`, `LinearLogic.rulePur_imp_ruleGur`, `LinearLogic.dual_ruleAidr`, `LinearLogic.dual_ruleAiur`, `LinearLogic.dual_ruleIdr`, `LinearLogic.dual_ruleIur`, `LinearLogic.dual_ruleSsdr`, `LinearLogic.dual_ruleSsur`, `LinearLogic.dual_rulePdr`, `LinearLogic.dual_rulePur`, `LinearLogic.dual_ruleGdr`, `LinearLogic.dual_ruleGur`: prime-to-general implications and exact up/down rule dualities.
- `LinearLogic.systemGS_subset_systemSGS`, `LinearLogic.systemSGSu_subset_systemSGS`, `LinearLogic.systemGS_subset_systemGSplus`, `LinearLogic.systemGSplus_subset_systemSGS`, `LinearLogic.systemSGS_eq_union`: inclusions and union decomposition of `GS`, `GS+`, and `SGS`.

**Literature-linked results**

- *theorem, close match* — De Morgan dualities for n-ary graph connectives, involutive rule dualization, context-plugging closure of open-deduction derivations, inclusions among GS/GS+/SGS, and exact up/down rule dualities. (29 declarations; Acclavio, Horne & Straßburger 2022)

**Sources**: [Acclavio, Horne & Straßburger 2022](https://doi.org/10.46298/lmcs-18(4:1)2022), *An Analytic Propositional Proof System on Graphs*; [Guglielmi 2007](https://doi.org/10.1145/1182613.1182614), *A system of interaction and structure*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*


### Intuitionistic Multiplicative--Exponential Linear Logic ($\mathrm{IMELL}$)

`PaperLib.Logic.LinearLogic.IMELL` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/LinearLogic/IMELL.lean) · 91 public theorems · 20 definitions · 1,111 lines

This module formalizes the syntax and Gentzen-style sequent calculus for unit-free Intuitionistic Multiplicative--Exponential Linear Logic ($\mathrm{IMELL}$):

- `LinearLogic.IMELLFormula`: inductive type of $\mathrm{IMELL}$ formulas over propositional atoms `α` with multiplicative conjunction (`tensor`), linear implication (`lolli`), and the exponential modality (`bang`).
- `LinearLogic.IMELLFormula.isBang`, `LinearLogic.IMELLFormula.degree`, `LinearLogic.IMELLFormula.ImmediateSubformula`, `LinearLogic.IMELLFormula.IsSubformula`, `LinearLogic.IMELLFormula.subformulas`, `LinearLogic.IMELLFormula.atomsFinset`, and `LinearLogic.IMELLFormula.map`: exponential predicate, syntactic degree, subformula relation and finset, atom support, and functorial variable renaming.
- `LinearLogic.IMELLFormula.evalProp`: forgetful classical propositional interpretation of $\mathrm{IMELL}$ formulas.
- `LinearLogic.IMELLDeriv` and `LinearLogic.IMELLProves`: sequent calculus derivation trees (identity, cut, tensor left/right, linear implication left/right, dereliction, promotion, exponential weakening, and exponential contraction) and the induced provability predicate.
- `LinearLogic.IMELLDeriv.castContext`, `LinearLogic.IMELLDeriv.map`, `LinearLogic.IMELLDeriv.weakMultiset`, canonical non-vacuity derivations (`tensorComm`, `digging`, `derelictionId`, `bangCojoin`, `unitSim`), and non-provability of atomic sequents from the empty context (`LinearLogic.not_imellProves_empty_atom`).

**Main declarations**

- `LinearLogic.IMELLFormula`, `LinearLogic.IMELLFormula.isBang`, `LinearLogic.IMELLFormula.degree`, `LinearLogic.IMELLFormula.ImmediateSubformula`, `LinearLogic.IMELLFormula.IsSubformula`, `LinearLogic.IMELLFormula.subformulas`, `LinearLogic.IMELLFormula.atomsFinset`, `LinearLogic.IMELLFormula.map`, `LinearLogic.IMELLFormula.evalProp`.
- `LinearLogic.IMELLDeriv`, `LinearLogic.IMELLProves`, `LinearLogic.IMELLDeriv.castContext`, `LinearLogic.IMELLDeriv.castContext_def`, `LinearLogic.IMELLDeriv.castContext_refl`, `LinearLogic.IMELLDeriv.castSuccedent`, `LinearLogic.IMELLDeriv.castSuccedent_def`, `LinearLogic.IMELLDeriv.castSuccedent_refl`, `LinearLogic.IMELLDeriv.map`, `LinearLogic.IMELLDeriv.map_ax`, `LinearLogic.IMELLDeriv.map_cut`, `LinearLogic.IMELLDeriv.map_tensorR`, `LinearLogic.IMELLDeriv.map_tensorL`, `LinearLogic.IMELLDeriv.map_lolliL`, `LinearLogic.IMELLDeriv.map_bangL`, `LinearLogic.IMELLDeriv.map_bangR`, `LinearLogic.IMELLDeriv.map_weak`, `LinearLogic.IMELLDeriv.map_contr`, `LinearLogic.IMELLDeriv.weakMultiset`, `LinearLogic.IMELLDeriv.weakMultiset_def`, `LinearLogic.IMELLDeriv.weakMultiset_zero`, `LinearLogic.IMELLDeriv.weakMultiset_singleton`.
- `LinearLogic.IMELLDeriv.tensorComm`, `LinearLogic.IMELLDeriv.tensorComm_def`, `LinearLogic.IMELLDeriv.digging`, `LinearLogic.IMELLDeriv.digging_def`, `LinearLogic.IMELLDeriv.derelictionId`, `LinearLogic.IMELLDeriv.derelictionId_def`, `LinearLogic.IMELLDeriv.bangCojoin`, `LinearLogic.IMELLDeriv.bangCojoin_def`, `LinearLogic.IMELLDeriv.unitSim`, `LinearLogic.IMELLDeriv.unitSim_def`, `LinearLogic.IMELLDeriv.evalProp`, `LinearLogic.not_imellProves_empty_atom`.

**Literature-linked results**

- *theorem, close match* — Propositional soundness, functorial renaming, iterated exponential weakening, comonadic exponential laws, and non-provability of atomic formulas from the empty context in IMELL. (13 declarations; Okada & Terui 1999; Lafont 1997)

**Sources**: [Okada & Terui 1999](https://doi.org/10.2307/2586501), *The finite model property for various fragments of intuitionistic linear logic*; [Lafont 1997](https://doi.org/10.2307/2275637), *The finite model property for various fragments of linear logic*; [Blass 1992](https://doi.org/10.1016/0168-0072(92)90073-9), *A game semantics for linear logic*


### Multiplicative--Additive Classical Linear Logic ($\mathrm{MALL}$)

`PaperLib.Logic.LinearLogic.MALL` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/LinearLogic/MALL.lean) · 89 public theorems · 19 definitions · 1,070 lines

This module formalizes the syntax and sequent-style natural deduction calculus for propositional Multiplicative--Additive Classical Linear Logic ($\mathrm{MALL}$):

- `LinearLogic.MALLFormula`: inductive type of $\mathrm{MALL}$ formulas over propositional atoms `α` with multiplicative connectives (`tensor`, `lolli`, `parr`, `one`, `bot`) and additive connectives (`amp`, `plus`, `top`, `zero`).
- `LinearLogic.MALLFormula.neg`: linear negation $\phi^\bot \coloneqq \phi \multimap \bot$, with injectivity `LinearLogic.MALLFormula.neg_inj`.
- `LinearLogic.MALLFormula.degree`, `LinearLogic.MALLFormula.ImmediateSubformula`, `LinearLogic.MALLFormula.IsSubformula`, and `LinearLogic.MALLFormula.atomsFinset`: structural measures, subformula ordering, and atom sets.
- `LinearLogic.MALLDeriv` and `LinearLogic.MALLProves`: sequent-style natural deduction derivation trees (with all 18 constructors corresponding to the 16 inference rules of $\mathrm{MALL}$) and the provability relation.
- `LinearLogic.MALLDeriv.HasBotMinorPremises`: predicate requiring every `tensorE`, `plusE`, and `zeroE` application in a derivation to have conclusion `.bot`.
- `LinearLogic.MALLDeriv.dne`, `LinearLogic.MALLDeriv.subs`, `LinearLogic.MALLDeriv.HasBotMinorPremises.subs`, and `LinearLogic.MALLDeriv.tensorComm`: double negation elimination, admissibility of substitution (preserving `HasBotMinorPremises`), and canonical example derivations.

**Main declarations**

- `LinearLogic.MALLFormula`, `LinearLogic.MALLFormula.neg`, `LinearLogic.MALLFormula.degree`, `LinearLogic.MALLFormula.ImmediateSubformula`, `LinearLogic.MALLFormula.IsSubformula`, `LinearLogic.MALLFormula.atomsFinset`.
- `LinearLogic.MALLDeriv`, `LinearLogic.MALLProves`, `LinearLogic.MALLDeriv.HasBotMinorPremises`.
- `LinearLogic.MALLDeriv.dne`, `LinearLogic.MALLProves.dne`, `LinearLogic.MALLDeriv.subs`, `LinearLogic.MALLDeriv.HasBotMinorPremises.subs`, `LinearLogic.MALLProves.subs`, `LinearLogic.MALLDeriv.tensorComm`.

**Literature-linked results**

- *theorem, close match* — Double negation elimination and admissibility of substitution (preserving the falsum-conclusion restriction on generalized elimination rules) in classical MALL natural deduction. (7 declarations; Negri 2002; Troelstra 1995)

**Sources**: [Bucciarelli & Ehrhard 2000](https://doi.org/10.1016/s0168-0072(99)00040-8), *On phase semantics and denotational semantics in multiplicative–additive linear logic*; [Negri 2002](https://doi.org/10.1007/s001530100136), *A normalizing system of natural deduction for intuitionistic linear logic*; [Troelstra 1995](https://doi.org/10.1016/0168-0072(93)e0078-3), *Natural deduction for intuitionistic linear logic*; [Abrusci 1991](https://doi.org/10.2307/2275485), *Phase semantics and sequent calculus for pure noncommutative classical linear propositional logic*


### Intuitionistic Phase Spaces and Phase Closure Operators

`PaperLib.Logic.LinearLogic.PhaseSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/LinearLogic/PhaseSpace.lean) · 49 public theorems · 8 definitions · 504 lines

This module develops Okada's intuitionistic phase spaces over an arbitrary commutative monoid `M`: the pointwise linear implication (residuation) `LinearLogic.setLolli`, the structure `LinearLogic.IntuitionisticPhaseSpace`, the induced closure operator `LinearLogic.IntuitionisticPhaseSpace.closure` together with its `ClosureOperator (Set M)` interface, the characterization of closed sets as the range and fixed points of closure, the general construction `LinearLogic.IntuitionisticPhaseSpace.ofGenerator` from a residuation-closed family of basic sets, and canonical benchmark examples (discrete, indiscrete, and the upward-closed phase space on `Multiplicative ℕ`).

**Main declarations**

- `LinearLogic.setLolli`: pointwise linear implication `X ⊸ Y = {y | ∀ x ∈ X, x * y ∈ Y}` on subsets of a commutative monoid, with residuation adjunction and intersection laws.
- `LinearLogic.IntuitionisticPhaseSpace`: an intuitionistic phase space `(M, D_M)` on a commutative monoid `M`.
- `LinearLogic.IntuitionisticPhaseSpace.closure`, `LinearLogic.IntuitionisticPhaseSpace.toClosureOperator`: the phase closure operator and its properties (`subset_closure`, `closure_mem`, `closure_mono`, `closure_closure`, `closure_mul_subset`, `closure_mul_closure_subset`, `closure_mul_closure_eq`, `setLolli_closure_left`, `closedSets_eq_range_closure`).
- `LinearLogic.IntuitionisticPhaseSpace.ofGenerator`: phase space generated by intersections of a family closed under singleton linear implication.
- `LinearLogic.IntuitionisticPhaseSpace.discrete`, `LinearLogic.IntuitionisticPhaseSpace.indiscrete`, `LinearLogic.IntuitionisticPhaseSpace.upwardNat`: benchmark examples verifying non-triviality.

**Literature-linked results**

- *theorem, close match* — Residuation adjunction for pointwise monoid multiplication and closure-operator identities for intuitionistic phase spaces. (13 declarations; Okada & Terui 1999)

**Sources**: [Okada & Terui 1999](https://doi.org/10.2307/2586501), *The finite model property for various fragments of intuitionistic linear logic*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*


### Probabilistic Coherence Spaces and Total Coherence Spaces

`PaperLib.Logic.LinearLogic.ProbabilisticCoherence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/LinearLogic/ProbabilisticCoherence.lean) · 70 public theorems · 24 definitions · 786 lines

This module formalizes the foundational definitions and preliminary API for finite-web probabilistic coherence spaces (Girard; Danos--Ehrhard) and total probabilistic coherence spaces over the nonnegative reals `ℝ≥0`.

**Main definitions**

- `LinearLogic.polar`: polarity `P⊥` of a set of nonnegative real vectors on a finite web `S`.
- `LinearLogic.IsProbabilisticCoherenceSpace`, `LinearLogic.ProbabilisticCoherenceSpace`, `LinearLogic.ProbabilisticCoherenceSpace.dual`: predicate, bundled structure, and orthogonal dual space `X⊥` for finite-web probabilistic coherence spaces.
- `LinearLogic.tensorVec`, `LinearLogic.tensorSet`, `LinearLogic.piTensorVec`, `LinearLogic.piTensorSet`: elementary binary and indexed tensor vectors and their sets.
- `LinearLogic.kroneckerDelta`, `LinearLogic.matrixApply`, `LinearLogic.matrixMul`: basis indicators, matrix-vector application, and matrix composition on finite webs.
- `LinearLogic.pcsBool`, `LinearLogic.pcsTensor`, `LinearLogic.pcsLolli`, `LinearLogic.pcsPi`: Boolean, binary tensor, linear implication, and indexed tensor constructions on clique sets.
- `LinearLogic.totalPolar`, `LinearLogic.IsTotalCoherence`, `LinearLogic.TotalCoherenceSpace`, `LinearLogic.TotalCoherenceSpace.toProbabilisticCoherenceSpace`, `LinearLogic.boolTotal`, `LinearLogic.pcsTotalTensor`, `LinearLogic.pcsTotalLolli`: total polarity, total coherence spaces, and Boolean/tensor/implication totality.
- `LinearLogic.boolPCS`, `LinearLogic.boolTotalSpace`: bundled Boolean probabilistic and total probabilistic coherence spaces.

**Main results**

- `LinearLogic.zero_mem_polar`, `LinearLogic.polar_antitone`, `LinearLogic.subset_polar_polar`, `LinearLogic.polar_polar_polar_eq`: basic closure and involution laws for `polar`.
- `LinearLogic.zero_mem_of_bipolar_eq`, `LinearLogic.IsProbabilisticCoherenceSpace.zero_mem`, `LinearLogic.ProbabilisticCoherenceSpace.zero_mem`, `LinearLogic.IsProbabilisticCoherenceSpace.polar`, `LinearLogic.ProbabilisticCoherenceSpace.dual_dual`: zero membership and polar duality.
- `LinearLogic.matrixApply_kroneckerDelta`, `LinearLogic.matrixApply_matrixMul`: basis extraction and associativity of matrix composition with `matrixApply`.
- `LinearLogic.tensorSet_subset_pcsTensor`, `LinearLogic.tensorVec_mem_pcsTensor`, `LinearLogic.mem_pcsLolli_iff`, `LinearLogic.mem_pcsLolli_iff_of_bipolar`, `LinearLogic.IsProbabilisticCoherenceSpace.mem_pcsLolli_iff`, `LinearLogic.piTensorSet_subset_pcsPi`, `LinearLogic.piTensorVec_mem_pcsPi`: tensor inclusions and matrix-action characterization of linear implication.
- `LinearLogic.totalPolar_subset_polar`, `LinearLogic.totalPolar_antitone`, `LinearLogic.subset_totalPolar_totalPolar`, `LinearLogic.pcsTotalLolli_eq_totalPolar`: basic properties of total polarity and the total-polar characterization of `pcsTotalLolli`.
- `LinearLogic.isProbabilisticCoherenceSpace_pcsBool`, `LinearLogic.isTotalCoherence_boolTotal`, `LinearLogic.not_isProbabilisticCoherenceSpace_empty`, `LinearLogic.not_mem_boolTotal_zero`, `LinearLogic.bernoulli_mem_boolTotal`: concrete positive, negative, and Bernoulli witnesses.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Simon 2011](https://doi.org/10.1017/cbo9780511910135), *Convexity: An Analytic Viewpoint*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Blass 1992](https://doi.org/10.1016/0168-0072(92)90073-9), *A game semantics for linear logic*


### Phase, Residuated, and Kripke Semantics for First-Order ILL

`PaperLib.Logic.LinearLogic.Semantics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/LinearLogic/Semantics.lean) · 89 public theorems · 15 definitions · 1,422 lines

This module develops three sound model classes for first-order intuitionistic linear logic ($\mathrm{ILL}$) over an arbitrary `FirstOrder.Language`:

1. **Phase-exponential spaces (`LinearLogic.PhaseExpSpace`)**: an `IntuitionisticPhaseSpace` equipped with a distinguished closed falsum `bot` absorbing pointwise multiplication and an idempotent submonoid `expMonoid` contained in `closure {1}`. Defines the exponential modality `PhaseExpSpace.bang`, verifies its algebraic properties (`bang_mem`, `bang_subset`, `bang_subset_one`, `bang_subset_mul_self`, `closure_mul_bang_subset_bang`), defines formula interpretation `PhaseExpSpace.interp` (and general valuation interpretation `PhaseExpSpace.interpWith`) with `relabel`/`subst`/`inst` lemmas, and proves soundness `PhaseExpSpace.sound`.
2. **Complete residuated exponential algebras (`LinearLogic.ResiduatedExpAlgebra`)**: a `CompleteLattice` with a residuated `CommMonoid` and an interior exponential `bang` whose image forms a submonoid of idempotent sub-unit elements. Defines `ResiduatedExpAlgebra.interp` and `ResiduatedExpAlgebra.interpWith`, proves soundness `ResiduatedExpAlgebra.sound`, and constructs `ResiduatedExpAlgebra.ofHeytingAlgebra` (which validates the `PRO` axiom).
3. **First-order Kripke structures (`LinearLogic.KripkeStructure`)**: persistent relational Kripke models over a preorder `(W, ≤)` and nonempty `L`-structure `D`, with forcing `KripkeStructure.Forces`, persistence `KripkeStructure.Forces.mono`, substitution and relabelling laws, and soundness `KripkeStructure.sound` (and `KripkeStructure.sound_pro` for `ProAx`, i.e., `A ⊢ !A`).

**Main declarations**

- `LinearLogic.PhaseExpSpace`, `LinearLogic.PhaseExpSpace.bang`, `LinearLogic.PhaseExpSpace.interpWith`, `LinearLogic.PhaseExpSpace.interp`, `LinearLogic.PhaseExpSpace.soundWith`, `LinearLogic.PhaseExpSpace.sound`, `LinearLogic.PhaseExpSpace.sound_proves`, `LinearLogic.PhaseExpSpace.discrete`, `LinearLogic.PhaseExpSpace.indiscrete`, `LinearLogic.PhaseExpSpace.upwardNat`: phase-exponential spaces, formula semantics, soundness, and benchmark instances.
- `LinearLogic.ResiduatedExpAlgebra`, `LinearLogic.ResiduatedExpAlgebra.interpWith`, `LinearLogic.ResiduatedExpAlgebra.interp`, `LinearLogic.ResiduatedExpAlgebra.soundWith`, `LinearLogic.ResiduatedExpAlgebra.sound`, `LinearLogic.ResiduatedExpAlgebra.sound_proves`, `LinearLogic.ResiduatedExpAlgebra.ofHeytingAlgebra`: complete residuated exponential algebras, soundness, and Heyting algebra constructor.
- `LinearLogic.ProAx`, `LinearLogic.KripkeStructure`, `LinearLogic.KripkeStructure.Forces`, `LinearLogic.KripkeStructure.Forces.mono`, `LinearLogic.KripkeStructure.sound`, `LinearLogic.KripkeStructure.sound_pro`: promotion axiom schema and Kripke forcing semantics for `ILL + PRO`.

**Literature-linked results**

- *theorem, close match* — Comonadic and multiplicative properties of the phase-space and algebraic exponential modalities, soundness of first-order ILL in PhaseExpSpace and ResiduatedExpAlgebra, and non-triviality witnesses. (15 declarations; Okada & Terui 1999; Lafont 1997)
- *theorem, close match* — Persistence of Kripke forcing and soundness of first-order ILL + PRO in preorder Kripke models and complete Heyting algebras. (6 declarations; Mac Lane & Moerdijk 1992)

**Sources**: [Okada & Terui 1999](https://doi.org/10.2307/2586501), *The finite model property for various fragments of intuitionistic linear logic*; [Lafont 1997](https://doi.org/10.2307/2275637), *The finite model property for various fragments of linear logic*; [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*; Hodges 1997, *A Shorter Model Theory*


