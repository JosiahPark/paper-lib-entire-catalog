# Linear Map

Area `PaperLib.LinearAlgebra.LinearMap` of DeepMind's PaperLib: 7 modules, 387 public theorems, 50 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BaseChange` | 72 | Functoriality of Scalar-Extended Hom Spaces, Faithfully Flat Descent, and Morita Submodules |
| `CommutingSquare` | 86 | Commuting Squares of Linear Maps, Intertwiners, and Span Agreement |
| `FilteredLift` | 10 | Filtered Right Inverses of Linear Maps |
| `GeneralPosition` | 21 | Babai–Frankl General-Position Linear Projections of Subspaces |
| `LocallyCyclic` | 41 | Locally Cyclic Modules, Endomorphism Commutativity, and Annihilator Inverses |
| `LocallyLinearlyDependent` | 40 | Locally Linearly Dependent Linear Maps and the Brešar–Meshulam–Šemrl Theorem |
| `PseudoInverse` | 117 | Generalized Inverses, Von Neumann Regularity, and Coproduct Splittings of Linear Maps |

### Functoriality of Scalar-Extended Hom Spaces, Faithfully Flat Descent, and Morita Submodules

`PaperLib.LinearAlgebra.LinearMap.BaseChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LinearMap/BaseChange.lean) · 72 public theorems · 7 definitions · 889 lines

This module bridges and extends `TauCeti.LinearAlgebra.LinearMap.BaseChange`, `TauCeti.LinearAlgebra.LinearMap.Submodule`, and `TauCeti.LinearAlgebra.Contraction` in three directions:

1. **Functoriality of scalar-extended Hom spaces and finite-projective endomorphism algebras**: composition compatibility and left/right base-change naturality for `LinearMap.baseChangeTensorHom R A M N`, forward evaluation of `TauCeti.endValuedTensorEquiv` on rank-one maps, and, for finitely generated projective `M`, the `A`-algebra isomorphism `LinearMap.baseChangeEndAlgEquiv R A M : A ⊗[R] Module.End R M ≃ₐ[A] Module.End A (A ⊗[R] M)` with induced unit and linear-automorphism group isomorphisms.
2. **Flat submodule commutation and faithfully flat descent of linear-map properties**: range commutation over commutative semirings, flat kernel commutation, and `@[simp, grind =]` faithfully flat descent equivalences for vanishing, equality, injectivity, surjectivity, bijectivity, exactness, range inclusion, and kernel inclusion under `LinearMap.baseChange A`.
3. **Morita classification of right and two-sided `End`-invariant submodules of `Hom`**: the Galois connection `(Submodule.homEval, Submodule.homInto M)` over any commutative semiring, rank-one membership, the finite-projective characterization `U = U.homEval.homInto M`, the unimodular order isomorphism `Submodule.homIntoOrderIso`, recovery of `Submodule.eq_bot_or_eq_top_of_comp_mem` over fields, and `[Nontrivial]` witnesses over `ℤ`.

**Main declarations**

- `LinearMap.baseChangeTensorHom_one_tmul`, `LinearMap.baseChangeTensorHom_one_tmul_id`, `LinearMap.baseChangeTensorHom_tmul_comp_tmul`, `LinearMap.baseChangeTensorHom_one_tmul_comp_one_tmul`, `LinearMap.baseChange_comp_baseChangeTensorHom`, `LinearMap.baseChangeTensorHom_comp_baseChange`, `LinearMap.baseChange_comp_baseChangeTensorHom_comp_baseChange`, `LinearMap.baseChangeEndAlgHom`: functoriality, two-sided base-change naturality, and endomorphism `A`-algebra homomorphism for `LinearMap.baseChangeTensorHom`.
- `TauCeti.endValuedTensorEquiv_smulRight_smulRight`: forward evaluation of `TauCeti.endValuedTensorEquiv` on rank-one endomorphism-valued maps.
- `LinearMap.baseChangeEndAlgEquiv`, `LinearMap.baseChangeEndAlgEquiv_def`, `LinearMap.baseChangeEndAlgEquiv_tmul`, `LinearMap.baseChangeEndAlgEquiv_one_tmul`, `LinearMap.baseChangeEndAlgEquiv_symm_baseChange`, `LinearMap.baseChangeEndUnitsEquiv`, `LinearMap.baseChangeEndLinearEquivEquiv`: finite-projective endomorphism `A`-algebra isomorphism and induced unit/automorphism group isomorphisms.
- `Submodule.baseChange_range`, `LinearMap.range_baseChange`, `Submodule.baseChange_ker`, `LinearMap.ker_baseChange_eq_baseChange_ker`: commutation of scalar extension with ranges and flat kernels.
- `LinearMap.baseChange_eq_zero_iff`, `LinearMap.baseChange_inj`, `LinearMap.injective_baseChange_iff`, `LinearMap.surjective_baseChange_iff`, `LinearMap.bijective_baseChange_iff`, `LinearMap.exact_baseChange_iff`, `LinearMap.range_baseChange_le_iff`, `LinearMap.ker_baseChange_le_iff`: faithfully flat descent equivalences for linear maps.
- `Submodule.homInto`, `Submodule.homEval`, `Submodule.homEval_gc`, `Submodule.smulRight_mem_of_right_invariant`, `Submodule.right_invariant_iff_eq_homInto_homEval`, `Submodule.homEval_homInto_eq_of_exists_dual_eq_one`, `Submodule.homIntoOrderIso`, `Submodule.map_homEval_le_of_left_invariant`, `Submodule.map_homEval_le_of_bimodule_invariant`, `Submodule.eq_bot_or_eq_top_of_map_end_le`, `Submodule.eq_bot_or_eq_top_of_comp_mem_via_homEval`, `Submodule.span_two_homInto_int_proper_bimodule_invariant`: Morita classification of right and two-sided `End`-invariant submodules of `M →ₗ[R] N` and non-vacuity witnesses.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Commuting Squares of Linear Maps, Intertwiners, and Span Agreement

`PaperLib.LinearAlgebra.LinearMap.CommutingSquare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LinearMap/CommutingSquare.lean) · 86 public theorems · 11 definitions · 879 lines

Given a commuting square `g ∘ₗ e₁ = e₂ ∘ₗ f` of `R`-linear maps (`f : M →ₗ[R] N`, `g : M' →ₗ[R] N'`, `e₁ : M →ₗ[R] M'`, `e₂ : N →ₗ[R] N'`), the horizontal maps restrict and descend to canonical homomorphisms on kernels (`LinearMap.kerMapOfCompEq`), ranges (`LinearMap.rangeMapOfCompEq`), and—over a ring—cokernels (`LinearMap.cokerMapOfCompEq`). This module establishes functoriality of these induced maps under identity squares and horizontal pasting together with sharp injectivity and surjectivity criteria refining the transport lemmas of `TauCeti.LinearAlgebra.LinearMap.Ker` and `TauCeti.LinearAlgebra.LinearMap.Range`.

**Main declarations**

- `LinearMap.kerMapOfCompEq`, `LinearMap.rangeMapOfCompEq`, `LinearMap.cokerMapOfCompEq`, `LinearMap.kerEquivOfCompEq`, `LinearMap.rangeEquivOfCompEq`, `LinearMap.cokerEquivOfCompEq`: induced `R`-linear maps and isomorphisms on kernels, ranges, and cokernels of a commuting square.
- `LinearMap.injective_kerMapOfCompEq_iff`, `LinearMap.surjective_kerMapOfCompEq_iff`, `LinearMap.surjective_kerMapOfCompEq_iff_of_ker_eq_bot`, `LinearMap.surjective_kerMapOfCompEq_iff_of_injective`, `LinearMap.surjective_cokerMapOfCompEq_iff`, `LinearMap.injective_cokerMapOfCompEq_iff`, `LinearMap.injective_cokerMapOfCompEq_iff_of_surjective`: sharp injectivity and surjectivity characterizations for induced kernel and cokernel maps.
- `LinearMap.IsIntertwining`, `LinearMap.intertwinerSubmodule`: intertwining linear maps between modules equipped with endomorphisms and their bundled `R`-submodule.
- `LinearMap.llcomp_comp_llcomp_eq_id`: postcomposition with a retraction of a section is a retraction of postcomposition with the section.
- `LinearMap.eqOn_sup_span_iff`, `LinearMap.eqOn_iSup_iff_commuting_square`, `LinearMap.eqOn_span_insert_iff`, `LinearMap.eq_iff_eqOn_of_sup_span_eq_top`, `LinearMap.ext_of_eqOn_of_sup_span_eq_top`: agreement of semilinear maps on generated submodules.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Roman 2007](https://doi.org/10.1007/978-0-387-72831-5), *Advanced Linear Algebra*


### Filtered Right Inverses of Linear Maps

`PaperLib.LinearAlgebra.LinearMap.FilteredLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LinearMap/FilteredLift.lean) · 10 public theorems · 8 definitions · 448 lines

Given a linear map `I : W →ₗ[K] V` between modules over a division ring `K` and two antitone flags `W_flag : Fin (m + 1) → Submodule K W` and `N_flag : Fin (m + 1) → Submodule K V` satisfying `(W_flag k).map I = N_flag k` for every `k : Fin (m + 1)` (or more generally `N_flag k ≤ (W_flag k).map I`), this module constructs a filtered linear right inverse `R : N_flag 0 →ₗ[K] W_flag 0` such that `I (R v) = v` for all `v : N_flag 0` and `(R v : W) ∈ W_flag k` whenever `(v : V) ∈ N_flag k`.

**Main declarations**

- `LinearMap.le_map_of_exists_rightInverse_filtered`, `LinearMap.le_map_of_rightInverse_of_map_le`: necessity of `N_flag k ≤ (W_flag k).map I` for any filtered right inverse over an arbitrary semiring.
- `LinearMap.exists_rightInverse_filtered`: existence of a filtered right inverse `R : N_flag 0 →ₗ[K] W_flag 0` over a division ring when `(W_flag k).map I = N_flag k`.
- `LinearMap.exists_rightInverse_filtered_of_le_map`, `LinearMap.exists_rightInverse_filtered_iff`: sharp necessary and sufficient characterization `∀ k, N_flag k ≤ (W_flag k).map I` over a division ring.
- `LinearMap.exists_rightInverse_filtered_top`, `LinearMap.exists_rightInverse_filtered_of_eq_top`, `LinearMap.exists_rightInverse_filtered_top_iff`: ambient-space filtered right inverses `R : V →ₗ[K] W` when `W_flag 0 = ⊤` and `N_flag 0 = ⊤` (or `N_flag 0 = ⊤`).
- `LinearMap.exists_rightInverse_filtered_fin_three_fin_two_real`, `LinearMap.exists_not_rightInverse_filtered_fin_three_fin_two_real`: concrete positive and negative non-vacuity and sharpness witnesses between `Fin 3 → ℝ` and `Fin 2 → ℝ`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Roman 2007](https://doi.org/10.1007/978-0-387-72831-5), *Advanced Linear Algebra*; [Axler 2024](https://doi.org/10.1007/978-3-031-41026-0), *Linear Algebra Done Right*


### Babai–Frankl General-Position Linear Projections of Subspaces

`PaperLib.LinearAlgebra.LinearMap.GeneralPosition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LinearMap/GeneralPosition.lean) · 21 public theorems · 1 definitions · 553 lines

A linear map `φ : V →ₗ[F] W` between vector spaces over a division ring `F` is *in general position* with respect to an indexed family of subspaces `U : ι → Submodule F V` (`LinearMap.InGeneralPositionWith φ U`) when every image `(U i).map φ` achieves the maximum dimension compatible with `U i` and `W`: `Module.finrank F ↥((U i).map φ) = min (Module.finrank F ↥(U i)) (Module.finrank F W)`.

**Main declarations**

- `LinearMap.InGeneralPositionWith`, `LinearMap.inGeneralPositionWith_def`, `LinearMap.inGeneralPositionWith_iff`, `LinearMap.InGeneralPositionWith.apply`, `LinearMap.InGeneralPositionWith.finrank_map_eq_of_le`, `LinearMap.InGeneralPositionWith.finrank_map_eq_right`: definition, unfolding API, and dimension-preservation consequences.
- `LinearMap.InGeneralPositionWith.comp_index`, `LinearMap.InGeneralPositionWith.comp_injective`, `LinearMap.InGeneralPositionWith.comp_injective_left`, `LinearMap.InGeneralPositionWith.of_injective`, `LinearMap.inGeneralPositionWith_comp_linearEquiv_left`, `LinearMap.inGeneralPositionWith_comp_linearEquiv_right`, `LinearMap.inGeneralPositionWith_comp_linearEquiv_right_map`, `LinearMap.inGeneralPositionWith_of_isEmpty`: reindexing, injective composition, injective-map sufficiency, linear-equivalence invariance, and empty-index vacuity.
- `Submodule.finrank_map_inf_eq_finrank_inf`, `Submodule.map_inf_eq_bot_iff_inf_eq_bot`, `LinearMap.InGeneralPositionWith.finrank_map_inf_eq`: Grassmann intersection-dimension and trivial-intersection preservation helpers.
- `LinearMap.exists_inGeneralPositionWith_of_card_lt`, `LinearMap.exists_inGeneralPositionWith_of_mul_lt`, `LinearMap.exists_inGeneralPositionWith`: Babai–Frankl subspace general-position projection theorems under cardinality, product, and infinite-field hypotheses.
- `LinearMap.not_exists_inGeneralPositionWith_zmod_two`, `LinearMap.exists_inGeneralPositionWith_fin_three_rat`: sharpness over `ZMod 2` and positive witness from `Fin 3 → ℚ` to `Fin 2 → ℚ`.

**Sources**: [Matoušek 2010](https://doi.org/10.1090/stml/053), *Thirty-three Miniatures: Mathematical and Algorithmic Applications of Linear Algebra*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Roman 2007](https://doi.org/10.1007/978-0-387-72831-5), *Advanced Linear Algebra*; [Khare 2009](https://doi.org/10.1016/j.laa.2009.06.001), *Vector spaces as unions of proper subspaces*; [Clark 2011](https://doi.org/10.4169/amer.math.monthly.119.01.065), *Covering Numbers in Linear Algebra*


### Locally Cyclic Modules, Endomorphism Commutativity, and Annihilator Inverses

`PaperLib.LinearAlgebra.LinearMap.LocallyCyclic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LinearMap/LocallyCyclic.lean) · 41 public theorems · 4 definitions · 772 lines

An `R`-module `M` over a commutative semiring `R` is *cyclic at an ideal* `q` (`Module.IsCyclicAt`) when some `m : M` generates `M` up to scalar denominators outside `q`: for every `x : M` there exist `s ∉ q` and `a : R` such that `s • x = a • m`. It is *locally cyclic* (`Module.IsLocallyCyclic`) when it is cyclic at every maximal ideal of `R`. Over a commutative ring and prime ideal `p`, cyclicity at `p` is equivalent to `LocalizedModule p.primeCompl M` being a cyclic `Localization p.primeCompl`-module (`Module.isCyclicAt_iff_exists_span_localizedModule_eq_top`). Over `ℤ`, the torsion direct sum `⨁ p : Nat.Primes, ZMod p.1` is locally cyclic yet neither cyclic nor finitely generated, whereas neither `ℤ × ℤ` nor `ℚ` is locally cyclic.

**Main declarations**

- `Module.IsCyclicAt`, `Module.IsLocallyCyclic`: cyclicity at an ideal `q` and local cyclicity at every maximal ideal of `R`.
- `Module.isCyclicAt_iff_exists_span_localizedModule_eq_top`: equivalence between `IsCyclicAt R p M` and cyclicity of `LocalizedModule p.primeCompl M` over `Localization p.primeCompl`.
- `Module.instIsLocallyCyclicIntDirectSumPrimesZMod`, `Module.not_isLocallyCyclic_int_prod`, `Module.not_isLocallyCyclic_int_rat`: non-vacuity and sharpness witnesses over `ℤ`.
- `LinearMap.injective_of_isLocallyCyclic_of_ne_zero`, `LinearMap.eq_of_apply_eq_of_ne_zero`, `LinearMap.injective_applyₗ_of_ne_zero`: homomorphism rigidity on locally cyclic modules.
- `Module.End.commute_of_isLocallyCyclic`, `Module.End.commRingOfIsLocallyCyclic`, `Module.End.instNoZeroDivisorsOfIsLocallyCyclic`, `Module.End.isDomain_iff_nontrivial`: commutativity and domain structure of `Module.End R M`.
- `LinearMap.card_ker_comp_eq_card_inf_mul_card_ker`, `LinearMap.injective_iff_surjective_of_card_eq`: composite-kernel cardinality and finite equal-cardinality bijectivity.
- `LinearMap.existsUnique_comp_eq_lsmul_of_mem_annihilator`, `LinearMap.localizedAwayEquivOfMemAnnihilator`: unique scalar-annihilator inverses and away-localization linear equivalence.

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Locally Linearly Dependent Linear Maps and the Brešar–Meshulam–Šemrl Theorem

`PaperLib.LinearAlgebra.LinearMap.LocallyLinearlyDependent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LinearMap/LocallyLinearlyDependent.lean) · 40 public theorems · 5 definitions · 1,396 lines

This module formalizes locally linearly dependent finite tuples of linear maps `T : Fin d → (U →ₗ[K] V)` between vector spaces over an arbitrary field `K` and proves the Brešar–Meshulam–Šemrl theorem in full generality (for both finite and infinite fields `K` and arbitrary, possibly infinite-dimensional vector spaces `U` and `V`):

1. **Definition, characterizations, and invariance**: `LinearMap.IsLocallyLinearlyDependent`, unfolding and linear-combination/kernel characterizations, degenerate `d = 0` and `d = 1` regimes, global-to-local implication, subfamily embedding, and invariance under index permutations, domain surjections and equivalences, codomain injections and equivalences, and `GL (Fin d) K` basis changes.
2. **Finite-field double counting (`LinearMap.exists_finrank_range_le_of_finite`)**: if every nonzero combination `S α := ∑ i, α i • T i` has infinite-dimensional range or rank at least `d`, extracting `d` linearly independent image vectors per `α ≠ 0` produces a finite-dimensional subspace `U₀ ≤ U` of dimension `m ≥ d` on which double counting `{(u, α) ∈ U₀ × ((Fin d → K) \ {0}) | S α u = 0}` yields `q ^ m * (q - 1) ≤ (q ^ d - 1) * q ^ (m - d) < q ^ m`, a contradiction.
3. **Infinite-field polynomial argument (`LinearMap.exists_finrank_range_le_of_infinite`)**: maximizing `r = finrank K (span K (range (fun i ↦ T i u))) ≤ d - 1` at `u₀ : U`, choosing a basis `I` of `E` of size `r` and `i₀ ∉ I`, forming `S = T i₀ - ∑ i ∈ I, a i • T i` with `S u₀ = 0`, and applying a determinantal-adjugate polynomial identity over `K[X]` along complements of `E` shows `range S ≤ E`, hence `Module.Finite K (range S)` and `finrank K (range S) ≤ r ≤ d - 1`.
4. **Main theorem and corollaries**: `LinearMap.exists_finrank_range_le_of_isLocallyLinearlyDependent`, cardinal `Module.rank` and strict `< d` variants, finite-ambient variant, and the `d = 2` rank-at-most-one specialization.
5. **Separation and sharpness witnesses**: two-operator rank-one family on `ℚ³`, the three-operator cross-product family on `K³` (instantiated over `ℚ` and `ZMod 2`) showing `⨆ i, range (T i) = ⊤` and no combination of rank `≤ 1`, the general-`d` Hankel-shift family proving sharpness of `d - 1` vs `d - 2` for every `d ≥ 2` and every field `K`, and a non-converse pair on `ℚ³`.

**Main declarations**

- `LinearMap.IsLocallyLinearlyDependent`, `LinearMap.isLocallyLinearlyDependent_def`, `LinearMap.isLocallyLinearlyDependent_iff`, `LinearMap.isLocallyLinearlyDependent_iff_sum_smul`, `LinearMap.isLocallyLinearlyDependent_iff_ker_ne_bot`, `LinearMap.not_isLocallyLinearlyDependent_fin_zero`, `LinearMap.isLocallyLinearlyDependent_fin_one_iff`, `LinearMap.IsLocallyLinearlyDependent.of_not_linearIndependent`, `LinearMap.IsLocallyLinearlyDependent.of_exists_eq_zero`, `LinearMap.IsLocallyLinearlyDependent.comp_of_injective`.
- `LinearMap.isLocallyLinearlyDependent_comp_equiv_iff`, `LinearMap.isLocallyLinearlyDependent_comp_surjective_iff`, `LinearMap.isLocallyLinearlyDependent_comp_linearEquiv_iff`, `LinearMap.isLocallyLinearlyDependent_injective_comp_iff`, `LinearMap.isLocallyLinearlyDependent_linearEquiv_comp_iff`, `LinearMap.isLocallyLinearlyDependent_congr_equiv`, `LinearMap.isLocallyLinearlyDependent_matrix_action_iff`, `LinearMap.IsLocallyLinearlyDependent.finrank_span_le`, `LinearMap.isLocallyLinearlyDependent_of_finrank_lt`.
- `LinearMap.exists_finrank_range_le_of_finite`, `LinearMap.exists_finrank_range_le_of_infinite`, `LinearMap.exists_finrank_range_le_of_isLocallyLinearlyDependent`, `LinearMap.exists_rank_range_le_of_isLocallyLinearlyDependent`, `LinearMap.exists_finrank_range_lt_of_isLocallyLinearlyDependent`, `LinearMap.exists_finrank_range_le`, `LinearMap.exists_finrank_range_le_one_of_pair`.
- `LinearMap.lldPairWitness`, `LinearMap.linearIndependent_lldPairWitness`, `LinearMap.isLocallyLinearlyDependent_lldPairWitness`, `LinearMap.finrank_range_lldPairWitness`, `LinearMap.crossProductFamily`, `LinearMap.linearIndependent_crossProductFamily`, `LinearMap.isLocallyLinearlyDependent_crossProductFamily`, `LinearMap.finrank_range_crossProductFamily`, `LinearMap.iSup_range_crossProductFamily`, `LinearMap.hankelShiftFamily`, `LinearMap.linearIndependent_hankelShiftFamily`, `LinearMap.isLocallyLinearlyDependent_hankelShiftFamily`, `LinearMap.range_sum_hankelShiftFamily`, `LinearMap.finrank_range_hankelShiftFamily`, `LinearMap.not_exists_finrank_range_le_hankelShiftFamily`, `LinearMap.nonLldPairWitness`, `LinearMap.not_isLocallyLinearlyDependent_nonLldPairWitness`, `LinearMap.finrank_range_nonLldPairWitness_zero`.

**Sources**: [Roman 2007](https://doi.org/10.1007/978-0-387-72831-5), *Advanced Linear Algebra*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Brešar & Šemrl 1999](https://doi.org/10.1090/s0002-9947-99-02370-3), *On locally linearly dependent operators and derivations*; [Meshulam & Šemrl 2002](https://doi.org/10.2140/pjm.2002.203.441), *Locally linearly dependent operators*


### Generalized Inverses, Von Neumann Regularity, and Coproduct Splittings of Linear Maps

`PaperLib.LinearAlgebra.LinearMap.PseudoInverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LinearMap/PseudoInverse.lean) · 117 public theorems · 14 definitions · 1,004 lines

This module develops inner inverses, reflexive generalized inverses, von Neumann regularity, direct-sum complement parametrizations, coproduct splittings, and dual biproduct equivalences for linear maps, bridging `TauCeti.LinearAlgebra.LinearMap.PseudoInverse`, `TauCeti.LinearAlgebra.LinearMap.Coprod`, and `PaperLib.LinearAlgebra.Dual.SplitExact`.

**Main declarations**

- `LinearMap.IsInnerInverse`, `LinearMap.IsReflexiveInverse`, `LinearMap.IsVonNeumannRegular`, `LinearMap.reflexiveSandwich`, `LinearMap.reflexiveInverseOfIsCompl`, `LinearMap.reflexiveInverseEquivIsComplPair`, `LinearMap.coprodEquivOfIsCompl`, `LinearMap.dualProdEquiv`, `LinearMap.fstProjEnd`.

**Sources**: [Ben-Israel & Greville 2003](https://doi.org/10.1007/b97366), *Generalized Inverses: Theory and Applications*; [Goodearl 1979](https://openalex.org/W1603686988), *Von Neumann Regular Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Penrose 1955](https://doi.org/10.1017/s0305004100030401), *A generalized inverse for matrices*; [von Neumann 1936](https://doi.org/10.1073/pnas.22.12.707), *On Regular Rings*


