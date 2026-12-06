# Enriched

Area `PaperLib.CategoryTheory.Enriched` of DeepMind's PaperLib: 26 modules, 1,407 public theorems, 523 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BaseChange` | 52 | Enriched Change of Base, Homotopy Category Functor, and Homotopy Isofibrations |
| `BooleanDistributor` | 72 | Boolean Distributors Between Preorders |
| `Chu/Basic` | 67 | The Chu Construction, Affine Categories, and Strict Embeddings |
| `Chu/Generalised` | 47 | Generalised Chu Categories over Endofunctors |
| `Chu/Grothendieck` | 25 | Antiparallel and Reverse Grothendieck Constructions for Chu Categories |
| `ChuContextBridge` | 76 | Interoperability Between Barr's Chu Spaces, Clarified Formal Contexts, and Lattice Adjoints |
| `ConicalLimit` | 52 | Enriched Monomorphisms, Epimorphisms, Conical Limits, and Conical Pullbacks |
| `EnrichedCatLimits` | 71 | Morphism Properties, Limits, and Colimits of Enriched Categories |
| `FunctorObj` | 63 | The Enriched End of Natural Transformations and Enriched Functor Categories |
| `LocallyOrdered` | 49 | Locally Ordered Categories and Lax, Oplax, and Strict Functors |
| `LocallyPreordered` | 44 | Locally Preordered Categories, Strict 2-Categories, and Smash Composition |
| `Monad/Basic` | 76 | Enriched Natural Transformations, Enriched Adjunctions, and Enriched Monads |
| `MonadBaseChange` | 4 | Commutative Strong Monad Base Change and Enriched Self-Monoidal Categories |
| `Monoidal` | 8 | Enriched Monoidal and Symmetric Monoidal Categories |
| `MonoidalBaseChange` | 9 | Symmetric Monoidal Change of Base for Enriched Categories |
| `Poset/Basic` | 96 | Poset-Enriched Category Bases: Enriching Posets, Complete Lattices, and Canonical Examples |
| `Poset/Category` | 104 | Poset-Enriched Categories, Functor Categories, and the Yoneda Embedding |
| `Poset/Specializations` | 60 | Poset-Enriched Specializations: Preorders, Lawvere Metrics, Ultrametrics, and Extended Groups |
| `QuantaleCocomplete` | 68 | Cocomplete Quantale-Enriched Categories, Continuity, Adjoint Functor Theorem, and Isbell |
| `QuantaleEnriched` | 75 | Quantale-Enriched Categories, Presheaves, Kock–Zöberlein Monad, and Isbell Adjunction |
| `QuantaleModule` | 44 | Equational Presentation of Cocomplete Quantale-Enriched Categories |
| `Quantaloid/LocallyPosetal` | 17 | Locally Posetal 2-Categories, Poset-Lax Functors, and 2-Meet-Semilattices |
| `Quantaloid/PowerSet` | 42 | The Power-Set Quantaloid (Free Quantaloid) of a Category |
| `Representable` | 97 | Well-Pointed Monoidal Bases, Enriched Representable Functors, and Faithful Enriched Functors |
| `TensorCotensor` | 58 | Enriched Tensors, Cotensors, and Closure Properties of Enriched Monos and Epis |
| `Tensored` | 31 | Global Enriched Tensoring and Cotensoring Structures |

### Enriched Change of Base, Homotopy Category Functor, and Homotopy Isofibrations

`PaperLib.CategoryTheory.Enriched.BaseChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Enriched/BaseChange.lean) · 52 public theorems · 21 definitions · 869 lines

Building on `PaperLib.CategoryTheory.Enriched.EnrichedCatLimits`, this module develops change of base and homotopy-category morphism properties along a lax monoidal functor $L : \mathcal{V} \to \mathcal{W}$:

1. **Change of Base and Homotopy Category Functor**: Transport of enriched functors (`CategoryTheory.EnrichedFunctor.transport`), the change-of-base functor `CategoryTheory.EnrichedCat.changeOfBase`, the underlying-category functor `CategoryTheory.EnrichedCat.forgetEnrichmentFunctor`, their composite `CategoryTheory.EnrichedCat.hoCat`, and the hom-set equivalence `CategoryTheory.EnrichedCat.hoCatHomEquiv`.
2. **Local Inversion and Finite Product Preservation**: Full faithfulness of `((hoCat L).map p).toFunctor` when `p` is locally in a class inverted by `L` (`CategoryTheory.EnrichedCat.hoCatMapFullyFaithfulOfIsLocallyIn`), and preservation of terminal and binary product $\mathcal{V}$-categories up to categorical equivalence (`CategoryTheory.EnrichedCat.hoCatTerminalEquiv`, `CategoryTheory.EnrichedCat.hoCatProdEquiv`).
3. **Isofibrations, Essential Surjections, and Base-Change Stability**: Morphism properties `CategoryTheory.Cat.isIsofibration` and `CategoryTheory.Cat.isEssSurj` on `CategoryTheory.Cat`, their inverse images `CategoryTheory.EnrichedCat.isHoEssSurj` and `CategoryTheory.EnrichedCat.isHoIsofibration` on `CategoryTheory.EnrichedCat` with closure, cancellation, and separation witnesses, and pullback stability of `isHoIsofibration` when `L` preserves pullbacks (`CategoryTheory.EnrichedCat.instIsStableUnderBaseChangeIsHoIsofibration`).

**Main declarations**

- `CategoryTheory.EnrichedFunctor.transport`, `CategoryTheory.EnrichedCat.changeOfBase`, `CategoryTheory.EnrichedCat.forgetEnrichmentFunctor`, `CategoryTheory.EnrichedCat.hoCat`, `CategoryTheory.EnrichedCat.hoCatHomEquiv`
- `CategoryTheory.EnrichedCat.hoCatMapFullyFaithfulOfIsLocallyIn`, `CategoryTheory.EnrichedCat.hoCatTerminalEquiv`, `CategoryTheory.EnrichedCat.hoCatProdEquiv`
- `CategoryTheory.Cat.isIsofibration`, `CategoryTheory.Cat.isEssSurj`, `CategoryTheory.EnrichedCat.isHoEssSurj`, `CategoryTheory.EnrichedCat.isHoIsofibration`, `CategoryTheory.EnrichedCat.hoCatPullbackHomLift`, `CategoryTheory.EnrichedCat.isHoIsofibration_pullbackFst`, `CategoryTheory.EnrichedCat.instIsStableUnderBaseChangeIsHoIsofibration`

**Sources**: [Kelly 1982](https://openalex.org/W1507692549), *Basic Concepts of Enriched Category Theory*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Eilenberg & Kelly 1966](https://doi.org/10.1007/978-3-642-99902-4_22), *Closed categories*; [Verity 2011](https://openalex.org/W2344528088), *Enriched Categories, Internal Categories and Change of Base*; [Cruttwell & Shulman 2010](https://doi.org/10.70930/tac/mxocppsl), *A unified framework for generalized multicategories*


### Boolean Distributors Between Preorders

`PaperLib.CategoryTheory.Enriched.BooleanDistributor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Enriched/BooleanDistributor.lean) · 72 public theorems · 20 definitions · 977 lines

A *Boolean distributor* (also called a monotone relation, weakening relation, or profunctor enriched over the two-element truth-value quantale $\mathbf{2} = \{\bot < \top\}$) from a preorder $P$ to a preorder $Q$ is a relation $d : P \to Q \to \mathrm{Prop}$ that is contravariant (downward-closed) in $P$ and covariant (upward-closed) in $Q$: whenever $p_1 \le p_2$ in $P$, $q_1 \le q_2$ in $Q$, and $d(p_2, q_1)$ holds, $d(p_1, q_2)$ also holds.

**Main definitions**

- `Preord.Distributor`, `Preord.Distributor.of`, `Preord.Distributor.Hom`, `Preord.Distributor.instCategory`: category of preorders and Boolean distributors.
- `Preord.Distributor.instCompleteLattice`, `Preord.Distributor.instLocallyPreordered`, `Preord.Distributor.homOrderIsoOrderHomBool`, `Preord.Distributor.homOrderIsoLowerSet`: complete-lattice enrichment and monotone-map / lower-set order characterizations.
- `Preord.Distributor.unitObj`, `Preord.Distributor.principalUpper`, `Preord.Distributor.principalLower`: unit object and principal upper/lower distributors.
- `Preord.Distributor.instMonoidalCategory`, `Preord.Distributor.instBraidedCategory`, `Preord.Distributor.instSymmetricCategory`, `Preord.Distributor.dualObj`, `Preord.Distributor.coeval`, `Preord.Distributor.eval`, `Preord.Distributor.instExactPairingDualObj`, `Preord.Distributor.instRigidCategory`: symmetric monoidal and compact closed rigid structure.
- `Preord.Distributor.opHom`, `Preord.Distributor.transpose`, `Preord.Distributor.transposeOrderIso`, `Preord.Distributor.covecOfVec`, `Preord.Distributor.rankOneCovec`: contravariant mate, curried transpose, and outer products.
- `Preord.Distributor.DiscretePreord`, `Preord.Distributor.relCatToDistributor`: full and faithful embedding of `RelCat` via discrete preorders.

**Main results**

- `Preord.Distributor.iSup_comp`, `Preord.Distributor.comp_iSup`, `Preord.Distributor.bot_comp`, `Preord.Distributor.comp_bot`: quantale bilinearity of relational composition over joins.
- `Preord.Distributor.isSeparator_unitObj`, `Preord.Distributor.isCoseparator_unitObj`: the singleton preorder `unitObj` is both a separator and a coseparator.
- `Preord.Distributor.transpose_comp_left`, `Preord.Distributor.transpose_comp_right`, `Preord.Distributor.transpose_comp_rankOneCovec`, `Preord.Distributor.eq_iSup_rankOneCovec`: compact-closed sliding laws, pairing formula, and canonical rank-one join decomposition.
- `Preord.Distributor.instFullRelCatToDistributor`, `Preord.Distributor.instFaithfulRelCatToDistributor`, `Preord.Distributor.id_nat_rel_zero_one_and_ne`: fullness, faithfulness, and non-discrete witness.

**Sources**: [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Bénabou 2000](https://openalex.org/W2739617554), *Distributors at Work*; [Stubbe 2005](https://doi.org/10.70930/tac/3d34lf7w), *Categorical structures enriched in a quantaloid: categories, distributors and functors*


### The Chu Construction, Affine Categories, and Strict Embeddings

`PaperLib.CategoryTheory.Enriched.Chu.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Enriched/Chu/Basic.lean) · 67 public theorems · 30 definitions · 1,085 lines

This module defines the Chu category `PaperLib.CategoryTheory.Chu C γ` over a category `C` with chosen finite products (`CartesianMonoidalCategory C`) and a dualising object `γ : C`, together with:

- Separability, extensionality, biextensionality, normality, and Boolean Chu spaces in `PaperLib.CategoryTheory.Chu (Type u) X`.
- The affine category `PaperLib.CategoryTheory.Aff C γ` over an arbitrary category `C` and `γ : C`.
- Categorical embeddings (`PaperLib.CategoryTheory.Functor.IsEmbedding`), full embeddings / representations (`PaperLib.CategoryTheory.Functor.IsRepresentation`), and arrow-injectivity (`PaperLib.CategoryTheory.Functor.IsInjectiveOnArrows`).
- The local Chu functor `PaperLib.CategoryTheory.Chu.localFunctor C : C ⥤ Cat` and its full-embedding preservation on monomorphisms.
- The strict Chu representation `PaperLib.CategoryTheory.Chu.cccRepr C γ : C ⥤ Chu C γ` of a cartesian closed category.
- The global Chu functor `PaperLib.CategoryTheory.Chu.globalFunctor` on pointed cartesian closed categories (`PaperLib.CategoryTheory.PointedCCCat`) with product-preserving functors.
- Strict Chu representations of `MonoOver γ` (`PaperLib.CategoryTheory.Chu.subRepr`) and `Aff (Type u) X` (`PaperLib.CategoryTheory.Chu.affRepr`).

**Main declarations**

- `PaperLib.CategoryTheory.Functor.IsEmbedding`, `PaperLib.CategoryTheory.Functor.IsRepresentation`, `PaperLib.CategoryTheory.Functor.IsInjectiveOnArrows`
- `PaperLib.CategoryTheory.Chu`, `PaperLib.CategoryTheory.Chu.Hom`, `PaperLib.CategoryTheory.Chu.instCategory`
- `PaperLib.CategoryTheory.Chu.IsSeparable`, `PaperLib.CategoryTheory.Chu.IsExtensional`, `PaperLib.CategoryTheory.Chu.IsBiextensional`, `PaperLib.CategoryTheory.Chu.IsNormal`, `PaperLib.CategoryTheory.Chu.IsBoolean`
- `PaperLib.CategoryTheory.Aff`, `PaperLib.CategoryTheory.Aff.Hom`, `PaperLib.CategoryTheory.Aff.instCategory`
- `PaperLib.CategoryTheory.Chu.mapTarget`, `PaperLib.CategoryTheory.Chu.localFunctor`, `PaperLib.CategoryTheory.Chu.isRepresentation_mapTarget_of_mono`
- `PaperLib.CategoryTheory.Chu.cccRepr`, `PaperLib.CategoryTheory.Chu.isRepresentation_cccRepr`
- `PaperLib.CategoryTheory.Chu.mapFunctor`, `PaperLib.CategoryTheory.PointedCCCat`, `PaperLib.CategoryTheory.Chu.globalFunctor`, `PaperLib.CategoryTheory.Chu.isRepresentation_mapFunctor`
- `PaperLib.CategoryTheory.Chu.subRepr`, `PaperLib.CategoryTheory.Chu.isRepresentation_subRepr`
- `PaperLib.CategoryTheory.Chu.affRepr`, `PaperLib.CategoryTheory.Chu.isRepresentation_affRepr`

**Sources**: [Barr 1979](https://doi.org/10.1007/bfb0064579), **-Autonomous Categories*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Barr 1996](https://doi.org/10.70930/tac/fdcpc2vj), *The Chu construction*; [Pratt 1999](https://doi.org/10.1016/s0168-0072(98)00043-8), *Chu spaces from the representational viewpoint*


### Generalised Chu Categories over Endofunctors

`PaperLib.CategoryTheory.Enriched.Chu.Generalised` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Enriched/Chu/Generalised.lean) · 47 public theorems · 17 definitions · 862 lines

This module defines the generalised Chu category `PaperLib.CategoryTheory.GenChu C Γ` over a category `C` with chosen finite products (`CartesianMonoidalCategory C`) and an endofunctor `Γ : C ⥤ C`, together with:

- The embedding `PaperLib.CategoryTheory.GenChu.ofConst` of the ordinary Chu category `Chu C γ` into `GenChu C ((CategoryTheory.Functor.const C).obj γ)`.
- The generalised local Chu functor `PaperLib.CategoryTheory.GenChu.localFunctor C : (C ⥤ C) ⥤ Cat` and its full-embedding preservation on componentwise monomorphisms.
- The category `PaperLib.CategoryTheory.CCCatEnd` of pairs `(C, Γ)` of a cartesian closed category and an endofunctor, with morphisms `(F, η)` where `F` preserves binary products and `η : Γ ⋙ F ⟶ F ⋙ Δ`.
- The generalised global Chu functor `PaperLib.CategoryTheory.GenChu.globalFunctor : CCCatEnd ⥤ Cat` and its full-embedding preservation when `F` is a full embedding and `η` is componentwise monic.
- The category `PaperLib.CategoryTheory.PredCat C` of monomorphisms in `C` (`(x, a, i : a ⟶ x)` with `[Mono i]`) and its strict generalised Chu representation `PaperLib.CategoryTheory.GenChu.predRepr C : PredCat C ⥤ GenChu C (𝟭 C)`.

**Main declarations**

- `PaperLib.CategoryTheory.GenChu`, `PaperLib.CategoryTheory.GenChu.Hom`, `PaperLib.CategoryTheory.GenChu.instCategory`
- `PaperLib.CategoryTheory.GenChu.ofConst`, `PaperLib.CategoryTheory.GenChu.isEmbedding_ofConst`
- `PaperLib.CategoryTheory.GenChu.mapEndo`, `PaperLib.CategoryTheory.GenChu.localFunctor`, `PaperLib.CategoryTheory.GenChu.isRepresentation_mapEndo_of_mono`
- `PaperLib.CategoryTheory.GenChu.mapFunctor`, `PaperLib.CategoryTheory.CCCatEnd`, `PaperLib.CategoryTheory.GenChu.globalFunctor`, `PaperLib.CategoryTheory.GenChu.isRepresentation_mapFunctor`
- `PaperLib.CategoryTheory.PredCat`, `PaperLib.CategoryTheory.PredCat.Hom`, `PaperLib.CategoryTheory.PredCat.instCategory`
- `PaperLib.CategoryTheory.GenChu.predRepr`, `PaperLib.CategoryTheory.GenChu.isRepresentation_predRepr`

**Sources**: [Barr 1979](https://doi.org/10.1007/bfb0064579), **-Autonomous Categories*; [Barr 1996](https://doi.org/10.70930/tac/fdcpc2vj), *The Chu construction*; [Pratt 1999](https://doi.org/10.1016/s0168-0072(98)00043-8), *Chu spaces from the representational viewpoint*


### Antiparallel and Reverse Grothendieck Constructions for Chu Categories

`PaperLib.CategoryTheory.Enriched.Chu.Grothendieck` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Enriched/Chu/Grothendieck.lean) · 25 public theorems · 20 definitions · 654 lines

This module develops the relation between the Chu construction and two Grothendieck constructions:

1. **Reverse Grothendieck construction (`PaperLib.CategoryTheory.RevGroth`)**: for a contravariant functor `P : Cᵒᵖ ⥤ Cat`, this is `Grothendieck P` (with reversed base arrow direction: `base : X.base ⟶ Y.base` in `Cᵒᵖ`, i.e., `base.unop : Y.base.unop ⟶ X.base.unop` in `C`, and `fiber : (P.map base).toFunctor.obj X.fiber ⟶ Y.fiber`). Applied to the Chu fibre functor `PaperLib.CategoryTheory.Chu.fiberFunctor C γ : Cᵒᵖ ⥤ Cat`, this recovers `PaperLib.CategoryTheory.Chu C γ` via a strict isomorphism of categories (`PaperLib.CategoryTheory.Chu.revGrothIsoChu`).
2. **Antiparallel Grothendieck construction (`PaperLib.CategoryTheory.AntiparallelGroth`)**: for a contravariant functor `S : (C × C)ᵒᵖ ⥤ Type w`, objects are triples `(left, right, elem)` with `elem : S.obj (op (left, right))`, and morphisms `(a, x, u) ⟶ (b, y, v)` are pairs `(plus : a ⟶ b, minus : y ⟶ x)` satisfying `S.map (op (𝟙 a, minus)) u = S.map (op (plus, 𝟙 y)) v`. For `S = PaperLib.CategoryTheory.Chu.prodHomFunctor C γ`, this recovers `PaperLib.CategoryTheory.Chu C γ` via a strict isomorphism of categories (`PaperLib.CategoryTheory.Chu.antiparallelIsoChu`).
3. **Global hom-product functor (`PaperLib.CategoryTheory.Chu.globalProdHomFunctor C`)**: the functor `C ⥤ ((C × C)ᵒᵖ ⥤ Type v)` sending `γ` to `Hom(- ⊗ -, γ)` and `f : γ ⟶ γ'` to postcomposition `h ↦ h ≫ f` is faithful, determines codomains up to canonical isomorphism (`PaperLib.CategoryTheory.Chu.isoOfProdHomFunctorEq`), and is an embedding whenever codomains are determined by their hom-sets (in particular on skeletal categories).

**Main declarations**

- `PaperLib.CategoryTheory.RevGroth`, `PaperLib.CategoryTheory.RevGroth.mk`, `PaperLib.CategoryTheory.RevGroth.homMk`
- `PaperLib.CategoryTheory.Chu.Fiber`, `PaperLib.CategoryTheory.Chu.fiberReindex`, `PaperLib.CategoryTheory.Chu.fiberFunctor`, `PaperLib.CategoryTheory.Chu.revGrothToChu`, `PaperLib.CategoryTheory.Chu.chuToRevGroth`, `PaperLib.CategoryTheory.Chu.revGrothIsoChu`
- `PaperLib.CategoryTheory.AntiparallelGroth`, `PaperLib.CategoryTheory.AntiparallelGroth.Hom`, `PaperLib.CategoryTheory.AntiparallelGroth.instCategory`
- `PaperLib.CategoryTheory.Chu.prodHomFunctor`, `PaperLib.CategoryTheory.Chu.antiparallelToChu`, `PaperLib.CategoryTheory.Chu.chuToAntiparallel`, `PaperLib.CategoryTheory.Chu.antiparallelIsoChu`
- `PaperLib.CategoryTheory.Chu.globalProdHomFunctor`, `PaperLib.CategoryTheory.Chu.faithful_globalProdHomFunctor`, `PaperLib.CategoryTheory.Chu.isoOfProdHomFunctorEq`, `PaperLib.CategoryTheory.Chu.isEmbedding_globalProdHomFunctor_of_hom_inj`, `PaperLib.CategoryTheory.Chu.isEmbedding_globalProdHomFunctor_of_skeletal`

**Sources**: [Barr 1979](https://doi.org/10.1007/bfb0064579), **-Autonomous Categories*; [Jacobs 1999](https://zbmath.org/?q=an%3A0911.03001), *Categorical Logic and Type Theory*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Grothendieck 2002](https://doi.org/10.48550/arxiv.math/0206203), *Revêtements étales et groupe fondamental (SGA 1)*; [Barr 1996](https://doi.org/10.70930/tac/fdcpc2vj), *The Chu construction*


### Interoperability Between Barr's Chu Spaces, Clarified Formal Contexts, and Lattice Adjoints

`PaperLib.CategoryTheory.Enriched.ChuContextBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Enriched/ChuContextBridge.lean) · 76 public theorems · 20 definitions · 1,113 lines

This module bridges Barr's category of Chu spaces (`PaperLib.CategoryTheory.Chu`) from `PaperLib.CategoryTheory.Enriched.Chu.Basic` with Ganter–Wille formal concept analysis (`Concept`, `Concept.IsObjectClarified`, `Concept.IsAttributeClarified`, `Concept.IsClarified`) from `PaperLib.Order.CompleteLattice.ClarifiedContext` and the poset-valued adjoint functor reconstruction (`Order.rightAdjointOfIsLUB`, `Order.leftAdjointOfIsGLB`) from `PaperLib.Order.CompleteLattice.Adjoint`.

**Main results**

- All declarations live in `PaperLib.CategoryTheory.ChuConceptAdjointInterop`:
- `PropChu`, `chuRel`, `chuOfContext`: universe-polymorphic `Prop`-valued Chu spaces `Chu (Type u) (ULift.{u} Prop)` together with the strict isomorphism between `Chu Type Prop` and `PropChu.{0}`.
- `propChu_polarities_rightAdjointOfIsLUB`: both polarity maps of a `Prop`-valued Chu space satisfy the arbitrary-supremum `IsLUB` preservation criterion and recover one another via `Order.rightAdjointOfIsLUB` and `Order.galoisConnection_rightAdjointOfIsLUB`.
- `chuMorphism_induces_conceptLattice_galoisConn`: every Chu morphism `φ : A ⟶ B` induces a Galois connection `(chuConceptLeft φ, chuConceptRight φ)` between `Concept A.left A.right (chuRel A)` and `Concept B.left B.right (chuRel B)`, functorially in `φ`, matching `Order.rightAdjointOfIsLUB` and `Order.leftAdjointOfIsGLB`.
- `clarifiedContext_iff_extensionalSeparated_chu`: a `Prop`-valued Chu space is biextensional (`IsSeparable ∧ IsExtensional`) if and only if its associated formal context is clarified (`Concept.IsClarified`); more generally, every extensional Chu space in `Chu (Type u) X` is isomorphic to a normal Chu space `Chu.ofNormal`.
- `chuClarificationQuotient_conceptLattice_orderIso`: the clarification quotient `chuClarificationQuotient A` of a `Prop`-valued Chu space is biextensional and has a concept lattice order-isomorphic (`≃o`) to that of `A`.
- Non-degenerate positive and negative witnesses on `Fin 2` and `Fin 3`.

**Sources**: [Ganter & Wille 1999](https://zbmath.org/?q=an%3A0909.06001), *Formal Concept Analysis: Mathematical Foundations*; [Barr 1979](https://doi.org/10.1007/bfb0064579), **-Autonomous Categories*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Barr 1996](https://doi.org/10.70930/tac/fdcpc2vj), *The Chu construction*; [Pratt 1999](https://doi.org/10.1016/s0168-0072(98)00043-8), *Chu spaces from the representational viewpoint*


### Enriched Monomorphisms, Epimorphisms, Conical Limits, and Conical Pullbacks

`PaperLib.CategoryTheory.Enriched.ConicalLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Enriched/ConicalLimit.lean) · 52 public theorems · 18 definitions · 656 lines

Building on `PaperLib.CategoryTheory.Enriched.Representable`, this module develops enriched monomorphisms, epimorphisms, conical limits and colimits, conical pullbacks, and conical kernel pairs in a `V`-enriched ordinary category `B`:

1. **`V`-monomorphisms and `V`-epimorphisms** (`CategoryTheory.Enriched.IsEnrichedMono`, `CategoryTheory.Enriched.IsEnrichedEpi`, `CategoryTheory.Enriched.enrichedMono`, `CategoryTheory.Enriched.enrichedEpi`): braided opposite duality, descent to ordinary monomorphisms and epimorphisms, and equivalence with `Mono` and `Epi` when `V` is well-pointed (`CategoryTheory.IsWellPointed`).
2. **Conical limits, conical colimits, conical pullbacks, and conical kernel pairs** (`CategoryTheory.Enriched.IsConicalLimit`, `CategoryTheory.Enriched.IsConicalColimit`, `CategoryTheory.Enriched.IsConicalPullback`, `CategoryTheory.Enriched.IsConicalKernelPair`): descent to ordinary limits, colimits, and pullbacks, limit-preservation criteria connecting to Mathlib's `CategoryTheory.Enriched.HasConicalLimit` and `CategoryTheory.Enriched.HasConicalPullback`, braided opposite duality via `CategoryTheory.Enriched.eCoyonedaOpIsoYoneda`, and the conical kernel-pair characterization of `V`-monomorphisms.
3. **Concrete `ℤ` witnesses over `Type 0`**: non-vacuity and non-tautology witnesses for `IsEnrichedMono`, `IsEnrichedEpi`, `IsConicalLimit`, `IsConicalColimit`, `IsConicalKernelPair`, and `IsConicalPullback`.

**Main declarations**

- `CategoryTheory.Enriched.IsEnrichedMono`, `CategoryTheory.Enriched.IsEnrichedEpi`, `CategoryTheory.Enriched.enrichedMono`, `CategoryTheory.Enriched.enrichedEpi`, `CategoryTheory.Enriched.isEnrichedMono_iff_mono_of_isWellPointed`, `CategoryTheory.Enriched.isEnrichedEpi_iff_epi_of_isWellPointed`
- `CategoryTheory.Enriched.IsConicalLimit`, `CategoryTheory.Enriched.IsConicalLimit.isLimit`, `CategoryTheory.Enriched.isConicalLimit_iff_isLimit_and_preservesLimit`, `CategoryTheory.Enriched.hasConicalLimit_iff_exists_isConicalLimit`
- `CategoryTheory.Enriched.IsConicalColimit`, `CategoryTheory.Enriched.IsConicalColimit.isColimit`, `CategoryTheory.Enriched.eCoyonedaOpIsoYoneda`, `CategoryTheory.Enriched.isConicalColimit_iff_isConicalLimit_op`
- `CategoryTheory.Enriched.IsConicalPullback`, `CategoryTheory.Enriched.IsConicalPullback.isPullback`, `CategoryTheory.Enriched.hasConicalPullback_iff_exists_isConicalPullback`, `CategoryTheory.Enriched.IsConicalKernelPair`, `CategoryTheory.Enriched.isEnrichedMono_iff_exists_isConicalKernelPair_eq`

**Sources**: [Kelly 1982](https://openalex.org/W1507692549), *Basic Concepts of Enriched Category Theory*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*


### Morphism Properties, Limits, and Colimits of Enriched Categories

`PaperLib.CategoryTheory.Enriched.EnrichedCatLimits` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Enriched/EnrichedCatLimits.lean) · 71 public theorems · 48 definitions · 1,120 lines

Building on `TauCeti.CategoryTheory.Enriched.EnrichedCat`, this module develops the object functor on `CategoryTheory.EnrichedCat`, naturality of enriched hom-object maps along underlying isomorphisms, local (`isLocallyIn`) and object-map (`surjectiveOnObj`, `bijectiveOnObj`, `injectiveOnObj`) morphism properties, and explicit initial, coproduct, terminal, chaotic, binary product, and pullback $\mathcal{V}$-categories together with finite limits.

**Main declarations**

- `CategoryTheory.EnrichedCat.ob`, `CategoryTheory.EnrichedCat.hom_ext`, `CategoryTheory.EnrichedFunctor.eHomNatTrans`, `CategoryTheory.EnrichedFunctor.eHomIsoOfIso`, `CategoryTheory.EnrichedFunctor.arrowIsoOfIso`, `CategoryTheory.EnrichedFunctor.map_mem_iff_of_iso`
- `CategoryTheory.EnrichedCat.isLocallyIn`, `CategoryTheory.EnrichedCat.surjectiveOnObj`, `CategoryTheory.EnrichedCat.bijectiveOnObj`, `CategoryTheory.EnrichedCat.injectiveOnObj`
- `CategoryTheory.EnrichedCat.initialVCat`, `CategoryTheory.EnrichedCat.coprodVCat`, `CategoryTheory.EnrichedCat.terminalVCat`, `CategoryTheory.EnrichedCat.chaoticIntObj`, `CategoryTheory.EnrichedCat.prodVCat`, `CategoryTheory.EnrichedCat.pullbackVCat`, `CategoryTheory.EnrichedCat.instHasFiniteLimits`, `CategoryTheory.EnrichedCat.instIsStableUnderBaseChangeIsLocallyIn`

**Sources**: [Kelly 1982](https://openalex.org/W1507692549), *Basic Concepts of Enriched Category Theory*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*


### The Enriched End of Natural Transformations and Enriched Functor Categories

`PaperLib.CategoryTheory.Enriched.FunctorObj` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Enriched/FunctorObj.lean) · 63 public theorems · 19 definitions · 991 lines

Given a braided monoidal closed category `V` and `V`-enriched categories `C` and `D`, the presheaf `enrichedNatTransYoneda F G` of `A`-graded natural transformations between two `V`-functors `F G : EnrichedFunctor V C D` is represented whenever `V` admits the multiequalizer (enriched end) of the multicospan sending `X : C` on the left to `F.obj X ⟶[V] G.obj X` and `(X, Y) : C × C` on the right to `(ihom (X ⟶[V] Y)).obj (F.obj X ⟶[V] G.obj Y)`.

**Main declarations**

- `CategoryTheory.EnrichedFunctor.enrichedEndShape`, `CategoryTheory.EnrichedFunctor.natTransIndex`, `CategoryTheory.EnrichedFunctor.natTransIndex_condition_iff`: the enriched-end multicospan shape, the natural-transformation multicospan index, and equivalence with braided graded naturality.
- `CategoryTheory.EnrichedFunctor.HasNatTransObj`, `CategoryTheory.EnrichedFunctor.natTransObj`, `CategoryTheory.EnrichedFunctor.natTransπ`, `CategoryTheory.EnrichedFunctor.natTransLift`, `CategoryTheory.EnrichedFunctor.natTransUniversalGraded`, `CategoryTheory.EnrichedFunctor.gradedNatTransEquiv`, `CategoryTheory.EnrichedFunctor.enrichedNatTransYonedaIso`: the enriched end `[F, G]`, component projections, universal lift, universal graded transformation, and Yoneda representation.
- `CategoryTheory.EnrichedFunctor.unitGradedToHom`, `CategoryTheory.EnrichedFunctor.unitGradedNatTransEquiv`, `CategoryTheory.EnrichedFunctor.unitGradedNatTransObjEquiv`, `CategoryTheory.EnrichedFunctor.natTransHomEquiv`: faithful comparison to `F ⟶ G` and full equivalences under well-pointedness `[(coyoneda.obj (op (𝟙_ V))).Faithful]`.
- `CategoryTheory.EnrichedFunctor.natTransId`, `CategoryTheory.EnrichedFunctor.natTransComp`, `CategoryTheory.EnrichedFunctor.natTrans_id_comp`, `CategoryTheory.EnrichedFunctor.natTrans_comp_id`, `CategoryTheory.EnrichedFunctor.natTrans_assoc`, `CategoryTheory.EnrichedFunctor.enrichedCategory`, `CategoryTheory.EnrichedFunctor.enrichedOrdinaryCategory`: enriched identity and composition, category laws, and `EnrichedCategory` / `EnrichedOrdinaryCategory` structures.
- `CategoryTheory.EnrichedFunctor.precompNatTransObj`, `CategoryTheory.EnrichedFunctor.natTransObjTypeEquiv`, `CategoryTheory.EnrichedFunctor.nontrivial_natTransObj_id_singleObj_int`, `CategoryTheory.EnrichedFunctor.not_nontrivial_natTransObj_id_singleObj_perm_fin_three`: precomposition functoriality, `Type v` evaluation, and concrete `[Nontrivial]` witnesses.

**Sources**: [Kelly 1982](https://openalex.org/W1507692549), *Basic Concepts of Enriched Category Theory*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Day & Kelly 1969](https://doi.org/10.1007/bfb0059146), *Enriched functor categories*


### Locally Ordered Categories and Lax, Oplax, and Strict Functors

`PaperLib.CategoryTheory.Enriched.LocallyOrdered` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Enriched/LocallyOrdered.lean) · 49 public theorems · 21 definitions · 701 lines

This module develops locally ordered categories (poset-enriched categories, also called ordered categories or $\frac{3}{2}$-categories in the categorical literature), their discrete, horizontal, vertical, and double duals, lax, oplax, and strict functors between them, and the canonical pointwise order enrichment on `PartOrd`, all under standard Lean axioms.

**Main definitions**

- `CategoryTheory.LocallyOrderedCategory`: typeclass equipping a category `C` with partial orders on all hom-sets compatible with composition.
- `CategoryTheory.DiscreteLocallyOrdered`: wrapper equipping any ordinary category with discrete partial orders (`f ≤ g ↔ f = g`) on hom-sets.
- `CategoryTheory.VertDual`, `CategoryTheory.DoubleDual`: the vertical dual (reversing hom-set orders) and double dual `(VertDual C)ᵒᵖ` (reversing both arrow direction and hom-set orders).
- `CategoryTheory.LaxLocallyOrderedFunctor`, `CategoryTheory.OplaxLocallyOrderedFunctor`, `CategoryTheory.StrictLocallyOrderedFunctor`: lax, oplax, and strict functors between locally ordered categories, with identity and composition operations.

**Main results**

- `CategoryTheory.comp_mono`, `CategoryTheory.comp_mono_left`, `CategoryTheory.comp_mono_right`: two-sided monotonicity and left/right whiskering in a locally ordered category.
- `CategoryTheory.DiscreteLocallyOrdered.instLocallyOrderedCategory`: every ordinary category becomes a locally ordered category under discrete hom-orders.
- `CategoryTheory.instLocallyOrderedCategoryOp`, `CategoryTheory.VertDual.instLocallyOrderedCategoryVertDual`: horizontal and vertical duality for locally ordered categories.
- `CategoryTheory.StrictLocallyOrderedFunctor.ofLaxOplax`, `CategoryTheory.LaxLocallyOrderedFunctor.toStrictOfOplax`, `CategoryTheory.OplaxLocallyOrderedFunctor.toStrictOfLax`: antisymmetry characterization of strict locally ordered functors as simultaneously lax and oplax.
- `CategoryTheory.instLocallyOrderedCategoryPartOrd`, `CategoryTheory.exists_lt_hom_partOrd_bool`: the canonical locally ordered category structure on `PartOrd` with pointwise order on monotone maps, together with a non-degeneracy witness on `Bool`.

**Sources**: [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Kelly 1982](https://openalex.org/W1507692549), *Basic Concepts of Enriched Category Theory*; [Wand 1979](https://doi.org/10.1016/0304-3975(79)90053-7), *Fixed-point constructions in order-enriched categories*; [Lack 2010](https://doi.org/10.1007/978-1-4419-1524-5_4), *A 2-categories companion*


### Locally Preordered Categories, Strict 2-Categories, and Smash Composition

`PaperLib.CategoryTheory.Enriched.LocallyPreordered` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Enriched/LocallyPreordered.lean) · 44 public theorems · 11 definitions · 612 lines

A *locally preordered category* (`CategoryTheory.LocallyPreordered`) is a category `C` equipped with a `Preorder` on every hom-type `P ⟶ Q` such that morphism composition is monotone on both the left and the right. Locally preordered categories sit at the intersection of `Preord`-enriched category theory and thin strict `2`-category theory.

**Main declarations**

- `CategoryTheory.LocallyPreordered`, `CategoryTheory.LocallyPreordered.comp_mono`, `CategoryTheory.LocallyPreordered.precompOrderHom`, `CategoryTheory.LocallyPreordered.postcompOrderHom`, `CategoryTheory.LocallyPreordered.compOrderHom`
- `CategoryTheory.LocallyPreordered.preordCoyonedaObj`, `CategoryTheory.LocallyPreordered.faithful_preordCoyonedaObj_of_isSeparator`
- `CategoryTheory.LocallyPreorderedBicat`, `CategoryTheory.instCategoryLocallyPreorderedBicat`, `CategoryTheory.instLocallyPreorderedLocallyPreorderedBicat`, `CategoryTheory.instBicategoryLocallyPreorderedBicat`, `CategoryTheory.instStrictBicategoryLocallyPreorderedBicat`
- `CategoryTheory.WithInitial.identHom`, `CategoryTheory.WithInitial.identHom_comp`, `CategoryTheory.WithInitial.identHom_comp_homOfLE`, `CategoryTheory.WithInitial.nonempty_hom_of_iff`, `CategoryTheory.WithInitial.exists_identHom_comp_eq_iff`
- `CategoryTheory.LocallyPreordered.withInitialComp`, `CategoryTheory.LocallyPreordered.withInitialComp_assoc_obj`, `CategoryTheory.LocallyPreordered.withInitialComp_assoc_map`, `CategoryTheory.LocallyPreordered.withInitialComp_assoc`
- `Preord.instPreorderHom`, `Preord.instLocallyPreordered`, `CategoryTheory.LocallyPreordered.preord_nat_strict_comp_mono`

**Sources**: [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Kelly 1982](https://openalex.org/W1507692549), *Basic Concepts of Enriched Category Theory*; [Lack 2010](https://doi.org/10.1007/978-1-4419-1524-5_4), *A 2-categories companion*; [Wand 1979](https://doi.org/10.1016/0304-3975(79)90053-7), *Fixed-point constructions in order-enriched categories*


### Enriched Natural Transformations, Enriched Adjunctions, and Enriched Monads

`PaperLib.CategoryTheory.Enriched.Monad.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Enriched/Monad/Basic.lean) · 76 public theorems · 39 definitions · 1,479 lines

Building on `Mathlib.CategoryTheory.Enriched.Basic` and `PaperLib.CategoryTheory.Enriched.{BaseChange, FunctorObj, TensorCotensor, ConicalLimit}`, this module develops universe-polymorphic `V`-enriched natural transformations, `V`-enriched adjunctions, `V`-enriched monads, and `V`-enriched monad morphisms over an arbitrary monoidal category `V` under standard Lean axioms:

1. **Enriched global-element composition and whiskering** (`CategoryTheory.eHomComp`, `CategoryTheory.eWhiskerLeft`, `CategoryTheory.eWhiskerRight`): direct `V`-level composition and whiskering on `EnrichedCategory V C` hom-objects, interchange, middle-whiskering compatibility, lax-monoidal preservation, and `EnrichedFunctor` naturality.
2. **Genuine `V`-natural transformations** (`CategoryTheory.EnrichedVNatTrans`): unbraided `V`-natural transformations, vertical composition, left/right whiskering, lax-monoidal base change, invertibility lifting, and bridges to `TauCeti.UnitGradedNatTrans`, `EnrichedFunctor.natTransObj`, and `EnrichedNatTrans` under well-pointedness.
3. **Enriched adjunctions, enriched monads, and ordinary monad functors** (`CategoryTheory.EnrichedAdjunction`, `CategoryTheory.EnrichedHomAdjunction`, `CategoryTheory.EnrichedAdjunction.equivHomAdjunction`, `CategoryTheory.EnrichedMonad`, `CategoryTheory.EnrichedMonadHom`, `CategoryTheory.EnrichedAdjunction.toEnrichedMonad`, `CategoryTheory.EnrichedMonad.forgetMonadFunctor`, `CategoryTheory.EnrichedMonad.ordinaryMonadFunctor`): Kelly's hom-object adjunction theorem, composition of enriched adjunctions, monads from enriched adjunctions, and witnesses on `Type 0`.

**Public declarations** (extracted from source; the module docstring lists none)

`eHomComp`, `eWhiskerLeft`, `eWhiskerRight`, `eWhiskerLeft_whiskerRight_eComp`, `EnrichedVNatTrans`, `homApp`, `naturality_tensor_iff`, `naturality_tensor`, `id`, `vcomp`, `whiskerLeft`, `whiskerRight`, `transport`, `toForgetNatTrans`, `toEnrichedNatTrans`, `equivUnitGraded`, `equivNatTransObjHom`, `equivEnrichedNatTrans`, `invOfIsIso`, `EnrichedAdjunction`, `EnrichedHomAdjunction`, `id`, `transport`, `toForgetAdjunction`, `homIso`, `toHomAdjunction`, `comp`, `toEnrichedAdjunction`, `EnrichedAdjunction.equivHomAdjunction`, `EnrichedAdjunction.comp`, `EnrichedMonad`, `id`, `transport`, `EnrichedAdjunction.toEnrichedMonad`, `EnrichedMonadHom`, `toForgetMonad`, `forgetMonadFunctor`, `EnrichedFunctor.toOrdinaryFunctor`, `toOrdinaryMonad`, `ordinaryMonadFunctor` …

**Sources**: [Kelly 1982](https://openalex.org/W1507692549), *Basic Concepts of Enriched Category Theory*; [Dubuc 1970](https://doi.org/10.1007/bfb0060485), *Kan extensions in Enriched Category Theory*; [Kelly 1969](https://doi.org/10.1007/bfb0059145), *Adjunction for enriched categories*


### Commutative Strong Monad Base Change and Enriched Self-Monoidal Categories

`PaperLib.CategoryTheory.Enriched.MonadBaseChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Enriched/MonadBaseChange.lean) · 4 public theorems · 7 definitions · 789 lines

Building on `PaperLib.CategoryTheory.Enriched.MonoidalBaseChange` and `PaperLib.CategoryTheory.Monad.Strong`, this module formalizes the following results under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Commutative Strong Monad Change of Base**: Canonical `LaxMonoidal` and `LaxBraided` structures on `T.toFunctor` for a commutative strong monad `T : Monad V` via Kock's double strength `dstLeft` (`CategoryTheory.Monad.RightStrength.laxMonoidal`, `CategoryTheory.Monad.RightStrength.laxBraided`), inherited enriched `(symmetric) monoidal` structure on `TransportEnrichment T.toFunctor C`, and the unit `V`-functor `CategoryTheory.Monad.unitEnrichedFunctor` whose underlying functor coincides with the strict `(symmetric) monoidal` change-of-base functor `EnrichedCat.forgetChangeOfBase T.toFunctor C`.
2. **Self-Enrichment and Nontrivial Witnesses**: Symmetric monoidal self-enrichment `CategoryTheory.EnrichedSymmetricMonoidalCategory.selfEnrichment` for any symmetric monoidal closed category `V` and a concrete `[Nontrivial]` witness on `Type 0` along the commutative writer monad `writerTypeMonad ℕ`.

**Main definitions**

- `CategoryTheory.Monad.RightStrength.laxMonoidal`, `CategoryTheory.Monad.RightStrength.laxBraided`: canonical symmetric lax monoidal structure on a commutative strong monad.
- `CategoryTheory.Monad.transportEnrichedMonoidalCategory`, `CategoryTheory.Monad.transportEnrichedSymmetricMonoidalCategory`: transported enriched `(symmetric) monoidal` category structures along a commutative strong monad.
- `CategoryTheory.Monad.unitEnrichedFunctor`: `V`-enriched functor induced by the monad unit.
- `CategoryTheory.MonoidalClosed.selfTensorEnrichedFunctor`, `CategoryTheory.MonoidalClosed.enrichedSymmetricMonoidalCategorySelf`, `CategoryTheory.EnrichedSymmetricMonoidalCategory.selfEnrichment`: symmetric monoidal self-enrichment of a symmetric monoidal closed category.

**Main results**

- `CategoryTheory.Monad.unitEnrichedFunctor_forget`: forgetting enrichment of `unitEnrichedFunctor` recovers `EnrichedCat.forgetChangeOfBase T.toFunctor C`.
- `CategoryTheory.EnrichedSymmetricMonoidalCategory.typeZero_writerNat_nontrivial`: concrete `[Nontrivial]` witness on `Type 0` transported along `writerTypeMonad ℕ`.

**Sources**: [Kelly 1982](https://openalex.org/W1507692549), *Basic Concepts of Enriched Category Theory*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Kock 1970](https://doi.org/10.1007/bf01220868), *Monads on symmetric monoidal closed categories*; [Kock 1972](https://doi.org/10.1007/bf01304852), *Strong functors and monoidal monads*


### Enriched Monoidal and Symmetric Monoidal Categories

`PaperLib.CategoryTheory.Enriched.Monoidal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Enriched/Monoidal.lean) · 8 public theorems · 16 definitions · 952 lines

Building on `TauCeti.CategoryTheory.Enriched.TensorProduct` and `TauCeti.CategoryTheory.Enriched.NaturalTransformation`, this module formalizes monoidal and symmetric monoidal categories enriched over a symmetric monoidal category `V`, together with their underlying monoidal and symmetric monoidal structures on `ForgetEnrichment V C`:

1. **Enriched Functor Tensor Products & Unit-Graded Transformations**: Tensor product `CategoryTheory.EnrichedFunctor.tensorProd` of `V`-functors on `TauCeti`'s tensor-product enrichment `TauCeti.tensorEnrichedCategory`, structural `V`-functors (`constLeft`, `constRight`, `leftUnitorObj`, `rightUnitorObj`, `assocProd`, `associatorLeft`, `associatorRight`, `braidingSwap`), and left whiskering of `TauCeti.UnitGradedNatTrans`.
2. **Enriched Monoidal & Symmetric Monoidal Categories**: Typeclasses `CategoryTheory.EnrichedMonoidalCategory` and `CategoryTheory.EnrichedSymmetricMonoidalCategory` over a symmetric monoidal category `V`, enriched tensor operations `CategoryTheory.eTensorObj` and `CategoryTheory.eTensorHom`, and the induced `MonoidalCategory (ForgetEnrichment V C)` and `SymmetricCategory (ForgetEnrichment V C)` instances (`CategoryTheory.instMonoidalCategoryForgetEnrichment`, `CategoryTheory.instSymmetricCategoryForgetEnrichment`).

**Main declarations**

- `CategoryTheory.EnrichedFunctor.tensorProd`, `CategoryTheory.EnrichedFunctor.constLeft`, `CategoryTheory.EnrichedFunctor.constRight`, `CategoryTheory.EnrichedFunctor.leftUnitorObj`, `CategoryTheory.EnrichedFunctor.rightUnitorObj`, `CategoryTheory.EnrichedFunctor.assocProd`, `CategoryTheory.EnrichedFunctor.associatorLeft`, `CategoryTheory.EnrichedFunctor.associatorRight`, `CategoryTheory.EnrichedFunctor.braidingSwap`
- `CategoryTheory.unitGradedApp`, `CategoryTheory.whiskerLeftUnitGradedNatTrans`
- `CategoryTheory.EnrichedMonoidalCategory`, `CategoryTheory.EnrichedSymmetricMonoidalCategory`, `CategoryTheory.eTensorObj`, `CategoryTheory.eTensorHom`, `CategoryTheory.instMonoidalCategoryForgetEnrichment`, `CategoryTheory.instSymmetricCategoryForgetEnrichment`
- References: G. M. Kelly, *Basic Concepts of Enriched Category Theory*, Cambridge Univ. Press, 1982, Ch. 1; G. S. H. Cruttwell, *Normed Spaces and the Change of Base for Enriched Categories*, Ph.D. thesis, Dalhousie Univ., 2008, Ch. 4–5. All labels below refer:
- `\label{def:em:enriched-functor-tensor}`: `CategoryTheory.EnrichedFunctor.tensorProd`, `CategoryTheory.EnrichedFunctor.constLeft`, `CategoryTheory.EnrichedFunctor.constRight`, `CategoryTheory.EnrichedFunctor.leftUnitorObj`, `CategoryTheory.EnrichedFunctor.rightUnitorObj`, `CategoryTheory.EnrichedFunctor.assocProd`, `CategoryTheory.EnrichedFunctor.associatorLeft`, `CategoryTheory.EnrichedFunctor.associatorRight`, `CategoryTheory.EnrichedFunctor.braidingSwap`, `CategoryTheory.unitGradedApp`, `CategoryTheory.whiskerLeftUnitGradedNatTrans`.
- `\label{def:em:enriched-monoidal-category}`: `CategoryTheory.eTensorObj`, `CategoryTheory.eTensorHom`, `CategoryTheory.eTensorHom_def`, `CategoryTheory.eTensorHom_id`, `CategoryTheory.eTensorHom_comp`, `CategoryTheory.EnrichedMonoidalCategory`, `CategoryTheory.EnrichedSymmetricMonoidalCategory`.
- `\label{prop:em:forget-monoidal}`: `CategoryTheory.instMonoidalCategoryForgetEnrichment`, `CategoryTheory.ForgetEnrichment.tensorObj_of`, `CategoryTheory.ForgetEnrichment.tensorUnit_eq`, `CategoryTheory.ForgetEnrichment.homTo_tensorHom`, `CategoryTheory.instSymmetricCategoryForgetEnrichment`.

**Sources**: [Kelly 1982](https://openalex.org/W1507692549), *Basic Concepts of Enriched Category Theory*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Eilenberg & Kelly 1966](https://doi.org/10.1007/978-3-642-99902-4_22), *Closed categories*


### Symmetric Monoidal Change of Base for Enriched Categories

`PaperLib.CategoryTheory.Enriched.MonoidalBaseChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Enriched/MonoidalBaseChange.lean) · 9 public theorems · 5 definitions · 958 lines

Building on `PaperLib.CategoryTheory.Enriched.BaseChange` and `PaperLib.CategoryTheory.Enriched.Monoidal`, this module formalizes symmetric (braided) lax monoidal change of enrichment base along a braided lax monoidal functor `N : V ⥤ W`:

1. **Transport of Unit-Graded Transformations**: `CategoryTheory.transportUnitGradedNatTrans`, sending a unit-graded `V`-natural transformation `α : F ⟹ G` to a unit-graded `W`-natural transformation `EnrichedFunctor.transport N F ⟹ EnrichedFunctor.transport N G`.
2. **Comparison Functor and Monoidal Change of Base**: Given a braided lax monoidal functor `N : V ⥤ W` (`[N.LaxBraided]`), construction of `EnrichedMonoidalCategory W (TransportEnrichment N C)` and `EnrichedSymmetricMonoidalCategory W (TransportEnrichment N C)`, together with the proof that `CategoryTheory.EnrichedCat.forgetChangeOfBase N C` is a strict monoidal and strict braided (symmetric) monoidal functor (`ε = 𝟙 _`, `η = 𝟙 _`, `μ X Y = 𝟙 _`, `δ X Y = 𝟙 _`).

**Main declarations**

- `CategoryTheory.transportUnitGradedNatTrans`
- `CategoryTheory.transportObjOf`, `CategoryTheory.transportObjTo`
- `CategoryTheory.EnrichedCat.forgetChangeOfBase`, `CategoryTheory.EnrichedFunctor.tensorTransportComparison`, `CategoryTheory.TransportEnrichment.enrichedMonoidalCategory`, `CategoryTheory.TransportEnrichment.enrichedSymmetricMonoidalCategory`, `CategoryTheory.EnrichedCat.forgetChangeOfBase_monoidal`, `CategoryTheory.EnrichedCat.forgetChangeOfBase_braided`
- References: G. M. Kelly, *Basic Concepts of Enriched Category Theory*, Cambridge Univ. Press, 1982, Ch. 1; G. S. H. Cruttwell, *Normed Spaces and the Change of Base for Enriched Categories*, Ph.D. thesis, Dalhousie Univ., 2008, Ch. 4–5 (Theorem 5.7.1). All labels below refer:
- `\label{def:embc:transport-unit-graded}`: `CategoryTheory.transportUnitGradedNatTrans`.
- `\label{thm:embc:monoidal-base-change}`: `CategoryTheory.transportObjOf`, `CategoryTheory.transportObjTo`, `CategoryTheory.EnrichedCat.forgetChangeOfBase`, `CategoryTheory.EnrichedCat.forgetChangeOfBase_obj`, `CategoryTheory.EnrichedCat.forgetChangeOfBase_map`, `CategoryTheory.EnrichedFunctor.tensorTransportComparison`, `CategoryTheory.TransportEnrichment.enrichedMonoidalCategory`, `CategoryTheory.TransportEnrichment.enrichedSymmetricMonoidalCategory`, `CategoryTheory.EnrichedCat.forgetChangeOfBase_monoidal`, `CategoryTheory.EnrichedCat.forgetChangeOfBase_braided`, `CategoryTheory.EnrichedCat.forgetChangeOfBase_ε`, `CategoryTheory.EnrichedCat.forgetChangeOfBase_μ`.

**Sources**: [Kelly 1982](https://openalex.org/W1507692549), *Basic Concepts of Enriched Category Theory*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Eilenberg & Kelly 1966](https://doi.org/10.1007/978-3-642-99902-4_22), *Closed categories*; [Cruttwell & Shulman 2010](https://doi.org/10.70930/tac/mxocppsl), *A unified framework for generalized multicategories*


### Poset-Enriched Category Bases: Enriching Posets, Complete Lattices, and Canonical Examples

`PaperLib.CategoryTheory.Enriched.Poset.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Enriched/Poset/Basic.lean) · 96 public theorems · 29 definitions · 1,452 lines

This module formalizes the enriching poset and complete-lattice structures underlying poset-enriched category theory: symmetric monoidal posets (`SymMonPoset`), symmetric closed posets (`SymClosedPoset`), and symmetric monoidal closed posets (`SymMonClosedPoset`), together with their complete-lattice refinements, limit-preservation properties, bridges to Mathlib quantales and monoidal closed categories, and canonical enriching bases.

**Main declarations**

- **Enriching posets**: `CategoryTheory.PosetEnriched.SymMonPoset`, `CategoryTheory.PosetEnriched.SymClosedPoset`, `CategoryTheory.PosetEnriched.SymMonClosedPoset`, Galois connections, mutual uniqueness of tensor and internal-hom (`ihom_unique`, `tensor_unique`), and adjoint constructors (`SymMonClosedPoset.ofAdjointRight`, `SymMonClosedPoset.ofAdjointLeft`).
- **Complete-lattice characterization and limit preservation**: `CategoryTheory.PosetEnriched.SymMonClosedPoset.ofTensorPreservesSup`, `CategoryTheory.PosetEnriched.SymMonClosedPoset.ofIhomPreservesInf`, `CategoryTheory.PosetEnriched.SymMonClosedPoset.symMonClosedPoset_tfae`, and supremum/infimum preservation laws for tensor and internal-hom (`tensor_sSup_left`, `tensor_sSup_right`, `ihom_sInf_right`, `ihom_sSup_left`).
- **Bridges to quantales and monoidal closed categories**: `CategoryTheory.PosetEnriched.SymMonClosedPoset.ofCommQuantale`, `CategoryTheory.PosetEnriched.SymMonClosedPoset.ofAddCommQuantale`, `CategoryTheory.PosetEnriched.SymMonPoset.toCommMonoid`, `CategoryTheory.PosetEnriched.SymMonClosedPoset.isQuantale`, `CategoryTheory.PosetEnriched.SymMonPoset.toAddCommMonoid`, `CategoryTheory.PosetEnriched.SymMonClosedPoset.isAddQuantale`, `CategoryTheory.PosetEnriched.SymMonPoset.toMonoidalCategory`, `CategoryTheory.PosetEnriched.SymMonPoset.toSymmetricCategory`, `CategoryTheory.PosetEnriched.SymMonClosedPoset.toMonoidalClosed`, and inverse bridges from symmetric monoidal / closed preorder categories.
- **Canonical enriching bases**: `CategoryTheory.PosetEnriched.boolSMC`, `CategoryTheory.PosetEnriched.propSMC`, `CategoryTheory.PosetEnriched.ennrealLawvereSMC`, `CategoryTheory.PosetEnriched.enatLawvereSMC`, `CategoryTheory.PosetEnriched.frameCartesianSMC`, `CategoryTheory.PosetEnriched.ennrealCartSMC`, `CategoryTheory.PosetEnriched.enatCartSMC`, `CategoryTheory.PosetEnriched.extSub`, `CategoryTheory.PosetEnriched.extGroupSMC`, uniqueness theorems for the extended additive bases (including the `[Nontrivial K]` sharpness witness on `PUnit`), and concrete specializations for `ℤ` and `ℝ`.

**Sources**: Rosenthal 1990, *Quantales and their applications*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Lawvere 1973](https://doi.org/10.1007/bf02924844), *Metric spaces, generalized logic, and closed categories*; [Kelly 1982](https://openalex.org/W1507692549), *Basic Concepts of Enriched Category Theory*; [Joyal & Tierney 1984](https://doi.org/10.1090/memo/0309), *An extension of the Galois theory of Grothendieck*


### Poset-Enriched Categories, Functor Categories, and the Yoneda Embedding

`PaperLib.CategoryTheory.Enriched.Poset.Category` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Enriched/Poset/Category.lean) · 104 public theorems · 46 definitions · 1,136 lines

This module develops categories enriched over symmetric monoidal posets (`SymMonPoset`) and symmetric monoidal closed complete lattices (`SymMonClosedPoset`), including the bridge to Mathlib's `CategoryTheory.EnrichedCategory`, poset-enriched functors, full faithfulness, isomorphisms, the canonical $2$-categorical functor preorder and strict $2$-category structure, opposite categories, self-enrichment, functor $V$-categories, and the enriched Yoneda and co-Yoneda embeddings.

**Main declarations**

- **Poset-enriched categories and `EnrichedCategory` bridge**: `CategoryTheory.PosetEnriched.PCat`, `CategoryTheory.PosetEnriched.PCat.toPreorder`, `CategoryTheory.PosetEnriched.PCat.toEnrichedCategory`, `CategoryTheory.PosetEnriched.PCat.ofEnrichedCategory`, `CategoryTheory.PosetEnriched.enrichedCategoryEquiv`.
- **Functors, isomorphisms, and category structure**: `CategoryTheory.PosetEnriched.PFunctor`, `CategoryTheory.PosetEnriched.PFunctor.id`, `CategoryTheory.PosetEnriched.PFunctor.comp`, `CategoryTheory.PosetEnriched.PFunctor.toEnrichedFunctor`, `CategoryTheory.PosetEnriched.PFunctor.ofEnrichedFunctor`, `CategoryTheory.PosetEnriched.pfunctorEquivEnrichedFunctor`, `CategoryTheory.PosetEnriched.instCategoryPCat`, `CategoryTheory.PosetEnriched.PFunctor.IsFullyFaithful`, `CategoryTheory.PosetEnriched.PIso`, `CategoryTheory.PosetEnriched.PCat.isoEquivPIso`, `CategoryTheory.PosetEnriched.PFunctor.IsIso`, `CategoryTheory.PosetEnriched.PFunctor.isIso_iff_isFullyFaithful_and_bijective`, `CategoryTheory.PosetEnriched.PIso.ofFullyFaithfulEquiv`, `CategoryTheory.PosetEnriched.PCat.isIso_iff_isFullyFaithful_and_bijective`.
- **Canonical functor preorder and strict $2$-category**: `CategoryTheory.PosetEnriched.PFunctor.CanLe`, `CategoryTheory.PosetEnriched.PFunctor.instPreorder`, `CategoryTheory.PosetEnriched.PFunctor.CanLe.comp`, `CategoryTheory.PosetEnriched.nonempty_enrichedNatTrans_iff_canLe`, `CategoryTheory.PosetEnriched.PCat₂`, `CategoryTheory.PosetEnriched.instBicategoryPCat₂`, `CategoryTheory.PosetEnriched.instStrictBicategoryPCat₂`, `CategoryTheory.PosetEnriched.PCat₂.nonempty_twoHom_iff_canLe`.
- **Opposites and self-enrichment**: `CategoryTheory.PosetEnriched.PCat.op`, `CategoryTheory.PosetEnriched.PFunctor.op`, `CategoryTheory.PosetEnriched.PIso.op`, `CategoryTheory.PosetEnriched.SymMonClosedPoset.selfCat`, `CategoryTheory.PosetEnriched.Presheaf`, `CategoryTheory.PosetEnriched.Copresheaf`, `CategoryTheory.PosetEnriched.yonedaObj`, `CategoryTheory.PosetEnriched.coYonedaObj`.
- **Functor $V$-categories and Yoneda embeddings**: `CategoryTheory.PosetEnriched.PCat.funCat`, `CategoryTheory.PosetEnriched.PFunctor.precompFunctor`, `CategoryTheory.PosetEnriched.PFunctor.postcompFunctor`, `CategoryTheory.PosetEnriched.PIso.funCatCongr`, `CategoryTheory.PosetEnriched.presheafCat`, `CategoryTheory.PosetEnriched.opCopresheafCat`, `CategoryTheory.PosetEnriched.yoneda_hom_eq`, `CategoryTheory.PosetEnriched.coYoneda_hom_eq`, `CategoryTheory.PosetEnriched.yoneda`, `CategoryTheory.PosetEnriched.yoneda_isFullyFaithful`, `CategoryTheory.PosetEnriched.coYoneda`, `CategoryTheory.PosetEnriched.coYoneda_isFullyFaithful`.
- **Canonical benchmark examples**: `CategoryTheory.PosetEnriched.boolTwoCat`, `CategoryTheory.PosetEnriched.boolDiscCat`, `CategoryTheory.PosetEnriched.extIntTwoCat`, `CategoryTheory.PosetEnriched.extIntDiscCat`.

**Sources**: [Kelly 1982](https://openalex.org/W1507692549), *Basic Concepts of Enriched Category Theory*; Rosenthal 1990, *Quantales and their applications*; [Lawvere 1973](https://doi.org/10.1007/bf02924844), *Metric spaces, generalized logic, and closed categories*; [Stubbe 2005](https://doi.org/10.70930/tac/3d34lf7w), *Categorical structures enriched in a quantaloid: categories, distributors and functors*


### Poset-Enriched Specializations: Preorders, Lawvere Metrics, Ultrametrics, and Extended Groups

`PaperLib.CategoryTheory.Enriched.Poset.Specializations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Enriched/Poset/Specializations.lean) · 60 public theorems · 11 definitions · 914 lines

This module formalizes the canonical specializations of `PCat`, `PFunctor`, functor categories, presheaves, copresheaves, and the enriched Yoneda and co-Yoneda embeddings over the four main families of symmetric monoidal closed complete lattices (`boolSMC` / `propSMC`, `ennrealLawvereSMC` / `enatLawvereSMC`, `ennrealCartSMC` / `enatCartSMC`, and `extGroupSMC K`).

**Main declarations**

- **Truth-value bases (`boolSMC`, `propSMC`)**: `CategoryTheory.PosetEnriched.PCat.ofPreorderProp`, `CategoryTheory.PosetEnriched.PCat.ofPreorderBool`, `CategoryTheory.PosetEnriched.boolFunctorEquivOrderHom`, `CategoryTheory.PosetEnriched.propFunctorEquivOrderHom`, `CategoryTheory.PosetEnriched.boolPresheafOrderIsoLowerSet`, `CategoryTheory.PosetEnriched.boolOpCopresheafOrderIsoUpperSet`, `CategoryTheory.PosetEnriched.propPresheafOrderIsoLowerSet`, `CategoryTheory.PosetEnriched.propOpCopresheafOrderIsoUpperSet`, and Yoneda/co-Yoneda identifications with principal lower/upper sets `LowerSet.Iic` and `UpperSet.Ici`.
- **Lawvere metric bases (`ennrealLawvereSMC`, `enatLawvereSMC`)**: `CategoryTheory.PosetEnriched.PCat.ofPseudoEMetricSpace`, `CategoryTheory.PosetEnriched.lawvereCat_id_eq_zero`, `CategoryTheory.PosetEnriched.lawvereCat_triangle`, `CategoryTheory.PosetEnriched.lawvereFunctorEquivLipschitzWith`, `CategoryTheory.PosetEnriched.lawvereFunctor_isFullyFaithful_iff_isometry`, `CategoryTheory.PosetEnriched.lawvereFunctor_isIso_iff_isometry_bijective`, `CategoryTheory.PosetEnriched.lawvereFunctor_canLe_iff`, `CategoryTheory.PosetEnriched.lawvereFunCat_hom`, `CategoryTheory.PosetEnriched.lawvereYoneda_edist_eq`, `CategoryTheory.PosetEnriched.lawvereCoYoneda_edist_eq`, and the symmetric Fréchet/Katětov representation `CategoryTheory.PosetEnriched.frechet_edist_eq_iSup_abs`.
- **Ultrametric bases (`ennrealCartSMC`, `enatCartSMC`)**: `CategoryTheory.PosetEnriched.PCat.ofUltrametric`, `CategoryTheory.PosetEnriched.ultrametricCat_id_eq_zero`, `CategoryTheory.PosetEnriched.ultrametricCat_triangle_max`, `CategoryTheory.PosetEnriched.ultrametricPresheafCat_hom`, `CategoryTheory.PosetEnriched.ultrametricYoneda_hom_eq`, `CategoryTheory.PosetEnriched.ultrametricCoYoneda_hom_eq`.
- **Two-sided extended ordered-group bases (`extGroupSMC K`)**: `CategoryTheory.PosetEnriched.extCat_id_le_iff`, `CategoryTheory.PosetEnriched.extCat_comp_le_iff`, `CategoryTheory.PosetEnriched.extCat_hom_self_eq_zero_or_bot`, `CategoryTheory.PosetEnriched.extFunctor_map_le_iff`, `CategoryTheory.PosetEnriched.extFunctor_canLe_iff`, `CategoryTheory.PosetEnriched.extSelfCat_hom`, `CategoryTheory.PosetEnriched.extSelfCat_hom_coe_self`, `CategoryTheory.PosetEnriched.extSelfCat_hom_bot_self`, `CategoryTheory.PosetEnriched.extSelfCat_hom_top_self`, `CategoryTheory.PosetEnriched.extFunCat_hom`, `CategoryTheory.PosetEnriched.extPresheaf_map_le_iff`, `CategoryTheory.PosetEnriched.extCopresheaf_map_le_iff`, `CategoryTheory.PosetEnriched.extPresheafCat_hom`, `CategoryTheory.PosetEnriched.extOpCopresheafCat_hom`, `CategoryTheory.PosetEnriched.extYoneda_hom_eq`, `CategoryTheory.PosetEnriched.extCoYoneda_hom_eq`.

**Sources**: [Kelly 1982](https://openalex.org/W1507692549), *Basic Concepts of Enriched Category Theory*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Lawvere 1973](https://doi.org/10.1007/bf02924844), *Metric spaces, generalized logic, and closed categories*; [Bonsangue, van Breugel & Rutten 1998](https://doi.org/10.1016/s0304-3975(97)00042-x), *Generalized metric spaces: Completion, topology, and powerdomains via the Yoneda embedding*


### Cocomplete Quantale-Enriched Categories, Continuity, Adjoint Functor Theorem, and Isbell

`PaperLib.CategoryTheory.Enriched.QuantaleCocomplete` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Enriched/QuantaleCocomplete.lean) · 68 public theorems · 22 definitions · 1,470 lines

This module develops weighted colimits and limits, completeness and cocompleteness, enriched continuity and cocontinuity, the `V`-enriched Adjoint Functor Theorem, and the Isbell completion over a commutative unital quantale `V`.

**Main declarations**

- `CategoryTheory.QuantaleEnriched.IsWeightedColimit`, `CategoryTheory.QuantaleEnriched.IsWeightedLimit`, `CategoryTheory.QuantaleEnriched.IsEnrichedTensor`, `CategoryTheory.QuantaleEnriched.IsEnrichedCotensor`, `CategoryTheory.QuantaleEnriched.IsEnrichedSup`, `CategoryTheory.QuantaleEnriched.IsEnrichedInf`
- `CategoryTheory.QuantaleEnriched.IsEnrichedCocomplete`, `CategoryTheory.QuantaleEnriched.IsEnrichedComplete`, `CategoryTheory.QuantaleEnriched.isEnrichedCocomplete_iff_isEnrichedComplete`, `CategoryTheory.QuantaleEnriched.isWeightedColimit_iff_discrete`, `CategoryTheory.QuantaleEnriched.isWeightedLimit_iff_discrete`, `CategoryTheory.QuantaleEnriched.completeLatticeOfEnrichedCocomplete`, `CategoryTheory.QuantaleEnriched.supV`, `CategoryTheory.QuantaleEnriched.infV`, `CategoryTheory.QuantaleEnriched.tensorV`, `CategoryTheory.QuantaleEnriched.cotensorV`, `CategoryTheory.QuantaleEnriched.isEnrichedCocomplete_iff_completeLattice_tensors_cotensors`, `CategoryTheory.QuantaleEnriched.instIsEnrichedCocompleteSelf`, `CategoryTheory.QuantaleEnriched.instIsEnrichedCocompleteEnrichedFunctorSelf`
- `CategoryTheory.QuantaleEnriched.IsEnrichedCocontinuous`, `CategoryTheory.QuantaleEnriched.IsEnrichedContinuous`, `CategoryTheory.QuantaleEnriched.isEnrichedContinuous_iff_exists_left_adjoint`, `CategoryTheory.QuantaleEnriched.isEnrichedCocontinuous_iff_exists_right_adjoint`
- `CategoryTheory.QuantaleEnriched.IsbellCompletion`, `CategoryTheory.QuantaleEnriched.isbellReflector`, `CategoryTheory.QuantaleEnriched.isbellIncl`, `CategoryTheory.QuantaleEnriched.isbellEmbed`

**Sources**: Rosenthal 1990, *Quantales and their applications*; [Kelly 1982](https://openalex.org/W1507692549), *Basic Concepts of Enriched Category Theory*; [Stubbe 2005](https://doi.org/10.70930/tac/3d34lf7w), *Categorical structures enriched in a quantaloid: categories, distributors and functors*; [Stubbe 2006](https://doi.org/10.70930/tac/yrov3qso), *Categorical structures enriched in a quantaloid: tensored and cotensored categories*; [Willerton 2013](https://doi.org/10.70930/tac/rkp3zgxc), *Tight spans, Isbell completions and semi-tropical modules*


### Quantale-Enriched Categories, Presheaves, Kock–Zöberlein Monad, and Isbell Adjunction

`PaperLib.CategoryTheory.Enriched.QuantaleEnriched` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Enriched/QuantaleEnriched.lean) · 75 public theorems · 28 definitions · 1,165 lines

This module develops the foundations of categories enriched over a commutative unital quantale `V` (`[CommMonoid V] [CompleteLattice V] [IsQuantale V]`):

1. **Symmetric monoidal closed structure and well-pointedness**: `V` as a thin symmetric monoidal closed category (`instMonoidalCategory`, `instBraidedCategory`, `instSymmetricCategory`, `instClosed`, `instMonoidalClosed`, scoped in `CategoryTheory.QuantaleEnriched`), together with unconditional well-pointedness `isWellPointed_of_quantale`.
2. **Quantale-enriched categories, functors, and `[A, B]`**: constructors `ofQuantaleHom` and `enrichedFunctorMk`, functor-category hom-objects `natTransObj_eq_iInf`, induced preorder and skeletality (`inducedPreorder`, `skeletal_forgetEnrichment_iff`, `skeletal_forgetEnrichment_enrichedFunctor`), discrete `V`-categories `DiscreteV`, and self-enrichment of `V`.
3. **Enriched downsets (`D A`), Yoneda, and Kock–Zöberlein monad**: contravariant presheaves `Downset V A := EnrichedFunctor V Aᵒᵖ V`, pointwise `CompleteLattice`, Yoneda embedding `yonedaV`, enriched Yoneda lemma (`yonedaV_hom_eq`), functoriality `downsetMap`, down-closure `downClosure`, multiplication `downsetMul`, enriched adjunctions (`IsEnrichedAdjunction`), and the Kock–Zöberlein adjunction chain `D y_A ⊣ μ_A ⊣ y_{D A}`.
4. **Enriched upsets (`U A`) and Isbell adjunction**: covariant presheaf opposite `Upset V A`, contravariant Yoneda `coYonedaV`, Isbell polarity functors `isbellUpper` and `isbellLower`, Isbell adjunction (`isbellAdjunction`), and Yoneda compatibility triangles.

**Main declarations**

- `CategoryTheory.QuantaleEnriched.one_le_rightMulResiduation_iff`, `CategoryTheory.QuantaleEnriched.instMonoidalCategory`, `CategoryTheory.QuantaleEnriched.instBraidedCategory`, `CategoryTheory.QuantaleEnriched.instSymmetricCategory`, `CategoryTheory.QuantaleEnriched.instMonoidalClosed`, `CategoryTheory.QuantaleEnriched.isWellPointed_of_quantale`
- `CategoryTheory.QuantaleEnriched.ofQuantaleHom`, `CategoryTheory.QuantaleEnriched.enrichedFunctorMk`, `CategoryTheory.QuantaleEnriched.enrichedFunctor_ext_obj`, `CategoryTheory.QuantaleEnriched.skeletal_forgetEnrichment_iff`, `CategoryTheory.QuantaleEnriched.one_le_enrichedFunctor_hom_iff`, `CategoryTheory.QuantaleEnriched.natTransObj_eq_iInf`, `CategoryTheory.QuantaleEnriched.DiscreteV`
- `CategoryTheory.QuantaleEnriched.Downset`, `CategoryTheory.QuantaleEnriched.yonedaV`, `CategoryTheory.QuantaleEnriched.downsetMap`, `CategoryTheory.QuantaleEnriched.downClosure`, `CategoryTheory.QuantaleEnriched.downsetMul`, `CategoryTheory.QuantaleEnriched.IsEnrichedAdjunction`, `CategoryTheory.QuantaleEnriched.downsetMap_yonedaV_adj_downsetMul`, `CategoryTheory.QuantaleEnriched.downsetMul_adj_yonedaV`
- `CategoryTheory.QuantaleEnriched.Upset`, `CategoryTheory.QuantaleEnriched.coYonedaV`, `CategoryTheory.QuantaleEnriched.isbellUpper`, `CategoryTheory.QuantaleEnriched.isbellLower`, `CategoryTheory.QuantaleEnriched.isbellAdjunction`

**Sources**: Rosenthal 1990, *Quantales and their applications*; [Kelly 1982](https://openalex.org/W1507692549), *Basic Concepts of Enriched Category Theory*; [Stubbe 2005](https://doi.org/10.70930/tac/3d34lf7w), *Categorical structures enriched in a quantaloid: categories, distributors and functors*; [Lawvere 1973](https://doi.org/10.1007/bf02924844), *Metric spaces, generalized logic, and closed categories*; [Willerton 2013](https://doi.org/10.70930/tac/rkp3zgxc), *Tight spans, Isbell completions and semi-tropical modules*


### Equational Presentation of Cocomplete Quantale-Enriched Categories

`PaperLib.CategoryTheory.Enriched.QuantaleModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Enriched/QuantaleModule.lean) · 44 public theorems · 13 definitions · 688 lines

This module formalizes, under standard Lean axioms, Stubbe's equational presentation of `V`-suplattices (`V-Sup`) as complete join-lattices equipped with an associative, unital, join-preserving action of a commutative unital quantale `V` (`QuantaleModule`), together with their adjoint cotensor calculus, morphisms (`QuantaleModuleHom`), equivalence with skeletal cocomplete `V`-categories, and the canonical models (`V`, `Downset V A`, and `K → V`).

**Main definitions**

- `CategoryTheory.QuantaleEnriched.QuantaleModule`: class equipping a complete lattice `A` with a unital, associative, join-preserving scalar action `tensor : V → A → A`.
- `CategoryTheory.QuantaleEnriched.QuantaleModule.cotensor`: adjoint cotensor operation `v ▷ a = sSup {b : A | tensor v b ≤ a}`.
- `CategoryTheory.QuantaleEnriched.QuantaleModule.hom`: enriched hom-object `hom V a b = sSup {v : V | tensor v a ≤ b}`.
- `CategoryTheory.QuantaleEnriched.QuantaleModule.ofSymmetric`: symmetric constructor for `QuantaleModule` from an adjoint `(tensor, cotensor)` pair.
- `CategoryTheory.QuantaleEnriched.QuantaleModule.toEnrichedCategory`: `V`-category structure on a `QuantaleModule V A` with hom-object `QuantaleModule.hom V`.
- `CategoryTheory.QuantaleEnriched.IsEnrichedCocomplete.toQuantaleModule`: canonical `QuantaleModule` instance induced on any skeletal cocomplete `V`-category.
- `CategoryTheory.QuantaleEnriched.QuantaleModuleHom`: `sSup`- and `tensor`-preserving morphism of `QuantaleModule`s, together with `QuantaleModuleHom.toEnrichedFunctor`.
- `CategoryTheory.QuantaleEnriched.quantaleModuleSelf`, `CategoryTheory.QuantaleEnriched.quantaleModuleDownset`, `CategoryTheory.QuantaleEnriched.quantaleModuleFun`: canonical `QuantaleModule` structures on `V`, `Downset V A`, and `K → V`.

**Main results**

- `CategoryTheory.QuantaleEnriched.QuantaleModule.sSup_cotensor`, `CategoryTheory.QuantaleEnriched.QuantaleModule.cotensor_sInf`: join-to-meet and meet-preservation laws for `QuantaleModule.cotensor`.
- `CategoryTheory.QuantaleEnriched.QuantaleModule.iSup_hom_tensor_eq_self`: recovery identity `⨆ a : A, tensor (hom V a b) a = b`.
- `CategoryTheory.QuantaleEnriched.QuantaleModule.toEnrichedCategory_skeletal`, `CategoryTheory.QuantaleEnriched.QuantaleModule.toEnrichedCategory_isEnrichedCocomplete`: `toEnrichedCategory V A` is skeletal and `V`-cocomplete.
- `CategoryTheory.QuantaleEnriched.isEnrichedCocontinuous_iff_preserves_sSup_tensorV`: an enriched functor between skeletal cocomplete `V`-categories is cocontinuous iff it preserves `sSup` and `tensorV`.
- `CategoryTheory.QuantaleEnriched.supV_downset_eq_downsetMul`: in `Downset V A`, the enriched supremum functor agrees with the Kock–Zöberlein monad multiplication.
- `CategoryTheory.QuantaleEnriched.isWeightedLimit_downset_iff`: pointwise formula for weighted limits in `Downset V A`.

**Sources**: Rosenthal 1990, *Quantales and their applications*; [Kelly 1982](https://openalex.org/W1507692549), *Basic Concepts of Enriched Category Theory*; [Joyal & Tierney 1984](https://doi.org/10.1090/memo/0309), *An extension of the Galois theory of Grothendieck*; [Stubbe 2006](https://doi.org/10.70930/tac/yrov3qso), *Categorical structures enriched in a quantaloid: tensored and cotensored categories*; [Willerton 2013](https://doi.org/10.70930/tac/rkp3zgxc), *Tight spans, Isbell completions and semi-tropical modules*


### Locally Posetal 2-Categories, Poset-Lax Functors, and 2-Meet-Semilattices

`PaperLib.CategoryTheory.Enriched.Quantaloid.LocallyPosetal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Enriched/Quantaloid/LocallyPosetal.lean) · 17 public theorems · 12 definitions · 397 lines

This module formalizes locally posetal (strict) 2-categories via `Prop`-valued monotonicity mixins on poset-enriched hom-sets, together with poset-lax functors, monoidal and dagger compatibility, `2`-meet-semilattices, a strict `Bicategory` bridge, relational instances on `RelCat`, and a non-discrete ordered-monoid witness, all under standard Lean axioms.

**Main definitions**

- `PaperLib.CategoryTheory.LocallyPosetal`: monotonicity of composition on partially ordered hom-sets.
- `PaperLib.CategoryTheory.LocallyPosetalMonoidal`, `PaperLib.CategoryTheory.LocallyPosetalDagger`: monotonicity of monoidal tensor products and daggers.
- `PaperLib.CategoryTheory.LocallyPosetal.Wrap`, `PaperLib.CategoryTheory.LocallyPosetal.LocallyDiscretePoset`: strict bicategory and discrete local-poset wrappers.
- `PaperLib.CategoryTheory.LocallyPosetal.LaxFunctor`: lax `2`-functors between locally posetal `2`-categories (`id_le_mapId`, `mapComp_le`, `map_mono`, `PreservesInf`, `preservesInf_iff`), with identity, composition, and conversion to/from Mathlib's `Bicategory.LaxFunctor` on wrapped strict bicategories.

**Main results**

- `PaperLib.CategoryTheory.LocallyPosetal.Wrap.instBicategory`, `PaperLib.CategoryTheory.LocallyPosetal.Wrap.instStrict`, `PaperLib.CategoryTheory.LocallyPosetal.LaxFunctor.ofBicategory_toBicategory`: strict bicategory realization and round-trip identity for poset-lax functors.
- `PaperLib.CategoryTheory.LocallyPosetal.instSemilatticeInfRelCatHom`, `PaperLib.CategoryTheory.LocallyPosetal.instLocallyPosetalRelCat`, `PaperLib.CategoryTheory.LocallyPosetal.instLocallyPosetalDaggerRelCat`: scoped `LocallyPosetal`, `SemilatticeInf`, and `LocallyPosetalDagger` structures on `RelCat` under `PaperLib.CategoryTheory.LocallyPosetal`.
- `PaperLib.CategoryTheory.LocallyPosetal.boolOrderedMonoid_exists_lt`: concrete non-discrete locally posetal `2`-category on a single-object ordered monoid over `Bool`.

**Sources**: [Freyd & Scedrov 1990](https://doi.org/10.1016/s0924-6509(08)x7003-5), *Categories, Allegories*; [Rosenthal 2014](https://doi.org/10.1201/9781498710404), *The Theory of Quantaloids*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Stubbe 2005](https://doi.org/10.70930/tac/3d34lf7w), *Categorical structures enriched in a quantaloid: categories, distributors and functors*


### The Power-Set Quantaloid (Free Quantaloid) of a Category

`PaperLib.CategoryTheory.Enriched.Quantaloid.PowerSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Enriched/Quantaloid/PowerSet.lean) · 42 public theorems · 6 definitions · 821 lines

This module formalizes the power-set category `PowerSet C` ($\mathcal{P}[\mathbf{C}]$) of a category `C` (also known as the free quantaloid on `C`), whose objects are those of `C`, whose morphisms `A ⟶ B` are subsets (`Set (A ⟶ B)`) of hom-sets of `C`, and whose local partial order is subset inclusion, forming a complete-lattice-enriched `LocallyPosetal` `2`-category (quantaloid), all under standard Lean axioms.

**Main definitions**

- `PaperLib.CategoryTheory.PowerSet`: wrapper around `C` carrying the power-set `2`-category structure, with `Hom A B := PowerSet.Hom A B` wrapping `Set (A.as ⟶ B.as)`.
- `PaperLib.CategoryTheory.PowerSet.singleton`, `PaperLib.CategoryTheory.PowerSet.singletonOf`, `PaperLib.CategoryTheory.PowerSet.singletonFunctor`: singleton subset injection `{f}` as a faithful functor `C ⥤ PowerSet C`.
- `PaperLib.CategoryTheory.PowerSet.subsetTensor`: elementwise tensor product of hom-subsets.

**Main results**

- `PaperLib.CategoryTheory.PowerSet.instCompleteLatticeHom`, `PaperLib.CategoryTheory.PowerSet.instLocallyPosetal`, `PaperLib.CategoryTheory.PowerSet.comp_iSup_left`, `PaperLib.CategoryTheory.PowerSet.comp_iSup_right`: complete-lattice hom-posets, monotone relational-style composition, and arbitrary-join distributivity.
- `PaperLib.CategoryTheory.PowerSet.instMonoidalCategory`, `PaperLib.CategoryTheory.PowerSet.instBraidedCategory`, `PaperLib.CategoryTheory.PowerSet.instSymmetricCategory`, `PaperLib.CategoryTheory.PowerSet.instHasRightDual`, `PaperLib.CategoryTheory.PowerSet.instHasLeftDual`, `PaperLib.CategoryTheory.PowerSet.instRightRigidCategory`, `PaperLib.CategoryTheory.PowerSet.instLeftRigidCategory`, `PaperLib.CategoryTheory.PowerSet.instRigidCategory`, `PaperLib.CategoryTheory.PowerSet.instDaggerCategory`, `PaperLib.CategoryTheory.PowerSet.instDaggerMonoidalCategory`, `PaperLib.CategoryTheory.PowerSet.instDaggerBraidedCategory`, `PaperLib.CategoryTheory.PowerSet.instDaggerCompactClosed`, `PaperLib.CategoryTheory.PowerSet.instLocallyPosetalMonoidal`, `PaperLib.CategoryTheory.PowerSet.instLocallyPosetalDagger`: lifted categorical, monoidal, braided, rigid, compact closed, and dagger structures on `PowerSet C`.
- `PaperLib.CategoryTheory.PowerSet.exists_strict_order_powerSet_relProd`, `PaperLib.CategoryTheory.PowerSet.exists_comp_inf_strict_powerSet_relProd`: concrete witnesses showing strict hom-poset ordering (`⊥ < 𝟙 X < ⊤`) and non-distributivity of composition over binary meets (`(S₁ ⊓ S₂) ≫ T < (S₁ ≫ T) ⊓ (S₂ ≫ T)`).

**Sources**: [Rosenthal 2014](https://doi.org/10.1201/9781498710404), *The Theory of Quantaloids*; [Freyd & Scedrov 1990](https://doi.org/10.1016/s0924-6509(08)x7003-5), *Categories, Allegories*; [Stubbe 2005](https://doi.org/10.70930/tac/3d34lf7w), *Categorical structures enriched in a quantaloid: categories, distributors and functors*


### Well-Pointed Monoidal Bases, Enriched Representable Functors, and Faithful Enriched Functors

`PaperLib.CategoryTheory.Enriched.Representable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Enriched/Representable.lean) · 97 public theorems · 21 definitions · 939 lines

This module develops foundational infrastructure for enriched categories over a monoidal or monoidal closed base category `V`:

1. **Well-pointed monoidal categories, `U`-discrete units, and constructs with function spaces** (`CategoryTheory.IsWellPointed`, `CategoryTheory.IsUDiscreteUnit`, `CategoryTheory.IsFunctionSpaceConstruct`, `CategoryTheory.uDiscreteCoyonedaIso`, `CategoryTheory.IsFunctionSpaceConstruct.ihomEquiv`) and witnesses on `Type u` and `(Type 0)ᵒᵖ`.
2. **Contravariant enriched hom functors, whiskering bridges, and representable `V`-functors** (`CategoryTheory.eYoneda`, `CategoryTheory.eHomEquiv_comp_eHomWhiskerLeft`, `CategoryTheory.eHomEquiv_comp_eHomWhiskerRight`, `CategoryTheory.eHomWhiskerLeft_op`, `CategoryTheory.eHomWhiskerRight_op`, `CategoryTheory.enrichedCoyoneda`, `CategoryTheory.enrichedYoneda`).
3. **`V`-faithful and `V`-fully-faithful `V`-functors and unique factorization** (`CategoryTheory.EnrichedFunctor.IsFaithful`, `CategoryTheory.EnrichedFunctor.IsFullyFaithful`, `CategoryTheory.EnrichedFunctor.IsFaithful.faithful_forget`, `CategoryTheory.EnrichedFunctor.liftOfFaithful`, `CategoryTheory.EnrichedFunctor.existsUnique_of_isFaithful`) and witnesses over `Type 0`.

**Main declarations**

- `CategoryTheory.IsWellPointed`, `CategoryTheory.IsWellPointed.hom_ext`, `CategoryTheory.isWellPointed_iff_forall_hom_ext`
- `CategoryTheory.IsUDiscreteUnit`, `CategoryTheory.uDiscreteHomEquiv`, `CategoryTheory.uDiscreteCoyonedaIso`, `CategoryTheory.uDiscreteCoyonedaIsoOfUnique`, `CategoryTheory.IsUDiscreteUnit.isWellPointed`
- `CategoryTheory.IsFunctionSpaceConstruct`, `CategoryTheory.IsFunctionSpaceConstruct.coyonedaIso`, `CategoryTheory.IsFunctionSpaceConstruct.isWellPointed`, `CategoryTheory.IsFunctionSpaceConstruct.ihomEquiv`
- `CategoryTheory.eYoneda`, `CategoryTheory.enrichedCoyoneda`, `CategoryTheory.enrichedYoneda`
- `CategoryTheory.EnrichedFunctor.IsFaithful`, `CategoryTheory.EnrichedFunctor.IsFullyFaithful`, `CategoryTheory.EnrichedFunctor.liftOfFaithful`, `CategoryTheory.EnrichedFunctor.existsUnique_of_isFaithful`

**Sources**: [Kelly 1982](https://openalex.org/W1507692549), *Basic Concepts of Enriched Category Theory*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Eilenberg & Kelly 1966](https://doi.org/10.1007/978-3-642-99902-4_22), *Closed categories*


### Enriched Tensors, Cotensors, and Closure Properties of Enriched Monos and Epis

`PaperLib.CategoryTheory.Enriched.TensorCotensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Enriched/TensorCotensor.lean) · 58 public theorems · 13 definitions · 780 lines

Building on `PaperLib.CategoryTheory.Enriched.ConicalLimit`, this module develops enriched cotensors (powers) and enriched tensors (copowers) over a monoidal closed base category `V`, together with categorical closure properties of `V`-monomorphisms and `V`-epimorphisms:

1. **Enriched cotensors and enriched tensors** (`CategoryTheory.Enriched.EnrichedCotensor`, `CategoryTheory.Enriched.EnrichedTensor`, `CategoryTheory.Enriched.IsNaturalEnrichedCotensor`, `CategoryTheory.Enriched.IsNaturalEnrichedTensor`, `CategoryTheory.Enriched.IsCotensorMap`, `CategoryTheory.Enriched.IsTensorMap`, `CategoryTheory.Enriched.ClosedUnderTensors`, `CategoryTheory.Enriched.ClosedUnderCotensors`): universal hom-equivalences, functoriality, and uniqueness of induced cotensor and tensor maps.
2. **Internal currying naturality and self-enrichment models** (`CategoryTheory.Enriched.ihomPreIso`, `CategoryTheory.Enriched.selfEnrichedTensor`, `CategoryTheory.Enriched.selfEnrichedCotensor`): natural enriched tensor `W ⊗ A` and natural enriched cotensor `(ihom W).obj A` when a braided monoidal closed category `V` is enriched over itself.
3. **Closure of `enrichedMono` and `enrichedEpi` and concrete `Fin 3` witnesses**: closure of `IsEnrichedMono` and `enrichedMono` under identities, isomorphisms, composition, cancellation, conical pullbacks, and cotensors (`CategoryTheory.Enriched.closedUnderCotensors_enrichedMono`); closure of `IsEnrichedEpi` and `enrichedEpi` under identities, isomorphisms, composition, cancellation, and tensors (`CategoryTheory.Enriched.closedUnderTensors_enrichedEpi`); and concrete non-vacuity and non-tautology witnesses on `Fin 3` over `Type 0`.

**Main declarations**

- `CategoryTheory.Enriched.EnrichedCotensor`, `CategoryTheory.Enriched.IsNaturalEnrichedCotensor`, `CategoryTheory.Enriched.EnrichedCotensor.homEquiv`, `CategoryTheory.Enriched.IsCotensorMap`
- `CategoryTheory.Enriched.EnrichedTensor`, `CategoryTheory.Enriched.IsNaturalEnrichedTensor`, `CategoryTheory.Enriched.EnrichedTensor.homEquiv`, `CategoryTheory.Enriched.IsTensorMap`
- `CategoryTheory.Enriched.ClosedUnderTensors`, `CategoryTheory.Enriched.ClosedUnderCotensors`
- `CategoryTheory.Enriched.selfEnrichedTensor`, `CategoryTheory.Enriched.selfEnrichedCotensor`
- `CategoryTheory.Enriched.closedUnderCotensors_enrichedMono`, `CategoryTheory.Enriched.closedUnderTensors_enrichedEpi`

**Sources**: [Kelly 1982](https://openalex.org/W1507692549), *Basic Concepts of Enriched Category Theory*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Dubuc 1970](https://doi.org/10.1007/bfb0060485), *Kan extensions in Enriched Category Theory*


### Global Enriched Tensoring and Cotensoring Structures

`PaperLib.CategoryTheory.Enriched.Tensored` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Enriched/Tensored.lean) · 31 public theorems · 10 definitions · 508 lines

Building on `PaperLib.CategoryTheory.Enriched.TensorCotensor`, this module develops global functorial tensoring (copowering) and cotensoring (powering) structures on a `V`-enriched ordinary category `B` over a monoidal closed base category `V`:

1. **Global enriched tensoring** (`CategoryTheory.Enriched.EnrichedTensorStructure`): a bifunctor `tensor : V ⥤ B ⥤ B` equipped with natural representation isomorphisms `((tensor.obj W).obj A ⟶[V] X) ≅ (ihom W).obj (A ⟶[V] X)` in `X`, `A`, and `W`, recovering pointwise natural enriched tensors (`toEnrichedTensor`, `isNaturalEnrichedTensor`, `isTensorMap`) and underlying hom-equivalences (`homEquiv`).
2. **Global enriched cotensoring** (`CategoryTheory.Enriched.EnrichedCotensorStructure`): a bifunctor `cotensor : Vᵒᵖ ⥤ B ⥤ B` equipped with natural representation isomorphisms `(A ⟶[V] (cotensor.obj (Opposite.op W)).obj X) ≅ (ihom W).obj (A ⟶[V] X)` in `A`, `X`, and `W`, recovering pointwise natural enriched cotensors (`toEnrichedCotensor`, `isNaturalEnrichedCotensor`, `isCotensorMap`) and underlying hom-equivalences (`homEquiv`).
3. **Compatibility and adjunction** (`CategoryTheory.Enriched.tensorCotensorHomIso`, `CategoryTheory.Enriched.tensorCotensorAdjunction`): whenever `B` admits both an enriched tensor structure `T` and an enriched cotensor structure `K`, the enriched hom-isomorphisms compose to a natural isomorphism `((T.tensor.obj W).obj A ⟶[V] X) ≅ (A ⟶[V] (K.cotensor.obj (op W)).obj X)` and induce an ordinary adjunction `T.tensor.obj W ⊣ K.cotensor.obj (Opposite.op W)` for every weight `W : V`, compatibly with weight morphisms `u : W₁ ⟶ W₂`.
4. **Self-enrichment models** (`CategoryTheory.Enriched.selfEnrichedTensorStructure`, `CategoryTheory.Enriched.selfEnrichedCotensorStructure`, `CategoryTheory.Enriched.tensorCotensorHomIso_self`): every braided monoidal closed category `V` is canonically tensored and cotensored over itself, and its tensor--cotensor comparison isomorphism agrees with `MonoidalClosed.ihomCurryIso`.

**Main definitions**

- `CategoryTheory.Enriched.EnrichedTensorStructure`, `CategoryTheory.Enriched.EnrichedTensorStructure.toEnrichedTensor`, `CategoryTheory.Enriched.EnrichedTensorStructure.homEquiv`: global enriched tensoring structure, extracted pointwise tensor, and underlying hom-equivalence.
- `CategoryTheory.Enriched.EnrichedCotensorStructure`, `CategoryTheory.Enriched.EnrichedCotensorStructure.toEnrichedCotensor`, `CategoryTheory.Enriched.EnrichedCotensorStructure.homEquiv`: global enriched cotensoring structure, extracted pointwise cotensor, and underlying hom-equivalence.
- `CategoryTheory.Enriched.tensorCotensorHomIso`, `CategoryTheory.Enriched.tensorCotensorAdjunction`: comparison isomorphism and induced ordinary adjunction between tensoring and cotensoring.
- `CategoryTheory.Enriched.selfEnrichedTensorStructure`, `CategoryTheory.Enriched.selfEnrichedCotensorStructure`: canonical global self-enriched tensoring and cotensoring structures on a braided monoidal closed category.

**Main results**

- `CategoryTheory.Enriched.EnrichedTensorStructure.isNaturalEnrichedTensor`, `CategoryTheory.Enriched.EnrichedTensorStructure.isTensorMap`: pointwise naturality and induced tensor morphisms for a global enriched tensoring structure.
- `CategoryTheory.Enriched.EnrichedCotensorStructure.isNaturalEnrichedCotensor`, `CategoryTheory.Enriched.EnrichedCotensorStructure.isCotensorMap`: pointwise naturality and induced cotensor morphisms for a global enriched cotensoring structure.
- `CategoryTheory.Enriched.tensorCotensorHomIso_natural_right`, `CategoryTheory.Enriched.tensorCotensorHomIso_natural_left`, `CategoryTheory.Enriched.tensorCotensorHomIso_natural_weight`, `CategoryTheory.Enriched.tensorCotensorAdjunction_homEquiv`, `CategoryTheory.Enriched.tensorCotensorAdjunction_homEquiv_natural_weight`: naturality of the tensor--cotensor comparison isomorphism and mate compatibility in the weight object.
- `CategoryTheory.Enriched.tensorCotensorHomIso_self`: identification of the self-enriched tensor--cotensor comparison isomorphism with `MonoidalClosed.ihomCurryIso`.

**Sources**: [Kelly 1982](https://openalex.org/W1507692549), *Basic Concepts of Enriched Category Theory*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Dubuc 1970](https://doi.org/10.1007/bfb0060485), *Kan extensions in Enriched Category Theory*


