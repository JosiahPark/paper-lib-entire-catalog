# Mimo Capacity

Area `PaperLib.InformationTheory.MimoCapacity` of DeepMind's PaperLib: 12 modules, 308 public theorems, 54 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 17 | Positive Log-Determinant Calculus, Concavity, Hadamard Bounds, and Rank-One Updates |
| `CdsFixedPoint` | 52 | Couillet–Debbah–Silverstein Fixed-Point Systems via Yates Interference Theory |
| `ComplexGaussianMatrix` | 14 | Standard Complex Gaussian Random Vectors, Matrices, Quadratic-Form Moments, and Efron–Stein |
| `ComplexGaussianStein` | 29 | Real-Gaussian Coordinates, Weichselberger Pushforwards, and Matrix Inversion Calculus |
| `DeterministicEquivalent` | 15 | Couillet–Debbah–Silverstein Deterministic Equivalents and Non-Asymptotic Error Bounds |
| `ParaxialDFT` | 20 | Paraxial Phase-Modulated DFT Channels and Spatial Selectivity |
| `ResolventCalculus` | 47 | Deterministic Rank-1 Resolvent Calculus and Positive-Semidefinite Trace Bounds |
| `ResolventConcentration` | 9 | Leave-One-Out Resolvent Concentration and Deterministic Equivalent Error Bounds |
| `Waterfilling` | 45 | MIMO Gaussian Waterfilling Capacity and Cardinality–Power Upper Bound |
| `Weichselberger` | 37 | Weichselberger Multi-User MIMO Channels and Optimal Transmit Eigenvectors |
| `WeichselbergerAsymptotics` | 8 | Asymptotic Couillet–Debbah–Silverstein Convergence for Weichselberger MIMO Channels |
| `Yates` | 15 | Yates Standard Interference Calculus and Fixed-Point Convergence |

### Positive Log-Determinant Calculus, Concavity, Hadamard Bounds, and Rank-One Updates

`PaperLib.InformationTheory.MimoCapacity.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/MimoCapacity/Basic.lean) · 17 public theorems · 1 definitions · 553 lines

This module develops the positive log-determinant `Matrix.posLogDet M = Real.log (1 + M).det.re` for square complex matrices `M`, providing the matrix-analytic toolkit underlying Gaussian MIMO mutual information and waterfilling capacity.

**Main declarations**

- `Matrix.posLogDet`: principal real log-determinant `Real.log (1 + M).det.re`, with `Matrix.posLogDet_def`, `Matrix.posLogDet_zero`, and `Matrix.posLogDet_diagonal`.
- `Matrix.PosSemidef.one_add_posDef`, `Matrix.PosSemidef.im_det_one_add_eq_zero`, `Matrix.PosSemidef.posLogDet_nonneg`, and `Matrix.PosSemidef.posLogDet_le_re_trace`: positivity, nonnegativity of `posLogDet M`, and the linear trace upper bound `posLogDet M ≤ Re Tr M`.
- `Matrix.PosSemidef.posLogDet_mul_conjTranspose_comm`: Sylvester / Weinstein–Aronszajn commutativity `posLogDet (X * Q * Xᴴ) = posLogDet (CFC.sqrt Q * Xᴴ * X * CFC.sqrt Q)`.
- `Matrix.PosDef.re_det_le_prod_diag` and `Matrix.PosSemidef.posLogDet_diagonal_mul_le`: Hadamard determinant and diagonal log-determinant inequalities.
- `Matrix.PosDef.log_re_det_le_add_re_trace`, `Matrix.PosSemidef.posLogDet_sandwich_le`, and `Matrix.posLogDet_finset_avg_le`: first-order tangent majorization for `log det` and concavity of `posLogDet` on the positive-semidefinite cone.
- `Matrix.PosSemidef.re_dotProduct_inv_one_add_nonneg`, `Matrix.PosSemidef.posLogDet_add_vecMulVec_self_star`, and `Matrix.PosSemidef.inv_one_add_add_vecMulVec_eq`: rank-one log-determinant increment and Sherman–Morrison inverse update.
- `Matrix.exists_posLogDet_witness`: concrete `Fin 2` complex Hermitian witness verifying `posLogDet`, Hadamard's inequality, and the rank-one updates.

**Literature-linked results**

- *theorem, close match* — Strict positivity and realness of det(I + M) on positive-semidefinite matrices, Sylvester determinant commutativity, Hadamard diagonal upper bound, concavity of log det(I + M), and rank-one Sherman-Morrison-Woodbury determinant updates. (17 declarations; Horn & Johnson 2013)

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Tse & Viswanath 2005](https://doi.org/10.1017/cbo9780511807213), *Fundamentals of Wireless Communication*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Couillet–Debbah–Silverstein Fixed-Point Systems via Yates Interference Theory

`PaperLib.InformationTheory.MimoCapacity.CdsFixedPoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/MimoCapacity/CdsFixedPoint.lean) · 52 public theorems · 16 definitions · 1,457 lines

This module develops deterministic-equivalent fixed-point theory for both the diagonalized and general positive-semidefinite Couillet–Debbah–Silverstein (CDS) multi-user MIMO systems, proving global existence, uniqueness, and Picard/cyclic convergence via Yates standard interference functions (`InformationTheory.IsYatesStandardInterference`).

**Main declarations**

- **Diagonal CDS system**: `InformationTheory.cdsGain`, `InformationTheory.cdsDiagPsi`, `InformationTheory.cdsRMat`, `InformationTheory.cdsPsiMat`, `InformationTheory.CdsActiveCol`, `InformationTheory.cdsExtendActive`, `InformationTheory.cdsInterference`, `InformationTheory.isYates_cdsInterference`, `InformationTheory.cdsDiagFixedPoint`, `InformationTheory.cdsDiagPsiFixedPoint`, `InformationTheory.existsUnique_cdsDiagFixedPoint`, `InformationTheory.cdsDiagStep`, `InformationTheory.tendsto_cdsDiagPicard`, and `InformationTheory.tendsto_cdsDiagCyclic`.
- **General-PSD CDS system**: `InformationTheory.cdsXiGeneral`, `InformationTheory.cdsPsiGeneral`, `InformationTheory.cdsPsiGeneral_eq_trace`, `InformationTheory.cdsPsiGeneral_nonneg`, `InformationTheory.cdsPsiGeneral_antitone`, `InformationTheory.cdsPsiGeneral_scalable_lower`, `InformationTheory.cdsPsiGeneral_continuousOn`, `InformationTheory.cdsPsiGeneral_eq_of_diagonal`, `InformationTheory.cdsGammaMap`, `InformationTheory.isYates_cdsGammaMap`, `InformationTheory.cdsGammaFixedPoint`, `InformationTheory.cdsPsiFixedPoint`, `InformationTheory.existsUnique_cdsGammaFixedPoint`, `InformationTheory.cdsGammaStep`, `InformationTheory.tendsto_cdsPicard`, `InformationTheory.tendsto_cdsCyclic_prod`, `InformationTheory.cdsGammaFixedPoint_eq_of_diagonal`, and `InformationTheory.cdsPsiFixedPoint_eq_of_diagonal`.
- **Concrete `Fin 2` witness**: `InformationTheory.exists_cdsFixedPoint_witness`.

**Literature-linked results**

- *theorem, close match* — Yates standard-interference verification, global existence and uniqueness of the diagonal CDS fixed point, and Picard/cyclic iteration convergence. (28 declarations; Couillet, Debbah & Silverstein 2011)
- *theorem, close match* — Global existence, uniqueness, Picard/cyclic convergence, and diagonal reduction for the general-PSD Couillet-Debbah-Silverstein fixed-point system. (24 declarations; Lu, Gao & Xiao 2016)

**Sources**: [Couillet, Debbah & Silverstein 2011](https://doi.org/10.1109/tit.2011.2133151), *A Deterministic Equivalent for the Analysis of Correlated MIMO Multiple Access Channels*; [Lu, Gao & Xiao 2016](https://doi.org/10.1109/tit.2016.2573309), *Free Deterministic Equivalents for the Analysis of MIMO Multiple Access Channel*; [Couillet & Debbah 2011](https://doi.org/10.1017/cbo9780511994746), *Random Matrix Methods for Wireless Communications*


### Standard Complex Gaussian Random Vectors, Matrices, Quadratic-Form Moments, and Efron–Stein

`PaperLib.InformationTheory.MimoCapacity.ComplexGaussianMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/MimoCapacity/ComplexGaussianMatrix.lean) · 14 public theorems · 2 definitions · 682 lines

This module defines the standard proper complex Gaussian vector and matrix probability measures, establishes column independence, marginal column laws, diagonal unitary invariance, and unitary matrix-vector invariance, computes exact quadratic-form first and second moments, and provides an update-invariant Efron–Stein variance inequality on finite product probability spaces.

**Main declarations**

- `ProbabilityTheory.standardComplexGaussianVectorMeasure` and `ProbabilityTheory.standardComplexGaussianVectorMeasure_def`: the centered standard proper complex Gaussian probability measure `properComplexGaussianMeasure 0 1` on `r → ℂ`.
- `ProbabilityTheory.standardComplexGaussianMatrixMeasure` and `ProbabilityTheory.standardComplexGaussianMatrixMeasure_def`: the standard complex Gaussian random matrix probability measure on `Matrix r c ℂ` with i.i.d. standard complex Gaussian columns.
- `ProbabilityTheory.iIndepFun_cols_standardComplexGaussianMatrixMeasure` and `ProbabilityTheory.hasLaw_col_standardComplexGaussianMatrixMeasure`: mutual independence and standard complex Gaussian marginal law of the columns of a standard complex Gaussian matrix.
- `ProbabilityTheory.map_mul_diagonal_standardComplexGaussianMatrixMeasure` and `ProbabilityTheory.map_unitary_mulVec_standardComplexGaussianVectorMeasure`: invariance under right multiplication by diagonal unitary matrices and left multiplication by unitary matrices.
- `ProbabilityTheory.integrable_dotProduct_mulVec_standardComplexGaussianVector`, `ProbabilityTheory.integrable_norm_sq_dotProduct_mulVec_standardComplexGaussianVector`, `ProbabilityTheory.integral_dotProduct_mulVec_standardComplexGaussianVector`, `ProbabilityTheory.integral_norm_sq_dotProduct_mulVec_sub_trace`, and `ProbabilityTheory.integral_re_dotProduct_mulVec_sq_le`: integrability, trace expectation `E[zᴴ M z] = Tr M`, Hermitian variance `E[‖zᴴ M z - Tr M‖²] = Re Tr (M²)`, and positive-semidefinite second-moment bound `E[(Re (zᴴ M z))²] ≤ 2 (Re Tr M)²`.
- `ProbabilityTheory.variance_pi_le_of_update_invariant`: Efron–Stein variance upper bound on finite product probability spaces using coordinate-update-invariant comparison functions.
- `ProbabilityTheory.exists_complexGaussianMatrix_witness`: concrete `2 × 2` complex Hermitian witness verifying the trace expectation, quadratic-form variance, and second-moment bound.

**Literature-linked results**

- *theorem, close match* — Column independence, unitary invariance, and exact first and second quadratic-form moments E[zᴴ M z] = Tr M and E[|zᴴ M z - Tr M|²] = Tr(M Mᴴ) for proper complex Gaussian vectors. (13 declarations; Couillet & Debbah 2011)
- *theorem, close match* — Efron-Stein coordinate-resampling variance upper bound on finite product probability spaces. (1 declaration; Efron & Stein 1981)

**Sources**: [Couillet & Debbah 2011](https://doi.org/10.1017/cbo9780511994746), *Random Matrix Methods for Wireless Communications*; [Efron & Stein 1981](https://doi.org/10.1214/aos/1176345462), *The Jackknife Estimate of Variance*; [Tse & Viswanath 2005](https://doi.org/10.1017/cbo9780511807213), *Fundamentals of Wireless Communication*


### Real-Gaussian Coordinates, Weichselberger Pushforwards, and Matrix Inversion Calculus

`PaperLib.InformationTheory.MimoCapacity.ComplexGaussianStein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/MimoCapacity/ComplexGaussianStein.lean) · 29 public theorems · 4 definitions · 598 lines

This module connects standard proper complex Gaussian vectors and multi-user Weichselberger channel samples to finite products of real standard Gaussian coordinates `(X + i Y) / √2`, establishes Fréchet and scalar differentiation rules and `C^m` smoothness for matrix inversion `x ↦ (B x)⁻¹`, and records a concrete `Fin 2` witness.

**Main declarations**

- `InformationTheory.complexGaussianRealPi`, `InformationTheory.complexGaussianRealPi_def`, and `InformationTheory.isProbabilityMeasure_complexGaussianRealPi`: product of independent real standard Gaussian laws `N(0, 1)` indexed by `ι × Bool`.
- `InformationTheory.realPairToComplex`, `InformationTheory.realPairToComplex_apply`, `InformationTheory.realPairToComplex_re`, `InformationTheory.realPairToComplex_im`, `InformationTheory.realPairToComplex_zero`, `InformationTheory.realPairToComplex_add`, `InformationTheory.realPairToComplex_sub`, `InformationTheory.realPairToComplex_neg`, `InformationTheory.realPairToComplex_smul`, `InformationTheory.continuous_realPairToComplex`, `InformationTheory.measurable_realPairToComplex`, `InformationTheory.realPairToComplexCLM`, `InformationTheory.coe_realPairToComplexCLM`, `InformationTheory.realPairToComplexCLM_apply`, and `InformationTheory.map_realPairToComplex_eq_standardComplexGaussianVectorMeasure`: real-Gaussian coordinate map `(X + i Y) / √2`, continuous `ℝ`-linear map, and pushforward identity to `ProbabilityTheory.standardComplexGaussianVectorMeasure`.
- `InformationTheory.realToWeichselberger`, `InformationTheory.realToWeichselberger_apply`, `InformationTheory.realToWeichselberger_zero`, `InformationTheory.realToWeichselberger_add`, `InformationTheory.realToWeichselberger_sub`, `InformationTheory.realToWeichselberger_neg`, `InformationTheory.realToWeichselberger_smul`, `InformationTheory.continuous_realToWeichselberger`, `InformationTheory.measurable_realToWeichselberger`, and `InformationTheory.map_realToWeichselberger_eq`: flat real-Gaussian coordinate representation for multi-user Weichselberger channel matrices and pushforward identity to `Measure.pi` of `ProbabilityTheory.standardComplexGaussianMatrixMeasure`.
- `InformationTheory.hasFDerivAt_matrix_inv`, `InformationTheory.fderiv_matrix_inv_apply`, `InformationTheory.hasDerivAt_matrix_inv`, `InformationTheory.deriv_matrix_inv`, and `InformationTheory.contDiff_matrix_inv`: Fréchet derivative, pointwise Fréchet evaluation, scalar derivative, and `C^m` smoothness rules for matrix inversion `x ↦ (B x)⁻¹`.
- `InformationTheory.exists_complexGaussianStein_witness`: concrete `Fin 2` witness verifying the real-coordinate Gaussian pushforwards, positive-definite resolvent invertibility, matrix inversion derivative, and smoothness.

**Literature-linked results**

- *theorem, close match* — Measure-preserving pushforward from independent real N(0, 1) coordinates to proper complex Gaussian vectors and Weichselberger channel samples, together with Fréchet/C^m differentiation of matrix inversion. (29 declarations; Couillet & Debbah 2011)

**Sources**: [Couillet & Debbah 2011](https://doi.org/10.1017/cbo9780511994746), *Random Matrix Methods for Wireless Communications*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Couillet–Debbah–Silverstein Deterministic Equivalents and Non-Asymptotic Error Bounds

`PaperLib.InformationTheory.MimoCapacity.DeterministicEquivalent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/MimoCapacity/DeterministicEquivalent.lean) · 15 public theorems · 4 definitions · 1,340 lines

This module defines the Couillet–Debbah–Silverstein (CDS) deterministic equivalent ergodic sum-rate functionals for multi-user Weichselberger MIMO multiple-access channels under both joint decoding and independent decoding, proves nonnegativity and exact diagonal specialization, establishes a non-asymptotic fixed-point resolvent trace concentration error bound by combining rank-1 resolvent concentration with Yates weighted $\ell^1$ contraction, and provides concrete `Fin 2` numerical witnesses and a dependent-entry counterexample under standard Lean axioms.

**Main declarations**

- **General-PSD and diagonalized joint deterministic equivalents**: `InformationTheory.cdsJointDE`, `InformationTheory.cdsJointDE_def`, `InformationTheory.cdsJointDE_zero_cov`, `InformationTheory.cdsJointDE_nonneg`, `InformationTheory.cdsJointDiagDE`, `InformationTheory.cdsJointDiagDE_def`, `InformationTheory.cdsJointDiagDE_zero_power`, `InformationTheory.cdsJointDE_eq_diag`, and `InformationTheory.cdsJointDiagDE_nonneg`.
- **Independent-decoding deterministic equivalents**: `InformationTheory.cdsIndepUserDE`, `InformationTheory.cdsIndepUserDE_def`, `InformationTheory.cdsIndepUserDE_zero_cov`, `InformationTheory.cdsIndepSumDE`, `InformationTheory.cdsIndepSumDE_def`, `InformationTheory.cdsIndepSumDE_zero_cov`, and `InformationTheory.cdsIndepSumDE_eq_expanded`.
- **Non-asymptotic fixed-point resolvent trace concentration error bound**: `InformationTheory.abs_re_trace_mul_rank1Psi_inv_sub_rank1Resolvent_fixedPoint_le`.
- **Concrete `Fin 2` witness and dependent-entry counterexample**: `InformationTheory.exists_deterministicEquivalent_witness` and `InformationTheory.exists_dependent_entry_de_counterexample`.

**Literature-linked results**

- *theorem, close match* — Nonnegativity, diagonal specialization, and non-asymptotic fixed-point resolvent trace concentration error bounds via Yates weighted ℓ¹ contraction. (15 declarations; Couillet, Debbah & Silverstein 2011)

**Sources**: [Couillet, Debbah & Silverstein 2011](https://doi.org/10.1109/tit.2011.2133151), *A Deterministic Equivalent for the Analysis of Correlated MIMO Multiple Access Channels*; [Couillet & Debbah 2011](https://doi.org/10.1017/cbo9780511994746), *Random Matrix Methods for Wireless Communications*


### Paraxial Phase-Modulated DFT Channels and Spatial Selectivity

`PaperLib.InformationTheory.MimoCapacity.ParaxialDFT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/MimoCapacity/ParaxialDFT.lean) · 20 public theorems · 1 definitions · 1,105 lines

Paraxial phase-modulated discrete Fourier transform (DFT) channel matrices $$H_{m,n} = c \exp\!\bigl(i(\alpha m^2 + \beta m n + \gamma n^2)\bigr)$$ modelling line-of-sight MIMO arrays with quadratic wavefront curvature and linear spatial phase progression, Rayleigh-spacing unitarity ($H H^* = \|c\|^2 N I_N$ at $\beta = \pm 2\pi / N$), flat Gram eigenvalue spectra, exact waterfilling capacity $N \log_2(1 + \mathrm{snr}\,\|c\|^2)$, eigenvalue and capacity scaling laws under complex scalar multiplication, strict uniqueness of the equal-gain maximizer in the high-SNR regime $\mathrm{snr}\,\bar{g} \ge 4$, and strict spatial selectivity showing that mismatched half-Rayleigh spacing $\beta_{\mathrm{mis}} = \pi / N$ incurs strictly lower capacity than Rayleigh-spaced arrays for all $N \ge 2$.

**Main declarations**

- Paraxial phase-modulated DFT matrix and Gram kernel: `InformationTheory.paraxialPhaseMatrix`, `InformationTheory.paraxialPhaseMatrix_def`, `InformationTheory.paraxialPhaseMatrix_apply`, `InformationTheory.paraxialPhaseMatrix_smul`, `InformationTheory.paraxialPhaseMatrix_mul_conjTranspose_apply`, `InformationTheory.sum_exp_I_mul_eq_zero`.
- Rayleigh-spacing unitarity and capacity: `InformationTheory.paraxialPhaseMatrix_mul_conjTranspose_eq_smul`, `InformationTheory.gramEigenvalues_paraxialPhaseMatrix`, `InformationTheory.trace_paraxialPhaseMatrix_mul_conjTranspose`, `InformationTheory.waterfillCapacity_const`, `InformationTheory.mimoWaterfillCapacity_paraxialPhaseMatrix`, `InformationTheory.mimoWaterfillCapacity_paraxialPhaseMatrix_eq_upperBound`.
- Rescaling laws, high-SNR equal-gain uniqueness, and spatial selectivity: `InformationTheory.gramEigenvalues_smul`, `InformationTheory.waterfillCapacity_smul`, `InformationTheory.mimoWaterfillCapacity_smul`, `InformationTheory.waterfillCapacity_le_of_sum_eq`, `InformationTheory.waterfillCapacity_eq_iff_of_high_snr`, `InformationTheory.mimoWaterfillCapacity_eq_iff_of_high_snr`, `InformationTheory.paraxialPhaseMatrix_mismatched_mul_conjTranspose_ne_zero`, `InformationTheory.not_forall_gramEigenvalues_paraxialPhaseMatrix_mismatched`, `InformationTheory.mimoWaterfillCapacity_paraxialPhaseMatrix_mismatched_lt`.

**Literature-linked results**

- *theorem, close match* — Rayleigh-spacing orthogonality H H* = ‖c‖² N I_N at β = ±2π/N, flat Gram spectrum, exact capacity N log₂(1 + snr ‖c‖²), high-SNR equal-gain uniqueness, and strict suboptimality at half-Rayleigh spacing. (20 declarations; Tse & Viswanath 2005)

**Sources**: [Tse & Viswanath 2005](https://doi.org/10.1017/cbo9780511807213), *Fundamentals of Wireless Communication*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*


### Deterministic Rank-1 Resolvent Calculus and Positive-Semidefinite Trace Bounds

`PaperLib.InformationTheory.MimoCapacity.ResolventCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/MimoCapacity/ResolventCalculus.lean) · 47 public theorems · 4 definitions · 1,085 lines

This module develops deterministic positive-semidefinite matrix inequalities, rank-1 covariance and resolvent definitions, Sherman–Morrison rank-1 update formulas, leave-one-out trace perturbation bounds, and resolvent difference decompositions underlying large-system deterministic equivalents for multi-user MIMO channels.

**Main declarations**

- `InformationTheory.posSemidef_smul_real`, `InformationTheory.posSemidef_sub_smul_one_of_inv_le`, `InformationTheory.posSemidef_mul_self_le`, `InformationTheory.re_trace_nonneg_of_posSemidef`, `InformationTheory.posSemidef_trace_mul_nonneg`, `InformationTheory.posSemidef_trace_conjTranspose_mul_le`, `InformationTheory.posSemidef_le_trace_smul_one`, `InformationTheory.re_trace_le_of_posSemidef_le`, `InformationTheory.re_trace_mul_le_smul_of_posSemidef_le`, `InformationTheory.re_trace_mul_le_mul_trace_of_posSemidef`, `InformationTheory.norm_mulVec_le_of_posSemidef_le`, `InformationTheory.norm_trace_mul_posSemidef_le`: positive-semidefinite Loewner and trace inequalities.
- `InformationTheory.rank1Cov`, `InformationTheory.rank1Psi`, `InformationTheory.rank1Resolvent`, `InformationTheory.rank1ResolventWithout`: rank-1 covariance, deterministic-equivalent matrix, full resolvent, and leave-one-out resolvent.
- `InformationTheory.rank1ResolventWithout_sub_rank1Resolvent_eq` and `InformationTheory.rank1Resolvent_mulVec_eq`: exact Sherman–Morrison rank-1 outer-product and vector updates.
- `InformationTheory.abs_re_trace_mul_rank1ResolventWithout_sub_le`: leave-one-out trace difference bound `t⁻¹ * Ra.trace.re`.
- `InformationTheory.rank1Psi_inv_sub_rank1Resolvent_eq` and `InformationTheory.trace_mul_rank1Psi_inv_sub_rank1Resolvent_eq`: exact resolvent difference decompositions.
- `InformationTheory.exists_resolventCalculus_witness`: concrete `Fin 2` witness.

**Literature-linked results**

- *theorem, close match* — Positive-semidefinite trace inequalities, Sherman-Morrison rank-1 resolvent identity, leave-one-out trace perturbation bound ≤ t⁻¹, and resolvent-difference decomposition. (47 declarations; Couillet, Debbah & Silverstein 2011)

**Sources**: [Couillet, Debbah & Silverstein 2011](https://doi.org/10.1109/tit.2011.2133151), *A Deterministic Equivalent for the Analysis of Correlated MIMO Multiple Access Channels*; [Couillet & Debbah 2011](https://doi.org/10.1017/cbo9780511994746), *Random Matrix Methods for Wireless Communications*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Leave-One-Out Resolvent Concentration and Deterministic Equivalent Error Bounds

`PaperLib.InformationTheory.MimoCapacity.ResolventConcentration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/MimoCapacity/ResolventConcentration.lean) · 9 public theorems · 0 definitions · 1,478 lines

This module establishes non-asymptotic probabilistic concentration inequalities and deterministic equivalent error bounds for rank-1 random matrix resolvents under independent standard proper complex Gaussian vector factors, building on the deterministic Sherman–Morrison calculus in `PaperLib.InformationTheory.MimoCapacity.ResolventCalculus`:

1. **Quadratic-form concentration and Efron–Stein variance bounds**: second-moment and first-moment bounds for leave-one-out complex Gaussian quadratic forms around their trace expectations, and $O(N^{-1})$ Efron–Stein variance bounds for resolvent trace functionals.
2. **Non-asymptotic trace concentration and expected-trace error bounds**: operator-norm-weighted leave-one-out trace bounds, zero-mean centering of leave-one-out quadratic forms with deterministic multipliers, $L^2$ and $L^1$ concentration of the Sherman–Morrison denominator scalars around the expected trace, and explicit $O(c_M N^{-1/2})$ bounds on `‖∫ h, (M * ((rank1Psi t R p eTilde)⁻¹ - rank1Resolvent t A p h)).trace ∂μ_h‖`.

**Main declarations**

- `InformationTheory.integral_norm_sq_dotProduct_mulVec_sub_trace_general`: exact second moment `(Kᴴ * K).trace.re` for a centered complex Gaussian quadratic form with arbitrary `K`.
- `InformationTheory.integral_norm_sq_dotProduct_mulVec_rank1ResolventWithout_le`: leave-one-out complex Gaussian quadratic-form concentration bound `t⁻¹ ^ 2 * (R b * R b).trace.re`.
- `InformationTheory.integral_norm_dotProduct_mulVec_mul_rank1ResolventWithout_le`: weighted leave-one-out quadratic-form first-moment concentration bound.
- `InformationTheory.variance_re_trace_mul_rank1Resolvent_le`: Efron–Stein variance bound on `h ↦ (Ra * rank1Resolvent t A p h).trace.re`.
- `InformationTheory.abs_re_trace_mul_rank1ResolventWithout_sub_le_of_le`: operator-norm leave-one-out trace perturbation bound `t⁻¹ * cR`.
- `InformationTheory.integral_dotProduct_mulVec_rank1ResolventWithout_sub_trace_eq_zero`: zero expectation of centered leave-one-out quadratic forms with arbitrary deterministic matrix `D`.
- `InformationTheory.integral_norm_sq_sub_mean_trace_rank1Resolvent_le` and `InformationTheory.integral_norm_sub_mean_trace_rank1Resolvent_le`: $L^2$ and $L^1$ concentration of `q b h` around `eTilde b`.
- `InformationTheory.norm_integral_trace_mul_rank1Psi_inv_sub_rank1Resolvent_le`: non-asymptotic bound on `‖∫ h, (M * ((rank1Psi t R p eTilde)⁻¹ - rank1Resolvent t A p h)).trace ∂μ_h‖`.

**Literature-linked results**

- *theorem, close match* — Leave-one-out complex Gaussian quadratic-form moment bounds and O(N^(-1/2)) expected-trace error bounds between the random rank-1 resolvent and its deterministic equivalent. (8 declarations; Couillet, Debbah & Silverstein 2011)
- *theorem, close match* — O(N⁻¹) Efron-Stein variance bound for linear trace functionals of random rank-1 resolvents. (1 declaration; Efron & Stein 1981)

**Sources**: [Couillet, Debbah & Silverstein 2011](https://doi.org/10.1109/tit.2011.2133151), *A Deterministic Equivalent for the Analysis of Correlated MIMO Multiple Access Channels*; [Efron & Stein 1981](https://doi.org/10.1214/aos/1176345462), *The Jackknife Estimate of Variance*; [Couillet & Debbah 2011](https://doi.org/10.1017/cbo9780511994746), *Random Matrix Methods for Wireless Communications*


### MIMO Gaussian Waterfilling Capacity and Cardinality–Power Upper Bound

`PaperLib.InformationTheory.MimoCapacity.Waterfilling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/MimoCapacity/Waterfilling.lean) · 45 public theorems · 8 definitions · 921 lines

Flags: 3 formalization caveats

Waterfilling power allocation across parallel Gaussian subchannels, existence and uniqueness of the waterlevel via the Intermediate Value Theorem and strict monotonicity above threshold, Karush–Kuhn–Tucker global optimality of waterfilling, Hermitian Gram matrix spectral capacity for complex MIMO channels $H \in \mathbb{C}^{N \times N}$, and the sharp branch-wise upper bound $$C_{\mathrm{WF}}(H, \mathrm{snr}) \le \max_{1 \le \rho \le N} \rho \log_2\!\left(1 + \frac{\mathrm{snr}}{\rho} \cdot \frac{N^2}{\rho}\right)$$ under the Frobenius trace constraint $\mathrm{Tr}(H H^*) \le N^2$, together with exact branch attainability and full-degrees-of-freedom collapse to $N \log_2(1 + \mathrm{snr})$ in the high-SNR regime $\mathrm{snr} \ge 4$.

**Main declarations**

- Power allocation: `InformationTheory.waterfillPower`, `InformationTheory.waterfillPower_def`, `InformationTheory.waterfillPower_apply`, `InformationTheory.waterfillPower_nonneg`, `InformationTheory.waterfillPower_eq_zero_of_nonpos`, `InformationTheory.waterfillPower_of_nonpos_level`, `InformationTheory.waterfillPower_pos_iff`, `InformationTheory.monotone_waterfillPower`, `InformationTheory.continuous_waterfillPower`.
- Total power and waterlevel: `InformationTheory.waterfillTotalPower`, `InformationTheory.waterfillTotalPower_def`, `InformationTheory.waterfillTotalPower_apply`, `InformationTheory.waterfillTotalPower_nonneg`, `InformationTheory.waterfillTotalPower_of_nonpos`, `InformationTheory.continuous_waterfillTotalPower`, `InformationTheory.monotone_waterfillTotalPower`, `InformationTheory.existsUnique_waterfillLevel`, `InformationTheory.waterfillLevel`, `InformationTheory.waterfillLevel_def`, `InformationTheory.waterfillLevel_of_nonpos`, `InformationTheory.waterfillLevel_eq_zero_of_nonpos_gains`, `InformationTheory.waterfillLevel_nonneg`, `InformationTheory.waterfillLevel_pos`, `InformationTheory.waterfillTotalPower_waterfillLevel`, `InformationTheory.waterfillLevel_unique`.
- Capacity and Gram spectrum: `InformationTheory.waterfillCapacity`, `InformationTheory.waterfillCapacity_def`, `InformationTheory.waterfillCapacity_of_nonpos`, `InformationTheory.waterfillCapacity_nonneg`, `InformationTheory.gramEigenvalues`, `InformationTheory.gramEigenvalues_def`, `InformationTheory.gramEigenvalues_apply`, `InformationTheory.mimoWaterfillCapacity`, `InformationTheory.mimoWaterfillCapacity_def`, `InformationTheory.mimoWaterfillCapacity_of_nonpos`, `InformationTheory.mimoWaterfillCapacity_nonneg`, `InformationTheory.gramEigenvalues_nonneg`, `InformationTheory.sum_gramEigenvalues_eq_trace`, `InformationTheory.gramEigenvalues_eq_const_of_mul_conjTranspose_eq_smul`, `InformationTheory.sum_logb_le_waterfillCapacity`.
- Cardinality–power bound and high-SNR regime: `InformationTheory.mimoCapacityBranch`, `InformationTheory.mimoCapacityBranch_def`, `InformationTheory.mimoCapacityBranch_zero_snr`, `InformationTheory.mimoCapacityUpperBound`, `InformationTheory.mimoCapacityUpperBound_def`, `InformationTheory.mimoCapacityUpperBound_zero`, `InformationTheory.mimoCapacityUpperBound_zero_snr`, `InformationTheory.sum_log_one_add_sq_le_branch`, `InformationTheory.waterfillCapacity_le_upperBound`, `InformationTheory.mimoWaterfillCapacity_le_upperBound`, `InformationTheory.exists_gains_waterfillCapacity_eq_branch`, `InformationTheory.mimoCapacityUpperBound_eq_of_two_mul_div_le_log`, `InformationTheory.mimoCapacityUpperBound_eq_of_high_snr`.

**Literature-linked results**

- *theorem, close match* — Global KKT optimality of water-filling, spectral MIMO capacity formula, sharp branch-wise upper bound max_{1≤ρ≤N} ρ log₂(1 + snr N²/ρ²) under Tr(H H*) ≤ N², and high-SNR full-DoF collapse. (45 declarations; Lozano, Tulino & Verdú 2005)

**Sources**: [Lozano, Tulino & Verdú 2005](https://doi.org/10.1109/tit.2005.858937), *High-SNR power offset in multiantenna communication*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Tse & Viswanath 2005](https://doi.org/10.1017/cbo9780511807213), *Fundamentals of Wireless Communication*


### Weichselberger Multi-User MIMO Channels and Optimal Transmit Eigenvectors

`PaperLib.InformationTheory.MimoCapacity.Weichselberger` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/MimoCapacity/Weichselberger.lean) · 37 public theorems · 11 definitions · 1,276 lines

This module formalizes the jointly-correlated Weichselberger multi-user MIMO multiple-access channel, establishes integrability and trace/operator-norm upper bounds for the ergodic sum-rate, and proves the Tulino–Lozano–Verdú theorem on optimal transmit covariance eigenvectors via diagonal sign-flip averaging.

**Main declarations**

- **Weichselberger channel and ergodic rates**: `InformationTheory.WeichselbergerSample`, `InformationTheory.weichselbergerMeasure`, `InformationTheory.weichselbergerMeasure_def`, `InformationTheory.isProbabilityMeasure_weichselbergerMeasure`, `InformationTheory.weichselbergerMeasure_pi`, `InformationTheory.weichselbergerChannel`, `InformationTheory.weichselbergerChannel_def`, `InformationTheory.weichselbergerChannel_apply`, `InformationTheory.weichselbergerChannel_zero_Ωtilde`, `InformationTheory.weichselbergerChannel_zero_FR`, `InformationTheory.weichselbergerChannel_zero_UT`, `InformationTheory.weichselbergerChannel_zero_Htilde`, `InformationTheory.weichselbergerChannel_mul_left`, `InformationTheory.ergodicJointSumRate`, `InformationTheory.ergodicJointSumRate_def`, `InformationTheory.ergodicJointSumRate_zero_cov`, `InformationTheory.ergodicJointSumRate_zero_σsq`, `InformationTheory.ergodicIndepUserRate`, `InformationTheory.ergodicIndepUserRate_def`, `InformationTheory.ergodicIndepUserRate_zero_cov`, `InformationTheory.ergodicIndepUserRate_zero_σsq`, `InformationTheory.ergodicIndepUserRate_eq_sub`, `InformationTheory.ergodicIndepSumRate`, `InformationTheory.ergodicIndepSumRate_def`, `InformationTheory.ergodicIndepSumRate_zero_cov`, and `InformationTheory.ergodicIndepSumRate_zero_σsq`.
- **Integrability and linear trace bounds**: `InformationTheory.integrable_posLogDet_weichselberger`, `InformationTheory.ergodicJointSumRate_nonneg`, `InformationTheory.ergodicJointSumRate_le_trace`, `InformationTheory.ergodicJointSumRate_le_unitary`, `InformationTheory.ergodicJointSumRate_le_of_le_smul_one`, and `InformationTheory.ergodicJointSumRate_le_opNorm`.
- **Tulino–Lozano–Verdú optimal transmit eigenvectors**: `InformationTheory.tlvDiagPower`, `InformationTheory.tlvDiagPower_def`, `InformationTheory.tlvDiagPower_apply`, `InformationTheory.tlvDiagPower_zero`, `InformationTheory.tlvDiagPower_nonneg`, `InformationTheory.tlvOptimalCov`, `InformationTheory.tlvOptimalCov_def`, `InformationTheory.tlvOptimalCov_conjTranspose`, `InformationTheory.tlvOptimalCov_zero`, `InformationTheory.tlvOptimalCov_posSemidef`, `InformationTheory.trace_tlvOptimalCov`, `InformationTheory.re_trace_tlvOptimalCov`, and `InformationTheory.ergodicJointSumRate_le_tlvOptimalCov`.
- **Concrete `Fin 2` witness**: `InformationTheory.exists_weichselberger_witness`.

**Literature-linked results**

- *theorem, close match* — Integrability and trace upper bounds for Weichselberger ergodic sum-rates together with the Tulino-Lozano-Verdú theorem proving optimality of eigenmode-aligned transmit covariances. (37 declarations; Tulino, Lozano & Verdú 2005)

**Sources**: [Tulino, Lozano & Verdú 2005](https://doi.org/10.1109/tit.2005.850094), *Impact of Antenna Correlation on the Capacity of Multiantenna Channels*; [Couillet & Debbah 2011](https://doi.org/10.1017/cbo9780511994746), *Random Matrix Methods for Wireless Communications*; [Tse & Viswanath 2005](https://doi.org/10.1017/cbo9780511807213), *Fundamentals of Wireless Communication*


### Asymptotic Couillet–Debbah–Silverstein Convergence for Weichselberger MIMO Channels

`PaperLib.InformationTheory.MimoCapacity.WeichselbergerAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/MimoCapacity/WeichselbergerAsymptotics.lean) · 8 public theorems · 0 definitions · 782 lines

This module establishes the asymptotic deterministic-equivalent convergence of the ergodic sum-rate for multi-user jointly-correlated (Weichselberger) MIMO multiple-access channels under both joint decoding and independent decoding, unconditionally under standard Lean axioms:

1. **Per-antenna bounds, witness, and sharpness**: proves nonnegativity and the uniform `O(1)` per-antenna upper bound `N⁻¹ * ergodicJointSumRate ≤ σsq⁻¹ * K * cDim * cF² * cΩ * cQ`, nonnegativity of `N⁻¹ * cdsJointDE`, an unconditional regular-schedule witness, and a sharpness counterexample demonstrating divergence of `N⁻¹ * cdsJointDE` when the `O(1/N)` variance normalization `N * Ωtilde² ≤ cΩ` is dropped.
2. **Couillet–Debbah–Silverstein / Lu–Gao–Xiao convergence**: proves `InformationTheory.weichselberger_cds_ergodic_sum_rate_tendsto` for general-PSD transmit covariances under bounded spectral norms, bounded dimension ratios, and `O(1/N)` channel variance profiles via unitary transmit-basis reduction, exact `s`-parameter differentiation along `s ↦ (s : ℂ) • Q'`, uniform $O(N^{-1/2})$ Stein/Thompson derivative approximation, and the Mean Value Theorem on `[0, 1]`.
3. **Corollaries**: specializes the convergence to diagonalized eigenmode power allocations (`cdsJointDiagDE`) and derives the independent-decoding deterministic equivalent convergence `(N r)⁻¹ * (ergodicIndepSumRate - cdsIndepSumDE) → 0`.

**Main results**

- `InformationTheory.ergodicJointSumRate_div_N_nonneg`: nonnegativity of `N⁻¹ * ergodicJointSumRate`.
- `InformationTheory.cdsJointDE_div_N_nonneg`: nonnegativity of `N⁻¹ * cdsJointDE`.
- `InformationTheory.ergodicJointSumRate_div_N_le`: uniform `O(1)` per-antenna upper bound under spectral-norm and `O(1/N)` variance-profile bounds.
- `InformationTheory.exists_weichselbergerAsymp_schedule_witness`: non-vacuity witness for a regular `K = 2` Weichselberger asymptotic schedule.
- `InformationTheory.exists_weichselbergerAsymp_unbounded_divergence`: sharpness counterexample showing divergence of `N⁻¹ * cdsJointDE` without `O(1/N)` variance normalization.
- `InformationTheory.weichselberger_cds_ergodic_sum_rate_tendsto`: Couillet–Debbah–Silverstein / Lu–Gao–Xiao normalized ergodic sum-rate convergence for general-PSD covariances.
- `InformationTheory.weichselberger_cds_joint_diag_sum_rate_tendsto`: diagonalized specialization to `cdsJointDiagDE`.
- `InformationTheory.weichselberger_cds_indep_sum_rate_tendsto`: independent-decoding sum-rate convergence `(N r)⁻¹ * (ergodicIndepSumRate - cdsIndepSumDE) → 0`.

**Literature-linked results**

- *theorem, close match* — Asymptotic convergence of the normalized per-antenna ergodic joint sum-rate to its deterministic equivalent for general-PSD transmit covariances over Weichselberger MIMO MAC channels. (1 declaration; Lu, Gao & Xiao 2016)
- *theorem, close match* — Uniform O(1) per-antenna ergodic rate bounds, unnormalized divergence counterexample, and asymptotic CDS convergence for diagonalized joint decoding and independent decoding. (7 declarations; Couillet, Debbah & Silverstein 2011)

**Sources**: [Lu, Gao & Xiao 2016](https://doi.org/10.1109/tit.2016.2573309), *Free Deterministic Equivalents for the Analysis of MIMO Multiple Access Channel*; [Couillet, Debbah & Silverstein 2011](https://doi.org/10.1109/tit.2011.2133151), *A Deterministic Equivalent for the Analysis of Correlated MIMO Multiple Access Channels*; [Couillet & Debbah 2011](https://doi.org/10.1017/cbo9780511994746), *Random Matrix Methods for Wireless Communications*


### Yates Standard Interference Calculus and Fixed-Point Convergence

`PaperLib.InformationTheory.MimoCapacity.Yates` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/MimoCapacity/Yates.lean) · 15 public theorems · 3 definitions · 451 lines

This module develops Yates's standard interference function calculus on finite-dimensional real product spaces `α → ℝ`, establishing uniqueness of positive fixed points via max-ratio scaling, monotone convergence of Picard iteration from the zero vector to the canonical fixed point `yatesFixedPoint`, global convergence of Picard iteration from arbitrary nonnegative initial vectors via upper-and-lower squeezing, a weighted $\ell^1$ contraction bound for Jacobian-dominated error systems, and a concrete two-user rational interference witness.

**Main declarations**

- `InformationTheory.IsYatesStandardInterference`: predicate structure on self-maps `T : (α → ℝ) → (α → ℝ)` requiring strict positivity, componentwise monotonicity, strict scalability (`T (r * x) < r * T x` for `r > 1`), uniform componentwise boundedness, and continuity on the nonnegative orthant `{x | ∀ a, 0 ≤ x a}`.
- `InformationTheory.IsYatesStandardInterference.eq_of_fixedPoint`: uniqueness of strictly positive fixed points.
- `InformationTheory.yatesPicard`, `InformationTheory.yatesPicard_def`, `InformationTheory.yatesPicard_zero`, `InformationTheory.yatesPicard_succ`, `InformationTheory.IsYatesStandardInterference.yatesPicard_nonneg_of_zero`, `InformationTheory.IsYatesStandardInterference.yatesPicard_monotone_of_zero`, `InformationTheory.IsYatesStandardInterference.yatesPicard_bddAbove`: Picard iteration sequence and its nonnegativity, monotonicity, and boundedness from `0`.
- `InformationTheory.yatesFixedPoint`, `InformationTheory.yatesFixedPoint_def`, `InformationTheory.IsYatesStandardInterference.yatesFixedPoint_pos`, `InformationTheory.IsYatesStandardInterference.tendsto_yatesPicard_zero`, `InformationTheory.IsYatesStandardInterference.yatesFixedPoint_eq`, `InformationTheory.IsYatesStandardInterference.existsUnique_fixedPoint`, `InformationTheory.IsYatesStandardInterference.tendsto_yatesPicard_of_nonneg`: canonical fixed point, global existence and uniqueness on the nonnegative orthant, and global convergence of Picard iteration from any nonnegative initial point.
- `InformationTheory.weighted_l1_contraction_bound`: weighted $\ell^1$ stability estimate for sub-stochastic Jacobian matrices.
- `InformationTheory.exists_yates_fin2_witness`: concrete `Fin 2` standard interference witness with fixed point `![1, 1]`.

**Literature-linked results**

- *theorem, close match* — Uniqueness of positive fixed points, global convergence of Picard iteration from arbitrary nonnegative initial vectors, and weighted ℓ¹ stability under Jacobian domination. (15 declarations; Couillet & Debbah 2011)

**Sources**: [Couillet & Debbah 2011](https://doi.org/10.1017/cbo9780511994746), *Random Matrix Methods for Wireless Communications*; [Tse & Viswanath 2005](https://doi.org/10.1017/cbo9780511807213), *Fundamentals of Wireless Communication*


