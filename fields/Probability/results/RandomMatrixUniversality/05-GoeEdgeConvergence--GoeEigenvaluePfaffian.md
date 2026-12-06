# Random Matrix Universality — GoeEdgeConvergence – GoeEigenvaluePfaffian

Area `PaperLib.Probability.RandomMatrixUniversality` of DeepMind's PaperLib: 532 modules, 9,186 public theorems, 2,091 definitions. This file is part 5 of 7 (23 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `GoeEdgeConvergence/AiryStepFredholm` | 49 | Soft-Edge GOE Step-Weight Fredholm Determinants and Airy Limits |
| `GoeEdgeConvergence/CauchyInterlacingParity` | 14 | Cauchy Interlacing and Parity Transfer for GOE Soft-Edge Gap Probabilities |
| `GoeEdgeConvergence/DyadicLagrange` | 16 | Dyadic Lagrange Interpolation, Bernoulli Tail Bound, and Fredholm Scaling |
| `GoeEdgeConvergence/EvenFredholmLimit` | 8 | Even-Size GOE Soft-Edge Gap Convergence and Uniform Boundary Anti-Concentration |
| `GoeEdgeConvergence/HermiteVolterraEdge` | 34 | Soft-Edge Asymptotics of Hermite Volterra Integrals, GOE Coefficients, and Truncated Kernels |
| `GoeEdgeGreenComparison` | 3 | End-to-End Real-Symmetric (`β = 1`) Edge Green Function Comparison against GOE |
| `GoeEdgeGreenComparison/GoeCoordCumulants` | 15 | GOE Edge Green Function Single-Coordinate Cumulant Bounds |
| `GoeEdgeGreenComparison/GoeGreenDerivative` | 4 | GOE Edge Green Function Interpolation Derivative and Comparison Engine |
| `GoeEdgeGreenComparison/GoeInterpBridge` | 12 | GOE Interpolation Bridge, Edge Semicircle Tail Bounds, and Soft-Edge Transfer |
| `GoeEdgeGreenComparison/GreenUpgrade` | 3 | GOE Edge Green Function 1-Step Cumulant Upgrade |
| `GoeEdgeGreenComparison/RealCumulantEngine` | 16 | Interpolated Real Wigner--GOE Cumulant Expansion Engine |
| `GoeEdgeGreenComparison/TruncRealWigner` | 25 | Real-Symmetric Wigner Entry Truncation and Wigner--GOE Interpolation |
| `GoeEdgeLindeberg` | 4 | Stage-A Edge Lindeberg Comparison (`H₁ ↔ H̃`) |
| `GoeEdgeTruncation` | 56 | Edge Truncation, Two-Point Matching, and Order-1 Gaussian Divisibility |
| `GoeEigenvaluePfaffian/HaarSpectralLaw` | 27 | Haar-Orthogonal Spectral Reconstruction and Uniform First-Row Law for the GOE |
| `GoeEigenvaluePfaffian/HermiteVolterra` | 41 | Hermite Volterra Integrals, Tridiagonal Skew-Gram Inverse, and Vandermonde Factorization |
| `GoeEigenvaluePfaffian/MaxStarStability` | 22 | Eigenvalue Bridges, $\lambda_1^*$ Stability, and Rayleigh Bounds for Real Symmetric Matrices |
| `GoeEigenvaluePfaffian/MehtaNorm` | 19 | Closed-Form Selberg--Mehta Normalization Constant for the Real Symmetric GOE |
| `GoeEigenvaluePfaffian/MinorLaw` | 35 | Principal Minor Laws, Block Conjugation, and Fubini Orthogonal Invariance for GOE |
| `GoeEigenvaluePfaffian/OrderedDensity` | 27 | Exact Joint Eigenvalue Density of the Real Symmetric GOE |
| `GoeEigenvaluePfaffian/PartitionFn` | 41 | Exact GOE Partition Function, Ratio Formula, and Unscaled Eigenvalue Density |
| `GoeEigenvaluePfaffian/StepFredholmDet` | 45 | GOE Step-Function Generating Function and Scalar Fredholm Determinant Factorization |
| `GoeEigenvaluePfaffian/TridiagonalLaw` | 16 | Dumitriu--Edelman Tridiagonal Law for the Real Symmetric GOE |

### Soft-Edge GOE Step-Weight Fredholm Determinants and Airy Limits

`PaperLib.Probability.RandomMatrixUniversality.GoeEdgeConvergence.AiryStepFredholm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/GoeEdgeConvergence/AiryStepFredholm.lean) · 49 public theorems · 16 definitions · 1,483 lines

This module transfers the finite-`N` (`N = 2 * (m + 1)`) GOE step-weight scalar Fredholm determinant identity of `GoeEigenvaluePfaffian.StepFredholmDet` to soft-edge Airy coordinates `λ_i ↦ N^{2/3} (λ_i - 2)`, proves parameter-independent row-exponential bounds and small-weight tightness estimates, and establishes convergence of GOE step-weight generating functions to their Airy Fredholm determinant limits together with shrinking-interval continuity.

**Main declarations**

- `ProbabilityTheory.goeEdgeEig`, `ProbabilityTheory.continuous_goeEdgeEig`, `ProbabilityTheory.measurable_goeEdgeEig`, `ProbabilityTheory.gueEdgeScale_goeEdgeEig`: soft-edge rescaled GOE eigenvalues and affine bridge to Hermite coordinates.
- `ProbabilityTheory.goeAirySubKernelDiff`, `ProbabilityTheory.goeAirySubVolterraDiff`, `ProbabilityTheory.goeAiryStepQKernel`, `ProbabilityTheory.goeAiryStepLeftVec`, `ProbabilityTheory.goeAiryStepRightVec`, `ProbabilityTheory.goeAiryStepLastMoment`, `ProbabilityTheory.goeAiryStepPKernel`: edge-rescaled finite-`N` GOE step kernels and vectors.
- `ProbabilityTheory.airyStepSubKernelDiff`, `ProbabilityTheory.airyStepVolterraDiff`, `ProbabilityTheory.airyStepQKernel`, `ProbabilityTheory.airyStepLeftVec`, `ProbabilityTheory.airyStepRightVec`, `ProbabilityTheory.airyStepLastMoment`, `ProbabilityTheory.airyStepPKernel`, `ProbabilityTheory.goeAiryStepLimit`: limiting Airy step kernels and scalar step-weight limit.
- `ProbabilityTheory.goeStepFunc_edgeScale`, `ProbabilityTheory.goeStepQKernel_edgeScale`, `ProbabilityTheory.goeStepLastMoment_edgeScale`, `ProbabilityTheory.goeStepPKernel_edgeScale`, `ProbabilityTheory.integral_goe_edge_stepWeight_sq_eq_fredholmDet`, `ProbabilityTheory.integral_goe_edge_stepWeight_mem_Icc`: exact affine rescaling and finite-`N` soft-edge expectation-square Fredholm determinant identity.
- `ProbabilityTheory.exists_row_exp_bound_goeAiryStep`, `ProbabilityTheory.exists_one_sub_integral_goe_edge_stepWeight_le`, `ProbabilityTheory.exists_row_exp_bound_airyStep`: uniform parameter-independent row-exponential bounds and small-weight tightness inequality.
- `ProbabilityTheory.tendsto_goeAiryStepQKernel`, `ProbabilityTheory.tendsto_goeAiryStepLastMoment`, `ProbabilityTheory.tendsto_goeAiryStepPKernel`, `ProbabilityTheory.tendsto_integral_goe_edge_stepWeight`, `ProbabilityTheory.tendsto_goeAiryStepLimit_singleton_shrink`: soft-edge convergence of GOE step-weight expectations to `goeAiryStepLimit` and shrinking-interval continuity.

**Literature-linked results**

- *theorem, related* — Edge-rescaled GOE eigenvalues, finite-N Hermite step-weight Fredholm kernels, and limiting Airy step-weight kernels. (13 declarations; Tracy & Widom 1994; Tracy & Widom 1996)
- *theorem, related* — Edge-rescaled GOE eigenvalues, finite-N Hermite step-weight Fredholm kernels, and limiting Airy step-weight kernels. (13 declarations; Tracy & Widom 1994; Tracy & Widom 1996)
- *theorem, related* — Edge-rescaled GOE eigenvalues, finite-N Hermite step-weight Fredholm kernels, and limiting Airy step-weight kernels. (12 declarations; Tracy & Widom 1994; Tracy & Widom 1996)
- *theorem, related* — Termwise trace-class convergence of edge-rescaled GOE step Fredholm determinants to the GOE Tracy–Widom limit. (11 declarations; Tracy & Widom 1994; Tracy & Widom 1996; Tracy & Widom 1993)

**Sources**: [Deift 2000](https://doi.org/10.1090/cln/003), *Orthogonal Polynomials and Random Matrices: A Riemann-Hilbert Approach*; [Tracy & Widom 1994](https://doi.org/10.1007/bf02100489), *Level-spacing distributions and the Airy kernel*; [Tracy & Widom 1996](https://doi.org/10.1007/bf02099545), *On orthogonal and symplectic matrix ensembles*; [Tracy & Widom 1993](https://doi.org/10.1016/0370-2693(93)91114-3), *Level-spacing distributions and the Airy kernel*


### Cauchy Interlacing and Parity Transfer for GOE Soft-Edge Gap Probabilities

`PaperLib.Probability.RandomMatrixUniversality.GoeEdgeConvergence.CauchyInterlacingParity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/GoeEdgeConvergence/CauchyInterlacingParity.lean) · 14 public theorems · 2 definitions · 554 lines

Defines the joint `k`-point upper-edge gap probability `goeEdgeGapProb s n` for the real symmetric Gaussian Orthogonal Ensemble `gaussianEnsemble 1 (n + 1)` under `gaussianMatrixMeasure (n + 1)` and proves an abstract even-to-all-`N` parity-transfer theorem using principal-submatrix coupling and Cauchy eigenvalue interlacing.

**Main declarations**

- `ProbabilityTheory.goeEdgeGapProb`, `ProbabilityTheory.goeEdgeGapProb_def`, `ProbabilityTheory.goeEdgeGapProb_zero_dim`, `ProbabilityTheory.goeEdgeGapProb_mono`, `ProbabilityTheory.goeEdgeGapProb_eq_edgeEigGapProb`: `k`-point edge gap probability for GOE and its basic monotonicity and `edgeEigGapProb` identification.
- `ProbabilityTheory.restrictGaussian`, `ProbabilityTheory.measurePreserving_restrictGaussian`, `ProbabilityTheory.unscaledGoeMatrix_submatrix`, `ProbabilityTheory.eigenvalues₀_gaussianEnsemble_one_eq_smul`, `ProbabilityTheory.eigenvalues₀_unscaledGoeMatrix_restrict_le`: measure-preserving principal-block coupling and Cauchy interlacing for ordered unscaled GOE eigenvalues.
- `ProbabilityTheory.goeEdgeGapProb_interlacing_le`, `ProbabilityTheory.goeEdgeGapProb_even_squeeze`: asymptotic one-step interlacing bound and even-to-odd squeeze for `goeEdgeGapProb`.
- `ProbabilityTheory.exists_tendsto_goe_edgeGapProb_of_even`, `ProbabilityTheory.goe_edgeGapProb_anticonc_of_even`: parity transfer of edge gap convergence and uniform boundary anti-concentration from even matrix sizes (`2 m + 2`, index `2 m + 1`) to all `N`.

**Literature-linked results**

- *theorem, related* — Joint k-point GOE upper-edge gap probabilities and principal minor Gaussian restriction maps. (9 declarations; Tracy & Widom 1996; Horn & Johnson 2012)
- *theorem, related* — Cauchy interlacing upper/lower brackets and parity transfer from even to odd GOE dimensions. (5 declarations; Tracy & Widom 1996; Horn & Johnson 2012)

**Sources**: [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Tracy & Widom 1996](https://doi.org/10.1007/bf02099545), *On orthogonal and symplectic matrix ensembles*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Dyadic Lagrange Interpolation, Bernoulli Tail Bound, and Fredholm Scaling

`PaperLib.Probability.RandomMatrixUniversality.GoeEdgeConvergence.DyadicLagrange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/GoeEdgeConvergence/DyadicLagrange.lean) · 16 public theorems · 2 definitions · 417 lines

This module provides (under standard Lean axioms) analytic utilities for edge convergence of random matrix ensembles: dyadic Lagrange interpolation polynomials on `{2 ^ (-ℓ) | ℓ ≤ M}` with sharp uniform bounds at all dyadic nodes `2 ^ (-n)`, a Bernoulli tail tightness lower bound `1 - (1 - M⁻¹) ^ M ≥ 1 / 2`, and affine rescaling, null-avoiding congruence, and small-kernel perturbation bounds for Fredholm determinants `ProbabilityTheory.bbpFredDet`.

**Main declarations**

- `ProbabilityTheory.lagrangeDyadic`, `ProbabilityTheory.lagrangeDyadicPoly`, `ProbabilityTheory.lagrangeDyadicPoly_eval`, `ProbabilityTheory.lagrangeDyadic_self`, `ProbabilityTheory.lagrangeDyadic_eq_zero_of_ne`, `ProbabilityTheory.abs_lagrangeDyadic_pow_neg_le`, `ProbabilityTheory.lagrangeDyadic_eq_sum_range`, `ProbabilityTheory.prod_lagrangeDyadic_eq_sum`: dyadic Lagrange interpolation basis, sharp uniform bound `|L_{m₀, M}(2 ^ (-n))| ≤ 2 ^ m₀`, and multivariate power expansion.
- `ProbabilityTheory.one_sub_one_sub_inv_pow_ge`: Bernoulli tail tightness inequality `1 / 2 ≤ 1 - (1 - M⁻¹) ^ M` for `M ≥ 1`.
- `ProbabilityTheory.bbpFredholmT_zero`, `ProbabilityTheory.bbpFredholmT_congr_ae_avoid`, `ProbabilityTheory.bbpFredDet_congr_ae_avoid`, `ProbabilityTheory.bbpFredholmT_affine_scale`, `ProbabilityTheory.bbpFredDet_affine_scale`, `ProbabilityTheory.abs_bbpFredDet_sub_one_le_of_small_bound`: Fredholm determinant zero-th term, null-avoiding congruence, affine change-of-variables invariance, and small-kernel perturbation estimate.

**Literature-linked results**

- *theorem, related* — Dyadic Lagrange interpolation polynomials, Bernoulli tail bounds, and Fredholm series tail convergence. (16 declarations; Tracy & Widom 1994; Tracy & Widom 1996)

**Sources**: [Askey 1975](https://doi.org/10.1137/1.9781611970470), *Orthogonal Polynomials and Special Functions*; [Tracy & Widom 1994](https://doi.org/10.1007/bf02100489), *Level-spacing distributions and the Airy kernel*; [Tracy & Widom 1996](https://doi.org/10.1007/bf02099545), *On orthogonal and symplectic matrix ensembles*


### Even-Size GOE Soft-Edge Gap Convergence and Uniform Boundary Anti-Concentration

`PaperLib.Probability.RandomMatrixUniversality.GoeEdgeConvergence.EvenFredholmLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/GoeEdgeConvergence/EvenFredholmLimit.lean) · 8 public theorems · 0 definitions · 770 lines

This module converts the soft-edge GOE step-weight Fredholm determinant bounds and limits of `GoeEdgeConvergence.AiryStepFredholm` into the two even-size inputs required by `GoeEdgeConvergence.CauchyInterlacingParity`:

1. Exact product-to-occupation-count identities expressing `∏ i, (1 - goeStepFunc γ u v (x i))` as a product of `(1 - γ r) ^ C_r` over pairwise disjoint step intervals.
2. Uniform upper-edge tightness `P(M ≤ upperCount (goeEdgeEig (2 * (m + 1)) g) a) ≤ K / M` via the small-weight Fredholm perturbation bound and the Bernoulli tail lower bound.
3. Uniform boundary anti-concentration `goe_edgeGapProb_anticonc_even` along even matrix sizes `2 * (m + 1)` via shrinking-interval continuity of `goeAiryStepLimit`.
4. Joint `k`-point upper-edge gap convergence `exists_tendsto_goe_edgeGapProb_even` along even matrix sizes via multivariate dyadic Lagrange interpolation and completeness of `ℝ`.

**Main declarations**

- `ProbabilityTheory.antitone_goeEdgeEig`, `ProbabilityTheory.goeEdgeGapProb_eq_measureReal_upperCount`: order monotonicity of soft-edge GOE eigenvalues and upper-tail count representation of `goeEdgeGapProb`.
- `ProbabilityTheory.prod_one_sub_goeStepFunc_eq`, `ProbabilityTheory.prod_one_sub_goeStepFunc_singleRay`, `ProbabilityTheory.prod_one_sub_goeStepFunc_singleIoc`: product-step occupation count bridge for pairwise disjoint step intervals, single upper rays, and single half-open intervals.
- `ProbabilityTheory.exists_prob_upperCount_goeEdgeEig_ge_le`: uniform `O(M⁻¹)` upper-edge tail tightness bound for even-size GOE eigenvalues above `a`.
- `ProbabilityTheory.goe_edgeGapProb_anticonc_even`: uniform boundary anti-concentration for even-size GOE `k`-point edge gap probabilities.
- `ProbabilityTheory.exists_tendsto_goe_edgeGapProb_even`: convergence of even-size GOE joint `k`-point soft-edge gap probabilities for every `k ≥ 1` and `s : Fin k → ℝ`.

**Literature-linked results**

- *theorem, related* — Step-function product representation of GOE edge counts and convergence of even-size GOE soft-edge distributions. (8 declarations; Tracy & Widom 1996; Tracy & Widom 1994)

**Sources**: [Deift 2000](https://doi.org/10.1090/cln/003), *Orthogonal Polynomials and Random Matrices: A Riemann-Hilbert Approach*; [Tracy & Widom 1996](https://doi.org/10.1007/bf02099545), *On orthogonal and symplectic matrix ensembles*; [Tracy & Widom 1994](https://doi.org/10.1007/bf02100489), *Level-spacing distributions and the Airy kernel*


### Soft-Edge Asymptotics of Hermite Volterra Integrals, GOE Coefficients, and Truncated Kernels

`PaperLib.Probability.RandomMatrixUniversality.GoeEdgeConvergence.HermiteVolterraEdge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/GoeEdgeConvergence/HermiteVolterraEdge.lean) · 34 public theorems · 4 definitions · 1,166 lines

This module establishes the soft-edge scaling asymptotics and uniform tail bounds for the building blocks of the finite-`N` GOE scalar Fredholm determinant at the GUE/GOE soft edge `x_N(u) = √(2 N) + u / (√2 N^{1/6})`:

1. Wallis/Stirling asymptotics for the even Hermite total integrals `hermitePsiTotal (2 * m)` and the edge-rescaled rank-one GOE coefficient `hermiteGOECoeffEdge (2 * (m + 1)) → 1 / 2`.
2. Exact 1-step ladder identity, uniform exponential right-tail bound, and pointwise Airy limit for the shifted Hermite mode `rescaledHermiteFunc N (N - 2)`.
3. Affine change-of-variables identities, uniform half-line bounds, and dominated convergence of the edge-rescaled Volterra transforms `rescaledHermiteVolterra (2 * (m + 1)) k` to the Airy tail integral `airyTailIntegral v = ∫_v^∞ Ai(w) dw` (for `k = 2m + 1`) and `airyTailIntegral v - 1` (for `k = 2m`).
4. Continuity, pointwise convergence to `airyEdgeKernel`, and uniform row-exponential bounds for the edge-rescaled truncated Hermite kernel `rescaledHermiteSubKernel N` and `airyEdgeKernel`.

**Main declarations**

- `ProbabilityTheory.airyTailIntegral`, `ProbabilityTheory.rescaledHermiteVolterra`, `ProbabilityTheory.hermiteGOECoeffEdge`, `ProbabilityTheory.rescaledHermiteSubKernel`: edge-rescaled Volterra transforms, rank-one GOE coefficient, truncated Hermite kernel, and the limiting Airy tail integral.
- `ProbabilityTheory.hermitePsiTotal_zero_sq`, `ProbabilityTheory.hermitePsiTotal_even_sq`, `ProbabilityTheory.tendsto_hermitePsiTotal_even`, `ProbabilityTheory.tendsto_hermiteGOECoeffEdge`, `ProbabilityTheory.exists_bound_hermiteGOECoeffEdge`: Wallis/Stirling asymptotics and uniform bounds for `hermitePsiTotal (2 * m)` and `hermiteGOECoeffEdge (2 * (m + 1))`.
- `ProbabilityTheory.rescaledHermiteFunc_sub_two_eq`, `ProbabilityTheory.exists_exp_bound_rescaledHermiteFunc_sub_two`, `ProbabilityTheory.tendsto_rescaledHermiteFunc_sub_two`: 1-step ladder identity, exponential tail bound, and pointwise Airy convergence for `rescaledHermiteFunc N (N - 2)`.
- `ProbabilityTheory.rescaledHermiteVolterra_eq_integral`, `ProbabilityTheory.rescaledHermiteVolterra_even_pred`, `ProbabilityTheory.rescaledHermiteVolterra_even_sub_two`, `ProbabilityTheory.abs_airyEdgeFunc_le_exp`, `ProbabilityTheory.integrableOn_airyEdgeFunc_Ioi`, `ProbabilityTheory.continuous_airyTailIntegral`, `ProbabilityTheory.exists_bound_airyTailIntegral`, `ProbabilityTheory.tendsto_rescaledHermiteVolterra_pred`, `ProbabilityTheory.tendsto_rescaledHermiteVolterra_sub_two`, `ProbabilityTheory.exists_bound_rescaledHermiteVolterra`: Airy tail regularity and uniform Volterra bounds and limits.
- `ProbabilityTheory.rescaledHermiteSubKernel_eq`, `ProbabilityTheory.continuous_rescaledHermiteSubKernel`, `ProbabilityTheory.continuous_rescaledHermiteVolterra`, `ProbabilityTheory.tendsto_rescaledHermiteSubKernel`, `ProbabilityTheory.exists_row_exp_bound_rescaledHermiteSubKernel`, `ProbabilityTheory.exists_row_exp_bound_airyEdgeKernel`: truncated kernel convergence and uniform row-exponential bounds.

**Literature-linked results**

- *theorem, related* — Airy tail integrals, edge-rescaled Hermite Volterra transforms, and edge GOE sub-kernel coefficients. (14 declarations; Tracy & Widom 1994; Tracy & Widom 1996)
- *theorem, related* — Airy tail integrals, edge-rescaled Hermite Volterra transforms, and edge GOE sub-kernel coefficients. (14 declarations; Tracy & Widom 1994; Tracy & Widom 1996)
- *theorem, related* — Plancherel–Rotach edge asymptotics of Hermite Volterra integrals and convergence to Airy kernel integrals. (6 declarations; Tracy & Widom 1994; Tracy & Widom 1996)

**Sources**: [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Tracy & Widom 1994](https://doi.org/10.1007/bf02100489), *Level-spacing distributions and the Airy kernel*; [Tracy & Widom 1996](https://doi.org/10.1007/bf02099545), *On orthogonal and symplectic matrix ensembles*


### End-to-End Real-Symmetric (`β = 1`) Edge Green Function Comparison against GOE

`PaperLib.Probability.RandomMatrixUniversality.GoeEdgeGreenComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/GoeEdgeGreenComparison.lean) · 3 public theorems · 0 definitions · 263 lines

Under standard Lean axioms, assembly of the real-symmetric entry truncation and GOE interpolation (`TruncRealWigner`), single-coordinate Stein--Cumulant engine (`RealCumulantEngine`), 1-step off-diagonal upgrade (`GreenUpgrade`), local semicircle edge sandwich and resolvent tail bounds (`GoeInterpBridge`), single-coordinate cumulant bounds (`GoeCoordCumulants`), and continuous Wigner--GOE comparison derivative (`GoeGreenDerivative`).

**Main declarations**

- `ProbabilityTheory.tendsto_integral_edgeProductTest_sub_zero_goe`: asymptotic vanishing of the smoothed edge product expectation difference between truncated real Wigner matrices (`τ = 1/200`) and `gaussianEnsemble 1`.
- `ProbabilityTheory.smoothedEdgeComparisonHyp_truncWigner_goe`: verifies `SmoothedEdgeComparisonHyp` for truncated real Wigner matrices against `gaussianEnsemble 1`.
- `ProbabilityTheory.exists_tendsto_edgeEigGapProb_goe_of_goe_limit`: transfers any GOE joint `k`-point soft-edge limit and anti-concentration bound to every real-symmetric standard Wigner ensemble with uniform moments of all orders.

**Literature-linked results**

- *theorem, close match* — Proved spectral universality bounds, correlation kernel limits, and local semicircle estimates in RandomMatrixUniversality.GoeEdgeGreenComparison (RandomMatrixUniversality.GoeEdgeGreenComparison). (3 declarations; Tao & Vu 2011; Tao & Vu 2010; Lee & Yin 2014; Lytova & Pastur 2009)

**Sources**: [Tao 2012](https://doi.org/10.1090/gsm/132), *Topics in Random Matrix Theory*; [Erdős & Yau 2017](https://doi.org/10.1090/cln/028), *A Dynamical Approach to Random Matrix Theory*; [Tao & Vu 2011](https://doi.org/10.1007/s11511-011-0061-3), *Random matrices: Universality of local eigenvalue statistics*; [Tao & Vu 2010](https://doi.org/10.1007/s00220-010-1044-5), *Random Matrices: Universality of Local Eigenvalue Statistics up to the Edge*; [Lee & Yin 2014](https://doi.org/10.1215/00127094-2414767), *A necessary and sufficient condition for edge universality of Wigner matrices*; [Lytova & Pastur 2009](https://doi.org/10.1214/09-aop452), *Central limit theorem for linear eigenvalue statistics of random matrices with independent entries*


### GOE Edge Green Function Single-Coordinate Cumulant Bounds

`PaperLib.Probability.RandomMatrixUniversality.GoeEdgeGreenComparison.GoeCoordCumulants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/GoeEdgeGreenComparison/GoeCoordCumulants.lean) · 15 public theorems · 6 definitions · 1,346 lines

Under standard Lean axioms, single-coordinate Stein--Cumulant and `GreenUpgrade` bounds for the real-symmetric (`β = 1`) Wigner--GOE interpolation derivative at the spectral edge:

1. **Third- and fourth-derivative expectations**: `abs_integral_d3_edgeProductTest_le_goe` (splitting off the nonlinear remainder and upgrading the leading linear `Tr((G S)^3)` term via `norm_integral_test_mul_resolvent_offDiag_le_goe`) and `abs_integral_d4_edgeProductTest_le_goe` along `S = Matrix.symmElementary a j`.
2. **Off-diagonal and diagonal coordinates**: `abs_integral_offDiag_coord_le_goe` (`L = 4` expansion with exact `1 / N` variance cancellation) and `abs_integral_diag_coord_le_goe` (`L = 2` expansion with GOE diagonal variance `2 / N`).

**Main declarations**

- Explicit constants: `goeEdgeUpgradeFullConst`, `goeEdgeUpgradeFullConst_def`, `goeEdgeUpgradeFullConst_nonneg`, `goeEdgeOffDiagK3`, `goeEdgeOffDiagK3_def`, `goeEdgeOffDiagK3_zero`, `goeEdgeOffDiagK3_nonneg`, `goeEdgeOffDiagK4`, `goeEdgeOffDiagK4_def`, `goeEdgeOffDiagK4_nonneg`, `goeEdgeOffDiagK5`, `goeEdgeOffDiagK5_def`, `goeEdgeOffDiagK5_nonneg`, `goeEdgeDiagK2`, `goeEdgeDiagK2_def`, `goeEdgeDiagK2_nonneg`, `goeEdgeDiagK3`, `goeEdgeDiagK3_def`, `goeEdgeDiagK3_nonneg`.
- Single-coordinate bounds: `abs_integral_offDiag_coord_le_goe`, `abs_integral_diag_coord_le_goe`.

**Literature-linked results**

- *theorem, related* — Third-, fourth-, and fifth-order off-diagonal coordinate cumulant estimates for edge Green-function comparison. (15 declarations; Tao & Vu 2010; Lee & Yin 2014; Erdős, Yau & Yin 2012)

**Sources**: [Tao 2012](https://doi.org/10.1090/gsm/132), *Topics in Random Matrix Theory*; [Tao & Vu 2010](https://doi.org/10.1007/s00220-010-1044-5), *Random Matrices: Universality of Local Eigenvalue Statistics up to the Edge*; [Lee & Yin 2014](https://doi.org/10.1215/00127094-2414767), *A necessary and sufficient condition for edge universality of Wigner matrices*; [Erdős, Yau & Yin 2012](https://doi.org/10.1016/j.aim.2011.12.010), *Rigidity of eigenvalues of generalized Wigner matrices*


### GOE Edge Green Function Interpolation Derivative and Comparison Engine

`PaperLib.Probability.RandomMatrixUniversality.GoeEdgeGreenComparison.GoeGreenDerivative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/GoeEdgeGreenComparison/GoeGreenDerivative.lean) · 4 public theorems · 1 definitions · 684 lines

Under standard Lean axioms, main real-symmetric (`β = 1`) Wigner--GOE comparison theorem for smoothed spectral-edge indicator test functions:

1. **Real-symmetric interpolation derivative**: `hasDerivAt_integral_edgeProductTest_interp_goe`, differentiating `θ ↦ E[edgeProductTest k (smoothedEdgeCount (interpRealWignerGoe A θ))]` into diagonal and strictly upper-triangular `Matrix.symmElementary` directional derivatives.
2. **Main GOE edge comparison theorem**: `goeEdgeComparisonConst`, `goeEdgeComparisonConst_def`, `goeEdgeComparisonConst_nonneg`, and `abs_integral_edgeProductTest_sub_le_goe`, summing the single-coordinate `L = 4` off-diagonal (with `GreenUpgrade` at `κ_3`) and `L = 2` diagonal cumulant bounds from `GoeCoordCumulants` and applying the mean value theorem on `[0, π / 2]`.

**Main declarations**

- `ProbabilityTheory.hasDerivAt_integral_edgeProductTest_interp_goe`.
- `ProbabilityTheory.goeEdgeComparisonConst`, `ProbabilityTheory.goeEdgeComparisonConst_def`, `ProbabilityTheory.goeEdgeComparisonConst_nonneg`.
- `ProbabilityTheory.abs_integral_edgeProductTest_sub_le_goe`.

**Literature-linked results**

- *theorem, related* — Differentiation of edge product resolvent tests along Wigner–GOE interpolation and quantitative difference bounds. (4 declarations; Tao & Vu 2010; Lee & Yin 2014; Bourgade, Erdős & Yau 2014)

**Sources**: [Tao 2012](https://doi.org/10.1090/gsm/132), *Topics in Random Matrix Theory*; [Tao & Vu 2010](https://doi.org/10.1007/s00220-010-1044-5), *Random Matrices: Universality of Local Eigenvalue Statistics up to the Edge*; [Lee & Yin 2014](https://doi.org/10.1215/00127094-2414767), *A necessary and sufficient condition for edge universality of Wigner matrices*; [Bourgade, Erdős & Yau 2014](https://doi.org/10.1007/s00220-014-2120-z), *Edge Universality of Beta Ensembles*


### GOE Interpolation Bridge, Edge Semicircle Tail Bounds, and Soft-Edge Transfer

`PaperLib.Probability.RandomMatrixUniversality.GoeEdgeGreenComparison.GoeInterpBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/GoeEdgeGreenComparison/GoeInterpBridge.lean) · 12 public theorems · 3 definitions · 1,059 lines

Under standard Lean axioms, bridge from `IsNormalizedTruncRealWigner` to `IsInterpolatedRealWigner`, local semicircle edge sandwich and resolvent good-event tail bounds for interpolated Wigner--GOE ensembles, and truncation-to-original soft-edge universality transfer for real symmetric (`β = 1`) standard Wigner ensembles.

**Main declarations**

- `ProbabilityTheory.truncRealMomentSeq`, `ProbabilityTheory.truncRealMomentSeq_def`, `ProbabilityTheory.truncRealMomentSeq_zero`, `ProbabilityTheory.truncRealMomentSeq_succ`.
- `ProbabilityTheory.IsNormalizedTruncRealWigner.isInterpolatedRealWigner`, `ProbabilityTheory.exists_interpolatedRealWigner_of_standard_wigner`.
- `ProbabilityTheory.exists_isInterpolatedRealWigner_gaussianEnsemble_one`, `ProbabilityTheory.not_isInterpolatedRealWigner_zero`.
- `ProbabilityTheory.eventually_prob_not_mem_edgeResolventGood_interp_goe`, `ProbabilityTheory.tendsto_edgeSandwichGoodEvent_compl_trunc_goe`, `ProbabilityTheory.tendsto_edgeSandwichGoodEvent_compl_goe`.
- `ProbabilityTheory.tendsto_edgeEigGapProb_sub_of_trunc_goe`, `ProbabilityTheory.tendsto_edgeEigGapProb_of_trunc_goe`.

**Literature-linked results**

- *theorem, related* — Moment-matched truncated real Wigner sequences and Wigner–GOE interpolation predicates. (6 declarations; Tao & Vu 2010; Lee & Yin 2014)
- *theorem, related* — Edge local semicircle control along interpolated ensembles and transfer of Tracy–Widom GOE edge universality. (6 declarations; Tao & Vu 2010; Lee & Yin 2014; Soshnikov 1999)

**Sources**: [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Tao & Vu 2010](https://doi.org/10.1007/s00220-010-1044-5), *Random Matrices: Universality of Local Eigenvalue Statistics up to the Edge*; [Lee & Yin 2014](https://doi.org/10.1215/00127094-2414767), *A necessary and sufficient condition for edge universality of Wigner matrices*; [Soshnikov 1999](https://doi.org/10.1007/s002200050743), *Universality at the Edge of the Spectrum in Wigner Random Matrices*


### GOE Edge Green Function 1-Step Cumulant Upgrade

`PaperLib.Probability.RandomMatrixUniversality.GoeEdgeGreenComparison.GreenUpgrade` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/GoeEdgeGreenComparison/GreenUpgrade.lean) · 3 public theorems · 4 definitions · 1,052 lines

standard Lean axioms 1-step Stein--Cumulant upgrade bound for `E[φ(M) * (M - z • 1)⁻¹ a k]` (`a ≠ k`) near the spectral edge (`3 / 2 ≤ z.re`, `0 < z.im`) for an interpolated real-symmetric (`β = 1`) Wigner--GOE matrix `M(θ) = cos θ • A + sin θ • G` and an abstract `C^3` matrix test functional `φ`.

**Main declarations**

- Upgrade constant: `goeEdgeUpgradeConst`, `goeEdgeUpgradeConst_def`, `goeEdgeUpgradeConst_nonneg`.
- Main theorem: `norm_integral_test_mul_resolvent_offDiag_le_goe`.

**Literature-linked results**

- *theorem, related* — One-step Taylor/cumulant bound upgrading off-diagonal edge resolvent expectation estimates. (3 declarations; Tao & Vu 2010; Lee & Yin 2014)

**Sources**: [Tao 2012](https://doi.org/10.1090/gsm/132), *Topics in Random Matrix Theory*; [Tao & Vu 2010](https://doi.org/10.1007/s00220-010-1044-5), *Random Matrices: Universality of Local Eigenvalue Statistics up to the Edge*; [Lee & Yin 2014](https://doi.org/10.1215/00127094-2414767), *A necessary and sufficient condition for edge universality of Wigner matrices*


### Interpolated Real Wigner--GOE Cumulant Expansion Engine

`PaperLib.Probability.RandomMatrixUniversality.GoeEdgeGreenComparison.RealCumulantEngine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/GoeEdgeGreenComparison/RealCumulantEngine.lean) · 16 public theorems · 1 definitions · 901 lines

standard Lean axioms Stein--Cumulant engine for interpolated real symmetric (`β = 1`) Wigner--GOE matrices `M(θ) = cos θ • A + sin θ • G`. Every entry of `α • A + β • G` is real (`IsRealSymmetricEnsemble`) and varies strictly along `Matrix.symmElementary a k`, with GOE variances `N⁻¹` (`a ≠ k`) and `2 * N⁻¹` (`a = k`).

**Main declarations**

- `ProbabilityTheory.IsInterpolatedRealWigner`, `ProbabilityTheory.realSymmetric_eq_sum_symmElementary`.
- `ProbabilityTheory.IsInterpolatedRealWigner.isHermitian_interp`, `isRealSymmetric_interp`, `measurable_interp`, `integrable_interp_entry_mul_of_bdd`.
- `ProbabilityTheory.norm_integral_real_lincomb_mul_offDiag_sub_expansion_le`, `norm_integral_real_mul_offDiag_sub_expansion_le`, `norm_integral_real_deriv_offDiag_sub_expansion_le`.
- `ProbabilityTheory.norm_integral_real_lincomb_mul_diag_sub_expansion_le`, `norm_integral_real_mul_diag_sub_expansion_le`, `norm_integral_real_deriv_diag_sub_expansion_le`.
- `ProbabilityTheory.abs_integral_real_deriv_offDiag_sub_expansion_le`, `abs_integral_real_deriv_diag_sub_expansion_le`.

**Literature-linked results**

- *theorem, related* — Symmetric elementary basis expansions and multi-coordinate Lindeberg cumulant expansion along Wigner–GOE paths. (16 declarations; Tao & Vu 2010; Tao & Vu 2011)

**Sources**: [Tao 2012](https://doi.org/10.1090/gsm/132), *Topics in Random Matrix Theory*; [Tao & Vu 2010](https://doi.org/10.1007/s00220-010-1044-5), *Random Matrices: Universality of Local Eigenvalue Statistics up to the Edge*; [Tao & Vu 2011](https://doi.org/10.1007/s11511-011-0061-3), *Random matrices: Universality of local eigenvalue statistics*


### Real-Symmetric Wigner Entry Truncation and Wigner--GOE Interpolation

`PaperLib.Probability.RandomMatrixUniversality.GoeEdgeGreenComparison.TruncRealWigner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/GoeEdgeGreenComparison/TruncRealWigner.lean) · 25 public theorems · 14 definitions · 1,341 lines

Flags: 1 formalization caveat

Under standard Lean axioms, entry-level truncation, recentering, exact `N⁻¹` off-diagonal variance normalization, high-probability `ℓ²` operator-norm closeness, and continuous real Wigner--GOE interpolation with uniform `θ`-independent moment bounds and sub-Gaussian `ℓ²` operator-norm tails for real symmetric (`β = 1`) standard Wigner ensembles.

**Main declarations**

- Real symmetric reconstruction: `realSymmOfCoord`, `realSymmOfCoord_def`, `realSymmOfCoord_apply_of_le`, `realSymmOfCoord_apply_of_gt`, `isHermitian_realSymmOfCoord`, `isRealSymmetricEnsemble_realSymmOfCoord`.
- Real-symmetric entry truncation: `truncRealCoord`, `truncRealCoord_def`, `truncRealWignerMatrix`, `truncRealWignerMatrix_def`, `isHermitian_truncRealWignerMatrix`, `isRealSymmetricEnsemble_truncRealWignerMatrix`, `measurable_truncRealWignerMatrix_apply`.
- Normalized truncated real Wigner ensembles: `IsNormalizedTruncRealWigner`, `exists_isNormalizedTruncRealWigner`, `truncRealWignerMatrix_l2_opNorm_sub_tail`, `exists_isNormalizedTruncRealWigner_gaussianEnsemble_one`, `not_isNormalizedTruncRealWigner_zero`.
- Continuous real Wigner--GOE interpolation: `interpRealWignerGoe`, `interpRealWignerGoe_def`, `interpRealWignerGoe_zero`, `interpRealWignerGoe_pi_div_two`, `isHermitian_interpRealWignerGoe`, `isRealSymmetricEnsemble_interpRealWignerGoe`, `measurable_interpRealWignerGoe_apply`, `IsNormalizedTruncRealWigner.isAsymptoticWignerMatrix_interpRealWignerGoe`, `interpRealMomentSeq`, `interpRealMomentSeq_def`, `hasUniformMoments_interpRealWignerGoe_seq`, `measureReal_interpRealWignerGoe_l2_opNorm_gt_le`, `IsNormalizedTruncRealWigner.measureReal_interpRealWignerGoe_l2_opNorm_gt_le`.

**Literature-linked results**

- *theorem, related* — Coordinate symmetric matrix builders and truncated, recentered, variance-normalized real Wigner ensembles. (13 declarations; Tao & Vu 2010; Lee & Yin 2014)
- *theorem, related* — Truncation coupling, variance closeness, and high-moment stability for real-symmetric Wigner matrices. (12 declarations; Tao & Vu 2010; Lee & Yin 2014; Erdős, Yau & Yin 2012)

**Sources**: [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Tao & Vu 2010](https://doi.org/10.1007/s00220-010-1044-5), *Random Matrices: Universality of Local Eigenvalue Statistics up to the Edge*; [Lee & Yin 2014](https://doi.org/10.1215/00127094-2414767), *A necessary and sufficient condition for edge universality of Wigner matrices*; [Erdős, Yau & Yin 2012](https://doi.org/10.1016/j.aim.2011.12.010), *Rigidity of eigenvalues of generalized Wigner matrices*


### Stage-A Edge Lindeberg Comparison (`H₁ ↔ H̃`)

`PaperLib.Probability.RandomMatrixUniversality.GoeEdgeLindeberg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/GoeEdgeLindeberg.lean) · 4 public theorems · 1 definitions · 1,497 lines

standard Lean axioms Stage-A Lindeberg comparison between a bounded real symmetric asymptotic Wigner matrix `(H₁, P₁)` and its exact 2-point moment-matching ensemble `twoPointEnsembleMeasure S M₃`:

1. `integral_edgeImTrace_pow_lindeberg_le`: `L^p` comparison for `edgeImTrace` outside the semicircle edge (`2 + N^(-2/3 + 10 δ) ≤ |E| ≤ 8 √c₂ + 1`) via weighted discrete Grönwall.
2. `no_outliers_of_lindeberg`: transfer of the no-outliers probability bound from the 2-point ensemble to `H₁` via grid covering, Markov's inequality, and `TraceNormBound`.
3. `integral_im_trace_lindeberg_le`: bulk-tail Lindeberg comparison for `edgeImTrace` at scale `η₀ = N^(-2/3)` near the spectral edge `2`.
4. `edgeCutoff_lindeberg_compare`: Stage-A comparison for `twEdgeCut₁ ∘ edgeResolventInt` at sub-microscopic scale `η₂ = N^(-2/3 - γ_η)` via vertical resolvent extension.

**Public declarations** (extracted from source; the module docstring lists none)

`integral_edgeImTrace_pow_lindeberg_le`, `no_outliers_of_lindeberg`, `integral_im_trace_lindeberg_le`, `edgeCutoff_lindeberg_compare`

**Literature-linked results**

- *theorem, close match* — Proved spectral universality bounds, correlation kernel limits, and local semicircle estimates in RandomMatrixUniversality.GoeEdgeLindeberg (Stage-A Edge Lindeberg Comparison (H1 and H)). (4 declarations; Tao & Vu 2011; Tao & Vu 2010; Lee & Yin 2014; Lytova & Pastur 2009)

**Sources**: [Tao 2012](https://doi.org/10.1090/gsm/132), *Topics in Random Matrix Theory*; [Erdős & Yau 2017](https://doi.org/10.1090/cln/028), *A Dynamical Approach to Random Matrix Theory*; [Tao & Vu 2011](https://doi.org/10.1007/s11511-011-0061-3), *Random matrices: Universality of local eigenvalue statistics*; [Tao & Vu 2010](https://doi.org/10.1007/s00220-010-1044-5), *Random Matrices: Universality of Local Eigenvalue Statistics up to the Edge*; [Lee & Yin 2014](https://doi.org/10.1215/00127094-2414767), *A necessary and sufficient condition for edge universality of Wigner matrices*; [Lytova & Pastur 2009](https://doi.org/10.1214/09-aop452), *Central limit theorem for linear eigenvalue statistics of random matrices with independent entries*


### Edge Truncation, Two-Point Matching, and Order-1 Gaussian Divisibility

`PaperLib.Probability.RandomMatrixUniversality.GoeEdgeTruncation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/GoeEdgeTruncation.lean) · 56 public theorems · 17 definitions · 1,462 lines

Flags: 6 formalization caveats

Foundations (under standard Lean axioms) for the truncation, matching, and Gaussian-divisibility steps in real symmetric Wigner soft-edge universality:

1. Truncation `H = H^{(1)} + D_N` at threshold `N^(-φ)` (`φ = ε / (4 (4 + ε))`) under uniform `(4 + ε)`-moments, with tail probability, mean-shift operator norm, entry bound, variance shift, asymptotic Wigner preservation, and uniform 4th/5th-moment bounds.
2. Exact 2-point bounded matching ensemble `twoPointEnsembleMeasure` (matching 1st/2nd/3rd moments off-diagonal and 1st/2nd on-diagonal) and matching Gaussian ensemble `gaussEnsembleMeasure`, including the exact GOE pushforward identity `gaussEnsembleMeasure_goe_map_eq`.
3. Diagonal adjustment `diagAdjVariance`, exact row-sum-1 rescaling `rescaledAdjVariance`, and order-1 Gaussian divisibility decomposition `baseDivVariance` with exact pushforward law.

**Public declarations** (extracted from source; the module docstring lists none)

`edgeTruncExp`, `edgeTruncExp_def`, `edgeTruncExp_pos`, `edgeTruncExp_lt_quarter`, `edgeTruncExp_exponent_eq`, `truncRawMatrix`, `truncRawMatrix_def`, `truncRawMatrix_apply`, `truncMeanShift`, `truncMeanShift_def`, `truncMeanShift_apply`, `twTruncWigMat₁`, `twTruncWigMat_def₁`, `truncWignerMatrix_apply`, `measureReal_ne_truncRawMatrix_le`, `norm_truncMeanShift_le`, `l2_opNorm_truncMeanShift_le`, `norm_truncWignerMatrix_le`, `abs_variance_truncWignerMatrix_sub_le`, `isRealSymmetricEnsemble_truncWignerMatrix`, `isAsymptoticWignerMatrix_truncWignerMatrix`, `integral_norm_truncWignerMatrix_pow_four_le`, `integral_norm_truncWignerMatrix_pow_five_le`, `GoeUpTri`, `symmMatrixOfCoords`, `symmMatrixOfCoords_def`, `symmMatrixOfCoords_apply_of_le`, `symmMatrixOfCoords_apply_of_gt`, `symmMatrixOfCoords_isHermitian`, `isRealSymmetricEnsemble_symmMatrixOfCoords`, `continuous_symmMatrixOfCoords`, `twoPointMatchMeasure`, `twoPointMatchMeasure_def`, `symmTwoPointMeasure`, `symmTwoPointMeasure_def`, `twoPointMatchMeasure_moments`, `symmTwoPointMeasure_moments`, `twoPointEnsembleMeasure`, `twoPointEnsembleMeasure_def`, `gaussEnsembleMeasure` …

**Literature-linked results**

- *theorem, close match* — Proved spectral universality bounds, correlation kernel limits, and local semicircle estimates in RandomMatrixUniversality.GoeEdgeTruncation (Edge Truncation, Two-Point Matching, and Order-1 Gaussian Divisibility). (15 declarations; Tao & Vu 2011; Tao & Vu 2010; Lee & Yin 2014; Lytova & Pastur 2009)
- *theorem, close match* — Proved spectral universality bounds, correlation kernel limits, and local semicircle estimates in RandomMatrixUniversality.GoeEdgeTruncation (Edge Truncation, Two-Point Matching, and Order-1 Gaussian Divisibility). (15 declarations; Tao & Vu 2011; Tao & Vu 2010; Lee & Yin 2014; Lytova & Pastur 2009)
- *theorem, close match* — Proved spectral universality bounds, correlation kernel limits, and local semicircle estimates in RandomMatrixUniversality.GoeEdgeTruncation (Edge Truncation, Two-Point Matching, and Order-1 Gaussian Divisibility). (15 declarations; Tao & Vu 2011; Tao & Vu 2010; Lee & Yin 2014; Lytova & Pastur 2009)
- *theorem, close match* — Proved spectral universality bounds, correlation kernel limits, and local semicircle estimates in RandomMatrixUniversality.GoeEdgeTruncation (Edge Truncation, Two-Point Matching, and Order-1 Gaussian Divisibility). (11 declarations; Tao & Vu 2011; Tao & Vu 2010; Lee & Yin 2014; Lytova & Pastur 2009)

**Sources**: [Tao 2012](https://doi.org/10.1090/gsm/132), *Topics in Random Matrix Theory*; [Erdős & Yau 2017](https://doi.org/10.1090/cln/028), *A Dynamical Approach to Random Matrix Theory*; [Tao & Vu 2011](https://doi.org/10.1007/s11511-011-0061-3), *Random matrices: Universality of local eigenvalue statistics*; [Tao & Vu 2010](https://doi.org/10.1007/s00220-010-1044-5), *Random Matrices: Universality of Local Eigenvalue Statistics up to the Edge*; [Lee & Yin 2014](https://doi.org/10.1215/00127094-2414767), *A necessary and sufficient condition for edge universality of Wigner matrices*; [Lytova & Pastur 2009](https://doi.org/10.1214/09-aop452), *Central limit theorem for linear eigenvalue statistics of random matrices with independent entries*


### Haar-Orthogonal Spectral Reconstruction and Uniform First-Row Law for the GOE

`PaperLib.Probability.RandomMatrixUniversality.GoeEigenvaluePfaffian.HaarSpectralLaw` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/GoeEigenvaluePfaffian/HaarSpectralLaw.lean) · 27 public theorems · 2 definitions · 753 lines

This module establishes the Haar-orthogonal spectral decomposition of the unscaled real symmetric GOE matrix (`ProbabilityTheory.unscaledGoeMatrixReal m` under `ProbabilityTheory.gaussianMatrixMeasure m`): $$ G \stackrel{d}{=} U^T \mathrm{diag}(\lambda_1, \dots, \lambda_m) U \stackrel{d}{=} U \mathrm{diag}(\lambda_1, \dots, \lambda_m) U^T, $$ where `U` is distributed according to the normalized Haar probability measure `TauCeti.haarProb (Matrix.orthogonalGroup (Fin m) ℝ)` independently of the ordered GOE eigenvalues `λ = ProbabilityTheory.goeUnscaledOrderedEigenvalues m g`, and proves that the first row `ProbabilityTheory.orthogonalGroupFirstRow m hm U` of `U` has the exact uniform surface law `TauCeti.Probability.uniformSphereMeasure (EuclideanSpace ℝ (Fin m))` on `S^{m - 1}` and is independent of the eigenvalues `λ`.

**Main declarations**

- `ProbabilityTheory.realSymEigenvalues`, `ProbabilityTheory.realSymEigenvalues_congr`, `ProbabilityTheory.realSymEigenvalues_unscaledGoeMatrixReal`, `ProbabilityTheory.realSymEigenvalues_conj_orthogonal`, `ProbabilityTheory.realSymEigenvalues_diagonal_of_antitone`, `ProbabilityTheory.exists_orthogonal_diag_realSymEigenvalues`: ordered eigenvalues of real symmetric matrices, orthogonal conjugation invariance, congruence with `unscaledGoeMatrixReal`, and orthogonal diagonalization in decreasing eigenvalue order.
- `ProbabilityTheory.orthogonalGroupFirstRow`, `ProbabilityTheory.map_orthogonalGroupFirstRow_haarProb`, `ProbabilityTheory.mulVec_orthogonalGroupFirstRow_of_conj_diagonal`, `ProbabilityTheory.rankOne_conj_diagonal_apply`, `ProbabilityTheory.diag_sub_rankOne_eq_conj_diagonal_tail`: first-row map `O(m) → S^{m - 1}`, its pushforward under `TauCeti.haarProb` to `uniformSphereMeasure`, and rank-one first-row eigenprojection identities.
- `ProbabilityTheory.map_conj_diagonal_haarProb_prod_gaussianMatrixMeasure`, `ProbabilityTheory.map_transpose_conj_diagonal_haarProb_prod_gaussianMatrixMeasure`, `ProbabilityTheory.map_conj_diagonal_haarProb_prod_eigenvalueLaw`, `ProbabilityTheory.map_transpose_conj_diagonal_haarProb_prod_eigenvalueLaw`, `ProbabilityTheory.map_orthogonalGroupFirstRow_prod_goeUnscaledOrderedEigenvalues`, `ProbabilityTheory.indepFun_orthogonalGroupFirstRow_goeUnscaledOrderedEigenvalues`, `ProbabilityTheory.measureReal_unscaledGoeMatrixReal_eq_haar_prod`: Haar-orthogonal spectral reconstruction laws, `(u, λ)` independence, and event-probability transfer.

**Literature-linked results**

- *theorem, related* — Antitone ordered real-symmetric eigenvalues and orthogonal conjugation spectral invariants. (11 declarations; Collins & Śniady 2006; Dyson 1962)
- *theorem, related* — Independence of GOE ordered eigenvalues and Haar-orthogonal eigenvectors, plus Householder rank-one reduction. (16 declarations; Collins & Śniady 2006; Dyson 1962)

**Sources**: [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Collins & Śniady 2006](https://doi.org/10.1007/s00220-006-1554-3), *Integration with Respect to the Haar Measure on Unitary, Orthogonal and Symplectic Group*; [Dyson 1962](https://doi.org/10.1063/1.1703773), *Statistical Theory of the Energy Levels of Complex Systems. I*


### Hermite Volterra Integrals, Tridiagonal Skew-Gram Inverse, and Vandermonde Factorization

`PaperLib.Probability.RandomMatrixUniversality.GoeEigenvaluePfaffian.HermiteVolterra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/GoeEigenvaluePfaffian/HermiteVolterra.lean) · 41 public theorems · 4 definitions · 1,132 lines

This module develops the total and Volterra integrals of the normalized real Hermite functions `TauCeti.hermiteFunction`, their exact derivative/Volterra two-step recurrences, the exact even-dimensional (`N = 2 * (m + 1)`) skew-symmetric tridiagonal inverse of the Hermite skew-Gram matrix `A_∞ = skewGram Set.univ (fun k : Fin N ↦ TauCeti.hermiteFunction k.val)`, and the Hermite--Vandermonde determinant factorization for weighted Hermite matrices.

**Main declarations**

- `ProbabilityTheory.hermitePsiTotal`, `ProbabilityTheory.hermitePsiTotal_odd`, `ProbabilityTheory.hermitePsiTotal_one`, `ProbabilityTheory.hermitePsiTotal_zero_pos`, `ProbabilityTheory.hermitePsiTotal_even_pos`: total integrals `I_k = ∫ ψ_k`, vanishing for odd `k`, and strict positivity for even `k`.
- `ProbabilityTheory.hermitePsiVolterra`, `ProbabilityTheory.hermitePsiVolterra_eq_tail_sub_half_total`, `ProbabilityTheory.hermitePsiVolterra_sub_eq_setIntegral_Ioc`, `ProbabilityTheory.abs_hermitePsiVolterra_le`, `ProbabilityTheory.continuous_hermitePsiVolterra`, `ProbabilityTheory.hasDerivAt_hermitePsiVolterra`, `ProbabilityTheory.integrable_hermiteFunction_mul_volterra`, `ProbabilityTheory.tendsto_hermitePsiVolterra_atTop`: the Volterra transform `(E ψ_k)(x) = (1 / 2) ∫ realSign (y - x) ψ_k(y) dy`, its tail and interval-difference identities, uniform bound, smoothness (`(E ψ_k)' = -ψ_k`), product integrability, and limit at `+∞`.
- `ProbabilityTheory.tendsto_hermiteFunction_atTop`, `ProbabilityTheory.tendsto_hermiteFunction_atBot`, `ProbabilityTheory.integral_Ioi_deriv_hermiteFunction`, `ProbabilityTheory.integral_Ioi_deriv_hermiteFunction_eq`, `ProbabilityTheory.integral_Ioc_deriv_hermiteFunction`, `ProbabilityTheory.integral_deriv_hermiteFunction`, `ProbabilityTheory.sqrt_succ_mul_hermitePsiTotal`, `ProbabilityTheory.sqrt_succ_mul_hermitePsiVolterra_sub`: vanishing at `±∞`, FTC identities for the Hermite derivative ladder, and exact two-step recurrences for `I_k` and `E ψ_k`.
- `ProbabilityTheory.hermiteTridiagInv`, `ProbabilityTheory.hermiteTridiagInv_apply`, `ProbabilityTheory.hermiteTridiagInv_transpose`, `ProbabilityTheory.hermiteTridiagInv_mulVec_apply`, `ProbabilityTheory.hermiteTridiagInv_mulVec_eq_zero`, `ProbabilityTheory.hermiteTridiagInv_mulVec_total`, `ProbabilityTheory.hermiteTridiagInv_mulVec_hermiteFunction_of_lt`, `ProbabilityTheory.hermiteTridiagInv_mulVec_hermiteFunction_last`, `ProbabilityTheory.hermiteTridiagInv_mulVec_volterra_of_lt`, `ProbabilityTheory.hermiteTridiagInv_mulVec_volterra_last`, `ProbabilityTheory.skewGram_hermiteFunction_univ_apply`, `ProbabilityTheory.skewGram_hermiteFunction_univ_mul_tridiagInv`, `ProbabilityTheory.hermiteTridiagInv_det_ne_zero`, `ProbabilityTheory.hermiteTridiagInv_det_pos`, `ProbabilityTheory.skewGram_hermiteFunction_univ_det_pos`: exact skew-symmetric tridiagonal inverse `J_N` satisfying `A_∞ * J_N = 1`, `J_N * A_∞ = 1`, and strict positivity of `det J_N` and `det A_∞` for even `N = 2 * (m + 1)`.
- `ProbabilityTheory.hermitePolyDetConst`, `ProbabilityTheory.hermitePolyDetConst_pos`, `ProbabilityTheory.hermitePolyDetConst_ne_zero`, `ProbabilityTheory.det_mul_hermiteFunction_eq`, `ProbabilityTheory.det_mul_hermiteFunction_mul_realSign_eq`: Hermite--Vandermonde determinant factorizations for weighted Hermite function matrices `w(x_j) ψ_i(x_j)`.

**Literature-linked results**

- *theorem, related* — Hermite function total integrals, Volterra transforms (E psi_k), and explicit tridiagonal inverse skew-Gram matrix J_N. (13 declarations; Tracy & Widom 1996; Dyson & Mehta 1963; Mehta & Dyson 1963)
- *theorem, related* — Hermite function total integrals, Volterra transforms (E psi_k), and explicit tridiagonal inverse skew-Gram matrix J_N. (13 declarations; Tracy & Widom 1996; Dyson & Mehta 1963; Mehta & Dyson 1963)
- *theorem, related* — Skew-Gram inversion identity and Hermite–Vandermonde factorization underpinning the GOE Pfaffian. (15 declarations; Tracy & Widom 1996; Dyson & Mehta 1963; Mehta & Dyson 1963)

**Sources**: [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Tracy & Widom 1996](https://doi.org/10.1007/bf02099545), *On orthogonal and symplectic matrix ensembles*; [Dyson & Mehta 1963](https://doi.org/10.1063/1.1704008), *Statistical Theory of the Energy Levels of Complex Systems. IV*; [Mehta & Dyson 1963](https://doi.org/10.1063/1.1704009), *Statistical Theory of the Energy Levels of Complex Systems. V*


### Eigenvalue Bridges, $\lambda_1^*$ Stability, and Rayleigh Bounds for Real Symmetric Matrices

`PaperLib.Probability.RandomMatrixUniversality.GoeEigenvaluePfaffian.MaxStarStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/GoeEigenvaluePfaffian/MaxStarStability.lean) · 22 public theorems · 1 definitions · 602 lines

Establishes the spectral bridges and $\lambda_1^*$ perturbation theory complementing `PaperLib.Probability.RandomMatrixUniversality.GoeEigenvaluePfaffian.MinorLaw`:

1. **Real/complex `eigenvalues₀` bridges and block conjugation invariance**: `ProbabilityTheory.coe_eigenvalues₀_unscaledGoeMatrix`, `ProbabilityTheory.eigenvalues₀_submatrix_equiv`, `ProbabilityTheory.eigenvalues₀_fromBlocks_unscaledGoeMinor`, and `ProbabilityTheory.eigenvalues₀_conj_orthogonal_fromBlocks`.
2. **Norm-eigenvalue functional $\lambda_1^*$, Hoffman--Wielandt Lipschitz stability, and Rayleigh characterizations**: `ProbabilityTheory.realSymMaxStar` (`√((λ₁(A)² + Tr(A²)) / 2)`), its exact rank-one positive-semidefinite evaluation `ProbabilityTheory.realSymMaxStar_smul_vecMulVec`, its `1`-Lipschitz Frobenius perturbation bound `ProbabilityTheory.abs_realSymMaxStar_sub_le` via `Matrix.IsHermitian.sum_sq_eigenvalues₀_sub_le_frobenius_norm_sub_sq`, submatrix Frobenius monotonicity `ProbabilityTheory.trace_sq_submatrix_le`, and the Rayleigh quotient characterizations `ProbabilityTheory.eigenvalues₀_zero_gt_iff_exists_rayleigh` and `ProbabilityTheory.eigenvalues₀_zero_ge_iff_exists_rayleigh`.

**Main declarations**

- `ProbabilityTheory.coe_eigenvalues₀_unscaledGoeMatrix`, `ProbabilityTheory.eigenvalues₀_submatrix_equiv`, `ProbabilityTheory.eigenvalues₀_fromBlocks_unscaledGoeMinor`, `ProbabilityTheory.eigenvalues₀_conj_orthogonal_fromBlocks`.
- `ProbabilityTheory.realSymMaxStar`, `ProbabilityTheory.realSymMaxStar_def`, `ProbabilityTheory.realSymMaxStar_nonneg`, `ProbabilityTheory.realSymMaxStar_sq`, `ProbabilityTheory.realSymMaxStar_congr`, `ProbabilityTheory.realSymMaxStar_conj_orthogonal`, `ProbabilityTheory.realSymMaxStar_submatrix_equiv`, `ProbabilityTheory.abs_eigenvalues₀_zero_le_realSymMaxStar`, `ProbabilityTheory.eigenvalues₀_le_realSymMaxStar`, `ProbabilityTheory.realSymMaxStar_le_sqrt_trace_sq`, `ProbabilityTheory.sqrt_trace_sq_le_sqrt_two_mul_realSymMaxStar`, `ProbabilityTheory.abs_eigenvalues₀_le_sqrt_two_mul_realSymMaxStar`, `ProbabilityTheory.realSymMaxStar_eq_of_posSemidef_rank_le_one`, `ProbabilityTheory.realSymMaxStar_smul_vecMulVec`, `ProbabilityTheory.abs_realSymMaxStar_sub_le`, `ProbabilityTheory.trace_sq_submatrix_le`, `ProbabilityTheory.abs_realSymMaxStar_submatrix_sub_le`, `ProbabilityTheory.eigenvalues₀_zero_gt_iff_exists_rayleigh`, `ProbabilityTheory.eigenvalues₀_zero_ge_iff_exists_rayleigh`.

**Literature-linked results**

- *theorem, related* — Rayleigh-quotient max-eigenvalue stability and orthogonal-block spectral identities. (11 declarations; Hoffman & Wielandt 1953; Tracy & Widom 1996)
- *theorem, related* — Rayleigh-quotient max-eigenvalue stability and orthogonal-block spectral identities. (11 declarations; Hoffman & Wielandt 1953; Tracy & Widom 1996)

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Hoffman & Wielandt 1953](https://doi.org/10.1215/s0012-7094-53-02004-3), *The variation of the spectrum of a normal matrix*; [Tracy & Widom 1996](https://doi.org/10.1007/bf02099545), *On orthogonal and symplectic matrix ensembles*


### Closed-Form Selberg--Mehta Normalization Constant for the Real Symmetric GOE

`PaperLib.Probability.RandomMatrixUniversality.GoeEigenvaluePfaffian.MehtaNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/GoeEigenvaluePfaffian/MehtaNorm.lean) · 19 public theorems · 4 definitions · 1,102 lines

Evaluation under standard Lean axioms of the Weyl-chamber and full-space Selberg--Mehta partition functions and normalization constant for the `N × N` real symmetric Gaussian Orthogonal Ensemble (`N ≥ 1`), derived by combining the Dumitriu--Edelman `β = 1` tridiagonal simplex factorization (from `GoeEigenvaluePfaffian.OrderedDensity`) with the unit-mass normalization of the symmetric half-integer Dirichlet chart density (`TauCeti.Probability.lintegral_dirichletChartPDF_eq_one` at concentration `(1 / 2, ..., 1 / 2)`).

**Main declarations**

- `ProbabilityTheory.goeMehtaConst`, `ProbabilityTheory.goeMehtaConst_def`, `ProbabilityTheory.goeMehtaConst_zero`, `ProbabilityTheory.goeMehtaConst_succ`, `ProbabilityTheory.goeMehtaConst_pos`, `ProbabilityTheory.goeMehtaConst_ne_zero`: the Selberg--Mehta Weyl-chamber partition constant `2 ^ (N / 2) * ∏ i : Fin N, Real.Gamma ((i + 1) / 2)`, its step recurrence, and strict positivity.
- `ProbabilityTheory.goeMehtaConst_one`, `ProbabilityTheory.goeMehtaConst_two`, `ProbabilityTheory.goeMehtaConst_three`, `ProbabilityTheory.goeMehtaConst_four`: explicit closed forms `√(2π)`, `2 √π`, `√2 · π`, and `2π` for `1 ≤ N ≤ 4`.
- `ProbabilityTheory.goeRescaledNormConst_eq_inv_goeMehtaConst`, `ProbabilityTheory.inv_goeRescaledNormConst_eq_goeMehtaConst`, `ProbabilityTheory.setIntegral_goeRescaledWeight_eq_goeMehtaConst`, `ProbabilityTheory.integral_goeRescaledSymmWeight_eq_factorial_mul_goeMehtaConst`, `ProbabilityTheory.goeRescaledOrderedDensity_eq_div_goeMehtaConst`: closed-form evaluations of `goeRescaledNormConst N`, the Weyl-chamber integral of `goeRescaledWeight`, the full-space integral of `goeRescaledSymmWeight`, and `goeRescaledOrderedDensity N` for all `N ≥ 1`.
- `ProbabilityTheory.goeRescaledOrderedDensity_one`, `ProbabilityTheory.goeRescaledOrderedDensity_two`, `ProbabilityTheory.goeRescaledOrderedDensity_two_one_neg_one`, `ProbabilityTheory.goeRescaledOrderedDensity_two_neg_one_one`: explicit `N = 1` and `N = 2` ordered eigenvalue density formulas and concrete sign witnesses inside (`![1, -1]`) and outside (`![-1, 1]`) the decreasing Weyl chamber.

**Literature-linked results**

- *theorem, related* — Recursive Selberg-integral evaluation giving the exact closed-form GOE partition normalization constant. (10 declarations; Forrester & Warnaar 2008; Andrews, Askey & Roy 1999; Dyson & Mehta 1963)
- *theorem, related* — Recursive Selberg-integral evaluation giving the exact closed-form GOE partition normalization constant. (9 declarations; Forrester & Warnaar 2008; Andrews, Askey & Roy 1999; Dyson & Mehta 1963)

**Sources**: [Askey 1975](https://doi.org/10.1137/1.9781611970470), *Orthogonal Polynomials and Special Functions*; [Forrester & Warnaar 2008](https://doi.org/10.1090/s0273-0979-08-01221-4), *The importance of the Selberg integral*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Dyson & Mehta 1963](https://doi.org/10.1063/1.1704008), *Statistical Theory of the Energy Levels of Complex Systems. IV*


### Principal Minor Laws, Block Conjugation, and Fubini Orthogonal Invariance for GOE

`PaperLib.Probability.RandomMatrixUniversality.GoeEigenvaluePfaffian.MinorLaw` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/GoeEigenvaluePfaffian/MinorLaw.lean) · 35 public theorems · 11 definitions · 991 lines

Develops the joint principal-minor theory for the unscaled real symmetric Gaussian Orthogonal Ensemble (`ProbabilityTheory.unscaledGoeMatrixReal n` under `ProbabilityTheory.gaussianMatrixMeasure n`):

1. **Principal minors and block permutation conjugation**: `ProbabilityTheory.unscaledGoeMinor` and `ProbabilityTheory.unscaledGoeOffDiag` extract principal submatrices and rectangular off-diagonal blocks along `Finset.orderIsoOfFin`, with an explicit orthogonal block permutation conjugation `ProbabilityTheory.orthogonal_conj_unscaledGoeMinor_eq_fromBlocks` decomposing `unscaledGoeMinor α g` into `(unscaledGoeMinor (α \ γ) g, unscaledGoeOffDiag (α \ γ) γ g, unscaledGoeMinor γ g)`.
2. **Minor pushforward laws, mutual independence, and Fubini orthogonal invariance**: `ProbabilityTheory.map_unscaledGoeMinor_eq`, `ProbabilityTheory.map_unscaledGoeOffDiag_eq`, `ProbabilityTheory.indepFun_unscaledGoeMinor`, `ProbabilityTheory.indepFun_unscaledGoeMinor_pair_offDiag`, `ProbabilityTheory.iIndepFun_unscaledGoeMinor_family`, `ProbabilityTheory.iIndepFun_unscaledGoeMinor`, `ProbabilityTheory.map_unscaledGoeMinor_triple_eq`, `ProbabilityTheory.map_unscaledGoeMinor_conj_orthogonal`, `ProbabilityTheory.map_unscaledGoeOffDiag_left_mul_right_mul`, `ProbabilityTheory.map_unscaledGoeMinor_pair_fiber_mul_offDiag`, and `ProbabilityTheory.indepFun_unscaledGoeMinor_pair_fiber_mul_offDiag`.

**Main declarations**

- `ProbabilityTheory.unscaledGoeMinor`, `ProbabilityTheory.unscaledGoeOffDiag`, `ProbabilityTheory.minorBlockEquiv`, `ProbabilityTheory.minorSumFinEquiv`, `ProbabilityTheory.minorBlockPerm`, `ProbabilityTheory.minorBlockPermOrthogonal`, `ProbabilityTheory.unscaledGoeMinor_submatrix_blockEquiv`, `ProbabilityTheory.orthogonal_conj_unscaledGoeMinor_eq_fromBlocks`, `ProbabilityTheory.isHermitian_fromBlocks_symm`.
- `ProbabilityTheory.map_unscaledGoeMinor_eq`, `ProbabilityTheory.map_unscaledGoeOffDiag_eq`, `ProbabilityTheory.indepFun_unscaledGoeMinor`, `ProbabilityTheory.indepFun_unscaledGoeMinor_pair_offDiag`, `ProbabilityTheory.iIndepFun_unscaledGoeMinor_family`, `ProbabilityTheory.iIndepFun_unscaledGoeMinor`, `ProbabilityTheory.map_unscaledGoeMinor_triple_eq`, `ProbabilityTheory.map_unscaledGoeMinor_conj_orthogonal`, `ProbabilityTheory.map_unscaledGoeOffDiag_left_mul_right_mul`, `ProbabilityTheory.indepFun_unscaledGoeMinor_pair_mul_offDiag`, `ProbabilityTheory.map_unscaledGoeMinor_triple_left_mul_right_mul`, `ProbabilityTheory.map_unscaledGoeMinor_pair_fiber_mul_offDiag`, `ProbabilityTheory.indepFun_unscaledGoeMinor_pair_fiber_mul_offDiag`.

**Literature-linked results**

- *theorem, related* — Principal minor projections of the unscaled GOE ensemble and orthogonal block conjugation maps. (12 declarations; Collins & Śniady 2006; Tracy & Widom 1996)
- *theorem, related* — Principal minor projections of the unscaled GOE ensemble and orthogonal block conjugation maps. (11 declarations; Collins & Śniady 2006; Tracy & Widom 1996)
- *theorem, related* — Measure preservation of orthogonal conjugation on unscaled GOE minors and conditional Gaussian decomposition. (12 declarations; Collins & Śniady 2006; Tracy & Widom 1996)

**Sources**: [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Collins & Śniady 2006](https://doi.org/10.1007/s00220-006-1554-3), *Integration with Respect to the Haar Measure on Unitary, Orthogonal and Symplectic Group*; [Tracy & Widom 1996](https://doi.org/10.1007/bf02099545), *On orthogonal and symplectic matrix ensembles*


### Exact Joint Eigenvalue Density of the Real Symmetric GOE

`PaperLib.Probability.RandomMatrixUniversality.GoeEigenvaluePfaffian.OrderedDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/GoeEigenvaluePfaffian/OrderedDensity.lean) · 27 public theorems · 7 definitions · 1,365 lines

Flags: 1 formalization caveat

Pure-proof under standard Lean axioms of the exact joint eigenvalue density of the `N × N` Gaussian Orthogonal Ensemble (`ProbabilityTheory.unscaledGoeMatrix N` and `TauCeti.Probability.gaussianEnsemble 1 N` under `ProbabilityTheory.gaussianMatrixMeasure N`), obtained via the Dumitriu--Edelman `β = 1` tridiagonal reduction (`GoeEigenvaluePfaffian.TridiagonalLaw`) and the moment-map Jacobian change of variables (`TridiagonalMomentMap` and `SpectralMomentMap`).

**Main declarations**

- `ProbabilityTheory.goeRescaledWeight`, `ProbabilityTheory.goeRescaledWeight_def`, `ProbabilityTheory.goeRescaledSymmWeight`, `ProbabilityTheory.goeRescaledSymmWeight_def`, `ProbabilityTheory.goeRescaledNormConst`, `ProbabilityTheory.goeRescaledNormConst_def`, `ProbabilityTheory.goeRescaledOrderedDensity`, `ProbabilityTheory.goeRescaledOrderedDensity_def`: ordered and symmetric Hermite-rescaled GOE eigenvalue weights and normalized ordered density for `x_i = λ_i / √2 = √(N / 2) μ_i`.
- `ProbabilityTheory.integrableOn_goeRescaledWeight`, `ProbabilityTheory.setIntegral_goeRescaledWeight_pos`, and `ProbabilityTheory.goeRescaledNormConst_pos`: Lebesgue integrability and strict positivity of the ordered GOE partition function and normalization constant for `N ≥ 1`.
- `ProbabilityTheory.map_rescaled_eigenvalues₀_unscaledGoeMatrix_eq_withDensity` and `ProbabilityTheory.map_rescaled_eigenvalues₀_gaussianEnsemble_one_eq_withDensity`: exact ordered joint eigenvalue pushforward laws on the open Weyl chamber `{x : Fin N → ℝ | StrictAnti x}`.
- `ProbabilityTheory.integrable_goeRescaledSymmWeight`, `ProbabilityTheory.integral_goeRescaledSymmWeight_eq`, and `ProbabilityTheory.integral_goeRescaledSymmWeight_pos`: Lebesgue integrability of the symmetric weight on `ℝ^N`, its `N!`-fold relation to the Weyl-chamber integral, and strict positivity of the full-space partition function.
- `ProbabilityTheory.lintegral_goe_rescaled_symm_eq`, `ProbabilityTheory.integral_goe_rescaled_symm_eq`, and `ProbabilityTheory.integral_goe_rescaled_prod_eq`: Weyl-chamber symmetrization for nonnegative, signed bounded measurable, and multiplicative-product GOE eigenvalue observables.

**Literature-linked results**

- *theorem, related* — Hermite-rescaled GOE eigenvalue weights, normalizing constant, and ordered joint PDF on the Weyl chamber. (11 declarations; Dyson 1962; Dyson & Mehta 1963)
- *theorem, related* — Hermite-rescaled GOE eigenvalue weights, normalizing constant, and ordered joint PDF on the Weyl chamber. (11 declarations; Dyson 1962; Dyson & Mehta 1963)
- *theorem, related* — Positivity, measurability, and normalization of the exact real GOE joint eigenvalue density. (5 declarations; Dyson 1962; Dyson & Mehta 1963; Forrester & Warnaar 2008)

**Sources**: [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Dyson 1962](https://doi.org/10.1063/1.1703773), *Statistical Theory of the Energy Levels of Complex Systems. I*; [Dyson & Mehta 1963](https://doi.org/10.1063/1.1704008), *Statistical Theory of the Energy Levels of Complex Systems. IV*; [Forrester & Warnaar 2008](https://doi.org/10.1090/s0273-0979-08-01221-4), *The importance of the Selberg integral*


### Exact GOE Partition Function, Ratio Formula, and Unscaled Eigenvalue Density

`PaperLib.Probability.RandomMatrixUniversality.GoeEigenvaluePfaffian.PartitionFn` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/GoeEigenvaluePfaffian/PartitionFn.lean) · 41 public theorems · 4 definitions · 810 lines

This module connects the Hermite-rescaled GOE normalization constant `ProbabilityTheory.goeRescaledNormConst` (from `GoeEigenvaluePfaffian.OrderedDensity`) to the exact Gamma-product constant `ProbabilityTheory.goeOrderedNormalizingConst` (from `GOEDensity`), defines the ordered eigenvalues and unscaled Weyl-chamber weight `exp (-∑ λ_i^2 / 4) * ∏_{i < j} (λ_i - λ_j)` for the unscaled GOE (`N(0, 2)` diagonal and `N(0, 1)` off-diagonal entries, via both `ProbabilityTheory.unscaledGoeMatrix` and `ProbabilityTheory.unscaledGoeMatrixReal`), evaluates the exact partition function `Z_m` in both Gamma-product and `Γ(1 + j / 2) / Γ(3 / 2)` forms, derives the exact pushforward density law, and proves the partition-function ratio identities `2 * Z_{m - 1} / Z_m`.

**Main declarations**

- `ProbabilityTheory.setIntegral_goeRescaledWeight_eq` and `ProbabilityTheory.goeRescaledNormConst_eq`: exact identification of `goeRescaledNormConst` with `(goeOrderedNormalizingConst N)⁻¹`.
- `ProbabilityTheory.goeUnscaledOrderedEigenvalues`, `ProbabilityTheory.goeUnscaledOrderedEigenvalues_eq_real`: decreasingly ordered eigenvalues of the unscaled GOE matrix and exact equivalence between `unscaledGoeMatrix` and `unscaledGoeMatrixReal`.
- `ProbabilityTheory.goeUnscaledWeight`, `ProbabilityTheory.goeUnscaledPartitionFn`, `ProbabilityTheory.goeUnscaledPartitionFn_eq_normgoe`, `ProbabilityTheory.setIntegral_goeUnscaledWeight_eq`: unscaled GOE Weyl-chamber weight and exact partition function `Z_m` in both product forms.
- `ProbabilityTheory.two_mul_goeUnscaledPartitionFn_div`, `ProbabilityTheory.two_mul_goeUnscaledPartitionFn_div_eq_paper`: exact partition-function ratio identities `2 * Z_{m - 1} / Z_m`.
- `ProbabilityTheory.goeUnscaledOrderedDensity`, `ProbabilityTheory.map_goeUnscaledOrderedEigenvalues_eq_withDensity`, `ProbabilityTheory.map_eigenvalues₀_unscaledGoeMatrixReal_eq_withDensity`, `ProbabilityTheory.ae_strictAnti_goeUnscaledOrderedEigenvalues`, `ProbabilityTheory.measureReal_goeUnscaledOrderedEigenvalues_eq_setIntegral`: exact unscaled GOE joint eigenvalue density law and almost-sure eigenvalue simplicity.

**Literature-linked results**

- *theorem, related* — Ordered unscaled GOE eigenvalue maps and Vandermonde product normalization formulas. (12 declarations; Forrester & Warnaar 2008; Dyson & Mehta 1963)
- *theorem, related* — Closed-form evaluation of the GOE normalizing partition integral matching the Selberg–Mehta product. (15 declarations; Forrester & Warnaar 2008; Dyson & Mehta 1963; Dyson 1962)
- *theorem, related* — Closed-form evaluation of the GOE normalizing partition integral matching the Selberg–Mehta product. (14 declarations; Forrester & Warnaar 2008; Dyson & Mehta 1963; Dyson 1962)

**Sources**: [Magnus, Oberhettinger & Soni 1966](https://doi.org/10.1007/978-3-662-11761-3), *Formulas and Theorems for the Special Functions of Mathematical Physics*; [Forrester & Warnaar 2008](https://doi.org/10.1090/s0273-0979-08-01221-4), *The importance of the Selberg integral*; [Dyson & Mehta 1963](https://doi.org/10.1063/1.1704008), *Statistical Theory of the Energy Levels of Complex Systems. IV*; [Dyson 1962](https://doi.org/10.1063/1.1703773), *Statistical Theory of the Energy Levels of Complex Systems. I*


### GOE Step-Function Generating Function and Scalar Fredholm Determinant Factorization

`PaperLib.Probability.RandomMatrixUniversality.GoeEigenvaluePfaffian.StepFredholmDet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/GoeEigenvaluePfaffian/StepFredholmDet.lean) · 45 public theorems · 12 definitions · 1,491 lines

This module establishes the finite-`N` (`N = 2 * (m + 1)`) scalar Fredholm determinant factorization for the squared GOE multiplicative step-weight generating function associated with any finite step function `goeStepFunc γ u v` supported in `(a, ∞)`.

**Main declarations**

- `ProbabilityTheory.goeStepSet`, `ProbabilityTheory.goeClipEnd`, `ProbabilityTheory.goeStepFunc`, `ProbabilityTheory.goeStepFunc_mem_Ico`, `ProbabilityTheory.abs_one_sub_goeStepFunc_le_one`: bounded and unbounded half-open step intervals `(u, v₀]` / `(u, ∞)` and finite step functions.
- `ProbabilityTheory.hermiteGOE_ratio_sq_eq_det_skewGram`, `ProbabilityTheory.integral_goe_rescaled_prod_sq_eq_det_skewGram`: de Bruijn skew-Gram determinant ratio identity for `goeRescaledSymmWeight` and squared GOE product expectations.
- `ProbabilityTheory.hermiteGOECoeff`, `ProbabilityTheory.hermiteSubKernel`, `ProbabilityTheory.goeStepSubKernelDiff`, `ProbabilityTheory.goeStepVolterraDiff`, `ProbabilityTheory.goeStepQKernel`, `ProbabilityTheory.goeStepLeftVec`, `ProbabilityTheory.goeStepRightVec`, `ProbabilityTheory.goeStepLastMoment`, `ProbabilityTheory.goeStepPKernel`: step-endpoint scalar Fredholm kernels and rank-one terms built from `hermiteKernel N`, `ψ_{N - 1}`, `V_{N - 2}`, `V_{N - 1}`, and `I_{N - 2}`.
- `ProbabilityTheory.det_skewGram_stepWeight_eq_fredholmDet`, `ProbabilityTheory.hermiteGOE_stepWeight_ratio_sq_eq_fredholmDet`, `ProbabilityTheory.integral_goe_stepWeight_sq_eq_fredholmDet`, `ProbabilityTheory.one_sub_goeStepFunc_singleRay`, `ProbabilityTheory.goeStepQKernel_singleRay_of_gt`, `ProbabilityTheory.hermiteGOE_maxWeight_ratio_sq_eq_fredholmDet`, `ProbabilityTheory.exists_nontrivial_goeStepFunc`, `ProbabilityTheory.hermiteGOE_stepWeight_ratio_pos_witness`: finite-`N` step-weight and single-ray scalar Fredholm determinant identities, plus concrete non-vacuity witnesses.

**Literature-linked results**

- *theorem, related* — Step-weight support intervals, clipped interval endpoints, and finite-N GOE Hermite step-weight Fredholm kernels. (11 declarations; Tracy & Widom 1996; Tracy & Widom 1994)
- *theorem, related* — Step-weight support intervals, clipped interval endpoints, and finite-N GOE Hermite step-weight Fredholm kernels. (11 declarations; Tracy & Widom 1996; Tracy & Widom 1994)
- *theorem, related* — Step-weight support intervals, clipped interval endpoints, and finite-N GOE Hermite step-weight Fredholm kernels. (11 declarations; Tracy & Widom 1996; Tracy & Widom 1994)
- *theorem, related* — de Bruijn Pfaffian-to-determinant reduction expressing GOE gap generating functions as scalar Fredholm determinants. (12 declarations; Tracy & Widom 1996; Tracy & Widom 1994; Mehta & Dyson 1963)

**Sources**: [Deift 2000](https://doi.org/10.1090/cln/003), *Orthogonal Polynomials and Random Matrices: A Riemann-Hilbert Approach*; [Tracy & Widom 1996](https://doi.org/10.1007/bf02099545), *On orthogonal and symplectic matrix ensembles*; [Tracy & Widom 1994](https://doi.org/10.1007/bf02100489), *Level-spacing distributions and the Airy kernel*; [Mehta & Dyson 1963](https://doi.org/10.1063/1.1704009), *Statistical Theory of the Energy Levels of Complex Systems. V*


### Dumitriu--Edelman Tridiagonal Law for the Real Symmetric GOE

`PaperLib.Probability.RandomMatrixUniversality.GoeEigenvaluePfaffian.TridiagonalLaw` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/GoeEigenvaluePfaffian/TridiagonalLaw.lean) · 16 public theorems · 17 definitions · 1,224 lines

This module proves that the eigenvalues of the `N × N` Gaussian Orthogonal Ensemble (`TauCeti.Probability.gaussianEnsemble 1 N` under `ProbabilityTheory.gaussianMatrixMeasure N`) have the exact same joint distribution as `(√N)⁻¹` times the eigenvalues of the real symmetric tridiagonal Dumitriu--Edelman matrix `T_N(a, b)` with independent `N(0, 2)` diagonal entries and independent `χ_{N - 1 - j}` subdiagonal entries.

**Main declarations**

- `ProbabilityTheory.unscaledGoeMatrixReal`, `ProbabilityTheory.unscaledGoeMatrix`, `ProbabilityTheory.unscaledGoeMatrix_eq_map_real`, `ProbabilityTheory.gaussianEnsemble_one_eq_smul_unscaled`: unscaled `N × N` real symmetric GOE matrix `√N · GOE_N` over `ℝ` and `ℂ` and its relation to `TauCeti.Probability.gaussianEnsemble`.
- `ProbabilityTheory.map_unscaledGoeMatrixReal_conj_orthogonal`, `ProbabilityTheory.star_map_ofReal_matrix`, `ProbabilityTheory.map_unscaledGoeMatrix_conj_orthogonal`: orthogonal conjugation invariance of the unscaled GOE under `ProbabilityTheory.gaussianMatrixMeasure N`.
- `ProbabilityTheory.goeTridiagMeasure`, `ProbabilityTheory.isProbabilityMeasure_goeTridiagMeasure`: product probability law of independent `N(0, 2)` diagonals and `χ_{N - 1 - j}` subdiagonals.
- `ProbabilityTheory.map_eigenvalues₀_unscaledGoeMatrix_eq_tridiag` and `ProbabilityTheory.map_eigenvalues₀_gaussianEnsemble_one_eq_tridiag`: equality of joint ordered eigenvalue distributions between GOE and the Dumitriu--Edelman `β = 1` tridiagonal ensemble.

**Literature-linked results**

- *theorem, related* — Unscaled GOE real/complex Gaussian matrix ensembles. (12 declarations; Dumitriu & Edelman 2002; Collins & Śniady 2006)
- *theorem, related* — Householder tridiagonalization matching the Dumitriu–Edelman independent chi-normal beta=1 tridiagonal law. (4 declarations; Dumitriu & Edelman 2002; Collins & Śniady 2006)

**Sources**: [Livan, Novaes & Vivo 2018](https://doi.org/10.1007/978-3-319-70885-0), *Introduction to Random Matrices*; [Dumitriu & Edelman 2002](https://doi.org/10.1063/1.1507823), *Matrix models for beta ensembles*; [Collins & Śniady 2006](https://doi.org/10.1007/s00220-006-1554-3), *Integration with Respect to the Haar Measure on Unitary, Orthogonal and Symplectic Group*


