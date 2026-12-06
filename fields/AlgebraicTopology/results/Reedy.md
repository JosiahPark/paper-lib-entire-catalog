# Reedy

Area `PaperLib.AlgebraicTopology.Reedy` of DeepMind's PaperLib: 9 modules, 289 public theorems, 116 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Constructions` | 75 | Direct and Inverse Categories, Permanence Constructions, and Reedy Examples |
| `LatchingMatching` | 59 | Latching and Matching Categories, Objects, and Relative Morphisms |
| `ModelCategory/Basic` | 28 | The Reedy Closed Model Structure and Degree-Independence |
| `ModelCategory/CofibrantFibrant` | 28 | Reedy Cofibrant and Fibrant Diagrams and Constant-Diagram Adjunctions |
| `ModelCategory/Examples` | 19 | Simplicial, Cosimplicial, and Walking-Arrow Examples of Reedy Model Structures |
| `Orthogonal` | 58 | Degree Rigidity, Cancellation, and Orthogonal Factorization of Reedy Structures |
| `WeakFactorization/Basic` | 12 | Reedy Left and Right Morphism Classes, Closure Properties, and Levelwise Collapse |
| `WeakFactorization/Factorization` | 2 | Reedy Inductive Factorization and Weak Factorization Systems |
| `WeakFactorization/Lifting` | 8 | Reedy Inductive Lifting, Levelwise Containment, and Separation Witnesses |

### Direct and Inverse Categories, Permanence Constructions, and Reedy Examples

`PaperLib.AlgebraicTopology.Reedy.Constructions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Reedy/Constructions.lean) · 75 public theorems · 36 definitions · 1,046 lines

This module develops direct and inverse structures on categories, their equivalence with one-sided Reedy structures, categorical permanence operations for `HomotopicalAlgebra.ReedyStructure`, and canonical ordinal, simplicial, truncated simplicial, bisimplicial, and non-Reedy examples.

**Main declarations**

- `HomotopicalAlgebra.DirectStructure`, `HomotopicalAlgebra.InverseStructure`, `HomotopicalAlgebra.DirectStructure.opEquiv`, `HomotopicalAlgebra.InverseStructure.opEquiv`: degree structures strictly increasing or decreasing along non-identity morphisms and `Cᵒᵖ` duality.
- `HomotopicalAlgebra.DirectStructure.equivReedyStructure`, `HomotopicalAlgebra.InverseStructure.equivReedyStructure`: equivalences with one-sided Reedy structures `(identities C, ⊤)` and `(⊤, identities C)`.
- `HomotopicalAlgebra.ReedyStructure.degLT`, `HomotopicalAlgebra.ReedyStructure.degLE`, `HomotopicalAlgebra.ReedyStructure.over`, `HomotopicalAlgebra.ReedyStructure.under`, `HomotopicalAlgebra.ReedyStructure.fullSubcategory`, `HomotopicalAlgebra.ReedyStructure.fullSubcategoryOfDownwardClosed`, `HomotopicalAlgebra.ReedyStructure.degLTReedyStructure`, `HomotopicalAlgebra.ReedyStructure.degLEReedyStructure`, `HomotopicalAlgebra.ReedyStructure.prod`: degree filtrations and permanence under slices, coslices, factorization-closed/downward-closed full subcategories, and `ℕ`-graded products.
- `HomotopicalAlgebra.DirectStructure.fin`, `HomotopicalAlgebra.ReedyStructure.fin`, `HomotopicalAlgebra.DirectStructure.nat`, `HomotopicalAlgebra.ReedyStructure.nat`, `HomotopicalAlgebra.InverseStructure.finOp`, `HomotopicalAlgebra.ReedyStructure.finOp`, `HomotopicalAlgebra.InverseStructure.natOp`, `HomotopicalAlgebra.ReedyStructure.natOp`, `SimplexCategory.Truncated.reedyStructure`, `SimplexCategory.bisimplicialReedyStructure`: canonical ordinal, truncated simplicial, and bisimplicial Reedy structures.
- `HomotopicalAlgebra.ReedyStructure.isEmpty_of_exists_iso_not_identities`, `HomotopicalAlgebra.ReedyStructure.isEmpty_singleObj`, `HomotopicalAlgebra.ReedyStructure.isEmpty_singleObj_multiplicative_zmod_two`, `HomotopicalAlgebra.ReedyStructure.fin_two_dichotomy`: non-Reedy obstructions and `[Nontrivial]` dichotomy witnesses.

**Literature-linked results**

- *theorem, close match* — Degree rigidity in direct and inverse categories and classification on Fin 2. (3 declarations; Hirschhorn 2009; Hovey 2007)

**Sources**: [Hirschhorn 2009](https://doi.org/10.1090/surv/099), *Model Categories and Their Localizations*; [Hovey 2007](https://doi.org/10.1090/surv/063), *Model Categories*; [Riehl 2014](https://doi.org/10.1017/cbo9781107261457), *Categorical Homotopy Theory*


### Latching and Matching Categories, Objects, and Relative Morphisms

`PaperLib.AlgebraicTopology.Reedy.LatchingMatching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Reedy/LatchingMatching.lean) · 59 public theorems · 39 definitions · 1,039 lines

This module develops latching and matching indexing categories, functorial latching and matching objects and morphisms, relative latching and matching morphisms, arrow-category functors, direct/inverse slice inheritance, iterated latching and matching equivalences, boundary degeneracies, and simplicial local finiteness associated with morphism classes and Reedy structures on a category `C`.

**Main declarations**

- `HomotopicalAlgebra.latchingObjProp`, `HomotopicalAlgebra.LatchingCategory`, `HomotopicalAlgebra.latchingProj`, `HomotopicalAlgebra.matchingObjProp`, `HomotopicalAlgebra.MatchingCategory`, `HomotopicalAlgebra.matchingProj`: full subcategories of `Over x` and `Under x` spanned by non-identity morphisms in `W₂` and `W₁`.
- `HomotopicalAlgebra.mem_latchingObjProp_iff_deg_lt`, `HomotopicalAlgebra.ReedyStructure.latchingDirectStructure`, `HomotopicalAlgebra.mem_matchingObjProp_iff_deg_lt`, `HomotopicalAlgebra.ReedyStructure.matchingInverseStructure`, `HomotopicalAlgebra.latchingOpEquivalence`, `HomotopicalAlgebra.matchingOpEquivalence`: degree characterizations, direct/inverse slice structures, and opposite-category equivalences.
- `HomotopicalAlgebra.ReedyStructure.iteratedLatchingEquivalence`, `HomotopicalAlgebra.ReedyStructure.hasColimitsOfShape_iteratedLatching`, `HomotopicalAlgebra.ReedyStructure.iteratedMatchingEquivalence`, `HomotopicalAlgebra.ReedyStructure.hasLimitsOfShape_iteratedMatching`: iterated latching/matching equivalences and transfer of (co)limit existence.
- `HomotopicalAlgebra.latchingDiagram`, `HomotopicalAlgebra.latchingObj`, `HomotopicalAlgebra.latchingMap`, `HomotopicalAlgebra.latchingObjMap`, `HomotopicalAlgebra.relativeLatchingObj`, `HomotopicalAlgebra.relativeLatchingMap`, `HomotopicalAlgebra.relativeLatchingArrowFunctor`, `HomotopicalAlgebra.matchingDiagram`, `HomotopicalAlgebra.matchingObj`, `HomotopicalAlgebra.matchingMap`, `HomotopicalAlgebra.matchingObjMap`, `HomotopicalAlgebra.relativeMatchingObj`, `HomotopicalAlgebra.relativeMatchingMap`, `HomotopicalAlgebra.relativeMatchingArrowFunctor`: latching/matching objects, canonical and relative morphisms, and `Arrow (C ⥤ D) ⥤ Arrow D`.
- `HomotopicalAlgebra.isInitialLatchingObj`, `HomotopicalAlgebra.relativeLatchingArrowIsoOfIsEmpty`, `HomotopicalAlgebra.isTerminalMatchingObj`, `HomotopicalAlgebra.relativeMatchingArrowIsoOfIsEmpty`, `HomotopicalAlgebra.ReedyStructure.relativeLatchingArrowIsoIterated`, `HomotopicalAlgebra.ReedyStructure.relativeMatchingArrowIsoIterated`: boundary arrow isomorphisms over empty indexing categories and iterated arrow isomorphisms.
- `SimplexCategory.instFinCategoryLatching`, `SimplexCategory.instFinCategoryMatching`, `SimplexCategory.instFinCategoryOpLatching`, `SimplexCategory.instFinCategoryOpMatching`, `SimplexCategory.latching_matching_dichotomy`: local finiteness and `[Nontrivial]` dichotomy.

**Literature-linked results**

- *theorem, exact match* — Vanishing of degree-zero latching/matching categories and simplicial latching/matching dichotomy. (3 declarations; Hirschhorn 2009; Hovey 2007)

**Sources**: [Hirschhorn 2009](https://doi.org/10.1090/surv/099), *Model Categories and Their Localizations*; [Hovey 2007](https://doi.org/10.1090/surv/063), *Model Categories*; [Riehl 2014](https://doi.org/10.1017/cbo9781107261457), *Categorical Homotopy Theory*


### The Reedy Closed Model Structure and Degree-Independence

`PaperLib.AlgebraicTopology.Reedy.ModelCategory.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Reedy/ModelCategory/Basic.lean) · 28 public theorems · 6 definitions · 507 lines

This module defines the degree-independent Reedy cofibration, fibration, and levelwise weak-equivalence structures on functor categories `C ⥤ D`, proves direct colimit and inverse limit weak-factorization-system transport, establishes exact characterizations of Reedy acyclic cofibrations and Reedy acyclic fibrations, and constructs the Reedy closed model category structure on `C ⥤ D` (with its direct and inverse specializations and complete degree-independence).

**Main declarations**

- `HomotopicalAlgebra.levelwiseCategoryWithWeakEquivalences`, `HomotopicalAlgebra.reedyCategoryWithCofibrations`, `HomotopicalAlgebra.reedyCategoryWithFibrations`: degree-independent homotopical morphism-class structures on `C ⥤ D`.
- `HomotopicalAlgebra.const_map_mem_reedyRight_of_eq_identities`, `HomotopicalAlgebra.const_map_mem_reedyLeft_of_eq_identities`, `HomotopicalAlgebra.ReedyStructure.reedyLeft_eq_of_prop₁_eq`, `HomotopicalAlgebra.ReedyStructure.reedyRight_eq_of_prop₂_eq`: constant-diagram transport and one-sided determination of Reedy classes.
- `HomotopicalAlgebra.ReedyStructure.colimMap_mem_of_reedyLeft`, `HomotopicalAlgebra.ReedyStructure.limMap_mem_of_reedyRight`, `HomotopicalAlgebra.ReedyStructure.reedyLeft_trivialCofibrations_eq`, `HomotopicalAlgebra.ReedyStructure.mem_reedyLeft_trivialCofibrations_iff`, `HomotopicalAlgebra.ReedyStructure.reedyRight_trivialFibrations_eq`, `HomotopicalAlgebra.ReedyStructure.mem_reedyRight_trivialFibrations_iff`: direct colimit and inverse limit lifting transport and exact characterizations of Reedy acyclic morphisms.
- `HomotopicalAlgebra.ReedyStructure.modelCategory`, `HomotopicalAlgebra.ReedyStructure.modelCategory_eq`, `HomotopicalAlgebra.DirectStructure.modelCategory`, `HomotopicalAlgebra.InverseStructure.modelCategory`: the Reedy closed model structure on `C ⥤ D` and its complete independence from the degree scale and degree function.

**Literature-linked results**

- *theorem, exact match* — Degreewise characterizations of Reedy trivial cofibrations/fibrations and colimit/limit preservation. (4 declarations; Hirschhorn 2009; Hovey 2007)

**Sources**: [Hirschhorn 2009](https://doi.org/10.1090/surv/099), *Model Categories and Their Localizations*; [Hovey 2007](https://doi.org/10.1090/surv/063), *Model Categories*; [Riehl 2014](https://doi.org/10.1017/cbo9781107261457), *Categorical Homotopy Theory*; [Quillen 1967](https://doi.org/10.1007/bfb0097438), *Homotopical algebra*


### Reedy Cofibrant and Fibrant Diagrams and Constant-Diagram Adjunctions

`PaperLib.AlgebraicTopology.Reedy.ModelCategory.CofibrantFibrant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Reedy/ModelCategory/CofibrantFibrant.lean) · 28 public theorems · 4 definitions · 379 lines

This module characterizes Reedy cofibrant and Reedy fibrant diagrams via latching and matching maps, proves levelwise and latching/matching cofibrancy and fibrancy, and establishes Quillen-type preservation along the constant-diagram adjunctions `colim ⊣ const` (over direct categories) and `const ⊣ lim` (over inverse categories).

**Main declarations**

- `HomotopicalAlgebra.isInitialLatchingObjOfForallIsInitial`, `HomotopicalAlgebra.isIso_latchingMap_of_forall_isInitial`, `HomotopicalAlgebra.relativeLatchingArrowIsoOfForallIsInitial`, `HomotopicalAlgebra.reedyLeft_initial_to_iff`, `HomotopicalAlgebra.isCofibrant_reedy_iff`, `HomotopicalAlgebra.ReedyStructure.isCofibrant_obj_of_reedy`, `HomotopicalAlgebra.ReedyStructure.isCofibrant_latchingObj_of_reedy`: Reedy cofibrant characterizations and component/latching cofibrancy.
- `HomotopicalAlgebra.isTerminalMatchingObjOfForallIsTerminal`, `HomotopicalAlgebra.isIso_matchingMap_of_forall_isTerminal`, `HomotopicalAlgebra.relativeMatchingArrowIsoOfForallIsTerminal`, `HomotopicalAlgebra.reedyRight_terminal_from_iff`, `HomotopicalAlgebra.isFibrant_reedy_iff`, `HomotopicalAlgebra.ReedyStructure.isFibrant_obj_of_reedy`, `HomotopicalAlgebra.ReedyStructure.isFibrant_matchingObj_of_reedy`: Reedy fibrant characterizations and component/matching fibrancy.
- `HomotopicalAlgebra.const_map_reedy_fibration_of_eq_identities`, `HomotopicalAlgebra.const_map_reedy_trivialFibration_of_eq_identities`, `HomotopicalAlgebra.const_map_reedy_cofibration_of_eq_identities`, `HomotopicalAlgebra.const_map_reedy_trivialCofibration_of_eq_identities`, `HomotopicalAlgebra.ReedyStructure.colim_map_cofibration_of_reedy`, `HomotopicalAlgebra.ReedyStructure.colim_map_trivialCofibration_of_reedy`, `HomotopicalAlgebra.ReedyStructure.lim_map_fibration_of_reedy`, `HomotopicalAlgebra.ReedyStructure.lim_map_trivialFibration_of_reedy`, `HomotopicalAlgebra.DirectStructure.colim_map_cofibration`, `HomotopicalAlgebra.DirectStructure.colim_map_trivialCofibration`, `HomotopicalAlgebra.InverseStructure.lim_map_fibration`, `HomotopicalAlgebra.InverseStructure.lim_map_trivialFibration`: constant-diagram adjunction preservation.

**Literature-linked results**

- *theorem, exact match* — Latching/matching characterizations of Reedy cofibrancy and fibrancy, objectwise inheritance, and colim/lim Quillen preservation. (8 declarations; Hirschhorn 2009; Hovey 2007)

**Sources**: [Hirschhorn 2009](https://doi.org/10.1090/surv/099), *Model Categories and Their Localizations*; [Hovey 2007](https://doi.org/10.1090/surv/063), *Model Categories*; [Riehl 2014](https://doi.org/10.1017/cbo9781107261457), *Categorical Homotopy Theory*


### Simplicial, Cosimplicial, and Walking-Arrow Examples of Reedy Model Structures

`PaperLib.AlgebraicTopology.Reedy.ModelCategory.Examples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Reedy/ModelCategory/Examples.lean) · 19 public theorems · 6 definitions · 706 lines

This module constructs the canonical simplicial and cosimplicial Reedy closed model structures `HomotopicalAlgebra.simplicialReedyModelCategory` and `HomotopicalAlgebra.cosimplicialReedyModelCategory`, establishes finiteness of latching and matching categories over finite index categories, builds the nontrivial bicomplete model category `HomotopicalAlgebra.typeProdModelCategory` on `Type 0 × Type 0`, and exhibits walking-arrow strictness and Reedy cofibrant/fibrant separation witnesses over `Fin 2`.

**Main declarations**

- `HomotopicalAlgebra.simplicialReedyModelCategory`, `HomotopicalAlgebra.cosimplicialReedyModelCategory`: simplicial and cosimplicial Reedy closed model structures over any closed model category `D`.
- `HomotopicalAlgebra.instFinCategoryLatchingOfFinCategory`, `HomotopicalAlgebra.instFinCategoryMatchingOfFinCategory`: finiteness of latching and matching categories over `[FinCategory C]`.
- `HomotopicalAlgebra.InverseStructure.finTwo`, `HomotopicalAlgebra.ReedyStructure.finTwoInv`: canonical inverse Reedy structure on `Fin 2`.
- `HomotopicalAlgebra.typeProdModelCategory`, `HomotopicalAlgebra.typeProd_classes_pairwise_ne_and_nontrivial`, `HomotopicalAlgebra.reedyLeft_typeProd_lt_functorCategory_fin_two`, `HomotopicalAlgebra.reedyRight_typeProd_lt_functorCategory_fin_two`, `HomotopicalAlgebra.exists_fin_two_reedy_cofibrant_and_not_cofibrant`, `HomotopicalAlgebra.exists_fin_two_reedy_fibrant_and_not_fibrant`, `HomotopicalAlgebra.exists_bicomplete_modelCategory_strict_reedy_fin_two`: bicomplete model category witness on `Type 0 × Type 0` and walking-arrow strictness and cofibrant/fibrant separation witnesses.

**Literature-linked results**

- *theorem, close match* — Strictness of Reedy cofibrations/fibrations relative to levelwise classes over Fin 2. (4 declarations; Hirschhorn 2009; Goerss & Jardine 2009)

**Sources**: [Hirschhorn 2009](https://doi.org/10.1090/surv/099), *Model Categories and Their Localizations*; [Hovey 2007](https://doi.org/10.1090/surv/063), *Model Categories*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*


### Degree Rigidity, Cancellation, and Orthogonal Factorization of Reedy Structures

`PaperLib.AlgebraicTopology.Reedy.Orthogonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Reedy/Orthogonal.lean) · 58 public theorems · 1 definitions · 556 lines

This module develops the morphism-degree characterizations, strict isomorphism and endomorphism rigidity, one-sided cancellation laws, unique diagonal lifting property, and orthogonal factorization system associated with a Reedy structure `HomotopicalAlgebra.ReedyStructure W₁ W₂ α` on an arbitrary category `C`.

**Main declarations**

- `HomotopicalAlgebra.ReedyStructure.degHom_of_prop₂`, `HomotopicalAlgebra.ReedyStructure.degHom_of_prop₁`, `HomotopicalAlgebra.ReedyStructure.degHom_eq_deg_left_iff`, `HomotopicalAlgebra.ReedyStructure.degHom_eq_deg_right_iff`, `HomotopicalAlgebra.ReedyStructure.degHom_lt_deg_left_iff`, `HomotopicalAlgebra.ReedyStructure.degHom_lt_deg_right_iff`, `HomotopicalAlgebra.ReedyStructure.degHom_op`: characterizations of membership in `W₂` and `W₁` via equality or strict drop of the factorization degree `degHom`, together with invariance of `degHom` under passing to the opposite Reedy structure.
- `HomotopicalAlgebra.ReedyStructure.identities_iff_prop₁_and_prop₂`, `HomotopicalAlgebra.ReedyStructure.inf_eq_identities`, `HomotopicalAlgebra.ReedyStructure.identities_of_isIso`, `HomotopicalAlgebra.ReedyStructure.isomorphisms_eq_identities`, `HomotopicalAlgebra.ReedyStructure.eq_id_of_isIso`, `HomotopicalAlgebra.ReedyStructure.subsingleton_iso`, `HomotopicalAlgebra.ReedyStructure.uniqueIsoRefl`, `HomotopicalAlgebra.ReedyStructure.eq_id_of_prop₁_end`, `HomotopicalAlgebra.ReedyStructure.eq_id_of_prop₂_end`, `HomotopicalAlgebra.ReedyStructure.degHom_end_eq_deg_iff`, `HomotopicalAlgebra.ReedyStructure.degHom_end_lt_iff`: collapse of `W₁ ⊓ W₂` and `isomorphisms C` to `identities C`, triviality of automorphisms, and endomorphism degree rigidity.
- `HomotopicalAlgebra.ReedyStructure.prop₁_of_comp_left`, `HomotopicalAlgebra.ReedyStructure.prop₂_of_comp_right`, `HomotopicalAlgebra.ReedyStructure.prop₁_comp_left_iff`, `HomotopicalAlgebra.ReedyStructure.prop₂_comp_right_iff`, `HomotopicalAlgebra.ReedyStructure.hasOfPrecompProperty_left`, `HomotopicalAlgebra.ReedyStructure.hasOfPostcompProperty_right`: right cancellation of inverse morphisms in `W₁` and left cancellation of direct morphisms in `W₂`.
- `HomotopicalAlgebra.ReedyStructure.hasUniqueLiftingProperty`, `HomotopicalAlgebra.ReedyStructure.hasLiftingProperty`, `HomotopicalAlgebra.ReedyStructure.isOrthogonalFactorization`, `HomotopicalAlgebra.ReedyStructure.isWeakFactorizationSystem`, `HomotopicalAlgebra.ReedyStructure.ullp_eq`, `HomotopicalAlgebra.ReedyStructure.urlp_eq`, `HomotopicalAlgebra.ReedyStructure.llp_eq`, `HomotopicalAlgebra.ReedyStructure.rlp_eq`, `HomotopicalAlgebra.ReedyStructure.prop₁_eq_iff_prop₂_eq`, `HomotopicalAlgebra.ReedyStructure.prop₁_eq_identities_iff_prop₂_eq_top`, `HomotopicalAlgebra.ReedyStructure.prop₂_eq_identities_iff_prop₁_eq_top`: unique diagonal lifting of `W₁` against `W₂`, orthogonal and weak factorization system structure, retract and (co)base-change/(co)product stability, mutual determination of `W₁` and `W₂`, and characterizations of one-sided Reedy structures.
- `HomotopicalAlgebra.ReedyStructure.exists_simplexCategory_end_degHom_lt`, `HomotopicalAlgebra.ReedyStructure.exists_simplexCategory_nontrivial_reedy`: domain-authentic witnesses on `SimplexCategory` separating `W₁`, `W₂`, `identities`, and `⊤`, and exhibiting a non-identity endomorphism of `⦋1⦌` strictly lowering `degHom` from `1` to `0`.

**Literature-linked results**

- *theorem, exact match* — Rigidity of isomorphisms, unique epi-mono Reedy factorization, orthogonal factorization system, and SimplexCategory degeneracy-face lifting. (7 declarations; Hirschhorn 2009; Riehl 2014)

**Sources**: [Hirschhorn 2009](https://doi.org/10.1090/surv/099), *Model Categories and Their Localizations*; [Riehl 2014](https://doi.org/10.1017/cbo9781107261457), *Categorical Homotopy Theory*


### Reedy Left and Right Morphism Classes, Closure Properties, and Levelwise Collapse

`PaperLib.AlgebraicTopology.Reedy.WeakFactorization.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Reedy/WeakFactorization/Basic.lean) · 12 public theorems · 2 definitions · 233 lines

This module defines the degree-independent Reedy left and right morphism classes `HomotopicalAlgebra.reedyLeft` and `HomotopicalAlgebra.reedyRight` on functor categories `C ⥤ D`, establishes their categorical closure properties (`RespectsIso`, `ContainsIdentities`, `IsStableUnderRetracts`, `IsStableUnderComposition`, `IsMultiplicative`), and proves their levelwise collapse on direct and inverse categories.

**Main declarations**

- `HomotopicalAlgebra.reedyLeft`, `HomotopicalAlgebra.reedyRight`, `HomotopicalAlgebra.reedyLeft_monotone`, `HomotopicalAlgebra.reedyRight_monotone`: Reedy left and right morphism classes on `C ⥤ D` defined solely from `(W₁, W₂)`.
- `HomotopicalAlgebra.instRespectsIsoReedyLeft`, `HomotopicalAlgebra.instContainsIdentitiesReedyLeft`, `HomotopicalAlgebra.isomorphisms_le_reedyLeft`, `HomotopicalAlgebra.instIsStableUnderRetractsReedyLeft`, `HomotopicalAlgebra.instIsStableUnderCompositionReedyLeft`, `HomotopicalAlgebra.instIsMultiplicativeReedyLeft`, `HomotopicalAlgebra.instRespectsIsoReedyRight`, `HomotopicalAlgebra.instContainsIdentitiesReedyRight`, `HomotopicalAlgebra.isomorphisms_le_reedyRight`, `HomotopicalAlgebra.instIsStableUnderRetractsReedyRight`, `HomotopicalAlgebra.instIsStableUnderCompositionReedyRight`, `HomotopicalAlgebra.instIsMultiplicativeReedyRight`: categorical closure of Reedy classes.
- `HomotopicalAlgebra.hasLimitsOfShape_matchingCategory_identities`, `HomotopicalAlgebra.reedyRight_identities_eq`, `HomotopicalAlgebra.hasColimitsOfShape_latchingCategory_identities`, `HomotopicalAlgebra.reedyLeft_identities_eq`: direct and inverse levelwise collapse.

**Literature-linked results**

- *theorem, exact match* — Invariance under isomorphism and collapse to levelwise L/R on discrete degree-only Reedy categories. (4 declarations; Hirschhorn 2009; Hovey 2007)

**Sources**: [Hirschhorn 2009](https://doi.org/10.1090/surv/099), *Model Categories and Their Localizations*; [Hovey 2007](https://doi.org/10.1090/surv/063), *Model Categories*; [Riehl 2014](https://doi.org/10.1017/cbo9781107261457), *Categorical Homotopy Theory*


### Reedy Inductive Factorization and Weak Factorization Systems

`PaperLib.AlgebraicTopology.Reedy.WeakFactorization.Factorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Reedy/WeakFactorization/Factorization.lean) · 2 public theorems · 19 definitions · 935 lines

This module proves Zorn-inductive factorization for `(reedyLeft W₂ L, reedyRight W₁ R)` over lower sets of object degrees and deduces the induced Reedy weak factorization system on `C ⥤ D`.

**Main declarations**

- `HomotopicalAlgebra.ReedyStructure.hasFactorization_reedyLeft_reedyRight`: Reedy inductive factorization on `C ⥤ D`.
- `HomotopicalAlgebra.ReedyStructure.isWeakFactorizationSystem_reedy`: Reedy weak factorization system `(reedyLeft W₂ L, reedyRight W₁ R)` on `C ⥤ D`.

**Literature-linked results**

- *theorem, exact match* — Inductive Reedy factorization theorem and existence of the Reedy weak factorization system (reedyLeft, reedyRight). (2 declarations; Hirschhorn 2009; Hovey 2007)

**Sources**: [Hirschhorn 2009](https://doi.org/10.1090/surv/099), *Model Categories and Their Localizations*; [Hovey 2007](https://doi.org/10.1090/surv/063), *Model Categories*; [Riehl 2014](https://doi.org/10.1017/cbo9781107261457), *Categorical Homotopy Theory*


### Reedy Inductive Lifting, Levelwise Containment, and Separation Witnesses

`PaperLib.AlgebraicTopology.Reedy.WeakFactorization.Lifting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Reedy/WeakFactorization/Lifting.lean) · 8 public theorems · 3 definitions · 406 lines

This module proves Zorn-inductive lifting for `(reedyLeft W₂ L, reedyRight W₁ R)` over lower sets of object degrees, deduces latching/matching and levelwise containment for weak factorization systems, and exhibits a domain-authentic `[Nontrivial]` separation witness on `Fin 2 ⥤ Type 0`.

**Main declarations**

- `HomotopicalAlgebra.ReedyStructure.hasLiftingProperty_of_reedyLeft_of_reedyRight`: Zorn-inductive lifting of `reedyLeft W₂ L` against `reedyRight W₁ R`.
- `HomotopicalAlgebra.ReedyStructure.latchingObjMap_mem_of_reedyLeft`, `HomotopicalAlgebra.ReedyStructure.app_mem_of_reedyLeft`, `HomotopicalAlgebra.ReedyStructure.reedyLeft_le_functorCategory`, `HomotopicalAlgebra.ReedyStructure.matchingObjMap_mem_of_reedyRight`, `HomotopicalAlgebra.ReedyStructure.app_mem_of_reedyRight`, `HomotopicalAlgebra.ReedyStructure.reedyRight_le_functorCategory`: levelwise containment for Reedy weak factorization systems.
- `HomotopicalAlgebra.exists_fin_two_reedyLeft_and_not_reedyLeft`: concrete `[Nontrivial]` witness on `Fin 2 ⥤ Type 0` separating `reedyLeft` from levelwise monomorphisms.

**Literature-linked results**

- *theorem, exact match* — Inductive lifting theorem for (reedyLeft, reedyRight) and levelwise containment in WFS classes. (5 declarations; Hirschhorn 2009; Hovey 2007)

**Sources**: [Hirschhorn 2009](https://doi.org/10.1090/surv/099), *Model Categories and Their Localizations*; [Hovey 2007](https://doi.org/10.1090/surv/063), *Model Categories*; [Riehl 2014](https://doi.org/10.1017/cbo9781107261457), *Categorical Homotopy Theory*


