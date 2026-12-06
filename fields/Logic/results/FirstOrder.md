# First Order

Area `PaperLib.Logic.FirstOrder` of DeepMind's PaperLib: 7 modules, 346 public theorems, 226 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `EhrenfeuchtFraisseLindstrom/EhrenfeuchtFraisseHanf` | 43 | Ehrenfeucht-Fraisse Games, Lindstrom Rank Characterization, and Gaifman-Hanf Locality |
| `GentzenCutHerbrandCraig/GentzenCutCraig` | 4 | Herbrand's Theorem, Maehara's Lemma, Craig–Lyndon Interpolation, and Beth Definability |
| `GentzenCutHerbrandCraig/GentzenCutElimination` | 28 | Gentzen LK and LJ Sequent Calculi and Cut-Elimination |
| `HerbrandWitnessing` | 8 | Krajíček–Pudlák–Takeuti Witnessing for Universal First-Order Theories |
| `LindstromTheoremFefermanV/LindstromFefermanVaught` | 47 | Lindström's Characterization Theorems and Feferman–Vaught Product Decomposition |
| `TwoVariable/Bisimulation` | 59 | Bisimulations for Two-Variable First-Order Logic and Its Fragments |
| `TwoVariable/Defs` | 157 | Two-Variable First-Order Logic: Syntax, Fragments, and Binary Models |

### Ehrenfeucht-Fraisse Games, Lindstrom Rank Characterization, and Gaifman-Hanf Locality

`PaperLib.Logic.FirstOrder.EhrenfeuchtFraisseLindstrom.EhrenfeuchtFraisseHanf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/FirstOrder/EhrenfeuchtFraisseLindstrom/EhrenfeuchtFraisseHanf.lean) · 43 public theorems · 36 definitions · 1,487 lines

Finite-round Ehrenfeucht-Fraisse pebble games, Hintikka characteristic rank formulas, the Lindstrom-Ehrenfeucht-Fraisse characterization of first-order logic over relational signatures, Hanf's sphere-locality theorem for bounded-degree structures, and finite non-definability witnesses under standard Lean axioms. Source fragment: (`\label{sec:efl_overview}`).

**Public declarations** (extracted from source; the module docstring lists none)

`EhrenfeuchtFraisseWin`, `ehrenfeuchtFraisseWin_def`, `ehrenfeuchtFraisseWin_zero_iff`, `ehrenfeuchtFraisseWin_succ_iff`, `ehrenfeuchtFraisseWin_refl`, `ehrenfeuchtFraisseWin_symm`, `ehrenfeuchtFraisseWin_trans`, `ehrenfeuchtFraisseWin_mono`, `ehrenfeuchtFraisseWin_comp`, `ehrenfeuchtFraisseWin_succ_iff_of_nonempty`, `ehrenfeuchtFraisseWin_of_equiv`, `hintikkaRankFormula`, `hintikkaRankFormula_def`, `quantifierRank_hintikkaRankFormula_le`, `realize_hintikkaRankFormula_iff`, `ehrenfeuchtFraisse_finiteVocab_tfae`, `ehrenfeuchtFraisse_finiteVocab_rankEquiv_iff`, `RelationallyExpressivelyLe`, `relationallyExpressivelyLe_def`, `RelationallyExpressivelyLe.of_expressivelyLe`, `RelationallyExpressivelyEquiv`, `relationallyExpressivelyEquiv_def`, `HasFiniteEFRankBound`, `hasFiniteEFRankBound_def`, `efBounded_firstOrder_definable_iff`, `hasFiniteEFRankBound_of_expressivelyLe_firstOrder`, `lindstrom_ehrenfeuchtFraisse_characterization`, `lindstrom_ehrenfeuchtFraisse_iff`, `hanfRadius`, `hanfRadius_zero`, `hanfRadius_succ`, `hanfRadius_mono`, `hanfBallBound`, `hanfBallBound_def`, `hanfBallBound_mono`, `hanfThreshold`, `hanfThreshold_def`, `encard_gaifmanBall_le`, `PointedBallIso`, `PointedBallIso.ext` …

**Literature-linked results**

- *theorem, close match* — Fraïssé-Ehrenfeucht theorem over finite relational signatures equating k-round Duplicator winning strategies with quantifier-rank-k first-order equivalence. (2 declarations; Ehrenfeucht 1961; Libkin 2004)
- *theorem, close match* — EF-rank characterization of first-order definability, Hanf's sphere-locality theorem for bounded-degree structures, and first-order non-definability of even cardinality and graph connectivity. (6 declarations; Libkin 2004)

**Sources**: [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Ehrenfeucht 1961](https://doi.org/10.4064/fm-49-2-129-141), *An application of games to the completeness problem for formalized theories*


### Herbrand's Theorem, Maehara's Lemma, Craig–Lyndon Interpolation, and Beth Definability

`PaperLib.Logic.FirstOrder.GentzenCutHerbrandCraig.GentzenCutCraig` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/FirstOrder/GentzenCutHerbrandCraig/GentzenCutCraig.lean) · 4 public theorems · 15 definitions · 614 lines

Building on cut-free derivations in `GentzenCutElimination`, this module establishes Herbrand's existential disjunction theorem, Maehara's partitioned-sequent interpolation lemma with Lyndon polarity and free-variable bounds, Craig–Lyndon interpolation, Beth's definability theorem, and concrete classical-versus-intuitionistic separation witnesses under standard Lean axioms.

**Main definitions**

- `PaperLib.Logic.KripkeJoyalGentzenBuchi.freeVarTuple`: canonical tuple of distinct free variables `x_0, ..., x_{l-1}`.

**Main results**

- `PaperLib.Logic.KripkeJoyalGentzenBuchi.herbrand_existentialDisjunction_cutFree`: Herbrand's existential disjunction theorem from cut-free `LK`.
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.maeharaLemma_craigLyndon_interpolation`: Maehara's lemma, Craig–Lyndon interpolation, and Beth definability.
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.lk_excluded_middle` and `PaperLib.Logic.KripkeJoyalGentzenBuchi.not_lj_excluded_middle_atomic`: classical vs. intuitionistic separation witnesses.

**Literature-linked results**

- *theorem, close match* — Herbrand's existential disjunction theorem extracted from cut-free LK derivations. (1 declaration; Gentzen 1935; Schwichtenberg 1977)
- *theorem, close match* — Maehara's partitioned-sequent interpolation lemma with Lyndon relation-polarity tracking, Craig-Lyndon interpolation, syntactic Beth definability, and LK vs. LJ excluded-middle separation. (3 declarations; Craig 1957; Lyndon 1959; Beth 1953)

**Sources**: [Schwichtenberg 1977](https://doi.org/10.1016/s0049-237x(08)71124-8), *Proof Theory: Some Applications of Cut-Elimination*; [Henkin 1963](https://doi.org/10.2307/2271066), *An extension of the Craig-Lyndon interpolation theorem*; [Gentzen 1935](https://doi.org/10.1007/bf01201363), *Untersuchungen über das logische Schließen. II*; [Craig 1957](https://doi.org/10.2307/2963594), *Three uses of the Herbrand-Gentzen theorem in relating model theory and proof theory*; [Lyndon 1959](https://doi.org/10.2140/pjm.1959.9.129), *An interpolation theorem in the predicate calculus*; [Beth 1953](https://doi.org/10.1016/s1385-7258(53)50042-3), *On Padoa’s Method in the Theory of Definition*


### Gentzen LK and LJ Sequent Calculi and Cut-Elimination

`PaperLib.Logic.FirstOrder.GentzenCutHerbrandCraig.GentzenCutElimination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/FirstOrder/GentzenCutHerbrandCraig/GentzenCutElimination.lean) · 28 public theorems · 72 definitions · 1,202 lines

Syntactic proof theory for first-order logic over an arbitrary language `L`, proved under standard Lean axioms. Using a locally nameless formula representation (`Sum.inl` free variables, `Sum.inr` De Bruijn bound indices), this module develops the classical multi-succedent sequent calculus `LK` and the intuitionistic single-succedent sequent calculus `LJ` and establishes Gentzen's Hauptsatz (cut-elimination), the subformula property, syntactic consistency, and the intuitionistic disjunction and existence witness properties.

**Main definitions**

- `PaperLib.Logic.KripkeJoyalGentzenBuchi.SeqFormula`: locally nameless first-order sequent formulas with rank, local closure, opening/closing, polarity, relation renaming, and subformula relation.
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.LKDeriv` and `PaperLib.Logic.KripkeJoyalGentzenBuchi.LKDerivable`: classical sequent calculus `LK` indexed by a cut-permission flag.
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.LJDeriv` and `PaperLib.Logic.KripkeJoyalGentzenBuchi.LJDerivable`: intuitionistic sequent calculus `LJ` indexed by a cut-permission flag.

**Main results**

- `PaperLib.Logic.KripkeJoyalGentzenBuchi.gentzenLK_cutElimination_subformula`: Gentzen's cut-elimination theorem, subformula property, and syntactic consistency for `LK`.
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.gentzenLJ_cutElimination_disjunctionWitness`: Gentzen's cut-elimination theorem, syntactic consistency, disjunction property, and existence property for `LJ`.

**Literature-linked results**

- *theorem, close match* — Gentzen's Hauptsatz (cut-elimination), subformula property, syntactic consistency, and intuitionistic disjunction and existence witness properties for LK and LJ. (7 declarations; Gentzen 1935)

**Sources**: [Gentzen 1935](https://doi.org/10.1007/bf01201363), *Untersuchungen über das logische Schließen. II*; [Schwichtenberg 1977](https://doi.org/10.1016/s0049-237x(08)71124-8), *Proof Theory: Some Applications of Cut-Elimination*; [Gentzen 1935](https://doi.org/10.1007/bf01201353), *Untersuchungen über das logische Schließen. I*


### Krajíček–Pudlák–Takeuti Witnessing for Universal First-Order Theories

`PaperLib.Logic.FirstOrder.HerbrandWitnessing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/FirstOrder/HerbrandWitnessing.lean) · 8 public theorems · 14 definitions · 610 lines

This module proves the general model-theoretic Krajíček–Pudlák–Takeuti (KPT) witnessing theorem (Herbrand's theorem for `∀∃∀` formulas) over universal first-order theories under standard Lean axioms.

**Main definitions**

- `PaperLib.FirstOrder.forallExistsForallFormula`: the `∀∃∀` formula `∃ y ∀ z φ(x⃗, y, z)` with free parameter variables `x⃗ : α` associated to an open formula `φ : L.Formula (α ⊕ Fin 2)`.
- `PaperLib.FirstOrder.KPTWitnessStrategy`: a `k`-round adaptive sequence of `L`-terms `t_i : L.Term (α ⊕ Fin i)` depending on parameters in `α` and the first `i` counterexample variables.
- `PaperLib.FirstOrder.kptRoundFormula`, `PaperLib.FirstOrder.kptDisjunctionFormula`: the single-step formula `φ(x⃗, t_i(x⃗, z_{<i}), z_i)` and the `k`-round disjunction over `i : Fin k`.
- `PaperLib.FirstOrder.StudentWinsInModel`: semantic victory of a `KPTWitnessStrategy` against every counterexample sequence in a given `L`-structure `M`.

**Main results**

- `PaperLib.FirstOrder.realize_forallExistsForallFormula`: semantic characterization of `forallExistsForallFormula`.
- `PaperLib.FirstOrder.realize_kptDisjunctionFormula`: semantic characterization of `kptDisjunctionFormula`.
- `PaperLib.FirstOrder.exists_kpt_witness_of_isUniversal`: the Krajíček–Pudlák–Takeuti witnessing theorem for universal theories over countable function-symbol signatures.
- `PaperLib.FirstOrder.studentWinsInModel_of_models_kptDisjunction`: specialization of a valid KPT disjunction to an arbitrary nonempty model of `T`.

**Sources**: [Krajíček 1995](https://doi.org/10.1017/cbo9780511529948), *Bounded arithmetic, propositional logic, and complexity theory*; [Cook & Nguyen 2010](https://doi.org/10.1017/cbo9780511676277), *Logical Foundations of Proof Complexity*


### Lindström's Characterization Theorems and Feferman–Vaught Product Decomposition

`PaperLib.Logic.FirstOrder.LindstromTheoremFefermanV.LindstromFefermanVaught` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/FirstOrder/LindstromTheoremFefermanV/LindstromFefermanVaught.lean) · 47 public theorems · 50 definitions · 1,495 lines

Develops four pillars of first-order and abstract model theory over `FirstOrder.Language` under standard Lean axioms: (1) Fraïssé back-and-forth systems (`IsBackAndForthSystem`) and countable isomorphism (`backForthSystem_partialIso_countableElemEq`); (2) Lindström's First Theorem (`lindstromFirstTheorem_compactLowenheim_isFO`) and sharpness witnesses; (3) Lindström's Second Theorem (`lindstromSecondTheorem_reValiditiesLowenheim_isFO`) via `HasREValidities` and Trakhtenbrot reduction; (4) Feferman–Vaught decomposition for binary direct products (`fefermanVaught_finiteProduct_foDecomposition`), congruence, and ring separation witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`IsBackAndForthSystem`, `isBackAndForthSystem_def`, `isBackAndForthSystem_iff`, `IsBackAndForthSystem.symm`, `isBackAndForthSystem_ofEquiv`, `IsBackAndForthSystem.toPotentialIso`, `exists_isBackAndForthSystem_iff_potentialIso`, `IsBackAndForthSystem.nonempty_equiv_of_cg`, `IsBackAndForthSystem.nonempty_equiv_of_countable`, `backForthSystem_partialIso_countableElemEq`, `IsBackAndForthSystem.abstractLogic_equiv_of_hasKarpProperty`, `exists_isFiniteBackAndForthSeq_iff_boundedRankEquiv`, `forall_isFiniteBackAndForthSeq_iff_elementarilyEquivalent`, `exists_nontrivial_backForthSystem_and_rank_separations`, `abstractLogic_regular_closure_summary`, `lindstromFirstTheorem_compactLowenheim_isFO`, `lindstromFirstTheorem_fullCompactness`, `lindstromFirstTheorem_karp_tfae`, `evenFinite_hasCountableDLS`, `lindstromFirst_sharpness_witnesses`, `EffectiveValidityCoding`, `validCodes`, `validCodes_def`, `validCodes_iff`, `validCodes_code_iff`, `HasREValidities`, `hasREValidities_iff`, `hasREValidities_def`, `firstOrder_entails_empty_iff_provable`, `firstOrderEffectiveValidityCoding`, `lindstromSecondTheorem_reValiditiesLowenheim_isFO`, `lindstromSecondTheorem_noStrictExtension`, `ProdBoolFormula`, `ProdBoolSentence`, `Eval`, `eval_left`, `eval_right`, `eval_top`, `eval_bot`, `eval_neg` …

**Literature-linked results**

- *theorem, close match* — Fraïssé-Karp countable back-and-forth isomorphism theorem and Lindström's First (compactness + countable downward Löwenheim-Skolem) and Second (RE validities + countable DLS) characterization theorems for first-order logic. (6 declarations; Hodges 1993)
- *theorem, close match* — Feferman-Vaught reduction decomposing first-order satisfaction on M x N into factor evaluations and preserving elementary equivalence under binary direct products. (3 declarations; Feferman & Vaught 1959)

**Sources**: Hodges 1997, *A Shorter Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Feferman & Vaught 1959](https://doi.org/10.4064/fm-47-1-57-103), *The first order properties of products of algebraic systems*


### Bisimulations for Two-Variable First-Order Logic and Its Fragments

`PaperLib.Logic.FirstOrder.TwoVariable.Bisimulation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/FirstOrder/TwoVariable/Bisimulation.lean) · 59 public theorems · 6 definitions · 840 lines

This module develops fragment-indexed two-variable bisimulations over binary relational models `BinStructure P`, proving invariance of formula satisfaction, equivalence-relation properties, closure under arbitrary unions and equivalence generation, fragment hierarchy inclusions, and soundness against Craig interpolation and explicit definability. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `TwoVariable.LitEquiv`: atomic agreement over fragment `L : Fragment` and signature `σ : Set P`.
- `TwoVariable.IsBisimulation`: back-and-forth two-variable bisimulation predicate on `SetRel (M₁.A × M₁.A) (M₂.A × M₂.A)`.
- `TwoVariable.greatestBisimulation`: union of all `(L, σ)`-bisimulations between `M₁` and `M₂`.
- `TwoVariable.Bisimilar`: existence of an `(L, σ)`-bisimulation relating two pairs.
- `TwoVariable.FormulaEquiv`: `(L, σ)`-formula equivalence of pairs across models.
- `TwoVariable.BisimConsistentIn`: existence of `(L, σ)`-bisimilar witnesses satisfying `φ` and `ψ`.

**Main results**

- `TwoVariable.IsBisimulation.satisfies_iff`, `TwoVariable.Bisimilar.formulaEquiv`: fundamental invariance of `(L, σ)`-formulas under two-variable bisimulations.
- `TwoVariable.isBisimulation_id`, `TwoVariable.IsBisimulation.inv`, `TwoVariable.IsBisimulation.comp`, `TwoVariable.IsBisimulation.eqvGen`, `TwoVariable.isBisimulation_sUnion`, `TwoVariable.isBisimulation_iUnion`, `TwoVariable.isBisimulation_greatestBisimulation`, `TwoVariable.mem_greatestBisimulation_iff`: closure of bisimulations under identity, converse, composition, equivalence closure, and unions.
- `TwoVariable.Bisimilar.refl`, `TwoVariable.Bisimilar.symm`, `TwoVariable.Bisimilar.trans`, `TwoVariable.bisimilar_equivalence`, `TwoVariable.Bisimilar.ulift`: equivalence properties and preservation under universe lifting.
- `TwoVariable.LitEquiv.toEqFree`, `TwoVariable.LitEquiv.toEqSubstFree`, `TwoVariable.IsBisimulation.toEqFree`, `TwoVariable.IsBisimulation.toEqSubstFree`, `TwoVariable.Bisimilar.toEqFree`, `TwoVariable.Bisimilar.toEqSubstFree`, `TwoVariable.FormulaEquiv.toEqFree`, `TwoVariable.FormulaEquiv.toEqSubstFree`: monotonicity along the signature and fragment hierarchy `.full → .eqFree → .eqSubstFree`.
- `TwoVariable.HasInterpolantIn.not_bisimConsistentIn`, `TwoVariable.HasInterpolantIn.not_bisimConsistentIn_inter`, `TwoVariable.HasExplicitDefIn.not_bisimConsistentIn`: soundness of bisimulation consistency as an obstruction to Craig interpolation and Beth explicit definability.
- `TwoVariable.exists_bisimilar_and_not_bisimilar`, `TwoVariable.exists_eqFree_bisimilar_not_full_bisimilar`, `TwoVariable.exists_eqSubstFree_bisimilar_not_eqFree_bisimilar`, `TwoVariable.exists_bisimConsistentIn_and_not_hasInterpolantIn`: non-vacuity and strict fragment separation witnesses.

**Literature-linked results**

- *theorem, close match* — Invariance of FO^2 formulas (and equality-free / substitution-free fragments) under two-variable bisimulations, soundness against Craig interpolants and explicit definitions, and failure of Craig interpolation in FO^2. (5 declarations; Andréka, Németi & van Benthem 1998)

**Sources**: [Grädel, Kolaitis & Vardi 1997](https://doi.org/10.2307/421196), *On the Decision Problem for Two-Variable First-Order Logic*; [Otto 2001](https://doi.org/10.2307/2695037), *Two variable first-order logic over ordered domains*; [Andréka, Németi & van Benthem 1998](https://doi.org/10.1023/a:1004275029985), *Modal Languages and Bounded Fragments of Predicate Logic*


### Two-Variable First-Order Logic: Syntax, Fragments, and Binary Models

`PaperLib.Logic.FirstOrder.TwoVariable.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/FirstOrder/TwoVariable/Defs.lean) · 157 public theorems · 33 definitions · 1,271 lines

This module develops the syntactic and semantic foundations of two-variable first-order logic ($\mathrm{FO}^2$) over binary relational signatures `P : Type u`, together with its equality-free fragment ($\mathrm{FO}^2_{\neq}$) and its equality- and substitution-free fragment ($\mathrm{FO}^2_{\text{ns}}$):

- **Variables, atoms, and formulas (`TwoVariable.TwoVar`, `TwoVariable.Atom`, `TwoVariable.Formula`)**: two variables `.x` and `.y` with involution `TwoVar.other`, equality and binary relational atoms, primitive formulas built from atoms, $\top$, $\neg$, $\land$, and $\exists v$, and derived connectives (`bot`, `or`, `imp`, `iff`, `all`, `conjList`, `disjList`).
- **Syntactic fragments (`TwoVariable.Fragment`, `Atom.InFragment`, `Formula.InFragment`)**: the full two-variable fragment `.full`, the equality-free fragment `.eqFree` forbidding `.eq u v`, and the equality- and substitution-free fragment `.eqSubstFree` permitting only `.rel p .y .x`, with decidability and fragment monotonicity.
- **Signatures and atom renaming (`Formula.sigSet`, `Formula.sig`, `Formula.mapAtoms`)**: finite predicate vocabularies and functorial atom maps.
- **Binary relational structures and semantics (`TwoVariable.BinStructure`, `Atom.Satisfies`, `Formula.Satisfies`)**: nonempty domain models with binary predicate interpretations, Tarskian satisfaction at pairs `(aY, aX)` assigning `.y ↦ aY` and `.x ↦ aX`, universe lifting (`BinStructure.ulift`), vocabulary coincidence (`Formula.satisfies_congr_of_sigSet`), and validity.
- **Interpolation, definability, and conservativity (`HasInterpolantIn`, `HasExplicitDefIn`, `IsConservativeExtensionIn`, `IsStrongConservativeExtensionIn`, `IsUniformInterpolantIn`)**: Craig interpolants, explicit definitions, conservative and strong conservative extensions, and uniform interpolants parameterized by fragment `L : Fragment`, with positive and negative witnesses.

**Main declarations**

- `TwoVariable.TwoVar`, `TwoVariable.Atom`, `TwoVariable.Formula`, `TwoVariable.Fragment`: syntax and syntactic fragments of $\mathrm{FO}^2$.
- `TwoVariable.Atom.InFragment`, `TwoVariable.Formula.InFragment`: fragment membership predicates.
- `TwoVariable.Formula.sigSet`, `TwoVariable.Formula.sig`, `TwoVariable.Formula.mapAtoms`: formula signatures and atom renaming.
- `TwoVariable.BinStructure`, `TwoVariable.evalVar`, `TwoVariable.Atom.Satisfies`, `TwoVariable.Formula.Satisfies`, `TwoVariable.BinStructure.ulift`: relational structures and satisfaction.
- `TwoVariable.Formula.Valid`, `TwoVariable.HasInterpolantIn`, `TwoVariable.HasExplicitDefIn`, `TwoVariable.IsConservativeExtensionIn`, `TwoVariable.IsStrongConservativeExtensionIn`, `TwoVariable.IsUniformInterpolantIn`: semantic validity and model-theoretic notions.

**Literature-linked results**

- *theorem, close match* — Strict expressive separation between FO^2, FO^2_{neq}, and FO^2_{ns}, and counterexamples to Craig interpolation and Beth definability. (3 declarations; Andréka, Németi & van Benthem 1998)

**Sources**: [Mortimer 1975](https://doi.org/10.1002/malq.19750210118), *On languages with two variables*; [Grädel, Kolaitis & Vardi 1997](https://doi.org/10.2307/421196), *On the Decision Problem for Two-Variable First-Order Logic*; [Andréka, Németi & van Benthem 1998](https://doi.org/10.1023/a:1004275029985), *Modal Languages and Bounded Fragments of Predicate Logic*


