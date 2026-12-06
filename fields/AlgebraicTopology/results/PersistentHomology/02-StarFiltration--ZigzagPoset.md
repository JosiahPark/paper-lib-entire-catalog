# Persistent Homology — StarFiltration – ZigzagPoset

Area `PaperLib.AlgebraicTopology.PersistentHomology` of DeepMind's PaperLib: 102 modules, 3,993 public theorems, 1,094 definitions. This file is part 2 of 2 (16 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `StarFiltration` | 52 | Lower-Star and Upper-Star Simplicial Filtrations |
| `SublevelDegreeZero` | 26 | Degree-$0$ Sublevel Persistent Homology, Naturality, and Path-Component Finiteness |
| `SublevelStability` | 52 | Multiparameter Sublevel Filtrations, Function-Rips Bifiltrations, and Stability |
| `TameBar` | 26 | Algebraic Theory of 1-Parameter Tame Bar Persistence Modules |
| `TameBarcode` | 25 | Barcode Structure Theorem, Rank, Indecomposables, and Projective Bars |
| `TameModule` | 40 | Tame 1-Parameter Persistence Modules, Abelian Subcategory Structure, and Bar Modules |
| `TameModuleExt` | 42 | Tame Persistence Modules, Finite-Type Interval Decompositions, and Canonical Barcodes |
| `TotalPersistence` | 25 | Filtration Betti Curves, Total Simplicial Persistence, and Geometric Evaluations |
| `TypeADiagram` | 44 | Type-A Interval Barcodes, Persistence Diagrams, and Combinatorial Shifting |
| `TypeAOperations` | 10 | Type-A Trimming, Duplicate-Grade Contraction, and Quiver Reversal |
| `VietorisRips` | 59 | Vietoris–Rips Filtrations, Diagrams, and Persistent Betti Numbers |
| `VietorisRipsZero` | 19 | Vietoris–Rips Filtrations and Degree-$0$ Persistent Homology over $\mathbb{Z}_2$ |
| `VineyardTransposition` | 13 | Vineyard Transposition Update Theorem and Bounded Pair Change |
| `VineyardUpdate` | 34 | Swap Permutation Matrices and the Vineyard $RU$ Update Operator |
| `WassersteinDiagramSpace` | 33 | $1$-Wasserstein Distance and Quotient Metric Space of Finite Persistence Diagrams |
| `ZigzagPoset` | 59 | The Zigzag Poset, Upper Half-Plane Block Extension, and Zigzag Interleaving Distance |

### Lower-Star and Upper-Star Simplicial Filtrations

`PaperLib.AlgebraicTopology.PersistentHomology.StarFiltration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/PersistentHomology/StarFiltration.lean) · 52 public theorems · 9 definitions · 643 lines

This module develops vertex stars, lower stars, and upper stars of abstract simplicial precomplexes with respect to vertex height functions valued in preorders, partial orders, join-semilattices, and linear orders, together with sublevel/superlevel filtration functors, minimal birth parameters, and sorted vertex-prefix filtrations.

**Main definitions**

- `PreAbstractSimplicialComplex.vertexStar`, `PreAbstractSimplicialComplex.lowerStar`, `PreAbstractSimplicialComplex.upperStar`: open vertex stars, lower stars, and upper stars of a vertex under a height function `h : V → α`.
- `PreAbstractSimplicialComplex.lowerStarSublevel`, `PreAbstractSimplicialComplex.lowerStarFunctor`: lower-star sublevel precomplexes and their covariant filtration diagram over a preorder `α`.
- `PreAbstractSimplicialComplex.upperStarSuperlevel`, `PreAbstractSimplicialComplex.upperStarFunctor`: upper-star superlevel precomplexes and their order-dual filtration diagram over `αᵒᵈ`.
- `PreAbstractSimplicialComplex.lowerStarPrefix`, `PreAbstractSimplicialComplex.upperStarPrefix`: sorted vertex-prefix lower-star and upper-star filtrations indexed by `Fin (m + 1)`.

**Main results**

- `PreAbstractSimplicialComplex.upperStar_eq_lowerStar_toDual`, `PreAbstractSimplicialComplex.upperStarSuperlevel_eq_lowerStarSublevel_toDual`, `PreAbstractSimplicialComplex.upperStarPrefix_eq_lowerStarPrefix_toDual`: order duality identifying upper stars, superlevel complexes, and upper-star prefixes with their lower-star counterparts for `OrderDual.toDual ∘ h`.
- `PreAbstractSimplicialComplex.iUnion_lowerStar_eq_faces`, `PreAbstractSimplicialComplex.iUnion_upperStar_eq_faces`, `PreAbstractSimplicialComplex.pairwise_disjoint_lowerStar`, `PreAbstractSimplicialComplex.pairwise_disjoint_upperStar`, `PreAbstractSimplicialComplex.existsUnique_mem_lowerStar`, `PreAbstractSimplicialComplex.existsUnique_mem_upperStar`: star covering, pairwise disjointness, and unique extremal vertex per face under `Set.InjOn h K.vertices`.
- `PreAbstractSimplicialComplex.mem_lowerStarSublevel_iff_sup'_le`, `PreAbstractSimplicialComplex.isLeast_mem_lowerStarSublevel`, `PreAbstractSimplicialComplex.isLeast_mem_lowerStarSublevel_of_mem_lowerStar`, `PreAbstractSimplicialComplex.faces_lowerStarSublevel_eq_biUnion`, `PreAbstractSimplicialComplex.faces_upperStarSuperlevel_eq_biUnion`: minimal birth thresholds over join-semilattices and sublevel/superlevel star union decompositions over linear orders.
- `PreAbstractSimplicialComplex.mem_lowerStarPrefix_iff_forall`, `PreAbstractSimplicialComplex.mem_upperStarPrefix_iff_forall`, `PreAbstractSimplicialComplex.lowerStar_top_finThree`, `PreAbstractSimplicialComplex.starPrefix_top_finThree`: vertex-prefix membership characterizations, endpoints, monotonicity, and concrete `Fin 3` triangle benchmarks.

**Literature-linked results**

- *theorem, exact match* — Proves order duality between lower and upper stars, pairwise disjointness and face partitioning for injective vertex heights, minimal birth thresholds, and sublevel decomposition as unions of lower stars. (6 declarations; Zomorodian 2005)

**Sources**: [Zomorodian 2005](https://doi.org/10.1017/cbo9780511546945), *Topology for Computing*; [Edelsbrunner & Harer 2010](https://openalex.org/W3140579943), *Computational Topology: An Introduction*


### Degree-$0$ Sublevel Persistent Homology, Naturality, and Path-Component Finiteness

`PaperLib.AlgebraicTopology.PersistentHomology.SublevelDegreeZero` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/PersistentHomology/SublevelDegreeZero.lean) · 26 public theorems · 4 definitions · 730 lines

This module establishes the functorial identification between degree-$0$ sublevel persistent singular homology and the free-object diagram on sublevel path components, together with stabilization and finiteness theorems for sublevel path-component transition maps on compact intervals and for eventually constant continuous real-valued functions.

**Main declarations**

- `AlgebraicTopology.zerothHomotopyFunctor`: the path-components functor `TopCat.{w} ⥤ Type w`.
- `AlgebraicTopology.sSet_homology₀Iso_naturality`: naturality of `SSet.homology₀Iso`.
- `AlgebraicTopology.singularHomology₀Iso_naturality`: naturality of `TopCat.singularHomology₀Iso` with respect to `AlgebraicTopology.zerothHomotopyFunctor`.
- `AlgebraicTopology.sublevelHomologyZeroIso`: natural isomorphism between `AlgebraicTopology.sublevelPersistentHomologyFunctor f C R 0` and `TauCeti.sublevelFunctor f ⋙ zerothHomotopyFunctor ⋙ Limits.sigmaConst.obj R`.
- `AlgebraicTopology.sublevelInclusion`: the topological inclusion morphism `TopCat.of {x | φ x ≤ u} ⟶ TopCat.of {x | φ x ≤ v}` for `u ≤ v`.
- `AlgebraicTopology.exists_sublevel_Icc_eq_empty`, `AlgebraicTopology.exists_sublevel_Icc_eq_univ`, `AlgebraicTopology.finite_range_zerothHomotopy_sublevel_Icc`: endpoint stabilization and finiteness of the transition range on `ZerothHomotopy` for continuous functions on `[a, b]` at `u < v`.
- `AlgebraicTopology.IsEventuallyConstReal`: predicate for functions `ℝ → ℝ` constant outside a bounded interval, closed under compact support, constants, addition, negation, subtraction, and shifted minima and maxima.
- `AlgebraicTopology.IsEventuallyConstReal.exists_sublevel_eq_empty`, `AlgebraicTopology.IsEventuallyConstReal.exists_sublevel_eq_univ`, `AlgebraicTopology.finite_range_zerothHomotopy_sublevel_real`: endpoint stabilization and finiteness of the transition range on `ZerothHomotopy` for continuous eventually constant real functions at `u < v`.

**Literature-linked results**

- *theorem, exact match* — Proves naturality of singularHomology₀Iso and endpoint stabilization / finite transition range of π₀ on sublevel sets of continuous functions on compact intervals and eventually constant functions on ℝ. (5 declarations; Chazal, de Silva, Glisse & Oudot 2016)

**Sources**: Hatcher 2002, *Algebraic topology*; [Chazal, de Silva, Glisse & Oudot 2016](https://doi.org/10.1007/978-3-319-42545-0), *The Structure and Stability of Persistence Modules*


### Multiparameter Sublevel Filtrations, Function-Rips Bifiltrations, and Stability

`PaperLib.AlgebraicTopology.PersistentHomology.SublevelStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/PersistentHomology/SublevelStability.lean) · 52 public theorems · 13 definitions · 849 lines

This module connects vector interleavings and extended interleaving distances to multiparameter sublevel filtrations of topological spaces (`TauCeti.sublevelFunctor`), their persistent singular homology diagrams (`PaperLib.AlgebraicTopology.sublevelPersistentHomologyFunctor`), and Function–Vietoris–Rips bifiltrations (`PaperLib.PreAbstractSimplicialComplex.functionRipsFunctor`) on pseudometric spaces.

**Main definitions**

- `PaperLib.AlgebraicTopology.sublevelPersistentHomologyFunctor`: multiparameter sublevel persistent singular homology diagram `p ↦ Hₙ({x | f x ≤ p}; R)` out of any preordered set `P`.
- `PaperLib.CategoryTheory.sublevelInterleaving`, `PaperLib.CategoryTheory.sublevelDiagInterleaving`, `PaperLib.AlgebraicTopology.sublevelPersistentHomologyInterleaving`: explicit `v`-interleaving and diagonal `ε`-interleaving in `TopCat` and in persistent singular homology.
- `PaperLib.PreAbstractSimplicialComplex.functionRipsComplexOfPseudoMetric`, `PaperLib.PreAbstractSimplicialComplex.functionRips`, `PaperLib.PreAbstractSimplicialComplex.functionRipsFunctorOfPseudoMetric`, `PaperLib.PreAbstractSimplicialComplex.functionRipsFunctor`: Function–Vietoris–Rips abstract simplicial precomplexes and bifiltration functors on `ℝ × P`.
- `PaperLib.PreAbstractSimplicialComplex.functionRipsInterleaving`, `PaperLib.PreAbstractSimplicialComplex.functionRipsInterleavingOfFixedMetric`: metric-function `(δ, v)`-interleaving stability of Function–Vietoris–Rips bifiltrations under pairwise metric distortion and function perturbation.
- `PaperLib.PreAbstractSimplicialComplex.realFunctionRipsFunctorOfPseudoMetric`, `PaperLib.PreAbstractSimplicialComplex.realFunctionRipsFunctor`, `PaperLib.PreAbstractSimplicialComplex.realFunctionRipsDiagInterleavingOfPseudoMetric`: 2-parameter `Fin 2 → ℝ` presentation and diagonal interleaving of real-valued Function–Vietoris–Rips bifiltrations.

**Main results**

- `PaperLib.CategoryTheory.diagInterleavingDist_sublevelFunctor_le`, `PaperLib.AlgebraicTopology.diagInterleavingDist_sublevelPersistentHomology_le_sublevel`, `PaperLib.AlgebraicTopology.diagInterleavingDist_sublevelPersistentHomology_le`: `L^∞` diagonal interleaving stability of multiparameter sublevel filtrations and their persistent singular homology on `ι → ℝ`.
- `PaperLib.PreAbstractSimplicialComplex.functionRips_eq_bot_of_neg`, `PaperLib.PreAbstractSimplicialComplex.singleton_mem_functionRips_iff_of_nonneg`: negative-scale vanishing and singleton face characterization of Function–Vietoris–Rips precomplexes.
- `diagInterleavingDist_realFunctionRipsFunctorOfPseudoMetric_le` and `diagInterleavingDist_realFunctionRipsFunctor_le` (in `PaperLib.PreAbstractSimplicialComplex`): diagonal interleaving stability of real-valued Function–Vietoris–Rips bifiltrations.

**Literature-linked results**

- *theorem, close match* — L^∞ interleaving stability of multiparameter sublevel filtrations and Function–Vietoris–Rips bifiltrations under metric and function perturbations. (4 declarations; Blumberg & Lesnick 2022)

**Sources**: [Blumberg & Lesnick 2022](https://doi.org/10.1090/tran/8738), *Universality of the homotopy interleaving distance*; [Lesnick 2015](https://doi.org/10.1007/s10208-015-9255-y), *The Theory of the Interleaving Distance on Multidimensional Persistence Modules*; [Botnan & Lesnick 2023](https://doi.org/10.4171/ecr/19/4), *An introduction to multiparameter persistence*


### Algebraic Theory of 1-Parameter Tame Bar Persistence Modules

`PaperLib.AlgebraicTopology.PersistentHomology.TameBar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/PersistentHomology/TameBar.lean) · 26 public theorems · 10 definitions · 581 lines

This module develops the endomorphism, morphism, kernel, cokernel, monomorphism, epimorphism, and isomorphism classification of half-open bar objects `barModule K a b` in `TamePersistenceModule K`: stalk dimensions and vanishing (`isZero_barModule_iff`), scalar endomorphism rings and indecomposability (`barModuleEndRingEquiv`, `indecomposable_barModule`), 1-dimensional Hom-spaces spanned by `barHom K ha hb` (`existsUnique_smul_barHom`, `barModule_hom_ne_zero_iff`), explicit bar kernels and cokernels (`barModuleKernelIso`, `barModuleCokernelIso`), and mono/epi/iso criteria.

**Main declarations**

- `CategoryTheory.finrank_barFunctor_obj_of_mem`, `finrank_barFunctor_obj_of_notMem`, `isZero_barFunctor_iff`, `isZero_barModule_iff`, `barModuleIsoZero`
- `CategoryTheory.barModuleEndRingEquiv`, `isLocalRing_end_barModule`, `indecomposable_barModule`
- `CategoryTheory.barFunctorHom`, `barHom`, `barHom_ne_zero`, `le_and_lt_and_le_of_barModule_hom_ne_zero`, `existsUnique_smul_barHom`, `exists_barModule_hom_ne_zero_iff`, `barModule_hom_eq_zero_of_not`, `barModule_hom_ne_zero_iff`
- `CategoryTheory.isZero_kernel_of_barModule_hom_top`, `nonempty_kernel_iso_barModule`, `barModuleKernelIso`, `nonempty_cokernel_iso_barModule`, `barModuleCokernelIso`
- `CategoryTheory.mono_barModule_hom_iff`, `epi_barModule_hom_iff`, `nonempty_iso_barModule_iff`, `ratBarHom23To13`, `ratBarHom23To13CokernelIso`

**Literature-linked results**

- *theorem, exact match* — Proves locality of End(barModule K a b), indecomposability, endpoint inequalities characterizing nonzero Hom-spaces (all 1-dimensional), and exact monomorphism/epimorphism/isomorphism criteria. (7 declarations; Oudot 2015)

**Sources**: [Oudot 2015](https://doi.org/10.1090/surv/209), *Persistence Theory: From Quiver Representations to Data Analysis*; [Zomorodian & Carlsson 2004](https://doi.org/10.1007/s00454-004-1146-y), *Computing Persistent Homology*


### Barcode Structure Theorem, Rank, Indecomposables, and Projective Bars

`PaperLib.AlgebraicTopology.PersistentHomology.TameBarcode` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/PersistentHomology/TameBarcode.lean) · 25 public theorems · 11 definitions · 841 lines

Structure Theorem of 1-parameter tame persistence modules over a field `K` (existence and uniqueness up to permutation of finite bar decompositions), additive barcode rank, classification of indecomposables, projectivity of `barModule K a ⊤`, and two-term projective resolutions.

**Main definitions**

- `PaperLib.CategoryTheory.TamePersistenceModule.barDirectSum`: finite direct sum of half-open bars.
- `PaperLib.CategoryTheory.TamePersistenceModule.BarcodeDecomposition`: bundled finite nondegenerate barcode decomposition of a tame persistence module.
- `PaperLib.CategoryTheory.TamePersistenceModule.chosenBarcode`, `PaperLib.CategoryTheory.TamePersistenceModule.rank`: canonical barcode decomposition and isomorphism-invariant barcode rank.
- `PaperLib.CategoryTheory.barHomTopLinearEquiv`: corepresentability of stalk evaluation by infinite bars `barModule K a ⊤`.

**Main results**

- `PaperLib.CategoryTheory.TamePersistenceModule.finrank_range_barDirectSum_map`, `PaperLib.CategoryTheory.TamePersistenceModule.finrank_barDirectSum_obj`: transition-image and stalk dimension counts for bar direct sums.
- `PaperLib.CategoryTheory.TamePersistenceModule.exists_barcodeDecomposition`, `PaperLib.CategoryTheory.TamePersistenceModule.barcodeDecomposition_unique`, `PaperLib.CategoryTheory.TamePersistenceModule.barcodeDecomposition_length_eq`, `PaperLib.CategoryTheory.TamePersistenceModule.barcodeDecomposition_unique_perm`: Barcode Structure Theorem (existence and uniqueness up to permutation).
- `PaperLib.CategoryTheory.TamePersistenceModule.rank_congr_iso`, `PaperLib.CategoryTheory.TamePersistenceModule.rank_biprod`, `PaperLib.CategoryTheory.TamePersistenceModule.indecomposable_iff_exists_iso_barModule`: additivity of barcode rank and classification of indecomposables as half-open bars.
- `PaperLib.CategoryTheory.instProjectiveBarModuleTop`, `PaperLib.CategoryTheory.shortExact_barModule_resolution`: projectivity of infinite bars and canonical two-term projective resolutions of finite bars.

**Literature-linked results**

- *theorem, exact match* — Proves existence and permutation uniqueness of finite bar decompositions, additivity of barcode rank on biproducts, classification of indecomposable tame modules as half-open bars, and the exact two-term projective resolution 0 → k_{[b,∞)} → k_{[a,∞)} → k_{[a,b)} → 0. (5 declarations; Zomorodian & Carlsson 2004)

**Sources**: [Zomorodian & Carlsson 2004](https://doi.org/10.1007/s00454-004-1146-y), *Computing Persistent Homology*; [Oudot 2015](https://doi.org/10.1090/surv/209), *Persistence Theory: From Quiver Representations to Data Analysis*


### Tame 1-Parameter Persistence Modules, Abelian Subcategory Structure, and Bar Modules

`PaperLib.AlgebraicTopology.PersistentHomology.TameModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/PersistentHomology/TameModule.lean) · 40 public theorems · 9 definitions · 611 lines

This module formalizes 1-parameter tame persistence modules over a field `K`, defined as functors `X : NNReal ⥤ ModuleCat.{u} K` with finite-dimensional stalks and a finite strictly increasing critical grid `0 = t₀ < t₁ < ⋯ < tₖ` outside of which all transition maps are isomorphisms. `tamePersistenceProperty K` endows `TamePersistenceModule K` with a `K`-linear abelian structure whose inclusion preserves finite limits and colimits, and supports half-open bar objects `barModule K a b`.

**Main declarations**

- `CategoryTheory.tameGridAxiom`, `CategoryTheory.exists_common_tameGridAxiom`
- `CategoryTheory.IsTamePersistence`, `CategoryTheory.tamePersistenceProperty`, `CategoryTheory.TamePersistenceModule`
- `CategoryTheory.TamePersistenceModule.mono_iff_app_mono`, `epi_iff_app_epi`, `isIso_iff_app_isIso`, `exact_iff_app_exact`, `shortExact_iff_app_shortExact`
- `CategoryTheory.barInterval`, `CategoryTheory.barFunctor`, `isTamePersistence_barFunctor`, `not_isClosedUnderSubobjects_tamePersistenceProperty`, `barModule`

**Literature-linked results**

- *theorem, exact match* — Proves common critical-grid refinement, closure under kernels, cokernels, and extensions (but not arbitrary subobjects), and pointwise characterization of exactness in TamePersistenceModule K. (6 declarations; Bubenik & Scott 2014)

**Sources**: [Bubenik & Scott 2014](https://doi.org/10.1007/s00454-014-9573-x), *Categorification of Persistent Homology*; [Oudot 2015](https://doi.org/10.1090/surv/209), *Persistence Theory: From Quiver Representations to Data Analysis*


### Tame Persistence Modules, Finite-Type Interval Decompositions, and Canonical Barcodes

`PaperLib.AlgebraicTopology.PersistentHomology.TameModuleExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/PersistentHomology/TameModuleExt.lean) · 42 public theorems · 18 definitions · 1,481 lines

This module develops the structure theory of tame one-parameter persistence modules `M : ℝ ⥤ ModuleCat.{u} K` over an arbitrary field `K`:

1. Regular and critical values (`IsRegularValue`, `criticalValues`) and the topological Critical Value Lemma (`isIso_map_of_disjoint_criticalValues`) showing that structure morphisms are isomorphisms across every order-convex subset disjoint from `criticalValues M`.
2. Tame persistence modules (`IsTamePersistenceModule`), bounded-below persistence modules (`IsBoundedBelowPersistenceModule`), and finite-type interval-decomposable persistence modules (`IsFiniteTypePersistenceModule`), together with the constructive equivalence `isFiniteTypePersistenceModule_iff_isTamePersistenceModule` proving that a persistence module is of finite type if and only if it is pointwise finite-dimensional with finitely many critical values.
3. The canonical extended persistence diagram `tameBarcode` of a bounded-below finite-type persistence module, proved independent of the chosen interval decomposition via off-critical persistent Betti counts (`exists_finset_persistentCount_tameBarcode_eq_persistentBetti`, `tameBarcode_eq_sum_of_iso`, `tameBarcode_congr_of_iso`, `tameBarcode_biprod`).

**Main declarations**

- `CategoryTheory.IsRegularValue`, `CategoryTheory.criticalValues`, `CategoryTheory.isIso_map_of_disjoint_criticalValues`.
- `CategoryTheory.IsTamePersistenceModule`, `CategoryTheory.IsBoundedBelowPersistenceModule`, `CategoryTheory.IsFiniteTypePersistenceModule`, `CategoryTheory.isFiniteTypePersistenceModule_iff_isTamePersistenceModule`.
- `CategoryTheory.intervalDiagram`, `CategoryTheory.tameBarcode`, `CategoryTheory.exists_finset_persistentCount_tameBarcode_eq_persistentBetti`, `CategoryTheory.tameBarcode_eq_sum_of_iso`, `CategoryTheory.tameBarcode_congr_of_iso`, `CategoryTheory.tameBarcode_of_isZero`, `CategoryTheory.tameBarcode_intervalModule`, `CategoryTheory.tameBarcode_biprod`.

**Literature-linked results**

- *theorem, exact match* — Proves the Critical Value Lemma, Bubenik–Scott Theorem 4.6 characterizing finite-type modules as tame modules, off-critical equality with persistentBetti, isomorphism invariance, and biproduct additivity of tameBarcode. (5 declarations; Bubenik & Scott 2014)

**Sources**: [Bubenik & Scott 2014](https://doi.org/10.1007/s00454-014-9573-x), *Categorification of Persistent Homology*; [Chazal, de Silva, Glisse & Oudot 2016](https://doi.org/10.1007/978-3-319-42545-0), *The Structure and Stability of Persistence Modules*


### Filtration Betti Curves, Total Simplicial Persistence, and Geometric Evaluations

`PaperLib.AlgebraicTopology.PersistentHomology.TotalPersistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/PersistentHomology/TotalPersistence.lean) · 25 public theorems · 10 definitions · 1,097 lines

Flags: 1 formalization caveat

This module develops degree-`k` filtration Betti curves, Lebesgue-integrated total simplicial persistence for monotone simplicial filtrations on finite point sets, total Vietoris–Rips and Alpha persistence, vanishing on configurations of cardinality at most `2`, and exact degree-`1` total persistence evaluations on the four-vertex unit square, proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PreAbstractSimplicialComplex.filtrationBettiCurve`: scale-indexed degree-`k` Betti curve in unoriented `ZMod 2` simplicial homology, extended by `0` for `r ≤ 0`.
- `PreAbstractSimplicialComplex.totalSimplicialPersistence`: Lebesgue integral of the degree-`k` filtration Betti curve over `(0, ∞)`.
- `AbstractSimplicialComplex.vietorisRipsTotalPersistence`: degree-`k` total Vietoris–Rips persistence of a finite point set in a pseudometric space.
- `AbstractSimplicialComplex.alphaTotalPersistence`: degree-`k` total Alpha persistence of a finite point set in a pseudometric space.
- `AbstractSimplicialComplex.unitSquareFour`: the four-vertex unit square `{(0, 0), (1, 0), (0, 1), (1, 1)}` in `EuclideanSpace ℝ (Fin 2)`.

**Main results**

- `PreAbstractSimplicialComplex.filtrationBettiCurve_def`, `PreAbstractSimplicialComplex.filtrationBettiCurve_of_pos`, `PreAbstractSimplicialComplex.filtrationBettiCurve_of_nonpos`, `PreAbstractSimplicialComplex.filtrationBettiCurve_nonneg`: evaluation and nonnegativity API for filtration Betti curves.
- `PreAbstractSimplicialComplex.totalSimplicialPersistence_def`, `PreAbstractSimplicialComplex.totalSimplicialPersistence_bot`, `PreAbstractSimplicialComplex.totalSimplicialPersistence_nonneg`, `PreAbstractSimplicialComplex.integrableOn_filtrationBettiCurve_Ioi`: nonnegativity, vanishing on the empty filtration, and Lebesgue integrability on `(0, ∞)` for monotone filtrations on finite vertex sets.
- `AbstractSimplicialComplex.vietorisRipsTotalPersistence_def`, `AbstractSimplicialComplex.vietorisRipsTotalPersistence_empty`, `AbstractSimplicialComplex.vietorisRipsTotalPersistence_nonneg`, `AbstractSimplicialComplex.integrableOn_filtrationBettiCurve_vietorisRipsComplex`, `AbstractSimplicialComplex.vietorisRipsTotalPersistence_eq_zero_of_card_le_two`, `AbstractSimplicialComplex.alphaTotalPersistence_def`, `AbstractSimplicialComplex.alphaTotalPersistence_empty`, `AbstractSimplicialComplex.alphaTotalPersistence_nonneg`, `AbstractSimplicialComplex.integrableOn_filtrationBettiCurve_alphaComplex`, `AbstractSimplicialComplex.alphaTotalPersistence_eq_zero_of_card_le_two`: nonnegativity, integrability in positive degrees, empty-set vanishing, and degree-`1` vanishing on point sets of cardinality at most `2` for total Vietoris–Rips and Alpha persistence.
- `AbstractSimplicialComplex.unitSquareFour_def`, `AbstractSimplicialComplex.mem_unitSquareFour_iff`, `AbstractSimplicialComplex.unitSquareFour_card`, `AbstractSimplicialComplex.vietorisRipsTotalPersistence_unitSquareFour_one`, `AbstractSimplicialComplex.vietorisRipsTotalPersistence_unitSquareFour_one_pos`, `AbstractSimplicialComplex.alphaTotalPersistence_unitSquareFour_one`, `AbstractSimplicialComplex.alphaTotalPersistence_unitSquareFour_one_pos`: exact degree-`1` total Vietoris–Rips and Alpha persistence evaluations and strict positivity on `unitSquareFour`.

**Literature-linked results**

- *theorem, close match* — Proves integrability of finite-complex filtration Betti curves, vanishing of total persistence for configurations of at most 2 points, and exact H₁ total persistence values for Vietoris–Rips and Alpha filtrations of the four-vertex unit square. (5 declarations; Cohen-Steiner, Edelsbrunner, Harer & Mileyko 2010)

**Sources**: [Cohen-Steiner, Edelsbrunner, Harer & Mileyko 2010](https://doi.org/10.1007/s10208-010-9060-6), *Lipschitz Functions Have L_p-Stable Persistence*; [Chung & Lawson 2022](https://doi.org/10.1007/s10444-021-09893-4), *Persistence Curves: A canonical framework for summarizing persistence diagrams*; [Edelsbrunner & Harer 2010](https://openalex.org/W3140579943), *Computational Topology: An Introduction*


### Type-A Interval Barcodes, Persistence Diagrams, and Combinatorial Shifting

`PaperLib.AlgebraicTopology.PersistentHomology.TypeADiagram` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/PersistentHomology/TypeADiagram.lean) · 44 public theorems · 11 definitions · 805 lines

Interval barcodes, half-open and closed graded persistence diagrams, Krull–Schmidt classification, and combinatorial edge shifting for pointwise finite-dimensional representations of `TauCeti.OrientedPathQuiver N dir` in arbitrary vertex-space universe `t'`, under standard Lean axioms.

**Main declarations**

- `TypeAPersistence.arrow`, `TypeAPersistence.stepHom`: canonical edge and induced linear map at `i : Fin N`.
- `TypeAPersistence.intervalIndicator_inj`, `TypeAPersistence.indecEndpoints`, `TypeAPersistence.intervalBarcode`: canonical multiset of interval endpoints `(a, b)` (`a ≤ b`) classifying pointwise finite-dimensional representations up to isomorphism (`TypeAPersistence.nonempty_iso_iff_intervalBarcode_eq`), additive on zero and biproducts, matching `{(a.val, b.val)}` on nonempty `intervalRep`, and excluding isomorphism-edge endpoints (`TypeAPersistence.mem_intervalBarcode_step_isIso`).
- `TypeAPersistence.gradePair`, `TypeAPersistence.persistenceDiagram`, `TypeAPersistence.closedPersistenceDiagram`: half-open persistence diagrams in `ℝ × WithTop ℝ`, closed zigzag diagrams in `ℝ × ℝ`, isomorphism invariance, additivity, and combinatorial shifting (`TypeAPersistence.persistenceDiagram_eq_of_isIso_stepHom`).
- `TypeAPersistence.whiskerLeftIso`, `TypeAPersistence.whiskerLeftBiproductIso`: left whiskering of isomorphisms and finite biproducts along path-category functors.

**Literature-linked results**

- *theorem, exact match* — Proves that two pointwise finite-dimensional oriented type-A representations are isomorphic iff their interval barcodes agree, establishes biproduct additivity, and proves combinatorial shifting invariance across isomorphism edges. (5 declarations; Carlsson & de Silva 2010)

**Sources**: [Carlsson & de Silva 2010](https://doi.org/10.1007/s10208-010-9066-0), *Zigzag Persistence*; [Gabriel 1972](https://doi.org/10.1007/bf01298413), *Unzerlegbare Darstellungen I*; [Oudot 2015](https://doi.org/10.1090/surv/209), *Persistence Theory: From Quiver Representations to Data Analysis*


### Type-A Trimming, Duplicate-Grade Contraction, and Quiver Reversal

`PaperLib.AlgebraicTopology.PersistentHomology.TypeAOperations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/PersistentHomology/TypeAOperations.lean) · 10 public theorems · 14 definitions · 1,161 lines

Elementary functorial operations on pointwise finite-dimensional representations of `TauCeti.OrientedPathQuiver N dir`, proved unconditionally under standard Lean axioms:

1. Last-vertex trimming invariance (`PaperLib.TypeAPersistence.persistenceDiagram_trimLast`) whenever the final edge acts as an isomorphism.
2. Duplicate-grade contraction invariance (`PaperLib.TypeAPersistence.persistenceDiagram_restrictSuccAbove`) on forward linear quivers whenever consecutive grades coincide.
3. Quiver reversal (`PaperLib.TypeAPersistence.revRep`) reversing edge orientations and reflecting interval barcodes (`PaperLib.TypeAPersistence.intervalBarcode_revRep`).
4. Internal `ℚ`-separation examples distinguishing interval barcodes and graded half-open persistence diagrams.

**Main definitions**

- `PaperLib.TypeAPersistence.initDir`, `PaperLib.TypeAPersistence.trimLastPrefunctor`, `PaperLib.TypeAPersistence.trimLastFunctor`, `PaperLib.TypeAPersistence.trimLast`: restriction of a type-$A$ representation to the initial `N + 1` vertices.
- `PaperLib.TypeAPersistence.pathOfLE`, `PaperLib.TypeAPersistence.restrictSuccAbovePrefunctor`, `PaperLib.TypeAPersistence.restrictSuccAboveFunctor`, `PaperLib.TypeAPersistence.restrictSuccAbove`: restriction of a forward linear quiver representation along `idx.castSucc.succAbove`.
- `PaperLib.TypeAPersistence.revDir`, `PaperLib.TypeAPersistence.revPrefunctor`, `PaperLib.TypeAPersistence.revFunctor`, `PaperLib.TypeAPersistence.revRep`: orientation and vertex reversal on `OrientedPathQuiver N dir`.

**Main results**

- `PaperLib.TypeAPersistence.isFinDim_trimLast`, `PaperLib.TypeAPersistence.persistenceDiagram_trimLast`: last-vertex trimming preserves pointwise finite-dimensionality and graded persistence diagrams when the final edge acts as an isomorphism.
- `PaperLib.TypeAPersistence.instSubsingletonPathForward`, `PaperLib.TypeAPersistence.isFinDim_restrictSuccAbove`, `PaperLib.TypeAPersistence.persistenceDiagram_restrictSuccAbove`: uniqueness of forward paths and duplicate-grade contraction invariance of graded persistence diagrams.
- `PaperLib.TypeAPersistence.isFinDim_revRep`, `PaperLib.TypeAPersistence.intervalBarcode_revRep`, `PaperLib.TypeAPersistence.closedPersistenceDiagram_revRep`: reflection of interval barcodes and coordinate swap of closed persistence diagrams under quiver reversal.

**Literature-linked results**

- *theorem, exact match* — Proves invariance of graded persistence diagrams under isomorphism-edge trimming and duplicate-grade contraction, and exact reflection of interval barcodes and closed diagrams under quiver reversal. (4 declarations; Carlsson & de Silva 2010)

**Sources**: [Carlsson & de Silva 2010](https://doi.org/10.1007/s10208-010-9066-0), *Zigzag Persistence*; [Oudot 2015](https://doi.org/10.1090/surv/209), *Persistence Theory: From Quiver Representations to Data Analysis*


### Vietoris–Rips Filtrations, Diagrams, and Persistent Betti Numbers

`PaperLib.AlgebraicTopology.PersistentHomology.VietorisRips` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/PersistentHomology/VietorisRips.lean) · 59 public theorems · 9 definitions · 977 lines

Flags: 1 formalization caveat

This module develops finite-subset Vietoris–Rips filtrations on `PreAbstractSimplicialComplex`, their persistent homology diagrams over `ZMod 2`, Vietoris–Rips Betti and persistent Betti numbers with unconditional birth- and death-parameter monotonicity, structural vanishing and low-dimensional skeleton reductions, and concrete positive and negative witnesses on `ℝ`.

**Main declarations**

- `PreAbstractSimplicialComplex.completeOnFinset`: the complete abstract simplicial precomplex on a finite vertex subset `S : Finset V`, with finite face collection.
- `PreAbstractSimplicialComplex.vietorisRipsWeight`: the pairwise diameter weight of a finite vertex set `σ : Finset V` in a pseudometric space, proved face-monotone on every `PreAbstractSimplicialComplex V`.
- `PreAbstractSimplicialComplex.vietorisRipsSubcomplex`: the closed Vietoris–Rips sublevel precomplex `(completeOnFinset S).weightSublevel (isFaceMonotone_vietorisRipsWeight _) τ`.
- `PreAbstractSimplicialComplex.vietorisRipsDiagram`, `PreAbstractSimplicialComplex.vietorisRipsBetti`, `PreAbstractSimplicialComplex.vietorisRipsPersistentBetti`: the degree-`k` Vietoris–Rips persistent homology diagram over `ZMod 2`, pointwise Betti numbers, and persistent Betti numbers with birth- and death-parameter monotonicity.
- `PreAbstractSimplicialComplex.subsingleton_zmodTwoHomology_of_isEmpty`, `PreAbstractSimplicialComplex.finrank_zmodTwoHomology_eq_zero_of_isEmpty`, `PreAbstractSimplicialComplex.zmodTwoBoundary_eq_zero_of_isEmpty`, `PreAbstractSimplicialComplex.finrank_zmodTwoHomology_succ_eq_finrank_ker`, `PreAbstractSimplicialComplex.vietorisRipsSubcomplex_eq_bot_of_lt_zero`, `PreAbstractSimplicialComplex.vietorisRipsBetti_eq_zero_of_lt_zero`, `PreAbstractSimplicialComplex.vietorisRipsPersistentBetti_eq_zero_of_lt_zero`, `PreAbstractSimplicialComplex.vietorisRipsPersistentBetti_zero_eq`, `PreAbstractSimplicialComplex.isEmpty_simplex_succ_vietorisRipsSubcomplex`, `PreAbstractSimplicialComplex.vietorisRipsBetti_succ_eq_zero`, `PreAbstractSimplicialComplex.isEmpty_simplex_two_vietorisRipsSubcomplex`, `PreAbstractSimplicialComplex.zmodTwoBoundary_one_vietorisRipsSubcomplex_eq_zero`, `PreAbstractSimplicialComplex.vietorisRipsBetti_one_eq_finrank_ker`: structural vanishing, degree-`0` persistence surjectivity, and `1`-skeleton homology cycle-kernel reduction.
- `PreAbstractSimplicialComplex.vietorisRipsWeight_pair_zero_one_real`, `PreAbstractSimplicialComplex.pair_zero_one_mem_vietorisRipsSubcomplex_real`, `PreAbstractSimplicialComplex.triple_zero_one_three_mem_vietorisRipsSubcomplex_real`, `PreAbstractSimplicialComplex.pair_zero_one_notMem_vietorisRipsSubcomplex_real`, `PreAbstractSimplicialComplex.triple_zero_one_three_notMem_vietorisRipsSubcomplex_real`, `PreAbstractSimplicialComplex.not_vietorisRipsWeight_empty_le_neg_one_and_singleton_notMem`, `PreAbstractSimplicialComplex.vietorisRipsBetti_pair_zero_one_zero_at_neg_one`, `PreAbstractSimplicialComplex.vietorisRipsBetti_pair_zero_one_at_zero`, `PreAbstractSimplicialComplex.vietorisRipsBetti_pair_zero_one_at_one_and_persistent`, `PreAbstractSimplicialComplex.vietorisRipsBetti_triple_zero_one_three_one_at_one`: concrete positive and negative Vietoris–Rips witnesses on `ℝ`.

**Literature-linked results**

- *theorem, exact match* — Proves face monotonicity of pairwise diameter weight, birth/death monotonicity of Vietoris–Rips persistent Betti numbers, vanishing below scale 0, and cycle-space reduction in degree 1 when no 2-simplices are present. (4 declarations; Chazal, de Silva & Oudot 2013)

**Sources**: [Chazal, de Silva & Oudot 2013](https://doi.org/10.1007/s10711-013-9937-z), *Persistence stability for geometric complexes*; [Edelsbrunner & Harer 2010](https://openalex.org/W3140579943), *Computational Topology: An Introduction*; [Bauer 2021](https://doi.org/10.1007/s41468-021-00071-5), *Ripser: efficient computation of Vietoris–Rips persistence barcodes*


### Vietoris–Rips Filtrations and Degree-$0$ Persistent Homology over $\mathbb{Z}_2$

`PaperLib.AlgebraicTopology.PersistentHomology.VietorisRipsZero` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/PersistentHomology/VietorisRipsZero.lean) · 19 public theorems · 7 definitions · 468 lines

This module constructs the Vietoris–Rips simplicial filtration $\mathrm{VR}(X) = \{\mathrm{VR}_r(X)\}_{r \in \mathbb{R}}$ of a finite point cloud $X$ in a pseudometric space (in particular $X \subseteq \mathbb{R}^n$ modeled as `EuclideanSpace ℝ (Fin n)`), its degree-$k$ persistent homology module $\mathrm{PH}_k(\mathrm{VR}(X)) : \mathbb{R} \to \mathrm{ModuleCat}\,(\mathbb{Z}_2)$, and the functorial persistence morphism $f : \mathrm{PH}_k(\mathrm{VR}(X)) \to \mathrm{PH}_k(\mathrm{VR}(Y))$ induced by an inclusion $X \subseteq Y$ of finite point clouds.

**Main definitions**

- `PreAbstractSimplicialComplex.vietorisRips`: closed-threshold Vietoris–Rips abstract simplicial precomplex $\mathrm{VR}_r(X)$ on a finite subset `X : Finset E` of a pseudometric space `E`, consisting of nonempty subsets $\sigma \subseteq X$ with pairwise distance $\le r$.
- `PreAbstractSimplicialComplex.vietorisRipsFunctor`: the filtration functor `Preorder.Diagram ℝ (PreAbstractSimplicialComplex E)` sending $r \mapsto \mathrm{VR}_r(X)$.
- `PreAbstractSimplicialComplex.vietorisRipsFunctorInclusion`: the natural transformation $\mathrm{VR}(X) \longrightarrow \mathrm{VR}(Y)$ induced by $X \subseteq Y$.
- `PreAbstractSimplicialComplex.vietorisRipsPersistentHomology`: the degree-$k$ persistent homology diagram $\mathrm{PH}_k(\mathrm{VR}(X)) : \mathbb{R} \to \mathrm{ModuleCat}\,(\mathbb{Z}_2)$.
- `PreAbstractSimplicialComplex.vietorisRipsInclusionHom`: the natural transformation $\mathrm{PH}_k(\mathrm{VR}(X)) \longrightarrow \mathrm{PH}_k(\mathrm{VR}(Y))$ induced by $X \subseteq Y$.
- `PreAbstractSimplicialComplex.simplexZeroVietorisRipsZeroEquiv`, `PreAbstractSimplicialComplex.vietorisRipsZeroHomologyEquiv`: canonical bijection between $0$-simplices of $\mathrm{VR}_0(X)$ and $X$, and canonical linear equivalence $H_0(\mathrm{VR}_0(X); \mathbb{Z}_2) \simeq_{\mathbb{Z}_2} (X \to \mathbb{Z}_2)$ for any finite subset $X$ of a metric space.

**Main results**

- `PreAbstractSimplicialComplex.finite_faces_vietorisRips`, `PreAbstractSimplicialComplex.vietorisRips_eq_bot_of_neg`: finiteness of faces and vanishing of $\mathrm{VR}_r(X)$ at negative scales $r < 0$.
- `PreAbstractSimplicialComplex.isEmpty_simplex_one_vietorisRips_zero`, `PreAbstractSimplicialComplex.finrank_vietorisRipsPersistentHomology_zero`: absence of $1$-simplices at scale $0$ and $\mathbb{Z}_2$-dimension formula $\mathrm{finrank}\,H_0(\mathrm{VR}_0(X)) = \#X$.
- `PreAbstractSimplicialComplex.injective_vietorisRipsInclusionHom_zero`: injectivity of the degree-$0$ inclusion-induced map at scale $r = 0$.
- `PreAbstractSimplicialComplex.subsingleton_vietorisRipsPersistentHomology_of_neg`, `PreAbstractSimplicialComplex.surjective_vietorisRipsPersistentHomology_zero_map`, `PreAbstractSimplicialComplex.birth_eq_zero_of_mem_intervalDecomp_vietorisRips_zero`, `PreAbstractSimplicialComplex.card_barcode_vietorisRips_zero`: triviality at negative scales, surjectivity of transition maps from $0$ to $t \ge 0$, zero-birth property for every barcode interval in degree $0$, and barcode cardinality $\#X$.

**Literature-linked results**

- *theorem, exact match* — Proves dim H₀(VR₀(X); ZMod 2) = #X, injectivity of inclusion-induced maps at r = 0, surjectivity of H₀ transition maps for r ≥ 0, and that every H₀ barcode interval is born at 0 with total cardinality #X. (5 declarations; Edelsbrunner & Harer 2010)

**Sources**: [Chazal, de Silva & Oudot 2013](https://doi.org/10.1007/s10711-013-9937-z), *Persistence stability for geometric complexes*; [Edelsbrunner & Harer 2010](https://openalex.org/W3140579943), *Computational Topology: An Introduction*


### Vineyard Transposition Update Theorem and Bounded Pair Change

`PaperLib.AlgebraicTopology.PersistentHomology.VineyardTransposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/PersistentHomology/VineyardTransposition.lean) · 13 public theorems · 0 definitions · 1,086 lines

This module establishes the main Cohen-Steiner--Edelsbrunner--Morozov vineyard transposition update theorem and its bounded pair-change corollaries over `ZMod 2`, building on `PaperLib.AlgebraicTopology.PersistentHomology.VineyardUpdate`.

**Main results**

- `Matrix.colLow_vineyardUpdateR_pos_pos`, `Matrix.colLow_vineyardUpdateR_neg_neg`, `Matrix.colLow_vineyardUpdateR_pos_neg`, `Matrix.colLow_vineyardUpdateR_neg_pos`, `Matrix.isLowReduced_vineyardUpdateR`, `Matrix.isRUDecomposition_vineyardUpdate`: the Vineyard Transposition Update Theorem and explicit four-case `colLow` formulas.
- `Matrix.colLow_vineyardUpdateR_of_ne`, `Matrix.colLow_vineyardUpdateR_eq_some_iff_of_ne`, `Matrix.IsRUDecomposition.card_adj_pairs_le_two`, `Matrix.card_adj_pairs_vineyardUpdateR_le_two`, `Matrix.exists_vineyardUpdate_fin_three`, `Matrix.exists_vineyardUpdate_pos_pos_swap_fin_four`, `Matrix.exists_vineyardUpdate_neg_neg_swap_fin_four`: bounded pair change and `Fin 3` / `Fin 4` update witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves all four pivot-update cases (pos/pos, neg/neg, pos/neg, neg/pos), validity of the updated RU decomposition of P·D·P over ZMod 2, preservation of disjoint persistence pairs, and that at most two active pairs touch the swapped pair. (8 declarations; Cohen-Steiner, Edelsbrunner & Morozov 2006)

**Sources**: [Cohen-Steiner, Edelsbrunner & Morozov 2006](https://doi.org/10.1145/1137856.1137877), *Vines and vineyards by updating persistence in linear time*; [Edelsbrunner & Harer 2010](https://openalex.org/W3140579943), *Computational Topology: An Introduction*


### Swap Permutation Matrices and the Vineyard $RU$ Update Operator

`PaperLib.AlgebraicTopology.PersistentHomology.VineyardUpdate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/PersistentHomology/VineyardUpdate.lean) · 34 public theorems · 4 definitions · 778 lines

This module develops swap permutation matrices, elementary transvection involutions, adjacent conjugation of strictly upper-triangular square-zero differential matrices, pivot-column lookup, and the algebraic properties of the Cohen-Steiner--Edelsbrunner--Morozov four-case vineyard $RU$ update operator over `ZMod 2` under standard Lean axioms.

**Main declarations**

- `Matrix.swapPermMatrix`, `Matrix.swapPermMatrix_def`, `Matrix.swapPermMatrix_apply`, `Matrix.swapPermMatrix_self`, `Matrix.swapPermMatrix_comm`, `Matrix.transpose_swapPermMatrix`, `Matrix.swapPermMatrix_mul_apply`, `Matrix.mul_swapPermMatrix_apply`, `Matrix.swapPermMatrix_mul_self`, `Matrix.conj_swapPermMatrix_apply`: swap permutation matrices.
- `Matrix.mul_one_add_single_apply_same`, `Matrix.mul_one_add_single_apply_of_ne`, `Matrix.one_add_single_mul_apply_same`, `Matrix.one_add_single_mul_apply_of_ne`, `Matrix.isUpperUnitriangular_one_add_single`, `Matrix.one_add_single_mul_self`, `Matrix.isUnit_one_add_single`: elementary transvections and `ZMod 2` involutions.
- `Matrix.conj_swapPermMatrix_mul_self_eq_zero`, `Matrix.isStrictlyUpperTriangular_conj_swapPermMatrix_iff`, `Matrix.isStrictlyUpperTriangular_conj_swapPermMatrix`, `Matrix.IsRUDecomposition.apply_adj_eq_zero`, `Matrix.IsRUDecomposition.adj_block_eq_zero`: adjacent conjugation of differential matrices and vanishing of the `2 × 2` block of `R`.
- `Matrix.pivotCol`, `Matrix.pivotCol_def`, `Matrix.pivotCol_eq_none_iff`, `Matrix.colLow_of_pivotCol_eq_some`, `Matrix.IsLowReduced.pivotCol_eq_some_iff`, `Matrix.vineyardUpdateR`, `Matrix.vineyardUpdateR_def`, `Matrix.vineyardUpdateU`, `Matrix.vineyardUpdateU_def`, `Matrix.vineyardUpdateR_of_none_none`, `Matrix.vineyardUpdateR_of_some_some`, `Matrix.vineyardUpdateR_of_none_some`, `Matrix.vineyardUpdateR_of_some_none`: pivot-column lookup and the four-case vineyard $RU$ update.
- `Matrix.vineyardUpdateR_mul_vineyardUpdateU`, `Matrix.IsUpperUnitriangular.vineyardUpdateU`, `Matrix.exists_elementary_vineyardUpdate`: algebraic factorization, preservation of unit upper-triangularity, and bounded-rank elementary factorization.

**Literature-linked results**

- *theorem, exact match* — Proves vanishing of the 2×2 principal block of R on {k, k+1}, preservation of R'·U' = P·D·P and upper unitriangularity of U', and factorization via at most two elementary column/row additions. (4 declarations; Cohen-Steiner, Edelsbrunner & Morozov 2006)

**Sources**: [Cohen-Steiner, Edelsbrunner & Morozov 2006](https://doi.org/10.1145/1137856.1137877), *Vines and vineyards by updating persistence in linear time*; [Edelsbrunner & Harer 2010](https://openalex.org/W3140579943), *Computational Topology: An Introduction*


### $1$-Wasserstein Distance and Quotient Metric Space of Finite Persistence Diagrams

`PaperLib.AlgebraicTopology.PersistentHomology.WassersteinDiagramSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/PersistentHomology/WassersteinDiagramSpace.lean) · 33 public theorems · 6 definitions · 1,073 lines

This module develops the Edelsbrunner–Harer $1$-Wasserstein matching cost and distance $W_1$ on finite planar persistence diagrams in $\mathbb{R} \times \mathbb{R}$ with diagonal absorption onto `Set.diagonal ℝ`, constructs the quotient metric space `AlgebraicTopology.Wasserstein1DiagramSpace`, proves that it is a second-countable metric space equipped with its Borel measurable space, establishes the sharp $2$-comparison $d_B(D_1, D_2) \le 2\,W_1(D_1, D_2)$ with the planar $\ell_1$ bottleneck distance, and exhibits a concrete separation witness showing that $W_1$ sums multiplicities whereas bottleneck distance takes the supremum.

**Main definitions**

- `AlgebraicTopology.wasserstein1MatchingCost`, `AlgebraicTopology.wasserstein1DiagramDist`: diagonal-padded $1$-Wasserstein matching cost and infimal matching distance over partial equivalences `ι₁ ≃. ι₂`.
- `AlgebraicTopology.rawWasserstein1Setoid`, `AlgebraicTopology.Wasserstein1DiagramSpace`, `AlgebraicTopology.Wasserstein1DiagramSpace.ofFamily`, `AlgebraicTopology.Wasserstein1DiagramSpace.offDiagMultiset`: the zero-$W_1$ setoid on `RawPlanarDiagram`, the quotient metric space of finite persistence diagrams under $W_1$, its diagram embedding `ofFamily`, and its descended off-diagonal multiset invariant.

**Main results**

- `AlgebraicTopology.wasserstein1DiagramDist_self`, `AlgebraicTopology.wasserstein1DiagramDist_comm`, `AlgebraicTopology.wasserstein1DiagramDist_triangle`, `AlgebraicTopology.wasserstein1DiagramDist_comp_equiv`, `AlgebraicTopology.wasserstein1DiagramDist_sumElim_diagonal_right`, `AlgebraicTopology.wasserstein1DiagramDist_eq_zero_iff_offDiagMultiset_eq`: pseudometric laws, reindexing and diagonal-padding invariance, and off-diagonal multiset characterization of $W_1(D_1, D_2) = 0$.
- `AlgebraicTopology.planarBottleneckDist_le_two_mul_wasserstein1DiagramDist`: comparison bound $d_B(D_1, D_2) \le 2\,W_1(D_1, D_2)$.
- `AlgebraicTopology.Wasserstein1DiagramSpace.lipschitzWith_ofFamily`, `AlgebraicTopology.Wasserstein1DiagramSpace.offDiagMultiset_injective`, `AlgebraicTopology.Wasserstein1DiagramSpace.instSecondCountableTopology`, `AlgebraicTopology.Wasserstein1DiagramSpace.instMeasurableSpace`, `AlgebraicTopology.Wasserstein1DiagramSpace.instBorelSpace`, `AlgebraicTopology.Wasserstein1DiagramSpace.exists_bottleneck_lt_wasserstein1`: Lipschitz continuity of `ofFamily`, injectivity of `offDiagMultiset`, second countability, Borel measurability, and separation between $d_B$ and $W_1$.

**Literature-linked results**

- *theorem, exact match* — Proves triangle inequality, zero-distance equivalence via off-diagonal multisets, the sharp 2-comparison d_B ≤ 2·W_1, injectivity of offDiagMultiset, and strict separation d_B &lt; W_1. (5 declarations; Mileyko, Mukherjee & Harer 2011)

**Sources**: [Mileyko, Mukherjee & Harer 2011](https://doi.org/10.1088/0266-5611/27/12/124007), *Probability measures on the space of persistence diagrams*; [Edelsbrunner & Harer 2010](https://openalex.org/W3140579943), *Computational Topology: An Introduction*; [Divol & Lacour 2020](https://doi.org/10.1007/s41468-020-00061-z), *Understanding the topology and the geometry of the space of persistence diagrams via optimal partial transport*


### The Zigzag Poset, Upper Half-Plane Block Extension, and Zigzag Interleaving Distance

`PaperLib.AlgebraicTopology.PersistentHomology.ZigzagPoset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/PersistentHomology/ZigzagPoset.lean) · 59 public theorems · 21 definitions · 1,184 lines

Foundations for zigzag persistence modules (Carlsson–de Silva 2010, Botnan–Lesnick 2018) verified under standard Lean axioms:

1. **The zigzag poset**: `PaperLib.CategoryTheory.ZigzagPoset` inside `ℤᵒᵈ × ℤ`, its equivalence `PaperLib.CategoryTheory.zigzagEquivInt : ZigzagPoset ≃ ℤ`, parity sink/source and covering laws, and order-convexity (`Set.OrdConnected`) and poset-connectivity (`Set.IsPosetConnected`) of integer intervals.
2. **The upper half-plane poset**: `PaperLib.CategoryTheory.UpperHalfPlane` inside `ℝᵒᵈ × ℝ` with its ordered additive commutative monoid structure and shift ray `PaperLib.CategoryTheory.upperHalfPlaneShiftRay`.
3. **Block extension functor**: pointwise left Kan extension existence into `ModuleCat.{u} R`, Botnan–Lesnick's colimit- and biproduct-preserving `PaperLib.CategoryTheory.blockExtension R`, and the natural block interval isomorphism `PaperLib.CategoryTheory.blockExtensionIntervalModuleIso`.
4. **Zigzag interleaving distance**: `PaperLib.CategoryTheory.zigzagInterleavingDist` with extended pseudometric laws and exact finite (`1 / 4`) and infinite (`⊤`) separation witnesses.

**Main definitions**

- `PaperLib.CategoryTheory.ZigzagPoset`, `PaperLib.CategoryTheory.zigzagEquivInt`: the zigzag poset and its canonical integer parametrization.
- `PaperLib.CategoryTheory.UpperHalfPlane`, `PaperLib.CategoryTheory.upperHalfPlaneShiftRay`: the upper half-plane poset and its diagonal shift ray `ε ↦ (-ε, ε)`.
- `PaperLib.CategoryTheory.zigzagToRealOpReal`, `PaperLib.CategoryTheory.upperHalfPlaneInclusion`, `PaperLib.CategoryTheory.blockExtension`: canonical inclusions into `ℝᵒᵈ × ℝ` and the left Kan block extension functor.
- `PaperLib.CategoryTheory.zigzagBlock`, `PaperLib.CategoryTheory.zigzagInterleavingDist`: upper half-plane block regions and the extended zigzag interleaving distance.

**Main results**

- `PaperLib.CategoryTheory.ZigzagPoset.le_iff_toInt`, `PaperLib.CategoryTheory.ZigzagPoset.isMax_iff_even`, `PaperLib.CategoryTheory.ZigzagPoset.isMin_iff_odd`, `PaperLib.CategoryTheory.ZigzagPoset.ofInt_covBy_of_odd`, `PaperLib.CategoryTheory.ZigzagPoset.isPosetConnected_ofInt_Icc`: order, parity, covering, and connectivity properties of `ZigzagPoset`.
- `PaperLib.CategoryTheory.blockExtensionBiprodIso`, `PaperLib.CategoryTheory.blockExtensionSigmaIso`, `PaperLib.CategoryTheory.blockExtensionIntervalModuleIso`: colimit/biproduct preservation and interval-module block formulas.
- `PaperLib.CategoryTheory.zigzagInterleavingDist_eq_zero_of_iso`, `PaperLib.CategoryTheory.zigzagInterleavingDist_comm`, `PaperLib.CategoryTheory.zigzagInterleavingDist_triangle`, `PaperLib.CategoryTheory.zigzagInterleavingDist_intervalModule_source_pair`, `PaperLib.CategoryTheory.zigzagInterleavingDist_intervalModule_sink_source`: extended pseudometric laws and exact separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves even/odd sink-source characterization and interval poset-connectivity in ZigzagPoset, isomorphism invariance, and triangle inequality for zigzagInterleavingDist. (5 declarations; Botnan & Lesnick 2018)

**Sources**: [Botnan & Lesnick 2018](https://doi.org/10.2140/agt.2018.18.3133), *Algebraic stability of zigzag persistence modules*; [Carlsson & de Silva 2010](https://doi.org/10.1007/s10208-010-9066-0), *Zigzag Persistence*; [Riehl 2017](https://math.jhu.edu/~eriehl/context.pdf), *Category theory in context*


