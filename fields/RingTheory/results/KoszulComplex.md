# Koszul Complex

Area `PaperLib.RingTheory.KoszulComplex` of DeepMind's PaperLib: 10 modules, 307 public theorems, 94 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Depth` | 24 | Koszul Homology and Depth Sensitivity for Weakly Regular Sequences |
| `DifferentialGraded` | 40 | Koszul Differential Graded Algebras with Algebra Coefficients and Exterior Quotients |
| `ExtResolution` | 33 | Koszul Complexes as Projective Resolutions and Cohomological Functoriality |
| `ExternalProduct` | 18 | Base-Change Strict Graded-Commutativity and External Products on Koszul Homology |
| `HeightExactness` | 35 | Height-Generated Koszul Acyclicity, Sub-Origin Zero Loci, and Graded First Syzygies |
| `Multigraded` | 47 | Multigraded Koszul Complex and Depth Lower Bound for Squarefree Ideal Factors |
| `SelfDuality` | 19 | Poincaré self-duality and top Koszul homology |
| `SwapExt` | 20 | Swap-Matrix Anticommutativity and Quotient-Ideal Annihilation for Koszul `Ext` |
| `SymmetricFactorization` | 22 | Koszul First Syzygies and Symmetric Tensor Factorization |
| `SyzygyMatrix` | 49 | Graded Koszul Cycles and Linear Syzygy Representation Matrices |

### Koszul Homology and Depth Sensitivity for Weakly Regular Sequences

`PaperLib.RingTheory.KoszulComplex.Depth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/KoszulComplex/Depth.lean) · 24 public theorems · 1 definitions · 524 lines

For an arbitrary commutative ring `R`, a natural number `r`, and a weakly `R`-regular sequence `x : Fin r → R` generating the ideal `I = Ideal.span (Set.range x)`, the exterior Koszul complex `TauCeti.koszulComplex (Fintype.linearCombination R x)` equipped with `TauCeti.koszulAugmentation x` forms a categorical projective resolution (`Ideal.koszulSpanProjectiveResolution`) of `ModuleCat.of R (R ⧸ I)` by finite free `R`-modules `⋀[R]^q (Fin r → R)`.

**Main declarations**

- `Ideal.koszulSpanProjectiveResolution`, `Ideal.koszulSpanProjectiveResolution_complex`, and `Ideal.koszulSpanProjectiveResolution_π_f_zero`: projective resolution of `ModuleCat.of R (R ⧸ Ideal.span (Set.range x))` by the Koszul complex of a weakly `R`-regular sequence `x : Fin r → R`.
- `Ideal.subsingleton_ext_span_of_lt`, `Ideal.subsingleton_ext_span_iff_subsingleton_koszulHomology`, and `Ideal.nontrivial_ext_span_iff_nontrivial_koszulHomology`: vanishing of `Ext^q(R ⧸ I, N)` above `r` and complementary Poincaré equivalence between `Ext^q(R ⧸ I, N) = 0` and `H_p(x; N) = 0` for `p + q = r`.
- `Ideal.le_depth_span_iff_subsingleton_koszulHomology`, `Ideal.depth_span_eq_top_iff_subsingleton_koszulHomology`, `Ideal.lt_depth_span_iff_subsingleton_koszulHomology`, `Ideal.depth_span_le_of_nontrivial_koszulHomology`, `Ideal.depth_span_eq_iff_koszulHomology`, `Ideal.depth_span_eq_of_koszulHomology`, and `Ideal.depth_span_le_of_smul_top_lt_top`: Koszul-homology characterizations and bounds for `(Ideal.span (Set.range x)).depth (ModuleCat.of R N)`.
- `MvPolynomial.span_range_X_eq_coordVarIdeal_univ`, `MvPolynomial.le_mvPolyGradedDepth_iff_subsingleton_koszulHomology`, `MvPolynomial.mvPolyGradedDepth_eq_top_iff_subsingleton_koszulHomology`, `MvPolynomial.lt_mvPolyGradedDepth_iff_subsingleton_koszulHomology`, `MvPolynomial.mvPolyGradedDepth_le_of_nontrivial_koszulHomology`, `MvPolynomial.mvPolyGradedDepth_eq_iff_koszulHomology`, `MvPolynomial.mvPolyGradedDepth_eq_of_koszulHomology`, and `MvPolynomial.mvPolyGradedDepth_le_card_of_smul_top_lt_top`: specialization to the coordinate sequence `MvPolynomial.X : Fin n → MvPolynomial (Fin n) K` and `mvPolyGradedDepth`.
- `MvPolynomial.mvPolyGradedDepth_self`, `MvPolynomial.mvPolyGradedDepth_quotient_coordVarIdeal_univ`, `MvPolynomial.mvPolyGradedDepth_rat_fin_two_self`, and `MvPolynomial.mvPolyGradedDepth_rat_fin_two_quotient_coordVarIdeal_univ`: graded depth evaluations via the Koszul homology criterion over nontrivial coefficient rings and over `ℚ[X₀, X₁]`.

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Buchsbaum & Rim 1964](https://doi.org/10.1090/s0002-9947-1964-0159860-7), *A Generalized Koszul Complex. II. Depth and Multiplicity*


### Koszul Differential Graded Algebras with Algebra Coefficients and Exterior Quotients

`PaperLib.RingTheory.KoszulComplex.DifferentialGraded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/KoszulComplex/DifferentialGraded.lean) · 40 public theorems · 16 definitions · 1,133 lines

This module builds on `PaperLib.RingTheory.KoszulComplex.ExternalProduct`, `PaperLib.Algebra.KoszulTateResolutions.KoszulAlgebra`, and `PaperLib.RingTheory.CohenMacaulay.Koszul.CoefficientComplex` to develop the cohomology algebra of the base-changed Koszul differential graded algebra `(isDGAlgebra_koszul φ).baseChange A` over a commutative ring `R` (Weibel, *An Introduction to Homological Algebra*, Exercise 4.5.2; Matsumura, *Commutative Ring Theory*, §16; Bruns–Herzog, *Cohen–Macaulay Rings*, §1.6):

1. **Algebra-coefficient Koszul cohomology**: for any commutative `R`-algebra `A`, the cohomology `A`-algebra of `(isDGAlgebra_koszul φ).baseChange A` is strictly graded-commutative and nonpositively graded, and `koszulBaseChangeCohomologyNegNatEquiv` identifies degree `-n` with `(koszulModuleComplex φ A).homology n` via the swap map `a ⊗ ω ↦ ω ⊗ a`, intertwining multiplication with `koszulHomologyExtProd` and `LinearMap.mul' R A`.
2. **Exterior-algebra identification modulo `I ⊇ range φ`**: when `LinearMap.range φ ≤ I`, the differential `(koszulDGDifferential φ).baseChange (R ⧸ I)` vanishes, giving graded `(R ⧸ I)`-algebra isomorphisms `koszulBaseChangeCohomologyQuotientEquiv` and `koszulSeqCohomologyQuotientEquiv`, plus degreewise `koszulSeqHomologyQuotientEquiv`, with explicit forward and inverse evaluation formulas on cycles and exterior generators.
3. **Concrete examples**: characteristic-`2` odd-square-zero nontriviality on `H^{-1}(![2]; ℤ ⧸ (2))`, rank-`2` strict anticommutativity on `H^*(![3, 3]; ℤ ⧸ (3))`, and unit-element vanishing on `H_*(![1]; ℤ)`.

**Main declarations**

- `KoszulComplex.isStrictlyGradedCommutative_koszul_baseChange`, `KoszulComplex.isStrictlyGradedCommutative_koszul_baseChange_cohomology`, `KoszulComplex.isNonpositivelyGraded_koszul_baseChange_cohomology`, `KoszulComplex.koszulBaseChangeGradingNegNatEquiv`, `KoszulComplex.koszulBaseChangeCohomologyNegNatEquiv`, `KoszulComplex.coe_koszulBaseChangeCohomologyNegNatEquiv_symm_homologyπ`, `KoszulComplex.koszulBaseChangeCohomologyNegNatEquiv_mk_of_iCycles_eq`, `KoszulComplex.koszulBaseChangeCohomologyNegNatEquiv_mul`.
- `IsDGAlgebra.algEquivCohomologyOfEqZero`, `IsDGAlgebra.algEquivCohomologyOfEqZero_symm_mk`, `KoszulComplex.koszulDGDifferential_baseChange_quotient_eq_zero`, `KoszulComplex.map_exteriorAlgebra_baseChangeEquiv_exteriorPower`, `KoszulComplex.exteriorAlgebraMapEquiv`, `KoszulComplex.koszulBaseChangeCohomologyQuotientEquiv`, `KoszulComplex.koszulSeqCohomologyQuotientEquiv`, `KoszulComplex.koszulSeqCohomologyQuotientEquiv_symm_ι_mem`, `KoszulComplex.koszulSeqHomologyQuotientEquiv`.
- `KoszulComplex.exists_nontrivial_koszul_cohomology_char_two_sq_zero`, `KoszulComplex.exists_koszul_cohomology_strictly_anticommutative_mod_three`, `KoszulComplex.subsingleton_koszul_homology_int_one`.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Koszul 1950](https://doi.org/10.24033/bsmf.1410), *Homologie et cohomologie des algèbres de Lie*


### Koszul Complexes as Projective Resolutions and Cohomological Functoriality

`PaperLib.RingTheory.KoszulComplex.ExtResolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/KoszulComplex/ExtResolution.lean) · 33 public theorems · 12 definitions · 827 lines

For a commutative ring `R : Type u` and a finite tuple `x : Fin n → R`, every term `⋀[R]^k (Fin n → R)` of the Koszul complex `TauCeti.koszulComplex (Fintype.linearCombination R x)` is free and hence projective in `ModuleCat.{u} R`. When `x` is weakly regular, augmenting in degree `0` by `exteriorPower.zeroEquiv` followed by the quotient projection onto `R ⧸ Ideal.span (Set.range x)` yields an explicit projective resolution `extResolution x hx`, identifying Koszul cohomology `H^i(Hom_R(K(x), N))` naturally with `Ext^i_R(R ⧸ Ideal.span (Set.range x), N)` under standard Lean axioms.

**Main declarations**

- `RingTheory.Koszul.koszulComplex_projective`: degreewise projectivity of `K(x)`.
- `RingTheory.Koszul.extResolutionπ`, `RingTheory.Koszul.extResolutionπ_quasiIso`, `RingTheory.Koszul.extResolution`, `RingTheory.Koszul.extResolution_complex`, `RingTheory.Koszul.extResolution_π_f_zero_apply`: explicit projective resolution of `R ⧸ Ideal.span (Set.range x)` for weakly regular `x`.
- `RingTheory.Koszul.cohomologyExtIso`, `RingTheory.Koszul.cohomologyExtIso_hom_naturality`, `RingTheory.Koszul.cohomologyExtIso_inv_naturality`: natural identification of Koszul cohomology with `Ext`.
- `RingTheory.Koszul.cohomology_isZero_of_lt`, `RingTheory.Koszul.cohomologySelf_isZero_of_ne`, `RingTheory.Koszul.cohomologySelfTopEquiv`, `RingTheory.Koszul.cohomologySelfTopIso`, `RingTheory.Koszul.extSelf_isZero_of_ne`, `RingTheory.Koszul.extSelfTopIso`: vanishing above length `n`, vanishing off top degree for `N = R`, and top-degree quotient identification.
- `RingTheory.Koszul.homLinearEvalMorphism`, `RingTheory.Koszul.homLinearFunctorMap`, `RingTheory.Koszul.homLinearFunctorIso`, `RingTheory.Koszul.koszulCochainFunctorIso`, `RingTheory.Koszul.koszulCochainFunctorIso_hom_naturality`, `RingTheory.Koszul.koszulCochainFunctorIso_inv_naturality`: natural commutation of `R`-linear additive endofunctors with Koszul cochains.
- Witnesses over `ℤ`: `RingTheory.Koszul.isRegular_singleton_two_int`, `RingTheory.Koszul.cohomologySelf_isZero_of_ne_one_int_two`, `RingTheory.Koszul.ext_isZero_of_ne_one_int_two`, `RingTheory.Koszul.cohomologySelfOneIntTwoEquiv`, `RingTheory.Koszul.nontrivial_cohomologySelf_one_int_two`, `RingTheory.Koszul.nontrivial_ext_one_int_two`.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Koszul 1950](https://doi.org/10.24033/bsmf.1410), *Homologie et cohomologie des algèbres de Lie*; [Buchsbaum & Rim 1964](https://doi.org/10.1090/s0002-9947-1964-0159860-7), *A Generalized Koszul Complex. II. Depth and Multiplicity*


### Base-Change Strict Graded-Commutativity and External Products on Koszul Homology

`PaperLib.RingTheory.KoszulComplex.ExternalProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/KoszulComplex/ExternalProduct.lean) · 18 public theorems · 12 definitions · 793 lines

This module complements `PaperLib.Algebra.KoszulTateResolutions.KoszulAlgebra` and `PaperLib.RingTheory.CohenMacaulay.Koszul.CoefficientComplex` by establishing base-change permanence for strictly graded-commutative algebras and constructing the multiplicative external product on coefficient Koszul homology over a commutative ring `R` (Weibel, *An Introduction to Homological Algebra*, Exercise 4.5.2; Matsumura, *Commutative Ring Theory*, §16; Bruns–Herzog, *Cohen–Macaulay Rings*, §1.6):

1. **Base-change permanence**: `IsGradedCommutative`, `IsStrictlyGradedCommutative`, and `IsNonpositivelyGraded` are preserved under base change `𝒜 ↦ (fun p ↦ (𝒜 p).baseChange S)` to any commutative `R`-algebra `S` in all characteristics (including characteristic `2`).
2. **External product on coefficient Koszul homology**: for `φ : Module.Dual R M` and `R`-modules `N₁, N₂`, `koszulModuleWedge` induces `koszulHomologyExtProd φ N₁ N₂ p q : H_p(φ; N₁) ⊗[R] H_q(φ; N₂) →ₗ[R] H_{p+q}(φ; N₁ ⊗[R] N₂)`, natural in `(N₁, N₂)`, graded-commutative with sign `(-1) ^ (p * q)`, and associative.

**Main declarations**

- `TauCeti.IsGradedCommutative.baseChange`, `TauCeti.IsStrictlyGradedCommutative.baseChange`, `TauCeti.IsNonpositivelyGraded.baseChange`, `TauCeti.IsDGAlgebra.isStrictlyGradedCommutative_cohomologyGrading_baseChange`.
- `TauCeti.koszulChainEmbed`, `TauCeti.koszulChainEmbed_injective`, `TauCeti.koszulModuleWedge`, `TauCeti.koszulCyclesWedge`, `TauCeti.koszulHomologyExtProd`, `TauCeti.koszulHomologyExtProd_homologyπ`, `TauCeti.koszulHomologyExtProd_naturality`, `TauCeti.koszulHomologyExtProd_comm`, `TauCeti.koszulHomologyExtProd_assoc`.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Koszul 1950](https://doi.org/10.24033/bsmf.1410), *Homologie et cohomologie des algèbres de Lie*


### Height-Generated Koszul Acyclicity, Sub-Origin Zero Loci, and Graded First Syzygies

`PaperLib.RingTheory.KoszulComplex.HeightExactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/KoszulComplex/HeightExactness.lean) · 35 public theorems · 1 definitions · 1,012 lines

This module extends Koszul acyclicity and the first-syzygy theorem beyond globally weakly regular sequences:

1. **Unit-ideal and stalk-localization Koszul exactness** (`TauCeti`, `RingTheory.Sequence`): when `1 ∈ LinearMap.range φ`, `TauCeti.koszulDifferential φ` is surjective in degree `0` and exact in every positive degree; for `x : Fin m → R`, weak regularity at all maximal (or prime) ideals containing `Ideal.ofList (List.ofFn x)` implies global positive-degree exactness of `TauCeti.koszulComplex (Fintype.linearCombination R x)`; and degree-one exactness is equivalent to the four-way `RingTheory.Sequence.koszulSyzygyGen` characterization of first syzygies.
2. **Height-generated Koszul acyclicity over Cohen–Macaulay rings** (`TauCeti.Ring.IsCohenMacaulay`): when `Ideal.ofList (List.ofFn x) = ⊤` or `(m : ℕ∞) ≤ (Ideal.ofList (List.ofFn x)).height`, the Koszul complex of `x` is exact in all positive degrees and satisfies the four-way Koszul first-syzygy `List.TFAE`.
3. **Sub-origin zero-locus Koszul acyclicity over algebraically closed fields** (`MvPolynomial`): when `zeroLocus K (Ideal.span (Set.range x)) ⊆ {0}`, Hilbert's Nullstellensatz and smoothness of `MvPolynomial` over `K` yield positive-degree Koszul exactness and the four-way syzygy `TFAE`.
4. **`AddCommGroup`-graded homogeneous Koszul first syzygies** (`RingTheory.Sequence`, `TauCeti.Ring.IsCohenMacaulay`, `MvPolynomial`): homogeneous projection via `DirectSum.decompose 𝒜` upgrades any upper-triangular `koszulSyzygyGen` expansion of a homogeneous syzygy `a i ∈ 𝒜 (δ - γ i)` (`x i ∈ 𝒜 (γ i)`) to homogeneous coefficients `P i j ∈ 𝒜 (δ - γ i - γ j)` satisfying `a l = (∑ i < l, P i l * x i) - (∑ j > l, P l j * x j)`.
5. **Concrete `[Nontrivial]` separation witness** (`MvPolynomial`): on `MvPolynomial (Fin 3) ℂ`, `![X 0 * (X 1 - 1), X 2 * (X 1 - 1), X 1]` is not weakly regular in that order, yet has zero locus `{0}`, height `3`, and an exact Koszul complex in all positive degrees.

**Main declarations**

- `RingTheory.Sequence.koszulDifferential_zero_surjective_of_one_mem_range`, `RingTheory.Sequence.exact_koszulDifferential_of_one_mem_range`, `TauCeti.koszulComplex.exactAt_succ_of_one_mem_range`, `RingTheory.Sequence.exact_koszulDifferential_of_ofList_eq_top`, `TauCeti.koszulComplex.exactAt_succ_of_ofList_eq_top`: unit-ideal Koszul exactness.
- `RingTheory.Sequence.exact_koszulDifferential_of_localization_maximal`, `RingTheory.Sequence.exact_koszulDifferential_of_isWeaklyRegular_localization_maximal`, `TauCeti.koszulComplex.exactAt_of_isWeaklyRegular_localization_maximal`, `RingTheory.Sequence.exact_koszulDifferential_of_isWeaklyRegular_localization_prime`, `TauCeti.koszulComplex.exactAt_of_isWeaklyRegular_localization_prime`, `RingTheory.Sequence.koszulFirstSyzygy_tfae_of_exact`, `TauCeti.koszulComplex.exactAt_one_iff_forall_mem_span_koszulSyzygyGen`: stalk-localization Koszul exactness and degree-one syzygy characterization.
- `TauCeti.Ring.IsCohenMacaulay.exact_koszulDifferential_of_eq_top_or_le_height`, `TauCeti.Ring.IsCohenMacaulay.exactAt_koszulComplex_of_eq_top_or_le_height`, `TauCeti.Ring.IsCohenMacaulay.exactAt_koszulComplex_of_le_height`, `TauCeti.Ring.IsCohenMacaulay.koszulFirstSyzygy_tfae_of_eq_top_or_le_height`, `TauCeti.Ring.IsCohenMacaulay.exists_alternating_matrix_of_eq_top_or_le_height`: height-generated Cohen–Macaulay Koszul acyclicity and first-syzygy `TFAE`.
- `MvPolynomial.isCohenMacaulay_of_field`, `MvPolynomial.zeroLocus_span_range_subset_zero_iff`, `MvPolynomial.eq_top_or_height_eq_natCard_of_zeroLocus_subset_singleton`, `MvPolynomial.ofList_eq_top_or_le_height_of_zeroLocus_subset_zero`, `MvPolynomial.height_ofList_eq_of_zeroLocus_eq_zero`, `MvPolynomial.exact_koszulDifferential_of_zeroLocus_subset_zero`, `MvPolynomial.exactAt_koszulComplex_of_zeroLocus_subset_zero`, `MvPolynomial.exactAt_koszulComplex_of_eval_eq_zero_imp_eq_zero`, `MvPolynomial.koszulFirstSyzygy_tfae_of_zeroLocus_subset_zero`, `MvPolynomial.koszulFirstSyzygy_tfae_of_eval_eq_zero_imp_eq_zero`: sub-origin zero-locus Koszul acyclicity over algebraically closed fields.
- `RingTheory.Sequence.decompose_koszulSyzygyGen_sum_eq`, `RingTheory.Sequence.neg_decompose_koszulSyzygyGen_coord`, `RingTheory.Sequence.exists_homogeneous_koszulFirstSyzygy_of_exactAt_one`, `TauCeti.Ring.IsCohenMacaulay.exists_homogeneous_koszulFirstSyzygy`, `MvPolynomial.exists_homogeneous_koszulFirstSyzygy_of_zeroLocus_subset_zero`, `MvPolynomial.exists_homogeneous_koszulFirstSyzygy_of_eval_eq_zero_imp_eq_zero`, `MvPolynomial.exists_isHomogeneous_koszulFirstSyzygy_of_eval_eq_zero_imp_eq_zero`, `MvPolynomial.not_isWeaklyRegular_and_exactAt_koszulComplex_complex_fin_three`: graded homogeneous Koszul syzygies, Zariski–Esteves lemmas, and separation witness over `ℂ`.

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Buchsbaum & Rim 1964](https://doi.org/10.1090/s0002-9947-1964-0159860-7), *A Generalized Koszul Complex. II. Depth and Multiplicity*


### Multigraded Koszul Complex and Depth Lower Bound for Squarefree Ideal Factors

`PaperLib.RingTheory.KoszulComplex.Multigraded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/KoszulComplex/Multigraded.lean) · 47 public theorems · 12 definitions · 1,450 lines

For a commutative ring `K`, a natural number `n`, the polynomial ring `S = MvPolynomial (Fin n) K`, and a `ℤⁿ`-graded `S`-module `(N, ℳ)`, each chain module `⋀[S]^p (Fin n → S) ⊗[S] N` of the coordinate Koszul complex `PaperLib.koszulModuleComplex (Fintype.linearCombination S MvPolynomial.X) N` carries a canonical `ℤⁿ`-multigrading `MvPolynomial.koszulModulePiece ℳ p`: an element `z` has multidegree `a : Fin n →₀ ℤ` iff each exterior-basis coordinate `koszulCoeffProj K n N p s z` lies in `ℳ (a - finsetExpInt s.val)`.

**Main declarations**

- `MvPolynomial.finsetExpInt`: `ℤ`-valued indicator exponent vector of a `Finset σ`.
- `MvPolynomial.koszulCoeffProj`, `MvPolynomial.koszulCoeffEquiv`: exterior-basis coordinate projections and `S`-linear equivalence `⋀[S]^p (Fin n → S) ⊗[S] N ≃ₗ[S] powersetCard → N`.
- `MvPolynomial.koszulModulePiece`, `MvPolynomial.koszulModulePiece_isInternal`, `MvPolynomial.koszulModulePieceDecomposition`: `ℤⁿ`-multigrading on `⋀[S]^p (Fin n → S) ⊗[S] N` and its internal direct-sum decomposition.
- `MvPolynomial.koszulModuleDifferential_mem_koszulModulePiece`, `MvPolynomial.koszulMultigradedDifferential`, `MvPolynomial.koszulMultigradedComplex`, `MvPolynomial.exactAt_koszulModuleComplex_iff_forall_exactAt_koszulMultigradedComplex`, `MvPolynomial.nontrivial_koszulHomology_succ_of_not_exactAt`: homogeneous Koszul subcomplexes `K(X; N)_a` and multigraded exactness / homology-nonvanishing criteria.
- `MvPolynomial.idealFactorDivX`, `MvPolynomial.subsingleton_koszulModulePiece_idealFactor_of_neg`, `MvPolynomial.exactAt_koszulMultigradedComplex_idealFactor_of_two_le`, `MvPolynomial.subsingleton_koszulModulePiece_idealFactor_of_squarefree_of_lt`, `MvPolynomial.le_mvPolyGradedDepth_idealFactor`: contracting homotopy for squarefree monomial ideal factors `I / (I ∩ J)` and the degree depth lower bound `(d : ℕ∞) ≤ depth(I / (I ∩ J))`.
- `MvPolynomial.mvPolyGradedDepth_fin_two_idealFactor_eq_one`, `MvPolynomial.mvPolyGradedDepth_pathIdealFactor_fin_three`, `MvPolynomial.satisfiesStanleyConjecture_pathIdealFactor_fin_three`: concrete `Fin 2` and `Fin 3` witnesses over `ℚ`.

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Yanagawa 2000](https://doi.org/10.1006/jabr.1999.8130), *Alexander Duality for Stanley–Reisner Rings and Squarefree N^n-Graded Modules*; [Stanley 1982](https://doi.org/10.1007/bf01394054), *Linear diophantine equations and local cohomology*


### Poincaré self-duality and top Koszul homology

`PaperLib.RingTheory.KoszulComplex.SelfDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/KoszulComplex/SelfDuality.lean) · 19 public theorems · 19 definitions · 830 lines

For a commutative ring `R`, a natural number `r`, an `R`-module `M` equipped with a finite basis `b : Module.Basis (Fin r) R M`, an `R`-linear functional `φ : Module.Dual R M`, and an `R`-module `N`, the exterior powers `⋀[R]^q M` vanish for `r < q`, and the top exterior power `⋀[R]^r M` is identified with `R` via the volume orientation `b.exteriorPowerTopEquiv`. Pairing complementary exterior powers `⋀[R]^p M` and `⋀[R]^q M` (`p + q = r`) into `R` and twisting by the reflection sign `(-1 : R) ^ Nat.choose p 2` yields an `R`-linear isomorphism `(⋀[R]^p M ⊗[R] N) ≃ₗ[R] (⋀[R]^q M →ₗ[R] N)` that intertwines the homological Koszul differential with the cohomological coboundary, inducing Poincaré duality between Koszul homology `H_p(φ; N)` and Koszul cohomology `H^q(Hom_R(K(φ), N))`.

**Main declarations**

- `TauCeti.subsingleton_exteriorPower_of_lt`, `TauCeti.subsingleton_koszulModuleComplex_X_of_lt`, `TauCeti.subsingleton_koszulModuleComplex_homology_of_lt`, and `TauCeti.koszulModuleComplex.subsingleton_homology_fin_of_lt`: vanishing of exterior powers, coefficient Koszul chain modules, and Koszul homology in degrees strictly above `r`.
- `TauCeti.koszulWedgeToTop` and `TauCeti.koszulDifferential_wedge_add_eq_zero`: degree-transported wedge product `⋀[R]^k M →ₗ[R] ⋀[R]^l M →ₗ[R] ⋀[R]^r M` and the complementary graded Leibniz rule for `koszulDifferential`.
- `TauCeti.koszulWedgePairing` and `TauCeti.koszulWedgePairing_exteriorPower_apply`: the `b`-oriented complementary wedge pairing `⋀[R]^p M →ₗ[R] ⋀[R]^q M →ₗ[R] R` and its evaluation on exterior-power basis elements.
- `TauCeti.koszulPoincareMap`, `TauCeti.koszulPoincareEquiv`, `TauCeti.koszulPoincareMap_comp_koszulModuleDifferential`, and `TauCeti.koszulPoincareHomologyEquiv`: the `(-1) ^ Nat.choose p 2`-signed Poincaré isomorphism, its explicit inverse on exterior-power bases, differential-coboundary intertwining, and homology–cohomology duality `H_p(φ; N) ≃ₗ[R] H^q(Hom_R(K(φ), N))`.
- `TauCeti.koszulCohomologyZeroTorsionEquiv`, `TauCeti.koszulTopHomologyTorsionEquiv`, `TauCeti.koszulTopHomologySpanTorsionEquiv`, `TauCeti.koszulTopCohomologyQuotEquiv`, and `TauCeti.koszulTopCohomologySpanQuotEquiv`: identifications of degree-zero Koszul cohomology and top-degree Koszul homology with ideal torsion, and of top-degree Koszul cohomology with `N ⧸ (I • ⊤)`.
- `TauCeti.koszulModuleComplex.subsingleton_homology_two_int_two_three`, `TauCeti.koszulModuleComplex.nontrivial_homology_two_zmod_six_two_four`, and `TauCeti.koszulComplex.nontrivial_cohomology_two_zmod_six_two_four`: concrete rank-`2` separation witnesses over `ℤ` and `ZMod 6`.

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Koszul 1950](https://doi.org/10.24033/bsmf.1410), *Homologie et cohomologie des algèbres de Lie*


### Swap-Matrix Anticommutativity and Quotient-Ideal Annihilation for Koszul `Ext`

`PaperLib.RingTheory.KoszulComplex.SwapExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/KoszulComplex/SwapExt.lean) · 20 public theorems · 2 definitions · 394 lines

For a commutative ring `A` and a weakly regular sequence `f : Fin (p + 1) → A` generating `I = ker(A → B)` with `A → B` surjective, this module extends `PaperLib.AlgebraicGeometry.TangentPositivity.KoszulExt` with:

1. **Swap permutation matrix and determinant `-1`**: for distinct indices `i ≠ j` in `Fin n`, the transposition matrix `swapMatrix i j : Matrix (Fin n) (Fin n) A` has determinant `-1` (`det_swapMatrix`), squares to `1` (`swapMatrix_mul_self`), and acts on a tuple `f` by swapping the `i`-th and `j`-th entries (`sum_swapMatrix_mul`). In particular, for `p ≥ 1`, swapping the first (`0`) and last (`Fin.last p`) entries of a weakly regular sequence `f : Fin (p + 1) → A` negates the canonical top Koszul `Ext` class (`koszulExtTopEquiv_swap` and `koszulExtTopMap_swapFirstLast_add_eq_zero`), corresponding to the Griffiths–Harris Koszul comparison matrix `A₁` with `det A₁ = -1`.
2. **Ideal-multiple annihilation and denominator-difference invariance**: any element of `M` lying in `I • ⊤` (in particular, `f k • m` for any index `k`, such as `f (Fin.last p) • m`) maps to `0` under `koszulExtTopMap` (`koszulExtTopMap_eq_zero_of_mem_ker_smul_top`, `koszulExtTopMap_smul_entry_eq_zero`), and two elements whose difference lies in `I • ⊤` have identical images (`koszulExtTopMap_eq_of_sub_mem_ker_smul_top`).
3. **Localization fraction identity**: over a commutative ring `A` and a prime ideal `Q = (f₁, …, f_p)` with `b - s ∈ Q` and `b, s ∉ Q`, the fraction difference `a / b - a / s` in `Localization.AtPrime Q` lies in the extended ideal `Ideal.map (algebraMap A (Localization.AtPrime Q)) Q`, hence annihilates top Koszul `Ext` with coefficients in any `Localization.AtPrime Q`-module (`fraction_sub_mem_map_ideal`, `koszulExtTopMap_fraction_eq`).
4. **Concrete `[Nontrivial]` witnesses**: over `ℚ[X, Y]` with `(X, Y)` (case `p = 1`), swapping `X` and `Y` negates the nonzero top `Ext²` class of `1`, while `Y • 1` maps to `0`.

**Main declarations**

- `AlgebraicGeometry.KoszulExt.swapMatrix`, `AlgebraicGeometry.KoszulExt.det_swapMatrix`, `AlgebraicGeometry.KoszulExt.swapMatrix_mul_self`, `AlgebraicGeometry.KoszulExt.sum_swapMatrix_mul`, `AlgebraicGeometry.KoszulExt.swapFirstLast`, `AlgebraicGeometry.KoszulExt.koszulExtTopEquiv_swap`, `AlgebraicGeometry.KoszulExt.koszulExtTopMap_swap_add_eq_zero`, `AlgebraicGeometry.KoszulExt.koszulExtTopMap_swapFirstLast_add_eq_zero`.
- `AlgebraicGeometry.KoszulExt.koszulExtTopMap_eq_zero_of_mem_ker_smul_top`, `AlgebraicGeometry.KoszulExt.koszulExtTopMap_smul_entry_eq_zero`, `AlgebraicGeometry.KoszulExt.koszulExtTopMap_eq_of_sub_mem_ker_smul_top`.
- `AlgebraicGeometry.KoszulExt.fraction_sub_mem_map_ideal`, `AlgebraicGeometry.KoszulExt.koszulExtTopMap_fraction_eq`.
- `AlgebraicGeometry.KoszulExt.isWeaklyRegular_mvPoly_finTwo`, `AlgebraicGeometry.KoszulExt.koszulExtTopMap_mvPoly_finTwo_ne_zero`, `AlgebraicGeometry.KoszulExt.koszulExtTopMap_mvPoly_finTwo_swap_add_eq_zero`.

**Sources**: [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Koszul 1950](https://doi.org/10.24033/bsmf.1410), *Homologie et cohomologie des algèbres de Lie*


### Koszul First Syzygies and Symmetric Tensor Factorization

`PaperLib.RingTheory.KoszulComplex.SymmetricFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/KoszulComplex/SymmetricFactorization.lean) · 22 public theorems · 5 definitions · 770 lines

This module develops two consequences of degree-one Koszul acyclicity for weakly regular sequences over an arbitrary commutative ring:

1. **Koszul first syzygy theorem** (`RingTheory.Sequence`): elementary Koszul syzygy generators `koszulSyzygyGen x i j = x j • Pi.single i 1 - x i • Pi.single j 1` and the four-way equivalence `IsWeaklyRegular.koszulFirstSyzygy_tfae` characterizing `∑ i, a i * x i = 0` via the span of `{koszulSyzygyGen x i j | i < j}`, explicit upper-triangular combinations, and alternating matrices with zero diagonal (valid in every characteristic).
2. **Symmetric tensor factorization** (`Ideal`): canonical `(T ⧸ b)`-module structure on `↥((d * a).map (Ideal.Quotient.mk (a * b)))`, the surjective multiplication map `Ideal.quotientIdealMulMap : ↥(d.map (mk b)) ⊗[T ⧸ b] ↥(a.map (mk b)) →ₗ[T ⧸ b] ↥((d * a).map (mk (a * b)))` (for `d ≤ a`), its kernel characterization `Ideal.ker_quotientIdealMulMap_eq_span_comm` generated by `ȳ ⊗ z̄ - z̄ ⊗ ȳ` (`y, z ∈ d`) when `b ≤ d` and `d` is generated by a weakly `T`-regular sequence, and the unique factorization `Ideal.quotientIdealSymmetricLift`.
3. **Concrete `[Nontrivial]` witnesses**: positive and negative Koszul syzygy witnesses on `![2, 3]` in `ℤ` and `![2, 0]` in `ZMod 4`, plus a nontrivial witness of `Ideal.quotientIdealSymmetricLift` over `ℤ` for `b = (8)`, `d = a = (2)`.

**Main declarations**

- `RingTheory.Sequence.koszulSyzygyGen`, `RingTheory.Sequence.koszulSyzygyGen_def`, `RingTheory.Sequence.koszulSyzygyGen_apply`, `RingTheory.Sequence.koszulSyzygyGen_self`, `RingTheory.Sequence.koszulSyzygyGen_swap`, `RingTheory.Sequence.sum_koszulSyzygyGen_mul_eq_zero`.
- `RingTheory.Sequence.IsWeaklyRegular.koszulFirstSyzygy_tfae`, `RingTheory.Sequence.IsWeaklyRegular.exists_alternating_matrix_of_sum_mul_eq_zero`.
- `Ideal.instModuleQuotientMapMul`, `Ideal.instIsScalarTowerQuotientMapMul`, `Ideal.quotient_mk_smul_map_mul_coe`, `Ideal.quotientIdealMulBilin`, `Ideal.quotientIdealMulBilin_apply`, `Ideal.quotientIdealMulMap`, `Ideal.quotientIdealMulMap_def`, `Ideal.quotientIdealMulMap_tmul`, `Ideal.quotientIdealMulMap_surjective`.
- `Ideal.ker_quotientIdealMulMap_eq_span_comm`, `Ideal.ker_quotientIdealMulMap_le_ker`, `Ideal.quotientIdealSymmetricLift`, `Ideal.quotientIdealSymmetricLift_def`, `Ideal.quotientIdealSymmetricLift_apply`, `Ideal.quotientIdealSymmetricLift_comp`, `Ideal.quotientIdealSymmetricLift_mk_mul`, `Ideal.existsUnique_quotientIdealSymmetricLift`.
- `RingTheory.Sequence.koszulFirstSyzygy_int_two_three`, `RingTheory.Sequence.not_mem_span_koszulSyzygyGen_zmod_four_two_zero`, `Ideal.quotientIdealSymmetricLift_int_witness`.

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Koszul 1950](https://doi.org/10.24033/bsmf.1410), *Homologie et cohomologie des algèbres de Lie*; [Buchsbaum & Rim 1964](https://doi.org/10.1090/s0002-9947-1964-0159860-7), *A Generalized Koszul Complex. II. Depth and Multiplicity*


### Graded Koszul Cycles and Linear Syzygy Representation Matrices

`PaperLib.RingTheory.KoszulComplex.SyzygyMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/KoszulComplex/SyzygyMatrix.lean) · 49 public theorems · 14 definitions · 822 lines

Let `K` be a commutative ring, `A` a commutative `K`-algebra with an internal `ℕ`-grading `𝒜 : ℕ → Submodule K A` (`[GradedAlgebra 𝒜]`), and `g : Fin m → A` a tuple of homogeneous elements of degree `d` (`∀ k, g k ∈ 𝒜 d`). This module develops the linear algebra of homogeneous first syzygies (`gradedMulMap`, `gradedSyzygySubmodule`, `gradedMulMatrix`, rank-nullity), graded Koszul differentials and cycles (`gradedKoszulEmbed`, `gradedKoszulDiff`, `gradedKoszulCycle`, `koszulAlternatingEulerChar`, `koszulPredictedDegree`), and the linear syzygy representation matrix (`syzygyMatrix`, `evalBasisVec`, homogeneity, universal left-annihilation, maximal-minor vanishing over domains, row dependence, change of basis).

**Main declarations**

- `TauCeti.gradedMulMap`, `TauCeti.gradedSyzygySubmodule`, `TauCeti.gradedMulMatrix`, `TauCeti.gradedMulMatrix_eq_toMatrix`, `TauCeti.gradedSyzygySubmoduleEquivKerMulVec`, `TauCeti.finrank_pi_gradedPiece`, `TauCeti.finrank_gradedSyzygySubmodule_add_range`, `TauCeti.mul_finrank_le_finrank_gradedSyzygySubmodule_add`, `TauCeti.finrank_gradedSyzygySubmodule_eq_of_surjective`, `TauCeti.rank_gradedMulMatrix`, `TauCeti.finrank_gradedSyzygySubmodule_add_rank_gradedMulMatrix`.
- `TauCeti.gradedKoszulEmbed`, `TauCeti.gradedKoszulDiff`, `TauCeti.gradedKoszulEmbed_gradedKoszulDiff`, `TauCeti.gradedKoszulDiff_comp_eq_zero`, `TauCeti.gradedKoszulCycle`, `TauCeti.mem_gradedKoszulCycle_succ_iff_mem_ker_koszulDifferential`, `TauCeti.gradedKoszulCycleZeroEquiv`, `TauCeti.finrank_gradedKoszulCycle_zero`, `TauCeti.gradedKoszulCycleOneEquiv`, `TauCeti.finrank_gradedKoszulCycle_one`, `TauCeti.subsingleton_gradedKoszulCycle_of_lt`, `TauCeti.koszulAlternatingEulerChar`, `TauCeti.koszulAlternatingEulerChar_four`, `TauCeti.koszulPredictedDegree`, `TauCeti.koszulPredictedDegree_four`.
- `TauCeti.syzygyMatrix`, `TauCeti.isHomogeneous_syzygyMatrix_entry`, `TauCeti.isHomogeneous_det_submatrix_syzygyMatrix`, `TauCeti.evalBasisVec`, `TauCeti.evalBasisVec_ne_zero_iff`, `TauCeti.evalBasisVec_vecMul_syzygyMatrix_map`, `TauCeti.det_submatrix_syzygyMatrix_aeval_eq_zero`, `TauCeti.det_submatrix_syzygyMatrix_mem_ker_aeval`, `TauCeti.not_linearIndependent_row_syzygyMatrix_map`, `TauCeti.syzygyMatrix_eq_mul_map_C`, `TauCeti.syzygyMatrix_changeOfBasis`.

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Eisenbud & Schreyer 2008](https://doi.org/10.1090/s0894-0347-08-00620-6), *Betti numbers of graded modules and cohomology of vector bundles*; [Bruns, Conca & Römer 2010](https://doi.org/10.1007/s00208-010-0616-1), *Koszul homology and syzygies of Veronese subalgebras*


