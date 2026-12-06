# Half Diag Dominant

Area `PaperLib.LinearAlgebra.HalfDiagDominant` of DeepMind's PaperLib: 1 modules, 23 public theorems, 2 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `HalfDiagDominant` | 23 | Half-Diagonally Dominant Matrices and Rank Lower Bounds |

### Half-Diagonally Dominant Matrices and Rank Lower Bounds

`PaperLib.LinearAlgebra.HalfDiagDominant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/HalfDiagDominant.lean) · 23 public theorems · 2 definitions · 410 lines

This module develops half-row and half-column diagonal dominance for finite square matrices over normed groups and normed fields, generalizing strict diagonal dominance (`DiagDominant`) by relaxing the dominance factor from `1` to `2`:

1. **Predicates and closure properties**: `Matrix.IsHalfRowDiagDominant` and `Matrix.IsHalfColDiagDominant`, together with `_def` and `@[grind =] _iff` expansions, transpose duality, principal equivalence reindexing, implications from strict diagonal dominance, diagonal nonvanishing, diagonal matrix and diagonal-scaling characterizations, and Hermitian equivalence over `ℝ` and `ℂ`.
2. **Half-diagonal dominance rank lower bound**: over any `[NormedField K]` (including `ℝ` and `ℂ`), any half-row or half-column diagonally dominant matrix `A : Matrix n n K` satisfies `Fintype.card n ≤ 2 * A.rank` (and `(Fintype.card n : ℝ) / 2 ≤ (A.rank : ℝ)`), proved via maximum-volume basis submatrix extraction, Cramer's column-swap bound, and Levy–Desplanques nonsingularity on the complementary principal submatrix.
3. **Extremal and boundary-sharpness witnesses**: concrete `2 × 2` and `3 × 3` real all-ones witnesses establishing non-vacuity, equality attainment `Fintype.card (Fin 2) = 2 * A.rank`, failure of strict diagonal dominance, and necessity of the strict `< 2 * ‖A i i‖` threshold.

**Main declarations**

- `Matrix.IsHalfRowDiagDominant`, `Matrix.isHalfRowDiagDominant_def`, `Matrix.isHalfRowDiagDominant_iff`.
- `Matrix.IsHalfColDiagDominant`, `Matrix.isHalfColDiagDominant_def`, `Matrix.isHalfColDiagDominant_iff`, `Matrix.isHalfColDiagDominant_iff_transpose`.
- `Matrix.isHalfRowDiagDominant_submatrix_equiv`, `Matrix.isHalfColDiagDominant_submatrix_equiv`.
- `Matrix.IsStrictlyRowDiagDominant.isHalfRowDiagDominant`, `Matrix.IsStrictlyColDiagDominant.isHalfColDiagDominant`, `Matrix.IsHalfRowDiagDominant.norm_diag_pos`, `Matrix.IsHalfColDiagDominant.norm_diag_pos`, `Matrix.IsHalfRowDiagDominant.diag_ne_zero`, `Matrix.IsHalfColDiagDominant.diag_ne_zero`, `Matrix.isHalfRowDiagDominant_diagonal_iff`, `Matrix.IsHalfRowDiagDominant.diagonal_mul`, `Matrix.isHalfRowDiagDominant_diagonal_mul_iff`, `Matrix.IsHermitian.isHalfColDiagDominant_iff`.
- `Matrix.IsHalfRowDiagDominant.card_le_two_mul_rank`, `Matrix.IsHalfRowDiagDominant.half_card_le_rank`, `Matrix.IsHalfColDiagDominant.card_le_two_mul_rank`, `Matrix.IsHalfColDiagDominant.half_card_le_rank`.
- `Matrix.isHalfRowDiagDominant_fin_two_allOnes`, `Matrix.not_isHalfRowDiagDominant_fin_three_allOnes`.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Taussky 1949](https://doi.org/10.1080/00029890.1949.11990209), *A Recurring Theorem on Determinants*


