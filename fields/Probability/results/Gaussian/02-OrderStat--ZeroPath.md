# Gaussian — OrderStat – ZeroPath

Area `PaperLib.Probability.Gaussian` of DeepMind's PaperLib: 112 modules, 2,732 public theorems, 428 definitions. This file is part 2 of 2 (36 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `OrderStat/Anticoncentration` | 13 | Dimension-Free Anticoncentration Bounds for Gaussian Order Statistics |
| `OrderStat/Defs` | 17 | Finite-Family Order Statistics, Maximizing `k`-Subsets, and Tie-Inclusion Weights |
| `OrderStat/Density` | 38 | Gaussian Order-Statistic Density Factorization via Residual Projection |
| `OrderStat/TieBreaking` | 17 | Randomized Tie-Breaking for Finite-Family Order Statistics |
| `OrderStatComparison` | 4 | Quantitative Gaussian Comparison Inequalities for Order Statistics |
| `OrderStatSlepian` | 19 | Slepian's Inequality and Smooth Order-Statistic Approximation |
| `Overlap/Basic` | 28 | Gaussian Correlation Interpolation and Overlap Correlation Functionals |
| `Overlap/Concentration` | 9 | Sharp Sub-Gaussian Concentration of Correlated Gaussian Inner Products and Parameter Optimality |
| `Overlap/Regularity` | 15 | Monotonicity and Quadratic-Constant Lipschitz Regularity of Gaussian Overlap Correlations |
| `PolarComplexification` | 19 | Polar Complexification and Real-Gaussian Complex Polynomial Hypercontractivity |
| `PolyaKernel` | 26 | Discrete Pólya Covariance Kernels, Convex Truncation, and Stationary Correlation Bounds |
| `Product/Basic` | 19 | Marcus's Permanent Inequality, Gaussian Product Inequalities, and Frenkel's Theorem |
| `Product/Calculus` | 36 | Gaussian Polynomial Calculus: Integration by Parts and Covariance Differentiation |
| `Product/Conjecture` | 45 | The Gaussian Product Inequality Conjecture, Low-Dimensional Cases, and Strong-GPI Counterexample |
| `Product/MultivariateGamma` | 27 | Multivariate Gamma Distributions and Diagonal-Sign Realizations |
| `Product/MultivariateGammaMoment` | 5 | Moment Product Inequalities for Multivariate Gamma Distributions |
| `Product/OrthantDependence` | 30 | Orthant Dependence and Multivariate Survival-Function Integral Identity |
| `Product/OrthantMoment` | 38 | Multivariate Survival-Function Product Moment Inequalities and Separation Witnesses |
| `Product/TraceWalkExpansion` | 13 | Multivariate Power Series and Closed-Walk Trace Expansions |
| `ProductGaussianHermite` | 30 | Product Heterogeneous Gaussian Hermite Basis and Polynomial Chaos Subspaces |
| `ProperComplexIndependence` | 11 | Coordinate Independence and Modulus Moments for Proper Complex Gaussians |
| `ShiftTotalVariation` | 10 | Total-Variation Bounds for Shifted Multivariate Gaussians |
| `Slepian` | 19 | Slepian's Gaussian Comparison Inequality |
| `SmoothedRelu` | 38 | The Gaussian-Smoothed ReLU Function |
| `Tail/CompactSudakovFernique` | 7 | Finite-Index and Compact-Metric-Space Sudakov–Fernique Comparison with Drift |
| `ThreeGaussianSum` | 18 | Three-Gaussian Convex-Order Representation |
| `TiltedIntegrals` | 43 | Tilted and Shifted Gaussian Interval Integrals |
| `TruncatedGaussianCGF/Bounds` | 7 | Truncated Isotropic Gaussians: CGF and Fenchel--Legendre Conjugate Bounds |
| `TruncatedGaussianCGF/Properties` | 45 | Truncated Isotropic Gaussians: Definitions, Tilting, Smoothness, and Derivatives |
| `TruncatedGaussianCGF/TailBounds` | 11 | Truncated Isotropic Gaussians: $\chi^2_d$ Moments, Shifted-Ball Tails, and Tilted Variance |
| `WhiteNoise/CameronMartin` | 11 | Cameron--Martin Hellinger Formulas for Gaussian White Noise |
| `WhiteNoise/Filtration` | 8 | Filtration Limits and Product Tensorization of Hellinger Affinity |
| `WhiteNoise/Model` | 14 | The Gaussian White Noise Model on Continuous Path Space |
| `WienerSpace/FiniteChaos` | 15 | Zero-One Non-Vanishing on Finite Wiener Chaos |
| `WienerSpace/Isonormal` | 36 | Canonical Wiener Space, Isonormal Gaussian Process, and Multi-Index Hermite Basis |
| `ZeroPath` | 18 | Pointed Continuous Path Spaces and Wiener Measure on `C₀([0, 1], ℝ)` |

### Dimension-Free Anticoncentration Bounds for Gaussian Order Statistics

`PaperLib.Probability.Gaussian.OrderStat.Anticoncentration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Gaussian/OrderStat/Anticoncentration.lean) · 13 public theorems · 0 definitions · 525 lines

This module establishes dimension-free anticoncentration (Lévy concentration) bounds for the `k`-th largest entry `Statistics.descOrderStat` of a finite family of jointly Gaussian random variables with unit marginal variances and arbitrary correlation structure and mean:

1. **Mills' ratio reciprocal bound (`ProbabilityTheory.inv_millsRatio_lt_one_add_max`, `ProbabilityTheory.inv_millsRatio_le_one_add_max`)**: `(millsRatio u)⁻¹ < 1 + max u 0` for every `u : ℝ`, proved via monotonicity and `R(0) = √(π/2)` for `u ≤ 0` and Birnbaum's inequality for `u > 0`.
2. **Supremum-norm integrability and centering inequality (`ProbabilityTheory.integrable_norm_sub`, `ProbabilityTheory.integrable_norm`, `ProbabilityTheory.integral_norm_sub_mean_le_integral_norm`)**: integrability of `‖X - c‖` and `‖X‖` on `ι → ℝ` for any jointly Gaussian vector `X`, together with the symmetry bound `𝔼[‖X - 𝔼[X]‖] ≤ 𝔼[‖X‖]` via negation invariance of centered Gaussian laws.
3. **Pointwise density bound (`ProbabilityTheory.kTildeMaxDensity_le`)**: `kTildeMaxDensity P X k y ≤ 1 + 𝔼[‖X - 𝔼[X]‖]` uniformly in `y : ℝ` for jointly Gaussian `X` with unit marginal variances.
4. **Dimension-free anticoncentration inequalities**: interval concentration bounds for `kTildeMax` (`ProbabilityTheory.measureReal_kTildeMax_mem_Icc_le`) and measurability-free bounds for `Statistics.descOrderStat` (`ProbabilityTheory.measureReal_descOrderStat_mem_Icc_le_sub_mean`, `ProbabilityTheory.measureReal_descOrderStat_mem_Icc_le`, `ProbabilityTheory.iSup_measureReal_descOrderStat_mem_Icc_le`), specialized to `multivariateGaussian` (`ProbabilityTheory.measureReal_descOrderStat_mem_Icc_multivariateGaussian_le`, `ProbabilityTheory.iSup_measureReal_descOrderStat_mem_Icc_multivariateGaussian_le`) and witnessed on a non-diagonal rank-2 correlation matrix (`ProbabilityTheory.anticoncentrationWitness_finThree`).

**Public declarations** (extracted from source; the module docstring lists none)

`inv_millsRatio_lt_one_add_max`, `inv_millsRatio_le_one_add_max`, `integrable_norm_sub`, `integrable_norm`, `integral_norm_sub_mean_le_integral_norm`, `kTildeMaxDensity_le`, `measureReal_kTildeMax_mem_Icc_le`, `measureReal_descOrderStat_mem_Icc_le_sub_mean`, `measureReal_descOrderStat_mem_Icc_le`, `iSup_measureReal_descOrderStat_mem_Icc_le`, `measureReal_descOrderStat_mem_Icc_multivariateGaussian_le`, `iSup_measureReal_descOrderStat_mem_Icc_multivariateGaussian_le`, `anticoncentrationWitness_finThree`

**Literature-linked results**

- *theorem, exact match* — Proves Mills' ratio upper bounds and establishes dimension-free Levy anti-concentration inequalities for arbitrary k-th order statistics of unit-variance Gaussian vectors with arbitrary correlation and mean. (13 declarations; Chernozhukov, Chetverikov & Kato 2014; Gordon 1941)

**Sources**: [David & Nagaraja 2003](https://doi.org/10.1002/0471722162), *Order Statistics*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Chernozhukov, Chetverikov & Kato 2014](https://doi.org/10.1007/s00440-014-0565-9), *Comparison and anti-concentration bounds for maxima of Gaussian random vectors*; [Gordon 1941](https://doi.org/10.1214/aoms/1177731721), *Values of Mills' Ratio of Area to Bounding Ordinate and of the Normal Probability Integral for Large Values of the Argument*


### Finite-Family Order Statistics, Maximizing `k`-Subsets, and Tie-Inclusion Weights

`PaperLib.Probability.Gaussian.OrderStat.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Gaussian/OrderStat/Defs.lean) · 17 public theorems · 2 definitions · 630 lines

Flags: 1 formalization caveat

This module develops deterministic combinatorial and measure-theoretic infrastructure for finite-family decreasing order statistics `Statistics.descOrderStat` on `ι → ℝ`:

1. **Order-statistic counting and measurability API (`Statistics.lt_descOrderStat_iff_card_ge`, `Statistics.descOrderStat_le_iff_card_lt`, `Statistics.descOrderStat_lt_iff_card_lt`, `Statistics.descOrderStat_one`, `Statistics.measurable_descOrderStat`)**: strict and weak counting characterizations, the `k = 1` maximum identity, and Borel measurability complementing `PaperLib.Statistics.MultipleTesting.EValue`.
2. **Maximizing `k`-subsets (`ProbabilityTheory.kSubsetArgmax`)**: the nonempty finset of `k`-element subsets maximizing `∑ j ∈ A, x j`, characterized by `{l | Statistics.descOrderStat x k < x l} ⊆ A ⊆ {l | Statistics.descOrderStat x k ≤ x l}`, so every maximizing subset has minimum entry `Statistics.descOrderStat x k`, with measurable level sets `measurableSet_kSubsetArgmax_eq`.
3. **Tie-inclusion weights (`ProbabilityTheory.tieInclusionWeight`)**: the fraction `ω_j(x)` of maximizing `k`-subsets containing `j`, summing to `k`, satisfying the exact piecewise binomial-ratio formula `tieInclusionWeight_eq`, slice monotonicity `monotone_tieInclusionWeight_slice`, and measurability.

**Public declarations** (extracted from source; the module docstring lists none)

`lt_descOrderStat_iff_card_ge`, `descOrderStat_le_iff_card_lt`, `descOrderStat_lt_iff_card_lt`, `descOrderStat_one`, `measurable_descOrderStat`, `kSubsetArgmax`, `mem_kSubsetArgmax`, `kSubsetArgmax_nonempty`, `mem_kSubsetArgmax_iff`, `inf'_mem_kSubsetArgmax`, `tieInclusionWeight`, `tieInclusionWeight_def`, `tieInclusionWeight_nonneg`, `tieInclusionWeight_le_one`, `sum_tieInclusionWeight`, `tieInclusionWeight_eq`, `monotone_tieInclusionWeight_slice`, `measurableSet_kSubsetArgmax_eq`, `measurable_tieInclusionWeight`

**Literature-linked results**

- *theorem, close match* — Proves threshold-card characterizations and Borel measurability of decreasing order statistics alongside partition-of-unity, slice monotonicity, and measurability of tie-inclusion weights. (17 declarations; Chernozhukov, Chetverikov & Kato 2014; Šidák 1967)

**Sources**: [David & Nagaraja 2003](https://doi.org/10.1002/0471722162), *Order Statistics*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Chernozhukov, Chetverikov & Kato 2014](https://doi.org/10.1007/s00440-014-0565-9), *Comparison and anti-concentration bounds for maxima of Gaussian random vectors*; [Šidák 1967](https://doi.org/10.1080/01621459.1967.10482935), *Rectangular Confidence Regions for the Means of Multivariate Normal Distributions*


### Gaussian Order-Statistic Density Factorization via Residual Projection

`PaperLib.Probability.Gaussian.OrderStat.Density` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Gaussian/OrderStat/Density.lean) · 38 public theorems · 5 definitions · 658 lines

This module develops the Gaussian residual projection, monotone slice weights, and Lebesgue density factorization for randomized tie-broken order statistics of finite Gaussian families with unit marginal variances and arbitrary correlation structure (possibly singular covariance) and mean:

1. **Gaussian residual projection (`ProbabilityTheory.gaussianResidualCoeff`, `ProbabilityTheory.gaussianResidual`)**: orthogonal decomposition `X ω l = X ω j * cov[X · l, X · j; P] + gaussianResidual X P j ω l`, with self-coefficient `1`, upper bound `gaussianResidualCoeff X P l j ≤ 1` from nonnegativity of `Var[X · j - X · l; P]`, and independence `indepFun_eval_gaussianResidual` between `X · j` and `gaussianResidual X P j` for jointly Gaussian `X`.
2. **Monotone slice inclusion weights and density (`ProbabilityTheory.gaussianOrderStatSliceWeight`, `ProbabilityTheory.kTildeMaxWeightSum`, `ProbabilityTheory.kTildeMaxDensity`)**: the slice weight `g_j(y) = ∫ v, tieInclusionWeight k (y Σ_{· j} + v) j ∂(P.map V_j)`, bounded in `[0, 1]`, nondecreasing and measurable in `y`, giving the marginal identity `measureReal_mem_randomArgmaxSet_and_eval_mem_eq` and the centered factorization `kTildeMaxDensity_eq_gaussianPDFReal_mul_kTildeMaxWeightSum`.
3. **Density factorization and absolute continuity (`ProbabilityTheory.hasPDF_kTildeMax`, `ProbabilityTheory.absolutelyContinuous_map_descOrderStat_volume`, `ProbabilityTheory.measureReal_descOrderStat_eq_zero`)**: exact `withDensity` presentation and Radon–Nikodym density of `kTildeMax k (X p.1) p.2`, absolute continuity of the laws of both `kTildeMax` and `Statistics.descOrderStat` with respect to Lebesgue measure, and atomlessness of `Statistics.descOrderStat (X ω) k`.

**Public declarations** (extracted from source; the module docstring lists none)

`gaussianResidualCoeff`, `gaussianResidualCoeff_def`, `gaussianResidualCoeff_zero_measure`, `gaussianResidualCoeff_zero`, `gaussianResidualCoeff_self_eq_one`, `gaussianResidualCoeff_le_one`, `gaussianResidual`, `gaussianResidual_def`, `gaussianResidual_zero`, `gaussianResidual_zero_measure`, `measurable_gaussianResidual`, `eval_eq_mul_gaussianResidualCoeff_add_gaussianResidual`, `indepFun_eval_gaussianResidual`, `gaussianOrderStatSliceWeight`, `gaussianOrderStatSliceWeight_def`, `gaussianOrderStatSliceWeight_zero_measure`, `gaussianOrderStatSliceWeight_nonneg`, `gaussianOrderStatSliceWeight_le_one`, `monotone_gaussianOrderStatSliceWeight`, `measurable_gaussianOrderStatSliceWeight`, `integral_indicator_mul_tieInclusionWeight_eq`, `measureReal_mem_randomArgmaxSet_and_eval_mem_eq`, `kTildeMaxWeightSum`, `kTildeMaxWeightSum_def`, `kTildeMaxWeightSum_zero`, `kTildeMaxWeightSum_zero_measure`, `monotone_kTildeMaxWeightSum`, `kTildeMaxWeightSum_nonneg`, `kTildeMaxDensity`, `kTildeMaxDensity_def`, `kTildeMaxDensity_zero`, `kTildeMaxDensity_zero_measure`, `kTildeMaxDensity_nonneg`, `measurable_kTildeMaxDensity`, `kTildeMaxDensity_eq_gaussianPDFReal_mul_kTildeMaxWeightSum`, `measureReal_kTildeMax_mem_eq_setIntegral`, `integrable_kTildeMaxDensity`, `map_kTildeMax_eq_withDensity`, `hasPDF_kTildeMax`, `pdf_kTildeMax_ae_eq` …

**Literature-linked results**

- *theorem, close match* — Proves independence of a unit-variance Gaussian coordinate from its residual, monotone slice-weight bounds, exact Lebesgue density factorization of randomized order statistics, and absolute continuity of Gaussian order statistics. (38 declarations; Chernozhukov, Chetverikov & Kato 2014; Plackett 1954)

**Sources**: [David & Nagaraja 2003](https://doi.org/10.1002/0471722162), *Order Statistics*; [Tong 1990](https://doi.org/10.1007/978-1-4613-9655-0), *The Multivariate Normal Distribution*; [Chernozhukov, Chetverikov & Kato 2014](https://doi.org/10.1007/s00440-014-0565-9), *Comparison and anti-concentration bounds for maxima of Gaussian random vectors*; [Plackett 1954](https://doi.org/10.1093/biomet/41.3-4.351), *A reduction formula for normal multivariate integrals*


### Randomized Tie-Breaking for Finite-Family Order Statistics

`PaperLib.Probability.Gaussian.OrderStat.TieBreaking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Gaussian/OrderStat/TieBreaking.lean) · 17 public theorems · 7 definitions · 783 lines

Flags: 2 formalization caveats

This module constructs the randomized tie-breaking surrogate `ProbabilityTheory.kTildeMax` over `ProbabilityTheory.OrderStatTieSpace`, together with its uniform marginal laws, coupling lower bound, level-set dominance, and marginal integral decomposition:

1. **Tie-breaking space and uniform measure (`ProbabilityTheory.OrderStatTieSpace`, `ProbabilityTheory.tieMeasure`)**: product structure of permutations of `k`-subsets and permutations of coordinate indices, equipped with the discrete measurable space, finiteness/decidable equality instances, and the uniform probability measure.
2. **Randomized argmax selection and surrogate (`ProbabilityTheory.permArgmin`, `ProbabilityTheory.randomArgmaxSet`, `ProbabilityTheory.randomArgmaxIndex`, `ProbabilityTheory.kTildeMax`)**: uniform selection of a maximizing `k`-subset and coordinate index within it, membership laws, upper bound by the coordinate maximum, and joint measurability.
3. **Marginal laws and coupling bounds (`ProbabilityTheory.tieMeasure_randomArgmaxSet_eq`, `ProbabilityTheory.tieMeasure_mem_randomArgmaxSet_eq`, `ProbabilityTheory.tieMeasure_randomArgmaxIndex_eq`, `ProbabilityTheory.measureReal_descOrderStat_eq_kTildeMax_ge`, `ProbabilityTheory.measureReal_descOrderStat_mem_le_mul_kTildeMax`, `ProbabilityTheory.measureReal_kTildeMax_mem_eq_sum`)**: exact uniform marginal laws, the `1 / k` coupling lower bound, `k`-factor level-set dominance for `Statistics.descOrderStat`, and the weighted marginal integral formula.

**Public declarations** (extracted from source; the module docstring lists none)

`OrderStatTieSpace`, `tieMeasure`, `tieMeasure_def`, `permArgmin`, `permArgmin_singleton`, `randomArgmaxSet`, `randomArgmaxSet_def`, `randomArgmaxIndex`, `randomArgmaxIndex_def`, `kTildeMax`, `kTildeMax_def`, `kTildeMax_const`, `randomArgmaxSet_mem_kSubsetArgmax`, `randomArgmaxIndex_mem_randomArgmaxSet`, `kTildeMax_one`, `kTildeMax_le_max`, `measurable_kTildeMax`, `tieMeasure_randomArgmaxSet_eq`, `tieMeasure_mem_randomArgmaxSet_eq`, `tieMeasure_randomArgmaxIndex_eq`, `measureReal_descOrderStat_eq_kTildeMax_ge`, `measureReal_descOrderStat_mem_le_mul_kTildeMax`, `measureReal_kTildeMax_mem_eq_sum`

**Literature-linked results**

- *theorem, close match* — Proves uniform conditional selection over maximizing subsets and coordinates together with exact tail-probability equality and interval anti-concentration dominance between descOrderStat and kTildeMax. (17 declarations; Chernozhukov, Chetverikov & Kato 2014; Gordon, Litvak, Schütt & Werner 2006)

**Sources**: [David & Nagaraja 2003](https://doi.org/10.1002/0471722162), *Order Statistics*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Chernozhukov, Chetverikov & Kato 2014](https://doi.org/10.1007/s00440-014-0565-9), *Comparison and anti-concentration bounds for maxima of Gaussian random vectors*; [Gordon, Litvak, Schütt & Werner 2006](https://doi.org/10.1090/s0002-9939-06-08453-x), *On the minimum of several random variables*


### Quantitative Gaussian Comparison Inequalities for Order Statistics

`PaperLib.Probability.Gaussian.OrderStatComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Gaussian/OrderStatComparison.lean) · 4 public theorems · 1 definitions · 1,075 lines

This module establishes quantitative Gaussian comparison inequalities for the joint lower-tail probabilities of row order statistics of Gaussian arrays with independent columns, proved under standard Lean axioms by bivariate normal convolution identities and smooth Gaussian interpolation.

**Main declarations**

- `ProbabilityTheory.orderStatComparisonConst`, `ProbabilityTheory.orderStatComparisonConst_def`, `ProbabilityTheory.orderStatComparisonConst_pos`: explicit positive comparison constant depending only on the number of columns `d`, rank `r`, and correlation bound `δ ∈ [0, 1)`.
- `ProbabilityTheory.orderStat_gaussian_comparison_le`, `ProbabilityTheory.orderStat_gaussian_comparison_le_of_hasGaussianLaw`: quantitative Gaussian comparison inequality bounding the difference in joint lower-tail probabilities of order statistics in terms of the columnwise covariance differences and bivariate upper-tail decay.

**Literature-linked results**

- *theorem, close match* — Proves quantitative Gaussian comparison inequalities bounding differences of joint lower-tail probabilities of row order statistics of Gaussian arrays with independent columns. (4 declarations; Berman 1964; Plackett 1954; Chernozhukov, Chetverikov & Kato 2014)

**Sources**: [Leadbetter, Lindgren & Rootzén 1983](https://doi.org/10.1007/978-1-4612-5449-2), *Extremes and Related Properties of Random Sequences and Processes*; [David & Nagaraja 2003](https://doi.org/10.1002/0471722162), *Order Statistics*; [Tong 1990](https://doi.org/10.1007/978-1-4613-9655-0), *The Multivariate Normal Distribution*; [Berman 1964](https://doi.org/10.1214/aoms/1177703551), *Limit Theorems for the Maximum Term in Stationary Sequences*; [Plackett 1954](https://doi.org/10.1093/biomet/41.3-4.351), *A reduction formula for normal multivariate integrals*; [Chernozhukov, Chetverikov & Kato 2014](https://doi.org/10.1007/s00440-014-0565-9), *Comparison and anti-concentration bounds for maxima of Gaussian random vectors*


### Slepian's Inequality and Smooth Order-Statistic Approximation

`PaperLib.Probability.Gaussian.OrderStatSlepian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Gaussian/OrderStatSlepian.lean) · 19 public theorems · 5 definitions · 1,050 lines

This module establishes Slepian's comparison inequality for order statistics of Gaussian arrays with independent columns and derives classical Slepian's lemma for centered unit-variance multivariate Gaussian vectors, proved under standard Lean axioms by smooth Gaussian mollification and Gaussian interpolation. It also exports the smooth order-statistic indicator approximation and its derivative bounds and limit lemmas for downstream quantitative Gaussian comparison.

**Main declarations**

- `ProbabilityTheory.smoothInd`, `ProbabilityTheory.smoothInd_def`, `ProbabilityTheory.smoothInd_apply`, `ProbabilityTheory.smoothInd_mem_Icc`, `ProbabilityTheory.contDiff_smoothInd`: smooth Gaussian step indicator `x ↦ Φ((u - x) / ε)` and its bounds and `C²` regularity.
- `ProbabilityTheory.smoothOrderStat`, `ProbabilityTheory.smoothOrderStat_def`, `ProbabilityTheory.smoothOrderStat_nonneg`, `ProbabilityTheory.smoothOrderStat_le_one`, `ProbabilityTheory.contDiff_smoothOrderStat`, `ProbabilityTheory.abs_partial₁_smoothOrderStat_le`, `ProbabilityTheory.continuous_partial₂_smoothOrderStat`, `ProbabilityTheory.partial₂_smoothOrderStat_ne_nonneg`, `ProbabilityTheory.partial₂_smoothOrderStat_le_sum`, `ProbabilityTheory.exists_bound_partial₂_smoothOrderStat`, `ProbabilityTheory.tendsto_integral_smoothOrderStat`: multilinear smooth order-statistic product functional, derivative bounds, and convergence in expectation as `ε → 0⁺`.
- `ProbabilityTheory.array_hasLaw_orderStat`: covariance-matrix reduction for `HasGaussianLaw` arrays.
- `ProbabilityTheory.orderStat_slepian_le`, `ProbabilityTheory.orderStat_slepian_le_of_hasGaussianLaw`: Slepian's comparison inequality for the `r`-th largest order statistics of Gaussian arrays with independent columns.
- `ProbabilityTheory.slepian_le`, `ProbabilityTheory.slepian_le_of_hasGaussianLaw`: classical Slepian's lemma for centered unit-variance multivariate Gaussian vectors.

**Literature-linked results**

- *theorem, exact match* — Proves C^infty regularity and nonnegativity of mixed partial derivatives of smooth order-statistic surrogates, establishing Slepian's inequality for row order statistics of Gaussian arrays and classical Slepian's lemma. (19 declarations; Slepian 1962; Gordon 1985; Plackett 1954)

**Sources**: [Leadbetter, Lindgren & Rootzén 1983](https://doi.org/10.1007/978-1-4612-5449-2), *Extremes and Related Properties of Random Sequences and Processes*; [Adler & Taylor 2007](https://doi.org/10.1007/978-0-387-48116-6), *Random Fields and Geometry*; [Tong 1990](https://doi.org/10.1007/978-1-4613-9655-0), *The Multivariate Normal Distribution*; [Slepian 1962](https://doi.org/10.1002/j.1538-7305.1962.tb02419.x), *The One-Sided Barrier Problem for Gaussian Noise*; [Gordon 1985](https://doi.org/10.1007/bf02759761), *Some inequalities for Gaussian processes and applications*; [Plackett 1954](https://doi.org/10.1093/biomet/41.3-4.351), *A reduction formula for normal multivariate integrals*


### Gaussian Correlation Interpolation and Overlap Correlation Functionals

`PaperLib.Probability.Gaussian.Overlap.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Gaussian/Overlap/Basic.lean) · 28 public theorems · 3 definitions · 401 lines

Flags: 2 formalization caveats

This module defines the affine-orthogonal Gaussian correlation interpolation `PaperLib.ProbabilityTheory.gaussianCorrInterp` and the Gaussian overlap correlation functionals `PaperLib.ProbabilityTheory.gaussianOverlapCorr` ($\Gamma_A(\tau)$) and `PaperLib.ProbabilityTheory.normalizedGaussianOverlapCorr` ($\chi_A(\tau)$), and establishes their foundational algebraic, distributional, integrability, coordinate-decomposition, and endpoint properties.

**Main definitions**

- `PaperLib.ProbabilityTheory.gaussianCorrInterp`: the correlation interpolation $I_\tau(g, g') = (1 - \tau) g + \sqrt{2\tau - \tau^2}\,g'$.
- `PaperLib.ProbabilityTheory.gaussianOverlapCorr`: $\Gamma_A(\tau) = \mathbb{E}[\langle A(G), A(I_\tau(G, G'))\rangle]$ under `stdGaussian (EuclideanSpace ℝ ι)`.
- `PaperLib.ProbabilityTheory.normalizedGaussianOverlapCorr`: $\chi_A(\tau) = N^{-1} \Gamma_A(\tau)$ for `A : EuclideanSpace ℝ ι → EuclideanSpace ℝ (Fin N)`.

**Main results**

- `PaperLib.ProbabilityTheory.measurePreserving_gaussianCorrInterp`: rotational pushforward invariance $(I_\tau)_\#(\gamma_F \otimes \gamma_F) = \gamma_F$ for $\tau \in [0, 1]$ on every finite-dimensional real inner product space $F$.
- `PaperLib.ProbabilityTheory.integrable_inner_comp_gaussianCorrInterp_of_lipschitzWith`, `PaperLib.ProbabilityTheory.gaussianOverlapCorr_eq_sum_coords`, `PaperLib.ProbabilityTheory.normalizedGaussianOverlapCorr_eq_sum_coords`: integrability and coordinate decomposition for Lipschitz observables.
- `PaperLib.ProbabilityTheory.gaussianOverlapCorr_zero`, `PaperLib.ProbabilityTheory.gaussianOverlapCorr_one`, `PaperLib.ProbabilityTheory.normalizedGaussianOverlapCorr_zero`, `PaperLib.ProbabilityTheory.normalizedGaussianOverlapCorr_one`: endpoint evaluations at $\tau = 0$ and $\tau = 1$.

**Sources**: [Panchenko 2013](https://doi.org/10.1007/978-1-4614-6289-7), *The Sherrington-Kirkpatrick Model*; [Friedli & Velenik 2017](https://doi.org/10.1017/9781316882603), *Statistical Mechanics of Lattice Systems: A Concrete Mathematical Introduction*; [Guerra & Toninelli 2002](https://doi.org/10.1007/s00220-002-0699-y), *The Thermodynamic Limit in Mean Field Spin Glass Models*; [Talagrand 2009](https://doi.org/10.1007/s00440-009-0242-6), *Construction of pure states in mean field models for spin glasses*


### Sharp Sub-Gaussian Concentration of Correlated Gaussian Inner Products and Parameter Optimality

`PaperLib.Probability.Gaussian.Overlap.Concentration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Gaussian/Overlap/Concentration.lean) · 9 public theorems · 1 definitions · 640 lines

This module establishes the sharp joint Euclidean Lipschitz bound and two-sided sub-Gaussian concentration inequality for normalized correlated inner products `N⁻¹ * ⟪A g, A (gaussianCorrInterp τ g g')⟫` under `stdGaussian × stdGaussian`, together with linear equality witnesses attaining the $L^2$ slope bound and a counterexample demonstrating that the radial scale factor $B$ in the concentration exponent denominator $8 B L^2$ is necessary.

**Main definitions**

- `PaperLib.ProbabilityTheory.splitSumEuclidean`: canonical Euclidean splitting `EuclideanSpace ℝ (ι ⊕ ι) → EuclideanSpace ℝ ι × EuclideanSpace ℝ ι`.

**Main results**

- `PaperLib.ProbabilityTheory.lipschitzWith_normalizedInnerComp_gaussianCorrInterp`: sharp joint Euclidean Lipschitz constant $2 L \sqrt{B} / \sqrt{N}$ on `EuclideanSpace ℝ (ι ⊕ ι)`.
- `PaperLib.ProbabilityTheory.measureReal_abs_normalizedInner_sub_corr_ge_le`: sharp two-sided sub-Gaussian concentration bound `≤ 2 * exp (-N * t ^ 2 / (8 * B * L ^ 2))` for all $\tau \in [0, 1]$ and $t \ge 0$.
- `PaperLib.ProbabilityTheory.measureReal_abs_normalizedInner_sub_corr_ge_le_of_unitScale`: unit-scale specialization ($B = 1$) with exponent `-N * t ^ 2 / (8 * L ^ 2)`.
- `PaperLib.ProbabilityTheory.gaussianOverlapCorr_coord`: exact witness $\Gamma_{g \mapsto g_{i_0}}(\tau) = 1 - \tau$.
- `PaperLib.ProbabilityTheory.normalizedGaussianOverlapCorr_id`: exact identity witness $\chi_{\mathrm{id}}(\tau) = 1 - \tau$.
- `PaperLib.ProbabilityTheory.exists_oneLipschitz_violating_unitScale_concentration`: explicit $1$-Lipschitz witness with $\|A(g)\| \le \sqrt{100 N}$ violating the $B = 1$ tail bound for every nonempty finite $\iota$ and $N \ge 1$.

**Sources**: [Panchenko 2013](https://doi.org/10.1007/978-1-4614-6289-7), *The Sherrington-Kirkpatrick Model*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Guerra & Toninelli 2002](https://doi.org/10.1007/s00220-002-0699-y), *The Thermodynamic Limit in Mean Field Spin Glass Models*; [Talagrand 2009](https://doi.org/10.1007/s00440-009-0242-6), *Construction of pure states in mean field models for spin glasses*


### Monotonicity and Quadratic-Constant Lipschitz Regularity of Gaussian Overlap Correlations

`PaperLib.Probability.Gaussian.Overlap.Regularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Gaussian/Overlap/Regularity.lean) · 15 public theorems · 0 definitions · 1,038 lines

This module proves that for every finite index set $\iota$ and every $L$-Lipschitz observable $A : \mathbb{R}^\iota \to \mathbb{R}^N$ ($L \ge 0$), the Gaussian overlap correlation functionals $\Gamma_f$ (for scalar $L$-Lipschitz $f : \mathbb{R}^\iota \to \mathbb{R}$) and $\chi_A$ (for vector $L$-Lipschitz $A : \mathbb{R}^\iota \to \mathbb{R}^N$) satisfy the two-sided increment bound $0 \le \chi_A(\tau_1) - \chi_A(\tau_2) \le L^2 (\tau_2 - \tau_1)$ for all $0 \le \tau_1 \le \tau_2 \le 1$, and are therefore non-increasing, $L^2$-Lipschitz, continuous, and nonnegative on $[0, 1]$.

**Main results**

- `PaperLib.ProbabilityTheory.integral_mul_rot_eq_integral_sq_integral`: three-Gaussian half-angle conditional-square factorization proving nonnegativity of rotational Gaussian correlations.
- `PaperLib.ProbabilityTheory.integral_coord_mul_eq_integral_partial_stdGaussian`: coordinatewise Gaussian integration by parts on `EuclideanSpace ℝ ι`.
- `PaperLib.ProbabilityTheory.hasDerivAt_rotCorr_stdGaussian`: exact rotational derivative $\psi_f'(\theta) = -\sin\theta \sum_{i \in \iota} \psi_{\partial_i f}(\theta)$.
- `PaperLib.ProbabilityTheory.gaussianOverlapCorr_sub_mem_Icc`: two-sided increment bound $0 \le \Gamma_f(\tau_1) - \Gamma_f(\tau_2) \le L^2 (\tau_2 - \tau_1)$ for scalar $L$-Lipschitz observables.
- `PaperLib.ProbabilityTheory.antitoneOn_gaussianOverlapCorr`, `PaperLib.ProbabilityTheory.lipschitzOnWith_gaussianOverlapCorr`, `PaperLib.ProbabilityTheory.continuousOn_gaussianOverlapCorr`, `PaperLib.ProbabilityTheory.gaussianOverlapCorr_nonneg`: scalar monotonicity, $L^2$-Lipschitzness, continuity, and nonnegativity on $[0, 1]$.
- `PaperLib.ProbabilityTheory.normalizedGaussianOverlapCorr_sub_mem_Icc`, `PaperLib.ProbabilityTheory.antitoneOn_normalizedGaussianOverlapCorr`, `PaperLib.ProbabilityTheory.lipschitzOnWith_normalizedGaussianOverlapCorr`, `PaperLib.ProbabilityTheory.continuousOn_normalizedGaussianOverlapCorr`, `PaperLib.ProbabilityTheory.normalizedGaussianOverlapCorr_nonneg`: vector counterparts for $\chi_A$.

**Sources**: [Panchenko 2013](https://doi.org/10.1007/978-1-4614-6289-7), *The Sherrington-Kirkpatrick Model*; [Chatterjee 2014](https://doi.org/10.1007/978-3-319-03886-5), *Superconcentration and Related Topics*; [Guerra & Toninelli 2002](https://doi.org/10.1007/s00220-002-0699-y), *The Thermodynamic Limit in Mean Field Spin Glass Models*; [Talagrand 2009](https://doi.org/10.1007/s00440-009-0242-6), *Construction of pure states in mean field models for spin glasses*


### Polar Complexification and Real-Gaussian Complex Polynomial Hypercontractivity

`PaperLib.Probability.Gaussian.PolarComplexification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Gaussian/PolarComplexification.lean) · 19 public theorems · 2 definitions · 728 lines

This module develops polar averaging complexification and hypercontractive moment bounds (`q ≥ 2`) for complex-valued multivariate polynomials evaluated on independent standard real Gaussians:

1. **Real and imaginary polynomial splitting**: decomposing a complex multivariate polynomial `P : MvPolynomial ι ℂ` into real and imaginary parts `mvPolyRe P` and `mvPolyIm P` with support and total-degree bounds.
2. **Polar averaging & intermediate-value rotation complexification**: proving the polar averaging identity over `[0, 2π]` and lifting any uniform `L^q`-to-`L²` bound on real linear projections `cos θ * (Z ω).re + sin θ * (Z ω).im` to the complex norm `‖Z ω‖` via IVT decorrelation and convexity of `t ↦ t ^ (q / 2)`.
3. **Complex polynomial hypercontractivity on real product Gaussians**: proving `L^p` membership and sharp `q ≥ 2` moment bounds for `MvPolynomial.eval (fun i ↦ (g i : ℂ)) P` under `Measure.pi (fun _ ↦ gaussianReal 0 1)` and arbitrary `HasLaw` pushforwards.

**Main declarations**

- `ProbabilityTheory.mvPolyRe`, `ProbabilityTheory.mvPolyRe_def`, `ProbabilityTheory.mvPolyIm`, `ProbabilityTheory.mvPolyIm_def`, `ProbabilityTheory.coeff_mvPolyRe`, `ProbabilityTheory.coeff_mvPolyIm`, `ProbabilityTheory.support_mvPolyRe_subset`, `ProbabilityTheory.support_mvPolyIm_subset`, `ProbabilityTheory.totalDegree_mvPolyRe_le`, `ProbabilityTheory.totalDegree_mvPolyIm_le`, `ProbabilityTheory.eval_mvPolyRe`, `ProbabilityTheory.eval_mvPolyIm`.
- `ProbabilityTheory.intervalIntegral_abs_re_mul_cexp_rpow`, `ProbabilityTheory.intervalIntegral_abs_sin_rpow_eq_cos`, `ProbabilityTheory.intervalIntegral_abs_cos_rpow_pos`, `ProbabilityTheory.integral_norm_rpow_le_of_real_linear_combo`.
- `ProbabilityTheory.memLp_eval_real_pi_gaussianReal`, `ProbabilityTheory.pi_gaussianReal_complex_eval_rpow_le`, `ProbabilityTheory.pi_gaussianReal_complex_hypercontractivity_of_totalDegree_le`, `ProbabilityTheory.HasLaw.integral_norm_eval_rpow_le_of_totalDegree_le`, `ProbabilityTheory.HasLaw.complex_moment_le_of_totalDegree_le`.

**Literature-linked results**

- *theorem, exact match* — Proves degree preservation, trigonometric polar-averaging identities, and sharp hypercontractive L^q moment bounds for complex multivariate polynomials evaluated on independent standard real Gaussians. (19 declarations; Beckner 1975; Nelson 1973)

**Sources**: [Janson 1997](https://doi.org/10.1017/cbo9780511526169), *Gaussian Hilbert Spaces*; [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Beckner 1975](https://doi.org/10.2307/1970980), *Inequalities in Fourier Analysis*; [Nelson 1973](https://doi.org/10.1016/0022-1236(73)90025-6), *The free Markoff field*


### Discrete Pólya Covariance Kernels, Convex Truncation, and Stationary Correlation Bounds

`PaperLib.Probability.Gaussian.PolyaKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Gaussian/PolyaKernel.lean) · 26 public theorems · 4 definitions · 906 lines

This module proves the discrete Pólya theorem on positive-semidefinite Toeplitz kernels generated by convex sequences tending to zero, develops the Mittal–Ylvisaker convex truncation of stationary correlation sequences, proves the strict spectral-gap bound `sup_{n ≥ 1} |r n| < 1` for stationary correlation kernels tending to zero, and provides an explicit slowly decaying convex correlation witness `n ↦ √(2 / log (e² + n))`.

**Main definitions and results**

- `ProbabilityTheory.IsConvexSeq`: Discrete convexity predicate `∀ n, 2 * c (n + 1) ≤ c n + c (n + 2)`.
- `ProbabilityTheory.IsConvexSeq.antitone_of_tendsto_zero`, `ProbabilityTheory.IsConvexSeq.nonneg_of_tendsto_zero`: A convex sequence converging to `0` is antitone and nonnegative.
- `ProbabilityTheory.triangularTent` and `ProbabilityTheory.isCovarianceKernel_triangularTent`: Discrete triangular tent kernels `k ↦ max (1 - k / N) 0` are positive-semidefinite Toeplitz covariance kernels on `ℤ`.
- `ProbabilityTheory.isCovarianceKernel_of_convex_tendsto_zero`: **Discrete Pólya's theorem** — every convex sequence `c : ℕ → ℝ` with `c n → 0` generates a covariance kernel `(i, j) ↦ c (i - j).natAbs` on `ℤ`.
- `ProbabilityTheory.convexTruncCorr` and `ProbabilityTheory.isCovarianceKernel_convexTruncCorr`: **Mittal–Ylvisaker convex truncation** `k ↦ max ((r k - r m) / (1 - r m)) 0` preserves discrete convexity, vanishes for `k ≥ m`, decomposes `r k` as a convex combination for `k ≤ m`, and generates a covariance kernel on `ℤ`.
- `ProbabilityTheory.exists_sup_abs_corr_lt_one`: Any stationary covariance kernel on `ℤ` with `r 0 = 1` and `r n → 0` satisfies `∃ δ ∈ [0, 1), ∀ n ≥ 1, |r n| ≤ δ`.
- `ProbabilityTheory.invSqrtLogCorr`: Explicit convex correlation sequence `n ↦ √(2 / Real.log (Real.exp 2 + n))` with `r 0 = 1`, `r n → 0`, `r n * log n → ∞`, and eventual monotonicity of `n ↦ r n * log n`.

**Literature-linked results**

- *theorem, exact match* — Proves Polya's positive-semidefiniteness theorem for convex sequences tending to zero, positive-semidefiniteness and spectral-gap properties of Mittal-Ylvisaker truncations, and slow-decay correlation witnesses. (26 declarations; Pólya 1949; Mittal & Ylvisaker 1975)

**Sources**: [Leadbetter, Lindgren & Rootzén 1983](https://doi.org/10.1007/978-1-4612-5449-2), *Extremes and Related Properties of Random Sequences and Processes*; [Piterbarg 2012](https://doi.org/10.1090/mmono/148), *Asymptotic Methods in the Theory of Gaussian Processes and Fields*; [Pólya 1949](https://openalex.org/W1562638189), *Remarks on Characteristic Functions*; [Mittal & Ylvisaker 1975](https://doi.org/10.1016/0304-4149(75)90002-2), *Limit distributions for the maxima of stationary Gaussian processes*


### Marcus's Permanent Inequality, Gaussian Product Inequalities, and Frenkel's Theorem

`PaperLib.Probability.Gaussian.Product.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Gaussian/Product/Basic.lean) · 19 public theorems · 9 definitions · 1,417 lines

Flags: states conjecture(s)

This module establishes the foundations of the Gaussian product inequality (GPI) program:

1. **Marcus's permanent inequality** for real positive-semidefinite matrices: `∏ i, S i i ≤ S.permanent`, nonnegativity `0 ≤ S.permanent`, and the sharp diagonal equality characterization when every diagonal entry is nonzero.
2. **Canonical definitions and universal probability-space transfer**: `PaperLib.ProbabilityTheory.GaussianProductInequality`, the open `PaperLib.ProbabilityTheory.GaussianProductConjecture`, and transfer lemmas lifting inequalities and independence equality characterizations from `multivariateGaussian 0 S` to arbitrary centered jointly Gaussian random vectors `HasGaussianLaw (fun ω i ↦ X i ω) P` on any probability space `(Ω, P)`.
3. **Frenkel's theorem (2008)**: `S.permanent ≤ ∫ x, (∏ i, x i ^ 2) ∂(multivariateGaussian 0 S)` via complex Wick polynomials, yielding `PaperLib.ProbabilityTheory.gaussianProductInequality_two` (the complete exponent-`2` case $\mathrm{GPI}_n(2, \dots, 2)$ with its non-degenerate equality characterization) and the arbitrary-space corollary `PaperLib.ProbabilityTheory.HasGaussianLaw.prod_integral_sq_le_integral_prod_sq`.
4. **Sharpness and non-vacuity witnesses**: a symmetric indefinite `3 × 3` matrix violating Marcus's permanent inequality (`-2 < -1`), and a singular rank-`1` positive-semidefinite `3 × 3` matrix witnessing sharpness of the non-zero diagonal hypothesis in the GPI equality characterization.

**Main declarations**

- **Marcus's permanent inequality**: `PaperLib.Matrix.PosSemidef.prod_diag_le_permanent`, `PaperLib.Matrix.PosSemidef.permanent_eq_prod_diag_iff`, `PaperLib.Matrix.PosSemidef.permanent_nonneg`.
- **Gaussian product inequality & conjecture**: `PaperLib.ProbabilityTheory.GaussianProductInequality`, `PaperLib.ProbabilityTheory.gaussianProductInequality_def`, `PaperLib.ProbabilityTheory.HasGaussianLaw.posSemidef_covMatrix`, `PaperLib.ProbabilityTheory.HasGaussianLaw.hasLaw_toLp_multivariateGaussian_zero`, `PaperLib.ProbabilityTheory.HasGaussianLaw.iIndepFun_iff_cov_eq_zero`, `PaperLib.ProbabilityTheory.GaussianProductInequality.ineq_of_hasGaussianLaw`, `PaperLib.ProbabilityTheory.GaussianProductInequality.eq_iff_of_hasGaussianLaw`, `PaperLib.ProbabilityTheory.GaussianProductInequality.eq_iff_iIndepFun_of_hasGaussianLaw`, `PaperLib.ProbabilityTheory.GaussianProductInequality.apply_hasGaussianLaw`, `PaperLib.ProbabilityTheory.GaussianProductInequality.even_pow_of_hasGaussianLaw`, `PaperLib.ProbabilityTheory.GaussianProductConjecture`, `PaperLib.ProbabilityTheory.gaussianProductConjecture_def`, `PaperLib.ProbabilityTheory.gaussianProductConjecture_iff_even_pos`.
- **Frenkel's theorem**: `PaperLib.ProbabilityTheory.permanent_le_integral_prod_sq_multivariateGaussian_zero`, `PaperLib.ProbabilityTheory.gaussianProductInequality_two`, `PaperLib.ProbabilityTheory.HasGaussianLaw.prod_integral_sq_le_integral_prod_sq`.
- **Sharpness witnesses**: `PaperLib.Matrix.not_prod_diag_le_permanent_of_not_posSemidef`, `PaperLib.ProbabilityTheory.exists_posSemidef_fin3_eq_not_diag`.

**Sources**: [Janson 1997](https://doi.org/10.1017/cbo9780511526169), *Gaussian Hilbert Spaces*; [Muirhead 1982](https://doi.org/10.1002/9780470316559), *Aspects of Multivariate Statistical Theory*; [Li & Wei 2010](https://doi.org/10.1007/s10959-010-0329-0), *A Gaussian Inequality for Expected Absolute Products*; [Frenkel 2008](https://doi.org/10.4310/mrl.2008.v15.n2.a12), *Pfaffians, hafnians and products of real linear functionals*


### Gaussian Polynomial Calculus: Integration by Parts and Covariance Differentiation

`PaperLib.Probability.Gaussian.Product.Calculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Gaussian/Product/Calculus.lean) · 36 public theorems · 7 definitions · 1,024 lines

This module develops polynomial Gaussian calculus for centered multivariate Gaussian laws `multivariateGaussian 0 S` and centered jointly Gaussian random vectors, building on the combinatorial Isserlis–Wick expansion in `PaperLib.Probability.Moments.Isserlis`:

1. **Symmetric off-diagonal elementary matrices** (`PaperLib.Matrix.symmOffDiag`), representing the unit symmetric perturbation `E_{ij} + E_{ji}` of an off-diagonal covariance entry.
2. **Combinatorial Wick / Isserlis polynomials** (`PaperLib.ProbabilityTheory.gaussMonomialPoly` and `PaperLib.ProbabilityTheory.gaussMvPoly`), smooth on `Matrix ι ι ℝ` (with the elementwise norm) and agreeing with multivariate Gaussian expectations whenever `S.PosSemidef`.
3. **Multivariate Gaussian integration by parts (Stein identity)** for monomials, multivariate polynomials under `multivariateGaussian 0 S`, and centered jointly Gaussian random vectors.
4. **Off-diagonal covariance differentiation (Price's identity)** differentiating `t ↦ gaussMonomialPoly m (S + t • PaperLib.Matrix.symmOffDiag i j)` and `t ↦ gaussMvPoly h (S + t • PaperLib.Matrix.symmOffDiag i j)` for `i ≠ j`, together with the corresponding expectation identities for `multivariateGaussian 0 S`.
5. **Non-vacuity and sharpness witnesses**: concrete bivariate evaluation of `gaussMonomialPoly ![2, 2]` on `Matrix.of fun a b : Fin 2 ↦ if a = b then 1 else t` (`1 + 2 * t ^ 2`, derivative `4 * t`), and a diagonal sharpness witness (`i = j = 0`, `m = ![2]`) showing that `i ≠ j` is essential for the unit coefficient (versus `1 / 2` on the diagonal).

**Main declarations**

- **Symmetric off-diagonal elementary matrix (`PaperLib.Matrix`)**: `PaperLib.Matrix.symmOffDiag`, `PaperLib.Matrix.symmOffDiag_def`, `PaperLib.Matrix.symmOffDiag_apply`, `PaperLib.Matrix.symmOffDiag_comm`, `PaperLib.Matrix.isSymm_symmOffDiag`.
- **Wick / Isserlis polynomials (`PaperLib.ProbabilityTheory`)**: `PaperLib.ProbabilityTheory.gaussMonomialPoly`, `PaperLib.ProbabilityTheory.gaussMonomialPoly_def`, `PaperLib.ProbabilityTheory.gaussMonomialPoly_zero_exp`, `PaperLib.ProbabilityTheory.gaussMonomialPoly_of_odd`, `PaperLib.ProbabilityTheory.ContDiff.gaussMonomialPoly`, `PaperLib.ProbabilityTheory.contDiff_gaussMonomialPoly`, `PaperLib.ProbabilityTheory.integral_prod_pow_multivariateGaussian_zero_eq_gaussMonomialPoly`, `PaperLib.ProbabilityTheory.gaussMvPoly`, `PaperLib.ProbabilityTheory.gaussMvPoly_def`, `PaperLib.ProbabilityTheory.gaussMvPoly_zero`, `PaperLib.ProbabilityTheory.gaussMvPoly_C`, `PaperLib.ProbabilityTheory.gaussMvPoly_monomial`, `PaperLib.ProbabilityTheory.gaussMvPoly_add`, `PaperLib.ProbabilityTheory.gaussMvPoly_smul`, `PaperLib.ProbabilityTheory.ContDiff.gaussMvPoly`, `PaperLib.ProbabilityTheory.contDiff_gaussMvPoly`, `PaperLib.ProbabilityTheory.integrable_eval_mvPolynomial_multivariateGaussian_zero`, `PaperLib.ProbabilityTheory.integral_eval_mvPolynomial_multivariateGaussian_zero`.
- **Gaussian integration by parts (Stein identity)**: `PaperLib.ProbabilityTheory.gaussMonomialPoly_ibp`, `PaperLib.ProbabilityTheory.gaussMvPoly_X_mul`, `PaperLib.ProbabilityTheory.integral_mul_prod_pow_multivariateGaussian_zero`, `PaperLib.ProbabilityTheory.integral_mul_eval_mvPolynomial_multivariateGaussian_zero`, `PaperLib.ProbabilityTheory.HasGaussianLaw.integral_mul_eval_mvPolynomial`.
- **Off-diagonal covariance differentiation (Price's identity)**: `PaperLib.ProbabilityTheory.hasDerivAt_gaussMonomialPoly_symmOffDiag_zero`, `PaperLib.ProbabilityTheory.hasDerivAt_gaussMonomialPoly_symmOffDiag`, `PaperLib.ProbabilityTheory.hasDerivAt_gaussMvPoly_symmOffDiag`, `PaperLib.ProbabilityTheory.hasDerivAt_gaussMvPoly_symmOffDiag_zero`, `PaperLib.ProbabilityTheory.hasDerivAt_gaussMvPoly_symmOffDiag_zero_eq_integral`, `PaperLib.ProbabilityTheory.hasDerivAt_integral_eval_mvPolynomial_symmOffDiag`.
- **Non-vacuity & sharpness witnesses**: `PaperLib.ProbabilityTheory.gaussMonomialPoly_two_two_fin_two`, `PaperLib.ProbabilityTheory.deriv_gaussMonomialPoly_two_two_fin_two`, `PaperLib.ProbabilityTheory.deriv_gaussMonomialPoly_single_diag_fin_one`, `PaperLib.ProbabilityTheory.gaussMvPoly_pderiv_pderiv_X_sq_fin_one`, `PaperLib.ProbabilityTheory.deriv_gaussMonomialPoly_single_diag_ne_gaussMvPoly_pderiv_pderiv`.

**Sources**: [Janson 1997](https://doi.org/10.1017/cbo9780511526169), *Gaussian Hilbert Spaces*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Frenkel 2008](https://doi.org/10.4310/mrl.2008.v15.n2.a12), *Pfaffians, hafnians and products of real linear functionals*; [Li & Wei 2010](https://doi.org/10.1007/s10959-010-0329-0), *A Gaussian Inequality for Expected Absolute Products*; [Isserlis 1918](https://doi.org/10.1093/biomet/12.1-2.134), *On a formula for the product-moment coefficient of any order of a normal frequency distribution in any number of variables*


### The Gaussian Product Inequality Conjecture, Low-Dimensional Cases, and Strong-GPI Counterexample

`PaperLib.Probability.Gaussian.Product.Conjecture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Gaussian/Product/Conjecture.lean) · 45 public theorems · 5 definitions · 981 lines

Flags: states conjecture(s)

This module formalizes the classical and weak real-exponent Gaussian Product Inequality (GPI) open conjectures as canonical `Prop` predicates in `PaperLib.ProbabilityTheory`, proves the integrability of arbitrary nonnegative real-power absolute coordinate products under multivariate Gaussian laws, establishes dimension monotonicity and conditional extensions to nonnegative exponents, proves the unconditional low-dimensional (`d = 0, 1`), bivariate second-moment, and trivariate weak second-moment cases, and constructs the explicit `3 × 3` positive-definite covariance family refuting the strong Gaussian Product Inequality at `d = 3` and `(n₁, n₂, n₃) = (2, 2, 2)`.

**Main declarations**

- **Integrability of absolute real-power products**: `integrable_prod_abs_rpow_multivariateGaussian`, `integrable_prod_univ_abs_rpow_multivariateGaussian`, `integrable_abs_rpow_eval_multivariateGaussian`, `integrable_prod_abs_rpow_of_hasLaw_multivariateGaussian`.
- **Canonical open-conjecture predicates**: `ClassicalGaussianProductConjectureFor`, `ClassicalGaussianProductConjecture`, `WeakGaussianProductConjectureFor`, `WeakGaussianProductConjecture`, with `_def` and `@[grind =]` `_iff` lemmas, dimension-monotonicity transfers `weakGaussianProductConjectureFor_of_le` and `classicalGaussianProductConjectureFor_of_le`, and conditional implications `classicalGaussianProductConjectureFor_of_weakGaussianProductConjectureFor`, `classicalGaussianProductConjecture_of_weakGaussianProductConjecture`, `prod_integral_abs_rpow_le_of_weakGaussianProductConjectureFor`, and `prod_integral_abs_rpow_le_of_weakGaussianProductConjecture`.
- **Unconditional low-dimensional & second-moment cases**: `weakGaussianProductConjectureFor_zero`, `weakGaussianProductConjectureFor_one`, `classicalGaussianProductConjectureFor_zero`, `classicalGaussianProductConjectureFor_one`, `integral_mul_eval_multivariateGaussian_zero`, `integral_sq_eval_multivariateGaussian_zero`, `integral_sq_mul_sq_multivariateGaussian`, `integral_sq_mul_sq_sub_multivariateGaussian`, `mul_integral_sq_le_integral_sq_mul_sq_multivariateGaussian`, `prod_integral_sq_le_fin_two_multivariateGaussian`.
- **Sixth mixed moment & strong-GPI counterexamples (`d = 3`, `n = (2, 2, 2)`)**: `integral_sq_mul_sq_mul_sq_multivariateGaussian`, `integral_sq_mul_sq_mul_sq_sub_multivariateGaussian`, `integral_sq_prod_fin_three_sub_multivariateGaussian`, `prod_integral_sq_le_fin_three_multivariateGaussian`, `strongGpiCounterexampleCov`, `strongGpiCounterexampleCov_def`, `strongGpiCounterexampleCov_apply`, `isHermitian_strongGpiCounterexampleCov`, `posDef_strongGpiCounterexampleCov`, `posDef_strongGpiCounterexampleCov_iff`, `integral_sq_prod_strongGpiCounterexampleCov_sub`, `integral_sq_prod_strongGpiCounterexampleCov_sub_lt_zero`, `exists_strongGpiCounterexampleCov_of_abs_mem_Ioo`, `posDef_strongGpiCounterexampleCov_neg_three_fifths`, `strongGpi_violation_neg_three_fifths`, `posDef_strongGpiCounterexampleCov_neg_three_fourths`, `strongGpi_violation_neg_three_fourths`, `not_forall_strongGpi_fin_three`.

**Sources**: [Janson 1997](https://doi.org/10.1017/cbo9780511526169), *Gaussian Hilbert Spaces*; [Bryc 1995](https://doi.org/10.1007/978-1-4612-2560-7), *The Normal Distribution*; [Li & Wei 2010](https://doi.org/10.1007/s10959-010-0329-0), *A Gaussian Inequality for Expected Absolute Products*; [Lan, Hu & Sun 2020](https://doi.org/10.1016/j.jmaa.2020.123858), *The three-dimensional Gaussian product inequality*; [Russell & Sun 2022](https://doi.org/10.1016/j.spl.2022.109656), *An opposite Gaussian product inequality*; [Herry, Malicet & Poly 2023](https://doi.org/10.1090/proc/16448), *A short proof of a strong form of the three dimensional Gaussian product inequality*


### Multivariate Gamma Distributions and Diagonal-Sign Realizations

`PaperLib.Probability.Gaussian.Product.MultivariateGamma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Gaussian/Product/MultivariateGamma.lean) · 27 public theorems · 3 definitions · 656 lines

This module develops the Krishnamoorthy--Parthasarathy multivariate gamma distribution (`PaperLib.ProbabilityTheory.HasMultivariateGammaLaw`), diagonal sign matrix conjugation and principal submatrix closure, and canonical realizations via squared coordinates of centered multivariate Gaussian vectors and diagonal entries of Gaussian-Gram and nonsingular Wishart random matrices.

**Main declarations**

- `PaperLib.Matrix.IsDiagSignMatrix`: diagonal matrices with diagonal entries in $\{1, -1\}$, with `_def`, `_iff`, diagonal/identity characterizations, involution properties, and congruence invariance lemmas.
- `PaperLib.ProbabilityTheory.HasMultivariateGammaLaw`: random vectors $X = (X_i)_{i \in \iota}$ with almost surely nonnegative coordinates and local moment-generating function $\mathbb{E}[\exp(\sum_i t_i X_i)] = \det(I - \Sigma\,\mathrm{diag}(t))^{-\alpha}$, with `_def`, `_iff`, projection lemmas, `conj_diagSignMatrix`, and `submatrix`.
- `PaperLib.ProbabilityTheory.hasMultivariateGammaLaw_half_sq_id_multivariateGaussian` and `PaperLib.ProbabilityTheory.hasMultivariateGammaLaw_half_sq_multivariateGaussian`: half-squares $(X_i^2 / 2)_{i \in \iota}$ of a centered multivariate Gaussian vector have a multivariate gamma law with shape parameter $1 / 2$.
- `PaperLib.ProbabilityTheory.hasMultivariateGammaLaw_half_diag_wishartGramMeasure`: halved diagonal entries $(W_{ii} / 2)_{i \in \mathrm{Fin}\,d}$ of a Gaussian-Gram Wishart random matrix have a multivariate gamma law with shape parameter $\nu / 2$.
- `PaperLib.ProbabilityTheory.hasMultivariateGammaLaw_half_diag_nonsingularWishartMeasure_of_nonneg` and `PaperLib.ProbabilityTheory.hasMultivariateGammaLaw_half_diag_nonsingularWishartMeasure`: halved diagonal entries $(W_{ii} / 2)_{i \in \mathrm{Fin}\,d}$ of a nonsingular Wishart random matrix have a multivariate gamma law with shape parameter $n / 2$.

**Sources**: [Muirhead 1982](https://doi.org/10.1002/9780470316559), *Aspects of Multivariate Statistical Theory*; [Janson 1997](https://doi.org/10.1017/cbo9780511526169), *Gaussian Hilbert Spaces*; [Krishnamoorthy & Parthasarathy 1951](https://doi.org/10.1214/aoms/1177729544), *A Multivariate Gamma-Type Distribution*; [Genest & Ouimet 2022](https://doi.org/10.1016/j.jmaa.2022.126951), *Miscellaneous results related to the Gaussian product inequality conjecture for the joint distribution of traces of Wishart matrices*; [Li & Wei 2010](https://doi.org/10.1007/s10959-010-0329-0), *A Gaussian Inequality for Expected Absolute Products*


### Moment Product Inequalities for Multivariate Gamma Distributions

`PaperLib.Probability.Gaussian.Product.MultivariateGammaMoment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Gaussian/Product/MultivariateGammaMoment.lean) · 5 public theorems · 0 definitions · 948 lines

This module proves mixed polynomial moment integrability and the strong and weak moment product inequalities for Krishnamoorthy--Parthasarathy multivariate gamma random vectors and finite coordinatewise sums of mutually independent multivariate gamma random vectors whose scale matrices become entrywise nonnegative after conjugation by a common diagonal sign matrix.

**Main declarations**

- `PaperLib.ProbabilityTheory.HasMultivariateGammaLaw.integrable_prod_pow`: all mixed polynomial moments $\omega \mapsto \prod_{i \in s} X_i(\omega)^{n_i}$ of a multivariate gamma random vector are integrable.
- `PaperLib.ProbabilityTheory.HasMultivariateGammaLaw.strong_moment_mul_le_of_nonneg_entries`: strong moment product inequality across any partition $(I, I^c)$ when $A$ has nonnegative entries.
- `PaperLib.ProbabilityTheory.HasMultivariateGammaLaw.strong_moment_mul_le`: strong moment product inequality when $S A S$ has nonnegative off-diagonal entries for some diagonal sign matrix $S$.
- `PaperLib.ProbabilityTheory.HasMultivariateGammaLaw.prod_moment_le`: weak moment product inequality $\prod_i \mathbb{E}[X_i^{n_i}] \le \mathbb{E}[\prod_i X_i^{n_i}]$ under the same diagonal-sign nonnegativity hypothesis.
- `PaperLib.ProbabilityTheory.strong_moment_mul_le_sum_indep`: integrability and strong moment product inequality for coordinatewise sums $Z_i = \sum_k Y_{k, i}$ of mutually independent multivariate gamma random vectors sharing a common diagonal sign matrix $S$.

**Sources**: [Muirhead 1982](https://doi.org/10.1002/9780470316559), *Aspects of Multivariate Statistical Theory*; [Cramér 1946](https://doi.org/10.1515/9781400883868), *Mathematical Methods of Statistics*; [Krishnamoorthy & Parthasarathy 1951](https://doi.org/10.1214/aoms/1177729544), *A Multivariate Gamma-Type Distribution*; [Genest & Ouimet 2022](https://doi.org/10.1016/j.jmaa.2022.126951), *Miscellaneous results related to the Gaussian product inequality conjecture for the joint distribution of traces of Wishart matrices*


### Orthant Dependence and Multivariate Survival-Function Integral Identity

`PaperLib.Probability.Gaussian.Product.OrthantDependence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Gaussian/Product/OrthantDependence.lean) · 30 public theorems · 5 definitions · 907 lines

This module develops the multivariate survival-function expectation identity, positive and strong positive upper and lower orthant dependence predicates, and their exact order-theoretic hierarchy with mutual independence and Esary--Proschan--Walkup positive association.

**Main declarations**

- `PaperLib.ProbabilityTheory.lintegral_prod_eq_lintegral_measure_ge`, `PaperLib.ProbabilityTheory.lintegral_prod_eq_lintegral_Ici_measure_ge`: multivariate survival-function identities in `ℝ≥0∞` over `(0, ∞)^ι` and `[0, ∞)^ι`.
- `PaperLib.ProbabilityTheory.integrableOn_measureReal_ge_of_integrable_prod`, `PaperLib.ProbabilityTheory.integrableOn_Ici_measureReal_ge_of_integrable_prod`, `PaperLib.ProbabilityTheory.integral_prod_eq_integral_measureReal_ge`, `PaperLib.ProbabilityTheory.integral_prod_eq_integral_Ici_measureReal_ge`: Bochner integrability and survival-function expectation identities for finite measures.
- `PaperLib.ProbabilityTheory.IsPosUpperOrthantDep`, `PaperLib.ProbabilityTheory.isPosUpperOrthantDep_def`, `PaperLib.ProbabilityTheory.isPosUpperOrthantDep_iff`, `PaperLib.ProbabilityTheory.isPosUpperOrthantDep_iff_measureReal`, `PaperLib.ProbabilityTheory.IsPosUpperOrthantDep.congr_ae`: positive upper orthant dependence.
- `PaperLib.ProbabilityTheory.IsStrongPosUpperOrthantDep`, `PaperLib.ProbabilityTheory.isStrongPosUpperOrthantDep_def`, `PaperLib.ProbabilityTheory.isStrongPosUpperOrthantDep_iff`, `PaperLib.ProbabilityTheory.isStrongPosUpperOrthantDep_iff_finset`, `PaperLib.ProbabilityTheory.isStrongPosUpperOrthantDep_iff_measureReal`, `PaperLib.ProbabilityTheory.IsStrongPosUpperOrthantDep.congr_ae`: strong positive upper orthant dependence.
- `PaperLib.ProbabilityTheory.IsPosLowerOrthantDepPos`, `PaperLib.ProbabilityTheory.isPosLowerOrthantDepPos_def`, `PaperLib.ProbabilityTheory.isPosLowerOrthantDepPos_iff`, `PaperLib.ProbabilityTheory.isPosLowerOrthantDepPos_iff_measureReal`, `PaperLib.ProbabilityTheory.IsPosLowerOrthantDepPos.congr_ae`, `PaperLib.ProbabilityTheory.IsStrongPosLowerOrthantDepPos`, `PaperLib.ProbabilityTheory.isStrongPosLowerOrthantDepPos_def`, `PaperLib.ProbabilityTheory.isStrongPosLowerOrthantDepPos_iff`, `PaperLib.ProbabilityTheory.isStrongPosLowerOrthantDepPos_iff_finset`, `PaperLib.ProbabilityTheory.isStrongPosLowerOrthantDepPos_iff_measureReal`, `PaperLib.ProbabilityTheory.IsStrongPosLowerOrthantDepPos.congr_ae`: positive and strong positive lower orthant dependence on positive thresholds.
- `PaperLib.ProbabilityTheory.isStrongPosUpperOrthantDep_iff_disjoint`, `PaperLib.ProbabilityTheory.IsStrongPosUpperOrthantDep.isPosUpperOrthantDep`, `PaperLib.ProbabilityTheory.IsAssociated.isStrongPosUpperOrthantDep`, `PaperLib.ProbabilityTheory.IsAssociated.isPosUpperOrthantDep`, `PaperLib.ProbabilityTheory.iIndepFun.isStrongPosUpperOrthantDep`, `PaperLib.ProbabilityTheory.iIndepFun.isPosUpperOrthantDep`: disjoint-subset characterization and dependence hierarchy.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Bryc 1995](https://doi.org/10.1007/978-1-4612-2560-7), *The Normal Distribution*; [Lehmann 1966](https://doi.org/10.1214/aoms/1177699260), *Some Concepts of Dependence*; [Esary, Proschan & Walkup 1967](https://doi.org/10.1214/aoms/1177698701), *Association of Random Variables, with Applications*; [Joag-Dev, Perlman & Pitt 1983](https://doi.org/10.1214/aop/1176993610), *Association of Normal Random Variables and Slepian's Inequality*


### Multivariate Survival-Function Product Moment Inequalities and Separation Witnesses

`PaperLib.Probability.Gaussian.Product.OrthantMoment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Gaussian/Product/OrthantMoment.lean) · 38 public theorems · 8 definitions · 996 lines

This module proves distribution-free product moment inequalities for nonnegative and negative real exponents under positive and strong positive upper and lower orthant dependence, together with three-variable Boolean separation witnesses:

1. **Nonnegative-Exponent Product Moment Inequalities (PUOD & SPUOD)**: Nonnegative real power stability (`PaperLib.ProbabilityTheory.IsPosUpperOrthantDep.rpow`, `PaperLib.ProbabilityTheory.IsStrongPosUpperOrthantDep.rpow`), weak product moment inequalities in `ℝ≥0∞` (with zero integrability assumptions) and in `ℝ` (requiring only integrability of the joint product), and strong partitioned product moment inequalities under `PaperLib.ProbabilityTheory.IsStrongPosUpperOrthantDep`.
2. **Negative-Exponent Product Moment Inequalities (PLOD & SPLOD on `(0, ∞)`)**: Inversion duality between lower orthant dependence on `(0, ∞)^ι` and upper orthant dependence of negative powers `Y i ω ^ (-n i)` (`0 < n i`) for almost-everywhere strictly positive random variables, yielding weak and partitioned negative-moment inequalities and automatic integrability of marginal and partial negative-power products from joint product integrability.
3. **Separation Witnesses on `Fin 3 → Bool`**: Non-vacuity witness for `PaperLib.ProbabilityTheory.IsStrongPosUpperOrthantDep` on `Fin 3 → Bool` (`PaperLib.ProbabilityTheory.exists_isStrongPosUpperOrthantDep_bool`), and an eight-atom distribution (`PaperLib.ProbabilityTheory.puodNotSpuodPMF`) whose coordinate vector `PaperLib.ProbabilityTheory.puodNotSpuodVec` satisfies `PaperLib.ProbabilityTheory.IsPosUpperOrthantDep` yet violates `PaperLib.ProbabilityTheory.IsStrongPosUpperOrthantDep` and the partitioned first-moment inequality (`1 / 8 < 5 / 32`, `PaperLib.ProbabilityTheory.exists_isPosUpperOrthantDep_not_strong_moment`).

**Public declarations** (extracted from source; the module docstring lists none)

`IsPosUpperOrthantDep.rpow`, `IsStrongPosUpperOrthantDep.rpow`, `IsPosUpperOrthantDep.prod_lintegral_le`, `IsPosUpperOrthantDep.prod_integral_le`, `IsPosUpperOrthantDep.prod_lintegral_rpow_le`, `IsPosUpperOrthantDep.prod_integral_rpow_le`, `IsPosUpperOrthantDep.prod_lintegral_abs_rpow_le`, `IsPosUpperOrthantDep.prod_integral_abs_rpow_le`, `IsStrongPosUpperOrthantDep.lintegral_prod_mul_le`, `IsStrongPosUpperOrthantDep.integral_prod_mul_le`, `IsStrongPosUpperOrthantDep.lintegral_rpow_mul_le`, `IsStrongPosUpperOrthantDep.integral_rpow_mul_le`, `IsStrongPosUpperOrthantDep.lintegral_abs_rpow_mul_le`, `IsStrongPosUpperOrthantDep.integral_abs_rpow_mul_le`, `IsPosLowerOrthantDepPos.isPosUpperOrthantDep_rpow_neg`, `IsStrongPosLowerOrthantDepPos.isStrongPosUpperOrthantDep_rpow_neg`, `IsStrongPosLowerOrthantDepPos.lintegral_rpow_neg_mul_le`, `IsStrongPosLowerOrthantDepPos.integrable_prod_rpow_neg_of_integrable`, `IsStrongPosLowerOrthantDepPos.integral_rpow_neg_mul_le`, `IsPosLowerOrthantDepPos.prod_lintegral_rpow_neg_le`, `IsPosLowerOrthantDepPos.integrable_rpow_neg_of_integrable`, `IsPosLowerOrthantDepPos.prod_integral_rpow_neg_le`, `puodNotSpuodWeight`, `puodNotSpuodWeight_def`, `puodNotSpuodWeight_apply`, `sum_puodNotSpuodWeight`, `puodNotSpuodPMF`, `puodNotSpuodPMF_def`, `puodNotSpuodPMF_apply`, `puodNotSpuodMeasure`, `puodNotSpuodMeasure_def`, `isProbabilityMeasure_puodNotSpuodMeasure`, `puodNotSpuodVec`, `puodNotSpuodVec_def`, `puodNotSpuodVec_apply`, `measurable_puodNotSpuodVec`, `puodNotSpuodVec_nonneg`, `isPosUpperOrthantDep_puodNotSpuodVec`, `not_isStrongPosUpperOrthantDep_puodNotSpuodVec`, `integral_prod_puodNotSpuodVec_lt_mul` …

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Janson 1997](https://doi.org/10.1017/cbo9780511526169), *Gaussian Hilbert Spaces*; [Lehmann 1966](https://doi.org/10.1214/aoms/1177699260), *Some Concepts of Dependence*; [Esary, Proschan & Walkup 1967](https://doi.org/10.1214/aoms/1177698701), *Association of Random Variables, with Applications*; [Genest & Ouimet 2022](https://doi.org/10.1515/demo-2022-0116), *A combinatorial proof of the Gaussian product inequality beyond the MTP2 case*


### Multivariate Power Series and Closed-Walk Trace Expansions

`PaperLib.Probability.Gaussian.Product.TraceWalkExpansion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Gaussian/Product/TraceWalkExpansion.lean) · 13 public theorems · 3 definitions · 928 lines

This module develops extended-real multivariate power series identities (exponential expansion, Cauchy product with isolated zero-degree cross term, and uniqueness of coefficients on positive cubes `[0, r)^ι`) together with closed-walk trace expansions for `((A * diagonal t) ^ (m + 1)).trace`, the spectral logarithm-trace series for `-log det (1 - A * diagonal t)`, and the crossing-walk partition decomposition across complementary index subsets `I` and `Iᶜ`.

**Main declarations**

- `PaperLib.ProbabilityTheory.ofReal_exp_eq_tsum` and `PaperLib.ProbabilityTheory.ofReal_exp_sum_eq_tsum_pi`: unconditional `ℝ≥0∞` power-series expansions of `ENNReal.ofReal (Real.exp x)` and `ENNReal.ofReal (Real.exp (∑ i, y i))` over multi-indices `ι → ℕ`.
- `PaperLib.ProbabilityTheory.tsum_mul_tsum_pi_ennreal_eq_add`: Cauchy product of two multi-index power series in `ℝ≥0∞`, isolating the `(p, 0)` term from nonzero second multi-indices.
- `PaperLib.ProbabilityTheory.eq_of_tsum_prod_pow_eq_ennreal`: coefficient uniqueness for multivariate `ℝ≥0∞` power series agreeing and finite on `[0, r)^ι` (`r > 0`).
- `PaperLib.ProbabilityTheory.trace_pow_mul_diagonal_eq_sum_walks`: entrywise closed-walk expansion of `((A * Matrix.diagonal t) ^ (m + 1)).trace`.
- `PaperLib.ProbabilityTheory.det_one_sub_mul_diagonal_pos_and_neg_log_eq_tsum`: positivity of `det (1 - A * Matrix.diagonal t)` and spectral power-series expansion of `-Real.log (1 - A * Matrix.diagonal t).det` for positive-semidefinite `A` and `t ≥ 0` with `(A * Matrix.diagonal t).trace < 1`.
- `PaperLib.ProbabilityTheory.walkMultiplicity`, `PaperLib.ProbabilityTheory.crossingWalkCoeff`, `PaperLib.ProbabilityTheory.crossingWalkCoeff_nonneg`, `PaperLib.ProbabilityTheory.crossingWalkCoeff_eq_zero_of_sum_ne`, and `PaperLib.ProbabilityTheory.trace_pow_div_eq_add_crossingWalkCoeff`: vertex multiplicity vector of a closed walk, crossing-walk coefficients across a partition `(I, Iᶜ)`, nonnegativity and degree-support properties, and the decomposition of `((A * Matrix.diagonal t) ^ (m + 1)).trace / (m + 1)` into `I`-walks, `Iᶜ`-walks, and crossing walks.

**Sources**: [Janson 1997](https://doi.org/10.1017/cbo9780511526169), *Gaussian Hilbert Spaces*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Isserlis 1918](https://doi.org/10.1093/biomet/12.1-2.134), *On a formula for the product-moment coefficient of any order of a normal frequency distribution in any number of variables*; [Frenkel 2008](https://doi.org/10.4310/mrl.2008.v15.n2.a12), *Pfaffians, hafnians and products of real linear functionals*; [Genest & Ouimet 2022](https://doi.org/10.1016/j.jmaa.2022.126951), *Miscellaneous results related to the Gaussian product inequality conjecture for the joint distribution of traces of Wishart matrices*


### Product Heterogeneous Gaussian Hermite Basis and Polynomial Chaos Subspaces

`PaperLib.Probability.Gaussian.ProductGaussianHermite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Gaussian/ProductGaussianHermite.lean) · 30 public theorems · 6 definitions · 957 lines

Generalizes `TauCeti.gaussianHermitePiBasis` from the standard product Gaussian measure `Measure.pi (fun _ ↦ gaussianReal 0 1)` to heterogeneous-mean, positive-variance product Gaussian measures `PaperLib.ProbabilityTheory.piGaussianReal μ v := Measure.pi (fun i ↦ gaussianReal (μ i) (v i))` with `∀ i, 0 < v i`:

1. **Product heterogeneous Gaussian measure and exponential moment**: `PaperLib.ProbabilityTheory.piGaussianReal`, its probability-measure instance `PaperLib.ProbabilityTheory.isProbabilityMeasure_piGaussianReal`, and exponential integrability `PaperLib.ProbabilityTheory.exists_integrable_exp_piGaussianReal`, enabling direct use of `PaperLib.MeasureTheory.totalDegSubspaceLp`.
2. **Coordinatewise standardization equivalence**: `PaperLib.ProbabilityTheory.standardizePiEquiv`, mapping `x i` to `(x i - μ i) / √(v i)`, together with `PaperLib.ProbabilityTheory.measurePreserving_standardizePiEquiv`.
3. **Hilbert basis, orthogonality, Parseval, and $L^2$ expansion**: `PaperLib.ProbabilityTheory.piGaussianL2Equiv`, `PaperLib.ProbabilityTheory.scaledGaussianHermitePiBasis`, pointwise a.e. normalized Hermite product formula `coeFn_scaledGaussianHermitePiBasis`, integral representation `scaledGaussianHermitePiBasis_repr_apply`, explicit orthogonality (`integral_prod_scaledHermite_mul_piGaussianReal` and its normalized companion), Parseval (`tsum_norm_sq_scaledGaussianHermitePiBasis`), and `L^2` expansion (`hasSum_scaledGaussianHermitePiBasis_expansion`).
4. **Scaled multivariate Hermite polynomials and total-degree polynomial chaos span**: `PaperLib.ProbabilityTheory.scaledMvHermite`, total-degree multi-index finset `PaperLib.ProbabilityTheory.totalDegMultiIndexFinset`, constructive span equality `PaperLib.ProbabilityTheory.totalDegSubmodule_eq_span_scaledMvHermite`, $L^2$ subspace span equality `PaperLib.ProbabilityTheory.totalDegSubspaceLp_eq_span_scaledGaussianHermitePiBasis`, and the Parseval norm formula `PaperLib.ProbabilityTheory.norm_sq_starProjection_totalDegSubspaceLp`.

**Main definitions**

- `PaperLib.ProbabilityTheory.piGaussianReal`: product Gaussian measure on `ι → ℝ` with coordinate means `μ` and variances `v`.
- `PaperLib.ProbabilityTheory.standardizePiEquiv`: coordinatewise affine standardization equivalence `(ι → ℝ) ≃ᵐ (ι → ℝ)`.
- `PaperLib.ProbabilityTheory.piGaussianL2Equiv`: linear isometric equivalence between standard and heterogeneous product Gaussian `L²` spaces.
- `PaperLib.ProbabilityTheory.scaledGaussianHermitePiBasis`: scaled multi-index Hermite Hilbert basis of `Lp 𝕜 2 (piGaussianReal μ v)`.
- `PaperLib.ProbabilityTheory.scaledMvHermite`: scaled multivariate probabilists' Hermite polynomials in `MvPolynomial ι ℝ`.
- `PaperLib.ProbabilityTheory.totalDegMultiIndexFinset`: finite set of multi-indices `a : ι → ℕ` with `∑ i, a i ≤ D`.

**Main results**

- `PaperLib.ProbabilityTheory.piGaussianReal_def`, `PaperLib.ProbabilityTheory.piGaussianReal_apply`, `PaperLib.ProbabilityTheory.isProbabilityMeasure_piGaussianReal`, `PaperLib.ProbabilityTheory.exists_integrable_exp_piGaussianReal`.
- `PaperLib.ProbabilityTheory.standardizePiEquiv_def`, `PaperLib.ProbabilityTheory.standardizePiEquiv_symm_def`, `PaperLib.ProbabilityTheory.standardizePiEquiv_apply`, `PaperLib.ProbabilityTheory.standardizePiEquiv_symm_apply`, `PaperLib.ProbabilityTheory.measurePreserving_standardizePiEquiv`.
- `PaperLib.ProbabilityTheory.piGaussianL2Equiv_def`, `PaperLib.ProbabilityTheory.piGaussianL2Equiv_apply`, `PaperLib.ProbabilityTheory.piGaussianL2Equiv_symm_apply`.
- `PaperLib.ProbabilityTheory.scaledGaussianHermitePiBasis_def`, `PaperLib.ProbabilityTheory.scaledGaussianHermitePiBasis_apply`, `PaperLib.ProbabilityTheory.coeFn_scaledGaussianHermitePiBasis`, `PaperLib.ProbabilityTheory.orthonormal_scaledGaussianHermitePiBasis`, `PaperLib.ProbabilityTheory.scaledGaussianHermitePiBasis_repr_apply`, `PaperLib.ProbabilityTheory.integral_prod_scaledHermite_mul_piGaussianReal`, `PaperLib.ProbabilityTheory.integral_prod_scaledHermite_div_sqrt_factorial_mul_piGaussianReal`, `PaperLib.ProbabilityTheory.tsum_norm_sq_scaledGaussianHermitePiBasis`, `PaperLib.ProbabilityTheory.hasSum_scaledGaussianHermitePiBasis_expansion`.
- `PaperLib.ProbabilityTheory.scaledMvHermite_def`, `PaperLib.ProbabilityTheory.eval_scaledMvHermite`, `PaperLib.ProbabilityTheory.totalDegree_scaledMvHermite_le`, `PaperLib.ProbabilityTheory.totalDegMultiIndexFinset_def`, `PaperLib.ProbabilityTheory.mem_totalDegMultiIndexFinset_iff`, `PaperLib.ProbabilityTheory.totalDegSubmodule_eq_span_scaledMvHermite`, `PaperLib.ProbabilityTheory.mvPolynomialEvalLp_scaledMvHermite`, `PaperLib.ProbabilityTheory.totalDegSubspaceLp_eq_span_scaledGaussianHermitePiBasis`, `PaperLib.ProbabilityTheory.starProjection_totalDegSubspaceLp_eq_sum`, `PaperLib.ProbabilityTheory.norm_sq_starProjection_totalDegSubspaceLp`.

**Literature-linked results**

- *theorem, exact match* — Proves exponential-moment integrability, orthonormality, and completeness of the product Gaussian-Hermite chaos basis. (31 declarations; Cameron & Martin 1947; Xiu & Karniadakis 2002)

**Sources**: [Janson 1997](https://doi.org/10.1017/cbo9780511526169), *Gaussian Hilbert Spaces*; [Nualart 2006](https://doi.org/10.1007/3-540-28329-3), *The Malliavin Calculus and Related Topics*; [Peccati & Taqqu 2011](https://doi.org/10.1007/978-88-470-1679-8), *Wiener Chaos: Moments, Cumulants and Diagrams*; [Cameron & Martin 1947](https://doi.org/10.2307/1969178), *The Orthogonal Development of Non-Linear Functionals in Series of Fourier-Hermite Functionals*; [Xiu & Karniadakis 2002](https://doi.org/10.1137/s1064827501387826), *The Wiener-Askey Polynomial Chaos for Stochastic Differential Equations*


### Coordinate Independence and Modulus Moments for Proper Complex Gaussians

`PaperLib.Probability.Gaussian.ProperComplexIndependence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Gaussian/ProperComplexIndependence.lean) · 11 public theorems · 2 definitions · 349 lines

This module establishes coordinatewise independence and modulus moment formulas for finite dimensional proper complex Gaussian measures `TauCeti.Probability.properComplexGaussianMeasure` over an arbitrary finite decidable index type `ι`.

**Main results**

- `ProbabilityTheory.indepFun_eval_properComplexGaussianMeasure_diagonal` and `ProbabilityTheory.indepFun_eval_properComplexGaussianMeasure_one`: distinct coordinates of a proper complex Gaussian with diagonal covariance (and in particular standard covariance `1`) are independent.
- `ProbabilityTheory.indepFun_norm_eval_properComplexGaussianMeasure_one`: distinct coordinate moduli of a standard proper complex Gaussian are independent.
- `ProbabilityTheory.integral_norm_eval_properComplexGaussianMeasure_one`, `ProbabilityTheory.integrable_norm_sq_eval_properComplexGaussianMeasure_one`, and `ProbabilityTheory.integral_norm_mul_norm_properComplexGaussianMeasure_one`: first modulus moment `Real.sqrt Real.pi / 2`, second-moment integrability, and cross-moment `Real.pi / 4` for distinct coordinates.
- `ProbabilityTheory.integral_sum_norm_sq_properComplexGaussianMeasure_one`, `ProbabilityTheory.integrable_sum_sq_norm_prod_properComplexGaussianMeasure_one_prod`, `ProbabilityTheory.integral_sum_sq_norm_prod_properComplexGaussianMeasure_one_prod`, `ProbabilityTheory.integrable_sum_mul_sum_properComplexGaussianMeasure_one_prod`, and `ProbabilityTheory.integral_sum_mul_sum_disjoint_properComplexGaussianMeasure_one_prod`: subset-sum second-moment identities for single and independent product standard proper complex Gaussian vectors.

**Literature-linked results**

- *theorem, exact match* — Proves coordinatewise independence and exact first-, second-, and product-norm moment identities for diagonal and isotropic proper complex Gaussian measures. (11 declarations; Neeser & Massey 1993)

**Sources**: [Janson 1997](https://doi.org/10.1017/cbo9780511526169), *Gaussian Hilbert Spaces*; [Tong 1990](https://doi.org/10.1007/978-1-4613-9655-0), *The Multivariate Normal Distribution*; [Neeser & Massey 1993](https://doi.org/10.1109/18.243446), *Proper complex random processes with applications to information theory*


### Total-Variation Bounds for Shifted Multivariate Gaussians

`PaperLib.Probability.Gaussian.ShiftTotalVariation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Gaussian/ShiftTotalVariation.lean) · 10 public theorems · 1 definitions · 399 lines

This module proves Pinsker-derived upper bounds on the total-variation distance between mean-shifted multivariate Gaussian measures on `EuclideanSpace ℝ ι` and extends them by kernel disintegration to additive random shifts independent of standard multivariate Gaussian noise, all under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.probTvDist_multivariateGaussian_same_cov_le`: equal-covariance Pinsker bound `probTvDist (multivariateGaussian m₁ S) (multivariateGaussian m₂ S) ≤` `(1 / 2) * √⟪m₂ - m₁, S⁻¹ (m₂ - m₁)⟫` for any positive-definite covariance matrix `S`.
- `ProbabilityTheory.probTvDist_multivariateGaussian_one_le`, `ProbabilityTheory.probTvDist_multivariateGaussian_shift_le`: unit-covariance shift bounds `probTvDist (multivariateGaussian m₁ 1) (multivariateGaussian m₂ 1) ≤ (1 / 2) * ‖m₂ - m₁‖` and `≤ ‖m₂ - m₁‖`.
- `ProbabilityTheory.tvDist_multivariateGaussian_one_le`, `ProbabilityTheory.etvDist_multivariateGaussian_one_le`: unnormalized and extended total-variation bounds between `multivariateGaussian m₁ 1` and `multivariateGaussian m₂ 1`.
- `ProbabilityTheory.probTvDist_add_gaussian_shift_half_le`, `ProbabilityTheory.probTvDist_add_gaussian_shift_le`: total-variation bounds for `X + A + B` against `X + B` when `X` has standard Gaussian law `multivariateGaussian 0 1` independent of `(A, B)` and `‖A ·‖` is integrable, bounded by `(1 / 2) * ∫ ω, ‖A ω‖ ∂P` and `∫ ω, ‖A ω‖ ∂P`.
- `ProbabilityTheory.probTvDist_gaussian_add_shift_half_le`, `ProbabilityTheory.probTvDist_gaussian_add_shift_le`: specializations for `X + A` against `X` when `X` is independent of `A`.
- `ProbabilityTheory.exists_nontrivial_gaussian_shift_tv_witness`: non-vacuity witness on `Fin 2` with non-constant shift `A`, non-degenerate `B`, and strictly positive total-variation distance bounded above by `(1 / 2) * ∫ ω, ‖A ω‖ ∂P`.

**Literature-linked results**

- *theorem, close match* — Proves Pinsker-type Euclidean-norm upper bounds on total-variation distance between mean-shifted multivariate Gaussian measures and extends them via disintegration to independent random shifts. (10 declarations; Fedotov, Harremoës & Topsøe 2003)

**Sources**: [Tsybakov 2008](https://doi.org/10.1007/b13794), *Introduction to Nonparametric Estimation*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Fedotov, Harremoës & Topsøe 2003](https://doi.org/10.1109/tit.2003.811927), *Refinements of Pinsker's inequality*


### Slepian's Gaussian Comparison Inequality

`PaperLib.Probability.Gaussian.Slepian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Gaussian/Slepian.lean) · 19 public theorems · 8 definitions · 1,425 lines

This module proves Slepian's Gaussian comparison inequality under standard Lean axioms, from the smooth Gaussian-interpolation argument on standard product Gaussian spaces to general centered finite-dimensional Gaussian vectors (`HasGaussianLaw`), finite-index Gaussian processes (`IsGaussianProcess`), and continuous-trajectory Gaussian processes over finitely many nonempty compact subsets of a pseudometrizable topological space.

**Main declarations**

- `ProbabilityTheory.slepian_pi_gaussianReal_forall_le`, `ProbabilityTheory.slepian_pi_gaussianReal_forall_lt`: Slepian comparison for linear images of standard i.i.d. Gaussian vectors with matching marginal variances and ordered covariances.
- `ProbabilityTheory.slepian_hasGaussianLaw_forall_le`, `ProbabilityTheory.slepian_hasGaussianLaw_forall_lt`, `ProbabilityTheory.slepian_hasGaussianLaw_exists_ge`, `ProbabilityTheory.slepian_hasGaussianLaw_exists_gt`, `ProbabilityTheory.slepian_hasGaussianLaw_sup'_ge`: Slepian comparison for centered Gaussian random vectors `U : Ω₁ → I → ℝ` and `V : Ω₂ → I → ℝ`.
- `ProbabilityTheory.slepian_measure_forall_le`, `ProbabilityTheory.slepian_measure_forall_lt`, `ProbabilityTheory.slepian_measure_exists_ge`, `ProbabilityTheory.slepian_measure_exists_gt`, `ProbabilityTheory.slepian_measure_sup'_ge`: Slepian comparison for centered finite-index Gaussian processes `U : I → Ω₁ → ℝ` and `V : I → Ω₂ → ℝ`.
- `ProbabilityTheory.slepian_process_forall_sSup_le`, `ProbabilityTheory.slepian_process_forall_sSup_lt`, `ProbabilityTheory.slepian_process_exists_sSup_ge`, `ProbabilityTheory.slepian_process_exists_sSup_gt`: continuous-trajectory Slepian comparison for suprema over finitely many nonempty compact subsets of a pseudometrizable space.
- `ProbabilityTheory.slepian_witness_fin_two_correlated`, `ProbabilityTheory.slepian_witness_fin_two_strict`, `ProbabilityTheory.not_slepian_without_equal_variance`: non-degenerate two-dimensional Gaussian witnesses (including exact strict comparison `1 / 4 < 1 / 2`) and equal-variance sharpness counterexample.

**Literature-linked results**

- *theorem, exact match* — Proves Slepian's orthant and supremum-tail comparison inequalities for centered equal-variance Gaussian vectors, finite-index processes, and separable continuous-path processes, with unequal-variance counterexamples. (19 declarations; Slepian 1962; Plackett 1954; Gordon 1985)

**Sources**: [Adler & Taylor 2007](https://doi.org/10.1007/978-0-387-48116-6), *Random Fields and Geometry*; [Leadbetter, Lindgren & Rootzén 1983](https://doi.org/10.1007/978-1-4612-5449-2), *Extremes and Related Properties of Random Sequences and Processes*; [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Slepian 1962](https://doi.org/10.1002/j.1538-7305.1962.tb02419.x), *The One-Sided Barrier Problem for Gaussian Noise*; [Plackett 1954](https://doi.org/10.1093/biomet/41.3-4.351), *A reduction formula for normal multivariate integrals*; [Gordon 1985](https://doi.org/10.1007/bf02759761), *Some inequalities for Gaussian processes and applications*


### The Gaussian-Smoothed ReLU Function

`PaperLib.Probability.Gaussian.SmoothedRelu` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Gaussian/SmoothedRelu.lean) · 38 public theorems · 2 definitions · 497 lines

Flags: 1 formalization caveat

This module develops the analytic theory of the Gaussian-smoothed ReLU expectation $g(b) = \mathbb{E}_{Z \sim \mathcal{N}(0, 1)}[\max(Z + b, 0)]$ (`ProbabilityTheory.smoothedRelu`) and its strictly increasing inverse `ProbabilityTheory.smoothedReluInv` on $(0, \infty)$.

**Main declarations**

- `ProbabilityTheory.smoothedRelu`, `ProbabilityTheory.smoothedRelu_def`: definition of $g(b) = \int_{\mathbb{R}} \max(z + b, 0)\,d\mathcal{N}(0, 1)(z)$.
- `ProbabilityTheory.integrable_max_add_zero_gaussianReal`, `ProbabilityTheory.smoothedRelu_eq_gaussianPDFReal_add_mul_cdf`, `ProbabilityTheory.smoothedRelu_neg_eq_gaussianPDFReal_sub_mul_gaussianQ`, `ProbabilityTheory.smoothedRelu_sub_self_eq`: integrability and the closed-form identity $g(b) = \phi(b) + b\,\Phi(b)$, reflection identity $g(b) - b = g(-b)$, and tail formula $g(-b) = \phi(b) - b\,Q(b)$.
- `ProbabilityTheory.smoothedRelu_pos`, `ProbabilityTheory.smoothedRelu_zero`, `ProbabilityTheory.smoothedRelu_zero_sq`, `ProbabilityTheory.hasDerivAt_smoothedRelu`, `ProbabilityTheory.deriv_smoothedRelu`, `ProbabilityTheory.contDiff_smoothedRelu`, `ProbabilityTheory.strictMono_smoothedRelu`, `ProbabilityTheory.strictConvexOn_smoothedRelu`, `ProbabilityTheory.tendsto_smoothedRelu_atBot`, `ProbabilityTheory.tendsto_smoothedRelu_atTop`: strict positivity, value at $0$, derivative $g'(b) = \Phi(b)$, smoothness, strict monotonicity, strict convexity, and asymptotic limits.
- `ProbabilityTheory.smoothedReluInv`, `ProbabilityTheory.smoothedRelu_smoothedReluInv`, `ProbabilityTheory.smoothedReluInv_smoothedRelu`, `ProbabilityTheory.smoothedReluInv_lt_iff`, `ProbabilityTheory.smoothedReluInv_le_iff`, `ProbabilityTheory.strictMonoOn_smoothedReluInv`: guarded inverse of `ProbabilityTheory.smoothedRelu` on $(0, \infty)$ with order equivalences.
- `ProbabilityTheory.strictMono_smoothedRelu_div_cdf`, `ProbabilityTheory.div_pi_div_one_sub_le_smoothedRelu_div_cdf`, `ProbabilityTheory.tendsto_intervalIntegral_smoothedRelu_div_cdf_atBot`: strict increase of $b \mapsto g(b) / \Phi(b)$ from Sampford's inequality, lower bound $g(b) / \Phi(b) \ge \frac{2 / \pi}{1 - b}$ on $(-\infty, 0]$, and divergence of $\int_0^b \frac{g(u)}{\Phi(u)}\,du \to -\infty$ as $b \to -\infty$.

**Literature-linked results**

- *theorem, close match* — Proves the closed-form identity g(b) = phi(b) + b Phi(b), C^infty smoothness, derivative g'(b) = Phi(b), strict monotonicity and convexity, bijectivity onto (0, infty), and log-derivative bounds. (38 declarations; Owen 1980; Gordon 1941)

**Sources**: [Feller 1968](https://openalex.org/W2587926013), *An Introduction to Probability Theory and Its Applications, Vol. 1*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Owen 1980](https://doi.org/10.1080/03610918008812164), *A table of normal integrals*; [Gordon 1941](https://doi.org/10.1214/aoms/1177731721), *Values of Mills' Ratio of Area to Bounding Ordinate and of the Normal Probability Integral for Large Values of the Argument*


### Finite-Index and Compact-Metric-Space Sudakov–Fernique Comparison with Drift

`PaperLib.Probability.Gaussian.Tail.CompactSudakovFernique` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Gaussian/Tail/CompactSudakovFernique.lean) · 7 public theorems · 2 definitions · 1,368 lines

This module extends the finite-index Sudakov–Fernique Gaussian comparison inequality to processes with deterministic drift, provides a finite linear Gaussian process constructor for `ProbabilityTheory.IsCenteredGaussianProcess`, proves finite-marginal Sudakov–Fernique comparison for abstract centered Gaussian processes, and establishes pathwise integrability and Sudakov–Fernique comparison for almost-surely continuous centered Gaussian processes indexed by compact metric spaces with deterministic continuous drift.

**Main declarations**

- `ProbabilityTheory.integral_sup'_add_le_of_sq_sub_le_pi_gaussianReal`: finite-index Sudakov–Fernique comparison with deterministic drift on i.i.d. standard Gaussian coordinates.
- `ProbabilityTheory.IsCenteredGaussianProcess.of_linear_pi_gaussianReal`: finite linear Gaussian constructor for `ProbabilityTheory.IsCenteredGaussianProcess`.
- `ProbabilityTheory.integral_sup'_add_le_of_integral_sq_sub_le`: finite-marginal Sudakov–Fernique comparison with deterministic drift for abstract centered Gaussian processes.
- `ProbabilityTheory.integrable_iSup_add_of_continuous`: pathwise integrability of `⨆ t : T, a t + X t ω` for an a.s.-continuous centered Gaussian process on a compact metric space `T` with continuous drift `a`.
- `ProbabilityTheory.integral_iSup_add_le_of_integral_sq_sub_le`: compact-metric-space Sudakov–Fernique comparison with deterministic continuous drift.
- `ProbabilityTheory.exists_compact_sudakov_fernique_drift_witness`, `ProbabilityTheory.exists_compact_sudakov_fernique_sharpness_witness`: non-vacuity witness on `Set.Icc (0 : ℝ) 1` with non-zero drift and sharpness witness showing increment domination is necessary.

**Literature-linked results**

- *theorem, exact match* — Proves finite-index and compact-metric-space Sudakov-Fernique supremum expectation comparison inequalities for centered Gaussian processes perturbed by deterministic drift. (7 declarations; Tsirelson, Ibragimov & Sudakov 1976; Fernique 1975; Gordon 1985)

**Sources**: [Adler & Taylor 2007](https://doi.org/10.1007/978-0-387-48116-6), *Random Fields and Geometry*; [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Talagrand 2014](https://doi.org/10.1007/978-3-642-54075-2), *Upper and Lower Bounds for Stochastic Processes*; [Tsirelson, Ibragimov & Sudakov 1976](https://doi.org/10.1007/bfb0077482), *Norms of Gaussian sample functions*; [Fernique 1975](https://doi.org/10.1007/bfb0080190), *Regularité des trajectoires des fonctions aléatoires gaussiennes*; [Gordon 1985](https://doi.org/10.1007/bf02759761), *Some inequalities for Gaussian processes and applications*


### Three-Gaussian Convex-Order Representation

`PaperLib.Probability.Gaussian.ThreeGaussianSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Gaussian/ThreeGaussianSum.lean) · 18 public theorems · 3 definitions · 451 lines

Theory of laws expressible as the sum of three marginally standard Gaussian random vectors on a finite-dimensional real inner product space, including isometric invariance, three-set union bounds, explicit constructions for `stdGaussian E` and `Measure.dirac 0`, and the convex-order representation property (`ConvexOrder μ (stdGaussian E) → IsThreeGaussianSumLaw μ`).

**Main declarations**

- `ProbabilityTheory.IsThreeGaussianSumLaw`: a measure `μ` is the law of `G₁ + G₂ + G₃` for a joint probability coupling of three marginally standard Gaussian vectors `G₁, G₂, G₃`.
- `ProbabilityTheory.isThreeGaussianSumLaw_iff_exists_probSpace`: equivalent formulation over an arbitrary probability space `(Ω, P)`.
- `ProbabilityTheory.IsThreeGaussianSumLaw.isProbabilityMeasure`, `ProbabilityTheory.IsThreeGaussianSumLaw.map_linearIsometryEquiv`, `ProbabilityTheory.IsThreeGaussianSumLaw.measureReal_le_of_add_subset`, `ProbabilityTheory.IsThreeGaussianSumLaw.measureReal_unionBound`: probability, isometric invariance, and three-set union bounds for sums of three standard Gaussians.
- `ProbabilityTheory.isThreeGaussianSumLaw_stdGaussian`, `ProbabilityTheory.isThreeGaussianSumLaw_dirac_zero`: explicit couplings showing both `stdGaussian E` and `Measure.dirac 0` satisfy `IsThreeGaussianSumLaw`.
- `ProbabilityTheory.hasFiniteFirstMoment_map_linearIsometryEquiv`, `ProbabilityTheory.convexOrder_map_linearIsometryEquiv`: isometric invariance of finite first moment and convex order.
- `ProbabilityTheory.HuaSongTudoseThreeGaussianHypothesisAt`, `ProbabilityTheory.HuaSongTudoseThreeGaussianHypothesis`: the convex-order three-Gaussian representation property, its equivalence with the coordinate-space formulation on `EuclideanSpace ℝ (Fin d)`, and the resulting three-set union bounds.

**Literature-linked results**

- *theorem, close match* — Formalizes as an explicit Prop hypothesis on EuclideanSpace R (Fin d) the representation of every probability measure dominated by the standard Gaussian in convex order as a three-Gaussian sum law. (1 declaration; Talagrand 1989; Strassen 1965)
- *theorem, close match* — Formalizes as a universe-polymorphic Prop hypothesis on finite-dimensional real inner product spaces the three-Gaussian sum representation of measures dominated by the standard Gaussian in convex order. (1 declaration; Talagrand 1989; Strassen 1965)
- *theorem, close match* — Proves isometric invariance, standard-Gaussian and Dirac-zero witnesses, equivalence between abstract inner-product and Euclidean formulations, and three-set Minkowski union bounds. (16 declarations; Talagrand 1989; Strassen 1965)

**Sources**: [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Talagrand 1989](https://doi.org/10.1214/aop/1176991174), *Isoperimetry and Integrability of the Sum of Independent Banach-Space Valued Random Variables*; [Strassen 1965](https://doi.org/10.1214/aoms/1177700153), *The Existence of Probability Measures with Given Marginals*


### Tilted and Shifted Gaussian Interval Integrals

`PaperLib.Probability.Gaussian.TiltedIntegrals` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Gaussian/TiltedIntegrals.lean) · 43 public theorems · 9 definitions · 640 lines

This module develops half-line tail integrals of the standard Gaussian density $\phi(x) = (2\pi)^{-1/2} e^{-x^2/2}$ in terms of the upper tail function $Q$ together with exact closed-form evaluations for zeroth-, first-, and second-order exponentially tilted and shifted Gaussian interval integrals in Lean with standard Lean axioms.

**Main declarations**

- **Antiderivatives and half-line Gaussian tail integrals**: `ProbabilityTheory.hasDerivAt_neg_gaussianQ`, `ProbabilityTheory.hasDerivAt_neg_gaussianPDFReal`, `ProbabilityTheory.hasDerivAt_neg_mul_gaussianPDFReal_add_gaussianQ`, `ProbabilityTheory.integral_Iic_gaussianPDFReal_zero_one`, `ProbabilityTheory.integral_Ioi_gaussianPDFReal_zero_one_eq_gaussianQ`.
- **Tilted and shifted Gaussian interval integrals**: `ProbabilityTheory.gaussTiltedZero`, `ProbabilityTheory.gaussTiltedZero_def`, `ProbabilityTheory.gaussTiltedOne`, `ProbabilityTheory.gaussTiltedOne_def`, `ProbabilityTheory.gaussTiltedTwo`, `ProbabilityTheory.gaussTiltedTwo_def`, `ProbabilityTheory.expTiltedZero`, `ProbabilityTheory.expTiltedZero_def`, `ProbabilityTheory.expTiltedOne`, `ProbabilityTheory.expTiltedOne_def`, `ProbabilityTheory.expTiltedTwo`, `ProbabilityTheory.expTiltedTwo_def`, `ProbabilityTheory.expShiftedZero`, `ProbabilityTheory.expShiftedZero_def`, `ProbabilityTheory.expShiftedOne`, `ProbabilityTheory.expShiftedOne_def`, `ProbabilityTheory.expShiftedTwo`, `ProbabilityTheory.expShiftedTwo_def`.
- **Closed-form identities and specialization lemmas**: `ProbabilityTheory.gaussTiltedZero_eq`, `ProbabilityTheory.gaussTiltedZero_eq_erf`, `ProbabilityTheory.gaussTiltedOne_eq`, `ProbabilityTheory.gaussTiltedOne_eq_erfc`, `ProbabilityTheory.gaussTiltedTwo_eq`, `ProbabilityTheory.gaussTiltedTwo_eq_erf`, `ProbabilityTheory.gaussTiltedZero_zero`, `ProbabilityTheory.gaussTiltedOne_zero`, `ProbabilityTheory.gaussTiltedTwo_zero`, `ProbabilityTheory.expTiltedZero_eq_gauss`, `ProbabilityTheory.expTiltedOne_eq_gauss`, `ProbabilityTheory.expTiltedTwo_eq_gauss`, `ProbabilityTheory.expTiltedZero_eq`, `ProbabilityTheory.expTiltedZero_eq_erf`, `ProbabilityTheory.expTiltedOne_eq`, `ProbabilityTheory.expTiltedOne_eq_erfc`, `ProbabilityTheory.expTiltedTwo_eq`, `ProbabilityTheory.expTiltedTwo_eq_erf`, `ProbabilityTheory.expShiftedZero_eq_expTiltedZero`, `ProbabilityTheory.expShiftedOne_eq_expTiltedOne`, `ProbabilityTheory.expShiftedTwo_eq_expTiltedTwo`, `ProbabilityTheory.expShiftedZero_eq`, `ProbabilityTheory.expShiftedZero_eq_erf`, `ProbabilityTheory.expShiftedOne_eq`, `ProbabilityTheory.expShiftedOne_eq_exp`, `ProbabilityTheory.expShiftedOne_eq_erfc`, `ProbabilityTheory.expShiftedTwo_eq`, `ProbabilityTheory.expShiftedTwo_eq_exp`, `ProbabilityTheory.expShiftedTwo_eq_erf`.

**Literature-linked results**

- *theorem, exact match* — Proves exact closed-form evaluations of zeroth-, first-, and second-order tilted and shifted Gaussian interval integrals in terms of the Gaussian density, Q-function, erf, and erfc. (43 declarations; Owen 1980; Gordon 1941)

**Sources**: [Feller 1968](https://openalex.org/W2587926013), *An Introduction to Probability Theory and Its Applications, Vol. 1*; [Tong 1990](https://doi.org/10.1007/978-1-4613-9655-0), *The Multivariate Normal Distribution*; [Owen 1980](https://doi.org/10.1080/03610918008812164), *A table of normal integrals*; [Gordon 1941](https://doi.org/10.1214/aoms/1177731721), *Values of Mills' Ratio of Area to Bounding Ordinate and of the Normal Probability Integral for Large Values of the Argument*


### Truncated Isotropic Gaussians: CGF and Fenchel--Legendre Conjugate Bounds

`PaperLib.Probability.Gaussian.TruncatedGaussianCGF.Bounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Gaussian/TruncatedGaussianCGF/Bounds.lean) · 7 public theorems · 0 definitions · 642 lines

This module proves quantitative quadratic upper and lower bounds for both the cumulant generating function (CGF) and the Fenchel--Legendre conjugate of an isotropic multivariate Gaussian distribution `𝒩(0, v I_E)` (`v > 0`) conditioned on `Metric.closedBall (0 : E) R`, following Azizian--Iutzeler--Malick--Mertikopoulos (ICML 2024, Lemma F.2), together with coordinate-space and `HasLaw` specializations, a non-vacuity witness on `EuclideanSpace ℝ (Fin 1)`, and dual-ball sharpness, proved under standard Lean axioms.

**Main results**

- `PaperLib.ProbabilityTheory.truncatedGaussianCGF_bounds`, `PaperLib.ProbabilityTheory.truncatedGaussianConjugate_bounds`, `PaperLib.ProbabilityTheory.truncatedGaussianConjugate_toReal_bounds`: main CGF and Fenchel--Legendre conjugate bounds on the primal and dual balls.
- `PaperLib.ProbabilityTheory.isotropicGaussianVar_euclideanSpace_eq_multivariateGaussian`, `PaperLib.ProbabilityTheory.truncatedGaussianCGF_and_conjugate_bounds_hasLaw`: coordinate-space and random-vector formulation via `ProbabilityTheory.multivariateGaussian` and `HasLaw`.
- `PaperLib.ProbabilityTheory.truncatedGaussianCGF_nonvacuity_fin_one`, `PaperLib.ProbabilityTheory.truncatedGaussianConjugate_eq_top_of_norm_gt`: non-vacuity witness and conjugate-domain sharpness outside `closedBall 0 R`.

**Literature-linked results**

- *theorem, close match* — Proves the quantitative quadratic upper and lower bounds for the ball-truncated isotropic Gaussian CGF and its Fenchel--Legendre conjugate (Azizian--Iutzeler--Malick--Mertikopoulos, ICML 2024, Lemma F.2), EuclideanSpace HasLaw specialization, non-vacuity witness, and dual-ball sharpness. (7 declarations; Boucheron, Lugosi & Massart 2013; Vershynin 2018; Rockafellar 1970)

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*


### Truncated Isotropic Gaussians: Definitions, Tilting, Smoothness, and Derivatives

`PaperLib.Probability.Gaussian.TruncatedGaussianCGF.Properties` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Gaussian/TruncatedGaussianCGF/Properties.lean) · 45 public theorems · 7 definitions · 1,203 lines

This module defines the isotropic Gaussian measure, ball-truncated isotropic Gaussian measure, its moment and cumulant generating functions, its Fenchel--Legendre conjugate, and its exponential tilting on an arbitrary finite-dimensional real inner product space `E`, and establishes non-degeneracy, negation invariance, Cameron--Martin shifting, `C^∞` smoothness, convexity, gradient/variance identities, and a second-order Taylor integral formula, proved under standard Lean axioms.

**Main definitions**

- `PaperLib.ProbabilityTheory.isotropicGaussianVar`: isotropic centered Gaussian measure `γ_{E, v} := (z ↦ √v • z)_# γ_E`.
- `PaperLib.ProbabilityTheory.truncatedGaussianBall`: ball-truncated isotropic Gaussian measure `γ̃_{E, v, R} := γ_{E, v}[· | closedBall 0 R]`.
- `PaperLib.ProbabilityTheory.truncatedGaussianMGF`, `PaperLib.ProbabilityTheory.truncatedGaussianCGF`: moment generating function and cumulant generating function of `truncatedGaussianBall E v R`.
- `PaperLib.ProbabilityTheory.truncatedGaussianConjugate`: Fenchel--Legendre conjugate `H^*` of `truncatedGaussianCGF E v R`.
- `PaperLib.ProbabilityTheory.truncatedGaussianTilted`: exponentially tilted measure `γ̃_{E, v, R}^{(q)}`.
- `PaperLib.ProbabilityTheory.truncatedGaussianError`: relative truncation error rate `ε(v, R) = exp (-R^2 / (16 * v)) * 2 ^ (d + 3) * (d + 1)`.

**Main results**

- `PaperLib.ProbabilityTheory.isotropicGaussianVar_closedBall_pos`, `PaperLib.ProbabilityTheory.isProbabilityMeasure_truncatedGaussianBall`, `PaperLib.ProbabilityTheory.map_neg_truncatedGaussianBall`: ball positivity, probability-measure and support properties, and negation invariance.
- `PaperLib.ProbabilityTheory.integral_exp_inner_sub_stdGaussian`, `PaperLib.ProbabilityTheory.truncatedGaussianTilted_eq_map_cond`: Cameron--Martin shift and exponential tilting representation.
- `PaperLib.ProbabilityTheory.contDiff_truncatedGaussianCGF`, `PaperLib.ProbabilityTheory.convexOn_truncatedGaussianCGF`, `PaperLib.ProbabilityTheory.hasGradientAt_truncatedGaussianCGF`, `PaperLib.ProbabilityTheory.secondDeriv_truncatedGaussianCGF_slice`, `PaperLib.ProbabilityTheory.truncatedGaussianCGF_eq_integral_secondDeriv`: smoothness, convexity, gradient, tilted-variance second derivative, and Taylor integral formula.

**Literature-linked results**

- *theorem, close match* — Proves non-degeneracy, negation invariance, Cameron--Martin shift and exponential tilting identities, C^infty smoothness, convexity, gradient/variance identities, and second-order Taylor integral formula for the ball-truncated Gaussian CGF. (45 declarations; Bogachev 1998; Boucheron, Lugosi & Massart 2013; Rockafellar 1970)

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*


### Truncated Isotropic Gaussians: $\chi^2_d$ Moments, Shifted-Ball Tails, and Tilted Variance

`PaperLib.Probability.Gaussian.TruncatedGaussianCGF.TailBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Gaussian/TruncatedGaussianCGF/TailBounds.lean) · 11 public theorems · 0 definitions · 1,211 lines

This module establishes the $\chi^2_d$ exponential moments at rate $1/4$ under `stdGaussian E`, exponential tail and truncated second-moment bounds for shifted Euclidean balls, and quantitative tilted variance and boundary radial-gradient estimates for ball-truncated isotropic Gaussians, proved under standard Lean axioms.

**Main results**

- `PaperLib.ProbabilityTheory.integrable_exp_norm_sq_div_four_stdGaussian`, `PaperLib.ProbabilityTheory.integral_exp_norm_sq_div_four_stdGaussian`, `PaperLib.ProbabilityTheory.integrable_norm_sq_mul_exp_norm_sq_div_four_stdGaussian`, `PaperLib.ProbabilityTheory.integral_norm_sq_mul_exp_norm_sq_div_four_stdGaussian`: exact $\chi^2_d$ exponential moments at rate $1/4$ under `stdGaussian E`.
- `PaperLib.ProbabilityTheory.stdGaussian_compl_shiftedBall_le`, `PaperLib.ProbabilityTheory.setIntegral_compl_shiftedBall_inner_sq_le`, `PaperLib.ProbabilityTheory.sq_setIntegral_compl_shiftedBall_inner_le`: tail and truncated moment bounds for shifted Euclidean balls.
- `PaperLib.ProbabilityTheory.stdGaussian_shiftedBall_measure_ge`, `PaperLib.ProbabilityTheory.secondDeriv_truncatedGaussianCGF_slice_bounds`, `PaperLib.ProbabilityTheory.norm_gradient_truncatedGaussianCGF_sub_smul_le`: tilted variance and boundary radial-gradient estimates.

**Literature-linked results**

- *theorem, close match* — Establishes exact chi-squared exponential moments at rate 1/4, shifted-ball tail and truncated second-moment bounds, tilted variance bounds along rays, and the boundary radial-gradient estimate (Azizian--Iutzeler--Malick--Mertikopoulos, ICML 2024, Lemma F.2). (11 declarations; Boucheron, Lugosi & Massart 2013; Vershynin 2018)

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*


### Cameron--Martin Hellinger Formulas for Gaussian White Noise

`PaperLib.Probability.Gaussian.WhiteNoise.CameronMartin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Gaussian/WhiteNoise/CameronMartin.lean) · 11 public theorems · 2 definitions · 767 lines

This module proves the exact Cameron--Martin Hellinger affinity and squared Hellinger distance formulas for the path-space Gaussian white noise model `PaperLib.ProbabilityTheory.gwnLaw` on `C(unitInterval, ℝ)` via dyadic filtration martingale limits:

1. **Dyadic increment map (`PaperLib.ProbabilityTheory.dyadicIncrements`, `PaperLib.ProbabilityTheory.comap_dyadicIncrements_eq_dyadicObservationFiltration`, `PaperLib.ProbabilityTheory.map_dyadicIncrements_gwnLaw`)**: shows that `dyadicIncrements m` generates the level-`m` dyadic observation `σ`-algebra `TauCeti.dyadicObservationFiltration 1 m` and pushes `gwnLaw σ f` forward to the exact finite product Gaussian law `(Measure.dirac 0).prod (Measure.pi fun k ↦ gaussianReal μ_k (σ^2 / 2^m))`.
2. **Cameron--Martin Hellinger formulas (`PaperLib.ProbabilityTheory.ehellingerAffinity_gwnLaw`, `PaperLib.ProbabilityTheory.ehellingerSq_gwnLaw`, `PaperLib.ProbabilityTheory.sqHellingerDist_gwnLaw`, `PaperLib.ProbabilityTheory.ehellingerSq_gwnLaw_inv_sqrt`, `PaperLib.ProbabilityTheory.sqHellingerDist_gwnLaw_inv_sqrt`)**: combines filtration convergence (`PaperLib.InformationTheory.tendsto_ehellingerAffinity_trim`), product Gaussian affinity, and dyadic `L^2([0, 1])` conditional expectation convergence to prove $$\mathrm{Aff}(P_{\sigma, f}, P_{\sigma, g}) = \exp\!\left(-\frac{1}{8\sigma^2} \int_0^1 (f(x) - g(x))^2\,dx\right)$$ and the corresponding formulas for `InformationTheory.ehellingerSq` and `InformationTheory.sqHellingerDist`, together with the zero-noise singularity witness `PaperLib.ProbabilityTheory.ehellingerAffinity_gwnLaw_zero_noise_ne`.

**Main definitions**

- `PaperLib.ProbabilityTheory.dyadicIncrements`: dyadic increment map on `C(unitInterval, ℝ)`.

**Main results**

- `PaperLib.ProbabilityTheory.dyadicIncrements_def`, `PaperLib.ProbabilityTheory.continuous_dyadicIncrements`, `PaperLib.ProbabilityTheory.measurable_dyadicIncrements`, `PaperLib.ProbabilityTheory.comap_dyadicIncrements_eq_dyadicObservationFiltration`, `PaperLib.ProbabilityTheory.map_dyadicIncrements_gwnLaw`
- `PaperLib.ProbabilityTheory.ehellingerAffinity_gwnLaw`, `PaperLib.ProbabilityTheory.ehellingerSq_gwnLaw`, `PaperLib.ProbabilityTheory.sqHellingerDist_gwnLaw`, `PaperLib.ProbabilityTheory.ehellingerSq_gwnLaw_inv_sqrt`, `PaperLib.ProbabilityTheory.sqHellingerDist_gwnLaw_inv_sqrt`, `PaperLib.ProbabilityTheory.ehellingerAffinity_gwnLaw_zero_noise_ne`

**Literature-linked results**

- *theorem, exact match* — Proves exact Cameron-Martin formulas for Hellinger affinity and squared Hellinger distance between shifted path-space Gaussian white noise laws via dyadic filtration limits. (11 declarations; Cameron & Martin 1944; Kakutani 1948; Bogachev 1998)

**Sources**: [Giné & Nickl 2015](https://doi.org/10.1017/cbo9781107337862), *Mathematical Foundations of Infinite-Dimensional Statistical Models*; [Tsybakov 2008](https://doi.org/10.1007/b13794), *Introduction to Nonparametric Estimation*; [Cameron & Martin 1944](https://doi.org/10.2307/1969276), *Transformations of Wiener Integrals Under Translations*; [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Kakutani 1948](https://doi.org/10.2307/1969123), *On Equivalence of Infinite Product Measures*


### Filtration Limits and Product Tensorization of Hellinger Affinity

`PaperLib.Probability.Gaussian.WhiteNoise.Filtration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Gaussian/WhiteNoise/Filtration.lean) · 8 public theorems · 0 definitions · 554 lines

This module develops measure-theoretic convergence and product-Gaussian closed forms for the Hellinger affinity `InformationTheory.ehellingerAffinity`:

1. **Pullback invariance and filtration convergence (`PaperLib.InformationTheory.ehellingerAffinity_trim_eq_map`, `PaperLib.InformationTheory.tendsto_ehellingerAffinity_trim`)**: restricting two finite measures `P, Q` on `(Ω, m₀)` to the pullback `σ`-algebra `MeasurableSpace.comap g mY` recovers the pushforward affinity `ehellingerAffinity (P.map g) (Q.map g)`; along any increasing filtration `ℱ : Filtration ℕ m₀` generating `m₀` (`⨆ n, ℱ n = m₀`), the trimmed affinities converge to `ehellingerAffinity P Q` via Lévy's upward martingale convergence theorem.
2. **Univariate and finite-product Gaussian Hellinger affinities (`PaperLib.InformationTheory.ehellingerAffinity_gaussianReal`, `PaperLib.InformationTheory.ehellingerAffinity_pi`, `PaperLib.InformationTheory.ehellingerAffinity_pi_gaussianReal`)**: closed-form exponential formulas for equal-variance univariate Gaussians (`v ≠ 0`), finite-product multiplicativity over arbitrary `Fintype` index sets, Dirac product invariance, and explicit finite-product Gaussian affinities, together with zero-variance boundary sharpness and nontrivial binary filtration witnesses.

**Main results**

- `PaperLib.InformationTheory.ehellingerAffinity_trim_eq_map`
- `PaperLib.InformationTheory.tendsto_ehellingerAffinity_trim`
- `PaperLib.InformationTheory.ehellingerAffinity_gaussianReal`
- `PaperLib.InformationTheory.ehellingerAffinity_prod_dirac_left`
- `PaperLib.InformationTheory.ehellingerAffinity_pi`
- `PaperLib.InformationTheory.ehellingerAffinity_pi_gaussianReal`
- `PaperLib.InformationTheory.ehellingerAffinity_gaussianReal_zero_var_ne`
- `PaperLib.InformationTheory.exists_filtration_ehellingerAffinity_strict_and_tendsto`

**Literature-linked results**

- *theorem, close match* — Establishes pullback invariance, monotone filtration convergence, and finite-product Gaussian closed forms for Hellinger affinity. (8 declarations; Kakutani 1948; Cameron & Martin 1944; van der Vaart & Wellner 1996)

**Sources**: [Giné & Nickl 2015](https://doi.org/10.1017/cbo9781107337862), *Mathematical Foundations of Infinite-Dimensional Statistical Models*; [Tsybakov 2008](https://doi.org/10.1007/b13794), *Introduction to Nonparametric Estimation*; [Kakutani 1948](https://doi.org/10.2307/1969123), *On Equivalence of Infinite Product Measures*; [Cameron & Martin 1944](https://doi.org/10.2307/1969276), *Transformations of Wiener Integrals Under Translations*; [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*


### The Gaussian White Noise Model on Continuous Path Space

`PaperLib.Probability.Gaussian.WhiteNoise.Model` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Gaussian/WhiteNoise/Model.lean) · 14 public theorems · 2 definitions · 260 lines

Flags: 1 formalization caveat

This module constructs the canonical path-space Gaussian white noise experiment on `C(unitInterval, ℝ)` and establishes its fundamental increment laws:

1. **Integrated drift and Gaussian white noise law (`PaperLib.ProbabilityTheory.antiderivUnitInterval`, `PaperLib.ProbabilityTheory.gwnLaw`)**: maps each regression function $f \in L^1([0, 1])$ to its continuous indefinite integral path $I(f)(t) = \int_0^t f(s)\,ds$ in `C(unitInterval, ℝ)` (totalized to `0` when not integrable on `[0, 1]`), and defines the observation law $P_{\sigma, f} = \mathrm{gwnLaw}\,\sigma\,f$ as the pushforward of `stdWienerMeasure` under the continuous affine shift $w \mapsto \sigma w + I(f)$.
2. **Basic identities and increment laws (`PaperLib.ProbabilityTheory.isProbabilityMeasure_gwnLaw`, `PaperLib.ProbabilityTheory.gwnLaw_zero_drift`, `PaperLib.ProbabilityTheory.gwnLaw_zero_noise`, `PaperLib.ProbabilityTheory.gwnLaw.hasLaw_sub_eval`)**: verifies Borel probability regularity, zero-drift and zero-noise specializations, drift congruence on `[0, 1]`, almost-sure vanishing at `0`, and exact Gaussian increment laws $\mathcal{N}(\int_s^t f, \sigma^2 (t - s))$.

**Main definitions**

- `PaperLib.ProbabilityTheory.antiderivUnitInterval`: continuous indefinite integral path on `[0, 1]`.
- `PaperLib.ProbabilityTheory.gwnLaw`: path-space Gaussian white noise law on `C(unitInterval, ℝ)`.

**Main results**

- `PaperLib.ProbabilityTheory.antiderivUnitInterval_def`, `PaperLib.ProbabilityTheory.antiderivUnitInterval_apply`, `PaperLib.ProbabilityTheory.antiderivUnitInterval_of_not_integrableOn`, `PaperLib.ProbabilityTheory.antiderivUnitInterval_zero`, `PaperLib.ProbabilityTheory.antiderivUnitInterval_apply_zero`, `PaperLib.ProbabilityTheory.antiderivUnitInterval_sub_apply`, `PaperLib.ProbabilityTheory.antiderivUnitInterval_congr`
- `PaperLib.ProbabilityTheory.gwnLaw_def`, `PaperLib.ProbabilityTheory.isProbabilityMeasure_gwnLaw`, `PaperLib.ProbabilityTheory.gwnLaw_one_zero`, `PaperLib.ProbabilityTheory.gwnLaw_zero_noise`, `PaperLib.ProbabilityTheory.gwnLaw_congr`, `PaperLib.ProbabilityTheory.gwnLaw_zero_drift`, `PaperLib.ProbabilityTheory.gwnLaw_ae_eval_zero`, `PaperLib.ProbabilityTheory.gwnLaw.hasLaw_sub_eval`

**Literature-linked results**

- *theorem, close match* — Establishes probability-measure, increment-distribution, and independent-increment properties of the canonical Gaussian white noise model on continuous path space. (15 declarations; Cameron & Martin 1944; Tsybakov 2008; Kuo 1975)

**Sources**: [Giné & Nickl 2015](https://doi.org/10.1017/cbo9781107337862), *Mathematical Foundations of Infinite-Dimensional Statistical Models*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Cameron & Martin 1944](https://doi.org/10.2307/1969276), *Transformations of Wiener Integrals Under Translations*; [Tsybakov 2008](https://doi.org/10.1007/b13794), *Introduction to Nonparametric Estimation*; [Kuo 1975](https://doi.org/10.1007/bfb0082007), *Gaussian Measures in Banach Spaces*


### Zero-One Non-Vanishing on Finite Wiener Chaos

`PaperLib.Probability.Gaussian.WienerSpace.FiniteChaos` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Gaussian/WienerSpace/FiniteChaos.lean) · 15 public theorems · 11 definitions · 910 lines

This module defines the finite-degree Wiener chaos subspaces of `L²(wienerSeqMeasure)` with respect to the canonical infinite-dimensional multi-index Hermite basis `PaperLib.ProbabilityTheory.wienerHermiteBasis` and proves the standard Lean axioms zero-one non-vanishing theorem:

1. **Finite Wiener chaos**: `PaperLib.ProbabilityTheory.InFiniteWienerChaos` and `PaperLib.ProbabilityTheory.finiteWienerChaosSubmodule`, closed under `0`, `+`, `•`, and monotone in `d`.
2. **Zero-one non-vanishing**: `PaperLib.ProbabilityTheory.ae_ne_zero_of_inFiniteWienerChaos` — any nonzero element `F ∈ L²(wienerSeqMeasure)` of finite Wiener chaos is almost everywhere nonzero.
3. **Positive and sharpness witnesses**: `PaperLib.ProbabilityTheory.ae_ne_zero_wienerIso` (linear chaos witness for `h ≠ 0`), `PaperLib.ProbabilityTheory.ae_ne_zero_wienerHermiteBasis` (multi-index Hermite witness of any degree), `PaperLib.ProbabilityTheory.not_ae_ne_zero_zero_inFiniteWienerChaos` (sharpness of `F ≠ 0`), and `PaperLib.ProbabilityTheory.not_inFiniteWienerChaos_wienerPosFirstCoordIndLp` (sharpness of the finite chaos hypothesis via the coordinate half-space indicator `1_{ω 0 > 0}`).

**Main declarations**

- `PaperLib.ProbabilityTheory.InFiniteWienerChaos`, `PaperLib.ProbabilityTheory.inFiniteWienerChaos_def`, `PaperLib.ProbabilityTheory.finiteWienerChaosSubmodule`, `PaperLib.ProbabilityTheory.mem_finiteWienerChaosSubmodule_iff`, `PaperLib.ProbabilityTheory.inFiniteWienerChaos_zero`, `PaperLib.ProbabilityTheory.InFiniteWienerChaos.add`, `PaperLib.ProbabilityTheory.InFiniteWienerChaos.smul`, `PaperLib.ProbabilityTheory.InFiniteWienerChaos.mono`.
- `PaperLib.ProbabilityTheory.ae_ne_zero_of_inFiniteWienerChaos`.
- `PaperLib.ProbabilityTheory.inFiniteWienerChaos_wienerL2Iso`, `PaperLib.ProbabilityTheory.ae_ne_zero_wienerIso`, `PaperLib.ProbabilityTheory.inFiniteWienerChaos_wienerHermiteBasis`, `PaperLib.ProbabilityTheory.ae_ne_zero_wienerHermiteBasis`, `PaperLib.ProbabilityTheory.not_ae_ne_zero_zero_inFiniteWienerChaos`, `PaperLib.ProbabilityTheory.wienerPosFirstCoordIndLp`, `PaperLib.ProbabilityTheory.wienerPosFirstCoordIndLp_ne_zero`, `PaperLib.ProbabilityTheory.not_ae_ne_zero_wienerPosFirstCoordIndLp`, `PaperLib.ProbabilityTheory.not_inFiniteWienerChaos_wienerPosFirstCoordIndLp`.

**Literature-linked results**

- *theorem, close match* — Finite Wiener chaos submodule structure, almost-everywhere nonvanishing of nonzero finite-chaos elements, and infinite-chaos indicator witnesses. (15 declarations; Carbery & Wright 2001; Cameron & Martin 1947)

**Sources**: [Nualart 1995](https://doi.org/10.1007/978-1-4757-2437-0), *The Malliavin Calculus and Related Topics*; [Nourdin & Peccati 2012](https://doi.org/10.1017/cbo9781139084659), *Normal Approximations with Malliavin Calculus*; [Carbery & Wright 2001](https://doi.org/10.4310/mrl.2001.v8.n3.a1), *Distributional and L^q norm inequalities for polynomials over convex bodies in R^n*; [Cameron & Martin 1947](https://doi.org/10.2307/1969178), *The Orthogonal Development of Non-Linear Functionals in Series of Fourier-Hermite Functionals*


### Canonical Wiener Space, Isonormal Gaussian Process, and Multi-Index Hermite Basis

`PaperLib.Probability.Gaussian.WienerSpace.Isonormal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Gaussian/WienerSpace/Isonormal.lean) · 36 public theorems · 11 definitions · 890 lines

This module constructs the canonical sequence-model Wiener space `(WienerOmega, wienerSeqMeasure)` as the countable product of standard Gaussian measures on `ℕ → ℝ`, the tangent Hilbert space `WienerH = L²(ℝ)`, the canonical isonormal Gaussian process `wienerIso`, and the canonical infinite- dimensional multi-index Hermite Hilbert basis `wienerHermiteBasis` of `L²(wienerSeqMeasure)`:

1. **Canonical Wiener space and tangent Hilbert space**: `PaperLib.ProbabilityTheory.WienerOmega`, `PaperLib.ProbabilityTheory.wienerSeqMeasure`, and `PaperLib.ProbabilityTheory.WienerH`.
2. **Coordinate Gaussians and isonormal linear isometry**: finite coordinate projections `PaperLib.ProbabilityTheory.wienerResN`, orthonormal coordinate variables `PaperLib.ProbabilityTheory.wienerCoordLp`, the Hilbert-space `L²`-isometry `PaperLib.ProbabilityTheory.wienerL2Iso`, and the everywhere-measurable linear isonormal Gaussian process `PaperLib.ProbabilityTheory.wienerIso`.
3. **Joint Gaussian law and linear-isometry invariance**: `PaperLib.ProbabilityTheory.map_wienerIso_eq_of_inner_eq`, `PaperLib.ProbabilityTheory.hasLaw_wienerIso_of_orthonormal`, `PaperLib.ProbabilityTheory.map_wienerIso_comp_linearIsometry`, and `PaperLib.ProbabilityTheory.map_wienerIso_comp_linearIsometry_self`.
4. **Canonical infinite-dimensional multi-index Hermite basis**: `PaperLib.ProbabilityTheory.wienerHermitePoly`, `PaperLib.ProbabilityTheory.wienerHermiteLp`, and `PaperLib.ProbabilityTheory.wienerHermiteBasis`.

**Main declarations**

- `PaperLib.ProbabilityTheory.WienerOmega`, `PaperLib.ProbabilityTheory.wienerSeqMeasure`, `PaperLib.ProbabilityTheory.WienerH`.
- `PaperLib.ProbabilityTheory.wienerResN`, `PaperLib.ProbabilityTheory.measurePreserving_wienerResN`, `PaperLib.ProbabilityTheory.wienerCoordLp`, `PaperLib.ProbabilityTheory.orthonormal_wienerCoordLp`, `PaperLib.ProbabilityTheory.wienerL2Iso`, `PaperLib.ProbabilityTheory.wienerL2Iso_hermiteFunctionLp`, `PaperLib.ProbabilityTheory.wienerIso`, `PaperLib.ProbabilityTheory.isIsonormalProcess_wienerIso`, `PaperLib.ProbabilityTheory.toL2Isometry_isIsonormalProcess_wienerIso`.
- `PaperLib.ProbabilityTheory.map_wienerIso_eq_of_inner_eq`, `PaperLib.ProbabilityTheory.hasLaw_wienerIso_of_orthonormal`, `PaperLib.ProbabilityTheory.map_wienerIso_comp_linearIsometry`, `PaperLib.ProbabilityTheory.map_wienerIso_comp_linearIsometry_self`.
- `PaperLib.ProbabilityTheory.wienerHermitePoly`, `PaperLib.ProbabilityTheory.wienerHermiteLp`, `PaperLib.ProbabilityTheory.orthonormal_wienerHermiteLp`, `PaperLib.ProbabilityTheory.orthogonal_span_range_wienerHermiteLp_eq_bot`, `PaperLib.ProbabilityTheory.wienerHermiteBasis`, `PaperLib.ProbabilityTheory.coeFn_wienerHermiteBasis`.

**Literature-linked results**

- *theorem, exact match* — Countable Gaussian product space, canonical isonormal linear isometry on l2, and completeness of the multi-index Hermite orthonormal Hilbert basis of L2(Ω). (37 declarations; Cameron & Martin 1947; Itô 1951; Dynkin & Mandelbaum 1983)

**Sources**: [Nualart 1995](https://doi.org/10.1007/978-1-4757-2437-0), *The Malliavin Calculus and Related Topics*; [Nourdin & Peccati 2012](https://doi.org/10.1017/cbo9781139084659), *Normal Approximations with Malliavin Calculus*; [Cameron & Martin 1947](https://doi.org/10.2307/1969178), *The Orthogonal Development of Non-Linear Functionals in Series of Fourier-Hermite Functionals*; [Itô 1951](https://doi.org/10.2969/jmsj/00310157), *Multiple Wiener Integral*; [Dynkin & Mandelbaum 1983](https://doi.org/10.1214/aos/1176346241), *Symmetric Statistics, Poisson Point Processes, and Multiple Wiener Integrals*


### Pointed Continuous Path Spaces and Wiener Measure on `C₀([0, 1], ℝ)`

`PaperLib.Probability.Gaussian.ZeroPath` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Gaussian/ZeroPath.lean) · 18 public theorems · 8 definitions · 331 lines

This module constructs the pointed continuous-path Banach space `ProbabilityTheory.ZeroPath T t₀` of continuous real-valued paths on a topological space `T` vanishing at a basepoint `t₀ : T`, together with the projection `ProbabilityTheory.toZeroPathUnitInterval` and the standard Wiener probability measure `ProbabilityTheory.stdWienerZeroMeasure` on `ProbabilityTheory.ZeroPathUnitInterval = ZeroPath unitInterval 0`.

**Main declarations**

- `ProbabilityTheory.zeroPathSubmodule`, `ProbabilityTheory.ZeroPath`: the closed subspace of `C(T, ℝ)` vanishing at `t₀ : T`, complete whenever `T` is compact.
- `ProbabilityTheory.ZeroPath.coeCLM`, `ProbabilityTheory.ZeroPath.evalCLM`, `ProbabilityTheory.ZeroPath.precomp`: continuous linear inclusion, point evaluation, and basepoint-preserving precomposition maps on `ZeroPath`.
- `ProbabilityTheory.ZeroPathUnitInterval`, `ProbabilityTheory.toZeroPathUnitInterval`: the pointed unit-interval path space `C₀([0, 1], ℝ)` and the canonical projection `γ ↦ γ - γ 0`.
- `ProbabilityTheory.stdWienerZeroMeasure`, `ProbabilityTheory.map_coe_stdWienerZeroMeasure`, `ProbabilityTheory.hasLaw_eval_stdWienerZeroMeasure`, `ProbabilityTheory.hasLaw_sub_eval_stdWienerZeroMeasure`, `ProbabilityTheory.indepFun_sub_eval_evalFinset_stdWienerZeroMeasure`, `ProbabilityTheory.hasLaw_toZeroPathUnitInterval_unitIntervalRestrict_stdWienerZeroMeasure`: the standard Wiener measure on `ZeroPathUnitInterval` and its Gaussian law, independent increment, and pathwise restriction properties.

**Literature-linked results**

- *theorem, exact match* — Proves Banach-space norm and operator bounds, inclusion pushforward recovery of standard Wiener measure on C([0, 1], R), and independent Gaussian increment laws on ZeroPathUnitInterval. (18 declarations; Cameron & Martin 1944; Prokhorov 1956)

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Cameron & Martin 1944](https://doi.org/10.1002/sapm1944231195), *The Wiener Measure of Hilbert Neighborhoods in the Space of Real Continuous Functions*; [Prokhorov 1956](https://doi.org/10.1137/1101016), *Convergence of Random Processes and Limit Theorems in Probability Theory*


