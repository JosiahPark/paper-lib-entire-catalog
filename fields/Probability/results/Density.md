# Density

Area `PaperLib.Probability.Density` of DeepMind's PaperLib: 7 modules, 191 public theorems, 10 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Avikainen` | 16 | Avikainen's $L^p$ Sublevel-Indicator and CDF Bounds |
| `Basic` | 45 | Essential Density Suprema and Density Bounds |
| `Convolution` | 14 | Convolution Density Monotonicity |
| `LogConcaveConvolution` | 65 | Log-Concave Probability Densities, Convolutions, and Efron's Theorem |
| `OrderStatistic` | 12 | Marginal Probability Density of Order Statistics |
| `Product` | 31 | Product Density of Independent Positive Random Variables |
| `Statulyavichus` | 8 | Statulyavichus' Density–Variance Inequality |

### Avikainen's $L^p$ Sublevel-Indicator and CDF Bounds

`PaperLib.Probability.Density.Avikainen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Density/Avikainen.lean) · 16 public theorems · 0 definitions · 569 lines

Formalizes R. Avikainen's $L^p$ stability estimates for sublevel-set indicators and cumulative distribution functions under a bounded Lebesgue density assumption (R. Avikainen, *Finance and Stochastics* 13 (2009), 381–401, Lemma 3.4 and the indicator specialization of Theorem 2.4(i)), completely under standard Lean axioms, together with $L^2$ (`2 / 3`-exponent) specializations, almost-sure base cases, and exact exponent sharpness on `TauCeti.Probability.uniformMeasure 0 1`.

**Main declarations**

- `ProbabilityTheory.integral_abs_indicator_Iic_sub_le_of_pos`: scale-`δ` trade-off bound.
- `ProbabilityTheory.integral_abs_indicator_Iic_sub_le_avikainen`, `ProbabilityTheory.sSup_integral_abs_indicator_Iic_sub_le_avikainen`, `ProbabilityTheory.integral_abs_indicator_Iic_sub_le_avikainen_of_integrable`: Avikainen's $L^p$ sublevel-indicator inequality in pointwise, uniform (`sSup`), and Bochner-moment forms.
- `ProbabilityTheory.integral_sq_indicator_Iic_sub_le_avikainen_l2`, `ProbabilityTheory.eLpNorm_sq_indicator_Iic_sub_le_avikainen_l2`: $L^2$ indicator bounds.
- `ProbabilityTheory.abs_cdf_sub_cdf_le_avikainen`, `ProbabilityTheory.sSup_abs_cdf_sub_cdf_le_avikainen`, `ProbabilityTheory.abs_cdf_sub_cdf_le_avikainen_l2`, `ProbabilityTheory.sSup_abs_cdf_sub_cdf_le_avikainen_l2`: pointwise and Kolmogorov CDF bounds.
- `ProbabilityTheory.integral_abs_indicator_Iic_sub_eq_zero_of_ae_eq`, `ProbabilityTheory.abs_cdf_sub_cdf_eq_zero_of_ae_eq`: vanishing base cases when `X =ᵐ[P] Y`.
- `ProbabilityTheory.abs_cdf_sub_cdf_eq_avikainen_sharp_uniform`, `ProbabilityTheory.abs_cdf_sub_cdf_eq_avikainen_sharp_uniform_l2`, `ProbabilityTheory.exists_not_abs_cdf_sub_cdf_le_rpow_uniform`, `ProbabilityTheory.exists_not_abs_cdf_sub_cdf_le_rpow_uniform_l2`: exact sharpness of the exponent `p / (p + 1)` (and `2 / 3` at `p = 2`) on `TauCeti.Probability.uniformMeasure 0 1`.

**Sources**: [Avikainen 2009](https://doi.org/10.1007/s00780-009-0099-7), *On irregular functionals of SDEs and the Euler scheme*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Shiryaev 1996](https://doi.org/10.1007/978-1-4757-2539-1), *Probability*


### Essential Density Suprema and Density Bounds

`PaperLib.Probability.Density.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Density/Basic.lean) · 45 public theorems · 2 definitions · 639 lines

Flags: 1 formalization caveat

This module defines the extended-nonnegative essential supremum `ProbabilityTheory.densityEssSup` and real-valued essential supremum `ProbabilityTheory.densityMax` of the Lebesgue Radon–Nikodym derivative $\frac{d\mu}{d\lambda}$ of a Borel measure $\mu$ on $\mathbb{R}$, and develops their core measure-theoretic, probabilistic, and Fourier-analytic API.

**Main declarations**

- `ProbabilityTheory.densityEssSup`, `ProbabilityTheory.densityEssSup_def`, `ProbabilityTheory.densityMax`, `ProbabilityTheory.densityMax_def`: extended-nonnegative and real-valued essential suprema of the Lebesgue Radon–Nikodym derivative of a measure on `ℝ`.
- `ProbabilityTheory.densityMax_nonneg`, `ProbabilityTheory.ofReal_densityMax`, `ProbabilityTheory.ae_rnDeriv_le_densityEssSup`, `ProbabilityTheory.densityEssSup_le_of_ae_rnDeriv_le`, `ProbabilityTheory.densityEssSup_eq_zero_iff`, `ProbabilityTheory.densityEssSup_eq_zero_of_mutuallySingular`, `ProbabilityTheory.densityEssSup_zero`, `ProbabilityTheory.densityMax_zero`, `ProbabilityTheory.densityEssSup_dirac`, `ProbabilityTheory.densityMax_dirac`, `ProbabilityTheory.densityEssSup_le_of_le_smul`, `ProbabilityTheory.densityMax_le_of_le_smul`, `ProbabilityTheory.le_smul_densityEssSup`, `ProbabilityTheory.measure_le_densityEssSup_mul`, `ProbabilityTheory.measureReal_le_densityMax_mul`, `ProbabilityTheory.densityEssSup_map_add_const`, `ProbabilityTheory.densityMax_map_add_const`, `ProbabilityTheory.densityEssSup_map_const_mul`, `ProbabilityTheory.densityMax_map_const_mul`, `ProbabilityTheory.densityEssSup_map_mul_const`, `ProbabilityTheory.densityMax_map_mul_const`: order, nullity, domination, translation, and scaling-invariance properties.
- `ProbabilityTheory.densityEssSup_eq_essSup_pdf`, `ProbabilityTheory.densityEssSup_withDensity`, `ProbabilityTheory.densityEssSup_withDensity_ofReal`, `ProbabilityTheory.densityEssSup_withDensity_ofReal_le`, `ProbabilityTheory.densityMax_withDensity_ofReal_le`: bridges to `MeasureTheory.pdf` and `MeasureTheory.Measure.withDensity`.
- `ProbabilityTheory.densityEssSup_withDensity_of_continuousOn_Ioi`, `ProbabilityTheory.densityEssSup_withDensity_of_continuousOn_Ioi_ne_top`, `ProbabilityTheory.densityMax_withDensity_of_continuousOn_Ioi`, `ProbabilityTheory.densityEssSup_withDensity_of_continuous`, `ProbabilityTheory.densityEssSup_withDensity_of_continuous_ne_top`, `ProbabilityTheory.densityMax_withDensity_of_continuous`: exact identification of essential density suprema with pointwise suprema for continuous and half-line-continuous densities.
- `ProbabilityTheory.densityEssSup_pos_of_hasPDF`, `ProbabilityTheory.evariance_ne_zero_of_hasPDF`, `ProbabilityTheory.variance_pos_of_hasPDF`: strict positivity of essential density supremum and variance for probability laws admitting a Lebesgue density.
- `ProbabilityTheory.densityEssSup_eq_iSup_charFunDensity`, `ProbabilityTheory.densityEssSup_ne_top_of_integrable_charFun`, `ProbabilityTheory.densityMax_eq_sSup_charFunDensity`, `ProbabilityTheory.densityMax_le_of_integrable_charFun`: Fourier-inversion formula and $L^1$ characteristic-function upper bound.
- `ProbabilityTheory.densityEssSup_uniformMeasure`, `ProbabilityTheory.densityMax_uniformMeasure`, `ProbabilityTheory.densityMax_uniformMeasure_zero_two`, `ProbabilityTheory.densityEssSup_dirac_zero`: uniform-law evaluations and positive/negative benchmark witnesses.

**Sources**: [Avikainen 2009](https://doi.org/10.1007/s00780-009-0099-7), *On irregular functionals of SDEs and the Euler scheme*; [Saumard & Wellner 2014](https://doi.org/10.1214/14-ss107), *Log-concavity and strong log-concavity: A review*; [Efron 1965](https://doi.org/10.1214/aoms/1177700288), *Increasing Properties of Polya Frequency Function*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Ash 1972](https://doi.org/10.1016/c2013-0-06164-6), *Real Analysis and Probability*


### Convolution Density Monotonicity

`PaperLib.Probability.Density.Convolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Density/Convolution.lean) · 14 public theorems · 0 definitions · 361 lines

This module develops density formulas and essential-supremum monotonicity under additive convolution of Borel measures on `ℝ` and independent summation of real-valued random variables.

**Main declarations**

- `ProbabilityTheory.conv_withDensity_measure_eq`: explicit Lebesgue density `z ↦ ∫⁻ y, f (z - y) ∂ν` for the convolution `(volume.withDensity f) ∗ ν` against an `SFinite` Borel measure `ν`.
- `ProbabilityTheory.conv_absolutelyContinuous_left`: convolution preserves absolute continuity with respect to Lebesgue measure from the left factor.
- `ProbabilityTheory.densityEssSup_conv_le`, `ProbabilityTheory.densityEssSup_conv_ne_top`, `ProbabilityTheory.densityMax_conv_le`: convolution with a Borel probability measure cannot increase `ProbabilityTheory.densityEssSup` or `ProbabilityTheory.densityMax`.
- `ProbabilityTheory.IndepFun.hasPDF_add_left`, `ProbabilityTheory.IndepFun.hasPDF_add_right`: addition of an a.e. measurable independent random variable preserves `MeasureTheory.HasPDF`.
- `ProbabilityTheory.IndepFun.densityEssSup_add_le_left`, `ProbabilityTheory.IndepFun.densityEssSup_add_le_right`, `ProbabilityTheory.IndepFun.densityMax_add_le_left`, `ProbabilityTheory.IndepFun.densityMax_add_le_right`: density-supremum monotonicity for sums of independent real random variables.
- `ProbabilityTheory.continuous_eq_zero_on_Iic_of_withDensity_Iio_eq_zero`: vanishing of a continuous nonnegative density on `(-∞, 0]` when its weighted measure vanishes on `(-∞, 0)`.
- `ProbabilityTheory.ae_integrableOn_mul_of_integrable`, `ProbabilityTheory.conv_withDensity_ofReal_Ioi_eq`: half-line convolution density formula for nonnegative integrable densities supported on `(0, ∞)`.

**Sources**: [Saumard & Wellner 2014](https://doi.org/10.1214/14-ss107), *Log-concavity and strong log-concavity: A review*; [Efron 1965](https://doi.org/10.1214/aoms/1177700288), *Increasing Properties of Polya Frequency Function*; [Avikainen 2009](https://doi.org/10.1007/s00780-009-0099-7), *On irregular functionals of SDEs and the Euler scheme*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Chung 1974](https://doi.org/10.1016/c2009-0-22097-6), *A Course in Probability Theory*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


### Log-Concave Probability Densities, Convolutions, and Efron's Theorem

`PaperLib.Probability.Density.LogConcaveConvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Density/LogConcaveConvolution.lean) · 65 public theorems · 3 definitions · 1,099 lines

Analytic, tail, unimodality, and $L^1$-variation theory for 1D log-concave densities (`ProbabilityTheory.IsLogConcavePDF`), convolution (`ProbabilityTheory.pdfConv`) and scaling (`ProbabilityTheory.scaledPDF`), and Efron's theorem (`ProbabilityTheory.deriv_pos_condMeanConvPDF`, `ProbabilityTheory.deriv_lt_one_condMeanConvPDF`, `ProbabilityTheory.condExp_add_ae_eq_condMeanConvPDF`).

**Public declarations** (extracted from source; the module docstring lists none)

`IsLogConcavePDF.measurable`, `IsLogConcavePDF.isLogConcaveMeasure`, `IsLogConcavePDF.logConcave_cdf`, `IsLogConcavePDF.logConcave_survival`, `IsLogConcavePDF.exists_exp_decay_abs`, `IsLogConcavePDF.bddAbove`, `IsLogConcavePDF.bddAbove_abs_mul`, `IsLogConcavePDF.integrable_pow_mul`, `IsLogConcavePDF.cdf_le_exp_decay`, `IsLogConcavePDF.survival_le_exp_decay`, `IsLogConcavePDF.cdf_add_survival_eq_one`, `IsLogConcavePDF.tendsto_cdf_atBot`, `IsLogConcavePDF.tendsto_survival_atTop`, `IsLogConcavePDF.tendsto_cdf_atTop`, `IsLogConcavePDF.tendsto_survival_atBot`, `IsLogConcavePDF.concaveOn_log`, `IsLogConcavePDF.continuous`, `IsLogConcavePDF.cdf_pos`, `IsLogConcavePDF.survival_pos`, `IsLogConcavePDF.cdf_lt_one`, `IsLogConcavePDF.survival_lt_one`, `IsLogConcavePDF.hasDerivAt_cdf`, `IsLogConcavePDF.hasDerivAt_survival`, `IsLogConcavePDF.antitone_div_cdf`, `IsLogConcavePDF.monotone_cdf_div`, `IsLogConcavePDF.monotone_div_survival`, `IsLogConcavePDF.monotone_neg_survival_div`, `IsLogConcavePDF.deriv_cdf_div_eq`, `IsLogConcavePDF.deriv_cdf_div_nonneg`, `IsLogConcavePDF.deriv_neg_survival_div_eq`, `IsLogConcavePDF.deriv_neg_survival_div_nonneg`, `IsLogConcavePDF.tendsto_cdf_sq_div_atBot`, `IsLogConcavePDF.tendsto_survival_sq_div_atTop`, `IsLogConcavePDF.rightDeriv_eq_mul_rightDeriv_log`, `IsLogConcavePDF.hasDerivWithinAt_Ioi`, `IsLogConcavePDF.hasDerivWithinAt_Iio`, `IsLogConcavePDF.antitone_rightDeriv_div`, `IsLogConcavePDF.not_const_rightDeriv_div`, `IsLogConcavePDF.exists_mode_rightDeriv`, `IsLogConcavePDF.integrable_rightDeriv` …

**Sources**: [Efron 1965](https://doi.org/10.1214/aoms/1177700288), *Increasing Properties of Polya Frequency Function*; [Saumard & Wellner 2014](https://doi.org/10.1214/14-ss107), *Log-concavity and strong log-concavity: A review*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


### Marginal Probability Density of Order Statistics

`PaperLib.Probability.Density.OrderStatistic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Density/OrderStatistic.lean) · 12 public theorems · 3 definitions · 459 lines

Flags: 1 formalization caveat

This module defines the marginal probability density `ProbabilityTheory.orderStatMarginalPDFReal` and `ProbabilityTheory.orderStatMarginalPDF` for the `k`-th order statistic (`0`-indexed) of `n` independent identically distributed real random variables whose common law `μ` admits a Lebesgue density `f`, proves that `(Measure.pi fun _ : Fin n ↦ μ).map (TauCeti.orderStatistic k)` equals `volume.withDensity (orderStatMarginalPDF n k (cdf μ) f)`, and establishes Lebesgue integrability and unit total integral of the marginal density.

**Main declarations**

- `ProbabilityTheory.orderStatMarginalPDFReal`, `ProbabilityTheory.orderStatMarginalPDFReal_def`, `ProbabilityTheory.orderStatMarginalPDFReal_of_lt`, `ProbabilityTheory.orderStatMarginalPDFReal_of_le`, `ProbabilityTheory.orderStatMarginalPDF`, `ProbabilityTheory.orderStatMarginalPDF_def`: real-valued and `ℝ≥0∞`-valued marginal density formulas for the `k`-th order statistic out of `n`.
- `ProbabilityTheory.orderStatMarginalPDFReal_nonneg`, `ProbabilityTheory.aemeasurable_orderStatMarginalPDFReal`, `ProbabilityTheory.aemeasurable_orderStatMarginalPDF`, `ProbabilityTheory.measurable_orderStatMarginalPDFReal`, `ProbabilityTheory.measurable_orderStatMarginalPDF`: nonnegativity and measurability API.
- `ProbabilityTheory.map_orderStatistic_pi_eq_withDensity`: exact Lebesgue density theorem for `(Measure.pi fun _ : Fin n ↦ μ).map (TauCeti.orderStatistic k)`.
- `ProbabilityTheory.integrable_orderStatMarginalPDFReal`, `ProbabilityTheory.integral_orderStatMarginalPDFReal_eq_one`: integrability and unit integral of the order-statistic marginal density.

**Sources**: [Efron 1965](https://doi.org/10.1214/aoms/1177700288), *Increasing Properties of Polya Frequency Function*; [Saumard & Wellner 2014](https://doi.org/10.1214/14-ss107), *Log-concavity and strong log-concavity: A review*; [David & Nagaraja 2003](https://doi.org/10.1002/0471722162), *Order Statistics*; [Arnold, Balakrishnan & Nagaraja 2008](https://doi.org/10.1137/1.9780898719062), *A First Course in Order Statistics*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Product Density of Independent Positive Random Variables

`PaperLib.Probability.Density.Product` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Density/Product.lean) · 31 public theorems · 2 definitions · 788 lines

This module defines the multiplicative-convolution Lebesgue density `ProbabilityTheory.mulDensity` and its real-valued counterpart `ProbabilityTheory.mulPDFReal` for independent positive real random variables, and establishes the measure pushforward identity, Lebesgue integrability, probability normalization, `MeasureTheory.HasPDF` / `MeasureTheory.pdf` formulas, strict positivity under open-interval support, and a concrete `Exp(1) * Uniform(1, 2)` witness.

**Main declarations**

- `ProbabilityTheory.mulDensity`, `ProbabilityTheory.mulDensity_def`, `ProbabilityTheory.mulDensity_apply`, `ProbabilityTheory.mulDensity_of_pos`, `ProbabilityTheory.mulDensity_of_nonpos`, `ProbabilityTheory.measurable_mulDensity`: extended-nonnegative product density and basic properties.
- `ProbabilityTheory.mulPDFReal`, `ProbabilityTheory.mulPDFReal_def`, `ProbabilityTheory.mulPDFReal_apply`, `ProbabilityTheory.mulPDFReal_of_pos`, `ProbabilityTheory.mulPDFReal_of_nonpos`, `ProbabilityTheory.mulPDFReal_nonneg`, `ProbabilityTheory.measurable_mulPDFReal`: real-valued product density and basic properties.
- `ProbabilityTheory.mulDensity_ofReal_eq_of_integrableOn`, `ProbabilityTheory.mulDensity_ofReal_eq`: identification of `mulDensity` on `ENNReal.ofReal`-lifted nonnegative densities with `ENNReal.ofReal ∘ mulPDFReal`.
- `ProbabilityTheory.map_mul_right_withDensity_Ioi`, `ProbabilityTheory.map_mul_withDensity_Ioi`: half-line scaling and product pushforward formulas.
- `ProbabilityTheory.map_mul_withDensity_ofReal`, `ProbabilityTheory.integrable_mulPDFReal`, `ProbabilityTheory.lintegral_ofReal_mulPDFReal_eq`, `ProbabilityTheory.lintegral_ofReal_mulPDFReal_eq_one`: pushforward measure identity, integrability, total-mass formula, and normalization for real densities on `(0, ∞)`.
- `ProbabilityTheory.IndepFun.hasPDF_mul_left`, `ProbabilityTheory.IndepFun.hasPDF_mul_right`, `ProbabilityTheory.hasPDF_mul_of_indepFun`, `ProbabilityTheory.pdf_mul_of_indepFun`, `ProbabilityTheory.hasLaw_mul_of_indepFun`, `ProbabilityTheory.pdf_mul_of_indepFun_ofReal`: `MeasureTheory.HasPDF`, `ProbabilityTheory.HasLaw`, and `MeasureTheory.pdf` for independent products.
- `ProbabilityTheory.mulPDFReal_eq_integral_Ioo`, `ProbabilityTheory.mulPDFReal_pos_of_pos`: bounded-interval restriction and strict positivity on `(0, ∞)`.
- `ProbabilityTheory.mulPDFReal_exp_uniform_nonneg`, `ProbabilityTheory.mulPDFReal_exp_uniform_eq`, `ProbabilityTheory.mulPDFReal_exp_uniform_pos`, `ProbabilityTheory.hasLaw_mul_exp_uniform`: concrete non-vacuity witness for `Exp(1) * Uniform(1, 2)`.

**Sources**: [Avikainen 2009](https://doi.org/10.1007/s00780-009-0099-7), *On irregular functionals of SDEs and the Euler scheme*; [Saumard & Wellner 2014](https://doi.org/10.1214/14-ss107), *Log-concavity and strong log-concavity: A review*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Chung 1974](https://doi.org/10.1016/c2009-0-22097-6), *A Course in Probability Theory*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


### Statulyavichus' Density–Variance Inequality

`PaperLib.Probability.Density.Statulyavichus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Density/Statulyavichus.lean) · 8 public theorems · 0 definitions · 309 lines

This module establishes Statulyavichus' density–variance inequality for real-valued random variables admitting a probability density function with respect to Lebesgue measure, together with uniform attainment and Gaussian/Dirac sharpness witnesses.

**Main declarations**

- `ProbabilityTheory.one_div_twelve_le_densityEssSup_sq_mul_evariance`: extended-nonnegative Statulyavichus inequality `1 / 12 ≤ densityEssSup (P.map X) ^ 2 * evariance X P` for every probability space real random variable `X` with `[HasPDF X P]`.
- `ProbabilityTheory.one_div_twelve_le_densityMax_sq_mul_variance`: real-valued Statulyavichus inequality `1 / 12 ≤ densityMax (P.map X) ^ 2 * Var[X; P]` under `MemLp X 2 P` and `densityEssSup (P.map X) ≠ ⊤`.
- `ProbabilityTheory.one_div_twelve_le_densityMax_sq_mul_variance_id`: specialization to the identity random variable on a Borel probability measure `μ` on `ℝ` with `[HasPDF id μ]`.
- `ProbabilityTheory.densityMax_sq_mul_variance_uniformMeasure`, `ProbabilityTheory.densityEssSup_sq_mul_evariance_uniformMeasure`: exact equality `1 / 12` for every nondegenerate uniform interval law `TauCeti.Probability.uniformMeasure a b` (`a < b`).
- `ProbabilityTheory.densityMax_gaussianReal_zero_one`, `ProbabilityTheory.one_div_twelve_lt_densityMax_sq_mul_variance_gaussianReal`: standard Gaussian evaluation `densityMax (gaussianReal 0 1) = (Real.sqrt (2 * Real.pi))⁻¹` and strict inequality `1 / 12 < densityMax (gaussianReal 0 1) ^ 2 * Var[id; gaussianReal 0 1]`.
- `ProbabilityTheory.densityEssSup_sq_mul_evariance_dirac_zero`: Dirac point mass counterexample showing necessity of the density hypothesis (`0 < 1 / 12`).

**Sources**: [Dembo, Cover & Thomas 1991](https://doi.org/10.1109/18.104312), *Information theoretic inequalities*; [Saumard & Wellner 2014](https://doi.org/10.1214/14-ss107), *Log-concavity and strong log-concavity: A review*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Shiryaev 1996](https://doi.org/10.1007/978-1-4757-2539-1), *Probability*


