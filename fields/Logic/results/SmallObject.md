# Small Object

Area `PaperLib.Logic.SmallObject` of DeepMind's PaperLib: 3 modules, 280 public theorems, 29 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DeltaGenSSetAdjInterop/DeltaNerveAdjunction` | 69 | Pointed and Locally Finite Delta-Generated Nerve Adjunction Bridge |
| `WeakFactorization/QuillenSmallObject` | 145 | Quillen's Small-Object Argument, Retract Argument, and Weak Factorization Systems |
| `WeakFactorizationReedy/HoveyReedyLatching` | 66 | Weak Factorization Systems, Retract Closure, Hovey Recognition, and Reedy Latching/Matching |

### Pointed and Locally Finite Delta-Generated Nerve Adjunction Bridge

`PaperLib.Logic.SmallObject.DeltaGenSSetAdjInterop.DeltaNerveAdjunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/SmallObject/DeltaGenSSetAdjInterop/DeltaNerveAdjunction.lean) · 69 public theorems · 18 definitions · 908 lines

Transports `SSet.toDeltaGeneratedAdj`, `CategoryTheory.nerve.orderComplexStratum`, `CategoryTheory.nerve.stratumContinuousMap`, `PartOrd.nerveToDeltaGenerated`, and `SSet.FilteredSimplex` onto pointed simplicial sets (`TauCeti.PointedSSet`) and locally finite simplicial sets (`SSet.LocallyFinite`):

1. **Adjunction triangles and pointed lift**: triangle identities, unit/counit comparisons with `sSetTopAdj`, native pointed delta-generated spaces `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.PointedDeltaGenerated`, pointed functors `pointedToDeltaGenerated ⊣ pointedDeltaGeneratedToSSet`, and the local-finiteness / local-compactness / proper-cover equivalences on `SSet.toDeltaGenerated`.
2. **Colimit, nerve-colimit, pushout, and retract preservation**: preservation of arbitrary colimits and limits by the unpointed and pointed adjoints, nerve colimit preservation (`PaperLib.AlgebraicTopology.PointedKanDeltaInterop.toDeltaGenerated_preservesColimits_nerve`), pushout and isomorphism preservation, retract preservation, and retract heredity of `SSet.LocallyFinite` (`PaperLib.AlgebraicTopology.PointedKanDeltaInterop.locallyFinite_of_retract_delta`).
3. **Poset-stratum filtration monotonicity and filtered-simplex transport**: sublevel and upper strata in `Realization (orderComplex P)` and `|nerve P|`, openness of upper strata, vertex evaluation, threshold monotonicity, support monotonicity, order-map naturality, and covariant pushforward `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.filteredSimplexMap` preserving `IsAdmissible` and `IsStrictlyAdmissible`.
4. **Concrete evaluations on finite linear orders**: explicit retract, local finiteness, strict stratum inclusion, and strict admissibility evaluations on `Fin 2` and `Fin 3` along `Fin.castSucc`.

**Main definitions**

- `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.PointedDeltaGenerated`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.pointedToDeltaGenerated`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.pointedDeltaGeneratedToSSet`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.pointedToDeltaGeneratedHomEquiv`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.pointedToDeltaGeneratedAdj`: pointed delta-generated spaces and the pointed realization–singular adjunction.
- `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.toDeltaGeneratedNerveColimit`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.toDeltaGeneratedMapIso`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.toDeltaGeneratedMapRetract`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.deltaGeneratedToSSetMapRetract`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.pointedToDeltaGeneratedMapRetract`: nerve colimit cocones, isomorphism preservation, and retract preservation witnesses.
- `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.orderComplexSublevelStratum`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.orderComplexUpperStratum`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.nerveSublevelStratum`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.nerveUpperStratum`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.filteredSimplexMap`: poset-stratum filtrations and covariant pushforward of filtered simplices.

**Main results**

- `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.toDeltaGeneratedAdj_left_triangle`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.toDeltaGeneratedAdj_right_triangle`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.pointedToDeltaGeneratedAdj_left_triangle`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.pointedToDeltaGeneratedAdj_right_triangle`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop` (`locallyFinite_iff_locallyCompactSpace_toDeltaGenerated`): triangle identities and local-finiteness / local-compactness equivalences.
- `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.toDeltaGenerated_preservesColimits_nerve`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.toDeltaGenerated_preservesPushout`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.locallyCompactSpace_of_continuous_retract`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.locallyFinite_of_retract`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.locallyFinite_of_retract_delta`: colimit, pushout, and retract-heredity results.
- `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.orderComplexUpperStratum_isOpen`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.nerveUpperStratum_isOpen`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.orderComplexStratum_monotone_inclusion`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.orderComplexStratum_orderComplexMap`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.isAdmissible_filteredSimplexMap`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.isStrictlyAdmissible_filteredSimplexMap`: openness, monotonicity, naturality, and admissibility preservation.

**Sources**: [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial homotopy theory*; [Quillen 1967](https://doi.org/10.1007/bfb0097438), *Homotopical algebra*; [Fritsch & Piccinini 1990](https://doi.org/10.1017/cbo9780511983948), *Cellular Structures in Topology*; Riehl 2017, *Category Theory in Context*


### Quillen's Small-Object Argument, Retract Argument, and Weak Factorization Systems

`PaperLib.Logic.SmallObject.WeakFactorization.QuillenSmallObject` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/SmallObject/WeakFactorization/QuillenSmallObject.lean) · 145 public theorems · 3 definitions · 1,274 lines

This module presents a self-contained categorical development of diagonal lifting orthogonality, saturated morphism classes, weak factorization systems, the retract argument, and Quillen's countable and cardinal small-object argument on canonical `CategoryTheory` carriers.

**Main Declarations**

- **Diagonal Lifting Predicate (`HasLiftingPropertyPair`)**:
- `HasLiftingPropertyPair` (with scoped infix notation `i ⧄ p`), `hasLiftingPropertyPair_def`, `hasLiftingPropertyPair_iff`, `hasLiftingPropertyPair_iff_commSq`, `hasLiftingPropertyPair_iff_arrow`, `hasLiftingPropertyPair_self_iff`, `hasLiftingPropertyPair_of_isIso_left`, `hasLiftingPropertyPair_of_isIso_right`, `hasLiftingPropertyPair_op_iff`, `hasLiftingPropertyPair_unop_iff`, `hasLiftingPropertyPair_iff_of_arrow_iso_left`, `hasLiftingPropertyPair_iff_of_arrow_iso_right`, `hasLiftingPropertyPair_iff_of_arrow_iso`, `hasLiftingPropertyPair_comp_left`, `hasLiftingPropertyPair_comp_right`, `hasLiftingPropertyPair_of_retract_left`, `hasLiftingPropertyPair_of_retract_right`, `hasLiftingPropertyPair_of_isPushout`, `hasLiftingPropertyPair_of_isPullback`, `hasLiftingPropertyPair_adjunction_iff`, `hasLiftingPropertyPair_of_isEquivalence_iff`, `mem_llp_iff_pair`, `mem_rlp_iff_pair`, `le_llp_iff_pair`, and `le_rlp_iff_pair`.
- **Antitone Galois Connection and Cellularly Generated Classes**:
- `llp_rlp_galoisConnection`, `le_llp_iff_le_rlp`, `llp_antitone`, `rlp_antitone`, `le_llp_rlp`, `le_rlp_llp`, `llp_rlp_monotone`, `rlp_llp_monotone`, `llp_rlp_llp`, `rlp_llp_rlp`, `llp_rlp_idempotent`, `rlp_llp_idempotent`, `llp_bot`, `rlp_bot`, `llp_top`, `rlp_top`, `llp_isomorphisms`, `rlp_isomorphisms`, `llp_sup`, `rlp_sup`, `llp_iSup`, `rlp_iSup`, `llp_op`, `rlp_op`, `llp_inf_rlp_llp`, `rlp_llp_inf_rlp`.
- Cellular hull APIs on `relativeCellComplexes` and `cellularClosure`: `relativeCellComplexes_eq_transfiniteCompositions`, `cellularClosure_eq_retracts_relativeCellComplexes`, `le_relativeCellComplexes`, `relativeCellComplexes_le_cellularClosure`, `le_cellularClosure`, `relativeCellComplexes_le_llp_rlp`, `cellularClosure_le_llp_rlp`, `relativeCellComplexes_monotone`, `cellularClosure_monotone`, `rlp_relativeCellComplexes`, `rlp_cellularClosure`, `llp_rlp_cellularClosure`, `relativeCellComplexes_le_iff`, `cellularClosure_le_iff`, `isomorphisms_le_relativeCellComplexes`, `isomorphisms_le_cellularClosure`, `cellularClosure_bot`, `cellularClosure_isomorphisms`, and `cellularClosure_top`.
- **Full Saturation Closure of `R.llp` and Dual Closure of `L.rlp`**:
- `llp_saturated_pushout_transfinite_retract` together with `llp_of_isIso`, `llp_comp_mem`, `llp_of_isPushout`, `llp_of_retract`, and `llp_of_transfiniteCompositionOfShape`.
- `rlp_saturated_pullback_product_retract` together with `rlp_of_isIso`, `rlp_comp_mem`, `rlp_of_isPullback`, and `rlp_of_retract`.
- **Weak Factorization Systems (`WeakFactorizationSystem`)**:
- `WeakFactorizationSystem`, `weakFactorizationSystem_def`, `weakFactorizationSystem_iff`, `weakFactorizationSystem_iff_llp_rlp`, `weakFactorizationSystem_iff_retract_lifting_factorization`, `WeakFactorizationSystem.mk_of_llp_rlp`, `WeakFactorizationSystem.mk'`, `WeakFactorizationSystem.unique_left`, `WeakFactorizationSystem.unique_right`, `WeakFactorizationSystem.left_le_iff_right_le`, `WeakFactorizationSystem.left_eq_iff_right_eq`, `WeakFactorizationSystem.inf_eq_isomorphisms`, `WeakFactorizationSystem.isIso_of_mem_left_of_mem_right`, `WeakFactorizationSystem.left_saturated_closure`, `WeakFactorizationSystem.right_saturated_closure`, `WeakFactorizationSystem.op`, `WeakFactorizationSystem.unop`, `WeakFactorizationSystem.over`, `WeakFactorizationSystem.under`, `weakFactorizationSystem_op_iff`, `weakFactorizationSystem_unop_iff`, `weakFactorizationSystem_isomorphisms_top`, `weakFactorizationSystem_top_isomorphisms`, `weakFactorizationSystem_map_iff`, and `weakFactorizationSystem_inverseImage_iff`.
- **The Retract Argument (`retractArgument_weakFactorization`)**:
- `retractArgument_left`, `retractArgument_right`, `retractArgument_left_of_pair`, `retractArgument_right_of_pair`, `llp_eq_retracts_of_le_llp_of_hasFactorization`, `rlp_eq_retracts_of_le_rlp_of_hasFactorization`, `retractArgument_weakFactorization`, `retractArgument_weakFactorization_dual`, `retractArgument_relativeCellComplexes_eq_retracts`, and `retractArgument_relativeCellComplexes_weakFactorization`.
- **Quillen's Countable and Cardinal Small-Object Argument and `Type u` Witnesses**:
- `smallObjectFunctorialFactorization`, `quillenSmallObjectArgument`, `quillenCardinalSmallObjectArgument`, `quillenCountableSmallObjectArgument`, and `weakFactorizationSystem_rightInduced_of_hasSmallObjectArgument`.
- Concrete `Type u` instantiations and `[Nontrivial]` witnesses: `hasLiftingPropertyPair_mono_epi_type`, `hasFunctorialFactorization_monomorphisms_epimorphisms_type`, `weakFactorizationSystem_monomorphisms_epimorphisms_type`, `quillenSmallObjectArgument_finite_domains_type`, `quillenSmallObjectArgument_single_finite_type`, `exists_nontrivial_wfs_monomorphisms_epimorphisms_type`, `exists_nontrivial_single_cell_witness_type`, `not_weakFactorizationSystem_isomorphisms_self_type`, `not_weakFactorizationSystem_top_self_type`, `exists_nontrivial_not_weakFactorizationSystem_type`, `exists_nontrivial_not_mem_cellularClosure_type`, and `not_hasSmallObjectArgument_top_type`.
- All results are proved under standard Lean axioms.

**Sources**: [Quillen 1967](https://doi.org/10.1007/bfb0097438), *Homotopical algebra*; [Hovey 2007](https://doi.org/10.1090/surv/063), *Model Categories*; [Riehl 2014](https://doi.org/10.1017/cbo9781107261457), *Categorical Homotopy Theory*; [Hirschhorn 2009](https://doi.org/10.1090/surv/099), *Model Categories and Their Localizations*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial homotopy theory*


### Weak Factorization Systems, Retract Closure, Hovey Recognition, and Reedy Latching/Matching

`PaperLib.Logic.SmallObject.WeakFactorizationReedy.HoveyReedyLatching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/SmallObject/WeakFactorizationReedy/HoveyReedyLatching.lean) · 66 public theorems · 8 definitions · 1,214 lines

This module develops weak factorization systems via diagonal lifting orthogonality, the retract argument and complete saturation of left and right lifting classes, relative cell complexes and small-object cofibrant generation, Hovey's recognition theorem for cofibrantly generated model categories, and Reedy degree induction via latching and matching objects, proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Logic.SmallObject.HoveyReedy.WeakFactorizationSystem`: orthogonality and factorization predicate for weak factorization systems `(L, R)`.
- `PaperLib.Logic.SmallObject.HoveyReedy.cellClass`, `PaperLib.Logic.SmallObject.HoveyReedy.cofClass`: relative `I`-cell complexes and cellular retract closure in universe `w`.
- `PaperLib.Logic.SmallObject.HoveyReedy.hoveyRecognitionOfCofInfWELe`, `PaperLib.Logic.SmallObject.HoveyReedy.hoveyRecognitionOfFibInfWELe`, `PaperLib.Logic.SmallObject.HoveyReedy.hoveyRecognitionModelCategory`: cofibrantly generated model structures constructed from Hovey's Case A, Case B, or unified recognition hypotheses.

**Main results**

- `PaperLib.Logic.SmallObject.HoveyReedy.weakFactorizationSystem_tfae`, `PaperLib.Logic.SmallObject.HoveyReedy.weakFactorizationSystem_left_eq_iff_right_eq`, `PaperLib.Logic.SmallObject.HoveyReedy.weakFactorizationSystem_op_iff`: orthogonality characterizations, mutual determination, and duality for weak factorization systems.
- `PaperLib.Logic.SmallObject.HoveyReedy.retractArgument_left`, `PaperLib.Logic.SmallObject.HoveyReedy.retractArgument_right`, `PaperLib.Logic.SmallObject.HoveyReedy.llp_rlp_eq_retracts_of_factorization`, `PaperLib.Logic.SmallObject.HoveyReedy.rlp_eq_retracts_of_factorization`, `PaperLib.Logic.SmallObject.HoveyReedy.leftLiftingClass_pushoutTransfiniteRetract_closed`, `PaperLib.Logic.SmallObject.HoveyReedy.rightLiftingClass_pullbackProductRetract_closed`: the Retract Argument and complete saturation of lifting classes.
- `PaperLib.Logic.SmallObject.HoveyReedy.cofClass_eq_llp_rlp`, `PaperLib.Logic.SmallObject.HoveyReedy.cofClass_minimal_leftSaturated`, `PaperLib.Logic.SmallObject.HoveyReedy.cofibrantlyGeneratedWFS`: minimality of cellular closure and small-object cofibrant generation.
- `PaperLib.Logic.SmallObject.HoveyReedy.hoveyRecognitionModelCategory_unique`, `PaperLib.Logic.SmallObject.HoveyReedy.hoveyRecognition_cofibrations`, `PaperLib.Logic.SmallObject.HoveyReedy.hoveyRecognition_fibrations`, `PaperLib.Logic.SmallObject.HoveyReedy.hoveyRecognition_weakEquivalences`, `PaperLib.Logic.SmallObject.HoveyReedy.hoveyRecognition_trivialCofibrations`, `PaperLib.Logic.SmallObject.HoveyReedy.hoveyRecognition_trivialFibrations`, `PaperLib.Logic.SmallObject.HoveyReedy.hoveyRecognition_two_out_of_six`, `PaperLib.Logic.SmallObject.HoveyReedy.hoveyRecognition_brown_factorization`, `PaperLib.Logic.SmallObject.HoveyReedy.hoveyRecognition_homotopyCategory_exists`: Hovey's recognition theorem, uniqueness, two-out-of-six, Brown factorizations, and homotopy category localization.
- `PaperLib.Logic.SmallObject.HoveyReedy.reedyCategory_latchingMatching_lifting`, `PaperLib.Logic.SmallObject.HoveyReedy.reedyCofibration_iff_relativeLatchingMap`, `PaperLib.Logic.SmallObject.HoveyReedy.reedyTrivialCofibration_iff_relativeLatchingMap`, `PaperLib.Logic.SmallObject.HoveyReedy.reedyFibration_iff_relativeMatchingMap`, `PaperLib.Logic.SmallObject.HoveyReedy.reedyTrivialFibration_iff_relativeMatchingMap`, `PaperLib.Logic.SmallObject.HoveyReedy.reedyCofibrant_iff_latchingMap`, `PaperLib.Logic.SmallObject.HoveyReedy.reedyFibrant_iff_matchingMap`: Reedy degree induction, inductive lifting, and latching/matching characterizations.
- `PaperLib.Logic.SmallObject.HoveyReedy.exists_nontrivial_hovey_type`, `PaperLib.Logic.SmallObject.HoveyReedy.exists_nontrivial_wfs_reedy`: non-degenerate witnesses on `Type u`, `SimplexCategory`, and `Fin 2 ⥤ Type 0`.

**Sources**: [Quillen 1967](https://doi.org/10.1007/bfb0097438), *Homotopical algebra*; [Brown 1973](https://doi.org/10.1090/s0002-9947-1973-0341469-9), *Abstract homotopy theory and generalized sheaf cohomology*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial homotopy theory*; [Riehl & Verity 2022](https://doi.org/10.1017/9781108936880), *Elements of ∞-Category Theory*


