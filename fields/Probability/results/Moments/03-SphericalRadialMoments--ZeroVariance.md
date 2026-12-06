# Moments — SphericalRadialMoments – ZeroVariance

Area `PaperLib.Probability.Moments` of DeepMind's PaperLib: 162 modules, 4,473 public theorems, 446 definitions. This file is part 3 of 3 (39 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `SphericalRadialMoments` | 9 | Moments of Uniform Sphere Measures and Radial `‖x‖²` Integration |
| `SquareRootKernel` | 12 | Shifted Square-Root Spectral Kernels and Berg–Durán Moments |
| `SquaredSubgaussianMGF` | 30 | Squared Sub-Gaussian Moment-Generating Function Bounds |
| `StieltjesCarleman` | 15 | Stieltjes Moment Determinacy, Polynomial $L^2$-Density, and Carleman Log-Linear Criteria |
| `StieltjesContinuedFraction` | 9 | Stieltjes Continued-Fraction Moment Theorem |
| `StieltjesDeterminacy` | 4 | Hamburger Determinacy of Continuous-Tail Stieltjes Laws via Resolvent Bounds |
| `StieltjesDeterminacyExt` | 6 | Stieltjes Continued-Fraction Determinacy Criterion |
| `StieltjesMoment` | 35 | Stieltjes Moment Representations and Berg–Durán's Reciprocal Moment Theorem |
| `StieltjesSpectralGap` | 2 | Maximal Spectral Gap under Stieltjes Indeterminacy |
| `StieltjesTransform` | 2 | Poisson Kernel Approximation and Stieltjes Transform Uniqueness |
| `StudentStatistic` | 57 | Student's One-Sample $t$-Statistic and Efron's Self-Normalized Identity |
| `SubExponentialTau` | 82 | Exponential Orlicz Equivalences and $\tau_{\varphi_1}$-Sub-Exponential Norms |
| `SubGaussianMoments` | 28 | Sub-Gaussian $L^p$ Moments, Variance Perturbation Bounds, and Inverse Binomial Moments |
| `SubPhiSpace` | 83 | Kozachenko–Ostrovsky $B(\phi)$ Spaces, Pythagoras Inequality, and Grand Lebesgue Spaces |
| `SubWeibullMoment` | 47 | Moment-Based Sub-Weibull Norm and Parameter |
| `SubWeibullMoments` | 30 | Sub-Weibull Moment Growth, $L^p$ Closures, and Distributional Bridges |
| `SubWeibullMomentsExt` | 7 | Sub-Weibull Polynomial Moments and Exponential Orlicz Quasi-Norms |
| `SubWeibullVector` | 29 | Sub-Weibull Random Vectors and Isotropic Random Vectors |
| `SubexponentialMoments` | 13 | Subexponential ($\psi_1$) Moment Growth, Complex Directional Bounds, and Tail Integrability |
| `SubexponentialTails` | 14 | Log-Subexponential Tails and Super-Polynomial Moment Growth |
| `SubgaussianCovariance` | 39 | Exponential Orlicz $\psi_2$/$\psi_1$ Product Calculus and Covariance-Adaptive Sub-Gaussian Vectors |
| `SubgaussianParam` | 52 | Sub-Gaussian Parameter, Gaussian Quadratic-Exponential Integrals, and Binary Variance Proxies |
| `SubgaussianTail` | 41 | Two-Sided Centered Sub-Gaussian Tails, Moments, MGFs, and Norm Concentration |
| `TrigCharFun` | 44 | Trigonometric–Polynomial Moment Evaluation via Characteristic Function Derivatives |
| `TruncatedFirstMoment` | 39 | Truncated First Moments, Shifted Tail Excess, and Global Measure Determinacy |
| `TruncatedHamburger` | 23 | The Truncated Hamburger Moment Problem and Factorial Hankel Positivity |
| `TruncatedIntervalMoment` | 46 | Truncated Compact-Interval Moment Matrices and Product Measure Extension |
| `TruncatedMomentBody` | 20 | Truncated Compact-Interval Moment Body and Euclidean Moment Denoising |
| `TruncatedPsiNorm` | 49 | Truncated Sub-Gaussian Orlicz Norms |
| `TvCovariance` | 33 | Total-Variation Covariance Bounds, Conditional Independence, and Inhomogeneous Dobrushin Decay |
| `TwoSidedLaplace` | 7 | Open-Interval Moment-Generating and Two-Sided Laplace Uniqueness |
| `UniformCube` | 22 | Centered Uniform Cube Moments and Rank-One Perturbation Expectations |
| `UniformSphere` | 36 | Isometry Invariance, Moments, and Concentration on the Unit Sphere |
| `VarianceSumBounds` | 8 | Bias–Variance Decomposition, Variance Sum Bounds, and Recursive Sample Means |
| `VectorFiltering/CrossMoment` | 50 | Cross-Moment Calculus and Matrix Operators on Vector `L²` Spaces |
| `VectorFiltering/WienerProjection` | 18 | Mutual Orthogonality, Block Gram–Schmidt Orthogonalization, and Optimal Block Wiener Filtering |
| `VysochanskijPetunin` | 7 | The Vysochanskij–Petunin Inequality |
| `WallContinuedFraction` | 3 | Wall's Continued-Fraction Hausdorff Moment Theorem |
| `ZeroVariance` | 4 | Zero-Variance Characterizations and Constancy on Dirac Masses |

### Moments of Uniform Sphere Measures and Radial `‖x‖²` Integration

`PaperLib.Probability.Moments.SphericalRadialMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Moments/SphericalRadialMoments.lean) · 9 public theorems · 1 definitions · 544 lines

Flags: 1 formalization caveat

This module provides the bilinear fourth-order quadratic-form moment identity on the normalized uniform sphere measure `TauCeti.Probability.uniformSphereMeasure`, together with radial `‖x‖²` integration and polar-factorization pushforwards for radially symmetric densities on finite-dimensional real inner product spaces.

**Main definitions**

- `PaperLib.ProbabilityTheory.radialNormSqMeasure`: induced radial squared-norm measure on `ℝ` for a measure on `E` with density `x ↦ ENNReal.ofReal (g (‖x‖²))` against Lebesgue measure.

**Main results**

- `PaperLib.ProbabilityTheory.integral_quadraticForm_mul_uniformSphereMeasure`: bilinear fourth-order moment of two matrix quadratic forms under `uniformSphereMeasure`.
- `PaperLib.ProbabilityTheory.integrable_comp_norm_sq_iff`, `PaperLib.ProbabilityTheory.integral_comp_norm_sq_eq_Ioi`: Lebesgue integrability equivalence and integral change-of-variables formula for functions of `‖x‖²` on a nontrivial finite-dimensional real inner product space.
- `PaperLib.ProbabilityTheory.radialNormSqMeasure_def`, `PaperLib.ProbabilityTheory.map_norm_sq_withDensity`, `PaperLib.ProbabilityTheory.map_sphereDirection_prod_norm_sq_withDensity`, `PaperLib.ProbabilityTheory.hasLaw_sphereDirection_withDensity`, `PaperLib.ProbabilityTheory.hasLaw_norm_sq_withDensity`, `PaperLib.ProbabilityTheory.indepFun_sphereDirection_norm_sq_withDensity`: definitional unfolding, induced law of `‖x‖²`, joint spherical-radial factorization, and independence of direction and squared norm for measures with radial density `x ↦ g (‖x‖²)`.

**Sources**: [Fang, Kotz & Ng 1990](https://doi.org/10.1007/978-1-4899-2937-2), *Symmetric Multivariate and Related Distributions*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Cambanis, Huang & Simons 1981](https://doi.org/10.1016/0047-259x(81)90082-8), *On the theory of elliptically contoured distributions*; [Folland 2001](https://doi.org/10.1080/00029890.2001.11919774), *How to Integrate A Polynomial Over A Sphere*


### Shifted Square-Root Spectral Kernels and Berg–Durán Moments

`PaperLib.Probability.Moments.SquareRootKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Moments/SquareRootKernel.lean) · 12 public theorems · 1 definitions · 767 lines

This module establishes the Gaussian–Laplace kernel integral, the mixed exponential–linear Laplace transform identity, the Hausdorff moment representation for shifted square-root spectral products, and Berg–Durán probability measure realizations on `ℝ≥0`:

1. **Gaussian–Laplace kernel integral**: `MeasureTheory.integrableOn_gaussian_laplace_inv_rpow` and `MeasureTheory.integral_gaussian_laplace_inv_rpow` proving $$\int_0^\infty \exp(-(\alpha t + \beta / t)) \frac{\sqrt{\beta}}{t^{3/2}}\,\mathrm{d}t = \sqrt{\pi} \exp(-2\sqrt{\alpha\beta})$$ for all $\alpha > 0$ and $\beta > 0$ via symmetry $s = \beta / (\alpha t)$ and the Gaussian change of variables $u(t) = \sqrt{\alpha t} - \sqrt{\beta / t}$.
2. **Mixed exponential–linear Laplace integral**: `MeasureTheory.linearMixKernel`, `MeasureTheory.linearMixKernel_nonneg`, `MeasureTheory.continuous_linearMixKernel`, and `MeasureTheory.integral_exp_neg_mul_linearMixKernel_Ioi` evaluating $$\int_0^\infty e^{-w r} r \int_0^1 e^{r(\theta a_1 + (1 - \theta) a_2)}\,\mathrm{d}\theta\, \mathrm{d}r = \frac{1}{(w - a_1)(w - a_2)}$$ for all $a_1, a_2 < w$.
3. **Shifted square-root spectral kernel Hausdorff representation**: `MeasureTheory.exists_representsHausdorffMoment_inv_sqrt_add_sub_mul_sub` representing $$k \mapsto \frac{1}{(\sqrt{k + c} - a_1)(\sqrt{k + c} - a_2)}$$ as a Hausdorff moment sequence on `unitInterval` whenever $c > 0$ and $a_1, a_2 < \sqrt{c}$.
4. **Berg–Durán probability measure corollaries**: `ProbabilityTheory.exists_probMeasure_nnreal_recipFactorialSeq_inv_sqrt_add_sub_mul_sub` and `ProbabilityTheory.exists_probMeasure_nnreal_recipFactorialSeq_const_mul_succ` realizing the corresponding reciprocal-factorial products as power moments of Borel probability measures on `ℝ≥0`.

**Main declarations**

- `MeasureTheory.integrableOn_gaussian_laplace_inv_rpow`, `MeasureTheory.integral_gaussian_laplace_inv_rpow`.
- `MeasureTheory.linearMixKernel`, `MeasureTheory.linearMixKernel_def`, `MeasureTheory.linearMixKernel_zero`, `MeasureTheory.linearMixKernel_self`, `MeasureTheory.linearMixKernel_of_ne`, `MeasureTheory.linearMixKernel_nonneg`, `MeasureTheory.continuous_linearMixKernel`, `MeasureTheory.integral_exp_neg_mul_linearMixKernel_Ioi`.
- `MeasureTheory.exists_representsHausdorffMoment_inv_sqrt_add_sub_mul_sub`.
- `ProbabilityTheory.exists_probMeasure_nnreal_recipFactorialSeq_inv_sqrt_add_sub_mul_sub`, `ProbabilityTheory.exists_probMeasure_nnreal_recipFactorialSeq_const_mul_succ`.

**Sources**: [Schiff 1999](https://doi.org/10.1007/978-0-387-22757-3), *The Laplace Transform*; [Schmüdgen 2017](https://doi.org/10.1007/978-3-319-64546-9), *The Moment Problem*; [Berg & Durán 2004](https://doi.org/10.1007/bf02385478), *A transformation from Hausdorff to Stieltjes moment sequences*; [Berg 1995](https://doi.org/10.1016/0377-0427(95)00099-2), *Indeterminate moment problems and the theory of entire functions*


### Squared Sub-Gaussian Moment-Generating Function Bounds

`PaperLib.Probability.Moments.SquaredSubgaussianMGF` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Moments/SquaredSubgaussianMGF.lean) · 30 public theorems · 0 definitions · 646 lines

Reusable moment-generating function (MGF) and exponential-integrability bounds for squares of sub-Gaussian random variables (`ProbabilityTheory.HasSubgaussianMGF`), covering:

1. **General unnormalized squared sub-Gaussian MGF bounds**: Gaussian decoupling (Tonelli against `gaussianReal 0 1`) establishes `ENNReal` `lintegral`, `Integrable`, Bochner `integral`, `mgf`, and `cgf` bounds for `exp (u * X ^ 2)` whenever `0 ≤ u` and `2 * c * u < 1`, holding uniformly even for `c = 0` or `μ = 0`.
2. **Normalized scale, half-scale Orlicz, and centered sub-gamma bounds**: for `c > 0`, the normalized bound `∫ exp (s * X ^ 2 / (2 * c)) ≤ 1 / √(1 - s)` (`0 ≤ s < 1`), the `s = 1 / 2` Orlicz-type bound `∫ exp (X ^ 2 / (4 * c)) ≤ √2`, and the centered sub-gamma MGF bound `∫ exp (u * (X ^ 2 - c)) ≤ exp (c ^ 2 * u ^ 2 / (1 - 2 * c * u))` (`2 * c * u < 1`) with its quadratic `exp (2 * c ^ 2 * u ^ 2)` regime (`4 * c * u ≤ 1`).
3. **Independent sums of squares**: exponential integrability and product MGF bounds for `∑ i ∈ s, X i ^ 2` and `∑ i ∈ s, (X i ^ 2 - c i)` under `ProbabilityTheory.iIndepFun`, plus constant-proxy specializations.
4. **Concrete examples and sharpness**: exact equality attainment on `(ℝ, gaussianReal 0 1, id)` for `u < 1 / 2`, non-integrability at the boundary `u = 1 / 2`, variance-proxy sharpness `v ≤ c` on `gaussianReal 0 v`, strict separation and `u = 1 / 2` integrability on `TauCeti.Probability.rademacherMeasure`, and universal failure of `exp (u * x ^ 2)` integrability (`u > 0`) under `expMeasure 1`.

**Main declarations**

- `ProbabilityTheory.HasSubgaussianMGF.lintegral_exp_mul_sq_le`, `ProbabilityTheory.HasSubgaussianMGF.integrable_exp_mul_sq_of_nonneg`, `ProbabilityTheory.HasSubgaussianMGF.integrable_exp_mul_sq_of_lt`, `ProbabilityTheory.HasSubgaussianMGF.integral_exp_mul_sq_le_inv_sqrt`, `ProbabilityTheory.HasSubgaussianMGF.mgf_sq_le`, `ProbabilityTheory.HasSubgaussianMGF.cgf_sq_le`.
- `ProbabilityTheory.HasSubgaussianMGF.integrable_exp_sq_div`, `ProbabilityTheory.HasSubgaussianMGF.integral_exp_sq_div_le`, `ProbabilityTheory.HasSubgaussianMGF.integrable_exp_two_mul_sub_one_sq_div`, `ProbabilityTheory.HasSubgaussianMGF.integral_exp_two_mul_sub_one_sq_div_le`, `ProbabilityTheory.HasSubgaussianMGF.integrable_exp_sq_div_four_mul_of_pos`, `ProbabilityTheory.HasSubgaussianMGF.integral_exp_sq_div_four_mul_le_sqrt_two`, `ProbabilityTheory.HasSubgaussianMGF.integrable_exp_mul_sq_sub`, `ProbabilityTheory.HasSubgaussianMGF.integral_exp_mul_sq_sub_le`, `ProbabilityTheory.HasSubgaussianMGF.integral_exp_mul_sq_sub_le_exp_two_mul`.
- `ProbabilityTheory.iIndepFun.integrable_exp_mul_sum_sq`, `ProbabilityTheory.iIndepFun.integral_exp_mul_sum_sq_le`, `ProbabilityTheory.iIndepFun.integral_exp_mul_sum_sq_le_const`, `ProbabilityTheory.iIndepFun.integral_exp_mul_sum_sq_sub_le`, `ProbabilityTheory.iIndepFun.integral_exp_mul_sum_sq_sub_le_const`, `ProbabilityTheory.iIndepFun.measureReal_sum_sq_ge_le`, `ProbabilityTheory.iIndepFun.measureReal_sum_sq_gt_le`.
- `ProbabilityTheory.integrable_exp_mul_sq_gaussianReal_iff`, `ProbabilityTheory.not_integrable_exp_half_mul_sq_gaussianReal`, `ProbabilityTheory.integral_exp_mul_sq_gaussianReal_eq`, `ProbabilityTheory.le_of_hasSubgaussianMGF_id_gaussianReal`, `ProbabilityTheory.integral_exp_mul_sq_rademacherMeasure`, `ProbabilityTheory.integral_exp_sq_div_four_rademacherMeasure_lt`, `ProbabilityTheory.not_integrable_exp_mul_sq_expMeasure`, `ProbabilityTheory.not_hasSubgaussianMGF_id_expMeasure`.

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Buldygin & Kozachenko 2000](https://doi.org/10.1090/mmono/188), *Metric Characterization of Random Variables and Random Processes*; [Hanson & Wright 1971](https://doi.org/10.1214/aoms/1177693335), *A Bound on Tail Probabilities for Quadratic Forms in Independent Random Variables*; [Buldygin & Kozachenko 1980](https://doi.org/10.1007/bf01087176), *Sub-Gaussian random variables*


### Stieltjes Moment Determinacy, Polynomial $L^2$-Density, and Carleman Log-Linear Criteria

`PaperLib.Probability.Moments.StieltjesCarleman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Moments/StieltjesCarleman.lean) · 15 public theorems · 2 definitions · 1,017 lines

This module develops half-line (Stieltjes) moment determinacy and $L^2$ polynomial density criteria for Borel measures on $\mathbb{R}$, together with the $n \log n$ Carleman growth test:

1. **Stieltjes moment determinacy**: `ProbabilityTheory.IsStieltjesMomentDeterminate` for Borel probability measures concentrated on $[0, \infty)$, with the symmetrization bridge reducing Stieltjes Carleman determinacy (`ProbabilityTheory.isStieltjesMomentDeterminate_of_carleman`) to the Hamburger case.
2. **Polynomial $L^2$-density**: `ProbabilityTheory.dense_polynomial_Lp_two_of_carleman` for real Carleman measures via the Denjoy–Carleman quasi-analyticity theorem and Hahn–Banach separation, its half-line Stieltjes–Carleman specialization (`ProbabilityTheory.dense_polynomial_Lp_two_of_stieltjes_carleman`), and complexification (`ProbabilityTheory.dense_polynomial_Lp_two_complex_of_real`).
3. **Log-linear Carleman divergence**: `ProbabilityTheory.not_summable_inv_mul_log`, `ProbabilityTheory.satisfiesCarlemanSeries_of_le_mul_log_pow`, and `ProbabilityTheory.satisfiesCarlemanSeries_even_of_le_mul_log_pow` showing that moment bounds $m_n \le D c^n (n \log n)^n$ imply both the Stieltjes and Hamburger Carleman conditions.
4. **Witnesses**: `ProbabilityTheory.isStieltjesMomentDeterminate_dirac_zero` and `ProbabilityTheory.exists_not_isStieltjesMomentDeterminate` (via Heyde's log-normal family).

**Main declarations**

- `ProbabilityTheory.IsStieltjesMomentDeterminate`, `ProbabilityTheory.isStieltjesMomentDeterminate_def`, `ProbabilityTheory.isStieltjesMomentDeterminate_iff`, `ProbabilityTheory.IsStieltjesMomentDeterminate.measure_Iio_zero`, `ProbabilityTheory.IsStieltjesMomentDeterminate.integrable_pow`, `ProbabilityTheory.IsStieltjesMomentDeterminate.eq_of_forall_integral_pow_eq`, `ProbabilityTheory.IsMomentDeterminate.isStieltjesMomentDeterminate`.
- `ProbabilityTheory.isStieltjesMomentDeterminate_of_carleman`.
- `ProbabilityTheory.dense_polynomial_Lp_two_of_carleman`, `ProbabilityTheory.dense_polynomial_Lp_two_of_stieltjes_carleman`, `ProbabilityTheory.dense_polynomial_Lp_two_complex_of_real`.
- `ProbabilityTheory.not_summable_inv_mul_log`, `ProbabilityTheory.satisfiesCarlemanSeries_of_le_mul_log_pow`, `ProbabilityTheory.satisfiesCarlemanSeries_even_of_le_mul_log_pow`.
- `ProbabilityTheory.isStieltjesMomentDeterminate_dirac_zero`, `ProbabilityTheory.exists_not_isStieltjesMomentDeterminate`.

**Sources**: [Shohat & Tamarkin 1943](https://doi.org/10.1090/surv/001), *The Problem of Moments*; [Akhiezer 2020](https://doi.org/10.1137/1.9781611976397), *The Classical Moment Problem and Some Related Questions in Analysis*; [Schmüdgen 2017](https://doi.org/10.1007/978-3-319-64546-9), *The Moment Problem*; [Simon 1998](https://doi.org/10.1006/aima.1998.1728), *The Classical Moment Problem as a Self-Adjoint Finite Difference Operator*; [Stoyanov 2000](https://doi.org/10.2307/3318763), *Krein Condition in Probabilistic Moment Problems*; [Berg 1995](https://doi.org/10.1016/0377-0427(95)00099-2), *Indeterminate moment problems and the theory of entire functions*


### Stieltjes Continued-Fraction Moment Theorem

`PaperLib.Probability.Moments.StieltjesContinuedFraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Moments/StieltjesContinuedFraction.lean) · 9 public theorems · 0 definitions · 978 lines

This module develops Stieltjes's 1894 continued-fraction characterization of moment sequences on `[0, ∞)` in `ℝ` under standard Lean axioms:

1. Algebraic S-fraction tools (`PowerSeries` namespace): finite-prefix congruence of `sFracNum` and `sFracDen`, exact finite-prefix sensitivity of `sFraction` coefficients, exact rational identity when an S-fraction parameter vanishes, and scaling compatibility `sFraction (fun k ↦ r * α k)`.
2. **Stieltjes's 1894 theorem** (`MeasureTheory.exists_representsStieltjesMoment_iff_sFraction`, `MeasureTheory.exists_representsStieltjesMoment_of_sFraction`, `PowerSeries.eq_of_sFraction_repr_eq`): a sequence `a : ℕ → ℝ` is a Stieltjes moment sequence on `[0, ∞)` if and only if `mk a = C c * sFraction α` for some `c ≥ 0` and standard nonnegative `α : ℕ → ℝ`, uniquely when `a 0 ≠ 0`.

**Main declarations**

- `PowerSeries.sFracNum_congr`, `PowerSeries.sFracDen_congr`, `PowerSeries.coeff_sFraction_congr`, `PowerSeries.coeff_succ_sFraction_sub`, `PowerSeries.sFraction_mul_sFracNum_eq_sFracDen_of_eq_zero`, `PowerSeries.sFraction_const_mul`
- `PowerSeries.eq_of_sFraction_repr_eq`, `MeasureTheory.exists_representsStieltjesMoment_of_sFraction`, `MeasureTheory.exists_representsStieltjesMoment_iff_sFraction`

**Sources**: [Shohat & Tamarkin 1943](https://doi.org/10.1090/surv/001), *The Problem of Moments*; [Akhiezer 2020](https://doi.org/10.1137/1.9781611976397), *The Classical Moment Problem and Some Related Questions in Analysis*; [Cuyt, Petersen, Verdonk et al. 2008](https://doi.org/10.1007/978-1-4020-6949-9), *Handbook of Continued Fractions for Special Functions*; [Stieltjes 1894](https://doi.org/10.5802/afst.108), *Recherches sur les fractions continues*; [Simon 1998](https://doi.org/10.1006/aima.1998.1728), *The Classical Moment Problem as a Self-Adjoint Finite Difference Operator*


### Hamburger Determinacy of Continuous-Tail Stieltjes Laws via Resolvent Bounds

`PaperLib.Probability.Moments.StieltjesDeterminacy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Moments/StieltjesDeterminacy.lean) · 4 public theorems · 4 definitions · 1,450 lines

This module proves Chihara-type Hamburger moment determinacy for Borel probability measures on $\mathbb{R}$ whose polynomials are $L^2$-dense and which assign positive measure to infinitely many pairwise disjoint subsets of a bounded interval:

1. **Orthonormal polynomials and reproducing identity**: builds orthonormal polynomials on $\mathbb{R}$, proves the second-kind complex reproducing identity, and establishes uniform boundedness of partial sums $\sum_{j < N} p_j(w)^2$ on $[a, b]$ via discrete Gronwall iteration whenever $\sum_k |p_k(z_0)|^2 < \infty$ and $\sum_k |q_k(z_0)|^2 < \infty$.
2. **Hamburger determinacy from $L^2$ density and non-discrete support**: `ProbabilityTheory.isMomentDeterminate_of_dense_polynomial_of_disjoint_pos_measure` combines the reproducing-kernel growth estimate with Parseval's identity on normalized indicator functions to rule out distinct laws sharing all moments, via Stieltjes transform uniqueness.
3. **Half-line Carleman Hamburger determinacy**: `ProbabilityTheory.isMomentDeterminate_of_stieltjes_carleman_of_disjoint_pos_measure` and `ProbabilityTheory.isMomentDeterminate_of_stieltjes_carleman_of_withDensity_pos_on_Icc` deduce Hamburger moment determinacy from the half-line Stieltjes Carleman condition and positive density on a nondegenerate closed interval $[a, b]$.
4. **Witness**: `ProbabilityTheory.isMomentDeterminate_uniform_unitInterval` for the uniform probability measure on $[0, 1]$.

**Main declarations**

- `ProbabilityTheory.isMomentDeterminate_of_dense_polynomial_of_disjoint_pos_measure`.
- `ProbabilityTheory.isMomentDeterminate_of_stieltjes_carleman_of_disjoint_pos_measure`.
- `ProbabilityTheory.isMomentDeterminate_of_stieltjes_carleman_of_withDensity_pos_on_Icc`.
- `ProbabilityTheory.isMomentDeterminate_uniform_unitInterval`.

**Sources**: [Akhiezer 2020](https://doi.org/10.1137/1.9781611976397), *The Classical Moment Problem and Some Related Questions in Analysis*; [Schmüdgen 2017](https://doi.org/10.1007/978-3-319-64546-9), *The Moment Problem*; [Shohat & Tamarkin 1943](https://doi.org/10.1090/surv/001), *The Problem of Moments*; [Simon 1998](https://doi.org/10.1006/aima.1998.1728), *The Classical Moment Problem as a Self-Adjoint Finite Difference Operator*; [Berg 1995](https://doi.org/10.1016/0377-0427(95)00099-2), *Indeterminate moment problems and the theory of entire functions*; [Stoyanov 2000](https://doi.org/10.2307/3318763), *Krein Condition in Probabilistic Moment Problems*


### Stieltjes Continued-Fraction Determinacy Criterion

`PaperLib.Probability.Moments.StieltjesDeterminacyExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Moments/StieltjesDeterminacyExt.lean) · 6 public theorems · 2 definitions · 545 lines

Flags: 1 formalization caveat

This module establishes Stieltjes's 1894 continued-fraction determinacy criterion for Borel measures representing a moment sequence on `[0, ∞)` under standard Lean axioms:

1. **Stieltjes parameters** (`PowerSeries.stieltjesCFParam`): `c_0 = 1`, `c_{k+1} = (α_k c_k)⁻¹`.
2. **Stieltjes's determinacy criterion** (`MeasureTheory.eq_of_representsStieltjesMoment_of_not_summable`, `MeasureTheory.summable_stieltjesCFParam_of_exists_ne`): divergence of `∑ c_k` forces uniqueness of the representing finite Borel measure on `[0, ∞)`, via the Markov–Stieltjes alternating inequalities and analytic continuation of the Cauchy transform.

**Main declarations**

- `PowerSeries.stieltjesCFParam`, `PowerSeries.stieltjesCFParam_zero`, `PowerSeries.stieltjesCFParam_succ`, `PowerSeries.stieltjesCFParam_pos`, `PowerSeries.stieltjesCFParam_mul_succ`
- `MeasureTheory.eq_of_representsStieltjesMoment_of_not_summable`, `MeasureTheory.summable_stieltjesCFParam_of_exists_ne`

**Sources**: [Shohat & Tamarkin 1943](https://doi.org/10.1090/surv/001), *The Problem of Moments*; [Akhiezer 2020](https://doi.org/10.1137/1.9781611976397), *The Classical Moment Problem and Some Related Questions in Analysis*; [Cuyt, Petersen, Verdonk et al. 2008](https://doi.org/10.1007/978-1-4020-6949-9), *Handbook of Continued Fractions for Special Functions*; [Stieltjes 1894](https://doi.org/10.5802/afst.108), *Recherches sur les fractions continues*; [Simon 1998](https://doi.org/10.1006/aima.1998.1728), *The Classical Moment Problem as a Self-Adjoint Finite Difference Operator*; [Berg 1995](https://doi.org/10.1016/0377-0427(95)00099-2), *Indeterminate moment problems and the theory of entire functions*


### Stieltjes Moment Representations and Berg–Durán's Reciprocal Moment Theorem

`PaperLib.Probability.Moments.StieltjesMoment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Moments/StieltjesMoment.lean) · 35 public theorems · 2 definitions · 1,268 lines

Flags: 1 formalization caveat

This module develops Stieltjes moment representations on $[0, \infty)$ (`ℝ` with zero mass on $(-\infty, 0)$, together with Borel probability pushforwards to `ℝ≥0`), proves Berg–Durán's reciprocal-factorial Stieltjes–Hausdorff moment theorem, and establishes the shifted Stieltjes-to-Hausdorff bridge and rational square-root Stieltjes kernel integral:

1. **Stieltjes moment representations**: `MeasureTheory.RepresentsStieltjesMoment`, cone closure (zero, addition, nonnegative scaling, finite sums, Dirac masses, positive scaling pushforwards), equivalence with Hankel positive semidefiniteness of $(s_{j+k})$ and $(s_{j+k+1})$ via `exists_measure_Ici_stieltjes_moments_iff`, and Borel probability pushforwards to `ℝ≥0` via `Real.toNNReal` (`MeasureTheory.exists_probMeasure_nnreal_of_representsStieltjesMoment`).
2. **Reciprocal-factorial sequences and Berg–Durán's theorem**: `ProbabilityTheory.recipFactorialSeq` defined by $s_n = (\prod_{k < n} b_k)^{-1}$ and Berg–Durán's theorem (`ProbabilityTheory.exists_representsStieltjesMoment_recipFactorialSeq`, `ProbabilityTheory.exists_probMeasure_nnreal_recipFactorialSeq`, and `ProbabilityTheory.exists_probMeasure_nnreal_recipFactorialSeq_of_isCompletelyMonotoneSeq`), proved by stripping any atom at $0$, approximating on $(0, 1]$ by dyadic step measures, and expanding finite approximations of discrete reciprocal-factorial sequences into finite positive mixtures of log-normal distributions.
3. **Shifted Stieltjes-to-Hausdorff bridge and rational square-root kernel**: `TauCeti.RepresentsStieltjes.exists_representsHausdorffMoment_shift` representing $n \mapsto f(n + 1)$ as a Hausdorff moment sequence on $[0, 1]$ when $f$ is a Stieltjes function without singular pole ($a = 0$), and `MeasureTheory.integral_sq_div_add_sq_mul_quad_Ioi` evaluating $\int_0^\infty \frac{w^2}{(w^2 + \alpha^2)(\beta^2 + 4\omega^2 w^2)}\,\mathrm{d}w$.
4. **Benchmark witnesses**: positive Lebesgue witness yielding factorial moments $n!$ on `ℝ≥0`, and negative geometric witness $b_n = 2^n$ violating both Hausdorff representability and Hankel positivity of its reciprocal-factorial sequence $2^{-n(n-1)/2}$.

**Main declarations**

- `MeasureTheory.RepresentsStieltjesMoment`, `MeasureTheory.representsStieltjesMoment_def`, `MeasureTheory.representsStieltjesMoment_iff`, `MeasureTheory.exists_representsStieltjesMoment_iff`, `MeasureTheory.exists_probMeasure_nnreal_of_representsStieltjesMoment`.
- `ProbabilityTheory.recipFactorialSeq`, `ProbabilityTheory.recipFactorialSeq_zero`, `ProbabilityTheory.recipFactorialSeq_succ`, `ProbabilityTheory.recipFactorialSeq_pos`.
- `ProbabilityTheory.exists_representsStieltjesMoment_recipFactorialSeq`, `ProbabilityTheory.exists_probMeasure_nnreal_recipFactorialSeq`, `ProbabilityTheory.exists_probMeasure_nnreal_recipFactorialSeq_of_isCompletelyMonotoneSeq`.
- `TauCeti.RepresentsStieltjes.exists_representsHausdorffMoment_shift`, `MeasureTheory.integral_sq_div_add_sq_mul_quad_Ioi`.
- `ProbabilityTheory.recipFactorialSeq_inv_add_one`, `ProbabilityTheory.exists_probMeasure_nnreal_factorial`, `ProbabilityTheory.not_exists_representsHausdorffMoment_two_pow`, `ProbabilityTheory.recipFactorialSeq_two_pow`, `ProbabilityTheory.recipFactorialSeq_two_pow_hankel_gap`, `ProbabilityTheory.not_isHankelPosSemidef_recipFactorialSeq_two_pow`, `ProbabilityTheory.not_exists_representsStieltjesMoment_recipFactorialSeq_two_pow`.

**Sources**: [Schmüdgen 2017](https://doi.org/10.1007/978-3-319-64546-9), *The Moment Problem*; [Shohat & Tamarkin 1943](https://doi.org/10.1090/surv/001), *The Problem of Moments*; [Akhiezer 2020](https://doi.org/10.1137/1.9781611976397), *The Classical Moment Problem and Some Related Questions in Analysis*; [Berg & Durán 2004](https://doi.org/10.1007/bf02385478), *A transformation from Hausdorff to Stieltjes moment sequences*; [Stieltjes 1894](https://doi.org/10.5802/afst.108), *Recherches sur les fractions continues*; [Simon 1998](https://doi.org/10.1006/aima.1998.1728), *The Classical Moment Problem as a Self-Adjoint Finite Difference Operator*


### Maximal Spectral Gap under Stieltjes Indeterminacy

`PaperLib.Probability.Moments.StieltjesSpectralGap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Moments/StieltjesSpectralGap.lean) · 2 public theorems · 2 definitions · 1,129 lines

This module establishes the positive-spectral-gap phenomenon for S-indeterminate Stieltjes moment sequences on `[0, ∞)` under standard Lean axioms:

- `MeasureTheory.exists_pos_measure_Iio_eq_zero_of_ne`: any Stieltjes moment sequence admitting two distinct representing finite Borel measures on `[0, ∞)` also admits a representing measure supported on `[ξ, ∞)` for some `ξ > 0`.
- `MeasureTheory.existsUnique_maximal_gap_of_stieltjes_indeterminate`: the supremum `ξ^*` of lower support bounds of representing measures satisfies `0 < ξ^* < ∞`, there exists a unique representing measure `μ^*` supported on `[ξ^*, ∞)` (with `inf supp μ^* = ξ^*`), no representing measure has `inf supp μ > ξ^*`, and any representing measure with `inf supp μ = ξ^*` equals `μ^*`.

**Main declarations**

- `MeasureTheory.exists_pos_measure_Iio_eq_zero_of_ne`
- `MeasureTheory.existsUnique_maximal_gap_of_stieltjes_indeterminate`

**Sources**: [Akhiezer 2020](https://doi.org/10.1137/1.9781611976397), *The Classical Moment Problem and Some Related Questions in Analysis*; [Schmüdgen 2017](https://doi.org/10.1007/978-3-319-64546-9), *The Moment Problem*; [Shohat & Tamarkin 1943](https://doi.org/10.1090/surv/001), *The Problem of Moments*; [Stieltjes 1894](https://doi.org/10.5802/afst.108), *Recherches sur les fractions continues*; [Simon 1998](https://doi.org/10.1006/aima.1998.1728), *The Classical Moment Problem as a Self-Adjoint Finite Difference Operator*; [Berg 1995](https://doi.org/10.1016/0377-0427(95)00099-2), *Indeterminate moment problems and the theory of entire functions*


### Poisson Kernel Approximation and Stieltjes Transform Uniqueness

`PaperLib.Probability.Moments.StieltjesTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Moments/StieltjesTransform.lean) · 2 public theorems · 1 definitions · 326 lines

This module proves uniqueness for Borel probability measures on $\mathbb{R}$ from equality of their Poisson-kernel integrals and Stieltjes transforms on $\mathbb{C} \setminus \mathbb{R}$:

1. **Poisson kernel uniqueness**: `ProbabilityTheory.eq_of_forall_integral_poissonKernel_eq` shows that if two Borel probability measures $\mu$ and $\nu$ on $\mathbb{R}$ agree against all Poisson kernels $x \mapsto \varepsilon / ((x - t)^2 + \varepsilon^2)$ ($t \in \mathbb{R}$, $\varepsilon > 0$), then $\mu = \nu$, via compactly supported tent cutoffs, Fubini's theorem, and dominated convergence.
2. **Stieltjes transform uniqueness**: `ProbabilityTheory.eq_of_forall_integral_div_sub_eq` deduces $\mu = \nu$ whenever $\int_{\mathbb{R}} (x - z)^{-1}\,d\mu(x) = \int_{\mathbb{R}} (x - z)^{-1}\,d\nu(x)$ for all $z \in \mathbb{C} \setminus \mathbb{R}$.

**Main declarations**

- `ProbabilityTheory.eq_of_forall_integral_poissonKernel_eq`.
- `ProbabilityTheory.eq_of_forall_integral_div_sub_eq`.

**Sources**: [Akhiezer 2020](https://doi.org/10.1137/1.9781611976397), *The Classical Moment Problem and Some Related Questions in Analysis*; [Tao 2012](https://doi.org/10.1090/gsm/132), *Topics in Random Matrix Theory*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Simon 1998](https://doi.org/10.1006/aima.1998.1728), *The Classical Moment Problem as a Self-Adjoint Finite Difference Operator*; [Hamburger 1920](https://doi.org/10.1007/bf01457982), *Über eine Erweiterung des Stieltjesschen Momentenproblems*


### Student's One-Sample $t$-Statistic and Efron's Self-Normalized Identity

`PaperLib.Probability.Moments.StudentStatistic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Moments/StudentStatistic.lean) · 57 public theorems · 3 definitions · 748 lines

Flags: 3 formalization caveats

Finite-sample statistics and Efron's (1969) self-normalized representation for Student's one-sample $t$-statistic over arbitrary finite index sets `s : Finset ι`, building on `ProbabilityTheory.finsetSampleMean` from `PaperLib.Statistics.Clustering.Standardization`:

- Canonical definitions `besselSampleVariance`, `selfNormalizedSum`, and `studentTStatistic`, with `_def` unfolding lemmas, `@[simp]`/`@[simp, grind =]` normal forms, congruence, affine/scale symmetries, and measurability.
- Parallel-axis decomposition (`sum_sq_sub_finsetSampleMean`), sample variance nonnegativity and positivity/vanishing criteria, and Cauchy–Schwarz self-normalization bounds.
- Efron's identity (`studentTStatistic_eq_selfNormalizedSum_mul_sqrt`), strict monotonicity of `u ↦ u / √(n - u ^ 2)` on `(-√n, √n)`, one- and two-sided threshold equivalences under `0 < besselSampleVariance s X`, and unconditional forward implications for `0 < x`.
- Superlevel event comparisons, self-normalized tail-bound transfers, and explicit non-vacuity and sharpness witnesses on `Fin 2 → ℝ`.

**Main declarations**

- `ProbabilityTheory.besselSampleVariance`, `ProbabilityTheory.besselSampleVariance_def`, `ProbabilityTheory.selfNormalizedSum`, `ProbabilityTheory.selfNormalizedSum_def`, `ProbabilityTheory.studentTStatistic`, `ProbabilityTheory.studentTStatistic_def`.
- `ProbabilityTheory.sum_sub_finsetSampleMean_eq_zero`, `ProbabilityTheory.sum_sq_sub_finsetSampleMean`, `ProbabilityTheory.besselSampleVariance_nonneg`, `ProbabilityTheory.besselSampleVariance_pos_iff`, `ProbabilityTheory.besselSampleVariance_eq_zero_iff`, `ProbabilityTheory.sq_selfNormalizedSum_le_card`, `ProbabilityTheory.abs_selfNormalizedSum_le_sqrt_card`, `ProbabilityTheory.sum_sq_sub_finsetSampleMean_eq_sum_sq_mul`.
- `ProbabilityTheory.sub_sq_selfNormalizedSum_pos`, `ProbabilityTheory.abs_selfNormalizedSum_lt_sqrt_card`, `ProbabilityTheory.studentTStatistic_eq_selfNormalizedSum_mul_sqrt`, `ProbabilityTheory.strictMonoOn_div_sqrt_sub_sq`, `ProbabilityTheory.sq_mul_sqrt_div_add_sq_sub_one`, `ProbabilityTheory.le_studentTStatistic_iff`, `ProbabilityTheory.le_abs_studentTStatistic_iff`, `ProbabilityTheory.mul_sqrt_le_selfNormalizedSum_of_le_studentTStatistic`, `ProbabilityTheory.mul_sqrt_le_abs_selfNormalizedSum_of_le_abs_studentTStatistic`.
- `ProbabilityTheory.measurable_finsetSampleMean`, `ProbabilityTheory.measurable_besselSampleVariance`, `ProbabilityTheory.measurable_selfNormalizedSum`, `ProbabilityTheory.measurable_studentTStatistic`, `ProbabilityTheory.setOf_le_studentTStatistic_subset`, `ProbabilityTheory.setOf_le_abs_studentTStatistic_subset`, `ProbabilityTheory.setOf_le_studentTStatistic_eq`, `ProbabilityTheory.measureReal_studentTStatistic_ge_eq_of_ae_pos`, `ProbabilityTheory.measureReal_studentTStatistic_ge_le`, `ProbabilityTheory.measureReal_studentTStatistic_ge_le_of_selfNormalizedSum_tail`, `ProbabilityTheory.measureReal_abs_studentTStatistic_ge_le_of_abs_selfNormalizedSum_tail`.
- `ProbabilityTheory.studentTStatistic_witness_one_three`, `ProbabilityTheory.not_le_studentTStatistic_iff_const_one`, `ProbabilityTheory.not_le_selfNormalizedSum_of_zero_le_studentTStatistic_const_neg_one`.

**Sources**: [de la Peña, Lai & Shao 2009](https://doi.org/10.1007/978-3-540-85636-8), *Self-Normalized Processes*; [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Efron 1969](https://doi.org/10.2307/2286068), *Student's t-Test Under Symmetry Conditions*; [Shao 1997](https://doi.org/10.1214/aop/1024404289), *Self-normalized large deviations*


### Exponential Orlicz Equivalences and $\tau_{\varphi_1}$-Sub-Exponential Norms

`PaperLib.Probability.Moments.SubExponentialTau` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Moments/SubExponentialTau.lean) · 82 public theorems · 7 definitions · 1,462 lines

Flags: 1 formalization caveat

Reusable theory extending `PaperLib.Probability.Moments.OrliczPsiNorm`, `PaperLib.Probability.Moments.OrliczCondExp`, and `PaperLib.Probability.Moments.SubPhiSpace`:

1. **Gaussian bilateral tail bound**: `(gaussianReal 0 1).real {x | t ≤ |x|} ≤ exp (-t ^ 2 / 2)`.
2. **Exponential-Orlicz / tail / $L^\alpha$ equivalence**: characterization of `MemOrliczPsi p X μ` (`p > 0`) via finite exponential moments `∫ exp (|X / K| ^ p) ≤ 2`, $p$-sub-exponential tails `μ.real {t ≤ |X|} ≤ 2 * exp (-(t / L) ^ p)`, and Gamma-type moment growth `∫ |X| ^ α ≤ 2 * M ^ α * Γ(α / p + 1)`, with sharp tail-to-Orlicz factor `3 ^ (1 / p)` and power homogeneity `psiOrliczNorm r (|X| ^ p) μ = (psiOrliczNorm (p * r) X μ) ^ p`.
3. **Huber functions and convex duality**: `phiInfty`, `phiOne`, monotonicity, continuity, convexity, quadratic-linear lower bound `(1 / 2) * min (t ^ 2) |t| ≤ phiOne t`, and exact Fenchel–Legendre duality `TauCeti.fenchelConjugate (LinearMap.mul ℝ ℝ) phiInfty t = phiOne t`.
4. **The $\tau_{\varphi_1}$ norm and equivalence with `‖·‖_{\psi_1}`**: `HasTauPhiOne`, `eTauPhiOneNorm`, `tauPhiOneNorm`, `MemTauPhiOne`, bridge `eTauPhiOneNorm = subPhiENorm subgaussianGen 1`, centering property, triangle inequality, Pythagoras inequality for independent sums, equivalence bounds `tauPhiOneNorm X μ ≤ √2 * psiOrliczNorm 1 X μ` (`tauPhiOneConst`) and `eOrliczPsiNorm 1 X μ ≤ 5 * eTauPhiOneNorm X μ`, plus variance bound `∫ X^2 ≤ (τ_{φ_1}(X))^2`.
5. **Sub-exponential Bernstein average bound & witnesses**: `iIndepFun.measureReal_abs_mean_sub_ge_le_phiOne`, its `min`-form corollary, Rademacher exactness (`tauPhiOneNorm id rademacherMeasure = 1`), and non-centered / Pareto witnesses.

**Main declarations**

- `ProbabilityTheory.gaussianReal_zero_one_abs_ge_le`, `ProbabilityTheory.eOrliczPsiNorm_le_coe_iff_integral_exp_le_two`, `ProbabilityTheory.rpow_moments_le_gamma_of_tail`, `ProbabilityTheory.eOrliczPsiNorm_le_rpow_three_mul_of_rpow_moments`, `ProbabilityTheory.psiOrliczNorm_le_rpow_three_mul_of_tail`, `ProbabilityTheory.memOrliczPsi_iff_tail_iff_rpow_moments`.
- `ProbabilityTheory.eOrliczPsiNorm_rpow_abs`, `ProbabilityTheory.memOrliczPsi_rpow_abs_iff`, `ProbabilityTheory.psiOrliczNorm_rpow_abs`.
- `ProbabilityTheory.phiInfty`, `ProbabilityTheory.phiOne`, `ProbabilityTheory.fenchelConjugate_phiInfty_eq_phiOne`, `ProbabilityTheory.one_half_min_sq_self_le_phiOne`, `ProbabilityTheory.convexOn_phiOne`.
- `ProbabilityTheory.HasTauPhiOne`, `ProbabilityTheory.eTauPhiOneNorm`, `ProbabilityTheory.tauPhiOneNorm`, `ProbabilityTheory.MemTauPhiOne`, `ProbabilityTheory.eTauPhiOneNorm_eq_subPhiENorm`, `ProbabilityTheory.tauPhiOneNorm_sum_sq_le`, `ProbabilityTheory.tauPhiOneNorm_sum_le_sqrt`, `ProbabilityTheory.integral_eq_zero_of_memTauPhiOne`.
- `ProbabilityTheory.tauPhiOneConst`, `ProbabilityTheory.tauPhiOneNorm_le_mul_psiOrliczNorm`, `ProbabilityTheory.eOrliczPsiNorm_one_le_five_mul_eTauPhiOneNorm`, `ProbabilityTheory.psiOrliczNorm_one_le_five_mul_tauPhiOneNorm`, `ProbabilityTheory.memTauPhiOne_iff_memOrliczPsi_one_and_integral_eq_zero`, `ProbabilityTheory.integral_sq_le_sq_tauPhiOneNorm`.
- `ProbabilityTheory.iIndepFun.measureReal_abs_mean_sub_ge_le_phiOne`, `ProbabilityTheory.iIndepFun.measureReal_abs_mean_sub_ge_le_min`, `ProbabilityTheory.tauPhiOneNorm_id_rademacherMeasure`, `ProbabilityTheory.not_memTauPhiOne_const_one`, `ProbabilityTheory.not_memTauPhiOne_id_paretoMeasure`, `ProbabilityTheory.exists_nontrivial_memTauPhiOne_witness`, `ProbabilityTheory.exists_nontrivial_not_memTauPhiOne_witness`.

**Sources**: [Buldygin & Kozachenko 2000](https://doi.org/10.1090/mmono/188), *Metric Characterization of Random Variables and Random Processes*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Buldygin & Kozachenko 1980](https://doi.org/10.1007/bf01087176), *Sub-Gaussian random variables*; [Vladimirova, Girard, Nguyen & Arbel 2020](https://doi.org/10.1002/sta4.318), *Sub-Weibull distributions: Generalizing sub-Gaussian and sub-Exponential properties to heavier tailed distributions*; [Kuchibhotla & Chakrabortty 2022](https://doi.org/10.1093/imaiai/iaac012), *Moving beyond sub-Gaussianity in high-dimensional statistics: applications in covariance estimation and linear regression*


### Sub-Gaussian $L^p$ Moments, Variance Perturbation Bounds, and Inverse Binomial Moments

`PaperLib.Probability.Moments.SubGaussianMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Moments/SubGaussianMoments.lean) · 28 public theorems · 2 definitions · 925 lines

Flags: 1 formalization caveat

Reusable probabilistic moment estimates over general probability spaces:

1. **Sub-Gaussian $L^p$ moment bounds**: bridging `ProbabilityTheory.HasSubgaussianMGF` to `ProbabilityTheory.HasSubWeibullTail`, Gamma-function $L^p$ bounds for all `p > 0` and `c ≥ 0`, even-integer factorial bounds, Hoeffding-type $L^p$ bounds for weighted independent bounded centered sums, and $L^p$ monotonicity on probability spaces.
2. **Variance difference identities and good-event truncation bounds**: algebraic polarizations for `Var[X; μ] - Var[Y; μ]` and a quantitative truncation bound over a measurable good event `G`.
3. **Inverse moments of positive Binomial sums (Stephan 1945)**: `binomialInvSum`, `binomialGamma`, shifted binomial absorption identities, reciprocal bounds, and `O(n⁻³)`/`O(n⁻²)` asymptotics.
4. **Non-vacuity witnesses** on `(Bool, fairBoolMeasure)` and exact values at `n = 2`, `α = 1 / 2`.

**Main declarations**

- `ProbabilityTheory.HasSubgaussianMGF.hasSubWeibullTail`, `ProbabilityTheory.HasSubgaussianMGF.integral_abs_rpow_le_mul_gamma`, `ProbabilityTheory.HasSubgaussianMGF.rpow_integral_abs_rpow_le`, `ProbabilityTheory.HasSubgaussianMGF.integral_pow_two_mul_le`, `ProbabilityTheory.iIndepFun.rpow_integral_abs_rpow_sum_le_of_mem_Icc`, `ProbabilityTheory.rpow_integral_abs_rpow_le_of_le`.
- `ProbabilityTheory.variance_sub_variance_eq_covariance_sub_add`, `ProbabilityTheory.variance_sub_variance_eq_two_mul_covariance_sub_variance`, `ProbabilityTheory.variance_add_sub_variance`, `ProbabilityTheory.abs_variance_sub_variance_le_of_good_event`.
- `ProbabilityTheory.binomialInvSum`, `ProbabilityTheory.binomialInvSum_def`, `ProbabilityTheory.binomialInvSum_zero`, `ProbabilityTheory.binomialInvSum_one`, `ProbabilityTheory.binomialGamma`, `ProbabilityTheory.binomialGamma_def`, `ProbabilityTheory.binomialGamma_zero`, `ProbabilityTheory.binomialGamma_eq_binomialInvSum`, `ProbabilityTheory.binomial_sum_div_add_one`, `ProbabilityTheory.binomial_sum_div_add_one_add_two`, `ProbabilityTheory.binomial_sum_div_add_one_add_two_add_three`, `ProbabilityTheory.inv_mul_add_one_add_two_le`, `ProbabilityTheory.inv_mul_add_one_add_two_add_three_le`, `ProbabilityTheory.binomialInvSum_sub_asymp_le`, `ProbabilityTheory.binomialInvSum_isBigO`, `ProbabilityTheory.binomialGamma_sub_rhoSq_le`, `ProbabilityTheory.binomialGamma_sub_second_order_le`.
- `ProbabilityTheory.binomialInvSum_two_half`, `ProbabilityTheory.binomialGamma_two_half`, `ProbabilityTheory.exists_nontrivial_subgaussian_lp_and_var_diff_witness`.

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Stephan 1945](https://doi.org/10.1214/aoms/1177731170), *The Expected Value and Variance of the Reciprocal and Other Negative Powers of a Positive Bernoullian Variate*; [Mendenhall & Lehman 1960](https://doi.org/10.1080/00401706.1960.10489896), *An Approximation to the Negative Moments of the Positive Binomial Useful in Life Testing*; [Hoeffding 1963](https://doi.org/10.1080/01621459.1963.10500830), *Probability Inequalities for Sums of Bounded Random Variables*


### Kozachenko–Ostrovsky $B(\phi)$ Spaces, Pythagoras Inequality, and Grand Lebesgue Spaces

`PaperLib.Probability.Moments.SubPhiSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Moments/SubPhiSpace.lean) · 83 public theorems · 12 definitions · 1,354 lines

Flags: 3 formalization caveats

Formalizes Kozachenko–Ostrovsky $B(\phi)$ spaces of centered exponential-moment random variables (Buldygin–Kozachenko 1998, Ostrovsky 1999), the Pythagoras inequality for independent sums under $\mathrm{Conv}_2$ generators, Legendre–Fenchel Chernoff tail bounds, and $B(\phi) \hookrightarrow G\psi$ embeddings into Grand Lebesgue spaces.

**Main declarations**

- `ProbabilityTheory.subPhiDom`, `ProbabilityTheory.subPhiPosDom`, `ProbabilityTheory.IsSubPhiConvex`, `ProbabilityTheory.IsSubPhiGen`, `ProbabilityTheory.IsConvOrder`, `ProbabilityTheory.isConvOrder_iff_abs`, `ProbabilityTheory.IsConvOrder.sum_le_of_two`.
- `ProbabilityTheory.HasSubPhiMGF`, `ProbabilityTheory.subgaussianGen`, `ProbabilityTheory.hasSubPhiMGF_subgaussianGen_iff`, `ProbabilityTheory.subPhiENorm`, `ProbabilityTheory.subPhiENorm_const_mul`, `ProbabilityTheory.subPhiENorm_add_le`, `ProbabilityTheory.hasSubPhiMGF_of_subPhiENorm_lt_top`, `ProbabilityTheory.subPhiENorm_eq_zero_iff`, `ProbabilityTheory.integral_eq_zero_of_subPhiENorm_lt_top`, `ProbabilityTheory.subPhiENorm_subgaussianGen_le_iff`, `ProbabilityTheory.subPhiENorm_mono_gen`.
- `ProbabilityTheory.subPhiENorm_sum_sq_le`, `ProbabilityTheory.subPhiENorm_sum_le_sqrt`.
- `ProbabilityTheory.subPhiLegendre`, `ProbabilityTheory.measure_ge_le_exp_neg_subPhiLegendre`, `ProbabilityTheory.measure_abs_ge_le_two_mul_exp_neg_subPhiLegendre`.
- `ProbabilityTheory.grandLebesgueENorm`, `ProbabilityTheory.eLpNorm_le_of_hasSubPhiMGF`, `ProbabilityTheory.eLpNorm_le_of_subPhiENorm_eq`, `ProbabilityTheory.eLpNorm_le_sqrt_mul_subPhiENorm`, `ProbabilityTheory.grandLebesgueENorm_sqrt_le_subPhiENorm`.
- `ProbabilityTheory.powerSubPhiGen`, `ProbabilityTheory.isSubPhiGen_powerSubPhiGen`, `ProbabilityTheory.isConvOrder_powerSubPhiGen_two`, `ProbabilityTheory.eLpNorm_le_rpow_mul_subPhiENorm_powerSubPhiGen`, `ProbabilityTheory.subexpGen`, `ProbabilityTheory.isSubPhiConvex_subexpGen`, `ProbabilityTheory.isConvOrder_subexpGen_two`, `ProbabilityTheory.eLpNorm_le_mul_subPhiENorm_subexpGen`, `ProbabilityTheory.subPhiENorm_id_rademacherMeasure`, `ProbabilityTheory.exists_nontrivial_subPhi_witness`.

**Sources**: [Buldygin & Kozachenko 2000](https://doi.org/10.1090/mmono/188), *Metric Characterization of Random Variables and Random Processes*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Buldygin & Kozachenko 1980](https://doi.org/10.1007/bf01087176), *Sub-Gaussian random variables*; [Vladimirova, Girard, Nguyen & Arbel 2020](https://doi.org/10.1002/sta4.318), *Sub-Weibull distributions: Generalizing sub-Gaussian and sub-Exponential properties to heavier tailed distributions*; [Kuchibhotla & Chakrabortty 2022](https://doi.org/10.1093/imaiai/iaac012), *Moving beyond sub-Gaussianity in high-dimensional statistics: applications in covariance estimation and linear regression*


### Moment-Based Sub-Weibull Norm and Parameter

`PaperLib.Probability.Moments.SubWeibullMoment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Moments/SubWeibullMoment.lean) · 47 public theorems · 7 definitions · 632 lines

Flags: 1 formalization caveat

This file develops the theory of the moment-based sub-Weibull parameter $$\|X\|_{\varphi_\theta} := \sup_{k \ge 1} \left(\frac{\mathbb{E}[\|X\|^{\theta k}]}{k!}\right)^{1/(\theta k)}$$ for random variables $X : \Omega \to E$ taking values in a seminormed additive commutative group $E$ over a measure space $(\Omega, \mu)$.

**Public declarations** (extracted from source; the module docstring lists none)

`eMomentSubWeibullNorm`, `momentSubWeibullNorm`, `MemMomentSubWeibull`, `memMomentSubWeibull_iff`, `memMomentSubWeibull_iff_lt_top`, `ofReal_momentSubWeibullNorm`, `eNormSubGaussianParam`, `normSubGaussianParam`, `eNormSubExponentialParam`, `normSubExponentialParam`, `momentSubWeibullNorm_nonneg`, `eMomentSubWeibullNorm_le_iff`, `eMomentSubWeibullNorm_zero`, `momentSubWeibullNorm_zero`, `MemMomentSubWeibull.zero`, `eMomentSubWeibullNorm_neg`, `momentSubWeibullNorm_neg`, `MemMomentSubWeibull.neg`, `eMomentSubWeibullNorm_norm`, `momentSubWeibullNorm_norm`, `eMomentSubWeibullNorm_congr_norm_ae`, `eMomentSubWeibullNorm_congr_ae`, `momentSubWeibullNorm_congr_ae`, `MemMomentSubWeibull.congr_ae`, `eMomentSubWeibullNorm_mono_ae`, `MemMomentSubWeibull.mono_ae`, `momentSubWeibullNorm_mono_ae`, `eMomentSubWeibullNorm_const_smul`, `momentSubWeibullNorm_const_smul`, `MemMomentSubWeibull.const_smul`, `eMomentSubWeibullNorm_const`, `momentSubWeibullNorm_const`, `MemMomentSubWeibull.const`, `lintegral_enorm_rpow_le_of_eMomentSubWeibullNorm`, `eLpNorm_mul_nat_le_of_eMomentSubWeibullNorm`, `MemMomentSubWeibull.memLp_mul_nat`, `integral_norm_rpow_le_of_memMomentSubWeibull`, `eMomentSubWeibullNorm_add_le`, `MemMomentSubWeibull.add`, `momentSubWeibullNorm_add_le` …

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Buldygin & Kozachenko 2000](https://doi.org/10.1090/mmono/188), *Metric Characterization of Random Variables and Random Processes*; [Vladimirova, Girard, Nguyen & Arbel 2020](https://doi.org/10.1002/sta4.318), *Sub-Weibull distributions: Generalizing sub-Gaussian and sub-Exponential properties to heavier tailed distributions*; [Kuchibhotla & Chakrabortty 2022](https://doi.org/10.1093/imaiai/iaac012), *Moving beyond sub-Gaussianity in high-dimensional statistics: applications in covariance estimation and linear regression*


### Sub-Weibull Moment Growth, $L^p$ Closures, and Distributional Bridges

`PaperLib.Probability.Moments.SubWeibullMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Moments/SubWeibullMoments.lean) · 30 public theorems · 1 definitions · 891 lines

Reusable theory of real random variables with sub-Weibull $L^p$ moment growth of order $\varphi > 0$:

1. **Core predicate (`HasSubWeibullMoments`)**: `0 < K`, `0 < φ`, explicit integrability `Integrable (fun ω ↦ |X ω| ^ p) μ` for all `p ≥ 1` (guarding against Mathlib's totalized zero Bochner integral for non-integrable functions), and the moment bound `(∫ ω, |X ω| ^ p ∂μ) ^ (1 / p) ≤ K * p ^ (1 / φ)` for all `p ≥ 1`, together with the two-constant characterization `hasSubWeibullMoments_exists_two_const_iff`.
2. **Projections and algebraic closures**: `Integrable`, `MemLp`, a.e.-congruence, parameter monotonicity, `|X|`, `-X`, nonzero scalar multiplication, Minkowski addition via `eLpNorm_add_le`, and Cauchy–Schwarz product closure at harmonic order `φ₁ * φ₂ / (φ₁ + φ₂)`.
3. **Textbook bridges**: bounded random variables on sub-probability spaces for arbitrary `φ > 0`, `HasSubWeibullTail.hasSubWeibullMoments`, `HasSubgaussianMGF.hasSubWeibullMoments`, and `TauCeti.Probability.HasSubexponentialMGF.hasSubWeibullMoments`.
4. **Canonical and separation witnesses**: `TauCeti.Probability.rademacherMeasure`, centered `gaussianReal`, `TauCeti.Probability.weibullMeasure`, and a finite-mean heavy-tailed distribution on `ℕ` whose second moment diverges.

**Main declarations**

- `ProbabilityTheory.HasSubWeibullMoments`, `ProbabilityTheory.hasSubWeibullMoments_def`, `ProbabilityTheory.hasSubWeibullMoments_iff`, `ProbabilityTheory.hasSubWeibullMoments_exists_two_const_iff`.
- `ProbabilityTheory.HasSubWeibullMoments.pos_param`, `ProbabilityTheory.HasSubWeibullMoments.pos_order`, `ProbabilityTheory.HasSubWeibullMoments.integrable_abs_rpow`, `ProbabilityTheory.HasSubWeibullMoments.integral_abs_rpow_le`, `ProbabilityTheory.HasSubWeibullMoments.integrable_abs_pow`, `ProbabilityTheory.HasSubWeibullMoments.integral_abs_pow_le`, `ProbabilityTheory.HasSubWeibullMoments.integrable`, `ProbabilityTheory.HasSubWeibullMoments.memLp`, `ProbabilityTheory.HasSubWeibullMoments.memLp_of_lt_top`.
- `ProbabilityTheory.HasSubWeibullMoments.congr`, `ProbabilityTheory.HasSubWeibullMoments.mono`, `ProbabilityTheory.HasSubWeibullMoments.abs`, `ProbabilityTheory.HasSubWeibullMoments.neg`, `ProbabilityTheory.HasSubWeibullMoments.const_mul`, `ProbabilityTheory.HasSubWeibullMoments.add`, `ProbabilityTheory.HasSubWeibullMoments.add_min`, `ProbabilityTheory.HasSubWeibullMoments.sub`, `ProbabilityTheory.HasSubWeibullMoments.mul`.
- `ProbabilityTheory.HasSubWeibullMoments.of_ae_abs_le`, `ProbabilityTheory.HasSubWeibullTail.hasSubWeibullMoments`, `ProbabilityTheory.HasSubgaussianMGF.hasSubWeibullMoments`, `TauCeti.Probability.HasSubexponentialMGF.hasSubWeibullMoments`.
- `ProbabilityTheory.hasSubWeibullMoments_id_rademacherMeasure`, `ProbabilityTheory.exists_hasSubWeibullMoments_id_gaussianReal`, `ProbabilityTheory.exists_hasSubWeibullMoments_id_weibullMeasure`, `ProbabilityTheory.not_hasSubWeibullMoments_of_not_integrable_abs_rpow`, `ProbabilityTheory.exists_not_hasSubWeibullMoments_of_not_integrable`.

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Vladimirova, Girard, Nguyen & Arbel 2020](https://doi.org/10.1002/sta4.318), *Sub-Weibull distributions: Generalizing sub-Gaussian and sub-Exponential properties to heavier tailed distributions*; [Kuchibhotla & Chakrabortty 2022](https://doi.org/10.1093/imaiai/iaac012), *Moving beyond sub-Gaussianity in high-dimensional statistics: applications in covariance estimation and linear regression*


### Sub-Weibull Polynomial Moments and Exponential Orlicz Quasi-Norms

`PaperLib.Probability.Moments.SubWeibullMomentsExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Moments/SubWeibullMomentsExt.lean) · 7 public theorems · 0 definitions · 400 lines

Universe-polymorphic probability foundations establishing the two-sided quantitative equivalence between polynomial $L^p$ moment growth and exponential $\psi_\alpha$ Orlicz quasi-norms on probability spaces, together with $L^p$ centering and sharpness witnesses under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.integrable_abs_rpow_of_memOrliczPsi`: integrability of $|X|^p$ ($p \ge 0$) for $X \in L^{\psi_\alpha}(\mu)$ ($\alpha > 0$).
- `ProbabilityTheory.rpow_integral_abs_rpow_le_of_memOrliczPsi`: quantitative $L^p$ moment bound $(\int |X|^p\,d\mu)^{1/p} \le 2 \alpha^{-1/\alpha} \|X\|_{\psi_\alpha} p^{1/\alpha}$ ($p \ge 1$).
- `ProbabilityTheory.memOrliczPsi_inv_nat_of_lp_moment_le`: membership $X \in L^{\psi_{1/d}}(\mu)$ from polynomial moment bounds $(\int |X|^p\,d\mu)^{1/p} \le M p^d$ ($d \ge 1$).
- `ProbabilityTheory.psiOrliczNorm_inv_nat_le_of_lp_moment_le`: quantitative Orlicz quasi-norm bound $\|X\|_{\psi_{1/d}} \le (2 e)^d M$.
- `ProbabilityTheory.rpow_integral_abs_sub_integral_rpow_le`: $L^p$ centering bound $(\int |Z - \int Z\,d\mu|^p\,d\mu)^{1/p} \le 2 (\int |Z|^p\,d\mu)^{1/p}$ ($p \ge 1$).
- `ProbabilityTheory.subWeibullMoments_rademacher_witness`: non-vacuity witness on the symmetric Rademacher distribution.
- `ProbabilityTheory.rpow_integral_abs_sub_integral_one_const_two_sharp`: asymptotic sharpness of the constant `2` in the $L^p$ centering inequality at $p = 1$.

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Vladimirova, Girard, Nguyen & Arbel 2020](https://doi.org/10.1002/sta4.318), *Sub-Weibull distributions: Generalizing sub-Gaussian and sub-Exponential properties to heavier tailed distributions*; [Kuchibhotla & Chakrabortty 2022](https://doi.org/10.1093/imaiai/iaac012), *Moving beyond sub-Gaussianity in high-dimensional statistics: applications in covariance estimation and linear regression*


### Sub-Weibull Random Vectors and Isotropic Random Vectors

`PaperLib.Probability.Moments.SubWeibullVector` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Moments/SubWeibullVector.lean) · 29 public theorems · 5 definitions · 463 lines

Theory of the directional exponential Orlicz quasi-norm $\|X\|_{\psi_\theta} = \sup_{\|a\| = 1} \|\langle X, a\rangle\|_{\psi_\theta}$ for random vectors taking values in a real inner product space, together with isotropic random vectors satisfying $\mathbb{E}[\langle Y, a\rangle^2] = \|a\|^2$ for all $a \in E$.

**Public declarations** (extracted from source; the module docstring lists none)

`eVecOrliczPsiNorm`, `vecOrliczPsiNorm`, `MemVecOrliczPsi`, `memVecOrliczPsi_iff`, `memVecOrliczPsi_iff_lt_top`, `vecOrliczPsiNorm_nonneg`, `eOrliczPsiNorm_inner_le_eVecOrliczPsiNorm`, `psiOrliczNorm_inner_le_vecOrliczPsiNorm`, `eOrliczPsiNorm_inner_le_norm_mul`, `MemVecOrliczPsi.memOrliczPsi_inner`, `psiOrliczNorm_inner_le_norm_mul`, `eVecOrliczPsiNorm_zero`, `vecOrliczPsiNorm_zero`, `eVecOrliczPsiNorm_neg`, `vecOrliczPsiNorm_neg`, `eVecOrliczPsiNorm_const_smul`, `vecOrliczPsiNorm_const_smul`, `eVecOrliczPsiNorm_congr_ae`, `vecOrliczPsiNorm_congr_ae`, `IsIsotropicVec`, `isIsotropicVec_iff`, `IsIsotropicVec.memLp_inner`, `IsIsotropicVec.integral_inner_sq`, `IsIsotropicVec.integral_inner_mul_inner`, `IsIsotropicVec.congr_ae`, `isIsotropicVec_rademacherVec`, `memVecOrliczPsi_rademacherVec`, `vecOrliczPsiNorm_rademacherVec_pos`, `exists_nontrivial_isIsotropicVec_memVecOrliczPsi`

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Kuchibhotla & Chakrabortty 2022](https://doi.org/10.1093/imaiai/iaac012), *Moving beyond sub-Gaussianity in high-dimensional statistics: applications in covariance estimation and linear regression*; [Vladimirova, Girard, Nguyen & Arbel 2020](https://doi.org/10.1002/sta4.318), *Sub-Weibull distributions: Generalizing sub-Gaussian and sub-Exponential properties to heavier tailed distributions*; [Koltchinskii & Lounici 2016](https://doi.org/10.3150/15-bej730), *Concentration inequalities and moment bounds for sample covariance operators*


### Subexponential ($\psi_1$) Moment Growth, Complex Directional Bounds, and Tail Integrability

`PaperLib.Probability.Moments.SubexponentialMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Moments/SubexponentialMoments.lean) · 13 public theorems · 0 definitions · 458 lines

Reusable moment and exponential-integrability estimates for $\psi_1$ subexponential random variables (`ProbabilityTheory.MemOrliczPsi 1`) on arbitrary probability spaces:

- $L^p$ membership of $|X|$ and integrability of $|X|^m$ for all $m \in \mathbb{N}$.
- Explicit factorial and linear-$m$ moment bounds: `∫ |X|^m ≤ (1 + 2 * m!) * ‖X‖_{ψ_1}^m` and `‖X‖_{L^m} ≤ 3 * m * ‖X‖_{ψ_1}` (`m ≥ 1`).
- Complex norm $\psi_1$ triangle control from real and imaginary parts, and directional $\psi_1$ moment bounds `∫ ‖Z‖^m ≤ (6 * m * τ)^m`.
- Real and complex directional exponential integrability `∫ exp(t * X) < ∞` (`|t| * ‖X‖_{ψ_1} < 1`) and `∫ exp(t * ‖Z‖) < ∞` (`t < (2 * τ)⁻¹`).
- Concrete positive and negative witnesses on `TauCeti.Probability.rademacherMeasure` and `ProbabilityTheory.paretoMeasure`.

**Main declarations**

- `ProbabilityTheory.memLp_abs_of_memOrliczPsi_one`, `ProbabilityTheory.integrable_abs_pow_of_memOrliczPsi_one`, `ProbabilityTheory.integral_abs_pow_le_factorial_mul_psiOrliczNorm_pow`, `ProbabilityTheory.integral_abs_pow_le_mul_psiOrliczNorm_pow`, `ProbabilityTheory.rpow_integral_abs_pow_le_mul_psiOrliczNorm`
- `ProbabilityTheory.memOrliczPsi_one_norm_of_re_im`, `ProbabilityTheory.integral_norm_pow_le_of_directional_psiOrliczNorm`
- `ProbabilityTheory.integrable_exp_mul_abs_of_memOrliczPsi_one`, `ProbabilityTheory.integrable_exp_mul_norm_of_memOrliczPsi_one`, `ProbabilityTheory.integrable_exp_mul_norm_of_directional_psiOrliczNorm`
- `ProbabilityTheory.rademacher_subexponential_moments_witness`, `ProbabilityTheory.rademacher_complex_directional_witness`, `ProbabilityTheory.pareto_not_memOrliczPsi_one_witness`

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Koltchinskii & Lounici 2016](https://doi.org/10.3150/15-bej730), *Concentration inequalities and moment bounds for sample covariance operators*; [Vladimirova, Girard, Nguyen & Arbel 2020](https://doi.org/10.1002/sta4.318), *Sub-Weibull distributions: Generalizing sub-Gaussian and sub-Exponential properties to heavier tailed distributions*


### Log-Subexponential Tails and Super-Polynomial Moment Growth

`PaperLib.Probability.Moments.SubexponentialTails` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Moments/SubexponentialTails.lean) · 14 public theorems · 2 definitions · 650 lines

Formalizes the equivalence between log-stretched subexponential tail decay and exponential-power moment growth for real random variables (Tao, *Topics in Random Matrix Theory*), together with its bridge to Vershynin subexponential MGFs (`TauCeti.Probability.HasSubexponentialMGF`) and concrete positive and negative witnesses:

1. **Predicates and equivalent characterizations**:
- `ProbabilityTheory.HasLogSubexponentialTail X P`: there exist $a, b > 0$ and $\beta > 1$ such that $P(|X| \ge t) \le a \exp(-b (\log t)^\beta)$ for all $t \ge 1$.
- `ProbabilityTheory.HasExpPowerMomentBound X P`: there exists $C > 0$ such that $\mathbb{E}[|X|^k] \le \exp(C k^C)$ for every positive integer $k \ge 1$ (proved equivalent to both the `lintegral` and Bochner `Integrable` + `integral` formulations).
2. **Main equivalence (`hasLogSubexponentialTail_iff_hasExpPowerMomentBound`)**:
- Forward direction: logarithmic shell decomposition on $[e^n, e^{n+1})$ yields a convergent geometric series after optimizing the shell cutoff $n \approx (2 k / b)^{1 / (\beta - 1)}$.
- Converse direction: Markov's inequality at optimized integer moment order $k = \lfloor (\log t / (2 C))^{1 / (C - 1)} \rfloor$ yields $\beta = 1 + 1 / (C - 1) > 1$.
3. **Bridge and separation witnesses**:
- Every `TauCeti.Probability.HasSubexponentialMGF` random variable has log-subexponential tails and exponential-power moment bounds.
- Positive witness: every almost-surely bounded random variable (in particular, a non-constant Bernoulli variable on `Bool`).
- Negative witness: $X(n) = 2^n$ under the fair geometric law on $\mathbb{N}$ has infinite first moment and satisfies neither predicate.

**Main declarations**

- `ProbabilityTheory.HasLogSubexponentialTail`, `ProbabilityTheory.hasLogSubexponentialTail_def`, `ProbabilityTheory.hasLogSubexponentialTail_iff`, `ProbabilityTheory.hasLogSubexponentialTail_iff_measureReal`.
- `ProbabilityTheory.HasExpPowerMomentBound`, `ProbabilityTheory.hasExpPowerMomentBound_def`, `ProbabilityTheory.hasExpPowerMomentBound_iff`, `ProbabilityTheory.hasExpPowerMomentBound_iff_integrable_integral`.
- `ProbabilityTheory.hasExpPowerMomentBound_of_hasLogSubexponentialTail`, `ProbabilityTheory.hasLogSubexponentialTail_of_hasExpPowerMomentBound`, `ProbabilityTheory.hasLogSubexponentialTail_iff_hasExpPowerMomentBound`.
- `TauCeti.Probability.HasSubexponentialMGF.hasLogSubexponentialTail`, `TauCeti.Probability.HasSubexponentialMGF.hasExpPowerMomentBound`.
- `ProbabilityTheory.hasLogSubexponentialTail_of_ae_bdd`, `ProbabilityTheory.exists_nontrivial_hasLogSubexponentialTail_witness`, `ProbabilityTheory.exists_nontrivial_not_hasLogSubexponentialTail_witness`.

**Sources**: [Tao 2012](https://doi.org/10.1090/gsm/132), *Topics in Random Matrix Theory*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Vladimirova, Girard, Nguyen & Arbel 2020](https://doi.org/10.1002/sta4.318), *Sub-Weibull distributions: Generalizing sub-Gaussian and sub-Exponential properties to heavier tailed distributions*; [Kuchibhotla & Chakrabortty 2022](https://doi.org/10.1093/imaiai/iaac012), *Moving beyond sub-Gaussianity in high-dimensional statistics: applications in covariance estimation and linear regression*


### Exponential Orlicz $\psi_2$/$\psi_1$ Product Calculus and Covariance-Adaptive Sub-Gaussian Vectors

`PaperLib.Probability.Moments.SubgaussianCovariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Moments/SubgaussianCovariance.lean) · 39 public theorems · 3 definitions · 1,026 lines

Flags: 1 formalization caveat

Reusable theory for exponential Orlicz $\psi_2$/$\psi_1$ quadratic and product calculus and covariance-adaptive sub-Gaussian random vectors in the sense of Koltchinskii–Lounici (2017):

1. **Orlicz $\psi_2$/$\psi_1$ square, product, sum, and moment calculus**: exact square identity `‖V^2‖_{ψ_1} = ‖V‖_{ψ_2}^2` (and Vershynin Lemma 5.14 bounds), Young-inequality product bound `‖U * V‖_{ψ_1} ≤ ‖U‖_{ψ_2} * ‖V‖_{ψ_2}`, exact $\psi_1$ triangle inequality without a factor of $2$ via `MeasureTheory.eLuxemburgNorm_add_le`, finite-sum $\psi_1$ subadditivity, and sharp second- and fourth-moment Orlicz bounds (`E[V^2] ≤ ‖V‖_{ψ_2}^2`, `E[W^2] ≤ 2 ‖W‖_{ψ_1}^2`, `E[V^4] ≤ 2 ‖V‖_{ψ_2}^4`).
2. **Vector $\psi_\alpha$-norm and covariance-adaptive sub-Gaussian random vectors**: `vecPsiOrliczNorm`, `IsSubgaussianCovVec`, covariance-matrix integral bridges for zero-mean $L^2$ vectors (`TauCeti.covMatrix`, quadratic form, and trace), and coordinate, squared-norm, norm, and fourth-moment bounds in terms of `TauCeti.covMatrix (μ.map X)` and its trace and `Matrix.intrinsicDim`.
3. **Nontrivial positive and negative witnesses**: a concrete scaled independent Rademacher vector `scaledRademacherVec` on `EuclideanSpace ℝ (Fin 2)` with positive-definite diagonal covariance $\mathrm{diag}(1, 4)$ and a Pareto heavy-tailed vector refuting `IsSubgaussianCovVec`.

**Main definitions**

- `ProbabilityTheory.vecPsiOrliczNorm`: directional $\psi_\alpha$ Orlicz norm of a random vector on `EuclideanSpace ℝ ι`.
- `ProbabilityTheory.IsSubgaussianCovVec`: Koltchinskii–Lounici covariance-adaptive $K$-sub-Gaussian random vector predicate.
- `ProbabilityTheory.scaledRademacherVec`: scaled two-dimensional Rademacher vector in `EuclideanSpace ℝ (Fin 2)`.

**Main results**

- Square, product, sum, and moment calculus: `ProbabilityTheory.eOrliczPsiNorm_one_sq_eq_sq_eOrliczPsiNorm_two`, `ProbabilityTheory.memOrliczPsi_one_sq_iff_memOrliczPsi_two`, `ProbabilityTheory.psiOrliczNorm_one_sq_eq_sq_psiOrliczNorm_two`, `ProbabilityTheory.psiOrliczNorm_two_sq_le_one_sq_and_le_two_mul`, `ProbabilityTheory.eOrliczPsiNorm_one_mul_le_mul_eOrliczPsiNorm_two`, `ProbabilityTheory.memOrliczPsi_one_mul_of_memOrliczPsi_two`, `ProbabilityTheory.psiOrliczNorm_one_mul_le_mul_psiOrliczNorm_two`, `ProbabilityTheory.eOrliczPsiNorm_one_add_le`, `ProbabilityTheory.memOrliczPsi_one_add`, `ProbabilityTheory.psiOrliczNorm_one_add_le`, `ProbabilityTheory.eOrliczPsiNorm_one_sum_le`, `ProbabilityTheory.memOrliczPsi_one_sum`, `ProbabilityTheory.psiOrliczNorm_one_sum_le`, `ProbabilityTheory.integral_sq_le_of_memOrliczPsi_two`, `ProbabilityTheory.integral_sq_le_of_memOrliczPsi_one`, `ProbabilityTheory.integral_pow_four_le_of_memOrliczPsi_two`.
- Vector $\psi_\alpha$-norm and covariance bridges: `ProbabilityTheory.vecPsiOrliczNorm_def`, `ProbabilityTheory.vecPsiOrliczNorm_nonneg`, `ProbabilityTheory.psiOrliczNorm_inner_le_vecPsiOrliczNorm_of_norm_eq_one`, `ProbabilityTheory.isSubgaussianCovVec_def`, `ProbabilityTheory.isSubgaussianCovVec_iff`, `ProbabilityTheory.covMatrix_map_apply_eq_integral_mul`, `ProbabilityTheory.integral_inner_sq_eq_quadForm_covMatrix`, `ProbabilityTheory.integral_norm_sq_eq_trace_covMatrix`.
- Sub-Gaussian vector moment and norm bounds: `ProbabilityTheory.IsSubgaussianCovVec.vecPsiOrliczNorm_two_le`, `ProbabilityTheory.IsSubgaussianCovVec.psiOrliczNorm_two_coord_le`, `ProbabilityTheory.IsSubgaussianCovVec.memOrliczPsi_one_norm_sq`, `ProbabilityTheory.IsSubgaussianCovVec.psiOrliczNorm_one_norm_sq_le`, `ProbabilityTheory.IsSubgaussianCovVec.psiOrliczNorm_one_norm_sq_le_intrinsicDim`, `ProbabilityTheory.IsSubgaussianCovVec.memOrliczPsi_two_norm`, `ProbabilityTheory.IsSubgaussianCovVec.psiOrliczNorm_two_norm_le`, `ProbabilityTheory.IsSubgaussianCovVec.integral_inner_pow_four_le`, `ProbabilityTheory.IsSubgaussianCovVec.integral_coord_pow_four_le`, `ProbabilityTheory.IsSubgaussianCovVec.integral_coord_sq_mul_sq_le`, `ProbabilityTheory.IsSubgaussianCovVec.integral_norm_pow_four_le`.
- Witnesses: `ProbabilityTheory.scaledRademacherVec_def`, `ProbabilityTheory.scaledRademacherVec_apply`, `ProbabilityTheory.exists_nontrivial_isSubgaussianCovVec_witness`, `ProbabilityTheory.exists_nontrivial_not_isSubgaussianCovVec_pareto_witness`.

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Rao & Ren 1991](https://openalex.org/W1599297873), *Theory of Orlicz Spaces*; [Koltchinskii & Lounici 2016](https://doi.org/10.3150/15-bej730), *Concentration inequalities and moment bounds for sample covariance operators*; [Hanson & Wright 1971](https://doi.org/10.1214/aoms/1177693335), *A Bound on Tail Probabilities for Quadratic Forms in Independent Random Variables*


### Sub-Gaussian Parameter, Gaussian Quadratic-Exponential Integrals, and Binary Variance Proxies

`PaperLib.Probability.Moments.SubgaussianParam` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Moments/SubgaussianParam.lean) · 52 public theorems · 4 definitions · 974 lines

Flags: 2 formalization caveats

Develops the optimal sub-Gaussian parameter via centered $B(\phi_2)$ seminorms, exact quadratic-exponential integrals and $\psi_2$ norms of Gaussian laws, Buldygin–Kozachenko Lemma 1.6 bounding $\mathbb{E}[\exp(t X^2)]$ under `HasSubgaussianMGF`, and the exact Buldygin–Moskvichova variance-proxy formula for centered asymmetric binary distributions.

**Main declarations**

- `ProbabilityTheory.subgaussianParam`, `ProbabilityTheory.rsubgaussianParam`, `ProbabilityTheory.subgaussianParam_le_iff`, `ProbabilityTheory.hasSubgaussianMGF_sub_integral_of_subgaussianParam_lt_top`, `ProbabilityTheory.integrable_of_subgaussianParam_lt_top`, `ProbabilityTheory.subgaussianParam_zero`, `ProbabilityTheory.rsubgaussianParam_zero`, `ProbabilityTheory.subgaussianParam_const`, `ProbabilityTheory.rsubgaussianParam_const`, `ProbabilityTheory.subgaussianParam_congr_ae`, `ProbabilityTheory.rsubgaussianParam_congr_ae`, `ProbabilityTheory.subgaussianParam_congr_identDistrib`, `ProbabilityTheory.rsubgaussianParam_congr_identDistrib`, `ProbabilityTheory.subgaussianParam_const_add`, `ProbabilityTheory.rsubgaussianParam_const_add`, `ProbabilityTheory.subgaussianParam_const_mul`, `ProbabilityTheory.rsubgaussianParam_const_mul`, `ProbabilityTheory.subgaussianParam_neg`, `ProbabilityTheory.rsubgaussianParam_neg`, `ProbabilityTheory.subgaussianParam_eq_zero_iff`.
- `ProbabilityTheory.eOrliczPsiNorm_two_le_coe_iff_lintegral`, `ProbabilityTheory.eOrliczPsiNorm_two_le_coe_iff_integral`, `ProbabilityTheory.lt_eOrliczPsiNorm_two_iff_lintegral`, `ProbabilityTheory.integral_exp_mul_sq_gaussianReal_zero`, `ProbabilityTheory.lintegral_exp_mul_sq_gaussianReal_zero_eq_top`, `ProbabilityTheory.eOrliczPsiNorm_two_id_gaussianReal_zero`, `ProbabilityTheory.eOrliczPsiNorm_two_id_gaussianReal_zero_one`, `ProbabilityTheory.psiOrliczNorm_two_id_gaussianReal_zero_one`, `ProbabilityTheory.subgaussianParam_id_gaussianReal`, `ProbabilityTheory.rsubgaussianParam_id_gaussianReal`, `ProbabilityTheory.subgaussianParam_id_rademacherMeasure`, `ProbabilityTheory.rsubgaussianParam_id_rademacherMeasure`.
- `ProbabilityTheory.lintegral_exp_mul_sq_le_of_hasSubgaussianMGF`, `ProbabilityTheory.integral_exp_mul_sq_le_of_hasSubgaussianMGF`, `ProbabilityTheory.eOrliczPsiNorm_two_le_of_hasSubgaussianMGF`, `ProbabilityTheory.eOrliczPsiNorm_two_sub_integral_le_subgaussianParam`.
- `ProbabilityTheory.binaryCenteredMeasure`, `ProbabilityTheory.binarySubgaussianCoeff`, `ProbabilityTheory.binarySubgaussianCoeff_pos`, `ProbabilityTheory.binaryCenteredMeasure_inv`, `ProbabilityTheory.binarySubgaussianCoeff_inv`, `ProbabilityTheory.mgf_id_binaryCenteredMeasure`, `ProbabilityTheory.isProbabilityMeasure_binaryCenteredMeasure`, `ProbabilityTheory.integral_id_binaryCenteredMeasure`, `ProbabilityTheory.integrable_exp_mul_id_binaryCenteredMeasure`, `ProbabilityTheory.exp_mgf_binaryCentered_le`, `ProbabilityTheory.subgaussianParam_id_binaryCenteredMeasure`, `ProbabilityTheory.rsubgaussianParam_id_binaryCenteredMeasure`, `ProbabilityTheory.exists_nontrivial_subgaussianParam_witness`.

**Sources**: [Buldygin & Kozachenko 2000](https://doi.org/10.1090/mmono/188), *Metric Characterization of Random Variables and Random Processes*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Buldygin & Kozachenko 1980](https://doi.org/10.1007/bf01087176), *Sub-Gaussian random variables*; [Buldygin & Moskvichova 2013](https://doi.org/10.1090/s0094-9000-2013-00887-4), *The sub-Gaussian norm of a binary random variable*; [Hoeffding 1963](https://doi.org/10.1080/01621459.1963.10500830), *Probability Inequalities for Sums of Bounded Random Variables*


### Two-Sided Centered Sub-Gaussian Tails, Moments, MGFs, and Norm Concentration

`PaperLib.Probability.Moments.SubgaussianTail` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Moments/SubgaussianTail.lean) · 41 public theorems · 1 definitions · 1,396 lines

This module develops the probability theory connecting explicit two-sided sub-Gaussian tail bounds (`ProbabilityTheory.HasCenteredSubgaussianTail`) to second and fourth moments, sub-Gaussian and squared sub-exponential moment-generating functions, and finite-dimensional Euclidean norm concentration:

1. **Centered sub-Gaussian tail predicate (`ProbabilityTheory.HasCenteredSubgaussianTail`)**: `0 < C`, `0 < σ`, `AEStronglyMeasurable X μ`, `∫ ω, X ω ∂μ = 0`, and two-sided real-valued tail decay `μ.real {ω | t < ±X ω} ≤ C * Real.exp (-t ^ 2 / (2 * σ ^ 2))` for all `t > 0`, with algebraic closure (`.neg`, `.const_mul`, `.mono`, `.congr_ae`), positive-threshold weak exceedance (`.measureReal_abs_ge_le` guarded by `0 < t` and `[IsFiniteMeasure μ]`), and layer-cake integrability (`.integrable`).
2. **Scalar 2nd and 4th moments via layer-cake**: `HasCenteredSubgaussianTail.integrable_sq`, `HasCenteredSubgaussianTail.integral_sq_le` (`≤ 4 * C * σ ^ 2`), `HasCenteredSubgaussianTail.memLp_four`, `HasCenteredSubgaussianTail.integrable_pow_four`, and `HasCenteredSubgaussianTail.integral_pow_four_le` (`≤ 32 * C * σ ^ 4`).
3. **Scalar tail to MGF and squared sub-exponential MGF**: extending the $\psi_2$-Orlicz tail bridge to positive thresholds (`t > 0`, valid for all `C > 0`), deriving `HasCenteredSubgaussianTail.hasSubgaussianMGF` with explicit variance proxy `18 * (1 + 2 * C) * (2 * σ ^ 2)` and `HasCenteredSubgaussianTail.hasSubexponentialMGF_sq` with parameter `3 * (√(1 + 2 * C) * √2 * σ) ^ 2`.
4. **Vector extensions via directional tails (`EuclideanSpace ℝ (Fin d)`)**: `isSubgaussianVec_of_directional_tail`, `integral_norm_sq_le_of_directional_tail`, `integral_norm_pow_four_le_of_directional_tail`, and $\varepsilon$-net norm concentration keeping the prefactor `C` outside the exponent (`measureReal_norm_gt_le_of_isCover_sphere`, `measureReal_norm_gt_le_euclideanSpace`, `measureReal_norm_gt_le_euclideanSpace_one`).
5. **Constructive positive and negative witnesses**: standard Gaussian (`gaussianReal 0 1`) with `(C, σ) = (1 / 2, 1)`, Dirac at `1`, and a nonzero constant witness.

**Main declarations**

- `ProbabilityTheory.HasCenteredSubgaussianTail`, `ProbabilityTheory.hasCenteredSubgaussianTail_def`, `ProbabilityTheory.hasCenteredSubgaussianTail_iff`, `ProbabilityTheory.HasCenteredSubgaussianTail.neg`, `ProbabilityTheory.HasCenteredSubgaussianTail.const_mul`, `ProbabilityTheory.HasCenteredSubgaussianTail.mono`, `ProbabilityTheory.HasCenteredSubgaussianTail.integrable`, `ProbabilityTheory.HasCenteredSubgaussianTail.measureReal_abs_gt_le`, `ProbabilityTheory.HasCenteredSubgaussianTail.measureReal_abs_ge_le`, `ProbabilityTheory.HasSubgaussianMGF.hasCenteredSubgaussianTail`.
- `ProbabilityTheory.HasCenteredSubgaussianTail.integrable_sq`, `ProbabilityTheory.HasCenteredSubgaussianTail.integral_sq_le`, `ProbabilityTheory.HasCenteredSubgaussianTail.memLp_four`, `ProbabilityTheory.HasCenteredSubgaussianTail.integrable_pow_four`, `ProbabilityTheory.HasCenteredSubgaussianTail.integral_pow_four_le`.
- `ProbabilityTheory.eLuxemburgNorm_expPowerYoung_two_le_of_pos_tail`, `ProbabilityTheory.hasSubexponentialMGF_of_nonneg_eLuxemburgNorm_expPowerYoung_one`, `ProbabilityTheory.HasCenteredSubgaussianTail.hasSubgaussianMGF`, `ProbabilityTheory.HasCenteredSubgaussianTail.hasSubexponentialMGF_sq`.
- `ProbabilityTheory.isSubgaussianVec_of_directional_tail`, `ProbabilityTheory.integral_norm_sq_le_of_directional_tail`, `ProbabilityTheory.integral_norm_pow_four_le_of_directional_tail`, `ProbabilityTheory.measureReal_norm_gt_le_of_isCover_sphere`, `ProbabilityTheory.measureReal_norm_gt_le_euclideanSpace`, `ProbabilityTheory.measureReal_norm_gt_le_euclideanSpace_one`.
- `ProbabilityTheory.hasCenteredSubgaussianTail_id_gaussianReal_zero_one`, `ProbabilityTheory.not_hasCenteredSubgaussianTail_dirac_one`, `ProbabilityTheory.not_hasCenteredSubgaussianTail_const_of_ne_zero`.

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Buldygin & Kozachenko 1980](https://doi.org/10.1007/bf01087176), *Sub-Gaussian random variables*; [Hanson & Wright 1971](https://doi.org/10.1214/aoms/1177693335), *A Bound on Tail Probabilities for Quadratic Forms in Independent Random Variables*; [Hoeffding 1963](https://doi.org/10.1080/01621459.1963.10500830), *Probability Inequalities for Sums of Bounded Random Variables*


### Trigonometric–Polynomial Moment Evaluation via Characteristic Function Derivatives

`PaperLib.Probability.Moments.TrigCharFun` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Moments/TrigCharFun.lean) · 44 public theorems · 6 definitions · 1,222 lines

This module establishes closed-form evaluation of mixed polynomial–trigonometric expectations in one and several dimensions via iterated derivatives and Fréchet derivatives of characteristic functions, together with exact trigonometric–polynomial evaluations for real Gaussian and uniform distributions.

**Main declarations**

- `ProbabilityTheory.TrigProdIdx`, `ProbabilityTheory.trigProdCoeff`, `ProbabilityTheory.trigProdFreq`, `ProbabilityTheory.trigProdFreqReal`: Euler-expansion index space, complex coefficients, and signed frequency vectors for finite products of cosine and sine powers.
- `Real.cos_pow_eq_sum_cexp`, `Real.sin_pow_eq_sum_cexp`, `Real.prod_cos_pow_mul_prod_sin_pow_eq_sum_cexp`, `Real.prod_cos_pow_mul_prod_sin_pow_real_eq_sum_cexp`: exact finite complex-exponential linearizations of trigonometric powers and multivariate trigonometric monomial products.
- `ProbabilityTheory.integral_pow_mul_cexp_eq_iteratedDeriv_charFun`, `ProbabilityTheory.integral_pow_mul_cexp_map_eq_iteratedDeriv_charFun`: one-dimensional polynomial–exponential expectations via `iteratedDeriv n (charFun μ) b`.
- `ProbabilityTheory.monomialDir`, `ProbabilityTheory.prod_inner_monomialDir`, `ProbabilityTheory.integral_prod_pow_mul_cexp_eq_iteratedFDeriv_charFun`, `ProbabilityTheory.integral_prod_pow_mul_cexp_map_eq_iteratedFDeriv_charFun`, `ProbabilityTheory.integral_indepFun_prod_pow_mul_cexp`: multivariate polynomial–exponential expectations via `iteratedFDeriv ℝ α.degree (charFun μ) b` and factorization under independence.
- `ProbabilityTheory.integrable_pow_mul_prod_trig`, `ProbabilityTheory.integral_pow_mul_prod_trig_eq_iteratedDeriv_charFun`, `ProbabilityTheory.integrable_prod_pow_mul_prod_trig`, `ProbabilityTheory.integral_prod_pow_mul_prod_trig_eq_iteratedFDeriv_charFun`: integrability and characteristic-function derivative formulas for mixed trigonometric–polynomial moments.
- `ProbabilityTheory.integral_cos_gaussianReal`, `ProbabilityTheory.integral_sin_gaussianReal`, `ProbabilityTheory.integral_cos_sq_gaussianReal`, `ProbabilityTheory.integral_sin_sq_gaussianReal`, `ProbabilityTheory.integral_cos_mul_sin_gaussianReal`, `ProbabilityTheory.integral_pow_three_gaussianReal`, `ProbabilityTheory.integral_pow_four_gaussianReal`: exact Gaussian trigonometric and raw moments.
- `ProbabilityTheory.integral_cos_uniformMeasure`, `ProbabilityTheory.integral_sin_uniformMeasure`, `ProbabilityTheory.integral_pow_odd_uniformMeasure_symm`, `ProbabilityTheory.integral_sq_uniformMeasure_symm`, `ProbabilityTheory.integral_pow_four_uniformMeasure_symm`, `ProbabilityTheory.integral_cos_uniformMeasure_symm`, `ProbabilityTheory.integral_sin_uniformMeasure_symm`, `ProbabilityTheory.integral_mul_cos_uniformMeasure_symm`, `ProbabilityTheory.integral_sq_mul_sin_uniformMeasure_symm`, `ProbabilityTheory.integral_mul_sin_uniformMeasure_symm`, `ProbabilityTheory.integral_sq_mul_cos_uniformMeasure_symm`, `ProbabilityTheory.integral_cos_sq_uniformMeasure_symm`: exact uniform trigonometric and mixed polynomial–trigonometric moments.
- `ProbabilityTheory.witness_charFun_deriv_gaussianReal`, `ProbabilityTheory.witness_charFun_deriv_uniformMeasure`, `ProbabilityTheory.witness_cauchyMeasure_not_integrable_id`: concrete non-vacuity and integrability-sharpness witnesses.

**Sources**: [Ushakov 1999](https://doi.org/10.1515/9783110935981), *Selected Topics in Characteristic Functions*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Feuerverger & Mureika 1977](https://doi.org/10.1214/aos/1176343742), *The Empirical Characteristic Function and Its Applications*; [Curtiss 1942](https://doi.org/10.1214/aoms/1177731541), *A Note on the Theory of Moment Generating Functions*


### Truncated First Moments, Shifted Tail Excess, and Global Measure Determinacy

`PaperLib.Probability.Moments.TruncatedFirstMoment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Moments/TruncatedFirstMoment.lean) · 39 public theorems · 3 definitions · 771 lines

Flags: 1 formalization caveat

Conditional set means (`condSetMean`), shifted upper-tail excess (`tailExcess`), homogeneous Volterra uniqueness, Navarro–Ruiz–Zoroa one-dimensional truncated first-moment determinacy across upper rays `[t, ∞)`, lower rays `(-∞, t]`, and moment-free compact intervals `[a, b]`, and the mixed-atom benchmark probability measure `mixedAtomUniformMeasure`.

**Main declarations**

- `ProbabilityTheory.condSetMean`, `ProbabilityTheory.tailExcess`, `ProbabilityTheory.eq_zero_of_setIntegral_Ioc_volterra`.
- `ProbabilityTheory.measure_Ici_eq_of_condSetMean_Ici_eq_below`, `ProbabilityTheory.eq_of_condSetMean_Ici_eq_of_iff`, `ProbabilityTheory.eq_of_condSetMean_Iic_eq_of_iff`, `ProbabilityTheory.eq_of_condSetMean_Icc_eq_of_iff`.
- `ProbabilityTheory.mixedAtomUniformMeasure`.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Navarro, Ruiz & Zoroa 1998](https://doi.org/10.1016/s0378-3758(97)00161-4), *A unified approach to characterization problems using conditional expectations*


### The Truncated Hamburger Moment Problem and Factorial Hankel Positivity

`PaperLib.Probability.Moments.TruncatedHamburger` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Moments/TruncatedHamburger.lean) · 23 public theorems · 4 definitions · 1,094 lines

This module develops the truncated Hamburger moment theorem on $\mathbb{R}$, factorial Hankel determinant positivity, and independent realization on atomless standard Borel probability spaces:

1. **Factorial Hankel factorization and positive definiteness**: the lower-triangular binomial-factorial matrix $L_{i, m} = \binom{i}{m}^2 (i - m)!$ yields the exact congruence $H_N((k!)_{k \ge 0}) = L \mathrm{diag}((m!)^2) L^{\mathsf{T}}$, proving $\det H_N((k!)) = \prod_{m=0}^{N-1} (m!)^2$ and strict positive definiteness via Sylvester's leading-minor criterion.
2. **Truncated Hamburger moment theorem**: a finite tuple $(x_1, \dots, x_n) \in \mathbb{R}^n$ is the moment sequence up to order $n$ of a Borel probability measure with finite $n$-th moment if and only if there exists a sequence $s : \mathbb{N} \to \mathbb{R}$ with $s_0 = 1$, $s_\ell = x_\ell$ ($1 \le \ell \le n$), and positive semidefinite Hankel matrix $H_{\lfloor n / 2 \rfloor + 2}(s)$ (equivalently, extending $(1, x_1, \dots, x_n)$ by one real parameter when $n$ is odd or two when $n$ is even).
3. **Independent realization and sharpness witnesses**: on any atomless standard Borel probability space, two truncated Hamburger moment tuples of order $n$ are realized by independent $L^n$ random variables, separated from non-moment tuples by factorial, `(0, 0, 0, 1)`, and `(2, 1)` witnesses.

**Main declarations**

- `MeasureTheory.factorialHankelL`, `MeasureTheory.factorialHankelL_def`, `MeasureTheory.factorialHankelL_apply`, `MeasureTheory.isLowerTriangular_factorialHankelL`, `MeasureTheory.det_factorialHankelL`, `MeasureTheory.factorialHankel_eq_mul_diagonal_mul_transpose`, `MeasureTheory.det_factorialHankel`, `MeasureTheory.hankelMatrix_factorial_eq_mul_diagonal_mul_transpose`, `MeasureTheory.det_hankelMatrix_factorial`, `MeasureTheory.posDef_hankelMatrix_factorial`.
- `MeasureTheory.hankelMatrix_congr`, `MeasureTheory.leadingPrincipalSubmatrix_hankelMatrix`.
- `ProbabilityTheory.IsTruncatedHamburgerMoment`, `ProbabilityTheory.isTruncatedHamburgerMoment_def`, `ProbabilityTheory.isTruncatedHamburgerMoment_iff`, `ProbabilityTheory.isTruncatedHamburgerMoment_zero`, `ProbabilityTheory.isTruncatedHamburgerMoment_mono`, `ProbabilityTheory.integrable_pow_of_memLp`.
- `ProbabilityTheory.exists_finset_supported_probabilityMeasure_of_isTruncatedHamburgerMoment`, `ProbabilityTheory.isTruncatedHamburgerMoment_implies_exists_posSemidef`, `ProbabilityTheory.exists_isTruncatedHamburgerMoment_of_posSemidef`, `ProbabilityTheory.isTruncatedHamburgerMoment_iff_exists_posSemidef`, `ProbabilityTheory.isTruncatedHamburgerMoment_iff_exists_fin_posSemidef`.
- `ProbabilityTheory.exists_indepFun_memLp_of_isTruncatedHamburgerMoment`, `ProbabilityTheory.exists_truncatedHamburger_witness`.

**Sources**: [Schmüdgen 2017](https://doi.org/10.1007/978-3-319-64546-9), *The Moment Problem*; [Shohat & Tamarkin 1943](https://doi.org/10.1090/surv/001), *The Problem of Moments*; [Lasserre 2009](https://doi.org/10.1142/p665), *Moments, Positive Polynomials and Their Applications*; [Curto & Fialkow 1996](https://doi.org/10.1090/memo/0568), *Solution of the truncated complex moment problem for flat data*; [Hamburger 1920](https://doi.org/10.1007/bf01457982), *Über eine Erweiterung des Stieltjesschen Momentenproblems*


### Truncated Compact-Interval Moment Matrices and Product Measure Extension

`PaperLib.Probability.Moments.TruncatedIntervalMoment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Moments/TruncatedIntervalMoment.lean) · 46 public theorems · 4 definitions · 884 lines

This module develops the truncated univariate moment problem on compact intervals $[a, b] \subset \mathbb{R}$ ($a < b$) and its multi-dimensional product-measure extension on compact boxes $\prod_{i} [a_i, b_i]$ (in particular $[-1, 1]^D$), bridging the degree-bounded Markov–Lukács theorem (`Optimization.SumOfSquares.mem_intervalSOSCone_iff`), Marcel Riesz's positive linear extension theorem (`riesz_extension`), Weierstrass polynomial density and bounded linear extension on $C([a, b], \mathbb{R})$, and the compact Riesz–Markov–Kakutani theorem (`LinearMap.exists_regular_integral_eq`):

1. **Polynomial-weighted truncated moment matrices (`truncMomentMatrix`)**: for a sequence $\mu : \mathbb{N} \to \mathbb{R}$, polynomial weight $g \in \mathbb{R}[X]$, and order $d \in \mathbb{N}$, the $(d + 1) \times (d + 1)$ symmetric matrix with $(i, j)$-entry $\sum_{k=0}^{\deg g} g_k \mu_{k + i + j}$, its quadratic form identity $c^{\mathsf{T}} M_d(\mu; g) c = L_\mu(g q^2)$, specialization to the Hankel matrix $M_d(\mu; 1) = H_{d+1}(\mu)$ and the localization matrix $M_d(\mu; 1 - X^2)_{i, j} = \mu_{i + j} - \mu_{i + j + 2}$, and positivity of $L_\mu$ on polynomials of degree at most $2d$ nonnegative on $[a, b]$.
2. **Positive polynomial extension and Weierstrass / BLT extension on $C([a, b], \mathbb{R})$**: the canonical polynomial evaluation map `polyToContinuousMapIcc` is injective for $a < b$ and has dense range in $C([a, b], \mathbb{R})$; every positive linear functional on degree-bounded polynomials extends via `riesz_extension` to a positive functional on $\mathbb{R}[X]$, which in turn extends uniquely by continuity (`LinearMap.extendOfNorm`) to a positive bounded linear functional on $C([a, b], \mathbb{R})$.
3. **Truncated compact-interval moment theorem (`exists_measure_Icc_trunc_moments_iff`)**: for $a < b$ and $d \in \mathbb{N}$, `IsTruncIntervalMomentPSD a b d μ` (that is, $M_d(\mu; 1) \succeq 0$ and, when $d \ge 1$, $M_{d-1}(\mu; (X - a)(b - X)) \succeq 0$) holds if and only if there exists a finite regular Borel measure $m$ on $\mathbb{R}$ supported on $[a, b]$ matching the moments $\int x^k\,dm(x) = \mu_k$ for all $k \le 2d$ (and hence all $k \le d$), with probability-measure specialization when $\mu_0 = 1$ and explicit $[-1, 1]$ forms using $1 - X^2$.
4. **Product-measure extension on compact boxes (`exists_pi_measure_box_of_isTruncIntervalMomentPSD`)**: combining one-dimensional representing probability measures via `Measure.pi` yields a regular Borel probability measure on $\mathbb{R}^D$ supported on $\prod_{i} [a_i, b_i]$ (in particular $[-1, 1]^D$) matching all product moments $\prod_{i} \mu_i(n_i)$ for $n_i \le 2d$.
5. **Sharpness and independence witnesses**: Dirac geometric moments satisfy the PSD criteria; $(1, 0, 2, 0, \dots)$ satisfies $M_1(\mu; 1) \succeq 0$ (and the degree-$0$ criterion without subtraction artifacts) while failing $M_0(\mu; 1 - X^2) \succeq 0$; $(1, 2, 1, 0, \dots)$ satisfies $M_0(\mu; 1 - X^2) \succeq 0$ while failing $M_1(\mu; 1) \succeq 0$.

**Main declarations**

- `MeasureTheory.truncMomentMatrix`, `MeasureTheory.truncMomentMatrix_def`, `MeasureTheory.truncMomentMatrix_apply`, `MeasureTheory.isSymm_truncMomentMatrix`, `MeasureTheory.isHermitian_truncMomentMatrix`, `MeasureTheory.truncMomentMatrix_one_eq_hankelMatrix`, `MeasureTheory.truncMomentMatrix_one_sub_X_sq_apply`, `MeasureTheory.dotProduct_mulVec_truncMomentMatrix`, `MeasureTheory.dotProduct_coeff_mulVec_truncMomentMatrix`, `MeasureTheory.posSemidef_truncMomentMatrix_iff`, `MeasureTheory.posSemidef_truncMomentMatrix_of_le`, `MeasureTheory.momentLinearMap_mul_isUniBoundedSOS_nonneg`.
- `MeasureTheory.IsTruncIntervalMomentPSD`, `MeasureTheory.isTruncIntervalMomentPSD_def`, `MeasureTheory.isTruncIntervalMomentPSD_iff`, `MeasureTheory.isTruncIntervalMomentPSD_negOne_one_iff`, `MeasureTheory.momentLinearMap_nonneg_of_mem_intervalSOSCone`, `MeasureTheory.momentLinearMap_nonneg_of_eval_nonneg_Icc`.
- `MeasureTheory.polyToContinuousMapIcc`, `MeasureTheory.polyToContinuousMapIcc_def`, `MeasureTheory.polyToContinuousMapIcc_apply`, `MeasureTheory.polyToContinuousMapIcc_injective`, `MeasureTheory.denseRange_polyToContinuousMapIcc`, `MeasureTheory.existsUnique_continuousLinearMap_Icc_of_bound`, `MeasureTheory.existsUnique_continuousLinearMap_Icc_of_nonneg`, `MeasureTheory.exists_positive_extension_polynomial_Icc`.
- `MeasureTheory.exists_measure_Icc_of_isTruncIntervalMomentPSD`, `MeasureTheory.posSemidef_truncMomentMatrix_of_measure_Icc`, `MeasureTheory.isTruncIntervalMomentPSD_of_measure_Icc`, `MeasureTheory.exists_measure_Icc_trunc_moments_iff`, `MeasureTheory.exists_measure_Icc_negOne_one_of_truncMomentMatrix_posSemidef`.
- `ProbabilityTheory.exists_isProbabilityMeasure_Icc_of_isTruncIntervalMomentPSD`, `ProbabilityTheory.exists_isProbabilityMeasure_Icc_negOne_one_of_truncMomentMatrix_posSemidef`, `ProbabilityTheory.exists_pi_measure_box_of_isTruncIntervalMomentPSD`, `ProbabilityTheory.exists_pi_measure_Icc_negOne_one_of_truncMomentMatrix_posSemidef`.
- `MeasureTheory.isTruncIntervalMomentPSD_pow`, `MeasureTheory.oneZeroTwoSeq`, `MeasureTheory.posSemidef_truncMomentMatrix_one_oneZeroTwoSeq`, `MeasureTheory.not_posSemidef_truncMomentMatrix_one_sub_X_sq_oneZeroTwoSeq`, `MeasureTheory.not_isTruncIntervalMomentPSD_oneZeroTwoSeq`, `MeasureTheory.isTruncIntervalMomentPSD_zero_oneZeroTwoSeq`, `MeasureTheory.posSemidef_truncMomentMatrix_one_sub_X_sq_oneTwoOneSeq`, `MeasureTheory.not_posSemidef_truncMomentMatrix_one_oneTwoOneSeq`, `MeasureTheory.not_isTruncIntervalMomentPSD_oneTwoOneSeq`.

**Sources**: [Schmüdgen 2017](https://doi.org/10.1007/978-3-319-64546-9), *The Moment Problem*; [Lasserre 2009](https://doi.org/10.1142/p665), *Moments, Positive Polynomials and Their Applications*; [Marshall 2008](https://doi.org/10.1090/surv/146), *Positive Polynomials and Sums of Squares*; [Curto & Fialkow 1996](https://doi.org/10.1090/memo/0568), *Solution of the truncated complex moment problem for flat data*; [Rogosinski 1958](https://doi.org/10.1098/rspa.1958.0062), *Moments of non-negative mass*; [Schmüdgen 1991](https://doi.org/10.1007/bf01446568), *The K-moment problem for compact semi-algebraic sets*


### Truncated Compact-Interval Moment Body and Euclidean Moment Denoising

`PaperLib.Probability.Moments.TruncatedMomentBody` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Moments/TruncatedMomentBody.lean) · 20 public theorems · 2 definitions · 309 lines

Flags: 1 formalization caveat

This module formalizes the truncated compact-interval moment body in `EuclideanSpace ℝ (Fin l)` and its Euclidean metric projection (moment denoising):

1. **Truncated moment body**: `ProbabilityTheory.truncatedMomentBody l a b` consisting of all vectors `m ∈ EuclideanSpace ℝ (Fin l)` realized as `(∫ x, x ^ (j + 1) ∂ν)_{j < l}` by a Borel probability measure `ν : ProbabilityMeasure ℝ` concentrated on `Set.Icc a b`, studied in terms of the canonical moment curve `EuclideanSpace.momentCurve l` sending `x : ℝ` to `(x ^ 1, x ^ 2, ..., x ^ l) ∈ EuclideanSpace ℝ (Fin l)`.
2. **Geometric structure**: point-mass membership (`momentCurve_mem_truncatedMomentBody`), nonemptiness for `a ≤ b` (`nonempty_truncatedMomentBody`), convexity (`convex_truncatedMomentBody`), Carathéodory / Richter–Rogosinski identification `truncatedMomentBody l a b = convexHull ℝ (EuclideanSpace.momentCurve l '' Set.Icc a b)` (`truncatedMomentBody_eq_convexHull_momentCurve`), compactness (`isCompact_truncatedMomentBody`), and closedness (`isClosed_truncatedMomentBody`).
3. **Euclidean moment projection and denoising**: `ProbabilityTheory.truncatedMomentProj l a b m` defined as `Optimization.metricProj (truncatedMomentBody l a b) m`, together with feasibility, fixed-point characterization, idempotence, distance attainment, variational inequality, `1`-Lipschitz non-expansiveness, and the Pythagorean denoising error bound `‖P m - m_true‖ ^ 2 ≤ ‖m - m_true‖ ^ 2 - ‖m - P m‖ ^ 2` (in both Euclidean norm and coordinate sum-of-squares form).

**Main declarations**

- `ProbabilityTheory.truncatedMomentBody`, `ProbabilityTheory.truncatedMomentBody_def`, `ProbabilityTheory.mem_truncatedMomentBody_iff`.
- `ProbabilityTheory.momentCurve_mem_truncatedMomentBody`, `ProbabilityTheory.nonempty_truncatedMomentBody`, `ProbabilityTheory.convex_truncatedMomentBody`, `ProbabilityTheory.truncatedMomentBody_eq_convexHull_momentCurve`, `ProbabilityTheory.isCompact_truncatedMomentBody`, `ProbabilityTheory.isClosed_truncatedMomentBody`.
- `ProbabilityTheory.truncatedMomentProj`, `ProbabilityTheory.truncatedMomentProj_def`, `ProbabilityTheory.truncatedMomentProj_mem`, `ProbabilityTheory.truncatedMomentProj_eq_self`, `ProbabilityTheory.truncatedMomentProj_eq_self_iff`, `ProbabilityTheory.truncatedMomentProj_idem`, `ProbabilityTheory.truncatedMomentProj_norm_sub_eq_infDist`, `ProbabilityTheory.truncatedMomentProj_eq_iff_inner_le_zero`, `ProbabilityTheory.truncatedMomentProj_nonexpansive`, `ProbabilityTheory.truncatedMomentProj_pythagorean_le`, `ProbabilityTheory.truncatedMomentProj_sum_sq_le`.

**Sources**: [Simon 2011](https://doi.org/10.1017/cbo9780511910135), *Convexity*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Schmüdgen 2017](https://doi.org/10.1007/978-3-319-64546-9), *The Moment Problem*; [Rogosinski 1958](https://doi.org/10.1098/rspa.1958.0062), *Moments of non-negative mass*; [Winkler 1988](https://doi.org/10.1287/moor.13.4.581), *Extreme Points of Moment Sets*


### Truncated Sub-Gaussian Orlicz Norms

`PaperLib.Probability.Moments.TruncatedPsiNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Moments/TruncatedPsiNorm.lean) · 49 public theorems · 4 definitions · 933 lines

Flags: 2 formalization caveats

This module develops the truncated sub-Gaussian Orlicz profile and Luxemburg norm theory of finite moment order `r ≥ 2`, `Ψ_r(x) = ∑ j ∈ Finset.Icc 1 ⌊r / 2⌋₊, x ^ (2 * j) / j!`, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Truncated profile**: symmetry, nonnegativity, argument and order monotonicity, continuity, measurability, single-term lower bounds, domination by the full sub-Gaussian profile `psiOrlicz 2`, and the `r = 2` reduction `psiTrunc 2 x = x ^ 2`.
2. **Truncated Orlicz gauge and modular attainment**: extended and real-valued gauges `ePsiTruncNorm` and `psiTruncNorm`, membership predicate `MemPsiTrunc`, almost-everywhere congruence and monotonicity, order monotonicity, positive homogeneity, domination by `eOrliczPsiNorm 2`, and unit-ball modular attainment via monotone convergence.
3. **Polynomial `L^p` moment bounds and mixture tail inequalities**: even integer moments, `L^p`-norm and `MemLp` bounds for `2 ≤ p ≤ 2 * ⌊r / 2⌋₊`, and two-regime sub-Gaussian/sub-exponential mixture tail inequalities.
4. **Non-vacuity and separation witnesses**: boundedness of the symmetric Rademacher law and a geometric law separating `MemPsiTrunc 2` from `MemOrliczPsi 2`.

**Main definitions**

- `ProbabilityTheory.psiTrunc`: the degree-truncated sub-Gaussian Orlicz profile `Ψ_r`.
- `ProbabilityTheory.ePsiTruncNorm`: the `ℝ≥0∞`-valued Luxemburg gauge associated with `psiTrunc`.
- `ProbabilityTheory.psiTruncNorm`: the `ℝ`-valued truncated Orlicz norm `(ePsiTruncNorm r X μ).toReal`.
- `ProbabilityTheory.MemPsiTrunc`: membership in the truncated Orlicz space (`ePsiTruncNorm r X μ ≠ ⊤`).

**Main results**

- `ProbabilityTheory.psiTrunc_zero`, `ProbabilityTheory.psiTrunc_nonneg`, `ProbabilityTheory.psiTrunc_neg`, `ProbabilityTheory.psiTrunc_abs`, `ProbabilityTheory.psiTrunc_mono`, `ProbabilityTheory.psiTrunc_mono_order`, `ProbabilityTheory.continuous_psiTrunc`, `ProbabilityTheory.measurable_psiTrunc`, `ProbabilityTheory.div_factorial_le_psiTrunc`, `ProbabilityTheory.psiTrunc_le_psiOrlicz_two`, `ProbabilityTheory.psiTrunc_two`: basic properties of `psiTrunc`.
- `ProbabilityTheory.ePsiTruncNorm_le_eOrliczPsiNorm_two`, `ProbabilityTheory.memPsiTrunc_of_memOrliczPsi_two`, `ProbabilityTheory.lintegral_psiTrunc_div_le_one_of_le`, `ProbabilityTheory.ePsiTruncNorm_le_coe_iff`, `ProbabilityTheory.lintegral_psiTrunc_div_psiTruncNorm_le_one`, `ProbabilityTheory.ePsiTruncNorm_le_ofReal_iff`, `ProbabilityTheory.ePsiTruncNorm_const_mul`, `ProbabilityTheory.psiTruncNorm_const_mul`, `ProbabilityTheory.memPsiTrunc_const_mul`: gauge properties, positive homogeneity, and modular attainment.
- `ProbabilityTheory.lintegral_abs_pow_two_mul_le_of_ePsiTruncNorm_le`, `ProbabilityTheory.lintegral_abs_pow_two_mul_le_pow_of_ePsiTruncNorm_le`, `ProbabilityTheory.integral_abs_rpow_le_of_ePsiTruncNorm_le`, `ProbabilityTheory.rpow_integral_abs_rpow_le_of_ePsiTruncNorm_le`, `ProbabilityTheory.memLp_of_ePsiTruncNorm_le`, `ProbabilityTheory.exists_rpow_integral_abs_rpow_le_of_ePsiTruncNorm_le`: polynomial `L^p` moment bounds up to order `2 * ⌊r / 2⌋₊`.
- `ProbabilityTheory.measureReal_abs_ge_le_of_ePsiTruncNorm_le`, `ProbabilityTheory.exists_measureReal_abs_ge_le_of_ePsiTruncNorm_le`: two-regime sub-Gaussian/sub-exponential mixture tail inequalities.
- `ProbabilityTheory.ePsiTruncNorm_rademacherMeasure_le`, `ProbabilityTheory.exists_memPsiTrunc_two_not_memOrliczPsi_two`: Rademacher non-vacuity and geometric separation from `L^{ψ_2}`.

**Sources**: [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Rao & Ren 1991](https://openalex.org/W1599297873), *Theory of Orlicz Spaces*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Pisier 1983](https://doi.org/10.1007/bfb0061891), *Some applications of the metric entropy condition to harmonic analysis*; [Kuchibhotla & Chakrabortty 2022](https://doi.org/10.1093/imaiai/iaac012), *Moving beyond sub-Gaussianity in high-dimensional statistics: applications in covariance estimation and linear regression*; [Vladimirova, Girard, Nguyen & Arbel 2020](https://doi.org/10.1002/sta4.318), *Sub-Weibull distributions: Generalizing sub-Gaussian and sub-Exponential properties to heavier tailed distributions*


### Total-Variation Covariance Bounds, Conditional Independence, and Inhomogeneous Dobrushin Decay

`PaperLib.Probability.Moments.TvCovariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Moments/TvCovariance.lean) · 33 public theorems · 1 definitions · 939 lines

Flags: 1 formalization caveat

This module develops total-variation integral and mixture bounds, total-variation covariance bounds via regular conditional distributions, conditional-independence law decompositions and conditional total-variation bounds, time-inhomogeneous Markov kernel composition with Dobrushin contraction, and concrete sharpness and contraction witnesses:

1. **Total-Variation Integral Bounds**: variational upper bounds for bounded measurable and `AEStronglyMeasurable` functions under `MeasureTheory.tvDist`, diameter-halved centering bounds on `Set.Icc a b` for equal-mass finite measures, and normalized `[0, 1]` total-variation bounds.
2. **Markov Kernel Mixture Total-Variation Bounds**: convexity of `MeasureTheory.etvDist` and `MeasureTheory.tvDist` under composition with Markov kernels (`κ ∘ₘ μ` vs `η ∘ₘ μ`), almost everywhere uniform bounds, and constant-kernel specializations (`κ ∘ₘ μ` vs `ν`).
3. **Total-Variation Control of Covariance via Regular Conditional Distributions**: covariance factorization `cov[X, Y; P] = P[X * Y] - P[X] * P[Y]` for `X ∈ L^∞, Y ∈ L^1` without an `L^2` moment assumption on `Y`, and resulting bounds on `|cov[g ∘ U, h ∘ V; P]|` in terms of `tvDist (condDistrib U V P (V ω)) (P.map U)` and `∫ ω, |h (V ω)| ∂P`.
4. **Conditional Independence Law Decomposition**: conditional-expectation representations of `P.real (A ∩ B)` and `(P[|B]).real A` under `ProbabilityTheory.CondIndep`, countable fiber total-probability decompositions under `ProbabilityTheory.CondIndepSet`, disintegration `(P[|V ⁻¹' B]).map U = condDistrib U Z P ∘ₘ (P[|V ⁻¹' B]).map Z` under `U ⟂ᵢ[Z, hZ; P] V`, and resulting total-variation bounds for conditioned laws.
5. **Time-Inhomogeneous Markov Kernel Composition & Dobrushin Decay**: time-ordered composition `ProbabilityTheory.inhomogCompKernel κ a b`, Chapman–Kolmogorov semigroup identity, Dobrushin ergodic-coefficient product bounds, and exponential total-variation contraction.
6. **Concrete Sharpness and Contraction Witnesses**: symmetric Rademacher witness on `Bool` attaining exact equality in the conditional-distribution covariance bound (and refuting the factor-`1/2`-dropped formula), and a genuinely time-inhomogeneous Markov family on `Bool` exhibiting exponential contraction at rate `(1 / 2) ^ n`.

**Main declarations**

- `ProbabilityTheory.abs_integral_sub_le_bound_mul_tvDist_of_aestronglyMeasurable`, `ProbabilityTheory.abs_integral_sub_le_bound_mul_tvDist`, `ProbabilityTheory.abs_integral_sub_le_half_diam_mul_tvDist`, `ProbabilityTheory.abs_integral_sub_le_two_mul_probTvDist`: bounded-function integral differences controlled by `tvDist`.
- `ProbabilityTheory.etvDist_comp_le_lintegral`, `ProbabilityTheory.tvDist_comp_le_of_ae_tvDist_le`, `ProbabilityTheory.tvDist_comp_le_integral`, `ProbabilityTheory.etvDist_comp_const_le_lintegral`, `ProbabilityTheory.tvDist_comp_le_of_ae_tvDist_const_le`, `ProbabilityTheory.tvDist_comp_const_le_integral`: Markov kernel mixture total-variation bounds.
- `ProbabilityTheory.covariance_eq_sub_of_bdd_left`, `ProbabilityTheory.abs_covariance_comp_le_of_ae_tvDist_condDistrib_le`, `ProbabilityTheory.abs_covariance_comp_le_of_ae_tvDist_condDistrib_mem_Icc_le`, `ProbabilityTheory.abs_covariance_comp_le_of_ae_probTvDist_le`, `ProbabilityTheory.abs_covariance_comp_le_of_forall_tvDist_condDistrib_condDistrib_le`: total-variation bounds on `|cov[g ∘ U, h ∘ V; P]|` via `condDistrib`.
- `ProbabilityTheory.measureReal_inter_eq_setIntegral_condExp_of_condIndep`, `ProbabilityTheory.cond_apply_eq_integral_condExp_of_condIndep`, `ProbabilityTheory.cond_apply_eq_tsum_cond_mul_of_countable`, `ProbabilityTheory.cond_real_apply_eq_tsum_cond_mul_of_countable`, `ProbabilityTheory.cond_map_eq_condDistrib_comp_of_condIndepFun`, `ProbabilityTheory.tvDist_cond_le_of_condIndep_of_ae_tvDist_le`, `ProbabilityTheory.tvDist_cond_le_of_condIndep_of_forall_tvDist_le`: conditional-independence law decompositions and total-variation bounds.
- `ProbabilityTheory.inhomogCompKernel`, `ProbabilityTheory.inhomogCompKernel_comp`, `ProbabilityTheory.dobrushinCoeff_inhomogCompKernel_le`, `ProbabilityTheory.tvDist_inhomogCompKernel_comp_le`, `ProbabilityTheory.tvDist_inhomogCompKernel_apply_le`: time-inhomogeneous Markov kernel composition and Dobrushin contraction.
- `ProbabilityTheory.exists_bool_rademacher_tvCovariance_sharpness`, `ProbabilityTheory.exists_bool_inhomog_markov_tvDist_contraction`: concrete sharpness and contraction witnesses on `Bool`.

**Sources**: [Meyn & Tweedie 1993](https://doi.org/10.1007/978-1-4471-3267-7), *Markov Chains and Stochastic Stability*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Dobrushin 1956](https://doi.org/10.1137/1101006), *Central Limit Theorem for Nonstationary Markov Chains. I*; [Dawid 1979](https://doi.org/10.1111/j.2517-6161.1979.tb01052.x), *Conditional Independence in Statistical Theory*


### Open-Interval Moment-Generating and Two-Sided Laplace Uniqueness

`PaperLib.Probability.Moments.TwoSidedLaplace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Moments/TwoSidedLaplace.lean) · 7 public theorems · 0 definitions · 312 lines

Uniqueness of probability laws from coincidence and finiteness of moment-generating functions (and two-sided Laplace transforms) on an arbitrary nonempty open interval `(a, b) ⊆ ℝ` not necessarily containing `0` (Mukherjea, Rao, and Suen, 2006).

**Main declarations**

- `ProbabilityTheory.integrable_exp_mul_tilted_mul_iff`: exponential integrability under Esscher tilting shifts the parameter by `θ`.
- `ProbabilityTheory.mgf_tilted_mul`: moment-generating function under Esscher tilting equals `mgf X μ (θ + t) / mgf X μ θ`.
- `ProbabilityTheory.eqOn_complexMGF_of_mgf_eqOn_Ioo`: analytic continuation of MGF equality from an open interval `(a, b)` to the open vertical strip `{z : ℂ | z.re ∈ Set.Ioo a b}`.
- `MeasureTheory.Measure.ext_of_mgf_eqOn_Ioo`: coincidence of finite MGFs on any nonempty open interval `(a, b)` implies equality of pushforward laws `μ.map X = μ'.map Y`.
- `ProbabilityTheory.identDistrib_of_mgf_eqOn_Ioo`: open-interval MGF uniqueness in `IdentDistrib` form.
- `ProbabilityTheory.integrable_exp_mul_expMeasure_iff`: exponential integrability under `expMeasure r` holds iff `t < r`.

**Sources**: [Schiff 1999](https://doi.org/10.1007/978-0-387-22757-3), *The Laplace Transform*; [Brown 1986](https://doi.org/10.1214/lnms/1215466757), *Fundamentals of statistical exponential families with applications in statistical decision theory*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Mukherjea, Rao & Suen 2006](https://doi.org/10.1016/j.spl.2005.12.026), *A note on moment generating functions*; [Curtiss 1942](https://doi.org/10.1214/aoms/1177731541), *A Note on the Theory of Moment Generating Functions*


### Centered Uniform Cube Moments and Rank-One Perturbation Expectations

`PaperLib.Probability.Moments.UniformCube` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Moments/UniformCube.lean) · 22 public theorems · 3 definitions · 684 lines

Univariate and product-cube moment calculus for symmetric centered uniform laws on `[-Δ / 2, Δ / 2]^n` and trace moment identities for symmetric rank-one outer-product perturbations `v vᵀ - (v + ε)(v + ε)ᵀ`, together with finite-dimensional non-vacuity and separation checks:

1. **Univariate centered uniform law**: `PaperLib.ProbabilityTheory.centeredUniformMeasure Δ` on `Set.Ioc (-Δ / 2) (Δ / 2)`, probability measure instance for `0 < Δ`, power integrability for all `k : ℕ`, and exact raw moments of orders `1`, `2`, `3`, and `4` (`0`, `Δ ^ 2 / 12`, `0`, `Δ ^ 4 / 80`).
2. **Centered uniform cube measure**: `PaperLib.ProbabilityTheory.centeredUniformCubeMeasure n Δ` on `Fin n → ℝ`, coordinate means and second-moment orthogonality, linear-form second moment `(Δ ^ 2 / 12) * (v ⬝ᵥ v)`, cubic radial-linear orthogonality `E[(ε ⬝ᵥ ε) (v ⬝ᵥ ε)] = 0`, and quartic Euclidean norm moment `E[(ε ⬝ᵥ ε)^2] = (n / 80 + n * (n - 1) / 144) * Δ ^ 4`.
3. **Rank-one outer-product perturbations**: `PaperLib.ProbabilityTheory.rankOnePerturb v ε`, symmetry, deterministic trace expansion of `(rankOnePerturb v ε)^2`, entrywise expectation `-(Δ ^ 2 / 12) I_n`, expected squared Frobenius trace `E[tr((rankOnePerturb v ε)^2)]`, unit-vector specialization, and independent two-cube cross-moment `E[tr(rankOnePerturb v₁ ε₁ * rankOnePerturb v₂ ε₂)]`.

**Main definitions**

- `PaperLib.ProbabilityTheory.centeredUniformMeasure`: univariate centered uniform law on `Set.Ioc (-Δ / 2) (Δ / 2)`.
- `PaperLib.ProbabilityTheory.centeredUniformCubeMeasure`: `n`-fold product centered uniform measure on `Fin n → ℝ`.
- `PaperLib.ProbabilityTheory.rankOnePerturb`: symmetric rank-one outer-product perturbation `v vᵀ - (v + ε)(v + ε)ᵀ`.

**Main results**

- `PaperLib.ProbabilityTheory.centeredUniformMeasure_def`, `PaperLib.ProbabilityTheory.isFiniteMeasure_centeredUniformMeasure`, `PaperLib.ProbabilityTheory.isProbabilityMeasure_centeredUniformMeasure`, `PaperLib.ProbabilityTheory.integrable_pow_centeredUniformMeasure`, `PaperLib.ProbabilityTheory.integral_id_centeredUniformMeasure`, `PaperLib.ProbabilityTheory.integral_sq_centeredUniformMeasure`, `PaperLib.ProbabilityTheory.integral_cube_centeredUniformMeasure`, `PaperLib.ProbabilityTheory.integral_pow_four_centeredUniformMeasure`: univariate centered uniform measure API, power integrability, and exact raw moments up to order four.
- `PaperLib.ProbabilityTheory.centeredUniformCubeMeasure_def`, `PaperLib.ProbabilityTheory.isFiniteMeasure_centeredUniformCubeMeasure`, `PaperLib.ProbabilityTheory.isProbabilityMeasure_centeredUniformCubeMeasure`, `PaperLib.ProbabilityTheory.integral_eval_centeredUniformCubeMeasure`, `PaperLib.ProbabilityTheory.integral_eval_mul_eval_centeredUniformCubeMeasure`, `PaperLib.ProbabilityTheory.integral_dotProduct_sq_centeredUniformCubeMeasure`, `PaperLib.ProbabilityTheory.integral_normSq_mul_dotProduct_centeredUniformCubeMeasure`, `PaperLib.ProbabilityTheory.integral_normSq_sq_centeredUniformCubeMeasure`: product-cube measure API, coordinate moments, linear-form variance, cubic radial-linear orthogonality, and quartic norm moment.
- `PaperLib.ProbabilityTheory.rankOnePerturb_def`, `PaperLib.ProbabilityTheory.rankOnePerturb_apply`, `PaperLib.ProbabilityTheory.isSymm_rankOnePerturb`, `PaperLib.ProbabilityTheory.trace_rankOnePerturb_mul_self`, `PaperLib.ProbabilityTheory.integral_rankOnePerturb_apply`, `PaperLib.ProbabilityTheory.integral_trace_rankOnePerturb_sq`, `PaperLib.ProbabilityTheory.integral_trace_rankOnePerturb_sq_of_unit`, `PaperLib.ProbabilityTheory.integral_trace_rankOnePerturb_mul`: rank-one outer-product perturbation symmetry, squared trace identity, entrywise expectation, Frobenius trace moment, and independent cross-moment.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*


### Isometry Invariance, Moments, and Concentration on the Unit Sphere

`PaperLib.Probability.Moments.UniformSphere` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Moments/UniformSphere.lean) · 36 public theorems · 4 definitions · 953 lines

This module develops orthogonal, permutation, and sign-reflection invariance for the uniform probability measure `TauCeti.Probability.uniformSphereMeasure` on unit spheres, compactness-based Bochner integrability of continuous observables, exact second and fourth coordinate moments on `EuclideanSpace ℝ ι`, strict domination and polar concentration of higher even-power moments, and existence of strictly positive, bounded, coordinate-even continuous densities matching arbitrary strictly positive second-moment profiles.

**Main declarations**

- `ProbabilityTheory.sphereMeasurableEquiv`, `ProbabilityTheory.sphereMeasurableEquiv_def`, `ProbabilityTheory.coe_sphereMeasurableEquiv_apply`, `ProbabilityTheory.coe_sphereMeasurableEquiv_symm_apply`, `ProbabilityTheory.continuous_sphereMeasurableEquiv`, `ProbabilityTheory.map_sphereMeasurableEquiv_uniformSphereMeasure`, `ProbabilityTheory.integral_sphereMeasurableEquiv_uniformSphereMeasure`: restriction of a real linear isometric equivalence to a measurable equivalence of unit spheres, preserving `uniformSphereMeasure` and Bochner integrals of arbitrary observables.
- `ProbabilityTheory.spherePermEquiv`, `ProbabilityTheory.spherePermEquiv_def`, `ProbabilityTheory.spherePermEquiv_apply`, `ProbabilityTheory.spherePermEquiv_symm_apply`, `ProbabilityTheory.continuous_spherePermEquiv`, `ProbabilityTheory.map_spherePermEquiv_uniformSphereMeasure`, `ProbabilityTheory.integral_spherePermEquiv_uniformSphereMeasure`: coordinate permutation invariance on `Metric.sphere (0 : EuclideanSpace ℝ ι) 1`.
- `ProbabilityTheory.signLinearIsometryEquiv`, `ProbabilityTheory.signLinearIsometryEquiv_def`, `ProbabilityTheory.signLinearIsometryEquiv_apply`, `ProbabilityTheory.signLinearIsometryEquiv_symm_apply`, `ProbabilityTheory.sphereSignEquiv`, `ProbabilityTheory.sphereSignEquiv_def`, `ProbabilityTheory.sphereSignEquiv_apply`, `ProbabilityTheory.sphereSignEquiv_symm_apply`, `ProbabilityTheory.continuous_sphereSignEquiv`, `ProbabilityTheory.map_sphereSignEquiv_uniformSphereMeasure`, `ProbabilityTheory.integral_sphereSignEquiv_uniformSphereMeasure`: coordinate sign-reflection invariance on `Metric.sphere (0 : EuclideanSpace ℝ ι) 1`.
- `ProbabilityTheory.isOpenPosMeasure_uniformSphereMeasure`, `ProbabilityTheory.integrable_of_continuous_uniformSphereMeasure`: open-set positivity and Bochner integrability of every continuous observable on `Metric.sphere (0 : E) 1`.
- `ProbabilityTheory.integral_sq_eval_uniformSphereMeasure`, `ProbabilityTheory.integral_mul_eval_uniformSphereMeasure_of_ne`, `ProbabilityTheory.integral_pow_four_eval_uniformSphereMeasure`, `ProbabilityTheory.integral_sq_mul_sq_eval_uniformSphereMeasure_of_ne`: exact second and fourth coordinate moments `1 / d`, `0`, `3 / (d * (d + 2))`, and `1 / (d * (d + 2))`.
- `ProbabilityTheory.integral_pow_even_eval_pos_uniformSphereMeasure`, `ProbabilityTheory.integral_pow_even_mul_sq_lt_uniformSphereMeasure`, `ProbabilityTheory.tendsto_ratio_pow_even_mul_sq_uniformSphereMeasure`: positivity, strict domination, and asymptotic polar concentration of higher even-power spherical moments.
- `ProbabilityTheory.exists_pos_continuous_even_integral_mul_sq_eq`: existence of a strictly positive, bounded, coordinate-even continuous weight `η` matching any strictly positive vector `C : ι → ℝ` via `∫ u, η u * (u.val i) ^ 2 ∂uniformSphereMeasure (EuclideanSpace ℝ ι) = C i`.
- `ProbabilityTheory.integral_sq_eval_uniformSphereMeasure_fin_two`, `ProbabilityTheory.integral_pow_four_eval_uniformSphereMeasure_fin_two`, `ProbabilityTheory.integral_sq_mul_sq_eval_uniformSphereMeasure_fin_two`, `ProbabilityTheory.exists_pos_continuous_even_integral_mul_sq_eq_fin_two`, `ProbabilityTheory.exists_pos_continuous_even_integral_mul_sq_eq_fin_two_three_one`: concrete low-dimensional witnesses on `Fin 2`.

**Sources**: [Fang, Kotz & Ng 1990](https://doi.org/10.1007/978-1-4899-2937-2), *Symmetric Multivariate and Related Distributions*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Folland 2001](https://doi.org/10.1080/00029890.2001.11919774), *How to Integrate A Polynomial Over A Sphere*; [Cambanis, Huang & Simons 1981](https://doi.org/10.1016/0047-259x(81)90082-8), *On the theory of elliptically contoured distributions*


### Bias–Variance Decomposition, Variance Sum Bounds, and Recursive Sample Means

`PaperLib.Probability.Moments.VarianceSumBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Moments/VarianceSumBounds.lean) · 8 public theorems · 4 definitions · 467 lines

Flags: 1 formalization caveat

Reusable second-moment calculus for real-valued random variables on measure and probability spaces: mean squared error bias–variance decomposition around an arbitrary deterministic target, finite-sum subadditivity of the standard deviation and variance bounds for linear combinations of possibly dependent random variables, the algebraic equivalence and moment laws of the recursive (online) sample mean, and non-degenerate two-point sharpness and counterexample witnesses.

**Main declarations**

- `ProbabilityTheory.integral_sq_sub_eq_sq_sub_add_variance`, `ProbabilityTheory.integral_sub_sq_eq_sub_sq_add_variance`, `ProbabilityTheory.integral_sq_sub_eq_variance_of_integral_eq`, `ProbabilityTheory.variance_le_integral_sq_sub`: bias–variance (mean squared error) decomposition around a deterministic target.
- `ProbabilityTheory.sqrt_variance_sum_le`, `ProbabilityTheory.variance_sum_le_sq_sum_sqrt`, `ProbabilityTheory.variance_sum_mul_le`, `ProbabilityTheory.variance_sum_mul_le_of_le`: finite-sum standard deviation subadditivity and variance bounds for weighted linear combinations.
- `ProbabilityTheory.recursiveSampleMean`, `ProbabilityTheory.recursiveSampleMean_zero`, `ProbabilityTheory.recursiveSampleMean_succ`, `ProbabilityTheory.recursiveSampleMean_one`, `ProbabilityTheory.natCast_mul_recursiveSampleMean`, `ProbabilityTheory.recursiveSampleMean_eq_avg`: recursive (online) sample mean over a division ring and its exact closed-form average identity.
- `ProbabilityTheory.integral_avg_eq`, `ProbabilityTheory.variance_avg_of_pairwise_indepFun`, `ProbabilityTheory.variance_avg_of_iIndepFun`, `ProbabilityTheory.variance_avg_eq_div_of_pairwise_indepFun`, `ProbabilityTheory.variance_avg_eq_div_of_iIndepFun`, `ProbabilityTheory.integral_recursiveSampleMean_eq`, `ProbabilityTheory.variance_recursiveSampleMean_of_pairwise_indepFun`, `ProbabilityTheory.variance_recursiveSampleMean_of_iIndepFun`, `ProbabilityTheory.variance_recursiveSampleMean_eq_div_of_pairwise_indepFun`, `ProbabilityTheory.variance_recursiveSampleMean_eq_div`, `ProbabilityTheory.integral_sq_sub_recursiveSampleMean_eq_div_of_pairwise_indepFun`, `ProbabilityTheory.integral_sq_sub_recursiveSampleMean_eq_div`: expectation, variance, and mean squared error formulas for empirical averages and recursive sample means.
- `ProbabilityTheory.exists_bool_variance_sum_mul_sharp`, `ProbabilityTheory.exists_bool_variance_add_neg_strict`, `ProbabilityTheory.exists_bool_variance_avg_ne_div`: non-degenerate uniform two-point `Bool` sharpness, cancellation, and independence counterexample witnesses.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Welford 1962](https://doi.org/10.1080/00401706.1962.10490022), *Note on a Method for Calculating Corrected Sums of Squares and Products*; [Hoeffding 1963](https://doi.org/10.1080/01621459.1963.10500830), *Probability Inequalities for Sums of Bounded Random Variables*


### Cross-Moment Calculus and Matrix Operators on Vector `L²` Spaces

`PaperLib.Probability.Moments.VectorFiltering.CrossMoment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Moments/VectorFiltering/CrossMoment.lean) · 50 public theorems · 7 definitions · 866 lines

Flags: 1 formalization caveat

This module develops the cross-moment matrix calculus, induced matrix operators, Frobenius inner-product transfer identities, matrix Cauchy–Schwarz inequality, positive semidefiniteness of auto-moment matrices, unconditional Moore–Penrose normal equations, positive-semidefinite square-root pseudoinverse identities, and empirical finite-sample probability realizations on `MeasureTheory.Lp (EuclideanSpace ℝ m) 2 μ`.

**Main declarations**

- All public declarations live in `namespace PaperLib.ProbabilityTheory`:
- `crossMoment`: cross-moment matrix `E_{xy} ∈ Matrix m n ℝ` with entries `∫ ω, x ω i * y ω j ∂μ`.
- `applyMatrixLp`: bounded linear operator `L²(μ, ℝ^n) →L[ℝ] L²(μ, ℝ^m)` induced by pointwise matrix multiplication `y(ω) ↦ M *ᵥ y(ω)`.
- `inner_applyMatrixLp_eq_frobenius_inner`, `norm_sq_applyMatrixLp`: transfer of `L²` inner products and squared norms to Frobenius inner products and norms with `CFC.sqrt (crossMoment μ y y)`.
- `posSemidef_crossMoment_self`, `frobenius_norm_sq_crossMoment_le`: positive semidefiniteness of auto-moment matrices and the matrix Cauchy–Schwarz bound `‖E_{xy}‖_F^2 ≤ ‖x‖_{L²}^2 * ‖y‖_{L²}^2`.
- `crossMoment_mul_one_sub_mul_pinv`, `crossMoment_mul_pinv_mul_self`, `pinv_cfc_sqrt_eq_pinv_mul_sqrt`, `crossMoment_mul_pinv_sqrt_mul_sqrt`: unconditional normal equations via Albert's generalized Schur complement and square-root pseudoinverse identities.
- `empiricalMeasure`, `sampleSignalLp`, `crossMoment_sampleSignalLp`, `norm_sq_sampleSignalLp`: empirical sample realization on `Fin N` (accompanied by a private non-vacuity witness).

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Albert 1969](https://doi.org/10.1137/0117041), *Conditions for Positive and Nonnegative Definiteness in Terms of Pseudoinverses*; [Zyskind & Martin 1969](https://doi.org/10.1137/0117110), *On Best Linear Estimation and General Gauss-Markov Theorem in Linear Models with Arbitrary Nonnegative Covariance Structure*


### Mutual Orthogonality, Block Gram–Schmidt Orthogonalization, and Optimal Block Wiener Filtering

`PaperLib.Probability.Moments.VectorFiltering.WienerProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Moments/VectorFiltering/WienerProjection.lean) · 18 public theorems · 9 definitions · 630 lines

This module develops mutual orthogonality of vector-valued `L²` random signals, unconditional sequential matrix Gram–Schmidt (block-Cholesky) orthogonalization with Moore–Penrose pseudoinverse gains, bounded linear operator realizations on finite-dimensional spans, the optimal orthogonal block Wiener filter (`PaperLib.ProbabilityTheory.wienerFilterLp`), the exact Pythagorean excess-error decomposition (`PaperLib.ProbabilityTheory.norm_sq_sub_sum_applyMatrixLp_eq`), and asymptotic convergence under positive-definite signal auto-moments.

**Main declarations**

- All public declarations live in `namespace PaperLib.ProbabilityTheory`:
- `MutuallyOrthogonalVec`: pairwise cross-moment vanishing `∀ ⦃i j⦄, i ≠ j → crossMoment μ (w i) (w j) = 0`.
- `gramSchmidtGain`, `orthogonalizeVec`: sequential matrix Gram–Schmidt orthogonalization of a finite family of `L²` random vectors.
- `mutuallyOrthogonalVec_orthogonalizeVec`: unconditional mutual orthogonality of `orthogonalizeVec μ v M` for arbitrary `v` and slack matrices `M`.
- `exists_continuousLinearMap_orthogonalizeVec`: bounded linear operator realization `R_i(v_i) = w_i` when `v` is linearly independent over `ℝ`.
- `wienerGain`, `wienerFilterLp`, `excessErrorFrobeniusSq`: optimal block Wiener gains and excess Frobenius risk.
- `norm_sq_sub_sum_applyMatrixLp_eq`: exact excess-error Pythagorean identity `‖x - ∑ j, T_j w_j‖_{L²}^2 = ‖x - P_p(x, w)‖_{L²}^2 + J₁(x, w, T)`.
- `norm_sq_sub_wienerFilterLp_eq`, `norm_sq_sub_wienerFilterLp_le`: closed-form optimal Wiener error and optimality inequality.
- `continuousAt_pinv_of_isUnit`, `tendsto_norm_sq_sub_sum_applyMatrixLp_of_posDef`: continuity of `Matrix.pinv` at invertible matrices and asymptotic convergence of sample-based plug-in filters.

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Albert 1969](https://doi.org/10.1137/0117041), *Conditions for Positive and Nonnegative Definiteness in Terms of Pseudoinverses*; [Zyskind & Martin 1969](https://doi.org/10.1137/0117110), *On Best Linear Estimation and General Gauss-Markov Theorem in Linear Models with Arbitrary Nonnegative Covariance Structure*


### The Vysochanskij–Petunin Inequality

`PaperLib.Probability.Moments.VysochanskijPetunin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Moments/VysochanskijPetunin.lean) · 7 public theorems · 0 definitions · 1,470 lines

Proves the Vysochanskij–Petunin concentration inequality for Khintchine unimodal real `L²` random variables (`ProbabilityTheory.vysochanskij_petunin`), building on `PaperLib.Probability.Moments.KhintchineUnimodal`:

- `ProbabilityTheory.vysochanskij_petunin` and its open-interval and variance-upper-bound forms (`measureReal_abs_sub_integral_ge_le_vysochanskij_petunin`, `measureReal_sub_integral_lt_ge_vysochanskij_petunin`, `measureReal_abs_sub_integral_ge_le_vysochanskij_petunin_of_le`, `measureReal_sub_integral_lt_ge_vysochanskij_petunin_of_le`): for any real `L²` random variable `X` on `(Ω, μ)` with Khintchine unimodal law `μ.map X` and `t > Real.sqrt (8 / 3 * variance X μ)`, `μ.real {ω | t ≤ |X ω - μ[X]|} ≤ 4 * variance X μ / (9 * t ^ 2)`.
- `ProbabilityTheory.vysochanskij_petunin_lt_chebyshev`, `ProbabilityTheory.exists_vysochanskij_petunin_threshold_counterexample`: strict Chebyshev domination and `√(8 / 3)` threshold-sharpness witnesses (`(1 / 2) δ_0 + (1 / 2) Unif[0, 1]`).

**Public declarations** (extracted from source; the module docstring lists none)

`vysochanskij_petunin`, `measureReal_abs_sub_integral_ge_le_vysochanskij_petunin`, `measureReal_sub_integral_lt_ge_vysochanskij_petunin`, `measureReal_abs_sub_integral_ge_le_vysochanskij_petunin_of_le`, `measureReal_sub_integral_lt_ge_vysochanskij_petunin_of_le`, `vysochanskij_petunin_lt_chebyshev`, `exists_vysochanskij_petunin_threshold_counterexample`

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Pukelsheim 1994](https://doi.org/10.1080/00031305.1994.10476030), *The Three Sigma Rule*; [Isii 1962](https://doi.org/10.1007/bf02868641), *On sharpness of Tchebycheff-type inequalities*


### Wall's Continued-Fraction Hausdorff Moment Theorem

`PaperLib.Probability.Moments.WallContinuedFraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Moments/WallContinuedFraction.lean) · 3 public theorems · 1 definitions · 698 lines

This module proves Wall's 1940 continued-fraction characterization and uniqueness theorem for moment sequences supported on `[0, ξ]` (`ξ ≥ 0`) and on `unitInterval` (`[0, 1]`) under standard Lean axioms:

- `MeasureTheory.unique_representsStieltjesMoment_Icc`: two finite Borel measures on `[0, ∞)` with zero mass on `(ξ, ∞)` and identical moments are equal.
- `MeasureTheory.exists_representsStieltjesMoment_Icc_iff_wallSFrac`: a real sequence `a : ℕ → ℝ` admits a representing finite Borel measure on `[0, ξ]` if and only if `mk a = C c * sFraction (fun k ↦ ξ * (1 - g k) * g (k + 1))` for some `c ≥ 0` and `g : ℕ → ℝ` with `g 0 = 0` and `g k ∈ [0, 1]` for all `k`.
- `MeasureTheory.exists_representsHausdorffMoment_iff_wallSFrac`: specialization to Hausdorff moment representations on `unitInterval`.

**Main declarations**

- `MeasureTheory.unique_representsStieltjesMoment_Icc`
- `MeasureTheory.exists_representsStieltjesMoment_Icc_iff_wallSFrac`
- `MeasureTheory.exists_representsHausdorffMoment_iff_wallSFrac`

**Sources**: [Shohat & Tamarkin 1943](https://doi.org/10.1090/surv/001), *The Problem of Moments*; [Cuyt, Petersen, Verdonk et al. 2008](https://doi.org/10.1007/978-1-4020-6949-9), *Handbook of Continued Fractions for Special Functions*; [Schmüdgen 2017](https://doi.org/10.1007/978-3-319-64546-9), *The Moment Problem*; [Wall 1940](https://doi.org/10.1090/s0002-9947-1940-0002642-0), *Continued Fractions and Totally Monotone Sequences*; [Stieltjes 1894](https://doi.org/10.5802/afst.108), *Recherches sur les fractions continues*


### Zero-Variance Characterizations and Constancy on Dirac Masses

`PaperLib.Probability.Moments.ZeroVariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Moments/ZeroVariance.lean) · 4 public theorems · 0 definitions · 150 lines

This module develops probability-space characterizations of vanishing variance for square-integrable real random variables together with almost-everywhere constancy and zero-variance results for Dirac point masses without assuming `[MeasurableSingletonClass Ω]` on the sample space. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `PaperLib.ProbabilityTheory.variance_eq_zero_iff_ae_eq_integral`: for `X ∈ L²(P)` on a probability space `P`, `variance X P = 0` if and only if `X =ᵐ[P] fun _ ↦ ∫ ω, X ω ∂P`.
- `PaperLib.ProbabilityTheory.variance_eq_zero_iff_ae_eq_const`: for `X ∈ L²(P)` on a probability space `P`, `variance X P = 0` if and only if `∃ c : ℝ, X =ᵐ[P] fun _ ↦ c`.
- `PaperLib.ProbabilityTheory.ae_eq_dirac_of_aemeasurable`: without `[MeasurableSingletonClass Ω]`, every `Measure.dirac ω₀`-almost everywhere measurable map `X : Ω → β` into a measurable space `β` with measurable singletons satisfies `X =ᵐ[Measure.dirac ω₀] fun _ ↦ X ω₀`.
- `PaperLib.ProbabilityTheory.variance_dirac_of_aemeasurable`: without `[MeasurableSingletonClass Ω]`, every `Measure.dirac ω₀`-almost everywhere measurable real random variable `X : Ω → ℝ` satisfies `variance X (Measure.dirac ω₀) = 0`.

**Literature-linked results**

- *theorem, close match* — Characterizes vanishing variance of an L^2 random variable on a probability space via almost-everywhere equality to its expectation and almost-everywhere constancy. (2 declarations; Kallenberg 2021; Bogachev 2007)
- *theorem, close match* — Proves almost-everywhere constancy and vanishing variance for Dirac-a.e.-measurable maps into spaces with measurable singletons without requiring measurable singletons on the domain. (2 declarations; Bogachev 2007; Kallenberg 2021)

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


