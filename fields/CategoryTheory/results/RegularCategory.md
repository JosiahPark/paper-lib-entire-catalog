# Regular Category

Area `PaperLib.CategoryTheory.RegularCategory` of DeepMind's PaperLib: 44 modules, 2,323 public theorems, 623 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ActionRepresentable` | 59 | Action Representability, Action Accessibility, and Weak Action Representability |
| `CommaAdhesiveHLR` | 46 | Weak Adhesive High-Level Replacement Structure on Comma Categories |
| `ConcreteCategory/Epireflective` | 50 | Epireflective Subcategories, Hulls, and Simplicity in Topological Categories |
| `ConcreteCategory/FinitelyWellComplete` | 16 | Wide Pullbacks of Strong Monomorphisms and Finite Well-Completeness |
| `ConcreteCategory/InitialLift` | 46 | Initial Lifts of Structured Sources and Initial Morphisms |
| `ConcreteCategory/StrongSubobject` | 22 | Strong Subobjects and Subset Classification in Topological Categories |
| `ConcreteCategory/StructuredForgetful` | 107 | Concrete Structured Categories and Strict Isomorphisms over a Base Category |
| `ConcreteCategory/TopologicalFunctor` | 99 | Topological Functors over Arbitrary Base Categories |
| `ConcreteCategory/TopologicalOver` | 80 | Categories Topological over `Type u`, Limits, and Strong Monomorphisms |
| `Coslice` | 8 | Coslice Regularity, Bourn Protomodularity, Coproducts, and Monadic Descent |
| `DerivedCategory/RHom` | 37 | Derived $\mathrm{RHom}$ Bifunctor and Projective–Injective Balancing |
| `DescentMorphism` | 21 | Descent Morphisms, Pullback-Stable Regular Epimorphisms, Equivalence Transfer, and Products |
| `EffectiveDescent` | 15 | Effective Descent Morphisms, Barr-Exact Descent, and Subcategory Descent |
| `EffectiveEpi/Basic` | 59 | Effective Epimorphisms, Effective Monomorphisms, and Hierarchy Separation |
| `EffectiveEpi/CanonicalTopology` | 49 | The Canonical Grothendieck Topology and Universally Effective Epimorphic Sieves |
| `EffectiveEpi/Descent` | 77 | Categories of Descent Data, Bénabou–Roubaud Monadicity, and Effective Object Descent |
| `EffectiveEpi/DescentMorphism` | 80 | Descent Morphisms, Discrete Fibrations, and Coequalizer Descent Criteria |
| `EffectiveEpi/Preserves` | 60 | Preservation and Reflection of Effective Epimorphisms and Effective Epimorphic Families |
| `EffectiveEpi/Universal` | 40 | Universally Effective Epimorphisms and Universally Effective Epimorphic Families |
| `Homological` | 28 | Homological Categories and Slice Exactness Stability |
| `IdeallyExact` | 23 | Gran--Lack Effective Descent and Ideally Exact Categories |
| `InternalAction` | 56 | Split Extensions, BJK Monadicity of Internal Actions, and the Action--Extension Isomorphism |
| `InternalRelation/Basic` | 132 | Internal Binary Relations and Equivalence Relations on Subobjects |
| `InternalRelation/Composition` | 67 | Relational Composition, Freyd's Modular Laws, and Regular Functor Transport |
| `InternalRelation/Permutability` | 63 | Iterated Alternating Composition, $n$-Permutable Categories, and Gumm Categories |
| `LiftingProperties/CellularClosure` | 56 | Relative Cell Complexes, Cellular Closure, and Quillen's Small Object Argument |
| `LiftingProperties/GaloisClosure` | 91 | Ordinary Diagonal Lifting Galois Closure and Saturated Morphism Properties |
| `LiftingProperties/InjectivityLogic` | 40 | Finitary Injectivity Logic and Completeness |
| `LiftingProperties/Leibniz` | 68 | Leibniz Lifting Calculus for Parametrized Adjunctions and Monoidal Closed Categories |
| `LiftingProperties/WeakFactorization` | 70 | Weak Factorization Systems, Categorical Transfers, and Crans–Kan Right-Induced Transfer |
| `MatrixProperty/Basic` | 86 | Matrix Properties of Internal Relations |
| `MatrixProperty/Taxonomy` | 118 | Matrix Taxonomy, Degeneracy, and Two-Row Classification |
| `MatrixProperty/Varieties` | 49 | Equational Varieties, Majority Algebras, and Boolean Algebras in the Matrix Taxonomy |
| `NormalSubobject` | 53 | Posets and Lattices of Normal Subobjects |
| `ProperFactorization` | 92 | Proper Factorization Systems and Quotient Well-Foundedness |
| `Protomodular` | 53 | Categories of Points, Split Short Exact Sequences, and Bourn Protomodularity |
| `PullbackReflection` | 15 | Pullback Reflection in Regular and Bourn-Protomodular Categories |
| `RegularQuotient` | 39 | Posets of Regular Quotients and Effective Equivalence Relations |
| `RelationEnvelope/GhostSemisimplicity` | 4 | Ghost Algebra Isomorphism and Matrix-Envelope Semisimplicity |
| `RelationEnvelope/GhostTrace` | 3 | Knop's Ghost Algebra Homomorphism and Exact Trace Factorization |
| `RelationEnvelope/Subquotient` | 38 | Goursat Decomposition and Subquotient Parametrization of Linear Relations |
| `RelationEnvelope/TraceForm` | 16 | Relational Transpose, Categorical Trace, and Subspace Intersection Nondegeneracy |
| `SemiAbelian` | 76 | Regular Short Exact Sequences, Barr-Exact Categories, and Semi-Abelian Categories |
| `SemiLocalization` | 16 | Semi-Localizations of Categories and Regularity Inheritance |

### Action Representability, Action Accessibility, and Weak Action Representability

`PaperLib.CategoryTheory.RegularCategory.ActionRepresentable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/ActionRepresentable.lean) · 59 public theorems · 27 definitions · 1,120 lines

This module develops Borceux--Janelidze--Kelly action representability, Bourn--Janelidze action accessibility, Janelidze weak action representability, and Gray's amalgamation obstruction on the canonical split-extension categories `SplitExtCat`, `SplitExtOverCat`, `SplExtObj`, and `splExtFunctor` from `PaperLib.CategoryTheory.RegularCategory.InternalAction`, together with concrete realizations for abelian categories (actor `0`) and `GrpCat` (actor `MulAut X` and holomorph `X ⋊ MulAut X`).

**Main declarations**

- `CategoryTheory.IsSubterminalObj`, `CategoryTheory.IsAccessibleObj`: subterminal (faithful) and accessible objects in a category.
- `CategoryTheory.SplitExtOverCat.map`, `CategoryTheory.SplExtObj.map`: functorial transport of fixed-kernel split extensions along zero- and kernel-preserving functors.
- `CategoryTheory.ActorRep`, `CategoryTheory.HasActorObj`, `CategoryTheory.IsActionRepresentable`, `CategoryTheory.hasActorObj_iff_exists_universal`, `CategoryTheory.hasActorObj_iff_hasTerminal`, `CategoryTheory.isActionRepresentable_iff_forall_hasTerminal`: actors and terminal extensions.
- `CategoryTheory.IsActionAccessible`, `CategoryTheory.WeakActorRep`, `CategoryTheory.WeakActorRep.IsActingHom`, `CategoryTheory.HasWeakActorObj`, `CategoryTheory.IsWeaklyActionRepresentable`: action accessibility and weak representability.
- `CategoryTheory.WeakActorRep.isSubterminalObj_of_mono_τ`, `CategoryTheory.WeakActorRep.isActingHom_of_comp_regularEpi`, `CategoryTheory.IsWeaklyActionRepresentable.isActionAccessible`: Janelidze's theorem.
- `CategoryTheory.HasAmalgam`, `CategoryTheory.not_hasWeakActorObj_of_not_hasAmalgam`, `CategoryTheory.ObjectProperty.not_isWeaklyActionRepresentable_of_not_hasAmalgam`: Gray's amalgamation obstruction.
- `CategoryTheory.actorRepOfPreadditive`, `CategoryTheory.isActionRepresentable_of_abelian`, `GrpCat.actorRep`, `GrpCat.isActionRepresentable`, `GrpCat.isTerminalHolomorphSplitExt`: abelian and group actors.

**Sources**: [Borceux & Bourn 2004](https://doi.org/10.1007/978-1-4020-1962-3), *Mal’cev, Protomodular, Homological and Semi-Abelian Categories*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Borceux, Janelidze & Kelly 2005](https://openalex.org/W150455575), *On the representability of actions in a semi-abelian category*; [Bourn & Janelidze 2009](https://openalex.org/W2523171324), *Centralizers in action accessible categories*; [Gray 2012](https://doi.org/10.36045/bbms/1354031552), *Aspects of algebraic exponentiation*; [Borceux, Janelidze & Kelly 2005](https://openalex.org/W2752228007), *Internal object actions*; [Janelidze, Márki & Tholen 2002](https://doi.org/10.1016/s0022-4049(01)00103-7), *Semi-abelian categories*


### Weak Adhesive High-Level Replacement Structure on Comma Categories

`PaperLib.CategoryTheory.RegularCategory.CommaAdhesiveHLR` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/CommaAdhesiveHLR.lean) · 46 public theorems · 3 definitions · 945 lines

This module formalizes componentwise morphism properties, relative pushout and pullback characterizations, and the comma category weak adhesive high-level replacement (HLR) theorem of Ehrig, Ehrig, Prange, and Taentzer under standard Lean axioms:

1. **Relative pushout and pullback preservation (`Functor.PreservesPushoutsAlong`, `Functor.PreservesPullbacksAlong`)**: predicates expressing that `L : A ⥤ T` sends pushout squares along `MA`-morphisms to pushouts in `T` and `R : B ⥤ T` sends pullback squares along `MB`-morphisms to pullbacks in `T`, satisfied automatically by functors preserving all pushouts or all pullbacks (in particular `𝟭 T`), and closed under span/cospan transposition and antitonicity in the morphism property.
2. **Componentwise morphism properties on `Comma L R` (`Comma.morphismProperty`)**: the morphism property `fun _ _ f ↦ MA f.left ∧ MB f.right` on `Comma L R`, its identification with `MA.inverseImage (Comma.fst L R) ⊓ MB.inverseImage (Comma.snd L R)`, multiplicative and isomorphism-stability instances, inclusion into `monomorphisms (Comma L R)` when `MA ≤ monomorphisms A` and `MB ≤ monomorphisms B`, and containment of `isomorphisms (Comma L R)`.
3. **Componentwise pushouts and pullbacks along `(MA, MB)`**: construction of pushouts in `Comma L R` along morphisms whose left component satisfies `MA` when `L` preserves pushouts along `MA`, construction of pullbacks in `Comma L R` along morphisms whose right component satisfies `MB` when `R` preserves pullbacks along `MB`, and iff characterizations identifying such pushout and pullback squares in `Comma L R` with pairs of pushout or pullback squares in `A` and `B`.
4. **Transfer of HLR and weak adhesive HLR structures (`Comma.isHLRClass`, `Comma.verticalWeakAdhesiveHLR`, `Comma.horizontalWeakAdhesiveHLR`, `Comma.weakAdhesiveHLR`, `Comma.adhesiveHLR`)**: transfer of `IsHLRClass`, `VerticalWeakAdhesiveHLR` (`MAdhesive`), `HorizontalWeakAdhesiveHLR`, and `WeakAdhesiveHLR` from `(A, MA)` and `(B, MB)` to `(Comma L R, Comma.morphismProperty L R MA MB)` assuming only that `L` preserves pushouts along `MA` and `R` preserves pullbacks along `MB` (plus `AdhesiveHLR` when `R` preserves all pullbacks), together with non-degenerate instantiations on `Comma (𝟭 (Type u)) (𝟭 (Type u))` and `Comma (𝟭 FintypeCat.{u}) (𝟭 FintypeCat.{u})`.

**Main definitions**

- `PaperLib.CategoryTheory.Functor.PreservesPushoutsAlong`, `PaperLib.CategoryTheory.Functor.PreservesPullbacksAlong`: relative preservation of pushout squares along `MA` and pullback squares along `MB`, with `_def`, `_iff`, `.of_right`, `.anti`, `.of_preservesColimitsOfShape`, `.of_preservesLimitsOfShape`, and identity-functor lemmas.
- `PaperLib.CategoryTheory.Comma.morphismProperty`, `PaperLib.CategoryTheory.Comma.morphismProperty_def`, `PaperLib.CategoryTheory.Comma.morphismProperty_iff`, `PaperLib.CategoryTheory.Comma.morphismProperty_eq_inf_inverseImage`: componentwise morphism property on `Comma L R` and its inverse-image characterization.

**Main results**

- `PaperLib.CategoryTheory.Comma.mono_of_mono_left_of_mono_right`, `PaperLib.CategoryTheory.Comma.morphismProperty_le_monomorphisms`, `PaperLib.CategoryTheory.Comma.isomorphisms_le_morphismProperty`, `PaperLib.CategoryTheory.Comma.isomorphisms_eq_morphismProperty`: monomorphism and isomorphism bounds for `Comma.morphismProperty`.
- `PaperLib.CategoryTheory.Comma.hasPushout_of_morphismProperty_left`, `PaperLib.CategoryTheory.Comma.hasPushout_of_morphismProperty_right`, `PaperLib.CategoryTheory.Comma.isPushout_iff_of_morphismProperty_left`, `PaperLib.CategoryTheory.Comma.isPushout_iff_of_morphismProperty_right`: existence and componentwise characterization of pushout squares along `PaperLib.CategoryTheory.Comma.morphismProperty L R MA MB`.
- `PaperLib.CategoryTheory.Comma.hasPullback_of_morphismProperty_left`, `PaperLib.CategoryTheory.Comma.hasPullback_of_morphismProperty_right`, `PaperLib.CategoryTheory.Comma.isPullback_iff_of_morphismProperty_left`, `PaperLib.CategoryTheory.Comma.isPullback_iff_of_morphismProperty_right`: existence and componentwise characterization of pullback squares along `PaperLib.CategoryTheory.Comma.morphismProperty L R MA MB`.
- `PaperLib.CategoryTheory.Comma.isHLRClass`, `PaperLib.CategoryTheory.Comma.verticalWeakAdhesiveHLR`, `PaperLib.CategoryTheory.Comma.horizontalWeakAdhesiveHLR`, `PaperLib.CategoryTheory.Comma.weakAdhesiveHLR`, `PaperLib.CategoryTheory.Comma.adhesiveHLR`: transfer of HLR and weak/full adhesive HLR structures to `Comma L R`.
- `PaperLib.CategoryTheory.Comma.weakAdhesiveHLR_id_type`, `PaperLib.CategoryTheory.Comma.adhesiveHLR_id_type`, `PaperLib.CategoryTheory.Comma.weakAdhesiveHLR_id_fintypeCat`, `PaperLib.CategoryTheory.Comma.morphismProperty_monomorphisms_ne_isomorphisms_id_type`: concrete non-degenerate weak adhesive HLR comma categories.

**Literature-linked results**

- *theorem, exact match* — Weak adhesive and adhesive HLR category theorem for comma categories along componentwise morphism classes. (5 declarations; Ehrig, Ehrig, Prange & Taentzer 2006; Prange, Ehrig & Lambers 2007)
- *theorem, close match* — Componentwise pushout/pullback creation and adhesive comma category instances over Type. (4 declarations; Lack & Sobociński 2005)

**Sources**: [Ehrig, Ehrig, Prange & Taentzer 2006](https://zbmath.org/1095.68047), *Fundamentals of algebraic graph transformation*; [Prange, Ehrig & Lambers 2007](https://doi.org/10.1007/s10485-007-9106-3), *Construction and Properties of Adhesive and Weak Adhesive High-Level Replacement Categories*; [Lack & Sobociński 2005](https://doi.org/10.1051/ita:2005028), *Adhesive and quasiadhesive categories*


### Epireflective Subcategories, Hulls, and Simplicity in Topological Categories

`PaperLib.CategoryTheory.RegularCategory.ConcreteCategory.Epireflective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/ConcreteCategory/Epireflective.lean) · 50 public theorems · 12 definitions · 885 lines

This module develops the theory of epireflective subcategories, epireflective hulls, and simple epireflective subcategories (in the sense of Adámek–Herrlich–Strecker and Wyler), first in an arbitrary category `C` and then in any category `B` topological over `Type u` via `U : B ⥤ Type u`.

**Main declarations**

- `PaperLib.CategoryTheory.ObjectProperty.IsEpireflective`, `PaperLib.CategoryTheory.ObjectProperty.epireflectiveHull`, `PaperLib.CategoryTheory.ObjectProperty.IsSimple`: epireflective object properties, their adjunction interface (`IsEpireflective.reflective`, `IsEpireflective.of_reflective`), epireflective hulls, and simple epireflective subcategories.
- `PaperLib.CategoryTheory.ObjectProperty.IsClosedUnderTypeProducts`, `PaperLib.CategoryTheory.ObjectProperty.IsClosedUnderStrongSubobjects`, and `isEpireflective_iff_closedUnderTypeProducts_and_strongSubobjects` (in `PaperLib.CategoryTheory.ObjectProperty`): closure under `Type u`-indexed products and strong subobjects, and the characterization of epireflective subcategories in categories topological over `Type u`.
- `PaperLib.CategoryTheory.ObjectProperty.isEpireflective_epireflectiveHull`, `PaperLib.CategoryTheory.ObjectProperty.epireflectiveHull_iff_exists_strongMono_piObj`: epireflectivity of the epireflective hull and its explicit strong-subobject-of-product description.
- `PaperLib.CategoryTheory.ObjectProperty.isSimple_iff_exists_monoInitialSource`, `PaperLib.CategoryTheory.ObjectProperty.isSimple_of_exists_initialSource_of_indiscretePair`: initial-source and indiscrete-pair characterizations of simple epireflective subcategories.
- `PaperLib.CategoryTheory.MarkedSet.allTrue`, `PaperLib.CategoryTheory.MarkedSet.homogeneousMark`, `PaperLib.CategoryTheory.MarkedSet.existsTrue`, `PaperLib.CategoryTheory.MarkedSet.atMostOneFalse`, and `PaperLib.CategoryTheory.exists_isEpireflective_nontrivial`, `PaperLib.CategoryTheory.exists_not_isEpireflective_nontrivial`, `PaperLib.CategoryTheory.exists_isSimple_nontrivial`, `PaperLib.CategoryTheory.exists_isEpireflective_not_isSimple_nontrivial`: positive and negative nontrivial witnesses in `PaperLib.CategoryTheory.MarkedSet.{u}`.

**Literature-linked results**

- *theorem, exact match* — Characterization of epireflective subcategories, hulls, and simple subcategories in topological categories. (5 declarations; Adámek, Herrlich & Strecker 1990; Marny 1979)

**Sources**: [Adámek, Herrlich & Strecker 1990](https://openalex.org/W1534787852), *Abstract and Concrete Categories: The Joy of Cats*; [Marny 1979](https://doi.org/10.1016/0016-660x(79)90006-0), *On epireflective subcategories of topological categories*


### Wide Pullbacks of Strong Monomorphisms and Finite Well-Completeness

`PaperLib.CategoryTheory.RegularCategory.ConcreteCategory.FinitelyWellComplete` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/ConcreteCategory/FinitelyWellComplete.lean) · 16 public theorems · 5 definitions · 411 lines

This module formalizes wide pullbacks (intersections) of strong monomorphisms `PaperLib.CategoryTheory.HasWidePullbacksOfStrongMono` and Cassidy–Hébert–Kelly finite well-completeness `PaperLib.CategoryTheory.FinitelyWellComplete` in an arbitrary category, proves that any category admitting wide pullbacks of strong monomorphisms admits wide pullbacks of arbitrary-universe families of strong subobjects, and establishes Wyler's theorem that every category topological over `Type u` has wide pullbacks of arbitrary families of monomorphisms and is finitely well-complete. It also provides concrete instances on `Type u` and `MarkedSet.{u}` together with nontrivial positive and negative witnesses.

**Main declarations**

- `PaperLib.CategoryTheory.HasWidePullbacksOfStrongMono`, `PaperLib.CategoryTheory.FinitelyWellComplete`: categories admitting wide pullbacks of arbitrary families of strong monomorphisms and Cassidy–Hébert–Kelly finitely well-complete categories.
- `PaperLib.CategoryTheory.isLimitOfWideCospanMono`, `PaperLib.CategoryTheory.mono_π_none_of_isLimit_wideCospan`, `PaperLib.CategoryTheory.HasWidePullbacksOfStrongMono.hasLimit_wideCospan_strongSubobject`, `PaperLib.CategoryTheory.FinitelyWellComplete.hasLimit_wideCospan_strongSubobject`: limit criteria for wide cospans of monomorphisms and arbitrary-universe intersections of strong subobjects.
- `PaperLib.CategoryTheory.TopologicalOver.hasLimit_wideCospan_of_mono`, `PaperLib.CategoryTheory.TopologicalOver.hasWidePullbacksOfStrongMono`, `PaperLib.CategoryTheory.TopologicalOver.finitelyWellComplete`: Wyler's theorem on wide pullbacks of monomorphisms and finite well-completeness of categories topological over `Type u`.
- `PaperLib.CategoryTheory.hasWidePullbacksOfStrongMono_type`, `PaperLib.CategoryTheory.instFinitelyWellCompleteType`, `PaperLib.CategoryTheory.MarkedSet.instFinitelyWellComplete`: concrete instances and nontrivial positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Existence of arbitrary wide pullbacks of monomorphisms and finite well-completeness of categories topological over Type. (4 declarations; Wyler 1971; Cassidy, Hébert & Kelly 1985)

**Sources**: [Adámek, Herrlich & Strecker 1990](https://openalex.org/W1534787852), *Abstract and Concrete Categories: The Joy of Cats*; [Cassidy, Hébert & Kelly 1985](https://doi.org/10.1017/s1446788700023624), *Reflective subcategories, localizations and factorization systems*; [Wyler 1971](https://doi.org/10.1016/0016-660x(71)90106-1), *Top categories and categorical topology*


### Initial Lifts of Structured Sources and Initial Morphisms

`PaperLib.CategoryTheory.RegularCategory.ConcreteCategory.InitialLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/ConcreteCategory/InitialLift.lean) · 46 public theorems · 11 definitions · 588 lines

This module formalizes initial lifts of structured sources, final lifts of structured sinks, compatible cocone targets, initial morphisms, and initial injections along a forgetful functor `U : B ⥤ Type u` (following Wyler and Adámek–Herrlich–Strecker, *Abstract and Concrete Categories*). It proves canonical uniqueness of initial lifts up to unique isomorphism over the base set, establishes closure, left-cancellation, monomorphicity, and range-inclusion factorization of initial injections, and provides dual lifting APIs for final sink lifts and compatible cocone targets. Concrete instances and non-vacuity / non-tautology witnesses are developed in `PaperLib.CategoryTheory.RegularCategory.ConcreteCategory.TopologicalOver`.

**Main declarations**

- `PaperLib.CategoryTheory.IsInitialLift`, `PaperLib.CategoryTheory.IsInitialLift.lift`, `PaperLib.CategoryTheory.IsInitialLift.isoOfIsInitialLift`: initial lifts of `U`-structured sources and canonical uniqueness up to isomorphism.
- `PaperLib.CategoryTheory.IsInitialMorphism`, `PaperLib.CategoryTheory.IsInitialInjection`: `U`-initial morphisms and `U`-initial injections, together with singleton-source characterization, composition, left-cancellation, monomorphicity, and range-inclusion factorization.
- `PaperLib.CategoryTheory.IsFinalSinkLift`, `PaperLib.CategoryTheory.IsFinalSinkLift.lift`, `PaperLib.CategoryTheory.SinkCoconeTarget`, `PaperLib.CategoryTheory.SinkCoconeTarget.IsCompatible`: final lifts of `U`-structured sinks, induced cocone lifts, and compatible sink cocone targets.

**Literature-linked results**

- *theorem, exact match* — Uniqueness of initial lifts up to unique isomorphism over the base set and monomorphicity/factorization of initial injections. (3 declarations; Adámek, Herrlich & Strecker 1990)

**Sources**: [Adámek, Herrlich & Strecker 1990](https://openalex.org/W1534787852), *Abstract and Concrete Categories: The Joy of Cats*; [Wyler 1971](https://doi.org/10.1016/0016-660x(71)90106-1), *Top categories and categorical topology*


### Strong Subobjects and Subset Classification in Topological Categories

`PaperLib.CategoryTheory.RegularCategory.ConcreteCategory.StrongSubobject` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/ConcreteCategory/StrongSubobject.lean) · 22 public theorems · 5 definitions · 354 lines

This module defines the partially ordered type of strong subobjects `PaperLib.CategoryTheory.StrongSubobject` of an object in an arbitrary category and establishes Wyler's order isomorphism `StrongSubobject B₀ ≃o Set (U.obj B₀)` in any category `B` topological over `Type u` via `U : B ⥤ Type u`. As consequences, strong subobjects in a category topological over `Type u` form a `u`-small type (`Small.{u} (StrongSubobject B₀)`) and a nontrivial poset over any nonempty carrier, while concrete witnesses on `Type u` and `MarkedSet` show that strong subobjects form a proper sub-poset of all categorical subobjects in general topological categories.

**Main declarations**

- `PaperLib.CategoryTheory.StrongSubobject`, `PaperLib.CategoryTheory.StrongSubobject.mkOfStrongMono`: strong subobjects `{ S : Subobject B₀ // StrongMono S.arrow }` and canonical construction from a strong monomorphism.
- `PaperLib.CategoryTheory.TopologicalOver.strongSubobjectToSet`, `PaperLib.CategoryTheory.TopologicalOver.strongSubobjectOrderIso`: underlying-subset map and order isomorphism `StrongSubobject B₀ ≃o Set (U.obj B₀)` for categories topological over `Type u`.
- `PaperLib.CategoryTheory.TopologicalOver.small_strongSubobject`, `PaperLib.CategoryTheory.TopologicalOver.nontrivial_strongSubobject`: `u`-smallness and nontriviality of `StrongSubobject B₀`.
- `PaperLib.CategoryTheory.strongSubobjectOrderIsoIdType`, `PaperLib.CategoryTheory.exists_strongSubobject_nontrivial`, `PaperLib.CategoryTheory.exists_subobject_not_strongMono_arrow_nontrivial`: `Type u` specialization and nontrivial positive and negative witnesses on `MarkedSet`.

**Literature-linked results**

- *theorem, exact match* — Order-embedding, surjectivity, and strong well-poweredness of strong subobjects in categories topological over Type. (4 declarations; Wyler 1971; Adámek, Herrlich & Strecker 1990)

**Sources**: [Adámek, Herrlich & Strecker 1990](https://openalex.org/W1534787852), *Abstract and Concrete Categories: The Joy of Cats*; [Wyler 1971](https://doi.org/10.1016/0016-660x(71)90106-1), *Top categories and categorical topology*


### Concrete Structured Categories and Strict Isomorphisms over a Base Category

`PaperLib.CategoryTheory.RegularCategory.ConcreteCategory.StructuredForgetful` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/ConcreteCategory/StructuredForgetful.lean) · 107 public theorems · 38 definitions · 1,135 lines

This module formalizes `X`-structured categories (`PaperLib.CategoryTheory.StructuredCategory X`) consisting of a small category equipped with a structure functor into an ambient category `X`, their lax morphisms (`PaperLib.CategoryTheory.StructuredCategoryLaxHom`) and morphisms (`PaperLib.CategoryTheory.StructuredCategoryHom`), immersions (`PaperLib.CategoryTheory.IsStructuredCategoryImmersion`), strict isomorphisms (`PaperLib.CategoryTheory.IsStructuredCategoryIso`), bundled isomorphisms (`PaperLib.CategoryTheory.StructuredCategoryIso`) with two-sided mutual-inverse laws, and the automorphism group (`PaperLib.CategoryTheory.StructuredCategoryAut`) of a structured category, together with canonical bridges from small concrete categories (`PaperLib.CategoryTheory.StructuredCategory.ofConcreteCategory`), pointwise concrete composition laws, faithful-functor immersion criteria, and non-discrete order-theoretic witnesses over `Fin 3`. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.CategoryTheory.StructuredCategory`, `PaperLib.CategoryTheory.StructuredCategory.ofFunctor`, `PaperLib.CategoryTheory.StructuredCategory.ofConcreteCategory`: `X`-structured categories and canonical bridges from small functors and `ConcreteCategory` instances.
- `PaperLib.CategoryTheory.StructuredCategoryLaxHom`, `PaperLib.CategoryTheory.StructuredCategoryHom`, `PaperLib.CategoryTheory.StructuredCategoryHom.toLaxHom`, `PaperLib.CategoryTheory.StructuredCategoryHom.id`, `PaperLib.CategoryTheory.StructuredCategoryHom.comp`: lax and strict morphisms of structured categories, together with identity and composition.
- `PaperLib.CategoryTheory.IsStructuredCategoryImmersion`, `PaperLib.CategoryTheory.IsStructuredCategoryIso`, `PaperLib.CategoryTheory.StructuredCategoryHom.objEquiv`, `PaperLib.CategoryTheory.StructuredCategoryHom.mapEquiv`, `PaperLib.CategoryTheory.StructuredCategoryHom.invFunctor`, `PaperLib.CategoryTheory.StructuredCategoryHom.invOfIso`: immersions, strict isomorphisms, and explicit two-sided inverse reconstruction.
- `PaperLib.CategoryTheory.StructuredCategoryIso`, `PaperLib.CategoryTheory.StructuredCategoryIso.ofIsStructuredCategoryIso`, `PaperLib.CategoryTheory.StructuredCategoryIso.objEquiv`, `PaperLib.CategoryTheory.StructuredCategoryAut`: bundled isomorphisms, induced object equivalences, and the automorphism group of a structured category.
- `PaperLib.CategoryTheory.PreorderOn`, `PaperLib.CategoryTheory.PartialOrderOn`, `PaperLib.CategoryTheory.PreorderOnHom`, `PaperLib.CategoryTheory.preorderOnStructuredCategory`, `PaperLib.CategoryTheory.partialOrderOnStructuredCategory`, `PaperLib.CategoryTheory.partialToPreorderOnHom`, `PaperLib.CategoryTheory.dualPreorderOnHom`, `PaperLib.CategoryTheory.dualPreorderOnIso`, `PaperLib.CategoryTheory.dualPreorderOnAut`, `PaperLib.CategoryTheory.collapsePreorderOnHom`: concrete fixed-carrier order categories and morphisms used in immersion, strict-isomorphism, and automorphism witnesses.

**Main results**

- `PaperLib.CategoryTheory.StructuredCategoryLaxHom.map_comp_eq_of_apply_eq`, `PaperLib.CategoryTheory.StructuredCategoryHom.map_comp_eq_of_apply_eq`: pointwise concrete composition laws for morphisms out of `StructuredCategory.ofConcreteCategory`.
- `PaperLib.CategoryTheory.StructuredCategoryHom.id_comp`, `PaperLib.CategoryTheory.StructuredCategoryHom.comp_id`, `PaperLib.CategoryTheory.StructuredCategoryHom.comp_assoc`, `PaperLib.CategoryTheory.IsStructuredCategoryImmersion.of_faithful`, `PaperLib.CategoryTheory.StructuredCategoryHom.comp_invOfIso`, `PaperLib.CategoryTheory.StructuredCategoryHom.invOfIso_comp`, `PaperLib.CategoryTheory.StructuredCategoryHom.isStructuredCategoryIso_invOfIso`: category-like composition laws, faithful-functor immersion criterion, and two-sided inverse laws for strict isomorphisms.
- `PaperLib.CategoryTheory.StructuredCategoryIso.ext`, `PaperLib.CategoryTheory.StructuredCategoryIso.hom_isIso`, `PaperLib.CategoryTheory.StructuredCategoryIso.inv_isIso`, `PaperLib.CategoryTheory.StructuredCategoryAut.instGroup`: uniqueness, strict-isomorphism characterization, and the automorphism group structure.
- `PaperLib.CategoryTheory.exists_isStructuredCategoryImmersion`, `PaperLib.CategoryTheory.not_isStructuredCategoryImmersion_collapse`, `PaperLib.CategoryTheory.not_isStructuredCategoryIso_partialToPreorderOnHom`, `PaperLib.CategoryTheory.exists_isStructuredCategoryIso`, `PaperLib.CategoryTheory.exists_structuredCategoryIso_ne_refl`: non-vacuity and separation witnesses for immersions, strict isomorphisms, and structured-category automorphisms.

**Sources**: Riehl 2017, *Category theory in context*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Ahrens & Lumsdaine 2019](https://doi.org/10.23638/lmcs-15(1:20)2019), *Displayed Categories*


### Topological Functors over Arbitrary Base Categories

`PaperLib.CategoryTheory.RegularCategory.ConcreteCategory.TopologicalFunctor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/ConcreteCategory/TopologicalFunctor.lean) · 99 public theorems · 26 definitions · 1,149 lines

General theory of topological functors `U : A ⥤ X` over an arbitrary base category `X` (Adámek–Herrlich–Strecker, *Abstract and Concrete Categories*, Ch. VI), together with isomorphism-invariant topological functors for transferring lifting and completeness across categorical equivalences.

**Main declarations**

- `PaperLib.CategoryTheory.IsSourceLifting`, `PaperLib.CategoryTheory.IsInitialSourceLift`, `PaperLib.CategoryTheory.IsInitialSourceLift.lift`, `PaperLib.CategoryTheory.IsInitialSourceLift.isoOfIsInitialSourceLift`: `U`-structured sources, initial source lifts, and canonical uniqueness up to isomorphism.
- `PaperLib.CategoryTheory.IsTopologicalFunctor`, `PaperLib.CategoryTheory.IsTopologicalFunctor.initialLiftObj`, `PaperLib.CategoryTheory.IsTopologicalFunctor.initialLiftHom`: strict topological functors and arbitrary-sort initial source lifts.
- `PaperLib.CategoryTheory.Fibre`, `PaperLib.CategoryTheory.instPartialOrderFibre`, `PaperLib.CategoryTheory.instCompleteLatticeFibre`: fibres of `U` and fibre-completeness.
- `PaperLib.CategoryTheory.IsTopologicalFunctor.discreteFunctor`, `PaperLib.CategoryTheory.IsTopologicalFunctor.indiscreteFunctor`, `PaperLib.CategoryTheory.IsTopologicalFunctor.discreteAdjunction`, `PaperLib.CategoryTheory.IsTopologicalFunctor.indiscreteAdjunction`: discrete left adjoint and indiscrete right adjoint full embeddings strictly splitting `U`.
- `PaperLib.CategoryTheory.IsSinkLifting`, `PaperLib.CategoryTheory.IsFinalTargetLift`, `PaperLib.CategoryTheory.IsTopologicalFunctor.exists_unique_finalTargetLift_sort`, `PaperLib.CategoryTheory.IsTopologicalFunctor.op`, `PaperLib.CategoryTheory.isTopologicalFunctor_op_iff`: final target lifts of `U`-structured sinks and self-duality.
- `PaperLib.CategoryTheory.IsTopologicalFunctor.hasLimitsOfSize`, `PaperLib.CategoryTheory.IsTopologicalFunctor.preservesLimitsOfSize`, `PaperLib.CategoryTheory.IsTopologicalFunctor.hasColimitsOfSize`, `PaperLib.CategoryTheory.IsTopologicalFunctor.preservesColimitsOfSize`: lifting and preservation of limits and colimits.
- `PaperLib.CategoryTheory.IsIsoInitialSourceLift`, `PaperLib.CategoryTheory.IsIsoTopologicalFunctor`, `PaperLib.CategoryTheory.IsIsoTopologicalFunctor.of_equivalence`, `PaperLib.CategoryTheory.IsIsoTopologicalFunctor.op`, `PaperLib.CategoryTheory.IsIsoTopologicalFunctor.hasLimitsOfSize`, `PaperLib.CategoryTheory.IsIsoTopologicalFunctor.hasColimitsOfSize`: isomorphism-invariant topological functors, equivalence invariance, duality, and completeness/cocompleteness lifting.
- `PaperLib.CategoryTheory.MarkedSet.instIsTopologicalFunctor`: positive and negative nontrivial witnesses.

**Literature-linked results**

- *theorem, exact match* — Self-duality of topological functors (existence of final lifts from initial lifts) and lifting/preservation of colimits. (5 declarations; Herrlich 1974; Wyler 1971)

**Sources**: [Adámek, Herrlich & Strecker 1990](https://openalex.org/W1534787852), *Abstract and Concrete Categories: The Joy of Cats*; [Herrlich 1974](https://doi.org/10.1016/0016-660x(74)90016-6), *Topological functors*; [Wyler 1971](https://doi.org/10.1007/bf01222531), *On the categories of general topology and topological algebra*


### Categories Topological over `Type u`, Limits, and Strong Monomorphisms

`PaperLib.CategoryTheory.RegularCategory.ConcreteCategory.TopologicalOver` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/ConcreteCategory/TopologicalOver.lean) · 80 public theorems · 18 definitions · 963 lines

This module develops Wyler's theory of categories topological over `Type u` (see also Adámek–Herrlich–Strecker, *Abstract and Concrete Categories*), including arbitrary-sort initial source lifts, final sink lifts, completeness and cocompleteness of topological categories with preservation of limits and colimits by the forgetful functor, Wyler's characterization of epimorphisms, monomorphisms, and strong monomorphisms (as `U`-initial injections), and concrete instances and non-vacuity / non-tautology witnesses on `Type u` and `MarkedSet`.

**Main declarations**

- `PaperLib.CategoryTheory.TopologicalOver`: typeclass asserting that `U : B ⥤ Type u` exhibits `B` as topological over `Type u` (faithful, initial source lifts, `u`-small fibers).
- `PaperLib.CategoryTheory.TopologicalOver.initialLiftObj`, `PaperLib.CategoryTheory.TopologicalOver.initialLiftHom`, `PaperLib.CategoryTheory.TopologicalOver.exists_isFinalSinkLift`, `PaperLib.CategoryTheory.TopologicalOver.finalSinkLiftObj`, `PaperLib.CategoryTheory.TopologicalOver.finalSinkLiftHom`: arbitrary-sort initial source lifts and final sink lifts.
- `PaperLib.CategoryTheory.TopologicalOver.hasLimitsOfSize`, `PaperLib.CategoryTheory.TopologicalOver.preservesLimitsOfSize`, `PaperLib.CategoryTheory.TopologicalOver.hasColimitsOfSize`, `PaperLib.CategoryTheory.TopologicalOver.preservesColimitsOfSize`: completeness, cocompleteness, and limit/colimit preservation.
- `PaperLib.CategoryTheory.TopologicalOver.epi_iff_surjective_map`, `PaperLib.CategoryTheory.TopologicalOver.mono_iff_injective_map`, `PaperLib.CategoryTheory.TopologicalOver.strongMono_iff_isInitialInjection`: Wyler's characterization of epimorphisms, monomorphisms, and strong monomorphisms.
- `PaperLib.CategoryTheory.MarkedSet`: sets with Boolean markings, topological over `Type u` with nontrivial fibers.

**Literature-linked results**

- *theorem, exact match* — Completeness, limit preservation by the forgetful functor, and characterization of strong monomorphisms as initial injections. (3 declarations; Wyler 1971; Wyler 1971)

**Sources**: [Adámek, Herrlich & Strecker 1990](https://openalex.org/W1534787852), *Abstract and Concrete Categories: The Joy of Cats*; [Wyler 1971](https://doi.org/10.1016/0016-660x(71)90106-1), *Top categories and categorical topology*; [Wyler 1971](https://doi.org/10.1007/bf01222531), *On the categories of general topology and topological algebra*


### Coslice Regularity, Bourn Protomodularity, Coproducts, and Monadic Descent

`PaperLib.CategoryTheory.RegularCategory.Coslice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/Coslice.lean) · 8 public theorems · 8 definitions · 671 lines

This module establishes the categorical exactness, colimit, and monadic descent properties of coslice categories `Under X₀` ($X_0 / \mathcal{C}$), together with conservative pullback-preserving reflection of Bourn protomodularity and Beck monadicity transfer principles:

1. Reflection of Bourn protomodularity along any conservative pullback-preserving functor `G : A ⥤ B` between categories with pullbacks.
2. Equivalence between binary coproducts in `Under X₀` and pushouts in `X` of spans with apex `X₀`, yielding finite coproducts in `Under X₀` whenever `X` admits pushouts.
3. Creation of finite limits in `Under X₀`, characterization of regular epimorphisms in `Under X₀` over a regular base category `X`, and inheritance of regularity and Bourn protomodularity by `Under X₀`.
4. Explicit equivalence `Over (Under.mk (𝟙 X₀)) ≌ PtCat X₀` identifying the slice over the canonical initial coslice object with Bourn's category of points over `X₀`.
5. Equivalence precomposition and conservative postcomposition cancellation for `MonadicRightAdjoint`, monadicity of `Under.forget X₀`, and monadicity of the pullback change-of-base functor `Over.pullback (terminal.from (⊥_ Under X₀))` over pointed finitely complete Bourn-protomodular categories with binary coproducts, instantiated on nontrivial carriers.

**Main declarations**

- `CategoryTheory.IsBournProtomodular.of_reflectsIsomorphisms`: conservative pullback-preserving functors reflect Bourn protomodularity.
- `CategoryTheory.Under.hasBinaryCoproducts_iff_hasPushout`, `CategoryTheory.Under.hasFiniteCoproducts_of_hasPushouts`: binary and finite coproducts in `Under X₀` via pushouts under `X₀`.
- `CategoryTheory.Under.instHasFiniteLimits`, `CategoryTheory.Under.isRegularEpi_iff`, `CategoryTheory.Under.instRegular`, `CategoryTheory.Under.isBournProtomodular`: finite limits, regular epimorphisms, regularity, and Bourn protomodularity of `Under X₀`.
- `CategoryTheory.Under.overInitialToPtCat`, `CategoryTheory.Under.ptCatToOverInitial`, `CategoryTheory.Under.overInitialEquivPtCat`: explicit equivalence `Over (Under.mk (𝟙 X₀)) ≌ PtCat X₀`.
- `CategoryTheory.monadicRightAdjointOfEquivCompReflectsIsomorphisms`, `CategoryTheory.monadicRightAdjointOfEquivComp`, `CategoryTheory.monadicRightAdjointOfCompReflectsIsomorphisms`: Beck monadicity transfer along equivalences and conservative postcompositions.
- `CategoryTheory.Under.monadicRightAdjointForget`, `CategoryTheory.Under.nonempty_monadicRightAdjoint_overPullback_terminal_from_initial`: monadicity of `Under.forget X₀` and of `Over.pullback (terminal.from (⊥_ Under X₀))`.
- `CategoryTheory.Under.exists_nontrivial_regular_isBournProtomodular_monadicOverPullback`, `CategoryTheory.Under.not_isBournProtomodular_under_bool`: positive and negative `[Nontrivial]` coslice witnesses.

**Sources**: [Borceux & Bourn 2004](https://doi.org/10.1007/978-1-4020-1962-3), *Mal’cev, Protomodular, Homological and Semi-Abelian Categories*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Bourn 1991](https://doi.org/10.1007/bfb0084212), *Normalization equivalence, kernel equivalence and affine categories*; [Bourn & Janelidze 1998](https://doi.org/10.70930/tac/mzzcbybd), *Protomodularity, Descent, and semidirect products*; [Janelidze & Tholen 1994](https://doi.org/10.1007/bf00878100), *Facets of descent, I*


### Derived $\mathrm{RHom}$ Bifunctor and Projective–Injective Balancing

`PaperLib.CategoryTheory.RegularCategory.DerivedCategory.RHom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/DerivedCategory/RHom.lean) · 37 public theorems · 13 definitions · 922 lines

This module constructs and compares the projective and injective right derived bifunctors $\mathrm{RHom}_{\mathcal{A}} : D^-(\mathcal{A})^{\mathrm{op}} \times D^+(\mathcal{A}) \to D^+(\mathbf{Ab})$ in an abelian category $\mathcal{A}$.

**Main definitions**

- `PaperLib.CategoryTheory.homComplexBifunctor`, `PaperLib.CategoryTheory.homComplexToDPlus`, `PaperLib.CategoryTheory.quasiIsoMinusPlus`: the total Hom-complex bifunctor into `CochainComplex.Plus AddCommGrpCat.{v}`, its composition with a localization functor `LAb`, and the product quasi-isomorphism class on `(CochainComplex.Minus A)ᵒᵖ × CochainComplex.Plus A`.
- `PaperLib.CategoryTheory.IsProjectiveRHom`, `PaperLib.CategoryTheory.IsInjectiveRHom`: characterizations of projective and injective right derived `RHom` models.
- `PaperLib.CategoryTheory.projRHomLocalizerMorphism`, `PaperLib.CategoryTheory.rHomProj`, `PaperLib.CategoryTheory.rHomProjUnit`: projective product localizer morphism and projective right derived `RHom` model under `[EnoughProjectives A]`.
- `PaperLib.CategoryTheory.injRHomLocalizerMorphism`, `PaperLib.CategoryTheory.rHomInj`, `PaperLib.CategoryTheory.rHomInjUnit`: injective product localizer morphism and injective right derived `RHom` model under `[EnoughInjectives A]`.

**Main results**

- `PaperLib.CategoryTheory.isProjectiveRHom_iff`, `PaperLib.CategoryTheory.isInjectiveRHom_iff`, `PaperLib.CategoryTheory.IsProjectiveRHom.isRightDerivedFunctor`, `PaperLib.CategoryTheory.IsProjectiveRHom.isIso_app`, `PaperLib.CategoryTheory.IsInjectiveRHom.isRightDerivedFunctor`, `PaperLib.CategoryTheory.IsInjectiveRHom.isIso_app`, `PaperLib.CategoryTheory.IsProjectiveRHom.of_iso`, `PaperLib.CategoryTheory.IsInjectiveRHom.of_iso`, `PaperLib.CategoryTheory.existsUnique_natIso_of_isRightDerivedFunctor`: unfolding, projection API, isomorphism invariance of `RHom` models, and uniqueness up to unique compatible natural isomorphism.
- `PaperLib.CategoryTheory.projRHomLocalizerMorphism_derives`, `PaperLib.CategoryTheory.hasPointwiseRightDerivedFunctor_homComplexToDPlus_of_enoughProjectives`, `PaperLib.CategoryTheory.isRightDerivedFunctor_iff_isIso_of_projective`, `PaperLib.CategoryTheory.isProjectiveRHom_iff_isRightDerivedFunctor`, `PaperLib.CategoryTheory.isProjectiveRHom_rHomProj`, `PaperLib.CategoryTheory.isInjectiveRHom_of_isProjectiveRHom`: construction and characterization of `RHom` via projective resolutions.
- `PaperLib.CategoryTheory.injRHomLocalizerMorphism_derives`, `PaperLib.CategoryTheory.hasPointwiseRightDerivedFunctor_homComplexToDPlus_of_enoughInjectives`, `PaperLib.CategoryTheory.isRightDerivedFunctor_iff_isIso_of_injective`, `PaperLib.CategoryTheory.isInjectiveRHom_iff_isRightDerivedFunctor`, `PaperLib.CategoryTheory.isInjectiveRHom_rHomInj`, `PaperLib.CategoryTheory.isProjectiveRHom_of_isInjectiveRHom`: construction and characterization of `RHom` via injective resolutions.
- `PaperLib.CategoryTheory.rHom_projective_injective_canonically_isomorphic`, `PaperLib.CategoryTheory.rHom_projective_injective_canonically_isomorphic_derivedCategory`, `PaperLib.CategoryTheory.rHom_projective_injective_canonically_isomorphic_localization`: main balancing theorem for `RHom` across arbitrary localizations, `DerivedCategory.{Minus,Plus}`, and constructed localizations.
- `PaperLib.CategoryTheory.rHom_balancing_moduleCat_int`, `PaperLib.CategoryTheory.exists_projective_and_injective_rHom_moduleCat_int`, `PaperLib.CategoryTheory.not_isProjectiveRHom_zero_moduleCat_int`, `PaperLib.CategoryTheory.not_isInjectiveRHom_zero_moduleCat_int`: concrete instantiations and nontriviality results on `ModuleCat.{0} ℤ`.

**Sources**: [Kahn & Maltsiniotis 2008](https://doi.org/10.1016/j.aim.2008.03.010), *Structures de dérivabilité*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Verdier 1996](https://zbmath.org/?q=an%3A0882.18010), *Des catégories dérivées des catégories abéliennes*


### Descent Morphisms, Pullback-Stable Regular Epimorphisms, Equivalence Transfer, and Products

`PaperLib.CategoryTheory.RegularCategory.DescentMorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/DescentMorphism.lean) · 21 public theorems · 15 definitions · 1,381 lines

This module complements `PaperLib.CategoryTheory.RegularCategory.EffectiveDescent` with general categorical API for Janelidze--Tholen descent morphisms and pullback-stable regular epimorphisms across arbitrary categories with pullbacks, equivalences of categories, and indexed product categories:

1. **Descent morphisms and stable regular epimorphisms**:
- `CategoryTheory.IsDescent`: `p : E ⟶ B` is a descent morphism when the Eilenberg--Moore comparison functor `Monad.comparison (Over.mapPullbackAdj p)` is full and faithful.
- `CategoryTheory.IsStableRegularEpi`: `p : E ⟶ B` is a pullback-stable regular epimorphism when every pullback projection along `p` is a regular epimorphism.
- `isEffectiveDescent_iff_isEquivalence_comparison`, `IsEffectiveDescent.isDescent`, isomorphism instances, and kernel-pair characterization `isRegularEpi_iff_isColimit_kernelPair`.
2. **Equivalence invariance**: along any equivalence `e : C ≌ D` between categories with pullbacks, `e.functor.map p` satisfies `IsRegularEpi`, `IsStableRegularEpi`, `IsDescent`, or `IsEffectiveDescent` if and only if `p` does.
3. **Indexed product categories**: for an indexed family of categories `C : I → Type u` with componentwise pullbacks, `Pi.hasPullbacksOfComponentwise` constructs pullbacks in `∀ i, C i`, and `IsRegularEpi`, `IsStableRegularEpi`, `IsDescent`, and `IsEffectiveDescent` hold in `∀ i, C i` if and only if they hold at every index `i : I`.
4. **Examples**: positive (`Bool → PUnit`) and negative (`PEmpty → PUnit`) examples in `Type 0`.

**Main declarations**

- `CategoryTheory.IsDescent`, `CategoryTheory.isDescent_iff`, `CategoryTheory.isEffectiveDescent_iff_isEquivalence_comparison`, `CategoryTheory.IsEffectiveDescent.isDescent`, `CategoryTheory.IsDescent.of_isIso`
- `CategoryTheory.IsStableRegularEpi`, `CategoryTheory.isStableRegularEpi_iff`, `CategoryTheory.IsStableRegularEpi.isRegularEpi`, `CategoryTheory.IsStableRegularEpi.of_isIso`, `CategoryTheory.isStableRegularEpi_iff_forall_pullback_fst`
- `CategoryTheory.isRegularEpi_iff_isColimit_kernelPair`
- `CategoryTheory.isRegularEpi_map_iff_of_equivalence`, `CategoryTheory.isStableRegularEpi_map_iff_of_equivalence`, `CategoryTheory.isDescent_map_iff_of_equivalence`, `CategoryTheory.isEffectiveDescent_map_iff_of_equivalence`
- `CategoryTheory.Pi.hasPullbacksOfComponentwise`, `CategoryTheory.Pi.isPullback_iff`, `CategoryTheory.Pi.isRegularEpi_iff`, `CategoryTheory.Pi.isStableRegularEpi_iff`, `CategoryTheory.Pi.isDescent_iff`, `CategoryTheory.Pi.isEffectiveDescent_iff`
- `CategoryTheory.isDescent_bool_to_punit`, `CategoryTheory.not_isDescent_pempty_to_punit`

**Sources**: [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Borceux & Bourn 2004](https://doi.org/10.1007/978-1-4020-1962-3), *Mal’cev, Protomodular, Homological and Semi-Abelian Categories*; [Janelidze, Sobral & Tholen 2003](https://doi.org/10.1017/cbo9781107340985.011), *Beyond Barr Exactness: Effective Descent Morphisms*; [Janelidze & Tholen 1994](https://doi.org/10.1007/bf00878100), *Facets of descent, I*


### Effective Descent Morphisms, Barr-Exact Descent, and Subcategory Descent

`PaperLib.CategoryTheory.RegularCategory.EffectiveDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/EffectiveDescent.lean) · 15 public theorems · 6 definitions · 789 lines

This module develops Janelidze--Tholen effective descent morphisms — morphisms `p : E ⟶ B` whose slice pullback change-of-base functor `Over.pullback p : Over B ⥤ Over E` is monadic — across general, regular, Barr-exact, coslice, and full-subcategory settings:

1. Definition of `CategoryTheory.IsEffectiveDescent` and monadic descent for isomorphisms (`CategoryTheory.IsEffectiveDescent.of_isIso`).
2. Equivalence between conservativity of `Over.pullback p` and regular epimorphy of `p` in any regular category (`CategoryTheory.over_pullback_reflectsIsomorphisms_iff_isRegularEpi`), implying that every effective descent morphism in a regular category is a regular epimorphism (`CategoryTheory.IsEffectiveDescent.isRegularEpi`).
3. Internal equivalence relation structure on the canonical Eilenberg--Moore resolution pair in `Over B` (`CategoryTheory.over_algebra_main_pair_isInternalEqRel`), the general regular-category effective descent criterion via effectiveness of algebra pairs (`CategoryTheory.isEffectiveDescent_of_isRegularEpi_of_forall_algebra_isKernelPair`), and the Barr-Exact Descent Theorem (`CategoryTheory.IsBarrExact.isEffectiveDescent_iff_isRegularEpi`), together with `[Nontrivial]` positive and negative witnesses.
4. Effective descent of the canonical initial-to-terminal morphism `terminal.from (⊥_ Under X₀)` in coslice categories `Under X₀` over pointed finitely complete Bourn-protomodular categories and homological categories with binary coproducts (`CategoryTheory.Under.isEffectiveDescent_terminal_from_initial`, `CategoryTheory.IsHomological.isEffectiveDescent_under_terminal_from_initial`).
5. The Janelidze--Tholen Subcategory Descent Criterion characterizing effective descent along a fully faithful pullback-preserving functor between categories with pullbacks via essential-image descent along pullbacks (`CategoryTheory.isEffectiveDescent_iff_essImage_of_fullyFaithful`).

**Main declarations**

- `CategoryTheory.IsEffectiveDescent`, `CategoryTheory.isEffectiveDescent_iff`: Janelidze--Tholen effective descent morphisms via monadicity of `Over.pullback p`.
- `CategoryTheory.over_pullback_reflectsIsomorphisms_iff_isRegularEpi`, `CategoryTheory.IsEffectiveDescent.isRegularEpi`: conservativity of slice pullback and regular epimorphy of effective descent morphisms in regular categories.
- `CategoryTheory.over_algebra_main_pair_isInternalEqRel`, `CategoryTheory.isEffectiveDescent_of_isRegularEpi_of_forall_algebra_isKernelPair`, `CategoryTheory.IsBarrExact.isEffectiveDescent_of_isRegularEpi`, `CategoryTheory.IsBarrExact.isEffectiveDescent_iff_isRegularEpi`: canonical algebra equivalence relations and the Barr-Exact Descent Theorem.
- `CategoryTheory.Under.isEffectiveDescent_terminal_from_initial`, `CategoryTheory.IsHomological.isEffectiveDescent_under_terminal_from_initial`: effective descent of `terminal.from (⊥_ Under X₀)` in coslice categories.
- `CategoryTheory.IsEffectiveDescent.essImage_of_pullback_mem_essImage`, `CategoryTheory.isEffectiveDescent_of_essImage_of_fullyFaithful`, `CategoryTheory.isEffectiveDescent_iff_essImage_of_fullyFaithful`: the Janelidze--Tholen Subcategory Descent Criterion.

**Sources**: [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Borceux & Bourn 2004](https://doi.org/10.1007/978-1-4020-1962-3), *Mal’cev, Protomodular, Homological and Semi-Abelian Categories*; [Janelidze, Sobral & Tholen 2003](https://doi.org/10.1017/cbo9781107340985.011), *Beyond Barr Exactness: Effective Descent Morphisms*; [Janelidze & Tholen 1994](https://doi.org/10.1007/bf00878100), *Facets of descent, I*; [Janelidze & Tholen 1997](https://doi.org/10.1023/a:1008697013769), *Facets of Descent, II*; [Bourn & Janelidze 1998](https://doi.org/10.70930/tac/mzzcbybd), *Protomodularity, Descent, and semidirect products*


### Effective Epimorphisms, Effective Monomorphisms, and Hierarchy Separation

`PaperLib.CategoryTheory.RegularCategory.EffectiveEpi.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/EffectiveEpi/Basic.lean) · 59 public theorems · 25 definitions · 1,027 lines

This module develops the morphism-property and duality theory of effective epimorphisms (`EffectiveEpi`, `PaperLib.CategoryTheory.MorphismProperty.effectiveEpimorphisms`) and effective monomorphisms (`PaperLib.CategoryTheory.EffectiveMono`, `PaperLib.CategoryTheory.MorphismProperty.effectiveMonomorphisms`), establishes closure, retract, pushout/pullback, coproduct/product, cancellation, multiplicative, lattice, and family lemmas, specializes single-morphism criteria to types and `G`-sets, and proves sharp separation theorems across all four steps of the epimorphism hierarchy.

**Main declarations**

- `PaperLib.CategoryTheory.EffectiveMonoStruct`, `PaperLib.CategoryTheory.EffectiveMono`, `PaperLib.CategoryTheory.EffectiveMono.getStruct`, `PaperLib.CategoryTheory.EffectiveMono.lift`, `PaperLib.CategoryTheory.EffectiveMono.fac`, `PaperLib.CategoryTheory.EffectiveMono.uniq`, `PaperLib.CategoryTheory.isRegularMono_iff_effectiveMono`: joint-equalizer characterization of effective monomorphisms and agreement with `IsRegularMono` under cokernel pairs.
- `PaperLib.CategoryTheory.MorphismProperty.effectiveEpimorphisms`, `PaperLib.CategoryTheory.MorphismProperty.effectiveMonomorphisms`, `PaperLib.CategoryTheory.MorphismProperty.IsStableUnderProducts`: morphism properties of effective epimorphisms and monomorphisms and universe-polymorphic product stability.
- `PaperLib.CategoryTheory.EffectiveEpiStruct.op`, `PaperLib.CategoryTheory.EffectiveEpiStruct.unop`, `PaperLib.CategoryTheory.EffectiveMonoStruct.op`, `PaperLib.CategoryTheory.EffectiveMonoStruct.unop`, `PaperLib.CategoryTheory.effectiveMono_op_iff`, `PaperLib.CategoryTheory.effectiveEpi_op_iff`, `PaperLib.CategoryTheory.effectiveMono_unop_iff`, `PaperLib.CategoryTheory.effectiveEpi_unop_iff`, `PaperLib.CategoryTheory.MorphismProperty.effectiveEpimorphisms_op`, `PaperLib.CategoryTheory.MorphismProperty.effectiveMonomorphisms_op`: opposite-category duality.
- `PaperLib.CategoryTheory.RetractArrow.effectiveEpi`, `PaperLib.CategoryTheory.RetractArrow.effectiveMono`, `PaperLib.CategoryTheory.EffectiveEpi.of_arrowIso`, `PaperLib.CategoryTheory.effectiveEpi_iff_of_arrowIso`, `PaperLib.CategoryTheory.IsPushout.effectiveEpi`, `PaperLib.CategoryTheory.IsPullback.effectiveMono`, `PaperLib.CategoryTheory.effectiveEpiFamily_of_isEmpty_iff_isInitial`, `PaperLib.CategoryTheory.EffectiveEpiFamily.surjective_reindex`, `PaperLib.CategoryTheory.EffectiveEpiFamily.of_surjective_reindex`, `PaperLib.CategoryTheory.effectiveEpiFamily_reindex_iff_of_surjective`, `PaperLib.CategoryTheory.EffectiveEpiFamily.of_subfamily_factors`: stability, lattice, and family theorems.
- `PaperLib.CategoryTheory.Types.effectiveEpi_iff_surjective`, `PaperLib.Action.effectiveEpi_iff_surjective`, `PaperLib.CategoryTheory.exists_epi_not_strongEpi`, `PaperLib.CategoryTheory.exists_strongEpi_not_effectiveEpi`, `PaperLib.CategoryTheory.exists_effectiveEpi_not_isRegularEpi`, `PaperLib.CategoryTheory.exists_isRegularEpi_not_isSplitEpi`: surjectivity criteria and hierarchy separations.

**Literature-linked results**

- *theorem, exact match* — Opposite duality, agreement with regular monomorphisms under cokernel pairs, and strict separation of split, regular, effective, strong, and general epimorphisms. (8 declarations; Borceux 1994; Johnstone 2002)

**Sources**: [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*


### The Canonical Grothendieck Topology and Universally Effective Epimorphic Sieves

`PaperLib.CategoryTheory.RegularCategory.EffectiveEpi.CanonicalTopology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/EffectiveEpi/CanonicalTopology.lean) · 49 public theorems · 4 definitions · 654 lines

This module introduces universally effective epimorphic sieves and presieves (`PaperLib.CategoryTheory.Sieve.UniversallyEffectiveEpimorphic`, `PaperLib.CategoryTheory.Presieve.UniversallyEffectiveEpimorphic`) on an arbitrary category `C` and proves that they are precisely the covering sieves of the canonical Grothendieck topology `CategoryTheory.Sheaf.canonicalTopology C`:

- **Canonical topology characterization and closure**: a sieve `S` on `X : C` belongs to `Sheaf.canonicalTopology C X` if and only if every pullback `S.pullback g` is effective epimorphic (`Sheaf.mem_canonicalTopology_iff_universallyEffectiveEpimorphic`). Consequently, canonical covering sieves are effective epimorphic, universally effective epimorphic sieves satisfy maximality, pullback stability, transitivity, upward closure, and binary intersection closure, and a Grothendieck topology `J` is subcanonical if and only if all `J`-covering sieves are universally effective epimorphic (`GrothendieckTopology.subcanonical_iff_forall_universallyEffectiveEpimorphic`).
- **Singleton and family coverings and canonical Yoneda exactness**: pullback formulas for singleton-generated and family-generated sieves (`Sieve.pullback_generate_singleton`, `Sieve.pullback_ofArrows`) identify canonical singleton and family coverings with `UniversalEffectiveEpi` and `UniversalEffectiveEpiFamily`, and show via `TauCeti.CategoryTheory.Sites.KernelPair` that `(Sheaf.canonicalTopology C).yoneda` sends every universally effective epimorphism with pullbacks along itself to the coequalizer of its kernel pair, hence to a regular and effective epimorphism of canonical sheaves.
- **Comparisons with regular, coherent, extensive, and `Type u` topologies**: subcanonical inclusion comparisons `regularTopology C ≤ Sheaf.canonicalTopology C`, `coherentTopology C ≤ Sheaf.canonicalTopology C`, and `extensiveTopology C ≤ Sheaf.canonicalTopology C`, the three-way regular-category equivalence between `IsRegularEpi f`, singleton `regularTopology` membership, and singleton `Sheaf.canonicalTopology` membership, the joint-surjectivity criterion on `Type u`, and `[Nontrivial]` positive and negative witnesses on `Fin 2`.

**Main declarations**

- `PaperLib.CategoryTheory.Sieve.UniversallyEffectiveEpimorphic`, `PaperLib.CategoryTheory.Sieve.universallyEffectiveEpimorphic_def`, `PaperLib.CategoryTheory.Sieve.universallyEffectiveEpimorphic_iff`, `PaperLib.CategoryTheory.Sieve.universallyEffectiveEpimorphic_iff_forall_isSheafFor_yoneda`, `PaperLib.CategoryTheory.Presieve.UniversallyEffectiveEpimorphic`, `PaperLib.CategoryTheory.Presieve.universallyEffectiveEpimorphic_def`, `PaperLib.CategoryTheory.Presieve.universallyEffectiveEpimorphic_iff`, `PaperLib.CategoryTheory.Presieve.universallyEffectiveEpimorphic_iff_forall_pullback`, `PaperLib.CategoryTheory.Sieve.universallyEffectiveEpimorphic_arrows_iff`: universally effective epimorphic sieves and presieves.
- `PaperLib.CategoryTheory.Sheaf.mem_canonicalTopology_iff_universallyEffectiveEpimorphic`, `PaperLib.CategoryTheory.Sheaf.generate_mem_canonicalTopology_iff_universallyEffectiveEpimorphic`, `PaperLib.CategoryTheory.Sieve.UniversallyEffectiveEpimorphic.effectiveEpimorphic`, `PaperLib.CategoryTheory.Presieve.UniversallyEffectiveEpimorphic.effectiveEpimorphic`, `PaperLib.CategoryTheory.Sheaf.effectiveEpimorphic_of_mem_canonicalTopology`, `PaperLib.CategoryTheory.Sieve.UniversallyEffectiveEpimorphic.top`, `PaperLib.CategoryTheory.Sieve.UniversallyEffectiveEpimorphic.pullback`, `PaperLib.CategoryTheory.Sieve.UniversallyEffectiveEpimorphic.transitive`, `PaperLib.CategoryTheory.Sieve.UniversallyEffectiveEpimorphic.mono`, `PaperLib.CategoryTheory.Sieve.UniversallyEffectiveEpimorphic.inter`, `PaperLib.CategoryTheory.Presieve.UniversallyEffectiveEpimorphic.mono`: equivalence with `Sheaf.canonicalTopology` and closure properties.
- Under `PaperLib.CategoryTheory.GrothendieckTopology`: `universallyEffectiveEpimorphic_of_mem_of_subcanonical`, `effectiveEpimorphic_of_mem_of_subcanonical`, `subcanonical_iff_forall_universallyEffectiveEpimorphic`: subcanonicality criterion and consequences for covering sieves.
- `PaperLib.CategoryTheory.Sieve.pullback_generate_singleton`, `PaperLib.CategoryTheory.Sieve.pullback_generateSingleton`, `PaperLib.CategoryTheory.Sieve.pullback_ofArrows`, `PaperLib.CategoryTheory.Presieve.universallyEffectiveEpimorphic_singleton_iff`, `PaperLib.CategoryTheory.Sieve.universallyEffectiveEpimorphic_generateSingleton_iff`, `PaperLib.CategoryTheory.Sheaf.singleton_mem_canonicalTopology_iff`, `PaperLib.CategoryTheory.Sheaf.generateSingleton_mem_canonicalTopology_iff`, `PaperLib.CategoryTheory.Presieve.universallyEffectiveEpimorphic_ofArrows_iff`, `PaperLib.CategoryTheory.Sheaf.ofArrows_mem_canonicalTopology_iff`, `PaperLib.CategoryTheory.IsKernelPair.isColimitCanonicalYonedaCofork`, `PaperLib.CategoryTheory.Sheaf.isColimitCoforkCanonicalYoneda`, `PaperLib.CategoryTheory.Sheaf.isRegularEpi_canonicalYoneda_map`, `PaperLib.CategoryTheory.Sheaf.instEffectiveEpiCanonicalYonedaMap`: singleton and family coverings in the canonical topology and exactness of `(Sheaf.canonicalTopology C).yoneda`.
- `PaperLib.CategoryTheory.regularTopology_le_canonicalTopology`, `PaperLib.CategoryTheory.Sheaf.singleton_mem_canonicalTopology_of_effectiveEpi`, `PaperLib.CategoryTheory.Sieve.universallyEffectiveEpimorphic_generate_singleton_of_effectiveEpi`, `PaperLib.CategoryTheory.Presieve.universallyEffectiveEpimorphic_singleton_of_effectiveEpi`, `PaperLib.CategoryTheory.Regular.isRegularEpi_iff_singleton_mem_regularTopology`, `PaperLib.CategoryTheory.Regular.isRegularEpi_iff_singleton_mem_canonicalTopology`, `PaperLib.CategoryTheory.Regular.singleton_mem_regularTopology_iff_mem_canonicalTopology`, `PaperLib.CategoryTheory.coherentTopology_le_canonicalTopology`, `PaperLib.CategoryTheory.Sheaf.ofArrows_mem_canonicalTopology_of_effectiveEpiFamily`, `PaperLib.CategoryTheory.Presieve.universallyEffectiveEpimorphic_ofArrows_of_effectiveEpiFamily`, `PaperLib.CategoryTheory.extensiveTopology_le_canonicalTopology`, `PaperLib.CategoryTheory.Sheaf.ofArrows_mem_canonicalTopology_of_isIso_sigmaDesc`, `PaperLib.CategoryTheory.Presieve.universallyEffectiveEpimorphic_ofArrows_of_isIso_sigmaDesc`, `PaperLib.CategoryTheory.Types.universallyEffectiveEpimorphic_iff_surjective`, `PaperLib.CategoryTheory.Types.mem_canonicalTopology_iff_surjective`, `PaperLib.CategoryTheory.exists_nontrivial_universallyEffectiveEpimorphic`, `PaperLib.CategoryTheory.exists_not_universallyEffectiveEpimorphic`: subcanonical comparisons, `Type u` characterization, and `[Nontrivial]` witnesses.

**Literature-linked results**

- *theorem, exact match* — Characterization of covering sieves of the canonical topology and subcanonical topologies via universal effective epimorphicity. (4 declarations; Artin, Grothendieck & Verdier 1972; Mac Lane & Moerdijk 1992; Johnstone 2002)

**Sources**: [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 1: Théorie des topos (Exposés I à IV)*; [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*


### Categories of Descent Data, Bénabou–Roubaud Monadicity, and Effective Object Descent

`PaperLib.CategoryTheory.RegularCategory.EffectiveEpi.Descent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/EffectiveEpi/Descent.lean) · 77 public theorems · 27 definitions · 1,104 lines

Packages action-form descent data (`TauCeti.DescentDatum`) into `PaperLib.CategoryTheory.DescentCategory p`, proves the Bénabou–Roubaud isomorphism with `(Over.mapPullbackAdj p).toMonad.Algebra`, develops Vistoli full faithfulness, base change, arrow-isomorphism invariance, and cover refinement, and characterizes effective object descent in Barr-exact categories and `Type u`.

**Main declarations**

- `PaperLib.CategoryTheory.DescentCategory`, `PaperLib.CategoryTheory.DescentCategory.forget`, `PaperLib.CategoryTheory.DescentCategory.comparison`, `PaperLib.CategoryTheory.DescentCategory.IsEffective`, `PaperLib.CategoryTheory.DescentCategory.HasEffectiveDescent`: descent category and API.
- `PaperLib.CategoryTheory.DescentCategory.monadObjSwapIso`, `PaperLib.CategoryTheory.DescentCategory.toMonadAlgebra`, `PaperLib.CategoryTheory.DescentCategory.ofMonadAlgebra`, `PaperLib.CategoryTheory.DescentCategory.benabouRoubaudEquiv`, `PaperLib.CategoryTheory.DescentCategory.hasEffectiveDescent_iff_isEffectiveDescent`: Bénabou–Roubaud monadicity.
- `PaperLib.CategoryTheory.DescentCategory.fullyFaithfulComparison`, `PaperLib.CategoryTheory.DescentCategory.pullbackAlong`, `PaperLib.CategoryTheory.DescentCategory.comparisonPullbackAlongIso`, `PaperLib.CategoryTheory.DescentCategory.transportArrowEquiv`, `PaperLib.CategoryTheory.DescentCategory.comparisonTransportArrowIso`, `PaperLib.CategoryTheory.DescentCategory.refine`, `PaperLib.CategoryTheory.DescentCategory.comparisonRefineIso`, `PaperLib.CategoryTheory.DescentCategory.fullyFaithfulRefine`, `PaperLib.CategoryTheory.DescentCategory.hasEffectiveDescent_of_comp`, `PaperLib.CategoryTheory.IsEffectiveDescent.of_comp_universalEffectiveEpi`: full faithfulness, base change, arrow invariance, and cover refinement.
- `PaperLib.CategoryTheory.IsBarrExact.hasEffectiveDescent_iff_isRegularEpi`, `PaperLib.CategoryTheory.Types.instRegular`, `PaperLib.CategoryTheory.Types.isBarrExact`, `PaperLib.CategoryTheory.Types.hasEffectiveDescent_iff_surjective`: Barr-exact and `Type u` characterizations.

**Literature-linked results**

- *theorem, exact match* — Bénabou–Roubaud monadicity equivalence, cover refinement invariance, and equivalence of effective descent with regular epimorphisms in Barr-exact categories. (5 declarations; Bénabou & Roubaud 1970; Barr 1971; Janelidze, Sobral & Tholen 2003)

**Sources**: [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Bénabou & Roubaud 1970](https://zbmath.org/0287.18007), *Monades et descente*; [Vistoli 2004](https://doi.org/10.48550/arxiv.math/0412512), *Notes on Grothendieck topologies, fibered categories and descent theory*; [Janelidze, Sobral & Tholen 2003](https://doi.org/10.1017/cbo9781107340985.011), *Beyond Barr Exactness: Effective Descent Morphisms*; [Barr 1971](https://doi.org/10.1007/bfb0058580), *Exact categories*


### Descent Morphisms, Discrete Fibrations, and Coequalizer Descent Criteria

`PaperLib.CategoryTheory.RegularCategory.EffectiveEpi.DescentMorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/EffectiveEpi/DescentMorphism.lean) · 80 public theorems · 24 definitions · 1,489 lines

Develops categorical descent morphisms (`PaperLib.CategoryTheory.DescentCategory.IsDescentMorphism`), discrete fibrations of internal equivalence relations over kernel pairs (`PaperLib.CategoryTheory.DiscreteFibEqRel`), the coequalizer left adjoint `PaperLib.CategoryTheory.DescentCategory.comparisonLeftAdjoint p` to `PaperLib.CategoryTheory.DescentCategory.comparison p`, the Janelidze–Tholen characterization, base-change reduction, and the Sobral–Tholen criteria.

**Main declarations**

- `PaperLib.CategoryTheory.DescentCategory.IsDescentMorphism`, `PaperLib.CategoryTheory.DescentCategory.isDescentMorphism_iff`, `PaperLib.CategoryTheory.DescentCategory.isDescentMorphism_iff_of_arrowIso`: descent morphisms and invariance.
- `PaperLib.CategoryTheory.DescentCategory.snd`, `PaperLib.CategoryTheory.DescentCategory.symmIso`, `PaperLib.CategoryTheory.DescentCategory.isInternalEqRel`, `PaperLib.CategoryTheory.DiscreteFibEqRel`, `PaperLib.CategoryTheory.DescentCategory.equivDiscreteFibEqRel`: equivalence with $\mathrm{DFib}(\mathrm{Eq}(p))$.
- `PaperLib.CategoryTheory.HasCoequalizersOfInternalEqRel`, `PaperLib.CategoryTheory.DescentCategory.comparisonLeftAdjoint`, `PaperLib.CategoryTheory.DescentCategory.comparisonAdjunction`, `PaperLib.CategoryTheory.DiscreteFibEqRel.coequalizerFunctor`, `PaperLib.CategoryTheory.DiscreteFibEqRel.coequalizerFunctorIso`, and `DescentCategory.hasEffectiveDescent_iff_isDescentMorphism_and_reflectsIsomorphisms` (in `PaperLib.CategoryTheory`).
- `PaperLib.CategoryTheory.DescentCategory.isDescentMorphism_iff_universalEffectiveEpi`, `PaperLib.CategoryTheory.DescentCategory.isDescentMorphism_iff_forall_isPullback_isRegularEpi`: Janelidze–Tholen.
- `PaperLib.CategoryTheory.DescentCategory.hasEffectiveDescent_of_morphismProperty_isIso_hom`, `PaperLib.CategoryTheory.DescentCategory.forall_isDescentMorphism_hasEffectiveDescent_iff`: base-change reduction.
- Sobral–Tholen criteria (in `PaperLib.CategoryTheory`): `DescentCategory.hasEffectiveDescent_iff_forall_isColimit_universalEffectiveEpi`, `DescentCategory.hasEffectiveDescent_iff_forall_universalEffectiveEpi_coequalizer`, `DescentCategory.hasEffectiveDescent_of_exact_coequalizer_morphismProperty`.

**Literature-linked results**

- *theorem, exact match* — Janelidze–Tholen characterization of descent morphisms as universal effective epimorphisms and Sobral–Tholen coequalizer criteria for effective descent. (4 declarations; Janelidze & Tholen 1994; Janelidze & Tholen 1997; Sobral & Tholen 1992; Janelidze, Sobral & Tholen 2003)

**Sources**: [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Janelidze & Tholen 1994](https://doi.org/10.1007/bf00878100), *Facets of descent, I*; [Janelidze, Sobral & Tholen 2003](https://doi.org/10.1017/cbo9781107340985.011), *Beyond Barr Exactness: Effective Descent Morphisms*; [Janelidze & Tholen 1997](https://doi.org/10.1023/a:1008697013769), *Facets of Descent, II*; [Sobral & Tholen 1992](https://zbmath.org/0792.18002), *Effective descent morphisms and effective equivalence relations*


### Preservation and Reflection of Effective Epimorphisms and Effective Epimorphic Families

`PaperLib.CategoryTheory.RegularCategory.EffectiveEpi.Preserves` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/EffectiveEpi/Preserves.lean) · 60 public theorems · 7 definitions · 966 lines

This module develops general categorical preservation, reflection, cancellation, and slice/coslice criteria for effective epimorphisms (`CategoryTheory.EffectiveEpi`) and effective epimorphic families (`CategoryTheory.EffectiveEpiFamily`), resolving the `(co)limit` TODO in `Mathlib.CategoryTheory.EffectiveEpi.Preserves`:

1. **Pullback-free preservation by left adjoints**: every adjunction `L ⊣ R` induces explicit `EffectiveEpiFamilyStruct` and `EffectiveEpiStruct` data on images under `L` directly via `adj.homEquiv`, without assuming any limits or colimits in either category. Consequently, every left adjoint preserves arbitrary effective epimorphic families, finite effective epimorphic families, and effective epimorphisms.
2. **Natural isomorphism invariance and composition cancellation**: preservation and reflection of effective epimorphisms, finite effective epimorphic families, and arbitrary effective epimorphic families, as well as `Functor.EffectivelyEnough`, are invariant under natural isomorphism; preservation and reflection cancel along functor composition `F ⋙ G`; and `Functor.EffectivelyEnough` is closed under composition when the outer functor preserves effective epimorphisms into a `Preregular` target.
3. **(Co)limit criteria for preserving and reflecting effective epimorphisms**: preserving the coequalizer of the kernel pair of an effective epimorphism preserves its effectiveness without requiring pullback preservation; preserving kernel pairs and reflecting their coequalizers reflects effective epimorphisms; and any conservative regular-exact functor out of a `Regular` category both preserves and reflects effective epimorphisms (`PaperLib.CategoryTheory.Functor.effectiveEpi_map_iff`).
4. **Automatic reflection for fully faithful `EffectivelyEnough` functors**: any fully faithful functor `F : C ⥤ D` satisfying `F.EffectivelyEnough` automatically reflects arbitrary effective epimorphic families, eliminating the redundant reflection hypotheses from `Functor.reflects_preregular` and `Functor.reflects_precoherent`.
5. **Slice (`Over S`), coslice (`Under S`), and `[Nontrivial]` separation witnesses**: re-exporting `TauCeti.CategoryTheory.EffectiveEpi.Over`, `(Over.forget S)` unconditionally reflects arbitrary effective epimorphic families and preserves them when `[HasBinaryProducts C]`, yielding `PaperLib.CategoryTheory.Over.effectiveEpi_iff_left` and `PaperLib.CategoryTheory.Over.effectiveEpiFamily_iff_left`; slice postcomposition `Over.map q` and coslice cobase-change `Under.pushout q` preserve arbitrary effective epimorphic families whenever `Over.mapPullbackAdj q` and `Under.mapPushoutAdj q` exist; and explicit `[Nontrivial]` witnesses separate right adjoints from `PreservesEffectiveEpis` and general functors from `ReflectsEffectiveEpis`.

**Main declarations**

- `PaperLib.CategoryTheory.Adjunction.effectiveEpiFamilyStruct`, `PaperLib.CategoryTheory.Adjunction.effectiveEpiStruct`, `PaperLib.CategoryTheory.Adjunction.preservesEffectiveEpiFamilies`, `PaperLib.CategoryTheory.Adjunction.preservesFiniteEffectiveEpiFamilies`, `PaperLib.CategoryTheory.Adjunction.preservesEffectiveEpis`, `PaperLib.CategoryTheory.Functor.instPreservesEffectiveEpiFamiliesOfIsLeftAdjoint`, `PaperLib.CategoryTheory.Functor.instPreservesFiniteEffectiveEpiFamiliesOfIsLeftAdjoint`, `PaperLib.CategoryTheory.Functor.instPreservesEffectiveEpisOfIsLeftAdjoint`: pullback-free preservation of effective epimorphic families and effective epimorphisms by left adjoints.
- `PaperLib.CategoryTheory.Functor.PreservesEffectiveEpis.of_iso`, `PaperLib.CategoryTheory.Functor.preservesEffectiveEpis_iff_of_iso`, `PaperLib.CategoryTheory.Functor.PreservesFiniteEffectiveEpiFamilies.of_iso`, `PaperLib.CategoryTheory.Functor.preservesFiniteEffectiveEpiFamilies_iff_of_iso`, `PaperLib.CategoryTheory.Functor.PreservesEffectiveEpiFamilies.of_iso`, `PaperLib.CategoryTheory.Functor.preservesEffectiveEpiFamilies_iff_of_iso`, `PaperLib.CategoryTheory.Functor.ReflectsEffectiveEpis.of_iso`, `PaperLib.CategoryTheory.Functor.reflectsEffectiveEpis_iff_of_iso`, `PaperLib.CategoryTheory.Functor.ReflectsFiniteEffectiveEpiFamilies.of_iso`, `PaperLib.CategoryTheory.Functor.reflectsFiniteEffectiveEpiFamilies_iff_of_iso`, `PaperLib.CategoryTheory.Functor.ReflectsEffectiveEpiFamilies.of_iso`, `PaperLib.CategoryTheory.Functor.reflectsEffectiveEpiFamilies_iff_of_iso`, `PaperLib.CategoryTheory.Functor.EffectivelyEnough.of_iso`, `PaperLib.CategoryTheory.Functor.effectivelyEnough_iff_of_iso`: natural isomorphism invariance.
- `PaperLib.CategoryTheory.Functor.reflectsEffectiveEpis_of_comp`, `PaperLib.CategoryTheory.Functor.reflectsFiniteEffectiveEpiFamilies_of_comp`, `PaperLib.CategoryTheory.Functor.reflectsEffectiveEpiFamilies_of_comp`, `PaperLib.CategoryTheory.Functor.preservesEffectiveEpis_of_comp`, `PaperLib.CategoryTheory.Functor.preservesFiniteEffectiveEpiFamilies_of_comp`, `PaperLib.CategoryTheory.Functor.preservesEffectiveEpiFamilies_of_comp`, `PaperLib.CategoryTheory.Functor.instEffectivelyEnoughComp`: composition cancellation and closure of `Functor.EffectivelyEnough`.
- `PaperLib.CategoryTheory.effectiveEpi_map_of_preservesCoequalizer`, `PaperLib.CategoryTheory.Functor.PreservesEffectiveEpis.of_preservesCoequalizers`, `PaperLib.CategoryTheory.effectiveEpi_of_map_of_reflectsCoequalizer`, `Functor.ReflectsEffectiveEpis.of_preservesPullbacks_of_reflectsCoequalizers` (in `PaperLib.CategoryTheory`), `PaperLib.CategoryTheory.Functor.preservesEffectiveEpis_of_regular`, `PaperLib.CategoryTheory.Functor.reflectsEffectiveEpis_of_regular`, `PaperLib.CategoryTheory.Functor.effectiveEpi_map_iff`, `PaperLib.CategoryTheory.Functor.effectiveEpi_map_iff_of_regular`: kernel-pair and coequalizer criteria for preserving and reflecting effective epimorphisms.
- `PaperLib.CategoryTheory.Functor.effectiveEpiFamilyStructOfFullyFaithfulEffectivelyEnough`, and in `PaperLib.CategoryTheory.Functor`: `reflectsEffectiveEpiFamilies_of_full_of_faithful_of_effectivelyEnough`, `reflectsFiniteEffectiveEpiFamilies_of_full_of_faithful_of_effectivelyEnough`, `reflectsEffectiveEpis_of_full_of_faithful_of_effectivelyEnough`, `reflects_preregular_of_preservesEffectiveEpis`, `reflects_precoherent_of_preservesFiniteEffectiveEpiFamilies`: automatic reflection of effective epimorphic families along fully faithful `EffectivelyEnough` functors.
- `PaperLib.CategoryTheory.Over.effectiveEpiFamilyStructOfLeft`, `PaperLib.CategoryTheory.Over.effectiveEpiFamily_of_left`, `PaperLib.CategoryTheory.Over.instReflectsEffectiveEpiFamiliesForget`, `PaperLib.CategoryTheory.Over.preservesEffectiveEpiFamilies_forget`, `PaperLib.CategoryTheory.Over.effectiveEpi_iff_left`, `PaperLib.CategoryTheory.Over.effectiveEpiFamily_iff_left`, `PaperLib.CategoryTheory.Over.preservesEffectiveEpiFamilies_map`, `PaperLib.CategoryTheory.Under.preservesEffectiveEpiFamilies_pushout`, `PaperLib.CategoryTheory.exists_rightAdjoint_not_preservesEffectiveEpis`, `PaperLib.CategoryTheory.exists_functor_not_reflectsEffectiveEpis`: slice/coslice characterizations and `[Nontrivial]` separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Preservation of effective epimorphisms and effective epimorphic families by left adjoints and slice/coslice functors. (6 declarations; Artin, Grothendieck & Verdier 1972; Borceux 1994)

**Sources**: [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 1: Théorie des topos (Exposés I à IV)*


### Universally Effective Epimorphisms and Universally Effective Epimorphic Families

`PaperLib.CategoryTheory.RegularCategory.EffectiveEpi.Universal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/EffectiveEpi/Universal.lean) · 40 public theorems · 7 definitions · 955 lines

This module develops universally effective epimorphisms (`PaperLib.CategoryTheory.UniversalEffectiveEpi`) and universally effective epimorphic families (`PaperLib.CategoryTheory.UniversalEffectiveEpiFamily`) across arbitrary categories, categories with pullbacks, regular categories, finitary pre-extensive categories, and the category of types:

- **Pullback-free single morphisms**: `PaperLib.CategoryTheory.UniversalEffectiveEpi` via `IsPullback`, automatic `EffectiveEpi` pullback instances discharging `TauCeti` descent/refinement hypotheses, split-epi and isomorphism instances, base-change stability, and `Regular` characterizations.
- **Composition, retracts, cancellation, and descent**: `PaperLib.CategoryTheory.UniversalEffectiveEpi.effectiveEpi_comp`, multiplicativity, retract stability, right cancellation, and `MorphismProperty.DescendsAlong` for isomorphisms, monomorphisms, epimorphisms, and universally effective epimorphisms.
- **Families and unrestricted transitivity**: `PaperLib.CategoryTheory.UniversalEffectiveEpiFamily`, base change, reindexing, pre-extensive coproduct covers, unrestricted transitivity over arbitrary index types, `Precoherent` sufficiency, `Type u` characterizations, and a 4-object separation.

**Main declarations**

- `PaperLib.CategoryTheory.UniversalEffectiveEpi`, `PaperLib.CategoryTheory.universalEffectiveEpi_iff`, `PaperLib.CategoryTheory.universalEffectiveEpi_iff_forall_pullback_fst`, `PaperLib.CategoryTheory.MorphismProperty.universalEffectiveEpimorphisms`, `PaperLib.CategoryTheory.MorphismProperty.universalEffectiveEpimorphisms_eq_universally`: pullback-free class and morphism property of universally effective epimorphisms.
- `PaperLib.CategoryTheory.IsPullback.effectiveEpi_fst`, `PaperLib.CategoryTheory.IsPullback.effectiveEpi_snd`, `PaperLib.CategoryTheory.IsPullback.universalEffectiveEpi_fst`, `PaperLib.CategoryTheory.IsPullback.universalEffectiveEpi_snd`, `PaperLib.CategoryTheory.universalEffectiveEpi_iff_effectiveEpi_of_regular`, `PaperLib.CategoryTheory.universalEffectiveEpi_iff_isRegularEpi_of_regular`, `PaperLib.CategoryTheory.preregular_of_forall_universalEffectiveEpi`: base-change stability and regular-category characterizations.
- `PaperLib.CategoryTheory.UniversalEffectiveEpi.effectiveEpi_comp`, `PaperLib.CategoryTheory.RetractArrow.universalEffectiveEpi`, `PaperLib.CategoryTheory.isIso_pullback_fst_iff_of_universalEffectiveEpi`, `PaperLib.CategoryTheory.mono_pullback_fst_iff_of_universalEffectiveEpi`, `PaperLib.CategoryTheory.epi_of_epi_pullback_fst_of_universalEffectiveEpi`, `PaperLib.CategoryTheory.epi_pullback_fst_iff_of_universalEffectiveEpi`, `PaperLib.CategoryTheory.MorphismProperty.instDescendsAlongUniversally`, `PaperLib.CategoryTheory.universally_epimorphisms_pullback_fst_iff_of_universalEffectiveEpi`, `PaperLib.CategoryTheory.universalEffectiveEpi_pullback_fst_iff`: composition, retracts, right cancellation, and descent equivalences along universally effective epimorphisms.
- `PaperLib.CategoryTheory.UniversalEffectiveEpiFamily`, `PaperLib.CategoryTheory.universalEffectiveEpiFamily_iff`, `PaperLib.CategoryTheory.universalEffectiveEpi_iff_universalEffectiveEpiFamily`, `PaperLib.CategoryTheory.universalEffectiveEpiFamily_iff_forall_pullback_fst`, `PaperLib.CategoryTheory.UniversalEffectiveEpiFamily.of_isPullback`, `PaperLib.CategoryTheory.UniversalEffectiveEpiFamily.reindex`, `PaperLib.CategoryTheory.UniversalEffectiveEpiFamily.transitive`, `PaperLib.CategoryTheory.precoherent_of_forall_finite_universalEffectiveEpiFamily`, `PaperLib.CategoryTheory.Types.universalEffectiveEpiFamily_iff`, `PaperLib.CategoryTheory.Types.universalEffectiveEpi_iff_surjective`: universally effective epimorphic families, unrestricted transitivity, precoherence, and characterizations in `Type u`.
- `PaperLib.CategoryTheory.exists_nontrivial_universalEffectiveEpi`, `PaperLib.CategoryTheory.exists_not_universalEffectiveEpi`, `PaperLib.CategoryTheory.exists_isRegularEpi_not_universalEffectiveEpi`: `[Nontrivial]` non-vacuity and sharp separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Stability, descent of isomorphisms/monomorphisms, regularity/coherence implications, and separation from non-universal regular epimorphisms. (7 declarations; Artin, Grothendieck & Verdier 1972; Johnstone 2002; Carboni, Lack & Walters 1993)

**Sources**: [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 1: Théorie des topos (Exposés I à IV)*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Carboni, Lack & Walters 1993](https://doi.org/10.1016/0022-4049(93)90035-r), *Introduction to extensive and distributive categories*


### Homological Categories and Slice Exactness Stability

`PaperLib.CategoryTheory.RegularCategory.Homological` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/Homological.lean) · 28 public theorems · 1 definitions · 397 lines

This module develops Borceux--Bourn homological categories (pointed, regular, Bourn-protomodular categories) together with their equivalence with pointed regular pointed-protomodular categories, their relationship to semi-abelian and abelian categories, and the slice (`Over X`) stability of regular epimorphisms, regularity, Bourn protomodularity, homologicality over initial objects, and Barr exactness:

1. Definition of `CategoryTheory.IsHomological` and its characterization via pointed protomodularity (`CategoryTheory.isHomological_iff_isProtomodular`), showing that semi-abelian and abelian categories are homological and that a category with zero morphisms, binary coproducts, and cokernels is semi-abelian if and only if it is both homological and Barr-exact.
2. Characterization of regular epimorphisms in `Over X` via `Over.forget X` when `C` has binary products, inheritance of regularity by `Over X`, and preservation of regular epimorphisms by slice pullback functors `Over.pullback p`.
3. Inheritance of Bourn protomodularity by `Over X` via conservative pullback-preserving reflection along `Over.forget X` (`CategoryTheory.IsBournProtomodular.of_reflectsIsomorphisms`), and homologicality of `Over I` whenever `I` is initial in a regular Bourn-protomodular category.
4. Projection of internal equivalence relations and lifting of kernel pairs along `Over.forget B`, establishing Barr exactness of every slice category `Over B` of a Barr-exact category `C`, accompanied by nontrivial positive and negative witnesses.

**Main declarations**

- `CategoryTheory.IsHomological`, `CategoryTheory.isHomological_iff`, `CategoryTheory.isHomological_iff_isProtomodular`: Borceux--Bourn homological categories and their pointed-protomodular characterization.
- `CategoryTheory.IsSemiAbelian.isHomological`, `CategoryTheory.isHomological_of_abelian`, `CategoryTheory.isSemiAbelian_iff_isHomological_and_isBarrExact`: semi-abelian and abelian homologicality and exactness decomposition of semi-abelian categories.
- `CategoryTheory.Over.isRegularEpi_iff_left`, `CategoryTheory.Over.regular`, `CategoryTheory.Over.pullback_preserves_isRegularEpi`: regular epimorphisms and regularity in slice categories `Over X`.
- `CategoryTheory.IsBournProtomodular.over`, `CategoryTheory.IsHomological.over_of_isInitial`, `CategoryTheory.IsHomological.over_initial`: slice stability of Bourn protomodularity and homologicality over initial objects.
- `CategoryTheory.IsInternalEqRel.left_of_over`, `CategoryTheory.Over.isKernelPair_homMk`, `CategoryTheory.Over.isBarrExact`: slice stability of Barr exactness.

**Sources**: [Borceux & Bourn 2004](https://doi.org/10.1007/978-1-4020-1962-3), *Mal’cev, Protomodular, Homological and Semi-Abelian Categories*; [Barr, Grillet & van Osdol 1971](https://doi.org/10.1007/bfb0058579), *Exact Categories and Categories of Sheaves*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Janelidze, Márki & Tholen 2002](https://doi.org/10.1016/s0022-4049(01)00103-7), *Semi-abelian categories*; [Bourn 1991](https://doi.org/10.1007/bfb0084212), *Normalization equivalence, kernel equivalence and affine categories*


### Gran--Lack Effective Descent and Ideally Exact Categories

`PaperLib.CategoryTheory.RegularCategory.IdeallyExact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/IdeallyExact.lean) · 23 public theorems · 4 definitions · 841 lines

This module establishes the Gran--Lack Effective Descent Theorem for semi-localizations of Barr-exact, Bourn-protomodular categories and develops Janelidze's ideally exact categories together with their semi-abelian and semi-localization properties:

1. Inheritance of Borceux--Bourn homologicality (`CategoryTheory.IsHomological`) by any semi-localization `i : D ⥤ C` of a homological category `C` (`CategoryTheory.IsSemiLocalization.isHomological`).
2. The Gran--Lack Effective Descent Theorem (`CategoryTheory.IsSemiLocalization.isEffectiveDescent_iff_isRegularEpi`), showing via Bourn-protomodular reflection of kernel pairs along slice pullbacks and functorial preservation of internal equivalence relations that in any semi-localization of a Barr-exact, Bourn-protomodular category, effective descent morphisms coincide with regular epimorphisms.
3. Janelidze's ideally exact categories (`CategoryTheory.IsIdeallyExact`) — Barr-exact, Bourn-protomodular categories with finite coproducts in which every morphism from an initial object to a terminal object is a regular epimorphism — along with their characterization over regular categories with finite coproducts (`CategoryTheory.isIdeallyExact_iff_of_limits`) and effective descent consequences.
4. Characterization of semi-abelian categories as pointed ideally exact categories (`CategoryTheory.IsSemiAbelian.isIdeallyExact`, `CategoryTheory.isSemiAbelian_iff_isIdeallyExact_and_hasZeroObject`), inheritance of regular epimorphy and effective descent for initial-to-terminal morphisms by semi-localizations of ideally exact categories, and `[Nontrivial]` positive and negative witnesses (`GrpCat.{0}`, `Type u`, and `Discrete Bool`).

**Main declarations**

- `CategoryTheory.IsSemiLocalization.isHomological`: homologicality of any semi-localization of a homological category.
- `CategoryTheory.IsSemiLocalization.isEffectiveDescent_of_isRegularEpi`, `CategoryTheory.IsSemiLocalization.isEffectiveDescent_iff_isRegularEpi`: the Gran--Lack Effective Descent Theorem.
- `CategoryTheory.IsIdeallyExact`, `CategoryTheory.isIdeallyExact_iff`, `CategoryTheory.isIdeallyExact_iff_of_limits`: ideally exact categories and their characterization when regularity and finite coproducts are present.
- `CategoryTheory.IsIdeallyExact.isBarrExact`, `CategoryTheory.IsIdeallyExact.hasFiniteCoproducts`, `CategoryTheory.IsIdeallyExact.regular`, `CategoryTheory.IsIdeallyExact.hasFiniteLimits`, `CategoryTheory.IsIdeallyExact.isBournProtomodular`, `CategoryTheory.IsIdeallyExact.isRegularEpi_initial_to_terminal`, `CategoryTheory.IsIdeallyExact.isEffectiveDescent_of_isRegularEpi`, `CategoryTheory.IsIdeallyExact.isEffectiveDescent_iff_isRegularEpi`, `CategoryTheory.IsIdeallyExact.isEffectiveDescent_initial_to_terminal`: structural and descent properties of ideally exact categories.
- `CategoryTheory.IsSemiAbelian.isIdeallyExact`, `CategoryTheory.isSemiAbelian_iff_isIdeallyExact_and_hasZeroObject`, `CategoryTheory.exists_nontrivial_isIdeallyExact`, `CategoryTheory.not_isIdeallyExact_type`, `CategoryTheory.not_isIdeallyExact_discrete_bool`: semi-abelian comparison and positive/negative witnesses.
- `CategoryTheory.IsSemiLocalization.isRegularEpi_initial_to_terminal`, `CategoryTheory.IsSemiLocalization.isEffectiveDescent_initial_to_terminal`, `CategoryTheory.IsSemiLocalization.isRegularEpi_terminal_from_initial`, `CategoryTheory.IsSemiLocalization.isEffectiveDescent_terminal_from_initial`: regular epimorphy and effective descent of initial-to-terminal morphisms in semi-localizations of ideally exact categories.

**Sources**: [Borceux & Bourn 2004](https://doi.org/10.1007/978-1-4020-1962-3), *Mal’cev, Protomodular, Homological and Semi-Abelian Categories*; [Barr, Grillet & van Osdol 1971](https://doi.org/10.1007/bfb0058579), *Exact Categories and Categories of Sheaves*; [Janelidze, Sobral & Tholen 2003](https://doi.org/10.1017/cbo9781107340985.011), *Beyond Barr Exactness: Effective Descent Morphisms*; [Janelidze, Márki & Tholen 2002](https://doi.org/10.1016/s0022-4049(01)00103-7), *Semi-abelian categories*; [Janelidze & Tholen 1994](https://doi.org/10.1007/bf00878100), *Facets of descent, I*; [Cassidy, Hébert & Kelly 1985](https://doi.org/10.1017/s1446788700023624), *Reflective subcategories, localizations and factorization systems*


### Split Extensions, BJK Monadicity of Internal Actions, and the Action--Extension Isomorphism

`PaperLib.CategoryTheory.RegularCategory.InternalAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/InternalAction.lean) · 56 public theorems · 54 definitions · 1,422 lines

This module develops categories of split extensions with fixed kernel `SplitExtCat X`, isomorphism classes of split extensions `SplExtObj B X` and their contravariant pullback change-of-base functor `splExtFunctor X : Cᵒᵖ ⥤ Type (max u v)`, the contravariant internal-action functor `actFunctor X : Cᵒᵖ ⥤ Type (max u v)` via base change on the Bourn--Janelidze monad `bFlatMonad B`, and the Borceux--Janelidze--Kelly Monadicity Theorem establishing that in any semi-abelian category `C`, the Eilenberg--Moore comparison functor `PtCat.bFlatComparison B : PtCat B ⥤ BFlatAction B` is an equivalence of categories, inducing a natural isomorphism `actFunctor X ≅ splExtFunctor X`.

**Main declarations**

- `CategoryTheory.SplitExtCat`, `CategoryTheory.SplitExtCat.Hom`: split extensions with fixed kernel `X` and their morphisms fixing `X`.
- `CategoryTheory.SplExtObj`, `CategoryTheory.SplExtObj.pullbackMap`, `CategoryTheory.splExtFunctor`: isomorphism classes of split extensions of `B` by `X` and the contravariant split-extension functor `Cᵒᵖ ⥤ Type (max u v)`.
- `CategoryTheory.bFlatBaseChange`, `CategoryTheory.BFlatActionObj`, `CategoryTheory.actFunctor`: contravariant base change on `bFlatMonad` and the internal-action functor `Cᵒᵖ ⥤ Type (max u v)`.
- `CategoryTheory.IsSemiAbelian.hasCoequalizers`, `CategoryTheory.IsSemiAbelian.monadicRightAdjointKerFunctor`, `CategoryTheory.IsSemiAbelian.isEquivalence_bFlatComparison`: coequalizers in semi-abelian categories and Borceux--Janelidze--Kelly monadicity of `PtCat.kerFunctor B`.
- `CategoryTheory.SplExtObj.equivBFlatActionObj`, `CategoryTheory.actIsoSplExt`, `CategoryTheory.SplExtObj.nontrivial_multiplicative_int`, `CategoryTheory.BFlatActionObj.nontrivial_multiplicative_int`: natural bijection `SplExtObj B X ≃ BFlatActionObj B X`, natural isomorphism `actFunctor X ≅ splExtFunctor X`, and nontriviality witnesses on `GrpCat.of (Multiplicative ℤ)`.

**Sources**: [Borceux & Bourn 2004](https://doi.org/10.1007/978-1-4020-1962-3), *Mal’cev, Protomodular, Homological and Semi-Abelian Categories*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Borceux, Janelidze & Kelly 2005](https://openalex.org/W2752228007), *Internal object actions*; [Borceux, Janelidze & Kelly 2005](https://openalex.org/W150455575), *On the representability of actions in a semi-abelian category*; [Bourn & Janelidze 1998](https://doi.org/10.70930/tac/mzzcbybd), *Protomodularity, Descent, and semidirect products*; [Janelidze, Márki & Tholen 2002](https://doi.org/10.1016/s0022-4049(01)00103-7), *Semi-abelian categories*


### Internal Binary Relations and Equivalence Relations on Subobjects

`PaperLib.CategoryTheory.RegularCategory.InternalRelation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/InternalRelation/Basic.lean) · 132 public theorems · 17 definitions · 1,029 lines

This module develops the subobject calculus of internal binary relations `Subobject (X ⨯ Y)` and bundled internal equivalence relations `EqRel A` in categories with binary products and pullbacks, together with strong and regular epimorphism descent for `Subobject.Factors` and bridges to parallel-pair internal equivalence relations (`IsInternalEqRel`), effective equivalence relations (`IsEffectiveEqRel`, `EffEqRel`), regular quotients (`RegQuot`), and Barr-exact categories (`IsBarrExact`).

**Main declarations**

- `CategoryTheory.Subobject.factors_of_comp_strongEpi`, `CategoryTheory.Subobject.factors_comp_iff_of_strongEpi`, `CategoryTheory.Subobject.factors_of_comp_isRegularEpi`, `CategoryTheory.Subobject.factors_comp_iff_of_isRegularEpi`: strong and regular epimorphism descent for `Subobject.Factors`.
- `CategoryTheory.Relates`, `CategoryTheory.rel_le_iff_relates`, `CategoryTheory.rel_eq_iff_relates`: generalized-element relation predicate and Yoneda extensionality for binary relations in `Subobject (X ⨯ Y)`.
- `CategoryTheory.diagRel`, `CategoryTheory.opRel`, `CategoryTheory.pullbackRel`, `CategoryTheory.kerPairRel`: diagonal, opposite, preimage, and kernel-pair binary relations.
- `CategoryTheory.IsReflRel`, `CategoryTheory.IsSymmRel`, `CategoryTheory.IsTransRel`, `CategoryTheory.IsEquivRel`: reflexivity, symmetry, transitivity, and equivalence-relation predicates on `Subobject (A ⨯ A)` and their closure properties.
- `CategoryTheory.EqRel`, `CategoryTheory.EqRel.toSubobjectOrderEmbedding`, `CategoryTheory.EqRel.kerPair`, `CategoryTheory.EqRel.pullback`: bundled internal equivalence relations on `A`, their bounded meet-semilattice structure, kernel pairs, and pullbacks.
- `CategoryTheory.isEquivRel_iff_isInternalEqRel`, `CategoryTheory.eqRelOfIsInternalEqRel`, `CategoryTheory.isEffectiveEqRel_arrow_iff_exists_kerPair`, `CategoryTheory.IsBarrExact.exists_regularEpi_eq_kerPair`, `CategoryTheory.effEqRelOrderEmbeddingEqRel`, `CategoryTheory.IsBarrExact.effEqRelOrderIsoEqRel`, `CategoryTheory.IsBarrExact.regQuotOrderIsoEqRel`: bridges between subobject equivalence relations, parallel-pair equivalence relations, effective equivalence relations, and regular quotients.

**Sources**: [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Barr, Grillet & van Osdol 1971](https://doi.org/10.1007/bfb0058579), *Exact Categories and Categories of Sheaves*; [Freyd & Scedrov 1990](https://doi.org/10.1016/s0924-6509(08)x7003-5), *Categories, Allegories*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Carboni, Kelly & Pedicchio 1993](https://doi.org/10.1007/bf00872942), *Some remarks on Maltsev and Goursat categories*


### Relational Composition, Freyd's Modular Laws, and Regular Functor Transport

`PaperLib.CategoryTheory.RegularCategory.InternalRelation.Composition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/InternalRelation/Composition.lean) · 67 public theorems · 4 definitions · 981 lines

This module develops the composition calculus of internal binary relations in regular categories, following Carboni, Kelly, and Pedicchio:

1. Permanence properties of regular epimorphisms (equivalence with strong epimorphisms, closure under composition and binary products, right-cancellation, and common refinement of finite families) together with generalized-element characterizations of regular image subobjects `Limits.imageSubobject` and direct-image functors `Subobject.«exists»`.
2. Relational composition `relComp R S : Subobject (X ⨯ Z)` of internal binary relations `R : Subobject (X ⨯ Y)` and `S : Subobject (Y ⨯ Z)`, the Carboni--Kelly--Pedicchio generalized-element formula, monotonicity, associativity, identity and opposite-involution laws, relational characterizations of transitivity and equivalence-relation permutability, bundled permuting composites `EqRel.ofRelCompComm`, and product projection kernel-pair composites.
3. Freyd's modular laws `relComp R S ⊓ T ≤ relComp (R ⊓ relComp T (opRel S)) S` and `T ⊓ relComp R S ≤ relComp R (relComp (opRel R) T ⊓ S)`.
4. Pointwise regularity of functor categories `D ⥤ C`, functorial transport `Functor.mapRel` and `EqRel.map` of internal relations along finite-limit-preserving and regular functors, and order reflection along jointly conservative families of finite-limit-preserving functors.

**Main declarations**

- `CategoryTheory.Regular.isRegularEpi_comp`, `CategoryTheory.Regular.isRegularEpi_of_comp`, `CategoryTheory.Regular.isRegularEpi_prod_map`, `CategoryTheory.Regular.exists_common_regularEpi_fin`, `CategoryTheory.Regular.imageSubobject_factors_iff`, `CategoryTheory.Regular.exists_factors_iff`: permanence of regular epimorphisms and generalized-element characterizations of regular images.
- `CategoryTheory.relComp`, `CategoryTheory.relates_relComp_iff`, `CategoryTheory.relComp_assoc`, `CategoryTheory.diagRel_relComp`, `CategoryTheory.relComp_diagRel`, `CategoryTheory.opRel_relComp`, `CategoryTheory.isTransRel_iff_relComp_le`, `CategoryTheory.isEquivRel_relComp_iff_comm`, `CategoryTheory.EqRel.ofRelCompComm`, `CategoryTheory.kerPairRel_relComp_of_isLimit_binaryFan`: internal relation composition calculus.
- `CategoryTheory.relComp_inf_le`, `CategoryTheory.inf_relComp_le`: Freyd's modular laws.
- `CategoryTheory.NatTrans.isRegularEpi_iff_app`, `CategoryTheory.InternalRelation.instRegularFunctor`, `CategoryTheory.Functor.mapRel`, `CategoryTheory.EqRel.map`, `CategoryTheory.Functor.mapRel_relComp`, `CategoryTheory.Functor.rel_le_of_forall_mapRel_le`: functor category regularity, regular functor transport of relations, and jointly conservative order reflection.

**Sources**: [Freyd & Scedrov 1990](https://doi.org/10.1016/s0924-6509(08)x7003-5), *Categories, Allegories*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Barr, Grillet & van Osdol 1971](https://doi.org/10.1007/bfb0058579), *Exact Categories and Categories of Sheaves*; [Carboni, Kelly & Pedicchio 1993](https://doi.org/10.1007/bf00872942), *Some remarks on Maltsev and Goursat categories*


### Iterated Alternating Composition, $n$-Permutable Categories, and Gumm Categories

`PaperLib.CategoryTheory.RegularCategory.InternalRelation.Permutability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/InternalRelation/Permutability.lean) · 63 public theorems · 8 definitions · 1,033 lines

This module develops the Carboni--Kelly--Pedicchio theory of iterated alternating relational composition and $n$-permutable regular categories together with Gumm's shifting lemma, the Goursat to Gumm implication, and positive and negative categorical witnesses. All results are proved under standard Lean axioms.

**Main definitions**

- `CategoryTheory.altRelComp`: `n`-fold iterated alternating composition `(R, S)_n` of internal binary relations.
- `CategoryTheory.IsPermutableCategory`, `CategoryTheory.IsRegularMaltsevCategory`, `CategoryTheory.IsGoursatCategory`: `n`-permutable, Mal'tsev (`n = 2`), and Goursat (`n = 3`) regular categories.
- `CategoryTheory.IsPermutableCategory.eqRelJoin`, `CategoryTheory.IsPermutableCategory.eqRelLattice`: equivalence-relation join formula and lattice structure on `EqRel A` in an `n`-permutable regular category (`2 ≤ n`).
- `CategoryTheory.IsGummCategory`: categories satisfying Gumm's shifting lemma.

**Main results**

- `CategoryTheory.altRelComp_succ_of_even`, `CategoryTheory.altRelComp_succ_of_odd`, `CategoryTheory.opRel_altRelComp_of_odd`, `CategoryTheory.opRel_altRelComp_of_even`, `CategoryTheory.Functor.mapRel_altRelComp`, `CategoryTheory.relates_altRelComp_iff_chain`: right recurrences, opposite-relation involution, regular functor preservation, and generalized `(n + 1)`-chain characterization.
- `CategoryTheory.isPermutableCategory_iff_forall_isEquivRel`, `CategoryTheory.IsPermutableCategory.altRelComp_eq_of_ge`, `CategoryTheory.IsPermutableCategory.mono`, `CategoryTheory.IsPermutableCategory.isLUB_eqRelJoin`, `CategoryTheory.EqRel.map_eqRelJoin`: the Carboni--Kelly--Pedicchio characterization, stabilization hierarchy, and functorial equivalence-relation join lattice.
- `CategoryTheory.isGummCategory_iff_rel`, `CategoryTheory.IsPermutableCategory.isGummCategory_of_three`, `CategoryTheory.IsGoursatCategory.isGummCategory`, `CategoryTheory.IsRegularMaltsevCategory.isGummCategory`: relational characterization of Gumm regular categories and the Goursat-implies-Gumm theorem.
- `GrpCat.isRegularMaltsevCategory`, `GrpCat.isPermutableCategory`, `GrpCat.isGummCategory`, `CategoryTheory.not_isPermutableCategory_type`, `CategoryTheory.not_isGummCategory_type`, `CategoryTheory.altRelComp_three_comm_of_card_le_three`: positive group and negative finite-set witnesses.

**Sources**: [Borceux & Bourn 2004](https://doi.org/10.1007/978-1-4020-1962-3), *Mal’cev, Protomodular, Homological and Semi-Abelian Categories*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Carboni, Kelly & Pedicchio 1993](https://doi.org/10.1007/bf00872942), *Some remarks on Maltsev and Goursat categories*; [Gumm 1983](https://doi.org/10.1090/memo/0286), *Geometrical methods in congruence modular algebras*


### Relative Cell Complexes, Cellular Closure, and Quillen's Small Object Argument

`PaperLib.CategoryTheory.RegularCategory.LiftingProperties.CellularClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/LiftingProperties/CellularClosure.lean) · 56 public theorems · 5 definitions · 815 lines

This module develops the cofibrant hull operators associated to a generating morphism property `I` on a category `C` in an index universe `w`—namely the class of relative `I`-cell complexes (`PaperLib.CategoryTheory.MorphismProperty.relativeCellComplexes`) and its retract-cellular hull (`PaperLib.CategoryTheory.MorphismProperty.cellularClosure`)—together with their universal least-hull properties, right-lifting invariance, and the weak factorization systems produced by Quillen's small object argument (`CategoryTheory.MorphismProperty.HasSmallObjectArgument`).

**Main declarations (inside `namespace PaperLib.CategoryTheory`)**

- `MorphismProperty.relativeCellComplexes`, `MorphismProperty.cellularClosure`: the class of `w`-indexed transfinite compositions of pushouts of `w`-coproducts of morphisms in `I`, and its arrow-retract closure.
- `MorphismProperty.mem_relativeCellComplexes_of_transfiniteCompositionOfShape`, `MorphismProperty.mem_relativeCellComplexes_of_relativeCellComplex`: bridges from `MorphismProperty.TransfiniteCompositionOfShape` and `HomotopicalAlgebra.RelativeCellComplex`.
- `MorphismProperty.le_pushouts_coproducts`, `MorphismProperty.pushouts_coproducts_le_relativeCellComplexes`, `MorphismProperty.le_relativeCellComplexes`, `MorphismProperty.relativeCellComplexes_le_cellularClosure`, `MorphismProperty.le_cellularClosure`, `MorphismProperty.relativeCellComplexes_le_llp_rlp`, `MorphismProperty.cellularClosure_le_llp_rlp`, `MorphismProperty.relativeCellComplexes_monotone`, `MorphismProperty.cellularClosure_monotone`, `MorphismProperty.rlp_relativeCellComplexes`, `MorphismProperty.rlp_cellularClosure`: soundness inclusion chain, monotonicity, and invariance of right lifting classes.
- `MorphismProperty.relativeCellComplexes_le_of_isStable`, `MorphismProperty.relativeCellComplexes_le_iff`, `MorphismProperty.cellularClosure_le_of_isStable`, `MorphismProperty.cellularClosure_le_iff`, `MorphismProperty.cellularClosure_le_of_isLeftSaturated`, `MorphismProperty.cellularClosure_le_iff_of_isLeftSaturated`: universal least-hull characterizations and boundary laws (`⊥`, `isomorphisms C`, `⊤`, `isoClosure`).
- `MorphismProperty.instIsWeakFactorizationSystemLlpRlpOfHasSmallObjectArgument`, `MorphismProperty.llp_rlp_eq_cellularClosure`, `MorphismProperty.smallObjectCellFunctorialFactorization`, `MorphismProperty.instHasFunctorialFactorizationRelativeCellComplexes`, `MorphismProperty.instHasFunctorialFactorizationCellularClosure`, `MorphismProperty.instIsWeakFactorizationSystemCellularClosure`, `MorphismProperty.instIsLeftSaturatedCellularClosure`, `MorphismProperty.exists_factorization_relativeCellComplexes`, `MorphismProperty.mem_llp_rlp_iff_exists_retract_relativeCellComplexes`: Quillen's small object argument weak factorization system, genuine relative `I`-cell functorial factorization, and retract characterization of `I.rlp.llp`.
- `MorphismProperty.instIsSmallSingle`, `MorphismProperty.hasSmallObjectArgument_of_isCardinalPresentable`, `MorphismProperty.hasSmallObjectArgument_of_isFinitelyPresentable`, `MorphismProperty.hasSmallObjectArgument_of_finite_type`, `MorphismProperty.hasSmallObjectArgument_single_of_finite_type`: singleton smallness, presentability, and finite-domain criteria for `HasSmallObjectArgument`, together with concrete `[Nontrivial]` positive and negative witnesses on `Type u`.

**Literature-linked results**

- *theorem, exact match* — Quillen's small object argument and retract argument identifying llp(rlp(I)) with retracts of relative I-cell complexes. (4 declarations; Quillen 1967)
- *theorem, close match* — Cardinal-presentability hypotheses guaranteeing the small object argument for small families of morphisms. (3 declarations; Adámek & Rosický 1994)

**Sources**: [Hovey 1999](https://doi.org/10.1090/surv/063), *Model Categories*; [Quillen 1967](https://doi.org/10.1007/bfb0097438), *Homotopical Algebra*; [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*; [Hirschhorn 2003](https://doi.org/10.1090/surv/099), *Model Categories and Their Localizations*; [Riehl 2014](https://doi.org/10.1017/cbo9781107261457), *Categorical Homotopy Theory*


### Ordinary Diagonal Lifting Galois Closure and Saturated Morphism Properties

`PaperLib.CategoryTheory.RegularCategory.LiftingProperties.GaloisClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/LiftingProperties/GaloisClosure.lean) · 91 public theorems · 5 definitions · 966 lines

This module develops the antitone Galois calculus of ordinary left and right lifting classes (`CategoryTheory.MorphismProperty.llp` and `CategoryTheory.MorphismProperty.rlp`), self-lifting rigidity, transfer of lifting classes along adjunctions and equivalences of categories, and the theory of left and right saturated morphism properties (`PaperLib.CategoryTheory.MorphismProperty.IsLeftSaturated` and `PaperLib.CategoryTheory.MorphismProperty.IsRightSaturated`).

**Main declarations**

- `PaperLib.CategoryTheory.hasLiftingProperty_self_iff`: a morphism has the diagonal lifting property against itself if and only if it is an isomorphism.
- `PaperLib.CategoryTheory.MorphismProperty.le_rlp_llp`, `PaperLib.CategoryTheory.MorphismProperty.llp_inf_rlp_llp`, `PaperLib.CategoryTheory.MorphismProperty.rlp_llp_inf_rlp`, `PaperLib.CategoryTheory.MorphismProperty.llp_bot`, `PaperLib.CategoryTheory.MorphismProperty.rlp_bot`, `PaperLib.CategoryTheory.MorphismProperty.llp_top`, `PaperLib.CategoryTheory.MorphismProperty.rlp_top`, `PaperLib.CategoryTheory.MorphismProperty.llp_isomorphisms`, `PaperLib.CategoryTheory.MorphismProperty.rlp_isomorphisms`, `PaperLib.CategoryTheory.MorphismProperty.llp_iSup`, `PaperLib.CategoryTheory.MorphismProperty.llp_sup`, `PaperLib.CategoryTheory.MorphismProperty.rlp_sup`, `PaperLib.CategoryTheory.MorphismProperty.llp_op`, `PaperLib.CategoryTheory.MorphismProperty.rlp_op`, `PaperLib.CategoryTheory.MorphismProperty.llp_unop`, `PaperLib.CategoryTheory.MorphismProperty.rlp_unop`, `PaperLib.CategoryTheory.MorphismProperty.llp_isoClosure`, `PaperLib.CategoryTheory.MorphismProperty.rlp_isoClosure`, `PaperLib.CategoryTheory.MorphismProperty.llp_retracts`, `PaperLib.CategoryTheory.MorphismProperty.llp_pullbacks`: Galois boundary, join, opposite, and generator closure identities for ordinary lifting classes.
- `PaperLib.CategoryTheory.Adjunction.llp_strictMap`, `PaperLib.CategoryTheory.Adjunction.rlp_map`, `PaperLib.CategoryTheory.Adjunction.llp_map`, `PaperLib.CategoryTheory.MorphismProperty.llp_map_of_isEquivalence`, `PaperLib.CategoryTheory.MorphismProperty.rlp_map_of_isEquivalence`, `PaperLib.CategoryTheory.MorphismProperty.llp_inverseImage_of_isEquivalence`, `PaperLib.CategoryTheory.MorphismProperty.rlp_inverseImage_of_isEquivalence`: transfer of `llp` and `rlp` along adjunctions and equivalences of categories.
- `PaperLib.CategoryTheory.MorphismProperty.IsLeftSaturated`, `PaperLib.CategoryTheory.MorphismProperty.IsRightSaturated`, `PaperLib.CategoryTheory.MorphismProperty.saturatedOrderIso`: left and right saturated morphism properties, their characterizations, categorical stability properties, intersection and duality closure, and their order-reversing bijection.
- `PaperLib.CategoryTheory.hasLiftingProperty_of_mono_of_epi_type`, `PaperLib.CategoryTheory.MorphismProperty.llp_epimorphisms_type`, `PaperLib.CategoryTheory.MorphismProperty.rlp_monomorphisms_type`, `PaperLib.CategoryTheory.MorphismProperty.llp_monomorphisms_type`, `PaperLib.CategoryTheory.MorphismProperty.rlp_epimorphisms_type`, `PaperLib.CategoryTheory.MorphismProperty.exists_nontrivial_isLeftSaturated`, `PaperLib.CategoryTheory.MorphismProperty.exists_not_isLeftSaturated`, `PaperLib.CategoryTheory.MorphismProperty.exists_nontrivial_isRightSaturated`, `PaperLib.CategoryTheory.MorphismProperty.exists_not_isRightSaturated`: lifting of monomorphisms against epimorphisms in `Type u`, saturation of `monomorphisms (Type u)` and `epimorphisms (Type u)`, and non-vacuity and non-tautology witnesses.

**Literature-linked results**

- *theorem, exact match* — Closure properties of left- and right-saturated lifting classes under retracts, composition, pushouts/pullbacks, coproducts/products, transfinite composition, and adjunctions. (9 declarations; Quillen 1967)

**Sources**: [Riehl 2014](https://doi.org/10.1017/cbo9781107261457), *Categorical Homotopy Theory*; [Quillen 1967](https://doi.org/10.1007/bfb0097438), *Homotopical Algebra*; [Hovey 1999](https://doi.org/10.1090/surv/063), *Model Categories*; [Hirschhorn 2003](https://doi.org/10.1090/surv/099), *Model Categories and Their Localizations*


### Finitary Injectivity Logic and Completeness

`PaperLib.CategoryTheory.RegularCategory.LiftingProperties.InjectivityLogic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/LiftingProperties/InjectivityLogic.lean) · 40 public theorems · 31 definitions · 1,343 lines

This module formalizes the syntax, semantics, Galois calculus, soundness, and finitary completeness theorem for the logic of injective objects (`Adámek–Hébert–Sousa 2007`):

1. **Injectivity relation and Galois connection**: `PaperLib.CategoryTheory.IsInjectiveWrt`, `PaperLib.CategoryTheory.MorphismProperty.InjectiveModels`, `PaperLib.CategoryTheory.ObjectProperty.InjectiveTheory`, `PaperLib.CategoryTheory.MorphismProperty.InjectiveEntails`, together with the antitone Galois connection `PaperLib.CategoryTheory.gc_injectiveModels_injectiveTheory` and closure identities.
2. **Syntactic injectivity calculus and soundness**: the inductive derivability relation `PaperLib.CategoryTheory.MorphismProperty.InjectiveDerivable` generated by axioms, identities, composition, left cancellation, and pushouts, derived rules for split monomorphisms, isomorphisms, binary coproducts, and finite-coproduct pushouts, and soundness `PaperLib.CategoryTheory.MorphismProperty.InjectiveDerivable.sound`.
3. **Finitary completeness**: `PaperLib.CategoryTheory.MorphismProperty.injectiveDerivable_of_entails`, proved via an `ℕ`-indexed filtered-diagram colimit construction avoiding transfinite ordinals, together with finite presentability and filtered colimits in slice categories (`PaperLib.CategoryTheory.Over.isFinitelyPresentable_of_left`, `PaperLib.CategoryTheory.Over.mk_isFinitelyPresentable`, `PaperLib.CategoryTheory.Over.hasFilteredColimitsOfSize`) and `PaperLib.CategoryTheory.MorphismProperty.injectiveDerivable_of_entails_over`.
4. **Domain-authentic witnesses**: `[Nontrivial]` positive, negative, and completeness witnesses in `Type u`.

**Main declarations**

- `PaperLib.CategoryTheory.IsInjectiveWrt`, `PaperLib.CategoryTheory.isInjectiveWrt_iff`, `PaperLib.CategoryTheory.isInjectiveWrt_def`, `PaperLib.CategoryTheory.isInjectiveWrt_iff_hasLiftingProperty_terminal`.
- `PaperLib.CategoryTheory.MorphismProperty.InjectiveModels`, `PaperLib.CategoryTheory.ObjectProperty.InjectiveTheory`, `PaperLib.CategoryTheory.MorphismProperty.InjectiveEntails`, `PaperLib.CategoryTheory.le_injectiveTheory_iff_le_injectiveModels`, `PaperLib.CategoryTheory.gc_injectiveModels_injectiveTheory`, `PaperLib.CategoryTheory.MorphismProperty.injectiveModels_antitone`, `PaperLib.CategoryTheory.ObjectProperty.injectiveTheory_antitone`, `PaperLib.CategoryTheory.MorphismProperty.injectiveEntails_of_mem`, `PaperLib.CategoryTheory.MorphismProperty.injectiveEntails_monotone`, `PaperLib.CategoryTheory.MorphismProperty.injectiveEntails_idem`, `PaperLib.CategoryTheory.MorphismProperty.injectiveModels_injectiveEntails`.
- `PaperLib.CategoryTheory.MorphismProperty.InjectiveDerivable`, `PaperLib.CategoryTheory.MorphismProperty.InjectiveDerivable.split_mono`, `PaperLib.CategoryTheory.MorphismProperty.InjectiveDerivable.iso`, `PaperLib.CategoryTheory.MorphismProperty.InjectiveDerivable.comp_iso_right`, `PaperLib.CategoryTheory.MorphismProperty.InjectiveDerivable.iso_comp_left`, `PaperLib.CategoryTheory.MorphismProperty.InjectiveDerivable.coprod_map`, `PaperLib.CategoryTheory.MorphismProperty.InjectiveDerivable.finsetCoprod_pushout`, `PaperLib.CategoryTheory.MorphismProperty.InjectiveDerivable.sound`.
- `PaperLib.CategoryTheory.MorphismProperty.injectiveDerivable_of_entails`, `PaperLib.CategoryTheory.Over.isFinitelyPresentable_of_left`, `PaperLib.CategoryTheory.Over.mk_isFinitelyPresentable`, `PaperLib.CategoryTheory.Over.hasFilteredColimitsOfSize`, `PaperLib.CategoryTheory.MorphismProperty.injectiveDerivable_of_entails_over`.
- `PaperLib.CategoryTheory.MorphismProperty.exists_nontrivial_injectiveDerivable`, `PaperLib.CategoryTheory.MorphismProperty.exists_nontrivial_not_injectiveDerivable`, `PaperLib.CategoryTheory.MorphismProperty.exists_nontrivial_injectiveDerivable_of_entails`.

**Literature-linked results**

- *theorem, exact match* — Soundness and completeness of the finitary deductive logic of injectivity in locally finitely presentable categories and their slice categories. (6 declarations; Adámek, Hébert & Sousa 2007)

**Sources**: [Adámek, Hébert & Sousa 2007](https://doi.org/10.48550/arxiv.0709.2461), *A Logic of Injectivity*; [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*


### Leibniz Lifting Calculus for Parametrized Adjunctions and Monoidal Closed Categories

`PaperLib.CategoryTheory.RegularCategory.LiftingProperties.Leibniz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/LiftingProperties/Leibniz.lean) · 68 public theorems · 6 definitions · 928 lines

This module develops Joyal and Tierney's Leibniz lifting calculus for both ordinary diagonal lifting (`CategoryTheory.HasLiftingProperty`, `CategoryTheory.MorphismProperty.llp`, `CategoryTheory.MorphismProperty.rlp`) and unique diagonal lifting (`CategoryTheory.HasUniqueLiftingProperty`, `CategoryTheory.MorphismProperty.ullp`, `CategoryTheory.MorphismProperty.urlp`), starting from general two-variable parametrized adjunctions and specializing to monoidal closed categories:

1. **Parametrized Adjunction Unique Lifting**: Equivalence of `HasUniqueLiftingProperty` between a Leibniz pushout `sq₁₂.ι` and a Leibniz pullback `sq₁₃.π` across `adj₂ : F ⊣₂ G`.
2. **Pointwise Monoidal Closed Unique Lifting**: Joyal--Tierney equivalences for `HasUniqueLiftingProperty` of pushout-products against general morphisms and initial/terminal morphisms.
3. **Pushout-Product and Pullback-Hom Morphism Classes**: Arrow-isomorphism-closed classes `PaperLib.CategoryTheory.MorphismProperty.pushoutProduct` and `PaperLib.CategoryTheory.MorphismProperty.pullbackHom`, two-variable Galois equivalences for `(llp, rlp)` and `(ullp, urlp)`, and saturation/cellular-closure stability.
4. **Concrete Nontrivial Witnesses on `Type u`**: Positive and negative witnesses on `ULift.{u} Bool` and `ULift.{u} (Fin 3)`.

**Main declarations (inside `namespace PaperLib.CategoryTheory`)**

- `ParametrizedAdjunction.hasUniqueLiftingProperty_iff`: unique diagonal lifting equivalence across a two-variable parametrized adjunction `F ⊣₂ G`.
- `MonoidalCategory.Arrow.PushoutProduct.hasUniqueLiftingProperty_iff`, `MonoidalCategory.Arrow.PushoutProduct.hasUniqueLiftingProperty_iff'`, `MonoidalCategory.Arrow.PushoutProduct.hasUniqueLiftingProperty_mk_iff`, `MonoidalCategory.Arrow.PushoutProduct.hasUniqueLiftingProperty_mk_iff'`, `MonoidalCategory.Arrow.PushoutProduct.hasUniqueLiftingProperty_mk_isInitial_iff`, `MonoidalCategory.Arrow.PushoutProduct.hasUniqueLiftingProperty_mk_isInitial_iff'`, `MonoidalCategory.Arrow.PushoutProduct.hasUniqueLiftingProperty_mk_isTerminal_iff`: pointwise monoidal closed unique lifting equivalences.
- `MorphismProperty.pushoutProduct`, `MorphismProperty.pullbackHom`: arrow-isomorphism-closed pushout-product and pullback-hom operations on `MorphismProperty C`.
- `MorphismProperty.pushoutProduct_le_llp_iff`, `MorphismProperty.pushoutProduct_le_llp_iff'`, `MorphismProperty.le_rlp_pushoutProduct_iff`, `MorphismProperty.pullbackHom_le_rlp_iff`, `MorphismProperty.pushoutProduct_le_ullp_iff`, `MorphismProperty.pushoutProduct_le_ullp_iff'`, `MorphismProperty.le_urlp_pushoutProduct_iff`, `MorphismProperty.pullbackHom_le_urlp_iff`: class-level two-variable Galois adjunction equivalences.
- `MorphismProperty.pushoutProduct_llp_rlp_right_le_llp`, `MorphismProperty.pushoutProduct_llp_rlp_left_le_llp`, `MorphismProperty.pushoutProduct_llp_rlp_le_llp`, `MorphismProperty.pushoutProduct_retracts_transfiniteCompositions_right_le_llp`, `MorphismProperty.pushoutProduct_retracts_transfiniteCompositions_le_llp`, `MorphismProperty.pushoutProduct_cellularClosure_right_le_llp`, `MorphismProperty.pushoutProduct_cellularClosure_left_le_llp`, `MorphismProperty.pushoutProduct_cellularClosure_le_llp`, `MorphismProperty.pushoutProduct_ullp_urlp_right_le_ullp`, `MorphismProperty.pushoutProduct_ullp_urlp_left_le_ullp`, `MorphismProperty.pushoutProduct_ullp_urlp_le_ullp`: saturation and cellular closure stability of pushout-product lifting.

**Literature-linked results**

- *theorem, exact match* — Joyal-Tierney two-variable adjunction lifting calculus relating pushout-products and pullback-homs across weak and orthogonal lifting properties and cellular closures. (9 declarations; Joyal & Tierney 2007)

**Sources**: [Riehl & Verity 2014](https://doi.org/10.70930/tac/2q3vx1tg), *The theory and practice of Reedy categories*; [Joyal & Tierney 2007](https://doi.org/10.1090/conm/431/08278), *Quasi-categories vs Segal spaces*; [Riehl 2014](https://doi.org/10.1017/cbo9781107261457), *Categorical Homotopy Theory*; [Hovey 1999](https://doi.org/10.1090/surv/063), *Model Categories*


### Weak Factorization Systems, Categorical Transfers, and Crans–Kan Right-Induced Transfer

`PaperLib.CategoryTheory.RegularCategory.LiftingProperties.WeakFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/LiftingProperties/WeakFactorization.lean) · 70 public theorems · 4 definitions · 1,031 lines

This module develops the general theory of weak factorization systems (`CategoryTheory.MorphismProperty.IsWeakFactorizationSystem`) on arbitrary categories: their Galois fixed-point and retract-argument characterizations, left and right saturation and categorical stability properties, mutual determination and poset anti-isomorphism, opposite-category duality, transfers to slice, coslice, equivalent, and discrete diagram categories, Crans–Kan right-induced transfer along adjunctions (including Quillen's small-object specialization), and the functorial non-orthogonal `(monomorphisms (Type u), epimorphisms (Type u))` weak factorization system on sets.

**Main declarations (inside `namespace PaperLib.CategoryTheory`)**

- `MorphismProperty.IsWeakFactorizationSystem.mk_of_llp_rlp`, `MorphismProperty.isWeakFactorizationSystem_iff_llp_rlp`, `MorphismProperty.isWeakFactorizationSystem_def`, `MorphismProperty.isWeakFactorizationSystem_iff`, `MorphismProperty.isWeakFactorizationSystem_iff_le_llp`: Galois fixed-point and retract-argument characterizations of weak factorization systems.
- `MorphismProperty.IsWeakFactorizationSystem.isLeftSaturated_left`, `MorphismProperty.IsWeakFactorizationSystem.isRightSaturated_right`, `MorphismProperty.inf_eq_isomorphisms_of_isWeakFactorizationSystem`, `MorphismProperty.IsWeakFactorizationSystem.isIso_of_mem_left_of_mem_right`, `MorphismProperty.IsWeakFactorizationSystem.mem_left_iff_forall`, `MorphismProperty.IsWeakFactorizationSystem.mem_right_iff_forall`: saturation, diagonal intersection `W₁ ⊓ W₂ = isomorphisms C`, and categorical stability of left and right classes under retracts, composition, pushouts/pullbacks, (co)products, and transfinite compositions.
- `MorphismProperty.IsWeakFactorizationSystem.left_le_iff_right_le`, `MorphismProperty.IsWeakFactorizationSystem.left_eq_iff_right_eq`, `MorphismProperty.wfsOrderIso`, `MorphismProperty.IsWeakFactorizationSystem.op`, `MorphismProperty.IsWeakFactorizationSystem.unop`, `MorphismProperty.isWeakFactorizationSystem_op_iff`, `MorphismProperty.isWeakFactorizationSystem_unop_iff`: mutual determination, order-reversing bijection between left and right classes of weak factorization systems, and opposite-category duality.
- `MorphismProperty.IsWeakFactorizationSystem.over`, `MorphismProperty.IsWeakFactorizationSystem.under`, `MorphismProperty.IsWeakFactorizationSystem.inverseImage`, `MorphismProperty.IsWeakFactorizationSystem.map`, `HasLiftingProperty.functorCategory_of_isDiscrete`, `MorphismProperty.HasFactorization.functorCategory_of_isDiscrete`, `MorphismProperty.IsWeakFactorizationSystem.functorCategory_of_isDiscrete`, `MorphismProperty.IsWeakFactorizationSystem.discreteFunctorCategory`: categorical transfers to `Over S`, `Under S`, equivalent categories, and discrete diagram categories `K ⥤ C` (`[IsDiscrete K]`) and `Discrete J ⥤ C`.
- `Adjunction.map_llp_le_llp`, `Adjunction.map_llp_le_llp_inverseImage`, `Adjunction.map_llp_rlp_le_llp_inverseImage_rlp`, `Adjunction.isRightSaturated_inverseImage`, `Adjunction.inverseImage_rlp_eq`, `Adjunction.isWeakFactorizationSystem_rightInduced`, `Adjunction.isWeakFactorizationSystem_rightInduced_of_wfs`, `Adjunction.isWeakFactorizationSystem_rightInduced_of_hasSmallObjectArgument`: Crans–Kan right-induced transfer of weak factorization systems along adjunctions `F ⊣ G`.
- `MorphismProperty.monoEpiFunctorialFactorizationType`, `MorphismProperty.instHasFunctorialFactorizationMonomorphismsEpimorphismsType`, `MorphismProperty.instIsWeakFactorizationSystemMonomorphismsEpimorphismsType`, `MorphismProperty.exists_nontrivial_nonorthogonal_isWeakFactorizationSystem`, `MorphismProperty.exists_not_isWeakFactorizationSystem`: the explicit disjoint-union functorial `(monomorphisms (Type u), epimorphisms (Type u))` weak factorization system on `Type u`, proof of non-orthogonality, and `[Nontrivial]` witnesses.

**Literature-linked results**

- *theorem, exact match* — Fundamental structure and slice/coslice inheritance properties of weak factorization systems. (9 declarations; Quillen 1967)
- *theorem, exact match* — Crans-Kan right-induced transfer of weak factorization systems along adjunctions. (5 declarations; Crans 1995)

**Sources**: [Riehl 2014](https://doi.org/10.1017/cbo9781107261457), *Categorical Homotopy Theory*; [Quillen 1967](https://doi.org/10.1007/bfb0097438), *Homotopical Algebra*; [Crans 1995](https://doi.org/10.1016/0022-4049(94)00033-f), *Quillen closed model structures for sheaves*; [Hirschhorn 2003](https://doi.org/10.1090/surv/099), *Model Categories and Their Localizations*


### Matrix Properties of Internal Relations

`PaperLib.CategoryTheory.RegularCategory.MatrixProperty.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/MatrixProperty/Basic.lean) · 86 public theorems · 22 definitions · 1,079 lines

This module develops the categorical theory of extended matrices of variables and strict matrix closedness properties of internal relations in finitely complete and regular categories, following Janelidze and Hoefnagel–Jacqmin–Janelidze.

**Main declarations**

- `PaperLib.CategoryTheory.FactorsThrough`: the cover relation $f \sqsubset g$ asserting that $f$ factors through $g$, together with mono cancellation and diagonal lifting along strong epimorphisms.
- `PaperLib.CategoryTheory.Regular.ofEquivalence`, `PaperLib.CategoryTheory.Regular.exists_strongEpi_factorsThrough_finset`: equivalence invariance of `CategoryTheory.Regular` and common regular-epimorphic refinement of finite families of regular epimorphisms.
- `PaperLib.CategoryTheory.piTwo`: the two-fold product projection $\prod_l X_l \to X_i \times X_j$.
- `PaperLib.CategoryTheory.ExtendedMatrix`, `PaperLib.CategoryTheory.RelMatrix`, `PaperLib.CategoryTheory.ExtendedMatrix.HoldsIn`, `PaperLib.CategoryTheory.RelMatrix.HoldsIn`: extended matrices of variables, bundled positive-dimension relation matrices, row-wise interpretations, and strict $M$-closedness of internal relations, with invariance under categorical equivalences, injective row selection, syntactic variable interpretations, and thinness.
- `PaperLib.CategoryTheory.ExtendedMatrix.maltsev`, `PaperLib.CategoryTheory.ExtendedMatrix.majority`, `PaperLib.CategoryTheory.ExtendedMatrix.arithmetical`, `PaperLib.CategoryTheory.IsMaltsevCategory`, `PaperLib.CategoryTheory.IsMajorityCategory`, `PaperLib.CategoryTheory.IsArithmeticalCategory`: the Mal'tsev, majority, and arithmetical matrices and categorical properties.
- `PaperLib.CategoryTheory.isArithmeticalCategory_iff`: a finitely complete category is arithmetical if and only if it is both a Mal'tsev category and a majority category, accompanied by separation witnesses on `Type u` and `GrpCat.{u}`.

**Literature-linked results**

- *theorem, exact match* — Characterization of Mal'tsev categories via difunctionality of internal binary relations, verified for Grp and refuted for Set. (4 declarations; Carboni, Lambek & Pedicchio 1991)
- *theorem, close match* — Conjunction characterization of the arithmetical matrix property as Mal'tsev plus majority, and failure of the majority/arithmetical properties in Grp. (3 declarations; Pedicchio 1996)

**Sources**: [Janelidze 2006](https://openalex.org/W2099623379), *Closedness properties of internal relations I: A unified approach to Mal'tsev, unital and subtractive categories*; [Carboni, Lambek & Pedicchio 1991](https://doi.org/10.1016/0022-4049(91)90022-t), *Diagram chasing in Mal'cev categories*; [Pedicchio 1996](https://doi.org/10.1007/bf00122258), *Arithmetical categories and commutator theory*; [Borceux & Bourn 2004](https://doi.org/10.1007/978-1-4020-1962-3), *Mal’cev, Protomodular, Homological and Semi-Abelian Categories*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*


### Matrix Taxonomy, Degeneracy, and Two-Row Classification

`PaperLib.CategoryTheory.RegularCategory.MatrixProperty.Taxonomy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/MatrixProperty/Taxonomy.lean) · 118 public theorems · 35 definitions · 1,219 lines

This module develops the taxonomic hierarchy of extended matrix properties of internal relations in finitely complete and regular categories, following Janelidze and Hoefnagel–Jacqmin–Janelidze.

**Main declarations**

- `PaperLib.CategoryTheory.equivLargeAsSmall`, `PaperLib.CategoryTheory.ExtendedMatrix.ImpliesLex`, `PaperLib.CategoryTheory.ExtendedMatrix.EquivLex`, `PaperLib.CategoryTheory.ExtendedMatrix.ImpliesReg`, `PaperLib.CategoryTheory.ExtendedMatrix.EquivReg`, `PaperLib.CategoryTheory.LexCat`, `PaperLib.CategoryTheory.RegCat`, `PaperLib.CategoryTheory.mclex`, `PaperLib.CategoryTheory.Mclex`, `PaperLib.CategoryTheory.MclexOfShape`, `PaperLib.CategoryTheory.mcreg`, `PaperLib.CategoryTheory.Mcreg`: matrix implications, equivalences, and posets.
- `PaperLib.CategoryTheory.ExtendedMatrix.HasRightColInLeft`, `PaperLib.CategoryTheory.ExtendedMatrix.IsAntiTrivial`, `PaperLib.CategoryTheory.ExtendedMatrix.holdsIn_type_iff_hasRightColInLeft`, `PaperLib.CategoryTheory.ExtendedMatrix.isAntiTrivial_iff_hasRightColInLeft`: anti-trivial matrices.
- `PaperLib.CategoryTheory.ExtendedMatrix.IsBoolNonTrivial`, `PaperLib.CategoryTheory.ExtendedMatrix.IsTrivial`, `PaperLib.CategoryTheory.ExtendedMatrix.IsDegenerate`, `PaperLib.CategoryTheory.not_isThin_typeOp`, `PaperLib.CategoryTheory.not_isThin_pointedOp`, `PaperLib.CategoryTheory.ExtendedMatrix.isThin_of_holdsIn_of_not_isBoolNonTrivial`, `PaperLib.CategoryTheory.ExtendedMatrix.holdsIn_typeOp_iff_isBoolNonTrivial`, `PaperLib.CategoryTheory.ExtendedMatrix.holdsIn_pointedOp_iff_isBoolNonTrivial`, `PaperLib.CategoryTheory.ExtendedMatrix.isTrivial_iff_not_isBoolNonTrivial`, `PaperLib.CategoryTheory.ExtendedMatrix.not_isTrivial_twoRow`: triviality and two-row selections.
- `PaperLib.CategoryTheory.ExtendedMatrix.IsRowClosed`, `PaperLib.CategoryTheory.ExtendedMatrix.rowClosure`, `PaperLib.CategoryTheory.RelRowCat`, `PaperLib.CategoryTheory.ExtendedMatrix.IsBoolNonTrivial.holdsIn_relRowCatOp`, `PaperLib.CategoryTheory.ExtendedMatrix.not_impliesLex_of_exists_isRowClosed`, `PaperLib.CategoryTheory.ExtendedMatrix.impliesLex_iff_mem_rowClosure`: relational row-closure models.
- `PaperLib.CategoryTheory.ExtendedMatrix.impliesLex_maltsev_of_not_isAntiTrivial`, `PaperLib.CategoryTheory.ExtendedMatrix.maltsev_impliesLex_of_not_isTrivial`, `PaperLib.CategoryTheory.ExtendedMatrix.twoRow_trichotomy`: the two-row trichotomy.

**Literature-linked results**

- *theorem, exact match* — Characterization of anti-trivial matrices via Set, trivial matrices via Setᵒᵖ and Pointedᵒᵖ, syntactic row-closure completeness for lex matrix implication, and the Hoefnagel-Jacqmin-Janelidze two-row classification collapsing every non-degenerate two-row matrix to the Mal'tsev class. (9 declarations; Hoefnagel, Jacqmin & Janelidze 2022)

**Sources**: [Hoefnagel, Jacqmin & Janelidze 2022](https://doi.org/10.70930/tac/dm239slb), *The matrix taxonomy of finitely complete categories*; [Borceux & Bourn 2004](https://doi.org/10.1007/978-1-4020-1962-3), *Mal’cev, Protomodular, Homological and Semi-Abelian Categories*


### Equational Varieties, Majority Algebras, and Boolean Algebras in the Matrix Taxonomy

`PaperLib.CategoryTheory.RegularCategory.MatrixProperty.Varieties` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/MatrixProperty/Varieties.lean) · 49 public theorems · 11 definitions · 1,150 lines

This module connects categorical matrix properties of internal relations to model categories of finitary quasivarieties and equational varieties (`Quasivariety.ModelCat`, `Variety.ModelCat`), constructing concrete regular and Barr-exact models and separation countermodels for the Mal'tsev, majority, and arithmetical matrix classes.

**Main declarations**

- `PaperLib.CategoryTheory.isThin_iff_of_equivalence`, `PaperLib.CategoryTheory.IsBarrExact.of_equivalence`: equivalence invariance of `Quiver.IsThin` and `CategoryTheory.IsBarrExact`.
- `PaperLib.FirstOrder.Language.Quasivariety.ModelCat.mono_iff_injective`: monomorphisms in `Quasivariety.ModelCat Q` coincide with injective `L`-homomorphisms in every universe `w`.
- `PaperLib.FirstOrder.Language.trivialFinEquation`, `PaperLib.FirstOrder.Language.Quasivariety.isThin_modelCat_iff_forall_subsingleton`, `PaperLib.FirstOrder.Language.Variety.isThin_modelCat_iff_forall_subsingleton`, `PaperLib.FirstOrder.Language.Variety.forall_subsingleton_modelCat_iff_trivialFinEquation_mem`, `PaperLib.FirstOrder.Language.Variety.isThin_modelCat_iff_trivialFinEquation_mem`, `PaperLib.FirstOrder.Language.Variety.isThin_modelCat_tfae`: thinness criteria for quasivarieties and equational varieties via subsingleton models and the trivial identity $x_0 \approx x_1$.
- `PaperLib.FirstOrder.Language.Quasivariety.ModelCat.holdsIn_of_term`, `PaperLib.FirstOrder.Language.Variety.ModelCat.holdsIn_of_term`: sufficient algebraic term criterion for `PaperLib.CategoryTheory.ExtendedMatrix.HoldsIn` in quasivariety and variety model categories.
- `PaperLib.FirstOrder.Language.majorityVarietyObj`, `PaperLib.FirstOrder.Language.isBarrExact_majorityVarietyModelCat`, `PaperLib.FirstOrder.Language.isMajorityCategory_majorityVarietyModelCat`, `PaperLib.FirstOrder.Language.not_isMaltsevCategory_majorityVarietyModelCat`, `PaperLib.FirstOrder.Language.not_isThin_majorityVarietyModelCat`, `PaperLib.CategoryTheory.exists_regular_isMajorityCategory_not_isMaltsevCategory`, `PaperLib.CategoryTheory.ExtendedMatrix.not_impliesLex_maltsev_iff_forall_twoRow_isAntiTrivial`, `PaperLib.CategoryTheory.RelMatrix.not_impliesLex_maltsev_iff_forall_twoRow_isAntiTrivial`: the variety of ternary majority algebras as a non-thin Barr-exact majority category failing the Mal'tsev property, and the characterization of matrices not lex-implying `Mal`.
- `PaperLib.FirstOrder.Language.booleanRingVariety`, `PaperLib.FirstOrder.Language.booleanRingVariety_models_iff`, `PaperLib.FirstOrder.Language.pixleyRingTerm`, `PaperLib.FirstOrder.Language.isArithmeticalCategory_booleanRingVarietyModelCat`, `PaperLib.FirstOrder.Language.not_isThin_booleanRingVarietyModelCat`: the equational variety of Boolean rings and its Pixley arithmeticality.
- `PaperLib.BoolRing.toBooleanRingVariety`, `PaperLib.BoolRing.fromBooleanRingVariety`, `PaperLib.BoolRing.equivBooleanRingVariety`, `PaperLib.BoolRing.instRegular`, `PaperLib.BoolRing.isBarrExact`, `PaperLib.BoolRing.not_isThin`, `PaperLib.BoolRing.isArithmeticalCategory`, `PaperLib.BoolRing.isMaltsevCategory`, `PaperLib.BoolRing.isMajorityCategory`: equivalence of `BoolRing.{u}` with `PaperLib.FirstOrder.Language.booleanRingVariety` and resulting exactness and matrix properties.
- `PaperLib.BoolAlg.equivBooleanRingVariety`, `PaperLib.BoolAlg.instRegular`, `PaperLib.BoolAlg.isBarrExact`, `PaperLib.BoolAlg.not_isThin`, `PaperLib.BoolAlg.isArithmeticalCategory`, `PaperLib.BoolAlg.isMaltsevCategory`, `PaperLib.BoolAlg.isMajorityCategory`: Stone's Boolean ring equivalence for `BoolAlg.{u}` and its regularity, Barr-exactness, non-thinness, and arithmeticality.

**Literature-linked results**

- *theorem, close match* — Mal'tsev-term criterion for matrix properties in varieties and separation of majority categories from Mal'tsev categories among Barr-exact varieties via ternary majority algebras. (8 declarations; Hoefnagel 2019)
- *theorem, exact match* — Stone's categorical equivalence between Boolean algebras and Boolean rings, yielding Barr-exactness and the arithmetical, Mal'tsev, and majority properties via Pixley's polynomial. (8 declarations; Stone 1936)

**Sources**: [Hoefnagel 2019](https://doi.org/10.1007/s10485-019-09571-z), *Characterizations of Majority Categories*; [Pixley 1963](https://doi.org/10.1090/s0002-9939-1963-0146104-x), *Distributivity and Permutability of Congruence Relations in Equational Classes of Algebras*; [Stone 1936](https://doi.org/10.1090/s0002-9947-1936-1501865-8), *The theory of representations for Boolean algebras*; [Borceux & Bourn 2004](https://doi.org/10.1007/978-1-4020-1962-3), *Mal’cev, Protomodular, Homological and Semi-Abelian Categories*; [Adámek, Rosický & Vitale 2010](https://openalex.org/W1941293007), *Algebraic Theories: A Categorical Introduction to General Algebra*


### Posets and Lattices of Normal Subobjects

`PaperLib.CategoryTheory.RegularCategory.NormalSubobject` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/NormalSubobject.lean) · 53 public theorems · 16 definitions · 1,003 lines

This module develops the Borceux--Bourn poset of normal subobjects `NormalSubobject X` (ordered by subobject inclusion, with canonical order embedding into `Subobject X`), the canonical order isomorphisms `RegQuot X ≃o NormalSubobject X` and `EffEqRel X ≃o NormalSubobject X` in homological categories, functorial transport of normal monomorphisms and normal subobjects along target isomorphisms and categorical equivalences, and the meet-semilattice and lattice structures on `NormalSubobject X`, `RegQuot X`, and `EffEqRel X`.

**Main declarations**

- `CategoryTheory.IsNormalMono`, `CategoryTheory.NormalSubobject`, `CategoryTheory.NormalSubobject.mk`, `CategoryTheory.NormalSubobject.ofKernel`, `CategoryTheory.NormalSubobject.toSubobject`: normal monomorphisms, normal subobjects, and their order embedding into `Subobject X`.
- `CategoryTheory.IsNormalMono.hasCokernel_and_isShortExact`, `CategoryTheory.regQuotOrderIsoNormalSubobject`, `CategoryTheory.effEqRelOrderIsoNormalSubobject`: normal subobject classification in homological categories.
- `CategoryTheory.Over.instHasZeroMorphismsInitial`, `CategoryTheory.IsNormalMono.comp_iso`, `CategoryTheory.IsNormalMono.map_of_isEquivalence`, `CategoryTheory.NormalSubobject.orderIsoOfIso`, `CategoryTheory.NormalSubobject.orderIsoOfEquivalence`: slice zero morphisms over `⊥_ A` and transport of normal subobjects along target isomorphisms and categorical equivalences.
- `CategoryTheory.IsNormalMono.pullback_comp`, `CategoryTheory.NormalSubobject.instSemilatticeInf`, `CategoryTheory.RegQuot.semilatticeInf`, `CategoryTheory.EffEqRel.semilatticeInf`, `CategoryTheory.IsHomological.hasPushoutsOfRegularEpis_of_isBarrExact`, `CategoryTheory.RegQuot.lattice`, `CategoryTheory.NormalSubobject.lattice`, `CategoryTheory.NormalSubobject.latticeOfIsBarrExact`, `CategoryTheory.EffEqRel.lattice`: meet-semilattice and lattice structures on normal subobjects, regular quotients, and effective equivalence relations.

**Sources**: [Borceux & Bourn 2004](https://doi.org/10.1007/978-1-4020-1962-3), *Mal’cev, Protomodular, Homological and Semi-Abelian Categories*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Janelidze, Márki & Tholen 2002](https://doi.org/10.1016/s0022-4049(01)00103-7), *Semi-abelian categories*; [Bourn 2001](https://doi.org/10.1006/jabr.2000.8526), *3×3 Lemma and Protomodularity*


### Proper Factorization Systems and Quotient Well-Foundedness

`PaperLib.CategoryTheory.RegularCategory.ProperFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/ProperFactorization.lean) · 92 public theorems · 11 definitions · 1,107 lines

This module develops Freyd–Kelly proper factorization systems (`IsProperFactorization`) on arbitrary categories, extremal monomorphisms (`ExtremalMono`) and the morphism properties of extremal epimorphisms and extremal monomorphisms, the poset `QuotientPoset W₁ X` of `W₁`-quotients of an object `X`, and `W₁`-quotient well-foundedness (`IsQuotientWellFounded`).

**Main definitions**

- `PaperLib.CategoryTheory.ExtremalMono`: extremal monomorphisms dual to `CategoryTheory.ExtremalEpi`.
- `PaperLib.CategoryTheory.MorphismProperty.extremalEpimorphisms`, `PaperLib.CategoryTheory.MorphismProperty.extremalMonomorphisms`: the morphism properties of extremal epimorphisms and extremal monomorphisms.
- `PaperLib.CategoryTheory.MorphismProperty.IsProperFactorization`: Freyd–Kelly proper factorization systems `(W₁, W₂)`, i.e. orthogonal factorization systems with `W₁ ≤ epimorphisms C` and `W₂ ≤ monomorphisms C`.
- `PaperLib.CategoryTheory.MorphismProperty.WQuotientRep`, `PaperLib.CategoryTheory.MorphismProperty.QuotientPoset`, `PaperLib.CategoryTheory.MorphismProperty.QuotientPoset.mk`, `PaperLib.CategoryTheory.MorphismProperty.QuotientPoset.orderEmbeddingOfLE`: the poset of `W₁`-quotients of an object `X` with greatest element `𝟙 X` and functorial order embeddings along inclusions `W₁ ≤ W₁'`.
- `PaperLib.CategoryTheory.MorphismProperty.IsQuotientWellFounded`: well-foundedness of the strict coarsening order `<` on `QuotientPoset W₁ X` for every object `X`.

**Main results**

- `PaperLib.CategoryTheory.extremalMono_iff_extremalEpi_op`, `PaperLib.CategoryTheory.extremalEpi_iff_extremalMono_op`, `PaperLib.CategoryTheory.ExtremalMono.mk_of_hasCoequalizers`, `PaperLib.CategoryTheory.extremalMono_iff_strongMono_of_hasPushouts`, `PaperLib.CategoryTheory.isIso_of_extremalEpi_of_mono`, `PaperLib.CategoryTheory.isIso_of_epi_of_extremalMono`: duality, pushout/coequalizer characterizations, and isomorphism criteria for extremal morphisms.
- `PaperLib.CategoryTheory.MorphismProperty.IsProperFactorization.extremalEpimorphisms_le_left`, `PaperLib.CategoryTheory.MorphismProperty.IsProperFactorization.extremalMonomorphisms_le_right`, `PaperLib.CategoryTheory.MorphismProperty.IsProperFactorization.of_comp_left`, `PaperLib.CategoryTheory.MorphismProperty.IsProperFactorization.of_comp_right`, `PaperLib.CategoryTheory.MorphismProperty.IsProperFactorization.op`, `PaperLib.CategoryTheory.MorphismProperty.IsProperFactorization.unop`: automatic containment of extremal epimorphisms and monomorphisms, Freyd–Kelly unconditional cancellation laws, and opposite-category duality.
- `PaperLib.CategoryTheory.MorphismProperty.isProperFactorization_isomorphisms_top_iff`, `PaperLib.CategoryTheory.MorphismProperty.isProperFactorization_top_isomorphisms_iff`, `PaperLib.CategoryTheory.MorphismProperty.isProperFactorization_epimorphisms_monomorphisms_iff`, `PaperLib.CategoryTheory.MorphismProperty.strongEpimorphisms_eq_extremalEpimorphisms`, `PaperLib.CategoryTheory.MorphismProperty.strongMonomorphisms_eq_extremalMonomorphisms`: characterizations of canonical proper factorization systems (including strong epi–mono and epi–strong mono) and induced coincidences of strong and extremal morphism classes.
- `PaperLib.CategoryTheory.MorphismProperty.QuotientPoset.mk_eq_mk_iff_of_le_epimorphisms`, `PaperLib.CategoryTheory.MorphismProperty.QuotientPoset.mk_lt_top_iff_of_le_epimorphisms`, `PaperLib.CategoryTheory.MorphismProperty.IsQuotientWellFounded.of_finite`, `PaperLib.CategoryTheory.MorphismProperty.IsQuotientWellFounded.of_le`: quotient poset identities, characterization of strict quotients as non-isomorphisms, and well-foundedness criteria.
- `PaperLib.CategoryTheory.MorphismProperty.monomorphisms_eq_top_of_isThin`, `PaperLib.CategoryTheory.MorphismProperty.epimorphisms_eq_top_of_isThin`, `PaperLib.CategoryTheory.MorphismProperty.not_balanced_of_isThin_of_not_isIso`, `PaperLib.CategoryTheory.MorphismProperty.fin2_properFactorization_separation`, `PaperLib.CategoryTheory.MorphismProperty.not_isQuotientWellFounded_epimorphisms_type`: separation of proper factorizability from balancedness on thin categories (witnessed on `Fin 2`) and non-well-foundedness of epimorphism quotients on `Type`.

**Sources**: [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Adámek, Herrlich & Strecker 1990](https://openalex.org/W1534787852), *Abstract and Concrete Categories: The Joy of Cats*; [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Freyd & Kelly 1972](https://doi.org/10.1016/0022-4049(72)90001-1), *Categories of continuous functors, I*


### Categories of Points, Split Short Exact Sequences, and Bourn Protomodularity

`PaperLib.CategoryTheory.RegularCategory.Protomodular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/Protomodular.lean) · 53 public theorems · 35 definitions · 944 lines

This module develops categories of points $\mathsf{Pt}_C(B)$, split short exact sequences, Bourn protomodularity and pointed protomodularity (the Split Short Five Lemma), their equivalence in pointed categories with kernels and pullbacks, the kernel functor and Bourn--Janelidze internal action monad $B \flat (-)$ together with its faithful Eilenberg--Moore comparison functor, and genuine non-abelian instantiations on the category `GrpCat` of groups and semidirect products.

**Main declarations**

- `CategoryTheory.PtCat`, `CategoryTheory.PtCat.pullback`, `CategoryTheory.PtCat.zeroEquiv`: the category of points over `B`, pullback change of base, and $\mathsf{Pt}_C(0) \simeq C$.
- `CategoryTheory.IsSplitShortExact`, `CategoryTheory.SplitShortExact`: unbundled and bundled split short exact sequences and their category.
- `CategoryTheory.IsBournProtomodular`, `CategoryTheory.IsProtomodular`, `CategoryTheory.isBournProtomodular_iff_isProtomodular`: Bourn and pointed protomodularity.
- `CategoryTheory.PtCat.kerFunctor`, `CategoryTheory.bFlatMonad`, `CategoryTheory.BFlatAction`, `CategoryTheory.PtCat.bFlatComparison`: kernel functor, internal action monad, and comparison.
- `GrpCat.isProtomodular`, `GrpCat.isBournProtomodular`, `GrpCat.semidirectSplitShortExact`: non-abelian group protomodularity and semidirect product split extensions.

**Sources**: [Borceux & Bourn 2004](https://doi.org/10.1007/978-1-4020-1962-3), *Mal’cev, Protomodular, Homological and Semi-Abelian Categories*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Bourn 1991](https://doi.org/10.1007/bfb0084212), *Normalization equivalence, kernel equivalence and affine categories*; [Bourn & Janelidze 1998](https://doi.org/10.70930/tac/mzzcbybd), *Protomodularity, Descent, and semidirect products*


### Pullback Reflection in Regular and Bourn-Protomodular Categories

`PaperLib.CategoryTheory.RegularCategory.PullbackReflection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/PullbackReflection.lean) · 15 public theorems · 0 definitions · 699 lines

This module develops pullback-reflection theorems in regular and Bourn-protomodular categories:

1. **Composition and right cancellation for regular epimorphisms**: in any regular category, regular epimorphisms are closed under composition (`CategoryTheory.isRegularEpi_comp`) and satisfy right cancellation (`CategoryTheory.isRegularEpi_of_comp`).
2. **Pullback reflection along regular epimorphisms**: in any regular category, if a horizontally (resp. vertically) pasted rectangle and its left (resp. top) square are pullbacks and the bottom- left (resp. top-right) morphism is a regular epimorphism, then the right (resp. bottom) square is also a pullback (`CategoryTheory.IsPullback.of_left_isRegularEpi` and `CategoryTheory.IsPullback.of_top_isRegularEpi`).
3. **Pullback reflection of monomorphisms and pullbacks under Bourn protomodularity**: in a Bourn-protomodular category, pullbacks reflect monomorphisms (`CategoryTheory.IsBournProtomodular.mono_of_isPullback` and `CategoryTheory.IsBournProtomodular.mono_of_isPullback_fst`) and reflect pullback squares along split epimorphisms (`CategoryTheory.IsBournProtomodular.isPullback_of_left_isSplitEpi` and `CategoryTheory.IsBournProtomodular.isPullback_of_top_isSplitEpi`), and in a regular Bourn-protomodular category they reflect pullback squares along regular epimorphisms (`CategoryTheory.IsBournProtomodular.isPullback_of_left_isRegularEpi` and `CategoryTheory.IsBournProtomodular.isPullback_of_top_isRegularEpi`).
4. **Intended-domain positive and sharpness witnesses**: non-degenerate instantiations on `GrpCat.{0}` and sharp counterexamples in `Type 0` demonstrating the necessity of regular epimorphy and Bourn protomodularity.

**Main declarations**

- `CategoryTheory.isRegularEpi_comp`, `CategoryTheory.isRegularEpi_of_comp`: composition and right cancellation for regular epimorphisms in a regular category.
- `CategoryTheory.IsPullback.of_left_isRegularEpi`, `CategoryTheory.IsPullback.of_top_isRegularEpi`: pullback reflection along regular epimorphisms in a regular category.
- `CategoryTheory.IsBournProtomodular.mono_of_isPullback`, `CategoryTheory.IsBournProtomodular.mono_of_isPullback_fst`: pullback reflection of monomorphisms in a Bourn-protomodular category.
- `CategoryTheory.IsBournProtomodular.isPullback_of_left_isSplitEpi`, `CategoryTheory.IsBournProtomodular.isPullback_of_top_isSplitEpi`: pullback reflection along split epimorphisms in a Bourn-protomodular category.
- `CategoryTheory.IsBournProtomodular.isPullback_of_left_isRegularEpi`, `CategoryTheory.IsBournProtomodular.isPullback_of_top_isRegularEpi`: pullback reflection along regular epimorphisms in a regular Bourn-protomodular category.
- `CategoryTheory.exists_nontrivial_regular_pullback_reflection`, `CategoryTheory.exists_not_isPullback_of_left_without_isRegularEpi`, `CategoryTheory.exists_nontrivial_protomodular_pullback_reflection`, `CategoryTheory.exists_not_mono_of_isPullback_type`, `CategoryTheory.exists_not_isPullback_of_left_isSplitEpi_type`: non-degenerate positive witnesses in `GrpCat.{0}` and sharpness counterexamples in `Type 0`.

**Sources**: [Borceux & Bourn 2004](https://doi.org/10.1007/978-1-4020-1962-3), *Mal’cev, Protomodular, Homological and Semi-Abelian Categories*; [Barr, Grillet & van Osdol 1971](https://doi.org/10.1007/bfb0058579), *Exact Categories and Categories of Sheaves*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Bourn 1991](https://doi.org/10.1007/bfb0084212), *Normalization equivalence, kernel equivalence and affine categories*


### Posets of Regular Quotients and Effective Equivalence Relations

`PaperLib.CategoryTheory.RegularCategory.RegularQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/RegularQuotient.lean) · 39 public theorems · 18 definitions · 946 lines

This module develops the Borceux--Bourn posets of regular quotients `RegQuot A` (ordered by coslice refinement `[q₁] ≤ [q₂] ↔ ∃ h, q₁ ≫ h = q₂`) and effective equivalence relations `EffEqRel A` (ordered by relation inclusion), their canonical order isomorphism `RegQuot A ≃o EffEqRel A` in regular categories, functorial transport of effective equivalence relations along right adjoints and categorical equivalences, the Borceux--Bourn theorem that Bourn-protomodular Barr-exact categories admit pushouts of regular epimorphisms along regular epimorphisms (proved via internal Mal'tsev symmetry and transitivity of reflexive relations), and the join-semilattice structure on `RegQuot X`.

**Main declarations**

- `CategoryTheory.RegQuot`, `CategoryTheory.RegQuot.mk`, `CategoryTheory.RegQuot.instPartialOrder`, `CategoryTheory.RegQuot.instOrderBot`: poset of regular quotients of `A` with bottom `[𝟙 A]`.
- `CategoryTheory.IsEffectiveEqRel`, `CategoryTheory.EffEqRel`, `CategoryTheory.EffEqRel.mk`, `CategoryTheory.EffEqRel.ofKernelPair`: effective equivalence relations and their poset.
- `CategoryTheory.regQuotOrderIsoEffEqRel`: canonical order isomorphism `RegQuot A ≃o EffEqRel A`.
- `CategoryTheory.IsEffectiveEqRel.map_of_rightAdjoint`, `CategoryTheory.IsEffectiveEqRel.forget_hom`, `CategoryTheory.IsEffectiveEqRel.map_of_isEquivalence`, `CategoryTheory.IsEffectiveEqRel.of_iso_target`, `CategoryTheory.effEqRelOrderIsoOfEquivalence`: transport of effective equivalence relations along right adjoints and equivalences.
- `CategoryTheory.HasPushoutsOfRegularEpis`, `CategoryTheory.IsBarrExact.hasPushoutsOfRegularEpis_of_isBournProtomodular`, `CategoryTheory.RegQuot.semilatticeSup`: Borceux--Bourn pushouts and join-semilattice structure.

**Sources**: [Borceux & Bourn 2004](https://doi.org/10.1007/978-1-4020-1962-3), *Mal’cev, Protomodular, Homological and Semi-Abelian Categories*; [Barr, Grillet & van Osdol 1971](https://doi.org/10.1007/bfb0058579), *Exact Categories and Categories of Sheaves*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Bourn 1991](https://doi.org/10.1007/bfb0084212), *Normalization equivalence, kernel equivalence and affine categories*


### Ghost Algebra Isomorphism and Matrix-Envelope Semisimplicity

`PaperLib.CategoryTheory.RegularCategory.RelationEnvelope.GhostSemisimplicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/RelationEnvelope/GhostSemisimplicity.lean) · 4 public theorems · 1 definitions · 255 lines

Building on `PaperLib.CategoryTheory.RegularCategory.RelationEnvelope.GhostTrace`, this module proves that `ghostAlgHom W` is an isomorphism of $k$-algebras (`ghostAlgEquiv`) onto the finite direct product of matrix algebras over opposite group algebras `k[GL_m(Fq)]ᵐᵒᵖ` whenever `k` is a field and `∀ n : ℕ, t ≠ (Nat.card Fq : k) ^ n`, deduces `IsSemisimpleRing (End W)` in characteristic zero via Maschke's theorem, and lifts semisimplicity to `Mat_ (SkeletalLinearRelationCat Fq k t)` via Peirce corner rings of split retracts.

**Main definitions**

- `PaperLib.CategoryTheory.RelationEnvelope.ghostAlgEquiv`: Knop's $k$-algebra isomorphism `End W ≃ₐ[k] GhostAlgebra Fq k W` at non-critical parameters.

**Main results**

- `PaperLib.CategoryTheory.RelationEnvelope.isSemisimpleRing_end`, `PaperLib.CategoryTheory.RelationEnvelope.isSemisimpleRing_end_skeletal`: semisimplicity of single-object endomorphism rings in `LinearRelationCat` and `SkeletalLinearRelationCat` over characteristic-zero fields at non-critical parameters.
- `PaperLib.CategoryTheory.RelationEnvelope.hasSemisimpleEnd_mat_skeletal`: semisimplicity of all endomorphism rings in `Mat_ (SkeletalLinearRelationCat Fq k t)` at non-critical parameters in characteristic zero.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Knop 2007](https://doi.org/10.1016/j.aim.2007.03.001), *Tensor envelopes of regular categories*


### Knop's Ghost Algebra Homomorphism and Exact Trace Factorization

`PaperLib.CategoryTheory.RegularCategory.RelationEnvelope.GhostTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/RelationEnvelope/GhostTrace.lean) · 3 public theorems · 17 definitions · 1,497 lines

This module constructs Knop's ghost algebra homomorphism `ghostAlgHom` on `End W` for every object `W : LinearRelationCat Fq k t` over an arbitrary commutative ring `k`, defines the recursive class-function weights `ghostClassWeight` on `GL_m(Fq)`, proves their conjugation invariance `ghostClassWeight_conj`, and establishes the exact factorization `relTrace_eq_ghostTrace` of the categorical trace through `ghostAlgHom`.

**Main definitions**

- `PaperLib.CategoryTheory.RelationEnvelope.GLm`, `PaperLib.CategoryTheory.RelationEnvelope.GhostBlock`, `PaperLib.CategoryTheory.RelationEnvelope.GhostAlgebra`: general linear groups `GL_m(Fq)` and Knop's ghost algebra `∏_{m = 0}^{finrank W} M_{S_m(W)}(k[GL_m(Fq)]ᵐᵒᵖ)`.
- `PaperLib.CategoryTheory.RelationEnvelope.ghostComponentHom`, `PaperLib.CategoryTheory.RelationEnvelope.ghostAlgHom`: unital $k$-algebra homomorphisms from `End W` into `GhostBlock` and `GhostAlgebra`.
- `PaperLib.CategoryTheory.RelationEnvelope.ghostClassWeight`, `PaperLib.CategoryTheory.RelationEnvelope.ghostTrace`: recursive class weights on `GL_m(Fq)` and the total ghost trace `GhostAlgebra Fq k W →ₗ[k] k`.

**Main results**

- `PaperLib.CategoryTheory.RelationEnvelope.ghostClassWeight_conj`: conjugation invariance of `ghostClassWeight` on `GL_m(Fq)`.
- `PaperLib.CategoryTheory.RelationEnvelope.relTrace_eq_ghostTrace`: exact factorization `relTrace W f = ghostTrace W (ghostAlgHom W f)` over any commutative ring `k`.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Knop 2007](https://doi.org/10.1016/j.aim.2007.03.001), *Tensor envelopes of regular categories*


### Goursat Decomposition and Subquotient Parametrization of Linear Relations

`PaperLib.CategoryTheory.RegularCategory.RelationEnvelope.Subquotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/RelationEnvelope/Subquotient.lean) · 38 public theorems · 16 definitions · 939 lines

This module establishes Goursat's decomposition for linear relations `P : Submodule F (U × V)` over a division ring or field, proving the rank-nullity identities relating `P`, `leftDom P`, `leftKer P`, `rightDom P`, and `rightKer P`, composition monotonicity of `goursatRank`, the bijection `goursatEquiv` onto subquotient pairs equipped with quotient linear equivalences, the `GL_m(Fq)`-equivariant parametrization `rankMaxRelEquiv` of maximal-rank relations out of `Fin m → Fq`, and (over a finite field `Fq`) the exact cardinality formula `Nat.card (Submodule Fq (W × W)) = ∑ m : Fin (finrank Fq W + 1), |S_m(W)|^2 * |GL_m(Fq)|`.

**Main definitions**

- `PaperLib.CategoryTheory.RelationEnvelope.leftDom`, `PaperLib.CategoryTheory.RelationEnvelope.leftKer`, `PaperLib.CategoryTheory.RelationEnvelope.rightDom`, `PaperLib.CategoryTheory.RelationEnvelope.rightKer`, `PaperLib.CategoryTheory.RelationEnvelope.relImage`, `PaperLib.CategoryTheory.RelationEnvelope.goursatRank`: domains, kernels, relational image, and Goursat rank of a linear relation.
- `PaperLib.CategoryTheory.RelationEnvelope.Subquotient`: structure of submodule pairs `(kerSub, domSub)` with `kerSub ≤ domSub` and `finrank F domSub - finrank F kerSub = m` (representing `m`-dimensional subquotients when `U` is finite-dimensional).

**Main results**

- `PaperLib.CategoryTheory.RelationEnvelope.finrank_eq_leftDom_add_rightKer`, `PaperLib.CategoryTheory.RelationEnvelope.finrank_eq_rightDom_add_leftKer`, `PaperLib.CategoryTheory.RelationEnvelope.goursatRank_eq_right`, `PaperLib.CategoryTheory.RelationEnvelope.goursatRank_relComp_le_left`, `PaperLib.CategoryTheory.RelationEnvelope.goursatRank_relComp_le_right`, `PaperLib.CategoryTheory.RelationEnvelope.eq_graph_linearEquiv_of_ker_bot_dom_top`: dimension identities, Goursat rank monotonicity, and invertible graph characterization.
- `PaperLib.CategoryTheory.RelationEnvelope.goursatEquiv`, `PaperLib.CategoryTheory.RelationEnvelope.rankMaxRelEquiv`, `PaperLib.CategoryTheory.RelationEnvelope.card_submodule_prod_self_eq`: Goursat bijection, `GL_m(Fq)`-equivariant top-rank parametrization, and subspace cardinality sum.

**Sources**: [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Knop 2007](https://doi.org/10.1016/j.aim.2007.03.001), *Tensor envelopes of regular categories*


### Relational Transpose, Categorical Trace, and Subspace Intersection Nondegeneracy

`PaperLib.CategoryTheory.RegularCategory.RelationEnvelope.TraceForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/RelationEnvelope/TraceForm.lean) · 16 public theorems · 4 definitions · 798 lines

This module equips `PaperLib.CategoryTheory.LinearRelationCat Fq k t` with its contravariant relational transpose involution and categorical trace functional, proves the rank-nullity intersection formula `relTrace U (End.of (relHom P 1 ≫ relHom (relTranspose Q) 1)) = t ^ Module.finrank Fq (P ⊓ Q)`, establishes the falling-factorial subspace identity `t ^ Module.finrank Fq C = ∑ D ≤ C, ∏ i ∈ Finset.range (Module.finrank Fq D), (t - q ^ i)`, and deduces nondegeneracy of the categorical trace pairing whenever `∀ n : ℕ, t ≠ (Nat.card Fq : k) ^ n`.

**Main definitions**

- `PaperLib.CategoryTheory.RelationEnvelope.relTranspose`: relational transpose `{(v, u) ∈ V × U | (u, v) ∈ P}` of a linear relation.
- `PaperLib.CategoryTheory.RelationEnvelope.transposeHom`, `PaperLib.CategoryTheory.RelationEnvelope.transposeEnd`: contravariant $k$-linear transpose maps on morphisms and endomorphisms in `LinearRelationCat`.
- `PaperLib.CategoryTheory.RelationEnvelope.relTrace`: categorical trace `End U →ₗ[k] k` sending `[P]` to `t ^ finrank Fq (P ⊓ Δ_U)`.

**Main results**

- `PaperLib.CategoryTheory.RelationEnvelope.finite_submodule`: finiteness of the submodule lattice over any finite module.
- `PaperLib.CategoryTheory.RelationEnvelope.relTrace_comp_transpose_single`, `PaperLib.CategoryTheory.RelationEnvelope.relTrace_comp_comm`, `PaperLib.CategoryTheory.RelationEnvelope.relTrace_mul_comm`: rank-nullity trace–intersection formula and cyclic symmetry of `relTrace`.
- `PaperLib.CategoryTheory.RelationEnvelope.pow_finrank_eq_sum_prod_sub_card_pow`: falling-factorial subspace lattice decomposition of `t ^ finrank Fq C`.
- `PaperLib.CategoryTheory.RelationEnvelope.eq_zero_of_forall_sum_pow_finrank_inf_eq_zero`, `PaperLib.CategoryTheory.RelationEnvelope.relTrace_nondegenerate`: nondegeneracy of the intersection pairing and categorical trace at non-critical parameters.

**Sources**: [Freyd & Scedrov 1990](https://doi.org/10.1016/s0924-6509(08)x7003-5), *Categories, Allegories*; [Knop 2007](https://doi.org/10.1016/j.aim.2007.03.001), *Tensor envelopes of regular categories*


### Regular Short Exact Sequences, Barr-Exact Categories, and Semi-Abelian Categories

`PaperLib.CategoryTheory.RegularCategory.SemiAbelian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/SemiAbelian.lean) · 76 public theorems · 11 definitions · 954 lines

This module develops regular short exact sequences and their cokernel characterization, internal equivalence relations, Barr-exact and semi-abelian categories, the Regular Short Five Lemma, Bourn regular pushouts and the $3 \times 3$ Short Exact Lemma, and realizations in `GrpCat` and `ModuleCat R`.

**Main declarations**

- `CategoryTheory.IsShortExact`, `CategoryTheory.IsShortExact.isColimitCokernelCofork`: regular short exact sequences and their cokernel characterization in protomodular categories.
- `CategoryTheory.IsInternalEqRel`, `CategoryTheory.IsBarrExact`, `CategoryTheory.IsSemiAbelian`: internal equivalence relations, Barr-exact categories, and semi-abelian categories.
- `CategoryTheory.IsShortExact.isIso_mid_of_isProtomodular`, `CategoryTheory.IsRegularPushout`, `CategoryTheory.isShortExact_top_iff_isShortExact_bot_of_three_by_three`: the Regular Short Five Lemma, regular pushout squares, and the Bourn $3 \times 3$ Short Exact Lemma.
- `GrpCat.regular`, `GrpCat.isBarrExact`, `GrpCat.isSemiAbelian`, `ModuleCat.isShortExact_ofHom_iff_exact`: group semi-abelianity and module short exactness.

**Sources**: [Borceux & Bourn 2004](https://doi.org/10.1007/978-1-4020-1962-3), *Mal’cev, Protomodular, Homological and Semi-Abelian Categories*; [Barr, Grillet & van Osdol 1971](https://doi.org/10.1007/bfb0058579), *Exact Categories and Categories of Sheaves*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Janelidze, Márki & Tholen 2002](https://doi.org/10.1016/s0022-4049(01)00103-7), *Semi-abelian categories*; [Bourn 2001](https://doi.org/10.1006/jabr.2000.8526), *3×3 Lemma and Protomodularity*


### Semi-Localizations of Categories and Regularity Inheritance

`PaperLib.CategoryTheory.RegularCategory.SemiLocalization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/SemiLocalization.lean) · 16 public theorems · 6 definitions · 563 lines

This module develops semi-localizations of categories in the sense of Cassidy--Hébert--Kelly, Mantovani, and Gran--Lack: reflective full subcategories `i : D ⥤ C` whose left adjoint reflector `reflector i : C ⥤ D` inverts pullbacks of `reflector i`-inverted morphisms along morphisms whose codomain belongs to the essential image `i.essImage`.

**Main declarations**

- `CategoryTheory.IsSemiLocalization`, `CategoryTheory.isSemiLocalization_iff`: semi-localizations of categories and their definitional characterization.
- `CategoryTheory.reflectiveOfIsEquivalence`, `CategoryTheory.reflectiveOfIsEquivalence_L`, `CategoryTheory.reflectiveOfIsEquivalence_adj`, `CategoryTheory.reflectiveOfIsEquivalence_def`, `CategoryTheory.isSemiLocalization_of_isEquivalence`: reflectivity and semi-localization for equivalences of categories.
- `CategoryTheory.exists_nontrivial_isSemiLocalization`, `CategoryTheory.exists_not_isSemiLocalization`: nontrivial positive and negative witnesses for `CategoryTheory.IsSemiLocalization`.
- `CategoryTheory.hasFiniteLimits_of_reflective`, `CategoryTheory.hasFiniteCoproducts_of_reflective`, `CategoryTheory.Reflective.hasZeroObject`, `CategoryTheory.Reflective.isBournProtomodular`, `CategoryTheory.Reflective.isIso_reflector_unit_app`, `CategoryTheory.Reflective.isRegularEpi_reflector_map`: structural inheritance and reflector properties for reflective subcategories.
- `CategoryTheory.IsSemiLocalization.preservesPullback_of_essImage_target`, `CategoryTheory.isSemiLocalization_iff_preservesPullback_of_essImage_target`: pullback preservation characterization of semi-localizations over vertices in `i.essImage`.
- `CategoryTheory.IsSemiLocalization.regular`: regularity of any semi-localization of a regular category.

**Sources**: [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Borceux & Bourn 2004](https://doi.org/10.1007/978-1-4020-1962-3), *Mal’cev, Protomodular, Homological and Semi-Abelian Categories*; [Cassidy, Hébert & Kelly 1985](https://doi.org/10.1017/s1446788700023624), *Reflective subcategories, localizations and factorization systems*; [Gran & Lack 2016](https://doi.org/10.1016/j.jalgebra.2016.01.024), *Semi-localizations of semi-abelian categories*


