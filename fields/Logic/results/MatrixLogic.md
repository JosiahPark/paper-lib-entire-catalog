# Matrix Logic

Area `PaperLib.Logic.MatrixLogic` of DeepMind's PaperLib: 26 modules, 1,345 public theorems, 617 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BelnapCalculus` | 14 | Bounded Lindenbaum Extension and Analytic Calculus for Dunn–Belnap FDE |
| `Calculi` | 61 | Hilbert-Style Rules, Set-Fmla and Set-Set Calculi, Derivations, and Analyticity |
| `ClassicImplicationCalculi` | 41 | Classic-Like Implication Expansions and Analytic Calculi over Six-Valued Perfect Paradefinite |
| `ClassicImplicationRefinements` | 27 | Total Refinement Calculi, Disjunction Lifting, and Minimality over Six-Valued Paradefinite Logic |
| `ClassicLikeImplication` | 20 | Implication, Classic-Like Implication, and Sharp Semantic Characterization |
| `Consequence` | 56 | Propositional Signatures, Consequence Relations, and Logical Matrices |
| `Disjunction` | 47 | Shoesmith–Smiley Disjunction Lifting and Theorem 5.37 |
| `FilterDuality` | 75 | Multi-Variable Subformula Closures, Smallest Set-Set Logics, and Matrix Filter Duality |
| `FunctionalCompleteness` | 53 | Functional Completeness, Słupecki's Criterion, Definitional Completeness, and Post Completeness |
| `Labelled3` | 103 | Three-Labelled Sequent Calculi and Baaz–Fermüller–Zach Completeness |
| `LabelledStreamlining` | 19 | Streamlining Transformations on Three-Labelled Sequent Calculi |
| `LeibnizCongruence` | 34 | Leibniz Congruence, Reduced Matrices, and Monadic PNMatrices |
| `Monadic` | 27 | Caleiro–Marcelino Axiomatization of Finite Monadic Matrices |
| `OrderPreserving` | 61 | Order-Preserving Consequence Relations over Bounded Distributive Lattices |
| `PNMatrix` | 76 | Partial Nondeterministic Matrices, Finitary Companions, and Expansions |
| `ParadefiniteCalculi` | 5 | Analytic Set-Set Calculus for Six-Valued Perfect Paradefinite Logic |
| `ParadefiniteLanguages` | 158 | Propositional Signatures, Structures, and Matrices for Paradefinite Logics |
| `ResiduatedBinaryHomomorphism` | 3 | Binary Connective Partial Homomorphism Lemmas for Residuated Paradefinite Calculi |
| `ResiduatedDiamondValuation` | 97 | Diamond Partition Rules and Partial Valuation for Residuated Paradefinite Calculi |
| `ResiduatedOrderCompleteness` | 10 | Order-Preserving and Prime-Filter Completeness for Residuated Paradefinite Calculi |
| `ResiduatedParadefiniteCalculi` | 140 | Analytic Set-Set Calculi for Residuated Perfect Paradefinite Logics |
| `ResiduatedParadefiniteEquivalential` | 30 | Non-Single-Matrix Characterization, Equivalentiality, and Non-Algebraizability |
| `ResiduatedParadefiniteLogic` | 55 | Residuated Six-Valued Paradefinite Logic and its Order-Preserving Companion |
| `ResiduatedTenMatrices` | 56 | Ten-Valued PNMatrices for Residuated Paradefinite Logics |
| `ResiduatedUpsetCalculus` | 47 | Analytic Set-Set Calculus for `⟨PP_6^⇒, ↑b⟩` |
| `TotalComponentMatrices` | 30 | Total Components, Matrix Equivalences, and Automorphism Non-Monadicity of PNMatrices |

### Bounded Lindenbaum Extension and Analytic Calculus for Dunn–Belnap FDE

`PaperLib.Logic.MatrixLogic.BelnapCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/MatrixLogic/BelnapCalculus.lean) · 14 public theorems · 23 definitions · 869 lines

Bounded Lindenbaum maximal partition lemma inside a subformula closure and the 18-rule $\{p, {\sim}p\}$-analytic $\textsc{Set-Set}$ Hilbert-style calculus `MatrixLogic.fdeCalc` for four-valued Dunn–Belnap First-Degree Entailment (`MatrixLogic.fdeMatrix`), together with soundness, completeness, analyticity, and sample derivations under standard Lean axioms.

**Main declarations**

- **Bounded Lindenbaum partition**: `MatrixLogic.BoundedPartition`, `MatrixLogic.exists_bounded_partition`.
- **Analytic FDE calculus**: `MatrixLogic.fdeRule1` through `MatrixLogic.fdeRule18`, `MatrixLogic.fdeCalc`, `MatrixLogic.fdeCalc_isFinitary`, `MatrixLogic.fdeCalc_sound`, `MatrixLogic.fdeCalc_complete_and_analytic`, `MatrixLogic.fdeCalc_deMorgan_and_left`, `MatrixLogic.fdeCalc_deMorgan_and_right`, `MatrixLogic.fdeCalc_or_bot_left`, `MatrixLogic.fdeCalc_or_bot_right`.

**Literature-linked results**

- *theorem, broader than source* — Bounded Lindenbaum maximal partition lemma inside a subformula closure for multiple-conclusion derivations. (1 declaration; Shoesmith & Smiley 1978)
- *theorem, close match* — Soundness, completeness, and {p, ~p}-analyticity of the Set-Set calculus fdeCalc for Dunn-Belnap FDE. (1 declaration; Anderson & Belnap 1963; Pynko 1995; Shoesmith & Smiley 1978)

**Sources**: [Anderson & Belnap 1963](https://doi.org/10.1007/bf01471125), *First degree entailments*; Shoesmith & Smiley 1978, *Multiple-Conclusion Logic*; [Pynko 1995](https://doi.org/10.1002/malq.19950410403), *Characterizing Belnap's Logic via De Morgan's Laws*; [Gomes, Greati, Marcelino et al. 2022](https://doi.org/10.4204/eptcs.357.5), *On Logics of Perfect Paradefinite Algebras*


### Hilbert-Style Rules, Set-Fmla and Set-Set Calculi, Derivations, and Analyticity

`PaperLib.Logic.MatrixLogic.Calculi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/MatrixLogic/Calculi.lean) · 61 public theorems · 34 definitions · 1,179 lines

This module formalizes single-conclusion ($\textsc{Set-Fmla}$) and multiple-conclusion ($\textsc{Set-Set}$) Hilbert-style inference rules and calculi over an arbitrary first-order algebraic signature `L` and variable carrier `P`, together with:

1. **$\textsc{Set-Fmla}$ rules, calculi, inductive derivations, and linear sequence proofs**: `SetFmlaRule`, `SetFmlaCalculus`, `SetFmlaDeriv`, `SetFmlaProvable`, `SetFmlaStep`, `SetFmlaSeqValid`, finitariness equivalence with sequence derivations, matrix soundness, and the proof that every finitary $\textsc{Set-Fmla}$ calculus induces a Tarskian $\textsc{Set-Fmla}$ logic (`IsSetFmlaLogic`).
2. **$\textsc{Set-Set}$ rules, calculi, branching derivations with `★` discontinuation, and Cut**: `SetSetRule`, `SetSetCalculus`, `SetSetDerivIn` (branching derivation trees bounded in a formula set `S`, where rules with empty succedent act as discontinuation leaves `★`), syntactic single-formula Cut (`SetSetDerivIn.cut`), matrix soundness, $\Theta$-analyticity (`SetSetCalculus.IsThetaAnalytic`), and Zorn's-lemma proof that every finitary $\textsc{Set-Set}$ calculus induces a finitary $\textsc{Set-Set}$ logic (`IsSetSetLogic`).
3. **Embedding of $\textsc{Set-Fmla}$ calculi into $\textsc{Set-Set}$ calculi**: `SetFmlaRule.toSetSetRule`, `SetFmlaCalculus.toSetSetCalculus`, and the exact companion equivalence `SetFmlaProvable H Γ φ ↔ setSetCompanion (SetSetProvable H.toSetSetCalculus) Γ φ`.

**Main declarations**

- `MatrixLogic.SetFmlaRule`, `MatrixLogic.SetFmlaCalculus`, `MatrixLogic.SetFmlaDeriv`, `MatrixLogic.SetFmlaProvable`, `MatrixLogic.SetFmlaStep`, `MatrixLogic.SetFmlaSeqValid`, `MatrixLogic.setFmlaSeqValid_to_provable`, `MatrixLogic.setFmlaProvable_iff_exists_seq`, `MatrixLogic.SetFmlaCalculus.isSetFmlaLogic`.
- `MatrixLogic.SetSetRule`, `MatrixLogic.SetSetCalculus`, `MatrixLogic.SetSetDerivIn`, `MatrixLogic.SetSetDerivIn.cut`, `MatrixLogic.SetSetProvableIn`, `MatrixLogic.SetSetProvable`, `MatrixLogic.SetSetCalculus.IsThetaAnalytic`, `MatrixLogic.SetSetCalculus.SoundForMatrix`, `MatrixLogic.SetSetCalculus.isSetSetLogic`.
- `MatrixLogic.SetFmlaRule.toSetSetRule`, `MatrixLogic.SetFmlaCalculus.toSetSetCalculus`, `MatrixLogic.setFmlaProvable_iff_setSetProvable`.

**Literature-linked results**

- *theorem, exact match* — Equivalence between single-conclusion provability and provability in the embedded multiple-conclusion calculus. (1 declaration; Shoesmith & Smiley 1978)

**Sources**: Shoesmith & Smiley 1978, *Multiple-Conclusion Logic*; [Wójcicki 1988](https://doi.org/10.1007/978-94-015-6942-2), *Theory of Logical Calculi*; [Caleiro & Marcelino 2023](https://doi.org/10.1017/jsl.2023.22), *Modular Many-Valued Semantics for Combined Logics*


### Classic-Like Implication Expansions and Analytic Calculi over Six-Valued Perfect Paradefinite

`PaperLib.Logic.MatrixLogic.ClassicImplicationCalculi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/MatrixLogic/ClassicImplicationCalculi.lean) · 41 public theorems · 14 definitions · 771 lines

Logic

**Public declarations** (extracted from source; the module docstring lists none)

`ppImpImpSym`, `ppImpImpSym_def`, `ppImpImpTerm`, `ppImpImpTerm_def`, `ppImpImpTerm_applyBin`, `ppImpOrTerm`, `ppImpOrTerm_def`, `ppImpOrTerm_applyBin`, `ppImpMultiStruct`, `ppImpMultiStruct_def`, `ppImpMultiStruct_multiFunMap_imp`, `ppImpMultiStruct_extends_ppLang`, `ppImpMultiStruct_isTotal_iff`, `ppSixImpPNMatrix`, `ppSixImpPNMatrix_def`, `ppSixImpPNMatrix_designated`, `exists_isValuation_var_imp_bot`, `no_total_classicLike_selfExt_ppSix`, `no_total_isClassicLike_selfExt_ppSix`, `exists_partial_ppSix_classicLike_selfExt`, `fullClassicImpOp`, `fullClassicImpOp_def`, `mem_fullClassicImpOp_iff`, `ppSixFullImpMultiStruct`, `ppSixFullImpMultiStruct_def`, `ppSixFullImpMatrix`, `ppSixFullImpMatrix_def`, `ppSixFullImp_isTotal`, `ppSixFullImp_satisfiesClassicImpCond`, `ppSixFullImp_satisfiesWeakClassicImpCond`, `ppSixFullImp_isClassicLike`, `ppSixFullImp_not_selfExtensional`, `clImpRule1`, `clImpRule1_def`, `clImpRule2`, `clImpRule2_def`, `clImpRule3`, `clImpRule3_def`, `fullClassicImpCalc`, `fullClassicImpCalc_def` …

**Sources**: [Gomes, Greati, Marcelino et al. 2022](https://doi.org/10.4204/eptcs.357.5), *On Logics of Perfect Paradefinite Algebras*; [Avron & Zohar 2018](https://doi.org/10.1017/s1755020318000321), *Rexpansions of Nondeterministic Matrices and Their Applications in Nonclassical Logics*; Shoesmith & Smiley 1978, *Multiple-Conclusion Logic*


### Total Refinement Calculi, Disjunction Lifting, and Minimality over Six-Valued Paradefinite Logic

`PaperLib.Logic.MatrixLogic.ClassicImplicationRefinements` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/MatrixLogic/ClassicImplicationRefinements.lean) · 27 public theorems · 8 definitions · 1,175 lines

This module develops completeness, analyticity, disjunction lifting, and minimality results for refinements of the full classic-like implication PNmatrix `MatrixLogic.ppSixFullImpMatrix` ($\mathfrak{M}^{\Rightarrow_{\mathsf{A1}}}$):

1. **Six-valued discriminators and refinement rules**: `ppSixDiscPos`, `ppSixDiscNeg`, `ppSixDisc_subset`, `refinementRule`, `refinementRule_isFinitary`, `refinementRule_sound_of_not_mem`.
2. **Total refinement completeness and analyticity**: `refinementCalc`, `refinementCalc_isFinitary`, `refinementCalc_finite_schemas`, `refinementCalc_sound_of_subset`, `refinementCalc_complete_and_analytic`, and `fullClassicImpCalc_complete_and_analytic`.
3. **Disjunction lifting and minimality**: Shoesmith–Smiley $\textsc{Set-Fmla}$ disjunction lifting `fullClassicImpCalc_disjLift_eq` and minimality `ppSixFullImp_le_of_isExpansion_isClassicLike`.

**Public declarations** (extracted from source; the module docstring lists none)

`ppSixDiscPos`, `ppSixDiscPos_def`, `ppSixDiscPos_ef`, `ppSixDiscPos_f`, `ppSixDiscPos_n`, `ppSixDiscPos_b`, `ppSixDiscPos_t`, `ppSixDiscPos_et`, `ppSixDiscNeg`, `ppSixDiscNeg_def`, `ppSixDiscNeg_ef`, `ppSixDiscNeg_f`, `ppSixDiscNeg_n`, `ppSixDiscNeg_b`, `ppSixDiscNeg_t`, `ppSixDiscNeg_et`, `ppSixDisc_subset`, `refinementRule`, `refinementRule_def`, `refinementRule_isFinitary`, `refinementCalc`, `refinementCalc_def`, `refinementCalc_schemas`, `refinementCalc_isFinitary`, `refinementCalc_finite_schemas`, `refinementRule_sound_of_not_mem`, `refinementCalc_sound_of_subset`, `refinementCalc_complete_and_analytic`, `fullClassicImpCalc_complete_and_analytic`, `fullClassicImpCalc_disjLift_eq`, `ppSixFullImp_le_of_isExpansion_isClassicLike`

**Literature-linked results**

- *theorem, broader than source* — Shoesmith-Smiley Set-Fmla disjunction lifting of fullClassicImpCalc characterizing the companion consequence relation. (1 declaration; Shoesmith & Smiley 1978)

**Sources**: [Gomes, Greati, Marcelino et al. 2022](https://doi.org/10.4204/eptcs.357.5), *On Logics of Perfect Paradefinite Algebras*; [Avron & Zohar 2018](https://doi.org/10.1017/s1755020318000321), *Rexpansions of Nondeterministic Matrices and Their Applications in Nonclassical Logics*; Shoesmith & Smiley 1978, *Multiple-Conclusion Logic*


### Implication, Classic-Like Implication, and Sharp Semantic Characterization

`PaperLib.Logic.MatrixLogic.ClassicLikeImplication` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/MatrixLogic/ClassicLikeImplication.lean) · 20 public theorems · 8 definitions · 451 lines

General theory of $\textsc{Set-Set}$ implication and classic-like implication on partial nondeterministic matrices (PNmatrices) over arbitrary algebraic signatures `L : FirstOrder.Language`, including condition `(A1)`, the sharp characterization `(A1)*` on total PNmatrices, and 2-element sharpness counterexamples on `Bool`. All results are proved under standard Lean axioms.

**Main declarations**

- `MatrixLogic.IsSetSetImplication`, `MatrixLogic.IsSetSetImplication.hasDedProp`, `MatrixLogic.IsClassicLikeImplication`, `MatrixLogic.IsClassicLikeImplication.hasDedProp`, `MatrixLogic.IsClassicLikeImplication.isSetSetImplication_of_disj`: $\textsc{Set-Set}$ implication and classic-like implication, their deduction property, and the reduction from classic-like implication to $\textsc{Set-Set}$ implication in the presence of a disjunction.
- `MatrixLogic.PNMatrix.SatisfiesWeakClassicImpCond`, `MatrixLogic.PNMatrix.SatisfiesClassicImpCond`, `MatrixLogic.PNMatrix.SatisfiesClassicImpCond.satisfiesWeakClassicImpCond_of_isTotal`, `MatrixLogic.PNMatrix.isClassicLikeImplication_of_satisfiesClassicImpCond`, `MatrixLogic.PNMatrix.isClassicLikeImplication_iff_satisfiesClassicImpCond`: weak and sharp classic-like implication conditions and the sharp semantic characterization on total PNmatrices.
- `MatrixLogic.ImpOnlyOp`, `MatrixLogic.impOnlyLang`, `MatrixLogic.impOnlySym`, `MatrixLogic.impOnlyTerm`, `MatrixLogic.exists_total_weakClassicImpCond_not_classicLike`, `MatrixLogic.exists_partial_classicLike_not_classicImpCond`: 2-element sharpness counterexamples on `Bool`.

**Sources**: [Avron & Zohar 2018](https://doi.org/10.1017/s1755020318000321), *Rexpansions of Nondeterministic Matrices and Their Applications in Nonclassical Logics*; [Caleiro & Marcelino 2023](https://doi.org/10.1017/jsl.2023.22), *Modular Many-Valued Semantics for Combined Logics*; Shoesmith & Smiley 1978, *Multiple-Conclusion Logic*


### Propositional Signatures, Consequence Relations, and Logical Matrices

`PaperLib.Logic.MatrixLogic.Consequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/MatrixLogic/Consequence.lean) · 56 public theorems · 17 definitions · 772 lines

General infrastructure for propositional consequence relations (in both $\textsc{Set-Set}$ and $\textsc{Set-Fmla}$ formalisms) and logical matrices over arbitrary algebraic signatures `L : FirstOrder.Language`, built directly on Mathlib's `FirstOrder.Language.Term`, `FirstOrder.Language.Structure`, and `FirstOrder.Language.Term.IsSubterm`.

**Main declarations**

- `FirstOrder.Language.Term.realize_congr_vars`, `FirstOrder.Language.Term.vars_subst`: valuation coincidence on variable support and substitution variable support.
- `FirstOrder.Language.Term.subtermSet`, `FirstOrder.Language.Term.setSubtermClosure`, `FirstOrder.Language.Term.sepSubtermClosure`: finite subformula sets of terms and sets, and $\Theta$-subformula closures for unary separator sets $\Theta \subseteq L.\mathrm{Term}\,\mathrm{Unit}$.
- `FirstOrder.Language.Term.applyUnary`, `FirstOrder.Language.Term.applyBin`: instantiation of unary and binary derived connective schemas with homomorphic substitution and realization laws.
- `MatrixLogic.SetSetRelation`, `MatrixLogic.SetFmlaRelation`, `MatrixLogic.setSetCompanion`, `MatrixLogic.IsSetSetLogic`, `MatrixLogic.IsSetFmlaLogic`, `MatrixLogic.IsExplosive`, `MatrixLogic.HasDisjProp`, `MatrixLogic.HasDedProp`: finitary $\textsc{Set-Set}$ and Tarskian $\textsc{Set-Fmla}$ consequence relations, companions, explosiveness, and Shoesmith–Smiley connective properties.
- `MatrixLogic.LogicalMatrix`, `MatrixLogic.LogicalMatrix.setSetRel`, `MatrixLogic.LogicalMatrix.setFmlaRel`, `MatrixLogic.LogicalMatrix.isSetSetLogic_setSetRel`, `MatrixLogic.LogicalMatrix.isSetFmlaLogic_setFmlaRel`: logical matrices, semantic consequence relations, valuation homomorphism correspondence, and Tychonoff compactness for finite matrices.

**Sources**: [Wójcicki 1988](https://doi.org/10.1007/978-94-015-6942-2), *Theory of Logical Calculi*; Shoesmith & Smiley 1978, *Multiple-Conclusion Logic*; Font 2016, *Abstract Algebraic Logic: An Introductory Textbook*


### Shoesmith–Smiley Disjunction Lifting and Theorem 5.37

`PaperLib.Logic.MatrixLogic.Disjunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/MatrixLogic/Disjunction.lean) · 47 public theorems · 19 definitions · 1,356 lines

This module formalizes the Shoesmith–Smiley conversion of a finitary $\textsc{Set-Set}$ Hilbert calculus $\mathsf{R}$ into a single-conclusion ($\textsc{Set-Fmla}$) Hilbert calculus $\mathsf{R}^C$ whenever the companion logic $\vdash_{\mathsf{R}}$ satisfies the disjunction property `(disj)` for a binary formula schema $C(\PropA, \PropB)$ (Shoesmith–Smiley 1978, Theorem 5.37):

1. **Multi-disjunction operators**: `FirstOrder.Language.Term.disjList1` and `FirstOrder.Language.Term.disjFin`, together with substitution distributivity and variable support bounds.
2. **Disjunction structural schemas and derived lifting rules**: `disjStructuralSchemas C p₁ p₂ p₃` and syntactic proofs from `{idem, wkn, comm, assoc}` of right-append congruence laws `disj_revAssoc`, `disj_wknOrRight`, `disj_idemOrRight`, `disj_absorbCommRight`, `disj_commOrRight`, and `disj_assocOrRight`, yielding interderivability of `disjList1` across arbitrary reorderings and syntactic proof-by-cases (`disj_of_disjList1_all`, `disj_of_disjFin_all`).
3. **Shoesmith–Smiley Theorem 5.37**: `SetSetRule.disjLift`, `SetSetCalculus.disjLift`, preservation of finitariness and finite schemas, syntactic `(disj)` for `R.disjLift` (`SetSetCalculus.hasDisjProp_disjLift`), and the full axiomatization theorem `setFmlaProvable_disjLift_eq_companion` plus rule-derivation calculus equivalence helpers.

**Main declarations**

- `FirstOrder.Language.Term.disjList1`, `FirstOrder.Language.Term.disjFin`, `FirstOrder.Language.Term.subst_eqOn`.
- `MatrixLogic.disjStructuralSchemas`, `MatrixLogic.disj_idem`, `MatrixLogic.disj_wkn`, `MatrixLogic.disj_comm`, `MatrixLogic.disj_assoc`, `MatrixLogic.disj_revAssoc`, `MatrixLogic.disj_wknOrRight`, `MatrixLogic.disj_idemOrRight`, `MatrixLogic.disj_commOrRight`, `MatrixLogic.disj_assocOrRight`, `MatrixLogic.disj_disjList1_equiv`.
- `MatrixLogic.SetSetRule.disjLift`, `MatrixLogic.SetSetCalculus.disjLift`, `MatrixLogic.SetSetCalculus.disjLift_isFinitary`, `MatrixLogic.SetSetCalculus.disjLift_finite_schemas`, `MatrixLogic.SetSetCalculus.hasDisjProp_disjLift`, `MatrixLogic.setFmlaProvable_disjLift_subset_of_hasDisjProp`, `MatrixLogic.setSetCompanion_subset_setFmlaProvable_disjLift`, `MatrixLogic.setFmlaProvable_disjLift_eq_companion`, `MatrixLogic.setFmlaProvable_mono_of_derivable`, `MatrixLogic.setFmlaProvable_eq_of_mutual_derivable`.

**Literature-linked results**

- *theorem, exact match* — Shoesmith-Smiley Theorem 5.37: adequacy of the disjunction-lifted Set-Fmla calculus for the companion logic under the disjunction property. (1 declaration; Shoesmith & Smiley 1978; Cintula & Noguera 2013)

**Sources**: Shoesmith & Smiley 1978, *Multiple-Conclusion Logic*; [Cintula & Noguera 2013](https://doi.org/10.1007/s11225-013-9496-1), *The Proof by Cases Property and its Variants in Structural Consequence Relations*


### Multi-Variable Subformula Closures, Smallest Set-Set Logics, and Matrix Filter Duality

`PaperLib.Logic.MatrixLogic.FilterDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/MatrixLogic/FilterDuality.lean) · 75 public theorems · 11 definitions · 961 lines

This module develops reusable proof-theoretic infrastructure for multiple-conclusion ($\textsc{Set-Set}$) Hilbert calculi and logical matrices over arbitrary first-order algebraic signatures `L` and variable carriers `P` (Shoesmith and Smiley, 1978; Caleiro and Marcelino, 2019):

1. **Multi-variable $\Theta$-subformula closures**: `FirstOrder.Language.Term.genSepSubtermClosure` and `FirstOrder.Language.Term.binSepSubtermClosure`, generalizing unary $\Theta$-subformula closures to arbitrary multi-variable separator sets $\Theta \subseteq L.\mathrm{Term}\,P$ and binary connective schemas $C : L.\mathrm{Term}\,(\mathrm{Fin}\,2)$, with finiteness, monotonicity, subterm-preservation under substitutions, and exact bridge theorems to unary and binary schemas.
2. **Bounded multi-formula Cut, calculus modifications, and smallest-logic characterization**: tree-grafting multi-formula and finite-set Cut (`SetSetProvableIn.cut_set`, `SetSetProvableIn.cut_finset`), calculus modification operations (`SetSetCalculus.erase`, `SetSetCalculus.replace`, `SetSetCalculus.replacePair`), mutual rule-derivability equivalence (`setSetProvable_mono_of_derivable`, `setSetProvable_eq_of_mutual_derivable`), and the Shoesmith–Smiley characterization of `SetSetProvable R` as the smallest $\textsc{Set-Set}$ logic containing `R` (`SetSetProvable.le_of_isSetSetLogic`, `SetSetCalculus.smallest_isSetSetLogic`).
3. **Matrix filter complementation and upside-down rule duality**: `LogicalMatrix.compl`, `SetSetRule.flip`, and `SetSetCalculus.flip`, proving via bounded Zorn extension that rule inversion reverses bounded and unbounded derivability (`SetSetProvableIn.flip_iff`, `SetSetProvable.flip_iff`), swaps soundness and adequacy with matrix filter complementation, and preserves both unary `IsThetaAnalytic` and multi-variable `IsGenThetaAnalytic`.

**Main declarations**

- `FirstOrder.Language.Term.IsSubterm.subst`, `FirstOrder.Language.Term.genSepSubtermClosure`, `FirstOrder.Language.Term.finite_genSepSubtermClosure`, `FirstOrder.Language.Term.binSepSubtermClosure`, `FirstOrder.Language.Term.binSepSubtermClosure_eq_genSepSubtermClosure`, `FirstOrder.Language.Term.sepSubtermClosure_eq_genSepSubtermClosure`.
- `MatrixLogic.SetSetProvableIn.cut_set`, `MatrixLogic.SetSetProvableIn.cut_finset`, `MatrixLogic.SetSetCalculus.CompleteForMatrix`, `MatrixLogic.SetSetCalculus.AdequateForMatrix`, `MatrixLogic.SetSetCalculus.IsGenThetaAnalytic`, `MatrixLogic.SetSetCalculus.erase`, `MatrixLogic.SetSetCalculus.replace`, `MatrixLogic.SetSetCalculus.replacePair`, `MatrixLogic.setSetProvable_mono_of_derivable`, `MatrixLogic.setSetProvable_eq_of_mutual_derivable`, `MatrixLogic.SetSetProvable.le_of_isSetSetLogic`, `MatrixLogic.SetSetCalculus.smallest_isSetSetLogic`.
- `MatrixLogic.LogicalMatrix.compl`, `MatrixLogic.LogicalMatrix.compl_setSetRel_iff`, `MatrixLogic.SetSetRule.flip`, `MatrixLogic.SetSetCalculus.flip`, `MatrixLogic.SetSetCalculus.flip_isFinitary_iff`, `MatrixLogic.SetSetCalculus.flip_soundForMatrix_compl`, `MatrixLogic.SetSetProvableIn.flip_iff`, `MatrixLogic.SetSetProvable.flip_iff`, `MatrixLogic.SetSetCalculus.flip_isThetaAnalytic_iff`, `MatrixLogic.SetSetCalculus.flip_isGenThetaAnalytic_iff`.

**Literature-linked results**

- *theorem, exact match* — Characterization of Set-Set calculus provability as the smallest structural multiple-conclusion consequence relation closed under its rules. (1 declaration; Shoesmith & Smiley 1978)
- *theorem, exact match* — Filter duality: flipping premises and conclusions of an adequate Set-Set calculus yields an adequate calculus for the complemented matrix. (1 declaration; Shoesmith & Smiley 1978; Caleiro & Marcelino 2023)

**Sources**: Shoesmith & Smiley 1978, *Multiple-Conclusion Logic*; [Caleiro & Marcelino 2023](https://doi.org/10.1017/jsl.2023.22), *Modular Many-Valued Semantics for Combined Logics*


### Functional Completeness, Słupecki's Criterion, Definitional Completeness, and Post Completeness

`PaperLib.Logic.MatrixLogic.FunctionalCompleteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/MatrixLogic/FunctionalCompleteness.lean) · 53 public theorems · 15 definitions · 1,469 lines

This module formalizes term definability, functional completeness, Słupecki's criterion for algebras of cardinality at least `3`, the bounded `0-1` algebra functional completeness criterion, definitional completeness, structural axiom extensions, Post completeness, Tokarz's theorem, isomorphism invariance for logical matrices, and concrete positive and sharpness witnesses:

1. **Definability and functional completeness**: `IsDefinable`, `IsUnaryDefinable`, `IsBinaryDefinable`, equivalence with unary/binary `Fin`-indexed operations, clone closure under projections, function symbols, and term substitution, `IsFunctionallyComplete`, and `LogicalMatrix.IsFunctionallyComplete`.
2. **Unary reducibility and Słupecki's criterion**: `IsUnaryReducible`, `IsEssentiallyBinary`, the `2 × 2` three-value extraction lemma, Boolean subalgebra simulation, inductive range-expansion, `slupecki_isFunctionallyComplete_iff`, and `LogicalMatrix.isFunctionallyComplete_iff_slupecki`.
3. **Bounded `0-1` functional completeness**: `isFunctionallyComplete_iff_delta_const` via explicit disjunctive normal form over `andOp` and `orOp`.
4. **Definitional completeness, structural extensions, Post completeness, and Tokarz's theorem**: `IsDefinitionallyComplete`, `extendAxiom`, `isSetFmlaLogic_extendAxiom`, `extendAxiom_minimal`, `IsPostComplete`, `isPostComplete_iff_forall_ctx`, and `IsDefinitionallyComplete.isPostComplete`.
5. **Matrix isomorphism invariance**: `LogicalMatrix.setFmlaRel_eq_of_equiv`, `LogicalMatrix.setSetRel_eq_of_equiv`, and `isFunctionallyComplete_iff_of_equiv`.
6. **Witnesses and sharpness**: `boolXor_isEssentiallyBinary_and_not_isFunctionallyComplete` (showing sharpness of `3 ≤ Fintype.card A` in Słupecki's criterion), `emptyLang_not_isPostComplete`, `threeValNonPost_not_isPostComplete`, and `boolCompleteMatrix_isPostComplete` (under standard Lean axioms).

**Main declarations**

- `MatrixLogic.IsDefinable`, `MatrixLogic.IsUnaryDefinable`, `MatrixLogic.IsBinaryDefinable`, `MatrixLogic.IsFunctionallyComplete`, `MatrixLogic.LogicalMatrix.IsFunctionallyComplete`.
- `MatrixLogic.IsUnaryReducible`, `MatrixLogic.IsEssentiallyBinary`, `MatrixLogic.slupecki_isFunctionallyComplete_iff`, `MatrixLogic.LogicalMatrix.isFunctionallyComplete_iff_slupecki`.
- `MatrixLogic.isFunctionallyComplete_iff_delta_const`.
- `MatrixLogic.IsDefinitionallyComplete`, `MatrixLogic.extendAxiom`, `MatrixLogic.isSetFmlaLogic_extendAxiom`, `MatrixLogic.extendAxiom_minimal`, `MatrixLogic.IsPostComplete`, `MatrixLogic.isPostComplete_iff_forall_ctx`, `MatrixLogic.IsDefinitionallyComplete.isPostComplete`.
- `MatrixLogic.LogicalMatrix.setFmlaRel_eq_of_equiv`, `MatrixLogic.LogicalMatrix.setSetRel_eq_of_equiv`, `MatrixLogic.isFunctionallyComplete_iff_of_equiv`.
- `MatrixLogic.boolXor_isEssentiallyBinary_and_not_isFunctionallyComplete`, `MatrixLogic.emptyLang_not_isPostComplete`, `MatrixLogic.threeValNonPost_not_isPostComplete`, `MatrixLogic.boolCompleteMatrix_isFunctionallyComplete`, `MatrixLogic.boolCompleteMatrix_isPostComplete`.

**Literature-linked results**

- *theorem, exact match* — Slupecki's criterion: an algebra of cardinality >= 3 is functionally complete iff every unary operation and some essentially binary surjective operation are definable. (1 declaration; Słupecki 1972)
- *theorem, exact match* — Tokarz's theorem: every definitionally complete structural propositional logic is Post complete. (1 declaration; Tokarz 1973)

**Sources**: [Post 1921](https://doi.org/10.2307/2370324), *Introduction to a General Theory of Elementary Propositions*; [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [Wójcicki 1988](https://doi.org/10.1007/978-94-015-6942-2), *Theory of Logical Calculi*; [Słupecki 1972](https://doi.org/10.1007/bf02120845), *A criterion of fullness of many-valued systems of propositional logic*; [Tokarz 1973](https://doi.org/10.1007/bf02123818), *Connections between some notions of completeness of structural propositional calculi*


### Three-Labelled Sequent Calculi and Baaz–Fermüller–Zach Completeness

`PaperLib.Logic.MatrixLogic.Labelled3` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/MatrixLogic/Labelled3.lean) · 103 public theorems · 28 definitions · 1,067 lines

Three-labelled sequent calculi over arbitrary signatures `L : FirstOrder.Language` and variable sets `P` (Baaz, Fermüller, and Zach, 1998; Avron, Ben-Naim, and Zamansky, 2013):

1. **Unary separator subformula stability**: `FirstOrder.Language.Term.isSubterm_applyUnary` and `FirstOrder.Language.Term.setSubtermClosure_sepSubtermClosure_eq`.
2. **Three-sequents, semantics, rules, and derivations**: `ThreeSequent`, `ThreeSequent.Satisfies`, `ThreeSequent.Valid`, `ThreeRuleSchema`, `ThreeRuleSchema.Valid`, `ThreeDeriv`, `ThreeProvable`, `ThreeProvableUnbounded`, substitution functoriality, soundness, and `threeCutThree`.
3. **Consequence encoding and trivial matrices**: `encodeSequent3`, `threeLabelledConseq`, `encodeSequent3_satisfies_iff`, `encodeSequent3_cut`, `threeLabelledConseq_empty_empty`, and `threeLabelledConseq_empty_univ`.
4. **Baaz–Fermüller–Zach calculus**: `baazLogicalRule`, `baazLogicalRule_valid_iff`, `baazCalculus`, `baazCalculus_cutFree_analytic_complete`, `baazCalculus_cut_admissible`, and `baazCalculus_axiomatizes`.

**Main declarations**

- `FirstOrder.Language.Term.isSubterm_applyUnary`, `FirstOrder.Language.Term.setSubtermClosure_sepSubtermClosure_eq`.
- `MatrixLogic.valZero`, `MatrixLogic.valHalf`, `MatrixLogic.valOne`, `MatrixLogic.ThreeSequent`, `MatrixLogic.ThreeRuleSchema`, `MatrixLogic.ThreeDeriv`, `MatrixLogic.ThreeProvable`, `MatrixLogic.ThreeProvableUnbounded`, `MatrixLogic.threeCutThree`.
- `MatrixLogic.encodeSequent3`, `MatrixLogic.threeLabelledConseq`, `MatrixLogic.threeLabelledConseq_empty_empty`, `MatrixLogic.threeLabelledConseq_empty_univ`.
- `MatrixLogic.baazLogicalRule`, `MatrixLogic.baazLogicalRule_valid_iff`, `MatrixLogic.baazCalculus`, `MatrixLogic.baazCalculus_cutFree_analytic_complete`, `MatrixLogic.baazCalculus_cut_admissible`, `MatrixLogic.baazCalculus_axiomatizes`.

**Literature-linked results**

- *theorem, narrower than source* — Cut-free analytic completeness of the three-labelled Baaz-Fermuller-Salzer-Zach calculus for three-valued validity. (1 declaration; Baaz, Fermüller, Salzer & Zach 1998)
- *theorem, narrower than source* — Admissibility of the three-valued cut rule in baazCalculus. (1 declaration; Baaz, Fermüller, Salzer & Zach 1998)

**Sources**: [Baaz, Fermüller, Salzer & Zach 1998](https://doi.org/10.1023/a:1005022012721), *Labeled Calculi and Finite-Valued Logics*; [Avron & Zohar 2018](https://doi.org/10.1017/s1755020318000321), *Rexpansions of Nondeterministic Matrices and Their Applications in Nonclassical Logics*


### Streamlining Transformations on Three-Labelled Sequent Calculi

`PaperLib.Logic.MatrixLogic.LabelledStreamlining` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/MatrixLogic/LabelledStreamlining.lean) · 19 public theorems · 7 definitions · 405 lines

Streamlining transformations `(P1)`–`(P3)` on 3-labelled sequent calculi over arbitrary signatures `L : FirstOrder.Language` and variable sets `P` (Baaz, Fermüller, and Zach, 1998; Avron, Ben-Naim, and Zamansky, 2013):

1. **Schematic rule derivability and premise merging**: `ThreeRuleSchema.Derivable`, `threeProvableUnbounded_mono_of_derivable`, `ThreeRuleSchema.mergePremises`, `ThreeRuleSchema.mergePremises_valid_iff`, and `ThreeRuleSchema.mergePremises_mutual_cutFree`.
2. **Streamlining steps `(P1)`–`(P3)` and preservation theorems**: `ThreeStreamlineP1`, `ThreeStreamlineP2`, `ThreeStreamlineP3`, `ThreeStreamlines`, `ThreeStreamlines.mutual_derivable_of_complete`, `ThreeStreamlines.axiomatizes_of_axiomatizes`, and `ThreeStreamlines.cut_admissible`.

**Main declarations**

- `MatrixLogic.ThreeRuleSchema.Derivable`, `MatrixLogic.threeProvableUnbounded_mono_of_derivable`, `MatrixLogic.ThreeRuleSchema.mergePremises`, `MatrixLogic.ThreeRuleSchema.mergePremises_valid_iff`, `MatrixLogic.ThreeRuleSchema.mergePremises_mutual_cutFree`.
- `MatrixLogic.ThreeStreamlineP1`, `MatrixLogic.ThreeStreamlineP2`, `MatrixLogic.ThreeStreamlineP3`, `MatrixLogic.ThreeStreamlines`, `MatrixLogic.ThreeStreamlines.mutual_derivable_of_complete`, `MatrixLogic.ThreeStreamlines.axiomatizes_of_axiomatizes`, `MatrixLogic.ThreeStreamlines.cut_admissible`.

**Literature-linked results**

- *theorem, close match* — Preservation of sound-and-complete axiomatization under streamlining transformations on three-labelled calculi. (1 declaration; Baaz, Fermüller, Salzer & Zach 1998)
- *theorem, close match* — Preservation of cut admissibility under streamlining transformations on three-labelled calculi. (1 declaration; Baaz, Fermüller, Salzer & Zach 1998)

**Sources**: [Baaz, Fermüller, Salzer & Zach 1998](https://doi.org/10.1023/a:1005022012721), *Labeled Calculi and Finite-Valued Logics*; [Avron & Zohar 2018](https://doi.org/10.1017/s1755020318000321), *Rexpansions of Nondeterministic Matrices and Their Applications in Nonclassical Logics*


### Leibniz Congruence, Reduced Matrices, and Monadic PNMatrices

`PaperLib.Logic.MatrixLogic.LeibnizCongruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/MatrixLogic/LeibnizCongruence.lean) · 34 public theorems · 9 definitions · 435 lines

General theory of Leibniz congruences and reduced logical matrices over arbitrary algebraic signatures `L : FirstOrder.Language`, together with unary separators, monadic PNmatrices, and discriminators. All results are proved under standard Lean axioms.

**Main declarations**

- `MatrixLogic.LogicalMatrix.IsCompatibleCongruence`, `MatrixLogic.LogicalMatrix.leibnizCongruence`, `MatrixLogic.LogicalMatrix.leibnizCongruence_isCompatible`, `MatrixLogic.LogicalMatrix.le_leibnizCongruence_iff`, `MatrixLogic.LogicalMatrix.reducedMatrix`, `MatrixLogic.LogicalMatrix.IsReduced`, `MatrixLogic.LogicalMatrix.setSetRel_reducedMatrix_eq`, `MatrixLogic.LogicalMatrix.setFmlaRel_reducedMatrix_eq`, `MatrixLogic.LogicalMatrix.isReduced_reducedMatrix`: Leibniz congruences and reduced logical matrices.
- `MatrixLogic.PNMatrix.evalUnary`, `MatrixLogic.PNMatrix.IsSeparator`, `MatrixLogic.PNMatrix.Separates`, `MatrixLogic.PNMatrix.IsMonadic`, `MatrixLogic.PNMatrix.Discriminator`, `MatrixLogic.PNMatrix.nonempty_discriminator_iff_isMonadic`, `MatrixLogic.PNMatrix.exists_finite_discriminator_of_isMonadic`, `MatrixLogic.PNMatrix.Discriminator.var_eq_of_agree`: unary separators, monadic PNmatrices, and discriminators.

**Literature-linked results**

- *theorem, exact match* — Invariance of the single-conclusion matrix consequence relation under reduction by the Leibniz congruence. (1 declaration; Blok & Pigozzi 1989; Font 2016)
- *theorem, exact match* — Equivalence between monadicity of a PNmatrix and the existence of a discriminator family. (1 declaration; Caleiro & Marcelino 2023)

**Sources**: [Blok & Pigozzi 1989](https://doi.org/10.1090/memo/0396), *Algebraizable Logics*; [Font, Jansana & Pigozzi 2003](https://doi.org/10.1023/a:1024621922509), *A Survey of Abstract Algebraic Logic*; Font 2016, *Abstract Algebraic Logic: An Introductory Textbook*; [Herrmann 1997](https://doi.org/10.1023/a:1004979825733), *Characterizing Equivalential and Algebraizable Logics by the Leibniz Operator*; [Caleiro & Marcelino 2023](https://doi.org/10.1017/jsl.2023.22), *Modular Many-Valued Semantics for Combined Logics*


### Caleiro–Marcelino Axiomatization of Finite Monadic Matrices

`PaperLib.Logic.MatrixLogic.Monadic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/MatrixLogic/Monadic.lean) · 27 public theorems · 15 definitions · 813 lines

This module formalizes the Caleiro–Marcelino algorithmic axiomatization of finite monadic logical matrices by finite $\Theta$-analytic $\textsc{Set-Set}$ Hilbert calculi (Caleiro–Marcelino 2019, Theorem 3.5):

1. **Separators and monadicity**: `LogicalMatrix.IsSeparator`, `LogicalMatrix.Separates`, `LogicalMatrix.IsMonadic`, finite separator extraction (`IsMonadic.exists_finite_separators`), truth-value separator profiles (`LogicalMatrix.sepProfile`), and profile injectivity under separation.
2. **The Caleiro–Marcelino calculus `caleiroMarcelinoCalculus M Θ`**: schema rules separating non-matrix valuations on unary profiles and faithfully simulating every operation symbol of `L` across arbitrary arities `n : ℕ` (including nullary constants and trivial designated sets).
3. **Soundness, finitariness, $\Theta$-analytic completeness, and concrete witnesses**: soundness for `M` (`caleiroMarcelinoCalculus.soundForMatrix`), finite presentation under finite signature and finite carrier (`caleiroMarcelinoCalculus.finite_schemas`), combined $\Theta$-analyticity and completeness via bounded Zorn extension (`caleiroMarcelinoCalculus.provableIn_sepSubtermClosure_of_setSetRel`, `caleiroMarcelinoCalculus.isThetaAnalytic`, `caleiroMarcelinoCalculus.setSetProvable_iff_setSetRel`), main existence theorem (`LogicalMatrix.exists_finite_thetaAnalytic_calculus`), a nontrivial 3-valued monadic witness, and an explicit non-monadic counterexample on `Language.empty`.

**Main declarations**

- `MatrixLogic.LogicalMatrix.IsSeparator`, `MatrixLogic.LogicalMatrix.Separates`, `MatrixLogic.LogicalMatrix.IsMonadic`, `MatrixLogic.LogicalMatrix.IsMonadic.exists_finite_separators`.
- `MatrixLogic.LogicalMatrix.sepProfile`, `MatrixLogic.LogicalMatrix.sepProfile_injective`.
- `MatrixLogic.caleiroValRule`, `MatrixLogic.caleiroOpRule`, `MatrixLogic.caleiroMarcelinoCalculus`, `MatrixLogic.caleiroMarcelinoCalculus.soundForMatrix`, `MatrixLogic.caleiroMarcelinoCalculus.isFinitary`, `MatrixLogic.caleiroMarcelinoCalculus.finite_schemas`, `MatrixLogic.caleiroMarcelinoCalculus.provableIn_sepSubtermClosure_of_setSetRel`, `MatrixLogic.caleiroMarcelinoCalculus.setSetProvable_iff_setSetRel`, `MatrixLogic.caleiroMarcelinoCalculus.isThetaAnalytic`, `MatrixLogic.LogicalMatrix.exists_finite_thetaAnalytic_calculus`.
- `MatrixLogic.threeValNegMatrix_monadic`, `MatrixLogic.threeValEmpty_not_monadic`.

**Literature-linked results**

- *theorem, close match* — Every finite monadic logical matrix over a finite signature admits a finite Theta-analytic Set-Set Hilbert axiomatization. (1 declaration; Caleiro & Marcelino 2023; Shoesmith & Smiley 1978)

**Sources**: [Caleiro & Marcelino 2023](https://doi.org/10.1017/jsl.2023.22), *Modular Many-Valued Semantics for Combined Logics*; Shoesmith & Smiley 1978, *Multiple-Conclusion Logic*


### Order-Preserving Consequence Relations over Bounded Distributive Lattices

`PaperLib.Logic.MatrixLogic.OrderPreserving` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/MatrixLogic/OrderPreserving.lean) · 61 public theorems · 20 definitions · 949 lines

This module develops the general theory of order-preserving $\textsc{Set-Set}$ and $\textsc{Set-Fmla}$ consequence relations determined by indexed classes of bounded distributive lattice algebras over an arbitrary first-order algebraic signature `L : FirstOrder.Language`.

**Main definitions and results**

- `MatrixLogic.BoundedLatticeSymbols`, `MatrixLogic.IsBoundedDistribLatticeAlg`: signature symbols for binary meet, binary join, top, and bottom, and compatibility with a bounded distributive lattice structure.
- `MatrixLogic.BoundedLatticeSymbols.bigMeet`, `MatrixLogic.BoundedLatticeSymbols.bigJoin`, `MatrixLogic.BoundedLatticeSymbols.realize_bigMeet_le_iff`, `MatrixLogic.BoundedLatticeSymbols.realize_bigJoin_le_iff`, `MatrixLogic.BoundedLatticeSymbols.realize_disjList1_eq_bigJoin`: finite meet and join term constructors and their algebraic realization lemmas.
- `MatrixLogic.orderPresSetSetRel`, `MatrixLogic.orderPresSetFmlaRel`, `MatrixLogic.orderPresSetFmlaRel_eq_companion`, `MatrixLogic.orderPresSetFmlaRelNonempty`, `MatrixLogic.orderPresSetFmlaRelNonempty_ne_companion`: order-preserving $\textsc{Set-Set}$ and $\textsc{Set-Fmla}$ consequence relations, the companion identity, and the failure of the companion identity when empty premise lists are excluded.
- `MatrixLogic.primeFilterClassRel`, `MatrixLogic.orderPresSetSetRel_eq_finitary_primeFilterClassRel`, `MatrixLogic.finitePrimeFilterRel`, `MatrixLogic.orderPresSetSetRel_eq_finitePrimeFilterRel`: prime-filter matrix semantics via Birkhoff–Stone separation and finitariness for finite generating algebras.
- `MatrixLogic.logEquiv_orderPresSetSetRel_iff`, `MatrixLogic.isSelfExtensional_orderPresSetSetRel`, `MatrixLogic.isSelfExtensional_orderPresSetFmlaRel`: logical equivalence as algebraic identity and self-extensionality of order-preserving logics.
- `MatrixLogic.topAssertSetSetRel`, `MatrixLogic.topAssertSetFmlaRel`, `MatrixLogic.setSetCompanion_topAssertSetSetRel`: top-assertional matrix consequence relations.
- `MatrixLogic.IsResiduatedImp`, `MatrixLogic.isSetSetImplication_orderPres_of_residuated`, `MatrixLogic.hasDedProp_orderPres_of_residuated`: $\textsc{Set-Set}$ implication and the deduction property in the presence of a residuated implication connective.
- `MatrixLogic.boolLattice_witness`, `MatrixLogic.boolLattice_andSym_not_hasDedProp`: concrete nontrivial two-element witness on `Bool` and sharpness counterexample.

**Literature-linked results**

- *theorem, close match* — Characterization of the order-preserving Set-Set consequence relation as the finitary companion of the prime-filter matrix class relation. (1 declaration; Bou, Esteva, Font et al. 2011; Davey & Priestley 2002)
- *theorem, exact match* — Deduction-detachment theorem for order-preserving consequence relations with a residuated implication. (1 declaration; Bou, Esteva, Font et al. 2011; Galatos, Jipsen, Kowalski & Ono 2007)

**Sources**: [Bou, Esteva, Font et al. 2011](https://doi.org/10.1093/logcom/exr003), *Logics preserving degrees of truth from varieties of residuated lattices*; Font 2016, *Abstract Algebraic Logic: An Introductory Textbook*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*


### Partial Nondeterministic Matrices, Finitary Companions, and Expansions

`PaperLib.Logic.MatrixLogic.PNMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/MatrixLogic/PNMatrix.lean) · 76 public theorems · 27 definitions · 950 lines

General theory of partial nondeterministic matrices (PNmatrices) over arbitrary algebraic signatures `L : FirstOrder.Language`, including multialgebras, multihomomorphisms, valuations, valuation extension lemmas for total multialgebras, refinement antitonicity, Tychonoff compactness for finite PNmatrices, finitary companions and classes of consequence relations, conservative expansions, and self-extensionality. All results are proved under standard Lean axioms.

**Main declarations**

- `MatrixLogic.MultiStructure`, `MatrixLogic.MultiStructure.IsDeterministic`, `MatrixLogic.MultiStructure.IsTotal`, `MatrixLogic.MultiStructure.ofStructure`, `MatrixLogic.MultiHom`, `MatrixLogic.MultiStructure.IsValuation`, `MatrixLogic.MultiStructure.exists_isValuation_extending_var`, `MatrixLogic.MultiStructure.exists_isValuation_extending_bin`: multialgebras, multihomomorphisms, valuations, and valuation extension lemmas for total multialgebras.
- `MatrixLogic.PNMatrix`, `MatrixLogic.PNMatrix.ofLogicalMatrix`, `MatrixLogic.PNMatrix.IsRefinement`, `MatrixLogic.PNMatrix.setSetRel`, `MatrixLogic.PNMatrix.setFmlaRel`, `MatrixLogic.PNMatrix.setSetRel_finitary`, `MatrixLogic.PNMatrix.isSetSetLogic_setSetRel`, `MatrixLogic.PNMatrix.isSetFmlaLogic_setFmlaRel`: PNmatrices, refinement antitonicity, and Tychonoff compactness for finite PNmatrices.
- `MatrixLogic.IsFinitarySetSet`, `MatrixLogic.finitaryCompanion`, `MatrixLogic.isSetSetLogic_finitaryCompanion`, `MatrixLogic.isFinitarySetSet_iInter`, `MatrixLogic.classSetSetRel`, `MatrixLogic.classSetFmlaRel`, `MatrixLogic.mapTermSet`, `MatrixLogic.IsExpansion`, `MatrixLogic.IsConservativeExpansion`, `MatrixLogic.IsConservativeExpansionSetFmla`, `MatrixLogic.logEquivSetSet`, `MatrixLogic.logEquivSetFmla`, `MatrixLogic.IsSelfExtensionalSetSet`, `MatrixLogic.IsSelfExtensionalSetFmla`: finitary companions, finite intersections, conservative expansions, and self-extensionality.

**Literature-linked results**

- *theorem, exact match* — Finitariness (Tychonoff compactness) of the multiple-conclusion consequence relation determined by a finite PNmatrix. (1 declaration; Shoesmith & Smiley 1978; Caleiro & Marcelino 2023)

**Sources**: [Avron & Zohar 2018](https://doi.org/10.1017/s1755020318000321), *Rexpansions of Nondeterministic Matrices and Their Applications in Nonclassical Logics*; [Caleiro & Marcelino 2023](https://doi.org/10.1017/jsl.2023.22), *Modular Many-Valued Semantics for Combined Logics*; Shoesmith & Smiley 1978, *Multiple-Conclusion Logic*; Font 2016, *Abstract Algebraic Logic: An Introductory Textbook*; [Wójcicki 1988](https://doi.org/10.1007/978-94-015-6942-2), *Theory of Logical Calculi*


### Analytic Set-Set Calculus for Six-Valued Perfect Paradefinite Logic

`PaperLib.Logic.MatrixLogic.ParadefiniteCalculi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/MatrixLogic/ParadefiniteCalculi.lean) · 5 public theorems · 24 definitions · 648 lines

The 37-rule $\{p, {\sim}p, {\circ}p\}$-analytic $\textsc{Set-Set}$ Hilbert-style calculus `MatrixLogic.ppCalc` for the six-valued perfect paradefinite matrix `MatrixLogic.ppSixMatrix`, together with finitariness, soundness, completeness, and analyticity proofs under standard Lean axioms.

**Main declarations**

- `MatrixLogic.ppRule19` through `MatrixLogic.ppRule37`, `MatrixLogic.ppCalc`, `MatrixLogic.ppCalc_isFinitary`, `MatrixLogic.ppCalc_sound`, `MatrixLogic.ppCalc_complete_and_analytic`.

**Literature-linked results**

- *theorem, exact match* — Soundness, completeness, and {p, ~p, o p}-analyticity of ppCalc with respect to ppSixMatrix. (1 declaration; Gomes, Greati, Marcelino et al. 2022)

**Sources**: [Gomes, Greati, Marcelino et al. 2022](https://doi.org/10.4204/eptcs.357.5), *On Logics of Perfect Paradefinite Algebras*; Shoesmith & Smiley 1978, *Multiple-Conclusion Logic*


### Propositional Signatures, Structures, and Matrices for Paradefinite Logics

`PaperLib.Logic.MatrixLogic.ParadefiniteLanguages` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/MatrixLogic/ParadefiniteLanguages.lean) · 158 public theorems · 57 definitions · 1,023 lines

Algebraic propositional signatures (`FirstOrder.Language.{0, 0}`), term constructors, canonical language homomorphisms, algebraic `Language.Structure` interpretations, logical matrices over four-valued De Morgan and six-valued perfect paradefinite algebras, and monadicity separator witnesses under standard Lean axioms.

**Main declarations**

- **Signatures, constructors, and embeddings**: `MatrixLogic.boundedLatticeLang`, `MatrixLogic.deMorganLang`, `MatrixLogic.involutiveStoneLang`, `MatrixLogic.ppLang`, `MatrixLogic.deMorganImpLang`, `MatrixLogic.ppImpLang`, `MatrixLogic.bLToDM`, `MatrixLogic.dmToIS`, `MatrixLogic.dmToPP`, `MatrixLogic.dmToDMImp`, `MatrixLogic.dmImpToPPImp`, `MatrixLogic.ppToPPImp`, `MatrixLogic.SetSetRule.mapLanguage`.
- **Canonical structures**: `MatrixLogic.instBoundedLatticeLangStructure`, `MatrixLogic.instDeMorganLangStructure`, `MatrixLogic.instInvolutiveStoneLangStructure`, `MatrixLogic.instPPLangStructure`, `MatrixLogic.instDeMorganImpLangStructure`, `MatrixLogic.instPPImpLangStructure`.
- **Logical matrices and monadicity**: `MatrixLogic.fdeMatrix`, `MatrixLogic.clMatrix`, `MatrixLogic.ppSixMatrix`, `MatrixLogic.ppThreeTopMatrix`, `MatrixLogic.fdeMatrix_isMonadic`, `MatrixLogic.ppSixMatrix_isMonadic`.

**Literature-linked results**

- *theorem, exact match* — Monadicity of the six-valued perfect paradefinite matrix witnessed by unary separators {p, ~p, o p}. (1 declaration; Gomes, Greati, Marcelino et al. 2022; Caleiro & Marcelino 2023)

**Sources**: [Gomes, Greati, Marcelino et al. 2022](https://doi.org/10.4204/eptcs.357.5), *On Logics of Perfect Paradefinite Algebras*; [Anderson & Belnap 1963](https://doi.org/10.1007/bf01471125), *First degree entailments*; [Pynko 1995](https://doi.org/10.1002/malq.19950410403), *Characterizing Belnap's Logic via De Morgan's Laws*; [Caleiro & Marcelino 2023](https://doi.org/10.1017/jsl.2023.22), *Modular Many-Valued Semantics for Combined Logics*


### Binary Connective Partial Homomorphism Lemmas for Residuated Paradefinite Calculi

`PaperLib.Logic.MatrixLogic.ResiduatedBinaryHomomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/MatrixLogic/ResiduatedBinaryHomomorphism.lean) · 3 public theorems · 1 definitions · 997 lines

Partial homomorphism lemmas showing that the bounded-partition valuation `MatrixLogic.bpResVal` respects residuated implication (`⇒`), lattice conjunction (`∧`), and lattice disjunction (`∨`) on any residuated $\Theta$-closed formula set `Λ` whenever the corresponding rule schemas belong to the calculus. All results use standard Lean axioms.

**Main declarations**

- `MatrixLogic.bpResVal_realize_imp`: homomorphism property for `ppImpImp`.
- `MatrixLogic.bpResVal_realize_and`: homomorphism property for `ppImpAnd`.
- `MatrixLogic.bpResVal_realize_or`: homomorphism property for `ppImpOr`.

**Sources**: [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*; Shoesmith & Smiley 1978, *Multiple-Conclusion Logic*; [Gomes, Greati, Marcelino et al. 2022](https://doi.org/10.4204/eptcs.357.5), *On Logics of Perfect Paradefinite Algebras*


### Diamond Partition Rules and Partial Valuation for Residuated Paradefinite Calculi

`PaperLib.Logic.MatrixLogic.ResiduatedDiamondValuation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/MatrixLogic/ResiduatedDiamondValuation.lean) · 97 public theorems · 18 definitions · 991 lines

Multi-variable $\Theta$-closure `FirstOrder.Language.Term.instSubtermClosure`, multi-variable analyticity `MatrixLogic.SetSetCalculus.IsMultiThetaAnalytic`, the $\Theta$-closure `MatrixLogic.resThetaClosure`, the diamond equivalence and middle-layer order characterization on a bounded partition, and the partial `ParadefiniteSix` valuation `MatrixLogic.bpResVal` with its unary (`~`, `∘`) and nullary (`⊤`, `⊥`) homomorphism lemmas. All results use standard Lean axioms.

**Main declarations**

- **Multi-variable $\Theta$-closure**: `FirstOrder.Language.Term.instSubtermClosure`, `MatrixLogic.SetSetCalculus.IsMultiThetaAnalytic`, `MatrixLogic.resTheta`, `MatrixLogic.resThetaClosure`, `MatrixLogic.IsResThetaClosed`.
- **Bounded-partition helpers**: `MatrixLogic.BoundedPartition.rule_apply`, `rule_triple`, `rule_quad`.
- **Diamond partition and order**: `MatrixLogic.lamEf`, `lamEt`, `lamDiamond`, `lamT`, `lamF`, `lamMid`, `equivDiamond`, `lamB`, `lamN`, `lamOf`, `le_iff_ppImpCons_ppImpImp_mem_T`.
- **Partial valuation**: `MatrixLogic.bpResVal`, `bpResVal_realize_neg`, `bpResVal_realize_cons`, `bpResVal_realize_top`, `bpResVal_realize_bot`.

**Sources**: [Caleiro & Marcelino 2023](https://doi.org/10.1017/jsl.2023.22), *Modular Many-Valued Semantics for Combined Logics*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*; [Gomes, Greati, Marcelino et al. 2022](https://doi.org/10.4204/eptcs.357.5), *On Logics of Perfect Paradefinite Algebras*


### Order-Preserving and Prime-Filter Completeness for Residuated Paradefinite Calculi

`PaperLib.Logic.MatrixLogic.ResiduatedOrderCompleteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/MatrixLogic/ResiduatedOrderCompleteness.lean) · 10 public theorems · 24 definitions · 897 lines

Completeness, $\Theta$-analyticity, and $\textsc{Set-Fmla}$ companion completeness for the residuated six-valued paradefinite calculi `MatrixLogic.resUpCalc` ($\mathsf{R}_{\mathsf{up}}$) and `MatrixLogic.resLeqCalc` ($\mathsf{R}_{\leq}$) over `MatrixLogic.ppImpLang`:

1. **Filter extraction (`specificrules`)**: `MatrixLogic.bpResVal_filter_up` shows that under `resDiamondCalc`, `resRuleDAnd`, and `resRuleDLeq`, the partial valuation `bpResVal` separates `Λ ∩ bp.T` from `Λ \ bp.T` via a proper principal filter `Set.Ici a` (`a ≠ .ef`). Adding `resRuleDNotTopT` yields `MatrixLogic.bpResVal_filter_prime` for a prime filter `D` of `ParadefiniteSix`.
2. **Valuation extension & Set-Set completeness/analyticity**: extending `bpResVal` on variables to all of `ppImpLang.Term P` preserves values on subterm-closed sets `Λ`, yielding `MatrixLogic.bpResVal_realize_eq`, `MatrixLogic.resUpCalc_sem_implies_bounded`, `MatrixLogic.resUpCalc_complete_and_analytic`, `MatrixLogic.resLeqCalc_sem_implies_bounded`, and `MatrixLogic.resLeqCalc_complete_and_analytic`.
3. **$\textsc{Set-Fmla}$ companion completeness**: `MatrixLogic.resLeqCalc_vars_subset`, `MatrixLogic.ppSixResImpPrimeSetFmla_hasDisjProp`, and Shoesmith–Smiley disjunction-lifting completeness `MatrixLogic.resLeqCalc_disjLift_eq`.

**Public declarations** (extracted from source; the module docstring lists none)

`bpResVal_filter_up`, `bpResVal_filter_prime`, `bpResVal_realize_eq`, `resUpCalc_sem_implies_bounded`, `resUpCalc_complete_and_analytic`, `resLeqCalc_sem_implies_bounded`, `resLeqCalc_complete_and_analytic`, `resLeqCalc_vars_subset`, `ppSixResImpPrimeSetFmla_hasDisjProp`, `resLeqCalc_disjLift_eq`

**Literature-linked results**

- *theorem, broader than source* — Completeness and Theta-analyticity of resLeqCalc for the order-preserving (prime-filter) residuated six-valued paradefinite logic. (1 declaration; Bou, Esteva, Font et al. 2011; Caleiro & Marcelino 2023)
- *theorem, close match* — Completeness of the Shoesmith-Smiley disjunction-lifted Set-Fmla calculus for the order-preserving residuated paradefinite logic. (1 declaration; Shoesmith & Smiley 1978)

**Sources**: [Bou, Esteva, Font et al. 2011](https://doi.org/10.1093/logcom/exr003), *Logics preserving degrees of truth from varieties of residuated lattices*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*; Shoesmith & Smiley 1978, *Multiple-Conclusion Logic*; [Caleiro & Marcelino 2023](https://doi.org/10.1017/jsl.2023.22), *Modular Many-Valued Semantics for Combined Logics*


### Analytic Set-Set Calculi for Residuated Perfect Paradefinite Logics

`PaperLib.Logic.MatrixLogic.ResiduatedParadefiniteCalculi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/MatrixLogic/ResiduatedParadefiniteCalculi.lean) · 140 public theorems · 130 definitions · 1,464 lines

Hilbert-style multiple-conclusion ($\textsc{Set-Set}$) calculi `MatrixLogic.resUpCalc` ($\mathsf{R}_{\mathsf{up}}$) and `MatrixLogic.resLeqCalc` ($\mathsf{R}_{\leq}$) over the implicative perfect paradefinite signature `MatrixLogic.ppImpLang`, together with the derived boundary connectives `MatrixLogic.ppImpUp` ($\uparrow\varphi$) and `MatrixLogic.ppImpDown` ($\downarrow\varphi$), finitariness, finite schema sets, principal-filter soundness of $\mathsf{R}_{\mathsf{up}}$ for every nontrivial principal filter ${\uparrow}a$ ($a \neq \hat{\mathbf{f}}$), prime-filter soundness of $\mathsf{R}_{\leq}$, and the countermodel showing failure of the non-top-nonextremal filter rule $\mathsf{r}_{D \neq \uparrow\mathbf{t}}$ on ${\uparrow}\mathbf{t}$. All results are proved under standard Lean axioms.

**Main declarations**

- **Derived boundary connectives**: `MatrixLogic.ppImpUp`, `MatrixLogic.ppImpDown`, `MatrixLogic.realize_ppImpUp_eq_bot_iff`, `MatrixLogic.realize_ppImpDown_eq_bot_iff`.
- **Rule families and calculi**: `MatrixLogic.resDiamondRules`, `MatrixLogic.resImpRules`, `MatrixLogic.resNegRules`, `MatrixLogic.resConsRules`, `MatrixLogic.resAndRules`, `MatrixLogic.resOrRules`, `MatrixLogic.resTopBotRules`, `MatrixLogic.resRuleDAnd`, `MatrixLogic.resRuleDLeq`, `MatrixLogic.resRuleDNotTopT`, `MatrixLogic.resUpCalc`, `MatrixLogic.resLeqCalc`.
- **Finitariness and soundness**: `MatrixLogic.resUpCalc_isFinitary`, `MatrixLogic.resLeqCalc_isFinitary`, `MatrixLogic.resUpCalc_finite_schemas`, `MatrixLogic.resLeqCalc_finite_schemas`, `MatrixLogic.resUpCalc_sound_principal`, `MatrixLogic.resRuleDNotTopT_sound_prime`, `MatrixLogic.resRuleDNotTopT_unsound_upsetT`, `MatrixLogic.resLeqCalc_sound_prime`.

**Sources**: Shoesmith & Smiley 1978, *Multiple-Conclusion Logic*; [Bou, Esteva, Font et al. 2011](https://doi.org/10.1093/logcom/exr003), *Logics preserving degrees of truth from varieties of residuated lattices*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*; [Gomes, Greati, Marcelino et al. 2022](https://doi.org/10.4204/eptcs.357.5), *On Logics of Perfect Paradefinite Algebras*


### Non-Single-Matrix Characterization, Equivalentiality, and Non-Algebraizability

`PaperLib.Logic.MatrixLogic.ResiduatedParadefiniteEquivalential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/MatrixLogic/ResiduatedParadefiniteEquivalential.lean) · 30 public theorems · 6 definitions · 1,090 lines

This module develops the abstract algebraic logic metatheory of $\mathcal{PP}^{\Rightarrow_{\mathrm{H}}}_{\le}$ (`MatrixLogic.ppSixResImpPrimeSetFmla`) and its $\top$-assertional companion over the variety generated by `Order.ParadefiniteSix`:

1. **Non-single-matrix characterization and self-extensionality uniqueness**: general matrix uniformity (`MatrixLogic.LogicalMatrix.uniformity`), impossibility of a single-matrix characterization (`MatrixLogic.ppSixResImp_not_single_matrix`), and uniqueness of `ppSixResImpPrimeSetFmla` among self-extensional proper principal-filter families (`MatrixLogic.ppSixResImpFamilySetFmla_eq_of_isSelfExtensional`, together with the `∅` and `{.ef}` sharpness counterexamples `MatrixLogic.ppSixResImpFamilySetFmla_empty_or_ef_counterexample`).
2. **Equivalentiality, non-algebraizability, and $\top$-assertional distinguishing rules**: general syntactic equivalentiality criterion (`MatrixLogic.isEquivalentialSetFmla_of_syntactic`), equivalentiality of `ppSixResImpPrimeSetFmla` for both `Ξ₁` and `Ξ₂` (`MatrixLogic.ppSixResImpPrimeSetFmla_isEquivalential`), non-algebraizability (`MatrixLogic.ppSixResImpPrimeSetFmla_not_algebraizable`), and separating inference rules for the $\top$-assertional logic (`MatrixLogic.ppSixResImp_topAssert_distinguishing_rules`, `MatrixLogic.topAssertSetFmlaRel_ppSixResImp_distinguishing`, `MatrixLogic.topAssertSetSetRel_ppSixResImp_distinguishing`).

**Public declarations** (extracted from source; the module docstring lists none)

`LogicalMatrix.uniformity`, `ppSixResImp_not_single_matrix`, `ppSixResImpFamilySetFmla`, `ppSixResImpFamilySetFmla_def`, `ppSixResImpFamilySetFmla_iff`, `ppSixResImpFamilySetFmla_empty_or_ef_counterexample`, `ppSixResImpFamilySetFmla_eq_of_isSelfExtensional`, `IsEquivalentialSetFmla`, `isEquivalentialSetFmla_def`, `isEquivalentialSetFmla_iff`, `isEquivalentialSetFmla_of_syntactic`, `HasEquationalDesignatedDef`, `hasEquationalDesignatedDef_def`, `hasEquationalDesignatedDef_iff`, `LeibnizOperatorInjectiveOnModels`, `leibnizOperatorInjectiveOnModels_def`, `leibnizOperatorInjectiveOnModels_iff`, `ppSixResImpEquivSet₁`, `ppSixResImpEquivSet₁_def`, `mem_ppSixResImpEquivSet₁_iff`, `ppSixResImpEquivSet₂`, `ppSixResImpEquivSet₂_def`, `mem_ppSixResImpEquivSet₂_iff`, `ppSixResImpPrimeSetFmla_isEquivalential`, `ppSixResImpPrimeSetFmla_not_algebraizable`, `ppSixResImp_distinguishingRule1_sound`, `ppSixResImp_distinguishingRule1_not_prime`, `ppSixResImp_distinguishingRule2_sound`, `ppSixResImp_distinguishingRule2_not_prime`, `ppSixResImp_distinguishingRule3_sound`, `ppSixResImp_distinguishingRule3_not_prime`, `ppSixResImp_distinguishingRule4_sound`, `ppSixResImp_distinguishingRule4_not_prime`, `ppSixResImp_topAssert_distinguishing_rules`, `topAssertSetFmlaRel_ppSixResImp_distinguishing`, `topAssertSetSetRel_ppSixResImp_distinguishing`

**Literature-linked results**

- *theorem, broader than source* — Non-algebraizability of the order-preserving residuated six-valued paradefinite logic in the Blok-Pigozzi sense. (1 declaration; Blok & Pigozzi 1989; Font 2016)

**Sources**: Font 2016, *Abstract Algebraic Logic: An Introductory Textbook*; [Font, Jansana & Pigozzi 2003](https://doi.org/10.1023/a:1024621922509), *A Survey of Abstract Algebraic Logic*; [Blok & Pigozzi 1989](https://doi.org/10.1090/memo/0396), *Algebraizable Logics*; [Herrmann 1997](https://doi.org/10.1023/a:1004979825733), *Characterizing Equivalential and Algebraizable Logics by the Leibniz Operator*


### Residuated Six-Valued Paradefinite Logic and its Order-Preserving Companion

`PaperLib.Logic.MatrixLogic.ResiduatedParadefiniteLogic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/MatrixLogic/ResiduatedParadefiniteLogic.lean) · 55 public theorems · 15 definitions · 985 lines

This module develops the metatheory of the Heyting-expanded six-valued perfect paradefinite algebra $\mathbf{PP}_6^{\Rightarrow_{\mathrm{H}}}$ (`Order.ParadefiniteSix` equipped with Heyting implication `⇨`), its designated-filter logic $\langle \mathbf{PP}_6^{\Rightarrow_{\mathrm{H}}}, {\uparrow}b \rangle$, and its order-preserving / prime-filter logic $\mathcal{PP}^{\Rightarrow_{\mathrm{H}}}_{\le}$:

1. **Heyting expansion $\mathbf{PP}_6^{\Rightarrow_{\mathrm{H}}}$**: `ppSixResImpMatrix`, `ppSixResImpTerm`, `ppImpWeakImp`, residuation `ppSixResImp_isResiduated`, the 36-entry Heyting table `ppSixResImp_himp_table`, subdirect irreducibility of `ParadefiniteSix` in `ppLang` (`ppSixMidCongruence`, `ppSixMidCongruence_nontrivial`, `ppSix_congruence_unique`), simplicity of `ParadefiniteSix` in `ppImpLang` (`ppSixResImp_isSimple`), non-term-definability of `⇨` in `ppLang` (`not_term_definable_himp_in_ppLang`), failure of `(A1)` (`not_satisfiesWeakClassicImpCond_ppSixResImp_upsetB`), and failure of self-extensionality on `⟨PP_6, ↑b⟩` (`not_isSelfExtensionalSetSet_ppSixResImp_upsetB`).
2. **Order-preserving and principal-filter logics**: `ppSixResImpPrimeRel`, `ppSixResImpPrimeSetFmla`, `ppSixResImpPrincipalRel`, `ppSixResImpProperPrincipalRel`, conservative expansion over `ppSixMatrix` (`ppSixResImpPrime_isConservativeExpansion`), self-extensionality (`ppSixResImpPrime_isSelfExtensional`), $\textsc{Set-Set}$ implication (`ppSixResImpPrime_isSetSetImplication`), failure of classic-like implication (`ppSixResImpPrime_not_isClassicLikeImplication`), 3-matrix and 4-matrix reduced characterizations (`ppSixResImpPrimeRel_eq_three_matrices`, `ppSixResImpPrimeSetFmla_eq_three_matrices`, `ppSixResImpMatrix_isReduced`, `ppSixResImpPrincipalRel_eq_four_matrices`, `setSetCompanion_ppSixResImpPrincipalRel`), and failure of $\textsc{Set-Set}$ implication on `ppSixResImpPrincipalRel` (`ppSixResImpPrincipalRel_not_isSetSetImplication`).

**Public declarations** (extracted from source; the module docstring lists none)

`ppImpLatticeSymbols`, `ppImpLatticeSymbols_def`, `ppImpLatticeSymbols_andSym`, `ppImpLatticeSymbols_orSym`, `ppImpLatticeSymbols_topSym`, `ppImpLatticeSymbols_botSym`, `ppImp_isBoundedDistribLatticeAlg`, `ppSixResImpTerm`, `ppSixResImpTerm_def`, `ppSixResImpTerm_applyBin`, `ppSixResImpOrTerm`, `ppSixResImpOrTerm_def`, `ppSixResImpOrTerm_applyBin`, `ppImpNabla`, `ppImpNabla_def`, `ppImpNabla_subst`, `realize_ppImpNabla`, `ppImpDelta`, `ppImpDelta_def`, `ppImpDelta_subst`, `realize_ppImpDelta`, `ppImpWeakImp`, `ppImpWeakImp_def`, `ppImpWeakImp_subst`, `realize_ppImpWeakImp`, `ppSixResImpMatrix`, `ppSixResImpMatrix_def`, `ppSixResImpMatrix_designated`, `ppSixResImp_isResiduated`, `ppSixResImp_himp_table`, `ppSixMidCongruence`, `ppSixMidCongruence_rel`, `ppSixMidCongruence_nontrivial`, `ppSix_congruence_unique`, `ppSixResImp_isSimple`, `ppLang_realize_toThree_pair_eq`, `not_term_definable_himp_in_ppLang`, `not_satisfiesWeakClassicImpCond_ppSixResImp_upsetB`, `not_isSelfExtensionalSetSet_ppSixResImp_upsetB`, `ppSixResImpPrimeRel` …

**Literature-linked results**

- *theorem, close match* — Deduction-detachment property for the order-preserving residuated six-valued paradefinite logic. (1 declaration; Bou, Esteva, Font et al. 2011; Galatos, Jipsen, Kowalski & Ono 2007)

**Sources**: [Bou, Esteva, Font et al. 2011](https://doi.org/10.1093/logcom/exr003), *Logics preserving degrees of truth from varieties of residuated lattices*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*; [Gomes, Greati, Marcelino et al. 2022](https://doi.org/10.4204/eptcs.357.5), *On Logics of Perfect Paradefinite Algebras*; Font 2016, *Abstract Algebraic Logic: An Introductory Textbook*


### Ten-Valued PNMatrices for Residuated Paradefinite Logics

`PaperLib.Logic.MatrixLogic.ResiduatedTenMatrices` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/MatrixLogic/ResiduatedTenMatrices.lean) · 56 public theorems · 57 definitions · 1,477 lines

This module formalizes the ten-valued partial nondeterministic matrices (PNmatrices) over `MatrixLogic.ppImpLang` (`V_10 = {ef, f-, n-, b-, t-, f+, n+, b+, t+, et}`) for the order-preserving and prime-filter residuated perfect paradefinite logics, under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Carrier `PaperLib.Logic.MatrixLogic.ParadefiniteTen`**: the ten-element carrier with designated truth values `D = {f+, n+, b+, t+, et}`, canonical projection `toSix`, and symmetry equivalence `swapBN`.
2. **Incompatibility predicates and PNmatrices**: canonical incompatibility predicates `IncUp` and `IncLeq`, the parametric carrier wrapper `ParadefiniteTenCarrier` carrying a unique `MatrixLogic.MultiStructure ppImpLang` instance per incompatibility predicate, and the ten-valued PNmatrices `ppTenUpPNMatrix` and `ppTenLeqPNMatrix`.
3. **Maximal total components and consequence characterizations**: classification of the five maximal total components of `ppTenUpPNMatrix` and the four maximal total components of `ppTenLeqPNMatrix`, strong equivalences with principal-filter matrices over `Order.ParadefiniteSix`, collapse of `↑n` and `↑b`, and the resulting 4-matrix and 3-matrix consequence characterizations (`ppTenUpPNMatrix_setSetRel_iff`, `ppTenLeqPNMatrix_setSetRel_iff`).
4. **Non-monadicity**: proof via `ParadefiniteTen.swapBN` that `ppTenUpPNMatrix` and `ppTenLeqPNMatrix` are not monadic (`ppTenUpPNMatrix_not_isMonadic`, `ppTenLeqPNMatrix_not_isMonadic`).
5. **Minimality of the incompatibility set**: omitting `{f+, t-}` from `IncUp` and `IncLeq` (`IncUpWithoutFPosTNeg`, `IncLeqWithoutFPosTNeg`) creates the maximal total component `compFPosTNeg = {ef, f+, t-, et}` and invalidates disjunction introduction `p ▷ p ∨ q` when `p ≠ q` (`ppTenWithoutFPosTNegPNMatrix_not_or_intro`), demonstrating the necessity of `{f+, t-}`.

**Public declarations** (extracted from source; the module docstring lists none)

`ParadefiniteTen`, `isDesignatedBool`, `designated`, `designated_def`, `mem_designated_iff`, `toSix`, `toSix_def`, `toSix_ef`, `toSix_fNeg`, `toSix_nNeg`, `toSix_bNeg`, `toSix_tNeg`, `toSix_fPos`, `toSix_nPos`, `toSix_bPos`, `toSix_tPos`, `toSix_et`, `swapBNFun`, `swapBNFun_invol`, `swapBN`, `swapBN_def`, `swapBN_apply`, `swapBN_symm_apply`, `swapBN_swapBN`, `toSix_swapBN`, `swapBN_mem_designated_iff`, `IncUp`, `incUp_def`, `incUp_iff`, `IncLeq`, `incLeq_def`, `incLeq_iff`, `ppTenMultiFunMap`, `ParadefiniteTenCarrier`, `ext`, `equivTen`, `mem_multiFunMap_iff`, `ppTenPNMatrix`, `ppTenPNMatrix_def`, `ppTenPNMatrix_designated` …

**Literature-linked results**

- *theorem, broader than source* — Non-monadicity of the ten-valued PNmatrix ppTenLeqPNMatrix via symmetry obstruction. (1 declaration; Caleiro & Marcelino 2023)

**Sources**: [Caleiro & Marcelino 2023](https://doi.org/10.1017/jsl.2023.22), *Modular Many-Valued Semantics for Combined Logics*; [Avron & Zohar 2018](https://doi.org/10.1017/s1755020318000321), *Rexpansions of Nondeterministic Matrices and Their Applications in Nonclassical Logics*; [Gomes, Greati, Marcelino et al. 2022](https://doi.org/10.4204/eptcs.357.5), *On Logics of Perfect Paradefinite Algebras*


### Analytic Set-Set Calculus for `⟨PP_6^⇒, ↑b⟩`

`PaperLib.Logic.MatrixLogic.ResiduatedUpsetCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/MatrixLogic/ResiduatedUpsetCalculus.lean) · 47 public theorems · 24 definitions · 932 lines

This module formalizes the 14-rule implication extension `MatrixLogic.ppSixResImpUpsetBCalc` of `MatrixLogic.ppCalc` over `MatrixLogic.ppImpLang`, together with finitariness, matrix soundness, and $\{p, {\sim}p, {\circ}p\}$-analytic completeness with respect to `MatrixLogic.ppSixResImpMatrix Order.ParadefiniteSix.upsetB`.

**Main declarations**

- `MatrixLogic.ppSixResImpRule1` through `MatrixLogic.ppSixResImpRule14`: the 14 $\textsc{Set-Set}$ inference rules for Heyting implication over `⟨PP_6^⇒, ↑b⟩`.
- `MatrixLogic.ppSixResImpUpsetBCalc`: the combined $\{p, {\sim}p, {\circ}p\}$-analytic $\textsc{Set-Set}$ calculus extending `ppCalc` along `ppToPPImp`.
- `MatrixLogic.ppSixResImpUpsetBCalc_isFinitary`, `MatrixLogic.ppSixResImpUpsetBCalc_sound`, `MatrixLogic.ppSixResImpUpsetBCalc_complete_and_analytic`: finitariness, soundness, completeness, and $\{p, {\sim}p, {\circ}p\}$-analyticity.

**Sources**: [Gomes, Greati, Marcelino et al. 2022](https://doi.org/10.4204/eptcs.357.5), *On Logics of Perfect Paradefinite Algebras*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*; Shoesmith & Smiley 1978, *Multiple-Conclusion Logic*


### Total Components, Matrix Equivalences, and Automorphism Non-Monadicity of PNMatrices

`PaperLib.Logic.MatrixLogic.TotalComponentMatrices` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/MatrixLogic/TotalComponentMatrices.lean) · 30 public theorems · 6 definitions · 523 lines

General theory of subset restrictions, strong isomorphisms, total components, maximal total components (via Zorn's lemma), the Caleiro–Marcelino total-component consequence characterization, and automorphism-based non-monadicity for partial nondeterministic matrices (PNmatrices) over arbitrary algebraic signatures `L : FirstOrder.Language`. All results are proved under standard Lean axioms.

**Main declarations**

- `MatrixLogic.MultiStructure.restrict`, `MatrixLogic.PNMatrix.restrict`, `MatrixLogic.PNMatrix.isValuation_restrict_iff`: subset restrictions of multialgebras and PNmatrices.
- `MatrixLogic.PNMatrix.Equiv`, `MatrixLogic.PNMatrix.Equiv.setSetRel_eq`, `MatrixLogic.PNMatrix.Equiv.setFmlaRel_eq`, `MatrixLogic.PNMatrix.setSetRel_eq_of_equiv`, `MatrixLogic.PNMatrix.setFmlaRel_eq_of_equiv`: strong PNmatrix equivalences and invariance of $\textsc{Set-Set}$ and $\textsc{Set-Fmla}$ consequence relations.
- `MatrixLogic.PNMatrix.IsTotalComponent`, `MatrixLogic.PNMatrix.isTotalComponent_iff_isTotal`, `MatrixLogic.PNMatrix.IsMaximalTotalComponent`, `MatrixLogic.PNMatrix.exists_maximalTotalComponent_superset`, `MatrixLogic.PNMatrix.setSetRel_eq_totalComponents`, `MatrixLogic.PNMatrix.setSetRel_eq_maximalTotalComponents`, `MatrixLogic.PNMatrix.setFmlaRel_eq_maximalTotalComponents`: total components, Zorn existence of maximal total components, and the Caleiro–Marcelino total-component characterization.
- `MatrixLogic.PNMatrix.not_isSeparator_of_aut`, `MatrixLogic.PNMatrix.not_isMonadic_of_aut`, `MatrixLogic.PNMatrix.not_isMonadic_of_totalComponent_aut`: non-monadicity of PNmatrices admitting a nontrivial automorphism fixing designatedness.

**Literature-linked results**

- *theorem, exact match* — Characterization of the Set-Set consequence relation of a PNmatrix as the intersection over its maximal total components. (1 declaration; Caleiro & Marcelino 2023)
- *theorem, close match* — Automorphism criterion establishing non-monadicity of a PNmatrix with a nontrivial automorphism fixing distinct values. (1 declaration; Caleiro & Marcelino 2023)

**Sources**: [Caleiro & Marcelino 2023](https://doi.org/10.1017/jsl.2023.22), *Modular Many-Valued Semantics for Combined Logics*; [Avron & Zohar 2018](https://doi.org/10.1017/s1755020318000321), *Rexpansions of Nondeterministic Matrices and Their Applications in Nonclassical Logics*


