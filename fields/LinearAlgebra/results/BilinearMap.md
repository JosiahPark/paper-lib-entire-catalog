# Bilinear Map

Area `PaperLib.LinearAlgebra.BilinearMap` of DeepMind's PaperLib: 9 modules, 269 public theorems, 41 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BaseChange` | 41 | Asymmetric scalar extension and universal base-change equivalence for bilinear maps |
| `Flat` | 61 | Flat Bilinear Maps and Moore's Nullity and Diagonalization Theorems |
| `GramCongruence` | 19 | Gram matrices, one-sided composition, base change, and determinant congruence |
| `Hopf` | 17 | The Bilinear Hopf Lemma |
| `HurwitzRadon` | 42 | Nonsingular Bilinear Maps, Hurwitz–Radon Matrix Families, and Bitwise Disjointness |
| `IntLinear` | 39 | Biadditive pairings as natural-number and integer bilinear maps |
| `Multilinear` | 23 | Equivalences between two-variable multilinear, alternating, and bilinear maps |
| `Quotient` | 20 | Quotient descent, kernels, and separation criteria for bilinear and sesquilinear maps |
| `Sum` | 7 | Sesquilinear and finitely supported expansions of bilinear maps |

### Asymmetric scalar extension and universal base-change equivalence for bilinear maps

`PaperLib.LinearAlgebra.BilinearMap.BaseChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearMap/BaseChange.lean) · 41 public theorems · 4 definitions · 498 lines

Given a commutative semiring `R`, a commutative `R`-algebra `A`, and `R`-modules `M₁`, `M₂`, `P`, we construct the scalar extension `LinearMap.baseChange₂ A B` of an asymmetric `R`-bilinear map `B : M₁ →ₗ[R] M₂ →ₗ[R] P` to an `A`-bilinear map `(A ⊗[R] M₁) →ₗ[A] (A ⊗[R] M₂) →ₗ[A] (A ⊗[R] P)`. When `M₁ = M₂`, this recovers `LinearMap.BilinMap.baseChange`. It commutes with flipping, `R`-linear pre- and post-composition, scalar algebra homomorphisms `A →ₐ[R] A'`, and specialization at `1 ⊗ₜ m`.

**Main declarations**

- `LinearMap.baseChange₂`, `LinearMap.baseChange₂_def`, `LinearMap.baseChange₂_tmul`, `LinearMap.eq_baseChange₂_iff`: asymmetric scalar extension of bilinear maps and its pure-tensor characterization.
- `LinearMap.baseChange₂_zero`, `LinearMap.baseChange₂_add`, `LinearMap.baseChange₂_smul`, `LinearMap.baseChange₂_neg`, `LinearMap.baseChange₂_sub`: linearity of `LinearMap.baseChange₂`.
- `LinearMap.BilinMap.baseChange_eq_baseChange₂`, `LinearMap.baseChange₂_flip`, `LinearMap.BilinMap.baseChange_flip`, `LinearMap.baseChange₂_compl₁₂`, `LinearMap.baseChange₂_compr₂`, `LinearMap.rTensor_baseChange₂_apply`, `LinearMap.baseChange₂_one_tmul`, `LinearMap.baseChange₂_tmul_one`: naturality, flip, and specialization identities for asymmetric and homogeneous base change.
- `LinearMap.liftBaseChange₂`, `LinearMap.liftBaseChange₂_def`, `LinearMap.liftBaseChange₂_tmul`, `LinearMap.eq_liftBaseChange₂_iff`, `LinearMap.liftBaseChange₂_zero`, `LinearMap.liftBaseChange₂_add`, `LinearMap.liftBaseChange₂_smul`, `LinearMap.liftBaseChange₂_neg`, `LinearMap.liftBaseChange₂_sub`: lifted asymmetric scalar extension into an `A`-module and its linearity rules.
- `LinearMap.liftBaseChange₂Equiv`, `LinearMap.liftBaseChange₂Equiv_apply`, `LinearMap.liftBaseChange₂Equiv_symm_apply`, `LinearMap.BilinMap.liftBaseChange_eq_liftBaseChange₂`, `LinearMap.BilinMap.liftBaseChangeEquiv`, `LinearMap.BilinMap.liftBaseChangeEquiv_apply`, `LinearMap.BilinMap.liftBaseChangeEquiv_symm_apply`: universal `A`-linear equivalences for asymmetric and homogeneous lifted scalar extensions.
- `LinearMap.liftBaseChange₂_flip`, `LinearMap.BilinMap.liftBaseChange_flip`, `LinearMap.liftBaseChange₂_compl₁₂`, `LinearMap.BilinMap.liftBaseChange_compl₁₂`, `LinearMap.compr₂_liftBaseChange₂`, `LinearMap.BilinMap.compr₂_liftBaseChange`, `LinearMap.liftBaseChange₂_eq_compr₂_baseChange₂`: compatibility of lifted scalar extension with flipping, precomposition, `A`-linear postcomposition, and `LinearMap.baseChange₂`.
- `LinearMap.BilinMap.liftBaseChange_isSymm`, `LinearMap.IsAlt.liftBaseChange`, `LinearMap.IsAlt.baseChange`: preservation of symmetry and alternativity under base change.
- `LinearMap.exists_liftBaseChange₂_ne_zero`, `LinearMap.exists_isAlt_baseChange_ne_zero`: non-vacuity witnesses over `ℤ` and `ℚ`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; Bourbaki 2007, *Algèbre. Chapitre IX*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Flat Bilinear Maps and Moore's Nullity and Diagonalization Theorems

`PaperLib.LinearAlgebra.BilinearMap.Flat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearMap/Flat.lean) · 61 public theorems · 10 definitions · 1,407 lines

Flags: 1 formalization caveat

This module develops the linear-algebraic theory of **flat** `ℝ`-bilinear maps `β : V₁ →ₗ[ℝ] V₂ →ₗ[ℝ] W` into real inner product spaces `W`, introduced by J. D. Moore (1977) in the study of isometric immersions of Riemannian manifolds of constant sectional curvature via the Gauss equation.

**Main declarations**

- `LinearMap.bilinSpan`, `LinearMap.apply_mem_bilinSpan`, `LinearMap.bilinSpan_le_iff`, `LinearMap.bilinSpan_flip`, `LinearMap.bilinCodRestrict`, `LinearMap.bilinSpanRestrict`: the image span `𝒮(β) ≤ W` of a bilinear map `β` and its codomain restrictions.
- `LinearMap.IsFlatBilin`, `LinearMap.isFlatBilin_def`, `LinearMap.IsFlatBilin.flip`, `LinearMap.IsFlatBilin.domRestrict₁₂`, `LinearMap.IsFlatBilin.codRestrict`, `LinearMap.IsFlatBilin.codRestrict₂`: flat `ℝ`-bilinear maps into real inner product spaces and permanence under flipping and domain/codomain restrictions.
- `LinearMap.maxRightRank`, `LinearMap.le_maxRightRank`, `LinearMap.exists_finrank_range_flip_eq_maxRightRank`, `LinearMap.maxRightRank_le_finrank_left`, `LinearMap.maxRightRank_le_finrank_bilinSpan`: maximum right-evaluation rank `r(β)` and its attainment and dimension bounds.
- `LinearMap.regularRightSet`, `LinearMap.regularRightSet_nonempty`, `LinearMap.isOpen_regularRightSet`, `LinearMap.dense_regularRightSet`: the set `Re(β)` of right regular elements, its algebraic nonemptiness, and openness and density on finite-dimensional Hausdorff topological real vector spaces.
- `LinearMap.IsFlatBilin.apply_mem_orthogonal_range_flip_of_mem_ker_flip`, `LinearMap.IsFlatBilin.ker_flip_eq_ker_of_mem_regularRightSet`, `LinearMap.IsFlatBilin.maxRightRank_add_finrank_ker_eq_finrank`: equality `ker β^{z₀} = ker β` at regular elements `z₀ ∈ Re(β)` and the rank-nullity identity `r(β) + dim ker β = dim V₁`.
- `LinearMap.IsFlatBilin.sub_finrank_bilinSpan_le_finrank_ker`, `LinearMap.IsFlatBilin.sub_finrank_le_finrank_ker`, `LinearMap.IsFlatBilin.finrank_le_finrank_ker_add_finrank_bilinSpan`, `LinearMap.IsFlatBilin.sub_finrank_bilinSpan_le_finrank_ker_flip`, `LinearMap.IsFlatBilin.sub_finrank_le_finrank_ker_flip`, `LinearMap.IsFlatBilin.finrank_le_finrank_ker_flip_add_finrank_bilinSpan`: **Moore's Nullity Inequality** for left and right kernels of flat bilinear maps.
- `LinearMap.IsFlatBilin.finrank_bilinSpan_eq_finrank`, `LinearMap.IsFlatBilin.regularRightEquiv`, `LinearMap.IsFlatBilin.regularEnd`, `LinearMap.IsFlatBilin.isSymmetric_regularEnd`, `LinearMap.IsFlatBilin.commute_regularEnd`, `LinearMap.IsFlatBilin.exists_orthonormal_diag_basis`: **Moore's Diagonalization Theorem** for symmetric flat bilinear maps with trivial kernel and `dim 𝒮(γ) ≤ dim V`.
- `LinearMap.diagFlatBilin`, `LinearMap.nonFlatCounterexampleBilin`: positive diagonal witness on `EuclideanSpace ℝ (Fin 2)` and non-flat `ℝ³ × ℝ² → ℝ²` sharpness counterexample to Moore's nullity inequality.

**Sources**: [Kobayashi & Nomizu 1996](https://openalex.org/W1481420904), *Foundations of Differential Geometry*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Moore 1977](https://doi.org/10.1215/s0012-7094-77-04421-0), *Submanifolds of constant positive curvature I*


### Gram matrices, one-sided composition, base change, and determinant congruence

`PaperLib.LinearAlgebra.BilinearMap.GramCongruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearMap/GramCongruence.lean) · 19 public theorems · 0 definitions · 439 lines

Extending `TauCeti.LinearAlgebra.BilinearMap.GramCongruence`, this file develops the algebra of codomain-valued Gram matrices `LinearMap.toMatrix₂Aux` for bilinear and sesquilinear maps:

1. Transposition under `LinearMap.flip`, entrywise postcomposition under `LinearMap.compr₂`, the basis criterion for symmetry (`B.flip = B`), and diagonal vanishing and skew-symmetry for alternating maps (`LinearMap.IsAlt`).
2. One-sided precomposition laws (`LinearMap.comp` and `LinearMap.compl₂`) for `R`-bilinear maps valued in a possibly noncommutative `R`-algebra `S`, together with Gram matrix compatibility under scalar extension (`LinearMap.liftBaseChange₂`, `LinearMap.BilinMap.liftBaseChange`, `LinearMap.baseChange₂`, and `LinearMap.BilinMap.baseChange`) along pure-tensor families and base-changed bases `Module.Basis.baseChange`.
3. The general change-of-basis congruence scaling law for Gram determinants over a commutative ring `R` with values in a commutative `R`-algebra `S`, and the basis-invariance (across arbitrary finite index types) of invertibility of the Gram determinant in `S`.

**Main declarations**

- `LinearMap.toMatrix₂Aux_flip`, `LinearMap.toMatrix₂Aux_compr₂`: transposition of Gram matrices under `LinearMap.flip` and entrywise mapping under `LinearMap.compr₂`.
- `LinearMap.flip_eq_self_iff_transpose_toMatrix₂Aux_eq`: characterization of symmetric `R`-bilinear maps via transposition of their Gram matrix in a basis.
- `LinearMap.IsAlt.toMatrix₂Aux_diag`, `LinearMap.IsAlt.transpose_toMatrix₂Aux`: diagonal vanishing and skew-symmetry of Gram matrices of alternating maps.
- `LinearMap.toMatrix₂Aux_comp`, `LinearMap.toMatrix₂Aux_compl₂`: left and right one-sided precomposition formulas for Gram matrices valued in a possibly noncommutative `R`-algebra `S`.
- `LinearMap.toMatrix₂Aux_liftBaseChange₂_one_tmul`, `LinearMap.toMatrix₂Aux_liftBaseChange₂_baseChange_basis`, `LinearMap.BilinMap.toMatrix₂Aux_liftBaseChange_one_tmul`, `LinearMap.BilinMap.toMatrix₂Aux_liftBaseChange_baseChange_basis`: invariance of Gram matrices under lifted scalar extension along `1 ⊗ₜ v` and `Module.Basis.baseChange`.
- `LinearMap.toMatrix₂Aux_baseChange₂_one_tmul`, `LinearMap.toMatrix₂Aux_baseChange₂_baseChange_basis`, `LinearMap.BilinMap.toMatrix₂Aux_baseChange_one_tmul`, `LinearMap.BilinMap.toMatrix₂Aux_baseChange_baseChange_basis`: Gram matrices of scalar-extended bilinear maps via entrywise `TensorProduct.mk R A P 1`.
- `LinearMap.det_toMatrix₂Aux_basis_change`, `LinearMap.isUnit_det_toMatrix₂Aux_iff`: squared coordinate-determinant scaling of Gram determinants under basis change and basis-invariance of `IsUnit` of the Gram determinant across finite bases.
- `LinearMap.exists_det_toMatrix₂Aux_basis_change_ne`, `LinearMap.exists_symm_and_isAlt_toMatrix₂Aux`: non-vacuity witnesses on rank-2 free modules over `ℚ` and `ℤ`.

**Sources**: Bourbaki 2007, *Algèbre. Chapitre IX*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### The Bilinear Hopf Lemma

`PaperLib.LinearAlgebra.BilinearMap.Hopf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearMap/Hopf.lean) · 17 public theorems · 6 definitions · 632 lines

This module constructs the affine Segre coordinate subalgebra `Algebra.segreSubalgebra` and its irrelevant ideal `Algebra.segreIrrelevantIdeal`, establishes its maximality and the explicit lower bound `r + s - 1 ≤ (segreIrrelevantIdeal K r s).height` via a strict chain of prime contractions, and proves the **Bilinear Hopf Lemma** (`LinearMap.BilinMap.finrank_add_sub_one_le_of_eq_zero_imp`) together with its homogeneous specialization, algebra-multiplication corollary, and sharpness witnesses.

**Main declarations**

- `Algebra.segreSubalgebra`, `Algebra.segreGen`, `Algebra.segrePolyHom`: the `K`-subalgebra of `MvPolynomial (Fin r ⊕ Fin s) K` generated by `{X (.inl i) * X (.inr j)}`, its generators, and the canonical surjection from `MvPolynomial (Fin r × Fin s) K`.
- `Algebra.segreIrrelevantIdeal`, `Algebra.isMaximal_segreIrrelevantIdeal`, `Algebra.natCast_add_sub_one_le_height_segreIrrelevantIdeal`: the irrelevant ideal of the Segre subalgebra, its maximality over a field, and the height lower bound `r + s - 1`.
- `LinearMap.BilinMap.finrank_add_sub_one_le_of_eq_zero_imp`: the Bilinear Hopf Lemma over an algebraically closed field `K`: if `B : V →ₗ[K] W →ₗ[K] U` has no nonzero vectors `v, w` with `B v w = 0`, then `Module.finrank K V + Module.finrank K W - 1 ≤ Module.finrank K U`.
- `LinearMap.BilinMap.two_mul_finrank_sub_one_le_of_eq_zero_imp`: specialization to `W = V`.
- `Submodule.finrank_add_sub_one_le_mul`: dimension lower bound for products of nonzero finite-dimensional subspaces in an algebra without zero divisors over an algebraically closed field.
- `LinearMap.BilinMap.exists_bilinear_degreeLT_algebraicClosure_rat`, `LinearMap.BilinMap.exists_bilinear_real_complex_not_finrank_add_sub_one_le`, `LinearMap.BilinMap.exists_bilinear_not_finrank_add_sub_one_le_algebraicClosure_rat`: positive tightness witness and sharpness counterexamples for algebraic closure and zero divisors.

**Sources**: [Arbarello, Cornalba, Griffiths & Harris 1985](https://doi.org/10.1007/978-1-4757-5323-3), *Geometry of Algebraic Curves*; [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*


### Nonsingular Bilinear Maps, Hurwitz–Radon Matrix Families, and Bitwise Disjointness

`PaperLib.LinearAlgebra.BilinearMap.HurwitzRadon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearMap/HurwitzRadon.lean) · 42 public theorems · 11 definitions · 956 lines

This module extends the canonical Hurwitz–Radon function `TauCeti.radonHurwitz` (from `PaperLib.AlgebraicTopology.Sphere.RadonHurwitz`) with odd-power evaluation, dyadic ceiling bounds (`2 ^ Nat.clog 2 (TauCeti.radonHurwitz d)`), and pairwise bitwise-AND (`&&&`) disjointness identities; introduces **nonsingular bilinear maps** `LinearMap.IsNonsingularBilin`; constructs a **Hurwitz–Radon matrix family** `Matrix.IsHurwitzRadonFamily` of `TauCeti.radonHurwitz d - 1` real `d × d` matrices in every positive dimension `d ≥ 1` via Pauli/Kronecker Clifford extensions; bridges matrix Hurwitz–Radon families to operator Hurwitz–Radon families `TauCeti.IsHurwitzRadonFamily`; and establishes norm multiplicativity and nonsingularity of the induced Euclidean bilinear map `Matrix.hurwitzRadonBilin : ℝ^(r + 1) × ℝ^d → ℝ^d`.

**Main declarations**

- `Nat.radonHurwitz_eq_of_odd_mul_two_pow`, `Nat.radonHurwitz_lt_two_pow_padicValNat_succ`, `Nat.two_pow_clog_radonHurwitz_le_two_pow_padicValNat_succ`, `Nat.radonHurwitz_le_two_pow_clog`, `Nat.two_pow_clog_radonHurwitz_sub_add_one_le`, `Nat.two_pow_clog_radonHurwitz_sixteen`, `Nat.land_two_mul_radonHurwitz_sub_one`, `Nat.land_two_pow_clog_sub_radonHurwitz_sub_one`, `Nat.land_two_pow_clog_sub_radonHurwitz_two_mul`: odd-power evaluation, ceiling-logarithm bounds, and bitwise-AND (`&&&`) disjointness identities for `TauCeti.radonHurwitz`.
- `LinearMap.IsNonsingularBilin`, `LinearMap.isNonsingularBilin_iff`, `LinearMap.IsNonsingularBilin.injective_right`, `LinearMap.IsNonsingularBilin.comp_injective_left`, `LinearMap.IsNonsingularBilin.eq_zero_or_eq_zero_or_eq_zero`: nonsingular bilinear maps over a semiring or ring, preservation under injective restriction, and nonsingular trilinear composition.
- `Matrix.IsHurwitzRadonFamily`, `Matrix.toEuclideanEndo`, `Matrix.isHurwitzRadonFamily_toEuclideanEndo_iff`, `Matrix.exists_isHurwitzRadonFamily`: families of skew-symmetric, pairwise anticommuting real orthogonal complex structures, equivalence with `TauCeti.IsHurwitzRadonFamily` on `EuclideanSpace ℝ (Fin d)`, and existence of size `TauCeti.radonHurwitz d - 1` for every `d ≥ 1`.
- `Matrix.hurwitzRadonBilin`, `Matrix.IsHurwitzRadonFamily.norm_hurwitzRadonBilin`, `Matrix.IsHurwitzRadonFamily.isNonsingularBilin_hurwitzRadonBilin`, `LinearMap.exists_isNonsingularBilin_radonHurwitz`: the induced bilinear map on `EuclideanSpace ℝ`, its norm multiplicativity `‖B z x‖ = ‖z‖ * ‖x‖`, and the existence of a nonsingular bilinear map `ℝ^(TauCeti.radonHurwitz d) × ℝ^d → ℝ^d` for every `d ≥ 1`, alongside concrete witnesses for `d = 1, 2, 4, 8, 16` and a negative witness on `ℝ²`.

**Sources**: [Shapiro 2000](https://doi.org/10.1515/9783110824834), *Compositions of Quadratic Forms*; [Lam 2005](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Hurwitz 1922](https://doi.org/10.1007/bf01448439), *Über die Komposition der quadratischen Formen*; [Radon 1922](https://doi.org/10.1007/bf02940576), *Lineare Scharen orthogonaler Matrizen*; [Eckmann 1942](https://doi.org/10.1007/bf02565652), *Gruppentheoretischer Beweis des Satzes von Hurwitz-Radon über die Komposition quadratischer Formen*


### Biadditive pairings as natural-number and integer bilinear maps

`PaperLib.LinearAlgebra.BilinearMap.IntLinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearMap/IntLinear.lean) · 39 public theorems · 4 definitions · 379 lines

Every additive commutative monoid carries a canonical `ℕ`-module structure and every additive commutative group carries a canonical `ℤ`-module structure. Building on `TauCeti.LinearAlgebra.BilinearMap.IntLinear`, this file develops the full two-variable correspondence between curried biadditive maps `M →+ N →+ P` and bilinear maps over `ℕ` or `ℤ`, packaged as `R`-linear equivalences when `P` carries an `R`-module structure, together with the forgetful map from general `(σ₁, σ₂)`-sesquilinear maps to biadditive pairings.

**Main declarations**

- `LinearMap.toAddMonoidHom₂` (`LinearMap.toAddMonoidHom₂_def`): forgets scalar actions in both variables of a sesquilinear map `B : M →ₛₗ[σ₁] N →ₛₗ[σ₂] P` to produce `M →+ N →+ P`.
- `AddMonoidHom.toNatLinearMap₂` (`AddMonoidHom.toNatLinearMap₂_def`): reinterprets a biadditive map `M →+ N →+ P` of additive commutative monoids as an `ℕ`-bilinear map `M →ₗ[ℕ] N →ₗ[ℕ] P`.
- `addMonoidHomLequivNat₂` (`addMonoidHomLequivNat₂_def`): the `R`-linear equivalence `(M →+ N →+ P) ≃ₗ[R] (M →ₗ[ℕ] N →ₗ[ℕ] P)`.
- `addMonoidHomLequivInt₂` (`addMonoidHomLequivInt₂_def`): the `R`-linear equivalence `(M →+ N →+ P) ≃ₗ[R] (M →ₗ[ℤ] N →ₗ[ℤ] P)`.
- `exists_addMonoidHomLequivNat₂_ne_zero`: non-vacuity witness on `ℕ`.
- `exists_addMonoidHomLequivInt₂_ne_zero`: non-vacuity witness on `ℤ`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Equivalences between two-variable multilinear, alternating, and bilinear maps

`PaperLib.LinearAlgebra.BilinearMap.Multilinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearMap/Multilinear.lean) · 23 public theorems · 6 definitions · 381 lines

Given a commutative semiring `R` and `R`-modules `V` and `N`, a multilinear map in two variables `MultilinearMap R (fun _ : Fin 2 ↦ V) N` carries the same data as an `R`-bilinear map `LinearMap.BilinMap R V N`. Building on `MultilinearMap.toBilinMap` and `LinearMap.IsAlt.toAlternatingMap` from `TauCeti.LinearAlgebra.BilinearMap.Multilinear`, this module constructs the inverse assignment `LinearMap.BilinMap.toMultilinearMap`, upgrades the correspondence to the `R`-linear isomorphism `MultilinearMap.bilinMapEquiv` compatible with transposition and `LinearMap.flip`, defines the `R`-submodules `LinearMap.BilinMap.symmSubmodule` and `LinearMap.BilinMap.altSubmodule` of symmetric and alternating bilinear maps, establishes the `R`-linear equivalence `AlternatingMap.altBilinSubmoduleEquiv` between alternating maps on `Fin 2` and `LinearMap.BilinMap.altSubmodule`, and derives the universal exterior-square isomorphism `exteriorPower.altBilinSubmoduleEquiv` over commutative rings.

**Main declarations**

- `LinearMap.BilinMap.toMultilinearMap`: the two-variable multilinear map `v ↦ B (v 0) (v 1)` associated to a bilinear map `B`.
- `LinearMap.BilinMap.toMultilinearMap_def`, `LinearMap.BilinMap.toMultilinearMap_apply`, `LinearMap.BilinMap.toBilinMap_toMultilinearMap`, `LinearMap.BilinMap.toMultilinearMap_toBilinMap`, `LinearMap.BilinMap.toMultilinearMap_zero`, `LinearMap.BilinMap.toMultilinearMap_add`, `LinearMap.BilinMap.toMultilinearMap_smul`, `LinearMap.BilinMap.toMultilinearMap_flip`: evaluation, round-trip, linearity, and flip formulas for `LinearMap.BilinMap.toMultilinearMap`.
- `MultilinearMap.bilinMapEquiv`, `MultilinearMap.bilinMapEquiv_apply`, `MultilinearMap.bilinMapEquiv_symm_apply`, `MultilinearMap.toBilinMap_domDomCongr_swap`: the `R`-linear isomorphism between two-variable multilinear maps and bilinear maps, and its compatibility with swapping the two coordinates.
- `LinearMap.BilinMap.symmSubmodule`, `LinearMap.BilinMap.mem_symmSubmodule_iff`, `LinearMap.BilinMap.mem_symmSubmodule_iff_flip`, `LinearMap.BilinMap.mem_symmSubmodule_self_iff_isSymm`: the `R`-submodule of symmetric bilinear maps `V →ₗ[R] V →ₗ[R] N`.
- `LinearMap.BilinMap.altSubmodule`, `LinearMap.BilinMap.mem_altSubmodule_iff`: the `R`-submodule of alternating bilinear maps `V →ₗ[R] V →ₗ[R] N`.
- `AlternatingMap.altBilinSubmoduleEquiv`, `AlternatingMap.coe_altBilinSubmoduleEquiv_apply`, `AlternatingMap.altBilinSubmoduleEquiv_symm_apply`: the `R`-linear equivalence between `V [⋀^Fin 2]→ₗ[R] N` and `LinearMap.BilinMap.altSubmodule R V N`.
- `exteriorPower.altBilinSubmoduleEquiv`, `exteriorPower.altBilinSubmoduleEquiv_def`, `exteriorPower.coe_altBilinSubmoduleEquiv_apply`, `exteriorPower.altBilinSubmoduleEquiv_symm_apply_ιMulti`: the canonical `R`-linear equivalence `((⋀[R]^2 V) →ₗ[R] N) ≃ₗ[R] LinearMap.BilinMap.altSubmodule R V N`.
- `LinearMap.BilinMap.exists_mem_altSubmodule_ne_zero`, `LinearMap.BilinMap.exists_mem_symmSubmodule_notMem_altSubmodule`, `LinearMap.BilinMap.exists_notMem_symmSubmodule`: non-vacuity and non-tautology witnesses on `ℤ × ℤ`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Quotient descent, kernels, and separation criteria for bilinear and sesquilinear maps

`PaperLib.LinearAlgebra.BilinearMap.Quotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearMap/Quotient.lean) · 20 public theorems · 0 definitions · 295 lines

Given submodules `M' ≤ f.ker` and `N' ≤ f.flip.ker` of a sesquilinear pairing `f : M →ₛₗ[ρ] N →ₛₗ[σ] P`, Mathlib's `LinearMap.liftQ₂` descends `f` to a pairing on `(M ⧸ M') × (N ⧸ N')`. This module establishes the uniqueness characterization and `LinearMap.flip` compatibility of `LinearMap.liftQ₂`, computes the left and right kernels of the descended pairing in terms of the quotient projections `Submodule.mkQ`, characterizes left separation, right separation, and nondegeneracy of the quotient pairing by `M' = f.ker` and `N' = f.flip.ker`, and proves that reflexivity, symmetry, and alternativity descend to quotients under `LinearMap.IsRefl.liftQ₂`.

**Main declarations**

- `LinearMap.eq_liftQ₂_iff`, `LinearMap.liftQ₂_unique`: uniqueness characterization of `LinearMap.liftQ₂` by values on quotient class pairs.
- `LinearMap.flip_liftQ₂`: compatibility of `LinearMap.liftQ₂` with `LinearMap.flip`.
- `LinearMap.liftQ₂_mk_eq_zero_iff`, `LinearMap.flip_liftQ₂_mk_eq_zero_iff`, `LinearMap.mk_mem_ker_liftQ₂_iff`, `LinearMap.mk_mem_ker_flip_liftQ₂_iff`, `LinearMap.ker_liftQ₂`, `LinearMap.ker_flip_liftQ₂`: left and right kernels of `LinearMap.liftQ₂`.
- `LinearMap.separatingLeft_liftQ₂_iff`, `LinearMap.separatingRight_liftQ₂_iff`, `LinearMap.nondegenerate_liftQ₂_iff`: exact submodule-equality criteria for left separation, right separation, and nondegeneracy on quotients.
- `LinearMap.IsRefl.isRefl_liftQ₂`, `LinearMap.IsRefl.nondegenerate_liftQ₂_iff`, `LinearMap.IsSymm.isSymm_liftQ₂`, `LinearMap.isRefl_of_flip_eq`, `LinearMap.flip_isRefl_liftQ₂_of_flip_eq`, `LinearMap.IsAlt.isAlt_liftQ₂`: inheritance of reflexivity, nondegeneracy, symmetry, flip invariance, and alternativity under `LinearMap.IsRefl.liftQ₂`.
- `LinearMap.exists_symm_not_nondegenerate_nontrivial_liftQ₂`, `LinearMap.exists_symm_not_nondegenerate_liftQ₂_bot`: active positive and negative non-vacuity witnesses on `ℤ × ℤ` comparing descent along `B.ker` vs. the proper subkernel `⊥ < B.ker`.

**Sources**: Bourbaki 2007, *Algèbre. Chapitre IX*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Sesquilinear and finitely supported expansions of bilinear maps

`PaperLib.LinearAlgebra.BilinearMap.Sum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearMap/Sum.lean) · 7 public theorems · 0 definitions · 142 lines

Extending `TauCeti.LinearAlgebra.BilinearMap.Sum`, this file establishes double-sum expansion identities for general `(σ₁, σ₂)`-sesquilinear maps and `R`-bilinear maps evaluated on finite sums, finite linear combinations, `Finsupp.sum` combinations, and `Finsupp.linearCombination`s.

**Main declarations**

- `LinearMap.apply_sum_smul_sum_smulₛₗ`: expansion of a `(σ₁, σ₂)`-sesquilinear map on two finite linear combinations.
- `LinearMap.apply_sum_smul_sum_smul_mul`: expansion of an `R`-bilinear map over a commutative semiring with product scalar coefficients `(c i * d j) • B (v i) (w j)`.
- `LinearMap.apply_sum_sum`: expansion of a `(σ₁, σ₂)`-sesquilinear map on two unscaled finite sums.
- `LinearMap.apply_finsuppSum_smul_finsuppSum_smulₛₗ`: expansion of a `(σ₁, σ₂)`-sesquilinear map on two finitely supported sums.
- `LinearMap.apply_finsuppSum_smul_finsuppSum_smul`: `R`-bilinear specialization for finitely supported sums.
- `LinearMap.apply_linearCombination_linearCombinationₛₗ`: expansion of a `(σ₁, σ₂)`-sesquilinear map on two `Finsupp.linearCombination`s.
- `LinearMap.apply_linearCombination_linearCombination`: `R`-bilinear specialization for `Finsupp.linearCombination`s.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; Bourbaki 2007, *Algèbre. Chapitre IX*


