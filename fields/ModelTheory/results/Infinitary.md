# Infinitary

Area `PaperLib.ModelTheory.Infinitary` of DeepMind's PaperLib: 21 modules, 1,134 public theorems, 239 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 11 | Connective, Language-Map, and Closure Lemmas for Infinitary Formulas |
| `BooleanValued/ConsistencyProperty` | 14 | Consistency Properties for $\mathrm{L}_{\infty\infty}$ and $\mathrm{L}_{\infty\omega}$ |
| `BooleanValued/Fragment` | 78 | Symbol Occurrences, Negation Push-In, Well-Founded Rank, Fragments, and TauCeti Bridge |
| `BooleanValued/HereditaryModel` | 33 | Regular-Open Dense Embeddings and Hereditarily Bounded Boolean-Valued Set Models |
| `BooleanValued/LtComplete` | 101 | `< λ`-Complete Boolean Algebras, Regular-Open Completions, and Weak Boolean-Valued Models |
| `BooleanValued/Mansfield` | 24 | Mansfield's Boolean-Valued Model Existence Theorem for $\mathrm{L}_{\infty\infty}$ |
| `BooleanValued/MixingCompletion` | 68 | Universe Lifting, Partitions of Unity, and the Mixing Completion of Boolean-Valued Models |
| `BooleanValued/Semantics` | 77 | Boolean-Valued Models for Infinitary Logics, Mixing, Fullness, and Łoś's Theorem |
| `BooleanValued/Sequent` | 18 | Gentzen Sequent Calculus for Infinitary Logic $\mathrm{L}_{\infty\infty}$ and Boolean Soundness |
| `BooleanValued/Syntax` | 133 | Relational $\lambda$-Signatures and Core Syntax of Infinitary Logics $\mathrm{L}_{\kappa\lambda}$ |
| `ConsistencyProperty` | 57 | Lattice Algebra, Subset Closure, and Disjunction Enlargements of Consistency Properties |
| `FragmentLattice` | 35 | Closure Operators, Order Isomorphisms, and Lattice Separations for Infinitary Fragments |
| `HenkinDuality` | 49 | Derived Rules, Greatest-Element Semantic Duality, and Term-Model Reconstruction |
| `LanguageEquivalence` | 16 | Signature Transport and Back-and-Forth Invariance Along Language Equivalences |
| `LopezEscobar` | 36 | López–Escobar's Invariant Borel Definability Theorem for `L_{ω₁ω}` |
| `MorleyReduction` | 44 | Theory-Level First-Order Morley Presentation, Sharp Necessity Witnesses, and Embedding Reducts |
| `Morleyization` | 81 | Positive $\Sigma_\alpha$ Fragment Closures, Relativized Complexity, and Morleyization Reduction |
| `PositiveExistential` | 73 | Semantic Equivalence, Positive Existential, Basic, and Positive-Primitive Infinitary Formulas |
| `PositiveHierarchy` | 56 | Transfinite Positive and Infinitary Borel–Lévy Complexity Hierarchies for `L_{ω₁ω}` |
| `SigmaOrbit` | 54 | $\Sigma_\alpha$ Tuple Equivalence, Scott Sentences, and $\Sigma_\alpha$ Orbit Definability |
| `VaughtTransform` | 76 | Boldface Borel Hierarchy, Permutation Cylinders, and Vaught's Baire-Category Transforms |

### Connective, Language-Map, and Closure Lemmas for Infinitary Formulas

`PaperLib.ModelTheory.Infinitary.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Infinitary/Basic.lean) · 11 public theorems · 0 definitions · 153 lines

This module provides reusable syntactic helper lemmas for infinitary first-order formulas (`FirstOrder.Language.BoundedFormulaInf`), complementing `TauCeti.ModelTheory.Infinitary.Operations`, `TauCeti.ModelTheory.Infinitary.CodedConnectives`, and `TauCeti.ModelTheory.Infinitary.LanguageMap`: commutation of language homomorphisms with binary conjunction and disjunction, commutation of bound-variable relabelling (`mapBound`) with derived connectives and existential quantification, and generic closure principles for iterated quantifier prefixes (`exs`, `exsLast`, `alls`) and coded infinitary connectives (`iInfAlong`, `iSupAlong`).

**Main declarations**

- `FirstOrder.Language.LHom.onBoundedFormulaInf_inf`, `FirstOrder.Language.LHom.onBoundedFormulaInf_sup`: a language homomorphism commutes with binary conjunction and disjunction on `BoundedFormulaInf`.
- `FirstOrder.Language.BoundedFormulaInf.mapBound_not`, `FirstOrder.Language.BoundedFormulaInf.mapBound_inf`, `FirstOrder.Language.BoundedFormulaInf.mapBound_sup`, `FirstOrder.Language.BoundedFormulaInf.mapBound_ex`: bound-variable relabelling commutes with negation, binary conjunction, binary disjunction, and existential quantification.
- `FirstOrder.Language.BoundedFormulaInf.close_exs`, `FirstOrder.Language.BoundedFormulaInf.close_exsLast`, `FirstOrder.Language.BoundedFormulaInf.close_alls`, `FirstOrder.Language.BoundedFormulaInf.close_iInfAlong`, `FirstOrder.Language.BoundedFormulaInf.close_iSupAlong`: predicate closure principles for iterated quantifier prefixes and coded infinitary conjunctions and disjunctions.

**Sources**: [Keisler 1971](https://doi.org/10.1016/s0049-237x(08)x7034-x), *Model Theory For Infinitary Logic*; [Karp 1964](https://doi.org/10.1016/s0049-237x(08)x7021-1), *Languages with Expressions of Infinite Length*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*


### Consistency Properties for $\mathrm{L}_{\infty\infty}$ and $\mathrm{L}_{\infty\omega}$

`PaperLib.ModelTheory.Infinitary.BooleanValued.ConsistencyProperty` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Infinitary/BooleanValued/ConsistencyProperty.lean) · 14 public theorems · 8 definitions · 741 lines

This module develops consistency properties over constant expansions `L.withConstants C` for $\mathrm{L}_{\infty\infty}$ and $\mathrm{L}_{\infty\omega}$:

- **Consistency properties (`ConsistencyProperty`)**: families `S` of sets of `L(C)`-sentences closed under `(Con)` (no contradiction), `(Ind.1)` (moving negation inside), `(Ind.2)` (conjuncts), `(Ind.3)` (universal instantiation over `(L.Const ⊕ C)^B`), `(Ind.4)` (disjunct witness), `(Ind.5)` (existential witness in `C^B`), `(Str.1)` (symmetry of equality), `(Str.2)` (atomic substitution of equals), and `(Str.3)` (naming constants from `L.Const ⊕ C` by `C`).
- **Forcing preorder $\mathbb{P}_S$ (`ForcingCond`, `downwardClosure`)**: downward subset closure of a consistency property is again a consistency property, equipping `ForcingCond S` with the reverse-inclusion preorder `q ≤ p ↔ p.1 ⊆ q.1`.
- **Canonical consistency properties**:
- From a class of Tarski models (`ConsistencyProperty.ofTarskiClass`).
- From a Boolean-valued model (`ConsistencyProperty.ofBVModel`), together with maximality (`ConsistencyProperty.IsMaximal`).
- From syntactic non-derivability for $\mathrm{L}_{\infty\omega}$ (`ConsistencyProperty.ofNotDerivable`): finite sets `r` of $\mathrm{L}_{\infty\omega}$-sentences over `L(C)` with finitely many `C`-constants satisfying `r ∪ T ⊬ Δ`.

**Main declarations**

- `InfinitaryLogic.ConsistencyProperty`, `InfinitaryLogic.ConsistencyProperty.IsMaximal`, `InfinitaryLogic.ConsistencyProperty.downwardClosure`
- `InfinitaryLogic.ConsistencyProperty.ForcingCond`, `InfinitaryLogic.ConsistencyProperty.instPreorderForcingCond`, `InfinitaryLogic.ConsistencyProperty.instPartialOrderForcingCond`
- `InfinitaryLogic.ConsistencyProperty.ofTarskiClass`, `InfinitaryLogic.ConsistencyProperty.ofBVModel`, `InfinitaryLogic.ConsistencyProperty.ofBVModel_isMaximal`, `InfinitaryLogic.ConsistencyProperty.ofNotDerivable`

**Sources**: [Makkai 1969](https://doi.org/10.2307/2270908), *On the model theory of denumerably long formulas with finite strings of quantifiers*; [Keisler 1971](https://doi.org/10.1016/s0049-237x(08)x7034-x), *Model Theory For Infinitary Logic*; [Mansfield 1972](https://doi.org/10.2307/2272542), *The completeness theorem for infinitary logic*


### Symbol Occurrences, Negation Push-In, Well-Founded Rank, Fragments, and TauCeti Bridge

`PaperLib.ModelTheory.Infinitary.BooleanValued.Fragment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Infinitary/BooleanValued/Fragment.lean) · 78 public theorems · 21 definitions · 963 lines

This module extends `PaperLib.ModelTheory.Infinitary.BooleanValued.Syntax` with:

- **Symbol occurrence tracking and subsignature descent** (`InfFormula.relsIn`, `InfFormula.constsIn`, `InfFormula.freeVarsIn`, `InfFormula.extraConstsIn`, `InfFormula.HasFiniteExtraConsts`, `InfFormula.abstractExtraConsts`, `InfFormula.exists_mapHom_withConstantsInl_eq`, `InfFormula.exists_mapHom_withRelSome_eq`).
- **Moving negation inside ($\phi\neg$) and well-founded negation-normal rank** (`InfFormula.moveNegInside`, `InfFormula.structRank`, `InfFormula.outerNegs`, `InfFormula.negRank`, `InfFormula.negRank_wf`, `InfFormula.negRank_moveNegInside_lt`, `InfFormula.sentence_neg_induction`).
- **Fragments of $\mathrm{L}_{\infty\omega}$** (`InfFormula.Fragment`, `InfFormula.Fragment.full`, `InfFormula.FragmentClosure`, `InfFormula.Fragment.generated`).
- **Bridge from TauCeti's `FirstOrder.Language.BoundedFormulaInf`** (`InfFormula.ofFirstOrderTerm`, `InfFormula.ofBoundedFormulaInf`).
- **Concrete separating witnesses** on `natBinRelSig`.

**Main declarations**

- `InfinitaryLogic.InfFormula.relsIn`, `InfinitaryLogic.InfFormula.constsIn`, `InfinitaryLogic.InfFormula.freeVarsIn`, `InfinitaryLogic.InfFormula.extraConstsIn`, `InfinitaryLogic.InfFormula.HasFiniteExtraConsts`, `InfinitaryLogic.InfFormula.abstractExtraConsts`, `InfinitaryLogic.InfFormula.exists_mapHom_withConstantsInl_eq`, `InfinitaryLogic.InfFormula.exists_mapHom_withRelSome_eq`
- `InfinitaryLogic.InfFormula.moveNegInside`, `InfinitaryLogic.InfFormula.structRank`, `InfinitaryLogic.InfFormula.outerNegs`, `InfinitaryLogic.InfFormula.negRank`, `InfinitaryLogic.InfFormula.negRank_wf`, `InfinitaryLogic.InfFormula.negRank_moveNegInside_lt`, `InfinitaryLogic.InfFormula.sentence_neg_induction`
- `InfinitaryLogic.InfFormula.Fragment`, `InfinitaryLogic.InfFormula.Fragment.full`, `InfinitaryLogic.InfFormula.FragmentClosure`, `InfinitaryLogic.InfFormula.Fragment.generated`
- `InfinitaryLogic.InfFormula.ofFirstOrderTerm`, `InfinitaryLogic.InfFormula.ofBoundedFormulaInf`

**Sources**: [Keisler 1971](https://doi.org/10.1016/s0049-237x(08)x7034-x), *Model Theory For Infinitary Logic*; [Karp 1964](https://doi.org/10.1016/s0049-237x(08)x7021-1), *Languages with Expressions of Infinite Length*


### Regular-Open Dense Embeddings and Hereditarily Bounded Boolean-Valued Set Models

`PaperLib.ModelTheory.Infinitary.BooleanValued.HereditaryModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Infinitary/BooleanValued/HereditaryModel.lean) · 33 public theorems · 11 definitions · 526 lines

This module establishes general set-theoretic and order-theoretic prerequisites for forcing and Boolean-valued model theory of infinitary logics under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Regular open completion from a dense map (`PaperLib.Forcing.regularOpenOrderIsoOfDenseMap`)**: any forcing preorder `P` admitting a monotone map `π : P → B` into a complete Boolean algebra `B` with nonzero values, compatibility preservation and reflection (`Compat p q ↔ π p ⊓ π q ≠ ⊥`), and dense image in `B⁺` satisfies `RegularOpenAlgebra P ≃o B`.
2. **Hereditarily `< μ`-indexed Boolean names (`PaperLib.Forcing.BVSet.IsHereditarilyLt`)**: inductive hereditary cardinality bound `#α < μ` on `BVSet B`, together with preservation under check names `check o.toPSet` of von Neumann ordinals (`o.card < μ` and `o < μ.ord`).
3. **Membership signature, restricted Boolean-valued model, and canonical generic filter name (`PaperLib.InfinitaryLogic.memSig`, `PaperLib.InfinitaryLogic.bvSetRestrictedModel`, `PaperLib.InfinitaryLogic.dotGenericFilter`)**: the binary relational $\omega$-signature $\{\in\}$ (`memSig.IsOmegaSig`), the `memSig`-valued `BVStructure` on `hereditaryNames B κ` ($V^{\mathsf{B}} \cap H_{\kappa^+}$), and the canonical generic filter name `dotGenericFilter : hereditaryNames B κ` built from an ordinal bijection `B ≃ (#B).ord.ToType` satisfying `bvMem (checkName b) dotGenericFilter.1 = b` for all `b : B`.

**Main definitions**

- `PaperLib.Forcing.regularOpenOrderIsoOfDenseMap`
- `PaperLib.Forcing.BVSet.IsHereditarilyLt`
- `PaperLib.InfinitaryLogic.memSig`, `PaperLib.InfinitaryLogic.memSentence`
- `PaperLib.InfinitaryLogic.hereditaryNames`, `PaperLib.InfinitaryLogic.bvSetRestrictedModel`
- `PaperLib.InfinitaryLogic.ordEquiv`, `PaperLib.InfinitaryLogic.ordOfElem`, `PaperLib.InfinitaryLogic.checkName`, `PaperLib.InfinitaryLogic.checkHereditaryName`, `PaperLib.InfinitaryLogic.dotGenericFilter`

**Main results**

- `PaperLib.Forcing.regularOpenOrderIsoOfDenseMap_toRegularOpen`
- `PaperLib.Forcing.BVSet.isHereditarilyLt_check_toPSet`, `PaperLib.Forcing.BVSet.isHereditarilyLt_check_toPSet_of_lt_ord`
- `PaperLib.InfinitaryLogic.isOmegaSig_memSig`, `PaperLib.InfinitaryLogic.evalSentence_memSentence`
- `PaperLib.InfinitaryLogic.bvEq_checkName_of_ne`, `PaperLib.InfinitaryLogic.isHereditarilyLt_checkName`, `PaperLib.InfinitaryLogic.bvMem_checkName_dotGenericFilter`, `PaperLib.InfinitaryLogic.evalSentence_memSentence_checkHereditaryName_dotGenericFilter`
- `PaperLib.InfinitaryLogic.exists_intermediate_memSentence_setBool`

**Sources**: [Bell 2005](https://doi.org/10.1093/acprof:oso/9780198568520.001.0001), *Set Theory*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Sikorski 1969](https://doi.org/10.1007/978-3-642-85820-8), *Boolean Algebras*


### `< λ`-Complete Boolean Algebras, Regular-Open Completions, and Weak Boolean-Valued Models

`PaperLib.ModelTheory.Infinitary.BooleanValued.LtComplete` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Infinitary/BooleanValued/LtComplete.lean) · 101 public theorems · 24 definitions · 1,409 lines

This module formalizes `< λ`-complete Boolean algebras, the canonical dense embedding `toRO` of a Boolean algebra `B` into `Forcing.RegularOpenAlgebra (BPos B)`, and `< λ`-complete Boolean-valued structures (`WeakBVStructure`) together with their $\mathrm{RO}(B^+)$-valued evaluation, substitution invariance, fullness, Tarski and Boolean-valued filter quotients, and Łoś's theorem, all proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `InfinitaryLogic.IsLtCompleteBA`, `InfinitaryLogic.IsLtCompleteBA.glInf`, `InfinitaryLogic.IsLtCompleteBA.glSup`: `< λ`-complete Boolean algebras and chosen `< λ`-infima and `< λ`-suprema.
- `InfinitaryLogic.BPos`, `InfinitaryLogic.bPosLowerSet`, `InfinitaryLogic.toRO`: the positive poset `B⁺ = {b : B // b ≠ ⊥}` and the canonical dense embedding `toRO B : B → RO(B⁺)`.
- `InfinitaryLogic.WeakBVStructure`, `InfinitaryLogic.WeakBVStructure.ofBVStructure`, `InfinitaryLogic.WeakBVStructure.toROBV`, `InfinitaryLogic.WeakBVStructure.evalTerm`, `InfinitaryLogic.WeakBVStructure.eval`, `InfinitaryLogic.WeakBVStructure.evalSentence`, `InfinitaryLogic.WeakBVStructure.IsWellBehavedFor`, `InfinitaryLogic.WeakBVStructure.evalB`, `InfinitaryLogic.WeakBVStructure.IsFullFor`: weak `B`-valued structures over `< λ`-complete Boolean algebras, $\mathrm{RO}(B^+)$-valued evaluation, well-behavedness, and fullness.
- `InfinitaryLogic.IsLtCompleteBAFilter`, `InfinitaryLogic.WeakBVStructure.filterSetoid`, `InfinitaryLogic.WeakBVStructure.QuotientCarrier`, `InfinitaryLogic.WeakBVStructure.quotient`: `< μ`-complete filters on Boolean algebras and Tarski quotients of weak Boolean-valued models.
- `Order.Ideal.IsLtCompleteIdeal`, `Order.PFilter.mkDualBooleanQuotient`, `InfinitaryLogic.BVStructure.quotientBV`: `< λ`-complete ideals, dual filter quotient maps, and Boolean-valued quotient structures `ℳ / F` valued in `F.dual.BooleanQuotient`.
- `InfinitaryLogic.finCofinNatSubalgebra`, `InfinitaryLogic.finCofinSubalgebraNat`: the finite-cofinite Boolean subalgebra of `Set (ULift ℕ)` and `Set ℕ`.

**Main results**

- `InfinitaryLogic.isLtCompleteBA_iff`, `InfinitaryLogic.IsLtCompleteBA.exists_isLUB`, `InfinitaryLogic.instIsLtCompleteBAOfCompleteBooleanAlgebra`, `InfinitaryLogic.instIsLtCompleteBAAleph0`: LUB/GLB duality, completeness, and `< ℵ₀`-completeness of arbitrary Boolean algebras.
- `InfinitaryLogic.instIsSeparativeBPos`, `InfinitaryLogic.isRegular_bPosLowerSet`, `InfinitaryLogic.toRO_isDenseEmbedding`, `InfinitaryLogic.isLUB_map_toRO`, `InfinitaryLogic.isGLB_map_toRO`: separativity of `BPos B` and dense completion preserving all existing suprema and infima.
- `InfinitaryLogic.WeakBVStructure.eval_eq_congr_le`, `InfinitaryLogic.WeakBVStructure.isFullFor_of_exists_witness`, `InfinitaryLogic.WeakBVStructure.los_iff`: infinitary substitution invariance, automatic well-behavedness from existential witnessing, and Łoś's theorem for weak models.
- `Order.Ideal.instIsLtCompleteBABooleanQuotient`, `InfinitaryLogic.BVStructure.quotientBV_eval_eq`, `InfinitaryLogic.BVStructure.quotientBV_isFullFor`: `< λ`-completeness of Boolean quotients, evaluation transfer, and preservation of fullness under `< max κ λ`-complete filters.
- `InfinitaryLogic.not_isLtCompleteBA_finCofinNat_aleph_one`, `InfinitaryLogic.not_isLtCompleteBA_finCofinSubalgebraNat_aleph_one`: separation witnesses showing the finite-cofinite subalgebra of `ℕ` is not `< ℵ₁`-complete.

**Sources**: [Sikorski 1969](https://doi.org/10.1007/978-3-642-85820-8), *Boolean Algebras*; [Bell 2005](https://doi.org/10.1093/acprof:oso/9780198568520.001.0001), *Set Theory*; [Rasiowa & Sikorski 1963](https://openalex.org/W1480405493), *The mathematics of metamathematics*; [Givant & Halmos 2008](https://doi.org/10.1007/978-0-387-68436-9), *Introduction to Boolean Algebras*


### Mansfield's Boolean-Valued Model Existence Theorem for $\mathrm{L}_{\infty\infty}$

`PaperLib.ModelTheory.Infinitary.BooleanValued.Mansfield` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Infinitary/BooleanValued/Mansfield.lean) · 24 public theorems · 7 definitions · 692 lines

This module develops Mansfield's Boolean-valued model construction and Model Existence Theorem for arbitrary $\mathrm{L}_{\infty\infty}$-theories over relational $\omega$-signatures. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `InfinitaryLogic.regCond`: canonical regular open neighborhood $\mathrm{Reg}(N_p)$ in `Forcing.RegularOpenAlgebra S.ForcingCond` for a forcing condition `p : S.ForcingCond`.
- `InfinitaryLogic.mansfieldL`: syntactic truth-value approximation $L_S(\phi) = \bigvee \{ \mathrm{Reg}(N_p) : \phi \in p \}$.
- `InfinitaryLogic.mansfieldModel`: Mansfield's canonical Boolean-valued model over `Forcing.RegularOpenAlgebra S.ForcingCond` with domain `(L.withConstants C).Const`, constant interpretation `id`, and atomic truth values given by `mansfieldL`.
- `InfinitaryLogic.natBinLtStructure`, `InfinitaryLogic.natBinGtStructure`, `InfinitaryLogic.natBinOrderConsistencyProperty`, `InfinitaryLogic.natBinRelZeroOne`: concrete binary-order consistency property and ground sentence witnessing intermediate Boolean truth values.

**Main results**

- `InfinitaryLogic.regCond_ne_bot`, `InfinitaryLogic.regCond_mono`, `InfinitaryLogic.regCond_inf_eq_iSup`: basic order and binary-meet identities for regular open neighborhoods.
- `InfinitaryLogic.regCond_le_mansfieldL`, `InfinitaryLogic.mansfieldL_inf`, `InfinitaryLogic.iInf_finset_mansfieldL_eq_iSup`: meet formulas for `mansfieldL`.
- `InfinitaryLogic.mansfield_claim1`: Mansfield's dense-extension inequality.
- `InfinitaryLogic.mansfieldL_equal_refl`, `InfinitaryLogic.mansfieldL_equal_symm`, `InfinitaryLogic.mansfieldL_equal_trans`, `InfinitaryLogic.mansfieldL_rel_congr`: Boolean equivalence and relation congruence laws justifying `mansfieldModel`.
- `InfinitaryLogic.mansfield_claim2`: Mansfield's fundamental valuation inequality `mansfieldL S φ ≤ (mansfieldModel S hL).evalSentence φ`, proved by well-founded negation-rank induction.
- `InfinitaryLogic.nontrivial_Iic_regCond`, `InfinitaryLogic.restrictIic_mansfieldModel_evalSentence_eq_top`, `InfinitaryLogic.reduct_restrictIic_mansfieldModel_evalSentence_eq_top`, `InfinitaryLogic.mansfield_model_existence`, `InfinitaryLogic.isBVSatisfiable_of_consistencyProperty`: Mansfield's Model Existence Theorem and Boolean satisfiability for every member of a consistency property.
- `InfinitaryLogic.mansfieldModel_natBinOrder_lt_intermediate`, `InfinitaryLogic.mansfield_model_existence_natBinOrder`: non-vacuity witnesses exhibiting strictly intermediate truth values and satisfaction of an $\mathrm{L}_{\omega_1\omega}$ theory.

**Sources**: [Mansfield 1972](https://doi.org/10.2307/2272542), *The completeness theorem for infinitary logic*; [Keisler 1971](https://doi.org/10.1016/s0049-237x(08)x7034-x), *Model Theory For Infinitary Logic*; [Bell 2005](https://doi.org/10.1093/acprof:oso/9780198568520.001.0001), *Set Theory*


### Universe Lifting, Partitions of Unity, and the Mixing Completion of Boolean-Valued Models

`PaperLib.ModelTheory.Infinitary.BooleanValued.MixingCompletion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Infinitary/BooleanValued/MixingCompletion.lean) · 68 public theorems · 16 definitions · 1,313 lines

This module develops universe lifting for Tarski and Boolean-valued structures, Boolean partitions of unity with finite refinements, and the mixing completion (sheafification) of Boolean-valued models over relational $\omega$-signatures:

1. **Universe lifting (`TarskiStructure.uliftM`, `BVStructure.uliftB`, `BVStructure.uliftM`, `BVStructure.ulift`)**: lifting `B` along `ULift.{v'}` and `M` along `ULift.{w'}` preserves formula/sentence evaluation, `HasMixing`, `IsFullFor`, and `IsFull`, yielding universe transport for `IsWeaklyBVSatisfiable`, `IsBVSatisfiable`, `IsShSatisfiable`, `IsTarskiSatisfiable`, `ModelsBVM`, `ModelsSh`, `EquivBVM`, and `EquivSh`.
2. **Partitions of unity (`PartitionOfUnity`)**: pairwise disjoint subsets `parts : Set B` of nonzero elements with `sSup parts = ⊤`, including `PartitionOfUnity.top`, binary and finite refinements (`PartitionOfUnity.refine`, `PartitionOfUnity.refineFin`), and partition distributivity `⨆ a : P.parts, (a : B) ⊓ f a = ⨅ a : P.parts, (a : B) ⇨ f a`.
3. **Mixing completion (`MixElem`, `BVStructure.MixCompletion`)**: for `hL : L.IsOmegaSig` and `ℳ : BVStructure L B M`, `BVStructure.MixCompletion hL ℳ` on `MixElem B M` satisfies `HasMixing` (hence `IsFull`), embeds `M` via `BVStructure.MixCompletion.of ℳ`, and preserves truth values of all $\mathrm{L}_{\infty\omega}$-formulas and sentences (`MixCompletion.eval_of`, `MixCompletion.evalSentence_eq`).
4. **Concrete separating witness**: `twoCoordNonMixingBV` over `natBinRelSig` valued in `Fin 2 → Bool` fails `HasMixing`, while its `MixCompletion` satisfies `HasMixing` and preserves all $\mathrm{L}_{\infty\omega}$-sentence truth values.
5. **Open non-mixing conjecture (`NonMixingSatisfiableTheoryConjecture`)**: canonical `Prop` asserting the existence of a relational $\omega$-signature `L` and a Boolean-satisfiable $\mathrm{L}_{\infty\infty}$-theory `T` that admits no mixing model, together with `NonMixingSatisfiableTheoryConjecture.exists_not_isInLInfOmega` showing any witness must leave $\mathrm{L}_{\infty\omega}$.

**Main declarations**

- `InfinitaryLogic.instBooleanAlgebraULift`, `InfinitaryLogic.instCompleteBooleanAlgebraULift`
- `InfinitaryLogic.TarskiStructure.uliftM`, `InfinitaryLogic.BVStructure.uliftB`, `InfinitaryLogic.BVStructure.uliftM`, `InfinitaryLogic.BVStructure.ulift`
- `InfinitaryLogic.IsWeaklyBVSatisfiable.ulift`, `InfinitaryLogic.IsBVSatisfiable.ulift`, `InfinitaryLogic.IsShSatisfiable.ulift`, `InfinitaryLogic.IsTarskiSatisfiable.ulift`, `InfinitaryLogic.ModelsBVM.of_ulift`, `InfinitaryLogic.ModelsSh.of_ulift`
- `InfinitaryLogic.PartitionOfUnity`, `InfinitaryLogic.PartitionOfUnity.top`, `InfinitaryLogic.PartitionOfUnity.refine`, `InfinitaryLogic.PartitionOfUnity.refineFin`, `InfinitaryLogic.PartitionOfUnity.iSup_inf_eq_iInf_himp`
- `InfinitaryLogic.MixElem`, `InfinitaryLogic.BVStructure.MixCompletion`, `InfinitaryLogic.BVStructure.MixCompletion.of`, `InfinitaryLogic.BVStructure.MixCompletion.hasMixing`, `InfinitaryLogic.BVStructure.MixCompletion.eval_of`, `InfinitaryLogic.BVStructure.MixCompletion.evalSentence_eq`
- `InfinitaryLogic.IsBVSatisfiable.isShSatisfiable_of_isOmegaSig`, `InfinitaryLogic.modelsBVM_iff_modelsSh_of_isOmegaSig`
- `InfinitaryLogic.twoCoordNonMixingBV`, `InfinitaryLogic.not_hasMixing_twoCoordNonMixingBV`, `InfinitaryLogic.hasMixing_mixCompletion_twoCoordNonMixingBV`
- `InfinitaryLogic.NonMixingSatisfiableTheoryConjecture`, `InfinitaryLogic.nonMixingSatisfiableTheoryConjecture_def`, `InfinitaryLogic.nonMixingSatisfiableTheoryConjecture_iff`, `InfinitaryLogic.NonMixingSatisfiableTheoryConjecture.exists_not_isInLInfOmega`

**Sources**: [Bell 2005](https://doi.org/10.1093/acprof:oso/9780198568520.001.0001), *Set Theory*; [Fourman & Scott 1979](https://doi.org/10.1007/bfb0061824), *Sheaves and logic*; [Fourman, Mulvey & Scott 1979](https://doi.org/10.1007/bfb0061811), *Applications of Sheaves*; [Santiago & Viale 2023](https://doi.org/10.1016/j.apal.2023.103333), *Boolean valued semantics for infinitary logics*


### Boolean-Valued Models for Infinitary Logics, Mixing, Fullness, and Łoś's Theorem

`PaperLib.ModelTheory.Infinitary.BooleanValued.Semantics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Infinitary/BooleanValued/Semantics.lean) · 77 public theorems · 29 definitions · 1,314 lines

This module develops Boolean-valued semantics for the infinitary logics $\mathrm{L}_{\kappa\lambda}$ and $\mathrm{L}_{\infty\infty}$ over relational $\lambda$-signatures:

- **Boolean-valued structures (`BVStructure`)**: a nonempty carrier `M`, Boolean equality `eqVal : M → M → B` satisfying reflexivity, symmetry, and transitivity, relation interpretations `relVal R : (L.arity R → M) → B` satisfying infinitary substitution invariance, and constant interpretations `constVal : L.Const → M`. Includes the two-valued (`Bool`) and `Set PUnit` Tarski specializations (`TarskiStructure`, `TarskiStructure.toBVStructure`, `TarskiStructure.toTwoValuedBV`), reducts along signature morphisms (`BVStructure.reduct`), constant expansions (`BVStructure.expandConstants`), and principal-interval relativizations `BVStructure.restrictIic` to `Set.Iic a`.
- **Boolean evaluation (`BVStructure.eval`, `BVStructure.evalSentence`)**: recursive truth values in a complete Boolean algebra `B`, substitution and renaming laws, signature-morphism invariance (`BVStructure.eval_reduct`), and equivalence of `φ.neg` and `φ.moveNegInside`.
- **Substitution invariance for all $\mathrm{L}_{\infty\infty}$ formulas (`BVStructure.eval_eq_congr_le`)**: proving that infinitary equality congruence lifts from atomic relations to arbitrary $\mathrm{L}_{\infty\infty}$ formulas.
- **Mixing property and existential fullness (`BVStructure.HasMixing`, `BVStructure.IsFull`, `BVStructure.HasMixing.isFull`)**: every Boolean-valued model over a complete Boolean algebra with the mixing property is full for $\mathrm{L}_{\infty\infty}$.
- **Filter quotients and Łoś's theorem (`BVStructure.quotient`, `BVStructure.los_iff`)**: for a `< λ`-complete filter `F`, the quotient structure `M / F` is a well-defined Tarski structure; when `M` is full for $\mathrm{L}_{\kappa\lambda}$ and `U` is a `< max κ λ`-complete ultrafilter, `M / U ⊨ φ([τ]_U) ↔ ⟦φ(τ)⟧ ∈ U`.
- **Boolean satisfiability and semantic entailment (`IsWeaklyBVSatisfiable`, `IsBVSatisfiable`, `IsShSatisfiable`, `IsTarskiSatisfiable`, `ModelsBVM`, `ModelsSh`)**: weak Boolean satisfiability, Boolean satisfiability, mixing Boolean satisfiability, semantic consequence over all Boolean-valued models ($\models_{\mathrm{BVM}}$) and over mixing models ($\models_{\mathrm{Sh}}$).

**Main declarations**

- `InfinitaryLogic.BVStructure`, `InfinitaryLogic.TarskiStructure`, `InfinitaryLogic.TarskiStructure.toBVStructure`, `InfinitaryLogic.BVStructure.reduct`, `InfinitaryLogic.BVStructure.expandConstants`, `InfinitaryLogic.BVStructure.restrictIic`
- `InfinitaryLogic.BVStructure.evalTerm`, `InfinitaryLogic.BVStructure.eval`, `InfinitaryLogic.BVStructure.evalSentence`, `InfinitaryLogic.BVStructure.eval_moveNegInside`, `InfinitaryLogic.BVStructure.eval_subst`, `InfinitaryLogic.BVStructure.eval_reduct`
- `InfinitaryLogic.BVStructure.eval_eq_congr_le`, `InfinitaryLogic.BVStructure.eval_eq_congr_inf`
- `InfinitaryLogic.BVStructure.HasMixing`, `InfinitaryLogic.BVStructure.IsFullFor`, `InfinitaryLogic.BVStructure.IsFull`, `InfinitaryLogic.BVStructure.HasMixing.isFull`, `InfinitaryLogic.BVStructure.HasMixing.restrictIic`
- `InfinitaryLogic.BVStructure.quotient`, `InfinitaryLogic.BVStructure.los_iff`
- `InfinitaryLogic.IsWeaklyBVSatisfiable`, `InfinitaryLogic.IsBVSatisfiable`, `InfinitaryLogic.IsShSatisfiable`, `InfinitaryLogic.IsTarskiSatisfiable`, `InfinitaryLogic.ModelsBVM`, `InfinitaryLogic.ModelsSh`, `InfinitaryLogic.EquivBVM`, `InfinitaryLogic.EquivSh`

**Sources**: [Bell 2005](https://doi.org/10.1093/acprof:oso/9780198568520.001.0001), *Set Theory*; [Rasiowa & Sikorski 1963](https://openalex.org/W1480405493), *The mathematics of metamathematics*; [Fourman & Scott 1979](https://doi.org/10.1007/bfb0061824), *Sheaves and logic*


### Gentzen Sequent Calculus for Infinitary Logic $\mathrm{L}_{\infty\infty}$ and Boolean Soundness

`PaperLib.ModelTheory.Infinitary.BooleanValued.Sequent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Infinitary/BooleanValued/Sequent.lean) · 18 public theorems · 1 definitions · 915 lines

This module formalizes the infinitary Gentzen sequent calculus $\Gamma \vdash \Delta$ for $\mathrm{L}_{\infty\infty}$ over arbitrary relational signatures, proves unconditional Boolean-valued soundness (`SequentDerivable.sound_bvm`), and establishes derived proof-theoretic rules needed for the Boolean Completeness Theorem:

- **Gentzen sequent calculus (`SequentDerivable`)**: Axiom, Cut, Substitution, Weakening, Left/Right Negation, Left/Right Conjunction, Left/Right Disjunction, Left/Right Universal and Existential Quantification, Equality Reflexivity, Symmetry, and Infinitary Substitution.
- **Unconditional Boolean-valued soundness (`sound_bvm`, `sound_sentence`, `sound_sh`)**: every derivable sequent holds in every Boolean-valued model over every complete Boolean algebra.
- **Derived rules**: generalized monotonicity (`mono`), contradiction on the left (`contradiction_left`), same-context cut (`cut_same`), moving negation inside on the left (`neg_left_of_moveNegInside_left`), single-conjunct elimination (`conjL_of_mem`), equality symmetry/reflexivity/substitution on the left (`eqSymm_left`, `eqRefl_left`, `eqSubst_left_one`), functoriality along signature morphisms (`mapHom`), constant-to-variable abstraction (`abstractExtraConsts`), and fresh-constant quantifier elimination/introduction (`exL_of_fresh_consts`, `allR_of_fresh_consts`).

**Main declarations**

- `InfinitaryLogic.SequentDerivable`
- `InfinitaryLogic.SequentDerivable.sound_bvm`, `InfinitaryLogic.SequentDerivable.sound_sentence`, `InfinitaryLogic.SequentDerivable.sound_sh`
- `InfinitaryLogic.SequentDerivable.mono`, `InfinitaryLogic.SequentDerivable.ax_of_mem`, `InfinitaryLogic.SequentDerivable.contradiction_left`, `InfinitaryLogic.SequentDerivable.cut_same`, `InfinitaryLogic.SequentDerivable.neg_left_of_moveNegInside_left`, `InfinitaryLogic.SequentDerivable.conjL_of_mem`, `InfinitaryLogic.SequentDerivable.eqSymm_left`, `InfinitaryLogic.SequentDerivable.eqRefl_left`, `InfinitaryLogic.SequentDerivable.eqSubst_left_one`, `InfinitaryLogic.SequentDerivable.mapHom`, `InfinitaryLogic.SequentDerivable.abstractExtraConsts`, `InfinitaryLogic.SequentDerivable.exL_of_fresh_consts`, `InfinitaryLogic.SequentDerivable.allR_of_fresh_consts`

**Sources**: [Karp 1964](https://doi.org/10.1016/s0049-237x(08)x7021-1), *Languages with Expressions of Infinite Length*; [Mansfield 1972](https://doi.org/10.2307/2272542), *The completeness theorem for infinitary logic*; [Keisler 1971](https://doi.org/10.1016/s0049-237x(08)x7034-x), *Model Theory For Infinitary Logic*


### Relational $\lambda$-Signatures and Core Syntax of Infinitary Logics $\mathrm{L}_{\kappa\lambda}$

`PaperLib.ModelTheory.Infinitary.BooleanValued.Syntax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Infinitary/BooleanValued/Syntax.lean) · 133 public theorems · 48 definitions · 1,035 lines

This module defines the core syntax of general infinitary logics $\mathrm{L}_{\kappa\lambda}$ (including $\mathrm{L}_{\infty\omega}$ and $\mathrm{L}_{\infty\infty}$) over relational $\lambda$-signatures carrying arbitrary relation arities and constant symbols:

- **Relational signatures and morphisms** (`RelSignature`, `RelSignature.IsLambdaSig`, `RelSignature.IsOmegaSig`, `RelSignature.Hom`, `RelSignature.withConstants`, `RelSignature.withRel`, `RelSignature.ofFirstOrder`).
- **Terms and infinitary formulas** (`InfTerm`, `InfFormula`, `InfSentence`): terms built from variables and constants; infinitary formulas built from equality, relational atoms, negation, arbitrary `Type u`-indexed conjunctions and disjunctions, and simultaneous universal and existential quantification over arbitrary `Type u`-indexed variable blocks `B`.
- **Size classes and atomic predicates** (`InfFormula.IsInL`, `InfFormula.IsInLInfOmega`, `InfFormula.IsAtomic`, `InfFormula.IsConjNegAtomic`).
- **Capture-avoiding substitution, renaming, instantiation, and signature morphisms** (`InfFormula.subst`, `InfFormula.mapVar`, `InfFormula.inst`, `InfFormula.instConsts`, `InfFormula.mapHom`).

**Main declarations**

- `InfinitaryLogic.RelSignature`, `InfinitaryLogic.RelSignature.IsLambdaSig`, `InfinitaryLogic.RelSignature.IsOmegaSig`, `InfinitaryLogic.RelSignature.withConstants`, `InfinitaryLogic.RelSignature.withRel`, `InfinitaryLogic.RelSignature.ofFirstOrder`, `InfinitaryLogic.RelSignature.Hom`
- `InfinitaryLogic.InfTerm`, `InfinitaryLogic.InfFormula`, `InfinitaryLogic.InfSentence`
- `InfinitaryLogic.InfFormula.verum`, `InfinitaryLogic.InfFormula.falsum`, `InfinitaryLogic.InfFormula.and`, `InfinitaryLogic.InfFormula.or`, `InfinitaryLogic.InfFormula.imp`, `InfinitaryLogic.InfFormula.iff`, `InfinitaryLogic.InfFormula.conjList`, `InfinitaryLogic.InfFormula.disjList`
- `InfinitaryLogic.InfFormula.IsInL`, `InfinitaryLogic.InfFormula.IsInLInfOmega`, `InfinitaryLogic.InfFormula.IsAtomic`, `InfinitaryLogic.InfFormula.IsConjNegAtomic`
- `InfinitaryLogic.InfFormula.subst`, `InfinitaryLogic.InfFormula.mapVar`, `InfinitaryLogic.InfFormula.inst`, `InfinitaryLogic.InfFormula.instConsts`, `InfinitaryLogic.InfFormula.mapHom`

**Sources**: [Karp 1964](https://doi.org/10.1016/s0049-237x(08)x7021-1), *Languages with Expressions of Infinite Length*; [Keisler 1971](https://doi.org/10.1016/s0049-237x(08)x7034-x), *Model Theory For Infinitary Logic*; [Väänänen 2011](https://doi.org/10.1017/cbo9780511974885), *Models and Games*


### Lattice Algebra, Subset Closure, and Disjunction Enlargements of Consistency Properties

`PaperLib.ModelTheory.Infinitary.ConsistencyProperty` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Infinitary/ConsistencyProperty.lean) · 57 public theorems · 7 definitions · 730 lines

This module develops the order and complete lattice algebra, subset closure operator, and disjunction enlargements of Makkai–Keisler consistency properties (`FirstOrder.Language.ConsistencyProperty`) over `L[[ℕ]]`:

- **`SetLike` and constructive `CompleteLattice`**: `ConsistencyProperty L` is ordered by member inclusion (`SetLike`), closed under `⊥`, binary unions (`⊔`), and arbitrary unions (`sSup`), with top `⊤ = sSup Set.univ` and interior meets `sInf` and `⊓`. On the nontrivial carrier `Fin 2` over `Language.empty`, `finTwoLeftEnum`, `finTwoRightEnum`, and `finTwoSepSentence` witness `((C₁ ⊓ C₂ : ConsistencyProperty _) : Set _) ⊂ (C₁ : Set _) ∩ (C₂ : Set _)` and that `(C₁ : Set _) ∩ (C₂ : Set _)` is not a consistency property (`finTwo_inf_sets_ssubset_inter`, `exists_nontrivial_inf_sets_ssubset_inter`).
- **Subset closure and lattice permanence**: `IsSubsetClosed`, the downward hull `downClosure`, the bundled `ClosureOperator` `downClosureOperator`, and permanence of `IsSubsetClosed` under all lattice operations and `ofModel`.
- **Disjunction enlargements**: `adjoinDisjunctions` enlarges every member of `C` by a theory `D` of countable disjunctions decidable in `C`, producing non-subset-closed consistency properties whenever `C` and `D` are nonempty (`not_isSubsetClosed_adjoinDisjunctions`).

**Main definitions**

- `PaperLib.FirstOrder.Language.ConsistencyProperty.instSetLike`, `PaperLib.FirstOrder.Language.ConsistencyProperty.instPartialOrder`, `PaperLib.FirstOrder.Language.ConsistencyProperty.instBot`, `PaperLib.FirstOrder.Language.ConsistencyProperty.instSupSet`, `PaperLib.FirstOrder.Language.ConsistencyProperty.instTop`, `PaperLib.FirstOrder.Language.ConsistencyProperty.instInfSet`, `PaperLib.FirstOrder.Language.ConsistencyProperty.instCompleteLattice`
- `PaperLib.FirstOrder.Language.ConsistencyProperty.finTwoLeftEnum`, `PaperLib.FirstOrder.Language.ConsistencyProperty.finTwoRightEnum`, `PaperLib.FirstOrder.Language.ConsistencyProperty.finTwoSepSentence`
- `PaperLib.FirstOrder.Language.ConsistencyProperty.IsSubsetClosed`, `PaperLib.FirstOrder.Language.ConsistencyProperty.downClosure`, `PaperLib.FirstOrder.Language.ConsistencyProperty.downClosureOperator`
- `PaperLib.FirstOrder.Language.ConsistencyProperty.adjoinDisjunctions`

**Main results**

- `PaperLib.FirstOrder.Language.ConsistencyProperty.coe_sInf_subset_biInter`, `PaperLib.FirstOrder.Language.ConsistencyProperty.coe_inf_subset_inter`
- `PaperLib.FirstOrder.Language.ConsistencyProperty.finTwoLeftEnum_surjective`, `PaperLib.FirstOrder.Language.ConsistencyProperty.finTwoRightEnum_surjective`, `PaperLib.FirstOrder.Language.ConsistencyProperty.finTwo_inf_sets_ssubset_inter`, `PaperLib.FirstOrder.Language.ConsistencyProperty.exists_nontrivial_inf_sets_ssubset_inter`
- `PaperLib.FirstOrder.Language.ConsistencyProperty.downClosure_le_iff`, `PaperLib.FirstOrder.Language.ConsistencyProperty.downClosure_eq_self_iff`, `PaperLib.FirstOrder.Language.ConsistencyProperty.isSubsetClosed_ofModel`
- `PaperLib.FirstOrder.Language.ConsistencyProperty.not_isSubsetClosed_adjoinDisjunctions`

**Literature-linked results**

- *theorem, exact match* — Complete lattice on ConsistencyProperty, subset-closure operator, and Keisler disjunction enlargement. (3 declarations; Keisler 1971; Makkai 1969)
- *theorem, exact match* — Strict inclusion of lattice meet inside set intersection for consistency properties and permanence of subset closure. (2 declarations; Keisler 1971; Makkai 1969)

**Sources**: [Keisler 1971](https://doi.org/10.1016/s0049-237x(08)x7034-x), *Model Theory For Infinitary Logic*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Makkai 1969](https://doi.org/10.2307/2270908), *On the model theory of denumerably long formulas with finite strings of quantifiers*


### Closure Operators, Order Isomorphisms, and Lattice Separations for Infinitary Fragments

`PaperLib.ModelTheory.Infinitary.FragmentLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Infinitary/FragmentLattice.lean) · 35 public theorems · 4 definitions · 585 lines

This module develops Kuratowski–Moore closure operators for negation-closed and formation-closed fragments of `L_{ω₁ω}`, order-isomorphic transport of fragments along first-order language equivalences `L ≃ᴸ L'`, signature countability extraction for countable formation-closed fragments, and strict separations in the complete lattice `Fragment L`, proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.FirstOrder.Language.Fragment.negationClosureOperator`: bundled `ClosureOperator` on sets of arity-tagged `L_{ω₁ω}` formulas whose closed sets are underlying sets of negation-closed fragments.
- `PaperLib.FirstOrder.Language.Fragment.formationClosureOperator`: bundled `ClosureOperator` on sets of arity-tagged `L_{ω₁ω}` formulas whose closed sets are underlying sets of formation-closed fragments.
- `PaperLib.FirstOrder.Language.LEquiv.onFragment`: order isomorphism `Fragment L ≃o Fragment L'` induced by a first-order language equivalence `e : L ≃ᴸ L'`.

**Main results**

- `PaperLib.FirstOrder.Language.Fragment.negationClosure_idem`, `PaperLib.FirstOrder.Language.Fragment.negationClosure_sInf_eq`, `PaperLib.FirstOrder.Language.Fragment.formationClosure_isNegationClosed`, `PaperLib.FirstOrder.Language.Fragment.formationClosure_idem`, `PaperLib.FirstOrder.Language.Fragment.formationClosure_sInf_eq`, `PaperLib.FirstOrder.Language.Fragment.negationClosureOperator_subset_formationClosureOperator`: idempotence, Moore infimum characterizations, and comparison of the negation and formation closure operators.
- `PaperLib.FirstOrder.Language.Fragment.FormationClosed.countable_symbols`: every countable formation-closed fragment forces the full symbol type `L.Symbols` to be countable.
- `PaperLib.FirstOrder.Language.LEquiv.isAtomic_onBoundedFormulaInf`, `PaperLib.FirstOrder.Language.LEquiv.onFragment_negationClosed_iff`, `PaperLib.FirstOrder.Language.LEquiv.onFragment_formationClosed_iff`, `PaperLib.FirstOrder.Language.LEquiv.onFragment_generated`, `PaperLib.FirstOrder.Language.LEquiv.onFragment_negationClosure`, `PaperLib.FirstOrder.Language.LEquiv.onFragment_formationClosure`, `PaperLib.FirstOrder.Language.LEquiv.onFragment_firstOrder`: preservation of atomicity, negation-closedness, formation-closedness, closure operators, and the finitary image fragment along `L ≃ᴸ L'`.
- `PaperLib.FirstOrder.Language.Fragment.firstOrder_lt_top`, `PaperLib.FirstOrder.Language.Fragment.not_countable_top`, `PaperLib.FirstOrder.Language.Fragment.not_formationClosed_bot`, `PaperLib.FirstOrder.Language.Fragment.not_negationClosed_generated_falsum`, `PaperLib.FirstOrder.Language.Fragment.generated_falsum_lt_negationClosure`: strict lattice and countability separations among `⊥`, generated fragments, negation-closed fragments, `Fragment.firstOrder L`, and `⊤`.

**Literature-linked results**

- *theorem, close match* — Establishes Moore infimum characterizations, countable-signature extraction, and strict separations in the complete lattice of L_{ω₁ω} fragments. (5 declarations; Barwise 1975)

**Sources**: [Keisler 1971](https://doi.org/10.1016/s0049-237x(08)x7034-x), *Model Theory For Infinitary Logic*; [Barwise 1975](https://doi.org/10.1007/978-3-662-11035-5), *Admissible Sets and Structures*


### Derived Rules, Greatest-Element Semantic Duality, and Term-Model Reconstruction

`PaperLib.ModelTheory.Infinitary.HenkinDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Infinitary/HenkinDuality.lean) · 49 public theorems · 3 definitions · 621 lines

This module establishes the derived connective and quantifier decomposition rules for consistency properties (`FirstOrder.Language.ConsistencyProperty`) and Henkin-complete theories (`FirstOrder.Language.ConsistencyProperty.HenkinComplete`), characterizes membership in the greatest consistency property `⊤` over countable languages, and constructs over arbitrary languages the canonical `L[[ℕ]]`-isomorphism between any Henkin-named structure and the quotient term model of its full `L_{ω₁ω}` theory:

- **Derived connective and quantifier rules**: decomposition laws for `⊤`, `⊓`, `⊔`, `BoundedFormulaInf.iff`, `BoundedFormulaInf.ex`, and `not_not` in arbitrary consistency properties, subset-closed consistency properties, and `HenkinComplete` theories.
- **Semantic duality of `⊤`**: over a language `L` with countably many function and relation symbols, a countable theory `s : L[[ℕ]].Theoryω` belongs to `⊤` if and only if it belongs to some consistency property, if and only if it has a countable nonempty Henkin-named `L[[ℕ]]`-model in `Type w`, if and only if it has a Henkin-named `L[[ℕ]]`-model in `Type w` (`mem_top_tfae`).
- **Canonical `TermModel` reconstruction over arbitrary languages**: for any `L[[ℕ]]`-structure `M` (with no countability hypotheses on `L`) whose elements are all named by Henkin constants, `henkinTheory M` is `HenkinComplete` (`henkinComplete_henkinTheory`) and admits a unique `L[[ℕ]]`-isomorphism `(henkinComplete_henkinTheory hM).TermModel ≃[L[[ℕ]]] M` (`termModelEquivOfSurjective`, `eq_termModelEquivOfSurjective`).
- **Separation witnesses on `ℤ`**: concrete `[Nontrivial]` countable theories `{¬(c_0 = c_1)} ∈ ⊤` (`model_intHenkinEnum_not_equal_con_zero_one`, `not_equal_con_zero_one_mem_top`) and `{¬(c = c)} ∉ ⊤` (`not_equal_con_self_notMem_top`), together with subset-closed and non-subset-closed consistency properties (`exists_nontrivial_countable_mem_top_and_notMem_top`).

**Main definitions**

- `PaperLib.FirstOrder.Language.ConsistencyProperty.henkinTheory`
- `PaperLib.FirstOrder.Language.ConsistencyProperty.termModelEquivOfSurjective`
- `PaperLib.FirstOrder.Language.ConsistencyProperty.intHenkinEnum`

**Main results**

- `PaperLib.FirstOrder.Language.ConsistencyProperty.IsSubsetClosed.iff_cases`, `PaperLib.FirstOrder.Language.ConsistencyProperty.IsSubsetClosed.not_iff`, `PaperLib.FirstOrder.Language.ConsistencyProperty.IsSubsetClosed.ex`
- `PaperLib.FirstOrder.Language.ConsistencyProperty.HenkinComplete.not_not`, `PaperLib.FirstOrder.Language.ConsistencyProperty.HenkinComplete.iff_cases`, `PaperLib.FirstOrder.Language.ConsistencyProperty.HenkinComplete.ex`
- `PaperLib.FirstOrder.Language.ConsistencyProperty.mem_top_of_model`, `PaperLib.FirstOrder.Language.ConsistencyProperty.mem_top_iff_exists_countable_henkin_model`, `PaperLib.FirstOrder.Language.ConsistencyProperty.mem_top_iff_exists_henkin_model`, `PaperLib.FirstOrder.Language.ConsistencyProperty.mem_top_tfae`
- `PaperLib.FirstOrder.Language.ConsistencyProperty.henkinComplete_henkinTheory`, `PaperLib.FirstOrder.Language.ConsistencyProperty.eq_termModelEquivOfSurjective`
- `PaperLib.FirstOrder.Language.ConsistencyProperty.intHenkinEnum_surjective`, `PaperLib.FirstOrder.Language.ConsistencyProperty.model_intHenkinEnum_not_equal_con_zero_one`, `PaperLib.FirstOrder.Language.ConsistencyProperty.not_equal_con_zero_one_mem_top`, `PaperLib.FirstOrder.Language.ConsistencyProperty.not_equal_con_self_notMem_top`, and `exists_nontrivial_countable_mem_top_and_notMem_top` in `PaperLib.FirstOrder.Language.ConsistencyProperty`

**Literature-linked results**

- *theorem, exact match* — Full L_{omega_1,omega} theory of a Henkin-named model and canonical term-model quotient isomorphism. (2 declarations; Henkin 1949; Keisler 1971)
- *theorem, exact match* — Semantic characterization of membership in the greatest consistency property top (Makkai-Keisler Model Existence Theorem). (4 declarations; Keisler 1971; Makkai 1969; Henkin 1949)

**Sources**: [Keisler 1971](https://doi.org/10.1016/s0049-237x(08)x7034-x), *Model Theory For Infinitary Logic*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Henkin 1949](https://doi.org/10.2307/2267044), *The completeness of the first-order functional calculus*; [Makkai 1969](https://doi.org/10.2307/2270908), *On the model theory of denumerably long formulas with finite strings of quantifiers*


### Signature Transport and Back-and-Forth Invariance Along Language Equivalences

`PaperLib.ModelTheory.Infinitary.LanguageEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Infinitary/LanguageEquivalence.lean) · 16 public theorems · 10 definitions · 621 lines

This module establishes signature, theory, semantic, and back-and-forth invariance across first-order language equivalences `e : L ≃ᴸ L'` under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`). It constructs the induced equivalences on function symbols, relation symbols, total symbol types, first-order theories, `L_{ω₁ω}` sentence sets, and structure isomorphisms to `e.toLHom.reduct`, and proves invariance of atomic types, ordinal back-and-forth equivalence (`TauCeti.BFEquiv`), potential isomorphism (`TauCeti.PotentialIso`), infinitary sentence equivalence (`TauCeti.InfEquivAt`, `TauCeti.InfEquivW`), and Karp's theorem.

**Main definitions**

- `PaperLib.FirstOrder.Language.LEquiv.onFunctionEquiv`, `PaperLib.FirstOrder.Language.LEquiv.onRelationEquiv`, `PaperLib.FirstOrder.Language.LEquiv.onSymbolsEquiv`: arity-preserving bijections on function symbols, relation symbols, and full symbol sets induced by `e : L ≃ᴸ L'`.
- `PaperLib.FirstOrder.Language.LEquiv.onTheoryEquiv`, `PaperLib.FirstOrder.Language.LEquiv.onSentenceSet`: bijections on first-order theories and `L_{ω₁ω}` sentence sets induced by `e : L ≃ᴸ L'`.
- `PaperLib.FirstOrder.Language.LEquiv.reductEquiv`: bijection between `L'`-isomorphisms `M ≃[L'] N` and `L`-isomorphisms between `e.toLHom.reduct M` and `e.toLHom.reduct N`.

**Main results**

- `PaperLib.FirstOrder.Language.LEquiv.lift_card_eq`, `PaperLib.FirstOrder.Language.LEquiv.realize_onBoundedFormulaInf_reduct`, `PaperLib.FirstOrder.Language.LEquiv.onSentenceSet_realize_reduct`: cardinal equality of equivalent signatures and reduct preservation of infinitary formula and sentence-set realization.
- `PaperLib.FirstOrder.Language.LEquiv.isRelational`, `PaperLib.FirstOrder.Language.LEquiv.sameAtomicType_reduct_iff`, `PaperLib.FirstOrder.Language.LEquiv.bfEquiv_reduct_iff`, `PaperLib.FirstOrder.Language.LEquiv.bfEquiv_omega0_reduct_iff`: invariance of relationality, atomic types, and transfinite back-and-forth equivalence under passage to `e.toLHom.reduct`.
- `PaperLib.FirstOrder.Language.LEquiv.potentialIso_reduct_iff`, `PaperLib.FirstOrder.Language.LEquiv.reduct_countable_potentialIso_iff_iso`, `PaperLib.FirstOrder.Language.LEquiv.infEquivAt_reduct_iff`, `PaperLib.FirstOrder.Language.LEquiv.infEquivW_reduct_iff`, `PaperLib.FirstOrder.Language.LEquiv.reduct_potentialIso_iff_infEquivAt`, `PaperLib.FirstOrder.Language.LEquiv.reduct_potentialIso_iff_infEquivW`, `PaperLib.FirstOrder.Language.LEquiv.reduct_countable_infEquivAt_nat_iff_iso`: invariance of potential isomorphism, infinitary equivalence, and Karp's theorem across `e : L ≃ᴸ L'`.

**Literature-linked results**

- *theorem, close match* — Establishes invariance of ordinal back-and-forth equivalence, potential isomorphism, infinitary sentence equivalence, and Karp's theorem under first-order language equivalences. (5 declarations; Karp 2014)

**Sources**: [Keisler 1971](https://doi.org/10.1016/s0049-237x(08)x7034-x), *Model Theory For Infinitary Logic*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Karp 2014](https://doi.org/10.1016/b978-0-7204-2233-7.50043-5), *Finite-Quantifier Equivalence*


### López–Escobar's Invariant Borel Definability Theorem for `L_{ω₁ω}`

`PaperLib.ModelTheory.Infinitary.LopezEscobar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Infinitary/LopezEscobar.lean) · 36 public theorems · 8 definitions · 846 lines

This module proves López–Escobar's invariant Borel definability theorem connecting the boldface Borel hierarchy $(\boldsymbol{\Sigma}^0_\alpha, \boldsymbol{\Pi}^0_\alpha)$ on the Polish logic space `TauCeti.RelationalConfiguration L ℕ` of countable relational structures to the infinitary Borel / Lévy syntactic hierarchy $(\Sigma_\alpha^{\mathrm{inf}}, \Pi_\alpha^{\mathrm{inf}})$ of $\mathcal{L}_{\omega_1\omega}$ across all countable ordinals $1 \le \alpha < \omega_1$:

1. **Borel complexity of formula evaluation and model classes**: in any relational language with countably many relation symbols of each arity, evaluating a $\Sigma_\alpha^{\mathrm{inf}}$ (resp. $\Pi_\alpha^{\mathrm{inf}}$) formula at any tuple on a countable carrier produces a $\boldsymbol{\Sigma}^0_\alpha$ (resp. $\boldsymbol{\Pi}^0_\alpha$) set of configurations, and model classes `modelsOf σ` of sentences are isomorphism-invariant.
2. **Level-by-level definability of Vaught transforms**: using the quantifier-free pairwise distinctness formula `pairwiseDistinctQF` / `pairwiseDistinctω`, open-set cylinder decomposition into quantifier-free finitary evaluation sets, and Baire localization of Vaught transforms, for every $1 \le \alpha < \omega_1$, $B \in \boldsymbol{\Sigma}^0_\alpha$ (resp. $C \in \boldsymbol{\Pi}^0_\alpha$), and $k \in \mathbb{N}$, there exists a $k$-ary $\Sigma_\alpha^{\mathrm{inf}}$ (resp. $\Pi_\alpha^{\mathrm{inf}}$) formula defining `vaughtDelta u B` (resp. `vaughtStar u C`) simultaneously for all injective `u : Fin k → ℕ`.
3. **Level-by-level and full Borel López–Escobar equivalences**: a subset of `RelationalConfiguration L ℕ` is isomorphism-invariant (or `Equiv.Perm ℕ`-invariant) and lies in $\boldsymbol{\Sigma}^0_\alpha$ (resp. $\boldsymbol{\Pi}^0_\alpha$) for $1 \le \alpha < \omega_1$ if and only if it equals `modelsOf σ` for some $\Sigma_\alpha^{\mathrm{inf}}$ (resp. $\Pi_\alpha^{\mathrm{inf}}$) sentence $\sigma$, and it is isomorphism-invariant and Borel measurable if and only if it equals `modelsOf σ` for some sentence $\sigma \in \mathcal{L}_{\omega_1\omega}$. Concrete `[Nontrivial]` separation witnesses over `TauCeti.natPredicateLanguage` exhibit strict hierarchy separation and non-invariant clopen cylinders.

**Main declarations**

- `TauCeti.RelationalConfiguration.isInvariantBlock_modelsOf`, `TauCeti.RelationalConfiguration.isBorelSigma_evalModelsOf_of_isLevySigma`, `TauCeti.RelationalConfiguration.isBorelPi_evalModelsOf_of_isLevyPi`, `TauCeti.RelationalConfiguration.isBorelSigma_modelsOf_of_isLevySigma`, `TauCeti.RelationalConfiguration.isBorelPi_modelsOf_of_isLevyPi`
- `TauCeti.RelationalConfiguration.pairwiseDistinctQF`, `TauCeti.RelationalConfiguration.pairwiseDistinctω`, `TauCeti.RelationalConfiguration.exists_eq_iUnion_evalModelsOf_of_isOpen`, `TauCeti.RelationalConfiguration.exists_isLevySigma_vaughtDelta_eq`, `TauCeti.RelationalConfiguration.exists_isLevyPi_vaughtStar_eq`
- `isomorphismInvariant_and_isBorelSigma_iff_exists_isLevySigma_modelsOf`, `isInvariantBlock_and_isBorelSigma_iff_exists_isLevySigma_modelsOf`, `isomorphismInvariant_and_isBorelPi_iff_exists_isLevyPi_modelsOf`, `isInvariantBlock_and_isBorelPi_iff_exists_isLevyPi_modelsOf`, `isomorphismInvariant_and_measurableSet_iff_exists_modelsOf`, `isInvariantBlock_and_measurableSet_iff_exists_modelsOf`
- `TauCeti.RelationalConfiguration.natPredSomeTrueSet`, `TauCeti.RelationalConfiguration.natPredAllFalseSet`, `TauCeti.RelationalConfiguration.natPredZeroTrueSet`, `TauCeti.RelationalConfiguration.not_exists_isLevySigma_one_modelsOf_eq_natPredAllFalseSet`, `TauCeti.RelationalConfiguration.not_exists_modelsOf_eq_natPredZeroTrueSet`

**Sources**: [López–Escobar 1965](https://doi.org/10.4064/fm-57-3-253-272), *An interpolation theorem for denumerably long formulas*; [Vaught 1974](https://doi.org/10.4064/fm-82-3-269-294), *Invariant sets in topology and logic*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Gao 2008](https://doi.org/10.1201/9781584887942), *Invariant Descriptive Set Theory*


### Theory-Level First-Order Morley Presentation, Sharp Necessity Witnesses, and Embedding Reducts

`PaperLib.ModelTheory.Infinitary.MorleyReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Infinitary/MorleyReduction.lean) · 44 public theorems · 6 definitions · 782 lines

This module develops the theory-level first-order Morley presentation of $L_{\omega_1\omega}$ theories in component-closed fragments, proves the sharp necessity of omitting Morley obstruction types at both the fragment level and the theory-satisfiability level over `Language.empty` on nontrivial carriers, and provides the restriction of language-homomorphism embeddings to reducts:

- **Theory-level first-order Morley presentation (`morleyTheoryOf`)**: Given `A : Fragment L` and `T : L.Theoryω` whose sentences lie in `A`, `PaperLib.FirstOrder.Language.morleyTheoryOf` adjoins the universal closures `(morleyAtom A φ _).alls` for `φ ∈ T` to `morleyTheory A`. It is countable whenever `A` is countable, independent of the cardinality of `L`. An expansion of `M` to `morleyize L A` models `morleyTheoryOf A T hT` and omits all `morleyTypes A` if and only if it equals `morleyExpansion A M` and `T.Model M` (`PaperLib.FirstOrder.Language.model_morleyTheoryOf_and_omitsType_iff`), reducing modelhood and satisfiability of `T` to finitary first-order modelhood and type omission (`PaperLib.FirstOrder.Language.Theoryω.model_iff_exists_model_morleyTheoryOf_omitsType`, `PaperLib.FirstOrder.Language.Theoryω.isSatisfiable_iff_exists_model_morleyTheoryOf_omitsType`).
- **Indispensability of omitting `morleyTypes`**: On `Fin 2` (`Nontrivial (Fin 2)`) over `Language.empty`:
1. For `iInfTopSentence = ⋀_{k : ℕ} ⊤` and `A = Fragment.ofSentence iInfTopSentence`, `PaperLib.FirstOrder.Language.nonCanonicalMorleyStructure` models `morleyTheory A` while failing to omit `morleyInfType` and differing from `morleyExpansion A (Fin 2)` (`PaperLib.FirstOrder.Language.exists_nontrivial_model_morleyTheory_ne_morleyExpansion`).
2. For `iSupBotSentence = ⋁_{k : ℕ} ⊥` and `A = Fragment.ofSentence iSupBotSentence` (`{⟨0, iSupBotSentence⟩, ⟨0, ⊥⟩}`), `{iSupBotSentence}` is unsatisfiable in `L_{ω₁ω}` yet `PaperLib.FirstOrder.Language.nonCanonicalMorleySupStructure` expands `Language.emptyStructure`, models `morleyTheoryOf A {iSupBotSentence} _`, fails to omit `morleySupType`, and differs from `morleyExpansion A (Fin 2)` (`PaperLib.FirstOrder.Language.exists_nontrivial_model_morleyTheoryOf_unsatisfiable`).
- **Reducts of embeddings (`LHom.embeddingReduct`)**: Any `L'`-embedding between structures expanding `L`-structures along `ϕ : L →ᴸ L'` restricts to an `L`-embedding with the same underlying map (`PaperLib.FirstOrder.Language.LHom.embeddingReduct`).

**Main definitions**

- `PaperLib.FirstOrder.Language.morleyTheoryOf`: the augmented first-order Morley theory `morleyTheory A` together with `(morleyAtom A φ _).alls` for `φ ∈ T`.
- `PaperLib.FirstOrder.Language.iInfTopSentence`, `PaperLib.FirstOrder.Language.nonCanonicalMorleyStructure`: explicit non-canonical expansion witnessing the necessity of omitting `morleyInfType` at the fragment level.
- `PaperLib.FirstOrder.Language.iSupBotSentence`, `PaperLib.FirstOrder.Language.nonCanonicalMorleySupStructure`: explicit non-canonical expansion witnessing the necessity of omitting `morleySupType` at the theory-satisfiability level.
- `PaperLib.FirstOrder.Language.LHom.embeddingReduct`: restriction of an `L'`-embedding along `ϕ : L →ᴸ L'` to an `L`-embedding.

**Main results**

- `PaperLib.FirstOrder.Language.countable_morleyTheoryOf`: countability of `morleyTheoryOf A T hT` for countable fragments `A`.
- `PaperLib.FirstOrder.Language.morleyExpansion_model_morleyTheoryOf_iff`, `PaperLib.FirstOrder.Language.model_morleyTheoryOf_and_omitsType_iff`: characterization of expansions modeling `morleyTheoryOf A T hT` and omitting `morleyTypes A`.
- `PaperLib.FirstOrder.Language.Theoryω.model_iff_exists_model_morleyTheoryOf_omitsType`, `PaperLib.FirstOrder.Language.Theoryω.isSatisfiable_iff_exists_model_morleyTheoryOf_omitsType`: reduction of `L_{ω₁ω}` modelhood and satisfiability to finitary first-order modelhood and type omission.
- `PaperLib.FirstOrder.Language.exists_nontrivial_model_morleyTheory_ne_morleyExpansion`, `PaperLib.FirstOrder.Language.exists_nontrivial_model_morleyTheoryOf_unsatisfiable`: sharp indispensability witnesses on `Fin 2`.

**Literature-linked results**

- *theorem, exact match* — First-order Morleyization theory morleyTheoryOf and non-canonical expansion structure violating type omission. (2 declarations; Morley 1970; Keisler 1971)
- *theorem, exact match* — Morley's theorem reducing L_{omega_1,omega} modelhood/satisfiability to FO modelhood + omitting Morley types, and sharp necessity of type omission. (3 declarations; Morley 1970; Keisler 1971)

**Sources**: [Keisler 1971](https://doi.org/10.1016/s0049-237x(08)x7034-x), *Model Theory For Infinitary Logic*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Morley 1970](https://doi.org/10.1017/s0022481200092173), *The number of countable models*


### Positive $\Sigma_\alpha$ Fragment Closures, Relativized Complexity, and Morleyization Reduction

`PaperLib.ModelTheory.Infinitary.Morleyization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Infinitary/Morleyization.lean) · 81 public theorems · 9 definitions · 1,086 lines

This module develops positive-primitive and positive fragment closures of tagged $\mathcal{L}_{\omega_1\omega}$ formula sets, the relativized transfinite positive complexity hierarchy $(\Sigma_\beta(\Phi), \Pi_\beta(\Phi))$, the canonical model bijection between a theory $T$ and its Morleyized expansion $\iota_\Phi(T) \cup \mathcal{T}_{\mathrm{def}}(\Phi)$, and two-way syntactic/semantic complexity reduction between relativized $(\Sigma_\beta(\Phi), \Pi_\beta(\Phi))$ formulas of $\mathcal{L}$ and bare $(\Sigma_\beta, \Pi_\beta)$ formulas of `morleyize L Φ`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `FirstOrder.Language.IsPPClosed`, `FirstOrder.Language.ppClosure`, `FirstOrder.Language.IsPositivelyClosed`, `FirstOrder.Language.positiveClosure`: positive-primitive and positive fragment closures of tagged $\mathcal{L}_{\omega_1\omega}$ formula sets.
- `FirstOrder.Language.BoundedFormulaInf.IsRelSigma`, `FirstOrder.Language.BoundedFormulaInf.IsRelPi`: the relativized transfinite positive $(\Sigma_\beta(\Phi), \Pi_\beta(\Phi))$ hierarchy.
- `FirstOrder.Language.morleyModelEquiv`: canonical bijection between $\mathcal{L}$-structures modeling $T$ and $\mathcal{L}_\Phi$-structures modeling $\iota_\Phi(T) \cup \mathcal{T}_{\mathrm{def}}(\Phi)$.

**Main results**

- `FirstOrder.Language.countable_positiveClosure`, `FirstOrder.Language.countable_ppClosure`, `FirstOrder.Language.countable_generated_positiveClosure`, `FirstOrder.Language.isPositivePrimitive_of_mem_ppClosure`, `FirstOrder.Language.isSigma_of_mem_positiveClosure`, `FirstOrder.Language.isSigma1_of_mem_positiveClosure`, `FirstOrder.Language.not_exists_isSigma1_equivTo_not_equal`: countability, preservation of `IsPositivePrimitive`/`IsSigma`/`IsSigma1`, and separation from negation-closed `FormationClosed` fragments.
- `FirstOrder.Language.BoundedFormulaInf.isRelSigma_empty_iff`, `FirstOrder.Language.BoundedFormulaInf.isRelPi_empty_iff`, `FirstOrder.Language.BoundedFormulaInf.IsRelSigma.substBounds`, `FirstOrder.Language.BoundedFormulaInf.IsRelPi.substBounds`, `FirstOrder.Language.BoundedFormulaInf.IsRelPi.exists_isRelSigma_realize_not_iff`: $\Phi = \emptyset$ collapse, bound-variable substitution closure, and De Morgan negation duality.
- `FirstOrder.Language.coe_morleyModelEquiv_apply`, `FirstOrder.Language.coe_morleyModelEquiv_symm_apply`, `FirstOrder.Language.BoundedFormulaInf.equivModTheory_definingTheory_unMorleyize`, `FirstOrder.Language.BoundedFormulaInf.IsSigma.unMorleyize_isRelSigma`, `FirstOrder.Language.BoundedFormulaInf.IsPi.unMorleyize_isRelPi`, `FirstOrder.Language.BoundedFormulaInf.IsRelSigma.exists_isSigma_unMorleyize_eq`, `FirstOrder.Language.BoundedFormulaInf.IsRelPi.exists_isPi_unMorleyize_eq`, `FirstOrder.Language.BoundedFormulaInf.isRelSigma_iff_exists_isSigma_unMorleyize_eq`, `FirstOrder.Language.BoundedFormulaInf.isRelPi_iff_exists_isPi_unMorleyize_eq`: two-way Morleyization complexity reduction modulo `definingTheory Φ`.

**Sources**: [Keisler 1971](https://doi.org/10.1016/s0049-237x(08)x7034-x), *Model Theory For Infinitary Logic*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Ash & Knight 2000](https://doi.org/10.1016/s0049-237x(00)x8001-9), *Computable Structures and the Hyperarithmetical Hierarchy*; [Montalbán 2021](https://doi.org/10.1017/9781108525749), *Computable Structure Theory*


### Semantic Equivalence, Positive Existential, Basic, and Positive-Primitive Infinitary Formulas

`PaperLib.ModelTheory.Infinitary.PositiveExistential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Infinitary/PositiveExistential.lean) · 73 public theorems · 7 definitions · 940 lines

This module develops semantic equivalence (`EquivTo`, `EquivModTheory`), positive existential syntax (`IsPositiveExistential`), and basic and positive-primitive formulas (`IsBasic`, `IsPositivePrimitive`, `IsPrenexPP`) for infinitary first-order logic $\mathcal{L}_{\infty\omega}$ and $\mathcal{L}_{\omega_1\omega}$ built on `FirstOrder.Language.BoundedFormulaInf`, together with exact bridges to finitary positive existential formulas and conjunctions of atoms along `BoundedFormula.toInf` and `BoundedFormula.toOmega`.

**Main declarations**

- `FirstOrder.Language.BoundedFormulaInf.EquivTo`, `FirstOrder.Language.BoundedFormulaInf.EquivModTheory`: universe-polymorphic logical equivalence across all $\mathcal{L}$-structures in universe $w$ and semantic equivalence modulo a set of $\mathcal{L}_{\infty\omega}$ sentences, with congruences and separation witnesses.
- `FirstOrder.Language.BoundedFormulaInf.IsPositiveExistential`, `FirstOrder.Language.BoundedFormulaInf.IsPositiveExistential.realize_hom`, `FirstOrder.Language.BoundedFormulaInf.IsPositiveExistential.realize_sentenceInf_hom`: positive existential $\mathcal{L}_{\infty\omega}$ formulas, closure rules, forward preservation along arbitrary $\mathcal{L}$-homomorphisms, and separation from `IsExistential` over every language.
- `FirstOrder.Language.BoundedFormulaInf.IsBasic`, `FirstOrder.Language.BoundedFormulaInf.IsPositivePrimitive`, `FirstOrder.Language.BoundedFormulaInf.IsPrenexPP`, `FirstOrder.Language.BoundedFormulaInf.countable_setOf_isBasic`, `FirstOrder.Language.BoundedFormulaInf.IsPositivePrimitive.exists_isPrenexPP_realize_iff`: basic, positive-primitive, and prenex positive-primitive formulas, countability over countable signatures, and the universe-polymorphic prenex positive-primitive normal form theorem.
- `FirstOrder.Language.BoundedFormula.IsPositiveExistential.toInf`, `FirstOrder.Language.BoundedFormula.IsPositiveExistential.toOmega`, `FirstOrder.Language.BoundedFormula.isPositiveExistential_toInf_iff`, `FirstOrder.Language.BoundedFormula.isPositiveExistential_toOmega_iff`, `FirstOrder.Language.BoundedFormula.IsConjAtoms.isBasic_toInf`, `FirstOrder.Language.BoundedFormula.isBasic_toInf_iff`, `FirstOrder.Language.BoundedFormula.isBasic_toOmega_iff`: exact `iff` bridges identifying finitary positive existential formulas and finitary conjunctions of atoms with their infinitary counterparts along `BoundedFormula.toInf` and `BoundedFormula.toOmega`.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Keisler 1971](https://doi.org/10.1016/s0049-237x(08)x7034-x), *Model Theory For Infinitary Logic*; [Ash & Knight 2000](https://doi.org/10.1016/s0049-237x(00)x8001-9), *Computable Structures and the Hyperarithmetical Hierarchy*


### Transfinite Positive and Infinitary Borel–Lévy Complexity Hierarchies for `L_{ω₁ω}`

`PaperLib.ModelTheory.Infinitary.PositiveHierarchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Infinitary/PositiveHierarchy.lean) · 56 public theorems · 5 definitions · 1,010 lines

This module develops the transfinite positive $\Sigma_\beta / \Pi_\beta$ hierarchy (`IsSigma1`, `IsSigma`, `IsPi`) and the infinitary Borel / Lévy hierarchy (`IsLevySigma`, `IsLevyPi`) for $\mathcal{L}_{\omega_1\omega}$ built on `FirstOrder.Language.BoundedFormulaω`, together with exact bridges characterizing finitary positive existential formulas inside $\Sigma_1$ along `BoundedFormula.toOmega`.

**Main declarations**

- `FirstOrder.Language.BoundedFormulaInf.IsSigma1`, `FirstOrder.Language.BoundedFormulaInf.IsSigma`, `FirstOrder.Language.BoundedFormulaInf.IsPi`, `FirstOrder.Language.BoundedFormulaInf.IsPi.exists_isSigma_realize_not_iff`, `FirstOrder.Language.BoundedFormulaInf.exists_lt_omega_one_isSigma_realize_iff`: the transfinite positive $\Sigma_\beta / \Pi_\beta$ classes of $\mathcal{L}_{\omega_1\omega}$, syntactic closure laws, De Morgan negation duality, and exhaustiveness below $\omega_1$.
- `FirstOrder.Language.BoundedFormula.IsPositiveExistential.isSigma1_toOmega`, `FirstOrder.Language.BoundedFormula.isSigma1_toOmega_iff`, `FirstOrder.Language.BoundedFormula.isSigma_one_toOmega_iff`: exact `iff` bridges identifying finitary positive existential formulas with the finitary image of $\Sigma_1$ (and `IsSigma 1`) along `BoundedFormula.toOmega`.
- `FirstOrder.Language.BoundedFormulaInf.IsLevySigma`, `FirstOrder.Language.BoundedFormulaInf.IsLevyPi`, `FirstOrder.Language.BoundedFormulaInf.IsLevyPi.exists_isLevySigma_realize_not_iff`, `FirstOrder.Language.BoundedFormulaInf.IsLevySigma.exists_isLevyPi_realize_not_iff`, `FirstOrder.Language.BoundedFormulaInf.IsLevyPi.exists_isLevySigma_not_equivTo`, `FirstOrder.Language.BoundedFormulaInf.IsLevySigma.exists_isLevyPi_not_equivTo`, `FirstOrder.Language.BoundedFormulaInf.exists_isLevyPi_equivTo_iff_exists_isLevySigma_not_equivTo` and `FirstOrder.Language.BoundedFormulaInf.exists_isLevySigma_equivTo_iff_exists_isLevyPi_not_equivTo` alongside `FirstOrder.Language.BoundedFormulaInf.exists_lt_omega_one_isLevySigma_realize_iff` and `FirstOrder.Language.BoundedFormulaInf.exists_lt_omega_one_isLevySigma_equivTo`: the infinitary Borel / Lévy hierarchy generated from embedded finitary quantifier-free formulas, inclusions from `IsSigma`/`IsPi`, two-way De Morgan duality, and exhaustiveness below $\omega_1$.

**Sources**: [Ash & Knight 2000](https://doi.org/10.1016/s0049-237x(00)x8001-9), *Computable Structures and the Hyperarithmetical Hierarchy*; [Montalbán 2021](https://doi.org/10.1017/9781108525749), *Computable Structure Theory*; [Keisler 1971](https://doi.org/10.1016/s0049-237x(08)x7034-x), *Model Theory For Infinitary Logic*; [Gao 2008](https://doi.org/10.1201/9781584887942), *Invariant Descriptive Set Theory*


### $\Sigma_\alpha$ Tuple Equivalence, Scott Sentences, and $\Sigma_\alpha$ Orbit Definability

`PaperLib.ModelTheory.Infinitary.SigmaOrbit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Infinitary/SigmaOrbit.lean) · 54 public theorems · 9 definitions · 1,018 lines

This module develops $\Sigma_\alpha$ and $\Pi_\alpha$ tuple equivalence, Scott sentences over countable signatures, Karp's tuple back-and-forth isomorphism theorem over arbitrary first-order signatures (allowing function symbols, constants, and empty carriers), and the four-way equivalence between $\Sigma_\alpha$-definability of automorphism orbits and $\Sigma_\alpha$ isolation of nonempty $\Pi_\alpha$-definable subsets on countable structures. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `FirstOrder.Language.SigmaEquiv`, `FirstOrder.Language.PiEquiv`: $\Sigma_\alpha$ and $\Pi_\alpha$ tuple equivalence across $\mathcal{L}$-structures in arbitrary universes.
- `FirstOrder.Language.IsScottSentence`: predicate asserting that an $\mathcal{L}_{\omega_1\omega}$ sentence characterizes a structure $M$ up to isomorphism among countable structures in universe $w'$.
- `FirstOrder.Language.natConstScottSentence`: explicit Scott sentence for $\mathbb{N}$ over `FirstOrder.Language.constantsOn ℕ`.
- `FirstOrder.Language.HasSigmaDefinableOrbits`, `FirstOrder.Language.HasSigmaFormulaIsolation`, `FirstOrder.Language.HasSigmaPiIsolation`, `FirstOrder.Language.HasSigmaEquivOrbits`: $\Sigma_\alpha$-definable automorphism orbits, $\Sigma_\alpha$ isolation of nonempty $\mathcal{L}_{\omega_1\omega}$- and $\Pi_\alpha$-definable sets, and $\Sigma_\alpha$-definable $\Sigma_\alpha$-equivalence classes coinciding with automorphism orbits.

**Main results**

- `FirstOrder.Language.sigmaEquiv_iff_piEquiv`, `FirstOrder.Language.SigmaEquiv.of_equiv`: equivalence between $\Sigma_\alpha$ and $\Pi_\alpha$ tuple equivalence via De Morgan negation duality, and isomorphism invariance of $\Sigma_\alpha$ and $\Pi_\alpha$ tuple equivalence.
- `FirstOrder.Language.exists_equiv_comp_eq_of_tupleBackAndForth`: Karp's tuple back-and-forth extension theorem over arbitrary first-order signatures and countable (possibly empty) carriers.
- `FirstOrder.Language.exists_isScottSentence`, `FirstOrder.Language.isScottSentence_scottSentenceAt`, `FirstOrder.Language.isScottSentence_scottSentence`, `FirstOrder.Language.realize_natConstScottSentence_iff`, `FirstOrder.Language.isScottSentence_natConstScottSentence`, `FirstOrder.Language.not_isScottSentence_top_constantsOn_nat`: Scott sentence existence and bridges to `TauCeti.scottSentenceAt` and `TauCeti.scottSentence`, plus the explicit witness for $\mathbb{N}$ over `FirstOrder.Language.constantsOn ℕ`.
- `FirstOrder.Language.hasSigmaDefinableOrbits_tfae`, `FirstOrder.Language.HasSigmaDefinableOrbits.exists_isSigma_realize_iff_of_autInvariant`: four-way `List.TFAE` equivalence between $\Sigma_\alpha$ orbit definability and $\Sigma_\alpha$ set isolation on countable structures ($1 \le \alpha$), $\Sigma_\alpha$-definability of all automorphism-invariant subsets of $M^n$, and positive/negative witnesses on $\mathbb{N}$ at $\alpha = 1$.

**Sources**: [Keisler 1971](https://doi.org/10.1016/s0049-237x(08)x7034-x), *Model Theory For Infinitary Logic*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*


### Boldface Borel Hierarchy, Permutation Cylinders, and Vaught's Baire-Category Transforms

`PaperLib.ModelTheory.Infinitary.VaughtTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Infinitary/VaughtTransform.lean) · 76 public theorems · 6 definitions · 889 lines

This module develops the descriptive-set-theoretic infrastructure underlying the invariant Borel model theory of countable relational structures (`L_{ω₁ω}` and the López–Escobar theorem):

1. **Boldface Borel pointclasses (`TopologicalSpace.IsBorelSigma`, `TopologicalSpace.IsBorelPi`)**: transfinite inductive $\boldsymbol{\Sigma}^0_\alpha$ and $\boldsymbol{\Pi}^0_\alpha$ pointclasses indexed by countable ordinals $\alpha \ge 1$ (`Ordinal.{0}`), including duality, level-$1$ identifications with open and closed sets, countable union/intersection and continuous-preimage closure, $F_\sigma$ representation of open sets and strict-predecessor $\boldsymbol{\Pi}^0_\beta$ level decomposition (`IsBorelSigma.exists_eq_iUnion_isBorelPi_lt`) together with finite intersection/union closure on pseudometrizable spaces, exhaustion of the Borel $\sigma$-algebra strictly below $\omega_1$ (`measurableSet_iff_exists_lt_omega_one_isBorelSigma`), and a concrete separation witness on Cantor space `ℕ → Bool`.
2. **Permutation cylinders (`Equiv.Perm.cylinder`) and joint continuity of the logic action**: clopen tuple-stabilizer cosets $\{g \in \mathrm{Sym}(\mathbb{N}) \mid \forall i,\, g(i) = u(i)\}$ inside the Polish group `Equiv.Perm ℕ`, nonemptiness iff `Function.Injective u`, Polish and Baire subspace instances, refinement by appended cylinders (`Equiv.Perm.exists_append_cylinder_subset`), joint continuity of the logic action (`TauCeti.RelationalConfiguration.instContinuousSMulPerm`), and equivariant formula evaluation sets (`TauCeti.RelationalConfiguration.evalModelsOf`).
3. **Vaught's Baire-category transforms (`vaughtStar`, `vaughtDelta`)**: comeager ($B^{*u}$) and nonmeager ($B^{\Delta u}$) transforms along `Equiv.Perm.cylinder u` on `RelationalConfiguration L ℕ`, De Morgan duality, countable intersection/union commutation, open evaluation (`mem_vaughtDelta_of_isOpen_iff`), Baire-category localization to an extended tuple (`mem_vaughtDelta_iff_exists_vaughtStar_of_borel`, `mem_vaughtDelta_iff_exists_vaughtStar`), and fixed-point invariance on isomorphism-invariant classes (`vaughtStar_elim0_eq_self`, `vaughtDelta_elim0_eq_self`).

**Main declarations**

- `TopologicalSpace.IsBorelSigma`, `TopologicalSpace.IsBorelPi`, `TopologicalSpace.isBorelSigma_one_iff`, `TopologicalSpace.isBorelPi_one_iff`, `TopologicalSpace.IsOpen.exists_eq_iUnion_isClosed`, `TopologicalSpace.IsBorelSigma.exists_eq_iUnion_isBorelPi_lt`, `TopologicalSpace.IsBorelSigma.inter`, `TopologicalSpace.IsBorelPi.union`, `TopologicalSpace.measurableSet_iff_exists_lt_omega_one_isBorelSigma`
- `TopologicalSpace.cantorFalseSingleton_isBorelPi_one`, `TopologicalSpace.cantorFalseSingleton_isBorelSigma_two`, `TopologicalSpace.not_cantorFalseSingleton_isBorelSigma_one`
- `Equiv.Perm.cylinder`, `Equiv.Perm.isClopen_cylinder`, `Equiv.Perm.cylinder_nonempty_iff`, `Equiv.Perm.instPolishSpaceCylinder`, `Equiv.Perm.instBaireSpaceCylinder`, `Equiv.Perm.exists_append_cylinder_subset`
- `TauCeti.RelationalConfiguration.instContinuousSMulPerm`, `TauCeti.RelationalConfiguration.evalModelsOf`, `TauCeti.RelationalConfiguration.smul_evalModelsOf`, `TauCeti.RelationalConfiguration.isClopen_evalModelsOf_of_isQF`
- `TauCeti.RelationalConfiguration.vaughtStar`, `TauCeti.RelationalConfiguration.vaughtDelta`, `TauCeti.RelationalConfiguration.mem_vaughtDelta_of_isOpen_iff`, `TauCeti.RelationalConfiguration.mem_vaughtDelta_iff_exists_vaughtStar_of_borel`, `TauCeti.RelationalConfiguration.mem_vaughtDelta_iff_exists_vaughtStar`, `TauCeti.RelationalConfiguration.vaughtStar_elim0_eq_self`, `TauCeti.RelationalConfiguration.vaughtDelta_elim0_eq_self`

**Sources**: [Vaught 1974](https://doi.org/10.4064/fm-82-3-269-294), *Invariant sets in topology and logic*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Gao 2008](https://doi.org/10.1201/9781584887942), *Invariant Descriptive Set Theory*


