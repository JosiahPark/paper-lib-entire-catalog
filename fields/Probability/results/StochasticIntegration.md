# Stochastic Integration

Area `PaperLib.Probability.StochasticIntegration` of DeepMind's PaperLib: 21 modules, 423 public theorems, 59 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BifractionalKernel/Basic` | 24 | Second-Derivative Covariance Kernel for Bifractional Brownian Motion: $L^2$ Domination and FTC |
| `BifractionalKernel/SingularPositivity` | 4 | Positivity of the Pure Singular Fractional Quadratic Form |
| `BifractionalWiener` | 25 | Deterministic Wiener Integral with Respect to Bifractional Brownian Motion |
| `Elementary` | 34 | Elementary Predictable Integrals, Stopping Commutation, and Continuous-Horizon Isometry |
| `EuclideanIntegral` | 54 | Coordinatewise Euclidean Brownian and Compensated Poisson Stochastic Integrals |
| `PoissonIntegral/L2Isometry` | 16 | Elementary Compensated Poisson Integrals and $L^2$ Itô Isometry |
| `PoissonIntegral/Measure` | 42 | Filtered Poisson Random Measures and Predictable $L^2$ Energy Space |
| `PoissonIntegral/Process` | 21 | Continuous-Time Compensated Poisson Stochastic Integral and Predictable Versions |
| `QuadraticVariation/Basic` | 39 | Discrete Quadratic Covariation, Drift Invariance, and Independent Orthogonality |
| `QuadraticVariation/Follmer` | 9 | Föllmer's Pathwise $C^2$ Itô Formula and Quadratic-Variation Witnesses |
| `VolterraMeasurable` | 8 | Predictable Versions of Progressive Processes and Parametric Volterra Integrals |
| `VolterraStochasticIntegral` | 14 | Progressive Versions of Parametric Brownian and Poisson Volterra Integrals |
| `VolterraWiener/Defs` | 15 | Deterministic $L^2(P)$ Wiener Volterra Convolution and Gaussian Laws |
| `VolterraWiener/Holder` | 15 | Kolmogorov Regularity and Hölder Modifications of Volterra Wiener Processes |
| `VolterraWiener/Process` | 14 | Canonical $C^1$ Integration-by-Parts Process and Progressive $L^2$ Volterra Processes |
| `VolterraWiener/Supremum` | 2 | Dyadic Supremum $L^1$ Bound for Continuous Kolmogorov Processes |
| `WienerIntegral/Basic` | 17 | The Paley–Wiener–Zygmund Deterministic $L^2$ Integral and Gaussian Isometry |
| `WienerIntegral/ExponentialStability` | 18 | Exponential Doléans–Dade Moments, Stability, and Orthogonal Conditional Projection |
| `WienerIntegral/IntegrationByParts` | 5 | Mean-Square $C^1$ Integration by Parts and Ornstein–Uhlenbeck Variance |
| `WienerIntegral/SineBasis` | 19 | Fourier Sine Hilbert Basis of $L^2(\mathrm{timeMeasure}\ T)$ and Independent Wiener Modes |
| `WienerIntegral/TwoSided` | 28 | The Two-Sided Paley–Wiener–Zygmund Deterministic $L^2(\mathbb{R})$ Wiener Integral |

### Second-Derivative Covariance Kernel for Bifractional Brownian Motion: $L^2$ Domination and FTC

`PaperLib.Probability.StochasticIntegration.BifractionalKernel.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticIntegration/BifractionalKernel/Basic.lean) · 24 public theorems · 6 definitions · 1,170 lines

Flags: 2 formalization caveats

For Hurst parameter `H ∈ (0, 1)` and bifractional index `K ∈ (0, 1]` satisfying `1 / 2 < H * K`, the covariance function of bifractional Brownian motion $$R^{H, K}(s, t) = 2^{-K} \bigl((s^{2 H} + t^{2 H})^K - |t - s|^{2 H K}\bigr)$$ admits the exact mixed-partial integral representation $$R^{H, K}(s, t) = \int_0^s \int_0^t \mathcal{K}_{H, K}(u, v)\,du\,dv$$ against the second-derivative kernel $$\mathcal{K}_{H, K}(u, v) = \alpha_{H, K} (u^{2 H} + v^{2 H})^{K - 2} (u v)^{2 H - 1} + \beta_{H, K} |u - v|^{2 H K - 2}$$ off the axes and diagonal (`0 < u`, `0 < v`, `u ≠ v`), where $\alpha_{H, K} = 2^{-K + 2} H^2 K (K - 1)$ and $\beta_{H, K} = 2^{-K + 1} H K (2 H K - 1)$.

**Main declarations**

- `ProbabilityTheory.bifbmKernelAlpha`, `ProbabilityTheory.bifbmKernelBeta`, `ProbabilityTheory.bifbmSecondDerivKernel`, `ProbabilityTheory.bifbmSecondDerivKernel_symm`, `ProbabilityTheory.bifbmSecondDerivKernel_mul`, `ProbabilityTheory.measurable_bifbmSecondDerivKernel`.
- `ProbabilityTheory.integrableOn_rpow_sub_abs`, `ProbabilityTheory.intervalIntegral_abs_sub_rpow_le`, `ProbabilityTheory.bifbmKernelNormBound`, `ProbabilityTheory.integrable_mul_bifbmSecondDerivKernel`, `ProbabilityTheory.abs_integral_Ioc_prod_mul_bifbmSecondDerivKernel_le`.
- `ProbabilityTheory.integral_Ioc_prod_bifbmSecondDerivKernel`.

**Literature-linked results**

- *theorem, close match* — Sign properties, integrability, L² bilinear domination, and mixed-partial fundamental-theorem-of-calculus covariance representation for bifractional Brownian motion. (24 declarations; Houdré & Villa 2003; Russo & Tudor 2006; Kruk, Russo & Tudor 2007)

**Sources**: [Nualart 2006](https://doi.org/10.1007/3-540-28329-3), *The Malliavin Calculus and Related Topics*; [Nourdin & Peccati 2012](https://doi.org/10.1017/cbo9781139084659), *Normal Approximations with Malliavin Calculus*; [Houdré & Villa 2003](https://doi.org/10.1090/conm/336/06034), *An example of infinite dimensional quasi-helix*; [Russo & Tudor 2006](https://doi.org/10.1016/j.spa.2005.11.013), *On bifractional Brownian motion*; [Kruk, Russo & Tudor 2007](https://doi.org/10.1016/j.jfa.2007.03.031), *Wiener integrals, Malliavin calculus and covariance measure structure*


### Positivity of the Pure Singular Fractional Quadratic Form

`PaperLib.Probability.StochasticIntegration.BifractionalKernel.SingularPositivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticIntegration/BifractionalKernel/SingularPositivity.lean) · 4 public theorems · 0 definitions · 568 lines

For `1 / 2 < α < 1`, this module establishes global `ℝ × ℝ` integrability and strict positive definiteness of the singular Riesz-type quadratic form $$\iint_{\mathbb{R}^2} G(u) G(v) |u - v|^{2 \alpha - 2}\,du\,dv$$ for every nontrivial `G ∈ L¹(ℝ) ∩ L²(ℝ)` (and compactly supported `G ∈ L²(ℝ)` with `0 < ∫ u, G u`), via Euler's Gamma representation of `|u - v| ^ (2 * α - 2)` as a Gaussian mixture and Plancherel's theorem.

**Main declarations**

- `ProbabilityTheory.integrable_prod_mul_abs_sub_rpow`
- `ProbabilityTheory.integral_prod_mul_abs_sub_rpow_nonneg`
- `ProbabilityTheory.integral_prod_mul_abs_sub_rpow_pos`
- `ProbabilityTheory.integral_prod_mul_abs_sub_rpow_pos_of_hasCompactSupport`

**Literature-linked results**

- *theorem, close match* — Global integrability and strict positive definiteness of the singular Riesz quadratic form ∬ G(u)G(v)|u - v|^{2α - 2} du dv for 1 / 2 &lt; α &lt; 1. (4 declarations; Russo & Tudor 2006; Tudor & Xiao 2007; Lei & Nualart 2009)

**Sources**: [Nualart 2006](https://doi.org/10.1007/3-540-28329-3), *The Malliavin Calculus and Related Topics*; [Samorodnitsky & Taqqu 2017](https://doi.org/10.1201/9780203738818), *Stable Non-Gaussian Random Processes*; [Russo & Tudor 2006](https://doi.org/10.1016/j.spa.2005.11.013), *On bifractional Brownian motion*; [Tudor & Xiao 2007](https://doi.org/10.3150/07-bej6110), *Sample path properties of bifractional Brownian motion*; [Lei & Nualart 2009](https://doi.org/10.1016/j.spl.2008.10.009), *A decomposition of the bifractional Brownian motion and some applications*


### Deterministic Wiener Integral with Respect to Bifractional Brownian Motion

`PaperLib.Probability.StochasticIntegration.BifractionalWiener` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticIntegration/BifractionalWiener.lean) · 25 public theorems · 5 definitions · 1,214 lines

Flags: 1 formalization caveat

For a bifractional Brownian motion `W : ℝ≥0 → Ω → ℝ` under `P` with parameters `0 < H` and `K ∈ (0, 1]` satisfying `1 / 2 < H * K`, and any finite horizon `T : ℝ≥0`, the rectangle FTC identity for `bifbmSecondDerivKernel H K` expresses the covariance of any two increments on `(0, T]` as a double integral against `bifbmSecondDerivKernel H K`. Combined with the `L²((0, T])` bilinear bound `abs_integral_Ioc_prod_mul_bifbmSecondDerivKernel_le`, this extends elementary step integrals uniquely by continuity to a bounded linear operator `IsBifractionalBrownianMotion.wienerIntegralL2 : Lp ℝ 2 (timeMeasure T) →L[ℝ] Lp ℝ 2 P` whose values are centered Gaussian random variables with explicit double-integral covariance and variance against `bifbmSecondDerivKernel H K`.

**Main declarations**

- `ProbabilityTheory.IsBifractionalBrownianMotion.toL2`, `ProbabilityTheory.IsBifractionalBrownianMotion.coeFn_toL2`, `ProbabilityTheory.IsBifractionalBrownianMotion.inner_toL2`, `ProbabilityTheory.IsBifractionalBrownianMotion.toL2_zero`: `L²(P)` evaluation classes and their inner products.
- `ProbabilityTheory.IsBifractionalBrownianMotion.wienerIntegralL2`, `ProbabilityTheory.IsBifractionalBrownianMotion.wienerIntegralL2_indicatorConstLp_Ioc`, `ProbabilityTheory.IsBifractionalBrownianMotion.wienerIntegralL2_indicatorConstLp_Ioc_of_le`, `ProbabilityTheory.IsBifractionalBrownianMotion.eq_wienerIntegralL2_of_indicatorConstLp_Ioc`, `ProbabilityTheory.IsBifractionalBrownianMotion.existsUnique_wienerIntegralL2`: bounded linear extension and characterization on interval indicators.
- `ProbabilityTheory.IsBifractionalBrownianMotion.opNorm_wienerIntegralL2_le`, `ProbabilityTheory.IsBifractionalBrownianMotion.norm_wienerIntegralL2_sq_le`, `ProbabilityTheory.IsBifractionalBrownianMotion.integral_wienerIntegralL2_eq_zero`, `ProbabilityTheory.IsBifractionalBrownianMotion.inner_wienerIntegralL2`, `ProbabilityTheory.IsBifractionalBrownianMotion.covariance_wienerIntegralL2`, `ProbabilityTheory.IsBifractionalBrownianMotion.variance_wienerIntegralL2`: exact second-order covariance and variance identities.
- `ProbabilityTheory.IsBifractionalBrownianMotion.hasLaw_wienerIntegralL2`, `ProbabilityTheory.IsBifractionalBrownianMotion.hasGaussianLaw_wienerIntegralL2`, `ProbabilityTheory.IsBifractionalBrownianMotion.wienerIntegralL2_zero`, `ProbabilityTheory.IsBifractionalBrownianMotion.wienerIntegralL2_const`, `ProbabilityTheory.IsBifractionalBrownianMotion.wienerIntegralL2_lpConst`, `ProbabilityTheory.IsBifractionalBrownianMotion.wienerIntegralL2_one`: centered Gaussian law and horizon/constant specializations.
- `ProbabilityTheory.IsBifractionalBrownianMotion.bifbmTimeRep`, `ProbabilityTheory.IsBifractionalBrownianMotion.memLp_timeMeasure_iff_memLp_Ioc`, `ProbabilityTheory.IsBifractionalBrownianMotion.memLp_bifbmTimeRep`, `ProbabilityTheory.IsBifractionalBrownianMotion.integral_sq_bifbmTimeRep_eq_norm_sq`: isometric pushforward identification between `Lp ℝ 2 (timeMeasure T)` and `L²(volume.restrict (Ioc 0 T))`.

**Literature-linked results**

- *theorem, close match* — Covariance double-integral identity, L² operator norm estimate, centered Gaussian law of Wiener integrals, and strict variance positivity. (23 declarations; Houdré & Villa 2003; Russo & Tudor 2006; Kruk, Russo & Tudor 2007; Lei & Nualart 2009)

**Sources**: [Nualart 2006](https://doi.org/10.1007/3-540-28329-3), *The Malliavin Calculus and Related Topics*; [Nourdin & Peccati 2012](https://doi.org/10.1017/cbo9781139084659), *Normal Approximations with Malliavin Calculus*; [Russo & Tudor 2006](https://doi.org/10.1016/j.spa.2005.11.013), *On bifractional Brownian motion*; [Kruk, Russo & Tudor 2007](https://doi.org/10.1016/j.jfa.2007.03.031), *Wiener integrals, Malliavin calculus and covariance measure structure*; [Houdré & Villa 2003](https://doi.org/10.1090/conm/336/06034), *An example of infinite dimensional quasi-helix*; [Lei & Nualart 2009](https://doi.org/10.1016/j.spl.2008.10.009), *A decomposition of the bifractional Brownian motion and some applications*


### Elementary Predictable Integrals, Stopping Commutation, and Continuous-Horizon Isometry

`PaperLib.Probability.StochasticIntegration.Elementary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticIntegration/Elementary.lean) · 34 public theorems · 0 definitions · 974 lines

This module develops the pathwise algebra, random-time stopping commutation, discrete-grid product formula, continuous-horizon $L^2$ Brownian isometry, cross-grid bilinear covariance, compensated-square martingale, and domain-authentic non-vacuity and anticipating obstructions for elementary predictable stochastic integrals (`TauCeti.Finance.simpleHolding` and `TauCeti.Finance.simpleGains`):

1. **Pathwise calculus and stopping**: bilinearity of `simpleHolding` and `simpleGains` in heights and integrators, order-topological pathwise continuity, exact stopping commutation `stoppedProcess (simpleGains τ n a X) σ = simpleGains τ n a (stoppedProcess X σ)`, and discrete summation by parts `mul_sub_mul_eq_simpleGains_add`.
2. **Square-energy membership and continuous-horizon Brownian isometry**: membership of `simpleHolding` in `TauCeti.BrownianIntegrable` and `MemLp · 2 ((timeMeasure t).prod P)`, representation independence `simpleGains_congr_timeMeasure_of_ae_eq`, the $L^2$ martingale property `martingale_simpleGains` (without boundedness), continuous-horizon Itô isometry, and cross-grid difference isometry and bilinear covariance across distinct partitions.
3. **Compensated-square martingale**: finite-$L^p$ moments `memLp_simpleGains_of_bdd` and `martingale_sq_simpleGains_sub` for uniformly bounded predictable step heights.
4. **Non-vacuity and anticipating obstruction**: concrete standard Brownian witness on `ℕ → C(unitInterval, ℝ)` with unit $L^2$ energy for `(0, 1]` and expectation `1 ≠ 0` for `W 1 ω * (W 1 ω - W 0 ω)`.

**Main declarations**

- `TauCeti.Finance.simpleHolding_neg`, `TauCeti.Finance.simpleHolding_sub`, `TauCeti.Finance.simpleHolding_zero`.
- `TauCeti.Finance.simpleGains_add_price`, `TauCeti.Finance.simpleGains_smul_price`, `TauCeti.Finance.simpleGains_neg_price`, `TauCeti.Finance.simpleGains_sub_price`, `TauCeti.Finance.simpleGains_zero_price`, `TauCeti.Finance.simpleGains_neg`, `TauCeti.Finance.simpleGains_sub`, `TauCeti.Finance.simpleGains_zero`.
- `TauCeti.Finance.continuous_simpleGains_elementary`, `TauCeti.Finance.stoppedProcess_simpleGains_apply`, `TauCeti.Finance.stoppedProcess_simpleGains`, `TauCeti.Finance.mul_sub_mul_eq_simpleGains_add`, `TauCeti.Finance.mul_sub_mul_eq_simpleGains_add_of_ge`.
- `TauCeti.Finance.memLp_simpleHolding`, `TauCeti.Finance.brownianIntegrable_simpleHolding`, `TauCeti.Finance.integral_sq_simpleHolding`, `TauCeti.Finance.setIntegral_sq_simpleHolding`, `TauCeti.Finance.simpleGains_congr_timeMeasure_of_ae_eq`.
- `TauCeti.Probability.IsFilteredPreBrownianReal.memLp_simpleGains`, `TauCeti.Probability.IsFilteredPreBrownianReal.martingale_simpleGains`, `TauCeti.Probability.IsFilteredPreBrownianReal.integral_simpleGains_eq_zero`, `TauCeti.Probability.IsFilteredPreBrownianReal.integral_sq_simpleGains_eq_sum`, `TauCeti.Probability.IsFilteredPreBrownianReal.integral_sq_simpleGains`, `TauCeti.Probability.IsFilteredPreBrownianReal.eLpNorm_simpleGains`, `TauCeti.Probability.IsFilteredPreBrownianReal.integral_sq_simpleGains_sub`, `TauCeti.Probability.IsFilteredPreBrownianReal.eLpNorm_simpleGains_sub`, `TauCeti.Probability.IsFilteredPreBrownianReal.integral_simpleGains_mul`.
- `TauCeti.Probability.IsFilteredPreBrownianReal.memLp_simpleGains_of_bdd`, `TauCeti.Probability.IsFilteredPreBrownianReal.memLp_four_simpleGains`, `TauCeti.Probability.IsFilteredPreBrownianReal.martingale_sq_simpleGains_sub`.
- `ProbabilityTheory.exists_nontrivial_brownian_simpleGains_and_anticipating`.

**Literature-linked results**

- *theorem, close match* — Bilinearity, stopping commutation, discrete product rule, continuous-horizon L² Brownian Itô isometry, cross-grid covariance, and anticipating obstructions for simple predictable integrals. (34 declarations; Itô 1944; Harrison & Pliska 1981; Kunita & Watanabe 1967)

**Sources**: [Protter 2005](https://doi.org/10.1007/978-3-662-10061-5), *Stochastic Integration and Differential Equations*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Itô 1944](https://doi.org/10.3792/pia/1195572786), *Stochastic integral*; [Harrison & Pliska 1981](https://doi.org/10.1016/0304-4149(81)90026-0), *Martingales and stochastic integrals in the theory of continuous trading*; [Kunita & Watanabe 1967](https://doi.org/10.1017/s0027763000012484), *On Square Integrable Martingales*


### Coordinatewise Euclidean Brownian and Compensated Poisson Stochastic Integrals

`PaperLib.Probability.StochasticIntegration.EuclideanIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticIntegration/EuclideanIntegral.lean) · 54 public theorems · 4 definitions · 906 lines

Constructs vector-valued stochastic integrals in `EuclideanSpace ℝ ι` (`[Finite ι]` / `[Fintype ι]`) driven by a scalar filtered pre-Brownian motion `W` or a filtered Poisson random measure `N` by integrating coordinatewise in `ℝ`:

1. **Coordinate characterizations on `EuclideanSpace ℝ ι`**: `MeasureTheory.stronglyMeasurable_euclideanSpace_iff` and `MeasureTheory.memLp_euclideanSpace_iff`.
2. **Euclidean Brownian Itô integral**: `ProbabilityTheory.EuclideanBrownianIntegrable` and `ProbabilityTheory.euclideanItoIntegral`, together with adaptedness, martingale property, predictability, a.s. path continuity, `L²(P)` integrability, zero mean, exact `L²` Itô norm isometry (`integral_norm_sq_euclideanItoIntegral`), linearity, congruence, horizon stopping, and the continuous-time Doob `L²` maximal inequality.
3. **Euclidean compensated Poisson stochastic integral**: `ProbabilityTheory.IsEuclideanCompensatedPoissonIntegrable` and `ProbabilityTheory.euclideanCompensatedPoissonIntegral`, together with adaptedness, martingale property, a.s. right-continuity, `L²(P)` integrability, zero mean, exact `L²` Itô norm isometry, linearity, congruence, horizon stopping, continuous-time Doob `L²` maximal inequality, and existence of a strongly predictable version agreeing `P`-a.s. at every deterministic time.
4. **Domain-authentic two-dimensional witnesses**: explicit non-scalar (`EuclideanSpace ℝ (Fin 2)`) nontrivial Brownian and compensated Poisson integral witnesses and a negative non-integrability witness.

**Main declarations**

- `MeasureTheory.stronglyMeasurable_euclideanSpace_iff`, `MeasureTheory.memLp_euclideanSpace_iff`.
- `ProbabilityTheory.EuclideanBrownianIntegrable`, `ProbabilityTheory.euclideanBrownianIntegrable_iff`, `ProbabilityTheory.euclideanBrownianIntegrable_iff_memLp`, `ProbabilityTheory.euclideanItoIntegral`, `ProbabilityTheory.martingale_euclideanItoIntegral`, `ProbabilityTheory.isStronglyPredictable_euclideanItoIntegral`, `ProbabilityTheory.ae_continuous_euclideanItoIntegral`, `ProbabilityTheory.memLp_euclideanItoIntegral`, `ProbabilityTheory.integral_euclideanItoIntegral_eq_zero`, `ProbabilityTheory.integral_norm_sq_euclideanItoIntegral`, `ProbabilityTheory.euclideanItoIntegral_add_indist`, `ProbabilityTheory.euclideanItoIntegral_const_mul_indist`, `ProbabilityTheory.euclideanItoIntegral_sub_indist`, `ProbabilityTheory.euclideanItoIntegral_congr_indist`, `ProbabilityTheory.euclideanItoIntegral_ite_le_indist`, `ProbabilityTheory.integral_sq_iSup_Icc_norm_euclideanItoIntegral_le`.
- `ProbabilityTheory.IsEuclideanCompensatedPoissonIntegrable`, `ProbabilityTheory.isEuclideanCompensatedPoissonIntegrable_iff`, `ProbabilityTheory.isEuclideanCompensatedPoissonIntegrable_iff_memLp`, `ProbabilityTheory.euclideanCompensatedPoissonIntegral`, `ProbabilityTheory.stronglyAdapted_euclideanCompensatedPoissonIntegral`, `ProbabilityTheory.martingale_euclideanCompensatedPoissonIntegral`, `ProbabilityTheory.ae_rightContinuous_euclideanCompensatedPoissonIntegral`, `ProbabilityTheory.memLp_euclideanCompensatedPoissonIntegral`, `ProbabilityTheory.integral_euclideanCompensatedPoissonIntegral_eq_zero`, `ProbabilityTheory.integral_norm_sq_euclideanCompensatedPoissonIntegral`, `ProbabilityTheory.euclideanCompensatedPoissonIntegral_add_indist`, `ProbabilityTheory.euclideanCompensatedPoissonIntegral_const_mul_indist`, `ProbabilityTheory.euclideanCompensatedPoissonIntegral_sub_indist`, `ProbabilityTheory.euclideanCompensatedPoissonIntegral_congr_indist`, `ProbabilityTheory.euclideanCompensatedPoissonIntegral_ite_le_indist`, `ProbabilityTheory.integral_sq_iSup_Icc_norm_euclideanCompensatedPoissonIntegral_le`, `ProbabilityTheory.exists_isStronglyPredictable_ae_eq_euclideanCompensatedPoissonIntegral`.
- `ProbabilityTheory.exists_nontrivial_euclideanItoIntegral_witness`, `ProbabilityTheory.exists_nontrivial_euclideanCompensatedPoissonIntegral_witness`, `ProbabilityTheory.exists_euclideanIto_not_integrable`.

**Literature-linked results**

- *theorem, close match* — Strong measurability, L² isometries, martingale properties, right-continuity, linearity, and Doob maximal bounds for Euclidean Brownian and Poisson stochastic integrals. (54 declarations; Kunita & Watanabe 1967; Kunita 2004)

**Sources**: [Protter 2005](https://doi.org/10.1007/978-3-662-10061-5), *Stochastic Integration and Differential Equations*; [Applebaum 2009](https://doi.org/10.1017/cbo9780511809781), *Lévy Processes and Stochastic Calculus*; [Itô 1944](https://doi.org/10.3792/pia/1195572786), *Stochastic integral*; [Kunita 2004](https://doi.org/10.1007/978-1-4612-2054-1_6), *Stochastic Differential Equations Based on Lévy Processes and Stochastic Flows of Diffeomorphisms*; [Kunita & Watanabe 1967](https://doi.org/10.1017/s0027763000012484), *On Square Integrable Martingales*


### Elementary Compensated Poisson Integrals and $L^2$ Itô Isometry

`PaperLib.Probability.StochasticIntegration.PoissonIntegral.L2Isometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticIntegration/PoissonIntegral/L2Isometry.lean) · 16 public theorems · 7 definitions · 1,171 lines

Constructs elementary compensated Poisson integrals on predictable space–time rectangles `((a, b] × A) × B`, establishes their martingale, right-continuity, and covariance laws, and extends the resulting $L^2$ isometry uniquely to `ProbabilityTheory.compensatedPoissonIntegralL2`:

1. **Elementary integrals** (`ProbabilityTheory.elemCompPoisson`): adaptedness, $L^2$ integrability, zero expectation, martingale property, a.s. right-continuity, and exact pairwise $L^2$ covariance.
2. **$L^2$ Itô isometry** (`ProbabilityTheory.compensatedPoissonIntegralL2`): existence, uniqueness, indicator evaluation, norm/inner-product preservation, zero mean, horizon-truncation consistency, and finite elementary $L^2$ approximation (`ProbabilityTheory.exists_elemCompPoisson_sum_approx`).

**Main declarations**

- `ProbabilityTheory.elemCompPoisson`, `ProbabilityTheory.elemCompPoisson_apply`.
- `ProbabilityTheory.stronglyAdapted_elemCompPoisson`, `ProbabilityTheory.memLp_elemCompPoisson`, `ProbabilityTheory.integral_elemCompPoisson_eq_zero`, `ProbabilityTheory.martingale_elemCompPoisson`, `ProbabilityTheory.ae_rightContinuous_elemCompPoisson`, `ProbabilityTheory.integral_mul_elemCompPoisson`.
- `ProbabilityTheory.compensatedPoissonIntegralL2`, `ProbabilityTheory.compensatedPoissonIntegralL2_indicatorConstLp`, `ProbabilityTheory.eq_compensatedPoissonIntegralL2_of_indicatorConstLp`, `ProbabilityTheory.existsUnique_compensatedPoissonIntegralL2_clm`, `ProbabilityTheory.norm_compensatedPoissonIntegralL2`, `ProbabilityTheory.inner_compensatedPoissonIntegralL2`, `ProbabilityTheory.integral_compensatedPoissonIntegralL2_eq_zero`, `ProbabilityTheory.compensatedPoissonIntegralL2_trunc_eq`, `ProbabilityTheory.exists_elemCompPoisson_sum_approx`.

**Literature-linked results**

- *theorem, close match* — Martingale property, right-continuity, orthogonal rectangle covariances, and L² Itô isometry for compensated Poisson integrals. (16 declarations; Kunita 2004; Kunita & Watanabe 1967)

**Sources**: [Applebaum 2009](https://doi.org/10.1017/cbo9780511809781), *Lévy Processes and Stochastic Calculus*; [Kingman 1992](https://doi.org/10.1093/oso/9780198536932.001.0001), *Poisson Processes*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Kunita 2004](https://doi.org/10.1007/978-1-4612-2054-1_6), *Stochastic Differential Equations Based on Lévy Processes and Stochastic Flows of Diffeomorphisms*; [Dalang 1999](https://doi.org/10.1214/ejp.v4-43), *Extending the Martingale Measure Stochastic Integral With Applications to Spatially Homogeneous S.P.D.E.'s*; [Kunita & Watanabe 1967](https://doi.org/10.1017/s0027763000012484), *On Square Integrable Martingales*


### Filtered Poisson Random Measures and Predictable $L^2$ Energy Space

`PaperLib.Probability.StochasticIntegration.PoissonIntegral.Measure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticIntegration/PoissonIntegral/Measure.lean) · 42 public theorems · 5 definitions · 606 lines

Defines filtered Poisson random measures on space–time `ℝ≥0 × Z`, constructs the canonical product witness on `Measure (ℝ≥0 × Z)` under `(nnvolume.prod ν).poissonLaw`, introduces the predictable $L^2$ energy measure `compensatedPoissonMeasure`, and establishes `L²` density of elementary predictable rectangle indicators:

1. **Filtered Poisson random measures** (`ProbabilityTheory.IsFilteredPoissonRandomMeasure`, `ProbabilityTheory.poissonProductFiltration`, `ProbabilityTheory.isFilteredPoissonRandomMeasure_poissonLaw`).
2. **Predictable $L^2$ energy measure and integrability** (`ProbabilityTheory.compensatedPoissonMeasure`, `ProbabilityTheory.IsCompensatedPoissonIntegrable`, closure and congruence API).
3. **Predictable rectangle density in $L^2$** (`ProbabilityTheory.topologicalClosure_span_indicatorConstLp_compensatedPoissonMeasure_eq_top`).

**Main declarations**

- `ProbabilityTheory.IsFilteredPoissonRandomMeasure`, `ProbabilityTheory.isFilteredPoissonRandomMeasure_iff`, `ProbabilityTheory.poissonProductFiltration`, `ProbabilityTheory.sigmaFinite_nnvolume_prod`, `ProbabilityTheory.isFilteredPoissonRandomMeasure_poissonLaw`.
- `ProbabilityTheory.compensatedPoissonMeasure`, `ProbabilityTheory.compensatedPoissonMeasure_apply`, `ProbabilityTheory.compensatedPoissonMeasure_Ioc_prod_prod`, `ProbabilityTheory.compensatedPoissonMeasure_singleton_zero_prod`, `ProbabilityTheory.compensatedPoissonMeasure_restrict`, `ProbabilityTheory.integral_compensatedPoissonMeasure`, `ProbabilityTheory.eLpNorm_compensatedPoissonMeasure`, `ProbabilityTheory.memLp_compensatedPoissonMeasure_iff`.
- `ProbabilityTheory.IsCompensatedPoissonIntegrable`, `ProbabilityTheory.isCompensatedPoissonIntegrable_iff`, `ProbabilityTheory.isCompensatedPoissonIntegrable_zero`, `ProbabilityTheory.isCompensatedPoissonIntegrable_indicator_rect`, `ProbabilityTheory.topologicalClosure_span_indicatorConstLp_compensatedPoissonMeasure_eq_top`.

**Literature-linked results**

- *theorem, close match* — Independent increments of filtered Poisson random measures, canonical product Poisson-law witness, and L² density of predictable rectangle indicators. (42 declarations; Kunita 2004; Dalang 1999)

**Sources**: [Kingman 1992](https://doi.org/10.1093/oso/9780198536932.001.0001), *Poisson Processes*; [Applebaum 2009](https://doi.org/10.1017/cbo9780511809781), *Lévy Processes and Stochastic Calculus*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Kunita 2004](https://doi.org/10.1007/978-1-4612-2054-1_6), *Stochastic Differential Equations Based on Lévy Processes and Stochastic Flows of Diffeomorphisms*; [Dalang 1999](https://doi.org/10.1214/ejp.v4-43), *Extending the Martingale Measure Stochastic Integral With Applications to Spatially Homogeneous S.P.D.E.'s*


### Continuous-Time Compensated Poisson Stochastic Integral and Predictable Versions

`PaperLib.Probability.StochasticIntegration.PoissonIntegral.Process` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticIntegration/PoissonIntegral/Process.lean) · 21 public theorems · 3 definitions · 1,064 lines

Flags: 1 formalization caveat

Constructs the continuous-time càdlàg `L²` martingale stochastic integral `ProbabilityTheory.compensatedPoissonIntegral ℱ N ν P H` for any filtered Poisson random measure and any `H` in `IsCompensatedPoissonIntegrable ℱ ν P`:

1. **Continuous-time integral**: adaptedness, martingale property, a.s. right-continuity, `L²` identification with `compensatedPoissonIntegralL2`, Itô isometry, covariance, orthogonal increment isometry, linearity, congruence, time-cutoff localization, and continuous-time Doob $L^2$ maximal inequality.
2. **Predictable version**: `exists_isStronglyPredictable_ae_eq_compensatedPoissonIntegral` constructs a strongly predictable indistinguishable/pointwise-a.e. version via monotone left-limit approximations of elementary compensated Poisson integrals.
3. **Witnesses**: nontrivial unit-variance integral witness and non-integrability witness.

**Main declarations**

- `ProbabilityTheory.indist_iff_forall_ae_eq_of_ae_rightContinuous`.
- `ProbabilityTheory.compensatedPoissonIntegral`, `ProbabilityTheory.stronglyAdapted_compensatedPoissonIntegral`, `ProbabilityTheory.martingale_compensatedPoissonIntegral`, `ProbabilityTheory.ae_rightContinuous_compensatedPoissonIntegral`, `ProbabilityTheory.memLp_compensatedPoissonIntegral`, `ProbabilityTheory.ae_eq_compensatedPoissonIntegralL2`, `ProbabilityTheory.compensatedPoissonIntegral_zero_ae_eq`, `ProbabilityTheory.integral_compensatedPoissonIntegral_eq_zero`, `ProbabilityTheory.eLpNorm_compensatedPoissonIntegral_eq`, `ProbabilityTheory.integral_sq_compensatedPoissonIntegral`, `ProbabilityTheory.integral_mul_compensatedPoissonIntegral`, `ProbabilityTheory.integral_sq_compensatedPoissonIntegral_sub`, `ProbabilityTheory.compensatedPoissonIntegral_add_indist`, `ProbabilityTheory.compensatedPoissonIntegral_const_mul_indist`, `ProbabilityTheory.compensatedPoissonIntegral_sub_indist`, `ProbabilityTheory.compensatedPoissonIntegral_congr_indist`, `ProbabilityTheory.compensatedPoissonIntegral_indicator_Iic_indist`, `ProbabilityTheory.integral_sq_iSup_Icc_compensatedPoissonIntegral_le`, `ProbabilityTheory.exists_isStronglyPredictable_ae_eq_compensatedPoissonIntegral`.
- `ProbabilityTheory.exists_nontrivial_compensatedPoissonIntegral_witness`, `ProbabilityTheory.exists_filteredPoisson_not_isCompensatedPoissonIntegrable`.

**Literature-linked results**

- *theorem, close match* — Adaptedness, martingale property, right-continuity, L² isometry, localization, and Doob maximal bounds for continuous-time compensated Poisson integrals. (21 declarations; Kunita 2004; Kunita & Watanabe 1967)

**Sources**: [Applebaum 2009](https://doi.org/10.1017/cbo9780511809781), *Lévy Processes and Stochastic Calculus*; [Protter 2005](https://doi.org/10.1007/978-3-662-10061-5), *Stochastic Integration and Differential Equations*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Kunita 2004](https://doi.org/10.1007/978-1-4612-2054-1_6), *Stochastic Differential Equations Based on Lévy Processes and Stochastic Flows of Diffeomorphisms*; [Kunita & Watanabe 1967](https://doi.org/10.1017/s0027763000012484), *On Square Integrable Martingales*


### Discrete Quadratic Covariation, Drift Invariance, and Independent Orthogonality

`PaperLib.Probability.StochasticIntegration.QuadraticVariation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticIntegration/QuadraticVariation/Basic.lean) · 39 public theorems · 1 definitions · 738 lines

Discrete quadratic covariation along deterministic finite partitions, the Kunita–Watanabe inequality, bounded-variation drift invariance for continuous trajectories and Brownian semimartingales, and orthogonality of independent pre-Brownian motions:

1. **Discrete quadratic covariation (`TauCeti.Probability.quadraticCovariationSum`)**: symmetry, bilinearity, diagonal specialization to `TauCeti.Probability.quadraticSum`, polarization and parallelogram identities, pathwise Cauchy–Schwarz (Kunita–Watanabe) bounds, and limiting Kunita–Watanabe inequalities along pointwise and `TendstoInMeasure` limits.
2. **Bounded-variation drift invariance (`ProbabilityTheory.tendsto_sum_mul_sub_of_continuousOn_boundedVariationOn`, `ProbabilityTheory.IsBrownianReal.tendstoInMeasure_quadraticSum_add`)**: vanishing covariation between continuous paths and bounded-variation paths on `[a, b]` along vanishing-mesh grids, vanishing quadratic variation of continuous bounded-variation paths, pathwise quadratic-variation invariance under continuous bounded-variation perturbations, and convergence in probability of `quadraticSum (B + A)` to `(b : ℝ) - a` for a Brownian motion `B` perturbed by an almost-surely continuous bounded-variation drift `A`.
3. **Orthogonality of independent pre-Brownian motions (`ProbabilityTheory.IsPreBrownianReal.integral_sq_quadraticCovariationSum`)**: square integrability, zero expectation, exact second moment `∑ i, (t (i + 1) - t i) ^ 2`, mesh bound, and convergence to `0` in mean square and in probability along vanishing-mesh partitions.

**Main declarations**

- `TauCeti.Probability.quadraticCovariationSum`, `TauCeti.Probability.quadraticCovariationSum_def`, `TauCeti.Probability.quadraticCovariationSum_apply`, `TauCeti.Probability.quadraticCovariationSum_self`, `TauCeti.Probability.quadraticCovariationSum_zero`, `TauCeti.Probability.quadraticCovariationSum_comm`, `TauCeti.Probability.quadraticCovariationSum_add_left`, `TauCeti.Probability.quadraticCovariationSum_add_right`, `TauCeti.Probability.quadraticCovariationSum_smul_left`, `TauCeti.Probability.quadraticCovariationSum_smul_right`, `TauCeti.Probability.quadraticCovariationSum_neg_left`, `TauCeti.Probability.quadraticCovariationSum_neg_right`, `TauCeti.Probability.quadraticCovariationSum_sub_left`, `TauCeti.Probability.quadraticCovariationSum_sub_right`, `TauCeti.Probability.quadraticCovariationSum_const_left`, `TauCeti.Probability.quadraticCovariationSum_const_right`.
- `TauCeti.Probability.quadraticSum_add`, `TauCeti.Probability.quadraticSum_sub`, `TauCeti.Probability.four_mul_quadraticCovariationSum`, `TauCeti.Probability.sq_quadraticCovariationSum_le`, `TauCeti.Probability.abs_quadraticCovariationSum_le`, `TauCeti.Probability.sq_le_mul_of_tendsto_quadraticCovariationSum`, `TauCeti.Probability.abs_le_sqrt_mul_sqrt_of_tendsto_quadraticCovariationSum`, `TauCeti.Probability.ae_sq_le_mul_of_tendstoInMeasure_quadraticCovariationSum`, `TauCeti.Probability.ae_abs_le_sqrt_mul_sqrt_of_tendstoInMeasure_quadraticCovariationSum`, `TauCeti.Probability.exists_nontrivial_quadraticCovariationSum_witness`.
- `ProbabilityTheory.tendsto_sum_mul_sub_of_continuousOn_boundedVariationOn`, `ProbabilityTheory.tendsto_quadraticCovariationSum_of_continuousOn_boundedVariationOn`, `ProbabilityTheory.tendsto_sum_sq_sub_of_continuousOn_boundedVariationOn`, `ProbabilityTheory.tendsto_quadraticSum_of_continuousOn_boundedVariationOn`, `ProbabilityTheory.tendsto_sum_sq_add_sub_of_continuousOn_boundedVariationOn`, `ProbabilityTheory.tendsto_quadraticSum_add_sub_of_continuousOn_boundedVariationOn`, `ProbabilityTheory.IsBrownianReal.ae_tendsto_quadraticCovariationSum_of_boundedVariationOn`, `ProbabilityTheory.IsBrownianReal.tendstoInMeasure_quadraticSum_add`.
- `ProbabilityTheory.IsPreBrownianReal.memLp_quadraticCovariationSum`, `ProbabilityTheory.IsPreBrownianReal.integral_quadraticCovariationSum`, `ProbabilityTheory.IsPreBrownianReal.integral_sq_quadraticCovariationSum`, `ProbabilityTheory.IsPreBrownianReal.integral_sq_quadraticCovariationSum_le`, `ProbabilityTheory.IsPreBrownianReal.tendsto_integral_sq_quadraticCovariationSum`, `ProbabilityTheory.IsPreBrownianReal.tendstoInMeasure_quadraticCovariationSum`.

**Literature-linked results**

- *theorem, close match* — Bilinearity, polarization, pathwise and limiting Kunita–Watanabe Cauchy–Schwarz bounds, bounded-variation drift invariance, and orthogonality of independent Brownian motions. (39 declarations; Kunita & Watanabe 1967; Föllmer 1981)

**Sources**: [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Kunita & Watanabe 1967](https://doi.org/10.1017/s0027763000012484), *On Square Integrable Martingales*; [Föllmer 1981](https://doi.org/10.1007/bfb0088364), *Calcul d'Itô sans probabilités*


### Föllmer's Pathwise $C^2$ Itô Formula and Quadratic-Variation Witnesses

`PaperLib.Probability.StochasticIntegration.QuadraticVariation.Follmer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticIntegration/QuadraticVariation/Follmer.lean) · 9 public theorems · 1 definitions · 757 lines

Föllmer's deterministic pathwise $C^2$ Itô formula and domain-authentic `[Nontrivial]` witnesses for Brownian quadratic covariation and pathwise Itô calculus:

1. **Föllmer's deterministic pathwise $C^2$ Itô formula (`ProbabilityTheory.tendsto_sum_deriv_mul_sub_of_quadraticVariation`)**: pathwise convergence of left-endpoint Riemann–Itô sums `∑ i, f'(x(π_k(i))) (x(π_k(i + 1)) - x(π_k(i)))` to `f(x(b)) - f(x(a)) - (1 / 2) ∫_{[a, b]} f''(x(s)) dν(s)` for every `f : ℝ → ℝ` with `ContDiff ℝ 2 f` whenever `x` has discrete quadratic-variation measure `ν` along `(π_k)`, with specializations to `BoundedContinuousFunction ℝ≥0 ℝ`, `ContinuousOn · (Set.Icc a b)`, restricted Lebesgue measure, and bounded-variation trajectories (`ν = 0`).
2. **Domain-authentic `[Nontrivial]` witnesses**: two independent standard Brownian motions on the product Wiener path space `(ℕ → C(unitInterval, ℝ)) × (ℕ → C(unitInterval, ℝ))` separating unit diagonal quadratic variation (`1 ≠ 0`) from orthogonal cross-variation (`0`), together with an explicit continuous trajectory on `[0, 1]` satisfying Föllmer's hypothesis with nonzero Lebesgue correction (`(1 / 2) * 1 = 1 / 2 ≠ 0` for `f(y) = y ^ 2 / 2`).

**Main declarations**

- `ProbabilityTheory.integrableOn_deriv_deriv_of_continuousOn`, `ProbabilityTheory.tendsto_sum_deriv_mul_sub_of_quadraticVariation`, `ProbabilityTheory.tendsto_sum_deriv_mul_sub_of_quadraticVariation_bcf`, `ProbabilityTheory.tendsto_sum_deriv_mul_sub_of_quadraticVariation_continuousOn`, `ProbabilityTheory.tendsto_sum_deriv_mul_sub_of_quadraticVariation_lebesgue`, `ProbabilityTheory.tendsto_weighted_sum_sq_sub_of_continuousOn_boundedVariationOn`, `ProbabilityTheory.tendsto_sum_deriv_mul_sub_of_continuousOn_boundedVariationOn`.
- `ProbabilityTheory.exists_independent_brownian_quadraticCovariation_witness`, `ProbabilityTheory.exists_follmer_pathwise_ito_witness`.

**Literature-linked results**

- *theorem, exact match* — Föllmer's deterministic pathwise C² Itô formula along partitions with discrete quadratic variation and Brownian covariation witnesses. (9 declarations; Föllmer 1981; Cont & Fournié 2010)

**Sources**: [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Protter 2005](https://doi.org/10.1007/978-3-662-10061-5), *Stochastic Integration and Differential Equations*; [Föllmer 1981](https://doi.org/10.1007/bfb0088364), *Calcul d'Itô sans probabilités*; [Cont & Fournié 2010](https://doi.org/10.1016/j.jfa.2010.04.017), *Change of variable formulas for non-anticipative functionals on path space*


### Predictable Versions of Progressive Processes and Parametric Volterra Integrals

`PaperLib.Probability.StochasticIntegration.VolterraMeasurable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticIntegration/VolterraMeasurable.lean) · 8 public theorems · 0 definitions · 1,163 lines

Establishes two foundational measurability bridges required for stochastic Volterra integral equations (SVIEs) driven by Brownian motion and compensated Poisson random measures on general filtered probability spaces (without completion or right-continuity hypotheses on the filtration):

1. **Predictable versions of Banach-valued strongly progressive processes**: `MeasureTheory.IsStronglyProgressive.exists_isStronglyPredictable_ae_eq_timeMeasure` restricts the global `(nnvolume.prod P)`-a.e. Steklov predictable modification from `PaperLib.Probability.LinearQuadraticGaussian.NonAnticipatingL2` to every finite horizon measure `(timeMeasure T).prod P`.
2. **Volterra measurability and abstract progressive lifting**:
- **Bochner Lebesgue Volterra integral**: `ProbabilityTheory.isStronglyProgressive_volterraBochnerIntegral` proves that `(t, ω) ↦ ∫ s in Set.Ioc 0 t, F t s ω ∂TauCeti.nnvolume` is strongly `ℱ`-progressive whenever `F` is causal-jointly strongly measurable on `Set.Iic T × (Set.Iic T × Ω)` for all `T`.
- **Horizon-truncated integrability**: `brownianIntegrable_ite_le_of_memLp`, `euclideanBrownianIntegrable_ite_le_of_memLp`, `isCompensatedPoissonIntegrable_ite_le_of_memLp`, and `isEuclideanCompensatedPoissonIntegrable_ite_le_of_memLp` extend finite-horizon `L²` predictable integrands by `0` after time `t` to global integrands.
- **Abstract `π`-`λ` progressive lifting**: `ProbabilityTheory.exists_global_progressive_of_rect` lifts any linear `L²`-bounded integral operator on a countably spanning generating `π`-system to a globally strongly `ℱ`-progressive process via bounded simple approximations, Borel error-threshold selection, and countable horizon gluing.

**Main declarations**

- `MeasureTheory.IsStronglyProgressive.exists_isStronglyPredictable_ae_eq_timeMeasure`, `MeasureTheory.IsStronglyProgressive.exists_isStronglyPredictable_ae_eq_euclideanSpace`.
- `ProbabilityTheory.isStronglyProgressive_volterraBochnerIntegral`, `ProbabilityTheory.brownianIntegrable_ite_le_of_memLp`, `ProbabilityTheory.euclideanBrownianIntegrable_ite_le_of_memLp`, `ProbabilityTheory.isCompensatedPoissonIntegrable_ite_le_of_memLp`, `ProbabilityTheory.isEuclideanCompensatedPoissonIntegrable_ite_le_of_memLp`.
- `ProbabilityTheory.exists_global_progressive_of_rect`.

**Literature-linked results**

- *theorem, close match* — Predictable modifications of Banach-valued progressive processes and progressive measurability of parametric Bochner, Brownian, and Poisson Volterra integrals. (8 declarations; Pardoux & Protter 1990; Zhang 2010)

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Protter 2005](https://doi.org/10.1007/978-3-662-10061-5), *Stochastic Integration and Differential Equations*; [Pardoux & Protter 1990](https://doi.org/10.1214/aop/1176990638), *Stochastic Volterra Equations with Anticipating Coefficients*; [Zhang 2010](https://doi.org/10.1016/j.jfa.2009.11.006), *Stochastic Volterra equations in Banach spaces and stochastic partial differential equation*


### Progressive Versions of Parametric Brownian and Poisson Volterra Integrals

`PaperLib.Probability.StochasticIntegration.VolterraStochasticIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticIntegration/VolterraStochasticIntegral.lean) · 14 public theorems · 4 definitions · 915 lines

Instantiates the abstract `π`-`λ` and Borel-selector lifting theorem (`ProbabilityTheory.exists_global_progressive_of_rect` from `PaperLib.Probability.StochasticIntegration.VolterraMeasurable`) to construct canonical globally strongly `ℱ`-progressive versions of parametric stochastic Volterra integrals on general filtered probability spaces `(Ω, ℱ, P)`:

1. **Brownian stochastic Volterra integral**: `ProbabilityTheory.volterraItoIntegralScalar` (scalar `ℝ`-valued) and `ProbabilityTheory.volterraItoIntegral` (vector `EuclideanSpace ℝ ι`-valued, `[Finite ι]`), together with global strong progressiveness (`isStronglyProgressive_volterraItoIntegralScalar`, `isStronglyProgressive_volterraItoIntegral`) and `P`-almost-sure agreement at every deterministic time `t : ℝ≥0` (`volterraItoIntegralScalar_ae_eq`, `volterraItoIntegral_ae_eq`).
2. **Compensated Poisson stochastic Volterra integral**: `ProbabilityTheory.volterraCompensatedPoissonIntegralScalar` and `ProbabilityTheory.volterraCompensatedPoissonIntegral`, together with global strong progressiveness and `P`-almost-sure agreement at every deterministic time `t : ℝ≥0`.
3. **Domain-authentic witnesses**: `ProbabilityTheory.exists_nontrivial_volterraItoIntegral_witness` (non-vanishing `L²(P)` second moment `4 > 0` for a parametric Brownian Volterra kernel) and `ProbabilityTheory.exists_progressive_not_predictable_with_predictable_ae_version` (strongly progressive process that is not strongly predictable yet admits a globally strongly predictable `(timeMeasure T).prod P`-a.e. version for every `T : ℝ≥0`).

**Main declarations**

- `ProbabilityTheory.volterraItoIntegralScalar`, `ProbabilityTheory.isStronglyProgressive_volterraItoIntegralScalar`, `ProbabilityTheory.volterraItoIntegralScalar_ae_eq`.
- `ProbabilityTheory.volterraItoIntegral`, `ProbabilityTheory.volterraItoIntegral_def`, `ProbabilityTheory.volterraItoIntegral_apply`, `ProbabilityTheory.isStronglyProgressive_volterraItoIntegral`, `ProbabilityTheory.volterraItoIntegral_ae_eq`.
- `ProbabilityTheory.volterraCompensatedPoissonIntegralScalar`, `ProbabilityTheory.isStronglyProgressive_volterraCompensatedPoissonIntegralScalar`, `ProbabilityTheory.volterraCompensatedPoissonIntegralScalar_ae_eq`.
- `ProbabilityTheory.volterraCompensatedPoissonIntegral`, `ProbabilityTheory.volterraCompensatedPoissonIntegral_def`, `ProbabilityTheory.volterraCompensatedPoissonIntegral_apply`, `ProbabilityTheory.isStronglyProgressive_volterraCompensatedPoissonIntegral`, `ProbabilityTheory.volterraCompensatedPoissonIntegral_ae_eq`.
- `ProbabilityTheory.exists_nontrivial_volterraItoIntegral_witness`, `ProbabilityTheory.exists_progressive_not_predictable_with_predictable_ae_version`.

**Literature-linked results**

- *theorem, close match* — Strong progressive measurability and almost-sure section identifications for Brownian and compensated Poisson Volterra stochastic integrals. (14 declarations; Pardoux & Protter 1990; Zhang 2010)

**Sources**: [Protter 2005](https://doi.org/10.1007/978-3-662-10061-5), *Stochastic Integration and Differential Equations*; [Applebaum 2009](https://doi.org/10.1017/cbo9780511809781), *Lévy Processes and Stochastic Calculus*; [Pardoux & Protter 1990](https://doi.org/10.1214/aop/1176990638), *Stochastic Volterra Equations with Anticipating Coefficients*; [Zhang 2010](https://doi.org/10.1016/j.jfa.2009.11.006), *Stochastic Volterra equations in Banach spaces and stochastic partial differential equation*


### Deterministic $L^2(P)$ Wiener Volterra Convolution and Gaussian Laws

`PaperLib.Probability.StochasticIntegration.VolterraWiener.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticIntegration/VolterraWiener/Defs.lean) · 15 public theorems · 3 definitions · 555 lines

For a real pre-Brownian motion `W : ℝ≥0 → Ω → ℝ` under `P`, a finite horizon `T : ℝ≥0`, and a square-integrable kernel `K` on `(0, T]`, this module defines the shifted Volterra kernel classes `IsPreBrownianReal.volterraKernelLp : Lp ℝ 2 (timeMeasure T)` and the deterministic `L²(P)` Wiener Volterra convolution `IsPreBrownianReal.volterraWienerL2`, and establishes exact variance and increment-variance identities, centered Gaussian marginal and increment laws, and mean-square $C^1(\mathbb{R})$ integration by parts.

**Main declarations**

- `ProbabilityTheory.IsPreBrownianReal.memLp_volterraKernel`, `ProbabilityTheory.IsPreBrownianReal.volterraKernelLp`, `ProbabilityTheory.IsPreBrownianReal.volterraKernelLp_def`, `ProbabilityTheory.IsPreBrownianReal.coeFn_volterraKernelLp`, `ProbabilityTheory.IsPreBrownianReal.volterraKernelLp_zero`, `ProbabilityTheory.IsPreBrownianReal.norm_volterraKernelLp_sq`, `ProbabilityTheory.IsPreBrownianReal.norm_volterraKernelLp_sub_sq`, `ProbabilityTheory.IsPreBrownianReal.norm_volterraKernelLp_sub_le`: `L²(timeMeasure T)` Volterra kernel classes `s ↦ 1_{s ≤ t} K(t - s)` and their isometric norm identities.
- `ProbabilityTheory.IsPreBrownianReal.volterraWienerL2`, `ProbabilityTheory.IsPreBrownianReal.volterraWienerL2_def`, `ProbabilityTheory.IsPreBrownianReal.volterraWienerL2_zero`, `ProbabilityTheory.IsPreBrownianReal.norm_volterraWienerL2_sq`, `ProbabilityTheory.IsPreBrownianReal.integral_volterraWienerL2_eq_zero`, `ProbabilityTheory.IsPreBrownianReal.norm_volterraWienerL2_sub_sq`, `ProbabilityTheory.IsPreBrownianReal.hasLaw_volterraWienerL2`, `ProbabilityTheory.IsPreBrownianReal.hasLaw_volterraWienerL2_sub`, `ProbabilityTheory.IsPreBrownianReal.volterraWienerL2_contDiff_eq`: `L²(P)` Wiener Volterra convolution, centered Gaussian marginal and increment laws, and mean-square `C¹` integration by parts.

**Literature-linked results**

- *theorem, close match* — Exact variance and increment-variance formulas, centered Gaussian laws, and C¹ mean-square integration by parts for Volterra Wiener convolutions. (15 declarations; Decreusefond & Üstünel 1999; Alòs, Mazet & Nualart 2001)

**Sources**: [Nualart 2006](https://doi.org/10.1007/3-540-28329-3), *The Malliavin Calculus and Related Topics*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Decreusefond & Üstünel 1999](https://doi.org/10.1023/a:1008634027843), *Stochastic Analysis of the Fractional Brownian Motion*; [Alòs, Mazet & Nualart 2001](https://doi.org/10.1214/aop/1008956692), *Stochastic Calculus with Respect to Gaussian Processes*


### Kolmogorov Regularity and Hölder Modifications of Volterra Wiener Processes

`PaperLib.Probability.StochasticIntegration.VolterraWiener.Holder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticIntegration/VolterraWiener/Holder.lean) · 15 public theorems · 5 definitions · 748 lines

Flags: 2 formalization caveats

This module establishes:

1. Explicit all-order Kolmogorov moment bounds (`isKolmogorovProcess_volterraWienerL2`, `isAEKolmogorovProcess_volterraWienerL2`) for `volterraWienerL2` on `Set.Icc 0 (T : ℝ)` when `K` is `(H, h)`-Hölder and bounded by `M_K` on `[0, T]`.
2. The canonical everywhere-continuous modification `IsPreBrownianReal.volterraWienerHolder` built from `IsAEKolmogorovProcess.holderModificationIcc`, which is globally `γ`-Hölder on `[0, T]` for every `0 < γ < min h (1 / 2)`, agrees in modification with both `volterraWienerL2` and `volterraWienerProcess`, and satisfies an explicit uniform $L^1(P)$ supremum bound depending only on `(H, h, M_K, T)`.
3. A `[Nontrivial]` canonical witness on `stdWienerInfinitePi` with `gluedWienerProcess` exercising both a `C¹` kernel via `volterraWienerIBP` and a non-`C¹` `(1, 1 / 2)`-Hölder kernel via `volterraWienerProcess` and `volterraWienerHolder`.

**Main declarations**

- `ProbabilityTheory.IsPreBrownianReal.volterraVarianceFactor`, `ProbabilityTheory.IsPreBrownianReal.volterraKolmogorovConst`, `ProbabilityTheory.IsPreBrownianReal.volterraSupBoundConst`: explicit variance, Kolmogorov, and supremum constants depending only on `(H, h, M_K, T, p)`.
- `ProbabilityTheory.IsPreBrownianReal.isKolmogorovProcess_volterraWienerL2`, `ProbabilityTheory.IsPreBrownianReal.isAEKolmogorovProcess_volterraWienerL2`: explicit Kolmogorov regularity parameters `(p, p * min h (1 / 2))` for `volterraWienerL2`.
- `ProbabilityTheory.IsPreBrownianReal.volterraWienerHolder`, `ProbabilityTheory.IsPreBrownianReal.continuous_volterraWienerHolder`, `ProbabilityTheory.IsPreBrownianReal.memHolder_volterraWienerHolder`, `ProbabilityTheory.IsPreBrownianReal.isModification_volterraWienerHolder_volterraWienerL2`, `ProbabilityTheory.IsPreBrownianReal.isModification_volterraWienerHolder_volterraWienerProcess`, `ProbabilityTheory.IsPreBrownianReal.integrable_sSup_abs_volterraWienerHolder`, `ProbabilityTheory.IsPreBrownianReal.integral_sSup_abs_volterraWienerHolder_le`: canonical Hölder modification of Volterra Wiener processes and its uniform $L^1(P)$ supremum bound.
- `ProbabilityTheory.exists_volterraWiener_witness`: domain-authentic `[Nontrivial]` witness on `stdWienerInfinitePi` with `gluedWienerProcess`.

**Literature-linked results**

- *theorem, close match* — All-order Gaussian increment moment bounds and global Hölder path regularity for Volterra Wiener convolutions with Hölder kernels. (15 declarations; Decreusefond & Üstünel 1999; Alòs, Mazet & Nualart 2001)

**Sources**: [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Nualart 2006](https://doi.org/10.1007/3-540-28329-3), *The Malliavin Calculus and Related Topics*; [Decreusefond & Üstünel 1999](https://doi.org/10.1023/a:1008634027843), *Stochastic Analysis of the Fractional Brownian Motion*; [Alòs, Mazet & Nualart 2001](https://doi.org/10.1214/aop/1008956692), *Stochastic Calculus with Respect to Gaussian Processes*


### Canonical $C^1$ Integration-by-Parts Process and Progressive $L^2$ Volterra Processes

`PaperLib.Probability.StochasticIntegration.VolterraWiener.Process` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticIntegration/VolterraWiener/Process.lean) · 14 public theorems · 3 definitions · 1,061 lines

Flags: 1 formalization caveat

This module develops the canonical pathwise `C¹` integration-by-parts process `volterraWienerIBP`, polynomial / `C¹` density in `L²(Ioc 0 T)`, and the canonical progressively measurable Volterra Wiener process `volterraWienerProcess` for arbitrary square-integrable kernels `K ∈ L²((0, T])`.

**Main declarations**

- `ProbabilityTheory.volterraWienerIBP`, `ProbabilityTheory.volterraWienerIBP_def`, `ProbabilityTheory.volterraWienerIBP_zero`, `ProbabilityTheory.continuous_volterraWienerIBP`, `ProbabilityTheory.adapted_volterraWienerIBP`, `ProbabilityTheory.isProgressive_volterraWienerIBP`, `ProbabilityTheory.volterraWienerIBP_ae_eq_volterraWienerL2`: canonical pathwise `C¹` IBP process, path continuity, progressive measurability on arbitrary raw filtrations, and `a.e.` identification with `volterraWienerL2`.
- `ProbabilityTheory.memLp_restrict_Ioc_of_continuousOn`, `ProbabilityTheory.exists_contDiff_eLpNorm_sub_le`: polynomial / `C¹` density in `L²(Ioc 0 T)`.
- `ProbabilityTheory.volterraWienerProcess`, `ProbabilityTheory.volterraWienerProcess_def`, `ProbabilityTheory.isProgressive_volterraWienerProcess`, `ProbabilityTheory.volterraWienerProcess_ae_eq_volterraWienerL2`, `ProbabilityTheory.memLp_uncurry_volterraWienerProcess`, `ProbabilityTheory.eLpNorm_uncurry_volterraWienerProcess_le`, `ProbabilityTheory.integral_sq_uncurry_volterraWienerProcess_le`: canonical progressive `L²(timeMeasure T × P)` Volterra process for general `L²` kernels via convergent-locus limits of `volterraWienerIBP`.

**Literature-linked results**

- *theorem, close match* — Smooth kernel L² approximation, continuity and adaptedness of the C¹ integration-by-parts Volterra process, and progressive measurability for square-integrable kernels. (14 declarations; Decreusefond & Üstünel 1999; Alòs, Mazet & Nualart 2001; Pardoux & Protter 1990)

**Sources**: [Nualart 2006](https://doi.org/10.1007/3-540-28329-3), *The Malliavin Calculus and Related Topics*; [Protter 2005](https://doi.org/10.1007/978-3-662-10061-5), *Stochastic Integration and Differential Equations*; [Decreusefond & Üstünel 1999](https://doi.org/10.1023/a:1008634027843), *Stochastic Analysis of the Fractional Brownian Motion*; [Alòs, Mazet & Nualart 2001](https://doi.org/10.1214/aop/1008956692), *Stochastic Calculus with Respect to Gaussian Processes*; [Pardoux & Protter 1990](https://doi.org/10.1214/aop/1176990638), *Stochastic Volterra Equations with Anticipating Coefficients*


### Dyadic Supremum $L^1$ Bound for Continuous Kolmogorov Processes

`PaperLib.Probability.StochasticIntegration.VolterraWiener.Supremum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticIntegration/VolterraWiener/Supremum.lean) · 2 public theorems · 0 definitions · 429 lines

Establishes `P`-integrability and an explicit quantitative expectation bound for the pathwise supremum `ω ↦ sSup ((fun t ↦ |Y t ω|) '' Set.univ)` of any everywhere-continuous stochastic process `Y : Set.Icc a b → Ω → ℝ` satisfying `IsAEKolmogorovProcess Y P p q M` (`1 ≤ p`, `1 < q`, `[IsProbabilityMeasure P]`) with `Y ⟨a, le_rfl, hab⟩ ∈ L¹(P)`.

**Main declarations**

- `ProbabilityTheory.integrable_sSup_abs_of_isAEKolmogorovProcess`, `ProbabilityTheory.integral_sSup_abs_le_of_isAEKolmogorovProcess`: dyadic supremum `L¹` integrability and explicit expectation bound for continuous Kolmogorov processes on `[a, b]`.

**Literature-linked results**

- *theorem, close match* — Integrability and quantitative L¹ expectation bound for the pathwise supremum of continuous Kolmogorov processes via dyadic chaining. (2 declarations; Decreusefond & Üstünel 1999; Tudor & Xiao 2007)

**Sources**: [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Decreusefond & Üstünel 1999](https://doi.org/10.1023/a:1008634027843), *Stochastic Analysis of the Fractional Brownian Motion*; [Tudor & Xiao 2007](https://doi.org/10.3150/07-bej6110), *Sample path properties of bifractional Brownian motion*


### The Paley–Wiener–Zygmund Deterministic $L^2$ Integral and Gaussian Isometry

`PaperLib.Probability.StochasticIntegration.WienerIntegral.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticIntegration/WienerIntegral/Basic.lean) · 17 public theorems · 3 definitions · 779 lines

For a real pre-Brownian motion `B : ℝ≥0 → Ω → ℝ` under `P` and finite horizon `T : ℝ≥0`, orthogonality of Brownian increments in `L²(P)` extends elementary step integrals uniquely from interval indicators `indicatorConstLp 2 measurableSet_Ioc ...` to a real linear isometry `IsPreBrownianReal.wienerIntegralL2 : Lp ℝ 2 (timeMeasure T) →ₗᵢ[ℝ] Lp ℝ 2 P` whose images are jointly centered Gaussian with independence equivalent to `L²(timeMeasure T)` orthogonality.

**Main declarations**

- `ProbabilityTheory.IsPreBrownianReal.wienerIntegralL2`: bundled Paley–Wiener–Zygmund real linear isometry `Lp ℝ 2 (timeMeasure T) →ₗᵢ[ℝ] Lp ℝ 2 P`.
- `ProbabilityTheory.IsPreBrownianReal.wienerIntegralL2_indicatorConstLp_Ioc`, `ProbabilityTheory.IsPreBrownianReal.wienerIntegralL2_indicatorConstLp_Ioc_of_le`, `ProbabilityTheory.IsPreBrownianReal.eq_wienerIntegralL2_of_indicatorConstLp_Ioc`, `ProbabilityTheory.IsPreBrownianReal.existsUnique_wienerIntegralL2_clm`: indicator evaluation and continuous-linear uniqueness.
- `ProbabilityTheory.IsPreBrownianReal.norm_wienerIntegralL2`, `ProbabilityTheory.IsPreBrownianReal.inner_wienerIntegralL2`, `ProbabilityTheory.IsPreBrownianReal.integral_wienerIntegralL2_eq_zero`, `ProbabilityTheory.IsPreBrownianReal.covariance_wienerIntegralL2`, `ProbabilityTheory.IsPreBrownianReal.variance_wienerIntegralL2`, `ProbabilityTheory.IsPreBrownianReal.wienerIntegralL2_zero`, `ProbabilityTheory.IsPreBrownianReal.wienerIntegralL2_const`, `ProbabilityTheory.IsPreBrownianReal.wienerIntegralL2_lpConst`, `ProbabilityTheory.IsPreBrownianReal.wienerIntegralL2_one`: isometry, moments, and constants.
- `ProbabilityTheory.IsPreBrownianReal.hasLaw_wienerIntegralL2`, `ProbabilityTheory.IsPreBrownianReal.hasGaussianLaw_wienerIntegralL2`, `ProbabilityTheory.IsPreBrownianReal.hasGaussianLaw_prod_wienerIntegralL2`, `ProbabilityTheory.IsPreBrownianReal.indepFun_wienerIntegralL2_iff`: Gaussian laws and orthogonality–independence equivalence.

**Literature-linked results**

- *theorem, exact match* — Uniqueness, L² inner-product preservation, centered joint Gaussian laws, and equivalence of stochastic independence with L² orthogonality for Wiener integrals. (17 declarations; Paley, Wiener & Zygmund 1933; Itô 1944)

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Nualart 2006](https://doi.org/10.1007/3-540-28329-3), *The Malliavin Calculus and Related Topics*; [Paley, Wiener & Zygmund 1933](https://doi.org/10.1007/bf01474606), *Notes on random functions*; [Itô 1944](https://doi.org/10.3792/pia/1195572786), *Stochastic integral*


### Exponential Doléans–Dade Moments, Stability, and Orthogonal Conditional Projection

`PaperLib.Probability.StochasticIntegration.WienerIntegral.ExponentialStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticIntegration/WienerIntegral/ExponentialStability.lean) · 18 public theorems · 1 definitions · 769 lines

Flags: 1 formalization caveat

This module develops `L^q` moment formulas, exponential Doléans–Dade integrability and moment identities, Hölder-based `L^q` stability bounds, and an orthogonal conditional-expectation projection identity for the deterministic Paley–Wiener–Zygmund integral `IsPreBrownianReal.wienerIntegralL2`:

1. **Standard Gaussian `L^q` constants and Wiener-integral `L^q` norms**: `stdGaussianLpConst q = (stdGaussianAbsMoment q) ^ (1 / q)`, its Gamma-function formula, positivity, specialization `stdGaussianLpConst 2 = 1`, finite `L^q` membership `IsPreBrownianReal.memLp_wienerIntegralL2` (`q ≠ ⊤`), and exact norm identity `IsPreBrownianReal.eLpNorm_toReal_wienerIntegralL2_eq`.
2. **Exponential Doléans–Dade moments**: for every `c : ℝ` and `f : Lp ℝ 2 (timeMeasure T)`, `ω ↦ exp (c * hB.wienerIntegralL2 T f ω - c ^ 2 * ‖f‖ ^ 2 / 2)` belongs to `L^q(P)` for all `q ≠ ⊤`, satisfies the exact real-power moment identity `∫ ω, (exp (c * I(f) ω - c ^ 2 * ‖f‖ ^ 2 / 2)) ^ r ∂P = exp ((r ^ 2 - r) * c ^ 2 * ‖f‖ ^ 2 / 2)`, has `L^q(P)` norm `exp ((q - 1) * c ^ 2 * ‖f‖ ^ 2 / 2)` for `q > 0`, and has expectation `1`.
3. **Exponential stability estimates**: using `abs_exp_sub_exp_le`, Hölder's inequality for `HolderTriple (ENNReal.ofReal q₁) (ENNReal.ofReal q₂) (ENNReal.ofReal q)`, and the triangle inequality, `IsPreBrownianReal.eLpNorm_exp_wienerIntegralL2_sub_exp_le` and its bounded-integrand specialization `IsPreBrownianReal.eLpNorm_exp_wienerIntegralL2_sub_exp_le_of_bdd` establish quantitative local Lipschitz continuity of the exponential Doléans–Dade map in `‖f - g‖`.
4. **Orthogonal conditional expectation and witness**: when `⟪f, g⟫_ℝ = 0`, `IsPreBrownianReal.condExp_exp_wienerIntegralL2_sub_half_norm_sq` computes the conditional expectation of the exponential of `f + g` given `hB.wienerIntegralL2 T f`, and `exists_wienerIntegralL2_exp_stability_and_condExp_witness` exhibits a nontrivial witness on `stdWienerInfinitePi`.

**Main declarations**

- `ProbabilityTheory.stdGaussianLpConst`, `ProbabilityTheory.stdGaussianLpConst_def`, `ProbabilityTheory.stdGaussianLpConst_eq_sqrt_two_mul_gamma`, `ProbabilityTheory.stdGaussianLpConst_nonneg`, `ProbabilityTheory.stdGaussianLpConst_pos`, `ProbabilityTheory.stdGaussianLpConst_two`, `ProbabilityTheory.abs_exp_sub_exp_le`, `ProbabilityTheory.memLp_timeMeasure_of_bdd`, `ProbabilityTheory.norm_lp_le_sqrt_time_mul_of_ae_le`.
- `ProbabilityTheory.IsPreBrownianReal.memLp_wienerIntegralL2`, `ProbabilityTheory.IsPreBrownianReal.eLpNorm_toReal_wienerIntegralL2_eq`.
- `ProbabilityTheory.IsPreBrownianReal.memLp_exp_wienerIntegralL2_sub_half_norm_sq`, `ProbabilityTheory.IsPreBrownianReal.integral_rpow_exp_wienerIntegralL2_sub_half_norm_sq`, `ProbabilityTheory.IsPreBrownianReal.eLpNorm_toReal_exp_wienerIntegralL2_sub_half_norm_sq`, `ProbabilityTheory.IsPreBrownianReal.integral_exp_wienerIntegralL2_sub_half_norm_sq`.
- `ProbabilityTheory.IsPreBrownianReal.eLpNorm_exp_wienerIntegralL2_sub_exp_le`, `ProbabilityTheory.IsPreBrownianReal.eLpNorm_exp_wienerIntegralL2_sub_exp_le_of_bdd`.
- `ProbabilityTheory.IsPreBrownianReal.condExp_exp_wienerIntegralL2_sub_half_norm_sq`, `ProbabilityTheory.exists_wienerIntegralL2_exp_stability_and_condExp_witness`.

**Literature-linked results**

- *theorem, close match* — Gamma-function L^q norm formulas, exponential Doléans–Dade moment identities, L^q stability estimates, and orthogonal conditional-expectation projection for Wiener integrals. (18 declarations; Paley, Wiener & Zygmund 1933; Itô 1944)

**Sources**: [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Nourdin & Peccati 2012](https://doi.org/10.1017/cbo9781139084659), *Normal Approximations with Malliavin Calculus*; [Paley, Wiener & Zygmund 1933](https://doi.org/10.1007/bf01474606), *Notes on random functions*; [Itô 1944](https://doi.org/10.3792/pia/1195572786), *Stochastic integral*


### Mean-Square $C^1$ Integration by Parts and Ornstein–Uhlenbeck Variance

`PaperLib.Probability.StochasticIntegration.WienerIntegral.IntegrationByParts` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticIntegration/WienerIntegral/IntegrationByParts.lean) · 5 public theorems · 0 definitions · 504 lines

Building on the Paley–Wiener–Zygmund real linear isometry `IsPreBrownianReal.wienerIntegralL2` from `PaperLib.Probability.StochasticIntegration.WienerIntegral.Basic`, this module proves that smooth $C^1(\mathbb{R})$ integrands obey a mean-square integration-by-parts identity against the `L²(P)`-valued Brownian curve `u ↦ hB.toL2 u.toNNReal`, derives the exact Ornstein–Uhlenbeck exponential damping variance `(1 - exp (-2 * θ * T)) / (2 * θ)`, and constructs `[Nontrivial]` positive and negative independence witnesses on `stdWienerInfinitePi`.

**Main declarations**

- `ProbabilityTheory.IsPreBrownianReal.memLp_continuous_timeMeasure`: continuous functions on `ℝ≥0` belong to `MemLp · 2 (timeMeasure T)` on every finite horizon `T : ℝ≥0`.
- `ProbabilityTheory.IsPreBrownianReal.wienerIntegralL2_contDiff_eq_sub_intervalIntegral`: mean-square $C^1(\mathbb{R})$ integration-by-parts formula in `Lp ℝ 2 P`.
- `ProbabilityTheory.IsPreBrownianReal.norm_wienerIntegralL2_ornsteinUhlenbeck_sq`, `ProbabilityTheory.IsPreBrownianReal.variance_wienerIntegralL2_ornsteinUhlenbeck`: exact Ornstein–Uhlenbeck damping variance `(1 - exp (-2 * θ * T)) / (2 * θ)`.
- `ProbabilityTheory.exists_wienerIntegralL2_orthogonal_indep_and_nonindep_witness`: active `[Nontrivial]` positive and negative independence witnesses on `stdWienerInfinitePi`.

**Literature-linked results**

- *theorem, exact match* — Mean-square C¹ integration by parts for Paley–Wiener–Zygmund integrals, exact Ornstein–Uhlenbeck damping variance, and Gaussian independence witnesses. (5 declarations; Paley, Wiener & Zygmund 1933; Uhlenbeck & Ornstein 1930)

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Paley, Wiener & Zygmund 1933](https://doi.org/10.1007/bf01474606), *Notes on random functions*; [Uhlenbeck & Ornstein 1930](https://doi.org/10.1103/physrev.36.823), *On the Theory of the Brownian Motion*


### Fourier Sine Hilbert Basis of $L^2(\mathrm{timeMeasure}\ T)$ and Independent Wiener Modes

`PaperLib.Probability.StochasticIntegration.WienerIntegral.SineBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticIntegration/WienerIntegral/SineBasis.lean) · 19 public theorems · 4 definitions · 410 lines

Flags: 1 formalization caveat

For any positive finite horizon `T : ℝ≥0` (`0 < T`), the normalized Fourier sine functions `fourierSineMode T k s = √(2 / T) * sin ((k + 1) * π * s / T)` form a complete orthonormal `HilbertBasis ℕ ℝ (Lp ℝ 2 (timeMeasure T))`. Pushing `timeMeasure T` forward along `(↑) : ℝ≥0 → ℝ` to `volume.restrict (Ioc 0 (T : ℝ))` and pulling back along `Real.toNNReal` transfers $L^2$ orthogonality to `TauCeti.ae_eq_zero_of_forall_integral_mul_sin_eq_zero`.

**Main declarations**

- `ProbabilityTheory.fourierSineMode`, `ProbabilityTheory.fourierSineMode_def`, `ProbabilityTheory.fourierSineMode_apply`, `ProbabilityTheory.continuous_fourierSineMode`, `ProbabilityTheory.memLp_fourierSineMode`, `ProbabilityTheory.fourierSineModeLp`, `ProbabilityTheory.fourierSineModeLp_def`, `ProbabilityTheory.coeFn_fourierSineModeLp`: $L^2(\mathrm{timeMeasure}\ T)$-normalized Fourier sine modes on `[0, T]`.
- `ProbabilityTheory.inner_fourierSineModeLp`: exact orthonormality of `fourierSineModeLp T`.
- `ProbabilityTheory.fourierSineHilbertBasis`, `ProbabilityTheory.fourierSineHilbertBasis_apply`, `ProbabilityTheory.coeFn_fourierSineHilbertBasis`, `ProbabilityTheory.hasSum_fourierSineHilbertBasis`: complete orthonormal `HilbertBasis ℕ ℝ (Lp ℝ 2 (timeMeasure T))` and unconditional `L²` basis expansion.
- `ProbabilityTheory.IsPreBrownianReal.wienerSineMode`, `ProbabilityTheory.IsPreBrownianReal.wienerSineMode_def`, `ProbabilityTheory.IsPreBrownianReal.inner_wienerSineMode`, `ProbabilityTheory.IsPreBrownianReal.covariance_wienerSineMode`, `ProbabilityTheory.IsPreBrownianReal.hasLaw_wienerSineMode`: Wiener-integral Fourier sine modes, orthonormality, covariance, and standard normal law `gaussianReal 0 1`.
- `ProbabilityTheory.IsPreBrownianReal.isGaussianProcess_wienerIntegralL2`, `ProbabilityTheory.IsPreBrownianReal.iIndepFun_wienerIntegralL2_of_pairwise_inner_eq_zero`, `ProbabilityTheory.IsPreBrownianReal.iIndepFun_wienerSineMode`: joint Gaussianity of finite collections of Wiener integrals and mutual independence of `hB.wienerSineMode T`.
- `ProbabilityTheory.IsPreBrownianReal.hasSum_wienerIntegralL2_fourierSine`, `ProbabilityTheory.IsPreBrownianReal.hasSum_sq_inner_eq_variance_wienerIntegralL2`: unconditional $L^2(P)$ Fourier–Wiener series expansion and Parseval variance identity.

**Literature-linked results**

- *theorem, exact match* — Completeness and orthonormality of the Fourier sine basis on (0, T] and joint independence of standard normal Wiener sine modes. (19 declarations; Paley, Wiener & Zygmund 1933)

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Nualart 2006](https://doi.org/10.1007/3-540-28329-3), *The Malliavin Calculus and Related Topics*; [Paley, Wiener & Zygmund 1933](https://doi.org/10.1007/bf01474606), *Notes on random functions*


### The Two-Sided Paley–Wiener–Zygmund Deterministic $L^2(\mathbb{R})$ Wiener Integral

`PaperLib.Probability.StochasticIntegration.WienerIntegral.TwoSided` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticIntegration/WienerIntegral/TwoSided.lean) · 28 public theorems · 4 definitions · 991 lines

For a two-sided Brownian motion `B : ℝ → Ω → ℝ` under `P` (`IsTwoSidedFBM (1 / 2) B P`), increment inner products in `L²(P)` match Lebesgue overlap `volume.real (Ioc a b ∩ Ioc c d)`, extending elementary step integrals uniquely from half-open interval indicators `indicatorConstLp 2 measurableSet_Ioc _ c` to a real linear isometry `IsTwoSidedFBM.twoSidedWienerL2 : Lp ℝ 2 (volume : Measure ℝ) →ₗᵢ[ℝ] Lp ℝ 2 P`. Its values are centered Gaussian random variables with independence equivalent to `L²(ℝ)` orthogonality, and Wiener integrals driven by two independent two-sided Brownian motions are jointly Gaussian, orthogonal, and stochastically independent.

**Main declarations**

- `ProbabilityTheory.IsTwoSidedFBM.toL2`, `ProbabilityTheory.IsTwoSidedFBM.toL2_def`, `ProbabilityTheory.IsTwoSidedFBM.coeFn_toL2`, `ProbabilityTheory.IsTwoSidedFBM.toL2_zero`, `ProbabilityTheory.IsTwoSidedFBM.inner_toL2`, `ProbabilityTheory.IsTwoSidedFBM.norm_toL2_sub_sq`, `ProbabilityTheory.IsTwoSidedFBM.continuous_toL2`, `ProbabilityTheory.IsTwoSidedFBM.inner_toL2_sub`: `L²(P)` path evaluation, covariance inner-product identity, `L²` continuity, and increment overlap formula.
- `ProbabilityTheory.IsTwoSidedFBM.twoSidedWienerL2`, `ProbabilityTheory.IsTwoSidedFBM.twoSidedWienerL2_indicatorConstLp_Ioc`, `ProbabilityTheory.IsTwoSidedFBM.twoSidedWienerL2_indicatorConstLp_Ioc_of_le`, `ProbabilityTheory.IsTwoSidedFBM.eq_twoSidedWienerL2_of_indicatorConstLp_Ioc`, `ProbabilityTheory.IsTwoSidedFBM.existsUnique_twoSidedWienerL2_clm`: bundled linear isometry, interval-indicator evaluation, and continuous-linear uniqueness.
- `ProbabilityTheory.IsTwoSidedFBM.norm_twoSidedWienerL2`, `ProbabilityTheory.IsTwoSidedFBM.inner_twoSidedWienerL2`, `ProbabilityTheory.IsTwoSidedFBM.integral_twoSidedWienerL2_eq_zero`, `ProbabilityTheory.IsTwoSidedFBM.covariance_twoSidedWienerL2`, `ProbabilityTheory.IsTwoSidedFBM.variance_twoSidedWienerL2`: isometry and second-order moments.
- `ProbabilityTheory.IsTwoSidedFBM.hasLaw_twoSidedWienerL2`, `ProbabilityTheory.IsTwoSidedFBM.hasGaussianLaw_twoSidedWienerL2`, `ProbabilityTheory.IsTwoSidedFBM.hasGaussianLaw_prod_twoSidedWienerL2`, `ProbabilityTheory.IsTwoSidedFBM.indepFun_twoSidedWienerL2_iff`: Gaussian laws and orthogonality–independence equivalence for a single two-sided Brownian motion.
- `ProbabilityTheory.IsTwoSidedFBM.inner_twoSidedWienerL2_of_indepFun`, `ProbabilityTheory.IsTwoSidedFBM.covariance_twoSidedWienerL2_of_indepFun`, `ProbabilityTheory.IsTwoSidedFBM.hasLaw_twoSidedWienerL2_add_of_indepFun`, `ProbabilityTheory.IsTwoSidedFBM.hasGaussianLaw_twoSidedWienerL2_pair_pi`, `ProbabilityTheory.IsTwoSidedFBM.isGaussianProcess_twoSidedWienerL2_comb`, `ProbabilityTheory.IsTwoSidedFBM.indepFun_twoSidedWienerL2_of_indepFun`: orthogonality, joint Gaussianity, Gaussian linear-combination processes, and independence for two independent two-sided Brownian motions.
- `ProbabilityTheory.exists_twoSidedWienerL2_variance_eq_sub`, `ProbabilityTheory.exists_twoSidedWienerL2_indep_and_not_indep`: concrete variance and independence examples on `exists_continuous_isTwoSidedFBM`.

**Literature-linked results**

- *theorem, close match* — Two-sided increment overlap inner products, L²(ℝ) isometric extension, centered Gaussian laws, and orthogonality characterization of independence. (28 declarations; Mandelbrot & Van Ness 1968; Paley, Wiener & Zygmund 1933)

**Sources**: [Samorodnitsky & Taqqu 2017](https://doi.org/10.1201/9780203738818), *Stable Non-Gaussian Random Processes*; [Nualart 2006](https://doi.org/10.1007/3-540-28329-3), *The Malliavin Calculus and Related Topics*; [Mandelbrot & Van Ness 1968](https://doi.org/10.1137/1010093), *Fractional Brownian Motions, Fractional Noises and Applications*; [Paley, Wiener & Zygmund 1933](https://doi.org/10.1007/bf01474606), *Notes on random functions*


