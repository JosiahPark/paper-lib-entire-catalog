# Spectral

Area `PaperLib.NumericalAnalysis.Spectral` of DeepMind's PaperLib: 15 modules, 538 public theorems, 113 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ChebyshevPseudospectral/ChebyshevDiffMatrix` | 23 | Chebyshev--Gauss--Lobatto Nodes, Endpoint Scale Factors, and Differentiation Matrices |
| `ChebyshevPseudospectral/ChebyshevLebesgue` | 6 | Sharp Logarithmic Lebesgue-Constant Bounds for Chebyshev--Gauss--Lobatto Interpolation |
| `ChebyshevPseudospectral/ChebyshevSpectralDecay` | 7 | Chebyshev Spectral Decay and Coefficient–Projector Bridges |
| `ChebyshevSpectral/ColleagueMatrix` | 45 | Chebyshev Change-of-Basis Nilpotent Inverse and Colleague Matrices |
| `ChebyshevSpectral/Collocation` | 61 | Chebyshev--Gauss--Lobatto Collocation for Higher-Order Boundary Value Problems |
| `ChebyshevSpectral/LobattoTransform` | 52 | Discrete Chebyshev--Gauss--Lobatto Orthogonality, Quadrature, and Transform |
| `ChebyshevSpectral/MonicChebyshev` | 36 | Monic Chebyshev Polynomials: Recurrences, Orthogonality, Derivatives, and Bases |
| `ChebyshevSpectral/SpectralMatrices` | 26 | Chebyshev Spectral Differentiation and Product Convolution Matrices |
| `ChebyshevSpectral/WeightedSobolev` | 39 | Chebyshev Subspace Projector and Integer-Order Weighted Chebyshev--Sobolev Spaces |
| `Core/FourierLegendreApproximation` | 65 | Fourier and Legendre Spectral Approximation |
| `PeriodicHomogenization/ElasticTensors` | 62 | Two-Dimensional Hooke Elasticity Tensors, Voigt Correspondence, and Discrete Fields |
| `PeriodicHomogenization/GreenOperator` | 45 | Periodic Discrete Green Operator and Frequency-Grid Projections in Two Dimensions |
| `PeriodicHomogenization/LaminateExact` | 18 | Exact 1D Layered Laminate Homogenization and Perturbed Lippmann–Schwinger Bounds |
| `PeriodicHomogenization/LippmannSchwinger` | 22 | Discrete Moulinec–Suquet Lippmann–Schwinger Fixed-Point Operator and Energy Convergence |
| `PeriodicHomogenization/MirroredSymmetry` | 31 | Mirrored-Domain PMUBC Tensor-Field Symmetries and Spectral Rays |

### Chebyshev--Gauss--Lobatto Nodes, Endpoint Scale Factors, and Differentiation Matrices

`PaperLib.NumericalAnalysis.Spectral.ChebyshevPseudospectral.ChebyshevDiffMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Spectral/ChebyshevPseudospectral/ChebyshevDiffMatrix.lean) · 23 public theorems · 3 definitions · 528 lines

Pseudospectral differentiation calculus on the $(N + 1)$ Chebyshev--Gauss--Lobatto (Clenshaw--Curtis) nodes `chebyshevGaussLobattoNodes N j = cos (j * π / N)` (`0 ≤ j ≤ N`), bridging `Polynomial.Chebyshev.clenshawCurtisNode` and `NumericalAnalysis.BarycentricChebyshev.chebyshevNodeSecond`:

- `NumericalAnalysis.TensorRichardsonSpectral.chebyshevGaussLobattoNodes`: transparent alias of `Polynomial.Chebyshev.clenshawCurtisNode`, paired with `chebyshevGaussLobattoNodes_eq_chebyshevNodeSecond`.
- `NumericalAnalysis.TensorRichardsonSpectral.chebyshevEndpointScale`: Trefethen's endpoint scale factor $c_j = 2$ at $j \in \{0, N\}$ and $c_j = 1$ for $0 < j < N$, reciprocal to `NumericalAnalysis.BarycentricChebyshev.chebyshevEndpointWeight`.
- `NumericalAnalysis.TensorRichardsonSpectral.chebyshevNodalPoly_eq_scalar_nodal`: nodal polynomial identity $(X^2 - 1) T_N'(X) = N \cdot 2^{N - 1} \prod_{j = 0}^N (X - x_j)$ ($N \ge 1$).
- `NumericalAnalysis.TensorRichardsonSpectral.chebyshevDiffMatrix`: Trefethen's $(N + 1) \times (N + 1)$ Chebyshev pseudospectral differentiation matrix $D_N$, together with closed-form off-diagonal and diagonal formulas (`_zero`, `_offDiag`, `_row_sum`, `_diag_eq_neg_sum`, `_centrosymmetric`, `_diag_interior`, `_diag_zero`, `_diag_last`), polynomial exactness (`chebyshevDiffMatrix_exactOnPoly`, `_pow_exactOnPoly`), nilpotency (`_pow_eq_zero`, `isNilpotent_chebyshevDiffMatrix`), and explicit $N = 2$ sharpness witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`chebyshevGaussLobattoNodes`, `chebyshevGaussLobattoNodes_eq_chebyshevNodeSecond`, `chebyshevEndpointScale`, `chebyshevEndpointScale_def`, `chebyshevEndpointScale_pos`, `chebyshevEndpointScale_mul_chebyshevEndpointWeight`, `chebyshevEndpointScale_rev`, `chebyshevNodalPoly_eq_scalar_nodal`, `chebyshevDiffMatrix`, `chebyshevDiffMatrix_def`, `chebyshevDiffMatrix_apply`, `chebyshevDiffMatrix_zero`, `chebyshevDiffMatrix_offDiag`, `chebyshevDiffMatrix_row_sum`, `chebyshevDiffMatrix_diag_eq_neg_sum`, `chebyshevDiffMatrix_centrosymmetric`, `chebyshevDiffMatrix_diag_interior`, `chebyshevDiffMatrix_diag_zero`, `chebyshevDiffMatrix_diag_last`, `chebyshevDiffMatrix_pow_exactOnPoly`, `chebyshevDiffMatrix_exactOnPoly`, `chebyshevDiffMatrix_pow_eq_zero`, `isNilpotent_chebyshevDiffMatrix`, `chebyshevDiffMatrix_two_eq`, `chebyshevDiffMatrix_two_exactOnSq`, `chebyshevDiffMatrix_two_sharp_nilpotent`

**Literature-linked results**

- *theorem, exact match* — Proves off-diagonal and diagonal entry formulas, negative row-sum trick, centrosymmetry, polynomial differentiation exactness, and nilpotency of the CGL differentiation matrix. (10 declarations; Trefethen 2000; Weideman & Trefethen 1988; Welfert 1997; Berrut & Trefethen 2004)

**Sources**: [Trefethen 2000](https://doi.org/10.1137/1.9780898719598), *Spectral Methods in MATLAB*; [Fornberg 1996](https://doi.org/10.1017/cbo9780511626357), *A Practical Guide to Pseudospectral Methods*; [Mason & Handscomb 2002](https://doi.org/10.1201/9781420036114), *Chebyshev Polynomials*; [Weideman & Trefethen 1988](https://doi.org/10.1137/0725072), *The Eigenvalues of Second-Order Spectral Differentiation Matrices*; [Welfert 1997](https://doi.org/10.1137/s0036142993295545), *Generation of Pseudospectral Differentiation Matrices I*; [Berrut & Trefethen 2004](https://doi.org/10.1137/s0036144502417715), *Barycentric Lagrange Interpolation*


### Sharp Logarithmic Lebesgue-Constant Bounds for Chebyshev--Gauss--Lobatto Interpolation

`PaperLib.NumericalAnalysis.Spectral.ChebyshevPseudospectral.ChebyshevLebesgue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Spectral/ChebyshevPseudospectral/ChebyshevLebesgue.lean) · 6 public theorems · 1 definitions · 1,012 lines

This module establishes the sharp Ehlich--Zeller--Brutman logarithmic upper bounds on the Lebesgue constant $\Lambda_N$ of the $(N + 1)$ Chebyshev--Gauss--Lobatto (Clenshaw--Curtis) nodes $x_j = \cos(j\pi / N)$ ($0 \le j \le N$) on $[-1, 1]$, refining the coarse logarithmic bound in `PaperLib.NumericalAnalysis.Approximation.ChebyshevRates.LebesgueConstant`, together with exact small-degree evaluations and the logarithmic near-best uniform polynomial approximation estimate for `Polynomial.Chebyshev.clenshawCurtisProjector`.

**Main results**

- `PaperLib.NumericalAnalysis.Spectral.lebesgueConstant_chebyshev_zero`: exact evaluation $\Lambda_0 = 1$.
- `PaperLib.NumericalAnalysis.Spectral.lebesgueConstant_chebyshev_one`: exact evaluation $\Lambda_1 = 1$.
- `PaperLib.NumericalAnalysis.Spectral.lebesgueConstant_chebyshev_two`: exact evaluation $\Lambda_2 = \frac{5}{4}$.
- `PaperLib.NumericalAnalysis.Spectral.lebesgueConstant_chebyshev_logGrowth_of_pos`: sharp Ehlich--Zeller--Brutman bound $\Lambda_N \le \frac{2}{\pi} \log N + 1$ for $N \ge 1$.
- `PaperLib.NumericalAnalysis.Spectral.lebesgueConstant_chebyshev_logGrowth`: uniform bound $\Lambda_N \le \frac{2}{\pi} \log(N + 1) + 1$ for all $N \in \mathbb{N}$.
- `PaperLib.NumericalAnalysis.Spectral.norm_sub_chebyshevInterp_le_logGrowth`: explicit logarithmic near-best uniform approximation bound $\|f - L_N^{\mathrm{CC}} f\|_\infty \le (2 + \frac{2}{\pi}\log(N + 1)) E_N(f)$.
- All results are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Proves sharp Ehlich-Zeller-Brutman logarithmic upper bounds on the CGL Lebesgue constant and the resulting near-best uniform approximation bound. (3 declarations; Ehlich & Zeller 1966; Brutman 1978; Trefethen 2019)
- *theorem, close match* — Exact small-degree evaluations of the Chebyshev-Gauss-Lobatto Lebesgue constant for N = 0, 1, 2. (3 declarations; Trefethen 2013)

**Sources**: [Trefethen 2013](https://openalex.org/W253307310), *Approximation Theory and Approximation Practice*; [Mason & Handscomb 2002](https://doi.org/10.1201/9781420036114), *Chebyshev Polynomials*; [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Ehlich & Zeller 1966](https://doi.org/10.1007/bf01429047), *Auswertung der Normen von Interpolationsoperatoren*; [Brutman 1978](https://doi.org/10.1137/0715046), *On the Lebesgue Function for Polynomial Interpolation*; [Trefethen 2019](https://doi.org/10.1137/1.9781611975949), *Approximation Theory and Approximation Practice, Extended Edition*


### Chebyshev Spectral Decay and Coefficient–Projector Bridges

`PaperLib.NumericalAnalysis.Spectral.ChebyshevPseudospectral.ChebyshevSpectralDecay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Spectral/ChebyshevPseudospectral/ChebyshevSpectralDecay.lean) · 7 public theorems · 0 definitions · 275 lines

Unifies the complex Bernstein-ellipse Chebyshev expansion coefficients and Clenshaw–Curtis projection operator from `PaperLib.NumericalAnalysis.Approximation.BernsteinEllipse` with the real cosine-integral Chebyshev coefficients and second-kind barycentric Lagrange interpolator from `PaperLib.NumericalAnalysis.Interpolation.BarycentricChebyshev.LebesgueDecayRates`, and derives geometric Bernstein-ellipse spectral decay bounds for both representations.

**Main results**

- `PaperLib.NumericalAnalysis.Spectral.bernsteinChebyshevCoeff_eq_chebyshevCoeff_of_continuousOn`: identifies `Polynomial.Chebyshev.bernsteinChebyshevCoeff F k` with `NumericalAnalysis.BarycentricChebyshev.chebyshevCoeff f k` for any continuous function `f` on `[-1, 1]` and complex extension `F` agreeing with `f` on `[-1, 1]`.
- `PaperLib.NumericalAnalysis.Spectral.bernsteinChebyshevCoeff_eq_chebyshevCoeff`: analytic specialization for complex extensions `F` holomorphic on an open Bernstein ellipse `Complex.bernsteinEllipse ρ` (`1 < ρ`).
- `PaperLib.NumericalAnalysis.Spectral.clenshawCurtisProjector_eq_lagrangeInterpC`: identifies `Polynomial.Chebyshev.clenshawCurtisProjector` with `NumericalAnalysis.BarycentricChebyshev.lagrangeInterpC` at second-kind Chebyshev nodes.
- `PaperLib.NumericalAnalysis.Spectral.chebyshevCoeffs_analyticBernstein_geomDecay`: combined geometric $O(\rho^{-N})$ Bernstein-ellipse spectral decay theorem for Chebyshev coefficients, partial sums, and Clenshaw–Curtis interpolation, delegating to `Polynomial.Chebyshev`.
- `PaperLib.NumericalAnalysis.Spectral.abs_chebyshevCoeff_zero_le` and `PaperLib.NumericalAnalysis.Spectral.abs_chebyshevCoeff_le`: standalone zeroth-order and geometric $O(\rho^{-k})$ bounds for the real integral Chebyshev coefficients `NumericalAnalysis.BarycentricChebyshev.chebyshevCoeff`.
- `PaperLib.NumericalAnalysis.Spectral.chebyshevCoeff_analyticBernstein_geomDecay`: bundled geometric $O(\rho^{-k})$ decay for the real integral Chebyshev coefficients `NumericalAnalysis.BarycentricChebyshev.chebyshevCoeff`.

**Sources**: [Trefethen 2013](https://openalex.org/W253307310), *Approximation Theory and Approximation Practice*; [Mason & Handscomb 2002](https://doi.org/10.1201/9781420036114), *Chebyshev Polynomials*


### Chebyshev Change-of-Basis Nilpotent Inverse and Colleague Matrices

`PaperLib.NumericalAnalysis.Spectral.ChebyshevSpectral.ColleagueMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Spectral/ChebyshevSpectral/ColleagueMatrix.lean) · 45 public theorems · 10 definitions · 1,199 lines

Develops the triangular Chebyshev change-of-basis matrix algebra and the spectral companion (colleague) matrix associated with finite Chebyshev expansions of the first kind under standard Lean axioms:

1. **Chebyshev change-of-basis matrix and parity-induced nilpotency**: the lower-triangular matrix `chebyshevChangeMatrix R n` with entries `(T R i).coeff j`, diagonal normalization `chebyshevNormMatrix K n`, unit lower-triangular factor `chebyshevUnitLower K n = 1 + N`, strictly lower part `chebyshevStrictlyLower K n` vanishing on `i < j + 2` by Chebyshev parity, nilpotency `N ^ (n / 2 + 1) = 0` (and hence `N ^ n = 0` for `n ≥ 1`), finite Neumann-series inverses `(chebyshevUnitLower K n)⁻¹ = 1 + ∑ k ∈ Ico 1 (n / 2 + 1), (-1) ^ k • N ^ k` and `(chebyshevUnitLower K n)⁻¹ = 1 + ∑ k ∈ Ico 1 n, (-1) ^ k • N ^ k` (for `n ≥ 1`), and monomial-to-Chebyshev coordinate conversion `monomialToChebyshevCoeff`.
2. **Chebyshev colleague matrix and eigenvalue-root equivalence**: the `n × n` tridiagonal plus rank-one matrix `colleagueMatrix K n s c` (`s ^ 2 = 2`, `c n ≠ 0`) and its real specialization `colleagueMatrixReal n c`, exact characteristic polynomial identity `charpoly_colleagueMatrix` for `n ≥ 2`, spectrum and eigenvector characterization of roots (`mem_spectrum_colleagueMatrix_iff_isRoot`, `isRoot_sum_chebyshevT_iff_isEigenvalue_colleagueMatrix`), and `n = 0, 1` sharpness bounds.

**Main definitions**

- `PaperLib.SpectralChebyshev.chebyshevChangeMatrix`, `PaperLib.SpectralChebyshev.chebyshevNormMatrix`, `PaperLib.SpectralChebyshev.chebyshevUnitLower`, `PaperLib.SpectralChebyshev.chebyshevStrictlyLower`, `PaperLib.SpectralChebyshev.monomialToChebyshevCoeff`: triangular Chebyshev-to-monomial change-of-basis matrix, diagonal normalization, unit lower-triangular factor, nilpotent strictly lower part, and monomial-to-Chebyshev coordinate conversion.
- `PaperLib.SpectralChebyshev.colleagueTridiag`, `PaperLib.SpectralChebyshev.colleagueRankOne`, `PaperLib.SpectralChebyshev.colleagueMatrix`, `PaperLib.SpectralChebyshev.colleagueMatrixReal`: symmetric tridiagonal shift matrix, rank-one first-row update, and Chebyshev colleague matrix over a field `K` and over `ℝ`.

**Main results**

- `PaperLib.SpectralChebyshev.chebyshevStrictlyLower_pow_eq_zero`, `PaperLib.SpectralChebyshev.chebyshevUnitLower_inv_eq`, `PaperLib.SpectralChebyshev.sum_monomialToChebyshevCoeff_mul_chebyshevT`, `PaperLib.SpectralChebyshev.monomialToChebyshevCoeff_eq_chebyshevReprCoeff`: parity-induced nilpotency, finite Neumann-series inverse, polynomial reconstruction, and agreement with `Polynomial.Chebyshev.chebyshevReprCoeff`.
- `PaperLib.SpectralChebyshev.charpoly_colleagueMatrix`, `PaperLib.SpectralChebyshev.eval_charpoly_colleagueMatrix`, `PaperLib.SpectralChebyshev.mem_spectrum_colleagueMatrix_iff_isRoot`, `PaperLib.SpectralChebyshev.isRoot_sum_chebyshevT_iff_isEigenvalue_colleagueMatrix`, `PaperLib.SpectralChebyshev.charpoly_colleagueMatrixReal`, `PaperLib.SpectralChebyshev.isRoot_sum_chebyshevT_iff_isEigenvalue_colleagueMatrixReal`: characteristic polynomial factorization and root-eigenvalue equivalence for `n ≥ 2`.
- `PaperLib.SpectralChebyshev.chebyshevStrictlyLower_zero_pow_ne_zero`, `PaperLib.SpectralChebyshev.charpoly_colleagueMatrix_one_ne`: sharpness bounds at `n = 0` and `n = 1`.

**Literature-linked results**

- *theorem, exact match* — Proves parity-induced nilpotency and Neumann-series inversion of the Chebyshev change-of-basis matrix and proves that the eigenvalues of Good's colleague matrix coincide with the roots of the Chebyshev expansion. (9 declarations; Good 1961; Trefethen 2019; Mason & Handscomb 2002)

**Sources**: [Trefethen 2013](https://openalex.org/W253307310), *Approximation Theory and Approximation Practice*; [Trefethen 2019](https://doi.org/10.1137/1.9781611975949), *Approximation Theory and Approximation Practice, Extended Edition*; [Mason & Handscomb 2002](https://doi.org/10.1201/9781420036114), *Chebyshev Polynomials*; [Good 1961](https://doi.org/10.1093/qmath/12.1.61), *The Colleague Matrix, a Chebyshev Analogue of the Companion Matrix*


### Chebyshev--Gauss--Lobatto Collocation for Higher-Order Boundary Value Problems

`PaperLib.NumericalAnalysis.Spectral.ChebyshevSpectral.Collocation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Spectral/ChebyshevSpectral/Collocation.lean) · 61 public theorems · 18 definitions · 1,213 lines

Develops the Chebyshev--Gauss--Lobatto collocation grid, affine interval transplantation, monic Chebyshev spectral trial expansions, collocation differentiation matrices, and consistency, polynomial exactness, and rescaling equivalence theorems for two-point linear and nonlinear higher-order ordinary boundary value problems. All results are proved under standard Lean axioms.

**Main definitions**

- Chebyshev--Gauss--Lobatto grid and affine interval transplantation: `PaperLib.SpectralChebyshev.chebyshevLobattoNode`, `PaperLib.SpectralChebyshev.affineToUnit`, `PaperLib.SpectralChebyshev.unitToAffine`.
- Monic Chebyshev trial expansions and differentiation matrices: `PaperLib.SpectralChebyshev.monicChebyshevApprox`, `PaperLib.SpectralChebyshev.monicChebyshevDiffMatrix`, `PaperLib.SpectralChebyshev.monicChebyshevEvalMatrix`.
- Two-point higher-order boundary value problems and collocation systems: `PaperLib.SpectralChebyshev.LinearHBVP`, `PaperLib.SpectralChebyshev.LinearHBVP.IsSolution`, `PaperLib.SpectralChebyshev.NonlinearHBVP`, `PaperLib.SpectralChebyshev.NonlinearHBVP.IsSolution`, `PaperLib.SpectralChebyshev.LinearHBVP.CollocationODE`, `PaperLib.SpectralChebyshev.LinearHBVP.CollocationBC`, `PaperLib.SpectralChebyshev.LinearHBVP.CollocationSolves`, `PaperLib.SpectralChebyshev.LinearHBVP.BoundaryReplacedColloc`, `PaperLib.SpectralChebyshev.NonlinearHBVP.CollocationODE`, `PaperLib.SpectralChebyshev.NonlinearHBVP.CollocationBC`, `PaperLib.SpectralChebyshev.NonlinearHBVP.CollocationSolves`, `PaperLib.SpectralChebyshev.LinearHBVP.rescaleToUnit`.

**Main results**

- Chebyshev--Gauss--Lobatto nodes and affine transplantation: `PaperLib.SpectralChebyshev.chebyshevLobattoNode_def`, `PaperLib.SpectralChebyshev.chebyshevLobattoNode_eq_node`, `PaperLib.SpectralChebyshev.chebyshevLobattoNode_zero`, `PaperLib.SpectralChebyshev.chebyshevLobattoNode_last`, `PaperLib.SpectralChebyshev.chebyshevLobattoNode_mem_Icc`, `PaperLib.SpectralChebyshev.chebyshevLobattoNode_mem_Ioo`, `PaperLib.SpectralChebyshev.strictAnti_chebyshevLobattoNode`, `PaperLib.SpectralChebyshev.injective_chebyshevLobattoNode`, `PaperLib.SpectralChebyshev.affineToUnit_def`, `PaperLib.SpectralChebyshev.unitToAffine_def`, `PaperLib.SpectralChebyshev.affineToUnit_unitToAffine`, `PaperLib.SpectralChebyshev.unitToAffine_affineToUnit`, `PaperLib.SpectralChebyshev.unitToAffine_neg_one`, `PaperLib.SpectralChebyshev.unitToAffine_one`, `PaperLib.SpectralChebyshev.affineToUnit_left`, `PaperLib.SpectralChebyshev.affineToUnit_right`, `PaperLib.SpectralChebyshev.unitToAffine_mem_Icc`, `PaperLib.SpectralChebyshev.affineToUnit_mem_Icc`, `PaperLib.SpectralChebyshev.iteratedDeriv_comp_unitToAffine`.
- Monic Chebyshev trial expansions and differentiation matrices: `PaperLib.SpectralChebyshev.monicChebyshevApprox_def`, `PaperLib.SpectralChebyshev.eval_monicChebyshevApprox`, `PaperLib.SpectralChebyshev.monicChebyshevApprox_mem_degreeLE`, `PaperLib.SpectralChebyshev.contDiff_eval_monicChebyshevApprox`, `PaperLib.SpectralChebyshev.iteratedDeriv_eval_monicChebyshevApprox`, `PaperLib.SpectralChebyshev.iteratedDeriv_eval_monicChebyshevApprox_eq_sum_eval`, `PaperLib.SpectralChebyshev.iteratedDeriv_eval_monicChebyshevApprox_eq_double_sum`, `PaperLib.SpectralChebyshev.monicChebyshevDiffMatrix_def`, `PaperLib.SpectralChebyshev.monicChebyshevDiffMatrix_apply`, `PaperLib.SpectralChebyshev.monicChebyshevEvalMatrix_def`, `PaperLib.SpectralChebyshev.monicChebyshevEvalMatrix_apply`, `PaperLib.SpectralChebyshev.monicChebyshevDiffMatrix_mulVec`, `PaperLib.SpectralChebyshev.monicChebyshevEvalMatrix_mulVec`, `PaperLib.SpectralChebyshev.monicChebyshevEvalMatrix_mulVec_injective`, `PaperLib.SpectralChebyshev.monicChebyshevEvalMatrix_mulVec_eq_zero_iff`.
- Higher-order boundary value problems, collocation theorems, and sharpness: `PaperLib.SpectralChebyshev.LinearHBVP.isSolution_def`, `PaperLib.SpectralChebyshev.NonlinearHBVP.isSolution_def`, `PaperLib.SpectralChebyshev.LinearHBVP.collocationSolves_of_isSolution`, `PaperLib.SpectralChebyshev.LinearHBVP.boundaryReplacedColloc_of_collocationSolves`, `PaperLib.SpectralChebyshev.LinearHBVP.boundaryReplacedColloc_of_isSolution`, `PaperLib.SpectralChebyshev.LinearHBVP.isSolution_of_collocationSolves_of_poly`, `PaperLib.SpectralChebyshev.LinearHBVP.isSolution_rescaleToUnit_iff`, `PaperLib.SpectralChebyshev.LinearHBVP.isSolution_comp_affineToUnit_of_collocationSolves_of_poly`, `PaperLib.SpectralChebyshev.NonlinearHBVP.collocationSolves_of_isSolution`, `PaperLib.SpectralChebyshev.chebyshevLobattoNode_zero_last_ne_neg_one`, `PaperLib.SpectralChebyshev.collocationSolves_not_isSolution_of_degree_gt`.

**Literature-linked results**

- *theorem, exact match* — Proves consistency, boundary-row replacement compatibility, exactness on polynomial solutions, and affine rescaling equivalence for higher-order Chebyshev collocation. (9 declarations; Trefethen 2000; Fornberg 1996; Shen, Tang & Wang 2011)

**Sources**: [Trefethen 2000](https://doi.org/10.1137/1.9780898719598), *Spectral Methods in MATLAB*; [Fornberg 1996](https://doi.org/10.1017/cbo9780511626357), *A Practical Guide to Pseudospectral Methods*; [Shen, Tang & Wang 2011](https://doi.org/10.1007/978-3-540-71041-7), *Spectral Methods: Algorithms, Analysis and Applications*


### Discrete Chebyshev--Gauss--Lobatto Orthogonality, Quadrature, and Transform

`PaperLib.NumericalAnalysis.Spectral.ChebyshevSpectral.LobattoTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Spectral/ChebyshevSpectral/LobattoTransform.lean) · 52 public theorems · 5 definitions · 808 lines

This module develops the discrete Chebyshev--Gauss--Lobatto (CGL) quadrature and transform calculus on $[-1, 1]$ at the $(N + 1)$ extrema-plus-endpoints nodes `Polynomial.Chebyshev.clenshawCurtisNode N h` $= \cos(h\pi / N)$ ($0 \le h \le N$). We prove trapezoidal trigonometric cosine orthogonality, discrete CGL orthogonality of first-kind Chebyshev polynomials $T_k$, degree-$(2N - 1)$ exactness of Gauss--Lobatto--Chebyshev quadrature against the Chebyshev measure `Polynomial.Chebyshev.measureT`, exact inversion and polynomial reproduction of the discrete Chebyshev transform, identification of the discrete Chebyshev interpolant on $[-1, 1]$ with `Polynomial.Chebyshev.clenshawCurtisProjector`, and the degree-$2N$ aliasing sharpness witness $p = T_N^2$.

**Main definitions**

- `PaperLib.Polynomial.Chebyshev.lobattoQuadWeight`: Gauss--Lobatto--Chebyshev quadrature weights $w_h = \pi / (2N)$ for $h \in \{0, N\}$ and $w_h = \pi / N$ for $1 \le h \le N - 1$.
- `PaperLib.Polynomial.Chebyshev.lobattoDiscreteNorm`: discrete Chebyshev normalization constants $\gamma_k = \pi$ for $k \in \{0, N\}$ and $\gamma_k = \pi / 2$ for $1 \le k \le N - 1$.
- `PaperLib.Polynomial.Chebyshev.discreteChebyshevCoeff`, `PaperLib.Polynomial.Chebyshev.discreteChebyshevPoly`, `PaperLib.Polynomial.Chebyshev.discreteChebyshevInterp`: forward discrete Chebyshev transform, inverse Chebyshev polynomial expansion, and degree-$N$ discrete Chebyshev nodal interpolant.

**Main results**

- `PaperLib.Polynomial.Chebyshev.sum_cos_int_mul_lobattoQuadWeight`: trapezoidal cosine sum identity $\sum_{h=0}^N \cos(m h \pi / N)\,w_h = \pi$ if $2N \mid m$ and $0$ otherwise ($N \ge 1$).
- `PaperLib.Polynomial.Chebyshev.sum_eval_T_mul_eval_T_clenshawCurtisNode`: discrete CGL orthogonality $\sum_{h=0}^N T_j(z_h) T_k(z_h) w_h = \gamma_k \delta_{jk}$ for $0 \le j, k \le N$ ($N \ge 1$).
- `PaperLib.Polynomial.Chebyshev.integral_eval_eq_sum_clenshawCurtisNode`: exactness of Gauss--Lobatto--Chebyshev quadrature on $\deg(p) \le 2N - 1$ ($N \ge 1$).
- Coefficient inversion, nodal exactness, polynomial reproduction, discrete CGL Plancherel identity, and identification with Chebyshev--Lobatto Lagrange interpolation: `PaperLib.Polynomial.Chebyshev.discreteChebyshevCoeff_discreteChebyshevPoly`, `PaperLib.Polynomial.Chebyshev.eval_discreteChebyshevInterp_clenshawCurtisNode`, `PaperLib.Polynomial.Chebyshev.discreteChebyshevInterp_eval_eq_self`, `PaperLib.Polynomial.Chebyshev.sum_mul_clenshawCurtisNode_eq_sum_discreteChebyshevCoeff`, and `PaperLib.Polynomial.Chebyshev.toContinuousMapOn_discreteChebyshevInterp_eq_clenshawCurtisProjector`
- `PaperLib.Polynomial.Chebyshev.sum_eval_T_sq_clenshawCurtisNode`, `PaperLib.Polynomial.Chebyshev.integral_eval_T_sq_measureT`, `PaperLib.Polynomial.Chebyshev.sum_eval_T_sq_clenshawCurtisNode_ne_integral`: degree-$2N$ aliasing sharpness witness $p = T_N^2$ whose discrete Lobatto sum is $\pi$ while its `measureT`-integral is $\pi / 2$.

**Literature-linked results**

- *theorem, exact match* — Proves discrete CGL orthogonality of first-kind Chebyshev polynomials, degree-(2N-1) Gauss-Lobatto quadrature exactness, discrete Parseval identity, and exact inversion of the discrete Chebyshev transform. (9 declarations; Mason & Handscomb 2002; Shen, Tang & Wang 2011; Gautschi 2004)

**Sources**: [Mason & Handscomb 2002](https://doi.org/10.1201/9781420036114), *Chebyshev Polynomials*; [Shen, Tang & Wang 2011](https://doi.org/10.1007/978-3-540-71041-7), *Spectral Methods: Algorithms, Analysis and Applications*; [Gottlieb & Orszag 1977](https://doi.org/10.1137/1.9781611970425), *Numerical Analysis of Spectral Methods*; [Kopriva 2009](https://doi.org/10.1007/978-90-481-2261-5), *Implementing Spectral Methods for Partial Differential Equations*; [Gautschi 2004](https://doi.org/10.1093/oso/9780198506720.001.0001), *Orthogonal Polynomials*


### Monic Chebyshev Polynomials: Recurrences, Orthogonality, Derivatives, and Bases

`PaperLib.NumericalAnalysis.Spectral.ChebyshevSpectral.MonicChebyshev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Spectral/ChebyshevSpectral/MonicChebyshev.lean) · 36 public theorems · 2 definitions · 793 lines

Develops the algebraic, $L^2$-orthogonal, differential, power-series, and polynomial-basis theory of the monic Chebyshev polynomials of the first kind `Polynomial.Chebyshev.monicChebyshevT` (defined in `ChebyshevKinds`). All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Polynomial.Chebyshev.monicChebyshevPowerCoeff`: explicit monomial power-series coefficient of `X ^ (n - 2 * k)` in `Polynomial.Chebyshev.monicChebyshevT K n`.

**Main results**

- Recurrence, field-map, and endpoint formulas: `PaperLib.Polynomial.Chebyshev.eval_monicChebyshevT_one`, `PaperLib.Polynomial.Chebyshev.eval_monicChebyshevT_neg_one`, `PaperLib.Polynomial.Chebyshev.eval_monicChebyshevT_one_zpow`, `PaperLib.Polynomial.Chebyshev.eval_monicChebyshevT_neg_one_zpow`, `PaperLib.Polynomial.Chebyshev.map_monicChebyshevT`, `PaperLib.Polynomial.Chebyshev.monicChebyshevT_two`, `PaperLib.Polynomial.Chebyshev.monicChebyshevT_add_three`, `PaperLib.Polynomial.Chebyshev.monicChebyshevT_rec`, `PaperLib.Polynomial.Chebyshev.monicChebyshevT_two_ne_rec`.
- Weighted $L^2$ orthogonality: `PaperLib.Polynomial.Chebyshev.integral_eval_monicChebyshevT_mul_measureT_of_ne`, `PaperLib.Polynomial.Chebyshev.integral_eval_monicChebyshevT_mul_self_measureT_zero`, `PaperLib.Polynomial.Chebyshev.integral_eval_monicChebyshevT_mul_self_measureT_of_ne_zero`, `PaperLib.Polynomial.Chebyshev.intervalIntegral_eval_monicChebyshevT_mul_weight`.
- Derivative recurrences: `PaperLib.Polynomial.Chebyshev.two_mul_T_eq_deriv_sub`, `PaperLib.Polynomial.Chebyshev.monicChebyshevT_eq_deriv_sub`, `PaperLib.Polynomial.Chebyshev.eval_monicChebyshevT_eq_deriv_sub`.
- Power-series and iterated-derivative expansions: `PaperLib.Polynomial.Chebyshev.monicChebyshevPowerCoeff_def`, `PaperLib.Polynomial.Chebyshev.monicChebyshevPowerCoeff_zero_left`, `PaperLib.Polynomial.Chebyshev.monicChebyshevPowerCoeff_zero_right`, `PaperLib.Polynomial.Chebyshev.monicChebyshevPowerCoeff_two_mul_self`, `PaperLib.Polynomial.Chebyshev.map_monicChebyshevPowerCoeff`, `PaperLib.Polynomial.Chebyshev.monicChebyshevPowerCoeff_real_eq_gamma`, `PaperLib.Polynomial.Chebyshev.monicChebyshevT_eq_sum`, `PaperLib.Polynomial.Chebyshev.iterate_derivative_monicChebyshevT_eq_sum`, `PaperLib.Polynomial.Chebyshev.iterate_derivative_monicChebyshevT_eq_sum_gamma`, `PaperLib.Polynomial.Chebyshev.iteratedDeriv_eval_monicChebyshevT_eq_sum`, `PaperLib.Polynomial.Chebyshev.iteratedDeriv_eval_monicChebyshevT_eq_sum_gamma`, `PaperLib.Polynomial.Chebyshev.floor_sub_div_two_eq`.
- Polynomial basis, unique expansion, and concrete identities: `PaperLib.Polynomial.Chebyshev.monicChebyshevT_mem_degreeLE`, `PaperLib.Polynomial.Chebyshev.monicChebyshevT_mem_degreeLE_of_le`, `PaperLib.Polynomial.Chebyshev.linearIndependent_monicChebyshevT`, `PaperLib.Polynomial.Chebyshev.span_monicChebyshevT_eq_degreeLE`, `PaperLib.Polynomial.Chebyshev.existsUnique_monicChebyshevT_expansion`, `PaperLib.Polynomial.Chebyshev.monicChebyshevT_three`, `PaperLib.Polynomial.Chebyshev.X_sq_eq_monicChebyshevT_two_add_half`, `PaperLib.Polynomial.Chebyshev.monicChebyshevT_zero_ne_sum`.

**Literature-linked results**

- *theorem, exact match* — Proves the monic Chebyshev three-term recurrence, L^2(mu_T) orthogonality, derivative telescoping identity, explicit power-series and higher-derivative formulas, and polynomial basis uniqueness. (10 declarations; Mason & Handscomb 2002; Szegő 1939; Gautschi 2004)

**Sources**: [Mason & Handscomb 2002](https://doi.org/10.1201/9781420036114), *Chebyshev Polynomials*; [Szegő 1939](https://doi.org/10.1090/coll/023), *Orthogonal Polynomials*; [Gautschi 2004](https://doi.org/10.1093/oso/9780198506720.001.0001), *Orthogonal Polynomials*


### Chebyshev Spectral Differentiation and Product Convolution Matrices

`PaperLib.NumericalAnalysis.Spectral.ChebyshevSpectral.SpectralMatrices` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Spectral/ChebyshevSpectral/SpectralMatrices.lean) · 26 public theorems · 5 definitions · 755 lines

This module constructs the finite-dimensional modal spectral differentiation matrix $\mathbf{D}$, the endpoint evaluation row vectors $\mathbf{t}$ (at $+1$) and $\mathbf{s}$ (at $-1$), and the Chebyshev product convolution matrix $\mathbf{C}_v$ in the basis of Chebyshev polynomials of the first kind $\{T_0, \dots, T_N\}$ over an arbitrary commutative ring $R$. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Polynomial.Chebyshev.chebyshevDiffMatrix`: the $(N + 1) \times (N + 1)$ Chebyshev spectral differentiation matrix $\mathbf{D}$ over a commutative ring $R$, with entries $D_{k,j} = j$ for $k = 0 < j$ odd, $D_{k,j} = 2j$ for $0 < k < j$ with $j + k$ odd, and $0$ otherwise.
- `PaperLib.Polynomial.Chebyshev.chebyshevPosOneRow`, `PaperLib.Polynomial.Chebyshev.chebyshevNegOneRow`: the endpoint evaluation row vectors $t_k = T_k(1) = 1$ and $s_k = T_k(-1) = (-1)^k$.
- `PaperLib.Polynomial.Chebyshev.chebyshevMulMatrix`: the $(N + 1) \times (N + 1)$ Chebyshev product convolution matrix $\mathbf{C}_v$ over a commutative ring $R$ with invertible $2$.

**Main results**

- `PaperLib.Polynomial.Chebyshev.derivative_T_eq_sum_chebyshevDiffMatrix`, `PaperLib.Polynomial.Chebyshev.derivative_sum_chebyshevT`, `PaperLib.Polynomial.Chebyshev.eval_derivative_sum_chebyshevT`: exact polynomial and pointwise differentiation identities $p'(x) = \sum_{k=0}^N (\mathbf{D}\hat{\mathbf{u}})_k T_k(x)$ for any polynomial $p = \sum_{j=0}^N \hat{u}_j T_j$ of degree at most $N$.
- `PaperLib.Polynomial.Chebyshev.chebyshevPosOneRow_dotProduct`, `PaperLib.Polynomial.Chebyshev.chebyshevNegOneRow_dotProduct`, `PaperLib.Polynomial.Chebyshev.chebyshevPosOneRow_vecMul_diffMatrix_apply`, `PaperLib.Polynomial.Chebyshev.chebyshevNegOneRow_vecMul_diffMatrix_apply`, `PaperLib.Polynomial.Chebyshev.chebyshevPosOneRow_vecMul_diffMatrix_dotProduct`, `PaperLib.Polynomial.Chebyshev.chebyshevNegOneRow_vecMul_diffMatrix_dotProduct`: exact boundary value and boundary derivative evaluations $\mathbf{t} \cdot \hat{\mathbf{u}} = p(1)$, $\mathbf{s} \cdot \hat{\mathbf{u}} = p(-1)$, $(\mathbf{t}\mathbf{D}) \cdot \hat{\mathbf{u}} = p'(1)$, and $(\mathbf{s}\mathbf{D}) \cdot \hat{\mathbf{u}} = p'(-1)$.
- `PaperLib.Polynomial.Chebyshev.chebyshevMulMatrix_one`, `PaperLib.Polynomial.Chebyshev.mul_sum_chebyshevT_eq_of_support_le`: exact polynomial multiplication law $u v = \sum_{k=0}^N (\mathbf{C}_v \hat{\mathbf{u}})_k T_k$ whenever $\deg u + \deg v \le N$.

**Literature-linked results**

- *theorem, exact match* — Proves modal differentiation identities, endpoint evaluation and derivative pairings at +/-1, and coefficient-space multiplication for truncated Chebyshev series. (8 declarations; Mason & Handscomb 2002; Shen, Tang & Wang 2011; Gottlieb & Orszag 1977)

**Sources**: [Mason & Handscomb 2002](https://doi.org/10.1201/9781420036114), *Chebyshev Polynomials*; [Shen, Tang & Wang 2011](https://doi.org/10.1007/978-3-540-71041-7), *Spectral Methods: Algorithms, Analysis and Applications*; [Gottlieb & Orszag 1977](https://doi.org/10.1137/1.9781611970425), *Numerical Analysis of Spectral Methods*


### Chebyshev Subspace Projector and Integer-Order Weighted Chebyshev--Sobolev Spaces

`PaperLib.NumericalAnalysis.Spectral.ChebyshevSpectral.WeightedSobolev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Spectral/ChebyshevSpectral/WeightedSobolev.lean) · 39 public theorems · 17 definitions · 1,099 lines

Reusable $L^2(\mu_T)$ Chebyshev subspace projections, weighted-to-Lebesgue and $L^q(\mu_T)$ embeddings, and integer-order Chebyshev-weighted Sobolev Hilbert spaces $H^m_T((-1, 1))$.

**Main definitions**

- `PaperLib.Polynomial.Chebyshev.chebyshevSubspace`, `PaperLib.Polynomial.Chebyshev.chebyshevProjectorSub`, `PaperLib.Polynomial.Chebyshev.chebyshevProjector`: degree-$N$ polynomial subspace in $L^2(\mu_T)$ and its orthogonal projection.
- `PaperLib.Polynomial.Chebyshev.lpTwoToLqMeasureT`: continuous embedding $L^2(\mu_T) \to_L L^q(\mu_T)$ for $1 \le q \le 2$.
- `PaperLib.Polynomial.Chebyshev.chebyshevSobolevJetSubmodule`, `PaperLib.Polynomial.Chebyshev.ChebyshevSobolevNat`: integer-order Chebyshev-weighted Sobolev Hilbert spaces $H^m_T((-1, 1))$ with derivative coordinate maps `derivCoord`, `toL2`, `zeroEquivL2`, `lowerOrder`, `derivStep`, `ofPolynomial`, `ofContDiffOn`, and continuous representative embedding `toContinuousMap` ($H^1_T \hookrightarrow C([-1, 1])$).

**Main results**

- `PaperLib.Polynomial.Chebyshev.finrank_chebyshevSubspace`, `PaperLib.Polynomial.Chebyshev.eq_chebyshevProjector_iff`, `PaperLib.Polynomial.Chebyshev.chebyshevProjector_eq_sum_normalized`, `PaperLib.Polynomial.Chebyshev.opNorm_chebyshevProjector_eq_one`, `PaperLib.Polynomial.Chebyshev.norm_sub_chebyshevProjector_sq`, `PaperLib.Polynomial.Chebyshev.tendsto_chebyshevProjector`, `PaperLib.Polynomial.Chebyshev.tendstoUniformlyOn_chebyshevProjector_of_isCompact`: dimension, variational characterization, truncated orthonormal expansion, unit operator norm, Parseval tail formula, and strong/compact-uniform convergence of the Chebyshev projector.
- `PaperLib.Polynomial.Chebyshev.ae_measureT_iff_ae_Ioo`, `PaperLib.Polynomial.Chebyshev.memLp_two_Ioo_of_lp_measureT`, `PaperLib.Polynomial.Chebyshev.integrableOn_Ioo_of_lp_measureT`, `PaperLib.Polynomial.Chebyshev.integral_sq_Ioo_le_norm_sq`, `PaperLib.Polynomial.Chebyshev.integral_abs_Ioo_le_norm`, `PaperLib.Polynomial.Chebyshev.norm_lpTwoToLqMeasureT_le`: weighted-to-Lebesgue and $L^2(\mu_T) \to L^q(\mu_T)$ embedding bounds.
- `PaperLib.Polynomial.Chebyshev.isClosed_chebyshevSobolevJetSubmodule`, `PaperLib.Polynomial.Chebyshev.ChebyshevSobolevNat.toL2_injective`, `PaperLib.Polynomial.Chebyshev.ChebyshevSobolevNat.exists_continuousOn_rep`, `PaperLib.Polynomial.Chebyshev.ChebyshevSobolevNat.toL2_ae_eq_toContinuousMap`: Hilbert completeness, injectivity into $L^2(\mu_T)$, and continuous representative embedding.

**Literature-linked results**

- *theorem, exact match* — Proves orthogonal projection convergence in L^2(mu_T), weighted-to-Lebesgue embeddings, completeness of weighted Sobolev spaces, weak derivative compatibility, and existence of continuous representatives. (10 declarations; Shen, Tang & Wang 2011; Quarteroni & Valli 1994; Brezis 2010)

**Sources**: [Shen, Tang & Wang 2011](https://doi.org/10.1007/978-3-540-71041-7), *Spectral Methods: Algorithms, Analysis and Applications*; [Quarteroni & Valli 1994](https://doi.org/10.1007/978-3-540-85268-1), *Numerical Approximation of Partial Differential Equations*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*


### Fourier and Legendre Spectral Approximation

`PaperLib.NumericalAnalysis.Spectral.Core.FourierLegendreApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Spectral/Core/FourierLegendreApproximation.lean) · 65 public theorems · 13 definitions · 1,463 lines

Core approximation and differentiation theory for periodic Fourier and orthogonal Legendre spectral methods on canonical `Mathlib` and `PaperLib` carriers under standard Lean axioms:

1. Periodic Fourier–Galerkin projection `fourierTrunc`, Sobolev seminorms `fourierSobolevSeminorm`, Parseval at `s = 0`, periodic derivative identity, and `fourierTruncation_sobolev_algebraicRate`.
2. Analytic-strip predicate `IsAnalyticInStrip`, Cauchy contour-shift coefficient decay, and geometric `L^2` decay `fourierTruncation_analyticStrip_exponentialRate`.
3. `2N × 2N` periodic Fourier pseudospectral differentiation matrix `fourierDiffMatrix`, `fourierDiffMatrix_skewHermitian_exactOnTrig`, and `discreteFourierCoeff_aliasing`.
4. Legendre Sturm–Liouville operator `legendreSturmLiouvilleOp`, formal self-adjointness, `legendreProjection_sturmLiouville_decay`, odd-order weighted `H^1` decay, and witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`fourierTrunc`, `fourierTrunc_def`, `fourierTrunc_apply`, `continuous_fourierTrunc`, `integrable_fourierTrunc`, `fourierCoeff_fourierTrunc`, `fourierTrunc_add`, `fourierTrunc_smul`, `fourierTrunc_fourier`, `fourierTrunc_idempotent`, `fourierCoeff_sub_fourierTrunc`, `fourierSobolevSeminormSq`, `fourierSobolevSeminormSq_def`, `fourierSobolevSeminorm`, `fourierSobolevSeminorm_def`, `fourierSobolevSeminormSq_nonneg`, `fourierSobolevSeminorm_nonneg`, `fourierSobolevSeminormSq_zero`, `fourierSobolevSeminormSq_zero_eq_integral`, `fourierCoeff_deriv_eq`, `fourierTruncation_sobolev_algebraicRate_succ`, `fourierTruncation_sobolev_algebraicRate`, `lift2π`, `lift2π_def`, `IsAnalyticInStrip`, `isAnalyticInStrip_iff`, `lift2π_coe_eq`, `continuous_lift2π_of_isAnalyticInStrip`, `fourierCoeff_lift2π`, `fourierCoeff_analyticStrip_decay`, `fourierTruncation_analyticStrip_exponentialRate`, `fourierTruncation_analyticStrip_exponentialRate_le`, `isAnalyticInStrip_exp_I`, `not_isAnalyticInStrip_exp_I_half`, `not_isAnalyticInStrip_id`, `fourierGridNode`, `fourierGridNode_def`, `fourierGridNode_apply`, `fourierDiffMatrix`, `fourierDiffMatrix_apply` …

**Literature-linked results**

- *theorem, exact match* — Proves algebraic Sobolev and geometric analytic-strip decay rates for Fourier truncation, skew-Hermitian exactness and aliasing of discrete Fourier differentiation, and Legendre Sturm-Liouville spectral convergence rates. (9 declarations; Shen, Tang & Wang 2011; Hesthaven, Gottlieb & Gottlieb 2007; Gottlieb & Orszag 1977; Katznelson 2004)

**Sources**: [Shen, Tang & Wang 2011](https://doi.org/10.1007/978-3-540-71041-7), *Spectral Methods: Algorithms, Analysis and Applications*; [Hesthaven, Gottlieb & Gottlieb 2007](https://doi.org/10.1017/cbo9780511618352), *Spectral Methods for Time-Dependent Problems*; [Trefethen 2000](https://doi.org/10.1137/1.9780898719598), *Spectral Methods in MATLAB*; [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Gottlieb & Orszag 1977](https://doi.org/10.1137/1.9781611970425), *Numerical Analysis of Spectral Methods*


### Two-Dimensional Hooke Elasticity Tensors, Voigt Correspondence, and Discrete Fields

`PaperLib.NumericalAnalysis.Spectral.PeriodicHomogenization.ElasticTensors` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Spectral/PeriodicHomogenization/ElasticTensors.lean) · 62 public theorems · 8 definitions · 553 lines

Flags: 1 formalization caveat

Reusable infrastructure for two-dimensional periodic homogenization of linear elastic composites, proved under standard Lean axioms:

1. **2D isotropic Hooke stiffness tensor (`PaperLib.NumericalAnalysis.hooke2D`)**: defined via Walpole projectors `Elasticity.isotropicTensor (2 * (lam + mu)) (2 * mu)` (equivalently `Elasticity.isotropicElasticity (lam + mu) mu` on `Fin 2`), with the exact Lamé component formula `lam * δ_ij * δ_kl + mu * (δ_ik * δ_jl + δ_il * δ_jk)`, minor and major symmetries, action `(lam * ε.trace) • 1 + (2 * mu) • Matrix.infinitesimalStrain ε`, Voigt–tensor correspondence with `Elasticity.orthotropicVoigt2D (lam + 2 * mu) (lam + 2 * mu) lam mu`, exact positive-definiteness criterion `0 < mu ∧ 0 < lam + mu`, and strict quadratic form positivity on nonzero symmetric `2 × 2` strain tensors.
2. **General 2D Voigt stiffness matrix (`PaperLib.NumericalAnalysis.voigtFromTensor2D`)**: maps any fourth-order tensor on `Fin 2` to its `3 × 3` Voigt matrix `[[C 0 0 0 0, C 0 0 1 1, C 0 0 0 1], [C 1 1 0 0, C 1 1 1 1, C 1 1 0 1], [C 0 1 0 0, C 0 1 1 1, C 0 1 0 1]]`, preserving symmetry under `HasMajorSymm`, satisfying `voigtStress2 (applyMatrix C ε) = voigtFromTensor2D C *ᵥ voigtStrain2 ε` under `HasMinorSymm` and `ε.IsSymm`, and recovering `orthotropicVoigt2D (lam + 2 * mu) (lam + 2 * mu) lam mu` on `hooke2D lam mu`.
3. **4-component zero-padded Voigt embedding (`PaperLib.NumericalAnalysis.voigtPad4`, `PaperLib.NumericalAnalysis.voigtPad4Complex`)**: embeds 3-component 2D Voigt vectors into `Fin 4` with trailing zero component (`![v 0, v 1, v 2, 0]`) while preserving Euclidean squared norms.
4. **Discrete 2D field norms and spatial averages (`PaperLib.NumericalAnalysis.fieldNormSq`, `PaperLib.NumericalAnalysis.fieldNormSqComplex`, `PaperLib.NumericalAnalysis.fieldMean`)**: Frobenius $L^2$ energy norms on `Fin N₁ × Fin N₂ → Matrix (Fin 2) (Fin 2) ℝ` (and `ℂ`), spatial mean operator, linearity, mean-subtraction orthogonality, and `[Nontrivial]` concrete 2D elasticity witnesses.

**Main definitions**

- `PaperLib.NumericalAnalysis.hooke2D`, `PaperLib.NumericalAnalysis.voigtPair2`, `PaperLib.NumericalAnalysis.voigtFromTensor2D`.
- `PaperLib.NumericalAnalysis.voigtPad4`, `PaperLib.NumericalAnalysis.voigtPad4Complex`.
- `PaperLib.NumericalAnalysis.fieldNormSq`, `PaperLib.NumericalAnalysis.fieldNormSqComplex`, `PaperLib.NumericalAnalysis.fieldMean`.

**Main results**

- `PaperLib.NumericalAnalysis.hooke2D_apply`, `PaperLib.NumericalAnalysis.hooke2D_eq_isotropicElasticity`, `PaperLib.NumericalAnalysis.hasMinorSymm_hooke2D`, `PaperLib.NumericalAnalysis.hasMajorSymm_hooke2D`, `PaperLib.NumericalAnalysis.applyMatrix_hooke2D`, `PaperLib.NumericalAnalysis.applyMatrix_hooke2D_of_isSymm`, `PaperLib.NumericalAnalysis.posDef_hooke2D_voigt_iff`, `PaperLib.NumericalAnalysis.voigtStress2_applyMatrix_hooke2D`, `PaperLib.NumericalAnalysis.frobenius_inner_applyMatrix_hooke2D_pos`.
- `PaperLib.NumericalAnalysis.voigtFromTensor2D_isSymm`, `PaperLib.NumericalAnalysis.voigtStress2_applyMatrix_of_hasMinorSymm`, `PaperLib.NumericalAnalysis.voigtFromTensor2D_hooke2D`.
- `PaperLib.NumericalAnalysis.sum_sq_voigtPad4`, `PaperLib.NumericalAnalysis.sum_norm_sq_voigtPad4Complex`.
- `PaperLib.NumericalAnalysis.fieldMean_const`, `PaperLib.NumericalAnalysis.fieldMean_sub_fieldMean`, `PaperLib.NumericalAnalysis.fieldNormSq_add_const`.

**Literature-linked results**

- *theorem, close match* — Proves minor and major symmetries and positive-definiteness thresholds (mu > 0, lambda + mu > 0) for 2D Hooke tensors together with orthogonal mean-fluctuation decompositions on periodic grids. (7 declarations; Moulinec & Suquet 1998; Jikov, Kozlov & Oleinik 1994)

**Sources**: [Jikov, Kozlov & Oleinik 1994](https://doi.org/10.1007/978-3-642-84659-5), *Homogenization of Differential Operators and Integral Functionals*; [Shen 2018](https://doi.org/10.1007/978-3-319-91214-1), *Periodic Homogenization of Elliptic Systems*; [Moulinec & Suquet 1998](https://doi.org/10.1016/s0045-7825(97)00218-1), *A numerical method for computing the overall response of nonlinear composites with complex microstructure*


### Periodic Discrete Green Operator and Frequency-Grid Projections in Two Dimensions

`PaperLib.NumericalAnalysis.Spectral.PeriodicHomogenization.GreenOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Spectral/PeriodicHomogenization/GreenOperator.lean) · 45 public theorems · 10 definitions · 1,167 lines

Flags: 2 formalization caveats

Reusable infrastructure for the 2D Moulinec–Suquet periodic Lippmann–Schwinger operator in Fourier space, proved under standard Lean axioms:

1. **Exact 2D Lamé Green symbol formula (`PaperLib.NumericalAnalysis.greenSymbol2D_eq_lame_formula`)**: proves that `Elasticity.greenSymbol (d := 2) (lam0 + mu0) mu0 ξ j k l m` coincides entrywise with the standard 2D Lamé expression `(4 * mu0 * ‖ξ‖²)⁻¹ (δ_lj ξ_m ξ_k + δ_mj ξ_l ξ_k + δ_lk ξ_j ξ_m + δ_mk ξ_l ξ_j) - (lam0 + mu0) / (mu0 * (lam0 + 2 * mu0)) * ξ_j ξ_k ξ_l ξ_m / ‖ξ‖⁴`.
2. **DFT-ordered and centered 2D frequency grids (`PaperLib.NumericalAnalysis.dftFreq1D`, `PaperLib.NumericalAnalysis.dftFreq2D`, `PaperLib.NumericalAnalysis.centeredFreq1D`, `PaperLib.NumericalAnalysis.centeredFreq2D`, `PaperLib.NumericalAnalysis.centeredFreqShift`, `PaperLib.NumericalAnalysis.greenSymbolDFT2D`)**: relates the standard unitary DFT index order `0, 1, ..., ⌊N/2⌋, -(N - ⌊N/2⌋ - 1), ..., -1` (via `centeredFreqShift`) to the centered grid `(h - ⌊(N - 1) / 2⌋) / L` (`h : Fin N`). To guarantee exact reality of the inverse DFT on even grids without asymmetric Nyquist cross-terms `(N₁/2, k₂)` or `(k₁, N₂/2)`, we provide both the raw DFT frequency symbol `Elasticity.greenSymbol κ₀ μ₀ (dftFreq2D L₁ L₂ N₁ N₂ k)` and the canonical Hermitian-symmetrized discrete Green symbol `greenSymbolDFT2D` (zeroing mixed Nyquist frequencies or symmetrizing `(Γ̂₀(ξ(k)) + Γ̂₀(ξ(-k))) / 2`, which preserves minor/major symmetries, nonnegativity, the exact `max (2 μ₀)⁻¹ (λ₀ + 2 μ₀)⁻¹` spectral norm bound, and equals `Elasticity.greenSymbol` at all non-Nyquist modes and at `(N₁/2, N₂/2)` and `(0, 0)`). We also formalize the exact Nyquist-reality characterization and the centered-vs-DFT Nyquist equivalence.
3. **Discrete 2D periodic Green operator (`PaperLib.NumericalAnalysis.discreteGreenOp2DComplex`, `PaperLib.NumericalAnalysis.discreteGreenOp2D`)**: applies `Matrix.unitaryDFT2D` componentwise to a `2 × 2` matrix field, contracts each Fourier mode with `greenSymbolDFT2D`, and applies `(Matrix.unitaryDFT2D)ᴴ`.
4. **Structural properties, energy bounds, and mixed-Nyquist asymmetry**:
- exact reality preservation for EVERY real field (`discreteGreenOp2DComplex_real_im_eq_zero`, `discreteGreenOp2DComplex_ofReal`),
- pointwise matrix symmetry (`discreteGreenOp2D_isSymm`),
- vanishing spatial average (`fieldMean_discreteGreenOp2D`),
- sharp uniform Frobenius $L^2$ operator bound (`discreteGreenOp2D_norm_sq_le`),
- algebraic Green–Hooke compatibility / idempotence (`greenSymbol_comp_hooke2D_greenSymbol`, `discreteGreenOp2D_hooke2D_idemp`),
- general mixed-Nyquist asymmetry of the raw unsymmetrized DFT symbol whenever one axis is even and the other has length at least `3` (`greenSymbol_dftFreq2D_mixed_nyquist_ne`, `exists_greenSymbol_dftFreq2D_mixed_nyquist_ne`, `greenSymbol_dftFreq2D_neg_finTwo`).

**Main definitions**

- `PaperLib.NumericalAnalysis.dftFreq1D`, `PaperLib.NumericalAnalysis.dftFreq2D`, `PaperLib.NumericalAnalysis.centeredFreq1D`, `PaperLib.NumericalAnalysis.centeredFreq2D`, `PaperLib.NumericalAnalysis.centeredFreqShift`.
- `PaperLib.NumericalAnalysis.greenSymbolDFT2D`, `PaperLib.NumericalAnalysis.dftField2D`, `PaperLib.NumericalAnalysis.idftField2D`, `PaperLib.NumericalAnalysis.discreteGreenOp2DComplex`, `PaperLib.NumericalAnalysis.discreteGreenOp2D`.

**Main results**

- `PaperLib.NumericalAnalysis.greenSymbol2D_eq_lame_formula`, `PaperLib.NumericalAnalysis.lambdaJ_two_eq`.
- `PaperLib.NumericalAnalysis.dftFreq1D_zero`, `PaperLib.NumericalAnalysis.dftFreq1D_neg`, `PaperLib.NumericalAnalysis.dftFreq1D_centeredFreqShift`, `PaperLib.NumericalAnalysis.dftFreq2D_centeredFreqShift`.
- `PaperLib.NumericalAnalysis.greenSymbolDFT2D_eq_greenSymbol`, `PaperLib.NumericalAnalysis.greenSymbolDFT2D_neg`, `PaperLib.NumericalAnalysis.hasMinorSymm_greenSymbolDFT2D`, `PaperLib.NumericalAnalysis.hasMajorSymm_greenSymbolDFT2D`, `PaperLib.NumericalAnalysis.frobenius_norm_applyMatrixComplex_greenSymbolDFT2D_le`.
- `PaperLib.NumericalAnalysis.discreteGreenOp2DComplex_real_im_eq_zero`, `PaperLib.NumericalAnalysis.discreteGreenOp2DComplex_ofReal`, `PaperLib.NumericalAnalysis.discreteGreenOp2D_isSymm`, `PaperLib.NumericalAnalysis.fieldMean_discreteGreenOp2D`, `PaperLib.NumericalAnalysis.discreteGreenOp2D_norm_sq_le`, `PaperLib.NumericalAnalysis.greenSymbol_comp_hooke2D_greenSymbol`, `PaperLib.NumericalAnalysis.discreteGreenOp2D_hooke2D_idemp`.
- `PaperLib.NumericalAnalysis.greenSymbol_dftFreq2D_mixed_nyquist_ne`, `PaperLib.NumericalAnalysis.exists_greenSymbol_dftFreq2D_mixed_nyquist_ne`, `PaperLib.NumericalAnalysis.greenSymbol_dftFreq2D_neg_finTwo`.

**Literature-linked results**

- *theorem, exact match* — Proves the closed-form 2D Lame Fourier Green symbol, Parseval norm bounds, zero-mean projection, and projection idempotence Gamma^0 : C^0 : Gamma^0 = Gamma^0. (7 declarations; Moulinec & Suquet 1998)

**Sources**: [Bensoussan, Lions & Papanicolaou 2011](https://doi.org/10.1090/chel/374), *Asymptotic Analysis for Periodic Structures*; [Jikov, Kozlov & Oleinik 1994](https://doi.org/10.1007/978-3-642-84659-5), *Homogenization of Differential Operators and Integral Functionals*; [Moulinec & Suquet 1998](https://doi.org/10.1016/s0045-7825(97)00218-1), *A numerical method for computing the overall response of nonlinear composites with complex microstructure*


### Exact 1D Layered Laminate Homogenization and Perturbed Lippmann–Schwinger Bounds

`PaperLib.NumericalAnalysis.Spectral.PeriodicHomogenization.LaminateExact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Spectral/PeriodicHomogenization/LaminateExact.lean) · 18 public theorems · 7 definitions · 1,155 lines

Flags: 2 formalization caveats

Reusable periodic homogenization infrastructure extending `PaperLib.NumericalAnalysis.Spectral.PeriodicHomogenization`, proved under standard Lean axioms:

1. **Exact 1D layered laminate Green collapse and two-phase closed-form homogenization (`PaperLib.NumericalAnalysis.IsLayeredX1`, `PaperLib.NumericalAnalysis.greenAxis1`, `PaperLib.NumericalAnalysis.discreteGreenOp2D_layeredX1`, `PaperLib.NumericalAnalysis.laminateVoigt2D`)**: proves that on any 1D-layered polarization field invariant in `x₂`, `discreteGreenOp2D` collapses to pointwise contraction with `greenAxis1` on `τ - ⟨τ⟩`; establishes that the analytical Reuss–Voigt strain field is an exact fixed point yielding `laminateVoigt2D`, and proves one-iteration exact collapse at volume fraction `θ = 1 / 2` with arithmetic-mean reference parameters.
2. **Perturbed Lippmann–Schwinger error-floor bound (`PaperLib.NumericalAnalysis.perturbedLippmannSchwinger_error_bound`, `PaperLib.NumericalAnalysis.perturbedLippmannSchwinger_error_floor`)**: proves the discrete $L^2$ error bound with additive step noise `η` via Minkowski's inequality.

**Main definitions**

- `PaperLib.NumericalAnalysis.IsLayeredX1`, `PaperLib.NumericalAnalysis.greenAxis1`, `PaperLib.NumericalAnalysis.twoPhaseLaminateC`, `PaperLib.NumericalAnalysis.phaseOneFraction`, `PaperLib.NumericalAnalysis.laminateVoigt2D`, `PaperLib.NumericalAnalysis.laminateStrainField`.
- `PaperLib.NumericalAnalysis.perturbedLippmannSchwingerIter`.

**Main results**

- `PaperLib.NumericalAnalysis.applyMatrix_greenAxis1`, `PaperLib.NumericalAnalysis.discreteGreenOp2D_layeredX1`, `PaperLib.NumericalAnalysis.fieldMean_laminateStrainField`, `PaperLib.NumericalAnalysis.lippmannSchwingerStep_laminateStrainField`, `PaperLib.NumericalAnalysis.homogenizedStiffnessMatrix_laminateStrainField`, `PaperLib.NumericalAnalysis.lippmannSchwingerIter_twoPhaseLaminate_one_step`.
- `PaperLib.NumericalAnalysis.sqrt_fieldNormSq_add_le`, `PaperLib.NumericalAnalysis.perturbedLippmannSchwinger_error_bound`, `PaperLib.NumericalAnalysis.perturbedLippmannSchwinger_error_floor`.

**Literature-linked results**

- *theorem, close match* — Proves collapse of the 2D Green operator on x_1-layered fields, exact fixed-point satisfaction and homogenized Voigt recovery for two-phase laminates, and perturbed Lippmann-Schwinger contraction error bounds. (5 declarations; Moulinec & Suquet 1998; Jikov, Kozlov & Oleinik 1994)

**Sources**: [Jikov, Kozlov & Oleinik 1994](https://doi.org/10.1007/978-3-642-84659-5), *Homogenization of Differential Operators and Integral Functionals*; [Bensoussan, Lions & Papanicolaou 2011](https://doi.org/10.1090/chel/374), *Asymptotic Analysis for Periodic Structures*; [Moulinec & Suquet 1998](https://doi.org/10.1016/s0045-7825(97)00218-1), *A numerical method for computing the overall response of nonlinear composites with complex microstructure*


### Discrete Moulinec–Suquet Lippmann–Schwinger Fixed-Point Operator and Energy Convergence

`PaperLib.NumericalAnalysis.Spectral.PeriodicHomogenization.LippmannSchwinger` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Spectral/PeriodicHomogenization/LippmannSchwinger.lean) · 22 public theorems · 6 definitions · 490 lines

Reusable infrastructure for the 2D Moulinec–Suquet fixed-point / Lippmann–Schwinger periodic homogenization solver, established under standard Lean axioms:

1. **Discrete polarization and Lippmann–Schwinger operators (`PaperLib.NumericalAnalysis.polarizationField`, `PaperLib.NumericalAnalysis.lippmannSchwingerStep`, `PaperLib.NumericalAnalysis.lippmannSchwingerIter`)**: given local heterogeneous stiffness field `C : Fin N₁ × Fin N₂ → FourthOrderTensor (Fin 2)`, homogeneous isotropic reference Lamé constants `lam0, mu0`, and macroscopic symmetric strain `E₀ : Matrix (Fin 2) (Fin 2) ℝ`:
- `polarizationField lam0 mu0 C ε p := (C p - hooke2D lam0 mu0) : ε p`,
- `lippmannSchwingerStep L₁ L₂ lam0 mu0 C E₀ ε p := E₀ - discreteGreenOp2D L₁ L₂ lam0 mu0 (polarizationField lam0 mu0 C ε) p`,
- `lippmannSchwingerIter L₁ L₂ lam0 mu0 C E₀ k ε₀` iterates `lippmannSchwingerStep` `k` times.
2. **Contraction and unique fixed-point theorem (`PaperLib.NumericalAnalysis.lippmannSchwingerStep_lipschitz`, `PaperLib.NumericalAnalysis.lippmannSchwingerStep_contraction`, `PaperLib.NumericalAnalysis.lippmannSchwingerIter_error_bound`)**: when the local stiffness perturbation satisfies the uniform spectral bound `‖(C p - hooke2D lam0 mu0) : A‖ ≤ κ_δ ‖A‖` at every grid cell `p` (where `q := max (2 * mu0)⁻¹ (lam0 + 2 * mu0)⁻¹ * κ_δ < 1`), `lippmannSchwingerStep` is a strict contraction in the discrete Frobenius $L^2$ norm (`fieldNormSq`), preserves pointwise matrix symmetry and spatial mean `E₀`, and satisfies the geometric error bound `‖ε^(k) - ε^*‖_{L^2} ≤ q^k ‖ε^(0) - ε^*‖_{L^2}` (Banach fixed-point convergence).
3. **Homogenized stress and Voigt stiffness extraction (`PaperLib.NumericalAnalysis.homogenizedStress`, `PaperLib.NumericalAnalysis.homogenizedStiffnessMatrix`)**: averages local stress `C p : ε p` over the RVE grid (`fieldMean`) and constructs the `3 × 3` effective Voigt stiffness matrix `ℂ^hom` column-by-column from the three canonical unit macro strains `![1, 0, 0]`, `![0, 1, 0]`, `![0, 0, 1]` (corresponding to `e₁₁`, `e₂₂`, and shear `2 ε₁₂ = 1` via `Elasticity.ofVoigtStrain2`).
4. **Exact zero-perturbation and homogeneous-medium benchmarks**: when `C p = hooke2D lam0 mu0` uniformly, `lippmannSchwingerStep` collapses to `fun _ ↦ E₀`, and `homogenizedStiffnessMatrix` recovers `orthotropicVoigt2D (lam0 + 2 * mu0) (lam0 + 2 * mu0) lam0 mu0`.

**Main definitions**

- `PaperLib.NumericalAnalysis.polarizationField`, `PaperLib.NumericalAnalysis.lippmannSchwingerStep`, `PaperLib.NumericalAnalysis.lippmannSchwingerIter`.
- `PaperLib.NumericalAnalysis.unitMacroStrain2D`, `PaperLib.NumericalAnalysis.homogenizedStress`, `PaperLib.NumericalAnalysis.homogenizedStiffnessMatrix`.

**Main results**

- `PaperLib.NumericalAnalysis.lippmannSchwingerStep_isSymm`, `PaperLib.NumericalAnalysis.fieldMean_lippmannSchwingerStep`, `PaperLib.NumericalAnalysis.lippmannSchwingerStep_sub`, `PaperLib.NumericalAnalysis.lippmannSchwingerStep_lipschitz`, `PaperLib.NumericalAnalysis.lippmannSchwingerStep_contraction`, `PaperLib.NumericalAnalysis.lippmannSchwingerIter_error_bound`, `PaperLib.NumericalAnalysis.lippmannSchwingerStep_unique_fixed`.
- `PaperLib.NumericalAnalysis.lippmannSchwingerStep_homogeneous`, `PaperLib.NumericalAnalysis.homogenizedStiffnessMatrix_homogeneous`.

**Literature-linked results**

- *theorem, close match* — Proves macroscopic strain preservation, strict contraction and geometric convergence of the discrete Lippmann-Schwinger iteration under isotropic reference media, and exact consistency on homogeneous media. (6 declarations; Moulinec & Suquet 1998; Allaire & Amar 1999; Griso 2006)

**Sources**: [Bensoussan, Lions & Papanicolaou 2011](https://doi.org/10.1090/chel/374), *Asymptotic Analysis for Periodic Structures*; [Shen 2018](https://doi.org/10.1007/978-3-319-91214-1), *Periodic Homogenization of Elliptic Systems*; [Moulinec & Suquet 1998](https://doi.org/10.1016/s0045-7825(97)00218-1), *A numerical method for computing the overall response of nonlinear composites with complex microstructure*; [Allaire & Amar 1999](https://doi.org/10.1051/cocv:1999110), *Boundary layer tails in periodic homogenization*; [Griso 2006](https://doi.org/10.1142/s021953050600070x), *Interior Error Estimate For Periodic Homogenization*


### Mirrored-Domain PMUBC Tensor-Field Symmetries and Spectral Rays

`PaperLib.NumericalAnalysis.Spectral.PeriodicHomogenization.MirroredSymmetry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Spectral/PeriodicHomogenization/MirroredSymmetry.lean) · 31 public theorems · 8 definitions · 1,028 lines

Reusable periodic homogenization infrastructure extending `PaperLib.NumericalAnalysis.Spectral.PeriodicHomogenization`. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.NumericalAnalysis.HasComponentMirrorParity`: componentwise 2D axial mirror parity for `2 × 2` real matrix fields.
- `PaperLib.NumericalAnalysis.HasPMUBCNormalSymm`, `PaperLib.NumericalAnalysis.HasPMUBCShearSymm`: normal (`EE/EE/OO`) and shear (`OO/OO/EE`) PMUBC mirror-symmetry predicates.
- `PaperLib.NumericalAnalysis.IsAxisMirroredTensor`: axiswise even mirror symmetry on 2D fields.
- `PaperLib.NumericalAnalysis.pmubcMirrorField`, `PaperLib.NumericalAnalysis.pmubcMirrorStiffness`: quarter-domain mirror-extension operators.
- `PaperLib.NumericalAnalysis.HasOrthotropicZeroCoupling`: vanishing normal–shear cross-coupling for 2D fourth-order elasticity tensors.

**Main results**

- `PaperLib.NumericalAnalysis.hasComponentMirrorParity_pmubcMirrorField`, `PaperLib.NumericalAnalysis.isSymm_pmubcMirrorField`, `PaperLib.NumericalAnalysis.isAxisMirroredTensor_pmubcMirrorStiffness`: parity and symmetry properties of quarter-domain mirrored extensions.
- `PaperLib.NumericalAnalysis.hasOrthotropicZeroCoupling_hooke2D`, `PaperLib.NumericalAnalysis.polarizationField_hasComponentMirrorParity`, `PaperLib.NumericalAnalysis.polarizationField_pmubcNormalSymm`, `PaperLib.NumericalAnalysis.polarizationField_pmubcShearSymm`: preservation of PMUBC mirror parities under orthotropic and isotropic Hooke polarization.
- `PaperLib.NumericalAnalysis.dftField2D_pmubc_div_phase_im_eq_zero`: Common Spectral Ray Theorem showing every DFT entry of a PMUBC-symmetric field lies on the real-scaled `EE` phase ray.
- `PaperLib.NumericalAnalysis.hasPMUBCNormalSymm_discreteGreenOp2D_iff`, `PaperLib.NumericalAnalysis.hasPMUBCShearSymm_discreteGreenOp2D_iff`, `PaperLib.NumericalAnalysis.hasPMUBCNormalSymm_discreteGreenOp2D_of_nyquist_zero`, `PaperLib.NumericalAnalysis.hasPMUBCShearSymm_discreteGreenOp2D_of_nyquist_zero`: exact corner Nyquist characterizations and sufficient vanishing conditions for `discreteGreenOp2D`.

**Literature-linked results**

- *theorem, close match* — Proves preservation of normal and shear PMUBC mirror symmetries under orthotropic polarization, the Common Spectral Ray real-quotient theorem, and exact Nyquist preservation criteria for discreteGreenOp2D. (5 declarations; Moulinec & Suquet 1998)

**Sources**: [Bensoussan, Lions & Papanicolaou 2011](https://doi.org/10.1090/chel/374), *Asymptotic Analysis for Periodic Structures*; [Jikov, Kozlov & Oleinik 1994](https://doi.org/10.1007/978-3-642-84659-5), *Homogenization of Differential Operators and Integral Functionals*; [Moulinec & Suquet 1998](https://doi.org/10.1016/s0045-7825(97)00218-1), *A numerical method for computing the overall response of nonlinear composites with complex microstructure*


