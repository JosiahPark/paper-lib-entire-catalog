# Quantile

Area `PaperLib.Probability.Quantile` of DeepMind's PaperLib: 9 modules, 308 public theorems, 38 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `GaltonWassersteinQuantile/InverseQuantileWasserstein` | 26 | Generalized Inverse Quantile Extensions, Countermonotonic Couplings, and 1D Wasserstein Geometry |
| `OrderStatistic/QuantileGammaRatio` | 9 | Pointwise Quantile Regularity and Three-Block Gamma-Ratio Order-Statistic Laws |
| `PMFDataProcPinskerInterop/DataProcessingBridge` | 33 | Kantorovich-Rubinstein Expectation Duality, Markov-Kernel Data Processing, and Pinsker Bridges |
| `QuantileProcess/Basic` | 83 | Bounded Quantile Spaces, Empirical Quantile Steps, and Compact-Interval Densities |
| `QuantileProcess/Limit` | 30 | Functional Central Limit Theorem for the Empirical Quantile Process |
| `SoftQuantile` | 38 | Smooth Quantile Selectors and Soft Quantiles of Probability Measures |
| `StableLevyQuantileInterop/StableWassersteinBridge` | 37 | Stable Characteristic Exponents, Lévy Tails, and Quantile-Coupling Wasserstein Bridges |
| `WassersteinFrechetKusuoka/WassersteinFrechetCoupling` | 23 | One-Dimensional Wasserstein Quantile Formula and Fréchet–Hoeffding Couplings |
| `WassersteinFrechetKusuoka/WassersteinQuantileKusuoka` | 29 | Kusuoka–Acerbi Spectral Risk Measures, Coherence, and Concrete Wasserstein Witnesses |

### Generalized Inverse Quantile Extensions, Countermonotonic Couplings, and 1D Wasserstein Geometry

`PaperLib.Probability.Quantile.GaltonWassersteinQuantile.InverseQuantileWasserstein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Quantile/GaltonWassersteinQuantile/InverseQuantileWasserstein.lean) · 26 public theorems · 4 definitions · 1,121 lines

This module extends the canonical `Mathlib` and `TauCeti` quantile and one-dimensional optimal transport foundations (`MeasureTheory.Measure.quantile`, `MeasureTheory.Measure.quantileCoupling`, `TauCeti.wassersteinEDist`, `TauCeti.IsCoupling`, `TauCeti.HasFiniteMoment`, and `ProbabilityTheory.cdf`) under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Probability.Quantile.countermonotonicCoupling`: the countermonotonic coupling of two real measures as the law of `(μ.quantile U, ν.quantile (1 - U))` for `U ~ Uniform(0, 1)`.

**Main results**

- **Quantile & Skorokhod change-of-variables extensions**: `PaperLib.Probability.Quantile.quantile_cdf_le`, `PaperLib.Probability.Quantile.skorokhodQuantile_comp_pushforward_eq_law`, `PaperLib.Probability.Quantile.integrableOn_quantile_comp_iff`, `PaperLib.Probability.Quantile.integral_quantile_eq_integral`, and `PaperLib.Probability.Quantile.lintegral_quantile_eq_lintegral`.
- **Countermonotonic coupling & Fréchet–Hoeffding bounds**: `PaperLib.Probability.Quantile.countermonotonicCoupling_def`, `PaperLib.Probability.Quantile.isProbabilityMeasure_countermonotonicCoupling`, `PaperLib.Probability.Quantile.isCoupling_countermonotonicCoupling`, `PaperLib.Probability.Quantile.map_swap_countermonotonicCoupling`, `PaperLib.Probability.Quantile.frechetHoeffding_bounds`, `PaperLib.Probability.Quantile.countermonotonicCoupling_measureReal_Iic_prod`, and `PaperLib.Probability.Quantile.frechetHoeffding_attainment`.
- **Compact-rectangle concordance, supermodular & quadratic transport optimality**: `PaperLib.Probability.Quantile.integral_le_of_measureReal_Iic_prod_le`, `PaperLib.Probability.Quantile.integral_supermodular_le_quantileCoupling`, `PaperLib.Probability.Quantile.integral_countermonotonicCoupling_le_supermodular`, `PaperLib.Probability.Quantile.integral_mul_le_quantileCoupling`, `PaperLib.Probability.Quantile.integral_countermonotonicCoupling_le_mul`, and `PaperLib.Probability.Quantile.integral_sub_sq_extremal_couplings`.
- **One-dimensional `p`-Wasserstein and Vallender `L¹` CDF identities**: `PaperLib.Probability.Quantile.integrableOn_abs_quantile_sub_rpow`, `PaperLib.Probability.Quantile.oneDimWassersteinP_toReal_rpow_eq_integral`, `PaperLib.Probability.Quantile.oneDimWassersteinP_map_mul_pos`, `PaperLib.Probability.Quantile.integrable_abs_cdf_sub_of_hasFiniteMoment`, `PaperLib.Probability.Quantile.oneDimWassersteinOne_toReal_eq_integral_abs_cdf_sub`, and `PaperLib.Probability.Quantile.oneDimWassersteinOne_toReal_eq_mean_sub_of_stochasticDominance`.
- **Dirac collapse and strict coupling separation**: `PaperLib.Probability.Quantile.quantileCoupling_dirac_eq_countermonotonicCoupling`, `PaperLib.Probability.Quantile.exists_strict_coupling_product_gap`, and `PaperLib.Probability.Quantile.exists_supermodular_coupling_gap`.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Santambrogio 2015](https://doi.org/10.1007/978-3-319-20828-2), *Optimal Transport for Applied Mathematicians*; [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*


### Pointwise Quantile Regularity and Three-Block Gamma-Ratio Order-Statistic Laws

`PaperLib.Probability.Quantile.OrderStatistic.QuantileGammaRatio` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Quantile/OrderStatistic/QuantileGammaRatio.lean) · 9 public theorems · 0 definitions · 543 lines

This module establishes pointwise regularity for the lower quantile function `MeasureTheory.Measure.quantile` together with exact finite-sample quantile and Gamma-ratio representations for sample order statistics `PaperLib.ProbabilityTheory.seqOrderStatistic`:

1. **Pointwise quantile exactness, support positivity, continuity, and inverse derivative**: strict lower bounds on `μ.quantile p` when `μ (Set.Ioi a) = 1` (in particular positivity when `μ (Set.Ioi 0) = 1`), right-inversion `cdf μ (μ.quantile p) = p` and level uniqueness `μ.quantile u = μ.quantile p ↔ u = p` when `HasDerivAt (cdf μ) c (μ.quantile p)`, pointwise continuity `ContinuousAt μ.quantile p` and inverse derivative `HasDerivAt μ.quantile c⁻¹ p` when `0 < c` (proved via a two-sided Galois squeeze without assuming global differentiability), and differentiability of `cdf μ` at continuity points of a nonnegative Lebesgue density.
2. **Joint quantile pushforward and three-block Dirichlet–Gamma representation**: equality in law between the `n`-tuple of order statistics of an i.i.d. `μ`-sample and the coordinatewise `μ.quantile` image of standard uniform order statistics, together with the exact three-block Gamma-ratio representation of a pair of uniform order statistics `(U_{(k₁, n)}, U_{(k₂, n)})` for `1 ≤ k₁ < k₂ ≤ n`.

**Main declarations**

- `PaperLib.MeasureTheory.Measure.lt_quantile_of_measure_Ioi_eq_one`, `PaperLib.MeasureTheory.Measure.quantile_pos_of_measure_Ioi_eq_one`: strict lower bounds and positivity for interior quantiles of laws concentrated on `(a, ∞)` or `(0, ∞)`.
- `PaperLib.MeasureTheory.Measure.cdf_quantile_eq_of_hasDerivAt`, `PaperLib.MeasureTheory.Measure.quantile_eq_iff_of_hasDerivAt`, `PaperLib.MeasureTheory.Measure.continuousAt_quantile_of_hasDerivAt`, `PaperLib.MeasureTheory.Measure.hasDerivAt_quantile_of_hasDerivAt`, `PaperLib.MeasureTheory.Measure.hasDerivAt_cdf_of_withDensity`: pointwise right-inversion, local injectivity, continuity, inverse derivative of `μ.quantile`, and Lebesgue-density CDF differentiation.
- `PaperLib.ProbabilityTheory.hasLaw_tuple_seqOrderStatistic_eq_map_quantile_uniform`, `PaperLib.ProbabilityTheory.hasLaw_pair_seqOrderStatistic_uniformMeasure_eq_gamma_ratio`: joint quantile representation of i.i.d. order-statistic tuples and three-block Gamma-ratio law of uniform order-statistic pairs.

**Sources**: [Rényi 1953](https://doi.org/10.1007/bf02127580), *On the theory of order statistics*; [Beirlant, Vynckier, Guillou & Stărică 2002](https://doi.org/10.1023/a:1022171205129), *On Exponential Representations of Log-Spacings of Extreme Order Statistics*; [David & Nagaraja 2003](https://doi.org/10.1002/0471722162), *Order Statistics*; [Arnold, Balakrishnan & Nagaraja 2008](https://doi.org/10.1137/1.9780898719062), *A First Course in Order Statistics*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Kantorovich-Rubinstein Expectation Duality, Markov-Kernel Data Processing, and Pinsker Bridges

`PaperLib.Probability.Quantile.PMFDataProcPinskerInterop.DataProcessingBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Quantile/PMFDataProcPinskerInterop/DataProcessingBridge.lean) · 33 public theorems · 0 definitions · 1,182 lines

This module establishes bridges unifying discrete `PMF` total variation, `Finsupp` `ℓ¹`-norms, bounded-Lipschitz expectations, Markov-kernel Dobrushin contractions, and Pinsker-Bretagnolle-Huber Kullback-Leibler bounds under standard Lean axioms:

1. **Total-variation bounded expectation duality and `BoundedLipschitzMap` bridges**: oscillation duality `|distExpect p f - distExpect q f| ≤ (b - a) * TV(p, q)`, zero-net-mass `Finsupp` oscillation duality `finsupp_expect_sub_le_osc_mul_l1Norm`, nonnegative sup-norm total-variation bound `distExpect_boundedLip_tvDuality_bound` on `MeasureTheory.BoundedLipschitzMap X ℝ`, Lipschitz-diameter duality, signed `2 * ‖f‖_∞` bounds, exact variational `sSup` duality over `[0, 1]` test functions (and discrete-metric bounded Lipschitz functions), and measure-integral identification `distExpect_eq_integral_toMeasure`.
2. **Markov-kernel `Finsupp.l1Norm` data-processing contraction with Dobrushin sharpening**: zero-net-mass signed contraction `finsuppL1Norm_linearCombination_dobrushin_le`, stochastic pushforward contraction `finsuppL1Norm_stochasticPushforward_le`, compatibility between `Finsupp.linearCombination`, `PMF.bind`, `ProbabilityTheory.Kernel`, and `Matrix.vecMul`, exact Dobrushin ergodic coefficient sharpening via `ProbabilityTheory.dobrushinCoeff` and `ProbabilityTheory.IsDoeblinMinorized`, and deterministic `Finsupp.mapDomain` contraction.
3. **Pinsker and Bretagnolle-Huber data-processing inequalities**: transport of `InformationTheory.klDiv` via Pinsker's inequality (`TauCeti.etvDist_sq_le_two_mul_klDiv`) and Bretagnolle-Huber (`InformationTheory.tvDist_sq_le_four_mul_one_sub_exp_neg_toReal_klDiv`) to `Finsupp.l1Norm` and `PMF.bind` pushforwards via `InformationTheory.klDiv_comp_right_le`.
4. **Parametric `n`-coin Bernoulli product and non-vacuity contraction examples**: an explicit `n`-coin Bernoulli product example for all `n ≥ 2` separating product total variation from additive Dobrushin bounds via multiplicative coupling, together with a non-degenerate Dobrushin Markov-kernel contraction and Kantorovich-Rubinstein sharpness example.

**Main declarations**

- `PaperLib.Probability.DataProcessing.distExpect_boundedLip_tvDuality_bound`: nonnegative sup-norm total-variation expectation bound `|distExpect p f - distExpect q f| ≤ ‖f.toBoundedContinuousFunction‖ * TV(p, q)` on `MeasureTheory.BoundedLipschitzMap`.
- `PaperLib.Probability.DataProcessing.finsuppL1Norm_stochasticPushforward_le`: Markov linear-combination data-processing contraction on `X →₀ ℝ`.
- `PaperLib.Probability.DataProcessing.finsuppL1Norm_kernelPushforward_le_dobrushin`: Dobrushin ergodic-coefficient sharpening for `Kernel` pushforwards on `X →₀ ℝ`.
- `PaperLib.Probability.DataProcessing.finsuppL1Norm_half_le_sqrt_min_pinskerBH_klDiv`: combined Pinsker-Bretagnolle-Huber bound on `(1 / 2) * (η₁ - η₂).l1Norm`.

**Literature-linked results**

- *theorem, close match* — Establishes oscillation, bounded-Lipschitz, and Kantorovich-Rubinstein variational characterizations of discrete total-variation distance together with Dobrushin contraction and Doeblin minorization bounds under stochastic kernels. (27 declarations; Dobrushin 1956; Villani 2008)
- *theorem, close match* — Proves discrete Pinsker and Bretagnolle-Huber L1-KL bounds, KL data-processing contraction under PMF bind, and combined Dobrushin-Pinsker bounds with Bernoulli product witnesses. (5 declarations; Csiszár 1967; Dobrushin 1956)

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Dobrushin 1956](https://doi.org/10.1137/1101006), *Central Limit Theorem for Nonstationary Markov Chains. I*; [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*; [Csiszár 1967](https://openalex.org/W3127518054), *Information-type measures of difference of probability distributions and indirect observation*


### Bounded Quantile Spaces, Empirical Quantile Steps, and Compact-Interval Densities

`PaperLib.Probability.Quantile.QuantileProcess.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Quantile/QuantileProcess/Basic.lean) · 83 public theorems · 7 definitions · 1,427 lines

Flags: 1 formalization caveat

This module develops reusable Banach-space, finite-sample, Baire-1, and inverse-CDF regularity foundations for empirical and population quantile processes on `(0, 1)`:

1. **Banach space $\ell^\infty(0, 1)$ and measurable subspace $\ell_m^\infty(0, 1)$**: Borel $\sigma$-algebra instances on `lp E p` (`[Fact (1 ≤ p)]`), norm bounds (`abs_apply_le_norm`, `norm_le_of_forall_abs_le`), the closed linear subspace `PaperLib.ProbabilityTheory.measurableBoundedIoo01`, the bounded restriction constructor `PaperLib.ProbabilityTheory.mkBoundedIoo01`, and the isometric embedding `PaperLib.ProbabilityTheory.continuousToBoundedIoo01LI : C(unitInterval, ℝ) →ₗᵢ[ℝ] ℓ^∞(0, 1)` together with Polish pushforward tightness.
2. **Finite-sample empirical quantile steps and monotone equivariance**: exact step-interval identification of `(TauCeti.Probability.empiricalFiniteMeasure x).quantile` with `PaperLib.ProbabilityTheory.sortTuple` (even with ties), continuity-free monotone pushforward equivariance, and `1`-Lipschitz continuity and Borel measurability of `PaperLib.ProbabilityTheory.empiricalQuantileBounded`.
3. **Endpoint-extended quantiles and Baire-1 continuous approximation**: `PaperLib.MeasureTheory.Measure.quantileExt` extending `μ.quantile` to `(-∞, 0]` and `[1, ∞)` via the interior infimum and supremum, global bounds, monotonicity, one-sided limits, left-continuity on `(0, 1]`, almost-everywhere agreement under atomless CDF transforms, and bounded Baire-1 continuous approximation of `μ.quantile` on `ℝ`.
4. **Compact-interval densities bounded away from zero**: `PaperLib.ProbabilityTheory.HasBoundedAwayIntervalDensity` on `[a, b]` with continuous density bounded below by `c > 0`, yielding strict monotonicity and differentiability of `cdf P`, exact two-sided inversion with `quantileExt P`, Lipschitz continuity and differentiability of `P.quantile`, a mean-value identity for `quantileExt P`, equivalence between global Lipschitz regularity of `quantileExt Q ∘ cdf P` and interior Lipschitz regularity of `Q.quantile ∘ cdf P`, and uniform interval non-vacuity witnesses.

**Main declarations**

- `PaperLib.ProbabilityTheory.measurableBoundedIoo01`, `PaperLib.ProbabilityTheory.mkBoundedIoo01`, `PaperLib.ProbabilityTheory.continuousToBoundedIoo01LI`, `PaperLib.ProbabilityTheory.isTightMeasureSet_singleton_map_continuousToBoundedIoo01LI`.
- `PaperLib.ProbabilityTheory.empiricalFiniteMeasure_quantile_eq_sortTuple`, `PaperLib.ProbabilityTheory.empiricalFiniteMeasure_comp_quantile_of_monotoneOn`, `PaperLib.ProbabilityTheory.empiricalQuantileBounded`, `PaperLib.ProbabilityTheory.lipschitzWith_empiricalQuantileBounded`.
- `PaperLib.MeasureTheory.Measure.quantileExt`, `PaperLib.MeasureTheory.Measure.monotone_quantileExt`, `PaperLib.MeasureTheory.Measure.ae_quantile_cdf_eq_quantileExt_cdf`, `PaperLib.MeasureTheory.Measure.exists_continuous_bdd_tendsto_quantile`.
- `PaperLib.ProbabilityTheory.HasBoundedAwayIntervalDensity`, `PaperLib.ProbabilityTheory.quantileBounded`, `PaperLib.ProbabilityTheory.HasBoundedAwayIntervalDensity.hasDerivAt_quantile`, and the `HasBoundedAwayIntervalDensity` theorems `exists_quantileExt_sub_eq_inv_density_mul` and `lipschitzWith_quantileExt_comp_cdf_iff`, together with `PaperLib.ProbabilityTheory.hasBoundedAwayIntervalDensity_uniform_Icc` and `PaperLib.ProbabilityTheory.hasBoundedAwayIntervalDensity_uniform_zero_one`.

**Literature-linked results**

- *theorem, close match* — Establishes order-statistic representations and 1/f_min-Lipschitz continuity of the empirical quantile map on l-infinity(0, 1) together with inverse-density differentiability and bi-Lipschitz quantile-CDF properties under bounded-away interval densities. (83 declarations; Shorack & Wellner 2009; Bahadur 1966; Kiefer 1967)

**Sources**: [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Shorack & Wellner 2009](https://doi.org/10.1137/1.9780898719017), *Empirical Processes with Applications to Statistics*; [Bahadur 1966](https://doi.org/10.1214/aoms/1177699450), *A Note on Quantiles in Large Samples*; [Kiefer 1967](https://doi.org/10.1214/aoms/1177698690), *On Bahadur's Representation of Sample Quantiles*


### Functional Central Limit Theorem for the Empirical Quantile Process

`PaperLib.Probability.Quantile.QuantileProcess.Limit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Quantile/QuantileProcess/Limit.lean) · 30 public theorems · 11 definitions · 1,332 lines

This module formalizes the density-scaled Brownian bridge limit process and the functional central limit theorem in $\ell^\infty(0, 1)$ for the empirical quantile process under a continuous density bounded away from zero on a compact interval (van der Vaart and Wellner, 1996, Lemma 3.9.23):

1. **Density-scaled Brownian bridge limit process (`PaperLib.ProbabilityTheory.quantileBridgeContinuous`, `PaperLib.ProbabilityTheory.quantileBridgeLimit`)**: Under `HasBoundedAwayIntervalDensity P f a b`, pointwise multiplication by the continuous weight `u ↦ (f (quantileExt P u))⁻¹` defines a bounded linear operator `quantileBridgeContinuous P hP` on `C(unitInterval, ℝ)`, and restricting along `continuousToBoundedIoo01LI` produces the canonical limit element `quantileBridgeLimit P hP γ ∈ measurableBoundedIoo01 ⊆ ℓ^∞(0, 1)` with continuous sample paths on `(0, 1)`, tight pushforward law under `stdBrownianBridgeMeasure`, and centered Gaussian finite-dimensional distributions with covariance kernel `(min u₁ u₂ - u₁ * u₂) / (f (P.quantile u₁) * f (P.quantile u₂))` (together with `HasLaw` transfers to any standard Brownian bridge `B : Ω' → C(unitInterval, ℝ)`).
2. **Empirical quantile functional central limit theorem in $\ell^\infty(0, 1)$ (`PaperLib.ProbabilityTheory.empiricalQuantileProcess`, `PaperLib.ProbabilityTheory.tendstoInDistribution_empiricalQuantileProcess`, `PaperLib.ProbabilityTheory.tendstoInDistribution_empiricalQuantileProcess_seq`)**: Defines the normalized process `empiricalQuantileProcess P hP n x = √n • (empiricalQuantileBounded n x - quantileBounded P hP)`, establishes its continuity, Borel measurability, and membership in `measurableBoundedIoo01`, and proves convergence in distribution to `quantileBridgeLimit P hP` under `stdBrownianBridgeMeasure` for both triangular arrays and single i.i.d. sequences via the Skorokhod empirical process FCLT, a closed-set Portmanteau almost-sure limit-locus transfer for the uniform empirical quantile process, and a globally $C^1$-extended mean-value application of the Extended Continuous Mapping Theorem.

**Main declarations**

- `PaperLib.ProbabilityTheory.quantileBridgeContinuous`, `PaperLib.ProbabilityTheory.quantileBridgeLimit`, `PaperLib.ProbabilityTheory.continuous_quantileBridgeLimit`, `PaperLib.ProbabilityTheory.measurable_quantileBridgeLimit`, `PaperLib.ProbabilityTheory.quantileBridgeLimit_mem_measurableBoundedIoo01`, `PaperLib.ProbabilityTheory.continuous_samplePath_quantileBridgeLimit`, `PaperLib.ProbabilityTheory.isTightMeasureSet_quantileBridgeLimit`, `PaperLib.ProbabilityTheory.isGaussianProcess_quantileBridgeLimit`, `PaperLib.ProbabilityTheory.integral_quantileBridgeLimit_eq_zero`, `PaperLib.ProbabilityTheory.covariance_quantileBridgeLimit`, `PaperLib.ProbabilityTheory.integral_mul_quantileBridgeLimit`.
- `PaperLib.ProbabilityTheory.HasLaw.hasLaw_quantileBridgeLimit`, `PaperLib.ProbabilityTheory.HasLaw.isTightMeasureSet_quantileBridgeLimit`, `PaperLib.ProbabilityTheory.HasLaw.isGaussianProcess_quantileBridgeLimit`, `PaperLib.ProbabilityTheory.HasLaw.integral_quantileBridgeLimit_eq_zero`, `PaperLib.ProbabilityTheory.HasLaw.covariance_quantileBridgeLimit`, `PaperLib.ProbabilityTheory.HasLaw.integral_mul_quantileBridgeLimit`.
- `PaperLib.ProbabilityTheory.empiricalQuantileProcess`, `PaperLib.ProbabilityTheory.continuous_empiricalQuantileProcess`, `PaperLib.ProbabilityTheory.measurable_empiricalQuantileProcess`, `PaperLib.ProbabilityTheory.empiricalQuantileProcess_mem_measurableBoundedIoo01`, `PaperLib.ProbabilityTheory.tendstoInDistribution_empiricalQuantileProcess`, `PaperLib.ProbabilityTheory.tendstoInDistribution_empiricalQuantileProcess_of_hasLaw`, `PaperLib.ProbabilityTheory.tendstoInDistribution_empiricalQuantileProcess_seq`, `PaperLib.ProbabilityTheory.tendstoInDistribution_empiricalQuantileProcess_seq_of_hasLaw`, `PaperLib.ProbabilityTheory.exists_iid_tendstoInDistribution_empiricalQuantileProcess`.

**Literature-linked results**

- *theorem, close match* — Proves tightness, centered Gaussian finite-dimensional distributions, covariance formula (min(s, t) - s t) / (f(Q(s)) f(Q(t))), and functional convergence in distribution of the empirical quantile process in l-infinity(0, 1). (30 declarations; van der Vaart & Wellner 1996; Shorack & Wellner 2009; Donsker 1952; Bahadur 1966)

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Shorack & Wellner 2009](https://doi.org/10.1137/1.9780898719017), *Empirical Processes with Applications to Statistics*; [Donsker 1952](https://doi.org/10.1214/aoms/1177729445), *Justification and Extension of Doob's Heuristic Approach to the Kolmogorov-Smirnov Theorems*; [Bahadur 1966](https://doi.org/10.1214/aoms/1177699450), *A Note on Quantiles in Large Samples*


### Smooth Quantile Selectors and Soft Quantiles of Probability Measures

`PaperLib.Probability.Quantile.SoftQuantile` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Quantile/SoftQuantile.lean) · 38 public theorems · 7 definitions · 856 lines

Flags: 4 formalization caveats

Paper-independent probability and analysis theory for smooth quantile selection rules `ψ : ℝ → ℝ` and soft `β`-quantiles `q_{β,τ}^L[ρ]` solving the smoothed cumulative distribution equation $$\int \psi\!\left(\frac{q - L(x)}{\tau}\right) d\rho(x) = \beta.$$

**Main declarations**

- **Smooth selectors and left-tail asymptotics**: `PaperLib.ProbabilityTheory.SoftSelector`, `PaperLib.ProbabilityTheory.softSelector_def`, `PaperLib.ProbabilityTheory.softSelector_iff`, `PaperLib.ProbabilityTheory.SoftSelector.continuous`, `PaperLib.ProbabilityTheory.SoftSelector.differentiable`, `PaperLib.ProbabilityTheory.SoftSelector.continuous_deriv`, `PaperLib.ProbabilityTheory.HasLeftExpTail`, `PaperLib.ProbabilityTheory.hasLeftExpTail_def`, `PaperLib.ProbabilityTheory.hasLeftExpTail_iff`, `PaperLib.ProbabilityTheory.softSelectorInv`, `PaperLib.ProbabilityTheory.softSelectorInv_def`, `PaperLib.ProbabilityTheory.existsUnique_softSelector_eq`, `PaperLib.ProbabilityTheory.softSelector_softSelectorInv`, `PaperLib.ProbabilityTheory.softSelectorInv_apply`, `PaperLib.ProbabilityTheory.softSelectorInv_le_iff`, `PaperLib.ProbabilityTheory.le_softSelectorInv_iff`.
- **Soft quantile cumulative function and quantile functional**: `PaperLib.ProbabilityTheory.softQuantileCDF`, `PaperLib.ProbabilityTheory.softQuantileCDF_def`, `PaperLib.ProbabilityTheory.softQuantileGap`, `PaperLib.ProbabilityTheory.softQuantileGap_def`, `PaperLib.ProbabilityTheory.softQuantile`, `PaperLib.ProbabilityTheory.softQuantile_def`, `PaperLib.ProbabilityTheory.softQuantileCDF_strictMono`, `PaperLib.ProbabilityTheory.continuous_softQuantileCDF`, `PaperLib.ProbabilityTheory.tendsto_softQuantileCDF_atTop`, `PaperLib.ProbabilityTheory.tendsto_softQuantileCDF_atBot`, `PaperLib.ProbabilityTheory.existsUnique_softQuantileCDF_eq`, `PaperLib.ProbabilityTheory.softQuantileCDF_softQuantile`, `PaperLib.ProbabilityTheory.softQuantileGap_eq_zero`, `PaperLib.ProbabilityTheory.softQuantile_eq_iff`, `PaperLib.ProbabilityTheory.hasDerivAt_softQuantileCDF`, `PaperLib.ProbabilityTheory.hasDerivAt_softQuantileGap`.
- **Localization, strong monotonicity, and inverse stability**: `PaperLib.ProbabilityTheory.le_softQuantile_of_le`, `PaperLib.ProbabilityTheory.softQuantile_le_of_le`, `PaperLib.ProbabilityTheory.softQuantile_dirac`, `PaperLib.ProbabilityTheory.softQuantileSlope`, `PaperLib.ProbabilityTheory.softQuantileSlope_def`, `PaperLib.ProbabilityTheory.softQuantileSlope_pos`, `PaperLib.ProbabilityTheory.softQuantileGap_strong_mono`, `PaperLib.ProbabilityTheory.abs_softQuantile_sub_le`, `PaperLib.ProbabilityTheory.abs_softQuantile_empiricalMeasureOfFintype_sub_le`.
- **Concrete witnesses**: `PaperLib.ProbabilityTheory.softSelector_sigmoid`, `PaperLib.ProbabilityTheory.hasLeftExpTail_sigmoid`, `PaperLib.ProbabilityTheory.softSelectorInv_sigmoid_half`, `PaperLib.ProbabilityTheory.softSelectorInv_sigmoid_eq`.

**Literature-linked results**

- *theorem, close match* — Establishes existence, uniqueness, monotonicity, Leibniz differentiability, strong monotonicity, and Lipschitz stability under empirical-measure perturbations for smoothed quantile functionals, with logistic-sigmoid witnesses. (38 declarations; Horowitz 1998; Fernandes, Guerre & Horta 2019)

**Sources**: [Koenker 2005](https://doi.org/10.1017/cbo9780511754098), *Quantile Regression*; [Horowitz 1998](https://doi.org/10.2307/2999619), *Bootstrap Methods for Median Regression Models*; [Fernandes, Guerre & Horta 2019](https://doi.org/10.1080/07350015.2019.1660177), *Smoothing Quantile Regressions*


### Stable Characteristic Exponents, Lévy Tails, and Quantile-Coupling Wasserstein Bridges

`PaperLib.Probability.Quantile.StableLevyQuantileInterop.StableWassersteinBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Quantile/StableLevyQuantileInterop/StableWassersteinBridge.lean) · 37 public theorems · 0 definitions · 1,305 lines

This module establishes an interoperable bridge between four layers of one-dimensional $\alpha$-stable distribution theory under standard Lean axioms:

1. **Characteristic-exponent additivity and $S_1$-location stability**: exact scaling additivity of `TauCeti.Probability.stableCharacteristicExponent` in symmetric, general skewed ($\alpha \neq 1$), $\alpha = 1$, $n$-fold i.i.d., Gaussian ($\alpha = 2$), and Cauchy ($\alpha = 1, \beta = 0$) regimes, together with characteristic-function factorization for convolutions of `TauCeti.Probability.stableMeasure`.
2. **Lévy measure Pareto tails and scale homogeneity**: exact power-law tail formulas for `TauCeti.Probability.stableLevyMeasure` expressed via `TauCeti.Probability.stableTailConstant`, one-sided and two-sided real-valued tail identities, density and tail scale homogeneity, monotonicity, and boundary asymptotics as $r \to \infty$ and $r \to 0^+$.
3. **Truncated Lévy–Khintchine moments and compensated integrals**: exact integrability and closed-form evaluation of $\int \min(1, x^2)\,d\nu_{\alpha,\beta}$, general cutoffs $\min(r^q, |x|^q)$ for $\alpha < q$, ball second moments, `lintegral` finiteness, and the bridge to compensated Lévy–Khintchine integrability and vanishing small-jump variance.
4. **Affine quantiles, Wasserstein distances, stable sums, and tail transfer**: exact affine scaling of `MeasureTheory.Measure.quantile` for `stableMeasure`, closed-form Wasserstein-$p$ identities at equal location or equal scale, general triangle bounds, quantile-coupling Wasserstein formulas for convolutions of stable laws (including the symmetric closed form and finite-$W_\alpha$ Lévy tail transfer), and concrete non-vacuity witnesses at $\alpha = 3/2, p = 1$ and the Gaussian boundary $\alpha = 2, p = 2$.

**Public declarations** (extracted from source; the module docstring lists none)

`stableExponent_scaling_additivity`, `stableExponent_add_location_additivity_of_ne_one`, `stableExponent_add_location_additivity_one`, `stableS1Location_add_iff_of_ne_one`, `stableExponent_nsmul_scaling`, `charFun_stableMeasure_conv_eq`, `stableExponent_two_scaling_additivity`, `stableExponent_one_zero_scaling_additivity`, `stableLevyMeasure_tail_rpow`, `stableLevyMeasure_tail_toReal`, `stableLevyMeasure_Ioi_toReal`, `stableLevyMeasure_Iio_toReal`, `stableLevyDensity_scale_homog`, `stableLevyMeasure_tail_scale_homog`, `stableLevyMeasure_tail_antitoneOn`, `tendsto_stableLevyMeasure_tail_atTop`, `tendsto_stableLevyMeasure_tail_nhdsGT_zero`, `tendsto_stableLevyMeasure_tail_ennreal_nhdsGT_zero`, `stableLevyMeasure_ball_sq_eq`, `stableLevyMeasure_truncMoment_rpow_cutoff`, `stableLevyMeasure_truncMoment_rpow`, `stableLevyMeasure_truncSecondMoment_cutoff`, `stableLevyMeasure_truncSecondMoment`, `stableLevyMeasure_lintegral_truncSecondMoment_lt_top`, `stableLevyMeasure_compensatedIntegral_smallJump`, `quantile_stableMeasure_eq_affine`, `wassersteinEDist_stableMeasure_same_loc`, `wassersteinEDist_stableMeasure_two_same_loc`, `wassersteinEDist_stableMeasure_same_scale`, `wassersteinEDist_stableMeasure_le`, `stableSum_quantileCoupling_wasserstein`, `stableSum_quantileCoupling_wasserstein_symm`, `stableSum_quantileCoupling_Iic_prod_Iic`, `integrable_abs_rpow_of_wassersteinEDist_stableSum_lt_top`, `tendsto_rpow_mul_tail_eq_levy_of_wassersteinEDist_stableMeasure_lt_top`, `stableSum_wasserstein_witness_three_halves`, `stableSum_wasserstein_witness_gaussian`

**Literature-linked results**

- *theorem, close match* — Proves convolution additivity and S1 location-shift rules for alpha-stable characteristic exponents together with scaling homogeneity, truncated r-th and second moments, and compensated small-jump integrals of stable Levy measures. (25 declarations; Rajput & Rosiński 1989)
- *theorem, close match* — Derives affine quantile representations, explicit 1-dimensional Wasserstein-p distances, comonotonic quantile-coupling optimality for stable laws, and Pareto tail recovery under finite Wasserstein-p distance. (12 declarations; Vallender 1974; Villani 2003; Rajput & Rosiński 1989)

**Sources**: [Samorodnitsky & Taqqu 2017](https://doi.org/10.1201/9780203738818), *Stable Non-Gaussian Random Processes*; [Rajput & Rosiński 1989](https://doi.org/10.1007/bf00339998), *Spectral representations of infinitely divisible processes*; [Vallender 1974](https://doi.org/10.1137/1118101), *Calculation of the Wasserstein Distance Between Probability Distributions on the Line*; [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*


### One-Dimensional Wasserstein Quantile Formula and Fréchet–Hoeffding Couplings

`PaperLib.Probability.Quantile.WassersteinFrechetKusuoka.WassersteinFrechetCoupling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Quantile/WassersteinFrechetKusuoka/WassersteinFrechetCoupling.lean) · 23 public theorems · 2 definitions · 742 lines

This module develops one-dimensional optimal transport, quantile and antithetic couplings, and Fréchet–Hoeffding extremal bounds on canonical `Mathlib` and `TauCeti` carriers under standard Lean axioms:

1. **Dall'Aglio–Vallender exact 1D Wasserstein quantile formula** (`wassersteinLp_oneDim_eq_quantileLp`, `wassersteinOne_eq_integral_abs_cdf_sub`): for probability measures `μ, ν` on `ℝ` and `1 ≤ p < ∞`, the `Lᵖ`-Wasserstein distance equals the `Lᵖ(0, 1)` norm of `μ.quantile - ν.quantile`, is attained by `μ.quantileCoupling ν`, embeds `WassersteinSpace` isometrically into `Lp ℝ p (volume.restrict (Ioo 0 1))`, and reduces for `p = 1` to the `L¹` distance between cumulative distribution functions.
2. **Fréchet–Hoeffding bounds and Lorentz–Hardy–Littlewood supermodular maximization** (`comonotonicCoupling_frechetHoeffding_upper`): exact lower and upper joint-distribution and upper-tail bounds for arbitrary couplings attained by the antithetic quantile pushforward and `Measure.quantileCoupling`, together with nonnegative layer-cake, `L²` product, pushforward, and `Lᵖ` convex-difference extremality.
3. **Concrete positive and negative Rademacher witness**: strict separation of antithetic, independent, and quantile couplings together with comonotonicity and non-comonotonicity on the symmetric Rademacher distribution.

**Public declarations** (extracted from source; the module docstring lists none)

`wassersteinEDist_toReal_rpow_eq_integral_quantile_sub`, `wassersteinOne_eq_integral_abs_cdf_sub`, `wassersteinLp_oneDim_eq_quantileLp`, `antitheticCoupling`, `antitheticCoupling_def`, `antitheticCoupling_apply`, `isCoupling_antitheticCoupling`, `AreComonotonicPair`, `areComonotonicPair_def`, `areComonotonicPair_iff`, `areComonotonicPair_self`, `AreComonotonicPair.symm`, `AreComonotonicPair.measure_sdiff_eq_zero_or`, `AreComonotonicPair.quantile_map_add`, `frechetHoeffding_Iic_bounds`, `frechetHoeffding_Ioi_bounds`, `quantileCoupling_real_Iic`, `quantileCoupling_real_Ioi`, `antitheticCoupling_real_Iic`, `antitheticCoupling_real_Ioi`, `lintegral_mul_ofReal_antithetic_le_le_quantile`, `integral_abs_sub_rpow_quantileCoupling_le`, `integral_mul_antithetic_le_le_quantile`, `integral_comp_mul_le_quantile`, `comonotonicCoupling_frechetHoeffding_upper`

**Literature-linked results**

- *theorem, close match* — Proves Vallender quantile-Lp and CDF-L1 identities for 1D Wasserstein distances, quantile additivity of comonotonic sums, achievement of upper and lower Frechet-Hoeffding bounds by comonotonic and antithetic couplings, and Lorentz-Tchen rearrangement inequalities. (23 declarations; Vallender 1974; Whitt 1976; Tchen 1980)

**Sources**: [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Whitt 1976](https://doi.org/10.1214/aos/1176343660), *Bivariate Distributions with Given Marginals*; [Tchen 1980](https://doi.org/10.1214/aop/1176994668), *Inequalities for Distributions with Given Marginals*; [Vallender 1974](https://doi.org/10.1137/1118101), *Calculation of the Wasserstein Distance Between Probability Distributions on the Line*


### Kusuoka–Acerbi Spectral Risk Measures, Coherence, and Concrete Wasserstein Witnesses

`PaperLib.Probability.Quantile.WassersteinFrechetKusuoka.WassersteinQuantileKusuoka` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Quantile/WassersteinFrechetKusuoka/WassersteinQuantileKusuoka.lean) · 29 public theorems · 7 definitions · 1,266 lines

Flags: 2 formalization caveats

This module builds on `WassersteinFrechetCoupling` to develop spectral risk measures, Rockafellar–Uryasev variational representations, the Kusuoka–Acerbi coherence characterization, and concrete Wasserstein, Rademacher, and spectral witnesses on canonical `Mathlib` and `TauCeti` carriers under standard Lean axioms:

1. **Kusuoka–Acerbi spectral risk measures and coherence characterization** (`spectralRiskMeasure_kusuoka_coherent`): Rockafellar–Uryasev variational representation and coherence of `expectedShortfall`, finite Kusuoka CVaR-mixture representation of step spectra, sufficiency of `IsRiskSpectrum` for coherence and comonotonic additivity on `Lp ℝ ⊤ P` over any probability space, the gain-convention bridge, and Acerbi's converse characterization on `(Ioo 0 1, volume)`.
2. **Concrete positive and negative witnesses**: exact `W₂` distance between uniform laws (`wassersteinTwo_uniformMeasure_zero_one_one_three`), strict separation `-1 < 0 < 1` of antithetic, independent, and comonotonic couplings on Rademacher laws (`rademacher_coupling_strict_separation`), coherent CVaR and Gini spectra, and a non-monotone spectrum violating subadditivity (`nonmonotone_spectrum_fails_subadditivity`).

**Public declarations** (extracted from source; the module docstring lists none)

`IsRiskSpectrum`, `isRiskSpectrum_def`, `isRiskSpectrum_iff`, `IsRiskSpectrum.integrableOn`, `spectralRiskMeasure`, `spectralRiskMeasure_def`, `spectralRiskMeasure_apply`, `expectedShortfall`, `expectedShortfall_def`, `expectedShortfall_apply`, `cvarSpectrum`, `cvarSpectrum_def`, `cvarSpectrum_apply`, `stepSpectrum`, `stepSpectrum_def`, `stepSpectrum_apply`, `kusuokaWeight`, `kusuokaWeight_def`, `kusuokaWeight_apply`, `IsCoherentRiskMeasure`, `isCoherentRiskMeasure_def`, `isCoherentRiskMeasure_iff`, `isRiskSpectrum_cvarSpectrum`, `spectralRiskMeasure_cvarSpectrum`, `expectedShortfall_eq_rockafellarUryasev`, `expectedShortfall_subadditive`, `expectedShortfall_isCoherentRiskMeasure`, `spectralRiskMeasure_stepSpectrum_eq_sum_expectedShortfall`, `spectralRiskMeasure_comonotonic_additive`, `spectralRiskMeasure_isCoherentRiskMeasure`, `spectralRiskMeasure_gain_convention`, `spectralRiskMeasure_acerbi_converse`, `spectralRiskMeasure_kusuoka_coherent`, `wassersteinTwo_uniformMeasure_zero_one_one_three`, `rademacher_coupling_strict_separation`, `nonmonotone_spectrum_fails_subadditivity`

**Literature-linked results**

- *theorem, close match* — Proves the Rockafellar-Uryasev variational formula and coherence of expected shortfall, comonotonic additivity and subadditivity of monotone spectral risk measures, necessity of spectrum monotonicity, Kusuoka step-spectrum decomposition, and 1D Wasserstein-2 coupling examples. (29 declarations; Delbaen 2000; Andersson, Mausser, Rosen & Uryasev 2001; Riedel 2004; Vallender 1974)

**Sources**: [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Delbaen 2000](https://doi.org/10.1007/bf02809088), *Coherent risk measures*; [Andersson, Mausser, Rosen & Uryasev 2001](https://doi.org/10.1007/pl00011399), *Credit risk optimization with Conditional Value-at-Risk criterion*; [Riedel 2004](https://doi.org/10.1016/j.spa.2004.03.004), *Dynamic coherent risk measures*; [Vallender 1974](https://doi.org/10.1137/1118101), *Calculation of the Wasserstein Distance Between Probability Distributions on the Line*


