# Decision — PossibilityMeasure – WeightedPricing

Area `PaperLib.Probability.Decision` of DeepMind's PaperLib: 194 modules, 7,913 public theorems, 1,563 definitions. This file is part 3 of 3 (55 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `PossibilityMeasure/Basic` | 45 | Possibility and Necessity Measures, Plausibility Cuts, and IM Contour Bridges |
| `PossibilityMeasure/Choquet` | 25 | Choquet Integrals and Upper Expectation Envelopes |
| `PossibilityMeasure/CredalSet` | 18 | Credal Sets, Confidence Distributions, and Maximally Specific Contours |
| `PossibilityMeasure/DirectionalConvexity` | 8 | Directional Convexity of Contours and Convexity of Choquet Level Functions |
| `PossibilityMeasure/LiuProcess` | 39 | Liu Processes, Independent Families, and Canonical Path Realizations |
| `PossibilityMeasure/StochasticOrder` | 31 | Preorder Stochastic Dominance and Haar Bathtub Rearrangements |
| `PossibilityMeasure/UncertainMeasure` | 75 | Uncertain Measures, Credibility Realizations, Regular Distributions, and Canonical Laws |
| `ProbabilityBox/Basic` | 36 | Probability Boxes, Error Bands, Interval Bounds, and Propagated Operations |
| `ProbabilityBox/DempsterShafer` | 30 | Dempster–Shafer Structures, Credal Soundness, and Independent Arithmetic |
| `ProbabilityBox/Frechet` | 10 | Fréchet–Hoeffding Joint-Table Enclosures and Multi-Step Confidence Union Bounds |
| `ProperScoring/Basic` | 29 | Proper Scoring Rules and Bayes Acts |
| `ProperScoring/DawidSebastiani` | 16 | Dawid–Sebastiani and Marginal Dawid–Sebastiani Scoring Rules |
| `ProperScoring/LogScore` | 21 | Discrete and Continuous Logarithmic Scoring Rules |
| `PureExploration` | 75 | Fixed-Confidence Pure Exploration: Binary KL Bounds and Causal Policies |
| `QuadrangleRegression` | 30 | Quadrangle Projections, Error-Shaping Decomposition, and Conditional Regression |
| `QuantileEnvelope/Conditional` | 20 | Conditional Quantile-Envelope Risk Measures |
| `QuantileEnvelope/Envelope` | 18 | Quantile-Envelope Risk Measures, Separable Reduction, and Witnesses |
| `QuantileEnvelope/Spectral` | 15 | $L^2$-Regularity, Wasserstein Stability, and General Coherence of Spectral Risk Measures |
| `RiskEnvelope/Basic` | 50 | Risk-Envelope Generators, Ambiguity Sets, and Induced Coherent Risk Measures |
| `RiskEnvelope/Duality` | 35 | Fenchel–Perspective Duality and Exact Dual Attainment for Coherent Risk Measures |
| `RiskEnvelope/Examples` | 76 | Canonical Risk-Envelope Generators: CVaR, EVaR, and Total Variation |
| `RiskMeasure` | 101 | Monetary, Convex, and Coherent Risk Measures, Expected Shortfall, and Entropic Duality |
| `RiskQuadrangle` | 62 | The Fundamental Risk Quadrangle and Expectation-Shift Bijections |
| `RiskStability` | 19 | Rockafellar–Uryasev Minimizer Interval, CVaR Stability, and Empirical Sampling Estimators |
| `RobustMDP/Basic` | 147 | Finite-State Robust MDPs: Policies, Kernels, Marginals, Extensions, and Uncertainty Sets |
| `RobustMDP/Bellman` | 136 | Finite-State Robust MDPs: Bellman Operators, Contractions, and Stationary Optimality |
| `RobustMDP/Compatibility` | 61 | Finite-State Robust MDPs: DP-Compatibility, SSP, and Exposed-Point Rectangularity |
| `RobustMDP/Duality` | 46 | Finite-State Robust MDPs: Minimax Strong Duality, Generalized Rectangularity, and VI Bounds |
| `RobustMDP/History` | 73 | Finite-State Robust MDPs: History-Dependent Policies and Transition Adversaries |
| `ScenarioCompression` | 22 | General Nonconvex Scenario Compression Bounds |
| `ShortfallGradient` | 11 | First-Order Envelope Gradients of Expected Shortfall |
| `ShortfallImportanceCLT` | 7 | Importance-Sampling and Empirical Asymptotic Normality for CVaR |
| `ShortfallSensitivity` | 35 | Upper-Tail Conditional Value-at-Risk: Sensitivity, Stability, and Regularity |
| `ShortfallStability` | 14 | Range Preservation, Kolmogorov–Smirnov Stability, and Parametric Regularity of Expected Shortfall |
| `SignedChoquet` | 43 | Signed Choquet Integrals, Comonotonic Additivity, and Inter-Expected Shortfall Range |
| `SpectralRiskMeasure` | 93 | Spectral Risk Measures, Kusuoka Representations, and Discrete Variational Duality |
| `StochasticBandit` | 64 | Stochastic Multi-Armed Bandits: Trajectories, Wald–Robbins Identity, and UCB Bounds |
| `SuperquantileDuality` | 56 | Quantile Intervals, Rockafellar–Uryasev Minimizers, and Dual CVaR Representations |
| `TailAllocation` | 40 | Tail Conditional Expectations and Fréchet–Hoeffding Dominance |
| `TailQuantile` | 42 | Tail Quantiles, Entropic Quantiles, and Submartingale CVaR Inequalities |
| `TotalVariationAmbiguity` | 80 | Total-Variation Ambiguity Sets, Discrete CVaR Duality, and Worst-Case Distributions |
| `TradeOff/Basic` | 44 | Hypothesis-Testing Trade-Off Functions, Duality, and Hockey-Stick Representation |
| `TradeOff/BlackwellDichotomy` | 10 | Blackwell's Dichotomy Theorem and Canonical Experiment Equivalence |
| `TradeOff/BlackwellFinite` | 1 | Finite-Space Blackwell Dichotomy via Concave Bayes-Risk Decomposition |
| `TradeOff/Canonical` | 24 | Canonical Unit-Interval Realization and Trade-Off Function Class |
| `TradeOff/DiscreteFamilies` | 23 | Hellinger Transforms, Poisson Thinning/Superposition, and Poisson Trade-Off Ordering |
| `TradeOff/DivergenceDPI` | 7 | Divergence Data Processing and Canonical Trade-Off Factorization |
| `TradeOff/GaussianDP` | 34 | Gaussian Differential Privacy ($f$-DP) and Trade-Off Domination |
| `TradeOff/LocationShift` | 27 | Symmetric Log-Concave Location-Shift Trade-Off Theory and Laplace Instantiation |
| `TradeOff/Tensor` | 28 | Tensor Product of Hypothesis-Testing Trade-Off Functions and Gaussian Composition |
| `VaRDecomposition` | 36 | Extended-Real Value-at-Risk |
| `ValueOfInformation` | 101 | Value of Information, Bayesian Posterior Martingales, and Decision Regions |
| `WeakCompactness` | 7 | Weak Sequential Compactness of Randomized Hypothesis Tests |
| `WeakStarCompact` | 26 | Weak-* Compactness and Representation of Randomized Tests on `σ`-Finite Spaces |
| `WeightedPricing` | 24 | Weighted Risk Capital Allocation and the Weighted Insurance Pricing Model |

### Possibility and Necessity Measures, Plausibility Cuts, and IM Contour Bridges

`PaperLib.Probability.Decision.PossibilityMeasure.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/PossibilityMeasure/Basic.lean) · 45 public theorems · 5 definitions · 605 lines

This module develops the measure-free and capacity-theoretic core of possibility theory in the sense of Zadeh and Dubois–Prade, together with its bridge to Inferential Models (`PredictiveRandomSet`, `sublevelPRS`, `plausibility`, and `plausibilityRegion` in `PaperLib.Statistics.InferentialModel`):

1. **Possibility and necessity measures (`PaperLib.ProbabilityTheory.possibilityMeasure`, `PaperLib.ProbabilityTheory.necessityMeasure`)**: for a real contour $\pi : \Theta \to \mathbb{R}$, the supremum capacity $\overline{\Pi}(A) = \sup_{\theta \in A} \pi(\theta)$ and its conjugate necessity $\underline{\Pi}(A) = 1 - \overline{\Pi}(A^c)$, establishing maxitivity on binary unions, finite subadditivity, minitivity of necessity, and the sandwich $\underline{\Pi}(A) \le \overline{\Pi}(A)$ when $\pi$ maps into $[0, 1]$ with $\sup \pi = 1$.
2. **Plausibility cuts (`PaperLib.ProbabilityTheory.plausibilityCut`, `PaperLib.ProbabilityTheory.closedPlausibilityCut`)**: strict and closed superlevel sets $C_\alpha = \{\theta \mid \alpha < \pi(\theta)\}$ and $\overline{C}_\alpha = \{\theta \mid \alpha \le \pi(\theta)\}$, measurability, antitonicity, and complement possibility bounds $\overline{\Pi}(C_\alpha^c) \le \alpha$.
3. **Inferential Model bridge (`PaperLib.ProbabilityTheory.possibilityContour`, `PaperLib.ProbabilityTheory.sublevelPRS_plausibility_eq_possibilityMeasure`)**: connecting predictive random set plausibility contours $\pi_x(\theta) = \mathrm{pl}_x(\{\theta\}; \mathcal{S})$ to possibility measures, proving that canonical sublevel predictive random sets `sublevelPRS (-f)` reproduce both the likelihood-ratio contour $\pi_x(\theta) = P_U(\{u \mid f(u) \le f(u_x(\theta))\})$ and its maxitive extension when $f(U)$ is bounded and atomless, and establishing positive and negative finite witnesses.

**Main declarations**

- `PaperLib.ProbabilityTheory.possibilityMeasure`, `PaperLib.ProbabilityTheory.necessityMeasure`: possibility and conjugate necessity set functions induced by a real contour.
- `PaperLib.ProbabilityTheory.possibilityMeasure_union`, `PaperLib.ProbabilityTheory.necessityMeasure_inter`, `PaperLib.ProbabilityTheory.necessityMeasure_le_possibilityMeasure`: maxitivity, minitivity, and the necessity–possibility ordering.
- `PaperLib.ProbabilityTheory.plausibilityCut`, `PaperLib.ProbabilityTheory.closedPlausibilityCut`: strict and closed superlevel sets of a contour.
- `PaperLib.ProbabilityTheory.possibilityContour`, `PaperLib.ProbabilityTheory.sublevelPRS_plausibility_eq_possibilityMeasure`: IM contour and sublevel possibility representation.
- `PaperLib.ProbabilityTheory.exists_possibility_normalized_fin2`, `PaperLib.ProbabilityTheory.exists_superadditive_necessity_gt_possibility_fin2`: finite normalization and superadditivity-failure witnesses on `Fin 2`.

**Literature-linked results**

- *theorem, exact match* — Proves basic axioms, empty-and-univ bounds, union maxitivity, necessity duality, and contour cut properties. (45 declarations; Zadeh 1978; Dubois 2006; Martin & Liu 2013)

**Sources**: [Dubois & Prade 1988](https://doi.org/10.1007/978-1-4684-5287-7), *Possibility Theory*; [Shafer 2020](https://doi.org/10.2307/j.ctv10vm1qb), *A Mathematical Theory of Evidence*; [Walley 1991](https://doi.org/10.1007/978-1-4899-3472-7), *Statistical Reasoning with Imprecise Probabilities*; [Zadeh 1978](https://doi.org/10.1016/0165-0114(78)90029-5), *Fuzzy sets as a basis for a theory of possibility*; [Dubois 2006](https://doi.org/10.1016/j.csda.2006.04.015), *Possibility theory and statistical reasoning*; [Martin & Liu 2013](https://doi.org/10.1080/01621459.2012.747960), *Inferential Models: A Framework for Prior-Free Posterior Probabilistic Inference*


### Choquet Integrals and Upper Expectation Envelopes

`PaperLib.Probability.Decision.PossibilityMeasure.Choquet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/PossibilityMeasure/Choquet.lean) · 25 public theorems · 4 definitions · 1,081 lines

This module develops the possibility Choquet integral and its credal upper-expectation theorem:

1. **Possibility level functions and Choquet integrals (`PaperLib.ProbabilityTheory.possibilityChoquetLevelE`, `PaperLib.ProbabilityTheory.possibilityChoquetE`, `PaperLib.ProbabilityTheory.possibilityChoquetLevel`, `PaperLib.ProbabilityTheory.possibilityChoquet`)**: extended-nonnegative and real-valued Choquet integrals $\overline{\Pi}(f) = \int_0^1 \sup\{f(\theta) \mid \pi(\theta) > \alpha\} \, d\alpha$, monotonicity, measurability via antitonicity, and extended/real Choquet Markov inequalities.
2. **Choquet integral = credal upper expectation (`PaperLib.ProbabilityTheory.lintegral_le_possibilityChoquetE`, `PaperLib.ProbabilityTheory.possibilityChoquetE_eq_iSup_lintegral`, `PaperLib.ProbabilityTheory.integral_le_possibilityChoquet`, `PaperLib.ProbabilityTheory.possibilityChoquet_eq_sSup_integral`)**: via Tonelli's theorem and an explicit discrete geometric-tail Destercke–Dubois construction, proving $\overline{\Pi}(f) = \sup_{Q \in \mathscr{C}(\overline{\Pi})} Q(f)$ for both extended nonnegative measurable functions and finite-Choquet real measurable functions (without requiring $\pi$ to attain $1$).

**Main declarations**

- `PaperLib.ProbabilityTheory.possibilityChoquetLevelE`, `PaperLib.ProbabilityTheory.possibilityChoquetE`: extended-nonnegative Choquet level function and integral.
- `PaperLib.ProbabilityTheory.possibilityChoquetLevel`, `PaperLib.ProbabilityTheory.possibilityChoquet`: real-valued Choquet level function and integral.
- `PaperLib.ProbabilityTheory.ennreal_mul_possibilityChoquetLevelE_le_possibilityChoquetE`, `PaperLib.ProbabilityTheory.mul_possibilityChoquetLevel_le_possibilityChoquet`: Choquet Markov inequalities.
- `PaperLib.ProbabilityTheory.lintegral_le_possibilityChoquetE`, `PaperLib.ProbabilityTheory.possibilityChoquetE_eq_iSup_lintegral`, `PaperLib.ProbabilityTheory.integral_le_possibilityChoquet`, `PaperLib.ProbabilityTheory.possibilityChoquet_eq_sSup_integral`: upper-expectation envelope theorems.

**Literature-linked results**

- *theorem, exact match* — Establishes monotonicity, Tonelli representations, and the credal upper-expectation theorem equating possibility Choquet integrals to suprema of expectations. (25 declarations; Choquet 1954; Dempster 1967; Dubois 2006)

**Sources**: [Denneberg 1994](https://doi.org/10.1007/978-94-017-2434-0), *Non-Additive Measure and Integral*; [Grabisch 2016](https://doi.org/10.1007/978-3-319-30690-2), *Set Functions, Games and Capacities in Decision Making*; [Walley 1991](https://doi.org/10.1007/978-1-4899-3472-7), *Statistical Reasoning with Imprecise Probabilities*; [Choquet 1954](https://doi.org/10.5802/aif.53), *Theory of capacities*; [Dempster 1967](https://doi.org/10.1214/aoms/1177698950), *Upper and Lower Probabilities Induced by a Multivalued Mapping*; [Dubois 2006](https://doi.org/10.1016/j.csda.2006.04.015), *Possibility theory and statistical reasoning*


### Credal Sets, Confidence Distributions, and Maximally Specific Contours

`PaperLib.Probability.Decision.PossibilityMeasure.CredalSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/PossibilityMeasure/CredalSet.lean) · 18 public theorems · 3 definitions · 448 lines

This module develops the precise-probability envelope theory of possibility measures, connecting the credal set $\mathscr{C}(\overline{\Pi})$ of dominated probability measures to calibrated confidence distributions and pushforward fiducial/pivot laws:

1. **Credal set and confidence distributions (`PaperLib.ProbabilityTheory.possibilityCredalSet`, `PaperLib.ProbabilityTheory.IsConfidenceDistribution`)**: a probability measure $Q$ belongs to the credal set generated by a contour $\pi : \Theta \to [0, 1]$ iff $Q(A) \le \overline{\Pi}(A)$ for every measurable $A \subseteq \Theta$, while $Q$ is a confidence distribution relative to a cut family $(C_\alpha)_{\alpha \in [0, 1]}$ iff $Q(C_\alpha) \ge 1 - \alpha$ for all $\alpha \in [0, 1]$.
2. **Destercke–Dubois characterization (`PaperLib.ProbabilityTheory.mem_possibilityCredalSet_iff_isConfidenceDistribution`, `PaperLib.ProbabilityTheory.mem_possibilityCredalSet_iff_forall_plausibilityCut`)**: for any measurable contour $\pi : \Theta \to [0, 1]$, a probability measure $Q$ lies in $\mathscr{C}(\overline{\Pi})$ iff $Q(\{\theta \mid \alpha < \pi(\theta)\}) \ge 1 - \alpha$ for all $\alpha \in [0, 1]$, with Dirac nonemptiness at attained unit modes.
3. **Maximally specific contour and level-set calibration identity (`PaperLib.ProbabilityTheory.specificContour`, `PaperLib.ProbabilityTheory.measureReal_plausibilityCut_compl_eq_of_atomless`)**: for a probability measure $P_U$ on $\mathrm{Aux}$, a measurable atomless score $f : \mathrm{Aux} \to \mathbb{R}$, and a measurable equivalence $u_x : \Theta \simeq^m \mathrm{Aux}$, the maximally specific contour $\pi(\theta) = P_U^{\mathrm{r}}(\{u \mid f(u) \le f(u_x(\theta))\})$ satisfies the exact boundary identity $Q^\star(C_\alpha^c) = \overline{\Pi}(C_\alpha^c) = \alpha$ for all $\alpha \in [0, 1]$, placing $Q^\star = P_U \circ u_x^{-1}$ in $\mathscr{C}(\overline{\Pi})$.

**Main declarations**

- `PaperLib.ProbabilityTheory.possibilityCredalSet`, `PaperLib.ProbabilityTheory.IsConfidenceDistribution`: credal set and confidence-distribution predicate.
- `PaperLib.ProbabilityTheory.mem_possibilityCredalSet_iff_isConfidenceDistribution`, `PaperLib.ProbabilityTheory.mem_possibilityCredalSet_iff_forall_plausibilityCut`: Destercke–Dubois credal-set theorem.
- `PaperLib.ProbabilityTheory.specificContour`, `PaperLib.ProbabilityTheory.measureReal_plausibilityCut_compl_eq_of_atomless`, `PaperLib.ProbabilityTheory.possibilityMeasure_plausibilityCut_compl_specificContour`, `PaperLib.ProbabilityTheory.pushforward_mem_possibilityCredalSet_of_atomless`: maximally specific possibility contour, level-set calibration identity, and credal membership.
- `PaperLib.ProbabilityTheory.exists_credal_gap_fin2`: finite strict-inclusion witness on `Fin 2`.

**Literature-linked results**

- *theorem, exact match* — Proves the Destercke-Dubois theorem characterizing credal set membership via confidence distributions and plausibility-cut dominance. (18 declarations; Destercke, Dubois & Chojnacki 2008; Martin & Liu 2013; Martin & Liu 2014)

**Sources**: [Walley 1991](https://doi.org/10.1007/978-1-4899-3472-7), *Statistical Reasoning with Imprecise Probabilities*; [Shafer 2020](https://doi.org/10.2307/j.ctv10vm1qb), *A Mathematical Theory of Evidence*; [Dubois & Prade 1988](https://doi.org/10.1007/978-1-4684-5287-7), *Possibility Theory*; [Destercke, Dubois & Chojnacki 2008](https://doi.org/10.1016/j.ijar.2008.07.003), *Unifying practical uncertainty representations – I: Generalized p-boxes*; [Martin & Liu 2013](https://doi.org/10.1080/01621459.2012.747960), *Inferential Models: A Framework for Prior-Free Posterior Probabilistic Inference*; [Martin & Liu 2014](https://doi.org/10.1080/01621459.2014.985827), *Marginal Inferential Models: Prior-Free Probabilistic Inference on Interest Parameters*


### Directional Convexity of Contours and Convexity of Choquet Level Functions

`PaperLib.Probability.Decision.PossibilityMeasure.DirectionalConvexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/PossibilityMeasure/DirectionalConvexity.lean) · 8 public theorems · 1 definitions · 821 lines

This module formalizes Ryan Martin's **directional convexity** condition for scalar possibility contours and the resulting convexity and midpoint bounds for Choquet level functions:

1. **Directional convexity (`PaperLib.ProbabilityTheory.IsDirectionallyConvexOn`)**: a real contour $\pi : \mathbb{R} \to [0, 1]$ is directionally convex on modal interval $[m_L, m_R]$ ($m_L \le m_R$) if $\pi \equiv 1$ on $[m_L, m_R]$, $\pi$ is nondecreasing and convex on $(-\infty, m_L]$, and $\pi$ is nonincreasing and convex on $[m_R, \infty)$.
2. **Convexity of Choquet level functions (`PaperLib.ProbabilityTheory.convexOn_Ioo_possibilityChoquetLevel`)**: when $\pi$ is directionally convex on $[m_L, m_R]$, the loss $\ell : \mathbb{R} \to \mathbb{R}$ is convex on $\mathbb{R}$, and $\ell$ is bounded above on every cut $C_\alpha(\pi)$ ($\alpha \in (0, 1)$), the level function $h(\alpha) = \sup\{\ell(\vartheta) \mid \pi(\vartheta) > \alpha\}$ is convex on the open unit interval $(0, 1)$—even when $\pi$ has jump discontinuities at the mode endpoints $m_L$ or $m_R$.
3. **Half-contour Choquet midpoint bound (`PaperLib.ProbabilityTheory.mul_half_le_intervalIntegral_of_convexOn_Ioo`, `PaperLib.ProbabilityTheory.mul_possibilityChoquetLevel_half_le_possibilityChoquet`)**: for nonnegative convex $\ell$ and integrable $h$, Jensen's midpoint inequality on $(0, p)$ yields $\pi(\theta) h(\pi(\theta)/2) \le \overline{\Pi}(\ell)$ for every $\theta \in \mathbb{R}$, together with an explicit tent-contour counterexample showing that convexity of $h$ on closed $[0, 1]$ fails at $\alpha = 1$ under the real supremum convention $\sup \emptyset = 0$ (`PaperLib.ProbabilityTheory.exists_not_convexOn_Icc_possibilityChoquetLevel`), whereas the continuous extension to $[0, 1]$ is convex.

**Main declarations**

- `PaperLib.ProbabilityTheory.IsDirectionallyConvexOn`: directional convexity predicate on a modal interval `[mL, mR]`.
- `PaperLib.ProbabilityTheory.IsDirectionallyConvexOn.neg`: reflection symmetry $x \mapsto \pi(-x)$.
- `PaperLib.ProbabilityTheory.convexOn_Ioo_possibilityChoquetLevel`: convexity of `possibilityChoquetLevel π ℓ` on `Ioo (0 : ℝ) 1`.
- `PaperLib.ProbabilityTheory.mul_half_le_intervalIntegral_of_convexOn_Ioo`, `PaperLib.ProbabilityTheory.mul_possibilityChoquetLevel_half_le_possibilityChoquet`: midpoint Jensen integral bound and half-contour Choquet lower bound.
- `PaperLib.ProbabilityTheory.exists_not_convexOn_Icc_possibilityChoquetLevel`: tent-contour counterexample showing closed-interval convexity on `[0, 1]` fails at `α = 1` via `sSup ∅ = 0`.

**Literature-linked results**

- *theorem, close match* — Establishes open-interval convexity and midpoint integral inequalities for Choquet level functions under directional convexity. (7 declarations; Martin & Liu 2013; Martin & Liu 2014)

**Sources**: [Walley 1991](https://doi.org/10.1007/978-1-4899-3472-7), *Statistical Reasoning with Imprecise Probabilities*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Dubois & Prade 1988](https://doi.org/10.1007/978-1-4684-5287-7), *Possibility Theory*; [Martin & Liu 2013](https://doi.org/10.1080/01621459.2012.747960), *Inferential Models: A Framework for Prior-Free Posterior Probabilistic Inference*; [Martin & Liu 2014](https://doi.org/10.1080/01621459.2014.985827), *Marginal Inferential Models: Prior-Free Probabilistic Inference on Interest Parameters*


### Liu Processes, Independent Families, and Canonical Path Realizations

`PaperLib.Probability.Decision.PossibilityMeasure.LiuProcess` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/PossibilityMeasure/LiuProcess.lean) · 39 public theorems · 10 definitions · 1,494 lines

Foundational definitions and canonical realizations for Liu processes (Liu 2008, 2015) over axiomatic uncertainty spaces from `PaperLib.Probability.Decision.PossibilityMeasure.UncertainMeasure`:

1. **Liu process and independent families (`IsLiuProcess`, `IsIndepLiuFamily`)**: continuous-time uncertain processes starting at `0` with Lipschitz sample paths, stationary normal increments $\mathcal{N}(0, s)$, independent-increment joint tail formulas, and finite-subset product independence.
2. **Lipschitz sample path space (`LiuSamplePath`)**: Lipschitz paths $\omega : \mathbb{R} \to \mathbb{R}$ anchored at $\omega(0) = 0$ with globally bounded derivative process $\omega'$, equipped with linear ray constructors `LiuSamplePath.linear` and two-state step-derivative constructors `LiuSamplePath.twoStep`.
3. **Canonical Liu process realization (`stdNormalContour`, `liuPathContour`, `liuMultiContour`, `canonicalMultiLiuProcess`)**: explicit construction of an `IsUncertainMeasure` and `IsUncertainProd` credibility space on $\iota \to \mathrm{LiuSamplePath}$ for any nonempty index type $\iota$, together with exact credibility evaluations $\alpha$ and $1 - \alpha$ for two-sided derivative-envelope events on measurable disjoint partitions $T_i^+ \sqcup T_i^- = I_i$.

**Main declarations and source correspondence**

- `\label{def:poss-liu-process}` — `PaperLib.ProbabilityTheory.IsLiuProcess`, `PaperLib.ProbabilityTheory.isLiuProcess_def`, `PaperLib.ProbabilityTheory.isLiuProcess_iff`, `PaperLib.ProbabilityTheory.IsLiuProcess.measure_increments_le`, `PaperLib.ProbabilityTheory.IsIndepLiuFamily`, `PaperLib.ProbabilityTheory.isIndepLiuFamily_def`, `PaperLib.ProbabilityTheory.isIndepLiuFamily_iff`.
- `\label{def:poss-liu-sample-path}` — `PaperLib.ProbabilityTheory.LiuSamplePath`, `PaperLib.ProbabilityTheory.LiuSamplePath.map_zero`, `PaperLib.ProbabilityTheory.LiuSamplePath.lipschitzWith`, `PaperLib.ProbabilityTheory.LiuSamplePath.measurable_derivFun`, `PaperLib.ProbabilityTheory.LiuSamplePath.bounded_deriv`, `PaperLib.ProbabilityTheory.LiuSamplePath.toFun_eq_integral`, `PaperLib.ProbabilityTheory.LiuSamplePath.intervalIntegrable_derivFun`, `PaperLib.ProbabilityTheory.LiuSamplePath.sub_eq_integral`, `PaperLib.ProbabilityTheory.LiuSamplePath.ofDeriv`, `PaperLib.ProbabilityTheory.LiuSamplePath.ofDeriv_apply`, `PaperLib.ProbabilityTheory.LiuSamplePath.ofDeriv_derivFun`, `PaperLib.ProbabilityTheory.LiuSamplePath.linear`, `PaperLib.ProbabilityTheory.LiuSamplePath.linear_apply`, `PaperLib.ProbabilityTheory.LiuSamplePath.linear_derivFun`, `PaperLib.ProbabilityTheory.LiuSamplePath.twoStep`, `PaperLib.ProbabilityTheory.LiuSamplePath.twoStep_apply`, `PaperLib.ProbabilityTheory.LiuSamplePath.twoStep_derivFun`.
- `\label{def:poss-canonical-liu-space}` — `PaperLib.ProbabilityTheory.stdNormalContour`, `PaperLib.ProbabilityTheory.stdNormalContour_def`, `PaperLib.ProbabilityTheory.stdNormalContour_apply`, `PaperLib.ProbabilityTheory.liuPathContour`, `PaperLib.ProbabilityTheory.liuPathContour_def`, `PaperLib.ProbabilityTheory.liuPathContour_apply`, `PaperLib.ProbabilityTheory.liuPathContour_linear`, `PaperLib.ProbabilityTheory.liuPathContour_mem_Icc`, `PaperLib.ProbabilityTheory.sSup_range_liuPathContour_eq_one`, `PaperLib.ProbabilityTheory.liuMultiContour`, `PaperLib.ProbabilityTheory.liuMultiContour_def`, `PaperLib.ProbabilityTheory.liuMultiContour_apply`, `PaperLib.ProbabilityTheory.canonicalMultiLiuProcess`, `PaperLib.ProbabilityTheory.canonicalMultiLiuProcess_def`, `PaperLib.ProbabilityTheory.canonicalMultiLiuProcess_apply`.
- `\label{thm:poss-canonical-liu-realization}` — `PaperLib.ProbabilityTheory.isUncertainMeasure_credibilityMeasure_liuPathContour`, `PaperLib.ProbabilityTheory.isUncertainMeasure_credibilityMeasure_liuMultiContour`, `PaperLib.ProbabilityTheory.isUncertainProd_credibilityMeasure_liuMultiContour`, `PaperLib.ProbabilityTheory.isLiuProcess_credibilityMeasure_liuPathContour`, `PaperLib.ProbabilityTheory.isLiuProcess_canonicalMultiLiuProcess`, `PaperLib.ProbabilityTheory.isIndepLiuFamily_canonicalMultiLiuProcess`, `PaperLib.ProbabilityTheory.credibilityMeasure_liuPath_le_envelope`, `PaperLib.ProbabilityTheory.credibilityMeasure_liuPath_lt_envelope`, `PaperLib.ProbabilityTheory.credibilityMeasure_liuMulti_le_envelope`, `PaperLib.ProbabilityTheory.credibilityMeasure_liuMulti_lt_envelope`.

**Literature-linked results**

- *theorem, close match* — Constructs canonical uncertain measures on Lipschitz path spaces realizing independent Liu processes. (39 declarations; Liu & Liu 2002)

**Sources**: [Liu 2015](https://doi.org/10.1007/978-3-662-44354-5), *Uncertainty Theory*; [Liu 2010](https://doi.org/10.1007/978-3-642-13959-8), *Uncertainty Theory*; [Grabisch 2016](https://doi.org/10.1007/978-3-319-30690-2), *Set Functions, Games and Capacities in Decision Making*; [Liu & Liu 2002](https://doi.org/10.1109/tfuzz.2002.800692), *Expected value of fuzzy variable and fuzzy expected value models*


### Preorder Stochastic Dominance and Haar Bathtub Rearrangements

`PaperLib.Probability.Decision.PossibilityMeasure.StochasticOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/PossibilityMeasure/StochasticOrder.lean) · 31 public theorems · 4 definitions · 705 lines

This module develops preorder stochastic dominance (Bergmann's theorem), its specialization to possibility contours (`eq:order` / `thm:cd`), and a σ-finite-free Haar translation Bathtub rearrangement inequality on additive measurable groups:

1. **Preorder stochastic dominance and Bergmann's theorem (`PaperLib.ProbabilityTheory.IsUpperSetOf`, `PaperLib.ProbabilityTheory.IsUpperFun`, `PaperLib.ProbabilityTheory.PreorderStochasticallyLe`, `PaperLib.ProbabilityTheory.lintegral_le_of_preorderStochasticallyLe`, `PaperLib.ProbabilityTheory.integral_le_of_preorderStochasticallyLe`)**: for an arbitrary relation $r : \Theta \to \Theta \to \mathrm{Prop}$, $Q_1 \preceq_{\mathrm{st}} Q_2$ ($Q_1(U) \le Q_2(U)$ for all measurable $r$-upper sets $U$) implies $\int f \, dQ_1 \le \int f \, dQ_2$ for all measurable $r$-increasing extended nonnegative functions and (under integrability) real functions via the layer-cake identity.
2. **Plausibility preorder and credal dominance (`PaperLib.ProbabilityTheory.plausibilityPreorder`, `PaperLib.ProbabilityTheory.mem_possibilityCredalSet_iff_preorderStochasticallyLe`, `PaperLib.ProbabilityTheory.possibilityChoquet_eq_integral_of_isUpperFun`)**: defining $\theta_1 \preceq_\pi \theta_2 \iff \pi(\theta_2) \le \pi(\theta_1)$, we prove that for a maximally specific atomless contour $\pi = \pi(P_U, f, u_x)$, $Q \in \mathscr{C}(\overline{\Pi})$ iff $Q$ is a probability measure stochastically dominated by $Q^\star = P_U \circ u_x^{-1}$, without plateau or continuity hypotheses on $\Theta$, and therefore $\overline{\Pi}(\ell) = Q^\star(\ell)$ for $\preceq_\pi$-increasing losses.
3. **Haar Bathtub rearrangement without $\sigma$-finiteness (`PaperLib.ProbabilityTheory.measure_withDensity_preimage_add_le`, `PaperLib.ProbabilityTheory.lintegral_le_comp_add_of_antitone_density`, `PaperLib.ProbabilityTheory.integral_le_comp_add_of_antitone_density`, `PaperLib.ProbabilityTheory.integral_le_comp_add_of_even_antitone_abs`)**: for a right-invariant measure $\mu$ on an additive measurable group $(E, +)$ and a probability measure $\nu = f \cdot \mu$ ($f \ge 0$), shifting an upper set of $f$ never increases its $\nu$-mass; dually, $\int h(u) \, d\nu(u) \le \int h(u + a) \, d\nu(u)$ whenever $h$ is antitone in $f$ (e.g. symmetric unimodal location models on $\mathbb{R}$), with no `SigmaFinite μ` hypothesis.

**Main declarations**

- `PaperLib.ProbabilityTheory.IsUpperSetOf`, `PaperLib.ProbabilityTheory.IsUpperFun`, `PaperLib.ProbabilityTheory.PreorderStochasticallyLe`: relation-based upper sets, upper functions, and stochastic dominance.
- `PaperLib.ProbabilityTheory.lintegral_le_of_preorderStochasticallyLe`, `PaperLib.ProbabilityTheory.integral_le_of_preorderStochasticallyLe_of_nonneg`, `PaperLib.ProbabilityTheory.integral_le_of_preorderStochasticallyLe`: Bergmann's dominance theorem.
- `PaperLib.ProbabilityTheory.plausibilityPreorder`, `PaperLib.ProbabilityTheory.mem_possibilityCredalSet_iff_preorderStochasticallyLe`, `PaperLib.ProbabilityTheory.possibilityChoquetE_eq_lintegral_of_isUpperFun`, `PaperLib.ProbabilityTheory.possibilityChoquet_eq_integral_of_isUpperFun`: credal set characterization via plausibility preorder stochastic dominance and Choquet supremum attainment.
- `PaperLib.ProbabilityTheory.measure_withDensity_preimage_add_le`, `PaperLib.ProbabilityTheory.lintegral_le_comp_add_of_antitone_density`, `PaperLib.ProbabilityTheory.integral_le_comp_add_of_antitone_density`, `PaperLib.ProbabilityTheory.integral_le_comp_add_of_even_antitone_abs`: Haar Bathtub rearrangement.
- `PaperLib.ProbabilityTheory.exists_not_preorderStochasticallyLe_fin2`: finite non-dominance witness.

**Literature-linked results**

- *theorem, close match* — Proves Bergmann-type expectation equivalence for preorder stochastic order and Haar bathtub rearrangement bounds on possibility contours. (31 declarations; Shanthikumar & Yao 1991; Destercke, Dubois & Chojnacki 2008)

**Sources**: [Shaked & Shanthikumar 2007](https://doi.org/10.1007/978-0-387-34675-5), *Stochastic Orders*; [Dubois & Prade 1988](https://doi.org/10.1007/978-1-4684-5287-7), *Possibility Theory*; [Walley 1991](https://doi.org/10.1007/978-1-4899-3472-7), *Statistical Reasoning with Imprecise Probabilities*; [Shanthikumar & Yao 1991](https://doi.org/10.1017/s0001867800023788), *Bivariate characterization of some stochastic order relations*; [Destercke, Dubois & Chojnacki 2008](https://doi.org/10.1016/j.ijar.2008.07.003), *Unifying practical uncertainty representations – I: Generalized p-boxes*


### Uncertain Measures, Credibility Realizations, Regular Distributions, and Canonical Laws

`PaperLib.Probability.Decision.PossibilityMeasure.UncertainMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/PossibilityMeasure/UncertainMeasure.lean) · 75 public theorems · 11 definitions · 1,216 lines

Flags: 1 formalization caveat

Axiomatic uncertainty theory (Liu 2007) over possibility and necessity capacities from `PaperLib.Probability.Decision.PossibilityMeasure.Basic`:

1. **Uncertain measures (`IsUncertainMeasure`)**: normality, complement self-duality, monotonicity, and `Summable`-guarded countable subadditivity, with empty-set, `[0, 1]`, nonemptiness, and finite-union calculus.
2. **Credibility realizations and Product Axiom (`credibilityMeasure`, `IsUncertainProd`, `prodContour`, `credibilityMeasure_iPi`)**: normalized contours induce uncertain measures and nonempty families of normalized contours induce normalized product contours satisfying $\mathrm{Cr}(\prod_i A_i) = \inf_i \mathrm{Cr}_i(A_i)$.
3. **Regular distributions and inversion (`uncertainDist`, `IsRegularUncertainDist`, `invUncertainDist`, `regular_comp_isLinearUncertainDist`)**: $\Phi(\Phi^{-1}(\alpha)) = \alpha$, threshold equivalences on $(0, 1)$, invariance to $\mathcal{L}(0, 1)$, and credibility realization.
4. **Canonical laws and moments (`linearUncertainDist`, `normalUncertainDist`, `stdNormalUncertainDist`, `stdNormalInvDist`)**: regularity, closed-form inverses, antisymmetry $\Phi^{-1}(1 - \alpha) = -\Phi^{-1}(\alpha)$, and $\mathcal{L}(0, 1)$ moment integrals.
5. **Witnesses**: `Fin 2 → Bool` product separation from additive probability and a concrete `stdNormalUncertainDist` realization on `ℝ`.

**Main declarations and source correspondence**

- `\label{def:poss-uncertain-measure}` — `PaperLib.ProbabilityTheory.IsUncertainMeasure`
- `\label{prop:poss-uncertain-calculus}` — `IsUncertainMeasure.{map_empty,nonneg,le_one,mem_Icc}`, `IsUncertainMeasure.{nonempty,map_compl,map_union_le,map_biUnion_finset_le}`
- `\label{def:poss-credibility-prod}` — `PaperLib.ProbabilityTheory.credibilityMeasure`, `PaperLib.ProbabilityTheory.IsUncertainProd`, `PaperLib.ProbabilityTheory.prodContour`
- `\label{thm:poss-credibility-uncertain-prod}` — `isUncertainMeasure_credibilityMeasure`, `credibilityMeasure_iPi`, `isUncertainProd_credibilityMeasure`
- `\label{def:poss-regular-inv-dist}` — `PaperLib.ProbabilityTheory.uncertainDist`, `PaperLib.ProbabilityTheory.IsRegularUncertainDist`, `PaperLib.ProbabilityTheory.invUncertainDist`
- `\label{thm:poss-regular-comp-linear}` — `apply_invUncertainDist`, `le_invUncertainDist_iff`, `regular_comp_isLinearUncertainDist`, `uncertainDist_credibilityMeasure_regular`
- `\label{def:poss-canonical-dists}` — `PaperLib.ProbabilityTheory.linearUncertainDist`, `PaperLib.ProbabilityTheory.normalUncertainDist`, `stdNormalUncertainDist`, `stdNormalInvDist`
- `\label{thm:poss-std-normal-moments}` — `isRegularUncertainDist_linearUncertainDist`, `isRegularUncertainDist_normalUncertainDist`, `invUncertainDist_stdNormalUncertainDist_eq`, `stdNormalInvDist_one_sub`, `integral_invUncertainDist_linearUncertainDist_unit_pow`
- `\label{prop:poss-uncertain-witnesses}` — `exists_credibilityMeasure_prod_separation_bool`

**Literature-linked results**

- *theorem, exact match* — Establishes normality, duality, monotonicity, countable subadditivity, and credibility realizations of Liu's uncertain measures. (75 declarations; Liu & Liu 2002)

**Sources**: [Liu 2010](https://doi.org/10.1007/978-3-642-13959-8), *Uncertainty Theory*; [Liu 2015](https://doi.org/10.1007/978-3-662-44354-5), *Uncertainty Theory*; [Grabisch 2016](https://doi.org/10.1007/978-3-319-30690-2), *Set Functions, Games and Capacities in Decision Making*; [Liu & Liu 2002](https://doi.org/10.1109/tfuzz.2002.800692), *Expected value of fuzzy variable and fuzzy expected value models*


### Probability Boxes, Error Bands, Interval Bounds, and Propagated Operations

`PaperLib.Probability.Decision.ProbabilityBox.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/ProbabilityBox/Basic.lean) · 36 public theorems · 10 definitions · 735 lines

This module develops the foundational theory of real probability boxes (**p-boxes**) in the sense of Ferson, Kreinovich, Ginzburg, Myers, and Sentz, bridged directly to `ProbabilityTheory.IsCdf` (`PaperLib.Probability.Cdf.Basic`), `ProbabilityTheory.cdf`, and first-order stochastic order:

1. **Core `PBox` structure and credal membership**: `PaperLib.ProbabilityTheory.PBox` pairs lower and upper cumulative distribution functions `lo, hi : ℝ → ℝ` satisfying `lo x ≤ hi x` everywhere; `PaperLib.ProbabilityTheory.PBox.mem` defines membership of a Borel measure `μ : Measure ℝ` by pointwise sandwiching `B.lo x ≤ cdf μ x ≤ B.hi x`.
2. **Degenerate CDF embedding and truncated Kolmogorov–Smirnov / $L^1$ error bands**: `PaperLib.ProbabilityTheory.PBox.ofCdf` embeds any `ProbabilityTheory.IsCdf` function as a singleton p-box; `PaperLib.ProbabilityTheory.PBox.ofErrorBand` constructs the truncated `[a, b]` error band around `F` of radius `r ≥ 0` (together with `PaperLib.ProbabilityTheory.PBox.not_isCdf_max_zero_sub_of_pos`, showing why untruncated `max 0 (F x - r)` fails the `+∞` limit `1` whenever `r > 0`), and `PaperLib.ProbabilityTheory.PBox.mem_ofErrorBand_of_intervalIntegral_abs_sub_le` establishes p-box enclosure from $L^1([a, b])$ density approximation (with specialization `PaperLib.ProbabilityTheory.PBox.mem_ofErrorBand_of_lintegral_abs_sub_le` on `[-1, 1]`).
3. **Interval probability bounds, monotone transformations, and independent convolution**: `PaperLib.ProbabilityTheory.PBox.measureReal_Ioc_le`, `PaperLib.ProbabilityTheory.PBox.le_measureReal_Ioc`, `PaperLib.ProbabilityTheory.PBox.measureReal_Icc_le_of_noAtoms`, and `PaperLib.ProbabilityTheory.PBox.le_measureReal_Icc_of_noAtoms` bound interval masses between `B.lo b - B.hi a` and `B.hi b - B.lo a`; `PaperLib.ProbabilityTheory.PBox.mapMonotone` and `PaperLib.ProbabilityTheory.PBox.conv` propagate p-boxes under monotone maps and independent sums (`PaperLib.ProbabilityTheory.PBox.mem_mapMonotone`, `PaperLib.ProbabilityTheory.PBox.mem_conv`).
4. **Non-vacuity and uniform-interval witnesses**: `PaperLib.ProbabilityTheory.PBox.exists_mem`, `PaperLib.ProbabilityTheory.PBox.instNontrivialPBox`, and `PaperLib.ProbabilityTheory.PBox.uniformInterval` provide canonical inhabited and non-degenerate witnesses.

**Main declarations**

- `PaperLib.ProbabilityTheory.PBox`, `PaperLib.ProbabilityTheory.PBox.mem`, `PaperLib.ProbabilityTheory.PBox.mem_def`, `PaperLib.ProbabilityTheory.PBox.mem_iff`: bundled probability box and credal set membership.
- `PaperLib.ProbabilityTheory.PBox.ofCdf`, `PaperLib.ProbabilityTheory.PBox.mem_ofCdf_iff`: degenerate p-box from a cumulative distribution function.
- `PaperLib.ProbabilityTheory.PBox.ofErrorBand`, `PaperLib.ProbabilityTheory.PBox.mem_ofErrorBand`, `PaperLib.ProbabilityTheory.PBox.mem_ofErrorBand_of_intervalIntegral_abs_sub_le`, `PaperLib.ProbabilityTheory.PBox.mem_ofErrorBand_of_lintegral_abs_sub_le`, `PaperLib.ProbabilityTheory.PBox.not_isCdf_max_zero_sub_of_pos`: truncated error-band p-boxes and $L^1$ density approximation soundness.
- `PaperLib.ProbabilityTheory.PBox.measureReal_Ioc_le`, `PaperLib.ProbabilityTheory.PBox.le_measureReal_Ioc`, `PaperLib.ProbabilityTheory.PBox.measureReal_Icc_le_of_noAtoms`, `PaperLib.ProbabilityTheory.PBox.le_measureReal_Icc_of_noAtoms`: worst-case interval probability bounds.
- `PaperLib.ProbabilityTheory.PBox.mapMonotone`, `PaperLib.ProbabilityTheory.PBox.mem_mapMonotone`, `PaperLib.ProbabilityTheory.PBox.conv`, `PaperLib.ProbabilityTheory.PBox.mem_conv`: sound monotone image and independent convolution of p-boxes.
- `PaperLib.ProbabilityTheory.PBox.exists_mem`, `PaperLib.ProbabilityTheory.PBox.instNontrivialPBox`, `PaperLib.ProbabilityTheory.PBox.uniformInterval`, `PaperLib.ProbabilityTheory.PBox.exists_nondegenerate`: non-vacuity, nontriviality, and uniform-interval p-box witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves CDF containment guarantees, closure under monotone transformations, and soundness of p-box interval enclosures. (36 declarations; Destercke, Dubois & Chojnacki 2008; Williamson & Downs 1990)

**Sources**: [Walley 1991](https://doi.org/10.1007/978-1-4899-3472-7), *Statistical Reasoning with Imprecise Probabilities*; [Shafer 2020](https://doi.org/10.2307/j.ctv10vm1qb), *A Mathematical Theory of Evidence*; [Nelsen 1999](https://doi.org/10.1007/978-1-4757-3076-0), *An Introduction to Copulas*; [Destercke, Dubois & Chojnacki 2008](https://doi.org/10.1016/j.ijar.2008.07.003), *Unifying practical uncertainty representations – I: Generalized p-boxes*; [Williamson & Downs 1990](https://doi.org/10.1016/0888-613x(90)90022-t), *Probabilistic arithmetic. I. Numerical methods for calculating convolutions and dependency bounds*


### Dempster–Shafer Structures, Credal Soundness, and Independent Arithmetic

`PaperLib.Probability.Decision.ProbabilityBox.DempsterShafer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/ProbabilityBox/DempsterShafer.lean) · 30 public theorems · 7 definitions · 740 lines

This module develops finite real-interval Dempster–Shafer belief structures (`PaperLib.ProbabilityTheory.FocalElement` and `PaperLib.ProbabilityTheory.DempsterShafer`) and connects them to probability boxes (`PaperLib.ProbabilityTheory.PBox`), random-set selection couplings, and independent binary interval arithmetic:

1. **Focal elements and Dempster–Shafer structures**: `PaperLib.ProbabilityTheory.FocalElement` pairs a closed real interval `NumericalAnalysis.RealInterval` with a nonnegative basic probability assignment `mass`; `PaperLib.ProbabilityTheory.DempsterShafer` bundles a list of focal elements whose masses sum to `1`, proving nonemptiness (`PaperLib.ProbabilityTheory.DempsterShafer.cells_nonempty`) and unit upper bounds (`PaperLib.ProbabilityTheory.DempsterShafer.mass_le_one`).
2. **Belief, plausibility, and induced `PaperLib.ProbabilityTheory.PBox`**: `PaperLib.ProbabilityTheory.DempsterShafer.belief` and `PaperLib.ProbabilityTheory.DempsterShafer.plausibility` sum the masses of cells contained in or intersecting a target set `A : Set ℝ`, yielding monotonicity, `belief ≤ plausibility`, complement duality, and the canonical p-box `PaperLib.ProbabilityTheory.DempsterShafer.toPBox` via right-continuous step-CDF sums.
3. **Random-set selection soundness**: `PaperLib.ProbabilityTheory.DempsterShafer.mem_toPBox_of_selection` proves that if a measurable selector `idx : Ω → Fin ds.cells.length` matches the cell masses of `ds` and encloses `X ω` almost surely, then the law `P.map X` belongs to `ds.toPBox`.
4. **Independent binary arithmetic**: `PaperLib.ProbabilityTheory.DempsterShafer.mapIndependent` forms the Cartesian product of two Dempster–Shafer structures under an interval operation `op`, and `PaperLib.ProbabilityTheory.DempsterShafer.mem_toPBox_mapIndependent` proves that whenever `X` and `Y` are independent (`IndepFun X Y P`) and `op` soundly encloses a measurable binary map `f : ℝ → ℝ → ℝ`, the pushforward law `P.map (fun ω ↦ f (X ω) (Y ω))` belongs to `(ds₁.mapIndependent op ds₂).toPBox`.

**Main declarations**

- `PaperLib.ProbabilityTheory.FocalElement`, `PaperLib.ProbabilityTheory.DempsterShafer`, `PaperLib.ProbabilityTheory.DempsterShafer.cells_nonempty`, `PaperLib.ProbabilityTheory.DempsterShafer.mass_le_one`: focal elements and normalized mass assignments.
- `PaperLib.ProbabilityTheory.DempsterShafer.belief`, `PaperLib.ProbabilityTheory.DempsterShafer.plausibility`, `PaperLib.ProbabilityTheory.DempsterShafer.belief_le_plausibility`, `PaperLib.ProbabilityTheory.DempsterShafer.belief_Iic_eq`, `PaperLib.ProbabilityTheory.DempsterShafer.plausibility_Iic_eq`, `PaperLib.ProbabilityTheory.DempsterShafer.toPBox`: belief/plausibility calculus and p-box embedding.
- `PaperLib.ProbabilityTheory.DempsterShafer.mem_toPBox_of_selection`: random-set coupling soundness.
- `PaperLib.ProbabilityTheory.DempsterShafer.mapIndependent`, `PaperLib.ProbabilityTheory.DempsterShafer.mem_toPBox_mapIndependent`: independent binary arithmetic.

**Literature-linked results**

- *theorem, exact match* — Proves credal soundness of selection couplings, belief-plausibility duality, and independent binary interval arithmetic bounds. (30 declarations; Dempster 1967; Destercke, Dubois & Chojnacki 2008; Williamson & Downs 1990)

**Sources**: [Shafer 2020](https://doi.org/10.2307/j.ctv10vm1qb), *A Mathematical Theory of Evidence*; [Walley 1991](https://doi.org/10.1007/978-1-4899-3472-7), *Statistical Reasoning with Imprecise Probabilities*; [Dubois & Prade 1988](https://doi.org/10.1007/978-1-4684-5287-7), *Possibility Theory*; [Dempster 1967](https://doi.org/10.1214/aoms/1177698950), *Upper and Lower Probabilities Induced by a Multivalued Mapping*; [Destercke, Dubois & Chojnacki 2008](https://doi.org/10.1016/j.ijar.2008.07.003), *Unifying practical uncertainty representations – I: Generalized p-boxes*; [Williamson & Downs 1990](https://doi.org/10.1016/0888-613x(90)90022-t), *Probabilistic arithmetic. I. Numerical methods for calculating convolutions and dependency bounds*


### Fréchet–Hoeffding Joint-Table Enclosures and Multi-Step Confidence Union Bounds

`PaperLib.Probability.Decision.ProbabilityBox.Frechet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/ProbabilityBox/Frechet.lean) · 10 public theorems · 4 definitions · 490 lines

This module develops dependence-free worst-case probability-box propagation for finite Dempster–Shafer structures (`PaperLib.ProbabilityTheory.DempsterShafer`) via linear-programming optimization over admissible joint probability tables (`PaperLib.ProbabilityTheory.JointTable`), together with multi-step confidence union bounds:

1. **Admissible joint cell tables**: `PaperLib.ProbabilityTheory.JointTable` models the polytope of nonnegative joint cell probability tables `w : Fin n₁ → Fin n₂ → ℝ` having prescribed marginals `ds₁` and `ds₂` and vanishing outside an admissibility predicate `allowed`. `PaperLib.ProbabilityTheory.DempsterShafer.prod_mem_jointTable` witnesses nonemptiness via the independent product table.
2. **Fréchet–Hoeffding bounds and induced p-box**: `PaperLib.ProbabilityTheory.DempsterShafer.frechetLowerBound` and `PaperLib.ProbabilityTheory.DempsterShafer.frechetUpperBound` optimize the upper- and lower-endpoint CDF indicators over `PaperLib.ProbabilityTheory.JointTable ds₁ ds₂ allowed`; `PaperLib.ProbabilityTheory.DempsterShafer.frechetPBox` packages them into a valid `PaperLib.ProbabilityTheory.PBox`.
3. **Worst-case enclosure under arbitrary dependence**: `PaperLib.ProbabilityTheory.DempsterShafer.frechetBounds_of_joint_selection` (with binary specialization `PaperLib.ProbabilityTheory.DempsterShafer.mem_toPBox_of_joint_selection`) proves that for any joint random-set selectors `(idxX, idxY)` on a common probability space without independence assumptions, the empirical cell distribution belongs to `PaperLib.ProbabilityTheory.JointTable ds₁ ds₂ allowed` and the CDF of any enclosed observable is sandwiched pointwise between `PaperLib.ProbabilityTheory.DempsterShafer.frechetLowerBound` and `PaperLib.ProbabilityTheory.DempsterShafer.frechetUpperBound`.
4. **Multi-step confidence union bound**: `PaperLib.ProbabilityTheory.DempsterShafer.union_bound_confidence` proves that if each step `k : Fin m` restricts selectors to an index subset `S k` carrying mass at least `c k`, then all steps simultaneously fall in `S k` with probability at least `1 - ∑ k, (1 - c k)`.

**Main declarations**

- `PaperLib.ProbabilityTheory.JointTable`, `PaperLib.ProbabilityTheory.mem_jointTable_iff`, `PaperLib.ProbabilityTheory.DempsterShafer.prod_mem_jointTable`: admissible joint cell couplings.
- `PaperLib.ProbabilityTheory.DempsterShafer.frechetLowerBound`, `PaperLib.ProbabilityTheory.DempsterShafer.frechetUpperBound`, `PaperLib.ProbabilityTheory.DempsterShafer.frechetPBox`: Fréchet–Hoeffding p-box bounds.
- `PaperLib.ProbabilityTheory.DempsterShafer.frechetBounds_of_joint_selection`, `PaperLib.ProbabilityTheory.DempsterShafer.mem_toPBox_of_joint_selection`: soundness under arbitrary dependence.
- `PaperLib.ProbabilityTheory.DempsterShafer.union_bound_confidence`: multi-step confidence union bound.

**Literature-linked results**

- *theorem, exact match* — Proves membership of arbitrary joint couplings in the Frechet-Hoeffding p-box and multi-step confidence union enclosures. (9 declarations; Williamson & Downs 1990; Destercke, Dubois & Chojnacki 2008; Dempster 1967)

**Sources**: [Nelsen 1999](https://doi.org/10.1007/978-1-4757-3076-0), *An Introduction to Copulas*; [Walley 1991](https://doi.org/10.1007/978-1-4899-3472-7), *Statistical Reasoning with Imprecise Probabilities*; [Shafer 2020](https://doi.org/10.2307/j.ctv10vm1qb), *A Mathematical Theory of Evidence*; [Williamson & Downs 1990](https://doi.org/10.1016/0888-613x(90)90022-t), *Probabilistic arithmetic. I. Numerical methods for calculating convolutions and dependency bounds*; [Destercke, Dubois & Chojnacki 2008](https://doi.org/10.1016/j.ijar.2008.07.003), *Unifying practical uncertainty representations – I: Generalized p-boxes*; [Dempster 1967](https://doi.org/10.1214/aoms/1177698950), *Upper and Lower Probabilities Induced by a Multivalued Mapping*


### Proper Scoring Rules and Bayes Acts

`PaperLib.Probability.Decision.ProperScoring.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/ProperScoring/Basic.lean) · 29 public theorems · 9 definitions · 262 lines

General decision-theoretic foundations for negatively oriented scoring rules and Bayes acts in `ℝ` and `EReal`, proving the equivalence between minimizing expected loss under a Bayes-optimal act and properness of the induced scoring rule (`ProbabilityTheory.isProperScoringRuleReal_of_isBayesAct`, `ProbabilityTheory.isBayesAct_of_isProperScoringRuleReal`, and extended-real counterparts).

**Main declarations**

- `ProbabilityTheory.IsBayesAct`, `ProbabilityTheory.integral_le_of_isBayesAct`: Bayes-act optimality for real-valued loss functions `ℓ : D → X → ℝ`.
- `ProbabilityTheory.expectedScoreReal`, `ProbabilityTheory.IsProperScoringRuleReal`, `ProbabilityTheory.IsStrictlyProperScoringRuleReal`, `ProbabilityTheory.isStrictlyProperScoringRuleReal_iff_lt`: expected score, propriety, and strict propriety for real scoring rules.
- `ProbabilityTheory.isProperScoringRuleReal_of_isBayesAct`, `ProbabilityTheory.isBayesAct_of_isProperScoringRuleReal`: Bayes-act / scoring-rule correspondence in `ℝ`.
- `ProbabilityTheory.expectedScoreEReal`, `ProbabilityTheory.expectedScoreEReal_of_nonneg`, `ProbabilityTheory.expectedScoreEReal_of_real_integrable`: extended-real expected score via positive- and negative-part Lebesgue integrals.
- `ProbabilityTheory.IsProperScoringRuleEReal`, `ProbabilityTheory.IsStrictlyProperScoringRuleEReal`, `ProbabilityTheory.expectedLossEReal`, `ProbabilityTheory.IsBayesActEReal`, `ProbabilityTheory.isProperScoringRuleEReal_of_isBayesAct`, `ProbabilityTheory.isBayesActEReal_of_isProperScoringRuleEReal`: extended-real propriety and Bayes-act correspondence.

**Sources**: [Berger 1985](https://doi.org/10.1007/978-1-4757-4286-2), *Statistical Decision Theory and Bayesian Analysis*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Gneiting & Raftery 2007](https://doi.org/10.1198/016214506000001437), *Strictly Proper Scoring Rules, Prediction, and Estimation*; [Savage 1971](https://doi.org/10.1080/01621459.1971.10482346), *Elicitation of Personal Probabilities and Expectations*; [Dawid 2006](https://doi.org/10.1007/s10463-006-0099-8), *The geometry of proper scoring rules*


### Dawid–Sebastiani and Marginal Dawid–Sebastiani Scoring Rules

`PaperLib.Probability.Decision.ProperScoring.DawidSebastiani` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/ProperScoring/DawidSebastiani.lean) · 16 public theorems · 3 definitions · 319 lines

Properness and mean–variance identifiability of the Dawid–Sebastiani score (DSS) on `ℝ` and its coordinatewise marginal version `ProbabilityTheory.marginalDSS` on `EuclideanSpace ℝ ι`, together with Gaussian strict properness and explicit `ℝ` and `EuclideanSpace ℝ (Fin 2)` examples.

**Main definitions**

- `ProbabilityTheory.dawidSebastianiScoreReal`, `ProbabilityTheory.dawidSebastianiScore`, `ProbabilityTheory.marginalDSS`: parametric, univariate, and coordinate-marginal Dawid–Sebastiani scoring rules.

**Main results**

- `ProbabilityTheory.integral_dawidSebastianiScoreReal`, `ProbabilityTheory.dawidSebastianiScore_proper`, `ProbabilityTheory.dawidSebastianiScore_eq_iff`, `ProbabilityTheory.dawidSebastianiScore_self_le`, `ProbabilityTheory.dawidSebastianiScore_expected_eq_iff`, `ProbabilityTheory.isStrictlyProperScoringRuleReal_dawidSebastianiScore_gaussian`: exact expected score, properness, mean–variance uniqueness, and Gaussian strict properness.
- `ProbabilityTheory.integral_marginalDSS`, `ProbabilityTheory.marginalDSS_self_le`, `ProbabilityTheory.marginalDSS_expected_eq_iff`: marginal expected score, properness, and coordinatewise mean–variance recovery on `EuclideanSpace ℝ ι`.
- `ProbabilityTheory.dawidSebastianiScore_gaussianReal_strict_lt`, `ProbabilityTheory.marginalDSS_fin2_strict_lt`: Gaussian and `Fin 2` strict-gap examples.

**Literature-linked results**

- *theorem, exact match* — Exact expected score, properness, mean–variance uniqueness, Gaussian strict properness, and coordinatewise marginal DSS identifiability. (9 declarations; Gneiting & Raftery 2007)

**Sources**: [Gneiting & Raftery 2007](https://doi.org/10.1198/016214506000001437), *Strictly Proper Scoring Rules, Prediction, and Estimation*


### Discrete and Continuous Logarithmic Scoring Rules

`PaperLib.Probability.Decision.ProperScoring.LogScore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/ProperScoring/LogScore.lean) · 21 public theorems · 4 definitions · 550 lines

Strict properness of the extended-real discrete negative log-probability score `ProbabilityTheory.discreteNegLogScore` on finitely supported and two-point probability measures (alongside the countable-support Gibbs inequality and finite-entropy uniqueness criterion), the continuous negative log-density Gibbs inequality and almost-everywhere uniqueness theorem, and concrete Bernoulli and step-density non-vacuity witnesses.

**Main declarations**

- `ProbabilityTheory.finiteSupportProbMeasures`, `ProbabilityTheory.twoPointProbMeasures`, `ProbabilityTheory.countableSupportProbMeasures`: discrete support classes of probability measures.
- `ProbabilityTheory.discreteNegLogScore`, `ProbabilityTheory.discreteNegLogScore_nonneg`, `ProbabilityTheory.measurable_discreteNegLogScore`, `ProbabilityTheory.measurable_discreteNegLogScore_apply`: discrete negative log-probability score in `EReal`, nonnegativity, and outcome and Giry measurability.
- `ProbabilityTheory.expectedScoreEReal_discreteNegLogScore_le`, `ProbabilityTheory.isProperScoringRuleEReal_discreteNegLogScore_countableSupport`, `ProbabilityTheory.eq_of_expectedScoreEReal_discreteNegLogScore_eq`, `ProbabilityTheory.isStrictlyProperScoringRuleEReal_discreteNegLogScore_finiteSupport`, `ProbabilityTheory.isStrictlyProperScoringRuleEReal_discreteNegLogScore_twoPoint`: countable Gibbs inequality, finite-entropy uniqueness, and strict properness on finite and two-point laws.
- `ProbabilityTheory.integral_neg_log_le_neg_log`, `ProbabilityTheory.integral_neg_log_eq_iff`: continuous negative log-density Gibbs inequality and almost-everywhere equality criterion.
- `ProbabilityTheory.discreteNegLogScore_bernoulli_strict_lt`, `ProbabilityTheory.integral_neg_log_step_strict_lt`: discrete and continuous strict-gap witnesses.

**Sources**: [Berger 1985](https://doi.org/10.1007/978-1-4757-4286-2), *Statistical Decision Theory and Bayesian Analysis*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Good 1952](https://doi.org/10.1111/j.2517-6161.1952.tb00104.x), *Rational Decisions*; [Gneiting & Raftery 2007](https://doi.org/10.1198/016214506000001437), *Strictly Proper Scoring Rules, Prediction, and Estimation*; [Savage 1971](https://doi.org/10.1080/01621459.1971.10482346), *Elicitation of Personal Probabilities and Expectations*


### Fixed-Confidence Pure Exploration: Binary KL Bounds and Causal Policies

`PaperLib.Probability.Decision.PureExploration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/PureExploration.lean) · 75 public theorems · 21 definitions · 1,320 lines

Flags: 1 formalization caveat

This module develops measure-theoretic foundations and binary Kullback–Leibler divergence bounds for fixed-confidence pure exploration in finite-armed stochastic multi-armed bandits over canonical Mathlib types (`Fintype ι`, `MeasurableSpace E`, `Measure Ω`, `Filtration`, `IsStoppingTime`, `WithTop ℕ`, and `InformationTheory.klDiv`):

1. **Binary KL divergence and Kaufmann–Cappé–Garivier bounds**: `ProbabilityTheory.binaryKL` on `ℝ × ℝ` with algebraic, monotonicity, and data-processing APIs (`ofReal_binaryKL_le_klDiv`), the sharp global inequality `Real.log (1 / (2.4 * δ)) ≤ binaryKL δ (1 - δ)` for all `δ ∈ (0, 1)` (`log_div_two_point_four_le_binaryKL`), and the exact small-`δ` asymptotic limit `binaryKL δ (1 - δ) / Real.log (1 / δ) → 1` (`tendsto_binaryKL_div_log`).
2. **Probability simplex, alternative sets, pure exploration policies, and `δ`-correctness**: nonemptiness, convexity, closedness, and compactness of `ProbabilityTheory.probSimplex` (imported from `PaperLib.Probability.Decision.BanditsWithKnapsacks.OnlineDynamics`), `pureExplAltSet`, causal measurable `PureExplorationPolicy`, deterministic and probabilistic traces (`peTrace`, `peHistory`, `pePullCount`, `peStopTime`, `peRecommend`, `peStoppedPullCount`), the natural bandit filtration `peFiltration`, stopping-time measurability, and `IsDeltaCorrect` / `IsDeltaSound`.

**Public declarations** (extracted from source; the module docstring lists none)

`binaryKL`, `binaryKL_def`, `binaryKL_apply`, `binaryKL_self`, `binaryKL_symm`, `binaryKL_zero_left`, `binaryKL_one_left`, `binaryKL_nonneg`, `binaryKL_eq_zero_iff`, `binaryKL_pos_iff`, `binaryKL_one_sub_self`, `binaryKL_mono_left`, `binaryKL_anti_right`, `binaryKL_le_of_le_of_ge`, `log_div_two_point_four_le_binaryKL`, `tendsto_binaryKL_div_log`, `ofReal_binaryKL_le_klDiv`, `binaryKL_le_toReal_klDiv`, `nonempty_probSimplex`, `convex_probSimplex`, `isClosed_probSimplex`, `isCompact_probSimplex`, `pureExplAltSet`, `pureExplAltSet_def`, `mem_pureExplAltSet_iff`, `PureExplorationPolicy`, `PureExplorationPolicy.IsMeasurable`, `PureExplorationPolicy.isMeasurable_def`, `PureExplorationPolicy.isMeasurable_iff`, `peHistCount`, `peHistCount_def`, `peTrace`, `peTraceArm`, `peTraceCount`, `peTraceReward`, `peTraceStopTime`, `peTraceRecommend`, `peTraceArm_def`, `peTraceCount_def`, `peTraceReward_def` …

**Sources**: [Kaufmann, Cappé & Garivier 2014](https://doi.org/10.48550/arxiv.1407.4443), *On the Complexity of Best Arm Identification in Multi-Armed Bandit Models*; [Slivkins 2019](https://doi.org/10.1561/2200000068), *Introduction to Multi-Armed Bandits*; [Bubeck & Cesa-Bianchi 2012](https://doi.org/10.1561/2200000024), *Regret Analysis of Stochastic and Nonstochastic Multi-armed Bandit Problems*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Dembo & Zeitouni 1998](https://doi.org/10.1007/978-1-4612-5320-4), *Large Deviations Techniques and Applications*


### Quadrangle Projections, Error-Shaping Decomposition, and Conditional Regression

`PaperLib.Probability.Decision.QuadrangleRegression` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/QuadrangleRegression.lean) · 30 public theorems · 2 definitions · 816 lines

Establishes uniform `L²`-ball coercivity of regular error measures along constant shifts, proves Parts (c)–(e) of the Rockafellar–Uryasev Quadrangle Theorem together with full quadrangle generation, derives the error-shaping and conditional-distribution regression decompositions, and constructs the mean-based (`L²` variance) regular risk quadrangle with a non-degenerate witness on `Bool` under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.IsRegularErrorMeasure.exists_coercivity_bound`: uniform `L²`-ball coercivity of a regular error measure along constant shifts.
- `ProbabilityTheory.IsRegularErrorMeasure.exists_Icc_eq_quadrangleStatistic`, `ProbabilityTheory.IsRegularErrorMeasure.isRegularDeviationMeasure_quadrangleDeviationOfError`, `ProbabilityTheory.IsRegularRegretMeasure.isRegularRiskMeasure_quadrangleRiskOfRegret`, `ProbabilityTheory.IsRegularErrorMeasure.isRegularRiskQuadrangle`: Quadrangle Theorem Parts (c)–(e) and full quadrangle generation from a regular error measure.
- `ProbabilityTheory.regressionResidualLp`, `ProbabilityTheory.error_shaping_decomposition`: `L²` regression residuals and the error-shaping decomposition over shift-invariant predictors.
- `ProbabilityTheory.expectation_regression_optimal_of_ae_condDistrib`: conditional-distribution optimality for expectation-type regression losses via kernel disintegration.
- `ProbabilityTheory.l2MeanQuadrangleError`, `ProbabilityTheory.isRegularRiskQuadrangle_l2MeanQuadrangle`, `ProbabilityTheory.exists_nontrivial_regularRiskQuadrangle_bool`: mean-based (`L²` variance) regular risk quadrangle and non-degenerate coin-flip witness.

**Sources**: [Rockafellar & Uryasev 2013](https://doi.org/10.1016/j.sorms.2013.03.001), *The fundamental risk quadrangle in risk management, optimization and statistical estimation*; [Uryasev 2002](https://doi.org/10.1109/cifer.2000.844598), *Conditional value-at-risk: optimization algorithms and applications*; [Shapiro 2012](https://doi.org/10.1287/moor.1120.0563), *On Kusuoka Representation of Law Invariant Risk Measures*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Conditional Quantile-Envelope Risk Measures

`PaperLib.Probability.Decision.QuantileEnvelope.Conditional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/QuantileEnvelope/Conditional.lean) · 20 public theorems · 3 definitions · 817 lines

This module develops conditional quantile-envelope risk measures via regular conditional distributions (`ProbabilityTheory.condDistrib`), proving $\mathcal{G}$-measurability, support-boundedness, almost-everywhere monotonicity, subadditivity, $\mathcal{G}$-translation invariance, $\mathcal{G}$-positive homogeneity, trivial-$\sigma$-algebra reduction, and independent-factor evaluation. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `ProbabilityTheory.condLaw`: regular conditional law of a real random variable given a sub-$\sigma$-algebra, realized as a Markov kernel via `ProbabilityTheory.condDistrib`.
- `ProbabilityTheory.condQuantileEnvelopeRisk`: conditional quantile-envelope risk measure `ω ↦ quantileEnvelopeRisk M (condLaw m P X ω)`.

**Main results**

- `ProbabilityTheory.measurable_spectralRiskMeasure_kernel`, `ProbabilityTheory.measurable_condQuantileEnvelopeRisk_of_finite`, `ProbabilityTheory.aestronglyMeasurable_condQuantileEnvelopeRisk`, `ProbabilityTheory.memLp_condQuantileEnvelopeRisk`: kernel measurability, finite-envelope measurability, almost-everywhere $\mathcal{G}$-measurability on $L^2$, and $L^2$ integrability.
- `ProbabilityTheory.condQuantileEnvelopeRisk_congr_ae`, `ProbabilityTheory.condQuantileEnvelopeRisk_ae_bounds`, `ProbabilityTheory.condQuantileEnvelopeRisk_mono_ae_of_ae_bound`, `ProbabilityTheory.condQuantileEnvelopeRisk_mono_ae`, `ProbabilityTheory.condQuantileEnvelopeRisk_add_le_ae_of_ae_bound`, `ProbabilityTheory.condQuantileEnvelopeRisk_add_le_ae`, `ProbabilityTheory.condQuantileEnvelopeRisk_add_const_ae_of_ae_bound`, `ProbabilityTheory.condQuantileEnvelopeRisk_add_const_ae`, `ProbabilityTheory.condQuantileEnvelopeRisk_mul_nonneg_ae_of_ae_bound`, `ProbabilityTheory.condQuantileEnvelopeRisk_mul_nonneg_ae`: almost-sure support bounds and conditional coherence properties (monotonicity, subadditivity, $\mathcal{G}$-translation invariance, and $\mathcal{G}$-positive homogeneity).
- `ProbabilityTheory.condLaw_comp_indep_ae`, `ProbabilityTheory.condQuantileEnvelopeRisk_indep_ae`, `ProbabilityTheory.condQuantileEnvelopeRisk_trivial_ae`: independent-factor disintegration and trivial-$\sigma$-algebra reduction to unconditional quantile-envelope risk.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; Föllmer & Schied 2004, *Stochastic Finance: An Introduction in Discrete Time*


### Quantile-Envelope Risk Measures, Separable Reduction, and Witnesses

`PaperLib.Probability.Decision.QuantileEnvelope.Envelope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/QuantileEnvelope/Envelope.lean) · 18 public theorems · 1 definitions · 683 lines

Flags: 1 formalization caveat

This module defines `ProbabilityTheory.quantileEnvelopeRisk` as the supremum $\Sigma_M(\mu) = \sup_{\sigma \in M} M_\sigma(\mu)$ over a risk envelope $M$ of quantile spectra, proves support-boundedness, $L^\infty$ $1$-Lipschitz continuity, $L^2$-coherence, countable dense envelope reduction, and supplies non-vacuity and sharpness witnesses.

**Main declarations**

- `ProbabilityTheory.quantileEnvelopeRisk`, `ProbabilityTheory.spectralRiskMeasure_le_quantileEnvelopeRisk`, `ProbabilityTheory.quantileEnvelopeRisk_ae_bounds`
- `ProbabilityTheory.quantileEnvelopeRisk_mono_ae_of_ae_bound`, `ProbabilityTheory.quantileEnvelopeRisk_mono_ae`, `ProbabilityTheory.quantileEnvelopeRisk_add_const_of_ae_bound`, `ProbabilityTheory.quantileEnvelopeRisk_add_const`, `ProbabilityTheory.quantileEnvelopeRisk_const_mul_of_nonneg`, `ProbabilityTheory.quantileEnvelopeRisk_add_le_of_ae_bound`, `ProbabilityTheory.quantileEnvelopeRisk_add_le`, `ProbabilityTheory.abs_quantileEnvelopeRisk_sub_le`, `ProbabilityTheory.isCoherentRiskMeasure_lpQuantileEnvelopeRisk`
- `ProbabilityTheory.exists_countable_subset_quantileEnvelopeRisk_eq`
- `ProbabilityTheory.exists_quantileEnvelopeRisk_witness`, `ProbabilityTheory.not_subadditive_nonmonotone_spectrum`

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Bäuerle & Rieder 2011](https://doi.org/10.1007/978-3-642-18324-9), *Markov Decision Processes with Applications to Finance*; [Delbaen 2000](https://doi.org/10.1007/bf02809088), *Coherent risk measures*; [Shapiro 2012](https://doi.org/10.1287/moor.1120.0563), *On Kusuoka Representation of Law Invariant Risk Measures*; [Cotter & Dowd 2006](https://doi.org/10.1016/j.jbankfin.2006.01.008), *Extreme spectral risk measures: An application to futures clearinghouse margin requirements*


### $L^2$-Regularity, Wasserstein Stability, and General Coherence of Spectral Risk Measures

`PaperLib.Probability.Decision.QuantileEnvelope.Spectral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/QuantileEnvelope/Spectral.lean) · 15 public theorems · 5 definitions · 720 lines

This module extends `PaperLib.Probability.Decision.SpectralRiskMeasure` with Hilbert-space separability and full $L^2$ / $L^\infty$ coherence for general measurable risk spectra:

1. **Separability of $L^2((0, 1))$**: `ProbabilityTheory.separableSpace_lp_two_Ioo` proves separability of `Lp ℝ 2 (volume.restrict (Set.Ioo (0 : ℝ) 1))` via polynomial approximation with rational coefficients.
2. **Wasserstein–quantile $L^p$ contractivity and $L^2$ stability**: `ProbabilityTheory.eLpNorm_quantile_sub_le_eLpNorm`, `ProbabilityTheory.memLp_quantile_of_memLp`, `ProbabilityTheory.memLp_quantile_of_memLp_id`, `ProbabilityTheory.integrableOn_mul_quantile_of_memLp_two`, `ProbabilityTheory.abs_spectralRiskMeasure_sub_le_of_memLp`, and `ProbabilityTheory.abs_spectralRiskMeasure_sub_spectrum_le_of_memLp`.
3. **Support bounds and $L^\infty$ stability**: `ProbabilityTheory.integrableOn_mul_quantile_of_ae_bound`, `ProbabilityTheory.spectralRiskMeasure_ae_bounds`, `ProbabilityTheory.spectralRiskMeasure_mono_ae`, and `ProbabilityTheory.abs_spectralRiskMeasure_sub_le_of_ae_abs_sub_le`.
4. **General coherence of spectral risk measures**: `ProbabilityTheory.spectralRiskMeasure_add_le_of_isRiskSpectrum`, `ProbabilityTheory.spectralRiskMeasure_add_le_of_ae_bound`, and `ProbabilityTheory.isCoherentRiskMeasure_lpSpectralRiskMeasure` prove subadditivity and coherence for every `IsRiskSpectrum σ` by dyadic step-spectrum approximation and Kusuoka summation by parts.

**Main declarations**

- `ProbabilityTheory.separableSpace_lp_two_Ioo`
- `ProbabilityTheory.eLpNorm_quantile_sub_le_eLpNorm`, `ProbabilityTheory.memLp_quantile_of_memLp`, `ProbabilityTheory.memLp_quantile_of_memLp_id`
- `ProbabilityTheory.integrableOn_mul_quantile_of_memLp_two`, `ProbabilityTheory.abs_spectralRiskMeasure_sub_le_of_memLp`, `ProbabilityTheory.abs_spectralRiskMeasure_sub_spectrum_le_of_memLp`
- `ProbabilityTheory.integrableOn_mul_quantile_of_ae_bound`, `ProbabilityTheory.spectralRiskMeasure_ae_bounds`, `ProbabilityTheory.spectralRiskMeasure_mono_ae`, `ProbabilityTheory.abs_spectralRiskMeasure_sub_le_of_ae_abs_sub_le`
- `ProbabilityTheory.spectralRiskMeasure_add_le_of_isRiskSpectrum`, `ProbabilityTheory.spectralRiskMeasure_add_le_of_ae_bound`, `ProbabilityTheory.isCoherentRiskMeasure_lpSpectralRiskMeasure`

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Bäuerle & Rieder 2011](https://doi.org/10.1007/978-3-642-18324-9), *Markov Decision Processes with Applications to Finance*; [Cotter & Dowd 2006](https://doi.org/10.1016/j.jbankfin.2006.01.008), *Extreme spectral risk measures: An application to futures clearinghouse margin requirements*; [Dowd, Cotter & Sorwar 2008](https://doi.org/10.1007/s10693-008-0035-6), *Spectral Risk Measures: Properties and Limitations*; [Shapiro 2012](https://doi.org/10.1287/moor.1120.0563), *On Kusuoka Representation of Law Invariant Risk Measures*


### Risk-Envelope Generators, Ambiguity Sets, and Induced Coherent Risk Measures

`PaperLib.Probability.Decision.RiskEnvelope.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/RiskEnvelope/Basic.lean) · 50 public theorems · 5 definitions · 748 lines

This module develops finite-state convex risk-envelope generators `g : (ι → ℝ) → EReal`, ambiguity sets `PaperLib.ProbabilityTheory.RiskEnvelope.ambiguitySet`, induced real and extended-real risk measures `PaperLib.ProbabilityTheory.RiskEnvelope.riskMeasure` and `PaperLib.ProbabilityTheory.RiskEnvelope.erealRiskMeasure`, and parametric monotone families `PaperLib.ProbabilityTheory.RiskEnvelope.IsParametricGenerator`.

**Main declarations**

- `PaperLib.ProbabilityTheory.RiskEnvelope.ambiguitySet`: ambiguity set $\{q \in \Delta_\iota \mid g(q) \le 0\}$ over `ProbabilityTheory.IsProbDist`.
- `PaperLib.ProbabilityTheory.RiskEnvelope.erealRiskMeasure`, `PaperLib.ProbabilityTheory.RiskEnvelope.riskMeasure`: extended-real and real worst-case expectation functionals over `ambiguitySet g`.
- `PaperLib.ProbabilityTheory.RiskEnvelope.IsGenerator`: risk-envelope generator predicate requiring `TauCeti.IsProper g`, convex real epigraph, lower semicontinuity, and a simplex Slater point.
- `PaperLib.ProbabilityTheory.RiskEnvelope.IsParametricGenerator`: parametric family on $(0, 1)$ of generators satisfying strict monotonicity on `IsProbDist`, forcing finiteness on the simplex.
- `PaperLib.ProbabilityTheory.RiskEnvelope.convex_ambiguitySet`, `PaperLib.ProbabilityTheory.RiskEnvelope.isClosed_ambiguitySet`, `PaperLib.ProbabilityTheory.RiskEnvelope.isCompact_ambiguitySet`, `PaperLib.ProbabilityTheory.RiskEnvelope.nonempty_ambiguitySet`: convexity, closedness, compactness, and nonemptiness of the ambiguity set.
- `PaperLib.ProbabilityTheory.RiskEnvelope.exists_mem_ambiguitySet_isGreatest`, `PaperLib.ProbabilityTheory.RiskEnvelope.coe_riskMeasure_eq_erealRiskMeasure`, `PaperLib.ProbabilityTheory.RiskEnvelope.isCoherentRiskMeasure_of_nonempty_compact_probDist`, `PaperLib.ProbabilityTheory.RiskEnvelope.isCoherentRiskMeasure_riskMeasure`: worst-case attainment, real/extended-real bridge, and coherence (`ProbabilityTheory.IsCoherentRiskMeasure 1`).
- `PaperLib.ProbabilityTheory.RiskEnvelope.ambiguitySet_mono`, `PaperLib.ProbabilityTheory.RiskEnvelope.riskMeasure_mono_param`, `PaperLib.ProbabilityTheory.RiskEnvelope.erealRiskMeasure_mono_param`: monotonicity in the risk parameter $\delta \in (0, 1)$.
- `PaperLib.ProbabilityTheory.RiskEnvelope.riskMeasure_eq_sum_of_ambiguitySet_eq_singleton`, `PaperLib.ProbabilityTheory.RiskEnvelope.riskMeasure_eq_sup'_of_ambiguitySet_eq_isProbDist`, `PaperLib.ProbabilityTheory.RiskEnvelope.riskMeasure_le_iff_of_ambiguitySet_eq_isProbDist`: risk-neutral and worst-case specializations.
- `PaperLib.ProbabilityTheory.RiskEnvelope.exists_pos_mem_ambiguitySet`, `PaperLib.ProbabilityTheory.RiskEnvelope.erealRiskMeasure_eq_top_iff`, `PaperLib.ProbabilityTheory.RiskEnvelope.erealRiskMeasure_eq_coe_riskMeasure_of_ne_top`: strictly positive ambiguity member when $\Delta_\iota \subseteq \mathrm{dom}\, g$ and exact finiteness characterization for nonnegative extended-real loss vectors.
- `PaperLib.ProbabilityTheory.RiskEnvelope.exists_isGenerator_fin2`, `PaperLib.ProbabilityTheory.RiskEnvelope.exists_not_isGenerator_fin2`, `PaperLib.ProbabilityTheory.RiskEnvelope.exists_isParametricGenerator_fin2`, `PaperLib.ProbabilityTheory.RiskEnvelope.exists_not_isParametricGenerator_fin2`: `Fin 2` witnesses.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for envelope risk measures, ambiguity sets, and coherent risk axioms. (50 declarations; Delbaen 2000; Ruszczyński & Shapiro 2006; Rockafellar, Uryasev & Zabarankin 2006)

**Sources**: [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Delbaen 2000](https://doi.org/10.1007/bf02809088), *Coherent risk measures*; [Ruszczyński & Shapiro 2006](https://doi.org/10.1287/moor.1050.0186), *Optimization of Convex Risk Functions*; [Rockafellar, Uryasev & Zabarankin 2006](https://doi.org/10.1007/s10107-006-0721-9), *Optimality conditions in portfolio analysis with general deviation measures*


### Fenchel–Perspective Duality and Exact Dual Attainment for Coherent Risk Measures

`PaperLib.Probability.Decision.RiskEnvelope.Duality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/RiskEnvelope/Duality.lean) · 35 public theorems · 4 definitions · 1,481 lines

This module develops Fenchel–perspective strong duality and exact dual attainment for finite-state convex risk-envelope generators `g : (ι → ℝ) → EReal`. Pairing `ι → ℝ` with itself via the canonical Euclidean dot product `PaperLib.ProbabilityTheory.RiskEnvelope.dotPairing`, it establishes the Fenchel–Moreau biconjugacy `(g⋆)⋆ = g` for generators, identifies the recession function of `g⋆` with the support function of `dom(g)`, defines the closed perspective extension `PaperLib.ProbabilityTheory.RiskEnvelope.closedPerspective`, proves weak duality and 2D Hahn–Banach Lagrange multiplier separation, derives unconditional strong duality, and proves exact dual attainment under either ambient neighborhood boundedness or simplex-supported domains.

**Main declarations**

- All declarations below reside in `namespace PaperLib.ProbabilityTheory.RiskEnvelope`.
- `PaperLib.ProbabilityTheory.RiskEnvelope.dotPairing`, `PaperLib.ProbabilityTheory.RiskEnvelope.toStrongDualDot`, `PaperLib.ProbabilityTheory.RiskEnvelope.fromStrongDualDot`: canonical Euclidean bilinear pairing on `ι → ℝ` and mutual-inverse identification with `StrongDual ℝ (ι → ℝ)`.
- `PaperLib.ProbabilityTheory.RiskEnvelope.fenchelConjugate_dotPairing_eq_topDualPairing`, `PaperLib.ProbabilityTheory.RiskEnvelope.fenchelConjugate_topDualPairing_eq_dotPairing`, `PaperLib.ProbabilityTheory.RiskEnvelope.fenchelConjugate_coe_mul_eq`: conjugate bridges to `topDualPairing` and positive scalar scaling of extended-real conjugates.
- `PaperLib.ProbabilityTheory.RiskEnvelope.IsGenerator.isProper_fenchelConjugate`, `PaperLib.ProbabilityTheory.RiskEnvelope.convex_epigraph_fenchelConjugate_dotPairing`, `PaperLib.ProbabilityTheory.RiskEnvelope.lowerSemicontinuous_fenchelConjugate_dotPairing`, `PaperLib.ProbabilityTheory.RiskEnvelope.IsGenerator.fenchelConjugate_fenchelConjugate`: Fenchel–Moreau regularity and biconjugacy for risk-envelope generators.
- `PaperLib.ProbabilityTheory.RiskEnvelope.closedPerspective`, `PaperLib.ProbabilityTheory.RiskEnvelope.closedPerspective_zero_zero`, `PaperLib.ProbabilityTheory.RiskEnvelope.recessionFun_fenchelConjugate_eq_sSup`, `PaperLib.ProbabilityTheory.RiskEnvelope.convex_epigraph_closedPerspective`: closed perspective extension, support-function recession formula, and joint epigraph convexity.
- `PaperLib.ProbabilityTheory.RiskEnvelope.coe_riskMeasure_le_closedPerspective_sub`, `PaperLib.ProbabilityTheory.RiskEnvelope.coe_riskMeasure_le_mul_fenchelConjugate_sub`, `PaperLib.ProbabilityTheory.RiskEnvelope.exists_nonneg_riskMeasure_eq_sSup_sub_mul`, `PaperLib.ProbabilityTheory.RiskEnvelope.coe_riskMeasure_eq_iInf_pos_sSup_sub_mul`: weak duality, nonnegative Slater multiplier separation, and positive-multiplier inf-sup duality.
- `PaperLib.ProbabilityTheory.RiskEnvelope.coe_riskMeasure_eq_sInf_posPerspective`, `PaperLib.ProbabilityTheory.RiskEnvelope.coe_riskMeasure_eq_sInf_closedPerspective`, `PaperLib.ProbabilityTheory.RiskEnvelope.exists_closedPerspective_attainment_of_eventually_le`, and `RiskEnvelope.exists_closedPerspective_attainment_of_dom_subset_isProbDist`: strong Fenchel–perspective duality and exact dual attainment under ambient neighborhood boundedness or simplex-supported effective domain.
- `PaperLib.ProbabilityTheory.RiskEnvelope.exists_closedPerspective_attainment_fin2_pos`, `PaperLib.ProbabilityTheory.RiskEnvelope.exists_closedPerspective_attainment_fin2_zero`, and `RiskEnvelope.exists_closedPerspective_attainment_dom_subset_isProbDist_fin2`: `Fin 2` witnesses for positive-`λ`, `λ = 0` boundary, and simplex-supported attainment.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for conjugate duality, closed perspective functions, and dual risk representations. (35 declarations; Ruszczyński & Shapiro 2006; Riedel 2004; Philpott, de Matos & Finardi 2013)

**Sources**: [Hiriart-Urruty & Lemaréchal 2001](https://doi.org/10.1007/978-3-642-56468-0), *Fundamentals of Convex Analysis*; [Simon 2011](https://doi.org/10.1017/cbo9780511910135), *Convexity*; [Ruszczyński & Shapiro 2006](https://doi.org/10.1287/moor.1050.0186), *Optimization of Convex Risk Functions*; [Riedel 2004](https://doi.org/10.1016/j.spa.2004.03.004), *Dynamic coherent risk measures*; [Philpott, de Matos & Finardi 2013](https://doi.org/10.1287/opre.2013.1175), *On Solving Multistage Stochastic Programs with Coherent Risk Measures*


### Canonical Risk-Envelope Generators: CVaR, EVaR, and Total Variation

`PaperLib.Probability.Decision.RiskEnvelope.Examples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/RiskEnvelope/Examples.lean) · 76 public theorems · 5 definitions · 1,483 lines

Flags: 3 formalization caveats

This module develops the three canonical risk-envelope generator families in distributionally robust optimization on a finite state space $\iota$: Conditional Value-at-Risk (`PaperLib.ProbabilityTheory.RiskEnvelope.cvarGenerator`, `PaperLib.ProbabilityTheory.RiskEnvelope.cvarNormGenerator`), Entropic Value-at-Risk (`PaperLib.ProbabilityTheory.RiskEnvelope.evarGenerator`, `PaperLib.ProbabilityTheory.RiskEnvelope.klTerm`), and normalized total-variation ambiguity balls (`PaperLib.ProbabilityTheory.RiskEnvelope.tvGenerator`). For each family we prove the generator axioms, strict parametric monotonicity on $(0, 1)$, ambiguity-set characterizations, exact Legendre–Fenchel conjugates (`TauCeti.fenchelConjugate`), bridges to `ProbabilityTheory.finCVaR` and `ProbabilityTheory.tvRisk`, and dual variational formulas (including Ahmadi–Javid EVaR perspective attainment and infimum duality).

**Main declarations**

- `PaperLib.ProbabilityTheory.RiskEnvelope.cvarGenerator`, `cvarNormGenerator`: CVaR generators and norm-symmetric variant, with `isGenerator_cvarGenerator`, `isParametricGenerator_cvarGenerator`, `ambiguitySet_cvarGenerator`, `fenchelConjugate_cvarGenerator`, `riskMeasure_cvarGenerator_eq_finCVaR`, `riskMeasure_cvarGenerator_eq_sInf_rockafellarUryasev`, `isGenerator_cvarNormGenerator`, `isParametricGenerator_cvarNormGenerator`, `ambiguitySet_cvarNormGenerator_eq`, `fenchelConjugate_cvarNormGenerator`, and `riskMeasure_cvarNormGenerator_eq_finCVaR`.
- `PaperLib.ProbabilityTheory.RiskEnvelope.klTerm`, `evarGenerator`: relative-entropy kernel and simplex-supported EVaR generator, with `isGenerator_evarGenerator`, `isParametricGenerator_evarGenerator`, `ambiguitySet_evarGenerator`, `fenchelConjugate_evarGenerator`, `recessionFun_fenchelConjugate_evarGenerator`, `exists_closedPerspective_attainment_evarGenerator`, and `coe_riskMeasure_evarGenerator_eq_iInf_pos`.
- `PaperLib.ProbabilityTheory.RiskEnvelope.tvGenerator`: total-variation generator, with `isGenerator_tvGenerator`, `isParametricGenerator_tvGenerator`, `ambiguitySet_tvGenerator_eq_tvAmbiguitySet`, `riskMeasure_tvGenerator_eq_tvRisk`, `riskMeasure_tvGenerator_eq_cvar_decomp`, `fenchelConjugate_tvGenerator`, `recessionFun_fenchelConjugate_tvGenerator`, and `riskMeasure_tvGenerator_eq_sInf_dual`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for CVaR, CVaR-norm, entropic VaR, and total-variation risk envelope examples. (76 declarations; Ahmadi-Javid 2011; Ahmadi-Javid & Pichler 2017; Andersson, Mausser, Rosen & Uryasev 2001; Zhu & Fukushima 2009)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Ahmadi-Javid 2011](https://doi.org/10.1007/s10957-011-9968-2), *Entropic Value-at-Risk: A New Coherent Risk Measure*; [Ahmadi-Javid & Pichler 2017](https://doi.org/10.1007/s11579-017-0197-9), *An analytical study of norms and Banach spaces induced by the entropic value-at-risk*; [Andersson, Mausser, Rosen & Uryasev 2001](https://doi.org/10.1007/pl00011399), *Credit risk optimization with Conditional Value-at-Risk criterion*; [Zhu & Fukushima 2009](https://doi.org/10.1287/opre.1080.0684), *Worst-Case Conditional Value-at-Risk with Application to Robust Portfolio Management*; [Laeven & Stadje 2012](https://doi.org/10.1287/moor.1120.0559), *Entropy Coherent and Entropy Convex Measures of Risk*


### Monetary, Convex, and Coherent Risk Measures, Expected Shortfall, and Entropic Duality

`PaperLib.Probability.Decision.RiskMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/RiskMeasure.lean) · 101 public theorems · 11 definitions · 1,069 lines

This module develops monetary, convex, and coherent risk measures in the Artzner–Delbaen–Eber–Heath and Föllmer–Schied loss convention, connects quantile tail risks to stop-loss call-option prices via Rockafellar and Uryasev's variational formula, proves coherence of Expected Shortfall ($\mathrm{CVaR}$) without atomless assumptions, and establishes the convexity, non-coherence, and Donsker–Varadhan relative-entropy duality of entropic risk.

**Main declarations**

- `ProbabilityTheory.IsMonetaryRiskMeasure`, `ProbabilityTheory.IsConvexRiskMeasure`, `ProbabilityTheory.IsCoherentRiskMeasure`: monetary, convex, and coherent risk predicates.
- `ProbabilityTheory.valueAtRisk`, `ProbabilityTheory.expectedShortfall`, `ProbabilityTheory.rockafellarUryasevObj`, `ProbabilityTheory.rvValueAtRisk`, `ProbabilityTheory.rvExpectedShortfall`, `ProbabilityTheory.entropicRisk`: quantile tail risks, Rockafellar–Uryasev excess-loss objective, and entropic risk.
- `ProbabilityTheory.l1ExpectedShortfall`, `ProbabilityTheory.bcfEntropicRisk`: bundled risk functionals on `Lp ℝ 1 P` and `Ω →ᵇ ℝ`.
- `ProbabilityTheory.expectedShortfall_le_rockafellarUryasevObj`, `ProbabilityTheory.rockafellarUryasevObj_valueAtRisk`, `ProbabilityTheory.isCoherentRiskMeasure_l1ExpectedShortfall`, `ProbabilityTheory.entropicRisk_convex_le`, `ProbabilityTheory.entropicRisk_duality_le`, `ProbabilityTheory.entropicRisk_duality_tilted_eq`: Rockafellar–Uryasev formula, Expected Shortfall coherence, and Donsker–Varadhan Gibbs duality.

**Sources**: [Uryasev 2002](https://doi.org/10.1109/cifer.2000.844598), *Conditional value-at-risk: optimization algorithms and applications*; [Rockafellar & Uryasev 2013](https://doi.org/10.1016/j.sorms.2013.03.001), *The fundamental risk quadrangle in risk management, optimization and statistical estimation*; [Föllmer & Penner 2006](https://doi.org/10.1524/stnd.2006.24.1.61), *Convex risk measures and the dynamics of their penalty functions*; [Delbaen 2000](https://doi.org/10.1007/bf02809088), *Coherent risk measures*; [Ahmadi-Javid 2011](https://doi.org/10.1007/s10957-011-9968-2), *Entropic Value-at-Risk: A New Coherent Risk Measure*; [Acerbi, Nordio & Sirtori 2001](https://doi.org/10.48550/arxiv.cond-mat/0102304), *Expected Shortfall as a Tool for Financial Risk Management*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### The Fundamental Risk Quadrangle and Expectation-Shift Bijections

`PaperLib.Probability.Decision.RiskQuadrangle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/RiskQuadrangle.lean) · 62 public theorems · 12 definitions · 818 lines

Formalizes the Rockafellar–Uryasev–Zabarankin fundamental risk quadrangle functionals on `MeasureTheory.Lp ℝ 2 P` over a probability space `(Ω, P)` under standard Lean axioms, together with infimal projection operators and the horizontal expectation-shift bijections between risk and deviation and between regret and error.

**Main declarations**

- `ProbabilityTheory.l2Expectation`, `ProbabilityTheory.IsRegularRiskMeasure`, `ProbabilityTheory.IsRegularDeviationMeasure`, `ProbabilityTheory.IsRegularRegretMeasure`, `ProbabilityTheory.IsRegularErrorMeasure`, `ProbabilityTheory.IsPosHomogeneousLp`, `ProbabilityTheory.IsMonotoneLp`: expectation and regular quadrangle functionals on `Lp ℝ 2 P`.
- `ProbabilityTheory.quadrangleRiskOfRegret`, `ProbabilityTheory.quadrangleDeviationOfError`, `ProbabilityTheory.quadrangleStatistic`, `ProbabilityTheory.quadrangleRegretStatistic`, `ProbabilityTheory.IsRegularRiskQuadrangle`: infimal projections, statistic correspondences, and the complete quadrangle relationship bundle.
- `ProbabilityTheory.isRegularDeviationMeasure_sub_l2Expectation_iff`, `ProbabilityTheory.isRegularRiskMeasure_add_l2Expectation_iff`, `ProbabilityTheory.isRegularErrorMeasure_sub_l2Expectation_iff`, `ProbabilityTheory.isRegularRegretMeasure_add_l2Expectation_iff`, `ProbabilityTheory.IsRegularRiskMeasure.monotone_iff_deviation_le_essSup_sub`, `ProbabilityTheory.IsRegularRegretMeasure.monotone_iff_error_le_abs_l2Expectation`: Parts (a) and (b) of the Rockafellar–Uryasev Quadrangle Theorem.

**Sources**: [Rockafellar & Uryasev 2013](https://doi.org/10.1016/j.sorms.2013.03.001), *The fundamental risk quadrangle in risk management, optimization and statistical estimation*; [Shapiro 2012](https://doi.org/10.1287/moor.1120.0563), *On Kusuoka Representation of Law Invariant Risk Measures*; [Kaina & Rüschendorf 2008](https://doi.org/10.1007/s00186-008-0248-3), *On convex risk measures on L_p-spaces*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Rockafellar–Uryasev Minimizer Interval, CVaR Stability, and Empirical Sampling Estimators

`PaperLib.Probability.Decision.RiskStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/RiskStability.lean) · 19 public theorems · 2 definitions · 1,091 lines

This module develops quantitative stability, exact tail-integral, and finite-sample estimation results for Value-at-Risk ($\mathrm{VaR}_\beta$) and Conditional Value-at-Risk ($\mathrm{CVaR}_\beta$ / Expected Shortfall):

1. **Rockafellar–Uryasev minimizer interval and continuous-CDF tail integral**: identifies `Measure.upperQuantile μ β = sSup {t | cdf μ t ≤ β}` (`PaperLib.ProbabilityTheory.upperQuantile_eq_sSup_cdf_le`), characterizes the complete set of global minimizers of `rockafellarUryasevObj μ β` as the closed quantile interval `[μ.quantile β, μ.upperQuantile β]` (`PaperLib.ProbabilityTheory.isMinOn_rockafellarUryasevObj_iff`), proves the continuous-CDF tail-expectation formula `(1 - β)⁻¹ * ∫ x in Ici (μ.quantile β), x ∂μ` (`PaperLib.ProbabilityTheory.expectedShortfall_eq_tail_integral_of_continuousAt_cdf`), and gives a discrete counterexample showing the continuity hypothesis cannot be omitted.
2. **$L^1$ / $L^2$ CVaR Lipschitz stability and $\mathrm{VaR}$ weak convergence**: proves `|rvExpectedShortfall P β X - rvExpectedShortfall P β Y| ≤ (1 - β)⁻¹ * ∫ |X - Y| ∂P` (`PaperLib.ProbabilityTheory.abs_rvExpectedShortfall_sub_le`) and its `L²` Cauchy–Schwarz corollary, deduces CVaR convergence from `L²` convergence (`PaperLib.ProbabilityTheory.tendsto_rvExpectedShortfall_of_tendsto_Lp`), and proves `VaR` convergence from `TendstoInDistribution` at unique-quantile levels (`PaperLib.ProbabilityTheory.tendsto_rvValueAtRisk_of_tendstoInDistribution`).
3. **Order-statistic sampling algorithm, tail-mean vs excess-loss estimators, and downward bias**: defines the threshold index `PaperLib.ProbabilityTheory.algThresholdIdx` for sorted samples, proves it matches `finVaR`, identifies the exact discrepancy between the two CVaR estimators (with strict separation witness), proves the finite-sample downward bias `∫ ω, finCVaR (fun _ ↦ (L + 1 : ℝ)⁻¹) β (fun l ↦ X l ω) ∂P ≤ rvExpectedShortfall P β (X 0)`, and exhibits strict downward bias for two i.i.d. `Uniform(0, 1)` samples at `β = 1 / 2`.

**Main definitions**

- `PaperLib.ProbabilityTheory.algThresholdIdx`: order-statistic threshold index `k_β` for a finite probability vector at confidence level `β ∈ (0, 1)`.
- `PaperLib.ProbabilityTheory.cvarTailMeanEst`: tail-mean CVaR estimator on a finite weighted space.

**Main results**

- `PaperLib.ProbabilityTheory.upperQuantile_eq_sSup_cdf_le`, `PaperLib.ProbabilityTheory.isMinOn_rockafellarUryasevObj_iff`, `PaperLib.ProbabilityTheory.cdf_quantile_eq_of_continuousAt`, `PaperLib.ProbabilityTheory.expectedShortfall_eq_tail_integral_of_continuousAt_cdf`, `PaperLib.ProbabilityTheory.rvExpectedShortfall_eq_tail_integral_of_continuousAt_cdf`, `PaperLib.ProbabilityTheory.exists_expectedShortfall_ne_tail_integral`.
- `PaperLib.ProbabilityTheory.abs_rvExpectedShortfall_sub_le`, `PaperLib.ProbabilityTheory.abs_rvExpectedShortfall_sub_le_norm_Lp`, `PaperLib.ProbabilityTheory.tendsto_rvExpectedShortfall_of_tendsto_Lp`, `PaperLib.ProbabilityTheory.tendsto_rvValueAtRisk_of_tendstoInDistribution`.
- `PaperLib.ProbabilityTheory.algThresholdIdx_def`, `PaperLib.ProbabilityTheory.algThresholdIdx_spec`, `PaperLib.ProbabilityTheory.algThresholdIdx_unique`, `PaperLib.ProbabilityTheory.algVaR_eq_finVaR`, `PaperLib.ProbabilityTheory.cvarTailMeanEst_def`, `PaperLib.ProbabilityTheory.cvarTailMeanEst_sub_finCVaR`, `PaperLib.ProbabilityTheory.exists_cvarTailMeanEst_ne_finCVaR`, `PaperLib.ProbabilityTheory.integral_empiricalCVaR_le_rvExpectedShortfall`, `PaperLib.ProbabilityTheory.uniform_fin2_empiricalVaR_empiricalCVaR_lt`.

**Literature-linked results**

- *theorem, exact match* — Proves the Rockafellar-Uryasev minimizer interval characterization for CVaR, tail-integral identities, L^p Lipschitz stability, and convergence in distribution. (19 declarations; Uryasev 2002; Andersson, Mausser, Rosen & Uryasev 2001)

**Sources**: [Shapiro, Dentcheva & Ruszczyński 2014](https://doi.org/10.1137/1.9781611973433), *Lectures on Stochastic Programming: Modeling and Theory, Second Edition*; [Sullivan 2015](https://doi.org/10.1007/978-3-319-23395-6), *Introduction to Uncertainty Quantification*; [Xiu 2010](https://doi.org/10.1515/9781400835348), *Numerical Methods for Stochastic Computations*; [Uryasev 2002](https://doi.org/10.1109/cifer.2000.844598), *Conditional value-at-risk: optimization algorithms and applications*; [Andersson, Mausser, Rosen & Uryasev 2001](https://doi.org/10.1007/pl00011399), *Credit risk optimization with Conditional Value-at-Risk criterion*


### Finite-State Robust MDPs: Policies, Kernels, Marginals, Extensions, and Uncertainty Sets

`PaperLib.Probability.Decision.RobustMDP.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/RobustMDP/Basic.lean) · 147 public theorems · 25 definitions · 1,003 lines

Canonical foundations for finite-state discounted robust MDPs (`π : S → A → ℝ`, `P : S → A → S → ℝ`, `r : S → A → S → ℝ`, `Ps : Set (S → A → S → ℝ)`):

1. Simplex and kernel sets (`probDistSet`, `IsMDPKernelSet`, `mdpKernelSet`).
2. Stationary policies (`IsStationaryPolicy`, `stationaryPolicySet`, `detStationaryPolicy`, `uniformStationaryPolicy`, `IsStochasticMatrix` bridge, `PMF` conversions, `Fin 2` witnesses).
3. Marginals, extensions, state-action rewards, `sArgMin` (`saMarginal`, `sMarginal`, `saRectExt`, `sRectExt`, `IsSARectangular`, `IsSRectangular`, `IsStateActionReward`, `stateActionReward`, `sArgMin` with convexity/compactness/closedness/kernel preservation).
4. Structured uncertainty set classes (`rRectangularSet`, `IsRRectangular`, `genRectSet`, `IsGeneralizedRectangular`, `sPlusRRectSet`, `IsSPlusRRectangular`, `IsGeneralizedRRectangular`) with kernel validity, compactness, inclusions, and `Fin 2` witnesses.

**Main declarations**

- `ProbabilityTheory.probDistSet`, `ProbabilityTheory.IsMDPKernelSet`, `ProbabilityTheory.mdpKernelSet`, `ProbabilityTheory.IsStationaryPolicy`, `ProbabilityTheory.stationaryPolicySet`, `ProbabilityTheory.detStationaryPolicy`, `ProbabilityTheory.uniformStationaryPolicy`, `ProbabilityTheory.IsStationaryPolicy.toPMF`, `ProbabilityTheory.pmfToStationaryPolicy`, `ProbabilityTheory.saMarginal`, `ProbabilityTheory.sMarginal`, `ProbabilityTheory.saRectExt`, `ProbabilityTheory.sRectExt`, `ProbabilityTheory.IsSARectangular`, `ProbabilityTheory.IsSRectangular`, `ProbabilityTheory.IsStateActionReward`, `ProbabilityTheory.stateActionReward`, `ProbabilityTheory.sArgMin`, `ProbabilityTheory.rRectangularSet`, `ProbabilityTheory.IsRRectangular`, `ProbabilityTheory.genRectSet`, `ProbabilityTheory.IsGeneralizedRectangular`, `ProbabilityTheory.sPlusRRectSet`, `ProbabilityTheory.IsSPlusRRectangular`, `ProbabilityTheory.IsGeneralizedRRectangular`.

**Sources**: [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*; [Iyengar 2005](https://doi.org/10.1287/moor.1040.0129), *Robust Dynamic Programming*; [Wiesemann, Kuhn & Rustem 2012](https://doi.org/10.1287/moor.1120.0566), *Robust Markov Decision Processes*; [Goyal & Grand-Clément 2022](https://doi.org/10.1287/moor.2022.1259), *Robust Markov Decision Processes: Beyond Rectangularity*


### Finite-State Robust MDPs: Bellman Operators, Contractions, and Stationary Optimality

`PaperLib.Probability.Decision.RobustMDP.Bellman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/RobustMDP/Bellman.lean) · 136 public theorems · 14 definitions · 1,487 lines

Flags: 10 formalization caveats

Bellman operators, Banach contractions, Neumann resolvent/series formulas, kernel continuity, rectangular extension evaluation, and stationary/deterministic max--min optimality for finite-state discounted robust MDPs.

**Main declarations**

- Operators: `ProbabilityTheory.rmdpNominalBellmanOp`, `ProbabilityTheory.rmdpNominalOptBellmanOp`, `ProbabilityTheory.rmdpSBellmanOp`, `ProbabilityTheory.rmdpSABellmanOp`, `ProbabilityTheory.rmdpSOptBellmanOp`, `ProbabilityTheory.rmdpSAOptBellmanOp`.
- Guarded values: `ProbabilityTheory.rmdpNominalValue`, `ProbabilityTheory.rmdpNominalOptValue`, `ProbabilityTheory.rmdpSValue`, `ProbabilityTheory.rmdpSAValue`, `ProbabilityTheory.rmdpSOptValue`, `ProbabilityTheory.rmdpSAOptValue`.
- Matrix/continuity: `ProbabilityTheory.rmdpPolicyMatrix`, `ProbabilityTheory.rmdpPolicyReward`, `ProbabilityTheory.rmdpNominalValue_eq_inv_mulVec`, `ProbabilityTheory.rmdpNominalValue_eq_tsum`, `ProbabilityTheory.continuousOn_rmdpNominalValue`.
- Ordering/optimality: `ProbabilityTheory.rmdpSAValue_le_rmdpSValue`, `ProbabilityTheory.rmdpSValue_le_rmdpNominalValue`, `ProbabilityTheory.sum_mul_rmdpSValue_eq_sInf_sRectExt`, `ProbabilityTheory.sum_mul_rmdpSAValue_eq_sInf_saRectExt`, `ProbabilityTheory.exists_stationary_rmdpSValue_eq_rmdpSOptValue`, `ProbabilityTheory.exists_det_rmdpSAValue_eq_rmdpSAOptValue`, `ProbabilityTheory.sSup_sInf_eq_sum_mul_rmdpSOptValue`, `ProbabilityTheory.sSup_sInf_eq_sum_mul_rmdpSAOptValue`.

**Sources**: [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*; [Iyengar 2005](https://doi.org/10.1287/moor.1040.0129), *Robust Dynamic Programming*; [Wiesemann, Kuhn & Rustem 2012](https://doi.org/10.1287/moor.1120.0566), *Robust Markov Decision Processes*; [Lim, Xu & Mannor 2016](https://doi.org/10.1287/moor.2016.0779), *Reinforcement Learning in Robust Markov Decision Processes*


### Finite-State Robust MDPs: DP-Compatibility, SSP, and Exposed-Point Rectangularity

`PaperLib.Probability.Decision.RobustMDP.Compatibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/RobustMDP/Compatibility.lean) · 61 public theorems · 11 definitions · 1,270 lines

Dynamic programming compatibility, simultaneous solvability properties (SSP), value-feasibility equivalences, exposed-point characterization of compact convex rectangularity, and sharpness counterexamples for finite-state discounted robust Markov decision processes.

**Main declarations**

- Compatibility and SSP predicates: `ProbabilityTheory.IsStronglySDPCompatible`, `ProbabilityTheory.IsStronglySADPCompatible`, `ProbabilityTheory.IsWeaklySDPCompatible`, `ProbabilityTheory.IsWeaklySADPCompatible`, `ProbabilityTheory.HasStrongSSSP`, `ProbabilityTheory.HasStrongSASSP`, `ProbabilityTheory.HasWeakSSSP`, `ProbabilityTheory.HasWeakSASSP`, state-action reward equivalences (`ProbabilityTheory.isWeaklySDPCompatible_iff_forall_isStateActionReward`, `ProbabilityTheory.isWeaklySADPCompatible_iff_forall_isStateActionReward`), and downward implications (`ProbabilityTheory.HasStrongSASSP.hasStrongSSSP`, `ProbabilityTheory.HasStrongSASSP.hasWeakSASSP`, `ProbabilityTheory.HasStrongSSSP.hasWeakSSSP`, `ProbabilityTheory.HasWeakSASSP.hasWeakSSSP`, `ProbabilityTheory.IsStronglySDPCompatible.isWeaklySDPCompatible`, `ProbabilityTheory.IsStronglySADPCompatible.isWeaklySADPCompatible`, `ProbabilityTheory.IsStronglySADPCompatible.isStronglySDPCompatible`, `ProbabilityTheory.IsWeaklySADPCompatible.isWeaklySDPCompatible`, `ProbabilityTheory.rmdpSAValue_eq_rmdpSValue_of_isStronglySADPCompatible`, `ProbabilityTheory.rmdpSAValue_eq_rmdpSValue_of_isWeaklySADPCompatible`).
- Equivalence of compatibility, value feasibility, and SSP: `ProbabilityTheory.HasStrongSSSP.isStronglySDPCompatible`, `ProbabilityTheory.HasStrongSASSP.isStronglySADPCompatible`, `ProbabilityTheory.HasWeakSSSP.isWeaklySDPCompatible`, `ProbabilityTheory.HasWeakSASSP.isWeaklySADPCompatible`, `ProbabilityTheory.tfae_isStronglySDPCompatible`, `ProbabilityTheory.tfae_isStronglySADPCompatible`, `ProbabilityTheory.tfae_isWeaklySDPCompatible`, `ProbabilityTheory.tfae_isWeaklySADPCompatible`.
- Exposed-point characterization of rectangularity: `ProbabilityTheory.IsSRectangular.hasStrongSSSP`, `ProbabilityTheory.IsSARectangular.hasStrongSASSP`, `ProbabilityTheory.hasStrongSSSP_iff_isSRectangular`, `ProbabilityTheory.hasStrongSASSP_iff_isSARectangular`, `ProbabilityTheory.isStronglySDPCompatible_iff_isSRectangular`, `ProbabilityTheory.isStronglySADPCompatible_iff_isSARectangular`.
- Sharpness and `Fin 2` witnesses: positive and negative `Fin 2` witnesses for all eight predicates, `ProbabilityTheory.exists_hasStrongSASSP_not_isSRectangular_fin_two`, `ProbabilityTheory.not_hasStrongSSSP_empty`, and `ProbabilityTheory.not_hasStrongSASSP_empty`.

**Sources**: [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Wiesemann, Kuhn & Rustem 2012](https://doi.org/10.1287/moor.1120.0566), *Robust Markov Decision Processes*; [Goyal & Grand-Clément 2022](https://doi.org/10.1287/moor.2022.1259), *Robust Markov Decision Processes: Beyond Rectangularity*; [Xu & Mannor 2012](https://doi.org/10.1287/moor.1120.0540), *Distributionally Robust Markov Decision Processes*


### Finite-State Robust MDPs: Minimax Strong Duality, Generalized Rectangularity, and VI Bounds

`PaperLib.Probability.Decision.RobustMDP.Duality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/RobustMDP/Duality.lean) · 46 public theorems · 1 definitions · 1,452 lines

Minimax strong duality, stationary and deterministic policy optimality across history-dependent policies and adversaries, generalized rectangular weak-SSP and compact inclusion hierarchies, operator-feasibility characterizations of simultaneous solvability, a posteriori value-iteration error bounds, and non-degenerate `Fin 3` separation and sharpness witnesses for finite-state discounted robust Markov decision processes.

**Main declarations**

- Collapse & strong duality: `ProbabilityTheory.sSup_histPolicySet_sInf_eq_of_minimax_eq`, `ProbabilityTheory.sSup_histPolicySet_sInf_eq_of_strong_duality`, `ProbabilityTheory.sInf_sSup_stationary_eq_sum_mul_rmdpSOptValue_of_isWeaklySDPCompatible`, `ProbabilityTheory.sInf_sSup_stationary_eq_sum_mul_rmdpSOptValue_of_isStronglySDPCompatible`, `ProbabilityTheory.sSup_histPolicySet_sInf_eq_sum_mul_rmdpSOptValue_of_isWeaklySDPCompatible`, `ProbabilityTheory.sSup_histPolicySet_sInf_eq_sum_mul_rmdpSOptValue_of_isStronglySDPCompatible`, `ProbabilityTheory.exists_stationaryPolicy_optimal_of_isWeaklySDPCompatible`, `ProbabilityTheory.exists_detStationaryPolicy_optimal_of_isWeaklySADPCompatible`.
- Generalized rectangularity & inclusions: `ProbabilityTheory.IsGeneralizedRectangular.hasWeakSSSP`, `ProbabilityTheory.IsGeneralizedRRectangular.hasWeakSASSP`, `ProbabilityTheory.IsRRectangular.isGeneralizedRRectangular`, `ProbabilityTheory.IsSARectangular.isRRectangular`, `ProbabilityTheory.IsSRectangular.isGeneralizedRectangular`, `ProbabilityTheory.IsSPlusRRectangular.isGeneralizedRectangular`.
- Operator feasibility, VI bounds & `Fin 3` witnesses: `ProbabilityTheory.hasStrongSSSP_iff_forall_rmdpSBellmanOp_mem_range`, `ProbabilityTheory.hasStrongSASSP_iff_forall_rmdpSABellmanOp_mem_range`, `ProbabilityTheory.hasWeakSSSP_iff_forall_rmdpSBellmanOp_mem_range`, `ProbabilityTheory.hasWeakSASSP_iff_forall_rmdpSABellmanOp_mem_range`, `ContractingWith.dist_iterate_succ_fixedPoint_le`, `ProbabilityTheory.exists_isSPlusRRectangular_not_isSRectangular_not_isRRectangular_fin_three`, `ProbabilityTheory.exists_isGeneralizedRectangular_not_isSPlusRRectangular_fin_three`, `ProbabilityTheory.exists_strong_duality_gap_without_hasWeakSSSP_fin_three`.

**Sources**: [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*; [Iyengar 2005](https://doi.org/10.1287/moor.1040.0129), *Robust Dynamic Programming*; [Wiesemann, Kuhn & Rustem 2012](https://doi.org/10.1287/moor.1120.0566), *Robust Markov Decision Processes*; [Goyal & Grand-Clément 2022](https://doi.org/10.1287/moor.2022.1259), *Robust Markov Decision Processes: Beyond Rectangularity*


### Finite-State Robust MDPs: History-Dependent Policies and Transition Adversaries

`PaperLib.Probability.Decision.RobustMDP.History` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/RobustMDP/History.lean) · 73 public theorems · 11 definitions · 971 lines

Flags: 1 formalization caveat

History-dependent policies (`IsHistPolicy`, `histPolicySet`, `stationaryHistPolicy`), history-dependent transition adversaries (`IsHistAdversary`, `histAdversarySet`, `stationaryHistAdversary`), finite-horizon trajectory laws (`rmdpTrajLaw`, `rmdpTrajStepLaw`), stage expectations (`rmdpStageExp`), guarded discounted history-dependent values (`rmdpHistValue`), finite-horizon telescoping (`sum_range_rmdpStageExp_bellman`), stationary MDP optimality (`rmdpHistValue_stationary`, `rmdpHistValue_stationary_le_rmdpNominalOptValue`, `sSup_histPolicySet_stationary_eq_sum_mul_rmdpNominalOptValue`), and equivalence between stationary and history-dependent adversaries (`rmdpSValue_le_rmdpHistValue`, `sInf_histAdversarySet_sRectExt_eq`, `sInf_histAdversarySet_eq_sInf_stationary`, `sSup_hist_collapse_of_le_sOptValue`).

**Main declarations**

- `ProbabilityTheory.IsHistPolicy`, `ProbabilityTheory.histPolicySet`, `ProbabilityTheory.stationaryHistPolicy`, `ProbabilityTheory.IsHistAdversary`, `ProbabilityTheory.histAdversarySet`, `ProbabilityTheory.stationaryHistAdversary`.
- `ProbabilityTheory.rmdpTrajLaw`, `ProbabilityTheory.rmdpTrajStepLaw`, `ProbabilityTheory.rmdpStageExp`, `ProbabilityTheory.rmdpHistValue`.
- `ProbabilityTheory.sum_range_rmdpStageExp_bellman`, `ProbabilityTheory.rmdpHistValue_stationary`, `ProbabilityTheory.rmdpHistValue_stationary_le_rmdpNominalOptValue`, `ProbabilityTheory.sSup_histPolicySet_stationary_eq_sum_mul_rmdpNominalOptValue`.
- `ProbabilityTheory.rmdpSValue_le_rmdpHistValue`, `ProbabilityTheory.sInf_histAdversarySet_sRectExt_eq`, `ProbabilityTheory.sInf_histAdversarySet_eq_sInf_stationary`, `ProbabilityTheory.sSup_hist_collapse_of_le_sOptValue`.

**Sources**: [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [Hernández-Lerma & Lasserre 1996](https://doi.org/10.1007/978-1-4612-0729-0), *Discrete-Time Markov Control Processes: Basic Optimality Criteria*; [Iyengar 2005](https://doi.org/10.1287/moor.1040.0129), *Robust Dynamic Programming*; [Wiesemann, Kuhn & Rustem 2012](https://doi.org/10.1287/moor.1120.0566), *Robust Markov Decision Processes*; [Xu & Mannor 2012](https://doi.org/10.1287/moor.1120.0540), *Distributionally Robust Markov Decision Processes*


### General Nonconvex Scenario Compression Bounds

`PaperLib.Probability.Decision.ScenarioCompression` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/ScenarioCompression.lean) · 22 public theorems · 2 definitions · 559 lines

Flags: 1 formalization caveat

Out-of-sample violation probability bounds for sample-based decision rules admitting a support subsample (compression scheme), following Campi, Garatti, and Ramponi (2018), proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- **Violation probability (`PaperLib.ProbabilityTheory.violationProb`)**: real-valued probability $V(\theta) = \mathbb{P}\{\delta \in \Delta \mid (\theta, \delta) \notin C\}$ with boundary simplifications, monotonicity, measurability, and complement identity.
- **General scenario compression bound (`PaperLib.ProbabilityTheory.scenario_compression_bound`)**: for any probability space $(\Delta, \mathbb{P})$, safe set $C \subseteq \Theta \times \Delta$, and measurable family of subsample decision maps $g_K : (K \to \Delta) \to \Theta$ over subsets $K \subseteq \mathrm{Fin}\,M$, the product-measure probability that a full-sample decision $\hat{\theta}(\mathcal{S})$ satisfies all $M$ seen samples, coincides with $g_{I(\mathcal{S})}(\mathcal{S}|_{I(\mathcal{S})})$ on a support subsample $I(\mathcal{S})$, and exceeds violation threshold $\varepsilon(|I(\mathcal{S})|)$ is bounded above by $\sum_{k=0}^{M-1} \binom{M}{k} (1 - \varepsilon(k))^{M - k}$ whenever $\varepsilon(k) \le 1$ for $k < M$ and $\varepsilon(M) \ge 1$.
- **Measurable, existential, and ordered-subsample corollaries**: `PaperLib.ProbabilityTheory.scenario_compression_bound_of_measurable`, `PaperLib.ProbabilityTheory.scenario_compression_bound_of_exists_subsample`, and `PaperLib.ProbabilityTheory.scenario_compression_bound_ordered`.
- **Explicit Campi–Garatti–Ramponi risk schedule (`PaperLib.ProbabilityTheory.scenarioRiskSchedule`)**: closed-form schedule $\varepsilon(k) = 1 - (\beta / (M \binom{M}{k}))^{1/(M - k)}$ for $k < M$ and $\varepsilon(k) = 1$ for $k \ge M$, exact sum identity equal to $\beta$, and explicit $\beta$-confidence bound `PaperLib.ProbabilityTheory.scenario_compression_bound_explicit`.
- **Base-case and sharpness results**: empty-support base case `PaperLib.ProbabilityTheory.scenario_compression_empty_support_bound` and `PaperLib.ProbabilityTheory.scenario_compression_sharpness_at_card_eq_M` proving that the boundary condition $\varepsilon(M) \ge 1$ cannot be relaxed on atomless distributions.

**Main definitions**

- `PaperLib.ProbabilityTheory.violationProb`: out-of-sample constraint violation probability `P.real {δ | (θ, δ) ∉ C}`.
- `PaperLib.ProbabilityTheory.scenarioRiskSchedule`: explicit Campi–Garatti–Ramponi confidence risk threshold schedule.

**Main results**

- `PaperLib.ProbabilityTheory.violationProb_nonneg`, `PaperLib.ProbabilityTheory.violationProb_le_one`, `PaperLib.ProbabilityTheory.violationProb_anti`, `PaperLib.ProbabilityTheory.measureReal_safe_eq_one_sub_violationProb`, `PaperLib.ProbabilityTheory.measurable_violationProb`: basic bounds, complement law, and measurability of violation probability.
- `PaperLib.ProbabilityTheory.scenario_compression_bound`, `PaperLib.ProbabilityTheory.scenario_compression_bound_of_measurable`, `PaperLib.ProbabilityTheory.scenario_compression_bound_of_exists_subsample`, `PaperLib.ProbabilityTheory.scenario_compression_bound_ordered`: general nonconvex scenario compression bounds.
- `PaperLib.ProbabilityTheory.scenarioRiskSchedule_mem_Icc`, `PaperLib.ProbabilityTheory.sum_choose_mul_one_sub_scenarioRiskSchedule_eq`, `PaperLib.ProbabilityTheory.scenario_compression_bound_explicit`: explicit $\beta$-confidence schedule properties and tail bound.
- `PaperLib.ProbabilityTheory.scenario_compression_empty_support_bound`, `PaperLib.ProbabilityTheory.scenario_compression_sharpness_at_card_eq_M`: empty-support base case and sharpness at cardinality `M`.

**Sources**: [Campi, Garatti & Ramponi 2018](https://doi.org/10.1109/tac.2018.2808446), *A General Scenario Theory for Nonconvex Optimization and Decision Making*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*


### First-Order Envelope Gradients of Expected Shortfall

`PaperLib.Probability.Decision.ShortfallGradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/ShortfallGradient.lean) · 11 public theorems · 2 definitions · 706 lines

This module establishes the first-order envelope differentiability of Expected Shortfall ($\mathrm{CVaR}$) via the Rockafellar–Uryasev auxiliary function, $L^\infty$-stability of Value-at-Risk ($\mathrm{VaR}$), and uniform norm and threshold Lipschitz bounds for the associated gradient field on Hilbert spaces.

**Main definitions**

- `PaperLib.ProbabilityTheory.ruAuxFun`: parametric Rockafellar–Uryasev auxiliary function on a probability space.
- `PaperLib.ProbabilityTheory.ruGradField`: threshold-truncated Bochner expectation gradient field associated with `PaperLib.ProbabilityTheory.ruAuxFun`.

**Main results**

- `PaperLib.ProbabilityTheory.ruAuxFun_eq_rockafellarUryasevObj`: bridge between `PaperLib.ProbabilityTheory.ruAuxFun` and `ProbabilityTheory.rockafellarUryasevObj`.
- `PaperLib.ProbabilityTheory.abs_valueAtRisk_map_sub_le`: $1$-Lipschitz $L^\infty$-perturbation stability of `ProbabilityTheory.valueAtRisk` under `P`-almost-everywhere bounds.
- `PaperLib.ProbabilityTheory.hasGradientAt_ruAuxFun`: Fréchet gradient of `PaperLib.ProbabilityTheory.ruAuxFun` at non-atomic threshold values.
- `PaperLib.ProbabilityTheory.hasGradientAt_expectedShortfall_eq_ruGradField`, `PaperLib.ProbabilityTheory.hasGradientAt_expectedShortfall_zero`: first-order envelope gradient of `x ↦ expectedShortfall (P.map (J x)) (1 - α)` for `α ∈ Set.Ioo 0 1` and at the risk-neutral endpoint `α = 1` (`1 - α = 0`).
- `PaperLib.ProbabilityTheory.norm_ruGradField_le`, `PaperLib.ProbabilityTheory.norm_ruGradField_sub_le`: uniform norm bound `G / α` and `(G * L_g / α)`-Lipschitz regularity in the threshold `v` under Lipschitz CDFs.

**Sources**: [Uryasev 2002](https://doi.org/10.1109/cifer.2000.844598), *Conditional value-at-risk: optimization algorithms and applications*; [Rockafellar & Uryasev 2013](https://doi.org/10.1016/j.sorms.2013.03.001), *The fundamental risk quadrangle in risk management, optimization and statistical estimation*; [Acerbi, Nordio & Sirtori 2001](https://doi.org/10.48550/arxiv.cond-mat/0102304), *Expected Shortfall as a Tool for Financial Risk Management*; [Natarajan, Pachamanova & Sim 2009](https://doi.org/10.1287/opre.1080.0683), *Constructing Risk Measures from Uncertainty Sets*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Importance-Sampling and Empirical Asymptotic Normality for CVaR

`PaperLib.Probability.Decision.ShortfallImportanceCLT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/ShortfallImportanceCLT.lean) · 7 public theorems · 0 definitions · 877 lines

Extending `PaperLib.Probability.Decision.ImportanceSamplingCLT`, this module establishes Sun and Hong's (2010) Corollary 2 (IS Conditional Value-at-Risk central limit theorem), its naive Monte Carlo ($W \equiv 1$) specializations for $\mathrm{VaR}$ and $\mathrm{CVaR}$, and a concrete infinite-product exponential witness with nontrivial importance weights:

1. **Sun–Hong IS $\mathrm{CVaR}$ Central Limit Theorem** (`ProbabilityTheory.tendstoInDistribution_isCVaR` and negated form `ProbabilityTheory.tendstoInDistribution_sub_isCVaR`): under the IS $\mathrm{VaR}$ CLT hypotheses together with $\mathrm{id} \in L^1(\nu)$ and $(Z_0 - v_\beta)^+ W_0 \in L^2(P)$, $\sqrt{n}(\hat{C}_{\beta,n}^{\mathrm{IS}} - C_\beta) \xrightarrow{\mathcal{D}} \mathcal{N}(0, \mathrm{Var}((Z_0 - v_\beta)^+ W_0) / \beta^2)$.
2. **Naive Monte Carlo $\mathrm{VaR}$ and $\mathrm{CVaR}$ CLTs** (`ProbabilityTheory.tendstoInDistribution_empiricalVaR`, `ProbabilityTheory.tendstoInDistribution_sub_empiricalVaR`, `ProbabilityTheory.tendstoInDistribution_empiricalCVaR`, `ProbabilityTheory.tendstoInDistribution_sub_empiricalCVaR`): specialization to unit weights $W \equiv 1$.
3. **Non-vacuity witness** (`ProbabilityTheory.exists_tendstoInDistribution_isVaR_isCVaR_witness`): jointly realizes both IS CLTs on the infinite-product standard exponential space with target measure $\mathrm{Exp}(1)$, nontrivial weights $W_i(\omega) = 2\mathrm{e}^{-\omega_i} \mathbf{1}_{\omega_i \ge 0}$, and scaled outputs $Z_i(\omega) = 2\omega_i$.

**Main declarations**

- `ProbabilityTheory.tendstoInDistribution_isCVaR`, `ProbabilityTheory.tendstoInDistribution_sub_isCVaR`: Sun–Hong IS $\mathrm{CVaR}$ CLT.
- `ProbabilityTheory.tendstoInDistribution_empiricalVaR`, `ProbabilityTheory.tendstoInDistribution_sub_empiricalVaR`, `ProbabilityTheory.tendstoInDistribution_empiricalCVaR`, `ProbabilityTheory.tendstoInDistribution_sub_empiricalCVaR`: naive MC CLTs ($W \equiv 1$).
- `ProbabilityTheory.exists_tendstoInDistribution_isVaR_isCVaR_witness`: active non-vacuity witness on `Measure.infinitePi (fun _ : ℕ ↦ expMeasure 1)`.

**Sources**: [Cai, Einmahl, de Haan & Zhou 2014](https://doi.org/10.1111/rssb.12069), *Estimation of the Marginal Expected Shortfall: the Mean When a Related Variable is Extreme*; [Uryasev 2002](https://doi.org/10.1109/cifer.2000.844598), *Conditional value-at-risk: optimization algorithms and applications*; [Acerbi, Nordio & Sirtori 2001](https://doi.org/10.48550/arxiv.cond-mat/0102304), *Expected Shortfall as a Tool for Financial Risk Management*; [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*


### Upper-Tail Conditional Value-at-Risk: Sensitivity, Stability, and Regularity

`PaperLib.Probability.Decision.ShortfallSensitivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/ShortfallSensitivity.lean) · 35 public theorems · 4 definitions · 712 lines

This module develops the upper-tail Conditional Value-at-Risk (`tailCVaR`, `rvTailCVaR`), tail Value-at-Risk (`tailVaR`), and Rockafellar–Uryasev objective (`tailRUObj`) parameterized by the tail probability level `α ∈ Set.Ioc 0 1` (including the mean boundary `α = 1`), extending `ProbabilityTheory.expectedShortfall`, `ProbabilityTheory.valueAtRisk`, and `ProbabilityTheory.rockafellarUryasevObj` from `PaperLib.Probability.Decision.RiskMeasure`.

**Main declarations**

- `ProbabilityTheory.tailCVaR`, `ProbabilityTheory.rvTailCVaR`, `ProbabilityTheory.tailRUObj`, `ProbabilityTheory.tailVaR`: upper-tail CVaR, random-variable tail CVaR, tail Rockafellar–Uryasev objective, and tail VaR.
- `ProbabilityTheory.tailRUObj_eq_rockafellarUryasevObj`, `ProbabilityTheory.tailCVaR_one`, `ProbabilityTheory.tailCVaR_le_tailRUObj`, `ProbabilityTheory.tailRUObj_tailVaR_eq`, `ProbabilityTheory.tailRUObj_eq_tailCVaR_one_of_ae_le`, `ProbabilityTheory.tailRUObj_neg_bound_eq_tailCVaR_one`, `ProbabilityTheory.exists_tailRUObj_eq_tailCVaR_of_ae_mem_Icc`, `ProbabilityTheory.abs_tailCVaR_le_of_ae_abs_le`: Rockafellar–Uryasev bridge across `α ∈ Set.Ioc 0 1`, bounded-support attainment, and uniform boundedness.
- `ProbabilityTheory.rvTailCVaR_congr_ae`, `ProbabilityTheory.rvTailCVaR_mono_ae`, `ProbabilityTheory.rvTailCVaR_add_const`, `ProbabilityTheory.rvTailCVaR_const_mul_of_nonneg`, `ProbabilityTheory.rvTailCVaR_add_le`: coherent risk calculus for `rvTailCVaR` across `α ∈ Set.Ioc 0 1`.
- `ProbabilityTheory.abs_tailCVaR_sub_tailCVaR_le_of_ae_mem_Icc`, `ProbabilityTheory.abs_tailCVaR_sub_tailCVaR_le_two_mul`, `ProbabilityTheory.abs_tailCVaR_sub_tailCVaR_le_of_nonneg`, `ProbabilityTheory.exists_tailCVaR_risk_variation_gt_one_mul`: sharp `(b - a) * |α₁⁻¹ - α₂⁻¹|` risk-level sensitivity bounds and a two-point counterexample refuting the `1 * |α₁⁻¹ - α₂⁻¹|` bound under `|x| ≤ 1`.
- `ProbabilityTheory.abs_rvTailCVaR_sub_rvTailCVaR_le`: `L¹` function-perturbation bound `|rvTailCVaR P α X - rvTailCVaR P α Y| ≤ α⁻¹ * ∫ ω, |X ω - Y ω| ∂P`.
- `ProbabilityTheory.tailCVaR_eq_sub_integral_cdf`, `ProbabilityTheory.abs_tailCVaR_sub_tailCVaR_le_ks_of_Icc`, `ProbabilityTheory.abs_tailCVaR_sub_tailCVaR_le_two_mul_ks`, `ProbabilityTheory.abs_tailCVaR_sub_tailCVaR_le_ks_of_nonneg`, `ProbabilityTheory.tailCVaR_dirac_neg_one_sub_dirac_one_gt`: CDF tail integral representation via Fubini, sharp Kolmogorov–Smirnov stability bounds, and Dirac sharpness counterexample.
- `ProbabilityTheory.convexOn_rvTailCVaR`, `ProbabilityTheory.abs_rvTailCVaR_sub_le_of_lipschitz`, `ProbabilityTheory.lipschitzWith_rvTailCVaR`: parametric convexity and Lipschitz regularity of `rvTailCVaR`.

**Sources**: [Acerbi & Simonetti 2002](https://doi.org/10.48550/arxiv.cond-mat/0203607), *Portfolio Optimization with Spectral Measures of Risk*; [Zhu & Fukushima 2009](https://doi.org/10.1287/opre.1080.0684), *Worst-Case Conditional Value-at-Risk with Application to Robust Portfolio Management*; [Rockafellar & Uryasev 2013](https://doi.org/10.1016/j.sorms.2013.03.001), *The fundamental risk quadrangle in risk management, optimization and statistical estimation*; [Krätschmer, Schied & Zähle 2014](https://doi.org/10.1007/s00780-013-0225-4), *Comparative and qualitative robustness for law-invariant risk measures*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Range Preservation, Kolmogorov–Smirnov Stability, and Parametric Regularity of Expected Shortfall

`PaperLib.Probability.Decision.ShortfallStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/ShortfallStability.lean) · 14 public theorems · 1 definitions · 519 lines

This module develops range preservation, cumulative-distribution tail integration, Kolmogorov–Smirnov uniform stability, and parametric convexity and Lipschitz continuity for Expected Shortfall (`ProbabilityTheory.expectedShortfall` and `ProbabilityTheory.rvExpectedShortfall`) across confidence levels $\beta \in [0, 1)$.

**Main declarations**

- `ProbabilityTheory.expectedShortfall_mem_Icc_of_ae_mem_Icc`, `ProbabilityTheory.rvExpectedShortfall_mem_Icc_of_ae_mem_Icc`, `ProbabilityTheory.abs_expectedShortfall_le_of_ae_abs_le`, `ProbabilityTheory.abs_rvExpectedShortfall_le_of_ae_abs_le`: bounded-support range preservation and $L^\infty$ norm bounds on $[0, 1)$.
- `ProbabilityTheory.integral_max_sub_eq_integral_Ioc_one_sub_cdf`: tail-CDF representation of the stop-loss excess integral on bounded support.
- `ProbabilityTheory.abs_expectedShortfall_sub_le_kolmogorovSmirnovDist`, `ProbabilityTheory.abs_expectedShortfall_sub_le_of_Icc_zero`, `ProbabilityTheory.abs_expectedShortfall_sub_le_of_abs_le`: Kolmogorov–Smirnov stability of Expected Shortfall on $[a, b]$, $[0, U]$, and $[-U, U]$.
- `ProbabilityTheory.expectedShortfall_dirac`, `ProbabilityTheory.abs_expectedShortfall_dirac_neg_sub_dirac`: exact Dirac evaluation and sharpness benchmark at $\pm U$.
- `ProbabilityTheory.convexOn_rvExpectedShortfall_of_convexOn`, `ProbabilityTheory.lipschitzOnWith_rvExpectedShortfall_of_lipschitzOnWith`, `ProbabilityTheory.lipschitzWith_rvExpectedShortfall_of_lipschitzWith`, `ProbabilityTheory.abs_rvExpectedShortfall_sub_le_of_ae_abs_sub_le`: parametric convexity, Lipschitz continuity, and $L^\infty$ perturbation stability on $[0, 1)$.

**Sources**: [Krätschmer, Schied & Zähle 2014](https://doi.org/10.1007/s00780-013-0225-4), *Comparative and qualitative robustness for law-invariant risk measures*; [Natarajan, Pachamanova & Sim 2009](https://doi.org/10.1287/opre.1080.0683), *Constructing Risk Measures from Uncertainty Sets*; [Acerbi, Nordio & Sirtori 2001](https://doi.org/10.48550/arxiv.cond-mat/0102304), *Expected Shortfall as a Tool for Financial Risk Management*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*


### Signed Choquet Integrals, Comonotonic Additivity, and Inter-Expected Shortfall Range

`PaperLib.Probability.Decision.SignedChoquet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/SignedChoquet.lean) · 43 public theorems · 5 definitions · 1,211 lines

This module develops the signed Choquet integral of a real random variable with respect to a possibly non-monotone distortion `h : ℝ → ℝ`, its algebraic calculus and bridge to `MeasureTheory.choquetIntegral`, the Fubini quantile representation equating signed Choquet integrals with signed spectral risk measures, comonotonicity and comonotonic additivity on general probability spaces (plus atomless realization of comonotonic pairs), subadditivity of spectral risk measures for arbitrary nondecreasing signed spectra via layer-cake decomposition and dominating truncation, and the Inter-Expected Shortfall Range ($\mathrm{IER}_\alpha$) dispersion functional with its $L^2$ norm identity and sharpness witnesses.

**Main declarations**

- `ProbabilityTheory.signedChoquetIntegral`, `ProbabilityTheory.signedChoquetIntegral_eq_map`, `ProbabilityTheory.signedChoquetIntegral_eq_of_map_eq`, `ProbabilityTheory.signedChoquetIntegral_add_const`, `ProbabilityTheory.signedChoquetIntegral_const_mul_of_nonneg`, `ProbabilityTheory.signedChoquetIntegral_eq_choquetIntegral`: signed Choquet integral, calculus, and capacity bridge.
- `ProbabilityTheory.signedChoquetIntegral_eq_spectralRiskMeasure`: Fubini quantile representation.
- `ProbabilityTheory.AreComonotonic`, `ProbabilityTheory.quantile_map_add_of_areComonotonic`, `ProbabilityTheory.spectralRiskMeasure_map_add_of_areComonotonic`, `ProbabilityTheory.exists_areComonotonic_map_eq_of_isAtomless`: comonotonicity and additivity.
- `ProbabilityTheory.setIntegral_le_one_sub_mul_rvExpectedShortfall`, `ProbabilityTheory.spectralRiskMeasure_add_le_of_monotoneOn`: subadditivity for nondecreasing signed spectra.
- `ProbabilityTheory.ierWeight`, `ProbabilityTheory.interExpectedShortfallRange`, `ProbabilityTheory.rvInterExpectedShortfallRange`, `ProbabilityTheory.interExpectedShortfallRange_eq_spectralRiskMeasure`, `ProbabilityTheory.monotoneOn_ierWeight`, `ProbabilityTheory.integral_ierWeight_sq`, `ProbabilityTheory.rvInterExpectedShortfallRange_add_le`: Inter-Expected Shortfall Range and its risk properties, plus sharpness witnesses.

**Sources**: [Wang, Wei & Willmot 2018](https://doi.org/10.1287/moor.2019.1020), *Characterization, Robustness and Aggregation of Signed Choquet Integrals*; [Schmeidler 1989](https://doi.org/10.2307/1911053), *Subjective Probability and Expected Utility without Additivity*; [Murofushi & Sugeno 1989](https://doi.org/10.1016/0165-0114(89)90194-2), *An interpretation of fuzzy measures and the Choquet integral as an integral with respect to a fuzzy measure*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


### Spectral Risk Measures, Kusuoka Representations, and Discrete Variational Duality

`PaperLib.Probability.Decision.SpectralRiskMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/SpectralRiskMeasure.lean) · 93 public theorems · 14 definitions · 1,287 lines

Flags: 1 formalization caveat

This module develops continuous and discrete spectral risk measures (SRMs), classical parametric risk spectra ($\mathrm{CVaR}$, Wang power distortion, Gini, and mean-$\mathrm{CVaR}$), averaged spectral risk functionals, the discrete Rockafellar–Uryasev variational formula and linear programming epigraph characterization of discrete $\mathrm{CVaR}$, the Wang–Xu summation-by-parts $\mathrm{CVaR}$ decomposition and Acerbi's coherence theorem for discrete order-statistic SRMs, and piecewise-constant step risk spectra linked to finite Kusuoka representations via the lower-triangular Kusuoka transition matrix.

**Main declarations**

- `ProbabilityTheory.IsRiskSpectrum`, `ProbabilityTheory.spectralRiskMeasure`, `ProbabilityTheory.avgSpectralRiskMeasure`: risk spectra on $[0, 1)$, spectral risk measures, and mixture-averaged spectral risk functionals.
- `ProbabilityTheory.cvarSpectrum`, `ProbabilityTheory.wangSpectrum`, `ProbabilityTheory.giniSpectrum`, `ProbabilityTheory.meanCVaRSpectrum`: classical parametric risk spectra with normalization, monotonicity, and Lipschitz regularity (`ProbabilityTheory.abs_wangSpectrum_sub_le`, `ProbabilityTheory.abs_giniSpectrum_sub_le`).
- `ProbabilityTheory.discreteOrderSRM`, `ProbabilityTheory.discreteCVaR`, `ProbabilityTheory.discreteRUObj`, `ProbabilityTheory.cvarWeight`: discrete order-statistic SRMs, discrete $\mathrm{CVaR}$, Rockafellar–Uryasev objective, and $\mathrm{CVaR}$ mixture weights.
- `ProbabilityTheory.discreteCVaR_le_discreteRUObj`, `ProbabilityTheory.discreteRUObj_orderStatistic_eq_discreteCVaR`, `ProbabilityTheory.isLeast_range_discreteRUObj`, `ProbabilityTheory.discreteCVaR_eq_sInf_epigraph`, `ProbabilityTheory.isCoherentRiskMeasure_discreteCVaR`: discrete Rockafellar–Uryasev theorem, LP epigraph duality, and coherence of discrete $\mathrm{CVaR}$.
- `ProbabilityTheory.discreteOrderSRM_eq_sum_cvarWeight_mul_discreteCVaR`, `ProbabilityTheory.isCoherentRiskMeasure_discreteOrderSRM`: Wang–Xu $\mathrm{CVaR}$ decomposition and Acerbi's coherence theorem for discrete order-statistic SRMs, with a sharpness counterexample on `Fin 2`.
- `ProbabilityTheory.stepSpectrum`, `ProbabilityTheory.kusuokaTransitionMatrix`, `ProbabilityTheory.kusuokaWeight`: piecewise-constant step risk spectra, Kusuoka transition matrix, and exact finite Kusuoka representation of step spectra.

**Sources**: [Shapiro 2012](https://doi.org/10.1287/moor.1120.0563), *On Kusuoka Representation of Law Invariant Risk Measures*; [Acerbi & Simonetti 2002](https://doi.org/10.48550/arxiv.cond-mat/0203607), *Portfolio Optimization with Spectral Measures of Risk*; [Acerbi, Nordio & Sirtori 2001](https://doi.org/10.48550/arxiv.cond-mat/0102304), *Expected Shortfall as a Tool for Financial Risk Management*; [Wang, Wei & Willmot 2018](https://doi.org/10.1287/moor.2019.1020), *Characterization, Robustness and Aggregation of Signed Choquet Integrals*; [Delbaen 2000](https://doi.org/10.1007/bf02809088), *Coherent risk measures*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [David & Nagaraja 2003](https://doi.org/10.1002/0471722162), *Order Statistics*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Stochastic Multi-Armed Bandits: Trajectories, Wald–Robbins Identity, and UCB Bounds

`PaperLib.Probability.Decision.StochasticBandit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/StochasticBandit.lean) · 64 public theorems · 16 definitions · 1,339 lines

Flags: 1 formalization caveat

This module develops measure-theoretic foundations for finite-armed stochastic multi-armed bandit problems over canonical Mathlib spaces (`Fin N`, `ℕ`, `ℝ`, `Measure Ω`, `iIndepFun`, and Bochner integrals):

1. **Deterministic trajectory and pull-count calculus**: Given `N` arms, a causal policy `π : (t : ℕ) → (Fin t → Fin N × ℝ) → Fin N`, and an outcome reward table `x : Fin N → ℕ → ℝ` where `x n k` is the reward of arm `n` on its `(k + 1)`-th pull, `banditTrace π x t` records the prefix of `(arm, reward)` pairs observed prior to step `t`, together with the selected arm `banditTraceArm`, pull count `banditTraceCount`, instantaneous reward `banditTraceReward`, cumulative reward identity `sum_banditTraceReward_eq`, and prefix-table invariance `banditTrace_eq_of_eq_lt`.
2. **Probabilistic trajectories, independence, and the Wald–Robbins regret identity**: For an outcome table `X : Fin N → ℕ → Ω → ℝ`, we establish measurability of histories, arms, pull counts, rewards, and empirical means (`banditEmpMean`), prove via single-entry table zeroing that `{k < banditPullCount π X T n}` is independent of `X n k` under `iIndepFun (Function.uncurry X) μ` (`indepFun_indicator_lt_banditPullCount`), and deduce the Wald–Robbins regret decomposition (`banditRegret_eq_sum` and `banditRegret_eq_sum_suboptimal`).
3. **Constructive `argmaxFin`, generic UCB index policies, and pull-count union bounds**: We define a constructive deterministic argmax `argmaxFin`, generic index policies `banditIndexPolicy` with initialization phase `t < N` and index maximization for `N ≤ t`, initialization pull-count bounds, the finite-horizon expected pull-count union bound `expected_banditPullCount_banditIndexPolicy_le`, and a two-arm Bernoulli non-vacuity witness `exists_nontrivial_banditRegret_witness`.

**Main declarations**

- `ProbabilityTheory.banditTrace`, `ProbabilityTheory.banditTraceArm`, `ProbabilityTheory.banditTraceCount`, `ProbabilityTheory.banditTraceReward`, `ProbabilityTheory.banditHistCount`, `ProbabilityTheory.banditHistMean`, `ProbabilityTheory.sum_banditTraceCount`, `ProbabilityTheory.banditTraceCount_le`, `ProbabilityTheory.banditTraceCount_mono`, `ProbabilityTheory.sum_banditTraceReward_eq`, `ProbabilityTheory.banditTrace_eq_of_eq_lt`: deterministic bandit trajectory calculus.
- `ProbabilityTheory.banditHistory`, `ProbabilityTheory.banditArm`, `ProbabilityTheory.banditPullCount`, `ProbabilityTheory.banditReward`, `ProbabilityTheory.banditEmpMean`, `ProbabilityTheory.measurable_banditHistory`, `ProbabilityTheory.measurable_banditArm`, `ProbabilityTheory.measurable_banditPullCount`, `ProbabilityTheory.measurable_banditReward`, `ProbabilityTheory.measurable_banditEmpMean`, `ProbabilityTheory.indepFun_indicator_lt_banditPullCount`: probabilistic bandit processes and pre-pull independence.
- `ProbabilityTheory.banditOptimalMean`, `ProbabilityTheory.le_banditOptimalMean`, `ProbabilityTheory.exists_eq_banditOptimalMean`, `ProbabilityTheory.banditRegret`, `ProbabilityTheory.banditRegret_eq_sum`, `ProbabilityTheory.banditRegret_eq_sum_suboptimal`, `ProbabilityTheory.banditRegret_nonneg`: optimal mean and Wald–Robbins regret decomposition.
- `ProbabilityTheory.argmaxFin`, `ProbabilityTheory.le_argmaxFin`, `ProbabilityTheory.measurable_argmaxFin`, `ProbabilityTheory.banditIndexPolicy`, `ProbabilityTheory.measurable_banditIndexPolicy`, `ProbabilityTheory.banditPullCount_banditIndexPolicy_of_le`, `ProbabilityTheory.one_le_banditPullCount_banditIndexPolicy`, `ProbabilityTheory.banditPullCount_banditIndexPolicy_le_sub`, `ProbabilityTheory.expected_banditPullCount_banditIndexPolicy_le`, `ProbabilityTheory.exists_nontrivial_banditRegret_witness`: constructive UCB policies, expected suboptimal pull-count union bound, and two-arm Bernoulli witness.

**Sources**: [Lai & Robbins 1985](https://doi.org/10.1016/0196-8858(85)90002-8), *Asymptotically efficient adaptive allocation rules*; [Auer & Ortner 2010](https://doi.org/10.1007/s10998-010-3055-6), *UCB revisited: Improved regret bounds for the stochastic multi-armed bandit problem*; [Bubeck & Cesa-Bianchi 2012](https://doi.org/10.1561/2200000024), *Regret Analysis of Stochastic and Nonstochastic Multi-armed Bandit Problems*; [Agrawal & Goyal 2011](https://doi.org/10.48550/arxiv.1111.1797), *Analysis of Thompson Sampling for the multi-armed bandit problem*; [Slivkins 2019](https://doi.org/10.1561/2200000068), *Introduction to Multi-Armed Bandits*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*


### Quantile Intervals, Rockafellar–Uryasev Minimizers, and Dual CVaR Representations

`PaperLib.Probability.Decision.SuperquantileDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/SuperquantileDuality.lean) · 56 public theorems · 7 definitions · 1,272 lines

Flags: 1 formalization caveat

This module develops set-valued quantile intervals on `ℝ` with extended-real endpoint quantiles, proves the Rockafellar–Uryasev (2002) minimizer characterization of the excess-loss objective, establishes continuity and concavity of the tail Expected Shortfall functional together with the Rockafellar–Royset (2014) dual $\mathrm{CVaR}$ representation of stop-loss call expectations, and proves the Artzner–Delbaen–Eber–Heath (1999) and Rockafellar–Uryasev–Zabarankin (2006) dual probability-measure representation of Expected Shortfall under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.lowerQuantileEReal`, `ProbabilityTheory.upperQuantileEReal`, `ProbabilityTheory.erealQuantileInterval`: extended-real lower/upper quantiles and set-valued quantile intervals at confidence level `α`.
- `ProbabilityTheory.quantile_eq_sSup_lt_cdf`, `ProbabilityTheory.erealQuantileInterval_eq_Icc`, `ProbabilityTheory.mem_erealQuantileInterval_iff_measureReal`, `ProbabilityTheory.essInf_eq_sInf_pos_cdf`, `ProbabilityTheory.essSup_eq_sSup_lt_one_cdf`, `ProbabilityTheory.erealQuantileInterval_map_add_right`: structural, endpoint, and translation properties of quantile intervals.
- `ProbabilityTheory.one_sub_mul_rockafellarUryasevObj_sub_expectedShortfall`, `ProbabilityTheory.rockafellarUryasevObj_eq_expectedShortfall_iff`, `ProbabilityTheory.argmin_rockafellarUryasevObj_eq_erealQuantileInterval`, `ProbabilityTheory.continuousOn_expectedShortfall`: Rockafellar–Uryasev minimizer set and continuity of Expected Shortfall on `[0, 1)`.
- `ProbabilityTheory.tailExpectedShortfall`, `ProbabilityTheory.concaveOn_tailExpectedShortfall`, `ProbabilityTheory.isGreatest_dual_expectedShortfall`, `ProbabilityTheory.argmax_dual_expectedShortfall`: concave tail Expected Shortfall and dual stop-loss maximization over `α ∈ [0, 1]`.
- `ProbabilityTheory.cvarDualMeasureSet`, `ProbabilityTheory.cvarWorstCaseDensity`, `ProbabilityTheory.isGreatest_cvarDualMeasureSet`: dual Radon–Nikodym risk envelope and explicit atom-splitting worst-case density attaining Expected Shortfall.

**Sources**: [Rockafellar & Uryasev 2013](https://doi.org/10.1016/j.sorms.2013.03.001), *The fundamental risk quadrangle in risk management, optimization and statistical estimation*; [Uryasev 2002](https://doi.org/10.1109/cifer.2000.844598), *Conditional value-at-risk: optimization algorithms and applications*; [Acerbi, Nordio & Sirtori 2001](https://doi.org/10.48550/arxiv.cond-mat/0102304), *Expected Shortfall as a Tool for Financial Risk Management*; [Shapiro 2012](https://doi.org/10.1287/moor.1120.0563), *On Kusuoka Representation of Law Invariant Risk Measures*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


### Tail Conditional Expectations and Fréchet–Hoeffding Dominance

`PaperLib.Probability.Decision.TailAllocation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/TailAllocation.lean) · 40 public theorems · 4 definitions · 1,288 lines

This module develops Marginal Expected Shortfall ($\mathrm{MES}$), Left Expected Shortfall ($\mathrm{LES}$), comonotone and antimonotone quantile copies, quantile-integral bridges, and closed-form Gaussian formulas, first-order stochastic dominance expectation bounds, Fréchet–Hoeffding joint and conditional tail inequalities, and conditional mixture bounds.

**Main declarations**

- `ProbabilityTheory.marginalExpectedShortfall`, `ProbabilityTheory.leftExpectedShortfall`, `ProbabilityTheory.comonotoneCopy`, `ProbabilityTheory.antimonotoneCopy`: tail conditional expectations and quantile rearrangements.
- `ProbabilityTheory.marginalExpectedShortfall_congr_ae`, `ProbabilityTheory.leftExpectedShortfall_congr_ae`, `ProbabilityTheory.marginalExpectedShortfall_const_mul`, `ProbabilityTheory.marginalExpectedShortfall_add_const`, `ProbabilityTheory.marginalExpectedShortfall_add`, `ProbabilityTheory.marginalExpectedShortfall_sum`: invariance and linearity of tail expected shortfalls.
- `ProbabilityTheory.continuous_cdf_of_nullSingletonClass`, `ProbabilityTheory.cdf_rvValueAtRisk_eq_of_continuous_cdf`, `ProbabilityTheory.marginalExpectedShortfall_self_eq_rvExpectedShortfall`, `ProbabilityTheory.leftExpectedShortfall_eq_quantile_integral`, `ProbabilityTheory.one_sub_mul_rvExpectedShortfall_add_mul_leftExpectedShortfall`, `ProbabilityTheory.rvExpectedShortfall_gaussianReal`, `ProbabilityTheory.leftExpectedShortfall_gaussianReal`: continuous-CDF attainment, quantile integral representations, and closed-form Gaussian tail expectations.
- `ProbabilityTheory.integral_le_of_cdf_le`, `ProbabilityTheory.frechetHoeffding_joint_le`, `ProbabilityTheory.frechetHoeffding_le_joint`, `ProbabilityTheory.cdf_cond_Ioi_eq`, `ProbabilityTheory.preimage_quantile_Ioi_ae_eq_Ioo`, `ProbabilityTheory.preimage_quantile_one_sub_Ioi_ae_eq_Ioo`, `ProbabilityTheory.cdf_cond_Ioi_quantile_comonotone`, `ProbabilityTheory.cdf_cond_Ioi_quantile_antimonotone`, `ProbabilityTheory.marginalExpectedShortfall_antimonotone_le`, `ProbabilityTheory.le_marginalExpectedShortfall_comonotone`, `ProbabilityTheory.marginalExpectedShortfall_antimonotoneCopy_le`, `ProbabilityTheory.le_marginalExpectedShortfall_comonotoneCopy`, `ProbabilityTheory.lintegral_min_le_min_lintegral`, `ProbabilityTheory.integral_min_le_min_integral`, `ProbabilityTheory.max_integral_le_integral_max`: first-order stochastic dominance, Fréchet–Hoeffding tail comparison, and conditional mixture bounds.
- `ProbabilityTheory.exists_marginalExpectedShortfall_witness`, `ProbabilityTheory.exists_leftExpectedShortfall_witness`, `ProbabilityTheory.exists_not_marginalExpectedShortfall_add_const_of_measure_zero`, `ProbabilityTheory.exists_not_marginalExpectedShortfall_self_eq_rvExpectedShortfall`: non-vacuity and sharpness witnesses.

**Sources**: [Cai, Einmahl, de Haan & Zhou 2014](https://doi.org/10.1111/rssb.12069), *Estimation of the Marginal Expected Shortfall: the Mean When a Related Variable is Extreme*; [Acerbi & Simonetti 2002](https://doi.org/10.48550/arxiv.cond-mat/0203607), *Portfolio Optimization with Spectral Measures of Risk*; [Acerbi, Nordio & Sirtori 2001](https://doi.org/10.48550/arxiv.cond-mat/0102304), *Expected Shortfall as a Tool for Financial Risk Management*; [Delbaen 2000](https://doi.org/10.1007/bf02809088), *Coherent risk measures*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*


### Tail Quantiles, Entropic Quantiles, and Submartingale CVaR Inequalities

`PaperLib.Probability.Decision.TailQuantile` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/TailQuantile.lean) · 42 public theorems · 5 definitions · 1,306 lines

This module develops the upper-tail quantile function $Q_X(u) = F_X^{\leftarrow +}(1 - u)$, the entropic quantile $Q^{\mathrm{ent}}_X(u) = \inf_{t > 0} t^{-1} \log(u^{-1} \mathbb{E}[e^{t X}])$ in `EReal` (guarded against Bochner's default $\int = 0$ on non-integrable exponentials), Rio's (2017) submartingale $\mathrm{CVaR}$ maximal inequality, and sharp finite witnesses:

1. **Tail quantile (`ProbabilityTheory.tailQuantile`)**: upper quantile at the complementary level $1 - u$, its infimum characterization $\inf \{t : \mathbb{P}(t < X) < u\}$, Galois equivalence, antitonicity on $(0, 1)$, tail probability bounds, almost-everywhere monotonicity, cash-translation equivariance, Acerbi–Tasche integral representation of Expected Shortfall (`ProbabilityTheory.rvExpectedShortfall_eq_setIntegral_tailQuantile`), and the quantile lower bound `ProbabilityTheory.tailQuantile_le_rvExpectedShortfall`.
2. **Entropic quantile (`ProbabilityTheory.entropicQuantile`, `entropicQuantileReal`)**: Chernoff and Rockafellar–Uryasev domination bounds (`ProbabilityTheory.tailQuantile_le_entropicQuantile`, `ProbabilityTheory.rvExpectedShortfall_le_entropicQuantile`), monotonicity, cash-translation equivariance, positive homogeneity, subadditivity via Hölder's inequality at $t = t_1 t_2 / (t_1 + t_2)$ (`ProbabilityTheory.entropicQuantile_add_le`), tail-probability control (`ProbabilityTheory.measureReal_gt_entropicQuantile_le`), and finiteness when a positive exponential moment exists (`ProbabilityTheory.entropicQuantile_eq_coe_entropicQuantileReal`).
3. **Submartingale CVaR maximal inequality (Rio 2017, Lemma 2.3)**: for any nonnegative discrete-time submartingale $S$, `MeasureTheory.Submartingale.tailQuantile_partialSups_le_rvExpectedShortfall` bounds $Q_{\max_{k \le n} S_k}(u) \le \mathrm{ES}_{1 - u}(S_n)$, and `MeasureTheory.Submartingale.tailQuantile_finsetMax_le_rvExpectedShortfall` covers $\max_{1 \le k \le n} S_k$ across all $n \in \mathbb{N}$.
4. **Sharp witnesses**: a fair-coin `Bool` atom-gap witness separating Expected Shortfall from the naive tail conditional expectation $\mathbb{E}[X \mid X \ge Q_X(u)]$, a `Fin 3` witness for non-subadditivity of `tailQuantile`, and a symmetric `Bool` martingale witness for the submartingale maximal $\mathrm{CVaR}$ and entropic quantile bounds.

**Main declarations**

- `ProbabilityTheory.tailQuantile`, `ProbabilityTheory.tailQuantile_eq_sInf_lt`, `ProbabilityTheory.le_tailQuantile_iff`, `ProbabilityTheory.antitoneOn_tailQuantile`, `ProbabilityTheory.measureReal_gt_tailQuantile_le`, `ProbabilityTheory.measureReal_le_tailQuantile_ge`, `ProbabilityTheory.tailQuantile_mono_ae`, `ProbabilityTheory.tailQuantile_add_const`, `ProbabilityTheory.rvExpectedShortfall_eq_setIntegral_tailQuantile`, `ProbabilityTheory.tailQuantile_le_rvExpectedShortfall`.
- `ProbabilityTheory.entropicQuantile`, `ProbabilityTheory.entropicQuantileReal`, `ProbabilityTheory.entropicQuantile_le_of_integrable`, `ProbabilityTheory.rvExpectedShortfall_le_entropicQuantile`, `ProbabilityTheory.tailQuantile_le_entropicQuantile`, `ProbabilityTheory.entropicQuantile_add_le`, `ProbabilityTheory.measureReal_gt_entropicQuantile_le`, `ProbabilityTheory.entropicQuantile_eq_coe_entropicQuantileReal`.
- `MeasureTheory.Submartingale.tailQuantile_partialSups_le_rvExpectedShortfall`, `MeasureTheory.Submartingale.tailQuantile_finsetMax_le_rvExpectedShortfall`.
- `ProbabilityTheory.exists_rvExpectedShortfall_ne_tailConditionalExpectation_bool`, `ProbabilityTheory.tailQuantile_add_gt_uniformOn_fin3`, `ProbabilityTheory.exists_symmetric_bool_martingale_tailQuantile_cvar_entropic`.

**Sources**: [Ahmadi-Javid 2011](https://doi.org/10.1007/s10957-011-9968-2), *Entropic Value-at-Risk: A New Coherent Risk Measure*; [Jones 1994](https://doi.org/10.1016/0167-7152(94)90031-0), *Expectiles and M-quantiles are quantiles*; [Föllmer & Penner 2006](https://doi.org/10.1524/stnd.2006.24.1.61), *Convex risk measures and the dynamics of their penalty functions*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Dembo & Zeitouni 1998](https://doi.org/10.1007/978-1-4612-5320-4), *Large Deviations Techniques and Applications*


### Total-Variation Ambiguity Sets, Discrete CVaR Duality, and Worst-Case Distributions

`PaperLib.Probability.Decision.TotalVariationAmbiguity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/TotalVariationAmbiguity.lean) · 80 public theorems · 11 definitions · 1,432 lines

This module formalizes finite-state total-variation ambiguity balls (`ProbabilityTheory.tvAmbiguitySet`), assessment-restricted ambiguity sets (`ProbabilityTheory.restrictedAmbiguitySet`) and their exact feasibility characterization, discrete cumulative distribution functions (`ProbabilityTheory.finCdf`), finite-state Value-at-Risk (`ProbabilityTheory.finVaR`) and Conditional Value-at-Risk (`ProbabilityTheory.finCVaR`) bridged to `ProbabilityTheory.rvValueAtRisk` and `ProbabilityTheory.rvExpectedShortfall`, the coherent total-variation risk functional (`ProbabilityTheory.tvRisk`), strong minimax representation (Jiang–Guan 2018; Shapiro 2017; Rahimian–Bayraksan–Homem-de-Mello 2019, Proposition 3), primal categories $\mathcal{A}_1, \mathcal{A}_2, \mathcal{A}_3, \mathcal{A}_4$ (`ProbabilityTheory.tvCat1`, `ProbabilityTheory.tvCat2`, `ProbabilityTheory.tvCat3`, `ProbabilityTheory.tvCat4`), and the worst-case distribution characterization (`ProbabilityTheory.tvWorstCaseSet`, Rahimian et al. 2019, Proposition 4).

**Main declarations**

- `ProbabilityTheory.tvAmbiguitySet`, `ProbabilityTheory.finTvDist_eq_sum_max_sub`, `ProbabilityTheory.finTvDist_eq_sum_max_sub_symm`, `ProbabilityTheory.finTvDist_le_one_of_isProbDist`, `ProbabilityTheory.convex_tvAmbiguitySet`, `ProbabilityTheory.isCompact_tvAmbiguitySet`: finite-state total-variation ball, half-excess/deficit identities, convexity, and compactness.
- `ProbabilityTheory.restrictedAmbiguitySet`, `ProbabilityTheory.restrictedAmbiguitySet_tvAmbiguitySet_nonempty_iff`: assessment restriction removing a scenario set $S$ and exact feasibility characterization.
- `ProbabilityTheory.finCdf`, `ProbabilityTheory.finVaR`, `ProbabilityTheory.finCVaR`, `ProbabilityTheory.tvRisk`: discrete CDF, Value-at-Risk, CVaR with $0$/$1$ endpoint conventions, and total-variation risk functional.
- `ProbabilityTheory.isGreatest_sum_mul_tvAmbiguitySet`, `ProbabilityTheory.sSup_sum_mul_tvAmbiguitySet_eq_tvRisk`, `ProbabilityTheory.isCoherentRiskMeasure_tvRisk`: strong duality across $\gamma \in [0, 1]$ and coherence of `ProbabilityTheory.tvRisk`.
- `ProbabilityTheory.tvCat1`, `ProbabilityTheory.tvCat2`, `ProbabilityTheory.tvCat3`, `ProbabilityTheory.tvCat4`, `ProbabilityTheory.tvWorstCaseSet`, `ProbabilityTheory.mem_tvWorstCaseSet_iff_of_finVaR_lt`, `ProbabilityTheory.mem_tvWorstCaseSet_iff_of_finVaR_eq`: primal categories and worst-case distribution characterization.

**Sources**: [Rahimian, Bayraksan & Homem-de-Mello 2018](https://doi.org/10.1007/s10107-017-1224-6), *Identifying effective scenarios in distributionally robust stochastic programs with total variation distance*; [Shapiro 2017](https://doi.org/10.1137/16m1058297), *Distributionally Robust Stochastic Programming*; [Zhu & Fukushima 2009](https://doi.org/10.1287/opre.1080.0684), *Worst-Case Conditional Value-at-Risk with Application to Robust Portfolio Management*; [Sion 1958](https://doi.org/10.2140/pjm.1958.8.171), *On general minimax theorems*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Hypothesis-Testing Trade-Off Functions, Duality, and Hockey-Stick Representation

`PaperLib.Probability.Decision.TradeOff.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/TradeOff/Basic.lean) · 44 public theorems · 3 definitions · 1,073 lines

This module develops the Blackwell / Dong–Roth–Su hypothesis-testing trade-off function `ProbabilityTheory.tradeOff` for pairs of probability measures `(P₀, P₁)` on an arbitrary measurable space:

1. **Definition, bounds, and Neyman–Pearson attainment**: `ProbabilityTheory.tradeOff`, `ProbabilityTheory.tradeOff_def`, `ProbabilityTheory.tradeOff_mem_Icc`, `ProbabilityTheory.tradeOff_le_one_sub`, `ProbabilityTheory.tradeOff_self`, `ProbabilityTheory.tradeOff_zero_eq_one_sub`, `ProbabilityTheory.tradeOff_one`, `ProbabilityTheory.exists_testPower_eq_tradeOff`, and `ProbabilityTheory.tradeOff_eq_one_sub_testPower_npTest`.
2. **Convexity, monotonicity, and continuity**: `ProbabilityTheory.antitoneOn_tradeOff`, `ProbabilityTheory.convexOn_tradeOff`, `ProbabilityTheory.continuousOn_tradeOff`, and `ProbabilityTheory.tradeOff_sub_le_sub`.
3. **Symmetry / Galois inversion duality**: `ProbabilityTheory.tradeOff_le_iff_tradeOff_swap_le`, `ProbabilityTheory.tradeOff_swap_eq_sInf`, `ProbabilityTheory.tradeOff_comp_tradeOff_swap_le`, and `ProbabilityTheory.IsSymmetricTradeOff`.
4. **Total-variation, data-processing, and hockey-stick integral bridges**: `ProbabilityTheory.one_sub_half_tvDist_eq_iInf_add_tradeOff`, `ProbabilityTheory.tvDist_eq_two_mul_sSup_sub_tradeOff`, `ProbabilityTheory.tradeOff_le_tradeOff_comp`, `ProbabilityTheory.tradeOff_le_tradeOff_map`, `ProbabilityTheory.hockeyStickDiv`, `ProbabilityTheory.hockeyStickDiv_eq_fDiv`, and `ProbabilityTheory.hockeyStickDiv_eq_integral_npTest`.
5. **Non-vacuity and concrete witnesses on `Bool`**: `ProbabilityTheory.tradeOff_dirac_bernoulli_half` and `ProbabilityTheory.tradeOff_bernoulli_half_dirac`.

**Main declarations**

- `ProbabilityTheory.tradeOff`: the hypothesis-testing trade-off function $T(P_0, P_1)(\alpha) = \inf \{1 - \beta_\varphi(P_1) : \varphi \text{ randomized test},\; \beta_\varphi(P_0) \le \alpha\}$.
- `ProbabilityTheory.IsSymmetricTradeOff`: self-inverse symmetry predicate for trade-off pairs (`tradeOff P₀ P₁ = tradeOff P₁ P₀`).
- `ProbabilityTheory.hockeyStickDiv`: the hockey-stick divergence $E_k(P_1 \Vert P_0) = \int \max(p_1 - k p_0, 0)\,d(P_0 + P_1)$.
- `ProbabilityTheory.antitoneOn_tradeOff`, `ProbabilityTheory.convexOn_tradeOff`, `ProbabilityTheory.continuousOn_tradeOff`, `ProbabilityTheory.tradeOff_le_iff_tradeOff_swap_le`, `ProbabilityTheory.tvDist_eq_two_mul_sSup_sub_tradeOff`, `ProbabilityTheory.tradeOff_le_tradeOff_comp`, `ProbabilityTheory.hockeyStickDiv_eq_fDiv`.

**Sources**: [Dong, Roth & Su 2022](https://doi.org/10.1111/rssb.12454), *Gaussian Differential Privacy*; [Reid & Williamson 2009](https://doi.org/10.48550/arxiv.0901.0356), *Information, Divergence and Risk for Binary Experiments*; [Blackwell 1953](https://doi.org/10.1214/aoms/1177729032), *Equivalent Comparisons of Experiments*; [Torgersen 1991](https://doi.org/10.1017/cbo9780511666353), *Comparison of Statistical Experiments*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Blackwell's Dichotomy Theorem and Canonical Experiment Equivalence

`PaperLib.Probability.Decision.TradeOff.BlackwellDichotomy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/TradeOff/BlackwellDichotomy.lean) · 10 public theorems · 8 definitions · 1,066 lines

This module establishes the general infinite-dimensional Blackwell–Le Cam–Torgersen equivalence between pointwise hypothesis-testing trade-off domination and Markov kernel garbling, together with the canonical likelihood-ratio sufficiency reduction on `unitInterval` and canonical experiment realizations:

1. **Canonical likelihood-ratio reduction on `unitInterval` (`lrRatio`)**: for arbitrary measurable spaces `X`, pushing `(P₀, P₁)` forward along `lrRatio P₀ P₁` preserves exact trade-off curves (`tradeOff_map_lrRatio_eq`), and disintegrates via `Measure.condKernel` when `X` is nonempty standard Borel.
2. **Full Blackwell dichotomy (`exists_markovKernel_comp_eq_of_tradeOff_le`)**: dyadic tent interpolation (`dyadicWeight`), finite Blackwell garbling (`exists_markovKernel_comp_eq_of_tradeOff_le_finite`), and Prokhorov weak compactness on `ProbabilityMeasure (unitInterval × unitInterval)` yield `(∀ α ∈ Icc 0 1, tradeOff P₀ P₁ α ≤ tradeOff Q₀ Q₁ α) ↔ ∃ R : Kernel X Y, IsMarkovKernel R ∧ R ∘ₘ P₀ = Q₀ ∧ R ∘ₘ P₁ = Q₁` for arbitrary `X` and nonempty standard Borel `Y`.
3. **Canonical experiment realizations & concrete witnesses**: `ProbabilityTheory.exists_markovKernel_from_canonicalTradeOffMeasure`, `ProbabilityTheory.exists_markovKernel_to_canonicalTradeOffMeasure`, `ProbabilityTheory.isTradeOffFun_iff_exists_prob`, `ProbabilityTheory.exists_markovKernel_gaussianReal_iff`, and `ProbabilityTheory.exists_markovKernel_bool_dirac_bernoulli_half`.

**Main declarations**

- `ProbabilityTheory.lrRatio`, `ProbabilityTheory.measurable_lrRatio`, `ProbabilityTheory.lrRatio_ae_eq_rnDeriv`, `ProbabilityTheory.tradeOff_map_lrRatio_eq`: canonical likelihood-ratio statistic `dP₁ / d(P₀ + P₁)` on `unitInterval` and exact trade-off sufficiency.
- `ProbabilityTheory.exists_markovKernel_comp_eq_of_tradeOff_le`: general Blackwell dichotomy for arbitrary `X` and nonempty standard Borel `Y`.
- `ProbabilityTheory.exists_markovKernel_from_canonicalTradeOffMeasure`, `ProbabilityTheory.exists_markovKernel_to_canonicalTradeOffMeasure`, `ProbabilityTheory.isTradeOffFun_iff_exists_prob`: canonical experiment realizations.
- `ProbabilityTheory.exists_markovKernel_gaussianReal_iff`, `ProbabilityTheory.exists_markovKernel_bool_dirac_bernoulli_half`: concrete Gaussian and `Bool` Blackwell dichotomy witnesses.

**Sources**: [Dong, Roth & Su 2022](https://doi.org/10.1111/rssb.12454), *Gaussian Differential Privacy*; [Blackwell 1953](https://doi.org/10.1214/aoms/1177729032), *Equivalent Comparisons of Experiments*; [Crémer 1982](https://doi.org/10.1016/0022-0531(82)90040-0), *A simple proof of Blackwell's "comparison of experiments" theorem*; [Torgersen 1991](https://doi.org/10.1017/cbo9780511666353), *Comparison of Statistical Experiments*; [Le Cam 1986](https://doi.org/10.1007/978-1-4612-4946-7), *Asymptotic Methods in Statistical Decision Theory*; [Lehmann 1986](https://doi.org/10.1007/978-1-4757-1923-9), *Testing Statistical Hypotheses*


### Finite-Space Blackwell Dichotomy via Concave Bayes-Risk Decomposition

`PaperLib.Probability.Decision.TradeOff.BlackwellFinite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/TradeOff/BlackwellFinite.lean) · 1 public theorems · 0 definitions · 463 lines

This module establishes the finite-space Blackwell–Le Cam–Torgersen equivalence between pointwise hypothesis-testing trade-off domination and Markov kernel garbling via piecewise-linear concave decomposition of finite-action Bayes risks into hockey-stick divergences:

1. **Piecewise-linear concave decomposition (`concave_piecewise_linear_decomp`)**: every finite pointwise minimum `z ↦ a z * u + b z * v` with nonnegative slopes decomposes as a nonnegative linear term plus a finite nonnegative weighted sum of `min (k j * u) v` terms.
2. **Bayes-risk and hockey-stick reductions (`bayesRisk_bool_eq_ofReal_sum_inf`, `sum_inf_eq_hockeyStickDiv`)**: binary-hypothesis Bayes risks over bounded losses reduce to nonnegative combinations of hockey-stick divergences `hockeyStickDiv`.
3. **Finite-space Blackwell dichotomy (`exists_markovKernel_comp_eq_of_tradeOff_le_finite`)**: combining the hockey-stick trade-off representation with the finite Blackwell–Sherman–Stein theorem yields `(∀ α ∈ [0, 1], tradeOff P₀ P₁ α ≤ tradeOff Q₀ Q₁ α) ↔ ∃ R : Kernel X Y, IsMarkovKernel R ∧ R ∘ₘ P₀ = Q₀ ∧ R ∘ₘ P₁ = Q₁` on finite discrete spaces with `Y` nonempty.

**Main declarations**

- `ProbabilityTheory.exists_markovKernel_comp_eq_of_tradeOff_le_finite`: finite-space Blackwell dichotomy between pointwise trade-off domination and Markov kernel garbling.

**Sources**: [Blackwell 1953](https://doi.org/10.1214/aoms/1177729032), *Equivalent Comparisons of Experiments*; [Crémer 1982](https://doi.org/10.1016/0022-0531(82)90040-0), *A simple proof of Blackwell's "comparison of experiments" theorem*; [Dong, Roth & Su 2022](https://doi.org/10.1111/rssb.12454), *Gaussian Differential Privacy*; [Torgersen 1991](https://doi.org/10.1017/cbo9780511666353), *Comparison of Statistical Experiments*; [Le Cam 1986](https://doi.org/10.1007/978-1-4612-4946-7), *Asymptotic Methods in Statistical Decision Theory*; [Berger 1985](https://doi.org/10.1007/978-1-4757-4286-2), *Statistical Decision Theory and Bayesian Analysis*


### Canonical Unit-Interval Realization and Trade-Off Function Class

`PaperLib.Probability.Decision.TradeOff.Canonical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/TradeOff/Canonical.lean) · 24 public theorems · 5 definitions · 811 lines

Flags: 1 formalization caveat

This module characterizes the class of abstract hypothesis-testing trade-off functions and constructs their canonical probability-measure realizations on `ℝ` against the standard uniform distribution:

1. **Generalized trade-off inverse (`tradeOffInv`)**: `ProbabilityTheory.tradeOffInv`, order/domain calculus, and exact identification of the swapped trade-off function `tradeOffInv (tradeOff P₀ P₁) β = tradeOff P₁ P₀ β`.
2. **Abstract trade-off function class (`IsTradeOffFun`)**: `ProbabilityTheory.IsTradeOffFun` (convex, antitone, continuous on `[0, 1]`, with `0 ≤ f α ≤ 1 - α`), together with `ProbabilityTheory.isTradeOffFun_tradeOff`, `ProbabilityTheory.isTradeOffFun_one_sub_id`, and `ProbabilityTheory.isTradeOffFun_const_zero`.
3. **Canonical Stieltjes realization (`canonicalTradeOffMeasure`)**: `ProbabilityTheory.canonicalTradeOffMeasure`, `ProbabilityTheory.cdf_canonicalTradeOffMeasure`, and Dong–Roth–Su's exact realization theorem `ProbabilityTheory.tradeOff_uniformMeasure_canonicalTradeOffMeasure`.

**Main declarations**

- `ProbabilityTheory.tradeOffInv`: generalized left inverse `f⁻¹(t) = inf {x ∈ [0, 1] | f x ≤ t}`.
- `ProbabilityTheory.IsTradeOffFun`: predicate characterizing abstract trade-off functions on `[0, 1]`.
- `ProbabilityTheory.canonicalTradeOffMeasure`: probability measure on `ℝ` whose CDF on `[0, 1)` equals `1 - f x`.
- `ProbabilityTheory.tradeOff_uniformMeasure_canonicalTradeOffMeasure`: exact realization `tradeOff (uniformMeasure 0 1) (canonicalTradeOffMeasure f) α = f α` on `[0, 1]`.

**Sources**: [Dong, Roth & Su 2022](https://doi.org/10.1111/rssb.12454), *Gaussian Differential Privacy*; [Blackwell 1953](https://doi.org/10.1214/aoms/1177729032), *Equivalent Comparisons of Experiments*; [Reid & Williamson 2009](https://doi.org/10.48550/arxiv.0901.0356), *Information, Divergence and Risk for Binary Experiments*; [Torgersen 1991](https://doi.org/10.1017/cbo9780511666353), *Comparison of Statistical Experiments*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


### Hellinger Transforms, Poisson Thinning/Superposition, and Poisson Trade-Off Ordering

`PaperLib.Probability.Decision.TradeOff.DiscreteFamilies` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/TradeOff/DiscreteFamilies.lean) · 23 public theorems · 3 definitions · 1,301 lines

This module develops the Rényi / Hellinger transform data-processing inequalities for Csiszár $f$-divergences and establishes exact Blackwell–trade-off domination characterizations for the Poisson family (together with closed-form Hellinger transforms for Poisson and Binomial experiments):

1. **Hellinger transform and data processing (`InformationTheory`)**: `InformationTheory.hellingerTransform`, `InformationTheory.hellingerTransform_comp_ge` (for $t \in [0, 1]$), `InformationTheory.hellingerTransform_comp_le` (for $t < 0$ or $t > 1$), closed-form evaluation on Poisson and Binomial experiments, and Hellinger-transform dominance from trade-off dominance via `exists_markovKernel_comp_eq_of_tradeOff_le`.
2. **Poisson thinning, superposition, endpoint slopes, and characterization (`ProbabilityTheory`)**: `ProbabilityTheory.poissonThinningKernel`, `ProbabilityTheory.poissonSuperpositionKernel`, their actions on `poissonMeasure`, exact linear tails near `0` and `1`, all four boundary slope limits, and the full equivalence between Poisson trade-off ordering, thinning-plus-superposition garbling, and the ratio/mean-gap characterization.

**Main declarations**

- `InformationTheory.hellingerTransform`, `InformationTheory.hellingerTransform_comp_ge`, `InformationTheory.hellingerTransform_comp_le`, `InformationTheory.hellingerTransform_poissonMeasure`, `InformationTheory.hellingerTransform_poissonMeasure_le_of_tradeOff_le`, `InformationTheory.hellingerTransform_binomial`: Hellinger transform and DPI inequalities.
- `ProbabilityTheory.poissonThinningKernel`, `ProbabilityTheory.poissonThinningKernel_comp_poissonMeasure`, `ProbabilityTheory.poissonSuperpositionKernel`, `ProbabilityTheory.poissonSuperpositionKernel_comp_poissonMeasure`, `ProbabilityTheory.tradeOff_poissonMeasure_le_iff`, `ProbabilityTheory.tradeOff_poissonMeasure_le_iff_ratio`: Poisson kernels and ordering.

**Sources**: [Dong, Roth & Su 2022](https://doi.org/10.1111/rssb.12454), *Gaussian Differential Privacy*; [Le Cam 1996](https://doi.org/10.1214/lnms/1215453569), *Comparison of experiments---a short review*; [Guntuboyina 2011](https://doi.org/10.1109/tit.2011.2110791), *Lower Bounds for the Minimax Risk Using f-Divergences, and Applications*; [Torgersen 1991](https://doi.org/10.1017/cbo9780511666353), *Comparison of Statistical Experiments*; [Le Cam 1986](https://doi.org/10.1007/978-1-4612-4946-7), *Asymptotic Methods in Statistical Decision Theory*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Divergence Data Processing and Canonical Trade-Off Factorization

`PaperLib.Probability.Decision.TradeOff.DivergenceDPI` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/TradeOff/DivergenceDPI.lean) · 7 public theorems · 1 definitions · 261 lines

This module proves that every Csiszár $f$-divergence (including total variation and Kullback–Leibler divergence) factors universally through the Neyman–Pearson trade-off curve `tradeOff P₀ P₁` on arbitrary measurable spaces, and is therefore antitone under pointwise trade-off domination without any standard Borel hypothesis on the sample spaces:

1. **Total-variation monotonicity (`tvDist_le_of_tradeOff_le`)**: via the variational representation `tvDist P₀ P₁ = 2 * sSup ((fun α ↦ 1 - α - tradeOff P₀ P₁ α) '' Icc 0 1)`.
2. **Likelihood-ratio sufficiency for $f$-divergences (`fDiv_map_lrRatio_eq`)**: pushing `(P₀, P₁)` forward along `lrRatio P₀ P₁ : X → unitInterval` preserves `InformationTheory.fDiv f P₀ P₁` identically on arbitrary measurable spaces.
3. **Canonical DPI functional & universal factorization**: `InformationTheory.fDiv f P₀ P₁ = dpiFunctional f (tradeOff P₀ P₁)`, yielding `dpiFunctional_antitone_of_le`, `fDiv_le_of_tradeOff_le`, and `klDiv_le_of_tradeOff_le`.

**Main declarations**

- `ProbabilityTheory.tvDist_le_of_tradeOff_le`: total variation decreases under trade-off domination.
- `ProbabilityTheory.fDiv_map_lrRatio_eq`: `lrRatio P₀ P₁` preserves Csiszár $f$-divergences.
- `ProbabilityTheory.dpiFunctional`, `ProbabilityTheory.dpiFunctional_def`: canonical $f$-divergence functional on trade-off curves.
- `ProbabilityTheory.fDiv_eq_dpiFunctional_tradeOff`: universal factorization of `fDiv` through `tradeOff P₀ P₁`.
- `ProbabilityTheory.dpiFunctional_antitone_of_le`, `ProbabilityTheory.fDiv_le_of_tradeOff_le`, `ProbabilityTheory.klDiv_le_of_tradeOff_le`: universal divergence data-processing inequalities under trade-off domination.

**Sources**: [Dong, Roth & Su 2022](https://doi.org/10.1111/rssb.12454), *Gaussian Differential Privacy*; [Reid & Williamson 2009](https://doi.org/10.48550/arxiv.0901.0356), *Information, Divergence and Risk for Binary Experiments*; [Nguyen, Wainwright & Jordan 2010](https://doi.org/10.1109/tit.2010.2068870), *Estimating Divergence Functionals and the Likelihood Ratio by Convex Risk Minimization*; [Guntuboyina 2011](https://doi.org/10.1109/tit.2011.2110791), *Lower Bounds for the Minimax Risk Using f-Divergences, and Applications*; [Torgersen 1991](https://doi.org/10.1017/cbo9780511666353), *Comparison of Statistical Experiments*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Han 2003](https://doi.org/10.1007/978-3-662-12066-8), *Information-Spectrum Methods in Information Theory*


### Gaussian Differential Privacy ($f$-DP) and Trade-Off Domination

`PaperLib.Probability.Decision.TradeOff.GaussianDP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/TradeOff/GaussianDP.lean) · 34 public theorems · 3 definitions · 837 lines

This module develops Dong, Roth, and Su's $f$-differential privacy (`IsTradeOffPrivate`), Gaussian differential privacy (`gaussianTradeOff`, `IsGaussianDP`), closed-form Gaussian trade-off evaluation, the Gaussian-to-Gaussian-tail calculus, $f$-DP post-processing, and dominating-pair characterization:

1. **Trade-off function dominance and $f$-differential privacy**: `ProbabilityTheory.IsTradeOffPrivate`, `ProbabilityTheory.IsTradeOffPrivate.mono`, `ProbabilityTheory.IsTradeOffPrivate.postProcess`, `ProbabilityTheory.IsTradeOffPrivate.map`, and `ProbabilityTheory.IsTradeOffPrivate.tvDist_le`.
2. **Gaussian trade-off function $G_\mu(\alpha) = \Phi(\Phi^{-1}(1 - \alpha) - \mu)$**: `ProbabilityTheory.gaussianTradeOff` (using `cdf (gaussianReal 0 1)` and `ProbabilityTheory.stdNormalQuantile` from `PaperLib.Probability.Cdf.QuantileConvergence`), `ProbabilityTheory.gaussianTradeOff_zero`, `ProbabilityTheory.gaussianTradeOff_zero_level`, `ProbabilityTheory.gaussianTradeOff_one`, `ProbabilityTheory.antitoneOn_gaussianTradeOff`, `ProbabilityTheory.convexOn_gaussianTradeOff`, `ProbabilityTheory.continuousOn_gaussianTradeOff`, `ProbabilityTheory.gaussianTradeOff_comp_self`, and `ProbabilityTheory.gaussianTradeOff_le_iff`.
3. **Exact Gaussian experiment trade-off identity**: `ProbabilityTheory.tradeOff_gaussianReal_eq_gaussianTradeOff` proving that for any `μ₁, μ₂ : ℝ` and `σ > 0`, `tradeOff (gaussianReal μ₁ σ^2) (gaussianReal μ₂ σ^2) α = gaussianTradeOff (|μ₁ - μ₂| / σ) α` for all `α ∈ [0, 1]`.
4. **Gaussian differential privacy (`μ`-GDP) and mechanism closure**: `ProbabilityTheory.IsGaussianDP`, `ProbabilityTheory.isGaussianDP_gaussianMechanism`, `ProbabilityTheory.isGaussianDP_mono`, `ProbabilityTheory.isGaussianDP_postProcess`, and `ProbabilityTheory.exists_not_isGaussianDP_bool`.

**Main declarations**

- `ProbabilityTheory.IsTradeOffPrivate`: a randomized mechanism `M` is $f$-differentially private with respect to an adjacency relation `Adj` if `f ≤ tradeOff (M D) (M D')` on `[0, 1]` whenever `Adj D D'`.
- `ProbabilityTheory.gaussianTradeOff`: the Gaussian trade-off function $G_\mu(\alpha)$.
- `ProbabilityTheory.IsGaussianDP`: $\mu$-Gaussian differential privacy (`IsTradeOffPrivate` for `gaussianTradeOff μ`).
- `ProbabilityTheory.tradeOff_gaussianReal_eq_gaussianTradeOff`: exact Gaussian trade-off theorem.
- `ProbabilityTheory.isGaussianDP_gaussianMechanism`: sensitivity-scaled Gaussian mechanism satisfies `(Δ / σ)`-GDP.

**Sources**: [Dong, Roth & Su 2022](https://doi.org/10.1111/rssb.12454), *Gaussian Differential Privacy*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*


### Symmetric Log-Concave Location-Shift Trade-Off Theory and Laplace Instantiation

`PaperLib.Probability.Decision.TradeOff.LocationShift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/TradeOff/LocationShift.lean) · 27 public theorems · 2 definitions · 654 lines

Exact Neyman–Pearson hypothesis-testing trade-off curve for 1D symmetric, everywhere strictly positive, log-concave location families on `ℝ` and its closed-form Laplace instantiation:

1. **Log-concavity and monotone likelihood ratio**: concavity of `Real.log ∘ φ`, continuity of `φ`, antitonicity on `[0, ∞)`, and monotonicity of `x ↦ φ (x - t₂) / φ (x - t₁)` for `t₁ ≤ t₂`.
2. **Measure, CDF, symmetry, pushforward, and quantile regularity**: probability/atomless structure, continuity and strict monotonicity of `cdf μ`, `cdf μ (-x) = 1 - cdf μ x`, translation density `μ.map (· + t)`, and `μ.quantile u = -μ.quantile (1 - u)` on `(0, 1)`.
3. **Exact location-shift trade-off formula, symmetry, and domination ordering**: `PaperLib.ProbabilityTheory.tradeOff_map_add_const_eq_of_isLogConcaveDensity`, piecewise `[0, 1]` formula `PaperLib.ProbabilityTheory.tradeOff_map_add_const_eq_ite_of_isLogConcaveDensity`, continuity on `[0, 1]`, `ProbabilityTheory.IsSymmetricTradeOff`, and exact domination equivalence `|s₂ - s₁| ≤ |t₂ - t₁|`.
4. **Laplace instantiation**: `PaperLib.ProbabilityTheory.isLogConcaveDensity_laplacePDFReal`, `PaperLib.ProbabilityTheory.laplaceTradeOff`, closed-form piecewise exponential `PaperLib.ProbabilityTheory.tradeOff_laplaceMeasure_eq`, `PaperLib.ProbabilityTheory.tradeOff_laplaceMeasure_le_iff`, and `PaperLib.ProbabilityTheory.isTradeOffPrivate_laplaceMechanism`.

**Main definitions**

- `PaperLib.ProbabilityTheory.laplaceTradeOff`: closed-form Laplace trade-off curve $F_c(\alpha)$.

**Main results**

- `PaperLib.ProbabilityTheory.concaveOn_log_of_isLogConcaveDensity`, `PaperLib.ProbabilityTheory.continuous_of_isLogConcaveDensity`, `PaperLib.ProbabilityTheory.antitoneOn_Ici_of_isLogConcaveDensity`, `PaperLib.ProbabilityTheory.monotone_likelihoodRatio_of_isLogConcaveDensity`.
- `PaperLib.ProbabilityTheory.tradeOff_map_add_const_eq_of_isLogConcaveDensity`, `PaperLib.ProbabilityTheory.tradeOff_map_add_const_eq_ite_of_isLogConcaveDensity`, `PaperLib.ProbabilityTheory.isSymmetricTradeOff_map_add_const_of_isLogConcaveDensity`, `PaperLib.ProbabilityTheory.tradeOff_map_add_const_le_iff_of_isLogConcaveDensity`.
- `PaperLib.ProbabilityTheory.isLogConcaveDensity_laplacePDFReal`, `PaperLib.ProbabilityTheory.tradeOff_laplaceMeasure_eq`, `PaperLib.ProbabilityTheory.tradeOff_laplaceMeasure_le_iff`, `PaperLib.ProbabilityTheory.isTradeOffPrivate_laplaceMechanism`.

**Sources**: [Dong, Roth & Su 2022](https://doi.org/10.1111/rssb.12454), *Gaussian Differential Privacy*


### Tensor Product of Hypothesis-Testing Trade-Off Functions and Gaussian Composition

`PaperLib.Probability.Decision.TradeOff.Tensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/TradeOff/Tensor.lean) · 28 public theorems · 1 definitions · 708 lines

This module develops the canonical tensor product `ProbabilityTheory.tradeOffTensor` ($f \otimes g$) of hypothesis-testing trade-off functions on `[0, 1]`, universal product-experiment monotonicity on arbitrary measurable spaces without standard Borel assumptions, the algebraic and order laws of `tradeOffTensor`, and Euclidean $\ell_2$ composition for Gaussian trade-off curves and finite product Gaussian experiments:

1. **Neyman–Fisher density factorization & universal product monotonicity**: `ProbabilityTheory.tradeOff_map_eq_of_withDensity_factor`, `ProbabilityTheory.tradeOff_map_lrRatio_prod_eq`, `ProbabilityTheory.tradeOff_le_tradeOff_parallelComp_prod`, `ProbabilityTheory.tradeOff_prod_mono`, `ProbabilityTheory.tradeOff_prod_eq_of_tradeOff_eq`, `ProbabilityTheory.tradeOff_prod_comm`, `ProbabilityTheory.tradeOff_prod_self_right`, and `ProbabilityTheory.tradeOff_prod_self_left`.
2. **Canonical tensor product (`tradeOffTensor`)**: `ProbabilityTheory.tradeOffTensor`, `ProbabilityTheory.isTradeOffFun_tradeOffTensor`, `ProbabilityTheory.tradeOff_prod_eq_tradeOffTensor`, `ProbabilityTheory.IsTradeOffFun.congr`, `ProbabilityTheory.isTradeOffFun_tradeOffInv`, `ProbabilityTheory.tradeOffTensor_congr_on`, `ProbabilityTheory.tradeOffTensor_comm`, `ProbabilityTheory.tradeOffTensor_assoc`, `ProbabilityTheory.tradeOffTensor_id_right`, `ProbabilityTheory.tradeOffTensor_id_left`, `ProbabilityTheory.tradeOffInv_tradeOffTensor`, `ProbabilityTheory.tradeOffTensor_mono`, and `ProbabilityTheory.IsTradeOffPrivate.prod`.
3. **Gaussian tensor law & finite-product `Measure.pi` evaluation**: `ProbabilityTheory.isTradeOffFun_gaussianTradeOff`, `ProbabilityTheory.tradeOff_prod_gaussianReal_zero_one`, `ProbabilityTheory.tradeOffTensor_gaussianTradeOff`, `ProbabilityTheory.IsGaussianDP.prod`, `ProbabilityTheory.tradeOff_pi_succ`, `ProbabilityTheory.tradeOff_pi_gaussianReal_eq_gaussianTradeOff`, and `ProbabilityTheory.tradeOff_pi_gaussianReal_one_eq_gaussianTradeOff`.

**Main declarations**

- `ProbabilityTheory.tradeOff_map_eq_of_withDensity_factor`: Neyman–Fisher factorization sufficiency.
- `ProbabilityTheory.tradeOff_prod_mono`, `ProbabilityTheory.tradeOff_prod_eq_of_tradeOff_eq`: universal product monotonicity and equivalence invariance on arbitrary measurable spaces.
- `ProbabilityTheory.tradeOffTensor`, `ProbabilityTheory.tradeOff_prod_eq_tradeOffTensor`: canonical tensor product $f \otimes g$ and product experiment evaluation.
- `ProbabilityTheory.tradeOffTensor_gaussianTradeOff`, `ProbabilityTheory.tradeOff_pi_gaussianReal_eq_gaussianTradeOff`: Euclidean $\ell_2$ composition of Gaussian trade-off curves and finite-product Gaussian experiments.

**Sources**: [Dong, Roth & Su 2022](https://doi.org/10.1111/rssb.12454), *Gaussian Differential Privacy*; [Torgersen 1991](https://doi.org/10.1017/cbo9780511666353), *Comparison of Statistical Experiments*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Extended-Real Value-at-Risk

`PaperLib.Probability.Decision.VaRDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/VaRDecomposition.lean) · 36 public theorems · 2 definitions · 485 lines

Flags: 2 formalization caveats

This module develops extended-real Value-at-Risk (upper quantile in `EReal`), the risk-level budget set $\mathcal{Z}_\alpha(\nu)$, the Value-at-Risk Decomposition Theorem under regular conditional distributions and Markov kernels, the Conditional VaR Inequality, right-continuity of upper semicontinuous monotone maps, and the Quantile Transform Lemma for $\mathcal{U}(E \times [0, 1])$.

**Main declarations**

- `ProbabilityTheory.rvERealVaR`, `ProbabilityTheory.erealVaR`, `coe_le_rvERealVaR_iff`, `rvERealVaR_zero`, `erealVaR_eq_upperQuantile`, `abs_toReal_rvERealVaR_sub_le`: extended-real Value-at-Risk, Galois characterization, essential-infimum identity, `Measure.upperQuantile` bridge, and 1-Lipschitz continuity. Conditional VaR Inequality.
- `ProbabilityTheory.continuousWithinAt_Ici_of_upperSemicontinuous_monotone`: upper semicontinuity and monotonicity imply right-continuity. quantile family class $\mathcal{U}(E \times [0, 1])$ and the Quantile Transform Lemma.

**Sources**: [Rockafellar & Uryasev 2013](https://doi.org/10.1016/j.sorms.2013.03.001), *The fundamental risk quadrangle in risk management, optimization and statistical estimation*; [Shapiro 2012](https://doi.org/10.1287/moor.1120.0563), *On Kusuoka Representation of Law Invariant Risk Measures*; [Acerbi, Nordio & Sirtori 2001](https://doi.org/10.48550/arxiv.cond-mat/0102304), *Expected Shortfall as a Tool for Financial Risk Management*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


### Value of Information, Bayesian Posterior Martingales, and Decision Regions

`PaperLib.Probability.Decision.ValueOfInformation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/ValueOfInformation.lean) · 101 public theorems · 26 definitions · 1,480 lines

Flags: 1 formalization caveat

This module develops the finite Bayesian Value of Information framework on discrete state, observation, and action spaces:

1. **Observation channels**: finite state-to-observation Markov transition matrices `PaperLib.ProbabilityTheory.ObsChannel`, including deterministic channels (`PaperLib.ProbabilityTheory.ObsChannel.deterministic`), uninformative constant-output channels (`PaperLib.ProbabilityTheory.ObsChannel.uninformative`), conditionally independent product channels (`PaperLib.ProbabilityTheory.ObsChannel.prod`, `PaperLib.ProbabilityTheory.ObsChannel.IsCondIndep`), coordinate marginals (`PaperLib.ProbabilityTheory.ObsChannel.fst`, `PaperLib.ProbabilityTheory.ObsChannel.snd`), and realization as Mathlib Markov kernels (`PaperLib.ProbabilityTheory.ObsChannel.toKernel`).
2. **Marginals, Bayesian posteriors, and martingale identity**: prior-induced marginal observation probabilities `PaperLib.ProbabilityTheory.marginalProb`, discrete Bayesian posteriors `PaperLib.ProbabilityTheory.discretePosterior`, totalized posteriors `PaperLib.ProbabilityTheory.totalPosterior` (falling back to the prior on zero-probability outcomes), posterior expectation `PaperLib.ProbabilityTheory.expectedPost`, and the Bayesian posterior martingale identity `PaperLib.ProbabilityTheory.sum_marginalProb_smul_totalPosterior_eq`.
3. **Subgradient Bregman divergence and Jensen gap**: the Euclidean belief pairing `PaperLib.ProbabilityTheory.beliefPairing`, subgradient Bregman divergence `PaperLib.ProbabilityTheory.bregmanDiv` with nonnegativity from `TauCeti.subdifferential`, the Jensen gap `PaperLib.ProbabilityTheory.jensenGap`, the Bregman–Jensen martingale identity `PaperLib.ProbabilityTheory.expectedBregmanDiv_eq_jensenGap`, and convex, affine, and strictly convex Jensen theorems.
4. **Decision problems, decision regions, regret, and Value of Information**: linear expected reward `PaperLib.ProbabilityTheory.expectedReward`, optimal value `PaperLib.ProbabilityTheory.optimalValue` (convexity, subdifferentials, and piecewise-affine / PL structure via `TauCeti.IsPiecewiseAffineOn` and `TauCeti.IsPLOn`), convex polyhedral and compact decision regions `PaperLib.ProbabilityTheory.decisionRegion` and `PaperLib.ProbabilityTheory.interiorDecisionRegion`, expected regret `PaperLib.ProbabilityTheory.regret` identified with the optimal-value Bregman divergence `PaperLib.ProbabilityTheory.bregmanDiv_optimalValue_eq_regret`, Value of Information `PaperLib.ProbabilityTheory.valueOfInfo` (nonnegativity, single-region vanishing, marginal data processing `PaperLib.ProbabilityTheory.valueOfInfo_comp_fst_le` and `PaperLib.ProbabilityTheory.valueOfInfo_comp_snd_le`, and exact equivalence with Mathlib's `ProbabilityTheory.riskIncrease`).
5. **Nontrivial `Fin 2` witnesses**: binary symmetric observation channels `PaperLib.ProbabilityTheory.binarySignalChannel` and matching rewards `PaperLib.ProbabilityTheory.binarySignalReward` with strictly positive Value of Information `PaperLib.ProbabilityTheory.valueOfInfo_binarySignal_pos`, contrasted with zero Value of Information for uninformative channels (`PaperLib.ProbabilityTheory.valueOfInfo_uninformative_eq_zero`).

**Main declarations**

- `PaperLib.ProbabilityTheory.ObsChannel`, `PaperLib.ProbabilityTheory.ObsChannel.deterministic`, `PaperLib.ProbabilityTheory.ObsChannel.uninformative`, `PaperLib.ProbabilityTheory.ObsChannel.prod`, `PaperLib.ProbabilityTheory.ObsChannel.fst`, `PaperLib.ProbabilityTheory.ObsChannel.snd`, `PaperLib.ProbabilityTheory.ObsChannel.IsCondIndep`, `PaperLib.ProbabilityTheory.ObsChannel.toKernel`, `PaperLib.ProbabilityTheory.ObsChannel.isMarkovKernel_toKernel`.
- `PaperLib.ProbabilityTheory.marginalProb`, `PaperLib.ProbabilityTheory.discretePosterior`, `PaperLib.ProbabilityTheory.totalPosterior`, `PaperLib.ProbabilityTheory.expectedPost`, `PaperLib.ProbabilityTheory.sum_marginalProb_mul_totalPosterior_eq`, `PaperLib.ProbabilityTheory.sum_marginalProb_smul_totalPosterior_eq`.
- `PaperLib.ProbabilityTheory.beliefPairing`, `PaperLib.ProbabilityTheory.bregmanDiv`, `PaperLib.ProbabilityTheory.bregmanDiv_nonneg_of_mem_subdifferential`, `PaperLib.ProbabilityTheory.bregmanDiv_nonneg_of_mem_subdifferential_on`, `PaperLib.ProbabilityTheory.jensenGap`, `PaperLib.ProbabilityTheory.expectedBregmanDiv`, `PaperLib.ProbabilityTheory.expectedBregmanDiv_eq_jensenGap`, `PaperLib.ProbabilityTheory.jensenGap_nonneg_of_convexOn`, `PaperLib.ProbabilityTheory.jensenGap_eq_zero_of_affineOn`, `PaperLib.ProbabilityTheory.jensenGap_pos_of_strictConvexOn`.
- `PaperLib.ProbabilityTheory.expectedReward`, `PaperLib.ProbabilityTheory.optimalValue`, `PaperLib.ProbabilityTheory.decisionRegion`, `PaperLib.ProbabilityTheory.interiorDecisionRegion`, `PaperLib.ProbabilityTheory.isConvexPolyhedron_decisionRegion`, `PaperLib.ProbabilityTheory.convex_decisionRegion`, `PaperLib.ProbabilityTheory.isClosed_decisionRegion`, `PaperLib.ProbabilityTheory.isCompact_decisionRegion`, `PaperLib.ProbabilityTheory.convexOn_optimalValue`, `PaperLib.ProbabilityTheory.expectedReward_mem_subdifferential_optimalValue`, `PaperLib.ProbabilityTheory.expectedReward_mem_subdifferential_optimalValue_of_mem`, `PaperLib.ProbabilityTheory.nonempty_subdifferential_optimalValue`, `PaperLib.ProbabilityTheory.isPiecewiseAffineOn_optimalValue`, `PaperLib.ProbabilityTheory.isPLOn_optimalValue`, `PaperLib.ProbabilityTheory.regret`, `PaperLib.ProbabilityTheory.bregmanDiv_optimalValue_eq_regret`, `PaperLib.ProbabilityTheory.bregmanDiv_optimalValue_eq_regret_of_mem`, `PaperLib.ProbabilityTheory.valueOfInfo`, `PaperLib.ProbabilityTheory.valueOfInfo_eq_expectedPost_regret`, `PaperLib.ProbabilityTheory.valueOfInfo_nonneg`, `PaperLib.ProbabilityTheory.valueOfInfo_eq_zero_of_forall_mem_decisionRegion`, `PaperLib.ProbabilityTheory.valueOfInfo_comp_fst_le`, `PaperLib.ProbabilityTheory.valueOfInfo_comp_snd_le`, `PaperLib.ProbabilityTheory.ofReal_valueOfInfo_eq_riskIncrease`.
- `PaperLib.ProbabilityTheory.binarySignalChannel`, `PaperLib.ProbabilityTheory.binarySignalReward`, `PaperLib.ProbabilityTheory.valueOfInfo_binarySignal_pos`, `PaperLib.ProbabilityTheory.exists_valueOfInfo_pos_fin_two`, `PaperLib.ProbabilityTheory.valueOfInfo_uninformative_eq_zero`.

**Literature-linked results**

- *theorem, close match* — Blackwell-DeGroot nonnegativity and data-processing monotonicity of value of information, Bregman-regret identities, and polyhedral decision-region convexity. (101 declarations; DeGroot 1962; Blackwell 1953; Gneiting & Raftery 2007)

**Sources**: [Berger 1985](https://doi.org/10.1007/978-1-4757-4286-2), *Statistical Decision Theory and Bayesian Analysis*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [DeGroot 1962](https://doi.org/10.1214/aoms/1177704567), *Uncertainty, Information, and Sequential Experiments*; [Blackwell 1953](https://doi.org/10.1214/aoms/1177729032), *Equivalent Comparisons of Experiments*; [Gneiting & Raftery 2007](https://doi.org/10.1198/016214506000001437), *Strictly Proper Scoring Rules, Prediction, and Estimation*


### Weak Sequential Compactness of Randomized Hypothesis Tests

`PaperLib.Probability.Decision.WeakCompactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/WeakCompactness.lean) · 7 public theorems · 0 definitions · 513 lines

This module formalizes the weak sequential compactness theorem for randomized hypothesis tests on arbitrary $\sigma$-finite measure spaces (Lehmann and Romano, *Testing Statistical Hypotheses*, 2005): every sequence $(\varphi_n)_{n \in \mathbb{N}}$ of randomized tests $\varphi_n : X \to [0, 1]$ on a $\sigma$-finite measure space $(X, \mathcal{F}, \mu)$ admits a strictly increasing subsequence $(\sigma(j))_{j \in \mathbb{N}}$ and a limiting randomized test $\varphi^* : X \to [0, 1]$ such that $$\int_X \varphi_{\sigma(j)}(x)\,\eta(x)\,d\mu(x) \longrightarrow \int_X \varphi^*(x)\,\eta(x)\,d\mu(x) \qquad (j \to \infty)$$ for every $\mu$-integrable function $\eta : X \to \mathbb{R}$, without any topological or countability hypothesis on the measurable space $(X, \mathcal{F})$.

**Main declarations**

- `ProbabilityTheory.exists_subseq_isRandomizedTest_tendsto_integral_mul`: weak sequential compactness of randomized tests against all functions in $L^1(\mu)$ for any $\sigma$-finite measure $\mu$.
- `ProbabilityTheory.exists_subseq_isRandomizedTest_tendsto_testPower_withDensity`: sequential power compactness across all density measures $\mu.\mathrm{withDensity}(\mathrm{ofReal} \circ f)$ with nonnegative $\mu$-integrable densities $f$.
- `ProbabilityTheory.exists_subseq_isRandomizedTest_tendsto_testPower_of_ac`: sequential power compactness across all finite measures $P \ll \mu$.
- `ProbabilityTheory.exists_not_tendsto_alternating_test_and_exists_subseq`, `ProbabilityTheory.tendsto_integral_mul_indicator_singleton_count`, `ProbabilityTheory.not_exists_subseq_tendsto_integral_natCast_dirac`, `ProbabilityTheory.not_exists_subseq_tendsto_integral_indicator_count_of_bounded`: concrete examples and counterexamples illustrating oscillation without pointwise convergence, escape to infinity on $(\mathbb{N}, \mathrm{count})$, necessity of the $[0, 1]$ upper bound, and necessity of $\mu$-integrability of $\eta$.

**Sources**: [Neyman & Pearson 1933](https://doi.org/10.1098/rsta.1933.0009), *IX. On the problem of the most efficient tests of statistical hypotheses*; [Föllmer & Penner 2006](https://doi.org/10.1524/stnd.2006.24.1.61), *Convex risk measures and the dynamics of their penalty functions*; [Biagini & Frittelli 2009](https://doi.org/10.1007/978-3-642-02608-9_1), *On the Extension of the Namioka-Klee Theorem and on the Fatou Property for Risk Measures*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


### Weak-* Compactness and Representation of Randomized Tests on `σ`-Finite Spaces

`PaperLib.Probability.Decision.WeakStarCompact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/WeakStarCompact.lean) · 26 public theorems · 4 definitions · 628 lines

This module formalizes the weak-* topological compactness and `L^∞` dual representation of the space of randomized hypothesis tests on an arbitrary `σ`-finite measure space `(X, ν)` (Lehmann and Romano, *Testing Statistical Hypotheses*, Appendix A.5; Rüschendorf, *Mathematische Statistik*, Theorems 6.1.4–6.1.5).

**Main declarations**

- `ProbabilityTheory.weakTestSet`: the weak-* test set `{T ∈ WeakDual ℝ (Lp ℝ 1 ν) | ∀ h ≥ 0, 0 ≤ T h ≤ ∫ h ∂ν}`.
- `ProbabilityTheory.isClosed_weakTestSet`, `ProbabilityTheory.convex_weakTestSet`, `ProbabilityTheory.norm_le_one_of_mem_weakTestSet`, `ProbabilityTheory.isCompact_weakTestSet`: convexity, norm-1 boundedness, weak-* closedness, and weak-* compactness of `weakTestSet ν`.
- `ProbabilityTheory.toWeakTest`, `ProbabilityTheory.toWeakTest_apply`, `ProbabilityTheory.toWeakTest_mem_weakTestSet`: embedding randomized tests into `weakTestSet ν`.
- `ProbabilityTheory.exists_isRandomizedTest_of_mem_weakTestSet`: surjectivity of the integral pairing from `IsRandomizedTest` onto `weakTestSet ν` for `σ`-finite measures.
- `ProbabilityTheory.weakLevelTestSet`, `ProbabilityTheory.isCompact_weakLevelTestSet`, `ProbabilityTheory.convex_weakLevelTestSet`, `ProbabilityTheory.exists_isRandomizedTest_max_sInf_weakLevelTestSet`: weak-* compactness of level-`α` test sets and existence of maximin tests over indexed families of integrable functions.

**Sources**: [Neyman & Pearson 1933](https://doi.org/10.1098/rsta.1933.0009), *IX. On the problem of the most efficient tests of statistical hypotheses*; [Föllmer & Penner 2006](https://doi.org/10.1524/stnd.2006.24.1.61), *Convex risk measures and the dynamics of their penalty functions*; [Biagini & Frittelli 2009](https://doi.org/10.1007/978-3-642-02608-9_1), *On the Extension of the Namioka-Klee Theorem and on the Fatou Property for Risk Measures*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


### Weighted Risk Capital Allocation and the Weighted Insurance Pricing Model

`PaperLib.Probability.Decision.WeightedPricing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/WeightedPricing.lean) · 24 public theorems · 2 definitions · 572 lines

This module develops weighted risk capital allocation rules and the Furman–Zitikis Weighted Insurance Pricing Model ($\mathrm{WIPM}$) identity under standard Lean axioms. Given a weight function $w : \mathbb{R} \to \mathbb{R}$ and an aggregate portfolio risk $S$, the weighted allocation of an individual risk $X$ is $\Pi_w(X, S) = \mathbb{E}[X w(S)] / \mathbb{E}[w(S)]$, and the associated weighted aggregate risk measure is $\pi_w(S) = \Pi_w(S, S)$.

**Main declarations**

- `ProbabilityTheory.weightedAllocation`, `ProbabilityTheory.weightedAggregateRisk`: weighted risk capital allocation $\Pi_w(X, S)$ and weighted aggregate risk measure $\pi_w(S)$.
- `ProbabilityTheory.weightedAllocation_self`, `ProbabilityTheory.weightedAllocation_add`, `ProbabilityTheory.weightedAllocation_const_mul`, `ProbabilityTheory.weightedAllocation_smul`, `ProbabilityTheory.weightedAllocation_const`, `ProbabilityTheory.weightedAllocation_add_const`, `ProbabilityTheory.weightedAllocation_indicator_Ioi`: algebraic calculus and conditional tail-expectation reduction for upper-tail indicator weights.
- `ProbabilityTheory.integral_mul_comp_eq_of_condExp_eq_affine`, `ProbabilityTheory.integral_eq_of_condExp_eq_affine`, `ProbabilityTheory.weightedAllocation_eq_of_condExp_eq_affine`, `ProbabilityTheory.weightedAllocation_eq_of_condExp_eq_affine_of_monotone`, `ProbabilityTheory.weightedAllocation_eq_of_condExp_eq_affine_of_bdd`, `ProbabilityTheory.integral_indicator_Ioi_eq_of_condExp_eq_affine`, `ProbabilityTheory.setIntegral_Ioi_eq_of_condExp_eq_affine`, `ProbabilityTheory.weightedAllocation_indicator_Ioi_eq_of_condExp_eq_affine`, `ProbabilityTheory.integral_cond_Ioi_eq_of_condExp_eq_affine`: Furman–Zitikis $\mathrm{WIPM}$ identities for general, monotone, bounded, and upper-tail indicator weights.
- `ProbabilityTheory.exists_wipm_affine_witness`, `ProbabilityTheory.exists_not_condExp_eq_affine_and_wipm_ne`, `ProbabilityTheory.exists_wipm_ne_of_integral_weight_eq_zero`: positive non-vacuity and negative/sharpness witnesses on $(\mathbb{R}, \mathrm{Unif}(0, 1))$.

**Sources**: [Wang, Wei & Willmot 2018](https://doi.org/10.1287/moor.2019.1020), *Characterization, Robustness and Aggregation of Signed Choquet Integrals*; [Cai, Einmahl, de Haan & Zhou 2014](https://doi.org/10.1111/rssb.12069), *Estimation of the Marginal Expected Shortfall: the Mean When a Related Variable is Extreme*; [Delbaen 2000](https://doi.org/10.1007/bf02809088), *Coherent risk measures*; [Riedel 2004](https://doi.org/10.1016/j.spa.2004.03.004), *Dynamic coherent risk measures*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Shiryaev 1996](https://doi.org/10.1007/978-1-4757-2539-1), *Probability*


