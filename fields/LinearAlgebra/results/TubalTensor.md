# Tubal Tensor

Area `PaperLib.LinearAlgebra.TubalTensor` of DeepMind's PaperLib: 8 modules, 663 public theorems, 134 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Algebra` | 142 | Third-Order Tubal Tensor Algebras, Matrix Subalgebras, and Transformation Invariances |
| `Basic` | 45 | Third-Order Tubal Tensor Algebra, Mode-t Gradients, Mode-3 DFT, and Mode-3 LTNN |
| `CProduct` | 108 | Third-Order Tensor C-Product, DCT-II Block-Diagonalization, and Block Algebra |
| `CircularSVD` | 28 | Canonical Real T-SVD and Mode-3 LTNN Global Proximal Optimality |
| `LogProximal` | 67 | Hilbert-Space Vector Subdifferentials and Scalar Log-Sum Proximal Calculus |
| `Pseudoinverse` | 37 | Transform-Domain Implicit Rank, `⋆_M`-Pseudoinverses, Least Squares, and `⋆_M`-Operator Norms |
| `SVD` | 73 | Tubal Singular Value Decomposition, Rank-`k` Truncation, and `⋆_M`-Eckart–Young Optimality |
| `TubalArray` | 163 | Third-Order Tubal Tensors: Slices, Tubes, Mode-3 Contractions, and Frobenius Geometry |

### Third-Order Tubal Tensor Algebras, Matrix Subalgebras, and Transformation Invariances

`PaperLib.LinearAlgebra.TubalTensor.Algebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TubalTensor/Algebra.lean) · 142 public theorems · 15 definitions · 1,087 lines

Flags: 1 formalization caveat

Transform-domain tubal multiplication `tubalMul M`, its commutative matrix subalgebra `tubalMatrixSubalgebra M hM` (`R_M[a] = M⁻¹ * Matrix.diagonal (M *ᵥ a) * M`), the tensor `⋆_M`-product `starM` and transpose-mode-3 variant `starMOrth`, `idTensor M`, `⋆_M`-orthogonality (`IsStarMOrthogonal`), `⋆_M`-orthonormal columns (`HasStarMOrthonormalCols`), `⋆_M`-invertibility (`IsStarMInvertible`, `starMInv`), Frobenius bounds and isometries over `ℝ`, sign and diagonal-sign laws, and sharp left permutation invariance (`Matrix.IsPermMatrix`).

**Main declarations**

- `Matrix.IsPermMatrix`: permutation matrices `∃ σ : Equiv.Perm n, P = σ.permMatrix R`, `{0, 1}` form, closure (`1`, `*`, `ᵀ`, `⁻¹`), `Matrix.orthogonalGroup`, and `mulVec` characterization.
- `TubalArray.tubalMul`, `TubalArray.idTube`, `TubalArray.tubalAlgMatrix`, `TubalArray.tubalMatrixSubalgebra`, `TubalArray.tubalMatrixSubalgebraAlgEquiv`.
- `TubalArray.starM`, `TubalArray.starMOrth`, `TubalArray.idTensor`, `TubalArray.HasStarMOrthonormalCols`, `TubalArray.IsStarMOrthogonal`, `TubalArray.starMInv`, `TubalArray.IsStarMInvertible`, `TubalArray.norm_starM_le`, `TubalArray.norm_starM_of_hasStarMOrthonormalCols`, `TubalArray.IsStarMOrthogonal.norm_starM_left`, `TubalArray.IsStarMOrthogonal.norm_starM_right`.
- `TubalArray.starMChain`, `TubalArray.starMChain_neg_matrix`, `TubalArray.starM_diagonal_of_sign`, `TubalArray.forall_tubalMul_mul_eq_iff_isPermMatrix`, `TubalArray.forall_tubalAlgMatrix_mul_eq_iff_isPermMatrix`, `TubalArray.forall_starM_mul_eq_iff_isPermMatrix`.

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Kernfeld, Kilmer & Aeron 2015](https://doi.org/10.1016/j.laa.2015.07.021), *Tensor–tensor products with invertible linear transforms*


### Third-Order Tubal Tensor Algebra, Mode-t Gradients, Mode-3 DFT, and Mode-3 LTNN

`PaperLib.LinearAlgebra.TubalTensor.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TubalTensor/Basic.lean) · 45 public theorems · 36 definitions · 777 lines

Flags: 1 formalization caveat

This module develops the core multilinear and spectral calculus of third-order tensors `TubalTensor.Tensor3 R I₁ I₂ I₃ := Fin I₁ → Fin I₂ → Fin I₃ → R` inside `namespace TubalTensor`:

1. **Canonical multiway array bridge, slices, tube fibers, and mode-`n` unfoldings**: `TubalTensor.tensor3EquivPi` and `TubalTensor.tensor3LinearEquivPi` identify `Tensor3 R I₁ I₂ I₃` with the canonical multiway coordinate arrays of `PaperLib.LinearAlgebra.TensorProduct`, while `frontalSlice`, `horizontalSlice`, `lateralSlice`, `tubeFiber`, `mode1Unfold`–`mode3Unfold`, and `mode1Fold`–`mode3Fold` provide Kolda–Bader matricizations with exact Frobenius inner-product and norm isometries (`frobInner`, `frobNorm`, `tensor3EuclideanLinearEquiv`).
2. **Mode-1, mode-2, and mode-3 matrix–tensor products**: `mode1Prod`, `mode2Prod`, `mode3Prod`, unfolded matrix identities (`mode3Unfold_mode3Prod`), Frobenius inner-product adjointness, and norm preservation under `Matrix.IsOrthonormalCols` (`frobNorm_mode3Prod_of_isOrthonormalCols` and `tubeFiber_norm_mode3Prod_of_isOrthonormalCols`).
3. **Periodic circulant differences, mode-`t` gradients, and Helmholtz variational inversion**: `circDiffMatrix`, `modeGrad`, `modeGradTranspose`, adjointness, coercivity of `id + modeGradTranspose t ∘ modeGrad t` (`frobInner_helmholtz_self`), linear bijectivity (`helmholtzLinearEquiv`), and unique global quadratic variational optimality (`helmholtz_variational_optimality`).
4. **Mode-3 DFT, circular t-product, real t-SVD, and mode-3 LTNN**: `dftMatrix`, `ofRealTensor`, `mode3DFT`, `mode3IDFT`, circular tube convolution `tProd`, `tTranspose`, `tEye`, `IsOrthogonalTensor`, `IsFDiagonal`, `RealTSVD`, and the mode-3 logarithmic tensor nuclear norm `ltnnNorm` with its zero baseline and global lower bound (`ltnnNorm_zero_le`).

**Main declarations**

- `TubalTensor.Tensor3`, `TubalTensor.mkCoord3`, `TubalTensor.tensor3EquivPi`, `TubalTensor.tensor3LinearEquivPi`, `TubalTensor.tensor3EuclideanLinearEquiv`.
- `TubalTensor.frontalSlice`, `TubalTensor.horizontalSlice`, `TubalTensor.lateralSlice`, `TubalTensor.tubeFiber`, `TubalTensor.mode1Unfold`, `TubalTensor.mode2Unfold`, `TubalTensor.mode3Unfold`, `TubalTensor.mode1Fold`, `TubalTensor.mode2Fold`, `TubalTensor.mode3Fold`, `TubalTensor.frobInner`, `TubalTensor.frobNorm`, `TubalTensor.norm_tensor3EuclideanLinearEquiv`.
- `TubalTensor.mode1Prod`, `TubalTensor.mode2Prod`, `TubalTensor.mode3Prod`, `TubalTensor.mode3Unfold_mode3Prod`, `TubalTensor.frobNorm_mode3Prod_of_isOrthonormalCols`, `TubalTensor.tubeFiber_norm_mode3Prod_of_isOrthonormalCols`.
- `TubalTensor.circDiffMatrix`, `TubalTensor.modeGrad`, `TubalTensor.modeGradTranspose`, `TubalTensor.frobInner_modeGrad_left`, `TubalTensor.frobInner_helmholtz_self`, `TubalTensor.helmholtzLinearMap`, `TubalTensor.helmholtzLinearEquiv`, `TubalTensor.helmholtz_variational_optimality`.
- `TubalTensor.dftMatrix`, `TubalTensor.ofRealTensor`, `TubalTensor.mode3DFT`, `TubalTensor.mode3IDFT`, `TubalTensor.tProd`, `TubalTensor.tTranspose`, `TubalTensor.tEye`, `TubalTensor.IsOrthogonalTensor`, `TubalTensor.IsFDiagonal`, `TubalTensor.RealTSVD`, `TubalTensor.ltnnNorm`, `TubalTensor.ltnnNorm_zero`, `TubalTensor.ltnnNorm_zero_le`.

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Kolda & Bader 2009](https://doi.org/10.1137/07070111x), *Tensor Decompositions and Applications*; [Kilmer & Martin 2010](https://doi.org/10.1016/j.laa.2010.09.020), *Factorization strategies for third-order tensors*; [Lu, Tang, Yan & Lin 2016](https://doi.org/10.1109/tip.2015.2511584), *Nonconvex Nonsmooth Low Rank Minimization via Iteratively Reweighted Nuclear Norm*


### Third-Order Tensor C-Product, DCT-II Block-Diagonalization, and Block Algebra

`PaperLib.LinearAlgebra.TubalTensor.CProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TubalTensor/CProduct.lean) · 108 public theorems · 21 definitions · 1,186 lines

Flags: 1 formalization caveat

Third-order tubal C-product algebra on `TubalTensor.Tensor3` via the Type-II Discrete Cosine Transform (DCT-II) and Toeplitz-plus-Hankel unfolding matrices:

1. **DCT-II and C-transform matrices** (`\label{subsec:la-tubal-cprod-dct2}`).
2. **Face-wise product, `cMat`/`cTen`, and C-transform** (`\label{subsec:la-tubal-cprod-cmat}`).
3. **Kronecker DCT-II block-diagonalization** (`\label{subsec:la-tubal-cprod-diag}`).
4. **C-product algebra and block tensors** (`\label{subsec:la-tubal-cprod-alg}`).

**Public declarations** (extracted from source; the module docstring lists none)

`dct2Matrix`, `dct2Matrix_def`, `dct2Matrix_apply`, `dct2Weight`, `dct2Weight_def`, `dct2Weight_apply`, `upperShiftMatrix`, `upperShiftMatrix_def`, `upperShiftMatrix_apply`, `upperShiftMatrix_eq_superdiagonalShift`, `cTransformMatrix`, `cTransformMatrix_def`, `dct2Matrix_mul_transpose_self`, `dct2Matrix_transpose_mul_self`, `dct2Matrix_mem_orthogonalGroup`, `isUnit_dct2Matrix`, `dct2Matrix_inv`, `dct2Matrix_colZero_pos`, `isUnit_dct2Weight`, `inv_dct2Weight`, `isUnit_one_add_upperShiftMatrix`, `isUnit_cTransformMatrix`, `cTransformMatrix_apply`, `cTransformMatrix_colZero`, `cTransformMatrix_mulVec_single_zero`, `cTransformMatrix_three`, `inv_cTransformMatrix_three`, `faceProd`, `faceProd_def`, `faceProd_apply`, `frontalSlice_faceProd`, `cMat`, `cMat_def`, `cMat_apply`, `cMat_zero`, `cMat_add`, `cMat_smul`, `cTen`, `cTen_def`, `cTen_apply` …

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Kernfeld, Kilmer & Aeron 2015](https://doi.org/10.1016/j.laa.2015.07.021), *Tensor–tensor products with invertible linear transforms*


### Canonical Real T-SVD and Mode-3 LTNN Global Proximal Optimality

`PaperLib.LinearAlgebra.TubalTensor.CircularSVD` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TubalTensor/CircularSVD.lean) · 28 public theorems · 2 definitions · 736 lines

This module bridges `TubalTensor` (`PaperLib.LinearAlgebra.TubalTensor.Basic`) with `Matrix.TProduct` (`PaperLib.LinearAlgebra.TensorProduct.TProduct`), constructs the canonical real t-SVD factorization `TubalTensor.canonicalRealTSVD` witnessing unconditional existence of `TubalTensor.RealTSVD` for all real third-order tensors (`0 < I₃`), and proves global proximal optimality of the canonical mode-3 logarithmic tensor nuclear norm proximal operator `TubalTensor.ltnnProx` via the Frobenius Parseval identity and the rectangular singular-value Hoffman–Wielandt inequality.

**Main declarations**

- **Fourier and t-product bridges**: `TubalTensor.frontalSlice_mode3DFT_eq_fft3`, `TubalTensor.mode3IDFT_eq_ifft3`, `TubalTensor.mode3IDFT_im_eq_zero_of_conjSymm`, `TubalTensor.mode3DFT_ofReal_mode3IDFT`, `TubalTensor.tProd_eq_tMul`, `TubalTensor.tTranspose_eq_tTranspose`, `TubalTensor.tEye_eq_tId`, `TubalTensor.isOrthogonalTensor_iff_tProduct`, `TubalTensor.isFDiagonal_iff_tProduct`, `TubalTensor.frobNorm_sq_eq_div_sum_mode3DFT`, `TubalTensor.frontalSlice_mode3DFT_tProd`, `TubalTensor.frontalSlice_mode3DFT_tTranspose`, `TubalTensor.frontalSlice_mode3DFT_sub`, `TubalTensor.tProd_sub_left`, `TubalTensor.tProd_sub_right`, `TubalTensor.isOrthogonalTensor_tTranspose`, `TubalTensor.frobNorm_tProd_orthogonal_left`, `TubalTensor.frobNorm_tProd_orthogonal_right`.
- **Canonical real t-SVD**: `TubalTensor.canonicalRealTSVD`, `TubalTensor.exists_realTSVD`, `TubalTensor.frontalSlice_mode3DFT_canonicalRealTSVD_S`, `TubalTensor.singularValues_frontalSlice_mode3DFT_tSVD_diag`, `TubalTensor.mode3DFT_ofReal_mode3IDFT_diagMap`, `TubalTensor.frobNorm_tProd_canonicalRealTSVD_diagMap_sub_sq`.
- **Mode-3 LTNN proximal operator & global optimality**: `TubalTensor.ltnnProx`, `TubalTensor.ltnnProx_def`, `TubalTensor.ltnnProx_eq_tProd`, `TubalTensor.singularValues_frontalSlice_mode3DFT_ltnnProx`, `TubalTensor.frobNorm_sq_add_ltnnNorm_prox_le`, `TubalTensor.ltnnProx_isMin`.

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Kilmer & Martin 2010](https://doi.org/10.1016/j.laa.2010.09.020), *Factorization strategies for third-order tensors*; [Lu, Feng, Chen et al. 2019](https://doi.org/10.1109/tpami.2019.2891760), *Tensor Robust Principal Component Analysis with a New Tensor Nuclear Norm*; [Lu, Tang, Yan & Lin 2016](https://doi.org/10.1109/tip.2015.2511584), *Nonconvex Nonsmooth Low Rank Minimization via Iteratively Reweighted Nuclear Norm*


### Hilbert-Space Vector Subdifferentials and Scalar Log-Sum Proximal Calculus

`PaperLib.LinearAlgebra.TubalTensor.LogProximal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TubalTensor/LogProximal.lean) · 67 public theorems · 11 definitions · 1,359 lines

Flags: 2 formalization caveats

This module develops two foundational components for non-convex spectral and tubal tensor optimization:

1. **Hilbert-space Riesz vector subdifferentials** (`namespace VariationalAnalysis`): Fréchet (`frechetGrad`) and Mordukhovich limiting (`limitingGrad`) vector subdifferentials of real-valued functionals on real Hilbert spaces via `InnerProductSpace.toDual ℝ E`, including `ε`-ball and sequential characterizations, graph closure, Fermat rules, smooth perturbation invariance, smooth singleton collapse, positive scalar homogeneity, quadratic proximal Fermat stationarity, linear-isometry pullback, finite `PiLp 2` separable sum exactness, Lipschitz norm bounds, and universal nonemptiness in finite dimensions.
2. **Scalar log-sum proximal calculus** (`namespace TubalTensor`): The non-convex scalar log-sum proximal objective `logProxScalarObj`, symmetric extension `logProxSymmObj`, quadratic stationary discriminant `logProxDiscrim`, stationary thresholding operator `logStatThresh`, and global-comparison proximal operator `logGlobalProx`, together with universal global optimality and monotonicity of `logGlobalProx`, strict local optimality and monotonicity of `logStatThresh` when `τ = 0 ∨ ε ^ 2 ≤ τ`, phase-transition and experimental-parameter suboptimality counterexamples, negative-output and Fermat non-stationarity counterexamples across `0 < τ < ε ^ 2`, and universal coercive growth bounds.

**Main declarations**

- `VariationalAnalysis.frechetGrad`, `VariationalAnalysis.limitingGrad`, `VariationalAnalysis.mem_frechetGrad_iff_eventually`, `VariationalAnalysis.mem_limitingGrad_iff_exists_seq`, `VariationalAnalysis.frechetGrad_subset_limitingGrad`, `VariationalAnalysis.isClosed_limitingGrad`, `VariationalAnalysis.mem_limitingGrad_of_tendsto`.
- `VariationalAnalysis.zero_mem_frechetGrad_of_isLocalMin`, `VariationalAnalysis.zero_mem_limitingGrad_of_isLocalMin`, `VariationalAnalysis.mem_frechetGrad_add_iff_of_hasFDerivAt`, `VariationalAnalysis.mem_frechetGrad_add_left_iff_of_hasFDerivAt`, `VariationalAnalysis.mem_limitingGrad_add_iff_of_hasFDerivAt`, `VariationalAnalysis.mem_limitingGrad_add_left_iff_of_hasFDerivAt`, `VariationalAnalysis.frechetGrad_eq_singleton_of_hasFDerivAt`, `VariationalAnalysis.frechetGrad_eq_singleton_of_contDiffAt`, `VariationalAnalysis.limitingGrad_eq_singleton_of_contDiffAt`, `VariationalAnalysis.mem_frechetGrad_const_mul_iff`, `VariationalAnalysis.mem_limitingGrad_const_mul_iff`, `VariationalAnalysis.frechetGrad_const`, `VariationalAnalysis.limitingGrad_const`, `VariationalAnalysis.hasFDerivAt_half_norm_sub_sq`, `VariationalAnalysis.contDiff_half_norm_sub_sq`, `VariationalAnalysis.sub_mem_frechetGrad_const_mul_of_isLocalMin`, `VariationalAnalysis.sub_mem_limitingGrad_const_mul_of_isLocalMin`, `VariationalAnalysis.inv_smul_sub_mem_frechetGrad_of_isLocalMin`, `VariationalAnalysis.inv_smul_sub_mem_limitingGrad_of_isLocalMin`.
- `VariationalAnalysis.mem_frechetGrad_comp_linearIsometryEquiv`, `VariationalAnalysis.mem_limitingGrad_comp_linearIsometryEquiv`, `VariationalAnalysis.mem_frechetGrad_sum_piLp_iff`, `VariationalAnalysis.mem_limitingGrad_sum_piLp_iff_of_continuousAt`, `VariationalAnalysis.norm_le_of_mem_frechetGrad_of_lipschitzWith`, `VariationalAnalysis.norm_le_of_mem_limitingGrad_of_lipschitzWith`, `VariationalAnalysis.nonempty_limitingGrad_of_lipschitzWith`.
- `TubalTensor.logProxScalarObj`, `TubalTensor.logProxSymmObj`, `TubalTensor.logProxC1`, `TubalTensor.logProxDiscrim`, `TubalTensor.logProxDiscrim_eq_sq_sub`, `TubalTensor.logProxRoot`, `TubalTensor.logStatThresh`, `TubalTensor.logGlobalProx`.
- `TubalTensor.logGlobalProx_nonneg`, `TubalTensor.logGlobalProx_of_tau_zero`, `TubalTensor.logGlobalProx_zero`, `TubalTensor.logProxScalarObj_logGlobalProx_le`, `TubalTensor.monotoneOn_logGlobalProx`, `TubalTensor.logStatThresh_nonneg`, `TubalTensor.logStatThresh_zero`, `TubalTensor.logStatThresh_of_tau_zero`, `TubalTensor.exists_pos_forall_lt_logProxScalarObj_logStatThresh`, `TubalTensor.isLocalMinOn_logStatThresh`, `TubalTensor.isLocalMin_logProxSymmObj_logStatThresh`, `TubalTensor.monotoneOn_logStatThresh`, `TubalTensor.logStatThresh_eq_logGlobalProx`.
- `TubalTensor.logStatThresh_four_one`, `TubalTensor.logGlobalProx_four_one`, `TubalTensor.logProxScalarObj_zero_lt_logStatThresh_four_one`, `TubalTensor.logProxScalarObj_zero_lt_logStatThresh_quarter_ten_inv_pow_eight`, `TubalTensor.logProxDiscrim_one_two`, `TubalTensor.logStatThresh_one_two`, `TubalTensor.deriv_logProxSymmObj_one_two`, `TubalTensor.deriv_logProxScalarObj_one_two`, `TubalTensor.exists_pos_logStatThresh_neg_of_lt_sq`, `TubalTensor.le_two_mul_abs_logStatThresh_add`, `TubalTensor.le_two_mul_logGlobalProx_add`.

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Mordukhovich 2006](https://doi.org/10.1007/3-540-31247-1), *Variational Analysis and Generalized Differentiation I*; [Gong, Zhang, Lu et al. 2013](https://doi.org/10.48550/arxiv.1303.4434), *A General Iterative Shrinkage and Thresholding Algorithm for Non-convex Regularized Optimization Problems*; [Lu, Tang, Yan & Lin 2016](https://doi.org/10.1109/tip.2015.2511584), *Nonconvex Nonsmooth Low Rank Minimization via Iteratively Reweighted Nuclear Norm*


### Transform-Domain Implicit Rank, `⋆_M`-Pseudoinverses, Least Squares, and `⋆_M`-Operator Norms

`PaperLib.LinearAlgebra.TubalTensor.Pseudoinverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TubalTensor/Pseudoinverse.lean) · 37 public theorems · 5 definitions · 981 lines

Transform-domain `⋆_M`-implicit rank (`implicitRank`) and its Gram-invertibility characterization, the `⋆_M`-Moore–Penrose pseudoinverse (`IsStarMMoorePenroseInverse`, `starMPinv`) with `t`-SVDM representation, normal equations, and Pythagorean `t`-linear least-squares optimality, the transform-domain `⋆_M`-operator norm (`starMOpNorm`) with mixed Frobenius submultiplicativity, reciprocal singular-value supremum formula, and pseudoinverse Frobenius stability bounds, together with `Fin 2` separation witnesses.

**Main declarations**

- `TubalArray.implicitRank`, `TubalArray.implicitRank_le_card_mul_min`, `TubalArray.implicitRank_eq_card_mul_iff_forall_rank_eq`, `TubalArray.isStarMInvertible_transpose_starM_self_iff_implicitRank_eq`: transform-domain `⋆_M`-implicit rank, sharp upper bound, and Gram `⋆_M`-invertibility equivalence.
- `TubalArray.IsStarMMoorePenroseInverse`, `TubalArray.starMPinv`, `TubalArray.isStarMMoorePenroseInverse_iff_frontalSlice`, `TubalArray.IsStarMMoorePenroseInverse.unique`, `TubalArray.isStarMMoorePenroseInverse_starMPinv`, `TubalArray.eq_starMPinv_iff`, `TubalArray.TubalFullSVD.IsTSVDM.starMPinv_eq`: `⋆_M`-Moore–Penrose inverse predicate, canonical slicewise constructor, uniqueness, and `t`-SVDM sandwich formula.
- `TubalArray.transpose_starM_self_starM_starMPinv_starM`, `TubalArray.starMPinv_transpose_starM_self_starM_transpose`, `TubalArray.starMPinv_eq_starMInv_of_isStarMInvertible`, `TubalArray.eq_starMPinv_starM_of_isStarMInvertible`, `TubalArray.transpose_starM_starMPinv_sub_eq_zero`, `TubalArray.norm_sq_starM_sub_eq_add`, `TubalArray.norm_starM_starMPinv_sub_le`: `⋆_M`-normal equations, Gram pseudoinverse identity, full-column-rank uniqueness, residual orthogonality, and Pythagorean `t`-linear least-squares optimality.
- `TubalArray.starMOpNorm`, `TubalArray.TubalFullSVD.IsTSVDM.starMOpNorm_eq_sup_diagTube`, `TubalArray.starMOpNorm_le_norm`, `TubalArray.norm_starM_le_starMOpNorm_mul_norm`, `TubalArray.starMOpNorm_starMPinv_eq_sup_inv_singularValues`, `TubalArray.singularValues_eq_zero_or_one_le_mul_of_starMOpNorm_starMPinv_le`, `TubalArray.norm_pinv_frontalSlice_mode3Prod_le_of_starMOpNorm_starMPinv_le`, `TubalArray.norm_pinv_transpose_mul_self_frontalSlice_mode3Prod_le_of_starMOpNorm_starMPinv_le`, `TubalArray.norm_starMPinv_le_of_starMOpNorm_starMPinv_le`, `TubalArray.norm_starMPinv_transpose_starM_self_le_of_starMOpNorm_starMPinv_le`, `TubalArray.norm_starMPinv_starM_le_of_starMOpNorm_starMPinv_le`, `TubalArray.norm_starMPinv_starM_le_sqrt_mul_of_starMOpNorm_starMPinv_le`: `⋆_M`-operator norm, leading singular-tube characterization, reciprocal singular-value formula, and pseudoinverse Frobenius stability bounds.

**Sources**: [Ben-Israel & Greville 2003](https://doi.org/10.1007/b97366), *Generalized Inverses: Theory and Applications*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Kilmer, Braman, Hao & Hoover 2013](https://doi.org/10.1137/110837711), *Third-Order Tensors as Operators on Matrices: A Theoretical and Computational Framework with Applications in Imaging*; [Jin, Xu, Wang & Liu 2023](https://doi.org/10.1007/s40314-023-02427-2), *The Moore–Penrose inverse of tensors via the M-product*


### Tubal Singular Value Decomposition, Rank-`k` Truncation, and `⋆_M`-Eckart–Young Optimality

`PaperLib.LinearAlgebra.TubalTensor.SVD` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TubalTensor/SVD.lean) · 73 public theorems · 15 definitions · 1,103 lines

Transform-domain third-order singular value decompositions (`TubalFullSVD`, `IsWeakTSVDM`, `IsTSVDM`, `canonicalTSVDM`), rank-one tubal outer-product expansions, rank-`k` truncations and thin subtensor factorizations, `t`-rank (`tRank`), `⋆_M`-Eckart–Young optimality under nonzero scalar multiples of orthogonal transforms, singular-core and spectral-gap truncation uniqueness, and `Fin 2` sharpness witnesses separating transform-dependent `t`-ranks and weak vs slicewise ordering.

**Main declarations**

- `TubalArray.IsRectFDiagonal`, `TubalArray.rectFDiagonal`, `TubalArray.subtensor`, `TubalArray.colSlice`, `TubalArray.tubeScalarTensor`: rectangular `f`-diagonality, spatial subtensors, single-column lateral slices, and `1 × 1 × n₃` tube scalars.
- `TubalArray.TubalFullSVD`, `TubalArray.TubalFullSVD.eval`, `TubalArray.TubalFullSVD.diagTube`, `TubalArray.TubalFullSVD.sliceSVD`, `TubalArray.TubalFullSVD.IsWeakTSVDM`, `TubalArray.TubalFullSVD.IsTSVDM`, `TubalArray.canonicalTSVDM`, `TubalArray.isTSVDM_canonicalTSVDM`, `TubalArray.exists_isTSVDM`: full `t`-SVDM factorizations, weak vs transform-slice ordering, rank-one outer-product sum, and canonical existence.
- `TubalArray.TubalFullSVD.truncateS`, `TubalArray.TubalFullSVD.truncate`, `TubalArray.tRank`, `TubalArray.TubalFullSVD.IsTSVDM.card_diagTube_ne_zero_eq_tRank`, `TubalArray.TubalFullSVD.IsTSVDM.norm_sq_sub_truncate`, `TubalArray.TubalFullSVD.IsTSVDM.norm_sub_truncate_le`, `TubalArray.TubalFullSVD.IsTSVDM.S_unique`, `TubalArray.TubalFullSVD.IsTSVDM.truncate_unique_of_gap`: truncations, `t`-rank, `⋆_M`-Eckart–Young optimality, and uniqueness theorems.

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Kernfeld, Kilmer & Aeron 2015](https://doi.org/10.1016/j.laa.2015.07.021), *Tensor–tensor products with invertible linear transforms*; [Kilmer & Martin 2010](https://doi.org/10.1016/j.laa.2010.09.020), *Factorization strategies for third-order tensors*


### Third-Order Tubal Tensors: Slices, Tubes, Mode-3 Contractions, and Frobenius Geometry

`PaperLib.LinearAlgebra.TubalTensor.TubalArray` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TubalTensor/TubalArray.lean) · 163 public theorems · 29 definitions · 1,100 lines

Foundational algebraic, multilinear, and Euclidean Hilbert-space theory of third-order tubal tensors `TubalArray n₁ n₂ n₃ α := n₁ → n₂ → n₃ → α` over arbitrary index and scalar types, supporting dot notation (`A.tube i j`, `A.frontalSlice k`, `A.transpose`, `A.IsFDiagonal`, `A.mode3Unfold`, `A.mode3Prod M`, `A.facewiseProd B`) and global Frobenius $L^2$ norm and inner product instances keeping `AddCommGroup`, `Module`, `TopologicalSpace`, and `UniformSpace` definitionally equal to `Pi`.

**Main declarations**

- `TubalArray`, `TubalArray.of`, `TubalArray.map`: carrier, extensionality, and entrywise map.
- `TubalArray.tube`, `TubalArray.ofTubes`, `TubalArray.ofTubesLinearEquiv`, `TubalArray.frontalSlice`, `TubalArray.ofFrontalSlices`, `TubalArray.ofFrontalSlicesLinearEquiv`: mode-3 tubes and frontal-slice equivalences.
- `TubalArray.transpose`, `TubalArray.transposeLinearEquiv`, `TubalArray.IsFDiagonal`, `TubalArray.fDiagonal`: slicewise transposition and `f`-diagonal tensors.
- `TubalArray.mode3Unfold`, `TubalArray.mode3Fold`, `TubalArray.mode3UnfoldLinearEquiv`, `TubalArray.colMajorFinPairEquiv`, `TubalArray.mode3UnfoldFin`, `TubalArray.mode3FoldFin`, `TubalArray.mode3Prod`, `TubalArray.facewiseProd`: mode-3 matricizations, contractions, bridge to `Matrix.modeProd`, and frontal-slice multiplication.
- `TubalArray.instSeminormedAddCommGroup`, `TubalArray.instNormedAddCommGroup`, `TubalArray.instNormedSpace`, `TubalArray.instInnerProductSpace`: canonical Frobenius $L^2$ geometry, slice decompositions, unfolding/transpose/mode-3 isometries, and submultiplicativity.

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Kilmer & Martin 2010](https://doi.org/10.1016/j.laa.2010.09.020), *Factorization strategies for third-order tensors*; [Kolda & Bader 2009](https://doi.org/10.1137/07070111x), *Tensor Decompositions and Applications*; [Kilmer, Braman, Hao & Hoover 2013](https://doi.org/10.1137/110837711), *Third-Order Tensors as Operators on Matrices: A Theoretical and Computational Framework with Applications in Imaging*


