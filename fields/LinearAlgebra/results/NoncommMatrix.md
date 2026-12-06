# Noncomm Matrix

Area `PaperLib.LinearAlgebra.NoncommMatrix` of DeepMind's PaperLib: 8 modules, 486 public theorems, 101 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 130 | Noncommutative Matrix Products, Column-Row General Linear Groups, and Basis Actions |
| `BimoduleTensor` | 62 | Bimodule Sandwich Operators, Polylinear Words, and Noncommutative Tensor Determinants |
| `CoordinateModule` | 88 | Coordinate Module Equivalence, Homomorphism Matrices, and Active Basis Actions |
| `DivisionRingRank` | 81 | Division-Ring Matrix Rank, Schur-Complement Block Inversion, and Pivot Deflation |
| `GaussSymmetry` | 14 | Quasideterminant Formulas, Functoriality, and Symmetries of Gauss Decomposition |
| `PowerSeriesGauss` | 52 | Gauss Decomposition of Formal Power Series Matrices over Associative Rings |
| `Quasideterminant` | 31 | Gelfand–Retakh Quasideterminants over Associative Rings |
| `RankOperations` | 28 | Division-Ring Matrix Rank Operations, Block Ranks, Submatrix Bounds, and Hermitian Pivots |

### Noncommutative Matrix Products, Column-Row General Linear Groups, and Basis Actions

`PaperLib.LinearAlgebra.NoncommMatrix.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/NoncommMatrix/Basic.lean) · 130 public theorems · 19 definitions · 954 lines

Flags: 2 formalization caveats

This module develops row-by-column (`Matrix.rcMul`) and column-by-row (`Matrix.crMul`) matrix multiplication over arbitrary noncommutative semirings without assuming commutativity of entries, together with transpose duality, opposite-ring equivalence, two-sided nonsingularity, the row-by-column and column-by-row general linear groups `Matrix.RcGL` and `Matrix.CrGL`, and left module vector-basis contraction and change-of-basis actions.

**Main declarations**

- `Matrix.rcMul`, `Matrix.crMul`: row-by-column and column-by-row matrix products over arbitrary `[Fintype p] [Mul A] [AddCommMonoid A]`, with `@[simp, grind =]` entry formulas and `Matrix.rcMul_eq_mul`.
- `Matrix.transpose_rcMul`, `Matrix.transpose_crMul`, `Matrix.crMul_eq_map_unop_rcMul_op`, `Matrix.rcMul_eq_map_unop_crMul_op`, `Matrix.crMul_eq_rcMul_of_comm`, `Matrix.forall_crMul_eq_rcMul_iff_mul_comm`: transpose duality, opposite-ring bridges, and commutative collapse characterizing `Mul`-commutativity.
- `Matrix.IsRcNonsingular`, `Matrix.IsCrNonsingular`, `Matrix.rcInv`, `Matrix.crInv`: two-sided nonsingularity predicates and canonical inverses, with unit and transpose bridges.
- `Matrix.RcGL`, `Matrix.CrGL`, `Matrix.crGLEquivRcGL`: row-by-column and column-by-row general linear groups over arbitrary semirings and their canonical group isomorphism.
- `Matrix.leftColVecComb`, `Matrix.leftRowVecComb`, `Matrix.vecCrMul`, `Matrix.vecRcMul`, `Matrix.basisCrMul`, `Matrix.basisRcMul`: left linear combinations, right coordinate actions, left basis actions, and change-of-basis contraction identities.

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Cohn 1995](https://doi.org/10.1017/cbo9781139087193), *Skew Fields*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Gelfand, Gelfand, Retakh & Wilson 2005](https://doi.org/10.1016/j.aim.2004.03.018), *Quasideterminants*


### Bimodule Sandwich Operators, Polylinear Words, and Noncommutative Tensor Determinants

`PaperLib.LinearAlgebra.NoncommMatrix.BimoduleTensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/NoncommMatrix/BimoduleTensor.lean) · 62 public theorems · 21 definitions · 795 lines

This module develops bimodule sandwich evaluation on `A ⊗[D] A` and `(A ⊗[D] A) ⊗[D] A` over a commutative base semiring `D` and an associative `D`-algebra `A`, passive coordinate and tensor transformation laws under the column-by-row general linear action from `PaperLib.LinearAlgebra.NoncommMatrix.Basic`, `n`-ary polylinear word contractions, and the noncommutative determinant-like tensor operator `Algebra.tensorDetStar`.

**Main declarations**

- `Algebra.bimoduleSandwichEval`, `Algebra.bimoduleInnerRightAct`, `Algebra.bimoduleOuterRightAct`, `Algebra.bimoduleOuterLeftAct`: bimodule sandwich evaluation `a ⊗ₜ b ↦ (x ↦ a * x * b)` and its compatible right/left factor endomorphisms on `A ⊗[D] A`.
- `Algebra.bimoduleTensorCoordEval`, `Algebra.bimoduleTensorCoordLinearMap`, `Algebra.bimoduleTensorVecEval`, `Algebra.passiveTransformLinearTensor`, `Algebra.passiveCrTransformLinearTensor`: coordinate and vector evaluation of linear tensors valued in `A ⊗[D] A`, passive transformation laws, and commutative collapse.
- `Algebra.polylinearWordSandwichEval`, `Algebra.passiveTransformPolylinearWord`, `Algebra.passiveCrTransformPolylinearWord`, `Algebra.polylinearWordCoordEval`, `Algebra.polylinearWordVecEval`: arbitrary-arity `n`-ary polylinear word sandwich contraction and passive transformation invariance.
- `Algebra.bilinearSandwichEval`, `Algebra.bilinearSandwichTensorEval`, `Algebra.bilinearFactorTransform`, `Algebra.bilinearTensorCoordEval`, `Algebra.bilinearTensorVecEval`, `Algebra.passiveCrTransformBilinearTensor`: 3-fold bilinear sandwich operators on `(A ⊗[D] A) ⊗[D] A` and passive transformation laws.
- `Algebra.tensorDetStar`: the noncommutative `2 × 2` determinant-like tensor `u₁ ⊗ₜ v₂ - v₁ ⊗ₜ u₂` in `A ⊗[D] A`, its alternating properties, skew-symmetric bilinear decomposition, passive transformation laws, and concrete nontrivial witnesses over `Matrix (Fin 2) (Fin 2) ℚ`.

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Cohn 1995](https://doi.org/10.1017/cbo9781139087193), *Skew Fields*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Gelfand, Gelfand, Retakh & Wilson 2005](https://doi.org/10.1016/j.aim.2004.03.018), *Quasideterminants*


### Coordinate Module Equivalence, Homomorphism Matrices, and Active Basis Actions

`PaperLib.LinearAlgebra.NoncommMatrix.CoordinateModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/NoncommMatrix/CoordinateModule.lean) · 88 public theorems · 23 definitions · 826 lines

This module connects finite free left modules over arbitrary noncommutative semirings (equipped with `Module.Basis`) to the column-by-row and row-by-column matrix algebra of `PaperLib.LinearAlgebra.NoncommMatrix.Basic`. It establishes the coordinate linear equivalence, column-by-row and row-by-column homomorphism matrices (including semilinear maps), the additive isomorphisms `(V →ₗ[A] W) ≃+ Matrix`, composition laws, basis transition matrices, automorphism group isomorphisms with `Matrix.CrGL` and `Matrix.RcGL`, and active basis actions.

**Main declarations**

- `Module.Basis.coordLinearEquiv`, `Module.Basis.homCrMatrix`, `Module.Basis.homRcMatrix`, `Module.Basis.semilinearCrMatrix`, `Module.Basis.semilinearRcMatrix`: coordinate linear equivalence and homomorphism / semilinear matrices with evaluation and transpose APIs.
- `Matrix.vecCrMulLinearMap`, `Matrix.vecRcMulLinearMap`, `Module.Basis.homOfCrMatrix`, `Module.Basis.homOfRcMatrix`, `Module.Basis.homCrMatrixAddEquiv`, `Module.Basis.homRcMatrixAddEquiv`, `Module.Basis.homCrMatrix_comp`, `Module.Basis.homRcMatrix_comp`: matrix-generated maps, additive equivalences, and composition.
- `Module.Basis.basisCrTransitionMatrix`, `Module.Basis.basisRcTransitionMatrix`, `Module.Basis.autOfCrGL`, `Module.Basis.autOfRcGL`, `Module.Basis.autEquivCrGLOp`, `Module.Basis.autEquivCrGL`, `Module.Basis.autEquivRcGLOp`, `Module.Basis.autEquivRcGL`, `Matrix.vecCrMulLinearEquiv`, `Matrix.vecRcMulLinearEquiv`, `Module.Basis.basisCrAction`, `Module.Basis.basisRcAction`: transition matrices, automorphism groups, and active basis actions.

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Cohn 1995](https://doi.org/10.1017/cbo9781139087193), *Skew Fields*


### Division-Ring Matrix Rank, Schur-Complement Block Inversion, and Pivot Deflation

`PaperLib.LinearAlgebra.NoncommMatrix.DivisionRingRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/NoncommMatrix/DivisionRingRank.lean) · 81 public theorems · 11 definitions · 976 lines

Flags: 2 formalization caveats

This module develops fundamental matrix rank theory and noncommutative block algebra over arbitrary semirings, rings, and division rings without assuming commutativity of scalar multiplication.

**Main declarations**

- `Matrix.rightMulVecLin`, `Matrix.leftVecMulLin`: canonical `Rᵐᵒᵖ`-linear right action `x ↦ A *ᵥ x` and `R`-linear left action `y ↦ y ᵥ* A` over any semiring `R`.
- `Matrix.rightColSpace`, `Matrix.leftRowSpace`: right column space and left row space as submodules over `Rᵐᵒᵖ` and `R`, bridged to `Submodule.span` of columns and rows.
- `Matrix.divRingRank`: division-ring matrix rank `Module.finrank Dᵐᵒᵖ A.rightColSpace`, with monotonicity, invariance under units and reindexing, field coincidence, rank-nullity (`Matrix.finrank_ker_rightMulVecLin_add_divRingRank`), maximum right-linearly independent columns characterization, rank factorization (`Matrix.exists_eq_mul_fin_divRingRank`), and equality of right column rank and left row rank (`Matrix.finrank_rightColSpace_eq_finrank_leftRowSpace`).
- `Matrix.isUnit_iff_injective_rightMulVecLin`, `Matrix.isUnit_iff_divRingRank_eq`, `Matrix.mul_eq_one_iff_eq_one_mul`: Dedekind finiteness and invertibility characterizations for square matrices over a division ring.
- `Matrix.noncommBlockInv`: explicit noncommutative `2 × 2` block Schur-complement inverse over any ring `R`, with two-sided inverse proofs, `Ring.inverse` identification, and the Schur-bordered CUR increment identity (`Matrix.fromCols_mul_noncommBlockInv_mul_fromRows`).
- `Matrix.pivotDeflate`: rank-one cross (pivot) deflation over a division ring `D`, with row/column annihilation, projection factorizations, and the exact rank reduction theorem `Matrix.divRingRank_pivotDeflate_add_one`.
- Non-vacuity and noncommutativity witnesses over the rational Hamilton quaternions `ℍ[ℚ]`.

**Sources**: [Cohn 1995](https://doi.org/10.1017/cbo9781139087193), *Skew Fields*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Zhang 1997](https://doi.org/10.1016/0024-3795(95)00543-9), *Quaternions and matrices of quaternions*; [Gelfand, Gelfand, Retakh & Wilson 2005](https://doi.org/10.1016/j.aim.2004.03.018), *Quasideterminants*


### Quasideterminant Formulas, Functoriality, and Symmetries of Gauss Decomposition

`PaperLib.LinearAlgebra.NoncommMatrix.GaussSymmetry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/NoncommMatrix/GaussSymmetry.lean) · 14 public theorems · 1 definitions · 765 lines

This module establishes the Gelfand–Retakh quasideterminant formulas, ring-homomorphism functoriality, transpose-opposite anti-automorphism symmetry, leading-block Schur-complement shift invariance, and explicit noncommutative sharpness witnesses for the formal power series Gauss decomposition `M = F * D * E` developed in `PaperLib.LinearAlgebra.NoncommMatrix.PowerSeriesGauss`.

**Main declarations**

- `Matrix.gaussD_eq_quasiDet`, `Matrix.gaussE_eq_quasiDet`, `Matrix.gaussF_eq_quasiDet`: Gelfand–Retakh quasideterminant formulas for the diagonal and triangular Gauss factors.
- `Matrix.ringHom_map_gaussD`, `Matrix.ringHom_map_gaussE`, `Matrix.ringHom_map_gaussF`: functoriality of Gauss factors under arbitrary ring homomorphisms `f : A →+* B`.
- `Matrix.transpose_map_op_gaussD`, `Matrix.transpose_map_op_gaussE`, `Matrix.transpose_map_op_gaussF`: transpose-opposite anti-automorphism symmetry.
- `Matrix.gaussD_blockShift`, `Matrix.gaussE_blockShift`, `Matrix.gaussF_blockShift`: leading-block Schur-complement shift invariance.
- `Matrix.exists_noncomm_powerSeriesGauss_witness`, `Matrix.not_isUnitConstantMatrix_swap`: explicit noncommutative `2 × 2` witness over `M_2(ℚ)` and swap-matrix counterexample.

**Sources**: [Cohn 1995](https://doi.org/10.1017/cbo9781139087193), *Skew Fields*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Gelfand, Gelfand, Retakh & Wilson 2005](https://doi.org/10.1016/j.aim.2004.03.018), *Quasideterminants*; [Gelfand & Retakh 1991](https://doi.org/10.1007/bf01079588), *Determinants of matrices over noncommutative rings*


### Gauss Decomposition of Formal Power Series Matrices over Associative Rings

`PaperLib.LinearAlgebra.NoncommMatrix.PowerSeriesGauss` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/NoncommMatrix/PowerSeriesGauss.lean) · 52 public theorems · 12 definitions · 1,455 lines

Flags: 2 formalization caveats

This module develops the inductive Gauss decomposition $M = F \cdot D \cdot E$ for formal power series matrices $M \in M_N(A\llbracket x \rrbracket)$ congruent to the identity matrix modulo $x$, over an arbitrary (possibly noncommutative) unital associative ring $A$.

**Main declarations**

- `Matrix.powerSeriesMatrixRingEquiv`: canonical ring isomorphism $M_N(A\llbracket x \rrbracket) \simeq+* M_N(A)\llbracket x \rrbracket$.
- `Matrix.IsUnitConstantMatrix`, `Matrix.isUnit_of_isUnitConstantMatrix`, `Matrix.powerSeriesMatrixInv`, `Matrix.mul_powerSeriesMatrixInv`, `Matrix.powerSeriesMatrixInv_mul`, `Matrix.isUnitConstantMatrix_powerSeriesMatrixInv`: unit-constant-term predicate $M \equiv I_N \pmod x$, invertibility, and explicit two-sided power series inverse.
- `Matrix.leadingSubmatrix`, `Matrix.isUnitConstantMatrix_leadingSubmatrix`, `Matrix.IsUpperTriangularUnipotent`, `Matrix.isUnit_of_isUpperTriangularUnipotent`, `Matrix.isUnitConstantMatrix_of_isLowerTriangularUnipotent`, `Matrix.isUnitConstantMatrix_of_isUpperTriangularUnipotent`: leading principal submatrices and upper/lower triangular unipotent matrices.
- `Matrix.gaussD`, `Matrix.gaussDInv`, `Matrix.gaussE`, `Matrix.gaussF`, `Matrix.gaussDMat`, `Matrix.gaussEMat`, `Matrix.gaussFMat`, `Matrix.gauss_decomposition_eq`, `Matrix.gauss_entry_diag`, `Matrix.gauss_entry_upper`, `Matrix.gauss_entry_lower`, `Matrix.gauss_decomposition_unique`: existence, entrywise recurrences, and uniqueness of the Gauss factorization $M = F \cdot D \cdot E$.
- Quasideterminant formulas, functoriality, symmetry, and explicit noncommutative witnesses for the Gauss decomposition are developed in `PaperLib.LinearAlgebra.NoncommMatrix.GaussSymmetry`.

**Sources**: [Cohn 1995](https://doi.org/10.1017/cbo9781139087193), *Skew Fields*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Gelfand, Gelfand, Retakh & Wilson 2005](https://doi.org/10.1016/j.aim.2004.03.018), *Quasideterminants*; [Gelfand & Retakh 1991](https://doi.org/10.1007/bf01079588), *Determinants of matrices over noncommutative rings*


### Gelfand–Retakh Quasideterminants over Associative Rings

`PaperLib.LinearAlgebra.NoncommMatrix.Quasideterminant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/NoncommMatrix/Quasideterminant.lean) · 31 public theorems · 8 definitions · 781 lines

Flags: 1 formalization caveat

This module develops the theory of Gelfand–Retakh quasideterminants $|A|_{p,q}$ for matrices $A \in M_{n+1}(R)$ over an arbitrary associative unital ring $R$: $$|A|_{p,q} = a_{p,q} - r_p (A^{p,q})^{-1} c_q,$$ where $A^{p,q} \in M_n(R)$ is obtained from $A$ by deleting row $p$ and column $q$, $r_p$ is the deleted row without entry $(p,q)$, and $c_q$ is the deleted column without entry $(p,q)$.

**Main declarations**

- `Matrix.minorSubmatrix`, `Matrix.deletedRow`, `Matrix.deletedCol`: deleted $n \times n$ submatrix $A^{p,q}$, row vector $r_p$, and column vector $c_q$.
- `Matrix.quasiDetWith`, `Matrix.quasiDet`: explicit-inverse and canonical `Ring.inverse` Gelfand–Retakh quasideterminant $|A|_{p,q}$, with `Matrix.quasiDet_eq_of_mul_eq_one` and `Matrix.ringHom_map_quasiDet`.
- `Matrix.quasiDet_fin_one`, `Matrix.quasiDet_fin_two_lowerLeft`, `Matrix.quasiDet_fin_two_lowerRight`, `Matrix.quasiDet_fin_two_topLeft`, `Matrix.quasiDet_fin_two_topRight`: $1 \times 1$ and $2 \times 2$ explicit formulas.
- `Matrix.antiDiagBlockInv`, `Matrix.finTwo_mul_antiDiagBlockInv`, `Matrix.antiDiagBlockInv_mul_finTwo`, `Matrix.isUnit_finTwo_of_antiDiag_schur`: noncommutative $2 \times 2$ Schur-complement inverses for anti-diagonal pivots.
- `Matrix.quasiDet_fin_three_dodgson`, `Matrix.quasiDet_fin_three_dodgson_upperRight`: Gelfand–Retakh Dodgson condensation for $3 \times 3$ matrices over arbitrary associative rings.
- `Matrix.quasiDet_lowerTriangularUnipotent_mul`, `Matrix.upperRightSubmatrix_lowerTriangularUnipotent_mul`: invariance of lower-left quasideterminants and upper-right flag coordinates under left multiplication by lower-triangular unipotent matrices.
- `Matrix.quasiDet_fin_two_lowerLeft_comm`, `Matrix.exists_quasiDet_noncomm_witness`: commutative minor-ratio specialization and a noncommutative witness over $M_2(\mathbb{Q})$.

**Sources**: [Cohn 1995](https://doi.org/10.1017/cbo9781139087193), *Skew Fields*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Gelfand, Gelfand, Retakh & Wilson 2005](https://doi.org/10.1016/j.aim.2004.03.018), *Quasideterminants*; [Gelfand & Retakh 1991](https://doi.org/10.1007/bf01079588), *Determinants of matrices over noncommutative rings*


### Division-Ring Matrix Rank Operations, Block Ranks, Submatrix Bounds, and Hermitian Pivots

`PaperLib.LinearAlgebra.NoncommMatrix.RankOperations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/NoncommMatrix/RankOperations.lean) · 28 public theorems · 6 definitions · 1,062 lines

This module extends `PaperLib.LinearAlgebra.NoncommMatrix.DivisionRingRank` with dual row/column fundamental spaces (`Matrix.rightRowSpace`, `Matrix.leftColSpace`), conjugate-transpose rank invariance, block-diagonal and anti-diagonal rank additivity, row/column deletion bounds, the pendant pivot rank-two identity, invertible diagonal scaling invariance, division-ring homomorphism rank preservation, and Hermitian full-rank principal submatrices with row replacement.

**Main declarations**

- `Matrix.rightRowSpace`, `Matrix.leftColSpace`: right row space (`Rᵐᵒᵖ`-submodule of `n → R`) and left column space (`R`-submodule of `m → R`) over any semiring `R`, with span and membership characterizations and `Matrix.finrank_rightRowSpace_eq_finrank_leftColSpace`.
- `Matrix.divRingRank_conjTranspose`, `Matrix.finrank_rightRowSpace_eq_divRingRank_conjTranspose`: conjugate-transpose rank invariance `(Aᴴ).divRingRank = A.divRingRank` over a `[StarRing D]`, and identification of right row rank with `(A.map star).divRingRank`.
- `Matrix.divRingRank_fromBlocks_zero`, `Matrix.divRingRank_fromBlocks_antiDiag`, `Matrix.divRingRank_blockDiagonal'`: exact additivity of division-ring rank on `2 × 2` block-diagonal, block-anti-diagonal, and dependent `blockDiagonal'` matrices.
- `Matrix.divRingRank_submatrix_row_add_one_ge`, `Matrix.divRingRank_submatrix_col_add_one_ge`, `Matrix.divRingRank_submatrix_compl_singleton_le`, `Matrix.le_divRingRank_submatrix_compl_singleton_add_two`, `Matrix.divRingRank_eq_divRingRank_submatrix_compl_pair_add_two`: rank deletion bounds and the pendant pivot rank-two deflation identity.
- `Matrix.divRingRank_diagonal_mul_mul_diagonal`, `Matrix.divRingRank_diagonal_mul_conjTranspose_diagonal`, `Matrix.divRingRank_map`, `Matrix.divRingRank_map_of_field`: diagonal scaling invariance and rank preservation under division-ring and field embeddings.
- `Matrix.IsHermitian.exists_principal_submatrix_isUnit`, `Matrix.IsHermitian.exists_row_eq_sum_and_isUnit_replace`: existence of a full-rank invertible principal submatrix for any Hermitian matrix over a `[DivisionRing D] [StarRing D]`, and basis-exchange row replacement preserving principal invertibility.
- Concrete quaternion examples over `ℍ[ℚ]` illustrating rank coincidence for Hermitian matrices, left/right row-rank asymmetry, and invertible Hermitian principal submatrices.

**Sources**: [Cohn 1995](https://doi.org/10.1017/cbo9781139087193), *Skew Fields*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Zhang 1997](https://doi.org/10.1016/0024-3795(95)00543-9), *Quaternions and matrices of quaternions*; [Gelfand, Gelfand, Retakh & Wilson 2005](https://doi.org/10.1016/j.aim.2004.03.018), *Quasideterminants*


