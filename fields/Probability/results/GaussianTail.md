# Gaussian Tail

Area `PaperLib.Probability.GaussianTail` of DeepMind's PaperLib: 38 modules, 868 public theorems, 69 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlexanderOscillation` | 2 | Alexander's Convex Oscillation Comparison Inequality |
| `BallTail` | 17 | Standard Gaussian Tail Bounds on Euclidean Balls |
| `BorellConcentration` | 7 | Vitale and Borell–TIS Concentration for Continuous Gaussian Processes |
| `ChiSquaredTail` | 19 | Chi-Squared Lower, Two-Sided, and Ghosh $\Psi$-Tail Inequalities |
| `CraigFormula` | 14 | Craig's Integral Representation for the Gaussian Tail Function |
| `CraigIntegral` | 6 | Craig's Integral Representation for the Gaussian Tail Function |
| `CubicInversion` | 20 | Cubic Moment Inversion for Gaussian Tails (Bentkus–Kalosha–van Zuijlen Lemma) |
| `EquiprobableRatio` | 10 | Equiprobable Log-Tail Ratio and Log-Power Riemann Sum Bound |
| `ExponentialExpectation` | 28 | Exponential Expectations of the Gaussian Tail Function |
| `FiniteBorellConcentration` | 8 | Vitale's Exponential Inequality and Finite-Dimensional Borell–TIS Concentration |
| `FoldedNormal` | 20 | Folded Normal Exponential Moments and Quadratic Difference Bounds |
| `GaussianGuerra` | 14 | Gaussian Covariance Square-Root Representation and Guerra Interpolation |
| `GordonBirnbaum` | 10 | Gordon–Birnbaum and Rational-Exponential Gaussian Tail Lower Bounds |
| `HittingTimeKernel` | 14 | Brownian Hitting-Time (Lévy) Kernel: Monotonicity, Integrability, and Riemann Sums |
| `IntervalLogConcavity` | 39 | Univariate Gaussian CDF and Bivariate Interval Mass Log-Concavity |
| `InverseTail` | 45 | Inverse Gaussian Tail Calculus and Heteroscedastic Bayes Threshold Theory |
| `LatticeCoverage` | 27 | Gaussian Lattice Sums, Coverage Ratios, and Isotropic Ball Tails |
| `LogConcavity` | 33 | Strict Log-Concavity and Global Quadratic-Exponential Bounds for the Gaussian Tail |
| `MaxAntiConcentration` | 17 | Multivariate Gaussian Stein Identity, Slepian–Stein Comparison, and Max Anti-Concentration |
| `MaxComparison` | 15 | Smooth-Maximum Kolmogorov Reduction and Gaussian Maximum Comparison Inequality |
| `MaxExpectationBounds` | 24 | Sharp Bounds and Perturbation Estimates for Expected Gaussian Maxima |
| `MillsRatio` | 69 | The Gaussian Tail Function, Mills' Ratio, and Classical Tail Inequalities |
| `MomentEquivalence` | 7 | Moment Equivalence for Centered Gaussian Measures and Quantile Tail Lower Bounds |
| `MultivariateMills` | 44 | Savage's Multivariate Mills' Ratio |
| `NormalCdfCurvature` | 37 | Curvature, Convex–Concave Structure, and PWL Error Bounds for the Standard Normal CDF |
| `NormalComparison` | 13 | Slepian's Inequality and Harper's Normal Comparison Result |
| `NormalTailBounds` | 24 | Normal Tail Standardization, Two-Sided Mills–Feller Bounds, and Finite-Sum Convolution |
| `QuantileBounds` | 18 | Gaussian Quantile Tail Bounds, Asymptotics, and Rational Approximations |
| `SmoothMax` | 53 | Smooth Maximum, Smooth Absolute Maximum, and $C^3$ Indicator Approximations |
| `SquareMax` | 43 | Expected Squared Gaussian Maxima and Shifted Gaussian Sequence Measures |
| `SudakovFernique` | 5 | Sudakov–Fernique Gaussian Comparison Inequality |
| `SudakovMinoration` | 31 | Gaussian Maxima and Finite Sudakov Minoration |
| `SzarekWerner` | 13 | Szarek–Werner Upper Bounds, Inverse Mills Monotonicity, and Gaussian Quantile Bridges |
| `TaylorBounds` | 34 | Alternating Exponential and Gaussian Integral Taylor Enclosures |
| `UniformTail` | 63 | Uniform Gaussian Tails, Euclidean Norm Stability, and Triangular-Array Maxima |
| `VitaleComparison` | 2 | Vitale's Modified Gaussian Comparison Inequalities (Finite-Dimensional Case) |
| `VitaleProcessComparison` | 8 | Vitale's Gaussian Process Comparison, Tail Bounds, and Sharpness |
| `WeightedChiSquared` | 15 | Weighted Chi-Squared Sub-Gamma MGF and Laurent–Massart Tail Bounds |

### Alexander's Convex Oscillation Comparison Inequality

`PaperLib.Probability.GaussianTail.AlexanderOscillation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianTail/AlexanderOscillation.lean) · 2 public theorems · 0 definitions · 943 lines

This module formalizes Alexander's (1985) convex oscillation comparison inequality, first for finite-dimensional centered Gaussian vectors and then for almost-surely continuous centered Gaussian processes on compact second-countable nonempty spaces.

**Main declarations**

- `ProbabilityTheory.integral_convex_iSup_sub_le_of_hasGaussianLaw`: finite-dimensional Alexander convex oscillation comparison inequality.
- `ProbabilityTheory.integral_convex_iSup_sub_le`: Alexander's convex oscillation comparison inequality for almost-surely continuous centered Gaussian processes on compact second-countable nonempty spaces.

**Literature-linked results**

- *theorem, close match* — Proves Alexander's convex oscillation comparison inequality for centered finite-dimensional Gaussian vectors and almost-surely continuous Gaussian processes via Gaussian covariance interpolation. (2 declarations; Alexander 1984; Guerra 2003; Vitale 2000)

**Sources**: [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Adler & Taylor 2007](https://doi.org/10.1007/978-0-387-48116-6), *Random Fields and Geometry*; [Alexander 1984](https://doi.org/10.1214/aop/1176993141), *Probability Inequalities for Empirical Processes and a Law of the Iterated Logarithm*; [Guerra 2003](https://doi.org/10.1007/s00220-002-0773-5), *Broken Replica Symmetry Bounds in the Mean Field Spin Glass Model*; [Vitale 2000](https://doi.org/10.1090/s0002-9939-00-05367-3), *Some comparisons for Gaussian processes*


### Standard Gaussian Tail Bounds on Euclidean Balls

`PaperLib.Probability.GaussianTail.BallTail` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianTail/BallTail.lean) · 17 public theorems · 0 definitions · 487 lines

This module establishes explicit upper bounds and asymptotic limits for the standard Gaussian measure of complements of Euclidean balls in arbitrary finite-dimensional real inner product spaces, building on Gordon's Mills-ratio upper bound from `PaperLib.Probability.GaussianTail.MillsRatio` and the isotropic density and product-law characterizations of `ProbabilityTheory.stdGaussian`.

**Main declarations**

- `ProbabilityTheory.gaussianQ_lt_inv_mul_gaussianPDFReal`, `ProbabilityTheory.gaussianQ_lt_inv_mul_exp`, `ProbabilityTheory.gaussianQ_le_inv_mul_exp`: Gordon's $1/x$ Gaussian tail upper bounds on $(0, \infty)$ in density and explicit exponential form.
- `ProbabilityTheory.stdGaussian_compl_ball_le`, `ProbabilityTheory.stdGaussian_compl_closedBall_le`: upper bounds for `(stdGaussian E).real (Metric.ball 0 r)ᶜ` and `(stdGaussian E).real (Metric.closedBall 0 r)ᶜ` valid for all finite-dimensional real inner product spaces `E` and all $r > 0$.
- `ProbabilityTheory.tendsto_stdGaussian_compl_ball_nhdsGT_zero`, `ProbabilityTheory.tendsto_stdGaussian_compl_closedBall_nhdsGT_zero`: convergence to $1$ as $r \to 0^+$ under `[Nontrivial E]`.
- `ProbabilityTheory.tendsto_rpow_mul_stdGaussian_compl_ball_atTop`, `ProbabilityTheory.tendsto_rpow_mul_stdGaussian_compl_closedBall_atTop`: super-polynomial decay of $r^p \gamma_E(B(0, r)^c)$ and $r^p \gamma_E(\overline{B}(0, r)^c)$ as $r \to +\infty$ for every $p \in \mathbb{R}$.
- `ProbabilityTheory.stdGaussian_compl_ball_fin_two_one`, `ProbabilityTheory.not_gaussianQ_le_inv_mul_exp_of_neg`, `ProbabilityTheory.not_stdGaussian_compl_ball_le_of_nonpos`, `ProbabilityTheory.not_stdGaussian_compl_ball_le_fin_two_neg_one`, `ProbabilityTheory.stdGaussian_compl_ball_eq_zero_of_subsingleton`, `ProbabilityTheory.stdGaussian_compl_ball_fin_zero_eq_zero`, `ProbabilityTheory.tendsto_stdGaussian_compl_ball_fin_zero_nhdsGT_zero`, `ProbabilityTheory.not_tendsto_stdGaussian_compl_ball_fin_zero_nhdsGT_zero`: nondegenerate positive witness on `EuclideanSpace ℝ (Fin 2)` at $r = 1$ and sharpness witnesses for $x < 0$, $r \le 0$ ($r = -1$), and `EuclideanSpace ℝ (Fin 0)`.

**Literature-linked results**

- *theorem, close match* — Establishes explicit upper bounds and asymptotic limits for standard Gaussian measures of Euclidean ball complements using Mills-ratio estimates. (17 declarations; Gordon 1941; Laurent & Massart 2000)

**Sources**: [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Gordon 1941](https://doi.org/10.1214/aoms/1177731721), *Values of Mills' Ratio of Area to Bounding Ordinate and of the Normal Probability Integral for Large Values of the Argument*; [Laurent & Massart 2000](https://doi.org/10.1214/aos/1015957395), *Adaptive estimation of a quadratic functional by model selection*


### Vitale and Borell–TIS Concentration for Continuous Gaussian Processes

`PaperLib.Probability.GaussianTail.BorellConcentration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianTail/BorellConcentration.lean) · 7 public theorems · 0 definitions · 872 lines

Extensions of Vitale's exponential inequality and the Borell–TIS sub-Gaussian concentration bounds from `PaperLib.Probability.GaussianTail.FiniteBorellConcentration` to almost-surely continuous centered Gaussian processes on compact second-countable spaces, together with sharpness and non-vacuity witnesses:

1. **Continuous Gaussian processes on compact second-countable spaces**: `integrable_iSup_abs_of_isGaussianProcess`, `integrable_iSup_of_isGaussianProcess`, `integral_exp_iSup_sub_half_variance_le`, `hasSubgaussianMGF_iSup_sub_integral`, and `measureReal_iSup_sub_integral_ge_le`.
2. **Sharpness and non-vacuity witnesses**: `integral_exp_iSup_sub_half_variance_unique_eq` and `exists_vitale_and_borell_tis_witness`.

**Public declarations** (extracted from source; the module docstring lists none)

`integrable_iSup_abs_of_isGaussianProcess`, `integrable_iSup_of_isGaussianProcess`, `integral_exp_iSup_sub_half_variance_le`, `hasSubgaussianMGF_iSup_sub_integral`, `measureReal_iSup_sub_integral_ge_le`, `integral_exp_iSup_sub_half_variance_unique_eq`, `exists_vitale_and_borell_tis_witness`

**Literature-linked results**

- *theorem, close match* — Extends Vitale's exponential moment bound and Borell-TIS sub-Gaussian tail concentration to almost-surely continuous centered Gaussian processes on compact spaces. (7 declarations; Borell 1975; Tsirelson, Ibragimov & Sudakov 1976; Vitale 1996)

**Sources**: [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Adler & Taylor 2007](https://doi.org/10.1007/978-0-387-48116-6), *Random Fields and Geometry*; [Borell 1975](https://doi.org/10.1007/bf01425510), *The Brunn-Minkowski inequality in Gauss space*; [Tsirelson, Ibragimov & Sudakov 1976](https://doi.org/10.1007/bfb0077482), *Norms of Gaussian sample functions*; [Vitale 1996](https://doi.org/10.1214/aop/1041903224), *The Wills functional and Gaussian processes*


### Chi-Squared Lower, Two-Sided, and Ghosh $\Psi$-Tail Inequalities

`PaperLib.Probability.GaussianTail.ChiSquaredTail` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianTail/ChiSquaredTail.lean) · 19 public theorems · 1 definitions · 568 lines

This module complements the Laurent–Massart upper tail bound in `PaperLib.Probability.GaussianTail.LatticeCoverage` with the matching lower tail bound, general finite-dimensional real inner product space `HasLaw` transport for `stdGaussian E`, the two-sided one-dimensional $\chi^2_1$ tail inequality, and Ghosh's (2021) $\Psi$-tail inequality for $\chi^2_k$:

1. **Laurent–Massart lower tail inequality**: via the elementary logarithmic inequality $t - t^2 \le \frac{1}{2} \log(1 + 2t)$ for $t \ge 0$, we establish $\mathbb{P}\!\left(\sum_{i=1}^d Z_i^2 \le d - 2\sqrt{dx}\right) \le e^{-x}$ for every $d > 0$ and $x \ge 0$ on `Fin d → ℝ` and on `EuclideanSpace ℝ (Fin d)`.
2. **Coordinate-free `HasLaw` transport on `stdGaussian E`**: for any finite-dimensional real inner product space $E$ with $d = \mathrm{finrank}_\mathbb{R} E$ and any random vector $U \sim \mathcal{N}(0, I_E)$, we transport both the lower tail (for $d > 0$) and the upper tail (for all $d \in \mathbb{N}$) via `(stdOrthonormalBasis ℝ E).repr`.
3. **Two-sided $\chi^2_1$ tail inequality**: for $Z \sim \mathcal{N}(0, 1)$ and $t \ge 0$, $\mathbb{P}(|Z^2 - 1| \ge 2(\sqrt{t} + t)) \le 2 e^{-t}$ (together with the strict-inequality version and `HasLaw` companion).
4. **Ghosh (2021) $\chi^2_k$ $\Psi$-tail inequality**: defining $\Psi(x) = x - 1 - \log x$ (`ProbabilityTheory.chiSquaredPsi`), we establish its API (`chiSquaredPsi_def`, `chiSquaredPsi_one`, `chiSquaredPsi_nonneg`, `strictMonoOn_chiSquaredPsi`), prove $\mathbb{P}(Y \ge k x) \le \exp(-\frac{k}{2} \Psi(x))$ for $Y \sim \chi^2_k$, $k > 0$, $x \ge 1$ (and its strict `Set.Ioi` companion), and specialize to `‖U‖ ^ 2` for `HasLaw U (stdGaussian E) P`.
5. **Sharpness and non-vacuity witnesses**: we refute the $d = 0$ lower tail at $x = 1$ (showing `0 < d` is sharp) and provide explicit $d = 1$ non-vacuity witnesses for the lower tail, two-sided $\chi^2_1$ tail, and Ghosh $\Psi$-tail bounds.

**Main declarations**

- `ProbabilityTheory.half_mul_log_one_add_two_mul_ge`: elementary inequality $t - t^2 \le \frac{1}{2} \log(1 + 2t)$ for $t \ge 0$.
- `ProbabilityTheory.measureReal_sum_sq_le_laurent_massart`, `ProbabilityTheory.measureReal_euclideanSpace_norm_sq_le_laurent_massart`: Laurent–Massart $\chi^2_d$ lower tail bounds on `Fin d → ℝ` and `EuclideanSpace ℝ (Fin d)`.
- `ProbabilityTheory.HasLaw.measureReal_norm_sq_le_laurent_massart`, `ProbabilityTheory.HasLaw.measureReal_norm_sq_ge_laurent_massart`: coordinate-free lower and upper Laurent–Massart tail bounds for `HasLaw U (stdGaussian E) P`.
- `ProbabilityTheory.measureReal_abs_sq_sub_one_ge_laurent_massart`, `ProbabilityTheory.measureReal_abs_sq_sub_one_gt_laurent_massart`, `ProbabilityTheory.HasLaw.measureReal_abs_sq_sub_one_gt_laurent_massart`: two-sided $\chi^2_1$ tail bounds.
- `ProbabilityTheory.chiSquaredPsi`, `ProbabilityTheory.chiSquaredPsi_def`, `ProbabilityTheory.chiSquaredPsi_one`, `ProbabilityTheory.chiSquaredPsi_nonneg`, `ProbabilityTheory.strictMonoOn_chiSquaredPsi`: Ghosh's $\Psi(x) = x - 1 - \log x$ rate function and its basic properties.
- `ProbabilityTheory.chiSquaredMeasure_Ici_mul_le`, `ProbabilityTheory.chiSquaredMeasure_Ioi_mul_le`, `ProbabilityTheory.HasLaw.measureReal_norm_sq_ge_psi_stdGaussian`: Ghosh's $\chi^2_k$ $\Psi$-tail inequalities.
- `ProbabilityTheory.not_measureReal_sum_sq_le_laurent_massart_zero`, `ProbabilityTheory.laurent_massart_lower_dim_one_witness`, `ProbabilityTheory.laurent_massart_two_sided_dim_one_witness`, `ProbabilityTheory.chiSquaredMeasure_psi_dim_one_witness`: $d = 0$ sharpness refutation and explicit $d = 1$ non-vacuity witnesses.

**Literature-linked results**

- *theorem, close match* — Proves Laurent-Massart lower and two-sided tail inequalities for chi-squared laws and squared norms of standard Gaussian vectors. (19 declarations; Laurent & Massart 2000; Tong 1990)

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Laurent & Massart 2000](https://doi.org/10.1214/aos/1015957395), *Adaptive estimation of a quadratic functional by model selection*; [Tong 1990](https://doi.org/10.1007/978-1-4613-9655-0), *The Multivariate Normal Distribution*


### Craig's Integral Representation for the Gaussian Tail Function

`PaperLib.Probability.GaussianTail.CraigFormula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianTail/CraigFormula.lean) · 14 public theorems · 1 definitions · 446 lines

This module establishes Craig's trigonometric integral formula for the standard Gaussian upper tail function `ProbabilityTheory.gaussianQ`, $$Q(x) = \frac{1}{\pi} \int_0^{\pi/2} \exp\!\left(-\frac{x^2}{2\sin^2\theta}\right) d\theta \qquad (x \ge 0),$$ together with regularity and integrability of the trigonometric integrand, negative-axis sharpness witnesses showing failure of the identity for $x < 0$, and Craig's moment-generating function expectation identity for $Q(\sqrt{c\,\Omega})$ on general finite measure spaces.

**Main declarations**

- `ProbabilityTheory.exp_neg_sq_div_two_mul_sin_sq_nonneg`, `ProbabilityTheory.exp_neg_sq_div_two_mul_sin_sq_le_one`, `ProbabilityTheory.continuousOn_exp_neg_sq_div_two_mul_sin_sq`, `ProbabilityTheory.integrableOn_exp_neg_sq_div_two_mul_sin_sq`, `ProbabilityTheory.intervalIntegrable_exp_neg_sq_div_two_mul_sin_sq`, `ProbabilityTheory.intervalIntegral_exp_neg_sq_div_two_mul_sin_sq_eq_setIntegral`: pointwise bounds, continuity on $(0, \pi / 2)$, and Lebesgue/interval integrability of Craig's integrand.
- `ProbabilityTheory.gaussianQ_eq_craig_setIntegral`, `ProbabilityTheory.gaussianQ_eq_craig_integral`: Craig's set-integral and interval-integral representations of `ProbabilityTheory.gaussianQ` for $x \ge 0$.
- `ProbabilityTheory.craig_integral_zero`, `ProbabilityTheory.craig_integral_le_half`, `ProbabilityTheory.craig_integral_lt_gaussianQ_of_neg`, `ProbabilityTheory.not_gaussianQ_eq_craig_integral_of_neg`: exact evaluation at $x = 0$, the global upper bound $1 / 2$ on the Craig integral, and strict reversal for all $x < 0$.
- `ProbabilityTheory.intervalIntegrable_mgf_neg_div_two_mul_sin_sq`, `ProbabilityTheory.integral_gaussianQ_sqrt_mul_eq_craig_mgf`: interval integrability of the composed moment-generating function and Craig's expectation identity $\mathbb{E}[Q(\sqrt{c\,\Omega})] = \pi^{-1} \int_0^{\pi/2} M_\Omega(-c / (2\sin^2\theta))\,d\theta$.

**Literature-linked results**

- *theorem, close match* — Establishes Craig's finite-interval trigonometric integral representation and regularity properties for the standard Gaussian upper tail function. (14 declarations; Gordon 1941; Mills 1926)

**Sources**: [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Tong 1990](https://doi.org/10.1007/978-1-4613-9655-0), *The Multivariate Normal Distribution*; [Gordon 1941](https://doi.org/10.1214/aoms/1177731721), *Values of Mills' Ratio of Area to Bounding Ordinate and of the Normal Probability Integral for Large Values of the Argument*; [Mills 1926](https://doi.org/10.1093/biomet/18.3-4.395), *Table of the Ratio: Area to Bounding Ordinate, for Any Portion of Normal Curve*


### Craig's Integral Representation for the Gaussian Tail Function

`PaperLib.Probability.GaussianTail.CraigIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianTail/CraigIntegral.lean) · 6 public theorems · 1 definitions · 684 lines

This module formalizes Craig's finite-interval trigonometric integral representation for the standard Gaussian upper tail function `ProbabilityTheory.gaussianQ` on $[0, \infty)$, $$ Q(x) = \frac{1}{\pi} \int_0^{\pi / 2} \exp\!\left(-\frac{x^2}{2 \sin^2 \theta}\right) \mathrm{d}\theta \qquad (x \ge 0), $$ together with the Laplace transform of `ProbabilityTheory.expMeasure` at nonnegative arguments and the resulting moment-generating-function averaging identities for expectations of $Q(\sqrt{a Y})$ and $Q(\sqrt{a Y})\,Q(\sqrt{b Y})$ under an exponential law $Y \sim \mathrm{Exp}(r)$ ($r > 0$).

**Main declarations**

- `ProbabilityTheory.craigIntegrand`, `ProbabilityTheory.craigIntegrand_def`, `ProbabilityTheory.craigIntegrand_zero`: the angular integrand $\exp\bigl(-x^2 / (2 \sin^2 \theta)\bigr)$ of Craig's representation and its evaluation at $x = 0$.
- `ProbabilityTheory.gaussianQ_eq_craigIntegral`: Craig's identity $Q(x) = \pi^{-1} \int_0^{\pi / 2} \exp\bigl(-x^2 / (2 \sin^2 \theta)\bigr)\,\mathrm{d}\theta$ for all $x \ge 0$, proved under standard Lean axioms by parametric differentiation under the integral sign, explicit angular antidifferentiation via $u = x \cot \theta$, and comparison at $+\infty$.
- `ProbabilityTheory.mgf_neg_expMeasure`: Laplace transform $\int y \mapsto e^{-s y}\,\mathrm{d}(\mathrm{expMeasure}\;r) = r / (r + s)$ for $r > 0$ and $s \ge 0$.
- `ProbabilityTheory.integral_gaussianQ_sqrt_expMeasure`: exact expectation formula $\int Q(\sqrt{a y})\,\mathrm{d}(\mathrm{expMeasure}\;r) = \frac{1}{2}\bigl(1 - \sqrt{a / (2 r + a)}\bigr)$ for $r > 0$ and $a \ge 0$.
- `ProbabilityTheory.integral_gaussianQ_sqrt_mul_expMeasure`: exact double-integral expectation formula for $\int Q(\sqrt{a y})\,Q(\sqrt{b y})\,\mathrm{d}(\mathrm{expMeasure}\;r)$ when $r > 0$ and $a, b \ge 0$.

**Literature-linked results**

- *theorem, close match* — Proves Craig's integral formula for the standard Gaussian upper tail function together with closed-form exponential-law expectations of composite Gaussian tails. (6 declarations; Gordon 1941; Tong 1990)

**Sources**: [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Gordon 1941](https://doi.org/10.1214/aoms/1177731721), *Values of Mills' Ratio of Area to Bounding Ordinate and of the Normal Probability Integral for Large Values of the Argument*; [Tong 1990](https://doi.org/10.1007/978-1-4613-9655-0), *The Multivariate Normal Distribution*


### Cubic Moment Inversion for Gaussian Tails (Bentkus–Kalosha–van Zuijlen Lemma)

`PaperLib.Probability.GaussianTail.CubicInversion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianTail/CubicInversion.lean) · 20 public theorems · 1 definitions · 846 lines

This module formalizes the cubic ($\alpha = 3$) moment-inversion inequality for real Gaussian distributions (Lemma 1.1 of Bentkus, Kalosha, and van Zuijlen, 2006), building directly on the strict log-concavity of `ProbabilityTheory.gaussianQ` from `PaperLib.Probability.GaussianTail.LogConcavity`.

**Main declarations**

- `ProbabilityTheory.logGaussianQ_le_add_logGaussianQDeriv_mul`, `ProbabilityTheory.gaussianQ_le_mul_exp_logGaussianQDeriv`, `ProbabilityTheory.gaussianQ_lt_mul_exp_logGaussianQDeriv`: global log-concavity tangent upper bounds for `ProbabilityTheory.logGaussianQ` and `ProbabilityTheory.gaussianQ`.
- `ProbabilityTheory.integrable_posPart_sub_pow_three_of_hasLaw_gaussianReal`, `ProbabilityTheory.integrableOn_Ioi_three_mul_sq_mul_gaussianQ`, `ProbabilityTheory.integral_posPart_sub_pow_three_gaussianReal_eq`: integrability of $(Z - h)_+^3$ under arbitrary Gaussian laws and Tonelli layer-cake representation of $\mathbb{E}_{Y \sim \mathcal{N}(0, 1)}[(Y - h)_+^3]$.
- `ProbabilityTheory.integrableOn_Ioi_three_mul_sq_mul_exp_neg`, `ProbabilityTheory.integral_Ioi_three_mul_sq_mul_exp_neg`, `ProbabilityTheory.integral_posPart_sub_cube_div_le_gaussianQ`, `ProbabilityTheory.exists_lt_integral_posPart_sub_cube_div_le_gaussianReal_zero_one`: exact exponential-polynomial integral $\int_h^\infty 3(u - h)^2 e^{-\lambda(u - h)}\,\mathrm{d}u = 6/\lambda^3$ and the standard Gaussian cubic inversion theorem.
- `ProbabilityTheory.exists_lt_integral_posPart_sub_cube_div_le_gaussianReal`, `ProbabilityTheory.bddBelow_integral_posPart_sub_cube_div`, `ProbabilityTheory.sInf_integral_posPart_sub_cube_div_le_gaussianReal`: general Gaussian cubic inversion theorem for arbitrary `HasLaw Z (gaussianReal m v) P` (covering both $v > 0$ and $v = 0$) and its infimum formulation.
- `ProbabilityTheory.exists_lt_integral_even_cubic_div_le_gaussianReal`, `ProbabilityTheory.bddBelow_integral_even_cubic_div`, `ProbabilityTheory.sInf_integral_even_cubic_div_le_gaussianReal`: symmetric centered Gaussian cubic inversion theorems for $|Z|$ and $x \ge 0$ with $f_h(t) = (t - h)_+^3 + (-t - h)_+^3$.
- `ProbabilityTheory.exists_nontrivial_cubicInversion_witness`, `ProbabilityTheory.cubicInversion_markov_zero_fails_at_one`, `ProbabilityTheory.not_exists_lt_cubicInversion_const_one`, `ProbabilityTheory.sInf_even_cubic_div_dirac_zero_eq_two`: non-vacuity witness at $x = 1$, failure of the unshifted $h = 0$ cubic Markov bound at $x = 1$, impossibility of prefactor $1$ for $\mathcal{N}(1, 0)$ at $x = 0$, and exact infimum $2$ for the symmetric Dirac mass at $0$.

**Literature-linked results**

- *theorem, close match* — Formalizes cubic truncated-moment inversion inequalities for real Gaussian laws from strict log-concavity of the Gaussian upper tail function. (20 declarations; Sampford 1953; Bagnoli & Bergstrom 2005; Gordon 1941)

**Sources**: [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Sampford 1953](https://doi.org/10.1214/aoms/1177729093), *Some Inequalities on Mill's Ratio and Related Functions*; [Bagnoli & Bergstrom 2005](https://doi.org/10.1007/s00199-004-0514-4), *Log-concave probability and its applications*; [Gordon 1941](https://doi.org/10.1214/aoms/1177731721), *Values of Mills' Ratio of Area to Bounding Ordinate and of the Normal Probability Integral for Large Values of the Argument*


### Equiprobable Log-Tail Ratio and Log-Power Riemann Sum Bound

`PaperLib.Probability.GaussianTail.EquiprobableRatio` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianTail/EquiprobableRatio.lean) · 10 public theorems · 1 definitions · 531 lines

Flags: 1 formalization caveat

This module formalizes the threshold-dependent equiprobable log-tail ratio `ProbabilityTheory.equiprobableLogTailRatio` interpolating $(1 - t) / \bigl(\log Q(b) - \log Q(b / \sqrt{t})\bigr)$ on $(0, 1)$ by $0$ on $(-\infty, 0]$ and by $2 R(b) / b$ on $[1, \infty)$, proving denominator positivity on $(0, 1)$, continuity on $[0, 1]$, strict monotonicity on $(0, 1)$, and monotonicity on $[0, 1]$. It also proves Lebesgue integrability and the uniform left Riemann sum upper bound on $(0, 1)$ for the log-power kernel $x \mapsto (-x \log x)^{-1/4}$.

**Main declarations**

- `ProbabilityTheory.equiprobableLogTailRatio`, `ProbabilityTheory.equiprobableLogTailRatio_def`, `ProbabilityTheory.equiprobableLogTailRatio_apply_Ioo`, `ProbabilityTheory.equiprobableLogTailRatio_of_nonpos`, `ProbabilityTheory.equiprobableLogTailRatio_of_one_le`: piecewise definition and evaluation API.
- `ProbabilityTheory.sub_log_gaussianQ_div_sqrt_pos`, `ProbabilityTheory.continuousOn_equiprobableLogTailRatio`, `ProbabilityTheory.strictMonoOn_equiprobableLogTailRatio_Ioo`, `ProbabilityTheory.monotoneOn_equiprobableLogTailRatio`: denominator positivity, continuity on $[0, 1]$, strict increase on $(0, 1)$, and monotonicity on $[0, 1]$.
- `ProbabilityTheory.integrableOn_Ioo_neg_mul_log_rpow`, `ProbabilityTheory.sum_neg_mul_log_rpow_div_le`: Lebesgue integrability and uniform Riemann sum bound for $(-x \log x)^{-1/4}$ on $(0, 1)$.

**Literature-linked results**

- *theorem, close match* — Establishes continuity, strict monotonicity on (0, 1), and log-power Riemann-sum bounds for the equiprobable Gaussian log-tail ratio. (10 declarations; Sampford 1953; Bagnoli & Bergstrom 2005; Gordon 1941)

**Sources**: [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Sampford 1953](https://doi.org/10.1214/aoms/1177729093), *Some Inequalities on Mill's Ratio and Related Functions*; [Bagnoli & Bergstrom 2005](https://doi.org/10.1007/s00199-004-0514-4), *Log-concave probability and its applications*; [Gordon 1941](https://doi.org/10.1214/aoms/1177731721), *Values of Mills' Ratio of Area to Bounding Ordinate and of the Normal Probability Integral for Large Values of the Argument*


### Exponential Expectations of the Gaussian Tail Function

`PaperLib.Probability.GaussianTail.ExponentialExpectation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianTail/ExponentialExpectation.lean) · 28 public theorems · 1 definitions · 525 lines

This module establishes closed-form expectations, integrability, linear-combination rules, monotonicity, high-SNR asymptotic limits, and sharpness witnesses for the composite Gaussian tail function $\gamma \mapsto Q(\sqrt{2 c \gamma})$ under an exponential law $\mathrm{Exp}(r)$ on $(0, \infty)$.

**Main declarations**

- `ProbabilityTheory.hasDerivAt_gaussianQ_sqrt_mul`, `ProbabilityTheory.hasDerivAt_exp_neg_mul_gaussianQ_sqrt_antideriv`: chain-rule derivative of $\gamma \mapsto Q(\sqrt{2 c \gamma})$ and cancellation formula for the explicit antiderivative of $\gamma \mapsto e^{-r \gamma} Q(\sqrt{2 c \gamma})$.
- `ProbabilityTheory.integrableOn_exp_mul_gaussianQ_sqrt`, `ProbabilityTheory.integrable_gaussianQ_sqrt_expMeasure`, `ProbabilityTheory.integral_Ioi_exp_mul_gaussianQ_sqrt`, `ProbabilityTheory.integral_gaussianQ_sqrt_two_mul_expMeasure`, `ProbabilityTheory.integral_gaussianQ_sqrt_expMeasure_inv`, `ProbabilityTheory.HasLaw.integrable_gaussianQ_sqrt_expMeasure`, `ProbabilityTheory.HasLaw.integral_gaussianQ_sqrt_expMeasure`, `ProbabilityTheory.HasLaw.integral_gaussianQ_sqrt_expMeasure_inv`: improper-integral and `expMeasure` / `HasLaw` integrability and closed-form expectation identities.
- `ProbabilityTheory.integral_sum_gaussianQ_sqrt_expMeasure`, `ProbabilityTheory.HasLaw.integral_sum_gaussianQ_sqrt_expMeasure`, `ProbabilityTheory.integral_gaussianQ_sqrt_expMeasure_zero_scale`, `ProbabilityTheory.integral_gaussianQ_sqrt_expMeasure_pos`, `ProbabilityTheory.integral_gaussianQ_sqrt_expMeasure_le_half`, `ProbabilityTheory.integral_gaussianQ_sqrt_expMeasure_lt_half`: finite linear combinations, zero-scale boundary, and positivity/upper bounds.
- `ProbabilityTheory.integral_gaussianQ_sqrt_expMeasure_mono_rate`, `ProbabilityTheory.integral_gaussianQ_sqrt_expMeasure_strictMono_rate`, `ProbabilityTheory.integral_gaussianQ_sqrt_expMeasure_inv_anti`, `ProbabilityTheory.integral_gaussianQ_sqrt_expMeasure_inv_strictAnti`, `ProbabilityTheory.integral_gaussianQ_sqrt_expMeasure_anti_scale`, `ProbabilityTheory.integral_gaussianQ_sqrt_expMeasure_strictAnti_scale`: monotonicity in the rate $r$, mean parameter $\sigma^2 = r^{-1}$, and scale $c$.
- `ProbabilityTheory.tendsto_integral_gaussianQ_sqrt_expMeasure_nhdsGT_zero`, `ProbabilityTheory.tendsto_integral_gaussianQ_sqrt_expMeasure_inv_atTop`: high-SNR asymptotic vanishing limits as $r \to 0^+$ and $\sigma^2 \to +\infty$.
- `ProbabilityTheory.integral_gaussianQ_sqrt_expMeasure_one_one`, `ProbabilityTheory.integral_gaussianQ_sqrt_expMeasure_three_one`, `ProbabilityTheory.integral_gaussianQ_sqrt_expMeasure_nonpos`, `ProbabilityTheory.integral_gaussianQ_sqrt_expMeasure_nonpos_ne_half`: exact non-vacuity evaluations and nonpositive-rate boundary witnesses.

**Literature-linked results**

- *theorem, close match* — Derives closed-form expectations, monotonicity, and high-signal asymptotics for composite Gaussian tail functions integrated against exponential laws. (28 declarations; Gordon 1941; Sampford 1953)

**Sources**: [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Tong 1990](https://doi.org/10.1007/978-1-4613-9655-0), *The Multivariate Normal Distribution*; [Gordon 1941](https://doi.org/10.1214/aoms/1177731721), *Values of Mills' Ratio of Area to Bounding Ordinate and of the Normal Probability Integral for Large Values of the Argument*; [Sampford 1953](https://doi.org/10.1214/aoms/1177729093), *Some Inequalities on Mill's Ratio and Related Functions*


### Vitale's Exponential Inequality and Finite-Dimensional Borell–TIS Concentration

`PaperLib.Probability.GaussianTail.FiniteBorellConcentration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianTail/FiniteBorellConcentration.lean) · 8 public theorems · 4 definitions · 881 lines

Exponential and sub-Gaussian concentration for suprema of finite-dimensional centered Gaussian vectors and finite-index centered Gaussian processes:

1. **Vitale's (1996) exponential inequality on finite index sets**: `integral_exp_iSup_mulVec_sub_half_sum_sq_le_pi_gaussianReal`, `integral_exp_iSup_sub_half_variance_le_of_hasGaussianLaw`, and `integral_exp_iSup_sub_half_variance_le_of_isGaussianProcess_fintype`.
2. **Borell–TIS concentration and supremum integrability on finite index sets**: `hasSubgaussianMGF_iSup_mulVec_sub_integral_pi_gaussianReal`, `measureReal_iSup_mulVec_sub_integral_ge_le_pi_gaussianReal`, `hasSubgaussianMGF_iSup_sub_integral_of_hasGaussianLaw`, `measureReal_iSup_sub_integral_ge_le_of_hasGaussianLaw`, `measureReal_iSup_sub_integral_ge_le_of_isGaussianProcess_fintype`, and `integrable_iSup_of_hasGaussianLaw_fintype`.

**Public declarations** (extracted from source; the module docstring lists none)

`integral_exp_iSup_mulVec_sub_half_sum_sq_le_pi_gaussianReal`, `integral_exp_iSup_sub_half_variance_le_of_hasGaussianLaw`, `integral_exp_iSup_sub_half_variance_le_of_isGaussianProcess_fintype`, `hasSubgaussianMGF_iSup_mulVec_sub_integral_pi_gaussianReal`, `measureReal_iSup_mulVec_sub_integral_ge_le_pi_gaussianReal`, `hasSubgaussianMGF_iSup_sub_integral_of_hasGaussianLaw`, `measureReal_iSup_sub_integral_ge_le_of_isGaussianProcess_fintype`, `integrable_iSup_of_hasGaussianLaw_fintype`

**Literature-linked results**

- *theorem, close match* — Proves Vitale's exponential inequality and sub-Gaussian Borell-TIS concentration for suprema of finite-dimensional centered Gaussian vectors and finite-index Gaussian processes. (8 declarations; Vitale 1996; Borell 1975; Tsirelson, Ibragimov & Sudakov 1976)

**Sources**: [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Vitale 1996](https://doi.org/10.1214/aop/1041903224), *The Wills functional and Gaussian processes*; [Borell 1975](https://doi.org/10.1007/bf01425510), *The Brunn-Minkowski inequality in Gauss space*; [Tsirelson, Ibragimov & Sudakov 1976](https://doi.org/10.1007/bfb0077482), *Norms of Gaussian sample functions*


### Folded Normal Exponential Moments and Quadratic Difference Bounds

`PaperLib.Probability.GaussianTail.FoldedNormal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianTail/FoldedNormal.lean) · 20 public theorems · 1 definitions · 515 lines

This module defines the centered exponential moment of the folded standard normal distribution, `ProbabilityTheory.foldedNormalExpTail`, given explicitly for $\delta \in \mathbb{R}$ by $\omega(\delta) = 2 e^{\delta^2 / 2} \Phi(\delta) - 1$, where $\Phi = \mathrm{cdf}(\mathcal{N}(0, 1))$ is the standard normal cumulative distribution function.

**Main declarations**

- `ProbabilityTheory.foldedNormalExpTail`, `ProbabilityTheory.foldedNormalExpTail_def`, `ProbabilityTheory.foldedNormalExpTail_zero`: definition of $\omega(\delta)$, definitional unfolding, and vanishing at $\delta = 0$.
- `ProbabilityTheory.integrable_exp_mul_abs_sub_one_gaussianReal`, `ProbabilityTheory.foldedNormalExpTail_eq_integral`: integrability of $r \mapsto e^{\delta |r|} - 1$ and integral identity $\omega(\delta) = \int (e^{\delta |r|} - 1)\,\mathrm{d}\mathcal{N}(0, 1)$.
- `ProbabilityTheory.strictMono_foldedNormalExpTail`, `ProbabilityTheory.monotone_foldedNormalExpTail`, `ProbabilityTheory.foldedNormalExpTail_nonneg_iff`, `ProbabilityTheory.foldedNormalExpTail_nonneg`, `ProbabilityTheory.foldedNormalExpTail_pos_iff`, `ProbabilityTheory.foldedNormalExpTail_pos`, `ProbabilityTheory.foldedNormalExpTail_neg_iff`, `ProbabilityTheory.foldedNormalExpTail_neg_of_neg`, `ProbabilityTheory.foldedNormalExpTail_nonpos_iff`, `ProbabilityTheory.foldedNormalExpTail_nonpos`: strict monotonicity and exact sign characterizations across $\mathbb{R}$.
- `ProbabilityTheory.integrable_exp_mul_abs_sub_one_sq_gaussianReal`, `ProbabilityTheory.foldedNormalExpTail_two_mul_sub_two_mul`, `ProbabilityTheory.foldedNormalExpTail_two_mul_sub_two_mul_nonneg`, `ProbabilityTheory.foldedNormalExpTail_two_mul_sub_two_mul_pos`: exact dyadic difference identity and nonnegativity / strict positivity for $\delta \ne 0$.
- `ProbabilityTheory.foldedNormalExpTail_two_mul_sub_two_mul_le`: bounded-interval $O(\delta^2)$ upper bound $\omega(2\delta) - 2\omega(\delta) \le 2(2 e^{(2R+1)^2/2}\Phi(2R+1))\delta^2$ for $|\delta| \le R$.
- `ProbabilityTheory.foldedNormalExpTail_two_mul_sub_two_mul_le_one`, `ProbabilityTheory.foldedNormalExpTail_two_sub_two_mul_one_pos`, `ProbabilityTheory.foldedNormalExpTail_two_sub_two_mul_one_le`, `ProbabilityTheory.foldedNormalExpTail_neg_one_lt_zero`, `ProbabilityTheory.not_exists_const_foldedNormalExpTail_two_mul_sub_two_mul_le_of_nonneg`, `ProbabilityTheory.not_exists_const_foldedNormalExpTail_two_mul_sub_two_mul_le_univ`: explicit $R = 1$ bounds, negative-axis evaluation, and non-existence of a global quadratic constant on $[0, \infty)$ or $\mathbb{R}$.

**Literature-linked results**

- *theorem, close match* — Proves integral identities, strict monotonicity, and quadratic difference bounds for exponential moments of the folded standard normal law. (23 declarations; Tong 1990; Gordon 1941; Sampford 1953)

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Tong 1990](https://doi.org/10.1007/978-1-4613-9655-0), *The Multivariate Normal Distribution*; [Gordon 1941](https://doi.org/10.1214/aoms/1177731721), *Values of Mills' Ratio of Area to Bounding Ordinate and of the Normal Probability Integral for Large Values of the Argument*; [Sampford 1953](https://doi.org/10.1214/aoms/1177729093), *Some Inequalities on Mill's Ratio and Related Functions*


### Gaussian Covariance Square-Root Representation and Guerra Interpolation

`PaperLib.Probability.GaussianTail.GaussianGuerra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianTail/GaussianGuerra.lean) · 14 public theorems · 0 definitions · 765 lines

This module provides the shared Gaussian comparison engine used by finite-dimensional and continuous-process comparison inequalities (Sudakov–Fernique, Vitale, and Alexander's oscillation inequality), proved from standard Lean axioms:

1. **Covariance square-root representation**: Every centered finite-dimensional Gaussian vector `X : Ω → ι → ℝ` admits a symmetric positive-semidefinite matrix square root `A` with `A * A = C` such that `X` agrees in law with `g ↦ fun i ↦ ∑ k, A i k * g k` under the standard product Gaussian measure `Measure.pi (fun _ ↦ gaussianReal 0 1)`.
2. **Guerra covariance interpolation and Gaussian integration by parts**: For smooth `C²` functionals `F : (ι → ℝ) → ℝ` of linear growth with bounded first and second partial derivatives, interpolating between `AX` and `AY` along `H(t) = √t · AX g + √(1 - t) · AY g'` gives `𝔼[F(AX g)] ≤ 𝔼[F(AY g')]` whenever `∑ i j, ∂ᵢ∂ⱼ F(x) (CX i j - CY i j) ≤ 0`.
3. **Sandwich approximation and dense finite exhaustion**: Uniform sandwich limits as `β → ∞` together with monotone dense-sequence exhaustion on nonempty compact second-countable spaces `T`.

**Main declarations**

- `ProbabilityTheory.hasGaussianLaw_matMul_pi`, `ProbabilityTheory.integral_matMul_pi`, `ProbabilityTheory.cov_matMul_pi`: Gaussianity, zero mean, and covariance of linear transforms of standard i.i.d. normals.
- `ProbabilityTheory.exists_cov_sqrt_pi_gaussianReal`, `ProbabilityTheory.hasGaussianLaw_of_isGaussianProcess_fintype`: law representation via the covariance matrix square root and finite-marginal Gaussianity of Gaussian processes.
- `ProbabilityTheory.integral_guerra_comp_le_of_hessian`, `ProbabilityTheory.cov_sub_self_eq_integral_sub_sq`, `ProbabilityTheory.cov_sub_matrix_neg_type`, `ProbabilityTheory.integral_comp_cov_sqrt_pi`, `ProbabilityTheory.integrable_comp_linear_bound`, `ProbabilityTheory.integral_le_of_sand_approx`: Guerra interpolation engine and sandwich comparison lemma.
- `ProbabilityTheory.continuous_exists_eq_ciSup`, `ProbabilityTheory.exists_dense_finset_exhaustion`, `ProbabilityTheory.tendsto_integral_ciSup_exhaustion`: attainment of suprema and dense finite exhaustion convergence on compact second-countable spaces.

**Literature-linked results**

- *theorem, close match* — Establishes covariance square-root representations and Guerra's Gaussian covariance interpolation formula for smooth test functions. (14 declarations; Guerra 2003; Slepian 1962; Stein 1981)

**Sources**: [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Adler & Taylor 2007](https://doi.org/10.1007/978-0-387-48116-6), *Random Fields and Geometry*; [Guerra 2003](https://doi.org/10.1007/s00220-002-0773-5), *Broken Replica Symmetry Bounds in the Mean Field Spin Glass Model*; [Slepian 1962](https://doi.org/10.1002/j.1538-7305.1962.tb02419.x), *The One-Sided Barrier Problem for Gaussian Noise*; [Stein 1981](https://doi.org/10.1214/aos/1176345632), *Estimation of the Mean of a Multivariate Normal Distribution*


### Gordon–Birnbaum and Rational-Exponential Gaussian Tail Lower Bounds

`PaperLib.Probability.GaussianTail.GordonBirnbaum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianTail/GordonBirnbaum.lean) · 10 public theorems · 0 definitions · 142 lines

This module extends `PaperLib.Probability.GaussianTail.MillsRatio` with explicit rational-exponential lower bounds for the standard Gaussian upper tail $Q(x) = 1 - \Phi(x)$ and Mills' ratio $R(x) = Q(x) / \phi(x)$:

1. **Gordon–Birnbaum tail lower bound**: $\frac{x}{x^2 + 1}\,\phi(x) < Q(x)$ on $\mathbb{R}$.
2. **Rational and normalized Mills-ratio lower bounds for $x \ge 2$**: $\sqrt{2\pi} / (4x) < 3 / (4x) < R(x)$.
3. **Rational-exponential Gaussian tail lower bound for $x \ge 2$ and threshold sharpness**: $1 / (4x e^{x^2 / 2}) < Q(x) = 1 - \Phi(x)$ for all $x \ge 2$, together with an active witness at $x = 2$ and a strict reversal at $x = 1 / 10 > 0$ showing that the threshold $x \ge 2$ cannot be relaxed to $x > 0$.

**Main declarations**

- `ProbabilityTheory.div_add_one_mul_gaussianPDFReal_lt_gaussianQ`, `ProbabilityTheory.three_div_four_mul_lt_millsRatio`, `ProbabilityTheory.sqrt_two_pi_div_four_mul_lt_millsRatio`, `ProbabilityTheory.one_div_four_mul_exp_lt_gaussianQ`, `ProbabilityTheory.one_div_four_mul_exp_le_gaussianQ`, `ProbabilityTheory.one_div_four_mul_exp_lt_one_sub_cdf_gaussianReal`, `ProbabilityTheory.one_div_four_mul_exp_le_one_sub_cdf_gaussianReal`, `ProbabilityTheory.one_div_eight_mul_exp_two_lt_gaussianQ_two`, `ProbabilityTheory.gaussianQ_one_tenth_lt_one_div_four_mul_exp`, `ProbabilityTheory.not_one_div_four_mul_exp_le_gaussianQ_one_tenth`: Gordon–Birnbaum tail lower bound, rational-exponential lower bounds for $x \ge 2$, active witness at $x = 2$, and threshold-sharpness counterexample at $x = 1 / 10 > 0$.

**Literature-linked results**

- *theorem, exact match* — Proves the Gordon-Birnbaum rational lower bound and explicit rational-exponential lower bounds for Mills' ratio and the standard Gaussian upper tail. (10 declarations; Gordon 1941; Birnbaum 1942; Mills 1926)

**Sources**: [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Gordon 1941](https://doi.org/10.1214/aoms/1177731721), *Values of Mills' Ratio of Area to Bounding Ordinate and of the Normal Probability Integral for Large Values of the Argument*; [Birnbaum 1942](https://doi.org/10.1214/aoms/1177731611), *An Inequality for Mill's Ratio*; [Mills 1926](https://doi.org/10.1093/biomet/18.3-4.395), *Table of the Ratio: Area to Bounding Ordinate, for Any Portion of Normal Curve*


### Brownian Hitting-Time (Lévy) Kernel: Monotonicity, Integrability, and Riemann Sums

`PaperLib.Probability.GaussianTail.HittingTimeKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianTail/HittingTimeKernel.lean) · 14 public theorems · 1 definitions · 766 lines

This module defines the Brownian first-passage density kernel $f(b, x) = b (1 - x)^{-1/2} x^{-3/2} \exp\bigl(-\frac{b^2}{2}(\frac{1}{x} - 1)\bigr)$ on $(0, 1)$, proves its positivity, monotonicity on $(0, 1)$ for $b \ge 1$ paired with a counterexample at $b = 1 / 2$, integrability and exact integral $\sqrt{2\pi}$ for $b > 0$, uniform left Riemann sum upper bounds for $b \ge 1$, and Riemann sum convergence to $\sqrt{2\pi}$ for every $b > 0$.

**Main declarations**

- `ProbabilityTheory.hittingTimeKernel`, `ProbabilityTheory.hittingTimeKernel_def`, `ProbabilityTheory.hittingTimeKernel_apply`, `ProbabilityTheory.hittingTimeKernel_zero_left`, `ProbabilityTheory.hittingTimeKernel_zero_right`, `ProbabilityTheory.hittingTimeKernel_one_right`, `ProbabilityTheory.hittingTimeKernel_nonneg`, `ProbabilityTheory.hittingTimeKernel_pos`: definition, `@[simp]` boundary vanishings, nonnegativity on $[0, 1]$, and positivity on $(0, 1)$.
- `ProbabilityTheory.strictMonoOn_hittingTimeKernel`, `ProbabilityTheory.monotoneOn_hittingTimeKernel`, `ProbabilityTheory.not_monotoneOn_hittingTimeKernel_half`: strict monotonicity and monotonicity on $(0, 1)$ for $b \ge 1$, plus threshold sharpness at $b = 1 / 2$.
- `ProbabilityTheory.integrableOn_Ioo_hittingTimeKernel`, `ProbabilityTheory.setIntegral_Ioo_hittingTimeKernel`: Lebesgue integrability on $(0, 1)$ and exact integral $\int_{(0, 1)} f(b, x)\,\mathrm{d}x = \sqrt{2\pi}$ for $b > 0$.
- `ProbabilityTheory.sum_hittingTimeKernel_div_le`, `ProbabilityTheory.tendsto_sum_hittingTimeKernel_div`: uniform left Riemann sum upper bound for $b \ge 1$ and convergence to $\sqrt{2\pi}$ for all $b > 0$.

**Literature-linked results**

- *theorem, close match* — Establishes positivity, monotonicity thresholds, integrability, and Riemann-sum bounds for the Brownian hitting-time density kernel. (14 declarations; Karatzas & Shreve 1998; Gordon 1941)

**Sources**: [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Gordon 1941](https://doi.org/10.1214/aoms/1177731721), *Values of Mills' Ratio of Area to Bounding Ordinate and of the Normal Probability Integral for Large Values of the Argument*


### Univariate Gaussian CDF and Bivariate Interval Mass Log-Concavity

`PaperLib.Probability.GaussianTail.IntervalLogConcavity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianTail/IntervalLogConcavity.lean) · 39 public theorems · 2 definitions · 719 lines

This module establishes strict log-concavity of the standard Gaussian cumulative distribution function $\Phi$ on $\mathbb{R}$ and of the bivariate Gaussian interval probability $(x, y) \mapsto \Phi(x) - \Phi(y)$ on the open upper half-plane $\{p \mid p_2 < p_1\}$ (in both $\mathbb{R} \times \mathbb{R}$ and `EuclideanSpace ℝ (Fin 2)`):

1. **Univariate Gaussian CDF log-concavity**: defines `ProbabilityTheory.logGaussianCDF` as $\log \Phi(x)$, proves the reflection identity `logGaussianCDF x = logGaussianQ (-x)`, computes its first and second derivatives, verifies $-1 < (\log \Phi)''(x) < 0$ everywhere on $\mathbb{R}$, and exports strict concavity of $\log \Phi$ and strict convexity of $-\log \Phi$ and $-\log Q$ (together with strict positivity of their second derivatives).
2. **Bivariate interval Gaussian mass log-concavity**: proves $C^\infty$ regularity and explicit Fréchet derivative and Hessian quadratic-form formulas for $P(x, y) = -\log(\Phi(x) - \Phi(y))$ on $\{p \in \mathbb{R} \times \mathbb{R} \mid p_2 < p_1\}$. Applying Cauchy's Mean Value Theorem to $\phi$ and $\Phi$ on $[y, x]$ yields $z \in (y, x)$ with $\phi(x) - \phi(y) = -z(\Phi(x) - \Phi(y))$, decomposing the Hessian numerator into a positive sum of squares and proving strict positive-definiteness of the Hessian. `Convex.strictConvexOn_of_hessian_pos` then yields strict convexity of $-\log(\Phi(x) - \Phi(y))$ and strict concavity of $\log(\Phi(x) - \Phi(y))$ on both $\mathbb{R} \times \mathbb{R}$ and `EuclideanSpace ℝ (Fin 2)`.
3. **Non-vacuity and sharpness witnesses**: supplies an explicit strict midpoint convexity witness at $(1, -1)$ and $(2, 0)$ together with counterexamples showing failure of convexity when the sign is flipped or when the domain is enlarged to $\{p \mid p_2 \le p_1\}$ or `Set.univ`.

**Main declarations**

- `ProbabilityTheory.logGaussianCDF`, `ProbabilityTheory.logGaussianCDF_def`, `ProbabilityTheory.logGaussianCDF_zero`, `ProbabilityTheory.exp_logGaussianCDF`, `ProbabilityTheory.logGaussianCDF_eq_logGaussianQ_neg`, `ProbabilityTheory.hasDerivAt_logGaussianCDF`, `ProbabilityTheory.deriv_logGaussianCDF`, `ProbabilityTheory.hasDerivAt_deriv_logGaussianCDF`, `ProbabilityTheory.deriv_sq_logGaussianCDF`, `ProbabilityTheory.neg_one_lt_deriv_sq_logGaussianCDF`, `ProbabilityTheory.logGaussianCDF_secondDeriv_neg`, `ProbabilityTheory.strictConcaveOn_logGaussianCDF`, `ProbabilityTheory.strictConvexOn_neg_logGaussianCDF`, `ProbabilityTheory.strictConvexOn_neg_log_cdf_gaussianReal`, `ProbabilityTheory.strictConvexOn_neg_log_gaussianQ`, `ProbabilityTheory.fderiv_fderiv_neg_log_cdf_gaussianReal_pos`, `ProbabilityTheory.fderiv_fderiv_neg_log_gaussianQ_pos`: univariate Gaussian CDF and tail log-concavity, second-derivative bounds, and strict convexity of $-\log \Phi$ and $-\log Q$.
- `ProbabilityTheory.contDiffOn_neg_log_cdf_gaussianReal_sub`, `ProbabilityTheory.hasFDerivAt_neg_log_cdf_gaussianReal_sub`, `ProbabilityTheory.fderiv_neg_log_cdf_gaussianReal_sub_apply`, `ProbabilityTheory.fderiv_fderiv_neg_log_cdf_gaussianReal_sub_apply`, `ProbabilityTheory.fderiv_fderiv_neg_log_cdf_gaussianReal_sub_pos`, `ProbabilityTheory.strictConvexOn_neg_log_cdf_gaussianReal_sub`, `ProbabilityTheory.strictConcaveOn_log_cdf_gaussianReal_sub`, `ProbabilityTheory.strictConcaveOn_log_measureReal_Ioc_gaussianReal`: regularity, Fréchet calculus, strict Hessian positive-definiteness, and strict log-concavity of interval Gaussian mass on $\{p : \mathbb{R} \times \mathbb{R} \mid p_2 < p_1\}$.
- `ProbabilityTheory.contDiffOn_neg_log_cdf_gaussianReal_sub_euclidean`, `ProbabilityTheory.fderiv_fderiv_neg_log_cdf_gaussianReal_sub_euclidean_pos`, `ProbabilityTheory.strictConvexOn_neg_log_cdf_gaussianReal_sub_euclidean`, `ProbabilityTheory.strictConcaveOn_log_cdf_gaussianReal_sub_euclidean`: Euclidean space counterparts on $\{p : \mathrm{EuclideanSpace}\ \mathbb{R}\ (\mathrm{Fin}\ 2) \mid p_1 < p_0\}$.
- `ProbabilityTheory.neg_log_cdf_gaussianReal_sub_midpoint_witness`, `ProbabilityTheory.not_convexOn_log_cdf_gaussianReal_sub`, `ProbabilityTheory.not_convexOn_neg_log_cdf_gaussianReal_sub_le`, `ProbabilityTheory.not_convexOn_neg_log_cdf_gaussianReal_sub_univ`, `ProbabilityTheory.not_convexOn_logGaussianCDF`: non-vacuity and sign/domain sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Proves strict log-concavity of the univariate standard Gaussian CDF and bivariate Gaussian interval mass on the open upper half-plane. (39 declarations; Bagnoli & Bergstrom 2005; Sampford 1953; Borell 1975)

**Sources**: [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Tong 1990](https://doi.org/10.1007/978-1-4613-9655-0), *The Multivariate Normal Distribution*; [Bagnoli & Bergstrom 2005](https://doi.org/10.1007/s00199-004-0514-4), *Log-concave probability and its applications*; [Sampford 1953](https://doi.org/10.1214/aoms/1177729093), *Some Inequalities on Mill's Ratio and Related Functions*; [Borell 1975](https://doi.org/10.1007/bf01425510), *The Brunn-Minkowski inequality in Gauss space*


### Inverse Gaussian Tail Calculus and Heteroscedastic Bayes Threshold Theory

`PaperLib.Probability.GaussianTail.InverseTail` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianTail/InverseTail.lean) · 45 public theorems · 2 definitions · 932 lines

Flags: 1 formalization caveat

This module develops the inverse standard normal upper tail calculus for `ProbabilityTheory.gaussianQ` and `ProbabilityTheory.stdNormalUpperQuantile`, together with equiprobable two-Gaussian Bayes error probability and closed-form heteroscedastic Bayes optimal threshold theory:

1. **Two-sided inversion, symmetry, and measure bridges**: exact left- and right-inversion identities `gaussianQ (stdNormalUpperQuantile y) = y` on `(0, 1)` and `stdNormalUpperQuantile (gaussianQ x) = x` on `ℝ`, equivalence characterization, strict antitonicity on `(0, 1)`, reflection symmetry `stdNormalUpperQuantile (1 - y) = -stdNormalUpperQuantile y`, median value `0` at `1 / 2`, inverse-error-function formula `√2 * erfInv (1 - 2 * y)`, and location–scale Gaussian half-line probability identities.
2. **Quantile derivative, second-order Taylor remainder, and sensitivity minimization**: strict derivative `-√(2π) * exp (stdNormalUpperQuantile y ^ 2 / 2)` on `(0, 1)`, second-order Taylor remainder `=O[𝓝 0] (fun h ↦ h ^ 2)`, and global sensitivity minimization showing that the derivative magnitude is at least `√(2π)` on `(0, 1)` with equality uniquely at `y = 1 / 2`.
3. **Equiprobable two-Gaussian Bayes error and closed-form optimal threshold**: `ProbabilityTheory.twoGaussianErrorProb` and its Gaussian measure representation, derivative `(1 / 2) * (φ₂(t) - φ₁(t))`, quadratic log-likelihood ratio characterization, closed-form `ProbabilityTheory.gaussianBayesThreshold`, equal-density and critical-point properties, unconditional global strict optimality whenever `σ₁ ≠ σ₂` or `μ₁ < μ₂`, second-order excess error bound `=O[𝓝 0] (fun e ↦ e ^ 2)`, homoscedastic reduction to `ProbabilityTheory.gaussianScaleThreshold`, and concrete heteroscedastic, homoscedastic, and sharpness witnesses.

**Main declarations**

- `ProbabilityTheory.gaussianQ_stdNormalUpperQuantile`, `ProbabilityTheory.stdNormalUpperQuantile_gaussianQ`, `ProbabilityTheory.stdNormalUpperQuantile_eq_iff`, `ProbabilityTheory.strictAntiOn_stdNormalUpperQuantile`, `ProbabilityTheory.stdNormalUpperQuantile_le_iff`, `ProbabilityTheory.le_stdNormalUpperQuantile_iff`, `ProbabilityTheory.stdNormalUpperQuantile_lt_iff`, `ProbabilityTheory.lt_stdNormalUpperQuantile_iff`, `ProbabilityTheory.stdNormalUpperQuantile_one_sub`, `ProbabilityTheory.stdNormalUpperQuantile_inv_two`, `ProbabilityTheory.stdNormalUpperQuantile_eq_erfInv`, `ProbabilityTheory.gaussianReal_Iic_eq_gaussianQ`, `ProbabilityTheory.gaussianReal_Ioi_eq_one_sub_gaussianQ`: two-sided upper-tail inversion, order equivalences, reflection symmetry, inverse-error-function formula, and measure bridges.
- `ProbabilityTheory.hasStrictDerivAt_stdNormalUpperQuantile`, `ProbabilityTheory.hasDerivAt_stdNormalUpperQuantile`, `ProbabilityTheory.isBigO_stdNormalUpperQuantile_taylor`, `ProbabilityTheory.sqrt_two_pi_le_abs_deriv_stdNormalUpperQuantile`, `ProbabilityTheory.abs_deriv_stdNormalUpperQuantile_eq_iff`: strict derivative, second-order Taylor remainder, and median sensitivity minimization.
- `ProbabilityTheory.twoGaussianErrorProb`, `ProbabilityTheory.twoGaussianErrorProb_def`, `ProbabilityTheory.twoGaussianErrorProb_eq_measureReal`, `ProbabilityTheory.hasStrictDerivAt_twoGaussianErrorProb`, `ProbabilityTheory.hasDerivAt_twoGaussianErrorProb`, `ProbabilityTheory.continuous_twoGaussianErrorProb`, `ProbabilityTheory.tendsto_twoGaussianErrorProb_atTop`, `ProbabilityTheory.tendsto_twoGaussianErrorProb_atBot`, `ProbabilityTheory.gaussianPDFReal_eq_iff_quadratic`, `ProbabilityTheory.gaussianPDFReal_lt_iff_quadratic`: equiprobable two-Gaussian Bayes error probability, calculus, limits, and quadratic log-likelihood ratio characterization.
- `ProbabilityTheory.gaussianBayesThreshold`, `ProbabilityTheory.gaussianBayesThreshold_def`, `ProbabilityTheory.gaussianBayesThreshold_same_scale`, `ProbabilityTheory.gaussianBayesThreshold_eq_quadratic`, `ProbabilityTheory.gaussianPDFReal_gaussianBayesThreshold_eq`, `ProbabilityTheory.hasDerivAt_twoGaussianErrorProb_gaussianBayesThreshold`, `ProbabilityTheory.twoGaussianErrorProb_gaussianBayesThreshold_lt_half`, `ProbabilityTheory.twoGaussianErrorProb_gaussianBayesThreshold_lt`, `ProbabilityTheory.twoGaussianErrorProb_gaussianBayesThreshold_le`, `ProbabilityTheory.isBigO_twoGaussianErrorProb_sub_opt`: closed-form Bayes optimal threshold, equal-density critical-point identity, global strict optimality, quadratic excess-error bound, and homoscedastic scale-threshold coincidence.
- `ProbabilityTheory.gaussianBayesThreshold_neg_one_one`, `ProbabilityTheory.twoGaussianErrorProb_neg_one_one_zero`, `ProbabilityTheory.twoGaussianErrorProb_neg_one_one_lt`, `ProbabilityTheory.gaussianBayesThreshold_zero_one_three_two`, `ProbabilityTheory.gaussianBayesThreshold_zero_one_three_two_ne_scaleThreshold`, `ProbabilityTheory.twoGaussianErrorProb_zero_one_three_two_lt_scaleThreshold`, `ProbabilityTheory.gaussianBayesThreshold_zero_one_zero_two`, `ProbabilityTheory.twoGaussianErrorProb_zero_one_zero_two_lt_zero`, `ProbabilityTheory.not_twoGaussianErrorProb_gaussianBayesThreshold_lt_of_homoscedastic_gt`: concrete homoscedastic, heteroscedastic, equal-mean, and reversed-mean sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Develops inverse standard normal upper-tail calculus and proves Bayes optimality of the closed-form heteroscedastic Gaussian decision threshold. (45 declarations; Berger 1985; Tong 1990; Gordon 1941)

**Sources**: [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Wainwright 2019](https://doi.org/10.1017/9781108627771), *High-Dimensional Statistics*; [Berger 1985](https://doi.org/10.1007/978-1-4757-4286-2), *Statistical Decision Theory and Bayesian Analysis*; [Tong 1990](https://doi.org/10.1007/978-1-4613-9655-0), *The Multivariate Normal Distribution*; [Gordon 1941](https://doi.org/10.1214/aoms/1177731721), *Values of Mills' Ratio of Area to Bounding Ordinate and of the Normal Probability Integral for Large Values of the Argument*


### Gaussian Lattice Sums, Coverage Ratios, and Isotropic Ball Tails

`PaperLib.Probability.GaussianTail.LatticeCoverage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianTail/LatticeCoverage.lean) · 27 public theorems · 2 definitions · 1,142 lines

This module provides reusable analytic bounds for discrete Gaussian lattice sums and isotropic Gaussian ball complements:

1. **1D unimodal sum-integral comparison**: for a continuous nonnegative function $f \colon \mathbb{R} \to \mathbb{R}$ unimodal at $x_0$ (monotone on $(-\infty, x_0]$ and antitone on $[x_0, \infty)$), lattice spacing $\Delta > 0$, and integer endpoints $a \le b$, the Riemann sum $\Delta \sum_{k=a}^b f(y_0 + k\Delta)$ differs from the interval integral $\int_{y_0 + a\Delta}^{y_0 + b\Delta} f(t)\,\mathrm{d}t$ by at most $\Delta f(x_0)$.
2. **1D Gaussian lattice sums**: for `gaussianLatticeSum1D`, we derive the exact interval integral identity in terms of `gaussianQ`, the two-sided error bound with amplitude $\Delta \sqrt{\beta / (2\pi)}$, the global upper bound, and the padded interior lower bound.
3. **$d$-dimensional Gaussian lattice sums and log-ratio bounds**: for `gaussianLatticeSum` on `EuclideanSpace ℝ (Fin d)`, we prove exact coordinatewise factorization, global upper bounds, padded interior lower bounds, and the sharp logarithmic ratio bound $\log(S(z_1)/S(z_2)) \le 5 d (\sqrt{\beta \Delta^2 / \pi} + e^{-9/2} / (N_p \sqrt{\pi \beta \Delta^2}))$ under $\beta\Delta^2 \le 1$ and $N_p \ge 3 / \sqrt{\beta\Delta^2}$.
4. **Laurent–Massart chi-squared upper tail and isotropic Gaussian ball complement**: via the exact standard-normal squared MGF $\int e^{t x^2}\,\mathrm{d}\mathcal{N}(0, 1) = (1 - 2t)^{-1/2}$ and the elementary logarithmic bound $-\frac{1}{2}\log(1 - 2t) - t \le t^2 / (1 - 2t)$ on $[0, 1/2)$, we prove the Laurent–Massart tail inequality on `Fin d → ℝ` and `EuclideanSpace ℝ (Fin d)`, and deduce the isotropic ball-complement tail bound $\mathbb{P}(\|X\| > \frac{3}{4} r) \le e^{-\beta r^2 / 32}$ whenever $d \le \beta r^2 / 4$.
5. **Non-vacuity witnesses**: explicit $d = 1$ witnesses realizing the lattice coverage ratio and the Laurent–Massart tail bound.

**Main declarations**

- `ProbabilityTheory.sum_mul_le_intervalIntegral_add_of_unimodal`, `ProbabilityTheory.intervalIntegral_le_sum_mul_add_of_unimodal`, `ProbabilityTheory.abs_mul_sum_sub_intervalIntegral_le_of_unimodal`: 1D unimodal sum-integral comparison.
- `ProbabilityTheory.gaussianLatticeSum1D`, `ProbabilityTheory.gaussianLatticeSum1D_def`, `ProbabilityTheory.gaussianLatticeSum1D_nonneg`, `ProbabilityTheory.gaussianLatticeSum1D_pos`, `ProbabilityTheory.intervalIntegral_gaussianDensity1D`, `ProbabilityTheory.abs_mul_gaussianLatticeSum1D_sub_le`, `ProbabilityTheory.mul_gaussianLatticeSum1D_le`, `ProbabilityTheory.le_mul_gaussianLatticeSum1D_of_mem_padded`: 1D Gaussian lattice sum API and error/coverage bounds.
- `ProbabilityTheory.gaussianLatticeSum`, `ProbabilityTheory.gaussianLatticeSum_def`, `ProbabilityTheory.gaussianLatticeSum_eq_prod`, `ProbabilityTheory.gaussianLatticeSum_nonneg`, `ProbabilityTheory.gaussianLatticeSum_pos`, `ProbabilityTheory.pow_mul_gaussianLatticeSum_le`, `ProbabilityTheory.gaussianLatticeSum_le`, `ProbabilityTheory.le_pow_mul_gaussianLatticeSum_of_mem_padded`, `ProbabilityTheory.log_gaussianLatticeSum_div_le`: $d$-dimensional Gaussian lattice sum factorization, upper/lower coverage bounds, and logarithmic ratio bound.
- `ProbabilityTheory.integral_exp_mul_sq_stdGaussianReal`, `ProbabilityTheory.neg_half_mul_log_one_sub_two_mul_sub_le`, `ProbabilityTheory.measureReal_sum_sq_ge_laurent_massart`, `ProbabilityTheory.measureReal_euclideanSpace_norm_sq_ge_laurent_massart`, `ProbabilityTheory.gaussian_compl_ball_ge_le_exp_neg_div_32`, `ProbabilityTheory.gaussian_compl_ball_le_exp_neg_div_32`, `ProbabilityTheory.gaussian_euclideanSpace_compl_ball_le_exp_neg_div_32`: Laurent–Massart chi-squared upper tail and isotropic Gaussian ball-complement bounds.
- `ProbabilityTheory.gaussianLatticeSum_dim_one_witness`, `ProbabilityTheory.laurent_massart_dim_one_witness`: explicit $d = 1$ non-vacuity witnesses.

**Literature-linked results**

- *theorem, close match* — Establishes unimodal sum-integral comparisons, discrete Gaussian lattice coverage bounds, and Laurent-Massart upper tail bounds for isotropic Gaussian balls. (27 declarations; Banaszczyk 1993; Laurent & Massart 2000)

**Sources**: [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Banaszczyk 1993](https://doi.org/10.1007/bf01445125), *New bounds in some transference theorems in the geometry of numbers*; [Laurent & Massart 2000](https://doi.org/10.1214/aos/1015957395), *Adaptive estimation of a quadratic functional by model selection*


### Strict Log-Concavity and Global Quadratic-Exponential Bounds for the Gaussian Tail

`PaperLib.Probability.GaussianTail.LogConcavity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianTail/LogConcavity.lean) · 33 public theorems · 3 definitions · 364 lines

This module develops the logarithmic calculus and strict log-concavity of the standard Gaussian upper tail function `ProbabilityTheory.gaussianQ`, deduces the global Côté–Psaromiligkos–Gross quadratic-exponential lower bound $\frac{1}{2} e^{-1/\pi} e^{-x^2} \le Q(x)$ on $\mathbb{R}$, and proves sharpness of the quadratic exponent via the asymptotic vanishing of $R(x)$ and $e^{x^2/2} Q(x)$ as $x \to +\infty$.

**Main declarations**

- `ProbabilityTheory.logGaussianQ`, `ProbabilityTheory.logGaussianQDeriv`, `ProbabilityTheory.logGaussianQSecondDeriv`: the logarithmic Gaussian tail $\log Q(x)$ and its first two derivatives $(\log Q)'(x) = -\phi(x) / Q(x)$ and $(\log Q)''(x) = (\phi(x) Q(x) x - \phi(x)^2) / Q(x)^2$, with `HasDerivAt`, `deriv`, continuity, and origin evaluation lemmas.
- `ProbabilityTheory.neg_one_lt_logGaussianQSecondDeriv_iff`, `ProbabilityTheory.neg_one_le_logGaussianQSecondDeriv_iff`, `ProbabilityTheory.logGaussianQSecondDeriv_lt_zero_iff`, `ProbabilityTheory.neg_one_lt_logGaussianQSecondDeriv`, `ProbabilityTheory.neg_one_le_logGaussianQSecondDeriv`, `ProbabilityTheory.logGaussianQSecondDeriv_neg`, `ProbabilityTheory.strictConcaveOn_logGaussianQ`: algebraic equivalences with Sampford's and Gordon's inequalities, the global second-derivative enclosure $-1 < (\log Q)''(x) < 0$, and strict concavity of $\log Q$ on $\mathbb{R}$.
- `ProbabilityTheory.half_mul_exp_neg_inv_pi_mul_exp_neg_sq_le_gaussianQ`, `ProbabilityTheory.exists_pos_chernoff_lower_bound`: global quadratic-exponential lower bound $\frac{1}{2} e^{-1/\pi} e^{-x^2} \le Q(x)$ for all $x \in \mathbb{R}$.
- `ProbabilityTheory.tendsto_millsRatio_atTop`, `ProbabilityTheory.exp_mul_gaussianQ_eq_inv_sqrt_two_pi_mul_millsRatio`, `ProbabilityTheory.tendsto_exp_mul_gaussianQ_atTop`, `ProbabilityTheory.not_exists_pos_mul_exp_neg_sq_div_two_le_gaussianQ_of_nonneg`, `ProbabilityTheory.not_exists_pos_mul_exp_neg_sq_div_two_le_gaussianQ`: vanishing of $R(x)$ and $e^{x^2/2} Q(x)$ as $x \to +\infty$, and impossibility of any positive constant-prefactor lower bound $\alpha e^{-x^2/2} \le Q(x)$ on $[0, \infty)$ or $\mathbb{R}$.

**Literature-linked results**

- *theorem, close match* — Proves Sampford's derivative bounds, strict log-concavity of the Gaussian upper tail function, and global quadratic-exponential tail bounds. (33 declarations; Sampford 1953; Bagnoli & Bergstrom 2005; Birnbaum 1942)

**Sources**: [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Sampford 1953](https://doi.org/10.1214/aoms/1177729093), *Some Inequalities on Mill's Ratio and Related Functions*; [Bagnoli & Bergstrom 2005](https://doi.org/10.1007/s00199-004-0514-4), *Log-concave probability and its applications*; [Birnbaum 1942](https://doi.org/10.1214/aoms/1177731611), *An Inequality for Mill's Ratio*


### Multivariate Gaussian Stein Identity, Slepian–Stein Comparison, and Max Anti-Concentration

`PaperLib.Probability.GaussianTail.MaxAntiConcentration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianTail/MaxAntiConcentration.lean) · 17 public theorems · 1 definitions · 1,473 lines

This module develops two self-contained pillars of high-dimensional Gaussian probability:

1. **Multivariate Gaussian integration by parts (Stein's identity) and Slepian–Stein `C²` comparison**: for a centered multivariate Gaussian on `EuclideanSpace ℝ ι` with positive semidefinite covariance `S`, `𝔼[x_i f(x)] = ∑_k S_{ik} 𝔼[∂_k f(x)]` for bounded `C¹` functions with bounded gradient; Gaussian interpolation along `√t • x + √(1 - t) • y` yields `|𝔼_{S₁}[f] - 𝔼_{S₂}[f]| ≤ (1 / 2) Δ M₂`.
2. **Gaussian anti-concentration for maxima**: combining the global Mills-ratio upper bound `φ(z) ≤ (max z 0 + 1) Q(z)` with 1D conditioning and orthogonal-residual independence gives the Chernozhukov–Chetverikov–Kato anti-concentration bounds for shifted unit-variance maxima, unequal-variance signed/absolute maxima, and uniform `sSup`/`HasLaw` forms.

**Main declarations**

- `ProbabilityTheory.integral_eval_mul_eq_sum_cov_integral_fderiv_multivariateGaussian`, `ProbabilityTheory.abs_integral_sub_integral_multivariateGaussian_le`: multivariate Gaussian Stein's identity and Slepian–Stein `C²` comparison inequality.
- `ProbabilityTheory.gaussianPDFReal_le_max_add_one_mul_gaussianQ`, `ProbabilityTheory.measureReal_sup'_add_Ioc_le_of_diag_eq_one`, `ProbabilityTheory.measureReal_abs_sup'_sub_le_multivariateGaussian`, `ProbabilityTheory.measureReal_sup'_Ioc_le_multivariateGaussian`, `ProbabilityTheory.measureReal_sup'_abs_Ioc_le_multivariateGaussian`, `ProbabilityTheory.abs_measureReal_sup'_abs_le_sub_le_multivariateGaussian`: global Mills-ratio upper bound and Chernozhukov–Chetverikov–Kato max anti-concentration inequalities.
- `ProbabilityTheory.gaussianMaxAntiConcConst`, `ProbabilityTheory.gaussianMaxAntiConcConst_def`, `ProbabilityTheory.gaussianMaxAntiConcConst_pos`, `ProbabilityTheory.exists_gaussian_max_abs_antiConcentration`, `ProbabilityTheory.exists_sSup_gaussian_max_abs_antiConcentration`, `ProbabilityTheory.exists_hasLaw_gaussian_max_abs_antiConcentration`, `ProbabilityTheory.exists_hasLaw_sSup_gaussian_max_abs_antiConcentration`: uniform dimension-free anti-concentration bounds in pointwise, `sSup`, and `HasLaw` forms.

**Literature-linked results**

- *theorem, close match* — Proves multivariate Gaussian Stein integration by parts, Slepian-Stein C^2 covariance comparison, and Nazarov-CCK anti-concentration inequalities for Gaussian maxima. (17 declarations; Chernozhukov, Chetverikov & Kato 2013; Stein 1981; Slepian 1962)

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Wainwright 2019](https://doi.org/10.1017/9781108627771), *High-Dimensional Statistics*; [Chernozhukov, Chetverikov & Kato 2013](https://doi.org/10.1214/13-aos1161), *Gaussian approximations and multiplier bootstrap for maxima of sums of high-dimensional random vectors*; [Stein 1981](https://doi.org/10.1214/aos/1176345632), *Estimation of the Mean of a Multivariate Normal Distribution*; [Slepian 1962](https://doi.org/10.1002/j.1538-7305.1962.tb02419.x), *The One-Sided Barrier Problem for Gaussian Noise*


### Smooth-Maximum Kolmogorov Reduction and Gaussian Maximum Comparison Inequality

`PaperLib.Probability.GaussianTail.MaxComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianTail/MaxComparison.lean) · 15 public theorems · 1 definitions · 771 lines

Combines `PaperLib.Probability.GaussianTail.SmoothMax` with `PaperLib.Probability.GaussianTail.MaxAntiConcentration` to prove:

1. **Smooth-maximum Gaussian expectation comparison**: `|𝔼_{S₁}[h_{τ, ψ, x}] - 𝔼_{S₂}[h_{τ, ψ, x}]| ≤ g_* Δ (ψ² + ψ τ)` uniformly in `x : ℝ`.
2. **Smooth-maximum Kolmogorov reduction**: bounds `|P(max_i |Y_i| ≤ x) - P_S(max_i |y_i| ≤ x)|` for any `AEMeasurable` random vector `Y` on `(Ω, P)` via Gaussian anti-concentration at scale `t = ψ⁻¹ + log (2 |ι|) / τ` plus shifted `smoothMaxTest` expectation discrepancies.
3. **Quantitative Gaussian maximum comparison**: balancing `τ = ψ = A^{3/2} / Δ^{1/3}` yields an `O(Δ^{1/6})` Kolmogorov bound uniformly in `x : ℝ`, in explicit, `sSup`, and `HasLaw` forms, together with positive and zero-covariance sharpness witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- `ProbabilityTheory.abs_integral_smoothMaxTest_sub_multivariateGaussian_le`, `ProbabilityTheory.sSup_abs_integral_smoothMaxTest_sub_multivariateGaussian_le`.
- `ProbabilityTheory.abs_kolmogorov_sup'_abs_sub_le_of_smoothMaxTest`, `ProbabilityTheory.abs_kolmogorov_sup'_abs_sub_le_sSup_of_smoothMaxTest`, `ProbabilityTheory.sSup_abs_kolmogorov_sup'_abs_sub_le_of_smoothMaxTest`, `ProbabilityTheory.sSup_abs_kolmogorov_sup'_abs_sub_le_of_hasLaw_smoothMaxTest`.
- `ProbabilityTheory.gaussianMaxComparisonConst`, `ProbabilityTheory.gaussianMaxComparisonConst_def`, `ProbabilityTheory.gaussianMaxComparisonConst_pos`, `ProbabilityTheory.abs_measureReal_sup'_abs_sub_multivariateGaussian_le`, `ProbabilityTheory.exists_gaussian_max_abs_comparison`, `ProbabilityTheory.exists_sSup_gaussian_max_abs_comparison`, `ProbabilityTheory.exists_hasLaw_gaussian_max_abs_comparison`, `ProbabilityTheory.exists_hasLaw_sSup_gaussian_max_abs_comparison`.
- `ProbabilityTheory.fin_two_gaussian_max_comparison_witness`, `ProbabilityTheory.fin_two_zero_cov_max_comparison_fails`.

**Literature-linked results**

- *theorem, close match* — Combines smooth-maximum test-function bounds with Gaussian anti-concentration to establish quantitative Kolmogorov-distance comparison for multivariate Gaussian maxima. (15 declarations; Chernozhukov, Chetverikov & Kato 2013; Slepian 1962; Stein 1981)

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Chernozhukov, Chetverikov & Kato 2013](https://doi.org/10.1214/13-aos1161), *Gaussian approximations and multiplier bootstrap for maxima of sums of high-dimensional random vectors*; [Slepian 1962](https://doi.org/10.1002/j.1538-7305.1962.tb02419.x), *The One-Sided Barrier Problem for Gaussian Noise*; [Stein 1981](https://doi.org/10.1214/aos/1176345632), *Estimation of the Mean of a Multivariate Normal Distribution*


### Sharp Bounds and Perturbation Estimates for Expected Gaussian Maxima

`PaperLib.Probability.GaussianTail.MaxExpectationBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianTail/MaxExpectationBounds.lean) · 24 public theorems · 0 definitions · 1,181 lines

Exact small-sample expectations, product superadditivity, sharp non-asymptotic universal lower and upper bounds for the expected maximum of finitely many independent Gaussian random variables, and quantitative Sudakov--Fernique covariance-perturbation bounds, proved under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.integral_sup'_fin_two_pi_gaussianReal`, `ProbabilityTheory.integral_sup'_fin_three_pi_gaussianReal`, `ProbabilityTheory.integral_sup'_fin_five_pi_gaussianReal_ge`: exact expectations at $k = 2, 3$ and order-statistic lower bound $5 / (3 \sqrt{\pi})$ at $k = 5$.
- `ProbabilityTheory.integral_sup'_pi_gaussianReal_mono_of_embedding`, `ProbabilityTheory.integral_sup'_pi_gaussianReal_congr`, `ProbabilityTheory.integral_sup'_fin_pi_gaussianReal_mono`, `ProbabilityTheory.linear_combination_integral_sup'_pi_gaussianReal_le_prod`, `ProbabilityTheory.add_sq_integral_sup'_pi_gaussianReal_le`, `ProbabilityTheory.mul_sq_integral_sup'_fin_pi_gaussianReal_le_pow`: embedding monotonicity and product superadditivity $\varphi(I)^2 + \varphi(J)^2 \le \varphi(I \times J)^2$.
- `ProbabilityTheory.sharp_lower_integral_sup'_pi_gaussianReal`, `ProbabilityTheory.sharp_lower_integral_sup'_fin_pi_gaussianReal`, `ProbabilityTheory.sharp_lower_integral_sup'_fin_two_eq`, `ProbabilityTheory.integral_sup'_pi_gaussianReal_le_sqrt_two_log`, `ProbabilityTheory.integral_sup'_fin_pi_gaussianReal_le_sqrt_two_log`, `ProbabilityTheory.integrable_sup'_of_hasLaw_gaussianReal`, `ProbabilityTheory.integral_sup'_iIndepFun_gaussianReal_eq`, `ProbabilityTheory.integral_sup'_iIndepFun_gaussianReal_bounds`: sharp universal two-sided bounds $(\sqrt{\pi \log 2})^{-1} \sqrt{\log |I|} \le \varphi(I) \le \sqrt{2 \log |I|}$ and general i.i.d. $\mathcal{N}(\mu, \sigma^2)$ extensions.
- `ProbabilityTheory.sudakov_fernique_pi_gaussianReal_le`, `ProbabilityTheory.integral_sup'_inner_stdGaussian_le_add_sqrt`, `ProbabilityTheory.abs_sub_integral_sup'_inner_stdGaussian_le`, `ProbabilityTheory.abs_sub_integral_sup'_inner_stdGaussian_le_sqrt_two`, `ProbabilityTheory.integral_sup'_iIndepFun_gaussianReal_le_of_add_var_le`, `ProbabilityTheory.abs_sub_integral_sup'_iIndepFun_gaussianReal_le`, `ProbabilityTheory.abs_sub_integral_sup'_iIndepFun_gaussianReal_le_sqrt_two`: Gaussian comparison and $\sqrt{\Delta \log m}$ covariance-perturbation bounds.

**Literature-linked results**

- *theorem, close match* — Establishes exact small-sample values, non-asymptotic universal upper and lower bounds, and covariance-perturbation estimates for expected Gaussian maxima. (24 declarations; Fernique 1975; Talagrand 1994; Gordon 1941)

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Fernique 1975](https://doi.org/10.1007/bfb0080190), *Regularité des trajectoires des fonctions aléatoires gaussiennes*; [Talagrand 1994](https://doi.org/10.1214/aop/1176988847), *Sharper Bounds for Gaussian and Empirical Processes*; [Gordon 1941](https://doi.org/10.1214/aoms/1177731721), *Values of Mills' Ratio of Area to Bounding Ordinate and of the Normal Probability Integral for Large Values of the Argument*


### The Gaussian Tail Function, Mills' Ratio, and Classical Tail Inequalities

`PaperLib.Probability.GaussianTail.MillsRatio` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianTail/MillsRatio.lean) · 69 public theorems · 2 definitions · 919 lines

This module defines the standard Gaussian upper tail function `ProbabilityTheory.gaussianQ` and Mills' ratio `ProbabilityTheory.millsRatio` on top of Mathlib's `ProbabilityTheory.gaussianPDFReal`, `ProbabilityTheory.gaussianReal`, and `ProbabilityTheory.cdf`, together with `TauCeti`'s Gaussian CDF and error-function theories, and establishes their classical analytic properties and sharp two-sided rational-radical-exponential inequalities.

**Main declarations**

- `ProbabilityTheory.gaussianQ`, `ProbabilityTheory.gaussianQ_def`, `ProbabilityTheory.millsRatio`, `ProbabilityTheory.millsRatio_def`, `ProbabilityTheory.millsRatio_eq_exp_mul_integral`: the standard Gaussian upper tail function $Q(x) = (2\pi)^{-1/2} \int_x^\infty e^{-u^2/2}\,du$, Mills' ratio $R(x) = Q(x) / \phi(x)$, and the scaled integral formula $R(x) = e^{x^2/2} \int_x^\infty e^{-u^2/2}\,du$.
- `ProbabilityTheory.gaussianQ_eq_integral_gaussianPDFReal`, `ProbabilityTheory.gaussianQ_eq_cdf_neg`, `ProbabilityTheory.gaussianQ_eq_one_sub_cdf`, `ProbabilityTheory.gaussianQ_eq_measureReal_Ioi`, `ProbabilityTheory.gaussianQ_eq_erfc_div_two`, `ProbabilityTheory.gaussianQ_eq_half_sub_intervalIntegral`, `ProbabilityTheory.gaussianQ_zero`, `ProbabilityTheory.gaussianQ_neg`, `ProbabilityTheory.hasStrictDerivAt_gaussianQ`, `ProbabilityTheory.strictAnti_gaussianQ`, `ProbabilityTheory.tendsto_gaussianQ_atTop`, `ProbabilityTheory.tendsto_gaussianQ_atBot`, `ProbabilityTheory.gaussianPDFReal_zero_one_zero`, `ProbabilityTheory.gaussianPDFReal_zero_div_gaussianQ_zero`, `ProbabilityTheory.millsRatio_zero`, `ProbabilityTheory.hasDerivAt_millsRatio`: representations, reflection symmetry, regularity, derivatives, monotonicity, and limits.
- `ProbabilityTheory.mul_gaussianQ_lt_gaussianPDFReal`, `ProbabilityTheory.mul_millsRatio_lt_one`, `ProbabilityTheory.millsRatio_lt_inv`, `ProbabilityTheory.strictAnti_millsRatio`, `ProbabilityTheory.birnbaum_eq_two_div`, `ProbabilityTheory.birnbaum_lt_millsRatio`, `ProbabilityTheory.two_div_sqrt_add_lt_millsRatio`, `ProbabilityTheory.two_mul_gaussianPDFReal_div_sqrt_add_lt_gaussianQ`, `ProbabilityTheory.div_add_one_lt_millsRatio`, `ProbabilityTheory.tendsto_mul_millsRatio_atTop`, `ProbabilityTheory.sampford_strict_inequality`, `ProbabilityTheory.sampford_inequality`, `ProbabilityTheory.gaussianPDFReal_mul_gaussianQ_mul_sub_sq_lt_zero`: Gordon, Birnbaum, and Sampford polynomial inequalities, strict decrease of Mills' ratio, and asymptotic limit $x R(x) \to 1$.
- `ProbabilityTheory.gaussianQ_zero_eq_mitrinovic_zero`, `ProbabilityTheory.millsRatio_zero_eq_mitrinovic_zero`, `ProbabilityTheory.gaussianQ_le_mitrinovic`, `ProbabilityTheory.millsRatio_le_mitrinovic`, `ProbabilityTheory.gaussianQ_lt_mitrinovic`, `ProbabilityTheory.millsRatio_lt_mitrinovic`, `ProbabilityTheory.not_gaussianQ_le_mitrinovic_neg_one`, `ProbabilityTheory.mitrinovic_lt_gaussianQ_neg_two`, `ProbabilityTheory.not_gaussianQ_le_mitrinovic_neg_two`, `ProbabilityTheory.mitrinovic_lt_millsRatio_neg_two`, `ProbabilityTheory.not_millsRatio_le_mitrinovic_neg_two`: Komatsu–Mitrinović–Borjesson–Sundberg upper bounds on $[0, \infty)$, equality at $0$, strictness on $(0, \infty)$, and negative-axis reversal witnesses for both $Q$ and $R$.
- `ProbabilityTheory.gaussianQ_le_half_mul_exp_neg_sq_div_two`, `ProbabilityTheory.gaussianQ_lt_half_mul_exp_neg_sq_div_two`, `ProbabilityTheory.half_lt_gaussianQ_of_neg`, `ProbabilityTheory.half_mul_exp_neg_sq_div_two_le_half`, `ProbabilityTheory.half_mul_exp_neg_sq_div_two_lt_gaussianQ_of_neg`, `ProbabilityTheory.not_gaussianQ_le_half_mul_exp_neg_sq_div_two_of_neg`: Chernoff upper bound on $[0, \infty)$ with strictness on $(0, \infty)$ and two-link negative-half-line reversal $Q(x) > 1/2 \ge \frac{1}{2} e^{-x^2/2}$ for $x < 0$.

**Literature-linked results**

- *theorem, exact match* — Establishes Gordon's and Birnbaum's inequalities, monotonicity, convexity, and asymptotic expansions for Mills' ratio and the Gaussian upper tail. (69 declarations; Mills 1926; Gordon 1941; Birnbaum 1942; Sampford 1953)

**Sources**: [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Mills 1926](https://doi.org/10.1093/biomet/18.3-4.395), *Table of the Ratio: Area to Bounding Ordinate, for Any Portion of Normal Curve*; [Gordon 1941](https://doi.org/10.1214/aoms/1177731721), *Values of Mills' Ratio of Area to Bounding Ordinate and of the Normal Probability Integral for Large Values of the Argument*; [Birnbaum 1942](https://doi.org/10.1214/aoms/1177731611), *An Inequality for Mill's Ratio*; [Sampford 1953](https://doi.org/10.1214/aoms/1177729093), *Some Inequalities on Mill's Ratio and Related Functions*


### Moment Equivalence for Centered Gaussian Measures and Quantile Tail Lower Bounds

`PaperLib.Probability.GaussianTail.MomentEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianTail/MomentEquivalence.lean) · 7 public theorems · 0 definitions · 578 lines

This module establishes universal moment equivalence for centered Gaussian measures and random vectors in separable Banach spaces, sharp upper bounds on the $L^q$ norms of the standard normal distribution, and logarithmic quantile lower bounds for the standard Gaussian upper tail:

1. **Fernique $L^s$–$L^1$ moment comparison under rotational invariance**: `ProbabilityTheory.lintegral_rpow_norm_le_of_map_rotation_eq_self` deduces from Fernique's exponential integrability estimate that for every $s \ge 1$ there exists a universal constant $C_s > 0$ such that every probability measure $\mu$ on a separable normed space whose product $\mu \otimes \mu$ is invariant under rotation by $-\pi/4$ satisfies $\int^- \|x\|^s \, d\mu(x) \le C_s \left(\int \|x\| \, d\mu(x)\right)^s$.
2. **Centered Gaussian moment equivalence**: `ProbabilityTheory.integral_rpow_norm_le_const_mul_integral_norm`, `ProbabilityTheory.isGaussian_moment_equivalence`, and `ProbabilityTheory.hasGaussianLaw_moment_equivalence` establish two-sided equivalence between $(\mathbb{E}\|X\|^s)^{1/s}$ and $(\mathbb{E}\|X\|^q)^{1/q}$ for all $s, q \ge 1$ with dimension-free constants depending only on $s$ and $q$.
3. **Standard normal $L^q$ norm bound and inverse tail lower bound**: `ProbabilityTheory.rpow_stdGaussianAbsMoment_le` proves $(\mathbb{E}|g|^q)^{1/q} \le 2\sqrt{q}$ for $g \sim \mathcal{N}(0, 1)$ and all $q \ge 1$, while `ProbabilityTheory.gaussianQ_const_mul_sqrt_log_gt` and `ProbabilityTheory.gaussianReal_abs_ge_const_mul_sqrt_log_gt` establish the matching small-tail lower bound $Q\bigl(c_0 \sqrt{\log(1/\delta)}\bigr) > \delta$ for $0 < \delta \le e^{-1}$.

**Main declarations**

- `ProbabilityTheory.lintegral_rpow_norm_le_of_map_rotation_eq_self`: universal $L^s$–$L^1$ norm moment bound for probability measures whose product is invariant under rotation by $-\pi/4$.
- `ProbabilityTheory.integral_rpow_norm_le_const_mul_integral_norm`: dimension-free $L^s$–$L^1$ moment bound for centered Gaussian measures on separable Banach spaces.
- `ProbabilityTheory.isGaussian_moment_equivalence`: dimension-free two-sided $L^s$–$L^q$ moment equivalence for centered Gaussian measures.
- `ProbabilityTheory.hasGaussianLaw_moment_equivalence`: dimension-free two-sided $L^s$–$L^q$ moment equivalence for centered Gaussian random vectors.
- `ProbabilityTheory.rpow_stdGaussianAbsMoment_le`: explicit subgaussian $L^q$ moment growth bound $(\mathbb{E}|g|^q)^{1/q} \le 2\sqrt{q}$ for $q \ge 1$.
- `ProbabilityTheory.gaussianQ_const_mul_sqrt_log_gt`, `ProbabilityTheory.gaussianReal_abs_ge_const_mul_sqrt_log_gt`: logarithmic quantile tail lower bounds for `ProbabilityTheory.gaussianQ` and `ProbabilityTheory.gaussianReal 0 1`.

**Literature-linked results**

- *theorem, close match* — Proves rotational invariance and universal Lp-to-L1 moment equivalence for centered Gaussian measures in separable Banach spaces, together with Gaussian quantile lower bounds. (7 declarations; Fernique 1975; Bogachev 1998; Gordon 1941)

**Sources**: [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Kuo 1975](https://doi.org/10.1007/bfb0082007), *Gaussian Measures in Banach Spaces*; [Fernique 1975](https://doi.org/10.1007/bfb0080190), *Regularité des trajectoires des fonctions aléatoires gaussiennes*; [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Gordon 1941](https://doi.org/10.1214/aoms/1177731721), *Values of Mills' Ratio of Area to Bounding Ordinate and of the Normal Probability Integral for Large Values of the Argument*


### Savage's Multivariate Mills' Ratio

`PaperLib.Probability.GaussianTail.MultivariateMills` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianTail/MultivariateMills.lean) · 44 public theorems · 5 definitions · 1,164 lines

Flags: 1 formalization caveat

This module formalizes Savage's multivariate Mills' ratio theorem (I. R. Savage, *J. Res. Nat. Bur. Standards Sect. B* **66B**, 1962, 93–96) for centered multivariate Gaussian upper orthant probabilities on finite-dimensional Euclidean spaces `EuclideanSpace ℝ ι`.

**Main declarations**

- `ProbabilityTheory.multivariateGaussianQ`, `ProbabilityTheory.multivariateGaussianQ_def`, `ProbabilityTheory.multivariateMillsDrift`, `ProbabilityTheory.multivariateMillsDrift_def`, `ProbabilityTheory.multivariateMillsError`, `ProbabilityTheory.multivariateMillsError_def`: centered multivariate Gaussian upper orthant tail $F(a, V)$, precision drift $\Delta(a, M)$, and Savage's second-order remainder $\mathcal{E}(a, M)$.
- `ProbabilityTheory.HasLaw.measureReal_forall_gt_eq_multivariateGaussianQ`, `ProbabilityTheory.multivariateGaussianQ_pos`, `ProbabilityTheory.multivariateGaussianQ_eq_setIntegral_pdf`, `ProbabilityTheory.multivariateGaussianPDFReal_zero_eq_inv_det`, `ProbabilityTheory.multivariateGaussianPDFReal_zero_add`, `ProbabilityTheory.multivariateGaussianQ_eq_pdf_mul_integral_posOrthant`: probability bounds, strict positivity, precision-determinant density formula, and shifted positive-orthant integral representation.
- `ProbabilityTheory.multivariateGaussianQ_one`, `ProbabilityTheory.multivariateGaussianQ_unique`, `ProbabilityTheory.measurePreserving_submatrix_multivariateGaussian`, `ProbabilityTheory.multivariateGaussianQ_submatrix_embedding`, `ProbabilityTheory.multivariateGaussianQ_submatrix_finset`: identity-covariance product factorization $\prod_i Q(a_i)$, univariate specialization, and principal-submatrix marginalization along coordinate embeddings and finite subsets.
- `ProbabilityTheory.multivariateGaussianQ_div_lt_one`, `ProbabilityTheory.one_sub_multivariateMillsError_lt_div`, `ProbabilityTheory.savage_multivariate_mills_ratio`, `ProbabilityTheory.HasLaw.savage_multivariate_mills_ratio`, `ProbabilityTheory.multivariateGaussianQ_lt_pdf_mul_inv_prod_drift`, `ProbabilityTheory.pdf_mul_inv_prod_drift_mul_one_sub_lt_multivariateGaussianQ`: Savage's strict two-sided multivariate Mills' ratio bounds in normalized-ratio, random-vector, and division-free product forms.
- `ProbabilityTheory.multivariateGaussianQ_div_eq_one_of_isEmpty`, `ProbabilityTheory.not_multivariateGaussianQ_lt_pdf_mul_inv_prod_drift_fin1_neg_one`, `ProbabilityTheory.not_one_sub_multivariateMillsError_lt_div_fin1_neg_one`, `ProbabilityTheory.not_multivariateGaussianQ_div_lt_one_fin2_neg_one`, `ProbabilityTheory.bivariateCorrelatedCov`, `ProbabilityTheory.posDef_bivariateCorrelatedCov`, `ProbabilityTheory.savage_multivariate_mills_ratio_bivariateCorrelatedCov_three`, `ProbabilityTheory.savage_multivariate_mills_ratio_bivariateCorrelatedCov_four`: hypothesis sharpness for $\iota \ne \emptyset$ and $\Delta_i > 0$, together with an explicit non-diagonal correlated bivariate benchmark.

**Literature-linked results**

- *theorem, close match* — Proves Savage's multivariate Mills' ratio upper and lower bounds for nondegenerate centered multivariate Gaussian upper orthants. (44 declarations; Tong 1990; Gordon 1941; Slepian 1962)

**Sources**: [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Adler & Taylor 2007](https://doi.org/10.1007/978-0-387-48116-6), *Random Fields and Geometry*; [Tong 1990](https://doi.org/10.1007/978-1-4613-9655-0), *The Multivariate Normal Distribution*; [Gordon 1941](https://doi.org/10.1214/aoms/1177731721), *Values of Mills' Ratio of Area to Bounding Ordinate and of the Normal Probability Integral for Large Values of the Argument*; [Slepian 1962](https://doi.org/10.1002/j.1538-7305.1962.tb02419.x), *The One-Sided Barrier Problem for Gaussian Noise*


### Curvature, Convex–Concave Structure, and PWL Error Bounds for the Standard Normal CDF

`PaperLib.Probability.GaussianTail.NormalCdfCurvature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianTail/NormalCdfCurvature.lean) · 37 public theorems · 2 definitions · 633 lines

Reusable textbook infrastructure on top of `ProbabilityTheory.cdf (ProbabilityTheory.gaussianReal 0 1)` and `ProbabilityTheory.gaussianPDFReal 0 1`:

1. **First and second derivatives of $\Phi$**: `normalCdfSecondDeriv z = -z * φ(z)` and its derivative `(z ^ 2 - 1) * φ(z)`, together with `HasDerivAt`, `iteratedDeriv 2`, and the global bound `|Φ''(z)| ≤ φ(1) = exp (-1 / 2) / √(2 * π)`.
2. **Convex–concave and curvature monotonicity**: `Φ` is strictly convex on `(-∞, 0]` and strictly concave on `[0, ∞)`; `Φ''` is strictly increasing on `(-∞, -1]`, strictly decreasing on `[-1, 1]`, and strictly increasing on `[1, ∞)`, attaining its global maximum at `-1` and global minimum at `1`.
3. **Second-order Lagrange/Taylor bounds for tangent and secant approximations**: for any `C²` function `f` on `ℝ` with `∀ z ∈ [a, b], |f''(z)| ≤ C`,
- if `f` is convex on `[a, b]`, the secant line `S` satisfies `0 ≤ S(x) - f(x) ≤ C * (b - x) * (x - a) / 2 ≤ C * (b - a) ^ 2 / 8` and the tangent line `T` at either endpoint satisfies `0 ≤ f(x) - T(x) ≤ C * (x - x₀) ^ 2 / 2 ≤ C * (b - a) ^ 2 / 2`;
- if `f` is concave on `[a, b]`, the reversed inequalities hold.
4. **Gaussian tail inversion**: for `0 < τ ≤ 1 / 2`, choosing `R = √(2 * log (1 / (2 * τ)))` gives `1 - Φ(R) ≤ τ` and `Φ(-R) ≤ τ`.

**Main declarations**

- `ProbabilityTheory.normalCdfSecondDeriv`, `ProbabilityTheory.normalCdfSecondDeriv_def`, `ProbabilityTheory.hasDerivAt_gaussianPDFReal_eq_normalCdfSecondDeriv`, `ProbabilityTheory.deriv_cdf_gaussianReal_zero_one`, `ProbabilityTheory.iteratedDeriv_two_cdf_gaussianReal_zero_one`, `ProbabilityTheory.hasDerivAt_normalCdfSecondDeriv`, `ProbabilityTheory.abs_normalCdfSecondDeriv_le`, `ProbabilityTheory.normalCdfCurvatureBound`.
- `ProbabilityTheory.strictMonoOn_normalCdfSecondDeriv_Iic`, `ProbabilityTheory.strictAntiOn_normalCdfSecondDeriv_Icc`, `ProbabilityTheory.strictMonoOn_normalCdfSecondDeriv_Ici`, `ProbabilityTheory.strictConvexOn_cdf_gaussianReal_zero_one`, `ProbabilityTheory.strictConcaveOn_cdf_gaussianReal_zero_one`, `ProbabilityTheory.convexOn_cdf_gaussianReal_zero_one`, `ProbabilityTheory.concaveOn_cdf_gaussianReal_zero_one`.
- `ProbabilityTheory.secant_sub_le_of_convexOn`, `ProbabilityTheory.sub_tangent_le_of_convexOn`, `ProbabilityTheory.tangent_sub_le_of_concaveOn`, `ProbabilityTheory.sub_secant_le_of_concaveOn`.
- `ProbabilityTheory.one_sub_cdf_le_of_sqrt_two_log`, `ProbabilityTheory.cdf_neg_le_of_sqrt_two_log`.

**Literature-linked results**

- *theorem, close match* — Establishes convex-concave regime splitting, global second-derivative envelopes, and piecewise-linear interpolation error bounds for the standard normal CDF. (37 declarations; Tong 1990; Mills 1926; Gordon 1941)

**Sources**: [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Tong 1990](https://doi.org/10.1007/978-1-4613-9655-0), *The Multivariate Normal Distribution*; [Mills 1926](https://doi.org/10.1093/biomet/18.3-4.395), *Table of the Ratio: Area to Bounding Ordinate, for Any Portion of Normal Curve*; [Gordon 1941](https://doi.org/10.1214/aoms/1177731721), *Values of Mills' Ratio of Area to Bounding Ordinate and of the Normal Probability Integral for Large Values of the Argument*


### Slepian's Inequality and Harper's Normal Comparison Result

`PaperLib.Probability.GaussianTail.NormalComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianTail/NormalComparison.lean) · 13 public theorems · 1 definitions · 1,193 lines

This module proves Slepian's comparison inequality for centered multivariate Gaussian lower orthants, establishes the one-dimensional Gaussian mixture representation for equicorrelated Gaussian lower orthants, and deduces Harper's quantitative normal comparison upper bound for the maximum of weakly correlated standard normal random variables.

**Main declarations**

- `ProbabilityTheory.integral_quinticProduct_multivariateGaussian_le_of_cov_le`: smooth Gaussian covariance monotonicity for `ProbabilityTheory.quinticProduct` along the square-root interpolation `Y(u) = √(1 - u) * S₁^{1/2} G₁ + √u * S₂^{1/2} G₂`.
- `ProbabilityTheory.probReal_forall_le_multivariateGaussian_le`, `ProbabilityTheory.probReal_forall_le_multivariateGaussian_le_of_fintype`, `ProbabilityTheory.probReal_forall_le_hasLaw_multivariateGaussian_le`, `ProbabilityTheory.probReal_forall_le_hasLaw_multivariateGaussian_le_of_fintype`: **Slepian's inequality for lower orthants** on `Fin n` and general finite index types `ι`.
- `ProbabilityTheory.equicorrMatrix`, `ProbabilityTheory.equicorrMatrix_def`, `ProbabilityTheory.equicorrMatrix_apply`, `ProbabilityTheory.posSemidef_equicorrMatrix`, `ProbabilityTheory.probReal_forall_le_equicorrMatrix_eq`: the `n × n` equicorrelated matrix `(1 - ε) • I + ε • J`, its positive semidefiniteness for `0 ≤ ε ≤ 1`, and the Gaussian mixture identity for lower-orthant probabilities.
- `ProbabilityTheory.harper_normal_comparison_multivariateGaussian`, `ProbabilityTheory.harper_normal_comparison`, `ProbabilityTheory.harper_normal_comparison_of_fintype`: **Harper's Normal Comparison Result**: for `2 ≤ n`, `0 < ε`, `100 * ε ≤ δ`, `δ ≤ 1 / 100`, and a centered multivariate Gaussian vector `X` with unit diagonal and off-diagonal covariances at most `ε`, `P(∀ i, X i ≤ √((2 - δ) * log n)) ≤ exp (-(1 / 12) * n ^ (δ / 20) / √(log n)) + n ^ (-(δ ^ 2 / (50 * ε)))`.
- `ProbabilityTheory.harper_normal_comparison_fin_two_witness`: concrete non-vacuity witness on `Fin 2` verifying joint satisfiability of all hypotheses.

**Literature-linked results**

- *theorem, close match* — Proves Slepian's lower-orthant Gaussian comparison inequality, the one-factor mixture identity for equicorrelated Gaussians, and Harper's normal comparison bound. (13 declarations; Slepian 1962; Tong 1990)

**Sources**: [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Adler & Taylor 2007](https://doi.org/10.1007/978-0-387-48116-6), *Random Fields and Geometry*; [Slepian 1962](https://doi.org/10.1002/j.1538-7305.1962.tb02419.x), *The One-Sided Barrier Problem for Gaussian Noise*; [Tong 1990](https://doi.org/10.1007/978-1-4613-9655-0), *The Multivariate Normal Distribution*


### Normal Tail Standardization, Two-Sided Mills–Feller Bounds, and Finite-Sum Convolution

`PaperLib.Probability.GaussianTail.NormalTailBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianTail/NormalTailBounds.lean) · 24 public theorems · 0 definitions · 379 lines

This module connects the standard Gaussian upper tail function `ProbabilityTheory.gaussianQ` and Mills' ratio `ProbabilityTheory.millsRatio` to general univariate Gaussian measures `ProbabilityTheory.gaussianReal μ v`, establishes non-asymptotic cubic lower tail bounds (paired with Gordon's upper tail bound from `PaperLib.Probability.GaussianTail.BallTail`) together with boundary sharpness witnesses, and proves stability of `gaussianReal` under finite sums of independent coordinates on general probability spaces and product spaces.

**Main declarations**

- `ProbabilityTheory.inv_sub_inv_cube_lt_millsRatio`, `ProbabilityTheory.inv_sub_inv_cube_mul_gaussianPDFReal_lt_gaussianQ`: standard-scale Feller–Laplace cubic lower bounds $x^{-1} - x^{-3} < R(x)$ and $(x^{-1} - x^{-3})\,\phi(x) < Q(x)$ for $x > 0$.
- `ProbabilityTheory.gaussianReal_real_Ioi_eq_gaussianQ`, `ProbabilityTheory.gaussianReal_real_Ici_eq_gaussianQ`, `ProbabilityTheory.gaussianReal_real_Iio_eq_gaussianQ`, `ProbabilityTheory.gaussianReal_real_Iic_eq_gaussianQ`, `ProbabilityTheory.gaussianReal_two_sided_tail_eq_two_mul_gaussianQ`: affine standardization of open, closed, and symmetric two-sided tails of `gaussianReal μ v` (`0 < v`) in terms of `gaussianQ (c / √v)`.
- `ProbabilityTheory.gaussianReal_upper_tail_lt`, `ProbabilityTheory.gaussianReal_upper_tail_le`, `ProbabilityTheory.gaussianReal_upper_tail_gt`, `ProbabilityTheory.gaussianReal_upper_tail_ge`, `ProbabilityTheory.gaussianReal_lower_tail_lt`, `ProbabilityTheory.gaussianReal_lower_tail_le`, `ProbabilityTheory.gaussianReal_lower_tail_gt`, `ProbabilityTheory.gaussianReal_lower_tail_ge`, `ProbabilityTheory.gaussianReal_two_sided_tail_le`, `ProbabilityTheory.gaussianReal_upper_tail_le_half_exp`: explicit non-asymptotic exponential upper and lower tail bounds for `gaussianReal μ v` (`0 < v`, `0 < c`), plus the Chernoff bound valid down to `c = 0`.
- `ProbabilityTheory.not_gaussianReal_real_Ioi_eq_gaussianQ_zero_var`, `ProbabilityTheory.not_gaussianReal_upper_tail_le_of_neg`: sharpness witnesses showing that the hypotheses `0 < v` and `0 < c` are indispensable.
- `ProbabilityTheory.gaussianReal_sum_of_iIndepFun`, `ProbabilityTheory.hasLaw_sum_gaussianReal_of_iIndepFun`, `ProbabilityTheory.gaussianReal_conv_pi`, `ProbabilityTheory.gaussianReal_conv_pi_univ`, `ProbabilityTheory.gaussianReal_conv_infinitePi`: finite-sum Gaussian convolution under mutual independence, finite product measures `Measure.pi`, and arbitrary product measures `Measure.infinitePi`.

**Literature-linked results**

- *theorem, close match* — Connects general univariate Gaussian tails to standard normal Q-bounds, establishes cubic Mills-Feller lower bounds, and proves finite-sum Gaussian convolution identities. (23 declarations; Gordon 1941; Birnbaum 1942; Tong 1990)

**Sources**: [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Gordon 1941](https://doi.org/10.1214/aoms/1177731721), *Values of Mills' Ratio of Area to Bounding Ordinate and of the Normal Probability Integral for Large Values of the Argument*; [Birnbaum 1942](https://doi.org/10.1214/aoms/1177731611), *An Inequality for Mill's Ratio*; [Tong 1990](https://doi.org/10.1007/978-1-4613-9655-0), *The Multivariate Normal Distribution*


### Gaussian Quantile Tail Bounds, Asymptotics, and Rational Approximations

`PaperLib.Probability.GaussianTail.QuantileBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianTail/QuantileBounds.lean) · 18 public theorems · 1 definitions · 490 lines

This module develops explicit nonasymptotic bounds, endpoint asymptotics, and rational-approximation envelopes for the standard Gaussian quantile function `(gaussianReal 0 1).quantile` on $(0, 1)$.

**Main declarations**

- `ProbabilityTheory.hasDerivAt_quantile_gaussianReal_zero_one_exp`, `ProbabilityTheory.deriv_quantile_gaussianReal_zero_one`, `ProbabilityTheory.deriv_quantile_gaussianReal_zero_one_eq_inv_gaussianPDFReal`: pointwise derivative of `(gaussianReal 0 1).quantile` on $(0, 1)$.
- `ProbabilityTheory.quantile_gaussianReal_zero_one_nonneg`, `ProbabilityTheory.quantile_gaussianReal_zero_one_le_sqrt_neg_two_log`, `ProbabilityTheory.abs_quantile_gaussianReal_zero_one_le_sqrt_neg_two_log`, `ProbabilityTheory.deriv_quantile_gaussianReal_zero_one_le`, `ProbabilityTheory.deriv_quantile_gaussianReal_zero_one_le_inv_min`: nonnegativity, logarithmic quantile bounds, and inverse-tail derivative bounds.
- `ProbabilityTheory.tendsto_sqrt_neg_two_log_gaussianQ_sub_atTop`, `ProbabilityTheory.tendsto_quantile_gaussianReal_zero_one_add_sqrt_neg_two_log`, `ProbabilityTheory.tendsto_quantile_gaussianReal_zero_one_sub_sqrt_neg_two_log_one_sub`: asymptotic quantile expansions at $0^+$ and $1^-$.
- `ProbabilityTheory.abramowitzRational`, `ProbabilityTheory.abramowitz_tau_pol_nonneg`, `ProbabilityTheory.abramowitz_tau_pol_le`, `ProbabilityTheory.abs_abramowitz_tau_pol_le`, `ProbabilityTheory.neg_inv_million_le_abramowitz_tau_pol`, `ProbabilityTheory.exists_sqrt_log_four_lt_abramowitz_tau_pol_neg`: Abramowitz–Stegun rational approximation inequalities and minimax overshoot witness.

**Literature-linked results**

- *theorem, close match* — Proves inverse-function derivatives, non-asymptotic Chernoff upper and lower quantile bounds, and endpoint asymptotics for the standard normal quantile. (18 declarations; Gordon 1941; Birnbaum 1942; Sampford 1953)

**Sources**: [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Gordon 1941](https://doi.org/10.1214/aoms/1177731721), *Values of Mills' Ratio of Area to Bounding Ordinate and of the Normal Probability Integral for Large Values of the Argument*; [Birnbaum 1942](https://doi.org/10.1214/aoms/1177731611), *An Inequality for Mill's Ratio*; [Sampford 1953](https://doi.org/10.1214/aoms/1177729093), *Some Inequalities on Mill's Ratio and Related Functions*


### Smooth Maximum, Smooth Absolute Maximum, and $C^3$ Indicator Approximations

`PaperLib.Probability.GaussianTail.SmoothMax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianTail/SmoothMax.lean) · 53 public theorems · 15 definitions · 1,487 lines

Constructs the Chernozhukov–Chetverikov–Kato (2013, Lemma A.2) and Zhang–Cheng (2018) smooth maximum $F_\tau$, smooth absolute maximum $G_\tau$, quartic $C^3$ bump $g_0$, smooth indicator $g_{\psi, z}$, and smooth maximum test function $h_{\tau, \psi, z}$, with two-sided sandwich bounds, $C^3$ regularity on `EuclideanSpace ℝ ι`, sharp $\ell^1$ bounds on 1st–3rd coordinate partial derivatives, global operator-norm bounds on 1st and 2nd Fréchet derivatives, an $\ell^\infty$-Lipschitz bound, a third-order Taylor remainder bound, and a `Fin 2` witness.

**Main declarations**

- `ProbabilityTheory.smoothMax`, `ProbabilityTheory.smoothAbsMax`, `ProbabilityTheory.smoothAbsMax_eq_smoothMax_sumElim`, `ProbabilityTheory.smoothMaxBump`, `ProbabilityTheory.smoothMaxBumpDerivBound`, `ProbabilityTheory.smoothIndicator`, `ProbabilityTheory.smoothMaxTest`: definitions and doubled-vector reduction.
- `ProbabilityTheory.sup'_le_smoothMax`, `ProbabilityTheory.smoothMax_sub_log_div_le_sup'`, `ProbabilityTheory.sup'_abs_le_smoothAbsMax`, `ProbabilityTheory.smoothAbsMax_sub_log_div_le_sup'_abs`, `ProbabilityTheory.smoothIndicator_eq_one_of_le`, `ProbabilityTheory.smoothIndicator_eq_zero_of_ge`, `ProbabilityTheory.smoothIndicator_mem_Icc`, `ProbabilityTheory.antitone_smoothIndicator`, `ProbabilityTheory.smoothMaxTest_eq_one_of_sup'_le`, `ProbabilityTheory.smoothMaxTest_eq_zero_of_le_sup'`, `ProbabilityTheory.smoothMaxTest_mem_Icc`: sandwich inequalities and monotonicity.
- `ProbabilityTheory.contDiff_smoothMaxBump`, `ProbabilityTheory.contDiff_smoothIndicator`, `ProbabilityTheory.abs_deriv_add_deriv2_add_deriv3_smoothMaxBump_le`, `ProbabilityTheory.contDiff_smoothMax_euclidean`, `ProbabilityTheory.contDiff_smoothAbsMax_euclidean`, `ProbabilityTheory.contDiff_smoothMaxTest_euclidean`: global $C^3$ regularity and bounds.
- `ProbabilityTheory.fderiv_smoothMax_single_nonneg`, `ProbabilityTheory.sum_fderiv_smoothMax_single`, `ProbabilityTheory.sum_abs_partial₂_smoothMax_le`, `ProbabilityTheory.sum_abs_partial₃_smoothMax_le`, `ProbabilityTheory.sum_abs_fderiv_smoothAbsMax_single_le`, `ProbabilityTheory.sum_abs_partial₂_smoothAbsMax_le`, `ProbabilityTheory.sum_abs_partial₃_smoothAbsMax_le`, `ProbabilityTheory.sum_abs_fderiv_smoothMaxTest_single_le`, `ProbabilityTheory.sum_abs_partial₂_smoothMaxTest_le`, `ProbabilityTheory.sum_abs_partial₃_smoothMaxTest_le`, `ProbabilityTheory.norm_fderiv_smoothMaxTest_le`, `ProbabilityTheory.norm_fderiv_fderiv_smoothMaxTest_le`: coordinate partial-derivative $\ell^1$ and global Fréchet derivative operator-norm bounds.
- `ProbabilityTheory.abs_smoothMaxTest_sub_le`, `ProbabilityTheory.abs_smoothMaxTest_taylor2_remainder_le`, `ProbabilityTheory.smoothMax_fin_two_witness`: Lipschitz, Taylor remainder, and `Fin 2` witness.

**Literature-linked results**

- *theorem, close match* — Establishes uniform approximation bounds and first-, second-, and third-order partial-derivative envelopes for log-sum-exp smooth maxima and smooth indicator compositions. (53 declarations; Chernozhukov, Chetverikov & Kato 2013; Stein 1981)

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Wainwright 2019](https://doi.org/10.1017/9781108627771), *High-Dimensional Statistics*; [Chernozhukov, Chetverikov & Kato 2013](https://doi.org/10.1214/13-aos1161), *Gaussian approximations and multiplier bootstrap for maxima of sums of high-dimensional random vectors*; [Stein 1981](https://doi.org/10.1214/aos/1176345632), *Estimation of the Mean of a Multivariate Normal Distribution*


### Expected Squared Gaussian Maxima and Shifted Gaussian Sequence Measures

`PaperLib.Probability.GaussianTail.SquareMax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianTail/SquareMax.lean) · 43 public theorems · 4 definitions · 1,239 lines

Flags: 1 formalization caveat

This module develops non-asymptotic maximal inequalities for squared Gaussian random variables and sets up the measurable extended $\ell^2$ inner product and infinite shifted Gaussian sequence measures for statistical and high-dimensional sequence models:

1. **Expected maximum of squared Gaussian random variables** (no independence assumed): `integrable_sup'_sq_of_hasLaw_gaussianReal`, `integral_sup'_sq_le_of_hasLaw_gaussianReal`, and `Fin k` (`[NeZero k]`) specializations showing $$\mathbb{E}\Bigl[\max_{j \in s} \varepsilon_j^2\Bigr] \le 2 v \log(e |s|)$$ whenever each $\varepsilon_j$ has law $\mathcal{N}(0, v)$ via layer-cake integration, a union bound, and `ProbabilityTheory.gaussianQ_le_half_mul_exp_neg_sq_div_two`.
2. **Measurable extended $\ell^2$ inner product**: `ProbabilityTheory.seqInner` defined as $\lim_{s \to \infty} \sum_{t = 0}^s u_t v_t$ when convergent and $0$ otherwise, with joint measurability `measurable_seqInner` and agreement `seqInner_eq_inner_of_memℓp` with `⟪u, v⟫_ℝ` on `lp (fun _ : ℕ ↦ ℝ) 2`.
3. **Infinite shifted Gaussian sequence measures and product maximal inequalities**: `ProbabilityTheory.shiftedGaussianSeq`, martingale almost-sure convergence `ae_tendsto_sum_shiftedGaussianSeq` via `MeasureTheory.Martingale` and `MeasureTheory.Submartingale.exists_ae_tendsto_of_bdd`, exact Gaussian projection law `hasLaw_seqInner_shiftedGaussianSeq`, convolution/semigroup identities `lintegral_shiftedGaussianSeq_add` and `integral_shiftedGaussianSeq_add`, and the `Fin k` product measure `ProbabilityTheory.shiftedGaussianSeqProd` with linear and squared maximal inequalities plus nontrivial $k = 1, 2$ witnesses.

**Main declarations**

- `ProbabilityTheory.integrable_sup'_sq_of_hasLaw_gaussianReal`, `ProbabilityTheory.integral_sup'_sq_le_of_hasLaw_gaussianReal`, `ProbabilityTheory.integrable_sup'_sq_fin_of_hasLaw_gaussianReal`, `ProbabilityTheory.integral_sup'_sq_fin_le_of_hasLaw_gaussianReal`: expected squared Gaussian maximal bounds without independence.
- `ProbabilityTheory.seqInner`, `ProbabilityTheory.seqInner_def`, `ProbabilityTheory.measurable_seqInner`, `ProbabilityTheory.seqInner_eq_inner_of_memℓp`: measurable extended $\ell^2$ inner product on `ℕ → ℝ`.
- `ProbabilityTheory.shiftedGaussianSeq`, `ProbabilityTheory.shiftedGaussianSeq_def`, `ProbabilityTheory.isProbabilityMeasure_shiftedGaussianSeq`, `ProbabilityTheory.ae_tendsto_sum_shiftedGaussianSeq`, `ProbabilityTheory.hasLaw_seqInner_shiftedGaussianSeq`, `ProbabilityTheory.lintegral_shiftedGaussianSeq_add`, `ProbabilityTheory.integral_shiftedGaussianSeq_add`: infinite shifted Gaussian sequence measures, martingale series convergence, linear functional law, and additive semigroup/convolution laws.
- `ProbabilityTheory.shiftedGaussianSeqProd`, `ProbabilityTheory.shiftedGaussianSeqProd_def`, `ProbabilityTheory.isProbabilityMeasure_shiftedGaussianSeqProd`, `ProbabilityTheory.integral_sup'_seqInner_sub_le_shiftedGaussianSeqProd`, `ProbabilityTheory.integral_sup'_seqInner_sub_sq_le_shiftedGaussianSeqProd`: finite product of shifted Gaussian sequence measures, maximal inequalities, and $k = 1, 2$ witnesses.

**Literature-linked results**

- *theorem, close match* — Proves non-asymptotic expectation bounds for maxima of squared Gaussian variables together with measurability and product-law properties of shifted Gaussian sequence models. (45 declarations; Boucheron, Lugosi & Massart 2013; Kakutani 1948; Gordon 1941)

**Sources**: [Giné & Nickl 2015](https://doi.org/10.1017/cbo9781107337862), *Mathematical Foundations of Infinite-Dimensional Statistical Models*; [Tsybakov 2008](https://doi.org/10.1007/b13794), *Introduction to Nonparametric Estimation*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Kakutani 1948](https://doi.org/10.2307/1969123), *On Equivalence of Infinite Product Measures*; [Gordon 1941](https://doi.org/10.1214/aoms/1177731721), *Values of Mills' Ratio of Area to Bounding Ordinate and of the Normal Probability Integral for Large Values of the Argument*


### Sudakov–Fernique Gaussian Comparison Inequality

`PaperLib.Probability.GaussianTail.SudakovFernique` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianTail/SudakovFernique.lean) · 5 public theorems · 0 definitions · 454 lines

This module formalizes the shifted Sudakov–Fernique comparison inequality from standard Lean axioms, first for finite-dimensional centered Gaussian vectors and then for almost-surely continuous centered Gaussian processes on compact second-countable spaces, together with exact equality under matching increment variances and a strict-inequality witness on `Bool`.

**Main declarations**

- `ProbabilityTheory.integral_iSup_add_le_of_hasGaussianLaw`: finite-dimensional shifted Sudakov–Fernique comparison inequality.
- `ProbabilityTheory.integral_iSup_add_le`, `ProbabilityTheory.integral_iSup_le`: shifted and unshifted Sudakov–Fernique comparison inequalities for almost-surely continuous centered Gaussian processes on compact second-countable nonempty spaces.
- `ProbabilityTheory.integral_iSup_eq_of_sub_sq_eq`, `ProbabilityTheory.exists_sudakov_fernique_strict_witness`: exact equality under matching increment variances and strict-inequality witness on `Bool`.

**Literature-linked results**

- *theorem, exact match* — Proves the Sudakov-Fernique comparison inequality for expected suprema of finite-dimensional Gaussian vectors and almost-surely continuous centered Gaussian processes. (5 declarations; Fernique 1975; Vitale 2000; Guerra 2003)

**Sources**: [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Adler & Taylor 2007](https://doi.org/10.1007/978-0-387-48116-6), *Random Fields and Geometry*; [Fernique 1975](https://doi.org/10.1007/bfb0080190), *Regularité des trajectoires des fonctions aléatoires gaussiennes*; [Vitale 2000](https://doi.org/10.1090/s0002-9939-00-05367-3), *Some comparisons for Gaussian processes*; [Guerra 2003](https://doi.org/10.1007/s00220-002-0773-5), *Broken Replica Symmetry Bounds in the Mean Field Spin Glass Model*


### Gaussian Maxima and Finite Sudakov Minoration

`PaperLib.Probability.GaussianTail.SudakovMinoration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianTail/SudakovMinoration.lean) · 31 public theorems · 2 definitions · 551 lines

Explicit lower bounds on the expected maximum of finitely many i.i.d. standard Gaussian random variables and the finite Sudakov minoration inequality (with metric-entropy / packing-cardinality corollaries, `Finset` subset forms, and `EuclideanSpace` inner-product forms).

**Main declarations**

- Explicit constants `sudakovMaxConst` and `sudakovConst` with positivity and rational bounds.
- Decoupled Markov lower bounds and `√(log |I|)` lower bound for i.i.d. standard Gaussian maxima (`integral_sup'_pi_gaussianReal_ge`, `integral_sup'_fin_pi_gaussianReal_ge`).
- Finite Sudakov minoration and metric-entropy / packing-cardinality bounds on `ι → ℝ`, `Finset (ι → ℝ)`, and `EuclideanSpace ℝ ι` under `stdGaussian`.
- Nontrivial positive (`1 : Matrix (Fin 2) (Fin 2) ℝ`) and negative/sharpness (`0`) witnesses.

**Literature-linked results**

- *theorem, close match* — Proves explicit lower bounds on expected i.i.d. Gaussian maxima and the finite Sudakov minoration inequality in general metric and Euclidean inner-product settings. (31 declarations; Fernique 1975; Dudley 1967; Vershynin 2018)

**Sources**: [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Talagrand 2014](https://doi.org/10.1007/978-3-642-54075-2), *Upper and Lower Bounds for Stochastic Processes*; [Fernique 1975](https://doi.org/10.1007/bfb0080190), *Regularité des trajectoires des fonctions aléatoires gaussiennes*; [Dudley 1967](https://doi.org/10.1016/0022-1236(67)90017-1), *The sizes of compact subsets of Hilbert space and continuity of Gaussian processes*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*


### Szarek–Werner Upper Bounds, Inverse Mills Monotonicity, and Gaussian Quantile Bridges

`PaperLib.Probability.GaussianTail.SzarekWerner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianTail/SzarekWerner.lean) · 13 public theorems · 0 definitions · 298 lines

This module extends `PaperLib.Probability.GaussianTail.MillsRatio` with three sharp analytic components on top of `ProbabilityTheory.gaussianQ`, `ProbabilityTheory.millsRatio`, and `TauCeti`'s standard Gaussian quantile formula:

1. **Szarek–Werner upper bound**: $R(x) < 4 / (3x + \sqrt{x^2 + 8})$ and $Q(x) < 4\phi(x) / (3x + \sqrt{x^2 + 8})$ for all $x > -1$, together with a domain-sharpness counterexample at $x = -2 < -1$.
2. **Inverse Mills ratio monotonicity**: global strict increase of $x \mapsto x R(x)$ on $\mathbb{R}$ and strict decrease of $x \mapsto \phi(x) / (x Q(x))$ on $(0, \infty)$.
3. **Standard Gaussian quantile bridges**: value at $1 / 2$, reflection antisymmetry $z(1 - u) = -z(u)$, upper-tail evaluations $Q(-z(u)) = u$ and $Q(z(u)) = 1 - u$, and strict negativity of $z(u)$ on $(0, 1 / 2)$.

**Main declarations**

- `ProbabilityTheory.millsRatio_lt_szarekWerner`, `ProbabilityTheory.millsRatio_le_szarekWerner`, `ProbabilityTheory.gaussianQ_lt_szarekWerner`, `ProbabilityTheory.gaussianQ_le_szarekWerner`, `ProbabilityTheory.not_millsRatio_le_szarekWerner_neg_two`, `ProbabilityTheory.not_gaussianQ_le_szarekWerner_neg_two`: Szarek–Werner upper bounds on $(-1, \infty)$ and negative-axis counterexample at $x = -2$.
- `ProbabilityTheory.strictMono_mul_millsRatio`, `ProbabilityTheory.strictAntiOn_gaussianPDFReal_div_mul_gaussianQ`: strict increase of $x \mapsto x R(x)$ on $\mathbb{R}$ and strict decrease of $\phi(x) / (x Q(x))$ on $(0, \infty)$.
- `ProbabilityTheory.quantile_gaussianReal_zero_one_half`, `ProbabilityTheory.quantile_gaussianReal_zero_one_one_sub`, `ProbabilityTheory.gaussianQ_neg_quantile_gaussianReal`, `ProbabilityTheory.gaussianQ_quantile_gaussianReal`, `ProbabilityTheory.quantile_gaussianReal_zero_one_lt_zero`: standard Gaussian quantile symmetry, tail bridges, and sign on $(0, 1 / 2)$.

**Literature-linked results**

- *theorem, exact match* — Proves the Szarek-Werner rational upper bound for Mills' ratio and the Gaussian upper tail down to x > -1, with counterexamples at x = -2 and inverse-Mills monotonicity. (13 declarations; Szarek & Werner 1999; Birnbaum 1942; Sampford 1953)

**Sources**: [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Szarek & Werner 1999](https://doi.org/10.1006/jmva.1998.1784), *A Nonsymmetric Correlation Inequality for Gaussian Measure*; [Birnbaum 1942](https://doi.org/10.1214/aoms/1177731611), *An Inequality for Mill's Ratio*; [Sampford 1953](https://doi.org/10.1214/aoms/1177729093), *Some Inequalities on Mill's Ratio and Related Functions*


### Alternating Exponential and Gaussian Integral Taylor Enclosures

`PaperLib.Probability.GaussianTail.TaylorBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianTail/TaylorBounds.lean) · 34 public theorems · 2 definitions · 444 lines

This module develops the alternating Maclaurin partial sums of $e^{-t}$ (`Real.expNegTaylorPoly`), their termwise Gaussian integral antiderivatives (`Real.gaussianTailTaylorPoly`) for $\int_0^x e^{-u^2 / 2}\,\mathrm{d}u$, strict and non-strict even/odd Taylor enclosures on $[0, \infty)$ with negative-axis reversal witnesses, and certified ten-digit rational enclosures for the standard normal normalization constants $\sqrt{2\pi}$, $(\sqrt{2\pi})^{-1}$, and $\sqrt{2 / \pi}$.

**Main declarations**

- `Real.expNegTaylorPoly`: alternating Maclaurin partial sum $\sum_{k=0}^{n-1} (-t)^k / k!$ of $e^{-t}$.
- `Real.hasDerivAt_expNegTaylorPoly`, `Real.deriv_expNegTaylorPoly`: derivative recurrence $\frac{\mathrm{d}}{\mathrm{d}t} T_{n+1}(t) = -T_n(t)$.
- `Real.neg_one_pow_mul_exp_neg_sub_expNegTaylorPoly_nonneg`, `Real.neg_one_pow_mul_exp_neg_sub_expNegTaylorPoly_pos`: alternating remainder sign on $[0, \infty)$ and $(0, \infty)$.
- `Real.expNegTaylorPoly_even_le_exp_neg`, `Real.expNegTaylorPoly_even_lt_exp_neg`, `Real.exp_neg_le_expNegTaylorPoly_odd`, `Real.exp_neg_lt_expNegTaylorPoly_odd`: even-order lower and odd-order upper enclosures for $e^{-t}$, paired with the negative-axis sharpness witness `Real.not_exp_neg_le_expNegTaylorPoly_odd_neg_one`.
- `Real.gaussianTailTaylorPoly`: odd-degree Taylor polynomial $\sum_{k=0}^{n-1} (-1)^k x^{2k+1} / (2^k k! (2k+1))$ for $\int_0^x e^{-u^2/2}\,\mathrm{d}u$.
- `Real.hasDerivAt_gaussianTailTaylorPoly`, `Real.intervalIntegral_expNegTaylorPoly_sq_div_two`: antiderivative and interval-integral identities linking `Real.gaussianTailTaylorPoly` and `Real.expNegTaylorPoly`.
- `Real.gaussianTailTaylorPoly_even_le_integral`, `Real.gaussianTailTaylorPoly_even_lt_integral`, `Real.integral_le_gaussianTailTaylorPoly_odd`, `Real.integral_lt_gaussianTailTaylorPoly_odd`, `Real.not_integral_le_gaussianTailTaylorPoly_odd_neg_one`: Gaussian integral Taylor enclosures on $[0, \infty)$ and $(0, \infty)$ with negative-axis reversal witness.
- `Real.sqrt_two_pi_gt`, `Real.sqrt_two_pi_lt`, `Real.inv_sqrt_two_pi_gt`, `Real.inv_sqrt_two_pi_lt`, `Real.sqrt_two_div_pi_gt`, `Real.sqrt_two_div_pi_lt`: certified rational enclosures for $\sqrt{2\pi}$, $(\sqrt{2\pi})^{-1}$, and $\sqrt{2 / \pi}$.

**Literature-linked results**

- *theorem, close match* — Establishes strict and non-strict alternating even/odd Taylor enclosures for e^{-t}, the Gaussian integral, and the standard normal distribution function. (34 declarations; Mills 1926; Gordon 1941; Birnbaum 1942)

**Sources**: [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Mills 1926](https://doi.org/10.1093/biomet/18.3-4.395), *Table of the Ratio: Area to Bounding Ordinate, for Any Portion of Normal Curve*; [Gordon 1941](https://doi.org/10.1214/aoms/1177731721), *Values of Mills' Ratio of Area to Bounding Ordinate and of the Normal Probability Integral for Large Values of the Argument*; [Birnbaum 1942](https://doi.org/10.1214/aoms/1177731611), *An Inequality for Mill's Ratio*


### Uniform Gaussian Tails, Euclidean Norm Stability, and Triangular-Array Maxima

`PaperLib.Probability.GaussianTail.UniformTail` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianTail/UniformTail.lean) · 63 public theorems · 8 definitions · 1,461 lines

Flags: 2 formalization caveats

Uniform Gaussian tail classes for indexed families of probability measures and random variables, standard Gaussian and chi-distribution verifications (with sharpness and separation witnesses), finite-dimensional Euclidean $\ell^2$-norm stability, and the quadratic-rate LDP at speed $\log N$ for maxima of independent triangular arrays with uniform Gaussian tails.

**Main declarations**

- Uniform tail classes & closure API: `HasUniformGaussianUpperTailLaw`, `HasUniformSubgaussianTailLaw`, `HasUniformGaussianTailLaw` (with `hasUniformGaussianTailLaw_iff_log_div_sq`), and random-variable counterparts.
- Gaussian, chi, and sharpness witnesses: `hasUniformGaussianTailLaw_const_gaussianReal`, `hasUniformSubgaussianTailLaw_chiMeasure`, `hasUniformGaussianTailLaw_chiMeasure`, and `not_hasUniformGaussianTailLaw_chiMeasure_inv_succ`.
- Euclidean $\ell^2$-norm stability: `sqrt_sum_sq_hasUniformSubgaussianTailLaw` and `finset_sqrt_sum_sq_hasUniformGaussianTail`.
- Triangular-array maxima LDP at speed $\log N$: `edgeQuadraticRate`, `triangularRowMax`, and `hasLDP_triangularRowMax_of_hasUniformGaussianTailLaw`.

**Literature-linked results**

- *theorem, close match* — Establishes closure properties of uniform sub-Gaussian tail families, finite-dimensional Euclidean norm stability, and large-deviation asymptotics for triangular-array maxima. (63 declarations; Dembo & Zeitouni 1998; Laurent & Massart 2000; Gordon 1941)

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Dembo & Zeitouni 1998](https://doi.org/10.1007/978-1-4612-5320-4), *Large Deviations Techniques and Applications*; [Laurent & Massart 2000](https://doi.org/10.1214/aos/1015957395), *Adaptive estimation of a quadratic functional by model selection*; [Gordon 1941](https://doi.org/10.1214/aoms/1177731721), *Values of Mills' Ratio of Area to Bounding Ordinate and of the Normal Probability Integral for Large Values of the Argument*


### Vitale's Modified Gaussian Comparison Inequalities (Finite-Dimensional Case)

`PaperLib.Probability.GaussianTail.VitaleComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianTail/VitaleComparison.lean) · 2 public theorems · 4 definitions · 798 lines

This module formalizes Vitale's (1996, 2000) finite-dimensional modified Gaussian comparison inequalities under combined increment and marginal variance dominance, proved from standard Lean axioms via the shared Guerra covariance interpolation engine in `PaperLib.Probability.GaussianTail.GaussianGuerra`:

1. **Finite-dimensional modified Gaussian comparison**: If centered Gaussian vectors $X, Y$ on a nonempty finite index set $\iota$ satisfy both $\mathbb{E}[(X_i - X_j)^2] \le \mathbb{E}[(Y_i - Y_j)^2]$ for all $i, j \in \iota$ and $\mathbb{E}[X_i^2] \le \mathbb{E}[Y_i^2]$ for all $i \in \iota$, then for every deterministic drift $b : \iota \to \mathbb{R}$ and threshold $c \in \mathbb{R}$, $\mathbb{E}[\max(\sup_{i \in \iota} (b_i + X_i), c)] \le \mathbb{E}[\max(\sup_{i \in \iota} (b_i + Y_i), c)]$.
2. **Monotone convex comparison**: Decomposing monotone nondecreasing convex functions $g : \mathbb{R} \to \mathbb{R}$ via dyadic positive-part approximations yields $\mathbb{E}[g(\sup_{i \in \iota} (b_i + X_i))] \le \mathbb{E}[g(\sup_{i \in \iota} (b_i + Y_i))]$.

**Main declarations**

- `ProbabilityTheory.integral_max_iSup_add_le_of_hasGaussianLaw`: finite-dimensional modified Gaussian comparison for truncated suprema.
- `ProbabilityTheory.integral_convex_iSup_add_le_of_hasGaussianLaw`: finite-dimensional modified Gaussian comparison for monotone nondecreasing convex functions.

**Literature-linked results**

- *theorem, exact match* — Proves Vitale's finite-dimensional modified Gaussian comparison inequalities for max-supremum and convex-increasing compositions under increment and marginal variance dominance. (2 declarations; Vitale 1996; Vitale 2000; Guerra 2003)

**Sources**: [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Adler & Taylor 2007](https://doi.org/10.1007/978-0-387-48116-6), *Random Fields and Geometry*; [Vitale 1996](https://doi.org/10.1214/aop/1041903224), *The Wills functional and Gaussian processes*; [Vitale 2000](https://doi.org/10.1090/s0002-9939-00-05367-3), *Some comparisons for Gaussian processes*; [Guerra 2003](https://doi.org/10.1007/s00220-002-0773-5), *Broken Replica Symmetry Bounds in the Mean Field Spin Glass Model*


### Vitale's Gaussian Process Comparison, Tail Bounds, and Sharpness

`PaperLib.Probability.GaussianTail.VitaleProcessComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianTail/VitaleProcessComparison.lean) · 8 public theorems · 0 definitions · 654 lines

This module extends the finite-dimensional modified Gaussian comparison inequalities of `PaperLib.Probability.GaussianTail.VitaleComparison` to almost-surely continuous Gaussian processes on compact second-countable spaces, anchored increment processes, and a sharpness witness, all proved from standard Lean axioms:

1. **Compact continuous Gaussian processes**: Dense-sequence finite exhaustion and dominated convergence yield truncated-supremum, monotone convex, positive-part excess, and Bochner/Lebesgue integrated upper-tail comparisons under combined increment and marginal variance dominance.
2. **Anchored increment comparison**: Centering at any anchor `s₀ : T` transforms increment variance dominance alone into both increment and marginal variance dominance for `t ↦ X_t - X_{s₀}`, giving truncated-supremum and monotone convex comparisons without assuming marginal variance dominance.
3. **Sharpness of the marginal variance hypothesis**: On `Unit`, comparing `N(0, 1)` against `N(0, 0) = δ₀` shows that increment variance dominance alone fails for unanchored truncated suprema.

**Main declarations**

- `ProbabilityTheory.integral_max_iSup_add_le`: truncated-supremum comparison for compact continuous Gaussian processes.
- `ProbabilityTheory.integral_convex_iSup_add_le`: monotone convex comparison for compact continuous Gaussian processes.
- `ProbabilityTheory.integral_posPart_iSup_sub_le`: positive-part excess comparison.
- `ProbabilityTheory.integral_measureReal_iSup_gt_le`: Bochner integrated upper-tail comparison.
- `ProbabilityTheory.lintegral_measureReal_iSup_gt_le`: Lebesgue integrated upper-tail comparison.
- `ProbabilityTheory.integral_max_iSup_add_sub_le`: anchored increment comparison for truncated suprema under increment dominance alone.
- `ProbabilityTheory.integral_convex_iSup_add_sub_le`: anchored increment comparison for monotone convex functions under increment dominance alone.
- `ProbabilityTheory.exists_vitale_variance_condition_necessary`: necessity of marginal variance dominance in the unanchored inequality.

**Literature-linked results**

- *theorem, close match* — Extends Vitale's modified Gaussian comparison inequalities to almost-surely continuous Gaussian processes on compact spaces, deducing tail-integral bounds and variance-condition necessity. (8 declarations; Vitale 1996; Vitale 2000; Fernique 1975)

**Sources**: [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Adler & Taylor 2007](https://doi.org/10.1007/978-0-387-48116-6), *Random Fields and Geometry*; [Vitale 1996](https://doi.org/10.1214/aop/1041903224), *The Wills functional and Gaussian processes*; [Vitale 2000](https://doi.org/10.1090/s0002-9939-00-05367-3), *Some comparisons for Gaussian processes*; [Fernique 1975](https://doi.org/10.1007/bfb0080190), *Regularité des trajectoires des fonctions aléatoires gaussiennes*


### Weighted Chi-Squared Sub-Gamma MGF and Laurent–Massart Tail Bounds

`PaperLib.Probability.GaussianTail.WeightedChiSquared` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianTail/WeightedChiSquared.lean) · 15 public theorems · 0 definitions · 438 lines

This module develops two-sided weighted chi-squared concentration inequalities for finite linear combinations $\sum_{i \in s} w_i Z_i^2$ of mutually independent standard real Gaussian random variables $Z_i \sim \mathcal{N}(0, 1)$ with nonnegative weights:

1. **Lower-tail sub-Gaussian MGF bound**: building on `ProbabilityTheory.hasSubGammaMGF_const_sub_gammaMeasure` and `TauCeti.Probability.chiSquaredMeasure`, the negated centered weighted sum $\sum_{i \in s} w_i - \sum_{i \in s} w_i Z_i^2$ satisfies `HasSubGammaMGF` with variance factor $2 \sum_{i \in s} w_i^2$ and scale parameter $0$.
2. **Strict and weak weighted Laurent–Massart tails (`ℝ≥0` weights)**: combining the lower-tail MGF bound with the upper-tail `iIndepFun.hasSubGammaMGF_sum_mul_sq_sub_gaussianReal` and `iIndepFun.measureReal_sum_mul_sq_gt_gaussianReal_le` from `PaperLib.Probability.Concentration.GaussianQuadraticForm` gives the unconditional strict lower tail ($<$), together with the weak lower ($\le$) and upper ($\ge$) tails under the positive-variance hypothesis $0 < \sum_{i \in s} w_i^2$.
3. **Real-weight (`∀ i ∈ s, 0 ≤ a i`) Laurent–Massart corollaries**: explicit centered tail bounds in terms of $2 \sqrt{\sum_{i \in s} a_i^2}\,\sqrt{t} + 2 (\sup_{i \in s} a_i)\,t$ and $-2 \sqrt{\sum_{i \in s} a_i^2}\,\sqrt{t}$, together with `Finset.sup'` and `‖a‖` ($\ell^\infty$) specializations.
4. **Non-vacuity and sharpness witnesses**: a concrete `[Nontrivial]` witness on `Fin 2 → ℝ` with `w = ![1, 2]` and `t = 1`, and a sharpness counterexample at `w = 0, t = 1` proving that both weak ($\le$ and $\ge$) tail inequalities fail when $\sum_{i \in s} w_i^2 = 0$.

**Main declarations**

- `ProbabilityTheory.iIndepFun.hasSubGammaMGF_sub_sum_mul_sq_gaussianReal`
- `ProbabilityTheory.iIndepFun.measureReal_sum_mul_sq_lt_gaussianReal_le`
- `ProbabilityTheory.iIndepFun.measureReal_sum_mul_sq_le_gaussianReal_le`
- `ProbabilityTheory.iIndepFun.measureReal_sum_mul_sq_ge_gaussianReal_le`
- `ProbabilityTheory.iIndepFun.measureReal_sum_mul_sq_sub_gt_gaussianReal_le`
- `ProbabilityTheory.iIndepFun.measureReal_sum_mul_sq_sub_ge_gaussianReal_le`
- `ProbabilityTheory.iIndepFun.measureReal_sum_mul_sq_sub_lt_gaussianReal_le`
- `ProbabilityTheory.iIndepFun.measureReal_sum_mul_sq_sub_le_gaussianReal_le`
- `ProbabilityTheory.iIndepFun.measureReal_sum_mul_sq_sub_gt_sup'_gaussianReal_le`
- `ProbabilityTheory.iIndepFun.measureReal_sum_mul_sq_sub_ge_sup'_gaussianReal_le`
- `ProbabilityTheory.iIndepFun.measureReal_sum_mul_sq_sub_gt_norm_gaussianReal_le`
- `ProbabilityTheory.iIndepFun.measureReal_sum_mul_sq_sub_ge_norm_gaussianReal_le`
- `ProbabilityTheory.exists_nontrivial_weighted_chi_sq_witness`
- `ProbabilityTheory.measureReal_zero_weight_chi_sq_weak_tail_eq_one`
- `ProbabilityTheory.exists_nontrivial_weighted_chi_sq_zero_sharpness`

**Literature-linked results**

- *theorem, exact match* — Proves sub-gamma MGF bounds and Laurent-Massart upper, lower, and two-sided concentration inequalities for weighted sums of independent chi-squared variables. (15 declarations; Laurent & Massart 2000; Tong 1990)

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Laurent & Massart 2000](https://doi.org/10.1214/aos/1015957395), *Adaptive estimation of a quadratic functional by model selection*; [Tong 1990](https://doi.org/10.1007/978-1-4613-9655-0), *The Multivariate Normal Distribution*


