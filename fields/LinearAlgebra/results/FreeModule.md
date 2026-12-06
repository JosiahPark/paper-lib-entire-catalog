# Free Module

Area `PaperLib.LinearAlgebra.FreeModule` of DeepMind's PaperLib: 21 modules, 941 public theorems, 175 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Bezout` | 36 | Freeness of Finitely Generated Submodules and Torsion-Free Modules over Bézout Rings |
| `CohnRankHierarchy` | 35 | Cohn–Lam Rank Hierarchy, Noetherian & Ore Criteria, and Column-Finite Shift Failures |
| `Filtration` | 63 | Well-Ordered Filtrations, Transfinite Basis Assembly, and Saturated Flag Bases |
| `Finsupp/LinearCombination` | 23 | Infinite-Index Coordinate Retractions, Conical Closures, and Noetherian Prefix Spans |
| `Finsupp/ProductDensity` | 54 | Permutation Endomorphisms, Matrix Coefficients, Diagonal Algebras, and Product Densities |
| `Finsupp/ReducedFree` | 40 | Reduced Free Modules: Universal Equivalences, Augmentation Splitting, Bases, and Smash Products |
| `Finsupp/Supported` | 39 | Supported Submodules, Predicate Filtering, and Finite Coordinate Stages |
| `InvariantBasisNumber` | 62 | Invariant Basis Number, Rank Conditions, and Cuntz–Leavitt Decompositions |
| `KaplanskyStablyFinite` | 45 | Strict Rank-Condition Separations and Kaplansky Direct-Finiteness of $\mathbb{C}[G]$ |
| `ModuleWithEndo/Defs` | 43 | The Category of Modules with Endomorphism and Base Change |
| `ModuleWithEndo/Graded` | 63 | Graded Modules with Endomorphism, Bounded Support, Evenness, and Semisimplicity |
| `ModuleWithEndo/InvariantSubmodule` | 40 | Invariant Submodules and Endomorphism-Shift Autoequivalences |
| `ModuleWithEndo/JordanChevalley` | 29 | Multiplicative Jordan–Chevalley Decomposition and Sharp Kronecker Semisimplicity |
| `ModuleWithEndo/Kronecker` | 92 | Multiplicative Kronecker Tensor Products, Limits, Duals, and Unipotent Maps |
| `ModuleWithEndo/Monoidal` | 51 | The Leibniz Derivation Monoidal Structure and Spectral Additivity |
| `ModuleWithEndo/Semisimplicity` | 28 | Multiplicative Split Spectrum and Semisimplicity Inheritance |
| `ModuleWithEndo/SplitSpectrum` | 47 | Eigenvalues, Semisimplicity, and Upper-Triangular Split Spectrum |
| `ModuleWithEndo/Tate` | 42 | Tate and Good Graded Modules with Endomorphism and Graded Kronecker Semisimplicity |
| `ModuleWithEndo/Unipotent` | 21 | Unipotent Endomorphisms, Jordan Blocks, and Characteristic-2 Nilpotency Jump |
| `QuotientIndex` | 57 | Annihilator-Scaled Inverses, Endomorphism Cokernel Towers, and Modular Reduction |
| `StablyFiniteOrzech` | 31 | Stable Finiteness, Orzech's Property, and Lam's Noncommutative Rank Hierarchy |

### Freeness of Finitely Generated Submodules and Torsion-Free Modules over Bézout Rings

`PaperLib.LinearAlgebra.FreeModule.Bezout` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FreeModule/Bezout.lean) · 36 public theorems · 4 definitions · 801 lines

Over an associative unital ring `R` without zero divisors in which every finitely generated left ideal is principal (`[Ring R] [NoZeroDivisors R] [IsBezout R]`), coordinate projection and retraction of principal coordinate images prove by induction on `m` that every finitely generated left `R`-submodule `N` of `Fin m → R` admits a finite left `R`-basis of size `r ≤ m`. Taking finite coordinate supports lifts this result to finitely generated submodules of arbitrary (possibly infinite-rank) free and projective left `R`-modules, shows that every finitely generated projective left `R`-module (and every finitely generated module injecting into a projective module) is free, and deduces `StrongRankCondition R` whenever `R` has `InvariantBasisNumber R`.

**Main definitions**

- `Submodule.FG.basisPiOfIsBezout`: chosen `Fin r`-basis (with `r ≤ m`) for any finitely generated submodule of `Fin m → R` over `[Ring R] [NoZeroDivisors R] [IsBezout R]`.
- `Submodule.FG.basisOfIsBezout`: chosen finite `Fin r`-basis of a finitely generated submodule of an arbitrary-rank free left `R`-module.
- `Module.basisOfFiniteOfIsTorsionFreeOfIsBezout`: chosen `Fin n`-basis of a finitely generated torsion-free module over a commutative Bézout integral domain.

**Main results**

- `Submodule.FG.exists_fin_basis_pi_of_isBezout`, `Submodule.FG.basisPiOfIsBezout_def`, `Submodule.FG.basisPiOfIsBezout_fst_le`, `Submodule.FG.basisPiOfIsBezout_bot`: finite `Fin r`-basis with `r ≤ m` for any finitely generated submodule of `Fin m → R`.
- `Submodule.FG.exists_fin_basis_of_basis_of_isBezout`, `Submodule.FG.exists_fin_basis_of_isBezout`, `Submodule.FG.basisOfIsBezout_def`, `Submodule.FG.basisOfIsBezout_bot`, `Submodule.FG.free_of_isBezout`: finite basis and freeness for finitely generated submodules of arbitrary-rank free left `R`-modules.
- `Submodule.FG.exists_fin_basis_of_projective_of_isBezout`, `Submodule.FG.free_of_projective_of_isBezout`, `Module.Free.exists_fin_basis_of_finite_of_projective_of_isBezout`, `Module.Free.of_finite_of_projective_of_isBezout`, `Module.free_iff_projective_of_isBezout`, `Module.Free.of_injective_of_finite_of_projective_of_isBezout`: freeness of finitely generated submodules of projective modules, of finitely generated projective modules, and of finitely generated modules injecting into projective modules over noncommutative left Bézout domains.
- `IsBezout.strongRankCondition`: `[Ring R] [NoZeroDivisors R] [IsBezout R] [InvariantBasisNumber R]` implies `StrongRankCondition R`.
- `Module.exists_fin_basis_of_finite_of_isTorsionFree_of_isBezout`, `Module.basisOfFiniteOfIsTorsionFreeOfIsBezout_def`, `Module.basisOfFiniteOfIsTorsionFreeOfIsBezout_subsingleton`, `Module.free_of_finite_of_isTorsionFree_of_isBezout`: Kaplansky--Bourbaki freeness of finitely generated torsion-free modules over commutative Bézout domains.
- `Module.finite_bezout_tfae`, `Module.free_iff_isTorsionFree_of_isBezout`, `Module.projective_iff_isTorsionFree_of_isBezout`, `Module.free_iff_exists_injective_pi_of_isBezout`: 4-way `List.TFAE` and pairwise equivalences among freeness, projectivity, torsion-freeness, and linear injection into `Fin n → R`.
- `Submodule.isSaturated_tfae_of_finite_quotient_of_isBezout`, `Submodule.isSaturated_iff_free_quotient_of_isBezout`, `Submodule.isSaturated_iff_exists_isCompl_of_isBezout`, `Module.free_quotient_iff_exists_isCompl_of_isBezout`: splitting characterization of saturated submodules with finitely generated quotients over commutative Bézout domains.
- `Rat.isTorsionFree_and_not_finite_and_not_free_and_not_projective_int`: necessity of finite generation witnessed by `ℚ` over `ℤ`.
- `Polynomial.fg_span_two_X_int`, `Polynomial.finite_span_two_X_int`, `Polynomial.isTorsionFree_span_two_X_int`, `Polynomial.not_projective_span_two_X_int`, `Polynomial.not_free_span_two_X_int`, `Polynomial.not_isBezout_and_finite_isTorsionFree_not_projective_not_free_span_two_X_int`, `Int.exists_fg_submodule_free_and_isSaturated_isCompl_fin_two`: necessity of the Bézout hypothesis witnessed by `Ideal.span {2, X}` over `Polynomial ℤ` and positive witnesses over `ℤ`.

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Kaplansky 1949](https://doi.org/10.1090/s0002-9947-1949-0031470-3), *Elementary Divisors and Modules*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic algebra. Groups, rings and fields*


### Cohn–Lam Rank Hierarchy, Noetherian & Ore Criteria, and Column-Finite Shift Failures

`PaperLib.LinearAlgebra.FreeModule.CohnRankHierarchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FreeModule/CohnRankHierarchy.lean) · 35 public theorems · 9 definitions · 578 lines

Formalizes the Cohn–Lam rank invariance hierarchy for semirings and rings under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Hierarchy and Criteria**: `HasStrongRankCondition`, `HasUnboundedGeneratingNumber`, `SRC → UGN ↔ RC → IBN` and `StablyFinite → RC → IBN` (`[Nontrivial R]`), the zero-ring `PUnit` sharpness witness, `HasStrongRankCondition` for nontrivial left Noetherian rings and left Ore domains, and ring-homomorphism/quotient inheritance.
2. **Column-Finite Endomorphisms**: `ColFiniteMatrix K` (`Module.End K (ℕ →₀ K) ≃+* ColFiniteMatrix K`) and one-sided shift/retract failures across all six rank/finiteness levels.

**Public declarations** (extracted from source; the module docstring lists none)

`HasStrongRankCondition`, `hasStrongRankCondition_def`, `hasStrongRankCondition_iff`, `HasUnboundedGeneratingNumber`, `hasUnboundedGeneratingNumber_def`, `hasUnboundedGeneratingNumber_iff_forall_not_surjective_succ`, `hasUnboundedGeneratingNumber_iff_rankCondition`, `hasUnboundedGeneratingNumber_iff_exists_finset_span_ne_top`, `hasUnboundedGeneratingNumber_of_hasStrongRankCondition`, `rankCondition_of_hasUnboundedGeneratingNumber`, `invariantBasisNumber_of_rankCondition_prop`, `strongRank_imp_ugn_imp_rankCond_imp_ibn`, `nontrivial_of_rankCondition`, `nontrivial_of_hasUnboundedGeneratingNumber`, `nontrivial_of_hasStrongRankCondition`, `stablyFinite_imp_rankCondition_imp_ibn`, `isStablyFiniteRing_punit_and_not_rankCondition`, `noetherianRing_hasStrongRankCondition`, `oreDomain_hasStrongRankCondition`, `rankCondition_of_ringHom`, `invariantBasisNumber_of_ringHom`, `hasUnboundedGeneratingNumber_of_ringHom`, `hasStrongRankCondition_of_surjective_noetherian`, `hasStrongRankCondition_quotient_noetherian`, `ColFiniteMatrix`, `ColFiniteMatrix.entry`, `colFiniteMatrix_entry_def`, `colFiniteMatrix_one_apply`, `colFiniteMatrix_mul_col`, `endNatFinsuppRingEquivColFiniteMatrix`, `endShiftUp`, `endShiftDown`, `endShiftUp_def`, `endShiftDown_def`, `endShiftUp_single`, `endShiftDown_single_zero`, `endShiftDown_single_succ`, `endShiftDown_mul_endShiftUp`, `endShiftUp_mul_endShiftDown_ne_one`, `colShiftUp` …

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Cohn 2006](https://doi.org/10.1017/cbo9780511542794), *Free Ideal Rings and Localization in General Rings*; [Cohn 1966](https://doi.org/10.1016/0040-9383(66)90006-1), *Some remarks on the invariant basis property*; [Orzech 1971](https://doi.org/10.1080/00029890.1971.11992759), *Onto endomorphisms are isomorphisms*; [Leavitt 1957](https://doi.org/10.1090/s0002-9939-1957-0083986-1), *Modules without Invariant Basis Number*


### Well-Ordered Filtrations, Transfinite Basis Assembly, and Saturated Flag Bases

`PaperLib.LinearAlgebra.FreeModule.Filtration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FreeModule/Filtration.lean) · 63 public theorems · 11 definitions · 946 lines

Extending `TauCeti.LinearAlgebra.FreeModule.Filtration` (`Module.Free.of_filtration`), `TauCeti.LinearAlgebra.ExtensionBasis` (`TauCeti.extensionBasis`), and `PaperLib.LinearAlgebra.Submodule.Saturation` (`Submodule.IsSaturated`), this module develops transfinite filtration splittings over arbitrary associative unital rings and simultaneous adapted flag bases for saturated submodules over principal ideal domains:

1. **Transfinite predecessor submodules and graded pieces**: `Submodule.filtrationPred F i = ⨆ j < i, F j`, `Submodule.filtrationGraded F i = F i ⧸ (filtrationPred F i).submoduleOf (F i)`, and `Submodule.filtrationGradedMkQ`.
2. **Transfinite filtration splitting, `Sigma`-basis assembly, and well-ordering sharpness**: injectivity over any linear order, direct-sum isomorphism `Submodule.filtrationDirectSumEquiv` with support characterizations, transfinite projectivity and freeness, `Sigma`-basis assembly `Submodule.filtrationSigmaBasis` with span recovery and cardinal rank additivity, `ℕ ×ₗ ℕ` specialization, and the `ℕᵒᵈ` obstruction on `ZMod 2`.
3. **Saturated submodules and simultaneous adapted flag bases over PIDs**: five-way `List.TFAE` (`Submodule.isSaturated_pid_tfae`), `iff` bridges, simultaneous adapted flag basis theorem (`Submodule.exists_adapted_basis_of_saturated_flag`), and `ℤ × ℤ` witnesses.

**Main declarations**

- `Submodule.filtrationPred`, `Submodule.filtrationGraded`, `Submodule.filtrationGradedMkQ`: strictly preceding submodule, transfinite graded piece, and canonical quotient projection.
- `Submodule.filtrationDirectSumToModule`, `Submodule.filtrationDirectSumToModule_injective`, `Submodule.filtrationDirectSumEquiv`, `Submodule.mem_filtration_iff_filtrationDirectSumEquiv_symm`, `Submodule.mem_filtrationPred_iff_filtrationDirectSumEquiv_symm`: direct-sum assembly map, injectivity, well-ordered `R`-linear isomorphism, and stagewise support characterizations.
- `Module.Projective.of_wellFoundedLT_filtration`, `Module.Free.of_wellFoundedLT_filtration`, `Module.Free.of_prodLex_nat_filtration`: transfinite projectivity, freeness, and `ℕ ×ₗ ℕ` bi-filtrations.
- `Submodule.filtrationSigmaBasis`, `Submodule.filtration_eq_span_filtrationSigmaBasis`, `Submodule.filtrationPred_eq_span_filtrationSigmaBasis`, `Submodule.lift_rank_eq_sum_filtrationGraded`, `Submodule.rank_eq_sum_filtrationGraded`: global `Sigma`-basis assembly, stagewise span recovery, and cardinal rank additivity.
- `Submodule.natOrderDualZModTwoFiltration`, `Submodule.not_free_zmod_two_int`, `Submodule.natOrderDualZModTwoFiltration_obstruction`, `Submodule.prodLexFinsuppIntFiltration`: non-well-foundedness obstruction on `ℕᵒᵈ` and `ZMod 2`, plus a `ℕ ×ₗ ℕ` witness.
- `Submodule.isSaturated_pid_tfae`, `Submodule.isSaturated_iff_free_quotient`, `Submodule.isSaturated_iff_forall_basis_extend`, `Submodule.exists_adapted_basis_of_saturated_flag`: five-way PID saturation characterization, `iff` bridges, simultaneous adapted flag basis theorem, and `ℤ × ℤ` witnesses.

**Sources**: [Eklof & Mekler 2002](https://doi.org/10.1016/s0924-6509(02)x8001-5), *Almost Free Modules - Set-theoretic Methods*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; Bourbaki 1990, *Algebra. II. Chapters 4--7*


### Infinite-Index Coordinate Retractions, Conical Closures, and Noetherian Prefix Spans

`PaperLib.LinearAlgebra.FreeModule.Finsupp.LinearCombination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FreeModule/Finsupp/LinearCombination.lean) · 23 public theorems · 1 definitions · 583 lines

This module develops infinite-index coordinate retractions, direct-summand splittings, exact characterizations of additive submonoid and subsemigroup closures, infinite-index scalar-cast compatibility, and exact prefix-span characterizations of Noetherian modules. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Finsupp.retractionSplitEquiv`: over a ring `R`, a coordinate retraction `φ : M →ₗ[R] (ι →₀ R)` sending each `x i` to `Finsupp.single i 1` induces an explicit linear equivalence `M ≃ₗ[R] (ι →₀ R) × LinearMap.ker φ`.

**Main results**

- `PaperLib.Finsupp.comp_finsuppLinearCombination_eq_id`, `PaperLib.Finsupp.leftInverse_finsuppLinearCombination`, `PaperLib.Finsupp.surjective_of_forall_apply_eq_single`: a linear map `φ : M →ₗ[R] (ι →₀ R)` sending each `x i` to `Finsupp.single i 1` satisfies `φ ∘ₗ Finsupp.linearCombination R x = LinearMap.id`, is a left inverse of `Finsupp.linearCombination R x`, and is therefore surjective.
- `PaperLib.LinearIndependent.of_exists_linearMap_single`: over any semiring `R`, existence of a coordinate retraction `φ : M →ₗ[R] (ι →₀ R)` with `∀ i, φ (x i) = Finsupp.single i 1` implies `LinearIndependent R x`.
- `PaperLib.Finsupp.isCompl_span_range_ker_of_forall_eq_single`, `PaperLib.Finsupp.isCompl_ker_span_range_of_forall_eq_single`: over a ring `R`, a coordinate retraction `φ : M →ₗ[R] (ι →₀ R)` splits `M` into the direct sum of `Submodule.span R (Set.range x)` and `LinearMap.ker φ`.
- `PaperLib.linearIndependent_iff_exists_finsupp_retraction`: over a division ring `K`, `LinearIndependent K x` holds if and only if there exists `φ : V →ₗ[K] (ι →₀ K)` sending each `x i` to `Finsupp.single i 1`.
- `PaperLib.linearIndependent_int_const_two`, `PaperLib.not_exists_int_linearMap_two_eq_single`: sharpness over `ℤ` showing that `fun _ : Unit ↦ (2 : ℤ)` is `ℤ`-linearly independent yet admits no `ℤ`-linear coordinate retraction onto `Unit →₀ ℤ`.
- `PaperLib.AddSubmonoid.mem_closure_range_iff_exists_finsupp_nat`, `PaperLib.AddSubmonoid.mem_closure_range_iff_exists_nonneg_linearCombination`, `PaperLib.AddSubsemigroup.mem_closure_range_iff_exists_nonneg_ne_zero_linearCombination`: exact characterizations of `AddSubmonoid.closure (Set.range v)` and `AddSubsemigroup.closure (Set.range v)` via finitely supported nonnegative combinations.
- `PaperLib.Finsupp.linearCombination_mapRange_natCast`, `PaperLib.Finsupp.linearCombination_mapRange_intCast`: additive homomorphisms commute with `Finsupp.linearCombination` under `Nat.cast` and `Int.cast` on coefficients.
- `PaperLib.isNoetherian_iff_forall_exists_sum_smul_eq`, `PaperLib.isNoetherian_iff_forall_exists_supported_Iio_linearCombination`, `PaperLib.not_exists_sum_smul_eq_finsupp_single_nat_int`, `PaperLib.not_isNoetherian_int_finsupp_nat`: a module `M` over a semiring `R` is Noetherian if and only if every sequence `v : ℕ → M` has a term expressible as an `R`-linear combination of strictly earlier terms, together with non-Noetherian witnesses over `ℤ`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Permutation Endomorphisms, Matrix Coefficients, Diagonal Algebras, and Product Densities

`PaperLib.LinearAlgebra.FreeModule.Finsupp.ProductDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FreeModule/Finsupp/ProductDensity.lean) · 54 public theorems · 7 definitions · 705 lines

This module develops the operator algebra of coordinate permutations, semilinear matrix coefficients, diagonal endomorphisms, and tensor-power product densities on finitely supported function spaces. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Equiv.Perm.lmapDomainEndHom`, `PaperLib.Equiv.Perm.lmapDomainUnitsHom`: permutation representations on `α →₀ M` into `Module.End R (α →₀ M)` and its unit group.
- `PaperLib.LinearMap.finsuppMatrixCoeff`: `(i, j)` matrix entry `f (Finsupp.single i 1) j` of a semilinear map between free finitely supported modules.
- `PaperLib.Finsupp.diagonalEnd`, `PaperLib.Finsupp.diagonalEndAlgHom`: diagonal endomorphisms of `α →₀ M` and the embedding `(α → R) →ₐ[R] Module.End R (α →₀ M)`.
- `PaperLib.productDensityMonoidHom`, `PaperLib.productDensityUnits`: multiplicative monoid homomorphism into `Module.End R ((Fin n → ι) →₀ R)` and explicit unit constructor in `(Module.End R ((Fin n → ι) →₀ R))ˣ` via `TauCeti.productDensity`.

**Main results**

- `PaperLib.Equiv.Perm.lmapDomainEndHom_injective`, `PaperLib.Equiv.Perm.val_lmapDomainUnitsHom_zpow`: faithfulness for nontrivial `M` and integer-power action of permutation representations.
- `PaperLib.LinearMap.finsuppMatrixCoeff_apply`, `PaperLib.LinearMap.apply_apply_eq_finsuppSum_finsuppMatrixCoeff`, `PaperLib.LinearMap.ext_finsuppMatrixCoeff_iff`, `PaperLib.LinearMap.finsuppMatrixCoeff_comp`, `PaperLib.LinearMap.finsuppMatrixCoeff_comp_fintype`: evaluation, coordinate expansion, extensionality, and semilinear matrix-coefficient composition.
- `PaperLib.Finsupp.isUnit_diagonalEnd_iff`, `PaperLib.Finsupp.trace_diagonalEnd`, `PaperLib.LinearMap.finsuppMatrixCoeff_diagonalEnd_same`: unit criterion, trace, and diagonal matrix coefficients.
- `PaperLib.productDensity_eq_diagonalEnd`, `PaperLib.productDensity_pow`, `PaperLib.commute_productDensity`, `PaperLib.productDensity_zero_length`, `PaperLib.isUnit_productDensity_iff`: multiplicative structure and sharp invertibility for `0 < n`.
- `PaperLib.commute_productDensity_lmapDomain_comp_perm`, `PaperLib.domLCongr_arrowCongr_symm_conj_productDensity`, `PaperLib.domLCongr_arrowCongr_conj_productDensity_comp`, `PaperLib.trace_productDensity`: position-permutation equivariance, alphabet covariance, and tensor-power trace factorization.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Reduced Free Modules: Universal Equivalences, Augmentation Splitting, Bases, and Smash Products

`PaperLib.LinearAlgebra.FreeModule.Finsupp.ReducedFree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FreeModule/Finsupp/ReducedFree.lean) · 40 public theorems · 10 definitions · 625 lines

This module develops the structural linear algebra of `TauCeti.ReducedFreeModule` on a pointed type $(\alpha, a)$ over a ring $R$, establishing its universal pointed-map equivalence, canonical augmentation splitting, punctured free basis, pointed equivalences, disjoint-basepoint `Option` realization, wedge-sum decomposition, and smash-product tensor isomorphism.

**Main definitions**

- `PaperLib.ReducedFreeModule.liftLinearEquiv`: $S$-linear equivalence between $\ker(\mathrm{proj}_a : (\alpha \to M) \to_S M)$ and `ReducedFreeModule R a →ₗ[R] M`.
- `PaperLib.ReducedFreeModule.sectionMap`, `PaperLib.ReducedFreeModule.finsuppProdEquiv`: canonical $R$-linear section (`mk R x ↦ δ_x - δ_a`) onto the augmentation kernel and splitting $(\alpha \to_0 R) \simeq_R \mathrm{ReducedFreeModule}(R, a) \times R$.
- `PaperLib.ReducedFreeModule.equivFinsuppNe`, `PaperLib.ReducedFreeModule.basisNe`: punctured coordinate equivalence with $(\{x : \alpha \mid x \ne a\} \to_0 R)$ and free $R$-basis.
- `PaperLib.ReducedFreeModule.congr`, `PaperLib.ReducedFreeModule.optionNoneEquiv`, `PaperLib.ReducedFreeModule.wedgeProdEquiv`: pointed-equivalence functoriality, choice-free disjoint-basepoint equivalence on $(\mathrm{Option}\,\alpha, \mathrm{none})$, and wedge-sum coproduct equivalence.
- `PaperLib.ReducedFreeModule.smashOption`, `PaperLib.ReducedFreeModule.smashOptionTensorEquiv`: smash product of pointed `Option` types and tensor equivalence over a commutative ring $R$.

**Main results**

- `PaperLib.ReducedFreeModule.liftLinearEquiv_apply`, `PaperLib.ReducedFreeModule.liftLinearEquiv_apply_mk`, `PaperLib.ReducedFreeModule.liftLinearEquiv_symm_apply_coe`: universal lifting equivalence API.
- `PaperLib.ReducedFreeModule.mk_def`, `PaperLib.ReducedFreeModule.quotient_mk_single`, `PaperLib.ReducedFreeModule.sectionMap_mk`, `PaperLib.ReducedFreeModule.mkQ_comp_sectionMap`, `PaperLib.ReducedFreeModule.quotient_mk_sectionMap`, `PaperLib.ReducedFreeModule.sectionMap_injective`, `PaperLib.ReducedFreeModule.linearCombination_one_sectionMap`, `PaperLib.ReducedFreeModule.range_sectionMap`, `PaperLib.ReducedFreeModule.finsuppProdEquiv_apply_fst`, `PaperLib.ReducedFreeModule.finsuppProdEquiv_apply_snd`, `PaperLib.ReducedFreeModule.finsuppProdEquiv_single`, `PaperLib.ReducedFreeModule.finsuppProdEquiv_symm_apply`: canonical augmentation splitting and section properties.
- `PaperLib.ReducedFreeModule.equivFinsuppNe_mk_of_ne`, `PaperLib.ReducedFreeModule.equivFinsuppNe_symm_single`, `PaperLib.ReducedFreeModule.basisNe_apply`, `PaperLib.ReducedFreeModule.basisNe_repr`, `PaperLib.ReducedFreeModule.linearIndependent_mk_ne`, `PaperLib.ReducedFreeModule.instModuleFree`, `PaperLib.ReducedFreeModule.instSubsingleton`, `PaperLib.ReducedFreeModule.nontrivial_iff`: punctured free basis, freeness, subsingleton criterion, and nontriviality characterization.
- `PaperLib.ReducedFreeModule.congr_mk`, `PaperLib.ReducedFreeModule.congr_toLinearMap`, `PaperLib.ReducedFreeModule.congr_symm`, `PaperLib.ReducedFreeModule.congr_refl`, `PaperLib.ReducedFreeModule.congr_trans`, `PaperLib.ReducedFreeModule.optionNoneEquiv_mk_some`, `PaperLib.ReducedFreeModule.optionNoneEquiv_symm_single`, `PaperLib.ReducedFreeModule.wedgeProdEquiv_toLinearMap`, `PaperLib.ReducedFreeModule.wedgeProdEquiv_symm_toLinearMap`, `PaperLib.ReducedFreeModule.wedgeProdEquiv_apply`, `PaperLib.ReducedFreeModule.wedgeProdEquiv_symm_mk_left`, `PaperLib.ReducedFreeModule.wedgeProdEquiv_symm_mk_right`: pointed equivalences, disjoint basepoint, and wedge-sum coproduct characterizations.
- `PaperLib.ReducedFreeModule.smashOption_some_some`, `PaperLib.ReducedFreeModule.smashOption_none_left`, `PaperLib.ReducedFreeModule.smashOption_none_right`, `PaperLib.ReducedFreeModule.smashOptionTensorEquiv_toLinearMap`, `PaperLib.ReducedFreeModule.smashOptionTensorEquiv_symm_toLinearMap`, `PaperLib.ReducedFreeModule.smashOptionTensorEquiv_tmul_mk`, `PaperLib.ReducedFreeModule.smashOptionTensorEquiv_symm_mk_some`: smash-product tensor isomorphism identities.

**Sources**: [Hatcher 2001](https://openalex.org/W3040586665), *Algebraic Topology*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Supported Submodules, Predicate Filtering, and Finite Coordinate Stages

`PaperLib.LinearAlgebra.FreeModule.Finsupp.Supported` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FreeModule/Finsupp/Supported.lean) · 39 public theorems · 4 definitions · 503 lines

This module develops the structural linear algebra of the supported submodules `Finsupp.supported M R s` inside `α →₀ M` over a semiring `R`. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Finsupp.supportedComplProdEquiv`: canonical `R`-linear decomposition `(α →₀ M) ≃ₗ[R] supported M R s × supported M R sᶜ`.
- `PaperLib.Finsupp.lcoordinateInclusion`, `PaperLib.Finsupp.coordinateProjection`, `PaperLib.Finsupp.lcoordinateEquivSupported`: module-valued finite coordinate inclusions, prefix projections, and stage equivalences.

**Main results**

- `PaperLib.Finsupp.filterSupported_true`, `PaperLib.Finsupp.filterSupported_false`, `PaperLib.Finsupp.filterSupported_eq_inclusion`, `PaperLib.Finsupp.filterSupported_comp`, `PaperLib.Finsupp.filterSupported_idem`, `PaperLib.Finsupp.isIdempotentElem_filterSupported`: functorial and idempotent laws of relative predicate filtering.
- `PaperLib.Finsupp.ker_restrictDom`, `PaperLib.Finsupp.isCompl_supported_compl`, `PaperLib.Finsupp.isCompl_supported_supported_iff`: kernel of `restrictDom` and complementary supported submodules.
- `PaperLib.Finsupp.coordinateProjection_comp_lcoordinateInclusion`, `PaperLib.Finsupp.range_lcoordinateInclusion`, `PaperLib.Finsupp.ker_coordinateProjection`, `PaperLib.Finsupp.lcoordinateInclusion_coordinateProjection_comp`, `PaperLib.Finsupp.iSup_supported_Iio`, `PaperLib.Finsupp.iSup_range_lcoordinateInclusion`, `PaperLib.Finsupp.iSup_range_coordinateInclusion`: split exactness, truncation semigroup law, and stage exhaustion.
- `PaperLib.Submodule.fg_iff_exists_le_supported_Iio`, `PaperLib.Submodule.fg_supported_int_Iio_two`, `PaperLib.Submodule.not_fg_top_finsupp_nat_int`: over a left Noetherian ring `R` and finitely generated left `R`-module `M`, a submodule of `ℕ →₀ M` is finitely generated if and only if it is supported on `{0, ..., n - 1}` for some `n : ℕ`, with positive and negative witnesses over `ℤ`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Invariant Basis Number, Rank Conditions, and Cuntz–Leavitt Decompositions

`PaperLib.LinearAlgebra.FreeModule.InvariantBasisNumber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FreeModule/InvariantBasisNumber.lean) · 62 public theorems · 9 definitions · 971 lines

Over an associative unital semiring $R$, Cohn's hierarchy separates `StrongRankCondition R`, `RankCondition R`, `InvariantBasisNumber R`, and `Nontrivial R`. This module develops arbitrary cardinal rank invariance and noncommutative separations across Cohn's hierarchy, proved unconditionally under standard Lean axioms:

1. **Arbitrary-cardinal isomorphism invariance, epimorphic bounds, and cancellation**: under `[InvariantBasisNumber R]` alone, isomorphism of free left `R`-modules of arbitrary rank is equivalent to equality of basis cardinalities, short exact sequences of free modules over rings satisfy `#ιM = #ιK + #ιQ`, and finitely generated free summands cancel (contrasted with countable absorption over `ℤ`); under `[RankCondition R]` alone, existence of a surjective linear map `(ι →₀ R) →ₗ[R] (κ →₀ R)` is unconditionally equivalent to `#κ ≤ #ι`.
2. **Suffix-free word codes and free monoid algebra separation**: for `x₀ ≠ x₁` in `X`, `PaperLib.FreeMonoid.suffixCode x₀ x₁ n = of x₁ * of x₀ ^ n` yields an injective left `R`-linear embedding `PaperLib.MonoidAlgebra.freeMonoidInfiniteEmbed` of `ℕ →₀ R` into `R = MonoidAlgebra k (FreeMonoid X)`, showing that when `[RankCondition k]` and `[Nontrivial X]`, `R` satisfies `RankCondition` and `InvariantBasisNumber` yet fails `StrongRankCondition`.
3. **Cuntz–Leavitt families and countable endomorphism collapse**: a Cuntz–Leavitt family `PaperLib.Semiring.IsLeavittFamily u v` induces `R ≃ₗ[R] (ι → R)` and rank collapse `R ≃ₗ[R] (Fin (1 + q * (Fintype.card ι - 1)) → R)`; realized by Euclidean modular shifts on `Module.End K (ℕ →₀ K)`, it collapses all positive finite free ranks while preserving `E^0 ≄ E^1` when `[Nontrivial K]`.

**Main definitions**

- `PaperLib.FreeMonoid.suffixCode`: the suffix-free word sequence `x₁ x₀^n` in `FreeMonoid X`.
- `PaperLib.MonoidAlgebra.freeMonoidInfiniteEmbed`, `PaperLib.MonoidAlgebra.freeMonoidFinEmbed`: left `R`-linear embeddings of `ℕ →₀ R` and `Fin m → R` into `R = MonoidAlgebra k (FreeMonoid X)`.
- `PaperLib.Semiring.IsLeavittFamily`, `PaperLib.Semiring.leavittToPi`, `PaperLib.Semiring.leavittFromPi`, `PaperLib.Semiring.IsLeavittFamily.linearEquivPi`: Cuntz–Leavitt families and the induced isomorphism `R ≃ₗ[R] (ι → R)`.
- `PaperLib.Module.modShiftIncl`, `PaperLib.Module.modShiftRetract`: Euclidean modular shift endomorphisms on `ℕ →₀ K`.

**Main results**

- `PaperLib.Finsupp.nonempty_linearEquiv_iff_lift_mk_eq`, `PaperLib.Finsupp.nonempty_linearEquiv_iff_mk_eq`, `PaperLib.Finsupp.nonempty_linearEquiv_iff_nonempty_equiv`, `PaperLib.Module.Basis.nonempty_linearEquiv_iff_lift_mk_eq`, `PaperLib.Module.Basis.nonempty_linearEquiv_iff_mk_eq`, `PaperLib.Module.Free.nonempty_linearEquiv_iff_lift_mk_chooseBasisIndex_eq`, `PaperLib.Module.Free.nonempty_linearEquiv_iff_mk_chooseBasisIndex_eq`: arbitrary-cardinal isomorphism classification of free modules under `[InvariantBasisNumber R]`.
- `PaperLib.Module.Basis.lift_mk_eq_add_of_exact`, `PaperLib.Module.Basis.mk_eq_add_of_exact`, `PaperLib.Module.Basis.card_eq_add_of_exact`, `PaperLib.Module.Free.nonempty_prod_linearEquiv_iff`, `PaperLib.Module.Free.nonempty_int_prod_nat_finsupp_linearEquiv_and_not_linearEquiv`: rank additivity on short exact sequences, finite-free cancellation, and countable absorption over `ℤ`.
- `PaperLib.Finsupp.exists_surjective_linearMap_iff_lift_mk_le`, `PaperLib.Finsupp.exists_surjective_linearMap_iff_mk_le`, `PaperLib.Module.Basis.exists_surjective_linearMap_iff_lift_mk_le`, `PaperLib.Module.Basis.exists_surjective_linearMap_iff_mk_le`, `PaperLib.Module.Free.exists_surjective_linearMap_iff_lift_mk_chooseBasisIndex_le`, `PaperLib.Module.Free.exists_surjective_linearMap_iff_mk_chooseBasisIndex_le`: unconditional cardinal criterion for surjective linear maps under `[RankCondition R]`.
- `PaperLib.FreeMonoid.mul_suffixCode_eq_iff`, `PaperLib.MonoidAlgebra.freeMonoidInfiniteEmbed_injective`, `PaperLib.MonoidAlgebra.rankCondition_freeMonoid`, `PaperLib.MonoidAlgebra.invariantBasisNumber_freeMonoid`, `PaperLib.MonoidAlgebra.not_strongRankCondition_freeMonoid`, `PaperLib.MonoidAlgebra.rankCondition_and_not_strongRankCondition_freeMonoid_rat_fin_two`: free monoid algebra separation between `RankCondition` and `StrongRankCondition`.
- `PaperLib.Semiring.IsLeavittFamily.nonempty_linearEquiv_fin_add_mul`, `PaperLib.Semiring.IsLeavittFamily.not_invariantBasisNumber`, `PaperLib.Semiring.IsLeavittFamily.not_rankCondition`, `PaperLib.Semiring.IsLeavittFamily.not_strongRankCondition`, `PaperLib.Semiring.not_exists_isLeavittFamily_fin_two_int`: Leavitt rank collapse and failure of invariant basis number.
- `PaperLib.Module.isLeavittFamily_modShift`, `PaperLib.Module.nonempty_fin_end_nat_finsupp_linearEquiv`, `PaperLib.Module.not_nonempty_fin_zero_linearEquiv_fin_one_end_nat_finsupp`, `PaperLib.Module.not_invariantBasisNumber_end_nat_finsupp`: modular shift realization on `Module.End K (ℕ →₀ K)`.

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic algebra. Groups, rings and fields*


### Strict Rank-Condition Separations and Kaplansky Direct-Finiteness of $\mathbb{C}[G]$

`PaperLib.LinearAlgebra.FreeModule.KaplanskyStablyFinite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FreeModule/KaplanskyStablyFinite.lean) · 45 public theorems · 18 definitions · 1,428 lines

Extends `CohnRankHierarchy` with strict non-reversibility separations in P. M. Cohn and T. Y. Lam's rank invariance hierarchy and Kaplansky's direct-finiteness theorem for complex group algebras:

1. **Polycyclic Algebras and Strict Separations**: `PolycyclicAlgebra k n`, proving `IBN ↛ RC` (`PolycyclicAlgebra ℚ 2`), `(StablyFinite ∧ RC) ↛ SRC` (`MonoidAlgebra ℚ (FreeMonoid (Fin 2))`), and `SRC ↛ StablyFinite` (`PolycyclicAlgebra ℚ 1`).
2. **Kaplansky Direct Finiteness of $\mathbb{C}[G]$**: `kaplanskyTrace`, `groupStar`, traciality, positivity, faithfulness, and `IsStablyFiniteRing (MonoidAlgebra ℂ G)` for finite, residually finite (`IsResiduallyFiniteGroup G`), and arbitrary groups, with witnesses $S_3$, $\mathbb{Z}$, $\mathbb{Z} \times \mathbb{Z}$, and $\mathrm{SL}_2(\mathbb{Z})$.

**Public declarations** (extracted from source; the module docstring lists none)

`PolycyclicAlgebra`, `cancelYX`, `mulWord`, `wordMul_assoc`, `polySingle`, `polySingle_toFinsupp`, `polySingle_zero`, `polySingle_add`, `polySingle_mul_polySingle`, `polyX`, `polyY`, `polyY_mul_polyX`, `polyTrace`, `polyTrace_zero`, `polyTrace_one`, `polyTrace_add`, `polyTrace_polySingle`, `polyTrace_mul_comm`, `invariantBasisNumber_polycyclicAlgebra`, `not_rankCondition_polycyclicAlgebra`, `polycyclicAlgebra_rat_two_ibn_and_not_rankCondition`, `isStablyFiniteRing_freeMonoidAlgebra`, `freeMonoidAlgebra_rat_fin_two_stablyFinite_rc_and_not_src`, `polycyclicAlgebra_one_src_and_not_stablyFinite`, `polycyclicAlgebra_rat_one_src_and_not_stablyFinite`, `kaplanskyTrace`, `kaplanskyTrace_def`, `kaplanskyTrace_apply`, `kaplanskyTrace_zero`, `kaplanskyTrace_one`, `kaplanskyTrace_single`, `kaplanskyTrace_add`, `kaplanskyTrace_smul`, `groupStar`, `groupStar_def`, `groupStar_single`, `groupStar_apply`, `groupStar_zero`, `groupStar_one`, `groupStar_add` …

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Kaplansky 1969](https://openalex.org/W1517393249), *Fields and Rings*; [Passman 1977](https://openalex.org/W1594873819), *The Algebraic Structure of Group Rings*; [Cohn 2006](https://doi.org/10.1017/cbo9780511542794), *Free Ideal Rings and Localization in General Rings*; [Cohn 1966](https://doi.org/10.1016/0040-9383(66)90006-1), *Some remarks on the invariant basis property*; [Leavitt 1957](https://doi.org/10.1090/s0002-9939-1957-0083986-1), *Modules without Invariant Basis Number*; [Montgomery 1969](https://doi.org/10.1090/s0002-9904-1969-12234-2), *Left and right inverses in group algebras*


### The Category of Modules with Endomorphism and Base Change

`PaperLib.LinearAlgebra.FreeModule.ModuleWithEndo.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FreeModule/ModuleWithEndo/Defs.lean) · 43 public theorems · 13 definitions · 467 lines

This module formalizes the category of modules equipped with a linear endomorphism over a commutative ring and its scalar extension functor along commutative algebras:

1. The category `ModuleWithEndo R` of pairs $(M, f_M)$ consisting of an $R$-module $M$ and an $R$-linear endomorphism $f_M : M \to_R M$, with intertwining $R$-linear maps as morphisms, kernel submodules (`kerSubmodule`), and the rank-one objects `zeroEndo` and `idEndo`.
2. Categorical isomorphisms in `ModuleWithEndo R` induced by intertwining linear equivalences (`isoOfLinearEquiv`, `isoToLinearEquiv`).
3. The base-change functor `baseChange S` along a commutative $R$-algebra $S$, pure-tensor extensionality (`baseChangeObj_linearMap_ext_iff`, `baseChangeObj_hom_ext`), and canonical isomorphisms for identity base change (`baseChangeSelfIso`) and rank-one scalar and zero endomorphisms (`baseChangeScalarEndoIso`, `baseChangeZeroEndoIso`).

**Main declarations**

- `ModuleWithEndo`, `ModuleWithEndo.Hom`, `ModuleWithEndo.instCategory`: category of $R$-modules equipped with an $R$-linear endomorphism.
- `ModuleWithEndo.zeroEndo`, `ModuleWithEndo.idEndo`, `ModuleWithEndo.kerSubmodule`: rank-one reference objects and kernel submodule.
- `ModuleWithEndo.isoOfLinearEquiv`, `ModuleWithEndo.isoToLinearEquiv`: correspondence between categorical isomorphisms and intertwining $R$-linear equivalences.
- `ModuleWithEndo.baseChangeObj`, `ModuleWithEndo.baseChangeMap`, `ModuleWithEndo.baseChange`, `ModuleWithEndo.baseChangeSelfIso`, `ModuleWithEndo.baseChangeScalarEndoIso`, `ModuleWithEndo.baseChangeZeroEndoIso`: base-change functor along a commutative $R$-algebra $S$ and canonical base-change isomorphisms.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Graded Modules with Endomorphism, Bounded Support, Evenness, and Semisimplicity

`PaperLib.LinearAlgebra.FreeModule.ModuleWithEndo.Graded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FreeModule/ModuleWithEndo/Graded.lean) · 63 public theorems · 15 definitions · 664 lines

This module formalizes $\mathbb{Z}$-graded modules equipped with degree-preserving linear endomorphisms over a commutative ring and over fields, together with cohomological support bounds, evenness, and degreewise semisimplicity:

1. The type `GradedModuleWithEndo R` of $\mathbb{Z}$-graded objects in `ModuleWithEndo R`, bounded cohomological support (`HasBoundedSupport`), the zero and constant graded objects (`zero`, `constObj`), single-degree concentrations (`single`), cohomological degree shifts (`shift`), scalar endomorphism twists (`twist`), the ungraded total direct sum (`totalObj`) with finite generation, bijectivity, and nontriviality characterizations, binary and indexed graded direct sums (`prodObj`, `piObj`), and the graded multiplicative Kronecker tensor product (`kroneckerTensorObj`).
2. Even-graded objects (`IsEvenGraded`), positive and negative nontrivial witnesses on single-degree concentrations (`isEvenGraded_single_zero`, `not_isEvenGraded_single_one_idEndo`), and preservation under binary and indexed graded direct sums, even shifts, scalar twists, and graded Kronecker tensor products.
3. Degreewise semisimple graded objects (`IsSemisimpleGraded`), characterization and nontrivial witnesses on single-degree concentrations (`isSemisimpleGraded_single_iff`, `isSemisimpleGraded_single_idEndo`, `not_isSemisimpleGraded_single_nilpotentTwoByTwo`), preservation under shifts, twists, and binary direct sums over commutative rings, equivalence with ungraded semisimplicity of `totalObj` over fields (`isSemisimpleGraded_iff_isSemisimple_totalObj`), and preservation under finite indexed graded direct sums and graded Kronecker tensor products over fields.

**Main definitions**

- `PaperLib.GradedModuleWithEndo`: $\mathbb{Z}$-graded modules with degree-preserving endomorphism.
- `PaperLib.GradedModuleWithEndo.HasBoundedSupport`: finiteness of the set of nontrivial degrees.
- `PaperLib.GradedModuleWithEndo.zero`, `PaperLib.GradedModuleWithEndo.constObj`, `PaperLib.GradedModuleWithEndo.single`, `PaperLib.GradedModuleWithEndo.shift`, `PaperLib.GradedModuleWithEndo.twist`, `PaperLib.GradedModuleWithEndo.totalObj`, `PaperLib.GradedModuleWithEndo.prodObj`, `PaperLib.GradedModuleWithEndo.piObj`, `PaperLib.GradedModuleWithEndo.DegSplitIdx`, `PaperLib.GradedModuleWithEndo.kroneckerTensorObj`: zero, constant, single-degree, shifted, twisted, total, direct-sum, and graded Kronecker tensor constructions.
- `PaperLib.GradedModuleWithEndo.IsEvenGraded`: vanishing of odd-degree components.
- `PaperLib.GradedModuleWithEndo.IsSemisimpleGraded`: degreewise semisimplicity.

**Main results**

- `PaperLib.GradedModuleWithEndo.HasBoundedSupport.totalObj_finite`, `PaperLib.GradedModuleWithEndo.hasBoundedSupport_of_finite_totalObj`, `PaperLib.GradedModuleWithEndo.bijective_totalObj_endo_iff`, `PaperLib.GradedModuleWithEndo.nontrivial_totalObj_iff`: finite-generation, bijectivity, and nontriviality criteria on `totalObj`.
- `PaperLib.GradedModuleWithEndo.HasBoundedSupport.kronecker_summands`, `PaperLib.GradedModuleWithEndo.HasBoundedSupport.kroneckerTensorObj`: bounded-support closure of the graded Kronecker tensor product.
- `PaperLib.GradedModuleWithEndo.isEvenGraded_single_zero`, `PaperLib.GradedModuleWithEndo.not_isEvenGraded_single_one_idEndo`, `PaperLib.GradedModuleWithEndo.IsEvenGraded.kroneckerTensorObj`: witnesses and monoidal closure for evenness.
- `PaperLib.GradedModuleWithEndo.isSemisimpleGraded_single_iff`, `PaperLib.GradedModuleWithEndo.isSemisimpleGraded_iff_isSemisimple_totalObj`, `PaperLib.GradedModuleWithEndo.IsSemisimpleGraded.piObj`, `PaperLib.GradedModuleWithEndo.IsSemisimpleGraded.kroneckerTensorObj`: degreewise semisimplicity characterizations, equivalence with total-space semisimplicity over fields, and closure under finite graded direct sums and graded Kronecker tensor products.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Invariant Submodules and Endomorphism-Shift Autoequivalences

`PaperLib.LinearAlgebra.FreeModule.ModuleWithEndo.InvariantSubmodule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FreeModule/ModuleWithEndo/InvariantSubmodule.lean) · 40 public theorems · 9 definitions · 421 lines

This module formalizes endomorphism-invariant submodules and additive scalar-shift autoequivalences on the category of modules with endomorphism over a commutative ring:

1. The invariant-submodule predicate `IsInvariantSubmodule`, bridges to `Submodule.map` and `Module.End.invtSubmodule` (`isInvariantSubmodule_iff_map_le`, `isInvariantSubmodule_iff_mem_invtSubmodule`), non-vacuity and non-tautology witnesses (`isInvariantSubmodule_bot`, `isInvariantSubmodule_top`, `isInvariantSubmodule_kerSubmodule`, `swapProdEndo`, `diagSubmodule`, `isInvariantSubmodule_diagSubmodule_swapProdEndo`, `diagSubmodule_ne_bot`, `diagSubmodule_ne_top`, `not_isInvariantSubmodule_ker_snd_swapProdEndo`), the restricted object `restrictToInvariantSubmodule`, and the canonical inclusion morphism `subtypeHom` with injectivity (`subtypeHom_hom_injective`).
2. Additive scalar-shift functors `shiftEndoFunctor c` sending $(M, f) \mapsto (M, f + c \cdot \mathrm{id}_M)$ and the induced categorical self-equivalence `shiftEndoEquiv c` with inverse `shiftEndoFunctor (-c)`.

**Main declarations**

- `ModuleWithEndo.IsInvariantSubmodule`, `ModuleWithEndo.isInvariantSubmodule_iff`, `ModuleWithEndo.isInvariantSubmodule_iff_map_le`, `ModuleWithEndo.isInvariantSubmodule_iff_mem_invtSubmodule`: invariance of a submodule under the distinguished endomorphism and bridges to `Submodule.map` and `Module.End.invtSubmodule`.
- `ModuleWithEndo.diagSubmodule`, `ModuleWithEndo.restrictToInvariantSubmodule`, `ModuleWithEndo.subtypeHom`: proper nonzero diagonal invariant submodule, restriction to an invariant submodule, and its canonical inclusion morphism.
- `ModuleWithEndo.shiftEndoObj`, `ModuleWithEndo.shiftEndoFunctor`, `ModuleWithEndo.shiftEndoEquiv`: additive scalar-shift functor and categorical autoequivalence on `ModuleWithEndo R`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Multiplicative Jordan–Chevalley Decomposition and Sharp Kronecker Semisimplicity

`PaperLib.LinearAlgebra.FreeModule.ModuleWithEndo.JordanChevalley` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FreeModule/ModuleWithEndo/JordanChevalley.lean) · 29 public theorems · 2 definitions · 783 lines

This module proves the multiplicative Jordan–Chevalley decomposition and coprime finite-order semisimplicity criterion over arbitrary fields, and deduces the sharp characteristic-independent Kronecker tensor, contragredient dual, internal-$\mathrm{Hom}$, and conjugation semisimplicity converses, all proved under standard Lean axioms:

1. Existence, polynomial subalgebra membership, and uniqueness of the multiplicative Jordan–Chevalley decomposition $f_X = S \circ U = U \circ S$ for any bijective split-spectrum object $X \in \mathrm{Mod}_K^{\mathrm{end}}$ (`exists_mulJordanChevalley_adjoin`, `exists_mulJordanChevalley`, `mulJordanChevalley_unique_semisimple`, `mulJordanChevalley_unique_unipotent`, `semisimpleMulPart`, `unipotentMulPart`), together with finite-order semisimplicity in coprime characteristic (`isSemisimple_of_pow_eq_id`, `isSemisimple_of_pow_eq_id_of_isAlgClosed`).
2. Sharp Kronecker tensor semisimplicity converses in arbitrary characteristic (`isSemisimple_left_of_isSemisimple_kroneckerTensorObj`, `isSemisimple_right_of_isSemisimple_kroneckerTensorObj`, `isSemisimple_kroneckerTensorObj_iff`, `isSemisimple_kroneckerTensorObj_iff_of_isAlgClosed`), paired with boundary sharpness witnesses when a factor is trivial or non-bijective (`isSemisimple_kroneckerTensorObj_unipotentJordanBlock_zero_two`, `isSemisimple_kroneckerTensorObj_zeroEndo_unipotentJordanBlock_two`).
3. Equivalence of split spectrum and semisimplicity between $X$ and its contragredient dual $X^*$ (`hasSplitSpectrum_dualInvObj_iff`, `isSemisimple_dualInvObj_iff`), and sharp internal-$\mathrm{Hom}$ and endomorphism-conjugation semisimplicity equivalences (`isSemisimple_internalHomObj_iff`, `isSemisimple_internalHomObj_iff_of_isAlgClosed`, `isSemisimple_endConjObj_iff`, `isSemisimple_endConjObj_iff_of_isAlgClosed`).

**Main definitions**

- `ModuleWithEndo.semisimpleMulPart`, `ModuleWithEndo.unipotentMulPart`: canonical semisimple and unipotent factors in the multiplicative Jordan–Chevalley decomposition of `X.endo`.

**Main results**

- `ModuleWithEndo.exists_mulJordanChevalley_adjoin`, `ModuleWithEndo.exists_mulJordanChevalley`, `ModuleWithEndo.mulJordanChevalley_unique_semisimple`, `ModuleWithEndo.mulJordanChevalley_unique_unipotent`: existence, polynomial subalgebra membership, and uniqueness of the multiplicative Jordan–Chevalley decomposition.
- `ModuleWithEndo.isSemisimple_of_pow_eq_id`, `ModuleWithEndo.isSemisimple_of_pow_eq_id_of_isAlgClosed`: finite-order semisimplicity when $(m : K) \ne 0$.
- `ModuleWithEndo.isSemisimple_left_of_isSemisimple_kroneckerTensorObj`, `ModuleWithEndo.isSemisimple_right_of_isSemisimple_kroneckerTensorObj`, `ModuleWithEndo.isSemisimple_kroneckerTensorObj_iff`, `ModuleWithEndo.isSemisimple_kroneckerTensorObj_iff_of_isAlgClosed`: sharp Kronecker tensor semisimplicity theorem in arbitrary characteristic, with boundary witnesses `ModuleWithEndo.isSemisimple_kroneckerTensorObj_unipotentJordanBlock_zero_two` and `ModuleWithEndo.isSemisimple_kroneckerTensorObj_zeroEndo_unipotentJordanBlock_two`.
- `ModuleWithEndo.hasSplitSpectrum_dualInvObj_iff`, `ModuleWithEndo.isSemisimple_dualInvObj_iff`, `ModuleWithEndo.isSemisimple_internalHomObj_iff`, `ModuleWithEndo.isSemisimple_internalHomObj_iff_of_isAlgClosed`, `ModuleWithEndo.isSemisimple_endConjObj_iff`, `ModuleWithEndo.isSemisimple_endConjObj_iff_of_isAlgClosed`: contragredient dual, internal-$\mathrm{Hom}$, and conjugation semisimplicity equivalences.

**Sources**: [Humphreys 1975](https://doi.org/10.1007/978-1-4684-9443-3), *Linear Algebraic Groups*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*


### Multiplicative Kronecker Tensor Products, Limits, Duals, and Unipotent Maps

`PaperLib.LinearAlgebra.FreeModule.ModuleWithEndo.Kronecker` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FreeModule/ModuleWithEndo/Kronecker.lean) · 92 public theorems · 23 definitions · 983 lines

This module constructs the multiplicative Kronecker tensor product on the category of modules with endomorphism over a commutative ring, together with invariant quotients, products, direct sums, contragredient duals, internal homomorphism and conjugation objects, unipotent endomorphisms, indecomposable objects, and standard unipotent Jordan blocks:

1. The multiplicative Kronecker tensor product `kroneckerTensorObj` equipping $M_X \otimes_R M_Y$ with $f_X \otimes f_Y$, functoriality on morphisms and isomorphisms (`kroneckerTensorHom`, `kroneckerTensorIso`), unitors, associator, and braiding (`kroneckerLeftUnitor`, `kroneckerRightUnitor`, `kroneckerAssociator`, `kroneckerBraiding`), and preservation of freeness, finite generation, and bijectivity.
2. Invariant quotients (`quotientObj`, `mkQHom`), binary and indexed products (`prodObj`, `piObj`), and indexed direct sums (`directSumObj`, `directSumComponentHom`, `directSumLinearEquivFinitePi`) with bounded-support finiteness and bijectivity criteria.
3. Contragredient duals (`dualInvObj`), internal homomorphism and conjugation objects (`internalHomObj`, `endConjObj`), contraction and double-evaluation isomorphisms (`dualTensorHomIso`, `evalDualInvIso`), unipotent endomorphisms (`IsUnipotentEndo`), indecomposable objects (`IsIndecomposable`), and rank-$n$ unipotent Jordan blocks (`nilpotentShift`, `unipotentJordanBlock`).

**Main declarations**

- `ModuleWithEndo.kroneckerTensorObj`, `ModuleWithEndo.kroneckerTensorHom`, `ModuleWithEndo.kroneckerTensorIso`, `ModuleWithEndo.kroneckerLeftUnitor`, `ModuleWithEndo.kroneckerRightUnitor`, `ModuleWithEndo.kroneckerAssociator`, `ModuleWithEndo.kroneckerBraiding`: multiplicative Kronecker tensor product and coherence isomorphisms.
- `ModuleWithEndo.quotientObj`, `ModuleWithEndo.mkQHom`, `ModuleWithEndo.prodObj`, `ModuleWithEndo.piObj`, `ModuleWithEndo.directSumObj`, `ModuleWithEndo.directSumComponentHom`, `ModuleWithEndo.directSumLinearEquivFinitePi`: invariant quotients, products, and direct sums.
- `ModuleWithEndo.dualInvObj`, `ModuleWithEndo.internalHomObj`, `ModuleWithEndo.endConjObj`, `ModuleWithEndo.dualTensorHomIso`, `ModuleWithEndo.evalDualInvIso`: contragredient dual, internal homomorphism, and conjugation objects with canonical isomorphisms.
- `ModuleWithEndo.IsUnipotentEndo`, `ModuleWithEndo.IsIndecomposable`, `ModuleWithEndo.nilpotentShift`, `ModuleWithEndo.unipotentJordanBlock`: unipotency, indecomposability, nilpotent upper shift, and rank-$n$ unipotent Jordan block.

**Sources**: [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### The Leibniz Derivation Monoidal Structure and Spectral Additivity

`PaperLib.LinearAlgebra.FreeModule.ModuleWithEndo.Monoidal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FreeModule/ModuleWithEndo/Monoidal.lean) · 51 public theorems · 13 definitions · 831 lines

This module formalizes the additive Leibniz derivation monoidal structure on modules equipped with a linear endomorphism and its spectral additivity properties:

1. The Leibniz derivation tensor product `PaperLib.ModuleWithEndo.tensorObj` equipping $M_X \otimes_R M_Y$ with $f_X \otimes \mathrm{id}_{M_Y} + \mathrm{id}_{M_X} \otimes f_Y$, preservation of freeness and finite generation (`PaperLib.ModuleWithEndo.tensorObj_free`, `PaperLib.ModuleWithEndo.tensorObj_finite`), tensor products of morphisms and isomorphisms (`PaperLib.ModuleWithEndo.tensorHom`, `PaperLib.ModuleWithEndo.whiskerLeft`, `PaperLib.ModuleWithEndo.whiskerRight`, `PaperLib.ModuleWithEndo.tensorObjIso`), and distributive compatibility with scalar extension (`PaperLib.ModuleWithEndo.baseChangeTensorIso`).
2. Non-vanishing of pure tensors of nonzero vectors (`PaperLib.ModuleWithEndo.tensorObj_tmul_ne_zero`), additivity of eigenvalues (`PaperLib.ModuleWithEndo.hasEigenvalue_tmul_of_hasEigenvalue`), and preservation of `HasSplitSpectrum` with exact additive eigenvalue characterization (`PaperLib.ModuleWithEndo.hasSplitSpectrum_tensorObj`, `PaperLib.ModuleWithEndo.exists_add_hasEigenvalue_of_hasEigenvalue_tensorObj`, `PaperLib.ModuleWithEndo.hasEigenvalue_tensorObj_iff`) via lexicographically ordered tensor product bases.
3. The `MonoidalCategory` structure on `ModuleWithEndo R` with monoidal unit `zeroEndo R`, compatibility with scalar rescaling (`PaperLib.ModuleWithEndo.rescaling_tensor_comm`), and non-monoidality of nonzero additive shifts (`PaperLib.ModuleWithEndo.not_nonempty_shiftEndoFunctor_tensorObj_iso`).
4. The full monoidal subcategory `PaperLib.FinModuleWithEndo` of finitely generated modules with endomorphism, together with its full and faithful forgetful functor `PaperLib.FinModuleWithEndo.forgetToModuleWithEndo`.

**Main definitions**

- `PaperLib.ModuleWithEndo.tensorObj`, `PaperLib.ModuleWithEndo.tensorHom`, `PaperLib.ModuleWithEndo.whiskerLeft`, `PaperLib.ModuleWithEndo.whiskerRight`, `PaperLib.ModuleWithEndo.tensorObjIso`, `PaperLib.ModuleWithEndo.baseChangeTensorIso`: Leibniz derivation tensor product of objects, morphisms, whiskerings, and isomorphisms, and distributive base-change isomorphism.
- `PaperLib.ModuleWithEndo.associator`, `PaperLib.ModuleWithEndo.leftUnitor`, `PaperLib.ModuleWithEndo.rightUnitor`, `PaperLib.ModuleWithEndo.instMonoidalCategoryStruct`, `PaperLib.ModuleWithEndo.instMonoidalCategory`: monoidal category structure on `ModuleWithEndo R`.
- `PaperLib.FinModuleWithEndo`, `PaperLib.FinModuleWithEndo.instCategory`, `PaperLib.FinModuleWithEndo.forgetToModuleWithEndo`, `PaperLib.FinModuleWithEndo.finZeroEndo`, `PaperLib.FinModuleWithEndo.finTensorObj`, `PaperLib.FinModuleWithEndo.instMonoidalCategoryStruct`, `PaperLib.FinModuleWithEndo.instMonoidalCategory`: full monoidal subcategory of finitely generated modules with endomorphism.

**Main results**

- `PaperLib.ModuleWithEndo.tensorObj_free`, `PaperLib.ModuleWithEndo.tensorObj_finite`, `PaperLib.ModuleWithEndo.tensorObj_endo_eq_zero`: permanence of freeness, finite generation, and vanishing endomorphisms under derivation tensor products.
- `PaperLib.ModuleWithEndo.tensorObj_tmul_ne_zero`, `PaperLib.ModuleWithEndo.hasEigenvalue_tmul_of_hasEigenvalue`, `PaperLib.ModuleWithEndo.hasSplitSpectrum_tensorObj`, `PaperLib.ModuleWithEndo.exists_add_hasEigenvalue_of_hasEigenvalue_tensorObj`, `PaperLib.ModuleWithEndo.hasEigenvalue_tensorObj_iff`: eigenvalue additivity and preservation of upper-triangular split spectrum under derivation tensor products.
- `PaperLib.ModuleWithEndo.rescaling_tensor_comm`, `PaperLib.ModuleWithEndo.not_nonempty_shiftEndoFunctor_tensorObj_iso`: scalar rescaling compatibility and non-monoidality of nonzero additive shifts.
- `PaperLib.FinModuleWithEndo.instFullForgetToModuleWithEndo`, `PaperLib.FinModuleWithEndo.instFaithfulForgetToModuleWithEndo`: fullness and faithfulness of the forgetful functor from finitely generated modules with endomorphism.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Multiplicative Split Spectrum and Semisimplicity Inheritance

`PaperLib.LinearAlgebra.FreeModule.ModuleWithEndo.Semisimplicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FreeModule/ModuleWithEndo/Semisimplicity.lean) · 28 public theorems · 0 definitions · 736 lines

This module establishes multiplicativity of eigenvalues and preservation of upper-triangular split spectrum under Kronecker tensor products, products, and bounded-support direct sums, together with the eigenspace-span characterization and inheritance properties of semisimplicity:

1. Over any commutative ring $R$, semisimplicity of endomorphisms on subsingleton modules, scalar multiples of the identity on free modules, binary products (`isSemisimple_prodObj`), and multiplicative Kronecker tensor products (`isSemisimple_kroneckerTensorObj`).
2. Over any field $K$, preservation of `HasSplitSpectrum` under intertwining linear equivalences, binary and finite products, bounded-support direct sums, and Kronecker tensor products (`hasSplitSpectrum_kroneckerTensorObj`), multiplicative factorization of Kronecker eigenvalues (`exists_mul_hasEigenvalue_of_hasEigenvalue_kroneckerTensorObj`), realization of upper-triangular diagonal entries as eigenvalues (`hasEigenvalue_diag_of_upperTriangular`), and automatic split spectrum over algebraically closed fields (`hasSplitSpectrum_of_isAlgClosed`).
3. Over any field $K$, equivalence between `IsSemisimple` and spanning of eigenspaces (`isSemisimple_iff_iSup_eigenspace_eq_top`), preservation of semisimplicity across surjective morphisms, invariant quotients, finite-dimensional invariant subspaces, arbitrary direct sums, finite products, and differences of commuting semisimple operators (`IsSemisimple.sub_of_commute`).

**Main declarations**

- `ModuleWithEndo.isSemisimple_prodObj`, `ModuleWithEndo.isSemisimple_kroneckerTensorObj`: preservation of `IsSemisimple` under binary products and Kronecker tensor products over a commutative ring.
- `ModuleWithEndo.hasSplitSpectrum_kroneckerTensorObj`, `ModuleWithEndo.exists_mul_hasEigenvalue_of_hasEigenvalue_kroneckerTensorObj`, `ModuleWithEndo.hasEigenvalue_diag_of_upperTriangular`, `ModuleWithEndo.hasSplitSpectrum_of_isAlgClosed`: spectral multiplicativity under Kronecker tensor products and upper-triangular split spectrum over fields.
- `ModuleWithEndo.isSemisimple_iff_iSup_eigenspace_eq_top`, `ModuleWithEndo.isSemisimple_of_surjective_hom`, `ModuleWithEndo.isSemisimple_quotientObj`, `ModuleWithEndo.isSemisimple_restrictToInvariantSubmodule`, `ModuleWithEndo.isSemisimple_directSumObj`, `ModuleWithEndo.isSemisimple_piObj`, `ModuleWithEndo.IsSemisimple.hasSplitSpectrum`, `ModuleWithEndo.IsSemisimple.sub_of_commute`: eigenspace-span characterization and inheritance of semisimplicity over fields.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*


### Eigenvalues, Semisimplicity, and Upper-Triangular Split Spectrum

`PaperLib.LinearAlgebra.FreeModule.ModuleWithEndo.SplitSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FreeModule/ModuleWithEndo/SplitSpectrum.lean) · 47 public theorems · 6 definitions · 608 lines

This module formalizes spectral notions for modules equipped with a linear endomorphism over a commutative ring and over fields:

1. Eigenvalues (`HasEigenvalue`), agreement with `Module.End.HasEigenvalue` and nonzero eigenspaces (`hasEigenvalue_iff_end_hasEigenvalue`, `hasEigenvalue_iff_eigenspace_ne_bot`), invariance under categorical isomorphisms and intertwining linear equivalences (`hasEigenvalue_iff_of_iso`, `hasEigenvalue_iff_of_linearEquiv`), scalar rescaling laws (`hasEigenvalue_neg_smul_iff`, `hasEigenvalue_inv_neg_smul_iff`), and non-degeneracy witnesses on `zeroEndo` and `idEndo`.
2. Semisimplicity (`IsSemisimple`) via eigenvector bases, eigenspace-span and module-theoretic semisimplicity bridges (`IsSemisimple.iSup_eigenspace_eq_top`, `IsSemisimple.endIsSemisimple`), invariance under intertwining equivalences and isomorphisms (`isSemisimple_iff_of_linearEquiv`, `isSemisimple_iff_of_iso`), vanishing of nilpotent semisimple endomorphisms over reduced rings (`eq_zero_of_isSemisimple_of_comp_self_eq_zero`), the rank-two non-scalar diagonal projection (`diagZeroOneFinTwo`, `isSemisimple_diagZeroOneFinTwo`), and the non-semisimple nilpotent Jordan block witness (`nilpotentTwoByTwo`, `not_isSemisimple_nilpotentTwoByTwo`).
3. Upper-triangular split-spectrum objects (`HasSplitSpectrum`) over a field $\overline{K}$ in a finite linearly ordered basis, realization of all eigenvalues among diagonal entries (`hasEigenvalue_imp_eq_diag_of_hasSplitSpectrum`), invariance under isomorphisms and scalar rescaling (`hasSplitSpectrum_iff_of_iso`, `hasSplitSpectrum_smul_endo`, `hasSplitSpectrum_baseChangeObj_smul_endo`), split spectrum of rank-one objects and rank-two diagonal and nilpotent Jordan block objects (`hasSplitSpectrum_diagZeroOneFinTwo`, `hasSplitSpectrum_nilpotentTwoByTwo`), and the rational quarter-turn rotation non-tautology witness (`quarterTurnRat`, `not_hasSplitSpectrum_quarterTurnRat`).

**Main declarations**

- `ModuleWithEndo.HasEigenvalue`, `ModuleWithEndo.hasEigenvalue_iff`, `ModuleWithEndo.hasEigenvalue_iff_end_hasEigenvalue`: eigenvalue predicate for linear endomorphisms and bridge to `Module.End.HasEigenvalue`.
- `ModuleWithEndo.IsSemisimple`, `ModuleWithEndo.isSemisimple_iff`, `ModuleWithEndo.IsSemisimple.endIsSemisimple`, `ModuleWithEndo.diagZeroOneFinTwo`, `ModuleWithEndo.nilpotentTwoByTwo`: semisimplicity via eigenvector bases, bridge to `Module.End.IsSemisimple`, and rank-two diagonal and nilpotent Jordan block models.
- `ModuleWithEndo.HasSplitSpectrum`, `ModuleWithEndo.hasSplitSpectrum_iff`, `ModuleWithEndo.quarterTurnRat`: upper-triangular split-spectrum predicate over fields and rational rotation witness.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Tate and Good Graded Modules with Endomorphism and Graded Kronecker Semisimplicity

`PaperLib.LinearAlgebra.FreeModule.ModuleWithEndo.Tate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FreeModule/ModuleWithEndo/Tate.lean) · 42 public theorems · 3 definitions · 709 lines

This module formalizes the graded Kronecker tensor semisimplicity converse and the theory of Tate, pure weight-zero Tate, and good $\mathbb{Z}$-graded modules equipped with degree-preserving linear endomorphisms over a field $K$ with nonzero Tate parameter $q \in K^\times$:

1. Sharp graded Kronecker tensor semisimplicity converses over arbitrary fields and over algebraically closed fields (`PaperLib.GradedModuleWithEndo.isSemisimpleGraded_kroneckerTensorObj_iff`, `PaperLib.GradedModuleWithEndo.isSemisimpleGraded_kroneckerTensorObj_iff_of_isAlgClosed`).
2. Tate graded objects (`PaperLib.GradedModuleWithEndo.IsTate`), automatic degreewise semisimplicity, and closure under degree shifts, binary and finite indexed graded direct sums, and bounded-support graded Kronecker tensor products (`PaperLib.GradedModuleWithEndo.IsTate.kroneckerTensorObj`).
3. Pure weight-zero Tate spectrum (`PaperLib.GradedModuleWithEndo.HasPureTateSpectrum`), automatic degreewise bijectivity of distinguished endomorphisms (`PaperLib.GradedModuleWithEndo.HasPureTateSpectrum.bijective_piece`), and closure under binary and finite indexed graded direct sums, even degree shifts paired with inverse Tate twists (`PaperLib.GradedModuleWithEndo.HasPureTateSpectrum.shift_two_mul_twist`), and bounded-support graded Kronecker tensor products (`PaperLib.GradedModuleWithEndo.HasPureTateSpectrum.kroneckerTensorObj`).
4. Good graded objects (`PaperLib.GradedModuleWithEndo.IsGoodGraded`), implications to bounded support, pure weight-zero Tate spectrum, evenness, Tate structure, and degreewise semisimplicity, the scalar-action characterization (`PaperLib.GradedModuleWithEndo.isGoodGraded_iff_scalar`), closure under direct sums, twisted even shifts, and graded Kronecker tensor products, the sharp good graded Kronecker converse (`PaperLib.GradedModuleWithEndo.isGoodGraded_kroneckerTensorObj_iff`), and non-vacuity and separation witnesses on single-degree concentrations of `ModuleWithEndo.idEndo K`, `ModuleWithEndo.diagZeroOneFinTwo K`, and `ModuleWithEndo.unipotentJordanBlock K 2`.

**Main definitions**

- `PaperLib.GradedModuleWithEndo.IsTate`: Tate $\mathbb{Z}$-graded objects with parameter $q \in K^\times$.
- `PaperLib.GradedModuleWithEndo.HasPureTateSpectrum`: pure weight-zero Tate spectrum in even degrees.
- `PaperLib.GradedModuleWithEndo.IsGoodGraded`: bounded, pure weight-zero Tate, degreewise semisimple $\mathbb{Z}$-graded objects.

**Main results**

- `PaperLib.GradedModuleWithEndo.isSemisimpleGraded_kroneckerTensorObj_iff`, `PaperLib.GradedModuleWithEndo.isSemisimpleGraded_kroneckerTensorObj_iff_of_isAlgClosed`: sharp graded Kronecker tensor semisimplicity theorem over arbitrary and algebraically closed fields.
- `PaperLib.GradedModuleWithEndo.IsTate.isSemisimpleGraded`, `PaperLib.GradedModuleWithEndo.IsTate.kroneckerTensorObj`: automatic degreewise semisimplicity and monoidal closure of Tate objects.
- `PaperLib.GradedModuleWithEndo.HasPureTateSpectrum.bijective_piece`, `PaperLib.GradedModuleWithEndo.HasPureTateSpectrum.shift_two_mul_twist`, `PaperLib.GradedModuleWithEndo.HasPureTateSpectrum.kroneckerTensorObj`: degreewise bijectivity, twisted even-shift invariance, and monoidal closure of pure weight-zero Tate spectra.
- `PaperLib.GradedModuleWithEndo.IsGoodGraded.isTate`, `PaperLib.GradedModuleWithEndo.isGoodGraded_iff_scalar`, `PaperLib.GradedModuleWithEndo.IsGoodGraded.kroneckerTensorObj`, `PaperLib.GradedModuleWithEndo.isGoodGraded_kroneckerTensorObj_iff`: Tate inclusion, scalar-action characterization, monoidal closure, and sharp graded Kronecker converse for good graded objects.

**Sources**: Beilinson, Bernstein, Deligne & Gabber 2018, *Analyse et topologie sur les espaces singuliers. I : Faisceaux pervers*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Unipotent Endomorphisms, Jordan Blocks, and Characteristic-2 Nilpotency Jump

`PaperLib.LinearAlgebra.FreeModule.ModuleWithEndo.Unipotent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FreeModule/ModuleWithEndo/Unipotent.lean) · 21 public theorems · 0 definitions · 490 lines

This module establishes the spectral, semisimplicity, indecomposability, and characteristic-$2$ versus characteristic-$\ne 2$ nilpotency-index properties of unipotent endomorphisms and standard unipotent Jordan blocks in the category of modules with endomorphism:

1. Over any commutative ring $R$, closure of `IsUnipotentEndo` under multiplicative Kronecker tensor products (`isUnipotentEndo_kroneckerTensorObj`), vanishing of nilpotent `IsSemisimple` endomorphisms and triviality of unipotent `IsSemisimple` endomorphisms over reduced rings (`eq_zero_of_isSemisimple_of_isNilpotent`, `eq_id_of_isSemisimple_of_isUnipotentEndo`), and torsion-freeness of unipotent endomorphisms of order invertible in $R$ (`eq_id_of_isUnipotentEndo_of_pow_eq_one`).
2. Explicit iterate formulas, nilpotency, unipotency, bijectivity, and semisimplicity criteria for the nilpotent upper shift `nilpotentShift` and the rank-$n$ unipotent Jordan block `unipotentJordanBlock`, together with characteristic-$2$ involutivity of $\mathcal{J}_2(R)$, the nilpotency-index drop of $\mathcal{J}_2(R) \otimes^{\mathrm{Kr}}_R \mathcal{J}_2(R)$ from $3$ to $2$ in characteristic $2$, and non-semisimplicity of $\mathcal{J}_2(R) \otimes^{\mathrm{Kr}}_R \mathcal{J}_2(R)$ over any nontrivial reduced ring.
3. Over any field $K$, characterization of simultaneously semisimple and unipotent maps (`isSemisimple_and_isUnipotentEndo_iff`), split spectrum (`hasSplitSpectrum_unipotentJordanBlock`), sharp semisimplicity (`isSemisimple_unipotentJordanBlock_iff`), and indecomposability (`isIndecomposable_unipotentJordanBlock`) of `unipotentJordanBlock K n`, paired with non-vacuity and non-tautology witnesses on `zeroEndo K` and `diagZeroOneFinTwo K`.

**Main declarations**

- `ModuleWithEndo.isUnipotentEndo_kroneckerTensorObj`, `ModuleWithEndo.eq_zero_of_isSemisimple_of_isNilpotent`, `ModuleWithEndo.eq_id_of_isSemisimple_of_isUnipotentEndo`, `ModuleWithEndo.eq_id_of_isUnipotentEndo_of_pow_eq_one`: Kronecker closure, reduced-ring rigidity, and coprime-order torsion-freeness of unipotent endomorphisms.
- `ModuleWithEndo.nilpotentShift_pow_apply`, `ModuleWithEndo.nilpotentShift_pow_self`, `ModuleWithEndo.isUnipotentEndo_unipotentJordanBlock`, `ModuleWithEndo.bijective_unipotentJordanBlock_endo`: powers of the nilpotent upper shift and unipotency and bijectivity of standard Jordan blocks.
- `ModuleWithEndo.unipotentJordanBlock_two_endo_sq_eq_id_iff`, `ModuleWithEndo.kronecker_unipotentJordanBlock_two_sub_id_pow_three`, `ModuleWithEndo.kronecker_unipotentJordanBlock_two_sub_id_sq_eq_zero_iff`, `ModuleWithEndo.not_isSemisimple_kronecker_unipotentJordanBlock_two`: characteristic-$2$ versus characteristic-$\ne 2$ behavior of $\mathcal{J}_2(R)$ and $\mathcal{J}_2(R) \otimes^{\mathrm{Kr}}_R \mathcal{J}_2(R)$.
- `ModuleWithEndo.hasSplitSpectrum_unipotentJordanBlock`, `ModuleWithEndo.isSemisimple_unipotentJordanBlock_iff`, `ModuleWithEndo.isIndecomposable_unipotentJordanBlock`: spectral, semisimplicity, and indecomposability properties of `unipotentJordanBlock K n` over a field.

**Sources**: [Humphreys 1975](https://doi.org/10.1007/978-1-4684-9443-3), *Linear Algebraic Groups*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*


### Annihilator-Scaled Inverses, Endomorphism Cokernel Towers, and Modular Reduction

`PaperLib.LinearAlgebra.FreeModule.QuotientIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FreeModule/QuotientIndex.lean) · 57 public theorems · 6 definitions · 1,001 lines

This module develops cokernel annihilators, endomorphism cokernel towers over principal ideal domains, and functorial modular reduction on $G / n G$:

1. **Annihilator-scaled inverses, adjugates, and integral cokernel exponents**: uniqueness and three-way `List.TFAE` characterization of $r$-scaled inverses of injective linear maps, `PaperLib.LinearMap.adjugateOfBases` over commutative rings, and integral cokernel exponent bounds with the $2 < 4$ separation witness on $\mathbb{Z}^2$.
2. **Composable cokernel exact sequences, cardinality, length, and algebra dimension**: injectivity of `LinearMap.cokerToCokerComp` (`PaperLib.LinearMap.injective_cokerToCokerComp`) with unconditional `Nat.card` multiplicativity, PID Jordan–Hölder length $\mathrm{length}_R(M / \mathrm{im}(f)) = \mathrm{ord}_R(\det(f))$ and additivity, and $F$-dimension formulas specializing over $F[X]$ to $\dim_F(M / \mathrm{im}(f)) = \deg(\det(f))$.
3. **Functorial reduction, Chinese remainder decomposition, and prime detection on `ModN`**: `PaperLib.ModN.map`, `PaperLib.ModN.congr`, `PaperLib.ModN.factor`, and `PaperLib.ModN.chineseRemainderEquiv` on arbitrary abelian groups, matrix and determinant reduction compatibility, and arbitrary-rank prime detection of `TauCeti.IsPrimitive`.

**Main definitions**

- `PaperLib.LinearMap.adjugateOfBases`: the $R$-linear map $N \to M$ whose matrix relative to bases $b_N$ and $b_M$ is the adjugate of $[f]_{b_M, b_N}$.
- `PaperLib.ModN.map`, `PaperLib.ModN.congr`, `PaperLib.ModN.factor`, `PaperLib.ModN.chineseRemainderEquiv`: functorial $(\mathbb{Z}/n\mathbb{Z})$-linear reduction, isomorphism transport, modulus transition, and Chinese remainder decomposition on `ModN`.

**Main results**

- `PaperLib.LinearMap.eq_of_comp_eq_smul_id`, `PaperLib.LinearMap.scaled_inverse_tfae`, `PaperLib.LinearMap.exists_comp_eq_smul_id_iff_mem_annihilator`, `PaperLib.LinearMap.exists_comp_eq_smul_id_iff_forall_smul_mem_range`, `PaperLib.LinearMap.existsUnique_comp_eq_smul_id_of_mem_annihilator`: uniqueness and three-way characterization of scaled inverses via cokernel annihilators.
- `PaperLib.LinearMap.toMatrix_adjugateOfBases`, `PaperLib.LinearMap.comp_adjugateOfBases`, `PaperLib.LinearMap.adjugateOfBases_comp`, `PaperLib.LinearMap.det_toMatrix_mem_annihilator_quotient_range`: adjugate annihilation over arbitrary commutative rings.
- `PaperLib.LinearMap.exponent_quotient_range_dvd_index`, `PaperLib.LinearMap.exists_comp_eq_nsmul_id_iff_exponent_dvd`, `PaperLib.LinearMap.finite_quotient_range_of_injective`, `PaperLib.LinearMap.exponent_quotient_range_pos`, `PaperLib.LinearMap.exponent_lt_index_two_nsmul_intProd`: integral cokernel exponent bounds and separation from subgroup index on $\mathbb{Z}^2$.
- `PaperLib.LinearMap.injective_cokerToCokerComp`, `PaperLib.LinearMap.card_quotient_range_comp`, `PaperLib.LinearMap.length_quotient_range_comp`, `PaperLib.LinearMap.length_quotient_range_eq_ord_det`: composable cokernel exactness, `Nat.card` multiplicativity, and PID cokernel length formulas.
- `PaperLib.LinearMap.lift_rank_quotient_range_eq_lift_rank_quotient_span_det`, `PaperLib.LinearMap.rank_quotient_range_eq_rank_quotient_span_det`, `PaperLib.LinearMap.finiteDimensional_quotient_range_iff`, `PaperLib.LinearMap.finrank_quotient_range_eq_finrank_quotient_span_det`, `PaperLib.LinearMap.finiteDimensional_quotient_range_polynomial`, `PaperLib.LinearMap.finrank_quotient_range_eq_natDegree_det`: base-field rank/dimension identities over PID $F$-algebras and $F[X]$.
- `PaperLib.ModN.toMatrix_map`, `PaperLib.ModN.det_map`, `PaperLib.ModN.bijective_map_iff_isUnit_det`, `PaperLib.ModN.bijective_map_iff_coprime_natAbs_det`, `PaperLib.FreeModule.isPrimitive_iff_forall_prime_mkQ_ne_zero`: modular matrix reduction, invertibility criteria, and local-to-global prime detection of `TauCeti.IsPrimitive`.

**Sources**: Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Stable Finiteness, Orzech's Property, and Lam's Noncommutative Rank Hierarchy

`PaperLib.LinearAlgebra.FreeModule.StablyFiniteOrzech` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FreeModule/StablyFiniteOrzech.lean) · 31 public theorems · 12 definitions · 727 lines

This module develops Lam's noncommutative rank hierarchy connecting Orzech's property, stable finiteness, Dedekind finiteness, the strong rank condition, the rank condition, and invariant basis number on top of `Mathlib`'s `IsDedekindFiniteMonoid`, `IsStablyFiniteRing`, `OrzechProperty`, `StrongRankCondition`, `RankCondition`, and `InvariantBasisNumber`, together with permanence under matrix rings, direct products, and unital ring homomorphisms, as well as sharp counterexamples separating the non-equivalent rungs. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.LinearAlgebra.InvariantBasisNumber.shiftLeftEnd`, `PaperLib.LinearAlgebra.InvariantBasisNumber.shiftRightEnd`: one-sided shift endomorphisms on the countably infinite free module `ℕ →₀ K`.
- `PaperLib.LinearAlgebra.InvariantBasisNumber.endFinsuppNatEquivFinTwo`: explicit parity-splitting left `E`-linear isomorphism `E ≃ₗ[E] (Fin 2 → E)` for `E = Module.End K (ℕ →₀ K)`.

**Main results**

- `PaperLib.LinearAlgebra.InvariantBasisNumber.isStablyFiniteRing_matrix_iff_of_nonempty`, `PaperLib.LinearAlgebra.InvariantBasisNumber.isStablyFiniteRing_matrix_iff`: for any nonempty finite index type `ι` (in particular `Fin m` with `0 < m`), `Matrix ι ι R` is stably finite if and only if `R` is stably finite.
- `PaperLib.LinearAlgebra.InvariantBasisNumber.stablyFinite_implies_strongRank_implies_ibn`, `PaperLib.LinearAlgebra.InvariantBasisNumber.orzech_implies_stablyFinite_and_strongRank_and_ibn`: Lam's rank hierarchy and the full collapse of all five properties under `OrzechProperty`.
- `PaperLib.LinearAlgebra.InvariantBasisNumber.isStablyFiniteRing_iff_directSummand_cancel_free`, `PaperLib.LinearAlgebra.InvariantBasisNumber.subsingleton_of_prod_linearEquiv`, `isStablyFiniteRing_iff_subsingleton_of_prod_linearEquiv` (in `PaperLib.LinearAlgebra.InvariantBasisNumber`): bijectivity and complementary direct-summand cancellation characterizations of stable finiteness.
- `PaperLib.LinearAlgebra.InvariantBasisNumber.isStablyFiniteRing_pi`: arbitrary direct products of stably finite semirings are stably finite.
- `PaperLib.LinearAlgebra.InvariantBasisNumber.rankCondition_of_ringHom`, `PaperLib.LinearAlgebra.InvariantBasisNumber.invariantBasisNumber_of_ringHom`, `PaperLib.LinearAlgebra.InvariantBasisNumber.rankCondition_of_ringHom_commSemiring`, `PaperLib.LinearAlgebra.InvariantBasisNumber.invariantBasisNumber_of_ringHom_commSemiring`: pullback of `RankCondition` and `InvariantBasisNumber` along unital ring homomorphisms.
- `PaperLib.LinearAlgebra.InvariantBasisNumber.not_isDedekindFiniteMonoid_end_finsupp_nat`, `PaperLib.LinearAlgebra.InvariantBasisNumber.not_isStablyFiniteRing_end_finsupp_nat`, `PaperLib.LinearAlgebra.InvariantBasisNumber.not_invariantBasisNumber_end_finsupp_nat`, `PaperLib.LinearAlgebra.InvariantBasisNumber.not_rankCondition_end_finsupp_nat`, `PaperLib.LinearAlgebra.InvariantBasisNumber.not_strongRankCondition_end_finsupp_nat`: failure of every property in the hierarchy for `Module.End K (ℕ →₀ K)`.
- `isStablyFiniteRing_monoidAlgebra_freeMonoid_of_field`, `not_strongRankCondition_monoidAlgebra_freeMonoid`, `isStablyFiniteRing_freeAlgebra_rat_fin_two`, `exists_stablyFinite_not_strongRank`, and `strongRankCondition_not_pulled_back_by_surjective_ringHom` (in `PaperLib.LinearAlgebra.InvariantBasisNumber`): free associative algebras `K⟨α⟩` on finite alphabets of size `≥ 2` are stably finite (hence satisfy `RankCondition` and `InvariantBasisNumber`) yet fail `StrongRankCondition`, and `StrongRankCondition` does not pull back along surjective ring homomorphisms.

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Orzech 1971](https://doi.org/10.1080/00029890.1971.11992759), *Onto endomorphisms are isomorphisms*


