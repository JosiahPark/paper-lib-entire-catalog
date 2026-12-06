# Quantifier Elimination

Area `PaperLib.ModelTheory.QuantifierElimination` of DeepMind's PaperLib: 6 modules, 317 public theorems, 209 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CooperFerranteRackoffQE/CooperPresburgerDivisibility` | 27 | Cooper's Presburger Divisibility QE, Modulus Growth Bounds, and Ginsburg–Spanier Periodicity |
| `CooperFerranteRackoffQE/FerranteRackoffQE` | 39 | Ferrante–Rackoff Midpoint Test-Set Quantifier Elimination over `ℚ` |
| `CooperFerranteRackoffQE/RadoRandomGraph` | 9 | Rado Random Graph Quantifier Elimination, Completeness, and `ℵ₀`-Categoricity |
| `CooperPresburger` | 80 | Effective Quantifier Elimination and Decidability of Presburger Arithmetic and `⟨ℕ; <⟩` |
| `CooperSyntaxEquiv` | 70 | Equivalence of Integer Affine Presburger Term and Quantifier-Free Formula Representations |
| `RobinsonTest/PrimitiveQE` | 92 | Primitive-Existential Quantifier Elimination, Robinson's Test, DLO, and DAG |

### Cooper's Presburger Divisibility QE, Modulus Growth Bounds, and Ginsburg–Spanier Periodicity

`PaperLib.ModelTheory.QuantifierElimination.CooperFerranteRackoffQE.CooperPresburgerDivisibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/QuantifierElimination/CooperFerranteRackoffQE/CooperPresburgerDivisibility.lean) · 27 public theorems · 36 definitions · 1,295 lines

This module formalizes D. C. Cooper's explicit minus-infinity and modular-LCM test-set quantifier elimination for signed Presburger arithmetic with divisibility predicates over canonical `PaperLib.FirstOrder.Presburger.LinTerm` and `PaperLib.FirstOrder.Presburger.CooperFormula` carriers, together with the exact single-quantifier modulus growth bound and the Ginsburg–Spanier characterization of unary Presburger-definable subsets of `ℕ`:

1. **Signed Presburger Divisibility Language & Effective QE**: `presburgerDivLang` (`(0, 1, +, -, <, (D_m)_{m ≥ 2})`) and direct Cooper elimination on `PaperLib.FirstOrder.Presburger.LinTerm` and `PaperLib.FirstOrder.Presburger.CooperFormula` implement negation elimination (`cooperToNegFree`), variable scaling (`cooperScaleLast`), minus-infinity projection (`cooperMinusInf`), lower-bound test points (`cooperLowerTestPoints`), and single-variable elimination (`cooperElimExistsZ`, agreeing with `PaperLib.FirstOrder.Presburger.elimExistsZ`). We prove the exact divisibility and numeric modulus growth bound `cooperModuliLcm (cooperElimExistsZ φ) ∣ cooperLastCoeffLcm φ * cooperModuliLcm φ`, sound `EffectiveQE`, completeness of `Th(ℤ, 0, 1, +, -, <, (D_m)_{m ≥ 2})`, decidability (`decidePresburgerDiv`), and witnesses in `cooperElimination_presburgerDivisibility_qe`.
2. **Ginsburg–Spanier Ultimate Periodicity**: `presburgerUnarySubset_ultimatelyPeriodic_iff` establishes the four-way equivalence between `Language.presburger`-definability in `ℕ`, `presburgerDivLang`-definability of `(Nat.cast) '' S` in `ℤ`, ultimate periodicity `∃ k p, 0 < p ∧ ∀ x ≥ k, x ∈ S ↔ x + p ∈ S`, and explicit finite-prefix plus residue-class decomposition modulo `p`, instantiated on even, square, and `Nat.Prime` sets.

**Main declarations**

- `PaperLib.ModelTheory.ScottKPTCooper.presburgerDivLang`, `PaperLib.ModelTheory.ScottKPTCooper.presburgerDivTheory`, `PaperLib.ModelTheory.ScottKPTCooper.cooperModuliLcm`, `PaperLib.ModelTheory.ScottKPTCooper.cooperLastCoeffLcm`, `PaperLib.ModelTheory.ScottKPTCooper.cooperElimExistsZ`, `PaperLib.ModelTheory.ScottKPTCooper.cooperModuliLcm_elimExistsZ_dvd`, `PaperLib.ModelTheory.ScottKPTCooper.presburgerDivEffectiveQE`, `PaperLib.ModelTheory.ScottKPTCooper.cooperElimination_presburgerDivisibility_qe`, `PaperLib.ModelTheory.ScottKPTCooper.presburgerUnarySubset_ultimatelyPeriodic_iff`.

**Sources**: [Cooper 1972](https://zbmath.org/?q=an:0258.68046), *Theorem proving in arithmetic without multiplication*; [Ginsburg & Spanier 1966](https://doi.org/10.2140/pjm.1966.16.285), *Semigroups, Presburger formulas, and languages*; [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*


### Ferrante–Rackoff Midpoint Test-Set Quantifier Elimination over `ℚ`

`PaperLib.ModelTheory.QuantifierElimination.CooperFerranteRackoffQE.FerranteRackoffQE` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/QuantifierElimination/CooperFerranteRackoffQE/FerranteRackoffQE.lean) · 39 public theorems · 44 definitions · 1,094 lines

This module formalizes the Ferrante–Rackoff midpoint test-set quantifier elimination procedure for the ordered rational additive theory `Th(ℚ, 0, 1, +, <)` and arbitrary linearly ordered `ℚ`-vector spaces with a positive unit `0 < e`, proved unconditionally under standard Lean axioms:

1. **Ordered Rational Additive Syntax and Affine Normal Form**: The first-order language `(0, 1, +, <)` (`orderedRationalAddLang`), its canonical structure on types with `0`, `1`, `+`, and `<` (`orderedRationalAddStructure`), the complete theory `Th(ℚ, 0, 1, +, <)` (`orderedRationalAddTheory`), rational affine linear forms (`RatAffExpr`), and quantifier-free affine formulas (`RatAffQF`) with denominator-cleared compilation back into quantifier-free first-order formulas (`RatAffQF.toSplitFormula`).
2. **Ferrante–Rackoff Midpoint Test-Set Theorem and Quadratic Bound**: In any linearly ordered `ℚ`-vector space `M` with positive unit `0 < e`, `RatAffQF.ferranteRackoff_midpoint_testSet` shows that single existential quantification over `M` is equivalent to disjunction over the explicit finite midpoint test set `RatAffQF.ferranteRackoffTestPoints`, whose length satisfies the exact identity `1 + 3 * k + k * k ≤ 1 + 3 * atomCount + atomCount * atomCount` (`RatAffQF.ferranteRackoffTestPoints_length`).
3. **Effective Quantifier Elimination, Completeness, `(ℚ, ℝ)` Equivalence, and `ℤ` Separation**: We construct a sound `EffectiveQE` procedure (`orderedRationalAddEffectiveQE`) and a computable Boolean sentence decider (`decideOrderedRatAdd`), deducing `HasQuantifierElimination`, completeness, elementary equivalence `ℚ ≅[orderedRationalAddLang] ℝ`, strict-order elementary embedding `ℚ ↪ₑ[Language.strictOrder] ℝ`, and a decidable separating sentence holding in `ℚ` but failing in `(ℤ, 0, 1, +, <)` (`ferranteRackoff_orderedRationalAdd_testPoints`).

**Main definitions**

- `PaperLib.ModelTheory.QuantifierElimination.OrderedRatAddFunc`, `PaperLib.ModelTheory.QuantifierElimination.OrderedRatAddRel`, `PaperLib.ModelTheory.QuantifierElimination.orderedRationalAddLang`, `PaperLib.ModelTheory.QuantifierElimination.orderedRationalAddStructure`, `PaperLib.ModelTheory.QuantifierElimination.orderedRationalAddTheory`: the language `(0, 1, +, <)`, canonical structure, and complete theory `Th(ℚ, 0, 1, +, <)`.
- `PaperLib.ModelTheory.QuantifierElimination.RatAffExpr`, `PaperLib.ModelTheory.QuantifierElimination.RatAffQF`: rational affine linear forms and quantifier-free affine formulas with evaluation, substitution, and denominator-cleared formula compilation.
- `PaperLib.ModelTheory.QuantifierElimination.RatAffQF.ferranteRackoffBoundaryTerms`, `PaperLib.ModelTheory.QuantifierElimination.RatAffQF.ferranteRackoffTestPoints`, `PaperLib.ModelTheory.QuantifierElimination.RatAffQF.ferranteRackoffElimExQF`: boundary points, the midpoint test set `{0} ∪ T ∪ (T - 1) ∪ (T + 1) ∪ (T + T) / 2`, and quantifier-free existential elimination.
- `PaperLib.ModelTheory.QuantifierElimination.orderedRatAddToAff`, `PaperLib.ModelTheory.QuantifierElimination.ferranteRackoffElimEx`, `PaperLib.ModelTheory.QuantifierElimination.decideOrderedRatAdd`, `PaperLib.ModelTheory.QuantifierElimination.orderedRationalAddEffectiveQE`: recursive affine compilation, single-variable existential elimination, computable sentence decider, and effective quantifier elimination bundle.

**Main results**

- `PaperLib.ModelTheory.QuantifierElimination.RatAffQF.ferranteRackoffTestPoints_length`: exact length formula `1 + 3 * k + k * k` and quadratic upper bound in `atomCount`.
- `PaperLib.ModelTheory.QuantifierElimination.RatAffQF.ferranteRackoff_midpoint_testSet`: Ferrante–Rackoff midpoint test-set equivalence in any linearly ordered `ℚ`-vector space with positive unit `0 < e`.
- `PaperLib.ModelTheory.QuantifierElimination.decideOrderedRatAdd_iff`: soundness and completeness of the computable Boolean sentence decider over `ℚ`.
- `PaperLib.ModelTheory.QuantifierElimination.isSound_orderedRationalAddEffectiveQE`: soundness of `orderedRationalAddEffectiveQE` on every model of `Th(ℚ, 0, 1, +, <)`.
- `PaperLib.ModelTheory.QuantifierElimination.ferranteRackoff_orderedRationalAdd_testPoints`: quantifier elimination, completeness, effective QE, quadratic test-set bound, elementary equivalence `(ℚ, 0, 1, +, <) ≡ (ℝ, 0, 1, +, <)`, and separation from `(ℤ, 0, 1, +, <)`.

**Sources**: [Ferrante & Rackoff 1975](https://doi.org/10.1137/0204006), *A Decision Procedure for the First Order Theory of Real Addition with Order*; Hodges 1997, *A Shorter Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*


### Rado Random Graph Quantifier Elimination, Completeness, and `ℵ₀`-Categoricity

`PaperLib.ModelTheory.QuantifierElimination.CooperFerranteRackoffQE.RadoRandomGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/QuantifierElimination/CooperFerranteRackoffQE/RadoRandomGraph.lean) · 9 public theorems · 12 definitions · 670 lines

This module formalizes quantifier elimination, completeness, `ℵ₀`-categoricity, and Fraïssé properties of the Rado random graph under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Extension Axioms & `randomGraphTheory`**: We define `HasGraphExtensionProp`, `randomGraphAxiom m n`, and `randomGraphTheory`, proving the exact characterizations `models_randomGraphTheory_iff_hasGraphExtensionProp` and `models_randomGraphTheory_iff` in terms of `SimpleGraph.HasExtensionProperty`.
2. **Literal-Conjunction Quantifier Elimination**: We implement computable literal-conjunction elimination `elimGraphLitConj` via `collectGraphLits` and `graphSubstLast`, proving quantifier-freeness (`isQF_elimGraphLitConj`) and full quantifier elimination (`hasQuantifierElimination_randomGraphTheory`), together with model completeness and substructure completeness.
3. **`ℵ₀`-Categoricity, Completeness & Fraïssé Witnesses**: We deduce `categorical_aleph0_randomGraphTheory` in arbitrary universes, completeness via Łoś–Vaught (`isComplete_randomGraphTheory`), finite tuple-automorphism orbit finiteness on `TauCeti.radoGraph`, isomorphism with `SimpleGraph.radoPrimesGraph`, and non-extension separations.

**Main declarations**

- `PaperLib.ModelTheory.ScottKPTCooper.HasGraphExtensionProp`, `PaperLib.ModelTheory.ScottKPTCooper.randomGraphAxiom`, `PaperLib.ModelTheory.ScottKPTCooper.randomGraphTheory`, `PaperLib.ModelTheory.ScottKPTCooper.elimGraphLitConj`, `PaperLib.ModelTheory.ScottKPTCooper.hasQuantifierElimination_randomGraphTheory`, `PaperLib.ModelTheory.ScottKPTCooper.categorical_aleph0_randomGraphTheory`, `PaperLib.ModelTheory.ScottKPTCooper.isComplete_randomGraphTheory`.

**Sources**: [Rado 1964](https://doi.org/10.4064/aa-9-4-331-340), *Universal graphs and universal functions*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*


### Effective Quantifier Elimination and Decidability of Presburger Arithmetic and `⟨ℕ; <⟩`

`PaperLib.ModelTheory.QuantifierElimination.CooperPresburger` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/QuantifierElimination/CooperPresburger.lean) · 80 public theorems · 90 definitions · 1,467 lines

Cooper's effective quantifier-elimination algorithm over `ℤ` and `ℕ`, computable decision procedures for Presburger arithmetic (`FirstOrder.Language.presburger`), ordered Presburger arithmetic (`FirstOrder.Language.orderedPresburger`), and finite integer/natural linear inequality systems, plus effective quantifier elimination, definability characterization, and decidability for `⟨ℕ; 0, s, <⟩`, `⟨ℕ; <⟩`, and `⟨ℕ; ≤⟩`.

**Public declarations** (extracted from source; the module docstring lists none)

`LinTerm`, `eval`, `eval_def`, `zero`, `constTerm`, `var`, `add`, `neg`, `sub`, `smul`, `addConst`, `lastCoeff`, `lastCoeff_def`, `init`, `substLast`, `eval_zero`, `eval_constTerm`, `eval_var`, `eval_add`, `eval_neg`, `eval_sub`, `eval_smul`, `eval_addConst`, `eval_snoc`, `eval_substLast`, `eval_zero_vars`, `CooperFormula`, `eval`, `eval_tt`, `eval_ff`, `eval_lt`, `eval_dvd`, `eval_and`, `eval_or`, `eval_not`, `evalClosed`, `evalClosed_eq_true_iff`, `elimExistsZ`, `eval_elimExistsZ`, `elimExistsNat` …

**Sources**: [Cooper 1972](https://zbmath.org/?q=an:0258.68046), *Theorem proving in arithmetic without multiplication*; [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*; [Ladner 1977](https://doi.org/10.1016/s0019-9958(77)90443-0), *Application of model theoretic games to discrete linear orders and finite automata*; [Ferrante & Rackoff 1975](https://doi.org/10.1137/0204006), *A Decision Procedure for the First Order Theory of Real Addition with Order*; [Ginsburg & Spanier 1966](https://doi.org/10.2140/pjm.1966.16.285), *Semigroups, Presburger formulas, and languages*


### Equivalence of Integer Affine Presburger Term and Quantifier-Free Formula Representations

`PaperLib.ModelTheory.QuantifierElimination.CooperSyntaxEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/QuantifierElimination/CooperSyntaxEquiv.lean) · 70 public theorems · 8 definitions · 682 lines

Flags: 1 formalization caveat

This module establishes the canonical equivalence `intAffExprEquivLinTerm : IntAffExpr n ≃ LinTerm n` between the two affine integer term representations in Presburger arithmetic, defines simultaneous affine substitution `linTermSubst` for `LinTerm`, and provides evaluation-preserving translations `intQFFormulaToCooper` and `cooperFormulaToIntQF` (including zero-modulus divisibility) together with agreement of quantifier elimination (`elimExistsZ` vs. `IntQFFormula.elimLast`).

**Main definitions**

- `PaperLib.ModelTheory.QuantifierElimination.intAffExprToLinTerm`, `PaperLib.ModelTheory.QuantifierElimination.linTermToIntAffExpr`, `PaperLib.ModelTheory.QuantifierElimination.intAffExprEquivLinTerm`: canonical equivalence between `IntAffExpr n` and `LinTerm n` (with `_def`, `_const`, `_coeff`, `_apply`, `_symm_apply`, and round-trip lemmas).
- `PaperLib.ModelTheory.QuantifierElimination.linTermSubst`: simultaneous affine substitution for `LinTerm` (with `linTermSubst_def` and `eval_linTermSubst`).
- `PaperLib.ModelTheory.QuantifierElimination.linIneqToIntAffAtom`, `PaperLib.ModelTheory.QuantifierElimination.intAffAtomToCooper`, `PaperLib.ModelTheory.QuantifierElimination.intQFFormulaToCooper`, `PaperLib.ModelTheory.QuantifierElimination.cooperFormulaToIntQF`: semantic-preserving translations between `LinIneq`, `IntAffAtom`, `IntQFFormula`, and `CooperFormula` (with definitional equations).

**Main results**

- **Term equivalence and operation transport**: `linTermToIntAffExpr_intAffExprToLinTerm`, `intAffExprToLinTerm_linTermToIntAffExpr`, `intAffExprToLinTerm_injective`, `linTermToIntAffExpr_injective`, `eval_intAffExprToLinTerm`, `eval_linTermToIntAffExpr`, `intAffExpr_evalEq_linTerm_iff_coords`, `intAffExpr_equiv_linTerm_evalEq_simp`, `intAffExprToLinTerm_zero`, `intAffExprToLinTerm_constExpr`, `intAffExprToLinTerm_var`, `intAffExprToLinTerm_add`, `intAffExprToLinTerm_neg`, `intAffExprToLinTerm_sub`, `intAffExprToLinTerm_smul`, `intAffExprToLinTerm_dropLast`, `intAffExprToLinTerm_lastCoeff`, `intAffExprToLinTerm_substLast`, `linTermToIntAffExpr_zero`, `linTermToIntAffExpr_constTerm`, `linTermToIntAffExpr_var`, `linTermToIntAffExpr_add`, `linTermToIntAffExpr_neg`, `linTermToIntAffExpr_sub`, `linTermToIntAffExpr_smul`, `linTermToIntAffExpr_addConst`, `linTermToIntAffExpr_init`, `linTermToIntAffExpr_lastCoeff`, `linTermToIntAffExpr_substLast`, and `intAffExprToLinTerm_ofPresburgerTerm_eq_orderedPresburgerTermToLinTerm`.
- **Substitution and quantifier-free formula translation**: `linTerm_subst_matches_intAffExpr_subst`, `intAffExpr_subst_matches_linTerm_subst`, `linTermSubst_constTerm`, `linTermSubst_var`, `linTermSubst_smul`, `linTermSubst_add`, `linTermSubst_snoc_var_eq_substLast`, `eval_linIneqToIntAffAtom`, `eval_intAffAtomToCooper`, `eval_intQFFormulaToCooper`, `eval_cooperFormulaToIntQF`, `eval_cooper_elimExistsZ_iff_intQF_elimLast`, `eval_scaleVar_mul_last_iff`, and `exists_intAffExpr_ne_linTerm`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.ModelTheory.QuantifierElimination.CooperSyntaxEquiv`: Canonical equivalence between integer affine Presburger expressions and linear terms, simultaneous affine substitution, evaluation-preserving bidirectional translations of quantifier-free formulas, and agreement of Cooper quantifier-elimination procedures. (70 declarations; Presburger & Jacquette 1991; Cooper 1972; Haase 2018)

**Sources**: [Presburger & Jacquette 1991](https://doi.org/10.1080/014453409108837187), *On the completeness of a certain system of arithmetic of whole numbers in which addition occurs as the only operation*; [Cooper 1972](https://zbmath.org/?q=an:0258.68046), *Theorem proving in arithmetic without multiplication*; [Haase 2018](https://doi.org/10.1145/3242953.3242964), *A survival guide to presburger arithmetic*


### Primitive-Existential Quantifier Elimination, Robinson's Test, DLO, and DAG

`PaperLib.ModelTheory.QuantifierElimination.RobinsonTest.PrimitiveQE` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/QuantifierElimination/RobinsonTest/PrimitiveQE.lean) · 92 public theorems · 19 definitions · 1,352 lines

Syntactic one-quantifier primitive-existential reduction for quantifier elimination, prime-substructure and no-nullary completeness criteria, Robinson's semantic substructure-completeness test, and applications to dense linear orders without endpoints (`FirstOrder.Language.order.dlo`) and computable quantifier elimination and sentence decidability for nontrivial torsion-free divisible abelian groups (`Theory.torsionFreeDivisibleGroup`). All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.ModelTheory.QuantifierElimination.EliminatesPrimitiveExistentials`, `PaperLib.ModelTheory.QuantifierElimination.EliminatesOneExistential`: primitive-existential and single-existential quantifier-elimination predicates on first-order theories.
- `PaperLib.ModelTheory.QuantifierElimination.toLiteralDNFPair`, `PaperLib.ModelTheory.QuantifierElimination.elimExFromLiteralClause`, `PaperLib.ModelTheory.QuantifierElimination.elimFormulaFromLiteralClause`: polarized literal DNF compilation and recursive clause-driven quantifier elimination.
- `PaperLib.ModelTheory.QuantifierElimination.DAGClausePartition`, `PaperLib.ModelTheory.QuantifierElimination.classifyDAGLiteral`, `PaperLib.ModelTheory.QuantifierElimination.partitionDAGClause`, `PaperLib.ModelTheory.QuantifierElimination.dagElimPartition`, `PaperLib.ModelTheory.QuantifierElimination.dagElimClause`: clause partitioning and root-power elimination for `FirstOrder.Language.group`.
- `PaperLib.ModelTheory.QuantifierElimination.evalGroupQFSentenceOnUnit`, `PaperLib.ModelTheory.QuantifierElimination.dagEffectiveQE`, `PaperLib.ModelTheory.QuantifierElimination.dagElimFormula`, `PaperLib.ModelTheory.QuantifierElimination.dagDecideSentence`, `PaperLib.ModelTheory.QuantifierElimination.decidableModelsDAG`: computable unit-group evaluator, sound `EffectiveQE` procedure, and decidable consequence for divisible torsion-free abelian groups.

**Main results**

- `PaperLib.ModelTheory.QuantifierElimination.eliminatesQuantifiers_iff_primitiveExistential`, `PaperLib.ModelTheory.QuantifierElimination.isComplete_of_qe_and_initialSubstructure`, `PaperLib.ModelTheory.QuantifierElimination.isComplete_of_qe_of_no_nullary`: primitive-existential QE equivalence and prime-substructure / no-nullary completeness criteria.
- `PaperLib.ModelTheory.QuantifierElimination.robinson_substructureCompleteness_test`, `PaperLib.ModelTheory.QuantifierElimination.hasQuantifierElimination_imp_isModelComplete`: Robinson's four-way substructure-completeness and elementary-extension amalgamation test.
- `PaperLib.ModelTheory.QuantifierElimination.dlo_isSubstructureComplete`, `PaperLib.ModelTheory.QuantifierElimination.dlo_isComplete`, `PaperLib.ModelTheory.QuantifierElimination.dlo_eliminatesQuantifiers_complete`: completeness, $\aleph_0$-categoricity, and decidability of `Language.order.dlo`, with `(ℚ, ℝ)` and `ℤ` model examples.
- `PaperLib.ModelTheory.QuantifierElimination.ex_listInf_iff_dagElimClause`, `PaperLib.ModelTheory.QuantifierElimination.isSound_dagEffectiveQE`, `PaperLib.ModelTheory.QuantifierElimination.models_dag_iff_dagDecideSentence`, `PaperLib.ModelTheory.QuantifierElimination.divisibleTorsionFreeAbGroup_eliminatesQuantifiers`: soundness of effective quantifier elimination and sentence decidability for `Theory.torsionFreeDivisibleGroup`.

**Sources**: [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*


