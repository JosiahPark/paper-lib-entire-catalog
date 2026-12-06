# Cdf

Area `PaperLib.Probability.Cdf` of DeepMind's PaperLib: 25 modules, 1,138 public theorems, 89 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 95 | Functional Cumulative Distribution Functions, Generalized Quantiles, and Horizontal Plateaus |
| `Convolution` | 19 | Cumulative Distribution Convolutions and Interval-Overlap Expectations |
| `CramerDistance` | 96 | Cramér Distance, Hilbert Geometry of Cumulative Distribution Functions, and Cramér Projection |
| `DiscreteCalibration` | 46 | Discrete Probability Calibration and Tie-Breaking Probability Integral Transforms |
| `Distortion` | 98 | Univariate and Bivariate Probability Distortion Functions and Survival Duality |
| `ERealQuantile` | 53 | Extended-Real Quantiles, Random Quantile Intervals, and Weak Continuity |
| `ExponentialQuantile` | 43 | Exponential Quantiles and Exponential-Weight Change of Variables |
| `GilPelaez` | 31 | Gil–Pelaez Characteristic Function Inversion Theorem |
| `IntegralTransform` | 25 | Rüschendorf's Randomized Probability Integral Transform on the Real Line |
| `IntegralTransformExt` | 19 | General and Partition-Conditional Probability Integral Transforms |
| `IsRightContBVZeroAtBot/Basic` | 95 | Right-Continuous Bounded-Variation Functions and Hahn–Jordan Decompositions |
| `KolmogorovGaussian` | 27 | Gaussian Kolmogorov–Smirnov Comparison, Location Mixtures, and Lévy Concentration |
| `LatticeOscillation` | 42 | Dini–Pólya Uniform Convergence, Lattice Oscillation Upgrades, and Sub-Exponential Test Functions |
| `LevyDistance` | 30 | Lévy Distance and Symmetric Bernoulli Reference Law |
| `LevyGauge` | 37 | Extended-Real Quantiles, Lévy Gauge, and Squared-CDF Bounds |
| `LevySmoothing` | 25 | Zolotarev Smoothing Inequality and Cauchy-Transform Lévy Distance Bound |
| `LogConcave` | 21 | Log-Concave Cumulative Distribution Functions and Reverse Hazard Rates |
| `MultivariateConvergence` | 29 | Multivariate Distribution Function Convergence on `Fin d → ℝ` and `ℝ × ℝ` |
| `PowerDus` | 68 | DUS and Power Generalized DUS Probability Distortions and Measure Transforms |
| `QuantileComparison` | 24 | Q–Q Plot Functions, Tail Dominance, and Asymptotic Quantile Comparisons |
| `QuantileConvergence` | 49 | Left-Censored Quantile Coverage, Kolmogorov Distance, and Pólya–Van der Vaart Convergence |
| `RationalGrid` | 24 | Countable Rational-Grid Extremum Reductions and Measurability on Compact Intervals |
| `StoufferDominance` | 41 | Extended-Normal Quantile Calculus and Stouffer Dominance |
| `SublevelLimit` | 58 | Sublevel Distribution Functions, Continuous-Scale Cauchy Completeness, and Two-Scale Limits |
| `SurvivalInverse` | 43 | Generalized Survival Inverses and Monotone Half-Line Inverses |

### Functional Cumulative Distribution Functions, Generalized Quantiles, and Horizontal Plateaus

`PaperLib.Probability.Cdf.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Cdf/Basic.lean) · 95 public theorems · 6 definitions · 870 lines

Flags: 3 formalization caveats

This module develops the functional interface for real cumulative distribution functions and their generalized inverse quantile operators, bridged directly to `ProbabilityTheory.cdf`, `MeasureTheory.Measure.quantile`, and `MeasureTheory.Measure.upperQuantile` from `TauCeti`:

1. **Functional CDF mixin and Lebesgue–Stieltjes bijection**: the predicate class `ProbabilityTheory.IsCdf` characterizing functions `F : ℝ → ℝ` that are monotone, right-continuous, and satisfy `lim_{x → -∞} F x = 0` and `lim_{x → +∞} F x = 1`; its `StieltjesFunction` bundling `ProbabilityTheory.IsCdf.toStieltjesFunction`; the probability measure recovery `ProbabilityTheory.IsCdf.cdf_measure`; non-vacuity and non-tautology witnesses; and closure under positive affine rescaling.
2. **Lower generalized inverse (`genInvCdf`) and `TauCeti` quantile bridge**: the functional lower quantile `ProbabilityTheory.genInvCdf`, its exact bridges `ProbabilityTheory.genInvCdf_cdf` and `ProbabilityTheory.IsCdf.quantile_measure` to `MeasureTheory.Measure.quantile`, Galois characterization on `(0, 1)`, left-continuity, and positive affine equivariance.
3. **Upper generalized inverse (`upperInvCdf`) and level-set lower inverse (`levelLowerInvCdf`)**: the sublevel supremum `ProbabilityTheory.upperInvCdf` and fiber infimum `ProbabilityTheory.levelLowerInvCdf`, the strict-superlevel representation `ProbabilityTheory.IsCdf.upperInvCdf_eq_sInf_lt` bridging to `MeasureTheory.Measure.upperQuantile`, continuous sublevel Galois connections, compact fiber intervals `{z | F z = u} = [genInvCdf F u, upperInvCdf F u]`, strict monotonicity on `(0, 1)`, and coincidence of all three generalized inverses when `F` is continuous and strictly increasing.
4. **Horizontal plateau transform (`plateauCdf`) and strict quantile gap witnesses**: the plateau insertion operator `ProbabilityTheory.plateauCdf` and continuous cumulative distribution witnesses constructed from `cdf (gaussianReal 0 1)` exhibiting strict quantile gaps `genInvCdf F u < upperInvCdf F u` and `levelLowerInvCdf F u < upperInvCdf F u`.

**Main declarations**

- `ProbabilityTheory.IsCdf`, `ProbabilityTheory.IsCdf.toStieltjesFunction`, `ProbabilityTheory.IsCdf.cdf_measure`: functional CDF class and Lebesgue–Stieltjes correspondence.
- `ProbabilityTheory.genInvCdf`, `ProbabilityTheory.genInvCdf_cdf`, `ProbabilityTheory.IsCdf.quantile_measure`, `ProbabilityTheory.IsCdf.genInvCdf_le_iff`: lower quantile function, `TauCeti` quantile bridge, and Galois connection.
- `ProbabilityTheory.upperInvCdf`, `ProbabilityTheory.levelLowerInvCdf`, `ProbabilityTheory.IsCdf.upperQuantile_measure`, `ProbabilityTheory.IsCdf.le_upperInvCdf_iff`, `ProbabilityTheory.IsCdf.setOf_eq_eq_Icc`: upper and level-set quantiles, `TauCeti` upper-quantile bridge, continuous sublevel Galois connection, and compact fiber interval characterization.
- `ProbabilityTheory.upperInvCdf_eq_genInvCdf_of_strictMono`, `ProbabilityTheory.levelLowerInvCdf_eq_upperInvCdf_of_strictMono`: coincidence of generalized inverses under continuity and strict monotonicity.
- `ProbabilityTheory.plateauCdf`, `ProbabilityTheory.IsCdf.plateauCdf`, `ProbabilityTheory.exists_continuous_genInvCdf_lt_upperInvCdf`, `ProbabilityTheory.exists_continuous_levelLowerInvCdf_lt_upperInvCdf`: horizontal plateau transform and strict quantile-gap witnesses.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Embrechts & Hofert 2013](https://doi.org/10.1007/s00186-013-0436-7), *A note on generalized inverses*; [Shorack & Wellner 2009](https://doi.org/10.1137/1.9780898719017), *Empirical Processes with Applications to Statistics*


### Cumulative Distribution Convolutions and Interval-Overlap Expectations

`PaperLib.Probability.Cdf.Convolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Cdf/Convolution.lean) · 19 public theorems · 3 definitions · 722 lines

This module develops interval-overlap expectations via cumulative distribution functions and convolution identities for sums of independent real random variables with densities, building on `ProbabilityTheory.IsCdf` (`PaperLib.Probability.Cdf.Basic`), `MeasureTheory.Measure.cdf_conv` (`TauCeti.Probability.Cdf`), `TauCeti.Probability.integral_withDensity_ofReal` (`TauCeti.Probability.Density`), and `TauCeti.Probability.uniformMeasure` (`TauCeti.Probability.Distributions.Uniform.Basic`):

1. **Interval-overlap length and expected overlap via CDF**: `ProbabilityTheory.intervalOverlapLen` measures the intersection length of two centered closed intervals `[f₁ - ω₁ / 2, f₁ + ω₁ / 2]` and `[f₂ - ω₂ / 2, f₂ + ω₂ / 2]`, characterized via Lebesgue measure (`ProbabilityTheory.volume_Icc_inter_Icc_eq_intervalOverlapLen`) and open superlevel sets (`ProbabilityTheory.lt_intervalOverlapLen_iff`), yielding the Fubini–Tonelli CDF expectation formula `ProbabilityTheory.integral_intervalOverlapLen_eq_integral_cdf` and its closed-form evaluation `ProbabilityTheory.integral_intervalOverlapLen_uniformMeasure` under `TauCeti.Probability.uniformMeasure`.
2. **CDF–PDF convolution and finite independent sum CDFs**: `ProbabilityTheory.cdfPdfConv` and `ProbabilityTheory.cdfPdfConvList` compute the cumulative distribution function of convolutions with Lebesgue-density measures (`ProbabilityTheory.cdf_conv_withDensity`) and finite sums of mutually independent random variables (`ProbabilityTheory.iIndepFun.cdf_sum_fin_eq_cdfPdfConvList`), complemented by half-line density recovery from right-derivatives (`ProbabilityTheory.withDensity_eq_measure_of_hasDerivWithinAt_Ioi`), an explicit exponential witness (`ProbabilityTheory.exists_withDensity_eq_measure_of_hasDerivWithinAt_Ioi`), and the CDF of positively rescaled nonnegative random variables via survival functions (`ProbabilityTheory.hasLaw_const_mul_of_survival`).

**Main declarations**

- `ProbabilityTheory.intervalOverlapLen`, `ProbabilityTheory.volume_Icc_inter_Icc_eq_intervalOverlapLen`, `ProbabilityTheory.lt_intervalOverlapLen_iff`, `ProbabilityTheory.integral_intervalOverlapLen_eq_integral_cdf`, `ProbabilityTheory.integral_intervalOverlapLen_uniformMeasure`: interval-overlap length, intersection measure, and CDF expectation formulas.
- `ProbabilityTheory.cdfPdfConv`, `ProbabilityTheory.cdfPdfConvList`, `ProbabilityTheory.cdf_conv_withDensity`, `ProbabilityTheory.iIndepFun.cdf_sum_fin_eq_cdfPdfConvList`: CDF–PDF convolution and finite independent sum CDF formula.
- `ProbabilityTheory.withDensity_eq_measure_of_hasDerivWithinAt_Ioi`, `ProbabilityTheory.exists_withDensity_eq_measure_of_hasDerivWithinAt_Ioi`, `ProbabilityTheory.hasLaw_const_mul_of_survival`: half-line density recovery from right-derivatives and rescaled survival CDF formula.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Cohn 2013](https://doi.org/10.1007/978-1-4614-6956-8), *Measure Theory*


### Cramér Distance, Hilbert Geometry of Cumulative Distribution Functions, and Cramér Projection

`PaperLib.Probability.Cdf.CramerDistance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Cdf/CramerDistance.lean) · 96 public theorems · 11 definitions · 1,467 lines

Flags: 1 formalization caveat

This module develops the `L²` Cramér geometry of Borel probability measures on `ℝ` and the orthogonal categorical Cramér projection onto finite strictly increasing support grids, proved entirely under standard Lean axioms (following Harald Cramér, 1928; Gábor J. Székely, 2003; Mark Rowland, Marc G. Bellemare, Will Dabney, Rémi Munos, and Yee Whye Teh, 2018; and Marc G. Bellemare, Will Dabney, and Mark Rowland, *Distributional Reinforcement Learning*, 2023).

**Main declarations**

- `ProbabilityTheory.centeredCdf`, `ProbabilityTheory.HasFiniteCramerNorm`, `ProbabilityTheory.hasFiniteCramerNorm_of_support_Icc`: Heaviside-centered cumulative distribution profile and finite `L²` Cramér norm.
- `ProbabilityTheory.cramerDistSq`, `ProbabilityTheory.cramerDist`, `ProbabilityTheory.cramerInner`, `ProbabilityTheory.abs_cramerInner_le_mul_cramerDist`, `ProbabilityTheory.cramerDist_triangle`, `ProbabilityTheory.cramerDistSq_convexComb`, `ProbabilityTheory.cramerDistSq_convexComb_le`, `ProbabilityTheory.cramerDist_eq_zero_iff`: Cramér Hilbert geometry, convex-mixture expansion, and probability measure identifiability.
- `ProbabilityTheory.cdf_map_affine`, `ProbabilityTheory.HasFiniteCramerNorm.map_affine`, `ProbabilityTheory.cramerDistSq_map_affine`, `ProbabilityTheory.cramerDist_map_affine`: positive affine bootstrap pushforward homogeneity.
- `ProbabilityTheory.categoricalSupportMeasure`, `ProbabilityTheory.categoricalCramerCumWeight`, `ProbabilityTheory.categoricalCramerWeights`, `ProbabilityTheory.categoricalCramerProj`: finite-grid categorical laws and orthogonal Cramér projection.
- `ProbabilityTheory.cdf_categoricalCramerProj_of_mem_Ico`, `ProbabilityTheory.categoricalCramerProj_categoricalSupportMeasure`, `ProbabilityTheory.categoricalCramerProj_convexComb`, `ProbabilityTheory.categoricalCramerProj_sum_smul`, `ProbabilityTheory.cramerDistSq_categoricalCramerProj_le`, `ProbabilityTheory.cramerDistSq_pythagorean_categoricalCramerProj`, `ProbabilityTheory.integral_id_categoricalCramerProj_of_measure_compl_Icc_eq_zero`, `ProbabilityTheory.isClosedEmbedding_categoricalCenteredCdfLp`, `ProbabilityTheory.exists_tendsto_of_cauchy_cramerDist`, `ProbabilityTheory.categoricalCramerProj_dirac_of_mem_Icc`, `ProbabilityTheory.integral_id_categoricalCramerProj_dirac_ne_of_last_lt`: exact grid CDF, idempotence, mixture affinity, non-expansiveness, Pythagorean optimality, mean preservation, `L²` simplex completeness, Dirac linear interpolation, and boundary counterexample.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Székely & Rizzo 2013](https://doi.org/10.1016/j.jspi.2013.03.018), *Energy statistics: A class of statistics based on distances*; [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*


### Discrete Probability Calibration and Tie-Breaking Probability Integral Transforms

`PaperLib.Probability.Cdf.DiscreteCalibration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Cdf/DiscreteCalibration.lean) · 46 public theorems · 6 definitions · 987 lines

Flags: 1 formalization caveat

This module develops finite weighted empirical probability distributions on `ℝ`, general cumulative distribution function (CDF) super-uniform calibration, and the randomized tie-breaking probability integral transform (PIT):

1. **Discrete weighted empirical probabilities and CDFs**: `ProbabilityTheory.discreteProb`, `ProbabilityTheory.discreteCDF`, `ProbabilityTheory.discreteLeftCDF`, their normalized `PMF ℝ` realization `ProbabilityTheory.discreteWeightPMF`, and the induced Borel probability measure `ProbabilityTheory.discreteWeightMeasure`, bridged to `ProbabilityTheory.cdf` and `ProbabilityTheory.IsCdf`.
2. **General super-uniform calibration**: for any Borel probability measure `μ` on `ℝ` and any threshold `t ≥ 0`, `ProbabilityTheory.cdf_le_measureReal_le` proves `μ.real {y : ℝ | cdf μ y ≤ t} ≤ t`, specializing via `ProbabilityTheory.HasLaw` and to `ProbabilityTheory.discreteCDF_calibration_super_uniform`.
3. **Randomized tie-breaking PIT**: for any Borel probability measure `μ` on `ℝ`, `ProbabilityTheory.tieBreakPIT μ (y, u) = μ.real (Set.Iio y) + u * μ.real {y}` is measurable and has exact standard uniform law `TauCeti.Probability.uniformMeasure 0 1` under `μ.prod (TauCeti.Probability.uniformMeasure 0 1)` (`ProbabilityTheory.hasLaw_tieBreakPIT_uniformMeasure`), bridging to `MeasureTheory.pdf.IsUniform`, independent random variables via `HasLaw`, finite discrete laws, and the discrete weighted calibration sum identity.
4. **Concrete non-vacuity witnesses**: two-atom and three-atom asymmetric weighted discrete distributions exhibiting strict super-uniformity gaps (`1 / 3 < 1 / 2` and `1 / 6 < 1 / 2`) alongside exact tie-breaking uniform calibration at level `1 / 2`.

**Main declarations**

- `ProbabilityTheory.discreteProb`, `ProbabilityTheory.discreteCDF`, `ProbabilityTheory.discreteLeftCDF`: finite weighted empirical probability, CDF, and left-limit CDF on `ℝ`.
- `ProbabilityTheory.discreteWeightPMF`, `ProbabilityTheory.discreteWeightMeasure`, `ProbabilityTheory.discreteWeightMeasure_apply`, `ProbabilityTheory.cdf_discreteWeightMeasure`, `ProbabilityTheory.isCdf_discreteCDF`: normalized discrete probability mass function, Borel probability measure, and CDF bridge.
- `ProbabilityTheory.cdf_le_measureReal_le`, `ProbabilityTheory.HasLaw.measureReal_cdf_le`, `ProbabilityTheory.discreteCDF_calibration_super_uniform`: general and discrete super-uniformity calibration bounds.
- `ProbabilityTheory.tieBreakPIT`, `ProbabilityTheory.measurable_tieBreakPIT`, `ProbabilityTheory.hasLaw_tieBreakPIT_uniformMeasure`, `ProbabilityTheory.isUniform_tieBreakPIT`, `ProbabilityTheory.HasLaw.tieBreakPIT`, `ProbabilityTheory.HasLaw.isUniform_tieBreakPIT`, `ProbabilityTheory.hasLaw_tieBreakPIT_uniformMeasure_of_finset`, `ProbabilityTheory.isUniform_tieBreakPIT_of_finset`, `ProbabilityTheory.discreteCDF_calibration_tie_breaking_uniform`: randomized tie-breaking PIT measurability, exact `Uniform(0, 1)` distribution, and finite sum calibration identity.
- `ProbabilityTheory.twoAtom_discreteCalibration_witness`, `ProbabilityTheory.threeAtom_discreteCalibration_witness`: concrete discrete calibration witnesses.

**Sources**: [Nelsen 1999](https://doi.org/10.1007/978-1-4757-3076-0), *An Introduction to Copulas*; [Rüschendorf 2009](https://doi.org/10.1016/j.jspi.2009.05.030), *On the distributional transform, Sklar's theorem, and the empirical copula process*


### Univariate and Bivariate Probability Distortion Functions and Survival Duality

`PaperLib.Probability.Cdf.Distortion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Cdf/Distortion.lean) · 98 public theorems · 8 definitions · 1,004 lines

Flags: 2 formalization caveats

This module develops univariate and bivariate probability distortion functions on `[0, 1]` and `[0, 1]²`, bridged directly to `ProbabilityTheory.IsCdf` and `ProbabilityTheory.genInvCdf` from `PaperLib.Probability.Cdf.Basic` and to `ProbabilityTheory.IsCopula` and `ProbabilityTheory.Copula` from `PaperLib.Statistics.Dependence.Copula`:

1. **Univariate distortions, unit-interval quantiles, and dual survival distortions**: `IsDistortionFun`, `distortionQuantile`, `dualDistortion`, surjectivity onto `[0, 1]`, algebraic and lattice closure, `[0, 1]` order isomorphism `IsDistortionFun.orderIsoIcc`, and concavity–convexity survival duality.
2. **Distorted cumulative distribution functions and density chain rules**: `IsCdf.comp_isDistortionFun`, `IsDistortionFun.genInvCdf_comp`, survival duality, and univariate density derivative formulas.
3. **Bivariate distortions, copula characterization, and survival bivariate duality**: `bivariateRectVol`, `IsBivariateDistortion`, generalized Fréchet–Hoeffding bounds, marginal univariate distortions, exact bridges to `Copula.cdf` and `IsCopula`, `mulLogDistortion`, `survivalBivariateDistortion` bridged to `Copula.survival`, joint CDF–survival equivalence, and mixed-partial density chain rules.

**Main declarations**

- `ProbabilityTheory.IsDistortionFun`, `ProbabilityTheory.distortionQuantile`, `ProbabilityTheory.dualDistortion`, `ProbabilityTheory.IsDistortionFun.orderIsoIcc`.
- `ProbabilityTheory.IsCdf.comp_isDistortionFun`, `ProbabilityTheory.IsDistortionFun.genInvCdf_comp`, `ProbabilityTheory.hasDerivAt_distorted_cdf`, `ProbabilityTheory.hasDerivAt_distorted_survival`.
- `ProbabilityTheory.bivariateRectVol`, `ProbabilityTheory.IsBivariateDistortion`, `ProbabilityTheory.Copula.isBivariateDistortion_cdf`, `ProbabilityTheory.isCopula_restrict_iff_isBivariateDistortion`, `ProbabilityTheory.mulLogDistortion`.
- `ProbabilityTheory.survivalBivariateDistortion`, `ProbabilityTheory.Copula.survivalBivariateDistortion_cdf`, `ProbabilityTheory.hasDerivAt_deriv_distorted_joint_survival`, `ProbabilityTheory.hasDerivAt_deriv_distorted_joint_cdf`.

**Sources**: [Denneberg 1994](https://doi.org/10.1007/978-94-017-2434-0), *Non-Additive Measure and Integral*; [Wang 1996](https://doi.org/10.2143/ast.26.1.563234), *Premium Calculation by Transforming the Layer Premium Density*; [Nelsen 1999](https://doi.org/10.1007/978-1-4757-3076-0), *An Introduction to Copulas*


### Extended-Real Quantiles, Random Quantile Intervals, and Weak Continuity

`PaperLib.Probability.Cdf.ERealQuantile` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Cdf/ERealQuantile.lean) · 53 public theorems · 2 definitions · 1,091 lines

Flags: 1 formalization caveat

This module develops the extended-real lower quantile `ProbabilityTheory.erealLowerQuantile` alongside `ProbabilityTheory.erealVaR`, establishes Giry measurability across all levels `α ∈ ℝ`, proves Effros measurability and measurable selection for the quantile interval `ProbabilityTheory.quantileInterval`, proves measurability of composed threshold evaluations `P ↦ P(Ioi (T P))`, `P ↦ P(Iio (T P))`, and `P ↦ P({T P})`, and characterizes weak continuity of interior quantiles on `ProbabilityMeasure ℝ` (van der Vaart Lemma 21.2).

**Main declarations**

- `ProbabilityTheory.erealLowerQuantile`, `ProbabilityTheory.erealLowerQuantile_le_coe_iff`, `ProbabilityTheory.coe_lt_erealLowerQuantile_iff`, `ProbabilityTheory.erealLowerQuantile_eq_quantile`, `ProbabilityTheory.erealLowerQuantile_one_eq_essSup`, `ProbabilityTheory.erealLowerQuantile_le_erealVaR`, `ProbabilityTheory.continuousWithinAt_Iic_erealLowerQuantile`: extended-real lower quantile, Galois characterizations, `Measure.quantile` bridge, essential-supremum endpoint, and left-continuity.
- `ProbabilityTheory.measurable_erealLowerQuantile`, `ProbabilityTheory.measurable_erealVaR`: Giry measurability of extended-real lower and upper quantiles on `ProbabilityMeasure ℝ` for every level `α ∈ ℝ`.
- `ProbabilityTheory.quantileInterval`, `ProbabilityTheory.isEffrosMeasurable_quantileInterval`, `ProbabilityTheory.isEffrosMeasurable_quantileInterval_kernel`, `ProbabilityTheory.exists_everywhereMeasurableSelection_quantileInterval_kernel`: the closed quantile interval `[q_α⁻, q_α⁺]`, its Effros measurability, and measurable selection.
- `ProbabilityTheory.measurable_measureReal_Ioi_subtype`, `ProbabilityTheory.measurable_measureReal_Iio_subtype`, `ProbabilityTheory.measurable_measureReal_singleton_subtype`, `ProbabilityTheory.measurable_measureReal_Ici_subtype`, `ProbabilityTheory.measurable_measureReal_Iic_subtype`: measurability of composed threshold evaluations along measurable `ℝ`-valued threshold functionals on trace Giry spaces `𝒫` and general measurable families.
- `MeasureTheory.ProbabilityMeasure.continuousAt_quantile_iff_eq_upperQuantile`, `MeasureTheory.ProbabilityMeasure.continuousAt_upperQuantile_iff_eq_quantile`, `MeasureTheory.Measure.continuousAt_quantile_iff_eq_upperQuantile`, `MeasureTheory.ProbabilityMeasure.tfae_continuousAt_quantile`: weak continuity characterization for interior quantiles together with Gaussian, symmetric Bernoulli, and continuous-CDF plateau witnesses.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Embrechts & Hofert 2013](https://doi.org/10.1007/s00186-013-0436-7), *A note on generalized inverses*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*


### Exponential Quantiles and Exponential-Weight Change of Variables

`PaperLib.Probability.Cdf.ExponentialQuantile` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Cdf/ExponentialQuantile.lean) · 43 public theorems · 1 definitions · 861 lines

This module develops the exponential quantile function `ProbabilityTheory.expQuantile` of a real-valued random variable `Y : Ω → ℝ` under a measure `μ : Measure Ω`, defined at level `D : ℝ` as the `(1 - Real.exp (-D))`-quantile of the pushforward law of `|Y|`: `expQuantile μ Y D = (μ.map (fun ω ↦ |Y ω|)).quantile (1 - Real.exp (-D))`.

**Main declarations**

- `ProbabilityTheory.expQuantile`, `ProbabilityTheory.expQuantile_def`, `ProbabilityTheory.expQuantile_eq_quantile_abs`, `ProbabilityTheory.expQuantile_of_nonpos`: definition, unfolding identities, and vanishing at nonpositive levels.
- `ProbabilityTheory.expQuantile_eq_sInf`, `ProbabilityTheory.expQuantile_le_iff`, `ProbabilityTheory.lt_expQuantile_iff`, `ProbabilityTheory.expQuantile_nonneg`, `ProbabilityTheory.monotoneOn_expQuantile`, `ProbabilityTheory.expQuantile_mono`, `ProbabilityTheory.monotone_expQuantile`, `ProbabilityTheory.measurable_expQuantile`: infimum representation, Galois characterization, nonnegativity, monotonicity, and measurability.
- `ProbabilityTheory.measureReal_abs_le_expQuantile`, `ProbabilityTheory.measureReal_abs_gt_le_exp_neg`, `ProbabilityTheory.expQuantile_le_of_measureReal_abs_gt_le`, `ProbabilityTheory.lt_expQuantile_of_measureReal_abs_le_lt`, `ProbabilityTheory.le_expQuantile_of_measureReal_abs_le_lt`: tail probability bounds and sufficient comparison criteria.
- `ProbabilityTheory.expQuantile_congr_ae`, `ProbabilityTheory.expQuantile_congr_identDistrib`, `ProbabilityTheory.expQuantile_abs`, `ProbabilityTheory.expQuantile_neg`, `ProbabilityTheory.expQuantile_const`, `ProbabilityTheory.expQuantile_zero`, `ProbabilityTheory.expQuantile_const_mul`, `ProbabilityTheory.expQuantile_pow`, `ProbabilityTheory.expQuantile_abs_rpow`, `ProbabilityTheory.expQuantile_rpow`, `ProbabilityTheory.expQuantile_mono_ae`: congruence, invariance, scaling, and power identities.
- `ProbabilityTheory.expMeasure_one_eq_withDensity_Ioi`, `ProbabilityTheory.measurePreserving_one_sub_exp_neg`, `ProbabilityTheory.measurePreserving_expQuantile`, `ProbabilityTheory.measurePreserving_expQuantile_withDensity`, `ProbabilityTheory.integrable_expQuantile_expMeasure_iff`, `ProbabilityTheory.integrableOn_exp_neg_mul_expQuantile_iff`, `ProbabilityTheory.integral_expQuantile_expMeasure`, `ProbabilityTheory.setIntegral_exp_neg_mul_expQuantile`, `ProbabilityTheory.integral_comp_expQuantile_expMeasure`, `ProbabilityTheory.setIntegral_exp_neg_smul_expQuantile`, `ProbabilityTheory.setIntegral_quantile_abs_eq_integral_abs`, `ProbabilityTheory.lintegral_exp_neg_mul_expQuantile`: exponential-measure pushforward and change-of-variables integral bridges.
- `ProbabilityTheory.expQuantile_id_rademacherMeasure`, `ProbabilityTheory.expQuantile_id_expMeasure`, `ProbabilityTheory.expQuantile_id_expMeasure_one`, `ProbabilityTheory.exists_strict_mono_expQuantile`: Rademacher, exponential, and discrete two-level jump witnesses.

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*


### Gil–Pelaez Characteristic Function Inversion Theorem

`PaperLib.Probability.Cdf.GilPelaez` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Cdf/GilPelaez.lean) · 31 public theorems · 1 definitions · 636 lines

This module formalizes Gil–Pelaez's inversion theorem recovering the symmetric cumulative distribution function of a real probability measure from its characteristic function, together with the uniform oscillatory Dirichlet integral estimate, continuity-point CDF recovery, positive-support logarithmic specialization via imaginary powers, and concrete atomic and exponential examples.

**Main declarations**

- `MeasureTheory.abs_integral_sin_mul_div_le`, `MeasureTheory.intervalIntegrable_sin_mul_div`, `MeasureTheory.tendsto_integral_sin_mul_div_Ioc_atTop_nhds_zero`: uniform truncated oscillatory Dirichlet bound and two-parameter improper limit.
- `ProbabilityTheory.gilPelaezSymmetricCdf`, `ProbabilityTheory.gilPelaezSymmetricCdf_def`, `ProbabilityTheory.gilPelaezSymmetricCdf_apply`, `ProbabilityTheory.gilPelaezSymmetricCdf_eq_cdf_of_continuousAt`: symmetric CDF and its API.
- `MeasureTheory.integral_im_exp_charFun_div_eq`, `MeasureTheory.tendsto_integral_im_exp_charFun_div`, `ProbabilityTheory.tendsto_gilPelaez_inversion`, `ProbabilityTheory.tendsto_gilPelaez_inversion_atTop`, `ProbabilityTheory.tendsto_gilPelaez_cdf_of_continuousAt`: Fubini identity and Gil–Pelaez characteristic function inversion.
- `ProbabilityTheory.charFun_map_log_eq_integral_cpow`, `ProbabilityTheory.tendsto_gilPelaez_rpow_of_pos`, `ProbabilityTheory.tendsto_gilPelaez_rpow_cdf_of_continuousAt`: positive-support imaginary-power inversion.
- `ProbabilityTheory.gilPelaezSymmetricCdf_dirac_zero`, `ProbabilityTheory.gilPelaezSymmetricCdf_dirac_zero_ne_cdf`, `ProbabilityTheory.not_isCdf_gilPelaezSymmetricCdf_dirac`, `ProbabilityTheory.tendsto_gilPelaez_rpow_expMeasure`: atomic and exponential examples.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Gil-Pelaez 1951](https://doi.org/10.1093/biomet/38.3-4.481), *Note on the Inversion Theorem*


### Rüschendorf's Randomized Probability Integral Transform on the Real Line

`PaperLib.Probability.Cdf.IntegralTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Cdf/IntegralTransform.lean) · 25 public theorems · 1 definitions · 711 lines

When a real Borel probability measure `ν` possesses atoms, its cumulative distribution function `cdf ν` jumps across `(Function.leftLim (cdf ν) x, cdf ν x)` at each atom `x`, preventing the deterministic pushforward `X ↦ cdf ν (X)` from being uniform on `(0, 1]`. Rüschendorf's randomized probability integral transform (or distributional transform)

**Main declarations**

- `ProbabilityTheory.ae_mem_Icc_uniformMeasure_zero_one`, `ProbabilityTheory.measureReal_Iic_uniformMeasure_zero_one_of_mem_Icc`: bridges for the standard uniform law `TauCeti.Probability.uniformMeasure 0 1`.
- `ProbabilityTheory.cdfIntegralTransform`: Rüschendorf's randomized probability integral transform `u * F x + (1 - u) * Function.leftLim F x`.
- `ProbabilityTheory.measurable_cdfIntegralTransform_of_monotone`, `ProbabilityTheory.measurable_cdfIntegralTransform_cdf`, `ProbabilityTheory.leftLim_le_cdfIntegralTransform`, `ProbabilityTheory.cdfIntegralTransform_le_apply`, `ProbabilityTheory.cdfIntegralTransform_cdf_mem_Icc`: Borel measurability and range bounds.
- `ProbabilityTheory.cdfIntegralTransform_le_of_le`, `ProbabilityTheory.cdfIntegralTransform_le_iff_of_strictMono`, `ProbabilityTheory.eq_of_cdfIntegralTransform_le_of_lt`, `ProbabilityTheory.exists_cdf_plateau_cdfIntegralTransform_le_and_gt`: deterministic sublevel properties and two-atom plateau counterexample.
- `ProbabilityTheory.ae_forall_le_iff_cdfIntegralTransform_le_of_ae_mem_Ioo`, `ProbabilityTheory.ae_forall_le_iff_cdfIntegralTransform_le`: simultaneous almost-sure sublevel preservation across all thresholds `b : ℝ` without independence.
- `ProbabilityTheory.measureReal_le_and_cdfIntegralTransform_le`, `ProbabilityTheory.measureReal_cdfIntegralTransform_le`, `ProbabilityTheory.hasLaw_cdfIntegralTransform`, `ProbabilityTheory.cdfIntegralTransform_cdf_dirac`, `ProbabilityTheory.hasLaw_cdfIntegralTransform_dirac`, `ProbabilityTheory.hasLaw_cdfIntegralTransform_dirac_prod`: Rüschendorf's uniformity theorem and purely atomic Dirac benchmarks.

**Sources**: [Nelsen 1999](https://doi.org/10.1007/978-1-4757-3076-0), *An Introduction to Copulas*; [Rüschendorf 2009](https://doi.org/10.1016/j.jspi.2009.05.030), *On the distributional transform, Sklar's theorem, and the empirical copula process*


### General and Partition-Conditional Probability Integral Transforms

`PaperLib.Probability.Cdf.IntegralTransformExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Cdf/IntegralTransformExt.lean) · 19 public theorems · 1 definitions · 383 lines

This module develops probability integral transform (PIT) super-uniformity for arbitrary (possibly atomic) real probability measures and countable measurable partitions:

1. **General and positive-mass conditional PIT**: `MeasureTheory.Measure.measure_cdf_le_le` (building on `MeasureTheory.Measure.measureReal_cdf_le_le` from `PaperLib.Statistics.InferentialModel.Possibility`), atomless equality (`MeasureTheory.Measure.measureReal_cdf_le_eq_of_noAtoms`), random-variable and positive-mass conditional PIT (`ProbabilityTheory.measureReal_cdf_map_le_le`, `ProbabilityTheory.measureReal_cond_cdf_map_le_le`), plus `gaussianReal 0 1` equality and `Measure.dirac 0` strict-inequality witnesses.
2. **Countable-partition CDF p-values**: `ProbabilityTheory.partitionCdfPValue` with cellwise evaluation, bounds in `[0, 1]`, measurability (`ProbabilityTheory.measurable_partitionCdfPValue`, `ProbabilityTheory.aemeasurable_partitionCdfPValue`), per-cell super-uniformity, conditional expectation formula and super-uniformity given `MeasurableSpace.generateFrom (Set.range R)`, and marginal super-uniformity.

**Main declarations**

- `MeasureTheory.Measure.measure_cdf_le_le`, `MeasureTheory.Measure.measureReal_cdf_le_eq_of_noAtoms`, `MeasureTheory.Measure.measureReal_cdf_gaussianReal_zero_one_le_eq`, `MeasureTheory.Measure.measureReal_cdf_dirac_zero_le_one_half`, `MeasureTheory.Measure.measureReal_cdf_dirac_zero_le_lt_one_half`.
- `ProbabilityTheory.measure_cdf_map_le_le`, `ProbabilityTheory.measureReal_cdf_map_le_le`, `ProbabilityTheory.measureReal_cond_cdf_map_le_le`, `ProbabilityTheory.partitionCdfPValue`, `ProbabilityTheory.measurable_partitionCdfPValue`, `ProbabilityTheory.aemeasurable_partitionCdfPValue`, `ProbabilityTheory.measureReal_cond_partitionCdfPValue_le`, `ProbabilityTheory.condExp_partitionCdfPValue_ae_eq`, `ProbabilityTheory.condExp_partitionCdfPValue_le`, `ProbabilityTheory.measureReal_partitionCdfPValue_le`.

**Sources**: [Shorack & Wellner 2009](https://doi.org/10.1137/1.9780898719017), *Empirical Processes with Applications to Statistics*; [Vovk & Wang 2020](https://doi.org/10.1093/biomet/asaa027), *Combining p-values via averaging*; [Rüschendorf 2009](https://doi.org/10.1016/j.jspi.2009.05.030), *On the distributional transform, Sklar's theorem, and the empirical copula process*


### Right-Continuous Bounded-Variation Functions and Hahn–Jordan Decompositions

`PaperLib.Probability.Cdf.IsRightContBVZeroAtBot.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Cdf/IsRightContBVZeroAtBot/Basic.lean) · 95 public theorems · 10 definitions · 836 lines

This module develops the real-analytic and signed-measure interface for right-continuous functions $G : \mathbb{R} \to \mathbb{R}$ of globally bounded variation on $\mathbb{R}$ vanishing at $-\infty$, proved unconditionally under standard Lean axioms:

1. **Class `PaperLib.ProbabilityTheory.IsRightContBVZeroAtBot` and limits at $+\infty$**: right-hand limits `limAtTop`, vector-space closure (`zero`, `add`, `neg`, `sub`, `const_mul`), embedding of `ProbabilityTheory.IsCdf` (`isRightContBVZeroAtBot_of_isCdf`), Borel measurability (`IsRightContBVZeroAtBot.measurable`), and uniqueness from agreement on dense or co-countable subsets (`eq_of_eqOn_dense`, `eq_of_countable_compl`).
2. **Degenerate step distribution functions**: `PaperLib.ProbabilityTheory.stepCdf` coinciding with `ProbabilityTheory.cdf (Measure.dirac a)`, indicator evaluation (`stepCdf_apply_eq_ite`, `stepCdf_of_le`, `stepCdf_of_lt`), measurability, and CDF/BV membership.
3. **Signed Lebesgue–Stieltjes measures and variation functionals**: `signedStieltjesMeasure`, `totalVariationReal`, `prefixVariationReal`, interval evaluations on $(a, b]$, $(-\infty, x]$, and $\mathbb{R}$, linearity, variation bridges to `MeasureTheory.SignedMeasure.variation`, uniform pointwise bounds, monotonicity and $+\infty$-limit of `prefixVariationReal`, and positive `StieltjesFunction` compatibility for monotone functions.
4. **Monotone decompositions and Hahn–Jordan cumulative components**: `IsMonotoneBVDecomp`, total-variation upper bound (`IsMonotoneBVDecomp.totalVariationReal_le`), `hahnJordanPos`, `hahnJordanNeg`, decomposition identities, signed-measure identification, and non-monotone and constant-function separation results.

**Main definitions**

- `PaperLib.ProbabilityTheory.limAtTop`: limit at $+\infty$ of $G : \mathbb{R} \to \mathbb{R}$ via `Filter.limUnder Filter.atTop`.
- `PaperLib.ProbabilityTheory.IsRightContBVZeroAtBot`: class of right-continuous functions of bounded variation on $\mathbb{R}$ vanishing at $-\infty$.
- `PaperLib.ProbabilityTheory.stepCdf`: degenerate Heaviside step distribution function at $a \in \mathbb{R}$.
- `PaperLib.ProbabilityTheory.signedStieltjesMeasure`: signed Lebesgue–Stieltjes Borel measure associated with a bounded-variation function on $\mathbb{R}$.
- `PaperLib.ProbabilityTheory.totalVariationReal`, `PaperLib.ProbabilityTheory.prefixVariationReal`: real-valued total variation on $\mathbb{R}$ and prefix variation on $(-\infty, x]$.
- `PaperLib.ProbabilityTheory.IsMonotoneBVDecomp`, `PaperLib.ProbabilityTheory.hahnJordanPos`, `PaperLib.ProbabilityTheory.hahnJordanNeg`: monotone decompositions in `IsRightContBVZeroAtBot` and canonical Hahn–Jordan cumulative components.

**Main results**

- `PaperLib.ProbabilityTheory.isRightContBVZeroAtBot_iff`, `PaperLib.ProbabilityTheory.IsRightContBVZeroAtBot.tendsto_limAtTop`, `PaperLib.ProbabilityTheory.isRightContBVZeroAtBot_of_isCdf`, `PaperLib.ProbabilityTheory.IsRightContBVZeroAtBot.eq_of_eqOn_dense`, `PaperLib.ProbabilityTheory.IsRightContBVZeroAtBot.eq_of_countable_compl`: structural API, vector-space closure, CDF embedding, and dense/co-countable uniqueness.
- `PaperLib.ProbabilityTheory.stepCdf_apply_eq_ite`, `PaperLib.ProbabilityTheory.isCdf_stepCdf`, `PaperLib.ProbabilityTheory.isRightContBVZeroAtBot_stepCdf`: indicator formula and regularity of degenerate Dirac step CDFs.
- `PaperLib.ProbabilityTheory.signedStieltjesMeasure_Ioc`, `PaperLib.ProbabilityTheory.signedStieltjesMeasure_Iic`, `PaperLib.ProbabilityTheory.signedStieltjesMeasure_univ`, `PaperLib.ProbabilityTheory.IsRightContBVZeroAtBot.eq_of_signedStieltjesMeasure_eq`, `PaperLib.ProbabilityTheory.variation_signedStieltjesMeasure_Iic`, `PaperLib.ProbabilityTheory.variation_signedStieltjesMeasure_univ`, `PaperLib.ProbabilityTheory.IsRightContBVZeroAtBot.bv_prefixVariationReal`, `PaperLib.ProbabilityTheory.signedStieltjesMeasure_eq_stieltjesMeasure_of_monotone`: Lebesgue–Stieltjes evaluations, uniqueness, variation-measure bridges, and Stieltjes compatibility.
- `PaperLib.ProbabilityTheory.IsMonotoneBVDecomp.totalVariationReal_le`, `PaperLib.ProbabilityTheory.IsRightContBVZeroAtBot.eq_hahnJordanPos_sub_hahnJordanNeg`, `PaperLib.ProbabilityTheory .IsRightContBVZeroAtBot.prefixVariationReal_eq_hahnJordanPos_add_hahnJordanNeg`, `PaperLib.ProbabilityTheory.IsRightContBVZeroAtBot.isMonotoneBVDecomp_hahnJordan`, `PaperLib.ProbabilityTheory.IsRightContBVZeroAtBot.signedStieltjesMeasure_hahnJordanPos`, `PaperLib.ProbabilityTheory.IsRightContBVZeroAtBot.signedStieltjesMeasure_hahnJordanNeg`, `PaperLib.ProbabilityTheory.IsRightContBVZeroAtBot.measurable`: Hahn–Jordan decomposition in `IsRightContBVZeroAtBot`, Borel measurability, and separation theorems.

**Sources**: [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Cohn 2013](https://doi.org/10.1007/978-1-4614-6956-8), *Measure Theory*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Gaussian Kolmogorov–Smirnov Comparison, Location Mixtures, and Lévy Concentration

`PaperLib.Probability.Cdf.KolmogorovGaussian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Cdf/KolmogorovGaussian.lean) · 27 public theorems · 1 definitions · 973 lines

This module develops quantitative Kolmogorov–Smirnov comparison inequalities for Gaussian laws and Gaussian location mixtures together with the classical Lévy concentration function on `ℝ`:

1. **Affine invariance and Gaussian Kolmogorov–Smirnov comparison**: exact invariance of `ProbabilityTheory.kolmogorovSmirnovDist` under translations `x ↦ x + b` and positive affine maps `x ↦ a * x + b` (`0 < a`), same-variance mean-shift bound `|μ₁ - μ₂| / (√(2 * π) * σ)`, two-parameter Gaussian comparison `(|μ₁ - μ₂| + |σ₁ - σ₂|) / max σ₁ σ₂` (including singular zero-variance boundaries), and centered variance-difference comparison `|v₁ - v₂| / max v₁ v₂`.
2. **Gaussian location mixtures and mixture-disintegration KS triangle inequality**: second-order Taylor comparison for convolutions `μ.conv (gaussianReal 0 ⟨σ ^ 2, _⟩)` against `gaussianReal 0 ⟨σ ^ 2, _⟩` in both measure-level (`∫ y, y ^ 2 ∂μ / (2 * √(2 * π * exp 1) * σ²)`) and random-variable forms (centered and uncentered with variance), plus a general disintegration inequality bounding `kolmogorovSmirnovDist μ₁ μ₂` by `∫ ω, kolmogorovSmirnovDist (κ₁ ω) (κ₂ ω) ∂P` whenever `cdf μ₁` and `cdf μ₂` average `cdf (κ₁ ω)` and `cdf (κ₂ ω)` under `P`.
3. **Lévy concentration function and KS–Lévy transfer**: `ProbabilityTheory.levyConcentrationIcc` defined as `sSup (Set.range fun x ↦ μ.real (Set.Icc x (x + ε)))`, its order, range, translation-invariance, and singleton-mass API, the atom-mass KS bound `μ.real {x} ≤ 2 * kolmogorovSmirnovDist μ ν` against atomless `ν`, the Gaussian concentration bound `ε / (√(2 * π) * σ)`, and the KS-to-Lévy bridge `levyConcentrationIcc μ ε ≤ levyConcentrationIcc ν ε + 2 * kolmogorovSmirnovDist μ ν`.

**Main definitions**

- `ProbabilityTheory.levyConcentrationIcc`: the Lévy concentration function `sup_{x ∈ ℝ} μ.real [x, x + ε]` of a Borel measure on `ℝ`.

**Main results**

- `ProbabilityTheory.kolmogorovSmirnovDist_map_affine`, `ProbabilityTheory.kolmogorovSmirnovDist_map_add_const`: positive affine and translation invariance of `kolmogorovSmirnovDist`.
- `ProbabilityTheory.kolmogorovSmirnovDist_gaussianReal_mean_le`, `ProbabilityTheory.kolmogorovSmirnovDist_gaussianReal_le`, `ProbabilityTheory.kolmogorovSmirnovDist_gaussianReal_zero_le_variance_diff`: quantitative Kolmogorov–Smirnov comparison bounds between real Gaussian laws.
- `ProbabilityTheory.kolmogorovSmirnovDist_conv_gaussianReal_le_of_mean_zero`, `ProbabilityTheory.kolmogorovSmirnovDist_conv_gaussianReal_le_of_integral_eq_zero`, `ProbabilityTheory.kolmogorovSmirnovDist_conv_gaussianReal_le`: second-order Kolmogorov–Smirnov bounds for Gaussian location mixtures.
- `ProbabilityTheory.kolmogorovSmirnovDist_le_integral_of_cdf_eq_integral`, `ProbabilityTheory.kolmogorovSmirnovDist_le_integral_gaussianReal_of_cdf_eq_integral`: mixture-disintegration Kolmogorov–Smirnov triangle inequalities.
- `ProbabilityTheory.measureReal_singleton_le_two_mul_kolmogorovSmirnovDist_of_noAtoms`, `ProbabilityTheory.levyConcentrationIcc_gaussianReal_le`, `ProbabilityTheory.levyConcentrationIcc_le_add_two_mul_kolmogorovSmirnovDist`, `ProbabilityTheory.levyConcentrationIcc_le_gaussianReal_add_two_mul_kolmogorovSmirnovDist`: atom-mass and Gaussian Lévy concentration bounds and Kolmogorov–Smirnov transfer.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Petrov 1975](https://doi.org/10.1007/978-3-642-65809-9), *Sums of Independent Random Variables*; [Bhattacharya & Ranga Rao 2010](https://doi.org/10.1137/1.9780898719895), *Normal Approximation and Asymptotic Expansions*


### Dini–Pólya Uniform Convergence, Lattice Oscillation Upgrades, and Sub-Exponential Test Functions

`PaperLib.Probability.Cdf.LatticeOscillation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Cdf/LatticeOscillation.lean) · 42 public theorems · 2 definitions · 867 lines

This module establishes deterministic uniform-convergence upgrades and test-function classes for cumulative distribution functions, survival functions, and extreme-value laws on `ℤ` with oscillating real centring shifts:

1. **Dini–Pólya Uniform Grid and Uniform Convergence on `ℝ`**: `ProbabilityTheory.exists_monotone_uniform_grid` constructs a finite grid `Fin (m + 2) → ℝ` upgrading gridwise closeness of bounded monotone functions to global `2 * η` closeness on `ℝ`, yielding uniform and supremum-norm convergence along arbitrary filters.
2. **Lattice Floor and Ceiling Oscillation Upgrades and Counterexamples**: compact integer-grid supremum reduction (`ProbabilityTheory.sSup_Icc_nat_floor_osc_eq_int`), its failure at the non-integer cutoff `3 / 5` (`ProbabilityTheory.exists_sSup_Icc_floor_osc_gt_int`), `ℤ`-to-`ℝ` floor and ceiling oscillation upgrades, and the ceiling-versus-floor jump obstruction.
3. **Piecewise-Continuous Functions and Sub-Exponential Growth**: `ProbabilityTheory.IsPiecewiseContinuous` and `ProbabilityTheory.HasSubexpGrowthRate`, Borel and `μ`-almost-everywhere strong measurability, half-line indicators, global exponential envelopes, and rate monotonicity.

**Main declarations**

- `ProbabilityTheory.exists_monotone_uniform_grid`, `ProbabilityTheory.tendstoUniformly_of_monotone_tendsto`, `ProbabilityTheory.tendsto_sSup_abs_sub_of_monotone_tendsto`, `ProbabilityTheory.tendstoUniformly_of_antitone_tendsto`, `ProbabilityTheory.tendsto_sSup_abs_sub_of_antitone_tendsto`
- `ProbabilityTheory.cast_floor_add_sub_eq`, `ProbabilityTheory.floor_add_eq_on_shifted_Ico`, `ProbabilityTheory.sSup_Icc_nat_floor_osc_eq_int`, `ProbabilityTheory.exists_sSup_Icc_floor_osc_gt_int`, `ProbabilityTheory.tendsto_sSup_floor_osc_of_monotone`, `ProbabilityTheory.tendsto_sSup_ceil_osc_of_antitone`, `ProbabilityTheory.tendsto_sSup_floor_add_one_osc_of_antitone`, `ProbabilityTheory.abs_sub_succ_le_two_mul_sSup_ceil_osc`
- `ProbabilityTheory.IsPiecewiseContinuous`, `ProbabilityTheory.IsPiecewiseContinuous.measurable`, `ProbabilityTheory.IsPiecewiseContinuous.aestronglyMeasurable`, `ProbabilityTheory.HasSubexpGrowthRate`, `ProbabilityTheory.IsPiecewiseContinuous.exists_abs_le_mul_exp`, `ProbabilityTheory.HasSubexpGrowthRate.mono`

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Bhattacharya & Ranga Rao 2010](https://doi.org/10.1137/1.9780898719895), *Normal Approximation and Asymptotic Expansions*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*


### Lévy Distance and Symmetric Bernoulli Reference Law

`PaperLib.Probability.Cdf.LevyDistance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Cdf/LevyDistance.lean) · 30 public theorems · 3 definitions · 625 lines

This module introduces the classical Lévy distance `ProbabilityTheory.levyDist` between real Borel probability measures and the symmetric Bernoulli distribution `ProbabilityTheory.symBernoulli`, together with metric properties, translation stability, Strassen-type coupling bounds, two-window concentration inequalities, and tail/atom lower bounds relative to `symBernoulli`.

**Main declarations**

- `ProbabilityTheory.levyDist`: the Lévy distance `L(μ, ν) = inf {ε > 0 | ∀ x, cdf μ (x - ε) - ε ≤ cdf ν x ∧ cdf ν x ≤ cdf μ (x + ε) + ε}`.
- `ProbabilityTheory.levyDist_nonneg`, `ProbabilityTheory.levyDist_le_one`, `ProbabilityTheory.levyDist_self`, `ProbabilityTheory.levyDist_symm`, `ProbabilityTheory.levyDist_triangle`, `ProbabilityTheory.levyDist_eq_zero_iff`: the metric axioms for `levyDist` on real Borel probability measures.
- `ProbabilityTheory.levyDist_le_iff_of_pos`, `ProbabilityTheory.levyDist_le_of_forall_cdf`, `ProbabilityTheory.cdf_sub_le_cdf_add_of_levyDist_lt`, `ProbabilityTheory.cdf_le_cdf_add_of_levyDist_lt`: order characterizations of `levyDist`.
- `ProbabilityTheory.levyDist_map_add_const_le`, `ProbabilityTheory.levyDist_map_add_const_right_le`: translation stability under deterministic shifts `x ↦ x + a`.
- `ProbabilityTheory.levyDist_le_of_coupling`: Strassen-type upper bound from a coupling on `ℝ × ℝ`.
- `ProbabilityTheory.symBernoulli`: the symmetric Bernoulli law `(1 / 2) • δ(-1) + (1 / 2) • δ(1)`.
- `ProbabilityTheory.levyDist_symBernoulli_le_of_window_mass`: two-window concentration bound `μ([±1 - y, ±1 + y]) ≥ 1 / 2 - δ → L(μ, b) ≤ max y (2 * δ)`.
- `ProbabilityTheory.min_le_levyDist_symBernoulli_of_Ioi`, `ProbabilityTheory.min_le_levyDist_symBernoulli_of_Iic`, `ProbabilityTheory.min_le_levyDist_symBernoulli_of_half_sub_Iic`, `ProbabilityTheory.min_le_levyDist_symBernoulli_of_Iic_sub_half`, `ProbabilityTheory.min_le_levyDist_symBernoulli_of_atom_gt_one`: lower bounds on `L(μ, b)` from tail masses, sublevel gaps, or isolated atoms away from `±1`.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Petrov 1975](https://doi.org/10.1007/978-3-642-65809-9), *Sums of Independent Random Variables*; [Strassen 1965](https://doi.org/10.1214/aoms/1177700153), *The Existence of Probability Measures with Given Marginals*


### Extended-Real Quantiles, Lévy Gauge, and Squared-CDF Bounds

`PaperLib.Probability.Cdf.LevyGauge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Cdf/LevyGauge.lean) · 37 public theorems · 3 definitions · 1,003 lines

Flags: 1 formalization caveat

This module develops extended-real generalized inverse quantiles `ProbabilityTheory.erQuantile`, the Lévy gauge `ProbabilityTheory.levyGauge` at horizontal tolerance `δ ≥ 0`, its metric-like properties and exact bridge to `ProbabilityTheory.levyDist`, the quantile perturbation inequality `ProbabilityTheory.erQuantile_comp_le_levyGauge`, $L^2$-to-Lévy-gauge integral bounds, and expected integrated indicator-difference bounds on Borel sets.

**Main declarations**

- `ProbabilityTheory.erQuantile`: extended-real lower quantile `inf {x ∈ ℝ | α ≤ F x}` in `EReal` for all `α ∈ ℝ`, bridged to `ProbabilityTheory.genInvCdf` and `Measure.quantile`.
- `ProbabilityTheory.erQuantile_le_coe_iff`, `ProbabilityTheory.coe_lt_erQuantile_iff`, `ProbabilityTheory.leftLim_apply_erQuantile_le`, `ProbabilityTheory.le_apply_erQuantile`: unconditional Galois connection and left-limit bracket for cumulative distribution functions.
- `ProbabilityTheory.levyGauge`: horizontal-tolerance Lévy gauge `L_δ(F, G)` on `ℝ → ℝ`, with infimum attainment, symmetry, antitonicity, right-continuity, supremum form, triangle inequality, bridge to `ProbabilityTheory.levyDist`, and positive scaling invariance.
- `ProbabilityTheory.erQuantile_comp_le_levyGauge`: two-sided quantile perturbation inequality in `EReal` valid for all `α ∈ ℝ` and `δ ≥ 0`.
- `ProbabilityTheory.levyGauge_sq_le_div_lintegral`, `ProbabilityTheory.levyGauge_sq_le_div_integral`, `ProbabilityTheory.levyGauge_le_add_sqrt_setIntegral`: global and localized $L^2$-to-Lévy-gauge bounds.
- `ProbabilityTheory.lintegral_abs_indicator_le_min`, `ProbabilityTheory.setIntegral_integral_abs_indicator_le_min`, `ProbabilityTheory.integral_integral_abs_indicator_eq`: expected integrated indicator-difference lemmas (extended nonnegative, finite-Lebesgue-set Bochner, and global $L^1$ forms).

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Zolotarev 1978](https://doi.org/10.1137/1122056), *Ideal Metrics in the Problem of Approximating Distributions of Sums of Independent Random Variables*; [Embrechts & Hofert 2013](https://doi.org/10.1007/s00186-013-0436-7), *A note on generalized inverses*; [Petrov 1975](https://doi.org/10.1007/978-3-642-65809-9), *Sums of Independent Random Variables*


### Zolotarev Smoothing Inequality and Cauchy-Transform Lévy Distance Bound

`PaperLib.Probability.Cdf.LevySmoothing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Cdf/LevySmoothing.lean) · 25 public theorems · 1 definitions · 558 lines

This module develops Zolotarev's convolution smoothing inequality for the Lévy distance `ProbabilityTheory.levyDist`, compares `levyDist` against the Kolmogorov–Smirnov distance `ProbabilityTheory.kolmogorovSmirnovDist`, connects the imaginary part of the Cauchy transform `PaperLib.ProbabilityTheory.cauchyTransform` to the Lebesgue density and cumulative distribution function of the Cauchy-smoothed measure `ProbabilityTheory.cauchySmoothedMeasure`, and derives the quantitative Cauchy-transform upper bound for `levyDist`.

**Main declarations**

- `ProbabilityTheory.cdf_sub_sub_one_sub_cdf_le_cdf_conv`, `ProbabilityTheory.cdf_conv_le_cdf_add_add_cdf_neg`: two-sided tail bounds for the cumulative distribution function of an additive convolution `μ ∗ γ`.
- `ProbabilityTheory.levyDist_le_conv_add`: Zolotarev's smoothing inequality `levyDist μ ν ≤ levyDist (μ ∗ γ) (ν ∗ γ) + max (2 * δ) (1 - cdf γ δ + cdf γ (-δ))`.
- `ProbabilityTheory.levyDist_le_of_forall_abs_cdf_sub_le`, `ProbabilityTheory.levyDist_le_kolmogorovSmirnovDist`, `ProbabilityTheory.levyDist_le_kolmogorov`: upper bounds on `levyDist` via the Kolmogorov supremum distance.
- `ProbabilityTheory.one_sub_cdf_cauchyMeasure_le`, `ProbabilityTheory.cdf_cauchyMeasure_neg_le`: `ε / (π δ)` tail bounds for centered Cauchy laws.
- `ProbabilityTheory.cauchySmoothedMeasure`: the Cauchy-smoothed measure `μ ∗ cauchyMeasure 0 ε.toNNReal`, with `IsProbabilityMeasure`, Dirac/Cauchy evaluations, and Lebesgue density representation `ProbabilityTheory.cauchySmoothedMeasure_eq_withDensity`.
- `ProbabilityTheory.neg_im_cauchyTransform_div_pi_nonneg`, `ProbabilityTheory.integrable_neg_im_cauchyTransform_div_pi`, `ProbabilityTheory.integral_neg_im_cauchyTransform_div_pi`, `ProbabilityTheory.setIntegral_Iic_neg_im_cauchyTransform_div_pi`: nonnegativity, integrability, unit mass, and left half-line integral evaluation of `t ↦ -(cauchyTransform μ (t + ε * I)).im / Real.pi`.
- `ProbabilityTheory.levyDist_le_add_integral_cauchyTransform`: quantitative Cauchy-transform smoothing bound `levyDist μ ν ≤ 2 * √(ε / Real.pi) + (1 / Real.pi) * ∫ t, ‖Im G_μ(t + i ε) - Im G_ν(t + i ε)‖`.

**Sources**: [Petrov 1975](https://doi.org/10.1007/978-3-642-65809-9), *Sums of Independent Random Variables*; [Zolotarev 1986](https://doi.org/10.1090/mmono/065), *One-Dimensional Stable Distributions*; [Zolotarev 1978](https://doi.org/10.1137/1122056), *Ideal Metrics in the Problem of Approximating Distributions of Sums of Independent Random Variables*


### Log-Concave Cumulative Distribution Functions and Reverse Hazard Rates

`PaperLib.Probability.Cdf.LogConcave` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Cdf/LogConcave.lean) · 21 public theorems · 1 definitions · 695 lines

Flags: 1 formalization caveat

This module develops the structural theory of real probability laws on $(0, \infty)$ whose cumulative distribution functions $F(x) = \mathrm{cdf}\ \mu\ x$ are log-concave in the sense of `TauCeti.LogConcave` (`fun x ↦ ENNReal.ofReal (cdf μ x)`), including support-threshold properties, positivity of continuous densities on the active support, antitonicity and boundary divergence of the reverse hazard rate $f(x) / F(x)$, and concrete log-concavity proofs for the exponential and log-normal families.

**Main definitions**

- `ProbabilityTheory.cdfPosThreshold`: the lower support endpoint $c = \inf \{x \in \mathbb{R} \mid 0 < \mathrm{cdf}\ \mu\ x\}$ of a real probability measure $\mu$.

**Main results**

- **Support & reverse-hazard monotonicity**: `ProbabilityTheory.cdfPosThreshold_nonneg`, `ProbabilityTheory.cdfPosThreshold_lt`, `ProbabilityTheory.cdf_pos_of_gt_cdfPosThreshold`, `ProbabilityTheory.cdf_eq_zero_of_lt_cdfPosThreshold`, `ProbabilityTheory.cdf_cdfPosThreshold_eq_zero`, `ProbabilityTheory.concaveOn_log_cdf`, `ProbabilityTheory.antitoneOn_pdf_div_cdf_of_cdf_lt_one`, `ProbabilityTheory.antitoneOn_pdf_div_cdf`, `ProbabilityTheory.pdf_pos_of_gt_of_cdf_lt_one`, `ProbabilityTheory.tendsto_pdf_div_cdf_nhdsGT`.
- **Concrete log-concave CDF families**: `ProbabilityTheory.cdf_expMeasure_eq'`, `ProbabilityTheory.cdf_expMeasure_zero`, `ProbabilityTheory.cdfPosThreshold_expMeasure`, `ProbabilityTheory.continuousOn_exponentialPDFReal`, `ProbabilityTheory.expMeasure_eq_withDensity_ite`, `ProbabilityTheory.logConcave_cdf_expMeasure`, `ProbabilityTheory.cdf_logNormalMeasure_zero`, `ProbabilityTheory.cdfPosThreshold_logNormalMeasure`, `ProbabilityTheory.continuousOn_logNormalPDFReal`, `ProbabilityTheory.logConcave_cdf_logNormalMeasure`.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Bagnoli & Bergstrom 2005](https://doi.org/10.1007/s00199-004-0514-4), *Log-concave probability and its applications*


### Multivariate Distribution Function Convergence on `Fin d → ℝ` and `ℝ × ℝ`

`PaperLib.Probability.Cdf.MultivariateConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Cdf/MultivariateConvergence.lean) · 29 public theorems · 3 definitions · 726 lines

This module formalizes the multivariate cumulative distribution function criterion for weak convergence of Borel probability measures and random vectors on `Fin d → ℝ` and `ℝ × ℝ` (following Witting and Müller-Funk, *Mathematische Statistik II*, 1995):

1. **Joint distribution functions and marginal continuity points**: `MeasureTheory.jointCdf` evaluates `μ.real (Set.pi Set.univ fun k ↦ Set.Iic (x k))`, and `MeasureTheory.IsJointCdfContinuityPt` records that every coordinate marginal assigns zero mass to `{x k}`. For finite measures on `Fin d → ℝ`, each coordinate marginal has countably many atoms, so marginal continuity points are dense in every coordinate.
2. **Half-open boxes and inclusion–exclusion**: `MeasureTheory.openClosedBox` models `∏ k, (a k, b k]`, whose finite-measure mass is expressed via `Finset.prod_sub` as the alternating sum over `s : Finset (Fin d)` of `(-1 : ℝ) ^ s.card * jointCdf μ (fun k ↦ if k ∈ s then a k else b k)` for `a ≤ b`.
3. **Multivariate continuity-point convergence criteria**: `MeasureTheory.tendsto_probabilityMeasure_of_tendsto_jointCdf` deduces weak convergence on `Fin d → ℝ` along any countably generated filter from convergence of `jointCdf` at all `IsJointCdfContinuityPt` points via `IsPiSystem.tendsto_probabilityMeasure_of_tendsto_of_mem`, yielding equivalences for weak convergence and `MeasureTheory.TendstoInDistribution` on `Fin d → ℝ` and on `ℝ × ℝ` via `Homeomorph.finTwoArrow`.
4. **Sharpness counterexamples**: examples on `ℝ × ℝ` and `Fin 2 → ℝ` show failure of CDF convergence at a discontinuity atom despite convergence in distribution, and failure of weak convergence when CDF convergence holds only at discontinuity points.

**Main declarations**

- `MeasureTheory.jointCdf`, `MeasureTheory.jointCdf_def`, `MeasureTheory.jointCdf_apply`, `MeasureTheory.jointCdf_nonneg`, `MeasureTheory.jointCdf_le_one`, `MeasureTheory.jointCdf_mono`, `MeasureTheory.jointCdf_map`.
- `MeasureTheory.IsJointCdfContinuityPt`, `MeasureTheory.isJointCdfContinuityPt_iff`, `MeasureTheory.IsJointCdfContinuityPt.continuousAt_jointCdf`, `MeasureTheory.countable_marginal_singleton_ne_zero`, `MeasureTheory.dense_marginal_singleton_eq_zero`, `MeasureTheory.exists_mem_Ioo_marginal_singleton_eq_zero`.
- `MeasureTheory.openClosedBox`, `MeasureTheory.openClosedBox_def`, `MeasureTheory.mem_openClosedBox`, `MeasureTheory.measureReal_openClosedBox_eq_sum`.
- `MeasureTheory.tendsto_probabilityMeasure_of_tendsto_jointCdf`, `MeasureTheory.tendsto_probabilityMeasure_iff_tendsto_jointCdf`, `MeasureTheory.tendsto_probabilityMeasure_iff_forall_continuousAt_tendsto_jointCdf`, `MeasureTheory.tendstoInDistribution_of_tendsto_jointCdf`, `MeasureTheory.tendstoInDistribution_iff_tendsto_jointCdf`, `MeasureTheory.tendstoInDistribution_prodMk_of_tendsto_measureReal_le`.
- `MeasureTheory.exists_tendstoInDistribution_prodMk_not_tendsto_measureReal_le_at_atom`, `MeasureTheory.exists_not_tendsto_probabilityMeasure_of_tendsto_not_isJointCdfContinuityPt`.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*


### DUS and Power Generalized DUS Probability Distortions and Measure Transforms

`PaperLib.Probability.Cdf.PowerDus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Cdf/PowerDus.lean) · 68 public theorems · 5 definitions · 1,068 lines

Flags: 4 formalization caveats

This module develops the DUS (`u ↦ (exp u - 1) / (exp 1 - 1)`) and Power Generalized DUS (PGDUS, `u ↦ ((exp u - 1) / (exp 1 - 1)) ^ γ` for `γ > 0`) probability distortion families on `[0, 1]`, their closed-form inverse distortions, and the induced probability measure transform `ProbabilityTheory.pgdusTransform` on `Measure ℝ`:

1. **DUS and PGDUS distortions and closed-form inverses**: `dusDistortion`, `pgdusDistortion`, `pgdusInvDistortion`, unit-interval distortion verification (`IsDistortionFun`), strict monotonicity on `[0, 1]`, derivatives on `(0, ∞)`, mutual inverse identities, Galois equivalence on `[0, 1]`, and identification with `distortionQuantile`.
2. **PGDUS density and probability measure transform**: `pgdusDensity`, `pgdusTransform`, preservation of `IsProbabilityMeasure` and `NullSingletonClass`, distorted CDF `cdf (pgdusTransform γ μ) t = pgdusDistortion γ (cdf μ t)`, quantile transformation `(pgdusTransform γ μ).quantile p = μ.quantile (pgdusInvDistortion γ p)`, survival function, and right-hand hazard rate formula.
3. **Lebesgue density pushforward and exponential specialization**: `pgdusTransform_eq_withDensity` identifying `pgdusTransform γ μ` with `volume.withDensity (fun t ↦ ENNReal.ofReal (pgdusDensity γ (cdf μ) f t))` for any density `f`, closed forms for `expMeasure r`, and non-vacuity and sharpness witnesses.

**Main declarations**

- `ProbabilityTheory.dusDistortion`, `ProbabilityTheory.pgdusDistortion`, `ProbabilityTheory.pgdusInvDistortion`: DUS and PGDUS distortion functions and inverse.
- `ProbabilityTheory.isDistortionFun_dusDistortion`, `ProbabilityTheory.isDistortionFun_pgdusDistortion`, `ProbabilityTheory.distortionQuantile_pgdusDistortion_eq`: unit-interval distortion and quantile characterizations.
- `ProbabilityTheory.pgdusDensity`, `ProbabilityTheory.pgdusTransform`, `ProbabilityTheory.cdf_pgdusTransform`, `ProbabilityTheory.quantile_pgdusTransform`, `ProbabilityTheory.survivalFun_pgdusTransform`, `ProbabilityTheory.hazardRate_pgdusTransform`: PGDUS measure transform and distributional functionals.
- `ProbabilityTheory.pgdusTransform_eq_withDensity`: Lebesgue density pushforward theorem.

**Sources**: [Nelsen 1999](https://doi.org/10.1007/978-1-4757-3076-0), *An Introduction to Copulas*; [Wang 1996](https://doi.org/10.2143/ast.26.1.563234), *Premium Calculation by Transforming the Layer Premium Density*; [Embrechts & Hofert 2013](https://doi.org/10.1007/s00186-013-0436-7), *A note on generalized inverses*


### Q–Q Plot Functions, Tail Dominance, and Asymptotic Quantile Comparisons

`PaperLib.Probability.Cdf.QuantileComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Cdf/QuantileComparison.lean) · 24 public theorems · 2 definitions · 699 lines

This module develops theoretical Q–Q plot analysis, tail-to-quantile dominance transfers, and asymptotic heavy-tail quantile comparisons on top of `ProbabilityTheory.cdf`, `MeasureTheory.Measure.quantile`, `MeasureTheory.Measure.upperQuantile`, `ProbabilityTheory.gaussianReal`, and `ProbabilityTheory.gaussianQ`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Q–Q plot function and reciprocity (`PaperLib.ProbabilityTheory.qqFunction`)**: definition of the Q–Q function `x ↦ μ.quantile (cdf ν x)`, Galois characterizations (`qqFunction_le_iff`, `lt_qqFunction_iff`), self-comparison (`qqFunction_self`), inversion `qqFunction μ ν (qqFunction ν μ x) = x` under a continuous `cdf ν` and strictly increasing `cdf μ` (along with the two-sided inverse pair), quantile dominance equivalences `μ.quantile p < ν.quantile p ↔ qqFunction μ ν (ν.quantile p) < ν.quantile p`, reflection identity `qqFunction μ ν (-x) = -μ.upperQuantile (cdf ν x)` for continuous symmetric laws, antisymmetry `qqFunction μ ν (-x) = -qqFunction μ ν x` when `cdf μ` is also strictly increasing, and a symmetric bimodal plateau counterexample demonstrating why strict monotonicity of `cdf μ` cannot be omitted.
2. **Tail-CDF dominance to quantile dominance**: transfer of strict lower-tail CDF dominance (`cdf ν x < cdf μ x` for `x ≤ -M`) to eventual lower-quantile dominance `μ.quantile p < ν.quantile p` in `𝓝[>] 0`, and of strict upper-tail survival dominance (`1 - cdf ν x < 1 - cdf μ x` for `x ≥ M`) to eventual upper-quantile dominance `ν.quantile p < μ.quantile p` in `𝓝[<] 1`.
3. **Asymptotic heavy-tail comparisons**: eventual CDF and quantile dominance over any nondegenerate Gaussian law `gaussianReal m v` (`v ≠ 0`) for laws whose upper or lower tail admits a sub-exponential lower bound `c * (x + 1) ^ (-k) * exp (-λ * x)` (`c > 0`, `λ > 0`), as well as two-law quantile comparisons under separated exponential tail decay rates `λ₁ < λ₂`.
4. **Concrete benchmark witnesses**: explicit linear Q–Q scaling `2 * x` and reciprocity for `gaussianReal 0 4` against `gaussianReal 0 1`, heavy-tail quantile dominance of `expMeasure 1` over `gaussianReal 0 1`, and exponential-rate quantile dominance of `expMeasure 1` over `expMeasure 2`.

**Main definitions**

- `PaperLib.ProbabilityTheory.qqFunction`: theoretical Q–Q plot function comparing a target real measure `μ` against a reference real measure `ν`.

**Main results**

- `PaperLib.ProbabilityTheory.qqFunction_le_iff`, `PaperLib.ProbabilityTheory.lt_qqFunction_iff`, `PaperLib.ProbabilityTheory.qqFunction_self`, `PaperLib.ProbabilityTheory.qqFunction_comp_eq_id`, `PaperLib.ProbabilityTheory.qqFunction_comp_eq_id_pair`, `PaperLib.ProbabilityTheory.qqFunction_lt_iff_lt_swap`, `PaperLib.ProbabilityTheory.qqFunction_neg_eq_neg_upperQuantile_of_symmetric`, `PaperLib.ProbabilityTheory.qqFunction_neg_of_symmetric`, `PaperLib.ProbabilityTheory.exists_symmetric_continuous_qqFunction_neg_ne`: Galois bounds, self-comparison, reciprocity, quantile-swap equivalences, reflection formulas, and plateau counterexample.
- `PaperLib.ProbabilityTheory.eventually_quantile_lt_nhdsGT_zero_of_cdf_gt`, `PaperLib.ProbabilityTheory.eventually_lt_quantile_nhdsLT_one_of_one_sub_cdf_gt`: tail-CDF to tail-quantile dominance transfers near `0` and `1`.
- `PaperLib.ProbabilityTheory.eventually_cdf_gaussianReal_lt_of_exp_lower`, `PaperLib.ProbabilityTheory.eventually_gaussianReal_quantile_lt_nhdsLT_one_of_exp_lower`, `PaperLib.ProbabilityTheory.eventually_lt_cdf_gaussianReal_neg_of_exp_lower`, `PaperLib.ProbabilityTheory.eventually_quantile_lt_gaussianReal_nhdsGT_zero_of_exp_lower`, `PaperLib.ProbabilityTheory.eventually_lt_quantile_nhdsLT_one_of_exp_rates`, `PaperLib.ProbabilityTheory.eventually_quantile_lt_nhdsGT_zero_of_exp_rates`: asymptotic heavy-tail dominance against Gaussian and exponential-rate laws.
- `PaperLib.ProbabilityTheory.qqFunction_gaussianReal`, `PaperLib.ProbabilityTheory.qqFunction_gaussianReal_zero_four_zero_one`, `PaperLib.ProbabilityTheory.qqFunction_comp_gaussianReal_zero_four_zero_one`, `PaperLib.ProbabilityTheory.eventually_gaussianReal_quantile_lt_expMeasure_nhdsLT_one`, `PaperLib.ProbabilityTheory.eventually_expMeasure_two_quantile_lt_expMeasure_one_nhdsLT_one`: concrete benchmark witnesses.

**Sources**: [Shorack & Wellner 2009](https://doi.org/10.1137/1.9780898719017), *Empirical Processes with Applications to Statistics*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Embrechts & Hofert 2013](https://doi.org/10.1007/s00186-013-0436-7), *A note on generalized inverses*


### Left-Censored Quantile Coverage, Kolmogorov Distance, and Pólya–Van der Vaart Convergence

`PaperLib.Probability.Cdf.QuantileConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Cdf/QuantileConvergence.lean) · 49 public theorems · 7 definitions · 699 lines

This module develops left-censored cumulative distribution functions and exact finite-sample Gaussian censored bootstrap coverage, the functional Kolmogorov supremum distance bridged to `ProbabilityTheory.kolmogorovSmirnovDist`, quantitative quantile stability via `ProbabilityTheory.quantileModulus`, Pólya's uniform convergence theorem in probability, and Van der Vaart's and Janssen–Pauls' quantile convergence theorems:

1. **Sublevel CDF bridge and standard normal quantiles**: `ProbabilityTheory.isCdf_sublevelCdf` connecting `ProbabilityTheory.sublevelCdf` to `ProbabilityTheory.IsCdf`; `ProbabilityTheory.stdNormalQuantile` and `ProbabilityTheory.stdNormalUpperQuantile` bridged to `MeasureTheory.Measure.quantile (gaussianReal 0 1)` and `Real.erfInv` via `TauCeti`, together with two-sided inversion, strict monotonicity on `(0, 1)`, reflection symmetry, and median `0`.
2. **Left-censored CDFs and Gaussian censored bootstrap coverage**: `ProbabilityTheory.censoredCdf` and `ProbabilityTheory.censoredNormalCdf`, `IsCdf` closure, the threshold quantile formula `genInvCdf (censoredCdf F d) α = max (genInvCdf F α) d`, censored percentile interval reduction, and exact finite-sample coverage of the zero-censored Gaussian bootstrap percentile interval (`1 - α₁ - α₂` in the interior regime and `1 - α₁` at the boundary `θ₀ = 0`).
3. **Functional Kolmogorov distance, quantile stability modulus, and Pólya–quantile convergence**: `ProbabilityTheory.kolmogorovCdfDist` bridged to `ProbabilityTheory.kolmogorovSmirnovDist` via `ProbabilityTheory.kolmogorovCdfDist_cdf`, `ProbabilityTheory.quantileModulus` and `ProbabilityTheory.stdNormalQuantileModulus`, quantitative quantile stability, deterministic and stochastic Van der Vaart quantile convergence, Pólya's uniform theorem in probability, and Janssen–Pauls quantile convergence in probability.

**Main declarations**

- `ProbabilityTheory.isCdf_sublevelCdf`, `ProbabilityTheory.stdNormalQuantile`, `ProbabilityTheory.stdNormalQuantile_eq_quantile`, `ProbabilityTheory.stdNormalQuantile_eq_erfInv`, `ProbabilityTheory.stdNormalUpperQuantile`.
- `ProbabilityTheory.censoredCdf`, `ProbabilityTheory.censoredNormalCdf`, `ProbabilityTheory.IsCdf.censoredCdf`, `ProbabilityTheory.IsCdf.genInvCdf_censoredCdf`, `ProbabilityTheory.IsCdf.mem_Icc_genInvCdf_censoredCdf_iff`, `ProbabilityTheory.gaussianReal_censored_bootstrap_coverage`, `ProbabilityTheory.gaussianReal_censored_bootstrap_coverage_of_pos`, `ProbabilityTheory.gaussianReal_censored_bootstrap_coverage_zero`.
- `ProbabilityTheory.kolmogorovCdfDist`, `ProbabilityTheory.kolmogorovCdfDist_cdf`, `ProbabilityTheory.quantileModulus`, `ProbabilityTheory.stdNormalQuantileModulus`, `ProbabilityTheory.IsCdf.quantileModulus_pos`, `ProbabilityTheory.IsCdf.abs_genInvCdf_sub_le_of_kolmogorovCdfDist_lt`, `ProbabilityTheory.IsCdf.tendsto_genInvCdf_of_tendsto_kolmogorovCdfDist`, `ProbabilityTheory.IsCdf.tendsto_prob_genInvCdf`, `ProbabilityTheory.tendstoInMeasure_kolmogorovCdfDist_of_pointwise`, `ProbabilityTheory.IsCdf.tendstoInMeasure_genInvCdf_of_pointwise`, `ProbabilityTheory.tendstoInMeasure_genInvCdf_stdNormalUpperQuantile_of_pointwise`.

**Sources**: [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Shorack & Wellner 2009](https://doi.org/10.1137/1.9780898719017), *Empirical Processes with Applications to Statistics*


### Countable Rational-Grid Extremum Reductions and Measurability on Compact Intervals

`PaperLib.Probability.Cdf.RationalGrid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Cdf/RationalGrid.lean) · 24 public theorems · 2 definitions · 750 lines

Flags: 2 formalization caveats

This module constructs countable `Option ℚ`-indexed rational grids on compact real intervals `[lo, hi]` anchored at either endpoint, proves supremum and infimum reductions for one-sided continuous and continuous functions on `[lo, hi]`, and deduces Borel measurability of compact-interval suprema and infima for stochastic processes with one-sided continuous sample paths. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.ProbabilityTheory.intervalGridPt`: countable `Option ℚ`-indexed evaluation grid in `[lo, hi]` mapping `none` and out-of-interval rationals to the right endpoint `hi`.
- `PaperLib.ProbabilityTheory.intervalGridPtLeft`: countable `Option ℚ`-indexed evaluation grid in `[lo, hi]` mapping `none` and out-of-interval rationals to the left endpoint `lo`.

**Main results**

- `PaperLib.ProbabilityTheory.sSup_image_Icc_eq_iSup_intervalGridPt_of_continuousWithinAt_Ici`, `PaperLib.ProbabilityTheory.sInf_image_Icc_eq_iInf_intervalGridPt_of_continuousWithinAt_Ici`, `PaperLib.ProbabilityTheory.sSup_image_Icc_eq_iSup_intervalGridPt_of_continuousOn`, `PaperLib.ProbabilityTheory.sInf_image_Icc_eq_iInf_intervalGridPt_of_continuousOn`: countable right-anchored rational-grid supremum and infimum reductions for functions right-continuous on `[lo, hi)` or continuous on `[lo, hi]`.
- `PaperLib.ProbabilityTheory.sSup_image_Icc_eq_iSup_intervalGridPtLeft_of_continuousWithinAt_Iic`, `PaperLib.ProbabilityTheory.sInf_image_Icc_eq_iInf_intervalGridPtLeft_of_continuousWithinAt_Iic`, `PaperLib.ProbabilityTheory.sSup_image_Icc_eq_iSup_intervalGridPtLeft_of_continuousOn`, `PaperLib.ProbabilityTheory.sInf_image_Icc_eq_iInf_intervalGridPtLeft_of_continuousOn`: countable left-anchored rational-grid supremum and infimum reductions for functions left-continuous on `(lo, hi]` or continuous on `[lo, hi]`.
- `PaperLib.ProbabilityTheory.measurable_sSup_image_Icc_of_continuousWithinAt_Ici`, `PaperLib.ProbabilityTheory.measurable_sInf_image_Icc_of_continuousWithinAt_Ici`, `PaperLib.ProbabilityTheory.measurable_sSup_image_Icc_of_continuousWithinAt_Iic`, `PaperLib.ProbabilityTheory.measurable_sInf_image_Icc_of_continuousWithinAt_Iic`: Borel measurability of compact-interval suprema and infima for one-sided continuous processes.

**Sources**: [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Shorack & Wellner 2009](https://doi.org/10.1137/1.9780898719017), *Empirical Processes with Applications to Statistics*


### Extended-Normal Quantile Calculus and Stouffer Dominance

`PaperLib.Probability.Cdf.StoufferDominance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Cdf/StoufferDominance.lean) · 41 public theorems · 1 definitions · 1,091 lines

This module develops the extended-real standard normal cumulative distribution function `ProbabilityTheory.stdNormalCdfEReal`, pairs it with `PaperLib.ProbabilityTheory.stdNormalQuantileEReal` (from `PaperLib.Probability.Gaussian.Ehrhard.MaximumPrinciple`), and proves non-asymptotic Stouffer combination dominance both along sequential filtrations of conditionally super-uniform statistics and across finite families of mutually independent extended-real random variables:

1. **Extended normal CDF and quantile Galois calculus**: `ProbabilityTheory.stdNormalCdfEReal` paired with `PaperLib.ProbabilityTheory.stdNormalQuantileEReal`, with reflection symmetry, two-sided inversion (`ProbabilityTheory.stdNormalCdfEReal_stdNormalQuantileEReal`, `ProbabilityTheory.stdNormalQuantileEReal_stdNormalCdfEReal`), measurability (`ProbabilityTheory.measurable_stdNormalQuantileEReal`), and extended-real Galois equivalences (`ProbabilityTheory.stdNormalQuantileEReal_le_iff`, `ProbabilityTheory.stdNormalQuantileEReal_le_iff_of_mem_Icc`, `ProbabilityTheory.lt_stdNormalQuantileEReal_iff`).
2. **Antitone Gaussian expectation comparison and Stouffer dominance**: `ProbabilityTheory.ae_ne_bot_of_measureReal_le_cdf_gaussianReal`, `ProbabilityTheory.integral_antitone_le_integral_gaussianReal`, sequential conditional Stouffer dominance (`ProbabilityTheory.measureReal_sum_stdNormalQuantileEReal_le`, `ProbabilityTheory.measureReal_stdNormalCdfEReal_sum_stdNormalQuantileEReal_le`), independent block Stouffer dominance (`ProbabilityTheory.measureReal_add_indep_ereal_le`, `ProbabilityTheory.measureReal_finset_sum_indep_ereal_le`, `ProbabilityTheory.measureReal_sum_indep_ereal_le`), and Gaussian equality and `⊤`-outcome sharpness witnesses.

**Main declarations**

- `ProbabilityTheory.stdNormalCdfEReal`, `ProbabilityTheory.stdNormalQuantileEReal_le_iff`, `ProbabilityTheory.stdNormalQuantileEReal_le_iff_of_mem_Icc`, `ProbabilityTheory.lt_stdNormalQuantileEReal_iff`, `ProbabilityTheory.stdNormalCdfEReal_stdNormalQuantileEReal`, `ProbabilityTheory.stdNormalQuantileEReal_stdNormalCdfEReal`, `ProbabilityTheory.stdNormalQuantileEReal_one_sub`, `ProbabilityTheory.measurable_stdNormalQuantileEReal`.
- `ProbabilityTheory.ae_ne_bot_of_measureReal_le_cdf_gaussianReal`, `ProbabilityTheory.integral_antitone_le_integral_gaussianReal`.
- `ProbabilityTheory.measureReal_sum_stdNormalQuantileEReal_le`, `ProbabilityTheory.measureReal_stdNormalCdfEReal_sum_stdNormalQuantileEReal_le`, `ProbabilityTheory.measureReal_add_indep_ereal_le`, `ProbabilityTheory.measureReal_finset_sum_indep_ereal_le`, `ProbabilityTheory.measureReal_sum_indep_ereal_le`.
- `ProbabilityTheory.measureReal_sum_stdNormalQuantileEReal_pi_gaussianReal_eq`, `ProbabilityTheory.exists_sequential_stouffer_witness_eq`, `ProbabilityTheory.exists_indep_ereal_top_stouffer_witness`.

**Sources**: [Shorack & Wellner 2009](https://doi.org/10.1137/1.9780898719017), *Empirical Processes with Applications to Statistics*; [Vovk & Wang 2020](https://doi.org/10.1093/biomet/asaa027), *Combining p-values via averaging*; [Embrechts & Hofert 2013](https://doi.org/10.1007/s00186-013-0436-7), *A note on generalized inverses*


### Sublevel Distribution Functions, Continuous-Scale Cauchy Completeness, and Two-Scale Limits

`PaperLib.Probability.Cdf.SublevelLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Cdf/SublevelLimit.lean) · 58 public theorems · 5 definitions · 864 lines

This module develops the regularity of real-valued sublevel cumulative distribution functions `ProbabilityTheory.sublevelCdf` (`F_D(z) = μ.real {ω | D ω ≤ z}`), bridges them to `ProbabilityTheory.cdf` (`TauCeti.Probability.Cdf`), proves metric completeness of continuous-scale Cauchy families in measure `ProbabilityTheory.IsCauchyInMeasure` as `ε → 0⁺` via dyadic Borel–Cantelli subsequence extraction, and establishes restricted `L²` Chebyshev tail bounds, two-sided sublevel perturbations, and the two-scale `(ε, δ)` sandwiching limit theorem for convergence in distribution at continuity points and Lebesgue-almost everywhere.

**Main declarations**

- `ProbabilityTheory.sublevelCdf`, `ProbabilityTheory.sublevelCdf_eq_cdf_map`, `ProbabilityTheory.sublevelCdf_id`, `ProbabilityTheory.continuousWithinAt_sublevelCdf_Ici`, `tfae_continuousAt_sublevelCdf`, `ae_continuousAt_sublevelCdf`.
- `ProbabilityTheory.IsCauchyInMeasure`, `ProbabilityTheory.IsCauchyInMeasure.cauchyScaleSeq`, `ProbabilityTheory.IsCauchyInMeasure.limitFun`, `ProbabilityTheory.IsCauchyInMeasure.tendstoInMeasure_limitFun`, `ProbabilityTheory.IsCauchyInMeasure.exists_measurable_tendstoInMeasure`.
- `ProbabilityTheory.measureReal_sub_ge_le_div_sq_setIntegral`, `ProbabilityTheory.measureReal_three_step_gt_le`, `ProbabilityTheory.measureReal_sublevel_upper_perturbation`, `ProbabilityTheory.measureReal_sublevel_lower_perturbation`, `ProbabilityTheory.tendsto_sublevelCdf_of_continuousAt`, `ProbabilityTheory.ae_tendsto_sublevelCdf`.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Cohn 2013](https://doi.org/10.1007/978-1-4614-6956-8), *Measure Theory*


### Generalized Survival Inverses and Monotone Half-Line Inverses

`PaperLib.Probability.Cdf.SurvivalInverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Cdf/SurvivalInverse.lean) · 43 public theorems · 3 definitions · 486 lines

Flags: 2 formalization caveats

This module develops generalized inverse operators for survival functions on `ℝ` and monotone profiles on the half-lines `(0, ∞)` and `[0, ∞)`, building directly on `ProbabilityTheory.IsCdf` and `ProbabilityTheory.genInvCdf` from `PaperLib.Probability.Cdf.Basic`:

1. **Generalized inverse survival function (`genInvSurvival`)**: defined at exceedance level `q` via `genInvCdf (fun s ↦ 1 - S s) (1 - q)`, bridged to `MeasureTheory.Measure.quantile` by `genInvSurvival_one_sub_cdf`, characterized as the sublevel infimum `sInf {s | S s ≤ q}`, and equipped with CDF complement duality, Galois connection `genInvSurvival S q ≤ s ↔ S s ≤ q` and antitonicity on `(0, 1)` under `IsCdf (fun s ↦ 1 - S s)`, exact attainment `S (genInvSurvival S q) = q` and strict decrease under continuity, and an active Gaussian survival witness.
2. **Positive-axis generalized sublevel inverse (`genInvDecreasing`)**: the half-line sublevel infimum `sInf {t : ℝ | 0 < t ∧ φ t ≤ y}` on `(0, ∞)`, with nonnegativity, antitonicity on `(0, ∞)` when `lim_{t → +∞} φ t = 0`, strict positivity, exact attainment, and Galois correspondence when `φ` is continuous and antitone on `(0, ∞)`, two-sided inversion and strict decrease on `φ '' Set.Ioi 0` under `StrictAntiOn φ (Set.Ioi 0)`, and the explicit exponential witness `φ t = Real.exp (-t)`.
3. **Nonnegative half-line generalized superlevel inverse (`genInvIncreasing`)**: the half-line superlevel infimum `sInf {x : ℝ | 0 ≤ x ∧ y ≤ R x}` on `[0, ∞)`, with nonnegativity, monotonicity when `lim_{x → +∞} R x = +∞`, left-inversion under `StrictMonoOn R (Set.Ici 0)`, exact attainment and Galois correspondence for continuous monotone `R` above `R 0`, and the identity witness `R = id`.

**Main declarations**

- `ProbabilityTheory.genInvSurvival`, `ProbabilityTheory.genInvSurvival_eq_sInf`, `ProbabilityTheory.genInvSurvival_one_sub_cdf`, `ProbabilityTheory.genInvSurvival_le_iff`, `ProbabilityTheory.apply_genInvSurvival`, `ProbabilityTheory.strictAntiOn_genInvSurvival`: generalized inverse survival function, `TauCeti` quantile bridge, Galois connection, exact attainment, and strict antitonicity.
- `ProbabilityTheory.genInvDecreasing`, `ProbabilityTheory.apply_genInvDecreasing_of_lt`, `ProbabilityTheory.genInvDecreasing_le_iff_of_lt`, `ProbabilityTheory.genInvDecreasing_apply_self`, `ProbabilityTheory.strictAntiOn_genInvDecreasing`: positive-axis decreasing generalized inverse, attainment, Galois connection, and exact inversion.
- `ProbabilityTheory.genInvIncreasing`, `ProbabilityTheory.genInvIncreasing_apply_self`, `ProbabilityTheory.apply_genInvIncreasing`, `ProbabilityTheory.genInvIncreasing_le_iff`: nonnegative half-line increasing generalized inverse, attainment, and Galois connection.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Embrechts & Hofert 2013](https://doi.org/10.1007/s00186-013-0436-7), *A note on generalized inverses*; [Shorack & Wellner 2009](https://doi.org/10.1137/1.9780898719017), *Empirical Processes with Applications to Statistics*


