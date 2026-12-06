# Thin System

Area `PaperLib.LinearAlgebra.ThinSystem` of DeepMind's PaperLib: 1 modules, 67 public theorems, 12 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 67 | Row-Thin Matrices, Thin Linear Combinations, and Compactness |

### Row-Thin Matrices, Thin Linear Combinations, and Compactness

`PaperLib.LinearAlgebra.ThinSystem.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/ThinSystem/Basic.lean) · 67 public theorems · 12 definitions · 853 lines

Purely algebraic theory of infinite linear equation systems with finite row supports, thin families of functions, thin linear independence, and the Cowen–Emerson compactness theorem:

1. **Row-thin and column-thin matrices (`Matrix.IsRowThin`, `Matrix.IsColThin`)**: finite row and column supports, zero-matrix instances, transpose duality, automatic thinness on finite index types, and submatrix preservation under injective column/row reindexing.
2. **Thin matrix-vector multiplication (`Matrix.thinMulVec`, `Matrix.IsRowThin.thinMulVecLin`)**: guarded reduction to explicit finite sums, algebraic laws, bundled `R`-linear map over commutative semirings, and compatibility with `Matrix.mulVec` when `J` is a `Fintype`.
3. **Cowen–Emerson compactness (`Matrix.IsThinSolvable`, `Matrix.IsRowThin.exists_thinMulVec_eq_iff_forall_finset`)**: over any division ring `K`, a row-thin system `A x = b` is globally solvable iff every finite subsystem `F : Finset I` is solvable, via `Matrix.IsRowThin.ker_rowCombination_le_ker` and subspace functional extension.
4. **Thin families and thin linear independence (`IsThinFamily`, `thinLinearCombination`, `IsThinlyIndependent`)**: matrix row/column duality, implication to finitary `LinearIndependent` over rings, and equivalence when `J` is finite.
5. **Infinite witnesses and hypothesis-sharpness counterexamples**: `Matrix.natDiffMatrix` over `ℚ`, `Matrix.bezoutThinMatrix` over `ℤ`, and `zmod2UnitOnesFamily` over `ZMod 2`.

**Main declarations**

- `Matrix.IsRowThin`, `Matrix.IsColThin`, `Matrix.isRowThin_zero`, `Matrix.isColThin_zero`, `Matrix.isRowThin_transpose_iff`, `Matrix.isColThin_transpose_iff`, `Matrix.IsRowThin.of_finite`, `Matrix.IsColThin.of_finite`, `Matrix.IsRowThin.submatrix`, `Matrix.IsColThin.submatrix`.
- `Matrix.thinMulVec`, `Matrix.thinMulVec_eq_sum_of_support_subset`, `Matrix.IsRowThin.thinMulVec_eq_sum`, `Matrix.thinMulVec_zero`, `Matrix.zero_thinMulVec`, `Matrix.thinMulVec_single`, `Matrix.IsRowThin.thinMulVec_add`, `Matrix.IsRowThin.thinMulVec_neg`, `Matrix.IsRowThin.thinMulVec_sub`, `Matrix.IsRowThin.thinMulVec_smul`, `Matrix.IsRowThin.thinMulVecLin`, `Matrix.thinMulVec_eq_mulVec`.
- `Matrix.IsThinSolvable`, `Matrix.IsRowThin.rowFinsupp`, `Matrix.IsRowThin.ker_rowCombination_le_ker`, `Matrix.IsRowThin.exists_thinMulVec_eq_iff_forall_finset`, `Matrix.IsRowThin.isThinSolvable_iff_forall_finset`, `Matrix.IsRowThin.exists_finset_not_solvable_of_not_exists`.
- `IsThinFamily`, `thinLinearCombination`, `IsThinlyIndependent`, `Matrix.isThinFamily_cols_iff`, `Matrix.isThinFamily_rows_iff`, `Matrix.isThinlyIndependent_cols_iff`, `Matrix.isThinlyIndependent_rows_iff`, `IsThinlyIndependent.linearIndependent`, `isThinlyIndependent_iff_linearIndependent_of_finite`.
- `Matrix.natDiffMatrix`, `Matrix.isThinSolvable_natDiffMatrix_rat`, `Matrix.bezoutThinMatrix`, `Matrix.bezoutThinMatrix_compactness_counterexample`, `zmod2UnitOnesFamily`, `zmod2UnitOnesFamily_thin_linearIndependent_not_thinlyIndependent`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Cowen & Emerson 1996](https://doi.org/10.1007/bf00370839), *A compactness theorem for linear equations*


