# Harrison Center

Area `PaperLib.RingTheory.HarrisonCenter` of DeepMind's PaperLib: 7 modules, 181 public theorems, 36 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Decomposition` | 17 | Direct Sum Decompositions and Harrison's Idempotent Correspondence |
| `Diagonalizability` | 6 | Product Center Algebras, Diagonalizability Criterion, and Binary Cubic Witnesses |
| `Indecomposable` | 6 | Indecomposable Forms, Primitive Idempotents, and Unique Decomposition |
| `LinearSubst` | 35 | Linear Changes of Variables, Hessian Congruence, and Nondegenerate Forms |
| `Multilinear` | 56 | Harrison Centers and Orthogonal Decompositions of Symmetric Multilinear Maps |
| `Polynomial` | 42 | Polar Symmetric Multilinear Forms and Hessian Harrison Centers |
| `Projection` | 19 | Coordinate Projection Matrices and Variable Restriction for Forms |

### Direct Sum Decompositions and Harrison's Idempotent Correspondence

`PaperLib.RingTheory.HarrisonCenter.Decomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HarrisonCenter/Decomposition.lean) · 17 public theorems · 9 definitions · 649 lines

Building on `PaperLib.RingTheory.HarrisonCenter.Projection`, this module defines direct sum decompositions, decomposability, indecomposability, and diagonalizability for homogeneous forms `f ∈ k[X_σ]_d`, and proves Harrison's idempotent correspondence:

1. **Decomposition predicates**: `MvPolynomial.IsDirectSumDecomp` (`A`-indexed direct sum decompositions), `MvPolynomial.IsUnorderedDirectSumDecomp` (unordered `Finset` decompositions), `MvPolynomial.IsDecomposableForm`, `MvPolynomial.IsIndecomposableForm`, and `MvPolynomial.IsDiagonalizableForm`, together with `_def` and `_iff` lemmas.
2. **Idempotent--direct-sum dictionary**:
- `MvPolynomial.linearSubst_projDiagMatrix_mem_harrisonCenter`: coordinate projections of a direct sum belong to `Z(f)`.
- `MvPolynomial.exists_completeOrthogonalIdempotents_of_isDirectSumDecomp` and `MvPolynomial.exists_gl_partition_of_completeOrthogonalIdempotents`: passing between direct sum decompositions `(g, P, s)` and `CompleteOrthogonalIdempotents` families in `Z(f)`.
- `MvPolynomial.directSumDecomp_idempotent_unique`: uniqueness of the central idempotent projecting onto a summand of a nondegenerate form.
- `MvPolynomial.directSumDecompEquivCompleteOrthogonalIdempotents`: bijection between complete families of nonzero orthogonal idempotents in `Z(f)` and `A`-indexed direct sum decompositions of `f`.
- `MvPolynomial.unorderedDirectSumDecompEquivIdempotentFinset`: bijection between finite sets of nonzero pairwise orthogonal idempotents summing to `1` in `Z(f)` and unordered direct sum decompositions of `f`.

**Main declarations**

- `MvPolynomial.IsDirectSumDecomp`, `MvPolynomial.isDirectSumDecomp_def`, `MvPolynomial.isDirectSumDecomp_iff`
- `MvPolynomial.IsUnorderedDirectSumDecomp`, `MvPolynomial.isUnorderedDirectSumDecomp_def`, `MvPolynomial.isUnorderedDirectSumDecomp_iff`
- `MvPolynomial.IsDecomposableForm`, `MvPolynomial.isDecomposableForm_def`, `MvPolynomial.isDecomposableForm_iff`
- `MvPolynomial.IsIndecomposableForm`, `MvPolynomial.isIndecomposableForm_def`, `MvPolynomial.isIndecomposableForm_iff`, `MvPolynomial.isIndecomposableForm_iff_not_isDecomposableForm`
- `MvPolynomial.IsDiagonalizableForm`, `MvPolynomial.isDiagonalizableForm_def`, `MvPolynomial.isDiagonalizableForm_iff`
- `MvPolynomial.linearSubst_projDiagMatrix_mem_harrisonCenter`, `MvPolynomial.exists_completeOrthogonalIdempotents_of_isDirectSumDecomp`, `MvPolynomial.exists_gl_partition_of_completeOrthogonalIdempotents`, `MvPolynomial.directSumDecomp_idempotent_unique`, `MvPolynomial.directSumDecompEquivCompleteOrthogonalIdempotents`, `MvPolynomial.coe_directSumDecompEquivCompleteOrthogonalIdempotents_apply`, `MvPolynomial.unorderedDirectSumDecompEquivIdempotentFinset`, `MvPolynomial.coe_unorderedDirectSumDecompEquivIdempotentFinset_apply`

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Harrison 1975](https://doi.org/10.1016/0021-8693(75)90039-3), *A Grothendieck ring of higher degree forms*; [Harrison & Pareigis 1988](https://doi.org/10.1080/00927878808823631), *Witt rings of higher degree forms*


### Product Center Algebras, Diagonalizability Criterion, and Binary Cubic Witnesses

`PaperLib.RingTheory.HarrisonCenter.Diagonalizability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HarrisonCenter/Diagonalizability.lean) · 6 public theorems · 2 definitions · 570 lines

Building on `PaperLib.RingTheory.HarrisonCenter.Decomposition` and `PaperLib.RingTheory.HarrisonCenter.Indecomposable`, this module establishes the remaining two parts of Harrison's structure theorem for a nondegenerate homogeneous form `f ∈ k[X_σ]_d` (`3 ≤ d`, `ringChar k = 0 ∨ d < ringChar k`) together with concrete diagonal and binary cubic witnesses over `ℚ`:

1. **Product center algebra of a direct sum**:
- `MvPolynomial.isNondegenerateForm_restrictedSubform`: each restricted summand `restrictedSubform (s a) (linearSubst P.1 (g a))` of a direct sum decomposition of `f` is nondegenerate on `↥(s a)`.
- `MvPolynomial.harrisonCenterDirectSumAlgEquiv`: canonical `k`-algebra isomorphism `Z(f) ≃ₐ[k] ∀ a, Z(g̃_a)`.
2. **Diagonalizability criterion**:
- `MvPolynomial.isDiagonalizableForm_iff_nonempty_harrisonCenter_algEquiv_pi`: `f` is diagonalizable over `k` if and only if `Z(f)` is isomorphic as a `k`-algebra to `σ → k`.
3. **Concrete diagonal and binary cubic witnesses**:
- `MvPolynomial.isDiagonalizableForm_sum_C_mul_X_pow`: every explicit diagonal form is diagonalizable.
- `MvPolynomial.isNondegenerateForm_X_zero_sq_mul_X_one_rat`, `MvPolynomial.isIndecomposableForm_X_zero_sq_mul_X_one_rat`, and `MvPolynomial.not_isDiagonalizableForm_X_zero_sq_mul_X_one_rat`: over `ℚ`, `X 0 ^ 2 * X 1` is nondegenerate and indecomposable, yet not diagonalizable.

**Main declarations**

- `MvPolynomial.isNondegenerateForm_restrictedSubform`
- `MvPolynomial.harrisonCenterDirectSumAlgEquiv`
- `MvPolynomial.isDiagonalizableForm_iff_nonempty_harrisonCenter_algEquiv_pi`
- `MvPolynomial.isDiagonalizableForm_sum_C_mul_X_pow`
- `MvPolynomial.isNondegenerateForm_X_zero_sq_mul_X_one_rat`, `MvPolynomial.isIndecomposableForm_X_zero_sq_mul_X_one_rat`, `MvPolynomial.not_isDiagonalizableForm_X_zero_sq_mul_X_one_rat`

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Harrison 1975](https://doi.org/10.1016/0021-8693(75)90039-3), *A Grothendieck ring of higher degree forms*; [Harrison & Pareigis 1988](https://doi.org/10.1080/00927878808823631), *Witt rings of higher degree forms*


### Indecomposable Forms, Primitive Idempotents, and Unique Decomposition

`PaperLib.RingTheory.HarrisonCenter.Indecomposable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HarrisonCenter/Indecomposable.lean) · 6 public theorems · 0 definitions · 642 lines

Building on `PaperLib.RingTheory.HarrisonCenter.Decomposition`, this module proves the indecomposability and unique decomposition results of Harrison's structure theory:

1. **Indecomposability of rank-one powers**: `MvPolynomial.isIndecomposableForm_C_mul_linearForm_pow` and `MvPolynomial.isIndecomposableForm_X_pow` prove that every nonzero rank-one form `C c * linearForm v ^ d` (`2 ≤ d`, `ringChar k = 0 ∨ d < ringChar k`) and coordinate power `X i ^ d` is indecomposable.
2. **Primitivity--indecomposability correspondence**: `MvPolynomial.isIndecomposableForm_linearSubst_iff_isPrimitiveIdempotent` shows that for a nondegenerate degree-`d` form `f` (`3 ≤ d`, `ringChar k = 0 ∨ d < ringChar k`) and a nonzero idempotent `E ∈ Z(f)`, the summand `linearSubst E.1 f` is indecomposable if and only if `E` is primitive in `Z(f)`.
3. **Existence and uniqueness of indecomposable direct sum decompositions**:
- `MvPolynomial.exists_isDirectSumDecomp_isIndecomposableForm`: `f` decomposes as a finite direct sum of indecomposable forms (via Artinian primitive idempotent decomposition of `Z(f)`).
- `MvPolynomial.directSumDecomp_unique_of_indecomposable` and `MvPolynomial.directSumDecomp_unique_of_indecomposable_fin`: any two indecomposable direct sum decompositions of `f` agree up to a permutation of their index sets.

**Main declarations**

- `MvPolynomial.isIndecomposableForm_C_mul_linearForm_pow`, `MvPolynomial.isIndecomposableForm_X_pow`
- `MvPolynomial.isIndecomposableForm_linearSubst_iff_isPrimitiveIdempotent`
- `MvPolynomial.exists_isDirectSumDecomp_isIndecomposableForm`, `MvPolynomial.directSumDecomp_unique_of_indecomposable`, `MvPolynomial.directSumDecomp_unique_of_indecomposable_fin`

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Harrison 1975](https://doi.org/10.1016/0021-8693(75)90039-3), *A Grothendieck ring of higher degree forms*; [Harrison & Pareigis 1988](https://doi.org/10.1080/00927878808823631), *Witt rings of higher degree forms*


### Linear Changes of Variables, Hessian Congruence, and Nondegenerate Forms

`PaperLib.RingTheory.HarrisonCenter.LinearSubst` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HarrisonCenter/LinearSubst.lean) · 35 public theorems · 3 definitions · 618 lines

This module develops the coordinate-transformation, Hessian congruence, and variable-removal nondegeneracy foundations for homogeneous multivariate polynomials used in Harrison's theory of higher-degree forms (`MvPolynomial σ R`):

1. **Characteristic and factorial invertibility bridge**: over a field `k`, `(d! : k)` is a unit iff `ringChar k = 0 ∨ d < ringChar k` (`HarrisonCenter.isUnit_factorial_iff_ringChar`), and preservation of `ringChar` under `MvPolynomial` and `FractionRing` (`MvPolynomial.ringChar_mvPolynomial`, `MvPolynomial.ringChar_fractionRing`).
2. **Linear substitutions and `GL(σ, R)` algebra automorphisms**: building on `MvPolynomial.linearSubst` (`TauCeti.RingTheory.MvPolynomial.LinearSubst`), action on constants and linear forms (`MvPolynomial.linearSubst_C`, `MvPolynomial.linearSubst_apply_linearForm`), equivariance under variable equivalences (`MvPolynomial.linearSubst_rename_equiv`), and the bundled `R`-algebra automorphism `MvPolynomial.linearSubstGLEquiv` for `P : Matrix.GeneralLinearGroup σ R` together with homogeneity and total-degree invariance.
3. **Hessian chain rule and determinant transformation**: the matrix congruence formula `TauCeti.hessian pderiv (linearSubst A f) = Aᵀ.map C * (hessian pderiv f).map (linearSubst A) * A.map C` (`MvPolynomial.hessian_pderiv_linearSubst`), its determinant corollary (`MvPolynomial.det_hessian_pderiv_linearSubst`, `MvPolynomial.det_hessian_pderiv_linearSubstGLEquiv_ne_zero_iff`), symmetry of `hessian pderiv` (`MvPolynomial.transpose_hessian_pderiv`), and renaming compatibility (`MvPolynomial.hessian_pderiv_rename`, `MvPolynomial.hessian_pderiv_rename_equiv`).
4. **Variable-removal nondegeneracy and first-order differential criterion**: `MvPolynomial.IsNondegenerateForm` (requiring every coordinate `i : σ` to appear in `linearSubst P.1 f` for all `P ∈ GL(σ, R)`), invariance under `GL(σ, R)`, variable equivalences, and nonzero scalar multiples, sufficiency of a nonzero Hessian determinant (`MvPolynomial.isNondegenerateForm_of_det_hessian_pderiv_ne_zero`), the homogeneous variable-support characterization `MvPolynomial.mem_vars_iff_pderiv_ne_zero_of_isHomogeneous`, and the `k`-linear independence criterion `MvPolynomial.isNondegenerateForm_iff_linearIndependent_pderiv`.
5. **Concrete benchmarks and sharpness**: nondegeneracy of diagonal degree-`d` forms `∑ i, C (c i) * X i ^ d` for `2 ≤ d` (`MvPolynomial.isNondegenerateForm_sum_C_mul_X_pow`), together with concrete degeneracy witnesses `(X 0 + X 1 : MvPolynomial (Fin 2) ℚ) ^ 3` (`MvPolynomial.not_isNondegenerateForm_add_X_pow_fin_two`) and `X 0 + X 1` in degree `1` (`MvPolynomial.not_isNondegenerateForm_add_X_fin_two`).

**Main declarations**

- `HarrisonCenter.isUnit_factorial_iff_ringChar`, `MvPolynomial.ringChar_mvPolynomial`, `MvPolynomial.ringChar_fractionRing`
- `MvPolynomial.linearSubst_C`, `MvPolynomial.linearSubst_apply_linearForm`, `MvPolynomial.linearSubst_rename_equiv`, `MvPolynomial.totalDegree_linearSubst_le`, `MvPolynomial.linearSubstGLEquiv`, `MvPolynomial.linearSubstGLEquiv_def`, `MvPolynomial.linearSubstGLEquiv_apply`, `MvPolynomial.linearSubstGLEquiv_symm_apply`, `MvPolynomial.linearSubstGLEquiv_one`, `MvPolynomial.linearSubstGLEquiv_mul`, `MvPolynomial.linearSubstGLEquiv_inv`, `MvPolynomial.isHomogeneous_linearSubstGLEquiv_iff`, `MvPolynomial.totalDegree_linearSubstGLEquiv`
- `MvPolynomial.transpose_hessian_pderiv`, `MvPolynomial.hessian_pderiv_linearSubst`, `MvPolynomial.det_hessian_pderiv_linearSubst`, `MvPolynomial.det_hessian_pderiv_linearSubstGLEquiv_ne_zero_iff`, `MvPolynomial.hessian_pderiv_rename`, `MvPolynomial.hessian_pderiv_rename_equiv`
- `MvPolynomial.IsNondegenerateForm`, `MvPolynomial.isNondegenerateForm_def`, `MvPolynomial.isNondegenerateForm_iff`, `MvPolynomial.IsNondegenerateForm.mem_vars`, `MvPolynomial.not_isNondegenerateForm_zero`, `MvPolynomial.not_isNondegenerateForm_C`, `MvPolynomial.isNondegenerateForm_linearSubstGLEquiv_iff`, `MvPolynomial.isNondegenerateForm_smul_iff`, `MvPolynomial.isNondegenerateForm_rename_equiv`, `MvPolynomial.isNondegenerateForm_of_det_hessian_pderiv_ne_zero`, `MvPolynomial.mem_vars_iff_pderiv_ne_zero_of_isHomogeneous`, `MvPolynomial.isNondegenerateForm_iff_linearIndependent_pderiv`
- `MvPolynomial.isNondegenerateForm_sum_C_mul_X_pow`, `MvPolynomial.not_isNondegenerateForm_add_X_pow_fin_two`, `MvPolynomial.not_isNondegenerateForm_add_X_fin_two`

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Harrison 1975](https://doi.org/10.1016/0021-8693(75)90039-3), *A Grothendieck ring of higher degree forms*


### Harrison Centers and Orthogonal Decompositions of Symmetric Multilinear Maps

`PaperLib.RingTheory.HarrisonCenter.Multilinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HarrisonCenter/Multilinear.lean) · 56 public theorems · 12 definitions · 968 lines

Given a commutative ring `R`, `R`-modules `M` and `N`, `d ≥ 3`, and a symmetric `R`-multilinear map `Θ : M^d → N`, this module develops D. K. Harrison's center algebra `MultilinearMap.harrisonCenter` (`Z(M, Θ) ⊆ End_R(M)`) and its relationship with internal `Θ`-orthogonal direct sum decompositions:

1. **Harrison center and slot mobility**: `Θ.harrisonCenter hd hΘ : Subalgebra R (Module.End R M)` consists of endomorphisms commuting across slots `0` and `1` of `Θ`, which move freely across all slots (`MultilinearMap.apply_update_eq_apply_update`, `MultilinearMap.mem_harrisonCenter_iff_forall_ne`) and compose via a three-slot braid (`3 ≤ d`).
2. **Commutativity, idempotent collapse, and transport**: a four-step braid places `(φ * ψ - ψ * φ)` into `Θ.slotRadical 0` (`MultilinearMap.sub_mul_apply_mem_slotRadical`), yielding commutativity under nondegeneracy (`MultilinearMap.mul_comm_of_isNondegenerate`, `MultilinearMap.harrisonCenterCommRing`), idempotent diagonal collapse (`MultilinearMap.apply_comp_idempotent_eq_update`), and `LinearEquiv` conjugation transport (`MultilinearMap.harrisonCenterCongrEquiv`).
3. **Orthogonal decompositions and product centers**: `MultilinearMap.IsOrthogonalSubmodules` gives the diagonal sum rule (`MultilinearMap.IsOrthogonalSubmodules.apply_sum_eq_sum`), a bijection with `CompleteOrthogonalIdempotents` in `Z(M, Θ)` (`MultilinearMap.orthogonalIdempotentsEquivSubmodules`), and under `Θ.IsNondegenerate` the product `R`-algebra equivalence `Z(M, Θ) ≃ₐ[R] ∀ a, Z(V a, Θ|_{V a})` (`MultilinearMap.harrisonCenterPiAlgEquiv`, `MultilinearMap.harrisonCenterRangePiAlgEquiv`).
4. **Sharpness and non-vacuity witnesses on `ℚ²`**: counterexamples at `d = 2` (`MultilinearMap.exists_not_mul_closed_ratDotBilinearFinTwo`) and degenerate `d = 3` (`MultilinearMap.exists_mul_ne_comm_harrisonCenter_ratFirstCoordCubicFinTwo`), plus a joint non-vacuity witness (`MultilinearMap.ratDiagCubicFinTwo`).

**Main declarations**

- `MultilinearMap.IsSymmetric.compLinearMap`, `MultilinearMap.IsSymmetric.slotRadical_eq`, `MultilinearMap.IsSymmetric.isNondegenerate_iff_isSlotNondegenerate`.
- `MultilinearMap.harrisonCenter`, `MultilinearMap.mem_harrisonCenter_iff`, `MultilinearMap.apply_update_eq_apply_update`, `MultilinearMap.mem_harrisonCenter_iff_forall_ne`.
- `MultilinearMap.sub_mul_apply_mem_slotRadical`, `MultilinearMap.mul_comm_of_isSlotNondegenerate`, `MultilinearMap.mul_comm_of_isNondegenerate`, `MultilinearMap.harrisonCenterCommRing`, `MultilinearMap.apply_comp_idempotent_eq_update`, `MultilinearMap.harrisonCenterCongrEquiv`.
- `MultilinearMap.IsOrthogonalSubmodules`, `MultilinearMap.orthogonalSubmoduleIdempotent`, `MultilinearMap.orthogonalIdempotentsEquivSubmodules`, `MultilinearMap.harrisonCenterPiAlgEquiv`, `MultilinearMap.harrisonCenterRangePiAlgEquiv`.
- `MultilinearMap.ratDotBilinearFinTwo`, `MultilinearMap.ratFirstCoordCubicFinTwo`, `MultilinearMap.ratDiagCubicFinTwo`, `MultilinearMap.exists_not_mul_closed_ratDotBilinearFinTwo`, `MultilinearMap.exists_mul_ne_comm_harrisonCenter_ratFirstCoordCubicFinTwo`, `MultilinearMap.exists_nontrivial_completeOrthogonalIdempotents_ratDiagCubicFinTwo`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Harrison 1975](https://doi.org/10.1016/0021-8693(75)90039-3), *A Grothendieck ring of higher degree forms*; [Harrison & Pareigis 1988](https://doi.org/10.1080/00927878808823631), *Witt rings of higher degree forms*


### Polar Symmetric Multilinear Forms and Hessian Harrison Centers

`PaperLib.RingTheory.HarrisonCenter.Polynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HarrisonCenter/Polynomial.lean) · 42 public theorems · 8 definitions · 1,366 lines

Given a commutative ring `R`, a finite variable index type `σ`, and a degree `d` with `d!` invertible in `R`, this module develops the polarization bridge between homogeneous polynomials `f ∈ R[X_σ]_d` and symmetric `d`-multilinear forms on `σ → R`, together with D. K. Harrison's Hessian center `MvPolynomial.harrisonCenter` (`Z(f) ⊆ Matrix σ σ R`):

1. **Polar symmetric `d`-linear form (`MvPolynomial.polarForm`)**: Sending `v : Fin d → (σ → R)` to `(d!)⁻¹ * fischerBilin σ R (∏ s, linearForm (v s)) f` (equivalently `(d!)⁻¹ * constantCoeff (diffOp (∏ s, linearForm (v s)) f)`), yielding a symmetric `R`-multilinear form (`MvPolynomial.isSymmetric_polarForm`), diagonal evaluation (`MvPolynomial.polarForm_evalDiag`), universal base-change polynomial recovery (`MvPolynomial.polarForm_liftBaseChange_X`, `MvPolynomial.polarForm_liftBaseChange_aeval`), injectivity on degree-`d` homogeneous forms (`MvPolynomial.eq_of_polarForm_eq`), and pullback equivariance under `linearSubst` (`MvPolynomial.polarForm_linearSubst`).
2. **Slot radicals and nondegeneracy equivalence**: Characterization of `(polarForm d hu f).slotRadical s` as the space of vectors `v` satisfying `∑ i, C (v i) * pderiv i f = 0` (`MvPolynomial.slotRadical_polarForm`), equivalence of multilinear slotwise nondegeneracy with `R`-linear independence of first partial derivatives (`MvPolynomial.isNondegenerate_polarForm_iff_linearIndependent_pderiv`), and over a field `k` with `ringChar k = 0 ∨ d < ringChar k`, equivalence with variable-removal nondegeneracy (`MvPolynomial.isNondegenerateForm_iff_polarForm_isNondegenerate`).
3. **Hessian Harrison center (`MvPolynomial.harrisonCenter`)**: For `3 ≤ d`, equivalence between the matrix commutation condition `TauCeti.hessian pderiv f * A.map C = A.transpose.map C * TauCeti.hessian pderiv f` and `Matrix.toLin' A ∈ (polarForm d hu f).harrisonCenter` (`MvPolynomial.mem_harrisonCenter_polarForm_iff`), the `R`-subalgebra `MvPolynomial.harrisonCenter`, the canonical `R`-algebra isomorphism `MvPolynomial.harrisonCenterAlgEquiv`, `GL(σ, R)` conjugation transport (`MvPolynomial.harrisonCenterLinearSubstGLEquiv`), variable-renaming equivalence (`MvPolynomial.harrisonCenterRenameEquiv`), and commutativity for nondegenerate forms (`MvPolynomial.mul_comm_harrisonCenter_of_isNondegenerate`, `MvPolynomial.mul_comm_harrisonCenter`, `MvPolynomial.harrisonCenterCommRing`).
4. **Diagonal form Harrison centers and idempotent substitution collapse**: Identification of `harrisonCenter` of `∑ i, C (c i) * X i ^ d` with the product algebra `σ → R` (`MvPolynomial.harrisonCenterDiagonalAlgEquivOfIsUnit`, `MvPolynomial.harrisonCenterDiagonalAlgEquiv`), and idempotent diagonal collapse of `linearSubst` (`MvPolynomial.polarForm_linearSubst_idempotent_eq_update`, `MvPolynomial.sum_linearSubst_of_completeOrthogonalIdempotents`, `MvPolynomial.linearSubst_eq_iff_of_isIdempotentElem`, `MvPolynomial.linearSubst_eq_zero_iff_of_isIdempotentElem`), accompanied by concrete witnesses on `MvPolynomial (Fin 2) ℚ`.

**Main declarations**

- `MvPolynomial.polarForm`, `MvPolynomial.polarForm_def`, `MvPolynomial.polarForm_apply`, `MvPolynomial.polarForm_apply_diffOp`, `MvPolynomial.isSymmetric_polarForm`, `MvPolynomial.polarForm_zero`, `MvPolynomial.polarForm_add`, `MvPolynomial.polarForm_neg`, `MvPolynomial.polarForm_sub`, `MvPolynomial.polarForm_smul`, `MvPolynomial.polarForm_sum`.
- `MvPolynomial.polarForm_evalDiag`, `MvPolynomial.polarForm_liftBaseChange_X`, `MvPolynomial.polarForm_liftBaseChange_aeval`, `MvPolynomial.eq_of_polarForm_eq`, `MvPolynomial.polarForm_linearSubst`.
- `MvPolynomial.slotRadical_polarForm`, `MvPolynomial.isNondegenerate_polarForm_iff_linearIndependent_pderiv`, `MvPolynomial.isNondegenerateForm_iff_polarForm_isNondegenerate`.
- `MvPolynomial.mem_harrisonCenter_polarForm_iff`, `MvPolynomial.harrisonCenter`, `MvPolynomial.harrisonCenter_def`, `MvPolynomial.mem_harrisonCenter_iff`, `MvPolynomial.harrisonCenterAlgEquiv`, `MvPolynomial.harrisonCenterLinearSubstGLEquiv`, `MvPolynomial.harrisonCenterRenameEquiv`, `MvPolynomial.mul_comm_harrisonCenter_of_isNondegenerate`, `MvPolynomial.mul_comm_harrisonCenter`, `MvPolynomial.harrisonCenterCommRing`.
- `MvPolynomial.isHomogeneous_sum_C_mul_X_pow`, `MvPolynomial.eq_zero_of_ne_of_mem_harrisonCenter_sum_C_mul_X_pow`, `MvPolynomial.harrisonCenterDiagonalAlgEquivOfIsUnit`, `MvPolynomial.harrisonCenterDiagonalAlgEquiv`.
- `MvPolynomial.polarForm_linearSubst_idempotent_eq_update`, `MvPolynomial.sum_linearSubst_of_completeOrthogonalIdempotents`, `MvPolynomial.linearSubst_eq_iff_of_isIdempotentElem`, `MvPolynomial.linearSubst_eq_zero_iff_of_isIdempotentElem`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Harrison 1975](https://doi.org/10.1016/0021-8693(75)90039-3), *A Grothendieck ring of higher degree forms*; [Harrison & Pareigis 1988](https://doi.org/10.1080/00927878808823631), *Witt rings of higher degree forms*


### Coordinate Projection Matrices and Variable Restriction for Forms

`PaperLib.RingTheory.HarrisonCenter.Projection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HarrisonCenter/Projection.lean) · 19 public theorems · 2 definitions · 368 lines

Building on `PaperLib.RingTheory.HarrisonCenter.Polynomial`, this module develops diagonal coordinate projection matrices and variable-subset restriction for multivariate polynomials `MvPolynomial σ R`:

1. **Diagonal coordinate projections (`MvPolynomial.projDiagMatrix`)**: the diagonal matrix with `1` on `s : Finset σ` and `0` off `s`, its idempotence, disjoint orthogonality, partition sum `∑ a, projDiagMatrix R (s a) = 1`, characterization of variable support `g.vars ⊆ s ↔ linearSubst (projDiagMatrix R s) g = g`, vanishing under disjointness (`MvPolynomial.linearSubst_projDiagMatrix_eq_zero_of_disjoint`), and singleton-variable power forms (`MvPolynomial.exists_eq_C_mul_X_pow_of_vars_subset_singleton`).
2. **Variable restriction (`MvPolynomial.restrictedSubform`)**: the projection `killCompl Subtype.val_injective : MvPolynomial σ R →ₐ[R] MvPolynomial ↥s R`, homogeneity preservation (`MvPolynomial.isHomogeneous_restrictedSubform`), recovery under `g.vars ⊆ s` (`MvPolynomial.rename_restrictedSubform_of_vars_subset`), and isometric invariance of the Fischer bilinear pairing and polar multilinear form under `rename Subtype.val` (`MvPolynomial.fischerBilin_rename_subtype`, `MvPolynomial.polarForm_rename_subtype`).

**Main declarations**

- `MvPolynomial.projDiagMatrix`, `MvPolynomial.projDiagMatrix_def`, `MvPolynomial.projDiagMatrix_apply`, `MvPolynomial.projDiagMatrix_transpose`, `MvPolynomial.projDiagMatrix_isIdempotentElem`, `MvPolynomial.projDiagMatrix_mul_of_disjoint`, `MvPolynomial.sum_projDiagMatrix_eq_one`, `MvPolynomial.completeOrthogonalIdempotents_projDiagMatrix`
- `MvPolynomial.linearSubst_projDiagMatrix_X`, `MvPolynomial.vars_linearSubst_projDiagMatrix_subset`, `MvPolynomial.vars_subset_iff_linearSubst_projDiagMatrix_eq`, `MvPolynomial.linearSubst_projDiagMatrix_eq_zero_of_disjoint`, `MvPolynomial.exists_eq_C_mul_X_pow_of_vars_subset_singleton`
- `MvPolynomial.restrictedSubform`, `MvPolynomial.restrictedSubform_def`, `MvPolynomial.restrictedSubform_X_of_mem`, `MvPolynomial.restrictedSubform_X_of_notMem`, `MvPolynomial.isHomogeneous_restrictedSubform`, `MvPolynomial.rename_restrictedSubform_of_vars_subset`, `MvPolynomial.fischerBilin_rename_subtype`, `MvPolynomial.polarForm_rename_subtype`

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Harrison 1975](https://doi.org/10.1016/0021-8693(75)90039-3), *A Grothendieck ring of higher degree forms*


