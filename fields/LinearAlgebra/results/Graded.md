# Graded

Area `PaperLib.LinearAlgebra.Graded` of DeepMind's PaperLib: 6 modules, 272 public theorems, 52 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Endomorphism` | 37 | Homogeneous Map Parts, Hom Direct-Sum Decompositions, and Graded Endomorphism Algebras |
| `History` | 45 | History Support Calculus, Deterministic Degree Collapse, and Graded Quiver Intertwiners |
| `JordanDegreeType` | 64 | Pre-Jordan Chain Bases and Jordan Degree Type of Graded Nilpotent Endomorphisms |
| `LinearMap` | 50 | Piecewise Restrictions, Universal Hom Equivalences, and Exactness of Graded Linear Maps |
| `Shift` | 49 | Shift Group Calculus, Extension-by-Zero Homogeneity Bridges, and Signed Suspension Equivalences |
| `Splitting` | 27 | Homogeneous Left and Right Inverses and Homogeneous Submodule Retraction Splittings |

### Homogeneous Map Parts, Hom Direct-Sum Decompositions, and Graded Endomorphism Algebras

`PaperLib.LinearAlgebra.Graded.Endomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Graded/Endomorphism.lean) · 37 public theorems · 5 definitions · 678 lines

This module extends the degree-homogeneous linear map infrastructure of `TauCeti.LinearAlgebra.Graded.LinearMap` and `TauCeti.Algebra.Module.GradedModule.HomogeneousPart` from integer-indexed `InternalGrading` carriers to arbitrary degree types and `DirectSum.Decomposition` families:

1. **Homogeneous map parts (`TauCeti.LinearMap.homogeneousPart`)**: for any semiring `R`, decidable index type `ι` with `+`, and internal decompositions `ℳ : ι → Submodule R M` and `𝓝 : ι → Submodule R N`, we assemble the degree-`r` part of `f : M →ₗ[R] N`, establish its projection, orthogonality, additive/group/scalar linearity, and composition-shift calculus, construct the `R`-linear retraction `TauCeti.LinearMap.homogeneousPartProj`, and bridge to `TauCeti.InternalGrading.homogeneousPart`.
2. **Independence and internal direct-sum decompositions of Hom**: we prove `TauCeti.LinearMap.iSupIndep_homogeneousSubmodule` over left-cancellative degree monoids, prove finite support and `DirectSum.IsInternal` under source finite generation or finite piece support, and exhibit sharpness on `⨁ _ : ℤ, ℤ` via `TauCeti.LinearMap.sumToZeroEnd`.
3. **Graded endomorphism monoids and algebras**: on `Module.End R M`, the submodules `TauCeti.LinearMap.homogeneousSubmodule 𝒜 𝒜` carry `SetLike.GradedOne`, `SetLike.GradedMul`, `SetLike.GradedMonoid`, and `SetLike.GradedSMul` instances over commutative degree monoids, and `GradedAlgebra` structures under source finite generation or finite piece support.

**Main declarations**

- `TauCeti.LinearMap.homogeneousPart`, `TauCeti.LinearMap.homogeneousPartProj`, `TauCeti.LinearMap.homogeneousPart_eq_internalGrading`.
- `TauCeti.LinearMap.iSupIndep_homogeneousSubmodule`, `TauCeti.LinearMap.coe_decompose_homogeneousSubmodule`, `TauCeti.LinearMap.isInternal_homogeneousSubmodule_of_finite`, `TauCeti.LinearMap.isInternal_homogeneousSubmodule_of_finite_piece`, `TauCeti.LinearMap.sumToZeroEnd`, `TauCeti.LinearMap.sumToZeroEnd_notMem_iSup_homogeneousSubmodule_summand_int`, `TauCeti.LinearMap.not_isInternal_homogeneousSubmodule_summand_int`.
- `TauCeti.LinearMap.instGradedOneHomogeneousSubmoduleEnd`, `TauCeti.LinearMap.instGradedMulHomogeneousSubmoduleEnd`, `TauCeti.LinearMap.instGradedMonoidHomogeneousSubmoduleEnd`, `TauCeti.LinearMap.instGradedSMulHomogeneousSubmoduleEnd`, `TauCeti.LinearMap.gradedAlgebraEndOfFinite`, `TauCeti.LinearMap.gradedAlgebraEndOfFinitePiece`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Năstăsescu & Van Oystaeyen 2004](https://doi.org/10.1007/b94904), *Methods of Graded Rings*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### History Support Calculus, Deterministic Degree Collapse, and Graded Quiver Intertwiners

`PaperLib.LinearAlgebra.Graded.History` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Graded/History.lean) · 45 public theorems · 6 definitions · 701 lines

This module develops the algebraic support calculus, deterministic degree-transition collapse, and intertwining functoriality of `Quiver.Path.composeLinear`, `Quiver.Path.homogeneousHistory`, and `Quiver.Path.historySupport`:

1. **Algebraic support calculus for `historySupport`**: subadditivity over binary and `Finset` sums, monotonicity under scalar multiplication, exact invariance under torsion-free scalars, `IsSMulRegular` scalars, units, and negation, and difference bounds.
2. **Deterministic path degree transitions and path weights**: recursive transport of an incoming degree along arrow transition maps (`Quiver.Path.pathShift`), the associated canonical degree history (`Quiver.Path.degreesFrom`), additive path weights (`Quiver.Path.pathWeight`), and their concatenation and terminal-degree identities.
3. **Homogeneity of `composeLinear` and collapse of `homogeneousHistory`**: arrow-wise homogeneity implies path-weighted homogeneity of `composeLinear`, and when arrow maps carry each piece `ℳ b i` into `ℳ c (σ e i)`, every homogeneous input `x ∈ ℳ a i₀` concentrates on the single deterministic history `p.degreesFrom σ i₀`, forcing `(p.historySupport T ℳ x).card ≤ 1`.
4. **Intertwining and support invariance under graded quiver morphisms**: quiver representation morphisms compatible with vertex decompositions intertwine `composeLinear` and `homogeneousHistory` (including along injective degree reindexings via `DirectSum.map_decompose_shift`), contract `historySupport`, and preserve `historySupport` exactly when injective at the target vertex, complemented by sharp `card = 1` versus `card = 2` witnesses on `⨁ i : Bool, ℤ`.

**Main declarations**

- `Quiver.Path.historySupport_add_subset`, `Quiver.Path.historySupport_sum_subset`, `Quiver.Path.historySupport_smul_subset`, `Quiver.Path.historySupport_smul_of_smul_eq_zero`, `Quiver.Path.historySupport_smul_of_isSMulRegular`, `Quiver.Path.historySupport_units_smul`, `Quiver.Path.historySupport_neg`, `Quiver.Path.historySupport_sub_subset`: algebraic support bounds and invariances for `Quiver.Path.historySupport`.
- `Quiver.Path.pathShift`, `Quiver.Path.degreesFrom`, `Quiver.Path.pathWeight`: deterministic endpoint degree shifts, canonical path degree histories, and additive path weights, together with `Quiver.Path.terminalDegree_degreesFrom`, `Quiver.Path.degreesComp_degreesFrom`, and `Quiver.Path.pathShift_add_eq`.
- `Quiver.Path.composeLinear_mem_of_mapsTo`, `Quiver.Path.isHomogeneous_composeLinear`, `Quiver.Path.homogeneousHistory_degreesFrom_apply_of_mem`, `Quiver.Path.homogeneousHistory_eq_zero_of_ne_degreesFrom`, `Quiver.Path.homogeneousHistory_apply_of_mem`, `Quiver.Path.historySupport_eq_ite_degreesFrom_of_mem`, `Quiver.Path.card_historySupport_le_one_of_mem`: homogeneity of `composeLinear` and collapse of `homogeneousHistory` on homogeneous inputs.
- `Quiver.Path.Degrees.map`, `Quiver.Path.composeLinear_intertwine`, `Quiver.Path.homogeneousHistory_intertwine_reindex`, `Quiver.Path.homogeneousHistory_intertwine`, `Quiver.Path.historySupport_intertwine_subset`, `Quiver.Path.historySupport_intertwine_of_injective`, `Quiver.Path.historySupport_map_linearEquiv`: intertwining and support invariance under graded quiver representation morphisms.
- `Quiver.Path.exists_card_historySupport_eq_one_summand_int`, `Quiver.Path.exists_card_historySupport_eq_two_summand_int`: non-degenerate `card = 1` and `card = 2` witnesses on `⨁ i : Bool, ℤ`.

**Sources**: [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Năstăsescu & Van Oystaeyen 2004](https://doi.org/10.1007/b94904), *Methods of Graded Rings*


### Pre-Jordan Chain Bases and Jordan Degree Type of Graded Nilpotent Endomorphisms

`PaperLib.LinearAlgebra.Graded.JordanDegreeType` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Graded/JordanDegreeType.lean) · 64 public theorems · 26 definitions · 1,426 lines

Extends `TauCeti.LinearAlgebra.End.JordanChain` to pre-Jordan chain bases and homogeneous nilpotent endomorphisms on internally graded modules and vector spaces:

1. `Module.End.PreJordanChainBasis`: chain bases `(f ^ j) (head i)` (`j < len i`) with tail closure `(f ^ len i) (head i) ∈ span { (f ^ j) (head r) | len i ≤ j }`, giving `range_pow` without `[Finite ι]`, `isNilpotent`, `partition`, and `jordanPartition_eq`.
2. Homogeneous chains (`pieceBasis`) and IMMM Lemma 2.2(iii) length- and degree-preserving upgrades (`PreJordanChainBasis.toJordanChainBasis`, `PreJordanChainBasis.IsHomogeneous.toJordanChainBasis`).
3. Existence of homogeneous Jordan-chain bases, `Module.End.jordanDegreeType`, IMMM Lemma 2.2(iv) multiplicity formulas, graded invariance, and concrete `[Nontrivial]` witnesses over `ℚ`.

**Main declarations**

- `Module.End.PreJordanChainBasis`, `Module.End.PreJordanChainBasis.basis`, `Module.End.JordanChainBasis.toPreJordanChainBasis`, `Module.End.PreJordanChainBasis.range_pow`, `Module.End.PreJordanChainBasis.isNilpotent`, `Module.End.PreJordanChainBasis.partition`, `Module.End.PreJordanChainBasis.jordanPartition_eq`.
- `Module.End.PreJordanChainBasis.IsHomogeneous`, `Module.End.JordanChainBasis.IsHomogeneous`, `Module.End.PreJordanChainBasis.pieceBasis`, `Module.End.JordanChainBasis.pieceBasis`, `Module.End.PreJordanChainBasis.toJordanChainBasis`, `Module.End.PreJordanChainBasis.IsHomogeneous.toJordanChainBasis`.
- `Module.End.exists_homogeneous_jordanChainBasis`, `Module.End.jordanDegreeType`, `Module.End.JordanChainBasis.jordanDegreeType_eq`, `Module.End.PreJordanChainBasis.jordanDegreeType_eq`, `Module.End.map_fst_jordanDegreeType_eq_jordanPartition_parts`, `Module.End.finrank_piece_eq_sum_jordanDegreeType`, `Module.End.finrank_piece_nat_one_eq_card_jordanDegreeType`, `Module.End.jordanDegreeType_conj`, `Module.End.jordanDegreeType_eq_of_graded_equiv`, `Module.End.witnessGradingA`, `Module.End.witnessGradingB`, `Module.End.witnessEndA`, `Module.End.witnessEndB`, `Module.End.witnessPreJordan`.

**Sources**: [Harima, Maeno, Morita et al. 2013](https://doi.org/10.1007/978-3-642-38206-2), *Lefschetz Properties*; [Năstăsescu & Van Oystaeyen 2004](https://doi.org/10.1007/b94904), *Methods of Graded Rings*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Piecewise Restrictions, Universal Hom Equivalences, and Exactness of Graded Linear Maps

`PaperLib.LinearAlgebra.Graded.LinearMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Graded/LinearMap.lean) · 50 public theorems · 7 definitions · 838 lines

This module develops the degreewise restriction and assembly calculus for homogeneous linear maps (`TauCeti.LinearMap.IsHomogeneous`), upgrades piecewise restriction and assembly to universal additive and linear Hom-equivalences on `TauCeti.LinearMap.homogeneousSubmodule`, and establishes sharp degreewise injectivity, surjectivity, arbitrary-degree `LinearEquiv` invertibility, and exactness criteria, together with concrete `[Nontrivial]` witnesses over `ℤ`.

**Main declarations**

- `LinearMap.IsHomogeneous.restrictPiece`: computable degree-`p` piece restriction `𝒜 p →ₗ[R] ℬ (p + q)` of a degree-`q` homogeneous linear map, with `restrictPiece_def`, `coe_restrictPiece_apply`, `subtype_comp_restrictPiece`, `restrictPiece_zero`, `restrictPiece_add`, `restrictPiece_smul`, `coe_restrictPiece_id_apply`, and `coe_restrictPiece_comp_apply`.
- `LinearMap.homogeneousFromPieces`: assembly of a family of piece homomorphisms `∀ p : ι, ℳ p →ₗ[R] ℬ (p + q)` into `M →ₗ[R] N` along an internal direct-sum decomposition `ℳ`, with `homogeneousFromPieces_def`, `homogeneousFromPieces_apply_coe`, `homogeneousFromPieces_of_mem`, `isHomogeneous_homogeneousFromPieces`, `restrictPiece_homogeneousFromPieces`, and `homogeneousFromPieces_restrictPiece`.
- `LinearMap.homogeneousSubmoduleAddEquiv`, `LinearMap.homogeneousSubmoduleLinearEquiv`: universal additive equivalence (over an arbitrary semiring `R`) and `R`-linear equivalence (over a commutative semiring `R`) identifying `TauCeti.LinearMap.homogeneousSubmodule ℳ ℬ q` with `∀ p : ι, ℳ p →ₗ[R] ℬ (p + q)`.
- `LinearMap.IsHomogeneous.injective_restrictPiece`, `LinearMap.IsHomogeneous.injective_of_restrictPiece`, `LinearMap.IsHomogeneous.injective_iff`, `LinearMap.IsHomogeneous.injective_iff_of_decomposition`, `LinearMap.IsHomogeneous.surjective_iff`, `LinearMap.IsHomogeneous.surjective_iff_of_addGroup`: degreewise injectivity and surjectivity characterizations.
- `LinearMap.IsHomogeneous.linearEquiv_symm_neg`, `LinearMap.isHomogeneous_linearEquiv_symm_iff`, `LinearMap.IsHomogeneous.pieceLinearEquiv`: degree-`(-q)` homogeneity of the inverse of a degree-`q` homogeneous linear equivalence over an additive group `ι` and induced piece isomorphisms `ℳ p ≃ₗ[R] 𝓝 (p + q)`.
- `LinearMap.IsHomogeneous.exact_iff`, `LinearMap.IsHomogeneous.exact_iff_of_addGroup`: degreewise exactness criteria for composable homogeneous linear maps.
- `LinearMap.natRightShift`, `LinearMap.natMixedMap`: concrete positive, negative, and boundary-sharpness witnesses on `⨁ _ : ℕ, ℤ`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Năstăsescu & Van Oystaeyen 2004](https://doi.org/10.1007/b94904), *Methods of Graded Rings*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Shift Group Calculus, Extension-by-Zero Homogeneity Bridges, and Signed Suspension Equivalences

`PaperLib.LinearAlgebra.Graded.Shift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Graded/Shift.lean) · 49 public theorems · 5 definitions · 812 lines

This module completes the algebraic calculus of shifted gradings `TauCeti.Graded.shift`, the extension-by-zero bridge `TauCeti.Graded.extendByZero` from $\mathbb{N}$-indexed to $\mathbb{Z}$-indexed gradings, and the signed suspension linear equivalences on multilinear maps:

1. **Shift group action, internal decompositions, and homogeneous map submodules**: cancellation, injectivity, supremum/independence/internal-sum invariance (`TauCeti.Graded.iSup_shift`, `TauCeti.Graded.iSupIndep_shift_iff`, `TauCeti.Graded.isInternal_shift_iff`), shifted `DirectSum.Decomposition` projections (`TauCeti.Graded.coe_decompose_shift`), homogeneous subobject invariance (`TauCeti.Graded.isHomogeneous_submodule_shift_iff`), and shifted `homogeneousSubmodule` identities for linear and multilinear maps.
2. **Extension-by-zero lattice, decomposition, and homogeneity bridges**: monotonicity, supremum and `iSupIndep` preservation (`TauCeti.Graded.iSup_extendByZero`, `TauCeti.Graded.iSupIndep_extendByZero_iff`), homogeneous component formulas on `extendByZero`, and exact linear and multilinear `IsHomogeneous` characterizations across nonnegative and arbitrary signed degrees (`TauCeti.LinearMap.isHomogeneous_extendByZero_iff`, `TauCeti.LinearMap.isHomogeneous_extendByZero_neg_one_iff`, `TauCeti.MultilinearMap.isHomogeneous_extendByZero_natCast_iff`).
3. **Koszul sign identities and signed suspension linear equivalences**: zero, involution, negation, and disjoint-union multiplicativity identities for `MultilinearMap.koszulSign`, degree-zero collapse of `MultilinearMap.signedOneSlot`, the involutive linear automorphism `MultilinearMap.suspendLinearEquiv`, the shifted-to-unshifted homogeneous submodule equivalence `TauCeti.MultilinearMap.suspendHomogeneousSubmoduleEquiv`, and non-degenerate witnesses over $\mathbb{Z}$ and $\mathbb{Z} \times \mathbb{Z}$.

**Main declarations**

- `TauCeti.Graded.shift_neg_cancel_right`, `TauCeti.Graded.shift_neg_cancel_left`, `TauCeti.Graded.shift_injective`, `TauCeti.Graded.shift_eq_iff`: group-action cancellation and injectivity of `TauCeti.Graded.shift`.
- `TauCeti.InternalGrading.shift_piece_eq_graded_shift`: piece-family bridge between `TauCeti.InternalGrading.shift` and `TauCeti.Graded.shift`.
- `TauCeti.Graded.iSup_shift`, `TauCeti.Graded.iSupIndep_shift_iff`, `TauCeti.Graded.isInternal_shift_iff`, `TauCeti.Graded.decompositionShift`, `TauCeti.Graded.coe_decompose_shift`, `TauCeti.Graded.isHomogeneous_submodule_shift_iff`: internal direct-sum decompositions and homogeneous subobjects under degree shifts.
- `TauCeti.LinearMap.homogeneousSubmodule_shift_source`, `TauCeti.LinearMap.homogeneousSubmodule_shift`, `TauCeti.LinearMap.homogeneousSubmodule_shift_source_target`, `TauCeti.MultilinearMap.homogeneousSubmodule_shift`, `TauCeti.MultilinearMap.homogeneousSubmodule_shift_const`: degree translation of homogeneous linear and multilinear map submodules.
- `TauCeti.Graded.extendByZero_of_nonneg`, `TauCeti.Graded.extendByZero_bot`, `TauCeti.Graded.extendByZero_mono`, `TauCeti.Graded.iSup_extendByZero`, `TauCeti.Graded.iSupIndep_extendByZero_iff`, `TauCeti.Graded.decompositionExtendByZero`, `TauCeti.Graded.coe_decompose_extendByZero_natCast`, `TauCeti.Graded.coe_decompose_extendByZero_of_neg`, `TauCeti.Graded.isHomogeneous_submodule_extendByZero_iff`: lattice and decomposition API for `TauCeti.Graded.extendByZero`.
- `TauCeti.LinearMap.isHomogeneous_extendByZero_iff`, `TauCeti.LinearMap.isHomogeneous_extendByZero_natCast_iff`, `TauCeti.LinearMap.homogeneousSubmodule_extendByZero_natCast`, `TauCeti.LinearMap.isHomogeneous_extendByZero_neg_one_iff`, `TauCeti.MultilinearMap.isHomogeneous_extendByZero_natCast_iff`, `TauCeti.MultilinearMap.homogeneousSubmodule_extendByZero_natCast`: signed and nonnegative homogeneity bridges on `TauCeti.Graded.extendByZero`.
- `MultilinearMap.koszulSign_zero_left`, `MultilinearMap.koszulSign_zero_right`, `MultilinearMap.koszulSign_mul_self`, `MultilinearMap.koszulSign_neg_left`, `MultilinearMap.koszulSign_sum_elim`, `MultilinearMap.signedOneSlot_zero_degree`: algebraic calculus of `MultilinearMap.koszulSign` and `MultilinearMap.signedOneSlot`.
- `MultilinearMap.suspendLinearEquiv`, `TauCeti.MultilinearMap.suspendHomogeneousSubmoduleEquiv`: bundled linear equivalences for signed suspension of multilinear operations.
- `MultilinearMap.exists_koszulSign_eq_neg_one_int`, `MultilinearMap.exists_koszulSign_eq_one_of_ne_zero_int`, `TauCeti.LinearMap.exists_isHomogeneous_extendByZero_neg_one_prod_int`, `TauCeti.LinearMap.exists_not_isHomogeneous_extendByZero_neg_one_prod_int`: non-degenerate witnesses over $\mathbb{Z}$ and $\mathbb{Z} \times \mathbb{Z}$.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Năstăsescu & Van Oystaeyen 2004](https://doi.org/10.1007/b94904), *Methods of Graded Rings*


### Homogeneous Left and Right Inverses and Homogeneous Submodule Retraction Splittings

`PaperLib.LinearAlgebra.Graded.Splitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Graded/Splitting.lean) · 27 public theorems · 3 definitions · 457 lines

This module extends `TauCeti.LinearAlgebra.Graded.Splitting` and bridges `TauCeti.LinearMap.homogeneousPart` (`PaperLib.LinearAlgebra.Graded.Endomorphism`) with bundled submodule retraction splittings (`PaperLib.LinearAlgebra.Quotient.Splitting`) and induced homogeneous piece decompositions (`PaperLib.Algebra.DirectSum.Quotient`):

1. **Homogeneous right and left inverses over arbitrary degree groups**: surjective degree-`r` homogeneous linear maps onto projective targets admit degree-`(-r)` homogeneous right inverses, and any ungraded linear left inverse `p₀` to a degree-`r` homogeneous map homogenizes to a degree-`(-r)` homogeneous left inverse `homogeneousPart 𝓝 ℳ p₀ (-r)`.
2. **Degree-zero homogenization of submodule retraction splittings**: for any homogeneous submodule `U : Submodule R M` over a semiring `R` and additive monoid `ι`, `RetractionSplitting.homogenize` projects any ungraded retraction splitting onto its degree-`0` homogeneous part into `U.homogeneousPiece ℳ`, yielding a homogeneous kernel submodule (`IsCompl U ...` over rings) and projective quotient splittings over rings.
3. **Shearing retraction witness**: on `R × R` and `ℤ × ℤ` graded in degrees `0` and `1`, the inhomogeneous retraction `(a, b) ↦ (a + b, 0)` onto the first coordinate factor homogenizes in degree `0` to `(a, b) ↦ (a, 0)`.

**Main declarations**

- `TauCeti.LinearMap.IsHomogeneous.exists_rightInverse_of_projective`, `TauCeti.LinearMap.IsHomogeneous.homogeneousPart_comp_eq_id`, `TauCeti.LinearMap.IsHomogeneous.exists_leftInverse`.
- `Submodule.isHomogeneous_subtype_homogeneousPiece`, `Submodule.isRetractionSplitting_homogeneousPart_zero`, `Submodule.RetractionSplitting.homogenize`, `Submodule.RetractionSplitting.isHomogeneous_ker_homogenize`, `Submodule.RetractionSplitting.isCompl_and_isHomogeneous_ker_homogenize`, `Submodule.exists_homogeneous_retractionSplitting_of_projective`, `Submodule.exists_isCompl_isHomogeneous_of_projective`.
- `Submodule.prodBidegreePiece`, `Submodule.shearedInlRetraction`, `Submodule.exists_inhomogeneous_retractionSplitting_homogenize_prod`, `Submodule.coe_homogenize_shearedInlRetraction_int_apply`.

**Sources**: [Năstăsescu & Van Oystaeyen 2004](https://doi.org/10.1007/b94904), *Methods of Graded Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


