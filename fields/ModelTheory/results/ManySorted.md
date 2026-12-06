# Many Sorted

Area `PaperLib.ModelTheory.ManySorted` of DeepMind's PaperLib: 10 modules, 524 public theorems, 208 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Algebra/Basic` | 49 | Many-Sorted Algebras, Homomorphisms, Isomorphisms, and Tarski Satisfaction |
| `Algebra/Initial` | 18 | Initial Many-Sorted Algebras and Conditional-Equational Quotients |
| `Algebra/Morphism` | 50 | Many-Sorted Signature Morphisms, Model Reducts, and Satisfaction Invariance |
| `Algebra/Syntax` | 60 | Many-Sorted Algebraic Signatures, Argument Lists, Terms, and Sentences |
| `Congruence` | 88 | Many-Sorted Products, Congruences, and Quotient Structures |
| `SortMap` | 114 | Change of Sort Base, Hetero-Sorted Morphisms, and Syntactic Pushforward |
| `Ultraproduct` | 71 | Many-Sorted Filter Reduced Products, Ultraproducts, and Łoś's Theorem |
| `Unification/Axiomatizability` | 16 | Single-Sorted Unification of Sorts: Finite-Sort Axiomatizability and Witnesses |
| `Unification/Recovery` | 13 | Single-Sorted Unification of Sorts: Sort-Typing and Model Recovery |
| `Unification/Syntax` | 45 | Single-Sorted Unification of Sorts: Syntax and Semantics |

### Many-Sorted Algebras, Homomorphisms, Isomorphisms, and Tarski Satisfaction

`PaperLib.ModelTheory.ManySorted.Algebra.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/ManySorted/Algebra/Basic.lean) · 49 public theorems · 23 definitions · 611 lines

Semantic foundations for many-sorted equational and first-order algebra under standard Lean axioms: many-sorted algebras (`MSAlgebra`), canonical equivalence with multi-sorted first-order structures (`MSAlgebra.equivMSStructure`), open and closed term evaluation (`MSAlgebra.evalTerm`, `MSAlgebra.eval`), constant expansions (`MSAlgebra.expandConstants`), the absolutely free ground term algebra (`termAlgebra`), homomorphisms (`MSHom`), term preservation (`MSHom.term_pres`), category structure (`instCategoryMSAlgebra`), isomorphisms and their characterization via sortwise bijectivity (`MSIso`, `MSHom.isIso_iff_bijective`, `msIso_iff_bijective`, `msIsoEquivCatIso`), and Tarski satisfaction (`MSSentence.Realize`, `MSTheory.Models`, `CondEq.HoldsIn`).

**Main declarations**

- `ManySortedAlgebra.MSAlgebra`, `ManySortedAlgebra.MSAlgebra.toMSStructure`, `ManySortedAlgebra.MSAlgebra.equivMSStructure`, `ManySortedAlgebra.MSAlgebra.eval`, `ManySortedAlgebra.MSAlgebra.evalTerm`, `ManySortedAlgebra.MSAlgebra.expandConstants`, `ManySortedAlgebra.termAlgebra`, `ManySortedAlgebra.termAlgebra_eval_eq`
- `ManySortedAlgebra.MSHom`, `ManySortedAlgebra.MSHom.evalTerm_pres`, `ManySortedAlgebra.MSHom.term_pres`, `ManySortedAlgebra.instCategoryMSAlgebra`
- `ManySortedAlgebra.MSIso`, `ManySortedAlgebra.msIsoOfBijective`, `ManySortedAlgebra.MSHom.isIso_iff_bijective`, `ManySortedAlgebra.msIso_iff_bijective`, `ManySortedAlgebra.msIsoEquivCatIso`
- `ManySortedAlgebra.MSSentence.Realize`, `ManySortedAlgebra.MSSentence.realize_ex_iff_not_all_neg`, `ManySortedAlgebra.MSTheory.Models`, `ManySortedAlgebra.CondEq.HoldsIn`, `ManySortedAlgebra.CondEq.realize_toMSSentence_iff`

**Literature-linked results**

- *theorem, exact match* — Many-sorted algebras, ground term algebra, homomorphisms/isomorphisms, and Tarski satisfaction. (6 declarations; Manzano 1993; Loeckx & Mahr 1985)
- *theorem, exact match* — Homomorphism term preservation, sortwise bijectivity characterization of MS-isomorphisms, and conditional-equation realization. (4 declarations; Manzano 1993; Loeckx & Mahr 1985)

**Sources**: [Manzano 1993](https://openalex.org/W55301369), *Introduction to many-sorted logic*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Loeckx & Mahr 1985](https://doi.org/10.22028/d291-26427), *A note on the equational calculus for many-sorted algebras with possibly empty carrier sets*


### Initial Many-Sorted Algebras and Conditional-Equational Quotients

`PaperLib.ModelTheory.ManySorted.Algebra.Initial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/ManySorted/Algebra/Initial.lean) · 18 public theorems · 10 definitions · 283 lines

Initiality predicates (`MSAlgebra.IsInitialFor`, `MSAlgebra.IsInitialPoly`, `MSAlgebra.IsInitial`, `MSAlgebra.IsInitialIn`), uniqueness of initial algebras up to isomorphism in arbitrary classes, initiality of the ground term algebra `termAlgebra sig`, inductive conditional-equational congruence `EqCon E`, soundness of `EqCon E` in all models of `E`, and construction and universal property of the quotient initial algebra `initialAlgebra E = T_sig / EqCon E` under standard Lean axioms.

**Main declarations**

- `ManySortedAlgebra.MSAlgebra.IsInitialFor`, `ManySortedAlgebra.MSAlgebra.IsInitialPoly`, `ManySortedAlgebra.MSAlgebra.IsInitial`, `ManySortedAlgebra.MSAlgebra.IsInitialIn`
- `ManySortedAlgebra.msIso_of_isInitialFor`, `ManySortedAlgebra.msIso_of_isInitial`, `ManySortedAlgebra.msIso_of_isInitial'`, `ManySortedAlgebra.msIso_of_isInitialIn`
- `ManySortedAlgebra.termAlgebra.evalHom`, `ManySortedAlgebra.isInitial_termAlgebra`, `ManySortedAlgebra.isInitial_termAlgebra'`
- `ManySortedAlgebra.EqCon`, `ManySortedAlgebra.eqCon_sound`, `ManySortedAlgebra.initialAlgebra`, `ManySortedAlgebra.initialAlgebra_eval_eq`, `ManySortedAlgebra.initialAlgebra_mk_eq_iff`, `ManySortedAlgebra.initialAlgebra_models_condEq`, `ManySortedAlgebra.initialAlgebra.quotHom`, `ManySortedAlgebra.initialAlgebra.lift`, `ManySortedAlgebra.initialAlgebra.uniqueHom`, `ManySortedAlgebra.isInitial_initialAlgebra`, `ManySortedAlgebra.isInitial_initialAlgebra_empty`

**Literature-linked results**

- *theorem, exact match* — Initiality predicates, conditional-equational deduction congruence EqCon E, and quotient initial algebra. (4 declarations; Loeckx & Mahr 1985; Manzano 1993)
- *theorem, exact match* — Uniqueness up to isomorphism, initiality of the ground term algebra, soundness of equational deduction, and Goguen-Meseguer initiality of T_sig / EqCon E. (5 declarations; Loeckx & Mahr 1985; Manzano 1993)

**Sources**: [Manzano 1993](https://openalex.org/W55301369), *Introduction to many-sorted logic*; [Loeckx & Mahr 1985](https://doi.org/10.22028/d291-26427), *A note on the equational calculus for many-sorted algebras with possibly empty carrier sets*


### Many-Sorted Signature Morphisms, Model Reducts, and Satisfaction Invariance

`PaperLib.ModelTheory.ManySorted.Algebra.Morphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/ManySorted/Algebra/Morphism.lean) · 50 public theorems · 21 definitions · 647 lines

Signature morphisms (`MSASignatureHom`), category structure on `MSASignature`, variable pushforward (`PushVar`), sentence and conditional-equation translations (`mapGroundTerm`, `mapEqAtom`, `mapCondEq`, `mapSentence`), contravariant reduct functors on algebras and homomorphisms (`MSAlgebra.reduct`, `MSHom.reduct`) with identity and composition laws (`reduct_id`, `reduct_comp`), the Many-Sorted Satisfaction Lemma (`msSentence_realize_map`, `condEq_holdsIn_map`), and concrete non-degenerate witnesses over naturals and lists under standard Lean axioms.

**Main declarations**

- `ManySortedAlgebra.MSASignatureHom`, `ManySortedAlgebra.instCategoryMSASignature`
- `ManySortedAlgebra.PushVar`, `ManySortedAlgebra.MSASignatureHom.addConstants`, `ManySortedAlgebra.MSASignatureHom.mapGroundTerm`, `ManySortedAlgebra.MSASignatureHom.mapEqAtom`, `ManySortedAlgebra.MSASignatureHom.mapCondEq`, `ManySortedAlgebra.MSASignatureHom.mapSentence`
- `ManySortedAlgebra.MSAlgebra.reduct`, `ManySortedAlgebra.MSAlgebra.reduct_id`, `ManySortedAlgebra.MSAlgebra.reduct_comp`, `ManySortedAlgebra.MSHom.reduct`, `ManySortedAlgebra.msSentence_realize_map`, `ManySortedAlgebra.condEq_holdsIn_map`
- `ManySortedAlgebra.NatListSort`, `ManySortedAlgebra.NatListOp`, `ManySortedAlgebra.natListSig`, `ManySortedAlgebra.natListAlg`, `ManySortedAlgebra.natListSnocAlg`, `ManySortedAlgebra.exists_nontrivial_msIso`, `ManySortedAlgebra.succInjCondEq_holdsIn_natListAlg`, `ManySortedAlgebra.not_consCommCondEq_holdsIn_natListAlg`, `ManySortedAlgebra.exists_bijection_not_msHom`

**Literature-linked results**

- *theorem, exact match* — Many-sorted signature morphisms, contravariant algebra reducts, and sentence translation. (3 declarations; Manzano 1993; Feferman 1974)
- *theorem, exact match* — Reduct functoriality and the Many-Sorted Institution Satisfaction Lemma. (3 declarations; Manzano 1993; Feferman 1974)

**Sources**: [Manzano 1993](https://openalex.org/W55301369), *Introduction to many-sorted logic*; [Feferman 1974](https://doi.org/10.1090/pspum/025/0406772), *Applications of many-sorted interpolation theorems*


### Many-Sorted Algebraic Signatures, Argument Lists, Terms, and Sentences

`PaperLib.ModelTheory.ManySorted.Algebra.Syntax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/ManySorted/Algebra/Syntax.lean) · 60 public theorems · 26 definitions · 706 lines

Core syntactic foundations for many-sorted equational and first-order algebra under standard Lean axioms: many-sorted algebraic signatures (`MSASignature`), variable-constant extensions (`MSASignature.addConstants`), bridge to `FirstOrder.MSLanguage` (`MSASignature.toMSLanguage`), heterogeneously sorted argument lists (`ArgList`) with finite-tuple equivalence (`ArgList.equivFn`) and quotient lifting (`ArgList.quotLift`), open and ground terms (`MSTerm`, `GroundTerm`), variable relabeling and substitution (`MSTerm.relabel`, `MSTerm.subst`), equivalence with ground terms over constant extensions (`MSTerm.equivGroundAddConstants`), atomic and conditional equations (`EqAtom`, `CondEq`), and many-sorted first-order sentences (`MSSentence`) with the quantifier-free predicate (`MSSentence.IsQF`).

**Main declarations**

- `ManySortedAlgebra.MSASignature`, `ManySortedAlgebra.MSASignature.Constants`, `ManySortedAlgebra.MSASignature.TotalOp`, `ManySortedAlgebra.MSASignature.addConstants`, `ManySortedAlgebra.MSASignature.toMSLanguage`, `ManySortedAlgebra.isAlgebraic_toMSLanguage`
- `ManySortedAlgebra.ArgList`, `ManySortedAlgebra.ArgList.map`, `ManySortedAlgebra.ArgList.mapSort`, `ManySortedAlgebra.ArgList.append`, `ManySortedAlgebra.ArgList.equivFn`, `ManySortedAlgebra.ArgList.All₂`, `ManySortedAlgebra.ArgList.quotLift`
- `ManySortedAlgebra.MSTerm`, `ManySortedAlgebra.GroundTerm`, `ManySortedAlgebra.MSTerm.relabel`, `ManySortedAlgebra.MSTerm.subst`, `ManySortedAlgebra.MSTerm.equivGroundAddConstants`
- `ManySortedAlgebra.EqAtom`, `ManySortedAlgebra.CondEq`, `ManySortedAlgebra.CondEq.IsUnconditional`, `ManySortedAlgebra.MSSentence`, `ManySortedAlgebra.MSSentence.IsQF`, `ManySortedAlgebra.CondEq.toMSSentence`

**Literature-linked results**

- *theorem, exact match* — Many-sorted algebraic signatures, embedding into MSLanguage, typed argument lists, terms, and conditional equations. (6 declarations; Manzano 1993; Wang 1952)
- *theorem, exact match* — Algebraicity of MSASignature.toMSLanguage and open-to-ground constant-extension term equivalence. (2 declarations; Manzano 1993)

**Sources**: [Manzano 1993](https://openalex.org/W55301369), *Introduction to many-sorted logic*; [Wang 1952](https://doi.org/10.2307/2266241), *Logic of many-sorted theories*


### Many-Sorted Products, Congruences, and Quotient Structures

`PaperLib.ModelTheory.ManySorted.Congruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/ManySorted/Congruence.lean) · 88 public theorems · 34 definitions · 979 lines

This module develops indexed and binary Cartesian products of multi-sorted first-order structures, universal cone equivalences, diagonal strong embeddings, coordinatewise term evaluation and atomic satisfaction, the complete lattice of sort-indexed congruences, strong congruences and strong homomorphisms, constructive quotient structures (allowing empty sort carriers without choice or nonemptiness hypotheses), universal quotient factoring, and the First Isomorphism Theorem over an arbitrary sort type `S : Type w`.

**Main declarations**

- `FirstOrder.MSLanguage.MSPi`, `FirstOrder.MSLanguage.MSProd`, `FirstOrder.MSLanguage.Hom.proj`, `FirstOrder.MSLanguage.Hom.pi`, `FirstOrder.MSLanguage.Hom.piEquiv`, `FirstOrder.MSLanguage.Hom.fst`, `FirstOrder.MSLanguage.Hom.snd`, `FirstOrder.MSLanguage.Hom.prod`, `FirstOrder.MSLanguage.Hom.prodEquiv`, `FirstOrder.MSLanguage.Embedding.diagPi`, `FirstOrder.MSLanguage.Embedding.diagProd`: indexed and binary product structures, projections, universal mapping bijections, and diagonal strong embeddings.
- `FirstOrder.MSLanguage.MSTerm.realize_pi_apply`, `FirstOrder.MSLanguage.MSBoundedFormula.realize_pi_iff_of_isAtomic`, `FirstOrder.MSLanguage.MSBoundedFormula.realize_pi_iff_of_isAtomic_or_bot`: coordinatewise term evaluation and atomic bounded-formula satisfaction in Cartesian products.
- `FirstOrder.MSLanguage.MSCongruence`, `FirstOrder.MSLanguage.MSCongruence.instCompleteLattice`, `FirstOrder.MSLanguage.MSCongruence.IsStrong`, `FirstOrder.MSLanguage.MSCongruence.Quotient`, `FirstOrder.MSLanguage.MSCongruence.mkHom`, `FirstOrder.MSLanguage.MSCongruence.lift`, `FirstOrder.MSLanguage.MSCongruence.liftEquiv`: complete lattice of sort-indexed congruences, strong congruences, quotient structures, and universal quotient factoring.
- `FirstOrder.MSLanguage.Hom.IsStrong`, `FirstOrder.MSLanguage.Hom.kerCongruence`, `FirstOrder.MSLanguage.Hom.IsStrong.isStrong_kerCongruence`, `FirstOrder.MSLanguage.Hom.quotientKerEmbedding`, `FirstOrder.MSLanguage.Hom.quotientKerEquivOfSurjective`: strong homomorphisms, kernel congruences, and the First Isomorphism Theorem.

**Literature-linked results**

- *theorem, exact match* — Indexed/binary multi-sorted products, sort-indexed congruences, strong congruences, quotients, and kernel congruences. (6 declarations; Manzano 1993; Loeckx & Mahr 1985)
- *theorem, exact match* — Universal quotient factorization and the First Isomorphism Theorem for multi-sorted structures allowing empty sort carriers. (2 declarations; Manzano 1993; Loeckx & Mahr 1985)

**Sources**: [Manzano 1993](https://openalex.org/W55301369), *Introduction to many-sorted logic*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Loeckx & Mahr 1985](https://doi.org/10.22028/d291-26427), *A note on the equational calculus for many-sorted algebras with possibly empty carrier sets*


### Change of Sort Base, Hetero-Sorted Morphisms, and Syntactic Pushforward

`PaperLib.ModelTheory.ManySorted.SortMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/ManySorted/SortMap.lean) · 114 public theorems · 44 definitions · 1,207 lines

This module develops contravariant sort pullbacks of multi-sorted languages, structures, morphisms, and substructures along arbitrary sort maps `ρ : S₁ → S₂`, hetero-sorted language morphisms (`SortLHom`) and equivalences (`SortLEquiv`), covariant pushforward of variable families (`PushVar`), bound-variable contexts, terms, bounded formulas, formulas, sentences, and theories, unconditional Tarski satisfaction equivalence, pullback of elementary equivalence and elementary embeddings, and the sharp satisfiability dichotomy between injective and non-injective sort maps.

**Main declarations**

- `FirstOrder.MSLanguage.comapSort`, `FirstOrder.MSLanguage.LHom.comapSort`, `FirstOrder.MSLanguage.LEquiv.comapSort`, `FirstOrder.MSLanguage.SortLHom`, `FirstOrder.MSLanguage.SortLHom.IsSortInjective`, `FirstOrder.MSLanguage.SortLEquiv`, `FirstOrder.MSLanguage.restrictSorts`: sort pullbacks and hetero-sorted language morphisms.
- `FirstOrder.MSLanguage.MSStructure.comapSort`, `FirstOrder.MSLanguage.SortLHom.reduct`, `FirstOrder.MSLanguage.MSStructure.restrictSorts`, `FirstOrder.MSLanguage.Hom.comapSort`, `FirstOrder.MSLanguage.Embedding.comapSort`, `FirstOrder.MSLanguage.Equiv.comapSort`, `FirstOrder.MSLanguage.Substructure.comapSort`: sort pullbacks of structures, morphisms, and substructures.
- `FirstOrder.MSLanguage.PushVar`, `FirstOrder.MSLanguage.PushVar.equivVal`, `FirstOrder.MSLanguage.BVar.mapSort`, `FirstOrder.MSLanguage.BVar.mapSortValEquiv`, `FirstOrder.MSLanguage.MSTerm.mapSort`, `FirstOrder.MSLanguage.MSTerm.mapSortBound`, `FirstOrder.MSLanguage.MSBoundedFormula.mapSort`, `FirstOrder.MSLanguage.MSFormula.mapSort`, `FirstOrder.MSLanguage.MSSentence.mapSort`, `FirstOrder.MSLanguage.MSTheory.mapSort`, `FirstOrder.MSLanguage.SortLHom.onSentence`, `FirstOrder.MSLanguage.SortLHom.onTheory`: syntactic pushforward across sort maps and hetero-sorted morphisms.
- `FirstOrder.MSLanguage.MSTerm.realize_mapSort`, `FirstOrder.MSLanguage.MSBoundedFormula.realize_mapSort`, `FirstOrder.MSLanguage.MSSentence.realize_mapSort_iff`, `FirstOrder.MSLanguage.SortLHom.realize_onSentence_iff`, `FirstOrder.MSLanguage.SortLHom.models_onTheory_iff`, `FirstOrder.MSLanguage.ElementarilyEquivalent.reductSortLHom`, `FirstOrder.MSLanguage.ElementaryEmbedding.comapSort`, `FirstOrder.MSLanguage.SortLHom.reductElementaryEmbedding`, `FirstOrder.MSLanguage.MSTheory.isSatisfiable_iff_isSatisfiable_mapSort`, `FirstOrder.MSLanguage.sortCollapseTheory`, `FirstOrder.MSLanguage.exists_isSatisfiable_and_not_isSatisfiable_mapSort_of_not_injective`, `FirstOrder.MSLanguage.injective_iff_forall_isSatisfiable_mapSort`: change-of-sort satisfaction, elementary pullbacks, and the injective vs. non-injective satisfiability dichotomy.

**Literature-linked results**

- *theorem, exact match* — Sort-map pullbacks, hetero-sorted morphisms, syntactic sort pushforward, and non-injective sort-collapse witness theory. (5 declarations; Manzano 1993; Wang 1952)
- *theorem, exact match* — Unconditional satisfaction invariance under sort maps and characterization of injectivity via satisfiability preservation. (3 declarations; Manzano 1993; Wang 1952)

**Sources**: [Manzano 1993](https://openalex.org/W55301369), *Introduction to many-sorted logic*; [Wang 1952](https://doi.org/10.2307/2266241), *Logic of many-sorted theories*


### Many-Sorted Filter Reduced Products, Ultraproducts, and Łoś's Theorem

`PaperLib.ModelTheory.ManySorted.Ultraproduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/ManySorted/Ultraproduct.lean) · 71 public theorems · 21 definitions · 1,047 lines

This module develops filter reduced products, ultrapowers, unconditional sort-indexed ultraproducts, Łoś's theorem, and canonical ultrapower elementary embeddings for multi-sorted first-order structures over an arbitrary sort type `S : Type w`, allowing empty sort carriers and empty structures throughout. Whenever sort nonemptiness is fiber-uniform along `U : Ultrafilter I` (`IsUniformSortNonempty U M`)—in particular when all fibers are nonempty, and unconditionally for every ultrapower `MSUltrapower U M` regardless of empty sorts—`MSUltraproduct U M` and `MSReducedProduct (U : Filter I) M` are canonically `L`-isomorphic.

**Main declarations**

- `FirstOrder.MSLanguage.MSReducedProduct`, `FirstOrder.MSLanguage.MSUltrapower`, `FirstOrder.MSLanguage.MSUltraproduct`: filter reduced products, ultrapowers, and unconditional sort-indexed ultraproducts of multi-sorted `L`-structures (`instMSStructure`, `const`, `constHom`).
- `FirstOrder.MSLanguage.MSReducedProduct.realize_term`, `FirstOrder.MSLanguage.MSReducedProduct.realize_of_isAtomic_iff`, `FirstOrder.MSLanguage.IsUniformSortNonempty`, `FirstOrder.MSLanguage.MSUltraproduct.equivReducedProduct`, `FirstOrder.MSLanguage.MSUltraproduct.equivReducedProductOfNonempty`, `FirstOrder.MSLanguage.MSUltraproduct.equivUltrapower`: coordinate-to-germ projection, atomic preservation, fiber-uniformity with nontrivial witnesses, and canonical `L`-isomorphisms.
- `FirstOrder.MSLanguage.MSUltraproduct.realize_boundedFormula_iff`, `FirstOrder.MSLanguage.MSUltraproduct.realize_sentence_iff`, `FirstOrder.MSLanguage.MSReducedProduct.realize_boundedFormula_iff`, `FirstOrder.MSLanguage.MSReducedProduct.realize_sentence_iff`, `FirstOrder.MSLanguage.MSUltrapower.elementaryEmbedding`, `FirstOrder.MSLanguage.MSUltrapower.elementarilyEquivalent`, `FirstOrder.MSLanguage.Equiv.mapUltrapower`: unconditional and filter-germ Łoś theorems, canonical ultrapower elementary embeddings, and functoriality of ultrapowers.

**Literature-linked results**

- *theorem, exact match* — Multi-sorted reduced products, ultrapowers, sort-indexed ultraproducts allowing empty sorts, and canonical ultrapower elementary embedding. (6 declarations; Łoś 1955; Bell & Slomson 1969; Manzano 1993)
- *theorem, exact match* — Los's fundamental theorem for many-sorted ultraproducts and elementary equivalence of structures and their ultrapowers. (3 declarations; Łoś 1955; Bell & Slomson 1969; Manzano 1993)

**Sources**: [Bell & Slomson 1969](https://openalex.org/W1809048060), *Models and Ultraproducts : An Introduction*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Manzano 1993](https://openalex.org/W55301369), *Introduction to many-sorted logic*; [Łoś 1955](https://doi.org/10.1016/s0049-237x(09)70306-4), *Quelques remarques, théorèmes et problèmes sur les classes définissables d'algèbres*


### Single-Sorted Unification of Sorts: Finite-Sort Axiomatizability and Witnesses

`PaperLib.ModelTheory.ManySorted.Unification.Axiomatizability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/ManySorted/Unification/Axiomatizability.lean) · 16 public theorems · 6 definitions · 349 lines

This module formalizes the first-order axiomatization of sort-typing in `L.unifySorts` over a finite sort type `[Fintype S]`, proves single-sorted equisatisfiability between a multi-sorted theory `T` (with nonempty total carrier) and `L.sortTypingTheory ∪ T.unifySorts`, and provides positive and negative nontrivial witnesses for `IsSortTyped`.

**Main declarations**

- `FirstOrder.MSLanguage.sortDisjointSentence`, `FirstOrder.MSLanguage.sortExhaustiveSentence`, `FirstOrder.MSLanguage.relTypingSentence`, `FirstOrder.MSLanguage.funGraphTypingSentence`, `FirstOrder.MSLanguage.funGraphTotalUniqueSentence`, `FirstOrder.MSLanguage.sortTypingTheory`, `FirstOrder.MSLanguage.isSortTyped_iff_realize_sortTypingTheory`, `FirstOrder.MSLanguage.MSTheory.exists_nonempty_sigma_models_iff_isSatisfiable_unifySorts`: finite-sort first-order axiomatizability of sort-typing and single-sorted equisatisfiability.
- `FirstOrder.MSLanguage.exists_nontrivial_isSortTyped`, `FirstOrder.MSLanguage.exists_nontrivial_not_isSortTyped`: positive and negative witnesses on nontrivial sort and structure carriers.

**Literature-linked results**

- *theorem, exact match* — Sort-disjointness, sort-exhaustiveness, relation/function typing axioms, and sortTypingTheory over Fintype S. (3 declarations; Wang 1952; Manzano 1993)
- *theorem, exact match* — Equivalence of sort-typing with sortTypingTheory satisfaction and Hao Wang / Manzano many-sorted to single-sorted equisatisfiability. (2 declarations; Wang 1952; Manzano 1993; Feferman 1974)

**Sources**: [Manzano 1993](https://openalex.org/W55301369), *Introduction to many-sorted logic*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Wang 1952](https://doi.org/10.2307/2266241), *Logic of many-sorted theories*; [Feferman 1974](https://doi.org/10.1090/pspum/025/0406772), *Applications of many-sorted interpolation theorems*


### Single-Sorted Unification of Sorts: Sort-Typing and Model Recovery

`PaperLib.ModelTheory.ManySorted.Unification.Recovery` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/ManySorted/Unification/Recovery.lean) · 13 public theorems · 6 definitions · 374 lines

This module develops the semantic sort-typing characterization `IsSortTyped` for single-sorted `L.unifySorts`-structures over an arbitrary (possibly infinite) sort type `S : Type w` and arbitrary (possibly empty) carriers `W`, recovers multi-sorted `L`-structures on the sort fibers `RecoverSort L W`, proves that every unified disjoint-union structure `MSStructure.unifySorts L M` is sort-typed, constructs canonical round-trip isomorphisms `MSStructure.recoverUnifyEquiv` and `IsSortTyped.recoverUnifyEquiv`, and establishes sentence satisfaction equivalence under model recovery.

**Main declarations**

- `FirstOrder.MSLanguage.IsSortTyped`, `FirstOrder.MSLanguage.RecoverSort`, `FirstOrder.MSLanguage.IsSortTyped.sortOf`, `FirstOrder.MSLanguage.IsSortTyped.recoverMSStructure`: semantic sort-typing predicate, sort-fiber carriers, unique sort projection, and recovered multi-sorted structure.
- `FirstOrder.MSLanguage.isSortTyped_unifySorts`, `FirstOrder.MSLanguage.MSStructure.recoverUnifyEquiv`, `FirstOrder.MSLanguage.IsSortTyped.recoverUnifyEquiv`, `FirstOrder.MSLanguage.IsSortTyped.realize_recover_iff`: sort-typing of unified structures, canonical model-recovery isomorphisms, and sentence truth transfer.

**Literature-linked results**

- *theorem, exact match* — Sort-typed single-sorted structure predicate, fiber carrier recovery, and round-trip isomorphism. (4 declarations; Wang 1952; Manzano 1993)
- *theorem, exact match* — Sort-typedness of unified structures and sentence satisfaction preservation under sort recovery. (2 declarations; Wang 1952; Manzano 1993)

**Sources**: [Manzano 1993](https://openalex.org/W55301369), *Introduction to many-sorted logic*; [Wang 1952](https://doi.org/10.2307/2266241), *Logic of many-sorted theories*


### Single-Sorted Unification of Sorts: Syntax and Semantics

`PaperLib.ModelTheory.ManySorted.Unification.Syntax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/ManySorted/Unification/Syntax.lean) · 45 public theorems · 17 definitions · 728 lines

This module constructs the single-sorted relational unification of an arbitrary multi-sorted first-order language `L : MSLanguage S` over an arbitrary sort type `S : Type w` (allowing empty sort carriers and empty total carriers unconditionally): the unified language `L.unifySorts`, the disjoint-union structure `MSStructure.unifySorts L M` on `Σ s : S, M s`, the order-reversing bound-variable equivalence `BVar.sigmaEquivFinRev`, relativized translation of terms, bounded formulas, sentences, and theories, functoriality on multi-sorted embeddings and isomorphisms, and unconditional Tarski truth preservation.

**Main declarations**

- `FirstOrder.MSLanguage.UnifiedRelation`, `FirstOrder.MSLanguage.unifySorts`, `FirstOrder.MSLanguage.MSStructure.unifySorts`: single-sorted relational unified language and disjoint-union structure on `Σ s : S, M s`.
- `FirstOrder.MSLanguage.BVar.toFinRev`, `FirstOrder.MSLanguage.BVar.finRevToSigma`, `FirstOrder.MSLanguage.BVar.sigmaEquivFinRev`: order-reversing bijection `(Σ s, BVar Γ s) ≃ Fin Γ.length` aligning `BVar.cons` with `Fin.snoc`.
- `FirstOrder.MSLanguage.unifyRelTerm`, `FirstOrder.MSLanguage.unifyRelSymbol`, `FirstOrder.MSLanguage.unifyRelBoundedFormula`, `FirstOrder.MSLanguage.MSBoundedFormula.unifySorts`, `FirstOrder.MSLanguage.MSSentence.unifySorts`, `FirstOrder.MSLanguage.MSTheory.unifySorts`: relativization of multi-sorted bounded formulas, sentences, and theories.
- `FirstOrder.MSLanguage.Embedding.unifySorts`, `FirstOrder.MSLanguage.Equiv.unifySorts`, `FirstOrder.MSLanguage.MSBoundedFormula.realize_unifySorts_iff`, `FirstOrder.MSLanguage.MSSentence.realize_unifySorts_iff`, `FirstOrder.MSLanguage.MSTheory.models_unifySorts_iff`: functoriality and unconditional truth preservation.

**Literature-linked results**

- *theorem, exact match* — Unified single-sorted relational signature with sort predicates and function graphs, disjoint-union structure, and relativized translation. (4 declarations; Wang 1952; Manzano 1993)
- *theorem, exact match* — Unconditional satisfaction preservation between multi-sorted formulas/theories and their single-sorted unifications. (2 declarations; Wang 1952; Manzano 1993)

**Sources**: [Manzano 1993](https://openalex.org/W55301369), *Introduction to many-sorted logic*; [Wang 1952](https://doi.org/10.2307/2266241), *Logic of many-sorted theories*


