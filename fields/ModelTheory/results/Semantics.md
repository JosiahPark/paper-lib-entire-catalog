# Semantics

Area `PaperLib.ModelTheory.Semantics` of DeepMind's PaperLib: 31 modules, 1,267 public theorems, 332 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AxiomaticClass` | 39 | Axiomatic Classes (`EC_Δ`) and the Frayne–Morel–Scott Theorem |
| `Diagram/Basic` | 28 | Positive and Robinson Diagrams, Universal Consequences, and Morphism Equivalences |
| `Diagram/Examples` | 12 | Strict Hierarchy of Diagrams and Łoś–Tarski Witness on Nontrivial Rings |
| `Diagram/LosTarski` | 18 | Universal Diagram Embeddability and the Łoś–Tarski Preservation Theorem |
| `DirectPower` | 60 | Direct Power Semantics, Positive Horn Preservation, and Feferman–Vaught Decomposition |
| `ElementaryDiagramRobinson/RobinsonCraigBeth` | 51 | Diagrams, Robinson's Joint Consistency, Craig Interpolation, and Beth Definability |
| `EquivalenceRelativization` | 21 | Two-Class Equivalence Relativization of Quantified Boolean Formulas |
| `ExistentialNormalForm` | 62 | Existential Disjunctive Normal Form and Atomic Filtering in Direct Products |
| `FirstOrderBeth` | 5 | Finitary First-Order Beth Definability for Valued Fields |
| `GuardedAmalgamation` | 43 | Tree-Like Guarded Bisimulation Amalgamation |
| `GuardedCraigInterpolation` | 1 | Weak Craig Interpolation for the Guarded Fragment |
| `GuardedSublanguage` | 50 | Sublanguage Reductions and First-Order Translation for the Guarded Fragment |
| `Interpolation/Definability/Basic` | 32 | Implicit and Explicit Definability and Padoa's Method in $L_{\omega_1\omega}$ |
| `Interpolation/Definability/Beth` | 20 | Beth Definability in $L_{\omega_1\omega}$ and Definability Witnesses |
| `Interpolation/Lyndon/Interpolation` | 3 | Lyndon Polarity-Sensitive Interpolation in $L_{\omega_1\omega}$ |
| `Interpolation/Lyndon/Monotonicity` | 2 | Signed Monotonicity Characterization in $L_{\omega_1\omega}$ |
| `Interpolation/Lyndon/Positivity` | 43 | Relational Positivity, Homomorphism Preservation, Strict Positivity, and Witnesses |
| `Interpolation/MonotoneBorel` | 48 | Bianalytic López–Escobar Equivalence and Signed Monotone Borel Definability |
| `Interpolation/Robinson` | 41 | Robinson's Joint Consistency Theorem and Malitz's Interpolation Duals for `L_{ω₁ω}` |
| `Lindenbaum/Basic` | 45 | The Lindenbaum–Tarski Boolean Algebra: Construction and Functoriality |
| `Lindenbaum/Examples` | 12 | Nontrivial Complete and Incomplete Witnesses for Lindenbaum–Tarski Algebras |
| `Lindenbaum/Quantifiers` | 28 | Quantifier Adjunctions, Satisfiability, and Completeness on Lindenbaum–Tarski Algebras |
| `Lindenbaum/StoneDuality` | 17 | Stone Duality Between Formula Lindenbaum–Tarski Algebras and Type Spaces |
| `Locality` | 152 | Free-Variable and Symbol Locality of First-Order Realization |
| `ParametricValuedBeth` | 13 | Parametric Beth Definability for Valued Fields |
| `Preservation` | 95 | Positive Homomorphism Preservation, Direct Products, and Horn Formulas |
| `ProductFiniteSubset` | 8 | Feferman–Vaught Finite-Subset Preservation for Direct Products |
| `RelativizedPreservation` | 8 | Homomorphism and Monotonicity Preservation of Relativized Positive Existential Formulas |
| `Semiring` | 115 | Semiring Semantics of First-Order Logic |
| `SemiringSyntax` | 127 | Negation Normal Form Syntax and Instantiated Literals for Semiring Semantics |
| `TarskiUnionpreservation/KeislerSandwichVaught` | 68 | Chang–Łoś–Suszko Preservation, Łoś–Vaught Test, and Feferman–Vaught Theorems |

### Axiomatic Classes (`EC_Δ`) and the Frayne–Morel–Scott Theorem

`PaperLib.ModelTheory.Semantics.AxiomaticClass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Semantics/AxiomaticClass.lean) · 39 public theorems · 10 definitions · 922 lines

This module formalizes axiomatic classes (`IsAxiomaticClass`, i.e., classes of first-order structures defined by a theory `T : L.Theory`), their semantic closure properties under isomorphisms, ultraproducts, and elementary substructures (including empty-structure semantics), the Frayne–Morel–Scott characterization theorem, and concrete positive, separation, and sharpness witnesses, strictly under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `FirstOrder.Language.IsAxiomaticClass`: predicate characterizing axiomatic classes (`EC_Δ`) of `L`-structures in `Type w`.
- `FirstOrder.Language.ClosedUnderEquiv`, `FirstOrder.Language.ClosedUnderNonemptyUltraproduct`, `FirstOrder.Language.ClosedUnderUltraproduct`, `FirstOrder.Language.ClosedUnderElementarySubstructure`: semantic closure predicates.
- `FirstOrder.Language.Equiv.ofIsEmpty`, `FirstOrder.Language.Equiv.ofIsEmptyOfElementarilyEquivalent`: `L`-isomorphisms between empty structures.
- `FirstOrder.Language.ElementaryEmbedding.equivElemRange`: canonical `L`-isomorphism between the domain of an elementary embedding and its elementary range substructure.

**Main results**

- `FirstOrder.Language.Ultraproduct.isEmpty_of_exists_isEmpty`, `FirstOrder.Language.Ultraproduct.sentence_realize_of_isEmpty`: empty-fiber ultraproduct collapse and Łoś's theorem for uniformly empty families.
- `FirstOrder.Language.IsAxiomaticClass.closedUnderEquiv`, `FirstOrder.Language.IsAxiomaticClass.closedUnderUltraproduct`, `FirstOrder.Language.IsAxiomaticClass.closedUnderNonemptyUltraproduct`, `FirstOrder.Language.IsAxiomaticClass.closedUnderRawUltraproduct`, `FirstOrder.Language.IsAxiomaticClass.closedUnderElementarySubstructure`: necessity of semantic closure conditions for axiomatic classes.
- `FirstOrder.Language.isAxiomaticClass_iff_closed`, `FirstOrder.Language.isAxiomaticClass_iff_closed'`, `FirstOrder.Language.isAxiomaticClass_iff_closed_of_nonempty`, `FirstOrder.Language.isAxiomaticClass_iff_closed_of_isEmpty_relations_zero`: the Frayne–Morel–Scott characterization of axiomatic classes.
- `FirstOrder.Language.isAxiomaticClass_models_lattice`, `FirstOrder.Language.isAxiomaticClass_infinite_pemptyLanguage`, `FirstOrder.Language.not_isElementaryClass_firstOrder_infinite_pemptyLanguage`, `FirstOrder.Language.not_closedUnderNonemptyUltraproduct_finite_pemptyLanguage`, `FirstOrder.Language.not_isAxiomaticClass_finite_pemptyLanguage`, `FirstOrder.Language.not_closedUnderElementarySubstructure_uncountable_pemptyLanguage`, `FirstOrder.Language.not_isAxiomaticClass_uncountable_pemptyLanguage`, `FirstOrder.Language.exists_isAxiomaticClass_not_closedUnderMixedProduct`, `FirstOrder.Language.exists_closedNonemptyUltraproduct_not_isAxiomaticClass`: positive, separation (`EC ⊊ EC_Δ`), and sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Axiomatic classes (EC_Delta) and semantic closure predicates under L-isomorphisms, ultraproducts (nonempty and uniform), and elementary substructures. (5 declarations; Frayne, Morel & Scott 1962; Hodges 1993; Chang & Keisler 1990)
- *theorem, close match* — Empty-fiber adaptation of Los's ultraproduct theorem for sentences when all fiber structures are empty. (2 declarations; Łoś 1955; Chang & Keisler 1990)
- *theorem, exact match* — Frayne-Morel-Scott characterization theorem: a class of L-structures is axiomatic (EC_Delta) iff it is closed under isomorphisms, ultraproducts, and elementary substructures (with nonempty and 0-ary-relation-free variants). (8 declarations; Frayne, Morel & Scott 1962; Hodges 1993; Chang & Keisler 1990)
- *theorem, narrower than source* — Small-language specialization of Frayne-Morel-Scott and classical pure-set separation witnesses (infinite sets are EC_Delta but not EC; finite and uncountable sets fail ultraproduct / elementary-substructure closure). (7 declarations; Frayne, Morel & Scott 1962; Chang & Keisler 1990)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Chang & Keisler 1990](https://doi.org/10.1016/s0049-237x(08)x7004-1), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Frayne, Morel & Scott 1962](https://doi.org/10.4064/fm-51-3-195-228), *Reduced direct products*; [Łoś 1955](https://doi.org/10.1016/s0049-237x(09)70306-4), *Quelques remarques, théorèmes et problèmes sur les classes définissables d'algèbres*


### Positive and Robinson Diagrams, Universal Consequences, and Morphism Equivalences

`PaperLib.ModelTheory.Semantics.Diagram.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Semantics/Diagram/Basic.lean) · 28 public theorems · 8 definitions · 484 lines

This module defines the positive (atomic) diagram $\mathrm{Diag}^+_{\mathcal{L}}(M)$, the Robinson (quantifier-free) diagram $\mathrm{Diag}_{\mathcal{L}}(M)$, and the universal consequences $T_{\forall}$ of a first-order theory $T$, and establishes the canonical bijections between homomorphisms, embeddings, and elementary embeddings $M \to N$ and $\mathcal{L}_M$-expansions of $N$ modeling the corresponding diagram of $M$.

**Main declarations**

- `FirstOrder.Language.positiveDiagram`, `FirstOrder.Language.diagram`, `FirstOrder.Language.Theory.universalConsequences`: the positive (atomic) diagram $\mathrm{Diag}^+_{\mathcal{L}}(M)$, the Robinson (quantifier-free) diagram $\mathrm{Diag}_{\mathcal{L}}(M)$, and the universal consequences $T_{\forall}$ of a theory $T$.
- `FirstOrder.Language.BoundedFormula.IsAtomic.realize_hom`, `FirstOrder.Language.Hom.ofModelsPositiveDiagram`, `FirstOrder.Language.Hom.models_positiveDiagram`, `FirstOrder.Language.Hom.equivModelsPositiveDiagram`: forward preservation of atomic formulas along homomorphisms and canonical bijection between $\mathcal{L}$-homomorphisms $M \to N$ and $\mathcal{L}_M$-expansions of $N$ modeling $\mathrm{Diag}^+_{\mathcal{L}}(M)$.
- `FirstOrder.Language.Embedding.ofModelsDiagram`, `FirstOrder.Language.Embedding.models_diagram`, `FirstOrder.Language.Embedding.equivModelsDiagram`: canonical bijection between $\mathcal{L}$-embeddings $M \hookrightarrow N$ and $\mathcal{L}_M$-expansions of $N$ modeling $\mathrm{Diag}_{\mathcal{L}}(M)$.
- `FirstOrder.Language.ElementaryEmbedding.models_elementaryDiagram`, `FirstOrder.Language.ElementaryEmbedding.equivModelsElementaryDiagram`: converse diagram model theorem and canonical bijection between elementary $\mathcal{L}$-embeddings $M \hookrightarrow_{\mathrm{el}} N$ and $\mathcal{L}_M$-expansions of $N$ modeling $\mathrm{Diag}^{\mathrm{el}}_{\mathcal{L}}(M)$.

**Literature-linked results**

- *theorem, exact match* — Positive diagram Diag^+(M), Robinson quantifier-free diagram Diag(M), universal consequences T_forall, and diagram-lemma equivalences with homomorphisms, embeddings, and elementary embeddings. (8 declarations; Robinson 1951; Hodges 1993; Tent & Ziegler 2012)
- *theorem, exact match* — Diagram inclusion hierarchy, forward preservation of atomic formulas along homomorphisms, and Robinson's diagram lemma for homomorphisms, embeddings, and elementary embeddings. (7 declarations; Robinson 1951; Hodges 1993; Tent & Ziegler 2012)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Robinson 1951](https://doi.org/10.1016/s0049-237x(08)x7062-4), *On the Metamathematics of Algebra*; [Robinson 1963](https://doi.org/10.1016/s0049-237x(08)x7020-x), *Introduction to Model Theory and to the Metamathematics of Algebra*


### Strict Hierarchy of Diagrams and Łoś–Tarski Witness on Nontrivial Rings

`PaperLib.ModelTheory.Semantics.Diagram.Examples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Semantics/Diagram/Examples.lean) · 12 public theorems · 1 definitions · 268 lines

This module exhibits concrete ring-theoretic separation witnesses over `FirstOrder.Language.ring` showing the strict inclusions $\mathrm{Diag}^+_{\mathcal{L}_{\mathrm{ring}}}(\mathbb{Z}) \subsetneq \mathrm{Diag}_{\mathcal{L}_{\mathrm{ring}}}(\mathbb{Z}) \subsetneq \mathrm{Diag}^{\mathrm{el}}_{\mathcal{L}_{\mathrm{ring}}}(\mathbb{Z})$ via $\mathbb{Z}/2\mathbb{Z}$ and $\mathbb{Q}$, together with a non-tautology witness for the Łoś–Tarski theorem showing that $\exists x\, (x + x = 1)$ is not equivalent over $\emptyset$ to any universal sentence.

**Main declarations**

- `FirstOrder.Language.ringHomEquiv`, `FirstOrder.Language.ringHomEquiv_def`, `FirstOrder.Language.ringHomEquiv_apply`, `FirstOrder.Language.ringHomEquiv_symm_apply`: canonical equivalence between `Language.ring`-homomorphisms and ring homomorphisms.
- `FirstOrder.Language.zmodTwo_models_positiveDiagram_int`, `FirstOrder.Language.zmodTwo_not_models_diagram_int`, `FirstOrder.Language.positiveDiagram_ssubset_diagram_int`, `FirstOrder.Language.rat_models_diagram_int`, `FirstOrder.Language.rat_not_models_elementaryDiagram_int`, `FirstOrder.Language.diagram_ssubset_elementaryDiagram_int`, `FirstOrder.Language.exists_nontrivial_models_positiveDiagram_not_diagram`, `FirstOrder.Language.exists_nontrivial_models_diagram_not_elementaryDiagram`, `FirstOrder.Language.not_exists_isUniversal_iff_double_eq_one_ring`: strict separation witnesses on $\mathbb{Z}$, $\mathbb{Z}/2\mathbb{Z}$, and $\mathbb{Q}$ over `Language.ring`.

**Literature-linked results**

- *theorem, exact match* — Canonical equivalence between first-order Language.ring homomorphisms and ring homomorphisms. (1 declaration; Hodges 1993; Tent & Ziegler 2012)
- *theorem, narrower than source* — Strict inclusion witnesses Diag^+(Z) &lt; Diag(Z) &lt; Diag^{el}(Z) via Z -> Z/2Z and Z -> Q, and Los-Tarski witness showing exists x, x + x = 1 is not equivalent to any universal ring sentence. (9 declarations; Hodges 1993; Łoś 1955; Tarski 1954)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Łoś 1955](https://doi.org/10.4064/fm-42-1-38-54), *On the extending of models (I)*; [Tarski 1954](https://doi.org/10.1016/s1385-7258(54)50074-0), *Contributions to the Theory of Models. I*


### Universal Diagram Embeddability and the Łoś–Tarski Preservation Theorem

`PaperLib.ModelTheory.Semantics.Diagram.LosTarski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Semantics/Diagram/LosTarski.lean) · 18 public theorems · 0 definitions · 519 lines

This module establishes the universal diagram embeddability criterion relating $M \models T_{\forall}$, satisfiability of $T_M \cup \mathrm{Diag}_{\mathcal{L}}(M)$, and embeddability of $M$ into a nonempty model of $T$, develops prenex universal conjunctions, and proves the Łoś–Tarski substructure preservation theorem for first-order sentences and theories across arbitrary universes.

**Main declarations**

- `FirstOrder.Language.Embedding.model_universalConsequences`, `FirstOrder.Language.Theory.model_universalConsequences_iff_isSatisfiable_diagram`, `FirstOrder.Language.Theory.isSatisfiable_diagram_iff_exists_embedding`, `FirstOrder.Language.Theory.model_universalConsequences_iff_exists_embedding`, `FirstOrder.Language.Theory.universalConsequences_tfae`: the three-way universal diagram embeddability equivalence between $M \models T_{\forall}$, satisfiability of $T_M \cup \mathrm{Diag}_{\mathcal{L}}(M)$, and embeddability of $M$ into a nonempty model of $T$.
- `FirstOrder.Language.BoundedFormula.IsUniversal.castLE`, `FirstOrder.Language.BoundedFormula.IsUniversal.liftAt`, `FirstOrder.Language.BoundedFormula.IsUniversal.exists_inf`, `FirstOrder.Language.Theory.exists_isUniversal_iff_finset`, `FirstOrder.Language.Theory.models_of_embedding_of_iff_isUniversal`, `FirstOrder.Language.Theory.los_tarski_sentence_iff`, `FirstOrder.Language.Theory.los_tarski_sentence_ulift_iff`, `FirstOrder.Language.Theory.models_of_embedding_iff_forall_substructure`, `FirstOrder.Language.Theory.models_of_embedding_iff_universalConsequences`, `FirstOrder.Language.Theory.models_of_embedding_iff_exists_isUniversal`, `FirstOrder.Language.Theory.los_tarski_tfae`, `FirstOrder.Language.Theory.models_of_universalConsequences_any_universe`, `FirstOrder.Language.Theory.models_of_embedding_any_universe`: prenex universal conjunctions and the Łoś–Tarski substructure preservation theorem for sentences and theories.

**Literature-linked results**

- *theorem, exact match* — Universal embeddability criterion: M |= T_forall iff T_M union Diag(M) is satisfiable iff M embeds into a model of T. (5 declarations; Robinson 1951; Hodges 1993; Tent & Ziegler 2012)
- *theorem, exact match* — Los-Tarski preservation theorem: a first-order sentence (or theory) is preserved downward under substructures/embeddings iff it is equivalent to a universal sentence (or universal theory T_forall). (8 declarations; Łoś 1955; Tarski 1954; Tarski 1954; Hodges 1993)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Chang & Keisler 1990](https://doi.org/10.1016/s0049-237x(08)x7004-1), *Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Robinson 1951](https://doi.org/10.1016/s0049-237x(08)x7062-4), *On the Metamathematics of Algebra*; [Łoś 1955](https://doi.org/10.4064/fm-42-1-38-54), *On the extending of models (I)*; [Tarski 1954](https://doi.org/10.1016/s1385-7258(54)50074-0), *Contributions to the Theory of Models. I*; [Tarski 1954](https://doi.org/10.1016/s1385-7258(54)50075-2), *Contributions to the Theory of Models. II*


### Direct Power Semantics, Positive Horn Preservation, and Feferman–Vaught Decomposition

`PaperLib.ModelTheory.Semantics.DirectPower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Semantics/DirectPower.lean) · 60 public theorems · 16 definitions · 858 lines

This module develops three closely connected components of the model theory of direct products and direct powers over an arbitrary first-order language `L`:

1. **Positive Horn formulas (`BoundedFormula.IsPositiveHorn`)**: the smallest syntactic fragment generated from atomic formulas by binary conjunction `⊓`, existential quantification `ex`, and universal quantification `all`. Every positive Horn formula is simultaneously positive and strict Horn. Over any indexed family `(M i)` of nonempty `L`-structures, positive Horn bounded formulas, sentences, and direct powers satisfy a full coordinatewise equivalence (`realize_pi_iff`, `realize_power_iff`), strengthening McKinsey–Horn forward preservation to a biconditional.
2. **Boolean-valued direct-power semantics (`BoundedFormula.bvRealizeSub`, `BoundedFormula.bvRealize`)**: given an `L`-structure `A`, an index set `I`, and an arbitrary subdomain `N : Set (I → A)`, each bounded formula is assigned a truth-value subset of `I` in the complete Boolean algebra `Set I` by interpreting quantifiers as indexed intersections and unions over `N`. Whenever `N` contains all constant functions `Set.range (Function.const I)`, the Boolean truth value collapses pointwise to the set of coordinates satisfying the formula (`bvRealizeSub_eq_setOf_realize`), yielding diagonal embedding transfer (`Formula.bvModelsSub_const_iff`, `Sentence.bvModelsSub_iff`, `Theory.bvModelsSub_iff`) for nonempty `I`.
3. **Feferman–Vaught theorem for direct products (`BoundedFormula.exists_fefermanVaught_determining`, `BoundedFormula.fefermanVaught`)**: for every bounded formula `φ : L.BoundedFormula α n`, there exist finitely many determining bounded formulas `θ : Fin m → L.BoundedFormula α n` such that realization of `φ` in any indexed direct product `∀ i, M i` depends solely on the tuple of truth-value subsets `{i | (θ j).Realize v_i xs_i} : Set ι` (and, equivalently, is determined by a predicate on `Fin m → Set ι` independent of the structures and valuations).

**Main declarations**

- `FirstOrder.Language.BoundedFormula.IsPositiveHorn`, `FirstOrder.Language.BoundedFormula.IsAtomic.isPositiveHorn`, `FirstOrder.Language.BoundedFormula.IsPositiveHorn.isStrictHorn`, `FirstOrder.Language.BoundedFormula.IsPositiveHorn.isPositive`, `FirstOrder.Language.BoundedFormula.IsPositiveHorn.isHorn`, `FirstOrder.Language.BoundedFormula.IsPositiveHorn.realize_pi_iff`, `FirstOrder.Language.Sentence.IsPositiveHorn.realize_pi_iff`, `FirstOrder.Language.BoundedFormula.IsPositiveHorn.realize_power_iff`, `FirstOrder.Language.Sentence.IsPositiveHorn.realize_power_iff`.
- `FirstOrder.Language.BoundedFormula.bvRealizeSub`, `FirstOrder.Language.BoundedFormula.bvRealize`, `FirstOrder.Language.Formula.bvRealizeSub`, `FirstOrder.Language.Formula.bvRealize`, `FirstOrder.Language.Sentence.bvRealizeSub`, `FirstOrder.Language.Sentence.bvRealize`, `FirstOrder.Language.Formula.bvModelsSub`, `FirstOrder.Language.Formula.bvModels`, `FirstOrder.Language.Sentence.bvModelsSub`, `FirstOrder.Language.Sentence.bvModels`, `FirstOrder.Language.Theory.bvModelsSub`, `FirstOrder.Language.Theory.bvModels`, `FirstOrder.Language.BoundedFormula.bvRealizeSub_eq_setOf_realize`, `FirstOrder.Language.BoundedFormula.bvRealize_eq_setOf_realize`, `FirstOrder.Language.BoundedFormula.bvRealizeSub_eq_bvRealize`, `FirstOrder.Language.Formula.bvModelsSub_const_iff`, `FirstOrder.Language.Sentence.bvModelsSub_iff`, `FirstOrder.Language.Theory.bvModelsSub_iff`, `FirstOrder.Language.Sentence.bvModels_iff`, `FirstOrder.Language.Theory.bvModels_iff`.
- `FirstOrder.Language.BoundedFormula.exists_fefermanVaught_determining`, `FirstOrder.Language.Formula.exists_fefermanVaught_determining`, `FirstOrder.Language.Sentence.exists_fefermanVaught_determining`, `FirstOrder.Language.BoundedFormula.fefermanVaught`.

**Literature-linked results**

- *theorem, exact match* — Positive Horn bounded formulas generated from atomic formulas by binary conjunction, existential, and universal quantification. (1 declaration; Horn 1951; Hodges 1993)
- *theorem, exact match* — Coordinatewise biconditional preservation of positive Horn formulas and sentences in indexed direct products and direct powers of nonempty structures. (7 declarations; Horn 1951; McKinsey 1943; Hodges 1993)
- *theorem, close match* — Boolean-valued truth sets in the powerset algebra Set I for subdomains of direct powers A^I. (12 declarations; Rasiowa & Sikorski 1963; Hodges 1993)
- *theorem, close match* — Pointwise collapse of Boolean-valued truth sets when the subdomain contains all constant functions, and diagonal embedding transfer. (6 declarations; Rasiowa & Sikorski 1963; Hodges 1993)
- *theorem, close match* — Feferman-Vaught determining-sequence and explicit Boolean-predicate decomposition theorems for indexed direct products. (4 declarations; Feferman & Vaught 1959; Hodges 1993)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Rasiowa & Sikorski 1963](https://openalex.org/W1480405493), *The mathematics of metamathematics*; [Horn 1951](https://doi.org/10.2307/2268661), *On sentences which are true of direct unions of algebras*; [McKinsey 1943](https://doi.org/10.2307/2268172), *The decision problem for some classes of sentences without quantifiers*; [Feferman & Vaught 1959](https://doi.org/10.4064/fm-47-1-57-103), *The first order properties of products of algebraic systems*


### Diagrams, Robinson's Joint Consistency, Craig Interpolation, and Beth Definability

`PaperLib.ModelTheory.Semantics.ElementaryDiagramRobinson.RobinsonCraigBeth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Semantics/ElementaryDiagramRobinson/RobinsonCraigBeth.lean) · 51 public theorems · 21 definitions · 1,474 lines

Develops the first-order diagram hierarchy (`positiveDiagram`, `basicDiagram`, `fullElementaryDiagram`), Tarski–Vaught elementary chain theorem, Abraham Robinson's Joint Consistency Theorem via alternating elementary chains, Craig's Interpolation Theorem, Beth's Definability Theorem, and concrete sharpness witnesses using standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`positiveDiagram`, `positiveDiagram_def`, `mem_positiveDiagram_iff`, `basicDiagram`, `basicDiagram_def`, `mem_basicDiagram_iff`, `mem_basicDiagram_of_isAtomic_not`, `fullElementaryDiagram`, `fullElementaryDiagram_def`, `mem_fullElementaryDiagram_iff`, `positiveDiagram_subset_basicDiagram`, `basicDiagram_subset_fullElementaryDiagram`, `positiveDiagram_subset_fullElementaryDiagram`, `models_positiveDiagram_of_hom`, `homOfModelsPositiveDiagram`, `homOfModelsPositiveDiagram_apply`, `isHom_iff_models_positiveDiagram`, `exists_hom_iff_exists_expansion_models_positiveDiagram`, `models_basicDiagram_of_embedding`, `embeddingOfModelsBasicDiagram`, `embeddingOfModelsBasicDiagram_apply`, `isEmbedding_iff_models_basicDiagram`, `exists_embedding_iff_exists_expansion_models_basicDiagram`, `models_fullElementaryDiagram_of_elementaryEmbedding`, `elementaryEmbeddingOfModelsFullElementaryDiagram`, `elementaryEmbeddingOfModelsFullElementaryDiagram_apply`, `isElementaryEmbedding_iff_models_fullElementaryDiagram`, `exists_elementaryEmbedding_iff_exists_expansion_models_fullElementaryDiagram`, `tarskiVaught_directLimit`, `directLimitElementaryOf`, `directLimitElementaryOf_apply`, `natChainMap`, `natChainMap_self`, `natChainMap_succ`, `natChainMap_step`, `natChainMap_comp`, `natChainDirectLimitElementaryOf`, `jointInl`, `jointInr`, `jointInl_def` …

**Literature-linked results**

- *theorem, exact match* — Diagram characterizations of homomorphisms, embeddings, and elementary embeddings, Tarski–Vaught elementary chain theorem, and Abraham Robinson's joint consistency theorem via alternating elementary chains. (9 declarations; Tarski & Vaught 1958; Robinson 1956; Chang & Keisler 1966; Hodges 1993)
- *theorem, exact match* — Craig's interpolation theorem and Beth's theorem equating implicit and explicit definability for relations and functions in first-order theories. (5 declarations; Craig 1957; Beth 1953; Lyndon 1959; Chang & Keisler 1966)

**Sources**: [Chang & Keisler 1966](https://openalex.org/W2799061192), *Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Beth 1953](https://doi.org/10.1016/s1385-7258(53)50042-3), *On Padoa's Method in the Theory of Definition*; [Tarski & Vaught 1958](https://openalex.org/W2601523163), *Arithmetical extensions of relational systems*; [Robinson 1956](https://doi.org/10.1016/s1385-7258(56)50008-x), *A Result on Consistency and its Application to the Theory of Definition*; [Craig 1957](https://doi.org/10.2307/2963594), *Three uses of the Herbrand-Gentzen theorem in relating model theory and proof theory*; [Lyndon 1959](https://doi.org/10.2140/pjm.1959.9.129), *An interpolation theorem in the predicate calculus*


### Two-Class Equivalence Relativization of Quantified Boolean Formulas

`PaperLib.ModelTheory.Semantics.EquivalenceRelativization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Semantics/EquivalenceRelativization.lean) · 21 public theorems · 14 definitions · 542 lines

This module formalizes the model-theoretic relativization of quantified Boolean formulas (`QBF`) into first-order structures, classes, and theories equipped with a definable equivalence relation admitting at least two inequivalent elements. Given any first-order language `L` and a binary formula `eqv : L.Formula (Fin 2)` interpreted as an equivalence relation on a structure `M` with two `eqv`-inequivalent elements `c₀` and `c₁`, restricting quantifiers to the union `[c₀] ∪ [c₁]` of their two equivalence classes yields a quotient isomorphic to the two-element Boolean algebra `Bool`. Consequently, truth of closed quantified Boolean formulas reduces equivalently to satisfaction of relativized sentences in `M` and to semantic consequence in any `eqv`-nontrivial first-order theory `T` (including the theory of pure equality on nontrivial domains).

**Main definitions**

- `PaperLib.ModelTheory.relFormula₂`: binary formula `R(x₀, x₁)` associated with `R : L.Relations 2`.
- `PaperLib.ModelTheory.equalFormula`: binary equality formula `x₀ = x₁` in language `L`.
- `PaperLib.ModelTheory.IsFormulaEquiv`: `eqv : L.Formula (Fin 2)` defines an equivalence relation on `M`.
- `PaperLib.ModelTheory.IsFormulaNontrivial`: `M` contains two elements not related by `eqv`.
- `PaperLib.ModelTheory.IsClassEquivNontrivial`: every member of a class `K` of `L`-structures interprets `eqv` as an equivalence relation, and at least one member is `eqv`-nontrivial.
- `PaperLib.ModelTheory.IsTheoryEquivNontrivial`: every model of `T : L.Theory` interprets `eqv` as an equivalence relation, and `T` admits at least one `eqv`-nontrivial model.
- `PaperLib.ModelTheory.bindFreeAll`, `PaperLib.ModelTheory.bindFreeEx`: universal and existential quantification of a designated free variable in `L.Formula (Fin 2 ⊕ V)`.
- `PaperLib.ModelTheory.relativizeQBF`: translation of `QBF V` into `L.Formula (Fin 2 ⊕ V)` relativized to two equivalence-class parameters.
- `PaperLib.ModelTheory.existsRelativizeQBF`, `PaperLib.ModelTheory.forallRelativizeQBF`: existentially and universally parameterized closed `L.Sentence` relativizations of `QBF V`.

**Main results**

- `PaperLib.ModelTheory.realize_relativizeQBF_iff`: under an equivalence relation `eqv` with `¬eqv(c₀, c₁)`, the relativized formula holds in `M` iff the `QBF` evaluates to `true`.
- `PaperLib.ModelTheory.realize_existsRelativizeQBF_iff`, `PaperLib.ModelTheory.realize_forallRelativizeQBF_iff`: on any `eqv`-nontrivial structure where `eqv` is an equivalence relation, both closed relativizations agree with `QBF` truth.
- `PaperLib.ModelTheory.models_forallRelativizeQBF_iff`: for any `eqv`-nontrivial theory `T`, `T ⊨ᵇ forallRelativizeQBF eqv φ` iff the closed `QBF` `φ` evaluates to `true`.
- `PaperLib.ModelTheory.models_forallRelativizeQBF_equalFormula_iff`: pure-equality specialization for any first-order theory admitting a `Nontrivial` model.
- `PaperLib.ModelTheory.realize_forallRelativizeQBF_of_all_equiv`, `PaperLib.ModelTheory.not_realize_existsRelativizeQBF_of_all_equiv`: sharpness of the `IsFormulaNontrivial` hypothesis when all elements lie in a single `eqv`-class.

**Sources**: [Ershov, Lavrov, Taĭmanov & Taĭtslin 1965](https://doi.org/10.1070/rm1965v020n04abeh001188), *Elementary theories*; Immerman 1999, *Descriptive complexity*


### Existential Disjunctive Normal Form and Atomic Filtering in Direct Products

`PaperLib.ModelTheory.Semantics.ExistentialNormalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Semantics/ExistentialNormalForm.lean) · 62 public theorems · 9 definitions · 786 lines

Flags: 2 formalization caveats

This module develops syntactic decidability of atomicity, atomic filtering of literal clauses, iterated existential quantifier prefixes, universe-polymorphic nonemptiness-free disjunctive normal forms for quantifier-free and existential bounded formulas, and asymmetric atomic-filtered preservation in binary direct products over an arbitrary first-order language `L`:

1. **Decidable atomicity and atomic filtering** (`isAtomicBool`, `decidableIsAtomic`, `filterAtomic`): decidable predicate instance for `BoundedFormula.IsAtomic`, list filtering retaining precisely the atomic formulas in a clause, and preservation of `IsConjAtoms`, `IsPositiveExistential`, `IsPositive`, and satisfaction under `listInf ∘ filterAtomic`.
2. **Iterated existential quantifier prefix** (`exsK`): `k`-fold existential quantification from bound arity `n + k` to `n`, exact `Fin.append` satisfaction equivalence without `[Nonempty M]`, closure of `IsQF`, `IsExistential`, `IsPositiveExistential`, and `IsPositive`, and syntactic decomposition of every `IsExistential` formula into `exsK k ψ` for quantifier-free `ψ`.
3. **Universe-polymorphic, nonemptiness-free DNF and existential DNF** (`dnfAnd`, `qfToLiteralDNF`, `qfToNegLiteralDNF`): mutual syntactic literal-clause disjunctive normal form for quantifier-free formulas, commutation of `exsK` past finite clause disjunctions without assuming `[Nonempty M]`, and existential disjunctive normal form (`IsExistential.exists_literal_exDNF`, `IsExistential.exists_literal_exDNF_listSup`).
4. **Atomic-filtered direct product lemmas**: coordinatewise characterization of `exsK k` of a conjunction of atoms in `A × B`, and asymmetric lifting of literal conjunctions and their existential closures into `A × B` assuming only the atomic subclause in `A` and the full literal clause in `B`.
5. **Sharpness and separation witnesses on nontrivial rings**: concrete literal clause over `Language.ring` separating `filterAtomic` from the full clause on `ZMod 2`, `ℤ`, and `ZMod 2 × ℤ`, contrasting negated atoms (requiring only one factor) against atoms (requiring both factors).

**Main declarations**

- `FirstOrder.Language.BoundedFormula.isAtomicBool`, `FirstOrder.Language.BoundedFormula.isAtomicBool_eq_true_iff`, `FirstOrder.Language.BoundedFormula.decidableIsAtomic`, `FirstOrder.Language.BoundedFormula.filterAtomic`, `FirstOrder.Language.BoundedFormula.mem_filterAtomic`, `FirstOrder.Language.BoundedFormula.isConjAtoms_listInf_filterAtomic`, `FirstOrder.Language.BoundedFormula.isPositiveExistential_listInf_filterAtomic`, `FirstOrder.Language.BoundedFormula.isPositive_listInf_filterAtomic`, `FirstOrder.Language.BoundedFormula.realize_listInf_filterAtomic_of_realize_listInf`.
- `FirstOrder.Language.BoundedFormula.exsK`, `FirstOrder.Language.BoundedFormula.realize_exsK`, `FirstOrder.Language.BoundedFormula.realize_exsK_zero`, `FirstOrder.Language.BoundedFormula.IsQF.exsK_isExistential`, `FirstOrder.Language.BoundedFormula.IsPositiveExistential.exsK`, `FirstOrder.Language.BoundedFormula.IsPositive.exsK`, `FirstOrder.Language.BoundedFormula.IsExistential.exists_exsK_isQF`.
- `FirstOrder.Language.BoundedFormula.dnfAnd`, `FirstOrder.Language.BoundedFormula.qfToLiteralDNF`, `FirstOrder.Language.BoundedFormula.qfToNegLiteralDNF`, `FirstOrder.Language.BoundedFormula.IsQF.isLiteral_of_mem_qfToLiteralDNF`, `FirstOrder.Language.BoundedFormula.IsQF.realize_iff_exists_mem_qfToLiteralDNF`, `FirstOrder.Language.BoundedFormula.IsQF.realize_qfToLiteralDNF`, `FirstOrder.Language.BoundedFormula.IsQF.exists_literal_dnf_realize`, `FirstOrder.Language.BoundedFormula.realize_exsK_listSup_map_listInf`, `FirstOrder.Language.BoundedFormula.IsExistential.exists_literal_exDNF`, `FirstOrder.Language.BoundedFormula.IsExistential.exists_literal_exDNF_listSup`.
- `FirstOrder.Language.BoundedFormula.IsConjAtoms.realize_exsK_prod_iff`, `FirstOrder.Language.BoundedFormula.realize_listInf_prod_of_filterAtomic_left`, `FirstOrder.Language.BoundedFormula.realize_exsK_listInf_prod_of_filterAtomic_left`, `FirstOrder.Language.BoundedFormula.realize_exsK_listInf_filterAtomic_prod_iff`.

**Literature-linked results**

- *theorem, close match* — Decidable atomicity check, atomic subclause filtering, k-fold existential prefix, and mutual syntactic literal-clause DNF transformations. (6 declarations; Enderton 2001; Hodges 1993)
- *theorem, exact match* — Disjunctive normal form for quantifier-free formulas and existential DNF (finite disjunction of existentially quantified literal conjunctions), valid across all structures including empty carriers. (8 declarations; Enderton 2001; Ebbinghaus, Flum & Thomas 1994; Hodges 1993)
- *theorem, close match* — Coordinatewise characterization of existentially quantified atomic conjunctions and asymmetric atomic-filtered literal-clause lifting in binary direct products A x B. (4 declarations; Feferman & Vaught 1959; Horn 1951; Hodges 1993)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*; [Ebbinghaus, Flum & Thomas 1994](https://doi.org/10.1007/978-1-4757-2355-7), *Mathematical Logic*; [Feferman & Vaught 1959](https://doi.org/10.4064/fm-47-1-57-103), *The first order properties of products of algebraic systems*; [Horn 1951](https://doi.org/10.2307/2268661), *On sentences which are true of direct unions of algebras*


### Finitary First-Order Beth Definability for Valued Fields

`PaperLib.ModelTheory.Semantics.FirstOrderBeth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Semantics/FirstOrderBeth.lean) · 5 public theorems · 16 definitions · 1,026 lines

This module proves **Beth's Definability Theorem for Valued Fields** under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) by bridging single-sorted compactness (`FirstOrder.Language.Theory.models_iff_finset_models`) and universe transfer (`FirstOrder.Language.Theory.ModelsBoundedFormula.realize_formula`) with the multi-sorted binary Craig Interpolation Theorem (`FirstOrder.MSLanguage.Sublanguage.craig_interpolation`).

**Main definitions**

- No new public definitions; this module operates on `FirstOrder.Language.valuedRing`, `FirstOrder.Language.Theory.valuedField`, `FirstOrder.ValuedField.valStructure`, and `FirstOrder.ValuedField.ValElemEquiv` (from `PaperLib.ModelTheory.Algebra.ValuedField`, re-exported by `PaperLib.ModelTheory.Algebra.ValuedFieldDefinability`) together with `ValuationSubring.IsZeroDefinable` from `PaperLib.ModelTheory.Algebra.ValuedFieldDefinability`.

**Main results**

- `FirstOrder.ValuedField.exists_ringFormula_of_unique_model`: explicit parameter-free $\mathcal{L}_{\mathrm{ring}}$-definability from implicit uniqueness over models of $T$.
- `FirstOrder.ValuedField.beth_definability_valuedField`: equivalence between implicit uniqueness and uniform parameter-free $\mathcal{L}_{\mathrm{ring}}$-definability across models of $T$.
- `ValuationSubring.isZeroDefinable_of_unique_valElemEquiv`: specialization to $T = \mathrm{Th}_{\mathcal{L}_{\mathrm{val}}}(K, A)$, giving `A.IsZeroDefinable` whenever no field carries two distinct valuation subrings $\mathcal{L}_{\mathrm{val}}$-elementarily equivalent to `A`.
- `FirstOrder.ValuedField.exists_ringFormula_completeTheory_top_rat`: positive non-vacuity result on $(\mathbb{Q}, \top)$.
- `FirstOrder.ValuedField.not_exists_ringFormula_valuedField`: sharpness counterexample showing that `Theory.valuedField` alone admits distinct valuation subrings on $\mathbb{Q}$ (`5`-adic vs `⊤`) and therefore admits no uniform defining $\mathcal{L}_{\mathrm{ring}}$-formula.

**Literature-linked results**

- *theorem, narrower than source* — Specialization of Beth's explicit definability theorem (via Craig interpolation) to theories of valued fields: implicit uniqueness of the valuation subring is equivalent to uniform parameter-free L_ring-definability. (3 declarations; Beth 1953; Craig 1957; Hodges 1993; Tent & Ziegler 2012)
- *theorem, narrower than source* — Positive witness on (Q, top) and sharpness witness separating Theory.valuedField via the 5-adic and trivial valuation subrings on Q. (2 declarations; Beth 1953; Engler & Prestel 2005)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Chang & Keisler 1990](https://doi.org/10.1016/s0049-237x(08)x7004-1), *Model Theory*; [Engler & Prestel 2005](https://doi.org/10.1007/3-540-30035-x), *Valued Fields*; [Beth 1953](https://doi.org/10.1016/s1385-7258(53)50042-3), *On Padoa's Method in the Theory of Definition*; [Craig 1957](https://doi.org/10.2307/2963594), *Three uses of the Herbrand-Gentzen theorem in relating model theory and proof theory*


### Tree-Like Guarded Bisimulation Amalgamation

`PaperLib.ModelTheory.Semantics.GuardedAmalgamation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Semantics/GuardedAmalgamation.lean) · 43 public theorems · 19 definitions · 1,263 lines

Flags: 4 formalization caveats

This module constructs the tree-like guarded bisimulation amalgamation of two first-order structures `M₁` and `M₂` over a language `L` relative to an abstract guarded bisimulation invariant `P : Finset ℕ → (ℕ → M₁) → (ℕ → M₂) → Prop`, proved completely under standard Lean axioms.

**Main definitions**

- `PaperLib.ModelTheory.GuardedFragment.RawTreeNode`: inductive syntax of tree nodes recording back-and-forth guarded extensions from a root assignment pair.
- `PaperLib.ModelTheory.GuardedFragment.AmalgamTreeCarrier`: carrier `Option (RawTreeNode M₁ M₂ × ℕ)` of the tree-like amalgam.
- `PaperLib.ModelTheory.GuardedFragment.nodeSlots`, `PaperLib.ModelTheory.GuardedFragment.nodeBase`, `PaperLib.ModelTheory.GuardedFragment.nodeLeft`, `PaperLib.ModelTheory.GuardedFragment.nodeRight`, `PaperLib.ModelTheory.GuardedFragment.IsAdmissibleTreeNode`, `PaperLib.ModelTheory.GuardedFragment.ValidNode`, `PaperLib.ModelTheory.GuardedFragment.rootNode`: active natural-number variable slots, fresh-variable base indices, local assignments, node admissibility, and the root node.
- `PaperLib.ModelTheory.GuardedFragment.embedSlot`, `PaperLib.ModelTheory.GuardedFragment.projLeft`, `PaperLib.ModelTheory.GuardedFragment.projRight`: slot embedding into the amalgam carrier and left and right projections back into `M₁` and `M₂`.
- `PaperLib.ModelTheory.GuardedFragment.amalgamStructure`: `L`-structure on `AmalgamTreeCarrier` routing relation symbols in `Sigma₀ ∪ Δ₁` to `M₁` and symbols outside `Sigma₀ ∪ Δ₁` to `M₂`.
- `PaperLib.ModelTheory.GuardedFragment.ValidNode.stepLeft`, `PaperLib.ModelTheory.GuardedFragment.ValidNode.stepRight`: single-step Zig and Zag extensions of a valid tree node.

**Main results**

- `PaperLib.ModelTheory.GuardedFragment.projLeft_embedSlot` and `PaperLib.ModelTheory.GuardedFragment.projRight_embedSlot`: projections invert admissible slot embeddings onto the corresponding local assignments.
- `PaperLib.ModelTheory.GuardedFragment.amalgam_realize_left_iff` and `PaperLib.ModelTheory.GuardedFragment.amalgam_realize_right_iff`: satisfaction of well-guarded $\mathrm{GF}$ formulas over `Sigma₀ ∪ Δ₁` (respectively `Sigma₀ ∪ Δ₂` for disjoint `Δ₁`, `Δ₂`) in the amalgam agrees with satisfaction in `M₁` (respectively `M₂`) under projection.
- `PaperLib.ModelTheory.GuardedFragment.exists_amalgam_of_bisim`: existential tree-like guarded bisimulation amalgamation theorem.

**Literature-linked results**

- *theorem, close match* — Tree-unfolding carrier, admissible back-and-forth nodes, slot embeddings, left/right projections, and amalgamated L-structure for guarded bisimulation amalgamation. (15 declarations; Hoogland & Marx 2002; Andréka, Németi & van Benthem 1998)
- *theorem, exact match* — Left and right guarded-formula satisfaction transfer and tree-like guarded bisimulation amalgamation theorem over a shared guard vocabulary. (3 declarations; Hoogland & Marx 2002; Andréka, Németi & van Benthem 1998)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Chang & Keisler 1990](https://doi.org/10.1016/s0049-237x(08)x7004-1), *Model Theory*; [Hoogland & Marx 2002](https://doi.org/10.1023/a:1015154431342), *Interpolation and Definability in Guarded Fragments*; [Andréka, Németi & van Benthem 1998](https://doi.org/10.1023/a:1004275029985), *Modal Languages and Bounded Fragments of Predicate Logic*


### Weak Craig Interpolation for the Guarded Fragment

`PaperLib.ModelTheory.Semantics.GuardedCraigInterpolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Semantics/GuardedCraigInterpolation.lean) · 1 public theorems · 4 definitions · 1,098 lines

This module proves the Hoogland–Marx weak Craig interpolation theorem for the equality-free Guarded Fragment ($\mathrm{GF}$) over arbitrary first-order languages and infinite variable types under standard Lean axioms.

**Main results**

- `PaperLib.ModelTheory.GuardedFragment.hooglandMarx_weakCraigInterpolation`: every valid implication $\varphi \models_{\mathrm{GF}} \neg \psi$ between well-guarded, self-guarded $\mathrm{GF}$ formulas over an infinite variable type admits a weak Craig interpolant $\chi$ whose free variables lie in $\varphi.\mathrm{freeVars} \cap \psi.\mathrm{freeVars}$ and whose relational symbols lie in $(\varphi.\mathrm{relVocab} \cap \psi.\mathrm{relVocab}) \cup \varphi.\mathrm{guardVocab} \cup \psi.\mathrm{guardVocab}$.

**Literature-linked results**

- *theorem, exact match* — Hoogland-Marx weak Craig interpolation theorem for the equality-free Guarded Fragment over arbitrary first-order languages and infinite variable types. (1 declaration; Hoogland & Marx 2002; Andréka, Németi & van Benthem 1998)

**Sources**: [Chang & Keisler 1990](https://doi.org/10.1016/s0049-237x(08)x7004-1), *Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Hoogland & Marx 2002](https://doi.org/10.1023/a:1015154431342), *Interpolation and Definability in Guarded Fragments*; [Andréka, Németi & van Benthem 1998](https://doi.org/10.1023/a:1004275029985), *Modal Languages and Bounded Fragments of Predicate Logic*


### Sublanguage Reductions and First-Order Translation for the Guarded Fragment

`PaperLib.ModelTheory.Semantics.GuardedSublanguage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Semantics/GuardedSublanguage.lean) · 50 public theorems · 19 definitions · 1,238 lines

Flags: 2 formalization caveats

This module develops sublanguage morphisms, finite relational vocabulary reductions, standard first-order translations, and the compactness dichotomy between guarded interpolants and elementary-agreement pairs of models for the equality-free Guarded Fragment ($\mathrm{GF}$). All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.ModelTheory.GuardedFragment.gfRelReductStructure`: relational reduct of a nonempty $L_2$-structure along an arity-preserving map of relation symbols.
- `PaperLib.ModelTheory.GuardedFragment.gfGuardRename`, `PaperLib.ModelTheory.GuardedFragment.gfFormulaRename`: renaming of variables inside $\mathrm{GF}$ guards and formulas.
- `PaperLib.ModelTheory.GuardedFragment.RelListLang`, `PaperLib.ModelTheory.GuardedFragment.relListInclusion`, `PaperLib.ModelTheory.GuardedFragment.gfFormulaRelList`, `PaperLib.ModelTheory.GuardedFragment.restrictGFFormula`, `PaperLib.ModelTheory.GuardedFragment.expandRelListStructure`: the finite relational language induced by a list of relation symbols, its canonical inclusion into the ambient language, syntactic restriction of formulas, and structure expansion.
- `PaperLib.ModelTheory.GuardedFragment.gfToFormula`, `PaperLib.ModelTheory.GuardedFragment.gfToSentenceWithConsts`, `PaperLib.ModelTheory.GuardedFragment.gfClosedToSentence`: compositional embedding of $\mathrm{GF}$ into standard first-order formulas and constant-expanded sentences.

**Main results**

- `PaperLib.ModelTheory.GuardedFragment.isSelfGuarded_mapRel_iff`, `PaperLib.ModelTheory.GuardedFragment.relVocab_mapRel`, `PaperLib.ModelTheory.GuardedFragment.guardVocab_mapRel`, `PaperLib.ModelTheory.GuardedFragment.realize_mapRel_gfRelReductStructure_iff`, `PaperLib.ModelTheory.GuardedFragment.realize_gfFormulaRename_iff`: vocabulary and semantic invariance under relational symbol maps (`FirstOrder.Language.GFFormula.mapRel`) and injective variable renamings.
- `PaperLib.ModelTheory.GuardedFragment.countable_symbols_relListLang`, `PaperLib.ModelTheory.GuardedFragment.relListInclusion_injective`, `PaperLib.ModelTheory.GuardedFragment.mapRel_relListInclusion_restrictGFFormula`, `PaperLib.ModelTheory.GuardedFragment.realize_expandRelListStructure_iff`: countability of finite-list sublanguages and exact round-trip syntactic and semantic correspondence.
- `PaperLib.ModelTheory.GuardedFragment.realize_gfToFormula`, `PaperLib.ModelTheory.GuardedFragment.realize_gfToSentenceWithConsts_iff`, `PaperLib.ModelTheory.GuardedFragment.realize_gfClosedToSentence_iff`: semantic equivalence of the first-order translation and its constant-expanded sentence forms.
- `PaperLib.ModelTheory.GuardedFragment.exists_weak_interpolant_or_agreeing_models`: compactness dichotomy asserting that either a closed well-guarded $\Sigma_0$-formula separates $\varphi_0$ and $\psi_0$, or there exist two models realizing $\varphi_0$ and $\psi_0$ that agree on all closed well-guarded $\Sigma_0$-formulas.

**Literature-linked results**

- *theorem, close match* — Relational reducts, variable renamings, finite relational list sublanguages, and compositional translation of guarded-fragment formulas into first-order formulas and constant-expanded sentences. (11 declarations; Andréka, Németi & van Benthem 1998; Hoogland & Marx 2002; Grädel 1999)
- *theorem, exact match* — Semantic preservation of guarded-fragment satisfaction under relational reducts, injective variable renaming, finite-signature restriction, and standard first-order translation. (6 declarations; Andréka, Németi & van Benthem 1998; Grädel 1999)
- *theorem, close match* — Compactness double-model dichotomy separating existence of a guarded weak interpolant from existence of a pair of models agreeing on all shared-subsignature guarded formulas. (1 declaration; Hoogland & Marx 2002; Hodges 1993)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Andréka, Németi & van Benthem 1998](https://doi.org/10.1023/a:1004275029985), *Modal Languages and Bounded Fragments of Predicate Logic*; [Hoogland & Marx 2002](https://doi.org/10.1023/a:1015154431342), *Interpolation and Definability in Guarded Fragments*; [Grädel 1999](https://doi.org/10.2307/2586808), *On the Restraining Power of Guards*


### Implicit and Explicit Definability and Padoa's Method in $L_{\omega_1\omega}$

`PaperLib.ModelTheory.Semantics.Interpolation.Definability.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Semantics/Interpolation/Definability/Basic.lean) · 32 public theorems · 8 definitions · 778 lines

This module develops implicit and explicit definability of relation and function symbols for $L_{\omega_1\omega}$ theories and sentences over disjoint-union languages `L.sum L₁`, proves soundness of explicit definability and isomorphism equivariance along `L`-isomorphisms between `LHom.sumInl`-reducts, and establishes Padoa's expansion-disagreement and automorphism-obstruction criteria for arbitrary (not necessarily countable) theories. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- Inside `PaperLib.FirstOrder.Language`:
- `Theoryω.ImplicitlyDefinesRel`, `Theoryω.ExplicitlyDefinesRel`, `Theoryω.ImplicitlyDefinesFun`, `Theoryω.ExplicitlyDefinesFun`, and their `Sentenceω` specializations: implicit and explicit definability of relation and function symbols of `L₁` over `L` relative to `T : (L.sum L₁).Theoryω` (or `φ : (L.sum L₁).Sentenceω`).

**Main results**

- Inside `PaperLib.FirstOrder.Language`:
- `Theoryω.implicitlyDefinesRel_def`, `Theoryω.implicitlyDefinesRel_iff`, `Theoryω.ImplicitlyDefinesRel.mono`, `Theoryω.explicitlyDefinesRel_def`, `Theoryω.explicitlyDefinesRel_iff`, `Theoryω.ExplicitlyDefinesRel.mono`, `Theoryω.implicitlyDefinesFun_def`, `Theoryω.implicitlyDefinesFun_iff`, `Theoryω.ImplicitlyDefinesFun.mono`, `Theoryω.explicitlyDefinesFun_def`, `Theoryω.explicitlyDefinesFun_iff`, `Theoryω.ExplicitlyDefinesFun.mono`, and their `Sentenceω` counterparts: unfolding and monotonicity APIs.
- `Theoryω.ExplicitlyDefinesRel.implicitlyDefinesRel`, `Theoryω.ExplicitlyDefinesFun.implicitlyDefinesFun`, `Theoryω.ExplicitlyDefinesRel.equiv_relMap_iff_of_small`, `Theoryω.ExplicitlyDefinesRel.equiv_relMap_iff`, `Theoryω.ExplicitlyDefinesFun.equiv_funMap_eq_of_small`, `Theoryω.ExplicitlyDefinesFun.equiv_funMap_eq`, `Theoryω.not_implicitlyDefinesRel_iff`, `Theoryω.not_implicitlyDefinesFun_iff`, `Theoryω.not_implicitlyDefinesRel_of_automorphism`, `Theoryω.not_explicitlyDefinesRel_of_automorphism`, `Theoryω.not_implicitlyDefinesFun_of_automorphism`, `Theoryω.not_explicitlyDefinesFun_of_automorphism`: soundness of explicit definability, equivariance along `L`-isomorphisms between `LHom.sumInl`-reducts, Padoa's asymmetric expansion-disagreement criterion, and Padoa's automorphism obstruction.

**Literature-linked results**

- *theorem, close match* — Implicit and explicit definability predicates for relation and function symbols relative to L_{omega_1,omega} theories and sentences. (8 declarations; Beth 1953; López–Escobar 1965; Keisler 1971)
- *theorem, close match* — Soundness of explicit definability, isomorphism equivariance, and Padoa's expansion-disagreement and automorphism-obstruction criteria in L_{omega_1,omega}. (12 declarations; Padoa 1901; Beth 1953; Keisler 1971; Hodges 1993)

**Sources**: [Keisler 1971](https://doi.org/10.1016/s0049-237x(08)x7034-x), *Model Theory For Infinitary Logic*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Marker 2016](https://doi.org/10.1017/cbo9781316855560), *Lectures on Infinitary Model Theory*; [Beth 1953](https://doi.org/10.1016/s1385-7258(53)50042-3), *On Padoa's Method in the Theory of Definition*; [López–Escobar 1965](https://doi.org/10.4064/fm-57-3-253-272), *An interpolation theorem for denumerably long formulas*; [Padoa 1901](https://doi.org/10.5840/wcp11901312), *Essai d'une théorie algébrique des nombres entiers, précédé d’une Introduction logique à une théorie déductive quelconque*


### Beth Definability in $L_{\omega_1\omega}$ and Definability Witnesses

`PaperLib.ModelTheory.Semantics.Interpolation.Definability.Beth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Semantics/Interpolation/Definability/Beth.lean) · 20 public theorems · 5 definitions · 795 lines

This module proves the relational and functional $L_{\omega_1\omega}$ Beth definability theorems for countable theories (including four-way `List.TFAE` characterizations across universes and single-sentence specializations) via projective-class separation (`FirstOrder.Language.pcSeparation_entails`), and exhibits explicit positive and negative definability witnesses on the nontrivial two-element carrier `Bool`, all unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.FirstOrder.Language.Theoryω.unaryRelLang`, `PaperLib.FirstOrder.Language.Theoryω.unaryRelStructure`, `PaperLib.FirstOrder.Language.Theoryω.bethPosSentence`, `PaperLib.FirstOrder.Language.Theoryω.padoaNegSentence`: minimal unary relational language and explicit positive and negative $L_{\omega_1\omega}$ definability witness sentences.

**Main results**

- `PaperLib.FirstOrder.Language.Theoryω.explicitlyDefinesRel_of_countable`, `PaperLib.FirstOrder.Language.Theoryω.explicitlyDefinesRel_iff_implicitlyDefinesRel`, `PaperLib.FirstOrder.Language.Theoryω.beth_definability_rel_tfae`, `PaperLib.FirstOrder.Language.Theoryω.explicitlyDefinesFun_of_countable`, `PaperLib.FirstOrder.Language.Theoryω.explicitlyDefinesFun_iff_implicitlyDefinesFun`, `PaperLib.FirstOrder.Language.Theoryω.beth_definability_fun_tfae`, `PaperLib.FirstOrder.Language.Sentenceω.explicitlyDefinesRel_iff_implicitlyDefinesRel`, `PaperLib.FirstOrder.Language.Sentenceω.explicitlyDefinesFun_iff_implicitlyDefinesFun`: relational and functional $L_{\omega_1\omega}$ Beth definability equivalences and four-way `List.TFAE` characterizations for countable theories and single sentences.
- `PaperLib.FirstOrder.Language.Theoryω.realize_bethPosSentence_bool`, `PaperLib.FirstOrder.Language.Theoryω.explicitlyDefinesRel_singleton_bethPosSentence`, `PaperLib.FirstOrder.Language.Theoryω.implicitlyDefinesRel_singleton_bethPosSentence`, `PaperLib.FirstOrder.Language.Theoryω.realize_padoaNegSentence_bool`, `PaperLib.FirstOrder.Language.Theoryω.not_implicitlyDefinesRel_singleton_padoaNegSentence`, `PaperLib.FirstOrder.Language.Theoryω.not_explicitlyDefinesRel_singleton_padoaNegSentence`: explicit satisfiable positive and Padoa-negative definability witnesses on `Bool`.

**Literature-linked results**

- *theorem, exact match* — Infinitary Beth definability theorem in L_{omega_1,omega} for relation and function symbols (countable theories, countable-model sufficiency, four-way TFAE, and single sentences), deduced via Lopez-Escobar interpolation / projective-class separation. (8 declarations; López–Escobar 1965; Keisler 1971; Beth 1953)
- *theorem, narrower than source* — Concrete two-element (Bool) positive definability witness and Padoa swap-automorphism non-definability witness. (4 declarations; Padoa 1901; Beth 1953)

**Sources**: [Keisler 1971](https://doi.org/10.1016/s0049-237x(08)x7034-x), *Model Theory For Infinitary Logic*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Marker 2016](https://doi.org/10.1017/cbo9781316855560), *Lectures on Infinitary Model Theory*; [López–Escobar 1965](https://doi.org/10.4064/fm-57-3-253-272), *An interpolation theorem for denumerably long formulas*; [Beth 1953](https://doi.org/10.1016/s1385-7258(53)50042-3), *On Padoa's Method in the Theory of Definition*; [Padoa 1901](https://doi.org/10.5840/wcp11901312), *Essai d'une théorie algébrique des nombres entiers, précédé d’une Introduction logique à une théorie déductive quelconque*


### Lyndon Polarity-Sensitive Interpolation in $L_{\omega_1\omega}$

`PaperLib.ModelTheory.Semantics.Interpolation.Lyndon.Interpolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Semantics/Interpolation/Lyndon/Interpolation.lean) · 3 public theorems · 4 definitions · 632 lines

This module builds the signed paired-inseparability consistency property over the Henkin expansion `L[[ℕ]]` and proves Lyndon's polarity-sensitive interpolation theorem for $L_{\omega_1\omega}$ sentences over relational and arbitrary first-order languages as well as for countable $L_{\omega_1\omega}$ theories, all unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `PaperLib.FirstOrder.Language.lyndon_interpolation_relational_interpolation`: relational Lyndon interpolation for $L_{\omega_1\omega}$ sentences over any relational language `L`.
- `PaperLib.FirstOrder.Language.lyndon_interpolation_interpolation`: Lyndon interpolation for $L_{\omega_1\omega}$ sentences over arbitrary first-order languages (with function and relation symbols) via graph translation and back-translation.
- `PaperLib.FirstOrder.Language.Theoryω.lyndon_interpolation_interpolation`: countable-theory Lyndon interpolation for $L_{\omega_1\omega}$.

**Literature-linked results**

- *theorem, exact match* — Polarity-sensitive Lyndon interpolation theorem in L_{omega_1,omega} for relational languages, arbitrary languages with function symbols, and countable theories. (3 declarations; López–Escobar 1965; Lyndon 1959; Keisler 1971)

**Sources**: [Keisler 1971](https://doi.org/10.1016/s0049-237x(08)x7034-x), *Model Theory For Infinitary Logic*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Marker 2016](https://doi.org/10.1017/cbo9781316855560), *Lectures on Infinitary Model Theory*; [López–Escobar 1965](https://doi.org/10.4064/fm-57-3-253-272), *An interpolation theorem for denumerably long formulas*; [Lyndon 1959](https://doi.org/10.2140/pjm.1959.9.129), *An interpolation theorem in the predicate calculus*


### Signed Monotonicity Characterization in $L_{\omega_1\omega}$

`PaperLib.ModelTheory.Semantics.Interpolation.Lyndon.Monotonicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Semantics/Interpolation/Lyndon/Monotonicity.lean) · 2 public theorems · 12 definitions · 387 lines

This module deduces from Lyndon's polarity-sensitive interpolation theorem the semantic signed-monotonicity characterization of definability within prescribed function, positive relation, and negative relation symbol budgets (`PaperLib.FirstOrder.Language.Sentenceω.exists_equiv_relationsInSigned_subset_inter_iff` and `PaperLib.FirstOrder.Language.Sentenceω.exists_equiv_relationsInSigned_subset_iff`). All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `PaperLib.FirstOrder.Language.Sentenceω.exists_equiv_relationsInSigned_subset_inter_iff`: intersection-sharpened signed monotonicity characterization of equivalence on nonempty structures to a sentence with prescribed function, positive relation, and negative relation symbol budgets.
- `PaperLib.FirstOrder.Language.Sentenceω.exists_equiv_relationsInSigned_subset_iff`: signed monotonicity characterization of equivalence on nonempty structures to a sentence within prescribed function, positive relation, and negative relation symbol budgets.

**Literature-linked results**

- *theorem, close match* — Semantic signed-monotonicity characterization of equivalence to an L_{omega_1,omega} sentence within prescribed function, positive-relation, and negative-relation symbol budgets. (2 declarations; Lyndon 1959; López–Escobar 1965; Keisler 1971)

**Sources**: [Keisler 1971](https://doi.org/10.1016/s0049-237x(08)x7034-x), *Model Theory For Infinitary Logic*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Marker 2016](https://doi.org/10.1017/cbo9781316855560), *Lectures on Infinitary Model Theory*; [Lyndon 1959](https://doi.org/10.2140/pjm.1959.9.129), *An interpolation theorem in the predicate calculus*; [López–Escobar 1965](https://doi.org/10.4064/fm-57-3-253-272), *An interpolation theorem for denumerably long formulas*


### Relational Positivity, Homomorphism Preservation, Strict Positivity, and Witnesses

`PaperLib.ModelTheory.Semantics.Interpolation.Lyndon.Positivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Semantics/Interpolation/Lyndon/Positivity.lean) · 43 public theorems · 6 definitions · 573 lines

This module characterizes relational positivity (`negativeRelationsIn = ∅`) and negativity (`positiveRelationsIn = ∅`) both on fixed carriers and along bijective $L$-homomorphisms, defines strict syntactic positivity (`PaperLib.FirstOrder.Language.BoundedFormulaInf.positiveSigned` and `PaperLib.FirstOrder.Language.BoundedFormulaInf.IsPositive`) with preservation along surjective $L$-homomorphisms, and provides concrete nontrivial positive, negative, and inequality-obstruction witnesses over `FirstOrder.Language.graph`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.FirstOrder.Language.BoundedFormulaInf.positiveSigned`, `PaperLib.FirstOrder.Language.BoundedFormulaInf.IsPositive`: signed and strict syntactic positivity of infinitary formulas (forbidding negated equality as well as negated relation symbols).
- `PaperLib.FirstOrder.Language.graphLoopSentence`, `PaperLib.FirstOrder.Language.boolSelfLoopStructure`, `PaperLib.FirstOrder.Language.graphLooplessSentence`, `PaperLib.FirstOrder.Language.graphAtLeastThreeSentence`: nontrivial positive, negative, and inequality-obstruction witnesses over `FirstOrder.Language.graph`.

**Main results**

- Inside `PaperLib.FirstOrder.Language`:
- `Sentenceω.exists_equiv_negativeRelationsIn_eq_empty_iff`, `Sentenceω.exists_equiv_positiveRelationsIn_eq_empty_iff`, `BoundedFormulaInf.realize_of_bijective_hom_signed`, `SentenceInf.realize_of_bijective_hom_of_negativeRelationsIn_eq_empty`, `SentenceInf.realize_of_bijective_hom_of_positiveRelationsIn_eq_empty`, `Sentenceω.exists_equiv_negativeRelationsIn_eq_empty_iff_bijective_hom`, `Sentenceω.exists_equiv_positiveRelationsIn_eq_empty_iff_bijective_hom`: fixed-carrier and bijective-homomorphism characterizations of relational positivity and negativity.
- `BoundedFormulaInf.positiveSigned.realize_of_surjective_hom`, `BoundedFormulaInf.IsPositive.realize_of_surjective_hom`, `BoundedFormulaInf.IsPositive.realize_sentenceInf_of_surjective_hom`: preservation of strictly positive formulas and sentences along surjective $L$-homomorphisms.
- `not_exists_equiv_negativeRelationsIn_eq_empty_graphLooplessSentence`, `not_forall_surjective_hom_realize_graphAtLeastThreeSentence`: non-vacuity and polarity/equality obstruction witnesses over `FirstOrder.Language.graph`.

**Literature-linked results**

- *theorem, close match* — Polarity-indexed and strictly positive infinitary bounded formulas (forbidding negated equality as well as negated relation symbols). (2 declarations; Lyndon 1959; Keisler 1971)
- *theorem, close match* — Fixed-carrier and bijective-homomorphism characterizations of relational positivity/negativity in L_{omega_1,omega}, and forward preservation of strictly positive infinitary formulas along surjective homomorphisms. (10 declarations; Lyndon 1959; Lyndon 1959; Keisler 1971)

**Sources**: [Keisler 1971](https://doi.org/10.1016/s0049-237x(08)x7034-x), *Model Theory For Infinitary Logic*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Marker 2016](https://doi.org/10.1017/cbo9781316855560), *Lectures on Infinitary Model Theory*; [Lyndon 1959](https://doi.org/10.2140/pjm.1959.9.143), *Properties preserved under homomorphism*; [Lyndon 1959](https://doi.org/10.2140/pjm.1959.9.129), *An interpolation theorem in the predicate calculus*


### Bianalytic López–Escobar Equivalence and Signed Monotone Borel Definability

`PaperLib.ModelTheory.Semantics.Interpolation.MonotoneBorel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Semantics/Interpolation/MonotoneBorel.lean) · 48 public theorems · 8 definitions · 994 lines

This module connects the descriptive set theory of relational configuration spaces `TauCeti.RelationalConfiguration L V` with Lyndon's polarity-sensitive interpolation and signed monotonicity theorems for $L_{\omega_1\omega}$:

1. **Disjoint-invariant analytic separation and bianalytic López–Escobar equivalence.** Over a countable relational language `L` and any countable carrier `V`, disjoint analytic sets `A, B` with `IsomorphismInvariant A` are separated by `modelsOf θ` for some `θ : L.Sentenceω`, giving the three-way `List.TFAE` characterization of $L_{\omega_1\omega}$ model classes as isomorphism-invariant Borel sets and as isomorphism-invariant bianalytic sets (`AnalyticSet B ∧ AnalyticSet Bᶜ`), specialized in particular to `V = ℕ`.
2. **Pointwise partial order and signed configuration monotonicity.** Configurations carry the pointwise Boolean product partial order (`c ≤ d ↔ ∀ a, c.eval a ≤ d.eval a`). For relation-symbol budgets `P, N : Set (Σ n, L.Relations n)`, the signed preorder `PaperLib.RelationalConfiguration.SignedConfigLe P N c d` requires atoms in `P` to grow and atoms in `N` to shrink from `c` to `d`, and `PaperLib.RelationalConfiguration.IsSignedMonotone` expresses upward closure under `SignedConfigLe P N`, recovering `IsUpperSet B` at `(Set.univ, ∅)` and `IsLowerSet B` at `(∅, Set.univ)`.
3. **The signed and monotone López–Escobar theorem.** On every carrier `V`, any `θ : L.SentenceInf ι` with `θ.positiveRelationsIn ⊆ P` and `θ.negativeRelationsIn ⊆ N` defines a `(P, N)`-monotone model class. Conversely, over a countable relational language `L` and any countably infinite carrier `V` (`[Countable V] [Infinite V]`, in particular `V = ℕ`), combining López–Escobar definability, `L.infiniteSentence`, downward Löwenheim–Skolem on `L.sum L`, and Lyndon's signed monotonicity theorem characterizes `(P, N)`-monotone isomorphism-invariant Borel (equivalently, bianalytic) subsets of `RelationalConfiguration L V` as model classes `modelsOf θ` with `θ.positiveRelationsIn ⊆ P` and `θ.negativeRelationsIn ⊆ N`, specializing to `IsUpperSet` (`negativeRelationsIn = ∅`) and `IsLowerSet` (`positiveRelationsIn = ∅`).
4. **Nontrivial positive, non-invariance, and polarity-obstruction witnesses on `ℕ`.** Over `FirstOrder.Language.graph` on `ℕ`, reflexive configurations `modelsOf graphReflexiveSentence` form a nonempty proper isomorphism-invariant Borel upper set; the clopen cylinder `{c | c.eval (atom Language.adj ![0, 1]) = true}` is a nonempty proper Borel upper set equal to no `modelsOf θ`; and loopless configurations `modelsOf graphLooplessSentence` form a nonempty proper isomorphism-invariant Borel lower set that fails `IsUpperSet` and equals `modelsOf θ` for no relationally positive sentence `θ` (`θ.negativeRelationsIn = ∅`).

**Main definitions**

- `PaperLib.RelationalConfiguration.instPartialOrderRelationalConfiguration`: scoped pointwise Boolean partial order on `TauCeti.RelationalConfiguration L V`.
- `PaperLib.RelationalConfiguration.SignedConfigLe`: signed configuration preorder `c ≼_{P, N} d` for relation-symbol budgets `P, N`.
- `PaperLib.RelationalConfiguration.IsSignedMonotone`: `(P, N)`-monotone configuration classes.
- `PaperLib.RelationalConfiguration.graphReflexiveSentence`: the relationally positive sentence `∀ x, adj(x, x)` over `FirstOrder.Language.graph`.

**Main results**

- Inside `PaperLib.RelationalConfiguration`:
- `exists_modelsOf_separating_of_isomorphismInvariant`, `exists_modelsOf_eq_tfae`, `analyticSet_and_compl_and_isomorphismInvariant_iff_exists_modelsOf`, `measurableSet_and_isomorphismInvariant_iff_exists_modelsOf_nat`: disjoint-invariant analytic separation and bianalytic López–Escobar characterizations.
- `le_def`, `le_iff_forall_eval_eq_true`, `restrict_mono`, `restrict_le_restrict`, `perm_smul_le_perm_smul_iff`: pointwise partial order characterization, restriction monotonicity, and permutation order-invariance.
- `isSignedMonotone_compl_iff`, `isSignedMonotone_univ_empty_iff`, `isSignedMonotone_empty_univ_iff`: duality and upper/lower-set specializations of signed configuration monotonicity.
- `isSignedMonotone_modelsOf`, `exists_modelsOf_signed_of_measurableSet`, `exists_modelsOf_signed_tfae`, `measurableSet_and_isSignedMonotone_iff_exists_modelsOf`, `measurableSet_and_isUpperSet_iff_exists_negativeRelationsIn_eq_empty`, `measurableSet_and_isLowerSet_iff_exists_positiveRelationsIn_eq_empty`: the signed, positive (`IsUpperSet`), and negative (`IsLowerSet`) López–Escobar theorems on countably infinite carriers.
- `exists_nontrivial_invariant_borel_upperSet_modelsOf_graph`, `exists_measurableSet_isUpperSet_not_exists_modelsOf_graph`, `not_exists_negativeRelationsIn_eq_empty_modelsOf_graphLooplessSentence_nat`, `exists_invariant_borel_isLowerSet_not_positive_modelsOf_graph`: nontrivial positive, non-invariance, and polarity-obstruction witnesses on `ℕ`.

**Sources**: [López–Escobar 1965](https://doi.org/10.4064/fm-57-3-253-272), *An interpolation theorem for denumerably long formulas*; [Vaught 1974](https://doi.org/10.4064/fm-82-3-269-294), *Invariant sets in topology and logic*; [Lyndon 1959](https://doi.org/10.2140/pjm.1959.9.129), *An interpolation theorem in the predicate calculus*; [Keisler 1971](https://doi.org/10.1016/s0049-237x(08)x7034-x), *Model Theory For Infinitary Logic*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*


### Robinson's Joint Consistency Theorem and Malitz's Interpolation Duals for `L_{ω₁ω}`

`PaperLib.ModelTheory.Semantics.Interpolation.Robinson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Semantics/Interpolation/Robinson.lean) · 41 public theorems · 1 definitions · 997 lines

This module develops completeness of `L_{ω₁ω}` theories, Robinson's joint consistency and amalgamation theorems for countable `L_{ω₁ω}` theories over arbitrary base theories, countable-theory and existential dual forms of Malitz's interpolation theorem with universal projective-class separation, embedding preservation up to `L_{ω₁ω}` logical equivalence, and concrete examples on `ℕ`, `ℤ`, and `Fin 2`.

**Main definitions**

- `PaperLib.FirstOrder.Language.Theoryω.IsComplete`: completeness of an `L_{ω₁ω}` theory (satisfiable and entailing every `L_{ω₁ω}` sentence or its negation).

**Main results**

- `PaperLib.FirstOrder.Language.Theoryω.isComplete_iff_models_equiv`, `PaperLib.FirstOrder.Language.Theoryω.isComplete_congr`, `PaperLib.FirstOrder.Language.Theoryω.IsComplete.of_onTheoryω`, `PaperLib.FirstOrder.Language.LEquiv.isComplete_onTheoryω_iff`, `PaperLib.FirstOrder.Language.LEquiv.isComplete_onTheoryω_iff_of_countable`: completeness API and invariance under semantic equivalence, injective language maps, and language equivalences.
- `PaperLib.FirstOrder.Language.Theoryω.isComplete_of_countable_categorical`, `PaperLib.FirstOrder.Language.Theoryω.isComplete_singleton_scottSentence`, `PaperLib.FirstOrder.Language.Theoryω.exists_scott_sentence_isComplete`: countable-categoricity completeness criterion and `L_{ω₁ω}`-completeness of Scott sentences of countable nonempty structures.
- `PaperLib.FirstOrder.Language.Theoryω.robinson_amalgamation_tfae`, `PaperLib.FirstOrder.Language.Theoryω.isSatisfiable_union_sumMap_iff`, `PaperLib.FirstOrder.Language.Theoryω.isSatisfiable_union_sumMap_iff_of_decides`, `PaperLib.FirstOrder.Language.Theoryω.robinson_joint_consistency`, `PaperLib.FirstOrder.Language.Theoryω.exists_countable_joint_model_of_isComplete`, `PaperLib.FirstOrder.Language.Theoryω.isSatisfiable_union_iff_no_separator`, `PaperLib.FirstOrder.Language.Theoryω.robinson_joint_consistency_sublang`: amalgamated and shared-symbol joint consistency equivalences and Robinson's joint consistency theorem for countable `L_{ω₁ω}` extensions of an `L_{ω₁ω}`-complete theory of arbitrary cardinality.
- `PaperLib.FirstOrder.Language.Theoryω.malitz_interpolation`, `PaperLib.FirstOrder.Language.malitz_interpolation_existential`, `PaperLib.FirstOrder.Language.Theoryω.malitz_interpolation_existential`, `PaperLib.FirstOrder.Language.malitz_interpolation_existential_theory`, `PaperLib.FirstOrder.Language.malitz_pcSeparation_entails`, `PaperLib.FirstOrder.Language.malitz_pcSeparation`, `PaperLib.FirstOrder.Language.Sentenceω.realize_of_embedding_of_equiv_universal`, `PaperLib.FirstOrder.Language.Sentenceω.realize_of_embedding_of_equiv_existential`: countable-theory and existential Malitz interpolation, universal `PC_{ω₁ω}` separation against existential classes, and descent/ascent along embeddings up to logical equivalence on nonempty structures.
- `PaperLib.FirstOrder.Language.Theoryω.isComplete_singleton_infiniteSentence_empty`, `PaperLib.FirstOrder.Language.Theoryω.not_isComplete_empty_language`, `PaperLib.FirstOrder.Language.Theoryω.exists_countable_infinite_joint_model`, `PaperLib.FirstOrder.Language.Theoryω.exists_nontrivial_isComplete_empty_language`, `PaperLib.FirstOrder.Language.Theoryω.exists_nontrivial_not_isComplete_empty_language`, `PaperLib.FirstOrder.Language.Theoryω.exists_nontrivial_joint_model_infiniteSentence_order`, and `PaperLib.FirstOrder.Language.Theoryω.exists_countable_infinite_joint_model_over_infiniteSentence` for completeness of `{Language.empty.infiniteSentence}`, countably infinite joint models for countable theories admitting infinite models, and concrete examples on `ℕ`, `ℤ`, and `Fin 2`.

**Literature-linked results**

- *theorem, exact match* — Completeness of an L_{omega_1,omega} theory (satisfiable and deciding every L_{omega_1,omega} sentence). (1 declaration; Keisler 1971; Hodges 1993)
- *theorem, close match* — Countable-categoricity completeness criterion and L_{omega_1,omega}-completeness of Scott sentences for countable nonempty structures. (3 declarations; Scott 2014; Keisler 1971)
- *theorem, close match* — Infinitary Robinson joint consistency and amalgamated joint-model theorems for countable L_{omega_1,omega} theories over complete base theories. (7 declarations; Robinson 1956; López–Escobar 1965; Keisler 1971)
- *theorem, exact match* — Malitz's universal and existential interpolation theorems, projective-class separation, and embedding preservation consequences in L_{omega_1,omega}. (8 declarations; Malitz 1971; Keisler 1971)

**Sources**: [Keisler 1971](https://doi.org/10.1016/s0049-237x(08)x7034-x), *Model Theory For Infinitary Logic*; [Karp 1964](https://doi.org/10.1016/s0049-237x(08)x7021-1), *Languages with Expressions of Infinite Length*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Marker 2016](https://doi.org/10.1017/cbo9781316855560), *Lectures on Infinitary Model Theory*; [Scott 2014](https://doi.org/10.1016/b978-0-7204-2233-7.50036-8), *LOGIC WITH DENUMERABLY LONG FORMULAS AND FINITE STRINGS OF QUANTIFIERS**The author is very much indebted to Carol Karp, E. G. K. Lopez-Escobar, and Czeslaw Ryll-Nardzewski for much stimulating correspondence and many interesting conversations on the topic of this paper.*; [Robinson 1956](https://doi.org/10.1016/s1385-7258(56)50008-x), *A Result on Consistency and its Application to the Theory of Definition*; [López–Escobar 1965](https://doi.org/10.4064/fm-57-3-253-272), *An interpolation theorem for denumerably long formulas*; [Malitz 1971](https://doi.org/10.2307/2270256), *Infinitary analogs of theorems from first order model theory*


### The Lindenbaum–Tarski Boolean Algebra: Construction and Functoriality

`PaperLib.ModelTheory.Semantics.Lindenbaum.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Semantics/Lindenbaum/Basic.lean) · 45 public theorems · 12 definitions · 599 lines

This module constructs the Lindenbaum–Tarski algebra $\mathbf{B}_n(T, \alpha)$ of bounded first-order formulas modulo semantic equivalence over an arbitrary $\mathcal{L}$-theory $T$, equips it with its Boolean algebra structure ordered by semantic entailment, and establishes functoriality along theory consequence, theory inclusions, language homomorphisms, variable relabelings, and evaluations in models.

**Main declarations**

- `FirstOrder.Language.Theory.BoundedLindenbaum`, `FirstOrder.Language.Theory.boundedLindenbaum_def`, `FirstOrder.Language.Theory.Lindenbaum`, `FirstOrder.Language.Theory.SentenceLindenbaum`, `FirstOrder.Language.Theory.BoundedLindenbaum.mk`, `FirstOrder.Language.Theory.BoundedLindenbaum.mk_def`, `FirstOrder.Language.Theory.BoundedLindenbaum.mk_eq_mk`, `FirstOrder.Language.Theory.BoundedLindenbaum.surjective_mk`: quotient construction and basic API for bounded-formula, formula, and sentence Lindenbaum–Tarski algebras.
- `FirstOrder.Language.Theory.Iff.sup`, `FirstOrder.Language.Theory.Iff.inf`, `FirstOrder.Language.Theory.BoundedLindenbaum.instBooleanAlgebra`, `FirstOrder.Language.Theory.BoundedLindenbaum.mk_le_mk`, `FirstOrder.Language.Theory.BoundedLindenbaum.mk_eq_top`, `FirstOrder.Language.Theory.BoundedLindenbaum.mk_eq_bot`: Boolean algebra structure and characterization of order, top, and bottom.
- `FirstOrder.Language.Theory.BoundedLindenbaum.mapTheory`, `FirstOrder.Language.Theory.BoundedLindenbaum.ofSubset`, `FirstOrder.Language.Theory.BoundedLindenbaum.mapLHom`, `FirstOrder.Language.Theory.BoundedLindenbaum.relabelEquiv`, `FirstOrder.Language.Theory.BoundedLindenbaum.realizeHom`, `FirstOrder.Language.Theory.BoundedLindenbaum.evalBoolHom`, `FirstOrder.Language.Theory.Lindenbaum.relabel`, `FirstOrder.Language.Theory.Lindenbaum.relabelOrderIso`, `FirstOrder.Language.Theory.Lindenbaum.coe_relabelOrderIso_eq_relabel`: functoriality along theories, language homomorphisms, variable relabelings, and model valuations.

**Literature-linked results**

- *theorem, exact match* — Lindenbaum-Tarski quotient algebras B_n(T, alpha), B(T, alpha), B(T), quotient projection, and Boolean-algebra homomorphisms induced by theory consequence, inclusions, language maps, variable relabelings, and model realizations. (12 declarations; Tarski 1935; Tarski 1936; Rasiowa & Sikorski 1963; Hodges 1993)
- *theorem, exact match* — Boolean algebra structure on the Lindenbaum-Tarski quotient of bounded first-order formulas modulo T. (1 declaration; Tarski 1935; Rasiowa & Sikorski 1963)
- *theorem, exact match* — Algebraic characterization of equality, entailment order, top/bottom elements, surjectivity, and functorial composition on Lindenbaum-Tarski algebras. (8 declarations; Tarski 1935; Rasiowa & Sikorski 1963; Hodges 1993)

**Sources**: [Rasiowa & Sikorski 1963](https://openalex.org/W1480405493), *The mathematics of metamathematics*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Chang & Keisler 1990](https://doi.org/10.1016/s0049-237x(08)x7004-1), *Model Theory*; [Tarski 1935](https://doi.org/10.4064/fm-25-1-503-526), *Grundzüge der Systemenkalküls I*; [Tarski 1936](https://doi.org/10.4064/fm-26-1-283-301), *Grundzüge des Systemenkalküls II*


### Nontrivial Complete and Incomplete Witnesses for Lindenbaum–Tarski Algebras

`PaperLib.ModelTheory.Semantics.Lindenbaum.Examples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Semantics/Lindenbaum/Examples.lean) · 12 public theorems · 2 definitions · 209 lines

This module constructs concrete separation witnesses for Lindenbaum–Tarski algebras: over `Language.empty.infiniteTheory`, the sentence algebra is isomorphic to `Bool` while the two-variable formula algebra contains an element strictly between `⊥` and `⊤`; over the empty theory in `Language.empty` and in `propFlagLanguage`, the sentence algebra admits strictly intermediate classes realized on nontrivial models.

**Main declarations**

- `FirstOrder.Language.existsDistinctPairSentence`, `FirstOrder.Language.existsDistinctPairSentence_def`, `FirstOrder.Language.realize_existsDistinctPairSentence_iff`: the pure-equality sentence asserting existence of two distinct elements.
- `FirstOrder.Language.Theory.instNontrivialSentenceLindenbaumInfiniteTheoryEmpty`, `FirstOrder.Language.Theory.bot_lt_top_sentenceLindenbaum_infiniteTheory_empty`, `FirstOrder.Language.Theory.infiniteTheoryEmptySentenceLindenbaumOrderIsoBool`, `FirstOrder.Language.Theory.bot_lt_mk_equal_infiniteTheory_empty`, `FirstOrder.Language.Theory.mk_equal_lt_top_infiniteTheory_empty`, `FirstOrder.Language.Theory.exists_strict_between_lindenbaum_infiniteTheory_empty`: complete theory witness separating $\mathbf{B}(T_{\infty}) \simeq \mathrm{Bool}$ from the nontrivial two-variable formula algebra $\mathbf{B}(T_{\infty}, \{0, 1\})$.
- `FirstOrder.Language.Theory.bot_lt_mk_existsDistinctPairSentence_empty`, `FirstOrder.Language.Theory.mk_existsDistinctPairSentence_lt_top_empty`, `FirstOrder.Language.Theory.exists_strict_between_sentenceLindenbaum_empty`, `FirstOrder.Language.Theory.bot_lt_mk_propFlagSentence_empty`, `FirstOrder.Language.Theory.mk_propFlagSentence_lt_top_empty`, `FirstOrder.Language.Theory.exists_nontrivial_models_strict_between_sentenceLindenbaum`: incomplete-theory sentence witnesses over `Language.empty` and `propFlagLanguage`.

**Literature-linked results**

- *theorem, narrower than source* — Two-element Boolean algebra isomorphism B(T_infty) ~= Bool for the complete pure-equality theory of infinite sets. (1 declaration; Rasiowa & Sikorski 1963; Hodges 1993)
- *theorem, narrower than source* — Separation witnesses exhibiting strictly intermediate classes in B(T_infty, Fin 2) and in incomplete sentence algebras B(empty). (6 declarations; Rasiowa & Sikorski 1963; Hodges 1993)

**Sources**: [Rasiowa & Sikorski 1963](https://openalex.org/W1480405493), *The mathematics of metamathematics*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*


### Quantifier Adjunctions, Satisfiability, and Completeness on Lindenbaum–Tarski Algebras

`PaperLib.ModelTheory.Semantics.Lindenbaum.Quantifiers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Semantics/Lindenbaum/Quantifiers.lean) · 28 public theorems · 8 definitions · 350 lines

This module develops Lawvere's existential–weakening–universal Galois adjoint triple $\exists_n \dashv w_n \dashv \forall_n$ on bounded-formula Lindenbaum–Tarski algebras $\mathbf{B}_n(T, \alpha)$ — including Galois insertion/coinsertion, injectivity and order-embedding of weakening, De Morgan quantifier duality, and Frobenius reciprocity — together with algebraic characterizations of theory satisfiability and completeness via $\mathbf{B}_n(T, \alpha)$ and $\mathbf{B}(T) \simeq \mathrm{Bool}$.

**Main declarations**

- `FirstOrder.Language.Theory.BoundedLindenbaum.weaken`, `FirstOrder.Language.Theory.BoundedLindenbaum.ex`, `FirstOrder.Language.Theory.BoundedLindenbaum.all`, `FirstOrder.Language.Theory.BoundedLindenbaum.gc_ex_weaken`, `FirstOrder.Language.Theory.BoundedLindenbaum.gc_weaken_all`, `FirstOrder.Language.Theory.BoundedLindenbaum.ex_le_iff`, `FirstOrder.Language.Theory.BoundedLindenbaum.weaken_le_iff`, `FirstOrder.Language.Theory.BoundedLindenbaum.ex_weaken`, `FirstOrder.Language.Theory.BoundedLindenbaum.all_weaken`, `FirstOrder.Language.Theory.BoundedLindenbaum.giExWeaken`, `FirstOrder.Language.Theory.BoundedLindenbaum.gciWeakenAll`, `FirstOrder.Language.Theory.BoundedLindenbaum.injective_weaken`, `FirstOrder.Language.Theory.BoundedLindenbaum.weakenOrderEmbedding`, `FirstOrder.Language.Theory.BoundedLindenbaum.compl_ex`, `FirstOrder.Language.Theory.BoundedLindenbaum.compl_all`, `FirstOrder.Language.Theory.BoundedLindenbaum.ex_inf_weaken`: Lawvere's quantifier adjoint triple, Galois insertion/coinsertion, order-embedding of weakening, De Morgan duality, and Frobenius reciprocity.
- `FirstOrder.Language.Theory.BoundedLindenbaum.bot_ne_top_iff`, `FirstOrder.Language.Theory.BoundedLindenbaum.nontrivial_iff`, `FirstOrder.Language.Theory.BoundedLindenbaum.subsingleton_iff`: algebraic characterizations of satisfiability and unsatisfiability.
- `FirstOrder.Language.Theory.isComplete_iff_sentenceLindenbaum`, `FirstOrder.Language.Theory.IsComplete.boolOrderIsoSentenceLindenbaum`, `FirstOrder.Language.Theory.IsComplete.sentenceLindenbaumOrderIsoBool`: completeness characterization and canonical order isomorphism $\mathbf{B}(T) \simeq \mathrm{Bool}$.

**Literature-linked results**

- *theorem, exact match* — Weakening homomorphism, existential and universal quantifier maps, Galois insertion/coinsertion bundles, and Bool isomorphism of the sentence algebra for complete theories. (8 declarations; Lawvere 1969; Rasiowa & Sikorski 1963)
- *theorem, exact match* — Lawvere's Galois adjoint triple exists_n -| w_n -| forall_n, injectivity of weakening, De Morgan quantifier duality, and Frobenius reciprocity exists_n(b /\ w_n(a)) = exists_n(b) /\ a. (11 declarations; Lawvere 1969)
- *theorem, exact match* — Algebraic characterization of satisfiability (nontriviality of B_n(T, alpha)) and completeness (two-element sentence algebra B(T)). (4 declarations; Tarski 1935; Rasiowa & Sikorski 1963; Hodges 1993)

**Sources**: [Rasiowa & Sikorski 1963](https://openalex.org/W1480405493), *The mathematics of metamathematics*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Lawvere 1969](https://doi.org/10.1111/j.1746-8361.1969.tb01194.x), *Adjointness in Foundations*; [Tarski 1935](https://doi.org/10.4064/fm-25-1-503-526), *Grundzüge der Systemenkalküls I*


### Stone Duality Between Formula Lindenbaum–Tarski Algebras and Type Spaces

`PaperLib.ModelTheory.Semantics.Lindenbaum.StoneDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Semantics/Lindenbaum/StoneDuality.lean) · 17 public theorems · 2 definitions · 278 lines

This module establishes compactness and the Baire property for the Stone space $S_{\alpha}(T)$ (`T.CompleteType α`), characterizes clopen subsets as basic cylinders $V_{\widehat{\varphi}}$ of formulas, equates semantic entailment and equivalence with inclusion and equality of basic cylinders, and constructs the Stone duality order isomorphism $\mathbf{B}(T, \alpha) \simeq \mathrm{Clopen}(S_{\alpha}(T))$.

**Main declarations**

- `FirstOrder.Language.Theory.CompleteType.instCompactSpace`, `FirstOrder.Language.Theory.CompleteType.instBaireSpace`: compactness and Baire property of the space of complete $\alpha$-types over $T$.
- `FirstOrder.Language.Theory.CompleteType.bot_not_mem`, `FirstOrder.Language.Theory.CompleteType.typesWith_bot`, `FirstOrder.Language.Theory.CompleteType.mem_sup_iff`, `FirstOrder.Language.Theory.CompleteType.typesWith_sup`, `FirstOrder.Language.Theory.CompleteType.mem_imp_iff`, `FirstOrder.Language.Theory.CompleteType.typesWith_foldr_sup`, `FirstOrder.Language.Theory.CompleteType.isClopen_iff_exists_sentence`, `FirstOrder.Language.Theory.CompleteType.isClopen_iff_exists_formula`: Boolean operations on basic cylinders and clopen definability in $S_{\alpha}(T)$.
- `FirstOrder.Language.Theory.imp_iff_typesWith_subset`, `FirstOrder.Language.Theory.iff_iff_typesWith_eq`: correspondence between semantic entailment or equivalence and cylinder inclusion or equality.
- `FirstOrder.Language.Formula.clopenTypesWith`, `FirstOrder.Language.Theory.Lindenbaum.clopensOrderIso`: bundled clopen basic cylinders and the Stone duality order isomorphism $\mathbf{B}(T, \alpha) \simeq \mathrm{Clopen}(S_{\alpha}(T))$.

**Literature-linked results**

- *theorem, exact match* — Compactness and Baire-space property of the Stone space S_alpha(T) of complete alpha-types over T. (2 declarations; Stone 1936; Hodges 1993; Marker 2002)
- *theorem, exact match* — Clopen basic cylinder map and Stone duality order isomorphism B(T, alpha) ~= Clopen(S_alpha(T)). (2 declarations; Stone 1936; Hodges 1993; Tent & Ziegler 2012)
- *theorem, exact match* — Clopen definability in S_alpha(T) by single formulas and equivalence between semantic entailment/equivalence and cylinder inclusion/equality. (4 declarations; Stone 1936; Hodges 1993; Tent & Ziegler 2012)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Rasiowa & Sikorski 1963](https://openalex.org/W1480405493), *The mathematics of metamathematics*; [Stone 1936](https://doi.org/10.1090/s0002-9947-1936-1501865-8), *The theory of representations for Boolean algebras*


### Free-Variable and Symbol Locality of First-Order Realization

`PaperLib.ModelTheory.Semantics.Locality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Semantics/Locality.lean) · 152 public theorems · 15 definitions · 1,214 lines

This module develops decidability-free variable supports and arity-tagged occurring symbol sets for finitary first-order terms, bounded formulas, formulas, sentences, and theories, together with syntactic stability, valuation and symbol-agreement locality, sublanguage descent, and nontrivial separation witnesses on `Fin 2`. It complements `TauCeti`'s `Term.functionsIn`, `symbSublang`, and infinitary `BoundedFormulaInf` support APIs.

**Main declarations**

- `FirstOrder.Language.Term.varSet`, `FirstOrder.Language.Term.varSetLeft`, `FirstOrder.Language.BoundedFormula.freeVarSet`: decidability-free variable supports.
- `FirstOrder.Language.BoundedFormula.functionsIn`, `FirstOrder.Language.BoundedFormula.relationsIn`, `FirstOrder.Language.Theory.functionsIn`, `FirstOrder.Language.Theory.relationsIn`: arity-tagged occurring function and relation symbols.
- `FirstOrder.Language.Term.realize_congr_varSet`, `FirstOrder.Language.Term.realize_congr_varSetLeft`, `FirstOrder.Language.BoundedFormula.realize_congr_freeVarSet`, `FirstOrder.Language.Formula.realize_congr_freeVarSet`: decidability-free valuation locality.
- `FirstOrder.Language.BoundedFormula.realize_congr_of_agreeOn`, `FirstOrder.Language.Sentence.realize_congr_of_agreeOn`, `FirstOrder.Language.Theory.model_iff_of_agreeOn`: symbol-agreement locality.
- `FirstOrder.Language.BoundedFormula.restrictSymbols`, `FirstOrder.Language.BoundedFormula.onBoundedFormula_restrictSymbols`, `FirstOrder.Language.BoundedFormula.realize_restrictSymbols`, `FirstOrder.Language.Sentence.realize_restrictSymbols_self`, `FirstOrder.Language.LHom.exists_eq_onBoundedFormula_of_subset_range`, `FirstOrder.Language.LHom.exists_eq_onSentence_of_subset_range`: sublanguage descent and pullback.
- `FirstOrder.Language.reflFirstVarFormula`, `FirstOrder.Language.eqTwoVarsFormula`, `FirstOrder.Language.twoUnaryPredLanguage`, `FirstOrder.Language.twoUnaryPredUnivStructure`, `FirstOrder.Language.twoUnaryPredEmptyStructure`, `FirstOrder.Language.exists_freeVarSet_locality_separation_fin_two`, `FirstOrder.Language.exists_symbol_locality_separation_fin_two`: nontrivial `Fin 2` witnesses.

**Literature-linked results**

- *theorem, exact match* — Variable-support sets, occurring symbol sets for bounded formulas and theories, and syntactic restriction to a sublanguage. (8 declarations; Ebbinghaus, Flum & Thomas 1994; Enderton 2001; Hodges 1993)
- *theorem, exact match* — Finiteness of variable and symbol supports, the Coincidence Lemma for valuations and symbol-agreeing structures, and reduct satisfaction equivalence under sublanguage descent. (16 declarations; Ebbinghaus, Flum & Thomas 1994; Enderton 2001; Hodges 1993)

**Sources**: [Ebbinghaus, Flum & Thomas 1994](https://doi.org/10.1007/978-1-4757-2355-7), *Mathematical Logic*; [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*


### Parametric Beth Definability for Valued Fields

`PaperLib.ModelTheory.Semantics.ParametricValuedBeth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Semantics/ParametricValuedBeth.lean) · 13 public theorems · 21 definitions · 1,272 lines

This module proves the **Parametric Beth Definability Theorem for Valued Fields** (W. Hodges, *Model Theory*, Theorem 6.6.4, generalized to $n$ parameter constants in the language of valued rings) under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.FirstOrder.ValuedField.valWithConstLang`: the language $\mathcal{L}_{\mathrm{val}}(c_0, \dots, c_{n-1})$ of valued rings with `n` constant symbols.
- `PaperLib.FirstOrder.ValuedField.valWithConstStructure`: expansion of `FirstOrder.ValuedField.valStructure A` on a field `K` by constant interpretations `c : Fin n → K`.

**Main results**

- `PaperLib.FirstOrder.ValuedField.valWithConstStructure_isExpansionOn`, `PaperLib.FirstOrder.ValuedField.realize_lhomWithConstants_onSentence`, `PaperLib.FirstOrder.ValuedField.realize_lhomWithConstants_onFormula`: realization of $\mathcal{L}_{\mathrm{val}}$-sentences and formulas in `valWithConstStructure A c` reduces to `FirstOrder.ValuedField.valStructure A`.
- `PaperLib.FirstOrder.ValuedField.valWithConstStructure_ring_isExpansionOn`, `PaperLib.FirstOrder.ValuedField.realize_ringLHom_withConstants_onSentence`, `PaperLib.FirstOrder.ValuedField.realize_ringLHom_withConstants_onFormula`: realization of $\mathcal{L}_{\mathrm{ring}}$-sentences and formulas in `valWithConstStructure A c` reduces to `FirstOrder.Ring.compatibleRingOfRing K`.
- `PaperLib.FirstOrder.ValuedField.valWithConstStructure_funMap_con`, `PaperLib.FirstOrder.ValuedField.realize_con_term`: interpretation of constant symbols `Language.valuedRing.con i` as `c i`.
- `PaperLib.FirstOrder.ValuedField.model_valuedField_withConstants`: every `valWithConstStructure A c` models the lifted theory of valued fields.
- `PaperLib.FirstOrder.ValuedField.exists_ringFormula_of_unique_model_withConstants`: explicit parametric $\mathcal{L}_{\mathrm{ring}}$-formula extraction from implicit uniqueness across universes.
- `PaperLib.FirstOrder.ValuedField.beth_definability_valuedField_withConstants`: equivalence between implicit uniqueness and uniform parametric $\mathcal{L}_{\mathrm{ring}}$-definability.

**Literature-linked results**

- *theorem, narrower than source* — Parametric Beth definability theorem (Hodges 1993, Theorem 6.6.4) generalized to n constant parameters in valued-field theories: implicit uniqueness of the valuation subring is equivalent to uniform explicit definability by a single L_ring-formula in 1 + n free variables. (2 declarations; Hodges 1993; Beth 1953; Craig 1957)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Engler & Prestel 2005](https://doi.org/10.1007/3-540-30035-x), *Valued Fields*; [Beth 1953](https://doi.org/10.1016/s1385-7258(53)50042-3), *On Padoa's Method in the Theory of Definition*; [Craig 1957](https://doi.org/10.2307/2963594), *Three uses of the Herbrand-Gentzen theorem in relating model theory and proof theory*


### Positive Homomorphism Preservation, Direct Products, and Horn Formulas

`PaperLib.ModelTheory.Semantics.Preservation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Semantics/Preservation.lean) · 95 public theorems · 17 definitions · 1,080 lines

This module develops syntactic fragments and semantic preservation theorems for first-order homomorphisms, congruence quotients, and direct products over an arbitrary first-order language `L`, building on the canonical direct/binary product structures and `BoundedFormula.IsStrictHornMatrix` from `PaperLib.ModelTheory.UniversalAlgebra.Product` and the congruence quotient API `Congruence` from `PaperLib.ModelTheory.UniversalAlgebra.Congruence`:

1. **Positive existential and positive formulas** (`BoundedFormula.IsPositiveExistential`, `BoundedFormula.IsPositive`): structural closure, unconditional forward preservation of positive existential formulas along arbitrary `L`-homomorphisms, and Lyndon's forward preservation of positive formulas along surjective `L`-homomorphisms, Mathlib prestructure quotients (`Quotient.mkHom`, `Prestructure.realize_quotient_of_isPositive`), and general congruence quotients (`Congruence.realize_quotient_of_isPositive`), together with the compatibility bridge `Quotient.quotientEquivMathlibQuotient_comp_quotMk`.
2. **Conjunctions of atoms and McKinsey–Horn direct-product preservation** (`BoundedFormula.IsConjAtoms`, `BoundedFormula.IsStrictHorn`, `BoundedFormula.IsHorn`, `Theory.IsStrictHorn`, `Theory.IsHorn`): coordinatewise realization of conjunctions of atoms in direct and binary products, inclusion of strict Horn matrices and their universal closures into strict Horn formulas (`BoundedFormula.IsStrictHornMatrix.isStrictHorn`, `BoundedFormula.IsStrictHornMatrix.isStrictHorn_alls`), preservation of strict Horn formulas and theories under arbitrary direct products (including over empty index sets), and preservation of general Horn formulas and theories under nonempty direct products and binary products.
3. **Sharpness counterexamples on nontrivial carriers**: failure of negated atomic preservation along `ℤ → ZMod 2`, failure of positive universal sentence preservation along a non-surjective homomorphism on `Fin 2`, failure of `⊥` in an empty direct product of `Fin 2` factors, and failure of the integral-domain zero-product disjunction in `ℤ × ℤ`.

**Main declarations**

- `FirstOrder.Language.BoundedFormula.isAtomic_subst_iff`, `FirstOrder.Language.BoundedFormula.IsPositiveExistential`, `FirstOrder.Language.BoundedFormula.IsPositive`, `FirstOrder.Language.BoundedFormula.IsPositiveExistential.realize_hom`, `FirstOrder.Language.BoundedFormula.IsPositive.realize_hom_of_surjective`, `FirstOrder.Language.Quotient.mkHom`, `FirstOrder.Language.Prestructure.realize_quotient_of_isPositive`, `FirstOrder.Language.Congruence.realize_quotient_of_isPositive`, `FirstOrder.Language.Quotient.quotientEquivMathlibQuotient_comp_quotMk`.
- `FirstOrder.Language.BoundedFormula.IsConjAtoms`, `FirstOrder.Language.BoundedFormula.IsStrictHorn`, `FirstOrder.Language.BoundedFormula.IsHorn`, `FirstOrder.Language.BoundedFormula.IsStrictHornMatrix.isStrictHorn`, `FirstOrder.Language.BoundedFormula.IsStrictHornMatrix.isStrictHorn_alls`, `FirstOrder.Language.Theory.IsStrictHorn`, `FirstOrder.Language.Theory.IsHorn`, `FirstOrder.Language.BoundedFormula.IsStrictHorn.realize_pi`, `FirstOrder.Language.Theory.IsStrictHorn.model_pi`, `FirstOrder.Language.BoundedFormula.IsHorn.realize_pi`, `FirstOrder.Language.Theory.IsHorn.model_pi`, `FirstOrder.Language.BoundedFormula.IsHorn.realize_prod`, `FirstOrder.Language.Theory.IsHorn.model_prod`.

**Literature-linked results**

- *theorem, exact match* — Syntactic classes of positive existential formulas, positive formulas, and conjunctions of atoms, together with the canonical quotient homomorphism. (4 declarations; Lyndon 1959; Hodges 1993)
- *theorem, exact match* — Strict Horn and Horn bounded formulas and theories. (4 declarations; Horn 1951; McKinsey 1943; Hodges 1993)
- *theorem, exact match* — Forward preservation of positive existential formulas along arbitrary homomorphisms and of positive formulas along surjective homomorphisms and congruence/prestructure quotients (forward direction of Lyndon's theorem). (8 declarations; Lyndon 1959; Hodges 1993; Tent & Ziegler 2012)
- *theorem, exact match* — McKinsey-Horn direct-product preservation theorems for strict Horn (arbitrary index types) and Horn (nonempty index types and binary products) formulas and sentences. (8 declarations; Horn 1951; McKinsey 1943; Chang & Morel 1958; Hodges 1993)
- *theorem, exact match* — Typeclass instances witnessing closure of strict Horn and Horn theory models under direct products. (3 declarations; Horn 1951; McKinsey 1943; Hodges 1993)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Lyndon 1959](https://doi.org/10.2140/pjm.1959.9.143), *Properties preserved under homomorphism*; [Horn 1951](https://doi.org/10.2307/2268661), *On sentences which are true of direct unions of algebras*; [McKinsey 1943](https://doi.org/10.2307/2268172), *The decision problem for some classes of sentences without quantifiers*; [Chang & Morel 1958](https://doi.org/10.2307/2964395), *On closure under direct product*


### Feferman–Vaught Finite-Subset Preservation for Direct Products

`PaperLib.ModelTheory.Semantics.ProductFiniteSubset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Semantics/ProductFiniteSubset.lean) · 8 public theorems · 1 definitions · 869 lines

This module strengthens the Feferman–Vaught determining-sequence analysis to a cardinality-truncated form (`PaperLib.FirstOrder.Language.BoundedFormula.exists_fvCardDetermining`) and derives **Feferman–Vaught Theorem 6.6** on finite-subset stability for direct products over an arbitrary first-order language `L` (without assuming `[∀ i, Nonempty (M i)]`), proved unconditionally under standard Lean axioms inside `namespace PaperLib.FirstOrder.Language`:

1. **Cardinality-truncated Feferman–Vaught determination**: for every bounded `L`-formula `φ : L.BoundedFormula α k`, there exist a finite length `m : ℕ`, a cutoff `K ≥ 1`, and determining formulas `θ : Fin m → L.BoundedFormula α k` such that satisfaction of `φ` in `∀ i : ι, M i` depends only on the truncated cardinalities `min (ENat.card {i | ∀ j, (θ j).Realize v_i xs_i ↔ s j = true}) K : ℕ∞` across Boolean truth patterns `s : Fin m → Bool`.
2. **Feferman–Vaught finite-subset theorem**: for every bounded formula `φ` (or formula, or sentence), there is a uniform bound `n : ℕ` such that whenever `φ` holds in `∀ i : ι, M i` at `(v, xs)`, there exists a finite subset `J : Finset ι` with `J.card ≤ n` such that `φ` holds in every intermediate subproduct `∀ i : J', M i.1` with `(J : Set ι) ⊆ J'` (and in particular every finite extension `J ⊆ J'` of `Finset ι`), together with a non-vacuity and sharpness witness on `ZMod 2`.

**Main results**

- `PaperLib.FirstOrder.Language.BoundedFormula.exists_fvCardDetermining`, `PaperLib.FirstOrder.Language.Formula.exists_fvCardDetermining`, `PaperLib.FirstOrder.Language.Sentence.exists_fvCardDetermining`: Feferman–Vaught determination up to bounded Boolean-atom multiplicities.
- `PaperLib.FirstOrder.Language.BoundedFormula.exists_fefermanVaught_finiteSubset`, `PaperLib.FirstOrder.Language.Formula.exists_fefermanVaught_finiteSubset`, `PaperLib.FirstOrder.Language.Sentence.exists_fefermanVaught_finiteSubset`, `PaperLib.FirstOrder.Language.Sentence.exists_fefermanVaught_finiteSubset_finset`: uniform finite-subset persistence for direct products (Feferman–Vaught Theorem 6.6).
- `PaperLib.FirstOrder.Language.exists_fefermanVaught_finiteSubset_zmodTwo`: non-vacuity and sharpness witness on nontrivial products of `ZMod 2`.

**Literature-linked results**

- *theorem, close match* — Cardinality-truncated Feferman-Vaught determination theorem for direct products across bounded formulas, formulas, and sentences. (3 declarations; Feferman & Vaught 1959; Hodges 1993)
- *theorem, exact match* — Feferman-Vaught Theorem 6.6 (finite-subset persistence for direct products): uniform finite bound n such that satisfaction in Prod_i M_i persists across all intermediate subproducts containing a witness subset J of size &lt;= n. (4 declarations; Feferman & Vaught 1959; Hodges 1993)
- *theorem, narrower than source* — Sharpness and non-vacuity witness on N -> ZMod 2 for exists x, x != 0 showing the witness subset J cannot in general be empty. (1 declaration; Feferman & Vaught 1959)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Chang & Keisler 1990](https://doi.org/10.1016/s0049-237x(08)x7004-1), *Model Theory*; [Feferman & Vaught 1959](https://doi.org/10.4064/fm-47-1-57-103), *The first order properties of products of algebraic systems*


### Homomorphism and Monotonicity Preservation of Relativized Positive Existential Formulas

`PaperLib.ModelTheory.Semantics.RelativizedPreservation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Semantics/RelativizedPreservation.lean) · 8 public theorems · 0 definitions · 197 lines

This module proves syntactic closure of `BoundedFormula.IsPrimitivePositive` and `BoundedFormula.IsPositiveExistential` under finite conjunctions and disjunctions, together with homomorphism preservation and unary-predicate monotonicity for unary relativizations `PaperLib.RelLanguage.BoundedFormula.relativizeUnary`.

**Main results**

- **Finite Boolean folds**: `PaperLib.ModelTheory.Semantics.isPrimitivePositive_foldr_inf`, `PaperLib.ModelTheory.Semantics.isPositiveExistential_foldr_inf`, and `PaperLib.ModelTheory.Semantics.isPositiveExistential_foldr_sup`.
- **Relativized homomorphism preservation**: `PaperLib.ModelTheory.Semantics.isPositiveExistential_realize_relativizeUnary_map_hom`, `PaperLib.ModelTheory.Semantics.isPrimitivePositive_realize_relativizeUnary_map_hom`, and `PaperLib.ModelTheory.Semantics.isPositiveExistential_realize_relativizeUnary_formula_map_hom`.
- **Relativized predicate monotonicity**: `PaperLib.ModelTheory.Semantics.isPositiveExistential_realize_relativizeUnary_mono` and `PaperLib.ModelTheory.Semantics.isPrimitivePositive_realize_relativizeUnary_mono`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.ModelTheory.Semantics.RelativizedPreservation`: Syntactic closure of primitive-positive and positive existential first-order bounded formulas under finite conjunctions and disjunctions, homomorphism preservation of unary relativizations, and unary-predicate monotonicity. (8 declarations; Hodges 1993; Marker 2002; Tent & Ziegler 2012)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*


### Semiring Semantics of First-Order Logic

`PaperLib.ModelTheory.Semantics.Semiring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Semantics/Semiring.lean) · 115 public theorems · 22 definitions · 1,261 lines

Flags: 1 formalization caveat

Semiring interpretations, compositional evaluation, elementary equivalence, and core structural theorems for first-order logic in negation normal form over relational vocabularies, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Semiring Interpretations and Semantics**: `FirstOrder.Language.SemiringInterpretation`, `IsModelDefining`, `toStructure`, `ofStructure`, `Iso`, `compRingHom`, `eval`, `FirstOrder.Language.NNFSentence.eval`, `ElemEquiv`, `ElemEquivUpTo`, `SentenceElemEquiv`, and `SentenceElemEquivUpTo`.
2. **Core General Theorems**: Isomorphism Lemma (`Iso.eval_eq`, `Iso.sentenceEval_eq`, `Iso.elemEquiv`, `Iso.elemEquivUpTo`), Fundamental Property (`eval_compRingHom`, `sentenceEval_compRingHom`, `elemEquiv_compRingHom`, `elemEquivUpTo_compRingHom`), Separating Homomorphism Reduction (`IsSeparatingPairs`, `IsDiagonalSeparating`, `eval_eq_of_isSeparatingPairs`, `eval_eq_of_isDiagonalSeparating`), and the Domain-Size Formula and Lemma (`exactCardFormula`, `eval_exactCardFormula`, `card_eq_of_eval_exactCardFormula_ne_zero`, `sentenceEval_exsOfFin_exactCardFormula`, `bijective_of_elemEquivUpTo`, `isEmpty_iff_of_sentenceElemEquivUpTo`, `card_eq_of_sentenceElemEquivUpTo`, `card_eq_of_sentenceElemEquiv`).

**Main definitions**

- `FirstOrder.Language.SemiringInterpretation`: `K`-valued interpretation on instantiated relational literals `Literal L A`.
- `FirstOrder.Language.SemiringInterpretation.IsModelDefining`: condition that `π l = 0` iff `π l.negate ≠ 0` for every literal `l`.
- `FirstOrder.Language.SemiringInterpretation.toStructure`, `FirstOrder.Language.SemiringInterpretation.ofStructure`: bridge between classical `L`-structures and `{0, 1}`-valued semiring interpretations.
- `FirstOrder.Language.SemiringInterpretation.Iso`: carrier bijection preserving literal weights.
- `FirstOrder.Language.SemiringInterpretation.compRingHom`: pushforward of a semiring interpretation along a ring homomorphism `K →+* K'`.
- `FirstOrder.Language.SemiringInterpretation.eval`, `FirstOrder.Language.NNFSentence.eval`: compositional `K`-valued evaluation of NNF formulas and sentences over finite carriers.
- `FirstOrder.Language.SemiringInterpretation.ElemEquiv`, `FirstOrder.Language.SemiringInterpretation.ElemEquivUpTo`, `FirstOrder.Language.SemiringInterpretation.SentenceElemEquiv`, `FirstOrder.Language.SemiringInterpretation.SentenceElemEquivUpTo`: full and quantifier-rank-bounded elementary `K`-equivalence.
- `FirstOrder.Language.IsSeparatingPairs`, `FirstOrder.Language.IsDiagonalSeparating`: pair-separating and diagonally separating families of ring homomorphisms.
- `FirstOrder.Language.distinctClause`, `FirstOrder.Language.coverClause`, `FirstOrder.Language.exactCardFormula`: rank-`1` NNF formula detecting bijections `Fin n → B`.

**Main results**

- `FirstOrder.Language.SemiringInterpretation.Iso.eval_eq`, `FirstOrder.Language.SemiringInterpretation.Iso.sentenceEval_eq`, `FirstOrder.Language.SemiringInterpretation.Iso.elemEquiv`, `FirstOrder.Language.SemiringInterpretation.Iso.elemEquivUpTo`: Isomorphism Lemma.
- `FirstOrder.Language.SemiringInterpretation.eval_compRingHom`, `FirstOrder.Language.SemiringInterpretation.sentenceEval_compRingHom`, `FirstOrder.Language.SemiringInterpretation.elemEquiv_compRingHom`, `FirstOrder.Language.SemiringInterpretation.elemEquivUpTo_compRingHom`: Fundamental Property (commutation of semiring evaluation with ring homomorphisms).
- `FirstOrder.Language.SemiringInterpretation.eval_eq_of_isSeparatingPairs`, `FirstOrder.Language.SemiringInterpretation.eval_eq_of_isDiagonalSeparating`: Separating Homomorphism Reduction.
- `FirstOrder.Language.SemiringInterpretation.eval_exactCardFormula`, `FirstOrder.Language.SemiringInterpretation.card_eq_of_eval_exactCardFormula_ne_zero`, `FirstOrder.Language.SemiringInterpretation.sentenceEval_exsOfFin_exactCardFormula`, `FirstOrder.Language.SemiringInterpretation.bijective_of_elemEquivUpTo`, `FirstOrder.Language.SemiringInterpretation.isEmpty_iff_of_sentenceElemEquivUpTo`, `FirstOrder.Language.SemiringInterpretation.card_eq_of_sentenceElemEquivUpTo`, `FirstOrder.Language.SemiringInterpretation.card_eq_of_sentenceElemEquiv`: Domain-Size Lemma.

**Literature-linked results**

- *theorem, exact match* — K-interpretations, model-definingness, induced classical structures, isomorphisms, semiring pushforward, compositional NNF evaluation over finite domains, and full / quantifier-rank-bounded elementary K-equivalence. (12 declarations; Grädel & Tannen 2020; Grädel & Mrkonjić 2021)
- *theorem, exact match* — Isomorphism Lemma and Fundamental Property of semiring semantics (commutation of formula/sentence evaluation and elementary K-equivalence with semiring homomorphisms). (8 declarations; Grädel & Tannen 2020; Grädel & Mrkonjić 2021)
- *theorem, exact match* — Pair-separating and diagonally separating families of semiring homomorphisms, and the exact-cardinality NNF formula. (5 declarations; Grädel & Mrkonjić 2021)
- *theorem, exact match* — Separating-homomorphism reduction technique and the Domain-Size Lemma for elementary K-equivalence in semiring semantics. (12 declarations; Grädel & Mrkonjić 2021)

**Sources**: [Ebbinghaus, Flum & Thomas 1994](https://doi.org/10.1007/978-1-4757-2355-7), *Mathematical Logic*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Grädel & Tannen 2020](https://doi.org/10.2140/moscow.2020.9.203), *Provenance analysis for logic and games*; [Grädel & Mrkonjić 2021](https://doi.org/10.18154/rwth-2021-02138), *Elementary Equivalence Versus Isomorphism in Semiring Semantics*


### Negation Normal Form Syntax and Instantiated Literals for Semiring Semantics

`PaperLib.ModelTheory.Semantics.SemiringSyntax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Semantics/SemiringSyntax.lean) · 127 public theorems · 27 definitions · 655 lines

Syntactic foundations for semiring semantics (provenance semantics) of first-order logic over relational vocabularies:

1. **Relational Terms and Instantiated Literals**: `FirstOrder.Language.Term.evalRel` and `FirstOrder.Language.Literal` (`negate`, `map`, `equivMap`, `equivSumSigma`, `instFinite`, `instFintype`).
2. **Negation Normal Form Formulas (`NNFFormula`)**: `NNFFormula`, `NNFSentence`, `quantifierRank`, `relabel`, `conjList`, `disjList`, `powAnd`, `nsmulOr`, `closeShiftMap`, `closeShift`, `exsBound`, `exsAux`, `exs`, `exsOfFin`, `allsBound`, `allsAux`, `alls`, `allsOfFin`, `NNFFormula.neg`, `NNFFormula.toBoundedFormula`, `BoundedFormula.toNNF`, and `BoundedFormula.realize_toNNF`.

**Main declarations**

- `FirstOrder.Language.Term.evalRel`, `FirstOrder.Language.Literal`
- `FirstOrder.Language.NNFFormula`, `FirstOrder.Language.NNFSentence`, `NNFFormula.quantifierRank`, `NNFFormula.relabel`, `NNFFormula.conjList`, `NNFFormula.disjList`, `NNFFormula.powAnd`, `NNFFormula.nsmulOr`, `NNFFormula.closeShiftMap`, `NNFFormula.closeShift`, `NNFFormula.exsBound`, `NNFFormula.exsAux`, `NNFFormula.exs`, `NNFFormula.exsOfFin`, `NNFFormula.allsBound`, `NNFFormula.allsAux`, `NNFFormula.alls`, `NNFFormula.allsOfFin`, `NNFFormula.neg`, `NNFFormula.toBoundedFormula`, `BoundedFormula.toNNF`, `BoundedFormula.realize_toNNF`

**Literature-linked results**

- *theorem, exact match* — Instantiated literals Lit_A(L), negation normal form formulas NNFFormula, syntactic quantifier rank, De Morgan negation, and translations between NNF and Mathlib BoundedFormula. (9 declarations; Grädel & Tannen 2020; Grädel & Mrkonjić 2021; Ebbinghaus, Flum & Thomas 1994)
- *theorem, exact match* — Involutivity and quantifier-rank invariance of De Morgan negation and classical realization equivalence of negation normal form translation. (5 declarations; Ebbinghaus, Flum & Thomas 1994; Enderton 2001; Grädel & Tannen 2020)

**Sources**: [Ebbinghaus, Flum & Thomas 1994](https://doi.org/10.1007/978-1-4757-2355-7), *Mathematical Logic*; [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Grädel & Tannen 2020](https://doi.org/10.2140/moscow.2020.9.203), *Provenance analysis for logic and games*; [Grädel & Mrkonjić 2021](https://doi.org/10.18154/rwth-2021-02138), *Elementary Equivalence Versus Isomorphism in Semiring Semantics*


### Chang–Łoś–Suszko Preservation, Łoś–Vaught Test, and Feferman–Vaught Theorems

`PaperLib.ModelTheory.Semantics.TarskiUnionpreservation.KeislerSandwichVaught` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Semantics/TarskiUnionpreservation/KeislerSandwichVaught.lean) · 68 public theorems · 24 definitions · 1,427 lines

Formalized under standard Lean axioms in three sections:

1. **$\Pi_2$ / Chang–Łoś–Suszko Preservation and Keisler Sandwiches**: `IsPiTwoFormula`, `IsUniversalExistential`, direct-limit and substructure chain-union preservation, `keislerSandwich_pi2_iff_preservedDownward`, `changLosSuszko_pi2_iff_unionChainClosed`, universe-unrestricted transfer, and `noTopOrderSentence` / `hasTopOrderSentence` witnesses.
2. **Łoś–Vaught Categoricity Completeness Test**: `losVaughtTest_kappaCategorical_complete` instantiated on `dlo`, `Theory.ACF p`, `Theory.torsionFreeDivisibleGroup`, and infinite vector spaces over finite division rings and `GaloisField p n` (`infiniteVecSpaceTheory`).
3. **Feferman–Vaught Theorems and Horn Preservation**: Cartesian products, direct powers, finite products, tagged disjoint sums (`taggedDisjointSumLang`), universal atomic Horn preservation bridges, and `ℚ` / `ℝ` / `PUnit` witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`IsPiTwoFormula`, `isPiTwoFormula_def`, `isPiTwoFormula_iff`, `IsUniversalExistential`, `isUniversalExistential_bot`, `isUniversalExistential_top`, `isUniversalExistential_of_isQF`, `isUniversalExistential_of_isExistential`, `isUniversalExistential_all`, `isUniversalExistential_inf`, `isUniversalExistential_sup`, `isUniversalExistential_of_isPi_two`, `isPiTwoFormula_bot`, `isPiTwoFormula_top`, `IsPiTwoFormula.all`, `IsPiTwoFormula.of_isExistential`, `IsPiTwoFormula.exists_inf`, `IsPiTwoFormula.exists_sup`, `IsUniversalExistential.exists_isPi_two`, `exists_isPi_two_iff_exists_isUniversalExistential`, `exists_isPi_two_iff_finset`, `IsUnionChainClosed`, `isUnionChainClosed_def`, `isUnionChainClosed_iff`, `IsElementarySandwich`, `isElementarySandwich_def`, `isElementarySandwich_iff`, `isElementarySandwich_of_substructure`, `IsUniversalExistential.realize_directLimit`, `realize_directLimit`, `realize_chainUnion`, `IsPiTwoFormula.models_of_elementarySandwich`, `keislerSandwich_pi2_iff_preservedDownward`, `changLosSuszko_pi2_iff_unionChainClosed`, `isUnionChainClosed_iff_substructureChain`, `exists_isPiTwo_any_universe`, `isUnionChainClosed_any_universe`, `models_of_elementarySandwich_any_universe`, `isPiTwo_noTopOrderSentence`, `isUnionChainClosed_noTopOrderSentence` …

**Literature-linked results**

- *theorem, exact match* — Keisler's elementary-sandwich theorem and the Chang–Łoś–Suszko theorem characterizing theories preserved under unions of chains by Pi_2 axiomatizability. (6 declarations; Chang 1959; Łoś & Suszko 1957; Keisler 1960; Chang & Keisler 1966)
- *theorem, exact match* — Łoś–Vaught test deducing completeness from kappa-categoricity and absence of finite models, instantiated on DLO, ACF_p, torsion-free divisible abelian groups, and infinite vector spaces over finite division rings. (7 declarations; Łoś 1954; Vaught 1954; Marker 2002; Tent & Ziegler 2012)
- *theorem, exact match* — Feferman–Vaught preservation of elementary equivalence under arbitrary products, direct powers, finite products, and tagged disjoint sums, together with universal atomic Horn preservation. (6 declarations; Feferman & Vaught 1959; Hodges 1993; Chang & Keisler 1966)

**Sources**: [Chang & Keisler 1966](https://openalex.org/W2799061192), *Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Chang 1959](https://doi.org/10.1090/s0002-9939-1959-0103812-3), *On Unions of Chains of Models*; [Łoś & Suszko 1957](https://doi.org/10.4064/fm-44-1-52-60), *On the extending of models (IV)*; [Keisler 1960](https://doi.org/10.2307/2964333), *Theory of models with generalized atomic formulas*; [Łoś 1954](https://doi.org/10.4064/cm-3-1-58-62), *On the categoricity in power of elementary deductive systems and some related problems*; [Vaught 1954](https://doi.org/10.1016/s1385-7258(54)50058-2), *Applications of the Löwenheim–Skolem–Tarski Theorem to Problems of Completeness and Decidability*; [Feferman & Vaught 1959](https://doi.org/10.4064/fm-47-1-57-103), *The first order properties of products of algebraic systems*


