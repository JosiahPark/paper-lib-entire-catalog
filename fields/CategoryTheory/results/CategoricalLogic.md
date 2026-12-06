# Categorical Logic

Area `PaperLib.CategoryTheory.CategoricalLogic` of DeepMind's PaperLib: 26 modules, 1,115 public theorems, 576 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CSystem/Defs` | 60 | Voevodsky's C0-Systems, C-Systems, Homomorphisms, and Distinguished Pullbacks |
| `CSystem/ObPresheaf` | 31 | Voevodsky's Presheaves `Ob₁` and `Ob̃₁` on a C-System |
| `CSystem/PresheafRealization` | 24 | Voevodsky's Presheaf Realization of a C-System and Interpretation Lifting Conjecture |
| `CSystem/UniverseCategory` | 67 | Voevodsky's Universe Categories and Generated C-Systems |
| `CategoryWithFamilies/Basic` | 21 | Categories with Families |
| `CategoryWithFamilies/HigherInductive` | 50 | Homotopy Pushouts, Locality, and Set-Level Countermodel to Univalence on Natural Models |
| `CategoryWithFamilies/NaturalModel` | 80 | Presheaf Natural Models of Dependent Type Theory |
| `CategoryWithFamilies/UnivalentUniverse` | 51 | Internal Homotopy Type Theory and Cumulative Univalent Lifts on Natural Models |
| `CoherentMakkaiKripkeJoyal/CoherentDeligneCompleteness` | 66 | Coherent First-Order Logic and Countable Deligne / Joyal–Tierney Completeness |
| `CoherentMakkaiKripkeJoyal/CoherentModelsEquiv` | 9 | Equivalence Between Coherent Functors and Internal Theory Interpretations |
| `CoherentMakkaiKripkeJoyal/CoherentModelsFunctors` | 46 | Coherent Functors and Internal Theory Interpretations |
| `CoherentMakkaiKripkeJoyal/KripkeJoyalForcing` | 26 | Kripke–Joyal Sheaf Forcing and Completeness via the Generic Model |
| `CoherentMakkaiKripkeJoyal/SyntacticCoherentCategory` | 59 | The Syntactic Coherent Category of a Coherent Theory |
| `CoherentMakkaiKripkeJoyal/SyntacticCoherentSite` | 8 | The Syntactic Coherent Grothendieck Site and Subcanonicality |
| `CoherentMakkaiKripkeJoyal/SyntacticFiniteLimits` | 8 | Finite Limits in the Syntactic Coherent Category |
| `Dialectica/Basic` | 31 | The Dialectica Category `GSet` |
| `Dialectica/GaloisTukey` | 33 | Concrete Dialectica Categories and Galois–Tukey Problem Categories |
| `Dialectica/Monoidal` | 67 | The Disjunctive Monoidal Structure on `GSet` |
| `Dialectica/Simple` | 7 | Uncoupled Dialectica Category |
| `Lawvere/Algebraic` | 58 | Algebraic Lawvere Theories for Groups and Rings |
| `Lawvere/Basic` | 60 | Infinitary and Finitary Lawvere Theories, Models, and Linton's Semantics |
| `Lawvere/GroupModels` | 28 | Group Lawvere Models in Cartesian Monoidal and Topological Categories |
| `Lawvere/RingModels` | 6 | Ring Lawvere Models in Cartesian Monoidal and Topological Categories |
| `Lawvere/TypeModels` | 6 | Type-Valued and Eilenberg–Moore Models for Group and Ring Lawvere Theories |
| `LawvereHyperdoctrine/BeckChevalleyFrobeniusSoundness` | 91 | Lawvere Heyting Hyperdoctrines, Beck–Chevalley, Frobenius Reciprocity, and Soundness |
| `StabilizerInternalActInterop/CartesianStabilizerLogic` | 122 | Cartesian Stabilizer and Internal Action Logic Bridge |

### Voevodsky's C0-Systems, C-Systems, Homomorphisms, and Distinguished Pullbacks

`PaperLib.CategoryTheory.CategoricalLogic.CSystem.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/CategoricalLogic/CSystem/Defs.lean) · 60 public theorems · 17 definitions · 978 lines

Flags: 1 formalization caveat

This module defines Voevodsky's C0-systems (`PaperLib.CategoryTheory.C0SystemCat`), C-systems (`PaperLib.CategoryTheory.CSystemCat`), homomorphisms of C0-systems (`PaperLib.CategoryTheory.C0SystemHom`), homomorphisms and isomorphisms of C-systems (`PaperLib.CategoryTheory.CSystemHom`, `PaperLib.CategoryTheory.CSystemIso`), the distinguished-square pullback theorem (`PaperLib.CategoryTheory.CSystemCat.isPullback_distinguishedSquare`), and the characterization of injective-on-morphisms functors (`PaperLib.CategoryTheory.Functor.IsInjectiveOnMorphisms`).

**Main declarations**

- `PaperLib.CategoryTheory.C0SystemCat`, `PaperLib.CategoryTheory.C0SystemCat.ftHom`, `PaperLib.CategoryTheory.C0SystemCat.ftHom_def`, `PaperLib.CategoryTheory.C0SystemCat.len_pt`, `PaperLib.CategoryTheory.C0SystemCat.len_pullbackObj`: Voevodsky's C0-systems, induced base morphisms, and length formulas for the terminal object and canonical pullbacks.
- `PaperLib.CategoryTheory.CSystemCat`, `PaperLib.CategoryTheory.CSystemCat.sHom_section_eq`, `PaperLib.CategoryTheory.CSystemCat.sHom_unique`, `PaperLib.CategoryTheory.CSystemCat.isPullback_distinguishedSquare`, `PaperLib.CategoryTheory.CSystemCat.isPullback_distinguishedSquare_flip`: Voevodsky's C-systems, section identities, and the distinguished pullback square theorem.
- `PaperLib.CategoryTheory.Functor.IsInjectiveOnMorphisms`, `PaperLib.CategoryTheory.Functor.isInjectiveOnMorphisms_def`, `PaperLib.CategoryTheory.Functor.isInjectiveOnMorphisms_iff`, `PaperLib.CategoryTheory.Functor.isInjectiveOnMorphisms_iff_injective_obj_and_faithful`: injective-on-morphisms functors and their equivalence with object-injective faithful functors.
- `PaperLib.CategoryTheory.C0SystemHom`, `PaperLib.CategoryTheory.CSystemHom`, `PaperLib.CategoryTheory.CSystemIso`: homomorphisms of C0-systems and C-systems, strict isomorphisms of C-systems, identity, composition, extensionality, and induced categorical equivalences.

**Sources**: [Jacobs 1999](https://zbmath.org/?q=an%3A0911.03001), *Categorical Logic and Type Theory*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Voevodsky 2015](https://doi.org/10.70930/tac/a8860iyd), *A C-system defined by a universe category*; [Voevodsky 2016](https://doi.org/10.1090/conm/658/13124), *Subsystems and regular quotients of C-systems*; [Cartmell 1986](https://doi.org/10.1016/0168-0072(86)90053-9), *Generalised algebraic theories and contextual categories*


### Voevodsky's Presheaves `Ob₁` and `Ob̃₁` on a C-System

`PaperLib.CategoryTheory.CategoricalLogic.CSystem.ObPresheaf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/CategoricalLogic/CSystem/ObPresheaf.lean) · 31 public theorems · 10 definitions · 613 lines

This module constructs Voevodsky's presheaves `Ob₁` (`PaperLib.CategoryTheory.CSystemCat.obOnePresheaf`) and `Ob̃₁` (`PaperLib.CategoryTheory.CSystemCat.obTildeOnePresheaf`) and the canonical boundary natural transformation `∂ : Ob̃₁ ⟶ Ob₁` (`PaperLib.CategoryTheory.CSystemCat.boundaryNatTrans`) on a C-system.

**Main declarations**

- `PaperLib.CategoryTheory.CSystemCat.ObOneFiber`, `PaperLib.CategoryTheory.CSystemCat.ObOneFiber.pos`, `PaperLib.CategoryTheory.CSystemCat.ObOneFiber.pullback`, `PaperLib.CategoryTheory.CSystemCat.ObOneFiber.pullback_id`, `PaperLib.CategoryTheory.CSystemCat.ObOneFiber.pullback_comp`: fibers of length-one extensions over objects of a C0-system and their functorial pullback.
- `PaperLib.CategoryTheory.CSystemCat.ObTildeOneFiber`, `PaperLib.CategoryTheory.CSystemCat.ObTildeOneFiber.pullback`, `PaperLib.CategoryTheory.CSystemCat.ObTildeOneFiber.pullback_cod`, `PaperLib.CategoryTheory.CSystemCat.ObTildeOneFiber.pullback_id`, `PaperLib.CategoryTheory.CSystemCat.ObTildeOneFiber.pullback_comp`: fibers of sections of length-one extensions and Voevodsky's pullback `f^*(s, 1)`.
- `PaperLib.CategoryTheory.CSystemCat.obOnePresheaf`, `PaperLib.CategoryTheory.CSystemCat.obTildeOnePresheaf`, `PaperLib.CategoryTheory.CSystemCat.boundaryNatTrans`, `PaperLib.CategoryTheory.CSystemCat.obOnePresheafObjEquiv`, `PaperLib.CategoryTheory.CSystemCat.obTildeOnePresheafObjEquiv`: universe-polymorphic `Type w`-valued presheaves `Ob₁` and `Ob̃₁`, the codomain natural transformation `∂ : Ob̃₁ ⟶ Ob₁`, and equivalences with fiber types.
- `PaperLib.CategoryTheory.CSystemCat.small_obOneFiber_of_univLE`, `PaperLib.CategoryTheory.CSystemCat.small_obTildeOneFiber_of_univLE`, `PaperLib.CategoryTheory.CSystemCat.small_obOneFiber_of_smallCategory`, `PaperLib.CategoryTheory.CSystemCat.small_obTildeOneFiber_of_smallCategory`: automatic `Small.{w}` instances from `UnivLE.{u, w}` and `UnivLE.{v, w}` and for small categories in `Type w`.

**Sources**: [Jacobs 1999](https://zbmath.org/?q=an%3A0911.03001), *Categorical Logic and Type Theory*; [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*; [Voevodsky 2015](https://doi.org/10.70930/tac/a8860iyd), *A C-system defined by a universe category*


### Voevodsky's Presheaf Realization of a C-System and Interpretation Lifting Conjecture

`PaperLib.CategoryTheory.CategoricalLogic.CSystem.PresheafRealization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/CategoricalLogic/CSystem/PresheafRealization.lean) · 24 public theorems · 24 definitions · 1,443 lines

This module formalizes Voevodsky's presheaf universe category associated to a C-system, the canonical strict isomorphism of C-systems between any C-system `CC` and the C-system generated by the boundary morphism `∂ : Ob̃₁ ⟶ Ob₁` in its presheaf category (`CCᵒᵖ ⥤ Type w`), and Voevodsky's interpretation lifting conjecture for functors preserving the terminal object and distinguished pullback squares (Vladimir Voevodsky, *A C-system defined by a universe category*, Theory and Applications of Categories 30 (2015), No. 37, pp. 1181–1215, Section 5 and Section 6).

**Main declarations**

- `PaperLib.CategoryTheory.CSystemIso.ofBijectiveObjFullFaithful`, `PaperLib.CategoryTheory.CSystemIso.ofBijectiveObjFullFaithful_hom`, `PaperLib.CategoryTheory.CSystemIso.ofBijectiveObjFullFaithful_inv_obj_apply`, `PaperLib.CategoryTheory.CSystemIso.ofBijectiveObjFullFaithful_hom_inv_obj`: strict isomorphism of C-systems from a full, faithful, object-bijective homomorphism.
- `PaperLib.CategoryTheory.CSystemCat.presheafUniverse`, `PaperLib.CategoryTheory.CSystemCat.presheafUniverse_def`, `PaperLib.CategoryTheory.CSystemCat.presheafUniverse_baseObj`, `PaperLib.CategoryTheory.CSystemCat.presheafUniverse_totalObj`, `PaperLib.CategoryTheory.CSystemCat.presheafUniverse_proj`, `PaperLib.CategoryTheory.CSystemCat.presheafUniverse_pt`, `PaperLib.CategoryTheory.CSystemCat.presheafUniverse_pullbackObj`, `PaperLib.CategoryTheory.CSystemCat.presheafUniverse_pullbackFst`, `PaperLib.CategoryTheory.CSystemCat.presheafUniverse_pullbackSnd`: canonical universe category structure on `CCᵒᵖ ⥤ Type w` from `boundaryNatTrans`.
- `PaperLib.CategoryTheory.CSystemCat.toPresheafObjAndIso`, `PaperLib.CategoryTheory.CSystemCat.bijective_toPresheafObjAndIso_fst`, `PaperLib.CategoryTheory.CSystemCat.toPresheafCSystemIso`, `PaperLib.CategoryTheory.CSystemCat.toPresheafShrinkYonedaNatIso`, `PaperLib.CategoryTheory.CSystemCat.toPresheafYonedaNatIso`: Voevodsky's presheaf realization `CC ≃_C GeneratedCCat (presheafUniverse.{w} CC)` under standard Lean axioms and its natural isomorphisms with `shrinkYoneda` and `yoneda`.
- `PaperLib.CategoryTheory.CSystemCat.VoevodskyInterpretationLiftingConjecture`, `PaperLib.CategoryTheory.CSystemCat.voevodskyInterpretationLiftingConjecture_def`, `PaperLib.CategoryTheory.CSystemCat.voevodskyInterpretationLiftingConjecture_iff`, `PaperLib.CategoryTheory.CSystemCat.voevodskyInterpretationLiftingConjecture_id`: Voevodsky's open conjecture on lifting terminal- and distinguished-pullback-preserving functors, together with its unconditional verification for `M = 𝟭 CC`.

**Sources**: [Jacobs 1999](https://zbmath.org/?q=an%3A0911.03001), *Categorical Logic and Type Theory*; [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*; [Voevodsky 2015](https://doi.org/10.70930/tac/a8860iyd), *A C-system defined by a universe category*


### Voevodsky's Universe Categories and Generated C-Systems

`PaperLib.CategoryTheory.CategoricalLogic.CSystem.UniverseCategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/CategoricalLogic/CSystem/UniverseCategory.lean) · 67 public theorems · 25 definitions · 1,140 lines

Flags: 2 formalization caveats

This module formalizes Voevodsky's universe categories (`PaperLib.CategoryTheory.CategoryUniverse`), morphisms of universe categories (`PaperLib.CategoryTheory.CategoryUniverseHom`), the C-system `CC(C, p)` generated by a universe category (`PaperLib.CategoryTheory.GeneratedCCat`), and the functorial C-system homomorphism and natural isomorphism induced by a morphism of universe categories (`PaperLib.CategoryTheory.generatedMapHom`, `PaperLib.CategoryTheory.generatedMapNatIso`).

**Main declarations**

- `PaperLib.CategoryTheory.CategoryUniverse`, `PaperLib.CategoryTheory.CategoryUniverse.ofPullbacks`, `PaperLib.CategoryTheory.CategoryUniverse.pullbackLift`, `PaperLib.CategoryTheory.CategoryUniverse.pullbackMap`: universe categories, construction from `HasPullbacks` and `HasTerminal`, and induced pullback-comparison morphisms.
- `PaperLib.CategoryTheory.CategoryUniverseHom`, `PaperLib.CategoryTheory.CategoryUniverseHom.id`, `PaperLib.CategoryTheory.CategoryUniverseHom.comp`, `PaperLib.CategoryTheory.CategoryUniverseHom.ofPreservesFiniteLimits`: morphisms of universe categories, identity, composition, and the canonical morphism induced by a finite-limit-preserving functor.
- `PaperLib.CategoryTheory.GeneratedObjPack`, `PaperLib.CategoryTheory.GeneratedCCat`, `PaperLib.CategoryTheory.GeneratedCCat.intObj`, `PaperLib.CategoryTheory.GeneratedCCat.int`, `PaperLib.CategoryTheory.GeneratedCCat.nil`, `PaperLib.CategoryTheory.GeneratedCCat.snoc`, `PaperLib.CategoryTheory.instCategoryGeneratedCCat`, `PaperLib.CategoryTheory.instFullGeneratedCCatInt`, `PaperLib.CategoryTheory.instFaithfulGeneratedCCatInt`, `PaperLib.CategoryTheory.instC0SystemCatGeneratedCCat`, `PaperLib.CategoryTheory.instCSystemCatGeneratedCCat`: the C-system `CC(C, p)` generated by a universe category and its full and faithful interpretation functor into `C`.
- `PaperLib.CategoryTheory.generatedMapObjAndIso`, `PaperLib.CategoryTheory.generatedMapHom`, `PaperLib.CategoryTheory.generatedMapNatIso`, `PaperLib.CategoryTheory.generatedMapNatIso_hom_app`, `PaperLib.CategoryTheory.generatedMapNatIso_inv_app`: the C-system homomorphism `CC(C, p) → CC(D, q)` induced by a morphism of universe categories together with the natural isomorphism comparing its interpretations.

**Sources**: [Jacobs 1999](https://zbmath.org/?q=an%3A0911.03001), *Categorical Logic and Type Theory*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Voevodsky 2015](https://doi.org/10.70930/tac/a8860iyd), *A C-system defined by a universe category*


### Categories with Families

`PaperLib.CategoryTheory.CategoricalLogic.CategoryWithFamilies.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/CategoricalLogic/CategoryWithFamilies/Basic.lean) · 21 public theorems · 16 definitions · 460 lines

This module defines Dybjer's categories with families (CwFs) over an arbitrary category `C`, develops the derived substitution, projection, generic variable, context-extension pairing, and context-lifting calculus, and constructs the canonical set-theoretic realization on `Type u`.

**Main declarations**

- `PaperLib.CategoryTheory.CategoryWithFamilies`: Dybjer category with families over `C`, comprising a terminal empty context, type and term presheaves `ty : Cᵒᵖ ⥤ Type w₁` and `tm : ty.Elements ⥤ Type w₂`, a context extension functor `ext : ty.Elementsᵒᵖ ⥤ C`, and a natural comprehension equivalence `compEquiv`.
- `PaperLib.CategoryTheory.CategoryWithFamilies.Ty`, `PaperLib.CategoryTheory.CategoryWithFamilies.Tm`, `PaperLib.CategoryTheory.CategoryWithFamilies.substTy`, `PaperLib.CategoryTheory.CategoryWithFamilies.substTm`, `PaperLib.CategoryTheory.CategoryWithFamilies.extObj`, `PaperLib.CategoryTheory.CategoryWithFamilies.proj`, `PaperLib.CategoryTheory.CategoryWithFamilies.var`, `PaperLib.CategoryTheory.CategoryWithFamilies.cons`, `PaperLib.CategoryTheory.CategoryWithFamilies.liftSub`, `PaperLib.CategoryTheory.CategoryWithFamilies.secSub`: context-indexed types, terms, substitutions, weakening projections, generic variables, substitution extension, functorial context lifting, and section morphisms.
- `PaperLib.CategoryTheory.CategoryWithFamilies.proj_cons`, `PaperLib.CategoryTheory.CategoryWithFamilies.cons_proj_var`, `PaperLib.CategoryTheory.CategoryWithFamilies.liftSub_proj`, `PaperLib.CategoryTheory.CategoryWithFamilies.secSub_proj`: derived Dybjer comprehension equations.
- `PaperLib.CategoryTheory.typesCwF`: the canonical CwF structure on `Type u`.

**Sources**: [Jacobs 1999](https://zbmath.org/?q=an%3A0911.03001), *Categorical Logic and Type Theory*; [Dybjer 1996](https://doi.org/10.1007/3-540-61780-9_66), *Internal type theory*


### Homotopy Pushouts, Locality, and Set-Level Countermodel to Univalence on Natural Models

`PaperLib.CategoryTheory.CategoricalLogic.CategoryWithFamilies.HigherInductive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/CategoricalLogic/CategoryWithFamilies/HigherInductive.lean) · 50 public theorems · 33 definitions · 1,470 lines

This module formulates homotopy pushout structures (colimiting cocones with internal universal property), map-family locality predicates, and cumulative preservation of base and colimit type formers on presheaf natural models. In addition, it constructs the concrete set-level presheaf natural model `discreteNaturalModel` over `Discrete PUnit`, equips it with `Π`, `Σ`, `Id`, quotient pushouts, and a cumulative universe lift `discreteCumulativeLift`, and proves under standard Lean axioms that UIP refutes Voevodsky's univalence (`not_isUnivalent_discreteCumulativeLift`).

**Main declarations**

- `PaperLib.CategoryTheory.NaturalCwF.involIsEquiv`, `PaperLib.CategoryTheory.NaturalCwF.involEquiv`: every self-inverse internal endomorphism `f : A → A` (`f ∘ f = id_A`) is an internal equivalence.
- `PaperLib.CategoryTheory.NaturalCwF.whiskerLeftHtpy`, `PaperLib.CategoryTheory.NaturalCwF.coconeTy`, `PaperLib.CategoryTheory.NaturalCwF.mkCocone`, `PaperLib.CategoryTheory.NaturalCwF.coconeMap`: internal cocones on spans and postcomposition cocone maps.
- `PaperLib.CategoryTheory.NaturalCwF.HomotopyPushoutFormation`, `PaperLib.CategoryTheory.NaturalCwF.HomotopyPushoutStructure`: homotopy pushout formation, constructors (`inl`, `inr`, `glue`), and internal universal property.
- `PaperLib.CategoryTheory.NaturalCwF.isMapLocalTy`, `PaperLib.CategoryTheory.NaturalCwF.isFamLocalTy`: internal orthogonality / locality predicates with respect to maps and indexed families of maps.
- `PaperLib.CategoryTheory.NaturalCwF.CumulativeBaseConnectives`: strict cumulative lift compatibility for `𝟎`, `𝟏`, `𝟐`, `+`, `ℕ`, and homotopy pushouts.
- `PaperLib.CategoryTheory.NaturalCwF.discreteNaturalModel`, `PaperLib.CategoryTheory.NaturalCwF.discreteSmallNaturalModel`, `PaperLib.CategoryTheory.NaturalCwF.discreteHomotopyPushoutStructure`, `PaperLib.CategoryTheory.NaturalCwF.discreteCumulativeLift`, `PaperLib.CategoryTheory.NaturalCwF.not_isUnivalent_discreteCumulativeLift`: set-level natural model, quotient pushouts, cumulative lift, and refutation of Voevodsky univalence under UIP.

**Sources**: [Jacobs 1999](https://zbmath.org/?q=an%3A0911.03001), *Categorical Logic and Type Theory*; [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*; [Lumsdaine & Shulman 2019](https://doi.org/10.1017/s030500411900015x), *Semantics of higher inductive types*; [Awodey 2018](https://doi.org/10.1017/s0960129516000268), *Natural models of homotopy type theory*


### Presheaf Natural Models of Dependent Type Theory

`PaperLib.CategoryTheory.CategoricalLogic.CategoryWithFamilies.NaturalModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/CategoricalLogic/CategoryWithFamilies/NaturalModel.lean) · 80 public theorems · 62 definitions · 1,305 lines

This module formalizes Awodey's presheaf natural models of Martin-Löf dependent type theory over an arbitrary category `J`, represented as morphisms `tp : tmObj ⟶ tyObj` in `Jᵒᵖ ⥤ Type w` equipped with canonical pointwise pullback comprehension. Because semantic types in context `Γ` are presheaf morphisms `Γ ⟶ tyObj` and semantic terms are over-morphisms `{ val : Γ ⟶ tmObj // val ≫ tp = A }`, substitution associativity, identity substitution, and Dybjer's comprehension equations hold strictly by morphism composition, eliminating dependent cast coherence overhead.

**Main declarations**

- `PaperLib.CategoryTheory.ptPsh`, `PaperLib.CategoryTheory.toPtPsh`, `PaperLib.CategoryTheory.isTerminalPtPsh`: canonical terminal presheaf over `J`.
- `PaperLib.CategoryTheory.NaturalCwF`: presheaf natural model `(tyObj, tmObj, tp)` over `Jᵒᵖ ⥤ Type w`.
- `PaperLib.CategoryTheory.NaturalCwF.Ty`, `PaperLib.CategoryTheory.NaturalCwF.Tm`, `PaperLib.CategoryTheory.NaturalCwF.ext`, `PaperLib.CategoryTheory.NaturalCwF.proj`, `PaperLib.CategoryTheory.NaturalCwF.var`, `PaperLib.CategoryTheory.NaturalCwF.cons`, `PaperLib.CategoryTheory.NaturalCwF.sec`, `PaperLib.CategoryTheory.NaturalCwF.liftSub`: context-indexed types, terms, pointwise pullback comprehension, projections, generic variables, pairings, sections, and weakened context morphisms.
- `PaperLib.CategoryTheory.NaturalCwF.isPullback_ext`, `PaperLib.CategoryTheory.NaturalCwF.toCwF`: pullback square verification for context extension and canonical conversion to `CategoryWithFamilies`.
- `PaperLib.CategoryTheory.NaturalCwF.PiStructure`, `PaperLib.CategoryTheory.NaturalCwF.SigmaStructure`, `PaperLib.CategoryTheory.NaturalCwF.IdFormation`, `PaperLib.CategoryTheory.NaturalCwF.IdStructure`, `PaperLib.CategoryTheory.NaturalCwF.EmptyStructure`, `PaperLib.CategoryTheory.NaturalCwF.UnitStructure`, `PaperLib.CategoryTheory.NaturalCwF.BoolFormation`, `PaperLib.CategoryTheory.NaturalCwF.BoolStructure`, `PaperLib.CategoryTheory.NaturalCwF.CoprodFormation`, `PaperLib.CategoryTheory.NaturalCwF.CoprodStructure`, `PaperLib.CategoryTheory.NaturalCwF.NatFormation`, `PaperLib.CategoryTheory.NaturalCwF.NatIndStructure`: intensional Martin-Löf type-theoretic connectives on a presheaf natural model.

**Sources**: [Jacobs 1999](https://zbmath.org/?q=an%3A0911.03001), *Categorical Logic and Type Theory*; [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*; [Awodey 2018](https://doi.org/10.1017/s0960129516000268), *Natural models of homotopy type theory*; [Dybjer 1996](https://doi.org/10.1007/3-540-61780-9_66), *Internal type theory*


### Internal Homotopy Type Theory and Cumulative Univalent Lifts on Natural Models

`PaperLib.CategoryTheory.CategoricalLogic.CategoryWithFamilies.UnivalentUniverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/CategoricalLogic/CategoryWithFamilies/UnivalentUniverse.lean) · 51 public theorems · 43 definitions · 1,223 lines

This module develops the internal homotopy type-theoretic calculus on a presheaf natural model `M : NaturalCwF J` equipped with `Π`-, `Σ`-, and intensional identity structures (`π`, `ς`, `ι`), together with cumulative universe lifts, pullback preservation of term fibers, classification of dependent type families by universe-valued functions, and Voevodsky's univalence predicate.

**Main declarations**

- `PaperLib.CategoryTheory.NaturalCwF.castExt`, `PaperLib.CategoryTheory.NaturalCwF.transportFam`, `PaperLib.CategoryTheory.NaturalCwF.invPath`, `PaperLib.CategoryTheory.NaturalCwF.concatPath`, `PaperLib.CategoryTheory.NaturalCwF.apMap`, `PaperLib.CategoryTheory.NaturalCwF.apdMap`: context-cast morphisms, internal transport, path inversion, path concatenation, and non-dependent/dependent action on paths.
- `PaperLib.CategoryTheory.NaturalCwF.htpyPi`, `PaperLib.CategoryTheory.NaturalCwF.htpyArr`, `PaperLib.CategoryTheory.NaturalCwF.secTy`, `PaperLib.CategoryTheory.NaturalCwF.retrTy`, `PaperLib.CategoryTheory.NaturalCwF.isEquivTy`, `PaperLib.CategoryTheory.NaturalCwF.equivTy`, `PaperLib.CategoryTheory.NaturalCwF.isContrTy`, `PaperLib.CategoryTheory.NaturalCwF.fiberTy`, `PaperLib.CategoryTheory.NaturalCwF.isContrMapTy`, `PaperLib.CategoryTheory.NaturalCwF.isPropTy`, `PaperLib.CategoryTheory.NaturalCwF.isSetTy`, `PaperLib.CategoryTheory.NaturalCwF.isEmbTy`: internal homotopies, bi-invertible equivalences, contractibility, homotopy fibers, propositions, sets, and embeddings.
- `PaperLib.CategoryTheory.NaturalCwF.htpyEq`, `PaperLib.CategoryTheory.NaturalCwF.HasFunExt`: canonical identification-to-homotopy map and function extensionality predicate.
- `PaperLib.CategoryTheory.NaturalCwF.CumulativeLift`, `PaperLib.CategoryTheory.NaturalCwF.CumulativeLift.liftTmEquiv`, `PaperLib.CategoryTheory.NaturalCwF.CumulativeLift.liftExtIso`, `PaperLib.CategoryTheory.NaturalCwF.CumulativeLift.famCodeEquiv`, `PaperLib.CategoryTheory.NaturalCwF.CumulativeLift.IsUnivalent`, `PaperLib.CategoryTheory.NaturalCwF.CumulativeConnectives`: cumulative universe inclusions via pullback of typing projections, universe code classification, Voevodsky univalence, and strict restriction of connectives.

**Sources**: [Jacobs 1999](https://zbmath.org/?q=an%3A0911.03001), *Categorical Logic and Type Theory*; [Awodey 2018](https://doi.org/10.1017/s0960129516000268), *Natural models of homotopy type theory*; [Kapulkin & Lumsdaine 2012](https://doi.org/10.48550/arxiv.1211.2851), *The Simplicial Model of Univalent Foundations (after Voevodsky)*


### Coherent First-Order Logic and Countable Deligne / Joyal–Tierney Completeness

`PaperLib.CategoryTheory.CategoricalLogic.CoherentMakkaiKripkeJoyal.CoherentDeligneCompleteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/CategoricalLogic/CoherentMakkaiKripkeJoyal/CoherentDeligneCompleteness.lean) · 66 public theorems · 21 definitions · 1,120 lines

Coherent first-order syntax, Tarskian semantics, deductive sequent calculus `CoherentProvable`, soundness in `Type*` structures, and Deligne / Joyal–Tierney completeness for countable coherent theories `joyalTierney_countableCoherent_enoughModels`, proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Logic.KripkeJoyalGentzenBuchi.CoherentFormula`: first-order coherent formulas (`⊤`, `⊥`, `=`, atomic relations, `∧`, `∨`, `∃`).
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.CoherentSequent` and `PaperLib.Logic.KripkeJoyalGentzenBuchi.CoherentTheory`: coherent sequents `φ ⊢ ψ` and theories.
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.CoherentProvable`: deductive sequent calculus for coherent logic.

**Main results**

- `PaperLib.Logic.KripkeJoyalGentzenBuchi.CoherentProvable.soundness_type`: soundness of `CoherentProvable` in every classical `Type*` model.
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.joyalTierney_countableCoherent_enoughModels`: Deligne / Joyal–Tierney completeness theorem for countable coherent theories.

**Sources**: [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Makkai & Reyes 1977](https://doi.org/10.1007/bfb0066201), *First Order Categorical Logic*; [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*; [Joyal & Tierney 1984](https://doi.org/10.1090/memo/0309), *An extension of the Galois theory of Grothendieck*


### Equivalence Between Coherent Functors and Internal Theory Interpretations

`PaperLib.CategoryTheory.CategoricalLogic.CoherentMakkaiKripkeJoyal.CoherentModelsEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/CategoricalLogic/CoherentMakkaiKripkeJoyal/CoherentModelsEquiv.lean) · 9 public theorems · 10 definitions · 1,204 lines

For any first-order language `L`, coherent theory `T`, and coherent category `ℰ`, this module establishes the exact categorical equivalence `syntacticCoherentCatModelsEquivFunctors : CoherentFunctor T ℰ ≌ CoherentTheoryInterp T ℰ` between coherent functors out of the syntactic coherent category `SyntacticCoherentCat T` and internal `T`-interpretations in `ℰ` (Johnstone, *Sketches of an Elephant*, Theorem D1.4.7; Mac Lane and Moerdijk, *Sheaves in Geometry and Logic*, Ch. VI). Proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Logic.KripkeJoyalGentzenBuchi.CoherentTheoryInterp.toCoherentFunctor`: the coherent functor `SyntacticCoherentCat T ⥤ ℰ` induced by an internal `T`-interpretation `M`.
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.syntacticCoherentCatModelsEquivFunctors`: the categorical equivalence `CoherentFunctor T ℰ ≌ CoherentTheoryInterp T ℰ`.

**Main results**

- `PaperLib.Logic.KripkeJoyalGentzenBuchi.evalTheoryInterp_faithful`: `evalTheoryInterp T ℰ` is faithful.
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.evalTheoryInterp_full`: `evalTheoryInterp T ℰ` is full.
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.evalTheoryInterp_essSurj`: `evalTheoryInterp T ℰ` is essentially surjective.
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.syntacticCoherentCat_modelsEquivFunctors`: categorical equivalence between coherent functors `SyntacticCoherentCat T ⥤ ℰ` and internal `T`-models in `ℰ`.

**Sources**: [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*


### Coherent Functors and Internal Theory Interpretations

`PaperLib.CategoryTheory.CategoricalLogic.CoherentMakkaiKripkeJoyal.CoherentModelsFunctors` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/CategoricalLogic/CoherentMakkaiKripkeJoyal/CoherentModelsFunctors.lean) · 46 public theorems · 19 definitions · 950 lines

For any first-order language `L`, coherent theory `T`, and coherent category `ℰ`, this module defines internal `L`-structures `InternalStructure L ℰ`, internal `T`-interpretations `CoherentTheoryInterp T ℰ`, and coherent functors `CoherentFunctor T ℰ`, proves soundness of `CoherentProvable T` in any internal `T`-interpretation, and constructs the evaluation functor `evalTheoryInterp : CoherentFunctor T ℰ ⥤ CoherentTheoryInterp T ℰ`. Proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Logic.KripkeJoyalGentzenBuchi.InternalStructure`: internal `L`-structures in any coherent category `ℰ`.
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.CoherentTheoryInterp`: internal `T`-interpretations in `ℰ`, forming a category with homomorphisms preserving functions and relations.
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.CoherentFunctor`: coherent functors `SyntacticCoherentCat T ⥤ ℰ` preserving finite limits, existential images, falsity, and binary disjunctions.
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.evalTheoryInterp`: the evaluation functor `CoherentFunctor T ℰ ⥤ CoherentTheoryInterp T ℰ`.

**Main results**

- `PaperLib.Logic.KripkeJoyalGentzenBuchi.CoherentTheoryInterp.sound`: soundness of `CoherentProvable T` in any internal `T`-interpretation in a coherent category `ℰ`.
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.CoherentFunctor.toInternalStructure_interpFormula`: evaluating `F.toInternalStructure` on any coherent formula `φ` recovers `F(⟨n, φ⟩) ↪ F(sortObj)^n`.

**Sources**: [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*


### Kripke–Joyal Sheaf Forcing and Completeness via the Generic Model

`PaperLib.CategoryTheory.CategoricalLogic.CoherentMakkaiKripkeJoyal.KripkeJoyalForcing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/CategoricalLogic/CoherentMakkaiKripkeJoyal/KripkeJoyalForcing.lean) · 26 public theorems · 10 definitions · 1,105 lines

We develop textbook Kripke–Joyal sheaf semantics for first-order coherent logic over arbitrary Grothendieck sites `(C, J)`, construct the universal generic sheaf model over the subcanonical syntactic coherent site `(SyntacticCoherentCat T, syntacticCoherentTopology T)`, and prove full soundness and completeness of Kripke–Joyal forcing for coherent provability.

**Main definitions**

- `PaperLib.Logic.KripkeJoyalGentzenBuchi.SheafStructure`: an internal `L`-structure in the topos `Sheaf J (Type w)` over a site `(C, J)`, with natural function interpretations and subsheaf relation interpretations.
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.SheafStructure.Forces`: the Kripke–Joyal sheaf forcing relation `U ⊩ φ(a)` for coherent formulas.
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.SheafTheoryInterp`: a `SheafStructure` validating all axioms of a coherent theory `T` under Kripke–Joyal forcing.
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.genericSheafStructure`: the universal generic `L`-structure in `Sheaf (syntacticCoherentTopology T) (Type (max u v))`.
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.genericSheafTheoryInterp`: the universal generic `T`-model in `Sheaf (syntacticCoherentTopology T) (Type (max u v))`.

**Main results**

- `PaperLib.Logic.KripkeJoyalGentzenBuchi.SheafStructure.forces_mono`: monotonicity of Kripke–Joyal forcing along site morphisms.
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.SheafStructure.forces_local`: local character (sheafiness) of Kripke–Joyal forcing along `J`-covering sieves.
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.SheafTheoryInterp.sound`: soundness of coherent provability with respect to Kripke–Joyal forcing in arbitrary sheaf `T`-models.
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.genericSheafStructure_forces_iff`: Kripke–Joyal forcing in the universal generic structure corresponds exactly to factoring through syntactic subobject inclusions.
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.kripkeJoyal_sheafForcing_soundComplete`: soundness and completeness of coherent provability with respect to Kripke–Joyal sheaf forcing.

**Sources**: [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Makkai & Reyes 1977](https://doi.org/10.1007/bfb0066201), *First Order Categorical Logic*


### The Syntactic Coherent Category of a Coherent Theory

`PaperLib.CategoryTheory.CategoricalLogic.CoherentMakkaiKripkeJoyal.SyntacticCoherentCategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/CategoricalLogic/CoherentMakkaiKripkeJoyal/SyntacticCoherentCategory.lean) · 59 public theorems · 27 definitions · 1,395 lines

For any first-order language `L` and coherent theory `T`, this module constructs the syntactic coherent category `SyntacticCoherentCat T` whose objects are coherent formulas in finite variable contexts and whose morphisms are `T`-provable equivalence classes of `T`-provably functional formulas, together with term-tuple morphisms, monomorphic subobject inclusions, initial and terminal objects, finite syntactic powers of the generic sort, and substitution/conjunction pullbacks. Proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Logic.KripkeJoyalGentzenBuchi.IsFunctional`: `T`-provable functionality of a formula between two coherent contexts.
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.SyntacticCoherentCat`: the syntactic coherent category `𝒞_T` with `Category` instance `SyntacticCoherentCat.instCategory`.
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.SyntacticCoherentCat.termTupleHom`, `inclHom`, `subIncl`, `projHom`, `termHom`, `substHom`, `exProjHom`, `graphProj₁`, `graphProj₂`: canonical morphisms in `SyntacticCoherentCat T`.

**Main results**

- `PaperLib.Logic.KripkeJoyalGentzenBuchi.SyntacticCoherentCat.mono_inclHom`, `inclHom_factors_iff`: canonical inclusions are monic and characterize subobject factorization.
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.SyntacticCoherentCat.isInitialBot`, `isTerminalPow0`, `isLimitPowCtxFan`, `isPullback_subst`, `isPullback_and`: initial objects, terminal object, finite powers of the generic sort, and substitution/conjunction pullbacks in `SyntacticCoherentCat T`.

**Sources**: [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Makkai & Reyes 1977](https://doi.org/10.1007/bfb0066201), *First Order Categorical Logic*


### The Syntactic Coherent Grothendieck Site and Subcanonicality

`PaperLib.CategoryTheory.CategoricalLogic.CoherentMakkaiKripkeJoyal.SyntacticCoherentSite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/CategoricalLogic/CoherentMakkaiKripkeJoyal/SyntacticCoherentSite.lean) · 8 public theorems · 6 definitions · 1,295 lines

We construct the coherent Grothendieck topology `syntacticCoherentTopology T` on the syntactic coherent category `SyntacticCoherentCat T` of a first-order coherent theory `T` (generated by finite jointly-covering coherent families), develop syntactic pullback-relation calculus, and prove that the coherent topology is subcanonical (every representable presheaf is a sheaf).

**Main definitions**

- `PaperLib.Logic.KripkeJoyalGentzenBuchi.IsCoherentCover`: finite jointly-covering coherent sieves on objects of `SyntacticCoherentCat T`.
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.syntacticCoherentTopology`: the coherent Grothendieck topology on `SyntacticCoherentCat T`.
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.pullbackRelObj`: explicit syntactic pullback-relation object for a cospan of functional formulas.

**Main results**

- `PaperLib.Logic.KripkeJoyalGentzenBuchi.pullbackRel_comm`: commutativity of the syntactic pullback square.
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.isSheaf_yoneda_syntactic`: every representable presheaf on `SyntacticCoherentCat T` is a sheaf for `syntacticCoherentTopology T`.
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.syntacticCoherentTopology_subcanonical`: the syntactic coherent Grothendieck topology is subcanonical.

**Sources**: [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Makkai & Reyes 1977](https://doi.org/10.1007/bfb0066201), *First Order Categorical Logic*


### Finite Limits in the Syntactic Coherent Category

`PaperLib.CategoryTheory.CategoricalLogic.CoherentMakkaiKripkeJoyal.SyntacticFiniteLimits` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/CategoricalLogic/CoherentMakkaiKripkeJoyal/SyntacticFiniteLimits.lean) · 8 public theorems · 11 definitions · 845 lines

For any first-order language `L` and coherent theory `T`, this module constructs explicit binary products, equalizers of arbitrary parallel pairs, and term equalizers in the syntactic coherent category `SyntacticCoherentCat T`, proving that `SyntacticCoherentCat T` has all finite limits (`instHasFiniteLimits`), together with the general entailment-to-equivalence lemma `IsFunctional.equiv_of_provable` for `T`-provably functional relations. Proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Logic.KripkeJoyalGentzenBuchi.SyntacticCoherentCat.binProdObj`, `PaperLib.Logic.KripkeJoyalGentzenBuchi.SyntacticCoherentCat.binProdFan`, `PaperLib.Logic.KripkeJoyalGentzenBuchi.SyntacticCoherentCat.isLimitBinProdFan`: canonical binary products in `SyntacticCoherentCat T`.
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.SyntacticCoherentCat.eqHomFormula`, `PaperLib.Logic.KripkeJoyalGentzenBuchi.SyntacticCoherentCat.eqHomFork`, `PaperLib.Logic.KripkeJoyalGentzenBuchi.SyntacticCoherentCat.isLimitEqHomFork`: canonical equalizers of arbitrary parallel pairs in `SyntacticCoherentCat T`.
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.SyntacticCoherentCat.eqFork`, `PaperLib.Logic.KripkeJoyalGentzenBuchi.SyntacticCoherentCat.isLimitEqFork`: canonical term equalizers `(n, t₁ = t₂) ↪ (n, ⊤)` of `termHom t₁` and `termHom t₂`.
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.SyntacticCoherentCat.instHasFiniteLimits`: `HasFiniteLimits (SyntacticCoherentCat T)`.

**Main results**

- `PaperLib.Logic.KripkeJoyalGentzenBuchi.IsFunctional.equiv_of_provable`: any provable entailment between two `T`-provably functional formulas with the same domain and codomain is a `T`-provable bi-entailment.
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.SyntacticCoherentCat.subIncl_eq_comp_termHom`: `subIncl (.eq t₁ t₂)` equalizes `termHom t₁` and `termHom t₂`.

**Sources**: [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Makkai & Reyes 1977](https://doi.org/10.1007/bfb0066201), *First Order Categorical Logic*


### The Dialectica Category `GSet`

`PaperLib.CategoryTheory.CategoricalLogic.Dialectica.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/CategoricalLogic/Dialectica/Basic.lean) · 31 public theorems · 12 definitions · 387 lines

This module formalizes Valeria de Paiva's Dialectica category `GSet = GC` for `C = Set` (de Paiva 1989; Blass 1995), where an object consists of a type of questions `Q`, a type of answers `A`, and a Boolean correctness relation `κ : Q → A → Bool`. A morphism `(Q₁, A₁, κ₁) ⟶ (Q₂, A₂, κ₂)` is a problem reduction consisting of a backward map on questions `Q₂ → Q₁` and a forward map on answers `A₁ → A₂` preserving correctness (`κ₁ (backward q) a ≤ κ₂ q (forward a)` in `Bool`).

**Main declarations**

- `PaperLib.CategoryTheory.Dialectica.GSet`: objects `(Question, Answer, rel)` of `GSet`.
- `PaperLib.CategoryTheory.Dialectica.GSet.Holds` and `PaperLib.CategoryTheory.Dialectica.GSet.ofRel`: conversion between `Prop`-valued relations and `Bool`-valued relations in `GSet`.
- `PaperLib.CategoryTheory.Dialectica.GSet.Hom` and `PaperLib.CategoryTheory.Dialectica.GSet.instCategory`: morphisms and category instance on `GSet`.
- `PaperLib.CategoryTheory.Dialectica.GSet.isoMk`, `PaperLib.CategoryTheory.Dialectica.GSet.isoQuestionEquiv`, and `PaperLib.CategoryTheory.Dialectica.GSet.isoAnswerEquiv`: isomorphisms in `GSet`.
- `PaperLib.CategoryTheory.Dialectica.GSet.Hom.depWitness` and `PaperLib.CategoryTheory.Dialectica.GSet.homEquivDep`: equivalence between morphisms in `GSet` and pairs of maps equipped with dependent families of morphisms in the thin preorder category `Bool`.
- `PaperLib.CategoryTheory.Dialectica.GSet.natLe` and `PaperLib.CategoryTheory.Dialectica.GSet.natDoubleReduction`: concrete non-degenerate object and reduction in `GSet.{0}`.

**Literature-linked results**

- *theorem, exact match* — Correctness preservation along Dialectica reductions and relation invariance under isomorphism in GSet. (3 declarations; de Paiva 1989; Blass 1995)

**Sources**: [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [de Paiva 1989](https://doi.org/10.1090/conm/092/1003194), *The Dialectica categories*; [de Paiva 1989](https://doi.org/10.1007/bfb0018360), *A Dialectica-like model of linear logic*; [Blass 1995](https://doi.org/10.48550/arxiv.math/9309208), *Questions and answers -- a category arising in linear logic, complexity theory, and set theory*


### Concrete Dialectica Categories and Galois–Tukey Problem Categories

`PaperLib.CategoryTheory.CategoricalLogic.Dialectica.GaloisTukey` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/CategoricalLogic/Dialectica/GaloisTukey.lean) · 33 public theorems · 42 definitions · 981 lines

This module develops the concrete relational Dialectica categories over `Type u` together with the Vojtáš–Blass–Kolmogorov–Veloso Galois–Tukey problem-reduction categories, bridging them directly to `PaperLib.CategoryTheory.SimpleDial (Type u)` and Mathlib's `CategoryTheory.Dial (Type u)`.

**Main declarations**

- `PaperLib.CategoryTheory.RelDial`, `PaperLib.CategoryTheory.RelDial.Hom`, `PaperLib.CategoryTheory.RelDial.isoMk`, `PaperLib.CategoryTheory.RelDial.equivSimpleDialType`, `PaperLib.CategoryTheory.TightRelDial`, `PaperLib.CategoryTheory.TightRelDial.Hom`, `PaperLib.CategoryTheory.TightRelDial.isoMk`, `PaperLib.CategoryTheory.TightRelDial.equivDialType`.
- `PaperLib.CategoryTheory.RelDial.toTightRelDial`, `PaperLib.CategoryTheory.RelDial.toTightRelDialCompEquivIso`, `PaperLib.CategoryTheory.RelDial.not_full_toTightRelDial`, `PaperLib.CategoryTheory.SimpleDial.not_full_toDial_type`.
- `PaperLib.CategoryTheory.GaloisTukeyCat`, `PaperLib.CategoryTheory.TightGaloisTukeyCat`, `PaperLib.CategoryTheory.GaloisTukeyCat.toTightGaloisTukeyCat`, `PaperLib.CategoryTheory.GaloisTukeyCat.not_full_toTightGaloisTukeyCat`.
- `PaperLib.CategoryTheory.GaloisTukeyCat.equivRelDialOp`, `PaperLib.CategoryTheory.GaloisTukeyCat.equivSimpleDialTypeOp`, `PaperLib.CategoryTheory.TightGaloisTukeyCat.equivTightRelDialOp`, `PaperLib.CategoryTheory.TightGaloisTukeyCat.equivDialTypeOp`, `PaperLib.CategoryTheory.GaloisTukeyCat.equivRelDialTranspose`.
- `PaperLib.CategoryTheory.GaloisTukeyCat.GaloisTukeyLe`, `PaperLib.CategoryTheory.GaloisTukeyCat.GaloisTukeyEquiv`, `PaperLib.CategoryTheory.GaloisTukeyCat.dual`, `PaperLib.CategoryTheory.GaloisTukeyCat.dualFunctor`, `PaperLib.CategoryTheory.GaloisTukeyCat.dualDualIso`, `PaperLib.CategoryTheory.GaloisTukeyCat.dualEquivalence`.

**Literature-linked results**

- *theorem, exact match* — Non-fullness/empty-source non-faithfulness of the uncoupled-to-coupled inclusion and duality of Galois–Tukey reductions. (4 declarations; Blass 1995; Vojtáš 1993)

**Sources**: [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Vojtáš 1993](https://zbmath.org/0829.03027), *Generalized Galois-Tukey-connections between explicit relations on classical objects of real analysis*; [Blass 1995](https://doi.org/10.48550/arxiv.math/9309208), *Questions and answers -- a category arising in linear logic, complexity theory, and set theory*; [de Paiva 1989](https://doi.org/10.1007/bfb0018360), *A Dialectica-like model of linear logic*


### The Disjunctive Monoidal Structure on `GSet`

`PaperLib.CategoryTheory.CategoricalLogic.Dialectica.Monoidal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/CategoricalLogic/Dialectica/Monoidal.lean) · 67 public theorems · 16 definitions · 706 lines

This module equips Valeria de Paiva's Dialectica category `GSet` with the disjunctive symmetric monoidal product `⊔`:

- on objects, `(Q₁, A₁, κ₁) ⊔ (Q₂, A₂, κ₂)` has questions `(A₂ → Q₁) × (A₁ → Q₂)`, answers `A₁ × A₂`, and Boolean relation `((q₁, q₂), (a₁, a₂)) ↦ κ₁ (q₁ a₂) a₁ || κ₂ (q₂ a₁) a₂`;
- the monoidal unit is `(PUnit, PUnit, fun _ _ ↦ false)`.

**Main declarations**

- `PaperLib.CategoryTheory.Dialectica.GSet.disjObj`, `PaperLib.CategoryTheory.Dialectica.GSet.disjUnit`, `PaperLib.CategoryTheory.Dialectica.GSet.disjHom`, `PaperLib.CategoryTheory.Dialectica.GSet.disjWhiskerLeft`, `PaperLib.CategoryTheory.Dialectica.GSet.disjWhiskerRight`.
- `PaperLib.CategoryTheory.Dialectica.GSet.disjAssociator`, `PaperLib.CategoryTheory.Dialectica.GSet.disjLeftUnitor`, `PaperLib.CategoryTheory.Dialectica.GSet.disjRightUnitor`, `PaperLib.CategoryTheory.Dialectica.GSet.disjBraiding`.
- `PaperLib.CategoryTheory.Dialectica.GSet.disjMonoidalCategory`, `PaperLib.CategoryTheory.Dialectica.GSet.disjSymmetricCategory`.
- `PaperLib.CategoryTheory.Dialectica.DisjGSet`, `PaperLib.CategoryTheory.Dialectica.DisjGSet.instCategory`, `PaperLib.CategoryTheory.Dialectica.DisjGSet.instMonoidalCategory`, `PaperLib.CategoryTheory.Dialectica.DisjGSet.instSymmetricCategory`.
- `PaperLib.CategoryTheory.Dialectica.DisjGSet.unitHomEquivAnswer`, `PaperLib.CategoryTheory.Dialectica.DisjGSet.ofFunctor`, `PaperLib.CategoryTheory.Dialectica.DisjGSet.toGSetFunctor`, `PaperLib.CategoryTheory.Dialectica.DisjGSet.equivGSet`.

**Literature-linked results**

- *theorem, exact match* — Truth-table characterization of the disjunctive monoidal product and monoidal unit in GSet. (2 declarations; de Paiva 1989; Blass 1995)

**Sources**: [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [de Paiva 1989](https://doi.org/10.1007/bfb0018360), *A Dialectica-like model of linear logic*; [Blass 1995](https://doi.org/10.48550/arxiv.math/9309208), *Questions and answers -- a category arising in linear logic, complexity theory, and set theory*


### Uncoupled Dialectica Category

`PaperLib.CategoryTheory.CategoricalLogic.Dialectica.Simple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/CategoricalLogic/Dialectica/Simple.lean) · 7 public theorems · 6 definitions · 249 lines

Given a category `C` with finite products and pullbacks, this module defines Valeria de Paiva's uncoupled ($GC$) Dialectica category `PaperLib.CategoryTheory.SimpleDial C`, complementing Mathlib's coupled ($DC$) Dialectica category `CategoryTheory.Dial C` (`Mathlib.CategoryTheory.Dialectica.Basic`).

**Main declarations**

- `PaperLib.CategoryTheory.SimpleDial`: objects `(src, tgt, rel)` of the uncoupled Dialectica category over `C`.
- `PaperLib.CategoryTheory.SimpleDial.Hom`, `PaperLib.CategoryTheory.SimpleDial.instCategory`, `PaperLib.CategoryTheory.SimpleDial.hom_ext`, `PaperLib.CategoryTheory.SimpleDial.isoMk`: morphisms, category instance, extensionality, and isomorphism constructor.
- `PaperLib.CategoryTheory.SimpleDial.toDial`: wide functor `SimpleDial C ⥤ Dial C`, together with `PaperLib.CategoryTheory.SimpleDial.objEquivDial`, `PaperLib.CategoryTheory.SimpleDial.toDial_obj_bijective`, and `PaperLib.CategoryTheory.SimpleDial.instEssSurjToDial`.
- `PaperLib.CategoryTheory.SimpleDial.toDial_map_injective_of_epi`, `PaperLib.CategoryTheory.SimpleDial.toDial_map_injective_of_from_terminal`, `PaperLib.CategoryTheory.SimpleDial.hasGlobalSrc`, `PaperLib.CategoryTheory.SimpleDial.instFaithfulHasGlobalSrcToDial`: sharp faithfulness criteria for `PaperLib.CategoryTheory.SimpleDial.toDial C`.

**Literature-linked results**

- *theorem, exact match* — Object bijectivity and global-element faithfulness of SimpleDial.toDial : GC → DC. (3 declarations; de Paiva 1989)

**Sources**: [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [de Paiva 1989](https://doi.org/10.1007/bfb0018360), *A Dialectica-like model of linear logic*; [de Paiva 1989](https://doi.org/10.1090/conm/092/1003194), *The Dialectica categories*


### Algebraic Lawvere Theories for Groups and Rings

`PaperLib.CategoryTheory.CategoricalLogic.Lawvere.Algebraic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/CategoricalLogic/Lawvere/Algebraic.lean) · 58 public theorems · 23 definitions · 852 lines

Formalization of the free-forgetful adjunction for `RingCat`, the finitary Kleisli Lawvere theories `grpLawvereTheory` and `ringLawvereTheory`, terminal and binary power product cones in a Lawvere theory, and the canonical group and ring operations and equational diagrams inside `grpLawvereTheory.L` and `ringLawvereTheory.L`.

**Main declarations**

- `PaperLib.CategoryTheory.freeRingFunctor`, `PaperLib.CategoryTheory.freeRingAdj`, `PaperLib.CategoryTheory.grpMonad`, `PaperLib.CategoryTheory.ringMonad`, `PaperLib.CategoryTheory.grpLawvereTheory`, `PaperLib.CategoryTheory.ringLawvereTheory`, `PaperLib.CategoryTheory.isFinitary_grpLawvereTheory`, `PaperLib.CategoryTheory.isFinitary_ringLawvereTheory`.
- `PaperLib.CategoryTheory.LawvereTheory.isTerminalPowerPEmpty`, `PaperLib.CategoryTheory.LawvereTheory.powerBoolFan`, `PaperLib.CategoryTheory.LawvereTheory.isLimitPowerBoolFan`, `PaperLib.CategoryTheory.LawvereTheory.kleisliTheoryOp`, `PaperLib.CategoryTheory.LawvereTheory.kleisliDistOp`.
- `PaperLib.CategoryTheory.grpLawvereTheory.op`, `PaperLib.CategoryTheory.grpLawvereTheory.distOp`, `PaperLib.CategoryTheory.grpTheoryOne`, `PaperLib.CategoryTheory.grpTheoryInv`, `PaperLib.CategoryTheory.grpTheoryMul`, and the five group diagram theorems `grpTheoryOne_mul`, `grpTheoryMul_one`, `grpTheoryInv_mul_cancel`, `grpTheoryMul_inv_cancel`, `grpTheoryMul_assoc`.
- `PaperLib.CategoryTheory.ringLawvereTheory.op`, `PaperLib.CategoryTheory.ringLawvereTheory.distOp`, `PaperLib.CategoryTheory.ringTheoryZero`, `PaperLib.CategoryTheory.ringTheoryOne`, `PaperLib.CategoryTheory.ringTheoryNeg`, `PaperLib.CategoryTheory.ringTheoryAdd`, `PaperLib.CategoryTheory.ringTheoryMul`, and the twelve ring diagram theorems `ringTheoryZero_add` through `ringTheoryAdd_mul`.

**Literature-linked results**

- *theorem, close match* — Finitarity and equational group and ring axioms inside the syntactic Lawvere theories of groups and rings. (14 declarations; Adámek, Rosický & Vitale 2010)

**Sources**: [Lawvere 1963](https://doi.org/10.1073/pnas.50.5.869), *Functorial Semantics of Algebraic Theories*; [Adámek, Rosický & Vitale 2010](https://openalex.org/W1941293007), *Algebraic Theories: A Categorical Introduction to General Algebra*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*


### Infinitary and Finitary Lawvere Theories, Models, and Linton's Semantics

`PaperLib.CategoryTheory.CategoricalLogic.Lawvere.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/CategoricalLogic/Lawvere/Basic.lean) · 60 public theorems · 37 definitions · 1,474 lines

Formalization of infinitary (`Type w`-indexed) and finitary Lawvere theories, categories of models in arbitrary categories, power-object extensionality, limit creation and conservativity of underlying-object evaluation, the Kleisli Lawvere theory of a monad on `Type u`, Linton's equivalence with Eilenberg–Moore algebras, and finitariness vs. finite support.

**Main declarations**

- `PaperLib.CategoryTheory.LawvereTheory`, `power`, `powerMap`, `powerProj`, `powerRestrict`: infinitary Lawvere theories and power morphisms.
- `PaperLib.CategoryTheory.LawvereTheory.IsModel`, `Model`, `evalObj`, `Model.postcompose`, `Model.postcomposeCompEvalObj`: models, full subcategory, evaluation, and postcomposition.
- `PaperLib.CategoryTheory.LawvereTheory.natTrans_ext_of_power`, `model_hom_ext`, `instFaithfulEvalObj`, `isIso_model_hom_iff`, `instReflectsIsomorphismsEvalObj`, `instIsClosedUnderLimitsOfShapeIsModel`, `instReflectsLimitsOfShapeEvalObj`, `instCreatesLimitsOfShapeEvalObj`, `createsLimitsOfSizeEvalObjOfHasProducts`, `isModel_of_preserves_power`: determination on powers, conservativity, limit creation, and power-preservation criterion.
- `PaperLib.CategoryTheory.LawvereTheory.finSubsetsHomDiagram`, `finitaryComparison`, `IsFinitary`, `isFinitary_iff_forall_exists_finset`: filtered-colimit finitariness.
- `PaperLib.CategoryTheory.Monad.kleisliLawvereObj`, `toLawvereTheory`, `lawvereModelEquivAlgebra`, `isFinitary_toLawvereTheory_iff`, `isFinitary_toLawvereTheory_iff_preservesFilteredColimits`, `isFinitary_toLawvereTheory_id`, `isFinitary_toLawvereTheory_writerTypeMonad`, `not_isFinitary_toLawvereTheory_setTypeMonad`, `exists_isModel_writerTypeMonad`, `exists_not_isModel_writerTypeMonad`: Kleisli theory, Linton's equivalence, finitariness, and witnesses.

**Literature-linked results**

- *theorem, close match* — Linton's characterization of finitary monads via filtered-colimit preservation and the concrete equivalence between models of the Kleisli Lawvere theory and Eilenberg-Moore algebras. (5 declarations; Linton 1969)
- *theorem, close match* — Characterization of finitary Lawvere theories via finite-subset colimit comparisons and preservation of distinguished powers. (3 declarations; Hyland & Power 2007)

**Sources**: [Lawvere 1963](https://doi.org/10.1073/pnas.50.5.869), *Functorial Semantics of Algebraic Theories*; [Linton 1966](https://doi.org/10.1007/978-3-642-99902-4_3), *Some Aspects of Equational Categories*; [Linton 1969](https://doi.org/10.1007/bfb0083080), *An outline of functorial semantics*; [Hyland & Power 2007](https://doi.org/10.1016/j.entcs.2007.02.019), *The Category Theoretic Understanding of Universal Algebra: Lawvere Theories and Monads*; [Adámek, Rosický & Vitale 2010](https://openalex.org/W1941293007), *Algebraic Theories: A Categorical Introduction to General Algebra*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*


### Group Lawvere Models in Cartesian Monoidal and Topological Categories

`PaperLib.CategoryTheory.CategoricalLogic.Lawvere.GroupModels` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/CategoricalLogic/Lawvere/GroupModels.lean) · 28 public theorems · 19 definitions · 1,242 lines

Shared cartesian-monoidal model limit/reconstruction infrastructure (`KleisliClone` and `kleisliToModel`), the equivalence `grpLawvereTheory.{u}.Model C ≌ Grp C` for any cartesian monoidal category `C` with `u`-small products, topological group bridges in `TopCat`, and the concrete non-abelian topological model `GL (Fin 2) ℝ`.

**Main declarations**

- `PaperLib.CategoryTheory.LawvereTheory.modelIsTerminalPEmpty`, `PaperLib.CategoryTheory.LawvereTheory.modelBoolFanLimit`, `PaperLib.CategoryTheory.LawvereTheory.modelBoolLift`, `PaperLib.CategoryTheory.LawvereTheory.modelKleisliPowerLimit`, `PaperLib.CategoryTheory.LawvereTheory.modelKleisliPowerIso`, `PaperLib.CategoryTheory.LawvereTheory.KleisliClone`, `PaperLib.CategoryTheory.LawvereTheory.kleisliToModel`, `PaperLib.CategoryTheory.LawvereTheory.kleisliToModelMap`, `PaperLib.CategoryTheory.LawvereTheory.kleisliToModelIso`: shared cartesian-monoidal and Kleisli model reconstruction tools.
- `PaperLib.CategoryTheory.grpLawvereModelEquivGrp`, `PaperLib.CategoryTheory.grpLawvereModelEquivGrpFunctorCompForget`, `PaperLib.CategoryTheory.grpLawvereModelEquivGrpInverseCompEvalObj`: equivalence `grpLawvereTheory.{u}.Model C ≌ Grp C` compatible with forgetful functors.
- `PaperLib.TopCat.instGrpObjOf`, `PaperLib.TopCat.groupOfGrp`, `PaperLib.TopCat.isTopologicalGroupOfGrp`, `PaperLib.CategoryTheory.grpLawvereTheory.topModelOfGroup`, `PaperLib.CategoryTheory.grpLawvereTheory.exists_nonabelian_glTwo_topModel`: `TopCat` group-object bridges and non-abelian `GL (Fin 2) ℝ` model.

**Literature-linked results**

- *theorem, close match* — Comparison of Lawvere-theory models of groups with internal group objects and topological groups. (5 declarations; Adámek, Rosický & Vitale 2010)

**Sources**: [Lawvere 1963](https://doi.org/10.1073/pnas.50.5.869), *Functorial Semantics of Algebraic Theories*; [Adámek, Rosický & Vitale 2010](https://openalex.org/W1941293007), *Algebraic Theories: A Categorical Introduction to General Algebra*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*


### Ring Lawvere Models in Cartesian Monoidal and Topological Categories

`PaperLib.CategoryTheory.CategoricalLogic.Lawvere.RingModels` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/CategoricalLogic/Lawvere/RingModels.lean) · 6 public theorems · 8 definitions · 830 lines

Equivalence `ringLawvereTheory.{u}.Model C ≌ RingObjCat C` for any braided cartesian monoidal category `C` with `u`-small products, topological ring bridges in `TopCat`, and the concrete noncommutative topological model `Matrix (Fin 2) (Fin 2) ℝ`.

**Main declarations**

- `PaperLib.CategoryTheory.ringLawvereModelEquivRingObj`, `PaperLib.CategoryTheory.ringLawvereModelEquivRingObjFunctorCompForget`, `PaperLib.CategoryTheory.ringLawvereModelEquivRingObjInverseCompEvalObj`: equivalence `ringLawvereTheory.{u}.Model C ≌ RingObjCat C` compatible with forgetful functors.
- `PaperLib.TopCat.instRingObjOf`, `PaperLib.TopCat.isRingHom_ofHom_of_continuous`, `PaperLib.TopCat.ringOfRingObjCat`, `PaperLib.TopCat.isTopologicalRingOfRingObjCat`, `PaperLib.CategoryTheory.ringLawvereTheory.topModelOfRing`, `PaperLib.CategoryTheory.ringLawvereTheory.exists_noncommutative_matrixTwo_topModel`: `TopCat` ring-object bridges and `Matrix (Fin 2) (Fin 2) ℝ` model.

**Literature-linked results**

- *theorem, close match* — Concrete functorial correspondence between Lawvere-theory ring models, internal ring objects, and topological rings. (4 declarations; Adámek, Rosický & Vitale 2010)

**Sources**: [Lawvere 1963](https://doi.org/10.1073/pnas.50.5.869), *Functorial Semantics of Algebraic Theories*; [Adámek, Rosický & Vitale 2010](https://openalex.org/W1941293007), *Algebraic Theories: A Categorical Introduction to General Algebra*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*


### Type-Valued and Eilenberg–Moore Models for Group and Ring Lawvere Theories

`PaperLib.CategoryTheory.CategoricalLogic.Lawvere.TypeModels` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/CategoricalLogic/Lawvere/TypeModels.lean) · 6 public theorems · 21 definitions · 528 lines

Equivalences between Eilenberg–Moore algebras for `grpMonad` and `ringMonad` and the bundled categories `GrpCat` and `RingCat`, induced equivalences `grpLawvereTheory.{u}.Model (Type u) ≌ GrpCat.{u}` and `ringLawvereTheory.{u}.Model (Type u) ≌ RingCat.{u}` via Linton's equivalence, and the identification `RingObjCat (Type u) ≌ RingCat.{u}` of internal ring objects in `Type u`.

**Main declarations**

- `PaperLib.CategoryTheory.grpMonadAlgebraEquivGrpCat`: equivalence `grpMonad.{u}.Algebra ≌ GrpCat.{u}`.
- `PaperLib.CategoryTheory.ringMonadAlgebraEquivRingCat`: equivalence `ringMonad.{u}.Algebra ≌ RingCat.{u}`.
- `PaperLib.CategoryTheory.grpLawvereModelTypeEquiv`, `PaperLib.CategoryTheory.grpLawvereModelTypeEquivFunctorCompForget`, `PaperLib.CategoryTheory.grpLawvereModelTypeEquivInverseCompEvalObj`: equivalence `grpLawvereTheory.{u}.Model (Type u) ≌ GrpCat.{u}` over `Type u`.
- `PaperLib.CategoryTheory.ringLawvereModelTypeEquiv`, `PaperLib.CategoryTheory.ringLawvereModelTypeEquivFunctorCompForget`, `PaperLib.CategoryTheory.ringLawvereModelTypeEquivInverseCompEvalObj`: equivalence `ringLawvereTheory.{u}.Model (Type u) ≌ RingCat.{u}` over `Type u`.
- `PaperLib.CategoryTheory.RingObjTypeEquivalenceRing`, `PaperLib.CategoryTheory.ringObjTypeEquivalenceRingForget`: equivalence `RingObjCat (Type u) ≌ RingCat.{u}` over `Type u`.

**Literature-linked results**

- *theorem, close match* — Carrier-preserving functorial equivalences between Set-models of the group and ring Lawvere theories, monad algebras, and concrete algebraic categories. (5 declarations; Adámek, Rosický & Vitale 2010)

**Sources**: [Linton 1966](https://doi.org/10.1007/978-3-642-99902-4_3), *Some Aspects of Equational Categories*; [Adámek, Rosický & Vitale 2010](https://openalex.org/W1941293007), *Algebraic Theories: A Categorical Introduction to General Algebra*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*


### Lawvere Heyting Hyperdoctrines, Beck–Chevalley, Frobenius Reciprocity, and Soundness

`PaperLib.CategoryTheory.CategoricalLogic.LawvereHyperdoctrine.BeckChevalleyFrobeniusSoundness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/CategoricalLogic/LawvereHyperdoctrine/BeckChevalleyFrobeniusSoundness.lean) · 91 public theorems · 32 definitions · 1,380 lines

This module develops Lawvere's first-order intuitionistic hyperdoctrines with Heyting-algebra fibers, existential and universal quantifiers adjoint to substitution, and pullback Beck–Chevalley stability, and establishes their core logical metatheory under standard Lean axioms:

1. **Beck–Chevalley conditions and mate duality**: `SatisfiesBeckChevalley`, `SatisfiesUniversalBeckChevalley`, lax Beck–Chevalley inequalities, mate equivalence `satisfiesBeckChevalley_iff_universal`, and universal pullback Beck–Chevalley `universalBeckChevalley_of_isPullback`.
2. **Automatic Frobenius reciprocity**: `frobeniusReciprocity_exists_inf`, `frobeniusReciprocity_inf_exists`, `universal_himp_subst`, and `universal_subst_himp`, derived solely from Heyting implication adjunction and `map_himp`.
3. **Lawvere equality**: `lawvereEquality` along the diagonal in a Cartesian monoidal base category, with reflexivity, symmetry, Leibniz substitutivity, transitivity, quantifier elimination, and congruence.
4. **Intuitionistic first-order sequent calculus and soundness**: de Bruijn contexts, variables, terms, simultaneous substitutions, formulas, semantic evaluation (`evalFormula`, `evalCtx`), syntactic substitution (`evalFormula_substFormula`), a 22-rule sequent calculus (`Entails`), and `sequent_soundness`.
5. **Concrete models and non-Boolean separation**: `powerSetHeytingHyperdoctrine`, `heytingValuedHyperdoctrine` for any `Order.Frame`, and a nontrivial non-Boolean separation witness on `Fin 3` refuting excluded middle.

**Public declarations** (extracted from source; the module docstring lists none)

`SatisfiesBeckChevalley`, `SatisfiesUniversalBeckChevalley`, `satisfiesBeckChevalley_iff`, `satisfiesUniversalBeckChevalley_iff`, `HeytingHyperdoctrine`, `ext`, `fiber`, `fiber_def`, `subst`, `subst_def`, `subst_apply`, `subst_top`, `subst_bot`, `subst_inf`, `subst_sup`, `subst_himp`, `subst_compl`, `subst_mono`, `subst_id`, `subst_id_apply`, `subst_comp`, `subst_comp_apply`, `existsQ_le_iff`, `le_forallQ_iff`, `le_subst_existsQ`, `existsQ_subst_le`, `subst_forallQ_le`, `le_forallQ_subst`, `existsQ_mono`, `forallQ_mono`, `existsQ_bot`, `existsQ_sup`, `forallQ_top`, `forallQ_inf`, `existsQ_id`, `existsQ_comp`, `forallQ_id`, `forallQ_comp`, `existsQ_subst_le_subst_existsQ`, `subst_forallQ_le_forallQ_subst` …

**Sources**: [Jacobs 1999](https://zbmath.org/?q=an%3A0911.03001), *Categorical Logic and Type Theory*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Lawvere 1969](https://doi.org/10.1111/j.1746-8361.1969.tb01194.x), *Adjointness in Foundations*; [Lawvere 1970](https://doi.org/10.1090/pspum/017/0257175), *Equality in hyperdoctrines and comprehension schema as an adjoint functor*


### Cartesian Stabilizer and Internal Action Logic Bridge

`PaperLib.CategoryTheory.CategoricalLogic.StabilizerInternalActInterop.CartesianStabilizerLogic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/CategoricalLogic/StabilizerInternalActInterop/CartesianStabilizerLogic.lean) · 122 public theorems · 26 definitions · 1,403 lines

Bridges internal stabilizers and orbit morphisms in cartesian monoidal categories with internal categorical logic predicates, internal equivalence relations, subobject transport, and global-element specialization under standard Lean axioms.

**Main declarations**

- `CategoryTheory.ActionNervePartialInterop.IsInternalIsotropy`, `CategoryTheory.ActionNervePartialInterop.internalIsotropyPred`: internal isotropy on `g : T ⟶ G` relative to `x : 𝟙_ C ⟶ X`.
- `CategoryTheory.ActionNervePartialInterop.stabilizerPoints_globalElement_subgroup`, `CategoryTheory.ActionNervePartialInterop.mem_stabilizerPoints_unit_iff`, `CategoryTheory.ActionNervePartialInterop.mem_stabilizerPoints_unit_iff_orbitMap`, `CategoryTheory.ActionNervePartialInterop.stabilizerPoints_smul_unit`: global-element specialization to `MulAction.stabilizer (𝟙_ C ⟶ G) x` and subgroup action lemmas.
- `CategoryTheory.ActionNervePartialInterop.OrbitTranslatePred`: orbit-translate coset predicates bridged to `TauCeti.orbitFiber`.
- `CategoryTheory.ActionNervePartialInterop.InternalOrbitKernelRel`, `CategoryTheory.ActionNervePartialInterop.InternalActionOrbitRel`: internal equivalence relations, quotient bijections, kernel-pair factorizations, and categorical refl/symm/trans morphisms.
- `CategoryTheory.ActionNervePartialInterop.stabilizerPoints_subobject_conj_equiv`, `CategoryTheory.ActionNervePartialInterop.conjGroupIso`, `CategoryTheory.ActionNervePartialInterop.stabilizer_grpObj_unique`: conjugation transport of stabilizers, presheaves, equivalence relations, and subobjects.
- Concrete nontrivial separation and subobject witnesses on `Equiv.Perm (Fin 3)` acting on `Fin 3`.

**Sources**: [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*


