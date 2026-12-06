# Semi Tensor Product

Area `PaperLib.LinearAlgebra.SemiTensorProduct` of DeepMind's PaperLib: 10 modules, 664 public theorems, 105 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlternatingLS` | 68 | Real Segre Cone Closedness, Alternating Least Squares, and Greedy Rank-One Deflation |
| `Basic` | 68 | Lexicographic Kronecker Product, Left Semi-Tensor Product, and Swap Matrices |
| `DimensionKeeping` | 41 | Dimension-Keeping Semi-Tensor Product and Cross-Dimensional Projections |
| `HeadIndexMDA` | 94 | Kronecker Vector/Matrix Decomposability, Head Index, MDA, and Shuffle Permutation |
| `HyperContract` | 55 | Multi-Mode Hypermatrix Contractions and Onto-Contraction STP |
| `LexUnfolding` | 106 | Row-Major Multi-Index Calculus, Matricizations, and Covariant Kronecker Permutations |
| `LogicalMatrix` | 44 | Logical Matrices, Entrywise Order, and Algebraic State-Space Representation |
| `LogicalMatrixExt` | 64 | Logical Matrices, Structure Matrices, and Lexicographic Khatri–Rao Extraction |
| `MultilinearSTP` | 38 | Multilinear Semi-Tensor Product Realizations and Mixed Tensors |
| `VectorAction` | 86 | Semi-Tensor Vector Actions, Cross-Dimensional Vector Space, and Matrix Stacking |

### Real Segre Cone Closedness, Alternating Least Squares, and Greedy Rank-One Deflation

`PaperLib.LinearAlgebra.SemiTensorProduct.AlternatingLS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SemiTensorProduct/AlternatingLS.lean) · 68 public theorems · 10 definitions · 955 lines

Flags: 1 formalization caveat

Real analytical and optimization layer for best rank-one tensor approximation (NKP), stepwise vector approximation (SVA / ALS), and greedy rank-one deflation inside `namespace Matrix`, reusing `Matrix.outerProd`, `Matrix.modeContract`, `Matrix.frobeniusInner`, `Matrix.frobeniusNorm`, `Matrix.lexVecEquiv`, and `Matrix.iteratedSemiTensorVec`.

**Main declarations**

- `Matrix.isClosed_range_outerProd_real`, `Matrix.isClosed_range_iteratedSemiTensorVec_real`, `Matrix.exists_best_outerProd_approx`, `Matrix.exists_best_iteratedSemiTensorVec_approx`: closedness of the real Segre cone and unconditional existence of best rank-one approximations.
- `Matrix.modeOtherSqNorm`, `Matrix.modeDesignMatrix`, `Matrix.svaResidualSq`, `Matrix.svaModeUpdate`, `Matrix.svaPartialSweep`, `Matrix.svaSweep`, `Matrix.svaIter`, `Matrix.normal_eq_iff_isModeMinimizer`, `Matrix.tendsto_svaResidualSq_svaIter`, `Matrix.tendsto_frobeniusNorm_svaIter_sub_zero`: exact modewise least-squares normal equations and unconditional convergence of cyclic SVA / ALS.
- `Matrix.bestOuterProdFactor`, `Matrix.greedyResidual`, `Matrix.greedyFactor`, `Matrix.sq_frobeniusNorm_greedyResidual_le`, `Matrix.tendsto_frobeniusNorm_greedyResidual_zero`: greedy rank-one deflation with geometric squared-norm decay and convergence to zero.
- tex`, Section `\label{sec:la-stp}`, Subsection `\label{subsec:la-stp-alternating-ls}` (Daizhan Cheng, *A Numerical Solution to KPD*, `arXiv:2603.14612`):
- `\label{thm:la-stp-segre-closed}`: `isClosed_range_outerProd_real`, `isClosed_range_iteratedSemiTensorVec_real`, `exists_best_outerProd_approx`, `exists_best_iteratedSemiTensorVec_approx`, `exists_best_iteratedSemiTensorVec_sqrt_approx`.
- `\label{def:la-stp-sva}`: `modeOtherSqNorm`, `modeDesignMatrix`, `svaResidualSq`, `svaModeUpdate`, `svaPartialSweep`, `svaSweep`, `svaIter`.
- `\label{prop:la-stp-mode-opt}`: `modeDesignMatrix_mulVec_eq`, `modeDesignMatrix_mulVec_self`, `transpose_modeDesignMatrix_mul_self`, `transpose_modeDesignMatrix_mulVec_eq_modeContract`, `svaResidualSq_eq_sq_frobeniusNorm`, `svaResidualSq_update_eq`, `svaResidualSq_update_eq_add_sqNorm`, `svaResidualSq_sub_svaModeUpdate`, `svaResidualSq_svaModeUpdate_le`, `svaResidualSq_svaModeUpdate_le_update`, `normal_eq_iff_isModeMinimizer`, `svaModeUpdate_eq_self_iff`, `isModeMinimizer_iff_eq_svaModeUpdate_of_ne_zero`.
- `\label{thm:la-stp-sva-convergence}`: `svaResidualSq_sub_svaSweep`, `svaResidualSq_svaSweep_le`, `sqNorm_svaSweep_sub_le`, `antitone_svaResidualSq_svaIter`, `tendsto_svaResidualSq_svaIter`, `tendsto_sqNorm_svaIter_sub_zero`, `tendsto_frobeniusNorm_svaIter_sub_zero`, `exists_svaIter_step_frobeniusNorm_lt`.
- `\label{thm:la-stp-greedy-deflation}`: `frobeniusInner_sub_best_outerProd_eq_zero`, `sq_frobeniusNorm_sub_best_outerProd`, `sq_frobeniusNorm_sub_best_outerProd_le`, `bestOuterProdFactor`, `greedyResidual`, `greedyFactor`, `greedyResidual_eq_sub_sum`, `frobeniusInner_greedyResidual_succ`, `sq_frobeniusNorm_greedyResidual_succ`, `sq_frobeniusNorm_greedyResidual_le`, `tendsto_frobeniusNorm_greedyResidual_zero`, `exists_greedyResidual_frobeniusNorm_lt`.
- `\label{rem:la-stp-als-witnesses}`: `exists_svaSweep_exact_rank_one_fin_two`, `exists_svaSweep_strict_descent_rank_two_fin_two`, `exists_svaSweep_fixed_saddle_fin_two`, `exists_zero_dim_not_orthog_best_outerProd`.

**Sources**: [De Lathauwer, De Moor & Vandewalle 2000](https://doi.org/10.1137/s0895479898346995), *On the Best Rank-1 and Rank-(R₁, R₂, ..., R_N) Approximation of Higher-Order Tensors*; [Kolda & Bader 2009](https://doi.org/10.1137/07070111x), *Tensor Decompositions and Applications*; [Van Loan & Pitsianis 1993](https://doi.org/10.1007/978-94-015-8196-7_17), *Approximation with Kronecker Products*; [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*


### Lexicographic Kronecker Product, Left Semi-Tensor Product, and Swap Matrices

`PaperLib.LinearAlgebra.SemiTensorProduct.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SemiTensorProduct/Basic.lean) · 68 public theorems · 5 definitions · 810 lines

Algebraic complements for `PaperLib.Matrix.kroneckerReindex` (from `PaperLib.LinearAlgebra.Matrix.ShiftMatrix.Kronecker`) and `Matrix.vecKronecker` (from `TensorProduct.OuterProduct`), left semi-tensor product (STP) of matrices over semirings and commutative rings, vector pseudo-commutativity, and Cheng swap matrices bridged directly to `Matrix.kronecker` and `Matrix.kroneckerComm`.

**Main declarations**

- Complements for `PaperLib.Matrix.kroneckerReindex` and `Matrix.vecKronecker`: `Matrix.kroneckerReindex_assoc`, `Matrix.kroneckerReindex_one_mul`, `Matrix.mul_kroneckerReindex_one`, `Matrix.kroneckerReindex_mulVec_vecKronecker`, `Matrix.vecKronecker_vecMul_kroneckerReindex`, `Matrix.det_kroneckerReindex`, `Matrix.isUnit_kroneckerReindex`, `Matrix.kroneckerReindex_inv`.
- `Matrix.semiTensor`: left semi-tensor product `A ⋉ B`, reductions, associativity, and inverses.
- `Matrix.stpColMat`, `Matrix.stpRowMat`: vector embeddings, pseudo-commutativity, and vector STP.
- `Matrix.stpSwapMatrix`, `Matrix.stpSwapMatrixSq`: rectangular and square Cheng swap matrices.
- Concrete `Fin 2` / `Fin 3` non-vacuity and sharpness witnesses.

**Sources**: [Cheng 2001](https://doi.org/10.1007/bf02714570), *Semi-tensor product of matrices and its application to Morgen's problem*; [Cheng, Qi & Xue 2007](https://doi.org/10.1007/s11424-007-9027-0), *A Survey on Semi-Tensor Product of Matrices*; [Cheng, Qi & Zhao 2011](https://doi.org/10.1142/8323), *An Introduction to Semi-Tensor Product of Matrices and Its Applications*; [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*


### Dimension-Keeping Semi-Tensor Product and Cross-Dimensional Projections

`PaperLib.LinearAlgebra.SemiTensorProduct.DimensionKeeping` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SemiTensorProduct/DimensionKeeping.lean) · 41 public theorems · 6 definitions · 700 lines

This module develops Cheng's dimension-keeping semi-tensor product (DK-STP) on fixed-size matrix spaces `Matrix (Fin m) (Fin n) R` and cross-dimensional projection matrices `\Pi^n_m` inside `namespace Matrix`.

**Main declarations**

- `Matrix.dkOnesCol`, `Matrix.dkOnesRow`, `Matrix.transpose_dkOnesCol`, `Matrix.transpose_dkOnesRow`: all-ones column and row matrices `1_k` and `1_kᵀ`.
- `Matrix.dkBridge`, `Matrix.dkBridge_apply`, `Matrix.dkBridge_self`, `Matrix.transpose_dkBridge`, `Matrix.dkBridge_div_left`, `Matrix.dkBridge_div_right`, `Matrix.dkBridge_mulVec_kroneckerReindex_onesCol`: canonical `n × p` bridge matrix and identities.
- `Matrix.crossDimProj`, `Matrix.crossDimProj_eq_dkBridge`, `Matrix.crossDimProj_self`, `Matrix.crossDimProj_mulVec_vecKronecker_ones`: cross-dimensional projection `\Pi^n_m`.
- `Matrix.dkSemiTensor`, `Matrix.dkSemiTensor_eq_kroneckerReindex`, `Matrix.dkSemiTensor_eq_mul`, `Matrix.dkSemiTensor_assoc`: dimension-keeping semi-tensor product `A ⋉ B`.
- `Matrix.DKMat`, `Matrix.instNonUnitalRingDKMat`, `Matrix.instRingDKMat`, `Matrix.not_exists_dkSemiTensor_one_of_ne`: non-unital and unital matrix ring structures.
- `Matrix.crossDimProj_mulVec_injective_of_le`, `Matrix.posDef_transpose_crossDimProj_mul_self`, `Matrix.posDef_crossDimProj_mul_transpose_self`: full rank and positive definiteness of real Gram matrices `(Π^n_m)ᵀ * Π^n_m` (`1 ≤ n ≤ m`) and `Π^n_m * (Π^n_m)ᵀ` (`1 ≤ m ≤ n`).

**Sources**: [Cheng, Qi & Zhao 2011](https://doi.org/10.1142/8323), *An Introduction to Semi-Tensor Product of Matrices and Its Applications*; [Cheng, Qi & Xue 2007](https://doi.org/10.1007/s11424-007-9027-0), *A Survey on Semi-Tensor Product of Matrices*; [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*


### Kronecker Vector/Matrix Decomposability, Head Index, MDA, and Shuffle Permutation

`PaperLib.LinearAlgebra.SemiTensorProduct.HeadIndexMDA` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SemiTensorProduct/HeadIndexMDA.lean) · 94 public theorems · 17 definitions · 1,042 lines

Flags: 2 formalization caveats

Vector- and matrix-form Kronecker decomposability, projective and span uniqueness, extended (`ℕ∞`) and finite (`ℕ`) Kronecker ranks bridged directly to `Matrix.eCPRank` / `Matrix.cpRank` (valid for all `d : ℕ`, including `d = 0`), proof-carrying head indices and values, exact MDA projectors and the monic decomposition algorithm, and the matrix-form shuffle permutation inside `namespace Matrix`.

**Main declarations**

- Vector decomposability & rank: `IsKroneckerDecomposableVec`, `eKroneckerVecRank`, `kroneckerVecRank`, `iteratedSemiTensorVec_eq_iff_segreScaleEquiv`, `exists_domain_scale_of_iteratedSemiTensorVec_eq`, `span_range_eq_of_iteratedSemiTensorVec_eq`.
- Head index & MDA: `vecHeadIndex`, `vecHeadVal`, `iteratedHeadModes`, `mdaProjector`, `mdaMonicFactors`, `exists_smul_iteratedSemiTensorVec_iff_mda`, `isKroneckerDecomposableVec_iff_mda`, `kroneckerVecRank_eq_one_iff_mda`.
- Matrix shuffle & rank: `matrixShufflePerm`, `matrixModeDims`, `matrixInterleaveDims`, `matrixShuffledVecEquiv`, `matrixShuffledVecFlatEquiv`, `IsMatrixKroneckerDecomposable`, `eMatrixKroneckerRank`, `matrixKroneckerRank`.
- tex`, Section `\label{sec:la-stp}`, Subsection `\label{subsec:la-stp-head-mda}` (Daizhan Cheng, *A Numerical Solution to KPD*, `arXiv:2603.14612`, Subsections 2.3, 3.1, and 4.1):
- `\label{def:la-stp-decomp-rank}`: `IsKroneckerDecomposableVec`, `eKroneckerVecRank`, `kroneckerVecRank`, `kroneckerVecRank_le_iff_weighted`, `kroneckerVecRank_le_iff_unweighted`.
- `\label{prop:la-stp-projective-unique}`: `iteratedSemiTensorVec_eq_lexVecEquiv_coordSegreMap`, `iteratedSemiTensorVec_eq_iff_segreScaleEquiv`, `exists_domain_scale_of_iteratedSemiTensorVec_eq`, `span_range_eq_of_iteratedSemiTensorVec_eq`.
- `\label{def:la-stp-head-index}`: `vecHeadIndex`, `vecHeadVal`, `iteratedHeadModes`, `vecHeadIndex_iteratedSemiTensorVec`, `iteratedHeadModes_iteratedSemiTensorVec`, `vecHeadVal_iteratedSemiTensorVec`.
- `\label{thm:la-stp-mda}`: `mdaProjector`, `mdaProjector_mulVec_apply`, `mdaProjector_eq_iteratedLexKronecker`, `mdaMonicFactors`, `exists_smul_iteratedSemiTensorVec_iff_mda`, `isKroneckerDecomposableVec_iff_mda`, `kroneckerVecRank_eq_one_iff_mda`.
- `\label{def:la-stp-matrix-shuffle}`: `matrixModeDims`, `matrixInterleaveDims`, `matrixShufflePerm`, `matrixShuffledVecEquiv`, `matrixShuffledVecFlatEquiv`, `IsMatrixKroneckerDecomposable`, `eMatrixKroneckerRank`, `matrixKroneckerRank`.
- `\label{prop:la-stp-matrix-shuffle}`: `kroneckerPermMatrix_mulVec_lexRowMatrixEquiv`, `kroneckerPermMatrix_mulVec_iteratedLexKronecker`, `matrixShuffledVecEquiv_iteratedLexKronecker`, `eq_iteratedLexKronecker_iff_shuffle`, `eq_iteratedLexKronecker_iff_kroneckerPermMatrix`, `isMatrixKroneckerDecomposable_iff_shuffled_vec`, `iteratedLexKronecker_eq_iff_segreScaleEquiv`, `exists_domain_scale_of_iteratedLexKronecker_eq`, `matrixKroneckerRank_le_iff_weighted`, `matrixKroneckerRank_le_iff_unweighted`.
- `\label{rem:la-stp-head-mda-witnesses}`: `exists_vecHeadIndex_fin_four`, `exists_isKroneckerDecomposableVec_mda_witness`, `exists_not_isKroneckerDecomposableVec_id_fin_two`, `exists_span_range_ne_of_zero_iteratedSemiTensorVec`, `exists_zero_dim_weighted_not_unweighted`, `exists_matrixKroneckerRank_witnesses`.

**Sources**: [Van Loan & Pitsianis 1993](https://doi.org/10.1007/978-94-015-8196-7_17), *Approximation with Kronecker Products*; [Cheng, Qi & Zhao 2011](https://doi.org/10.1142/8323), *An Introduction to Semi-Tensor Product of Matrices and Its Applications*; [Kolda & Bader 2009](https://doi.org/10.1137/07070111x), *Tensor Decompositions and Applications*; [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*


### Multi-Mode Hypermatrix Contractions and Onto-Contraction STP

`PaperLib.LinearAlgebra.SemiTensorProduct.HyperContract` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SemiTensorProduct/HyperContract.lean) · 55 public theorems · 9 definitions · 1,109 lines

Ordered mode-subset complements and bipartitions, general multi-mode contracted products of hypermatrices over arbitrary semirings, matricization factorization into ordinary matrix multiplication, bridge to `Matrix.contractLastFirst`, and onto-contraction left semi-tensor product theorems inside `namespace Matrix`.

**Main declarations**

- `Matrix.contractRemEmb`, `Matrix.contractSplitEquiv`, `Matrix.contractSplitEquivLeft`: ordered mode-subset complements and canonical mode-bipartition equivalences.
- `Matrix.hyperContractDims`, `Matrix.hyperContract`: general multi-mode contracted product of hypermatrices over arbitrary semirings, with bi-additivity, zero annihilation, and scalar homogeneity.
- `Matrix.lexMatricizeEquiv_hyperContract`, `Matrix.hyperContract_last_first_eq_contractLastFirst`, `Matrix.lexVecEquiv_hyperContract_of_equiv`, `Matrix.ontoContractPerm`, `Matrix.lexRowStackEquiv_hyperContract_of_equiv_eq_semiTensor`, `Matrix.lexRowStackEquiv_hyperContract_refl_eq_semiTensor`: matricization factorization into ordinary matrix multiplication, bridge to `Matrix.contractLastFirst`, and onto-contraction left semi-tensor product formulas.
- `Matrix.hyperContract_example_3_1_5_witness`, `Matrix.onto_hyperContract_semiTensor_fin_two`: concrete `Fin 2` / `Fin 3` non-vacuity and faithfulness witnesses.

**Sources**: [Kolda & Bader 2009](https://doi.org/10.1137/07070111x), *Tensor Decompositions and Applications*; [Cheng & Zhang 2003](https://doi.org/10.1007/s10255-003-0097-z), *On Semi-tensor Product of Matrices and Its Applications*; [Cheng, Qi & Zhao 2011](https://doi.org/10.1142/8323), *An Introduction to Semi-Tensor Product of Matrices and Its Applications*; [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*


### Row-Major Multi-Index Calculus, Matricizations, and Covariant Kronecker Permutations

`PaperLib.LinearAlgebra.SemiTensorProduct.LexUnfolding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SemiTensorProduct/LexUnfolding.lean) · 106 public theorems · 25 definitions · 1,003 lines

Row-major (lexicographic) multi-index bijections, mixed-radix decoding, finite linear-order isomorphism laws, hypermatrix matricizations, iterated row-major Kronecker products for vectors and matrices, and covariant Kronecker mode-permutation matrices inside `namespace Matrix`, contrasting with `Matrix.colMajorEquiv` and reusing `Matrix.outerProd`, `Matrix.permuteModes`, `Matrix.frobeniusInner`, `Matrix.frobeniusNorm`, and `Matrix.vecLinearEquiv`.

**Main declarations**

- `Matrix.lexStride`, `Matrix.lexMultiIndexEquiv`, `Matrix.lexDecodeQuot`, `Matrix.one_based_double_index_encode`, `Matrix.one_based_double_index_decode`: row-major mixed-radix multi-index bijection and recursive decoding.
- `Matrix.doubleIndexOrderIso`, `Matrix.finOrderIsoSetoid`, `Matrix.FinOrderType`, `Matrix.finOrderTypeMulEquiv`: finite linear-order quotient monoid isomorphic to `(ℕ, *, 1)`.
- `Matrix.lexVecEquiv`, `Matrix.lexRowMatrixEquiv`, `Matrix.lexColMatrixEquiv`, `Matrix.lexMatricizeEquiv`, `Matrix.lexRowSingleEquiv`, `Matrix.lexColSingleEquiv`, `Matrix.lexRowStackEquiv`, `Matrix.dummyModeInsertEquiv`: row-major hypermatrix unfoldings.
- `Matrix.iteratedSemiTensorVec`, `Matrix.iteratedLexKronecker`, `Matrix.lexPermEquiv`, `Matrix.kroneckerPermMatrix`, `Matrix.kroneckerPermMatrixSq`, `Matrix.existsUnique_kroneckerPermMatrix`: iterated row-major Kronecker products and covariant mode-permutation matrices.
- tex`, Subsection `\label{subsec:la-stp-lex-unfolding}` (Daizhan Cheng, *A Numerical Solution to KPD*, `arXiv:2603.14612`, Subsections 2.2 and 4.1):
- `\label{def:la-stp-lex-multi-index}`: `lexStride`, `lexMultiIndexEquiv`, `lexDecodeQuot`.
- `\label{prop:la-stp-lex-decode}`: `lexMultiIndexEquiv_val`, `val_lexMultiIndexEquiv_symm_rev`, `val_lexMultiIndexEquiv_symm_rev_eq_sub`, `val_lexMultiIndexEquiv_symm_zero`, `lexDecodeQuot_lexMultiIndexEquiv_sub`, `lexDecodeQuot_lexMultiIndexEquiv_zero`, `one_based_double_index_encode`, `one_based_double_index_decode`.
- `\label{prop:la-stp-order-monoid}`: `doubleIndexOrderIso`, `prodLexOrderIso`, `indexAssocOrderIso`, `dummyIndexLeftOrderIso`, `dummyIndexRightOrderIso`, `nonempty_orderIso_fin_iff`, `finOrderIsoSetoid`, `FinOrderType`, `finOrderTypeMulEquiv`.
- `\label{def:la-stp-lex-matricize}`: `lexVecEquiv`, `lexRowMatrixEquiv`, `lexColMatrixEquiv`, `lexMatricizeEquiv`, `lexRowSingleEquiv`, `lexColSingleEquiv`, `lexRowStackEquiv`, `dummyModeInsertEquiv`.
- `\label{prop:la-stp-matricize-props}`: `dotProduct_lexVecEquiv`, `lexColMatrixEquiv_eq_lexRowMatrixEquiv_transpose`, `prod_insertNth_one`, `lexMultiIndexEquiv_insertNth_one_val`, `lexVecEquiv_dummyModeInsertEquiv`.
- `\label{def:la-stp-iterated-kronecker}`: `iteratedSemiTensorVec`, `iteratedLexKronecker`.
- `\label{prop:la-stp-iterated-kronecker-algebra}`: `iteratedSemiTensorVec_update_zero`, `iteratedSemiTensorVec_update_add`, `iteratedSemiTensorVec_update_smul`, `dotProduct_iteratedSemiTensorVec`, `iteratedSemiTensorVec_fin_two`, `transpose_iteratedLexKronecker`, `iteratedLexKronecker_mul`, `iteratedLexKronecker_mulVec_iteratedSemiTensorVec`, `iteratedLexKronecker_fin_two`, `frobeniusInner_lexVecEquiv_symm`, `frobeniusNorm_lexVecEquiv_symm`.
- `\label{def:la-stp-kronecker-perm}`: `lexPermEquiv`, `kroneckerPermMatrix`, `kroneckerPermMatrixSq`.
- `\label{prop:la-stp-kronecker-perm}`: `existsUnique_kroneckerPermMatrix`, `transpose_kroneckerPermMatrix`, `kroneckerPermMatrix_mul_kroneckerPermMatrix`, `isUnit_kroneckerPermMatrixSq`, `kroneckerPermMatrixSq_inv`.
- `\label{rem:la-stp-lex-witnesses}`: `exists_lex_ne_colMajor_fin_three`, `exists_iteratedSemiTensorVec_fin_two`, `exists_iteratedLexKronecker_fin_two`, `exists_kroneckerPermMatrix_fin_three`.

**Sources**: [De Lathauwer, De Moor & Vandewalle 2000](https://doi.org/10.1137/s0895479896305696), *A Multilinear Singular Value Decomposition*; [Kolda & Bader 2009](https://doi.org/10.1137/07070111x), *Tensor Decompositions and Applications*; [Cheng, Qi & Zhao 2011](https://doi.org/10.1142/8323), *An Introduction to Semi-Tensor Product of Matrices and Its Applications*; [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*


### Logical Matrices, Entrywise Order, and Algebraic State-Space Representation

`PaperLib.LinearAlgebra.SemiTensorProduct.LogicalMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SemiTensorProduct/LogicalMatrix.lean) · 44 public theorems · 3 definitions · 581 lines

Algebraic state-space representation (ASSR) foundations for Cheng's semi-tensor product inside `namespace Matrix`: canonical basis vectors (`Matrix.IsDeltaVec`), column-indexed logical matrices (`Matrix.logicalMatrix`), bridge characterizations with `PaperLib.Matrix.IsLogicalMatrix` (from `PaperLib.LinearAlgebra.Matrix.KhatriRao.Factorization`), entrywise order criteria against `{0, 1}`-matrices under `PaperLib.MatrixEntrywiseOrder`, logical-matrix and ASSR bridge identities for `PaperLib.Matrix.khatriRaoReindex`, `PaperLib.Matrix.iteratedKhatriRao`, and `PaperLib.Matrix.stpPowerReduced` (from `PaperLib.LinearAlgebra.Matrix.KhatriRao.Basic`), closed-loop semi-tensor composition identities, and unique structure matrices of multi-valued finite functions (`Matrix.assrStructureMatrix`).

**Main declarations**

- `Matrix.IsDeltaVec`, `Matrix.vecKronecker_single_single`, `Matrix.iteratedSemiTensorVec_single`: canonical basis vectors $\Delta_n$ and closure under row-major Kronecker products.
- `Matrix.logicalMatrix`, `Matrix.isLogicalMatrix_iff_forall_isDeltaVec`, `Matrix.isLogicalMatrix_iff_existsUnique`, `Matrix.logicalMatrix_mul`, `Matrix.isLogicalMatrix_mul`, `Matrix.kroneckerReindex_logicalMatrix`: logical matrices $\mathcal{L}_{m \times n}$ and closure under multiplication, submatrices, and row-major Kronecker products.
- `Matrix.logicalMatrix_le_iff_of_isZeroOne`, `Matrix.le_logicalMatrix_iff_of_isZeroOne`, `Matrix.logicalMatrix_submatrix_le_iff_of_isZeroOne`, `Matrix.le_logicalMatrix_submatrix_iff_of_isZeroOne`: entrywise order characterizations of logical matrices against `{0, 1}`-matrices (`Matrix.IsZeroOne`).
- `Matrix.khatriRaoReindex_col_eq_vecKronecker`, `Matrix.khatriRaoReindex_logicalMatrix`, `Matrix.iteratedKhatriRao_logicalMatrix`, `Matrix.semiTensor_colMat_single_self`, `Matrix.semiTensor_mul_left_of_dvd`, `Matrix.semiTensor_logicalMatrix_mul_stpPowerReduced`: Khatri–Rao logical-matrix bridges, power-reducing vector identities, and closed-loop semi-tensor composition.
- `Matrix.assrStructureMatrix`, `Matrix.existsUnique_assrStructureMatrix`, `Matrix.existsUnique_isLogicalMatrix_assrStructureMatrix`: existence and uniqueness of the ASSR structure matrix of a multi-valued finite function under standard Lean axioms.

**Sources**: [Cheng, Qi & Li 2010](https://doi.org/10.1007/978-0-85729-097-7_2), *Semi-tensor Product of Matrices*; [Cheng, Qi & Zhao 2011](https://doi.org/10.1142/8323), *An Introduction to Semi-Tensor Product of Matrices and Its Applications*


### Logical Matrices, Structure Matrices, and Lexicographic Khatri–Rao Extraction

`PaperLib.LinearAlgebra.SemiTensorProduct.LogicalMatrixExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SemiTensorProduct/LogicalMatrixExt.lean) · 64 public theorems · 5 definitions · 743 lines

Standard basis vectors `Matrix.stdBasisVec` (`δ_m^i`), index-function logical matrices `Matrix.logicalMatrixOfFn` (`δ_m[φ]`), algebraic complements for `PaperLib.Matrix.IsLogicalMatrix` and `PaperLib.Matrix.stpPowerReduced` (from `PaperLib.LinearAlgebra.Matrix.KhatriRao.Factorization` and `PaperLib.LinearAlgebra.Matrix.KhatriRao.Basic`), structure matrices `Matrix.fnStructMatrix` of mixed-radix finite functions, and coordinate-projection Khatri–Rao extraction `Matrix.coordProjRowMat` for `PaperLib.Matrix.iteratedKhatriRao` inside `namespace Matrix`.

**Main declarations**

- `Matrix.stdBasisVec`, `Matrix.stdBasisCol`: `m`-dimensional standard basis vectors `δ_m^i` and their single-column matrix embeddings via `Matrix.stpColMat`, together with Kronecker and iterated semi-tensor product basis identities (`Matrix.vecKronecker_stdBasisVec`, `Matrix.iteratedSemiTensorVec_stdBasisVec`).
- `Matrix.logicalMatrixOfFn`, `Matrix.isLogicalMatrix_iff_col_eq_stdBasisVec`, `Matrix.isLogicalMatrix_iff_exists_fn`, `Matrix.existsUnique_fn_of_isLogicalMatrix`, `Matrix.IsLogicalMatrix.sum_col`, `Matrix.IsLogicalMatrix.submatrix`, `Matrix.isLogicalMatrix_stpSwapMatrix`, `Matrix.isLogicalMatrix_stpSwapMatrixSq`, `Matrix.isLogicalMatrix_kroneckerPermMatrix`: canonical index-function logical matrices `δ_m[φ]` and logicality bridges complementing `PaperLib.LinearAlgebra.Matrix.KhatriRao.Factorization`, plus column and contraction identities for `PaperLib.Matrix.stpPowerReduced` (`Matrix.stpPowerReduced_col`, `Matrix.mul_stpPowerReduced_col`, `Matrix.kroneckerReindex_mul_stpPowerReduced_col`).
- `Matrix.fnStructMatrix`: structure matrix `M_f` representing a mixed-radix finite function `f : ((s : Fin d) → Fin (k s)) → Fin k₀` in row-major order, with action and uniqueness (`Matrix.fnStructMatrix_mulVec_iteratedSemiTensorVec`, `Matrix.existsUnique_logicalMatrix_mulVec`).
- `Matrix.coordProjRowMat`, `Matrix.iteratedKhatriRao_logicalMatrixOfFn`: mode-`i` extraction matrix `coordProjRowMat` (factoring via `Matrix.stpRowMat` and `Matrix.allOnesVec`) and unique Khatri–Rao component extraction and recovery (`Matrix.coordProjRowMat_mul_iteratedKhatriRao`, `Matrix.iteratedKhatriRao_coordProjRowMat_eq_self`, `Matrix.existsUnique_iteratedKhatriRao_of_isLogicalMatrix`, `Matrix.existsUnique_iteratedKhatriRao_pow_of_isLogicalMatrix`).
- Sharpness counterexamples: `Matrix.not_existsUnique_fn_of_isLogicalMatrix_punit`, `Matrix.coordProjRowMat_mul_iteratedKhatriRao_ne_of_colSum_ne_one`.

**Sources**: [Cheng, Qi & Li 2010](https://doi.org/10.1007/978-0-85729-097-7_2), *Semi-tensor Product of Matrices*; [Cheng, Qi & Zhao 2011](https://doi.org/10.1142/8323), *An Introduction to Semi-Tensor Product of Matrices and Its Applications*


### Multilinear Semi-Tensor Product Realizations and Mixed Tensors

`PaperLib.LinearAlgebra.SemiTensorProduct.MultilinearSTP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SemiTensorProduct/MultilinearSTP.lean) · 38 public theorems · 9 definitions · 703 lines

Iterated column-vector and row-vector left semi-tensor products, structure hypermatrices and structure matrices for scalar-valued, vector-valued, and mixed `(r, s)`-type multilinear maps, together with their semi-tensor product matrix realizations inside `namespace Matrix`.

**Main declarations**

- `Matrix.stpColVecDim`, `Matrix.stpColVecColDim`, `Matrix.iteratedSemiTensorColVec`: iterated column-vector left semi-tensor product `x₀ ⋉ x₁ ⋉ ⋯ ⋉ x_{d-1}`, equated to `Matrix.stpColMat (Matrix.iteratedSemiTensorVec x)`.
- `Matrix.stpRowVecRowDim`, `Matrix.stpRowVecColDim`, `Matrix.iteratedSemiTensorRowVec`: iterated row-vector left semi-tensor product `ω_{d-1} ⋉ ⋯ ⋉ ω_0`, equated to `Matrix.stpRowMat (Matrix.iteratedSemiTensorVec ω)`.
- `Matrix.multilinearTensor`, `Matrix.multilinear_eq_dotProduct_iteratedSemiTensorVec`, `Matrix.multilinear_eq_lexRowStackEquiv_semiTensor`, `Matrix.multilinear_eq_lexRowStackEquiv_semiTensor_colVec`: structure hypermatrix and STP realization of scalar-valued multilinear maps.
- `Matrix.multilinearVecTensor`, `Matrix.lexRowSingleEquiv_multilinearVecTensor_mulVec`, `Matrix.multilinearVec_eq_lexRowSingleEquiv_semiTensor`: order-`(d + 1)` structure hypermatrix and matrix-1 STP realization of vector-valued multilinear maps.
- `Matrix.mixedTensorStruct`, `Matrix.mixedTensor_eq_dotProduct_mulVec`, `Matrix.mixedTensor_eq_semiTensor`: structure matrix `M_Ω` and two-sided STP realization `(iteratedSemiTensorRowVec s ω ⋉ mixedTensorStruct T) ⋉ iteratedSemiTensorColVec r x` for mixed `(r, s)`-tensors.
- `Matrix.iteratedSemiTensorColVec_zero_dim_sharp`: `0`-dimension sharpness witness for `Matrix.stpColVecColDim_eq_one`.

**Sources**: [Cheng & Dong 2003](https://doi.org/10.4310/maa.2003.v10.n4.a5), *Semi-tensor product of matrices and its some applications to physics*; [Cheng & Zhang 2003](https://doi.org/10.1007/s10255-003-0097-z), *On Semi-tensor Product of Matrices and Its Applications*; [Cheng, Qi & Zhao 2011](https://doi.org/10.1142/8323), *An Introduction to Semi-Tensor Product of Matrices and Its Applications*; [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*


### Semi-Tensor Vector Actions, Cross-Dimensional Vector Space, and Matrix Stacking

`PaperLib.LinearAlgebra.SemiTensorProduct.VectorAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SemiTensorProduct/VectorAction.lean) · 86 public theorems · 16 definitions · 1,444 lines

Flags: 1 formalization caveat

This module develops the vector-level calculus of the left semi-tensor product (STP), the cross-dimensional real pseudometric vector space `⋃_{m ≥ 1} ℝ^m`, and row/column matrix stacking and hypermatrix unfolding conversions inside `namespace Matrix`:

1. **General `d`-mode lexicographic order isomorphism** (`Matrix.lexMultiIndexOrderIso`): upgrades `Matrix.lexMultiIndexEquiv` to an `OrderIso` from `Lex ((s : Fin d) → Fin (n s))` onto `Fin (∏ s, n s)`, specializing at `d = 2` to `Matrix.doubleIndexOrderIso`.
2. **Matrix-vector and vector-vector STP** (`Matrix.allOnesVec`, `Matrix.semiTensorVec`, `Matrix.semiTensorDot`): left semi-tensor action of matrices on vectors of arbitrary dimension, cross-dimensional dot product, bilinearity, classical reductions, commutativity, and unconditional mixed associativity `(A ⋉ B) ⋉ᵥ x = A ⋉ᵥ (B ⋉ᵥ x)`.
3. **Cross-dimensional vector space and pseudometric geometry** (`Matrix.SemiTensorVecSpace`, `Matrix.semiTensorInflate`, `Matrix.semiTensorAdd`, `Matrix.semiTensorSub`, `Matrix.semiTensorInner`, `Matrix.semiTensorNorm`, `Matrix.semiTensorDist`): cross-dimensional addition, subtraction, normalized inner product, inflation invariance, and the canonical `PseudoMetricSpace (Matrix.SemiTensorVecSpace ℝ)` instance.
4. **Matrix stacking and hypermatrix expression conversions** (`Matrix.deltaIdVec`, `Matrix.lexRowSplitEquiv`, `Matrix.lexColSplitEquiv`, `Matrix.splitPerm`): stacked identity vector `δ_n^I`, row/column splitting equivalences, STP factorization of `V_r(A * X)`, `V_c(Y * A)`, `V_r(A)`, and `V_c(A)`, and conversion formulas between `Matrix.lexRowStackEquiv` and arbitrary bipartition unfoldings `Matrix.lexMatricizeEquiv` via `Matrix.kroneckerPermMatrix`.
5. **Concrete `Fin 2` / `Fin 3` witnesses and sharpness checks**: coprime mixed associativity, nontrivial zero-distance inflation vs positive cross-dimensional distance in `Matrix.SemiTensorVecSpace ℝ`, `0`-dimension sharpness, and `3`-mode unfolding conversion.

**Main declarations**

- `Matrix.lexMultiIndexOrderIso`, `Matrix.lexMultiIndexOrderIso_fin_two`: `d`-mode lexicographic order isomorphism `Lex ((s : Fin d) → Fin (n s)) ≃o Fin (∏ s, n s)`.
- `Matrix.allOnesVec`, `Matrix.semiTensorVec`, `Matrix.semiTensorDot`, `Matrix.semiTensorVec_eq_mulVec`, `Matrix.semiTensorDot_eq_dotProduct`, `Matrix.semiTensorDot_comm`, `Matrix.semiTensorVec_semiTensor`: matrix-vector STP, vector dot STP, reductions, symmetry, and unconditional mixed associativity.
- `Matrix.SemiTensorVecSpace`, `Matrix.semiTensorInflate`, `Matrix.semiTensorAdd`, `Matrix.semiTensorSub`, `Matrix.semiTensorInner`, `Matrix.semiTensorInner_inflate`, `Matrix.semiTensorInner_inflate_left`, `Matrix.semiTensorNorm`, `Matrix.semiTensorDist`, `Matrix.instPseudoMetricSpaceSemiTensorVecSpace`: cross-dimensional operations, scale-invariance laws, and `PseudoMetricSpace` structure on `Matrix.SemiTensorVecSpace ℝ`.
- `Matrix.deltaIdVec`, `Matrix.lexRowSplitEquiv`, `Matrix.lexColSplitEquiv`, `Matrix.stpColMat_lexRowMatrixEquiv_mul`, `Matrix.stpColMat_lexColMatrixEquiv_mul`, `Matrix.stpColMat_lexRowMatrixEquiv_eq_semiTensor`, `Matrix.stpColMat_lexColMatrixEquiv_eq_semiTensor`: matrix row/column stacking via `δ_n^I`.
- `Matrix.splitPerm`, `Matrix.lexMultiIndexEquiv_add`, `Matrix.lexRowStackEquiv_permuteModes`, `Matrix.lexMatricizeEquiv_eq_lexRowSplitEquiv_mul_kroneckerPermMatrix`, `Matrix.lexRowStackEquiv_eq_semiTensor_deltaIdVec_mul_kroneckerPermMatrix`, `Matrix.lexMatricizeEquiv_convert`: mode-bipartition permutations and hypermatrix expression conversions.
- `Matrix.semiTensorVec_coprime_assoc_witness`, `Matrix.semiTensorVecSpace_pseudometric_witness`, `Matrix.semiTensorVec_zero_dim_sharpness_witness`, `Matrix.lexMatricizeEquiv_convert_fin_three_witness`: non-vacuity and hypothesis-sharpness witnesses under standard Lean axioms.

**Sources**: [Cheng, Qi & Zhao 2011](https://doi.org/10.1142/8323), *An Introduction to Semi-Tensor Product of Matrices and Its Applications*; [Cheng, Qi & Xue 2007](https://doi.org/10.1007/s11424-007-9027-0), *A Survey on Semi-Tensor Product of Matrices*; [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*


