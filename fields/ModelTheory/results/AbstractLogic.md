# Abstract Logic

Area `PaperLib.ModelTheory.AbstractLogic` of DeepMind's PaperLib: 10 modules, 484 public theorems, 121 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ChainCoding` | 48 | Ehrenfeucht–Fraïssé Chain Coding, Hintikka Definability, and Sharpness Logic |
| `Compactness` | 30 | Compactness, Countable Compactness, Löwenheim–Skolem, and Karp Properties |
| `Defs` | 152 | Abstract Model-Theoretic Logics, Elementary Classes, and the Expressive Preorder |
| `InfinitaryFragment` | 33 | The $\mathcal{L}_{\kappa\omega}$ Infinitary Fragment, $L_{\infty\omega}$ Theories, and Diagrams |
| `InfinitaryQuantifier` | 57 | Infinitary Quantifier Logic $\mathcal{L}_{\mu\nu}$ and Embedding of $\mathcal{L}_{\mu\omega}$ |
| `Lindstrom` | 40 | Bounded-Rank Separation and Lindström's Characterization Theorems |
| `PairCoding` | 37 | Two-Structure Back-and-Forth Extension Coding over Finite Signatures |
| `Regular/Basic` | 38 | Derived Closure Properties, Expressive Invariance, and Formula Relativization |
| `Regular/Defs` | 34 | Unary-Predicate Expansions and Closure `Prop`-Classes on Abstract Logics |
| `Regular/Examples` | 15 | Canonical Regularity Instances and Closure Separation Witnesses |

### Ehrenfeucht–Fraïssé Chain Coding, Hintikka Definability, and Sharpness Logic

`PaperLib.ModelTheory.AbstractLogic.ChainCoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/AbstractLogic/ChainCoding.lean) · 48 public theorems · 26 definitions · 1,104 lines

This module develops the countable descending-chain Ehrenfeucht–Fraïssé coding infrastructure, finite-signature Hintikka first-order definability synthesis, and finite-even-cardinality sharpness logic underlying bounded-rank separation and Lindström's characterization theorems:

1. **Hintikka Finite-Signature First-Order Definability Synthesis**: over any finite signature `L`, any isomorphism-invariant class (or `AbstractLogic` sentence) invariant on nonempty structures under depth-`k` back-and-forth equivalence of graph expansions (`L.GraphExpanded`) is defined across *all* `L`-structures (including empty carriers when `L` is relational) by a finitary first-order sentence (`exists_sentence_of_bfEquiv_invariant_class`, `exists_sentence_of_bfEquiv_invariant`).
2. **Countable Descending-Chain Ehrenfeucht–Fraïssé Coding**: the countable expansion `efChainLanguage` with inclusions `efInlL`, `efInrL`, constants `efDepthConst`, predicates `efLeftPred`, `efRightPred`, `efIdxPred`, `efIdxLt`, relations `efTupleRel`, base theory `efBaseTheory`, step sentences `efStepSentence`, forward stage models, and limit decoding.
3. **Finite-Even-Cardinality Sharpness Logic**: the four-sentence Boolean-closed abstract logic `AbstractLogic.evenFinite` on `EvenFiniteTag`, satisfying full compactness and Karp invariance while failing `firstOrder.ExpressivelyLe evenFinite` and having unbounded EF rank.

**Main declarations**

- `FirstOrder.Language.exists_sentence_of_bfEquiv_invariant_class`, `FirstOrder.Language.exists_sentence_of_bfEquiv_invariant`
- `FirstOrder.Language.EfChainConst`, `FirstOrder.Language.EfChainExtraRel`, `FirstOrder.Language.efChainLanguage`, `FirstOrder.Language.efInlL`, `FirstOrder.Language.efInrL`, `FirstOrder.Language.efLeftPred`, `FirstOrder.Language.efRightPred`, `FirstOrder.Language.efIdxPred`, `FirstOrder.Language.efIdxLt`, `FirstOrder.Language.efTupleRel`, `FirstOrder.Language.efDepthConst`, `FirstOrder.Language.efBaseTheory`, `FirstOrder.Language.efStepSentence`, `FirstOrder.Language.efLeftSub`, `FirstOrder.Language.efRightSub`, `FirstOrder.Language.exists_efChainLanguage_model_of_bfEquiv`, `FirstOrder.Language.potentialIso_efLeftSub_efRightSub`
- `FirstOrder.Language.EvenFiniteTag`, `FirstOrder.Language.AbstractLogic.evenFinite`, `FirstOrder.Language.AbstractLogic.evenFinite_isSatisfiable_of_isFinitelySatisfiable`, `FirstOrder.Language.AbstractLogic.evenFinite_equiv_of_potentialIso`, `FirstOrder.Language.AbstractLogic.evenFinite_neg`, `FirstOrder.Language.AbstractLogic.evenFinite_conj`, `FirstOrder.Language.AbstractLogic.evenFinite_top`, `FirstOrder.Language.AbstractLogic.not_expressivelyLe_firstOrder_evenFinite`, `FirstOrder.Language.AbstractLogic.exists_nontrivial_bfEquiv_evenFinite`

**Literature-linked results**

- *theorem, exact match* — Countable Ehrenfeucht-Fraisse chain-coding signature, transition sentences/theory, and the finite-even-cardinality abstract logic witness. (4 declarations; Ebbinghaus, Flum & Thomas 1994; Model-Theoretic Logics 2017)
- *theorem, exact match* — Hintikka bounded-rank first-order definability synthesis, chain-coding reduction from elementary back-and-forth equivalence to potential isomorphism, and compact non-regular sharpness witness. (6 declarations; Ebbinghaus, Flum & Thomas 1994; Model-Theoretic Logics 2017; Barwise 1974)

**Sources**: [Ebbinghaus, Flum & Thomas 1994](https://doi.org/10.1007/978-1-4757-2355-7), *Mathematical Logic*; [Model-Theoretic Logics 2017](https://doi.org/10.1017/9781316717158), *Model-Theoretic Logics*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Barwise 1974](https://doi.org/10.1016/0003-4843(74)90016-3), *Axioms for abstract model theory*


### Compactness, Countable Compactness, Löwenheim–Skolem, and Karp Properties

`PaperLib.ModelTheory.AbstractLogic.Compactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/AbstractLogic/Compactness.lean) · 30 public theorems · 5 definitions · 786 lines

This module develops the semantic model-existence and back-and-forth metatheorems for abstract model-theoretic logics (`FirstOrder.Language.AbstractLogic`):

1. **Metatheoretic `Prop`-Classes (`\label{def:al_cmp_properties}`)**: full compactness (`AbstractLogic.IsCompact`), countable compactness (`AbstractLogic.IsCountablyCompact`), sentence-level and theory-level countable downward Löwenheim–Skolem properties (`AbstractLogic.HasCountableDLS`, `AbstractLogic.HasTheoryCountableDLS`), and the Karp back-and-forth property (`AbstractLogic.HasKarpProperty`).
2. **Hierarchy, Sequence Compactness, and Finitary Entailment (`\label{thm:al_cmp_hierarchy_entailment}`)**: full compactness implies countable compactness, theory-level $\mathrm{DLS}_{\aleph_0}$ implies sentence-level $\mathrm{DLS}_{\aleph_0}$, countable compactness is equivalent to sequence compactness over `ℕ`, and negation-closed compact (or countably compact) logics have finitary semantic entailment.
3. **Expressive Invariance (`\label{thm:al_cmp_expressive_invariance}`)**: downward transfer of `HasKarpProperty` along `ExpressivelyLe` and full invariance of all five metatheoretic classes across `ExpressivelyEquiv`.
4. **From Regularity, Finite Occurrence, and $\mathrm{DLS}_{\aleph_0}$ to Karp (`\label{thm:al_cmp_regular_dls_karp}`)**: every regular abstract logic satisfying finite occurrence and `HasCountableDLS` satisfies `HasKarpProperty`, proved via finite-sublanguage descent, two-structure back-and-forth coding (`bfPairSentence`), and countable Karp rigidity.
5. **Profiles of Canonical Logics and Nontrivial Separations (`\label{thm:al_cmp_canonical_profiles}`)**: metatheoretic profiles and strict counterexamples for `AbstractLogic.firstOrder`, `AbstractLogic.infinitary`, `AbstractLogic.omega1`, and `AbstractLogic.cardLogic`.

**Main declarations**

- `FirstOrder.Language.AbstractLogic.IsCompact`, `FirstOrder.Language.AbstractLogic.IsCountablyCompact`, `FirstOrder.Language.AbstractLogic.HasCountableDLS`, `FirstOrder.Language.AbstractLogic.HasTheoryCountableDLS`, `FirstOrder.Language.AbstractLogic.HasKarpProperty`
- `FirstOrder.Language.AbstractLogic.instIsCountablyCompactOfIsCompact`, `FirstOrder.Language.AbstractLogic.instHasCountableDLSOfHasTheoryCountableDLS`, `FirstOrder.Language.AbstractLogic.isCountablyCompact_iff_seq`, `FirstOrder.Language.AbstractLogic.entails_iff_exists_neg_not_isSatisfiable`, `FirstOrder.Language.AbstractLogic.entails_iff_exists_finite_entails`, `FirstOrder.Language.AbstractLogic.entails_iff_exists_finite_entails_of_countable`
- `FirstOrder.Language.AbstractLogic.ExpressivelyLe.hasKarpProperty`, `FirstOrder.Language.AbstractLogic.ExpressivelyEquiv.isCompact_iff`, `FirstOrder.Language.AbstractLogic.ExpressivelyEquiv.isCountablyCompact_iff`, `FirstOrder.Language.AbstractLogic.ExpressivelyEquiv.hasCountableDLS_iff`, `FirstOrder.Language.AbstractLogic.ExpressivelyEquiv.hasTheoryCountableDLS_iff`, `FirstOrder.Language.AbstractLogic.ExpressivelyEquiv.hasKarpProperty_iff`
- `AbstractLogic.hasKarpProperty_of_isRegular_of_hasFiniteOccurrence_of_hasCountableDLS`
- `FirstOrder.Language.AbstractLogic.instIsCompactFirstOrder`, `FirstOrder.Language.AbstractLogic.instIsCountablyCompactFirstOrder`, `FirstOrder.Language.AbstractLogic.instHasTheoryCountableDLSFirstOrder`, `FirstOrder.Language.AbstractLogic.instHasCountableDLSFirstOrder`, `FirstOrder.Language.AbstractLogic.instHasKarpPropertyFirstOrder`, `FirstOrder.Language.AbstractLogic.instHasKarpPropertyInfinitary`, `FirstOrder.Language.AbstractLogic.instHasKarpPropertyOmega1`, `FirstOrder.Language.AbstractLogic.instHasTheoryCountableDLSOmega1`, `FirstOrder.Language.AbstractLogic.instHasCountableDLSOmega1`, `FirstOrder.Language.AbstractLogic.not_isCountablyCompact_omega1`, `FirstOrder.Language.AbstractLogic.not_isCompact_omega1`, `FirstOrder.Language.AbstractLogic.not_hasCountableDLS_cardLogic`, `FirstOrder.Language.AbstractLogic.not_hasKarpProperty_cardLogic`

**Literature-linked results**

- *theorem, exact match* — Semantic model-existence and isomorphism-invariance properties: compactness, countable compactness, sentence/theory countable DLS, and Karp property. (5 declarations; Model-Theoretic Logics 2017; Barwise 1974; Ebbinghaus, Flum & Thomas 1994)
- *theorem, exact match* — Sequence characterization and finitary entailment for compact/countably compact logics, regularity+occurrence+DLS => Karp bridge, and failure separations for L_{omega_1,omega} and L(Q_kappa). (6 declarations; Ebbinghaus, Flum & Thomas 1994; Model-Theoretic Logics 2017; Keisler 1971)

**Sources**: [Model-Theoretic Logics 2017](https://doi.org/10.1017/9781316717158), *Model-Theoretic Logics*; [Ebbinghaus, Flum & Thomas 1994](https://doi.org/10.1007/978-1-4757-2355-7), *Mathematical Logic*; [Keisler 1971](https://doi.org/10.1016/s0049-237x(08)x7034-x), *Model Theory For Infinitary Logic*; [Barwise 1974](https://doi.org/10.1016/0003-4843(74)90016-3), *Axioms for abstract model theory*


### Abstract Model-Theoretic Logics, Elementary Classes, and the Expressive Preorder

`PaperLib.ModelTheory.AbstractLogic.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/AbstractLogic/Defs.lean) · 152 public theorems · 24 definitions · 1,234 lines

This module develops the foundational interface of abstract model theory following Lindström, Barwise, and Ebbinghaus–Flum–Thomas over single-sorted signatures (`FirstOrder.Language`) and structures:

1. **Bundled Abstract Logics (`FirstOrder.Language.AbstractLogic`)**: functorial sentence sets `ℒ.Sentence L` and renaming `ℒ.onSentence g` along `g : L →ᴸ L'`, with satisfaction `ℒ.Realize M φ` invariant under expansions (`g.IsExpansionOn M`) and isomorphisms (`M ≃[L] N`).
2. **Derived Semantics**: sentence equivalence (`AbstractLogic.SentenceEquiv`), elementary classes (`AbstractLogic.IsElementaryClass`), projective classes (`AbstractLogic.PCMem`), theories, satisfaction, pushforward, satisfiability, entailment, structure equivalence (`AbstractLogic.Equiv`), and complete theories (`AbstractLogic.completeTheory`).
3. **Expressive Preorder and Equivalence**: expressive reducibility (`AbstractLogic.ExpressivelyLe`) and expressive equivalence (`AbstractLogic.ExpressivelyEquiv`) across independent sentence universes, transferring elementary/projective classes, equivalence, and satisfiability.
4. **Canonical Logics and Strict Separations**: `AbstractLogic.firstOrder`, `AbstractLogic.infinitary`, `AbstractLogic.omega1`, and `AbstractLogic.cardLogic`, with expressive inclusions and universe-polymorphic strict separations over `pemptyLanguage`.

**Main declarations**

- `FirstOrder.Language.AbstractLogic`, `FirstOrder.Language.AbstractLogic.SentenceEquiv`, `FirstOrder.Language.AbstractLogic.IsElementaryClass`, `FirstOrder.Language.AbstractLogic.PCMem`
- `FirstOrder.Language.AbstractLogic.Theory`, `FirstOrder.Language.AbstractLogic.ModelsTheory`, `FirstOrder.Language.AbstractLogic.onTheory`, `FirstOrder.Language.AbstractLogic.IsSatisfiable`, `FirstOrder.Language.AbstractLogic.IsFinitelySatisfiable`, `FirstOrder.Language.AbstractLogic.Entails`, `FirstOrder.Language.AbstractLogic.Equiv`, `FirstOrder.Language.AbstractLogic.completeTheory`
- `FirstOrder.Language.AbstractLogic.ExpressivelyLe`, `FirstOrder.Language.AbstractLogic.ExpressivelyEquiv`
- `FirstOrder.Language.AbstractLogic.firstOrder`, `FirstOrder.Language.AbstractLogic.infinitary`, `FirstOrder.Language.AbstractLogic.omega1`, `FirstOrder.Language.AbstractLogic.cardLogic`
- `FirstOrder.Language.pemptyLanguage`, `FirstOrder.Language.cardLeSentence`, `FirstOrder.Language.finiteCarrierSentenceω`, `FirstOrder.Language.AbstractLogic.not_expressivelyLe_omega1_firstOrder`, `FirstOrder.Language.AbstractLogic.not_expressivelyLe_cardLogic_omega1`, `FirstOrder.Language.AbstractLogic.not_expressivelyLe_cardLogic_firstOrder`, `AbstractLogic.exists_countable_theory_omega1_isFinitelySatisfiable_and_not_isSatisfiable`, `AbstractLogic.exists_theory_omega1_isFinitelySatisfiable_and_not_isSatisfiable`

**Literature-linked results**

- *theorem, exact match* — Barwise/Lindstrom abstract logic bundle, elementary/PC classes, expressive comparison preorder, and instances L_{omega,omega}, L_{kappa,omega}, L_{omega_1,omega}, L(Q_kappa). (10 declarations; Barwise 1974; Model-Theoretic Logics 2017; Ebbinghaus, Flum & Thomas 1994)
- *theorem, exact match* — Non-definability of finiteness in FO, strict expressiveness hierarchy L_{omega,omega} &lt; L_{omega_1,omega}, cardinality quantifier separation, and failure of countable compactness in L_{omega_1,omega}. (4 declarations; Ebbinghaus, Flum & Thomas 1994; Keisler 1971; Model-Theoretic Logics 2017)

**Sources**: [Model-Theoretic Logics 2017](https://doi.org/10.1017/9781316717158), *Model-Theoretic Logics*; [Ebbinghaus, Flum & Thomas 1994](https://doi.org/10.1007/978-1-4757-2355-7), *Mathematical Logic*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Barwise 1974](https://doi.org/10.1016/0003-4843(74)90016-3), *Axioms for abstract model theory*; [Keisler 1971](https://doi.org/10.1016/s0049-237x(08)x7034-x), *Model Theory For Infinitary Logic*


### The $\mathcal{L}_{\kappa\omega}$ Infinitary Fragment, $L_{\infty\omega}$ Theories, and Diagrams

`PaperLib.ModelTheory.AbstractLogic.InfinitaryFragment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/AbstractLogic/InfinitaryFragment.lean) · 33 public theorems · 7 definitions · 446 lines

Defines the $\mathcal{L}_{\kappa\omega}$ syntactic fragment `BoundedFormulaInf.IsInfFormula` inside `FirstOrder.Language.BoundedFormulaInf`, generic $L_{\infty\omega}$ theories `FirstOrder.Language.TheoryInf` at an arbitrary branching index type `ι`, the bundled abstract logic `AbstractLogic.infFragment` for $\mathcal{L}_{\mu\omega}$, and the abstract diagram `AbstractLogic.diagTheory` of an `L`-structure `M` over `L[[M]]`.

**Main declarations**

- `FirstOrder.Language.BoundedFormulaInf.IsInfFormula`: inductive $\mathcal{L}_{\kappa\omega}$ fragment of `L.BoundedFormulaInf ι α n` (atomic formulas, negation, universal quantification, and infinitary disjunctions/conjunctions with `< κ`-sized branch range), closed under monotonicity in `κ`, `substBounds`, `inst`, `exs`, and `LHom.onBoundedFormulaInf`.
- `FirstOrder.Language.TheoryInf`, `TheoryInf.Model`, `TheoryInf.IsSatisfiableIn`, `TheoryInf.IsSatisfiable`: generic $L_{\infty\omega}$ theories over `ι` and their satisfaction API.
- `FirstOrder.Language.AbstractLogic.infFragment`: the abstract logic $\mathcal{L}_{\mu\omega}$ with branching carrier `ι` and `< μ`-sized conjunctions/disjunctions, equipped with `instIsNegationClosedInfFragment`.
- `FirstOrder.Language.AbstractLogic.diagTheory`: the complete `ℒ`-diagram $\mathrm{Diag}_{\mathcal{L}}(M)$ over `L[[M]]`, with `mem_diagTheory_iff` and `modelsTheory_diagTheory_self`.

**Literature-linked results**

- *theorem, exact match* — Syntactic L_{kappa,omega} fragment with &lt;kappa branching, infinitary theories, AbstractLogic.infFragment, and abstract diagrams. (6 declarations; Dickmann 1975; Keisler 1971; Karp 1964)
- *theorem, exact match* — Syntactic substitution and renaming stability of L_{kappa,omega} formulas and self-satisfaction of abstract model diagrams. (3 declarations; Dickmann 1975; Keisler 1971)

**Sources**: [Keisler 1971](https://doi.org/10.1016/s0049-237x(08)x7034-x), *Model Theory For Infinitary Logic*; [Dickmann 1975](https://doi.org/10.1016/s0049-237x(08)x7044-2), *Large Infinitary Languages - Model Theory*; [Karp 1964](https://doi.org/10.1016/s0049-237x(08)x7021-1), *Languages with Expressions of Infinite Length*


### Infinitary Quantifier Logic $\mathcal{L}_{\mu\nu}$ and Embedding of $\mathcal{L}_{\mu\omega}$

`PaperLib.ModelTheory.AbstractLogic.InfinitaryQuantifier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/AbstractLogic/InfinitaryQuantifier.lean) · 57 public theorems · 8 definitions · 759 lines

Develops the syntax and semantics of block-quantifier infinitary logic $\mathcal{L}_{\infty\infty}$ (`FirstOrder.Language.InfQuantFormula`), its cardinality-bounded fragment $\mathcal{L}_{\mu\nu}$ (`InfQuantFormula.IsInfQuantFormula`), the bundled abstract logic `AbstractLogic.infQuant`, and the semantics-preserving syntactic translation `BoundedFormulaInf.toInfQuant` witnessing $\mathcal{L}_{\mu\omega} \le_{\mathrm{expr}} \mathcal{L}_{\mu\nu}$ for $1 < \nu$.

**Main declarations**

- `FirstOrder.Language.InfQuantFormula`: formulas of $\mathcal{L}_{\infty\infty}$ over signature `L`, branching carrier `ι`, quantifier-block pool `γ`, and free-variable type `α`, with `InfQuantFormula.not`, `InfQuantFormula.Realize`, `InfQuantFormula.mapVar`, and `InfQuantFormula.onFormula`.
- `FirstOrder.Language.InfQuantFormula.IsInfQuantFormula`: the $\mathcal{L}_{\mu\nu}$ syntactic fragment with quantifier blocks `#S < ν` and conjunction/disjunction ranges `< μ`, closed under `mapVar` and `onFormula`.
- `FirstOrder.Language.AbstractLogic.infQuant`: the bundled abstract logic $\mathcal{L}_{\mu\nu}$, equipped with `instIsNegationClosedInfQuant`.
- `FirstOrder.Language.BoundedFormulaInf.toInfQuant`, `realize_toInfQuant`, `isInfQuantFormula_toInfQuant`, and `FirstOrder.Language.AbstractLogic.expressivelyLe_infFragment_infQuant`: translation from $\mathcal{L}_{\mu\omega}$ into $\mathcal{L}_{\mu\nu}$ when `1 < ν` and `Nonempty γ`.

**Literature-linked results**

- *theorem, exact match* — Karp block-quantifier infinitary formulas L_{infinity,infinity}, L_{mu,nu} fragment, AbstractLogic.infQuant, and translation from L_{mu,omega}. (4 declarations; Karp 1964; Dickmann 1975)
- *theorem, exact match* — Variable renaming, signature relabeling, semantics preservation of toInfQuant, and expressive embedding L_{mu,omega} &lt;=_expr L_{mu,nu}. (5 declarations; Karp 1964; Dickmann 1975)

**Sources**: [Karp 1964](https://doi.org/10.1016/s0049-237x(08)x7021-1), *Languages with Expressions of Infinite Length*; [Dickmann 1975](https://doi.org/10.1016/s0049-237x(08)x7044-2), *Large Infinitary Languages - Model Theory*; [Keisler 1971](https://doi.org/10.1016/s0049-237x(08)x7034-x), *Model Theory For Infinitary Logic*


### Bounded-Rank Separation and Lindström's Characterization Theorems

`PaperLib.ModelTheory.AbstractLogic.Lindstrom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/AbstractLogic/Lindstrom.lean) · 40 public theorems · 3 definitions · 836 lines

This module establishes bounded-rank separation and Lindström's characterization theorems for finitary first-order logic $\mathscr{L}_{\omega\omega}$ and infinitary logics $\mathscr{L}_{\iota\omega}$ / $\mathscr{L}_{\omega_1\omega}$ over single-sorted signatures (`FirstOrder.Language`) and structures:

1. **Bounded-Rank Separation and Sharpness of Regularity (`\label{lem:al-bounded-rank-separation}`)**:
- Over any finite signature `L` (`[Finite (Σ l, L.Functions l)]` and `[Finite (Σ l, L.Relations l)]`), every sentence `φ` of a countably compact regular Karp logic admits a uniform finite unnested quantifier-rank bound `k : ℕ` across all nonempty `L`-structures (`exists_bfEquiv_graphExpanded_bound`, `exists_unnestedBoundedRankEquiv_bound`, `exists_not_realize_and_not_realize_of_unnestedBoundedRankEquiv`) and is equivalent across all `L`-structures (including empty carriers when `L` is relational) to a finitary sentence `ψ : L.Sentence` (`exists_firstOrder_sentence_of_finite_signature`).
- Sharpness of regularity: the four-sentence finite-even-cardinality logic `AbstractLogic.evenFinite` is Boolean-closed, compact, and satisfies the Karp property, yet fails `firstOrder.ExpressivelyLe evenFinite` and admits no finite unnested rank bound over `pemptyLanguage` (`evenFinite_sharpness_summary`).
2. **Lindström's First Theorem and Maximality of $\mathscr{L}_{\omega\omega}$ (`\label{thm:al-lindstrom-first}`)**:
- Strict expressive extension (`AbstractLogic.ExpressivelyLt`) and its irreflexivity, asymmetry, transitivity, and canonical strict inclusions (`expressivelyLt_firstOrder_omega1`, `expressivelyLt_firstOrder_cardLogic`).
- For any regular abstract logic with finite occurrence, countable compactness plus either `HasCountableDLS` or `HasKarpProperty` is equivalent to expressive equivalence (and reducibility) to `AbstractLogic.firstOrder` across completely arbitrary universes (`lindstrom_first_countable_tfae`), extending to the five-way characterization including full compactness at carrier universes `max u v w` (`lindstrom_first_tfae`).
- Maximality of `AbstractLogic.firstOrder`: no regular logic with finite occurrence strictly extending `firstOrder` can satisfy both countable compactness (or compactness) and `HasCountableDLS` or `HasKarpProperty` (`not_isCountablyCompact_and_hasCountableDLS_of_expressivelyLt`, `not_isCountablyCompact_and_hasKarpProperty_of_expressivelyLt`, `not_isCompact_and_hasCountableDLS_of_expressivelyLt`).
3. **Karp–Lindström Characterizations of Infinitary Reducibility (`\label{thm:al-karp-lindstrom-infinitary}`)**:
- Universal infinitary subsumption of Karp logics: potential isomorphism of `L`-structures is equivalent to agreement in every Karp abstract logic, to agreement in `AbstractLogic.infinitary ι` for every `ι : Type w`, and to `TauCeti.InfEquivW` (`karp_lindstrom_potentialIso_tfae`, `potentialIso_iff_forall_hasKarpProperty_equiv`, `potentialIso_iff_forall_infinitary_equiv`, `equiv_of_infEquivW`).
- Countable-model characterization of $\mathscr{L}_{\omega_1\omega}$: canonical Scott sentences in `AbstractLogic.omega1` (`exists_omega1_scott_sentence`), three-way collapse of `ℒ`-equivalence, `omega1`-equivalence, and `L`-isomorphism on countable structures over any signature when `omega1.ExpressivelyLe ℒ` (`countable_equiv_omega1_tfae`), and global $\mathscr{L}_{\omega_1\omega}$-definability across all structures (including uncountable and empty carriers) for sentences with countably many countable models up to isomorphism (`HasCountablyManyCountableModels`, `exists_omega1_sentence_of_countable_models`, `exists_omega1_sentence_of_hasCountablyManyCountableModels`), together with `[Nontrivial]` positive and negative witnesses.

**Main declarations**

- `FirstOrder.Language.AbstractLogic.exists_bfEquiv_graphExpanded_bound`, `FirstOrder.Language.AbstractLogic.exists_unnestedBoundedRankEquiv_bound`, `AbstractLogic.exists_not_realize_and_not_realize_of_unnestedBoundedRankEquiv`, `FirstOrder.Language.AbstractLogic.exists_firstOrder_sentence_of_finite_signature`
- `FirstOrder.Language.AbstractLogic.instIsBooleanClosedEvenFinite`, `FirstOrder.Language.AbstractLogic.instIsCompactEvenFinite`, `FirstOrder.Language.AbstractLogic.instIsCountablyCompactEvenFinite`, `FirstOrder.Language.AbstractLogic.instHasKarpPropertyEvenFinite`, `FirstOrder.Language.AbstractLogic.evenFinite_sharpness_summary`
- `FirstOrder.Language.AbstractLogic.ExpressivelyLt`, `AbstractLogic.expressivelyLe_firstOrder_of_isCountablyCompact_of_hasKarpProperty`, `FirstOrder.Language.AbstractLogic.lindstrom_first_countable_tfae`, `FirstOrder.Language.AbstractLogic.lindstrom_first_tfae`, `FirstOrder.Language.AbstractLogic.not_isCountablyCompact_and_hasCountableDLS_of_expressivelyLt`, `FirstOrder.Language.AbstractLogic.not_isCountablyCompact_and_hasKarpProperty_of_expressivelyLt`, `FirstOrder.Language.AbstractLogic.not_isCompact_and_hasCountableDLS_of_expressivelyLt`
- `FirstOrder.Language.AbstractLogic.equiv_of_infEquivW`, `FirstOrder.Language.AbstractLogic.karp_lindstrom_potentialIso_tfae`, `FirstOrder.Language.AbstractLogic.potentialIso_iff_forall_hasKarpProperty_equiv`, `FirstOrder.Language.AbstractLogic.potentialIso_iff_forall_infinitary_equiv`
- `FirstOrder.Language.AbstractLogic.exists_omega1_scott_sentence`, `FirstOrder.Language.AbstractLogic.countable_equiv_omega1_tfae`, `FirstOrder.Language.AbstractLogic.HasCountablyManyCountableModels`, `FirstOrder.Language.AbstractLogic.exists_omega1_sentence_of_countable_models`, `FirstOrder.Language.AbstractLogic.exists_omega1_sentence_of_hasCountablyManyCountableModels`

**Literature-linked results**

- *theorem, exact match* — Strict expressive dominance and countable-model-count condition on abstract theories. (2 declarations; Ebbinghaus, Flum & Thomas 1994; Model-Theoretic Logics 2017)
- *theorem, exact match* — Bounded-rank separation, regularity sharpness witness, and Lindstrom's Characterization Theorems for first-order logic (countable compactness + DLS/Karp and full compactness + DLS). (6 declarations; Ebbinghaus, Flum & Thomas 1994; Model-Theoretic Logics 2017; Barwise 1974)
- *theorem, exact match* — Karp potential-isomorphism equivalence theorem and Scott's L_{omega_1,omega} isomorphism sentence theorem for countable models. (4 declarations; Karp 1964; Scott 2014; Keisler 1971)

**Sources**: [Ebbinghaus, Flum & Thomas 1994](https://doi.org/10.1007/978-1-4757-2355-7), *Mathematical Logic*; [Model-Theoretic Logics 2017](https://doi.org/10.1017/9781316717158), *Model-Theoretic Logics*; [Keisler 1971](https://doi.org/10.1016/s0049-237x(08)x7034-x), *Model Theory For Infinitary Logic*; [Barwise 1974](https://doi.org/10.1016/0003-4843(74)90016-3), *Axioms for abstract model theory*; [Karp 1964](https://doi.org/10.1016/s0049-237x(08)x7021-1), *Languages with Expressions of Infinite Length*; [Scott 2014](https://doi.org/10.1016/b978-0-7204-2233-7.50036-8), *LOGIC WITH DENUMERABLY LONG FORMULAS AND FINITE STRINGS OF QUANTIFIERS**The author is very much indebted to Carol Karp, E. G. K. Lopez-Escobar, and Czeslaw Ryll-Nardzewski for much stimulating correspondence and many interesting conversations on the topic of this paper.*


### Two-Structure Back-and-Forth Extension Coding over Finite Signatures

`PaperLib.ModelTheory.AbstractLogic.PairCoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/AbstractLogic/PairCoding.lean) · 37 public theorems · 22 definitions · 841 lines

This module constructs the finitary first-order pair-coding expansion underlying the bridge from the countable downward Löwenheim–Skolem property and regularity to Karp back-and-forth invariance over finite signatures (`L` with `[Finite (Σ l, L.Functions l)]` and `[Finite (Σ l, L.Relations l)]`):

1. **Pair-Coding Signature Expansion (`FirstOrder.Language.bfPairLanguage`)**: adjoins two disjoint copies of `L` via canonical inclusions `inlL` and `inrL`, unary predicates `bfLeftPred` ($P_1$), `bfRightPred` ($P_2$), and `bfIdxPred` ($I$), and a ternary slice-graph relation `bfGraphRel` ($G$), preserving finiteness and countability of symbol sets across all arities.
2. **Back-and-Forth Extension Sentence (`FirstOrder.Language.bfPairSentence`)**: a single finitary sentence $\Psi_{\mathrm{bf}}$ asserting that $P_1$ and $P_2$ cut out nonempty `L`-substructures `bfLeftSub` and `bfRightSub`, $I$ is nonempty, each $s \in I$ slices $G$ as the graph of a partial `L`-isomorphism between `L`-substructures of $P_1$ and $P_2$, and $I$ is closed under forth and back extensions with respect to slice inclusion.
3. **Backward Decoding and Forward Model Construction**: any model of `bfPairSentence L` decodes to `TauCeti.PotentialIso (bfLeftSub hW) (bfRightSub hW)` (`potentialIso_bfLeftSub_bfRightSub`, and `L`-isomorphism on countable models via `nonempty_equiv_bfLeftSub_bfRightSub_of_countable`), and any nonempty potentially isomorphic `L`-structures embed as `bfLeftSub` and `bfRightSub` inside a model of `bfPairSentence L` (`exists_bfPairSentence_model_of_potentialIso`), together with nontrivial positive and negative witnesses over `pemptyLanguage` (`exists_nontrivial_bfPairSentence_and_not`).

**Main declarations**

- `FirstOrder.Language.allLast`, `FirstOrder.Language.realize_allLast`, `FirstOrder.Language.predSubstructureSentence`, `FirstOrder.Language.realize_predSubstructureSentence`, `FirstOrder.Language.injSubEquiv`, `FirstOrder.Language.evalLeft`, `FirstOrder.Language.evalRight`
- `FirstOrder.Language.BfPairExtraRel`, `FirstOrder.Language.bfPairLanguage`, `FirstOrder.Language.inlL`, `FirstOrder.Language.inrL`
- `FirstOrder.Language.bfLeftPred`, `FirstOrder.Language.bfRightPred`, `FirstOrder.Language.bfIdxPred`, `FirstOrder.Language.bfGraphRel`
- `FirstOrder.Language.bfPairSentence`, `FirstOrder.Language.bfLeftSub`, `FirstOrder.Language.bfRightSub`
- `FirstOrder.Language.potentialIso_bfLeftSub_bfRightSub`, `FirstOrder.Language.nonempty_equiv_bfLeftSub_bfRightSub_of_countable`, `FirstOrder.Language.exists_bfPairSentence_model_of_potentialIso`, `FirstOrder.Language.exists_nontrivial_bfPairSentence_and_not`

**Literature-linked results**

- *theorem, exact match* — Disjoint two-structure pair-coding language expansion, substructure predicate axiom, and back-and-forth extension sentence. (3 declarations; Ebbinghaus, Flum & Thomas 1994; Model-Theoretic Logics 2017)
- *theorem, exact match* — Potential isomorphism extraction from models of bfPairSentence, countable Cantor-style isomorphism, and forward model construction. (3 declarations; Ebbinghaus, Flum & Thomas 1994; Model-Theoretic Logics 2017; Barwise 1974)

**Sources**: [Ebbinghaus, Flum & Thomas 1994](https://doi.org/10.1007/978-1-4757-2355-7), *Mathematical Logic*; [Model-Theoretic Logics 2017](https://doi.org/10.1017/9781316717158), *Model-Theoretic Logics*; [Barwise 1974](https://doi.org/10.1016/0003-4843(74)90016-3), *Axioms for abstract model theory*


### Derived Closure Properties, Expressive Invariance, and Formula Relativization

`PaperLib.ModelTheory.AbstractLogic.Regular.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/AbstractLogic/Regular/Basic.lean) · 38 public theorems · 2 definitions · 526 lines

Derived Boolean and quantifier closure properties of abstract logics, invariance of all closure and regularity classes under `AbstractLogic.ExpressivelyEquiv`, and recursive formula relativizations to substructures for finitary (`BoundedFormula.relativize`) and infinitary (`BoundedFormulaInf.relativize`) formulas.

**Main declarations**

- `FirstOrder.Language.AbstractLogic.instIsDisjunctionClosedOfIsBooleanClosed`, `FirstOrder.Language.AbstractLogic.IsBooleanClosed.exists_imp`, `FirstOrder.Language.AbstractLogic.IsBooleanClosed.exists_bot`, `FirstOrder.Language.AbstractLogic.IsBooleanClosed.exists_finset_conj`, `FirstOrder.Language.AbstractLogic.IsBooleanClosed.exists_finite_conj`, `FirstOrder.Language.AbstractLogic.IsBooleanClosed.exists_finset_disj`, `FirstOrder.Language.AbstractLogic.IsBooleanClosed.exists_finite_disj`, `FirstOrder.Language.AbstractLogic.instIsUniversallyClosedOfIsNegationClosed`
- `FirstOrder.Language.AbstractLogic.ExpressivelyEquiv.isNegationClosed_iff`, `FirstOrder.Language.AbstractLogic.ExpressivelyEquiv.isConjunctionClosed_iff`, `FirstOrder.Language.AbstractLogic.ExpressivelyEquiv.isDisjunctionClosed_iff`, `FirstOrder.Language.AbstractLogic.ExpressivelyEquiv.hasTopSentence_iff`, `FirstOrder.Language.AbstractLogic.ExpressivelyEquiv.isBooleanClosed_iff`, `FirstOrder.Language.AbstractLogic.ExpressivelyEquiv.isExistentiallyClosed_iff`, `FirstOrder.Language.AbstractLogic.ExpressivelyEquiv.isUniversallyClosed_iff`, `FirstOrder.Language.AbstractLogic.ExpressivelyEquiv.hasFiniteOccurrence_iff`, `FirstOrder.Language.AbstractLogic.ExpressivelyEquiv.hasRelativization_iff`, `FirstOrder.Language.AbstractLogic.ExpressivelyEquiv.isRegular_iff`
- `FirstOrder.Language.BoundedFormula.relativize`, `FirstOrder.Language.BoundedFormula.realize_relativize_iff`, `FirstOrder.Language.Sentence.realize_relativize_iff`, `FirstOrder.Language.BoundedFormulaInf.relativize`, `FirstOrder.Language.BoundedFormulaInf.realize_relativize_iff`, `FirstOrder.Language.SentenceInf.realize_relativize_iff`

**Literature-linked results**

- *theorem, exact match* — Syntactic relativization of finitary and infinitary bounded formulas to a unary substructure predicate. (2 declarations; Ebbinghaus, Flum & Thomas 1994; Barwise 1974; Keisler 1971)
- *theorem, exact match* — Finite Boolean closure consequences, expressive-equivalence invariance of regularity, and semantic relativization correctness. (6 declarations; Ebbinghaus, Flum & Thomas 1994; Barwise 1974; Model-Theoretic Logics 2017)

**Sources**: [Ebbinghaus, Flum & Thomas 1994](https://doi.org/10.1007/978-1-4757-2355-7), *Mathematical Logic*; [Model-Theoretic Logics 2017](https://doi.org/10.1017/9781316717158), *Model-Theoretic Logics*; [Keisler 1971](https://doi.org/10.1016/s0049-237x(08)x7034-x), *Model Theory For Infinitary Logic*; [Barwise 1974](https://doi.org/10.1016/0003-4843(74)90016-3), *Axioms for abstract model theory*


### Unary-Predicate Expansions and Closure `Prop`-Classes on Abstract Logics

`PaperLib.ModelTheory.AbstractLogic.Regular.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/AbstractLogic/Regular/Defs.lean) · 34 public theorems · 20 definitions · 455 lines

Unary-predicate and single-constant signature expansions and semantic sentence-level closure `Prop`-classes on `FirstOrder.Language.AbstractLogic`, following Lindström, Barwise, and Ebbinghaus–Flum–Thomas over single-sorted signatures (`FirstOrder.Language`) and structures.

**Main declarations**

- `FirstOrder.Language.unaryPredLanguage`, `FirstOrder.Language.withUnaryPred`, `FirstOrder.Language.lhomWithUnaryPred`, `FirstOrder.Language.unaryPredStructure`, `FirstOrder.Language.withUnaryPredStructure`, `FirstOrder.Language.unaryPredSymbol`, `FirstOrder.Language.withUnaryPredSymbol`, `FirstOrder.Language.lhomFromUnaryPred`, `FirstOrder.Language.lhomFromWithUnaryPred`, `FirstOrder.Language.reduct_lhomFromWithUnaryPred`, `FirstOrder.Language.singleConstExpansion`
- `FirstOrder.Language.AbstractLogic.IsNegationClosed`, `FirstOrder.Language.AbstractLogic.IsConjunctionClosed`, `FirstOrder.Language.AbstractLogic.IsDisjunctionClosed`, `FirstOrder.Language.AbstractLogic.HasTopSentence`, `FirstOrder.Language.AbstractLogic.IsBooleanClosed`, `FirstOrder.Language.AbstractLogic.IsExistentiallyClosed`, `FirstOrder.Language.AbstractLogic.IsUniversallyClosed`, `FirstOrder.Language.AbstractLogic.HasFiniteOccurrence`, `FirstOrder.Language.AbstractLogic.HasRelativization`, `FirstOrder.Language.AbstractLogic.HasRelativization.exists_relativize_along`, `FirstOrder.Language.AbstractLogic.IsRegular`

**Literature-linked results**

- *theorem, exact match* — Unary-predicate and constant expansions together with Barwise-Ebbinghaus regularity and Boolean/quantifier closure properties. (10 declarations; Barwise 1974; Model-Theoretic Logics 2017; Ebbinghaus, Flum & Thomas 1994)
- *theorem, exact match* — Injectivity of unary-predicate expansion embeddings and relativized sentence extraction. (2 declarations; Ebbinghaus, Flum & Thomas 1994; Barwise 1974)

**Sources**: [Model-Theoretic Logics 2017](https://doi.org/10.1017/9781316717158), *Model-Theoretic Logics*; [Ebbinghaus, Flum & Thomas 1994](https://doi.org/10.1007/978-1-4757-2355-7), *Mathematical Logic*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Barwise 1974](https://doi.org/10.1016/0003-4843(74)90016-3), *Axioms for abstract model theory*


### Canonical Regularity Instances and Closure Separation Witnesses

`PaperLib.ModelTheory.AbstractLogic.Regular.Examples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/AbstractLogic/Regular/Examples.lean) · 15 public theorems · 4 definitions · 571 lines

Canonical regularity and closure instances for `AbstractLogic.firstOrder`, `AbstractLogic.infinitary`, and `AbstractLogic.omega1`, failure of finite occurrence for `AbstractLogic.omega1` over `natUnaryLanguage` on `ULift.{w} Bool`, and the positive existential fragment `AbstractLogic.posExistential` separating conjunction/disjunction/existential/finite- occurrence closure from negation closure.

**Main declarations**

- `FirstOrder.Language.natUnaryLanguage`, `FirstOrder.Language.natUnaryStructure`, `FirstOrder.Language.natUnarySymbol`
- `FirstOrder.Language.AbstractLogic.instIsRegularFirstOrder`, `FirstOrder.Language.AbstractLogic.instHasFiniteOccurrenceFirstOrder`, `FirstOrder.Language.AbstractLogic.instIsRegularInfinitary`, `FirstOrder.Language.AbstractLogic.instIsRegularOmega1`, `FirstOrder.Language.AbstractLogic.exists_countable_conj_omega1`, `FirstOrder.Language.AbstractLogic.exists_countable_disj_omega1`, `FirstOrder.Language.AbstractLogic.not_hasFiniteOccurrence_omega1`
- `FirstOrder.Language.AbstractLogic.posExistential`, `FirstOrder.Language.AbstractLogic.not_isNegationClosed_posExistential`, `FirstOrder.Language.AbstractLogic.exists_nontrivial_regular_and_closure_separations`

**Literature-linked results**

- *theorem, exact match* — Countable unary-predicate signature for infinitary non-finite-occurrence separation and the positive existential abstract logic. (3 declarations; Ebbinghaus, Flum & Thomas 1994; Keisler 1971; Model-Theoretic Logics 2017)
- *theorem, exact match* — Failure of finite occurrence property for L_{omega_1,omega} over natUnaryLanguage and non-negation-closed positive-existential separation. (6 declarations; Ebbinghaus, Flum & Thomas 1994; Model-Theoretic Logics 2017; Barwise 1974)

**Sources**: [Ebbinghaus, Flum & Thomas 1994](https://doi.org/10.1007/978-1-4757-2355-7), *Mathematical Logic*; [Model-Theoretic Logics 2017](https://doi.org/10.1017/9781316717158), *Model-Theoretic Logics*; [Keisler 1971](https://doi.org/10.1016/s0049-237x(08)x7034-x), *Model Theory For Infinitary Logic*; [Barwise 1974](https://doi.org/10.1016/0003-4843(74)90016-3), *Axioms for abstract model theory*


