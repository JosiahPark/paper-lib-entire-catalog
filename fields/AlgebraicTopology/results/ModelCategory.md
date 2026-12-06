# Model Category

Area `PaperLib.AlgebraicTopology.ModelCategory` of DeepMind's PaperLib: 16 modules, 559 public theorems, 134 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic/Constructions` | 26 | Retract Stability, Slice/Coslice, and Binary Product Model Category Constructions |
| `Basic/Extremal` | 49 | Extremal Model Category Structures and Separation Witnesses |
| `Basic/Saturation` | 22 | Saturation, Determination, and Ken Brown's Lemma for Closed Model Categories |
| `BousfieldLocality` | 27 | Homotopy-Category Bousfield Locality and Colocality in Model Categories |
| `HomotopyLimits` | 40 | Homotopy Pullbacks, Homotopy Pushouts, and Quillen Preservation in Model Categories |
| `Monoidal` | 36 | Monoidal Model Categories, Pullback-Hom Duality, the Unit Axiom, and Monoidal Homotopy Categories |
| `PlanarSchurFunctor` | 48 | Planar Operadic Schur Functors and Cofibrancy Preservation |
| `Proper/Basic` | 29 | Left and Right Proper Model Categories: Definitions, Criteria, and Permanence |
| `Proper/Gluing` | 10 | Pushout Gluing and Pullback Cogluing Equivalences |
| `Proper/Separation` | 45 | Extremal Properness and Four-Element Boolean Square Lattice Separation |
| `PushoutProduct` | 60 | Pushout-Product Axioms, Initial Whiskering, and Tensor Power Cofibrancy |
| `QuillenAdjunction/Basic` | 37 | Left and Right Quillen Functors and Quillen Adjunctions |
| `QuillenAdjunction/DerivedAdjunction` | 17 | Quillen's Total Derived Adjunction Theorem |
| `QuillenAdjunction/Equivalence` | 28 | Quillen Equivalences, Derived Equivalence Criterion, and Extremal Separation Witnesses |
| `SymmetricSequence` | 54 | Symmetric Sequences and Projective vs Levelwise Cofibrancy |
| `TransferredAlgebra` | 31 | Transferred Homotopical Structures and Forgetful Cellular Cofibrancy |

### Retract Stability, Slice/Coslice, and Binary Product Model Category Constructions

`PaperLib.AlgebraicTopology.ModelCategory.Basic.Constructions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ModelCategory/Basic/Constructions.lean) · 26 public theorems · 0 definitions · 523 lines

This module develops foundational categorical constructions for closed model categories (`HomotopicalAlgebra.ModelCategory`): retract stability of cofibrant and fibrant objects; slice object characterizations (`Over S`) and the coslice model structure (`Under S`); and the binary product model structure (`C × D`) together with componentwise limits, colimits, lifting, and factorizations.

**Main declarations**

- `HomotopicalAlgebra.IsCofibrant.of_retract`, `CategoryTheory.Retract.isCofibrant`, `HomotopicalAlgebra.IsFibrant.of_retract`, `CategoryTheory.Retract.isFibrant`.
- `HomotopicalAlgebra.isCofibrant_over_iff`, `HomotopicalAlgebra.isFibrant_over_iff`, `HomotopicalAlgebra.ModelCategory.under`, `HomotopicalAlgebra.isCofibrant_under_iff`, `HomotopicalAlgebra.isFibrant_under_iff`.
- `HomotopicalAlgebra.ModelCategory.prod`, `HomotopicalAlgebra.isCofibrant_prod_iff`, `HomotopicalAlgebra.isFibrant_prod_iff`.

**Literature-linked results**

- *theorem, exact match* — Characterizations of cofibrations, fibrations, and weak equivalences in the induced coslice (Under S) and binary product (C × D) closed model category structures. (6 declarations; Hovey 1999)
- *theorem, close match* — Retract stability of cofibrant and fibrant objects and characterizations of cofibrancy/fibrancy in slice, coslice, and product model categories. (5 declarations; Hirschhorn 2009)

**Sources**: Hovey 1999, *Model Categories*; [Hirschhorn 2009](https://doi.org/10.1090/surv/099), *Model Categories and Their Localizations*; [Quillen 1967](https://doi.org/10.1007/bfb0097438), *Homotopical algebra*


### Extremal Model Category Structures and Separation Witnesses

`PaperLib.AlgebraicTopology.ModelCategory.Basic.Extremal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ModelCategory/Basic/Extremal.lean) · 49 public theorems · 18 definitions · 601 lines

This module defines the three canonical extremal closed model category structures on any finitely bicomplete category `C`—the discrete `(⊤, ⊤, isomorphisms)`, left-indiscrete `(isomorphisms, ⊤, ⊤)`, and right-indiscrete `(⊤, isomorphisms, ⊤)` homotopy structures—via dedicated type synonyms and explicit `ModelCategory C` constructors, together with cofibrancy/fibrancy characterizations and `[Nontrivial]` separation witnesses.

**Main declarations**

- `HomotopicalAlgebra.DiscreteHomotopy`, `HomotopicalAlgebra.LeftIndiscreteHomotopy`, `HomotopicalAlgebra.RightIndiscreteHomotopy`.
- `HomotopicalAlgebra.ModelCategory.discrete`, `HomotopicalAlgebra.ModelCategory.leftIndiscrete`, `HomotopicalAlgebra.ModelCategory.rightIndiscrete`.
- `HomotopicalAlgebra.ModelCategory.extremal_pairwise_ne_of_not_isIso`, `HomotopicalAlgebra.ModelCategory.extremal_pairwise_ne_bool`, `HomotopicalAlgebra.ModelCategory.extremal_pairwise_ne_type`, `HomotopicalAlgebra.LeftIndiscreteHomotopy.nontrivial_isCofibrant_and_not`, `HomotopicalAlgebra.RightIndiscreteHomotopy.nontrivial_isFibrant_and_not`.

**Literature-linked results**

- *theorem, close match* — Pairwise distinctness of the three extremal model structures whenever C contains a non-isomorphism. (3 declarations; Hovey 1999)

**Sources**: Hovey 1999, *Model Categories*; [Hirschhorn 2009](https://doi.org/10.1090/surv/099), *Model Categories and Their Localizations*


### Saturation, Determination, and Ken Brown's Lemma for Closed Model Categories

`PaperLib.AlgebraicTopology.ModelCategory.Basic.Saturation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ModelCategory/Basic/Saturation.lean) · 22 public theorems · 0 definitions · 448 lines

This module proves Quillen's saturation theorem (`isIso_map_iff_weakEquivalence`), two-out-of-six closure for weak equivalences, trivial-cofibration/trivial-fibration factorization of weak equivalences, extensionality and three-way determination of a closed model category structure by any two of `(cofibrations, fibrations, weakEquivalences)`, and Ken Brown's lemma on cofibrant and fibrant objects.

**Main declarations**

- `HomotopicalAlgebra.isIso_map_iff_weakEquivalence`, `HomotopicalAlgebra.weakEquivalences_eq_inverted_of_isLocalization`, `HomotopicalAlgebra.weakEquivalence_of_two_out_of_six`, `HomotopicalAlgebra.weakEquivalence_iff_exists_trivialCofibration_trivialFibration`, `HomotopicalAlgebra.ModelCategory.ext`, `HomotopicalAlgebra.ModelCategory.eq_tfae`.
- `HomotopicalAlgebra.ken_brown_cofibrant_iff`, `HomotopicalAlgebra.mem_of_ken_brown_cofibrant`, `HomotopicalAlgebra.ken_brown_weakEquivalence_cofibrant_iff`, `HomotopicalAlgebra.weakEquivalence_map_of_isCofibrant`, `HomotopicalAlgebra.ken_brown_fibrant_iff`, `HomotopicalAlgebra.mem_of_ken_brown_fibrant`, `HomotopicalAlgebra.ken_brown_weakEquivalence_fibrant_iff`, `HomotopicalAlgebra.weakEquivalence_map_of_isFibrant`.

**Literature-linked results**

- *theorem, exact match* — Quillen's saturation theorem (weak equivalences coincide with morphisms inverted in Ho(C)), two-out-of-six closure, and determination of a model structure by any two of its three classes. (4 declarations; Quillen 1967)
- *theorem, exact match* — Ken Brown's lemma: any functor sending trivial cofibrations between cofibrant objects (dually, trivial fibrations between fibrant objects) to weak equivalences preserves all weak equivalences between cofibrant (resp. fibrant) objects. (4 declarations; Brown 1973)

**Sources**: [Quillen 1967](https://doi.org/10.1007/bfb0097438), *Homotopical algebra*; [Brown 1973](https://doi.org/10.1090/s0002-9947-1973-0341469-9), *Abstract Homotopy Theory and Generalized Sheaf Cohomology*; Hovey 1999, *Model Categories*; [Hirschhorn 2009](https://doi.org/10.1090/surv/099), *Model Categories and Their Localizations*


### Homotopy-Category Bousfield Locality and Colocality in Model Categories

`PaperLib.AlgebraicTopology.ModelCategory.BousfieldLocality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ModelCategory/BousfieldLocality.lean) · 27 public theorems · 4 definitions · 709 lines

This module develops the theory of homotopy-category (`Ho(C)` / `π₀`-level) left `S`-local objects and `S`-local equivalences together with the dual theory of homotopy-category right `S`-colocal objects and `S`-colocal equivalences in a Quillen model category `C` with respect to an arbitrary class of morphisms `S : MorphismProperty C`: localization independence, right-homotopy-class characterization, weak-equivalence invariance, fibrant/cofibrant testing reductions, two-out-of-three and retract closure, and the homotopy-category Bousfield--Whitehead theorems.

**Main declarations**

- `HomotopicalAlgebra.IsBousfieldLocalObject`, `HomotopicalAlgebra.isBousfieldLocalObject_iff`, `HomotopicalAlgebra.IsBousfieldLocalEquivalence`, `HomotopicalAlgebra.isBousfieldLocalEquivalence_iff`.
- `HomotopicalAlgebra.isBousfieldLocalObject_iff_of_isLocalization`, `HomotopicalAlgebra.isBousfieldLocalObject_iff_rightHomotopyClass`, `HomotopicalAlgebra.isBousfieldLocalObject_iff_of_weakEquivalence`, `HomotopicalAlgebra.isBousfieldLocalObject_of_weakEquivalence`, `HomotopicalAlgebra.isBousfieldLocalEquivalence_iff_fibrant`.
- `HomotopicalAlgebra.weakEquivalences_le_isBousfieldLocalEquivalence`, `HomotopicalAlgebra.le_isBousfieldLocalEquivalence`, `HomotopicalAlgebra.instHasTwoOutOfThreePropertyIsBousfieldLocalEquivalence`, `HomotopicalAlgebra.isBousfieldLocalEquivalence_of_retract`, `HomotopicalAlgebra.isWeakEquivalence_of_isBousfieldLocalEquivalence_of_isLocalObject`.
- `HomotopicalAlgebra.IsRightBousfieldColocalObject`, `HomotopicalAlgebra.isRightBousfieldColocalObject_iff`, `HomotopicalAlgebra.IsRightBousfieldColocalEquivalence`, `HomotopicalAlgebra.isRightBousfieldColocalEquivalence_iff`, `HomotopicalAlgebra.isRightBousfieldColocalEquivalence_iff_cofibrant`, `HomotopicalAlgebra.isWeakEquivalence_of_isRightBousfieldColocalEquivalence_of_isColocalObject`.

**Literature-linked results**

- *theorem, exact match* — Homotopy-class characterization, fibrant testing reduction, retract closure, and the Bousfield–Whitehead theorem (S-local equivalences between S-local objects are weak equivalences). (4 declarations; Hirschhorn 2009)

**Sources**: [Hirschhorn 2009](https://doi.org/10.1090/surv/099), *Model Categories and Their Localizations*; [Bousfield 1979](https://doi.org/10.1016/0040-9383(79)90018-1), *The localization of spectra with respect to homology*


### Homotopy Pullbacks, Homotopy Pushouts, and Quillen Preservation in Model Categories

`PaperLib.AlgebraicTopology.ModelCategory.HomotopyLimits` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ModelCategory/HomotopyLimits.lean) · 40 public theorems · 18 definitions · 1,489 lines

This module develops homotopy pullbacks and homotopy pushouts in a general closed model category (`HomotopicalAlgebra.ModelCategory`) via Reedy fibrant cospan replacements and Reedy cofibrant span replacements.

**Main definitions**

- `HomotopyPullbackSquare`, `IsHomotopyPullback`: Reedy fibrant cospan replacements, comparison map `lift`, symmetry `flip`, `ofFactorization`, `ofReedyFibrant`, and the homotopy pullback predicate.
- `HomotopyPushoutSquare`, `IsHomotopyPushout`: Reedy cofibrant span replacements, comparison map `desc`, symmetry `flip`, dualities `op`/`unop`, `ofFactorization`, `ofReedyCofibrant`, and the homotopy pushout predicate.

**Main results**

- `isHomotopyPullback_iff`, `isHomotopyPullback_flip_iff`, `exists_isHomotopyPullback`, `isHomotopyPullback_of_isPullback_of_reedyFibrant`, `isHomotopyPullback_of_isPullback_of_fibration`, `isHomotopyPullback_invariance`, `isHomotopyPullback_iff_of_weakEquivalence`, `isHomotopyPullback_iff_oneLeg_of_isRightProper`, `isHomotopyPullback_of_isPullback_of_fibration_of_isFibrant`, `isHomotopyPullback_iff_oneLeg_of_isFibrant`, `isHomotopyPullback_pasting_left`: replacement independence, symmetry, existence, properness and fibrant-object one-leg criteria, unconditional homotopy invariance, and pasting law for homotopy pullbacks.
- `isHomotopyPushout_iff_isHomotopyPullback_op`, `isHomotopyPushout_iff`, `isHomotopyPushout_flip_iff`, `exists_isHomotopyPushout`, `isHomotopyPushout_of_isPushout_of_reedyCofibrant`, `isHomotopyPushout_of_isPushout_of_cofibration`, `isHomotopyPushout_invariance`, `isHomotopyPushout_iff_of_weakEquivalence`, `isHomotopyPushout_iff_oneLeg_of_isLeftProper`, `isHomotopyPushout_of_isPushout_of_cofibration_of_isCofibrant`, `isHomotopyPushout_iff_oneLeg_of_isCofibrant`, `isHomotopyPushout_pasting_right`: dual results via opposite duality.
- `IsRightQuillen.preserves_isHomotopyPullback`, `IsLeftQuillen.preserves_isHomotopyPushout`: preservation by right and left Quillen functors.

**Sources**: [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; Hirschhorn 2003, *Model Categories and Their Localizations*; [Quillen 1967](https://doi.org/10.1007/bfb0097438), *Homotopical algebra*


### Monoidal Model Categories, Pullback-Hom Duality, the Unit Axiom, and Monoidal Homotopy Categories

`PaperLib.AlgebraicTopology.ModelCategory.Monoidal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ModelCategory/Monoidal.lean) · 36 public theorems · 7 definitions · 966 lines

This module develops Hovey's monoidal model categories (`IsMonoidalModelCategory`), the monoidal unit axiom (`HasMonoidalUnitAxiom`), single-resolution and cofibrant-unit criteria, Joyal--Tierney pullback-hom duality and internal-hom Quillen adjunctions in `MonoidalClosed` model categories, the localized monoidal category structure `LocalizedHomotopyMonoidal` on the homotopy category via `CofibrantObject C`, `[Nontrivial]` separation witnesses on `Type u` and `BoolSquareLeftProper`, and automatic Quillen adjunctions for right-transferred model structures.

**Main declarations**

- `HomotopicalAlgebra.hasMonoidalCofibrations_iff_pushoutProduct_le`, `HomotopicalAlgebra.hasMonoidalTrivialCofibrations_iff_pushoutProduct_le`, `HomotopicalAlgebra.HasMonoidalUnitAxiom`, `HomotopicalAlgebra.IsMonoidalModelCategory`.
- `HomotopicalAlgebra.hasMonoidalUnitAxiom_iff_of_cofibrant_trivialFibration`, `HomotopicalAlgebra.hasMonoidalUnitAxiom_iff_pResolutionObj`, `HomotopicalAlgebra.hasMonoidalUnitAxiom_of_isCofibrant_unit`, `HomotopicalAlgebra.IsMonoidalModelCategory.of_isCofibrant_unit`.
- `HomotopicalAlgebra.hasMonoidalCofibrations_iff_pullbackHom`, `HomotopicalAlgebra.hasMonoidalCofibrations_and_trivialCofibrations_iff_pullbackHom`, `HomotopicalAlgebra.instIsQuillenIhomAdjunction`, `HomotopicalAlgebra.instIsRightQuillenIhom`, `HomotopicalAlgebra.isFibrant_ihom_obj`, `HomotopicalAlgebra.weakEquivalence_ihom_map_of_isFibrant`.
- `HomotopicalAlgebra.instIsMonoidalCofibrantObjects`, `HomotopicalAlgebra.instIsMonoidalWeakEquivalencesCofibrantObject`, `HomotopicalAlgebra.LocalizedHomotopyMonoidal`, `HomotopicalAlgebra.toLocalizedHomotopyMonoidal`, `HomotopicalAlgebra.derivedTensorObjIso`.
- `HomotopicalAlgebra.DiscreteHomotopy.instIsMonoidalModelCategory`, `HomotopicalAlgebra.LeftIndiscreteHomotopy.instIsMonoidalModelCategory`, `HomotopicalAlgebra.LeftIndiscreteHomotopy.not_isCofibrant_unit_type`, `HomotopicalAlgebra.BoolSquareLeftProper.not_hasMonoidalTrivialCofibrations`, `HomotopicalAlgebra.BoolSquareLeftProper.not_hasMonoidalUnitAxiom`, `HomotopicalAlgebra.BoolSquareLeftProper.not_isMonoidalModelCategory`, `CategoryTheory.Adjunction.isQuillen_of_transferred`.

**Literature-linked results**

- *theorem, close match* — Pushout-product / pullback-hom adjunction duality, cofibrant-unit sufficiency for the unit axiom, and Quillen adjunctions for right-transferred model structures. (5 declarations; Hovey 1999)

**Sources**: Hovey 1999, *Model Categories*; [Schwede & Shipley 2000](https://doi.org/10.1112/s002461150001220x), *Algebras and Modules in Monoidal Model Categories*


### Planar Operadic Schur Functors and Cofibrancy Preservation

`PaperLib.AlgebraicTopology.ModelCategory.PlanarSchurFunctor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ModelCategory/PlanarSchurFunctor.lean) · 48 public theorems · 19 definitions · 925 lines

This module defines planar (non-symmetric) operadic Schur endofunctors on monoidal categories and proves their cofibrancy, trivial-cofibrancy, and free-monad-algebra cofibrancy preservation under the pushout-product axioms:

- **Planar Schur endofunctors** (`PaperLib.HomotopicalAlgebra.planarSchurObj`, `PaperLib.HomotopicalAlgebra.planarSchurMap`, `PaperLib.HomotopicalAlgebra.planarSchurFunctor`, `PaperLib.HomotopicalAlgebra.planarSchurNatTrans`): for any index type `ι` with an arity map `arity : ι → ℕ` and an `ι`-indexed family `M : ι → C` of objects in a monoidal category `C` possessing `ι`-indexed coproducts, sends `X` to $\coprod_{i \in \iota} M(i) \otimes X^{\otimes \mathrm{arity}(i)}$ and `f : X ⟶ Y` to $\coprod_{i \in \iota} (\mathrm{id}_{M(i)} \otimes f^{\otimes \mathrm{arity}(i)})$, functorially in both `X` and the coefficient family `M`, together with subset-graded (`I : Set ℕ`) and full `ℕ`-graded specializations (`PaperLib.HomotopicalAlgebra.subsetPlanarSchurFunctor`, `PaperLib.HomotopicalAlgebra.gradedPlanarSchurFunctor`).
- **Initial-object evaluation** (`PaperLib.HomotopicalAlgebra.isInitialPlanarSchurObjOfPos`, `PaperLib.HomotopicalAlgebra.planarSchurInitialIso`): when `⊗` preserves initial objects in both variables, all positive-arity planar Schur functors send `⊥_ C` to an initial object, and the full `ℕ`-graded planar Schur functor identifies `planarSchurObj id M (⊥_ C) ≅ M 0`.
- **Cofibrancy preservation** (`PaperLib.HomotopicalAlgebra.cofibration_planarSchurMap`, `PaperLib.HomotopicalAlgebra.weakEquivalence_planarSchurMap`, `PaperLib.HomotopicalAlgebra.isCofibrant_planarSchurObj`, `PaperLib.HomotopicalAlgebra.isCofibrant_planarSchurObj_of_pos`, `PaperLib.HomotopicalAlgebra.cofibration_subsetPlanarSchurFunctor_map`, `PaperLib.HomotopicalAlgebra.isCofibrant_gradedPlanarSchurFunctor_obj`, `PaperLib.HomotopicalAlgebra.cofibration_planarSchurNatTrans_app`): planar Schur functors with cofibrant coefficients preserve cofibrations and trivial cofibrations with cofibrant domain (without requiring a cofibrant monoidal unit) and preserve cofibrant objects (assuming a cofibrant unit, or unconditionally when all arities are positive), while cofibrations of coefficients induce objectwise cofibrations on cofibrant inputs.
- **Bridge to Eilenberg–Moore monad algebras** (`PaperLib.HomotopicalAlgebra.isCofibrant_monadFreeObj_of_planarSchurIso`, `PaperLib.HomotopicalAlgebra.isCofibrant_and_isTransferredCofibrant_monadFreeObj_of_planarSchurIso` ): for any monad `T : Monad C` whose underlying endofunctor is naturally isomorphic to a planar Schur functor with cofibrant coefficients, free `T`-algebras on cofibrant generators are both underlying-cofibrant in `C` and right-transferred cofibrant along `Monad.forget T`.
- **Concrete nontrivial separation results**: positive cofibrancy and weak-equivalence instances on `Bool` in `Type`, together with negative separation theorems when the input morphism fails cofibrancy (`boolConstTrueHom`) or when a coefficient object fails cofibrancy under cofinite-complement monomorphisms (`PaperLib.HomotopicalAlgebra.cofiniteMonoCategoryWithCofibrations`).

**Main definitions**

- `PaperLib.HomotopicalAlgebra.planarSchurObj`, `PaperLib.HomotopicalAlgebra.planarSchurMap`, `PaperLib.HomotopicalAlgebra.planarSchurFunctor`: general `ι`-indexed planar Schur endofunctor `X ↦ ∐ i, M i ⊗ X^{⊗ arity i}`.
- `PaperLib.HomotopicalAlgebra.planarSchurNatTransApp`, `PaperLib.HomotopicalAlgebra.planarSchurNatTrans`: natural transformations induced by coefficient morphisms `∀ i, M i ⟶ N i`.
- `PaperLib.HomotopicalAlgebra.subsetPlanarSchurFunctor`, `PaperLib.HomotopicalAlgebra.gradedPlanarSchurFunctor`: specializations to `I : Set ℕ` and `ℕ`.
- `PaperLib.HomotopicalAlgebra.isInitialTensorPowOfPos`, `PaperLib.HomotopicalAlgebra.isInitialPlanarSchurObjOfPos`, `PaperLib.HomotopicalAlgebra.planarSchurInitialIso`: initial-object evaluation and nullary identification `≅ M 0`.
- `PaperLib.HomotopicalAlgebra.cofiniteMonoCategoryWithCofibrations`: cofinite-complement monomorphism cofibration structure on `Type` separating coefficient cofibrancy.

**Main results**

- `PaperLib.HomotopicalAlgebra.cofibration_planarSchurMap`, `PaperLib.HomotopicalAlgebra.weakEquivalence_planarSchurMap`, `PaperLib.HomotopicalAlgebra.mem_trivialCofibrations_planarSchurMap`, `PaperLib.HomotopicalAlgebra.isCofibrant_planarSchurObj`, `PaperLib.HomotopicalAlgebra.isCofibrant_planarSchurObj_of_pos`, `PaperLib.HomotopicalAlgebra.cofibration_subsetPlanarSchurFunctor_map`, `PaperLib.HomotopicalAlgebra.isCofibrant_gradedPlanarSchurFunctor_obj`, `PaperLib.HomotopicalAlgebra.cofibration_planarSchurNatTrans_app`: cofibrancy and trivial-cofibrancy preservation theorems.
- `PaperLib.HomotopicalAlgebra.isCofibrant_monadFreeObj_of_planarSchurIso`, `PaperLib.HomotopicalAlgebra.isCofibrant_monadFreeObj_of_planarSchurEq`, and `PaperLib.HomotopicalAlgebra.isCofibrant_and_isTransferredCofibrant_monadFreeObj_of_planarSchurIso` give underlying and transferred cofibrancy of free Eilenberg–Moore algebras over planar Schur monads.
- `PaperLib.HomotopicalAlgebra.cofibration_planarSchurMap_boolNot`, `PaperLib.HomotopicalAlgebra.not_cofibration_planarSchurMap_boolConstTrue`, `PaperLib.HomotopicalAlgebra.not_isCofibrant_planarSchurObj_cofiniteMono_nat`: nontrivial positive and negative separation results on `Type`.

**Sources**: [Quillen 1967](https://doi.org/10.1007/bfb0097438), *Homotopical algebra*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*


### Left and Right Proper Model Categories: Definitions, Criteria, and Permanence

`PaperLib.AlgebraicTopology.ModelCategory.Proper.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ModelCategory/Proper/Basic.lean) · 29 public theorems · 3 definitions · 552 lines

This module defines left proper, right proper, and proper closed model categories (`HomotopicalAlgebra.IsLeftProper`, `HomotopicalAlgebra.IsRightProper`, and `HomotopicalAlgebra.IsProper`) and establishes their fundamental criteria and permanence properties:

- **Properness and cobase/base change APIs**: preservation of weak equivalences under cobase change along cofibrations (`IsLeftProper`) and base change along fibrations (`IsRightProper`), canonical `pushout`/`pullback` characterizations, and instances on `pushout.inl`, `pushout.inr`, `pullback.fst`, and `pullback.snd`.
- **Criteria and permanence**: trivial-fibration and trivial-cofibration criteria, opposite duality `Cᵒᵖ`, slice (`Over S`) and coslice (`Under S`) permanence, invariance under categorical equivalences and `ModelCategory.transport`, and product equivalences on `C × D`.

**Main declarations**

- `HomotopicalAlgebra.IsLeftProper`, `HomotopicalAlgebra.IsRightProper`, `HomotopicalAlgebra.IsProper`, `HomotopicalAlgebra.isLeftProper_iff_pushout`, `HomotopicalAlgebra.isRightProper_iff_pullback`.
- `HomotopicalAlgebra.isLeftProper_iff_cobaseChange_trivialFibration`, `HomotopicalAlgebra.isRightProper_iff_baseChange_trivialCofibration`, `HomotopicalAlgebra.isLeftProper_op_iff`, `HomotopicalAlgebra.isRightProper_op_iff`, `HomotopicalAlgebra.isProper_op_iff`, `HomotopicalAlgebra.instIsLeftProperOver`, `HomotopicalAlgebra.instIsRightProperOver`, `HomotopicalAlgebra.instIsLeftProperUnder`, `HomotopicalAlgebra.instIsRightProperUnder`, `HomotopicalAlgebra.ModelCategory.isLeftProper_transport_iff`, `HomotopicalAlgebra.ModelCategory.isRightProper_transport_iff`, `HomotopicalAlgebra.ModelCategory.isProper_transport_iff`, `HomotopicalAlgebra.isLeftProper_prod_iff`, `HomotopicalAlgebra.isRightProper_prod_iff`, `HomotopicalAlgebra.isProper_prod_iff`.

**Literature-linked results**

- *theorem, close match* — Pushout/pullback and trivial-fibration/trivial-cofibration criteria for properness, opposite duality, and permanence under slices, coslices, and products. (6 declarations; Hirschhorn 2009)

**Sources**: [Hirschhorn 2009](https://doi.org/10.1090/surv/099), *Model Categories and Their Localizations*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*


### Pushout Gluing and Pullback Cogluing Equivalences

`PaperLib.AlgebraicTopology.ModelCategory.Proper.Gluing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ModelCategory/Proper/Gluing.lean) · 10 public theorems · 0 definitions · 283 lines

This module establishes the pushout gluing and pullback cogluing theorems and equivalences for left and right proper model categories:

- **Pushout gluing**: equivalence of `IsLeftProper C` with weak equivalence invariance of pushouts of spans `(B ←i— A —f→ X)` with cofibrant left legs, in both `pushout.map` and arbitrary `IsPushout` cocone forms, plus the symmetric right-leg variant.
- **Pullback cogluing**: dual equivalence of `IsRightProper C` with weak equivalence invariance of pullbacks of cospans `(X —f→ Z ←p— Y)` with fibrant right legs, in both `pullback.map` and arbitrary `IsPullback` cone forms, plus the symmetric left-leg variant.

**Main declarations**

- `HomotopicalAlgebra.weakEquivalence_pushout_map_of_isLeftProper`, `HomotopicalAlgebra.weakEquivalence_pushout_map_of_isLeftProper'`, `HomotopicalAlgebra.weakEquivalence_of_isPushout_gluing`, `HomotopicalAlgebra.isLeftProper_iff_pushout_gluing`, `HomotopicalAlgebra.isLeftProper_iff_isPushout_gluing`.
- `HomotopicalAlgebra.weakEquivalence_of_isPullback_cogluing`, `HomotopicalAlgebra.weakEquivalence_pullback_map_of_isRightProper`, `HomotopicalAlgebra.weakEquivalence_pullback_map_of_isRightProper'`, `HomotopicalAlgebra.isRightProper_iff_pullback_cogluing`, `HomotopicalAlgebra.isRightProper_iff_isPullback_cogluing`.

**Literature-linked results**

- *theorem, exact match* — Pushout gluing and pullback cogluing lemmas and their equivalence with left and right properness of a model category. (6 declarations; Hirschhorn 2009)

**Sources**: [Hirschhorn 2009](https://doi.org/10.1090/surv/099), *Model Categories and Their Localizations*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*


### Extremal Properness and Four-Element Boolean Square Lattice Separation

`PaperLib.AlgebraicTopology.ModelCategory.Proper.Separation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ModelCategory/Proper/Separation.lean) · 45 public theorems · 12 definitions · 630 lines

This module proves properness of the three canonical extremal model structures and constructs explicit four-element Boolean square model categories separating all four properness regimes on finite `[Nontrivial]` categories:

- **Extremal properness**: `DiscreteHomotopy C`, `LeftIndiscreteHomotopy C`, and `RightIndiscreteHomotopy C` are proper model categories for any finitely bicomplete category `C`.
- **Boolean square separation**: explicit model categories `BoolSquareLeftProper` (left proper and not right proper) and `BoolSquareRightProper` (right proper and not left proper) on `Bool × Bool`, together with their product `BoolSquareLeftProper × BoolSquareRightProper` (neither left proper nor right proper), establishing complete four-regime separation.

**Main declarations**

- `HomotopicalAlgebra.DiscreteHomotopy.instIsProper`, `HomotopicalAlgebra.LeftIndiscreteHomotopy.instIsProper`, `HomotopicalAlgebra.RightIndiscreteHomotopy.instIsProper`.
- `HomotopicalAlgebra.BoolSquareLeftProper`, `HomotopicalAlgebra.BoolSquareRightProper`, `HomotopicalAlgebra.not_isLeftProper_and_not_isRightProper_boolSquareProd`, `HomotopicalAlgebra.properness_four_regime_separation`.

**Literature-linked results**

- *theorem, related* — Complete four-regime independence of left and right properness on finite model categories. (4 declarations; Hirschhorn 2009)

**Sources**: [Hirschhorn 2009](https://doi.org/10.1090/surv/099), *Model Categories and Their Localizations*; Hovey 1999, *Model Categories*


### Pushout-Product Axioms, Initial Whiskering, and Tensor Power Cofibrancy

`PaperLib.AlgebraicTopology.ModelCategory.PushoutProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ModelCategory/PushoutProduct.lean) · 60 public theorems · 16 definitions · 1,018 lines

This module develops the pushout-product cofibration axioms in monoidal categories with pushouts and deduces cofibrancy and trivial-cofibrancy stability for whiskering, tensor products of morphisms, and iterated tensor powers `TauCeti.tensorPow` and `TauCeti.tensorPowMap`:

- **Functorial tensor powers (`PaperLib.HomotopicalAlgebra.tensorPowFunctor`)**: bundles `TauCeti.tensorPow` and `TauCeti.tensorPowMap` into an endofunctor $X \mapsto X^{\otimes n}$ of any monoidal category.
- **Pushout-product cofibration classes (`PaperLib.HomotopicalAlgebra.HasMonoidalCofibrations`, `PaperLib.HomotopicalAlgebra.HasMonoidalTrivialCofibrations`)**: mixin classes asserting closure of cofibrations and trivial cofibrations under the Leibniz pushout-product $f \mathbin{\square} g$.
- **Non-Cartesian initial pushout-product isomorphisms**: explicit arrow isomorphisms $(\bot \to W) \mathbin{\square} g \cong W \triangleleft g$ and $f \mathbin{\square} (\bot \to W) \cong f \triangleright W$ in any monoidal category with pushouts whose tensor product preserves initial objects (`PaperLib.HomotopicalAlgebra.TensorPreservesInitial`), satisfied automatically by braided monoidal closed and Cartesian monoidal closed categories.
- **Tensor power cofibrancy**: stability of cofibrations and trivial cofibrations under whiskering by cofibrant objects, tensor products of morphisms with cofibrant domains, cofibrancy of `TauCeti.tensorPow X n` for $n \ge 1$ without assuming a cofibrant monoidal unit, and cofibrancy of `TauCeti.tensorPowMap f n` for all $n \in \mathbb{N}$ without assuming a cofibrant unit.
- **Concrete nontrivial separation results**: monomorphism pushout-product stability in `Type u`, together with nontrivial positive and negative separation results on `Bool` and `Type`.

**Main definitions**

- `PaperLib.HomotopicalAlgebra.tensorPowFunctor`: the $n$-fold tensor power endofunctor `C ⥤ C`.
- `PaperLib.HomotopicalAlgebra.HasMonoidalCofibrations`, `PaperLib.HomotopicalAlgebra.HasMonoidalTrivialCofibrations`: pushout-product cofibration and trivial-cofibration axioms.
- `PaperLib.HomotopicalAlgebra.TensorPreservesInitial`: preservation of initial objects under tensoring in both variables.
- `PaperLib.HomotopicalAlgebra.isInitialLeftIso`, `PaperLib.HomotopicalAlgebra.isInitialRightIso`, `PaperLib.HomotopicalAlgebra.initialWhiskerLeftIso`, `PaperLib.HomotopicalAlgebra.initialWhiskerRightIso`: non-Cartesian initial pushout-product arrow isomorphisms.
- `PaperLib.HomotopicalAlgebra.monoCategoryWithCofibrations`, `PaperLib.HomotopicalAlgebra.isoCategoryWithWeakEquivalences`, `PaperLib.HomotopicalAlgebra.subsingletonDomCategoryWithCofibrations`, `PaperLib.HomotopicalAlgebra.boolOrMonoidal`: concrete cofibration, weak-equivalence, and monoidal structures on `Type` and `Bool`.

**Main results**

- `PaperLib.HomotopicalAlgebra.isIso_pushoutProduct_left`, `PaperLib.HomotopicalAlgebra.isIso_pushoutProduct_right`: pushout-products with isomorphisms are isomorphisms.
- `PaperLib.HomotopicalAlgebra.cofibration_whiskerLeft`, `PaperLib.HomotopicalAlgebra.cofibration_whiskerRight`, `PaperLib.HomotopicalAlgebra.weakEquivalence_whiskerLeft`, `PaperLib.HomotopicalAlgebra.weakEquivalence_whiskerRight`, `PaperLib.HomotopicalAlgebra.cofibration_tensorHom`, `PaperLib.HomotopicalAlgebra.weakEquivalence_tensorHom`, `PaperLib.HomotopicalAlgebra.isCofibrant_tensorObj`, `PaperLib.HomotopicalAlgebra.isCofibrant_tensorPow_of_pos`, `PaperLib.HomotopicalAlgebra.isCofibrant_tensorPow`, `PaperLib.HomotopicalAlgebra.cofibration_tensorPowMap`, `PaperLib.HomotopicalAlgebra.weakEquivalence_tensorPowMap_of_pos`, `PaperLib.HomotopicalAlgebra.weakEquivalence_tensorPowMap`: whiskering, tensor-product, and tensor-power cofibrancy and trivial-cofibrancy stability.
- `PaperLib.HomotopicalAlgebra.mono_pushoutProduct_hom`, `PaperLib.HomotopicalAlgebra.hasMonoidalCofibrations_type`, `PaperLib.HomotopicalAlgebra.hasMonoidalTrivialCofibrations_type`, `PaperLib.HomotopicalAlgebra.tensorPreservesInitial_type`, `PaperLib.HomotopicalAlgebra.cofibration_tensorPowMap_boolNot`, `PaperLib.HomotopicalAlgebra.weakEquivalence_tensorPowMap_boolNot`, `PaperLib.HomotopicalAlgebra.not_cofibration_boolConstTrue`, `PaperLib.HomotopicalAlgebra.not_hasMonoidalCofibrations_subsingletonDom`, `PaperLib.HomotopicalAlgebra.not_tensorPreservesInitial_boolOr`: concrete positive realizations and negative hypothesis-separation theorems.

**Sources**: [Hovey 2007](https://doi.org/10.1090/surv/063), *Model Categories*; [Schwede & Shipley 2000](https://doi.org/10.1112/s002461150001220x), *Algebras and Modules in Monoidal Model Categories*; [Berger & Moerdijk 2003](https://doi.org/10.1007/s00014-003-0772-y), *Axiomatic homotopy theory for operads*; [White 2017](https://doi.org/10.1016/j.jpaa.2017.03.001), *Model structures on commutative monoids in general model categories*; [Fresse 2009](https://doi.org/10.1007/978-3-540-89056-0), *Modules over Operads and Functors*; [Hirschhorn 2009](https://doi.org/10.1090/surv/099), *Model Categories and Their Localizations*


### Left and Right Quillen Functors and Quillen Adjunctions

`PaperLib.AlgebraicTopology.ModelCategory.QuillenAdjunction.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ModelCategory/QuillenAdjunction/Basic.lean) · 37 public theorems · 3 definitions · 556 lines

This module develops left and right Quillen functors (`Functor.IsLeftQuillen`, `Functor.IsRightQuillen`), opposite cofibrancy/fibrancy duality, Quillen adjunctions (`Adjunction.IsQuillen`), their four-way lifting characterization (`Adjunction.isQuillen_tfae`), Ken Brown weak-equivalence preservation, permanence under composition and opposites, and the canonical slice/coslice Quillen adjunctions (`Over.instIsQuillenMapPullbackAdj`, `Under.instIsQuillenMapPushoutAdj`).

**Main declarations**

- `HomotopicalAlgebra.isCofibrant_op_iff`, `HomotopicalAlgebra.isFibrant_op_iff`.
- `CategoryTheory.Functor.IsLeftQuillen`, `CategoryTheory.Functor.IsRightQuillen`, `CategoryTheory.Adjunction.IsQuillen`, `CategoryTheory.Adjunction.isQuillen_tfae`.
- `CategoryTheory.Adjunction.isCofibrant_leftAdjoint_obj`, `CategoryTheory.Adjunction.isFibrant_rightAdjoint_obj`, `CategoryTheory.Adjunction.leftAdjoint_map_weakEquivalence`, `CategoryTheory.Adjunction.rightAdjoint_map_weakEquivalence`, `CategoryTheory.Over.instIsQuillenMapPullbackAdj`, `CategoryTheory.Under.instIsQuillenMapPushoutAdj`.

**Literature-linked results**

- *theorem, exact match* — Four-way characterization of Quillen adjunctions via lifting properties, preservation of weak equivalences on cofibrant/fibrant objects, and opposite duality. (4 declarations; Hovey 1999)

**Sources**: Hovey 1999, *Model Categories*; [Quillen 1967](https://doi.org/10.1007/bfb0097438), *Homotopical algebra*; [Hirschhorn 2009](https://doi.org/10.1090/surv/099), *Model Categories and Their Localizations*


### Quillen's Total Derived Adjunction Theorem

`PaperLib.AlgebraicTopology.ModelCategory.QuillenAdjunction.DerivedAdjunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ModelCategory/QuillenAdjunction/DerivedAdjunction.lean) · 17 public theorems · 5 definitions · 280 lines

This module constructs pointwise total left and right derived functors (`totalLeftDerived`, `totalRightDerived`), proves their absoluteness via the Kahn–Maltsiniotis cofibrant and fibrant derivability structures on closed model categories, and establishes Quillen's canonical total derived adjunction `𝐋F ⊣ 𝐑G` (`derivedAdjunction`) together with universal uniqueness of its derived unit and counit across arbitrary localizations.

**Main declarations**

- `CategoryTheory.Adjunction.totalLeftDerived`, `CategoryTheory.Adjunction.totalLeftDerivedCounit`, `CategoryTheory.Adjunction.totalRightDerived`, `CategoryTheory.Adjunction.totalRightDerivedUnit`, `CategoryTheory.Adjunction.derivedAdjunction`, `CategoryTheory.Adjunction.derivedAdjunction_unit_app_comp`, `CategoryTheory.Adjunction.derivedAdjunction_counit_app_comp`, `CategoryTheory.Adjunction.derivedAdjunction_unit_unique`, `CategoryTheory.Adjunction.derivedAdjunction_counit_unique`.

**Literature-linked results**

- *theorem, exact match* — Pointwise/absolute existence and universal uniqueness of Quillen's total derived adjunction across localizations via derivability structures. (4 declarations; Maltsiniotis 2007)

**Sources**: [Quillen 1967](https://doi.org/10.1007/bfb0097438), *Homotopical algebra*; [Maltsiniotis 2007](https://doi.org/10.1016/j.crma.2007.03.011), *Le théorème de Quillen, d'adjonction des foncteurs dérivés, revisité*; [Kahn & Maltsiniotis 2008](https://doi.org/10.1016/j.aim.2008.03.010), *Structures de dérivabilité*; Hovey 1999, *Model Categories*


### Quillen Equivalences, Derived Equivalence Criterion, and Extremal Separation Witnesses

`PaperLib.AlgebraicTopology.ModelCategory.QuillenAdjunction.Equivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ModelCategory/QuillenAdjunction/Equivalence.lean) · 28 public theorems · 9 definitions · 567 lines

This module defines Quillen equivalences (`Adjunction.IsQuillenEquivalence`), proves Quillen's five-way derived equivalence criterion (`Adjunction.isQuillenEquivalence_tfae`), constructs the induced homotopy-category equivalence `Adjunction.derivedEquivalence`, establishes permanence under identities, opposites, and composition, and supplies `[Nontrivial]` extremal model-category separation witnesses distinguishing left/right Quillen functors, Quillen adjunctions, and Quillen equivalences.

**Main declarations**

- `CategoryTheory.Adjunction.IsQuillenEquivalence`, `CategoryTheory.Adjunction.isQuillenEquivalence_iff_symm`, `CategoryTheory.Adjunction.isQuillenEquivalence_iff_isIso_derivedAdjunction`, `CategoryTheory.Adjunction.isQuillenEquivalence_iff_isEquivalence_totalLeftDerived`, `CategoryTheory.Adjunction.isQuillenEquivalence_iff_isEquivalence_totalRightDerived`, `CategoryTheory.Adjunction.isQuillenEquivalence_tfae`, `CategoryTheory.Adjunction.derivedEquivalence`.
- `HomotopicalAlgebra.discreteToRightIndiscreteAdj`, `HomotopicalAlgebra.leftToRightIndiscreteAdj`, `HomotopicalAlgebra.rightToLeftIndiscreteAdj`, `HomotopicalAlgebra.not_isQuillenEquivalence_discreteToRightIndiscreteAdj_of_not_isIso`, `HomotopicalAlgebra.nontrivial_isQuillen_not_isQuillenEquivalence_bool`, `HomotopicalAlgebra.nontrivial_isQuillenEquivalence_distinct_bool`, `HomotopicalAlgebra.nontrivial_isQuillen_and_not`.

**Literature-linked results**

- *theorem, exact match* — Quillen's derived-equivalence criterion characterizing Quillen equivalences via equivalences of total derived functors on Ho(C) and Ho(D). (5 declarations; Hovey 1999)

**Sources**: Hovey 1999, *Model Categories*; [Quillen 1967](https://doi.org/10.1007/bfb0097438), *Homotopical algebra*; [Hirschhorn 2009](https://doi.org/10.1090/surv/099), *Model Categories and Their Localizations*


### Symmetric Sequences and Projective vs Levelwise Cofibrancy

`PaperLib.AlgebraicTopology.ModelCategory.SymmetricSequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ModelCategory/SymmetricSequence.lean) · 54 public theorems · 13 definitions · 1,017 lines

This module develops the homotopical algebra of symmetric sequences `FiniteBijection ⥤ C` valued in a category `C`, comparing projective cofibrations (defined by left lifting against levelwise trivial fibrations) with levelwise cofibrations. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.AlgebraicTopology.ModelCategory.symmetricSeqLevelwiseCofibrations`, `PaperLib.AlgebraicTopology.ModelCategory.symmetricSeqLevelwiseFibrations`, `PaperLib.AlgebraicTopology.ModelCategory.symmetricSeqLevelwiseWeakEquivalences`, `PaperLib.AlgebraicTopology.ModelCategory.symmetricSeqLevelwiseTrivialFibrations`, `PaperLib.AlgebraicTopology.ModelCategory.symmetricSeqProjectiveCofibrations`, `PaperLib.AlgebraicTopology.ModelCategory.IsLevelwiseCofibrant`, `PaperLib.AlgebraicTopology.ModelCategory.IsProjectivelyCofibrant`: levelwise and projective homotopical classes and object predicates on `FiniteBijection ⥤ C`.
- `PaperLib.AlgebraicTopology.ModelCategory.finiteBijectionHomEquiv`, `PaperLib.AlgebraicTopology.ModelCategory.instFintypeFiniteBijectionHom`, `PaperLib.AlgebraicTopology.ModelCategory.freeSymmetricSeq`, `PaperLib.AlgebraicTopology.ModelCategory.isInitialFreeSymmetricSeqObjOfNe`, `PaperLib.AlgebraicTopology.ModelCategory.freeSymmetricSeqAdj`: finite hom-types, free symmetric sequence functor, and evaluation adjunction.
- `PaperLib.AlgebraicTopology.ModelCategory.ModuleCatIntProjective.instModelCategoryModuleCatInt`, `PaperLib.AlgebraicTopology.ModelCategory.trivialArityTwoInt`: scoped projective model structure on `ModuleCat.{0} ℤ` and arity-`2` trivial-`Σ₂` separation sequence.

**Main results**

- `PaperLib.AlgebraicTopology.ModelCategory.isLevelwiseCofibrant_iff_initial_to`: levelwise cofibrancy characterization via `initial.to M`.
- `PaperLib.AlgebraicTopology.ModelCategory.freeSymmetricSeq_map_mem_projectiveCofibrations`, `PaperLib.AlgebraicTopology.ModelCategory.freeSymmetricSeq_map_mem_levelwiseCofibrations`, `retract_relativeCellComplex_freeSymmetricSeq_mem_projectiveCofibrations`, `retract_relativeCellComplex_freeSymmetricSeq_mem_levelwiseCofibrations`: free-generator and cellular projective-to-levelwise cofibrancy transport.
- `PaperLib.AlgebraicTopology.ModelCategory.isLevelwiseCofibrant_trivialArityTwoInt`, `PaperLib.AlgebraicTopology.ModelCategory.not_isProjectivelyCofibrant_trivialArityTwoInt`, `PaperLib.AlgebraicTopology.ModelCategory.isProjectivelyCofibrant_freeSymmetricSeq_int_arityTwo`, `exists_nontrivial_isLevelwiseCofibrant_and_not_isProjectivelyCofibrant`: strict separation between levelwise and projective cofibrancy over `ModuleCat ℤ`.

**Literature-linked results**

- *theorem, close match* — Projective-implies-levelwise cofibrancy for cellular symmetric sequences and strict separation between levelwise and projective cofibrancy over ℤ. (4 declarations; Berger & Moerdijk 2003)

**Sources**: [Berger & Moerdijk 2003](https://doi.org/10.1007/s00014-003-0772-y), *Axiomatic homotopy theory for operads*; [Hirschhorn 2009](https://doi.org/10.1090/surv/099), *Model Categories and Their Localizations*


### Transferred Homotopical Structures and Forgetful Cellular Cofibrancy

`PaperLib.AlgebraicTopology.ModelCategory.TransferredAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ModelCategory/TransferredAlgebra.lean) · 31 public theorems · 7 definitions · 671 lines

Given a functor `U : D ⥤ C` into a category `C` equipped with classes of fibrations and weak equivalences, right transfer creates fibrations (`PaperLib.HomotopicalAlgebra.transferredFibrations U`), weak equivalences (`PaperLib.HomotopicalAlgebra.transferredWeakEquivalences U`), and trivial fibrations (`PaperLib.HomotopicalAlgebra.transferredTrivialFibrations U`) as inverse images along `U`, and defines `PaperLib.HomotopicalAlgebra.transferredCofibrations U` as the left lifting class `(transferredTrivialFibrations U).llp`, with cofibrant objects `PaperLib.HomotopicalAlgebra.IsTransferredCofibrant U A` characterized by membership of `initial.to A` in `transferredCofibrations U`.

**Main definitions**

- `PaperLib.HomotopicalAlgebra.transferredFibrations`, `PaperLib.HomotopicalAlgebra.transferredWeakEquivalences`, `PaperLib.HomotopicalAlgebra.transferredTrivialFibrations`, `PaperLib.HomotopicalAlgebra.transferredCofibrations`: right-transferred homotopical morphism classes along `U : D ⥤ C`.
- `PaperLib.HomotopicalAlgebra.IsTransferredCofibrant`: right-transferred cofibrancy of objects in `D`.
- `PaperLib.HomotopicalAlgebra.instHasInitialMonadAlgebra`: scoped `HasInitial (Monad.Algebra T)` instance inherited from `HasInitial C` via `Monad.free T`.

**Main results**

- `PaperLib.HomotopicalAlgebra.transferredCofibrations_of_isIso` and closure instances (`instIsMultiplicativeTransferredCofibrations`, `instIsStableUnderRetractsTransferredCofibrations`, `instIsStableUnderCobaseChangeTransferredCofibrations`, `instIsStableUnderCoproductsTransferredCofibrations`, `instIsStableUnderTransfiniteCompositionTransferredCofibrations`): left-saturation calculus of transferred cofibrations.
- `PaperLib.HomotopicalAlgebra.map_mem_transferredCofibrations`, `PaperLib.HomotopicalAlgebra.transferredCofibrations_eq_llp_rlp_strictMap`, `PaperLib.HomotopicalAlgebra.isTransferredCofibrant_freeObj`, `PaperLib.HomotopicalAlgebra.isTransferredCofibrant_monadFreeObj`, `PaperLib.HomotopicalAlgebra.retract_mem_transferredCofibrations_of_relativeCellComplex`: adjunction, Eilenberg–Moore monad algebra, and relative cell complex transfer theorems.
- `PaperLib.HomotopicalAlgebra.cofibration_map_of_retract_transfiniteComposition`, `PaperLib.HomotopicalAlgebra.isCofibrant_obj_of_cellular_retract`, `PaperLib.HomotopicalAlgebra.isCofibrant_map_initial_of_forall_isTransferredCofibrant`: forgetful cofibrancy of cellular retracts and sharpness at the initial object.
- `PaperLib.HomotopicalAlgebra.exists_nontrivial_isTransferredCofibrant`, `PaperLib.HomotopicalAlgebra.exists_nontrivial_not_isTransferredCofibrant`, `PaperLib.HomotopicalAlgebra.exists_nontrivial_transferredCofibrations`, `PaperLib.HomotopicalAlgebra.exists_nontrivial_not_transferredCofibrations`: nontrivial positive and negative witnesses on involution-monad algebras over `Bool`.

**Sources**: [Berger & Moerdijk 2003](https://doi.org/10.1007/s00014-003-0772-y), *Axiomatic homotopy theory for operads*; [Berger & Moerdijk 2007](https://doi.org/10.1090/conm/431/08265), *Resolution of coloured operads and rectification of homotopy algebras*; [Schwede & Shipley 2000](https://doi.org/10.1112/s002461150001220x), *Algebras and Modules in Monoidal Model Categories*; [Hirschhorn 2009](https://doi.org/10.1090/surv/099), *Model Categories and Their Localizations*; [Muro 2011](https://doi.org/10.2140/agt.2011.11.1541), *Homotopy theory of nonsymmetric operads*; [Quillen 1967](https://doi.org/10.1007/bfb0097438), *Homotopical algebra*; [Fresse 2009](https://doi.org/10.1007/978-3-540-89056-0), *Modules over Operads and Functors*; [Yau 2016](https://doi.org/10.1090/gsm/170), *Colored Operads*


