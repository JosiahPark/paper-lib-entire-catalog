# Scattered Data

Area `PaperLib.NumericalAnalysis.ScatteredData` of DeepMind's PaperLib: 15 modules, 424 public theorems, 51 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BoxReproduction` | 45 | Box Fill Distance, Madych–Nelson Norming Bounds, and Box Local Polynomial Reproduction |
| `C2KernelFeatures` | 11 | $C^2$ Kernel Feature Maps and Matérn-$C^2$ Global Lipschitz Bounds |
| `DerivativeErrorBound` | 22 | Derivative Polynomial Reproduction and Smooth-Kernel Native-Space Error Bounds |
| `GaussianStability` | 15 | Stability and Minimum-Eigenvalue Bounds for Gaussian Kernel Matrices |
| `KernelLOOCV` | 40 | Inverse Multiquadric Kernels, Fekete Cardinal Lagrange Bounds, and Rippa's LOOCV Identity |
| `LocalReproduction` | 31 | Norming Sets, Interior Cone Domains, and Local Polynomial Reproduction |
| `MadychNelson` | 6 | Subcube Polynomial Norming on Symmetric Hypercubes |
| `MaternC4Kernel` | 18 | Matérn-$C^4$ Kernel: Subordination, Strict Positive Definiteness, and Regularity |
| `MaternKernel` | 69 | Strict Positive Definiteness, Matérn Kernels, and Native-Space Collocation Interpolation |
| `MicchelliNonsingular` | 49 | Micchelli's Multiquadric Nonsingularity Theorem |
| `PowerFunctionBound` | 32 | Multi-Index Convex Taylor Remainder and Native-Space Power-Function Bounds |
| `RadialLaplacian` | 18 | Regularity, Exact Laplacian Formulas, Analyticity, and Decay of Radial Profiles |
| `RadialPolynomialWindow` | 8 | Radial Polynomial Frequency Windows, Iterated Laplacians, and Separated-Set Packing Sums |
| `ScaleMixture` | 34 | Gaussian Scale-Mixture Strict Positivity, Regularity, Asymptotics, and Radial Laplacians |
| `TrigBernstein` | 26 | Chebyshev Extremal Growth and Trigonometric Bernstein Inequalities |

### Box Fill Distance, Madych–Nelson Norming Bounds, and Box Local Polynomial Reproduction

`PaperLib.NumericalAnalysis.ScatteredData.BoxReproduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/ScatteredData/BoxReproduction.lean) · 45 public theorems · 4 definitions · 1,160 lines

Flags: 1 formalization caveat

This module develops axis-aligned hypercube geometry, the box fill distance, the Madych–Nelson multivariate polynomial subcube norming bound, its elementary base cases and sharpness counterexamples, and global and local polynomial reproduction on hypercubes in `EuclideanSpace ℝ (Fin d)`:

1. **Axis-aligned hypercubes, uniform subcubes, and box fill distance (`Metric`)**: closed axis-aligned hypercubes `Metric.euclideanBox`, closedness, boundedness, compactness, convexity, nonempty interior, uniform subcube partitions `Metric.euclideanSubcube`, the box fill distance `Metric.boxFillDistance`, monotonicity, boundedness, positive homogeneous scaling, and the subcube-occupancy theorem `Metric.nonempty_inter_euclideanSubcube_of_boxFillDistance_le`.
2. **Madych–Nelson dimensional sequence and polynomial subcube norming bound (`RadialBasis`)**: the dimensional recurrence sequence `RadialBasis.madychGamma`, the Madych–Nelson subcube polynomial norming bound `RadialBasis.madych_nelson_box_poly_bound`, direct elementary proofs for degree `0` in arbitrary dimension (`RadialBasis.madych_nelson_box_poly_bound_degree_zero`) and univariate degree `1` (`RadialBasis.madych_nelson_box_poly_bound_dim_one_degree_one`), and the empty-subcube sharpness counterexample (`RadialBasis.exists_not_madych_nelson_box_poly_bound_of_empty_subcube`).
3. **Box norming sets and global and local polynomial reproduction (`RadialBasis`)**: the discrete norming-family property `RadialBasis.isNormingOn_euclideanPolySubspace_of_boxFillDistance_le`, injectivity of the nodal sampling operator `RadialBasis.eq_of_eqOn_range_of_boxFillDistance_le`, global box polynomial reproduction `RadialBasis.exists_globalBoxPolyReproduction_of_boxFillDistance_le`, and local hypercube polynomial reproduction `RadialBasis.exists_localBoxPolyReproduction_of_boxFillDistance_le`.

**Main declarations**

- `Metric.euclideanBox`, `Metric.euclideanBox_def`, `Metric.mem_euclideanBox_iff`, `Metric.self_mem_euclideanBox`, `Metric.euclideanBox_zero_one_eq`, `Metric.isClosed_euclideanBox`, `Metric.isBounded_euclideanBox`, `Metric.isCompact_euclideanBox`, `Metric.convex_euclideanBox`, `Metric.nonempty_euclideanBox`, `Metric.nonempty_interior_euclideanBox`, `Metric.abs_sub_apply_le_of_mem_euclideanBox`, `Metric.norm_sub_le_of_mem_euclideanBox`.
- `Metric.euclideanSubcube`, `Metric.euclideanSubcube_def`, `Metric.mem_euclideanSubcube_iff`, `Metric.euclideanSubcube_eq_euclideanBox`, `Metric.euclideanSubcube_subset_euclideanBox`, `Metric.isCompact_euclideanSubcube`, `Metric.convex_euclideanSubcube`, `Metric.nonempty_euclideanSubcube`, `Metric.iUnion_euclideanSubcube_eq_euclideanBox`.
- `Metric.boxFillDistance`, `Metric.boxFillDistance_def`, `Metric.boxFillDistance_nonneg`, `Metric.bddAbove_boxFillDistance_set_of_subset_euclideanBox`, `Metric.boxFillDistance_le_of_subset_euclideanBox`, `Metric.le_boxFillDistance_of_subset_of_disjoint`, `Metric.boxFillDistance_mono_right`, `Metric.boxFillDistance_anti_left`, `Metric.boxFillDistance_smul`, `Metric.nonempty_inter_euclideanSubcube_of_boxFillDistance_le`, `Metric.nonempty_inter_euclideanSubcube_range_of_boxFillDistance_le`.
- `RadialBasis.madychGamma`, `RadialBasis.madychGamma_zero`, `RadialBasis.madychGamma_one`, `RadialBasis.madychGamma_succ`, `RadialBasis.madychGamma_eq_of_pos`, `RadialBasis.two_le_madychGamma`, `RadialBasis.madychGamma_pos`.
- `RadialBasis.madych_nelson_box_poly_bound`, `RadialBasis.madych_nelson_box_poly_bound_degree_zero`, `RadialBasis.madych_nelson_box_poly_bound_dim_one_degree_one`, `RadialBasis.exists_not_madych_nelson_box_poly_bound_of_empty_subcube`.
- `RadialBasis.isNormingOn_euclideanPolySubspace_of_boxFillDistance_le`, `RadialBasis.eq_of_eqOn_range_of_boxFillDistance_le`, `RadialBasis.exists_globalBoxPolyReproduction_of_boxFillDistance_le`, `RadialBasis.exists_localBoxPolyReproduction_of_boxFillDistance_le`.

**Literature-linked results**

- *theorem, exact match* — Axis-aligned hypercubes, uniform subcube partitions, box fill distance, Madych–Nelson multivariate polynomial subcube norming bound, and global/local polynomial reproduction on hypercubes. (45 declarations; Madych & Nelson 1992; Wendland 2004)

**Sources**: [Wendland 2004](https://doi.org/10.1017/cbo9780511617539), *Scattered Data Approximation*; [Fasshauer 2007](https://doi.org/10.1142/6437), *Meshfree Approximation Methods with Matlab*; [Madych & Nelson 1992](https://doi.org/10.1016/0021-9045(92)90058-v), *Bounds on multivariate polynomials and exponential error estimates for multiquadric interpolation*


### $C^2$ Kernel Feature Maps and Matérn-$C^2$ Global Lipschitz Bounds

`PaperLib.NumericalAnalysis.ScatteredData.C2KernelFeatures` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/ScatteredData/C2KernelFeatures.lean) · 11 public theorems · 0 definitions · 552 lines

Second-order Taylor remainder estimates on convex subsets of real normed spaces, local Lipschitz regularity of reproducing-kernel feature maps and kernels for general $C^2$ scalar kernels on compact sets in proper normed spaces, and sharp global quantitative Lipschitz bounds for the Matérn-$C^2$ ($\nu = 3/2$) kernel and its native-space functions on arbitrary real seminormed additive groups.

**Main declarations**

- `ContDiffOn.norm_taylorRemainder_two_le_of_convex`: second-order Taylor remainder bound $\|G(y) - G(x) - DG(x)(y - x)\| \le \frac{1}{2} D \|y - x\|^2$ on a convex set $S \subseteq V$.
- `RKHS.abs_sub_le_norm_kerFun_sub_mul_norm`: reproducing Lipschitz transfer $|f(x) - f(y)| \le \|k_x - k_y\|_{\mathcal{H}} \|f\|_{\mathcal{H}}$.
- `RKHS.exists_norm_kerFun_le_of_isCompact`: uniform feature norm bound on a compact set for a continuous kernel.
- `RKHS.exists_norm_kerFun_sub_le_of_isCompact`, `RKHS.exists_lipschitzOn_kernel_of_isCompact`: Lipschitz continuity of the feature map $x \mapsto k_x$ and kernel sections on a compact subset of an open $C^2$ locus in a proper real normed space.
- `RadialBasis.one_sub_maternC2Profile_le`, `RadialBasis.one_sub_maternC2Kernel_le`, `RadialBasis.norm_kerFun_maternC2Kernel`, `RadialBasis.norm_kerFun_sub_maternC2Kernel_le`, `RadialBasis.abs_maternC2Kernel_sub_le`, `RadialBasis.abs_sub_le_maternC2Kernel`: global quadratic diagonal expansion bound, unit feature norm, and $c$-Lipschitz regularity of the Matérn-$C^2$ kernel, feature map, and native-space functions.

**Literature-linked results**

- *theorem, exact match* — Second-order convex Taylor remainder bounds, local Lipschitz regularity of C² reproducing-kernel feature maps on compact sets, and sharp global Lipschitz bounds for the Matérn-C² (ν = 3/2) kernel and its native space. (11 declarations; Wendland 2004; Fasshauer 2007)

**Sources**: [Wendland 2004](https://doi.org/10.1017/cbo9780511617539), *Scattered Data Approximation*; [Fasshauer 2007](https://doi.org/10.1142/6437), *Meshfree Approximation Methods with Matlab*


### Derivative Polynomial Reproduction and Smooth-Kernel Native-Space Error Bounds

`PaperLib.NumericalAnalysis.ScatteredData.DerivativeErrorBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/ScatteredData/DerivativeErrorBound.lean) · 22 public theorems · 0 definitions · 1,415 lines

Local multivariate polynomial reproduction of differential functionals, higher-order Fréchet regularity of Hilbert and Kolmogorov feature maps, minimum-norm smooth extensions from restricted reproducing kernel Hilbert spaces, and native-space partial-derivative interpolation error bounds:

1. **Hahn–Banach linear-functional reproduction and local polynomial derivative reproduction (`Submodule`, `RadialBasis`)**: reproduction of bounded linear functionals on norming sets (`Submodule.exists_linearFunctional_weights_of_isNormingOn`), directional and multi-index derivative invariance of `RadialBasis.euclideanPolySubspace`, iterated Markov inequalities on Euclidean reference cones, uniform $O(h^{-|\beta|})$ local polynomial derivative reproduction on bounded interior-cone domains, and exact derivative matching of `RadialBasis.taylorPolyWithin`.
2. **Smoothness of Hilbert feature maps and restricted RKHS extensions (`RKHS`, `Matrix.PosSemidef`)**: $C^m$ regularity of Hilbert feature maps with $C^{2m}$ Gram kernels (`RKHS.contDiff_hilbertFeature_of_inner_contDiff`), Kolmogorov feature regularity (`Matrix.PosSemidef.contDiff_kolmogorovFeature`), reproducing derivative formulas $D^\alpha f(w) = \langle f, D^\alpha \Phi_K(w) \rangle$, and global $C^m(\mathbb{R}^d)$ minimum-norm extension from compact subsets (`RKHS.exists_smooth_extension_of_restrict_kernel`).
3. **Smooth-kernel native-space derivative interpolation error bounds (`RKHS`)**: simultaneous $O(h_{X, \Psi}^{p + 1 - |\beta|})$ and $O(h_{X, \Psi}^{p + 1 - |\beta| - d / 2})$ fill-distance error bounds for within-domain partial derivatives $D_\Psi^\beta (s - v)$ ($0 \le |\beta| \le p + 1$) on compact convex domains with nonempty interior, first-order Fréchet gradient bounds, Gaussian kernel specialization, and a concrete non-vacuity witness on $[0, 1]^d$.

**Main declarations**

- `Submodule.exists_linearFunctional_weights_of_isNormingOn`
- `RadialBasis.fderiv_apply_mem_euclideanPolySubspace_sub_one`, `RadialBasis.fderiv_apply_mem_euclideanPolySubspace`, `RadialBasis.coordinateDeriv_mem_euclideanPolySubspace`, `RadialBasis.multiDerivWithin_univ_mem_euclideanPolySubspace`, `RadialBasis.exists_multiDerivWithin_le_supNormOn_referenceCone`, `RadialBasis.exists_localPolyDerivReproduction_uniform_of_interiorCone`, `RadialBasis.exists_localPolyDerivReproduction_of_interiorCone`
- `RadialBasis.taylorPolyWithin_eq_univ`, `RadialBasis.iteratedFDeriv_taylorPolyWithin_self`, `RadialBasis.multiDerivWithin_taylorPolyWithin_self`, `RadialBasis.multiDerivWithin_univ_taylorPolyWithin_self`
- `RKHS.contDiff_hilbertFeature_of_inner_contDiff`, `Matrix.PosSemidef.contDiff_kolmogorovFeature`, `Matrix.PosSemidef.contDiff_rkhs_apply`, `Matrix.PosSemidef.coordinateDeriv_rkhs_eq_inner`, `Matrix.PosSemidef.multiDerivWithin_univ_rkhs_eq_inner`, `RKHS.exists_smooth_extension_of_restrict_kernel`
- `RKHS.exists_multiDerivWithin_sub_le_fillDistance`, `RKHS.exists_fderivWithin_norm_sub_le_fillDistance`, `RKHS.exists_multiDerivWithin_sub_le_fillDistance_gaussian`, `RKHS.exists_multiDerivWithin_sub_le_fillDistance_gaussian_Icc_pi`

**Literature-linked results**

- *theorem, exact match* — Hahn–Banach linear-functional reproduction on norming sets, local polynomial derivative reproduction, higher-order Fréchet smoothness of feature maps, minimum-norm extensions, and native-space partial-derivative error bounds. (22 declarations; Wendland 2004; Wu & Schaback 1993; Schaback 1995)

**Sources**: [Wendland 2004](https://doi.org/10.1017/cbo9780511617539), *Scattered Data Approximation*; [Fasshauer 2007](https://doi.org/10.1142/6437), *Meshfree Approximation Methods with Matlab*; [Wu & Schaback 1993](https://doi.org/10.1093/imanum/13.1.13), *Local error estimates for radial basis function interpolation of scattered data*; [Schaback 1995](https://doi.org/10.1007/bf02432002), *Error estimates and condition numbers for radial basis function interpolation*


### Stability and Minimum-Eigenvalue Bounds for Gaussian Kernel Matrices

`PaperLib.NumericalAnalysis.ScatteredData.GaussianStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/ScatteredData/GaussianStability.lean) · 15 public theorems · 3 definitions · 1,228 lines

This module proves Wendland's separation-distance minimum-eigenvalue lower bound for Gaussian radial-basis-function Gram matrices $G_\beta(X) = [\exp(-\beta \|x_i - x_j\|^2)]_{i,j \in \iota}$ on $\mathbb{R}^D$ under standard Lean axioms, together with single-node specialization and sharpness witnesses for node separation and shape-parameter positivity:

1. **Gaussian Gram matrices (`RadialBasis`)**: `RadialBasis.gaussianGramMatrix` with `_def` and `@[simp, grind =]` `_apply` lemmas, symmetry (`RadialBasis.isHermitian_gaussianGramMatrix`), positive semidefiniteness for $\beta \ge 0$ (`RadialBasis.posSemidef_gaussianGramMatrix`), strict positive definiteness (`RadialBasis.posDef_gaussianGramMatrix`), and strict positivity of the minimum eigenvalue (`RadialBasis.minEigenvalue_gaussianGramMatrix_pos`) for $\beta > 0$ and injective nodes.
2. **Wendland stability constants (`RadialBasis`)**: dimensional constants `RadialBasis.wendlandGaussianM` and `RadialBasis.wendlandGaussianC` together with `_def` unfolding formulas and strict positivity lemmas.
3. **Wendland minimum-eigenvalue theorem (`RadialBasis`)**: complete proof under standard Lean axioms of `RadialBasis.wendland_gaussian_quadratic_lower_bound` and `RadialBasis.wendland_gaussian_minEigenvalue_bound` (Wendland 2004, Theorem 12.3 & Corollary 12.4), combining the Gaussian Fourier representation with the compactly supported radial polynomial frequency window from `PaperLib.NumericalAnalysis.ScatteredData.RadialPolynomialWindow`.
4. **Single-node specialization and sharpness witnesses (`RadialBasis`)**: single-node specialization `RadialBasis.wendland_gaussian_minEigenvalue_bound_of_unique` for all $D \ge 1$ and $\delta, \beta > 0$, together with counterexamples for colliding nodes (`RadialBasis.exists_not_wendland_bound_of_not_separated`) and nonpositive shape parameters (`RadialBasis.exists_not_posDef_gaussianGramMatrix_of_nonpos`).

**Main declarations**

- `RadialBasis.gaussianGramMatrix`, `RadialBasis.gaussianGramMatrix_def`, `RadialBasis.gaussianGramMatrix_apply`, `RadialBasis.isHermitian_gaussianGramMatrix`, `RadialBasis.posSemidef_gaussianGramMatrix`, `RadialBasis.posDef_gaussianGramMatrix`, `RadialBasis.minEigenvalue_gaussianGramMatrix_pos`.
- `RadialBasis.wendlandGaussianM`, `RadialBasis.wendlandGaussianM_def`, `RadialBasis.wendlandGaussianM_pos`, `RadialBasis.wendlandGaussianC`, `RadialBasis.wendlandGaussianC_def`, `RadialBasis.wendlandGaussianC_pos`.
- `RadialBasis.wendland_gaussian_quadratic_lower_bound`, `RadialBasis.wendland_gaussian_minEigenvalue_bound`.
- `RadialBasis.wendland_gaussian_minEigenvalue_bound_of_unique`, `RadialBasis.exists_not_wendland_bound_of_not_separated`, `RadialBasis.exists_not_posDef_gaussianGramMatrix_of_nonpos`.

**Literature-linked results**

- *theorem, exact match* — Wendland's separation-distance minimum-eigenvalue lower bound for Gaussian radial-basis-function Gram matrices, single-node specialization, and separation/positivity sharpness witnesses. (15 declarations; Wendland 2004; Schaback 1995)

**Sources**: [Wendland 2004](https://doi.org/10.1017/cbo9780511617539), *Scattered Data Approximation*; [Buhmann 2003](https://openalex.org/W1597405158), *Radial Basis Functions: Theory and Implementations*; [Fasshauer 2007](https://doi.org/10.1142/6437), *Meshfree Approximation Methods with Matlab*; [Schaback 1995](https://doi.org/10.1007/bf02432002), *Error estimates and condition numbers for radial basis function interpolation*


### Inverse Multiquadric Kernels, Fekete Cardinal Lagrange Bounds, and Rippa's LOOCV Identity

`PaperLib.NumericalAnalysis.ScatteredData.KernelLOOCV` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/ScatteredData/KernelLOOCV.lean) · 40 public theorems · 4 definitions · 914 lines

This module develops three reusable components of scattered-data kernel interpolation theory on top of `PaperLib.NumericalAnalysis.ScatteredData.MaternKernel` and `PaperLib.NumericalAnalysis.Approximation.Multiquadric`:

1. **Inverse Multiquadric (IMQ) kernel strict positive definiteness and $C^\infty$ smoothness (`MeasureTheory`, `RadialBasis`)**: `RadialBasis.inverseMultiquadricKernel`, the Gaussian scale-mixture identity `MeasureTheory.inverseMultiquadric_eq_integral`, unconditional strict positive definiteness (`RadialBasis.isStrictlyPosDefKernel_inverseMultiquadricKernel`) and positive semidefiniteness for $c \ne 0$, scaled IMQ strict positive definiteness for $\varepsilon \ne 0$ (`RadialBasis.isStrictlyPosDefKernel_inverseMultiquadric_scaled`), and global $C^n$ smoothness for every $n : \mathrm{WithTop}\;\mathbb{N}^\infty$ (`RadialBasis.contDiff_inverseMultiquadric_norm`, `RadialBasis.contDiff_uncurry_inverseMultiquadricKernel`).
2. **Cardinal Lagrange basis and RKHS Fekete bound (`RKHS`)**: `RKHS.cardinalLagrange`, Cramer's rule formula (`RKHS.cardinalLagrange_apply_eq_det_updateCol_div`), cardinal expansion of the native-space interpolant, Schur-complement determinant and power-function factorizations, the RKHS Fekete inequality `RKHS.sq_cardinalLagrange_le_det_update_div` (without requiring positivity of the updated collocation matrix), and the Fekete Lebesgue-function bound `RKHS.sum_abs_cardinalLagrange_le_card_of_isMaxDet`.
3. **Rippa's Leave-One-Out Cross-Validation (LOOCV) identity and witnesses (`RKHS`, `RadialBasis`)**: `RKHS.loocvResidual`, diagonal positivity of $K_X^{-1}$, Rippa's algebraic identities `RKHS.loocvResidual_mul_inv_diag_eq_interpCoeffs`, `RKHS.loocvResidual_eq_interpCoeffs_div_inv_diag`, and `RKHS.loocvResidual_eq_interpCoeffs_mul_powerFunction_sq`, the error vector `RKHS.loocvErrorVec` with $\ell^\infty$ and $\ell^2$ norm identities, and explicit non-vacuity and sharpness witnesses on $\mathbb{R}$.

**Main declarations**

- `RadialBasis.inverseMultiquadricKernel`, `RadialBasis.inverseMultiquadricKernel_def`, `RadialBasis.inverseMultiquadricKernel_symm`, `RadialBasis.inverseMultiquadricKernel_neg_param`, `RadialBasis.inverseMultiquadricKernel_self`, `RadialBasis.inverseMultiquadricKernel_eq_unnormalizedMultiquadricKernel`
- `MeasureTheory.inverseMultiquadric_eq_integral`, `RadialBasis.isStrictlyPosDefKernel_inverseMultiquadricKernel`, `RadialBasis.posSemidef_inverseMultiquadricKernel`, `RadialBasis.isStrictlyPosDefKernel_inverseMultiquadric_scaled`, `RadialBasis.contDiff_inverseMultiquadric_norm`, `RadialBasis.contDiff_uncurry_inverseMultiquadricKernel`
- `RKHS.cardinalLagrange`, `RKHS.cardinalLagrange_def`, `RKHS.cardinalLagrange_mem_nodalSubspace`, `RKHS.cardinalLagrange_apply_eq`, `RKHS.cardinalLagrange_apply_node`, `RKHS.cardinalLagrange_apply_eq_det_updateCol_div`, `RKHS.kernelInterpolant_eq_sum_smul_cardinalLagrange`, `RKHS.kernelInterpolant_apply_eq_sum_cardinalLagrange`, `RKHS.sq_cardinalLagrange_le_det_update_div`, `RKHS.abs_cardinalLagrange_le_one_of_isMaxDet`, `RKHS.sum_abs_cardinalLagrange_le_card_of_isMaxDet`
- `RKHS.loocvResidual`, `RKHS.loocvResidual_def`, `RKHS.inv_collocationMatrix_diag_pos`, `RKHS.loocvResidual_mul_inv_diag_eq_interpCoeffs`, `RKHS.loocvResidual_eq_interpCoeffs_div_inv_diag`, `RKHS.loocvResidual_eq_interpCoeffs_mul_powerFunction_sq`, `RKHS.loocvErrorVec`, `RKHS.loocvErrorVec_apply`, `RKHS.norm_loocvErrorVec_eq`, `RKHS.norm_toLp_loocvErrorVec_eq`
- `RadialBasis.posDef_inverseMultiquadricKernel_finTwo`, `RadialBasis.not_posDef_and_det_eq_zero_inverseMultiquadricKernel_coincident`, `RKHS.loocvResidual_gaussian_finTwo_witness`, `RKHS.cardinalLagrange_vs_update_gaussian_finTwo_witness`

**Literature-linked results**

- *theorem, exact match* — Rippa's (1999) exact leave-one-out cross-validation (LOOCV) residual identity e_k = α_k / (A⁻¹)_{kk} for kernel interpolation. (10 declarations; Rippa 1999; Fasshauer 2007)
- *theorem, exact match* — Inverse multiquadric (IMQ) kernel Gaussian scale-mixture representation, unconditional strict positive definiteness, and C^∞ smoothness. (15 declarations; Micchelli 1986; Schoenberg 1938; Wendland 2004)
- *theorem, exact match* — Cardinal Lagrange basis functions, determinant ratio identity, power-function diagonal formula, and Fekete maximum-determinant Lebesgue constant bounds. (15 declarations; Wendland 2004; Fasshauer 2007)

**Sources**: [Wendland 2004](https://doi.org/10.1017/cbo9780511617539), *Scattered Data Approximation*; [Fasshauer 2007](https://doi.org/10.1142/6437), *Meshfree Approximation Methods with Matlab*; [Rippa 1999](https://doi.org/10.1023/a:1018975909870), *An algorithm for selecting a good value for the parameter c in radial basis function interpolation*; [Micchelli 1986](https://doi.org/10.1007/bf01893414), *Interpolation of scattered data: Distance matrices and conditionally positive definite functions*; [Schoenberg 1938](https://doi.org/10.2307/1968466), *Metric Spaces and Completely Monotone Functions*


### Norming Sets, Interior Cone Domains, and Local Polynomial Reproduction

`PaperLib.NumericalAnalysis.ScatteredData.LocalReproduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/ScatteredData/LocalReproduction.lean) · 31 public theorems · 4 definitions · 967 lines

This module develops the functional-analytic and geometric foundations of local multivariate polynomial reproduction on scattered data sets in Euclidean domains:

1. **Hahn–Banach norming-set reproduction (`Submodule`)**: the discrete norming-family predicate `Submodule.IsNormingOn` bounding `Shepard.supNormOn K p` by `c * sSup (range fun j ↦ |p (x j)|)` and the Hahn–Banach duality theorem `Submodule.exists_reproducing_weights_of_isNormingOn` producing reproducing weights `u : ι → ℝ` with `∑ j, u j * p (x j) = p z` and `∑ j, |u j| ≤ c`.
2. **Euclidean cones and interior-cone domains (`Metric`, `Convex`, `ContinuousLinearEquiv`)**: closed Euclidean cones `Metric.euclideanCone`, compactness, convexity, inscribed balls and nonempty interior, Householder orthogonal similarity `Metric.coneAxisIsometry` to the standard reference cone, the interior cone condition `Metric.HasInteriorConeCondition`, automatic satisfaction on bounded convex domains with nonempty interior and on the unit hypercube `[0, 1]^d`, preservation under invertible continuous linear maps, failure on nonempty finite sets, and automatic positivity of the fill distance for finite node sets.
3. **Local polynomial reproduction (`RadialBasis`)**: Markov-type reference cone polynomial gradient bounds via the analytic identity principle and uniform local polynomial reproduction on bounded interior-cone domains at fill-distance scale with `ℓ¹` weight bound `2` and active support inside `Metric.ball z (C₂ * Metric.fillDistance (Set.range x) Ω)`.

**Main declarations**

- `Submodule.IsNormingOn`, `Submodule.isNormingOn_def`, `Submodule.isNormingOn_iff`, `Submodule.exists_reproducing_weights_of_isNormingOn`: discrete norming sets and Hahn–Banach reproducing weights.
- `Metric.euclideanCone`, `Metric.mem_euclideanCone_iff`, `Metric.self_mem_euclideanCone`, `Metric.euclideanCone_mono_radius`, `Metric.isCompact_euclideanCone`, `Metric.convex_euclideanCone`, `Metric.closedBall_subset_euclideanCone`, `Metric.nonempty_interior_euclideanCone`: closed Euclidean cones and interior geometry.
- `Metric.coneAxisIsometry`, `Metric.coneAxisIsometry_single`, `Metric.image_euclideanCone_linearIsometryEquiv`, `Metric.image_euclideanCone_coneAxisIsometry`: Householder orthogonal cone equivalence.
- `Metric.HasInteriorConeCondition`, `Metric.hasInteriorConeCondition_iff`, `Convex.exists_hasInteriorConeCondition`, `Metric.isCompact_Icc_pi`, `Metric.convex_Icc_pi`, `Metric.nonempty_interior_Icc_pi`, `Metric.exists_hasInteriorConeCondition_Icc_pi`, `ContinuousLinearEquiv.exists_hasInteriorConeCondition_image`, `Metric.not_hasInteriorConeCondition_of_finite`, `Metric.not_hasInteriorConeCondition_pair`, `Metric.fillDistance_pos_of_hasInteriorConeCondition`: interior-cone domain theory and witnesses.
- `RadialBasis.exists_fderiv_norm_le_supNormOn_referenceCone`, `RadialBasis.exists_localPolyReproduction_uniform_of_interiorCone`, `RadialBasis.exists_localPolyReproduction_of_interiorCone`: reference cone polynomial gradient bound and local polynomial reproduction on bounded interior-cone domains.

**Literature-linked results**

- *theorem, exact match* — Discrete norming-set predicate IsNormingOn, Hahn–Banach reproducing-weight existence, Euclidean interior-cone domains, and local multivariate polynomial reproduction. (31 declarations; Wendland 2004; Wu & Schaback 1993)

**Sources**: [Wendland 2004](https://doi.org/10.1017/cbo9780511617539), *Scattered Data Approximation*; Rudin 1991, *Functional Analysis*; [Wu & Schaback 1993](https://doi.org/10.1093/imanum/13.1.13), *Local error estimates for radial basis function interpolation of scattered data*


### Subcube Polynomial Norming on Symmetric Hypercubes

`PaperLib.NumericalAnalysis.ScatteredData.MadychNelson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/ScatteredData/MadychNelson.lean) · 6 public theorems · 3 definitions · 1,340 lines

Explicit polynomial subcube norming bounds on $[-1, 1]^d \subset \mathbb{R}^d$ for scattered point sets intersecting every uniform subcube of side length $2 / q$ (Madych and Nelson 1992):

1. **Coordinate slices & cosine pullbacks**: univariate coordinate slices `RadialBasis.exists_polynomial_coord_slice_of_mem_euclideanPolySubspace`, 1D representation `RadialBasis.exists_polynomial_of_mem_euclideanPolySubspace_one`, and cosine pullbacks `RadialBasis.isTrigPolyDegLe_comp_cos_of_mem_euclideanPolySubspace`.
2. **Univariate subcube norming**: `RadialBasis.supNormOn_symmetricCube_le_of_subcube_one` via Lagrange interpolation ($q \ge 2(\ell + 1)$, constant $12^\ell (\ell + 1)$).
3. **Bivariate & multivariate subcube norming**: damped-polynomial interior confinement on $[-1, 1]^2$ (`RadialBasis.supNormOn_symmetricCube_le_of_subcube_two`, $q \ge 12(\ell + 1)$, constant $60 \cdot 49^\ell$) and $[-1, 1]^d$ for $d \ge 3$ (`RadialBasis.supNormOn_symmetricCube_le_of_subcube_ge_three`, $q \ge 26 d(\ell + 1)$, constant $\frac{5}{2} \cdot 6^{d \ell}$).

**Main declarations**

- `RadialBasis.exists_polynomial_coord_slice_of_mem_euclideanPolySubspace`, `RadialBasis.exists_polynomial_of_mem_euclideanPolySubspace_one`, `RadialBasis.isTrigPolyDegLe_comp_cos_of_mem_euclideanPolySubspace`.
- `RadialBasis.supNormOn_symmetricCube_le_of_subcube_one`, `RadialBasis.supNormOn_symmetricCube_le_of_subcube_two`, `RadialBasis.supNormOn_symmetricCube_le_of_subcube_ge_three`.

**Literature-linked results**

- *theorem, exact match* — Madych–Nelson (1992) subcube polynomial norming bounds on [-1, 1]^d via coordinate slices and trigonometric cosine pullbacks. (6 declarations; Madych & Nelson 1992; Wendland 2004)

**Sources**: [Wendland 2004](https://doi.org/10.1017/cbo9780511617539), *Scattered Data Approximation*; [Borwein & Erdélyi 1995](https://doi.org/10.1007/978-1-4612-0793-1), *Polynomials and Polynomial Inequalities*; [Madych & Nelson 1992](https://doi.org/10.1016/0021-9045(92)90058-v), *Bounds on multivariate polynomials and exponential error estimates for multiquadric interpolation*


### Matérn-$C^4$ Kernel: Subordination, Strict Positive Definiteness, and Regularity

`PaperLib.NumericalAnalysis.ScatteredData.MaternC4Kernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/ScatteredData/MaternC4Kernel.lean) · 18 public theorems · 9 definitions · 1,049 lines

Fourth-moment Cauchy--Schlömilch subordination, unconditional strict positive definiteness, global $C^4$ regularity, and sharp non-$C^5$ witnesses for the Matérn-$C^4$ ($\nu = 5/2$) radial kernel $$K_{C^4, c}(x, z) = \left(1 + c \|x - z\| + \frac{c^2 \|x - z\|^2}{3}\right) \exp(-c \|x - z\|)$$ on arbitrary real inner-product spaces.

**Main declarations**

- `MeasureTheory.integral_Ioi_pow_four_mul_exp_neg_sq_sub_div_sq`, `MeasureTheory.maternC4_scale_mixture_eq_integral`: fourth-moment Cauchy--Schlömilch integral and Gaussian scale-mixture representation of the Matérn-$C^4$ profile.
- `RadialBasis.maternC4Profile`, `RadialBasis.maternC4Kernel`, `RadialBasis.maternC4Kernel_symm`, `RadialBasis.maternC4Kernel_self`, `RadialBasis.continuous_maternC4Kernel`, `RadialBasis.maternC4Kernel_linearIsometry`: basic radial profile and seminormed kernel API.
- `RadialBasis.isStrictlyPosDefKernel_maternC4Kernel`, `RadialBasis.posSemidef_maternC4Kernel`, `RadialBasis.contDiff_maternC4Kernel`: unconditional strict positive definiteness ($c > 0$), positive semidefiniteness ($c \ge 0$), and global $C^4$ regularity on arbitrary real inner-product spaces.
- `RadialBasis.not_contDiff_five_maternC4Kernel_diag`, `RadialBasis.not_contDiff_five_maternC4Kernel`, `RadialBasis.not_posSemidef_maternC4Kernel_of_neg`, `RadialBasis.not_isStrictlyPosDefKernel_maternC4Kernel_zero`: sharpness witnesses for $C^4$ regularity and parameter sign conditions.

**Literature-linked results**

- *theorem, exact match* — Matérn-C⁴ (ν = 5/2) kernel fourth-moment Cauchy–Schlömilch scale-mixture subordination, unconditional strict positive definiteness, global C⁴ regularity, and non-C⁵ witness. (18 declarations; Wendland 2004; Schoenberg 1938; Fasshauer 2007)

**Sources**: [Wendland 2004](https://doi.org/10.1017/cbo9780511617539), *Scattered Data Approximation*; [Fasshauer 2007](https://doi.org/10.1142/6437), *Meshfree Approximation Methods with Matlab*; [Schoenberg 1938](https://doi.org/10.2307/1968466), *Metric Spaces and Completely Monotone Functions*


### Strict Positive Definiteness, Matérn Kernels, and Native-Space Collocation Interpolation

`PaperLib.NumericalAnalysis.ScatteredData.MaternKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/ScatteredData/MaternKernel.lean) · 69 public theorems · 9 definitions · 1,033 lines

Unconditional strict positive definiteness of scalar kernels (`Matrix.IsStrictlyPosDefKernel`), Gaussian, Matérn-$C^0$ ($\nu = 1/2$), and Matérn-$C^2$ ($\nu = 3/2$) radial basis kernels on arbitrary real inner-product spaces, and native-space collocation interpolation and bijective Kolmogorov pullback isometries.

**Main declarations**

- `Matrix.IsStrictlyPosDefKernel`, `Matrix.IsStrictlyPosDefKernel.posDef_of_injective`, `Matrix.isStrictlyPosDefKernel_iff_forall_posDef`, `Matrix.IsStrictlyPosDefKernel.posSemidef`
- `MeasureTheory.integral_Ioi_sq_mul_exp_neg_sq_sub_div_sq`, `MeasureTheory.one_add_mul_rexp_neg_mul_eq_integral`
- `RadialBasis.isStrictlyPosDefKernel_gaussianKernel`, `RadialBasis.maternC0Kernel`, `RadialBasis.maternC2Kernel`, `RadialBasis.isStrictlyPosDefKernel_maternC0Kernel`, `RadialBasis.isStrictlyPosDefKernel_maternC2Kernel`, `RadialBasis.contDiff_maternC2Kernel`
- `RKHS.collocationMatrix`, `RKHS.interpCoeffs`, `RKHS.kernelInterpolant`, `RKHS.kernelInterpolant_eq_starProjection`, `RKHS.powerFunction_eq_norm_sub_kernelInterpolant`, `RKHS.norm_kernelInterpolant_sq`, `RKHS.norm_sub_kernelInterpolant_sq`, `RKHS.powerFunction_pos_of_notMem_range`
- `Matrix.PosSemidef.compEquiv`, `Matrix.PosSemidef.kolmogorovPullbackEquiv`

**Literature-linked results**

- *theorem, exact match* — Unconditional strict positive definiteness of scalar kernels, Gaussian and Matérn-C⁰/C² kernels, collocation matrices, kernel interpolants, and Kolmogorov pullback isometries. (69 declarations; Wendland 2004; Schoenberg 1938; Fasshauer 2007)

**Sources**: [Wendland 2004](https://doi.org/10.1017/cbo9780511617539), *Scattered Data Approximation*; [Fasshauer 2007](https://doi.org/10.1142/6437), *Meshfree Approximation Methods with Matlab*; [Buhmann 2003](https://openalex.org/W1597405158), *Radial Basis Functions: Theory and Implementations*; [Schoenberg 1938](https://doi.org/10.2307/1968466), *Metric Spaces and Completely Monotone Functions*


### Micchelli's Multiquadric Nonsingularity Theorem

`PaperLib.NumericalAnalysis.ScatteredData.MicchelliNonsingular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/ScatteredData/MicchelliNonsingular.lean) · 49 public theorems · 3 definitions · 866 lines

Gaussian scale-mixture subordination for ordinary and inverse multiquadrics, unconditional strict positive definiteness of inverse multiquadric kernels, a codimension-one quadratic-form nonsingularity criterion, and Micchelli's 1986 theorem that the pure unaugmented multiquadric distance matrix $A_{k i} = \sqrt{c^2 + \|x_k - x_i\|^2}$ ($c \ne 0$) is invertible on any finite family of pairwise distinct nodes in a real inner-product space despite failing positive semidefiniteness.

**Main declarations**

- `MeasureTheory.inv_sqrt_pos_eq_integral`, `MeasureTheory.inv_sqrt_add_sq_eq_integral`, `MeasureTheory.integrableOn_Ioi_exp_mul_one_sub_exp_div_sq`, `MeasureTheory.sqrt_add_sub_eq_integral`, `MeasureTheory.sqrt_add_sub_abs_eq_integral`
- `RadialBasis.isStrictlyPosDefKernel_inverseMultiquadric`, `RadialBasis.posDef_inverseMultiquadricMatrix`, `RadialBasis.isUnit_inverseMultiquadricMatrix`, `RadialBasis.isStrictlyPosDefKernel_scaledInvMultiquadric`, `RadialBasis.posDef_scaledInvMultiquadricMatrix`, `RadialBasis.isUnit_scaledInvMultiquadricMatrix`
- `Matrix.eq_zero_of_mulVec_eq_zero_of_neg_on_sum_zero_of_diag_pos`, `Matrix.mulVec_injective_of_neg_on_sum_zero_of_diag_pos`, `Matrix.mulVecLin_injective_of_neg_on_sum_zero_of_diag_pos`, `Matrix.isUnit_of_neg_on_sum_zero_of_diag_pos`, `Matrix.det_ne_zero_of_neg_on_sum_zero_of_diag_pos`
- `RadialBasis.sum_mul_sqrt_add_norm_sq_neg`, `RadialBasis.isStrictlyCPD_neg_multiquadric`, `RadialBasis.not_posSemidef_multiquadric`, `RadialBasis.isUnit_multiquadricNodalMatrix`, `RadialBasis.isUnit_scaledMultiquadricNodalMatrix`, `RadialBasis.multiquadricNodalMatrix`, `RadialBasis.scaledMultiquadricNodalMatrix`, `RadialBasis.multiquadricInterpolant`, `RadialBasis.multiquadricInterpolant_apply_node`, `RadialBasis.existsUnique_multiquadricNodalCoeffs`, `RadialBasis.not_isUnit_multiquadricNodalMatrix_zero_fin_one`, `RadialBasis.not_isUnit_scaledMultiquadricNodalMatrix_zero_fin_two`

**Literature-linked results**

- *theorem, exact match* — Gaussian scale-mixture subordination for ordinary and inverse multiquadrics, codimension-one quadratic-form nonsingularity criterion, and Micchelli's (1986) theorem on invertibility of pure multiquadric distance matrices. (49 declarations; Micchelli 1986; Schoenberg 1938; Wendland 2004)

**Sources**: [Wendland 2004](https://doi.org/10.1017/cbo9780511617539), *Scattered Data Approximation*; [Buhmann 2003](https://openalex.org/W1597405158), *Radial Basis Functions: Theory and Implementations*; [Micchelli 1986](https://doi.org/10.1007/bf01893414), *Interpolation of scattered data: Distance matrices and conditionally positive definite functions*; [Schoenberg 1938](https://doi.org/10.2307/1968466), *Metric Spaces and Completely Monotone Functions*


### Multi-Index Convex Taylor Remainder and Native-Space Power-Function Bounds

`PaperLib.NumericalAnalysis.ScatteredData.PowerFunctionBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/ScatteredData/PowerFunctionBound.lean) · 32 public theorems · 6 definitions · 1,005 lines

Flags: 1 formalization caveat

Multivariate Taylor remainders within convex Euclidean domains and Wendland–Fasshauer fill-distance error bounds for reproducing-kernel power functions and native-space interpolants:

1. **Multi-index derivatives within convex domains (`RadialBasis`)**: `RadialBasis.MultiIndex`, canonical coordinate words `RadialBasis.multiIndexWord`, word multiplicity counting `RadialBasis.wordMultiIndex` up to permutation, within-domain partial derivatives `RadialBasis.multiDerivWithin`, and the local second-argument derivative maximum `RadialBasis.secondArgDerivMax` with nonnegativity, monotonicity, joint continuity, and automatic boundedness on compact convex domains.
2. **Convex-domain Taylor formula with integral remainder (`RadialBasis`)**: permutation symmetry of `iteratedFDerivWithin` on convex sets with nonempty interior, word-order invariance, within-domain Taylor polynomials `RadialBasis.taylorPolyWithin` in `RadialBasis.euclideanPolySubspace`, the integral remainder identity, and the $d^{m/2} / m!$ multi-index remainder bound.
3. **Power-function and native-space fill-distance error bounds (`RKHS`, `Matrix`)**: kernel-uniform open-ball and closed-ball $O(h_{X, \Psi}^{m / 2})$ bounds on `RKHS.powerFunction`, even-order $C^{2\gamma}$ $O(h_{X, \Psi}^\gamma)$ bounds on `RKHS.powerFunction` and native-space interpolation error $|f(y) - s(y)|$, and a Gaussian hypercube non-vacuity witness on $[0, 1]^d$.

**Main declarations**

- `RadialBasis.MultiIndex`, `RadialBasis.instFintypeMultiIndex`, `RadialBasis.instNonemptyMultiIndex`, `RadialBasis.multiIndexWord`, `RadialBasis.card_filter_multiIndexWord_eq`, `RadialBasis.wordMultiIndex`, `RadialBasis.wordMultiIndex_multiIndexWord`, `RadialBasis.exists_perm_word_eq_multiIndexWord_comp`
- `RadialBasis.multiDerivWithin`, `RadialBasis.multiDerivWithin_eq_iteratedFDeriv`, `RadialBasis.multiDerivWithin_eq_coordinateDeriv`, `RadialBasis.secondArgDerivMax`, `RadialBasis.secondArgDerivMax_nonneg`, `RadialBasis.abs_multiDerivWithin_le_secondArgDerivMax`, `RadialBasis.secondArgDerivMax_mono`, `RadialBasis.continuousOn_multiDerivWithin_secondArg`, `RadialBasis.bddAbove_multiDerivWithin_secondArg_of_subset`
- `RadialBasis.iteratedFDerivWithin_perm_eq`, `RadialBasis.iteratedFDerivWithin_single_eq_multiDerivWithin`, `RadialBasis.taylorPolyWithin`, `RadialBasis.taylorPolyWithin_self`, `RadialBasis.taylorPolyWithin_mem_euclideanPolySubspace`, `RadialBasis.sub_taylorPolyWithin_eq_integral`, `RadialBasis.abs_sub_taylorPolyWithin_le`
- `RKHS.exists_powerFunction_le_fillDistance_rpow_uniform`, `RKHS.exists_powerFunction_le_fillDistance_rpow`, `RKHS.exists_powerFunction_le_fillDistance_rpow_closedBall`, `RKHS.exists_abs_sub_le_fillDistance_rpow`, `RKHS.exists_powerFunction_le_fillDistance_pow`, `RKHS.exists_abs_sub_le_fillDistance_pow`, `Matrix.IsStrictlyCPD.posSemidef`, `RadialBasis.posSemidef_gaussianKernel`, `RadialBasis.contDiff_uncurry_gaussianKernel`, `RKHS.exists_powerFunction_le_fillDistance_pow_gaussian_Icc_pi`

**Literature-linked results**

- *theorem, exact match* — Multi-index derivatives and convex Taylor remainders in Euclidean domains, local second-argument derivative maxima, and Wendland–Fasshauer fill-distance error bounds for power functions and native-space interpolants. (32 declarations; Wendland 2004; Fasshauer 2007; Wu & Schaback 1993; Wendland 1998)

**Sources**: [Wendland 2004](https://doi.org/10.1017/cbo9780511617539), *Scattered Data Approximation*; [Fasshauer 2007](https://doi.org/10.1142/6437), *Meshfree Approximation Methods with Matlab*; [Wu & Schaback 1993](https://doi.org/10.1093/imanum/13.1.13), *Local error estimates for radial basis function interpolation of scattered data*; [Wendland 1998](https://doi.org/10.1006/jath.1997.3137), *Error Estimates for Interpolation by Compactly Supported Radial Basis Functions of Minimal Degree*


### Regularity, Exact Laplacian Formulas, Analyticity, and Decay of Radial Profiles

`PaperLib.NumericalAnalysis.ScatteredData.RadialLaplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/ScatteredData/RadialLaplacian.lean) · 18 public theorems · 4 definitions · 766 lines

This module develops the general calculus and Laplacian theory for radial functions `x ↦ φ ‖x‖` and shifted-scaled radial profiles `P ↦ φ (ε * ‖P - A‖)` on real inner product spaces `E`, without finite-dimensionality assumptions wherever they are not required by `Δ`.

**Main declarations**

- `ContDiffOn.derivWithin_eq_zero_of_tendsto_add_div`, `ContDiffOn.tendsto_deriv_div_self_of_contDiffOn`, `ContDiffOn.eq_two_mul_derivWithin_derivWithin_of_tendsto_add_div`: 1D radial-profile derivative and L'Hôpital-type limit identities at the origin `r = 0`.
- `ContDiffOn.contDiff_comp_norm`, `ContDiffOn.contDiff_comp_mul_norm_sub`: global `C^2` regularity of `x ↦ φ ‖x‖` and `P ↦ φ (ε * ‖P - A‖)` on arbitrary real inner product spaces when `derivWithin φ (Ici 0) 0 = 0`.
- `ContDiffOn.laplacian_comp_norm_zero`, `ContDiffOn.laplacian_comp_norm_ne_zero`, `ContDiffOn.laplacian_comp_mul_norm_sub_self`, `ContDiffOn.laplacian_comp_mul_norm_sub_self_of_tendsto_add_div`, `ContDiffOn.laplacian_comp_mul_norm_sub_ne`, `ContDiffOn.laplacian_comp_mul_norm_sub_comm`: exact radial Laplacian formulas (at and off the center) and center-evaluation symmetry on finite-dimensional real inner product spaces.
- `AnalyticAt.sqrt_of_pos`, `AnalyticAt.norm_of_ne_zero`, `AnalyticOnNhd.comp_mul_norm_sub`, `AnalyticOnNhd.laplacian_comp_mul_norm_sub`: off-center real-analyticity of `P ↦ φ (ε * ‖P - A‖)` and its Laplacian on `{A}ᶜ`.
- `ContDiffOn.tendsto_deriv_div_self_atTop_of_tendsto_add_div`, `ContDiffOn.tendsto_comp_mul_norm_sub_cocompact`, `ContDiffOn.tendsto_laplacian_comp_mul_norm_sub_cocompact`: decay at infinity along `Filter.cocompact E`.

**Literature-linked results**

- *theorem, exact match* — Calculus, origin L'Hôpital-type regularity, exact radial Laplacian formulas, analyticity, and cocompact decay for radial profiles x ↦ φ(ε ‖x - A‖) on real inner product spaces. (18 declarations; Wendland 2004; Buhmann 2003)

**Sources**: [Wendland 2004](https://doi.org/10.1017/cbo9780511617539), *Scattered Data Approximation*; [Buhmann 2003](https://openalex.org/W1597405158), *Radial Basis Functions: Theory and Implementations*


### Radial Polynomial Frequency Windows, Iterated Laplacians, and Separated-Set Packing Sums

`PaperLib.NumericalAnalysis.ScatteredData.RadialPolynomialWindow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/ScatteredData/RadialPolynomialWindow.lean) · 8 public theorems · 1 definitions · 1,252 lines

This module develops self-contained analytic estimates for compactly supported radial polynomial windows $(1 - \|u\|^2)_+^{2m}$ on the Euclidean unit ball $\overline{B(0, 1)} \subset \mathbb{R}^d$ together with inverse-power sums over separated scattered point sets:

1. **Univariate radial Laplacian operator (`RadialBasis.radialLaplacianPoly`)**: the polynomial differential operator $\mathcal{L}_d(P) = 2 d P' + 4 X P''$ representing the Euclidean Laplacian of $x \mapsto P(\|x\|^2)$, with linearity, $(1 - X)^2$-divisibility preservation, degree drop, and the exact top-order constant $\mathcal{L}_d^{[2m]}((1 - X)^{2m})$.
2. **Exact unit-ball polynomial integral (`RadialBasis.integral_closedBall_one_sub_norm_sq_pow`)**: explicit evaluation of $\int_{\overline{B(0, 1)}} (1 - \|u\|^2)^k\,\mathrm{d}u$ for all $d \ge 1$ and $k \in \mathbb{N}$ via layer-cake Fubini and elementary one-dimensional integration by parts.
3. **Unit-ball radial Green identity and Fourier cosine decay (`RadialBasis.integral_closedBall_radialLaplacian_mul`, `RadialBasis.abs_integral_closedBall_one_sub_norm_sq_mul_cos_le`)**: coordinatewise Fubini integration by parts on the closed unit ball yields exact iterated Laplacian transfer against smooth test functions and an $O(\|v\|^{-2m})$ upper bound on the Fourier cosine transform of $(1 - \|u\|^2)^{2m}$ without Bessel asymptotics.
4. **Separated-set inverse-power packing bound (`RadialBasis.separated_inv_pow_sum_le`)**: volume ball packing combined with tail integration bounds $\sum_{j \ne i} \|x_j - x_i\|^{-p}$ for any finite $\delta$-separated configuration in $\mathbb{R}^d$ and integer $p > d$.

**Main declarations**

- `RadialBasis.radialLaplacianPoly`, `RadialBasis.radialLaplacianPoly_def`, `RadialBasis.dvd_radialLaplacianPoly`, `RadialBasis.dvd_radialLaplacianPoly_iterate`, `RadialBasis.radialLaplacianPoly_iterate_one_sub_X_pow`.
- `RadialBasis.integral_closedBall_one_sub_norm_sq_pow`.
- `RadialBasis.integral_closedBall_radialLaplacian_mul`, `RadialBasis.abs_integral_closedBall_one_sub_norm_sq_mul_cos_le`.
- `RadialBasis.separated_inv_pow_sum_le`.

**Literature-linked results**

- *theorem, exact match* — Univariate radial Laplacian polynomial operator L_d(P) = 2d P' + 4X P'', Fourier-decay estimates for (1 - ‖u‖²)_+^{2m}, and inverse-power packing sums over separated scattered sets. (8 declarations; Wendland 2004; Wendland 1998; Schaback 1995)

**Sources**: [Wendland 2004](https://doi.org/10.1017/cbo9780511617539), *Scattered Data Approximation*; [Buhmann 2003](https://openalex.org/W1597405158), *Radial Basis Functions: Theory and Implementations*; [Wendland 1998](https://doi.org/10.1006/jath.1997.3137), *Error Estimates for Interpolation by Compactly Supported Radial Basis Functions of Minimal Degree*; [Schaback 1995](https://doi.org/10.1007/bf02432002), *Error estimates and condition numbers for radial basis function interpolation*


### Gaussian Scale-Mixture Strict Positivity, Regularity, Asymptotics, and Radial Laplacians

`PaperLib.NumericalAnalysis.ScatteredData.ScaleMixture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/ScatteredData/ScaleMixture.lean) · 34 public theorems · 0 definitions · 1,025 lines

Domain-agnostic Gaussian scale-mixture strict positive definiteness and analytic, $C^2$, far-field decay, and 2D radial-Laplacian properties for Gaussian, Generalized Inverse Multiquadric (GIMQ), and general Matérn radial basis functions:

1. **General Gaussian scale-mixture criterion (`Matrix`)**: `Matrix.IsStrictlyPosDefKernel.of_gaussianScaleMixture` upgrades any symmetric kernel represented as $\alpha \int_0^\infty w(t) G_{s(t)}(x, z)\,\mathrm{d}t$ with continuous integrable positive weight $w > 0$ and continuous positive scale $s > 0$ on $(0, \infty)$ to a strictly positive-definite kernel on any real inner-product space.
2. **Gaussian profile (`RadialBasis`)**: analyticity on $\mathbb{R}$, $C^2$ regularity, exponential decay at $\infty$, exact 2D radial-Laplacian formula, and its limits at $0^+$ ($-4$) and $+\infty$ ($0$).
3. **Generalized Inverse Multiquadric (`RadialBasis`)**: exact Gamma scale-mixture representation for $\alpha < 0$, unconditional strict positive definiteness of `RadialBasis.unnormalizedMultiquadricKernel`, real analyticity and $C^2$ regularity for $c \ne 0$, decay at $+\infty$ for $\alpha < 0$, exact 2D radial-Laplacian identity, and its limits at $0^+$ and $+\infty$.
4. **General Matérn RBF (`Real`)**: unconditional strict positive definiteness of `Real.maternProfile` and `Real.maternCorrelation` for $\nu > 0$, real analyticity on $(0, \infty)$, global $C^2(\mathbb{R})$ regularity for $\nu > 1$, decay at $+\infty$, and exact 2D radial-Laplacian integral representation with dominated-convergence limits at $0^+$ and $+\infty$.

**Main declarations**

- `Matrix.IsStrictlyPosDefKernel.of_gaussianScaleMixture`
- `RadialBasis.analyticOnNhd_exp_neg_sq`, `RadialBasis.contDiff_exp_neg_sq`, `RadialBasis.tendsto_exp_neg_sq_atTop`, `RadialBasis.radialLaplacian2D_exp_neg_sq`, `RadialBasis.tendsto_radialLaplacian2D_exp_neg_sq_nhdsGT_zero`, `RadialBasis.tendsto_radialLaplacian2D_exp_neg_sq_atTop`
- `RadialBasis.unnormalizedMultiquadric_eq_integral`, `RadialBasis.isStrictlyPosDefKernel_unnormalizedMultiquadricKernel`, `RadialBasis.analyticOnNhd_unnormalizedMultiquadric`, `RadialBasis.contDiff_unnormalizedMultiquadric`, `RadialBasis.tendsto_unnormalizedMultiquadric_atTop`, `RadialBasis.radialLaplacian2D_unnormalizedMultiquadric_eq`, `RadialBasis.tendsto_radialLaplacian2D_unnormalizedMultiquadric_nhdsGT_zero_of_ne_zero`, `RadialBasis.tendsto_radialLaplacian2D_unnormalizedMultiquadric_nhdsGT_zero`, `RadialBasis.tendsto_radialLaplacian2D_unnormalizedMultiquadric_one_nhdsGT_zero`, `RadialBasis.tendsto_radialLaplacian2D_unnormalizedMultiquadric_atTop`
- `Real.isStrictlyPosDefKernel_maternProfile`, `Real.maternCorrelation_eq_maternProfile`, `Real.isStrictlyPosDefKernel_maternCorrelation`, `Real.analyticOnNhd_besselK_Ioi`, `Real.analyticOnNhd_maternProfile_Ioi`, `Real.analyticOnNhd_maternCorrelation_Ioi`, `Real.hasDerivAt_deriv_maternProfile`, `Real.contDiff_maternProfile`, `Real.contDiff_maternCorrelation`, `Real.tendsto_maternProfile_atTop_nhds_zero`, `Real.tendsto_maternCorrelation_atTop`, `Real.radialLaplacian2D_maternProfile_eq_integral`, `Real.tendsto_radialLaplacian2D_maternProfile_nhdsGT_zero`, `Real.tendsto_radialLaplacian2D_maternProfile_atTop`, `Real.tendsto_radialLaplacian2D_maternCorrelation_nhdsGT_zero`, `Real.tendsto_radialLaplacian2D_maternCorrelation_one_nhdsGT_zero`, `Real.tendsto_radialLaplacian2D_maternCorrelation_atTop`

**Literature-linked results**

- *theorem, exact match* — General Gaussian scale-mixture strict positive definiteness criterion and analyticity, C² regularity, far-field decay, and 2D radial Laplacians for Gaussian, GIMQ, and Matérn RBFs. (34 declarations; Schoenberg 1938; Wendland 2004; Fasshauer 2007)

**Sources**: [Wendland 2004](https://doi.org/10.1017/cbo9780511617539), *Scattered Data Approximation*; [Buhmann 2003](https://openalex.org/W1597405158), *Radial Basis Functions: Theory and Implementations*; [Schoenberg 1938](https://doi.org/10.2307/1968466), *Metric Spaces and Completely Monotone Functions*; [Fasshauer 2007](https://doi.org/10.1142/6437), *Meshfree Approximation Methods with Matlab*


### Chebyshev Extremal Growth and Trigonometric Bernstein Inequalities

`PaperLib.NumericalAnalysis.ScatteredData.TrigBernstein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/ScatteredData/TrigBernstein.lean) · 26 public theorems · 1 definitions · 743 lines

This module establishes the univariate polynomial and real trigonometric polynomial approximation inequalities underlying explicit multivariate polynomial norming bounds on axis-aligned hypercubes (Rivlin 1990; Bernstein 1912; Borwein and Erdélyi 1995):

1. **Chebyshev algebraic representation, monotonicity, derivative bound, and extremal growth (`Polynomial.Chebyshev`)**: the radical identity $T_n(x) = \frac{1}{2}((x + \sqrt{x^2 - 1})^n + (x - \sqrt{x^2 - 1})^n)$ on $[1, \infty)$, the bound $T_n(x) \le (2 x)^n$, monotonicity on $[1, \infty)$, the derivative-radical inequality $T_n'(z)\sqrt{z^2 - 1} \le n\,T_n(z)$ for $z > 1$, and the extremal growth inequality $|P(t)| \le T_\ell(|t| / \theta)\,\sup_{|s| \le \theta} |P(s)|$ for $|t| \ge \theta > 0$.
2. **Real trigonometric polynomials, zero counting, cosine comparison, and Bernstein's inequality (`RadialBasis`)**: `RadialBasis.IsTrigPolyDegLe`, algebraic closure, period zero counting, cosine comparison at global maxima, and Bernstein's derivative and Lipschitz inequalities.

**Main declarations**

- `Polynomial.Chebyshev.eval_T_real_eq_half_pow_add_pow`, `Polynomial.Chebyshev.eval_T_real_le_two_mul_pow`, `Polynomial.Chebyshev.monotoneOn_eval_T_real_Ici_one`, `Polynomial.Chebyshev.eval_derivative_T_real_mul_sqrt_le`, `Polynomial.Chebyshev.abs_eval_le_eval_T_real_div`.
- `RadialBasis.IsTrigPolyDegLe`, `RadialBasis.isTrigPolyDegLe_def`, `RadialBasis.isTrigPolyDegLe_iff`, `RadialBasis.IsTrigPolyDegLe.mono`, `RadialBasis.isTrigPolyDegLe_const`, `RadialBasis.isTrigPolyDegLe_cos`, `RadialBasis.isTrigPolyDegLe_sin`, `RadialBasis.IsTrigPolyDegLe.add`, `RadialBasis.IsTrigPolyDegLe.neg`, `RadialBasis.IsTrigPolyDegLe.sub`, `RadialBasis.IsTrigPolyDegLe.const_mul`, `RadialBasis.IsTrigPolyDegLe.comp_add_right`, `RadialBasis.IsTrigPolyDegLe.comp_neg`, `RadialBasis.IsTrigPolyDegLe.mul`, `RadialBasis.IsTrigPolyDegLe.pow`, `RadialBasis.IsTrigPolyDegLe.differentiable`, `RadialBasis.IsTrigPolyDegLe.continuous`, `RadialBasis.isTrigPolyDegLe_deriv`, `RadialBasis.IsTrigPolyDegLe.eq_zero_of_card_zeros_gt`, `RadialBasis.IsTrigPolyDegLe.cos_mul_le_of_eq_max`, `RadialBasis.IsTrigPolyDegLe.abs_deriv_le`, `RadialBasis.IsTrigPolyDegLe.abs_sub_le`.

**Literature-linked results**

- *theorem, exact match* — Chebyshev polynomial radical representation, monotonicity, derivative and extremal growth bounds on [1, ∞), and trigonometric Bernstein derivative/Lipschitz inequalities. (26 declarations; Borwein & Erdélyi 1995; Mason & Handscomb 2002)

**Sources**: [Borwein & Erdélyi 1995](https://doi.org/10.1007/978-1-4612-0793-1), *Polynomials and Polynomial Inequalities*; [Mason & Handscomb 2002](https://doi.org/10.1201/9781420036114), *Chebyshev Polynomials*; [Trefethen 2013](https://openalex.org/W253307310), *Approximation Theory and Approximation Practice*


