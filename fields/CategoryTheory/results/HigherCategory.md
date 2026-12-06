# Higher Category

Area `PaperLib.CategoryTheory.HigherCategory` of DeepMind's PaperLib: 13 modules, 612 public theorems, 233 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `FunctorBicatEvalInterop/PrecompEvalBridge` | 46 | Interoperability of Precomposition, Evaluation, and Biequivalence on Functor Bicategories |
| `HigherDimensional/Monad/Basic` | 9 | Lax Monad Morphisms, Postcomposition Monads, and the Monad Bicategory |
| `HigherDimensional/Monad/EilenbergMoore` | 21 | Adjunction Right Algebras, Strict Eilenberg–Moore Objects, and Cat Witnesses |
| `HigherDimensional/ProarrowEquipment` | 37 | Companion–Conjoint Calculus and Proarrow Equipments |
| `HigherDimensional/PseudoDoubleCategory` | 11 | Pseudo Double Categories and Symmetric Monoidal Double Categories |
| `JoyalInnerHornSegal/InnerHornNerve` | 26 | Inner Horns, Quasi-Categories, Boardman–Vogt Homotopy, and Nerve Characterization |
| `OmegaCategory/CartesianClosed` | 28 | Cartesian Closure of Single-Sorted Higher Categories |
| `OmegaCategory/EnrichedBaseChange` | 38 | Change-of-Enrichment Inclusions for Single-Sorted Higher Categories |
| `OmegaCategory/LowDimEquiv` | 35 | Low-Dimensional Equivalences for Strict Zero-Categories and One-Categories |
| `Polygraph/Defs` | 102 | Diagrammatic Composition and Single-Step Free Cell Extensions of Strict $n$-Categories |
| `Polygraph/Free` | 84 | Universal Property of Cellular Extensions and Free Strict $n$-Categories |
| `Polygraph/OrderTrace` | 136 | Strict Three-Categories of Monotone Order Traces |
| `Polygraph/Termination` | 39 | Strictness Propagation and Polygraphic Termination via Order Traces |

### Interoperability of Precomposition, Evaluation, and Biequivalence on Functor Bicategories

`PaperLib.CategoryTheory.HigherCategory.FunctorBicatEvalInterop.PrecompEvalBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/HigherCategory/FunctorBicatEvalInterop/PrecompEvalBridge.lean) · 46 public theorems · 10 definitions · 694 lines

This module establishes the formal bridge between pseudofunctor precomposition (`CategoryTheory.Pseudofunctor.precomp`, `precompNatTrans`, `precompNatTransId`, `precompNatTransComp`, `precompNatIso` from `TauCeti.CategoryTheory.Bicategory.FunctorBicategory.Precomp`), precomposition unitors and biequivalences (`precompIdHom`, `precompIdInv`, `precompIdEquiv`, `precompCompHom`, `precompCompInv`, `precompCompEquiv`, `precompBiequivalence` from `TauCeti.CategoryTheory.Bicategory.FunctorBicategory.Biequivalence`), and pointwise evaluation (`TauCeti.CategoryTheory.Pseudofunctor.eval`, `evaluationMap`, `evaluationMap₂`, `evaluationMapId`, `evaluationMapComp`, `evaluation` from `TauCeti.CategoryTheory.Bicategory.FunctorBicategory.Evaluation`).

**Main declarations**

- `CategoryTheory.FunctorBicatColaxInterop.eval_comp_precomp_pseudofunctor_simp`: exact pseudofunctor identity `(precomp C P).comp (eval C x) = eval C (P.obj x)` for any pseudofunctor `P : B ⥤ᵖ B'` and object `x : B`.
- `CategoryTheory.FunctorBicatColaxInterop.evalCompPrecompHom`, `CategoryTheory.FunctorBicatColaxInterop.evalCompPrecompInv`, `CategoryTheory.FunctorBicatColaxInterop.evalCompPrecompEquiv`, `CategoryTheory.FunctorBicatColaxInterop.evalCompPrecompEquiv_counit_inv_as_app`, `CategoryTheory.FunctorBicatColaxInterop.evalCompPrecompEvaluationMapNatIso`, `CategoryTheory.FunctorBicatColaxInterop.evalCompPrecomp_evaluationMap_coh`: explicit internal adjoint equivalence `(precomp C P).comp (eval C x) ≌ eval C (P.obj x)` and natural coherence intertwining `(precomp C P).whiskerLeft (evaluationMap f)` with `evaluationMap (P.map f)`, together with componentwise modification preservation.
- `CategoryTheory.FunctorBicatColaxInterop.precompIdHom_evaluationMap_coh_simp`, `CategoryTheory.FunctorBicatColaxInterop.precompIdInv_evaluationMap_coh_simp`, `CategoryTheory.FunctorBicatColaxInterop.precompCompHom_evaluationMap_coh`, `CategoryTheory.FunctorBicatColaxInterop.precompCompHom_eval_app`, `CategoryTheory.FunctorBicatColaxInterop.precompCompInv_eval_app`: evaluation-naturality coherence and componentwise evaluation for the identity and composite pullback unitors `precompIdHom`, `precompIdInv`, `precompCompHom`, and `precompCompInv`.
- `CategoryTheory.FunctorBicatColaxInterop.precompNatTrans_eval_componentwise_simp`, `CategoryTheory.FunctorBicatColaxInterop.precompNatTransId_eval_app`, `CategoryTheory.FunctorBicatColaxInterop.precompNatTransComp_eval_app`, `CategoryTheory.FunctorBicatColaxInterop.precompBiequivalenceEvalUnitEquiv`, `CategoryTheory.FunctorBicatColaxInterop.precompBiequivalence_eval_unit_app`: componentwise evaluation of `precompNatTrans`, `precompNatTransId`, `precompNatTransComp`, `precompNatIso`, and `precompBiequivalence`.
- `CategoryTheory.FunctorBicatColaxInterop.exists_nontrivial_precomp_eval_bridge`, `CategoryTheory.FunctorBicatColaxInterop.exists_cat_precomp_eval_biequiv_witness`: non-vacuity witnesses on nontrivial indexing categories, `SingleObj`, and `Cat`.

**Sources**: [Johnson & Yau 2021](https://doi.org/10.1093/oso/9780198871378.001.0001), *2-Dimensional Categories*; [Kelly & Street 1974](https://doi.org/10.1007/bfb0063101), *Review of the elements of 2-categories*; [Lack 2010](https://doi.org/10.1007/978-1-4419-1524-5_4), *A 2-categories companion*


### Lax Monad Morphisms, Postcomposition Monads, and the Monad Bicategory

`PaperLib.CategoryTheory.HigherCategory.HigherDimensional.Monad.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/HigherCategory/HigherDimensional/Monad/Basic.lean) · 9 public theorems · 18 definitions · 388 lines

Extending `PaperLib.CategoryTheory.Bicategory.Monad` on the shared canonical carriers `Bicategory.Monad`, `Bicategory.Monad.RightAlgebra`, and `Bicategory.LaxTrans.MonadBicat`, this module develops lax monad morphisms (`Bicategory.LaxMonadHom`), their equivalence with generalized right algebras over `𝟙 x` and with `1`-cells in `LaxTrans.MonadBicat B`, the forgetful pseudofunctor `LaxTrans.MonadBicat.forget`, and postcomposition monads on hom-categories `x ⟶ a`.

**Main declarations**

- `CategoryTheory.Bicategory.LaxMonadHom`, `CategoryTheory.Bicategory.LaxMonadHom.Hom₂`, `CategoryTheory.Bicategory.LaxMonadHom.instCategory`, `CategoryTheory.Bicategory.Monad.RightAlgebra.equivLaxMonadHomId`: lax monad morphisms, monad `2`-cells, and the equivalence `RightAlgebra x t ≌ LaxMonadHom (𝟙 x) t`.
- `CategoryTheory.Bicategory.Monad.postcompMonad`, `CategoryTheory.Bicategory.Monad.rightAlgebraEquivPostcompAlgebra`, `CategoryTheory.Bicategory.Monad.rightAlgebraCatIsoPostcompAlgebra`: postcomposition monad on `x ⟶ a`, equivalence `RightAlgebra x t ≌ (postcompMonad x t).Algebra`, and strict isomorphism in `Cat`.
- `CategoryTheory.Bicategory.LaxTrans.MonadBicat.laxMonadHomEquiv`, `CategoryTheory.Bicategory.LaxTrans.MonadBicat.forget`: equivalence between `LaxMonadHom t s` and `1`-cells in `LaxTrans.MonadBicat B`, and the forgetful pseudofunctor `MonadBicat B ⥤ᵖ B`.

**Sources**: [Street 1972](https://doi.org/10.1016/0022-4049(72)90019-9), *The formal theory of monads*; [Lack & Street 2002](https://doi.org/10.1016/s0022-4049(02)00137-8), *The formal theory of monads II*; [Johnson & Yau 2021](https://doi.org/10.1093/oso/9780198871378.001.0001), *2-Dimensional Categories*


### Adjunction Right Algebras, Strict Eilenberg–Moore Objects, and Cat Witnesses

`PaperLib.CategoryTheory.HigherCategory.HigherDimensional.Monad.EilenbergMoore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/HigherCategory/HigherDimensional/Monad/EilenbergMoore.lean) · 21 public theorems · 27 definitions · 677 lines

Building on `PaperLib.CategoryTheory.Bicategory.Monad` and `PaperLib.CategoryTheory.HigherCategory.HigherDimensional.Monad.Basic`, this module constructs the canonical right `(f ≫ g)`-algebra of an internal adjunction `f ⊣ g`, establishes universal comparison `1`-cells and uniqueness of Eilenberg–Moore objects up to internal equivalence, formalizes strict Eilenberg–Moore objects (`Bicategory.Monad.IsStrictEM`), bridges internal monads in `Cat` with ordinary `CategoryTheory.Monad` instances, and proves existence and `[Nontrivial]` separation witnesses in `Cat`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `CategoryTheory.Bicategory.Adjunction.rightAlgebra`: canonical right `(f ≫ g)`-algebra on `g` generated by an internal adjunction `f ⊣ g`.
- `CategoryTheory.Bicategory.Monad.IsStrictEM`: strict Eilenberg–Moore universality for a generalized right algebra.
- `CategoryTheory.Bicategory.Monad.IsEilenbergMoore.comparison`, `CategoryTheory.Bicategory.Monad.IsEilenbergMoore.comparisonIso`, `CategoryTheory.Bicategory.Monad.IsEilenbergMoore.equivalence`: universal comparison `1`-cells for arbitrary `RightAlgebra x t` and uniqueness of Eilenberg–Moore objects up to internal equivalence.
- `CategoryTheory.Bicategory.Monad.toCatMonad`, `CategoryTheory.Bicategory.Monad.ofCatMonad`: bridge between internal monads in `Cat` and ordinary `CategoryTheory.Monad`s.
- `CategoryTheory.Cat.eilenbergMooreAlgebra`, `CategoryTheory.Cat.idMonadEMCatIso`, `CategoryTheory.Cat.finTwoDualIdEMCatIso`, `CategoryTheory.Cat.finTwoDualZeroEMCatIso`, `CategoryTheory.Cat.discreteFinTwoIdEMEquiv`, `CategoryTheory.Cat.finTwoDualZeroEMEquiv`, `CategoryTheory.Cat.codiscreteFinTwoConst`, `CategoryTheory.Cat.discreteFinTwoConst`: canonical Eilenberg–Moore algebra in `Cat`, `Cat` isomorphisms, and `[Nontrivial]` two-object witnesses.

**Main results**

- `CategoryTheory.Bicategory.Monad.isStrictEM_iff_bijective_and_fullyFaithful`, `CategoryTheory.Bicategory.Monad.instIsEilenbergMooreOfIsStrictEM`: characterization of strict Eilenberg–Moore objects via objectwise bijectivity and full faithfulness, and implication of `IsEilenbergMoore`.
- `CategoryTheory.Bicategory.Monad.algebraPrecompEmComparisonIso`, `CategoryTheory.Bicategory.Monad.emComparisonIdIso`, `CategoryTheory.Bicategory.Monad.IsEilenbergMoore.exists_comparison`, `CategoryTheory.Bicategory.Monad.IsEilenbergMoore.equivalenceForgetIso`: naturality and existence of comparison `1`-cells and forgetful compatibility of the internal equivalence.
- `CategoryTheory.Bicategory.Monad.toCatMonad_ofCatMonad`, `CategoryTheory.Cat.instIsStrictEMEilenbergMooreAlgebra`, `CategoryTheory.Monad.instIsStrictEMCatEilenbergMooreAlgebra`: strict Eilenberg–Moore existence for internal and ordinary monads in `Cat`.
- `CategoryTheory.Cat.not_nonempty_finTwoDualZeroEM_equiv`, `CategoryTheory.Cat.isEilenbergMoore_codiscreteFinTwoConst`, `CategoryTheory.Cat.not_isStrictEM_codiscreteFinTwoConst`, `CategoryTheory.Cat.not_isEilenbergMoore_discreteFinTwoConst`: `[Nontrivial]` separation witnesses distinguishing strict Eilenberg–Moore objects, bicategorical Eilenberg–Moore objects, and non-universal right algebras.

**Sources**: [Street 1972](https://doi.org/10.1016/0022-4049(72)90019-9), *The formal theory of monads*; [Lack & Street 2002](https://doi.org/10.1016/s0022-4049(02)00137-8), *The formal theory of monads II*; [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*


### Companion–Conjoint Calculus and Proarrow Equipments

`PaperLib.CategoryTheory.HigherCategory.HigherDimensional.ProarrowEquipment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/HigherCategory/HigherDimensional/ProarrowEquipment.lean) · 37 public theorems · 28 definitions · 1,025 lines

This module develops companion and conjoint pairs in strict double categories, essential uniqueness and functorial composition of companions and conjoints, the induced horizontal internal adjunction and adjoint equivalence in `CategoryTheory.HorBicat D`, and equipment versus non-equipment separation on `CategoryTheory.RelDouble` and `CategoryTheory.SquareDouble`:

1. **Companions, conjoints, and proarrow equipments**: `PaperLib.CategoryTheory.Companion`, `PaperLib.CategoryTheory.Conjoint`, `PaperLib.CategoryTheory.HasCompanions`, `PaperLib.CategoryTheory.HasConjoints`, and `PaperLib.CategoryTheory.IsProarrowEquipment` axiomatize companion and conjoint pairs and proarrow equipments (strict framed bicategories).
2. **Essential uniqueness, functoriality, and horizontal internal adjunctions**:
- `PaperLib.CategoryTheory.Companion.uniqueIso`, `PaperLib.CategoryTheory.Companion.eq_hom_of_unit`, `PaperLib.CategoryTheory.Conjoint.uniqueIso`, and `PaperLib.CategoryTheory.Conjoint.eq_hom_of_unit` establish essential uniqueness up to unique globular horizontal 2-isomorphism; `PaperLib.CategoryTheory.Companion.id`, `PaperLib.CategoryTheory.Conjoint.id`, `PaperLib.CategoryTheory.Companion.comp`, and `PaperLib.CategoryTheory.Conjoint.comp` establish vertical identity and composition closure.
- `PaperLib.CategoryTheory.companionConjointAdj` constructs the internal adjunction `f_* ⊣ f^*` in `HorBicat D`, upgraded when `f` is a vertical isomorphism (`PaperLib.CategoryTheory.Conjoint.toCompanionInv`, `PaperLib.CategoryTheory.Companion.toConjointInv`) to an explicit internal adjoint equivalence `PaperLib.CategoryTheory.companionConjointIsoEquiv` / `PaperLib.CategoryTheory.companionConjointEquiv`.
3. **Equipments versus non-equipments on nontrivial double categories**:
- `RelDouble` is a nontrivial proarrow equipment (`PaperLib.CategoryTheory.RelDouble.instIsProarrowEquipment`), with graph and cograph relations as companions and conjoints (`PaperLib.CategoryTheory.RelDouble.companion`, `PaperLib.CategoryTheory.RelDouble.conjoint`).
- In `SquareDouble C`, every vertical morphism has a companion (`PaperLib.CategoryTheory.SquareDouble.instHasCompanions`), while `Nonempty (Conjoint f) ↔ IsIso f` (`PaperLib.CategoryTheory.SquareDouble.nonempty_conjoint_iff_isIso`, `PaperLib.CategoryTheory.SquareDouble.hasConjoints_iff_isGroupoid`, `PaperLib.CategoryTheory.SquareDouble.isProarrowEquipment_iff_isGroupoid`), separating `HasCompanions` from `IsProarrowEquipment` on `SquareDouble (Type u)` (`PaperLib.CategoryTheory.SquareDouble.not_hasConjoints_type`, `PaperLib.CategoryTheory.SquareDouble.not_isProarrowEquipment_type`).

**Main definitions**

- `PaperLib.CategoryTheory.Companion`, `PaperLib.CategoryTheory.Conjoint`, `PaperLib.CategoryTheory.HasCompanions`, `PaperLib.CategoryTheory.HasConjoints`, `PaperLib.CategoryTheory.IsProarrowEquipment`: companion pairs, conjoint pairs, and proarrow equipments.
- `PaperLib.CategoryTheory.Companion.id`, `PaperLib.CategoryTheory.Companion.hom`, `PaperLib.CategoryTheory.Companion.uniqueIso`, `PaperLib.CategoryTheory.Companion.comp`, `PaperLib.CategoryTheory.Conjoint.id`, `PaperLib.CategoryTheory.Conjoint.hom`, `PaperLib.CategoryTheory.Conjoint.uniqueIso`, `PaperLib.CategoryTheory.Conjoint.comp`, `PaperLib.CategoryTheory.Conjoint.toCompanionInv`, `PaperLib.CategoryTheory.Companion.toConjointInv`: identity, composition, canonical comparison isomorphisms, and inversion along vertical isomorphisms.
- `PaperLib.CategoryTheory.companionConjointUnit`, `PaperLib.CategoryTheory.companionConjointCounit`, `PaperLib.CategoryTheory.companionConjointAdj`, `PaperLib.CategoryTheory.companionConjointIsoEquiv`, `PaperLib.CategoryTheory.companionConjointEquiv`: horizontal internal adjunction `f_* ⊣ f^*` and adjoint equivalence for vertical isomorphisms.
- `PaperLib.CategoryTheory.RelDouble.companion`, `PaperLib.CategoryTheory.RelDouble.conjoint`, `PaperLib.CategoryTheory.SquareDouble.companion`, `PaperLib.CategoryTheory.SquareDouble.conjointOfIsIso`, `PaperLib.CategoryTheory.SquareDouble.constZeroMap`: companion and conjoint constructions on `RelDouble` and `SquareDouble`.

**Main results**

- `PaperLib.CategoryTheory.isProarrowEquipment_iff`: characterization of `IsProarrowEquipment D` as `HasCompanions D ∧ HasConjoints D`.
- `PaperLib.CategoryTheory.Companion.unit_vComp_hom`, `PaperLib.CategoryTheory.Companion.hom_vComp_counit`, `PaperLib.CategoryTheory.Companion.eq_hom_of_unit`, `PaperLib.CategoryTheory.Conjoint.unit_vComp_hom`, `PaperLib.CategoryTheory.Conjoint.hom_vComp_counit`, `PaperLib.CategoryTheory.Conjoint.eq_hom_of_unit`: essential uniqueness of companions and conjoints.
- `PaperLib.CategoryTheory.RelDouble.instIsProarrowEquipment`, `PaperLib.CategoryTheory.SquareDouble.instHasCompanions`, `PaperLib.CategoryTheory.SquareDouble.nonempty_conjoint_iff_isIso`, `PaperLib.CategoryTheory.SquareDouble.hasConjoints_iff_isGroupoid`, `PaperLib.CategoryTheory.SquareDouble.isProarrowEquipment_iff_isGroupoid`, `PaperLib.CategoryTheory.SquareDouble.not_hasConjoints_type`, `PaperLib.CategoryTheory.SquareDouble.not_isProarrowEquipment_type`: positive equipment and negative separation theorems on nontrivial double categories.

**Sources**: [Shulman 2008](https://doi.org/10.70930/tac/2m83wy59), *Framed bicategories and monoidal fibrations*; [Grandis & Paré 2004](https://openalex.org/W2255305994), *Adjoint for double categories*; [Lack 2010](https://doi.org/10.1007/978-1-4419-1524-5_4), *A 2-categories companion*


### Pseudo Double Categories and Symmetric Monoidal Double Categories

`PaperLib.CategoryTheory.HigherCategory.HigherDimensional.PseudoDoubleCategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/HigherCategory/HigherDimensional/PseudoDoubleCategory.lean) · 11 public theorems · 19 definitions · 952 lines

This module develops pseudo (weak) double categories, the canonical embedding of strict double categories into pseudo double categories, and symmetric monoidal double categories in the sense of Grandis–Paré and Shulman under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Pseudo double categories and canonical strict-to-pseudo embedding**: `PaperLib.CategoryTheory.PseudoDoubleCategory` relaxes the strict horizontal associativity and unit laws of `CategoryTheory.StrictDoubleCategory` to coherent globular horizontal 2-isomorphisms `hAssoc`, `hLeftUnitor`, and `hRightUnitor` (`PaperLib.CategoryTheory.PseudoDoubleCategory.GlobularHorIso`) satisfying naturality with respect to squares together with Mac Lane's triangle and pentagon identities. Every `StrictDoubleCategory D` canonically induces a `PseudoDoubleCategory D` (`PaperLib.CategoryTheory.StrictDoubleCategory.toPseudoDoubleCategory`).
2. **Symmetric monoidal double categories**: `PaperLib.CategoryTheory.SymmetricMonoidalDoubleCategory` extends a pseudo double category with a functorial tensor product and monoidal unit on objects, vertical 1-morphisms, horizontal proarrows, and squares (with horizontal unit proarrow `hId tensorUnit`), giving `D` full symmetric monoidal category axioms on the vertical category (`toMonoidalCategory`, `toSymmetricCategory`), vertically invertible, natural, and coherent proarrow comparison squares (`associatorSq`, `leftUnitorSq`, `rightUnitorSq`, `braidingSq`), and globular horizontal-monoidal interchange and unit comparison 2-isomorphisms (`tensorHCompIso`, `tensorHIdIso`) satisfying Shulman's pseudo double functor and vertical transformation coherence laws.

**Main definitions**

- `PaperLib.CategoryTheory.PseudoDoubleCategory`, `PaperLib.CategoryTheory.PseudoDoubleCategory.GlobularHorSq`, `PaperLib.CategoryTheory.PseudoDoubleCategory.GlobularHorIso`, `PaperLib.CategoryTheory.PseudoDoubleCategory.hAssoc`, `PaperLib.CategoryTheory.PseudoDoubleCategory.hLeftUnitor`, `PaperLib.CategoryTheory.PseudoDoubleCategory.hRightUnitor`: pseudo double categories, globular horizontal 2-cells and 2-isomorphisms, and horizontal coherence isomorphisms.
- `PaperLib.CategoryTheory.StrictDoubleCategory.toPseudoDoubleCategory`: canonical embedding of strict double categories into pseudo double categories.
- `PaperLib.CategoryTheory.SymmetricMonoidalDoubleCategory`, `PaperLib.CategoryTheory.SymmetricMonoidalDoubleCategory.braidingInvSq`, `PaperLib.CategoryTheory.SymmetricMonoidalDoubleCategory.toMonoidalCategory`, `PaperLib.CategoryTheory.SymmetricMonoidalDoubleCategory.toSymmetricCategory`: symmetric monoidal double categories and the induced vertical symmetric monoidal category.

**Main results**

- `PaperLib.CategoryTheory.PseudoDoubleCategory.triangle_globular`, `PaperLib.CategoryTheory.PseudoDoubleCategory.pentagon_globular`: Mac Lane's triangle and pentagon identities in the globular horizontal 2-cell categories.
- `PaperLib.CategoryTheory.SymmetricMonoidalDoubleCategory.braiding_inv_eq_hom`, `PaperLib.CategoryTheory.SymmetricMonoidalDoubleCategory.braidingSq_hom_inv_id`, `PaperLib.CategoryTheory.SymmetricMonoidalDoubleCategory.braidingSq_inv_hom_id`: involution and invertibility of the symmetry braiding on vertical morphisms and proarrows.

**Sources**: [Grandis & Paré 1999](https://www.numdam.org/item/CTGDC_1999__40_3_162_0/), *Limits in double categories*; [Shulman 2008](https://doi.org/10.70930/tac/2m83wy59), *Framed bicategories and monoidal fibrations*; [Baez & Courser 2019](https://doi.org/10.48550/arxiv.1911.04630), *Structured Cospans*


### Inner Horns, Quasi-Categories, Boardman–Vogt Homotopy, and Nerve Characterization

`PaperLib.CategoryTheory.HigherCategory.JoyalInnerHornSegal.InnerHornNerve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/HigherCategory/JoyalInnerHornSegal/InnerHornNerve.lean) · 26 public theorems · 4 definitions · 688 lines

This module develops foundational simplicial results for Joyal quasi-categories (`SSet.Quasicategory`), unique inner horn fillers (`PaperLib.CategoryTheory.HigherCategory.HasUniqueInnerHornFillers`), the Boardman–Vogt homotopy category (`SSet.Truncated.HomotopyCategory₂`), Grothendieck's characterization of nerves of small categories, and groupoid homotopy categories of Kan complexes.

**Main definitions**

- `PaperLib.CategoryTheory.HigherCategory.HasUniqueInnerHornFillers`: predicate asserting that every inner horn `Λ[n + 2, i] ⟶ X` (`0 < i < Fin.last (n + 2)`) extends uniquely to a simplex `Δ[n + 2] ⟶ X`.
- `PaperLib.CategoryTheory.HigherCategory.isoNerveBoardmanVogtOfUniqueInnerHornFillers`: canonical isomorphism `X ≅ nerve (SSet.Truncated.HomotopyCategory₂ ((SSet.truncation 2).obj X))` for any simplicial set `X` with unique inner horn fillers.
- `PaperLib.CategoryTheory.HigherCategory.isoNerveBoardmanVogtOfIsStrictSegal`: specialization of the canonical nerve isomorphism to strict Segal simplicial sets.

**Main results**

- `PaperLib.CategoryTheory.HigherCategory.quasicategory_iff`, `PaperLib.CategoryTheory.HigherCategory.quasicategory_of_iso`, `PaperLib.CategoryTheory.HigherCategory.quasicategory_iff_of_iso`: explicit inner horn-filling characterization and isomorphism invariance for `SSet.Quasicategory`.
- `PaperLib.CategoryTheory.HigherCategory.HasUniqueInnerHornFillers.quasicategory`, `PaperLib.CategoryTheory.HigherCategory.HasUniqueInnerHornFillers.hom_ext_of_innerHorn`, `PaperLib.CategoryTheory.HigherCategory.hasUniqueInnerHornFillers_of_iso`, `PaperLib.CategoryTheory.HigherCategory.hasUniqueInnerHornFillers_of_isStrictSegal`, `PaperLib.CategoryTheory.HigherCategory.hasUniqueInnerHornFillers_stdSimplex`, `PaperLib.CategoryTheory.HigherCategory.nerve_hasUniqueInnerHornFillers`: basic API, isomorphism invariance, and strict Segal / standard simplex / nerve instances for unique inner horn fillers.
- `PaperLib.CategoryTheory.HigherCategory.homMk_surjective_homotopyCategory`, `PaperLib.CategoryTheory.HigherCategory.quasicategory_boardmanVogt_homotopyCategory`: single-edge representation of morphisms in `X.HomotopyCategory` and the Boardman–Vogt homotopy category theorem for quasi-categories.
- `PaperLib.CategoryTheory.HigherCategory.homotopicL_iff_eq_of_uniqueInnerHornFillers`, `PaperLib.CategoryTheory.HigherCategory.homMk_bijective_of_uniqueInnerHornFillers`, `PaperLib.CategoryTheory.HigherCategory.hasUniqueInnerHornFillers_iff_isStrictSegal`, `PaperLib.CategoryTheory.HigherCategory.isStrictSegal_iff_exists_iso_nerve`, `PaperLib.CategoryTheory.HigherCategory.nerveOfCategory_uniqueInnerHornFiller`: Grothendieck's nerve characterization theorem and equivalence with strict Segal simplicial sets.
- `PaperLib.CategoryTheory.HigherCategory.kanComplex_boardmanVogt_isGroupoid`, `PaperLib.CategoryTheory.HigherCategory.kanComplex_homotopyCategory_isGroupoid`: the homotopy categories of any Kan complex are groupoids.
- `PaperLib.CategoryTheory.HigherCategory.not_quasicategory_horn₂₁`: the inner horn `Λ[2, 1]` is not a quasi-category.

**Sources**: [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Riehl & Verity 2022](https://doi.org/10.1017/9781108936880), *Elements of $\infty$-Category Theory*


### Cartesian Closure of Single-Sorted Higher Categories

`PaperLib.CategoryTheory.HigherCategory.OmegaCategory.CartesianClosed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/HigherCategory/OmegaCategory/CartesianClosed.lean) · 28 public theorems · 10 definitions · 700 lines

This module establishes cartesian closure (`CategoryTheory.Closed` and `CategoryTheory.MonoidalClosed`) for the bundled categories `CategoryTheory.OmegaPlusCat`, `CategoryTheory.OmegaCat`, and `CategoryTheory.StrictNCat n` with respect to their chosen finite-product cartesian monoidal structures. All constructions and proofs are carried out under standard Lean axioms:

1. **Currying and Cartesian Closure of `OmegaPlusCat`**: Pointwise currying `PaperLib.CategoryTheory.OmegaPlusCat.curryAt` via universal evaluation out of $2_\omega$, its $\omega^+$-functoriality `PaperLib.CategoryTheory.OmegaPlusCat.isOmegaPlusFunctor_curryAt` into `internalHom A B`, bundled currying and uncurrying morphisms (`PaperLib.CategoryTheory.OmegaPlusCat.curryHom`, `PaperLib.CategoryTheory.OmegaPlusCat.uncurryHom`), their mutual inverses, the hom-set equivalence `PaperLib.CategoryTheory.OmegaPlusCat.curryEquiv`, and the `Closed` and `MonoidalClosed` instances on `OmegaPlusCat`.
2. **Inherited Cartesian Closure of `OmegaCat`**: The cellular internal hom `PaperLib.CategoryTheory.OmegaCat.internalHomObj` ($\mathrm{Cell}([A, B])$), exponential endofunctor `PaperLib.CategoryTheory.OmegaCat.expFunctor`, currying equivalence `PaperLib.CategoryTheory.OmegaCat.curryEquiv` via `forgetCellAdjunction`, `Closed` and `MonoidalClosed` instances on `OmegaCat`, and nontriviality of `internalHomObj A B`.
3. **Inherited Cartesian Closure of `StrictNCat n`**: The $n$-truncated internal hom `PaperLib.CategoryTheory.StrictNCat.internalHomObj` ($|\mathrm{Cell}([A, B])|_n$), exponential endofunctor `PaperLib.CategoryTheory.StrictNCat.expFunctor`, currying equivalence `PaperLib.CategoryTheory.StrictNCat.curryEquiv` via `forgetTruncAdjunction n`, `Closed` and `MonoidalClosed` instances on `StrictNCat n`, and nontriviality of `internalHomObj A B`.

**Main definitions**

- `PaperLib.CategoryTheory.OmegaPlusCat.curryAt`, `PaperLib.CategoryTheory.OmegaPlusCat.uncurryHom`, `PaperLib.CategoryTheory.OmegaPlusCat.curryHom`, `PaperLib.CategoryTheory.OmegaPlusCat.curryEquiv`, `PaperLib.CategoryTheory.OmegaPlusCat.instClosed`, `PaperLib.CategoryTheory.OmegaPlusCat.instMonoidalClosed`: pointwise and bundled currying, hom-set adjunction equivalence, and cartesian closure for `OmegaPlusCat`.
- `PaperLib.CategoryTheory.OmegaCat.internalHomObj`, `PaperLib.CategoryTheory.OmegaCat.expFunctor`, `PaperLib.CategoryTheory.OmegaCat.curryEquiv`, `PaperLib.CategoryTheory.OmegaCat.instClosed`, `PaperLib.CategoryTheory.OmegaCat.instMonoidalClosed`: cellular internal hom, exponential endofunctor, currying equivalence, and cartesian closure for `OmegaCat`.
- `PaperLib.CategoryTheory.StrictNCat.internalHomObj`, `PaperLib.CategoryTheory.StrictNCat.expFunctor`, `PaperLib.CategoryTheory.StrictNCat.curryEquiv`, `PaperLib.CategoryTheory.StrictNCat.instClosed`, `PaperLib.CategoryTheory.StrictNCat.instMonoidalClosed`: $n$-truncated internal hom, exponential endofunctor, currying equivalence, and cartesian closure for `StrictNCat n`.

**Main results**

- `PaperLib.CategoryTheory.OmegaPlusCat.curryAt_eval`, `PaperLib.CategoryTheory.OmegaPlusCat.curryAt_fn`, `PaperLib.CategoryTheory.OmegaPlusCat.isOmegaPlusFunctor_curryAt`, `PaperLib.CategoryTheory.OmegaPlusCat.isOmegaPlusFunctor_uncurry`, `PaperLib.CategoryTheory.OmegaPlusCat.uncurryHom_curryHom`, `PaperLib.CategoryTheory.OmegaPlusCat.curryHom_uncurryHom`, `PaperLib.CategoryTheory.OmegaPlusCat.ihom_eq`, `PaperLib.CategoryTheory.OmegaPlusCat.ihom_obj`: $\omega^+$-functoriality and inverse laws of currying/uncurrying in `OmegaPlusCat`.
- `PaperLib.CategoryTheory.OmegaCat.internalHomObj_carrier`, `PaperLib.CategoryTheory.OmegaCat.internalHomObj_str`, `PaperLib.CategoryTheory.OmegaCat.expFunctor_obj`, `PaperLib.CategoryTheory.OmegaCat.expFunctor_map_fn_val`, `PaperLib.CategoryTheory.OmegaCat.ihom_eq`, `PaperLib.CategoryTheory.OmegaCat.ihom_obj`, `PaperLib.CategoryTheory.OmegaCat.instNontrivialInternalHomObj`: carrier and functor calculus and nontriviality of `OmegaCat.internalHomObj`.
- `PaperLib.CategoryTheory.StrictNCat.internalHomObj_carrier`, `PaperLib.CategoryTheory.StrictNCat.internalHomObj_str`, `PaperLib.CategoryTheory.StrictNCat.expFunctor_obj`, `PaperLib.CategoryTheory.StrictNCat.expFunctor_map_fn_val`, `PaperLib.CategoryTheory.StrictNCat.ihom_eq`, `PaperLib.CategoryTheory.StrictNCat.ihom_obj`, `PaperLib.CategoryTheory.StrictNCat.instNontrivialInternalHomObj`: carrier and functor calculus and nontriviality of `StrictNCat.internalHomObj`.

**Sources**: [Leinster 2004](https://doi.org/10.1017/cbo9780511525896), *Higher Operads, Higher Categories*; [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; Riehl 2017, *Category theory in context*


### Change-of-Enrichment Inclusions for Single-Sorted Higher Categories

`PaperLib.CategoryTheory.HigherCategory.OmegaCategory.EnrichedBaseChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/HigherCategory/OmegaCategory/EnrichedBaseChange.lean) · 38 public theorems · 19 definitions · 678 lines

This module constructs the full and faithful change-of-enrichment inclusion functors from $\omega\text{-}\mathbf{Cat}$-enriched and $n\text{-}\mathbf{Cat}$-enriched categories into $\omega^+\text{-}\mathbf{Cat}$-enriched categories along `CategoryTheory.OmegaCat.forgetToOmegaPlusCat` and `CategoryTheory.StrictNCat.forgetToOmegaPlusCat`, together with the canonical dimension-reindexing equivalence `StrictNCat (1 + n) ≌ StrictNCat (n + 1)`. All results are proved under standard Lean axioms:

1. **Change of Enrichment Along `OmegaCat ⥤ OmegaPlusCat`**: The object wrapper `PaperLib.CategoryTheory.EnrichOmegaToPlus`, its induced `OmegaPlusCat`-enriched category instance `PaperLib.CategoryTheory.instEnrichedCategoryEnrichOmegaToPlus`, functor promotion `PaperLib.CategoryTheory.EnrichOmegaToPlus.mapFunctor`, morphism extraction `PaperLib.CategoryTheory.EnrichOmegaToPlus.unmapHom`, and the full and faithful change-of-enrichment inclusion `PaperLib.CategoryTheory.enrichedOmegaCatForgetToOmegaPlus`.
2. **Change of Enrichment Along `StrictNCat n ⥤ OmegaPlusCat`**: The object wrapper `PaperLib.CategoryTheory.EnrichStrictNCatToPlus`, its induced `OmegaPlusCat`-enriched category instance `PaperLib.CategoryTheory.instEnrichedCategoryEnrichStrictNCatToPlus`, functor promotion `PaperLib.CategoryTheory.EnrichStrictNCatToPlus.mapFunctor`, morphism extraction `PaperLib.CategoryTheory.EnrichStrictNCatToPlus.unmapHom`, and the full and faithful change-of-enrichment inclusion `PaperLib.CategoryTheory.enrichedStrictNCatForgetToOmegaPlus`.
3. **Dimension Reindexing Equivalence**: The canonical equivalence `PaperLib.CategoryTheory.strictOneAddEquivAddOne` between `StrictNCat (1 + n)` and `StrictNCat (n + 1)` induced by `1 + n = n + 1`.

**Main definitions**

- `PaperLib.CategoryTheory.EnrichOmegaToPlus`, `PaperLib.CategoryTheory.instEnrichedCategoryEnrichOmegaToPlus`, `PaperLib.CategoryTheory.EnrichOmegaToPlus.mapFunctor`, `PaperLib.CategoryTheory.EnrichOmegaToPlus.unmapHom`, `PaperLib.CategoryTheory.enrichedOmegaCatForgetToOmegaPlus`, `PaperLib.CategoryTheory.fullyFaithfulEnrichedOmegaCatForgetToOmegaPlus`
- `PaperLib.CategoryTheory.EnrichStrictNCatToPlus`, `PaperLib.CategoryTheory.instEnrichedCategoryEnrichStrictNCatToPlus`, `PaperLib.CategoryTheory.EnrichStrictNCatToPlus.mapFunctor`, `PaperLib.CategoryTheory.EnrichStrictNCatToPlus.unmapHom`, `PaperLib.CategoryTheory.enrichedStrictNCatForgetToOmegaPlus`, `PaperLib.CategoryTheory.fullyFaithfulEnrichedStrictNCatForgetToOmegaPlus`
- `PaperLib.CategoryTheory.strictOneAddEquivAddOne`

**Main results**

- `PaperLib.CategoryTheory.EnrichOmegaToPlus.unmapHom_forget_map`, `PaperLib.CategoryTheory.EnrichOmegaToPlus.forget_map_unmapHom`, `PaperLib.CategoryTheory.instFullEnrichedOmegaCatForgetToOmegaPlus`, `PaperLib.CategoryTheory.instFaithfulEnrichedOmegaCatForgetToOmegaPlus`: round-trip identities and full faithfulness of `enrichedOmegaCatForgetToOmegaPlus`.
- `PaperLib.CategoryTheory.EnrichStrictNCatToPlus.unmapHom_forget_map`, `PaperLib.CategoryTheory.EnrichStrictNCatToPlus.forget_map_unmapHom`, `PaperLib.CategoryTheory.instFullEnrichedStrictNCatForgetToOmegaPlus`, `PaperLib.CategoryTheory.instFaithfulEnrichedStrictNCatForgetToOmegaPlus`: round-trip identities and full faithfulness of `enrichedStrictNCatForgetToOmegaPlus`.
- `PaperLib.CategoryTheory.strictOneAddEquivAddOne_functor_obj_carrier`, `PaperLib.CategoryTheory.strictOneAddEquivAddOne_functor_obj_str`, `PaperLib.CategoryTheory.strictOneAddEquivAddOne_functor_map`, `PaperLib.CategoryTheory.strictOneAddEquivAddOne_inverse_obj_carrier`, `PaperLib.CategoryTheory.strictOneAddEquivAddOne_inverse_obj_str`, `PaperLib.CategoryTheory.strictOneAddEquivAddOne_inverse_map`: componentwise preservation laws for `strictOneAddEquivAddOne`.

**Sources**: [Morrison & Penneys 2017](https://doi.org/10.1093/imrn/rnx217), *Monoidal Categories Enriched in Braided Monoidal Categories*; Riehl 2017, *Category theory in context*; [Riehl & Verity 2022](https://doi.org/10.1017/9781108936880), *Elements of $\infty$-Category Theory*


### Low-Dimensional Equivalences for Strict Zero-Categories and One-Categories

`PaperLib.CategoryTheory.HigherCategory.OmegaCategory.LowDimEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/HigherCategory/OmegaCategory/LowDimEquiv.lean) · 35 public theorems · 17 definitions · 703 lines

This module establishes, under standard Lean axioms, the low-dimensional categorical equivalences linking Street's single-sorted strict $0$-categories and strict $1$-categories (`CategoryTheory.StrictNCat 0` and `CategoryTheory.StrictNCat 1`) to standard multi-sorted categorical structures in `Mathlib`:

1. **Strict $0$-Categories and Sets (`StrictNCat.{u} 0 ≌ Type u`)**: Every single-sorted strict $0$-category has discrete operations at all levels (`CategoryTheory.isStrictNCat_zero_iff_eq_discrete`), and every function between strict $0$-categories is an $\omega^+$-functor (`PaperLib.CategoryTheory.isOmegaPlusFunctor_of_strictZeroCat`), yielding the forgetful functor `PaperLib.CategoryTheory.strictZeroCatToType`, the discrete functor `PaperLib.CategoryTheory.typeToStrictZeroCat`, and the canonical equivalence `PaperLib.CategoryTheory.strictZeroCatEquivType : StrictNCat.{u} 0 ≌ Type u`.
2. **Strict $1$-Categories and Small Categories (`StrictNCat.{u} 1 ≌ Cat.{u, u}`)**: Extracting the small category of $0$-cells `PaperLib.CategoryTheory.StrictNCat.ZeroCellObj X` and $1$-morphisms `PaperLib.CategoryTheory.StrictNCat.ZeroCellHom` from `X : StrictNCat.{u} 1` defines `PaperLib.CategoryTheory.strictOneCatToCat : StrictNCat.{u} 1 ⥤ Cat.{u, u}`, while promoting `CategoryTheory.StreetOneCat.ofCategory C` on `CategoryTheory.ArrowSigma C` defines `PaperLib.CategoryTheory.StrictNCat.ofCategory` and `PaperLib.CategoryTheory.catToStrictOneCat : Cat.{u, u} ⥤ StrictNCat.{u} 1`, assembling into the canonical equivalence `PaperLib.CategoryTheory.strictOneCatEquivCat : StrictNCat.{u} 1 ≌ Cat.{u, u}`.

**Main definitions**

- `PaperLib.CategoryTheory.strictZeroCatToType`, `PaperLib.CategoryTheory.typeToStrictZeroCat`, `PaperLib.CategoryTheory.strictZeroCatEquivType`: functors and equivalence `StrictNCat.{u} 0 ≌ Type u`.
- `PaperLib.CategoryTheory.StrictNCat.ZeroCellObj`, `PaperLib.CategoryTheory.StrictNCat.ZeroCellHom`, `PaperLib.CategoryTheory.StrictNCat.instCategoryZeroCell`, `PaperLib.CategoryTheory.StrictNCat.mapZeroCellFunctor`, `PaperLib.CategoryTheory.strictOneCatToCat`: extracted small category of $0$-cells and $1$-cells of a strict $1$-category and its functor to `Cat`.
- `PaperLib.CategoryTheory.StrictNCat.ofCategory`, `PaperLib.CategoryTheory.catToStrictOneCat`: total-arrow promotion of a small category to `StrictNCat 1` and its functor from `Cat`.
- `PaperLib.CategoryTheory.strictOneCatUnitIsoCore`, `PaperLib.CategoryTheory.strictOneCatUnitIsoComp`, `PaperLib.CategoryTheory.strictOneCatCounitFunctor`, `PaperLib.CategoryTheory.strictOneCatCounitInvFunctor`, `PaperLib.CategoryTheory.strictOneCatCounitIsoComp`, `PaperLib.CategoryTheory.strictOneCatUnitIso`, `PaperLib.CategoryTheory.strictOneCatCounitIso`, `PaperLib.CategoryTheory.strictOneCatEquivCat`: unit and counit natural isomorphisms and the equivalence `StrictNCat.{u} 1 ≌ Cat.{u, u}`.

**Main results**

- `PaperLib.CategoryTheory.isOmegaPlusFunctor_of_strictZeroCat`, `PaperLib.CategoryTheory.strictZeroCatEquivType_unitIso_hom_app_fn`, `PaperLib.CategoryTheory.strictZeroCatEquivType_unitIso_inv_app_fn`, `PaperLib.CategoryTheory.strictZeroCatEquivType_counitIso_hom_app`, `PaperLib.CategoryTheory.strictZeroCatEquivType_counitIso_inv_app`, `PaperLib.CategoryTheory.instIsEquivalenceStrictZeroCatToType`, `PaperLib.CategoryTheory.instIsEquivalenceTypeToStrictZeroCat`: functoriality, unit/counit evaluations, and equivalence instances for `StrictNCat.{u} 0 ≌ Type u`.
- `PaperLib.CategoryTheory.StrictNCat.zeroCell_id_val`, `PaperLib.CategoryTheory.StrictNCat.zeroCell_comp_val`, `PaperLib.CategoryTheory.StrictNCat.zeroCell_eqToHom_val`, `PaperLib.CategoryTheory.StrictNCat.zeroCell_eqToHom_comp_val`, `PaperLib.CategoryTheory.StrictNCat.zeroCell_comp_eqToHom_val`, `PaperLib.CategoryTheory.StrictNCat.mapZeroCellFunctor_id`, `PaperLib.CategoryTheory.StrictNCat.mapZeroCellFunctor_comp`: cell-level categorical calculus on `ZeroCellObj`.
- `PaperLib.CategoryTheory.StrictNCat.ofCategory_carrier`, `PaperLib.CategoryTheory.StrictNCat.ofCategory_str`, `PaperLib.CategoryTheory.StrictNCat.isStreetOneFunctor_zeroCellVal`, `PaperLib.CategoryTheory.StrictNCat.isOmegaPlusFunctor_zeroCellVal`, `PaperLib.CategoryTheory.StrictNCat.ofCategory_hom_dom`, `PaperLib.CategoryTheory.StrictNCat.ofCategory_hom_cod`, `PaperLib.CategoryTheory.strictOneCatCounit_hom_inv`, `PaperLib.CategoryTheory.strictOneCatCounit_inv_hom`, `PaperLib.CategoryTheory.instIsEquivalenceStrictOneCatToCat`, `PaperLib.CategoryTheory.instIsEquivalenceCatToStrictOneCat`: endpoint calculus, strict mutually inverse counit functors, and equivalence instances for `StrictNCat.{u} 1 ≌ Cat.{u, u}`.
- `PaperLib.CategoryTheory.StrictNCat.instNontrivialZeroCellObjOfCategory`, `PaperLib.CategoryTheory.StrictNCat.mapZeroCellFunctor_catToStrictOneCat_ne_id`: nontriviality preservation and non-identity endofunctor transport on `ZeroCellObj (ofCategory C)`.

**Sources**: [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Leinster 2004](https://doi.org/10.1017/cbo9780511525896), *Higher Operads, Higher Categories*


### Diagrammatic Composition and Single-Step Free Cell Extensions of Strict $n$-Categories

`PaperLib.CategoryTheory.HigherCategory.Polygraph.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/HigherCategory/Polygraph/Defs.lean) · 102 public theorems · 27 definitions · 1,471 lines

This module develops diagrammatic composition and graded identity promotion on Street's single-sorted $\omega^+$-categories (`CategoryTheory.StreetOmegaPlusCat`), followed by the explicit syntactic construction of the single-step cellular extension `PaperLib.CategoryTheory.AdjoinCells` freely adjoining a family of $(m + 1)$-generators to a single-sorted strict $m$-category:

1. **Diagrammatic Composition and Graded Identity Promotion**: Left-to-right composition `PaperLib.CategoryTheory.StreetOmegaPlusCat.dcomp` ($a \star_n b = b *_n a$ for $t_n(a) = s_n(b)$) with its full suite of boundary, associativity, unit, middle-four interchange, cellularity, and functoriality laws, together with graded identity promotion `PaperLib.CategoryTheory.StreetOmegaPlusCat.idCell` between truncation subobjects `StreetOmegaPlusCat.TruncSub`.
2. **Single-Step Cellular Extensions (`AdjoinCells`)**: Well-formed raw pasting expressions (`PaperLib.CategoryTheory.RawExtCell`, `PaperLib.CategoryTheory.WFCell`) generated by cells of a strict $m$-category `D` and globular $(m + 1)$-generators `G`, modulo the congruence `PaperLib.CategoryTheory.ExtAxRel` encoding lower-level composition in `D`, associativity, local units, and middle-four interchange. We equip the quotient `PaperLib.CategoryTheory.AdjoinCells` with its canonical `StreetOmegaPlusCat` structure (`AdjoinCells.cat`) and `IsStrictNCat (m + 1)` instance, and establish functoriality and injectivity of `AdjoinCells.ofOld` together with non-degeneracy and injectivity of `AdjoinCells.ofGen` via an additive generator-counting invariant.

**Main definitions**

- `PaperLib.CategoryTheory.StreetOmegaPlusCat.dcomp`, `PaperLib.CategoryTheory.StreetOmegaPlusCat.idCell`: diagrammatic $n$-composition and graded identity promotion on Street $\omega^+$-categories.
- `PaperLib.CategoryTheory.RawExtCell`, `PaperLib.CategoryTheory.WFCell`, `PaperLib.CategoryTheory.ExtAxRel`: syntactic raw cells, well-formed pasting expressions, and higher-categorical congruence relation.
- `PaperLib.CategoryTheory.AdjoinCells`, `PaperLib.CategoryTheory.AdjoinCells.ofOld`, `PaperLib.CategoryTheory.AdjoinCells.ofGen`, `PaperLib.CategoryTheory.AdjoinCells.cat`, `PaperLib.CategoryTheory.AdjoinCells.instIsStrictNCatSucc`: single-step free cellular extension and its strict $(m + 1)$-category structure.

**Main results**

- `PaperLib.CategoryTheory.StreetOmegaPlusCat.dcomp_assoc`, `PaperLib.CategoryTheory.StreetOmegaPlusCat.dcomp_interchange`, `PaperLib.CategoryTheory.StreetOmegaPlusCat.isNCell_dcomp`, `PaperLib.CategoryTheory.StreetOmegaPlusCat.of_pred_glob`: algebraic laws for diagrammatic composition and globularity propagation.
- `PaperLib.CategoryTheory.AdjoinCells.term_induction`, `PaperLib.CategoryTheory.AdjoinCells.ofOld_isOmegaPlusFunctor`, `PaperLib.CategoryTheory.AdjoinCells.ofOld_injective`, `PaperLib.CategoryTheory.AdjoinCells.not_isNCell_ofGen`, `PaperLib.CategoryTheory.AdjoinCells.ofGen_ne_ofOld`, `PaperLib.CategoryTheory.AdjoinCells.ofGen_injective`: structural induction, functoriality, embedding injectivity, and generator non-degeneracy for `AdjoinCells`.

**Sources**: [Street 1976](https://doi.org/10.1016/0022-4049(76)90013-x), *Limits indexed by category-valued 2-functors*; [Métayer 2003](https://doi.org/10.70930/tac/867l8axg), *Resolutions by Polygraphs*; [Guiraud 2006](https://doi.org/10.1016/j.jpaa.2005.10.011), *Termination orders for three-dimensional rewriting*


### Universal Property of Cellular Extensions and Free Strict $n$-Categories

`PaperLib.CategoryTheory.HigherCategory.Polygraph.Free` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/HigherCategory/Polygraph/Free.lean) · 84 public theorems · 25 definitions · 1,037 lines

This module establishes the universal property (freeness) of the single-step cellular extension `PaperLib.CategoryTheory.AdjoinCells`, constructs iterated Burroni $n$-polygraphs ($n$-computads) and their free single-sorted strict $n$-categories (`PaperLib.CategoryTheory.Polygraph`), and identifies the free strict $1$-category on the one-wire $1$-polygraph with $(\mathbb{N}, +, 0)$:

1. **Boundary Projections and Lower-Cell Characterizations (`AdjoinCells`)**: Evaluation of `AdjoinCells.srcX`/`tgtX` on base cells and generators, and characterization of $k$-cells ($k \le m$) in `AdjoinCells.cat` as promoted $k$-cells of `D`.
2. **Universal Property of `AdjoinCells`**: Universal lifting `AdjoinCells.lift`, functoriality (`lift_isOmegaPlusFunctor_of_isNCell`, `lift_isOmegaPlusFunctor`), uniqueness (`hom_ext`), and `AdjoinCells.strictNCatHomEquiv`.
3. **Iterated Burroni $n$-Polygraphs and Free Strict $n$-Categories**: Inductive $n$-polygraphs `Polygraph n` with `FreeCat`, `freeCatStr`, `freeStrictNCat`, `zero`, `extend`, `extendOne`, `extendSucc`, `ofOld`, `ofGen`, `extendLift`, `extend_hom_ext`.
4. **Additive Monoids and the One-Wire $1$-Polygraph (`oneWirePolygraph ≅ ℕ`)**: `StreetOneCat.ofAddMonoid`, `natAddOmegaCat`, `oneWireCell`, `oneWireArity`, `oneWireEquivNat`, and `oneWireStrictNCatIso`.

**Main definitions**

- `PaperLib.CategoryTheory.AdjoinCells.lift`, `PaperLib.CategoryTheory.AdjoinCells.strictNCatHomEquiv`: universal lift and hom-set equivalence for single-step cellular extensions.
- `PaperLib.CategoryTheory.Polygraph`, `PaperLib.CategoryTheory.Polygraph.FreeCat`, `PaperLib.CategoryTheory.Polygraph.freeCatStr`, `PaperLib.CategoryTheory.Polygraph.instIsStrictNCatFreeCat`, `PaperLib.CategoryTheory.Polygraph.freeStrictNCat`, `PaperLib.CategoryTheory.Polygraph.zero`, `PaperLib.CategoryTheory.Polygraph.extend`, `PaperLib.CategoryTheory.Polygraph.extendOne`, `PaperLib.CategoryTheory.Polygraph.extendSucc`, `PaperLib.CategoryTheory.Polygraph.ofOld`, `PaperLib.CategoryTheory.Polygraph.ofGen`, `PaperLib.CategoryTheory.Polygraph.extendLift`: inductive $n$-polygraphs and their free strict $n$-categories.
- `PaperLib.CategoryTheory.StreetOneCat.ofAddMonoid`, `PaperLib.CategoryTheory.natAddOmegaCat`, `PaperLib.CategoryTheory.oneWirePolygraph`, `PaperLib.CategoryTheory.oneWireCell`, `PaperLib.CategoryTheory.oneWireArity`, `PaperLib.CategoryTheory.oneWireEquivNat`, `PaperLib.CategoryTheory.oneWireStrictNCatIso`: additive monoid $1$-categories and the one-wire $1$-polygraph.

**Main results**

- `PaperLib.CategoryTheory.AdjoinCells.srcX_ofOld`, `PaperLib.CategoryTheory.AdjoinCells.tgtX_ofOld`, `PaperLib.CategoryTheory.AdjoinCells.srcX_ofGen`, `PaperLib.CategoryTheory.AdjoinCells.tgtX_ofGen`, `PaperLib.CategoryTheory.AdjoinCells.isNCell_ofOld_iff`, `PaperLib.CategoryTheory.AdjoinCells.isNCell_self_iff_exists_ofOld`, `PaperLib.CategoryTheory.AdjoinCells.isNCell_le_iff`: boundary projections and lower-cell characterizations.
- `PaperLib.CategoryTheory.AdjoinCells.lift_ofOld`, `PaperLib.CategoryTheory.AdjoinCells.lift_ofGen`, `PaperLib.CategoryTheory.AdjoinCells.lift_dcomp`, `PaperLib.CategoryTheory.AdjoinCells.lift_isOmegaPlusFunctor_of_isNCell`, `PaperLib.CategoryTheory.AdjoinCells.lift_isOmegaPlusFunctor`, `PaperLib.CategoryTheory.AdjoinCells.hom_ext`: universal property of `AdjoinCells`.
- `PaperLib.CategoryTheory.Polygraph.extendLift_isOmegaPlusFunctor`, `PaperLib.CategoryTheory.Polygraph.extend_hom_ext`: universal property of iterated polygraph extensions.

**Sources**: [Street 1976](https://doi.org/10.1016/0022-4049(76)90013-x), *Limits indexed by category-valued 2-functors*; [Métayer 2003](https://doi.org/10.70930/tac/867l8axg), *Resolutions by Polygraphs*; [Guiraud 2006](https://doi.org/10.1016/j.jpaa.2005.10.011), *Termination orders for three-dimensional rewriting*


### Strict Three-Categories of Monotone Order Traces

`PaperLib.CategoryTheory.HigherCategory.Polygraph.OrderTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/HigherCategory/Polygraph/OrderTrace.lean) · 136 public theorems · 23 definitions · 1,181 lines

This module constructs the single-sorted strict $3$-category of monotone order traces over any nonempty partially ordered set `W`, establishes its strict non-identity preservation law across all compositions, and proves well-foundedness and quantitative finite-chain bounds for strict $2$-cell reductions:

1. **Strict Non-Identity Preservation (`PaperLib.CategoryTheory.StreetOmegaPlusCat.PreservesStrictNonId`)**: `PreservesStrictNonId D n` states that no $k$-composite ($k \le n$) of a non-$n$-cell collapses to an $n$-cell.
2. **Order-Trace Cells and Strictly Pointwise Order (`OrderTraceCell`, `OrderTraceMap`)**: Cells `PaperLib.CategoryTheory.OrderTraceCell W` carry `arity : ℕ` and strictly monotone self-maps `srcMap, tgtMap` of `Fin arity → W` with `tgtMap = srcMap ∨ ∀ x, tgtMap x < srcMap x`. For `[Nonempty W]`, `<₂` (`PaperLib.CategoryTheory.OrderTraceCell.StrictPtwLT`) is irreflexive and asymmetric, equipping bundled $2$-cells `PaperLib.CategoryTheory.OrderTraceMap W n` with a genuine `PartialOrder`.
3. **Single-Sorted Strict $3$-Category (`orderTraceCat`, `orderTraceCatObj`)**: Cartesian wire product (`comp 0`), sequential composition (`comp 1`), and vertical reduction transitivity (`comp 2`) form `PaperLib.CategoryTheory.orderTraceCat W` with `CategoryTheory.IsStrictNCat 3 (orderTraceCat W)`, bundled object `PaperLib.CategoryTheory.orderTraceCatObj W : CategoryTheory.StrictNCat.{u} 3`, and `PaperLib.CategoryTheory.orderTraceCat_preservesStrictNonId`.
4. **Well-Foundedness, Finite-Chain Cardinality Bounds, and `ℕ` Witnesses**: Under `[WellFoundedLT W]`, `<₂` on `OrderTraceMap W n` is well-founded (`PaperLib.CategoryTheory.orderTrace_lt₂_wellFounded`). Under finite strict initial segments `{ w : W | w < w₀ }.Finite`, every $m$-step `<₂`-decreasing chain satisfies `m ≤ { y : Fin n → W | y < c 0 x₀ }.ncard` and `m + 1 ≤ ∏ i : Fin n, ({ w : W | w < c 0 x₀ i }.ncard + 1)`, with sharpness and wire-swap whiskering witnesses on `orderTraceCat ℕ`.

**Main definitions**

- `PaperLib.CategoryTheory.StreetOmegaPlusCat.PreservesStrictNonId`: strict non-identity preservation predicate under $k$-composition ($k \le n$).
- `PaperLib.CategoryTheory.OrderTraceCell`, `PaperLib.CategoryTheory.OrderTraceCell.StrictPtwLT`, `PaperLib.CategoryTheory.OrderTraceCell.StrictPtwLE`, `PaperLib.CategoryTheory.OrderTraceCell.castArity`, `PaperLib.CategoryTheory.OrderTraceCell.prodMap`: monotone order-trace cells and strictly pointwise order relations.
- `PaperLib.CategoryTheory.OrderTraceCell.idZero`, `PaperLib.CategoryTheory.OrderTraceCell.idOne`, `PaperLib.CategoryTheory.OrderTraceCell.idTwo`, `PaperLib.CategoryTheory.OrderTraceCell.compZero`, `PaperLib.CategoryTheory.OrderTraceCell.compOne`, `PaperLib.CategoryTheory.OrderTraceCell.compTwo`: cell identities and levelwise compositions.
- `PaperLib.CategoryTheory.orderTraceCat`, `PaperLib.CategoryTheory.instIsStrictNCatOrderTraceCat`, `PaperLib.CategoryTheory.orderTraceCatObj`: single-sorted strict $3$-category structure and bundled object in `StrictNCat.{u} 3`.
- `PaperLib.CategoryTheory.OrderTraceMap`, `PaperLib.CategoryTheory.OrderTraceMap.instPartialOrder`, `PaperLib.CategoryTheory.OrderTraceMap.instWellFoundedLT`: bundled $2$-cells with strictly pointwise partial order and well-foundedness.

**Main results**

- `PaperLib.CategoryTheory.OrderTraceCell.ext`, `PaperLib.CategoryTheory.OrderTraceCell.fun_heq_of_arity_eq`: extensionality criteria for order-trace cells.
- `PaperLib.CategoryTheory.orderTraceCat_preservesStrictNonId`: strict non-identity preservation at dimension $2$ in `orderTraceCat W`.
- `PaperLib.CategoryTheory.orderTrace_lt₂_wellFounded`, `PaperLib.CategoryTheory.orderTrace_ncard_pi_le`, `PaperLib.CategoryTheory.orderTrace_ncard_pi_lt`, `PaperLib.CategoryTheory.orderTrace_chain_length_le_ncard`, `PaperLib.CategoryTheory.orderTrace_chain_length_add_one_le_prod`: well-foundedness and quantitative initial-segment chain bounds.
- `PaperLib.CategoryTheory.not_isStrictNCat_two_orderTraceCat_nat`, `PaperLib.CategoryTheory.natShift_chain_length_eq_ncard`, `PaperLib.CategoryTheory.not_isNCell_two_natSwapWhisker`: non-degeneracy, bound sharpness, and wire-swap whiskering witnesses over `ℕ`.

**Literature-linked results**

- *theorem, close match* — Well-foundedness and finite derivation-length bounds for strict pointwise 2-cell orderings in monotone order-trace 3-categories. (3 declarations; Guiraud 2006)

**Sources**: [Guiraud 2006](https://doi.org/10.1016/j.jpaa.2005.10.011), *Termination orders for three-dimensional rewriting*; [Métayer 2003](https://doi.org/10.70930/tac/867l8axg), *Resolutions by Polygraphs*; [Street 1987](https://doi.org/10.1016/0022-4049(87)90137-x), *The algebra of oriented simplexes*


### Strictness Propagation and Polygraphic Termination via Order Traces

`PaperLib.CategoryTheory.HigherCategory.Polygraph.Termination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/HigherCategory/Polygraph/Termination.lean) · 39 public theorems · 6 definitions · 894 lines

This module establishes strictness propagation for $\omega^+$-functors out of single-step free cellular extensions (`PaperLib.CategoryTheory.AdjoinCells`), develops general higher-dimensional reduction chains (`PaperLib.CategoryTheory.StreetOmegaPlusCat.NonIdChain`), truncation step relations (`PaperLib.CategoryTheory.StreetOmegaPlusCat.StrictStep`), and normal-form reachability (`PaperLib.CategoryTheory.StreetOmegaPlusCat.exists_reduction_to_normalCell`) on single-sorted $\omega^+$-categories, and transfers termination and quantitative finite-chain bounds along $\omega^+$-functors into the strict $3$-category of monotone order traces (`PaperLib.CategoryTheory.orderTraceCat`):

1. **Strictness Propagation on `AdjoinCells`**: The inductive sub-generation predicate `AdjoinCells.GeneratedBy` cutting out cells generated by a subset $S \subseteq G$ of $(m + 1)$-generators, global exhaustiveness `AdjoinCells.generatedBy_univ`, and the equivalence `(AdjoinCells.cat D srcG tgtG hglob).IsNCell m q ↔ E.IsNCell m (F q)` (`AdjoinCells.isNCell_iff_of_generatedBy`, `AdjoinCells.isNCell_iff_of_gen`) whenever the target satisfies `StreetOmegaPlusCat.PreservesStrictNonId E m` and no generator in $S$ collapses to an $m$-cell under `F`.
2. **Higher-Dimensional Reduction Chains, `StrictStep`, and Normal Forms**: Composable non-identity $(m + 1)$-chains `StreetOmegaPlusCat.NonIdChain`, single-step reduction `StreetOmegaPlusCat.StrictStep` on `TruncSub m`, normal $m$-cells `StreetOmegaPlusCat.IsNormalCell`, the characterization `StreetOmegaPlusCat.wellFounded_strictStep_iff_no_nonIdChain`, and normal-form reachability `StreetOmegaPlusCat.exists_reduction_to_normalCell` via diagrammatic $m$-composition.
3. **Termination and Quantitative Finite-Chain Bounds via `orderTraceCat`**: Reflection of $2$-cells into well-foundedness of `StrictStep` (`wellFounded_strictStep_two_of_orderTraceFunctor`), absence of infinite `NonIdChain` (`no_nonIdChain_two_of_orderTraceFunctor`), and quantitative `.ncard` initial-segment bounds for both `StrictStep` chains and composable strict $3$-cell chains, together with specialized corollaries for `AdjoinCells` over strict $2$-categories.
4. **Positive and Sharpness Witnesses**: An endo-generator cellular extension admitting an explicit $\omega^+$-functor into `orderTraceCat ℕ` that violates generator strictness and exhibits an infinite `NonIdChain`, alongside positive termination, normal-form, and exact chain-bound witnesses on `orderTraceCat ℕ`.

**Main definitions**

- `PaperLib.CategoryTheory.AdjoinCells.GeneratedBy`: sub-generation predicate for cells generated by a subset of $(m + 1)$-generators.
- `PaperLib.CategoryTheory.StreetOmegaPlusCat.NonIdChain`, `PaperLib.CategoryTheory.StreetOmegaPlusCat.StrictStep`, `PaperLib.CategoryTheory.StreetOmegaPlusCat.IsNormalCell`: higher-dimensional reduction chains, strict reduction step relation, and normal cells.
- `PaperLib.CategoryTheory.AdjoinCells.endoLoopChain`: infinite loop chain from an endo-generator.

**Main results**

- `PaperLib.CategoryTheory.AdjoinCells.GeneratedBy.mono`, `PaperLib.CategoryTheory.AdjoinCells.generatedBy_univ`, `PaperLib.CategoryTheory.AdjoinCells.isNCell_iff_of_generatedBy`, `PaperLib.CategoryTheory.AdjoinCells.isNCell_iff_of_gen`: strictness propagation on `AdjoinCells`.
- `PaperLib.CategoryTheory.StreetOmegaPlusCat.isNormalCell_iff_forall_not_strictStep`, `PaperLib.CategoryTheory.StreetOmegaPlusCat.wellFounded_strictStep_iff_no_nonIdChain`, `PaperLib.CategoryTheory.StreetOmegaPlusCat.exists_reduction_to_normalCell`: termination and normal-form reachability characterizations.
- `PaperLib.CategoryTheory.wellFounded_strictStep_two_of_orderTraceFunctor`, `PaperLib.CategoryTheory.no_nonIdChain_two_of_orderTraceFunctor`, `PaperLib.CategoryTheory.strictStep_two_chain_length_le_ncard`, `PaperLib.CategoryTheory.nonId_two_chain_length_add_one_le_ncard`: termination and derivation length bounds via `orderTraceCat`.
- `PaperLib.CategoryTheory.AdjoinCells.wellFounded_strictStep_two_of_orderTraceFunctor`, `PaperLib.CategoryTheory.AdjoinCells.no_nonIdChain_two_of_orderTraceFunctor`, `PaperLib.CategoryTheory.AdjoinCells.strictStep_two_chain_length_le_ncard`, `PaperLib.CategoryTheory.AdjoinCells.nonId_two_chain_length_add_one_le_ncard`: polygraphic termination transfer on `AdjoinCells`.

**Literature-linked results**

- *theorem, close match* — Guiraud's functorial termination method transferring well-foundedness of polygraphic rewriting from monotone order interpretations. (3 declarations; Guiraud 2006)

**Sources**: [Guiraud 2006](https://doi.org/10.1016/j.jpaa.2005.10.011), *Termination orders for three-dimensional rewriting*; [Métayer 2003](https://doi.org/10.70930/tac/867l8axg), *Resolutions by Polygraphs*


