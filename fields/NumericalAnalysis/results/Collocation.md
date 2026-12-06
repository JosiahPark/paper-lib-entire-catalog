# Collocation

Area `PaperLib.NumericalAnalysis.Collocation` of DeepMind's PaperLib: 10 modules, 464 public theorems, 82 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ChebyshevLobatto` | 74 | Chebyshev–Lobatto Spectral Collocation and Mapped Differentiation |
| `DifferentialQuadrature` | 40 | Generalized Differential Quadrature Weights, Shifted CGL Grids, and Schur Condensation |
| `FiniteHilbert` | 23 | Midpoint Collocation and Toeplitz Conditioning of the Finite Hilbert Operator |
| `IndefiniteIntegration` | 36 | Weighted Lagrange Indefinite Integration Matrices and Stenger's Eigenvalue Conjecture |
| `IteratedProjection` | 79 | Iterated and Modified Projection Methods for Second-Kind Operator Equations |
| `LegendreIndefiniteIntegration` | 9 | Gauss–Legendre Indefinite Integration Spectral Theory and Rank-Five Sharpness |
| `OperatorCollocation` | 27 | Operator- and Jet-Nonlinear Reproducing Kernel Collocation |
| `RKHSCollocation` | 72 | Reproducing Kernel Hilbert Space Collocation Methods |
| `SineCollocation` | 64 | Spectral Sine Antiderivative Space and First-Derivative Collocation Matrix |
| `SineInterpolation` | 40 | Odd Periodic Trigonometric Sine Interpolation and Finite Cotangent Sums |

### Chebyshev–Lobatto Spectral Collocation and Mapped Differentiation

`PaperLib.NumericalAnalysis.Collocation.ChebyshevLobatto` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Collocation/ChebyshevLobatto.lean) · 74 public theorems · 9 definitions · 1,270 lines

This module develops the algebraic and analytic theory of Chebyshev–Lobatto spectral collocation matrices on `[-1, 1]`, their exact discrete cosine transform (DCT) inversion, modal and physical Chebyshev–Lobatto differentiation matrices over `ℝ` and `ℂ`, mapped collocation via `C¹` monotone diffeomorphisms onto `(-1, 1)` (specializing to the hyperbolic tangent mapping `x ↦ tanh (a * x)`), and concrete non-vacuity and aliasing-failure witnesses.

**Main declarations**

- **Nodes and weights**: `Polynomial.Chebyshev.chebyshevLobattoAscNode` (`_def`, `_eq_cos`, `_mem_Icc`, `_eq_neg`, `_zero`, `_last`, `_mem_Ioo`), `Polynomial.Chebyshev.clenshawCurtisNode_last`, `Polynomial.Chebyshev.clenshawCurtisNode_rev`, `Polynomial.Chebyshev.strictMono_chebyshevLobattoAscNode`, `Polynomial.Chebyshev.injective_chebyshevLobattoAscNode`, `Polynomial.Chebyshev.lobattoEndpointWeight` (`_def`, `_zero`, `_last`, `_interior`, `_pos`, `_ne_zero`, `_rev`).
- **Evaluation & DCT matrices**: `Polynomial.Chebyshev.chebyshevEvalMatrix` (`_def`, `_apply`, `_eq_cos`), `Polynomial.Chebyshev.chebyshevDCTMatrix` (`_def`, `_apply`), `Polynomial.Chebyshev.chebyshevEvalAscMatrix` (`_def`, `_apply`, `_eq_rev`, `_eq_negOnePow_mul`), `Polynomial.Chebyshev.chebyshevDCTAscMatrix` (`_def`, `_apply`, `_eq_rev`), `Polynomial.Chebyshev.sum_two_div_lobattoEndpointWeight_mul_cos_eq_ite`, `Polynomial.Chebyshev.sum_two_div_lobattoEndpointWeight_mul_cos_mul_cos_eq_ite`, `Polynomial.Chebyshev.chebyshevDCTMatrix_mul_chebyshevEvalMatrix`, `Polynomial.Chebyshev.chebyshevEvalMatrix_mul_chebyshevDCTMatrix`, `Polynomial.Chebyshev.chebyshevDCTAscMatrix_mul_chebyshevEvalAscMatrix`, `Polynomial.Chebyshev.chebyshevEvalAscMatrix_mul_chebyshevDCTAscMatrix`, `Polynomial.Chebyshev.eq_sum_chebyshevDCTMatrix_mulVec`, `Polynomial.Chebyshev.eval_eq_sum_chebyshevDCTMatrix_mulVec`, `Polynomial.Chebyshev.eq_sum_chebyshevDCTAscMatrix_mulVec`, `Polynomial.Chebyshev.eval_eq_sum_chebyshevDCTAscMatrix_mulVec`.
- **Differentiation matrices**: `Polynomial.Chebyshev.chebyshevModalDiffMatrix` (`_def`, `_apply`, `_eq_zero_of_le`, `_eq_zero_of_even_sub`), `Polynomial.Chebyshev.derivative_T_eq_sum_modal`, `Polynomial.Chebyshev.chebyshevEvalMatrix_mulVec_chebyshevModalDiffMatrix`, `Polynomial.Chebyshev.chebyshevLobattoDiffMatrix` (`_def`), `Polynomial.Chebyshev.chebyshevLobattoAscDiffMatrix` (`_def`, `_apply_eq_rev`), `Polynomial.Chebyshev.chebyshevLobattoDiffMatrix_mulVec_eval`, `Polynomial.Chebyshev.chebyshevLobattoAscDiffMatrix_mulVec_eval`, `Polynomial.Chebyshev.chebyshevLobattoDiffMatrix_map_ofReal_mulVec_eval`, `Polynomial.Chebyshev.chebyshevLobattoAscDiffMatrix_map_ofReal_mulVec_eval`.
- **Mapped collocation & `tanh` map**: `Polynomial.Chebyshev.hasDerivAt_comp_of_hasDerivAt_inv`, `Polynomial.Chebyshev.hasDerivAt_of_comp_inv_eventuallyEq`, `Polynomial.Chebyshev.hasDerivAt_mapped_chebyshevLobattoAscDiffMatrix`, `Polynomial.Chebyshev.hasDerivAt_of_comp_inv_mapped_chebyshevLobattoAscDiffMatrix`, `Polynomial.Chebyshev.hasDerivAt_comp_of_hasDerivAt_inv_complex`, `Polynomial.Chebyshev.hasDerivAt_of_comp_inv_eventuallyEq_complex`, `Polynomial.Chebyshev.hasDerivAt_of_comp_inv_mapped_chebyshevLobattoAscDiffMatrix_complex`, `Polynomial.Chebyshev.hasDerivAt_tanh_mul`, `Polynomial.Chebyshev.hasDerivAt_tanh_mul_div_cosh_sq`, `Polynomial.Chebyshev.strictMono_tanh_mul`, `Polynomial.Chebyshev.bijOn_tanh_mul`, `Polynomial.Chebyshev.range_tanh_mul`, `Polynomial.Chebyshev.tanh_mul_artanh_div`, `Polynomial.Chebyshev.artanh_tanh_mul_div`, `Polynomial.Chebyshev.hasDerivAt_tanh_mul_at_artanh_div`, `Polynomial.Chebyshev.hasDerivAt_tanh_mapped_chebyshevLobattoAscDiffMatrix`, `Polynomial.Chebyshev.hasDerivAt_tanh_mapped_chebyshevLobattoAscDiffMatrix_complex`.
- **Witnesses**: `Polynomial.Chebyshev.chebyshevLobattoDiffMatrix_two_T_two`, `Polynomial.Chebyshev.chebyshevLobattoDiffMatrix_two_explicit_witness`, `Polynomial.Chebyshev.chebyshevLobattoDiffMatrix_one_X_sq_ne_derivative`, `Polynomial.Chebyshev.hasDerivAt_tanh_mapped_witness`.

**Literature-linked results**

- *theorem, exact match* — Exact discrete orthogonality and DCT inversion on Chebyshev-Lobatto grids, modal-to-nodal similarity of Chebyshev differentiation matrices, and polynomial derivative exactness. (74 declarations; Trefethen 2000; Shen, Tang & Wang 2011; Weideman & Trefethen 1988; Welfert 1997)

**Sources**: [Trefethen 2000](https://doi.org/10.1137/1.9780898719598), *Spectral Methods in MATLAB*; [Shen, Tang & Wang 2011](https://doi.org/10.1007/978-3-540-71041-7), *Spectral Methods: Algorithms, Analysis and Applications*; [Mason & Handscomb 2002](https://doi.org/10.1201/9781420036114), *Chebyshev Polynomials*; [Welfert 1997](https://doi.org/10.1137/s0036142993295545), *Generation of Pseudospectral Differentiation Matrices I*; [Weideman & Trefethen 1988](https://doi.org/10.1137/0725072), *The Eigenvalues of Second-Order Spectral Differentiation Matrices*


### Generalized Differential Quadrature Weights, Shifted CGL Grids, and Schur Condensation

`PaperLib.NumericalAnalysis.Collocation.DifferentialQuadrature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Collocation/DifferentialQuadrature.lean) · 40 public theorems · 7 definitions · 996 lines

This module develops the algebraic and numerical-analytic theory of Generalized Differential Quadrature (GDQ) methods on arbitrary injective stencils and shifted Chebyshev--Gauss--Lobatto (CGL) grids, extending `PaperLib.Analysis.OrthogonalPolynomials.ChebyshevLobatto`, `PaperLib.NumericalAnalysis.FiniteDifference.Stencil`, and `PaperLib.LinearAlgebra.Matrix.SchurComplement`:

1. **Shifted CGL grids on `[a, b]` (`Polynomial.Chebyshev.shiftedCglNode`)**: affine map of `Polynomial.Chebyshev.cglNode N` to `[a, b]`, endpoint attainment (`a` and `b`), the `[0, L]` cosine formula `L / 2 * (1 - Real.cos (k / (N - 1) * Real.pi))`, strict monotonicity, injectivity, and interval containment.
2. **Shu--Richards / Quan--Chang GDQ weighting matrices (`NumericalAnalysis.gdqWeightMatrix`)**: explicit recursive construction from nodal products `gdqNodalProduct` and negative off-diagonal row sums, together with the fundamental equivalence theorem `NumericalAnalysis.gdqWeightMatrix_eq_fornbergDiffMatrix` identifying `gdqWeightMatrix x m` with `fornbergDiffMatrix x m` on every injective stencil `x : ι → K` over any field `K`. This transfers power/product/commutativity laws, univariate polynomial exactness, zero positive-order row sums, and affine scaling covariance to `shiftedCglNode a b N`.
3. **Two-dimensional Kronecker GDQ differential operators**: `NumericalAnalysis.gdqDiffX`, `NumericalAnalysis.gdqDiffY`, `NumericalAnalysis.gdqDiffXY`, and `NumericalAnalysis.gdqBiharmonic`, with exact matrix-vector stencil actions, directional commutativity, separable and general bivariate `MvPolynomial` differentiation exactness, and exact discrete biharmonic action.
4. **Schur-complement static condensation**: `NumericalAnalysis.exists_boundary_iff_schurComplement` and `NumericalAnalysis.det_fromBlocks_sub_diagonal_eq_schurComplement`, reducing coupled interior-boundary collocation eigenvalue systems to `Matrix.genSchurComplement₂₂`.
5. **Non-vacuity and sharpness witnesses**: explicit 3-node CGL matrix verification, sign-sharpness showing that omitting the minus sign in the GDQ diagonal sum violates constant annihilation, and a concrete `2 × 2` block Schur-complement condensation eigenvalue witness.

**Main declarations**

- `Polynomial.Chebyshev.shiftedCglNode`, `Polynomial.Chebyshev.shiftedCglNode_def`, `Polynomial.Chebyshev.shiftedCglNode_apply`, `Polynomial.Chebyshev.shiftedCglNode_zero_left`, `Polynomial.Chebyshev.shiftedCglNode_zero`, `Polynomial.Chebyshev.shiftedCglNode_last`, `Polynomial.Chebyshev.strictMono_shiftedCglNode`, `Polynomial.Chebyshev.injective_shiftedCglNode`, `Polynomial.Chebyshev.shiftedCglNode_mem_Icc`, `Polynomial.Chebyshev.shiftedCglNode_interior_mem_Ioo`.
- `NumericalAnalysis.gdqNodalProduct`, `NumericalAnalysis.gdqWeightMatrix`, `NumericalAnalysis.gdqWeightMatrix_zero`, `NumericalAnalysis.gdqWeightMatrix_one_apply_ne`, `NumericalAnalysis.gdqWeightMatrix_one_apply_self`, `NumericalAnalysis.gdqWeightMatrix_succ_apply_ne`, `NumericalAnalysis.gdqWeightMatrix_succ_apply_self`, `NumericalAnalysis.gdqWeightMatrix_eq_fornbergDiffMatrix`, `NumericalAnalysis.gdqWeightMatrix_one_pow`, `NumericalAnalysis.gdqWeightMatrix_mul`, `NumericalAnalysis.gdqWeightMatrix_commute`, `NumericalAnalysis.gdqWeightMatrix_mulVec_eval`, `NumericalAnalysis.gdqWeightMatrix_row_sum_pos`, `NumericalAnalysis.gdqWeightMatrix_shiftedCglNode`.
- `NumericalAnalysis.gdqDiffX`, `NumericalAnalysis.gdqDiffY`, `NumericalAnalysis.gdqDiffXY`, `NumericalAnalysis.gdqBiharmonic`, `NumericalAnalysis.gdqDiffX_mulVec`, `NumericalAnalysis.gdqDiffY_mulVec`, `NumericalAnalysis.gdqDiffXY_mulVec`, `NumericalAnalysis.gdqDiffX_commute_gdqDiffY`, `NumericalAnalysis.gdqDiffXY_mulVec_eval_prod`, `NumericalAnalysis.gdqDiffXY_mulVec_mvPoly`, `NumericalAnalysis.gdqBiharmonic_mulVec`.
- `NumericalAnalysis.exists_boundary_iff_schurComplement`, `NumericalAnalysis.det_fromBlocks_sub_diagonal_eq_schurComplement`.
- `NumericalAnalysis.gdqWeightMatrix_cgl_three_witness`, `NumericalAnalysis.gdqWeightMatrix_pos_diag_sharpness_witness`, `NumericalAnalysis.schurCondensation_fin_one_witness`.

**Literature-linked results**

- *theorem, exact match* — Explicit off-diagonal and zero-row-sum diagonal formulas for first- and higher-order GDQ weight matrices, polynomial differentiation exactness, and clamped boundary Schur condensation. (40 declarations; Bellman, Kashef & Casti 1972; Welfert 1997; Trefethen 2000)

**Sources**: [Trefethen 2000](https://doi.org/10.1137/1.9780898719598), *Spectral Methods in MATLAB*; [Shen, Tang & Wang 2011](https://doi.org/10.1007/978-3-540-71041-7), *Spectral Methods: Algorithms, Analysis and Applications*; [Bellman, Kashef & Casti 1972](https://doi.org/10.1016/0021-9991(72)90089-7), *Differential quadrature: A technique for the rapid solution of nonlinear partial differential equations*; [Welfert 1997](https://doi.org/10.1137/s0036142993295545), *Generation of Pseudospectral Differentiation Matrices I*


### Midpoint Collocation and Toeplitz Conditioning of the Finite Hilbert Operator

`PaperLib.NumericalAnalysis.Collocation.FiniteHilbert` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Collocation/FiniteHilbert.lean) · 23 public theorems · 2 definitions · 756 lines

This module develops the uniform midpoint collocation discretization of `(I - i H_s) u = b` on `(-s, s)`:

- **Midpoint collocation nodes**: `Complex.midpointNode s J j = -s + (j + 1 / 2) * (2 * s / J)`, their interior inclusion in `Set.Ioo (-s) s`, uniform spacing, strict monotonicity, and scale-invariant quadrature ratio `(2 * s / J) / (x_j - x_ℓ) = (j - ℓ)⁻¹`.
- **Scale-free collocation matrix**: `Matrix.finiteHilbertCollocation J` with entries `1` on the diagonal and `-I / (π * (j - ℓ))` off the diagonal.
- **Exact sawtooth Toeplitz quadratic-form representation**: `star u ⬝ᵥ (finiteHilbertCollocation J *ᵥ u) = (2 * π²)⁻¹ * ∫ θ in 0..(2 * π), θ * ‖∑ j, u_j e^{-i j θ}‖²`.
- **Spectral enclosure, positive definiteness, unique solvability, and polynomial conditioning**: Hermitian symmetry, strict positive definiteness of both `finiteHilbertCollocation J` and `2 • 1 - finiteHilbertCollocation J`, invertibility, nonzero determinant, unique solvability of `finiteHilbertCollocation J *ᵥ u = b`, Rayleigh bounds `(2 * J)⁻¹ ‖u‖₂² ≤ Re(uᴴ A_J u) ≤ 2 ‖u‖₂²` for `1 ≤ J`, inverse stability `‖u‖₂ ≤ 2 * J * ‖b‖₂`, and the `J = 2` benchmark evaluation.

**Main declarations**

- `Complex.midpointNode`, `Complex.midpointNode_mem_Ioo`, `Complex.midpointNode_sub_midpointNode`, `Complex.step_div_midpointNode_sub`
- `Matrix.finiteHilbertCollocation`, `Matrix.dotProduct_mulVec_finiteHilbertCollocation`, `Matrix.integral_norm_trigPoly_sq`
- `Matrix.isHermitian_finiteHilbertCollocation`, `Matrix.posDef_finiteHilbertCollocation`, `Matrix.posDef_two_smul_one_sub_finiteHilbertCollocation`
- `Matrix.isUnit_finiteHilbertCollocation`, `Matrix.det_finiteHilbertCollocation_ne_zero`, `Matrix.existsUnique_mulVec_finiteHilbertCollocation`
- `Matrix.le_re_dotProduct_mulVec_finiteHilbertCollocation`, `Matrix.re_dotProduct_mulVec_finiteHilbertCollocation_le`, `Matrix.sqrt_sum_norm_sq_le_of_mulVec_finiteHilbertCollocation`, `Matrix.finiteHilbertCollocation_two_ne_one_and_det`

**Literature-linked results**

- *theorem, close match* — Scale invariance, Hermitian symmetry, trigonometric-polynomial Parseval quadratic-form bounds, and uniform eigenvalue/condition-number bounds for finiteHilbertCollocation. (23 declarations; Kress 1999; Atkinson 1997)

**Sources**: [Kress 1999](https://doi.org/10.1007/978-1-4612-0559-3), *Linear Integral Equations*; [Atkinson 1997](https://doi.org/10.1017/cbo9780511626340), *The Numerical Solution of Integral Equations of the Second Kind*


### Weighted Lagrange Indefinite Integration Matrices and Stenger's Eigenvalue Conjecture

`PaperLib.NumericalAnalysis.Collocation.IndefiniteIntegration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Collocation/IndefiniteIntegration.lean) · 36 public theorems · 7 definitions · 865 lines

Flags: states conjecture(s)

Develops the collocation theory of weighted Lagrange forward and backward indefinite integration matrices on bounded real intervals, establishes their exact algebraic, scaling, and reflection isospectrality identities, formulates Stenger's open spectral positivity conjecture for orthogonal polynomial zeros, and proves unconditional spectral positivity in ranks `n = 1` and `n = 2` for arbitrary positive weights.

**Main declarations**

- **Definitions**: `Collocation.quadWeight`, `Collocation.indefIntMatrixPos`, `Collocation.indefIntMatrixNeg`, `Collocation.revPermMatrix`, `Collocation.HasPositiveRealSpectrum`, `Collocation.StengerEigenvalueConjectureFor`, `Collocation.StengerEigenvalueConjecture`.
- **Structural, scaling, and reflection identities**: `Collocation.indefIntMatrixPos_add_indefIntMatrixNeg`, `Collocation.indefIntMatrixPos_mulVec_one`, `Collocation.indefIntMatrixNeg_mulVec_one`, `Collocation.indefIntMatrixPos_affine`, `Collocation.indefIntMatrixNeg_affine`, `Collocation.indefIntMatrixPos_affine_const_one`, `Collocation.indefIntMatrixNeg_affine_const_one`, `Collocation.revPermMatrix_mul_revPermMatrix`, `Collocation.revPermMatrix_mul_indefIntMatrixPos_mul_revPermMatrix`, `Collocation.charpoly_indefIntMatrixNeg_eq`, `Collocation.spectrum_indefIntMatrixNeg_eq`.
- **Spectral positivity infrastructure and low-rank theorems**: `Collocation.hasPositiveRealSpectrum_iff_charpoly`, `Collocation.hasPositiveRealSpectrum_iff_forall_eigenvector`, `Collocation.isUnit_of_hasPositiveRealSpectrum`, `Collocation.hasPositiveRealSpectrum_fin_one_iff`, `Collocation.hasPositiveRealSpectrum_fin_two_of_trace_pos_of_det_pos`, `Collocation.hasPositiveRealSpectrum_fin_three_of_routhHurwitz`, `Collocation.hasPositiveRealSpectrum_indefIntMatrixPos_one`, `Collocation.hasPositiveRealSpectrum_indefIntMatrixNeg_one`, `Collocation.hasPositiveRealSpectrum_indefIntMatrixPos_two`, `Collocation.hasPositiveRealSpectrum_indefIntMatrixNeg_two`, `Collocation.stengerEigenvalueConjectureFor_one`, `Collocation.stengerEigenvalueConjectureFor_two`.

**Literature-linked results**

- *conjecture, exact match* — Open Stenger eigenvalue conjecture at rank n asserting strict right half-plane spectral positivity of both forward and backward weighted Lagrange indefinite integration matrices at the zeros of the n-th orthogonal polynomial. (1 declaration; Gautschi & Hairer 2019; Stenger 1993)
- *conjecture, exact match* — Open all-rank Stenger eigenvalue conjecture asserting StengerEigenvalueConjectureFor n for every n >= 1. (1 declaration; Gautschi & Hairer 2019; Stenger 1993)
- *theorem, exact match* — Rank-one sum decomposition A^+ + A^-, affine interval scaling, reflection conjugation similarity and spectral equality, Routh-Hurwitz low-rank criteria, and unconditional proofs of StengerEigenvalueConjectureFor 1 and 2. (36 declarations; Gautschi & Hairer 2019; Stenger 1993)

**Sources**: [Stenger 1993](https://doi.org/10.1007/978-1-4612-2706-9), *Numerical Methods Based on Sinc and Analytic Functions*; [Golub & Meurant 2009](https://doi.org/10.1515/9781400833887), *Matrices, Moments and Quadrature with Applications*; [Mason & Handscomb 2002](https://doi.org/10.1201/9781420036114), *Chebyshev Polynomials*; [Gautschi & Hairer 2019](https://doi.org/10.1186/s13660-019-2107-6), *On conjectures of Stenger in the theory of orthogonal polynomials*; [Mason 1993](https://doi.org/10.1016/0377-0427(93)90148-5), *Chebyshev polynomials of the second, third and fourth kinds in approximation, indefinite integration, and integral transforms*


### Iterated and Modified Projection Methods for Second-Kind Operator Equations

`PaperLib.NumericalAnalysis.Collocation.IteratedProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Collocation/IteratedProjection.lean) · 79 public theorems · 11 definitions · 1,411 lines

Flags: 2 formalization caveats

Operator-theoretic foundations of projection (collocation), Sloan iterated projection, Kulkarni modified projection, and iterated modified projection methods for linear operator equations of the second kind `(I - K) φ = f`.

**Main declarations**

- Operators and resolvent lifts: `IntegralEquation.kulkarniModifiedOp`, `IntegralEquation.kulkarniModifiedOp_def`, `IntegralEquation.kulkarniModifiedOp_apply`, `IntegralEquation.sub_kulkarniModifiedOp`, `IntegralEquation.id_sub_kulkarniModifiedOp_sub_id_sub`, `IntegralEquation.nystromResolventLift`, `IntegralEquation.nystromResolventLift_def`, `IntegralEquation.nystromResolventLift_apply`, `IntegralEquation.nystromResolventLift_comp_id_sub`, `IntegralEquation.id_sub_comp_nystromResolventLift`, `IntegralEquation.isUnit_id_sub_comp_of_isUnit_id_sub_comp_swap`, `IntegralEquation.inverse_id_sub_comp_eq_nystromResolventLift`, `IntegralEquation.sloanResolvent`, `IntegralEquation.sloanResolvent_def`, `IntegralEquation.sloanResolvent_apply`, `IntegralEquation.sloanResolvent_eq_nystromResolventLift`, `IntegralEquation.sloanResolvent_comp_id_sub`, `IntegralEquation.id_sub_comp_sloanResolvent`, `IntegralEquation.isUnit_id_sub_comp_comm`, `IntegralEquation.inverse_id_sub_comp_eq_sloanResolvent`.
- Exact algebraic residual identities and norm estimates: `IntegralEquation.proj_eq_self_of_colloc`, `IntegralEquation.proj_sloan_eq_colloc`, `IntegralEquation.sloan_sub_comp_proj_eq`, `IntegralEquation.id_sub_proj_comp_colloc_error`, `IntegralEquation.id_sub_comp_proj_sloan_error`, `IntegralEquation.sub_iteratedKulkarni_eq_apply_sub`, `IntegralEquation.id_sub_kulkarniModifiedOp_error`, `IntegralEquation.id_sub_iteratedKulkarni_error`, `IntegralEquation.norm_nystromResolventLift_le`, `IntegralEquation.norm_sloanResolvent_le`, `IntegralEquation.norm_inverse_id_sub_comp_le`, `IntegralEquation.norm_sub_colloc_le_of_left_inv`, `IntegralEquation.norm_sub_colloc_le`, `IntegralEquation.norm_sub_sloan_le_of_left_inv`, `IntegralEquation.norm_sub_sloan_le`, `IntegralEquation.norm_sub_sloan_le_of_isUnit_proj_comp`, `IntegralEquation.norm_sub_kulkarniModified_le_of_left_inv`, `IntegralEquation.norm_sub_kulkarniModified_le`, `IntegralEquation.norm_sub_iteratedKulkarni_le_of_left_inv`, `IntegralEquation.norm_sub_iteratedKulkarni_le`.
- Banach-space eventual stability, solution extractors, and uniform error bounds: `IntegralEquation.collocationApprox`, `IntegralEquation.sloanIteratedApprox`, `IntegralEquation.kulkarniModifiedApprox`, `IntegralEquation.iteratedKulkarniApprox`, `IntegralEquation.existsUnique_eq_of_isUnit`, `IntegralEquation.existsUnique_collocation_of_isUnit`, `IntegralEquation.existsUnique_kulkarniModified_of_isUnit`, `IntegralEquation.eventually_isUnit_id_sub_proj_comp`, `IntegralEquation.eventually_isUnit_id_sub_comp_proj`, `IntegralEquation.exists_eventually_norm_inverse_id_sub_proj_comp_le`, `IntegralEquation.exists_eventually_norm_inverse_id_sub_comp_proj_le`, `IntegralEquation.eventually_isUnit_id_sub_kulkarniModifiedOp`, `IntegralEquation.exists_eventually_norm_inverse_id_sub_kulkarniModifiedOp_le`, `IntegralEquation.eventually_existsUnique_collocation`, `IntegralEquation.eventually_collocationApprox_spec`, `IntegralEquation.eventually_proj_collocationApprox`, `IntegralEquation.eventually_proj_sloanIteratedApprox`, `IntegralEquation.eventually_sloanIteratedApprox_spec`, `IntegralEquation.eventually_existsUnique_kulkarniModified`, `IntegralEquation.eventually_kulkarniModifiedApprox_spec`, `IntegralEquation.exists_eventually_norm_sub_collocationApprox_le`, `IntegralEquation.exists_eventually_norm_sub_sloanIteratedApprox_le`, `IntegralEquation.exists_eventually_norm_sub_kulkarniModifiedApprox_le`, `IntegralEquation.eventually_norm_sub_iteratedKulkarniApprox_le`, `IntegralEquation.exists_eventually_norm_sub_iteratedKulkarniApprox_le`.
- Two-dimensional Euclidean witness: `IntegralEquation.twoDimProjCLM`, `IntegralEquation.twoDimKernelCLM`, `IntegralEquation.twoDimProjCLM_comp_self`, `IntegralEquation.exists_twoDim_iteratedProjection_witness`.

**Literature-linked results**

- *theorem, exact match* — Exact Nystrom resolvent-lift invertibility equivalences, residual and superconvergence error factorizations for Sloan iterated and Kulkarni modified projection approximations, and 2D non-vacuity witnesses. (79 declarations; Sloan 1976; Kulkarni 2003; Atkinson 1997)

**Sources**: [Atkinson 1997](https://doi.org/10.1017/cbo9780511626340), *The Numerical Solution of Integral Equations of the Second Kind*; [Kress 1999](https://doi.org/10.1007/978-1-4612-0559-3), *Linear Integral Equations*; [Sloan 1976](https://doi.org/10.1090/s0025-5718-1976-0474802-4), *Improvement by Iteration for Compact Operator Equations*; [Kulkarni 2003](https://doi.org/10.1017/s0004972700037916), *A superconvergence result for solutions of compact operator equations*


### Gauss–Legendre Indefinite Integration Spectral Theory and Rank-Five Sharpness

`PaperLib.NumericalAnalysis.Collocation.LegendreIndefiniteIntegration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Collocation/LegendreIndefiniteIntegration.lean) · 9 public theorems · 8 definitions · 1,271 lines

Establishes the all-order Gauss–Legendre skew-decomposition identity, closed right half-plane spectral localization (`0 ≤ z.re`), all-order nonsingularity of both forward and backward Gauss–Legendre indefinite integration matrices, unconditional strict spectral positivity in ranks `1`, `2`, and `3`, and an explicit rank-five equidistant-node sharpness counterexample showing that Stenger's spectral positivity fails without the orthogonal polynomial node distribution.

**Main declarations**

- **Gauss–Legendre spectral theory**: `Collocation.gaussLegendreWeight_mul_indefIntMatrixPos_add`, `Collocation.re_nonneg_mem_spectrum_legendre_indefIntMatrixPos`, `Collocation.isUnit_legendre_indefIntMatrixPos`, `Collocation.isUnit_legendre_indefIntMatrixNeg`, `Collocation.hasPositiveRealSpectrum_legendre_indefIntMatrixPos_one`, `Collocation.hasPositiveRealSpectrum_legendre_indefIntMatrixPos_two`, `Collocation.hasPositiveRealSpectrum_legendre_indefIntMatrixPos_three`, `Collocation.hasPositiveRealSpectrum_legendre_indefIntMatrixNeg_three`.
- **Sharpness counterexample**: `Collocation.exists_nodes_not_hasPositiveRealSpectrum`.

**Literature-linked results**

- *theorem, exact match* — Gauss-Legendre weight-matrix skew-decomposition, nonnegative real part of all eigenvalues and nonsingularity in all orders, unconditional strict spectral positivity for n = 1, 2, 3, and non-orthogonal node counterexample. (9 declarations; Gautschi & Hairer 2019; Stenger 1993)

**Sources**: [Stenger 1993](https://doi.org/10.1007/978-1-4612-2706-9), *Numerical Methods Based on Sinc and Analytic Functions*; [Golub & Meurant 2009](https://doi.org/10.1515/9781400833887), *Matrices, Moments and Quadrature with Applications*; [Gautschi & Hairer 2019](https://doi.org/10.1186/s13660-019-2107-6), *On conjectures of Stenger in the theory of orthogonal polynomials*


### Operator- and Jet-Nonlinear Reproducing Kernel Collocation

`PaperLib.NumericalAnalysis.Collocation.OperatorCollocation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Collocation/OperatorCollocation.lean) · 27 public theorems · 4 definitions · 488 lines

Extends the rank-adaptive reproducing kernel Hilbert space collocation framework of `PaperLib.NumericalAnalysis.Collocation.RKHSCollocation` from zero-order Nemytskii nonlinearities `M x (u x)` to general operator and differential-jet nonlinearities `N : H₁ → Ω → ℝ` solving `(L u) x = N u x` (such as convection-reaction equations with first-derivative nonlinearities `N u x = F (x, u x, (D u) x)` where `D : H₁ →L[ℝ] H₃` maps into a reproducing kernel Hilbert space `H₃` over `Ω`):

1. **Joint evaluation and jet continuity**: `continuous_rkhs_eval_uncurry` and `continuous_uncurry_jet1` show that `(v, x) ↦ F (x, v x, (D v) x)` is jointly continuous on `H₁ × Ω` whenever `RKHS.kerFun H₁`, `RKHS.kerFun H₃`, and `F` are continuous.
2. **Unconditional exact series**: `opCollocTrunc`, `hasSum_opColloc_series`, `tendsto_opCollocTrunc`, `tendstoUniformly_opCollocTrunc_of_compactSpace`, and `norm_sq_sub_opCollocTrunc_eq_tsum` expand any solution of `(L u) x = N u x` without assuming linear independence of `collocAtom L pts`.
3. **Rank-adaptive iterative jet collocation**: `opIterApprox`, `opIterSeed`, `opIterCoeff`, `tendsto_opIterApprox_of_norm_bounded_of_pivot_subseq`, and `tendstoUniformly_opIterApprox_eq_unique_of_compactSpace_of_pivot_subseq` establish norm and uniform convergence from norm-boundedness and pivot accumulation alone.

**Main declarations**

- `RKHSCollocation.continuous_rkhs_eval_uncurry`
- `RKHSCollocation.continuous_uncurry_jet1`
- `RKHSCollocation.opCollocTrunc`
- `RKHSCollocation.hasSum_opColloc_series`
- `RKHSCollocation.tendsto_opCollocTrunc`
- `RKHSCollocation.tendstoUniformly_opCollocTrunc_of_compactSpace`
- `RKHSCollocation.norm_sq_sub_opCollocTrunc_eq_tsum`
- `RKHSCollocation.opIterApprox`
- `RKHSCollocation.opIterSeed`
- `RKHSCollocation.opIterCoeff`
- `RKHSCollocation.norm_sq_opIterApprox_eq_sum`
- `RKHSCollocation.monotone_norm_opIterApprox`
- `RKHSCollocation.tendsto_opIterApprox_of_norm_bounded_of_pivot_subseq`
- `RKHSCollocation.tendsto_opIterApprox_eq_unique_of_pivot_subseq`
- `RKHSCollocation.tendstoUniformly_opIterApprox_eq_unique_of_compactSpace_of_pivot_subseq`
- `RKHSCollocation.tendsto_opIterApprox_of_norm_bounded`

**Literature-linked results**

- *theorem, close match* — Joint evaluation/jet continuity in RKHSs, exact norm and compact-uniform series convergence of opCollocTrunc, and norm/uniform convergence of iterative operator collocation. (27 declarations; Wendland 2004; Paulsen & Raghupathi 2016)

**Sources**: [Wendland 2004](https://doi.org/10.1017/cbo9780511617539), *Scattered Data Approximation*; [Paulsen & Raghupathi 2016](https://doi.org/10.1017/cbo9781316219232), *An Introduction to the Theory of Reproducing Kernel Hilbert Spaces*


### Reproducing Kernel Hilbert Space Collocation Methods

`PaperLib.NumericalAnalysis.Collocation.RKHSCollocation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Collocation/RKHSCollocation.lean) · 72 public theorems · 15 definitions · 1,446 lines

Flags: 2 formalization caveats

Collocation test atoms, explicit rank-adaptive lower-triangular Gram–Schmidt coefficients, Hilbert-basis completeness, unconditional exact series representations with monotone remainder decay, diagonal evaluation continuity versus pointwise-only unboundedness, and rank-adaptive iterative nonlinear collocation convergence (together with sharpness counterexamples) for operator equations `(L u) x = M x (u x)` between real scalar reproducing kernel Hilbert spaces.

**Main declarations**

- Test atoms: `RKHSCollocation.collocAtom`, `RKHSCollocation.inner_collocAtom_right`, `RKHSCollocation.inner_collocAtom_left`, `RKHSCollocation.collocAtom_apply`.
- Rank-adaptive triangular Gram–Schmidt & Hilbert basis: `RKHSCollocation.collocProjCoeff`, `RKHSCollocation.collocNormFactor`, `RKHSCollocation.collocTriCoeff`, `RKHSCollocation.collocTriCoeff_eq_zero_of_normFactor_left`, `RKHSCollocation.collocTriCoeff_eq_zero_of_normFactor_right`, `RKHSCollocation.collocNormFactor_eq_norm_gramSchmidt`, `RKHSCollocation.collocNormFactor_sq_eq`, `RKHSCollocation.collocNormFactor_pos`, `RKHSCollocation.gramSchmidtNormed_eq_sum_collocTriCoeff`, `RKHSCollocation.collocBasis`, `RKHSCollocation.collocBasis_eq_zero_iff`, `RKHSCollocation.orthonormal_collocBasis`, `RKHSCollocation.orthogonal_span_collocAtom_eq_bot`, `RKHSCollocation.collocHilbertBasis`, `RKHSCollocation.inner_collocBasis_eq_sum_collocTriCoeff`.
- Unconditional exact series & tail decay: `RKHSCollocation.collocTrunc`, `RKHSCollocation.hasSum_colloc_series`, `RKHSCollocation.tendsto_collocTrunc`, `RKHSCollocation.tendstoUniformly_collocTrunc`, `RKHSCollocation.tendstoUniformly_collocTrunc_of_compactSpace`, `RKHSCollocation.norm_sq_sub_collocTrunc_succ`, `RKHSCollocation.hasSum_sq_colloc_series_tail`, `RKHSCollocation.norm_sq_sub_collocTrunc_eq_tsum`, `RKHSCollocation.collocTailError`, `RKHSCollocation.norm_sq_collocTailError_eq_tsum`, `RKHSCollocation.norm_collocTailError_succ_le`, `RKHSCollocation.antitone_norm_collocTailError`, `RKHSCollocation.tendsto_norm_collocTailError`.
- Diagonal continuity & counterexample: `RKHSCollocation.tendsto_apply_comp_of_tendsto_norm`, `RKHSCollocation.tendsto_comp_apply_of_tendsto_norm`, `RKHSCollocation.tendsto_comp_apply_pred_of_tendsto_norm`, `RKHSCollocation.diagUnitKernel`, `RKHSCollocation.exists_tendsto_pointwise_unbounded_norm`.
- Rank-adaptive iterative scheme, convergence, sharpness & witness: `RKHSCollocation.iterApprox`, `RKHSCollocation.iterSeed`, `RKHSCollocation.iterCoeff`, `RKHSCollocation.norm_sq_iterApprox_succ`, `RKHSCollocation.monotone_norm_iterApprox`, `RKHSCollocation.exists_strictMono_tendsto_of_denseRange`, `RKHSCollocation.tendsto_iterApprox_of_norm_bounded_of_pivot_subseq`, `RKHSCollocation.tendsto_iterApprox_eq_unique_of_pivot_subseq`, `RKHSCollocation.tendstoUniformly_iterApprox_eq_unique_of_pivot_subseq`, `RKHSCollocation.tendstoUniformly_iterApprox_eq_unique_of_compactSpace_of_pivot_subseq`, `RKHSCollocation.tendsto_iterApprox_of_norm_bounded`, `RKHSCollocation.tendsto_iterApprox_eq_unique`, `RKHSCollocation.tendstoUniformly_iterApprox_eq_unique`, `RKHSCollocation.tendstoUniformly_iterApprox_eq_unique_of_compactSpace`, `RKHSCollocation.constUnitKernel`, `RKHSCollocation.exists_constKernel_iterApprox_not_tendsto_solution`, `RKHSCollocation.szegoRealKernel`, `RKHSCollocation.exists_rkhs_collocation_witness`.

**Literature-linked results**

- *theorem, close match* — Adjoint reproducing identities, dense-sampling completeness, unconditional Pythagorean/Parseval remainder formulas, norm and compact-uniform convergence of iterative RKHS collocation, and pointwise-unboundedness sharpness. (75 declarations; Wendland 2004; Paulsen & Raghupathi 2016; Larsson, Lehto, Heryudono & Fornberg 2013)

**Sources**: [Wendland 2004](https://doi.org/10.1017/cbo9780511617539), *Scattered Data Approximation*; [Paulsen & Raghupathi 2016](https://doi.org/10.1017/cbo9781316219232), *An Introduction to the Theory of Reproducing Kernel Hilbert Spaces*; Rudin 1991, *Functional Analysis*; [Wendland 2001](https://doi.org/10.1093/imanum/21.1.285), *Local polynomial reproduction and moving least squares approximation*; [Larsson, Lehto, Heryudono & Fornberg 2013](https://doi.org/10.1137/120899108), *Stable Computation of Differentiation Matrices and Scattered Node Stencils Based on Gaussian Radial Basis Functions*


### Spectral Sine Antiderivative Space and First-Derivative Collocation Matrix

`PaperLib.NumericalAnalysis.Collocation.SineCollocation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Collocation/SineCollocation.lean) · 64 public theorems · 12 definitions · 1,101 lines

This module develops the discrete sine and cosine transform matrices, the symmetric positive definite spectral inverse Dirichlet Laplacian `Θ_m` and its explicit inverse `Λ_m`, the second-order trigonometric antiderivative triple `(ṽ_M, ũ_M, z̃_M)`, bijective parameter-to-grid recovery on the half-period grid `[0, b]`, the interior second-derivative collocation relation, the `(M + 1) × (M + 1)` spectral first-derivative collocation matrix with closed-form cotangent and tangent entries, and concrete harmonic-exactness, kernel-asymmetry, and parity-sharpness benchmarks.

**Main declarations**

- **Discrete sine/cosine matrices and spectral inverse Dirichlet Laplacian**: `SineCollocation.rawSineMatrix`, `SineCollocation.isSymm_rawSineMatrix`, `SineCollocation.dstOneMatrix_eq_sqrt_smul_rawSineMatrix`, `SineCollocation.rawSineMatrix_mul_self`, `SineCollocation.rawCosineMatrix`, `SineCollocation.isSymm_rawCosineMatrix`, `SineCollocation.sineInvLaplacianMatrix`, `SineCollocation.sineLaplacianMatrix`, `SineCollocation.isSymm_sineInvLaplacianMatrix`, `SineCollocation.isSymm_sineLaplacianMatrix`, `SineCollocation.sineInvLaplacianMatrix_mul_sineLaplacianMatrix`, `SineCollocation.sineLaplacianMatrix_mul_sineInvLaplacianMatrix`, `SineCollocation.isUnit_sineInvLaplacianMatrix`, `SineCollocation.sineInvLaplacianMatrix_inv`, `SineCollocation.posDef_sineInvLaplacianMatrix`.
- **Trigonometric antiderivative space and spectral first-derivative matrix**: `SineCollocation.trigAntiderivDeriv2`, `SineCollocation.trigAntiderivDeriv`, `SineCollocation.trigAntiderivVal`, `SineCollocation.contDiff_trigAntiderivDeriv2`, `SineCollocation.contDiff_trigAntiderivDeriv`, `SineCollocation.contDiff_trigAntiderivVal`, `SineCollocation.hasDerivAt_trigAntiderivVal`, `SineCollocation.hasDerivAt_trigAntiderivDeriv`, `SineCollocation.halfGridNode`, `SineCollocation.recoverSlope`, `SineCollocation.recoverSineCoeff`, `SineCollocation.trigAntiderivVal_recover_eq`, `SineCollocation.existsUnique_trigAntiderivVal_halfGridNode`, `SineCollocation.sineInvLaplacianMatrix_mulVec_trigAntiderivDeriv2`, `SineCollocation.cosSinModeSum`, `SineCollocation.spectralFirstDerivMatrix`, `SineCollocation.trigAntiderivDeriv_halfGridNode_eq_mulVec`, `SineCollocation.spectralFirstDerivMatrix_mulVec_ones`, `SineCollocation.det_spectralFirstDerivMatrix`, `SineCollocation.spectralFirstDerivMatrix_mulVec_halfGridNode`.
- **Closed-form entries and benchmarks**: `SineCollocation.spectralFirstDerivMatrix_zero_zero`, `SineCollocation.spectralFirstDerivMatrix_zero_of_pos_of_lt`, `SineCollocation.spectralFirstDerivMatrix_zero_last`, `SineCollocation.spectralFirstDerivMatrix_of_pos_of_lt_zero`, `SineCollocation.spectralFirstDerivMatrix_of_pos_of_lt_of_pos_of_lt`, `SineCollocation.spectralFirstDerivMatrix_of_pos_of_lt_last`, `SineCollocation.spectralFirstDerivMatrix_last_zero`, `SineCollocation.spectralFirstDerivMatrix_last_of_pos_of_lt`, `SineCollocation.spectralFirstDerivMatrix_last_last`, `SineCollocation.spectralFirstDerivMatrix_mulVec_sin_mode`, `SineCollocation.spectralFirstDerivMatrix_two_mulVec_sin`, `SineCollocation.spectralFirstDerivMatrix_four_mulVec_sin`, `SineCollocation.cotPairKernel_eight_two_one_ne_one_two`, `SineCollocation.sum_alt_mul_tan_ne_sum_mul_cot_three`.

**Literature-linked results**

- *theorem, close match* — Orthogonality and exact inversion of DST-I and sineLaplacianMatrix, bijective grid-value parameter recovery, and exact collocation differentiation of the trigonometric antiderivative space. (64 declarations; Shen, Tang & Wang 2011; Trefethen 2000; Weideman & Trefethen 1988)

**Sources**: [Shen, Tang & Wang 2011](https://doi.org/10.1007/978-3-540-71041-7), *Spectral Methods: Algorithms, Analysis and Applications*; [Trefethen 2000](https://doi.org/10.1137/1.9780898719598), *Spectral Methods in MATLAB*; [Weideman & Trefethen 1988](https://doi.org/10.1137/0725072), *The Eigenvalues of Second-Order Spectral Differentiation Matrices*


### Odd Periodic Trigonometric Sine Interpolation and Finite Cotangent Sums

`PaperLib.NumericalAnalysis.Collocation.SineInterpolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Collocation/SineInterpolation.lean) · 40 public theorems · 7 definitions · 761 lines

Flags: 1 formalization caveat

This module develops closed-form cotangent and tangent identities for linearly weighted discrete sine and cosine-sine sums, existence and uniqueness of odd `2 * b`-periodic sine trigonometric interpolants on equispaced grids, and `C^∞` plateau cut-off functions and odd periodic extensions from `[0, b]` to `ℝ`.

**Main declarations**

- **Pole-guarded cotangent and finite-sum identities**: `SineCollocation.cotZero`, `SineCollocation.cotZero_def`, `SineCollocation.cotZero_of_not_int_mul_pi`, `SineCollocation.cotZero_int_mul_pi`, `SineCollocation.cotZero_zero`, `SineCollocation.cotZero_neg`, `SineCollocation.cotZero_eq_cot_of_sin_ne_zero`, `SineCollocation.sin_pi_mul_div_two_mul_pos`, `SineCollocation.cos_pi_mul_div_two_mul_pos`, `SineCollocation.sum_mul_sin_eq_cot`, `SineCollocation.sum_Ico_mul_sin_eq_cot`, `SineCollocation.sum_alt_mul_sin_eq_tan`, `SineCollocation.sum_alt_mul_sin_eq_tan_of_even`, `SineCollocation.sum_alt_mul_tan_eq_sum_mul_cot`, `SineCollocation.cotPairKernel`, `SineCollocation.cotPairKernel_def`, `SineCollocation.cotPairKernel_self`, `SineCollocation.sum_mul_cos_mul_sin_eq_cotPairKernel`.
- **Odd periodic sine interpolation and smooth cut-off extension**: `SineCollocation.sinePoly`, `SineCollocation.sinePoly_def`, `SineCollocation.sinePoly_apply`, `SineCollocation.odd_sinePoly`, `SineCollocation.periodic_sinePoly`, `SineCollocation.contDiff_sinePoly`, `SineCollocation.oddPeriodicGridNode`, `SineCollocation.oddSineInterpCoeff`, `SineCollocation.oddSineInterpCoeff_eq_sum_univ`, `SineCollocation.oddSineInterpCoeff_eq_halfGrid`, `SineCollocation.oddSineInterpCoeff_eq_posHalfGrid`, `SineCollocation.sinePoly_oddSineInterpCoeff_eq`, `SineCollocation.existsUnique_sinePoly_interp_of_odd_periodic`, `SineCollocation.smoothCutoff`, `SineCollocation.contDiff_smoothCutoff`, `SineCollocation.smoothCutoff_eq_one_of_mem_Icc`, `SineCollocation.smoothCutoff_eq_zero_of_le`, `SineCollocation.smoothCutoff_eq_zero_of_ge`, `SineCollocation.oddPeriodicExtend`, `SineCollocation.periodic_oddPeriodicExtend`, `SineCollocation.oddPeriodicExtend_eq_of_mem_Icc`, `SineCollocation.odd_oddPeriodicExtend`.

**Literature-linked results**

- *theorem, close match* — Exact cotangent and tangent identities for linearly weighted discrete sine sums, existence and uniqueness of odd periodic sine interpolants, and smoothness of cutoff odd periodic extensions. (40 declarations; Shen, Tang & Wang 2011; Trefethen 2000)

**Sources**: [Shen, Tang & Wang 2011](https://doi.org/10.1007/978-3-540-71041-7), *Spectral Methods: Algorithms, Analysis and Applications*; [Trefethen 2000](https://doi.org/10.1137/1.9780898719598), *Spectral Methods in MATLAB*; [Trefethen 2013](https://openalex.org/W253307310), *Approximation Theory and Approximation Practice*


