# Structured Tensor

Area `PaperLib.LinearAlgebra.StructuredTensor` of DeepMind's PaperLib: 19 modules, 1,279 public theorems, 187 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BTensor` | 79 | B-Tensors, B₀-Tensors, and Yuan–You Structural Decomposition |
| `Basic` | 111 | Cubic Tensors, Mode Products, Contractions, and Fréchet Calculus |
| `Circulant` | 35 | Circulant Cubic Tensors and Row-Reduction B-Tensor Criteria |
| `CompletelyPositive` | 99 | Completely Positive, Strongly Completely Positive, and Infinitely Divisible Cubic Tensors |
| `Determinant` | 20 | Determinants of Cubic Tensors via Multivariate Resultants |
| `Dominance` | 123 | Positive Semidefiniteness, P₀-Tensors, Z-Tensors, and Diagonal Dominance |
| `DoubleBTensor` | 55 | Double B-Tensors, Mode-0 Slice Bounds, and Positive Definiteness |
| `Eigenvalue` | 116 | Z-Eigenvalues and H-Eigenvalues of Real Cubic Tensors |
| `GeneralProduct` | 66 | General Product, Rectangular Mode Products, and Slice Polynomials of Cubic Tensors |
| `Gershgorin` | 88 | Symmetrization, Complex Eigenpairs, and Qi's Gershgorin Theorem |
| `HTensor` | 77 | Tensor Comparison Matrices, M-Tensors, H-Tensors, and Quasi-Strict Diagonal Dominance |
| `LowDimCopositivity` | 11 | Low-Dimensional Copositivity for $S_{3,2}$ and $S_{3,3}$ Cubic Tensors |
| `MaxEigenvalue` | 39 | Complex E-Eigenvalues, All-Order Z-Eigenpairs, and Maximal Z-Eigenvalues |
| `Nekrasov` | 64 | Nekrasov Matrices, Nekrasov Tensors, and Nekrasov Z-Tensors |
| `Positivity` | 114 | Positivity, Copositivity, Diagonalizability, and Qi Sphere Criteria for Cubic Tensors |
| `Quartic` | 72 | Positive Semidefinite Congruence, Subtensor Transforms, and Quartic Criteria |
| `RobustEigenvector` | 31 | Symmetric Rank-One Powers, Frame Tensors, and Robust Eigenvectors |
| `SymmetricTrace` | 50 | Traceless Cubic Tensors and Irreducible Rank-2 and Rank-3 Trace Decompositions |
| `SymmetricTraceRank4` | 29 | Irreducible Rank-4 Symmetric Tensor Trace Decomposition |

### B-Tensors, B₀-Tensors, and Yuan–You Structural Decomposition

`PaperLib.LinearAlgebra.StructuredTensor.BTensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/StructuredTensor/BTensor.lean) · 79 public theorems · 8 definitions · 1,363 lines

Theory of Song–Qi $B$-tensors and $B_0$-tensors on real cubic tensors `CubicTensor m n ℝ := (Fin m → Fin n) → ℝ`, building on `StructuredTensor.Dominance`.

**Main declarations**

- **Predicates and basic algebraic closure**: `CubicTensor.IsBTensor`, `CubicTensor.IsB0Tensor` (`_def`, `@[grind =]` `_iff`, `_iff_mul`, `rowSum_pos`, `rowSum_nonneg`, `offDiag_lt`, `offDiag_le`, `isB0Tensor_zero`, `isBTensor_identity`, `isB0Tensor_identity`, `isB0Tensor_allOne`, `isBTensor_add`, `isB0Tensor_add`, `isBTensor_add_of_isB0Tensor`, `isBTensor_smul_iff`, `isB0Tensor_smul_iff`, `IsB0Tensor.smul`, `rowSum_two_eq_sum`, `isBTensor_two_iff`, `isB0Tensor_two_iff`).
- **$Z$-tensor equivalence (Song–Qi Theorem 8) and Peña's order-2 inclusions**: `CubicTensor.IsZTensor.isBTensor_iff_forall_rowSum_pos`, `CubicTensor.IsZTensor.isBTensor_iff_isStrictlyDiagDominant`, `CubicTensor.IsZTensor.isB0Tensor_iff_forall_rowSum_nonneg`, `CubicTensor.IsZTensor.isB0Tensor_iff_isDiagDominant`, `CubicTensor.IsZTensor.isPTensor_of_isBTensor`, `CubicTensor.IsZTensor.isP0Tensor_of_isB0Tensor`, `CubicTensor.isP0Tensor_two_iff_forall_principalMinor_nonneg`, `CubicTensor.IsB0Tensor.isP0Tensor_two`, `CubicTensor.IsBTensor.isPTensor_two`, `CubicTensor.IsBTensor.isPMatrix_toMatrix`, `CubicTensor.IsB0Tensor.principalMinor_nonneg_toMatrix`.
- **Positive-off-diagonal symmetry, Yuan–You decomposition, and Song–Qi Theorem 4**: `CubicTensor.IsPosOffDiagSymmetric` (`_def`, `@[grind =]` `_iff`, `IsSymmetric.isPosOffDiagSymmetric`, `IsZTensor.isPosOffDiagSymmetric`), `CubicTensor.posOffDiagRows` (`_def`, `@[simp, grind =]` `mem_posOffDiagRows`, `posOffDiagRows_eq_empty_iff_isZTensor`), `CubicTensor.IsPosOffDiagSymmetric.decomp_of_isB0Tensor`, `CubicTensor.IsPosOffDiagSymmetric.decomp_of_isBTensor`, `CubicTensor.IsSymmetric.of_eq_add_sum_partiallyAllOne`, `CubicTensor.IsSymmetric.isPosSemidef_of_isB0Tensor`, `CubicTensor.IsSymmetric.isP0Tensor_of_isB0Tensor`, `CubicTensor.IsSymmetric.isPosDef_of_isBTensor`, `CubicTensor.IsSymmetric.isPTensor_of_isBTensor`.
- **Sharpness and counterexample witnesses**: `CubicTensor.not_isB0Tensor_partiallyAllOne`, `CubicTensor.isB0Tensor_partiallyAllOne_singleton`, `CubicTensor.not_isB0Tensor_partiallyAllOne_fin_three`, `CubicTensor.posOffDiagSymmNonSymmWitness`, `CubicTensor.posOffDiagSymmNonSymmWitness_decomp`, `CubicTensor.yuanYouQuarticWitness`, `CubicTensor.not_isP0Tensor_identity_three_two`, and positive, negative, and separation `exists_*` witnesses across orders `2`, `3`, and `4`.

**Literature-linked results**

- *theorem, close match* — Establishes separation witnesses showing even-order B-tensors and B0-tensors need not be P0-tensors. (2 declarations; Song & Qi 2014; Qi & Luo 2017)

**Sources**: [Song & Qi 2014](https://doi.org/10.1007/s10957-014-0616-5), *Properties of Some Classes of Structured Tensors*; [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*


### Cubic Tensors, Mode Products, Contractions, and Fréchet Calculus

`PaperLib.LinearAlgebra.StructuredTensor.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/StructuredTensor/Basic.lean) · 111 public theorems · 20 definitions · 997 lines

Reusable Layer 3 foundation for order-`m`, dimension-`n` cubic tensors `CubicTensor m n R := (Fin m → Fin n) → R` over an arbitrary scalar type `R`.

**Main declarations**

- `CubicTensor`: order-`m`, dimension-`n` cubic tensor type `(Fin m → Fin n) → R`.
- `CubicTensor.countModeIdx`, `CubicTensor.diagonal`, `CubicTensor.identity`, `CubicTensor.IsDiagonal`, `CubicTensor.IsSymmetric`, `CubicTensor.toMatrix`, `CubicTensor.ofMatrix`: structural definitions, predicates, and order-2 matrix equivalence.
- `CubicTensor.modeMatrixProd`, `CubicTensor.modeVecProd`, `CubicTensor.multiVecProd`, `CubicTensor.allModeMatrixProd`, `CubicTensor.foldl_modeMatrixProd_eq_allModeMatrixProd`: mode products, fold identity, symmetry preservation, unit, and associativity laws.
- `CubicTensor.homogForm`, `CubicTensor.vecContract`, `CubicTensor.matContract`: contractions `A x^m`, `A x^{m-1}`, `A x^{m-2}`, contraction chain, order-2 specializations, diagonal formulas, `allModeMatrixProd` change of variables, homogeneity, zero vanishing, symmetry / Hermitianness, and linearity in `A`.
- `CubicTensor.continuous_homogForm`, `CubicTensor.continuous_vecContract`, `CubicTensor.continuous_matContract`, `CubicTensor.contDiff_homogForm`, `CubicTensor.contDiff_vecContract`, `CubicTensor.differentiable_homogForm`, `CubicTensor.differentiable_vecContract`, `CubicTensor.homogFormFDeriv`, `CubicTensor.vecContractFDeriv`, `CubicTensor.IsSymmetric.hasFDerivAt_homogForm`, `CubicTensor.IsSymmetric.hasFDerivAt_vecContract`: smoothness and exact Fréchet calculus over `ℝ`.
- `CubicTensor.nonSymmWitness`, `CubicTensor.symmNonDiagWitness`: `Fin 2` positive and negative witnesses for `IsDiagonal` and `IsSymmetric`.

**Sources**: [Kolda & Bader 2009](https://doi.org/10.1137/07070111x), *Tensor Decompositions and Applications*; [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Qi 2005](https://doi.org/10.1016/j.jsc.2005.05.007), *Eigenvalues of a real supersymmetric tensor*


### Circulant Cubic Tensors and Row-Reduction B-Tensor Criteria

`PaperLib.LinearAlgebra.StructuredTensor.Circulant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/StructuredTensor/Circulant.lean) · 35 public theorems · 7 definitions · 395 lines

Reusable theory of cyclic shift permutations on `Fin n`, circulant cubic tensors `CubicTensor.IsCirculant`, mode-0 row and off-diagonal shift bijections, single-row B-tensor criteria, and equivalence of B-tensors and double B-tensors for circulant tensors (Chen–Qi 2016), proved under standard Lean axioms.

**Main declarations**

- **Cyclic shifts on `Fin n`**: `CubicTensor.finCycSucc`, `CubicTensor.finCycPred`, `CubicTensor.finCycShiftEquiv`, `CubicTensor.val_pow_finCycShiftEquiv`, and `CubicTensor.pow_finCycShiftEquiv_zero`.
- **Circulant tensors and row-shift equivalences**: `CubicTensor.IsCirculant`, `CubicTensor.shiftRowEquiv`, `CubicTensor.shiftOffDiagEquiv`, and row-invariance theorems (`IsCirculant.diag_eq_zero`, `IsCirculant.sum_rowIdxSet_eq`, `IsCirculant.offDiagMaxPos_eq`, `IsCirculant.sum_offDiagMaxPos_sub_eq`).
- **Single-row B-tensor and double B-tensor equivalence (Chen–Qi 2016)**: `CubicTensor.IsCirculant.isBTensor_iff_row_zero`, `CubicTensor.IsCirculant.isBTensor_iff_diag_sub_offDiagMaxPos_zero`, and `CubicTensor.IsCirculant.isBTensor_iff_isDoubleBTensor`.
- **Separation witness**: `CubicTensor.circulantBTensorWitness` and `CubicTensor.exists_isBTensor_not_isDiagDominant`.

**Literature-linked results**

- *theorem, close match* — Constructs explicit circulant symmetric positive-definite B-tensors that are neither Z-tensors nor diagonally dominant. (2 declarations; Chen & Qi 2016; Song & Qi 2014)

**Sources**: [Chen & Qi 2016](https://doi.org/10.3934/jimo.2016.12.1227), *Circulant tensors with applications to spectral hypergraph theory and stochastic process*; [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Song & Qi 2014](https://doi.org/10.1007/s10957-014-0616-5), *Properties of Some Classes of Structured Tensors*


### Completely Positive, Strongly Completely Positive, and Infinitely Divisible Cubic Tensors

`PaperLib.LinearAlgebra.StructuredTensor.CompletelyPositive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/StructuredTensor/CompletelyPositive.lean) · 99 public theorems · 9 definitions · 1,009 lines

Positivity and Hadamard product theory for `CubicTensor m n R := (Fin m → Fin n) → R`: sum and congruence closure plus spectral bridges for `CubicTensor.IsPosSemidef`, symmetric rank-1 outer powers, completely positive and strongly completely positive tensors (Qi–Xu–Xu 2014), Schur/Hadamard products and powers (Luo–Qi 2016), and infinite divisibility.

**Main declarations**

- `CubicTensor.isPosSemidef_sum`, `CubicTensor.isPosSemidef_allModeMatrixProd`, `CubicTensor.homogForm_eq_zero_of_isPosSemidef_of_odd`, `CubicTensor.isPosSemidef_iff_minZEigenvalue_nonneg`, `CubicTensor.isPosSemidef_iff_minHEigenvalue_nonneg`: sum and all-mode congruence closure, odd-order vanishing, and variational spectral bridges for `IsPosSemidef`.
- `CubicTensor.symOuterPow`: rank-1 outer power `∏ k, v (idx k)` with symmetry, scaling, multiplicativity, `allModeMatrixProd_symOuterPow`, `homogForm_symOuterPow`, `vecContract_symOuterPow`.
- `CubicTensor.IsCompletelyPositive`, `CubicTensor.IsStronglyCompletelyPositive`: Qi–Xu–Xu (2014) decompositions, weighted constructors `isCompletelyPositive_of_sum_smul_symOuterPow` and `isStronglyCompletelyPositive_of_sum_smul_symOuterPow`, even-order positivity, and H-eigenvalue positivity for **all** orders `1 ≤ m` (`IsStronglyCompletelyPositive.pos_of_isHEigenvalue`).
- `CubicTensor.entryMap`, `CubicTensor.hadamardProd`, `CubicTensor.hadamardPow`, `CubicTensor.hadamardRpow`, `CubicTensor.IsInfinitelyDivisible`: Luo–Qi (2016) Hadamard closure and `isInfinitelyDivisible_of_forall_pos_isCompletelyPositive_hadamardRpow`.
- Witnesses: `not_isStronglyCompletelyPositive_const_one` (`2 ≤ m`, `2 ≤ n`) and `CubicTensor.posDefNotHadamardSqWitness` (`not_isPosSemidef_hadamardPow_two_posDefNotHadamardSqWitness`).

**Literature-linked results**

- *theorem, close match* — Characterizes even-order positive semidefiniteness via nonnegativity of minimal Z- and H-eigenvalues and demonstrates failure of Schur-product closure for general PSD order-4 tensors. (3 declarations; Qi 2005; Qi, Xu & Xu 2014; Qi & Luo 2017)

**Sources**: [Qi, Xu & Xu 2014](https://doi.org/10.1137/13092232x), *Nonnegative Tensor Factorization, Completely Positive Tensors, and a Hierarchical Elimination Algorithm*; [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Qi 2005](https://doi.org/10.1016/j.jsc.2005.05.007), *Eigenvalues of a real supersymmetric tensor*


### Determinants of Cubic Tensors via Multivariate Resultants

`PaperLib.LinearAlgebra.StructuredTensor.Determinant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/StructuredTensor/Determinant.lean) · 20 public theorems · 1 definitions · 300 lines

Theory of the Hu–Huang–Ling–Qi (2013) resultant determinant of an order-`m`, dimension-`n` cubic tensor `A : CubicTensor m n R` over an arbitrary commutative ring `R`, built on `PaperLib.LinearAlgebra.StructuredTensor.GeneralProduct` and `PaperLib.RingTheory.MvPolynomial.MacaulayResultant.ZeroLocus`.

**Main declarations**

- `CubicTensor.det`, `CubicTensor.det_def`, `CubicTensor.det_eq_multivariateResultant`, `CubicTensor.det_of_dimension_zero`, `CubicTensor.det_castOrder`, `CubicTensor.map_det`: resultant-based tensor determinant, order-cast invariance, and ring-homomorphism functoriality.
- `CubicTensor.det_two_eq_toMatrix_det`, `CubicTensor.det_ofMatrix`, `CubicTensor.det_eq_zero_iff`: order-2 coincidence with `Matrix.det` and projective contraction zero-locus theorem over algebraically closed fields.
- `CubicTensor.det_diagonal`, `CubicTensor.det_identity`: Hu–Huang–Ling–Qi (2013) diagonal and identity tensor determinant formulas.
- `CubicTensor.det_genProd`, `CubicTensor.det_ofMatrix_genProd_ofMatrix_eq`, `CubicTensor.det_ofMatrix_genProd_ofMatrix`, `CubicTensor.det_allModeMatrixProd`, `CubicTensor.det_allModeMatrixProd_of_det_eq_one`, `CubicTensor.IsPermCongruent.det_eq`: Shao–Shan–Zhang (2013) multiplicativity under `genProd`, Shao's (2013) two-sided matrix product identities, all-mode congruence scaling, unimodular invariance, and permutational congruence invariance.
- `CubicTensor.det_diagonal_three_two_witness`, `CubicTensor.det_allModeMatrixProd_three_two_witness`, `CubicTensor.det_allModeMatrixProd_three_two_singular_witness`, `CubicTensor.exists_det_ne_zero_and_eq_zero_three_two`: explicit order-3, dimension-2 witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves reduction to the classical matrix determinant at order 2, the all-mode matrix product determinant scaling law, and permutation-congruence invariance. (3 declarations; Hu, Huang, Ling & Qi 2013; Shao 2013)

**Sources**: [Hu, Huang, Ling & Qi 2013](https://doi.org/10.1016/j.jsc.2012.10.001), *On determinants and eigenvalue theory of tensors*; [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Qi 2005](https://doi.org/10.1016/j.jsc.2005.05.007), *Eigenvalues of a real supersymmetric tensor*; [Shao 2013](https://doi.org/10.1016/j.laa.2013.07.010), *A general product of tensors with applications*


### Positive Semidefiniteness, P₀-Tensors, Z-Tensors, and Diagonal Dominance

`PaperLib.LinearAlgebra.StructuredTensor.Dominance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/StructuredTensor/Dominance.lean) · 123 public theorems · 14 definitions · 1,299 lines

Reusable positivity, spectral, and structural theory for cubic tensors `CubicTensor m n R := (Fin m → Fin n) → R`, building on `StructuredTensor.Basic`, `StructuredTensor.Positivity`, and `StructuredTensor.Eigenvalue`.

**Main declarations**

- Positive semidefiniteness and $P_0$-tensors: `CubicTensor.IsPosSemidef`, `CubicTensor.IsP0Tensor` (`_def` / `@[simp, grind =]` `_iff` APIs), closure laws, diagonal/identity criteria, odd-order vanishing of `IsPosSemidef`, and the order-2 symmetric matrix equivalence `CubicTensor.IsSymmetric.isPosSemidef_two_iff_posSemidef_toMatrix`.
- Song–Qi spectral theory for $P$- and $P_0$-tensors: `CubicTensor.IsPTensor.hEigenvalue_pos`, `CubicTensor.IsP0Tensor.hEigenvalue_nonneg`, `CubicTensor.IsPTensor.zEigenvalue_pos`, `CubicTensor.IsP0Tensor.zEigenvalue_nonneg`, `CubicTensor.IsZEigenpair.neg_of_odd`, `CubicTensor.IsPTensor.not_isZEigenvalue_of_odd`, `CubicTensor.IsP0Tensor.zEigenvalue_eq_zero_of_odd`, `CubicTensor.not_isPTensor_of_odd`, `CubicTensor.IsSymmetric.isPTensor_iff_isPosDef`, and `CubicTensor.IsSymmetric.isP0Tensor_iff_isPosSemidef` (for both even and odd orders `m ≥ 1`).
- $Z$-tensors, row sums, and diagonal dominance: `CubicTensor.IsZTensor`, `CubicTensor.rowSum`, `CubicTensor.offDiagRowAbsSum`, `CubicTensor.IsDiagDominant`, `CubicTensor.IsStrictlyDiagDominant`, `CubicTensor.IsDiagDominant.isP0Tensor`, `CubicTensor.IsStrictlyDiagDominant.isPTensor`, `CubicTensor.IsDiagDominant.isPosSemidef_of_isSymmetric`, and `CubicTensor.IsStrictlyDiagDominant.isPosDef_of_isSymmetric`.
- Principal sub-tensors and partially all-one tensors: `CubicTensor.principalSubtensor`, `CubicTensor.IsPrincipalSubtensor`, closure under `IsSymmetric`, `IsPosDef`, `IsPosSemidef`, `IsPTensor`, `IsP0Tensor`, and `IsZTensor`, together with `CubicTensor.partiallyAllOne`, `CubicTensor.allOne`, `CubicTensor.homogForm_partiallyAllOne`, `CubicTensor.isPosSemidef_partiallyAllOne`, and `CubicTensor.rowSum_partiallyAllOne`.
- Concrete `Fin 2` witnesses: `CubicTensor.p0NonPsdNonPWitness`, `CubicTensor.zDiagDomNonSymmWitness`, and positive, negative, and separation `exists_*` theorems.

**Sources**: [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Ding, Qi & Wei 2013](https://doi.org/10.1016/j.laa.2013.08.038), *M-tensors and nonsingular M-tensors*; [Qi 2005](https://doi.org/10.1016/j.jsc.2005.05.007), *Eigenvalues of a real supersymmetric tensor*; [Song & Qi 2014](https://doi.org/10.1007/s10957-014-0616-5), *Properties of Some Classes of Structured Tensors*


### Double B-Tensors, Mode-0 Slice Bounds, and Positive Definiteness

`PaperLib.LinearAlgebra.StructuredTensor.DoubleBTensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/StructuredTensor/DoubleBTensor.lean) · 55 public theorems · 7 definitions · 894 lines

Reusable theory of mode-0 row slice index sets, positive off-diagonal row maxima, row-index characterizations of Z-tensors, diagonal dominance, and B-tensors, and Li–Li double B-tensors on order-`m`, dimension-`n` cubic tensors `CubicTensor m n R`, proved under standard Lean axioms.

**Main declarations**

- **Mode-0 slice index sets and positive off-diagonal maxima**: `CubicTensor.rowIdxSet`, `CubicTensor.offDiagRowIdxSet`, `CubicTensor.offDiagMaxPos`, with membership, cardinality (`n ^ (m - 1)` and `n ^ (m - 1) - 1`), row-splitting (`sum_rowIdxSet_eq_diag_add_offDiag`, `vecContract_eq_diag_add_offDiag`), bridges to `rowSum` and `offDiagRowAbsSum`, and order APIs.
- **Row-index characterizations**: `CubicTensor.isZTensor_iff_forall_offDiagRowIdxSet`, `CubicTensor.IsZTensor.offDiagMaxPos_eq_zero`, `CubicTensor.isDiagDominant_iff_sum_offDiagRowIdxSet`, `CubicTensor.isStrictlyDiagDominant_iff_sum_offDiagRowIdxSet`, `CubicTensor.sum_offDiagRowIdxSet_two`, `CubicTensor.isDiagDominant_two_iff`, `CubicTensor.isStrictlyDiagDominant_two_iff`, `CubicTensor.isBTensor_iff_rowIdxSet`, `CubicTensor.rowSum_sub_pow_mul_offDiagMaxPos`, `CubicTensor.isBTensor_iff_rowSum_gt_offDiagMaxPos`, `CubicTensor.isBTensor_iff_diag_sub_offDiagMaxPos_gt`, `CubicTensor.IsBTensor.diag_gt_offDiagMaxPos`, and `CubicTensor.IsZTensor.isBTensor_iff_rowSum_idxSet_pos`.
- **Double B-tensors and dichotomy (Li–Li 2015)**: `CubicTensor.IsDoubleBTensor`, `CubicTensor.IsBTensor.isDoubleBTensor`, `CubicTensor.IsDoubleBTensor.isBTensor_or_existsUnique_eq`.
- **Positive definiteness and P-tensor criteria**: `CubicTensor.IsDoubleBTensor.isPosDef_of_isSymmetric`, `CubicTensor.IsDoubleBTensor.isPTensor_of_isSymmetric`.
- **Separation witness**: `CubicTensor.doubleBNotBWitness` and `CubicTensor.exists_isDoubleBTensor_not_isBTensor`.

**Literature-linked results**

- *theorem, exact match* — Demonstrates that double B-tensors strictly generalize Song-Qi B-tensors while preserving positive definiteness in the symmetric even-order case. (2 declarations; Li & Li 2014)

**Sources**: [Li & Li 2014](https://doi.org/10.1016/j.laa.2014.10.027), *Double B-tensors and quasi-double B-tensors*; [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*


### Z-Eigenvalues and H-Eigenvalues of Real Cubic Tensors

`PaperLib.LinearAlgebra.StructuredTensor.Eigenvalue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/StructuredTensor/Eigenvalue.lean) · 116 public theorems · 13 definitions · 1,020 lines

Reusable Layer 3 spectral theory for symmetric real cubic tensors `A : CubicTensor m n ℝ` of even order `m ≥ 2`, following Qi (2005) and Lim (2005). Existence of extremal Z- and H-eigenpairs is proved via global minimization on the compact unit spheres `l2UnitSphere` and `lpUnitSphere` followed by unconstrained Fréchet differentiation of the homogeneous difference functionals `x ↦ A.homogForm x - lam * (x ⬝ᵥ x) ^ (m / 2)` and `x ↦ A.homogForm x - lam * ∑ i, x i ^ m`.

**Main declarations**

- `CubicTensor.powVec`: entrywise power `fun i ↦ x i ^ k` of a vector.
- `CubicTensor.l2UnitSphere`, `CubicTensor.lpUnitSphere`: real `ℓ₂` and `ℓₘ` unit spheres in `Fin n → ℝ`, with compactness, nonemptiness, and sharp norm comparison `CubicTensor.sum_sq_eq_dotProduct`, `CubicTensor.sum_pow_le_dotProduct_pow`.
- `CubicTensor.IsZEigenpair`, `CubicTensor.IsZEigenvalue`, `CubicTensor.zEigenvalueSet`, `CubicTensor.minZEigenvalue`: Z-eigenpairs, Z-spectrum, minimum Z-eigenvalue, and Qi's Z-spectral theorem (`exists_min_isZEigenpair`, `minZEigenvalue_eq_sInf_l2UnitSphere`, `minZEigenvalue_mem_zEigenvalueSet`, `minZEigenvalue_mul_dotProduct_pow_le`, `forall_ne_zero_homogForm_pos_iff_minZEigenvalue_pos`, `forall_homogForm_nonneg_iff_minZEigenvalue_nonneg`).
- `CubicTensor.IsHEigenpair`, `CubicTensor.IsHEigenvalue`, `CubicTensor.hEigenvalueSet`, `CubicTensor.minHEigenvalue`: H-eigenpairs, H-spectrum, minimum H-eigenvalue, and Qi's H-spectral theorem (`exists_min_isHEigenpair`, `minHEigenvalue_eq_sInf_lpUnitSphere`, `minHEigenvalue_mem_hEigenvalueSet`, `minHEigenvalue_mul_sum_pow_le`, `forall_ne_zero_homogForm_pos_iff_minHEigenvalue_pos`, `forall_homogForm_nonneg_iff_minHEigenvalue_nonneg`).
- `CubicTensor.minZEigenvalue_two_eq_minHEigenvalue`, `CubicTensor.minZEigenvalue_le_minHEigenvalue_of_nonneg`, `CubicTensor.minHEigenvalue_le_minZEigenvalue_of_nonpos`, `CubicTensor.minZEigenvalue_pos_iff_minHEigenvalue_pos`, `CubicTensor.hEigenvalueSet_identity`, `CubicTensor.minHEigenvalue_identity`: order-2 coincidence, sharp Z/H comparisons, and the H-spectrum of `identity`.
- `Fin 2` positive, negative, and Z/H separation witnesses on `diagonal ![1, 2]` and `identity 4 2` (`minZEigenvalue_identity_four_two`, `minHEigenvalue_identity_four_two`, `minZEigenvalue_lt_minHEigenvalue_identity_four_two`, `exists_isZEigenvalue_not_isHEigenvalue_four_two`).

**Literature-linked results**

- *theorem, close match* — Establishes existence and separation of Z-eigenvalues and H-eigenvalues for symmetric order-4 tensors. (1 declaration; Qi 2005; Qi, Chen & Chen 2018)

**Sources**: [Qi 2005](https://doi.org/10.1016/j.jsc.2005.05.007), *Eigenvalues of a real supersymmetric tensor*; [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Qi, Chen & Chen 2018](https://doi.org/10.1007/978-981-10-8058-6), *Tensor Eigenvalues and Their Applications*


### General Product, Rectangular Mode Products, and Slice Polynomials of Cubic Tensors

`PaperLib.LinearAlgebra.StructuredTensor.GeneralProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/StructuredTensor/GeneralProduct.lean) · 66 public theorems · 16 definitions · 1,208 lines

Algebraic theory of rectangular all-mode products, Shao's general product of cubic tensors (Shao 2013), homogeneous slice polynomials, tensor congruence, and permutation-matrix actions, building on `PaperLib.LinearAlgebra.StructuredTensor.Basic`.

**Main declarations**

- `PaperLib.CubicTensor.castOrder`, `PaperLib.CubicTensor.hetModeMatrixProd`, `PaperLib.CubicTensor.seqRectModeProd`, `PaperLib.CubicTensor.rectAllModeProd`, `PaperLib.CubicTensor.rectAllModeProd_eq_allModeMatrixProd`, `PaperLib.CubicTensor.rectAllModeProd_rectAllModeProd`, `PaperLib.CubicTensor.isSymmetric_rectAllModeProd`, `PaperLib.CubicTensor.rectAllModeProd_diagonal_apply`, `PaperLib.CubicTensor.seqRectModeProd_eq_rectAllModeProd`: order reindexing, heterogeneous single-mode matrix products, sequential rectangular mode folding, and rectangular all-mode products.
- `PaperLib.CubicTensor.genProd`, `PaperLib.CubicTensor.genProd_ofMatrix_ofMatrix`, `PaperLib.CubicTensor.ofMatrix_one`, `PaperLib.CubicTensor.genProd_identity_two`, `PaperLib.CubicTensor.identity_two_genProd`, `PaperLib.CubicTensor.diagonal_genProd_identity`, `PaperLib.CubicTensor.identity_genProd_identity`, `PaperLib.CubicTensor.genProd_assoc`: Shao's general tensor product, order-2 matrix multiplication coincidence, identity laws, and associativity.
- `PaperLib.CubicTensor.sliceHomogPoly`, `PaperLib.CubicTensor.isHomogeneous_sliceHomogPoly`, `PaperLib.CubicTensor.eval_sliceHomogPoly`, `PaperLib.CubicTensor.sliceHomogPoly_genProd`, `PaperLib.CubicTensor.vecContract_genProd`, `PaperLib.CubicTensor.sliceHomogPoly_castOrder`, `PaperLib.CubicTensor.sliceHomogPoly_diagonal`, `PaperLib.CubicTensor.sliceHomogPoly_identity`, `PaperLib.CubicTensor.coeff_sliceHomogPoly_two`: degree-`(m - 1)` homogeneous slice polynomials in `MvPolynomial (Fin n) R` and polynomial/contraction composition under `genProd`.
- `PaperLib.CubicTensor.allModeMatrixProd_eq_genProd`, `PaperLib.CubicTensor.IsCongruent`, `PaperLib.CubicTensor.IsPermCongruent`, `PaperLib.CubicTensor.isCongruent_iff_genProd`, `PaperLib.CubicTensor.allModeMatrixProd_permMatrix_apply`, `PaperLib.CubicTensor.allModeMatrixProd_identity_permMatrix`, `PaperLib.CubicTensor.permMatrix_genProd_identity_transpose`: factorization of `allModeMatrixProd` via `genProd`, invertible congruence and permutational congruence relations, and permutation invariance of the identity tensor.
- `PaperLib.CubicTensor.exists_genProd_ne_comm_two`, `PaperLib.CubicTensor.exists_order_three_genProd_two_ne`, `PaperLib.CubicTensor.exists_isPermCongruent_ne_two`: `Fin 2` non-commutativity and non-triviality witnesses over arbitrary nontrivial commutative semirings.

**Literature-linked results**

- *theorem, close match* — Establishes invertible congruence symmetry, permutation-matrix conjugation identities, and noncommutativity of Shao's general tensor product. (3 declarations; Shao 2013)

**Sources**: [Shao 2013](https://doi.org/10.1016/j.laa.2013.07.010), *A general product of tensors with applications*; [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*


### Symmetrization, Complex Eigenpairs, and Qi's Gershgorin Theorem

`PaperLib.LinearAlgebra.StructuredTensor.Gershgorin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/StructuredTensor/Gershgorin.lean) · 88 public theorems · 9 definitions · 896 lines

Reusable theory for real cubic tensors `CubicTensor m n ℝ` building on `StructuredTensor.Basic`, `StructuredTensor.Positivity`, `StructuredTensor.Dominance`, `StructuredTensor.Eigenvalue`, `StructuredTensor.CompletelyPositive`, and `StructuredTensor.MaxEigenvalue`: Z/H-spectral criteria for positive (semi)definiteness, canonical symmetrization and polarization uniqueness, maximal H-eigenvalues and H-spectral radius via negation duality, complex eigenpairs, and Qi's (2005) tensor Gershgorin circle theorem.

**Main declarations**

- Spectral characterizations of positive (semi)definiteness: `CubicTensor.isPosSemidef_iff_forall_homogForm_nonneg`, `CubicTensor.IsPosSemidef.add`, `CubicTensor.IsPosSemidef.smul`, `CubicTensor.isPosDef_iff_minHEigenvalue_pos`, `CubicTensor.isPosDef_iff_forall_isHEigenvalue_pos`, `CubicTensor.isPosSemidef_iff_forall_isHEigenvalue_nonneg`, `CubicTensor.isPosDef_iff_minZEigenvalue_pos`, `CubicTensor.isPosDef_iff_forall_isZEigenvalue_pos`, `CubicTensor.isPosSemidef_iff_forall_isZEigenvalue_nonneg`.
- Symmetrization and polarization uniqueness: `CubicTensor.symmetrize`, `CubicTensor.isSymmetric_symmetrize`, `CubicTensor.IsSymmetric.symmetrize_eq`, `CubicTensor.symmetrize_idem`, `CubicTensor.allModeMatrixProd_symmetrize`, `CubicTensor.homogForm_symmetrize`, `CubicTensor.isPosDef_symmetrize_iff`, `CubicTensor.isPosSemidef_symmetrize_iff`, `CubicTensor.symmetrize_two_toMatrix`, `CubicTensor.eq_zero_of_isSymmetric_of_forall_homogForm_zero`, `CubicTensor.eq_symmetrize_of_isSymmetric_of_forall_homogForm_eq`, `CubicTensor.existsUnique_isSymmetric_homogForm_eq`.
- Maximum H-eigenvalues, negation duality, and H-spectral radius: `CubicTensor.maxHEigenvalue`, `CubicTensor.hSpectralRadius`, `CubicTensor.minZEigenvalue_neg`, `CubicTensor.maxZEigenvalue_neg`, `CubicTensor.minHEigenvalue_neg`, `CubicTensor.maxHEigenvalue_neg`, `CubicTensor.maxZEigenvalue_mem_zEigenvalueSet`, `CubicTensor.maxHEigenvalue_mem_hEigenvalueSet`, `CubicTensor.homogForm_le_maxZEigenvalue_mul_dotProduct_pow`, `CubicTensor.homogForm_le_maxHEigenvalue_mul_sum_pow`, `CubicTensor.hSpectralRadius_eq_max`.
- Complex eigenpairs and Qi's Gershgorin theorem: `CubicTensor.toComplex_zero`, `CubicTensor.toComplex_add`, `CubicTensor.toComplex_neg`, `CubicTensor.toComplex_sub`, `CubicTensor.toComplex_smul`, `CubicTensor.IsSymmetric.toComplex`, `CubicTensor.vecContract_toComplex_ofReal`, `CubicTensor.homogForm_toComplex_ofReal`, `CubicTensor.IsComplexEigenpair`, `CubicTensor.IsComplexEigenvalue`, `CubicTensor.IsHEigenpair.isComplexEigenpair`, `CubicTensor.IsHEigenvalue.isComplexEigenvalue`, `CubicTensor.IsZEigenvalue.isEEigenvalue`, `CubicTensor.isEEigenpair_two_imp_isComplexEigenpair`, `CubicTensor.offDiagSliceSum`, `CubicTensor.exists_norm_sub_diag_le_offDiagSliceSum`, `CubicTensor.exists_abs_sub_diag_le_offDiagSliceSum`, `CubicTensor.abs_le_sum_abs_of_isHEigenvalue`, `CubicTensor.hSpectralRadius_le_sum_abs`.
- Diagonal H-spectrum and `Fin 2` witnesses: `CubicTensor.hEigenvalueSet_diagonal`, `CubicTensor.skewSymmWitness`, `CubicTensor.symmetrize_nonSymmWitness`, `CubicTensor.hSpectralRadius_diagonal_neg_three_two`, `CubicTensor.isComplexEigenpair_skewSymmWitness_I`.

**Literature-linked results**

- *theorem, exact match* — Proves Qi's spectral characterization of positive definiteness for even-order symmetric real tensors via strict positivity of all H-eigenvalues (or all Z-eigenvalues). (2 declarations; Qi 2005)

**Sources**: [Qi 2005](https://doi.org/10.1016/j.jsc.2005.05.007), *Eigenvalues of a real supersymmetric tensor*; [Qi, Chen & Chen 2018](https://doi.org/10.1007/978-981-10-8058-6), *Tensor Eigenvalues and Their Applications*; [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*


### Tensor Comparison Matrices, M-Tensors, H-Tensors, and Quasi-Strict Diagonal Dominance

`PaperLib.LinearAlgebra.StructuredTensor.HTensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/StructuredTensor/HTensor.lean) · 77 public theorems · 10 definitions · 1,251 lines

Reusable theory for comparison tensors, tail diagonal scaling (`T W`), $M$-tensors, nonsingular $M$-tensors, $H$-tensors, nonsingular $H$-tensors, and quasi-strictly diagonally dominant tensors on `CubicTensor m n R`, connecting `StructuredTensor`, `NonnegativeTensor`, `Matrix.HMatrix`, and `Complementarity.Tensor`.

**Main declarations**

- Contraction & TCP bridges: `CubicTensor.vecContract_eq_hypermatrixContract`, `CubicTensor.vecContract_eq_tensorMulVec`, `CubicTensor.homogForm_eq_eval`, `CubicTensor.homogForm_eq_tensorForm`, `CubicTensor.isPTensor_iff_complementarity`, `CubicTensor.isZTensor_iff_hypermatrix`, `CubicTensor.IsPTensor.nonempty_and_isCompact_tcpSolutionSet`.
- Comparison tensors, off-diagonal norm sums & norm diagonal dominance: `CubicTensor.comparisonTensor`, `CubicTensor.comparisonTensor_isZTensor`, `CubicTensor.comparisonTensor_toMatrix`, `CubicTensor.comparisonTensor_eq_self_of_isZTensor`, `CubicTensor.offDiagRowNormSum`, `CubicTensor.offDiagRowNormSum_eq_offDiagRowAbsSum`, `CubicTensor.IsNormDiagDominant`, `CubicTensor.IsNormStrictlyDiagDominant`.
- Tail scaling `T W` (Shao product with diagonal matrices): `CubicTensor.scaleTail`, `CubicTensor.scaleTail_eq_shaoProd`, `CubicTensor.scaleTail_two_toMatrix`, `CubicTensor.vecContract_scaleTail`, `CubicTensor.isZTensor_scaleTail`, `CubicTensor.isPTensor_scaleTail_iff`.
- M-tensors, H-tensors & Ding–Qi–Wei equivalence (`m ≥ 2`): `Hypermatrix.IsMTensor`, `Hypermatrix.IsNonsingularMTensor`, `CubicTensor.isMTensor_iff_exists_nonneg_s`, `CubicTensor.isNonsingularMTensor_iff_exists_pos_s`, `CubicTensor.IsHTensor`, `CubicTensor.IsNonsingularHTensor`, `CubicTensor.IsQuasiStrictlyDiagDominant`, `CubicTensor.isNonsingularHTensor_iff_isQuasiStrictlyDiagDominant`, `CubicTensor.isNonsingularHTensor_two_iff_isHMatrix`, `CubicTensor.IsNormStrictlyDiagDominant.isNonsingularHTensor`.
- Positivity & TCP solubility: `CubicTensor.IsNonsingularHTensor.isPTensor`, `CubicTensor.isNonsingularMTensor_isPTensor`, `CubicTensor.IsNonsingularHTensor.nonempty_and_isCompact_tcpSolutionSet`.
- Concrete separation & sharpness witnesses on `Fin 2`.

**Literature-linked results**

- *theorem, close match* — Proves nonemptiness and compactness of tensor complementarity solution sets for P-tensors and even-order positive-diagonal nonsingular H-tensors. (2 declarations; Song & Qi 2014; Qi & Luo 2017)

**Sources**: [Ding, Qi & Wei 2013](https://doi.org/10.1016/j.laa.2013.08.038), *M-tensors and nonsingular M-tensors*; [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Song & Qi 2014](https://doi.org/10.1007/s10957-014-0616-5), *Properties of Some Classes of Structured Tensors*


### Low-Dimensional Copositivity for $S_{3,2}$ and $S_{3,3}$ Cubic Tensors

`PaperLib.LinearAlgebra.StructuredTensor.LowDimCopositivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/StructuredTensor/LowDimCopositivity.lean) · 11 public theorems · 3 definitions · 701 lines

Reusable characterizations of copositivity and strict copositivity for low-dimensional symmetric cubic tensors, plus order-2 matrix bridges:

- `CubicTensor.isCopositive_ofMatrix_iff` and `CubicTensor.isStrictlyCopositive_ofMatrix_iff`: equivalence between matrix (strict) copositivity and order-2 cubic tensor (strict) copositivity.
- `CubicTensor.homogForm_three_two_eq` and `CubicTensor.homogForm_three_three_eq`: explicit polynomial expansions for symmetric tensors in $S_{3,2}$ and $S_{3,3}$.
- `CubicTensor.binaryCubicDisc`, `CubicTensor.isStrictlyCopositive_three_two_iff`, `CubicTensor.isCopositive_three_two_iff`, and `CubicTensor.isCopositive_three_two_iff_of_diag_pos`: the Schmidt–Heß and Qi–Song–Zhang analytic necessary and sufficient criteria for $S_{3,2}$, including exact diagonal-zero boundary branches in the non-strict case.
- `CubicTensor.s32BoundaryNonCoposWitness`: concrete $S_{3,2}$ boundary counterexample showing why the naive `a ≥ 0 ∧ d ≥ 0 ∧ ((b ≥ 0 ∧ c ≥ 0) ∨ Δ ≥ 0)` condition fails at diagonal zeros.

**Main declarations**

- `CubicTensor.isCopositive_ofMatrix_iff`, `CubicTensor.isStrictlyCopositive_ofMatrix_iff`.
- `CubicTensor.homogForm_three_two_eq`, `CubicTensor.homogForm_three_three_eq`, `CubicTensor.binaryCubicDisc`, `CubicTensor.binaryCubicDisc_def`, `CubicTensor.isStrictlyCopositive_three_two_iff`, `CubicTensor.isCopositive_three_two_iff`, `CubicTensor.isCopositive_three_two_iff_of_diag_pos`.
- `CubicTensor.s32BoundaryNonCoposWitness`, `CubicTensor.s32BoundaryNonCoposWitness_def`, `CubicTensor.isSymmetric_s32BoundaryNonCoposWitness`, `CubicTensor.s32BoundaryNonCoposWitness_properties`.

**Literature-linked results**

- *theorem, close match* — Establishes exact algebraic necessary and sufficient conditions for copositivity and strict copositivity of symmetric 2-dimensional order-3 cubic tensors. (2 declarations; Qi 2013; Song & Qi 2013)

**Sources**: [Qi 2013](https://doi.org/10.1016/j.laa.2013.03.015), *Symmetric nonnegative tensors and copositive tensors*; [Song & Qi 2013](https://doi.org/10.1080/03081087.2013.851198), *Necessary and sufficient conditions for copositive tensors*


### Complex E-Eigenvalues, All-Order Z-Eigenpairs, and Maximal Z-Eigenvalues

`PaperLib.LinearAlgebra.StructuredTensor.MaxEigenvalue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/StructuredTensor/MaxEigenvalue.lean) · 39 public theorems · 4 definitions · 547 lines

Extends `PaperLib.LinearAlgebra.StructuredTensor.Eigenvalue` with complex $E$-eigenpairs and $E$-eigenvalues, the maximal real $Z$-eigenvalue `CubicTensor.maxZEigenvalue`, Qi's variational existence and spectral-extremum theorems for symmetric real cubic tensors of arbitrary positive order `m ≥ 1` (covering both even and odd orders), and algebraic bounds on extremal $Z$-eigenvalues.

**Main declarations**

- `CubicTensor.toComplex`, `CubicTensor.IsEEigenpair`, `CubicTensor.IsEEigenvalue`, `CubicTensor.isEEigenpair_ofReal_iff`, `CubicTensor.IsZEigenpair.isEEigenpair`, `CubicTensor.IsZEigenvalue.isEEigenvalue_ofReal`: complex embedding, complex $E$-eigenpairs, and their exact restriction to real $Z$-eigenpairs.
- `CubicTensor.maxZEigenvalue`, `CubicTensor.le_maxZEigenvalue_of_isZEigenvalue`: supremum of the real $Z$-spectrum.
- `CubicTensor.isZEigenpair_of_isMinOn_l2UnitSphere_pos`, `CubicTensor.isZEigenpair_of_isMaxOn_l2UnitSphere_pos`, `CubicTensor.exists_min_isZEigenpair_pos`, `CubicTensor.exists_max_isZEigenpair_pos`, `CubicTensor.zEigenvalueSet_nonempty_pos`, `CubicTensor.minZEigenvalue_eq_sInf_l2UnitSphere_pos`, `CubicTensor.maxZEigenvalue_eq_sSup_l2UnitSphere_pos`, `CubicTensor.isLeast_homogForm_l2UnitSphere_minZEigenvalue`, `CubicTensor.isGreatest_homogForm_l2UnitSphere_maxZEigenvalue`, `CubicTensor.minZEigenvalue_mem_zEigenvalueSet_pos`, `CubicTensor.maxZEigenvalue_mem_zEigenvalueSet_pos`, `CubicTensor.minZEigenvalue_le_homogForm_of_mem_l2UnitSphere_pos`, `CubicTensor.homogForm_le_maxZEigenvalue_of_mem_l2UnitSphere_pos`, `CubicTensor.minZEigenvalue_le_maxZEigenvalue_pos`: all-order (`1 ≤ m`, `0 < n`) existence and variational characterization of extremal $Z$-eigenvalues for symmetric tensors.
- `CubicTensor.IsSymmetric.maxZEigenvalue_neg`, `CubicTensor.IsSymmetric.minZEigenvalue_neg`, `CubicTensor.IsSymmetric.maxZEigenvalue_add_le`, `CubicTensor.IsSymmetric.le_minZEigenvalue_add`, `CubicTensor.IsSymmetric.maxZEigenvalue_smul_nonneg`: algebraic laws for extremal $Z$-eigenvalues.
- `CubicTensor.isZEigenpair_diagonal_three_two_e1`, `CubicTensor.maxZEigenvalue_diagonal_three_two`, `CubicTensor.minZEigenvalue_diagonal_three_two`, `CubicTensor.isEEigenpair_complex_symm_witness`: odd-order (`m = 3`) and complex $E$-eigenpair witnesses on `Fin 2`.

**Literature-linked results**

- *theorem, close match* — Establishes Weyl-type subadditivity and superadditivity inequalities for maximal and minimal Z-eigenvalues of symmetric real tensors. (2 declarations; Qi 2005; Qi & Luo 2017)

**Sources**: [Qi 2005](https://doi.org/10.1016/j.jsc.2005.05.007), *Eigenvalues of a real supersymmetric tensor*; [Qi, Chen & Chen 2018](https://doi.org/10.1007/978-981-10-8058-6), *Tensor Eigenvalues and Their Applications*; [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*


### Nekrasov Matrices, Nekrasov Tensors, and Nekrasov Z-Tensors

`PaperLib.LinearAlgebra.StructuredTensor.Nekrasov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/StructuredTensor/Nekrasov.lean) · 64 public theorems · 11 definitions · 1,100 lines

Reusable theory for Nekrasov matrices (`Matrix.IsNekrasovMatrix`), Nekrasov Z-matrices (`Matrix.IsNekrasovZMatrix`), Nekrasov tensors (`CubicTensor.IsNekrasovTensor`), Nekrasov Z-tensors (`CubicTensor.IsNekrasovZTensor`), the explicit diagonal scaling transformation `T W` to weak diagonal dominance, and the rowwise Z-nonnegative decomposition `T = B⁺ + C`.

**Main declarations**

- Matrix Nekrasov theory: `Matrix.nekrasovLambda`, `Matrix.IsNekrasovMatrix`, `Matrix.IsNekrasovZMatrix`, `Matrix.IsNekrasovMatrix.isHMatrix`, `Matrix.IsNekrasovZMatrix.isNonsingularMMatrix`.
- Tensor Nekrasov functionals and classes: `CubicTensor.nekrasovLambda`, `CubicTensor.nekrasovLambda_apply`, `CubicTensor.nekrasovLambda_zero`, `CubicTensor.nekrasovLambda_nonneg`, `CubicTensor.IsNekrasovTensor`, `CubicTensor.IsNekrasovZTensor`, `CubicTensor.IsNormStrictlyDiagDominant.isNekrasovTensor`, `CubicTensor.isNekrasovTensor_two_iff_isNekrasovMatrix`, `CubicTensor.isNekrasovZTensor_two_iff_isNekrasovZMatrix`.
- Zhang–Bu (2018) and Deb–Das (2022) main theorems: `CubicTensor.IsNekrasovTensor.isNonsingularHTensor`, `CubicTensor.IsNekrasovTensor.isPTensor_of_even_pos_diag`, `CubicTensor.IsNekrasovZTensor.isPTensor`, `CubicTensor.IsNekrasovZTensor.nonempty_and_isCompact_tcpSolutionSet`, `CubicTensor.nekrasovDiagScale`, `CubicTensor.IsNekrasovTensor.isDiagDominant_scaleTail_nekrasovDiagScale`, `CubicTensor.IsNekrasovZTensor.isZTensor_scaleTail_nekrasovDiagScale`.
- Rowwise `B⁺ + C` decomposition (`bPlus`, `cNonneg`): `CubicTensor.rowMaxOffDiag`, `CubicTensor.bPlus`, `CubicTensor.cNonneg`, `CubicTensor.bPlus_add_cNonneg`, `CubicTensor.isZTensor_bPlus`, `CubicTensor.isNonneg_cNonneg`, `CubicTensor.IsZTensor.bPlus_eq_self`, `CubicTensor.IsZTensor.cNonneg_eq_zero`, `CubicTensor.IsNekrasovTensor.bPlus_isNekrasovZTensor`.
- Concrete non-vacuity and separation witnesses on `Fin 2`.

**Literature-linked results**

- *theorem, close match* — Proves that every Nekrasov matrix is a nonsingular H-matrix and every Nekrasov Z-matrix is a nonsingular M-matrix. (2 declarations; Varga 1976; Berman & Plemmons 1994; Fiedler & Pták 1966)

**Sources**: [Varga 1976](https://doi.org/10.1016/0024-3795(76)90037-9), *On recurring theorems on diagonal dominance*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Fiedler & Pták 1966](https://doi.org/10.1007/bf02166034), *Some generalizations of positive definiteness and monotonicity*


### Positivity, Copositivity, Diagonalizability, and Qi Sphere Criteria for Cubic Tensors

`PaperLib.LinearAlgebra.StructuredTensor.Positivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/StructuredTensor/Positivity.lean) · 114 public theorems · 9 definitions · 923 lines

Reusable positivity theory for real cubic tensors `CubicTensor m n ℝ` building on `StructuredTensor.Basic`, `Matrix.PMatrix`, and `Matrix.PosDef`.

**Main declarations**

- Predicates & obstructions: `CubicTensor.IsPosDef`, `CubicTensor.IsCopositive`, `CubicTensor.IsStrictlyCopositive`, `CubicTensor.IsPTensor`, `CubicTensor.IsDiagonalizable` (`_def` / `@[simp, grind =]` `_iff` APIs), `not_forall_nonneg_homogForm_pos`, `not_isPosDef_of_odd`.
- Hierarchy, closure, diagonal criteria & order-2 bridges: `IsPosDef.isStrictlyCopositive`, `IsStrictlyCopositive.isCopositive`, `IsPosDef.isCopositive`, `IsPosDef.isPTensor`, `IsDiagonalizable.isSymmetric`, `isPTensor_two_iff_isPMatrix`, `isPosDef_ofMatrix_of_posDef`, `isPosDef_two_iff_forall_dotProduct_mulVec_pos`, `IsSymmetric.isPosDef_two_iff_posDef_toMatrix`, `isPosDef_diagonal_iff`, `isCopositive_diagonal_iff`, `isStrictlyCopositive_diagonal_iff`, `isPTensor_diagonal_iff`, `isDiagonal_isDiagonalizable`.
- Congruence, monotonicity & Hessian positivity: `isPosDef_allModeMatrixProd_iff`, `isPosDef_allModeMatrixProd_diagonal_iff`, `IsDiagonalizable.dotProduct_sub_vecContract_sub_pos`, `IsDiagonalizable.vecContract_injective`, `posSemidef_matContract_allModeMatrixProd_diagonal`, `IsDiagonalizable.posSemidef_matContract`, `posDef_matContract_allModeMatrixProd_diagonal_two`, `posDef_matContract_allModeMatrixProd_diagonal_iff`, `not_posDef_matContract_identity_four`.
- Qi's $\ell_m$-sphere criteria (without symmetry): `lpNonnegSphere`, `isCompact_lpNonnegSphere`, `nonempty_lpNonnegSphere`, `exists_isMinOn_lpNonnegSphere`, `isCopositive_iff_forall_lpNonnegSphere_nonneg`, `isStrictlyCopositive_iff_forall_lpNonnegSphere_pos`, `isCopositive_iff_sInf_lpNonnegSphere_nonneg`, `isStrictlyCopositive_iff_sInf_lpNonnegSphere_pos`, `exists_pos_mul_sum_pow_le_homogForm`.
- Concrete `Fin 2` witnesses: `strictlyCoposWitness`, `coposNonStrictWitness`, `pTensorNonCoposWitness`, and positive/negative `exists_*` separation theorems.

**Sources**: [Qi 2005](https://doi.org/10.1016/j.jsc.2005.05.007), *Eigenvalues of a real supersymmetric tensor*; [Qi 2013](https://doi.org/10.1016/j.laa.2013.03.015), *Symmetric nonnegative tensors and copositive tensors*; [Song & Qi 2014](https://doi.org/10.1007/s10957-014-0616-5), *Properties of Some Classes of Structured Tensors*


### Positive Semidefinite Congruence, Subtensor Transforms, and Quartic Criteria

`PaperLib.LinearAlgebra.StructuredTensor.Quartic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/StructuredTensor/Quartic.lean) · 72 public theorems · 17 definitions · 926 lines

Reusable positivity theory for positive semidefinite real cubic tensors `CubicTensor m n ℝ` (building on `PaperLib.LinearAlgebra.StructuredTensor.Dominance`), covering matrix congruence preservation, coordinate subtensors, reindexings, and sign-flip transforms, order-`4` symmetric expansions in dimensions `2` and `3`, and exact quartic positive (semi)definiteness criteria in dimension `2` and at zero diagonal entries.

**Main declarations**

- Matrix and congruence positivity: `CubicTensor.isPosSemidef_ofMatrix_of_posSemidef`, `CubicTensor.IsPosSemidef.allModeMatrixProd`, `CubicTensor.isPosSemidef_allModeMatrixProd_iff`.
- Subtensors, permutations, and sign flips: `CubicTensor.subtensor`, `CubicTensor.subtensor₂`, `CubicTensor.reindex`, `CubicTensor.signFlip` (with `_def`, `_apply`, `IsSymmetric.*`, `homogForm_*`, `IsPosSemidef.*`, and `IsPosDef.*` APIs).
- Order-`4` expansions & general criteria: `CubicTensor.homogForm_four_two`, `CubicTensor.homogForm_four_three`, `CubicTensor.isPosDef_iff_eq_zero_of_homogForm_eq_zero_and_exists_pos`, `CubicTensor.IsSymmetric.eq_zero_and_nonneg_of_diag_eq_zero_of_isPosSemidef`.
- Order-`4`, dimension-`2` criterion: `CubicTensor.IsSymmetric.isPosSemidef_four_two_iff_isNonnegRealPoly`, `CubicTensor.IsSymmetric.isPosDef_four_two_iff_isPosRealPoly`, `CubicTensor.isPosSemidef_four_two_iff`, `CubicTensor.isPosDef_four_two_iff`, `CubicTensor.isPosSemidef_four_two_iff_of_abs_le_one`, `CubicTensor.isPosDef_four_two_iff_of_abs_le_one`.
- Concrete `CubicTensor 4 2 ℝ` and sharpness witnesses: `CubicTensor.symmQuarticTwo`, `CubicTensor.psdNotPdQuarticWitness`, `CubicTensor.pdDiscZeroQuarticWitness`, `CubicTensor.zeroDiagQuarticWitness`, `CubicTensor.zeroDiagNonPsdWitness`, and sharpness theorems for symmetry separation, dimension `0`, and odd order.

**Literature-linked results**

- *theorem, close match* — Proves invertible all-mode congruence invariance of positive semidefiniteness and constructs explicit binary quartic PSD/PD separation witnesses. (2 declarations; Qi 2005; Qi & Luo 2017)

**Sources**: [Qi 2005](https://doi.org/10.1016/j.jsc.2005.05.007), *Eigenvalues of a real supersymmetric tensor*; [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*


### Symmetric Rank-One Powers, Frame Tensors, and Robust Eigenvectors

`PaperLib.LinearAlgebra.StructuredTensor.RobustEigenvector` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/StructuredTensor/RobustEigenvector.lean) · 31 public theorems · 5 definitions · 764 lines

Flags: states conjecture(s)

This module develops the contraction calculus of symmetric rank-one outer powers `CubicTensor.rankOnePow` ($w^{\circ m}$) and frame-generated symmetric tensors `CubicTensor.frameTensor` ($\sum_j w_j^{\circ m}$), formalizes the normalized higher-order power iteration `CubicTensor.powerStep` and robust eigenvectors `CubicTensor.IsRobustEigenvector` following Müller, Robeva, and Usevich (*SIAM J. Matrix Anal. Appl.* 43(4), 2022, 1784–1808), establishes unconditional positive and sharpness theorems (robustness of standard basis vectors for `identity m n` when `m ≥ 3`, and isotropy / absence of robust eigenvectors for the order-`4` regular simplex tensor in `ℝ²`), and states the open regular simplex robust eigenvector conjecture `CubicTensor.RegularSimplexRobustEigenvectorConjecture`.

**Main declarations**

- `CubicTensor.rankOnePow`, `CubicTensor.isSymmetric_rankOnePow`, `CubicTensor.homogForm_rankOnePow`, `CubicTensor.vecContract_rankOnePow`, `CubicTensor.matContract_rankOnePow`: symmetric rank-one outer power $w^{\circ m}$ and its closed-form homogeneous form, vector contraction, and matrix contraction.
- `CubicTensor.frameTensor`, `CubicTensor.isSymmetric_frameTensor`, `CubicTensor.homogForm_frameTensor`, `CubicTensor.vecContract_frameTensor`, `CubicTensor.matContract_frameTensor`: symmetric tensor $\sum_{j \in \iota} w_j^{\circ m}$ generated by the columns of a matrix `W`.
- `CubicTensor.powerStep`, `CubicTensor.IsRobustEigenvector`, `CubicTensor.isRobustEigenvector_neg_iff`: normalized higher-order power map, robust eigenvectors, and projective negation invariance.
- `CubicTensor.isRobustEigenvector_identity_single`: every standard basis vector `Pi.single i 1` is a robust eigenvector of `identity m n` for `m ≥ 3`.
- `CubicTensor.homogForm_frameTensor_three_four`, `CubicTensor.vecContract_frameTensor_three_four`, `CubicTensor.not_isRobustEigenvector_frameTensor_three_four`: isotropy and absence of robust eigenvectors for the `(n, m) = (3, 4)` regular simplex tensor.
- `CubicTensor.RegularSimplexRobustEigenvectorConjecture`, `CubicTensor.isRobustEigenvector_frameCol_of_conjecture`, `CubicTensor.setOf_isRobustEigenvector_eq_of_conjecture`: the open regular simplex robust eigenvector conjecture of Müller, Robeva, and Usevich (2022) and conditional corollaries.

**Literature-linked results**

- *conjecture, broader than source* — Formalizes the open regular-simplex robust eigenvector conjecture asserting that for n, m >= 3 with (n, m) != (3, 4), the robust eigenvectors of an order-m regular-simplex ETF tensor are precisely its signed frame vectors. (1 declaration; Anandkumar, Ge, Hsu et al. 2014; Qi, Chen & Chen 2018)

**Sources**: [Anandkumar, Ge, Hsu et al. 2014](https://doi.org/10.5555/2627435.2697055), *Tensor decompositions for learning latent variable models*; [Comon, Golub, Lim & Mourrain 2008](https://doi.org/10.1137/060661569), *Symmetric Tensors and Symmetric Tensor Rank*; [Qi, Chen & Chen 2018](https://doi.org/10.1007/978-981-10-8058-6), *Tensor Eigenvalues and Their Applications*


### Traceless Cubic Tensors and Irreducible Rank-2 and Rank-3 Trace Decompositions

`PaperLib.LinearAlgebra.StructuredTensor.SymmetricTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/StructuredTensor/SymmetricTrace.lean) · 50 public theorems · 15 definitions · 1,036 lines

Theory of completely traceless cubic tensors `CubicTensor.IsTraceless`, the entrywise Frobenius inner product `CubicTensor.frobInner`, and the orthogonal $O(d)$-equivariant irreducible trace decompositions of symmetric tensors of orders `2` and `3` over a field `K`, built on `PaperLib.LinearAlgebra.StructuredTensor.Basic`.

**Main declarations**

- `CubicTensor.IsTraceless`, `CubicTensor.isTraceless_def`, `CubicTensor.isTraceless_iff`, `CubicTensor.isTraceless_zero`, `CubicTensor.IsTraceless.add`, `CubicTensor.IsTraceless.smul`, `CubicTensor.IsTraceless.neg`, `CubicTensor.IsTraceless.sub`, `CubicTensor.IsSymmetric.isTraceless_iff_contract_zero_one`, `CubicTensor.IsTraceless.allModeMatrixProd`: completely traceless cubic tensors, linear closure, reduction to the `(0, 1)` contraction for symmetric tensors, and $O(d)$-invariance.
- `CubicTensor.frobInner`, `CubicTensor.frobInner_def`, `CubicTensor.frobInner_comm`, `CubicTensor.frobInner_add_left`, `CubicTensor.frobInner_add_right`, `CubicTensor.frobInner_smul_left`, `CubicTensor.frobInner_smul_right`, `CubicTensor.frobInner_zero_left`, `CubicTensor.frobInner_zero_right`: entrywise Frobenius inner product and bilinearity laws.
- `CubicTensor.traceVal2`, `CubicTensor.tracePart2`, `CubicTensor.tracelessPart2`, `CubicTensor.decomp2_eq`, `CubicTensor.isSymmetric_tracePart2`, `CubicTensor.IsSymmetric.tracelessPart2`, `CubicTensor.isTraceless_tracelessPart2`, `CubicTensor.frobInner_tracelessPart2_tracePart2`, `CubicTensor.traceVal2_allModeMatrixProd`, `CubicTensor.tracePart2_allModeMatrixProd`, `CubicTensor.tracelessPart2_allModeMatrixProd`: rank-2 irreducible trace decomposition.
- `CubicTensor.traceVec3`, `CubicTensor.tracePart3`, `CubicTensor.tracelessPart3`, `CubicTensor.decomp3_eq`, `CubicTensor.isSymmetric_tracePart3`, `CubicTensor.IsSymmetric.tracelessPart3`, `CubicTensor.IsSymmetric.isTraceless_tracelessPart3`, `CubicTensor.IsSymmetric.frobInner_tracelessPart3_tracePart3`, `CubicTensor.traceVec3_allModeMatrixProd`, `CubicTensor.tracePart3_allModeMatrixProd`, `CubicTensor.tracelessPart3_allModeMatrixProd`: rank-3 irreducible trace decomposition.
- `CubicTensor.symmTraceWitness2`, `CubicTensor.symmTraceWitness2_def`, `CubicTensor.symmTraceWitness2_decomp`, `CubicTensor.symmTraceWitness3`, `CubicTensor.symmTraceWitness3_def`, `CubicTensor.symmTraceWitness3_decomp`: dimension-2 non-degenerate rank-2 and rank-3 symmetric trace decomposition witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves orthogonal O(d)-equivariance of the irreducible trace and traceless components of order-3 symmetric tensors. (2 declarations; Spencer 1970; Fulton & Harris 2004)

**Sources**: [Spencer 1970](https://doi.org/10.1016/0020-7225(70)90024-8), *A note on the decomposition of tensors into traceless symmetric tensors*; [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*


### Irreducible Rank-4 Symmetric Tensor Trace Decomposition

`PaperLib.LinearAlgebra.StructuredTensor.SymmetricTraceRank4` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/StructuredTensor/SymmetricTraceRank4.lean) · 29 public theorems · 9 definitions · 1,316 lines

Orthogonal $O(d)$-equivariant irreducible trace decomposition of rank-4 symmetric cubic tensors over a field `K` into completely traceless, deviatoric-trace, and isotropic-trace components, built on `PaperLib.LinearAlgebra.StructuredTensor.SymmetricTrace`.

**Main declarations**

- `CubicTensor.doubleTrace4`, `CubicTensor.doubleTrace4_def`, `CubicTensor.doubleTrace4_apply`, `CubicTensor.traceMat4`, `CubicTensor.traceMat4_def`, `CubicTensor.traceMat4_apply`, `CubicTensor.isTraceless_traceMat4`, `CubicTensor.IsSymmetric.traceMat4`, `CubicTensor.IsSymmetric.isTraceless_traceMat4`: double scalar trace and deviatoric rank-2 trace matrix of a rank-4 cubic tensor.
- `CubicTensor.devTracePart4`, `CubicTensor.devTracePart4_def`, `CubicTensor.devTracePart4_apply`, `CubicTensor.isoTracePart4`, `CubicTensor.isoTracePart4_def`, `CubicTensor.isoTracePart4_apply`, `CubicTensor.tracelessPart4`, `CubicTensor.tracelessPart4_def`, `CubicTensor.tracelessPart4_apply`: the three irreducible rank-4 trace components.
- `CubicTensor.decomp4_eq`, `CubicTensor.isSymmetric_isoTracePart4`, `CubicTensor.IsSymmetric.isSymmetric_devTracePart4`, `CubicTensor.IsSymmetric.tracelessPart4`, `CubicTensor.IsSymmetric.isTraceless_tracelessPart4`: rank-4 decomposition identity, index symmetry, and complete tracelessness.
- `CubicTensor.IsSymmetric.frobInner_tracelessPart4_devTracePart4`, `CubicTensor.IsSymmetric.frobInner_tracelessPart4_isoTracePart4`, `CubicTensor.frobInner_devTracePart4_isoTracePart4`: pairwise Frobenius orthogonality of the three rank-4 irreducible components.
- `CubicTensor.doubleTrace4_allModeMatrixProd`, `CubicTensor.traceMat4_allModeMatrixProd`, `CubicTensor.devTracePart4_allModeMatrixProd`, `CubicTensor.isoTracePart4_allModeMatrixProd`, `CubicTensor.tracelessPart4_allModeMatrixProd`: $O(d)$-equivariance under orthogonal mode actions `Q * Qᵀ = 1`.
- `CubicTensor.symmTraceWitness4`, `CubicTensor.symmTraceWitness4_def`, `CubicTensor.symmTraceWitness4_apply`, `CubicTensor.symmTraceWitness4_decomp`: dimension-2 non-degenerate rank-4 symmetric trace decomposition witness.

**Literature-linked results**

- *theorem, exact match* — Proves O(d)-equivariance of the three irreducible trace-decomposition components of rank-4 symmetric tensors. (3 declarations; Spencer 1970; Fulton & Harris 2004)

**Sources**: [Spencer 1970](https://doi.org/10.1016/0020-7225(70)90024-8), *A note on the decomposition of tensors into traceless symmetric tensors*; [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*


