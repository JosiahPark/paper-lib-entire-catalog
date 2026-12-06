# Hypothesis Testing

Area `PaperLib.Statistics.HypothesisTesting` of DeepMind's PaperLib: 14 modules, 605 public theorems, 130 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdaptiveTranscript` | 24 | Adaptive Markov Transcript Chains and Sequential Binary Hypothesis Testers |
| `Basic` | 110 | Multi-Decision Hypothesis Testing, Directional Procedures, and Pivotal Confidence Intervals |
| `ChernoffStein` | 25 | The Chernoff–Stein Lemma Across Finite-KL, Infinite-KL, and Singular Regimes |
| `ChiSquaredBound` | 47 | Chi-Squared Hypothesis Testing Lower Bounds and Detection Impossibility |
| `GeneralizedNeymanPearson` | 20 | The Generalized Neyman–Pearson Lemma for Convex Moment Images |
| `IntervalConditionalLower/LowerBound` | 15 | Transcript Indistinguishability and Lower Bound for Interval Conditional Uniformity Testing |
| `IntervalConditionalLower/Mixture` | 47 | Multi-Scale Block Mixture for Interval Conditional Lower Bounds |
| `IntervalConditionalLower/Oracle` | 61 | Interval Conditional Sampling Oracle and Adaptive Query Model |
| `LeCamFinite` | 51 | Finite Total Variation Distance and Le Cam's Two-Point Method |
| `MultipleFDR/BenjaminiHochberg` | 84 | Bonferroni, Holm, Benjamini--Hochberg, and Benjamini--Yekutieli Procedures |
| `NeymanPearson/FundamentalLemma` | 71 | Neyman–Pearson Fundamental Lemma, Chernoff–Stein Bounds, and Karlin–Rubin UMP Tests |
| `SteinLemma` | 17 | Stein's Lemma Converse Bounds for Deterministic and Randomized Hypothesis Testing |
| `StudentT` | 11 | Noncentral Student-$t$ Stochastic Monotonicity and Reflection Symmetry |
| `TypeTwoError` | 22 | Optimal Type II Error for Level-$\alpha$ Hypothesis Tests |

### Adaptive Markov Transcript Chains and Sequential Binary Hypothesis Testers

`PaperLib.Statistics.HypothesisTesting.AdaptiveTranscript` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/HypothesisTesting/AdaptiveTranscript.lean) · 24 public theorems · 13 definitions · 388 lines

General measure-theoretic formalization of adaptive $N$-round Markov transcript chains, prefix marginal laws, hybrid chain interpolation, adaptive experiment protocols driven by independent samples from a signal distribution, and sequential two-point hypothesis testers over arbitrary measurable spaces.

**Main declarations**

- **Snoc measurable equivalence and transcript chains**: `Statistics.finSnocMeasurableEquiv`, `Statistics.finSnocMeasurableEquiv_apply`, `Statistics.finSnocMeasurableEquiv_symm_apply`, `Statistics.TranscriptChain`, `Statistics.TranscriptChain.instIsMarkovKernelStep`, `Statistics.TranscriptChain.ext`, `Statistics.TranscriptChain.prefixLaw`, `Statistics.TranscriptChain.prefixLaw_zero`, `Statistics.TranscriptChain.prefixLaw_succ`, `Statistics.TranscriptChain.instIsProbabilityMeasurePrefixLaw`, `Statistics.TranscriptChain.fullLaw`, `Statistics.TranscriptChain.fullLaw_def`, `Statistics.TranscriptChain.instIsProbabilityMeasureFullLaw`, `Statistics.TranscriptChain.swapAt`, `Statistics.TranscriptChain.swapAt_step`, `Statistics.TranscriptChain.swapAt_zero`, `Statistics.TranscriptChain.swapAt_self`, `Statistics.TranscriptChain.swapAt_prefixLaw_eq_left`, `Statistics.TranscriptChain.swapAt_fullLaw_zero`, `Statistics.TranscriptChain.swapAt_fullLaw_self`.
- **Adaptive protocols and induced transcript laws**: `Statistics.AdaptiveTranscriptProtocol`, `Statistics.AdaptiveTranscriptProtocol.instIsMarkovKernelStep`, `Statistics.AdaptiveTranscriptProtocol.sliceKernel`, `Statistics.AdaptiveTranscriptProtocol.sliceKernel_def`, `Statistics.AdaptiveTranscriptProtocol.instIsMarkovKernelSliceKernel`, `Statistics.AdaptiveTranscriptProtocol.chain`, `Statistics.AdaptiveTranscriptProtocol.chain_step_def`, `Statistics.AdaptiveTranscriptProtocol.chain_step`, `Statistics.AdaptiveTranscriptProtocol.transcriptLaw`, `Statistics.AdaptiveTranscriptProtocol.transcriptLaw_def`, `Statistics.AdaptiveTranscriptProtocol.instIsProbabilityMeasureTranscriptLaw`.
- **Sequential binary hypothesis testers**: `Statistics.AdaptiveTester`, `Statistics.AdaptiveTester.errorProb`, `Statistics.AdaptiveTester.errorProb_def`, `Statistics.AdaptiveTester.errorProb_nonneg`, `Statistics.AdaptiveTester.successProb`, `Statistics.AdaptiveTester.successProb_def`, `Statistics.AdaptiveTester.successProb_nonneg`, `Statistics.AdaptiveTester.Distinguishes`, `Statistics.AdaptiveTester.distinguishes_iff`, `Statistics.AdaptiveTester.successProb_add_errorProb`, `Statistics.AdaptiveTester.successProb_le_one`, `Statistics.AdaptiveTester.errorProb_le_one`.

**Sources**: [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*


### Multi-Decision Hypothesis Testing, Directional Procedures, and Pivotal Confidence Intervals

`PaperLib.Statistics.HypothesisTesting.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/HypothesisTesting/Basic.lean) · 110 public theorems · 21 definitions · 1,287 lines

Frequentist theory of multi-decision hypothesis testing procedures, directional monotonicity bounds for real-valued test statistics, symmetric quantile reflection and two-sided `p`-values, classical one-sided and two-sided tests, the three-decision directional procedures of Kaiser (1960) and Jones and Tukey (2000), and equitailed pivotal confidence intervals with test–interval duality.

**Main declarations**

- **Multi-decision testing, wrong rejections, validity, and power**: `Statistics.impliesRejection`, `Statistics.acceptedSet`, `Statistics.wrongRejectionEvent`, `Statistics.wrongRejectionProb`, `Statistics.IsLevelValidOn`, `Statistics.IsLevelValid`, `Statistics.rejectionPower`, `Statistics.isSignificant`, `Statistics.wrongRejectionProb_mono_of_subset`, `Statistics.rejectionPower_anti_hyp`, `Statistics.rejectionPower_mono_rejected`.
- **Atomless real laws, symmetric quantiles, and two-sided `p`-values**: `Statistics.measureReal_Iio_eq_cdf_iff_nullSingletonClass`, `Statistics.measureReal_lt_eq_le_iff_nullSingletonClass_map`, `Statistics.measureReal_Iio_eq_cdf`, `Statistics.cdf_neg_of_isNegInvariant`, `Statistics.cdf_zero_of_isNegInvariant`, `Statistics.quantile_one_sub_of_isNegInvariant`, `Statistics.quantile_half_of_isNegInvariant`, `Statistics.quantile_neg_of_lt_half`, `Statistics.quantile_nonpos_of_le_half`, `Statistics.quantile_pos_of_half_lt`, `Statistics.quantile_nonneg_of_half_le`, `Statistics.twoSidedPValue`, `Statistics.twoSidedPValue_eq_measureReal_abs_ge`.
- **Classical directional tests, Kaiser (1960), and Jones–Tukey (2000)**: `Statistics.oneSidedLeftReject`, `Statistics.oneSidedRightReject`, `Statistics.twoSidedReject`, `Statistics.twoSidedReject_iff_abs_gt`, `Statistics.twoSidedReject_iff_twoSidedPValue_lt`, `Statistics.ThreeDecision`, `Statistics.threeDecisionRejected`, `Statistics.kaiserRule`, `Statistics.kaiserProc`, `Statistics.wrongRejectionProb_kaiserProc_eq_null`, `Statistics.wrongRejectionProb_kaiserProc_le_half_of_lt`, `Statistics.wrongRejectionProb_kaiserProc_le_half_of_gt`, `Statistics.isLevelValid_kaiserProc`, `Statistics.jonesTukeyRule`, `Statistics.jonesTukeyProc`, `Statistics.wrongRejectionProb_jonesTukeyProc_le_of_lt`, `Statistics.wrongRejectionProb_jonesTukeyProc_le_of_gt`, `Statistics.isLevelValidOn_compl_singleton_jonesTukeyProc`, `Statistics.wrongRejectionProb_jonesTukeyProc_eq_two_mul_null`, `Statistics.not_isLevelValid_jonesTukeyProc`.
- **Equitailed pivotal confidence intervals and test–interval duality**: `Statistics.pivotalConfLower`, `Statistics.pivotalConfUpper`, `Statistics.pivotalConfInterval`, `Statistics.pivotalConfUpper_of_isNegInvariant`, `Statistics.pivotalConfLower_le_pivotalConfUpper`, `Statistics.pivotalConfInterval_nonempty`, `Statistics.pivotalConfInterval_subset_of_le`, `Statistics.measureReal_mem_pivotalConfInterval`, `Statistics.notMem_pivotalConfInterval_iff_twoSidedReject`, `Statistics.pivotalConfUpper_lt_iff_kaiserRule_eq_rejectUpper`, `Statistics.lt_pivotalConfLower_iff_kaiserRule_eq_rejectLower`, `Statistics.mem_pivotalConfInterval_iff_kaiserRule_eq_noReject`, `Statistics.pivotalConfUpper_two_mul_lt_iff_oneSidedLeftReject`, `Statistics.lt_pivotalConfLower_two_mul_iff_oneSidedRightReject`.
- **Gaussian location sanity witnesses**: `Statistics.wrongRejectionProb_kaiserProc_gaussianReal_eq`, `Statistics.isLevelValid_kaiserProc_gaussianReal`, `Statistics.isLevelValidOn_compl_singleton_jonesTukeyProc_gaussianReal`, `Statistics.not_isLevelValid_jonesTukeyProc_gaussianReal`, `Statistics.measureReal_mem_pivotalConfInterval_gaussianReal`.

**Sources**: [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [Jones & Tukey 2000](https://doi.org/10.1037//1082-989x.5.4.411), *A sensible formulation of the significance test.*


### The Chernoff–Stein Lemma Across Finite-KL, Infinite-KL, and Singular Regimes

`PaperLib.Statistics.HypothesisTesting.ChernoffStein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/HypothesisTesting/ChernoffStein.lean) · 25 public theorems · 2 definitions · 768 lines

Asymptotic exponential decay rates for the optimal randomized (`minTypeIIError`) and deterministic (`minDetTypeIIError`) Type II error probabilities of level-$\alpha$ binary hypothesis tests on $n$ i.i.d. observations:

1. **Likelihood-ratio acceptance sets and strong-law tails**: lower and upper empirical log-likelihood-ratio acceptance regions (`steinLowerAcceptSet`, `steinUpperAcceptSet`), finite-sample change-of-measure exponential achievability and uniform converse bounds, and strong-law convergence of rejection-tail probabilities under finite KL.
2. **The Chernoff–Stein lemma across all regimes**: finite-KL achievability, uniform converse (even when `klDiv P Q = 0`), exact exponent limit (`tendsto_neg_inv_mul_log_minTypeIIError_klDiv`), deterministic equivalence (`tendsto_neg_inv_mul_log_minDetTypeIIError_klDiv`), infinite-KL divergence under `P ≪ Q` (`tendsto_neg_inv_mul_log_minTypeIIError_atTop_of_ac_of_klDiv_eq_top`), and singular finite-sample zeroing (`eventually_minTypeIIError_eq_zero_of_not_ac`).
3. **Concrete Bernoulli and singular point-mass witnesses on `Bool`**: closed-form binary KL formulas, positive-KL and zero-KL Bernoulli exponent limits, and singular Dirac zeroing.

**Main declarations**

- **Likelihood-ratio acceptance sets**: `ProbabilityTheory.steinLowerAcceptSet`, `ProbabilityTheory.steinLowerAcceptSet_def`, `ProbabilityTheory.mem_steinLowerAcceptSet_iff`, `ProbabilityTheory.measurableSet_steinLowerAcceptSet`, `ProbabilityTheory.steinUpperAcceptSet`, `ProbabilityTheory.steinUpperAcceptSet_def`, `ProbabilityTheory.mem_steinUpperAcceptSet_iff`, `ProbabilityTheory.measurableSet_steinUpperAcceptSet`, `ProbabilityTheory.measureReal_steinLowerAcceptSet_le_exp`, `ProbabilityTheory.le_testPower_one_sub_of_steinUpperAcceptSet`, `ProbabilityTheory.tendsto_measureReal_compl_steinLowerAcceptSet`, `ProbabilityTheory.tendsto_measureReal_compl_steinUpperAcceptSet`.
- **The Chernoff–Stein lemma across all regimes**: `ProbabilityTheory.eventually_minDetTypeIIError_le_exp`, `ProbabilityTheory.eventually_minTypeIIError_le_exp`, `ProbabilityTheory.eventually_le_minTypeIIError`, `ProbabilityTheory.eventually_le_minDetTypeIIError`, `ProbabilityTheory.tendsto_neg_inv_mul_log_minTypeIIError_klDiv`, `ProbabilityTheory.tendsto_neg_inv_mul_log_minDetTypeIIError_klDiv`, `ProbabilityTheory.tendsto_neg_inv_mul_log_minTypeIIError_atTop_of_ac_of_klDiv_eq_top`, `ProbabilityTheory.minDetTypeIIError_eq_zero_of_measure_zero`, `ProbabilityTheory.eventually_minTypeIIError_eq_zero_of_not_ac`.
- **Bernoulli and singular witnesses on `Bool`**: `ProbabilityTheory.klDiv_bernoulliMeasure_of_mem_Ioo`, `ProbabilityTheory.toReal_klDiv_bernoulliMeasure_of_mem_Ioo`, `ProbabilityTheory.tendsto_neg_inv_mul_log_minTypeIIError_bernoulli`, `ProbabilityTheory.exists_bernoulli_chernoffStein_witness`, `ProbabilityTheory.exists_zero_klDiv_chernoffStein_witness`, `ProbabilityTheory.minTypeIIError_dirac_true_dirac_false`.

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Chernoff 1952](https://doi.org/10.1214/aoms/1177729330), *A Measure of Asymptotic Efficiency for Tests of a Hypothesis Based on the sum of Observations*


### Chi-Squared Hypothesis Testing Lower Bounds and Detection Impossibility

`PaperLib.Statistics.HypothesisTesting.ChiSquaredBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/HypothesisTesting/ChiSquaredBound.lean) · 47 public theorems · 7 definitions · 749 lines

Decision-theoretic finite-sample and asymptotic chi-squared lower bounds for deterministic and randomized binary hypothesis tests, including Le Cam–Cauchy–Schwarz Type I + II error sum bounds, second-moment non-separation bounds, strong-detection impossibility under $\chi^2 = O(1)$, and weak-detection impossibility under $\chi^2 = o(1)$.

**Main declarations**

- **Error sums and randomized reduction**: `Statistics.errorSum`, `Statistics.errorSum_def`, `Statistics.errorSum_apply`, `Statistics.errorSum_nonneg`, `Statistics.errorSum_eq_one_sub_integral_sub`, `Statistics.detErrorSum`, `Statistics.detErrorSum_def`, `Statistics.detErrorSum_apply`, `Statistics.detErrorSum_nonneg`, `Statistics.errorSum_indicator_eq_detErrorSum`, `Statistics.randomizedTestMean`, `Statistics.randomizedTestMean_def`, `Statistics.randomizedTestMean_apply`, `Statistics.measurable_randomizedTestMean`, `Statistics.randomizedTestMean_nonneg`, `Statistics.randomizedTestMean_le_one`, `Statistics.errorSum_randomizedTestMean`.
- **Finite-sample $\chi^2$ testing lower bounds**: `Statistics.abs_integral_sub_le_half_sqrt_chiSqDiv`, `Statistics.one_sub_half_sqrt_chiSqDiv_le_errorSum`, `Statistics.one_sub_probTvDist_le_detErrorSum`, `Statistics.one_sub_half_tvDist_le_detErrorSum`, `Statistics.one_sub_half_sqrt_chiSqDiv_le_detErrorSum`, `Statistics.half_le_detErrorSum_of_chiSqDiv_le_one`, `Statistics.one_sub_half_sqrt_chiSqDiv_le_integral_errorSum`, `Statistics.sq_integral_le_integral_mul_one_add_chiSqDiv`, `Statistics.sq_one_sub_integral_le_integral_mul_one_add_chiSqDiv`, `Statistics.min_half_inv_one_add_chiSqDiv_le_errorSum`, `Statistics.min_half_inv_one_add_chiSqDiv_le_detErrorSum`, `Statistics.min_half_inv_one_add_chiSqDiv_le_integral_errorSum`.
- **Asymptotic strong and weak detection impossibility**: `Statistics.StrongDetection`, `Statistics.strongDetection_def`, `Statistics.strongDetection_iff`, `Statistics.DetStrongDetection`, `Statistics.detStrongDetection_def`, `Statistics.detStrongDetection_iff`, `Statistics.DetStrongDetection.strongDetection`, `Statistics.WeakDetection`, `Statistics.weakDetection_def`, `Statistics.weakDetection_iff`, `Statistics.DetWeakDetection`, `Statistics.detWeakDetection_def`, `Statistics.detWeakDetection_iff`, `Statistics.DetWeakDetection.weakDetection`, `Statistics.eventually_chiSqDiv_ne_top_of_tendsto_zero`, `Statistics.tendsto_toReal_chiSqDiv_of_tendsto_zero`, `Statistics.not_strongDetection_of_chiSqDiv_isBoundedUnder`, `Statistics.not_detStrongDetection_of_chiSqDiv_isBoundedUnder`, `Statistics.not_weakDetection_of_tendsto_chiSqDiv_zero`, `Statistics.not_detWeakDetection_of_tendsto_chiSqDiv_zero`.
- **Concrete Bernoulli witnesses on `Bool`**: `Statistics.exists_bool_not_strongDetection_witness`, `Statistics.not_weakDetection_self`, `Statistics.not_detWeakDetection_self`, `Statistics.exists_bool_not_weakDetection_self_witness`, `Statistics.exists_bool_not_weakDetection_ne_witness`.

**Sources**: [Tsybakov 2008](https://doi.org/10.1007/b13794), *Introduction to Nonparametric Estimation*; [Wainwright 2019](https://doi.org/10.1017/9781108627771), *High-Dimensional Statistics*


### The Generalized Neyman–Pearson Lemma for Convex Moment Images

`PaperLib.Statistics.HypothesisTesting.GeneralizedNeymanPearson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/HypothesisTesting/GeneralizedNeymanPearson.lean) · 20 public theorems · 4 definitions · 1,042 lines

This module establishes the generalized Neyman–Pearson theorem of Dantzig–Wald and Lehmann–Romano (Theorem 3.6.1(ii),(iv)) for an arbitrary collection $\mathcal{F}$ of randomized tests whose $(h_1, \dots, h_m, g)$-moment image is closed and convex, together with topological compactness and closedness/convexity theorems for the moment images of all randomized tests and all monotone randomized tests on $\mathbb{R}$.

**Main declarations**

- `ProbabilityTheory.IsMonotoneRandomizedTest`: measurable nondecreasing functions taking values in $[0, 1]$, together with `isMonotoneRandomizedTest_def`, `isMonotoneRandomizedTest_iff`, `.isRandomizedTest`, `.monotone`, and `isMonotoneRandomizedTest_const`.
- `ProbabilityTheory.momentVec`, `ProbabilityTheory.momentImage`, `ProbabilityTheory.momentGraph`: linear moment maps $\varphi \mapsto (\int \varphi h_i\,d\mu)_{i=1}^m$ and their graphs $(c, \int \varphi g\,d\mu)$ over a test class $\mathcal{F}$.
- `ProbabilityTheory.generalizedNeymanPearson_exists`, `ProbabilityTheory.isMaxOn_momentObjective_iff_exists_multipliers`, `ProbabilityTheory.generalizedNeymanPearson_sufficiency`: existence and undetermined-multiplier characterization of optimal tests in $\mathcal{F}_c$ whenever $S'$ is closed and convex and $c \in \mathrm{int}(S)$.
- `ProbabilityTheory.isMaxOn_integral_mul_isRandomizedTest_iff`: pointwise characterization of unconstrained maximizers among all randomized tests.
- `ProbabilityTheory.convex_momentGraph_of_convex`, `ProbabilityTheory.convex_isRandomizedTest`, `ProbabilityTheory.convex_isMonotoneRandomizedTest`, `ProbabilityTheory.isClosed_momentGraph_isRandomizedTest`, `ProbabilityTheory.isClosed_momentGraph_isMonotoneRandomizedTest`: convexity and closedness of moment graphs for arbitrary randomized tests (via Helly selection, Stieltjes measures, Radon–Nikodym derivatives, and $\pi$-$\lambda$ approximation) and monotone randomized tests on $\mathbb{R}$ (via Helly selection and dominated convergence).

**Sources**: [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Dantzig & Wald 1951](https://doi.org/10.1214/aoms/1177729695), *On the Fundamental Lemma of Neyman and Pearson*


### Transcript Indistinguishability and Lower Bound for Interval Conditional Uniformity Testing

`PaperLib.Statistics.HypothesisTesting.IntervalConditionalLower.LowerBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/HypothesisTesting/IntervalConditionalLower/LowerBound.lean) · 15 public theorems · 6 definitions · 1,444 lines

Formalization of the multi-scale transcript indistinguishability theorem for bounded deterministic adaptive interval-conditional strategies (`d_TV(Λ_T(S, U_N), Λ̄_T) ≤ 1 / 10`), the main `Ω(log N / log log N)` expected-query lower bound for randomized interval-conditional uniformity testers (Canonne, Ron, and Servedio, 2015), and the base-`2` logarithm reformulation, proved entirely under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Statistics.HypothesisTesting.scaleMixtureTranscript`: scale-`j` mixture transcript distribution `Λ̄_{T, j}`.
- `PaperLib.Statistics.HypothesisTesting.fullMixtureTranscript`: full multi-scale mixture transcript distribution `Λ̄_T`.
- `PaperLib.Statistics.HypothesisTesting.epsZero`, `PaperLib.Statistics.HypothesisTesting.lowerConst`, `PaperLib.Statistics.HypothesisTesting.minAlphabetSize`: explicit threshold constants `1 / 8`, `1 / 7200`, and `8 * 28800 ^ 20`.

**Main results**

- `PaperLib.Statistics.HypothesisTesting.finiteTVDist_transcriptDist_uniformFin_le`: transcript indistinguishability `d_TV(Λ_T(S, U_N), Λ̄_T) ≤ 1 / 10`.
- `PaperLib.Statistics.HypothesisTesting.interval_cond_uniformity_lower_bound`: main `Ω(ln N / ln ln N)` expected-query lower bound for randomized interval-conditional testers.
- `PaperLib.Statistics.HypothesisTesting.interval_cond_uniformity_worst_case_lower_bound`: worst-case expected-query lower bound corollary.
- `PaperLib.Statistics.HypothesisTesting.interval_cond_uniformity_lower_bound_logb2`: base-`2` logarithm reformulation.

**Literature-linked results**

- *theorem, close match* — Multi-scale transcript indistinguishability (TV &lt;= 1/10), main Omega(log N / log log N) expected-query lower bound, worst-case lower bound, and base-2 logarithm reformulation (Canonne, Ron, and Servedio 2015). (15 declarations; Tsybakov 2008; Yu 1997; Lehmann & Romano 2005)

**Sources**: [Tsybakov 2008](https://doi.org/10.1007/b13794), *Introduction to Nonparametric Estimation*; [Yu 1997](https://doi.org/10.1007/978-1-4612-1880-7_29), *Assouad, Fano, and Le Cam*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*


### Multi-Scale Block Mixture for Interval Conditional Lower Bounds

`PaperLib.Statistics.HypothesisTesting.IntervalConditionalLower.Mixture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/HypothesisTesting/IntervalConditionalLower/Mixture.lean) · 47 public theorems · 15 definitions · 1,494 lines

Formalization of the multi-scale shifted alternating block mixture `(μ_{j, s, σ})` on `Fin N` for the Canonne–Ron–Servedio (2015) `Ω(log N / log log N)` lower bound on uniformity testing with interval conditional samples (`INTCOND`), including scale and block-count bounds, total variation distance from `uniformFin N`, likelihood-ratio formulas, short-interval shift invariance, long-interval average weight bounds, and cyclic separation independence, proved entirely under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- **Scale parameters**: `PaperLib.Statistics.HypothesisTesting.scaleR`, `PaperLib.Statistics.HypothesisTesting.scaleK`, `PaperLib.Statistics.HypothesisTesting.scaleM`, `PaperLib.Statistics.HypothesisTesting.blockSize`, `PaperLib.Statistics.HypothesisTesting.blockCount`.
- **Shifted alternating block distributions**: `PaperLib.Statistics.HypothesisTesting.cyclicOffset`, `PaperLib.Statistics.HypothesisTesting.pairBlock`, `PaperLib.Statistics.HypothesisTesting.remBlock`, `PaperLib.Statistics.HypothesisTesting.boolSign`, `PaperLib.Statistics.HypothesisTesting.blockWeight`, `PaperLib.Statistics.HypothesisTesting.blockDist`, `PaperLib.Statistics.HypothesisTesting.avgBlockWeight`, `PaperLib.Statistics.HypothesisTesting.boundaryShifts`, `PaperLib.Statistics.HypothesisTesting.cyclicDist`.

**Main results**

- `PaperLib.Statistics.HypothesisTesting.scale_bounds`: scale hierarchy, remainder lower bound, and `PaperLib.Statistics.HypothesisTesting.disjoint_scale_bands`: pairwise disjointness of scale bands `[B_j / K, K B_j]`.
- `PaperLib.Statistics.HypothesisTesting.isFiniteProbDist_blockDist`, `PaperLib.Statistics.HypothesisTesting.one_eighth_lt_finiteTVDist_blockDist`, `PaperLib.Statistics.HypothesisTesting.intervalCondDist_blockDist_div_uniform`: normalization, total variation distance exceeding `1 / 8`, and conditional likelihood-ratio formula.
- `PaperLib.Statistics.HypothesisTesting.card_boundaryShifts_lt`, `PaperLib.Statistics.HypothesisTesting.blockWeight_eq_avgBlockWeight_of_notMem`, `PaperLib.Statistics.HypothesisTesting.avgBlockWeight_le_of_long`, `PaperLib.Statistics.HypothesisTesting.card_cyclicDist_lt`, `PaperLib.Statistics.HypothesisTesting.avg_prod_blockWeight_eq_one`: short-interval shift invariance, long-interval average density bound, and cyclic separation independence.

**Literature-linked results**

- *theorem, close match* — Scale-band disjointness, distribution normalization and TV distance > 3/16, short-interval shift invariance, long-interval average density bound, and cyclic separation independence (Canonne, Ron, and Servedio 2015). (14 declarations; Tsybakov 2008; Yu 1997)

**Sources**: [Tsybakov 2008](https://doi.org/10.1007/b13794), *Introduction to Nonparametric Estimation*; [Yu 1997](https://doi.org/10.1007/978-1-4612-1880-7_29), *Assouad, Fano, and Le Cam*


### Interval Conditional Sampling Oracle and Adaptive Query Model

`PaperLib.Statistics.HypothesisTesting.IntervalConditionalLower.Oracle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/HypothesisTesting/IntervalConditionalLower/Oracle.lean) · 61 public theorems · 21 definitions · 1,304 lines

Formalization of the interval conditional sampling oracle ($\mathrm{INTCOND}$) on `Fin N`, deterministic adaptive strategies, finite-horizon padded transcript distributions, halting and continuation probabilities, query-budget truncation, and general randomized adaptive algorithms with measurable history actions and expected query complexity (Canonne, Ron, and Servedio, 2015), proved entirely under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- **Interval conditional oracle**: `PaperLib.Statistics.HypothesisTesting.IntervalQuery`, `PaperLib.Statistics.HypothesisTesting.IntervalQuery.interval`, `PaperLib.Statistics.HypothesisTesting.uniformFin`, `PaperLib.Statistics.HypothesisTesting.intervalCondDist`.
- **Adaptive query model & truncation**: `PaperLib.Statistics.HypothesisTesting.DetIntervalStrategy`, `PaperLib.Statistics.HypothesisTesting.haltOutcome`, `PaperLib.Statistics.HypothesisTesting.paddedQuery`, `PaperLib.Statistics.HypothesisTesting.transcriptDist`, `PaperLib.Statistics.HypothesisTesting.haltProb`, `PaperLib.Statistics.HypothesisTesting.contProb`, `PaperLib.Statistics.HypothesisTesting.acceptProb`, `PaperLib.Statistics.HypothesisTesting.rejectProb`, `PaperLib.Statistics.HypothesisTesting.expectedQueries`, `PaperLib.Statistics.HypothesisTesting.truncStrategy`, `PaperLib.Statistics.HypothesisTesting.RandIntervalAlgorithm`, `PaperLib.Statistics.HypothesisTesting.RandIntervalAlgorithm.TestsUniformity`.

**Main results**

- `PaperLib.Statistics.HypothesisTesting.isFiniteProbDist_intervalCondDist`: validity of the interval conditional distribution.
- `PaperLib.Statistics.HypothesisTesting.isFiniteProbDist_transcriptDist`, `PaperLib.Statistics.HypothesisTesting.haltProb_add_haltProb_add_contProb`: normalization and probability conservation of finite-horizon transcripts.
- `PaperLib.Statistics.HypothesisTesting.acceptProb_sub_contProb_le`, `PaperLib.Statistics.HypothesisTesting.rejectProb_le_haltProb_truncStrategy`: hard query-budget truncation bounds.
- `PaperLib.Statistics.HypothesisTesting.rand_contProb_integral_le`: randomized Markov truncation bound.

**Literature-linked results**

- *theorem, close match* — Validity of interval conditional distributions, transcript product formula and marginalization, probability conservation, Markov truncation bounds, and measurability/integrability for randomized strategies (Canonne, Ron, and Servedio 2015). (19 declarations; Lehmann & Romano 2005; Yu 1997)

**Sources**: [Tsybakov 2008](https://doi.org/10.1007/b13794), *Introduction to Nonparametric Estimation*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Yu 1997](https://doi.org/10.1007/978-1-4612-1880-7_29), *Assouad, Fano, and Le Cam*


### Finite Total Variation Distance and Le Cam's Two-Point Method

`PaperLib.Statistics.HypothesisTesting.LeCamFinite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/HypothesisTesting/LeCamFinite.lean) · 51 public theorems · 6 definitions · 617 lines

Finite-alphabet probability mass vectors, total variation distance (normalized to `[0, 1]`), equivalent positive-part and likelihood-ratio representations, convexity under mixtures, data processing under stochastic kernels, comparison with `MeasureTheory.tvDist`, and Le Cam's deterministic, randomized, and side-information two-point hypothesis-testing lower bounds.

**Main declarations**

- **Finite probability distributions & total variation distance**: `Statistics.IsFiniteProbDist`, `Statistics.isFiniteProbDist_pmf`, `Statistics.finiteTVDist`, `Statistics.finiteTVDist_eq_sum_max_zero_sub`, `Statistics.finiteTVDist_eq_sum_mul_max_zero_one_sub_div`, `Statistics.finiteTVDist_le_sum_min`, `Statistics.finiteTVDist_mixture_right_le`, `Statistics.finiteTVDist_mixture_left_le`, `Statistics.finiteTVDist_pushforward_le`, `Statistics.finiteTVDist_pmf_eq_half_tvDist`, `Statistics.two_mul_finiteTVDist_pmf_eq_tvDist`.
- **Le Cam's two-point method & side-information bounds**: `Statistics.binaryDistinguishSuccess`, `Statistics.randBinaryDistinguishSuccess`, `Statistics.randBinaryDistinguishSuccess_le`, `Statistics.binaryDistinguishSuccess_le`, `Statistics.le_finiteTVDist_of_binaryDistinguishSuccess`, `Statistics.le_finiteTVDist_of_randBinaryDistinguishSuccess`, `Statistics.mlBinaryDecision`, `Statistics.binaryDistinguishSuccess_mlBinaryDecision_eq`, `Statistics.exists_binaryDistinguishSuccess_eq`, `Statistics.avg_binaryDistinguishSuccess_le`, `Statistics.le_avg_finiteTVDist_of_avg_binaryDistinguishSuccess`.
- **Positive & negative witnesses**: `Statistics.bernoulliFinTwo`, `Statistics.finiteTVDist_bernoulliFinTwo_witness`, `Statistics.exists_binaryDistinguishSuccess_bernoulliFinTwo_witness`, `Statistics.not_isFiniteProbDist_neg_witness`, `Statistics.exists_not_isFiniteProbDist_fin_two`.

**Sources**: [Tsybakov 2008](https://doi.org/10.1007/b13794), *Introduction to Nonparametric Estimation*; [Wainwright 2019](https://doi.org/10.1017/9781108627771), *High-Dimensional Statistics*; [Yu 1997](https://doi.org/10.1007/978-1-4612-1880-7_29), *Assouad, Fano, and Le Cam*


### Bonferroni, Holm, Benjamini--Hochberg, and Benjamini--Yekutieli Procedures

`PaperLib.Statistics.HypothesisTesting.MultipleFDR.BenjaminiHochberg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/HypothesisTesting/MultipleFDR/BenjaminiHochberg.lean) · 84 public theorems · 12 definitions · 1,402 lines

Foundational theory of frequentist multiple hypothesis testing procedures controlling the familywise error rate (FWER) and the false discovery rate (FDR) over a finite hypothesis index set `ι` and measurable sample space `𝒳`, proved entirely under standard Lean axioms.

**Main declarations**

- **Risk metrics and calibration**: `Statistics.Testing.falseDiscoveryProportion`, `Statistics.Testing.falseDiscoveryRate`, `Statistics.Testing.familyWiseErrorRate`, `Statistics.Testing.falseDiscoveryRate_le_familyWiseErrorRate`, `Statistics.Testing.IsSuperUniformOn`, `Statistics.Testing.IsUniformOn`.
- **Bonferroni and Holm FWER control**: `Statistics.Testing.bonferroniReject`, `Statistics.Testing.bonferroni_fwer_le`, `Statistics.Testing.bonferroni_fwer_le_alpha`, `Statistics.Testing.holmThreshold`, `Statistics.Testing.holmCount`, `Statistics.Testing.holmReject`, `Statistics.Testing.card_holmReject`, `Statistics.Testing.bonferroniReject_subset_holmReject`, `Statistics.Testing.holm_fwer_le`.
- **Benjamini--Hochberg FDR control**: `Statistics.Testing.benjaminiHochbergReject`, `Statistics.Testing.holmReject_subset_benjaminiHochbergReject`, `Statistics.Testing.benjamini_hochberg_fdr_eq`, `Statistics.Testing.benjamini_hochberg_fdr_eq_of_iIndepFun`, `Statistics.Testing.benjamini_hochberg_fdr_le_of_indep`, `Statistics.Testing.benjamini_hochberg_fdr_le_of_prds`.
- **Benjamini--Yekutieli arbitrary-dependence FDR control**: `Statistics.Testing.harmonicFactor`, `Statistics.Testing.harmonicFactor_le_one_add_log`, `Statistics.Testing.benjaminiYekutieliReject`, `Statistics.Testing.benjamini_yekutieli_fdr_le`, `Statistics.Testing.benjamini_yekutieli_fdr_le_alpha`.
- **Witnesses**: `Statistics.Testing.bonferroni_ssubset_holm_fin_three`, `Statistics.Testing.holm_ssubset_benjaminiHochberg_fin_three`, `Statistics.Testing.not_strict_chain_fin_three`, `Statistics.Testing.strict_chain_separation_fin_four`, `Statistics.Testing.bhUniformWitness_isUniformOn`, `Statistics.Testing.bhUniformWitness_falseDiscoveryRate_eq`, `Statistics.Testing.byAntitoneWitness_not_isPRDSOn_and_fdr_le`.

**Sources**: [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [Holm 1979](https://doi.org/10.2307/4615733), *A Simple Sequentially Rejective Multiple Test Procedure*; [Benjamini & Hochberg 1995](https://doi.org/10.1111/j.2517-6161.1995.tb02031.x), *Controlling the False Discovery Rate: A Practical and Powerful Approach to Multiple Testing*; [Benjamini & Yekutieli 2001](https://doi.org/10.1214/aos/1013699998), *The control of the false discovery rate in multiple testing under dependency*


### Neyman–Pearson Fundamental Lemma, Chernoff–Stein Bounds, and Karlin–Rubin UMP Tests

`PaperLib.Statistics.HypothesisTesting.NeymanPearson.FundamentalLemma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/HypothesisTesting/NeymanPearson/FundamentalLemma.lean) · 71 public theorems · 19 definitions · 1,421 lines

Density-based binary hypothesis testing, the Neyman–Pearson fundamental lemma (optimality, almost-everywhere uniqueness, exact-level existence), finite-sample Chernoff and Kullback–Leibler error bounds, Stein's asymptotic error-exponent theorem on i.i.d. product spaces, and the Karlin–Rubin uniformly most powerful test theorem for monotone likelihood ratio and one-parameter exponential families, proved under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`RandomizedTest`, `ofIsRandomizedTest`, `const`, `indicator`, `compl`, `testSize`, `testPower`, `typeIIError`, `IsLikelihoodRatioTest`, `likelihoodRatioTest`, `singularRatioTest`, `neyman_pearson_excess_power`, `neyman_pearson_optimality`, `neyman_pearson_optimality_of_level`, `neyman_pearson_ae_unique`, `neyman_pearson_exists_Ioc`, `neyman_pearson_exists`, `chernoffIntegral`, `prodDensity`, `chernoffIntegral_pi`, `chernoff_typeI_bound`, `chernoff_typeII_bound`, `chernoff_errorSum_le`, `chernoff_product_errorSum_le`, `binaryKLDiv_le_klDiv`, `stein_converse_kl_bound`, `optimalTypeIIError`, `stein_achievability_bound`, `stein_converse_sharp_bound`, `stein_lemma_tendsto`, `HasMonotoneLikelihoodRatio`, `hasMonotoneLikelihoodRatio_expFamily`, `statThresholdTest`, `karlin_rubin_power_mono`, `karlin_rubin_ump`, `karlin_rubin_exists_ump_Ioo`, `karlin_rubin_exists_ump`, `exists_isLikelihoodRatioTest_bool`, `exists_not_isLikelihoodRatioTest_bool`, `hasMonotoneLikelihoodRatio_gaussianLoc` …

**Sources**: [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Neyman & Pearson 1933](https://doi.org/10.1098/rsta.1933.0009), *IX. On the problem of the most efficient tests of statistical hypotheses*; [Chernoff 1952](https://doi.org/10.1214/aoms/1177729330), *A Measure of Asymptotic Efficiency for Tests of a Hypothesis Based on the sum of Observations*; [Karlin & Rubin 1956](https://doi.org/10.1214/aoms/1177728259), *The Theory of Decision Procedures for Distributions with Monotone Likelihood Ratio*


### Stein's Lemma Converse Bounds for Deterministic and Randomized Hypothesis Testing

`PaperLib.Statistics.HypothesisTesting.SteinLemma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/HypothesisTesting/SteinLemma.lean) · 17 public theorems · 2 definitions · 883 lines

Non-asymptotic and asymptotic converse bounds for simple binary hypothesis testing on general measurable spaces and discrete randomized channels:

1. **Non-asymptotic Stein converse** (`stein_converse_nonasymptotic`, `stein_converse_nonasymptotic_div`, `_ereal`, `_ennreal`): via `binaryKL_measureReal_le_klDiv`.
2. **Asymptotic Stein converse** (`stein_converse`, `stein_converse_exponent`): via the strong law for `llr P Q` and Radon–Nikodym transport on `Fin n → α`.
3. **Randomized Stein converse** (`Statistics.klDiv_channelJointPMF_same_kernel`, `Statistics.stein_randomized_converse*`): same-kernel KL invariance for `DiscreteChannel`.
4. **Non-vacuity and sharpness witnesses on `Bool`** (`Statistics.exists_stein_converse_sharp_bool_witness`, `Statistics.exists_stein_randomized_converse_bool_witness`).

**Public declarations** (extracted from source; the module docstring lists none)

`stein_converse_nonasymptotic`, `stein_converse_nonasymptotic_div`, `stein_converse_nonasymptotic_ereal`, `stein_converse_nonasymptotic_ennreal`, `stein_converse`, `stein_converse_exponent`, `klDiv_channelJointPMF_same_kernel`, `stein_randomized_converse_nonasymptotic`, `stein_randomized_converse_nonasymptotic_ereal`, `stein_randomized_converse_output_nonasymptotic`, `stein_randomized_converse_output_nonasymptotic_ereal`, `stein_randomized_converse`, `stein_randomized_converse_exponent`, `stein_randomized_converse_output`, `stein_randomized_converse_output_exponent`, `exists_stein_converse_sharp_bool_witness`, `exists_stein_randomized_converse_bool_witness`

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*


### Noncentral Student-$t$ Stochastic Monotonicity and Reflection Symmetry

`PaperLib.Statistics.HypothesisTesting.StudentT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/HypothesisTesting/StudentT.lean) · 11 public theorems · 0 definitions · 176 lines

Stochastic-monotonicity, atomlessness, and reflection-symmetry properties of the central and noncentral Student's $t$ distributions (`TauCeti.Probability.studentTMeasure`, `TauCeti.Probability.noncentralTMeasure`).

**Main declarations**

- `TauCeti.Probability.nullSingletonClass_studentTMeasure`, `TauCeti.Probability.cdf_noncentralTMeasure_neg`, `TauCeti.Probability.cdf_studentTMeasure_neg`, `TauCeti.Probability.quantile_noncentralTMeasure_one_sub`, `TauCeti.Probability.quantile_studentTMeasure_one_sub`: atomlessness and reflection identities for central and noncentral Student's $t$ cumulative distribution functions and interior quantiles.
- `TauCeti.Probability.strictAnti_cdf_noncentralTMeasure`, `TauCeti.Probability.antitone_cdf_noncentralTMeasure`, `TauCeti.Probability.strictMono_measureReal_Ioi_noncentralTMeasure`, `TauCeti.Probability.strictMono_measureReal_Ici_noncentralTMeasure`, `TauCeti.Probability.strictMono_quantile_noncentralTMeasure_right`, `TauCeti.Probability.monotone_quantile_noncentralTMeasure_right`: strict first-order stochastic dominance of `noncentralTMeasure ν δ` in the noncentrality parameter `δ` for `0 < ν`.

**Sources**: [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*


### Optimal Type II Error for Level-$\alpha$ Hypothesis Tests

`PaperLib.Statistics.HypothesisTesting.TypeTwoError` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/HypothesisTesting/TypeTwoError.lean) · 22 public theorems · 2 definitions · 385 lines

Optimal randomized and deterministic Type II error probabilities (`minTypeIIError`, `minDetTypeIIError`) for testing the $n$-fold product null $P^{\otimes n}$ against the $n$-fold product alternative $Q^{\otimes n}$ at significance level $\alpha$:

- `[0, 1]` bounds, level-monotonicity, exact $n = 0$ and $P = Q$ values, and deterministic domination (`minTypeIIError_le_minDetTypeIIError`).
- Neyman–Pearson attainment (`exists_isMostPowerfulTest_minTypeIIError`) and strict positivity under absolute continuity `P ≪ Q` for $\alpha \in [0, 1)$ (`minTypeIIError_pos_of_ac`).
- Concrete `Bool` witnesses illustrating both positive Type II error under `P ≪ Q` and finite-sample zeroing in the singular point-mass regime.

**Main declarations**

- `ProbabilityTheory.minTypeIIError`, `ProbabilityTheory.minTypeIIError_def`, `ProbabilityTheory.minTypeIIError_nonneg`, `ProbabilityTheory.minTypeIIError_le_one`, `ProbabilityTheory.minTypeIIError_le_testPower`, `ProbabilityTheory.le_minTypeIIError`, `ProbabilityTheory.minTypeIIError_antitone_alpha`, `ProbabilityTheory.minTypeIIError_le_of_le`, `ProbabilityTheory.minTypeIIError_of_one_le`, `ProbabilityTheory.minTypeIIError_zero_n`, `ProbabilityTheory.minTypeIIError_self`, `ProbabilityTheory.testPower_one_sub_eq_minTypeIIError_of_isMostPowerfulTest`, `ProbabilityTheory.exists_isMostPowerfulTest_minTypeIIError`, `ProbabilityTheory.minTypeIIError_pos_of_ac`.
- `ProbabilityTheory.minDetTypeIIError`, `ProbabilityTheory.minDetTypeIIError_def`, `ProbabilityTheory.minDetTypeIIError_eq_sInf_measureReal`, `ProbabilityTheory.minDetTypeIIError_nonneg`, `ProbabilityTheory.minDetTypeIIError_le_one`, `ProbabilityTheory.minDetTypeIIError_le_measureReal`, `ProbabilityTheory.minDetTypeIIError_of_one_le`, `ProbabilityTheory.minTypeIIError_le_minDetTypeIIError`.
- `ProbabilityTheory.exists_minTypeIIError_pos_bool`, `ProbabilityTheory.minTypeIIError_dirac_bool_witness`.

**Sources**: [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Neyman & Pearson 1933](https://doi.org/10.1098/rsta.1933.0009), *IX. On the problem of the most efficient tests of statistical hypotheses*


