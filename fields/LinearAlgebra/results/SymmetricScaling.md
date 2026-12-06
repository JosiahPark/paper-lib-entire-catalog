# Symmetric Scaling

Area `PaperLib.LinearAlgebra.SymmetricScaling` of DeepMind's PaperLib: 1 modules, 69 public theorems, 8 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 69 | Symmetric Positive Matrix Scaling and Out-of-Sample Kernel Barycenters |

### Symmetric Positive Matrix Scaling and Out-of-Sample Kernel Barycenters

`PaperLib.LinearAlgebra.SymmetricScaling.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SymmetricScaling/Basic.lean) · 69 public theorems · 8 definitions · 831 lines

This module develops symmetric positive diagonal matrix scaling (`D(v) R D(v)`, symmetric Sinkhorn–Knopp / DAD congruence) for symmetric nonnegative real matrices with strictly positive diagonal, together with out-of-sample kernel probability weights and ensemble convex-hull containment:

1. **Symmetric diagonal congruence (`Matrix.dadScale`)**: entrywise symmetric scaling `v i * R i j * v j` defined without decidable equality, matrix factorization `diagonal v * R * diagonal v`, multiplicative semigroup action, transposition and symmetry preservation, and entrywise nonnegativity and positivity laws.
2. **Uniform positive symmetric scaling (`Matrix.IsUniformDADScaling`)**: positive scaling vectors achieving constant row and column sums `c`, symmetry reduction to row sums, total entry mass `Fintype.card ι * c`, square-root target rescaling `v ↦ √a • v`, and doubly stochastic realization at `c = 1`.
3. **Variational existence and global uniqueness (`Matrix.existsUnique_isUniformDADScaling`)**: global vector-level uniqueness via strict exponential monotonicity on logarithmic potentials (`Matrix.IsUniformDADScaling.eq`), coercive variational existence on the zero-sum hyperplane, the canonical scaling vector `Matrix.uniformDADScalingVec`, and the uniform marginal normalization `c = (Fintype.card ι : ℝ)⁻¹` of total mass `1`.
4. **Out-of-sample kernel probability weights (`Matrix.dadOutOfSampleWeights`)**: normalized kernel weights `(v i * r i) / ∑ j, v j * r j`, positivity, unit sum, bundled standard-simplex membership (`Convexity.StdSimplex`), invariance under nonzero scalar rescaling, in-sample row consistency with `Matrix.dadScale`, and convex-hull containment `∑ i, dadOutOfSampleWeights v r i • X i ∈ convexHull ℝ (Set.range X)`.
5. **Sharpness and rational benchmark witnesses**: non-uniqueness on the `2 × 2` swap matrix `Matrix.of ![![0, 1], ![1, 0]]` with zero diagonal, non-existence for `c ≤ 0`, and an explicit non-uniform `2 × 2` rational scaling witness.

**Main declarations**

- `Matrix.dadScale`, `Matrix.dadScale_def`, `Matrix.dadScale_apply`, `Matrix.dadScale_eq_diagonal_mul_mul_diagonal`, `Matrix.dadScale_one`, `Matrix.dadScale_mul_vec`, `Matrix.transpose_dadScale`, `Matrix.IsSymm.dadScale`, `Matrix.dadScale_nonneg`, `Matrix.dadScale_pos`, `Matrix.dadScale_diag_pos`.
- `Matrix.IsUniformDADScaling`, `Matrix.isUniformDADScaling_def`, `Matrix.isUniformDADScaling_iff`, `Matrix.isUniformDADScaling_iff_of_isSymm`, `Matrix.IsUniformDADScaling.smul_target`, `Matrix.IsUniformDADScaling.sum_sum_dadScale`, `Matrix.IsUniformDADScaling.dadScale_mem_doublyStochastic`.
- `Matrix.IsUniformDADScaling.eq`, `Matrix.exists_isUniformDADScaling`, `Matrix.existsUnique_isUniformDADScaling`, `Matrix.uniformDADScalingVec`, `Matrix.uniformDADScalingVec_spec`, `Matrix.eq_uniformDADScalingVec_of_isUniformDADScaling`, `Matrix.existsUnique_isUniformDADScaling_inv_card`, `Matrix.sum_sum_dadScale_uniformDADScalingVec_inv_card`.
- `Matrix.dadOutOfSampleWeights`, `Matrix.dadOutOfSampleStdSimplex`, `Matrix.dadOutOfSampleWeights_mem_stdSimplex`, `Matrix.dadOutOfSampleWeights_row_eq`, `Matrix.sum_dadOutOfSampleWeights_smul_mem_convexHull`.
- `Matrix.isUniformDADScaling_swapMatrixFinTwo_one`, `Matrix.isUniformDADScaling_swapMatrixFinTwo_two_half`, `Matrix.not_existsUnique_isUniformDADScaling_swapMatrixFinTwo`, `Matrix.not_exists_isUniformDADScaling_of_nonpos`, `Matrix.uniformDADScalingVec_benchmarkMatrixFinTwo_eq`.

**Literature-linked results**

- *theorem, close match* — Exhibits non-uniqueness of uniform positive DAD scaling on reducible/zero-diagonal permutation matrices (2 x 2 swap matrix). (1 declaration; Marshall & Olkin 1968; Knight 2008)

**Sources**: [Marshall & Olkin 1968](https://doi.org/10.1007/bf02170999), *Scaling of matrices to achieve specified row and column sums*; [Knight 2008](https://doi.org/10.1137/060659624), *The Sinkhorn–Knopp Algorithm: Convergence and Applications*; [Sinkhorn & Knopp 1967](https://doi.org/10.2140/pjm.1967.21.343), *Concerning nonnegative matrices and doubly stochastic matrices*


