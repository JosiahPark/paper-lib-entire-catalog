# Universal Algebra

Area `PaperLib.ModelTheory.UniversalAlgebra` of DeepMind's PaperLib: 30 modules, 2,039 public theorems, 642 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlgebraizableLogic` | 85 | Abstract Algebraic Logic and Blok–Pigozzi Algebraizability |
| `Congruence` | 164 | Congruence Lattices, Quotient Structures, and the Four Isomorphism Theorems |
| `DeductiveSystem` | 104 | Ternary Deductive Systems, Difference Systems, and Subregular Varieties |
| `EquationalBasis` | 99 | Equational Derivability, Birkhoff Completeness, Equational Bases, and Product Absorption |
| `EquationalTheoryLattice` | 45 | The Complete Algebraic Lattice of Equational Theories |
| `FiniteBasis` | 68 | Finitely Based and Locally Finite Varieties |
| `FiniteTransfer` | 47 | Equational Transfers, Finite Witnesses, and Term Interpretations |
| `IdealDetermined` | 117 | Ideal-Determined Varieties, Ursini Terms, and Pointed Semi-Abelian Varieties |
| `Jonsson` | 25 | Locally Finite and Jónsson First-Order Structures |
| `JonssonLemma` | 21 | Jónsson's Lemma, Finite Ultraproduct Reduction, and Locally Finite Varieties |
| `LocalFiniteBasis` | 18 | Local Finiteness and Bounded-Variable Equational Bases |
| `MaltsevProduct` | 96 | Mal'tsev Products of Varieties, Replica Congruences, Term Idempotents, and Regularizations |
| `MaltsevSubdirect` | 48 | Maltsev Varieties, Congruences, Rectangularity, and Subdirect Products |
| `PlonkaSum` | 53 | Płonka Sums of Direct Systems and Partition Functions |
| `PolymorphismClone` | 30 | Polymorphism Clones, Primitive Positive Definability, and the Bodirsky–Nešetřil Theorem |
| `Product` | 107 | Direct Products, Universal Product Cones, and Reduced Products |
| `PromiseCSP/Basic` | 42 | Induced Relational Substructures, Homomorphism Compactness, and Promise Polymorphisms |
| `PromiseCSP/Minion` | 76 | Abstract Minions, Free Relational Structures, and Algebraic Solvability |
| `PromiseCSP/StandardMinions` | 45 | Standard Polymorphism Minions, Horn-3-SAT, and Level-1 Relaxations |
| `PromiseCSP/TreeDuality` | 28 | Consistency Structure, Width 1 (Tree Duality), and Homomorphism Compactness |
| `Protomodular` | 68 | Bourn–Janelidze–Roque Characterization of Protomodular Quasivarieties |
| `Quasivariety` | 128 | Quasivarieties, Varieties, Reflective Subcategories, Regularity, and Barr-Exactness |
| `SemialgebraPresentation` | 22 | Algebraic Presentations of Monads and Semialgebras |
| `Subdirect` | 99 | Monolith Congruences, Subdirect Irreducibility, and Birkhoff's Subdirect Representation Theorem |
| `TermAlgebra` | 106 | Term Algebras, Equational Theories, Fully Invariant Congruences, and Free Algebras |
| `TermEquivalence` | 51 | Semantic Equational Consequence, Subvariety Lattices, and Term Equivalence |
| `TermRetraction` | 54 | Term Retractions, Bounded-Depth Extensions, and Ideal Subdirect Decompositions |
| `TopologicalDescent` | 8 | Topological Descent in `TopModelCat`: Johnstone–Pedicchio / Gran–Rossi Theorem |
| `TopologicalModel` | 70 | Topological Models of Universal Algebras: Borceux–Clementino Regularity and Protomodularity |
| `Variety` | 115 | Class Operators H, S, P and Birkhoff's Variety Theorem |

### Abstract Algebraic Logic and Blok–Pigozzi Algebraizability

`PaperLib.ModelTheory.UniversalAlgebra.AlgebraizableLogic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/UniversalAlgebra/AlgebraizableLogic.lean) · 85 public theorems · 38 definitions · 1,427 lines

This module develops finitary structural deductive systems (`IsDeductiveClosure`, `DeductiveSystem`) built on Mathlib's `ClosureOperator (Set (L.Term ℕ))`, Hilbert-style calculi (`InferenceRule`, `HilbertPresentation`, `HilbertPresentation.Derives`), axiomatic extensions (`DeductiveSystem.axiomaticExtension`, `AxiomaticExtension`) and their complete lattice structure, algebraic semantics and equivalent algebraic semantics (`DefiningEquations`, `EquivalenceFormulas`, `IsAlgebraicSemantics`, `IsEquivalentAlgebraicSemantics`), Blok–Pigozzi algebraizability (`IsBPAlgebraizable`), the Blok–Pigozzi axiomatic-extension and dual-isomorphism theorems (`AxiomaticExtension S ≃o (Subvariety K)ᵒᵈ`), and a concrete non-degenerate instantiation via the `0`-assertional deductive system of associative unital rings (`ringZeroLogic`).

**Main declarations**

- `FirstOrder.Language.IsDeductiveClosure`, `FirstOrder.Language.DeductiveSystem`, `FirstOrder.Language.DeductiveSystem.ofEntails`, `FirstOrder.Language.DeductiveSystem.entails`, `FirstOrder.Language.DeductiveSystem.theorems`, `FirstOrder.Language.InferenceRule`, `FirstOrder.Language.HilbertPresentation`, `FirstOrder.Language.HilbertPresentation.Derives`, `FirstOrder.Language.HilbertPresentation.toDeductiveSystem`: finitary structural Tarski closure operators, syntactic inference rules, Hilbert presentations, and generated deductive systems.
- `FirstOrder.Language.substClosure`, `FirstOrder.Language.DeductiveSystem.axiomaticExtension`, `FirstOrder.Language.HilbertPresentation.addAxioms`, `FirstOrder.Language.HilbertPresentation.toDeductiveSystem_addAxioms`, `FirstOrder.Language.AxiomaticExtension`, `FirstOrder.Language.AxiomaticExtension.le_iff_theorems_subset`, `FirstOrder.Language.AxiomaticExtension.instCompleteLattice`: substitution closure, axiomatic extensions of deductive systems and Hilbert calculi, and the complete lattice `Ext(S)`.
- `FirstOrder.Language.DefiningEquations`, `FirstOrder.Language.EquivalenceFormulas`, `FirstOrder.Language.IsAlgebraicSemantics`, `FirstOrder.Language.HilbertPresentation.soundness_of_axioms_and_rules`, `FirstOrder.Language.isAlgebraicSemantics_of_quotient`, `FirstOrder.Language.IsEquivalentAlgebraicSemantics`, `FirstOrder.Language.isEquivalentAlgebraicSemantics_iff_pointwise`, `FirstOrder.Language.IsEquivalentAlgebraicSemantics.to_classS`, `FirstOrder.Language.IsBPAlgebraizable`, `FirstOrder.Language.IsEquivalentAlgebraicSemantics.isBPAlgebraizable`: defining equations, equivalence formulas, algebraic and equivalent algebraic semantics, Lindenbaum–Tarski quotient completeness, and Blok–Pigozzi algebraizability.
- `FirstOrder.Language.modOfAxioms`, `FirstOrder.Language.isEquationalVariety_modOfAxioms`, `FirstOrder.Language.axiomsOfClass`, `FirstOrder.Language.IsEquivalentAlgebraicSemantics.axiomaticExtensionOfClassS`, `FirstOrder.Language.IsEquivalentAlgebraicSemantics.axiomaticExtension`, `FirstOrder.Language.modOfAxioms_theorems_axiomaticExtension`, `FirstOrder.Language.modOfAxioms_axiomsOfClass`, `FirstOrder.Language.axiomsOfClass_modOfAxioms_theorems`, `FirstOrder.Language.IsEquivalentAlgebraicSemantics.axiomaticExtensionOrderIsoSubvariety`, `FirstOrder.Language.IsEquivalentAlgebraicSemantics.card_axiomaticExtension_eq_card_subvariety`, `FirstOrder.Language.IsEquivalentAlgebraicSemantics.card_axiomaticExtension_eq_continuum`, `FirstOrder.Language.IsBPAlgebraizable.axiomaticExtension`, `FirstOrder.Language.IsBPAlgebraizable.ofAxiomaticExtension`: the Blok–Pigozzi axiomatic extension theorem, dual order isomorphism between `AxiomaticExtension S` and `(Subvariety K)ᵒᵈ`, and induced cardinality identities.
- `FirstOrder.Language.ringZeroHilbert`, `FirstOrder.Language.ringZeroLogic`, `FirstOrder.Language.ringDefiningEquations`, `FirstOrder.Language.ringEquivalenceFormulas`, `FirstOrder.Language.isEquivalentAlgebraicSemantics_ringZeroLogic`, `FirstOrder.Language.isBPAlgebraizable_ringZeroLogic`, `FirstOrder.Language.instNontrivialAxiomaticExtensionRingZeroLogic`: non-degenerate instantiation of Blok–Pigozzi algebraizability for the `0`-assertional logic of associative unital rings.

**Literature-linked results**

- *theorem, close match* — Lindenbaum–Tarski quotient completeness, Blok–Pigozzi axiomatic extension inheritance, and the dual order isomorphism between Ext(S) and the subvariety lattice of an equivalent equational variety. (13 declarations; Blok & Pigozzi 1989)

**Sources**: [Blok & Pigozzi 1989](https://doi.org/10.1090/memo/0396), *Algebraizable logics*; [Font, Jansana & Pigozzi 2003](https://doi.org/10.1023/a:1024621922509), *A Survey of Abstract Algebraic Logic*; [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*


### Congruence Lattices, Quotient Structures, and the Four Isomorphism Theorems

`PaperLib.ModelTheory.UniversalAlgebra.Congruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/UniversalAlgebra/Congruence.lean) · 164 public theorems · 33 definitions · 1,340 lines

This module develops bundled first-order congruences `FirstOrder.Language.Congruence` (`L.Congruence M`) over an arbitrary first-order language `L`, their complete and compactly generated (algebraic) lattice structure, final quotient `L`-structures `c.Quotient`, universal quotient factorizations, the First, Second, Third, and Fourth (Lattice Correspondence) Isomorphism Theorems, alignment of strong (relation-invariant) congruences with Mathlib's `FirstOrder.Language.Prestructure` and `quotientStructure`, and domain-authentic nontriviality witnesses over `FirstOrder.Language.ring` and a unary relational language on `Fin 2`.

**Main declarations**

- `FirstOrder.Language.Congruence`: bundled `L`-congruence on `M`, with `FunLike`, `CompleteLattice`, and `IsCompactlyGenerated` instances.
- `FirstOrder.Language.Congruence.GenRel`, `FirstOrder.Language.Congruence.conGen`, `FirstOrder.Language.Congruence.giConGen`, `FirstOrder.Language.Congruence.principal`, `FirstOrder.Language.Congruence.conGenSet`: inductive congruence generation, Galois insertion, principal and set-generated congruences, directed suprema, and compact elements.
- `FirstOrder.Language.Congruence.comap`, `FirstOrder.Language.Congruence.ker`: pullback and kernel congruences along first-order homomorphisms.
- `FirstOrder.Language.Congruence.Quotient`, `FirstOrder.Language.Congruence.toQuotient`, `FirstOrder.Language.Congruence.quotMk`, `FirstOrder.Language.Congruence.lift`, `FirstOrder.Language.Congruence.liftEquiv`: final quotient `L`-structure and universal quotient factorization.
- `FirstOrder.Language.Congruence.kerLift`, `FirstOrder.Language.Congruence.kerLiftEmbedding`, `FirstOrder.Language.Congruence.quotientKerEquivRange`, `FirstOrder.Language.Congruence.quotientKerEquivOfSurjective`: First Isomorphism Theorem.
- `FirstOrder.Language.Congruence.saturate`, `FirstOrder.Language.Congruence.restrict`, `FirstOrder.Language.Congruence.secondIsoRange`, `FirstOrder.Language.Congruence.secondIso`: congruence saturation, substructure restriction, and the Second Isomorphism Theorem.
- `FirstOrder.Language.Congruence.quotCongruence`, `FirstOrder.Language.Congruence.quotientQuotientEquiv`: quotient congruence and the Third Isomorphism Theorem over arbitrary first-order languages.
- `FirstOrder.Language.Congruence.correspondence`: Fourth Isomorphism (Lattice Correspondence) Theorem `{d : L.Congruence M // c ≤ d} ≃o L.Congruence c.Quotient`.
- `FirstOrder.Language.Congruence.IsStrong`, `FirstOrder.Language.Congruence.toPrestructure`, `FirstOrder.Language.Congruence.toPrestructureOfIsAlgebraic`, `FirstOrder.Language.Congruence.instStructureQuotient_eq_quotientStructure`, `FirstOrder.Language.Congruence.quotientEquivMathlibQuotient`, `FirstOrder.Language.Prestructure.toCongruence`: strong (relation-invariant) congruences and canonical alignment with Mathlib's `FirstOrder.Language.Prestructure` and `quotientStructure`.
- `FirstOrder.Language.Congruence.intModTwoCongruence`, `FirstOrder.Language.Congruence.intModTwoCongruence_isStrong`, `FirstOrder.Language.Congruence.exists_nontrivial_congruence`, `FirstOrder.Language.Congruence.exists_not_congruence_rel`, `FirstOrder.Language.Congruence.exists_not_isStrong_congruence`: parity congruence on `ℤ` over `Language.ring` witnessing `⊥ < θ₂ < ⊤` and strength, plus a relational counterexample on `Fin 2`.

**Literature-linked results**

- *theorem, close match* — Complete and compactly generated (algebraic) lattice structure of congruences, directed suprema as set-theoretic unions, and compact elements as finitely generated congruences. (7 declarations; Burris & Sankappanavar 1981; Grätzer 2011; Birkhoff 1940)
- *theorem, close match* — Universal quotient homomorphism factorization and the First, Second, and Third Isomorphism Theorems for first-order structures and algebras. (12 declarations; Burris & Sankappanavar 1981; Bergman 2011)
- *theorem, close match* — Fourth Isomorphism (Lattice Correspondence) Theorem identifying the interval of congruences above c with the congruence lattice of M / c. (3 declarations; Burris & Sankappanavar 1981; Birkhoff 1935)

**Sources**: [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Birkhoff 1940, *Lattice Theory*; [Bergman 2011](https://openalex.org/W611585752), *Universal Algebra: Fundamentals and Selected Topics*; [Birkhoff 1935](https://doi.org/10.1017/s0305004100013463), *On the Structure of Abstract Algebras*


### Ternary Deductive Systems, Difference Systems, and Subregular Varieties

`PaperLib.ModelTheory.UniversalAlgebra.DeductiveSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/UniversalAlgebra/DeductiveSystem.lean) · 104 public theorems · 21 definitions · 1,156 lines

Ivan Chajda's universal-algebraic theory of ternary `(g, z)`-`τ`-deductive systems, compatible deductive systems, finitary `g`-difference systems, and subregular varieties over a first-order language `L : FirstOrder.Language.{u, v}`, established unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `FirstOrder.Language.deductiveRel`, `FirstOrder.Language.deductiveClass`: binary deductive relation induced by `(τ, Δ, z)` and its right sections `{b | deductiveRel τ Δ z x b}`.
- `FirstOrder.Language.IsTernaryDeductiveSystem`, `FirstOrder.Language.IsCompatibleDeductiveSystem`: Chajda's ternary `(g, z)`-`τ`-deductive systems and compatibility of `deductiveRel τ Δ z` with all fundamental operations of `L`.
- `FirstOrder.Language.deductiveClosure`, `FirstOrder.Language.deductiveClosureOperator`: least ternary `(g, z)`-`τ`-deductive system containing a generating set `X` and its closure operator.
- `FirstOrder.Language.Congruence.baseClass`, `FirstOrder.Language.Variety.IsDifferenceSystem`, `FirstOrder.Language.Variety.IsSubregularFor`: `g`-base congruence classes, finitary `g`-difference systems, and congruence subregularity of equational varieties.
- `FirstOrder.Language.congruenceOfDeductiveSystem`, `FirstOrder.Language.congruenceEquivCompatibleDeductiveSystem`: induced congruence from a compatible ternary deductive system and Chajda's order isomorphism onto congruences.
- `FirstOrder.Language.ringIdTerm`, `FirstOrder.Language.ringDiffTerm`, `FirstOrder.Language.diagZMod2Prod`, `FirstOrder.Language.boolRingIdempotentEq`, `FirstOrder.Language.boolRingVariety`, `FirstOrder.Language.boolRingDiffTerm`, `FirstOrder.Language.zmod2BoolCongruenceEquivDeductiveSystem`, `FirstOrder.Language.sharpnessTermSet`: difference systems and concrete witness constructions over `Language.ring`.

**Main results**

- `FirstOrder.Language.IsCompatibleDeductiveSystem.realize_term`, `FirstOrder.Language.IsCompatibleDeductiveSystem.realize_term_withConstants`, `FirstOrder.Language.IsTernaryDeductiveSystem.preimage`, `FirstOrder.Language.IsCompatibleDeductiveSystem.preimage`: preservation of `deductiveRel` under terms and polynomial terms, and pullback stability along `L`-homomorphisms.
- `FirstOrder.Language.IsTernaryDeductiveSystem.mem_of_deductiveRel_base`, `FirstOrder.Language.IsTernaryDeductiveSystem.mem_of_singleton_realize`, `FirstOrder.Language.IsTernaryDeductiveSystem.eq_deductiveClass`, `FirstOrder.Language.isTernaryDeductiveSystem_of_refl_trans`: base-class recovery and preorder recognition criterion for ternary deductive systems.
- `FirstOrder.Language.deductiveRel_congruenceClass_iff`, `FirstOrder.Language.isTernaryDeductiveSystem_congruenceClass`, `FirstOrder.Language.isCompatibleDeductiveSystem_congruenceClass`: congruence base classes induce `θ` and form compatible ternary deductive systems.
- `FirstOrder.Language.Variety.isSubregularFor_of_isDifferenceSystem`, `FirstOrder.Language.Variety.exists_isDifferenceSystem_of_isSubregularFor`, `FirstOrder.Language.Variety.exists_isDifferenceSystem_iff_isSubregularFor`: Chajda's characterization of subregular varieties via finitary difference systems.
- `FirstOrder.Language.IsTernaryDeductiveSystem.deductiveRel_refl`, `FirstOrder.Language.IsTernaryDeductiveSystem.deductiveRel_symm`, `FirstOrder.Language.IsTernaryDeductiveSystem.deductiveRel_trans`, `FirstOrder.Language.congruenceClass_congruenceOfDeductiveSystem`: converse equivalence theorem and base-class recovery for `congruenceOfDeductiveSystem`.
- `FirstOrder.Language.ringVariety_isDifferenceSystem`, `FirstOrder.Language.ringVariety_isSubregularFor`, `FirstOrder.Language.isTernaryDeductiveSystem_ringDiffTerm_zero_iff`, `FirstOrder.Language.boolRingVariety_isDifferenceSystem`, `FirstOrder.Language.boolRingVariety_isSubregularFor`: difference systems and subregularity for associative unital rings and Boolean rings.
- `FirstOrder.Language.isTernaryDeductiveSystem_diagZMod2Prod`, `FirstOrder.Language.not_isCompatibleDeductiveSystem_diagZMod2Prod`, `FirstOrder.Language.zmod2_models_boolRingVariety`, `FirstOrder.Language.isTernaryDeductiveSystem_sharpnessTermSet_zmod2`, `FirstOrder.Language.not_forall_term_detachment_sharpnessTermSet_zmod2`: concrete separation witnesses for operational compatibility and multi-term quantifier-scope detachment.

**Literature-linked results**

- *theorem, close match* — Chajda's characterization of subregular varieties via finitary difference systems and the order isomorphism between congruences and compatible (h, z)-τ-deductive systems. (12 declarations; Chajda 2003)

**Sources**: [Chajda 2003](https://doi.org/10.21136/mb.2003.134184), *Generalized deductive systems in subregular varieties*; [Gumm & Ursini 1984](https://doi.org/10.1007/bf01191491), *Ideals in universal algebras*; [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*


### Equational Derivability, Birkhoff Completeness, Equational Bases, and Product Absorption

`PaperLib.ModelTheory.UniversalAlgebra.EquationalBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/UniversalAlgebra/EquationalBasis.lean) · 99 public theorems · 15 definitions · 1,005 lines

Birkhoff's inductive equational calculus (`FirstOrder.Language.Derives`), Birkhoff's Equational Completeness and Compactness Theorems over arbitrary first-order languages, individual equational theories (`finEqTheory`), equational bases (`IsBasisFor`), finite and bounded-variable basability (`IsFinitelyBasedTheory`, `IsFinitelyBased`, `IsBoundedVarBased`), compactness of finite bases, the free-algebra identity `Id(F_K(ℕ)) = Id(K)`, product theory intersections, variety joins, product absorption, isomorphism/`ULift` invariance, and nontrivial positive/negative witnesses.

**Main declarations**

- `uliftLanguageStructure`, `Equiv.ulift`: universe-lifted `L`-structure and `ULift M ≃[L] M`.
- `Derives`, `Derives.sound`, `derivesCongruence`, `derives_iff_forall_modelsFinEquations`, `derives_fin_iff_forall_modelsFinEquations`, `derives_fin_iff_forall_modelsFinEquations_zero`, `Derives.exists_finset_subset`: equational calculus, completeness, and compactness.
- `finEqTheory`, `IsBasisFor`, `IsFinitelyBasedTheory`, `IsFinitelyBased`, `IsBoundedVarBased`, `IsFinitelyBasedTheory.isBoundedVarBased`, `finEqTheory_freeAlgebra_nat`, `exists_finset_isBasisFor_of_isFinitelyBased`, `isFinitelyBasedTheory_iff_exists_finset_union`: equational bases, finite basability, free-algebra theory, and finite-basis compactness.
- `finEqTheory_prod`, `finEqTheory_pi`, `classHSP_singleton_prod`, `finEqTheory_prod_eq_left_of_subset`, `isFinitelyBased_prod_iff_left_of_subset`, `isFinitelyBased_prod_iff_left_of_embedding`, `isFinitelyBased_prod_iff_left_of_surjective`, `Equiv.finEqTheory_eq`, `Equiv.isFinitelyBased_iff`, `finEqTheory_ulift`, `isFinitelyBased_ulift_iff`: product intersections, absorption, and invariance.
- `isBasisFor_commRingFinEquations`, `isFinitelyBasedTheory_commRingClass`, `not_isBasisFor_ringFinEquations_int`, `not_isBoundedVarBased_natArityCollapseTheory`, `not_isFinitelyBasedTheory_natArityCollapseTheory`: nontrivial positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Birkhoff's Equational Completeness and Compactness Theorems, equality Id(K) = Id(F_K(ℕ)), and finite-basis compactness. (12 declarations; Birkhoff 1935; Burris & Sankappanavar 1981; Tarski 1968)

**Sources**: [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [Tarski 1968](https://doi.org/10.1016/s0049-237x(08)70531-7), *Equational Logic and Equational Theories of Algebras*; [McKenzie, McNulty & Taylor 2018](https://doi.org/10.1090/chel/383.h), *Algebras, Lattices, Varieties*; [Birkhoff 1935](https://doi.org/10.1017/s0305004100013463), *On the Structure of Abstract Algebras*; [Perkins 1969](https://doi.org/10.1016/0021-8693(69)90058-1), *Bases for equational theories of semigroups*


### The Complete Algebraic Lattice of Equational Theories

`PaperLib.ModelTheory.UniversalAlgebra.EquationalTheoryLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/UniversalAlgebra/EquationalTheoryLattice.lean) · 45 public theorems · 7 definitions · 647 lines

Syntactically closed finitary equational theories (`FirstOrder.Language.EqTheory L`) over an arbitrary first-order language `L : Language.{u, v}`, their Galois insertion with `Set L.FinEquation`, their complete algebraic lattice structure with compact top element, and the interval lattice of equational extensions `FirstOrder.Language.EqTheoryExt T` above a fixed equational theory `T`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `FirstOrder.Language.EqTheory`: syntactically closed finitary equational theories over `L`.
- `FirstOrder.Language.EqTheory.closure`: equational closure operator on `Set L.FinEquation`.
- `FirstOrder.Language.EqTheory.gi`: Galois insertion between `EqTheory.closure` and coercion `EqTheory L → Set L.FinEquation`.
- `FirstOrder.Language.EqTheory.collapseEquation`: canonical two-variable collapsing equation `x₀ ≈ x₁`.
- `FirstOrder.Language.EqTheoryExt`: lattice of equational extensions `Θ ≥ T` above a fixed equational theory `T`, together with its order isomorphism `EqTheoryExt.orderIsoIci` onto `Set.Ici T`.

**Main results**

- `FirstOrder.Language.EqTheory.derives_iff_mem`, `FirstOrder.Language.EqTheory.closure_le`, `FirstOrder.Language.EqTheory.instCompleteLattice`, `FirstOrder.Language.EqTheory.sSup_eq_closure_biUnion`, `FirstOrder.Language.EqTheory.iSup_eq_closure_iUnion`, `FirstOrder.Language.EqTheory.sup_eq_closure_union`: complete lattice structure on `EqTheory L` with intersection meets and closure-of-union joins.
- `FirstOrder.Language.EqTheory.derives_compact`, `FirstOrder.Language.EqTheory.isCompactElement_closure_of_finite`, `FirstOrder.Language.EqTheory.top_eq_closure_collapseEquation`, `FirstOrder.Language.EqTheory.isCompactElement_top`, `FirstOrder.Language.EqTheory.instIsCompactlyGenerated`: finitary compactness of derivability, compactness of finitely generated theories and of `⊤`, and compactly generated (algebraic) complete lattice structure.
- `FirstOrder.Language.EqTheoryExt.instCompleteLattice`, `FirstOrder.Language.EqTheoryExt.val_sSup_of_nonempty`, `FirstOrder.Language.EqTheoryExt.isCompactElement_sup_left`, `FirstOrder.Language.EqTheoryExt.isCompactElement_top`, `FirstOrder.Language.EqTheoryExt.instIsCompactlyGenerated`: complete algebraic lattice structure and compactness of `⊤` in every extension lattice `EqTheoryExt T`.
- `FirstOrder.Language.exists_eqTheoryExt_iso_punit`, `FirstOrder.Language.exists_eqTheoryExt_iso_bool`, `FirstOrder.Language.not_isCompactElement_top_set_nat`, `FirstOrder.Language.not_exists_eqTheoryExt_iso_set_nat`: base-case realizations over the empty algebraic language and compactness sharpness via `Set ℕ`.

**Literature-linked results**

- *theorem, close match* — Tarski's theorem that EqTh(L) and every extension lattice Ext(T) form complete algebraic lattices with compact top element generated by x₀ ≈ x₁, precluding isomorphism with Set ℕ. (13 declarations; Tarski 1968; Burris & Sankappanavar 1981; Grätzer 2011; McKenzie, McNulty & Taylor 2018)

**Sources**: [Tarski 1968](https://doi.org/10.1016/s0049-237x(08)70531-7), *Equational Logic and Equational Theories of Algebras*; [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [McKenzie, McNulty & Taylor 2018](https://doi.org/10.1090/chel/383.h), *Algebras, Lattices, Varieties*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*


### Finitely Based and Locally Finite Varieties

`PaperLib.ModelTheory.UniversalAlgebra.FiniteBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/UniversalAlgebra/FiniteBasis.lean) · 68 public theorems · 9 definitions · 986 lines

This module develops finitely based equational classes (`IsFinitelyBasedClass`), finitely generated and `n`-generated `L`-structures (`IsFinitelyGenerated`, `IsGeneratedByCardLe`), `n`-variable truncations of equational theories (`finEquationsLe`), the local nonfinite-basability criterion via `n`-generated substructures, locally finite varieties (`IsLocallyFiniteClass`, bridged to structure-level `IsLocallyFinite`), subdirect reduction of locally finite varieties to their finite subdirectly irreducible members, finite basability from finite-variable axiomatization inside a finitely based locally finite ambient variety, and concrete positive and negative separation witnesses over `FirstOrder.Language.ring`.

**Main declarations**

- `FirstOrder.Language.IsFinitelyBasedClass`: predicate asserting that a class `K` of bundled `L`-structures is cut out by a finite set of finitary `L`-equations, together with its basic closure API (`isFinitelyBasedClass_iff_exists_finset`, `IsFinitelyBasedClass.isEquationalVariety`, `isFinitelyBasedClass_univ`, `isFinitelyBasedClass_inter`).
- `FirstOrder.Language.IsFinitelyGenerated`, `FirstOrder.Language.IsGeneratedByCardLe`: finitely generated and at-most-`n`-generated `L`-structures, equivalence invariance, surjective pushforward, closure-generation lemmas (`Substructure.isGeneratedByCardLe_closure_finset`, `Substructure.isGeneratedByCardLe_closure_range`), and `Term.evalHom` range characterization (`Substructure.mem_closure_range_iff_exists_term_realize`).
- `FirstOrder.Language.finEquationsLe`, `FirstOrder.Language.mem_modelsFinEquations_finEquationsLe_iff_forall_substructure`, `FirstOrder.Language.not_isFinitelyBasedClass_of_forall_generated_mem`: `n`-variable restriction of a set of finitary equations, exact characterization of `Mod(Id_n(K))` via `n`-generated substructures, and the local criterion for nonfinite basability.
- `FirstOrder.Language.IsLocallyFiniteClass`, `FirstOrder.Language.isLocallyFiniteClass_iff_forall_isLocallyFinite`, `FirstOrder.Language.isLocallyFiniteClass_iff_forall_isFinitelyGenerated_finite`, `FirstOrder.Language.subset_of_forall_finite_si_mem`, `FirstOrder.Language.isFinitelyBasedClass_of_isLocallyFiniteClass_finEquationsLe`: locally finite classes, reduction of variety inclusion to finite subdirectly irreducible members, and finite basability from a finite-variable equational characterization inside a finitely based locally finite variety.
- `FirstOrder.Language.booleanRingClass`, `FirstOrder.Language.isFinitelyBasedClass_ringClass`, `FirstOrder.Language.isFinitelyBasedClass_commRingClass`, `FirstOrder.Language.not_isFinitelyBasedClass_nontrivialRingClass`, `FirstOrder.Language.isLocallyFiniteClass_booleanRingClass`, `FirstOrder.Language.not_isLocallyFiniteClass_commRingClass`: domain-authentic positive and negative separation witnesses over `FirstOrder.Language.ring`.

**Literature-linked results**

- *theorem, close match* — Characterization of models of n-variable identities via n-generated substructures and the local substructure criterion refuting finite basability. (3 declarations; Birkhoff 1935; Perkins 1969; McKenzie, McNulty & Taylor 2018)
- *theorem, close match* — Subdirect reduction of variety inclusion to finite subdirectly irreducible algebras in locally finite varieties and finite basability from finite-variable axiomatization inside a finitely based locally finite variety. (6 declarations; Burris & Sankappanavar 1981; Baker 1977; Birkhoff 1944)

**Sources**: [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [McKenzie, McNulty & Taylor 2018](https://doi.org/10.1090/chel/383.h), *Algebras, Lattices, Varieties*; [Bergman 2011](https://openalex.org/W611585752), *Universal Algebra: Fundamentals and Selected Topics*; [Birkhoff 1935](https://doi.org/10.1017/s0305004100013463), *On the Structure of Abstract Algebras*; [Perkins 1969](https://doi.org/10.1016/0021-8693(69)90058-1), *Bases for equational theories of semigroups*; [Baker 1977](https://doi.org/10.1016/0001-8708(77)90056-1), *Finite equational bases for finite algebras in a congruence-distributive equational class*; [Birkhoff 1944](https://doi.org/10.1090/s0002-9904-1944-08235-9), *Subdirect unions in universal algebra*


### Equational Transfers, Finite Witnesses, and Term Interpretations

`PaperLib.ModelTheory.UniversalAlgebra.FiniteTransfer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/UniversalAlgebra/FiniteTransfer.lean) · 47 public theorems · 17 definitions · 1,142 lines

Universal-algebraic transfer theorems for equational theories, generated varieties, and finite basability over first-order languages:

1. **Separating families of homomorphisms**: mutual separating families induce identical finitary equational theories (`finEqTheory_eq_of_separating`) and identical generated varieties (`classHSP_singleton_eq_of_separating`, `classHSP_singleton_eq_of_separating_ulift`); a separating family of surjective homomorphisms decomposes `Id(A) = ⋂ i, Id(Q i)` and `HSP(A) = HSP({Q i})` (`finEqTheory_eq_iInter_of_separating`, `classHSP_singleton_eq_of_separating_surj`, `classHSP_singleton_eq_of_separating_surj_ulift`).
2. **Finite membership criterion**: the `k`-generated substructure `freeGenProd L C k` of the product over all `k`-tuples in a family `C`, its explicit evaluation homomorphism `evalHom_freeGenProd`, and the equivalence `mem_classHSP_iff_eval_wellDefined`.
3. **Finite witnesses for variety membership**: closure of a tabulated subuniverse of a power `I → B` equipped with a compatible surjection onto `A` yields `Id(B) ⊆ Id(A)` (`finEqTheory_subset_of_finite_witness`), `A ∈ HSP(B)` (`mem_classHSP_of_finite_witness`), and identification with the `k`-generated free subalgebra (`range_eq_freeGenProd_of_finite_witness`).
4. **Mutual term interpretations and binary term expansions**: syntactic term translation `Term.translate`, equation translation `FinEquation.translate`, derivation transfer `Derives.translate`, finite-basis transfer across mutual term interpretations (`isFinitelyBased_of_term_interpretation`, `isFinitelyBased_iff_of_mutual_interpretations`), and term-definable expansions in the two-binary-operation language `twoBinLanguage` (`isFinitelyBased_of_twoBin_left_term`, `isFinitelyBased_of_twoBin_right_term`).
5. **Absorbing constant binary operations**: expanding a finitely based binary algebra by an absorbing constant binary operation preserves finite basability (`isFinitelyBased_of_absorbing_const_binOp`).
6. **Domain-authentic witnesses**: positive separating and absorbing-constant witnesses on `BoolAnd`, and a negative non-separating surjective homomorphism counterexample.

**Main declarations**

- `FirstOrder.Language.finEqTheory_eq_of_separating`, `FirstOrder.Language.classHSP_singleton_eq_of_separating`, `FirstOrder.Language.classHSP_singleton_eq_of_separating_ulift`, `FirstOrder.Language.finEqTheory_eq_iInter_of_separating`, `FirstOrder.Language.classHSP_singleton_eq_of_separating_surj`, `FirstOrder.Language.classHSP_singleton_eq_of_separating_surj_ulift`: separating families of homomorphisms.
- `FirstOrder.Language.FinTupleIdx`, `FirstOrder.Language.projTuple`, `FirstOrder.Language.freeGenProd`, `FirstOrder.Language.evalHom_freeGenProd`, `FirstOrder.Language.evalHom_freeGenProd_surjective`, `FirstOrder.Language.mem_classHSP_iff_eval_wellDefined`: finite membership criterion.
- `FirstOrder.Language.finEqTheory_subset_of_finite_witness`, `FirstOrder.Language.mem_classHSP_of_finite_witness`, `FirstOrder.Language.range_eq_freeGenProd_of_finite_witness`: finite witnesses for variety membership.
- `FirstOrder.Language.Term.translate`, `FirstOrder.Language.FinEquation.translate`, `FirstOrder.Language.Derives.translate`, `FirstOrder.Language.isFinitelyBased_of_term_interpretation`, `FirstOrder.Language.isFinitelyBased_iff_of_mutual_interpretations`, `FirstOrder.Language.TwoBinOpFunc`, `FirstOrder.Language.twoBinLanguage`, `FirstOrder.Language.twoBinLeftOp`, `FirstOrder.Language.twoBinRightOp`, `FirstOrder.Language.leftOpTerm`, `FirstOrder.Language.rightOpTerm`, `FirstOrder.Language.twoBinLeftStructure`, `FirstOrder.Language.twoBinRightStructure`, `FirstOrder.Language.isFinitelyBased_of_twoBin_left_term`, `FirstOrder.Language.isFinitelyBased_of_twoBin_right_term`: mutual term interpretations and two-binary-operation term expansions.
- `FirstOrder.Language.isFinitelyBased_of_absorbing_const_binOp`: finite basability under adjoining an absorbing constant binary operation.
- `FirstOrder.Language.finEqTheory_boolAnd_eq_prod`, `FirstOrder.Language.boolAndAbsorbingStructure`, `FirstOrder.Language.isFinitelyBased_boolAnd_absorbing_const`, `FirstOrder.Language.exists_surjective_hom_finEqTheory_ne`: positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Equational and HSP invariance under separating homomorphism families, characterization of variety membership via evaluation on the k-generated free subalgebra of a tuple-indexed product, and tabulated finite witnesses. (8 declarations; Birkhoff 1935; Burris & Sankappanavar 1981)
- *theorem, close match* — Transfer of finite equational basability across mutual term interpretations, term-definable binary expansions, and adjoining a two-sided absorbing constant binary operation. (7 declarations; McKenzie, McNulty & Taylor 2018; Lyndon 1951; Perkins 1969)

**Sources**: [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [McKenzie, McNulty & Taylor 2018](https://doi.org/10.1090/chel/383.h), *Algebras, Lattices, Varieties*; [Bergman 2011](https://openalex.org/W611585752), *Universal Algebra: Fundamentals and Selected Topics*; [Birkhoff 1935](https://doi.org/10.1017/s0305004100013463), *On the Structure of Abstract Algebras*; [Lyndon 1951](https://doi.org/10.1090/s0002-9947-1951-0044470-3), *Identities in Two-Valued Calculi*; [Perkins 1969](https://doi.org/10.1016/0021-8693(69)90058-1), *Bases for equational theories of semigroups*


### Ideal-Determined Varieties, Ursini Terms, and Pointed Semi-Abelian Varieties

`PaperLib.ModelTheory.UniversalAlgebra.IdealDetermined` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/UniversalAlgebra/IdealDetermined.lean) · 117 public theorems · 38 definitions · 1,261 lines

Universal-algebraic theory of `0`-ideal terms, `0`-ideals, ideal-determined (BIT) varieties, syntactic Ursini (`0`-coherent / BIT speciale) terms, pointed varieties, and the Bourn–Janelidze characterization of semi-abelian varieties over a first-order language `L : Language.{u, v}`, established unconditionally under standard Lean axioms.

**Main definitions**

- `FirstOrder.Language.closedEval`: realization of a closed `L`-term in an `L`-structure.
- `FirstOrder.Language.SplitTerm`: partitioned term `t(x₁, …, xₘ; y₁, …, yₙ)` separating parameter variables from ideal variables, with `IsIdealTermIn` and `ClosedSet`.
- `FirstOrder.Language.Variety.IsIdealTerm`, `FirstOrder.Language.Variety.IsZeroIdeal`, `FirstOrder.Language.Variety.DeterminesIdeals`: `0`-ideal terms, `0`-ideals, and ideal-determining term sets of an equational variety.
- `FirstOrder.Language.Congruence.kerClass`, `FirstOrder.Language.Variety.IsIdealDetermined`: congruence `0`-kernel classes and ideal-determined varieties.
- `FirstOrder.Language.UrsiniTerms`, `FirstOrder.Language.SatisfiesUrsiniTerms`, `FirstOrder.Language.Variety.HasUrsiniTerms`: syntactic Ursini (`0`-coherent) terms and their satisfaction.
- `FirstOrder.Language.Variety.IsPointed`, `FirstOrder.Language.Variety.IsNormalSubalgebra`: pointed varieties and normal subalgebras (congruence kernels).
- `FirstOrder.Language.ringUrsiniTerms`, `FirstOrder.Language.groupVariety`, `FirstOrder.Language.groupUrsiniTerms`: concrete Ursini terms for unital rings and groups.

**Main results**

- `FirstOrder.Language.Variety.IsIdealDetermined.congruenceOrderIso`: Gumm–Ursini order isomorphism between congruences and `0`-ideals in any ideal-determined variety.
- `FirstOrder.Language.SatisfiesUrsiniTerms.isBournProtomodular`, `FirstOrder.Language.UrsiniTerms.idealCongruence`, `FirstOrder.Language.SatisfiesUrsiniTerms.isIdealDetermined`: Bourn-protomodular bridge, explicit congruence construction from a `0`-ideal, and Ursini's ideal-determinedness theorem.
- `FirstOrder.Language.Variety.hasZeroObject_iff_exists_isPointed`, `FirstOrder.Language.Variety.exists_isSemiAbelian_iff`: zero-object and Bourn–Janelidze semi-abelian characterization of pointed varieties admitting Ursini terms.
- `FirstOrder.Language.ringVariety_isIdealDetermined`, `FirstOrder.Language.not_exists_isSemiAbelian_ringVariety`, `FirstOrder.Language.groupVariety_isIdealDetermined`, `FirstOrder.Language.groupVariety_isSemiAbelian`: separation witnesses showing associative unital rings are ideal-determined without being semi-abelian, whereas groups are both ideal-determined and semi-abelian.

**Literature-linked results**

- *theorem, close match* — Gumm–Ursini congruence-to-ideal lattice isomorphism, induced congruence characterization on 0-ideals, Ursini's ideal-determinedness theorem, and translation between Bourn and Ursini terms. (8 declarations; Ursini 1972; Gumm & Ursini 1984; Borceux & Bourn 2004)
- *theorem, close match* — Bourn–Janelidze syntactic characterization of semi-abelian varieties as pointed varieties admitting Ursini/Bourn terms, separating groups (semi-abelian) from unital rings (ideal-determined but non-pointed). (7 declarations; Janelidze, Márki & Tholen 2002; Bourn & Janelidze 2003; Borceux & Bourn 2004)

**Sources**: [Gumm & Ursini 1984](https://doi.org/10.1007/bf01191491), *Ideals in universal algebras*; [Borceux & Bourn 2004](https://doi.org/10.1007/978-1-4020-1962-3), *Mal'cev, Protomodular, Homological and Semi-Abelian Categories*; [Janelidze, Márki & Tholen 2002](https://doi.org/10.1016/s0022-4049(01)00103-7), *Semi-abelian categories*; [Ursini 1972](https://openalex.org/W7024872799), *Sulle varieta di algebre con una buona teoria degli ideali*; [Bourn & Janelidze 2003](https://doi.org/10.70930/tac/1w5r7rpd), *Characterization of protomodular varieties of universal algebras*


### Locally Finite and Jónsson First-Order Structures

`PaperLib.ModelTheory.UniversalAlgebra.Jonsson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/UniversalAlgebra/Jonsson.lean) · 25 public theorems · 11 definitions · 823 lines

This module develops locally finite first-order structures (`FirstOrder.Language.IsLocallyFinite`) and Jónsson structures (`FirstOrder.Language.IsJonsson`) on Mathlib's canonical `FirstOrder.Language.Structure` and `FirstOrder.Language.Substructure` API, proves that every substructure lattice `L.Substructure A` is compactly generated (algebraic) with compact elements characterized by finite generation (and by finiteness under local finiteness), and gives a construction under standard Lean axioms of a locally finite Jónsson algebra of cardinality $\aleph_1$ in a finite (hence countable) finitary signature with a named constant (`FirstOrder.Language.exists_locallyFinite_jonsson_aleph_one`).

**Main declarations**

- `FirstOrder.Language.IsLocallyFinite`: mixin class asserting that every finite subset generates a finite substructure, with unfolding characterization `FirstOrder.Language.isLocallyFinite_iff`, countability of countably generated substructures (`FirstOrder.Language.IsLocallyFinite.countable_closure`), and `[Nontrivial]` positive and negative witnesses.
- `FirstOrder.Language.Substructure.instIsCompactlyGenerated`, `FirstOrder.Language.Substructure.isCompactElement_iff_fg`, `FirstOrder.Language.Substructure.isCompactElement_iff_finite`, `FirstOrder.Language.Substructure.wayBelow_iff_le_and_finite`: algebraicity of `L.Substructure A` and finite characterization of compact and way-below elements under local finiteness.
- `FirstOrder.Language.IsJonsson`: mixin class asserting that an infinite structure has no proper substructure of the same cardinality, with unfolding characterization `FirstOrder.Language.isJonsson_iff` and `[Nontrivial]` positive and negative witnesses.
- `FirstOrder.Language.jonssonLanguage`, `FirstOrder.Language.JonssonOmegaOne`: the finite finitary signature (one constant and one ternary operation) and concrete locally finite Jónsson structure on `((Cardinal.aleph 1).ord).ToType` of cardinality `ℵ₁`.
- `FirstOrder.Language.exists_locallyFinite_jonsson_aleph_one`: existence of a locally finite Jónsson structure of cardinality `ℵ₁` in a countable finitary signature with a named constant.

**Literature-linked results**

- *theorem, close match* — Every substructure lattice L.Substructure A is compactly generated (algebraic) with finitely generated substructures as compact elements, coinciding with finite substructures when A is locally finite. (8 declarations; Burris & Sankappanavar 1981; Grätzer 2011)
- *theorem, close match* — Existence in ZFC of a locally finite Jónsson algebra of cardinality ℵ₁ in a finite signature, constructed on ω₁ via countable initial-segment injections into ℕ (classical Erdős–Hajnal theorem). (7 declarations; Shelah 1978; Shelah 1980; Todorcevic 1987)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Shelah 1978](https://doi.org/10.1007/bf02760829), *Jonsson algebras in successor cardinals*; [Shelah 1980](https://doi.org/10.1016/s0049-237x(08)71346-6), *On a Problem of Kurosh, Jonsson Groups, and Applications*; [Todorcevic 1987](https://doi.org/10.1007/bf02392561), *Partitioning pairs of countable ordinals*


### Jónsson's Lemma, Finite Ultraproduct Reduction, and Locally Finite Varieties

`PaperLib.ModelTheory.UniversalAlgebra.JonssonLemma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/UniversalAlgebra/JonssonLemma.lean) · 21 public theorems · 11 definitions · 949 lines

This module develops the ultraproduct class operator `classPu'`, finite ultraproduct reduction, Jónsson's Lemma for congruence-distributive varieties, Birkhoff's cardinality bound on finitely generated free algebras in finite-algebra varieties, local finiteness of varieties generated by finitely many finite algebras, and positive/negative separation witnesses:

- **Ultraproduct closure (`FirstOrder.Language.classPu'`) and finite ultraproduct reduction**: `classPu'` closes a class `K` of bundled `L`-structures under isomorphic copies of ultraproducts `(u : Filter ι).Product (fun i ↦ A i)`. When `K` is finite and consists of finite structures, every member of `classPu' K` embeds into a member of `K` (and is isomorphic to one when `L` is algebraic or the ultraproduct is nonempty), collapsing `classH (classS (classPu' K))` to `classH (classS K)`.
- **Jónsson's Lemma (`FirstOrder.Language.jonsson_lemma_finite`)**: If `L` is algebraic, `K` is finite with every `A ∈ K` finite, and `classHSP K` is congruence-distributive, then every subdirectly irreducible `L`-structure `B ∈ classHSP K` lies in `classH (classS K)` (via the general ultraproduct reduction to `classH (classS (classPu' K))`).
- **Birkhoff's free-algebra bound and local finiteness**: For finite `A` and finite `α`, `FreeAlgebra {Bundled.of A} α` has cardinality at most `|A| ^ (|A| ^ |α|)`; furthermore `FreeAlgebra (classHSP K) α ≃[L] FreeAlgebra K α`, and `classHSP K` is locally finite whenever `K` is finite and every `A ∈ K` is finite.
- **Non-vacuity and sharpness witnesses**: Over `latLanguage`, `classHSP {Bundled.of BoolLat}` is congruence-distributive and locally finite, and its subdirectly irreducible members are precisely the isomorphic copies of `BoolLat`. Over `binLanguage`, `BoolXor × BoolXor` witnesses failure of congruence distributivity in `classHSP {Bundled.of BoolXor}`. Over `unarySuccLanguage`, a two-element involution produces a three-element subdirectly irreducible quotient in `classHSP {A} \ classH (classS {A})`, showing congruence distributivity cannot be omitted from Jónsson's Lemma.

**Main definitions**

- `FirstOrder.Language.classPu'`: ultraproduct closure operator on `Set (Bundled.{w} L.Structure)`.
- `FirstOrder.Language.FreeAlgebra.classHSPEquiv`: canonical `L`-isomorphism between `FreeAlgebra (classHSP K) α` and `FreeAlgebra K α`.

**Main results**

- `FirstOrder.Language.mem_classPu_iff'`, `FirstOrder.Language.classPu_empty`, `FirstOrder.Language.exists_equiv_of_mem_classPu_of_finite_of_nonempty`, `FirstOrder.Language.exists_equiv_of_mem_classPu_of_finite`, `FirstOrder.Language.classPu_subset_classH_of_finite`, `FirstOrder.Language.classPu_subset_classS_of_finite`, `FirstOrder.Language.classH_classS_classPu_subset_of_finite`: membership characterization, empty class law, and finite ultraproduct reduction.
- `FirstOrder.Language.jonsson_lemma_finite`: Jónsson's Lemma for finitely generated congruence-distributive varieties.
- `FirstOrder.Language.FreeAlgebra.card_le_of_finite`, `FirstOrder.Language.FreeAlgebra.finite_of_finite`, `FirstOrder.Language.equationalCongruence_classHSP`, `FirstOrder.Language.FreeAlgebra.classHSPEquiv_quotMk`, `FirstOrder.Language.FreeAlgebra.classHSPEquiv_symm_quotMk`, `FirstOrder.Language.isLocallyFiniteClass_classHSP_of_finite'`: Birkhoff's cardinality bound, equational congruence invariance under `classHSP`, and local finiteness of varieties generated by finitely many finite structures.
- `FirstOrder.Language.isLocallyFiniteClass_classHSP_boolLat`, `FirstOrder.Language.boolLat_isSimpleStructure`, `FirstOrder.Language.boolLat_isSubdirectlyIrreducible`, `FirstOrder.Language.equiv_boolLat_of_mem_classHSP_of_isSubdirectlyIrreducible`, `FirstOrder.Language.jonsson_not_isCongruenceDistributiveClass_classHSP_boolXor`, `FirstOrder.Language.exists_mem_classHSP_boolXor_not_isCongruenceDistributive`, `FirstOrder.Language.exists_not_mem_classH_classS_of_not_isCongruenceDistributive`: positive Boolean-lattice characterization and negative sharpness witnesses.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*


### Local Finiteness and Bounded-Variable Equational Bases

`PaperLib.ModelTheory.UniversalAlgebra.LocalFiniteBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/UniversalAlgebra/LocalFiniteBasis.lean) · 18 public theorems · 5 definitions · 744 lines

This module connects local finiteness, `HSP` generation from finite structures, bounded-variable equational basability, and finite equational basability over finite algebraic signatures.

**Main results**

- **Local finiteness of `HSP` classes**:
- `FirstOrder.Language.finite_freeAlgebra_of_card_le`: finiteness of finitely generated relatively free algebras for uniformly cardinality-bounded classes of finite algebras.
- `FirstOrder.Language.isLocallyFiniteClass_classHSP_of_card_le`, `FirstOrder.Language.isLocallyFiniteClass_classHSP_of_finite`, `FirstOrder.Language.isLocallyFiniteClass_classHSP_singleton`: local finiteness of `classHSP K` for bounded finite classes, finite classes of finite structures, and singletons.
- **Distinct-variable characterization of bounded-variable basability**:
- `FirstOrder.Language.exists_bounded_var_equiderivable_of_varFinset_card_le`: variable-count compression of finitary equation sets via `Term.varFinset`.
- `FirstOrder.Language.isBoundedVarBased_iff_varFinset_card_le`, `FirstOrder.Language.isBoundedVarBased_finEquationalTheory_iff_varFinset_card_le`: equivalence between bounded-arity bases and bases with bounded distinct-variable count.
- **Finite basability vs. bounded-variable basability in locally finite varieties**:
- `FirstOrder.Language.IsEquationalVariety.isFinitelyBasedClass_iff_isFinitelyBasedTheory`: equivalence of class-level and theory-level finite basability for equational varieties.
- `FirstOrder.Language.IsLocallyFiniteClass.isFinitelyBasedTheory_iff_isBoundedVarBased`, `FirstOrder.Language.isFinitelyBasedClass_iff_isBoundedVarBased`, `FirstOrder.Language.isFinitelyBasedClass_classHSP_of_card_le_iff_isBoundedVarBased`: a locally finite variety of finite algebraic signature is finitely based iff its equational theory is bounded-variable based.
- **Examples and sharpness of hypotheses**:
- `FirstOrder.Language.isBoundedVarBased_finEquationalTheory_booleanRingClass`, `FirstOrder.Language.exists_isLocallyFiniteClass_isBoundedVarBased_nontrivial`, `FirstOrder.Language.isLocallyFiniteClass_classHSP_zMod2`, `FirstOrder.Language.isLocallyFiniteClass_modelsFinEquations_natArityCollapse`, `FirstOrder.Language.exists_isLocallyFiniteClass_isBoundedVarBased_not_isFinitelyBasedTheory`, `FirstOrder.Language.exists_finite_sig_isBoundedVarBased_not_isFinitelyBasedTheory`, `FirstOrder.Language.exists_varFinset_card_le_not_isBoundedVarBased`.

**Literature-linked results**

- *theorem, close match* — Birkhoff's finiteness bound on finitely generated free algebras and local finiteness of varieties generated by a finite algebra or a uniformly cardinality-bounded class of finite algebras. (4 declarations; Birkhoff 1935; Burris & Sankappanavar 1981)
- *theorem, close match* — Distinct-variable characterization of bounded-variable basability and equivalence between finite basability and bounded-variable basability for locally finite varieties of finite algebraic signature. (7 declarations; McKenzie, McNulty & Taylor 2018; Lyndon 1954; Baker 1977)

**Sources**: [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [McKenzie, McNulty & Taylor 2018](https://doi.org/10.1090/chel/383.h), *Algebras, Lattices, Varieties*; [Bergman 2011](https://openalex.org/W611585752), *Universal Algebra: Fundamentals and Selected Topics*; [Birkhoff 1935](https://doi.org/10.1017/s0305004100013463), *On the Structure of Abstract Algebras*; [Lyndon 1954](https://doi.org/10.1090/s0002-9939-1954-0060482-6), *Identities in Finite Algebras*; [Baker 1977](https://doi.org/10.1016/0001-8708(77)90056-1), *Finite equational bases for finite algebras in a congruence-distributive equational class*


### Mal'tsev Products of Varieties, Replica Congruences, Term Idempotents, and Regularizations

`PaperLib.ModelTheory.UniversalAlgebra.MaltsevProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/UniversalAlgebra/MaltsevProduct.lean) · 96 public theorems · 16 definitions · 1,177 lines

This module develops foundational universal-algebraic machinery for Mal'tsev products of equational varieties over an arbitrary first-order language `L : Language.{u, v}`:

- **Equational entailment and variety nontriviality**: syntactic derivability `Variety.Entails`, equational model classes `Variety.modelClass`, and nontriviality `Variety.IsNontrivial` characterized via non-equivalence of two variables.
- **Idempotent elements, replica congruences, and Mal'tsev products**: `IsIdempotentElem`, equivalence between congruence classes being subuniverses and quotient idempotence, the `W`-replica congruence `Variety.replicaCong W A`, the Mal'tsev product `Variety.maltsevProduct`, Mal'tsev's congruence characterization, closure under `classS` and `classP`, and Birkhoff reduction of varietyhood to `classH`-closure (`isEquationalVariety_maltsevProduct_iff_classH`).
- **Term idempotents, constant terms, and regularizations**: `Variety.IsIdempotent`, `Variety.IsTermIdempotent`, `Variety.IsConstantTerm`, `IsRegularEquation`, `IsPlural`, `Variety.IsRegular`, `Variety.IsStronglyIrregular`, the $\tau$-semilattice variety `Variety.tauSemilattice`, and Płonka regularization `Variety.regularization`.
- **Separation and non-vacuity witnesses**: explicit models over `binLanguage` separating regularity, strong irregularity, idempotence, and nontriviality.

**Main declarations**

- `FirstOrder.Language.Variety.Entails`, `FirstOrder.Language.Variety.modelClass`, `FirstOrder.Language.Variety.IsNontrivial`.
- `FirstOrder.Language.IsIdempotentElem`, `FirstOrder.Language.Variety.replicaCong`, `FirstOrder.Language.Variety.maltsevProduct`, `FirstOrder.Language.Variety.mem_maltsevProduct_iff_exists_congruence`, `FirstOrder.Language.Variety.classS_maltsevProduct_subset`, `FirstOrder.Language.Variety.classP_maltsevProduct_subset`, `FirstOrder.Language.Variety.classH_maltsevProduct_eq_classHSP`, `FirstOrder.Language.Variety.isEquationalVariety_maltsevProduct_iff_classH`.
- `FirstOrder.Language.Variety.IsIdempotent`, `FirstOrder.Language.Variety.IsTermIdempotent`, `FirstOrder.Language.Variety.IsConstantTerm`, `FirstOrder.Language.IsRegularEquation`, `FirstOrder.Language.IsPlural`, `FirstOrder.Language.Variety.IsRegular`, `FirstOrder.Language.Variety.IsStronglyIrregular`, `FirstOrder.Language.Variety.tauSemilattice`, `FirstOrder.Language.Variety.regularization`, `FirstOrder.Language.Variety.derives_regularEquations_varFinset_eq`, `FirstOrder.Language.Variety.tauSemilattice_isIdempotent`, `FirstOrder.Language.Variety.tauSemilattice_isNontrivial`, `FirstOrder.Language.Variety.regularization_entails_iff`.
- `FirstOrder.Language.boolXor_models_stronglyIrregular`, `FirstOrder.Language.boolAnd_models_tauSemilattice`.

**Literature-linked results**

- *theorem, close match* — Mal'cev's congruence characterization of the Mal'cev product V ∘ W via the W-replica congruence, closure under substructures and products, and reduction of varietyhood to homomorphic-image closure. (6 declarations; Mal'cev 1967; Gorbunov 1998)
- *theorem, close match* — Invariance of variable sets under equational derivation from regular identities and Płonka's theorem that Reg(V) entails precisely the regular identities of V. (5 declarations; Płonka 1969)

**Sources**: [Mal'cev 1967](https://doi.org/10.1007/bf02302476), *Multiplication of classes of algebraic systems*; [Płonka 1969](https://doi.org/10.4064/fm-64-2-241-247), *On equational classes of abstract algebras defined by regular equations*; [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [Gorbunov 1998](https://openalex.org/W1529501154), *Algebraic theory of quasivarieties*; [Płonka 1967](https://doi.org/10.4064/fm-61-2-183-189), *On a method of construction of abstract algebras*


### Maltsev Varieties, Congruences, Rectangularity, and Subdirect Products

`PaperLib.ModelTheory.UniversalAlgebra.MaltsevSubdirect` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/UniversalAlgebra/MaltsevSubdirect.lean) · 48 public theorems · 40 definitions · 1,480 lines

This module develops universal-algebraic congruences, quotient structures, operation identities (idempotent, Maltsev, majority, semilattice, and Taylor operations), absorbing subuniverses, and the structure theory of subdirect products in Maltsev varieties over Mathlib's `FirstOrder.Language` carrier under standard Lean axioms.

**Main definitions**

- `PaperLib.UniversalAlgebra.Congruence`: congruences of a first-order structure `M` over a language `L`, forming a complete lattice with quotient carrier `Congruence.Quotient` and canonical projection `Congruence.mkHom`.
- `PaperLib.UniversalAlgebra.IsSimpleAlgebra`: simple algebraic structures (`Nontrivial M` and every congruence is `⊥` or `⊤`).
- `PaperLib.UniversalAlgebra.SubdirectProduct`: binary subdirect products `C ≤_{sp} A × B` of two `L`-structures.
- `PaperLib.UniversalAlgebra.PiAlgebra`, `PaperLib.UniversalAlgebra.PiSubdirectProduct`: indexed Cartesian products of `L`-structures and subdirect products `B ≤_{sp} ∏ i, A i`.
- `PaperLib.UniversalAlgebra.IsIdempotentOp`, `PaperLib.UniversalAlgebra.IsMaltsevOp`, `PaperLib.UniversalAlgebra.IsMajorityOp`, `PaperLib.UniversalAlgebra.IsSemilatticeOp`, `PaperLib.UniversalAlgebra.IsTaylorOp`, `PaperLib.UniversalAlgebra.IsMaltsevTerm`: standard universal-algebraic operation and term identities.
- `PaperLib.UniversalAlgebra.Absorbs`, `PaperLib.UniversalAlgebra.IsProperAbsorbing`, `PaperLib.UniversalAlgebra.IsAbsorptionFree`: absorbing subuniverses witnessed by an `m`-ary term (`m ≥ 2`).

**Main results**

- `PaperLib.UniversalAlgebra.Congruence.kerLiftEquiv`: First Isomorphism Theorem for surjective homomorphisms of algebraic `L`-structures.
- `PaperLib.UniversalAlgebra.Congruence.isCoatom_of_surjective_of_isSimpleAlgebra`: the kernel congruence of a surjective homomorphism onto a simple algebra is a maximal congruence (coatom).
- `PaperLib.UniversalAlgebra.SubdirectProduct.mem_of_maltsev_rect`: rectangularity of binary subdirect products in a Maltsev variety (`(a, b), (a, b'), (a', b') ∈ C → (a', b) ∈ C`).
- `PaperLib.UniversalAlgebra.SubdirectProduct.eq_univ_or_exists_isCoatom_equiv`: Goursat-Fleischer dichotomy for a Maltsev subdirect product `C ≤_{sp} A × B` with `B` simple: either `C = Set.univ` or `C` is the graph of an isomorphism `A / θ ≃[L] B` for the maximal fiber congruence `θ`.
- `PaperLib.UniversalAlgebra.SubdirectProduct.eq_univ_or_exists_equiv`: binary subdirect product of two simple algebras sharing a Maltsev term is either `Set.univ` or the graph of an isomorphism.
- `PaperLib.UniversalAlgebra.PiSubdirectProduct.exists_finset_nonempty_equiv`: Fleischer's theorem that any subdirect product of finitely many simple algebras sharing a Maltsev term is isomorphic to a direct product of a subset of the factors.
- `PaperLib.UniversalAlgebra.Congruence.classSubstructure`, `PaperLib.UniversalAlgebra.absorbs_singleton_of_majority`, `PaperLib.UniversalAlgebra.absorbs_singleton_of_semilattice`: congruence blocks of idempotent algebras are subuniverses, and majority / semilattice-absorbing elements yield absorbing subuniverses.

**Sources**: [Barto & Kozik 2014](https://doi.org/10.1145/2556646), *Constraint Satisfaction Problems Solvable by Local Consistency Methods*; [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*


### Płonka Sums of Direct Systems and Partition Functions

`PaperLib.ModelTheory.UniversalAlgebra.PlonkaSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/UniversalAlgebra/PlonkaSum.lean) · 53 public theorems · 23 definitions · 1,444 lines

This module develops Płonka sums of direct systems of first-order structures over join-semilattices (`FirstOrder.Language.PlonkaSum`), their canonical component and downward-cone substructures (`PlonkaSum.component`, `PlonkaSum.coneSubstructure`), internal Płonka sum decompositions (`FirstOrder.Language.IsInternalPlonkaSum`, `IsPlonkaSum`, `IsNontrivialPlonkaSum`), partition functions (`FirstOrder.Language.IsPartitionFunction`, `IsNontrivialPartitionFunction`), and Płonka's 1967 characterization theorem (`isPlonkaSum_iff_exists_isPartitionFunction` and `isNontrivialPlonkaSum_iff_exists_nontrivial_isPartitionFunction`).

**Main declarations**

- `FirstOrder.Language.PlonkaSum`: carrier `Σ i : ι, G i` wrapped for a direct system `f : ∀ i j, i ≤ j → G i →[L] G j` over a join-semilattice `ι`.
- `FirstOrder.Language.PlonkaSum.instStructure`: canonical `L.Structure (PlonkaSum G f)` for algebraic languages with positive-arity operations (`[L.IsAlgebraic]`, `[IsEmpty L.Constants]`).
- `FirstOrder.Language.PlonkaSum.incl`, `FirstOrder.Language.PlonkaSum.component`, `FirstOrder.Language.PlonkaSum.componentEquiv`, `FirstOrder.Language.PlonkaSum.coneSubstructure`: component embeddings, component substructures, and downward-cone substructures `Aᵢ⁺ = ⋃_{j ≤ i} Aⱼ`.
- `FirstOrder.Language.IsInternalPlonkaSum`, `FirstOrder.Language.IsPlonkaSum`, `FirstOrder.Language.IsNontrivialPlonkaSum`: internal Płonka sum decompositions of an existing `L`-structure and isomorphism invariance across carrier universes.
- `FirstOrder.Language.IsPartitionFunction`, `FirstOrder.Language.IsNontrivialPartitionFunction`, `FirstOrder.Language.plonkaPartitionFn`: Płonka partition functions satisfying axioms P1–P7.
- `FirstOrder.Language.isPlonkaSum_iff_exists_isPartitionFunction`, `FirstOrder.Language.isNontrivialPlonkaSum_iff_exists_nontrivial_isPartitionFunction`: Płonka's characterization equating Płonka sums with structures admitting a partition function, plus explicit base-case and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Płonka's 1967 Representation Theorem: an algebra in a constant-free algebraic language is isomorphic to a (non-trivial) Płonka sum iff it admits a (non-trivial) partition function. (3 declarations; Płonka 1967)

**Sources**: [Płonka 1967](https://doi.org/10.4064/fm-61-2-183-189), *On a method of construction of abstract algebras*; [Płonka 1969](https://doi.org/10.4064/fm-64-2-241-247), *On equational classes of abstract algebras defined by regular equations*; [Bergman 2011](https://openalex.org/W611585752), *Universal Algebra: Fundamentals and Selected Topics*


### Polymorphism Clones, Primitive Positive Definability, and the Bodirsky–Nešetřil Theorem

`PaperLib.ModelTheory.UniversalAlgebra.PolymorphismClone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/UniversalAlgebra/PolymorphismClone.lean) · 30 public theorems · 18 definitions · 885 lines

This module develops operation clones, local closure, primitive positive (`pp`) formulas and definability over relational structures, and the Geiger–Bodirsky–Nešetřil Galois correspondence for countable $\omega$-categorical relational structures:

1. **Structure polymorphisms and operation clones**: graded operation families `OpFamily`, `IsStructurePolymorphism`, `IsOpClone`, generated clones `cloneGenerated`, local closure `localClosure`, and local closedness of `structurePolymorphisms`.
2. **Special polymorphism classes**: unary constant endomorphisms `HasConstantEndomorphism`, binary injective polymorphisms `HasBinaryInjectivePolymorphism`, and essentially unary operations `IsEssentiallyUnary`.
3. **Primitive positive formulas and the Bodirsky–Nešetřil theorem**: concrete primitive positive syntax `PPAtom` and `PPFormula` (including `⊥`, variable equalities, relation atoms, conjunction, and existential quantification), embedding into `FirstOrder.Language.Formula`, closure properties of `IsPPDefinable`, and `bodirsky_nesetril_iff` characterizing `IsPPDefinable` via preservation by all finitary polymorphisms of arity $m \ge 1$ on countable $\omega$-categorical relational structures.

**Main definitions**

- `PaperLib.UniversalAlgebra.OpFamily`: graded family of finitary operations on a carrier `D`.
- `PaperLib.UniversalAlgebra.IsStructurePolymorphism`: finitary operation preserving all functions and relations of an `L`-structure `M`.
- `PaperLib.UniversalAlgebra.structurePolymorphisms`: the polymorphism family $\mathrm{Pol}(M)$.
- `PaperLib.UniversalAlgebra.IsOpClone`, `PaperLib.UniversalAlgebra.cloneGenerated`, `PaperLib.UniversalAlgebra.localClosure`, `PaperLib.UniversalAlgebra.IsLocallyClosed`: operation clones, generated clones, and local closure $\overline{\langle F \rangle}$.
- `PaperLib.UniversalAlgebra.HasConstantEndomorphism`, `PaperLib.UniversalAlgebra.HasBinaryInjectivePolymorphism`, `PaperLib.UniversalAlgebra.IsEssentiallyUnary`: unary constant, binary injective, and essentially unary polymorphism predicates.
- `PaperLib.UniversalAlgebra.PPAtom`, `PaperLib.UniversalAlgebra.PPFormula`, `PaperLib.UniversalAlgebra.IsPPDefinable`: primitive positive formulas and definability.

**Main results**

- `PaperLib.UniversalAlgebra.isLocallyClosed_structurePolymorphisms`: $\mathrm{Pol}(M)$ is a locally closed clone for every first-order structure $M$.
- `PaperLib.UniversalAlgebra.IsPPDefinable.isPolymorphism`: every primitively positively definable relation is preserved by every polymorphism of arity $m \ge 1$.
- `PaperLib.UniversalAlgebra.bodirsky_nesetril_iff`: over a countable $\omega$-categorical relational structure, a finitary relation is primitively positively definable if and only if it is preserved by all polymorphisms of arity $m \ge 1$.

**Sources**: [Bodirsky 2012](https://doi.org/10.48550/arxiv.1201.0856), *Complexity Classification in Infinite-Domain Constraint Satisfaction*


### Direct Products, Universal Product Cones, and Reduced Products

`PaperLib.ModelTheory.UniversalAlgebra.Product` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/UniversalAlgebra/Product.lean) · 107 public theorems · 26 definitions · 1,066 lines

Coordinatewise first-order structures on terminal one-point carriers, binary Cartesian products, indexed dependent products, and reduced products modulo arbitrary filters, together with their universal cone equivalences and preservation of terms, atomic formulas, and strict universal Horn sentences (`FirstOrder.Language.punitStructure`, `FirstOrder.Language.prodStructure`, `FirstOrder.Language.piStructure`, `FirstOrder.Language.ReducedProduct.structure`, `FirstOrder.Language.BoundedFormula.IsStrictHornMatrix`).

**Main declarations**

- `FirstOrder.Language.punitStructure`, `FirstOrder.Language.Hom.terminal`, `FirstOrder.Language.Hom.instUniqueHomPUnit`, `FirstOrder.Language.Hom.eq_terminal`.
- `FirstOrder.Language.prodStructure`, `FirstOrder.Language.Hom.fst`, `FirstOrder.Language.Hom.snd`, `FirstOrder.Language.Hom.prod`, `FirstOrder.Language.Hom.prodEquiv`, `FirstOrder.Language.Hom.prodMap`, `FirstOrder.Language.Embedding.diag`, `FirstOrder.Language.Embedding.prodMap`, `FirstOrder.Language.Equiv.prodCongr`, `FirstOrder.Language.Equiv.prodComm`, `FirstOrder.Language.Equiv.prodAssoc`.
- `FirstOrder.Language.piStructure`, `FirstOrder.Language.Hom.proj`, `FirstOrder.Language.Hom.pi`, `FirstOrder.Language.Hom.piEquiv`, `FirstOrder.Language.Hom.piMap`, `FirstOrder.Language.Embedding.piMap`, `FirstOrder.Language.Embedding.piDiag`, `FirstOrder.Language.Equiv.piCongrRight`, `FirstOrder.Language.Equiv.piCongrLeft'`, `FirstOrder.Language.Equiv.piSigma`, `FirstOrder.Language.Equiv.piUnique`, `FirstOrder.Language.Equiv.piEmpty`, `FirstOrder.Language.instStructureCond`, `FirstOrder.Language.Equiv.prodEquivPiBool`, `FirstOrder.Language.Term.realize_pi`.
- `FirstOrder.Language.ReducedProduct.setoidPrestructure`, `FirstOrder.Language.ReducedProduct.structure`, `FirstOrder.Language.ReducedProduct.ultraproduct_structure_eq`, `FirstOrder.Language.ReducedProduct.mk`, `FirstOrder.Language.BoundedFormula.IsAtomic.realize_reducedProduct`.
- `FirstOrder.Language.BoundedFormula.IsStrictHornMatrix`, `FirstOrder.Language.BoundedFormula.isStrictHornMatrix_iff_exists_list`, `FirstOrder.Language.BoundedFormula.IsStrictHornMatrix.realize_reducedProduct_of_eventually`, `FirstOrder.Language.BoundedFormula.IsStrictHornMatrix.realize_reducedProduct`, `FirstOrder.Language.BoundedFormula.IsStrictHornMatrix.realize_pi`, `FirstOrder.Language.BoundedFormula.IsStrictHornMatrix.realize_prod`, `FirstOrder.Language.ringZeroOrOneSentence`, `FirstOrder.Language.zmod2_realize_ringZeroOrOneSentence`, `FirstOrder.Language.not_prod_zmod2_realize_ringZeroOrOneSentence`, `FirstOrder.Language.BoundedFormula.exists_isStrictHornMatrix`, `FirstOrder.Language.BoundedFormula.exists_not_isStrictHornMatrix`.

**Literature-linked results**

- *theorem, close match* — Coordinatewise and filter-membership atomic realization and Horn–Frayne–Morel–Scott preservation of strict universal Horn formulas across direct and reduced products. (9 declarations; Frayne, Morel & Scott 1962; Keisler 1965; Horn 1951; Hodges 1993)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; Hodges 1997, *A Shorter Model Theory*; [Frayne, Morel & Scott 1962](https://doi.org/10.4064/fm-51-3-195-228), *Reduced direct products*; [Keisler 1965](https://doi.org/10.1090/s0002-9947-1965-0170812-4), *Reduced Products and Horn Classes*; [Horn 1951](https://doi.org/10.2307/2268661), *On sentences which are true of direct unions of algebras*


### Induced Relational Substructures, Homomorphism Compactness, and Promise Polymorphisms

`PaperLib.ModelTheory.UniversalAlgebra.PromiseCSP.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/UniversalAlgebra/PromiseCSP/Basic.lean) · 42 public theorems · 12 definitions · 530 lines

This module develops the foundational model-theoretic and universal-algebraic primitives of promise constraint satisfaction over first-order languages:

1. **Induced relational substructures and partial homomorphisms** (`PaperLib.FirstOrder.Language.Substructure.ofSet`, `PaperLib.FirstOrder.Language.PartialHom`): in a relational language `L`, every subset `S : Set M` of an `L`-structure `M` is vacuously closed under function symbols and carries a canonical induced substructure `Substructure.ofSet L S`, supporting partial homomorphisms `PartialHom L M N S` together with subset restriction (`PartialHom.restrict`) and restriction of global homomorphisms (`PartialHom.ofGlobal`).
2. **Homomorphism compactness and finite relational targets** (`PaperLib.FirstOrder.Language.IsHomCompact`, `PaperLib.FirstOrder.Language.isHomCompact_of_finite`, `PaperLib.FirstOrder.Language.exists_hom_of_finite_substructures`, `PaperLib.FirstOrder.Language.not_isHomCompact_nat_lt`): every finite relational structure `A` is homomorphism-compact via Tychonoff compactness of the discrete product space `X → A`, whereas the infinite strict linear order `(ℕ, <)` over `PaperLib.FirstOrder.Language.ltLanguage` fails homomorphism compactness against `(ℤ, <)`.
3. **Promise templates, direct-power reindexing, and polymorphisms** (`PaperLib.FirstOrder.Language.IsPCSPTemplate`, `PaperLib.FirstOrder.Language.Hom.reindexPi`, `PaperLib.FirstOrder.Language.Polymorphism`, `PaperLib.FirstOrder.Language.Polymorphism.minor`, `PaperLib.FirstOrder.Language.Polymorphism.ofCoord`): homomorphic template pairs `(A, B)`, contravariant coordinate-reindexing homomorphisms `(Fin n → A) →[L] (Fin m → A)`, `n`-ary polymorphisms `(Fin n → A) →[L] B`, functorial minor operations, and coordinate-projected polymorphisms.

**Main declarations**

- `PaperLib.FirstOrder.Language.Substructure.ofSet`, `PaperLib.FirstOrder.Language.Substructure.coe_ofSet`, `PaperLib.FirstOrder.Language.Substructure.mem_ofSet`, `PaperLib.FirstOrder.Language.Substructure.relMap_ofSet`, `PaperLib.FirstOrder.Language.Substructure.finite_ofSet`.
- `PaperLib.FirstOrder.Language.PartialHom`, `PaperLib.FirstOrder.Language.PartialHom.restrict`, `PaperLib.FirstOrder.Language.PartialHom.ofGlobal`.
- `PaperLib.FirstOrder.Language.IsHomCompact`, `PaperLib.FirstOrder.Language.isHomCompact_of_finite`, `PaperLib.FirstOrder.Language.exists_hom_of_finite_substructures`.
- `PaperLib.FirstOrder.Language.ltLanguage`, `PaperLib.FirstOrder.Language.instIsRelationalLtLanguage`, `PaperLib.FirstOrder.Language.ltStructure`, `PaperLib.FirstOrder.Language.instLtStructureNat`, `PaperLib.FirstOrder.Language.instLtStructureInt`, `PaperLib.FirstOrder.Language.nonempty_hom_ltLanguage_of_finite`, `PaperLib.FirstOrder.Language.instIsEmptyHomIntNatLt`, `PaperLib.FirstOrder.Language.not_isHomCompact_nat_lt`.
- `PaperLib.FirstOrder.Language.IsPCSPTemplate`, `PaperLib.FirstOrder.Language.Hom.reindexPi`, `PaperLib.FirstOrder.Language.Polymorphism`, `PaperLib.FirstOrder.Language.Polymorphism.minor`, `PaperLib.FirstOrder.Language.Polymorphism.ofCoord`, `PaperLib.FirstOrder.Language.IsPCSPTemplate.nonempty_polymorphism`.

**Literature-linked results**

- *theorem, exact match* — Induced relational substructures, partial homomorphisms, homomorphism compactness, PCSP templates, and polymorphism minor operations. (6 declarations; Barto, Bulín, Krokhin & Opršal 2021; Brakensiek & Guruswami 2021)
- *theorem, close match* — Homomorphism compactness for finite relational target structures via Tychonoff compactness and counterexample on (N, &lt;). (3 declarations; Rorabaugh, Tardif & Wehlau 2017; Barto, Bulín, Krokhin & Opršal 2021)

**Sources**: [Barto, Bulín, Krokhin & Opršal 2021](https://doi.org/10.1145/3457606), *Algebraic Approach to Promise Constraint Satisfaction*; [Brakensiek & Guruswami 2021](https://doi.org/10.1137/19m128212x), *Promise Constraint Satisfaction: Algebraic Structure and a Symmetric Boolean Dichotomy*; [Rorabaugh, Tardif & Wehlau 2017](https://doi.org/10.23638/lmcs-13(1:1)2017), *Logical compactness and constraint satisfaction problems*


### Abstract Minions, Free Relational Structures, and Algebraic Solvability

`PaperLib.ModelTheory.UniversalAlgebra.PromiseCSP.Minion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/UniversalAlgebra/PromiseCSP/Minion.lean) · 76 public theorems · 30 definitions · 990 lines

This module develops the universal-algebraic minion framework for promise constraint satisfaction over relational first-order languages:

1. **Relation-tuple subtypes and finite enumerations** (`PaperLib.FirstOrder.Language.RelTuple`, `PaperLib.FirstOrder.Language.elemEquivFin`, `PaperLib.FirstOrder.Language.relTupleCard`, `PaperLib.FirstOrder.Language.relTupleEquivFin`): canonical finite indexings of carrier elements and satisfying tuples of each relation symbol, together with cardinality invariance under first-order isomorphisms.
2. **Abstract minions, minion morphisms, and polymorphism minions** (`PaperLib.FirstOrder.Language.Minion`, `PaperLib.FirstOrder.Language.Minion.Hom`, `PaperLib.FirstOrder.Language.Minion.Equiv`, `PaperLib.FirstOrder.Language.polymorphismMinion`): arity-graded collections equipped with covariant minor operations along maps `Fin L → Fin L'`, minor-preserving homomorphisms and isomorphisms (whose inverses automatically preserve minors), and the concrete polymorphism minion of any promise template `(A, B)`.
3. **Free relational structures generated by a minion** (`PaperLib.FirstOrder.Language.freeCoordMap`, `PaperLib.FirstOrder.Language.FreeStructure`, `PaperLib.FirstOrder.Language.FreeStructureOfEquiv`, `PaperLib.FirstOrder.Language.FreeStructure.equivFreeStructureOfEquiv`, `PaperLib.FirstOrder.Language.FreeStructure.equivOfStructureEquiv`, `PaperLib.FirstOrder.Language.FreeStructure.mapMinionHom`, `PaperLib.FirstOrder.Language.FreeStructure.mapMinionEquiv`): the relational structure `FreeStructure L M A` on `M.carrier (Fintype.card A)`, its canonical first-order isomorphism invariance with respect to arbitrary carrier/tuple enumerations and `L`-isomorphisms `A ≃[L] B`, and functoriality along minion homomorphisms and isomorphisms.
4. **Minion tests, completeness, the free-structure adjunction, and algebraic solvability** (`PaperLib.FirstOrder.Language.MinionTest`, `PaperLib.FirstOrder.Language.MinionTestSolves`, `PaperLib.FirstOrder.Language.FreeStructure.evalHom`, `PaperLib.FirstOrder.Language.minionTest_complete`, `PaperLib.FirstOrder.Language.homFreeStructureOfMinionHom`, `PaperLib.FirstOrder.Language.minionHomOfHomFreeStructure`, `PaperLib.FirstOrder.Language.minionHomPolymorphismEquiv`, `PaperLib.FirstOrder.Language.nonempty_minionHom_polymorphism_iff_nonempty_hom_freeStructure`, `PaperLib.FirstOrder.Language.minionTestSolves_iff_nonempty_minionHom`): universal completeness of the minion test via unary minor evaluation, the natural bijection between minion homomorphisms `M → polymorphismMinion L A B hAB` and first-order homomorphisms `FreeStructure L M A →[L] B`, and the characterization of finite-instance solvability by the minion test via homomorphism compactness of finite relational targets, under standard Lean axioms.

**Main declarations**

- `PaperLib.FirstOrder.Language.RelTuple`, `PaperLib.FirstOrder.Language.elemEquivFin`, `PaperLib.FirstOrder.Language.relTupleCard`, `PaperLib.FirstOrder.Language.relTupleEquivFin`.
- `PaperLib.FirstOrder.Language.Minion`, `PaperLib.FirstOrder.Language.Minion.Hom`, `PaperLib.FirstOrder.Language.Minion.Equiv`, `PaperLib.FirstOrder.Language.polymorphismMinion`.
- `PaperLib.FirstOrder.Language.freeCoordMap`, `PaperLib.FirstOrder.Language.FreeStructure`, `PaperLib.FirstOrder.Language.instStructureFreeStructure`, `PaperLib.FirstOrder.Language.FreeStructureOfEquiv`, `PaperLib.FirstOrder.Language.FreeStructure.equivFreeStructureOfEquiv`, `PaperLib.FirstOrder.Language.FreeStructure.equivOfStructureEquiv`, `PaperLib.FirstOrder.Language.FreeStructure.mapMinionHom`, `PaperLib.FirstOrder.Language.FreeStructure.mapMinionEquiv`.
- `PaperLib.FirstOrder.Language.MinionTest`, `PaperLib.FirstOrder.Language.MinionTestSolves`, `PaperLib.FirstOrder.Language.FreeStructure.evalHom`, `PaperLib.FirstOrder.Language.nonempty_hom_freeStructure_self`, `PaperLib.FirstOrder.Language.minionTest_complete`, `PaperLib.FirstOrder.Language.homFreeStructureOfMinionHom`, `PaperLib.FirstOrder.Language.minionHomOfHomFreeStructure`, `PaperLib.FirstOrder.Language.minionHomPolymorphismEquiv`, `PaperLib.FirstOrder.Language.nonempty_minionHom_polymorphism_iff_nonempty_hom_freeStructure`, `PaperLib.FirstOrder.Language.minionTestSolves_iff_nonempty_minionHom`.

**Literature-linked results**

- *theorem, exact match* — Abstract minions, minor-preserving minion morphisms, polymorphism minions, free relational structures generated by a minion, and minion tests. (7 declarations; Barto, Bulín, Krokhin & Opršal 2021)
- *theorem, exact match* — Free-structure adjunction Hom(M, Pol(A, B)) = Hom(F_M(A), B) and minion-homomorphism solvability theorem. (3 declarations; Barto, Bulín, Krokhin & Opršal 2021)

**Sources**: [Barto, Bulín, Krokhin & Opršal 2021](https://doi.org/10.1145/3457606), *Algebraic Approach to Promise Constraint Satisfaction*; [Brakensiek & Guruswami 2021](https://doi.org/10.1137/19m128212x), *Promise Constraint Satisfaction: Algebraic Structure and a Symmetric Boolean Dichotomy*


### Standard Polymorphism Minions, Horn-3-SAT, and Level-1 Relaxations

`PaperLib.ModelTheory.UniversalAlgebra.PromiseCSP.StandardMinions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/UniversalAlgebra/PromiseCSP/StandardMinions.lean) · 45 public theorems · 24 definitions · 736 lines

Fiberwise coordinate pushforwards (`PaperLib.FirstOrder.Language.vecPushforward`), the four standard abstract minions $\mathscr{Q}_{\mathrm{conv}}$, $\mathscr{Z}_{\mathrm{aff}}$, $\mathscr{M}_{\mathrm{BA}}$, and $\mathscr{M}_{\mathrm{Horn}}$ (`PaperLib.FirstOrder.Language.qconvMinion`, `PaperLib.FirstOrder.Language.zaffMinion`, `PaperLib.FirstOrder.Language.baMinion`, `PaperLib.FirstOrder.Language.hornMinion`), the isomorphism $\mathscr{M}_{\mathrm{Horn}} \cong \mathrm{Pol}(\mathbf{H}_3, \mathbf{H}_3)$ for Boolean Horn-3-SAT (`PaperLib.FirstOrder.Language.hornMinionEquivPolymorphism`), and equivalences between level-1 constraint satisfaction relaxations and minion tests over relational languages, under standard Lean axioms.

**Main declarations**

- `PaperLib.FirstOrder.Language.vecPushforward`, `PaperLib.FirstOrder.Language.vecPushforward_comp`, `PaperLib.FirstOrder.Language.sum_vecPushforward`, `PaperLib.FirstOrder.Language.vecPushforward_eq_zero_iff`.
- `PaperLib.FirstOrder.Language.QConvElem`, `PaperLib.FirstOrder.Language.qconvMinion`, `PaperLib.FirstOrder.Language.ZAffElem`, `PaperLib.FirstOrder.Language.zaffMinion`, `PaperLib.FirstOrder.Language.BAElem`, `PaperLib.FirstOrder.Language.baMinion`, `PaperLib.FirstOrder.Language.HornElem`, `PaperLib.FirstOrder.Language.hornMinion`.
- `PaperLib.FirstOrder.Language.Horn3SatRel`, `PaperLib.FirstOrder.Language.horn3SatLanguage`, `PaperLib.FirstOrder.Language.instStructureHorn3SatBool`, `PaperLib.FirstOrder.Language.isPCSPTemplate_horn3Sat`, `PaperLib.FirstOrder.Language.hornMinionEquivPolymorphism`.
- `PaperLib.FirstOrder.Language.ACSolution`, `PaperLib.FirstOrder.Language.AcceptsAC`, `PaperLib.FirstOrder.Language.BasicLinearSolution`, `PaperLib.FirstOrder.Language.AcceptsBLP`, `PaperLib.FirstOrder.Language.AcceptsBasicAIP`, `PaperLib.FirstOrder.Language.AcceptsBasicBA`, `PaperLib.FirstOrder.Language.acceptsAC_iff_minionTest_hornMinion`, `PaperLib.FirstOrder.Language.acceptsBLP_iff_minionTest_qconvMinion`, `PaperLib.FirstOrder.Language.acceptsBasicAIP_iff_minionTest_zaffMinion`, `PaperLib.FirstOrder.Language.acceptsBasicBA_iff_minionTest_baMinion`.

**Literature-linked results**

- *theorem, exact match* — Standard minions Q_conv, Z_aff, M_BA, and M_Horn alongside arc-consistency, BLP, AIP, and combined BLP+AIP relaxation predicates. (8 declarations; Barto, Bulín, Krokhin & Opršal 2021; Brakensiek & Guruswami 2021)
- *theorem, exact match* — Equivalence between level-1 CSP/PCSP relaxations (AC, BLP, AIP, BLP+AIP) and minion tests for M_Horn, Q_conv, Z_aff, and M_BA. (5 declarations; Barto, Bulín, Krokhin & Opršal 2021; Brakensiek & Guruswami 2021)

**Sources**: [Barto, Bulín, Krokhin & Opršal 2021](https://doi.org/10.1145/3457606), *Algebraic Approach to Promise Constraint Satisfaction*; [Brakensiek & Guruswami 2021](https://doi.org/10.1137/19m128212x), *Promise Constraint Satisfaction: Algebraic Structure and a Symmetric Boolean Dichotomy*


### Consistency Structure, Width 1 (Tree Duality), and Homomorphism Compactness

`PaperLib.ModelTheory.UniversalAlgebra.PromiseCSP.TreeDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/UniversalAlgebra/PromiseCSP/TreeDuality.lean) · 28 public theorems · 9 definitions · 670 lines

This module formalizes the relational-consistency semantics, width-$1$ (tree-duality) templates, and compactness properties of promise and classical constraint satisfaction over relational first-order languages:

1. **Cyclic and totally symmetric polymorphisms** (`PaperLib.FirstOrder.Language.IsCyclicPolymorphism`, `PaperLib.FirstOrder.Language.HasCyclicPolymorphism`, `PaperLib.FirstOrder.Language.IsTotallySymmetricPolymorphism`, `PaperLib.FirstOrder.Language.HasAllTotallySymmetricPolymorphisms`): invariant operations under cyclic coordinate shifts and under arbitrary coordinate identifications (`Set.range a = Set.range b`), with every totally symmetric polymorphism being cyclic.
2. **Consistency-set structure $\mathcal{U}(A)$ and width $1$** (`PaperLib.FirstOrder.Language.ConsistencySet`, `PaperLib.FirstOrder.Language.consistencyStructure`, `PaperLib.FirstOrder.Language.HasWidthOne`): the structure on nonempty subsets of $A$ where an $r$-tuple $(S_0, \dots, S_{r-1})$ satisfies a relation $R$ iff $R^A \cap \prod_j S_j$ is nonempty and projects surjectively onto each $S_i$; an $L$-structure $A$ has width $1$ when $\mathcal{U}(A)$ admits an $L$-homomorphism into $A$.
3. **Dalmau–Pearson polymorphism characterization and arc-consistency equivalence** (`PaperLib.FirstOrder.Language.hasWidthOne_iff_hasAllTotallySymmetricPolymorphisms`, `PaperLib.FirstOrder.Language.acceptsAC_iff_nonempty_hom_consistencySet`, `PaperLib.FirstOrder.Language.hasWidthOne_iff_forall_acceptsAC`): over a finite relational signature without $0$-ary relation symbols, a finite structure $A$ has width $1$ iff $A$ admits totally symmetric polymorphisms of all positive arities; moreover, arc consistency `AcceptsAC L X A` holds iff $X$ maps homomorphically into $\mathcal{U}(A)$, so $A$ has width $1$ iff arc consistency solves every instance over $A$.
4. **Rossman–Tardif–Wrochna compactness for width-$1$ structures** (`PaperLib.FirstOrder.Language.consistencyMap`, `PaperLib.FirstOrder.Language.isHomCompact_of_hasWidthOne`): for every finite width-$1$ relational structure $A$ and every $L$-structure $X$ whose finite substructures map into $A$, the finite-substructure consistency sets `consistencyMap L X A x` assemble into a homomorphism $X \to[L] \mathcal{U}(A)$, yielding `IsHomCompact L A` under standard Lean axioms.

**Main declarations**

- `PaperLib.FirstOrder.Language.IsCyclicPolymorphism`, `PaperLib.FirstOrder.Language.isCyclicPolymorphism_def`, `PaperLib.FirstOrder.Language.isCyclicPolymorphism_iff`, `PaperLib.FirstOrder.Language.HasCyclicPolymorphism`, `PaperLib.FirstOrder.Language.hasCyclicPolymorphism_def`, `PaperLib.FirstOrder.Language.hasCyclicPolymorphism_iff`, `PaperLib.FirstOrder.Language.IsCyclicPolymorphism.hasCyclicPolymorphism`, `PaperLib.FirstOrder.Language.IsTotallySymmetricPolymorphism`, `PaperLib.FirstOrder.Language.isTotallySymmetricPolymorphism_def`, `PaperLib.FirstOrder.Language.isTotallySymmetricPolymorphism_iff`, `PaperLib.FirstOrder.Language.IsTotallySymmetricPolymorphism.isCyclicPolymorphism`, `PaperLib.FirstOrder.Language.HasAllTotallySymmetricPolymorphisms`, `PaperLib.FirstOrder.Language.hasAllTotallySymmetricPolymorphisms_def`, `PaperLib.FirstOrder.Language.hasAllTotallySymmetricPolymorphisms_iff`, `PaperLib.FirstOrder.Language.HasAllTotallySymmetricPolymorphisms.hasCyclicPolymorphism`.
- `PaperLib.FirstOrder.Language.ConsistencySet`, `PaperLib.FirstOrder.Language.ConsistencySet.instSetLike`, `PaperLib.FirstOrder.Language.ConsistencySet.mem_carrier`, `PaperLib.FirstOrder.Language.ConsistencySet.coe_mk`, `PaperLib.FirstOrder.Language.ConsistencySet.mem_mk`, `PaperLib.FirstOrder.Language.ConsistencySet.ext_iff_mem`, `PaperLib.FirstOrder.Language.ConsistencySet.instFinite`, `PaperLib.FirstOrder.Language.ConsistencySet.instNonempty`, `PaperLib.FirstOrder.Language.ConsistencySet.singleton`, `PaperLib.FirstOrder.Language.ConsistencySet.singleton_def`, `PaperLib.FirstOrder.Language.ConsistencySet.coe_singleton`, `PaperLib.FirstOrder.Language.ConsistencySet.mem_singleton_iff`, `PaperLib.FirstOrder.Language.consistencyStructure`, `PaperLib.FirstOrder.Language.consistencySet_relMap`, `PaperLib.FirstOrder.Language.consistencySet_relMap_one`, `PaperLib.FirstOrder.Language.HasWidthOne`, `PaperLib.FirstOrder.Language.hasWidthOne_def`, `PaperLib.FirstOrder.Language.hasWidthOne_iff`.
- `PaperLib.FirstOrder.Language.hasWidthOne_iff_hasAllTotallySymmetricPolymorphisms`, `PaperLib.FirstOrder.Language.acceptsAC_iff_nonempty_hom_consistencySet`, `PaperLib.FirstOrder.Language.hasWidthOne_iff_forall_acceptsAC`.
- `PaperLib.FirstOrder.Language.consistencyMap`, `PaperLib.FirstOrder.Language.consistencyMap_def`, `PaperLib.FirstOrder.Language.mem_consistencyMap_iff`, `PaperLib.FirstOrder.Language.isHomCompact_of_hasWidthOne`.

**Literature-linked results**

- *theorem, exact match* — Cyclic and totally symmetric polymorphisms, nonempty subset consistency structure U(A), and relational width-1 predicate. (6 declarations; Barto, Bulín, Krokhin & Opršal 2021; Feder & Vardi 1998)
- *theorem, exact match* — Equivalence between width 1, totally symmetric polymorphisms of all arities, and arc consistency, plus homomorphism compactness of width-1 structures. (4 declarations; Feder & Vardi 1998; Barto, Bulín, Krokhin & Opršal 2021; Rorabaugh, Tardif & Wehlau 2017)

**Sources**: [Feder & Vardi 1998](https://doi.org/10.1137/s0097539794266766), *The Computational Structure of Monotone Monadic SNP and Constraint Satisfaction: A Study through Datalog and Group Theory*; [Barto, Bulín, Krokhin & Opršal 2021](https://doi.org/10.1145/3457606), *Algebraic Approach to Promise Constraint Satisfaction*; [Rorabaugh, Tardif & Wehlau 2017](https://doi.org/10.23638/lmcs-13(1:1)2017), *Logical compactness and constraint satisfaction problems*


### Bourn–Janelidze–Roque Characterization of Protomodular Quasivarieties

`PaperLib.ModelTheory.UniversalAlgebra.Protomodular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/UniversalAlgebra/Protomodular.lean) · 68 public theorems · 18 definitions · 926 lines

Syntactic Bourn–Janelidze–Roque characterization of Bourn protomodularity for categories of models of quasivarieties and varieties over an algebraic first-order language `L : Language.{u, v}`:

- Syntactic Bourn terms `L.BournTerms` (`arity`, closed constants `const`, binary terms `bin`, and `(arity + 1)`-ary reconstruction term `recon`), `BournTerms.HoldsIn`, `SatisfiesBournTerms` (equivalent to `bt.HoldsIn (Q.freeObj (Fin 2))`, transferring to any carrier universe `w`), and `Quasivariety.HasBournTerms`.
- **Sufficiency** (`SatisfiesBournTerms.isBournProtomodular`): holds in every carrier universe `w`.
- **Necessity** (`Quasivariety.hasBournTerms_of_isBournProtomodular`): holds in `max u w` (in particular `u`), proved via the split epimorphism `p : F₂ ⟶ F₁` on free `Q`-algebras and its pullback along `F₀ ⟶ F₁`.
- **Group-term sufficiency**: arity-`1` Bourn terms from `(e, inv, mul)` satisfying left inversion and left cancellation, plus `Group` and `AddGroup` reduct corollaries.
- **Concrete witnesses**: `ringVariety`, `twoTorsionFreeRingQuasivariety` (regular, protomodular, non-Barr-exact), `subCancelVariety` (minimal subtraction-cancellation variety), and `emptyVariety` over `Language.empty` (not protomodular in any universe `w`).

**Main declarations**

- `FirstOrder.Language.BournTerms`, `BournTerms.HoldsIn`, `SatisfiesBournTerms`, `Quasivariety.HasBournTerms`, `SatisfiesBournTerms.holdsIn`, `satisfiesBournTerms_iff_holdsIn_freeObj_fin2`.
- `SatisfiesBournTerms.isBournProtomodular`, `Quasivariety.hasBournTerms_of_isBournProtomodular`, `Quasivariety.isBournProtomodular_max_iff_hasBournTerms`, `Quasivariety.isBournProtomodular_iff_hasBournTerms`, `Quasivariety.isBournProtomodular_of_max`, `Variety.isBournProtomodular_max_iff_hasBournTerms`, `Variety.isBournProtomodular_iff_hasBournTerms`, `Variety.isBournProtomodular_of_satisfiesBournTerms`, `Quasivariety.isBournProtomodular_of_subquasivariety`, `Quasivariety.isBournProtomodular_of_variety`.
- `Quasivariety.bournTermsOfGroupTerms`, `Quasivariety.satisfiesBournTerms_of_groupTerms`, `Quasivariety.hasBournTerms_of_groupTerms`, `Quasivariety.isBournProtomodular_of_groupTerms`, `Quasivariety.isBournProtomodular_of_exists_group`, `Quasivariety.isBournProtomodular_of_exists_addGroup`.
- `ringBournTerms`, `ringVariety_hasBournTerms`, `ringVariety_isBournProtomodular`, `twoTorsionFreeRingQuasivariety_hasBournTerms`, `twoTorsionFreeRingQuasivariety_isBournProtomodular`, `SubZeroFunc`, `subZeroLanguage`, `subZeroClosedTerm`, `subCancelVariety`, `subCancelVariety_hasBournTerms`, `isBournProtomodular_subCancelVariety`, `emptyVariety`, `not_hasBournTerms_emptyVariety`, `not_isBournProtomodular_emptyVariety`, `exists_nontrivial_variety_isBournProtomodular`, `exists_nontrivial_quasivariety_protomodular_not_isBarrExact`, `exists_nontrivial_variety_not_isBournProtomodular`.

**Literature-linked results**

- *theorem, close match* — Syntactic characterization of Bourn protomodularity for categories of models of varieties and quasivarieties via Bourn terms, inheritance by subquasivarieties, and separation from Barr-exactness via 2-torsion-free rings. (12 declarations; Bourn & Janelidze 2003; Bourn 1991; Borceux & Bourn 2004; Gorbunov 1998)

**Sources**: [Borceux & Bourn 2004](https://doi.org/10.1007/978-1-4020-1962-3), *Mal'cev, Protomodular, Homological and Semi-Abelian Categories*; [Bourn 1991](https://doi.org/10.1007/bfb0084212), *Normalization equivalence, kernel equivalence and affine categories*; [Bourn & Janelidze 2003](https://doi.org/10.70930/tac/1w5r7rpd), *Characterization of protomodular varieties of universal algebras*; [Gorbunov 1998](https://openalex.org/W1529501154), *Algebraic theory of quasivarieties*


### Quasivarieties, Varieties, Reflective Subcategories, Regularity, and Barr-Exactness

`PaperLib.ModelTheory.UniversalAlgebra.Quasivariety` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/UniversalAlgebra/Quasivariety.lean) · 128 public theorems · 65 definitions · 1,454 lines

Finitary quasi-identities, quasivarieties, and equational varieties over a first-order language `L : FirstOrder.Language.{u, v}`; their categories of models (`AlgStructCat`, `Quasivariety.ModelCat`, `Variety.ModelCat`); minimal `Q`-congruences `Quasivariety.qCong` built on `L.Congruence M`; reflectivity inside `AlgStructCat L` and inside ambient varieties `Variety.ModelCat V`; completeness, cocompleteness (coequalizers in any universe `w`, free algebras, initial objects, coproducts, and colimits in `max u w`); regularity of every quasivariety category; Barr-exactness of every variety category; and positive/negative nontrivial separation witnesses over `Language.ring`.

**Main declarations**

- `FirstOrder.Language.Term.realize_congr_varFinset`: valuation locality for finitary terms.
- `FirstOrder.Language.QuasiIdentity`, `QuasiIdentity.Holds`, `QuasiIdentity.ofEquation`: syntax and semantics of finitary quasi-identities with full closure lemmas (`punit`, `pi`, `prod`, `of_injective`, `of_embedding`, `of_equiv`, `substructure`, `of_surjective`).
- `FirstOrder.Language.Quasivariety`, `Quasivariety.Models`, `FirstOrder.Language.Variety`, `Variety.Models`, `Variety.toQuasivariety`, `Hom.equalizerSub`, `Hom.pullbackSub`.
- `FirstOrder.Language.AlgStructCat`, `Quasivariety.ModelCat`, `Variety.ModelCat`, `Variety.modelCatEquiv`, `Quasivariety.forgetToAlgStruct`, `Quasivariety.toVarietyInclusion`: model categories, complete limits via diagram-section substructures, and explicit pullbacks.
- `Quasivariety.qCong`, `Quasivariety.reflectObj`, `Quasivariety.instReflectiveForgetToAlgStruct`, `Quasivariety.instReflectiveToVarietyInclusion`: minimal `Q`-congruences and reflectors.
- `Quasivariety.ModelCat.hasCoequalizers`, `Quasivariety.freeObj`, `Quasivariety.freeMap`, `Quasivariety.holds_of_forall_fin_freeObj`, `ModelCat.hasInitial`, `ModelCat.hasCoproducts`, `ModelCat.hasCoproductsOfShape`, `ModelCat.hasColimitsOfSize`.
- `ModelCat.isIso_iff_bijective`, `ModelCat.isRegularEpi_iff_surjective`, `ModelCat.regular`, `Variety.ModelCat.internalEqRelCongruence`, `Variety.ModelCat.isBarrExact`.
- `ringVariety`, `twoTorsionFreeRingQuasivariety`, `not_isBarrExact_twoTorsionFreeRingQuasivariety`, `exists_nontrivial_variety_isBarrExact`, `exists_nontrivial_quasivariety_regular_not_isBarrExact`.

**Literature-linked results**

- *theorem, close match* — Reflectivity of quasivarieties in all L-structures and ambient varieties via minimal Q-congruences, completeness, free objects, finite-generator reduction, and cocompleteness of quasivariety model categories. (11 declarations; Gorbunov 1998; Adámek & Rosický 1994; Borceux 1994)
- *theorem, close match* — Every quasivariety category is Barr-regular (with surjective homomorphisms as regular epimorphisms), every variety category is Barr-exact, and 2-torsion-free rings form a regular non-Barr-exact quasivariety. (7 declarations; Barr, Grillet & Van Osdol 1971; Borceux 1994; Borceux & Bourn 2004)

**Sources**: [Gorbunov 1998](https://openalex.org/W1529501154), *Algebraic theory of quasivarieties*; [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [Barr, Grillet & Van Osdol 1971](https://doi.org/10.1007/bfb0058579), *Exact Categories and Categories of Sheaves*; [Borceux & Bourn 2004](https://doi.org/10.1007/978-1-4020-1962-3), *Mal'cev, Protomodular, Homological and Semi-Abelian Categories*


### Algebraic Presentations of Monads and Semialgebras

`PaperLib.ModelTheory.UniversalAlgebra.SemialgebraPresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/UniversalAlgebra/SemialgebraPresentation.lean) · 22 public theorems · 23 definitions · 731 lines

Flags: states conjecture(s)

This module formalizes concrete universal-algebraic presentations of monads and Eilenberg–Moore semialgebras on `Type w` via equational varieties `FirstOrder.Language.Variety`, constructs the syntactic semialgebra variety `FirstOrder.Language.Variety.semialgebraVariety` obtained by adjoining an idempotent unary operation symbol together with operation-absorption and relativized defining equations, states the open Semialgebra Presentation Conjecture (Petrişan and Sarkis, EPTCS 351, 2021), and proves unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) both the fixed-point retract model theorem and the base case for the empty variety presenting `Monad.id (Type w)`.

**Main definitions**

- `FirstOrder.Language.Variety.modelCatForget`: concrete forgetful functor on `Variety.ModelCat V` to `Type w`.
- `FirstOrder.Language.Variety.PresentsMonad`, `FirstOrder.Language.Variety.PresentsSemialgebra`: concrete algebraic presentations of `M.Algebra` and `M.Semialgebra` over `Type w`.
- `FirstOrder.Language.WithIdempotentUnaryFunc`, `FirstOrder.Language.withIdempotentUnary`, `FirstOrder.Language.idemTerm`, `FirstOrder.Language.Term.embedIdempotentUnary`, `FirstOrder.Language.Term.substIdempotentUnary`, `FirstOrder.Language.idemOp`, `FirstOrder.Language.reductIdempotentUnary`: signature extension `Σ ⊔ {idem : 1}`, term translations `t ↦ t` and `t(x₁, …, xₙ) ↦ t(idem x₁, …, idem xₙ)`, interpretation of `idem`, and `L`-reduct.
- `FirstOrder.Language.Variety.semialgebraEquations`, `FirstOrder.Language.Variety.semialgebraVariety`: syntactic semialgebra variety `(Σ^s, E^s)`.
- `FirstOrder.Language.Variety.IdemFixedPoint`, `FirstOrder.Language.Variety.idemFixedPointStructure`: fixed-point retract `{x : M // idem x = x}` of a `V.semialgebraVariety`-model `M` and its canonical `L`-structure.
- `FirstOrder.Language.Variety.SemialgebraPresentationConjecture`: statement of the open Semialgebra Presentation Conjecture.
- `FirstOrder.Language.Variety.emptyVariety`: the empty equational variety over `Language.empty`.

**Main results**

- `FirstOrder.Language.Variety.PresentsMonad.nonempty_catIso`, `FirstOrder.Language.Variety.PresentsMonad.nonempty_equiv`, `FirstOrder.Language.Variety.PresentsMonad.congr_iso`: categorical isomorphism/equivalence consequences and monad-isomorphism invariance of `PresentsMonad`.
- `FirstOrder.Language.Variety.PresentsSemialgebra.nonempty_catIso`, `FirstOrder.Language.Variety.PresentsSemialgebra.nonempty_equiv`: categorical isomorphism and equivalence consequences of `PresentsSemialgebra`.
- `FirstOrder.Language.realize_idemTerm`, `FirstOrder.Language.realize_embedIdempotentUnary`, `FirstOrder.Language.realize_substIdempotentUnary`: term realization identities on `L.withIdempotentUnary`-structures.
- `FirstOrder.Language.Variety.semialgebraVariety_models_iff`, `FirstOrder.Language.Variety.models_idemFixedPoint`: semantic characterization of `V.semialgebraVariety` and canonical `V`-algebra theorem for `IdemFixedPoint L M`.
- `FirstOrder.Language.Variety.emptyVariety_presentsMonad_id`, `FirstOrder.Language.Variety.semialgebraVariety_emptyVariety_presentsSemialgebra_id`: unconditional verification of the conjecture for `emptyVariety` presenting `Monad.id (Type w)`.

**Literature-linked results**

- *conjecture, close match* — Petrişan–Sarkis Semialgebra Presentation Conjecture: whenever an equational variety V concretely presents a monad M on Type, V.semialgebraVariety concretely presents the category of M-semialgebras. (3 declarations; Petrişan & Sarkis 2021)

**Sources**: [Petrişan & Sarkis 2021](https://doi.org/10.4204/eptcs.351.14), *Semialgebras and Weak Distributive Laws*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*


### Monolith Congruences, Subdirect Irreducibility, and Birkhoff's Subdirect Representation Theorem

`PaperLib.ModelTheory.UniversalAlgebra.Subdirect` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/UniversalAlgebra/Subdirect.lean) · 99 public theorems · 11 definitions · 1,010 lines

This module develops subdirect product embeddings (`FirstOrder.Language.Embedding.IsSubdirect`), simple structures (`FirstOrder.Language.IsSimpleStructure`), monolith congruences (`FirstOrder.Language.Congruence.IsMonolith`), and subdirectly irreducible structures (`FirstOrder.Language.IsSubdirectlyIrreducible`) over arbitrary first-order languages `L`, reusing `IsCompletelyMeetIrred` on the algebraic congruence lattice `L.Congruence M`. We establish the kernel-intersection criterion for product homomorphisms, the characterizations of subdirect irreducibility via monoliths, subdirect projections, and congruence quotients, Zorn separation of congruence-inequivalent pairs, infimum decomposition into completely meet-irreducible congruences, Birkhoff's Subdirect Representation Theorem for algebraic languages, and concrete ring witnesses on `ZMod 2`, `ZMod 4`, and `ZMod 6` over `FirstOrder.Language.ring`.

**Main declarations**

- `FirstOrder.Language.Embedding.IsSubdirect`, `FirstOrder.Language.IsSimpleStructure`, `FirstOrder.Language.Congruence.IsMonolith`, `FirstOrder.Language.IsSubdirectlyIrreducible`: subdirect embeddings, simple structures, monolith congruences, and subdirect irreducibility.
- `FirstOrder.Language.Equiv.congruenceOrderIso`, `FirstOrder.Language.Equiv.ofBijective`: congruence lattice order isomorphism induced by `M ≃[L] N`, and `L`-isomorphism from a bijective homomorphism in an algebraic language.
- `FirstOrder.Language.Congruence.ker_pi`, `FirstOrder.Language.Hom.injective_pi_iff`, `FirstOrder.Language.Congruence.subdirectEmbeddingOfiInfEqBot`: kernel-intersection criterion and subdirect embedding into quotients modulo a separating congruence family.
- `FirstOrder.Language.isSubdirectlyIrreducible_iff_exists_monolith`, `FirstOrder.Language.isSubdirectlyIrreducible_tfae`, `FirstOrder.Language.Congruence.isSubdirectlyIrreducible_quotient_iff`: monolith, subdirect projection, and quotient characterizations of subdirect irreducibility.
- `FirstOrder.Language.Congruence.exists_maximal_ge_not_rel`, `FirstOrder.Language.Congruence.isCompletelyMeetIrred_of_maximal_not_rel`, `FirstOrder.Language.Congruence.eq_sInf_isCompletelyMeetIrred`, `FirstOrder.Language.Congruence.sInf_isCompletelyMeetIrred_eq_bot`: Zorn separation and complete meet-irreducible infimum decomposition in `L.Congruence M`.
- `FirstOrder.Language.BirkhoffIdx`, `FirstOrder.Language.birkhoffSubdirectEmbedding`, `FirstOrder.Language.exists_subdirect_representation`: Birkhoff's Subdirect Representation Theorem for algebraic languages.
- `FirstOrder.Language.zmod2_isSimpleStructure`, `FirstOrder.Language.zmod4Mod2Congruence`, `FirstOrder.Language.zmod4_isSubdirectlyIrreducible`, `FirstOrder.Language.not_zmod4_isSimpleStructure`, `FirstOrder.Language.zmod6RingEquivProd`, `FirstOrder.Language.not_zmod6_isSubdirectlyIrreducible`: concrete ring witnesses over `FirstOrder.Language.ring`.

**Literature-linked results**

- *theorem, close match* — Kernel-intersection criterion for subdirect embeddings and the equivalence between subdirect irreducibility, existence of a monolith congruence, and projection isomorphism in every subdirect representation. (7 declarations; Birkhoff 1944; Burris & Sankappanavar 1981; Grätzer 2011)
- *theorem, close match* — Birkhoff's Subdirect Representation Theorem (1944): Zorn separation of distinct elements by completely meet-irreducible congruences embeds every algebraic L-structure subdirectly into subdirectly irreducible quotients. (9 declarations; Birkhoff 1944; Burris & Sankappanavar 1981)

**Sources**: [Birkhoff 1944](https://doi.org/10.1090/s0002-9904-1944-08235-9), *Subdirect unions in universal algebra*; [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*


### Term Algebras, Equational Theories, Fully Invariant Congruences, and Free Algebras

`PaperLib.ModelTheory.UniversalAlgebra.TermAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/UniversalAlgebra/TermAlgebra.lean) · 106 public theorems · 21 definitions · 954 lines

This module constructs the absolutely free first-order structure on `L.Term α` over an arbitrary first-order language `L` and variable type `α`, establishes its universal mapping bijection `(L.Term α →[L] M) ≃ (α → M)` and substitution endomorphism functoriality, develops formal equations `t₁ ≈ t₂`, universally closed finitary equational sentences, fully invariant congruences, and equational congruences `equationalCongruence K α`, and constructs relativized free structures `FreeAlgebra K α` together with their universal property and residual embedding into direct products of structures in `K`.

**Main declarations**

- `FirstOrder.Language.Term.termStructure`, `FirstOrder.Language.Term.evalHom`, `FirstOrder.Language.Term.substHom`, `FirstOrder.Language.Term.homEquiv`, `FirstOrder.Language.Term.closure_range_var`: syntactic `L`-structure on `L.Term α`, evaluation and substitution `L`-homomorphisms, universal mapping bijection, functoriality, and generation by variables.
- `FirstOrder.Language.Equation`, `FirstOrder.Language.SatisfiesEquation`, `FirstOrder.Language.equationSentence`, `FirstOrder.Language.realize_equationSentence`: formal identities, equational satisfaction, preservation under surjective/injective homomorphisms and products, and equivalence with universally closed atomic equations for finitary terms.
- `FirstOrder.Language.Congruence.IsFullyInvariant`, `FirstOrder.Language.Congruence.isFullyInvariant_iff_subst`, `FirstOrder.Language.Congruence.isFullyInvariant_iff_quotient`, `FirstOrder.Language.Congruence.isFullyInvariant_iff_eq_equationalCongruence`: endomorphism and substitution characterizations of fully invariant congruences on `L.Term α` and their quotient equational characterization.
- `FirstOrder.Language.equationalCongruence`, `FirstOrder.Language.FreeAlgebra`, `FirstOrder.Language.FreeAlgebra.quotMk`, `FirstOrder.Language.FreeAlgebra.iot`, `FirstOrder.Language.FreeAlgebra.lift`, `FirstOrder.Language.FreeAlgebra.liftOfMem`, `FirstOrder.Language.FreeAlgebra.liftEquiv`, `FirstOrder.Language.FreeAlgebra.satisfiesEquation_of_equationalCongruence`: equational congruence of a class `K` of bundled `L`-structures and the `K`-free structure `FreeAlgebra K α` with its universal mapping property.
- `FirstOrder.Language.FreeAlgebra.SeparatingIdx`, `FirstOrder.Language.FreeAlgebra.separatingStruct`, `FirstOrder.Language.FreeAlgebra.separatingVal`, `FirstOrder.Language.FreeAlgebra.residualHom`, `FirstOrder.Language.FreeAlgebra.residualEmbedding`: residual embedding of `FreeAlgebra K α` into an indexed direct product of structures in `K` over an algebraic language.
- `FirstOrder.Language.ringMulCommLHS`, `FirstOrder.Language.ringMulCommRHS`, `FirstOrder.Language.int_satisfiesEquation_mul_comm`, `FirstOrder.Language.not_matrix_int_satisfiesEquation_mul_comm`, `FirstOrder.Language.Congruence.exists_isFullyInvariant_nontrivial`, `FirstOrder.Language.Congruence.exists_not_isFullyInvariant_nontrivial`: domain-authentic witnesses over `FirstOrder.Language.ring`.

**Literature-linked results**

- *theorem, close match* — Universal mapping properties of L.Term α and FreeAlgebra K α, Birkhoff's characterization of fully invariant congruences as equational congruences, and residual embedding of FreeAlgebra K α into a direct product of K-models. (14 declarations; Birkhoff 1935; Burris & Sankappanavar 1981; McKenzie, McNulty & Taylor 2018)

**Sources**: [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [Birkhoff 1935](https://doi.org/10.1017/s0305004100013463), *On the Structure of Abstract Algebras*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [McKenzie, McNulty & Taylor 2018](https://doi.org/10.1090/chel/383.h), *Algebras, Lattices, Varieties*


### Semantic Equational Consequence, Subvariety Lattices, and Term Equivalence

`PaperLib.ModelTheory.UniversalAlgebra.TermEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/UniversalAlgebra/TermEquivalence.lean) · 51 public theorems · 17 definitions · 835 lines

This module develops semantic equational consequence `SemEqConsequence` over classes of bundled first-order structures, the complete lattice `Subvariety K` of equational subvarieties of a class `K`, finitary `TermEquivalence` between structure classes across possibly distinct languages, the induced order isomorphism `TermEquivalence.subvarietyOrderIso` between subvariety posets of term-equivalent equational varieties, the continuum upper bound `card_subvariety_le_continuum` over countable algebraic signatures, and genuine ring-theoretic witnesses including the opposite-ring term equivalence on `ringClass`.

**Main declarations**

- `FirstOrder.Language.SemEqConsequence`, `FirstOrder.Language.SemEqConsequence.refl`, `FirstOrder.Language.SemEqConsequence.mono`, `FirstOrder.Language.SemEqConsequence.cut`, `FirstOrder.Language.SemEqConsequence.anti_class`, `FirstOrder.Language.SemEqConsequence.subst`, `FirstOrder.Language.semEqConsequence_empty_iff`, `FirstOrder.Language.semEqConsequence_classS_iff`: semantic equational consequence `Δ ⊨_K e` and its structural closure and `classS`-invariance properties.
- `FirstOrder.Language.modelsFinEquations_iUnion`, `FirstOrder.Language.isEquationalVariety_iInter`, `FirstOrder.Language.IsEquationalVariety.inter`, `FirstOrder.Language.isEquationalVariety_sInter`: closure of equational varieties under indexed, binary, and arbitrary intersections.
- `FirstOrder.Language.Subvariety`, `FirstOrder.Language.Subvariety.instPartialOrder`, `FirstOrder.Language.Subvariety.completeLattice`, `FirstOrder.Language.card_subvariety_le_continuum`: subvariety poset and complete lattice structure on `Subvariety K`, together with the `2 ^ ℵ₀` cardinality upper bound over countable function signatures.
- `FirstOrder.Language.TermEquivalence`, `FirstOrder.Language.TermEquivalence.ofSubstFunc`, `FirstOrder.Language.TermEquivalence.refl`, `FirstOrder.Language.TermEquivalence.symm`, `FirstOrder.Language.TermEquivalence.trans`, `FirstOrder.Language.TermEquivalence.toBundled`, `FirstOrder.Language.TermEquivalence.invBundled`, `FirstOrder.Language.TermEquivalence.satisfiesEquation_toTerm_iff`, `FirstOrder.Language.TermEquivalence.mapClass`, `FirstOrder.Language.TermEquivalence.isEquationalVariety_mapClass`, `FirstOrder.Language.TermEquivalence.subvarietyOrderIso`, `FirstOrder.Language.TermEquivalence.lift_card_subvariety_eq`, `FirstOrder.Language.TermEquivalence.card_subvariety_eq`: term equivalence of structure classes and isomorphism of subvariety lattices.
- `FirstOrder.Language.commRingSubvariety`, `FirstOrder.Language.instNontrivialSubvarietyRingClass`, `FirstOrder.Language.oppRingTermEquivalence`, `FirstOrder.Language.oppRingTermEquivalence_fixes_commRingSubvariety`: non-vacuity and opposite multiplication term-equivalence witnesses on `ringClass`.

**Literature-linked results**

- *theorem, close match* — Complete lattice of subvarieties, the 2^{ℵ₀} upper bound over countable signatures, order isomorphism between subvariety lattices of term-equivalent varieties, and opposite-ring self-term-equivalence. (11 declarations; McKenzie, McNulty & Taylor 2018; Bergman 2011; Blok & Pigozzi 1989)

**Sources**: [McKenzie, McNulty & Taylor 2018](https://doi.org/10.1090/chel/383.h), *Algebras, Lattices, Varieties*; [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [Blok & Pigozzi 1989](https://doi.org/10.1090/memo/0396), *Algebraizable logics*; [Bergman 2011](https://openalex.org/W611585752), *Universal Algebra: Fundamentals and Selected Topics*


### Term Retractions, Bounded-Depth Extensions, and Ideal Subdirect Decompositions

`PaperLib.ModelTheory.UniversalAlgebra.TermRetraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/UniversalAlgebra/TermRetraction.lean) · 54 public theorems · 18 definitions · 1,450 lines

Idempotent endomorphism terms `p` on first-order structures (`IsIdempotentEndomorphismTermOn`), their image substructures `hp.retractSubstructure` and retractions `hp.termRetractHom`, the variety identity `HSP(p(M)) = {C ∈ HSP(M) | C ⊨ p(x) ≈ x}`, downward transfer of non-finite basability from term retracts, upward finite-basis transfer for bounded-depth extensions in finite binary signatures (`isFinitelyBased_of_bounded_depth_retract`) via term height, binary path contexts (`BinPathContext`), shallow-term finitary bases, and forbidden non-ideal walks (`ideal_bounded_depth_of_no_walk`), subdirect decomposition of ideal retractions via Rees congruences (`IsIdealSubset`, `reesSubdirectEmbedding`, `classHSP_eq_pair_of_ideal_retract`), and positive/negative witnesses over `binLanguage`.

**Main declarations**

- `FirstOrder.Language.IsIdempotentEndomorphismTermOn`, `FirstOrder.Language.IsIdempotentEndomorphismTermOn.retractSubstructure`, `FirstOrder.Language.IsIdempotentEndomorphismTermOn.termRetractHom`, `FirstOrder.Language.classHSP_retract_eq`, `FirstOrder.Language.classHSP_retract_eq_ulift`, `FirstOrder.Language.not_isFinitelyBased_of_retract`: term retractions, image varieties, and downward transfer of non-finite basability.
- `FirstOrder.Language.Term.height`, `FirstOrder.Language.Term.card_varFinset_le_two_pow`, `FirstOrder.Language.BinPathContext`, `FirstOrder.Language.shallowTerms`, `FirstOrder.Language.isFinitelyBased_of_bounded_depth_retract`, `FirstOrder.Language.ideal_bounded_depth_of_no_walk`, `FirstOrder.Language.isFinitelyBased_of_inflation_retract`: bounded-depth extensions in finite binary signatures and upward finite-basis transfer.
- `FirstOrder.Language.IsIdealSubset`, `FirstOrder.Language.IsIdealSubset.isUnaryPolyOp_reesCongruenceRel`, `FirstOrder.Language.reesSubdirectEmbedding`, `FirstOrder.Language.reesSubdirectPiEmbedding`, `FirstOrder.Language.isSubdirect_reesSubdirectEmbedding`, `FirstOrder.Language.finEqTheory_eq_inter_of_ideal_retract`, `FirstOrder.Language.classHSP_eq_pair_of_ideal_retract`, `FirstOrder.Language.classHSP_eq_pair_of_ideal_retract_ulift`: ideal retractions and Rees subdirect decomposition.
- `FirstOrder.Language.boolAndBasis`, `FirstOrder.Language.isFinitelyBased_boolAnd`, `FirstOrder.Language.exists_ideal_retract_finitelyBased_binLanguage`, `FirstOrder.Language.not_isIdealSubset_boolXor`, `FirstOrder.Language.exists_not_isIdempotentEndomorphismTermOn`: domain-authentic positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Downward transfer of non-finite basability to term retracts, upward finite-basis transfer for bounded-depth and inflation extensions in finite binary signatures, and Rees subdirect decomposition M ↪ p(M) × (M / θ_I). (10 declarations; Lyndon 1951; Perkins 1969; McKenzie, McNulty & Taylor 2018; Birkhoff 1944)

**Sources**: [McKenzie, McNulty & Taylor 2018](https://doi.org/10.1090/chel/383.h), *Algebras, Lattices, Varieties*; [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [Bergman 2011](https://openalex.org/W611585752), *Universal Algebra: Fundamentals and Selected Topics*; [Lyndon 1951](https://doi.org/10.1090/s0002-9947-1951-0044470-3), *Identities in Two-Valued Calculi*; [Perkins 1969](https://doi.org/10.1016/0021-8693(69)90058-1), *Bases for equational theories of semigroups*; [Birkhoff 1944](https://doi.org/10.1090/s0002-9904-1944-08235-9), *Subdirect unions in universal algebra*


### Topological Descent in `TopModelCat`: Johnstone–Pedicchio / Gran–Rossi Theorem

`PaperLib.ModelTheory.UniversalAlgebra.TopologicalDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/UniversalAlgebra/TopologicalDescent.lean) · 8 public theorems · 14 definitions · 686 lines

Effective equivalence relations, the Johnstone–Pedicchio / Gran–Rossi characterization of effective descent morphisms in categories of topological models `Variety.TopModelCat.{u, v, w} V` under syntactic Bourn terms, effective descent of the initial-to-terminal morphism when a closed constant term exists, and non-Barr-exactness witnesses via non-subspace internal equivalence relations.

**Main declarations**

- `Variety.TopModelCat.pair_injective_of_isInternalEqRel`, `Variety.TopModelCat.internalEqRelCongruence`: injectivity of the pair map and congruence on `X` induced by an internal equivalence relation `(r₀, r₁ : R ⟶ X)` in `TopModelCat V`.
- `Variety.TopModelCat.isKernelPair_iff_isInducing`, `Variety.TopModelCat.isKernelPair_iff_isEmbedding`, `Variety.TopModelCat.exists_isKernelPair_iff_isInducing`, `Variety.TopModelCat.not_isBarrExact_of_exists_nonInducing_internalEqRel`: an internal equivalence relation in `TopModelCat V` is a kernel pair iff its pair map into `X × X` is a topological embedding (`IsInducing`), giving a topological criterion for failure of Barr-exactness.
- `Variety.TopModelCat.isKernelPair_algebra_pair`, `Variety.TopModelCat.isEffectiveDescent_of_isRegularEpi`, `Variety.TopModelCat.isEffectiveDescent_iff_isRegularEpi`, `Variety.TopModelCat.nonempty_monadicRightAdjoint_overPullback_iff_isRegularEpi`, `Variety.TopModelCat.isEffectiveDescent_iff_isOpenQuotientMap`, `Variety.TopModelCat.isEffectiveDescent_iff_isOpenMap_and_surjective`, `Variety.TopModelCat.isEffectiveDescent_tfae`: Johnstone–Pedicchio / Gran–Rossi Effective Descent Theorem for `TopModelCat V` under `SatisfiesBournTerms V.toQuasivariety bt`.
- `Variety.TopModelCat.isRegularEpi_initial_to_terminal`, `Variety.TopModelCat.isEffectiveDescent_initial_to_terminal`, `Variety.TopModelCat.nonempty_monadicRightAdjoint_overPullback_initial_to_terminal`: when `Nonempty (L.Term Empty)`, the initial-to-terminal morphism is open surjective, hence a regular epimorphism and an effective descent morphism.
- Positive & negative witnesses: `subCancelVariety_topModelCat_isEffectiveDescent_initial_to_terminal`, `ringVariety_topModelCat_isEffectiveDescent_initial_to_terminal`, `not_isBarrExact_ringVariety_topModelCat`.

**Literature-linked results**

- *theorem, close match* — Characterization of effective descent morphisms in TopModelCat V for varieties admitting syntactic Bourn terms: effective descent morphisms coincide with regular epimorphisms and with open surjective homomorphisms. (7 declarations; Janelidze & Tholen 1994; Janelidze, Sobral & Tholen 2003; Reiterman & Tholen 1994; Borceux & Clementino 2005)

**Sources**: [Janelidze, Sobral & Tholen 2003](https://doi.org/10.1017/cbo9781107340985.011), *Beyond Barr Exactness: Effective Descent Morphisms*; [Borceux & Clementino 2005](https://doi.org/10.1016/j.aim.2004.03.002), *Topological semi-abelian algebras*; [Borceux & Bourn 2004](https://doi.org/10.1007/978-1-4020-1962-3), *Mal'cev, Protomodular, Homological and Semi-Abelian Categories*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Janelidze & Tholen 1994](https://doi.org/10.1007/bf00878100), *Facets of descent, I*; [Reiterman & Tholen 1994](https://doi.org/10.1016/0166-8641(94)90033-7), *Effective descent maps of topological spaces*


### Topological Models of Universal Algebras: Borceux–Clementino Regularity and Protomodularity

`PaperLib.ModelTheory.UniversalAlgebra.TopologicalModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/UniversalAlgebra/TopologicalModel.lean) · 70 public theorems · 30 definitions · 1,204 lines

Topological `L`-structures `IsTopologicalStructure L M`, categorical limits and colimits in `Variety.TopModelCat V`, and the Borceux–Clementino theorems establishing openness of congruence quotient maps, regularity, and Bourn protomodularity for topological models of any variety over an algebraic first-order language `L : FirstOrder.Language.{u, v}` admitting syntactic Bourn terms.

**Main declarations**

- `IsTopologicalStructure`, `isTopologicalStructure_iff`, `Term.continuous_realize`, `Term.continuous_realize_pi`, `finestTopStruct`: continuous interpretations of function symbols and terms, closure under discrete/indiscrete topologies, `PUnit`, products, inducing homomorphisms, substructures, topology infima `sInf`, open quotient homomorphisms, and the finest compatible topology `finestTopStruct`.
- `Congruence.instTopologicalSpaceQuotient`, `Congruence.isOpenMap_toQuotient_of_bournTerms`, `Congruence.isOpenQuotientMap_toQuotient_of_bournTerms`, `Congruence.isTopologicalStructure_quotient_of_bournTerms`, `isOpenMap_of_isQuotientMap_of_bournTerms`: Borceux–Clementino openness theorem for congruence quotients and quotient homomorphisms under syntactic Bourn terms.
- `Variety.TopModelCat`, `TopModelCat.Hom`, `TopModelCat.of`, `TopModelCat.ofHom`, `TopModelCat.forgetToModelCat`, `TopModelCat.equivOfIso`, `TopModelCat.homeomorphOfIso`, `TopModelCat.isIso_iff_isHomeomorph`, `TopModelCat.punitObj`, `TopModelCat.isTerminalPUnitObj`, `TopModelCat.hasLimitsOfSize`, `TopModelCat.explicitPullbackObj`, `TopModelCat.hasCoequalizers`, `TopModelCat.hasInitial`, `TopModelCat.hasCoproducts`, `TopModelCat.hasColimitsOfSize`.
- `TopModelCat.isOpenMap_quotMk_of_satisfiesBournTerms`, `TopModelCat.isOpenQuotientMap_quotMk_of_satisfiesBournTerms`, `TopModelCat.isTopologicalStructure_quotient_of_satisfiesBournTerms`, `TopModelCat.quotientCoforkIsColimit`, `TopModelCat.isColimit_quotientCofork_of_satisfiesBournTerms`, `TopModelCat.isRegularEpi_iff_isOpenQuotientMap`, `TopModelCat.isRegularEpi_iff_isOpenMap_and_surjective`, `TopModelCat.regular_of_satisfiesBournTerms`, `TopModelCat.isBournProtomodular_of_satisfiesBournTerms`.
- Positive & negative witnesses: `ringVariety`, `subCancelVariety`, `emptyVariety` (`not_isBournProtomodular_emptyVariety_topModelCat`, `exists_not_isOpenMap_toQuotient_empty`).

**Literature-linked results**

- *theorem, close match* — Completeness and cocompleteness of TopModelCat V and the Borceux–Clementino theorems: under syntactic Bourn terms, congruence quotient maps are open and TopModelCat V is Barr-regular and Bourn-protomodular. (15 declarations; Borceux & Clementino 2005; Borceux & Clementino 2006; Borceux & Bourn 2004)

**Sources**: [Borceux & Clementino 2005](https://doi.org/10.1016/j.aim.2004.03.002), *Topological semi-abelian algebras*; [Borceux & Clementino 2006](https://doi.org/10.1016/j.topol.2004.12.010), *Topological protomodular algebras*; [Borceux & Bourn 2004](https://doi.org/10.1007/978-1-4020-1962-3), *Mal'cev, Protomodular, Homological and Semi-Abelian Categories*


### Class Operators H, S, P and Birkhoff's Variety Theorem

`PaperLib.ModelTheory.UniversalAlgebra.Variety` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/UniversalAlgebra/Variety.lean) · 115 public theorems · 22 definitions · 1,034 lines

This module develops the class operators `classH` (homomorphic images), `classS` (isomorphic copies of substructures), `classP` (isomorphic copies of indexed direct products), and their composite `classHSP` on classes of bundled `L`-structures `CategoryTheory.Bundled.{w} L.Structure`; establishes the operator calculus (`SH(K) ⊆ HS(K)`, `PS(K) ⊆ SP(K)`, `PH(K) ⊆ HP(K)`) and closure operator structure of `classHSP`; proves equational preservation under `H`, `S`, and `P` together with finitary variable reduction from arbitrary variable sets to `Fin n`; and proves Tarski's `Mod(Id(K)) = HSP(K)` identity and Birkhoff's Variety Theorem over algebraic first-order languages, concluding with separation and non-vacuity witnesses over `FirstOrder.Language.ring`.

**Main declarations**

- `FirstOrder.Language.classH`, `FirstOrder.Language.classS`, `FirstOrder.Language.classP`, `FirstOrder.Language.classHSP`: homomorphic-image, substructure-embedding, indexed-product, and composite `HSP` class operators on `Set (CategoryTheory.Bundled.{w} L.Structure)`.
- `FirstOrder.Language.FinEquation`, `FirstOrder.Language.finEquationalTheory`, `FirstOrder.Language.modelsFinEquations`, `FirstOrder.Language.IsEquationalVariety`: finitary `L`-equations, `Id(K)`, `Mod(E)` with its dual Galois connection, and equational varieties.
- `FirstOrder.Language.classS_classH_subset`, `FirstOrder.Language.classP_classS_subset`, `FirstOrder.Language.classP_classH_subset`, `FirstOrder.Language.classHSP_idem`, `FirstOrder.Language.hspClosureOperator`: operator commutation inclusions and closure structure.
- `FirstOrder.Language.classHSP_subset_modelsFinEquations_finEquationalTheory`, `FirstOrder.Language.forall_finEquationalTheory_iff_forall_equationalCongruence`: preservation of identities under `HSP` and finitary variable reduction across arbitrary variable universes.
- `FirstOrder.Language.modelsFinEquations_finEquationalTheory_eq_classHSP`, `FirstOrder.Language.isEquationalVariety_iff_eq_classHSP`, `FirstOrder.Language.isEquationalVariety_iff_closed`, `FirstOrder.Language.isEquationalVariety_tfae`: Tarski's `Mod(Id(K)) = HSP(K)` equality and Birkhoff's four-way characterization of equational varieties over algebraic languages.
- `FirstOrder.Language.RingEquationalAxiom`, `FirstOrder.Language.ringFinEquations`, `FirstOrder.Language.commRingFinEquations`, `FirstOrder.Language.ringClass`, `FirstOrder.Language.commRingClass`, `FirstOrder.Language.nontrivialRingClass`, `FirstOrder.Language.isEquationalVariety_commRingClass`, `FirstOrder.Language.not_isEquationalVariety_nontrivialRingClass`: separation witnesses over `FirstOrder.Language.ring`.

**Literature-linked results**

- *theorem, close match* — Tarski's HSP identity Mod(Id(K)) = HSP(K) (1946) and Birkhoff's Variety Theorem (1935): a class of algebraic L-structures is equationally definable iff it is closed under H, S, and P. (7 declarations; Birkhoff 1935; Tarski 1946; Burris & Sankappanavar 1981)

**Sources**: [Birkhoff 1935](https://doi.org/10.1017/s0305004100013463), *On the Structure of Abstract Algebras*; [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tarski 1946](https://doi.org/10.2307/1969039), *A Remark on Functionally Free Algebras*; [McKenzie, McNulty & Taylor 2018](https://doi.org/10.1090/chel/383.h), *Algebras, Lattices, Varieties*


