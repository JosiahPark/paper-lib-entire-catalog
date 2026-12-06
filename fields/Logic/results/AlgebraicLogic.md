# Algebraic Logic

Area `PaperLib.Logic.AlgebraicLogic` of DeepMind's PaperLib: 19 modules, 1,223 public theorems, 311 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Algebraizability` | 59 | Equivalent Algebraic Semantics, Syntactic Algebraizability, and Implicative Logics |
| `Algebraizable` | 84 | Variable Sharing, Interpolation Properties, and Blok–Pigozzi Algebraizability |
| `Basic` | 176 | Sentential Logics, Equational Consequence, Deductive Filters, and the Leibniz Hierarchy |
| `BlokPigozzi` | 25 | Blok–Pigozzi Algebraizable Logics, Leibniz Criterion, and Fragment Conservativity |
| `BlokPigozziResiduated` | 44 | Blok–Pigozzi Leibniz Isomorphism and Algebraizability of `IPC`, `FL`, and `K` |
| `BridgeCoherence` | 33 | Algebraic Logic Bridge Theorems for Uniform Interpolation and Coherence |
| `BridgeEDPC` | 27 | The Blok–Pigozzi Bridge Theorem: Deduction–Detachment and EDPC |
| `BridgeInterpolation` | 47 | Algebraic Logic Bridge Theorems for Craig and Maehara Interpolation |
| `BrouwerianAlgebraization` | 28 | Positive `{→, ∧}` Intuitionistic Logic and Brouwerian Semilattices |
| `Czelakowski` | 38 | Leibniz Definability, Czelakowski's Finite-Matrix Theorem, and the Boolean Variety |
| `DeductionEDPC` | 7 | Multi-Formula Deduction–Detachment Property and Blok–Pigozzi DDT ↔ EDPC Equivalence |
| `Equational` | 125 | Equational Consequence, Structural Transformers, and Blok-Pigozzi Algebraizability |
| `Isomorphism` | 75 | The Blok–Pigozzi Isomorphism Theorem and Relative Congruence Lattices |
| `LanguageReduct` | 69 | Bundled Language Reducts, Equational Semantic Consequence, and Leibniz Congruences |
| `MaeharaInterpolation` | 26 | Czelakowski's Maehara Interpolation Equivalence for Algebraizable Logics |
| `Matrix` | 181 | Sentential Consequence Relations, Deductive Equivalence, and Logical Matrices |
| `Reduction` | 105 | Leibniz and Suszko Congruences, Reduced Matrices, and the Algebraic Counterpart |
| `RingCounterexample` | 28 | Commutative-Ring Separation for Sentential Craig Interpolation vs. Amalgamation |
| `TermFilters` | 46 | Free Term-Subalgebra Filters and Equational-Consequence Congruences |

### Equivalent Algebraic Semantics, Syntactic Algebraizability, and Implicative Logics

`PaperLib.Logic.AlgebraicLogic.Algebraizability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/AlgebraicLogic/Algebraizability.lean) · 59 public theorems · 3 definitions · 816 lines

This module proves the Blok–Pigozzi characterization theorems for algebraizable sentential logics over an arbitrary first-order language `L : FirstOrder.Language.{u, v}`: invariance of equational consequence across all algebraizing classes, the canonical equivalent algebraic semantics `equivAlgSemantics K` and its closure properties (`I`, `S`, `P`), uniqueness of any algebraizing equational variety, the intrinsic syntactic characterization of algebraizability via congruence formulas and `(ALG3)` over `syntacticAlgClass S Δ`, and finite algebraizability of Rasiowa–Sikorski implicative logics.

**Main declarations**

- `FirstOrder.Language.HasAlgebraizingPair.isCongruenceFormulas`, `FirstOrder.Language.HasAlgebraizingPair.interderivable_applyFormTrans`, `FirstOrder.Language.HasAlgebraizingPair.eqConseq_iff_eqConseq`, `FirstOrder.Language.HasAlgebraizingPair.eqConseqSet_iff_eqConseqSet`, `FirstOrder.Language.HasAlgebraizingPair.eqInterderivable_iff_eqInterderivable`: congruence-formula necessity and invariance of equational consequence across arbitrary algebraizing classes.
- `FirstOrder.Language.equivAlgSemantics`, `FirstOrder.Language.equivAlgSemantics.mem_of_injective`, `FirstOrder.Language.equivAlgSemantics.mem_of_equiv`, `FirstOrder.Language.equivAlgSemantics.mem_of_embedding`, `FirstOrder.Language.equivAlgSemantics.mem_substructure`, `FirstOrder.Language.equivAlgSemantics.mem_pi`, `FirstOrder.Language.HasAlgebraizingPair.equivAlgSemantics`, `FirstOrder.Language.HasAlgebraizingPair.isEquivAlgSemantics_equivAlgSemantics`: the equivalent algebraic semantics of an algebraizable logic and its closure under `I`, `S`, and `P`.
- `FirstOrder.Language.IsEquationalVariety.isEquivAlgSemantics_of_hasAlgebraizingPair`, `FirstOrder.Language.IsEquationalVariety.isEquivAlgSemantics_of_isAlgebraizableWrt`, `FirstOrder.Language.IsEquationalVariety.eq_of_isAlgebraizableWrt`: uniqueness of an algebraizing equational variety.
- `FirstOrder.Language.syntacticAlgClass`, `FirstOrder.Language.syntacticEqCongruence`, `FirstOrder.Language.hasAlgebraizingPair_syntacticAlgClass`, `FirstOrder.Language.isAlgebraizableWrt_syntacticAlgClass`, `FirstOrder.Language.isEquivAlgSemantics_syntacticAlgClass`, `FirstOrder.Language.isAlgebraizable_iff_exists_congruenceFormulas_alg3`: intrinsic syntactic characterization of algebraizable logics.
- `FirstOrder.Language.IsImplicative.hasAlgebraizingPair`, `FirstOrder.Language.IsImplicative.isFinitelyAlgebraizable`: finite algebraizability of implicative logics.

**Literature-linked results**

- *theorem, exact match* — Blok-Pigozzi equational consequence invariance, intrinsic syntactic algebraizability via congruence formulas and (ALG3), and finite algebraizability of Rasiowa-Sikorski implicative logics. (9 declarations; Blok & Pigozzi 1989; Font & Jansana 2017)

**Sources**: [Blok & Pigozzi 1989](https://doi.org/10.1090/memo/0396), *Algebraizable Logics*; [Font, Jansana & Pigozzi 2003](https://doi.org/10.1023/a:1024621922509), *A Survey of Abstract Algebraic Logic*; [Font & Jansana 2017](https://doi.org/10.1017/9781316716915), *A General Algebraic Semantics for Sentential Logics*


### Variable Sharing, Interpolation Properties, and Blok–Pigozzi Algebraizability

`PaperLib.Logic.AlgebraicLogic.Algebraizable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/AlgebraicLogic/Algebraizable.lean) · 84 public theorems · 23 definitions · 1,429 lines

General algebraic logic infrastructure over arbitrary first-order signatures `L : Language.{u, v}`, developing variable-support and variable-restriction operations on sets of formulas, the Variable Sharing Property (`HasVSP`), set-conclusion and formula-conclusion Maehara Interpolation (`HasSetMIP`, `HasMIP`), Deductive Interpolation (`HasDIP`), conjunction properties (`HasConjProp`), Blok–Pigozzi algebraizability over equational varieties (`IsAlgebraizableWith`), and presentation congruences and quotients in varieties (`presentationCong`), together with a concrete nontrivial benchmark algebraizability witness on implicative meet-semilattices.

**Main declarations**

- `FirstOrder.Language.Term.setVars`, `FirstOrder.Language.Term.exists_term_of_vars_subset`, `FirstOrder.Language.Term.vars_subset_iff_exists_relabel`: variable support of formula sets, finiteness and substitution laws, and exact lifting of variable-restricted terms to `L.Term S`.
- `MatrixLogic.HasVSP`, `MatrixLogic.HasSetMIP`, `MatrixLogic.HasMIP`, `MatrixLogic.HasDIP`, `MatrixLogic.HasConjProp`: variable sharing, Maehara and deductive interpolation properties, finitary interpolant extraction `HasSetMIP.exists_finset`, and the reduction `HasSetMIP.hasMIP_of_hasConjProp` in the presence of conjunction and a unary theorem schema.
- `MatrixLogic.SatisfiesDefEqs`, `MatrixLogic.VarietyEntails`, `MatrixLogic.IsAlgebraizableWith`: satisfaction of defining equations, semantic entailment over nonempty models of an equational variety, Blok–Pigozzi algebraizability over varieties, and automatic existence of a unary theorem schema `IsAlgebraizableWith.exists_unary_theorem`.
- `FirstOrder.Language.Variety.qCong_eq_sup`, `MatrixLogic.presentationCong`, `MatrixLogic.models_presentationQuotient`, `MatrixLogic.presentationCong_le_ker_iff`, `MatrixLogic.varietyEntails_iff_satisfiesDefEqs_presentationQuotient`, `MatrixLogic.isSetFmlaLogic_varietyEntails`, `MatrixLogic.IsAlgebraizableWith.presentationCong_rel_iff`: presentation congruences and quotients in varieties, universal mapping property, syntactic-semantic characterization, finitariness, and Leibniz equivalence characterization.
- `MatrixLogic.impSemilatticeVariety`, `MatrixLogic.isAlgebraizableWith_impSemilattice`, `MatrixLogic.exists_nontrivial_isAlgebraizableWith`: nontrivial benchmark witness of `IsAlgebraizableWith` over implicative meet-semilattices under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Defines the Variable Sharing Property (VSP), set/formula Maehara Interpolation (MIP), Deductive Interpolation (DIP), and conjunction property. (5 declarations; Méndez & Robles 2012; Czelakowski 1985; Blok & Pigozzi 1989)
- *theorem, narrower than source* — Algebraizability of the implicative meet-semilattice calculus over its equational variety. (4 declarations; Blok & Pigozzi 1989; Galatos, Jipsen, Kowalski & Ono 2007)

**Sources**: [Blok & Pigozzi 1989](https://doi.org/10.1090/memo/0396), *Algebraizable Logics*; [Font, Jansana & Pigozzi 2003](https://doi.org/10.1023/a:1024621922509), *A Survey of Abstract Algebraic Logic*; [Font & Jansana 2017](https://doi.org/10.1017/9781316716915), *A General Algebraic Semantics for Sentential Logics*; [Czelakowski 1985](https://doi.org/10.1007/bf00394446), *Sentential logics and Maehara Interpolation Property*; [Méndez & Robles 2012](https://doi.org/10.1215/00294527-1715707), *A General Characterization of the Variable-Sharing Property by Means of Logical Matrices*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*


### Sentential Logics, Equational Consequence, Deductive Filters, and the Leibniz Hierarchy

`PaperLib.Logic.AlgebraicLogic.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/AlgebraicLogic/Basic.lean) · 176 public theorems · 38 definitions · 1,367 lines

This module develops reusable Abstract Algebraic Logic (AAL) infrastructure over an arbitrary first-order language `L : FirstOrder.Language.{u, v}`, built directly on universal-algebraic congruences, syntactic term algebras, and equational model classes from `PaperLib.ModelTheory.UniversalAlgebra`. Formulas are represented canonically as `L`-terms `L.Term ℕ` over countably many propositional variables `ℕ`, and algebras of type `L` are `L`-structures (`CategoryTheory.Bundled.{w} L.Structure`).

**Main declarations**

- `FirstOrder.Language.EqConseq`, `FirstOrder.Language.EqConseqSet`, `FirstOrder.Language.EqInterderivable`, `FirstOrder.Language.EqValid`, `FirstOrder.Language.relCongruences`: equational consequence, equational validity, and relative `K`-congruences `Con_K(A)` on an `L`-structure `A`.
- `FirstOrder.Language.SententialLogic`, `FirstOrder.Language.SententialLogic.mkOfEntails`, `FirstOrder.Language.DeductiveFilter`, `FirstOrder.Language.DeductiveFilter.filterGen`, `FirstOrder.Language.DeductiveFilter.comap`: structural consequence relations on `L.Term ℕ`, theories, finitarity, and the complete lattice of deductive filters `Fi_S(A)` on `A`.
- `FirstOrder.Language.substEq1`, `FirstOrder.Language.applyEqTrans`, `FirstOrder.Language.applyEqTransSet`, `FirstOrder.Language.pairSubst`, `FirstOrder.Language.applyFormTrans`, `FirstOrder.Language.applyFormTransSet`: syntactic translations `τ(φ)`, `τ(Γ)`, `Δ(φ, ψ)`, and `Δ(Θ)` and their realization/substitution laws.
- `FirstOrder.Language.HasAlgSemantics`, `FirstOrder.Language.HasAlgebraizingPair`, `FirstOrder.Language.IsAlgebraizableWrt`, `FirstOrder.Language.IsFinitelyAlgebraizableWrt`, `FirstOrder.Language.IsAlgebraizable`, `FirstOrder.Language.IsFinitelyAlgebraizable`, `FirstOrder.Language.IsEquivAlgSemantics`: `τ(x)`-algebraic semantics, Blok–Pigozzi algebraizability `(ALG1)`–`(ALG4)`, and equivalent algebraic semantics.
- `FirstOrder.Language.IsProtoalgebraicFormulas`, `FirstOrder.Language.IsProtoalgebraic`, `FirstOrder.Language.IsCongruenceFormulas`, `FirstOrder.Language.IsEquivalential`, `FirstOrder.Language.IsFinitelyEquivalential`, `FirstOrder.Language.impTerm`, `FirstOrder.Language.IsImplicative`: protoalgebraic, equivalential, finitely equivalential, and implicative sentential logics in the Leibniz hierarchy.
- `FirstOrder.Language.HasAlgSemantics.subst_congr`, `FirstOrder.Language.IsCongruenceFormulas.subst_term`, `FirstOrder.Language.IsCongruenceFormulas.symm`, `FirstOrder.Language.IsCongruenceFormulas.trans`, `FirstOrder.Language.IsCongruenceFormulas.interderivable`, `FirstOrder.Language.IsFinitelyEquivalential.exists_finite_subset_congruenceFormulas`: contextual replacement for `τ`-algebraic semantics, equivalence/replacement laws and uniqueness up to interderivability for congruence formulas, and finite-subset reduction of congruence formulas for finitary finitely equivalential logics.

**Literature-linked results**

- *theorem, exact match* — Defines equational consequence, structural sentential logics, finitarity, and deductive filters. (5 declarations; Blok & Pigozzi 1989; Font & Jansana 2017; Łoś & Suszko 1958; Wójcicki 1970)
- *theorem, exact match* — Defines protoalgebraic, equivalential, finitely equivalential, and implicative classes in the Leibniz hierarchy and proves the standard hierarchy inclusions. (7 declarations; Czelakowski 2001; Blok & Pigozzi 1986; Herrmann 1996; Font & Jansana 2017)

**Sources**: [Blok & Pigozzi 1989](https://doi.org/10.1090/memo/0396), *Algebraizable Logics*; [Font & Jansana 2017](https://doi.org/10.1017/9781316716915), *A General Algebraic Semantics for Sentential Logics*; [Font, Jansana & Pigozzi 2003](https://doi.org/10.1023/a:1024621922509), *A Survey of Abstract Algebraic Logic*; [Czelakowski 2001](https://doi.org/10.1007/978-94-017-2807-2), *Protoalgebraic Logics*; [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [Łoś & Suszko 1958](https://doi.org/10.1016/s1385-7258(58)50024-9), *Remarks on sentential logics*; [Wójcicki 1970](https://doi.org/10.4064/fm-68-3-269-279), *Some remarks on the consequence operation in sentential logics*; [Blok & Pigozzi 1986](https://doi.org/10.1007/bf00370269), *Protoalgebraic logics*; [Herrmann 1996](https://doi.org/10.1007/bf00370843), *Equivalential and algebraizable logics*


### Blok–Pigozzi Algebraizable Logics, Leibniz Criterion, and Fragment Conservativity

`PaperLib.Logic.AlgebraicLogic.BlokPigozzi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/AlgebraicLogic/BlokPigozzi.lean) · 25 public theorems · 10 definitions · 973 lines

General abstract algebraic logic over arbitrary first-order signatures `L : Language.{u, v}`, building on bundled reducts, `EqSemantic`, Tarski congruences, and the Leibniz operator `Ω` from `PaperLib.Logic.AlgebraicLogic.LanguageReduct`:

- Preimage theories of sound logical matrices (`SetFmlaCalculus.SoundForMatrix.isTheory_preimage_hom`).
- Blok–Pigozzi algebraizable and strongly algebraizable logics (`SatisfiesAlgInv`, `IsAlgebraizable`, `IsStronglyAlgebraizable`), syntactic `(Alg2)`, equivalence congruences (`IsAlgebraizable.hasEquivCongruence`), the Lindenbaum–Tarski completeness builder (`isAlgebraizable_of_tarski`), universe lifting for equational classes, and the Hilbert calculus strong algebraizability theorem (`isStronglyAlgebraizable_modelsFinEquations_of_hilbert`).
- Blok–Pigozzi Leibniz injectivity (`mem_theory_iff_defEq_mem_leibnizCongruence`, `eq_of_leibnizCongruence_eq`) and the non-algebraizability criterion (`not_isAlgebraizable_of_leibnizCongruence_eq`).
- Fragment algebraizability (`IsAlgebraizable.of_fragment`, `of_fragment_classS`, `of_fragment_between`) and syntactic conservativity from subreduct inclusion (`conservative_of_subreduct_subset`).
- Concrete non-algebraizability witness (`bciImpCalculus` via `(ℤ, (a, b) ↦ b - a)`).

**Main declarations**

- `AlgebraicLogic.SetFmlaCalculus.SoundForMatrix.isTheory_preimage_hom`: matrix theory lift.
- `AlgebraicLogic.SatisfiesAlgInv`, `AlgebraicLogic.IsAlgebraizable`, `AlgebraicLogic.IsStronglyAlgebraizable`, `AlgebraicLogic.IsAlgebraizable.hasEquivCongruence`, `AlgebraicLogic.isAlgebraizable_of_tarski`, `AlgebraicLogic.isStronglyAlgebraizable_modelsFinEquations_of_hilbert`, `AlgebraicLogic.isStronglyAlgebraizable_modelsFinEquations_of_hilbert₀`: Blok–Pigozzi algebraizability and Lindenbaum–Tarski strong algebraizability theorem.
- `AlgebraicLogic.mem_theory_iff_defEq_mem_leibnizCongruence`, `AlgebraicLogic.eq_of_leibnizCongruence_eq`, `AlgebraicLogic.not_isAlgebraizable_of_leibnizCongruence_eq`: Leibniz injectivity criterion.
- `AlgebraicLogic.IsAlgebraizable.of_fragment`, `AlgebraicLogic.IsAlgebraizable.of_fragment_between`, `AlgebraicLogic.conservative_of_subreduct_subset`: fragment algebraizability and conservativity.
- `AlgebraicLogic.impOnlyLang`, `AlgebraicLogic.bciImpCalculus`, `AlgebraicLogic.bciImpCalculus_not_isAlgebraizable`: `BCI` implicational non-algebraizability witness.

**Literature-linked results**

- *theorem, exact match* — Leibniz-operator injectivity criterion on theories, fragment algebraizability preservation, and counterexample showing purely implicational BCI logic without theorems is non-algebraizable. (6 declarations; Blok & Pigozzi 1989; Herrmann 1997)

**Sources**: [Blok & Pigozzi 1989](https://doi.org/10.1090/memo/0396), *Algebraizable Logics*; [Font, Jansana & Pigozzi 2003](https://doi.org/10.1023/a:1024621922509), *A Survey of Abstract Algebraic Logic*; [Herrmann 1997](https://doi.org/10.1023/a:1004979825733), *Characterizing Equivalential and Algebraizable Logics by the Leibniz Operator*; [Czelakowski & Jansana 2000](https://doi.org/10.2307/2586559), *Weakly algebraizable logics*


### Blok–Pigozzi Leibniz Isomorphism and Algebraizability of `IPC`, `FL`, and `K`

`PaperLib.Logic.AlgebraicLogic.BlokPigozziResiduated` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/AlgebraicLogic/BlokPigozziResiduated.lean) · 44 public theorems · 66 definitions · 1,329 lines

This module develops core structural theorems of Blok–Pigozzi abstract algebraic logic over arbitrary signatures `L : Language.{u, v}` under standard Lean axioms:

1. **Deductive Filters, Relative Congruences & Leibniz Isomorphism**: `MatrixLogic.DeductiveFilter R M`, `MatrixLogic.VCongruence`, `MatrixLogic.IsAlgebraizableWith.leibnizCong_rel_iff` (for `FirstOrder.Language.leibnizCong`), `MatrixLogic.IsAlgebraizableWith.deductiveFilterOrderIso`, `MatrixLogic.isAlgebraizableWith_singleton_defEq`, and `MatrixLogic.IsAlgebraizableWith.of_models_imp`.
2. **Heyting–Residuated Filter Equivalence**: `HeytingAlgebra.filterOrderIsoNormalDeductiveFilter`.
3. **Canonical Algebraizable Logics**: `IsAlgebraizableWith` proofs and nontrivial witnesses for `IPC` (`heytingVariety`), `FL`, `FL_e`, `FL_{ew}`, `FL_{ec}` (`residuatedLatticeVariety`, plus `deductiveFilterOrderIso_residuatedLattice_compat`), and normal modal logic `K` (`modalVariety`).

**Public declarations** (extracted from source; the module docstring lists none)

`DeductiveFilter`, `ext`, `mem_carrier`, `mem_mk`, `mem_of_entails`, `le_def`, `mem_inf_iff`, `mem_sInf_iff`, `coe_top`, `mem_top`, `mem_bot_iff`, `VCongruence`, `le_def`, `ext`, `ofModels`, `ofModels_val`, `IsAlgebraizableWith.leibnizCong_rel_iff`, `IsAlgebraizableWith.toDeductiveFilter`, `IsAlgebraizableWith.mem_toDeductiveFilter_iff`, `IsAlgebraizableWith.deductiveFilterOrderIso`, `IsAlgebraizableWith.deductiveFilterOrderIso_apply`, `IsAlgebraizableWith.deductiveFilterOrderIso_symm_apply`, `isAlgebraizableWith_singleton_defEq`, `IsAlgebraizableWith.of_models_imp`, `toCommResiduatedLattice_mul`, `toCommResiduatedLattice_one`, `toCommResiduatedLattice_ldiv`, `toCommResiduatedLattice_rdiv`, `filterOrderIsoNormalDeductiveFilter`, `filterOrderIsoNormalDeductiveFilter_apply`, `filterOrderIsoNormalDeductiveFilter_symm_apply`, `IpcConst`, `IpcBinOp`, `ipcLang`, `ipcBotTerm`, `ipcTopTerm`, `ipcMeetTerm`, `ipcJoinTerm`, `ipcImpTerm`, `heytingVariety` …

**Literature-linked results**

- *theorem, exact match* — Blok-Pigozzi isomorphism theorem identifying the lattice of deductive filters with the lattice of relative V-congruences via the Leibniz operator. (2 declarations; Blok & Pigozzi 1989; Font & Jansana 2017)
- *theorem, exact match* — Algebraizability of intuitionistic propositional calculus (IPC) over Heyting algebras, Full Lambek calculi (FL, FL_e, FL_{ew}, FL_{ec}) over residuated lattices, and modal logic K over modal algebras. (8 declarations; Galatos, Jipsen, Kowalski & Ono 2007; Blok & Pigozzi 1989)

**Sources**: [Blok & Pigozzi 1989](https://doi.org/10.1090/memo/0396), *Algebraizable Logics*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*; [Font & Jansana 2017](https://doi.org/10.1017/9781316716915), *A General Algebraic Semantics for Sentential Logics*; [Herrmann 1997](https://doi.org/10.1023/a:1004979825733), *Characterizing Equivalential and Algebraizable Logics by the Leibniz Operator*


### Algebraic Logic Bridge Theorems for Uniform Interpolation and Coherence

`PaperLib.Logic.AlgebraicLogic.BridgeCoherence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/AlgebraicLogic/BridgeCoherence.lean) · 33 public theorems · 7 definitions · 1,246 lines

This module establishes the Kowalski–Metcalfe algebraic-logic bridge theorems connecting syntactic right deductive uniform interpolation (`HasRightDeductiveUniformInterpolation`) and single-formula right uniform interpolation (`HasSingleRightUniformInterpolation`) of a finitary, finitely algebraizable sentential logic `S` with coherence (`IsCoherentVariety`) and Maehara interpolation (`HasMaeharaInterpolation`) of its equivalent algebraic semantics `K` (all proved under standard Lean axioms):

- `FirstOrder.Language.HasRightDeductiveUniformInterpolation`, `HasSingleRightUniformInterpolation`, `HasConjunction`, `IsFinitelyPresentedIn`, `IsCoherentVariety`: syntactic right deductive uniform interpolation, single-formula right uniform interpolation, finite conjunctions, finite presentation relative to `K`, and coherent varieties, with basic API and iterated variable-elimination lemmas.
- `FirstOrder.Language.IsFinitelyPresentedIn.exists_finset_ker_eq_eqConseqCongruence`: presentation-change theorem transferring any finite `K`-presentation to any finite generating set via a finite defining equation set.
- `SententialLogic.IsFinitary`: `hasFinitaryMaeharaInterpolation_of_hasRightDeductiveUniformInterpolation`, `hasMaeharaInterpolation_of_hasRightDeductiveUniformInterpolation`.
- `HasAlgebraizingPair.isCoherentVariety_of_hasRightDeductiveUniformInterpolation`, `HasAlgebraizingPair` (`RUI ↔ IsCoherentVariety ∧ Maehara`): `hasRightDeductiveUniformInterpolation_of_isCoherentVariety_of_hasMaeharaInterpolation`, `HasAlgebraizingPair.hasRightDeductiveUniformInterpolation_iff`, `IsEquivAlgSemantics.hasRightDeductiveUniformInterpolation_iff` and zero-universe variants.
- `HasAlgebraizingPair.isCoherentVariety_of_hasSingleRightUniformInterpolation`, `IsEquivAlgSemantics` coherence obstructions: `not_hasSingleRightUniformInterpolation_of_not_isCoherentVariety`, `not_hasRightDeductiveUniformInterpolation_of_not_isCoherentVariety`: direct coherence obstruction for single-formula right uniform interpolation in logics with conjunction, and failure of both uniform interpolation properties over non-coherent varieties.

**Public declarations** (extracted from source; the module docstring lists none)

`HasRightDeductiveUniformInterpolation`, `hasRightDeductiveUniformInterpolation_def`, `hasRightDeductiveUniformInterpolation_iff`, `HasRightDeductiveUniformInterpolation.elimFinset`, `HasSingleRightUniformInterpolation`, `hasSingleRightUniformInterpolation_def`, `hasSingleRightUniformInterpolation_iff`, `HasConjunction`, `hasConjunction_def`, `hasConjunction_iff`, `IsFinitelyPresentedIn`, `isFinitelyPresentedIn_def`, `isFinitelyPresentedIn_iff`, `eqConseqCongruence_quotient_isFinitelyPresentedIn`, `Equiv.isFinitelyPresentedIn_iff`, `IsFinitelyPresentedIn.ulift_iff`, `IsCoherentVariety`, `isCoherentVariety_def`, `isCoherentVariety_iff`, `HasRightDeductiveUniformInterpolation.hasSingleRightUniformInterpolation`, `HasSingleRightUniformInterpolation.elimFinset_of_hasConjunction`, `IsFinitelyPresentedIn.exists_finset_ker_eq_eqConseqCongruence`, `hasFinitaryMaeharaInterpolation_of_hasRightDeductiveUniformInterpolation`, `hasMaeharaInterpolation_of_hasRightDeductiveUniformInterpolation`, `isCoherentVariety_of_hasRightDeductiveUniformInterpolation`, `hasRightDeductiveUniformInterpolation_iff`, `hasRightDeductiveUniformInterpolation_iff_zero`, `IsEquivAlgSemantics.hasRightDeductiveUniformInterpolation_iff`, `IsEquivAlgSemantics.hasRightDeductiveUniformInterpolation_iff_zero`, `IsEquationalVariety.hasRightDeductiveUniformInterpolation_iff`, `IsEquationalVariety.hasRightDeductiveUniformInterpolation_iff_zero`, `HasAlgebraizingPair.isCoherentVariety_of_hasSingleRightUniformInterpolation`, `IsEquivAlgSemantics.not_hasSingleRightUniformInterpolation_of_not_isCoherentVariety`, `IsEquivAlgSemantics.not_hasSingleRightUniformInterpolation_of_not_isCoherentVariety_zero`, `IsEquivAlgSemantics.not_hasRightDeductiveUniformInterpolation_of_not_isCoherentVariety`, `IsEquivAlgSemantics.not_hasRightDeductiveUniformInterpolation_of_not_isCoherentVariety_zero`

**Literature-linked results**

- *theorem, exact match* — Defines right deductive and single-formula right uniform interpolation, finite relative presentation, and coherent algebraic classes. (4 declarations; Kowalski & Metcalfe 2019)
- *theorem, exact match* — Kowalski-Metcalfe equivalence between right deductive uniform interpolation of an algebraizable logic and coherence plus Maehara interpolation of its equivalent algebraic semantics. (5 declarations; Kowalski & Metcalfe 2019; Iemhoff 2019; Visser 1996)

**Sources**: [Kowalski & Metcalfe 2019](https://doi.org/10.1016/j.apal.2019.02.004), *Uniform interpolation and coherence*; [Iemhoff 2019](https://doi.org/10.1016/j.apal.2019.05.008), *Uniform interpolation and the existence of sequent calculi*; [Visser 1996](https://doi.org/10.1007/978-3-662-21963-8_9), *Uniform Interpolation and Layered Bisimulation*; [Blok & Pigozzi 1989](https://doi.org/10.1090/memo/0396), *Algebraizable Logics*


### The Blok–Pigozzi Bridge Theorem: Deduction–Detachment and EDPC

`PaperLib.Logic.AlgebraicLogic.BridgeEDPC` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/AlgebraicLogic/BridgeEDPC.lean) · 27 public theorems · 13 definitions · 964 lines

This module establishes the Blok–Pigozzi bridge theorem characterizing when a finitary, finitely algebraizable sentential logic `S` over an arbitrary first-order language `L` possesses the deduction–detachment theorem (`HasDDT` / `HasFiniteDDT`) in terms of whether its algebraizing equational variety `V` possesses equationally definable principal congruences (`HasEDPC`).

**Main declarations**

- `FirstOrder.Language.IsDeductionDetachmentSet`, `FirstOrder.Language.HasDDT`, `FirstOrder.Language.HasFiniteDDT`: parameterless deduction–detachment sets `I(x₀, x₁)` and the deduction–detachment properties `HasDDT` and `HasFiniteDDT`.
- `FirstOrder.Language.SententialLogic.IsFinitary.exists_finite_subset_isDeductionDetachmentSet`, `FirstOrder.Language.SententialLogic.IsFinitary.hasFiniteDDT_of_hasDDT`, `FirstOrder.Language.SententialLogic.IsFinitary.hasDDT_iff_hasFiniteDDT`: finitarization of any deduction–detachment set for a finitary sentential logic.
- `FirstOrder.Language.IsEquationalVariety.hasDDT_of_hasEDPC`, `FirstOrder.Language.IsEquationalVariety.hasFiniteDDT_of_hasEDPC`: construction of a deduction–detachment set `Δ(Θ_DDT)` from EDPC on an algebraizing variety `V` via iterated dual Brouwerian differences `dualDiff` on `CompactCongruence L`.
- `FirstOrder.Language.IsEquationalVariety.hasEDPC_of_hasFiniteDDT`, `FirstOrder.Language.IsEquationalVariety.hasEDPC_of_hasDDT`: extraction of principal-congruence defining equations `(p, q)` from a finite deduction–detachment set using Mal'cev chains and unary polynomial term representations.
- `FirstOrder.Language.IsFinitelyAlgebraizableWrt.hasFiniteDDT_iff_hasEDPC`, `FirstOrder.Language.IsFinitelyAlgebraizableWrt.hasDDT_iff_hasEDPC`, `FirstOrder.Language.IsFinitelyAlgebraizableWrt.hasDDT_iff_hasEDPC_zero`, `FirstOrder.Language.IsEquivAlgSemantics.hasFiniteDDT_iff_hasEDPC`, `FirstOrder.Language.IsEquivAlgSemantics.hasDDT_iff_hasEDPC`, `FirstOrder.Language.IsEquivAlgSemantics.hasDDT_iff_hasEDPC_zero`: the full Blok–Pigozzi `DDT ↔ EDPC` equivalences and their zero-universe specializations.

**Literature-linked results**

- *theorem, exact match* — Defines parameterless deduction-detachment sets and DDT / finite DDT properties for sentential logics. (3 declarations; Blok & Pigozzi 1989; Blok & Pigozzi 1982)
- *theorem, exact match* — Equivalence between the deduction-detachment theorem (DDT) for finitary algebraizable logics and equationally definable principal congruences (EDPC) in the equivalent variety. (4 declarations; Blok & Pigozzi 1989; Köhler & Pigozzi 1980; Blok & Pigozzi 1994)

**Sources**: [Blok & Pigozzi 1989](https://doi.org/10.1090/memo/0396), *Algebraizable Logics*; [Köhler & Pigozzi 1980](https://doi.org/10.1007/bf02483100), *Varieties with equationally definable principal congruences*; [Blok & Pigozzi 1982](https://doi.org/10.1007/bf02483723), *On the structure of varieties with equationally definable principal congruences I*; [Blok & Pigozzi 1994](https://doi.org/10.1007/bf01188178), *On the structure of varieties with equationally definable principal congruences IV*


### Algebraic Logic Bridge Theorems for Craig and Maehara Interpolation

`PaperLib.Logic.AlgebraicLogic.BridgeInterpolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/AlgebraicLogic/BridgeInterpolation.lean) · 47 public theorems · 7 definitions · 1,434 lines

This module proves the Blok–Pigozzi / Czelakowski / Maksimova–Font bridge theorems connecting syntactic interpolation properties of an algebraizable sentential logic `S` with algebraic amalgamation and relative congruence extension properties of its equivalent algebraic semantics `K`, together with the commutative-ring counterexample separating Craig interpolation from amalgamation (all proved under standard Lean axioms):

- `FirstOrder.Language.HasCraigInterpolation`, `HasFinitaryCraigInterpolation`, `HasMaeharaInterpolation`, `HasFinitaryMaeharaInterpolation`, `HasStrongAmalgamation`, `HasRelativeCEP`: Craig and Maehara interpolation, strong amalgamation (strengthening `FirstOrder.Language.Amalgamation`), and relative congruence extension (`RCEP`), with basic implications.
- `FirstOrder.Language.Term.exists_relabel_subtype_val_of_varFinset_subset`: factoring a term with variables in `Y : Set α` through `L.Term Y`.
- `HasAlgebraizingPair.hasCraigInterpolation_of_amalgamation`, `IsEquivAlgSemantics.hasCraigInterpolation_of_amalgamation`, and finitary variants: `AP → Craig`.
- `HasAlgebraizingPair.hasMaeharaInterpolation_of_amalgamation_of_hasRelativeCEP`, `IsEquivAlgSemantics.hasMaeharaInterpolation_of_amalgamation_of_hasRelativeCEP`, and finitary variants: `AP + RCEP → Maehara`.
- `HasAlgebraizingPair.conGenSetEquivAlg_rel_iff_exists_eqConseq`, `HasAlgebraizingPair.conGen_rel_iff_exists_eqConseq`, `HasAlgebraizingPair.hasRelativeCEP_of_hasMaeharaInterpolation`, `HasAlgebraizingPair.amalgamation_of_hasMaeharaInterpolation`, and `IsEquivAlgSemantics.hasMaeharaInterpolation_iff_amalgamation_and_hasRelativeCEP`: relative congruence compactness and the full equivalence `Maehara ↔ AP ∧ RCEP`.
- `commRingLogic_hasFinitaryCraigInterpolation`, `not_amalgamation_commRingClass`, `not_hasMaeharaInterpolation_commRingLogic`, `exists_isEquivAlgSemantics_craig_not_amalgamation`: commutative-ring separation of Craig interpolation from amalgamation and Maehara interpolation.

**Public declarations** (extracted from source; the module docstring lists none)

`HasCraigInterpolation`, `hasCraigInterpolation_def`, `hasCraigInterpolation_iff`, `HasFinitaryCraigInterpolation`, `hasFinitaryCraigInterpolation_def`, `hasFinitaryCraigInterpolation_iff`, `HasFinitaryCraigInterpolation.hasCraigInterpolation`, `SententialLogic.IsFinitary.hasFinitaryCraigInterpolation_of_hasCraigInterpolation`, `HasMaeharaInterpolation`, `hasMaeharaInterpolation_def`, `hasMaeharaInterpolation_iff`, `HasMaeharaInterpolation.hasCraigInterpolation`, `HasFinitaryMaeharaInterpolation`, `hasFinitaryMaeharaInterpolation_def`, `hasFinitaryMaeharaInterpolation_iff`, `HasFinitaryMaeharaInterpolation.hasMaeharaInterpolation`, `HasFinitaryMaeharaInterpolation.hasFinitaryCraigInterpolation`, `SententialLogic.IsFinitary.hasFinitaryMaeharaInterpolation_of_hasMaeharaInterpolation`, `HasStrongAmalgamation`, `hasStrongAmalgamation_def`, `hasStrongAmalgamation_iff`, `HasStrongAmalgamation.amalgamation`, `HasRelativeCEP`, `hasRelativeCEP_def`, `hasRelativeCEP_iff`, `Term.exists_relabel_subtype_val_of_varFinset_subset`, `HasAlgebraizingPair.hasCraigInterpolation_of_amalgamation`, `HasAlgebraizingPair.hasFinitaryCraigInterpolation_of_amalgamation`, `IsEquivAlgSemantics.hasCraigInterpolation_of_amalgamation`, `IsEquivAlgSemantics.hasFinitaryCraigInterpolation_of_amalgamation`, `HasAlgebraizingPair.hasMaeharaInterpolation_of_amalgamation_of_hasRelativeCEP`, `HasAlgebraizingPair.hasFinitaryMaeharaInterpolation_of_amalgamation_of_hasRelativeCEP`, `IsEquivAlgSemantics.hasMaeharaInterpolation_of_amalgamation_of_hasRelativeCEP`, `IsEquivAlgSemantics.hasFinitaryMaeharaInterpolation_of_amalgamation_of_hasRelativeCEP`, `DeductiveFilter.mem_filterGen_iff_exists_finset`, `HasAlgebraizingPair.conGenSetEquivAlg_eq_phiCong_filterGen`, `HasAlgebraizingPair.conGenSetEquivAlg_rel_iff_exists_finset`, `relCongruences.conGen_val_eq_conGenSetEquivAlg`, `HasAlgebraizingPair.conGenSetEquivAlg_rel_iff_exists_eqConseq`, `HasAlgebraizingPair.conGen_rel_iff_exists_eqConseq` …

**Literature-linked results**

- *theorem, exact match* — Defines Craig interpolation, Maehara interpolation (with side premises), strong amalgamation, and the relative congruence extension property (RCEP). (4 declarations; Czelakowski & Pigozzi 2003; Czelakowski 1985)
- *theorem, exact match* — Equivalence between Maehara interpolation and (AP + RCEP) for algebraizable logics, plus separation witness of Craig interpolation without amalgamation. (4 declarations; Czelakowski & Pigozzi 2003; Czelakowski 1985; Madarász & Sayed-Ahmed 2007)

**Sources**: [Czelakowski & Pigozzi 2003](https://openalex.org/W104562732), *Amalgamation and Interpolation in Abstract Algebraic Logic*; [Czelakowski 1985](https://doi.org/10.1007/bf00394446), *Sentential logics and Maehara Interpolation Property*; [Madarász & Sayed-Ahmed 2007](https://doi.org/10.1007/s00012-007-1987-3), *Amalgamation, interpolation and epimorphisms in algebraic logic*; [Blok & Pigozzi 1989](https://doi.org/10.1090/memo/0396), *Algebraizable Logics*


### Positive `{→, ∧}` Intuitionistic Logic and Brouwerian Semilattices

`PaperLib.Logic.AlgebraicLogic.BrouwerianAlgebraization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/AlgebraicLogic/BrouwerianAlgebraization.lean) · 28 public theorems · 9 definitions · 952 lines

Formalizes the positive implicational-conjunctive Hilbert calculus `posImplConjCalculus` over the pure binary signature `posImplConjLang` (`{→, ∧}`) and the equational variety `brouwerianClass` of Brouwerian semilattices, establishing its single-formula deduction–detachment property (`HasDedProp`), strong algebraizability (`IsStronglyAlgebraizable`), and Equationally Definable Principal Congruences (`HasEDPC`) via the Blok–Pigozzi DDT ↔ EDPC bridge.

**Main definitions**

- `PaperLib.AlgebraicLogic.PosImplConjSymbol`, `PaperLib.AlgebraicLogic.posImplConjLang`, `PaperLib.AlgebraicLogic.posImplConjImp`, `PaperLib.AlgebraicLogic.posImplConjInf`: binary `{→, ∧}` signature and term constructors.
- `PaperLib.AlgebraicLogic.posImplConjCalculus`: finitary Hilbert calculus `(K, S, ∧I, ∧E₁, ∧E₂, MP)` for the positive `{→, ∧}`-fragment of intuitionistic propositional logic.
- `PaperLib.AlgebraicLogic.brouwerianFinEqs`, `PaperLib.AlgebraicLogic.brouwerianClass`: six-equation `{→, ∧}`-basis and equational variety of Brouwerian semilattices.

**Main results**

- `PaperLib.AlgebraicLogic.posImplConjCalculus_hasDedProp`: single-formula deduction–detachment theorem `Γ, φ ⊢ ψ ↔ Γ ⊢ φ → ψ` for `posImplConjCalculus`.
- `PaperLib.AlgebraicLogic.mem_brouwerianClass_iff`, `PaperLib.AlgebraicLogic.satisfiesAlgInv_brouwerianClass`: equational characterization and algebraic inverse property for `brouwerianClass`.
- `PaperLib.AlgebraicLogic.posImplConjCalculus_stronglyAlgebraizable`: strong algebraizability of `posImplConjCalculus` with equivalent algebraic semantics `brouwerianClass`, equivalence formula `(p → q) ∧ (q → p)`, and defining equation `p ≈ p → p`.
- `PaperLib.AlgebraicLogic.hasEDPC_brouwerianClass`: `brouwerianClass` has Equationally Definable Principal Congruences (`HasEDPC`).

**Sources**: [Blok & Pigozzi 1989](https://doi.org/10.1090/memo/0396), *Algebraizable Logics*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*


### Leibniz Definability, Czelakowski's Finite-Matrix Theorem, and the Boolean Variety

`PaperLib.Logic.AlgebraicLogic.Czelakowski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/AlgebraicLogic/Czelakowski.lean) · 38 public theorems · 7 definitions · 993 lines

Continuation of the Blok–Pigozzi and Czelakowski algebraizability theory over arbitrary first-order languages `L` and infinite variable supplies `Var`, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- explicit formula-definability of the Leibniz congruence `leibnizCong` on deductive filters via the binary equivalence formulas `ρ`, order monotonicity of `leibnizCong` on deductive filters, and collapse of the Suszko congruence `suszkoCong` onto `leibnizCong` on filters (equating Suszko-reduced and Leibniz-reduced matrix models);
- inclusion `K ⊆ Λ.algClass` for any equivalent algebraic semantics `K`;
- Czelakowski's Finite-Matrix Algebraizability Theorem characterizing the designated filter, the algebraic counterpart `Λ.algClass = classISP {Bundled.of M}`, and algebraizability with respect to `Λ.algClass` for any finite reduced characteristic matrix `M`;
- the classical propositional logic benchmark identifying `(boolClassicalMatrix.logic Var).algClass`, `classISP {Bundled.of Bool}`, and the equational Boolean variety `booleanPropVariety` via Stone prime-ideal separation together with uniqueness of `ISP`-closed equivalent algebraic semantics.

**Main definitions**

- `FirstOrder.Language.booleanPropVariety`: equational variety of Boolean algebras over `classicalPropLang` in carrier universe `w`, cut out by three-variable identities valid in `Bool`.

**Main results**

- `VarSententialLogic.IsAlgebraizableWith.leibnizCong_eq_rhoCongruence`, `VarSententialLogic.IsAlgebraizableWith.leibnizCong_rel_iff`: formula-definability of the Leibniz congruence on any `Λ`-filter `G` via equivalence formulas `ρ`.
- `VarSententialLogic.IsAlgebraizableWith.leibnizCong_mono_of_isLogicFilter`, `VarSententialLogic.IsAlgebraizable.leibnizCong_mono_of_isLogicFilter`, `VarSententialLogic.IsAlgebraizableWith.suszkoCong_eq_leibnizCong`, `VarSententialLogic.IsAlgebraizable.suszkoCong_eq_leibnizCong`, `VarSententialLogic.IsAlgebraizableWith.isReducedModelOf_iff_isLeibnizReduced`, `VarSententialLogic.IsAlgebraizable.isReducedModelOf_iff_isLeibnizReduced`: filter monotonicity of `leibnizCong`, collapse `suszkoCong Λ B G = leibnizCong L B G`, and equivalence of `IsReducedModelOf` with `IsModelOf ∧ IsLeibnizReduced`.
- `VarSententialLogic.IsAlgebraizableWith.subset_algClass`, `VarSententialLogic.IsAlgebraizable.subset_algClass`: every algebraizing class `K` of an algebraizable logic `Λ` is contained in `Λ.algClass`.
- `VarSententialLogic.IsAlgebraizableWith.mem_designated_iff_of_isReducedModelOf`, `VarSententialLogic.IsAlgebraizableWith.designated_eq_of_isReducedModelOf`, `VarSententialLogic.IsAlgebraizableWith.mem_designated_iff_of_isCharacteristicFor`, `VarSententialLogic.IsAlgebraizableWith.designated_eq_of_isCharacteristicFor`: equational definability of `M.designated` via `τ` in reduced and characteristic reduced models.
- `VarSententialLogic.IsAlgebraizableWith.classISP_singleton_subset_algClass`, `VarSententialLogic.IsAlgebraizableWith.algClass_eq_classISP`, `VarSententialLogic.IsAlgebraizable.algClass_eq_classISP`, `VarSententialLogic.IsAlgebraizableWith.isAlgebraizableWith_singleton_of_isCharacteristicFor`, `VarSententialLogic.IsAlgebraizableWith.of_algClass`, `VarSententialLogic.IsAlgebraizable.of_algClass`: Czelakowski's Finite-Matrix Algebraizability Theorem.
- `FirstOrder.Language.algClass_boolClassicalLogic_eq_classISP`, `FirstOrder.Language.isAlgebraizableWith_boolClassicalLogic_algClass`, `FirstOrder.Language.isAlgebraizable_boolClassicalLogic_algClass`, `FirstOrder.Language.classISP_bool_eq_booleanPropVariety`, `FirstOrder.Language.algClass_boolClassicalLogic_eq_booleanPropVariety`, `FirstOrder.Language.isAlgebraizable_boolClassicalLogic_booleanPropVariety`, `FirstOrder.Language.eq_classISP_bool_of_isAlgebraizableWith_boolClassicalLogic`, `FirstOrder.Language.eq_classISP_bool_of_isAlgebraizable_boolClassicalLogic`, `FirstOrder.Language.eq_booleanPropVariety_of_isAlgebraizable_boolClassicalLogic`: Boolean variety identification `Alg(CL) = ISP({Bool}) = BA` and uniqueness of `ISP`-closed equivalent algebraic semantics for classical propositional logic.

**Sources**: [Blok & Pigozzi 1989](https://doi.org/10.1090/memo/0396), *Algebraizable Logics*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Multi-Formula Deduction–Detachment Property and Blok–Pigozzi DDT ↔ EDPC Equivalence

`PaperLib.Logic.AlgebraicLogic.DeductionEDPC` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/AlgebraicLogic/DeductionEDPC.lean) · 7 public theorems · 7 definitions · 929 lines

General abstract algebraic logic connecting the multi-formula Deduction–Detachment Property (`DDT`) and Equationally Definable Principal Congruences (`EDPC`):

- Multi-formula deduction–detachment (`HasMultiDedProp`), specialization from single-formula `HasDedProp` (`HasMultiDedProp.of_hasDedProp`), and collapsing `HasMultiDedProp` to `HasDedProp` in the presence of conjunction (`hasDedProp_of_hasMultiDedProp_of_conj`).
- The Blok–Pigozzi DDT ↔ EDPC equivalence (`hasEDPC_of_hasMultiDedProp`, `hasMultiDedProp_of_hasEDPC`, `hasEDPC_iff_exists_hasMultiDedProp`) for any logic algebraizable with an equational variety `V`.

**Main declarations**

- `AlgebraicLogic.HasMultiDedProp`, `AlgebraicLogic.hasMultiDedProp_def`, `AlgebraicLogic.hasMultiDedProp_iff`, `AlgebraicLogic.HasMultiDedProp.of_hasDedProp`, `AlgebraicLogic.hasDedProp_of_hasMultiDedProp_of_conj`: multi-formula deduction–detachment and conjunction collapse.
- `AlgebraicLogic.hasEDPC_of_hasMultiDedProp`, `AlgebraicLogic.hasMultiDedProp_of_hasEDPC`, `AlgebraicLogic.hasEDPC_iff_exists_hasMultiDedProp`: Blok–Pigozzi DDT ↔ EDPC equivalence.

**Literature-linked results**

- *theorem, exact match* — Conjunction collapse of multi-formula DDT to single-formula DDT and bidirectional equivalence between multi-formula DDT and EDPC. (5 declarations; Blok & Pigozzi 1989; Blok & Pigozzi 1994)

**Sources**: [Blok & Pigozzi 1989](https://doi.org/10.1090/memo/0396), *Algebraizable Logics*; [Blok & Pigozzi 1982](https://doi.org/10.1007/bf02483723), *On the structure of varieties with equationally definable principal congruences I*; [Blok & Pigozzi 1994](https://doi.org/10.1007/bf01188178), *On the structure of varieties with equationally definable principal congruences IV*


### Equational Consequence, Structural Transformers, and Blok-Pigozzi Algebraizability

`PaperLib.Logic.AlgebraicLogic.Equational` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/AlgebraicLogic/Equational.lean) · 125 public theorems · 10 definitions · 1,119 lines

Semantic equational consequence (`EquationalEntails`, `EquationalEntailsSet`, `EquationalEquiv`) over classes of bundled first-order structures, invariance of equational consequence under substructure embeddings (`classS`) and indexed direct products (`classP`), structural single-variable equation transformers (`tauSubst`, `tauSubstSet`) and two-variable formula transformers (`rhoSubst`, `rhoSubstSet`), Blok-Pigozzi and Czelakowski algebraizability (`VarSententialLogic.IsAlgebraizableWith`, `VarSententialLogic.IsAlgebraizable`), the derived internal equivalence and detachment laws of equivalence formulas over arbitrary formulas and over deductive filters, and the two-element classical Boolean algebraizability benchmark.

**Main declarations**

- `FirstOrder.Language.EquationalEntails`, `FirstOrder.Language.EquationalEntailsSet`, `FirstOrder.Language.EquationalEquiv`: equational consequence and mutual equational equivalence over classes of bundled `L`-structures, homomorphism characterization, closure under Birkhoff rules and substitutions, and invariance under `classS` and `classP`.
- `FirstOrder.Language.tauSubst`, `FirstOrder.Language.tauSubstSet`, `FirstOrder.Language.rhoSubst`, `FirstOrder.Language.rhoSubstSet`: single-variable equation transformers and two-variable formula transformers with substitution and realization APIs.
- `FirstOrder.Language.VarSententialLogic.IsAlgebraizableWith`, `FirstOrder.Language.VarSententialLogic.IsAlgebraizable`: Czelakowski and finitary Blok-Pigozzi algebraizability and their invariance under `classS (classP ·)`.
- `VarSententialLogic.IsAlgebraizableWith.equationalEntails_iff`, `VarSententialLogic.IsAlgebraizableWith.entailsSet_rho_tau`, `VarSententialLogic.IsAlgebraizableWith.entailsSet_rho_self`, `VarSententialLogic.IsAlgebraizableWith.entailsSet_rho_symm`, `VarSententialLogic.IsAlgebraizableWith.entailsSet_rho_trans`, `VarSententialLogic.IsAlgebraizableWith.entailsSet_rho_func`, `VarSententialLogic.IsAlgebraizableWith.entails_of_rho`: dual equational-to-sentential translation, round-trip interderivability, and the five syntactic equivalence and detachment laws of `ρ`.
- `VarSententialLogic.IsAlgebraizableWith.rho_self_mem_of_isLogicFilter`, `VarSententialLogic.IsAlgebraizableWith.rho_symm_of_isLogicFilter`, `VarSententialLogic.IsAlgebraizableWith.rho_trans_of_isLogicFilter`, `VarSententialLogic.IsAlgebraizableWith.rho_funMap_of_isLogicFilter`, `VarSententialLogic.IsAlgebraizableWith.rho_detachment_of_isLogicFilter`, `VarSententialLogic.IsAlgebraizableWith.rhoCongruence`: semantic filter equivalence laws and the `G`-compatible `L`-congruence defined by `ρ` over an infinite variable supply.
- `FirstOrder.Language.isAlgebraizableWith_boolClassicalLogic`, `FirstOrder.Language.isAlgebraizable_boolClassicalLogic`, `FirstOrder.Language.not_isAlgebraizable_boolClassicalLogic_punit`: algebraizability of `boolClassicalMatrix.logic Var` with respect to `{Bundled.of Bool}` and its quasivariety closure, paired with non-algebraizability over `{Bundled.of PUnit}`.

**Literature-linked results**

- *theorem, exact match* — Defines semantic equational consequence over structure classes and Blok-Pigozzi defining-equation transformers tau. (4 declarations; Blok & Pigozzi 1989; Blok 1992; Burris & Sankappanavar 1981)
- *theorem, exact match* — Algebraizability equivalence laws and two-element Boolean algebraizability of classical propositional logic (with trivial-carrier failure witness). (4 declarations; Blok & Pigozzi 1989; Font & Jansana 2017)

**Sources**: [Blok & Pigozzi 1989](https://doi.org/10.1090/memo/0396), *Algebraizable Logics*; [Blok 1992](https://openalex.org/W2253467077), *Algebraic Semantics for Universal Horn Logic Without Equality*; [Font, Jansana & Pigozzi 2003](https://doi.org/10.1023/a:1024621922509), *A Survey of Abstract Algebraic Logic*; [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [Font & Jansana 2017](https://doi.org/10.1017/9781316716915), *A General Algebraic Semantics for Sentential Logics*


### The Blok–Pigozzi Isomorphism Theorem and Relative Congruence Lattices

`PaperLib.Logic.AlgebraicLogic.Isomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/AlgebraicLogic/Isomorphism.lean) · 75 public theorems · 25 definitions · 1,093 lines

This module develops the Blok–Pigozzi Isomorphism Theorem for algebraizable sentential logics over an arbitrary first-order language `L : FirstOrder.Language.{u, v}`, together with the complete lattice structure of relative `K`-congruences `relCongruences K A`.

**Main declarations**

- `FirstOrder.Language.equivAlgSemantics.idem`, `IsEquivAlgSemantics.equivAlgSemantics_eq`, `IsEquationalVariety.equivAlgSemantics_eq`, `IsEquationalVariety.quotient_mem_struct`: closure properties of `equivAlgSemantics`, equivalent algebraic semantics, and equational varieties.
- `FirstOrder.Language.Congruence.comapLift`, `Congruence.quotientComapEquiv`, `Congruence.equivCongr`, `DeductiveFilter.equivCongr`, `relCongruences.comap`, `relCongruences.comapEquivAlg`, `relCongruences.equivCongrenceOfMemVariety`, `relCongruences.correspondence`: quotient transfers, pullbacks, variety congruence identification, and correspondence for relative congruences.
- `FirstOrder.Language.relCongruences.completeLattice`, `instCompleteLatticeRelCongruencesEquivAlg`, `relCongruences.conGen`, `relCongruences.conGenSet`: complete lattice structure and relative `K`-congruence generation.
- `FirstOrder.Language.phiCong`, `HasAlgebraizingPair.psiFilter`, `HasAlgebraizingPair.filterEquivAlgOrderIso`, `HasAlgebraizingPair.filterOrderIsoOfSubset`, `HasAlgebraizingPair.filterOrderIso`, `HasAlgebraizingPair.filterOrderIsoOfVariety`, `HasAlgebraizingPair.filterOrderIsoOfMemVariety`, `IsEquivAlgSemantics.filterOrderIso`: the Blok–Pigozzi Isomorphism Theorem `Fi_S(A) ≃o Con_K(A)` with complete-lattice preservation, pair independence, and naturality.

**Literature-linked results**

- *theorem, exact match* — Complete lattice of relative K-congruences and the Blok-Pigozzi order isomorphism between deductive filters and relative congruences. (5 declarations; Blok & Pigozzi 1989; Font & Jansana 2017)

**Sources**: [Blok & Pigozzi 1989](https://doi.org/10.1090/memo/0396), *Algebraizable Logics*; [Font, Jansana & Pigozzi 2003](https://doi.org/10.1023/a:1024621922509), *A Survey of Abstract Algebraic Logic*; [Font & Jansana 2017](https://doi.org/10.1017/9781316716915), *A General Algebraic Semantics for Sentential Logics*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*


### Bundled Language Reducts, Equational Semantic Consequence, and Leibniz Congruences

`PaperLib.Logic.AlgebraicLogic.LanguageReduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/AlgebraicLogic/LanguageReduct.lean) · 69 public theorems · 17 definitions · 805 lines

Reusable foundations for abstract algebraic logic over arbitrary first-order signatures `L : FirstOrder.Language.{u, v}`, developing bundled language reducts along `LHom`, interaction with the class operators `classH`, `classS`, `classP`, and `classHSP`, equation translation, equational semantic consequence `EqSemantic`, Blok–Pigozzi defining-equation and equivalence-formula transformers, deductive theories, Tarski congruences, and the Leibniz operator `Ω`.

**Main declarations**

- `FirstOrder.Language.LHom.reductBundled`, `FirstOrder.Language.LHom.reductClass`, `FirstOrder.Language.LHom.reductHom`, `FirstOrder.Language.LHom.reductEmbedding`, `FirstOrder.Language.LHom.reductEquiv`, `FirstOrder.Language.LHom.reductClass_classHSP_subset`, `FirstOrder.Language.LHom.onTerm_applyUnary`, `FirstOrder.Language.LHom.onTerm_applyBin`, `FirstOrder.Language.LHom.onFinEquation`, `FirstOrder.Language.LHom.satisfies_onFinEquation_iff`: bundled reducts, class-operator commutation, and equation translation.
- `AlgebraicLogic.EqSemantic`, `AlgebraicLogic.eqSemantic_classS_iff`, `AlgebraicLogic.eqSemantic_classP_iff`, `AlgebraicLogic.eqSemantic_onTerm_iff_reductClass`: equational semantic consequence `Γₑ ⊨_K φₑ` and closure/reduct transport.
- `AlgebraicLogic.defEqSet`, `AlgebraicLogic.defEqsOfSet`, `AlgebraicLogic.equivFmlSet`, `AlgebraicLogic.equivEqsOfSet`: Blok–Pigozzi transformers.
- `AlgebraicLogic.IsTheory`, `AlgebraicLogic.HasEquivCongruence`, `AlgebraicLogic.tarskiCongruence`, `AlgebraicLogic.substHole`, `AlgebraicLogic.leibnizCongruence`, `AlgebraicLogic.IsCompatibleWith`, `AlgebraicLogic.leibnizCongruence_isCompatibleWith`, `AlgebraicLogic.le_leibnizCongruence_of_isCompatibleWith`: theories, Tarski congruences, and the Leibniz congruence operator `Ω`.

**Literature-linked results**

- *theorem, exact match* — Bundled language reducts, HSP class-operator interaction, equational semantic consequence, and the Leibniz congruence operator. (5 declarations; Burris & Sankappanavar 1981; Blok & Pigozzi 1989)

**Sources**: [Blok & Pigozzi 1989](https://doi.org/10.1090/memo/0396), *Algebraizable Logics*; [Font, Jansana & Pigozzi 2003](https://doi.org/10.1023/a:1024621922509), *A Survey of Abstract Algebraic Logic*; [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*


### Czelakowski's Maehara Interpolation Equivalence for Algebraizable Logics

`PaperLib.Logic.AlgebraicLogic.MaeharaInterpolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/AlgebraicLogic/MaeharaInterpolation.lean) · 26 public theorems · 6 definitions · 1,321 lines

General algebraic logic characterization of Maehara interpolation for Blok–Pigozzi algebraizable consequence relations over equational varieties, proved in Lean with standard Lean axioms across arbitrary first-order signature and carrier universes.

**Main definitions**

- `PaperLib.MatrixLogic.HasNonemptySetMIP`: set-conclusion Maehara interpolation under nonempty variable overlap.
- `PaperLib.MatrixLogic.instIsAlgebraicImpSemilatticeLang`, `PaperLib.MatrixLogic.instNonemptyImpSemilatticeConstants`: algebraic and constant-nonemptiness instances for `impSemilatticeLang`.

**Main results**

- `PaperLib.MatrixLogic.HasSetMIP.hasNonemptySetMIP`, `PaperLib.MatrixLogic.HasMIP.hasNonemptySetMIP`, `PaperLib.MatrixLogic.HasNonemptySetMIP.exists_finset`, `PaperLib.MatrixLogic.HasNonemptySetMIP.hasMIP_of_hasConjProp`, `PaperLib.MatrixLogic.hasNonemptySetMIP_iff_hasMIP`, `PaperLib.MatrixLogic.IsAlgebraizableWith.hasNonemptySetMIP_iff_hasMIP`: finitary interpolant extraction and equivalence with single-formula `HasMIP` in the presence of conjunction and a unary theorem schema.
- `PaperLib.MatrixLogic.IsAlgebraizableWith.hasNonemptySetMIP_of_hasTransferableInjectionsProperty`, `PaperLib.MatrixLogic.IsAlgebraizableWith.hasSetMIP_of_hasTransferableInjectionsProperty`, `PaperLib.MatrixLogic.IsAlgebraizableWith.hasMIP_of_hasTransferableInjectionsProperty`, `PaperLib.MatrixLogic.IsAlgebraizableWith.hasDIP_of_hasTransferableInjectionsProperty`: constructive proof that `HasTransferableInjectionsProperty` on `Variety.algClass V` implies `HasNonemptySetMIP` (and unrestricted `HasSetMIP` when `Nonempty L.Constants`, as well as `HasMIP` and `HasDIP` when `R` admits conjunction).
- `PaperLib.MatrixLogic.IsAlgebraizableWith.hasTransferableInjectionsProperty_of_hasNonemptySetMIP`, `PaperLib.MatrixLogic.IsAlgebraizableWith.hasTransferableInjectionsProperty_of_hasMIP`: converse proof over algebraic languages and infinite variable sets `[Infinite P]` via three-sorted amalgamated diagrams over `B ⊕ A ⊕ C`.
- `PaperLib.MatrixLogic.IsAlgebraizableWith.hasNonemptySetMIP_iff_hasTransferableInjectionsProperty` and `PaperLib.MatrixLogic.IsAlgebraizableWith.hasSetMIP_iff_hasTransferableInjectionsProperty`, `PaperLib.MatrixLogic.IsAlgebraizableWith.hasMIP_iff_hasTransferableInjectionsProperty`, `PaperLib.MatrixLogic.IsAlgebraizableWith.hasMIP_iff_cep_and_ap`: Czelakowski's Equivalence Theorem and its combination with Bacsich's equivalence (`TIP ↔ CEP ∧ AP`), together with universe-`0` convenience specializations.
- `PaperLib.MatrixLogic.hasClassCEP_impSemilattice`, `PaperLib.MatrixLogic.hasMIP_impSemilattice_iff_tip`, `PaperLib.MatrixLogic.hasSetMIP_impSemilattice_iff_tip`, `PaperLib.MatrixLogic.hasMIP_impSemilattice_iff_ap`: Nemitz's Congruence Extension Property and concrete Czelakowski–Bacsich interpolation characterizations for `impSemilatticeVariety`.

**Literature-linked results**

- *theorem, exact match* — Czelakowski (1985) equivalence between Maehara interpolation, the transferable injections property, and CEP + AP in the equivalent variety. (6 declarations; Czelakowski 1985; Czelakowski & Pigozzi 2003)

**Sources**: [Czelakowski 1985](https://doi.org/10.1007/bf00394446), *Sentential logics and Maehara Interpolation Property*; [Czelakowski & Pigozzi 2003](https://openalex.org/W104562732), *Amalgamation and Interpolation in Abstract Algebraic Logic*; [Blok & Pigozzi 1989](https://doi.org/10.1090/memo/0396), *Algebraizable Logics*; [Herrmann 1996](https://doi.org/10.1007/bf00370843), *Equivalential and algebraizable logics*


### Sentential Consequence Relations, Deductive Equivalence, and Logical Matrices

`PaperLib.Logic.AlgebraicLogic.Matrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/AlgebraicLogic/Matrix.lean) · 181 public theorems · 37 definitions · 1,486 lines

Domain-agnostic foundations of Abstract Algebraic Logic over arbitrary first-order languages `L` and variable types `Var`: structural sentential consequence relations (`VarSententialLogic`) and their complete lattice, unary and binary formula substitutions (`substSingle`, `substPair`), the parameterized Deduction-Detachment Theorem (`HasDDTWith`, `HasDDT`, `HasFiniteDDT`), cross-language deductive equivalence (`DeductivelyEquivWith`, `IsDeductivelyEquiv`) with its Blok-Jónsson and Galatos-Tsinakis symmetry and transitivity theorems, logical matrices (`LogicalMatrix`), finitarity of finite matrices via Tychonoff compactness (`LogicalMatrix.isFinitary_logic`), logic filters, antitheorems, submatrices, language reducts, conservative matrix extensions, subreducts, and the two-element classical Boolean benchmark matrix `boolClassicalMatrix`.

**Main declarations**

- `FirstOrder.Language.VarSententialLogic`, `VarSententialLogic.Entails`, `VarSententialLogic.EntailsSet`, `VarSententialLogic.Interderivable`, `VarSententialLogic.IsTheorem`, `VarSententialLogic.IsNontrivial`, `VarSententialLogic.IsFinitary`: structural consequence relations, complete lattice, and finitarity.
- `FirstOrder.Language.substSingle`, `FirstOrder.Language.substSingleSet`, `FirstOrder.Language.substPair`, `FirstOrder.Language.substPairSet`, `VarSententialLogic.HasDDTWith`, `VarSententialLogic.HasDDT`, `VarSententialLogic.HasFiniteDDT`: formula substitutions, the Deduction-Detachment Theorem, detachment, and reflexive theoremhood.
- `VarSententialLogic.DeductivelyEquivWith`, `VarSententialLogic.IsDeductivelyEquiv`, `DeductivelyEquivWith.entailsSet_rho_tau`, `DeductivelyEquivWith.symm`, `DeductivelyEquivWith.trans`: deductive equivalence and its reflexivity, symmetry, transitivity.
- `FirstOrder.Language.LogicalMatrix`, `LogicalMatrix.Entails`, `LogicalMatrix.logic`, `LogicalMatrix.isFinitary_logic`, `LogicalMatrix.IsModelOf`, `LogicalMatrix.IsCharacteristicFor`, `VarSententialLogic.IsLogicFilter`, `VarSententialLogic.IsAntitheoremAt`: matrix consequence, homomorphism characterization, finitarity of finite matrices, logic filters, and antitheorems.
- `LogicalMatrix.IsSubmatrix`, `LogicalMatrix.reduct`, `LogicalMatrix.entails_reduct_iff`, `FirstOrder.Language.IsSubreduct`, `LogicalMatrix.IsMatrixSubreduct`: submatrices, language-map reducts, conservative matrix extensions, and algebraic/matrix subreducts.
- `FirstOrder.Language.ClassicalPropFunc`, `FirstOrder.Language.classicalPropLang`, `FirstOrder.Language.boolClassicalMatrix`: classical propositional language `⟨∧, ∨, ¬⟩` and two-element Boolean matrix `⟨Bool, {true}⟩`.

**Literature-linked results**

- *theorem, exact match* — Cross-language deductive equivalence of Blok-Jonsson and parameterized deduction-detachment property. (4 declarations; Blok & Jónsson 2006; Blok & Pigozzi 1989)
- *theorem, exact match* — Logical matrices (Los-Suszko), finitarity of finite matrix logics by compactness, and classical Boolean benchmark matrix. (4 declarations; Łoś & Suszko 1958; Wójcicki 1970; Font, Jansana & Pigozzi 2003)

**Sources**: [Łoś & Suszko 1958](https://doi.org/10.1016/s1385-7258(58)50024-9), *Remarks on sentential logics*; [Wójcicki 1970](https://doi.org/10.4064/fm-68-3-269-279), *Some remarks on the consequence operation in sentential logics*; [Blok & Jónsson 2006](https://doi.org/10.1007/s11225-006-8299-z), *Equivalence of Consequence Operations*; [Font, Jansana & Pigozzi 2003](https://doi.org/10.1023/a:1024621922509), *A Survey of Abstract Algebraic Logic*; [Font & Jansana 2017](https://doi.org/10.1017/9781316716915), *A General Algebraic Semantics for Sentential Logics*; [Blok & Pigozzi 1989](https://doi.org/10.1090/memo/0396), *Algebraizable Logics*


### Leibniz and Suszko Congruences, Reduced Matrices, and the Algebraic Counterpart

`PaperLib.Logic.AlgebraicLogic.Reduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/AlgebraicLogic/Reduction.lean) · 105 public theorems · 14 definitions · 1,290 lines

General reduction theory of logical matrices and structural sentential consequence relations over arbitrary first-order languages `L`: congruence compatibility with designated subsets, the Leibniz congruence `leibnizCong` defined by parametric polynomial indiscernibility and its characterization as the greatest congruence compatible with a subset, generated logic filters `filterGen`, the Suszko congruence `suszkoCong`, Leibniz-reduced and Suszko-reduced matrix models, compatible quotient matrices and Suszko quotients preserving matrix consequence, `n`-valued logics (`IsNValuedAt`), the algebraic counterpart `algClass`, the isomorphism, subdirect-product, and quasivariety class operators (`classI`, `classPs`, `classISP`), closure of `algClass` under isomorphisms and subdirect products, the Burris–Sankappanavar kernel-intersection characterization of `classISP {B}`, the Tychonoff compactness characterization of `classISP {A}` via finitary quasi-identities for finite `A`, and the `2`-valued reducedness benchmark on `boolClassicalMatrix`.

**Main declarations**

- `FirstOrder.Language.Congruence.IsCompatibleWith`, `FirstOrder.Language.leibnizCong`, `FirstOrder.Language.leibnizCong_isCompatibleWith`, `FirstOrder.Language.le_leibnizCong_iff`, `FirstOrder.Language.leibnizCong_preimage_of_surjective`: congruence compatibility with subsets and the Leibniz congruence as the greatest compatible congruence.
- `FirstOrder.Language.VarSententialLogic.filterGen`, `FirstOrder.Language.suszkoCong`, `FirstOrder.Language.suszkoCong_rel`, `FirstOrder.Language.le_suszkoCong_iff`, `FirstOrder.Language.suszkoCong_le_leibnizCong`: generated logic filters and the Suszko congruence.
- `FirstOrder.Language.LogicalMatrix.IsLeibnizReduced`, `FirstOrder.Language.LogicalMatrix.IsReducedModelOf`, `FirstOrder.Language.LogicalMatrix.quotient`, `FirstOrder.Language.LogicalMatrix.suszkoQuotient`, `FirstOrder.Language.LogicalMatrix.entails_quotient_iff`, `FirstOrder.Language.LogicalMatrix.entails_suszkoQuotient_iff`, `FirstOrder.Language.LogicalMatrix.suszkoQuotient_isReducedModelOf`: reduced matrix models and consequence-preserving compatible/Suszko quotient matrices.
- `FirstOrder.Language.VarSententialLogic.IsNValuedAt`, `FirstOrder.Language.VarSententialLogic.IsNValuedAt.le_card_of_isCharacteristicFor`, `FirstOrder.Language.VarSententialLogic.algClass`: `n`-valued sentential logics and the algebraic counterpart `Alg(Λ)` of carrier reducts of reduced matrix models.
- `FirstOrder.Language.classI`, `FirstOrder.Language.classPs`, `FirstOrder.Language.classISP`, `FirstOrder.Language.classI_algClass`, `FirstOrder.Language.classPs_algClass`, `FirstOrder.Language.mem_algClass_of_isSubdirect`: isomorphism, subdirect-product, and `ISP` class operators together with closure of `Λ.algClass`.
- `FirstOrder.Language.mem_classISP_singleton_of_iInf_ker_eq_bot`, `FirstOrder.Language.mem_classISP_singleton_iff_exists_hom_iInf_ker_eq_bot`, `FirstOrder.Language.mem_classISP_singleton_iff_forall_ne_exists_hom`, `FirstOrder.Language.mem_classISP_singleton_tfae`: Burris–Sankappanavar kernel-intersection characterizations of `classISP {B}`.
- `FirstOrder.Language.mem_classISP_singleton_iff_forall_quasiIdentity`: Tychonoff compactness characterization of `classISP {A}` by finitary quasi-identities for finite `A`.
- `FirstOrder.Language.boolClassicalMatrix_isReducedModelOf`, `FirstOrder.Language.isNValuedAt_two_boolClassicalLogic_nat`: classical Boolean `2`-valued benchmark.

**Literature-linked results**

- *theorem, exact match* — Leibniz and Suszko congruences, reduced matrix models, Suszko quotient, and the algebraic counterpart class Alg(S). (6 declarations; Font, Jansana & Pigozzi 2003; Font & Jansana 2017)
- *theorem, exact match* — Burris-Sankappanavar kernel-intersection and quasi-identity characterizations of the quasivariety ISP({B}). (4 declarations; Burris & Sankappanavar 1981; Czelakowski 1980)

**Sources**: [Font, Jansana & Pigozzi 2003](https://doi.org/10.1023/a:1024621922509), *A Survey of Abstract Algebraic Logic*; [Font & Jansana 2017](https://doi.org/10.1017/9781316716915), *A General Algebraic Semantics for Sentential Logics*; [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [Czelakowski 1980](https://doi.org/10.1007/bf00373095), *Reduced products of logical matrices*


### Commutative-Ring Separation for Sentential Craig Interpolation vs. Amalgamation

`PaperLib.Logic.AlgebraicLogic.RingCounterexample` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/AlgebraicLogic/RingCounterexample.lean) · 28 public theorems · 6 definitions · 987 lines

This module constructs the canonical equational sentential logic `commRingLogic` ($S_{\mathrm{CR}}$) over `FirstOrder.Language.ring`, identifies its consequence relation with ideal membership in the polynomial ring `MvPolynomial ℕ ℤ`, proves that `commRingLogic` is finitary and finitely algebraizable with equivalent algebraic semantics `commRingClass`, establishes finitary Craig interpolation (without side premises) for `commRingLogic`, and refutes both the amalgamation property for `commRingClass` and Maehara interpolation (with side premises) for `commRingLogic`.

**Main declarations**

- `FirstOrder.Language.mvPolyOfTerm`, `FirstOrder.Language.termOfMvPoly`: bidirectional translation between `Language.ring.Term α` and `MvPolynomial α ℤ` preserving variable supports and realizations in compatible commutative rings.
- `FirstOrder.Language.eqConseq_commRingClass_iff_mem_ideal`, `FirstOrder.Language.eqConseq_commRingClass_iff`: ideal-membership characterization and universe invariance of equational consequence over `commRingClass`.
- `FirstOrder.Language.commRingLogic`, `FirstOrder.Language.commRingLogic_entails_iff_mem_ideal`, `FirstOrder.Language.isFinitary_commRingLogic`: the commutative-ring sentential logic `commRingLogic`, its ideal-membership characterization, and finitariness.
- `FirstOrder.Language.hasAlgebraizingPair_commRingLogic`, `FirstOrder.Language.isFinitelyAlgebraizableWrt_commRingLogic`, `FirstOrder.Language.isFinitelyAlgebraizable_commRingLogic`, `FirstOrder.Language.isEquivAlgSemantics_commRingLogic`: finite algebraizability of `commRingLogic` via `τ(x) = {(x, 0)}` and `Δ(x, y) = {x + -y}` with equivalent algebraic semantics `commRingClass`.
- `FirstOrder.Language.commRingLogic_craig_property`: finitary Craig interpolation (without side premises) for `commRingLogic`.
- `FirstOrder.Language.commRingClass_not_amalgamation`, `FirstOrder.Language.commRingLogic_not_maehara_property`: counterexamples showing that `commRingClass` fails the amalgamation property (via `ℤ[x]`, `ℤ[x, x⁻¹]`, and `ℤ[x, y]/(xy)`) and `commRingLogic` fails Maehara interpolation (via `{z * x - 1}` and `{x * y}` entailing `y`).

**Literature-linked results**

- *theorem, exact match* — Canonical commutative-ring counterexample separating finitary Craig interpolation (which holds) from amalgamation of commutative rings and Maehara interpolation (both fail). (8 declarations; Czelakowski & Pigozzi 2003; Blok & Pigozzi 1989; Madarász & Sayed-Ahmed 2007)

**Sources**: [Czelakowski & Pigozzi 2003](https://openalex.org/W104562732), *Amalgamation and Interpolation in Abstract Algebraic Logic*; [Blok & Pigozzi 1989](https://doi.org/10.1090/memo/0396), *Algebraizable Logics*; [Madarász & Sayed-Ahmed 2007](https://doi.org/10.1007/s00012-007-1987-3), *Amalgamation, interpolation and epimorphisms in algebraic logic*


### Free Term-Subalgebra Filters and Equational-Consequence Congruences

`PaperLib.Logic.AlgebraicLogic.TermFilters` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/AlgebraicLogic/TermFilters.lean) · 46 public theorems · 6 definitions · 602 lines

This module establishes the syntactic deductive-filter and relative-congruence infrastructure on restricted term subalgebras `L.Term Y` (`Y : Set ℕ`) used by algebraic-logic bridge theorems. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `FirstOrder.Language.Term.relabelHom`: syntactic variable-relabelling `L`-homomorphism `L.Term α →[L] L.Term β`.
- `FirstOrder.Language.relabelEq`: variable relabelling on formal equations `L.Term α × L.Term α`.
- `FirstOrder.Language.applyEqTransTerm`: unary defining-equation translation `τ(Γ)` on `L.Term α`.
- `FirstOrder.Language.applyFormTransTerm`: binary equivalence-formula translation `Δ(Θ)` on `L.Term α`.
- `FirstOrder.Language.DeductiveFilter.termFilter`: the deductive filter `F_Y(Θ₀)` on `L.Term Y` generated by `Θ₀`.
- `FirstOrder.Language.eqConseqCongruence`: the relative `K`-congruence `Θ_K^{Fm(Y)}(Θ)` on `L.Term Y` generated by `Θ`.

**Main results**

- `FirstOrder.Language.DeductiveFilter.termFilter_eq_filterGen`: identification of `DeductiveFilter.termFilter S Y Θ₀` with `DeductiveFilter.filterGen S (L.Term Y) Θ₀`.
- `FirstOrder.Language.DeductiveFilter.comap_relabelHom_termFilter_eq`, `FirstOrder.Language.DeductiveFilter.comap_relabelHom_termFilter_image`, `FirstOrder.Language.phiCong_termFilter_comap_eq`: pullback stability along inclusions `Y₀ ⊆ Y₁` and intersection-amalgamation congruence compatibility.
- `FirstOrder.Language.eqConseqCongruence_mem_equivAlgSemantics`, `FirstOrder.Language.eqConseqCongruence_eq_conGenSetEquivAlg`, `FirstOrder.Language.eqConseqCongruence_eq_conGenSet`, `FirstOrder.Language.eqConseqCongruence_ulift_mem`: closure membership and relative congruence generation for `eqConseqCongruence`, including `ULift` transport across universes.
- `FirstOrder.Language.HasAlgebraizingPair.phiCong_termFilter_eq_eqConseqCongruence`, `FirstOrder.Language.HasAlgebraizingPair.eqConseqCongruence_eq_phiCong_termFilter`, `FirstOrder.Language.HasAlgebraizingPair.filterEquivAlgOrderIso_termFilter`, `FirstOrder.Language.HasAlgebraizingPair.conGenSetEquivAlg_eq_filterEquivAlgOrderIso`: Blok–Pigozzi term-subalgebra bridge identities.

**Literature-linked results**

- *theorem, exact match* — Identifies relative K-congruences with generated deductive filters on L.Term Y under an algebraizing pair. (5 declarations; Blok & Pigozzi 1989; Font & Jansana 2017)

**Sources**: [Blok & Pigozzi 1989](https://doi.org/10.1090/memo/0396), *Algebraizable Logics*; [Font, Jansana & Pigozzi 2003](https://doi.org/10.1023/a:1024621922509), *A Survey of Abstract Algebraic Logic*; [Font & Jansana 2017](https://doi.org/10.1017/9781316716915), *A General Algebraic Semantics for Sentential Logics*


