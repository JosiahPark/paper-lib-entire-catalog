# Filtered Algebra

Area `PaperLib.RingTheory.FilteredAlgebra` of DeepMind's PaperLib: 20 modules, 780 public theorems, 285 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AssociatedGraded` | 60 | Decreasing Ideal Filtrations, Associated Graded Algebras, and Completion Invariance |
| `Basic/Degree` | 18 | Filtration Degree, Leading Symbols, and Homogeneous Initial Left Ideals |
| `Basic/Exhaustive` | 41 | Exhaustive Algebra Filtrations, Standard Constructions, and Strict Morphisms |
| `Basic/Lifting` | 21 | Domain, Unit, Noetherian, and Left Ore Lifting Theorems and Separation Witnesses |
| `FilterDimension` | 88 | Bavula Return Function and Filter Dimension of Associative Algebras |
| `Gabber/CaseOne` | 6 | Gabber's Critical Slope Analysis: Localized Algebra and Case 1 |
| `Gabber/Completion` | 65 | Central Deformations, Ore Localization, and `s`-Adic Completion for Gabber's Theorem |
| `Gabber/Critical` | 3 | Gabber's Critical Slope Theorem |
| `Gabber/Deformation` | 28 | Extended Rees Deformation for Gabber's Involutivity Theorem |
| `Gabber/Induction` | 3 | Gabber's Involutivity Theorem for Central Deformations |
| `Gabber/Involutivity` | 1 | Gabber's Involutivity Theorem for Filtered Algebras |
| `Gabber/Slopes` | 23 | Gabber's Critical Slope Analysis for Weighted Filtrations |
| `Gabber/Weighted` | 64 | Weighted Filtrations and Associated Graded Structures for Gabber's Involutivity Theorem |
| `GelfandKirillov` | 25 | Gelfand–Kirillov Dimension of Associative Algebras |
| `NonUnitalGrowth` | 52 | Gelfand–Kirillov Dimension of Non-Unital Associative Algebras |
| `ReesAlgebra` | 43 | Rees Algebras, Deformation Fibers, Flatness, and Weighted Noetherian Transfer |
| `ReesCartierGmEquiv/ExtendedReesCartier` | 53 | Extended Rees Algebras, Graded Torsion-Free Rees Modules, and `p`-Adic Completion Stability |
| `ReesSpecialization` | 30 | Rees Specializations and Congruence-Level Filtrations |
| `SubshiftConvolution/Basic` | 111 | Convolution Algebras of One-Dimensional Subshifts |
| `SubshiftConvolution/GrowthSimplicity` | 45 | Growth, Corner Compression, Simplicity, and Return Bounds of Subshift Convolution Algebras |

### Decreasing Ideal Filtrations, Associated Graded Algebras, and Completion Invariance

`PaperLib.RingTheory.FilteredAlgebra.AssociatedGraded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FilteredAlgebra/AssociatedGraded.lean) · 60 public theorems · 23 definitions · 1,029 lines

For a decreasing multiplicative filtration by two-sided ideals `F : TauCeti.AlgFiltration A` on an associative ring or `R`-algebra `A` (not necessarily commutative), this module develops the following theory under standard Lean axioms:

1. **Order, algebraic constructions, and separation/nilpotency**: the bounded meet-semilattice (`SemilatticeInf`, `BoundedOrder`) on `TauCeti.AlgFiltration A`, pullback `comap` and `restrictSubalgebra`, degree rescaling `rescale`, product filtration `prod`, separation `IsSeparated` (`⨅ k, F.ideal k = ⊥`), nilpotency `IsNilpotent` (`∃ N, F.ideal N = ⊥`), surjectivity of completion projections, injectivity iff separated, and the discrete completion equivalence `toCompletionEquivOfIsNilpotent`.
2. **Associated graded algebra**: `GradedPiece R F k := F_k / F_{k+1}`, the direct-sum associated graded `R`-algebra `AssociatedGraded R F := ⨁ k : ℕ, GradedPiece R F k`, homogeneous symbols `principalSymbol` and `symbol`, and `AlgHom` extensionality.
3. **Functoriality and tensor products**: filtered algebra homomorphisms `IsFilteredAlgHom`, induced graded algebra homomorphisms `mapAssociatedGraded` (with identity and composition functoriality), and the surjective canonical tensor comparison `tensorAssociatedGraded : AssociatedGraded R F ⊗[R] AssociatedGraded R G →ₐ[R] AssociatedGraded R (F.tensorProduct R G)`.
4. **Unconditional associated graded invariance under completion**: the canonical map `F.toCompletionₐ` induces an `R`-algebra isomorphism `grToCompletionEquiv : AssociatedGraded R F ≃ₐ[R] AssociatedGraded R F.completionFiltration` without assuming separatedness or commutativity.
5. **Concrete witnesses**: discrete versus top filtrations on `ℤ` and the `(X)`-adic filtration on `ℤ[X]`.

**Main definitions**

- `TauCeti.AlgFiltration.instSemilatticeInf`, `TauCeti.AlgFiltration.instBoundedOrder`, `TauCeti.AlgFiltration.comap`, `TauCeti.AlgFiltration.restrictSubalgebra`, `TauCeti.AlgFiltration.rescale`, `TauCeti.AlgFiltration.prodIdeal`, `TauCeti.AlgFiltration.prod`, `TauCeti.AlgFiltration.IsSeparated`, `TauCeti.AlgFiltration.IsNilpotent`, `TauCeti.AlgFiltration.toCompletionEquivOfIsNilpotent`.
- `TauCeti.AlgFiltration.stepSubmodule`, `TauCeti.AlgFiltration.grSubmodule`, `TauCeti.AlgFiltration.GradedPiece`, `TauCeti.AlgFiltration.AssociatedGraded`, `TauCeti.AlgFiltration.principalSymbol`, `TauCeti.AlgFiltration.gradedMul`, `TauCeti.AlgFiltration.gradedOne`, `TauCeti.AlgFiltration.gradedAlgebraMapZero`, `TauCeti.AlgFiltration.symbol`, `TauCeti.AlgFiltration.IsFilteredAlgHom`, `TauCeti.AlgFiltration.mapGradedPiece`, `TauCeti.AlgFiltration.mapAssociatedGraded`, `TauCeti.AlgFiltration.tensorAssociatedGraded`, `TauCeti.AlgFiltration.grToCompletion`, `TauCeti.AlgFiltration.grToCompletionEquiv`.

**Main results**

- `TauCeti.AlgFiltration.projection_surjective`, `TauCeti.AlgFiltration.injective_toCompletion_iff_isSeparated`, `TauCeti.AlgFiltration.bijective_toCompletion_of_isNilpotent`.
- `TauCeti.AlgFiltration.symbol_mul_symbol`, `TauCeti.AlgFiltration.AssociatedGraded.algHom_ext`, `TauCeti.AlgFiltration.mapAssociatedGraded_id`, `TauCeti.AlgFiltration.mapAssociatedGraded_comp`, `TauCeti.AlgFiltration.tensorAssociatedGraded_surjective`, `TauCeti.AlgFiltration.grToCompletion_bijective`.
- `TauCeti.AlgFiltration.isSeparated_bot_int`, `TauCeti.AlgFiltration.not_isSeparated_top_int`, `TauCeti.AlgFiltration.isSeparated_polynomial_X_int`, `TauCeti.AlgFiltration.not_isNilpotent_polynomial_X_int`.

**Literature-linked results**

- *theorem, close match* — Proves that injectivity of the completion map characterizes separated filtrations, nilpotent filtrations are complete, and passing to the completion preserves the associated graded algebra. (4 declarations; Bourbaki 1989)

**Sources**: Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*


### Filtration Degree, Leading Symbols, and Homogeneous Initial Left Ideals

`PaperLib.RingTheory.FilteredAlgebra.Basic.Degree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FilteredAlgebra/Basic/Degree.lean) · 18 public theorems · 3 definitions · 348 lines

Building on `PaperLib.RingTheory.FilteredAlgebra.Basic.Exhaustive`, this module develops the `WithBot ℕ`-valued filtration degree function `Algebra.Filtration.degree`, leading homogeneous symbols `Algebra.Filtration.leadingSymbol`, and homogeneous initial left ideals `Algebra.Filtration.initialIdeal` for an increasing `ℕ`-indexed `R`-algebra filtration `F : ℕ → Submodule R A` satisfying `[IsRingFiltration F (Algebra.Filtration.prev F)]`:

1. **Unconditional nontriviality and degree characterizations**: `nontrivial_associatedGraded_iff`, `instNontrivialAssociatedGraded`, `degree`, `degree_zero`, `degree_eq_coe_iff`, `degree_one`, `leadingSymbol`, `leadingSymbol_zero`, and `leadingSymbol_of_degree_eq_coe`.
2. **Homogeneous initial left ideals**: `initialIdeal F I : Ideal (AssociatedGraded F)`, membership characterization `mem_initialIdeal_iff`, `symbol_mem_initialIdeal`, and monotonicity `initialIdeal_mono`.
3. **Exhaustive degree calculus**: under `[IsExhaustive F]`, exact vanishing characterizations `degree_eq_bot_iff` and `leadingSymbol_eq_zero_iff`, filtration-step characterization `degree_le_coe_iff`, sign invariance `degree_neg`, ultrametric inequality `degree_add_le`, and multiplicative subadditivity `degree_mul_le`.

**Main declarations**

- `Algebra.Filtration.nontrivial_associatedGraded_iff`, `Algebra.Filtration.instNontrivialAssociatedGraded`.
- `Algebra.Filtration.degree`, `Algebra.Filtration.degree_eq_coe_iff`, `Algebra.Filtration.degree_one`.
- `Algebra.Filtration.leadingSymbol`, `Algebra.Filtration.leadingSymbol_of_degree_eq_coe`.
- `Algebra.Filtration.initialIdeal`, `Algebra.Filtration.mem_initialIdeal_iff`, `Algebra.Filtration.symbol_mem_initialIdeal`, `Algebra.Filtration.initialIdeal_mono`.
- `Algebra.Filtration.degree_eq_bot_iff`, `Algebra.Filtration.leadingSymbol_eq_zero_iff`, `Algebra.Filtration.degree_le_coe_iff`, `Algebra.Filtration.degree_neg`, `Algebra.Filtration.degree_add_le`, `Algebra.Filtration.degree_mul_le`.

**Literature-linked results**

- *theorem, exact match* — Establishes the ultrametric and submultiplicative properties of the filtration degree and basic monotonicity and membership properties of initial ideals. (7 declarations; McConnell & Robson 2001)

**Sources**: [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*


### Exhaustive Algebra Filtrations, Standard Constructions, and Strict Morphisms

`PaperLib.RingTheory.FilteredAlgebra.Basic.Exhaustive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FilteredAlgebra/Basic/Exhaustive.lean) · 41 public theorems · 10 definitions · 715 lines

Building on `Algebra.Filtration.prev`, `Algebra.Filtration.GradedPiece`, `Algebra.Filtration.AssociatedGraded`, `Algebra.Filtration.symbol`, and `Algebra.Filtration.mapAssociatedGraded` (`PaperLib.RingTheory.Poisson.AssociatedGraded`), this module develops exhaustivity, standard constructions, and functorial strictness and isomorphism criteria for increasing `ℕ`-indexed `R`-algebra filtrations `F : ℕ → Submodule R A` satisfying `[IsRingFiltration F (Algebra.Filtration.prev F)]`:

1. **Exhaustive filtrations (`IsExhaustive`)**: supremum characterization `⨆ n, F n = ⊤`, directedness equivalence with pointwise membership `∀ a, ∃ n, a ∈ F n`, and basic step inclusions (`one_mem_step`, `algebraMap_mem_step`, `pow_one_le`).
2. **Standard constructions**: subalgebra pullback `restrictSubalgebra`, product `prod`, degree rescaling `rescale`, trivial full filtration `trivialFiltration`, and scalar base filtration `scalarFiltration`, together with their `IsRingFiltration` and `IsExhaustive` instances.
3. **Degree-reflecting and strict filtered morphisms**: `IsDegreeReflecting`, `IsImageStrictAlgHom`, `IsStrictAlgHom`, stepwise surjectivity lifting (`map_eq_of_surjective_mapGradedPiece_le`), surjectivity and injectivity criteria for `mapAssociatedGraded` (`surjective_mapAssociatedGraded_iff`, `injective_mapAssociatedGraded_iff`), the filtered algebra isomorphism theorem (`bijective_mapAssociatedGraded_iff_of_isExhaustive`), and explicit associated graded equivalences (`associatedGradedAlgEquiv`).

**Main declarations**

- `Algebra.Filtration.IsExhaustive`, `Algebra.Filtration.isExhaustive_iff_forall_exists_mem`, `Algebra.Filtration.exists_mem`, `Algebra.Filtration.pow_one_le`.
- `Algebra.Filtration.restrictSubalgebra`, `Algebra.Filtration.prod`, `Algebra.Filtration.rescale`, `Algebra.Filtration.trivialFiltration`, `Algebra.Filtration.scalarFiltration`.
- `Algebra.Filtration.IsDegreeReflecting`, `Algebra.Filtration.IsImageStrictAlgHom`, `Algebra.Filtration.IsStrictAlgHom`, `Algebra.Filtration.map_eq_of_surjective_mapGradedPiece_le`, `Algebra.Filtration.surjective_mapAssociatedGraded_iff`, `Algebra.Filtration.surjective_mapAssociatedGraded_iff_of_isExhaustive`, `Algebra.Filtration.injective_mapAssociatedGraded_iff`, `Algebra.Filtration.injective_mapAssociatedGraded_iff_of_isExhaustive`, `Algebra.Filtration.bijective_mapAssociatedGraded_iff_of_isExhaustive`, `Algebra.Filtration.associatedGradedAlgEquiv`.
- `Algebra.Filtration.not_isExhaustive_scalarFiltration_prod`, `Algebra.Filtration.isStrictAlgHom_id_trivialFiltration`, `Algebra.Filtration.isImageStrictAlgHom_and_not_isDegreeReflecting_fst`, `Algebra.Filtration.not_isImageStrictAlgHom_id_scalar_to_trivial`.

**Literature-linked results**

- *theorem, close match* — Proves that for exhaustive filtrations, surjectivity, injectivity, and bijectivity of a strict filtered homomorphism are governed by the induced map on associated graded algebras. (5 declarations; Bourbaki 1989)

**Sources**: [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*


### Domain, Unit, Noetherian, and Left Ore Lifting Theorems and Separation Witnesses

`PaperLib.RingTheory.FilteredAlgebra.Basic.Lifting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FilteredAlgebra/Basic/Lifting.lean) · 21 public theorems · 2 definitions · 626 lines

Building on `PaperLib.RingTheory.FilteredAlgebra.Basic.Degree`, this module proves the classical lifting theorems from the associated graded algebra `AssociatedGraded F` to a filtered algebra `A`, Tamari's subexponential dimension-growth criterion for left Ore domains, and concrete separation witnesses on polynomials and dual numbers:

1. **Domain and unit lifting**: three-way equivalence (`noZeroDivisors_associatedGraded_tfae`) between `NoZeroDivisors (AssociatedGraded F)`, exact degree additivity `degree F (a * b) = degree F a + degree F b`, and `NoZeroDivisors A` plus leading-symbol multiplicativity; domain lifting (`isDomain_associatedGraded_iff`, `isDomain_of_associatedGraded`); and unit degree rigidity (`degree_unit_eq_zero`, `unit_mem_zero`).
2. **Initial-ideal reflection, left Noetherian, and left Ore lifting**: `eq_of_le_of_initialIdeal_eq`, `isNoetherianRing_of_associatedGraded`, and `isLeftOreDomain_of_associatedGraded`.
3. **Tamari's subexponential growth criterion**: `isLeftOreDomain_of_finrank_growth` over a field `k`.
4. **Separation witnesses**: polynomial degree filtration `polyDegreeFiltration`, failure of ungraded injectivity without exhaustivity (`bijective_mapAssociatedGraded_aeval_zero_and_not_injective`), failure of graded injectivity without strictness (`not_injective_mapAssociatedGraded_id_to_trivial`), and nilpotent symbols and positive-degree units on dual numbers (`dualNumberFiltration`, `dualNumberFiltration_nilpotent_symbol_and_pos_unit_degree`).

**Main declarations**

- `Algebra.Filtration.noZeroDivisors_associatedGraded_tfae`, `Algebra.Filtration.noZeroDivisors_associatedGraded_iff`, `Algebra.Filtration.noZeroDivisors_of_associatedGraded`, `Algebra.Filtration.isDomain_associatedGraded_iff`, `Algebra.Filtration.isDomain_of_associatedGraded`, `Algebra.Filtration.degree_unit_eq_zero`, `Algebra.Filtration.unit_mem_zero`.
- `Algebra.Filtration.eq_of_le_of_initialIdeal_eq`, `Algebra.Filtration.isNoetherianRing_of_associatedGraded`, `Algebra.Filtration.isLeftOreDomain_of_associatedGraded`, `Algebra.Filtration.isLeftOreDomain_of_finrank_growth`.
- `Algebra.Filtration.polyDegreeFiltration`, `Algebra.Filtration.degree_polyDegreeFiltration_X_pow`, `Algebra.Filtration.isDomain_associatedGraded_polyDegreeFiltration`, `Algebra.Filtration.bijective_mapAssociatedGraded_aeval_zero_and_not_injective`, `Algebra.Filtration.not_injective_mapAssociatedGraded_id_to_trivial`, `Algebra.Filtration.dualNumberFiltration`, `Algebra.Filtration.dualNumberFiltration_nilpotent_symbol_and_pos_unit_degree`.

**Literature-linked results**

- *theorem, exact match* — Proves the classical lifting theorems: if the associated graded algebra is a domain, Noetherian, or a left Ore domain, then so is the filtered algebra; units have filtration degree zero. (7 declarations; McConnell & Robson 2001)
- *theorem, close match* — Proves that a filtered domain over a field with subexponential finite-dimensional filtration growth is a left Ore domain (Tamari criterion). (1 declaration; Krause & Lenagan 1999)

**Sources**: [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*; [Krause & Lenagan 1999](https://doi.org/10.1090/gsm/022), *Growth of Algebras and Gelfand-Kirillov Dimension*


### Bavula Return Function and Filter Dimension of Associative Algebras

`PaperLib.RingTheory.FilteredAlgebra.FilterDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FilteredAlgebra/FilterDimension.lean) · 88 public theorems · 7 definitions · 1,163 lines

Develops finite-dimensional unital generating subspaces (`Algebra.IsFGGeneratingSubspace`), the Bavula return function (`Algebra.returnFunctionENat`, `Algebra.HasFiniteReturn`, `Algebra.returnFunctionNat`), filter dimension (`Algebra.subspaceReturnGrowth`, `Algebra.filterDim`), graded degree lower bounds, and `[Nontrivial]` separation witnesses over `ℚ` and `ℚ[X]`, building on `PaperLib.RingTheory.FilteredAlgebra.GelfandKirillov` and `PaperLib.GroupTheory.Growth.Basic`.

**Main declarations**

- **Generating subspaces**: `Algebra.IsFGGeneratingSubspace`, `isFGGeneratingSubspace_def`, `isFGGeneratingSubspace_iff`, `exists_isFGGeneratingSubspace_of_finiteType`, `IsFGGeneratingSubspace.{finite,one_mem,iSup_pow_eq_top,mono_pow,exists_mem_pow,exists_pow_le, sup_left,finiteType,map_equiv,growthEquiv_finrank,gkDim_eq_subspacePowGrowth}`.
- **Return function**: `Algebra.OneMemTwoSidedSpan`, `oneMemTwoSidedSpan_iff_exists_sum`, `oneMemTwoSidedSpan_mono_pow`, `oneMemTwoSidedSpan_mono`, `oneMemTwoSidedSpan_of_le_pow`, `oneMemTwoSidedSpan_map_equiv`, `not_oneMemTwoSidedSpan_zero`, `Algebra.returnFunctionENat`, `Algebra.HasFiniteReturn`, `Algebra.returnFunctionNat`, `returnFunctionENat_le_coe_iff`, `returnFunctionENat_mono`, `returnFunctionNat_mono`, `returnFunctionENat_map_equiv`, `isSimpleRing_of_hasFiniteReturn`, `exists_returnFunctionENat_eq_top_of_not_isSimpleRing`, `returnFunctionENat_le_mul_of_pow_le`, `hasFiniteReturn_iff_of_isFGGeneratingSubspace`, `growthLe_returnFunctionNat_of_isFGGeneratingSubspace`, `growthEquiv_returnFunctionNat_of_isFGGeneratingSubspace`.
- **Filter dimension**: `Algebra.subspaceReturnGrowth`, `Algebra.filterDim`, `subspaceReturnGrowth_nonneg`, `subspaceReturnGrowth_eq_of_isFGGeneratingSubspace`, `filterDim_eq_subspaceReturnGrowth`, `filterDim_nonneg`, `filterDim_congr`, `filterDim_eq_top_of_not_hasFiniteReturn`, `filterDim_eq_top_of_not_isSimpleRing`, `subspaceReturnGrowth_le_of_bound`, `le_subspaceReturnGrowth_of_frequently_bound`, `isBoundedUnder_log_returnFunctionNat`, `isCoboundedUnder_log_returnFunctionNat`, `limsup_log_returnFunctionNat_eq_toReal`, `coe_limsup_log_returnFunctionNat_eq`.
- **Graded lower bounds**: `exists_le_iSup_graded_natAbs_le`, `pow_le_iSup_graded_natAbs_le`, `natAbs_le_two_mul_of_oneMemTwoSidedSpan`, `one_le_filterDim_of_frequently_homogeneous_mem_pow`, `one_le_filterDim_of_exists_not_isNilpotent_homogeneous`, `filterDim_eq_top_of_natGraded_exists_ne_zero`, `one_le_filterDim_of_natGraded_exists_not_isNilpotent`, `exists_isFGGeneratingSubspace_graded_le_pow`, `frequently_ne_bot_of_not_isNilpotent_posIdeal`, `one_le_filterDim_of_frequently_ne_bot_gradedSubalgebra`, `one_le_filterDim_of_forall_exists_ne_bot_gradedSubalgebra`, `one_le_filterDim_of_not_isNilpotent_gradedSubalgebra`.
- **Witnesses**: `isFGGeneratingSubspace_top_field`, `not_isFGGeneratingSubspace_bot`, `returnFunctionENat_top_field`, `hasFiniteReturn_top_field`, `filterDim_field_self`, `not_isSimpleRing_polynomial`, `not_hasFiniteReturn_polynomial`, `filterDim_polynomial`, `filterDim_rat_self`, `filterDim_rat_polynomial`, `isFGGeneratingSubspace_and_hasFiniteReturn_rat`, `not_isFGGeneratingSubspace_bot_rat`, `not_isSimpleRing_rat_polynomial`.

**Literature-linked results**

- *theorem, exact match* — Shows that all finite-dimensional unital generating subspaces have equivalent power-growth functions and compute the Gelfand–Kirillov dimension. (3 declarations; Krause & Lenagan 1999)
- *theorem, exact match* — Proves generating-subspace independence of filter dimension, the simplicity criterion from finite return function, and graded lower bounds on filter dimension. (9 declarations; Bavula 1996)

**Sources**: [Krause & Lenagan 1999](https://doi.org/10.1090/gsm/022), *Growth of Algebras and Gelfand-Kirillov Dimension*; [Bavula 1996](https://doi.org/10.1080/00927879608825683), *Filter dimension of algebras and modules, a simplicity criterion of generalized weyl algebras*


### Gabber's Critical Slope Analysis: Localized Algebra and Case 1

`PaperLib.RingTheory.FilteredAlgebra.Gabber.CaseOne` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FilteredAlgebra/Gabber/CaseOne.lean) · 6 public theorems · 7 definitions · 1,462 lines

This module establishes the commutative `R_K`-algebra structure on the localization `polySubmonoid⁻¹ (GrRing p q)` at `κ[T] \ {0}` for `2 * q < p`, its action on `WK p q`, homogeneity of `Ann(GrMod p q)`, length preservation under localization, the degree lower bound `p ≤ dim_K(R_K / 𝔪)`, separability over `κ[T]` in characteristic zero, and the Case-1 critical-slope conclusion `LocalDeformation.case1_of_minimalPrime`.

**Public declarations** (extracted from source; the module docstring lists none)

`ann_GrMod_isHomogeneous`, `polySubmonoid`, `RK`, `commRingRK`, `toRK`, `algebraRatFuncKRK`, `mulEndRKHom`, `mulEndRKHom_toRK`, `mulEndRKHom_toRK_mk`, `moduleRKWK`, `isScalarTower_RK_WK`, `disjoint_polySubmonoid_of_grS_notMem`, `case1_of_minimalPrime`

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.FilteredAlgebra.Gabber.CaseOne` following Gabber (1981). (6 declarations; Gabber 1981)

**Sources**: [Gabber 1981](https://doi.org/10.2307/2374101), *The Integrability of the Characteristic Variety*


### Central Deformations, Ore Localization, and `s`-Adic Completion for Gabber's Theorem

`PaperLib.RingTheory.FilteredAlgebra.Gabber.Completion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FilteredAlgebra/Gabber/Completion.lean) · 65 public theorems · 31 definitions · 1,497 lines

Develops the central-deformation framework, truncated Ore localization on `A / s^(n+1) A`, and `s`-adic inverse-limit completion `(Â, ŝ, M̂)` used in the proof of Gabber's involutivity theorem (`Algebra.Filtration.gabber_characteristicIdeal_isCoisotropic`).

**Main definitions**

- `PaperLib.Gabber.CentralDeformation`: a `ℚ`-algebra `A` with central regular element `s`, `[A, A] ⊆ s A`, and surjective quotient `π : A →+* C` onto a Noetherian commutative ring `C` with kernel `s A`.
- `PaperLib.Gabber.CentralDeformation.bracket`: the induced Poisson bracket on `C`.
- `PaperLib.Gabber.CentralDeformation.ModPow`, `PaperLib.Gabber.CentralDeformation.OreModPow`: the truncated rings `A / s^(n+1) A` and their left Ore localizations at `C \ 𝔭`.
- `PaperLib.Gabber.CentralDeformation.Completion`, `PaperLib.Gabber.CentralDeformation.ModCompletion`: the `s`-adic inverse-limit ring `Â` and module `M̂` over a prime ideal `𝔭` of `C`.

**Main results**

- `PaperLib.Gabber.CentralDeformation.instOreSetTruncS`: the left Ore condition on `A / s^(n+1) A` via the commuting-endomorphism binomial identity.
- `PaperLib.Gabber.CentralDeformation.completion_s_regular`, `PaperLib.Gabber.CentralDeformation.modCompletion_s_regular`: `s`-regularity of `Â` and `M̂`.
- `PaperLib.Gabber.CentralDeformation.ker_completionToLoc`, `PaperLib.Gabber.CentralDeformation.ker_modCompletionToLoc`: exactness of the `s`-quotient maps `Â ↠ C_𝔭` and `M̂ ↠ N_𝔭`.
- `PaperLib.Gabber.CentralDeformation.moduleFinite_modCompletion`: finite generation of `M̂` over `Â` via `s`-adic completeness.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.FilteredAlgebra.Gabber.Completion` following Gabber (1981). (63 declarations; Gabber 1981)

**Sources**: [Gabber 1981](https://doi.org/10.2307/2374101), *The Integrability of the Characteristic Variety*


### Gabber's Critical Slope Theorem

`PaperLib.RingTheory.FilteredAlgebra.Gabber.Critical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FilteredAlgebra/Gabber/Critical.lean) · 3 public theorems · 0 definitions · 1,100 lines

This module completes the weighted-filtration slope analysis for `PaperLib.Gabber.LocalDeformation`:

1. Elementary one-sided Diophantine approximation `exists_rat_above_of_irrational`: for any irrational `α > 0` and `ε > 0`, there exist coprime `p, q : ℕ` with `1 ≤ q` and `0 < p - q * α < ε`.
2. The gap lemma (`LocalDeformation.gap_lemma_case2`): if every minimal prime of `Ann(GrMod p q)` not containing `grS p q` contains all `grGen p q t`, then `I_g ^ L.ℓ` kills `WK`, the `s`-saturated filtration bounds every `p'/q' ∈ E L` by `(L.ℓ * p) / (q * L.ℓ + 1)`, and hence `sSup (E L) ≤ (L.ℓ * p) / (q * L.ℓ + 1)`.
3. Main theorem `LocalDeformation.exists_critical_slope`: combining `2 ∈ E L`, `L.ℓ ∉ E L`, downward closure, openness on the right, `exists_rat_above_of_irrational`, Case 1, and Case 2 yields a critical rational slope `p / q > 2` with a homogeneous minimal prime `𝔮` of `Ann(GrMod p q)` satisfying `grS p q ∉ 𝔮`, `∃ t, grGen p q t ∉ 𝔮`, `1 ≤ Lq`, `Lq * p ≤ L.ℓ`, `length = Lq`, and separability over `κ[T]`.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_rat_above_of_irrational`, `gap_lemma_case2`, `exists_critical_slope`

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.FilteredAlgebra.Gabber.Critical` following Gabber (1981). (3 declarations; Gabber 1981)

**Sources**: [Gabber 1981](https://doi.org/10.2307/2374101), *The Integrability of the Characteristic Variety*


### Extended Rees Deformation for Gabber's Involutivity Theorem

`PaperLib.RingTheory.FilteredAlgebra.Gabber.Deformation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FilteredAlgebra/Gabber/Deformation.lean) · 28 public theorems · 14 definitions · 1,466 lines

This module provides the local-algebraic bridge from a `CentralDeformation A C` to `LocalDeformation` and constructs the extended Rees central deformation associated to a weighted filtration:

1. General helpers: `isNoetherianRing_of_nilpotent_quot` (a commutative ring `C` with a nilpotent element `u` whose quotient `C ⧸ (u)` is Noetherian is itself Noetherian) and `length_lt_top_and_pow_ann_of_minimalPrime` (every minimal prime `𝔭` of `Ann_C(N)` has finite positive localized length `ℓ` and satisfies `𝔪_𝔭^ℓ • N_𝔭 = 0`).
2. `CentralDeformation.toLocalDeformation`: packages the `s`-adic completion at a minimal prime `𝔭` violating coisotropicity into a `LocalDeformation` structure.
3. Extended Rees algebra `extReesSubalg`, quotient `extReesQuot`, central deformation `extReesDeformation`, and finitely generated extended Rees module `extReesMod` associated to weights `(p, q)` with `1 ≤ q` and `2 * q < p`.

**Public declarations** (extracted from source; the module docstring lists none)

`isNoetherianRing_of_nilpotent_quot`, `length_lt_top_and_pow_ann_of_minimalPrime`, `toLocalDeformation`, `toLocalDeformation_ℓ`, `extReesSubalg`, `extReesSubalg_coeff_mem`, `extSingle`, `extSingle_coe`, `extU`, `extSingle_mul`, `extU_pow`, `extU_pow_mul_apply`, `extU_central`, `extU_pow_central`, `extU_pow_reg`, `extU_pow_dvd_iff`, `extRees_comm_dvd`, `extReesCon`, `extReesQuot`, `commRingExtReesQuot`, `extReesMk`, `extReesToGrRing`, `extReesToGrRing_mk_apply`, `extReesToGrRing_single_neg`, `extReesToGrRing_surj`, `ker_extReesToGrRing`, `isNoetherianRing_extReesQuot`, `extReesDeformation`, `extReesDeformation_s`, `extReesDeformation_π`, `extReesModAddSubgroup`, `extReesMod`, `extReesMod_coeff_mem`, `extModSingle`, `extModSingle_coe`, `extReesModModule`, `extReesMod_smul_apply`, `extSingle_smul_extModSingle`, `extU_pow_smul_apply`, `extU_pow_smul_reg` …

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.FilteredAlgebra.Gabber.Deformation` following Gabber (1981). (22 declarations; Gabber 1981)

**Sources**: [Gabber 1981](https://doi.org/10.2307/2374101), *The Integrability of the Characteristic Variety*


### Gabber's Involutivity Theorem for Central Deformations

`PaperLib.RingTheory.FilteredAlgebra.Gabber.Induction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FilteredAlgebra/Gabber/Induction.lean) · 3 public theorems · 1 definitions · 1,314 lines

This module completes the strong-induction proof of Gabber's involutivity theorem for any `CentralDeformation A C` and finitely generated `A`-module `M` on which `s` is regular:

1. **Mod-`u` comparison and length multiplication**: for `D' = L.extReesDeformation hq hpq` and `𝔮' = 𝔮.comap (L.extReesToGrRing hpq)`, we establish `𝔮' ∈ (Module.annihilator C' (D'.ModTrunc M' 0)).minimalPrimes` and `Module.length C'_{𝔮'} (D'.ModTrunc M' 0)_{𝔮'} = (p - 2 * q) * Lq < L.ℓ`.
2. **Extended Rees bracket formulas and Poisson Leibniz chain rule**: for lifts of polynomials `P ∈ (κ[T])[X]` to `C'`, `π_u (D'.bracket (liftPoly2 P x̂) z) = P'(π_u x̂) * π_u (D'.bracket x̂ z)` while `π_u (D'.bracket â b̂) = grS p q * grC ∉ 𝔮`.
3. **Strong induction on `ℓ` (`gabber_central_deformation`)**: every minimal prime of `Ann_C(D.ModTrunc M 0)` is coisotropic for `D.bracket`, and consequently the radical `(Module.annihilator C (D.ModTrunc M 0)).radical` is coisotropic for `D.bracket`.

**Public declarations** (extracted from source; the module docstring lists none)

`extReesPrime_and_length`, `not_coisotropic_extReesPrime`, `gabber_central_deformation`

**Literature-linked results**

- *theorem, exact match* — Proves the theorems and lemmas in `PaperLib.RingTheory.FilteredAlgebra.Gabber.Induction` following Gabber (1981). (3 declarations; Gabber 1981)

**Sources**: [Gabber 1981](https://doi.org/10.2307/2374101), *The Integrability of the Characteristic Variety*


### Gabber's Involutivity Theorem for Filtered Algebras

`PaperLib.RingTheory.FilteredAlgebra.Gabber.Involutivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FilteredAlgebra/Gabber/Involutivity.lean) · 1 public theorems · 16 definitions · 1,315 lines

This module deduces Gabber's Involutivity Theorem (`Algebra.Filtration.characteristicIdeal` is coisotropic for `Algebra.Filtration.semiclassicalBracket hd`) from the central-deformation theorem `PaperLib.Gabber.gabber_central_deformation` proved in `Induction.lean`.

**Public declarations** (extracted from source; the module docstring lists none)

`gabber_characteristicRadical_isCoisotropic`

**Literature-linked results**

- *theorem, exact match* — Proves the theorems and lemmas in `PaperLib.RingTheory.FilteredAlgebra.Gabber.Involutivity` following Gabber (1981). (1 declaration; Gabber 1981)

**Sources**: [Gabber 1981](https://doi.org/10.2307/2374101), *The Integrability of the Characteristic Variety*


### Gabber's Critical Slope Analysis for Weighted Filtrations

`PaperLib.RingTheory.FilteredAlgebra.Gabber.Slopes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FilteredAlgebra/Gabber/Slopes.lean) · 23 public theorems · 9 definitions · 1,408 lines

This module implements the slope-set and localization foundation (Sections II–III of Gabber 1981) for the weighted filtrations in `PaperLib.RingTheory.FilteredAlgebra.Gabber.Weighted`.

**Public declarations** (extracted from source; the module docstring lists none)

`E`, `rat_mem_E_iff`, `s_pow_smul_mem_GM_of_le`, `sPowSubmodule_le_GM_iff_grS_pow_smul_eq_zero`, `E_downward_closed`, `E_open_right`, `s_pow_reg_M`, `I1Pow_ell_smul_le`, `I1Pow_mul_ell_smul_le`, `ell_notMem_E`, `grS_comm`, `polyToGrRing`, `polyToGrRing_C`, `polyToGrRing_X`, `polyToGrRing_monomial`, `polyToGrRing_comm`, `polyModGrMod`, `exists_grS_pow_smul_eq_zero_of_poly_smul_eq_zero`, `RatFuncK`, `WK`, `subsingleton_WK_iff`, `finite_and_finrank_WK_le`, `liftEndWK`, `liftEndWK_mk`, `mulEndWK`, `mulEndWK_mk`, `mulEndWKHom`, `mulEndWKHom_apply`, `two_mem_E`, `isHomogeneous_of_mem_minimalPrimes`, `length_mul_finrank_le`

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.FilteredAlgebra.Gabber.Slopes` following Gabber (1981). (23 declarations; Gabber 1981)

**Sources**: [Gabber 1981](https://doi.org/10.2307/2374101), *The Integrability of the Characteristic Variety*


### Weighted Filtrations and Associated Graded Structures for Gabber's Involutivity Theorem

`PaperLib.RingTheory.FilteredAlgebra.Gabber.Weighted` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FilteredAlgebra/Gabber/Weighted.lean) · 64 public theorems · 27 definitions · 1,492 lines

This module constructs the weighted filtrations `G_{p, q}^n` and their associated graded rings and modules used in Gabber's proof of the involutivity of characteristic varieties (O. Gabber, *The integrability of the characteristic variety*, *Amer. J. Math.* **103** (1981), no. 3, 445–468, Theorem I; DOI `10.2307/2374101`).

**Main definitions and results**

- `PaperLib.Gabber.LocalDeformation`: Abstract local completed ring-module data `(R, s, κ, ρ, M, ℓ, a, b, c)` extracted from an `s`-adic completion at a minimal prime `𝔭`, packaged with a surjective residue homomorphism `ρ : R →+* κ` (`I₁ = ker ρ`) and the explicit nilpotency hypothesis `I₁^ℓ • M ⊆ s • M`.
- `PaperLib.Gabber.LocalDeformation.G`, `PaperLib.Gabber.LocalDeformation.GM`: The `(p, q)`-weighted two-sided ideal filtration on `R` and induced module filtration on `M`, indexed by `ℤ`.
- `PaperLib.Gabber.LocalDeformation.comm_mem_G`: Commutator drop `[G_{p,q}^n, G_{p,q}^m] ⊆ G_{p,q}^{n + m + p - 2q}` for all `n, m : ℤ`.
- `PaperLib.Gabber.LocalDeformation.GrRing`, `PaperLib.Gabber.LocalDeformation.GrMod`: The `ℕ`-graded associated graded ring and module (negative degrees vanish since `G p q n = ⊤` for `n ≤ 0`), proved commutative, finitely generated over `κ`, Noetherian, and finite when `2 * q < p`.
- `PaperLib.Gabber.LocalDeformation.sum_finrank_grM_le`: The dimension bound `∑_{n < p k} finrank_κ (GrM p q n) ≤ k * ℓ`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.FilteredAlgebra.Gabber.Weighted` following Gabber (1981). (64 declarations; Gabber 1981)

**Sources**: [Gabber 1981](https://doi.org/10.2307/2374101), *The Integrability of the Characteristic Variety*


### Gelfand–Kirillov Dimension of Associative Algebras

`PaperLib.RingTheory.FilteredAlgebra.GelfandKirillov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FilteredAlgebra/GelfandKirillov.lean) · 25 public theorems · 2 definitions · 737 lines

Building on `PaperLib.RingTheory.FilteredAlgebra.Basic.Lifting`, this module develops the Gelfand–Kirillov dimension `Algebra.gkDim` for associative unital algebras `A` over a field `k` via the polynomial growth exponent `Algebra.subspacePowGrowth k V` of finite-dimensional unital generating subspaces `V : Submodule k A`:

1. **Definitions and totalized-value guards**: `Algebra.subspacePowGrowth`, `Algebra.gkDim`, definitional equations (`subspacePowGrowth_def`, `gkDim_def`), power finiteness (`finite_pow`), nontrivial lower dimension guards (`one_le_finrank_pow`), unconditional nonnegativity (`subspacePowGrowth_nonneg`, `gkDim_nonneg`), and monotonicity (`finrank_pow_mono`, `subspacePowGrowth_mono`, `subspacePowGrowth_le_gkDim`, `gkDim_le_iff`).
2. **Functoriality and finite-dimensional algebras**: invariance under injective algebra maps (`subspacePowGrowth_map_of_injective`, `gkDim_le_of_injective`), invariance under algebra equivalences (`gkDim_congr`), subalgebra and quotient monotonicity (`gkDim_subalgebra_le`, `gkDim_le_of_surjective`), and vanishing for finite-dimensional algebras (`gkDim_eq_zero_of_finite`).
3. **Filtration growth bounds and polynomial dimensions**: upper bound from an exhaustive finite-dimensional filtration of polynomial growth (`gkDim_le_of_filtration`), lower bound from a finite-dimensional unital subspace (`le_subspacePowGrowth_of_finrank`, `le_gkDim_of_subspace`), matching equality (`gkDim_eq_of_filtration`), exact values for univariate and multivariate polynomial rings (`gkDim_polynomial`, `gkDim_mvPolynomial_fin`), and `ℚ`-algebra separation witnesses (`gkDim_rat_self`, `gkDim_rat_polynomial`, `gkDim_rat_mvPolynomial_fin_three`).

**Main declarations**

- `Algebra.subspacePowGrowth`, `Algebra.gkDim`, `Algebra.subspacePowGrowth_def`, `Algebra.gkDim_def`.
- `Algebra.finite_pow`, `Algebra.one_le_finrank_pow`, `Algebra.finrank_pow_mono`, `Algebra.subspacePowGrowth_nonneg`, `Algebra.subspacePowGrowth_le_gkDim`, `Algebra.gkDim_nonneg`, `Algebra.gkDim_le_iff`, `Algebra.subspacePowGrowth_mono`.
- `Algebra.subspacePowGrowth_map_of_injective`, `Algebra.gkDim_le_of_injective`, `Algebra.gkDim_congr`, `Algebra.gkDim_subalgebra_le`, `Algebra.gkDim_le_of_surjective`, `Algebra.gkDim_eq_zero_of_finite`.
- `Algebra.gkDim_le_of_filtration`, `Algebra.le_subspacePowGrowth_of_finrank`, `Algebra.le_gkDim_of_subspace`, `Algebra.gkDim_eq_of_filtration`, `Algebra.gkDim_polynomial`, `Algebra.gkDim_mvPolynomial_fin`.
- `Algebra.gkDim_rat_self`, `Algebra.gkDim_rat_polynomial`, `Algebra.gkDim_rat_mvPolynomial_fin_three`.

**Literature-linked results**

- *theorem, exact match* — Proves monotonicity under subalgebras and quotients, vanishing on finite-dimensional algebras, filtration bounds, and exact GK dimension of polynomial rings. (9 declarations; Borho & Kraft 1976)

**Sources**: [Krause & Lenagan 1999](https://doi.org/10.1090/gsm/022), *Growth of Algebras and Gelfand-Kirillov Dimension*; [Borho & Kraft 1976](https://doi.org/10.1007/bf01354525), *Über die Gelfand-Kirillov-Dimension*; [McConnell & Stafford 1989](https://doi.org/10.1016/0021-8693(89)90301-3), *Gelfand-Kirillov dimension and associated graded modules*


### Gelfand–Kirillov Dimension of Non-Unital Associative Algebras

`PaperLib.RingTheory.FilteredAlgebra.NonUnitalGrowth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FilteredAlgebra/NonUnitalGrowth.lean) · 52 public theorems · 7 definitions · 845 lines

Building on `PaperLib.RingTheory.FilteredAlgebra.GelfandKirillov`, this module extends Gelfand–Kirillov dimension to associative algebras without a multiplicative identity over a field `k`. In the absence of `1`, finite-dimensional generating subspaces `V : Submodule k A` are measured via their cumulative power spans $V^{[n]} = \sum_{j=1}^n V^j$, eliminating the unitality requirement while agreeing identically with `Algebra.gkDim` whenever `A` is unital:

1. **Non-unital subspace products and cumulative power spans**: `Algebra.nonUnitalSubspaceMul`, `Algebra.nonUnitalSubspacePowSucc`, `Algebra.nonUnitalSubspacePowSum`, definitional expansions (`nonUnitalSubspaceMul_def`, `nonUnitalSubspacePowSum_def`), span characterization (`nonUnitalSubspaceMul_eq_span`), membership and monotonicity (`mul_mem_nonUnitalSubspaceMul`, `nonUnitalSubspaceMul_le`, `nonUnitalSubspaceMul_mono`, `mul_mem_nonUnitalSubspacePowSucc`, `nonUnitalSubspacePowSucc_mono`, `nonUnitalSubspacePowSum_mono`), finite-dimensionality (`finite_nonUnitalSubspaceMul`, `finite_nonUnitalSubspacePowSucc`, `finite_nonUnitalSubspacePowSum`), and image compatibility under non-unital algebra homomorphisms (`nonUnitalSubspaceMul_map`, `nonUnitalSubspacePowSucc_map`, `nonUnitalSubspacePowSum_map`).
2. **Non-unital Gelfand–Kirillov dimension (`EReal`)**: `Algebra.nonUnitalSubspaceGrowth`, `Algebra.nonUnitalGkDim`, definitional expansions (`nonUnitalSubspaceGrowth_def`, `nonUnitalGkDim_def`), unconditional nonnegativity (`nonUnitalSubspaceGrowth_nonneg`, `nonUnitalGkDim_nonneg`), and supremum/monotonicity characterizations (`finrank_nonUnitalSubspacePowSum_mono`, `nonUnitalSubspaceGrowth_mono`, `nonUnitalSubspaceGrowth_le_nonUnitalGkDim`, `nonUnitalGkDim_le_iff`).
3. **Functoriality, equivalence invariance, and finite-dimensional vanishing**: `Algebra.nonUnitalSubspaceGrowth_map_of_injective`, `Algebra.nonUnitalGkDim_le_of_injective`, `Algebra.nonUnitalGkDim_congr`, `Algebra.nonUnitalGkDim_subalgebra_le`, `Algebra.nonUnitalGkDim_le_of_surjective`, `Algebra.nonUnitalGkDim_eq_zero_of_finite`.
4. **Exact bridge to unital `Algebra.gkDim`**: `Algebra.nonUnitalSubspaceMul_eq_mul`, `Algebra.nonUnitalSubspacePowSucc_eq_pow_succ`, `Algebra.nonUnitalSubspacePowSum_eq_pow_of_one_mem`, `Algebra.nonUnitalSubspaceGrowth_eq_subspacePowGrowth`, `Algebra.nonUnitalGkDim_eq_gkDim`.
5. **Exponential growth criteria and binary word independence**: `Algebra.nonUnitalSubspaceGrowth_eq_top_of_exponential`, `Algebra.nonUnitalGkDim_eq_top_of_two_pow_le`, `Algebra.binaryWordProd`, `Algebra.nonUnitalGkDim_eq_top_of_linearIndependent_binaryWords`.
6. **Concrete `ℚ`-algebra separation witnesses**: `Algebra.nonUnitalGkDim_rat_self`, `Algebra.nonUnitalGkDim_rat_polynomial`, `Algebra.nonUnitalGkDim_freeAlgebra_bool`.

**Main declarations**

- `Algebra.nonUnitalSubspaceMul`, `Algebra.nonUnitalSubspacePowSucc`, `Algebra.nonUnitalSubspacePowSum`, `Algebra.nonUnitalSubspaceMul_def`, `Algebra.nonUnitalSubspaceMul_eq_span`, `Algebra.mul_mem_nonUnitalSubspaceMul`, `Algebra.nonUnitalSubspaceMul_le`, `Algebra.nonUnitalSubspaceMul_mono`, `Algebra.nonUnitalSubspaceMul_map`, `Algebra.finite_nonUnitalSubspaceMul`, `Algebra.nonUnitalSubspacePowSucc_zero`, `Algebra.nonUnitalSubspacePowSucc_succ`, `Algebra.mul_mem_nonUnitalSubspacePowSucc`, `Algebra.nonUnitalSubspacePowSucc_mono`, `Algebra.finite_nonUnitalSubspacePowSucc`, `Algebra.nonUnitalSubspacePowSucc_map`, `Algebra.nonUnitalSubspacePowSum_def`, `Algebra.nonUnitalSubspacePowSum_zero`, `Algebra.nonUnitalSubspacePowSum_one`, `Algebra.nonUnitalSubspacePowSum_succ`, `Algebra.nonUnitalSubspacePowSucc_le_powSum`, `Algebra.nonUnitalSubspacePowSum_mono`, `Algebra.finite_nonUnitalSubspacePowSum`, `Algebra.nonUnitalSubspacePowSum_map`.
- `Algebra.nonUnitalSubspaceGrowth`, `Algebra.nonUnitalGkDim`, `Algebra.nonUnitalSubspaceGrowth_def`, `Algebra.nonUnitalGkDim_def`, `Algebra.finrank_nonUnitalSubspacePowSum_mono`, `Algebra.nonUnitalSubspaceGrowth_nonneg`, `Algebra.nonUnitalSubspaceGrowth_le_nonUnitalGkDim`, `Algebra.nonUnitalGkDim_nonneg`, `Algebra.nonUnitalGkDim_le_iff`, `Algebra.nonUnitalSubspaceGrowth_mono`.
- `Algebra.nonUnitalSubspaceGrowth_map_of_injective`, `Algebra.nonUnitalGkDim_le_of_injective`, `Algebra.nonUnitalGkDim_congr`, `Algebra.nonUnitalGkDim_subalgebra_le`, `Algebra.nonUnitalGkDim_le_of_surjective`, `Algebra.nonUnitalGkDim_eq_zero_of_finite`.
- `Algebra.nonUnitalSubspaceMul_eq_mul`, `Algebra.nonUnitalSubspacePowSucc_eq_pow_succ`, `Algebra.nonUnitalSubspacePowSum_eq_pow_of_one_mem`, `Algebra.nonUnitalSubspaceGrowth_eq_subspacePowGrowth`, `Algebra.nonUnitalGkDim_eq_gkDim`.
- `Algebra.nonUnitalSubspaceGrowth_eq_top_of_exponential`, `Algebra.nonUnitalGkDim_eq_top_of_two_pow_le`, `Algebra.binaryWordProd`, `Algebra.binaryWordProd_zero`, `Algebra.binaryWordProd_succ`, `Algebra.binaryWordProd_mem_nonUnitalSubspacePowSucc`, `Algebra.binaryWordProd_mem_nonUnitalSubspacePowSum`, `Algebra.nonUnitalGkDim_eq_top_of_linearIndependent_binaryWords`.
- `Algebra.nonUnitalGkDim_rat_self`, `Algebra.nonUnitalGkDim_rat_polynomial`, `Algebra.nonUnitalGkDim_freeAlgebra_bool`.

**Literature-linked results**

- *theorem, exact match* — Proves agreement with the unital Gelfand–Kirillov dimension when 1 is present and infinite GK dimension for algebras with exponential word growth such as free algebras on two generators. (7 declarations; Krause & Lenagan 1999)

**Sources**: [Krause & Lenagan 1999](https://doi.org/10.1090/gsm/022), *Growth of Algebras and Gelfand-Kirillov Dimension*; [Borho & Kraft 1976](https://doi.org/10.1007/bf01354525), *Über die Gelfand-Kirillov-Dimension*


### Rees Algebras, Deformation Fibers, Flatness, and Weighted Noetherian Transfer

`PaperLib.RingTheory.FilteredAlgebra.ReesAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FilteredAlgebra/ReesAlgebra.lean) · 43 public theorems · 24 definitions · 1,028 lines

Building on `PaperLib.RingTheory.FilteredAlgebra.Basic.Lifting`, this module develops the Rees algebra `reesSubalgebra F ⊆ A[X]`, its special and generic deformation fibers, `k[X]`-flatness over a field, functoriality, and the exhaustive weight filtration `reesWeightFiltration F`:

1. **Rees algebra & fibers**: `reesSubalgebra F`, `reesMonomial`, central `reesParam F`, special fiber `reesSymbolHom F` (`reesQuotParamEquivAssociatedGraded`), scalar evaluation `reesEvalHom`, generic unit fibers (`reesQuotParamSubUnitEquiv`, `reesQuotParamSubOneEquiv`), and `k[X]`-torsion-freeness and flatness (`reesPolyHom`, `reesPolyModule`, `isTorsionFree_reesSubalgebra`, `flat_reesSubalgebra`).
2. **Functoriality**: `reesMap` and `reesMapEquiv`.
3. **Exhaustive weight filtration & permanence**: `reesWeightFiltration F`, the polynomial isomorphism `associatedGradedReesWeightEquiv : AssociatedGraded (reesWeightFiltration F) ≃ₐ[R] (AssociatedGraded F)[X]`, unconditional left Noetherian equivalence `isNoetherianRing_reesSubalgebra_iff`, domain permanence `isDomain_reesSubalgebra_of_associatedGraded`, and the non-reduced graded counterexample `twiceDegFiltration`.

**Main declarations**

- `PaperLib.RingTheory.FilteredAlgebra.reesSubalgebra`, `reesMonomial`, `reesParam`, `reesParam_mem_center`, `reesSymbolHom`, `reesSymbolHom_surjective`, `ker_reesSymbolHom`, `iInf_pow_span_reesParam`, `reesQuotParamEquivAssociatedGraded`, `reesEvalHom`, `reesPolyHom`, `reesPolyModule`, `isTorsionFree_reesSubalgebra`, `flat_reesSubalgebra`, `reesMap`, `reesSymbolHom_comp_reesMap`, `reesEvalHom_comp_reesMap`, `reesMapEquiv`, `reesEvalHom_unit_surjective`, `ker_reesEvalHom_unit`, `reesQuotParamSubUnitEquiv`, `reesQuotParamSubOneEquiv`.
- `PaperLib.RingTheory.FilteredAlgebra.reesWeightFiltration`, `associatedGradedReesWeightEquiv`, `associatedGradedReesWeightEquiv_symbol`, `isNoetherianRing_reesSubalgebra_iff`, `noZeroDivisors_reesSubalgebra_of_associatedGraded`, `isDomain_reesSubalgebra_of_associatedGraded`, `twiceDegFiltration`, `isDomain_reesSubalgebra_twiceDegFiltration_and_nilpotent_symbol`.

**Literature-linked results**

- *theorem, exact match* — Establishes centrality of the Rees parameter, special and generic fiber kernels and surjectivity, flatness over k[X], unconditional left Noetherian equivalence, and domain permanence. (10 declarations; McConnell & Robson 2001)

**Sources**: [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Extended Rees Algebras, Graded Torsion-Free Rees Modules, and `p`-Adic Completion Stability

`PaperLib.RingTheory.FilteredAlgebra.ReesCartierGmEquiv.ExtendedReesCartier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FilteredAlgebra/ReesCartierGmEquiv/ExtendedReesCartier.lean) · 53 public theorems · 72 definitions · 1,384 lines

Simpson--Rees correspondence for `ℤ`-filtered algebras and modules over `R`, generic `[t⁻¹]` and special `t = 0` fiber identifications, and `p`-adic completion stability under bounded `p`-torsion, all under standard Lean axioms (`extendedReesAlgebra_laurentPoly_subring`, `filteredModule_extendedRees_tfFree_equiv`, `specialFiberRees_eq_associatedGraded_iso`).

**Public declarations** (extracted from source; the module docstring lists none)

`RingZFiltration`, `IsExhaustive`, `isExhaustive_iff`, `IsExhaustive.exists_mem`, `ofIdealAdic`, `ofIdealAdic_fil`, `ofIdealAdic_isExhaustive`, `trivialZFiltration`, `trivialZFiltration_fil_of_pos`, `extendedReesSubalgebra`, `mem_extendedReesAlgebra_iff`, `extendedReesParam`, `coe_extendedReesParam`, `isRegular_extendedReesParam`, `extendedReesSingle`, `coe_extendedReesSingle`, `extendedReesSingle_mul_single`, `ofIdealPowReesEquiv`, `extendedReesGrade`, `mem_extendedReesGrade_iff`, `isInternal_extendedReesGrade`, `trivialZFiltrationReesEquivPoly`, `isLocalization_away_extendedReesParam_of_exhaustive`, `GradedPiece`, `gradedMk`, `gradedMk_eq_zero_iff`, `gradedPieceMul`, `gradedPieceMul_mk`, `AssociatedGradedZ`, `AssociatedGradedZ.mk`, `AssociatedGradedZ.mk_mul_mk`, `toAssociatedGradedZ`, `mem_span_extendedReesParam_iff`, `specialFiberReesAlgebraIso`, `extendedReesAlgebra_laurentPoly_subring`, `ExhaustiveFilteredModule`, `IsSeparated`, `isSeparated_iff`, `exists_mem`, `GradedPiece` …

**Literature-linked results**

- *theorem, close match* — Proves the generic-fiber localization away from the Rees parameter, special-fiber identification with the associated graded structure, and exactness of p-adic completion under bounded p-torsion. (7 declarations; Simpson 1997)

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Simpson 1997](https://doi.org/10.1090/pspum/062.2/1492538), *The Hodge filtration on nonabelian cohomology*


### Rees Specializations and Congruence-Level Filtrations

`PaperLib.RingTheory.FilteredAlgebra.ReesSpecialization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FilteredAlgebra/ReesSpecialization.lean) · 30 public theorems · 8 definitions · 684 lines

Building on `PaperLib.RingTheory.FilteredAlgebra.ReesAlgebra`, this module develops the Rees specialization `reesSpecialization F μ ⊆ A` with its congruence-level filtration for `[IsRingFiltration F (prev F)]`:

1. **Rees specialization & congruence-level filtration**: `reesSpecialization F μ`, exhaustive `reesSpecializationFiltration F μ`, `restrictSubalgebra_reesSpecialization_eq`, `inf_reesSpecialization_eq_sum`, `associatedGradedReesSpecializationEquiv` under `IsSMulRegular (AssociatedGraded F) μ`, `isNoetherianRing_reesSpecialization`, and functoriality (`reesSpecializationMap`, `reesSpecializationEquiv`, `reesSpecializationEquivOfImageEq`).
2. **Examples**: `(ℤ[X], polyDegreeFiltration ℤ)` at `μ = 2` vs `μ = 0`.

**Main declarations**

- `PaperLib.RingTheory.FilteredAlgebra.reesSpecialization`, `mem_reesSpecialization_iff_exists_sum`, `reesSpecializationFiltration`, `map_reesSpecializationFiltration`, `isSMulRegular_associatedGraded_iff`, `restrictSubalgebra_reesSpecialization_eq`, `inf_reesSpecialization_eq_sum`, `associatedGradedToReesSpecialization`, `associatedGradedReesSpecializationEquiv`, `isNoetherianRing_reesSpecialization`, `reesSpecializationMap`, `isFilteredAlgHom_reesSpecializationMap`, `reesSpecializationEquiv`, `reesSpecializationEquivOfImageEq`.
- `PaperLib.RingTheory.FilteredAlgebra.isNoetherianRing_associatedGraded_polyDegreeFiltration`, `isSMulRegular_associatedGraded_polyDegreeFiltration_int_two`, `isNoetherianRing_reesSpecialization_polyDegreeFiltration_int_two`, `not_isSMulRegular_polyDegreeFiltration_int_zero`.

**Literature-linked results**

- *theorem, close match* — Proves coincidence of the congruence-level and subspace filtrations and left Noetherian transfer to Rees specializations under scalar regularity. (3 declarations; McConnell & Robson 2001)

**Sources**: [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Eisenbud & Huneke 1983](https://doi.org/10.1016/0021-8693(83)90216-8), *Cohen-Macaulay Rees algebras and their specialization*


### Convolution Algebras of One-Dimensional Subshifts

`PaperLib.RingTheory.FilteredAlgebra.SubshiftConvolution.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FilteredAlgebra/SubshiftConvolution/Basic.lean) · 111 public theorems · 17 definitions · 1,283 lines

Constructs Nekrashevych's convolution algebra (Steinberg algebra) attached to the transformation groupoid `ℤ × X` of a `ℤ`-subshift `X : SymbolicDynamics.FullShift.Subshift α ℤ` over an arbitrary base ring `R`, without imposing `[TopologicalSpace R]` (avoiding any topology diamond on `R`).

**Main declarations**

- `PaperLib.Algebra.SubshiftConvolutionAlgebra`: functions `f : ℤ × X → R` locally constant on each slice and nonzero on finitely many slices, with `FunLike`, `@[ext]`, `supportSlice`, `Semiring`, `Ring`, `Algebra R`, and `Nontrivial` instances.
- `PaperLib.Algebra.SubshiftConvolutionAlgebra.continuous_and_hasCompactSupport_iff`: topological equivalence with continuous compactly supported maps `ℤ × X → R` when `R` is discrete and `X` is compact.
- `sliceIndicator`, `shiftPow`, `shiftGen`, `shiftInvGen`, `symbolGen`, `cylinderSet`, `cylinderIndicator`: slice/cylinder indicators, generators, and convolution identities.
- `homogeneousSubmodule`: `ℤ`-grading with `DirectSum.Decomposition`, `GradedAlgebra`, and injective `Polynomial.aeval (shiftGen R X)`.
- `genSubspace` (`V`), `cylinderFiltration` (`W_N`): generating subspace and bilateral cylinder filtration, with `W_N * W_M ≤ W_{N + M}`, `V ^ N ≤ W_N`, `W_N ≤ V ^ (7 * N + 1)`, `W_N ≤ V ^ (8 * N)` (`1 ≤ N`), `W_0 ≤ V ^ 1`, exhaustiveness, `Algebra.FiniteType`, and `cylinderFiltrationEquiv`.
- `constantSubshift`: concrete nontrivial witness on `Bool` over `ℚ`.

**Literature-linked results**

- *theorem, exact match* — Unital ring and R-algebra structures on SubshiftConvolutionAlgebra R X, equivalence with compactly supported locally constant maps on Z x X, covariance relations between shift generators and cylinder idempotents, and finite-rank word-complexity formula for cylinderFiltration. (132 declarations; Steinberg 2010; Nekrashevych 2016; Brown, Clark, Farthing & Sims 2014; Lind & Marcus 1995)

**Sources**: [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Nekrashevych 2005](https://doi.org/10.1090/surv/117), *Self-Similar Groups*; [Krause & Lenagan 1999](https://doi.org/10.1090/gsm/022), *Growth of Algebras and Gelfand-Kirillov Dimension*; [Steinberg 2010](https://doi.org/10.1016/j.aim.2009.09.001), *A groupoid approach to discrete inverse semigroup algebras*; [Nekrashevych 2016](https://doi.org/10.1142/s0218196716500156), *Growth of étale groupoids and simple algebras*; [Brown, Clark, Farthing & Sims 2014](https://doi.org/10.1007/s00233-013-9546-z), *Simplicity of algebras associated to étale groupoids*


### Growth, Corner Compression, Simplicity, and Return Bounds of Subshift Convolution Algebras

`PaperLib.RingTheory.FilteredAlgebra.SubshiftConvolution.GrowthSimplicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FilteredAlgebra/SubshiftConvolution/GrowthSimplicity.lean) · 45 public theorems · 5 definitions · 1,256 lines

Develops Gelfand–Kirillov dimension, corner compression, finite return, ring simplicity, recurrence–return lower bounds, periodic counterexamples, and an active Sturmian witness for Nekrashevych's convolution algebra `PaperLib.Algebra.SubshiftConvolutionAlgebra` over a `ℤ`-subshift.

**Main declarations**

- Filtration dimension & GK-dimension: `instNonempty_hull_singleton`, `mem_hull_singleton_iff_biSlice`, `biSlice_set_hull_singleton`, `isFGGeneratingSubspace_genSubspace`, `instModuleFinite_cylinderFiltration`, `isRingFiltration_cylinderFiltration`, `isExhaustive_cylinderFiltration`, `finrank_cylinderFiltration`, `finrank_cylinderFiltration_hull_singleton`, `not_moduleFinite_of_nonempty`, `gkDim_hull_singleton_eq_two`.
- Corner compression & universal return: `natAbs_le_of_mem_cylinderFiltration`, `preimage_restrictShift_cylinderSet`, `cylinderIndicator_mem_cylinderFiltration`, `sliceIndicator_preimage_mem_cylinderFiltration`, `corner_compression_eq_smul`, `one_mem_cylinderFiltration_mul_cylinderIndicator_of_universal`, `one_mem_genSubspace_pow_of_corner`.
- Aperiodicity, finite return & simplicity: `IsAperiodicSubshift`, `isAperiodicSubshift_def`, `isAperiodicSubshift_iff`, `exists_uniform_disjoint_radius_of_isAperiodicSubshift`, `hasFiniteReturn_genSubspace_hull_singleton_of_aperiodic`, `isSimpleRing_hull_singleton_of_aperiodic`.
- Recurrence–return lower bounds: `biRecurrenceFunction_le_two_mul_add_of_forall_mem`, `biRecurrenceFunction_le_two_mul_returnFunctionENat_add`, `biRecurrenceFunction_le_two_mul_returnFunctionNat_add`, `asymptoticDominates_biRecurrenceFunction_returnFunctionNat_add`, `asymptoticDominates_biRecurrenceFunction_returnFunctionNat`, `biRecurrenceFunction_le_two_mul_returnFunctionNat_add_of_aperiodic`, `asymptoticDominates_biRecurrenceFunction_returnFunctionNat_of_aperiodic`.
- Counterexamples & Sturmian witness: `not_isSimpleRing_of_periodic`, `returnFunctionENat_eq_top_of_periodic`, `not_isSimpleRing_constantFalse`, `returnFunctionENat_constantFalse_eq_top`, `not_hasFiniteReturn_constantFalse`, `not_isAperiodicSubshift_constantFalse`, `not_isSimpleRing_alternating`, `returnFunctionENat_alternating_eq_top`, `not_hasFiniteReturn_alternating`, `not_two_mul_returnFunctionNat_add_ge_alternating`, `sturmianSqrtTwo`, `sturmianSqrtTwo_def`, `isAperiodicSubshift_hull_sturmianSqrtTwo`, `isUniformlyRecurrentBiInfinite_sturmianSqrtTwo`, `biComplexity_sturmianSqrtTwo`, `gkDim_hull_sturmianSqrtTwo`, `hasFiniteReturn_genSubspace_hull_sturmianSqrtTwo`, `isSimpleRing_hull_sturmianSqrtTwo`.

**Literature-linked results**

- *theorem, exact match* — GK-dimension growth formulas from subshift word complexity, simplicity of SubshiftConvolutionAlgebra k X over fields for minimal aperiodic Z-subshifts, non-simplicity on periodic orbits, and linear complexity n + 1 of the Sturmian subshift. (47 declarations; Nekrashevych 2016; Brown, Clark, Farthing & Sims 2014; Steinberg 2010; Krause & Lenagan 1999)

**Sources**: [Krause & Lenagan 1999](https://doi.org/10.1090/gsm/022), *Growth of Algebras and Gelfand-Kirillov Dimension*; [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Nekrashevych 2005](https://doi.org/10.1090/surv/117), *Self-Similar Groups*; [Nekrashevych 2016](https://doi.org/10.1142/s0218196716500156), *Growth of étale groupoids and simple algebras*; [Brown, Clark, Farthing & Sims 2014](https://doi.org/10.1007/s00233-013-9546-z), *Simplicity of algebras associated to étale groupoids*; [Steinberg 2010](https://doi.org/10.1016/j.aim.2009.09.001), *A groupoid approach to discrete inverse semigroup algebras*


