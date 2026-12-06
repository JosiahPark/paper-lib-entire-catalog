# Compact Finite Difference

Area `PaperLib.NumericalAnalysis.CompactFiniteDifference` of DeepMind's PaperLib: 4 modules, 145 public theorems, 23 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DiscreteGCL` | 34 | Symmetric-Conservative Discrete Metric Determinants and Geometric Conservation Law |
| `PadeCompact/Basic` | 79 | Fourth-Order Padé Compact Operators and Exact Polynomial Reproduction |
| `PadeCompact/Stability` | 20 | Tridiagonal Padé Stability, Error Transfer, and Sharpness Witnesses |
| `PadeCompact/Taylor` | 12 | Quantitative Peano-Cauchy and Asymptotic Truncation Error Bounds for Padé Schemes |

### Symmetric-Conservative Discrete Metric Determinants and Geometric Conservation Law

`PaperLib.NumericalAnalysis.CompactFiniteDifference.DiscreteGCL` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/CompactFiniteDifference/DiscreteGCL.lean) · 34 public theorems · 9 definitions · 569 lines

This module develops the symmetric-conservative metric determinant `symmMetricDet` for commuting linear differentiation operators, its continuous equivalence to the curvilinear Jacobian determinant for $C^2$ coordinate maps on `EuclideanSpace ℝ (Fin D)`, the universal discrete time-volume and spatial Geometric Conservation Law (GCL) identities, and explicit centered finite-difference instantiations demonstrating why the naive non-symmetric product `naiveMetricDet` violates the discrete GCL.

**Main declarations**

- `NumericalAnalysis.symmMetricDet`, `NumericalAnalysis.naiveMetricDet`.
- `NumericalAnalysis.partialDerivLinearOp`, `NumericalAnalysis.symmMetricDet_partialDeriv_eq_jacobianDet`, `NumericalAnalysis.symmMetricDet_partialDeriv_fin2_eq_jacobianDet`.
- `NumericalAnalysis.discrete_gcl_time_volume`, `NumericalAnalysis.discrete_gcl_spatial`, `NumericalAnalysis.discrete_gcl_spatial_3d`.
- `NumericalAnalysis.oddAvgDiffLinear`, `NumericalAnalysis.grid2DCenteredDiffX`, `NumericalAnalysis.grid2DCenteredDiffY`, `NumericalAnalysis.grid3DCenteredDiffX`, `NumericalAnalysis.grid3DCenteredDiffY`, `NumericalAnalysis.grid3DCenteredDiffT`, `NumericalAnalysis.grid3D_discrete_gcl_time_volume`, `NumericalAnalysis.grid3D_discrete_gcl_spatial`, `NumericalAnalysis.naiveMetricDet_not_discrete_gcl`.

**Literature-linked results**

- *theorem, exact match* — Exact continuous equivalence of symmMetricDet and naiveMetricDet under Leibniz product rule, universal discrete spatial and space-time GCL identities for arbitrary commuting linear difference operators, and naive-metric failure witness. (34 declarations; Visbal & Gaitonde 2002; Thomas & Lombard 1979; Lele 1992)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Visbal & Gaitonde 2002](https://doi.org/10.1006/jcph.2002.7117), *On the Use of Higher-Order Finite-Difference Schemes on Curvilinear and Deforming Meshes*; [Thomas & Lombard 1979](https://doi.org/10.2514/3.61273), *Geometric Conservation Law and Its Application to Flow Computations on Moving Grids*; [Lele 1992](https://doi.org/10.1016/0021-9991(92)90324-r), *Compact finite difference schemes with spectral-like resolution*


### Fourth-Order Padé Compact Operators and Exact Polynomial Reproduction

`PaperLib.NumericalAnalysis.CompactFiniteDifference.PadeCompact.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/CompactFiniteDifference/PadeCompact/Basic.lean) · 79 public theorems · 11 definitions · 739 lines

This module defines the 1D and 2D fourth-order Padé / compact finite-difference operators, third-order one-sided boundary closures, and symmetric tridiagonal Padé matrices, and proves their linearity, symmetries, stencil identities, and exactness on polynomials:

1. **Compact and one-sided difference operators**: `centeredDiff1D`, `centeredDiff2D1D`, `compactSecondDeriv`, `padeCompactOp`, `centeredDiffX`, `centeredDiffY`, `compactMixedDeriv`, `oneSidedFirstDeriv3`, `oneSidedSecondDeriv3`, `padeTridiagMatrix`, and `padeSecondDerivMatrix`.
2. **Exact polynomial annihilation and reproduction**: exactness of `padeCompactOp` on polynomials of degree $\le 4$, `compactSecondDeriv` on polynomials of degree $\le 5$, `compactMixedDeriv` on bivariate monomials $x^a y^b$ with $a \le 2$ or $b \le 2$ (covering all bivariate polynomials of total degree $\le 5$), and `oneSidedFirstDeriv3` / `oneSidedSecondDeriv3` on polynomials of degrees $\le 3$ and $\le 4$.

**Main declarations**

- `NumericalAnalysis.centeredDiff1D`, `NumericalAnalysis.centeredDiff2D1D`, `NumericalAnalysis.compactSecondDeriv`, `NumericalAnalysis.padeCompactOp`, `NumericalAnalysis.centeredDiffX`, `NumericalAnalysis.centeredDiffY`, `NumericalAnalysis.compactMixedDeriv`, `NumericalAnalysis.oneSidedFirstDeriv3`, `NumericalAnalysis.oneSidedSecondDeriv3`, `NumericalAnalysis.padeTridiagMatrix`, `NumericalAnalysis.padeSecondDerivMatrix`.
- `NumericalAnalysis.padeCompactOp_polynomial`, `NumericalAnalysis.compactSecondDeriv_polynomial`, `NumericalAnalysis.compactMixedDeriv_monomial`, `NumericalAnalysis.compactMixedDeriv_bivariatePoly`, `NumericalAnalysis.oneSidedFirstDeriv3_polynomial`, `NumericalAnalysis.oneSidedSecondDeriv3_polynomial`.

**Literature-linked results**

- *theorem, exact match* — Linearity, reflection parity, and exact polynomial reproduction up to degree 4 (first derivative and second derivative) for fourth-order Pade compact stencils and degree 3 for one-sided boundary closures. (79 declarations; Lele 1992; LeVeque 2007)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Trefethen 2013](https://openalex.org/W253307310), *Approximation Theory and Approximation Practice*; [Lele 1992](https://doi.org/10.1016/0021-9991(92)90324-r), *Compact finite difference schemes with spectral-like resolution*


### Tridiagonal Padé Stability, Error Transfer, and Sharpness Witnesses

`PaperLib.NumericalAnalysis.CompactFiniteDifference.PadeCompact.Stability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/CompactFiniteDifference/PadeCompact/Stability.lean) · 20 public theorems · 1 definitions · 644 lines

This module establishes $\ell^\infty$ stability, nonsingularity, and $\mathcal{O}(h^4)$ error transfer for the fourth-order Padé tridiagonal systems defined in `PadeCompact.Basic` using the Peano-Cauchy bounds from `PadeCompact.Taylor`, together with explicit positive and sharpness witnesses:

1. **Tridiagonal Padé matrix invertibility, $\ell^\infty$ stability, and error transfer**:
- `norm_inf_le_three_mul_padeTridiagMatrix_mulVec` and `isUnit_padeTridiagMatrix`.
- `padeTridiagMatrix_solve_error_le`, `padeGradientRHS`, `padeGradient_grid_residual_eq`, `padeGradient_grid_error_le`, `padeGradient_grid_error_le_of_ne_zero`, and `padeGradient_grid_isBigO`.
- `compactSecondDeriv_perturbed_error_le` and `compactSecondDeriv_order4_of_order5_grad`.
- `norm_inf_le_three_halves_mul_padeSecondDerivMatrix_mulVec` and `isUnit_padeSecondDerivMatrix`.
2. **Positive and sharpness witnesses**: exact formula on `Real.exp` (`padeCompactOp_exp_witness`), sharp leading-error witnesses on $t^5$, $t^6$, $s^3 t^3$, $t^4$, $t^5$ (one-sided), and $N = 3$ tridiagonal action (`padeTridiagMatrix_fin3_witness`).

**Main declarations**

- `NumericalAnalysis.norm_inf_le_three_mul_padeTridiagMatrix_mulVec`, `NumericalAnalysis.isUnit_padeTridiagMatrix`, `NumericalAnalysis.padeTridiagMatrix_solve_error_le`, `NumericalAnalysis.padeGradientRHS`, `NumericalAnalysis.padeGradientRHS_def`, `NumericalAnalysis.padeGradientRHS_apply`, `NumericalAnalysis.padeGradient_grid_residual_eq`, `NumericalAnalysis.padeGradient_grid_error_le`, `NumericalAnalysis.padeGradient_grid_error_le_of_ne_zero`, `NumericalAnalysis.padeGradient_grid_isBigO`, `NumericalAnalysis.compactSecondDeriv_perturbed_error_le`, `NumericalAnalysis.compactSecondDeriv_order4_of_order5_grad`, `NumericalAnalysis.norm_inf_le_three_halves_mul_padeSecondDerivMatrix_mulVec`, `NumericalAnalysis.isUnit_padeSecondDerivMatrix`.
- `NumericalAnalysis.padeCompactOp_exp_witness`, `NumericalAnalysis.padeCompactOp_pow5_witness`, `NumericalAnalysis.compactSecondDeriv_pow6_witness`, `NumericalAnalysis.compactMixedDeriv_pow3_witness`, `NumericalAnalysis.oneSidedFirstDeriv3_pow4_witness`, `NumericalAnalysis.oneSidedSecondDeriv3_pow5_witness`, `NumericalAnalysis.padeTridiagMatrix_fin3_witness`.

**Literature-linked results**

- *theorem, exact match* — Uniform l^infinity stability bounds ||A^(-1)||_infinity &lt;= 3 and &lt;= 3/2 for padeTridiagMatrix and padeSecondDerivMatrix, global O(h^4) tridiagonal gradient error transfer, and cascaded second-derivative accuracy. (20 declarations; Lele 1992; LeVeque 2007; Golub & Van Loan 2013)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Lele 1992](https://doi.org/10.1016/0021-9991(92)90324-r), *Compact finite difference schemes with spectral-like resolution*


### Quantitative Peano-Cauchy and Asymptotic Truncation Error Bounds for Padé Schemes

`PaperLib.NumericalAnalysis.CompactFiniteDifference.PadeCompact.Taylor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/CompactFiniteDifference/PadeCompact/Taylor.lean) · 12 public theorems · 2 definitions · 1,043 lines

This module proves sharp non-asymptotic Peano-Cauchy Taylor remainder bounds and asymptotic consistency (`IsBigO` on `𝓝[≠] 0`) for the 1D and 2D fourth-order compact operators and third-order one-sided boundary operators defined in `PadeCompact.Basic`:

1. **1D centered and Padé compact operators**:
- `abs_centeredDiff1D_sub_deriv_le`: $\frac{1}{6} M_3 h^2$.
- `abs_padeCompactOp_sub_centeredDiff1D_le_of_isOpen` and `abs_padeCompactOp_sub_centeredDiff1D_le`: $\frac{1}{180} M_5 h^4$.
- `abs_compactSecondDeriv_sub_iteratedDeriv2_le_of_isOpen` and `abs_compactSecondDeriv_sub_iteratedDeriv2_le`: $\frac{1}{360} M_6 h^4$.
2. **2D compact mixed derivative**:
- `abs_compactMixedDeriv_sub_mixedPartial_le_of_isOpen` and `abs_compactMixedDeriv_sub_mixedPartial_le`: $\frac{1}{36} M_{3,3} h_x^2 h_y^2$.
3. **Asymptotic consistency (`𝓝[≠] 0`)**:
- `centeredDiff1D_sub_deriv_isBigO` ($\mathcal{O}(h^2)$),
- `padeCompactOp_sub_centeredDiff1D_isBigO` ($\mathcal{O}(h^4)$),
- `compactSecondDeriv_sub_iteratedDeriv2_isBigO` ($\mathcal{O}(h^4)$),
- `oneSidedFirstDeriv3_sub_deriv_isBigO` ($\mathcal{O}(h^3)$),
- `oneSidedSecondDeriv3_sub_iteratedDeriv2_isBigO` ($\mathcal{O}(h^3)$).

**Main declarations**

- `NumericalAnalysis.abs_centeredDiff1D_sub_deriv_le`, `NumericalAnalysis.abs_padeCompactOp_sub_centeredDiff1D_le_of_isOpen`, `NumericalAnalysis.abs_padeCompactOp_sub_centeredDiff1D_le`, `NumericalAnalysis.abs_compactSecondDeriv_sub_iteratedDeriv2_le_of_isOpen`, `NumericalAnalysis.abs_compactSecondDeriv_sub_iteratedDeriv2_le`, `NumericalAnalysis.abs_compactMixedDeriv_sub_mixedPartial_le_of_isOpen`, `NumericalAnalysis.abs_compactMixedDeriv_sub_mixedPartial_le`.
- `NumericalAnalysis.centeredDiff1D_sub_deriv_isBigO`, `NumericalAnalysis.padeCompactOp_sub_centeredDiff1D_isBigO`, `NumericalAnalysis.compactSecondDeriv_sub_iteratedDeriv2_isBigO`, `NumericalAnalysis.oneSidedFirstDeriv3_sub_deriv_isBigO`, `NumericalAnalysis.oneSidedSecondDeriv3_sub_iteratedDeriv2_isBigO`.

**Literature-linked results**

- *theorem, exact match* — Explicit fifth- and sixth-derivative Peano-Cauchy truncation error constants and punctured-zero IsBigO consistency for 1D/2D fourth-order Pade compact stencils and third-order one-sided closures. (12 declarations; Lele 1992; LeVeque 2007)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Trefethen 2013](https://openalex.org/W253307310), *Approximation Theory and Approximation Practice*; [Lele 1992](https://doi.org/10.1016/0021-9991(92)90324-r), *Compact finite difference schemes with spectral-like resolution*


