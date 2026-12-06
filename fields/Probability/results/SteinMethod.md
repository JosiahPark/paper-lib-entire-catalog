# Stein Method

Area `PaperLib.Probability.SteinMethod` of DeepMind's PaperLib: 44 modules, 1,285 public theorems, 133 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BiasCoupling/DiscreteWasserstein` | 26 | Discrete Wasserstein Chen–Stein Bounds and Size-Bias `W₁` Poisson Approximation |
| `BiasCoupling/GammaEquation` | 89 | Gamma Stein Equation, Call-Payoff Green Kernel, and Marsaglia Incomplete-Gamma Bounds |
| `BiasCoupling/GeneralizedZeroBias` | 76 | Generalized Zero-Bias and Non-Zero-Bias Transformations |
| `BiasCoupling/StopLoss` | 39 | Stop-Loss Distance and Uniform Call-Payoff Smoothing |
| `BirthDeath/Basic` | 88 | Discrete Birth--Death Stein Equations, Mills Ratios, and Brown--Xia Increment Bounds |
| `ChenStein/Basic` | 28 | Poisson Stein Operator, Canonical Solution, and Chen–Stein Characterization |
| `ChenStein/MonotoneCoupling` | 4 | Barbour–Holst–Janson Monotone Coupling Bound for Poisson Approximation |
| `CombinatorialCLT/BerryEsseen` | 4 | Bolthausen's Combinatorial Central Limit Theorem (Explicit Berry–Esseen Bound) |
| `CombinatorialCLT/ConditionalSwap` | 14 | Conditional-Swap Stein Identity and Bilinear Fluctuation Bound |
| `CombinatorialCLT/ExchangeablePair` | 46 | Doubly Centered Matrices, Transposition Exchangeable Pairs, and Concentration |
| `CombinatorialCLT/SubmatrixConcentration` | 1 | Submatrix Conditioning and Concentration for Linear Permutation Statistics |
| `DensityStein` | 19 | Density-Based Stein Operators, Canonical Solutions, and Comparison Identities |
| `DependencyGraph` | 29 | Local Dependency Neighborhoods and Stein Wasserstein Normal Approximation |
| `DependencyGraph/Rinott` | 4 | Rinott's Normal Approximation Theorem for Strong Dependency Graphs |
| `ExchangeablePair/ApproxLinearBound` | 13 | Approximate-Linear Stein Exchangeable Pairs and Wasserstein Bounds |
| `ExchangeablePair/Defs` | 25 | Exchangeable Pairs, Linear Stein Pairs, and Size-Bias Couplings |
| `ExchangeablePair/GoldsteinRinott` | 7 | Goldstein–Rinott Size-Bias Normal Bounds and Kolmogorov Gaussian Smoothing |
| `ExchangeablePair/KolmogorovBound` | 2 | Shao–Zhang Kolmogorov–Smirnov Normal Bounds for Exchangeable Pairs |
| `ExchangeablePair/NormalBound` | 13 | Exchangeable-Pair Stein Identity and Wasserstein Normal Approximation Bounds |
| `ExchangeablePair/SizeBias` | 4 | Size-Bias Coupling Bounds for Poisson and Normal Approximation |
| `ExponentialEquation` | 63 | Exponential Stein Equation, Magic-Factor Regularity, and Reflected Wasserstein Bounds |
| `GeometricPattern` | 31 | Shifted-Geometric Stein Method and Waiting Times for Unbordered Patterns |
| `LocalBerryEsseen` | 8 | Stein's Method: Berry–Esseen Bounds for `m`-Dependent Sums |
| `LocalDependence` | 34 | Stein's Method Under Local Dependence and Gaussian Kolmogorov–Wasserstein Bounds |
| `MultivariateNormal` | 54 | Multivariate Gaussian Stein and Bonnet–Price Identities |
| `MultivariatePoisson` | 46 | Product-Measure Total-Variation Telescoping and Barbour's Multivariate Le Cam Inequality |
| `NormalEquation/Basic` | 56 | Normal Stein Operator, Canonical Solution, ODE, and Bounded Regularity |
| `NormalEquation/Characterization` | 11 | Stein's Characterization of Real Gaussian Measures |
| `NormalEquation/Indicator` | 78 | Normal Stein Indicator Solution and Non-Uniform Berry–Esseen Transfer Estimates |
| `NormalEquation/IndicatorRamp` | 64 | Indicator Normal Stein Solution, Non-Uniform Tail Bounds, and Smooth Ramp Approximation |
| `NormalEquation/LipschitzRemainder` | 51 | Kink-Taylor Remainder and Smooth Corner Mollification for Normal Stein Indicators |
| `NormalEquation/Regularity` | 8 | Green-Kernel Representation and Magic-Factor Stein Regularity Bounds |
| `NormalPoissonStein` | 10 | Normal and Poisson Approximation via Stein's Method: Kolmogorov, TV, and `W₁` Bounds |
| `ProbabilityMetrics` | 17 | Total-Variation and Bounded-Wasserstein Probability Metrics |
| `SteinKernel/Basic` | 39 | Univariate Stein Kernels and Covariance Integration by Parts |
| `SteinKernel/Laplace` | 7 | Saumard–Wellner Representation and Stein Kernel Laplace Transform Bounds |
| `SteinKernel/UnboundedTest` | 11 | Stein Kernel Integration by Parts for Unbounded Test Functions and Total Variation Duality |
| `SymmetricPotential/Basic` | 53 | Symmetric Potential Stein Operators, Continuous Mills Ratios, and Indicator Solutions |
| `TranslatedPoisson` | 23 | Translated Poisson Distributions and Exchangeable-Pair Approximation |
| `WeightedPoisson` | 21 | Sharp Chen–Stein Supremum Bounds and Weighted Independent Sums |
| `ZeroBias/Basic` | 41 | The Zero-Bias Transformation: Definitions, Moments, Fixed Points, and Equivariance |
| `ZeroBias/Cdf` | 13 | Cumulative Distribution Function of the Zero-Bias Transformation |
| `ZeroBias/Convolution` | 8 | Finite-Index Convolution and Zero-Bias Mixture Decomposition |
| `ZeroBias/Wasserstein` | 7 | Zero-Bias `W₁` Normal Approximation and Berry–Esseen CLT Bounds |

### Discrete Wasserstein Chen–Stein Bounds and Size-Bias `W₁` Poisson Approximation

`PaperLib.Probability.SteinMethod.BiasCoupling.DiscreteWasserstein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SteinMethod/BiasCoupling/DiscreteWasserstein.lean) · 26 public theorems · 3 definitions · 1,461 lines

Barbour–Holst–Janson discrete Wasserstein regularity for the canonical Chen–Stein solution `ProbabilityTheory.poissonSteinSol` and quantitative `1`-Wasserstein Poisson approximation via discrete size-bias couplings on `ℕ` and `ℝ`.

**Main declarations**

- `ProbabilityTheory.poissonMeasure_real_singleton_le_one_div_sqrt_two_mul`: sharp elementary Poisson point-mass bound `Po(r).real {j} ≤ 1 / √(2 * r)` for `r ≠ 0`.
- `ProbabilityTheory.abs_integral_add_one_sub_poissonMeasure_le`: Poisson unit-shift expectation bound `|∫ n, (d (b + 1 + n) - d (b + n)) ∂Po(r)| ≤ M * √2 / √r` via unimodality at `⌊r⌋₊`.
- `ProbabilityTheory.abs_le_abs_zero_add_mul_of_fwdDiff_le`, `ProbabilityTheory.integrable_shift_poissonMeasure_of_fwdDiff_le`, `ProbabilityTheory.integrable_poissonMeasure_of_fwdDiff_le`, `ProbabilityTheory.poissonSteinSol_succ_eq_neg_intervalIntegral`, `ProbabilityTheory.abs_poissonSteinSol_le_of_fwdDiff_le`: linear growth, Poisson integrability, the `M/M/∞` binomial–Poisson integral representation of `poissonSteinSol`, and the uniform `M` bound.
- `ProbabilityTheory.abs_poissonSteinSol_succ_sub_le_of_fwdDiff_le`, `ProbabilityTheory.abs_poissonSteinSol_succ_sub_le_four_sqrt_two_div`, `ProbabilityTheory.abs_poissonSteinSol_succ_sub_le_three_div_sqrt`, `ProbabilityTheory.abs_poissonSteinSol_sub_le_three_div_sqrt`: Barbour–Holst–Janson forward- difference and positive-support discrete Lipschitz bounds (`1 ≤ m`) for `poissonSteinSol`.
- `ProbabilityTheory.IsDiscreteSizeBiasCoupling.map_eq_natSizeBias`, `ProbabilityTheory.isDiscreteSizeBiasCoupling_of_map_eq_natSizeBias`, `ProbabilityTheory.ae_one_le_of_map_eq_natSizeBias`, `ProbabilityTheory.IsDiscreteSizeBiasCoupling.ae_one_le`, `wassersteinEDist_one_poissonMeasure_le_of_isDiscreteSizeBiasCoupling`, `toReal_wassersteinEDist_one_poissonMeasure_le_of_isDiscreteSizeBiasCoupling`, `wassersteinEDist_one_map_natCast_poissonMeasure_le_of_isDiscreteSizeBiasCoupling`, `toReal_wassersteinEDist_one_map_natCast_poissonMeasure_le`, `wassersteinEDist_one_poissonMeasure_le_of_map_eq_natSizeBias`, `toReal_wassersteinEDist_one_poissonMeasure_le_of_map_eq_natSizeBias`, `wassersteinEDist_one_map_natCast_poissonMeasure_le_of_map_eq_natSizeBias`, `toReal_wassersteinEDist_one_map_natCast_poissonMeasure_le_of_map_eq_natSizeBias`: size-bias coupling `W₁` Poisson approximation bounds on `Measure ℕ` and `Measure ℝ`.
- `ProbabilityTheory.abs_poissonSteinSol_16_natCast_one_sub_zero`, `ProbabilityTheory.wassersteinEDist_one_poissonMeasure_self_via_sizeBias`, `ProbabilityTheory.toReal_wassersteinEDist_one_binomial_poissonMeasure_le`: `m = 0` sharpness witness, Poisson fixed-point tightness witness, and Binomial `W₁` Poisson approximation bound.

**Literature-linked results**

- *theorem, close match* — Establishes Poisson point-mass bounds, integral representations, and discrete Wasserstein forward-difference Lipschitz estimates for the canonical Chen-Stein solution. (12 declarations; Barbour & Xia 2006; Chen 1975)
- *theorem, close match* — Proves quantitative 1-Wasserstein Poisson approximation inequalities via discrete size-bias couplings on natural and real state spaces. (14 declarations; Barbour & Xia 2006; Goldstein & Rinott 1996)

**Sources**: [Barbour, Holst & Janson 1992](https://doi.org/10.1093/oso/9780198522355.001.0001), *Poisson Approximation*; [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*; [Barbour & Xia 2006](https://doi.org/10.3150/bj/1165269145), *On Stein's factors for Poisson approximation in Wasserstein distance*; [Chen 1975](https://doi.org/10.1214/aop/1176996359), *Poisson Approximation for Dependent Trials*; [Goldstein & Rinott 1996](https://doi.org/10.2307/3215259), *Multivariate normal approximations by Stein's method and size bias couplings*


### Gamma Stein Equation, Call-Payoff Green Kernel, and Marsaglia Incomplete-Gamma Bounds

`PaperLib.Probability.SteinMethod.BiasCoupling.GammaEquation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SteinMethod/BiasCoupling/GammaEquation.lean) · 89 public theorems · 4 definitions · 1,286 lines

Flags: 3 formalization caveats

Charles Stein's operator equation for `ProbabilityTheory.gammaMeasure r s` ($\Gamma(r, s)$ with shape $r > 0$ and rate $s > 0$), normalized lower and upper incomplete-gamma tail factors, Marsaglia incomplete-gamma and Stirling-ratio bounds, the canonical gamma Stein solution, its call-payoff Green kernel, and exact linear and quadratic polynomial benchmarks.

**Main declarations**

- `ProbabilityTheory.gammaSteinOp`: gamma Stein operator `x * deriv f x + (r - s * x) * f x`.
- `ProbabilityTheory.gammaLowerTailFactor`, `ProbabilityTheory.gammaUpperTailFactor`: normalized incomplete-gamma tail factors $\Phi_a(x)$ and $\Psi_a(x)$, with integral representations on `(0, x]` / `(x, ∞)` and `(0, 1)` / `(1, ∞)`, complement identity, `C^∞` smoothness, derivative signs, strict monotonicity / antitonicity, and strict convexity on `(0, ∞)`.
- `ProbabilityTheory.gammaUpperTailFactor_self_le`, `ProbabilityTheory.gammaLowerTailFactor_self_le`, `ProbabilityTheory.gamma_mul_rpow_neg_mul_exp_le`, `ProbabilityTheory.gammaUpperTailFactor_self_lt_gammaLowerTailFactor_self`, `ProbabilityTheory.min_gammaTailFactor_le`: Marsaglia incomplete-gamma and Stirling-ratio bounds.
- `ProbabilityTheory.gammaSteinSol`, `ProbabilityTheory.gammaSteinSol_eq_integral_Ioo`, `ProbabilityTheory.gammaSteinSol_eq_neg_mul_integral_Ioi`, `ProbabilityTheory.gammaSteinSol_div_rate`, `ProbabilityTheory.hasDerivAt_gammaSteinSol`, `ProbabilityTheory.contDiffOn_one_gammaSteinSol`, `ProbabilityTheory.gammaSteinOp_gammaSteinSol_of_pos`, `ProbabilityTheory.gammaSteinOp_gammaSteinSol_zero`: canonical gamma Stein solution, integral representations, scale equivariance, `C¹` regularity on `(0, ∞)`, and exact Stein ODE.
- `ProbabilityTheory.gammaSteinSol_callPayoff_of_le`, `ProbabilityTheory.gammaSteinSol_callPayoff_of_ge`, `ProbabilityTheory.strictAntiOn_gammaSteinSol_callPayoff`, `ProbabilityTheory.gammaSteinSol_id`, `ProbabilityTheory.gammaSteinSol_half_sq`, `ProbabilityTheory.deriv_gammaSteinSol_half_sq`: call-payoff Green kernel formulas, strict antitonicity on `(0, ∞)`, and exact linear / quadratic polynomial benchmarks.

**Literature-linked results**

- *theorem, close match* — Proves smoothness, strict monotonicity, strict convexity, and incomplete-gamma ratio bounds for the normalized lower and upper gamma tail factors. (54 declarations; Gautschi 1959; Döbler & Peccati 2018)
- *theorem, close match* — Establishes integral representations, differentiability, the exact gamma Stein ODE, call-payoff Green-kernel formulas, and polynomial benchmarks for gammaSteinSol. (35 declarations; Döbler & Peccati 2018; Nourdin & Peccati 2008)

**Sources**: [Nourdin & Peccati 2012](https://doi.org/10.1017/cbo9781139084659), *Normal Approximations with Malliavin Calculus*; [Stein 1986](https://doi.org/10.1214/lnms/1215466568), *Approximate Computation of Expectations*; [Döbler & Peccati 2018](https://doi.org/10.3150/17-bej963), *The Gamma Stein equation and noncentral de Jong theorems*; [Nourdin & Peccati 2008](https://doi.org/10.1007/s00440-008-0162-x), *Stein's method on Wiener chaos*; [Gautschi 1959](https://doi.org/10.1002/sapm195938177), *Some Elementary Inequalities Relating to the Gamma and Incomplete Gamma Function*


### Generalized Zero-Bias and Non-Zero-Bias Transformations

`PaperLib.Probability.SteinMethod.BiasCoupling.GeneralizedZeroBias` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SteinMethod/BiasCoupling/GeneralizedZeroBias.lean) · 76 public theorems · 9 definitions · 1,485 lines

Flags: 4 formalization caveats

Döbler's generalized zero-bias (`μ^{gz}`) and non-zero-bias (`μ^{nz}`) transformations extend Goldstein and Reinert's zero-bias calculus to square-integrable Borel probability measures on `ℝ` without assuming zero mean.

**Main declarations**

- **Generalized zero-bias**: `ProbabilityTheory.IsGenZeroBiasMeasure`, `ProbabilityTheory.HasGenZeroBiasLaw`, `ProbabilityTheory.genZeroBiasDensity`, `ProbabilityTheory.genZeroBiasMeasure`, `ProbabilityTheory.isProbabilityMeasure_genZeroBiasMeasure`, `ProbabilityTheory.integral_mul_sub_apply_zero_eq_integral_deriv_genZeroBiasMeasure`, `ProbabilityTheory.isGenZeroBiasMeasure_iff_eq_genZeroBiasMeasure`, `ProbabilityTheory.genZeroBiasMeasure_eq_zeroBiasMeasure`, `ProbabilityTheory.ae_nonneg_genZeroBiasMeasure`, `ProbabilityTheory.genZeroBiasMeasure_map_const_mul`, `ProbabilityTheory.integral_abs_pow_genZeroBiasMeasure`, `ProbabilityTheory.integral_pow_genZeroBiasMeasure`, `ProbabilityTheory.integral_abs_genZeroBiasMeasure`, `ProbabilityTheory.genZeroBiasMeasure_bernoulli`, `ProbabilityTheory.integral_abs_one_sub_genZeroBiasMeasure_bernoulli`.
- **Non-zero-bias & `W₁` bound**: `ProbabilityTheory.IsNonZeroBiasMeasure`, `ProbabilityTheory.HasNonZeroBiasLaw`, `ProbabilityTheory.nonZeroBiasDensity`, `ProbabilityTheory.nonZeroBiasMeasure`, `ProbabilityTheory.nonZeroBiasMeasure_eq_map_zeroBiasMeasure`, `ProbabilityTheory.isProbabilityMeasure_nonZeroBiasMeasure`, `ProbabilityTheory.isNonZeroBiasMeasure_iff_eq_nonZeroBiasMeasure`, `ProbabilityTheory.integral_sub_mul_eq_variance_mul_integral_deriv_nonZeroBiasMeasure`, `ProbabilityTheory.nonZeroBiasMeasure_eq_zeroBiasMeasure`, `ProbabilityTheory.ae_nonneg_nonZeroBiasMeasure`, `ProbabilityTheory.nonZeroBiasMeasure_map_const_mul`, `ProbabilityTheory.nonZeroBiasMeasure_map_add_const`, `ProbabilityTheory.integral_abs_nonZeroBiasMeasure`, `ProbabilityTheory.nonZeroBiasMeasure_gaussianReal`, `ProbabilityTheory.nonZeroBiasMeasure_eq_self_iff_eq_gaussianReal`, `ProbabilityTheory.wassersteinEDist_one_gaussianReal_le_two_mul_nonZeroBiasMeasure`.

**Literature-linked results**

- *theorem, close match* — Establishes existence, uniqueness, moment transfer identities, scale equivariance, and Bernoulli evaluations for generalized zero-bias distributions. (37 declarations; Döbler 2015; Goldstein & Reinert 1997)
- *theorem, close match* — Proves uniqueness, centering equivalence with zero-bias, Gaussian fixed-point characterization, and 1-Wasserstein normal bounds for non-zero-bias measures. (39 declarations; Goldstein & Reinert 2005; Goldstein & Reinert 1997)

**Sources**: [Chen, Goldstein & Shao 2010](https://doi.org/10.1007/978-3-642-15007-4), *Normal Approximation by Stein's Method*; [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*; [Döbler 2015](https://doi.org/10.1214/ejp.v20-3933), *Stein's method of exchangeable pairs for the Beta distribution and generalizations*; [Goldstein & Reinert 2005](https://doi.org/10.1007/s10959-004-2602-6), *Distributional Transformations, Orthogonal Polynomials, and Stein Characterizations*; [Goldstein & Reinert 1997](https://doi.org/10.1214/aoap/1043862419), *Stein's method and the zero bias transformation with application to simple random sampling*


### Stop-Loss Distance and Uniform Call-Payoff Smoothing

`PaperLib.Probability.SteinMethod.BiasCoupling.StopLoss` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SteinMethod/BiasCoupling/StopLoss.lean) · 39 public theorems · 2 definitions · 790 lines

Flags: 2 formalization caveats

Foundational stop-loss distance infrastructure and Lefèvre–Utev uniform call-payoff smoothing on `ℝ`, built on `ProbabilityTheory.callPayoff`, `ProbabilityTheory.callPriceMeasure`, and `TauCeti.wassersteinEDist`:

1. **Stop-loss distance**: defines `ProbabilityTheory.stopLossDist` as the uniform supremum `⨆ a : ℝ, |callPriceMeasure μ a - callPriceMeasure ν a|`, proves symmetry, nonnegativity, uniform boundedness for probability measures with integrable identity, characterization of upper bounds, the triangle inequality, Wasserstein domination `d_SL ≤ W₁`, and the nonnegative equal-mean half-line strike reduction `a ∈ Set.Ici (0 : ℝ)`.
2. **Uniform call-payoff smoothing & Lefèvre–Utev inequality**: defines `ProbabilityTheory.smoothedCallPayoff` by uniform shift averaging over `(0, ε)`, establishes its uniform-measure expectation identity and exact piecewise `C¹` closed form, proves uniform derivative bounds `0 ≤ f' ≤ 1`, `ε⁻¹`-Lipschitz continuity of the derivative, pointwise approximation error `0 ≤ h_{a,ε}(x) - h_a(x) ≤ ε / 2`, integrability and supremum boundedness, global and nonnegative equal-mean Lefèvre–Utev smoothing inequalities, and the `2 * √A` optimization lemma.
3. **Benchmarks**: evaluates `stopLossDist (Measure.dirac 0) (Measure.dirac 1) = 1` (attaining `d_SL = W₁`) and exhibits a strict inequality witness `d_SL = 1 / 2 < 1 = W₁` between `Measure.dirac 1` and `barycentricBalayageMeasure 0 1 2`.

**Main declarations**

- `ProbabilityTheory.stopLossDist`: stop-loss distance between Borel measures on `ℝ`.
- `ProbabilityTheory.bddAbove_range_abs_callPriceMeasure_sub`, `ProbabilityTheory.stopLossDist_le_iff`, `ProbabilityTheory.stopLossDist_triangle`: boundedness, supremum characterization, and triangle inequality for `stopLossDist`.
- `ProbabilityTheory.stopLossDist_le_toReal_wassersteinEDist_one`: domination by `W₁`.
- `ProbabilityTheory.callPriceMeasure_of_nonpos`, `ProbabilityTheory.stopLossDist_eq_ciSup_Ici`, `ProbabilityTheory.stopLossDist_le_iff_nonneg`: half-line strike reduction for nonnegative equal-mean probability measures.
- `ProbabilityTheory.smoothedCallPayoff`, `ProbabilityTheory.smoothedCallPayoff_eq_integral_uniform`, `ProbabilityTheory.contDiff_one_smoothedCallPayoff`, `ProbabilityTheory.deriv_smoothedCallPayoff`, `ProbabilityTheory.abs_deriv_smoothedCallPayoff_sub_le`: uniformly smoothed call payoff and its `C¹` / Lipschitz-derivative regularity.
- `ProbabilityTheory.stopLossDist_le_add_iSup_smoothedCallPayoff`, `ProbabilityTheory.stopLossDist_le_add_iSup_Ici_smoothedCallPayoff`, `ProbabilityTheory.stopLossDist_le_two_mul_sqrt_of_forall_pos`: global and half-line Lefèvre–Utev smoothing inequalities and square-root optimization.
- `ProbabilityTheory.stopLossDist_dirac_zero_dirac_one`, `ProbabilityTheory.stopLossDist_dirac_one_barycentricBalayageMeasure_lt_wassersteinEDist`: exact and strict-separation benchmark witnesses.

**Literature-linked results**

- *theorem, close match* — Proves pseudometric properties of stop-loss distance, domination by 1-Wasserstein distance, equal-mean half-line strike reduction, and strict separation witnesses. (18 declarations; Dhaene & Goovaerts 1996; Müller 1997)
- *theorem, close match* — Establishes C1 regularity, Lipschitz derivative bounds, and uniform call-payoff smoothing inequalities for stop-loss distance. (21 declarations; Müller 1997; Ross 2011)

**Sources**: [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*; [Chen, Goldstein & Shao 2010](https://doi.org/10.1007/978-3-642-15007-4), *Normal Approximation by Stein's Method*; [Dhaene & Goovaerts 1996](https://doi.org/10.2143/ast.26.2.563219), *Dependency of Risks and Stop-Loss Order*; [Müller 1997](https://doi.org/10.1016/s0167-6687(97)00032-2), *Stop-loss order for portfolios of dependent risks*; [Ross 2011](https://doi.org/10.1214/11-ps182), *Fundamentals of Stein's method*


### Discrete Birth--Death Stein Equations, Mills Ratios, and Brown--Xia Increment Bounds

`PaperLib.Probability.SteinMethod.BirthDeath.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SteinMethod/BirthDeath/Basic.lean) · 88 public theorems · 14 definitions · 1,472 lines

Flags: 5 formalization caveats

Foundational Stein-method theory under standard Lean axioms on `ℕ` for unit-death birth--death distributions `π : ℕ → ℝ` with birth rates `b : ℕ → ℝ` satisfying detailed balance `b k * π k = (k + 1) * π (k + 1)`:

1. **Unit-death birth--death Stein operator & detailed balance**: `birthDeathSteinOp`, `IsBirthDeathDetailedBalance`, contiguous support propagation, birth-rate nonnegativity and positivity equivalence, and summability of bounded functions against `π`.
2. **Cumulative tails & discrete Mills ratios**: `discreteLowerTail` (`F_{k-1}`), `discreteUpperTail` (`Q_k`), tail complement and boundary-vanishing identities, `discreteLowerMills` (`M_k^-`), `discreteUpperMills` (`M_k^+`), and the interior Stein recurrences `b k * M_{k+1}^- - k * M_k^- = 1` and `b k * M_{k+1}^+ - k * M_k^+ = -1`.
3. **Canonical Stein solution, Stein equation & exact pointwise envelope**: `birthDeathSteinSol`, `birthDeathSteinSetSol`, exact Stein equation `birthDeathSteinOp b (birthDeathSteinSol π h) k = h k - ∑' j, h j * π j` on the support (including `k = 0` and finite-support upper boundaries), pointwise envelope `birthDeathEnvelope` (`H_k`), attainment by indicator and `[0, 1]`-valued test functions, global Stein factor `birthDeathSteinFactor` (`C_0(π)`), supremum interchange, and attainment of `C_0(π)` when `H_k → 0`.
4. **Brown--Xia first-increment characterization & condition (C4)**: equivalence between discrete Mills-ratio monotonicity (`M_{k+1}^- ≥ M_k^-` and `M_{k+1}^+ ≤ M_k^+`) and tail-ratio bounds (`F_k / F_{k-1} ≥ b k / k ≥ Q_{k+1} / Q_k`), exact supremum formula `F_{k-1} / k + Q_{k+1} / b k` for `sup_A |g_A(k + 1) - g_A(k)|`, Brown--Xia sufficient condition `b (j + 1) - b j ≤ 1`, and canonical Poisson, geometric, and finite-support witnesses.

**Main declarations**

- `ProbabilityTheory.birthDeathSteinOp`, `ProbabilityTheory.IsBirthDeathDetailedBalance`: unit-death birth--death Stein difference operator and detailed-balance class.
- `ProbabilityTheory.discreteLowerTail`, `ProbabilityTheory.discreteUpperTail`, `ProbabilityTheory.discreteLowerMills`, `ProbabilityTheory.discreteUpperMills`, `ProbabilityTheory.birth_mul_lowerMills_succ_sub`, `ProbabilityTheory.birth_mul_upperMills_succ_sub`, `ProbabilityTheory.lowerMills_succ_eq`, `ProbabilityTheory.upperMills_succ_eq`: cumulative tails, discrete Mills ratios, and Stein recurrences.
- `ProbabilityTheory.birthDeathSteinSol`, `ProbabilityTheory.birthDeathSteinSetSol`, `ProbabilityTheory.birthDeathSteinOp_birthDeathSteinSol`, `ProbabilityTheory.birthDeathEnvelope`, `ProbabilityTheory.birthDeathEnvelope_eq_mills`, `ProbabilityTheory.abs_birthDeathSteinSol_le_envelope`, `ProbabilityTheory.iSup_abs_birthDeathSteinSetSol_eq_envelope`, `ProbabilityTheory.iSup_abs_birthDeathSteinSol_unit_eq_envelope`, `ProbabilityTheory.birthDeathSteinFactor`, `ProbabilityTheory.birthDeathSteinFactor_eq_iSup_setSol`, `ProbabilityTheory.exists_max_birthDeathEnvelope_of_tendsto_zero`: canonical Stein solution, exact Stein equation, pointwise envelope, and global Stein factor.
- `ProbabilityTheory.brownXia_mills_iff_ratio`, `ProbabilityTheory.brownXia_increment_eq`, `ProbabilityTheory.brownXia_of_birth_diff_le_one`, `ProbabilityTheory.geometricBirthDeathDetailedBalance`, `ProbabilityTheory.fourState_increment_and_shifted_counterexample`: Brown--Xia first-increment characterization, birth-increment sufficient condition, and canonical benchmark witnesses.

**Literature-linked results**

- *theorem, close match* — Proves detailed-balance support properties, discrete Mills-ratio recurrences, the exact birth-death Stein equation, and sharp pointwise envelope attainment. (76 declarations; Brown & Xia 2001; Chen 1975)
- *theorem, close match* — Establishes Brown-Xia first-increment bounds via discrete Mills-ratio monotonicity together with geometric and four-state sharpness witnesses. (12 declarations; Brown & Xia 2001; Ross 2011)

**Sources**: [Barbour, Holst & Janson 1992](https://doi.org/10.1093/oso/9780198522355.001.0001), *Poisson Approximation*; [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*; [Brown & Xia 2001](https://doi.org/10.1214/aop/1015345606), *Stein's Method and Birth-Death Processes*; [Chen 1975](https://doi.org/10.1214/aop/1176996359), *Poisson Approximation for Dependent Trials*; [Ross 2011](https://doi.org/10.1214/11-ps182), *Fundamentals of Stein's method*


### Poisson Stein Operator, Canonical Solution, and Chen–Stein Characterization

`PaperLib.Probability.SteinMethod.ChenStein.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SteinMethod/ChenStein/Basic.lean) · 28 public theorems · 4 definitions · 478 lines

Flags: 1 formalization caveat

Louis H. Y. Chen's discrete Stein method replaces the Gaussian differential operator on `ℝ` by the first-order difference operator `(r : ℝ) * g (k + 1) - (k : ℝ) * g k` on `ℕ` at rate `r : ℝ≥0`. This module defines the Poisson Stein operator, canonical Chen–Stein solution, and indicator solution; proves the discrete forward-difference Lipschitz helper, exact Chen–Stein difference equation, and upper-tail series representation; and establishes the Chen–Stein moment characterization of `ProbabilityTheory.poissonMeasure` together with positive and negative witnesses.

**Main declarations**

- `ProbabilityTheory.poissonSteinOp`, `ProbabilityTheory.abs_sub_le_mul_abs_sub_of_fwdDiff_le`, `ProbabilityTheory.poissonSteinSol`, `ProbabilityTheory.poissonSteinSetSol`: Poisson Stein operator, discrete Lipschitz helper, canonical Chen–Stein solution, and indicator solution.
- `ProbabilityTheory.poissonSteinOp_poissonSteinSol`, `ProbabilityTheory.poissonSteinOp_poissonSteinSetSol`, `ProbabilityTheory.poissonSteinSol_succ_eq_neg_tsum`: exact Chen–Stein difference equation and upper-tail series representation.
- `ProbabilityTheory.SatisfiesPoissonStein`, `ProbabilityTheory.satisfiesPoissonStein_poissonMeasure`, `ProbabilityTheory.not_satisfiesPoissonStein_bernoulliMeasure`, `ProbabilityTheory.eq_poissonMeasure_iff_satisfiesPoissonStein`, `ProbabilityTheory.eq_poissonMeasure_iff_integral_poissonSteinOp_eq_zero`: Chen–Stein identity and characterization of `ProbabilityTheory.poissonMeasure`.

**Literature-linked results**

- *theorem, close match* — Proves linearity, exact Chen-Stein difference equations, and upper-tail series representations for canonical and indicator Poisson Stein solutions. (22 declarations; Chen 1975; Arratia, Goldstein & Gordon 1990)
- *theorem, close match* — Establishes the Chen-Stein operator characterization of the Poisson distribution on the natural numbers together with Bernoulli counterexamples. (6 declarations; Chen 1975; Ross 2011)

**Sources**: [Barbour, Holst & Janson 1992](https://doi.org/10.1093/oso/9780198522355.001.0001), *Poisson Approximation*; [Stein 1986](https://doi.org/10.1214/lnms/1215466568), *Approximate Computation of Expectations*; [Chen 1975](https://doi.org/10.1214/aop/1176996359), *Poisson Approximation for Dependent Trials*; [Arratia, Goldstein & Gordon 1990](https://doi.org/10.1214/ss/1177012015), *Poisson Approximation and the Chen-Stein Method*; [Ross 2011](https://doi.org/10.1214/11-ps182), *Fundamentals of Stein's method*


### Barbour–Holst–Janson Monotone Coupling Bound for Poisson Approximation

`PaperLib.Probability.SteinMethod.ChenStein.MonotoneCoupling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SteinMethod/ChenStein/MonotoneCoupling.lean) · 4 public theorems · 0 definitions · 951 lines

This module formalizes the Barbour–Holst–Janson monotone coupling bound (Barbour, Holst, and Janson, *Poisson Approximation*, 1992) for total-variation Poisson approximation of finite sums of indicator random variables `(I α)_{α ∈ Γ}`. Whenever conditioned couplings `(J β α)_{β ∈ Γ}` with law `L(I | I α = 1)` exist on a common probability space and satisfy coordinatewise monotonicity `J β α ≤ I β` on `ΓNeg α` and `I β ≤ J β α` on `ΓPos α` for a partition `Γ \ {α} = ΓNeg α ⊔ ΓPos α ⊔ ΓZero α`, the Barbour–Eagleson magic factor bounds `tvDist (P.map (fun ω ↦ ∑ α, I α ω)) (poissonMeasure lam.toNNReal) / 2` in terms of the marginal means `π α`, pairwise covariances on `ΓNeg α` and `ΓPos α`, and second-order moments on `ΓZero α`.

**Main declarations**

- `ProbabilityTheory.tvDist_map_sum_indicator_poissonMeasure_div_two_le_of_monotoneCoupling`: probability-scale (`tvDist / 2`) Barbour–Holst–Janson monotone coupling inequality for all `lam ≥ 0` (handling both `lam = 0` and `0 < lam`, as well as zero-mean summands).
- `ProbabilityTheory.tvDist_map_sum_indicator_poissonMeasure_le_of_monotoneCoupling`: total-variation (`tvDist ≤ 2 * ...`) Barbour–Holst–Janson monotone coupling inequality.

**Literature-linked results**

- *theorem, close match* — Proves the Barbour-Holst-Janson monotone coupling total-variation Poisson approximation bound in terms of marginal means and pairwise covariances. (4 declarations; Barbour, Holst & Janson 1992; Barbour & Eagleson 1983)

**Sources**: [Stein 1986](https://doi.org/10.1214/lnms/1215466568), *Approximate Computation of Expectations*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Barbour, Holst & Janson 1992](https://doi.org/10.1093/oso/9780198522355.001.0001), *Poisson Approximation*; [Barbour & Eagleson 1983](https://doi.org/10.1017/s0001867800021418), *Poisson approximation for some statistics based on exchangeable trials*


### Bolthausen's Combinatorial Central Limit Theorem (Explicit Berry–Esseen Bound)

`PaperLib.Probability.SteinMethod.CombinatorialCLT.BerryEsseen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SteinMethod/CombinatorialCLT/BerryEsseen.lean) · 4 public theorems · 3 definitions · 1,470 lines

Quantitative Kolmogorov–Smirnov normal approximation for linear permutation statistics $W(\pi) = \sum_{i = 1}^n a_{i, \pi(i)}$ associated with a doubly centered real $n \times n$ matrix $a : \mathrm{Fin}\ n \to \mathrm{Fin}\ n \to \mathbb{R}$ under `Equiv.Perm.uniformMeasure (Fin n)`.

**Main declarations**

- `ProbabilityTheory.bolthausen_combinatorial_clt`: unit-variance Berry–Esseen bound `kolmogorovSmirnovDist ((Equiv.Perm.uniformMeasure (Fin n)).map (permLinearStat a)) (gaussianReal 0 1) ≤ (451 / (n : ℝ)) * ∑ i, ∑ j, |a i j| ^ 3` for $n \ge 2$, doubly centered $a$, and $\sum_{i, j} a_{i, j}^2 = n - 1$.
- `ProbabilityTheory.bolthausen_combinatorial_clt_general`: general positive-variance standardized Berry–Esseen bound against `gaussianReal 0 1` for $\sigma > 0$ with $(1 / (n - 1)) \sum_{i, j} a_{i, j}^2 = \sigma^2$.
- `ProbabilityTheory.bolthausen_combinatorial_clt_gaussianReal`: unstandardized Berry–Esseen bound comparing `(Equiv.Perm.uniformMeasure (Fin n)).map (permLinearStat a)` directly against `gaussianReal 0 ⟨σ ^ 2, sq_nonneg σ⟩`.
- `ProbabilityTheory.bolthausen_combinatorial_clt_fin_two_witness`: concrete nontrivial $n = 2$ witness under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Proves Bolthausen's quantitative Berry-Esseen bound in Kolmogorov-Smirnov distance for Hoeffding linear permutation statistics of doubly centered matrices. (4 declarations; Bolthausen 1984; Hoeffding 1951)

**Sources**: [Chen, Goldstein & Shao 2010](https://doi.org/10.1007/978-3-642-15007-4), *Normal Approximation by Stein's Method*; [Stein 1986](https://doi.org/10.1214/lnms/1215466568), *Approximate Computation of Expectations*; [Bolthausen 1984](https://doi.org/10.1007/bf00533704), *An estimate of the remainder in a combinatorial central limit theorem*; [Hoeffding 1951](https://doi.org/10.1214/aoms/1177729545), *A Combinatorial Central Limit Theorem*


### Conditional-Swap Stein Identity and Bilinear Fluctuation Bound

`PaperLib.Probability.SteinMethod.CombinatorialCLT.ConditionalSwap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SteinMethod/CombinatorialCLT/ConditionalSwap.lean) · 14 public theorems · 1 definitions · 1,145 lines

Flags: 1 formalization caveat

Conditional transposition variance, entry-norm bounds, Bolthausen's conditional-swap Stein identity, and the off-diagonal bilinear second-moment bound for linear permutation statistics $W(\pi) = \sum_{i = 1}^n a_{i, \pi(i)}$ under `Equiv.Perm.uniformMeasure (Fin n)`.

**Main declarations**

- `ProbabilityTheory.permCondVar`, `ProbabilityTheory.integral_permCondVar`, `ProbabilityTheory.permTruncatedCondVar_le_permCondVar`, `ProbabilityTheory.integral_abs_one_sub_permTruncatedCondVar_le`.
- `ProbabilityTheory.sum_sq_pow_three_le_card_mul_sum_cube`, `ProbabilityTheory.sum_abs_mul_sum_sq_le_card_mul_sum_cube`, `ProbabilityTheory.matrix_entry_norm_bounds`.
- `ProbabilityTheory.integral_cond_swap`, `ProbabilityTheory.integral_permLinearStat_mul_eq_cond_swap`, `ProbabilityTheory.bolthausen_linear_term_eq`, `ProbabilityTheory.integral_bilinear_off_sq_le`.

**Literature-linked results**

- *theorem, close match* — Establishes entry-norm inequalities, Bolthausen's conditional-swap Stein identity, and bilinear fluctuation bounds for random permutation statistics. (14 declarations; Bolthausen 1984; Goldstein 2005)

**Sources**: [Chen, Goldstein & Shao 2010](https://doi.org/10.1007/978-3-642-15007-4), *Normal Approximation by Stein's Method*; [Stein 1986](https://doi.org/10.1214/lnms/1215466568), *Approximate Computation of Expectations*; [Bolthausen 1984](https://doi.org/10.1007/bf00533704), *An estimate of the remainder in a combinatorial central limit theorem*; [Goldstein 2005](https://doi.org/10.1017/s0021900200000693), *Berry-Esseen bounds for combinatorial central limit theorems and pattern occurrences, using zero and size biasing*


### Doubly Centered Matrices, Transposition Exchangeable Pairs, and Concentration

`PaperLib.Probability.SteinMethod.CombinatorialCLT.ExchangeablePair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SteinMethod/CombinatorialCLT/ExchangeablePair.lean) · 46 public theorems · 4 definitions · 1,471 lines

Flags: 1 formalization caveat

Combinatorial Stein-method foundations for linear permutation statistics $W(\pi) = \sum_{i = 1}^n a_{i, \pi(i)}$ associated with a doubly centered real $n \times n$ matrix $a : \mathrm{Fin}\ n \to \mathrm{Fin}\ n \to \mathbb{R}$ under `Equiv.Perm.uniformMeasure (Fin n)`.

**Main declarations**

- `ProbabilityTheory.IsDoublyCenteredMatrix`, `isDoublyCenteredMatrix_fin_two_witness`, `not_isDoublyCenteredMatrix_fin_two_one`, `exists_isDoublyCenteredMatrix`, `exists_not_isDoublyCenteredMatrix`.
- `ProbabilityTheory.permLinearStat`, `ProbabilityTheory.permTransDiff`, `ProbabilityTheory.permLinearStat_sub_swap`.
- `ProbabilityTheory.integral_perm_mulRight`, `ProbabilityTheory.integral_perm_apply`, `ProbabilityTheory.integral_perm_apply_pair`, `ProbabilityTheory.integral_perm_apply_triple`, `ProbabilityTheory.integral_perm_apply_quad`, `ProbabilityTheory.sum_distinct_pairs_split`.
- `ProbabilityTheory.integral_permLinearStat`, `ProbabilityTheory.integral_permLinearStat_sq`, `ProbabilityTheory.avg_transposition_diff_permLinearStat`, `ProbabilityTheory.integral_transposition_diff_sq`, `ProbabilityTheory.integral_transposition_diff_abs_cube_le`.
- `ProbabilityTheory.permTruncatedCondVar`, `ProbabilityTheory.le_integral_permTruncatedCondVar`, `ProbabilityTheory.variance_permTruncatedCondVar_le` ($\mathrm{Var}(\eta_\delta) \le \frac{9}{2}\delta^2$), `ProbabilityTheory.permLinearStat_concentration_le` ($\mathbb{P}(z \le W \le z + t) \le t + \frac{50}{n}\sum_{i,j}|a_{i,j}|^3$).

**Literature-linked results**

- *theorem, close match* — Proves double-centering properties, uniform permutation moment identities, and transposition exchangeable-pair increment moments. (39 declarations; Bolthausen 1984; Hoeffding 1951)
- *theorem, close match* — Establishes variance bounds for the truncated conditional transposition variance and Stein interval concentration for linear permutation statistics. (7 declarations; Bolthausen 1984; Stein, Diaconis, Holmes & Reinert 2004)

**Sources**: [Chen, Goldstein & Shao 2010](https://doi.org/10.1007/978-3-642-15007-4), *Normal Approximation by Stein's Method*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Bolthausen 1984](https://doi.org/10.1007/bf00533704), *An estimate of the remainder in a combinatorial central limit theorem*; [Hoeffding 1951](https://doi.org/10.1214/aoms/1177729545), *A Combinatorial Central Limit Theorem*; [Stein, Diaconis, Holmes & Reinert 2004](https://doi.org/10.1214/lnms/1196283797), *Use of exchangeable pairs in the analysis of simulations*


### Submatrix Conditioning and Concentration for Linear Permutation Statistics

`PaperLib.Probability.SteinMethod.CombinatorialCLT.SubmatrixConcentration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SteinMethod/CombinatorialCLT/SubmatrixConcentration.lean) · 1 public theorems · 7 definitions · 952 lines

Conditioning a uniform random permutation $\pi$ on `Fin n` on two distinct fixed assignments $\pi(i) = p$ and $\pi(k) = j$ ($i \neq k$, $p \neq j$) produces a uniform random permutation on $\mathrm{Fin}\ (n - 2)$. Applying double centering to the $(n - 2) \times (n - 2)$ complementary submatrix transfers both the $L^1$ moment bound and the Stein-method interval concentration inequality from `ExchangeablePair` to the conditional law of `permLinearStat a`.

**Main declarations**

- `ProbabilityTheory.cond_submatrix_W_and_conc_le`: conditional $L^1$ remainder bound and conditional interval concentration bound on $\{ \pi \mid \pi(i) = p \wedge \pi(k) = j \}$ for $n \ge 1000$ and $\Lambda / n \le 1 / 451$.

**Literature-linked results**

- *theorem, close match* — Proves conditional L1 remainder and interval concentration bounds for linear permutation statistics conditioned on two fixed permutation values. (1 declaration; Bolthausen 1984; Goldstein 2005)

**Sources**: [Chen, Goldstein & Shao 2010](https://doi.org/10.1007/978-3-642-15007-4), *Normal Approximation by Stein's Method*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Bolthausen 1984](https://doi.org/10.1007/bf00533704), *An estimate of the remainder in a combinatorial central limit theorem*; [Goldstein 2005](https://doi.org/10.1017/s0021900200000693), *Berry-Esseen bounds for combinatorial central limit theorems and pattern occurrences, using zero and size biasing*


### Density-Based Stein Operators, Canonical Solutions, and Comparison Identities

`PaperLib.Probability.SteinMethod.DensityStein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SteinMethod/DensityStein.lean) · 19 public theorems · 2 definitions · 1,059 lines

Flags: 1 formalization caveat

Score-based Stein differential operators `scoreSteinOp`, canonical Stein solutions `densitySteinSol` on `(0, ∞)`, forward Stein expectation vanishing, the Ley--Reinert--Swan continuous density comparison identity, and a discrete-to-continuous standardized Stein comparison bound, together with an exponential-density specialization.

**Main declarations**

- `ProbabilityTheory.scoreSteinOp`, `ProbabilityTheory.scoreSteinOp_def`, `ProbabilityTheory.scoreSteinOp_apply`, `ProbabilityTheory.scoreSteinOp_zero`, `ProbabilityTheory.scoreSteinOp_const`, `ProbabilityTheory.scoreSteinOp_const_mul`, `ProbabilityTheory.scoreSteinOp_add`: score-based Stein differential operator and linearity.
- `ProbabilityTheory.densitySteinSol`, `ProbabilityTheory.densitySteinSol_def`, `ProbabilityTheory.densitySteinSol_apply`, `ProbabilityTheory.densitySteinSol_nonpos`, `ProbabilityTheory.densitySteinSol_of_pos`, `ProbabilityTheory.densitySteinSol_eq_neg_div_Ioi`: canonical Stein solution on `(0, ∞)` and its upper-tail representation.
- `ProbabilityTheory.hasDerivAt_densitySteinSol`, `ProbabilityTheory.scoreSteinOp_densitySteinSol`: pointwise differentiability and exact Stein ODE for `densitySteinSol`.
- `ProbabilityTheory.integral_scoreSteinOp_eq_zero`: forward Stein expectation vanishing on `(0, ∞)`.
- `ProbabilityTheory.integral_density_sub_eq_integral_densitySteinSol`: Ley--Reinert--Swan density comparison identity for two smooth positive densities on `(0, ∞)` and bounded measurable test functions.
- `ProbabilityTheory.abs_tsum_sub_le_standardized_stein`: discrete-to-continuous standardized Stein comparison inequality via telescoping summation.
- `ProbabilityTheory.hasDerivAt_exponentialPDFReal`, `ProbabilityTheory.abs_densitySteinSol_exponentialPDFReal_le`, `ProbabilityTheory.integral_exponentialPDFReal_sub_eq`: non-vacuity witness and Stein comparison identity for exponential densities.

**Literature-linked results**

- *theorem, close match* — Proves the exact score-based Stein ODE, vanishing expectation identity, Ley-Reinert-Swan continuous density comparison identity, and exponential-density specializations. (19 declarations; Ley, Reinert & Swan 2017; Chatterjee & Shao 2011)

**Sources**: [Chen, Goldstein & Shao 2010](https://doi.org/10.1007/978-3-642-15007-4), *Normal Approximation by Stein's Method*; [Nourdin & Peccati 2012](https://doi.org/10.1017/cbo9781139084659), *Normal Approximations with Malliavin Calculus*; [Ley, Reinert & Swan 2017](https://doi.org/10.1214/16-ps278), *Stein's method for comparison of univariate distributions*; [Chatterjee & Shao 2011](https://doi.org/10.1214/10-aap712), *Nonnormal approximation by Stein's method of exchangeable pairs with application to the Curie-Weiss model*


### Local Dependency Neighborhoods and Stein Wasserstein Normal Approximation

`PaperLib.Probability.SteinMethod.DependencyGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SteinMethod/DependencyGraph.lean) · 29 public theorems · 3 definitions · 1,193 lines

This module develops local dependency neighborhoods (`ProbabilityTheory.IsPairDependencyNeighborhood`) for real-valued random families, bridges from `ProbabilityTheory.IsStrongDependencyGraph` and mutual independence `ProbabilityTheory.iIndepFun`, local-dependence second-moment and fourth-moment quadratic-variance inequalities, and the Baldi–Rinott–Stein / Chen–Shao / Ross `1`-Wasserstein normal approximation bound under bounded neighborhood degree.

**Main declarations**

- `ProbabilityTheory.IsPairDependencyNeighborhood`, `ProbabilityTheory.isPairDependencyNeighborhood_iff`: symmetric closed dependency neighborhoods satisfying singleton-complement and pair-complement independence.
- `ProbabilityTheory.dependencyNeighborhood`, `ProbabilityTheory.IsStrongDependencyGraph.isPairDependencyNeighborhood`, `ProbabilityTheory.IsStrongDependencyGraph.isPairDependencyNeighborhood_of_adj`, `ProbabilityTheory.isPairDependencyNeighborhood_singleton_of_iIndepFun`: bridges from strong dependency graphs and mutually independent families.
- `ProbabilityTheory.IsPairDependencyNeighborhood.integral_sum_sq_eq`, `ProbabilityTheory.IsPairDependencyNeighborhood.integral_sum_centered_mul_sq_le`, `ProbabilityTheory.IsPairDependencyNeighborhood.integral_sum_neighborhood_mul_sub_sq_le`: local-dependence variance identity and fourth-moment quadratic-variance bounds.
- `IsPairDependencyNeighborhood.wassersteinEDist_one_sum_div_gaussianReal_le`, `IsPairDependencyNeighborhood.wassersteinEDist_one_sum_div_gaussianReal_le_ross`, `wassersteinEDist_one_sum_div_gaussianReal_le_of_iIndepFun`: `1`-Wasserstein normal approximation bounds under local dependence and mutual independence.
- `ProbabilityTheory.exists_nontrivial_localDependency_wasserstein_bound`, `ProbabilityTheory.exists_singleton_indep_not_isPairDependencyNeighborhood`: intended-domain non-vacuity witness and four-variable parity counterexample separating singleton-complement independence from pair-complement independence.

**Literature-linked results**

- *theorem, close match* — Establishes independence transfers, graph-neighborhood bridges, and singleton-independence counterexamples for pair-dependency neighborhoods. (22 declarations; Baldi & Rinott 1989; Ross 2011)
- *theorem, close match* — Proves local-dependence variance decompositions, fourth-moment quadratic bounds, and quantitative 1-Wasserstein normal approximation bounds. (7 declarations; Baldi & Rinott 1989; Chen & Shao 2004; Ross 2011)

**Sources**: [Chen, Goldstein & Shao 2010](https://doi.org/10.1007/978-3-642-15007-4), *Normal Approximation by Stein's Method*; [Stein 1986](https://doi.org/10.1214/lnms/1215466568), *Approximate Computation of Expectations*; [Baldi & Rinott 1989](https://doi.org/10.1214/aop/1176991178), *On Normal Approximations of Distributions in Terms of Dependency Graphs*; [Chen & Shao 2004](https://doi.org/10.1214/009117904000000450), *Normal approximation under local dependence*; [Ross 2011](https://doi.org/10.1214/11-ps182), *Fundamentals of Stein's method*


### Rinott's Normal Approximation Theorem for Strong Dependency Graphs

`PaperLib.Probability.SteinMethod.DependencyGraph.Rinott` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SteinMethod/DependencyGraph/Rinott.lean) · 4 public theorems · 1 definitions · 1,472 lines

This module proves Rinott's (1994, Theorem 2.2) quantitative normal approximation theorem for bounded sums `W = ∑ i : V, X i` of random variables admitting a strong dependency graph `G` (`ProbabilityTheory.IsStrongDependencyGraph`) with maximal closed neighborhood size at most `k` (`∀ i, (G.neighborSet i).ncard < k`). Under `|X i - 𝔼[X i]| ≤ B` a.s., `𝔼[W] = 0`, and `Var[W] = 1`, we prove the uniform Kolmogorov bound `P.real {ω | W ω ≤ z} - cdf (gaussianReal 0 1) z` bounded by `(2 * π)⁻¹/² * k * B + 16 * √n * k^{3/2} * B² + 10 * n * k² * B³` under standard Lean axioms via Stein's method (`ProbabilityTheory.normalSteinSol`) and piecewise-linear ramp smoothing.

**Main declarations**

- `ProbabilityTheory.IsStrongDependencyGraph.sSup_abs_measureReal_sum_sub_cdf_gaussianReal_le`: uniform Kolmogorov distance bound for `W = ∑ i : V, X i` against `gaussianReal 0 1`.
- `ProbabilityTheory.IsStrongDependencyGraph.abs_measureReal_sum_sub_cdf_gaussianReal_le`: pointwise CDF error bound `|P.real {ω | ∑ i : V, X i ω ≤ z} - cdf (gaussianReal 0 1) z|`.
- `IsStrongDependencyGraph.abs_measureReal_sum_sub_cdf_gaussianReal_le_of_degree_lt`: variant stated in terms of `G.degree i < k` under `[SimpleGraph.LocallyFinite G]`.
- `ProbabilityTheory.exists_rinott_normal_approx_witness`: nontrivial finite Rademacher witness verifying joint hypothesis consistency on `Fin 1 → Bool`.

**Literature-linked results**

- *theorem, close match* — Proves Rinott's uniform Kolmogorov-distance normal approximation bound for bounded sums admitting a bounded-degree strong dependency graph. (4 declarations; Rinott 1994; Baldi & Rinott 1989)

**Sources**: [Chen, Goldstein & Shao 2010](https://doi.org/10.1007/978-3-642-15007-4), *Normal Approximation by Stein's Method*; [Stein 1986](https://doi.org/10.1214/lnms/1215466568), *Approximate Computation of Expectations*; [Rinott 1994](https://doi.org/10.1016/0377-0427(94)90016-7), *On normal approximation rates for certain sums of dependent random variables*; [Baldi & Rinott 1989](https://doi.org/10.1214/aop/1176991178), *On Normal Approximations of Distributions in Terms of Dependency Graphs*


### Approximate-Linear Stein Exchangeable Pairs and Wasserstein Bounds

`PaperLib.Probability.SteinMethod.ExchangeablePair.ApproxLinearBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SteinMethod/ExchangeablePair/ApproxLinearBound.lean) · 13 public theorems · 1 definitions · 475 lines

General approximate-linear Stein exchangeable-pair definitions, `[Nontrivial]` Gaussian positive and negative witnesses, the approximate exchangeable-pair Stein identity for bounded measurable test functions, and Eichelsbacher–Löwe / Chen–Goldstein–Shao $1$-Wasserstein normal approximation bounds.

**Main declarations**

- `ProbabilityTheory.IsApproxLinearSteinPair`, `ProbabilityTheory.isApproxLinearSteinPair_def`, `ProbabilityTheory.isApproxLinearSteinPair_iff`, `ProbabilityTheory.IsLinearSteinPair.isApproxLinearSteinPair`, `ProbabilityTheory.isApproxLinearSteinPair_gaussianReal_neg`, `ProbabilityTheory.isApproxLinearSteinPair_gaussianReal_self_neg`, `ProbabilityTheory.not_isApproxLinearSteinPair_gaussianReal_self_zero`, `ProbabilityTheory.exists_isApproxLinearSteinPair`, `ProbabilityTheory.exists_not_isApproxLinearSteinPair`: approximate linear-regression Stein exchangeable pairs `P[W - W' | m] =ᵐ[P] lam * (W + R)` with `[Nontrivial]` positive and negative Gaussian witnesses.
- `ProbabilityTheory.IsApproxLinearSteinPair.memLp_snd`, `ProbabilityTheory.IsApproxLinearSteinPair.integrable_sub_sq`, `ProbabilityTheory.IsApproxLinearSteinPair.integral_mul_eq_of_bounded`: $L^p$ transfer and approximate exchangeable-pair Stein identity for bounded measurable test functions.
- `ProbabilityTheory.IsApproxLinearSteinPair.abs_integral_sub_gaussianReal_le`, `ProbabilityTheory.IsApproxLinearSteinPair.wassersteinEDist_map_gaussianReal_le`: approximate linear Stein $1$-Wasserstein normal approximation bounds.

**Literature-linked results**

- *theorem, close match* — Establishes Gaussian witnesses, approximate exchangeable-pair Stein identities, and 1-Wasserstein normal approximation bounds with remainder. (13 declarations; Reinert & Röllin 2009; Stein, Diaconis, Holmes & Reinert 2004; Ross 2011)

**Sources**: [Chen, Goldstein & Shao 2010](https://doi.org/10.1007/978-3-642-15007-4), *Normal Approximation by Stein's Method*; [Stein 1986](https://doi.org/10.1214/lnms/1215466568), *Approximate Computation of Expectations*; [Reinert & Röllin 2009](https://doi.org/10.1214/09-aop467), *Multivariate normal approximation with Stein's method of exchangeable pairs under a general linearity condition*; [Stein, Diaconis, Holmes & Reinert 2004](https://doi.org/10.1214/lnms/1196283797), *Use of exchangeable pairs in the analysis of simulations*; [Ross 2011](https://doi.org/10.1214/11-ps182), *Fundamentals of Stein's method*


### Exchangeable Pairs, Linear Stein Pairs, and Size-Bias Couplings

`PaperLib.Probability.SteinMethod.ExchangeablePair.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SteinMethod/ExchangeablePair/Defs.lean) · 25 public theorems · 4 definitions · 495 lines

Definitions, canonical bridges, and `[Nontrivial]` positive and negative witnesses for Charles Stein's exchangeable-pair method and size-bias coupling method.

**Main declarations**

- `ProbabilityTheory.IsExchangeablePair`, `ProbabilityTheory.IsExchangeablePair.symm`, `ProbabilityTheory.IsExchangeablePair.map_eq`, `ProbabilityTheory.isExchangeablePair_iff_exchangeableFamily`: two-variable exchangeability and equivalence with `TauCeti.Probability.ExchangeableFamily` on `Bool.rec W W'`.
- `ProbabilityTheory.IsLinearSteinPair`, `ProbabilityTheory.isLinearSteinPair_gaussianReal_neg`, `ProbabilityTheory.not_isLinearSteinPair_gaussianReal_self`, `ProbabilityTheory.exists_isLinearSteinPair`, `ProbabilityTheory.exists_not_isLinearSteinPair`: Stein linear-regression exchangeable pairs `P[W' - W | m] =ᵐ[P] -lam * W` with `[Nontrivial]` positive and negative witnesses.
- `ProbabilityTheory.IsSizeBiasCoupling`, `ProbabilityTheory.IsSizeBiasCoupling.map_eq_powerBias_one`, `ProbabilityTheory.exists_isSizeBiasCoupling`, `ProbabilityTheory.exists_not_isSizeBiasCoupling`: real size-bias couplings and bridge to `MeasureTheory.Measure.powerBias 1`.
- `ProbabilityTheory.IsDiscreteSizeBiasCoupling`, `ProbabilityTheory.IsDiscreteSizeBiasCoupling.isSizeBiasCoupling_natCast`, `ProbabilityTheory.isDiscreteSizeBiasCoupling_poissonMeasure_add_one`, `ProbabilityTheory.not_isDiscreteSizeBiasCoupling_poissonMeasure_id`, `ProbabilityTheory.exists_isDiscreteSizeBiasCoupling`, `ProbabilityTheory.exists_not_isDiscreteSizeBiasCoupling`: discrete size-bias couplings on `ℕ`, bridge to real size-bias couplings, and Poisson shift fixed-point witnesses.

**Literature-linked results**

- *theorem, close match* — Proves symmetry and distributional bridges to power-bias laws together with Gaussian and Poisson positive and negative witnesses. (25 declarations; Stein 1972; Goldstein & Rinott 1996; Stein, Diaconis, Holmes & Reinert 2004)

**Sources**: [Chen, Goldstein & Shao 2010](https://doi.org/10.1007/978-3-642-15007-4), *Normal Approximation by Stein's Method*; [Barbour, Holst & Janson 1992](https://doi.org/10.1093/oso/9780198522355.001.0001), *Poisson Approximation*; [Stein 1972](https://doi.org/10.1525/9780520423671-036), *A Bound for the Error in the Normal Approximation to the Distribution of a Sum of Dependent Random Variables*; [Goldstein & Rinott 1996](https://doi.org/10.2307/3215259), *Multivariate normal approximations by Stein's method and size bias couplings*; [Stein, Diaconis, Holmes & Reinert 2004](https://doi.org/10.1214/lnms/1196283797), *Use of exchangeable pairs in the analysis of simulations*


### Goldstein–Rinott Size-Bias Normal Bounds and Kolmogorov Gaussian Smoothing

`PaperLib.Probability.SteinMethod.ExchangeablePair.GoldsteinRinott` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SteinMethod/ExchangeablePair/GoldsteinRinott.lean) · 7 public theorems · 0 definitions · 521 lines

Refinements and consequences of discrete and continuous size-bias coupling inequalities: the monotone `min 1 r` discrete size-bias Poisson total-variation and eventwise bounds, continuous size-bias `L¹` integrability with second-moment and mean-increment identities, the Goldstein–Rinott conditional-variance `1`-Wasserstein normal approximation bounds, and the Kolmogorov-to-`W₁` standard Gaussian smoothing inequality.

**Main declarations**

- `ProbabilityTheory.IsDiscreteSizeBiasCoupling.tvDist_map_poissonMeasure_le_min`, `ProbabilityTheory.IsDiscreteSizeBiasCoupling.abs_measureReal_sub_poissonMeasure_le_min`: monotone discrete size-bias `min 1 r` Poisson bounds in total variation and on events.
- `ProbabilityTheory.IsSizeBiasCoupling.integrable_and_mul_integral_eq_sq`, `ProbabilityTheory.IsSizeBiasCoupling.integral_sub_eq_variance_div`, `ProbabilityTheory.IsSizeBiasCoupling.wassersteinEDist_map_sub_div_gaussianReal_le_of_variance`, `ProbabilityTheory.IsSizeBiasCoupling.` `wassersteinEDist_map_sub_div_gaussianReal_le_goldsteinRinott`: continuous size-bias `L¹` integrability, second-moment and mean-increment identities, and Goldstein–Rinott conditional-variance `W₁` normal approximation bounds.
- `ProbabilityTheory.abs_measureReal_Iic_sub_gaussianReal_le_two_mul_sqrt_wasserstein`: Kolmogorov-to-`W₁` standard Gaussian smoothing inequality.

**Literature-linked results**

- *theorem, close match* — Proves monotone discrete size-bias Poisson bounds, Goldstein-Rinott conditional-variance 1-Wasserstein normal bounds, and Kolmogorov-to-W1 Gaussian smoothing. (7 declarations; Goldstein & Rinott 1996; Ross 2011)

**Sources**: [Chen, Goldstein & Shao 2010](https://doi.org/10.1007/978-3-642-15007-4), *Normal Approximation by Stein's Method*; [Barbour, Holst & Janson 1992](https://doi.org/10.1093/oso/9780198522355.001.0001), *Poisson Approximation*; [Goldstein & Rinott 1996](https://doi.org/10.2307/3215259), *Multivariate normal approximations by Stein's method and size bias couplings*; [Ross 2011](https://doi.org/10.1214/11-ps182), *Fundamentals of Stein's method*


### Shao–Zhang Kolmogorov–Smirnov Normal Bounds for Exchangeable Pairs

`PaperLib.Probability.SteinMethod.ExchangeablePair.KolmogorovBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SteinMethod/ExchangeablePair/KolmogorovBound.lean) · 2 public theorems · 3 definitions · 1,415 lines

Indicator Stein solution regularity, Mills-ratio bounds, and Shao–Zhang (2019) unbounded and bounded-increment Kolmogorov–Smirnov normal approximation bounds for approximate-linear Stein exchangeable pairs.

**Main declarations**

- `ProbabilityTheory.IsApproxLinearSteinPair.kolmogorovSmirnovDist_map_gaussianReal_le` and `ProbabilityTheory.IsApproxLinearSteinPair. kolmogorovSmirnovDist_map_gaussianReal_le_of_abs_sub_le` provide the Shao–Zhang unbounded-increment and bounded-increment Kolmogorov–Smirnov normal approximation bounds.

**Literature-linked results**

- *theorem, close match* — Proves Shao-Zhang unbounded-increment and bounded-increment Kolmogorov-Smirnov normal approximation bounds for approximate-linear Stein exchangeable pairs. (2 declarations; Shao & Zhang 2018; Chen & Shao 2004)

**Sources**: [Chen, Goldstein & Shao 2010](https://doi.org/10.1007/978-3-642-15007-4), *Normal Approximation by Stein's Method*; [Stein 1986](https://doi.org/10.1214/lnms/1215466568), *Approximate Computation of Expectations*; [Shao & Zhang 2018](https://doi.org/10.1214/18-aop1255), *Berry-Esseen bounds of normal and nonnormal approximation for unbounded exchangeable pairs*; [Chen & Shao 2004](https://doi.org/10.1214/009117904000000450), *Normal approximation under local dependence*


### Exchangeable-Pair Stein Identity and Wasserstein Normal Approximation Bounds

`PaperLib.Probability.SteinMethod.ExchangeablePair.NormalBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SteinMethod/ExchangeablePair/NormalBound.lean) · 13 public theorems · 0 definitions · 660 lines

Antisymmetric expectation vanishing, first- and second-moment identities, the exchangeable-pair Stein identity for bounded measurable and `C¹` bounded-derivative test functions, and Charles Stein's `1`-Wasserstein normal approximation theorem with cubic-moment and variance corollaries.

**Main declarations**

- `ProbabilityTheory.IsExchangeablePair.integral_eq_zero_of_antisymm_map`, `ProbabilityTheory.IsExchangeablePair.integral_eq_zero_of_antisymm`, `ProbabilityTheory.IsExchangeablePair.memLp_iff`: antisymmetric expectation vanishing and `Lᵖ` preservation across coordinates of an exchangeable pair.
- `ProbabilityTheory.IsLinearSteinPair.integral_fst_eq_zero`, `ProbabilityTheory.IsLinearSteinPair.integral_snd_eq_zero`, `ProbabilityTheory.IsLinearSteinPair.memLp_snd`, `ProbabilityTheory.IsLinearSteinPair.integrable_sub_sq`, `ProbabilityTheory.IsLinearSteinPair.integral_sub_sq_eq`: moment identities for linear Stein exchangeable pairs.
- `ProbabilityTheory.IsLinearSteinPair.integral_mul_eq_of_bounded`, `ProbabilityTheory.IsLinearSteinPair.integral_mul_eq`: exchangeable-pair Stein identities for bounded measurable and `C¹` bounded-derivative test functions.
- `ProbabilityTheory.IsLinearSteinPair.wassersteinEDist_map_gaussianReal_le`, `ProbabilityTheory.IsLinearSteinPair.wassersteinEDist_gaussianReal_le_of_cube`, `ProbabilityTheory.IsLinearSteinPair.wassersteinEDist_gaussianReal_le_of_variance`: Stein's exchangeable-pair $W_1$ normal approximation theorem and its cubic-moment and variance corollaries.

**Literature-linked results**

- *theorem, close match* — Establishes antisymmetric expectation vanishing, linear Stein-pair moment identities, and Stein's 1-Wasserstein normal approximation theorem with cubic-moment and variance corollaries. (13 declarations; Stein 1972; Stein, Diaconis, Holmes & Reinert 2004; Ross 2011)

**Sources**: [Chen, Goldstein & Shao 2010](https://doi.org/10.1007/978-3-642-15007-4), *Normal Approximation by Stein's Method*; [Stein 1986](https://doi.org/10.1214/lnms/1215466568), *Approximate Computation of Expectations*; [Stein 1972](https://doi.org/10.1525/9780520423671-036), *A Bound for the Error in the Normal Approximation to the Distribution of a Sum of Dependent Random Variables*; [Stein, Diaconis, Holmes & Reinert 2004](https://doi.org/10.1214/lnms/1196283797), *Use of exchangeable pairs in the analysis of simulations*; [Ross 2011](https://doi.org/10.1214/11-ps182), *Fundamentals of Stein's method*


### Size-Bias Coupling Bounds for Poisson and Normal Approximation

`PaperLib.Probability.SteinMethod.ExchangeablePair.SizeBias` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SteinMethod/ExchangeablePair/SizeBias.lean) · 4 public theorems · 0 definitions · 522 lines

Quantitative approximation inequalities derived from discrete and continuous size-bias couplings: discrete Poisson total-variation bounds via the Chen–Stein method (with second-moment identity and monotone-coupling variance corollary) and the continuous size-bias `1`-Wasserstein normal approximation bound.

**Main declarations**

- `ProbabilityTheory.IsDiscreteSizeBiasCoupling.tvDist_map_poissonMeasure_le`, `ProbabilityTheory.IsDiscreteSizeBiasCoupling.integrable_and_mul_integral_eq_sq`, `ProbabilityTheory.IsDiscreteSizeBiasCoupling.tvDist_map_poissonMeasure_le_of_ae_le`: discrete size-bias coupling total-variation bounds against `ProbabilityTheory.poissonMeasure`, automatic `L¹` integrability and second-moment identity, and monotone-coupling variance bound.
- `ProbabilityTheory.IsSizeBiasCoupling.wassersteinEDist_map_sub_div_gaussianReal_le`: continuous size-bias coupling $W_1$ normal approximation bound.

**Literature-linked results**

- *theorem, close match* — Proves discrete size-bias Chen-Stein total-variation Poisson bounds and continuous size-bias 1-Wasserstein normal approximation bounds. (4 declarations; Goldstein & Rinott 1996; Arratia, Goldstein & Gordon 1990; Ross 2011)

**Sources**: [Barbour, Holst & Janson 1992](https://doi.org/10.1093/oso/9780198522355.001.0001), *Poisson Approximation*; [Chen, Goldstein & Shao 2010](https://doi.org/10.1007/978-3-642-15007-4), *Normal Approximation by Stein's Method*; [Goldstein & Rinott 1996](https://doi.org/10.2307/3215259), *Multivariate normal approximations by Stein's method and size bias couplings*; [Arratia, Goldstein & Gordon 1990](https://doi.org/10.1214/ss/1177012015), *Poisson Approximation and the Chen-Stein Method*; [Ross 2011](https://doi.org/10.1214/11-ps182), *Fundamentals of Stein's method*


### Exponential Stein Equation, Magic-Factor Regularity, and Reflected Wasserstein Bounds

`PaperLib.Probability.SteinMethod.ExponentialEquation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SteinMethod/ExponentialEquation.lean) · 63 public theorems · 6 definitions · 1,418 lines

Flags: 2 formalization caveats

Univariate Stein's method for exponential approximation on `[0, ∞)` associated with the drift-diffusion generator `(1 / 2) * σ² * f''(x) - θ * f'(x)` (`σ², θ > 0`, rate `λ = 2 * θ / σ² > 0`), canonical globally `C²(ℝ)` Stein solutions via clamped difference-quotient integrals, global magic-factor derivative and growth bounds, integral Taylor remainder estimates, Neumann boundary characterization of `ProbabilityTheory.expMeasure`, and quantitative `1`-Wasserstein (`TauCeti.wassersteinEDist 1`) exponential approximation bounds for stationary reflected increments `Q⁺ = Q + D + U`.

**Main declarations**

- `ProbabilityTheory.expSteinOp`, `ProbabilityTheory.expSteinTailDeriv`, `ProbabilityTheory.expSteinSecondDeriv`, `ProbabilityTheory.expSteinFirstDeriv`, `ProbabilityTheory.expSteinSol`: exponential Stein differential operator, tail first-derivative kernel, clamped second-derivative kernel, and canonical globally `C²` Stein solution.
- `ProbabilityTheory.contDiff_two_expSteinSol`, `ProbabilityTheory.expSteinFirstDeriv_eq_expSteinTailDeriv`, `ProbabilityTheory.expSteinOp_expSteinSol_of_lipschitzWith`, `ProbabilityTheory.expSteinOp_expSteinSol`: global `C²(ℝ)` smoothness, tail-kernel agreement on `[0, ∞)`, and exact Stein ODE on `[0, ∞)`.
- `ProbabilityTheory.abs_deriv_deriv_expSteinSol_le`, `ProbabilityTheory.abs_deriv_deriv_expSteinSol_sub_le`, `ProbabilityTheory.abs_deriv_expSteinSol_le`, `ProbabilityTheory.abs_expSteinSol_le`, `ProbabilityTheory.abs_sub_taylor_two_le`, `ProbabilityTheory.abs_sub_sub_deriv_add_mul_le`: global magic-factor bounds and integral Taylor remainder inequalities.
- `ProbabilityTheory.integral_expSteinOp_expMeasure_eq_neg_mul_deriv_zero`, `ProbabilityTheory.integral_expSteinOp_expMeasure_of_deriv_zero`, `ProbabilityTheory.integral_expSteinOp_id_expMeasure`, `ProbabilityTheory.SatisfiesExpStein`, `ProbabilityTheory.eq_expMeasure_iff_satisfiesExpStein`: Neumann boundary expectation formula, boundary-condition sharpness, and Stein characterization of `expMeasure`.
- `ProbabilityTheory.abs_integral_sub_expMeasure_le_of_reflected`, `ProbabilityTheory.wassersteinEDist_one_map_expMeasure_le_of_reflected`, `ProbabilityTheory.wassersteinEDist_one_map_const_mul_expMeasure_le_of_reflected`, `ProbabilityTheory.wassersteinEDist_one_map_const_mul_expMeasure_le_of_reflected_variance`: quantitative `1`-Lipschitz and `1`-Wasserstein exponential approximation bounds for stationary reflected steps.

**Literature-linked results**

- *theorem, close match* — Establishes global C2 smoothness, exact exponential Stein ODE satisfaction on the nonnegative half-line, and Lipschitz derivative bounds for expSteinSol. (50 declarations; Peköz & Röllin 2011; Ross 2011)
- *theorem, close match* — Proves the Neumann-boundary Stein characterization of the exponential distribution and quantitative 1-Wasserstein bounds for stationary reflected increments. (13 declarations; Peköz & Röllin 2011; Ley, Reinert & Swan 2017)

**Sources**: [Chen, Goldstein & Shao 2010](https://doi.org/10.1007/978-3-642-15007-4), *Normal Approximation by Stein's Method*; [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*; [Peköz & Röllin 2011](https://doi.org/10.1214/10-aop559), *New rates for exponential approximation and the theorems of Rényi and Yaglom*; [Ross 2011](https://doi.org/10.1214/11-ps182), *Fundamentals of Stein's method*; [Ley, Reinert & Swan 2017](https://doi.org/10.1214/16-ps278), *Stein's method for comparison of univariate distributions*


### Shifted-Geometric Stein Method and Waiting Times for Unbordered Patterns

`PaperLib.Probability.SteinMethod.GeometricPattern` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SteinMethod/GeometricPattern.lean) · 31 public theorems · 8 definitions · 1,331 lines

Flags: 2 formalization caveats

This file develops Stein's method for shifted geometric approximation on the positive integers (`ProbabilityTheory.shiftedGeometricMeasure`) and proves Peköz's total-variation bound for the first waiting time of an unbordered (self-non-overlapping) pattern of length `k ≥ 1` in an independent identically distributed sequence, together with the induced perturbation bound for parallel pattern waiting times stopped at a zero-truncated Poisson count.

**Main declarations**

- **Shifted-geometric Stein equation (`ProbabilityTheory`)**: `ProbabilityTheory.shiftedGeometricSteinDelta`, `ProbabilityTheory.abs_shiftedGeometricSteinDelta_le_one`, `ProbabilityTheory.shiftedGeometricSteinSol`, `ProbabilityTheory.shiftedGeometricSteinSol_spec`, `ProbabilityTheory.summable_abs_measureReal_eq_sub_mul_gt`, `ProbabilityTheory.tvDist_div_two_shiftedGeometricMeasure_le_of_rec`, `ProbabilityTheory.tvDist_shiftedGeometricMeasure_le_of_rec`.
- **Unbordered patterns and Peköz's geometric approximation (`ProbabilityTheory`)**: `ProbabilityTheory.IsUnborderedPattern`, `ProbabilityTheory.firstPatternWaitingTime`, `ProbabilityTheory.measurable_firstPatternWaitingTime`, `ProbabilityTheory.measure_firstPatternWaitingTime_eq_zero`, `ProbabilityTheory.integrable_firstPatternWaitingTime`, `ProbabilityTheory.measureReal_firstPatternWaitingTime_eq_of_unbordered`, `ProbabilityTheory.pekoz_tvDist_div_two_firstPatternWaitingTime_le`, `ProbabilityTheory.pekoz_tvDist_firstPatternWaitingTime_le`.
- **Zero-truncated Poisson stopped parallel systems and witnesses (`ProbabilityTheory`)**: `ProbabilityTheory.tvDist_div_two_stoppedMax_zeroTruncatedPoisson_nat_le`, `ProbabilityTheory.tvDist_stoppedMax_zeroTruncatedPoisson_nat_le`, `ProbabilityTheory.tvDist_div_two_ztpMax_firstPatternWaitingTime_le`, `ProbabilityTheory.tvDist_ztpMax_firstPatternWaitingTime_le`, `ProbabilityTheory.isUnborderedPattern_len_one`, `ProbabilityTheory.isUnborderedPattern_false_true`, `ProbabilityTheory.exists_firstPatternWaitingTime_len_one_tvDist_eq_zero`, `ProbabilityTheory.exists_firstPatternWaitingTime_false_true_witness`.

**Literature-linked results**

- *theorem, close match* — Proves uniform increment bounds, the exact shifted-geometric Stein equation, and memoryless hazard-defect total-variation inequalities. (13 declarations; Peköz 1996; Ross 2011)
- *theorem, close match* — Establishes Pekoz's total-variation geometric approximation bound for the first waiting time of an unbordered pattern in an i.i.d. sequence and zero-truncated Poisson maxima. (18 declarations; Peköz 1996; Arratia, Goldstein & Gordon 1989)

**Sources**: [Barbour, Holst & Janson 1992](https://doi.org/10.1093/oso/9780198522355.001.0001), *Poisson Approximation*; [Stein 1986](https://doi.org/10.1214/lnms/1215466568), *Approximate Computation of Expectations*; [Peköz 1996](https://doi.org/10.1017/s0021900200100142), *Stein's method for geometric approximation*; [Arratia, Goldstein & Gordon 1989](https://doi.org/10.1214/aop/1176991491), *Two Moments Suffice for Poisson Approximations: The Chen-Stein Method*; [Ross 2011](https://doi.org/10.1214/11-ps182), *Fundamentals of Stein's method*


### Stein's Method: Berry–Esseen Bounds for `m`-Dependent Sums

`PaperLib.Probability.SteinMethod.LocalBerryEsseen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SteinMethod/LocalBerryEsseen.lean) · 8 public theorems · 2 definitions · 1,470 lines

This module develops Stein's method of normal approximation for finite sums of `m`-dependent bounded real random variables on a probability space `(Ω, P)`:

1. **Variance upper bound for `m`-dependent bounded sums**: `ProbabilityTheory.IsMDependent.variance_sum_le` and `ProbabilityTheory.IsMDependent.variance_sum_le_half` prove that if `X : Fin n → Ω → ℝ` is `m`-dependent and a.e. valued in `[a i, a i + B]` (`0 ≤ B`), then `Var[∑ i, X i; P] ≤ n * (2 * m + 1) * B ^ 2 / 4 ≤ n * (m + 1) * B ^ 2 / 2`.
2. **Quantitative Stein Berry–Esseen theorem for `m`-dependent bounded sums**: `ProbabilityTheory.IsMDependent.sSup_abs_measureReal_sum_sub_div_le_cdf_gaussianReal` and its pointwise form `ProbabilityTheory.IsMDependent.abs_measureReal_sum_sub_div_le_cdf_gaussianReal` establish `sup_w |P((∑ i (X i - E[X i])) / σ ≤ w) - Φ(w)|` is at most `45 * n * (m + 1) ^ 2 * B ^ 3 / σ ^ 3`.
3. **Nontrivial positive witnesses and sharpness counterexamples**: `ProbabilityTheory.exists_stein_mDependent_zero_bernoulli_witness`, `ProbabilityTheory.exists_stein_mDependent_one_movingSum_witness`, `ProbabilityTheory.exists_stein_mDependent_zero_variance_counterexample`, and `ProbabilityTheory.exists_stein_mDependent_identical_counterexample`.

**Main declarations**

- `ProbabilityTheory.IsMDependent.variance_sum_le`, `ProbabilityTheory.IsMDependent.variance_sum_le_half`
- `ProbabilityTheory.IsMDependent.abs_measureReal_sum_sub_div_le_cdf_gaussianReal`, `ProbabilityTheory.IsMDependent.sSup_abs_measureReal_sum_sub_div_le_cdf_gaussianReal`
- `ProbabilityTheory.exists_stein_mDependent_zero_bernoulli_witness`, `ProbabilityTheory.exists_stein_mDependent_one_movingSum_witness`, `ProbabilityTheory.exists_stein_mDependent_zero_variance_counterexample`, `ProbabilityTheory.exists_stein_mDependent_identical_counterexample`

**Literature-linked results**

- *theorem, close match* — Proves variance upper bounds, quantitative Kolmogorov Berry-Esseen bounds, and sharpness witnesses for finite sums of bounded m-dependent random variables. (8 declarations; Stein 1972; Chen & Shao 2004)

**Sources**: [Chen, Goldstein & Shao 2010](https://doi.org/10.1007/978-3-642-15007-4), *Normal Approximation by Stein's Method*; [Stein 1986](https://doi.org/10.1214/lnms/1215466568), *Approximate Computation of Expectations*; [Stein 1972](https://doi.org/10.1525/9780520423671-036), *A Bound for the Error in the Normal Approximation to the Distribution of a Sum of Dependent Random Variables*; [Chen & Shao 2004](https://doi.org/10.1214/009117904000000450), *Normal approximation under local dependence*


### Stein's Method Under Local Dependence and Gaussian Kolmogorov–Wasserstein Bounds

`PaperLib.Probability.SteinMethod.LocalDependence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SteinMethod/LocalDependence.lean) · 34 public theorems · 3 definitions · 935 lines

Local-dependence neighborhood structures for finite families of real-valued random variables, factor-support constructors from mutually independent coordinates, the local-dependence variance decomposition, the Chen–Goldstein–Shao `1`-Wasserstein normal approximation bound (with variance, bounded-summand, singleton-neighborhood, and Rademacher specializations), and the Gaussian Kolmogorov–Wasserstein smoothing inequality with strict-tail and two-sided rejection-region bounds.

**Main declarations**

- `ProbabilityTheory.localDepNeighborhoodSum`, `ProbabilityTheory.IsLocalDependencyNeighborhood`: neighborhood partial sums and the `[DecidableEq ι]`-free local-dependence predicate.
- `ProbabilityTheory.isLocalDependencyNeighborhood_of_iIndepFun`, `ProbabilityTheory.isLocalDependencyNeighborhood_of_iIndepFun_dependsOn`, `ProbabilityTheory.isLocalDependencyNeighborhood_pi`: factor-support constructors.
- `ProbabilityTheory.integral_sq_sum_eq_sum_integral_mul_localDepNeighborhoodSum`: exact second moment decomposition under local dependence.
- `ProbabilityTheory.wassersteinEDist_one_localDependence_l1_le`, `ProbabilityTheory.wassersteinEDist_one_localDependence_variance_le`, `ProbabilityTheory.exists_rademacher_localDependence_witness`: Chen–Goldstein–Shao local-dependence `1`-Wasserstein normal approximation bounds and Rademacher witness.
- `ProbabilityTheory.abs_cdf_sub_gaussianReal_zero_one_le_two_mul_sqrt_wasserstein`, `ProbabilityTheory.kolmogorovSmirnovDist_gaussianReal_zero_one_le`, `ProbabilityTheory.abs_measureReal_Iio_sub_cdf_gaussianReal_zero_one_le`, `ProbabilityTheory.measureReal_lt_or_gt_ge_of_wassersteinEDist_one_le`: Gaussian Kolmogorov–Wasserstein smoothing inequalities and two-sided tail lower bounds.
- Following Chen, Goldstein & Shao, *Normal Approximation by Stein's Method*, Springer, 2011, Section 4.7, and Nourdin & Peccati, *Normal Approximations with Malliavin Calculus*, Cambridge University Press, 2012, Appendix C:
- `\label{def:stein-local-dep-neighborhood}`: `localDepNeighborhoodSum`, `IsLocalDependencyNeighborhood`, `sum_sub_localDepNeighborhoodSum_eq_compl`, `sum_sub_localDepNeighborhoodSum_eq`.
- `\label{prop:stein-local-dep-factor-variance}`: `isLocalDependencyNeighborhood_of_iIndepFun`, `isLocalDependencyNeighborhood_of_iIndepFun_dependsOn`, `isLocalDependencyNeighborhood_pi`, `isLocalDependencyNeighborhood_singleton_of_iIndepFun`, `integral_sq_sum_eq_sum_integral_mul_localDepNeighborhoodSum`.
- `\label{thm:stein-local-dep-wasserstein}`: `wassersteinEDist_one_localDependence_l1_le`, `wassersteinEDist_one_localDependence_variance_le`, `wassersteinEDist_one_localDependence_l1_le_of_bdd`, `wassersteinEDist_one_localDependence_variance_le_of_bdd`, `wassersteinEDist_one_singleton_localDependence_le`, `wassersteinEDist_one_sum_div_sqrt_card_le_of_abs_eq_one`, `exists_rademacher_localDependence_witness`.
- `\label{prop:stein-kolmogorov-wasserstein}`: `abs_cdf_sub_gaussianReal_zero_one_le_mul_sqrt_wasserstein`, `abs_cdf_sub_gaussianReal_zero_one_le_two_mul_sqrt_wasserstein`, `kolmogorovSmirnovDist_gaussianReal_zero_one_le_sharp`, `kolmogorovSmirnovDist_gaussianReal_zero_one_le`, `kolmogorovSmirnovDist_gaussianReal_zero_one_le_of_le`, `abs_measureReal_Iio_sub_cdf_gaussianReal_zero_one_le_sharp`, `abs_measureReal_Iio_sub_cdf_gaussianReal_zero_one_le`, `measureReal_lt_or_gt_ge_of_wassersteinEDist_one_ne_top`, `measureReal_lt_or_gt_ge_of_wassersteinEDist_one_le`.

**Literature-linked results**

- *theorem, close match* — Proves factor-support constructors, exact local-dependence second-moment decompositions, and 1-Wasserstein normal approximation bounds. (25 declarations; Chen & Shao 2004; Ross 2011)
- *theorem, close match* — Establishes sharp Gaussian Kolmogorov-to-Wasserstein smoothing inequalities and two-sided tail lower bounds. (9 declarations; Ross 2011; Nourdin & Peccati 2008)

**Sources**: [Chen, Goldstein & Shao 2010](https://doi.org/10.1007/978-3-642-15007-4), *Normal Approximation by Stein's Method*; [Nourdin & Peccati 2012](https://doi.org/10.1017/cbo9781139084659), *Normal Approximations with Malliavin Calculus*; [Chen & Shao 2004](https://doi.org/10.1214/009117904000000450), *Normal approximation under local dependence*; [Ross 2011](https://doi.org/10.1214/11-ps182), *Fundamentals of Stein's method*; [Nourdin & Peccati 2008](https://doi.org/10.1007/s00440-008-0162-x), *Stein's method on Wiener chaos*


### Multivariate Gaussian Stein and Bonnet–Price Identities

`PaperLib.Probability.SteinMethod.MultivariateNormal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SteinMethod/MultivariateNormal.lean) · 54 public theorems · 6 definitions · 1,362 lines

Euclidean Hessian matrices on `EuclideanSpace ℝ ι`, polynomial-growth and bounded-Hessian Bochner integrability under `ProbabilityTheory.multivariateGaussian`, first-order multivariate Gaussian Stein integration-by-parts identities for arbitrary positive-semidefinite covariance matrices `S` (including rank-deficient / singular Gaussians), the second-order Bonnet–Price (Opper–Winther) covariance-Hessian matrix identity, and explicit planar (`Fin 2`) positive and negative witnesses.

**Main declarations**

- `ProbabilityTheory.euclidHessianMatrix`, `ProbabilityTheory.isSymm_euclidHessianMatrix`, `ProbabilityTheory.euclidHessianMatrix_half_inner_sub_toEuclideanLin_of_isSymm`, `ProbabilityTheory.euclidHessianMatrix_sum_comp_inner`: Euclidean Hessian matrix, Schwarz symmetry, shifted quadratic-form Hessian, and sum-of-ridge-functions Hessian formula.
- `ProbabilityTheory.integrable_multivariateGaussian_of_le_one_add_norm_pow`, `ProbabilityTheory.integrable_sub_smul_multivariateGaussian_of_le_one_add_norm_pow`, `ProbabilityTheory.integrable_sub_mul_sub_smul_multivariateGaussian_of_le_one_add_norm_pow`, `ProbabilityTheory.hasPolynomialGrowth_gradient_of_hasPolynomialGrowth_fderiv_gradient`, `ProbabilityTheory.hasPolynomialGrowth_of_hasPolynomialGrowth_fderiv_gradient`, `ProbabilityTheory.norm_gradient_le_of_norm_fderiv_gradient_le`, `ProbabilityTheory.abs_le_of_norm_fderiv_gradient_le`: polynomial-growth and bounded-Hessian growth and Bochner integrability under `multivariateGaussian m S`.
- `ProbabilityTheory.integral_sub_mul_multivariateGaussian`, `ProbabilityTheory.integral_sub_smul_multivariateGaussian`, `ProbabilityTheory.integral_sub_integral_smul_sub_multivariateGaussian`, `ProbabilityTheory.integral_sub_integral_smul_multivariateGaussian`: first-order multivariate Gaussian Stein identities for positive-semidefinite `S`.
- `ProbabilityTheory.bonnetPrice_multivariateGaussian_of_integrable`, `ProbabilityTheory.bonnetPrice_multivariateGaussian_of_hasPolynomialGrowth`, `ProbabilityTheory.bonnetPrice_multivariateGaussian_of_norm_fderiv_gradient_le`: second-order multivariate Bonnet–Price covariance-Hessian identities.
- `ProbabilityTheory.planarVec`, `ProbabilityTheory.planarPosDefCov`, `ProbabilityTheory.planarRankOneCov`, `ProbabilityTheory.planarIsotropicRademacher`, `ProbabilityTheory.planarDiagonalTwoPoint`: explicit planar positive-definite, rank-one degenerate, and non-Gaussian counterexample witnesses.

**Literature-linked results**

- *theorem, close match* — Proves polynomial-growth Bochner integrability, first-order multivariate Gaussian Stein identities for general positive-semidefinite covariances, and second-order Bonnet-Price Hessian identities. (40 declarations; Reinert & Röllin 2009; Nourdin, Peccati & Réveillac 2010)
- *theorem, close match* — Establishes positive-definite and rank-one planar Gaussian witnesses together with isotropic Rademacher counterexamples to multivariate Stein and Bonnet-Price identities. (14 declarations; Reinert & Röllin 2009; Ross 2011)

**Sources**: [Nourdin & Peccati 2012](https://doi.org/10.1017/cbo9781139084659), *Normal Approximations with Malliavin Calculus*; [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Reinert & Röllin 2009](https://doi.org/10.1214/09-aop467), *Multivariate normal approximation with Stein's method of exchangeable pairs under a general linearity condition*; [Nourdin, Peccati & Réveillac 2010](https://doi.org/10.1214/08-aihp308), *Multivariate normal approximation using Stein’s method and Malliavin calculus*; [Ross 2011](https://doi.org/10.1214/11-ps182), *Fundamentals of Stein's method*


### Product-Measure Total-Variation Telescoping and Barbour's Multivariate Le Cam Inequality

`PaperLib.Probability.SteinMethod.MultivariatePoisson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SteinMethod/MultivariatePoisson.lean) · 46 public theorems · 0 definitions · 1,194 lines

General product-measure, independent-sum, sequential-decorrelation, and partition-mixture total-variation inequalities, univariate and multivariate Poisson rate-perturbation bounds, the exact single-step categorical-to-Poisson total-variation identity, and Barbour's multivariate Le Cam inequality for sums of independent at-most-one-hit count vectors.

**Main declarations**

- **Product-measure, convolution, and mixture TV inequalities (`MeasureTheory`)**: `MeasureTheory.tvDist_prod_right`, `MeasureTheory.tvDist_prod_left`, `MeasureTheory.tvDist_prod_le`, `MeasureTheory.tvDist_prod_div_two_le`, `MeasureTheory.tvDist_pi_le`, `MeasureTheory.tvDist_pi_div_two_le`, `MeasureTheory.tvDist_conv_le`, `MeasureTheory.tvDist_conv_div_two_le`, `MeasureTheory.tvDist_finset_sum_smul_le`, `MeasureTheory.tvDist_finset_sum_smul_ofReal_le`, `MeasureTheory.tvDist_finset_sum_smul_ofReal_div_two_le`.
- **Independent sums, sequential decorrelation, and partition disintegration**: `ProbabilityTheory.tvDist_map_finset_sum_le_of_iIndepFun`, `ProbabilityTheory.tvDist_map_finset_sum_div_two_le_of_iIndepFun`, `ProbabilityTheory.tvDist_map_sum_le_of_iIndepFun`, `ProbabilityTheory.tvDist_map_sum_div_two_le_of_iIndepFun`, `ProbabilityTheory.tvDist_map_pi_le_sum_prefix`, `ProbabilityTheory.tvDist_map_pi_div_two_le_sum_prefix`, `ProbabilityTheory.tvDist_map_pi_le_sum_suffix`, `ProbabilityTheory.tvDist_map_pi_div_two_le_sum_suffix`, `ProbabilityTheory.tvDist_map_sum_pi_le_sum_prefix`, `ProbabilityTheory.tvDist_map_sum_pi_div_two_le_sum_prefix`, `ProbabilityTheory.tvDist_map_sum_pi_le_sum_suffix`, `ProbabilityTheory.tvDist_map_sum_pi_div_two_le_sum_suffix`, `ProbabilityTheory.tvDist_map_le_sum_cond_of_partition`, `ProbabilityTheory.tvDist_map_div_two_le_sum_cond_of_partition`, `ProbabilityTheory.tvDist_map_le_sum_cond_const_of_partition`, `ProbabilityTheory.tvDist_map_div_two_le_sum_cond_const_of_partition`.
- **Poisson rate-perturbation inequalities (`ProbabilityTheory`)**: `ProbabilityTheory.tvDist_poissonMeasure_le_two_mul_one_sub_exp`, `ProbabilityTheory.tvDist_poissonMeasure_div_two_le_one_sub_exp`, `ProbabilityTheory.tvDist_poissonMeasure_le`, `ProbabilityTheory.tvDist_poissonMeasure_div_two_le`, `ProbabilityTheory.tvDist_pi_poissonMeasure_le_two_mul_sum_one_sub_exp`, `ProbabilityTheory.tvDist_pi_poissonMeasure_div_two_le_sum_one_sub_exp`, `ProbabilityTheory.tvDist_pi_poissonMeasure_le`, `ProbabilityTheory.tvDist_pi_poissonMeasure_div_two_le`.
- **Single-step categorical identity and Barbour's multivariate Le Cam theorem**: `ProbabilityTheory.map_sum_pi_pi_poissonMeasure`, `ProbabilityTheory.sum_measureReal_eq_single_one_eq_measureReal_ne_zero`, `ProbabilityTheory.tvDist_map_pi_poissonMeasure_eq_of_ae_sum_le_one`, `ProbabilityTheory.tvDist_map_pi_poissonMeasure_div_two_eq_of_ae_sum_le_one`, `ProbabilityTheory.tvDist_map_pi_poissonMeasure_le_two_mul_sq_of_ae_sum_le_one`, `ProbabilityTheory.tvDist_map_pi_poissonMeasure_div_two_le_sq_of_ae_sum_le_one`, `ProbabilityTheory.tvDist_map_sum_pi_poissonMeasure_le_two_mul_sum_mul_one_sub_exp`, `ProbabilityTheory.tvDist_map_sum_pi_poissonMeasure_div_two_le_sum_mul_one_sub_exp`, `ProbabilityTheory.tvDist_map_sum_pi_poissonMeasure_le_two_mul_sum_sq`, `ProbabilityTheory.tvDist_map_sum_pi_poissonMeasure_div_two_le_sum_sq`, `ProbabilityTheory.exists_fin_two_multivariateLeCam_pos_and_lt_sum_sq`.

**Literature-linked results**

- *theorem, close match* — Proves product-measure, convolution, mixture, sequential-decorrelation, and partition-disintegration total-variation telescoping inequalities. (27 declarations; Barbour 1988; Chen 1975)
- *theorem, close match* — Establishes Poisson rate-perturbation bounds, exact categorical-to-Poisson single-step total-variation identities, and Barbour's multivariate Le Cam inequality. (19 declarations; Barbour 1988; Le Cam 1960)

**Sources**: [Barbour, Holst & Janson 1992](https://doi.org/10.1093/oso/9780198522355.001.0001), *Poisson Approximation*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Barbour 1988](https://doi.org/10.1017/s0021900200040341), *Stein's method and Poisson process convergence*; [Chen 1975](https://doi.org/10.1214/aop/1176996359), *Poisson Approximation for Dependent Trials*; [Le Cam 1960](https://doi.org/10.2140/pjm.1960.10.1181), *An approximation theorem for the Poisson binomial distribution*


### Normal Stein Operator, Canonical Solution, ODE, and Bounded Regularity

`PaperLib.Probability.SteinMethod.NormalEquation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SteinMethod/NormalEquation/Basic.lean) · 56 public theorems · 3 definitions · 673 lines

Foundational univariate normal Stein operators, canonical Stein solution, two-sided Gaussian tail balance, exact `C¹` ODE solution and uniqueness, Gaussian Mills-ratio inequalities, and bounded continuous regularity estimates over `ProbabilityTheory.gaussianReal`.

**Main declarations**

- `ProbabilityTheory.gaussianSteinOp`, `ProbabilityTheory.normalSteinOp`, `ProbabilityTheory.normalSteinSol`: Stein differential operators and canonical Stein solution.
- `ProbabilityTheory.normalSteinSol_eq_inv_gaussianPDFReal_mul_integral`, `ProbabilityTheory.setIntegral_Iic_sub_integral_gaussianPDFReal_eq_neg_Ioi`, `ProbabilityTheory.normalSteinSol_eq_neg_exp_mul_setIntegral_Ioi`: density and two-sided tail representations.
- `ProbabilityTheory.hasDerivAt_normalSteinSol`, `ProbabilityTheory.differentiable_normalSteinSol`, `ProbabilityTheory.deriv_normalSteinSol`, `ProbabilityTheory.contDiff_one_normalSteinSol`, `ProbabilityTheory.normalSteinOp_normalSteinSol`, `ProbabilityTheory.eq_of_normalSteinOp_eq_of_bounded`: exact `C¹` Stein ODE and bounded uniqueness.
- `ProbabilityTheory.setIntegral_Iic_mul_gaussianPDFReal`, `ProbabilityTheory.setIntegral_Ioi_mul_gaussianPDFReal`, `ProbabilityTheory.mul_exp_setIntegral_Ioi_exp_neg_half_sq_le_one`, `ProbabilityTheory.exp_mul_setIntegral_Ioi_exp_neg_half_sq_le_sqrt_pi_div_two`, `ProbabilityTheory.neg_mul_exp_setIntegral_Iic_exp_neg_half_sq_le_one`, `ProbabilityTheory.exp_mul_setIntegral_Iic_exp_neg_half_sq_le_sqrt_pi_div_two`: Gaussian tail moments and Mills-ratio bounds.
- `ProbabilityTheory.abs_normalSteinSol_le_of_abs_sub_integral_le`, `ProbabilityTheory.abs_deriv_normalSteinSol_le_of_abs_sub_integral_le`, `ProbabilityTheory.abs_normalSteinSol_le_of_abs_le`, `ProbabilityTheory.abs_normalSteinSol_le_of_mem_Icc`, `ProbabilityTheory.integrable_gaussianReal_of_lipschitzWith`, `ProbabilityTheory.contDiff_one_normalSteinSol_of_lipschitzWith`, `ProbabilityTheory.normalSteinOp_normalSteinSol_of_lipschitzWith`: bounded-test regularity bounds and `C¹` Lipschitz ODE.

**Literature-linked results**

- *theorem, close match* — Establishes two-sided Gaussian tail representations, C1 smoothness, the exact normal Stein ODE, and bounded uniqueness for normalSteinSol. (40 declarations; Stein 1972; Ross 2011)
- *theorem, close match* — Proves Gaussian Mills-ratio inequalities, bounded test-function regularity bounds, and Lipschitz integrability for normalSteinSol. (16 declarations; Stein 1972; Nourdin & Peccati 2008)

**Sources**: [Chen, Goldstein & Shao 2010](https://doi.org/10.1007/978-3-642-15007-4), *Normal Approximation by Stein's Method*; [Nourdin & Peccati 2012](https://doi.org/10.1017/cbo9781139084659), *Normal Approximations with Malliavin Calculus*; [Stein 1972](https://doi.org/10.1525/9780520423671-036), *A Bound for the Error in the Normal Approximation to the Distribution of a Sum of Dependent Random Variables*; [Ross 2011](https://doi.org/10.1214/11-ps182), *Fundamentals of Stein's method*; [Nourdin & Peccati 2008](https://doi.org/10.1007/s00440-008-0162-x), *Stein's method on Wiener chaos*


### Stein's Characterization of Real Gaussian Measures

`PaperLib.Probability.SteinMethod.NormalEquation.Characterization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SteinMethod/NormalEquation/Characterization.lean) · 11 public theorems · 1 definitions · 286 lines

Building on `PaperLib.Probability.SteinMethod.NormalEquation.Basic`, this module establishes forward Stein expectation vanishing under `ProbabilityTheory.gaussianReal`, the Gaussian Stein identity predicate `ProbabilityTheory.SatisfiesGaussianStein`, Stein's characterization of real Gaussian measures (including the degenerate `v = 0` Dirac case and general affine scaling), and non-vacuity witnesses including the symmetric Rademacher obstruction.

**Main declarations**

- `ProbabilityTheory.integral_gaussianSteinOp_gaussianReal`, `ProbabilityTheory.integral_normalSteinOp_gaussianReal`: forward Stein expectation vanishing.
- `ProbabilityTheory.SatisfiesGaussianStein`, `ProbabilityTheory.satisfiesGaussianStein_gaussianReal`: Gaussian Stein identity predicate and Gaussian satisfaction.
- `ProbabilityTheory.eq_gaussianReal_iff_satisfiesGaussianStein`, `ProbabilityTheory.eq_gaussianReal_iff_integral_gaussianSteinOp_eq_zero`, `ProbabilityTheory.eq_gaussianReal_zero_one_iff_integral_normalSteinOp_eq_zero`: Stein's characterization of real Gaussian measures.
- `ProbabilityTheory.not_satisfiesGaussianStein_rademacher`, `ProbabilityTheory.exists_satisfiesGaussianStein`, `ProbabilityTheory.exists_not_satisfiesGaussianStein`: positive and negative non-vacuity witnesses.

**Literature-linked results**

- *theorem, close match* — Proves Stein's characterization of real Gaussian measures including degenerate zero-variance Dirac laws and Rademacher non-Gaussian witnesses. (11 declarations; Stein 1972; Goldstein & Reinert 2005)

**Sources**: [Chen, Goldstein & Shao 2010](https://doi.org/10.1007/978-3-642-15007-4), *Normal Approximation by Stein's Method*; [Nourdin & Peccati 2012](https://doi.org/10.1017/cbo9781139084659), *Normal Approximations with Malliavin Calculus*; [Stein 1972](https://doi.org/10.1525/9780520423671-036), *A Bound for the Error in the Normal Approximation to the Distribution of a Sum of Dependent Random Variables*; [Goldstein & Reinert 2005](https://doi.org/10.1007/s10959-004-2602-6), *Distributional Transformations, Orthogonal Polynomials, and Stein Characterizations*


### Normal Stein Indicator Solution and Non-Uniform Berry–Esseen Transfer Estimates

`PaperLib.Probability.SteinMethod.NormalEquation.Indicator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SteinMethod/NormalEquation/Indicator.lean) · 78 public theorems · 5 definitions · 1,445 lines

This module specializes Charles Stein's canonical normal solution `ProbabilityTheory.normalSteinSol` to lower-half-line indicator test functions `h_z := (Set.Iic z).indicator 1` and develops the pointwise calculus, Mills-ratio bounds, and non-uniform `L²` / Markov / exponential-concentration transfer inequalities needed for Malliavin–Stein Berry–Esseen estimates across Gaussian, Poisson, and Rademacher functionals:

1. **Indicator Stein solution and canonical derivative**: `ProbabilityTheory.steinIndicatorSol` and `ProbabilityTheory.steinIndicatorDeriv`, with closed-form Mills-ratio representations, reflection symmetry, continuity and strict positivity of `steinIndicatorSol`, exact differential-equation identity `steinIndicatorDeriv z w - w * steinIndicatorSol z w = (Set.Iic z).indicator 1 w - Φ(z)` at **every** real point `w : ℝ` (including the kink `w = z`), and strict non-differentiability at `w = z`.
2. **Global and half-line regularity bounds**: `|steinIndicatorDeriv z w| < 1`, `|w * steinIndicatorSol z w| < 1`, `steinIndicatorSol z w ≤ √(π / 2)`, and Chen–Shao's exponential half-line decay `|steinIndicatorDeriv z w| ≤ 2 * exp (-z ^ 2 / 4)` for `w ≤ z / 2` (when `z ≥ 0`) and `z / 2 ≤ w` (when `z ≤ 0`).
3. **Random-variable transfer inequalities**: unconditional Stein identity on any probability space, unified `L²` decay bounds for `steinIndicatorDeriv z ∘ F` and `steinIndicatorFactor z ∘ F`, moment-to-polynomial `(1 + |z|)⁻ᵏ` transfer lemmas under `∫ F ^ (2 * k) ∂P ≤ M`, and exponential-concentration transfer bounds.

**Main declarations**

- `ProbabilityTheory.steinIndicatorSol`, `ProbabilityTheory.steinIndicatorSol_def`, `ProbabilityTheory.steinIndicatorSol_apply`, `ProbabilityTheory.steinIndicatorSol_eq_one_sub_cdf_mul_millsRatio`, `ProbabilityTheory.steinIndicatorSol_eq_cdf_mul_millsRatio`, `ProbabilityTheory.steinIndicatorSol_neg_neg`, `ProbabilityTheory.continuous_steinIndicatorSol`, `ProbabilityTheory.steinIndicatorSol_le_sqrt_pi_div_two`.
- `ProbabilityTheory.steinIndicatorDeriv`, `ProbabilityTheory.steinIndicatorDeriv_def`, `ProbabilityTheory.steinIndicatorDeriv_apply`, `ProbabilityTheory.steinIndicatorDeriv_sub_mul_steinIndicatorSol`, `ProbabilityTheory.hasDerivAt_steinIndicatorSol_of_lt`, `ProbabilityTheory.hasDerivAt_steinIndicatorSol_of_gt`, `ProbabilityTheory.not_differentiableAt_steinIndicatorSol_self`, `ProbabilityTheory.deriv_steinIndicatorSol_self`, `ProbabilityTheory.not_normalSteinOp_steinIndicatorSol_self`.
- `ProbabilityTheory.abs_steinIndicatorDeriv_lt_one`, `ProbabilityTheory.abs_mul_steinIndicatorSol_lt_one`, `ProbabilityTheory.abs_steinIndicatorDeriv_le_exp_of_nonneg_of_le_half`, `ProbabilityTheory.abs_steinIndicatorDeriv_le_exp_of_nonpos_of_half_le`.
- `ProbabilityTheory.steinIndicatorFactor`, `ProbabilityTheory.steinIndicatorDerivMomentConst`, `ProbabilityTheory.steinIndicatorFactorMomentConst`, `ProbabilityTheory.integral_steinIndicatorDeriv_sub_mul_steinIndicatorSol`, `ProbabilityTheory.integral_steinIndicatorDeriv_sq_le`, `ProbabilityTheory.integral_mul_steinIndicatorSol_sq_le_of_nonneg`, `ProbabilityTheory.integral_mul_steinIndicatorSol_sq_le`, `ProbabilityTheory.integral_abs_steinIndicatorDeriv_mul_le`, `ProbabilityTheory.integral_abs_steinIndicatorFactor_mul_le`, `ProbabilityTheory.integral_abs_mul_steinIndicatorSol_sub_indicator_Iic_mul_le`, `ProbabilityTheory.min_one_div_pow_le`, `ProbabilityTheory.exists_min_one_div_pow_le`, `ProbabilityTheory.sqrt_integral_steinIndicatorDeriv_sq_le_of_integral_pow_le`, `ProbabilityTheory.sqrt_measureReal_ge_half_le_of_integral_pow_le`, `ProbabilityTheory.sqrt_integral_mul_steinIndicatorSol_add_tail_le_of_integral_pow_le`, `ProbabilityTheory.integral_abs_steinIndicatorDeriv_mul_le_of_integral_pow_le`, `ProbabilityTheory.integral_abs_steinIndicatorFactor_mul_le_of_integral_pow_le`,
- `ProbabilityTheory.integral_abs_mul_steinIndicatorSol_sub_indicator_Iic_mul_le_of_integral_pow_le` and `ProbabilityTheory.integral_abs_mul_steinIndicatorSol_sub_indicator_Iic_mul_le_of_tail_le`, `ProbabilityTheory.integral_abs_steinIndicatorDeriv_mul_le_of_tail_le`, `ProbabilityTheory.integral_abs_steinIndicatorFactor_mul_le_of_tail_le`, `ProbabilityTheory.integral_abs_steinIndicatorDeriv_mul_le_of_nonneg_of_tail_le`, `ProbabilityTheory.integral_abs_steinIndicatorFactor_mul_le_of_nonneg_of_tail_le`, `ProbabilityTheory.exists_steinIndicator_gaussianReal_witness`.

**Literature-linked results**

- *theorem, close match* — Proves Mills-ratio closed forms, kink non-differentiability at w = z, global unit bounds, and Chen-Shao exponential half-line decay for steinIndicatorSol and steinIndicatorDeriv. (56 declarations; Chen & Shao 2004; Stein 1972)
- *theorem, close match* — Establishes L2, polynomial-moment, and tail-decay transfer inequalities for normal Stein indicator factors. (22 declarations; Chen & Shao 2004; Nourdin & Peccati 2008)

**Sources**: [Chen, Goldstein & Shao 2010](https://doi.org/10.1007/978-3-642-15007-4), *Normal Approximation by Stein's Method*; [Nourdin & Peccati 2012](https://doi.org/10.1017/cbo9781139084659), *Normal Approximations with Malliavin Calculus*; [Chen & Shao 2004](https://doi.org/10.1214/009117904000000450), *Normal approximation under local dependence*; [Nourdin & Peccati 2008](https://doi.org/10.1007/s00440-008-0162-x), *Stein's method on Wiener chaos*; [Stein 1972](https://doi.org/10.1525/9780520423671-036), *A Bound for the Error in the Normal Approximation to the Distribution of a Sum of Dependent Random Variables*


### Indicator Normal Stein Solution, Non-Uniform Tail Bounds, and Smooth Ramp Approximation

`PaperLib.Probability.SteinMethod.NormalEquation.IndicatorRamp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SteinMethod/NormalEquation/IndicatorRamp.lean) · 64 public theorems · 3 definitions · 1,062 lines

Building on `PaperLib.Probability.SteinMethod.NormalEquation.Basic` and `PaperLib.Probability.GaussianTail.MillsRatio`, this module develops the canonical normal Stein solution `ProbabilityTheory.normalSteinSol` associated with the half-line indicator test function `1_{(-∞, z]}` (`z : ℝ`), establishes Pólya's Gaussian cumulative-product inequality, global uniform Kolmogorov-type regularity bounds, non-uniform exponential decay bounds on `{x | |x| ≤ z / 2}`, and smooth compactly-transitioning ramp approximations `ProbabilityTheory.steinIndicatorRamp` with dominated convergence of Stein solutions and pointwise derivatives off `{z}`.

**Main declarations**

- `ProbabilityTheory.normalSteinSol_indicator_Iic_eq_piecewise`, `ProbabilityTheory.normalSteinSol_indicator_Iic_of_le`, `ProbabilityTheory.normalSteinSol_indicator_Iic_of_lt`, `ProbabilityTheory.normalSteinSol_indicator_Iic_neg_neg`, `ProbabilityTheory.normalSteinSol_indicator_Iic_pos`, `ProbabilityTheory.continuous_normalSteinSol_indicator_Iic`: canonical half-line indicator Stein solution, closed-form piecewise expression, reflection symmetry, strict positivity, and continuity.
- `ProbabilityTheory.hasDerivWithinAt_normalSteinSol_indicator_Iic_Iic`, `ProbabilityTheory.hasDerivWithinAt_normalSteinSol_indicator_Iic_Ici`, `ProbabilityTheory.hasDerivWithinAt_normalSteinSol_indicator_Iic_Ioi`, `ProbabilityTheory.hasDerivAt_normalSteinSol_indicator_Iic_of_ne`, `ProbabilityTheory.deriv_normalSteinSol_indicator_Iic_of_ne`, `ProbabilityTheory.normalSteinOp_normalSteinSol_indicator_Iic_of_ne`, `ProbabilityTheory.not_differentiableAt_normalSteinSol_indicator_Iic_self`, `ProbabilityTheory.deriv_normalSteinSol_indicator_Iic_self`: one-sided derivatives, exact Stein ODE off `{z}`, and unit-jump non-differentiability at `x = z`.
- `ProbabilityTheory.four_mul_cdf_mul_one_sub_cdf_le_exp`, `ProbabilityTheory.strictMono_exp_mul_cdf`, `ProbabilityTheory.strictAnti_exp_mul_one_sub_cdf`, `ProbabilityTheory.normalSteinSol_indicator_Iic_le_self`, `ProbabilityTheory.normalSteinSol_indicator_Iic_le_sqrt_two_pi_div_four`, `ProbabilityTheory.abs_mul_normalSteinSol_indicator_Iic_add_ite_le_one`, `ProbabilityTheory.abs_deriv_normalSteinSol_indicator_Iic_le_one`, `ProbabilityTheory.sqrt_two_mul_pi_lt_four`, `ProbabilityTheory.sqrt_two_mul_pi_div_two_lt_two`, `ProbabilityTheory.sqrt_two_mul_pi_div_four_lt_one`, `ProbabilityTheory.normalSteinSol_indicator_Iic_le_of_abs_le_half`, `ProbabilityTheory.abs_deriv_normalSteinSol_indicator_Iic_le_of_abs_le_half`, `ProbabilityTheory.normalSteinSol_indicator_Iic_le_of_abs_le_abs_div_two`, `ProbabilityTheory.abs_deriv_normalSteinSol_indicator_Iic_le_of_abs_le_abs_div_two`: Pólya's Gaussian bound, global uniform bounds (`f_z(x) ≤ √(2π) / 4`, `|f_z'(x)| ≤ 1`), and small-`|x|` exponential tail estimates (`f_z(x) ≤ (√(2π) / 2) e^{-z²/4}`, `|f_z'(x)| ≤ 2 e^{-z²/4}` for `|x| ≤ |z| / 2`).
- `ProbabilityTheory.steinIndicatorRamp`, `ProbabilityTheory.contDiff_steinIndicatorRamp`, `ProbabilityTheory.steinIndicatorRamp_mem_Icc`, `ProbabilityTheory.lipschitzWith_steinIndicatorRamp`, `ProbabilityTheory.steinIndicatorRamp_eq_one_of_le`, `ProbabilityTheory.tendsto_steinIndicatorRamp`, `ProbabilityTheory.tendsto_normalSteinSol_steinIndicatorRamp`, `ProbabilityTheory.tendsto_deriv_normalSteinSol_steinIndicatorRamp`, `ProbabilityTheory.contDiff_one_normalSteinSol_steinIndicatorRamp`, `ProbabilityTheory.normalSteinOp_normalSteinSol_steinIndicatorRamp`, `ProbabilityTheory.abs_normalSteinSol_steinIndicatorRamp_le`, `ProbabilityTheory.abs_deriv_normalSteinSol_steinIndicatorRamp_le_two`: smooth `[0, 1]`-valued ramp approximations and `C¹_b` Stein solution convergence.

**Literature-linked results**

- *theorem, close match* — Proves piecewise formulas, Gaussian cumulative-product inequalities, and uniform and non-uniform bounds for half-line indicator normal Stein solutions. (41 declarations; Stein 1972; Chen & Shao 2004)
- *theorem, close match* — Establishes smoothness, Lipschitz bounds, and dominated convergence of normal Stein solutions and derivatives along smooth indicator ramps. (23 declarations; Stein 1972; Ross 2011)

**Sources**: [Chen, Goldstein & Shao 2010](https://doi.org/10.1007/978-3-642-15007-4), *Normal Approximation by Stein's Method*; [Stein 1986](https://doi.org/10.1214/lnms/1215466568), *Approximate Computation of Expectations*; [Stein 1972](https://doi.org/10.1525/9780520423671-036), *A Bound for the Error in the Normal Approximation to the Distribution of a Sum of Dependent Random Variables*; [Chen & Shao 2004](https://doi.org/10.1214/009117904000000450), *Normal approximation under local dependence*; [Ross 2011](https://doi.org/10.1214/11-ps182), *Fundamentals of Stein's method*


### Kink-Taylor Remainder and Smooth Corner Mollification for Normal Stein Indicators

`PaperLib.Probability.SteinMethod.NormalEquation.LipschitzRemainder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SteinMethod/NormalEquation/LipschitzRemainder.lean) · 51 public theorems · 3 definitions · 757 lines

Flags: 1 formalization caveat

This module regularizes the derivative jump at `w = z` in Charles Stein's canonical normal indicator solution `ProbabilityTheory.steinIndicatorSol z` via two mechanisms:

1. **Monotone upper-tail Stein factor (`ProbabilityTheory.steinUpperFactor`)**: adding `(Set.Ioi z).indicator 1` to `w ↦ w * steinIndicatorSol z w` yields a globally strictly increasing majorant across `ℝ` (including the `+1` jump at `z`), bridged to `ProbabilityTheory.steinIndicatorFactor` for `0 ≤ z` and to `w ↦ w * steinIndicatorSol z w - (Set.Iic z).indicator 1 w` via exact increment invariance.
2. **Global Kink-Taylor first-order remainder bound**: for all `z, u, v : ℝ`, `|steinIndicatorSol z u - steinIndicatorSol z v - steinIndicatorDeriv z v * (u - v)| ≤ (steinUpperFactor z u - steinUpperFactor z v) * (u - v) = |steinUpperFactor z u - steinUpperFactor z v| * |u - v|`.
3. **Smooth `C¹` corner mollification (`ProbabilityTheory.steinIndicatorSmoothApprox`)**: affine interpolation of `steinIndicatorDeriv z` across `[z - ε, z + ε]` yields a `C¹` approximation with derivative bounded by `1`, `C⁰` error at most `2 * ε` (hence `4 * ε`), and exact derivative agreement outside `[z - ε, z + ε]`.
4. **Sharpness and non-vacuity**: omitting `(Set.Ioi z).indicator 1` falsifies the first-order Taylor bound at `z = 0, v = 0, u = 1 / 10`, and the unit jump is asymptotically sharp as `u → z⁺` for every `z : ℝ`. All declarations hold under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.steinUpperFactor`, `ProbabilityTheory.measurable_steinUpperFactor`, `ProbabilityTheory.abs_steinUpperFactor_le_two`, `ProbabilityTheory.steinUpperFactor_eq_steinIndicatorFactor_of_nonneg`, `ProbabilityTheory.steinUpperFactor_sub_eq_sub_indicator_Iic`, `ProbabilityTheory.strictMono_mul_steinIndicatorSol`, `ProbabilityTheory.strictMono_steinUpperFactor`, `ProbabilityTheory.monotone_steinUpperFactor`, `ProbabilityTheory.steinUpperFactor_sub_mul_sub_eq_abs_mul_abs`.
- `ProbabilityTheory.intervalIntegral_steinIndicatorDeriv`, `ProbabilityTheory.abs_steinIndicatorSol_sub_steinIndicatorDeriv_mul_le`, `ProbabilityTheory.abs_steinIndicatorSol_sub_steinIndicatorDeriv_mul_le_abs`, `ProbabilityTheory.abs_steinIndicatorSol_add_sub_steinIndicatorDeriv_mul_le`.
- `ProbabilityTheory.steinIndicatorSmoothDeriv`, `ProbabilityTheory.steinIndicatorSmoothApprox`, `ProbabilityTheory.contDiff_steinIndicatorSmoothApprox`, `ProbabilityTheory.deriv_steinIndicatorSmoothApprox`, `ProbabilityTheory.abs_deriv_steinIndicatorSmoothApprox_le_one`, `ProbabilityTheory.abs_steinIndicatorSmoothApprox_sub_le`, `ProbabilityTheory.deriv_steinIndicatorSmoothApprox_eq_of_lt_abs_sub`, `ProbabilityTheory.tendsto_deriv_steinIndicatorSmoothApprox_of_ne`.
- `ProbabilityTheory.lt_abs_steinIndicatorSol_sub_without_jump`, `ProbabilityTheory.not_forall_abs_steinIndicatorSol_sub_le_without_jump`, `ProbabilityTheory.tendsto_abs_steinIndicatorSol_sub_div_nhdsWithin_Ioi`.

**Literature-linked results**

- *theorem, close match* — Proves strict monotonicity of the upper-tail Stein factor, the global first-order kink-Taylor remainder inequality, and jump-omission counterexamples. (30 declarations; Chen & Shao 2004; Shao & Zhang 2018)
- *theorem, close match* — Establishes C1 regularity, unit derivative bounds, and O(epsilon) uniform approximation error for corner-mollified indicator Stein solutions. (21 declarations; Chen & Shao 2004; Ross 2011)

**Sources**: [Chen, Goldstein & Shao 2010](https://doi.org/10.1007/978-3-642-15007-4), *Normal Approximation by Stein's Method*; [Nourdin & Peccati 2012](https://doi.org/10.1017/cbo9781139084659), *Normal Approximations with Malliavin Calculus*; [Chen & Shao 2004](https://doi.org/10.1214/009117904000000450), *Normal approximation under local dependence*; [Shao & Zhang 2018](https://doi.org/10.1214/18-aop1255), *Berry-Esseen bounds of normal and nonnormal approximation for unbounded exchangeable pairs*; [Ross 2011](https://doi.org/10.1214/11-ps182), *Fundamentals of Stein's method*


### Green-Kernel Representation and Magic-Factor Stein Regularity Bounds

`PaperLib.Probability.SteinMethod.NormalEquation.Regularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SteinMethod/NormalEquation/Regularity.lean) · 8 public theorems · 0 definitions · 791 lines

Building on `PaperLib.Probability.SteinMethod.NormalEquation.Basic`, this module establishes the Green-kernel representation of `ProbabilityTheory.normalSteinSol`, sharp kernel estimates, smooth approximation of Lipschitz test functions, and the magic-factor Lipschitz and `C²` regularity bounds for the univariate normal Stein equation.

**Main declarations**

- `ProbabilityTheory.abs_normalSteinSol_le_of_lipschitzWith`: uniform bound `|f_h(x)| ≤ L`.
- `ProbabilityTheory.abs_deriv_normalSteinSol_le_sqrt_two_div_pi_of_lipschitzWith`, `ProbabilityTheory.abs_deriv_normalSteinSol_le_of_lipschitzWith`: sharp `√(2 / π) * L` and coarse `L` first-derivative bounds.
- `ProbabilityTheory.abs_deriv_normalSteinSol_sub_le_of_lipschitzWith`, `ProbabilityTheory.lipschitzWith_deriv_normalSteinSol`: `(2 * L)`-Lipschitz continuity of `f_h'`.
- `ProbabilityTheory.differentiable_deriv_normalSteinSol`, `ProbabilityTheory.abs_deriv_deriv_normalSteinSol_le`, `ProbabilityTheory.contDiff_two_normalSteinSol`: second-derivative bound `|f_h''(x)| ≤ 2 * L` and `C²` regularity for `C¹` test functions with bounded derivative.

**Literature-linked results**

- *theorem, close match* — Proves sharp uniform, first-derivative, Lipschitz-derivative, and C2 second-derivative magic-factor bounds for normalSteinSol on Lipschitz test functions. (8 declarations; Stein 1972; Ross 2011; Nourdin & Peccati 2008)

**Sources**: [Chen, Goldstein & Shao 2010](https://doi.org/10.1007/978-3-642-15007-4), *Normal Approximation by Stein's Method*; [Nourdin & Peccati 2012](https://doi.org/10.1017/cbo9781139084659), *Normal Approximations with Malliavin Calculus*; [Stein 1972](https://doi.org/10.1525/9780520423671-036), *A Bound for the Error in the Normal Approximation to the Distribution of a Sum of Dependent Random Variables*; [Ross 2011](https://doi.org/10.1214/11-ps182), *Fundamentals of Stein's method*; [Nourdin & Peccati 2008](https://doi.org/10.1007/s00440-008-0162-x), *Stein's method on Wiener chaos*


### Normal and Poisson Approximation via Stein's Method: Kolmogorov, TV, and `W₁` Bounds

`PaperLib.Probability.SteinMethod.NormalPoissonStein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SteinMethod/NormalPoissonStein.lean) · 10 public theorems · 0 definitions · 1,024 lines

Unified Stein-method approximation bounds and concrete positive and sharpness witnesses under standard Lean axioms (companion large-deviation principles and Freidlin–Wentzell action bounds live in `PaperLib.Probability.LargeDeviations.FreidlinStein`).

**Main declarations**

- Stein smoothing (`W₁` to Kolmogorov CDF) and normal CLT bounds:
- `ProbabilityTheory.abs_cdf_sub_cdf_gaussianReal_le_two_mul_sqrt_wasserstein`
- `ProbabilityTheory.abs_cdf_sub_gaussianReal_le_of_isZeroBiasOf`
- `ProbabilityTheory.abs_cdf_sum_div_sub_gaussianReal_le_of_iid`
- `ProbabilityTheory.dependencyGraph_normal_w1_and_kolmogorov_bounds`
- Chen–Stein Poisson total-variation and `W₁` bounds:
- `ProbabilityTheory.chenStein_sizeBias_poisson_tv_and_w1_bounds`
- `ProbabilityTheory.chenStein_poissonBinomial_tv_and_w1_bounds`
- Positive witnesses and sharpness counterexamples:
- `ProbabilityTheory.exists_gaussian_ldp_varadhan_witness`
- `ProbabilityTheory.exists_fwPathRate_zero_and_pos_witness`
- `ProbabilityTheory.exists_stein_normal_and_poisson_witness`
- `ProbabilityTheory.not_integrable_exp_cauchy_and_rademacher_zeroBias_sharpness`

**Literature-linked results**

- *theorem, close match* — Establishes unified zero-bias, i.i.d., dependency-graph normal bounds and size-bias / Poisson-binomial Chen-Stein bounds with sharpness witnesses. (10 declarations; Ross 2011; Goldstein & Reinert 1997; Chen 1975)

**Sources**: [Chen, Goldstein & Shao 2010](https://doi.org/10.1007/978-3-642-15007-4), *Normal Approximation by Stein's Method*; [Barbour, Holst & Janson 1992](https://doi.org/10.1093/oso/9780198522355.001.0001), *Poisson Approximation*; [Ross 2011](https://doi.org/10.1214/11-ps182), *Fundamentals of Stein's method*; [Goldstein & Reinert 1997](https://doi.org/10.1214/aoap/1043862419), *Stein's method and the zero bias transformation with application to simple random sampling*; [Chen 1975](https://doi.org/10.1214/aop/1176996359), *Poisson Approximation for Dependent Trials*


### Total-Variation and Bounded-Wasserstein Probability Metrics

`PaperLib.Probability.SteinMethod.ProbabilityMetrics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SteinMethod/ProbabilityMetrics.lean) · 17 public theorems · 2 definitions · 718 lines

Flags: 1 formalization caveat

Variational duality and kernel-mixture bounds for total-variation distance (`MeasureTheory.tvDist`) and probability-scale total variation (`tvDist μ ν / 2`), together with the bounded-Wasserstein ($W_1^{\le 2}$) metric (`ProbabilityTheory.boundedWassersteinDist`) induced by the truncated ground distance $d(x, y) \wedge 2$, Kantorovich–Rubinstein duality on Polish spaces, comparison $W_1^{\le 2} \le d_{\mathrm{TV}}$, $C^1$ test-function duality on $\mathbb{R}$ via uniform boxcar mollification, and coordinatewise supremum total-variation bounds for independent random vectors.

**Main declarations**

- **Total-variation duality, pushforward, and kernel-mixture bounds (`MeasureTheory`)**: `MeasureTheory.tvDist_eq_iSup_abs_integral_sub`, `MeasureTheory.tvDist_div_two_eq_half_iSup_abs_integral_sub`, `MeasureTheory.abs_integral_sub_le_tvDist_div_two_of_sub_const`, `MeasureTheory.tvDist_map_div_two_le`, `MeasureTheory.tvDist_bind_integral_le`.
- **Bounded-Wasserstein metric, duality, and comparison (`ProbabilityTheory`)**: `ProbabilityTheory.boundedWassersteinDist`, `ProbabilityTheory.boundedWassersteinDist_def`, `ProbabilityTheory.boundedWassersteinDist_nonneg`, `ProbabilityTheory.boundedWassersteinDist_comm`, `ProbabilityTheory.boundedWassersteinDist_self`, `ProbabilityTheory.boundedWassersteinDist_le_two`, `ProbabilityTheory.boundedWassersteinDist_triangle`, `ProbabilityTheory.abs_integral_sub_le_boundedWassersteinDist`, `ProbabilityTheory.boundedWassersteinDist_eq_iSup`, `ProbabilityTheory.boundedWassersteinDist_le_tvDist`, `ProbabilityTheory.boundedWassersteinDist_real_eq_iSup_contDiff`, `ProbabilityTheory.tvDist_map_sup'_le`, `ProbabilityTheory.exists_boundedWassersteinDist_pos`.

**Literature-linked results**

- *theorem, close match* — Proves variational duality and kernel-mixture bounds for total variation together with metric axioms, Lipschitz and C1 duality, and total-variation domination for boundedWassersteinDist. (17 declarations; Ross 2011; Barbour & Xia 2006)

**Sources**: [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Ross 2011](https://doi.org/10.1214/11-ps182), *Fundamentals of Stein's method*; [Barbour & Xia 2006](https://doi.org/10.3150/bj/1165269145), *On Stein's factors for Poisson approximation in Wasserstein distance*


### Univariate Stein Kernels and Covariance Integration by Parts

`PaperLib.Probability.SteinMethod.SteinKernel.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SteinMethod/SteinKernel/Basic.lean) · 39 public theorems · 2 definitions · 1,114 lines

Flags: 1 formalization caveat

Foundational theory of the univariate Stein tail integral and Stein kernel of a real Lebesgue probability density `p : ℝ → ℝ`:

1. **Definitions & basic API**: `steinTailIntegral`, `steinKernel`, linearity, complementary lower-tail identity, limits at `±∞`, global continuity, differentiability at continuity points, and Borel measurability.
2. **Covariance integration-by-parts formula**: unconditional improper-integral limit over `atBot ×ˢ atTop`, Bochner-integral covariance identity (both globally and on open support intervals), automatic integrability under finite weighted first moments (including `β = id` with finite second moment), and a standard Cauchy sharpness counterexample showing the Bochner integrability hypothesis cannot be dropped.
3. **Stein kernel properties**: universal nonnegativity, strict positivity under positive tails, Stein integration by parts, variance identity, Pearson-class ODE identification, Gaussian evaluation (`gaussianPDFReal m v`), affine equivariance, and Gaussian non-vacuity witnesses.

**Main declarations**

- `ProbabilityTheory.steinTailIntegral`, `ProbabilityTheory.steinKernel`
- `ProbabilityTheory.tendsto_intervalIntegral_deriv_mul_steinTailIntegral`, `ProbabilityTheory.integral_deriv_mul_steinTailIntegral_eq_cov`, `ProbabilityTheory.integral_deriv_mul_steinTailIntegral_eq_on`, `ProbabilityTheory.integrable_deriv_mul_steinTailIntegral_of_bdd_deriv`, `ProbabilityTheory.exists_not_integrable_deriv_mul_steinTailIntegral_cauchy`
- `ProbabilityTheory.steinTailIntegral_id_nonneg`, `ProbabilityTheory.steinKernel_nonneg`, `ProbabilityTheory.steinKernel_pos_of_pos_tails`, `ProbabilityTheory.integral_deriv_mul_steinKernel_mul_eq`, `ProbabilityTheory.integral_steinKernel_mul_eq_variance`, `ProbabilityTheory.steinKernel_eq_of_hasDerivAt_mul`, `ProbabilityTheory.steinKernel_gaussianPDFReal`, `ProbabilityTheory.steinKernel_affine`
- `ProbabilityTheory.steinKernel_gaussianPDFReal_zero_one_witness`, `ProbabilityTheory.steinKernel_gaussianPDFReal_affine_witness`

**Literature-linked results**

- *theorem, close match* — Establishes continuity, differentiability, covariance integration-by-parts identities, and Cauchy non-integrability counterexamples for steinTailIntegral. (23 declarations; Cacoullos & Papathanasiou 1989; Saumard & Wellner 2014)
- *theorem, close match* — Proves universal nonnegativity, variance and Pearson-class identities, affine equivariance, and Gaussian evaluations for univariate Stein kernels. (16 declarations; Cacoullos & Papathanasiou 1989; Courtade, Fathi & Pananjady 2019)

**Sources**: [Nourdin & Peccati 2012](https://doi.org/10.1017/cbo9781139084659), *Normal Approximations with Malliavin Calculus*; [Chen, Goldstein & Shao 2010](https://doi.org/10.1007/978-3-642-15007-4), *Normal Approximation by Stein's Method*; [Cacoullos & Papathanasiou 1989](https://doi.org/10.1016/0167-7152(89)90050-3), *Characterizations of distributions by variance bounds*; [Saumard & Wellner 2014](https://doi.org/10.1214/14-ss107), *Log-concavity and strong log-concavity: A review*; [Courtade, Fathi & Pananjady 2019](https://doi.org/10.1214/18-aihp898), *Existence of Stein kernels under a spectral gap, and discrepancy bounds*


### Saumard–Wellner Representation and Stein Kernel Laplace Transform Bounds

`PaperLib.Probability.SteinMethod.SteinKernel.Laplace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SteinMethod/SteinKernel/Laplace.lean) · 7 public theorems · 0 definitions · 832 lines

Saumard–Wellner covariance-tail representation and polynomial Laplace transform upper bounds for univariate Stein kernels on open connected support intervals:

1. **Saumard–Wellner representation & comparison**: exact representation of `steinTailIntegral p g x` against `min (F_p x) (F_p y) - F_p x * F_p y` on any open order-connected support interval `I` (with global `I = univ` specialization), together with pointwise comparison bounds against `steinTailIntegral p id` and `steinKernel p`.
2. **Stein kernel Laplace transform bound**: polynomial Laplace transform upper bound `∫ x, exp (-s * τ x) * p x ≤ (1 + s * c ^ 2) ^ (-(σ² / c ^ 2))` for connected-support densities whose Stein kernel is `C¹` on `interior {y | 0 < p y}` with `|deriv τ x| ≤ c`.

**Main declarations**

- `ProbabilityTheory.steinTailIntegral_eq_integral_min_cdf_mul_deriv_on`, `ProbabilityTheory.steinTailIntegral_eq_integral_min_cdf_mul_deriv`, `ProbabilityTheory.abs_steinTailIntegral_le_mul_steinTailIntegral_id_on`, `ProbabilityTheory.abs_steinTailIntegral_le_mul_steinTailIntegral_id`, `ProbabilityTheory.abs_steinTailIntegral_div_le_mul_steinKernel_on`, `ProbabilityTheory.abs_steinTailIntegral_div_le_mul_steinKernel`
- `ProbabilityTheory.integral_exp_neg_mul_steinKernel_le`

**Literature-linked results**

- *theorem, close match* — Proves the Saumard-Wellner bivariate CDF-kernel representation of steinTailIntegral and polynomial Laplace-transform upper bounds for Lipschitz-derivative Stein kernels. (8 declarations; Saumard & Wellner 2014; Saumard 2019)

**Sources**: [Nourdin & Peccati 2012](https://doi.org/10.1017/cbo9781139084659), *Normal Approximations with Malliavin Calculus*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Saumard & Wellner 2014](https://doi.org/10.1214/14-ss107), *Log-concavity and strong log-concavity: A review*; [Saumard 2019](https://doi.org/10.3150/19-bej1117), *Weighted Poincaré inequalities, concentration inequalities and tail bounds related to Stein kernels in dimension one*


### Stein Kernel Integration by Parts for Unbounded Test Functions and Total Variation Duality

`PaperLib.Probability.SteinMethod.SteinKernel.UnboundedTest` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SteinMethod/SteinKernel/UnboundedTest.lean) · 11 public theorems · 0 definitions · 874 lines

Extension of the univariate Stein kernel integration-by-parts identity to differentiable test functions of linear growth, dual test-function characterizations of total variation distance, and Gaussian / Dirac witnesses:

1. **Stein kernel IBP for unbounded test functions with bounded derivative**:
- `ProbabilityTheory.integrable_mul_sub_mean_mul_of_bdd_deriv`: integrability of `x ↦ φ x * (x - μ) * p x` whenever `p` has finite second moment and `φ` is differentiable with bounded derivative.
- `ProbabilityTheory.integral_deriv_mul_steinKernel_mul_eq_of_bdd_deriv`: Stein kernel IBP `∫ x, deriv φ x * steinKernel p x * p x = ∫ x, φ x * (x - μ) * p x` without assuming `φ` is bounded or `C¹`.
- `ProbabilityTheory.steinTailIntegral_id_eq_zero_of_ordConnected` and `ProbabilityTheory.integral_deriv_mul_steinKernel_mul_eq_of_ordConnected_of_bdd_deriv`: automatic vanishing of `steinTailIntegral p id` on `{p = 0}` when `{0 < p}` is order-connected, yielding Stein kernel IBP without an a.e. tail-vanishing assumption.
2. **Dual test-function characterization of total variation (`tvDist`)**:
- `MeasureTheory.abs_integral_sub_integral_le_tvDist`: dual bound `|∫ h ∂μ - ∫ h ∂ν| ≤ tvDist μ ν` for measurable test functions bounded by `1`.
- `MeasureTheory.tvDist_eq_sSup_measurable`: exact representation of `tvDist μ ν` as the supremum of `|∫ h ∂μ - ∫ h ∂ν|` over measurable `h` with `|h| ≤ 1`.
- `MeasureTheory.tvDist_le_of_forall_continuous` and `MeasureTheory.tvDist_eq_sSup_continuous`: approximation by bounded continuous functions on normal spaces with weakly regular `μ + ν`, showing `tvDist μ ν` equals the supremum over continuous `h` with `|h| ≤ 1`.
- `MeasureTheory.tendstoInDistribution_of_tendsto_tvDist`: convergence in total variation implies convergence in distribution.
3. **Non-vacuity and sharpness witnesses**:
- `ProbabilityTheory.steinKernel_gaussianPDFReal_unbounded_linear_witness`: Stein kernel IBP for the unbounded linear test function `φ = id` against `gaussianPDFReal 0 1`.
- `MeasureTheory.tvDist_dirac_gaussianReal_continuous_witness`: explicit continuous tent-function sequence witnessing `tvDist (Measure.dirac 0) (gaussianReal 0 1) = 2`, together with strict sub-optimality `< 2` for every individual continuous test function.

**Main declarations**

- `ProbabilityTheory.integrable_mul_sub_mean_mul_of_bdd_deriv`, `ProbabilityTheory.integral_deriv_mul_steinKernel_mul_eq_of_bdd_deriv`, `ProbabilityTheory.steinTailIntegral_id_eq_zero_of_ordConnected`, `ProbabilityTheory.integral_deriv_mul_steinKernel_mul_eq_of_ordConnected_of_bdd_deriv`
- `MeasureTheory.abs_integral_sub_integral_le_tvDist`, `MeasureTheory.tvDist_eq_sSup_measurable`, `MeasureTheory.tvDist_le_of_forall_continuous`, `MeasureTheory.tvDist_eq_sSup_continuous`, `MeasureTheory.tendstoInDistribution_of_tendsto_tvDist`
- `ProbabilityTheory.steinKernel_gaussianPDFReal_unbounded_linear_witness`, `MeasureTheory.tvDist_dirac_gaussianReal_continuous_witness`

**Literature-linked results**

- *theorem, close match* — Extends univariate Stein-kernel integration by parts to unbounded linear-growth test functions on order-connected supports and proves continuous/measurable total-variation duality. (11 declarations; Cacoullos & Papathanasiou 1989; Courtade, Fathi & Pananjady 2019)

**Sources**: [Nourdin & Peccati 2012](https://doi.org/10.1017/cbo9781139084659), *Normal Approximations with Malliavin Calculus*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Cacoullos & Papathanasiou 1989](https://doi.org/10.1016/0167-7152(89)90050-3), *Characterizations of distributions by variance bounds*; [Courtade, Fathi & Pananjady 2019](https://doi.org/10.1214/18-aihp898), *Existence of Stein kernels under a spectral gap, and discrepancy bounds*


### Symmetric Potential Stein Operators, Continuous Mills Ratios, and Indicator Solutions

`PaperLib.Probability.SteinMethod.SymmetricPotential.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SteinMethod/SymmetricPotential/Basic.lean) · 53 public theorems · 10 definitions · 916 lines

Flags: 6 formalization caveats

Foundational theory under standard Lean axioms for Stein's density method with symmetric smooth potentials `V : ℝ → ℝ` on `ℝ`:

1. **Core definitions**: normalizing constant `symmetricPotentialNorm`, probability density `symmetricPotentialPDF`, cumulative distribution function `symmetricPotentialCDF`, Stein differential operator `symmetricPotentialSteinOp`, canonical Stein solution `symmetricPotentialSteinSol`, indicator Stein solution `symmetricPotentialIndSol`, continuous lower and upper Mills ratios `symmetricPotentialLowerMills` and `symmetricPotentialUpperMills`, Kolmogorov envelope `symmetricPotentialEnvelope`, and Kolmogorov factor `symmetricPotentialKolmogorovFactor`.
2. **General `C¹` even potential calculus**: positivity, normalization, symmetry, derivatives of `p_V`, `F_V`, `m`, `r`, and `m'` (on open `C²` sets and globally), and the complementary Mills-derivative identity `F_V(-x) * m'(x) + F_V(x) * m'(-x) = 1`.
3. **Indicator Stein solutions and `L^∞` derivative bounds**: identification of the indicator Stein solution, piecewise derivatives and Stein ODE off `{z}`, Kolmogorov envelope supremum, and Lebesgue essential supremum equivalence (`eLpNorm ... ⊤`) and unit upper bound.
4. **Standard Gaussian potential benchmark**: explicit evaluations of `Z_V`, `p_V(0)`, and the origin Kolmogorov envelope for `V(x) = x ^ 2 / 2`.

**Main declarations**

- `ProbabilityTheory.symmetricPotentialNorm`, `ProbabilityTheory.symmetricPotentialPDF`, `ProbabilityTheory.symmetricPotentialCDF`, `ProbabilityTheory.symmetricPotentialSteinOp`, `ProbabilityTheory.symmetricPotentialSteinSol`, `ProbabilityTheory.symmetricPotentialIndSol`, `ProbabilityTheory.symmetricPotentialLowerMills`, `ProbabilityTheory.symmetricPotentialUpperMills`, `ProbabilityTheory.symmetricPotentialEnvelope`, `ProbabilityTheory.symmetricPotentialKolmogorovFactor`.
- `ProbabilityTheory.symmetricPotentialNorm_pos`, `ProbabilityTheory.symmetricPotentialPDF_pos`, `ProbabilityTheory.symmetricPotentialPDF_zero`, `ProbabilityTheory.symmetricPotentialPDF_even`, `ProbabilityTheory.integrable_symmetricPotentialPDF`, `ProbabilityTheory.integral_symmetricPotentialPDF_eq_one`, `ProbabilityTheory.hasDerivAt_symmetricPotentialPDF`, `ProbabilityTheory.symmetricPotentialCDF_eq_Iio`, `ProbabilityTheory.hasDerivAt_symmetricPotentialCDF`, `ProbabilityTheory.continuous_symmetricPotentialCDF`, `ProbabilityTheory.strictMono_symmetricPotentialCDF`, `ProbabilityTheory.symmetricPotentialCDF_neg`, `ProbabilityTheory.symmetricPotentialCDF_zero`, `ProbabilityTheory.symmetricPotentialCDF_pos`, `ProbabilityTheory.symmetricPotentialCDF_lt_one`, `ProbabilityTheory.tendsto_symmetricPotentialCDF_atTop`, `ProbabilityTheory.tendsto_symmetricPotentialCDF_atBot`, `ProbabilityTheory.symmetricPotentialUpperMills_eq`, `ProbabilityTheory.hasDerivAt_symmetricPotentialLowerMills`, `ProbabilityTheory.hasDerivAt_symmetricPotentialUpperMills`, `ProbabilityTheory.symmetricPotentialCDF_mul_deriv_lowerMills_add`, `ProbabilityTheory.hasDerivAt_deriv_symmetricPotentialLowerMills_of_contDiffOn`, `ProbabilityTheory.hasDerivAt_deriv_symmetricPotentialLowerMills`.
- `ProbabilityTheory.symmetricPotentialSteinSol_indicator_Iic_eq`, `ProbabilityTheory.continuous_symmetricPotentialIndSol`, `ProbabilityTheory.hasDerivAt_symmetricPotentialIndSol_of_lt`, `ProbabilityTheory.hasDerivAt_symmetricPotentialIndSol_of_gt`, `ProbabilityTheory.symmetricPotentialSteinOp_indSol_of_ne`, `ProbabilityTheory.iSup_abs_symmetricPotentialIndSol_eq_envelope`, `ProbabilityTheory.eLpNorm_deriv_symmetricPotentialIndSol_eq`, `ProbabilityTheory.eLpNorm_deriv_symmetricPotentialIndSol_le_one`, `ProbabilityTheory.eLpNorm_deriv_symmetricPotentialIndSol_ne_top`, `ProbabilityTheory.symmetricPotentialNorm_half_sq`, `ProbabilityTheory.symmetricPotentialPDF_half_sq_zero`, `ProbabilityTheory.symmetricPotentialEnvelope_half_sq_zero`.

**Literature-linked results**

- *theorem, close match* — Proves positivity, normalization, symmetry, and complementary Mills-derivative identities for even C1 potentials. (38 declarations; Chatterjee & Shao 2011; Ley, Reinert & Swan 2017)
- *theorem, close match* — Establishes piecewise derivatives, exact Stein ODE satisfaction off the jump, L-infinity unit derivative bounds, and Gaussian potential benchmarks for symmetricPotentialIndSol. (15 declarations; Ley, Reinert & Swan 2017; Chatterjee & Shao 2011)

**Sources**: [Chen, Goldstein & Shao 2010](https://doi.org/10.1007/978-3-642-15007-4), *Normal Approximation by Stein's Method*; [Nourdin & Peccati 2012](https://doi.org/10.1017/cbo9781139084659), *Normal Approximations with Malliavin Calculus*; [Chatterjee & Shao 2011](https://doi.org/10.1214/10-aap712), *Nonnormal approximation by Stein's method of exchangeable pairs with application to the Curie-Weiss model*; [Ley, Reinert & Swan 2017](https://doi.org/10.1214/16-ps278), *Stein's method for comparison of univariate distributions*


### Translated Poisson Distributions and Exchangeable-Pair Approximation

`PaperLib.Probability.SteinMethod.TranslatedPoisson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SteinMethod/TranslatedPoisson.lean) · 23 public theorems · 3 definitions · 973 lines

This module introduces the translated Poisson family `TP(μ, σ²)` on `ℤ` with exact mean `μ` and variance `σ² + {μ - σ²} ∈ [σ², σ² + 1)`, proves conditional variance contraction for sub-σ-algebras, establishes the Rinott–Rotar nearest-neighbor exchangeability lemma for identically distributed `ℕ`-valued random variables with step size at most `1`, and proves Röllin's (2007) Theorem 3.1 on total-variation translated Poisson approximation via exchangeable pairs, together with a concrete non-degenerate exchangeable-pair witness.

**Main declarations**

- `ProbabilityTheory.translatedPoissonShift`, `ProbabilityTheory.translatedPoissonRate`, `ProbabilityTheory.translatedPoissonMeasure`: integer shift `⌊μ - σ²⌋`, nonnegative rate `σ² + Int.fract (μ - σ²)`, and translated Poisson probability measure `TP(μ, σ²)` on `ℤ`.
- `ProbabilityTheory.translatedPoissonMeasure_self`, `ProbabilityTheory.translatedPoissonMeasure_int_zero`, `ProbabilityTheory.translatedPoissonMeasure_map_sub_shift`, `ProbabilityTheory.hasLaw_sub_shift_of_hasLaw_translatedPoissonMeasure`, `ProbabilityTheory.hasLaw_real_sub_of_hasLaw_translatedPoissonMeasure`: specializations and unshifting laws back to `poissonMeasure`.
- `ProbabilityTheory.memLp_intCast_translatedPoissonMeasure`, `ProbabilityTheory.integral_intCast_translatedPoissonMeasure`, `ProbabilityTheory.variance_intCast_translatedPoissonMeasure`, `ProbabilityTheory.le_variance_intCast_translatedPoissonMeasure`, `ProbabilityTheory.variance_intCast_translatedPoissonMeasure_le_add_one`: `Lᵖ` integrability, exact mean `μ`, exact variance `σ² + Int.fract (μ - σ²)`, and variance bounds `[σ², σ² + 1)`.
- `ProbabilityTheory.variance_condExp_le_variance`, `ProbabilityTheory.variance_condExp_le_variance_condExp`: conditional variance contraction under conditional expectation and monotone σ-algebras.
- `ProbabilityTheory.isExchangeablePair_of_map_eq_of_abs_sub_le_one_nat`, `ProbabilityTheory.isExchangeablePair_intCast_of_nat`: Rinott–Rotar nearest-neighbor exchangeability lemma on `ℕ` and lift to `ℤ`.
- `ProbabilityTheory.probTvDist_map_translatedPoissonMeasure_le_of_exchangeablePair`, `ProbabilityTheory.exists_nontrivial_translatedPoisson_exchangeablePair_witness`: Röllin's exchangeable-pair translated Poisson total-variation approximation bound and concrete witness.

**Literature-linked results**

- *theorem, close match* — Proves exact mean and variance matching, conditional-variance contraction, nearest-neighbor exchangeability, and Rollin's exchangeable-pair translated Poisson total-variation bound. (23 declarations; Röllin 2007; Röllin 2005)

**Sources**: [Barbour, Holst & Janson 1992](https://doi.org/10.1093/oso/9780198522355.001.0001), *Poisson Approximation*; [Stein 1986](https://doi.org/10.1214/lnms/1215466568), *Approximate Computation of Expectations*; [Röllin 2007](https://doi.org/10.1214/105051607000000258), *Translated Poisson approximation using exchangeable pair couplings*; [Röllin 2005](https://doi.org/10.3150/bj/1137421642), *Approximation of sums of conditionally independent variables by the translated Poisson distribution*


### Sharp Chen–Stein Supremum Bounds and Weighted Independent Sums

`PaperLib.Probability.SteinMethod.WeightedPoisson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SteinMethod/WeightedPoisson.lean) · 21 public theorems · 4 definitions · 1,388 lines

Flags: 1 formalization caveat

This module extends the Chen–Stein Poisson approximation library with two reusable ingredients:

1. **Probability-scale total variation and the sharp `1 / max 1 √r` Chen–Stein supremum bound**: `MeasureTheory.tvDist μ ν` uses the signed-measure variation normalization (`tvDist` takes values in `[0, 2]` on probability measures), so `tvDist μ ν / 2` is the least upper bound of `|μ.real A - ν.real A|` over measurable events `A : Set α`, and equals `⨆ A : Set α, |μ.real A - ν.real A|` on any discrete measurable space `α`. For the canonical Chen–Stein solution `poissonSteinSol r h` with `0 ≤ h ≤ 1` and `r > 0`, an elementary Beta-integral Cauchy-product comparison combined with `MeasureTheory.integral_le_sqrt_integral_sq` sharpens the supremum estimate from `4 / √r` to the sharp `1 / max 1 √r` bound.
2. **Weighted sums of independent count random variables**: For finite weighted sums `∑ i, c i * Y i` of mutually independent `ℕ`-valued random variables with integer weights `c i : ℕ` and finite second moments, leave-one-out Chen–Stein telescoping yields quantitative `tvDist / 2` bounds against `poissonMeasure r` together with the exact closed-form evaluation of each summand error term for `c i = 1` and `2 ≤ c i`.

**Main declarations**

- `MeasureTheory.abs_measureReal_sub_le_tvDist_div_two`, `MeasureTheory.tvDist_div_two_le_of_forall_abs_measureReal_sub_le`, `MeasureTheory.iSup_abs_measureReal_sub_eq_tvDist_div_two`: probability-scale total variation distance and its eventwise supremum characterization on discrete measurable spaces.
- `ProbabilityTheory.abs_poissonSteinSol_le_inv_sqrt`, `ProbabilityTheory.abs_poissonSteinSol_le_inv_max_one_sqrt`, `ProbabilityTheory.abs_poissonSteinSol_succ_sub_le_inv_max_one`, `ProbabilityTheory.abs_poissonSteinSetSol_le_inv_max_one_sqrt`, `ProbabilityTheory.abs_poissonSteinSetSol_succ_sub_le_inv_max_one`, `ProbabilityTheory.tvDist_poissonMeasure_div_two_le_of_forall_poissonSteinOp_le`: sharp `1 / max 1 √r` and `1 / max 1 r` Chen–Stein solution bounds and probability-scale TV criterion.
- `ProbabilityTheory.weightedSteinSumTerm`, `ProbabilityTheory.weightedSteinSumTerm_def`, `ProbabilityTheory.weightedSteinSumTerm_eq_tsum_succ`, `ProbabilityTheory.weightedSteinSumTerm_nonneg`, `ProbabilityTheory.weightedSteinSumTerm_zero`, `ProbabilityTheory.summable_weightedSteinSumTerm`, `ProbabilityTheory.weightedSteinSumTerm_eq_tsum_of_eq_one`, `ProbabilityTheory.weightedSteinSumTerm_of_two_le`, `ProbabilityTheory.weightedSteinSumTerm_eq_tsum_of_two_le`, `ProbabilityTheory.abs_integral_poissonSteinOp_weighted_sum_le`, `ProbabilityTheory.tvDist_map_weighted_sum_div_two_le`, `ProbabilityTheory.weightedSteinSumTerm_poissonMeasure`, `ProbabilityTheory.weightedSteinSumTerm_bernoulli_two_vs_one`: Stein approximation bounds and exact per-summand evaluation for weighted independent count sums, with Poisson and Bernoulli witnesses.

**Literature-linked results**

- *theorem, close match* — Establishes probability-scale total-variation duality and the sharp 1 / max(1, sqrt(r)) supremum bound for the canonical Chen-Stein solution. (9 declarations; Barbour & Hall 1984; Chen 1975)
- *theorem, close match* — Proves leave-one-out Chen-Stein total-variation bounds and closed-form discrepancy evaluations for weighted sums of independent count variables. (12 declarations; Barbour & Čekanavičius 2002; Barbour & Hall 1984)

**Sources**: [Barbour, Holst & Janson 1992](https://doi.org/10.1093/oso/9780198522355.001.0001), *Poisson Approximation*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Barbour & Čekanavičius 2002](https://doi.org/10.1214/aop/1023481001), *Total variation asymptotics for sums of independent integer random variables*; [Chen 1975](https://doi.org/10.1214/aop/1176996359), *Poisson Approximation for Dependent Trials*; [Barbour & Hall 1984](https://doi.org/10.1017/s0305004100061806), *On the rate of Poisson convergence*


### The Zero-Bias Transformation: Definitions, Moments, Fixed Points, and Equivariance

`PaperLib.Probability.SteinMethod.ZeroBias.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SteinMethod/ZeroBias/Basic.lean) · 41 public theorems · 5 definitions · 807 lines

Flags: 2 formalization caveats

Goldstein and Reinert's zero-bias transformation for centered square-integrable Borel probability measures on `ℝ`: the zero-bias relation, the canonical Lebesgue density construction, existence and uniqueness, raw and absolute moment transfer formulas, the Gaussian fixed-point characterization, the explicit symmetric Rademacher calculation and non-vacuity witnesses, and scale equivariance.

**Main declarations**

- `ProbabilityTheory.IsZeroBiasMeasure`, `ProbabilityTheory.HasZeroBiasLaw`, `ProbabilityTheory.zeroBiasDensity`, `ProbabilityTheory.zeroBiasMeasure`: zero-bias relation and canonical Lebesgue density construction.
- `ProbabilityTheory.zeroBiasDensity_eq_div_setIntegral_Ioi`, `ProbabilityTheory.zeroBiasDensity_eq_neg_div_setIntegral_Iic`, `ProbabilityTheory.zeroBiasDensity_nonneg`, `ProbabilityTheory.measurable_zeroBiasDensity`, `ProbabilityTheory.integrable_zeroBiasDensity`, `ProbabilityTheory.integral_zeroBiasDensity`, `ProbabilityTheory.isProbabilityMeasure_zeroBiasMeasure`: tail formulas, positivity, measurability, and unit mass.
- `ProbabilityTheory.integrable_abs_pow_zeroBiasMeasure`, `ProbabilityTheory.integral_abs_pow_zeroBiasMeasure`, `ProbabilityTheory.integral_pow_zeroBiasMeasure`, `ProbabilityTheory.integral_abs_zeroBiasMeasure`, `ProbabilityTheory.integral_id_zeroBiasMeasure`: moment transfer identities.
- `ProbabilityTheory.isZeroBiasMeasure_zeroBiasMeasure`, `ProbabilityTheory.IsZeroBiasMeasure.eq_zeroBiasMeasure`, `ProbabilityTheory.isZeroBiasMeasure_iff_eq_zeroBiasMeasure`: existence and uniqueness.
- `ProbabilityTheory.isZeroBiasMeasure_gaussianReal_self`, `ProbabilityTheory.zeroBiasMeasure_gaussianReal`, `ProbabilityTheory.zeroBiasMeasure_gaussianReal_zero`, `ProbabilityTheory.zeroBiasMeasure_eq_self_iff_eq_gaussianReal`: Gaussian fixed-point characterization.
- `ProbabilityTheory.zeroBiasMeasure_rademacher`, `ProbabilityTheory.zeroBiasMeasure_rademacher_ne_self`, `ProbabilityTheory.exists_isZeroBiasMeasure`, `ProbabilityTheory.exists_not_isZeroBiasMeasure`, `ProbabilityTheory.exists_zeroBiasMeasure_eq_self`, `ProbabilityTheory.exists_zeroBiasMeasure_ne_self`: Rademacher transform and non-vacuity witnesses.
- `ProbabilityTheory.IsZeroBiasMeasure.map_const_mul`, `ProbabilityTheory.zeroBiasMeasure_map_const_mul`: scale equivariance.

**Literature-linked results**

- *theorem, close match* — Proves two-sided tail formulas, unit probability mass, raw and absolute moment transfer identities, and existence and uniqueness of the zero-bias distribution. (27 declarations; Goldstein & Reinert 1997; Ross 2011)
- *theorem, close match* — Establishes the centered Gaussian fixed-point characterization of the zero-bias transform, scale equivariance, and Rademacher non-fixed-point witnesses. (14 declarations; Goldstein & Reinert 1997; Goldstein & Reinert 2005)

**Sources**: [Chen, Goldstein & Shao 2010](https://doi.org/10.1007/978-3-642-15007-4), *Normal Approximation by Stein's Method*; [Stein 1986](https://doi.org/10.1214/lnms/1215466568), *Approximate Computation of Expectations*; [Goldstein & Reinert 1997](https://doi.org/10.1214/aoap/1043862419), *Stein's method and the zero bias transformation with application to simple random sampling*; [Goldstein & Reinert 2005](https://doi.org/10.1007/s10959-004-2602-6), *Distributional Transformations, Orthogonal Polynomials, and Stein Characterizations*; [Ross 2011](https://doi.org/10.1214/11-ps182), *Fundamentals of Stein's method*


### Cumulative Distribution Function of the Zero-Bias Transformation

`PaperLib.Probability.SteinMethod.ZeroBias.Cdf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SteinMethod/ZeroBias/Cdf.lean) · 13 public theorems · 1 definitions · 453 lines

Integral representation of the cumulative distribution function `ProbabilityTheory.cdf` of the zero-bias measure `ProbabilityTheory.zeroBiasMeasure μ`, random-variable pullback identity, standard Gaussian identity, Betsch–Ebner (2019a) CDF fixed-point characterizations of centered Gaussian distributions, and concrete Gaussian and Rademacher witnesses.

**Main declarations**

- `ProbabilityTheory.cdf_zeroBiasMeasure_eq_integral_Iic`, `ProbabilityTheory.cdf_zeroBiasMeasure_eq_integral_Iic_var_one`: integral formula `cdf (zeroBiasMeasure μ) x = (∫ t in Iic x, t * (t - x) ∂μ) / (∫ t, t ^ 2 ∂μ)` and unit-variance specialization.
- `ProbabilityTheory.cdf_zeroBiasMeasure_map_eq_integral_Iic`, `ProbabilityTheory.cdf_zeroBiasMeasure_map_eq_setIntegral_Iic`: random-variable pullback forms on arbitrary probability spaces.
- `ProbabilityTheory.cdf_gaussianReal_eq_integral_Iic`, `ProbabilityTheory.cdf_gaussianReal_zero_one_eq_integral_Iic`: Gaussian CDF integral identities.
- `ProbabilityTheory.eq_gaussianReal_iff_cdf_eq_cdf_zeroBiasMeasure`, `ProbabilityTheory.eq_gaussianReal_iff_cdf_eq_integral_Iic`, `ProbabilityTheory.eq_gaussianReal_zero_one_iff_cdf_eq_integral_Iic`: Betsch–Ebner CDF fixed-point characterizations of centered real Gaussian distributions.
- `ProbabilityTheory.cdf_zeroBiasMeasure_gaussianReal_zero_one`, `ProbabilityTheory.cdf_zeroBiasMeasure_rademacher_one_half`, `ProbabilityTheory.cdf_zeroBiasMeasure_rademacher_ne`, `ProbabilityTheory.exists_cdf_zeroBiasMeasure_ne`: Gaussian fixed-point and Rademacher non-fixed-point CDF witnesses.

**Literature-linked results**

- *theorem, close match* — Proves lower-tail integral representations for the zero-bias CDF and Betsch-Ebner CDF fixed-point characterizations of centered Gaussian measures. (13 declarations; Betsch & Ebner 2019; Goldstein & Reinert 1997)

**Sources**: [Chen, Goldstein & Shao 2010](https://doi.org/10.1007/978-3-642-15007-4), *Normal Approximation by Stein's Method*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Betsch & Ebner 2019](https://doi.org/10.1007/s10463-019-00735-1), *Fixed point characterizations of continuous univariate probability distributions and their applications*; [Goldstein & Reinert 1997](https://doi.org/10.1214/aoap/1043862419), *Stein's method and the zero bias transformation with application to simple random sampling*


### Finite-Index Convolution and Zero-Bias Mixture Decomposition

`PaperLib.Probability.SteinMethod.ZeroBias.Convolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SteinMethod/ZeroBias/Convolution.lean) · 8 public theorems · 1 definitions · 315 lines

Finite-index additive convolution `MeasureTheory.Measure.piConv` of Borel measures on measurable additive commutative monoids, its structural splitting and homomorphism pushforward properties, and Goldstein and Reinert's variance-weighted mixture identity for the zero-bias distribution of independent centered sums.

**Main declarations**

- `MeasureTheory.Measure.piConv`: finite-index additive convolution `(Measure.pi μ).map (fun x ↦ ∑ i, x i)`.
- `MeasureTheory.Measure.piConv_def`, `MeasureTheory.Measure.isProbabilityMeasure_piConv`, `MeasureTheory.Measure.piConv_of_isEmpty`, `MeasureTheory.Measure.piConv_dirac`, `MeasureTheory.Measure.piConv_dirac_fin_two`, `MeasureTheory.Measure.piConv_eq_conv_compl`, `MeasureTheory.Measure.piConv_const_eq_convolutionPower`, `MeasureTheory.Measure.map_piConv_addMonoidHom`: definitional, probability, empty, Dirac witness, single-index splitting, constant-family convolution-power, and additive-homomorphism pushforward properties.
- `ProbabilityTheory.zeroBiasMeasure_piConv`: variance-weighted mixture decomposition of `zeroBiasMeasure (Measure.piConv μ)` for independent centered square-integrable summands.

**Literature-linked results**

- *theorem, close match* — Proves structural splitting properties of piConv and Goldstein-Reinert's variance-weighted mixture decomposition for the zero-bias law of independent centered sums. (8 declarations; Goldstein & Reinert 1997; Ross 2011)

**Sources**: [Chen, Goldstein & Shao 2010](https://doi.org/10.1007/978-3-642-15007-4), *Normal Approximation by Stein's Method*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Goldstein & Reinert 1997](https://doi.org/10.1214/aoap/1043862419), *Stein's method and the zero bias transformation with application to simple random sampling*; [Ross 2011](https://doi.org/10.1214/11-ps182), *Fundamentals of Stein's method*


### Zero-Bias `W₁` Normal Approximation and Berry–Esseen CLT Bounds

`PaperLib.Probability.SteinMethod.ZeroBias.Wasserstein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SteinMethod/ZeroBias/Wasserstein.lean) · 7 public theorems · 0 definitions · 473 lines

Goldstein and Reinert's `1`-Wasserstein contraction bound comparing a centered square-integrable probability measure on `ℝ` against a matching centered Gaussian via its zero-bias transform, and quantitative `W₁` Berry–Esseen central limit bounds for independent sums, convolution powers, and i.i.d. random variables.

**Main declarations**

- `ProbabilityTheory.wassersteinEDist_one_gaussianReal_zero_one_le_two_mul_zeroBiasMeasure`, `ProbabilityTheory.wassersteinEDist_one_gaussianReal_le_two_mul_zeroBiasMeasure`: Goldstein– Reinert `W₁` contraction for unit-variance and general positive-variance centered laws.
- `ProbabilityTheory.wassersteinEDist_one_piConv_gaussianReal_le`, `ProbabilityTheory.wassersteinEDist_one_map_div_piConv_gaussianReal_le`, `ProbabilityTheory.wassersteinEDist_one_hasLaw_sum_div_gaussianReal_le`: quantitative `W₁` normal approximation for independent centered sums.
- `ProbabilityTheory.wassersteinEDist_one_convolutionPower_gaussianReal_le`, `ProbabilityTheory.wassersteinEDist_one_iid_sum_div_gaussianReal_le`: quantitative `W₁` Berry–Esseen rates for convolution powers and i.i.d. random variables.

**Literature-linked results**

- *theorem, close match* — Proves Goldstein-Reinert's factor-of-2 1-Wasserstein zero-bias normal bound and quantitative W1 Berry-Esseen rates for independent sums and convolution powers. (7 declarations; Goldstein & Reinert 1997; Ross 2011)

**Sources**: [Chen, Goldstein & Shao 2010](https://doi.org/10.1007/978-3-642-15007-4), *Normal Approximation by Stein's Method*; [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*; [Goldstein & Reinert 1997](https://doi.org/10.1214/aoap/1043862419), *Stein's method and the zero bias transformation with application to simple random sampling*; [Ross 2011](https://doi.org/10.1214/11-ps182), *Fundamentals of Stein's method*


