# Propositional

Area `PaperLib.Logic.Propositional` of DeepMind's PaperLib: 20 modules, 1,417 public theorems, 234 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 98 | Classical Propositional Logic and Atomic Boolean Normal Form |
| `Basic/GlivenkoGodelTranslation/GlivenkoPeirceDiaconescu` | 63 | Double-Negation Translations, Peirce's Law, Diaconescu's Theorem, and Jankov--De Morgan Frames |
| `BasicLogic/ChainCompleteness` | 78 | Prime Filters, BL-Chain Completeness, Wajsberg Decomposition, and Finite Poset Completeness |
| `BasicLogic/ChangEmbedding` | 50 | Chang's Ordered Abelian Group and Finite Unit-Interval Embeddings of MV-Chains |
| `BasicLogic/Defs` | 134 | Basic Logic Algebras, Fundamental Identities, Direct Products, and Homomorphisms |
| `BasicLogic/Filter` | 91 | Deductive Filters, Filter Congruences, and Quotient BL-Algebras |
| `BasicLogic/Formula` | 75 | Propositional Basic Logic Syntax, Valuation Semantics, and Deductive Calculus |
| `BasicLogic/GodelLogic` | 92 | Propositional Gödel Fuzzy Logic: Hilbert Calculus, Deduction, and Completeness |
| `BasicLogic/LindenbaumAlgebra` | 55 | Lindenbaum Algebras, Universal Quotient Property, Completeness, and Subvariety Separation |
| `BasicLogic/NominalSet` | 77 | Nominal Sets, Finite Support, Swap Characterization, and Equivariant Quotients |
| `BasicLogic/OrdinalSum` | 33 | Ordinal Sums of Commutative Residuated Lattices and BL-Algebras |
| `BasicLogic/PosetProduct` | 80 | Poset Products of BL-Algebras, Baaz Delta, and BL-Chain Separation |
| `BasicLogic/ResiduatedEquiv` | 48 | Equational Characterizations of BL-Algebras and BL-Rings |
| `BasicLogic/Specialization` | 70 | MV-Algebra, Gödel-Algebra, and Boolean Specializations of BL-Algebras |
| `BasicLogic/TAlgebra` | 27 | Continuous Triangular Norm Algebras and the Esteva–Godo Continuity Theorem |
| `Clone` | 82 | Graded Boolean Superposition Clones and Post's Functional Completeness Theorem |
| `DRAT` | 81 | Unit Propagation, RUP, RAT, DRAT, and Trusted-Addition DRAT-T Proof Systems |
| `Duality` | 68 | Klein Four-Group Boolean Duality Transformations and Negacyclic Roots of Complementation |
| `Lindenbaum` | 80 | Classical Propositional Theories and Lindenbaum–Tarski Boolean Algebras |
| `OrderingPrinciple` | 35 | The Propositional Ordering Principle and Tree-Like Resolution Lower Bounds |

### Classical Propositional Logic and Atomic Boolean Normal Form

`PaperLib.Logic.Propositional.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Propositional/Basic.lean) · 98 public theorems · 21 definitions · 724 lines

This module develops classical propositional logic over an arbitrary propositional-variable type `Φ`:

- Inductive formula syntax (`PropositionalLogic.PropFormula`) with derived connectives (`imp`, `iff`, `conjList`, `disjList`, `conjFinset`, `disjFinset`) and finite-signature complete state descriptions (`atomFormula`).
- Truth-assignment semantics (`eval`, `indicator`) and set-valued model semantics (`truthSet`, `Satisfies`, `valAt`), together with tautologies / validity (`IsTautology`), satisfiability (`IsSatisfiable`), semantic entailment (`Entails`), semantic equivalence (`SemEquiv`), and pointwise theory equivalence (`theory`, `TheoryEquiv`, `theoryEquivSetoid`).
- For finite variable types `[Fintype Φ]`, atomic completeness, pairwise-disjoint model partitions, compatible atoms (`compatibleAtoms`), and canonical atomic disjunctive normal form (`semEquiv_disjList_compatibleAtoms`, `semEquiv_disjFinset_compatibleAtoms`, `truthSet_eq_biUnion_compatibleAtoms`).

**Main declarations**

- `PropositionalLogic.PropFormula`: inductive syntax of classical propositional formulas over `Φ`, with derived connectives `imp`, `iff`, `conjList`, `disjList`, `conjFinset`, `disjFinset`, and `atomFormula`.
- `PropositionalLogic.eval`, `PropositionalLogic.indicator`, `PropositionalLogic.truthSet`, `PropositionalLogic.Satisfies`, `PropositionalLogic.valAt`: Boolean truth-assignment evaluation, set-valued truth sets, satisfaction, and local Boolean valuations.
- `PropositionalLogic.IsTautology`, `PropositionalLogic.IsSatisfiable`, `PropositionalLogic.Entails`, `PropositionalLogic.SemEquiv`, `PropositionalLogic.theory`, `PropositionalLogic.TheoryEquiv`, `PropositionalLogic.theoryEquivSetoid`: tautologies (classical validity), satisfiability, entailment, semantic equivalence, and pointwise theory equivalence.
- `PropositionalLogic.compatibleAtoms`, `PropositionalLogic.entails_atomFormula_iff_eval`, `PropositionalLogic.semEquiv_disjList_compatibleAtoms`, `PropositionalLogic.semEquiv_disjFinset_compatibleAtoms`, `PropositionalLogic.truthSet_eq_biUnion_compatibleAtoms`: atom completeness and atomic disjunctive normal form over finite signatures.

**Literature-linked results**

- *theorem, exact match* — Inductive propositional formulas, truth assignments, set-valued truth sets, entailment, and semantic equivalence. (16 declarations; Enderton 2001)
- *theorem, exact match* — Complete state descriptions (atoms), model-partition orthogonality, and canonical atomic disjunctive normal form. (10 declarations; Enderton 2001; Stone 1936)

**Sources**: [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*; Hodges 1997, *A Shorter Model Theory*; [Rasiowa & Sikorski 1963](https://openalex.org/W1480405493), *The mathematics of metamathematics*; [Stone 1936](https://doi.org/10.1090/s0002-9947-1936-1501865-8), *The theory of representations for Boolean algebras*


### Double-Negation Translations, Peirce's Law, Diaconescu's Theorem, and Jankov--De Morgan Frames

`PaperLib.Logic.Propositional.Basic.GlivenkoGodelTranslation.GlivenkoPeirceDiaconescu` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Propositional/Basic/GlivenkoGodelTranslation/GlivenkoPeirceDiaconescu.lean) · 63 public theorems · 14 definitions · 963 lines

This module develops a unified algebraic, proof-theoretic, and Kripke-semantic account of the boundary between intuitionistic propositional calculus (`IPC`), classical propositional calculus (`CPC`), and intermediate logics over the canonical intuitionistic formula carrier `IntFormula`.

**Main Results**

- **Negative Translations (`godelGentzenTranslation`, `kolmogorovTranslation`, `kurodaTranslation`)**:
- Definitional simp/grind API for the Gödel--Gentzen, Kolmogorov, and Kuroda translations on `IntFormula`.
- Mutual intuitionistic equivalence of all three translations (`godelGentzen_biimp_kolmogorov`, `godelGentzen_biimp_kuroda`, `kolmogorov_biimp_kuroda`) and double-negation stability.
- Fidelity of the Gödel--Gentzen and Kolmogorov embeddings of `CPC` into `IPC`, both with translated contexts and with untranslated contexts.
- **Glivenko's Theorem**:
- `glivenko_classical_iff_ipc_negNeg`: `ClassicIntProvable Γ φ ↔ IntProvable Γ φ.neg.neg`, together with the double-negated context form, negated-formula conservation, and equiconsistency (`glivenko_equiconsistency`).
- **Completeness and Disjunction Property**:
- `heytingAlgebra_soundness_completeness`: Lindenbaum--Tarski soundness and completeness of `IPC` with respect to `HeytingAlgebra`.
- `booleanAlgebra_soundness_completeness`: soundness and completeness of `CPC` with respect to `BooleanAlgebra`.
- `finiteKripke_completeness`: finite Kripke-frame completeness of `IPC`.
- `ipc_disjunction_property`: the disjunction property for `IPC` over the empty theory.
- **Equivalence of Classical Schemata over `IPC` and Heyting Algebras**:
- `classicalSchema_tfae`: `List.TFAE` equivalence over any theory `Γ` among all instances of the law of excluded middle (`lemSchema`), double-negation elimination (`dneSchema`), Peirce's law (`peirceSchema`), classical contraposition (`contrapositionSchema`), implication-as-disjunction (`impDisjSchema`), Clavius's law (`claviusSchema`), and classical collapse (`∀ φ, ClassicIntProvable Γ φ ↔ IntProvable Γ φ`).
- `heytingAlgebra_boolean_tfae`: the corresponding `List.TFAE` characterization of when a `HeytingAlgebra` is Boolean.
- Explicit finite countermodels (`Fin 3`) refuting Peirce's law, classical contraposition, Clavius's law, and implication-as-disjunction over the empty theory in `IPC`.
- **Diaconescu's Theorem (Constructive Proof)**:
- `diaconescu_choice_implies_em` and `diaconescu_surjection_section_implies_em`: constructive proofs (avoiding `Classical.em` and `Classical.choice`) via the Goodman--Myhill / Diaconescu two-subset construction `U = {b | b = false ∨ P}`, `V = {b | b = true ∨ P}` showing that choice on two-element families of inhabited subsets of `Bool` (or splitting of surjections onto quotients) implies the law of excluded middle `∀ P : Prop, P ∨ ¬ P`.
- **Jankov--De Morgan Law, Stone Heyting Algebras, and Linear Kripke Frames**:
- `heytingAlgebra_deMorgan_tfae`: algebraic equivalence on any `HeytingAlgebra` between the Stone / weak excluded middle identity `aᶜ ⊔ aᶜᶜ = ⊤` and the second De Morgan law `(a ⊓ b)ᶜ = aᶜ ⊔ bᶜ`.
- `ipc_weakEM_iff_deMorgan`: syntactic equivalence over `IPC` between all instances of Jankov's law `¬φ ∨ ¬¬φ` and all instances of De Morgan's law `¬(φ ∧ ψ) → (¬φ ∨ ¬ψ)`.
- Frame correspondence for Jankov's law (`Order.IsUpwardDirectedAbove`) and Dummett's law (`Order.IsUpwardLinear`), showing that upward-linear frames validate both, together with concrete `[Nontrivial]` separation witnesses (`Bool`, `Bool × Bool`, `Order.ForkPoset`, `Fin 3`).
- All results are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Gödel–Gentzen, Kolmogorov, and Kuroda negative translations, their mutual intuitionistic equivalence, and faithful embedding of classical into intuitionistic propositional calculus. (8 declarations; Ferreira & Oliva 2011)
- *theorem, exact match* — Glivenko's double-negation theorem, equiconsistency of CPC and IPC, the disjunction property of IPC, equivalence of classical schemata (LEM, DNE, Peirce's law, contraposition, Clavius), and non-derivability of Peirce's law in IPC. (8 declarations; Troelstra & van Dalen 1988)
- *theorem, exact match* — Diaconescu's theorem deriving the Law of Excluded Middle constructively from the Axiom of Choice / splitting of surjections. (4 declarations; Diaconescu 1975)
- *theorem, exact match* — Jankov's logic KC of weak excluded middle, its equivalence with De Morgan's law on Heyting algebras and IPC, and Kripke frame correspondence with upward-directedness. (5 declarations; Jankov 1968)
- *theorem, exact match* — Kripke frame characterization of Dummett's prelinearity axiom (LC) by upward-linear posets. (3 declarations; Dummett 1959)
- *theorem, exact match* — Algebraic soundness and completeness of IPC for Heyting algebras and CPC for Boolean algebras. (2 declarations; Rasiowa & Sikorski 1963)
- *theorem, exact match* — Finite Kripke-frame completeness (finite model property) of intuitionistic propositional calculus. (1 declaration; Chagrov & Zakharyaschev 1997)

**Sources**: [Ferreira & Oliva 2011](https://doi.org/10.4204/eptcs.47.4), *On Various Negative Translations*; [Troelstra & van Dalen 1988](https://doi.org/10.1016/s0049-237x(09)x7019-9), *Constructivism in Mathematics - An Introduction*; [Diaconescu 1975](https://doi.org/10.1090/s0002-9939-1975-0373893-x), *Axiom of Choice and Complementation*; [Jankov 1968](https://doi.org/10.1070/im1968v002n05abeh000690), *THE CALCULUS OF THE WEAK "LAW OF EXCLUDED MIDDLE"*; [Dummett 1959](https://doi.org/10.2307/2964753), *A propositional calculus with denumerable matrix*; [Rasiowa & Sikorski 1963](https://openalex.org/W1480405493), *The mathematics of metamathematics*; [Chagrov & Zakharyaschev 1997](https://doi.org/10.1093/oso/9780198537793.001.0001), *Modal Logic*; [van Dalen 1980](https://doi.org/10.1007/978-1-4471-4558-5), *Logic and Structure*


### Prime Filters, BL-Chain Completeness, Wajsberg Decomposition, and Finite Poset Completeness

`PaperLib.Logic.Propositional.BasicLogic.ChainCompleteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Propositional/BasicLogic/ChainCompleteness.lean) · 78 public theorems · 10 definitions · 1,439 lines

This module completes the algebraic and poset-product completeness theory of Hájek's Basic Logic (`BLAlgebra`, `BLFormula`, and `BLProvable`). We introduce prime filters `BLAlgebra.IsPrimeFilter` and filter adjunction `BLAlgebra.filterAdjoin`, characterize totally ordered filter quotients via implicative prelinearity (`BLAlgebra.IsFilter.filterQuotient_total_iff`), prove the prime filter extension theorem (`BLAlgebra.exists_primeFilter_notMem`) via Zorn's lemma, and deduce BL-chain completeness (`BLProvable.iff_forall_blChain_evalBL_eq_one` and its universe-lifted variant).

**Main declarations**

- `BLAlgebra.IsPrimeFilter`, `BLAlgebra.isPrimeFilter_def`, `BLAlgebra.isPrimeFilter_iff`, `BLAlgebra.IsPrimeFilter.isProperFilter`, `BLAlgebra.IsPrimeFilter.sup_mem_iff`: prime filter predicate and characterization.
- `BLAlgebra.IsFilter.filterQuotient_total_iff`, `BLAlgebra.sup_pow_eq_one`, `BLAlgebra.filterAdjoin`, `BLAlgebra.exists_primeFilter_notMem`: totality criterion on filter quotients, power-join preservation, and the prime filter theorem.
- `BLProvable.iff_forall_blChain_evalBL_eq_one`, `BLProvable.iff_forall_blChain_evalBL_eq_one_ulift`: soundness and completeness of `BLProvable` with respect to nontrivial BL-chains.
- `BLAlgebra.resid_eq_or_resid_resid_eq`, `BLAlgebra.resid_eq_of_le_of_resid_eq`: BL-chain residuation dichotomy and equational convexity.
- `BLAlgebra.wajsbergRel`, `BLAlgebra.wajsbergSetoid`, `BLAlgebra.WajsbergComponent`, `BLAlgebra.WajsbergComponent.instLinearOrder`, `BLAlgebra.WajsbergComponent.mk_mul`: Wajsberg equivalence classes, linear order on components, and ordinal-sum multiplication/residuation laws.
- `BLAlgebra.WajsbergInterval`, `BLAlgebra.WajsbergInterval.instBLAlgebra`, `BLAlgebra.WajsbergInterval.isMVAlgebra`: bounded sub-MV-chain intervals inside a BL-chain.
- `BLFormula.subformulas`, `BLProvable.exists_finset_subset`, `BLProvable.exists_finite_posetProduct_lukasiewicz_countermodel`, `BLProvable.iff_forall_finite_posetProduct_lukasiewicz`, `BLProvable.iff_forall_posetProduct_lukasiewicz`, `BLProvable.iff_forall_empty_finite_posetProduct_lukasiewicz`, `BLProvable.iff_forall_empty_posetProduct_lukasiewicz`: syntactic compactness and finite linear poset-product completeness over `TAlgebra TNorm.lukasiewicz`.

**Literature-linked results**

- *theorem, exact match* — Prime filter extension theorem for BL-algebras, linear-order characterization of prime filter quotients, and BL-chain completeness of Hájek's Basic Logic. (6 declarations; Hájek 1998)
- *theorem, exact match* — Aglianò–Montagna ordinal-sum decomposition of an arbitrary BL-chain into linearly ordered Wajsberg (sub-MV-chain) components. (7 declarations; Aglianò & Montagna 2003)
- *theorem, close match* — Completeness of Hájek's Basic Logic with respect to finite linear poset products of the standard Łukasiewicz t-algebra on [0, 1]. (4 declarations; Busaniche & Gomez 2019)

**Sources**: Hájek 1998, *Metamathematics of Fuzzy Logic*; [Aglianò & Montagna 2003](https://doi.org/10.1016/s0022-4049(02)00329-8), *Varieties of BL-algebras I: general properties*; [Busaniche & Gomez 2019](https://doi.org/10.1016/j.fss.2019.08.014), *Poset product and BL-algebras*; [Cignoli & Torrens 2003](https://doi.org/10.1007/s001530200144), *Hájek basic fuzzy logic and Łukasiewicz infinite-valued logic*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*


### Chang's Ordered Abelian Group and Finite Unit-Interval Embeddings of MV-Chains

`PaperLib.Logic.Propositional.BasicLogic.ChangEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Propositional/BasicLogic/ChangEmbedding.lean) · 50 public theorems · 4 definitions · 1,222 lines

This module develops Chang's ordered abelian group construction `ChangGroup M` for any totally ordered, nontrivial involutive BL-algebra (MV-chain) `M`, proves that `ChangGroup M` is a linearly ordered abelian group with distinguished strong order unit `ChangGroup.unit = (1, 0)` and order-isomorphic positive unit segment `M ≃o Set.Icc (0 : ChangGroup M) ChangGroup.unit`, realizes every finite subset of `ChangGroup M` strictly monotonically inside `ℝ` via Hahn's embedding theorem (`ChangGroup.exists_addMonoidHom_strictMonoOn_finset`), and deduces Chang's finite partial-embedding theorem into the Łukasiewicz $t$-algebra `TAlgebra TNorm.lukasiewicz` on $[0, 1]$ (`BLAlgebra.exists_unitInterval_embedding_of_finset`).

**Main declarations**

- `BLAlgebra.le_blAdd_left`, `BLAlgebra.le_blAdd_right`, `BLAlgebra.mul_lt_one_of_lt_left`, `BLAlgebra.IsMVAlgebra.blAdd_eq_one_iff`, `BLAlgebra.IsMVAlgebra.neg_mul_add_eq`, `BLAlgebra.IsMVAlgebra.blAdd_mul_eq_mul_blAdd`, `BLAlgebra.IsMVAlgebra.mul_blAdd_eq_blAdd_mul`: fundamental arithmetic and divisibility identities for Łukasiewicz addition in involutive BL-algebras.
- `ChangGroup`: carrier $\mathbb{Z} \times \{x \in M \mid x < 1\}$ of Chang's ordered abelian group, equipped with `ChangGroup.instAddCommGroup`, `ChangGroup.instLinearOrder`, and `ChangGroup.instIsOrderedAddMonoid`.
- `ChangGroup.unit`, `ChangGroup.isStrongOrderUnit_unit`: distinguished strong order unit `(1, 0)` in `ChangGroup M`.
- `ChangGroup.embed`, `ChangGroup.orderIsoIcc`: canonical embedding `M →o ChangGroup M`, preservation of BL-algebra operations in terms of truncated group arithmetic, and order isomorphism `M ≃o Set.Icc (0 : ChangGroup M) ChangGroup.unit`.
- `ChangGroup.exists_addMonoidHom_strictMonoOn_finset`: realization of any finite subset of `ChangGroup M` into `ℝ` via an additive homomorphism sending `ChangGroup.unit` to `1`.
- `BLAlgebra.exists_unitInterval_embedding_of_finset`: every finite subset of an MV-chain `M` admits a partial order- and operation-preserving embedding into `TAlgebra TNorm.lukasiewicz`.
- `ChangGroup.exists_nontrivial_strongOrderUnit`: concrete non-vacuity witness via `ChangGroup (TAlgebra TNorm.lukasiewicz)`.

**Literature-linked results**

- *theorem, exact match* — Chang's ordered abelian group construction Z × (M \ {1}) with strong order unit (1, 0) and order isomorphism M ≃o [0, u] for any nontrivial MV-chain M. (8 declarations; Chang 1958)
- *theorem, exact match* — Chang's finite partial-embedding theorem realizing any finite subset of an MV-chain inside the standard Łukasiewicz t-algebra on [0, 1]. (1 declaration; Chang 1959)
- *theorem, close match* — Hahn embedding realization of any finite subset of a linearly ordered abelian group into ℝ via an order-preserving additive homomorphism. (1 declaration; Clifford 1954)

**Sources**: [Chang 1958](https://doi.org/10.1090/s0002-9947-1958-0094302-9), *Algebraic Analysis of Many Valued Logics*; [Chang 1959](https://doi.org/10.1090/s0002-9947-1959-0122718-1), *A new proof of the completeness of the Łukasiewicz axioms*; [Clifford 1954](https://doi.org/10.1090/s0002-9939-1954-0067882-9), *Note on Hahn's Theorem on Ordered Abelian Groups*; [Fuchs 1963](https://openalex.org/W7014254324), *Partially ordered algebraic systems*; Hájek 1998, *Metamathematics of Fuzzy Logic*


### Basic Logic Algebras, Fundamental Identities, Direct Products, and Homomorphisms

`PaperLib.Logic.Propositional.BasicLogic.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Propositional/BasicLogic/Defs.lean) · 134 public theorems · 22 definitions · 1,029 lines

This module develops the foundational algebraic structures of Hájek's Basic Logic (`BLAlgebra`): bounded commutative residuated lattices satisfying divisibility `a ⊓ b = a * (a ↠ b)` and prelinearity `(a ↠ b) ⊔ (b ↠ a) = 1`. We establish the fundamental arithmetic, residuation, distributivity, and residual negation laws, bridge `BLAlgebra` to `DistribLattice` and `CommResiduatedLattice`, provide canonical instances on `PUnit`, `Bool`, binary products `L × M`, indexed products `∀ i, L i`, universe lifts `ULift L`, prelinear `HeytingAlgebra`s, and `BooleanAlgebra`s, and define bundled homomorphisms (`BLHom`) and isomorphisms (`BLEquiv`).

**Main declarations**

- `PaperLib.BLAlgebra`: typeclass of Basic Logic algebras `(L, ⊓, ⊔, *, ↠, 0, 1)` extending `Lattice`, `BoundedOrder`, `CommMonoid`, and `Zero`.
- `PaperLib.BLAlgebra.neg`, `PaperLib.BLAlgebra.galoisConnection_mul_resid`, `PaperLib.BLAlgebra.inf_sup_left'`, `PaperLib.BLAlgebra.toDistribLattice`, `PaperLib.BLAlgebra.toCommResiduatedLattice`: residual negation, Galois adjunction, lattice distributivity, and residuated-lattice bridge.
- `PaperLib.BLAlgebra.instBLAlgebraPUnit`, `PaperLib.BLAlgebra.instBLAlgebraBool`, `PaperLib.Prod.instBLAlgebra`, `PaperLib.Pi.instBLAlgebra`, `PaperLib.ULift.instBLAlgebra`, `PaperLib.HeytingAlgebra.toBLAlgebra`, `PaperLib.BooleanAlgebra.toBLAlgebra`: canonical constructors and product/lift instances.
- `PaperLib.BLHom`, `PaperLib.BLHom.id`, `PaperLib.BLHom.comp`, `PaperLib.BLHom.fst`, `PaperLib.BLHom.snd`, `PaperLib.BLHom.prod`, `PaperLib.BLHom.proj`, `PaperLib.BLHom.pi`: bundled BL-algebra homomorphisms and binary and indexed product universal morphisms.
- `PaperLib.BLEquiv`, `PaperLib.BLEquiv.refl`, `PaperLib.BLEquiv.symm`, `PaperLib.BLEquiv.trans`, `PaperLib.BLEquiv.toOrderIso`, `PaperLib.ULift.blEquiv`: bundled BL-algebra isomorphisms and order-isomorphism bridge.

**Sources**: Hájek 1998, *Metamathematics of Fuzzy Logic*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*


### Deductive Filters, Filter Congruences, and Quotient BL-Algebras

`PaperLib.Logic.Propositional.BasicLogic.Filter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Propositional/BasicLogic/Filter.lean) · 91 public theorems · 12 definitions · 800 lines

This module develops the theory of filters, deductive (implicative) filters, proper filters, deductive homomorphism kernels, filter congruences, and quotient algebras for Hájek's Basic Logic (`BLAlgebra`). We prove the equivalence between order-multiplicative filters and modus-ponens deductive filters, establish lattice and residuation closure rules, construct the canonical `BLAlgebra` structure on the quotient `BLAlgebra.FilterQuotient F hF`, characterize nontriviality of quotients via proper filters and injectivity of `BLHom`s via singleton deductive kernels, prove the universal quotient property (`BLAlgebra.FilterQuotient.homEquiv` and `BLAlgebra.FilterQuotient.injective_lift_iff`), and instantiate the proper upper half-interval filter `[1/2, 1]` on the Gödel `t`-algebra `TAlgebra TNorm.godel` to witness non-vacuity and non-tautology across `[Nontrivial]` carriers.

**Main declarations**

- `PaperLib.BLAlgebra.IsFilter`, `PaperLib.BLAlgebra.IsDeductiveFilter`, `PaperLib.BLAlgebra.IsProperFilter`: predicates for filters, modus-ponens deductive filters, and proper filters (`0 ∉ F`) of a `BLAlgebra`.
- `PaperLib.BLAlgebra.isFilter_iff_isDeductiveFilter`: equivalence of filters and deductive filters.
- `PaperLib.BLAlgebra.filterCongruence`, `PaperLib.BLAlgebra.filterSetoid`: bilateral residuation congruence `a ↠ b ∈ F ∧ b ↠ a ∈ F` and its `Setoid` for any filter `F`.
- `PaperLib.BLAlgebra.FilterQuotient`, `PaperLib.BLAlgebra.FilterQuotient.instBLAlgebra`, `PaperLib.BLAlgebra.FilterQuotient.mkHom`: quotient `BLAlgebra` modulo `filterSetoid F hF` and its canonical quotient projection homomorphism.
- `PaperLib.BLHom.kerFilter`, `PaperLib.BLHom.preimage_isFilter`, `PaperLib.BLHom.injective_iff_kerFilter_eq_singleton_one`: deductive kernel `{a | f a = 1}`, filter preimages, and kernel criterion for injectivity.
- `PaperLib.BLAlgebra.FilterQuotient.lift`, `PaperLib.BLAlgebra.FilterQuotient.homEquiv`, `PaperLib.BLAlgebra.FilterQuotient.injective_lift_iff`: universal quotient property of `FilterQuotient` and kernel characterization of injective descended homomorphisms.
- `PaperLib.BLAlgebra.godelUpperHalfFilter`, `PaperLib.BLAlgebra.isProperFilter_godelUpperHalfFilter`: proper upper half-interval filter `[1/2, 1]` in `TAlgebra TNorm.godel` and `[Nontrivial]` witnesses.

**Literature-linked results**

- *theorem, exact match* — Deductive filters of BL-algebras, equivalence with order-multiplicative filters, bilateral residuation congruences, quotient BL-algebras, and homomorphism kernels. (11 declarations; Hájek 1998)

**Sources**: Hájek 1998, *Metamathematics of Fuzzy Logic*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*


### Propositional Basic Logic Syntax, Valuation Semantics, and Deductive Calculus

`PaperLib.Logic.Propositional.BasicLogic.Formula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Propositional/BasicLogic/Formula.lean) · 75 public theorems · 12 definitions · 743 lines

This module formalizes the propositional syntax, valuation semantics, and Hilbert-style deductive calculus of Hájek's Basic Logic (`BLFormula` and `BLProvable`). Formulas over an atomic variable type `P` are generated inductively from atoms, falsity `bot`, strong conjunction `conj`, and implication `impl`, with truth `top`, negation `neg`, bi-implication `iff`, lattice meet `meet`, and lattice join `join` defined as syntactic abbreviations. We develop functorial variable renaming (`BLFormula.map`, `BLFormula.mapEquiv`), simultaneous syntactic substitution (`BLFormula.bind`), numerical truth-value semantics on `[0, 1]` for arbitrary triangular norms (`BLFormula.eval`) with existence and uniqueness, general algebraic semantics in arbitrary `BLAlgebra`s (`BLFormula.evalBL`) with homomorphism compatibility (`BLHom.map_evalBL`, `BLEquiv.map_evalBL`), and deductive closure, algebraic soundness, and syntactic consistency of `BLProvable`.

**Main declarations**

- `PaperLib.BLFormula`: inductive syntax of propositional Basic Logic formulas over `P`, with derived connectives `PaperLib.BLFormula.top`, `PaperLib.BLFormula.neg`, `PaperLib.BLFormula.iff`, `PaperLib.BLFormula.meet`, and `PaperLib.BLFormula.join`.
- `PaperLib.BLFormula.map`, `PaperLib.BLFormula.mapEquiv`, `PaperLib.BLFormula.bind`: functorial variable renaming, induced formula equivalences, and simultaneous syntactic substitution.
- `PaperLib.BLFormula.eval`, `PaperLib.BLFormula.eq_eval_of_rules`, `PaperLib.BLFormula.existsUnique_eval`: `[0, 1]`-valued evaluation for a triangular norm `T` and its residuum `T.resid`, together with structural uniqueness.
- `PaperLib.BLFormula.evalBL`, `PaperLib.BLHom.map_evalBL`, `PaperLib.BLEquiv.map_evalBL`: evaluation in any `BLAlgebra` and compatibility with bundled BL-algebra homomorphisms and isomorphisms.
- `PaperLib.BLProvable`: Hilbert-style deductive provability `Γ ⊢ φ` from a theory `Γ`, together with cut (`PaperLib.BLProvable.of_forall_blProvable`), substitution/renaming invariance (`PaperLib.BLProvable.bind`, `PaperLib.BLProvable.map`), algebraic soundness (`PaperLib.BLProvable.evalBL_eq_one`, `PaperLib.BLProvable.evalBL_le`, `PaperLib.BLProvable.evalBL_eq_of_iff`), and consistency (`PaperLib.BLProvable.not_blProvable_empty_bot`).

**Sources**: Hájek 1998, *Metamathematics of Fuzzy Logic*; [Klement, Mesiar & Pap 2000](https://doi.org/10.1007/978-94-015-9540-7), *Triangular Norms*


### Propositional Gödel Fuzzy Logic: Hilbert Calculus, Deduction, and Completeness

`PaperLib.Logic.Propositional.BasicLogic.GodelLogic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Propositional/BasicLogic/GodelLogic.lean) · 92 public theorems · 8 definitions · 1,324 lines

This module formalizes propositional Gödel fuzzy logic `G` (Dummett's intermediate logic `LC`, equivalently Hájek's Basic Logic `BL` extended with contraction `(A6) : φ → (φ & φ)`) over `BLFormula P`. We establish equivalence between the contraction-extended `BLProvable` calculus and Hájek's Hilbert presentation `(A1)–(A8)` with modus ponens, prove the Deduction Theorem, construct the Gödel Lindenbaum algebra, prove order soundness and `[0, 1]` soundness, and establish countable strong completeness over the standard Gödel algebra `unitInterval` via prime-filter quotient chains and countable dense linear-order embeddings.

**Main declarations**

- `PaperLib.GodelLogic.contractionAxioms`, `PaperLib.GodelLogic.Provable`, `PaperLib.GodelLogic.HilbertProvable`, `PaperLib.GodelLogic.provable_iff_hilbertProvable`: propositional Gödel provability and equivalence with Hájek's `(A1)–(A8)` Hilbert calculus.
- `PaperLib.GodelLogic.Provable.deduction_iff`, `PaperLib.GodelLogic.conjList`, `PaperLib.GodelLogic.disjList`: Deduction Theorem and iterated finite conjunction/disjunction API.
- `PaperLib.GodelLogic.eval`, `PaperLib.GodelLogic.Provable.eval_eq_one`, `PaperLib.GodelLogic.ordersoundness_le`: standard `[0, 1]` Gödel semantics and order soundness (`sInf (eval v '' Γ) ≤ eval v φ`).
- `PaperLib.GodelLogic.exists_eval_eq_one_and_lt_one_of_countable`, `PaperLib.GodelLogic.exists_eval_eq_one_and_lt_one`, `PaperLib.GodelLogic.provable_empty_iff_forall_eval_eq_one`: countable strong completeness and weak completeness of propositional Gödel logic over `[0, 1]`.

**Literature-linked results**

- *theorem, exact match* — Propositional Gödel–Dummett logic (LC / G) as Basic Logic plus contraction, with weak completeness over the standard linearly ordered [0, 1] semantics. (3 declarations; Dummett 1959)
- *theorem, exact match* — Hájek's Hilbert axiomatization of propositional Gödel fuzzy logic, Deduction Theorem, order soundness, and countable strong completeness over [0, 1]. (7 declarations; Hájek 1998)

**Sources**: [Dummett 1959](https://doi.org/10.2307/2964753), *A propositional calculus with denumerable matrix*; Hájek 1998, *Metamathematics of Fuzzy Logic*


### Lindenbaum Algebras, Universal Quotient Property, Completeness, and Subvariety Separation

`PaperLib.Logic.Propositional.BasicLogic.LindenbaumAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Propositional/BasicLogic/LindenbaumAlgebra.lean) · 55 public theorems · 8 definitions · 650 lines

This module completes the algebraic metatheory of propositional Basic Logic (`BLFormula` and `BLProvable`) by connecting continuous triangular norm semantics on `[0, 1]`, syntactic refutations, Lindenbaum–Tarski quotient algebras, functoriality, subvariety separation, and algebraic completeness. We prove that algebraic formula evaluation `BLFormula.evalBL` in `TAlgebra T` for any continuous triangular norm `T` agrees with numerical evaluation `BLFormula.eval T` (yielding `[0, 1]` soundness), refute contraction `p → (p & p)` and double-negation elimination `¬ ¬ p → p` over `∅`, construct the Lindenbaum `BLAlgebra` `LindenbaumAlgebra Γ` modulo provable bi-implication with its universal homomorphism bijection `LindenbaumAlgebra.homEquiv`, establish functoriality under theory inclusions (`LindenbaumAlgebra.ofSubset`) and variable renamings (`LindenbaumAlgebra.mapEmpty`, `LindenbaumAlgebra.mapEmptyEquiv`), separate the free Lindenbaum BL-algebra `LindenbaumAlgebra ∅` from both the Gödel and MV subvarieties whenever `P` is nonempty, and prove algebraic soundness and completeness (`BLProvable.iff_forall_evalBL_eq_one` and `BLProvable.iff_forall_evalBL_eq_one_ulift`).

**Main declarations**

- `PaperLib.BLFormula.evalBL_tAlgebra`, `PaperLib.BLFormula.val_evalBL_tAlgebra`, `PaperLib.BLFormula.eval_meet`, `PaperLib.BLFormula.eval_join`, `PaperLib.BLProvable.eval_eq_one`: agreement of `BLFormula.evalBL` on `TAlgebra T` with `BLFormula.eval T` for continuous triangular norms and `[0, 1]` soundness of `BLProvable`.
- `PaperLib.BLProvable.not_blProvable_empty_impl_conj_self`, `PaperLib.BLProvable.not_blProvable_empty_neg_neg_impl`: syntactic unprovability of contraction and double-negation elimination from `∅` in Basic Logic.
- `PaperLib.lindenbaumSetoid`, `PaperLib.LindenbaumAlgebra`, `PaperLib.LindenbaumAlgebra.mk`, `PaperLib.LindenbaumAlgebra.instBLAlgebra`, `PaperLib.LindenbaumAlgebra.mk_eq_one_iff`, `PaperLib.LindenbaumAlgebra.nontrivial_iff_not_blProvable_bot`: Lindenbaum quotient `BLAlgebra` of a theory `Γ` and syntactic characterization of designated element `1` and nontriviality.
- `PaperLib.LindenbaumAlgebra.lift`, `PaperLib.LindenbaumAlgebra.eq_lift_hom`, `PaperLib.LindenbaumAlgebra.homEquiv`: descended evaluation homomorphisms and universal bijection with `Γ`-modeling valuations `v : P → L`.
- `PaperLib.LindenbaumAlgebra.ofSubset`, `PaperLib.LindenbaumAlgebra.isProperFilter_kerFilter_ofSubset`, `PaperLib.LindenbaumAlgebra.mapEmpty`, `PaperLib.LindenbaumAlgebra.mapEmptyEquiv`: functorial homomorphisms and isomorphisms of Lindenbaum algebras and properness of theory-extension kernels.
- `PaperLib.LindenbaumAlgebra.not_isGodelAlgebra_empty`, `PaperLib.LindenbaumAlgebra.not_isMVAlgebra_empty`: separation of the free Lindenbaum BL-algebra `LindenbaumAlgebra ∅` from Gödel and MV algebras.
- `PaperLib.BLProvable.iff_forall_evalBL_eq_one`, `PaperLib.BLProvable.iff_forall_evalBL_eq_one_ulift`: algebraic soundness and completeness of propositional Basic Logic.

**Literature-linked results**

- *theorem, exact match* — Lindenbaum–Tarski BL-algebra construction, universal homomorphism property, separation of free BL-algebras from the Gödel and MV subvarieties, and algebraic completeness of BL. (9 declarations; Hájek 1998)

**Sources**: Hájek 1998, *Metamathematics of Fuzzy Logic*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*


### Nominal Sets, Finite Support, Swap Characterization, and Equivariant Quotients

`PaperLib.Logic.Propositional.BasicLogic.NominalSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Propositional/BasicLogic/NominalSet.lean) · 77 public theorems · 14 definitions · 888 lines

This module develops the foundational theory of nominal sets over an atom type `A` acted upon by the finitary symmetric group `Equiv.Perm.finitary A` (Andrew M. Pitts, *Nominal Sets: Names and Symmetry in Computer Science*, Cambridge University Press, 2013, Chapter 2):

1. **Moved sets and finitary atom transpositions**: finite moved set `Nominal.movedSet`, computable transposition `Nominal.finitarySwap`, decidability-free transposition `Nominal.swap`, conjugation, involutivity, and `Nominal.swap_mul_swap_mul_swap`.
2. **Pointwise stabilizers, finite support, and least support**: pointwise stabilizer subgroup `Nominal.pfix`, support predicate `Nominal.Supports`, binary intersection of finite supports over infinite `A` (`Nominal.Supports.inter_of_finite`), `Nominal.NominalSet`, and least finite support `Nominal.supp` (`Nominal.suppFinset`), with `Nominal.supp_finite`, `Nominal.supp_supports`, `Nominal.supports_iff_supp_subset`, and `Nominal.supp_smul`.
3. **Swap characterization of support**: `Nominal.mem_supp_iff_finite_fix_swap` and `Nominal.notMem_supp_iff_finite_not_fix_swap` (plus `finitarySwap` variants).
4. **Equivariant maps, canonical nominal sets, and equivariant quotients**: `Nominal.IsEquivariant` and `Nominal.IsEquivariant.supp_subset`; instances and exact `supp` formulas on `A`, `PUnit`, `X × Y`, `Finset A`, and `Nominal.AtomWord A`; and `Nominal.EquivariantSetoid` with quotient support formula `Nominal.EquivariantSetoid.supp_mk`.

**Main declarations**

- **Moved sets & swaps**: `Nominal.movedSet`, `Nominal.movedSet_finite`, `Nominal.movedSet_conj`, `Nominal.finitarySwap`, `Nominal.swap`, `Nominal.finitarySwap_eq_swap`, `Nominal.conj_finitarySwap`, `Nominal.conj_swap`, `Nominal.swap_mul_swap_mul_swap`.
- **Stabilizers, finite support & least support**: `Nominal.pfix`, `Nominal.Supports`, `Nominal.Supports.mono`, `Nominal.Supports.smul`, `Nominal.Supports.inter_of_finite`, `Nominal.NominalSet`, `Nominal.supp`, `Nominal.suppFinset`, `Nominal.supp_finite`, `Nominal.supp_supports`, `Nominal.supports_iff_supp_subset`, `Nominal.supp_smul`, `Nominal.smul_eq_of_disjoint_supp`, `Nominal.exists_notMem_supp`.
- **Swap characterization**: `Nominal.mem_supp_iff_finite_fix_swap`, `Nominal.notMem_supp_iff_finite_not_fix_swap`, `Nominal.mem_supp_iff_finite_fix_finitarySwap`, `Nominal.notMem_supp_iff_finite_not_fix_finitarySwap`.
- **Equivariant maps, canonical carriers & quotients**: `Nominal.IsEquivariant`, `Nominal.IsEquivariant.supp_subset`, `Nominal.instNominalSetAtom`, `Nominal.supp_atom`, `Nominal.instNominalSetPUnit`, `Nominal.supp_punit`, `Nominal.instNominalSetProd`, `Nominal.supp_prod`, `Nominal.instNominalSetFinset`, `Nominal.supp_finset`, `Nominal.AtomWord`, `Nominal.instNominalSetAtomWord`, `Nominal.supp_atomWord`, `Nominal.EquivariantSetoid`, `Nominal.EquivariantSetoid.Quotient`, `Nominal.EquivariantSetoid.instNominalSetQuotient`, `Nominal.EquivariantSetoid.supp_mk`.
- ##(`\label{sec:nominal-set}`; Andrew M. Pitts, *Nominal Sets: Names and Symmetry in Computer Science*, Cambridge University Press, 2013, Ch. 2):
- `\label{def:nominal-set-finitary-swap}`, `\label{prop:nominal-set-moved-swap}`: `Nominal.movedSet`, `Nominal.finitarySwap`, `Nominal.swap`, and their moved-set/swap algebra.
- `\label{def:nominal-set-support}`, `\label{thm:nominal-set-least-support}`: `Nominal.pfix`, `Nominal.Supports`, `Nominal.Supports.inter_of_finite`, `Nominal.NominalSet`, `Nominal.supp`, `Nominal.suppFinset`, `Nominal.supp_finite`, `Nominal.supp_supports`, `Nominal.supports_iff_supp_subset`, `Nominal.supp_smul`, `Nominal.smul_eq_of_disjoint_supp`.
- `\label{thm:nominal-set-swap-characterization}`: `Nominal.mem_supp_iff_finite_fix_swap`, `Nominal.notMem_supp_iff_finite_not_fix_swap`, `Nominal.mem_supp_iff_finite_fix_finitarySwap`, `Nominal.notMem_supp_iff_finite_not_fix_finitarySwap`.
- `\label{def:nominal-set-equivariant}`, `\label{prop:nominal-set-canonical-supports}`: `Nominal.IsEquivariant`, `Nominal.IsEquivariant.supp_subset`, `Nominal.AtomWord`, `Nominal.EquivariantSetoid`, and the `NominalSet` instances and `supp_*` formulas on `A`, `PUnit`, `X × Y`, `Finset A`, and `AtomWord A`.
- `\label{thm:nominal-set-quotient-support}`: `Nominal.EquivariantSetoid.instNominalSetQuotient`, `Nominal.EquivariantSetoid.supp_mk`.

**Literature-linked results**

- *theorem, exact match* — Pitts's theory of nominal sets under finitary atom permutations: finite supports, intersection of finite supports over infinite atoms, least support supp(x), swap characterization of support, equivariant maps, and equivariant quotients. (16 declarations; Pitts 2013)

**Sources**: Pitts 2013, *Nominal Sets: Names and Symmetry in Computer Science*


### Ordinal Sums of Commutative Residuated Lattices and BL-Algebras

`PaperLib.Logic.Propositional.BasicLogic.OrdinalSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Propositional/BasicLogic/OrdinalSum.lean) · 33 public theorems · 6 definitions · 818 lines

This module equips the glued ordinal sum `OrdinalSum L₁ L₂` (from `PaperLib.Order.Lattice`) with its canonical bounded integral commutative residuated lattice structure (often called the *ordinal product* $\mathcal{L}_1 \boxtimes \mathcal{L}_2$ in the literature on residuated lattices and BL-algebras), where `⊤ ∈ L₁` is identified with `⊥ ∈ L₂`, multiplication keeps lower-summand elements absorbing against upper-summand elements (`inl a * inr d = inl a`), and residuation sets `x ⇨ y = 1` whenever `x ≤ y`, `inl a ⇨ inl b = inl (a ⇨ b)` when `¬ a ≤ b`, `inr c ⇨ inr d = inr (c ⇨ d)`, and `inr c ⇨ inl b = inl b` when `b ≠ ⊤`.

**Main declarations**

- `OrdinalSum.preMul`, `OrdinalSum.preHImp`, `OrdinalSum.toCommResiduatedLattice`, `OrdinalSum.isIntegral_toCommResiduatedLattice`, `OrdinalSum.isDivisible_toCommResiduatedLattice`, `OrdinalSum.isPrelinear_toCommResiduatedLattice_iff`.
- `OrdinalSum.instTotalLe`, `OrdinalSum.instBLAlgebra`, `OrdinalSum.not_isMVAlgebra`, `OrdinalSum.blEquiv`, `OrdinalSum.blAssoc`, `OrdinalSum.card_add_one`, `OrdinalSum.instFinite`, `OrdinalSum.instFintype`, `OrdinalSum.isEmpty_blEquiv_bool_idealZMod4_comm`.

**Literature-linked results**

- *theorem, exact match* — Glued ordinal sum (ordinal product) of integral commutative residuated lattices and BL-algebras: divisibility preservation, prelinearity iff lower summand is linear (or upper trivial), associativity, and non-involutivity. (6 declarations; Aglianò & Montagna 2003)

**Sources**: [Aglianò & Montagna 2003](https://doi.org/10.1016/s0022-4049(02)00329-8), *Varieties of BL-algebras I: general properties*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*; [Klement, Mesiar & Pap 2000](https://doi.org/10.1007/978-94-015-9540-7), *Triangular Norms*


### Poset Products of BL-Algebras, Baaz Delta, and BL-Chain Separation

`PaperLib.Logic.Propositional.BasicLogic.PosetProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Propositional/BasicLogic/PosetProduct.lean) · 80 public theorems · 10 definitions · 1,108 lines

This module constructs the poset product `PosetProduct W A` of a family of Basic Logic algebras `(A w)_{w ∈ W}` indexed by a preorder `(W, ≤)` — the subalgebra of the direct product consisting of *sloping* sections `f : ∀ w, A w` satisfying `w < v → f w ≠ 0 → f v = 1` — together with the Baaz delta operator `BLAlgebra.baazDelta` and the sloping infimum `BLAlgebra.slopingInf`.

**Main declarations**

- `BLAlgebra.baazDelta`: the Baaz projection operator sending `1` to `1` and all other elements to `0`, with lattice/monoid homomorphism properties and `TAlgebra.val_baazDelta`.
- `BLAlgebra.IsSloping`, `BLAlgebra.slopingInf`, `BLAlgebra.slopingInf_unitInterval_eq_min_sInf`: the sloping condition, the sloping infimum operator, and its `[0, 1]` Kripke-infimum formula.
- `PosetProduct`: the bundled type of sloping sections `∀ w, A w`, endowed with `Lattice`, `BoundedOrder`, `Zero`, `CommMonoid`, `PosetProduct.resid`, and `CommResiduatedLattice`.
- `Order.IsUpwardLinear.toPosetProductBLAlgebra`, `PosetProduct.instBLAlgebra`, `PosetProduct.instIsTotal`: BL-algebra structure on upward-linear partial orders with total fibers, and canonical BL-chain structure over linear orders.
- `PosetProduct.orderIsoCongr`, `PosetProduct.orderCongr`, `PosetProduct.orderCongrConst`: order-isomorphism and BL-isomorphism invariance along `W ≃o W'`.
- `PosetProduct.not_prelinear_forkPoset`, `PosetProduct.not_isMVAlgebra_finTwo_lukasiewicz`, `PosetProduct.not_isGodelAlgebra_finTwo_lukasiewicz`: separation witnesses on `Order.ForkPoset` and `Fin 2`.

**Literature-linked results**

- *theorem, close match* — Poset products of BL-algebras (sloping sections with Baaz-delta sloping infimum residuation), prelinearity over upward-linear posets/forests, linearity over chains, and fork-poset / MV / Gödel separation. (11 declarations; Busaniche & Gomez 2019)

**Sources**: [Baaz 1996](https://doi.org/10.1007/978-3-662-21963-8_2), *Infinite-valued Gödel Logics with 0-1-Projections and Relativizations*; [Busaniche & Gomez 2019](https://doi.org/10.1016/j.fss.2019.08.014), *Poset product and BL-algebras*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*


### Equational Characterizations of BL-Algebras and BL-Rings

`PaperLib.Logic.Propositional.BasicLogic.ResiduatedEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Propositional/BasicLogic/ResiduatedEquiv.lean) · 48 public theorems · 6 definitions · 1,008 lines

This module develops two closely related pieces of algebraic fuzzy-logic infrastructure:

1. **Equational characterizations of prelinearity, divisibility, and BL-algebras inside integral commutative residuated lattices**: for a commutative residuated lattice `L` (`CommResiduatedLattice`) that is integral (`ResiduatedLattice.IsIntegral L`), we define `CommResiduatedLattice.IsPrelinear` and `CommResiduatedLattice.IsDivisible`, characterize prelinearity via `(x ⊓ y) ⇨ z = (x ⇨ z) ⊔ (y ⇨ z)` and via `x ⊓ y ≤ z → (x ⇨ z) ⊔ (y ⇨ z) = 1`, characterize divisibility via `x * (x ⇨ y) ≤ z → x ⊓ y ≤ z`, and prove the single-identity characterization of BL-algebras `(x * (x ⇨ y)) ⇨ z = (x ⇨ z) ⊔ (y ⇨ z)` alongside the bridge to `BLAlgebra` and the Chang MV-algebra criterion `(x ⇨ y) ⇨ y = (y ⇨ x) ⇨ x`.
2. **Residuated ideal lattices and BL-rings**: over any commutative semiring `R`, the complete lattice `Ideal R` equipped with ideal multiplication and ideal quotient `I ⇨ J := J.colon I` forms a bounded integral `CommResiduatedLattice`. We define `IsBLRing R` as prelinearity plus divisibility of `Ideal R`, establish the single-identity ideal-colon characterization `K.colon (I * J.colon I) = K.colon I ⊔ K.colon J`, prove closure under surjective homomorphisms, quotients, ring isomorphisms, binary products, and finite indexed products, prove that every principal ideal domain is a BL-ring whose ideal lattice is not an MV-algebra whenever it is not a field, and exhibit concrete separation witnesses (`ℤ` as a BL-ring and `ℤ[X]` as a non-BL-ring).

**Main declarations**

- `CommResiduatedLattice.IsPrelinear`, `CommResiduatedLattice.IsDivisible`, `CommResiduatedLattice.isPrelinear_iff_inf_himp_eq_sup`, `CommResiduatedLattice.isPrelinear_iff_forall_inf_le`, `CommResiduatedLattice.isDivisible_iff_forall_mul_himp_le`, `CommResiduatedLattice.isPrelinear_and_isDivisible_tfae`, `CommResiduatedLattice.isPrelinear_and_isDivisible_iff_mul_himp_himp_eq_sup`, `CommResiduatedLattice.toBLAlgebra`, `CommResiduatedLattice.toMVAlgebraOfHimpHimpComm`, `CommResiduatedLattice.isPrelinear_and_isDivisible_of_himp_himp_comm`, `BLAlgebra.mul_resid_resid_eq_sup`, `BLAlgebra.isMVAlgebra_iff_resid_resid_comm`.
- `Ideal.instHImp`, `Ideal.instCommResiduatedLattice`, `Ideal.isIntegral_commResiduatedLattice`, `IsBLRing`, `IsBLRing.toBLAlgebra`, `isBLRing_iff_colon_mul_colon`, `isBLRing_of_surjective`, `isBLRing_quotient`, `isBLRing_ringEquiv`, `isBLRing_prod`, `isBLRing_pi`, `isBLRing_of_isPrincipalIdealRing_of_isDomain`, `not_isMVAlgebra_ideal_of_isPrincipalIdealRing_of_isDomain`, `isBLRing_int`, `not_isMVAlgebra_ideal_int`, `not_isBLRing_int_polynomial`.

**Literature-linked results**

- *theorem, exact match* — Equational characterizations of prelinearity, divisibility, BL-algebras (via the single identity (x * (x ⇨ y)) ⇨ z = (x ⇨ z) ⊔ (y ⇨ z)), and MV-algebras inside integral commutative residuated lattices. (7 declarations; Galatos, Jipsen, Kowalski & Ono 2007)
- *theorem, exact match* — BL-rings (commutative rings whose ideal lattice is a BL-algebra), single colon-identity criterion, closure under quotients and finite products, PIDs as non-MV BL-rings, and separation via ℤ[X]. (10 declarations; Heubo-Kwegna, Lélé, Ndjeya & Nganou 2018)

**Sources**: [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*; [Ward & Dilworth 1938](https://doi.org/10.1007/978-1-4899-3558-8_32), *Residuated Lattices*; [Heubo-Kwegna, Lélé, Ndjeya & Nganou 2018](https://doi.org/10.1093/jigpal/jzy001), *BL-rings*


### MV-Algebra, Gödel-Algebra, and Boolean Specializations of BL-Algebras

`PaperLib.Logic.Propositional.BasicLogic.Specialization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Propositional/BasicLogic/Specialization.lean) · 70 public theorems · 8 definitions · 754 lines

This module develops the principal subvarieties of Hájek's Basic Logic algebras (`BLAlgebra`): involutive BL-algebras (`BLAlgebra.IsMVAlgebra`), idempotent BL-algebras (`BLAlgebra.IsGodelAlgebra`), and their Boolean intersection. We introduce the induced Łukasiewicz sum `BLAlgebra.blAdd`, prove the order and residuation characterizations of `BLAlgebra.IsMVAlgebra` and `BLAlgebra.IsGodelAlgebra` together with invariance under `BLEquiv`, establish the bidirectional algebraic equivalence with Chang's `MVAlgebra` (both on `MVAlgebra.AsResiduatedLattice` with homomorphism equivalence `MVAlgebra.mvHomEquivBLHom` and directly via `MVAlgebra.toBLAlgebra` with mutual-inverse round-trip identities), bridge Gödel BL-algebras to prelinear `HeytingAlgebra`s and involutive Gödel BL-algebras to `BooleanAlgebra`s, and separate the subvarieties via the Łukasiewicz and Gödel `t`-algebras on `[0, 1]`.

**Main declarations**

- `BLAlgebra.ext`: extensionality of `BLAlgebra` structures with identical order and multiplication.
- `BLAlgebra.IsMVAlgebra`, `BLAlgebra.blAdd`, `BLAlgebra.IsGodelAlgebra`: involutive negation predicate, induced Łukasiewicz sum `a ⊕ b = neg (neg a * neg b)`, and idempotent multiplication predicate on a `BLAlgebra`.
- `BLAlgebra.isMVAlgebra_iff_neg_neg_le`, `BLAlgebra.isMVAlgebra_iff_resid_resid_eq_sup`, `BLEquiv.isMVAlgebra_iff`, `BLEquiv.isGodelAlgebra_iff`: equational characterizations and isomorphism invariance.
- `BLAlgebra.IsMVAlgebra.toMVAlgebra`, `MVAlgebra.instZeroAsResiduatedLattice`, `MVAlgebra.instBLAlgebraAsResiduatedLattice`, `MVAlgebra.toBLAlgebra`, `MVAlgebra.toMVAlgebra_toBLAlgebra`, `BLAlgebra.IsMVAlgebra.toBLAlgebra_toMVAlgebra`, `MVAlgebra.mvHomEquivBLHom`: bidirectional equivalence between involutive `BLAlgebra`s and Chang `MVAlgebra`s, together with the bijection between `MVHom` and `BLHom`.
- `BLAlgebra.isGodelAlgebra_iff_mul_eq_inf`, `BLAlgebra.isGodelAlgebra_iff_le_mul_self`, `BLAlgebra.IsGodelAlgebra.toHeytingAlgebra`, `BLAlgebra.isGodelAlgebra_toBLAlgebra`: characterizations of Gödel BL-algebras and bidirectional bridge to prelinear `HeytingAlgebra`s.
- `BLAlgebra.isMVAlgebra_and_isGodelAlgebra_iff_sup_neg_eq_one`, `BLAlgebra.IsMVAlgebra.toBooleanAlgebra`, `BLAlgebra.isMVAlgebra_booleanAlgebra`, `BLAlgebra.isGodelAlgebra_booleanAlgebra`: Boolean intersection of the MV and Gödel subvarieties.
- `BLAlgebra.isMVAlgebra_tAlgebra_lukasiewicz`, `BLAlgebra.not_isGodelAlgebra_tAlgebra_lukasiewicz`, `BLAlgebra.isGodelAlgebra_tAlgebra_godel`, `BLAlgebra.not_isMVAlgebra_tAlgebra_godel`: unit-interval separation and `[Nontrivial]` witnesses.

**Literature-linked results**

- *theorem, exact match* — Principal subvarieties of BL-algebras: involutive (MV), idempotent (Gödel / prelinear Heyting), and Boolean algebras, separated by the Łukasiewicz and Gödel t-algebras. (8 declarations; Hájek 1998)
- *theorem, exact match* — Bidirectional algebraic equivalence (on objects and homomorphisms) between involutive BL-algebras and Chang MV-algebras. (7 declarations; Chang 1958)

**Sources**: Hájek 1998, *Metamathematics of Fuzzy Logic*; [Chang 1958](https://doi.org/10.1090/s0002-9947-1958-0094302-9), *Algebraic Analysis of Many Valued Logics*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*


### Continuous Triangular Norm Algebras and the Esteva–Godo Continuity Theorem

`PaperLib.Logic.Propositional.BasicLogic.TAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Propositional/BasicLogic/TAlgebra.lean) · 27 public theorems · 4 definitions · 387 lines

This module constructs the `t`-algebra `TAlgebra T` on the real unit interval `[0, 1]` associated with a triangular norm `T : TNorm`, proves that every continuous triangular norm endows `TAlgebra T` with a `BLAlgebra` structure (yielding the canonical Łukasiewicz, Gödel, and product `t`-algebras), establishes the strict order-residuation inequalities for totally ordered BL-algebras, proves the Esteva–Godo continuity theorem (`BLAlgebra.continuous_mul_of_total`) asserting joint continuity of multiplication in any totally ordered, densely ordered BL-algebra equipped with the order topology, and deduces the converse characterization on `[0, 1]` (`BLAlgebra.isTNorm_mul_unitInterval`, `BLAlgebra.continuous_mul_unitInterval`).

**Main declarations**

- `TAlgebra`: the carrier `[0, 1]` tagged by a triangular norm `T : TNorm`, equipped with the standard bounded lattice order on `unitInterval` and monoid multiplication induced by `T`.
- `TAlgebra.equivUnitInterval`: canonical order isomorphism `TAlgebra T ≃o unitInterval`.
- `TAlgebra.blAlgebra`, `TAlgebra.instBLAlgebra`: `BLAlgebra` structure on `TAlgebra T` for any continuous triangular norm `T`, with residuum `T.resid`.
- `TAlgebra.instBLAlgebraLukasiewicz`, `TAlgebra.instBLAlgebraGodel`, `TAlgebra.instBLAlgebraProduct`: canonical `BLAlgebra` instances for the Łukasiewicz, Gödel, and product triangular norms on `[0, 1]`.
- `BLAlgebra.resid_lt_of_lt_mul`, `BLAlgebra.lt_resid_of_mul_lt`, `BLAlgebra.exists_lt_lt_mul_gt_of_lt_mul`, `BLAlgebra.exists_open_nhds_le_of_mul_lt`: strict residuation bounds and open-neighborhood separation in totally ordered BL-algebras.
- `BLAlgebra.continuous_mul_of_total`: Esteva–Godo continuity theorem for multiplication in totally ordered, densely ordered BL-algebras with the order topology.
- `BLAlgebra.isTNorm_mul_unitInterval`, `BLAlgebra.toTNormUnitInterval`, `BLAlgebra.continuous_mul_unitInterval`: every BL-algebra on `unitInterval` compatible with the standard order has endpoints `0` and `1` and multiplication given by a continuous triangular norm.

**Literature-linked results**

- *theorem, close match* — Continuous t-norm BL-algebras on [0, 1] and the Esteva–Godo continuity theorem: multiplication in a densely ordered BL-chain is jointly continuous in the order topology, characterizing BL-algebras on [0, 1] as continuous t-norm algebras. (6 declarations; Esteva & Godo 2001)

**Sources**: [Esteva & Godo 2001](https://doi.org/10.1016/s0165-0114(01)00098-7), *Monoidal t-norm based logic—towards a logic for left-continuous t-norms*; [Klement, Mesiar & Pap 2000](https://doi.org/10.1007/978-94-015-9540-7), *Triangular Norms*; Hájek 1998, *Metamathematics of Fuzzy Logic*


### Graded Boolean Superposition Clones and Post's Functional Completeness Theorem

`PaperLib.Logic.Propositional.Clone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Propositional/Clone.lean) · 82 public theorems · 20 definitions · 1,315 lines

Develops graded superposition clones of Boolean operations over $\mathbb{F}_2 = \mathrm{ZMod}\,2$, standard unary and binary propositional connectives, Post's five precomplete classes ($T_0$, $T_1$, $S$, $M$, $L$) and their clone-closure and Zhegalkin / Algebraic Normal Form characterizations, Post's functional completeness theorem, and the binary/Sheffer completeness corollaries.

**Main declarations**

- `BooleanFunction.CloneGen`, `BooleanFunction.CloneGen.mono`, `BooleanFunction.cloneGen_cloneGen_iff`, `BooleanFunction.IsFunctionallyComplete`, `BooleanFunction.binaryOpFamily`, `BooleanFunction.binaryUnaryOpFamily`: graded Boolean superposition closure, functional completeness on positive arities, and binary/unary operation family constructors.
- `BooleanFunction.boolNotOp`, `BooleanFunction.boolAndOp`, `BooleanFunction.boolOrOp`, `BooleanFunction.boolImpOp`, `BooleanFunction.boolConvImpOp`, `BooleanFunction.boolNimpOp`, `BooleanFunction.boolConvNimpOp`, `BooleanFunction.boolIffOp`, `BooleanFunction.boolXorOp`, `BooleanFunction.boolNandOp`, `BooleanFunction.boolNorOp`: standard unary and binary Boolean connectives over `ZMod 2`.
- `BooleanFunction.IsZeroPreserving`, `BooleanFunction.IsOnePreserving`, `BooleanFunction.IsSelfDualBoolFun`, `BooleanFunction.IsMonotoneBoolFun`, `BooleanFunction.IsAffineBoolFun`: Post's five precomplete classes, together with projection membership (`isZeroPreserving_proj`, `isOnePreserving_proj`, `isSelfDualBoolFun_proj`, `isMonotoneBoolFun_proj`, `isAffineBoolFun_proj`), clone preservation (`isZeroPreserving_of_cloneGen`, `isOnePreserving_of_cloneGen`, `isSelfDualBoolFun_of_cloneGen`, `isMonotoneBoolFun_of_cloneGen`, `isAffineBoolFun_of_cloneGen`), non-containment witnesses and non-completeness of all five Post classes (`BooleanFunction.not_isFunctionallyComplete_zeroPreserving`, `BooleanFunction.not_isFunctionallyComplete_onePreserving`, `BooleanFunction.not_isFunctionallyComplete_selfDualBoolFun`, `BooleanFunction.not_isFunctionallyComplete_monotoneBoolFun`, `BooleanFunction.not_isFunctionallyComplete_affineBoolFun`), the ANF and truth-table weight characterizations of affinity (`BooleanFunction.isAffineBoolFun_iff_anfCoeff`, `BooleanFunction.not_isAffineBoolFun_fin_two_iff_anfCoeff`, `BooleanFunction.not_isAffineBoolFun_fin_two_iff`), and binary self-dual affinity (`BooleanFunction.isAffineBoolFun_of_isSelfDualBoolFun_fin_two`).
- `BooleanFunction.isFunctionallyComplete_iff`: Post's functional completeness criterion.
- `BooleanFunction.isFunctionallyComplete_binaryUnary_not_iff`, `BooleanFunction.isFunctionallyComplete_binaryUnary_not_iff_odd`, `BooleanFunction.isFunctionallyComplete_binarySingleton_iff`, `BooleanFunction.boolNandOp_or_boolNorOp_iff_odd_and_diag`, `BooleanFunction.isFunctionallyComplete_imp_convNimp`, `BooleanFunction.not_isFunctionallyComplete_iff_xor`, `BooleanFunction.isAffineBoolFun_of_cloneGen_iff_xor`, `BooleanFunction.cloneGen_iff_xor_of_isAffineBoolFun`, `BooleanFunction.cloneGen_iff_xor_iff_isAffineBoolFun`: binary and Sheffer functional completeness corollaries and exact characterization of the `{boolIffOp, boolXorOp}` clone.

**Literature-linked results**

- *theorem, exact match* — Post's five precomplete classes T_0, T_1, S, M, L, Zhegalkin ANF characterization of L, and failure of completeness inside each class. (11 declarations; Post 1942)
- *theorem, exact match* — Post's functional completeness criterion, singleton Sheffer/NOR characterization, and XOR-affine clone characterization. (8 declarations; Post 1942; Foster 1961)

**Sources**: [Post 1942](https://doi.org/10.1515/9781400882366), *The Two-Valued Iterative Systems of Mathematical Logic. (AM-5)*; [Foster 1961](https://doi.org/10.1007/bf01351890), *Functional completeness in the small algebraic structure theorems and identities*


### Unit Propagation, RUP, RAT, DRAT, and Trusted-Addition DRAT-T Proof Systems

`PaperLib.Logic.Propositional.DRAT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Propositional/DRAT.lean) · 81 public theorems · 15 definitions · 936 lines

This module develops clausal proof systems over finite Boolean hypercubes `Fin k → Bool` built directly on `BooleanFunction.Literal k` and `BooleanFunction.evalClause`:

1. **CNF formulas and clause-set satisfaction (`SatisfiesCNF`, `IsCNFSatisfiable`, `IsCNFUnsatisfiable`, `SatisfiesClauseSet`)**: truth-assignment satisfaction for lists and sets of clauses, structural simplification rules (`satisfiesCNF_nil`, `satisfiesCNF_cons`, `satisfiesCNF_append`, `satisfiesCNF_erase`), and unsatisfiability from the empty clause (`isCNFUnsatisfiable_of_empty_mem`).
2. **Unit propagation and Reverse Unit Propagation (`UnitDerives`, `IsRUP`)**: inductive unit resolution from a clause set (`UnitDerives.sound`, `UnitDerives.mono`, `UnitDerives.empty_of_forall_negate`), RUP clauses via refutation of negated-literal unit assumptions, semantic entailment (`IsRUP.entails`, `IsRUP.satisfiesCNF_cons`), and membership and tautology closure (`isRUP_of_mem`, `isRUP_of_tautology`).
3. **Resolution Asymmetric Tautologies (`IsRATOn`, `IsRAT`)**: pivot-based RAT condition checking `IsRUP F (C ∪ D.erase l.negate)` across all clauses `D ∈ F` containing `l.negate`, inclusion of `IsRUP` and pure-literal clauses (`isRAT_of_isRUP`, `isRATOn_of_pure`), and equisatisfiability preservation (`IsRAT.preserves_satisfiable`, `IsRAT.isCNFSatisfiable_cons_iff`) by flipping `l.var` to `l.polarity` via `Function.update`.
4. **DRAT, DRUP-T, and DRAT-T proof certificates (`DRATTStep`, `applyDRATTStep`, `applyDRATT`, `trustedClauses`, `ValidDRAT`, `ValidDRUPT`, `ValidDRATT`)**:
- Refutation soundness of standard DRAT (`ValidDRAT.preserves_satisfiable`, `ValidDRAT.unsat_of_empty_mem`);
- Assignment-preserving soundness and exhaustive solution enumeration for DRUP-T with arbitrary interleaved trusted blocking clauses (`ValidDRUPT.preserves_satisfies_append_trusted`, `ValidDRUPT.unsat_append_trusted_of_empty_mem`, `ValidDRUPT.exhaustive_enumeration`);
- Soundness and exhaustive solution enumeration for DRAT-T when trusted clauses precede RAT additions (`ValidDRATT.unsat_append_trusted_of_initial`, `ValidDRATT.exhaustive_enumeration_of_initial`).
5. **Non-vacuity and sharpness witnesses**: strict separation of `IsRAT` from `IsRUP` on `Fin 2`, concrete `ValidDRAT` refutation and `ValidDRUPT` exhaustive enumeration on `Fin 1`, and a sharpness counterexample on `Fin 1` showing that an unrestricted `IsRAT` addition before a `trusted` step in `ValidDRATT` can derive `∅` even when `F ++ trustedClauses P` is satisfiable.

**Main declarations**

- `PropositionalLogic.SatisfiesCNF`, `PropositionalLogic.IsCNFSatisfiable`, `PropositionalLogic.IsCNFUnsatisfiable`, `PropositionalLogic.SatisfiesClauseSet`, `PropositionalLogic.isCNFUnsatisfiable_of_empty_mem`.
- `PropositionalLogic.UnitDerives`, `PropositionalLogic.UnitDerives.sound`, `PropositionalLogic.UnitDerives.mono`, `PropositionalLogic.IsRUP`, `PropositionalLogic.IsRUP.entails`, `PropositionalLogic.isRUP_of_mem`, `PropositionalLogic.isRUP_of_tautology`.
- `PropositionalLogic.IsRATOn`, `PropositionalLogic.IsRAT`, `PropositionalLogic.isRAT_of_isRUP`, `PropositionalLogic.isRATOn_of_pure`, `PropositionalLogic.IsRAT.preserves_satisfiable`, `PropositionalLogic.IsRAT.isCNFSatisfiable_cons_iff`.
- `PropositionalLogic.DRATTStep`, `PropositionalLogic.applyDRATTStep`, `PropositionalLogic.applyDRATT`, `PropositionalLogic.trustedClauses`, `PropositionalLogic.ValidDRAT`, `PropositionalLogic.ValidDRUPT`, `PropositionalLogic.ValidDRATT`.
- `PropositionalLogic.ValidDRAT.preserves_satisfiable`, `PropositionalLogic.ValidDRAT.unsat_of_empty_mem`, `PropositionalLogic.ValidDRUPT.preserves_satisfies_append_trusted`, `PropositionalLogic.ValidDRUPT.unsat_append_trusted_of_empty_mem`, `PropositionalLogic.ValidDRUPT.exhaustive_enumeration`, `PropositionalLogic.ValidDRATT.unsat_append_trusted_of_initial`, `PropositionalLogic.ValidDRATT.exhaustive_enumeration_of_initial`.
- `PropositionalLogic.isRAT_and_not_isRUP_pure_finTwo`, `PropositionalLogic.validDRAT_and_unsat_contradictory_finOne`, `PropositionalLogic.validDRUPT_exhaustive_enumeration_finOne`, `PropositionalLogic.validDRATT_sharpness_trusted_after_rat_finOne`.

**Literature-linked results**

- *theorem, exact match* — Inductive unit propagation, Reverse Unit Propagation (RUP), semantic entailment, and satisfying-assignment preservation. (12 declarations; Wetzler, Heule & Hunt 2014)
- *theorem, exact match* — Resolution Asymmetric Tautology (RAT) redundancy criterion, pure-literal closure, and equisatisfiability preservation via literal flip. (7 declarations; Järvisalo, Heule & Biere 2012; Wetzler, Heule & Hunt 2014)
- *theorem, close match* — Soundness of DRAT unsatisfiability proofs and DRUP-T/DRAT-T exhaustive-enumeration certificates with trusted-after-RAT sharpness witness. (13 declarations; Wetzler, Heule & Hunt 2014; Heule 2016)

**Sources**: [Wetzler, Heule & Hunt 2014](https://doi.org/10.1007/978-3-319-09284-3_31), *DRAT-trim: Efficient Checking and Trimming Using Expressive Clausal Proofs*; [Järvisalo, Heule & Biere 2012](https://doi.org/10.1007/978-3-642-31365-3_28), *Inprocessing rules*; [Heule 2016](https://doi.org/10.48550/arxiv.1610.06229), *The DRAT format and DRAT-trim checker*


### Klein Four-Group Boolean Duality Transformations and Negacyclic Roots of Complementation

`PaperLib.Logic.Propositional.Duality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Propositional/Duality.lean) · 68 public theorems · 8 definitions · 701 lines

Develops the additive Klein four-group action `(a, b) ↦ (x ↦ f (x + a · 1) + b)` of `ZMod 2 × ZMod 2` on Boolean functions `(σ → ZMod 2) → ZMod 2`, its output-complementation, input-pullback, and Church / De Morgan dual specializations, the algebraic intertwining laws for Boolean conjunction, join, negation, NAND, NOR, exclusive-or, and equivalence, compatibility with multivariate Algebraic Normal Form (`BooleanFunction.anfPoly`) under `Xᵢ ↦ Xᵢ + 1`, the impossibility of unary functional square roots of negation on `ZMod 2` and `Bool`, and the higher-dimensional twisted negacyclic shift bijections on `Fin (m + 1) → ZMod 2` furnishing `(m + 1)`-th functional roots of simultaneous complementation. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `BooleanFunction.boolDualityTransform`, `BooleanFunction.boolOutputCompl`, `BooleanFunction.boolInputPullback`, `BooleanFunction.boolChurchDual`: Klein four-group duality action on `(σ → ZMod 2) → ZMod 2` and its canonical specializations.
- `BooleanFunction.instVAddBoolDualityTransform`, `BooleanFunction.instAddActionBoolDualityTransform`: additive `ZMod 2 × ZMod 2` group action on `(σ → ZMod 2) → ZMod 2`.
- `BooleanFunction.boolInputPullbackRingEquiv`: self-inverse Boolean ring automorphism induced by simultaneous input complementation.
- `BooleanFunction.polyInputPullback`: multivariate polynomial input pullback `Xᵢ ↦ Xᵢ + 1` in `MvPolynomial σ (ZMod 2)`.
- `BooleanFunction.negacyclicShift`, `BooleanFunction.negacyclicShiftEquiv`: twisted negacyclic shift bijection on `Fin (m + 1) → ZMod 2`.

**Main results**

- `BooleanFunction.boolDualityTransform_eq_self_forall_iff` and `BooleanFunction.boolInputPullback_eq_self_of_isEmpty`: faithfulness of the Klein four-group duality action for nonempty index types and sharpness when `σ` is empty.
- `BooleanFunction.boolChurchDual_mul`, `BooleanFunction.boolChurchDual_boolJoin`, `BooleanFunction.boolChurchDual_add_one`, `BooleanFunction.boolChurchDual_mul_add_one`, `BooleanFunction.boolChurchDual_boolJoin_add_one`, `BooleanFunction.boolChurchDual_add`, `BooleanFunction.boolChurchDual_add_add_one`: De Morgan and Boolean connective intertwining laws.
- `BooleanFunction.IsMultilinearPoly.polyInputPullback`, `BooleanFunction.anfPoly_add_one`, `BooleanFunction.anfPoly_boolOutputCompl`, `BooleanFunction.anfPoly_boolInputPullback`, `BooleanFunction.anfPoly_boolChurchDual`: preservation of multilinearity and Algebraic Normal Form transformation laws under duality.
- `BooleanFunction.not_exists_unary_sq_root_neg`, `BooleanFunction.not_exists_unary_sq_root_not`, `BooleanFunction.iterate_succ_negacyclicShift_eq_add_one`, `BooleanFunction.iterate_two_mul_succ_negacyclicShift`, `BooleanFunction.iterate_negacyclicShift_one_ne_self`, `BooleanFunction.iterate_negacyclicShift_two_zero_ne_zero`: unary square-root impossibility and higher-dimensional negacyclic `(m + 1)`-th functional roots of complementation with concrete minimal-period cycles for `m = 1` and `m = 2`.

**Literature-linked results**

- *theorem, close match* — Klein four-group Z_2 x Z_2 duality action on Boolean functions and De Morgan / Church-dual intertwining laws. (12 declarations; Post 1942)
- *theorem, close match* — Ring automorphism of Boolean input pullback and Algebraic Normal Form compatibility under X_i -> X_i + 1. (9 declarations; Post 1942)
- *theorem, narrower than source* — Non-existence of unary functional square roots of negation and (m+1)-th negacyclic shift roots of complementation. (6 declarations; Enderton 2001)

**Sources**: [Post 1942](https://doi.org/10.1515/9781400882366), *The Two-Valued Iterative Systems of Mathematical Logic. (AM-5)*; [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*


### Classical Propositional Theories and Lindenbaum–Tarski Boolean Algebras

`PaperLib.Logic.Propositional.Lindenbaum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Propositional/Lindenbaum.lean) · 80 public theorems · 17 definitions · 731 lines

This module develops model-theoretic valuation semantics, consistent semantically closed theories, and the Lindenbaum–Tarski Boolean algebra `PropositionalLogic.Lindenbaum hT` of classical propositional formulas over an arbitrary universe-polymorphic variable type `Φ : Type u`.

**Main declarations**

- `PropositionalLogic.charVal`, `PropositionalLogic.IsModel`, `PropositionalLogic.Consistent`, `PropositionalLogic.SemConseq`, `PropositionalLogic.IsTheory`, `PropositionalLogic.theoryClosure`: model-theoretic valuation semantics and theory closure.
- `PropositionalLogic.theoryRel`, `PropositionalLogic.theorySetoid`, `PropositionalLogic.Lindenbaum`, `PropositionalLogic.Lindenbaum.mk`, `PropositionalLogic.Lindenbaum.ind`, `PropositionalLogic.Lindenbaum.exists_rep`, `PropositionalLogic.Lindenbaum.mk_eq_mk_iff`: quotient construction of the Lindenbaum algebra.
- `PropositionalLogic.Lindenbaum.instBooleanAlgebra`, `PropositionalLogic.Lindenbaum.instNontrivial`, `PropositionalLogic.Lindenbaum.mk_le_mk_iff`, `PropositionalLogic.Lindenbaum.mk_eq_top_iff`, `PropositionalLogic.Lindenbaum.mk_eq_bot_iff`, `PropositionalLogic.Lindenbaum.bot_ne_top`, `PropositionalLogic.Lindenbaum.exists_eval_eq_true_of_ne_bot`, `PropositionalLogic.Lindenbaum.exists_eval_eq_false_of_ne_top`: Boolean algebra structure, nontriviality, and model separation.
- `PropositionalLogic.consistent_singleton_var`, `PropositionalLogic.isTheory_theoryClosure_singleton_var`, `PropositionalLogic.lindenbaum_mk_var_eq_top`, `PropositionalLogic.lindenbaum_mk_var_ne_bot`, `PropositionalLogic.lindenbaum_mk_var_ne_top`, `PropositionalLogic.lindenbaum_distinct_four`: general four-element separation witnesses for distinct variables `p ≠ q` (specialized to `Fin 2` in `PropositionalLogic.consistent_singleton_var_fin2` through `PropositionalLogic.lindenbaum_fin2_distinct_four`).

**Literature-linked results**

- *theorem, exact match* — Characteristic Boolean valuations, semantic consistency, consequence, and semantically closed theories. (10 declarations; Enderton 2001)
- *theorem, exact match* — Lindenbaum–Tarski quotient Boolean algebra of a consistent propositional theory, separation from top/bottom, and four-element witness. (12 declarations; Rasiowa & Sikorski 1963; Stone 1936)

**Sources**: [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*; [Rasiowa & Sikorski 1963](https://openalex.org/W1480405493), *The mathematics of metamathematics*; [Stone 1936](https://doi.org/10.1090/s0002-9947-1936-1501865-8), *The theory of representations for Boolean algebras*


### The Propositional Ordering Principle and Tree-Like Resolution Lower Bounds

`PaperLib.Logic.Propositional.OrderingPrinciple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Propositional/OrderingPrinciple.lean) · 35 public theorems · 15 definitions · 995 lines

The **Ordering Principle** `OP_n` asserts in propositional conjunctive normal form that a binary relation `P_{i, j}` (`i ≠ j` in `Fin n`) on an `n`-element set is transitive and asymmetric (hence a strict partial order) while possessing no minimal element. Introduced by Krishnamurthy (1985) and shown to admit polynomial-size general resolution refutations by Stålmarck (1996), `OP_n` requires exponentially large tree-like resolution refutations (Bonet and Galesi, 2001).

**Main definitions**

- `PaperLib.Propositional.PartialAssignExtends`: domain-extension preorder on partial Boolean assignments `V → Option Bool`.
- `PaperLib.Propositional.OrderingVar`: off-diagonal variable `P_{i, j}` (`row col : Fin n`, `row_ne_col : row ≠ col`) of the `n`-element Ordering Principle, with column-major index `OrderingVar.colMajorIdx`.
- `PaperLib.Propositional.orderedColVars`: ordered list of the `n - 1` variables in column `j` sorted by increasing row index.
- `PaperLib.Propositional.transitivityClause`, `PaperLib.Propositional.antisymmetryClause`, `PaperLib.Propositional.nonMinimalityClause`: the transitivity (`¬P_{i, j} ∨ ¬P_{j, k} ∨ P_{i, k}`), antisymmetry (`¬P_{i, j} ∨ ¬P_{j, i}`), and non-minimality (`⋁_{i ≠ j} P_{i, j}`) clauses.
- `PaperLib.Propositional.transitivityCNF`, `PaperLib.Propositional.antisymmetryCNF`, `PaperLib.Propositional.nonMinimalityCNF`, `PaperLib.Propositional.orderingPrinciple`: the three clause blocks and full Ordering Principle CNF formula `OP_n = A_n ++ B_n ++ D_n`.

**Main results**

- `PaperLib.Propositional.pow_pot_le_leafCount_of_state_delayer`, `PaperLib.Propositional.pow_pot_le_size_of_state_delayer`, `PaperLib.Propositional.pow_pot_le_dpll_leafCount_of_state_delayer`: symmetric state-space Prover–Delayer lower bounds for tree-like resolution derivations and DPLL search trees.
- `PaperLib.Propositional.card_orderingVar`, `PaperLib.Propositional.colMajorIdx_lt`, `PaperLib.Propositional.colMajorIdx_injective`, `PaperLib.Propositional.colMajorIdx_lt_iff`: cardinality `n * (n - 1)` and column-major linear-order characterization of `OrderingVar n`.
- `PaperLib.Propositional.satisfiable_orderingPrinciple_iff`, `PaperLib.Propositional.not_satisfiable_orderingPrinciple`: `OP_n` is satisfiable iff `n = 0`.
- `PaperLib.Propositional.two_pow_le_leafCount_orderingPrinciple`, `PaperLib.Propositional.two_pow_le_size_orderingPrinciple`, `PaperLib.Propositional.two_pow_le_leafCount_relabel_orderingPrinciple`, `PaperLib.Propositional.two_pow_le_dpll_leafCount_relabel_orderingPrinciple`: every tree-like resolution refutation and every DPLL search tree of `OP_n` (or an injectively relabeled copy) for `n ≥ 2` has at least `2 ^ ((n - 1) / 2)` leaves and nodes.

**Sources**: [Krishnamurthy 1985](https://doi.org/10.1007/bf00265682), *Short proofs for tricky formulas*; [Bonet & Galesi 2001](https://doi.org/10.1007/s000370100000), *Optimality of size-width tradeoffs for resolution*; [Stålmarck 1996](https://doi.org/10.1007/s002360050044), *Short resolution proofs for a sequence of tricky formulas*


