# Sequential

Area `PaperLib.Statistics.Sequential` of DeepMind's PaperLib: 42 modules, 1,694 public theorems, 277 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Adjuster` | 72 | Running Maxima of E-Processes and Lookback Adjusters |
| `Calibrator` | 35 | Power, Shafer, and Vovk–Wang Incomplete-Gamma P-to-E Calibrators |
| `CategoricalMode` | 52 | Categorical Mode Hypotheses and Empirical Category Statistics |
| `ChangePoint` | 70 | Page's CUSUM and Shiryaev–Roberts Sequential Change-Point Procedures |
| `ConfidenceSequence` | 41 | Predictable Betting, Sub-Gaussian Tilting, and Time-Uniform Confidence Sequences |
| `CusumAsymptotics` | 19 | Pathwise Monotonicity, Stochastic Dominance, and Asymptotic Bounds for CUSUM and Random Walks |
| `DistributionTesting` | 67 | Sequential Stopping Rules for Distribution Identity and Closeness Testing |
| `EDetector` | 52 | Conditional E-Processes, E-Detectors, and Average Run Length Control |
| `EProcess` | 68 | E-Variables, Test Supermartingales, and E-Processes |
| `EProcessMixture` | 31 | Finite Mixtures of E-Processes and First-Decision Stopping Times |
| `EllipticalPotential` | 20 | Ridge Design Precision Matrices and the Elliptical Potential Lemma |
| `EmpiricalBernstein` | 32 | Empirical Bernstein Cumulants, Dyadic Stitching, and Conditional Factorization |
| `GaussianBandit` | 55 | Sequential Gaussian Bandit Interaction Laws, KL Chain Rule, and Minimax Regret |
| `GrowthRateOptimality` | 19 | Conditional E-Variable Processes and Growth-Rate Optimal E-Variables |
| `InformationBound` | 23 | Binary KL Divergence and the Wald–Hoeffding Sample-Size Lower Bound |
| `InverseBinomialOdds` | 28 | Inverse Binomial Estimators of Odds and Log Odds |
| `LaiLowerBound` | 22 | Conditional Lebesgue Expectation Extensions, Conditional Doob Inequalities, and Lai's Lower Bound |
| `LikelihoodRatioTest` | 42 | Wald's Sequential Probability Ratio Test and Stein's Exponential Termination |
| `Localization` | 42 | Siegmund–Yakir Localization, Gaussian Overshoot Integrals, and Chi-Squared Saddlepoint Prefactors |
| `LordenOvershoot` | 46 | Lorden's Excess-Over-the-Boundary Inequality and Asymptotic Stopping Ratios |
| `MartingaleMLE` | 35 | Martingale Conditional-Density Maximum Likelihood Bounds |
| `ObservableEnvelope` | 73 | Observable Anytime-Valid Envelopes and Recursive Envelope Induction |
| `PVariable` | 63 | P-Variables, Direct and Reciprocal P-to-E Calibrators, and Cavalieri Calibration |
| `PacBayesSupermartingale` | 13 | Time-Uniform PAC-Bayes Supermartingale and Cumulant Inequalities |
| `Regeneration` | 43 | CUSUM Regeneration Times, Renewal Age, and Final Zero-Reset Moments |
| `SelfNormalizedMartingale` | 22 | Self-Normalized Vector Martingales and Ridge Confidence Ellipsoids |
| `SequentialAllocation/Asymptotics` | 44 | Asymptotic Theory for Response-Adaptive Sequential Allocation |
| `SequentialAllocation/Basic` | 65 | Response-Adaptive Multi-Arm Sequential Allocation and Gaussian Product Spaces |
| `SequentialShattering` | 47 | Sequential Shattering, Sequential Covering Bounds, and Pseudo-Dimension |
| `SiegmundNu` | 37 | Siegmund's Boundary-Crossing Function, Spitzer Representation, and Overshoot Constant |
| `StitchedBoundary` | 37 | Polynomial Stitched Boundaries and Uncentered Empirical-Bernstein Confidence Sequences |
| `StochasticMonotonicity` | 45 | Head-Started CUSUM Processes, Two-Sided Exit Renewal, and Pollak–Siegmund Survival Bounds |
| `SubgaussianMixture` | 21 | Stitched Iterated-Logarithm and One-Sided Normal-Mixture Sub-Gaussian Boundaries |
| `TernaryKrichevskyTrofimov` | 36 | Symmetric Ternary Krichevsky–Trofimov Sequential Prediction |
| `ThompsonSampling` | 4 | Thompson Sampling Pull-Count Decomposition and Tightness |
| `TwoStageNormal` | 36 | Two-Stage Simultaneous Normal Estimation and Indifference-Zone Ranking |
| `UpperConfidenceBound` | 51 | Hoeffding Sample-Mean Concentration, Stochastic Bandits, and the UCB1 Policy |
| `VectorSelfNormalized` | 67 | Matrix-Weighted Norms and Self-Normalized Vector Martingale Bounds |
| `Ville` | 44 | Stopped Supermartingales, Fatou Optional Stopping, and Ville's Maximal Inequality |
| `WaldExponential` | 22 | Wald's Exponential Fundamental Identity and Upper-Tilt Sharpness |
| `WaldIdentity` | 39 | Cumulative Partial Sums, Prefix Filtrations, and Wald's First Identity |
| `WaldMoment` | 14 | Wald's Second Identity |

### Running Maxima of E-Processes and Lookback Adjusters

`PaperLib.Statistics.Sequential.Adjuster` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sequential/Adjuster.lean) · 72 public theorems · 11 definitions · 1,376 lines

Flags: 3 formalization caveats

This module develops pathwise running maxima and infinite-horizon suprema of e-processes together with the Stieltjes–Tonelli calibration and Choe–Ramdas admissibility theory of lookback e-process adjusters, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- **Infinite-horizon suprema and finite-horizon running maxima**: `PaperLib.ProbabilityTheory.eProcessSup` and `PaperLib.ProbabilityTheory.runningMaxProcess`, adaptedness and measurability, supremum-of-running-maxima identity, the infinite-horizon Ville tail bound `P {ω | ENNReal.ofReal c ≤ eProcessSup E ω} ≤ ENNReal.ofReal (1 / c)` (hence almost-everywhere finiteness `eProcessSup E ω < ⊤`), and a fair-doubling witness on `Bool` showing that the unadjusted running maximum of a unit-mean test martingale need not be an e-process.
- **Lookback sub-adjusters and admissible adjusters**: `PaperLib.ProbabilityTheory.IsSubAdjuster`, `PaperLib.ProbabilityTheory.IsAdmissibleAdjuster`, clamped adjustments `PaperLib.ProbabilityTheory.adjustENNReal` and `PaperLib.ProbabilityTheory.adjustReal`, pointwise linear domination `A (ENNReal.ofReal u) ≤ ENNReal.ofReal u < ⊤` for `1 ≤ u`, Borel measurability, and adaptedness.
- **Stieltjes–Tonelli calibration and Choe–Ramdas admissibility**: right-continuous Stieltjes regularization (`Monotone.stieltjesFunction`) and Tonelli's theorem calibrate `adjustENNReal A M` under any probability measure `P` whenever `M` satisfies Ville's reciprocal tail bound, turning `(t, ω) ↦ adjustReal A (runningMaxProcess E t ω)` into an e-process for every e-process `E`; moreover, admissible adjusters are characterized as the pointwise-maximal sub-adjusters on `[1, ∞]` that diverge to `⊤` as `u → ∞` with `A ⊤ = ⊤`.
- **Canonical admissible adjusters**: closed-form admissibility proofs for the square-root adjuster `PaperLib.ProbabilityTheory.sqrtAdjuster` ($A_2(u) = \sqrt{u} - 1$) and logarithmic adjuster `PaperLib.ProbabilityTheory.logAdjuster` ($A_1(u) = (u - 1 - \log u) / (\log u)^2$).

**Main definitions**

- `PaperLib.ProbabilityTheory.eProcessSup`: pathwise infinite-horizon `ℝ≥0∞` supremum of a discrete-time real-valued process.
- `PaperLib.ProbabilityTheory.runningMaxProcess`: finite-horizon pathwise running maximum up to time `t`.
- `PaperLib.ProbabilityTheory.IsSubAdjuster`: predicate for maps `A : ℝ≥0∞ → ℝ≥0∞` nondecreasing on `[1, ∞]` with `∫⁻ u in Set.Ioi 1, A (ENNReal.ofReal u) / ENNReal.ofReal (u ^ 2) ≤ 1`.
- `PaperLib.ProbabilityTheory.IsAdmissibleAdjuster`: predicate for Choe–Ramdas admissible adjusters.
- `PaperLib.ProbabilityTheory.adjustENNReal`, `PaperLib.ProbabilityTheory.adjustReal`: clamped `ℝ≥0∞` and `ℝ`-valued lookback adjustments.
- `PaperLib.ProbabilityTheory.sqrtAdjuster`, `PaperLib.ProbabilityTheory.logAdjuster`: canonical square-root and logarithmic admissible adjusters.

**Main results**

- `PaperLib.ProbabilityTheory.iSup_ofReal_runningMaxProcess_eq_eProcessSup`, `PaperLib.ProbabilityTheory.stronglyAdapted_runningMaxProcess`: adaptedness and supremum identity for `runningMaxProcess`.
- `PaperLib.ProbabilityTheory.IsEProcess.measure_le_eProcessSup_le`, `PaperLib.ProbabilityTheory.IsEProcess.measureReal_one_div_le_eProcessSup`, `PaperLib.ProbabilityTheory.IsEProcess.ae_eProcessSup_lt_top`, `PaperLib.ProbabilityTheory.exists_isTestMartingale_not_isEProcess_runningMaxProcess`: infinite-horizon Ville tail bounds, a.e. finiteness of `eProcessSup`, and counterexample showing unadjusted running maxima need not be e-processes.
- `PaperLib.ProbabilityTheory.IsSubAdjuster.apply_ofReal_le`, `PaperLib.ProbabilityTheory.IsSubAdjuster.lintegral_adjustENNReal_le_one`, `PaperLib.ProbabilityTheory.IsSubAdjuster.isEVariable_toReal_adjustENNReal`, `PaperLib.ProbabilityTheory.IsSubAdjuster.isEProcess_adjustReal_runningMaxProcess`: linear domination, Stieltjes–Tonelli calibration, and lookback e-process construction.
- `PaperLib.ProbabilityTheory.isAdmissibleAdjuster_iff_maximal`: Choe–Ramdas maximality characterization of admissible adjusters.
- `PaperLib.ProbabilityTheory.isAdmissibleAdjuster_sqrtAdjuster`, `PaperLib.ProbabilityTheory.isAdmissibleAdjuster_logAdjuster`: admissibility of `sqrtAdjuster` and `logAdjuster`.

**Literature-linked results**

- *theorem, close match* — Infinite-horizon Ville tail bound for e-process suprema, calibration of lookback running maxima into e-processes, maximality characterization of admissible adjusters, and admissibility of sqrtAdjuster and logAdjuster. (6 declarations; Choe & Ramdas 2023; Ramdas, Grünwald, Vovk & Shafer 2023)

**Sources**: [Siegmund 1985](https://doi.org/10.1007/978-1-4757-1862-1), *Sequential Analysis: Tests and Confidence Intervals*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Choe & Ramdas 2023](https://doi.org/10.1287/opre.2021.0792), *Comparing Sequential Forecasters*; [Ramdas, Grünwald, Vovk & Shafer 2023](https://doi.org/10.1214/23-sts894), *Game-Theoretic Statistics and Safe Anytime-Valid Inference*


### Power, Shafer, and Vovk–Wang Incomplete-Gamma P-to-E Calibrators

`PaperLib.Statistics.Sequential.Calibrator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sequential/Calibrator.lean) · 35 public theorems · 3 definitions · 503 lines

Flags: 3 formalization caveats

This module constructs and analyzes canonical parametric families of direct and reciprocal p-to-e calibrators on top of `PaperLib.Statistics.Sequential.PVariable`:

- **Power and Shafer calibrators**: `powerPToECalibrator κ` (unit integral for all `0 < κ`, admissible on `(0, 1]`, strictly antitone on `[0, 1]` for `κ ∈ (0, 1)`, and non-calibrating for `1 < κ`) and `shaferPToECalibrator = powerPToECalibrator (1 / 2)`.
- **Vovk–Wang Beta-mixture / incomplete-gamma reciprocal calibrators**: `vovkWangRecipCalibrator κ`, exact `Beta(κ, 1)` integral representations on `(0, 1]`, strict monotonicity on `[0, 1]`, admissibility for every `0 < κ`, and elementary closed form at `κ = 1`.

**Main declarations**

- `PaperLib.ProbabilityTheory.powerPToECalibrator`, `PaperLib.ProbabilityTheory.shaferPToECalibrator`, `PaperLib.ProbabilityTheory.strictAntiOn_powerPToECalibrator`, `PaperLib.ProbabilityTheory.antitoneOn_powerPToECalibrator`, `PaperLib.ProbabilityTheory.isAdmissiblePToECalibrator_powerPToECalibrator`, `PaperLib.ProbabilityTheory.isAdmissiblePToECalibrator_shaferPToECalibrator`, `PaperLib.ProbabilityTheory.not_isPToECalibrator_powerPToECalibrator_of_gt_one`.
- `PaperLib.ProbabilityTheory.vovkWangRecipCalibrator`, `PaperLib.ProbabilityTheory.inv_vovkWangRecipCalibrator_eq_ofReal_integral`, `PaperLib.ProbabilityTheory.inv_vovkWangRecipCalibrator_eq_ofReal_integral_mul`, `PaperLib.ProbabilityTheory.strictMonoOn_vovkWangRecipCalibrator`, `PaperLib.ProbabilityTheory.isAdmissibleReciprocalCalibrator_vovkWangRecipCalibrator`, `PaperLib.ProbabilityTheory.isAdmissiblePToECalibrator_inv_vovkWangRecipCalibrator`, `PaperLib.ProbabilityTheory.vovkWangRecipCalibrator_one_left_of_mem_Ioo`.
- `PaperLib.ProbabilityTheory.exists_nontrivial_isPToECalibrator_and_not`, `PaperLib.ProbabilityTheory.exists_nontrivial_isReciprocalCalibrator_and_not`.

**Literature-linked results**

- *theorem, close match* — Admissibility and unit Lebesgue integral identities for power, Shafer, and Vovk–Wang incomplete-gamma p-to-e calibrators. (4 declarations; Vovk & Wang 2021; Shafer 2021)

**Sources**: [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Vovk & Wang 2021](https://doi.org/10.1214/20-aos2020), *E-values: Calibration, combination and applications*; [Shafer 2021](https://doi.org/10.1111/rssa.12647), *Testing by Betting: A Strategy for Statistical and Scientific Communication*


### Categorical Mode Hypotheses and Empirical Category Statistics

`PaperLib.Statistics.Sequential.CategoricalMode` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sequential/CategoricalMode.lean) · 52 public theorems · 10 definitions · 726 lines

Flags: 1 formalization caveat

This module develops probability-mass-function mode hypotheses on arbitrary (possibly countably infinite) category spaces, together with sequential empirical category counts, empirical frequencies, observed-category sets, and measurability with respect to prefix filtrations, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Attainment of positive suprema**: any nonnegative summable real family indexed by an arbitrary type `ι` has bounded range and attains its supremum whenever that supremum is strictly positive.
2. **Runner-up probability and categorical mode hypotheses**: for any `P : PMF α` on an arbitrary alphabet `α`, `P.toProbDist` is summable with total mass `1`, and relative to a reference category `r : α`, the runner-up probability `P.runnerUpProb r`, modal gap `P.modalGap r`, null hypothesis set `PMF.modeNullSet r`, and alternative hypothesis set `PMF.modeAltSet r` admit attainment and pointwise characterizations.
3. **Sequential empirical category statistics and measurability**: for an `α`-valued discrete-time process `X : ℕ → Ω → α`, the empirical counts `ProbabilityTheory.categoryCount`, empirical frequencies `ProbabilityTheory.categoryFreq`, and observed-category sets `ProbabilityTheory.observedCategories` satisfy recursion, fiberwise summation identities, partial-sum identification, and measurability with respect to `ProbabilityTheory.prefixFiltration`.
4. **Countably infinite full-support witnesses**: explicit geometric and tied-geometric distributions on `ℕ` witness both `PMF.modeAltSet 0` and `PMF.modeNullSet 0` with strictly positive point masses everywhere.

**Main definitions**

- `PMF.runnerUpProb`, `PMF.modalGap`: runner-up probability and modal gap of `P : PMF α` relative to a reference category `r : α`.
- `PMF.modeNullSet`, `PMF.modeAltSet`: composite null and alternative mode hypothesis sets on `PMF α`.
- `ProbabilityTheory.categoryCount`, `ProbabilityTheory.categoryFreq`, `ProbabilityTheory.observedCategories`: sequential empirical counts, relative frequencies, and finite sets of observed categories.

**Main results**

- `ProbabilityTheory.bddAbove_range_of_summable_nonneg`, `ProbabilityTheory.exists_eq_iSup_of_summable_nonneg`: boundedness above and attainment of a positive supremum for nonnegative summable real families.
- `PMF.summable_toProbDist`, `PMF.tsum_toProbDist`, `PMF.toProbDist_le_one`, `PMF.runnerUpProb_add_toProbDist_le_one`: summability, normalization, and top-two mass bound.
- `PMF.exists_ne_eq_runnerUpProb_of_pos`, `PMF.exists_runnerUp_ge_of_mem_modeNullSet`, `PMF.mem_modeNullSet_iff_exists_ge`, `PMF.mem_modeAltSet_iff_forall_lt`: runner-up attainment and pointwise characterizations of `PMF.modeNullSet` and `PMF.modeAltSet`.
- `ProbabilityTheory.cast_categoryCount_eq_partialSumProcess`, `ProbabilityTheory.sum_categoryCount_observedCategories`, `ProbabilityTheory.sum_categoryFreq_observedCategories`: partial-sum identification and observed-category summation identities.
- `ProbabilityTheory.measurable_categoryCount`, `ProbabilityTheory.stronglyMeasurable_categoryCount_real`, `ProbabilityTheory.stronglyMeasurable_categoryFreq`, `ProbabilityTheory.measurableSet_mem_observedCategories`: prefix-filtration measurability.
- `ProbabilityTheory.exists_nontrivial_infinite_modeAlt_and_modeNull`: countably infinite full-support witnesses for `PMF.modeAltSet 0` and `PMF.modeNullSet 0`.

**Literature-linked results**

- *theorem, related* — Supremum attainment for nonnegative summable families, modal gap characterization of categorical mode alternatives, and empirical frequency measurability. (4 declarations; Wasserman 2004)

**Sources**: [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*


### Page's CUSUM and Shiryaev–Roberts Sequential Change-Point Procedures

`PaperLib.Statistics.Sequential.ChangePoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sequential/ChangePoint.lean) · 70 public theorems · 6 definitions · 1,060 lines

This module formalizes discrete-time quickest change-point detection via Page's cumulative sum (CUSUM) and Shiryaev–Roberts (SR) procedures: additive and multiplicative CUSUM recursions `cusumProcess` and `mulCusumProcess` with alarm time `cusumStoppingTime`, the head-started Shiryaev–Roberts recursion `shiryaevRobertsProcess` with alarm time `shiryaevRobertsStoppingTime`, pathwise suffix identities and stopping-time dominance, Shiryaev–Roberts drift compensation and the Pollak–Tartakovsky ARL lower bound, Lorden's CUSUM pre-change ARL lower bound and post-change overshoot delay upper bound, logarithmic minimax calibration `h = Real.log γ` (`1 < γ`), and a nontrivial infinite-horizon Bernoulli witness on `ℕ → Bool`.

**Main declarations**

- `ProbabilityTheory.cusumProcess`, `ProbabilityTheory.mulCusumProcess`, `ProbabilityTheory.cusumStoppingTime`, `ProbabilityTheory.shiryaevRobertsProcess`, `ProbabilityTheory.shiryaevRobertsStoppingTime`.
- `ProbabilityTheory.cusumProcess_eq_sum_sub_inf'`, `ProbabilityTheory.cusumProcess_eq_sup'_sum_Ico`, `ProbabilityTheory.exp_cusumProcess_eq_mulCusumProcess`, `ProbabilityTheory.mulCusumProcess_eq_sup'_prod_Ico`, `ProbabilityTheory.shiryaevRobertsProcess_eq_add_sum_prod_Ico`, `ProbabilityTheory.mulCusumProcess_le_one_add_shiryaevRobertsProcess`, `ProbabilityTheory.shiryaevRobertsStoppingTime_le_cusumStoppingTime`.
- `ProbabilityTheory.integrable_shiryaevRobertsProcess`, `ProbabilityTheory.supermartingale_shiryaevRobertsProcess_sub_drift`, `ProbabilityTheory.martingale_shiryaevRobertsProcess_sub_drift`, `ProbabilityTheory.ofReal_sub_le_lintegral_shiryaevRobertsStoppingTime`.
- `ProbabilityTheory.ofReal_exp_le_lintegral_cusumStoppingTime`, `ProbabilityTheory.supermartingale_mul_sub_cusumProcess`, `ProbabilityTheory.lintegral_cusumStoppingTime_le_ofReal_div`, `ProbabilityTheory.integral_untopA_cusumStoppingTime_le`, `ProbabilityTheory.exists_nontrivial_cusum_arl_and_delay`.

**Literature-linked results**

- *theorem, close match* — Shiryaev–Roberts drift compensation martingale, average run length lower bounds for Shiryaev–Roberts and CUSUM stopping times, and finite-delay upper bounds. (5 declarations; Lorden 1971; Tartakovsky, Nikiforov & Basseville 2014)

**Sources**: [Tartakovsky, Nikiforov & Basseville 2014](https://doi.org/10.1201/b17279), *Sequential Analysis: Hypothesis Testing and Changepoint Detection*; [Siegmund 1985](https://doi.org/10.1007/978-1-4757-1862-1), *Sequential Analysis: Tests and Confidence Intervals*; [Page 1954](https://doi.org/10.1093/biomet/41.1-2.100), *Continuous Inspection Schemes*; [Shiryaev 1963](https://doi.org/10.1137/1108002), *On Optimum Methods in Quickest Detection Problems*; [Lorden 1971](https://doi.org/10.1214/aoms/1177693055), *Procedures for Reacting to a Change in Distribution*


### Predictable Betting, Sub-Gaussian Tilting, and Time-Uniform Confidence Sequences

`PaperLib.Statistics.Sequential.ConfidenceSequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sequential/ConfidenceSequence.lean) · 41 public theorems · 5 definitions · 737 lines

Building on `PaperLib.Statistics.Sequential.EProcess`, this module develops predictable betting wealth processes, sub-Gaussian exponential e-processes and linear boundary crossing bounds, and time-uniform confidence sequences by e-process inversion:

- **Predictable betting wealth processes**: `bettingWealthProcess X lam μ₀`, proved by two-sided predictable truncation `A_k = s ∩ {|K_n| ≤ k ∧ |λ_n| ≤ k}` and monotone convergence to form a test supermartingale (hence an e-process) under conditional sub-mean observations and nonnegative stakes, and a test martingale of unit expectation under conditionally centered observations and arbitrary signed stakes, with zero factor-boundedness assumptions.
- **Sub-Gaussian exponential e-processes and linear boundary crossing**: `subgaussianExpProcess X c lam`, its strict positivity, test-supermartingale and e-process properties under conditional `c`-sub-Gaussian moment-generating bounds, and the infinite-horizon one-sided linear boundary crossing inequality `P.real {ω | ∃ n, a + b * n ≤ ∑ k ∈ range n, X k ω} ≤ exp (-2 * a * b / c)`.
- **Time-uniform confidence sequences and running intersections**: `IsConfidenceSequence`, `eProcessConfidenceSeq` via e-process inversion, stopped coverage at arbitrary stopping times, nested tightening via `runningIntersection` without union-bound loss, and nontrivial positive and negative witnesses on `Bool`.

**Main declarations**

- `ProbabilityTheory.bettingWealthProcess`, `ProbabilityTheory.bettingWealthProcess_eq_prod`, `ProbabilityTheory.isTestSupermartingale_bettingWealthProcess`, `ProbabilityTheory.isEProcess_bettingWealthProcess`, `ProbabilityTheory.isTestMartingale_bettingWealthProcess`, `ProbabilityTheory.integral_bettingWealthProcess_eq_one`.
- `ProbabilityTheory.subgaussianExpProcess`, `ProbabilityTheory.subgaussianExpProcess_pos`, `ProbabilityTheory.isTestSupermartingale_subgaussianExpProcess`, `ProbabilityTheory.isEProcess_subgaussianExpProcess`, `ProbabilityTheory.measureReal_exists_sum_ge_le_of_condExp_exp_le_at`, `ProbabilityTheory.measureReal_exists_sum_ge_le_of_condExp_exp_le`.
- `ProbabilityTheory.IsConfidenceSequence`, `ProbabilityTheory.eProcessConfidenceSeq`, `ProbabilityTheory.isConfidenceSequence_eProcessConfidenceSeq`, `ProbabilityTheory.IsConfidenceSequence.measureReal_stoppedValue_notMem_le`, `ProbabilityTheory.measureReal_stoppedValue_notMem_eProcessConfidenceSeq_le`, `ProbabilityTheory.runningIntersection`, `ProbabilityTheory.runningIntersection_antitone`, `ProbabilityTheory.exists_notMem_runningIntersection_iff`, `ProbabilityTheory.IsConfidenceSequence.runningIntersection`.
- `ProbabilityTheory.exists_nontrivial_isConfidenceSequence_and_not`.

**Literature-linked results**

- *theorem, close match* — E-process validity of predictable betting wealth and sub-Gaussian exponential processes, linear boundary crossing inequality, and anytime-valid coverage of e-process confidence sequences and running intersections. (6 declarations; Howard, Ramdas, McAuliffe & Sekhon 2021; Robbins 1970; Ramdas, Grünwald, Vovk & Shafer 2023)

**Sources**: [Siegmund 1985](https://doi.org/10.1007/978-1-4757-1862-1), *Sequential Analysis: Tests and Confidence Intervals*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Howard, Ramdas, McAuliffe & Sekhon 2021](https://doi.org/10.1214/20-aos1991), *Time-uniform, nonparametric, nonasymptotic confidence sequences*; [Ramdas, Grünwald, Vovk & Shafer 2023](https://doi.org/10.1214/23-sts894), *Game-Theoretic Statistics and Safe Anytime-Valid Inference*; [Shafer 2021](https://doi.org/10.1111/rssa.12647), *Testing by Betting: A Strategy for Statistical and Scientific Communication*; [Robbins 1970](https://doi.org/10.1214/aoms/1177696786), *Statistical Methods Related to the Law of the Iterated Logarithm*


### Pathwise Monotonicity, Stochastic Dominance, and Asymptotic Bounds for CUSUM and Random Walks

`PaperLib.Statistics.Sequential.CusumAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sequential/CusumAsymptotics.lean) · 19 public theorems · 2 definitions · 1,113 lines

This module develops pathwise monotonicity, stochastic-order comparisons, unbounded-increment delay asymptotics, and first-passage finiteness criteria for Page's cumulative sum (CUSUM) procedure and discrete-time random walks, all proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Pathwise monotonicity**: pointwise and almost-everywhere increment inequalities `Z₁ k ω ≤ Z₂ k ω` propagate monotonically to `cusumProcess` and antitonicity to `cusumStoppingTime`.
2. **Stochastic dominance comparisons**: for independent and identically distributed sequences on `ℕ → ℝ`, first-order stochastic dominance `IsStochasticallyDominated ν₁ ν₂` reverses expected CUSUM stopping times and preserves the nonnegativity persistence probability `P {ω | ∀ n, 0 ≤ partialSumProcess _ n ω}`, characterized pathwise via suffix-sum maxima.
3. **Unbounded-increment Lorden CUSUM delay asymptotic**: for integrable i.i.d. increments with strictly positive drift `μ = ∫ Z 0 ∂P₁ > 0`, upper truncation at `M` plus dominated convergence yields `limsup_{A → ∞} E₁[τ_CUSUM(A)] / A ≤ 1 / μ` without requiring bounded increments.
4. **Positive-drift random walk persistence**: by the strong law of large numbers and block independence on infinite product spaces, an i.i.d. random walk with `∫ Z 0 ∂P > 0` remains nonnegative forever (`∀ n, 0 ≤ S_n`) with strictly positive probability.
5. **First negative passage and Kullback–Leibler truncation**: for an i.i.d. random walk whose lower-truncated increment `max (Z 0) (-M)` has negative expectation, the first strict negative passage time `firstNegPassage Z` has finite `ℝ≥0∞` expectation; this applies in particular to the log-likelihood ratio `MeasureTheory.llr Gbar F` whenever `0 < InformationTheory.klDiv Gbar F`.

**Main definitions**

- `ProbabilityTheory.firstNegPassage`: first positive time `n ≥ 1` at which `partialSumProcess Z n ω < 0` in `WithTop ℕ`.

**Main results**

- `ProbabilityTheory.cusumProcess_mono`, `ProbabilityTheory.cusumStoppingTime_anti`, `ProbabilityTheory.cusumProcess_le_of_le_ae`, `ProbabilityTheory.cusumStoppingTime_le_of_le_ae`: pointwise and almost-everywhere monotonicity of `cusumProcess` and antitonicity of `cusumStoppingTime`.
- `ProbabilityTheory.lintegral_cusumStoppingTime_le_of_isStochasticallyDominated`, `ProbabilityTheory.measure_forall_nonneg_partialSum_le_of_isStochasticallyDominated`, `ProbabilityTheory.forall_nonneg_partialSum_iff_forall_suffix_max_nonneg`: stochastic-dominance comparisons on `ℕ → ℝ` and pathwise suffix-sum characterization of persistence.
- `ProbabilityTheory.exists_bound_lintegral_cusumStoppingTime_of_integrable`, `ProbabilityTheory.eventually_toReal_lintegral_cusumStoppingTime_div_le`: Lorden's first-order CUSUM detection-delay asymptotic for integrable i.i.d. increments.
- `ProbabilityTheory.pos_measure_forall_nonneg_partialSumProcess`, `ProbabilityTheory.exists_nontrivial_positive_drift_persistence`: positive-drift random walk nonnegativity persistence and explicit Bernoulli `(3/4)` witness.
- `ProbabilityTheory.firstNegPassage_def`, `ProbabilityTheory.firstNegPassage_eq_hittingAfter`, `ProbabilityTheory.one_le_firstNegPassage`, `ProbabilityTheory.firstNegPassage_le_iff`, `ProbabilityTheory.firstNegPassage_eq_top_iff`, `ProbabilityTheory.isStoppingTime_firstNegPassage`, `ProbabilityTheory.lintegral_firstNegPassage_lt_top`: stopping-time API and finite expected first negative passage under negative lower-truncated drift.
- `ProbabilityTheory.exists_trunc_neg_of_klDiv_pos`: negative lower-truncated expectation of the log-likelihood ratio from strictly positive Kullback–Leibler divergence.

**Literature-linked results**

- *theorem, close match* — Pathwise and stochastic-order monotonicity of CUSUM stopping times, asymptotic detection delay upper bound, and positive-drift random walk persistence. (5 declarations; Lorden 1971; Tartakovsky, Nikiforov & Basseville 2014)

**Sources**: [Tartakovsky, Nikiforov & Basseville 2014](https://doi.org/10.1201/b17279), *Sequential Analysis: Hypothesis Testing and Changepoint Detection*; [Siegmund 1985](https://doi.org/10.1007/978-1-4757-1862-1), *Sequential Analysis: Tests and Confidence Intervals*; [Lorden 1971](https://doi.org/10.1214/aoms/1177693055), *Procedures for Reacting to a Change in Distribution*


### Sequential Stopping Rules for Distribution Identity and Closeness Testing

`PaperLib.Statistics.Sequential.DistributionTesting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sequential/DistributionTesting.lean) · 67 public theorems · 19 definitions · 955 lines

This module formalizes discrete-time sequential stopping rules over finite or countable alphabets, their canonical two-hypothesis hitting times `τ₁`, `τ₂`, and overall stopping time `τ = min τ₁ τ₂`, batch (fixed-sample-size) stopping rules, canonical i.i.d. one-sample and two-sample stream measures, filtration stopping-time measurability, and symmetric/asymmetric `δ`-correctness notions for identity testing, closeness testing, and equality-versus-inequality testing.

**Main declarations**

- `ProbabilityTheory.SeqStoppingRule`, `ProbabilityTheory.SeqStoppingRule.ext`, `ProbabilityTheory.SeqStoppingRule.samplePrefix`, `ProbabilityTheory.SeqStoppingRule.samplePrefix_def`, `ProbabilityTheory.SeqStoppingRule.samplePrefix_zero`, `ProbabilityTheory.SeqStoppingRule.samplePrefix_succ`, `ProbabilityTheory.SeqStoppingRule.length_samplePrefix`, `ProbabilityTheory.SeqStoppingRule.samplePrefix_eq_append_of_le`
- `ProbabilityTheory.SeqStoppingRule.hittingTime`, `ProbabilityTheory.SeqStoppingRule.hittingTime_def`, `ProbabilityTheory.SeqStoppingRule.tau1`, `ProbabilityTheory.SeqStoppingRule.tau1_def`, `ProbabilityTheory.SeqStoppingRule.tau2`, `ProbabilityTheory.SeqStoppingRule.tau2_def`, `ProbabilityTheory.SeqStoppingRule.tau`, `ProbabilityTheory.SeqStoppingRule.tau_def`, `ProbabilityTheory.SeqStoppingRule.hittingTime_le_coe_iff_of_ne_zero`, `ProbabilityTheory.SeqStoppingRule.tau1_le_coe_iff`, `ProbabilityTheory.SeqStoppingRule.tau2_le_coe_iff`, `ProbabilityTheory.SeqStoppingRule.tau_le_coe_iff`, `ProbabilityTheory.SeqStoppingRule.tau1_lt_top_iff`, `ProbabilityTheory.SeqStoppingRule.tau2_lt_top_iff`, `ProbabilityTheory.SeqStoppingRule.tau_lt_top_iff`, `ProbabilityTheory.SeqStoppingRule.tau1_eq_top_or_tau2_eq_top`, `ProbabilityTheory.SeqStoppingRule.tau2_le_tau1_iff_tau1_eq_top`, `ProbabilityTheory.SeqStoppingRule.tau1_le_tau2_iff_tau2_eq_top`, `ProbabilityTheory.SeqStoppingRule.tau1_lt_tau2_iff_tau1_lt_top`, `ProbabilityTheory.SeqStoppingRule.tau2_lt_tau1_iff_tau2_lt_top`, `ProbabilityTheory.SeqStoppingRule.tau_eq_tau1_of_tau1_lt_top`, `ProbabilityTheory.SeqStoppingRule.tau_eq_tau2_of_tau2_lt_top`, `ProbabilityTheory.SeqStoppingRule.evalTwoSample`, `ProbabilityTheory.SeqStoppingRule.evalTwoSample_def`, `ProbabilityTheory.SeqStoppingRule.evalTwoSample_absorb`
- `ProbabilityTheory.SeqStoppingRule.IsBatchRule`, `ProbabilityTheory.SeqStoppingRule.isBatchRule_def`, `ProbabilityTheory.SeqStoppingRule.ofBatchTest`, `ProbabilityTheory.SeqStoppingRule.ofBatchTest_def`, `ProbabilityTheory.SeqStoppingRule.ofBatchTest_decide_of_lt`, `ProbabilityTheory.SeqStoppingRule.ofBatchTest_decide_of_le`, `ProbabilityTheory.SeqStoppingRule.ofBatchTest_tau1`, `ProbabilityTheory.SeqStoppingRule.ofBatchTest_tau2`, `ProbabilityTheory.SeqStoppingRule.ofBatchTest_tau`, `ProbabilityTheory.SeqStoppingRule.isBatchRule_ofBatchTest`, `ProbabilityTheory.SeqStoppingRule.ofTwoSampleBatchTest`, `ProbabilityTheory.SeqStoppingRule.ofTwoSampleBatchTest_def`, `ProbabilityTheory.SeqStoppingRule.isBatchRule_ofTwoSampleBatchTest`
- `ProbabilityTheory.streamFiltration`, `ProbabilityTheory.streamFiltration_def`, `ProbabilityTheory.iidStreamMeasure`, `ProbabilityTheory.iidStreamMeasure_def`, `ProbabilityTheory.instIsProbabilityMeasure_iidStreamMeasure`, `ProbabilityTheory.iIndepFun_coord_iidStreamMeasure`, `ProbabilityTheory.map_coord_iidStreamMeasure`, `ProbabilityTheory.map_finPrefix_iidStreamMeasure`, `ProbabilityTheory.twoSampleStreamMeasure`, `ProbabilityTheory.twoSampleStreamMeasure_def`, `ProbabilityTheory.instIsProbabilityMeasure_twoSampleStreamMeasure`, `ProbabilityTheory.iIndepFun_coord_twoSampleStreamMeasure`, `ProbabilityTheory.map_coord_twoSampleStreamMeasure`, `ProbabilityTheory.SeqStoppingRule.measurableSet_decide_samplePrefix_eq`, `ProbabilityTheory.SeqStoppingRule.isStoppingTime_tau1`, `ProbabilityTheory.SeqStoppingRule.isStoppingTime_tau2`, `ProbabilityTheory.SeqStoppingRule.isStoppingTime_tau`, `ProbabilityTheory.SeqStoppingRule.measurableSet_tau1_lt_top`, `ProbabilityTheory.SeqStoppingRule.measurableSet_tau2_lt_top`, `ProbabilityTheory.SeqStoppingRule.measurableSet_tau2_le_tau1`, `ProbabilityTheory.SeqStoppingRule.measurableSet_tau1_le_tau2`, `ProbabilityTheory.SeqStoppingRule.measurableSet_tau1_lt_top_stopped`, `ProbabilityTheory.SeqStoppingRule.measurableSet_tau2_lt_top_stopped`
- `ProbabilityTheory.SeqStoppingRule.expectedTau1`, `ProbabilityTheory.SeqStoppingRule.expectedTau1_def`, `ProbabilityTheory.SeqStoppingRule.expectedTau2`, `ProbabilityTheory.SeqStoppingRule.expectedTau2_def`, `ProbabilityTheory.SeqStoppingRule.expectedTau`, `ProbabilityTheory.SeqStoppingRule.expectedTau_def`, `ProbabilityTheory.IsDeltaCorrectIdentity`, `ProbabilityTheory.isDeltaCorrectIdentity_iff`, `ProbabilityTheory.IsDeltaCorrectCloseness`, `ProbabilityTheory.isDeltaCorrectCloseness_iff`, `ProbabilityTheory.IsDeltaCorrectInequalityTest`, `ProbabilityTheory.isDeltaCorrectInequalityTest_iff`, `ProbabilityTheory.IsDeltaCorrectIdentity.one_sub_le_prob_tau1_lt_top`, `ProbabilityTheory.IsDeltaCorrectIdentity.prob_tau1_lt_top_le`, `ProbabilityTheory.IsDeltaCorrectIdentity.one_sub_le_prob_tau2_lt_top`, `ProbabilityTheory.IsDeltaCorrectIdentity.prob_tau2_lt_top_le`, `ProbabilityTheory.IsDeltaCorrectCloseness.one_sub_le_prob_tau1_lt_top`, `ProbabilityTheory.IsDeltaCorrectCloseness.prob_tau1_lt_top_le`, `ProbabilityTheory.IsDeltaCorrectCloseness.one_sub_le_prob_tau2_lt_top`, `ProbabilityTheory.IsDeltaCorrectCloseness.prob_tau2_lt_top_le`

**Literature-linked results**

- *theorem, related* — Mutual exclusivity of terminal decision hitting times and acceptance/rejection probability bounds for delta-correct sequential distribution tests. (3 declarations; Wald 1945; Tartakovsky, Nikiforov & Basseville 2014)

**Sources**: [Siegmund 1985](https://doi.org/10.1007/978-1-4757-1862-1), *Sequential Analysis: Tests and Confidence Intervals*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Wald 1945](https://doi.org/10.1214/aoms/1177731118), *Sequential Tests of Statistical Hypotheses*; [Tartakovsky, Nikiforov & Basseville 2014](https://doi.org/10.1201/b17279), *Sequential Analysis: Hypothesis Testing and Changepoint Detection*


### Conditional E-Processes, E-Detectors, and Average Run Length Control

`PaperLib.Statistics.Sequential.EDetector` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sequential/EDetector.lean) · 52 public theorems · 8 definitions · 1,270 lines

Flags: 1 formalization caveat

This module develops discrete-time conditional e-processes, conditional confidence sequences, e-detectors, and average run length (ARL) lower bounds on filtered measure and probability spaces, following the e-detector framework of Shin, Ramdas, and Rinaldo:

- **Conditional e-processes and conditional confidence sequences**: `IsConditionalEProcess` and `IsConditionalConfidenceSequence`, their definitional and projection APIs, domination closure, reduction to `IsEProcess` under probability measures, stopped-set conditional Ville tail bounds, e-process inversion into conditional confidence sequences, conversion of conditional confidence sequences into conditional e-processes via `csEProcess`, and construction of conditional e-processes from restarted nonnegative supermartingales.
- **E-detectors and sums of conditional e-processes**: `IsEDetector` and the additive aggregation `sumEDetector E n ω = ∑ m ∈ Finset.range n, E m n ω`, together with the structural theorem `isEDetector_sumEDetector` showing that summing a sequence of `m`-conditional e-processes yields an e-detector on any measure space.
- **E-detector stopping times and ARL lower bounds**: `eDetectorStoppingTime M B`, its equivalence to `MeasureTheory.hittingAfter M (Set.Ici B) 0`, stopping-time measurability, and the universal ARL lower bound `ENNReal.ofReal B ≤ ∫⁻ ω, ENat.toENNReal (eDetectorStoppingTime M B ω) ∂P` (along with real-valued and stochastic-dominance corollaries).
- **Non-vacuity and sharpness witnesses**: an infinite-horizon Bernoulli witness on `ℕ → Bool` attaining exact finite ARL equality `2 = 1 / (1 / 2)` for a sum-of-conditional-e-processes e-detector, and a finite `Bool` sharpness witness showing that summing unconditional e-processes built from unconditional level-`(1 - 1 / 2)` confidence sequences need not form an e-detector and can achieve ARL `3 / 2 < 2`.

**Main declarations**

- `ProbabilityTheory.IsConditionalEProcess`, `ProbabilityTheory.IsConditionalEProcess.isEProcess`, `ProbabilityTheory.IsConditionalEProcess.measure_inter_exists_ge_le`, `ProbabilityTheory.IsConditionalEProcess.measure_inter_exists_one_div_le`, `ProbabilityTheory.isConditionalEProcess_of_supermartingale`, `ProbabilityTheory.isConditionalEProcess_of_supermartingale_strict`.
- `ProbabilityTheory.IsConditionalConfidenceSequence`, `ProbabilityTheory.csEProcess`, `ProbabilityTheory.IsConditionalConfidenceSequence.isConditionalEProcess_csEProcess`, `ProbabilityTheory.isConditionalConfidenceSequence_eProcessConfidenceSeq`.
- `ProbabilityTheory.IsEDetector`, `ProbabilityTheory.sumEDetector`, `ProbabilityTheory.isEDetector_sumEDetector`, `ProbabilityTheory.isEDetector_sumEDetector_csEProcess`.
- `ProbabilityTheory.eDetectorStoppingTime`, `ProbabilityTheory.isStoppingTime_eDetectorStoppingTime`, `ProbabilityTheory.IsEDetector.ofReal_le_lintegral_eDetectorStoppingTime`, `ProbabilityTheory.IsEDetector.le_toReal_lintegral_eDetectorStoppingTime`, `ProbabilityTheory.IsEDetector.ofReal_le_lintegral_of_le`.
- `ProbabilityTheory.exists_nontrivial_eDetector_exact_arl`, `ProbabilityTheory.exists_nontrivial_sumEDetector_sharpness`.

**Literature-linked results**

- *theorem, close match* — Closure of e-detectors under cumulative summation over candidate change-points and universal average run length lower bound E[τ] >= B. (4 declarations; Shin, Ramdas & Rinaldo 2023)

**Sources**: [Tartakovsky, Nikiforov & Basseville 2014](https://doi.org/10.1201/b17279), *Sequential Analysis: Hypothesis Testing and Changepoint Detection*; [Siegmund 1985](https://doi.org/10.1007/978-1-4757-1862-1), *Sequential Analysis: Tests and Confidence Intervals*; [Shin, Ramdas & Rinaldo 2023](https://doi.org/10.51387/23-nejsds51), *E-detectors: A Nonparametric Framework for Sequential Change Detection*; [Ramdas, Grünwald, Vovk & Shafer 2023](https://doi.org/10.1214/23-sts894), *Game-Theoretic Statistics and Safe Anytime-Valid Inference*


### E-Variables, Test Supermartingales, and E-Processes

`PaperLib.Statistics.Sequential.EProcess` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sequential/EProcess.lean) · 68 public theorems · 7 definitions · 737 lines

This module develops the measure-theoretic foundations of game-theoretic sequential testing on filtered measure and probability spaces, building on Fatou optional stopping and Ville's maximal inequality (`PaperLib.Statistics.Sequential.Ville`):

- **E-variables, test supermartingales, test martingales, and e-processes**: canonical predicates `IsEVariable`, `IsTestSupermartingale`, `IsTestMartingale`, and `IsEProcess` (guarding `stoppedValue` at `⊤` via `{ω | τ ω ≠ ⊤}.indicator`), together with projection, congruence, domination, deterministic-time evaluation, and stopped-process stability APIs.
- **Calculus and calibration of e-variables**: reciprocal Markov tail calibration `P.real {ω | 1 / α ≤ E ω} ≤ α` (and `P {ω | 1 / α ≤ E ω} ≤ ENNReal.ofReal α`), closure under subconvex and convex combinations under arbitrary dependence, closure under conditional expectation `P[E | m]`, and closure under independent products `E₁ * E₂` without auxiliary boundedness assumptions.
- **Domination characterization and time-uniform Ville bound**: Fatou optional stopping implies that every test supermartingale—and every adapted nonnegative process coordinatewise dominated by a test supermartingale—is an e-process, and every e-process satisfies the infinite-horizon Ville bound `P.real {ω | ∃ n, 1 / α ≤ E n ω} ≤ α` via first-hitting stopping times.
- **Nontrivial witnesses**: domain-authentic positive and negative witnesses on `Bool` exhibiting tightness of reciprocal calibration and strict separation across `IsTestMartingale`, `IsTestSupermartingale`, and `IsEProcess`.

**Main declarations**

- `ProbabilityTheory.IsEVariable`, `ProbabilityTheory.IsTestSupermartingale`, `ProbabilityTheory.IsTestMartingale`, `ProbabilityTheory.IsEProcess`.
- `ProbabilityTheory.IsEVariable.measure_one_div_le`, `ProbabilityTheory.IsEVariable.measureReal_one_div_le`, `ProbabilityTheory.IsEVariable.sum_mul`, `ProbabilityTheory.IsEVariable.sum_mul_of_sum_eq_one`, `ProbabilityTheory.IsEVariable.condExp`, `ProbabilityTheory.IsEVariable.mul_of_indepFun`.
- `ProbabilityTheory.IsTestSupermartingale.isEProcess_of_le`, `ProbabilityTheory.IsTestSupermartingale.isEProcess`, `ProbabilityTheory.IsTestMartingale.isTestSupermartingale`, `ProbabilityTheory.IsTestMartingale.isEProcess`, `ProbabilityTheory.IsEProcess.isEVariable_apply`, `ProbabilityTheory.IsEProcess.measure_exists_one_div_le`, `ProbabilityTheory.IsEProcess.measureReal_exists_one_div_le`.
- `ProbabilityTheory.exists_nontrivial_isEVariable_and_not`, `ProbabilityTheory.exists_nontrivial_eProcess_hierarchy`.

**Literature-linked results**

- *theorem, close match* — Markov inequality for e-variables, inclusion of test martingales and test supermartingales in e-processes via Fatou optional stopping, Ville's anytime-valid tail bound for e-processes, and strictness of the e-process hierarchy. (5 declarations; Ramdas, Grünwald, Vovk & Shafer 2023; Shafer 2021)

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Siegmund 1985](https://doi.org/10.1007/978-1-4757-1862-1), *Sequential Analysis: Tests and Confidence Intervals*; [Ramdas, Grünwald, Vovk & Shafer 2023](https://doi.org/10.1214/23-sts894), *Game-Theoretic Statistics and Safe Anytime-Valid Inference*; [Grünwald, de Heide & Koolen 2024](https://doi.org/10.1093/jrsssb/qkae011), *Safe testing*; [Vovk & Wang 2021](https://doi.org/10.1214/20-aos2020), *E-values: Calibration, combination and applications*; [Shafer 2021](https://doi.org/10.1111/rssa.12647), *Testing by Betting: A Strategy for Statistical and Scientific Communication*


### Finite Mixtures of E-Processes and First-Decision Stopping Times

`PaperLib.Statistics.Sequential.EProcessMixture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sequential/EProcessMixture.lean) · 31 public theorems · 6 definitions · 628 lines

This module develops two general tools of sequential game-theoretic testing on filtered measure and probability spaces, building on `PaperLib.Statistics.Sequential.EProcess`:

- **Finite subconvex mixtures of test supermartingales and e-processes**: for any finite index set `s : Finset ι`, nonnegative weights `w : ι → ℝ` satisfying `∑ j ∈ s, w j ≤ 1`, and family of processes `E : ι → ℕ → Ω → ℝ`, the weighted linear combination `finsetMixtureProcess s w E n ω = ∑ j ∈ s, w j * E j n ω` preserves strong adaptedness, almost-everywhere nonnegativity, integrability, stopped values, `IsTestSupermartingale`, `IsEProcess`, and the infinite-horizon Ville maximal bound under arbitrary dependence across components.
- **First-decision stopping times and anytime-valid Type-I error control**: for any family of decision events `D : ℕ → Ω → Prop`, the first positive decision time `firstDecisionTime D ω = sInf ((Nat.cast : ℕ → WithTop ℕ) '' {t : ℕ | 1 ≤ t ∧ D t ω})` satisfies exact sublevel, finiteness, antitonicity, and attainment characterizations and is an `ℱ`-stopping time whenever each `{ω | D t ω}` (`1 ≤ t`) is `ℱ t`-measurable. Over any composite null hypothesis `ℋ₀ : Set (Measure Ω)`, anytime-valid Type-I error control `HasAnytimeTypeIControl ℋ₀ τ ε` is characterized via the supremum over `ℋ₀` and admits a three-event union bound.
- **Nontrivial witnesses**: positive and negative witnesses on `Bool` and `Fin 2` demonstrating nontrivial subconvex mixtures, failure of `IsEProcess` under super-unit weight sums, and an adapted first-decision stopping time taking both finite value `1` and `⊤`.

**Main declarations**

- `ProbabilityTheory.finsetMixtureProcess`, `ProbabilityTheory.finsetMixtureProcess_def`, `ProbabilityTheory.finsetMixtureProcess_apply`, `ProbabilityTheory.finsetMixtureProcess_empty`, `ProbabilityTheory.finsetMixtureProcess_nonneg`, `ProbabilityTheory.ae_nonneg_finsetMixtureProcess`, `ProbabilityTheory.stronglyAdapted_finsetMixtureProcess`, `ProbabilityTheory.integrable_finsetMixtureProcess`, `ProbabilityTheory.stoppedValue_finsetMixtureProcess`, `ProbabilityTheory.indicator_stoppedValue_finsetMixtureProcess`.
- `ProbabilityTheory.IsTestSupermartingale.finsetMixtureProcess`, `ProbabilityTheory.IsEProcess.finsetMixtureProcess`, `ProbabilityTheory.IsEProcess.measure_exists_one_div_le_finsetMixture`, `ProbabilityTheory.IsEProcess.measureReal_exists_one_div_le_finsetMixture`, `ProbabilityTheory.IsTestSupermartingale.measure_exists_one_div_le_finsetMixture`, `ProbabilityTheory.IsTestSupermartingale.measureReal_exists_one_div_le_finsetMixture`.
- `ProbabilityTheory.firstDecisionTime`, `ProbabilityTheory.firstDecisionTime_def`, `ProbabilityTheory.firstDecisionTime_apply`, `ProbabilityTheory.firstDecisionTime_le_iff`, `ProbabilityTheory.firstDecisionTime_ne_zero`, `ProbabilityTheory.firstDecisionTime_eq_top_iff`, `ProbabilityTheory.firstDecisionTime_ne_top_iff`, `ProbabilityTheory.firstDecisionTime_lt_top_iff`, `ProbabilityTheory.firstDecisionTime_anti`, `ProbabilityTheory.decision_of_firstDecisionTime_eq`, `ProbabilityTheory.isStoppingTime_firstDecisionTime`.
- `ProbabilityTheory.HasAnytimeTypeIControl`, `ProbabilityTheory.hasAnytimeTypeIControl_def`, `ProbabilityTheory.hasAnytimeTypeIControl_iff`, `ProbabilityTheory.hasAnytimeTypeIControl_iff_sSup_le`, `ProbabilityTheory.hasAnytimeTypeIControl_of_subset_union_three`, `ProbabilityTheory.IsEProcess.hasAnytimeTypeIControl_firstDecisionTime_finsetMixture`.
- `ProbabilityTheory.exists_nontrivial_finsetMixture_and_firstDecisionTime`.

**Literature-linked results**

- *theorem, close match* — Preservation of test supermartingales and e-processes under finite subconvex mixtures and anytime Type I error control at first-decision stopping times. (4 declarations; Ramdas, Grünwald, Vovk & Shafer 2023; Robbins 1970)

**Sources**: [Siegmund 1985](https://doi.org/10.1007/978-1-4757-1862-1), *Sequential Analysis: Tests and Confidence Intervals*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Ramdas, Grünwald, Vovk & Shafer 2023](https://doi.org/10.1214/23-sts894), *Game-Theoretic Statistics and Safe Anytime-Valid Inference*; [Vovk & Wang 2021](https://doi.org/10.1214/20-aos2020), *E-values: Calibration, combination and applications*; [Robbins 1970](https://doi.org/10.1214/aoms/1177696786), *Statistical Methods Related to the Law of the Iterated Logarithm*


### Ridge Design Precision Matrices and the Elliptical Potential Lemma

`PaperLib.Statistics.Sequential.EllipticalPotential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sequential/EllipticalPotential.lean) · 20 public theorems · 5 definitions · 497 lines

This module formalizes the sequential ridge precision update and the classical elliptical potential lemma (Abbasi-Yadkori, Pál, and Szepesvári 2011, Lemma 11; Lattimore and Szepesvári 2020, Lemma 19.4) over finite-dimensional real Euclidean spaces `EuclideanSpace ℝ ι`:

1. **Sequential ridge design precision and elliptical variance**: `ProbabilityTheory.ridgeDesignPrecision` defines $V_t = \eta I + \sigma^{-2} \sum_{s = 0}^{t - 1} x_s x_s^\top$ and `ProbabilityTheory.ellipticalVariance` defines the predictive variance $y^\top V_t^{-1} y$, establishing symmetry, positive definiteness for $\eta > 0$, nonnegativity, and the rank-one matrix determinant identity $\det(V_{t + 1}) = \det(V_t) (1 + s_t^2(x_t) / \sigma^2)$.
2. **Elliptical potential and log-determinant information gain bounds**: the elementary inequality $\min(1, u) \le 2 \log(1 + u)$ for $u \ge 0$, the AM-GM determinant-trace bound $\log(\det(V_T) / \det(V_0)) \le d \log(1 + T B^2 / (\eta \sigma^2 d))$ for feature vectors with $\|x_t\|_2 \le B$, and the elliptical potential inequality $\sum_{t = 0}^{T - 1} \min(1, s_t^2(x_t) / \sigma^2) \le 2 d \log(1 + T B^2 / (\eta \sigma^2 d))$ together with its unit-ball specialization ($B = 1$).
3. **Non-vacuity and sharpness witnesses on `Fin 2`**: a concrete non-orthogonal feature sequence witnessing strict inequality and positive potential, failure of positive definiteness at $\eta = 0$, and failure of the potential bound when the feature norm bound $B$ is dropped.

**Main declarations**

- `ProbabilityTheory.ridgeDesignPrecision`, `ProbabilityTheory.ellipticalVariance`, `ProbabilityTheory.ellipticalPotentialSum`, `ProbabilityTheory.ellipticalInformationGain`.
- `ProbabilityTheory.ridgeDesignPrecision_posDef`, `ProbabilityTheory.ellipticalVariance_nonneg`, `ProbabilityTheory.det_ridgeDesignPrecision_succ`.
- `ProbabilityTheory.min_one_le_two_mul_log_one_add`, `ProbabilityTheory.log_det_ridgeDesignPrecision_le`, `ProbabilityTheory.sum_min_one_ellipticalVariance_le`, `ProbabilityTheory.sum_min_one_ellipticalVariance_le_of_norm_le_one`.
- `ProbabilityTheory.exists_ellipticalPotential_nontrivial_witness`, `ProbabilityTheory.exists_not_posDef_ridgeDesignPrecision_zero_reg`, `ProbabilityTheory.exists_ellipticalPotential_norm_bound_sharp`.

**Literature-linked results**

- *theorem, exact match* — Rank-one determinant recursion, AM–GM log-determinant bound, and the elliptical potential lemma. (4 declarations; Lattimore & Szepesvári 2020)

**Sources**: [Lattimore & Szepesvári 2020](https://doi.org/10.1017/9781108571401), *Bandit Algorithms*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*


### Empirical Bernstein Cumulants, Dyadic Stitching, and Conditional Factorization

`PaperLib.Statistics.Sequential.EmpiricalBernstein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sequential/EmpiricalBernstein.lean) · 32 public theorems · 5 definitions · 1,049 lines

This module develops the Fan–Grama–Liu exponential cumulant bounds and fixed-range conditional empirical Bernstein inequality, the dyadic scale index and one-dimensional dyadic-stitched sub-Gaussian boundary with general peeling and multiplicative supermartingale maximal helpers, and conditional expectation factorization for finite products of conditionally independent random variables on standard Borel spaces:

- **Exponential cumulant and one-step conditional bound**: `ebCumulant`, `sq_div_two_le_ebCumulant`, `ebCumulant_le`, `exp_sub_ebCumulant_mul_sq_le`, and `condExp_exp_eb_le`.
- **Dyadic scale index, peeling helpers, and 1D stitched sub-Gaussian bound**: `dyadicScaleIndex`, dyadic sandwich and measurability lemmas, telescoping peeling helpers `log_dyadic_weight_nonneg`, `log_dyadic_weight_mono`, `tsum_ofReal_alpha_div_succ_mul_le`, `measureReal_ge_one_sub_of_peeling`, and `measure_exists_Icc_prod_ge_le`, the boundary `subgaussianStitchedBoundary`, and `measureReal_forall_Icc_sum_le_stitchedSubgaussianBound`.
- **Conditional independence and product conditional expectation**: `iCondIndepFun_comp_measurable_fst` and `condExp_prod_eq_prod_condExp_of_iCondIndepFun`.
- **Nontrivial witnesses and sharpness**: `exists_nontrivial_eb_and_stitchedSubgaussian_witness` on a non-degenerate Rademacher increment on `Bool`, and `exists_nontrivial_condExp_exp_eb_counterexample` showing that `condExp_exp_eb_le` fails when the almost-sure range bound `|X| ≤ b` is omitted.

**Main declarations**

- `ProbabilityTheory.ebCumulant`, `ProbabilityTheory.sq_div_two_le_ebCumulant`, `ProbabilityTheory.ebCumulant_le`, `ProbabilityTheory.exp_sub_ebCumulant_mul_sq_le`, `ProbabilityTheory.condExp_exp_eb_le`.
- `ProbabilityTheory.dyadicScaleIndex`, `ProbabilityTheory.tsum_ofReal_alpha_div_succ_mul_le`, `ProbabilityTheory.measureReal_ge_one_sub_of_peeling`, `ProbabilityTheory.measure_exists_Icc_prod_ge_le`, `ProbabilityTheory.subgaussianStitchedBoundary`, `ProbabilityTheory.measureReal_forall_Icc_sum_le_stitchedSubgaussianBound`.
- `ProbabilityTheory.iCondIndepFun_comp_measurable_fst`, `ProbabilityTheory.condExp_prod_eq_prod_condExp_of_iCondIndepFun`.
- `ProbabilityTheory.exists_nontrivial_eb_and_stitchedSubgaussian_witness`, `ProbabilityTheory.exists_nontrivial_condExp_exp_eb_counterexample`.

**Literature-linked results**

- *theorem, close match* — Conditional empirical Bernstein exponential supermartingale inequality, dyadic-stitched sub-Gaussian uniform boundary bound, and conditional expectation factorization under conditional independence. (4 declarations; Fan, Grama & Liu 2015; Howard, Ramdas, McAuliffe & Sekhon 2021)

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Fan, Grama & Liu 2015](https://doi.org/10.1214/ejp.v20-3496), *Exponential inequalities for martingales with applications*; [Howard, Ramdas, McAuliffe & Sekhon 2021](https://doi.org/10.1214/20-aos1991), *Time-uniform, nonparametric, nonasymptotic confidence sequences*


### Sequential Gaussian Bandit Interaction Laws, KL Chain Rule, and Minimax Regret

`PaperLib.Statistics.Sequential.GaussianBandit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sequential/GaussianBandit.lean) · 55 public theorems · 19 definitions · 1,488 lines

This module formalizes the sequential interaction model for stochastic multi-armed bandits with homoscedastic Gaussian reward noise $\mathcal{N}(f(x), \sigma^2)$ over a general measurable action space $X$:

1. **Histories and randomized policies**: `ProbabilityTheory.BanditHistory`, `ProbabilityTheory.RandomizedBanditPolicy` (with Markov kernel instances, constant policies `const`, deterministic policies `ofDet`, and measurable subset embeddings `embedSubset`).
2. **Gaussian reward kernel and sequential interaction laws**: `ProbabilityTheory.gaussianRewardKernel`, `ProbabilityTheory.banditSnocEquiv`, `ProbabilityTheory.banditStepKernel`, and `ProbabilityTheory.banditInteractionLaw` together with prefix marginalization (`banditInteractionLaw_map_init`) and subset embedding covariance (`banditInteractionLaw_embedSubset`).
3. **Kullback–Leibler divergence chain rules**: `ProbabilityTheory.klDiv_banditInteractionLaw` and `ProbabilityTheory.toReal_klDiv_banditInteractionLaw_of_bdd` expressing the KL divergence between two bandit interaction laws as the expected cumulative squared mean difference divided by $2\sigma^2$, plus joint prior-trajectory laws `ProbabilityTheory.banditJointLaw` and their KL chain rules (`klDiv_banditJointLaw_const_left`, `toReal_klDiv_banditJointLaw_zero_of_bdd`).
4. **Regret and finite-subset discretization reduction**: `ProbabilityTheory.banditPathRegret`, `ProbabilityTheory.banditExpectedRegret`, `ProbabilityTheory.banditWorstCaseRegret`, `ProbabilityTheory.banditMinimaxRegret`, and `ProbabilityTheory.banditMinimaxRegret_le_subset_add`.
5. **Two-arm Gaussian bandit witnesses**: concrete positive and negative witnesses on `Fin 2`.

**Public declarations** (extracted from source; the module docstring lists none)

`BanditHistory`, `RandomizedBanditPolicy`, `RandomizedBanditPolicy.const`, `RandomizedBanditPolicy.ofDet`, `restrictPoint`, `restrictHistory`, `liftHistory`, `RandomizedBanditPolicy.embedSubset`, `gaussianRewardKernel`, `banditSnocEquiv`, `banditStepKernel`, `banditInteractionLaw`, `banditInteractionLaw_map_init`, `banditInteractionLaw_embedSubset`, `klDiv_banditInteractionLaw`, `klDiv_banditInteractionLaw_ne_top_of_bdd`, `toReal_klDiv_banditInteractionLaw_of_bdd`, `banditInteractionKernel`, `banditJointLaw`, `klDiv_banditJointLaw_const_left`, `klDiv_banditJointLaw_zero_ne_top_of_bdd`, `toReal_klDiv_banditJointLaw_zero_of_bdd`, `integral_sub_le_mul_probTvDist`, `integral_sub_le_mul_sqrt_half_klDiv`, `integral_sub_le_mul_sqrt_one_sub_exp_klDiv`, `banditPathRegret`, `banditExpectedRegret`, `banditWorstCaseRegret`, `banditMinimaxRegret`, `banditMinimaxRegret_le_subset_add`, `exists_gaussianBandit_finTwo_witness`, `exists_gaussianBandit_finTwo_minimax_and_negative_regret_witness`

**Literature-linked results**

- *theorem, close match* — Divergence decomposition (KL chain rule) for Gaussian bandit interaction laws, Pinsker and Bretagnolle–Huber expectation-difference bounds, and subset minimax regret comparison. (4 declarations; Lattimore & Szepesvári 2020)

**Sources**: [Lattimore & Szepesvári 2020](https://doi.org/10.1017/9781108571401), *Bandit Algorithms*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Conditional E-Variable Processes and Growth-Rate Optimal E-Variables

`PaperLib.Statistics.Sequential.GrowthRateOptimality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sequential/GrowthRateOptimality.lean) · 19 public theorems · 3 definitions · 1,099 lines

This module develops discrete-time conditional e-variable processes, their running-product test supermartingales, and growth-rate optimal (GRO) e-variables on general measurable spaces:

- **Conditional e-variable processes and running products**: `IsConditionalEVariableProcess S ℱ ℋ₀` and `runningProductProcess S` (`M 0 = 1`, `M (n + 1) = M n * S n`), proved via predictable truncation and monotone convergence to form a test supermartingale (`IsTestSupermartingale`) and an e-process (`IsEProcess`) under every `P ∈ ℋ₀`, yielding time-uniform Ville error control `P.real {ω | ∃ n, 1 / α ≤ runningProductProcess S n ω} ≤ α`.
- **Growth-rate optimal (GRO) e-variables**: `IsGROEVariable E ℋ₀ Q`, maximizing `∫ ω, log (E ω) ∂Q` among all e-variables valid across a composite null `ℋ₀`.
- **Likelihood-ratio optimality, uniqueness, variational RIPr, and i.i.d. products**:
- `isGROEVariable_of_likelihoodRatio_finset` and `isGROEVariable_of_likelihoodRatio`: whenever a likelihood ratio `q / p_W` against a finite convex combination `p_W` of null densities is an e-variable across `ℋ₀`, it is `Q`-GRO and unique `Q`-almost everywhere.
- `isEVariable_of_ripr_minimizer`: if `p₀` minimizes Kullback–Leibler divergence `∫ q log(q / p)` over a convex class `ℋ₀` of densities, then `q / p₀` is an e-variable across `ℋ₀`.
- `isGROEVariable_pi`: under i.i.d. product sampling on `Fin m → Ω`, the coordinatewise product of single-step likelihood-ratio e-variables is `Q^{⊗ m}`-GRO.
- **Nontrivial witness**: `exists_nontrivial_gro_eVariable_bool` on `Bool` with distinct Bernoulli null and alternative distributions.

**Main declarations**

- `ProbabilityTheory.IsConditionalEVariableProcess`, `ProbabilityTheory.runningProductProcess`, `ProbabilityTheory.runningProductProcess_eq_prod`.
- `ProbabilityTheory.isTestSupermartingale_runningProductProcess`, `ProbabilityTheory.isEProcess_runningProductProcess`, `ProbabilityTheory.isEVariable_runningProductProcess`, `ProbabilityTheory.measureReal_exists_one_div_le_runningProductProcess`.
- `ProbabilityTheory.IsGROEVariable`, `ProbabilityTheory.isGROEVariable_of_likelihoodRatio_finset`, `ProbabilityTheory.isGROEVariable_of_likelihoodRatio`, `ProbabilityTheory.isEVariable_of_ripr_minimizer`, `ProbabilityTheory.isGROEVariable_pi`.
- `ProbabilityTheory.exists_nontrivial_gro_eVariable_bool`.

**Literature-linked results**

- *theorem, close match* — Test supermartingale property of running products, likelihood-ratio GRO optimality for simple nulls, reverse information projection (RIPr) duality, and product factorization of GRO e-variables. (5 declarations; Grünwald, de Heide & Koolen 2024; Shafer 2021)

**Sources**: [Ramdas, Grünwald, Vovk & Shafer 2023](https://doi.org/10.1214/23-sts894), *Game-Theoretic Statistics and Safe Anytime-Valid Inference*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Grünwald, de Heide & Koolen 2024](https://doi.org/10.1093/jrsssb/qkae011), *Safe testing*; [Shafer 2021](https://doi.org/10.1111/rssa.12647), *Testing by Betting: A Strategy for Statistical and Scientific Communication*


### Binary KL Divergence and the Wald–Hoeffding Sample-Size Lower Bound

`PaperLib.Statistics.Sequential.InformationBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sequential/InformationBound.lean) · 23 public theorems · 3 definitions · 989 lines

Flags: 1 formalization caveat

This module develops `InformationTheory.binaryKLDiv`, its event data-processing inequality against `InformationTheory.klDiv` (`\label{prop:binary_kl_divergence}`), and the Wald–Hoeffding information lower bound on the expected sample size of sequential procedures (`\label{thm:wald_hoeffding_sample_size_bound}`), together with an active `[Nontrivial]` witness on `ℕ → Bool`.

**Main declarations**

- `InformationTheory.binaryKLDiv`, `InformationTheory.binaryKLDiv_eq_add_mul_klFun`, `InformationTheory.binaryKLDiv_nonneg`, `InformationTheory.binaryKLDiv_eq_zero_iff`, `InformationTheory.convexOn_binaryKLDiv_right`, `InformationTheory.ofReal_binaryKLDiv_measureReal_le_klDiv`, `InformationTheory.binaryKLDiv_measureReal_le_toReal_klDiv`.
- `ProbabilityTheory.binaryKLDiv_le_toReal_lintegral_mul_toReal_klDiv`, `ProbabilityTheory.binaryKLDiv_le_toReal_lintegral_mul_integral_llr`, `ProbabilityTheory.ofReal_binaryKLDiv_le_lintegral_mul_klDiv`, `ProbabilityTheory.div_toReal_klDiv_le_toReal_lintegral`, `ProbabilityTheory.exists_nontrivial_wald_hoeffding_witness`.

**Literature-linked results**

- *theorem, close match* — Event data-processing inequality for binary KL divergence and the Wald–Hoeffding–Kaufmann information lower bound on expected stopping time. (4 declarations; Wald 1945; Kaufmann, Cappé & Garivier 2016; Siegmund 1985)

**Sources**: [Siegmund 1985](https://doi.org/10.1007/978-1-4757-1862-1), *Sequential Analysis: Tests and Confidence Intervals*; [Tartakovsky, Nikiforov & Basseville 2014](https://doi.org/10.1201/b17279), *Sequential Analysis: Hypothesis Testing and Changepoint Detection*; [Wald 1945](https://doi.org/10.1214/aoms/1177731118), *Sequential Tests of Statistical Hypotheses*; [Kaufmann, Cappé & Garivier 2016](https://doi.org/10.5555/2946645.2946646), *On the complexity of best-arm identification in multi-armed bandit models*


### Inverse Binomial Estimators of Odds and Log Odds

`PaperLib.Statistics.Sequential.InverseBinomialOdds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sequential/InverseBinomialOdds.lean) · 28 public theorems · 8 definitions · 1,460 lines

Given independent inverse binomial (negative binomial) failure counts drawn from Bernoulli trials with success probability `p ∈ (0, 1)` and complementary probability `1 - p`, this module develops, under standard Lean axioms, unbiased point estimators of the odds `p / (1 - p)` and log odds `log (p / (1 - p))` together with exact reciprocal and harmonic negative-binomial moment identities and sharp relative-variance and variance bounds:

- `ibsOddsEstimator` and `ibsOddsEstimatorTrials`: the unbiased inverse-binomial estimator of `p / (1 - p)` from failure counts `(k₁, k₂)` under shape pair `(r + 1, r - 1)` (or total trial counts `(v₁, v₂)`), with `L²` integrability, unbiasedness, positivity of variance, and tight relative-variance bound `< (1 / (r - 1)) * (1 - p(1 - p) / (r - 1 + 2p)) < 1 / (r - 1)`.
- `ibsLogOddsEstimator`, `ibsLogOddsEstimatorTrials`, and `ibsLogOddsVarBound`: the harmonic-number unbiased estimator `-H_{r - 1 + k₁} + H_{r - 1 + k₂}` of `log (p / (1 - p))` under shape pair `(r, r)`, with `L²` integrability, unbiasedness, positivity of variance, and tight variance bound `< ibsLogOddsVarBound r p < 1 / (r - 5 / 4)`.
- Core negative-binomial reciprocal and harmonic moment theorems on `TauCeti.Probability.negativeBinomialMeasure`: `integral_inv_add_negativeBinomialMeasure`, `integral_sq_inv_add_negativeBinomialMeasure_lt`, `integral_harmonic_add_negativeBinomialMeasure`, and `variance_harmonic_add_negativeBinomialMeasure_add_lt`.

**Main declarations**

- `ProbabilityTheory.ibsOddsEstimator`, `ProbabilityTheory.ibsOddsEstimatorTrials`, `ProbabilityTheory.ibsLogOddsEstimator`, `ProbabilityTheory.ibsLogOddsEstimatorTrials`, `ProbabilityTheory.ibsLogOddsVarBound`.
- `ProbabilityTheory.integral_inv_add_negativeBinomialMeasure`, `ProbabilityTheory.integral_sq_inv_add_negativeBinomialMeasure_lt`, `ProbabilityTheory.integral_harmonic_add_negativeBinomialMeasure`, `ProbabilityTheory.variance_harmonic_add_negativeBinomialMeasure_add_lt`.
- `ProbabilityTheory.memLp_ibsOddsEstimator`, `ProbabilityTheory.integral_ibsOddsEstimator`, `ProbabilityTheory.variance_ibsOddsEstimator_pos`, `ProbabilityTheory.variance_ibsOddsEstimator_div_sq_lt`, `ProbabilityTheory.variance_ibsOddsEstimator_div_sq_le`, `ProbabilityTheory.variance_ibsOddsEstimator_div_sq_lt_inv_sub_one`.
- `ProbabilityTheory.memLp_ibsLogOddsEstimator`, `ProbabilityTheory.integral_ibsLogOddsEstimator`, `ProbabilityTheory.variance_ibsLogOddsEstimator_pos`, `ProbabilityTheory.variance_ibsLogOddsEstimator_lt`, `ProbabilityTheory.ibsLogOddsVarBound_lt_inv_sub`, `ProbabilityTheory.variance_ibsLogOddsEstimator_lt_inv_sub`.

**Literature-linked results**

- *theorem, close match* — Exact reciprocal and harmonic negative-binomial moment identities, unbiasedness of inverse-binomial odds and log-odds estimators, and sharp relative-variance and variance bounds. (6 declarations; Haldane 1945; Lehmann & Casella 1998)

**Sources**: [Lehmann & Casella 1998](https://doi.org/10.1007/b98854), *Theory of Point Estimation*; [Siegmund 1985](https://doi.org/10.1007/978-1-4757-1862-1), *Sequential Analysis: Tests and Confidence Intervals*; [Haldane 1945](https://doi.org/10.1093/biomet/33.3.222), *On a Method of Estimating Frequencies*


### Conditional Lebesgue Expectation Extensions, Conditional Doob Inequalities, and Lai's Lower Bound

`PaperLib.Statistics.Sequential.LaiLowerBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sequential/LaiLowerBound.lean) · 22 public theorems · 1 definitions · 1,144 lines

This module develops three reusable components for sequential change-point detection and martingale analysis, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Conditional Lebesgue expectation (`MeasureTheory.condLExp`) extensions**: pull-out property for sub-`σ`-algebra measurable multipliers (`PaperLib.MeasureTheory.condLExp_mul_of_measurable_left`), indicator pull-out, tower identity (`PaperLib.MeasureTheory.condLExp_condLExp`), monotone convergence (`PaperLib.MeasureTheory.condLExp_iSup`), essential-supremum characterization (`PaperLib.MeasureTheory.essSup_condLExp_le_iff`), conditional Markov inequality, and bridge to Bochner conditional expectation (`PaperLib.MeasureTheory.condLExp_ofReal_ae_eq_ofReal_condExp`).
2. **Conditional Doob maximal inequalities**: restriction of discrete submartingales to initial `σ`-algebra events (`PaperLib.MeasureTheory.Submartingale.restrict_measure`), square submartingales of `L²` martingales (`PaperLib.MeasureTheory.Martingale.sq_submartingale`), conditional Doob `L¹` and `L²` maximal inequalities on `ℱ 0`, and orthogonal-increment second-moment bounds.
3. **Lai's (1998) minimax Lorden delay lower bound**: the extended-nonnegative conditional Lorden delay `PaperLib.ProbabilityTheory.lordenDelay`, its monotonicity and set-integral interface, and Lai's asymptotic lower bound `PaperLib.ProbabilityTheory.lai_lorden_delay_lower_bound` (`log γ / I` to first asymptotic order).

**Main definitions**

- `PaperLib.ProbabilityTheory.lordenDelay`: Lorden's minimax worst-case conditional expected detection delay in `ℝ≥0∞`.

**Main results**

- `PaperLib.MeasureTheory.condLExp_mul_of_measurable_left`, `PaperLib.MeasureTheory.condLExp_indicator_mul`, `PaperLib.MeasureTheory.condLExp_condLExp`, `PaperLib.MeasureTheory.condLExp_iSup`, `PaperLib.MeasureTheory.ae_condLExp_le_iff`, `PaperLib.MeasureTheory.essSup_condLExp_le_iff`, `PaperLib.MeasureTheory.le_essSup_condLExp`, `PaperLib.MeasureTheory.mul_condLExp_indicator_le`, `PaperLib.MeasureTheory.condLExp_ofReal_ae_eq_ofReal_condExp`.
- `PaperLib.MeasureTheory.Submartingale.restrict_measure`, `PaperLib.MeasureTheory.Martingale.condExp_sq_eq_add_condExp_sub_sq`, `PaperLib.MeasureTheory.Martingale.sq_submartingale`, `PaperLib.MeasureTheory.Submartingale.ae_condExp_partialSups_ge_le`, `PaperLib.MeasureTheory.Martingale.ae_condExp_partialSups_sq_ge_le`, `PaperLib.MeasureTheory.Martingale.condExp_sq_le_mul_of_condExp_sub_sq_le`.
- `PaperLib.ProbabilityTheory.lordenDelay_def`, `PaperLib.ProbabilityTheory.essSup_condLExp_le_lordenDelay`, `PaperLib.ProbabilityTheory.lordenDelay_le_iff`, `PaperLib.ProbabilityTheory.lordenDelay_mono`, `PaperLib.ProbabilityTheory.setLIntegral_sub_le_lordenDelay_mul`, `PaperLib.ProbabilityTheory.lordenDelay_zero_measure`, `PaperLib.ProbabilityTheory.lai_lorden_delay_lower_bound`.

**Literature-linked results**

- *theorem, close match* — Conditional Doob submartingale maximal inequalities and Lai's (1998) minimax lower bound on Lorden's detection delay. (3 declarations; Lai 1998; Tartakovsky, Nikiforov & Basseville 2014)

**Sources**: [Tartakovsky, Nikiforov & Basseville 2014](https://doi.org/10.1201/b17279), *Sequential Analysis: Hypothesis Testing and Changepoint Detection*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Lorden 1971](https://doi.org/10.1214/aoms/1177693055), *Procedures for Reacting to a Change in Distribution*; [Lai 1998](https://doi.org/10.1109/18.737522), *Information bounds and quick detection of parameter changes in stochastic systems*


### Wald's Sequential Probability Ratio Test and Stein's Exponential Termination

`PaperLib.Statistics.Sequential.LikelihoodRatioTest` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sequential/LikelihoodRatioTest.lean) · 42 public theorems · 7 definitions · 991 lines

This module formalizes Abraham Wald's two-threshold Sequential Probability Ratio Test (SPRT) and Charles Stein's exponential termination theorem for cumulative i.i.d. random walks:

- **SPRT stopping times and events** (`\label{def:sprt_stopping_decision}`): `sprtStoppingTime`, `sprtRejectSet`, `sprtAcceptSet`, and `logSprtStoppingTime`, hitting-time and exponential bridges, disjointness, finite-horizon partition, and `ℱ_τ`-measurability.
- **Wald's SPRT error bounds** (`\label{thm:wald_sprt_error_bounds}`): stopped likelihood-ratio set integrals on `ℱ_τ`, `condRNProcess` bridge, universal error chains, linear threshold bounds, almost-sure termination identities, and two-sided bounded-overshoot converse bounds.
- **Stein's exponential termination** (`\label{thm:stein_sprt_exponential_termination}`): geometric block tails, finite `ℝ≥0∞` expectation, almost-sure termination, finite moments of all orders `p : ℕ`, and an active `[Nontrivial]` witness on `ℕ → Bool`.

**Main declarations**

- `sprtStoppingTime`, `sprtRejectSet`, `sprtAcceptSet`, `logSprtStoppingTime`: SPRT stopping times and terminal events (`isStoppingTime_sprtStoppingTime`, `measurableSet_sprtRejectSet`, `measurableSet_sprtAcceptSet`, `logSprtStoppingTime_eq_sprtStoppingTime`).
- `setIntegral_stoppedValue_eq_measureReal`, `condRNProcess_likelihoodRatio_props`, `wald_sprt_reject_bounds`, `wald_sprt_accept_bounds`, `wald_sprt_overshoot_bounds`, `wald_sprt_overshoot_bounds_of_forall`: Wald's universal and bounded-overshoot SPRT bounds.
- `exists_block_tail_logSprtStoppingTime`, `lintegral_logSprtStoppingTime_lt_top`, `measure_logSprtStoppingTime_lt_top_eq_one`, `integrable_untopA_logSprtStoppingTime_pow`, `exists_nontrivial_sprt_and_stein_witness`: Stein's termination and `[Nontrivial]` witness.

**Literature-linked results**

- *theorem, exact match* — Wald's SPRT error-probability and bounded-overshoot inequalities together with Stein's (1946) exponential termination theorem. (4 declarations; Wald 1945; Stein 1946)

**Sources**: [Siegmund 1985](https://doi.org/10.1007/978-1-4757-1862-1), *Sequential Analysis: Tests and Confidence Intervals*; [Tartakovsky, Nikiforov & Basseville 2014](https://doi.org/10.1201/b17279), *Sequential Analysis: Hypothesis Testing and Changepoint Detection*; [Wald 1945](https://doi.org/10.1214/aoms/1177731118), *Sequential Tests of Statistical Hypotheses*; [Stein 1946](https://doi.org/10.1214/aoms/1177730890), *A Note on Cumulative Sums*


### Siegmund–Yakir Localization, Gaussian Overshoot Integrals, and Chi-Squared Saddlepoint Prefactors

`PaperLib.Statistics.Sequential.Localization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sequential/Localization.lean) · 42 public theorems · 3 definitions · 852 lines

This module provides reusable analytic and measure-theoretic infrastructure for change-of-measure boundary-crossing approximations:

1. **Finite-index Siegmund–Yakir localization** (`PaperLib.ProbabilityTheory.localMaxLogLik`, `PaperLib.ProbabilityTheory.localMaxRatio`, `PaperLib.ProbabilityTheory.localSumRatio`, `PaperLib.ProbabilityTheory.measureReal_localMaxLogLik_ge_eq_sum_integral`, `PaperLib.ProbabilityTheory.measureReal_localMaxLogLik_gt_eq_sum_integral`, `PaperLib.ProbabilityTheory.measureReal_localMax_ge_eq_sum_integral_of_affine`, `PaperLib.ProbabilityTheory.measureReal_localMax_gt_eq_sum_integral_of_affine`): exact change-of-measure identities decomposing the crossing probability of a finite maximum of log-likelihood ratios into a sum of localized expectations under exponentially tilted measures, plus a concrete Gaussian witness on `Fin 2 → ℝ`.
2. **Gaussian overshoot integrals and shifted-mean integrals** (`PaperLib.ProbabilityTheory.setIntegral_Ici_exp_neg_gaussianReal`, `PaperLib.ProbabilityTheory.setIntegral_Ici_exp_neg_gaussianReal_zero`, `PaperLib.ProbabilityTheory.tendsto_mul_setIntegral_Ici_exp_neg_gaussianReal_zero`, `PaperLib.ProbabilityTheory.integral_inv_mul_gaussianPDFReal_affine`): exact evaluation of $\int_0^\infty e^{-x}\,\mathrm{d}\mathcal{N}(m, \sigma^2)(x)$ in terms of `ProbabilityTheory.gaussianQ` and `ProbabilityTheory.millsRatio`, the large-variance limit $\sigma \int_0^\infty e^{-x}\,\mathrm{d}\mathcal{N}(0, \sigma^2)(x) \to (2\pi)^{-1/2}$, and the affine-argument Gaussian density integral $\int_{\mathbb{R}} \sigma^{-1} \phi((ax - c) / \sigma)\,\mathrm{d}x = a^{-1}$.
3. **Chi-squared saddlepoint prefactor and Stirling asymptotics** (`PaperLib.ProbabilityTheory.chisq_saddlepoint_prefactor_eq`, `PaperLib.ProbabilityTheory.tendsto_gamma_div_stirling_atTop`, `PaperLib.ProbabilityTheory.tendsto_gamma_nat_div_stirling_atTop`, `PaperLib.ProbabilityTheory.tendsto_gamma_half_nat_div_stirling_atTop`, `PaperLib.ProbabilityTheory.chisq_prefactor_one_eq_two_mul_gaussianPDFReal`): exact algebraic equivalence between the tilted exponential-family prefactor and the Stirling-approximated chi-squared prefactor, Stirling ratio convergence for `Real.Gamma` along real arguments as well as integer and half-integer sequences, and the exact $N = 1$ reduction to the two-sided standard Gaussian density.

**Main declarations**

- `PaperLib.ProbabilityTheory.localMaxLogLik`, `PaperLib.ProbabilityTheory.localMaxLogLik_def`, `PaperLib.ProbabilityTheory.localMaxRatio`, `PaperLib.ProbabilityTheory.localMaxRatio_def`, `PaperLib.ProbabilityTheory.localSumRatio`, `PaperLib.ProbabilityTheory.localSumRatio_def`.
- `PaperLib.ProbabilityTheory.localMaxRatio_eq_exp_sub`, `PaperLib.ProbabilityTheory.log_localMaxRatio_eq_sub`, `PaperLib.ProbabilityTheory.one_le_localMaxRatio`, `PaperLib.ProbabilityTheory.localMaxRatio_pos`, `PaperLib.ProbabilityTheory.localSumRatio_pos`, `PaperLib.ProbabilityTheory.localMaxRatio_le_localSumRatio`, `PaperLib.ProbabilityTheory.localMaxRatio_div_localSumRatio_pos`, `PaperLib.ProbabilityTheory.localMaxRatio_div_localSumRatio_le_one`, `PaperLib.ProbabilityTheory.localMaxLogLik_ge_iff`, `PaperLib.ProbabilityTheory.localMaxLogLik_gt_iff`, `PaperLib.ProbabilityTheory.sum_exp_div_sum_exp_eq_one`, `PaperLib.ProbabilityTheory.inv_sum_exp_eq_exp_neg_mul_ratio`.
- `PaperLib.ProbabilityTheory.measureReal_localMaxLogLik_ge_eq_sum_integral`, `PaperLib.ProbabilityTheory.measureReal_localMaxLogLik_gt_eq_sum_integral`, `PaperLib.ProbabilityTheory.measureReal_localMax_ge_eq_sum_integral_of_affine`, `PaperLib.ProbabilityTheory.measureReal_localMax_gt_eq_sum_integral_of_affine`, `PaperLib.ProbabilityTheory.measureReal_localMaxLogLik_ge_eq_sum_integral_finTwo_gaussian`.
- `PaperLib.ProbabilityTheory.setIntegral_Ici_exp_neg_gaussianReal`, `PaperLib.ProbabilityTheory.setIntegral_Ici_exp_neg_gaussianReal_zero`, `PaperLib.ProbabilityTheory.tendsto_mul_setIntegral_Ici_exp_neg_gaussianReal_zero`, `PaperLib.ProbabilityTheory.integral_inv_mul_gaussianPDFReal_affine`.
- `PaperLib.ProbabilityTheory.chisq_saddlepoint_prefactor_eq`, `PaperLib.ProbabilityTheory.tendsto_gamma_div_stirling_atTop`, `PaperLib.ProbabilityTheory.tendsto_gamma_nat_div_stirling_atTop`, `PaperLib.ProbabilityTheory.tendsto_gamma_half_nat_div_stirling_atTop`, `PaperLib.ProbabilityTheory.chisq_prefactor_one_eq_two_mul_gaussianPDFReal`.

**Literature-linked results**

- *theorem, close match* — Exact Siegmund-Yakir change-of-measure identities for finite-maximum crossing probabilities, Gaussian overshoot integral evaluations, and Stirling chi-squared saddlepoint prefactor asymptotics. (42 declarations; Siegmund & Yakir 2000)

**Sources**: [Siegmund & Yakir 2000](https://doi.org/10.2307/3318574), *Tail Probabilities for the Null Distribution of Scanning Statistics*; [Siegmund 1985](https://doi.org/10.1007/978-1-4757-1862-1), *Sequential Analysis: Tests and Confidence Intervals*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*


### Lorden's Excess-Over-the-Boundary Inequality and Asymptotic Stopping Ratios

`PaperLib.Statistics.Sequential.LordenOvershoot` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sequential/LordenOvershoot.lean) · 46 public theorems · 4 definitions · 1,337 lines

This module formalizes Gary Lorden's (1970) excess-over-the-boundary theorem for random walks with positive drift and its consequences for one-sided sequential first-passage times and Page's cumulative sum (CUSUM) stopping rule.

**Main declarations**

- `ProbabilityTheory.cusumPosStoppingTime`, `ProbabilityTheory.firstPassageTime`, `ProbabilityTheory.strictFirstPassageTime`.
- `ProbabilityTheory.cusumPosStoppingTime_le_firstPassageTime`, `ProbabilityTheory.firstPassageTime_le_strictFirstPassageTime`.
- `ProbabilityTheory.lintegral_strictFirstPassageTime_ne_top`, `ProbabilityTheory.lintegral_firstPassageTime_ne_top`, `ProbabilityTheory.lintegral_cusumPosStoppingTime_ne_top`, `ProbabilityTheory.integral_untopA_cusumPosStoppingTime_le_of_min_pos`, `ProbabilityTheory.exists_linear_bound_integral_untopA_cusumPosStoppingTime`.
- `ProbabilityTheory.integral_overshoot_strictFirstPassageTime_le`, `ProbabilityTheory.integral_untopA_strictFirstPassageTime_le`, `ProbabilityTheory.integral_untopA_firstPassageTime_le`, `ProbabilityTheory.integral_untopA_cusumPosStoppingTime_le`, `ProbabilityTheory.integral_overshoot_firstPassageTime_le`, `ProbabilityTheory.integral_overshoot_cusumPosStoppingTime_le`.
- `ProbabilityTheory.tendsto_integral_cusumPosStoppingTime_div`, `ProbabilityTheory.tendsto_integral_cusumStoppingTime_div`.

**Literature-linked results**

- *theorem, exact match* — Lorden's (1970) non-asymptotic excess-over-the-boundary inequality and first-order asymptotic expected stopping-time ratio for CUSUM. (4 declarations; Lorden 1970; Lorden 1971)

**Sources**: [Siegmund 1985](https://doi.org/10.1007/978-1-4757-1862-1), *Sequential Analysis: Tests and Confidence Intervals*; [Tartakovsky, Nikiforov & Basseville 2014](https://doi.org/10.1201/b17279), *Sequential Analysis: Hypothesis Testing and Changepoint Detection*; [Lorden 1970](https://doi.org/10.1214/aoms/1177697092), *On Excess Over the Boundary*; [Page 1954](https://doi.org/10.1093/biomet/41.1-2.100), *Continuous Inspection Schemes*; [Lorden 1971](https://doi.org/10.1214/aoms/1177693055), *Procedures for Reacting to a Change in Distribution*


### Martingale Conditional-Density Maximum Likelihood Bounds

`PaperLib.Statistics.Sequential.MartingaleMLE` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sequential/MartingaleMLE.lean) · 35 public theorems · 4 definitions · 1,419 lines

Flags: 1 formalization caveat

This module develops finite-sample concentration bounds for conditional-density maximum likelihood estimation under both adapted sequential sampling and independent identically distributed sampling (Zhang, *Annals of Statistics* 34(5) (2006), 2180–2217; van de Geer, *Empirical Processes in M-Estimation* (2000); Agarwal, Kakade, Krishnamurthy, and Sun, *Advances in Neural Information Processing Systems* 33 (2020), 20095–20107), proved under standard Lean axioms:

1. **Conditional density `L¹` and squared Hellinger distances**: `ProbabilityTheory.condDensityL1Dist`, `ProbabilityTheory.condDensityHellingerSq`, and the totalization-guarded half-density likelihood ratio `ProbabilityTheory.condDensityHalfRatio`, together with symmetry, nonnegativity, triangle inequality, joint-measurability stability over `σ`-finite outcome spaces, and consistency with `InformationTheory.hellingerSq` on weighted measures `ν.withDensity (ENNReal.ofReal ∘ f x)`.
2. **Hellinger affinity identity and `L¹`–Hellinger Cauchy–Schwarz inequality**: for probability densities `f x` and `g x` with respect to `ν`, the exact affinity relation `∫ y, √(f x y * g x y) ∂ν = 1 - (1 / 2) * condDensityHellingerSq ν f g x`, exponential bound `∫ y, √(f x y * g x y) ∂ν ≤ exp (-(1 / 2) * condDensityHellingerSq ν f g x)`, and quadratic comparison `condDensityL1Dist ν f g x ^ 2 ≤ 4 * condDensityHellingerSq ν f g x`.
3. **Sequential Hellinger exponential expectation bound**: inductive conditional-expectation decoupling showing that the cumulative Hellinger-tilted half-likelihood ratio has expectation at most `1` along any adapted context-outcome process without requiring strict positivity of candidate or ground-truth densities.
4. **Sequential and i.i.d. conditional-density MLE generalization bounds**: high-probability `2 log (|F| / δ)` cumulative squared Hellinger bounds and `8 log (|F| / δ)` cumulative squared `L¹` bounds under both multiplicative likelihood dominance and additive log-likelihood dominance, together with `O(log (|F| / δ) / N)` i.i.d. specializations.
5. **Non-vacuity and misspecification sharpness witnesses**: a genuine conditional Bernoulli family on `Bool` with strictly positive `L¹` separation satisfying all sequential MLE hypotheses, and a misspecified witness (`fStar ∉ F`) whose squared `L¹` risk stays bounded below by `1 / 4` so the `O(1 / N)` rate fails with probability `1`.

**Main declarations**

- `ProbabilityTheory.condDensityL1Dist`, `ProbabilityTheory.condDensityHellingerSq`, `ProbabilityTheory.condDensityHalfRatio`.
- `ProbabilityTheory.condDensityHellingerSq_eq_hellingerSq_withDensity`, `ProbabilityTheory.integral_sqrt_mul_eq_one_sub_half_condDensityHellingerSq`, `ProbabilityTheory.integral_sqrt_mul_le_exp_neg_half_condDensityHellingerSq`, `ProbabilityTheory.sq_condDensityL1Dist_le_four_mul_condDensityHellingerSq`, `ProbabilityTheory.div_eight_sq_condDensityL1Dist_le_half_condDensityHellingerSq`.
- `ProbabilityTheory.integral_prod_condDensityHalfRatio_mul_exp_le_one`.
- `ProbabilityTheory.seq_condHellingerSq_le_two_mul_log_div_of_likelihood_le`, `ProbabilityTheory.seq_condL1Sq_le_eight_mul_log_div_of_likelihood_le`, `ProbabilityTheory.seq_condHellingerSq_le_two_mul_log_div_of_log_likelihood_le`, `ProbabilityTheory.seq_condL1Sq_le_eight_mul_log_div_of_log_likelihood_le`, `ProbabilityTheory.seq_condL1Sq_le_eight_mul_log_div_of_mle`.
- `ProbabilityTheory.iid_condHellingerSq_le_two_mul_log_div_of_likelihood_le`, `ProbabilityTheory.iid_condL1Sq_le_eight_mul_log_div_of_likelihood_le`, `ProbabilityTheory.iid_condL1Sq_le_eight_mul_log_div_of_log_likelihood_le`, `ProbabilityTheory.iid_condL1Sq_le_eight_mul_log_div_of_mle`.
- `ProbabilityTheory.exists_nontrivial_condDensity_bernoulli_family`, `ProbabilityTheory.exists_misspecified_mle_condDensityL1Dist_lower_bound`.

**Literature-linked results**

- *theorem, close match* — Martingale Hellinger-affinity exponential inequality and finite-sample conditional Hellinger and L1 risk bounds for adapted sequential and i.i.d. maximum likelihood estimators. (4 declarations; Zhang 2006; van de Geer 2000)

**Sources**: [van de Geer 2000](https://openalex.org/W2089075540), *Empirical Processes in M-Estimation*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Zhang 2006](https://doi.org/10.1214/009053606000000704), *From ɛ-entropy to KL-entropy: Analysis of minimum information complexity density estimation*


### Observable Anytime-Valid Envelopes and Recursive Envelope Induction

`PaperLib.Statistics.Sequential.ObservableEnvelope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sequential/ObservableEnvelope.lean) · 73 public theorems · 17 definitions · 1,164 lines

Flags: 2 formalization caveats

Building on `PaperLib.Statistics.Sequential.StitchedBoundary` and `TauCeti.Analysis.SpecialFunctions.IncompleteGamma.Basic`, this module develops paper-independent observable anytime-valid boundary operators, closed-form explicit boundary functions, gamma-exponential mixture envelope helpers, and the deterministic and probabilistic recursive envelope induction principle under standard Lean axioms:

- **Observable cumulant and boundary operators**: `obsCumulant`, the continuous mixture boundary `obsMixBoundary`, the discrete mixture boundary `obsDmBoundary`, the stitching boundary `obsStitchBoundary`, and the product-betting boundary `obsBetBoundary`, parameterized by an arbitrary scale domain `dom : Set ℝ` so both variance-dependent and deterministic domains are uniformly covered.
- **Closed-form anytime-valid boundaries**: `closedFormNormalMix`, `closedFormQ`, `closedFormSubGaussStitch`, and `closedFormSubGammaStitch`, together with nonnegativity and monotonicity in the variance proxy.
- **Gamma-exponential mixture helpers**: `geA`, `geQ`, `geKappa`, `geMixRatio`, `geL0`, `geL`, `geD`, and `geExplicitUpper`, with positivity, threshold ordering, and nonnegativity of `geD`.
- **Recursive envelope induction**: the deterministic pathwise induction theorem `forall_le_of_recursive_envelope`, its measure-theoretic probability bounds `measure_exists_gt_recursive_envelope_le` and `measureReal_exists_gt_recursive_envelope_le`, and a concrete nontrivial witness `exists_nontrivial_recursive_envelope`.

**Main declarations**

- `ProbabilityTheory.obsCumulant`, `ProbabilityTheory.obsMixBoundary`, `ProbabilityTheory.obsDmBoundary`, `ProbabilityTheory.obsStitchBoundary`, `ProbabilityTheory.obsBetBoundary`.
- `ProbabilityTheory.closedFormNormalMix`, `ProbabilityTheory.closedFormQ`, `ProbabilityTheory.closedFormSubGaussStitch`, `ProbabilityTheory.closedFormSubGammaStitch`.
- `ProbabilityTheory.geA`, `ProbabilityTheory.geQ`, `ProbabilityTheory.geKappa`, `ProbabilityTheory.geMixRatio`, `ProbabilityTheory.geL0`, `ProbabilityTheory.geL`, `ProbabilityTheory.geD`, `ProbabilityTheory.geExplicitUpper`.
- `ProbabilityTheory.forall_le_of_recursive_envelope`, `ProbabilityTheory.measure_exists_gt_recursive_envelope_le`, `ProbabilityTheory.measureReal_exists_gt_recursive_envelope_le`, `ProbabilityTheory.exists_nontrivial_recursive_envelope`.

**Literature-linked results**

- *theorem, close match* — Gamma-exponential explicit upper envelope domination and deterministic/probabilistic recursive envelope crossing bounds. (3 declarations; Howard, Ramdas, McAuliffe & Sekhon 2021)

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Siegmund 1985](https://doi.org/10.1007/978-1-4757-1862-1), *Sequential Analysis: Tests and Confidence Intervals*; [Howard, Ramdas, McAuliffe & Sekhon 2021](https://doi.org/10.1214/20-aos1991), *Time-uniform, nonparametric, nonasymptotic confidence sequences*


### P-Variables, Direct and Reciprocal P-to-E Calibrators, and Cavalieri Calibration

`PaperLib.Statistics.Sequential.PVariable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sequential/PVariable.lean) · 63 public theorems · 7 definitions · 1,025 lines

This module develops p-variables, direct and reciprocal p-to-e calibrators, and the fundamental Cavalieri p-to-e calibration theorem within `PaperLib.ProbabilityTheory`, proved strictly under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- **P-variables (`IsPVariable`)**: a.e.-measurable `[0, 1]`-valued random variables satisfying `P {ω | p ω ≤ α} ≤ ENNReal.ofReal α` on `[0, 1]`, automatic a.e.-positivity and sub-probability normalization `P Set.univ ≤ 1` without `[IsFiniteMeasure P]`, and general cumulative and survival p-variables `fun ω ↦ P.real {ω' | f ω' ≤ f ω}` and `fun ω ↦ P.real {ω' | f ω ≤ f ω'}` without continuity or atomlessness assumptions.
- **Direct and reciprocal calibrators**: `IsPToECalibrator`, `IsAdmissiblePToECalibrator` (antitone on `[0, 1]`, `g 0 = ⊤`, left-continuous on `(0, 1]`, unit integral on `(0, 1)`), `IsReciprocalCalibrator`, and `IsAdmissibleReciprocalCalibrator` (monotone on `[0, 1]`, `γ 0 = 0`, left-continuous on `(0, 1]`, unit reciprocal integral on `(0, 1)`), exact `(·)⁻¹` duality, semicontinuity and pointwise maximality/minimality characterizations, the Markov envelope `g u ≤ (ofReal u)⁻¹ < ⊤` on `(0, 1]`, and divergence of naive `u⁻¹`.
- **Fundamental calibration theorem**: `∫⁻ ω, g (p ω) ∂P ≤ ∫⁻ u in Ioo 0 1, g u` for antitone `g` on `[0, 1]`, yielding `∫⁻ ω, g (p ω) ∂P ≤ 1` and unconditional `IsEVariable` calibration.

**Main declarations**

- `PaperLib.ProbabilityTheory.IsPVariable`, `PaperLib.ProbabilityTheory.IsPVariable.ae_pos`, `PaperLib.ProbabilityTheory.IsPVariable.measure_le`, `PaperLib.ProbabilityTheory.isPVariable_const_one`, `PaperLib.ProbabilityTheory.isPVariable_measureReal_le`, `PaperLib.ProbabilityTheory.isPVariable_measureReal_ge`.
- `PaperLib.ProbabilityTheory.IsPToECalibrator`, `PaperLib.ProbabilityTheory.IsAdmissiblePToECalibrator`, `PaperLib.ProbabilityTheory.IsReciprocalCalibrator`, `PaperLib.ProbabilityTheory.IsAdmissibleReciprocalCalibrator`, `PaperLib.ProbabilityTheory.isReciprocalCalibrator_iff_isPToECalibrator_inv`, `PaperLib.ProbabilityTheory.isAdmissibleReciprocalCalibrator_iff_isAdmissiblePToECalibrator_inv`, `PaperLib.ProbabilityTheory.isAdmissiblePToECalibrator_iff_upperSemicontinuousOn`, `PaperLib.ProbabilityTheory.isAdmissiblePToECalibrator_iff_maximal`, `PaperLib.ProbabilityTheory.isAdmissibleReciprocalCalibrator_iff_minimal`, `PaperLib.ProbabilityTheory.IsPToECalibrator.le_inv_ofReal`, `PaperLib.ProbabilityTheory.setLIntegral_inv_ofReal_Ioo`, `PaperLib.ProbabilityTheory.not_isPToECalibrator_inv_ofReal`.
- `PaperLib.ProbabilityTheory.IsPVariable.lintegral_comp_le_setLIntegral_Ioo`, `PaperLib.ProbabilityTheory.IsPVariable.lintegral_comp_le_one`, `PaperLib.ProbabilityTheory.IsPVariable.isEVariable_toReal_comp`, `PaperLib.ProbabilityTheory.IsPVariable.lintegral_inv_comp_le_one`, `PaperLib.ProbabilityTheory.IsPVariable.isEVariable_toReal_inv_comp`.

**Literature-linked results**

- *theorem, exact match* — Cavalieri layer-cake p-to-e calibration theorem, reciprocal calibrator duality, Vovk–Wang maximality and semicontinuity admissibility characterizations, and non-calibrability of 1/p. (8 declarations; Vovk & Wang 2021; Ramdas, Grünwald, Vovk & Shafer 2023)

**Sources**: [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [Vovk & Wang 2021](https://doi.org/10.1214/20-aos2020), *E-values: Calibration, combination and applications*; [Ramdas, Grünwald, Vovk & Shafer 2023](https://doi.org/10.1214/23-sts894), *Game-Theoretic Statistics and Safe Anytime-Valid Inference*


### Time-Uniform PAC-Bayes Supermartingale and Cumulant Inequalities

`PaperLib.Statistics.Sequential.PacBayesSupermartingale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sequential/PacBayesSupermartingale.lean) · 13 public theorems · 3 definitions · 985 lines

This module develops time-uniform anytime-valid PAC-Bayes inequalities for families of supermartingales and exponential cumulant processes on general filtered probability spaces, combining prior-mixture test supermartingales, Ville's maximal inequality, and the Donsker–Varadhan variational formula. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `PaperLib.ProbabilityTheory.isTestSupermartingale_integral_prior`
- `PaperLib.ProbabilityTheory.ae_integrable_prior_of_isTestSupermartingale`
- `PaperLib.ProbabilityTheory.exists_event_forall_integral_prior_le`
- `PaperLib.ProbabilityTheory.pacBayes_supermartingale_of_nonneg`
- `PaperLib.ProbabilityTheory.pacBayes_supermartingale`
- `PaperLib.ProbabilityTheory.pacBayes_supermartingale_from_one`
- `PaperLib.ProbabilityTheory.isTestSupermartingale_prod_nonneg`
- `PaperLib.ProbabilityTheory.isTestSupermartingale_prod_nonneg_Icc`
- `PaperLib.ProbabilityTheory.isTestSupermartingale_expProd`
- `PaperLib.ProbabilityTheory.pacBayes_cumulant_supermartingale_integral_sum_of_exp_sub`
- `PaperLib.ProbabilityTheory.pacBayes_cumulant_supermartingale_of_exp_sub`
- `PaperLib.ProbabilityTheory.pacBayes_cumulant_supermartingale`
- `PaperLib.ProbabilityTheory.pacBayes_cumulant_supermartingale_integral_sum`

**Literature-linked results**

- *theorem, close match* — Fubini prior-mixture test supermartingale lemma and time-uniform anytime-valid PAC-Bayes supermartingale and cumulant inequalities. (3 declarations; Howard, Ramdas, McAuliffe & Sekhon 2021; Ramdas, Grünwald, Vovk & Shafer 2023)

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Howard, Ramdas, McAuliffe & Sekhon 2021](https://doi.org/10.1214/20-aos1991), *Time-uniform, nonparametric, nonasymptotic confidence sequences*; [Ramdas, Grünwald, Vovk & Shafer 2023](https://doi.org/10.1214/23-sts894), *Game-Theoretic Statistics and Safe Anytime-Valid Inference*


### CUSUM Regeneration Times, Renewal Age, and Final Zero-Reset Moments

`PaperLib.Statistics.Sequential.Regeneration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sequential/Regeneration.lean) · 43 public theorems · 5 definitions · 1,459 lines

This module develops the regeneration and renewal-age theory of Page's CUSUM process `cusumProcess` from `PaperLib.Statistics.Sequential.ChangePoint`:

- **Last and final zero-reset times** `cusumLastReset` (`R(n)`) and `cusumFinalReset` (`R(∞)`), their characterizations, domination, and measurability/adaptation.
- **First positive-excursion regeneration time** `cusumFirstRegen` (`η`), stopping property, equivalence with positive partial sums, conditional-MGF geometric decay, i.i.d. LLR rate `cusumRegenRate`, and factorial and exponential moment bounds.
- **Renewal age `ν - cusumLastReset Z ν`**: shifted CUSUM identity, block-sigma independence via `TauCeti.Probability.indepFun_of_measurable_blockSigma`, shift invariance, and exponential MGF and tail bounds.
- **Final reset & positive-drift LLRs**: geometric tail decay, a.s. finiteness, all polynomial moments of `cusumFinalReset`, one-sided MGF and negative-part power integrability, reset-window sum domination, and a `[Nontrivial]` infinite-horizon Bernoulli witness on `ℕ → Bool`.

**Main declarations**

- `cusumLastReset` (`cusumLastReset_def`, `cusumLastReset_zero`, `cusumLastReset_le`, `cusumProcess_cusumLastReset`, `pos_cusumProcess_of_cusumLastReset_lt`, `cusumLastReset_succ`, `eq_cusumLastReset_iff`, `adapted_cusumLastReset`, `measurable_cusumLastReset`).
- `cusumFinalReset` (`cusumFinalReset_def`, `coe_le_cusumFinalReset_iff`, `cusumLastReset_le_cusumFinalReset`, `measurable_cusumFinalReset`).
- `cusumFirstRegen` (`cusumFirstRegen_def`, `cusumFirstRegen_le_iff`, `cusumFirstRegen_eq_top_iff`, `one_le_cusumFirstRegen`, `isStoppingTime_cusumFirstRegen`, `measurable_cusumFirstRegen`, `lt_cusumFirstRegen_iff_forall_pos_cusum`, `lt_cusumFirstRegen_iff_forall_pos_partialSum`, `coe_lt_cusumFirstRegen_subset_pos_partialSum`).
- Exponential tails & moments of `cusumFirstRegen`: `measureReal_lt_cusumFirstRegen_le_pow`, `ae_ne_top_cusumFirstRegen_of_condExp_exp_le`, `cusumRegenRate`, `cusumRegenRate_def`, `integrable_exp_mul_and_lt_one_of_neg_mean`, `cusumRegenRate_pos_and_bddAbove`, `measureReal_lt_cusumFirstRegen_le_exp`, `lintegral_cusumFirstRegen_pow_le`, `lintegral_exp_cusumFirstRegen_le`, `ae_ne_top_cusumFirstRegen_of_llr`.
- Renewal age `ν - cusumLastReset Z ν`: `cusumProcess_add_of_eq_zero`, `setOf_cusumLastReset_eq`, `measureReal_cusumLastReset_eq_le`, `lintegral_exp_sub_cusumLastReset_le`, `measureReal_le_sub_cusumLastReset_le`.
- Final reset & positive-drift LLRs: `exists_geom_tail_cusumFinalReset`, `ae_ne_top_cusumFinalReset`, `integrable_untopA_cusumFinalReset_pow`, `integrable_rpow_max_neg_zero`, `exists_mgf_neg_lt_one_and_integrable_rpow_neg_part`, `sum_range_sub_sum_range_abs_cusumLastReset_le`, `exists_nontrivial_cusum_regeneration_witness`.

**Literature-linked results**

- *theorem, close match* — Exponential tail bounds and moment finiteness for CUSUM regeneration excursions and final zero-reset times under negative pre-change drift. (5 declarations; Siegmund 1985; Tartakovsky, Nikiforov & Basseville 2014)

**Sources**: [Siegmund 1985](https://doi.org/10.1007/978-1-4757-1862-1), *Sequential Analysis: Tests and Confidence Intervals*; [Tartakovsky, Nikiforov & Basseville 2014](https://doi.org/10.1201/b17279), *Sequential Analysis: Hypothesis Testing and Changepoint Detection*


### Self-Normalized Vector Martingales and Ridge Confidence Ellipsoids

`PaperLib.Statistics.Sequential.SelfNormalizedMartingale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sequential/SelfNormalizedMartingale.lean) · 22 public theorems · 5 definitions · 1,315 lines

This module formalizes the method-of-mixtures exponential supermartingale for vector-valued martingale transforms with conditionally sub-Gaussian noise and the resulting anytime self-normalized concentration bound and ridge regression confidence ellipsoid (Abbasi-Yadkori, Pál, and Szepesvári 2011, Theorems 1 and 2; Lattimore and Szepesvári 2020, Chapter 20) under standard Lean axioms:

1. **Gaussian Laplace-quadratic identities**: `ProbabilityTheory.gaussianReal_exp_linear_sub_quad_integral` and `ProbabilityTheory.gaussianMixture_ridge_integral` evaluate the exact one-dimensional and multivariate Gaussian Laplace-quadratic mixture integrals over positive-semidefinite quadratic forms by spectral diagonalization of the standard Gaussian measure.
2. **Self-normalized ridge mixture e-process and anytime concentration**: `ProbabilityTheory.selfNormalizedNoiseSum` and `ProbabilityTheory.selfNormalizedRidgeProcess` define the vector noise martingale transform $S_t = \sum_{s=0}^{t-1} \eta_s x_s$ and the closed-form Gaussian mixture process built from `ProbabilityTheory.ridgeDesignPrecision`. Using conditional expectation kernels and Tonelli's theorem (`lintegral_lintegral_swap`) with zero boundedness assumptions on the predictable feature sequence, we prove that `selfNormalizedRidgeProcess` is a test supermartingale and hence an e-process, yielding both the precision-scaled (`selfNormalizedRidge_confidence_bound`) and unscaled (`selfNormalizedRidge_unscaled_confidence_bound`) time-uniform tail bounds.
3. **Ridge regression parameter confidence ellipsoid and linear prediction bound**: `ProbabilityTheory.ridgeRadius` and `ProbabilityTheory.ridgeEstimator` define the anytime confidence radius and $\ell_2$-regularized least-squares estimator, and `ProbabilityTheory.ridgeEstimator_confidence_ellipsoid` establishes joint time-uniform ellipsoidal parameter concentration and uniform linear prediction bounds.
4. **Base-case evaluation and sharpness witnesses**: exact $t = 0$ evaluation of the ridge estimation error, a nontrivial adaptive Bernoulli witness on `Bool` realizing strict supermartingale excursion, and a sharpness witness proving that the regularization bias term $\sqrt{\lambda} S_\theta$ in `ridgeRadius` cannot be omitted.

**Main declarations**

- `ProbabilityTheory.gaussianReal_exp_linear_sub_quad_integral`, `ProbabilityTheory.gaussianMixture_ridge_integral`.
- `ProbabilityTheory.selfNormalizedNoiseSum`, `ProbabilityTheory.selfNormalizedRidgeProcess`.
- `ProbabilityTheory.isTestSupermartingale_selfNormalizedRidgeProcess`, `ProbabilityTheory.isEProcess_selfNormalizedRidgeProcess`, `ProbabilityTheory.selfNormalizedRidge_confidence_bound`, `ProbabilityTheory.selfNormalizedRidge_unscaled_confidence_bound`.
- `ProbabilityTheory.ridgeRadius`, `ProbabilityTheory.ridgeEstimator`, `ProbabilityTheory.ridgeEstimator_confidence_ellipsoid`.
- `ProbabilityTheory.ridgeEstimator_sq_norm_zero`, `ProbabilityTheory.exists_selfNormalizedRidgeProcess_nontrivial_witness`, `ProbabilityTheory.exists_ridgeRadius_bias_term_sharp`.

**Literature-linked results**

- *theorem, exact match* — Multivariate Gaussian Laplace mixture identity, test-supermartingale property of the self-normalized ridge process, anytime self-normalized vector concentration bound, and ridge confidence ellipsoid. (4 declarations; Lattimore & Szepesvári 2020; Howard, Ramdas, McAuliffe & Sekhon 2021)

**Sources**: [Lattimore & Szepesvári 2020](https://doi.org/10.1017/9781108571401), *Bandit Algorithms*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Howard, Ramdas, McAuliffe & Sekhon 2021](https://doi.org/10.1214/20-aos1991), *Time-uniform, nonparametric, nonasymptotic confidence sequences*


### Asymptotic Theory for Response-Adaptive Sequential Allocation

`PaperLib.Statistics.Sequential.SequentialAllocation.Asymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sequential/SequentialAllocation/Asymptotics.lean) · 44 public theorems · 6 definitions · 1,191 lines

Asymptotic sampling, limiting allocation proportions, and ranking consistency for score-based response-adaptive multi-arm sequential allocation processes over a general additive commutative monoid response space `R` with real scalar multiplication and topology (specializing to `R = ℝ` for Gaussian product models):

1. **Deterministic and Almost-Sure Infinite Sampling**:
- `PaperLib.ProbabilityTheory.tendsto_adaptiveArmCount_atTop_of_tendsto_atBot`: if every arm's scaled sample average `(m : ℝ)⁻¹ • ∑ i ∈ Finset.range m, x j i` converges to `μ j : R` and every arm's index score `score j m : R → ℝ` diverges to `-∞` along sequences in `R` converging to `μ j`, then every arm `j : Fin K` is pulled infinitely often (`N_j(t) → ∞`).
- `PaperLib.ProbabilityTheory.tendsto_adaptiveArmMean_of_tendsto_atBot`: under the same hypotheses, every arm's empirical sample mean `adaptiveArmMean` converges to `μ j`.
- `PaperLib.ProbabilityTheory.ae_tendsto_adaptiveArmCount_atTop_gaussianArmProductMeasure` and `PaperLib.ProbabilityTheory.ae_tendsto_adaptiveArmCount_atTop_of_hasLaw`: almost-sure infinite sampling on canonical Gaussian product spaces and general probability spaces (`R = ℝ`).
2. **Deterministic and Almost-Sure Limiting Allocation Proportions**:
- `PaperLib.ProbabilityTheory.limitingAllocRatio`: canonical inverse-power limiting allocation ratio `limitingAllocRatio c ω j = (c j) ^ (-ω⁻¹) / ∑ l, (c l) ^ (-ω⁻¹)` with positivity, normalization (`sum_limitingAllocRatio`), and pairwise ratio (`limitingAllocRatio_div_eq`) identities.
- `PaperLib.ProbabilityTheory.tendsto_adaptiveArmCount_div_of_isEquivalent`: when arm scores satisfy `score j m (u m) ~[atTop] -(c j) * (m : ℝ) ^ ω` along `u : ℕ → R` converging to `μ j` with `0 < ω` and `0 < c j`, pairwise pull ratios `N_i(t) / N_j(t)` converge to `(c j / c i) ^ ω⁻¹`.
- `PaperLib.ProbabilityTheory.tendsto_adaptiveAllocRatio_of_isEquivalent`: empirical allocation ratios `adaptiveAllocRatio hK B score x t j` converge to `limitingAllocRatio c ω j`, with almost-sure `R = ℝ` counterparts `PaperLib.ProbabilityTheory.ae_tendsto_adaptiveAllocRatio_gaussianArmProductMeasure` and `PaperLib.ProbabilityTheory.ae_tendsto_adaptiveAllocRatio_of_hasLaw`.
3. **Arm Ranking Consistency**:
- `PaperLib.ProbabilityTheory.empiricalArmRank`, `PaperLib.ProbabilityTheory.empiricalArmRankEquiv`, `PaperLib.ProbabilityTheory.bestArm`, and `PaperLib.ProbabilityTheory.secondBestArm`: deterministic tie-broken arm ranking, `argmin` best arm, and second-best arm, with strict order preservation (`PaperLib.ProbabilityTheory.strictMono_rank_of_distinct`) when target values are distinct.
- `PaperLib.ProbabilityTheory.eventually_empiricalArmRank_eq`, `PaperLib.ProbabilityTheory.eventually_bestArm_eq`, `PaperLib.ProbabilityTheory.eventually_secondBestArm_eq`, `PaperLib.ProbabilityTheory.tendsto_empiricalRank_of_tendsto_count` (for continuous statistics `g j : R → ℝ` at `μ j : R`), and `PaperLib.ProbabilityTheory.tendsto_measureReal_empiricalArmRank_eq_one`: eventual rank stabilization along convergent sequences and convergence of empirical rank-recovery probability to `1`.

**Public declarations** (extracted from source; the module docstring lists none)

`tendsto_adaptiveArmCount_atTop_of_tendsto_atBot`, `tendsto_adaptiveArmMean_of_tendsto_atBot`, `ae_tendsto_adaptiveArmCount_atTop_gaussianArmProductMeasure`, `ae_tendsto_adaptiveArmCount_atTop_of_hasLaw`, `ae_tendsto_adaptiveArmMean_gaussianArmProductMeasure`, `ae_tendsto_adaptiveArmMean_of_hasLaw`, `limitingAllocRatio`, `limitingAllocRatio_def`, `limitingAllocRatio_apply`, `limitingAllocRatio_nonneg`, `limitingAllocRatio_pos`, `limitingAllocRatio_le_one`, `sum_limitingAllocRatio`, `limitingAllocRatio_div_eq`, `tendsto_adaptiveArmCount_atTop_of_isEquivalent`, `tendsto_adaptiveArmCount_div_of_isEquivalent`, `tendsto_adaptiveAllocRatio_of_isEquivalent`, `ae_tendsto_adaptiveAllocRatio_gaussianArmProductMeasure`, `ae_tendsto_adaptiveAllocRatio_of_hasLaw`, `empiricalArmRank`, `empiricalArmRank_def`, `empiricalArmRank_lt`, `empiricalArmRank_injective`, `empiricalArmRankEquiv`, `empiricalArmRankEquiv_apply`, `empiricalArmRank_eq_card_lt_of_distinct`, `strictMono_rank_of_distinct`, `empiricalArmRankEquiv_lt_iff_of_distinct`, `bestArm`, `bestArm_def`, `bestArm_spec`, `bestArm_le`, `bestArm_eq_iff`, `empiricalArmRank_bestArm`, `secondBestArm`, `secondBestArm_ne_bestArm`, `secondBestArm_spec`, `secondBestArm_le`, `empiricalArmRank_secondBestArm`, `bestArm_eq_of_empiricalArmRank_eq` …

**Literature-linked results**

- *theorem, close match* — Almost-sure infinite arm sampling, strong consistency of adaptive arm sample means, and asymptotic ranking consistency under Gaussian arm product laws. (4 declarations; Lai & Robbins 1985; Kaufmann, Cappé & Garivier 2016)

**Sources**: [Lattimore & Szepesvári 2020](https://doi.org/10.1017/9781108571401), *Bandit Algorithms*; [Siegmund 1985](https://doi.org/10.1007/978-1-4757-1862-1), *Sequential Analysis: Tests and Confidence Intervals*; [Lai & Robbins 1985](https://doi.org/10.1016/0196-8858(85)90002-8), *Asymptotically efficient adaptive allocation rules*; [Kaufmann, Cappé & Garivier 2016](https://doi.org/10.5555/2946645.2946646), *On the complexity of best-arm identification in multi-armed bandit models*


### Response-Adaptive Multi-Arm Sequential Allocation and Gaussian Product Spaces

`PaperLib.Statistics.Sequential.SequentialAllocation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sequential/SequentialAllocation/Basic.lean) · 65 public theorems · 10 definitions · 1,028 lines

Flags: 2 formalization caveats

Foundations for deterministic and stochastic response-adaptive multi-arm sequential allocation processes with round-robin burn-in and index-based arm selection:

1. **Constructive Argmax and Sequential Allocation Trajectories**:
- `PaperLib.ProbabilityTheory.AdaptiveArmState`: state tracking per-arm pull counts `counts : Fin K → ℕ` and cumulative observed rewards `sums : Fin K → R` over a general response space `R`.
- `PaperLib.ProbabilityTheory.chooseMaxArm`: constructive tie-breaking arm selector returning the smallest arm index maximizing a score vector `f : Fin K → ℝ`.
- `PaperLib.ProbabilityTheory.adaptiveAllocNextArm`, `PaperLib.ProbabilityTheory.adaptiveAllocStep`, and `PaperLib.ProbabilityTheory.adaptiveAllocTrajectory`: sequential allocation process with `B` round-robin burn-in pulls per arm followed by `chooseMaxArm` selection over `score j (st.counts j) ((st.counts j : ℝ)⁻¹ • st.sums j)`, together with projections `PaperLib.ProbabilityTheory.adaptiveArmCount`, `PaperLib.ProbabilityTheory.adaptiveArmSum`, `PaperLib.ProbabilityTheory.adaptiveArmMean`, and `PaperLib.ProbabilityTheory.adaptiveAllocRatio`.
- Structural trajectory API: total pull conservation (`sum_adaptiveArmCount`), cumulative sum representation (`adaptiveArmSum_eq_sum_range`), scaled empirical mean representation (`adaptiveArmMean_eq_inv_smul_sum_range` and `adaptiveArmMean_eq_sum_range_div`), monotonicity (`monotone_adaptiveArmCount`), exact burn-in counts (`adaptiveArmCount_burnin_eq`), post-burn-in lower bounds (`le_adaptiveArmCount_of_le`), unit step increments (`adaptiveArmCount_succ_le_add_one`), the last-visit decomposition (`exists_last_visit_before` and `exists_last_visit_score_le`), pigeonhole infinite-sampling existence (`exists_arm_tendsto_atTop`), and empirical-mean convergence along infinitely sampled arms (`tendsto_adaptiveArmMean_of_tendsto_count`).
2. **Canonical Multi-Arm Gaussian Product Space and Simultaneous Strong Laws**:
- `PaperLib.ProbabilityTheory.gaussianArmProductMeasure`: canonical product probability measure `⨂ j : Fin K, (gaussianReal (μ j) (v j))^{⊗ℕ}` on `Fin K → ℕ → ℝ`, with `IsProbabilityMeasure`, coordinate `MeasurePreserving`, and full `(j, m) : Fin K × ℕ` joint independence (`iIndepFun_uncurry_gaussianArmProductMeasure`).
- Simultaneous strong laws of large numbers across all `K` arms on both the canonical product space (`ae_tendsto_sampleMean_gaussianArmProductMeasure`) and general probability spaces (`ae_tendsto_sampleMean_of_hasLaw`), plus empirical-mean convergence along infinitely sampled arms (`ae_exists_arm_tendsto_adaptiveArmMean_gaussianArmProductMeasure`).

**Public declarations** (extracted from source; the module docstring lists none)

`AdaptiveArmState`, `AdaptiveArmState.zero_counts`, `AdaptiveArmState.zero_sums`, `chooseMaxArm`, `chooseMaxArm_spec`, `chooseMaxArm_le`, `chooseMaxArm_eq_iff`, `chooseMaxArm_const`, `chooseMaxArm_congr`, `adaptiveAllocNextArm`, `adaptiveAllocNextArm_def`, `adaptiveAllocNextArm_of_lt`, `adaptiveAllocNextArm_of_le`, `score_le_adaptiveAllocNextArm`, `adaptiveAllocStep`, `adaptiveAllocStep_counts`, `adaptiveAllocStep_sums`, `adaptiveAllocTrajectory`, `adaptiveArmCount`, `adaptiveArmSum`, `adaptiveArmMean`, `adaptiveAllocRatio`, `adaptiveAllocTrajectory_zero`, `adaptiveAllocTrajectory_succ`, `adaptiveAllocTrajectory_counts_eq`, `adaptiveAllocTrajectory_sums_eq`, `adaptiveArmCount_zero`, `adaptiveArmSum_zero`, `adaptiveArmCount_succ`, `adaptiveArmSum_succ`, `adaptiveArmMean_def`, `adaptiveAllocRatio_def`, `adaptiveAllocRatio_zero`, `adaptiveArmCount_succ_self`, `adaptiveArmCount_succ_of_ne`, `adaptiveArmSum_succ_self`, `adaptiveArmSum_succ_of_ne`, `adaptiveArmCount_succ_eq_add_ite`, `sum_adaptiveArmCount`, `adaptiveArmCount_le_succ` …

**Literature-linked results**

- *theorem, close match* — Independence of per-arm sample streams under Gaussian product measures and almost-sure convergence along infinitely sampled arms. (3 declarations; Lai & Robbins 1985; Kaufmann, Cappé & Garivier 2016)

**Sources**: [Lattimore & Szepesvári 2020](https://doi.org/10.1017/9781108571401), *Bandit Algorithms*; [Siegmund 1985](https://doi.org/10.1007/978-1-4757-1862-1), *Sequential Analysis: Tests and Confidence Intervals*; [Robbins 1952](https://doi.org/10.1090/s0002-9904-1952-09620-8), *Some aspects of the sequential design of experiments*; [Lai & Robbins 1985](https://doi.org/10.1016/0196-8858(85)90002-8), *Asymptotically efficient adaptive allocation rules*; [Cappé, Garivier, Maillard et al. 2013](https://doi.org/10.1214/13-aos1119), *Kullback–Leibler upper confidence bounds for optimal sequential allocation*; [Kaufmann, Cappé & Garivier 2016](https://doi.org/10.5555/2946645.2946646), *On the complexity of best-arm identification in multi-armed bandit models*


### Sequential Shattering, Sequential Covering Bounds, and Pseudo-Dimension

`PaperLib.Statistics.Sequential.SequentialShattering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sequential/SequentialShattering.lean) · 47 public theorems · 15 definitions · 1,421 lines

This module develops sequential tree-based complexity measures and covering bounds for hypothesis classes alongside Pollard's pseudo-dimension and logarithmic growth-function inversion, proved strictly under standard Lean axioms.

**Main definitions**

- `PaperLib.Statistics.SeqTree`: complete rooted binary `α`-labeled trees of depth `d`.
- `PaperLib.Statistics.SeqShatters`: sequential shattering of an `α`-labeled tree by a Boolean concept class.
- `PaperLib.Statistics.SeqFatShatters`, `PaperLib.Statistics.seqFatDim`: sequential fat-shattering and sequential fat-shattering dimension at scale `γ`.
- `PaperLib.Statistics.seqCoverSum`: the combinatorial bound `∑_{i ≤ d} n.choose i * K ^ i` on sequential tree covers.
- `PaperLib.Statistics.PseudoShatters`, `PaperLib.Statistics.pseudoDim`: Pollard's pseudo-shattering predicate and pseudo-dimension for real-valued function classes.
- `PaperLib.Statistics.subgraphClass`: binary threshold-indicator class associated with a real-valued function class.

**Main results**

- `PaperLib.Statistics.exists_seqShatters_iff_hasMistakeTree` and `PaperLib.Statistics.seqLittlestoneDim_eq_littlestoneDim`: equivalence between sequential tree shattering and the Littlestone mistake-tree dimension.
- `PaperLib.Statistics.seqFatDim_bool_one_eq_littlestoneDim`: at scale `1`, the sequential fat-shattering dimension of a `{0, 1}`-valued class equals its Littlestone dimension.
- `PaperLib.Statistics.exists_seqTree_cover_of_seqFatDim_le` and `PaperLib.Statistics.exists_bool_seqTree_cover_of_littlestoneDim_le`: the Rakhlin–Sridharan– Tewari sequential Sauer–Shelah tree-covering theorem and its exponential upper bounds.
- `PaperLib.Statistics.card_le_of_seqTree_cover`: distinct adaptively realized root-to-leaf paths occupy distinct trees in any sequential tree cover.
- `PaperLib.Statistics.pseudoDim_eq_evcDim_subgraphClass` and `PaperLib.Statistics.exists_pseudoShatters_iff_strict`: subgraph characterization and strict-versus-weak threshold invariance of pseudo-dimension.
- `PaperLib.Statistics.log_le_mul_sub_log_sub_one` and `PaperLib.Statistics.exists_nat_gt_mul_logb_exp_mul`: convex conjugate inequality for the natural logarithm and explicit integer solution of `N * log₂ (e * m * M) < m`.
- `PaperLib.Statistics.exists_concept_prob_error_ge_quarter_ge_half`: uniform-distribution No-Free-Lunch lower bound `ℙ(error ≥ 1/4) ≥ 1/2` when `2 * m < |W|`.

**Sources**: [Littlestone 1988](https://doi.org/10.1007/bf00116827), *Learning Quickly When Irrelevant Attributes Abound: A New Linear-Threshold Algorithm*; [Rakhlin, Sridharan & Tewari 2014](https://doi.org/10.1007/s00440-013-0545-5), *Sequential complexities and uniform martingale laws of large numbers*; [Shalev-Shwartz & Ben-David 2014](https://doi.org/10.1017/cbo9781107298019), *Understanding Machine Learning: From Theory to Algorithms*; [Pollard 1990](https://zbmath.org/0741.60001), *Empirical Processes: Theory and Applications*


### Siegmund's Boundary-Crossing Function, Spitzer Representation, and Overshoot Constant

`PaperLib.Statistics.Sequential.SiegmundNu` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sequential/SiegmundNu.lean) · 37 public theorems · 3 definitions · 1,219 lines

Flags: 1 formalization caveat

This module develops Siegmund's discrete-time boundary-crossing correction function $\nu(x)$ (Siegmund 1985, eq. (8.49) / p. 82; Siegmund & Yakir 2000), its exact Spitzer–Sparre Andersen infinite-horizon survival representation for negative-drift Gaussian random walks, Siegmund's overshoot constant $\rho_+ \approx 0.5826$ with its exponential approximation $e^{-\rho_+ x}$, and the window-change integral substitution identities used in windowed generalized likelihood ratio approximations.

**Main declarations**

- `PaperLib.ProbabilityTheory.summable_gaussianQ_div`, `PaperLib.ProbabilityTheory.tsum_gaussianQ_div_le`, `PaperLib.ProbabilityTheory.siegmundNu`, `PaperLib.ProbabilityTheory.siegmundNu_def`, `PaperLib.ProbabilityTheory.siegmundNu_of_pos`, `PaperLib.ProbabilityTheory.siegmundNu_zero`, `PaperLib.ProbabilityTheory.siegmundNu_of_nonpos`, `PaperLib.ProbabilityTheory.siegmundNu_pos`, `PaperLib.ProbabilityTheory.siegmundNu_nonneg`, `PaperLib.ProbabilityTheory.siegmundNu_le_two_div_sq`, `PaperLib.ProbabilityTheory.siegmundNu_lt_two_div_sq`, `PaperLib.ProbabilityTheory.tendsto_sq_mul_siegmundNu_atTop`, `PaperLib.ProbabilityTheory.tendsto_siegmundNu_atTop`, `PaperLib.ProbabilityTheory.continuousOn_siegmundNu_Ioi`: Siegmund's function $\nu(x) = (2 / x^2) \exp(-2 \sum_{n=1}^\infty n^{-1} Q(x\sqrt{n}/2))$ for $x > 0$ (and $1$ for $x \le 0$), summability and geometric upper bound for the defining series, positivity, strict upper bound $2 / x^2$, large-$x$ asymptotics $x^2 \nu(x) \to 2$ and $\nu(x) \to 0$, and continuity on $(0, \infty)$.
- `PaperLib.ProbabilityTheory.prob_walkSum_pos_gaussian`, `PaperLib.ProbabilityTheory.tendsto_weakSurvivalProb_atTop`, `PaperLib.ProbabilityTheory.prob_forall_walkSum_nonpos`, `PaperLib.ProbabilityTheory.siegmundNu_eq_two_div_sq_mul_prob_forall_walkSum_nonpos_sq`, `PaperLib.ProbabilityTheory.sq_div_two_mul_siegmundNu_eq_prob_forall_walkSum_nonpos_sq`, `PaperLib.ProbabilityTheory.siegmundNu_eq_infinitePi_gaussian`: exact Gaussian random-walk upper tail formula, general Spitzer infinite-horizon weak survival identity for i.i.d. walks with $\sum_{n \ge 1} P(S_n > 0) / n < \infty$, the exact Siegmund–Spitzer identity $\nu(x) = (2 / x^2) P(\forall n, S_n \le 0)^2$ for i.i.d. $\mathcal{N}(-x^2/2, x^2)$ increments, and a concrete product-measure realization on `Measure.infinitePi`.
- `PaperLib.ProbabilityTheory.siegmundRhoPlus`, `PaperLib.ProbabilityTheory.siegmundRhoPlus_def`, `PaperLib.ProbabilityTheory.integrableOn_siegmundRhoPlus_integrand`, `PaperLib.ProbabilityTheory.half_lt_siegmundRhoPlus`, `PaperLib.ProbabilityTheory.siegmundRhoPlus_lt_inv_sqrt_two`, `PaperLib.ProbabilityTheory.siegmundRhoPlus_pos`, `PaperLib.ProbabilityTheory.siegmundRhoPlus_lt_one`, `PaperLib.ProbabilityTheory.siegmundNuApprox`, `PaperLib.ProbabilityTheory.siegmundNuApprox_def`, `PaperLib.ProbabilityTheory.siegmundNuApprox_zero`, `PaperLib.ProbabilityTheory.siegmundNuApprox_pos`, `PaperLib.ProbabilityTheory.strictAnti_siegmundNuApprox`, `PaperLib.ProbabilityTheory.siegmundNuApprox_add`, `PaperLib.ProbabilityTheory.siegmundNuApprox_sq`, `PaperLib.ProbabilityTheory.continuous_siegmundNuApprox`, `PaperLib.ProbabilityTheory.tendsto_siegmundNuApprox_atTop`: Siegmund's overshoot constant $\rho_+ = -\pi^{-1} \int_0^\infty u^{-2} \log(2(1 - e^{-u^2/2}) / u^2)\,du$, integrability, strict enclosure $1/2 < \rho_+ < 1/\sqrt{2} < 1$, and the exponential approximation $e^{-\rho_+ x}$.
- `PaperLib.ProbabilityTheory.integral_window_change_of_continuousOn`, `PaperLib.ProbabilityTheory.integral_siegmundNu_sq_window_change`, `PaperLib.ProbabilityTheory.integral_siegmundNu_sq_window_change_1d`, `PaperLib.ProbabilityTheory.integral_siegmundNu_sq_window_change_multivariate`: window-change integral substitution $u = b / \sqrt{L t}$ for general continuous functions on $(0, \infty)$ and its one-dimensional and multivariate $\nu^2$ specializations.

**Literature-linked results**

- *theorem, close match* — Series summability, positivity, 2/x² upper bound and small-x limit ν(0⁺) = 1, Spitzer-Sparre Andersen negative-drift Gaussian walk survival identity, and ρ₊ properties. (32 declarations; Siegmund 1985)
- *theorem, close match* — Univariate and multivariate window-change Jacobian integral identities for ν(x)² in scanning generalized likelihood ratio approximations. (4 declarations; Siegmund & Yakir 2000)

**Sources**: [Siegmund 1985](https://doi.org/10.1007/978-1-4757-1862-1), *Sequential Analysis: Tests and Confidence Intervals*; [Siegmund & Yakir 2000](https://doi.org/10.2307/3318574), *Tail Probabilities for the Null Distribution of Scanning Statistics*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Polynomial Stitched Boundaries and Uncentered Empirical-Bernstein Confidence Sequences

`PaperLib.Statistics.Sequential.StitchedBoundary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sequential/StitchedBoundary.lean) · 37 public theorems · 9 definitions · 1,444 lines

Flags: 2 formalization caveats

Building on `PaperLib.Statistics.Sequential.ConfidenceSequence`, this module develops the polynomial stitched boundary (iterated-logarithm boundary via geometric intrinsic-time slicing) and the uncentered empirical-Bernstein exponential supermartingale kernel:

- **Polynomial stitched boundaries**: `stitchedLog v α`, `stitchedSubgaussianBoundary v α`, and `stitchedSubgammaBoundary B v α`, together with strict positivity (`> 3 / 10` for `stitchedLog` on `α ∈ (0, 1]`), monotonicity in the variance proxy `v` and scale `B`, antitonicity in the confidence level `α`, and the `B = 0` specialization API.
- **Exponential supermartingale and uncentered empirical-Bernstein kernel**: general one-step exponential test supermartingale and e-process criterion `isTestSupermartingale_exp_sub` and `isEProcess_exp_sub`, the scalar inequality `exp (u - u ^ 2 / (2 * (1 - β))) ≤ 1 + u` on `|u| ≤ β < 1`, conditional integrability and unit conditional expectation bounds for uncentered empirical-Bernstein increments, and predictable `{0, 1}`-gating (`condExp_exp_gate_le_one`).
- **Time-uniform polynomial stitched boundary crossing**: one-sided and two-sided infinite-horizon crossing inequalities (`measureReal_exists_ge_stitchedSubgammaBoundary_le` and `measureReal_exists_abs_ge_stitchedSubgammaBoundary_le`), gated uncentered empirical-Bernstein corollaries for bounded conditional-mean deviations, and sub-Gaussian specializations (both at `B = 0` and from direct conditional `c`-sub-Gaussian MGF bounds with optional predictable `{0, 1}`-gating).
- **Nontrivial positive and negative witnesses**: explicit witnesses on `Bool` confirming both the empirical-Bernstein and sub-Gaussian stitched bounds on centered Rademacher increments and the failure of the crossing bound without the e-process assumption.

**Main declarations**

- `ProbabilityTheory.stitchedLog`, `ProbabilityTheory.stitchedSubgaussianBoundary`, `ProbabilityTheory.stitchedSubgammaBoundary`, and their `_def`, positivity, monotonicity, antitonicity, and zero-scale simplification lemmas.
- `ProbabilityTheory.isTestSupermartingale_exp_sub`, `ProbabilityTheory.isEProcess_exp_sub`, `ProbabilityTheory.exp_sub_sq_div_le_one_add`, `ProbabilityTheory.integrable_exp_eb_step`, `ProbabilityTheory.condExp_exp_eb_step_le_one`, `ProbabilityTheory.integrable_exp_gate`, `ProbabilityTheory.condExp_exp_gate_le_one`.
- `ProbabilityTheory.measureReal_exists_ge_stitchedSubgammaBoundary_le`, `ProbabilityTheory.measureReal_exists_abs_ge_stitchedSubgammaBoundary_le`, `ProbabilityTheory.measureReal_exists_ge_stitchedSubgammaBoundary_of_abs_le`, `ProbabilityTheory.measureReal_exists_abs_ge_stitchedSubgammaBoundary_of_abs_le`.
- `ProbabilityTheory.measureReal_exists_ge_stitchedSubgaussianBoundary_le`, `ProbabilityTheory.measureReal_exists_abs_ge_stitchedSubgaussianBoundary_le`, `ProbabilityTheory.measureReal_exists_ge_stitchedSubgaussianBoundary_of_condExp_gated`, `ProbabilityTheory.measureReal_exists_abs_ge_stitchedSubgaussianBoundary_of_condExp_gated`, `ProbabilityTheory.measureReal_exists_ge_stitchedSubgaussianBoundary_of_condExp`, `ProbabilityTheory.measureReal_exists_abs_ge_stitchedSubgaussianBoundary_of_condExp`.
- `ProbabilityTheory.exists_nontrivial_stitchedSubgaussianBoundary_witness_and_sharpness`.

**Literature-linked results**

- *theorem, exact match* — Uncentered empirical-Bernstein one-step exponential bound and polynomial stitched sub-gamma and sub-Gaussian time-uniform boundary-crossing inequalities. (3 declarations; Howard, Ramdas, McAuliffe & Sekhon 2021)

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Siegmund 1985](https://doi.org/10.1007/978-1-4757-1862-1), *Sequential Analysis: Tests and Confidence Intervals*; [Howard, Ramdas, McAuliffe & Sekhon 2021](https://doi.org/10.1214/20-aos1991), *Time-uniform, nonparametric, nonasymptotic confidence sequences*


### Head-Started CUSUM Processes, Two-Sided Exit Renewal, and Pollak–Siegmund Survival Bounds

`PaperLib.Statistics.Sequential.StochasticMonotonicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sequential/StochasticMonotonicity.lean) · 45 public theorems · 5 definitions · 1,388 lines

This module formalizes stochastic monotonicity, renewal decompositions, and survival-conditioned tail bounds for Page's discrete-time cumulative sum (CUSUM) sequential change-point procedure:

1. **Head-started CUSUM process and positive-time stopping time**: `headCusumProcess Z x` starting at `W_0^{(x)} = x` with recursion `W_{n + 1}^{(x)} = max (W_n^{(x)} + Z_n) 0`, its closed-form representation `max (x + S_n) W_n` for `0 ≤ x`, monotonicity and subadditivity in the head start, pathwise Markov time-shift composition, and positive-time alarm stopping time `headCusumStoppingTime Z x b = inf {n ≥ 1 : b ≤ W_n^{(x)}}` with shift-renewal identities.
2. **Finiteness and two-sided exit renewal decomposition**: finiteness of expected head-started CUSUM stopping times under i.i.d. increments with positive probability of a positive step, the two-sided random-walk exit time `twoSidedExitTime Z x b` from `(-x, b - x)`, finiteness under either positive step support or negative drift, and the exact renewal identity expressing `E[T^{(x)}(b)]` via `E[σ(x, b)]` and `E[T^{(0)}(b)]`.
3. **Pollak–Siegmund survival correlation inequality and Ville exponential tail bound**: Theorem 1 of Pollak and Siegmund (1986) showing negative association between `{x ≤ W_n}` and survival `{n < τ_CUSUM(b)}` for mutually independent increments, time-reversed exponential supermartingale tail bounds `P(x ≤ W_n) ≤ exp(-x)` via Ville's inequality when `E[exp(Z_k)] ≤ 1`, and the resulting survival-factored tail bound `P(x ≤ W_n, n < τ_CUSUM(b)) ≤ exp(-x) P(n < τ_CUSUM(b))`.

**Main declarations**

- `ProbabilityTheory.headCusumProcess`, `ProbabilityTheory.headCusumProcess_eq_max`, `ProbabilityTheory.headCusumProcess_mono_headStart`, `ProbabilityTheory.headCusumProcess_le_cusumProcess_add`, `ProbabilityTheory.headCusumProcess_add_time`.
- `ProbabilityTheory.headCusumStoppingTime`, `ProbabilityTheory.headCusumStoppingTime_zero_headStart_eq_cusumStoppingTime`, `ProbabilityTheory.headCusumStoppingTime_antitone_headStart`, `ProbabilityTheory.headCusumStoppingTime_sub_le`, `ProbabilityTheory.headCusumStoppingTime_eq_add_shift`.
- `ProbabilityTheory.twoSidedExitTime`, `ProbabilityTheory.twoSidedExitTime_le_headCusumStoppingTime`, `ProbabilityTheory.lintegral_headCusumStoppingTime_ne_top`, `ProbabilityTheory.lintegral_twoSidedExitTime_ne_top_of_pos`, `ProbabilityTheory.lintegral_twoSidedExitTime_ne_top_of_neg_integral`, `ProbabilityTheory.lintegral_headCusumStoppingTime_eq_twoSidedExit`, `ProbabilityTheory.integral_headCusumStoppingTime_eq_twoSidedExit`.
- `ProbabilityTheory.measureReal_cusumProcess_ge_inter_lt_cusumStoppingTime_le`, `ProbabilityTheory.measureReal_cusumProcess_ge_inter_lt_headCusumStoppingTime_le`, `ProbabilityTheory.measureReal_cusumProcess_ge_le_exp_neg`, `ProbabilityTheory.measureReal_cusumProcess_ge_inter_lt_le_exp_neg_mul`, `ProbabilityTheory.exists_nontrivial_headCusum_renewal_and_survival`.

**Literature-linked results**

- *theorem, close match* — Head-start monotonicity, Siegmund two-sided exit renewal expectation decomposition, and Pollak–Siegmund survival-conditioned exponential tail bounds for CUSUM. (4 declarations; Pollak & Siegmund 1986; Tartakovsky, Nikiforov & Basseville 2014)

**Sources**: [Tartakovsky, Nikiforov & Basseville 2014](https://doi.org/10.1201/b17279), *Sequential Analysis: Hypothesis Testing and Changepoint Detection*; [Siegmund 1985](https://doi.org/10.1007/978-1-4757-1862-1), *Sequential Analysis: Tests and Confidence Intervals*; [Page 1954](https://doi.org/10.1093/biomet/41.1-2.100), *Continuous Inspection Schemes*; [Pollak & Siegmund 1986](https://doi.org/10.2307/3214131), *Convergence of quasi-stationary to stationary distributions for stochastically monotone Markov processes*


### Stitched Iterated-Logarithm and One-Sided Normal-Mixture Sub-Gaussian Boundaries

`PaperLib.Statistics.Sequential.SubgaussianMixture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sequential/SubgaussianMixture.lean) · 21 public theorems · 5 definitions · 1,229 lines

Flags: 2 formalization caveats

Building on `PaperLib.Statistics.Sequential.ConfidenceSequence`, this module develops two anytime-valid sub-Gaussian boundary-crossing inequalities due to Robbins (1970) and Howard, Ramdas, McAuliffe, and Sekhon (2021):

- **Geometric-epoch stitching and finite law of the iterated logarithm (LIL)**: dyadic geometric epochs `k ∈ [2 ^ m, 2 ^ (m + 1))` with rational linear tangent approximations `(1, 7 / 10)` on `[1, 2]` and midpoint convexity of `(m + 1) ^ (-7 / 5)` yield the universal stitched boundary `howardLILBoundary c α k = 1.7 * √(c * k * (log (log (2 * k)) + 0.72 * log (5.2 / α)))` with infinite-horizon crossing probability at most `α` for all `α ∈ (0, 1)`, together with its finite prefix specialization and calibrated anytime-valid p-value `howardLILPValue`.
- **One-sided half-normal mixture e-process and normal-mixture boundary**: integrating the exponential tilting family `subgaussianExpProcess X c lam` against the half-normal prior density `√(2 * c * ρ / π) * exp (-c * ρ * lam ^ 2 / 2)` on `(0, ∞)` produces the closed-form test supermartingale and e-process `halfNormalMixtureProcess X c ρ n ω = 2 * √(ρ / (n + ρ)) * exp ((∑_{k < n} X_k)^2 / (2 * c * (n + ρ))) * Φ((∑_{k < n} X_k) / √(c * (n + ρ)))`, yielding the one-sided normal-mixture uniform boundary `normalMixtureBoundary` with log factor `log (1 + √((k + ρ) / (4 * ρ)) / α) = log (1 + √((k + ρ) / ρ) / (2 * α))` and calibrated p-value `normalMixturePValue`.
- **Rademacher example**: explicit verification of the hypotheses on `Bool` under fair Bernoulli laws.

**Main declarations**

- `ProbabilityTheory.howardLILBoundary`, `ProbabilityTheory.howardLILBoundary_def`, `ProbabilityTheory.measureReal_exists_pos_sum_ge_howardLILBoundary_le`, `ProbabilityTheory.measureReal_exists_Icc_sum_ge_howardLILBoundary_le`, `ProbabilityTheory.howardLILPValue`, `ProbabilityTheory.measureReal_howardLILPValue_le`.
- `ProbabilityTheory.halfNormalMixtureProcess`, `ProbabilityTheory.halfNormalMixtureProcess_eq_integral`, `ProbabilityTheory.isTestSupermartingale_halfNormalMixtureProcess`, `ProbabilityTheory.isEProcess_halfNormalMixtureProcess`, `ProbabilityTheory.normalMixtureBoundary`, `ProbabilityTheory.measureReal_exists_pos_sum_ge_normalMixtureBoundary_le`, `ProbabilityTheory.measureReal_exists_Icc_sum_ge_normalMixtureBoundary_le`, `ProbabilityTheory.normalMixturePValue`, `ProbabilityTheory.measureReal_normalMixturePValue_le`.
- `ProbabilityTheory.exists_nontrivial_subgaussian_mixture_witness`.

**Literature-linked results**

- *theorem, exact match* — Finite law-of-the-iterated-logarithm crossing bound, test-supermartingale property of the half-normal mixture process, and anytime-valid normal-mixture boundary and p-value guarantees. (4 declarations; Robbins 1970; Howard, Ramdas, McAuliffe & Sekhon 2021)

**Sources**: [Siegmund 1985](https://doi.org/10.1007/978-1-4757-1862-1), *Sequential Analysis: Tests and Confidence Intervals*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Robbins 1970](https://doi.org/10.1214/aoms/1177696786), *Statistical Methods Related to the Law of the Iterated Logarithm*; [Howard, Ramdas, McAuliffe & Sekhon 2021](https://doi.org/10.1214/20-aos1991), *Time-uniform, nonparametric, nonasymptotic confidence sequences*


### Symmetric Ternary Krichevsky–Trofimov Sequential Prediction

`PaperLib.Statistics.Sequential.TernaryKrichevskyTrofimov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sequential/TernaryKrichevskyTrofimov.lean) · 36 public theorems · 9 definitions · 707 lines

This module develops paper-independent sequential prediction and redundancy theory for the symmetric ternary Dirichlet-multinomial model with Dirichlet prior $\mathrm{Dir}(1/3, 1/3, 1/3)$ on the $2$-simplex:

1. **Sequential predictive probabilities**: for action counts $(r, g, u) \in \mathbb{N}^3$, we define `ProbabilityTheory.ternaryKTResetProb`, `ProbabilityTheory.ternaryKTGrowProb`, and `ProbabilityTheory.ternaryKTMaintainProb`, prove positivity and unit-sum normalization, and assemble `ProbabilityTheory.ternaryKTPredictiveVec` and `ProbabilityTheory.ternaryKTPredictiveDist : PMF (Fin 3)`.
2. **Dirichlet marginal weights and exact simplex integral**: we define the closed-form Gamma ratio `ProbabilityTheory.ternaryDirichletWeight` and the $2$-simplex integral `ProbabilityTheory.ternaryDirichletIntegral` against `TauCeti.Probability.dirichletMeasure`, prove their exact equality, establish one-step multiplicative updates, and prove unit-sum normalization over all length-$n$ ternary sequences `Fin n → Fin 3`.
3. **Non-asymptotic redundancy upper bounds**: we establish the explicit code-length bounds `ProbabilityTheory.ternaryDirichletNegLogWeight_le_two_mul_log` and `ProbabilityTheory.ternaryDirichletNegLogWeight_le` with explicit linear constant `ProbabilityTheory.ternaryDirichletCodeConst = 10`.

**Public declarations** (extracted from source; the module docstring lists none)

`ternaryKTResetProb`, `ternaryKTResetProb_def`, `ternaryKTResetProb_apply`, `ternaryKTGrowProb`, `ternaryKTGrowProb_def`, `ternaryKTGrowProb_apply`, `ternaryKTMaintainProb`, `ternaryKTMaintainProb_def`, `ternaryKTMaintainProb_apply`, `ternaryKTResetProb_pos`, `ternaryKTGrowProb_pos`, `ternaryKTMaintainProb_pos`, `ternaryKTResetProb_add_ternaryKTGrowProb_add_ternaryKTMaintainProb`, `ternaryKTPredictiveVec`, `ternaryKTPredictiveVec_def`, `ternaryKTPredictiveVec_apply`, `ternaryKTPredictiveVec_zero`, `ternaryKTPredictiveVec_one`, `ternaryKTPredictiveVec_two`, `ternaryKTPredictiveVec_pos`, `isProbDist_ternaryKTPredictiveVec`, `ternaryKTPredictiveDist`, `ternaryKTPredictiveDist_def`, `ternaryKTPredictiveDist_apply`, `ternaryDirichletWeight`, `ternaryDirichletWeight_def`, `ternaryDirichletWeight_apply`, `ternaryDirichletWeight_pos`, `ternaryDirichletWeight_zero`, `ternaryDirichletWeight_succ_reset`, `ternaryDirichletWeight_succ_grow`, `ternaryDirichletWeight_succ_maintain`, `ternaryDirichletIntegral`, `ternaryDirichletIntegral_def`, `ternaryDirichletIntegral_apply`, `ternaryDirichletIntegral_eq_ternaryDirichletWeight`, `seqCountFin3`, `seqCountFin3_def`, `seqCountFin3_apply`, `sum_seqCountFin3_eq` …

**Literature-linked results**

- *theorem, narrower than source* — Exact Dirichlet integral representation and logarithmic sequential coding redundancy bound for the symmetric ternary Krichevsky–Trofimov estimator. (4 declarations; Krichevsky & Trofimov 1981)

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [Krichevsky & Trofimov 1981](https://doi.org/10.1109/tit.1981.1056331), *The performance of universal encoding*


### Thompson Sampling Pull-Count Decomposition and Tightness

`PaperLib.Statistics.Sequential.ThompsonSampling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sequential/ThompsonSampling.lean) · 4 public theorems · 5 definitions · 598 lines

This module establishes the finite-time expected pull-count decomposition for Thompson sampling policies with respect to a filtration, its specialization to argmax policies driven by conditionally independent posterior scores, and an explicit Bernoulli sharpness witness showing that the additive `+ 1` remainder cannot be omitted.

**Main declarations**

- `ProbabilityTheory.thompsonSampling_pullCount_le_of_condExp`: expected pull-count upper bound for any adapted selection policy satisfying conditional exploration and exploitation bounds.
- `ProbabilityTheory.thompsonSampling_pullCount_le`: argmax posterior-score specialization deriving the conditional exploration inequality from `CondIndepSet`.
- `ProbabilityTheory.not_thompsonSampling_pullCount_le_without_one`: counterexample on `ℕ → Bool` showing that dropping `+ 1` from the bound fails even when all hypotheses hold.
- `ProbabilityTheory.exists_thompsonSampling_pullCount_witness`: non-vacuity and sharpness witness satisfying all hypotheses of `ProbabilityTheory.thompsonSampling_pullCount_le` with `1 = 0+0+1`.
- `\label{stat:ts:sec}`, adapting T. Lattimore and C. Szepesvári (*Bandit Algorithms*, Cambridge University Press, 2020, Ch. 36, Theorem 36.2, with the repaired `+ 1` exploitation-tail term):
- `\label{stat:ts:thm-condexp}`: `thompsonSampling_pullCount_le_of_condExp`.
- `\label{stat:ts:thm-argmax}`: `thompsonSampling_pullCount_le`.
- `\label{stat:ts:prop-counterexample}`: `not_thompsonSampling_pullCount_le_without_one`.
- `\label{stat:ts:prop-witness}`: `exists_thompsonSampling_pullCount_witness`.

**Literature-linked results**

- *theorem, close match* — Finite-time expected suboptimal-arm pull-count decomposition for Thompson sampling with additive +1 exploitation remainder and sharpness counterexample. (3 declarations; Lattimore & Szepesvári 2020)

**Sources**: [Lattimore & Szepesvári 2020](https://doi.org/10.1017/9781108571401), *Bandit Algorithms*


### Two-Stage Simultaneous Normal Estimation and Indifference-Zone Ranking

`PaperLib.Statistics.Sequential.TwoStageNormal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sequential/TwoStageNormal.lean) · 36 public theorems · 7 definitions · 1,160 lines

Flags: 2 formalization caveats

This module formalizes the two-stage sequential procedure of Stein (1945) and Bechhofer, Dunnett, and Sobel (1954) for simultaneous fixed-width confidence estimation and indifference-zone ranking of normal population means with heterogeneous known variance weights $a_j > 0$ and an unknown common noise scale $\sigma \ge 0$, under standard Lean axioms.

**Main definitions**

- `ProbabilityTheory.stageOneSampleMean`: stage-one sample mean $\bar{y}_j^{(1)} = r_0^{-1} \sum_{r=0}^{r_0-1} y_{j,r}$ for population $j$.
- `ProbabilityTheory.pooledWeightedSampleVar`: pooled weighted stage-one sample variance $S_0^2 = (d(r_0 - 1))^{-1} \sum_j a_j^{-1} \sum_{r=0}^{r_0-1} (y_{j,r} - \bar{y}_j^{(1)})^2$.
- `ProbabilityTheory.twoStageRepCount`: data-dependent total replication count $R_j = \max(r_0, \lceil a_j h^2 \max(s^2, 0) / \Delta^2 \rceil_+)$.
- `ProbabilityTheory.twoStageSampleMean`: two-stage sample mean estimator $\hat{\mu}_j = R_j^{-1} \sum_{r=0}^{R_j-1} y_{j,r}$.
- `ProbabilityTheory.twoStageCriticalConst`: variance-free critical multiplier $h(d, r_0, \alpha) > 0$.

**Main results**

- `ProbabilityTheory.indepFun_stageOneSampleMean_pooledWeightedSampleVar`, `ProbabilityTheory.indepFun_stageOne_stageTwoInnovations`, `ProbabilityTheory.indepFun_pooledWeightedSampleVar_stageOneMean_and_stageTwo`: Cochran stage-one independence of sample means, pooled sample variance, and stage-two innovations via orthogonal projection of `stdGaussian`.
- `ProbabilityTheory.hasLaw_pooledWeightedSampleVar_chiSquared`: chi-squared law $\chi^2_{d(r_0 - 1)}$ of $d(r_0 - 1) S_0^2 / \sigma^2$.
- `ProbabilityTheory.measureReal_forall_abs_twoStageSampleMean_sub_lt_ge` and `ProbabilityTheory.measureReal_twoStageSampleMean_ranking_ge`: Stein simultaneous fixed-width confidence and Bechhofer–Dunnett–Sobel indifference-zone ranking guarantees of coverage at least $1 - \alpha$ for all $\sigma \ge 0$.
- `ProbabilityTheory.exists_sigma_fixedSampleMean_measureReal_lt`: Dantzig (1940) fixed-sample impossibility showing no deterministic sample size achieves uniform coverage.

**Literature-linked results**

- *theorem, close match* — Chi-squared law and stage-one independence of the pooled sample variance, variance-free simultaneous fixed-width confidence and indifference-zone ranking guarantees, and Dantzig single-stage impossibility. (5 declarations; Stein 1945; Bechhofer, Dunnett & Sobel 1954)

**Sources**: [Siegmund 1985](https://doi.org/10.1007/978-1-4757-1862-1), *Sequential Analysis: Tests and Confidence Intervals*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Stein 1945](https://doi.org/10.1214/aoms/1177731088), *A Two-Sample Test for a Linear Hypothesis Whose Power is Independent of the Variance*; [Bechhofer, Dunnett & Sobel 1954](https://doi.org/10.2307/2333014), *A Two-Sample Multiple Decision Procedure for Ranking Means of Normal Populations with a Common Unknown Variance*


### Hoeffding Sample-Mean Concentration, Stochastic Bandits, and the UCB1 Policy

`PaperLib.Statistics.Sequential.UpperConfidenceBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sequential/UpperConfidenceBound.lean) · 51 public theorems · 14 definitions · 994 lines

Flags: 2 formalization caveats

This module develops Chernoff–Hoeffding concentration inequalities for empirical sample means of bounded independent random variables, the finite-armed stochastic multi-armed bandit model (optimal arm mean, suboptimality gaps, pull counts, and pseudo-regret decomposition), and the upper confidence bound policy UCB1 with its finite-time logarithmic regret guarantee under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.empiricalSampleMean`, `ProbabilityTheory.measureReal_empiricalSampleMean_sub_ge_le_of_mem_Icc`, `ProbabilityTheory.measureReal_sub_empiricalSampleMean_ge_le_of_mem_Icc`, `ProbabilityTheory.measureReal_abs_empiricalSampleMean_sub_ge_le_of_mem_Icc`, `ProbabilityTheory.measureReal_empiricalSampleMean_sub_ge_le`, `ProbabilityTheory.measureReal_add_le_empiricalSampleMean_le`, `ProbabilityTheory.measureReal_sub_empiricalSampleMean_ge_le`, `ProbabilityTheory.measureReal_empiricalSampleMean_add_lt_le`, `ProbabilityTheory.measureReal_abs_empiricalSampleMean_sub_ge_le`.
- `ProbabilityTheory.optimalArmMean`, `ProbabilityTheory.armGap`, `ProbabilityTheory.armPullCount`, `ProbabilityTheory.sum_armPullCount_eq`, `ProbabilityTheory.banditPseudoRegret`, `ProbabilityTheory.banditPseudoRegret_eq_sum_armGap_mul_integral`, `ProbabilityTheory.banditPseudoRegret_nonneg`.
- `ProbabilityTheory.ucbBonus`, `ProbabilityTheory.ucbScore`, `ProbabilityTheory.exp_neg_two_mul_sq_sqrt_neg_log_div`, `ProbabilityTheory.exp_neg_two_mul_ucbBonus_sq`, `ProbabilityTheory.IsUCB1Play`, `ProbabilityTheory.ucb1Play`, `ProbabilityTheory.isUCB1Play_ucb1Play`, `ProbabilityTheory.integral_armPullCount_le_of_isUCB1Play`, `ProbabilityTheory.banditPseudoRegret_le_of_isUCB1Play`, `ProbabilityTheory.banditPseudoRegret_ucb1Play_le`.
- `ProbabilityTheory.exists_bernoulliTwoArm_ucb1Play_regret_le`, `ProbabilityTheory.exists_bernoulliTwoArm_ucb1Play_lt_uniform`.
- Following W. Hoeffding (*J. Amer. Statist. Assoc.* 58 (1963), 13–30), H. Robbins (*Bull. Amer. Math. Soc.* 58 (1952), 527–535), P. Auer, N. Cesa-Bianchi, and P. Fischer (*Machine Learning* 47 (2002), 235–256), and T. Lattimore and C. Szepesvári (*Bandit Algorithms*, Cambridge University Press, 2020, Ch. 7):
- `\label{def:ucb_empirical_sample_mean}`: `empiricalSampleMean`, `empiricalSampleMean_def`, `empiricalSampleMean_apply`, `empiricalSampleMean_zero`, `empiricalSampleMean_one`.
- `\label{thm:ucb_hoeffding_bounded}`: `measureReal_empiricalSampleMean_sub_ge_le_of_mem_Icc`, `measureReal_sub_empiricalSampleMean_ge_le_of_mem_Icc`, `measureReal_abs_empiricalSampleMean_sub_ge_le_of_mem_Icc`.
- `\label{cor:ucb_hoeffding_unit}`: `measureReal_empiricalSampleMean_sub_ge_le`, `measureReal_add_le_empiricalSampleMean_le`, `measureReal_sub_empiricalSampleMean_ge_le`, `measureReal_empiricalSampleMean_add_lt_le`, `measureReal_abs_empiricalSampleMean_sub_ge_le`.
- `\label{def:ucb_bandit_model}`: `optimalArmMean`, `armGap`, `armPullCount`, `sum_armPullCount_eq`, `banditPseudoRegret`.
- `\label{prop:ucb_regret_decomposition}`: `banditPseudoRegret_eq_sum_armGap_mul_integral`, `banditPseudoRegret_nonneg`.
- `\label{def:ucb_bonus_and_policy}`: `ucbBonus`, `ucbScore`, `IsUCB1Play`, `ucb1Play`.
- `\label{lem:ucb_radius_inversion}`: `exp_neg_two_mul_sq_sqrt_neg_log_div`, `sqrt_neg_log_rpow_neg_two_div`, `sqrt_neg_log_rpow_neg_four_div`, `exp_neg_two_mul_ucbBonus_sq`.
- `\label{prop:ucb_canonical_policy}`: `ucb1Play_of_lt_card`, `isUCB1Play_ucb1Play`.
- `\label{thm:ucb_pull_count_bound}`: `integral_armPullCount_le_of_isUCB1Play`.
- `\label{cor:ucb_logarithmic_regret}`: `banditPseudoRegret_le_of_isUCB1Play`, `banditPseudoRegret_ucb1Play_le`.
- `\label{prop:ucb_bernoulli_separation}`: `exists_bernoulliTwoArm_ucb1Play_regret_le`, `exists_bernoulliTwoArm_ucb1Play_lt_uniform`.

**Literature-linked results**

- *theorem, exact match* — Hoeffding concentration for bounded empirical means, Wald–Robbins pseudo-regret pull-count decomposition, and finite-time logarithmic pseudo-regret bound for UCB1. (4 declarations; Hoeffding 1963; Auer, Cesa-Bianchi & Fischer 2002; Lattimore & Szepesvári 2020)

**Sources**: [Lattimore & Szepesvári 2020](https://doi.org/10.1017/9781108571401), *Bandit Algorithms*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Auer, Cesa-Bianchi & Fischer 2002](https://doi.org/10.1023/a:1013689704352), *Finite-time Analysis of the Multiarmed Bandit Problem*; [Robbins 1952](https://doi.org/10.1090/s0002-9904-1952-09620-8), *Some aspects of the sequential design of experiments*; [Hoeffding 1963](https://doi.org/10.1080/01621459.1963.10500830), *Probability Inequalities for Sums of Bounded Random Variables*


### Matrix-Weighted Norms and Self-Normalized Vector Martingale Bounds

`PaperLib.Statistics.Sequential.VectorSelfNormalized` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sequential/VectorSelfNormalized.lean) · 67 public theorems · 5 definitions · 1,067 lines

Flags: 1 formalization caveat

Formalizes matrix-weighted Euclidean norms, Loewner antitonicity of matrix inversion, the multivariate Gaussian Laplace mixture identity, and the time-uniform self-normalized bound for vector-valued martingales (Abbasi-Yadkori, Pál, and Szepesvári 2011, Theorem 1 and Lemmas 8–9; Lattimore and Szepesvári 2020, Theorem 20.4) over `EuclideanSpace ℝ ι` for `[Fintype ι]` and `[DecidableEq ι]`, under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.matrixNorm` and `ProbabilityTheory.inv_le_inv_of_posDef_le`: matrix-weighted norm `‖x‖_V = √(xᵀ V x)` extending `ProbabilityTheory.matrixQuadForm`, dual Cauchy–Schwarz, Loewner monotonicity and inverse antitonicity, and coercive operator lower bound.
- `ProbabilityTheory.vectorSelfNormMixture`, `ProbabilityTheory.integral_exp_multivariateGaussian_eq_vectorSelfNormMixture`, and `ProbabilityTheory.integral_exp_scaled_multivariateGaussian_eq`.
- `ProbabilityTheory.vectorMartingaleSum`, `ProbabilityTheory.vectorGramSum`, `ProbabilityTheory.vectorExpProcess`, `ProbabilityTheory.supermartingale_vectorExpProcess_of_hasCondSubgaussianMGF`, and `ProbabilityTheory.supermartingale_vectorExpProcess_of_indep_hasSubgaussianMGF`.
- `ProbabilityTheory.measureReal_exists_matrixNorm_inv_gt_le_of_supermartingale`, `ProbabilityTheory.measureReal_exists_matrixNorm_inv_gt_le_of_hasCondSubgaussianMGF`, `ProbabilityTheory.measureReal_exists_matrixNorm_inv_gt_le_of_indep_hasSubgaussianMGF` (with `ENNReal`, `1 - δ`, and ridge-regularized `λ • I + V̄_t` forms), plus `Fin 2` witnesses.

**Literature-linked results**

- *theorem, exact match* — Time-uniform self-normalized concentration inequalities for vector-valued martingales with conditionally sub-Gaussian increments. (3 declarations; Lattimore & Szepesvári 2020; Howard, Ramdas, McAuliffe & Sekhon 2021)

**Sources**: [Lattimore & Szepesvári 2020](https://doi.org/10.1017/9781108571401), *Bandit Algorithms*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Howard, Ramdas, McAuliffe & Sekhon 2021](https://doi.org/10.1214/20-aos1991), *Time-uniform, nonparametric, nonasymptotic confidence sequences*


### Stopped Supermartingales, Fatou Optional Stopping, and Ville's Maximal Inequality

`PaperLib.Statistics.Sequential.Ville` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sequential/Ville.lean) · 44 public theorems · 4 definitions · 859 lines

This module develops discrete-time optional stopping, Fatou optional stopping at unbounded stopping times, Ville's finite- and infinite-horizon maximal inequalities for nonnegative supermartingales, and the conditional Radon–Nikodym density martingale linking change of measure to anytime-valid sequential inference:

- **Bounded optional stopping and stopped processes**: integrability of `stoppedValue` at bounded stopping times for Banach-space-valued supermartingales and martingales, antitonicity of expectations for ordered-Banach-valued supermartingales, invariance of expectations for Banach-valued martingales, and preservation of `Supermartingale` and `Martingale` under `stoppedProcess` at arbitrary stopping times `τ : Ω → WithTop ℕ`.
- **Fatou optional stopping at unbounded stopping times**: for any nonnegative real supermartingale `f` on a σ-finite filtration and any stopping time `τ : Ω → WithTop ℕ`, the finite-horizon indicator `{ω | τ ω ≠ ⊤}.indicator (stoppedValue f τ)` is integrable and satisfies `∫ ω in {ω | τ ω ≠ ⊤}, stoppedValue f τ ω ∂μ ≤ ∫ ω, f 0 ω ∂μ`, avoiding Mathlib's totalized arbitrary index value of `stoppedValue` at `⊤`.
- **Ville's maximal inequality**: closed-threshold, finite-horizon, strict-threshold, running `ℝ≥0∞`-supremum, real-measure division, and level-`1 / α` anytime-valid maximal bounds for nonnegative supermartingales.
- **Conditional Radon–Nikodym density martingale**: `condRNProcess ν μ ℱ`, its martingale and nonnegativity laws, singular Lebesgue defect inequality `≤ ν.real A` (with full `iff` characterization `∫ ω, condRNProcess ν μ ℱ n ω ∂μ = ν.real Set.univ ↔ ν ≪ μ`), stopped integrability and set-integral domination on `E ∩ {ω | τ ω ≠ ⊤}` for `ℱ_τ`-measurable events `E`, change-of-measure bridge to `TauCeti.Probability.Martingale.WithDensity`, and nontrivial tightness and singular-defect witnesses on `Bool`.

**Main declarations**

- `MeasureTheory.Supermartingale.integrable_stoppedValue`, `MeasureTheory.Supermartingale.expected_stoppedValue_antitone`, `MeasureTheory.Supermartingale.expected_stoppedValue_le`, `MeasureTheory.Supermartingale.stoppedProcess`: bounded optional stopping and stopped-process stability for supermartingales.
- `MeasureTheory.Martingale.integrable_stoppedValue`, `MeasureTheory.Martingale.expected_stoppedValue_eq`, `MeasureTheory.Martingale.expected_stoppedValue_eq_zero`, `MeasureTheory.Martingale.stoppedProcess_nat`: bounded optional stopping and discrete-time stopped-process stability for Banach-valued martingales.
- `MeasureTheory.Supermartingale.lintegral_ofReal_stoppedValue_indicator_le`, `MeasureTheory.Supermartingale.integrable_stoppedValue_indicator`, `MeasureTheory.Supermartingale.integral_stoppedValue_indicator_le`, `MeasureTheory.Supermartingale.setIntegral_stoppedValue_ne_top_le`, `MeasureTheory.Supermartingale.integrable_stoppedValue_of_ae_ne_top`, `MeasureTheory.Supermartingale.integral_stoppedValue_le_of_ae_ne_top`: Fatou optional stopping for nonnegative supermartingales at unbounded stopping times.
- `MeasureTheory.Supermartingale.mul_measure_exists_ge_le`, `MeasureTheory.Supermartingale.mul_measure_exists_le_ge_le`, `MeasureTheory.Supermartingale.mul_measure_exists_gt_le`, `MeasureTheory.Supermartingale.mul_measure_le_iSup_le`, `MeasureTheory.Supermartingale.mul_measure_le_iSup_ennreal_le`, `MeasureTheory.Supermartingale.measureReal_exists_ge_le_div`, `MeasureTheory.Supermartingale.measureReal_exists_one_div_le_le`: Ville's maximal inequalities.
- `MeasureTheory.condRNProcess`, `MeasureTheory.martingale_condRNProcess`, `MeasureTheory.integral_condRNProcess_eq_iff_absolutelyContinuous`, `MeasureTheory.setIntegral_condRNProcess_le`, `MeasureTheory.setIntegral_condRNProcess_eq_of_ac`, `MeasureTheory.integrable_stoppedValue_condRNProcess_indicator`, `MeasureTheory.setIntegral_stoppedValue_condRNProcess_le`, `MeasureTheory.setIntegral_stoppedValue_condRNProcess_eq_of_ac`, `MeasureTheory.StronglyAdapted.martingale_withDensity_iff_condRNProcess`: conditional Radon–Nikodym density martingale and change-of-measure stopped set-integral bounds.
- `ProbabilityTheory.exists_nontrivial_ville_tight`, `ProbabilityTheory.exists_nontrivial_condRNProcess_strict_lt`: nontrivial witnesses on `Bool` exhibiting equality in Ville's inequality and strict singular defect when `¬ (ν ≪ μ)`.

**Literature-linked results**

- *theorem, close match* — Fatou optional stopping at unbounded stopping times, finite- and infinite-horizon Ville maximal inequalities, supermartingale/martingale laws of conditional Radon–Nikodym processes, and tightness of Ville's bound. (6 declarations; Ramdas, Grünwald, Vovk & Shafer 2023; Kallenberg 2021)

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Siegmund 1985](https://doi.org/10.1007/978-1-4757-1862-1), *Sequential Analysis: Tests and Confidence Intervals*; [Ramdas, Grünwald, Vovk & Shafer 2023](https://doi.org/10.1214/23-sts894), *Game-Theoretic Statistics and Safe Anytime-Valid Inference*


### Wald's Exponential Fundamental Identity and Upper-Tilt Sharpness

`PaperLib.Statistics.Sequential.WaldExponential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sequential/WaldExponential.lean) · 22 public theorems · 2 definitions · 832 lines

This module establishes Wald's exponential fundamental identity (`\label{thm:wald_fundamental_identity}`), its `IsTestMartingale`/`IsEProcess` laws, the symmetric Rademacher first-passage Laplace transform and upper-tilt sharpness counterexample (`\label{rem:wald_fundamental_drift_guard}`), and a joint `[Nontrivial]` witness for all three Wald identities.

**Main declarations**

- `waldExpProcess`, `isTestMartingale_waldExpProcess`, `martingale_waldExpProcess`, `isEProcess_waldExpProcess`: Wald's exponential test martingale and e-process.
- `integral_stoppedValue_waldExpProcess_of_le`, `integrable_stoppedValue_waldExpProcess`, `integral_stoppedValue_waldExpProcess`, `integral_stoppedValue_waldExpProcess_of_indep`, `integral_stoppedValue_waldExpProcess_of_iIndepFun`: Wald's fundamental identity.
- `mgf_eq_cosh_of_symm_rademacher`, `ae_ne_top_sInf_partialSumProcess_eq_one`, `integral_cosh_zpow_neg_sInf_partialSumProcess_eq_one`, `integral_stoppedValue_waldExpProcess_sInf_eq_one_of_neg`, `exists_nontrivial_waldExpProcess_drift_guard_counterexample`, `exists_nontrivial_wald_identities_witness`: Rademacher first-passage generating identity, upper-tilt sharpness counterexample, and joint `[Nontrivial]` witness.

**Literature-linked results**

- *theorem, exact match* — Wald's fundamental exponential identity at unbounded stopping times under upper-tilt drift guards and symmetric Rademacher sharpness counterexample. (4 declarations; Wald 1945; Siegmund 1985)

**Sources**: [Siegmund 1985](https://doi.org/10.1007/978-1-4757-1862-1), *Sequential Analysis: Tests and Confidence Intervals*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Wald 1945](https://doi.org/10.1214/aoms/1177731118), *Sequential Tests of Statistical Hypotheses*


### Cumulative Partial Sums, Prefix Filtrations, and Wald's First Identity

`PaperLib.Statistics.Sequential.WaldIdentity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sequential/WaldIdentity.lean) · 39 public theorems · 2 definitions · 779 lines

This module develops cumulative partial-sum processes, general prefix filtrations of sequential observations, discrete stopping-time truncation expectations, and Abraham Wald's first (linear-compensation) stopping-time identity on probability spaces.

**Main declarations**

- `MeasureTheory.IsStoppingTime.integral_untopA_eq_toReal_lintegral_of_le`, `MeasureTheory.IsStoppingTime.tendsto_lintegral_min_toENNReal`, `MeasureTheory.IsStoppingTime.tendsto_toReal_lintegral_min_toENNReal`, `MeasureTheory.IsStoppingTime.ae_ne_top_of_lintegral_toENNReal_ne_top`, `MeasureTheory.tendsto_stoppedValue_min_atTop_of_ne_top`, `MeasureTheory.ae_tendsto_stoppedValue_min_atTop`, `MeasureTheory.IsStoppingTime.ae_tendsto_stoppedValue_min_atTop`: bounded Bochner–Lebesgue bridge, almost-sure finiteness, and monotone/pathwise truncation limits for stopping times.
- `ProbabilityTheory.partialSumProcess`, `ProbabilityTheory.integrable_partialSumProcess`, `ProbabilityTheory.memLp_partialSumProcess`: cumulative partial sum `∑ k ∈ Finset.range n, X k ω` and its `Integrable` and `MemLp` stability.
- `ProbabilityTheory.prefixFiltration`, `ProbabilityTheory.iIndepFun.indep_prefixFiltration`, `ProbabilityTheory.condExp_comp_of_indep`: prefix filtration generated by `(Y_0, …, Y_{n-1})`, step-independence under `iIndepFun`, and conditional expectations of step-independent increments.
- `ProbabilityTheory.martingale_partialSumProcess_sub_mul`, `ProbabilityTheory.submartingale_partialSumProcess_sub_mul`, `ProbabilityTheory.supermartingale_partialSumProcess_sub_mul`: linear drift compensations.
- `ProbabilityTheory.integrable_stoppedValue_partialSumProcess`, `ProbabilityTheory.integral_abs_stoppedValue_partialSumProcess_le`, `ProbabilityTheory.integral_stoppedValue_partialSumProcess`, `ProbabilityTheory.integral_abs_stoppedValue_partialSumProcess_le_of_indep`, `ProbabilityTheory.integral_abs_stoppedValue_partialSumProcess_le_of_iIndepFun`, `ProbabilityTheory.integral_stoppedValue_partialSumProcess_of_iIndepFun`: Wald's first identity.

**Literature-linked results**

- *theorem, exact match* — Wald's first identity E[S_τ] = μ E[τ] for integrable stopping times under adapted conditional-mean and i.i.d. assumptions. (4 declarations; Wald 1945; Siegmund 1985)

**Sources**: [Siegmund 1985](https://doi.org/10.1007/978-1-4757-1862-1), *Sequential Analysis: Tests and Confidence Intervals*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Wald 1945](https://doi.org/10.1214/aoms/1177731118), *Sequential Tests of Statistical Hypotheses*


### Wald's Second Identity

`PaperLib.Statistics.Sequential.WaldMoment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sequential/WaldMoment.lean) · 14 public theorems · 0 definitions · 444 lines

This module establishes Abraham Wald's quadratic (`L²`) stopping-time identity (`\label{thm:wald_second_identity}`) on probability spaces, building on `partialSumProcess` and `prefixFiltration` from `PaperLib.Statistics.Sequential.WaldIdentity`:

- **Quadratic martingale compensation and bounded stopping**: `(S_n) ^ 2 - n * σ_sq` is a martingale when `P[X k | ℱ k] =ᵐ[P] 0` and `P[X k ^ 2 | ℱ k] =ᵐ[P] σ_sq`, yielding `∫ (S_τ) ^ 2 ∂P = σ_sq * E[τ]` for bounded stopping times `τ ≤ N`.
- **Unbounded integrable stopping times**: when `∫⁻ ω, ENat.toENNReal (τ ω) ∂P ≠ ⊤`, the truncated stopped sums `S_{τ ∧ N}` converge `P`-almost everywhere (`ae_tendsto_stoppedValue_partialSumProcess`) and in `L²(P)` (`tendsto_eLpNorm_stoppedValue_partialSumProcess`) to `S_τ ∈ L²(P)`, with `∫ (S_τ) ^ 2 ∂P = σ_sq * E[τ]`.
- **General-mean and centered independent/i.i.d. specializations**: step-independent and `prefixFiltration` i.i.d. versions for `S_τ - τ * ∫ X 0 ∂P` and `ProbabilityTheory.variance`.

**Main declarations**

- `ProbabilityTheory.martingale_partialSumProcess_sq_sub`, `ProbabilityTheory.ae_tendsto_stoppedValue_partialSumProcess`, `ProbabilityTheory.memLp_stoppedValue_partialSumProcess`, `ProbabilityTheory.tendsto_eLpNorm_stoppedValue_partialSumProcess`, `ProbabilityTheory.integral_stoppedValue_partialSumProcess_sq`: quadratic martingale, `P`-almost-sure and `L²(P)` truncation convergence, and Wald's second identity.
- `ProbabilityTheory.memLp_stoppedValue_partialSumProcess_sub_mean_of_indep`, `ProbabilityTheory.integral_stoppedValue_partialSumProcess_sub_mean_sq_of_indep`, `ProbabilityTheory.memLp_stoppedValue_partialSumProcess_sub_mean_of_iIndepFun`, `ProbabilityTheory.integral_stoppedValue_partialSumProcess_sub_mean_sq_of_iIndepFun`: step-independent and i.i.d. `prefixFiltration` specializations.

**Literature-linked results**

- *theorem, exact match* — Wald's second (quadratic) identity E[(S_τ - μ τ)^2] = σ^2 E[τ] via L^2 martingale convergence at integrable stopping times. (3 declarations; Wald 1945; Siegmund 1985)

**Sources**: [Siegmund 1985](https://doi.org/10.1007/978-1-4757-1862-1), *Sequential Analysis: Tests and Confidence Intervals*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Wald 1945](https://doi.org/10.1214/aoms/1177731118), *Sequential Tests of Statistical Hypotheses*


