# Logic

Area `PaperLib.CategoryTheory.Logic` of DeepMind's PaperLib: 25 modules, 1,070 public theorems, 383 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ClassifierAlgebra` | 96 | Internal Truth-Value Algebra, Lawvere–Tierney Modalities, and Glivenko Booleanization |
| `CoherentHeyting` | 52 | Coherent Categories, Universal Subobject Quantification, and Heyting Categories |
| `Doctrine` | 111 | Lawvere Doctrines, Structural Mixins, and the 2-Category of Doctrines |
| `ElementaryTopos` | 44 | Power Objects, Elementary Topoi, and the Canonical Subobject Hyperdoctrine |
| `ExtensionTypeSplitting` | 22 | Universe Splitting and Strict Substitution Stability of Extension Type Formers |
| `FunctorTopos` | 11 | Functor Topoi, Finite Sets, and Finite-Diagram Categories into an Elementary Topos |
| `Hyperdoctrine` | 98 | Lawvere Hyperdoctrines, Frobenius Reciprocity, and Internal Equality |
| `ImplicativeAlgebra` | 123 | Implicative Algebras, Lambda Encoding, and Classicality |
| `ImplicativeCompleteness` | 8 | Miquel's Implicative Completeness Theorem for Set-Based Triposes |
| `InternalOrders` | 68 | Internal Relations, Preorders, Adjunctions, and Sup-Lattices |
| `KripkeJoyal` | 53 | Kripke–Joyal Forcing Semantics and Presheaf Relation Calculus |
| `MikkelsenJoin` | 11 | Mikkelsen's Internal Join Operator and Power-Object Sup-Lattices |
| `PresheafForcing` | 18 | Presheaf Classifier Evaluation and Quantifier Forcing Semantics |
| `SetTripos` | 52 | Set-Based Triposes, Classicality, Mate Duality, and the Quantifier Adjoint Calculus |
| `SetTriposModels` | 28 | Hyperdoctrine Correspondence and Power-Set and Localic Tripos Models |
| `SliceTopos` | 10 | Slice Topoi, Finite Colimits, Van Kampen Pushouts, and Sheaf Topoi |
| `SliceToposExt` | 23 | Partial Map Classifiers, Slice Subobject Classifiers, and the Fundamental Theorem of Topos Theory |
| `ToposEquivalence` | 31 | Equivalence Invariance of Elementary Topoi and Arrow Topoi |
| `ToposExactness` | 49 | Exactness of Elementary Topoi and Power-Object Functor Calculus |
| `ToposExactnessExt` | 10 | Exactness of Elementary Topoi: Initial Objects, Subobject Joins, and Binary Coproducts |
| `Tripos` | 64 | Strict Boolean Triposes |
| `TriposClassifier` | 6 | Subobject Classifier and Global Truth Values of `TriposSet P` |
| `TriposExponential` | 8 | Exponential Objects, Elementary Topos Structure, and Tripos Equivalences for `TriposSet P` |
| `TriposLimits` | 13 | Finite Limits, Subobject Restriction, and Monomorphisms in `TriposSet P` |
| `TriposToTopos` | 61 | Set-Based Triposes, Implicative Realizability, and the Tripos-to-Topos Category |

### Internal Truth-Value Algebra, Lawvere–Tierney Modalities, and Glivenko Booleanization

`PaperLib.CategoryTheory.Logic.ClassifierAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Logic/ClassifierAlgebra.lean) · 96 public theorems · 23 definitions · 1,088 lines

This module develops the internal truth-value calculus, generalized Heyting subobject structure, Lawvere–Tierney modalities, categorical Glivenko Booleanization, and the `Type u` classifier on categories with finite limits and a subobject classifier (`Subobject.Classifier C`):

- **Connectives & Heyting calculus**: `Classifier.trueConst`, `Classifier.predEquiv`, `Classifier.eqPred`, `Classifier.conjHom`, `Classifier.orderEqualizer`, `Classifier.impHom`, `Classifier.falseHom`, `Classifier.falseConst`, `Classifier.negHom`, Heyting implication `Classifier.subobjectHimp`, `Classifier.generalizedHeytingAlgebraSubobject`, and internal equality, inclusion, commutativity, associativity, idempotence, unit, and modus ponens laws.
- **Modalities, Glivenko Booleanization & `Type u` classifier**: bundled `Subobject.LawvereTierneyModality`, `Subobject.UniversalSubobjectClosure`, `LawvereTierneyModality.orderIsoUniversalClosure`, `LawvereTierneyModality.doubleNeg`, coproduct-free `LawvereTierneyModality.booleanAlgebraDoubleNegClosed`, and `Types.classifier` with `[Nontrivial]` separation (`⊥ < ⊤`) and classical collapse `doubleNeg = ⊥`.

**Main declarations**

- `CategoryTheory.Subobject.Classifier.trueConst`, `CategoryTheory.Subobject.Classifier.predEquiv`, `CategoryTheory.Subobject.Classifier.eqPred`, `CategoryTheory.Subobject.Classifier.conjHom`, `Classifier.orderEqualizer`, `Classifier.impHom`, `CategoryTheory.Subobject.Classifier.falseHom`, `CategoryTheory.Subobject.Classifier.falseConst`, `CategoryTheory.Subobject.Classifier.negHom`, `CategoryTheory.Subobject.Classifier.subobjectHimp`, `CategoryTheory.Subobject.Classifier.generalizedHeytingAlgebraSubobject`, `CategoryTheory.Subobject.Classifier.heytingAlgebraSubobject`
- `Subobject.LawvereTierneyModality`, `Subobject.UniversalSubobjectClosure`, `CategoryTheory.Subobject.LawvereTierneyModality.orderIsoUniversalClosure`, `CategoryTheory.Subobject.LawvereTierneyModality.doubleNeg`, `CategoryTheory.Subobject.LawvereTierneyModality.booleanAlgebraDoubleNegClosed`, `CategoryTheory.Types.classifier`, `CategoryTheory.Types.instHasSubobjectClassifier`, `CategoryTheory.Types.instNontrivialLawvereTierneyModality`, `CategoryTheory.Types.doubleNeg_classifier_eq_bot`

**Literature-linked results**

- *theorem, exact match* — Internal Heyting algebra structure induced by Ω, order isomorphism between Lawvere-Tierney topologies and universal closure operators, and Glivenko's theorem identifying ¬¬-closed subobjects as a Boolean algebra. (6 declarations; Mac Lane & Moerdijk 1992)

**Sources**: [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*


### Coherent Categories, Universal Subobject Quantification, and Heyting Categories

`PaperLib.CategoryTheory.Logic.CoherentHeyting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Logic/CoherentHeyting.lean) · 52 public theorems · 11 definitions · 986 lines

Subobject calculus of regular, coherent, and Heyting categories: the lax and exact existential Beck–Chevalley theorems on `CategoryTheory.Subobject`, coherent categories and bounded distributivity of subobject lattices, automatic coherence of regular finitary extensive categories, universal subobject quantification `Subobject.forall` and its dual Beck–Chevalley law, Heyting implication `Subobject.imp` with `GeneralizedHeytingAlgebra` and `HeytingAlgebra` instances on `Subobject X` and pullback preservation of Heyting connectives in regular categories, realization of universal subobject quantification from local Cartesian closure, thin bounded-lattice characterizations, and three `[Nontrivial]` poset separation witnesses (`Fin 3`, `DiamondLattice`, and `CofiniteOrFiniteSet`).

**Main declarations**

- `CategoryTheory.CommSq.subobject_exists_pullback_le`, `CategoryTheory.IsPullback.subobject_pullback_exists`: lax and exact Beck–Chevalley laws.
- `CategoryTheory.IsCoherentCategory`, `CategoryTheory.isCoherentCategory_iff`, `CategoryTheory.Subobject.pullback_bot`, `CategoryTheory.Subobject.pullback_sup`, `CategoryTheory.Subobject.pullbackBoundedLatticeHom`, `CategoryTheory.Subobject.exists_arrow_pullback_eq_inf`, `CategoryTheory.Subobject.distribLattice`, `CategoryTheory.instIsCoherentCategoryOfFinitaryExtensive`, `CategoryTheory.isCoherentCategory_of_finitaryExtensive`, `CategoryTheory.Types.isCoherentCategory`: coherent categories, distributivity, and extensivity.
- `CategoryTheory.HasUniversalSubobject`, `CategoryTheory.hasUniversalSubobject_iff`, `CategoryTheory.Subobject.forall`, `CategoryTheory.Subobject.pullbackForallAdj`, `CategoryTheory.Subobject.le_forall_iff`, `CategoryTheory.IsPullback.subobject_pullback_forall`: universal subobject quantification and dual Beck–Chevalley identity.
- `CategoryTheory.IsHeytingCategory`, `CategoryTheory.isHeytingCategory_iff`, `CategoryTheory.Subobject.imp`, `CategoryTheory.Subobject.le_imp_iff`, `CategoryTheory.Subobject.generalizedHeytingAlgebra`, `CategoryTheory.Subobject.heytingAlgebra`, `CategoryTheory.Subobject.pullback_imp`, `CategoryTheory.Subobject.pullback_himp`, `CategoryTheory.Subobject.pullback_compl`, `CategoryTheory.Subobject.pullbackHeytingHom`: Heyting categories, subobject Heyting algebras, and pullback Heyting homomorphisms.
- `CategoryTheory.ExponentiableMorphism.mono_pushforward_obj_hom`, `CategoryTheory.isLeftAdjoint_subobject_pullback_of_isExponentiable`, `CategoryTheory.Subobject.forall_obj_mk_eq_pushforward`, `CategoryTheory.hasUniversalSubobject_of_isLocallyCartesianClosed`, `CategoryTheory.isHeytingCategory_of_finitaryExtensive_of_isLocallyCartesianClosed`: locally Cartesian closed realization of universal subobject quantification and Heyting categories.
- `CategoryTheory.SemilatticeInf.instRegular`, `CategoryTheory.PartialOrder.subobjectOrderIsoIic`, `CategoryTheory.Lattice.isCoherentCategory_iff_inf_sup_left`, `CategoryTheory.DistribLattice.instIsCoherentCategory`, `CategoryTheory.DistribLattice.isHeytingCategory_iff_forall_heytingResidual_Iic`, `CategoryTheory.DistribLattice.forall_heytingResidual_of_isHeytingCategory`, `CategoryTheory.HeytingAlgebra.instIsHeytingCategory`, `CategoryTheory.isHeytingCategory_fin3`, `CategoryTheory.exists_subobject_sup_compl_ne_top_fin3`, `CategoryTheory.DiamondLattice.instBoundedOrder`, `CategoryTheory.not_isCoherentCategory_diamondLattice`, `CategoryTheory.CofiniteOrFiniteSet`, `CategoryTheory.isCoherentCategory_cofiniteOrFiniteSet`, `CategoryTheory.not_isHeytingCategory_cofiniteOrFiniteSet`: thin lattice characterizations and `[Nontrivial]` separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Existential and universal Beck-Chevalley stability, Heyting structure from finitary extensivity plus local cartesian closedness, and separation of coherent from Heyting categories via the finite/cofinite Boolean lattice. (7 declarations; Johnstone 2002)

**Sources**: [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*


### Lawvere Doctrines, Structural Mixins, and the 2-Category of Doctrines

`PaperLib.CategoryTheory.Logic.Doctrine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Logic/Doctrine.lean) · 111 public theorems · 48 definitions · 1,289 lines

This module develops general Lawvere doctrines (`CategoryTheory.Doctrine`), defined as contravariant functors `P : Cᵒᵖ ⥤ PartOrd` from a category `C` with finite products into the category of partially ordered sets and monotone functions. We build the strict 2-category of doctrines (`Doctrine.Hom` for 1-morphisms preserving finite products and `Doctrine.TwoCell` for 2-cells), together with unbundled `Prop`-valued structural mixins for primary, bottomed, bounded, join-semilattice, implicational, Heyting, Boolean, elementary, existential, and universal doctrines and their morphism preservation predicates.

**Main declarations**

- `CategoryTheory.Doctrine`, `CategoryTheory.Doctrine.fiber`, `CategoryTheory.Doctrine.reindex`: doctrines over categories with finite products and fiberwise reindexing.
- `CategoryTheory.Doctrine.Hom`, `CategoryTheory.Doctrine.TwoCell`, `CategoryTheory.Doctrine.instCategory`, `CategoryTheory.Doctrine.Hom.instCategory`: cross-universe doctrine morphisms, 2-cells, and the 2-category structure.
- `CategoryTheory.Doctrine.IsPrimary`, `CategoryTheory.Doctrine.HasBot`, `CategoryTheory.Doctrine.IsBounded`, `CategoryTheory.Doctrine.HasFiniteJoins`, `CategoryTheory.Doctrine.IsImplicative`, `CategoryTheory.Doctrine.IsHeyting`, `CategoryTheory.Doctrine.IsBoolean`, `CategoryTheory.Doctrine.IsElementary`, `CategoryTheory.Doctrine.IsExistential`, `CategoryTheory.Doctrine.IsUniversal`: unbundled structural mixins on doctrines, with canonical operations (`top`, `inf`, `bot`, `sup`, `imp`, `neg`, `eq`, `existsQuant`, `forallQuant`) and fiber order-algebra bridges.
- `CategoryTheory.Doctrine.IsElementary.reindex_diag_fst_inf_eq_le`, `CategoryTheory.Doctrine.IsElementary.eq_prod_eq`, `CategoryTheory.Doctrine.IsElementary.eq_le_reindex_swap`, `CategoryTheory.Doctrine.IsElementary.reindex_eq_trans`, `CategoryTheory.Doctrine.IsElementary.eq_le_reindex_map_prod`, `CategoryTheory.Doctrine.IsElementary.eq_unique`: fibered equality calculus (substitution, product decomposition, symmetry, transitivity, congruence, and uniqueness).
- `CategoryTheory.Doctrine.Hom.IsPrimary`, `CategoryTheory.Doctrine.Hom.HasBot`, `CategoryTheory.Doctrine.Hom.IsBounded`, `CategoryTheory.Doctrine.Hom.HasFiniteJoins`, `CategoryTheory.Doctrine.Hom.IsImplicative`, `CategoryTheory.Doctrine.Hom.IsHeyting`, `CategoryTheory.Doctrine.Hom.IsBoolean`, `CategoryTheory.Doctrine.Hom.IsElementary`, `CategoryTheory.Doctrine.Hom.IsExistential`, `CategoryTheory.Doctrine.Hom.IsUniversal`: structure-preserving doctrine morphisms closed under identity and composition.
- `CategoryTheory.Hyperdoctrine.toDoctrine`: forgetful bridge from Lawvere hyperdoctrines.

**Literature-linked results**

- *theorem, close match* — Symmetry, transitivity, and uniqueness of fibered equality in an elementary doctrine, Frobenius reciprocity for existential quantification, and duality of quantifiers in Boolean doctrines. (5 declarations; Lawvere 1970)

**Sources**: [Lawvere 1969](https://doi.org/10.1111/j.1746-8361.1969.tb01194.x), *Adjointness in Foundations*; [Lawvere 1970](https://doi.org/10.1090/pspum/017/0257175), *Equality in hyperdoctrines and comprehension schema as an adjoint functor*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Awodey 2006](https://doi.org/10.1093/acprof:oso/9780198568612.001.0001), *Category Theory*


### Power Objects, Elementary Topoi, and the Canonical Subobject Hyperdoctrine

`PaperLib.CategoryTheory.Logic.ElementaryTopos` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Logic/ElementaryTopos.lean) · 44 public theorems · 17 definitions · 937 lines

This module develops higher-order relational classification by power objects and Lawvere–Tierney elementary topoi, unifying the categorical logic hierarchy of `PaperLib.CategoryTheory.Logic.*`:

- **Power objects and elementary topoi**: `CategoryTheory.PowerObject`, `CategoryTheory.HasPowerObjects`, and `CategoryTheory.IsElementaryTopos`, together with natural relational representation `CategoryTheory.PowerObject.relEquiv`, canonical uniqueness up to isomorphism `CategoryTheory.PowerObject.uniqueUpToIso`, monicity of the singleton morphism `CategoryTheory.PowerObject.singleton`, and the bidirectional equivalence between exponential classifiers `Ω^B` (`CategoryTheory.Subobject.Classifier.powerObject`) and power objects on `⊤_ C` (`CategoryTheory.PowerObject.toClassifier`).
- **Fiber transposes, regular epimorphisms, sheaf topoi, and separation witnesses**: graph morphisms `CategoryTheory.graphHom`, fiber transposes `CategoryTheory.PowerObject.fiberTranspose` and their regular monicity for pullback-stable epimorphisms, regularity of all epimorphisms in regular categories with a subobject classifier (`CategoryTheory.isRegularEpi_of_epi`), universal subobject quantification from power objects (`CategoryTheory.instHasUniversalSubobjectOfHasPowerObjects`), elementary topos realizations for `Type u`, presheaves `Dᵒᵖ ⥤ Type w`, and Grothendieck sheaves `Sheaf J (Type w)` on essentially small sites, failure of excluded middle in the Sierpiński presheaf topos `(Fin 2)ᵒᵖ ⥤ Type 0`, and the subsingleton obstruction for thin poset categories (`Fin 2`).
- **Canonical subobject hyperdoctrine**: `CategoryTheory.Subobject.hyperdoctrine` packaging any Heyting category `C` into a Lawvere first-order `CategoryTheory.Hyperdoctrine` satisfying global Frobenius reciprocity, pullback Beck–Chevalley, and diagonal internal equality.

**Main declarations**

- `CategoryTheory.PowerObject`, `CategoryTheory.HasPowerObjects`, `CategoryTheory.hasPowerObjects_iff`, `CategoryTheory.PowerObject.of`, `CategoryTheory.IsElementaryTopos`, `CategoryTheory.isElementaryTopos_iff`, `CategoryTheory.IsElementaryTopos.ofCartesianClosed`: power objects and elementary topoi.
- `CategoryTheory.PowerObject.memSubobject`, `CategoryTheory.PowerObject.relEquiv`, `CategoryTheory.PowerObject.hom`, `CategoryTheory.PowerObject.uniqueUpToIso`, `CategoryTheory.PowerObject.singleton`, `CategoryTheory.PowerObject.mono_singleton`: natural relational representation, canonical uniqueness, and singleton monicity.
- `CategoryTheory.Subobject.Classifier.powerObject`, `CategoryTheory.instHasPowerObjectsOfIsElementaryTopos`, `CategoryTheory.PowerObject.subobjectRepresentableBy`, `CategoryTheory.PowerObject.toClassifier`, `CategoryTheory.hasSubobjectClassifier_of_powerObject_terminal`, `CategoryTheory.HasPowerObjects.hasSubobjectClassifier`: bidirectional equivalence between exponential classifiers and power objects.
- `CategoryTheory.graphHom`, `CategoryTheory.isSplitMono_graphHom`, `CategoryTheory.PowerObject.fiberTranspose`, `CategoryTheory.PowerObject.mono_fiberTranspose`, `CategoryTheory.PowerObject.isRegularMono_fiberTranspose`, `CategoryTheory.isRegularEpi_of_epi`, `CategoryTheory.isRegularEpiCategory_of_regular_of_hasSubobjectClassifier`, `CategoryTheory.instHasUniversalSubobjectOfHasPowerObjects`: fiber-transpose monicity, regular epimorphisms, and power-object universal quantification.
- `CategoryTheory.instIsElementaryToposType`, `CategoryTheory.instIsElementaryToposPresheaf`, `CategoryTheory.instIsElementaryToposSheaf`, `CategoryTheory.instRegularFunctorToTypes`, `CategoryTheory.subobjectTerminalSierpinskiOrderIsoFin3`, `CategoryTheory.exists_subobject_sup_compl_ne_top_sierpinski`, `CategoryTheory.PartialOrder.subsingleton_of_hasSubobjectClassifier`, `CategoryTheory.isLocallyCartesianClosed_fin2`, `CategoryTheory.isHeytingCategory_fin2`, `CategoryTheory.not_hasSubobjectClassifier_fin2`, `CategoryTheory.not_isElementaryTopos_fin2`: sheaf topos realizations and `[Nontrivial]` intuitionistic and poset separation witnesses.
- `CategoryTheory.Subobject.hyperdoctrine`, `CategoryTheory.Subobject.hasFrobenius_hyperdoctrine`, `CategoryTheory.Subobject.hasPullbackBeckChevalley_hyperdoctrine`, `CategoryTheory.Subobject.hyperdoctrine_lawvereEq`: canonical subobject hyperdoctrine of a Heyting category.

**Literature-linked results**

- *theorem, exact match* — Equivalence between cartesian closedness + Ω and finite limits + power objects, regularity of monomorphisms/epimorphisms, and Frobenius/Beck-Chevalley laws for the subobject hyperdoctrine. (6 declarations; Wraith 1975)

**Sources**: [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*; [Wraith 1975](https://doi.org/10.1007/bfb0061296), *Lectures on elementary topoi*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*


### Universe Splitting and Strict Substitution Stability of Extension Type Formers

`PaperLib.CategoryTheory.Logic.ExtensionTypeSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Logic/ExtensionTypeSplitting.lean) · 22 public theorems · 19 definitions · 669 lines

This module develops the categorical coherence theory of Tarski universe splittings (after Voevodsky, Lumsdaine–Warren, Awodey, and Kapulkin–Lumsdaine) for dependent extension type formers along a fixed shape morphism `j : φ ⟶ ψ` in a cartesian monoidal category:

1. **Split Tarski universes**: `CategoryTheory.SplitUniverse` equips a universal morphism `π : UEl ⟶ U` with distinguished comprehension pullbacks `compObj A ⟶ Γ` and strict code substitution `reind σ A = σ ≫ A`, yielding split cartesian lifts `qMap` and section classification `sectionEquivTerm`.
2. **Generic-context splitting of extension types**: `CategoryTheory.ExtInput`, `CategoryTheory.ExtIntroInput`, and `CategoryTheory.SplitExtensionStructure` represent extension formation and introduction data via generic contexts `UExt` and `ULam` fitting into a pullback square over `π : UEl ⟶ U`.
3. **Strict substitution stability and computation rules**: `CategoryTheory.SplitExtensionStructure.reind_extForm`, `CategoryTheory.SplitExtensionStructure.reind_extLam`, `CategoryTheory.SplitExtensionStructure.reind_extApp`, together with the boundary computation rule `extApp_comp_shape`, the `β`-rule `extApp_extLam`, the `η`-rule `extLam_decodeTerm`, and a concrete nontrivial instantiation on the Tarski universe `tarskiTypeSplitUniverse` of small types in `Type (u + 1)`.

**Main declarations**

- `CategoryTheory.SplitUniverse`, `CategoryTheory.SplitUniverse.reind`, `CategoryTheory.SplitUniverse.qMap`, `CategoryTheory.SplitUniverse.sectionEquivTerm`.
- `CategoryTheory.ExtInput`, `CategoryTheory.ExtIntroInput`, `CategoryTheory.SplitExtensionStructure`.
- `CategoryTheory.SplitExtensionStructure.extForm`, `CategoryTheory.SplitExtensionStructure.extLam`, `CategoryTheory.SplitExtensionStructure.extApp`, `CategoryTheory.SplitExtensionStructure.reind_extForm`, `CategoryTheory.SplitExtensionStructure.reind_extLam`, `CategoryTheory.SplitExtensionStructure.reind_extApp`, `CategoryTheory.SplitExtensionStructure.extApp_comp_shape`, `CategoryTheory.SplitExtensionStructure.extApp_extLam`, `CategoryTheory.SplitExtensionStructure.extLam_decodeTerm`.
- `CategoryTheory.tarskiTypeSplitUniverse`, `CategoryTheory.tarskiTypeSplitExtensionStructure`, `CategoryTheory.exists_nontrivial_tarskiTypeSplitExtensionStructure`.

**Literature-linked results**

- *theorem, close match* — Pullback-representable universal-map characterization of strict substitution stability, β-computation, and η-uniqueness for dependent/extension type formers over a natural-model universe. (7 declarations; Awodey 2018)

**Sources**: [Lumsdaine & Warren 2015](https://doi.org/10.1145/2754931), *The Local Universes Model*; [Riehl & Shulman 2017](https://doi.org/10.21136/hs.2017.06), *A type theory for synthetic ∞-categories*; [Awodey 2018](https://doi.org/10.1017/s0960129516000268), *Natural models of homotopy type theory*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Awodey 2006](https://doi.org/10.1093/acprof:oso/9780198568612.001.0001), *Category Theory*


### Functor Topoi, Finite Sets, and Finite-Diagram Categories into an Elementary Topos

`PaperLib.CategoryTheory.Logic.FunctorTopos` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Logic/FunctorTopos.lean) · 11 public theorems · 29 definitions · 1,003 lines

This module establishes the functor-category and finitary constructions of Lawvere–Tierney elementary topoi:

1. **Covariant functor categories into sets**: `CategoryTheory.Functor.subobjectClassifierToType`, `CategoryTheory.Functor.monoidalClosedToType`, `CategoryTheory.Functor.isElementaryTopos_toType`, and `CategoryTheory.Functor.isHeytingCategory_toType` for every essentially small domain `C`.
2. **The category of finite sets**: `CategoryTheory.FintypeCat.subobjectClassifier`, `CategoryTheory.FintypeCat.monoidalClosedOfCartesian`, `CategoryTheory.FintypeCat.monoidalClosed`, and `CategoryTheory.FintypeCat.isElementaryTopos`, realizing `FintypeCat.{u}` as an elementary topos with two-element truth-value object `ULift.{u} Bool`.
3. **Finite-diagram functor categories into an elementary topos**: `CategoryTheory.Functor.hasRightKanExtension_discrete_of_finCategory`, `CategoryTheory.Functor.monoidalClosedOfFinCategory`, `CategoryTheory.Functor.subobjectClassifierOfFinCategory`, `CategoryTheory.Functor.isElementaryTopos_of_finCategory`, and `CategoryTheory.Functor.isElementaryTopos_finCategory_fintypeCat`, constructing the internal hom via pointwise discrete right Kan extensions and the subobject classifier in `C ⥤ S` via finite products and equalizers of the internal conjunction order relation from `ClassifierAlgebra`.
4. **Non-Boolean separation witness**: `CategoryTheory.subobjectTerminalFin2FintypeCatOrderIsoFin3` and `CategoryTheory.exists_dense_nontrivial_subobject_fin2_fintypeCat`, showing that the subobject lattice of the terminal object in `Fin 2 ⥤ FintypeCat.{0}` is isomorphic to the three-element chain `Fin 3` and possesses a proper dense subobject.

**Main declarations**

- `CategoryTheory.Functor.subobjectClassifierToType`, `CategoryTheory.Functor.hasSubobjectClassifier_toType`, `CategoryTheory.Functor.monoidalClosedToType`, `CategoryTheory.Functor.isElementaryTopos_toType`, `CategoryTheory.Functor.instIsElementaryToposToType`, `CategoryTheory.Functor.isHeytingCategory_toType`.
- `CategoryTheory.FintypeCat.subobjectClassifier`, `CategoryTheory.FintypeCat.hasSubobjectClassifier`, `CategoryTheory.FintypeCat.monoidalClosedOfCartesian`, `CategoryTheory.FintypeCat.monoidalClosed`, `CategoryTheory.FintypeCat.isElementaryTopos`, `CategoryTheory.FintypeCat.instIsElementaryTopos`.
- `CategoryTheory.Functor.hasRightKanExtension_discrete_of_finCategory`, `CategoryTheory.Functor.monoidalClosedOfFinCategory`, `CategoryTheory.Functor.subobjectClassifierOfFinCategory`, `CategoryTheory.Functor.hasSubobjectClassifier_of_finCategory`, `CategoryTheory.Functor.isElementaryTopos_of_finCategory`, `CategoryTheory.Functor.isElementaryTopos_finCategory_fintypeCat`.
- `CategoryTheory.subobjectTerminalFin2FintypeCatOrderIsoFin3`, `CategoryTheory.exists_dense_nontrivial_subobject_fin2_fintypeCat`.

**Literature-linked results**

- *theorem, exact match* — Elementary topos structure on presheaf categories, the category FinSet of finite sets, and functor categories from finite categories into FinSet. (5 declarations; Johnstone 2002)

**Sources**: [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 1: Théorie des topos (Exposés I à IV)*


### Lawvere Hyperdoctrines, Frobenius Reciprocity, and Internal Equality

`PaperLib.CategoryTheory.Logic.Hyperdoctrine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Logic/Hyperdoctrine.lean) · 98 public theorems · 17 definitions · 980 lines

This module develops Lawvere's axiomatic theory of first-order hyperdoctrines over an arbitrary category `C`. From Heyting-algebra fibers `P.fiber X`, contravariant monotone substitution `P.reindex f : P.fiber Y →o P.fiber X`, and quantifier Galois connections `P.existsQuant f ⊣ P.reindex f ⊣ P.forallQuant f`, we derive bounded-lattice preservation, quantifier functoriality, the unconditional universal-implication law, adjoint mate duality of existential and universal Beck–Chevalley squares, Lawvere's three-way equivalence for Frobenius reciprocity, internal equality `P.lawvereEq X` with Leibniz indiscernibility, quantifier elimination, and transitivity over any `CartesianMonoidalCategory C`, and nontrivial classical, intuitionistic Kripke, and non-Frobenius models.

**Main declarations**

- `CategoryTheory.Hyperdoctrine`: Lawvere first-order hyperdoctrine over a category `C`.
- `CategoryTheory.Hyperdoctrine.SatisfiesFrobenius`, `CategoryTheory.Hyperdoctrine.HasFrobenius`, `CategoryTheory.Hyperdoctrine.HasExistentialBeckChevalley`, `CategoryTheory.Hyperdoctrine.HasUniversalBeckChevalley`, `CategoryTheory.Hyperdoctrine.HasPullbackBeckChevalley`: Frobenius reciprocity and existential, universal, and pullback Beck–Chevalley predicates.
- `CategoryTheory.Hyperdoctrine.reindexBoundedLatticeHom`, `CategoryTheory.Hyperdoctrine.reindexIsoOrderIso`, `CategoryTheory.Hyperdoctrine.forallQuant_himp_left`, `CategoryTheory.Hyperdoctrine.hasExistentialBeckChevalley_iff_hasUniversalBeckChevalley`, `CategoryTheory.Hyperdoctrine.HasPullbackBeckChevalley.reindex_forallQuant`: bounded-lattice promotion, order-isomorphism action, universal-implication law, and Beck–Chevalley mate duality.
- `CategoryTheory.Hyperdoctrine.satisfiesFrobenius_iff_map_himp`, `CategoryTheory.Hyperdoctrine.satisfiesFrobenius_iff_forallQuant_himp`, `CategoryTheory.Hyperdoctrine.satisfiesFrobenius_tfae`, `CategoryTheory.Hyperdoctrine.SatisfiesFrobenius.reindexHeytingHom`: Lawvere's three-way equivalence and bundled `HeytingHom` promotion.
- `CategoryTheory.Hyperdoctrine.lawvereEq`, `CategoryTheory.Hyperdoctrine.isPullback_diag_whiskerRight`, `CategoryTheory.Hyperdoctrine.lawvereEq_leibniz`, `CategoryTheory.Hyperdoctrine.existsQuant_fst_lawvereEq_inf_snd`, `CategoryTheory.Hyperdoctrine.forallQuant_fst_lawvereEq_himp_snd`, `CategoryTheory.Hyperdoctrine.lawvereEq_trans_of_local`, `CategoryTheory.Hyperdoctrine.lawvereEq_trans`: Lawvere equality, Leibniz indiscernibility, quantifier elimination, and internal transitivity.
- `CategoryTheory.Hyperdoctrine.powerSetHyperdoctrine`, `CategoryTheory.KripkeUpperSet`, `CategoryTheory.Hyperdoctrine.kripkeHyperdoctrine`, `CategoryTheory.Hyperdoctrine.nonFrobeniusFin3Hyperdoctrine`: classical Boolean, intuitionistic Kripke, and non-Frobenius hyperdoctrine models and nontrivial separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Equivalence of existential and universal Beck-Chevalley conditions, equivalence of Frobenius reciprocity with Heyting implication preservation, and reflexivity/symmetry/Leibniz substitutivity/transitivity of Lawvere equality. (6 declarations; Lawvere 1970)

**Sources**: [Lawvere 1969](https://doi.org/10.1111/j.1746-8361.1969.tb01194.x), *Adjointness in Foundations*; [Lawvere 1970](https://doi.org/10.1090/pspum/017/0257175), *Equality in hyperdoctrines and comprehension schema as an adjoint functor*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*


### Implicative Algebras, Lambda Encoding, and Classicality

`PaperLib.CategoryTheory.Logic.ImplicativeAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Logic/ImplicativeAlgebra.lean) · 123 public theorems · 40 definitions · 1,420 lines

This module develops Miquel's theory of implicative algebras (`CategoryTheory.ImplicativeAlgebra`), unifying complete Heyting algebras (frames) and power-set algebras over total combinatory algebras (van Oosten, 2008; Miquel, 2020) as abstract realizability structures supporting untyped $\lambda$-calculus evaluation, derived type-theoretic connectives, and classicality via Peirce's law or double-negation elimination.

**Main declarations**

- `CategoryTheory.ImplicativeAlgebra`: complete lattice equipped with an antitone-monotone implication preserving arbitrary infima in the codomain and an upward/modus-ponens closed separator containing `kComb` and `sComb`.
- `CategoryTheory.ImplicativeAlgebra.app`, `CategoryTheory.ImplicativeAlgebra.app_le_iff`, `CategoryTheory.ImplicativeAlgebra.app_mem_separator`, `CategoryTheory.ImplicativeAlgebra.kComb`, `CategoryTheory.ImplicativeAlgebra.sComb`, `CategoryTheory.ImplicativeAlgebra.iComb`: applicative adjunction, separator closure, and combinator reduction inequalities.
- `CategoryTheory.LTerm`, `CategoryTheory.LTerm.shift`, `CategoryTheory.LTerm.subst`, `CategoryTheory.LTerm.subst0`, `CategoryTheory.LTerm.eval`, `CategoryTheory.LTerm.BetaStep`, `CategoryTheory.LTerm.BetaRed`, `CategoryTheory.LTerm.BetaRed.eval_le`, `CategoryTheory.LTerm.eval_mem_separator`: de Bruijn $\lambda$-terms with constant parameters, evaluation, substitution, $\beta$-reduction monotonicity, bracket-abstraction separator soundness, standard combinators (`kLam`, `sLam`, `kbarLam`, `pLam`, `p1Lam`, `p2Lam`, `j1Lam`, `j2Lam`, `eLam`, `turingY`), and `kLam_eval`, `sLam_eval`.
- `CategoryTheory.ImplicativeAlgebra.prod`, `CategoryTheory.ImplicativeAlgebra.sum`, `CategoryTheory.ImplicativeAlgebra.iForall`, `CategoryTheory.ImplicativeAlgebra.iExists`, `CategoryTheory.ImplicativeAlgebra.entails`, `CategoryTheory.ImplicativeAlgebra.equiv`: derived product, sum, universal, and existential connectives, sound implicative typing rules, and uniform entailment/equivalence preorder.
- `CategoryTheory.ImplicativeAlgebra.ofFrame`, `CategoryTheory.ImplicativeAlgebra.ofCombinatoryAlgebra`, `CategoryTheory.ImplicativeAlgebra.IsClassical`, `CategoryTheory.ImplicativeAlgebra.isClassical_iff_dne`: frame and combinatory realizations, classicality equivalence between Peirce's law and double-negation elimination, and separation witnesses on `Bool`, `Fin 3`, and Engeler's graph model.

**Literature-linked results**

- *theorem, exact match* — Application-implication adjunction, soundness of β-reduction and pure λ-terms in separators, natural-deduction rules for second-order connectives, and characterization of classical implicative algebras via Peirce's law and double-negation elimination. (8 declarations; Miquel 2020)

**Sources**: [Miquel 2020](https://doi.org/10.1017/s0960129520000079), *Implicative algebras: a new foundation for realizability and forcing*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Miquel's Implicative Completeness Theorem for Set-Based Triposes

`PaperLib.CategoryTheory.Logic.ImplicativeCompleteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Logic/ImplicativeCompleteness.lean) · 8 public theorems · 14 definitions · 704 lines

This module proves Miquel's completeness theorem for set-based triposes under standard Lean axioms: every set-based tripos `P : CategoryTheory.SetTripos.{w, u}` over `Type u` is naturally isomorphic as a first-order hyperdoctrine over `Type u` to the implicative tripos `CategoryTheory.SetTripos.implicativeTripos A` associated with a canonical implicative algebra `A : CategoryTheory.ImplicativeAlgebra.{u}` constructed on `OrderDual (Set P.genericCarrier)`.

**Main declarations**

- `CategoryTheory.SetTripos.implicativeAlgebraOfTripos`, `CategoryTheory.SetTripos.implicativeAlgebraOfTripos_carrier`: canonical implicative algebra on `OrderDual (Set P.genericCarrier)` induced by the universal evaluation predicate of a set-based tripos `P`.
- `CategoryTheory.SetTripos.triposIsoImplicativeAlgebra`: natural hyperdoctrine isomorphism from `P.toHyperdoctrine` to `(implicativeTripos (implicativeAlgebraOfTripos P)).toHyperdoctrine`.
- `CategoryTheory.SetTripos.exists_implicativeTripos_iso`: Miquel's completeness theorem asserting that every set-based tripos over `Type u` is isomorphic to an implicative tripos.
- `CategoryTheory.SetTripos.isClassical_implicativeAlgebraOfTripos_iff`, `CategoryTheory.SetTripos.isClassical_implicativeAlgebra_implicativeTripos`, `CategoryTheory.SetTripos.powerSetTripos_implicative_bot_ne_top`, `CategoryTheory.SetTripos.isClassical_implicativeAlgebra_powerSetTripos`, `CategoryTheory.SetTripos.not_isClassical_implicativeAlgebra_fin3`, `CategoryTheory.SetTripos.exists_sup_compl_ne_top_implicative_fin3`: characterization of classicality of `implicativeAlgebraOfTripos P` by fiberwise Peirce's law, invariance under `implicativeTripos`, Boolean nontriviality on `powerSetTripos`, and non-Boolean separation on the three-element Heyting frame `Fin 3`.

**Literature-linked results**

- *theorem, exact match* — Miquel's representation theorem proving that every Set-based tripos is isomorphic to an implicative tripos, preserving classicality. (5 declarations; Miquel 2020)

**Sources**: [Miquel 2020](https://doi.org/10.1017/s0960129520000079), *Implicative algebras: a new foundation for realizability and forcing*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*


### Internal Relations, Preorders, Adjunctions, and Sup-Lattices

`PaperLib.CategoryTheory.Logic.InternalOrders` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Logic/InternalOrders.lean) · 68 public theorems · 17 definitions · 1,151 lines

This module develops the calculus of internal relations, preordered objects, internal adjunctions, monads, comonads, and segment morphisms on power objects in categories with finite limits (in particular regular categories and elementary topoi):

- **Internal relation calculus**: pullback characterization `Subobject.factors_iff_pullback_eq_top`, opposite relation `Subobject.relOp`, relational composition `Subobject.relComp`, reflexivity `Subobject.IsReflexiveRel`, symmetry `Subobject.IsSymmetricRel`, transitivity `Subobject.IsTransitiveRel`, preorders `Subobject.IsPreorderRel`, equivalence relations `Subobject.IsEquivRel`, equivalence with Mathlib's `CategoryTheory.EquivalenceRelation` (`Subobject.isEquivRel_iff_isEquivalenceRelation`), classifying predicates `Subobject.relPred`, and `PowerObject.leRelSubobject`.
- **Upsegment and downsegment morphisms and membership characterization**: `PowerObject.prod_lift_memPred_eq_trueConst_iff`, `PowerObject.prod_lift_comp_memPred_eq_trueConst_iff`, `PowerObject.downsegment`, `PowerObject.upsegment`, `PowerObject.downsegment_diag_eq_singleton`, and `PowerObject.IsSymmetricRel.upsegment_eq_downsegment`.
- **Internal monotonicity, adjunctions, monads, comonads, and sup-lattices**: `Subobject.IsInternalMonotone`, `Subobject.IsInternalAdjunction`, `Subobject.IsInternalComonad`, `Subobject.IsInternalMonad`, functoriality and internal adjunctions `∃_f ⊣ P(f) ⊣ ∀_f` on power objects, and internal sup-lattices and sup-lattice homomorphisms (`Subobject.IsInternalSupLattice`, `Subobject.IsInternalSupLatticeHom`).

**Main declarations**

- `CategoryTheory.Subobject.factors_iff_pullback_eq_top`, `CategoryTheory.Subobject.relOp`, `CategoryTheory.Subobject.relComp`, `CategoryTheory.Subobject.IsReflexiveRel`, `CategoryTheory.Subobject.IsSymmetricRel`, `CategoryTheory.Subobject.IsTransitiveRel`, `CategoryTheory.Subobject.IsPreorderRel`, `CategoryTheory.Subobject.IsEquivRel`, `CategoryTheory.Subobject.isEquivRel_iff_isEquivalenceRelation`, `CategoryTheory.Subobject.relPred`, `CategoryTheory.Subobject.prod_lift_relPred_eq_trueConst_iff`, `CategoryTheory.PowerObject.leRelSubobject`, `CategoryTheory.PowerObject.isPreorderRel_leRelSubobject`
- `CategoryTheory.PowerObject.prod_lift_memPred_eq_trueConst_iff`, `CategoryTheory.PowerObject.prod_lift_comp_memPred_eq_trueConst_iff`, `CategoryTheory.PowerObject.downsegment`, `CategoryTheory.PowerObject.upsegment`, `CategoryTheory.PowerObject.downsegment_diag_eq_singleton`, `CategoryTheory.PowerObject.IsSymmetricRel.upsegment_eq_downsegment`
- `CategoryTheory.Subobject.IsInternalMonotone`, `CategoryTheory.Subobject.IsInternalAdjunction`, `CategoryTheory.Subobject.IsInternalComonad`, `CategoryTheory.Subobject.IsInternalMonad`, `CategoryTheory.Subobject.IsInternalSupLattice`, `CategoryTheory.Subobject.IsInternalSupLatticeHom`
- `CategoryTheory.PowerObject.invImage_isInternalMonotone`, `CategoryTheory.PowerObject.downsegment_isInternalMonotone`, `CategoryTheory.PowerObject.upsegment_isInternalMonotone`, `CategoryTheory.PowerObject.existsImage_isInternalMonotone`, `CategoryTheory.PowerObject.forallImage_isInternalMonotone`, `CategoryTheory.PowerObject.isInternalAdjunction_existsImage_invImage`, `CategoryTheory.PowerObject.isInternalAdjunction_invImage_forallImage`

**Literature-linked results**

- *theorem, close match* — Internal partial-order axioms on power objects and internal adjointness of existential and universal image morphisms with inverse image. (5 declarations; Osius 1975)

**Sources**: [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Osius 1975](https://doi.org/10.1007/bfb0061299), *Logical and set theoretical tools in elementary topoi*; [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*


### Kripke–Joyal Forcing Semantics and Presheaf Relation Calculus

`PaperLib.CategoryTheory.Logic.KripkeJoyal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Logic/KripkeJoyal.lean) · 53 public theorems · 7 definitions · 1,310 lines

This module develops internal Kripke–Joyal forcing semantics in elementary topoi (and categories with finite limits and a subobject classifier) together with pointwise relations and representable forcing in presheaf categories:

- **Abstract Kripke–Joyal forcing (`Subobject.Classifier.Forces`)**: forcing of truth constants, equality `eqPred`, relations `relPred`, membership `memPred`, inclusion `lePred`, conjunction `conjHom`, implication `impHom`, falsehood `falseConst`, negation `negHom`, universal and existential quantification `forallProp`, `existsProp`, closed quantifiers `PowerObject.forallMor`, `PowerObject.existsMor`, elementwise subset containment, direct image `PowerObject.existsImage`, and Mikkelsen's internal join `PowerObject.bigvee`.
- **Presheaf relations**: componentwise relations `Subobject.presheafComponentRel`, natural relation construction `Subobject.ofPointwiseRel`, component subobjects `Subobject.presheafComponentSubobject`, and pointwise characterizations of reflexivity, symmetry, transitivity, preorders, and equivalence relations in `K ⥤ Type w`.
- **Presheaf representable forcing**: evaluation of `Presheaf.classifier D` forcing on representables `uliftYoneda.obj c`, projective splitting of representables, and existential forcing at representables.

**Main declarations**

- `CategoryTheory.Subobject.Classifier.Forces`, `CategoryTheory.Subobject.Classifier.forces_iff_factors`, `CategoryTheory.Subobject.Classifier.forces_eqPred_iff`, `CategoryTheory.Subobject.Classifier.forces_relPred_iff`, `CategoryTheory.Subobject.Classifier.forces_memPred_iff`, `CategoryTheory.Subobject.Classifier.forces_lePred_iff`, `CategoryTheory.Subobject.Classifier.forces_conjHom_iff`, `CategoryTheory.Subobject.Classifier.forces_impHom_iff`, `CategoryTheory.Subobject.Classifier.forces_falseConst_iff`, `CategoryTheory.Subobject.Classifier.forces_negHom_iff`
- `CategoryTheory.Subobject.Classifier.forallProp`, `CategoryTheory.Subobject.Classifier.existsProp`, `CategoryTheory.Subobject.Classifier.forces_forallProp_iff`, `CategoryTheory.Subobject.Classifier.forces_forallMor_iff`, `CategoryTheory.Subobject.Classifier.lePred_eq_forallProp`, `CategoryTheory.Subobject.Classifier.forces_existsProp_iff`, `CategoryTheory.Subobject.Classifier.forces_existsMor_iff`, `CategoryTheory.Subobject.Classifier.forces_existsImage_iff`, `CategoryTheory.Subobject.Classifier.forces_memPred_bigvee_iff`, `CategoryTheory.Subobject.Classifier.predTranspose_comp_forallMor_eq_forallProp`, `CategoryTheory.Subobject.Classifier.predTranspose_comp_existsMor_eq_existsProp`
- `CategoryTheory.Subobject.presheafComponentRel`, `CategoryTheory.Subobject.presheafComponentLift`, `CategoryTheory.Subobject.presheafComponentSubobject`, `CategoryTheory.Subobject.ofPointwiseRel`, `CategoryTheory.Subobject.isReflexiveRel_iff_pointwise`, `CategoryTheory.Subobject.isSymmetricRel_iff_pointwise`, `CategoryTheory.Subobject.isTransitiveRel_iff_pointwise`, `CategoryTheory.Subobject.isPreorderRel_iff_pointwise`, `CategoryTheory.Subobject.isEquivRel_iff_pointwise`, `CategoryTheory.Subobject.isEquivRel_iff_pointwise_subobject`, `CategoryTheory.Subobject.isEquivRel_iff_equivalence_pointwise`
- `CategoryTheory.Subobject.Classifier.presheaf_forces_iff`, `CategoryTheory.Subobject.Classifier.presheaf_forces_uliftYoneda_iff`, `CategoryTheory.Subobject.Classifier.presheaf_forces_uliftYoneda_iff_mem_range`, `CategoryTheory.Subobject.Classifier.presheaf_epi_from_uliftYoneda_split`, `CategoryTheory.Subobject.Classifier.presheaf_forces_existsProp_uliftYoneda_iff`

**Literature-linked results**

- *theorem, exact match* — Kripke-Joyal forcing clauses for conjunction, implication, negation, universal quantification, and epimorphic local-witness existential quantification, specialized to presheaf topoi. (8 declarations; Mac Lane & Moerdijk 1992)

**Sources**: [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*; Borceux 1994, *Handbook of Categorical Algebra: Volume 3, Sheaf Theory*


### Mikkelsen's Internal Join Operator and Power-Object Sup-Lattices

`PaperLib.CategoryTheory.Logic.MikkelsenJoin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Logic/MikkelsenJoin.lean) · 11 public theorems · 4 definitions · 477 lines

This module constructs Mikkelsen's internal join (union) operator on power objects in any regular category with finite limits and power objects (in particular any elementary topos), establishes its internal Kripke–Joyal membership characterization, and derives the internal adjunction `⋁ ⊣ ↓` making every power object `P_X.obj` an internal sup-lattice:

- **Internal join on truth values**: `Subobject.Classifier.bigveeOmega`, evaluating a family of truth values at `true`, together with its compatibility with `PowerObject.toOmegaIso`.
- **Mikkelsen internal join on power objects**: `PowerObject.bigveeSourceMap`, `PowerObject.bigveeClassifyingMap`, `PowerObject.bigvee`, and the reduction identity `PowerObject.prod_lift_bigvee_comp_memPred`.
- **Forcing semantics and internal sup-lattice adjunction**: `PowerObject.comp_bigvee_memPred_eq_trueConst_iff`, `PowerObject.bigvee_isInternalMonotone`, `PowerObject.isInternalAdjunction_bigvee_downsegment`, and `PowerObject.isInternalSupLattice`.

**Main declarations**

- `CategoryTheory.Subobject.Classifier.bigveeOmega`, `CategoryTheory.Subobject.Classifier.comp_bigveeOmega`, `CategoryTheory.Subobject.Classifier.bigveeOmega_comp_toOmegaIso_inv`
- `CategoryTheory.PowerObject.bigveeSourceMap`, `CategoryTheory.PowerObject.bigveeClassifyingMap`, `CategoryTheory.PowerObject.bigvee`, `CategoryTheory.PowerObject.prod_lift_bigvee_comp_memPred`
- `CategoryTheory.PowerObject.comp_bigvee_memPred_eq_trueConst_iff`, `CategoryTheory.PowerObject.bigvee_isInternalMonotone`, `CategoryTheory.PowerObject.isInternalAdjunction_bigvee_downsegment`, `CategoryTheory.PowerObject.isInternalSupLattice`

**Literature-linked results**

- *theorem, exact match* — Mikkelsen's theorem that ⋁ : P(P(X)) ⟶ P(X) is internally left adjoint to principal downsegment ↓ : P(X) ⟶ P(P(X)), making every power object an internal complete sup-lattice. (4 declarations; Mikkelsen 1976)

**Sources**: [Mikkelsen 1976](https://openalex.org/W1578388380), *Lattice theoretic and logical aspects of elementary topoi*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*


### Presheaf Classifier Evaluation and Quantifier Forcing Semantics

`PaperLib.CategoryTheory.Logic.PresheafForcing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Logic/PresheafForcing.lean) · 18 public theorems · 2 definitions · 579 lines

This module evaluates classifying morphisms, equality and relation predicates, truth-value connectives (`∧`, `⇒`), and universal quantification (`∀`) in categories of presheaves `Dᵒᵖ ⥤ Type (max u v)` with the canonical subobject classifier `Presheaf.classifier D`:

- **Classifying morphisms and predicates**: sieve membership characterizations of `(Presheaf.classifier D).χ m`, `Subobject.relPred`, `Subobject.Classifier.eqPred`, and representable equality forcing.
- **Truth-value connectives and power-object components**: componentwise formulas for `conjHom`, `impHom`, and the representable identification `P_X.obj(c) ≃ (X × y(c) ⟶ Ω)`.
- **Universal quantification in presheaves**: representable forcing semantics of `forallProp`, componentwise sieve formulas, the Mac Lane–Moerdijk `sSup` formula, and evaluation of closed universal quantification `P_Y.predTranspose _ (prod.fst ≫ φ) ≫ P_Y.forallMor _`.

**Main declarations**

- `CategoryTheory.Subobject.Classifier.presheaf_χ_mem_iff`, `CategoryTheory.Subobject.Classifier.presheaf_relPred_mem_iff`, `CategoryTheory.Subobject.Classifier.presheaf_relPred_mem_iff_presheafComponentRel`, `CategoryTheory.Subobject.Classifier.presheaf_eqPred_mem_iff`, `CategoryTheory.Subobject.Classifier.presheaf_forces_eqPred_uliftYoneda_iff`
- `CategoryTheory.Subobject.Classifier.presheaf_conjHom_app`, `CategoryTheory.Subobject.Classifier.presheaf_impHom_mem_iff_pullback_le`, `CategoryTheory.Subobject.Classifier.presheaf_impHom_mem_iff`, `CategoryTheory.Subobject.Classifier.presheaf_impHom_eq_top_iff`, `CategoryTheory.Subobject.Classifier.presheafPowerObjectObjEquiv`
- `CategoryTheory.Subobject.Classifier.presheaf_forces_forallProp_uliftYoneda_iff`, `CategoryTheory.Subobject.Classifier.presheaf_forallProp_mem_iff`, `CategoryTheory.Subobject.Classifier.presheaf_forallProp_app_eq_sSup`, `CategoryTheory.Subobject.Classifier.presheaf_forallProp_terminal_app`, `CategoryTheory.Subobject.Classifier.presheaf_forallProp_terminal_mem_iff`, `CategoryTheory.Subobject.Classifier.presheaf_predTranspose_comp_forallMor_terminal_app`, `CategoryTheory.Subobject.Classifier.presheaf_predTranspose_comp_forallMor_terminal_mem_iff`

**Literature-linked results**

- *theorem, exact match* — Explicit sieve-membership Kripke-Joyal forcing formulas for equality, implication, and universal quantification in presheaf topoi. (5 declarations; Mac Lane & Moerdijk 1992)

**Sources**: [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*; Borceux 1994, *Handbook of Categorical Algebra: Volume 3, Sheaf Theory*


### Set-Based Triposes, Classicality, Mate Duality, and the Quantifier Adjoint Calculus

`PaperLib.CategoryTheory.Logic.SetTripos` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Logic/SetTripos.lean) · 52 public theorems · 13 definitions · 704 lines

Formalizes the categorical and order-theoretic foundations of `Set`-based triposes (Hyland–Johnstone–Pitts), natural isomorphisms of triposes, classicality and Peirce's law, Frobenius reciprocity and Beck–Chevalley mate duality, and the covariant quantifier adjoint calculus over `Type u` under standard Lean axioms.

**Main declarations**

- **Reindexing, generic predicates, and `Set`-based triposes**: `SetTripos.reindex`, `SetTripos.reindex_def`, `SetTripos.reindex_apply`, `SetTripos.reindex_id`, `SetTripos.reindex_comp`, `SetTripos.IsGenericPredicate`, `SetTripos.isGenericPredicate_iff`, `CategoryTheory.IsSetTripos`, `SetTripos.existsMap`, `SetTripos.forallMap`, `SetTripos.galoisConnection_existsMap`, `SetTripos.galoisConnection_forallMap`, `SetTripos.existsMap_le_iff`, `SetTripos.le_forallMap_iff`, `SetTripos.existsMap_eq_of_galoisConnection`, `SetTripos.forallMap_eq_of_galoisConnection`, `SetTripos.existsMap_reindex_of_isPullback`, `SetTripos.forallMap_reindex_of_isPullback`, `SetTripos.genericObj`, `SetTripos.genericPred`, `SetTripos.isGenericPredicate_genericPred`.
- **Isomorphisms, classical triposes, and Beck–Chevalley mate duality**: `SetTripos.natIsoOfOrderIso`, `SetTripos.orderIsoOfNatIso`, `SetTripos.orderIsoOfNatIso_reindex`, `SetTripos.orderIsoOfNatIso_symm_reindex`, `CategoryTheory.IsSetTripos.of_iso`, `CategoryTheory.IsClassicalSetTripos`, `CategoryTheory.IsClassicalSetTripos.peirce`, `CategoryTheory.isClassicalSetTripos_iff_peirce`, `CategoryTheory.instIsClassicalSetTriposCompForget`, `SetTripos.boolNatIsoOfHeytIso`, `SetTripos.frobenius_iff_map_himp`, `SetTripos.exists_beckChevalley_iff_forall_beckChevalley`, `SetTripos.forall_pullback_exists_beckChevalley_iff_forall_beckChevalley`, `CategoryTheory.IsSetTripos.ofExistsBeckChevalley`.
- **Quantifier adjoint calculus**: `SetTripos.existsMap_id`, `SetTripos.existsMap_comp`, `SetTripos.forallMap_id`, `SetTripos.forallMap_comp`, `SetTripos.existsFunctor`, `SetTripos.forallFunctor`, `SetTripos.existsMap_sup`, `SetTripos.existsMap_bot`, `SetTripos.forallMap_inf`, `SetTripos.forallMap_top`, `SetTripos.existsMap_inf_reindex`, `SetTripos.forallMap_reindex_himp`, `SetTripos.existsMap_of_leftInverse_of_rightInverse`, `SetTripos.forallMap_of_leftInverse_of_rightInverse`, `SetTripos.existsMap_eq_forallMap_of_bijective`, `SetTripos.existsMap_reindex_of_hasRightInverse`, `SetTripos.forallMap_reindex_of_hasRightInverse`, `SetTripos.reindex_existsMap_of_hasLeftInverse`, `SetTripos.reindex_forallMap_of_hasLeftInverse`, `SetTripos.iso_hom_existsMap`, `SetTripos.iso_hom_forallMap`.

**Literature-linked results**

- *theorem, exact match* — Automatic Frobenius reciprocity from Heyting-homomorphism reindexing, equivalence of existential and universal Beck-Chevalley conditions, and Peirce-law characterization of classical Set-triposes. (5 declarations; Hyland, Johnstone & Pitts 1980)

**Sources**: [Hyland, Johnstone & Pitts 1980](https://doi.org/10.1017/s0305004100057534), *Tripos theory*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*


### Hyperdoctrine Correspondence and Power-Set and Localic Tripos Models

`PaperLib.CategoryTheory.Logic.SetTriposModels` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Logic/SetTriposModels.lean) · 28 public theorems · 13 definitions · 510 lines

Establishes the two-sided bridge between `Set`-based triposes (`CategoryTheory.IsSetTripos`) and Lawvere first-order hyperdoctrines (`CategoryTheory.Hyperdoctrine`) over `Type u` equipped with Frobenius reciprocity, pullback Beck–Chevalley, and a generic predicate, together with the canonical classical power-set tripos and complete Heyting algebra (`Order.Frame`) localic triposes and a concrete non-classical three-element frame separation model, under standard Lean axioms.

**Main declarations**

- **Equivalence bridge with `CategoryTheory.Hyperdoctrine (Type u)`**: `SetTripos.toHyperdoctrine`, `SetTripos.toHyperdoctrine_fiber`, `SetTripos.toHyperdoctrine_reindex_apply`, `SetTripos.toHyperdoctrine_existsQuant_apply`, `SetTripos.toHyperdoctrine_forallQuant_apply`, `SetTripos.hasFrobenius_toHyperdoctrine`, `SetTripos.hasPullbackBeckChevalley_toHyperdoctrine`, `CategoryTheory.Hyperdoctrine.toHeytFunctor`, `CategoryTheory.Hyperdoctrine.toHeytFunctor_obj`, `CategoryTheory.Hyperdoctrine.reindex_toHeytFunctor`, `CategoryTheory.Hyperdoctrine.isSetTripos_toHeytFunctor_iff`, `CategoryTheory.Hyperdoctrine.existsMap_toHeytFunctor`, `CategoryTheory.Hyperdoctrine.forallMap_toHeytFunctor`, `SetTripos.toHeytFunctorToHyperdoctrineIso`.
- **Classical power-set tripos**: `SetTripos.powerSetBoolFunctor`, `SetTripos.powerSetBoolFunctor_obj`, `SetTripos.powerSetBoolFunctor_map_apply`, `SetTripos.powerSetFunctor`, `SetTripos.powerSetFunctor_def`, `SetTripos.powerSetFunctor_obj`, `SetTripos.reindex_powerSetFunctor`, `SetTripos.instIsSetTriposPowerSetFunctor`, `SetTripos.instIsSetTriposPowerSetBoolFunctorCompForget`, `SetTripos.instIsClassicalSetTriposPowerSetFunctor`, `SetTripos.existsMap_powerSetFunctor`, `SetTripos.forallMap_powerSetFunctor`, `SetTripos.isGenericPredicate_powerSetFunctor`.
- **Complete Heyting algebra (`Order.Frame`) tripos and intuitionistic separation**: `SetTripos.frameReindexHom`, `SetTripos.frameReindexHom_apply`, `SetTripos.frameFunctor`, `SetTripos.frameFunctor_obj`, `SetTripos.reindex_frameFunctor`, `SetTripos.instIsSetTriposFrameFunctor`, `SetTripos.existsMap_frameFunctor`, `SetTripos.forallMap_frameFunctor`, `SetTripos.isGenericPredicate_frameFunctor`, `SetTripos.isClassicalSetTripos_frameFunctor_iff`, `SetTripos.instFrameULiftFinThree`, `SetTripos.finThreeFrameFunctor`, `SetTripos.instIsSetTriposFinThreeFrameFunctor`, `SetTripos.not_isClassicalSetTripos_finThreeFrameFunctor`, `SetTripos.nontrivial_finThreeFrameFunctor_obj`.

**Literature-linked results**

- *theorem, close match* — Verification of the Set-tripos axioms for powerset and frame-valued triposes and characterization of classicality of H-valued triposes via Booleanity of the frame H. (5 declarations; Pitts 1999)

**Sources**: [Hyland, Johnstone & Pitts 1980](https://doi.org/10.1017/s0305004100057534), *Tripos theory*; [Pitts 1999](https://doi.org/10.1016/s1571-0661(04)00107-0), *Tripos Theory in Retrospect*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*


### Slice Topoi, Finite Colimits, Van Kampen Pushouts, and Sheaf Topoi

`PaperLib.CategoryTheory.Logic.SliceTopos` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Logic/SliceTopos.lean) · 10 public theorems · 6 definitions · 1,456 lines

This module establishes exactness, Cartesian closure, slice local Cartesian closure, colimit universality, adhesiveness, and arbitrary-site sheaf topos realization for Lawvere–Tierney elementary topoi under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- **Coequalizers and finite colimits**: impredicative Mikkelsen–Beck construction of coequalizers (`CategoryTheory.hasCoequalizers_of_isElementaryTopos`) and finite cocompleteness (`CategoryTheory.hasFiniteColimits_of_isElementaryTopos`).
- **Cartesian closure and slice topoi**: internal functional-relation exponentials from power objects (`CategoryTheory.isCartesianClosed_of_hasPowerObjects`), power objects on `Over X`, local Cartesian closure (`CategoryTheory.isLocallyCartesianClosed_of_isElementaryTopos`), and pullback adjunction (`CategoryTheory.Over.isLeftAdjoint_pullback_of_isElementaryTopos`).
- **Universal colimits and adhesiveness**: universality of all existing colimits (`CategoryTheory.hasUniversalColimitsOfShape_of_isElementaryTopos`, `CategoryTheory.isUniversalColimit_of_isElementaryTopos`), Johnstone A2.4.3 pushouts along monomorphisms (`CategoryTheory.isPullback_and_mono_of_isPushout_mono_of_isElementaryTopos`), and adhesiveness (`CategoryTheory.adhesive_of_isElementaryTopos`).
- **Arbitrary-site sheaf topoi**: elementary topos structure on `Sheaf J (Type (max u v))` without smallness hypotheses on `D` (`CategoryTheory.isElementaryTopos_sheaf`).

**Main declarations**

- `CategoryTheory.hasCoequalizers_of_isElementaryTopos`
- `CategoryTheory.hasFiniteColimits_of_isElementaryTopos`
- `CategoryTheory.isCartesianClosed_of_hasPowerObjects`
- `CategoryTheory.isLocallyCartesianClosed_of_isElementaryTopos`
- `CategoryTheory.Over.isLeftAdjoint_pullback_of_isElementaryTopos`
- `CategoryTheory.hasUniversalColimitsOfShape_of_isElementaryTopos`
- `CategoryTheory.isUniversalColimit_of_isElementaryTopos`
- `CategoryTheory.isPullback_and_mono_of_isPushout_mono_of_isElementaryTopos`
- `CategoryTheory.adhesive_of_isElementaryTopos`
- `CategoryTheory.isElementaryTopos_sheaf`

**Literature-linked results**

- *theorem, exact match* — Paré-Mikkelsen theorem that every Lawvere-Tierney elementary topos has coequalizers and all finite colimits. (2 declarations; Mikkelsen 1976)
- *theorem, exact match* — Cartesian closedness from power objects, local cartesian closedness, universality of colimits, and elementary-topos structure on categories of sheaves Sh(C, J). (4 declarations; Mac Lane & Moerdijk 1992)
- *theorem, exact match* — Lack-Sobociński theorem that every elementary topos is adhesive (pushouts along monomorphisms are van Kampen pullback squares with monic opposite legs). (2 declarations; Lack & Sobociński 2004)

**Sources**: [Mikkelsen 1976](https://openalex.org/W1578388380), *Lattice theoretic and logical aspects of elementary topoi*; [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*; Lack & Sobociński 2004, *Adhesive categories*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*


### Partial Map Classifiers, Slice Subobject Classifiers, and the Fundamental Theorem of Topos Theory

`PaperLib.CategoryTheory.Logic.SliceToposExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Logic/SliceToposExt.lean) · 23 public theorems · 10 definitions · 1,102 lines

This module develops partial map classifiers in categories with finite limits, constructs partial map classifiers in any Lawvere–Tierney elementary topos via single-valued subobjects of power objects, constructs the canonical subobject classifier on any slice category `Over P`, establishes exponentiability of all morphisms and local Cartesian closure of any elementary topos, and proves the Fundamental Theorem of Topos Theory: every slice `Over P` of an elementary topos is again an elementary topos.

**Main declarations**

- `CategoryTheory.PartialMapClassifier`: universal classifier `classifier` ($\widetilde{B}$) with monomorphism `eta : B ⟶ classifier` classifying partial maps `(m : U ⟶ R, f : U ⟶ B)` via unique pullback extensions `ext m f : R ⟶ classifier`, together with comparison morphisms `hom` and canonical uniqueness `uniqueUpToIso`.
- `CategoryTheory.Subobject.Classifier.partialMapClassifier`, `CategoryTheory.Subobject.Classifier.partialMapClassifier_classifier_mono_to_powerObject`, `CategoryTheory.IsElementaryTopos.partialMapClassifier`: construction of partial map classifiers in an elementary topos as the equalizer in `Ω^B` cutting out single-valued predicates.
- `CategoryTheory.Subobject.Classifier.over`, `CategoryTheory.Over.subobjectClassifier`, `CategoryTheory.Over.subobjectClassifierΩIsoStar`, `CategoryTheory.Over.hasSubobjectClassifier`: canonical subobject classifier on `Over P` with truth-value object `Limits.prod.fst : Limits.prod P Ω ⟶ P` (isomorphic to `(Over.star P).obj Ω`).
- `CategoryTheory.IsElementaryTopos.chosenPullbacksAlong`, `CategoryTheory.IsElementaryTopos.exponentiableMorphism`, `CategoryTheory.IsElementaryTopos.isLocallyCartesianClosed`: exponentiability of every morphism via partial map classifiers and local Cartesian closure of every elementary topos.
- `CategoryTheory.IsElementaryTopos.over`, `CategoryTheory.Over.instIsElementaryTopos`, `CategoryTheory.Over.isElementaryTopos_bool_witness`: the Fundamental Theorem of Topos Theory for slice categories `Over P`, together with the nontrivial slice witness `Over (Bool : Type 0)`.

**Literature-linked results**

- *theorem, exact match* — Fundamental theorem of topos theory: every elementary topos classifies partial maps, is locally cartesian closed, and has elementary-topos slices C/P. (4 declarations; Wraith 1975)

**Sources**: [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Wraith 1975](https://doi.org/10.1007/bfb0061296), *Lectures on elementary topoi*; [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*


### Equivalence Invariance of Elementary Topoi and Arrow Topoi

`PaperLib.CategoryTheory.Logic.ToposEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Logic/ToposEquivalence.lean) · 31 public theorems · 3 definitions · 422 lines

This module establishes the invariance of subobject classifiers and Lawvere–Tierney elementary topoi under equivalence of categories, identifies the arrow category `Arrow C` with the finite diagram category `Fin 2 ⥤ C`, and deduces that `Arrow C` is an elementary topos whenever `C` is an elementary topos (in particular for `Arrow FintypeCat.{u}` and `Arrow (Type u)`), together with a thin-poset non-topos witness `Arrow (Fin 2)`. All results hold under standard Lean axioms.

**Main declarations**

- `CategoryTheory.Subobject.Classifier.pullbackOfEquivalence`, `CategoryTheory.Subobject.Classifier.pullbackOfEquivalence_def`, `CategoryTheory.Subobject.Classifier.pullbackOfEquivalence_Ω₀`, `CategoryTheory.Subobject.Classifier.pullbackOfEquivalence_Ω`, `CategoryTheory.Subobject.Classifier.pullbackOfEquivalence_truth`, `CategoryTheory.Subobject.Classifier.pullbackOfEquivalence_χ₀`, `CategoryTheory.Subobject.Classifier.pullbackOfEquivalence_χ`: pullback of a subobject classifier along a categorical equivalence `e : C ≌ D`.
- `CategoryTheory.HasSubobjectClassifier.ofEquivalence`, `CategoryTheory.HasSubobjectClassifier.iff_ofEquivalence`: invariance of `HasSubobjectClassifier` under equivalence of categories.
- `CategoryTheory.IsElementaryTopos.ofEquivalence`, `CategoryTheory.IsElementaryTopos.iff_ofEquivalence`: invariance of `IsElementaryTopos` under equivalence of categories.
- `CategoryTheory.Arrow.equivalenceFin2Functor` and its simp API: explicit categorical equivalence `Arrow C ≌ (Fin 2 ⥤ C)`.
- `CategoryTheory.Arrow.isElementaryTopos_of_isElementaryTopos`, `CategoryTheory.Arrow.instIsElementaryTopos`, `CategoryTheory.Arrow.isElementaryTopos_fintypeCat`, `CategoryTheory.Arrow.isElementaryTopos_type`: elementary topos structure on arrow categories `Arrow C`, `Arrow FintypeCat.{u}`, and `Arrow (Type u)`.
- `CategoryTheory.Arrow.not_hasSubobjectClassifier_fin2`, `CategoryTheory.Arrow.not_isElementaryTopos_fin2`: thin-poset separation witnesses showing that `Arrow (Fin 2)` admits no subobject classifier and is not an elementary topos.

**Literature-linked results**

- *theorem, close match* — Equivalence invariance of subobject classifiers and elementary-topos structure, and the Artin-Wraith arrow-topos theorem that Arrow(E) is an elementary topos whenever E is. (5 declarations; Johnstone 2002)

**Sources**: [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*


### Exactness of Elementary Topoi and Power-Object Functor Calculus

`PaperLib.CategoryTheory.Logic.ToposExactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Logic/ToposExactness.lean) · 49 public theorems · 17 definitions · 1,236 lines

This module derives colimit-free exactness properties for categories with finite limits and power objects (and hence for all Lawvere–Tierney elementary topoi), together with the predicate, image, and quantifier adjunction calculus on `CategoryTheory.PowerObject`:

- **Exactness without colimits**: pullback stability of epimorphisms (`CategoryTheory.epi_pullback_snd_of_epi_of_hasPowerObjects`), impredicative strong-epimorphism–monomorphism factorizations and images (`CategoryTheory.hasStrongEpiMonoFactorisations_of_hasPowerObjects`, `CategoryTheory.hasImagesOfHasPowerObjects`), coequalizers of kernel pairs (`CategoryTheory.hasCoequalizer_of_isKernelPair_of_hasPowerObjects`), and regularity (`CategoryTheory.regularOfHasPowerObjects`, `CategoryTheory.regularOfIsElementaryTopos`, `CategoryTheory.isRegularEpiCategory_of_hasPowerObjects`).
- **Power-object predicate calculus and quantifier adjunctions**: predicate membership `CategoryTheory.PowerObject.memPred`, natural predicate transposition `CategoryTheory.PowerObject.predEquiv`, internal conjunction `PowerObject.conjHom`, implication `PowerObject.impHom`, truth `PowerObject.topHom`, and order predicate `PowerObject.lePred`, inverse image `PowerObject.invImage`, existential direct image `PowerObject.existsImage`, universal image `PowerObject.forallImage`, adjoint laws `∃_f ⊣ P(f) ⊣ ∀_f`, the sharp inverse/direct image membership laws, and closed quantifiers `PowerObject.existsMor` and `PowerObject.forallMor`.

**Main declarations**

- `CategoryTheory.forall_prod_fst_factors_iff`, `CategoryTheory.forall_prod_snd_factors_iff`
- `CategoryTheory.epi_pullback_snd_of_epi_of_hasPowerObjects`, `CategoryTheory.epi_pullback_fst_of_epi_of_hasPowerObjects`
- `CategoryTheory.strongEpiMonoFactorisationOfHasPowerObjects`, `CategoryTheory.hasStrongEpiMonoFactorisations_of_hasPowerObjects`, `CategoryTheory.hasImagesOfHasPowerObjects`, `CategoryTheory.hasCoequalizer_of_isKernelPair_of_hasPowerObjects`, `CategoryTheory.regularOfHasPowerObjects`, `CategoryTheory.isRegularEpiCategory_of_hasPowerObjects`, `CategoryTheory.hasImagesOfIsElementaryTopos`, `CategoryTheory.regularOfIsElementaryTopos`
- `CategoryTheory.PowerObject.memPred`, `CategoryTheory.PowerObject.predTranspose`, `CategoryTheory.PowerObject.predEquiv`, `CategoryTheory.PowerObject.conjHom`, `CategoryTheory.PowerObject.impHom`, `CategoryTheory.PowerObject.topHom`, `CategoryTheory.PowerObject.leRel`, `CategoryTheory.PowerObject.lePred`, `CategoryTheory.PowerObject.prod_lift_lePred_eq_trueConst_iff`
- `CategoryTheory.PowerObject.invImage`, `CategoryTheory.PowerObject.existsImage`, `CategoryTheory.PowerObject.forallImage`, `CategoryTheory.PowerObject.relEquiv_invImage`, `CategoryTheory.PowerObject.relEquiv_existsImage`, `CategoryTheory.PowerObject.relEquiv_forallImage`, `CategoryTheory.PowerObject.existsImage_le_iff`, `CategoryTheory.PowerObject.le_forallImage_iff`, `CategoryTheory.PowerObject.memPred_invImage`, `CategoryTheory.PowerObject.predEquiv_memPred_le_existsImage`, `CategoryTheory.PowerObject.predEquiv_memPred_existsImage_of_mono`, `CategoryTheory.PowerObject.existsMor`, `CategoryTheory.PowerObject.forallMor`

**Literature-linked results**

- *theorem, exact match* — Pullback stability of epimorphisms, impredicative strong-epi/mono image factorizations, coequalizers of kernel pairs, regularity of elementary topoi, and internal image adjunctions on power objects. (7 declarations; Osius 1975)

**Sources**: [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*; [Osius 1975](https://doi.org/10.1007/bfb0061299), *Logical and set theoretical tools in elementary topoi*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*


### Exactness of Elementary Topoi: Initial Objects, Subobject Joins, and Binary Coproducts

`PaperLib.CategoryTheory.Logic.ToposExactnessExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Logic/ToposExactnessExt.lean) · 10 public theorems · 4 definitions · 811 lines

This module establishes the foundational impredicative exactness and finite-coproduct constructions in any Lawvere–Tierney elementary topos `C` (`[IsElementaryTopos C]`) under standard Lean axioms, without assuming external colimit or descent axioms.

**Main declarations**

- `CategoryTheory.Subobject.pullback_forall_prod_fst`: universal Beck–Chevalley commutation of subobject pullback with universal quantification along a binary product projection.
- `CategoryTheory.Subobject.forall_prod_fst_factors_iff`: generalized-element Kripke–Joyal characterization of universal quantification along `Limits.prod.fst`.
- `CategoryTheory.hasInitial_of_isElementaryTopos`: existence of an initial object in any elementary topos.
- `CategoryTheory.hasStrictInitialObjects_of_isElementaryTopos`: strictness of initial objects in any elementary topos.
- `CategoryTheory.Subobject.toposSup`, `CategoryTheory.Subobject.le_toposSup_left`, `CategoryTheory.Subobject.le_toposSup_right`, `CategoryTheory.Subobject.toposSup_le`, `CategoryTheory.Subobject.pullback_toposSup`: impredicative binary joins of subobjects and their stability under pullback.
- `CategoryTheory.hasBinaryCoproducts_of_isElementaryTopos`: existence of binary coproducts in any elementary topos via disjoint singleton graphs and functional-relation descent.

**Literature-linked results**

- *theorem, exact match* — Derivation of strict initial objects, pullback-stable binary subobject joins, and disjoint binary coproducts from the elementary topos axioms. (7 declarations; Mikkelsen 1976)

**Sources**: [Mikkelsen 1976](https://openalex.org/W1578388380), *Lattice theoretic and logical aspects of elementary topoi*; [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*


### Strict Boolean Triposes

`PaperLib.CategoryTheory.Logic.Tripos` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Logic/Tripos.lean) · 64 public theorems · 5 definitions · 749 lines

This module develops **strict Boolean triposes** (`CategoryTheory.StrictBooleanTripos`) over the category `Type u` of sets, following Frey's strictified classical tripos axioms. A strict Boolean tripos assigns a Boolean prealgebra `P.fiber I` to each type `I : Type u`, a strict Boolean prealgebra homomorphism `P.reindex f` to each morphism `f : I ⟶ J` with strict functoriality (`P.reindex (𝟙 I) = id` and `P.reindex (f ≫ g) = P.reindex f ∘ P.reindex g`), left and right quantifier adjoints `P.existsQuant f ⊣ P.reindex f ⊣ P.forallQuant f` satisfying strict universal Beck–Chevalley along pullback squares, and a generic predicate `P.genericPred : P.fiber P.propObj` classifying every predicate uniquely on the nose.

**Main declarations**

- `CategoryTheory.StrictBooleanTripos`: strict Boolean triposes over `Type u` with fibers in `Type v`.
- `CategoryTheory.StrictBooleanTripos.toFunctor`, `CategoryTheory.StrictBooleanTripos.toFunctor_obj`, `CategoryTheory.StrictBooleanTripos.toFunctor_map_apply`: contravariant functor `(Type u)ᵒᵖ ⥤ Preord.{v}` and Boolean prealgebra preservation laws (`reindex_bot`, `reindex_top`, `reindex_inf`, `reindex_sup`, `reindex_compl`, `reindex_id`, `reindex_comp`).
- `CategoryTheory.StrictBooleanTripos.existsQuant_le_iff`, `CategoryTheory.StrictBooleanTripos.le_forallQuant_iff`, `CategoryTheory.StrictBooleanTripos.existsQuant_id_antisymm`, `CategoryTheory.StrictBooleanTripos.existsQuant_comp_antisymm`, `CategoryTheory.StrictBooleanTripos.forallQuant_id_antisymm`, `CategoryTheory.StrictBooleanTripos.forallQuant_comp_antisymm`, `CategoryTheory.StrictBooleanTripos.existsQuant_reindex_le_reindex_existsQuant`, `CategoryTheory.StrictBooleanTripos.reindex_forallQuant_le_forallQuant_reindex`, `CategoryTheory.StrictBooleanTripos.beckChevalley_exists_antisymm`: quantifier Galois calculus, functoriality up to `AntisymmRel (· ≤ ·)`, Frobenius and residuation up to order equivalence, and mate duality from `beckChevalley_forall`.
- `CategoryTheory.StrictBooleanTripos.classifierMap`, `CategoryTheory.StrictBooleanTripos.reindex_classifierMap`, `CategoryTheory.StrictBooleanTripos.classifierMap_unique`: unique classifying maps into `P.propObj`.
- `CategoryTheory.StrictBooleanTripos.powerSetTripos`, `CategoryTheory.StrictBooleanTripos.boolProdFin2Tripos`, `CategoryTheory.StrictBooleanTripos.boolProdFin2Tripos_exists_antisymm_ne_punit`: classical power-set tripos and non-antisymmetric `Bool × Fin 2` tripos separating strict Boolean triposes from partially ordered hyperdoctrines.

**Literature-linked results**

- *theorem, close match* — Frobenius reciprocity, antisymmetric Beck-Chevalley equations, and unique classification morphisms in strict Boolean triposes, contrasted on non-antisymmetric preorders. (6 declarations; Hyland, Johnstone & Pitts 1980)

**Sources**: [Frey 2014](https://doi.org/10.1016/j.apal.2014.10.005), *Triposes, q-toposes and toposes*; [Hyland, Johnstone & Pitts 1980](https://doi.org/10.1017/s0305004100057534), *Tripos theory*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*


### Subobject Classifier and Global Truth Values of `TriposSet P`

`PaperLib.CategoryTheory.Logic.TriposClassifier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Logic/TriposClassifier.lean) · 6 public theorems · 8 definitions · 963 lines

This module constructs the subobject classifier `CategoryTheory.TriposSet.omegaObj P` with truth arrow `CategoryTheory.TriposSet.truthHom P : terminalObj P ⟶ omegaObj P` and characteristic morphisms `CategoryTheory.TriposSet.charHom` in the tripos-to-topos category `CategoryTheory.TriposSet P` for an arbitrary set-based tripos `P`, establishing `CategoryTheory.TriposSet.classifier`, `CategoryTheory.TriposSet.instHasSubobjectClassifier`, and the canonical bijections between `terminalObj P ⟶ omegaObj P`, `Subobject (terminalObj P)`, and the terminal fiber `P.fiber PUnit`.

**Main declarations**

- `CategoryTheory.TriposSet.omegaObj`, `CategoryTheory.TriposSet.truth`, `CategoryTheory.TriposSet.truthHom`, `CategoryTheory.TriposSet.mono_truthHom`: truth-value object `Ω = (P.genericCarrier, ↔)` and monic truth morphism `1 ⟶ Ω` in `TriposSet P`.
- `CategoryTheory.TriposSet.charRel`, `CategoryTheory.TriposSet.charHom`: characteristic functional relation and morphism classifying the existential image predicate of a morphism `U ⟶ X`.
- `CategoryTheory.TriposSet.classifier`, `CategoryTheory.TriposSet.instHasSubobjectClassifier`: subobject classifier datum and global `HasSubobjectClassifier (TriposSet P)` instance.
- `CategoryTheory.TriposSet.homTerminalOmegaEquiv`, `CategoryTheory.TriposSet.subobjectTerminalEquiv`: canonical bijections `(1 ⟶ Ω) ≃ P(1)` and `Subobject 1 ≃ P(1)`.

**Literature-linked results**

- *theorem, exact match* — Verification of the partial-equivalence-relation and functional-relation axioms for the subobject classifier of Set[P]. (3 declarations; Pitts 1999)

**Sources**: [Hyland, Johnstone & Pitts 1980](https://doi.org/10.1017/s0305004100057534), *Tripos theory*; [Pitts 1999](https://doi.org/10.1016/s1571-0661(04)00107-0), *Tripos Theory in Retrospect*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*


### Exponential Objects, Elementary Topos Structure, and Tripos Equivalences for `TriposSet P`

`PaperLib.CategoryTheory.Logic.TriposExponential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Logic/TriposExponential.lean) · 8 public theorems · 22 definitions · 1,429 lines

This module completes the Hyland–Johnstone–Pitts tripos-to-topos theorem for an arbitrary set-based tripos `P`, establishing exponential objects and Cartesian closure, Lawvere–Tierney elementary topos and power-object instances, categorical equivalences induced by tripos isomorphisms, and non-equivalence separation between implicative tripos topoi over distinct frames.

**Main declarations**

- `CategoryTheory.TriposSet.expObj`, `CategoryTheory.TriposSet.expCurryRel`, `CategoryTheory.TriposSet.expUncurryRel`, `CategoryTheory.TriposSet.prodExpEquiv`, `CategoryTheory.TriposSet.expFunctor`, `CategoryTheory.TriposSet.prodAdjunction`: exponential objects `Y ^ X` on relation codes `X.carrier × Y.carrier → P.genericCarrier` and the right adjoint to `Limits.prod.functor.obj X`.
- `CategoryTheory.TriposSet.instIsElementaryTopos`, `CategoryTheory.TriposSet.instHasPowerObjects`: Lawvere–Tierney elementary topos and power-object instances on `TriposSet P`.
- `CategoryTheory.TriposIso.mapFunctionalRel`, `CategoryTheory.TriposIso.mapFunctor`, `CategoryTheory.TriposIso.toEquivalence`, `CategoryTheory.TriposIso.nonempty_equivalence`: equivalence of categories `TriposSet P ≌ TriposSet Q` induced by a tripos isomorphism.
- `CategoryTheory.TriposSet.not_nonempty_equivalence_bool_fin3`: categorical non-equivalence between the implicative tripos topoi over `Bool` and `Fin 3`.

**Literature-linked results**

- *theorem, exact match* — Cartesian closedness (hence elementary-topos structure) of Set[P], invariance under tripos isomorphism, and non-equivalence between classical Bool and 3-element Heyting toposes. (5 declarations; Hyland, Johnstone & Pitts 1980)

**Sources**: [Hyland, Johnstone & Pitts 1980](https://doi.org/10.1017/s0305004100057534), *Tripos theory*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*


### Finite Limits, Subobject Restriction, and Monomorphisms in `TriposSet P`

`PaperLib.CategoryTheory.Logic.TriposLimits` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Logic/TriposLimits.lean) · 13 public theorems · 7 definitions · 906 lines

This module constructs equalizers, finite limits, extensional predicate restrictions, and the relational injectivity characterization of monomorphisms in the Hyland–Johnstone–Pitts tripos-to-topos category `CategoryTheory.TriposSet P` for an arbitrary set-based tripos `P`:

- **Equalizers and finite limits**: `CategoryTheory.TriposSet.eqRel`, `CategoryTheory.TriposSet.eqObj`, `CategoryTheory.TriposSet.eqIncl`, `CategoryTheory.TriposSet.eqLift`, `CategoryTheory.TriposSet.isLimitEqObj`, `CategoryTheory.TriposSet.instHasEqualizers`, and `CategoryTheory.TriposSet.instHasFiniteLimits`.
- **Subobject restriction and monomorphisms**: `CategoryTheory.TriposSet.restrictObj`, `CategoryTheory.TriposSet.restrictIncl`, `CategoryTheory.TriposSet.mono_of_injective`, and `CategoryTheory.TriposSet.injective_of_mono`.

**Main declarations**

- `CategoryTheory.TriposSet.eqRel`, `CategoryTheory.TriposSet.eqObj`, `CategoryTheory.TriposSet.eqIncl`, `CategoryTheory.TriposSet.eqLift`, `CategoryTheory.TriposSet.isLimitEqObj`: explicit equalizer cones and their universal property in `TriposSet P`.
- `CategoryTheory.TriposSet.instHasEqualizers`, `CategoryTheory.TriposSet.instHasFiniteLimits`: global equalizer and finite-limit instances on `TriposSet P`.
- `CategoryTheory.TriposSet.restrictObj`, `CategoryTheory.TriposSet.restrictIncl`: restriction of an object of `TriposSet P` to an extensional predicate together with its canonical inclusion.
- `CategoryTheory.TriposSet.mono_of_injective`, `CategoryTheory.TriposSet.injective_of_mono`: equivalence between categorical monomorphisms in `TriposSet P` and relationally injective functional relations.

**Literature-linked results**

- *theorem, exact match* — Existence of equalizers (hence all finite limits) and internal injectivity characterization of monomorphisms in Set[P]. (3 declarations; Hyland, Johnstone & Pitts 1980)

**Sources**: [Hyland, Johnstone & Pitts 1980](https://doi.org/10.1017/s0305004100057534), *Tripos theory*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*


### Set-Based Triposes, Implicative Realizability, and the Tripos-to-Topos Category

`PaperLib.CategoryTheory.Logic.TriposToTopos` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Logic/TriposToTopos.lean) · 61 public theorems · 27 definitions · 1,467 lines

This module formalizes set-based triposes (`CategoryTheory.SetTripos`), natural hyperdoctrine isomorphisms (`CategoryTheory.TriposIso`), Miquel's implicative tripos construction (`CategoryTheory.SetTripos.implicativeTripos`) over any `CategoryTheory.ImplicativeAlgebra`, and the cartesian Hyland–Johnstone–Pitts tripos-to-topos category (`CategoryTheory.TriposSet`).

**Main declarations**

- `CategoryTheory.SetTripos`: set-based tripos extending `Hyperdoctrine.{w} (Type u)` with Frobenius reciprocity, pullback Beck–Chevalley, and a generic predicate classifying all fibers.
- `CategoryTheory.SetTripos.powerSetTripos`: canonical Boolean power-set tripos over `Type u`.
- `CategoryTheory.TriposIso`: natural family of fiberwise order-isomorphisms commuting with reindexing (and automatically with existential and universal quantification).
- `CategoryTheory.ImplicativeAlgebra.equivSetoid`, `CategoryTheory.ImplicativeAlgebra.instHeytingAlgebraQuotientEquivSetoid`, `CategoryTheory.SetTripos.implicativeTripos`: Miquel's implicative tripos on `_root_.Quotient (A.equivSetoid X)` with generic predicate `_root_.Quotient.mk _ id` over `A.carrier`.
- `CategoryTheory.TriposSet`, `CategoryTheory.TriposSet.FunctionalRel`, `CategoryTheory.TriposSet.Hom`, `CategoryTheory.TriposSet.instCategory`, `CategoryTheory.TriposSet.instHasTerminal`, `CategoryTheory.TriposSet.instHasBinaryProducts`, `CategoryTheory.TriposIso.mapTriposSet`: partial equivalence relations and functional relations forming a cartesian category with transport along tripos isomorphisms.

**Literature-linked results**

- *theorem, exact match* — Category laws for functional relations between P-sets, antisymmetry of entailment on functional relations, and quantifier naturality under tripos isomorphisms. (5 declarations; Hyland, Johnstone & Pitts 1980)

**Sources**: [Hyland, Johnstone & Pitts 1980](https://doi.org/10.1017/s0305004100057534), *Tripos theory*; [Miquel 2020](https://doi.org/10.1017/s0960129520000079), *Implicative algebras: a new foundation for realizability and forcing*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*


