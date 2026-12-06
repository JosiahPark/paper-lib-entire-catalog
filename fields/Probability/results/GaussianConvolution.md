# Gaussian Convolution

Area `PaperLib.Probability.GaussianConvolution` of DeepMind's PaperLib: 7 modules, 308 public theorems, 26 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 44 | One-Dimensional Gaussian Convolution of Polynomially Growing Functions |
| `HeatPolynomial` | 25 | Rosenbloom–Widder Heat Polynomials |
| `HermiteHeat` | 28 | One-Dimensional Heat-Kernel Bridges and Scaled Hermite Derivatives |
| `Multivariate` | 42 | Multivariate Gaussian Smoothing |
| `MultivariateSmoothing` | 82 | Multivariate Gaussian Smoothing, Stein Integration by Parts, and Fourier--Hermite Matching |
| `MultivariateStein` | 59 | Multivariate Gaussian Smoothing and Stein Derivative Estimators |
| `SmoothRegularity` | 28 | Higher-Order and Nondegenerate Regularity of Multivariate Gaussian Smoothing |

### One-Dimensional Gaussian Convolution of Polynomially Growing Functions

`PaperLib.Probability.GaussianConvolution.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianConvolution/Basic.lean) · 44 public theorems · 3 definitions · 1,399 lines

This module develops the analytic and probabilistic theory of the one-dimensional Gaussian convolution (probabilists' heat semigroup) $$u(m, P) = \mathbb{E}[\varphi(m + \sqrt{P}\,Z)], \qquad Z \sim \mathcal{N}(0, 1),$$ for continuous functions $\varphi : \mathbb{R} \to \mathbb{R}$ of polynomial growth.

**Main declarations**

- `ProbabilityTheory.HasPolyGrowth`, `hasPolyGrowth_def`, `hasPolyGrowth_iff`, closure lemmas (`hasPolyGrowth_const`, `hasPolyGrowth_pow`, `hasPolyGrowth_of_bdd`, `HasPolyGrowth.add`, `HasPolyGrowth.sub`, `HasPolyGrowth.neg`, `HasPolyGrowth.const_mul`, `HasPolyGrowth.mul`, `HasPolyGrowth.comp_affine`), and `[Nontrivial]` witnesses `hasPolyGrowth_sq` and `not_hasPolyGrowth_exp`.
- `ProbabilityTheory.integrable_abs_rpow_gaussianReal`, `HasPolyGrowth.integrable_comp_affine_gaussianReal`, `HasPolyGrowth.integrable_abs_rpow_mul_comp_affine_gaussianReal`, `HasPolyGrowth.integrable_mul_comp_affine_gaussianReal`, `HasPolyGrowth.integrable_sq_sub_one_mul_comp_affine_gaussianReal`: Gaussian moment and polynomial-growth integrability.
- `ProbabilityTheory.gaussianConv`, `gaussianConv_def`, `gaussianConv_zero_var`, linearity/congruence (`gaussianConv_const`, `gaussianConv_add`, `gaussianConv_sub`, `gaussianConv_smul`, `gaussianConv_neg`, `gaussianConv_congr`), measure/density representations (`gaussianConv_eq_integral_gaussianReal`, `gaussianConv_eq_integral_gaussianPDFReal`), explicit cosine formula `gaussianConv_cos`, and semigroup law `gaussianConv_semigroup`.
- `hasDerivAt_gaussianConv_mean`, `deriv_gaussianConv_mean`, `hasDerivAt_deriv_gaussianConv_mean`, `iteratedDeriv_two_gaussianConv_mean`, `hasDerivAt_gaussianConv_var`, `deriv_gaussianConv_var`: exact spatial and variance derivatives and the probabilists' heat equation $\partial_P u = \tfrac{1}{2} \partial_{mm} u$ on $\mathbb{R} \times (0, \infty)$.
- `continuousOn_gaussianConv`, `continuousOn_deriv_gaussianConv_mean`, `continuousOn_iteratedDeriv_two_gaussianConv_mean`, `continuousOn_deriv_gaussianConv_var`: joint continuity on the open upper half-plane $\mathbb{R} \times (0, \infty)$.
- `exists_polyBound_gaussianConv_Ioc`, `exists_polyBound_gaussianConv_derivs_Icc`: uniform polynomial growth envelopes on strips.
- `tendstoUniformlyOn_gaussianConv`, `tendsto_gaussianConv_zero`: locally uniform convergence to the initial datum $\varphi$ as $P \downarrow 0$.

**Sources**: [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Nesterov & Spokoiny 2015](https://doi.org/10.1007/s10208-015-9296-2), *Random Gradient-Free Minimization of Convex Functions*; [Stein 1981](https://doi.org/10.1214/aos/1176345632), *Estimation of the Mean of a Multivariate Normal Distribution*


### Rosenbloom–Widder Heat Polynomials

`PaperLib.Probability.GaussianConvolution.HeatPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianConvolution/HeatPolynomial.lean) · 25 public theorems · 1 definitions · 594 lines

This module develops the Rosenbloom–Widder heat polynomials $$h_n(m, P) = \sum_{k=0}^{\lfloor n/2 \rfloor} \binom{n}{2k} (2k - 1)!!\, m^{n - 2k} P^k$$ on $\mathbb{R} \times \mathbb{R}$, together with their probabilistic representation as Gaussian convolutions of monomials on $\mathbb{R} \times [0, \infty)$ and their analytic and algebraic properties.

**Main declarations**

- `ProbabilityTheory.heatPoly`, `heatPoly_def`: direct polynomial definition on `ℝ × ℝ` in odd double factorials.
- `heatPoly_eq_gaussianConv`, `heatPoly_eq_integral`, `heatPoly_zero_var`: probabilistic representation `h_n(m, P) = G(y ↦ y^n)(m, P) = E[(m + √P Z)^n]` for `P ≥ 0` and boundary value `h_n(m, 0) = m ^ n`.
- `heatPoly_zero`, `heatPoly_one`, `heatPoly_two`, `heatPoly_three`, `heatPoly_four`: closed-form low-degree heat polynomials for `n = 0, 1, 2, 3, 4` on all of `ℝ × ℝ`.
- `hasDerivAt_heatPoly_mean`, `deriv_heatPoly_mean`, `iteratedDeriv_two_heatPoly_mean`: spatial differentiation ladder `∂_m h_{n+1} = (n + 1) h_n` and `∂_{mm} h_{n+2} = (n + 2)(n + 1) h_n` on all of `ℝ × ℝ`.
- `hasDerivAt_heatPoly_var`, `deriv_heatPoly_var`, `heatPoly_semigroup`, `tendstoUniformlyOn_heatPoly`: global probabilists' heat equation on `ℝ × ℝ`, semigroup law on `0 ≤ η ≤ P`, and locally uniform boundary trace as `P ↓ 0`.
- `gaussianConv_polynomial_eval`, `gaussianConv_sum_monomial`: linearity of `gaussianConv` on univariate polynomials and finite monomial combinations for `P ≥ 0`.
- `linearIndependent_heatPoly_on_upperHalfPlane`, `linearIndependent_heatPoly`, `heatPoly_not_mem_span_lt`, `cos_gaussianConv_not_mem_span_heatPoly`, `hasDerivAt_exp_cos_heat_var`, `deriv_exp_cos_heat_var`, `exp_cos_not_mem_span_heatPoly`: linear independence over `ℝ` on `ℝ × (0, ∞)` and `ℝ × ℝ`, strict degree hierarchy, global probabilists' heat equation for the damped cosine mode `exp (-(a ^ 2 * P / 2)) * cos (a * m)`, and non-polynomial witnesses.

**Sources**: [Cannon 1984](https://doi.org/10.1017/cbo9781139086967), *The One-Dimensional Heat Equation*; [Janson 1997](https://doi.org/10.1017/cbo9780511526169), *Gaussian Hilbert Spaces*; [Rosenbloom & Widder 1959](https://doi.org/10.1090/s0002-9947-1959-0107118-2), *Expansions in terms of heat polynomials and associated functions*; [Bilodeau 1962](https://doi.org/10.1215/s0012-7094-62-02929-0), *The Weierstrass transform and Hermite polynomials*; [Haimo 1965](https://doi.org/10.2140/pjm.1965.15.865), *L2 expansions in terms of generalized heat polynomials and of their Appell transforms*


### One-Dimensional Heat-Kernel Bridges and Scaled Hermite Derivatives

`PaperLib.Probability.GaussianConvolution.HermiteHeat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianConvolution/HermiteHeat.lean) · 28 public theorems · 2 definitions · 607 lines

Flags: 1 formalization caveat

This module bridges `TauCeti.heatKernel (E := ℝ)` with `ProbabilityTheory.gaussianConv`, `ProbabilityTheory.heatPoly`, Schwartz Fourier transforms, and `ProbabilityTheory.scaledHermite`:

1. **One-dimensional heat-kernel bridges (`namespace ProbabilityTheory`)**: real closed form `heatKernel_real_apply`, Schwartz embedding `heatKernelSchwartz`, Gaussian convolution integral and finite Taylor–heat polynomial identities, Fourier transform and Schwartz convolution multiplier, and shifted semigroup convolution via `ProbabilityTheory.integral_heatKernel_mul_heatKernel`.
2. **Scaled Hermite polynomials and shifted-Gaussian derivatives (`namespace Polynomial`)**: polynomial derivatives `iteratedDeriv_poly_eval`, monic scaled Hermite polynomials `scaledHermitePoly`, exact evaluation bridge `eval_scaledHermitePoly_eq_scaledHermite` to `ProbabilityTheory.scaledHermite`, relation to `Polynomial.hermite`, and shifted-Gaussian iterated derivative formulas `iteratedDeriv_exp_neg_mul_sq_sub`.

**Main declarations**

- `ProbabilityTheory.heatKernel_real_apply`, `ProbabilityTheory.heatKernelSchwartz`, `ProbabilityTheory.heatKernelSchwartz_apply`, `ProbabilityTheory.gaussianConv_eq_integral_heatKernel`, `ProbabilityTheory.integrable_heatKernel_mul`, `ProbabilityTheory.gaussianConv_poly_eq_sum_iteratedDeriv`, `ProbabilityTheory.integral_heatKernel_mul_poly_eval`, `ProbabilityTheory.integral_heatKernel_mul_poly_eval_complex`, `ProbabilityTheory.integrable_heatKernel_mul_schwartz`, `ProbabilityTheory.fourier_heatKernel_complex`, `ProbabilityTheory.fourier_integral_heatKernel_mul_schwartz`, `ProbabilityTheory.integral_heatKernel_sub_mul_heatKernel_sub`.
- `Polynomial.iteratedDeriv_poly_eval`, `Polynomial.scaledHermitePoly`, `Polynomial.scaledHermitePoly_zero`, `Polynomial.scaledHermitePoly_succ`, `Polynomial.scaledHermitePoly_one`, `Polynomial.scaledHermitePoly_two`, `Polynomial.scaledHermitePoly_monic`, `Polynomial.natDegree_scaledHermitePoly`, `Polynomial.derivative_scaledHermitePoly`, `Polynomial.eval_scaledHermitePoly_eq_scaledHermite`, `Polynomial.scaledHermitePoly_eq_hermite_comp`, `Polynomial.scaledHermitePoly_one_eq_hermite`, `Polynomial.iteratedDeriv_exp_neg_mul_sq_sub`, `Polynomial.iteratedDeriv_exp_neg_mul_sq_sub_eq_scaledHermite`, `Polynomial.iteratedDeriv_exp_neg_mul_sq_sub_zero`, `Polynomial.iteratedDeriv_zero_exp_neg_mul_sq_sub_zero`, `Polynomial.iteratedDeriv_one_exp_neg_mul_sq_sub_zero`, `Polynomial.iteratedDeriv_two_exp_neg_mul_sq_sub_zero`.

**Sources**: [Janson 1997](https://doi.org/10.1017/cbo9780511526169), *Gaussian Hilbert Spaces*; [Cannon 1984](https://doi.org/10.1017/cbo9781139086967), *The One-Dimensional Heat Equation*; [Rosenbloom & Widder 1959](https://doi.org/10.1090/s0002-9947-1959-0107118-2), *Expansions in terms of heat polynomials and associated functions*; [Bilodeau 1962](https://doi.org/10.1215/s0012-7094-62-02929-0), *The Weierstrass transform and Hermite polynomials*; [Rösler 1998](https://doi.org/10.1007/s002200050307), *Generalized Hermite Polynomials and the Heat Equation for Dunkl Operators*


### Multivariate Gaussian Smoothing

`PaperLib.Probability.GaussianConvolution.Multivariate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianConvolution/Multivariate.lean) · 42 public theorems · 1 definitions · 1,381 lines

Multivariate Gaussian smoothing on a finite-dimensional real inner product space `E`: $$g_\sigma(\mu) = \mathbb{E}_{\varepsilon \sim \mathcal{N}(0, I_E)}[g(\mu + \sigma \varepsilon)],$$ with standard-Gaussian radial moments, measure and Lebesgue density representations, cocompact decay and global maximum attainment, exact first and second derivative (Stein) identities, global `TauCeti.HasLipschitzGrad` smoothness bounds, variation in the smoothing radius `σ`, and concrete evaluation and sharpness witnesses.

**Main declarations**

- `ProbabilityTheory.integrable_norm_sq_stdGaussian`, `ProbabilityTheory.integral_norm_stdGaussian`, `ProbabilityTheory.integral_norm_stdGaussian_le_sqrt_finrank`, `ProbabilityTheory.integral_norm_sq_stdGaussian_eq_finrank`: standard-Gaussian radial moments.
- `ProbabilityTheory.multivariateGaussianSmooth`, `multivariateGaussianSmooth_def`, `multivariateGaussianSmooth_zero`, `multivariateGaussianSmooth_const`, `multivariateGaussianSmooth_neg_radius`, `multivariateGaussianSmooth_add`, `multivariateGaussianSmooth_sub`, `multivariateGaussianSmooth_smul`, `multivariateGaussianSmooth_neg`, `multivariateGaussianSmooth_congr`, `multivariateGaussianSmooth_nonneg`, `multivariateGaussianSmooth_le_const`, `const_le_multivariateGaussianSmooth`, `multivariateGaussianSmooth_eq_integral_multivariateGaussian`, `multivariateGaussianSmooth_eq_integral_volume`: smoothing operator and representations.
- `ProbabilityTheory.continuous_multivariateGaussianSmooth`, `ProbabilityTheory.tendsto_multivariateGaussianSmooth_cocompact`, `ProbabilityTheory.multivariateGaussianSmooth_pos`, `ProbabilityTheory.exists_isMaxOn_multivariateGaussianSmooth`: continuity, decay, and maxima.
- `ProbabilityTheory.hasFDerivAt_multivariateGaussianSmooth`, `ProbabilityTheory.hasGradientAt_multivariateGaussianSmooth`, `ProbabilityTheory.gradient_multivariateGaussianSmooth`, `ProbabilityTheory.sq_smul_gradient_multivariateGaussianSmooth`, `ProbabilityTheory.norm_gradient_multivariateGaussianSmooth_le`, `ProbabilityTheory.norm_gradient_multivariateGaussianSmooth_le_sqrt`, `ProbabilityTheory.lipschitzWith_multivariateGaussianSmooth`, `ProbabilityTheory.hasFDerivAt_gradient_multivariateGaussianSmooth`, `ProbabilityTheory.fderiv_gradient_multivariateGaussianSmooth_apply`, `ProbabilityTheory.norm_gradient_multivariateGaussianSmooth_sub_le`, `ProbabilityTheory.hasLipschitzGrad_multivariateGaussianSmooth`, `ProbabilityTheory.hasLipschitzGrad_multivariateGaussianSmooth_finrank`: derivatives and `TauCeti.HasLipschitzGrad`.
- `ProbabilityTheory.abs_multivariateGaussianSmooth_sub_le`, `ProbabilityTheory.abs_multivariateGaussianSmooth_sub_le_sqrt`, `ProbabilityTheory.norm_gradient_multivariateGaussianSmooth_radius_sub_le`: radius variation.
- `ProbabilityTheory.multivariateGaussianSmooth_norm_sq`, `ProbabilityTheory.multivariateGaussianSmooth_exp_neg_half_norm_sq`, `ProbabilityTheory.isMaxOn_multivariateGaussianSmooth_exp_neg_half_norm_sq_zero`, `ProbabilityTheory.not_lipschitzWith_multivariateGaussianSmooth_norm_sq`, `ProbabilityTheory.not_lipschitzWith_multivariateGaussianSmooth_zero_radius`: witnesses.

**Sources**: [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Nesterov & Spokoiny 2015](https://doi.org/10.1007/s10208-015-9296-2), *Random Gradient-Free Minimization of Convex Functions*; [Stein 1981](https://doi.org/10.1214/aos/1176345632), *Estimation of the Mean of a Multivariate Normal Distribution*


### Multivariate Gaussian Smoothing, Stein Integration by Parts, and Fourier--Hermite Matching

`PaperLib.Probability.GaussianConvolution.MultivariateSmoothing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianConvolution/MultivariateSmoothing.lean) · 82 public theorems · 8 definitions · 1,463 lines

This module develops multivariate Gaussian smoothing (the Weierstrass transform) $$(\mathcal{G}_{y, \Lambda} g)(y) = \mathbb{E}_{\xi \sim \mathcal{N}(0, I_m)}[g(y + \Lambda \xi)]$$ for $C^1$ and $C^2$ functions $g : \mathbb{R}^m \to \mathbb{R}$ of polynomial growth, proves differentiation under the integral sign, derives multivariate Gaussian Stein integration-by-parts identities linking the exact second-order Fourier--Hermite coefficients $(a_G, b_G, C_G)$ to the gradient and Hessian of the smoothed function, and establishes exact matching between the second-order Fourier--Hermite surrogate and the second-order Taylor expansion of the smoothed objective.

**Main declarations**

- Polynomial growth and Gaussian integrability (`\label{def:gc-mvsmooth-polygrowth}`, `\label{prop:gc-mvsmooth-polygrowth-closure}`, `\label{lem:gc-mvsmooth-integrability}`): `ProbabilityTheory.HasMvPolyGrowth`, `hasMvPolyGrowth_def`, `hasMvPolyGrowth_iff`, `hasMvPolyGrowth_of_bdd`, `hasMvPolyGrowth_const`, `hasMvPolyGrowth_zero`, `hasMvPolyGrowth_coord`, `HasMvPolyGrowth.mono_exponent`, `HasMvPolyGrowth.add`, `HasMvPolyGrowth.neg`, `HasMvPolyGrowth.sub`, `HasMvPolyGrowth.const_mul`, `HasMvPolyGrowth.mul`, `HasMvPolyGrowth.pow`, `hasMvPolyGrowth_mvPolynomial`, `HasMvPolyGrowth.comp_affine`, `HasMvPolyGrowth.integrable_pi_gaussianReal`, `HasMvPolyGrowth.integrable_prod_pow_mul_comp_affine`, `HasMvPolyGrowth.integrable_comp_affine`, `HasMvPolyGrowth.integrable_mul_coord_comp_affine`, `HasMvPolyGrowth.integrable_mul_hermite2_comp_affine`, `ProbabilityTheory.HasMvPolyGrowthDeriv`, `hasMvPolyGrowthDeriv_const`, `HasMvPolyGrowthDeriv.add`, `HasMvPolyGrowthDeriv.neg`, `HasMvPolyGrowthDeriv.sub`, `HasMvPolyGrowthDeriv.const_mul`, `HasMvPolyGrowthDeriv.mul`, `ProbabilityTheory.HasMvPolyGrowthDeriv2`, `hasMvPolyGrowthDeriv2_const`, `HasMvPolyGrowthDeriv2.add`, `HasMvPolyGrowthDeriv2.neg`, `HasMvPolyGrowthDeriv2.sub`, `HasMvPolyGrowthDeriv2.const_mul`, `HasMvPolyGrowthDeriv2.mul`, `hasMvPolyGrowthDeriv2_of_bounded_derivs`, `hasMvPolyGrowthDeriv_mvPolynomial`, `hasMvPolyGrowthDeriv2_mvPolynomial`.
- Multivariate Gaussian convolution (`\label{def:gc-mvsmooth-conv}`, `\label{prop:gc-mvsmooth-props}`): `ProbabilityTheory.mvGaussianConv`, `mvGaussianConv_def`, `mvGaussianConv_apply`, `mvGaussianConv_eq_exactFHCoeffA`, `mvGaussianConv_eq_integral_multivariateGaussian`, `mvGaussianConv_zero`, `mvGaussianConv_const`, `mvGaussianConv_add`, `mvGaussianConv_sub`, `mvGaussianConv_neg`, `mvGaussianConv_smul`, `mvGaussianConv_congr`, `HasMvPolyGrowth.mvGaussianConv`, `tendsto_mvGaussianConv_zero`.
- Differentiation under the integral sign (`\label{prop:gc-mvsmooth-deriv}`): `ProbabilityTheory.continuous_mvGaussianConv`, `ProbabilityTheory.hasFDerivAt_mvGaussianConv`, `ProbabilityTheory.fderiv_mvGaussianConv_apply`, `ProbabilityTheory.partial_mvGaussianConv`, `ProbabilityTheory.second_partial_mvGaussianConv`, `ProbabilityTheory.contDiff_mvGaussianConv_two`.
- Multivariate Stein integration by parts and second-order Fourier--Hermite Taylor matching (`\label{thm:gc-mvsmooth-stein}`, `\label{thm:gc-mvsmooth-fh-taylor}`): `ProbabilityTheory.integral_mul_coord_gaussianPi`, `ProbabilityTheory.exactFHCoeffB_eq_mulVec_integral_grad`, `ProbabilityTheory.exactFHCoeffC_eq_transpose_mul_hessian_mul`, `ProbabilityTheory.mvHessian`, `mvHessian_def`, `mvHessian_apply`, `ProbabilityTheory.fhSecondOrderApprox`, `fhSecondOrderApprox_def`, `fhSecondOrderApprox_apply`, `ProbabilityTheory.fhHermiteSecondOrderApprox`, `fhHermiteSecondOrderApprox_def`, `fhHermiteSecondOrderApprox_apply`, `ProbabilityTheory.taylorSecondOrderApprox`, `taylorSecondOrderApprox_def`, `taylorSecondOrderApprox_apply`, `ProbabilityTheory.fhSecondOrderApprox_eq_taylor`, `ProbabilityTheory.fhHermiteSecondOrderApprox_eq_taylor_sub_trace`, `ProbabilityTheory.trace_exactFHCoeffC_eq_trace_hessian_mul_cov`, `ProbabilityTheory.fhSecondOrderApprox_sq_witness`.

**Sources**: [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Nesterov & Spokoiny 2015](https://doi.org/10.1007/s10208-015-9296-2), *Random Gradient-Free Minimization of Convex Functions*; [Stein 1981](https://doi.org/10.1214/aos/1176345632), *Estimation of the Mean of a Multivariate Normal Distribution*


### Multivariate Gaussian Smoothing and Stein Derivative Estimators

`PaperLib.Probability.GaussianConvolution.MultivariateStein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianConvolution/MultivariateStein.lean) · 59 public theorems · 9 definitions · 1,306 lines

Flags: 6 formalization caveats

Coordinate-free second-order Stein calculus for `PaperLib.Optimization.gaussianSmooth` $f_\sigma(x) = \int_E f(x + \sigma z)\,\mathrm{d}\gamma_E(z)$ on finite-dimensional real inner product spaces $E$, together with scale-symmetry and heat-semigroup bridges, affine and quadratic smoothing evaluations, the universal trace identity linking `Laplacian.laplacian` and `TauCeti.hessianOperator`, the zero-mean second-order Stein score operator `steinScoreTwo`, polynomial-growth Gaussian integrability, exact first- and second-order Stein derivative identities (vanilla and antithetic control-variate) for measurable functions of polynomial growth, $C^2$ regularity of $f_\sigma$, and `[Nontrivial E]` variance-reduction witnesses.

**Main declarations**

- **Smoothing bridges on `PaperLib.Optimization.gaussianSmooth` (`ProbabilityTheory`)**: `gaussianSmooth_neg_scale`, `gaussianSmooth_abs_scale`, `gaussianSmooth_eq_gaussianHeatSemigroup`, `gaussianSmooth_const_add_inner`, `gaussianSmooth_norm_sq`.
- **Laplacian–Hessian trace bridge and Stein score operator (`ProbabilityTheory`)**: `laplacian_eq_trace_hessianOperator`, `laplacian_eq_trace_orthonormalBasis_hessianMatrix`, `steinScoreTwo`, `trace_steinScoreTwo`, `integrable_steinScoreTwo_stdGaussian`, `integral_steinScoreTwo_stdGaussian`, `integral_norm_sq_sub_finrank_stdGaussian`, `integral_sq_norm_sq_sub_finrank_stdGaussian`.
- **Single-sample Stein integrands and polynomial-growth integrability (`ProbabilityTheory`)**: `steinGradIntegrand`, `steinGradAntithetic`, `steinHessianIntegrand`, `steinHessianAntithetic`, `steinLaplacianIntegrand`, `steinLaplacianAntithetic`, `HasPolynomialGrowth.integrable_comp_add_smul_stdGaussian`, `HasPolynomialGrowth.integrable_steinGradIntegrand`, `HasPolynomialGrowth.integrable_steinGradAntithetic`, `HasPolynomialGrowth.integrable_steinHessianIntegrand`, `HasPolynomialGrowth.integrable_steinHessianAntithetic`, `HasPolynomialGrowth.integrable_steinLaplacianIntegrand`, `HasPolynomialGrowth.integrable_steinLaplacianAntithetic`.
- **Exact Stein derivative identities and $C^2$ smoothness (`ProbabilityTheory`)**: `hasGradientAt_gaussianSmooth`, `gradient_gaussianSmooth`, `gradient_gaussianSmooth_eq_antithetic`, `hasFDerivAt_gradient_gaussianSmooth`, `hessianOperator_gaussianSmooth`, `hessianOperator_gaussianSmooth_eq_antithetic`, `hessianMatrix_gaussianSmooth`, `hessianMatrix_gaussianSmooth_eq_antithetic`, `contDiff_two_gaussianSmooth`, `laplacian_gaussianSmooth`, `laplacian_gaussianSmooth_eq_antithetic`.
- **Variance reduction and `[Nontrivial E]` sharpness witnesses (`ProbabilityTheory`)**: `steinGradAntithetic_add_const`, `steinGradAntithetic_const`, `integral_norm_sq_steinGradIntegrand_const`, `integral_norm_sq_steinGradIntegrand_const_pos`, `steinHessianAntithetic_add_affine`, `steinHessianAntithetic_const_add_inner`, `steinLaplacianAntithetic_add_affine`, `steinLaplacianAntithetic_const_add_inner`, `integral_sq_steinLaplacianIntegrand_const`, `integral_sq_steinLaplacianIntegrand_const_pos`.

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Stein 1981](https://doi.org/10.1214/aos/1176345632), *Estimation of the Mean of a Multivariate Normal Distribution*; [Nesterov & Spokoiny 2015](https://doi.org/10.1007/s10208-015-9296-2), *Random Gradient-Free Minimization of Convex Functions*


### Higher-Order and Nondegenerate Regularity of Multivariate Gaussian Smoothing

`PaperLib.Probability.GaussianConvolution.SmoothRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianConvolution/SmoothRegularity.lean) · 28 public theorems · 2 definitions · 1,384 lines

Higher-order ($C^3$) regularity and nondegenerate Gaussian-kernel smoothing on $\mathbb{R}^m$:

1. For general (possibly singular) covariance factor $\Lambda \in \mathbb{R}^{m \times m}$, if $g : \mathbb{R}^m \to \mathbb{R}$ is $C^3$ and $g$ together with all partial derivatives of orders $1, 2, 3$ have multivariate polynomial growth (`ProbabilityTheory.HasMvPolyGrowthDeriv3`), then $y \mapsto \mathrm{mvGaussianConv}\,g\,y\,\Lambda$ is $C^3$ with third partial derivatives commuting with Gaussian convolution (`ProbabilityTheory.contDiff_mvGaussianConv_three`).
2. For *merely continuous* $g : \mathbb{R}^m \to \mathbb{R}$ of multivariate polynomial growth (`Continuous g` and `HasMvPolyGrowth g`) and any invertible factor $\Lambda$ (`IsUnit Λ.det`), Lebesgue change of variables $z = y + \Lambda \xi$ expresses $\mathrm{mvGaussianConv}\,g\,y\,\Lambda$ as an integral against a $C^\infty$ rapidly decaying Gaussian kernel, proving $C^\infty$ (hence $C^3$) regularity, explicit gradient and Hessian formulas, and exact second-order Fourier--Hermite vs.\ Taylor matching (`ProbabilityTheory.contDiff_mvGaussianConv_of_isUnit`, `ProbabilityTheory.fhHermiteSecondOrderApprox_eq_taylor_sub_trace_of_isUnit`).

**Main declarations**

- Third-order polynomial-growth derivatives and $C^3$ smoothing: `ProbabilityTheory.HasMvPolyGrowthDeriv3`, `hasMvPolyGrowthDeriv3_def`, `hasMvPolyGrowthDeriv3_iff`, `HasMvPolyGrowthDeriv3.contDiff`, `HasMvPolyGrowthDeriv3.hasMvPolyGrowthDeriv2`, `HasMvPolyGrowthDeriv3.hasMvPolyGrowthDeriv`, `HasMvPolyGrowthDeriv3.hasMvPolyGrowth`, `HasMvPolyGrowthDeriv3.partial`, `HasMvPolyGrowthDeriv3.second_partial`, `HasMvPolyGrowthDeriv3.third_partial`, `HasMvPolyGrowthDeriv3.hasMvPolyGrowthDeriv2_partial`, `hasMvPolyGrowthDeriv3_of_bounded_derivs`, `hasMvPolyGrowthDeriv3_mvPolynomial`, `third_partial_mvGaussianConv`, `contDiff_mvGaussianConv_three`.
- Lebesgue change of variables and $C^\infty$ smoothing under invertible `Λ`: `ProbabilityTheory.mvGaussianKernel`, `ProbabilityTheory.mvGaussianKernel_def`, `ProbabilityTheory.mvGaussianKernel_apply`, `ProbabilityTheory.mvGaussianConv_eq_integral_gaussianKernel`, `ProbabilityTheory.contDiff_mvGaussianConv_of_isUnit`, `ProbabilityTheory.hasFDerivAt_mvGaussianConv_of_isUnit`, `ProbabilityTheory.fderiv_mvGaussianConv_of_isUnit_apply`, `ProbabilityTheory.partial_mvGaussianConv_of_isUnit`, `ProbabilityTheory.second_partial_mvGaussianConv_of_isUnit`, `ProbabilityTheory.exactFHCoeffB_eq_mulVec_grad_of_isUnit`, `ProbabilityTheory.exactFHCoeffC_eq_transpose_mul_hessian_mul_of_isUnit`, `ProbabilityTheory.fhSecondOrderApprox_eq_taylor_of_isUnit`, `ProbabilityTheory.fhHermiteSecondOrderApprox_eq_taylor_sub_trace_of_isUnit`, `ProbabilityTheory.trace_exactFHCoeffC_eq_trace_hessian_mul_cov_of_isUnit`, `ProbabilityTheory.fhSecondOrderApprox_abs_witness`.

**Sources**: [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Nesterov & Spokoiny 2015](https://doi.org/10.1007/s10208-015-9296-2), *Random Gradient-Free Minimization of Convex Functions*; [Stein 1981](https://doi.org/10.1214/aos/1176345632), *Estimation of the Mean of a Multivariate Normal Distribution*


