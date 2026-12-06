# Morphism Property

Area `PaperLib.CategoryTheory.MorphismProperty` of DeepMind's PaperLib: 11 modules, 534 public theorems, 100 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdhesiveHLR` | 35 | Adhesive High-Level Replacement Categories and Weak Van Kampen Squares |
| `Envelopes` | 50 | Categorical Envelopes, Refinements, and Nodal Decompositions |
| `FactorizationSystem` | 30 | Coalgebra Lifting of Factorisation Systems, Abstract Paths, and Open Morphisms |
| `FinitaryAdhesive` | 52 | Finitary Adhesive HLR Categories, Effective Unions, and Finitary Restriction |
| `Functorial` | 37 | Functoriality and Categorical Transfer of Orthogonal Factorization Systems |
| `InclusionSystem` | 28 | Inclusion Systems and Inclusive Functors on Categories |
| `OrthogonalFactorization` | 64 | Orthogonal Factorization Systems on Categories |
| `RegularFactorization` | 65 | Strong Epimorphism–Monomorphism Orthogonal Factorization Systems |
| `StrictFactorization` | 13 | Strict Factorization Systems on Categories |
| `StrongEpiMono` | 79 | Strong Epimorphism and Strong Monomorphism Properties |
| `UniqueLifting` | 81 | Unique Diagonal Lifting and Unique Lifting Classes |

### Adhesive High-Level Replacement Categories and Weak Van Kampen Squares

`PaperLib.CategoryTheory.MorphismProperty.AdhesiveHLR` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/MorphismProperty/AdhesiveHLR.lean) · 35 public theorems · 8 definitions · 788 lines

This module develops the categorical hierarchy of high-level replacement (HLR) morphism classes, weak Van Kampen pushout squares relative to a morphism property `M`, and adhesive HLR categories under standard Lean axioms:

1. **Relative weak Van Kampen pushout squares (`IsPushout.IsVerticalVanKampen`, `IsPushout.IsHorizontalVanKampen`)**: cube stability of pushout squares restricted either to commutative cubes whose four vertical morphisms belong to `M` (vertical or `M`-Van Kampen squares) or to commutative cubes whose eight horizontal morphisms belong to `M` (horizontal weak Van Kampen squares), together with symmetry under `.flip`, half-cube filling, and joint epimorphic extensionality.
2. **High-level replacement classes and the adhesive HLR hierarchy (`MorphismProperty.IsHLRClass`, `MorphismProperty.AdhesiveHLR`, `MorphismProperty.HorizontalWeakAdhesiveHLR`, `MorphismProperty.VerticalWeakAdhesiveHLR`, `MorphismProperty.MAdhesive`, `MorphismProperty.WeakAdhesiveHLR`)**: subclasses of monomorphisms containing all isomorphisms and closed under composition, base change, and cobase change, equipped with pullbacks and pushouts along `M` and the corresponding full, horizontal weak, vertical weak (`M`-adhesive), or combined weak Van Kampen axiom.
3. **Structural theorems for HLR categories**:
- in any `VerticalWeakAdhesiveHLR` (`MAdhesive`) category, pushouts along `M` are pullbacks (`VerticalWeakAdhesiveHLR.isPullback_of_isPushout_left`, `VerticalWeakAdhesiveHLR.isPullback_of_isPushout_right`);
- the `M`-pushout-pullback decomposition theorem (`VerticalWeakAdhesiveHLR.isPushout_and_isPullback_of_decomposition`);
- inheritance of `M` and uniqueness up to unique compatible isomorphism for pushout complements along `M` (`VerticalWeakAdhesiveHLR.pushoutComplement_unique`);
- the monic subobject-union morphism theorem in `HorizontalWeakAdhesiveHLR` categories (`HorizontalWeakAdhesiveHLR.mono_desc_of_isPushout_of_isPullback`).
4. **Canonical instances and finite sets (`FintypeCat.adhesive`, `FintypeCat.instAdhesiveHLR`)**: every adhesive category induces `AdhesiveHLR (monomorphisms C)`, every category carries `AdhesiveHLR (isomorphisms C)`, and the category `FintypeCat.{u}` of finite types has pullbacks and pushouts, is adhesive, and carries a non-degenerate `AdhesiveHLR` structure on monomorphisms.

**Main declarations**

- `CategoryTheory.IsPushout.IsVerticalVanKampen`, `CategoryTheory.IsPushout.IsHorizontalVanKampen`: vertical and horizontal weak `M`-Van Kampen predicates on pushout squares, with `_def`, `_iff`, `.flip`, and `exists_cube_filling`.
- `CategoryTheory.MorphismProperty.IsHLRClass`, `CategoryTheory.MorphismProperty.AdhesiveHLR`, `CategoryTheory.MorphismProperty.HorizontalWeakAdhesiveHLR`, `CategoryTheory.MorphismProperty.VerticalWeakAdhesiveHLR`, `CategoryTheory.MorphismProperty.MAdhesive`, `CategoryTheory.MorphismProperty.WeakAdhesiveHLR`: HLR morphism classes and adhesive HLR category classes.
- `CategoryTheory.MorphismProperty.VerticalWeakAdhesiveHLR.isPullback_of_isPushout_left`, `CategoryTheory.MorphismProperty.VerticalWeakAdhesiveHLR.isPullback_of_isPushout_right`, `CategoryTheory.MorphismProperty.VerticalWeakAdhesiveHLR.pushoutComplement_unique`, and `CategoryTheory.MorphismProperty.VerticalWeakAdhesiveHLR.isPushout_and_isPullback_of_decomposition`: bicartesianness of `M`-pushouts, `M`-pushout-pullback decomposition, and pushout-complement uniqueness in `MAdhesive` categories.
- `CategoryTheory.MorphismProperty.HorizontalWeakAdhesiveHLR.mono_desc_of_isPushout_of_isPullback`, `CategoryTheory.MorphismProperty.HorizontalWeakAdhesiveHLR.mono_pushout_desc_of_mem`: monomorphicity of the union morphism from the pushout of a pullback of two `M`-morphisms.
- `FintypeCat.hasPullbacks`, `FintypeCat.hasPushouts`, `FintypeCat.adhesive`, `FintypeCat.instAdhesiveHLR`, `FintypeCat.monomorphisms_ne_isomorphisms`: adhesiveness and non-degenerate `AdhesiveHLR` structure on `FintypeCat.{u}`.

**Literature-linked results**

- *theorem, close match* — Directional Van Kampen pushout predicates, HLR morphism classes, and adhesive HLR / M-adhesive / weak adhesive HLR category typeclasses. (8 declarations; Lack & Sobociński 2004)
- *theorem, close match* — Decomposition of full Van Kampen squares into vertical and horizontal variants, pushouts along M-morphisms being pullbacks, pushout-pullback paste decomposition, and M-closure of pushout complements. (8 declarations; Lack & Sobociński 2004)

**Sources**: [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; Lack & Sobociński 2004, *Adhesive categories*


### Categorical Envelopes, Refinements, and Nodal Decompositions

`PaperLib.CategoryTheory.MorphismProperty.Envelopes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/MorphismProperty/Envelopes.lean) · 50 public theorems · 26 definitions · 624 lines

This module develops categorical extensions and envelopes of objects relative to two morphism properties (realizing morphisms `Ω` and test morphisms `Φ`), their opposite-category duals (enrichments and refinements), inside/outside generation and morphism-separation invariance theorems, bimorphisms, and three-stage nodal decompositions `f = coim ≫ red ≫ im` into a strong epimorphism, a bimorphism, and a strong monomorphism.

**Main declarations**

- `CategoryTheory.MorphismProperty.GoesFrom`, `CategoryTheory.MorphismProperty.GoesFromObj`, `CategoryTheory.MorphismProperty.GoesTo`, `CategoryTheory.MorphismProperty.GoesToObj`: incidence predicates asserting that a morphism property emits or receives morphisms on an object property or individual object.
- `CategoryTheory.MorphismProperty.IsRelativeExtension`, `CategoryTheory.MorphismProperty.IsRelativeEnvelope`, `CategoryTheory.MorphismProperty.IsExtension`, `CategoryTheory.MorphismProperty.IsEnvelope`, `CategoryTheory.MorphismProperty.EnvelopeObj`: categorical extensions and envelopes, together with uniqueness up to unique isomorphism (`IsEnvelope.uniqueIso`).
- `CategoryTheory.MorphismProperty.GeneratesInside`, `CategoryTheory.MorphismProperty.SeparatesOutside`, `CategoryTheory.MorphismProperty.IsRightIdeal`, `CategoryTheory.MorphismProperty.IsLeftIdeal`: invariance of envelopes under inside generation along epimorphic realizing classes and automatic monomorphicity under outside separation.
- `CategoryTheory.MorphismProperty.IsEnrichment`, `CategoryTheory.MorphismProperty.IsRefinement`, `CategoryTheory.MorphismProperty.RefinementObj`: opposite-category dual theory of enrichments and refinements (`isEnrichment_iff_op`, `isRefinement_iff_op`, `IsRefinement.uniqueIso`).
- `CategoryTheory.MorphismProperty.bimorphisms`, `CategoryTheory.NodalDecomposition`, `CategoryTheory.HasNodalDecomposition`: bimorphism class and three-factor nodal decomposition `coim ≫ red ≫ im` with canonical uniqueness up to unique isomorphism (`NodalDecomposition.coimIso`, `NodalDecomposition.imIso`) and non-trivial `Fin 2` witness `nodalDecompositionFin2ZeroToOne`.

**Literature-linked results**

- *theorem, close match* — Definitions of relative extensions and envelopes, universal envelope objects, dual enrichments and refinements, and three-stage nodal morphism decompositions. (12 declarations; Borceux 1994; Adámek & Rosický 1994)
- *theorem, close match* — Characterization of objects via identity envelopes and universal existence, uniqueness, and idempotence of categorical envelopes. (7 declarations; Borceux 1994; Adámek & Rosický 1994)

**Sources**: [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*


### Coalgebra Lifting of Factorisation Systems, Abstract Paths, and Open Morphisms

`PaperLib.CategoryTheory.MorphismProperty.FactorizationSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/MorphismProperty/FactorizationSystem.lean) · 30 public theorems · 7 definitions · 554 lines

Building on the canonical unique lifting (`CategoryTheory.HasUniqueLiftingProperty`), orthogonal factorisation system (`CategoryTheory.MorphismProperty.IsOrthogonalFactorization`), and proper factorisation system (`PaperLib.CategoryTheory.MorphismProperty.IsProperFactorization`) APIs, this module develops:

- coequalizer and equalizer containment for proper factorisation systems;
- lifting orthogonal and proper factorisation systems along a comonad preserving the right class to its Eilenberg–Moore category of coalgebras;
- the categorical notions of `M`-subobject preorder, abstract paths, pathwise embeddings, open morphisms, and open pathwise-embedding spans.

**Main definitions**

- `CategoryTheory.MorphismProperty.MSubobjectLE`, `CategoryTheory.MorphismProperty.MSubobjectEquiv`, `CategoryTheory.MorphismProperty.MSubobjectSetoid`: preorder and equivalence on `M`-subobjects.
- `CategoryTheory.MorphismProperty.IsAbstractPath`: an object whose `M`-subobjects form a finite total order up to isomorphism.
- `CategoryTheory.MorphismProperty.IsPathwiseEmbedding`: a morphism preserving `M`-embeddings from abstract paths.
- `CategoryTheory.MorphismProperty.IsOpenMorphism`: a morphism having path lifting for `M`-morphisms between abstract paths.
- `CategoryTheory.Comonad.OpenPathwiseEmbeddingSpan`: existence of a span of open pathwise embeddings between cofree coalgebras.

**Main results**

- `CategoryTheory.MorphismProperty.IsProperFactorization.mem_left_of_isColimit_cofork` and `CategoryTheory.MorphismProperty.IsProperFactorization.mem_right_of_isLimit_fork`: in a proper factorisation system `(E, M)`, every coequalizer projection lies in `E` and every equalizer inclusion lies in `M`.
- `CategoryTheory.Comonad.isOrthogonalFactorization_coalgebra` and `CategoryTheory.Comonad.isProperFactorization_coalgebra`: lifting an orthogonal (resp. proper) factorisation system from `C` to `G.Coalgebra` whenever `G` preserves `M`.
- `CategoryTheory.MorphismProperty.IsOpenMorphism.comp`: composition of open morphisms in a proper factorisation system.
- `CategoryTheory.Comonad.isProperFactorization_id_coalgebra_type`: concrete witness lifting the `(epimorphisms, monomorphisms)` proper factorisation system on `Type u` to coalgebras of the identity comonad.

**Literature-linked results**

- *theorem, exact match* — Definitions of M-subobject preorders and setoids, abstract paths, pathwise embeddings, open morphisms via left-lifting against paths, and open pathwise-embedding bisimulation spans. (7 declarations; Joyal & Moerdijk 1995; Joyal, Nielsen & Winskel 1994; Freyd & Kelly 1972)
- *theorem, exact match* — Regular epi/mono inclusion into proper factorization classes, lifting of orthogonal and proper factorization systems to comonad coalgebras, and composition/symmetry of open maps and pathwise-embedding spans. (8 declarations; Joyal & Moerdijk 1995; Joyal, Nielsen & Winskel 1994; Freyd & Kelly 1972)

**Sources**: [Joyal & Moerdijk 1995](https://doi.org/10.1017/cbo9780511752483), *Algebraic Set Theory*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Joyal, Nielsen & Winskel 1994](https://doi.org/10.1016/0168-0072(94)90069-8), *A completeness theorem for open maps*; [Freyd & Kelly 1972](https://doi.org/10.1016/0022-4049(72)90001-1), *Categories of continuous functors, I*


### Finitary Adhesive HLR Categories, Effective Unions, and Finitary Restriction

`PaperLib.CategoryTheory.MorphismProperty.FinitaryAdhesive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/MorphismProperty/FinitaryAdhesive.lean) · 52 public theorems · 23 definitions · 1,137 lines

This module develops `M`-initial objects, finite coproducts, `M`-effective unions, `M`-finite objects, and the finitary restriction of high-level replacement (HLR) and `M`-adhesive categories under standard Lean axioms:

1. **`M`-initial objects, strictness, and finite coproducts (`MorphismProperty.IsMInitial`, `MorphismProperty.HasMInitial`)**: an initial object `I` whose unique morphisms `I ⟶ A` all belong to `M` is strict with respect to monomorphisms and `M`-morphisms (`IsMInitial.isIso_of_mem`, `isIso_of_mem_to_mInitial`), and in any `VerticalWeakAdhesiveHLR` (`MAdhesive`) category with an `M`-initial object, pushouts over the `M`-initial object construct disjoint binary coproducts with injections in `M` (`hasBinaryCoproducts_of_hasMInitial`, `coprod_inl_mem`, `coprod_inr_mem`, `isPullback_mInitialTo_coprod`) as well as all finite coproducts (`hasFiniteCoproducts_of_hasMInitial`).
2. **`M`-effective unions (`MorphismProperty.HasEffectiveUnions`)**: stability of `M` under the mediating morphism from the pushout of a pullback of two `M`-morphisms, satisfied by `monomorphisms C` in any `HorizontalWeakAdhesiveHLR` or `Adhesive` category and by `isomorphisms C` in any category.
3. **`M`-subobjects, `M`-finite objects, and closure properties (`MorphismProperty.MSubobject`, `MorphismProperty.IsMFinite`, `MorphismProperty.IsFinitary`)**: isomorphism classes of `M`-monomorphisms into `X`, independence of chosen representatives (`mem_arrow_mk_iff`), and closure of `IsMFinite` under isomorphisms, `M`-initial objects, `M`-subobjects, pullbacks along `M`, and pushouts along `M` in `VerticalWeakAdhesiveHLR` categories (`IsMFinite.of_isPushout`).
4. **Finitary restriction (`MorphismProperty.FinitaryRestriction`, `MorphismProperty.finitaryMorphismProperty`)**: the full subcategory of `M`-finite objects carries a canonical bijection `MSubobject (finitaryMorphismProperty M) X ≃ MSubobject M X.obj`, is unconditionally `IsFinitary`, and inherits `IsHLRClass`, `VerticalWeakAdhesiveHLR` (`MAdhesive`), `HorizontalWeakAdhesiveHLR`, `WeakAdhesiveHLR`, `HasMInitial`, `HasEffectiveUnions`, and (when `IsMFinite M` is closed under cospan limits in `C`) `AdhesiveHLR`.
5. **Finite sets (`FintypeCat.instHasMInitialMonomorphisms`, `FintypeCat.instHasEffectiveUnionsMonomorphisms`, `FintypeCat.instIsFinitaryMonomorphisms`)**: the category `FintypeCat.{u}` of finite types is finitary with `M`-initial object and effective unions for `monomorphisms FintypeCat.{u}`.

**Main declarations**

- `CategoryTheory.MorphismProperty.IsMInitial`, `CategoryTheory.MorphismProperty.HasMInitial`, `CategoryTheory.MorphismProperty.mInitial`, `CategoryTheory.MorphismProperty.mInitialTo`: `M`-initial objects and canonical morphisms.
- `CategoryTheory.MorphismProperty.IsMInitial.isIso_of_mem`, `CategoryTheory.MorphismProperty.isIso_of_mem_to_mInitial`, `CategoryTheory.MorphismProperty.hasBinaryCoproducts_of_hasMInitial`, `CategoryTheory.MorphismProperty.hasFiniteCoproducts_of_hasMInitial`, `CategoryTheory.MorphismProperty.coprod_inl_mem`, `CategoryTheory.MorphismProperty.coprod_inr_mem`, `CategoryTheory.MorphismProperty.isPullback_mInitialTo_coprod`: strictness and disjoint finite coproducts in `MAdhesive` categories with an `M`-initial object.
- `CategoryTheory.MorphismProperty.HasEffectiveUnions`: `M`-effective unions and canonical instances for `monomorphisms C` and `isomorphisms C`.
- `CategoryTheory.MorphismProperty.MSubobject`, `CategoryTheory.MorphismProperty.IsMFinite`, `CategoryTheory.MorphismProperty.IsFinitary`: `M`-subobjects, `M`-finite objects, and finitary categories, with `IsMFinite.of_mem`, `IsMFinite.of_isPullback`, and `IsMFinite.of_isPushout`.
- `CategoryTheory.MorphismProperty.FinitaryRestriction`, `CategoryTheory.MorphismProperty.finitaryMorphismProperty`, `CategoryTheory.MorphismProperty.mSubobjectFinitaryEquiv`: finitary restriction and inheritance of the adhesive HLR hierarchy.

**Literature-linked results**

- *theorem, close match* — Definitions of M-initial objects, binary coproduct cofans via pushouts over M-initial objects, M-subobjects, effective unions, and finitary M-subobject classes. (8 declarations; Lack & Sobociński 2004; Johnstone 2002)
- *theorem, exact match* — Strictness of M-initial objects, existence of finite coproducts with M-injections, and disjointness of binary coproducts in M-adhesive categories. (7 declarations; Lack & Sobociński 2004; Johnstone 2002)

**Sources**: [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; Lack & Sobociński 2004, *Adhesive categories*


### Functoriality and Categorical Transfer of Orthogonal Factorization Systems

`PaperLib.CategoryTheory.MorphismProperty.Functorial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/MorphismProperty/Functorial.lean) · 37 public theorems · 2 definitions · 754 lines

This module establishes automatic functoriality of orthogonal factorization systems on arbitrary categories (`CategoryTheory.MorphismProperty.FactorizationData.toFunctorial` and `CategoryTheory.MorphismProperty.IsOrthogonalFactorization.instHasFunctorialFactorization`) and transfers unique diagonal lifting and orthogonal factorization systems to functor categories, equivalent categories, slice categories (`Over S`), and coslice categories (`Under S`).

**Main declarations**

- `CategoryTheory.MorphismProperty.FactorizationData.mapArrow`, `CategoryTheory.MorphismProperty.FactorizationData.toFunctorial`, `CategoryTheory.MorphismProperty.IsOrthogonalFactorization.instHasFunctorialFactorization`, `CategoryTheory.MorphismProperty.FunctorialFactorizationData.mapZ_eq_mapArrow`: unique extension of any pointwise `(W₁, W₂)`-factorization choice on an orthogonal factorization system to a functorial factorization on `Arrow C`, showing that every orthogonal factorization system automatically satisfies `HasFunctorialFactorization W₁ W₂`.
- `CategoryTheory.HasUniqueLiftingProperty.functorCategory`, `CategoryTheory.MorphismProperty.IsOrthogonalFactorization.functorCategory`, `CategoryTheory.MorphismProperty.ullp_functorCategory_of_isOrthogonalFactorization`, `CategoryTheory.MorphismProperty.urlp_functorCategory_of_isOrthogonalFactorization`: cross-index pointwise criterion for unique diagonal lifting in functor categories `J ⥤ C` and the induced objectwise orthogonal factorization system `(W₁.functorCategory J, W₂.functorCategory J)`.
- `CategoryTheory.MorphismProperty.IsOrthogonalFactorization.inverseImage`, `CategoryTheory.MorphismProperty.IsOrthogonalFactorization.map`, `CategoryTheory.MorphismProperty.isOrthogonalFactorization_inverseImage_iff`, `CategoryTheory.MorphismProperty.isOrthogonalFactorization_map_iff`, `IsOrthogonalFactorization.inverseImage_left_eq_iff_inverseImage_right_eq`, `IsOrthogonalFactorization.forall_map_left_iff_forall_map_right`, `IsOrthogonalFactorization.map_left_iff_of_map_right_iff`, `IsOrthogonalFactorization.map_right_iff_of_map_left_iff`: transfer of orthogonal factorization systems along equivalences of categories via inverse image and essential arrow image, and equivalence between preserving/reflecting left classes and preserving/reflecting right classes.
- `CategoryTheory.CommSq.HasLift.under`, `CategoryTheory.HasLiftingProperty.under`, `CategoryTheory.HasUniqueLiftingProperty.over`, `CategoryTheory.HasUniqueLiftingProperty.under`, `CategoryTheory.MorphismProperty.IsStableUnderRetracts.over`, `CategoryTheory.MorphismProperty.IsStableUnderRetracts.under`, `CategoryTheory.MorphismProperty.HasFactorization.under`, `CategoryTheory.MorphismProperty.IsOrthogonalFactorization.over`, `CategoryTheory.MorphismProperty.IsOrthogonalFactorization.under`: lifting properties and induced orthogonal factorization systems on slice categories `Over S` and coslice categories `Under S`.

**Literature-linked results**

- *theorem, exact match* — Canonical arrow-category transition morphism and automatic FunctorialFactorizationData induced by unique diagonal lifting in an orthogonal factorization system. (2 declarations; Freyd & Kelly 1972; Bousfield 1977)
- *theorem, exact match* — Functoriality of orthogonal factorizations on Arrow C and preservation of unique lifting and orthogonal factorization systems under functor categories, equivalences, slices, and coslices. (11 declarations; Freyd & Kelly 1972; Bousfield 1977; Borceux 1994)

**Sources**: [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*; [Hovey 1999](https://doi.org/10.1090/surv/063), *Model Categories*; [Freyd & Kelly 1972](https://doi.org/10.1016/0022-4049(72)90001-1), *Categories of continuous functors, I*; [Bousfield 1977](https://doi.org/10.1016/0022-4049(77)90067-6), *Constructions of factorization systems in categories*


### Inclusion Systems and Inclusive Functors on Categories

`PaperLib.CategoryTheory.MorphismProperty.InclusionSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/MorphismProperty/InclusionSystem.lean) · 28 public theorems · 10 definitions · 448 lines

This module develops inclusion systems (poset-ordered `(surj, inc)`-factorizations) on arbitrary categories and inclusive functors between them under standard Lean axioms, formulated directly on `CategoryTheory.MorphismProperty` and `CategoryTheory.MorphismProperty.HasFactorization`. An inclusion system `(inc, surj)` (`MorphismProperty.IsInclusionFactorization inc surj`) refines a factorization structure by requiring the class `inc` of abstract inclusions to induce a partial order on the objects of the ambient category, so that every `(surj, inc)`-factorization (`CategoryTheory.MorphismProperty.MapFactorizationData`) is strictly unique up to equality of intermediate image objects.

**Main declarations**

- `CategoryTheory.MorphismProperty.IsInclusionFactorization`: `Prop`-valued typeclass on a pair `(inc, surj)` of morphism properties extending `HasFactorization surj inc` with multiplicativity of `inc` and `surj`, hom-thinness and object antisymmetry of `inc`, and strict uniqueness of `(surj, inc)`-factorizations.
- `CategoryTheory.MorphismProperty.IncLE`, `CategoryTheory.MorphismProperty.incPartialOrder`, `CategoryTheory.MorphismProperty.incHom`: the induced inclusion partial order on objects and unique canonical inclusion morphisms.
- `CategoryTheory.MorphismProperty.incFactorization`, `CategoryTheory.MorphismProperty.incImage`, `CategoryTheory.MorphismProperty.epiFactor`, `CategoryTheory.MorphismProperty.incFactor`, `CategoryTheory.MorphismProperty.mapFactorizationData_subsingleton`: chosen `(surj, inc)` factorization projections and strict uniqueness (`Subsingleton (MapFactorizationData surj inc f)`).
- `CategoryTheory.MorphismProperty.IsInclusionFactorization.mono_of_inc`, `CategoryTheory.MorphismProperty.IsInclusionFactorization.inc_of_comp_inc`, `CategoryTheory.MorphismProperty.IsInclusionFactorization.eq_of_inc_of_surj`, `CategoryTheory.MorphismProperty.IsInclusionFactorization.diagonal_fill`: monicity and right-factor cancellation of abstract inclusions, equality intersection `inc ⊓ surj`, and unique diagonal lifting.
- `CategoryTheory.MorphismProperty.IsInclusiveFunctor`: functors mapping abstract inclusions to abstract inclusions, closed under identities and composition.
- `CategoryTheory.MorphismProperty.trivialInc` and `CategoryTheory.MorphismProperty.instIsInclusionFactorizationTrivialIncTop`: the canonical trivial inclusion system `(trivialInc C, ⊤)` on any category `C`.

**Literature-linked results**

- *theorem, exact match* — Definitions of inclusion systems, the object partial order induced by inclusions, canonical epi/inclusion factors and images, and inclusive functors. (10 declarations; Căzănescu & Roşu 1997)
- *theorem, exact match* — Antisymmetry of the inclusion order, strict uniqueness of inclusion factorizations, monomorphicity and right-cancellation of inclusions, unique diagonal fill-in, and order preservation by inclusive functors. (8 declarations; Căzănescu & Roşu 1997)

**Sources**: [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*; [Căzănescu & Roşu 1997](https://doi.org/10.1017/s0960129596002253), *Weak inclusion systems*


### Orthogonal Factorization Systems on Categories

`PaperLib.CategoryTheory.MorphismProperty.OrthogonalFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/MorphismProperty/OrthogonalFactorization.lean) · 64 public theorems · 4 definitions · 888 lines

This module develops orthogonal factorization systems on arbitrary categories in terms of unique diagonal lifting (`CategoryTheory.HasUniqueLiftingProperty`), unique left and right lifting classes (`CategoryTheory.MorphismProperty.ullp` and `CategoryTheory.MorphismProperty.urlp`), and weak factorization systems (`CategoryTheory.MorphismProperty.IsWeakFactorizationSystem`).

**Main declarations**

- `CategoryTheory.MorphismProperty.IsOrthogonalFactorization`, `CategoryTheory.MorphismProperty.isOrthogonalFactorization_iff`, `CategoryTheory.MorphismProperty.isOrthogonalFactorization_iff_ullp_urlp`, `CategoryTheory.MorphismProperty.IsOrthogonalFactorization.mk'`, `CategoryTheory.MorphismProperty.IsOrthogonalFactorization.mk_of_ullp_urlp`: orthogonal factorization systems on arbitrary categories, characterized equivalently via arrow retract stability and unique diagonal lifting or via Galois saturation (`W₂.ullp = W₁` and `W₁.urlp = W₂`) together with `HasFactorization W₁ W₂`.
- `CategoryTheory.MorphismProperty.ullp_eq_of_isOrthogonalFactorization`, `CategoryTheory.MorphismProperty.urlp_eq_of_isOrthogonalFactorization`, `CategoryTheory.MorphismProperty.inf_eq_isomorphisms_of_isOrthogonalFactorization`, `CategoryTheory.MorphismProperty.IsOrthogonalFactorization.hasOfPrecompProperty_left`, `CategoryTheory.MorphismProperty.IsOrthogonalFactorization.hasOfPostcompProperty_right`: Galois fixed-point identities, diagonal intersection `W₁ ⊓ W₂ = isomorphisms C`, and stability of `W₁` and `W₂` under retracts, composition, isomorphisms, (co)base change, (co)products, and one-sided cancellation.
- `CategoryTheory.MorphismProperty.IsOrthogonalFactorization.of_isomorphisms_le`, `CategoryTheory.MorphismProperty.IsOrthogonalFactorization.of_isMultiplicative`, `CategoryTheory.MorphismProperty.IsOrthogonalFactorization.left_le_iff_right_le`, `CategoryTheory.MorphismProperty.IsOrthogonalFactorization.left_eq_iff_right_eq`, `CategoryTheory.MorphismProperty.IsOrthogonalFactorization.op`, `CategoryTheory.MorphismProperty.IsOrthogonalFactorization.unop`, `CategoryTheory.MorphismProperty.isOrthogonalFactorization_op_iff`: automatic retract closure from composition closure and isomorphism containment (Freyd–Kelly theorem), mutual determination of left and right classes, and opposite-category duality.
- `CategoryTheory.MorphismProperty.factorizationUniqueIso`, `CategoryTheory.MorphismProperty.existsUnique_hom_of_mapFactorizationData`, `CategoryTheory.MorphismProperty.factorizationUniqueIso_refl`, `CategoryTheory.MorphismProperty.factorizationUniqueIso_trans`: canonical unique commuting isomorphism between any two `(W₁, W₂)`-factorizations of a morphism, together with reflexivity, symmetry, and transitivity coherence laws.
- `CategoryTheory.MorphismProperty.instIsOrthogonalFactorizationIsomorphismsTop`, `CategoryTheory.MorphismProperty.instIsOrthogonalFactorizationTopIsomorphisms`, `CategoryTheory.MorphismProperty.instIsOrthogonalFactorizationEpimorphismsMonomorphismsType`, `CategoryTheory.MorphismProperty.exists_nontrivial_isOrthogonalFactorization`, `CategoryTheory.MorphismProperty.exists_not_isOrthogonalFactorization`: canonical trivial orthogonal factorization systems on any category and the non-trivial epimorphism–monomorphism orthogonal factorization system on `Type u`, together with non-vacuity and non-degeneracy witnesses.

**Literature-linked results**

- *theorem, exact match* — Typeclass for orthogonal factorization systems and canonical unique isomorphism between any two (L, R)-factorizations of the same morphism. (2 declarations; Freyd & Kelly 1972; Bousfield 1977; Borceux 1994)
- *theorem, exact match* — Orthogonality saturation, coincidence of weak and unique lifting classes, intersection equal to isomorphisms, stability under retracts, (co)base change, and (co)products, and left/right cancellation properties. (11 declarations; Freyd & Kelly 1972; Bousfield 1977; Borceux 1994)

**Sources**: [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*; Riehl 2017, *Category theory in context*; [Freyd & Kelly 1972](https://doi.org/10.1016/0022-4049(72)90001-1), *Categories of continuous functors, I*; [Bousfield 1977](https://doi.org/10.1016/0022-4049(77)90067-6), *Constructions of factorization systems in categories*


### Strong Epimorphism–Monomorphism Orthogonal Factorization Systems

`PaperLib.CategoryTheory.MorphismProperty.RegularFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/MorphismProperty/RegularFactorization.lean) · 65 public theorems · 2 definitions · 736 lines

This module establishes the orthogonal factorization systems arising from strong epimorphisms, strong monomorphisms, epimorphisms, monomorphisms, regular epimorphisms, and regular monomorphisms, together with their characterizations and canonical specializations to regular categories, abelian categories, categories with subobject classifiers, and thin categories.

**Main declarations**

- `CategoryTheory.StrongEpiCategory.strongMonoCategory`, `CategoryTheory.StrongMonoCategory.strongEpiCategory`, `CategoryTheory.strongEpiCategory_iff_strongMonoCategory`, `CategoryTheory.instStrongEpiCategoryOfIsRegularMonoCategory`, `CategoryTheory.instStrongMonoCategoryOfIsRegularEpiCategory`, `CategoryTheory.strongEpiCategory_of_hasSubobjectClassifier`, `CategoryTheory.strongEpi_iff_isRegularEpi`, `CategoryTheory.strongEpiCategory_iff_isRegularEpiCategory`, `CategoryTheory.strongEpiCategory_of_balanced`, `CategoryTheory.strongEpiCategory_iff_balanced`: equivalence of `StrongEpiCategory` and `StrongMonoCategory` on any category, automatic strongness of epimorphisms in regular-monomorphism and subobject-classifier categories, coincidence of strong and regular epimorphisms in regular categories, and equivalence with `Balanced` under strong epi–mono factorizations.
- `MorphismProperty.instIsOrthogonalFactorizationStrongEpimorphismsMonomorphisms`, `MorphismProperty.isOrthogonalFactorization_strongEpimorphisms_monomorphisms_iff`, `MorphismProperty.instIsOrthogonalFactorizationEpimorphismsStrongMonomorphisms`, `MorphismProperty.isOrthogonalFactorization_epimorphisms_strongMonomorphisms_iff`, `MorphismProperty.isOrthogonalFactorization_epimorphisms_strongMonomorphisms_of_op`, `MorphismProperty.instIsOrthogonalFactorizationEpimorphismsMonomorphisms`, `MorphismProperty.isOrthogonalFactorization_epimorphisms_monomorphisms_iff`, `MorphismProperty.isOrthogonalFactorization_epimorphisms_monomorphisms_iff_op`, `MorphismProperty.isOrthogonalFactorization_epimorphisms_monomorphisms_iff_balanced`: the `(strongEpimorphisms C, monomorphisms C)`, `(epimorphisms C, strongMonomorphisms C)`, and `(epimorphisms C, monomorphisms C)` orthogonal factorization systems and their exact necessary-and-sufficient characterizations.
- `MorphismProperty.imageMapFactorizationData`, `MorphismProperty.factorizationUniqueIso_strongEpiMono_eq_isoExt`, `MorphismProperty.factorizationUniqueIso_imageMapFactorizationData_eq_isoStrongEpiMono`, `MorphismProperty.factorizationUniqueIso_abelian_coimage_image`: canonical agreement between `factorizationUniqueIso` and categorical image comparison isomorphisms (`Limits.IsImage.isoExt`, `Limits.image.isoStrongEpiMono`, and `Abelian.coimageIsoImage`).
- `MorphismProperty.isOrthogonalFactorization_strongEpimorphisms_monomorphisms_of_regular`, `MorphismProperty.instIsOrthogonalFactorizationRegularEpiMonomorphisms`, `MorphismProperty.isOrthogonalFactorization_epimorphisms_monomorphisms_iff_isRegularEpiCategory`, `MorphismProperty.isOrthogonalFactorization_strongEpimorphisms_monomorphisms_of_abelian`, `MorphismProperty.isOrthogonalFactorization_epimorphisms_monomorphisms_of_abelian`, `MorphismProperty.isOrthogonalFactorization_epimorphisms_strongMonomorphisms_of_abelian`, `MorphismProperty.isOrthogonalFactorization_regularEpi_regularMono_of_abelian`, `MorphismProperty.isOrthogonalFactorization_epimorphisms_monomorphisms_of_isRegularMonoCategory`, `MorphismProperty.isOrthogonalFactorization_epimorphisms_regularMono_of_isRegularMonoCategory`, `MorphismProperty.isOrthogonalFactorization_epimorphisms_monomorphisms_of_hasSubobjectClassifier`, `MorphismProperty.isOrthogonalFactorization_epimorphisms_monomorphisms_of_regular_of_classifier`: specializations to regular categories, abelian categories, regular-monomorphism categories, and categories with subobject classifiers (including elementary toposes).
- `MorphismProperty.hasStrongEpiMonoFactorisations_of_isThin`, `MorphismProperty.isOrthogonalFactorization_strongEpimorphisms_monomorphisms_fin2`, `MorphismProperty.isOrthogonalFactorization_epimorphisms_strongMonomorphisms_fin2`, `MorphismProperty.not_isOrthogonalFactorization_epimorphisms_monomorphisms_fin2`, `MorphismProperty.exists_epi_and_mono_not_isIso_fin2`: thin-category factorizations and concrete `[Nontrivial]` walking-arrow (`Fin 2`) witnesses separating `strongEpimorphisms` from `epimorphisms` and `strongMonomorphisms` from `monomorphisms` while refuting `(epimorphisms (Fin 2), monomorphisms (Fin 2))` orthogonality.

**Literature-linked results**

- *theorem, exact match* — Canonical StrongEpi-Mono factorization data induced on categories with categorical images and strong-epi-mono factorizations. (1 declaration; Borceux 1994; Freyd & Kelly 1972)
- *theorem, exact match* — Coincidence of strong and regular epimorphisms under images and equalizers, StrongEpi-Mono and Epi-StrongMono orthogonal factorization theorems, and equivalence between Epi-Mono orthogonality and balancedness. (10 declarations; Borceux 1994; Johnstone 2002; Freyd & Kelly 1972)

**Sources**: [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Freyd & Kelly 1972](https://doi.org/10.1016/0022-4049(72)90001-1), *Categories of continuous functors, I*


### Strict Factorization Systems on Categories

`PaperLib.CategoryTheory.MorphismProperty.StrictFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/MorphismProperty/StrictFactorization.lean) · 13 public theorems · 8 definitions · 364 lines

This module develops strict factorization systems `(E, M)` on arbitrary categories in the sense of Grandis and Tholen (2006), where `E` and `M` are wide subcategories (`IsMultiplicative`) and every morphism `f : X ⟶ Y` admits a strictly unique decomposition `f = e ≫ m` with `e ∈ E` and `m ∈ M` (unique on the nose in the intermediate object and factor morphisms, not merely up to isomorphism):

1. **Strict factorization data and `IsStrictFactorization` (`StrictFactorizationStruct`, `IsStrictFactorization`)**: packages decompositions `X -e-> mid -m-> Y` with `E e`, `M m`, and `e ≫ m = f`, defines `IsStrictFactorization E M` via multiplicativity together with `Nonempty` and `Subsingleton` on `StrictFactorizationStruct E M f` for every morphism `f`, and provides canonical extraction operations `factorMid`, `factorLeft`, and `factorRight`.
2. **Structural properties and dualities (`eq_eqToHom_of_mem_both`, `IsStrictFactorization.op`, `isStrictFactorization_op_iff`)**: proves that the intersection `E ⊓ M` consists strictly of `eqToHom` endomorphisms (so `E` and `M` contain no non-identity common automorphisms) and establishes opposite-category duality `IsStrictFactorization E M ↔ IsStrictFactorization M.op E.op`.
3. **Cartesian product model and separation from orthogonal factorization systems (`prodLeftId`, `prodRightId`, `instIsStrictFactorizationProd`, `exists_orthogonal_not_strict`)**: constructs the canonical nontrivial strict factorization system on `A × B` decomposing `(f, g) : (a₁, b₁) ⟶ (a₂, b₂)` through `(a₂, b₁)` as `(f, 𝟙 b₁) ≫ (𝟙 a₂, g)`, and proves that `(isomorphisms (Type 0), ⊤)` separates orthogonal from strict factorization systems via `Equiv.swap false true` on `Bool`.

**Main declarations**

- `CategoryTheory.MorphismProperty.StrictFactorizationStruct`, `CategoryTheory.MorphismProperty.IsStrictFactorization`, `CategoryTheory.MorphismProperty.isStrictFactorization_iff`: strict factorization systems.
- `CategoryTheory.MorphismProperty.factorMid`, `CategoryTheory.MorphismProperty.factorLeft`, `CategoryTheory.MorphismProperty.factorRight`: canonical object and factor morphisms of a strict factorization system.
- `CategoryTheory.MorphismProperty.IsStrictFactorization.eq_eqToHom_of_mem_both`, `CategoryTheory.MorphismProperty.isStrictFactorization_op_iff`: triviality of `E ⊓ M` and opposite duality.
- `CategoryTheory.MorphismProperty.prodLeftId`, `CategoryTheory.MorphismProperty.prodRightId`, `CategoryTheory.MorphismProperty.instIsStrictFactorizationProd`, `CategoryTheory.MorphismProperty.exists_nontrivial_isStrictFactorization`, `CategoryTheory.MorphismProperty.exists_orthogonal_not_strict`: product-category strict factorization system and separation from orthogonal factorization systems.

**Literature-linked results**

- *theorem, exact match* — Definitions of strict factorization structures, the IsStrictFactorization class, canonical factor extraction, and product-graph strict factorization classes on X × Y. (8 declarations; Grandis & Tholen 2006)
- *theorem, exact match* — Identity intersection E ∩ M = Id up to eqToHom, opposite-category duality of strict factorizations, non-trivial Cartesian product witness, and separation from general orthogonal factorization systems. (6 declarations; Grandis & Tholen 2006)

**Sources**: [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*; [Grandis & Tholen 2006](https://openalex.org/W7021238425), *Natural weak factorization systems*


### Strong Epimorphism and Strong Monomorphism Properties

`PaperLib.CategoryTheory.MorphismProperty.StrongEpiMono` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/MorphismProperty/StrongEpiMono.lean) · 79 public theorems · 5 definitions · 844 lines

This module bridges categorical strong epimorphisms (`CategoryTheory.StrongEpi`) and strong monomorphisms (`CategoryTheory.StrongMono`) with unique diagonal lifting (`CategoryTheory.HasUniqueLiftingProperty`) and packages them as canonical morphism properties `CategoryTheory.MorphismProperty.strongEpimorphisms` and `CategoryTheory.MorphismProperty.strongMonomorphisms`.

**Main declarations**

- `HasUniqueLiftingProperty.of_strongEpi_of_mono`, `HasUniqueLiftingProperty.of_epi_of_strongMono`, `CategoryTheory.strongEpi_iff_epi_and_llp`, `CategoryTheory.strongEpi_iff_epi_and_ullp`, `CategoryTheory.strongMono_iff_mono_and_rlp`, `CategoryTheory.strongMono_iff_mono_and_urlp`: unique diagonal lifting for strong epimorphisms against monomorphisms and for epimorphisms against strong monomorphisms, together with exact lifting-class characterizations.
- `StrongEpi.op`, `StrongMono.op`, `StrongEpi.unop`, `StrongMono.unop`, `CategoryTheory.strongEpi_op_iff`, `CategoryTheory.strongMono_op_iff`, `CategoryTheory.strongEpi_unop_iff`, `CategoryTheory.strongMono_unop_iff`, `CategoryTheory.RetractArrow.strongEpi`, `CategoryTheory.RetractArrow.strongMono`, `CategoryTheory.IsPushout.strongEpi`, `CategoryTheory.IsPullback.strongMono`: opposite-category duality between strong epimorphisms and strong monomorphisms and closure under arrow retracts, pushouts, and pullbacks.
- `MorphismProperty.strongEpimorphisms`, `MorphismProperty.strongMonomorphisms`, `MorphismProperty.ullp_monomorphisms`, `MorphismProperty.urlp_epimorphisms`, `MorphismProperty.strongEpimorphisms_eq_inf_ullp`, `MorphismProperty.strongMonomorphisms_eq_inf_urlp`, `MorphismProperty.strongEpimorphisms_inf_monomorphisms`, `MorphismProperty.epimorphisms_inf_strongMonomorphisms`, `MorphismProperty.strongEpimorphisms_op`, `MorphismProperty.strongMonomorphisms_op`: morphism properties of strong epimorphisms and strong monomorphisms, intersection and opposite-duality identities, and multiplicative, retract, cancellation, and (co)limit stability instances.
- `MorphismProperty.mapFactorizationDataStrongEpiMonoEquiv`, `MorphismProperty.instHasFactorizationStrongEpimorphismsMonomorphisms`, `MorphismProperty.hasStrongEpiMonoFactorisations_iff_hasFactorization`, `MorphismProperty.instHasFactorizationEpimorphismsMonomorphismsOfStrongEpiCategory`, `MorphismProperty.strongEpimorphisms_eq_ullp_monomorphisms_of_hasFactorization`, `MorphismProperty.monomorphisms_eq_urlp_strongEpimorphisms_of_hasFactorization`: bridge between `Limits.HasStrongEpiMonoFactorisations` and `MorphismProperty.HasFactorization`, together with Galois saturation under factorizability.

**Literature-linked results**

- *theorem, exact match* — MorphismProperty predicates for strong epimorphisms and strong monomorphisms and equivalence with StrongEpiMonoFactorization data. (3 declarations; Borceux 1994; Freyd & Kelly 1972)
- *theorem, exact match* — Lattice equations StrongEpi = Epi ⊓ ullp(Mono) and StrongMono = Mono ⊓ urlp(Epi), opposite duality, and stability under arrow retracts, pushouts, and pullbacks. (11 declarations; Borceux 1994; Freyd & Kelly 1972)

**Sources**: [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; Riehl 2017, *Category theory in context*; [Freyd & Kelly 1972](https://doi.org/10.1016/0022-4049(72)90001-1), *Categories of continuous functors, I*


### Unique Diagonal Lifting and Unique Lifting Classes

`PaperLib.CategoryTheory.MorphismProperty.UniqueLifting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/MorphismProperty/UniqueLifting.lean) · 81 public theorems · 5 definitions · 969 lines

This module develops the unique diagonal lifting property (`CategoryTheory.HasUniqueLiftingProperty`) for pairs of morphisms in an arbitrary category, together with the induced unique left and right lifting operators (`CategoryTheory.MorphismProperty.ullp` and `CategoryTheory.MorphismProperty.urlp`) on morphism properties.

**Main declarations**

- `CategoryTheory.HasUniqueLiftingProperty`, `CategoryTheory.hasUniqueLiftingProperty_iff`, `CategoryTheory.Arrow.hasUniqueLiftingProperty_iff`: unique diagonal lifting property for a pair of morphisms, characterized both by unique fillers of commutative squares and by unique lift structures in the arrow category.
- `HasUniqueLiftingProperty.of_epi`, `HasUniqueLiftingProperty.of_mono`, `HasUniqueLiftingProperty.of_left_iso`, `HasUniqueLiftingProperty.of_right_iso`, `HasUniqueLiftingProperty.of_comp_left`, `HasUniqueLiftingProperty.of_comp_right`, `HasUniqueLiftingProperty.of_precomp`, `HasUniqueLiftingProperty.of_postcomp`, `HasUniqueLiftingProperty.op`, `HasUniqueLiftingProperty.unop`, `HasUniqueLiftingProperty.of_retract`, `CategoryTheory.IsPushout.hasUniqueLiftingProperty`, `CategoryTheory.IsPullback.hasUniqueLiftingProperty`, `CategoryTheory.Adjunction.hasUniqueLiftingProperty_iff`, `CategoryTheory.Functor.hasUniqueLiftingProperty_iff_of_isEquivalence`, `CategoryTheory.hasUniqueLiftingProperty_self_iff`: closure of unique diagonal lifting under epimorphisms/monomorphisms, isomorphisms, composition, cancellation, opposite categories, arrow retracts, pushouts/pullbacks, coproducts/products, adjunctions, equivalences, and self-orthogonality.
- `MorphismProperty.ullp`, `MorphismProperty.urlp`, `MorphismProperty.le_ullp_iff_le_urlp`, `MorphismProperty.gc_ullp_urlp`, `MorphismProperty.ullp_eq_llp_of_le_monomorphisms`, `MorphismProperty.urlp_eq_rlp_of_le_epimorphisms`, `MorphismProperty.ullp_hasOfPrecompProperty`, `MorphismProperty.urlp_hasOfPostcompProperty`, `CategoryTheory.Adjunction.urlp_strictMap`, `CategoryTheory.Adjunction.ullp_strictMap`, `CategoryTheory.Adjunction.urlp_map`, `CategoryTheory.Adjunction.ullp_map`: unique left and right lifting morphism properties, their Galois connection, stability under retracts, composition, (co)base change, (co)products, and one-sided cancellation, self-intersection with isomorphisms, and transfer along adjunctions and equivalences.

**Literature-linked results**

- *theorem, exact match* — Unique diagonal lifting relation i ⊥! p and left/right unique-orthogonality operators ullp and urlp on morphism classes. (3 declarations; Freyd & Kelly 1972; Quillen 1967; Bousfield 1977)
- *theorem, exact match* — Upgrade of weak lifting to unique lifting along epimorphisms or monomorphisms, opposite duality, stability under retracts/pushouts/pullbacks, adjunction transpose equivalence, and antitone Galois connection between ullp and urlp. (10 declarations; Freyd & Kelly 1972; Bousfield 1977; Borceux 1994)

**Sources**: [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Hovey 1999](https://doi.org/10.1090/surv/063), *Model Categories*; Riehl 2017, *Category theory in context*; [Freyd & Kelly 1972](https://doi.org/10.1016/0022-4049(72)90001-1), *Categories of continuous functors, I*; [Quillen 1967](https://doi.org/10.1007/bfb0097438), *Homotopical Algebra*; [Bousfield 1977](https://doi.org/10.1016/0022-4049(77)90067-6), *Constructions of factorization systems in categories*


