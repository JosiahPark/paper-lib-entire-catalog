# Decision — Admissibility – LowerCvar

Area `PaperLib.Probability.Decision` of DeepMind's PaperLib: 194 modules, 7,913 public theorems, 1,563 definitions. This file is part 1 of 3 (59 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Admissibility/Basic` | 66 | Statistical Risk Dominance, Admissibility, and Minimax Duality |
| `Admissibility/Blyth` | 8 | Blyth's Limiting-Bayes Admissibility and Total-Variation Risk Continuity |
| `Admissibility/RaoBlackwell` | 7 | Banach-Space Convex and Hilbert-Space Pythagorean Rao–Blackwellization |
| `AtomFreeRisk` | 23 | Atom-Free Random Variables, Tail Conditional Expectation, and Convexity Transfer |
| `AumannAgreement` | 38 | Aumann's Agreement Theorem on Finite Probability Spaces |
| `BanditsWithKnapsacks/ConfidenceRadius` | 41 | Confidence Radii, Empirical Means, and UCB/LCB Estimates for Bandits with Knapsacks |
| `BanditsWithKnapsacks/LinearRelaxation` | 44 | Linear Programming Relaxation for Bandits with Knapsacks under Time-Varying Demand |
| `BanditsWithKnapsacks/OnlineAdviceUCB` | 32 | Online-Advice UCB Primal-Dual Scores and Scale-Free AdaHedge Updates |
| `BanditsWithKnapsacks/OnlineDynamics` | 49 | Online Dynamics, Stopping Time, and Offline Optimum for Bandits with Knapsacks |
| `BayesClassification` | 27 | Binary Bayes Classification and Measure-Theoretic Optimal Partitions |
| `BeliefFunction/Basic` | 103 | Belief Functions, Credal Cores, Choquet Expectations, and Dempster Mass Allocations |
| `BeliefFunction/Qualitative` | 78 | Qualitative Uncertainty Orderings and Finite Representations |
| `BeliefFunction/QualitativeCounterexamples` | 3 | Infinite Sharpness Counterexamples for Qualitative Uncertainty Orderings |
| `BlackwellComparison` | 54 | Blackwell Sufficiency, Garbling Kernels, and Comparison of Statistical Experiments |
| `BlackwellStandardBorel` | 47 | Blackwell–Sherman–Stein Equivalence on Standard Borel Spaces |
| `BoundedRiskMeasure` | 21 | Bounded Risk Localization and Dual Density Representation of Expected Shortfall |
| `Capacity/Ambiguity` | 41 | Parametric Ambiguity Envelopes and Core Identifications |
| `Capacity/Basic` | 42 | Finite Capacities, Convex Capacities, and Belief Functions |
| `Capacity/Core` | 26 | Core of a Finite Capacity, Lower Envelope Duality, Mixture-Linearity, and Pushforwards |
| `CoherentPrevision/Basic` | 106 | Walley Coherent Lower and Upper Previsions, Linear Previsions, and Credal Duality |
| `CoherentPrevision/ConditionalEvent` | 54 | Coherent Previsions, Conditional Events, and Dutch-Book Coherence |
| `CoherentPrevision/Conjunction` | 41 | Conjunctions of Conditional Events and Fréchet–Hoeffding Bounds |
| `CoherentPrevision/Decision` | 38 | Imprecise Decision Theory for Coherent Upper Previsions: Maximality, Γ-Maximinity, and Maximaxity |
| `CoherentPrevision/PEntailment` | 26 | p-Consistency, p-Entailment, and Conjunction Characterizations |
| `CoherentPrevision/Representation` | 21 | Fundamental Extension Theorem, Stratified Coherence, and p-Consistency |
| `ConvexRiskDuality` | 36 | Continuity from Below, the Fatou Property, and Föllmer–Schied Duality on $L^\infty$ |
| `CumulativeProspectRisk` | 58 | Cumulative Prospect Theory Risk Measure |
| `DiscreteChoice/Logit` | 17 | Centered Gumbel Noise and the Multinomial Logit Model |
| `DiscreteChoice/RankingChoice` | 44 | Ranking-Based Discrete Choice Models, Assortment Regularity, and Consistent Choice Tuples |
| `DiscreteChoice/Surplus` | 45 | Random Utility Expected Surplus, Choice Probabilities, and the Williams–Daly–Zachary Theorem |
| `DisutilityRisk` | 48 | First-Order Stochastic Dominance, Mean-Variance Risk, and Disutility Risk Measures |
| `DivergenceAttainment` | 4 | Primal Attainment and Characterizing Equations for $f$-Divergence Induced Risk Measures |
| `DivergenceDuality` | 27 | Finite-State Strong Duality and Dual Attainment for $f$-Divergence Induced Risk Measures |
| `DivergenceGeneralDuality` | 9 | Perspective Excess, Bounded Strong Duality, and Endpoint Behavior |
| `DivergenceL1Regularity` | 6 | Regularity of Divergence Extensions and $L^1(P)$ Lower Semicontinuity |
| `DivergenceOptimality` | 5 | Extended-Real Jensen Inequality, Dual Threshold, and Strict Risk Gap for $f$-Divergence Risks |
| `DivergenceOrlicz` | 25 | Orlicz Spaces, $L^p$ Coherence, and Density Balls for $f$-Divergence Risk Measures |
| `DivergenceOrliczDuality` | 3 | Strong Duality on Divergence Orlicz Spaces and `fDiv` Measure Balls |
| `DivergenceRisk` | 62 | $f$-Divergence Induced Coherent Risk Measures |
| `DivergenceSpectral` | 5 | Kusuoka and Spectral Representation for $f$-Divergence Risks |
| `DivergenceSpectralCoherence` | 7 | General Coherence of Spectral Risk Measures on $L^\infty(P)$ and $L^1(P)$ |
| `DivergenceStrongDuality` | 2 | General-Space Hahn--Banach Strong Duality on $L^1(P)$ |
| `EffectiveScenario` | 31 | Easy-to-Check Conditions for Effective Scenarios in Total-Variation DRO |
| `EntropicRisk` | 59 | Entropic Value-at-Risk, Radon–Nikodym CVaR Duality, and KL Chain Inequalities |
| `Expectile` | 37 | Expectile Risk Measures, Kusuoka Representation, and Dual Norm |
| `Expectile/Basic` | 63 | Univariate Expectiles, Contraction Operators, and Order Properties |
| `Expectile/Variational` | 26 | Variational $L^2$ Characterization of Univariate Expectiles |
| `FiniteHorizonMDP/Basic` | 59 | Finite-Horizon Markov Decision Processes: Backward Induction and Disturbance Monotonicity |
| `FiniteHorizonMDP/Episodic` | 79 | Episodic Stage-Dependent Markov Decision Processes and Simulation Lemma |
| `FiniteHorizonMDP/HistoryPolicy` | 75 | Finite-Horizon MDPs: History Policies, Trajectory Laws, and Simulation Bounds |
| `FiniteHorizonMDP/MonotoneProjection` | 33 | Monotone Approximate Dynamic Programming Projection and Adaptive Stepsize Schedules |
| `FiniteHorizonMDP/QLearning` | 10 | Asynchronous Finite-Horizon Tabular Q-Learning |
| `FiniteHorizonMDP/SubadditivePolicy` | 32 | Subadditive Dynamic Programming and Puterman's Monotone Optimal Policy Theorem |
| `FiniteQuadraticMinimax` | 28 | Finite-Sample Quadratic Minimax Estimation, Posterior Mean, and Admissibility |
| `GaussianLinearLoss` | 62 | Shifted Gaussian Linear-Loss Envelope and Optimal Threshold |
| `GaussianThreshold` | 34 | Heteroscedastic Two-Gaussian Scale-Weighted Decision Threshold |
| `GaussianTotalVariation` | 11 | Gaussian Total Variation Identities and Kraft's Minimax Theorem |
| `ImportanceSamplingCLT` | 21 | Importance-Sampling Quantile Estimators and VaR Asymptotic Normality |
| `LowerCvar` | 45 | Lower-Tail Value-at-Risk, Lower-Tail CVaR, Envelope Differentiability, and Tail Certificates |

### Statistical Risk Dominance, Admissibility, and Minimax Duality

`PaperLib.Probability.Decision.Admissibility.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/Admissibility/Basic.lean) · 66 public theorems · 7 definitions · 668 lines

Frequentist risk dominance, admissibility, equalizer rules, minimaxity, least favorable priors, Bayes admissibility under risk-profile uniqueness and positive singleton prior weights, saddle-point and limiting-Bayes minimax duality, and nontriviality witnesses on `Bool`.

**Main declarations**

- `ProbabilityTheory.RiskDominates`, `ProbabilityTheory.StrictlyRiskDominates`, `ProbabilityTheory.IsAdmissibleEstimator`, `ProbabilityTheory.IsEqualizerEstimator`, `ProbabilityTheory.IsMinimaxEstimator`, `ProbabilityTheory.IsLeastFavorablePrior`: weak and strict frequentist risk dominance, admissible decision rules, equalizer rules, minimax decision rules, and least favorable priors.
- `ProbabilityTheory.RiskDominates.avgRisk_le`, `ProbabilityTheory.RiskDominates.iSup_estimatorRisk_le`, `ProbabilityTheory.RiskDominates.isBayesEstimator`, `ProbabilityTheory.RiskDominates.isMinimaxEstimator`: order calculus of risk dominance and transfer of Bayes and minimax optimality along weak risk dominance.
- `ProbabilityTheory.isAdmissibleEstimator_of_unique_bayes_risk`, `ProbabilityTheory.isAdmissibleEstimator_of_bayes_pos_singleton`: Bayes admissibility under risk-profile uniqueness and positive singleton prior weights.
- `ProbabilityTheory.minimaxRisk_eq_bayesRisk_of_iSup_estimatorRisk_le`, `ProbabilityTheory.iSup_estimatorRisk_eq_minimaxRisk_of_le_bayesRisk`, `ProbabilityTheory.isMinimaxEstimator_of_iSup_estimatorRisk_le_bayesRisk`, `ProbabilityTheory.isBayesEstimator_of_iSup_estimatorRisk_le_bayesRisk`, `ProbabilityTheory.isLeastFavorablePrior_of_iSup_estimatorRisk_le_bayesRisk`, `ProbabilityTheory.isMinimaxEstimator_of_bayes_equalizer`, `ProbabilityTheory.isLeastFavorablePrior_of_bayes_equalizer`, `ProbabilityTheory.isMinimaxEstimator_of_iSup_estimatorRisk_le_iSup_bayesRisk`, `ProbabilityTheory.minimaxRisk_eq_iSup_bayesRisk_of_iSup_estimatorRisk_le`, `ProbabilityTheory.isAdmissibleEstimator_of_unique_minimax_risk`: saddle-point minimax duality, Bayes equalizer minimaxity, limiting-Bayes minimaxity, and unique minimax admissibility.
- `ProbabilityTheory.exists_nontrivial_strictlyRiskDominates`, `ProbabilityTheory.exists_nontrivial_not_riskDominates`, `ProbabilityTheory.exists_nontrivial_isAdmissibleEstimator`, `ProbabilityTheory.exists_nontrivial_not_isAdmissibleEstimator`, `ProbabilityTheory.exists_nontrivial_isEqualizerEstimator`, `ProbabilityTheory.exists_nontrivial_not_isEqualizerEstimator`, `ProbabilityTheory.exists_nontrivial_isMinimaxEstimator`, `ProbabilityTheory.exists_nontrivial_not_isMinimaxEstimator`, `ProbabilityTheory.exists_nontrivial_isLeastFavorablePrior`, `ProbabilityTheory.exists_nontrivial_not_isLeastFavorablePrior`: positive and negative nontriviality witnesses on `Bool` for all risk-dominance, admissibility, equalizer, minimax, and least-favorable-prior predicates.

**Sources**: [Berger 1985](https://doi.org/10.1007/978-1-4757-4286-2), *Statistical Decision Theory and Bayesian Analysis*; [Lehmann & Casella 1998](https://doi.org/10.1007/b98854), *Theory of Point Estimation*; [Blyth 1951](https://doi.org/10.1214/aoms/1177729690), *On Minimax Statistical Decision Procedures and their Admissibility*; [Stein 1964](https://doi.org/10.1007/bf02868569), *Inadmissibility of the usual estimator for the variance of a normal distribution with unknown mean*; [Brown 1968](https://doi.org/10.1214/aoms/1177698503), *Inadmissibility of the Usual Estimators of Scale parameters in Problems with Unknown Location and Scale Parameters*


### Blyth's Limiting-Bayes Admissibility and Total-Variation Risk Continuity

`PaperLib.Probability.Decision.Admissibility.Blyth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/Admissibility/Blyth.lean) · 8 public theorems · 0 definitions · 401 lines

Open-support Bayes admissibility under semicontinuous risk, Blyth's limiting-Bayes admissibility criterion (including the ratio-limit formulation), and total-variation continuity of bounded-loss frequentist risk functions.

**Main declarations**

- `ProbabilityTheory.isAdmissibleEstimator_of_bayes_open_pos`, `ProbabilityTheory.isAdmissibleEstimator_of_bayes_isOpenPosMeasure`: Bayes admissibility under positive open-set support and semicontinuous risk.
- `ProbabilityTheory.isAdmissibleEstimator_of_blyth`, `ProbabilityTheory.isAdmissibleEstimator_of_blyth_tendsto_div`: Blyth's limiting-Bayes admissibility method and its ratio-limit corollary.
- `ProbabilityTheory.estimatorRisk_le_of_bounded`, `ProbabilityTheory.continuous_toReal_estimatorRisk_of_tvDist`, `ProbabilityTheory.continuous_estimatorRisk_of_tvDist`, `ProbabilityTheory.continuous_estimatorRisk_of_tvDist_iSup`: bounded-loss risk upper bound and total-variation continuity of frequentist risk functions.

**Sources**: [Berger 1985](https://doi.org/10.1007/978-1-4757-4286-2), *Statistical Decision Theory and Bayesian Analysis*; [Lehmann 1986](https://doi.org/10.1007/978-1-4757-1923-9), *Testing Statistical Hypotheses*; [Blyth 1951](https://doi.org/10.1214/aoms/1177729690), *On Minimax Statistical Decision Procedures and their Admissibility*; [Brown 1968](https://doi.org/10.1214/aoms/1177698503), *Inadmissibility of the Usual Estimators of Scale parameters in Problems with Unknown Location and Scale Parameters*


### Banach-Space Convex and Hilbert-Space Pythagorean Rao–Blackwellization

`PaperLib.Probability.Decision.Admissibility.RaoBlackwell` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/Admissibility/RaoBlackwell.lean) · 7 public theorems · 0 definitions · 174 lines

Conditional-expectation tower property, pointwise almost-everywhere and integrated Banach-space convex Rao–Blackwell inequalities (for lower semicontinuous and continuous convex losses), and Hilbert-space Pythagorean variance decomposition with exact almost-everywhere equality condition.

**Main declarations**

- `ProbabilityTheory.integral_condExp_eq`: tower property preserving Bochner expectation under conditioning on a sub-$\sigma$-algebra.
- `ProbabilityTheory.map_condExp_le_ae`, `ProbabilityTheory.integral_comp_condExp_le`, `ProbabilityTheory.integral_comp_condExp_le_of_continuous`: pointwise almost-everywhere and integrated Banach-space convex Rao–Blackwell inequalities.
- `ProbabilityTheory.integral_norm_sub_sq_eq_add_condExp`, `ProbabilityTheory.integral_norm_condExp_sub_sq_le`, `ProbabilityTheory.integral_norm_condExp_sub_sq_eq_iff`: Hilbert-space Pythagorean variance reduction and necessary-and-sufficient almost-everywhere equality characterization.

**Sources**: [Berger 1985](https://doi.org/10.1007/978-1-4757-4286-2), *Statistical Decision Theory and Bayesian Analysis*; [Lehmann & Casella 1998](https://doi.org/10.1007/b98854), *Theory of Point Estimation*; [Blackwell 1947](https://doi.org/10.1214/aoms/1177730497), *Conditional Expectation and Unbiased Sequential Estimation*; [Rao 1992](https://doi.org/10.1007/978-1-4612-0919-5_16), *Information and the Accuracy Attainable in the Estimation of Statistical Parameters*


### Atom-Free Random Variables, Tail Conditional Expectation, and Convexity Transfer

`PaperLib.Probability.Decision.AtomFreeRisk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/AtomFreeRisk.lean) · 23 public theorems · 1 definitions · 463 lines

This module develops measure-theoretic and convex-analytic properties of atom-free real random variables and Rockafellar–Uryasev / Expected Shortfall ($\mathrm{CVaR}$) functionals:

1. **Atom-free random variables (`ProbabilityTheory.IsAtomFreeRV`)**: pushforward singleton-nullness `NullSingletonClass (P.map Y)`, pointwise fiber characterization `{ω | Y ω = c}`, invariance under deterministic constant shifts, and congruence under almost-everywhere equality.
2. **Atom-free quantile level-crossing and tail conditional expectation**: exact quantile level-crossing probabilities and the tail integral / conditional tail expectation formulas for Expected Shortfall (`ProbabilityTheory.rvExpectedShortfall_eq_tail_integral_atomFree`, `ProbabilityTheory.rvExpectedShortfall_eq_measureReal_inv_mul_tail_integral`, `ProbabilityTheory.rvExpectedShortfall_eq_setAverage`) under `NullSingletonClass (P.map Q)`.
3. **Convexity transfer**: transferring almost-everywhere convexity of a parameterized loss family `z ↦ Q z ω` on a convex set `s` jointly to `ProbabilityTheory.rockafellarUryasevObj` on `Set.univ ×ˢ s` and to `ProbabilityTheory.rvExpectedShortfall` on `s`.
4. **Continuous and atomic examples**: on `[0, 1]` with restricted Lebesgue measure, `id` is atom-free with `VaR_τ(id) = τ` and `ES_τ(id) = (1 + τ) / 2`; on `Fin 2` with uniform measure, constant and two-point losses have atoms and violate the tail-integral identities.

**Main declarations**

- `ProbabilityTheory.IsAtomFreeRV`, `ProbabilityTheory.isAtomFreeRV_def`, `ProbabilityTheory.isAtomFreeRV_iff`, `ProbabilityTheory.IsAtomFreeRV.nullSingletonClass_map`, `ProbabilityTheory.nullSingletonClass_map_iff_measure_eq_zero`, `ProbabilityTheory.isAtomFreeRV_iff_measure_eq_zero`, `ProbabilityTheory.isAtomFreeRV_add_const`, `ProbabilityTheory.isAtomFreeRV_sub_const`, `ProbabilityTheory.isAtomFreeRV_congr_ae`, `ProbabilityTheory.IsAtomFreeRV.congr_ae`.
- `ProbabilityTheory.measureReal_Ici_eq_one_sub_cdf_map`, `ProbabilityTheory.cdf_map_rvValueAtRisk_eq`, `ProbabilityTheory.measureReal_Iic_rvValueAtRisk_eq`, `ProbabilityTheory.measureReal_Ici_rvValueAtRisk_eq`, `ProbabilityTheory.rvExpectedShortfall_eq_tail_integral_atomFree`, `ProbabilityTheory.rvExpectedShortfall_eq_measureReal_inv_mul_tail_integral`, `ProbabilityTheory.rvExpectedShortfall_eq_setAverage`.
- `ProbabilityTheory.convexOn_rockafellarUryasevObj_joint`, `ProbabilityTheory.convexOn_rvExpectedShortfall_of_ae_convexOn`.
- `ProbabilityTheory.isAtomFreeRV_id_unitInterval`, `ProbabilityTheory.rvValueAtRisk_id_unitInterval`, `ProbabilityTheory.rvExpectedShortfall_id_unitInterval`, `ProbabilityTheory.not_isAtomFreeRV_const`, `ProbabilityTheory.rvExpectedShortfall_ne_tail_integral_uniformOn_fin2`.

**Sources**: [Acerbi, Nordio & Sirtori 2001](https://doi.org/10.48550/arxiv.cond-mat/0102304), *Expected Shortfall as a Tool for Financial Risk Management*; [Rockafellar & Uryasev 2013](https://doi.org/10.1016/j.sorms.2013.03.001), *The fundamental risk quadrangle in risk management, optimization and statistical estimation*; [Uryasev 2002](https://doi.org/10.1109/cifer.2000.844598), *Conditional value-at-risk: optimization algorithms and applications*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*


### Aumann's Agreement Theorem on Finite Probability Spaces

`PaperLib.Probability.Decision.AumannAgreement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/AumannAgreement.lean) · 38 public theorems · 5 definitions · 484 lines

This module formalizes Aumann's agreement theorem (Aumann 1976, *Annals of Statistics* 4(6), 1236–1239) for two agents with finite information partitions over a finite state space $\Omega$ sharing a common prior probability mass function $\mu$:

1. **Information cells and common-knowledge events**:
- `ProbabilityTheory.infoCell`: the equivalence class $[ω]_r = \{ω' \in \Omega : r(ω, ω')\}$ of a state $ω$ under an information equivalence relation `r : Setoid Ω`.
- `ProbabilityTheory.IsSelfEvident`: an event $K$ is self-evident for agent $r$ if $[ω]_r \subseteq K$ for every $ω \in K$.
- `ProbabilityTheory.IsCommonKnowledgeEvent`: an event $K$ is common knowledge between two agents $r_1, r_2$ if $K$ is self-evident for both $r_1$ and $r_2$.
2. **Finite event probabilities and conditional posteriors**:
- `ProbabilityTheory.finsetProb`: the probability mass $\mu(E) = \sum_{ω \in E} \mu(ω)$ of a finite event $E$ under a probability mass function $\mu$.
- `ProbabilityTheory.condInfoProb`: the posterior probability $\mu(E \mid [ω]_r) = \mu([ω]_r \cap E) / \mu([ω]_r)$ assigned to $E$ at state $ω$.
3. **Agreement theorem, specializations, and sharpness**:
- `ProbabilityTheory.finsetProb_inter_eq_of_isSelfEvident`: if $K$ is self-evident for $r$ and the posterior $\mu(E \mid [ω]_r)$ equals $q$ on every positive-probability cell in $K$, then $\mu(K \cap E) = q\,\mu(K)$.
- `ProbabilityTheory.aumann_agreement`: if $K$ is common knowledge between $r_1$ and $r_2$ with $\mu(K) > 0$, and the posteriors of $E$ are common knowledge on $K$ with values $q_1$ and $q_2$, then $q_1 = q_2$ ("agents cannot agree to disagree").
- `ProbabilityTheory.aumann_agreement_of_same_partition` and `ProbabilityTheory.aumann_agreement_of_common_cell`: immediate agreement when two agents share the same partition or the same information cell at a state.
- `ProbabilityTheory.condInfoProb_top` and `ProbabilityTheory.exists_counterexample_without_common_knowledge`: reduction to the prior under the trivial partition $\top$ and a three-state counterexample showing necessity of common knowledge.

**Main declarations**

- `ProbabilityTheory.infoCell`, `ProbabilityTheory.infoCell_def`, `ProbabilityTheory.mem_infoCell_iff`, `ProbabilityTheory.self_mem_infoCell`, `ProbabilityTheory.infoCell_nonempty`, `ProbabilityTheory.infoCell_eq_of_rel`, `ProbabilityTheory.infoCell_eq_iff`, `ProbabilityTheory.infoCell_disjoint_of_not_rel`, `ProbabilityTheory.infoCell_top`, `ProbabilityTheory.infoCell_bot`
- `ProbabilityTheory.IsSelfEvident`, `ProbabilityTheory.isSelfEvident_def`, `ProbabilityTheory.isSelfEvident_iff`, `ProbabilityTheory.isSelfEvident_empty`, `ProbabilityTheory.isSelfEvident_univ`, `ProbabilityTheory.isSelfEvident_infoCell`
- `ProbabilityTheory.IsCommonKnowledgeEvent`, `ProbabilityTheory.isCommonKnowledgeEvent_def`, `ProbabilityTheory.isCommonKnowledgeEvent_iff`, `ProbabilityTheory.isCommonKnowledgeEvent_empty`, `ProbabilityTheory.isCommonKnowledgeEvent_univ`, `ProbabilityTheory.IsCommonKnowledgeEvent.symm`
- `ProbabilityTheory.finsetProb`, `ProbabilityTheory.finsetProb_def`, `ProbabilityTheory.finsetProb_empty`, `ProbabilityTheory.finsetProb_singleton`, `ProbabilityTheory.finsetProb_nonneg`, `ProbabilityTheory.finsetProb_univ`, `ProbabilityTheory.finsetProb_mono`, `ProbabilityTheory.finsetProb_le_one`, `ProbabilityTheory.finsetProb_eq_zero_of_subset`, `ProbabilityTheory.finsetProb_biUnion`
- `ProbabilityTheory.condInfoProb`, `ProbabilityTheory.condInfoProb_def`, `ProbabilityTheory.condInfoProb_nonneg`, `ProbabilityTheory.condInfoProb_le_one`, `ProbabilityTheory.condInfoProb_eq_of_rel`
- `ProbabilityTheory.finsetProb_inter_eq_of_isSelfEvident`, `ProbabilityTheory.aumann_agreement`, `ProbabilityTheory.aumann_agreement_of_same_partition`, `ProbabilityTheory.aumann_agreement_of_common_cell`, `ProbabilityTheory.condInfoProb_top`, `ProbabilityTheory.exists_counterexample_without_common_knowledge`

**Sources**: [Aumann 1976](https://doi.org/10.1214/aos/1176343654), *Agreeing to Disagree*; [Dawid 1979](https://doi.org/10.1111/j.2517-6161.1979.tb01052.x), *Conditional Independence in Statistical Theory*; [Shiryaev 1996](https://doi.org/10.1007/978-1-4757-2539-1), *Probability*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Ash 1972](https://doi.org/10.1016/c2013-0-06164-6), *Real Analysis and Probability*


### Confidence Radii, Empirical Means, and UCB/LCB Estimates for Bandits with Knapsacks

`PaperLib.Probability.Decision.BanditsWithKnapsacks.ConfidenceRadius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/BanditsWithKnapsacks/ConfidenceRadius.lean) · 41 public theorems · 7 definitions · 524 lines

Flags: 2 formalization caveats

This module provides deterministic confidence-radius, empirical-mean, and clamped upper/lower confidence bound (UCB/LCB) infrastructure for finite-horizon bandits with knapsacks over `Fin T`, `Fintype`, `Option R`, and `ℝ`:

1. **Empirical-Bernstein-style confidence radius**: `bwkConfRadius v N δ`, together with nonnegativity, monotonicity in the variance/mean proxy `v`, antitonicity in the sample count `N`, and evaluation at `v = 0`.
2. **Pull counts and empirical means**: Given an action trace `A : Fin T → α` and observation sequence `X : Fin T → ℝ`, we define the prefix pull count `bwkPullCount`, its positive floor `bwkPullCountPos`, and the empirical mean `bwkEmpMean`, proving monotonicity, single-step updates, total pull conservation (`sum_bwkPullCount`), and `[0, 1]` range preservation.
3. **Clamped UCB/LCB and null-resource augmentation**: We prove generic containment and factor-of-two error inequalities for arbitrary-radius `[0, 1]`-clamped bounds (`le_min_add_one_of_abs_le`, `abs_min_add_one_sub_le`, `max_sub_zero_le_of_abs_le`, `abs_max_sub_zero_sub_le`), and specialize them to `bwkUCB`, `bwkLCB`, and `bwkAugLCB` (extending resource LCBs to `Option R` with `0` for the null resource `none`).

**Main declarations**

- `ProbabilityTheory.bwkConfRadius`: confidence radius $\sqrt{2 v \log(1/\delta) / N} + 4 \log(1/\delta) / N$.
- `ProbabilityTheory.bwkPullCount`, `ProbabilityTheory.bwkPullCountPos`, `ProbabilityTheory.bwkEmpMean`: prefix action pull counts and empirical means.
- `ProbabilityTheory.sum_bwkPullCount`: total pull count identity `∑ a, bwkPullCount A t a = min t T`.
- `ProbabilityTheory.le_min_add_one_of_abs_le`, `ProbabilityTheory.abs_min_add_one_sub_le`, `ProbabilityTheory.max_sub_zero_le_of_abs_le`, `ProbabilityTheory.abs_max_sub_zero_sub_le`: generic containment and factor-of-two error inequalities for `[0, 1]`-clamped confidence bounds of arbitrary radius.
- `ProbabilityTheory.bwkUCB`, `ProbabilityTheory.bwkLCB`, `ProbabilityTheory.bwkAugLCB`: clamped UCB, LCB, and null-augmented LCB estimators.
- `ProbabilityTheory.le_bwkUCB_of_abs_le`, `ProbabilityTheory.abs_bwkUCB_sub_le`, `ProbabilityTheory.bwkLCB_le_of_abs_le`, `ProbabilityTheory.abs_bwkLCB_sub_le`: containment and error-bound inequalities for `bwkUCB` and `bwkLCB`.

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Gittins, Glazebrook & Weber 2011](https://doi.org/10.1002/9780470980033), *Multi-Armed Bandit Allocation Indices*; [Badanidiyuru, Kleinberg & Slivkins 2013](https://doi.org/10.1109/focs.2013.30), *Bandits with Knapsacks*; [Slivkins 2019](https://doi.org/10.1561/2200000068), *Introduction to Multi-Armed Bandits*; [Auer & Ortner 2010](https://doi.org/10.1007/s10998-010-3055-6), *UCB revisited: Improved regret bounds for the stochastic multi-armed bandit problem*


### Linear Programming Relaxation for Bandits with Knapsacks under Time-Varying Demand

`PaperLib.Probability.Decision.BanditsWithKnapsacks.LinearRelaxation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/BanditsWithKnapsacks/LinearRelaxation.lean) · 44 public theorems · 9 definitions · 526 lines

Flags: 3 formalization caveats

This module develops the deterministic linear-programming relaxation theory for finite-horizon bandits with knapsacks (BwK) under exogenous time-varying demand volumes `q : Fin T → ℝ` over canonical Mathlib carriers (`Fin T`, `Fintype`, `A → ℝ`, and `sSup`):

1. **Demand volume sums**: `totalDemand q = ∑ t, q t` and `prefixDemand q k = ∑ t < k, q t`, with positivity, interval bounds, and monotonicity lemmas.
2. **Static LP relaxation on the probability simplex**: Given expected per-unit rewards `r : A → ℝ`, expected per-unit consumptions `c : A → R → ℝ`, total demand `Q : ℝ`, and resource budgets `B : R → ℝ`, we define the feasible polytope `bwkLPFeasible c Q B` inside the probability simplex `{u : A → ℝ | (∀ a, 0 ≤ u a) ∧ ∑ a, u a = 1}`, the linear objective `bwkLPObj r Q`, and the optimal LP benchmark `bwkOptLP r c Q B`. We prove compactness of the feasible polytope (`isCompact_bwkLPFeasible`), existence of an optimal probability mixture (`exists_isMaxOn_bwkLPObj`), and basic upper and lower bounds (`bwkOptLP_nonneg`, `bwkOptLP_le_mul`).
3. **Time-indexed LP relaxation and equivalence**: We define the time-indexed linear program `bwkTimeLPFeasible`, `bwkTimeLPObj`, and `bwkOptTimeLP` over sequences of mixtures `x : Fin T → A → ℝ`, construct the demand-weighted mixture `demandMixture q x`, and prove the exact equivalence `bwkOptTimeLP_eq_bwkOptLP` between the time-indexed and static LP relaxations whenever the demand sequence is nonnegative with positive total demand.

**Main declarations**

- `ProbabilityTheory.totalDemand`, `ProbabilityTheory.prefixDemand`: total and prefix demand volumes.
- `ProbabilityTheory.bwkLPFeasible`, `ProbabilityTheory.bwkLPObj`, `ProbabilityTheory.bwkOptLP`: static LP relaxation on the probability simplex.
- `ProbabilityTheory.isCompact_bwkLPFeasible`, `ProbabilityTheory.exists_isMaxOn_bwkLPObj`, `ProbabilityTheory.bwkOptLP_nonneg`, `ProbabilityTheory.bwkOptLP_le_mul`, `ProbabilityTheory.bwkOptLP_le_totalDemand`: compactness, attainment, and bounds for the static LP benchmark.
- `ProbabilityTheory.bwkTimeLPFeasible`, `ProbabilityTheory.bwkTimeLPObj`, `ProbabilityTheory.bwkOptTimeLP`, `ProbabilityTheory.demandMixture`, `ProbabilityTheory.bwkOptTimeLP_eq_bwkOptLP`: time-indexed LP relaxation and equivalence with the static LP relaxation.
- `ProbabilityTheory.exists_nontrivial_bwkOptLP_witness`: concrete three-action, single-resource non-vacuity witness with strictly positive non-trivial optimal LP value.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Gittins, Glazebrook & Weber 2011](https://doi.org/10.1002/9780470980033), *Multi-Armed Bandit Allocation Indices*; [Badanidiyuru, Kleinberg & Slivkins 2013](https://doi.org/10.1109/focs.2013.30), *Bandits with Knapsacks*; [Slivkins 2019](https://doi.org/10.1561/2200000068), *Introduction to Multi-Armed Bandits*


### Online-Advice UCB Primal-Dual Scores and Scale-Free AdaHedge Updates

`PaperLib.Probability.Decision.BanditsWithKnapsacks.OnlineAdviceUCB` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/BanditsWithKnapsacks/OnlineAdviceUCB.lean) · 32 public theorems · 10 definitions · 559 lines

Flags: 4 formalization caveats

This module develops the deterministic primal-dual infrastructure for Online-Advice UCB (OA-UCB) in bandits with knapsacks over canonical Mathlib carriers (`Fintype`, `Option R`, `Fin`, and `ℝ`):

1. **Scale-free AdaHedge state and recursion**: Over a finite nonempty expert set `E`, we define the mixability gap `oaAdaHedgeMixabilityGap`, exponential-weights distribution `oaAdaHedgeWeight`, state record `OAAdaHedgeState`, initial state `oaAdaHedgeInit`, single-step transition `oaAdaHedgeStep`, and recursive trajectory `oaAdaHedgeRun`. We prove simplex invariance (`oaAdaHedgeWeight_nonneg`, `sum_oaAdaHedgeWeight_eq_one`, `oaAdaHedgeRun_μ_nonneg`, `sum_oaAdaHedgeRun_μ_eq_one`), nonnegativity of the mixability gap via Jensen's inequality (`oaAdaHedgeMixabilityGap_nonneg`), nonnegativity and monotonicity of the scale parameter `η` (`oaAdaHedgeRun_η_nonneg`, `oaAdaHedgeRun_η_mono`), and the cumulative negative-gradient identity (`oaAdaHedgeRun_θ_eq_neg_sum`).
2. **OA-UCB primal-dual score, OCO loss gradient, and optimism**: On the null-augmented resource space `Option R`, we define `oaBudgetIndicator`, `oaUCBScore`, `oaUCBLossGrad`, and `oaUCBLossFn`. We prove the uniform gradient bound `abs_oaUCBLossGrad_le`, extreme-point mixture optimism `oaUCBScore_mixture_le_of_argmax`, and its rearranged dual-regret form `oaUCB_optimism_rearranged`.
3. **Non-vacuity witness**: A concrete two-action, single-resource instance with scaling parameter `κ = √(log 2)` instantiating the AdaHedge recursion, gradient bound, and strict optimism.

**Main declarations**

- `ProbabilityTheory.oaAdaHedgeMixabilityGap`, `ProbabilityTheory.oaAdaHedgeWeight`, `ProbabilityTheory.OAAdaHedgeState`, `ProbabilityTheory.oaAdaHedgeInit`, `ProbabilityTheory.oaAdaHedgeStep`, `ProbabilityTheory.oaAdaHedgeRun`: scale-free AdaHedge update system on a finite nonempty expert set.
- `ProbabilityTheory.oaAdaHedgeMixabilityGap_nonneg`, `ProbabilityTheory.oaAdaHedgeRun_η_nonneg`, `ProbabilityTheory.oaAdaHedgeRun_η_mono`, `ProbabilityTheory.oaAdaHedgeRun_μ_nonneg`, `ProbabilityTheory.sum_oaAdaHedgeRun_μ_eq_one`, `ProbabilityTheory.oaAdaHedgeRun_θ_eq_neg_sum`: deterministic AdaHedge invariants.
- `ProbabilityTheory.oaBudgetIndicator`, `ProbabilityTheory.oaUCBScore`, `ProbabilityTheory.oaUCBLossGrad`, `ProbabilityTheory.oaUCBLossFn`: OA-UCB score and OCO loss.
- `ProbabilityTheory.abs_oaUCBLossGrad_le`, `ProbabilityTheory.oaUCBScore_mixture_le_of_argmax`, `ProbabilityTheory.oaUCB_optimism_rearranged`: gradient bound and extreme-point optimism.
- `ProbabilityTheory.exists_nontrivial_oaUCB_witness`: concrete non-vacuity witness.

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Gittins, Glazebrook & Weber 2011](https://doi.org/10.1002/9780470980033), *Multi-Armed Bandit Allocation Indices*; [Badanidiyuru, Kleinberg & Slivkins 2013](https://doi.org/10.1109/focs.2013.30), *Bandits with Knapsacks*; [de Rooij, van Erven, Grünwald & Koolen 2013](https://arxiv.org/abs/1301.0534), *Follow the Leader If You Can, Hedge If You Must*; [Hazan 2016](https://doi.org/10.1561/2400000013), *Introduction to Online Convex Optimization*; [Slivkins 2019](https://doi.org/10.1561/2200000068), *Introduction to Multi-Armed Bandits*


### Online Dynamics, Stopping Time, and Offline Optimum for Bandits with Knapsacks

`PaperLib.Probability.Decision.BanditsWithKnapsacks.OnlineDynamics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/BanditsWithKnapsacks/OnlineDynamics.lean) · 49 public theorems · 17 definitions · 878 lines

Flags: 1 formalization caveat

This module develops the online execution dynamics, augmented null-resource encoding, causal demand prediction oracle interface, resource-depletion stopping time, stochastic outcome process, admissible policy class, and offline optimum benchmark `OPT` for finite-horizon bandits with knapsacks (BwK) under exogenous time-varying demand volumes `q : Fin T → ℝ`, building on `PaperLib.Probability.Decision.BanditsWithKnapsacks.LinearRelaxation`:

1. **Probability simplex**: `probSimplex A` on `A → ℝ`, membership characterization, vertex membership `Pi.single_mem_probSimplex`, and equivalence `bwkLPFeasible_iff_probSimplex`.
2. **Augmented null resource**: `bwkAugConsumption` and `bwkAugBudgetIndicator` on `Option R`, where `some i` encodes resource `i : R` and `none` encodes the zero-consumption null resource.
3. **BwK demand instances and prediction oracles**: `IsBwKDemandInstance` on explicit canonical parameters `(a₀, qMin, qMax, q, B, r, c)`, together with `BwKPredictionOracle T`, causal evaluation `BwKPredictionOracle.eval`, and boundedness `BwKPredictionOracle.IsBounded`.
4. **Online execution and depletion stopping time**: `bwkBudgetSatisfied`, `bwkActiveRounds`, `bwkStoppingTime`, and `bwkCumReward`, together with budget-feasibility bounds and near-exhaustion inequalities upon early depletion.
5. **Stochastic outcome process, admissible policies, and `OPT ≤ OPT_LP`**: `BwKOutcomeProcess`, `BwKAdmissiblePolicy`, `bwkNullPolicy`, `bwkPolicyExpectedReward`, `bwkPolicyMarginals`, `bwkOfflineOpt`, and the upper bound `bwkOfflineOpt_le_bwkOptLP`.
6. **Non-vacuity witness**: `exists_nontrivial_bwkOfflineOpt_witness` on a concrete three-action, single-resource, two-period deterministic instance.

**Main declarations**

- `ProbabilityTheory.probSimplex`, `ProbabilityTheory.Pi.single_mem_probSimplex`, `ProbabilityTheory.bwkLPFeasible_iff_probSimplex`: probability simplex and LP feasibility.
- `ProbabilityTheory.bwkAugConsumption`, `ProbabilityTheory.bwkAugBudgetIndicator`: augmented null-resource encoding over `Option R`.
- `ProbabilityTheory.IsBwKDemandInstance`, `ProbabilityTheory.BwKPredictionOracle`, `ProbabilityTheory.BwKPredictionOracle.eval`, `ProbabilityTheory.BwKPredictionOracle.IsBounded`, `ProbabilityTheory.BwKPredictionOracle.eval_eq_of_eq_lt`: demand-instance predicate and causal prediction oracle interface.
- `ProbabilityTheory.bwkBudgetSatisfied`, `ProbabilityTheory.bwkActiveRounds`, `ProbabilityTheory.bwkStoppingTime`, `ProbabilityTheory.bwkCumReward`, `ProbabilityTheory.sum_consumption_le_budget`, `ProbabilityTheory.exists_budget_exceeded_of_lt`, `ProbabilityTheory.exists_budget_near_exhaustion_of_lt`: depletion stopping time and cumulative reward.
- `ProbabilityTheory.BwKOutcomeProcess`, `ProbabilityTheory.BwKAdmissiblePolicy`, `ProbabilityTheory.bwkNullPolicy`, `ProbabilityTheory.bwkPolicyExpectedReward`, `ProbabilityTheory.bwkPolicyMarginals`, `ProbabilityTheory.bwkOfflineOpt`, `ProbabilityTheory.bwkPolicyMarginals_bwkTimeLPFeasible`, `ProbabilityTheory.bwkPolicyExpectedReward_eq_bwkTimeLPObj`, `ProbabilityTheory.bwkPolicyExpectedReward_le_bwkOptLP`, `ProbabilityTheory.bwkOfflineOpt_le_bwkOptLP`, `ProbabilityTheory.bwkOfflineOpt_nonneg`: stochastic outcome process, admissible policies, and the LP upper bound on `OPT`.
- `ProbabilityTheory.exists_nontrivial_bwkOfflineOpt_witness`: non-vacuity witness.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Gittins, Glazebrook & Weber 2011](https://doi.org/10.1002/9780470980033), *Multi-Armed Bandit Allocation Indices*; [Badanidiyuru, Kleinberg & Slivkins 2013](https://doi.org/10.1109/focs.2013.30), *Bandits with Knapsacks*; [Slivkins 2019](https://doi.org/10.1561/2200000068), *Introduction to Multi-Armed Bandits*; [Bubeck & Cesa-Bianchi 2012](https://doi.org/10.1561/2200000024), *Regret Analysis of Stochastic and Nonstochastic Multi-armed Bandit Problems*


### Binary Bayes Classification and Measure-Theoretic Optimal Partitions

`PaperLib.Probability.Decision.BayesClassification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/BayesClassification.lean) · 27 public theorems · 6 definitions · 406 lines

Measure-theoretic binary Bayes classification on a measurable domain $\Omega$ with reference measure $\rho$, densities $N, P : E \to \mathbb{R}$, and prior prevalence $q \in \mathbb{R}$, inside `namespace ProbabilityTheory`. All results use standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.optimalBayesPosDomain`, `ProbabilityTheory.optimalBayesNegDomain`, `ProbabilityTheory.bayesDecisionBoundary`: Bayes-optimal domains and boundary.
- `ProbabilityTheory.BinaryMeasurePartition`, `ProbabilityTheory.binaryMeasurePartition_of_null_boundary`, `ProbabilityTheory.binaryMeasurePartition_optimalBayesDomains`: null-boundary partitions.
- `ProbabilityTheory.bayesClassificationLoss`, `ProbabilityTheory.randomizedBayesLoss`, `ProbabilityTheory.bayesClassificationLoss_eq_randomizedBayesLoss`, `ProbabilityTheory.randomizedBayesLoss_optimal_le`, `ProbabilityTheory.bayesClassificationLoss_optimal_le`: Bayes risks and optimality over all randomized measurable $[0, 1]$-valued classifiers and measure-theoretic partitions.

**Sources**: [Neyman & Pearson 1933](https://doi.org/10.1098/rsta.1933.0009), *IX. On the problem of the most efficient tests of statistical hypotheses*; [Reid & Williamson 2009](https://doi.org/10.48550/arxiv.0901.0356), *Information, Divergence and Risk for Binary Experiments*; [Nguyen, Wainwright & Jordan 2010](https://doi.org/10.1109/tit.2010.2068870), *Estimating Divergence Functionals and the Likelihood Ratio by Convex Risk Minimization*; [Devroye, Györfi & Lugosi 1996](https://doi.org/10.1007/978-1-4612-0711-5), *A Probabilistic Theory of Pattern Recognition*; [Berger 1985](https://doi.org/10.1007/978-1-4757-4286-2), *Statistical Decision Theory and Bayesian Analysis*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*


### Belief Functions, Credal Cores, Choquet Expectations, and Dempster Mass Allocations

`PaperLib.Probability.Decision.BeliefFunction.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/BeliefFunction/Basic.lean) · 103 public theorems · 12 definitions · 1,472 lines

Flags: 3 formalization caveats

This module develops finite-carrier Dempster–Shafer belief functions, their associated credal sets as cooperative cores of supermodular belief capacities, exact Choquet upper and lower expectation formulas via Edmonds–Shapley greedy optimization, Dempster mass-splitting allocations via homogeneous Farkas duality, and descending ordered weighted averaging (OWA) representations of uniform-subset belief functions:

- **Mass functions, focal sets, belief, and plausibility** (`PaperLib.ProbabilityTheory.IsMassFunction`, `PaperLib.ProbabilityTheory.focalSets`, `PaperLib.ProbabilityTheory.maxFocalCard`, `PaperLib.ProbabilityTheory.beliefFn`, `PaperLib.ProbabilityTheory.plausibilityFn`): normalized nonnegative mass assignments on `Finset ι`, monotonicity, complement duality, and supermodularity of `beliefFn m` via `PaperLib.Optimization.PseudoBoolean.subset_indicator_add_le`.
- **Credal core and cooperative-game duality** (`PaperLib.ProbabilityTheory.beliefCredalSet`, `PaperLib.ProbabilityTheory.beliefCredalSet_eq_inCore`): exact identification of `beliefCredalSet m` with `{p | GameTheory.InCore (beliefFn m) p}`, yielding nonemptiness, convexity, closedness, compactness, and convex polyhedrality from `PaperLib.Optimization.GameTheory.ConvexGame`, alongside vacuous (`m Finset.univ = 1`) and Bayesian (`maxFocalCard m = 1`) specializations.
- **Upper and lower expectations and Dempster mass allocations** (`PaperLib.ProbabilityTheory.beliefUpperExpectation`, `PaperLib.ProbabilityTheory.beliefLowerExpectation`, `PaperLib.ProbabilityTheory.IsMassAllocation`): Choquet extremality identities `beliefUpperExpectation_eq_sum_sup'` and `beliefLowerExpectation_eq_sum_inf'`, together with Dempster's mass-splitting equivalence `mem_beliefCredalSet_iff_exists_isMassAllocation` proved via `Matrix.farkas_homogeneous`.
- **Descending OWA operator and uniform-subset mass functions** (`PaperLib.ProbabilityTheory.descOwa`, `PaperLib.ProbabilityTheory.uniformSubsetMass`): closed-form descending OWA expressions for upper and lower expectations of uniform `l`-subset mass functions.
- **Concrete benchmarks and sharpness witnesses** (`PaperLib.ProbabilityTheory.twoFocalMassFin3`): explicit `Fin 3` separation `1 / 2 < 11 / 2`, explicit mass-allocation witness, and sharpness of `1 ≤ l` at `l = 0`.

**Main declarations**

- `PaperLib.ProbabilityTheory.IsMassFunction`, `PaperLib.ProbabilityTheory.focalSets`, `PaperLib.ProbabilityTheory.maxFocalCard`, `PaperLib.ProbabilityTheory.beliefFn`, `PaperLib.ProbabilityTheory.plausibilityFn`, `PaperLib.ProbabilityTheory.beliefFn_isSupermodular`, `PaperLib.ProbabilityTheory.IsMassFunction.beliefFn_le_plausibilityFn`.
- `PaperLib.ProbabilityTheory.beliefCredalSet`, `PaperLib.ProbabilityTheory.beliefCredalSet_eq_inCore`, `PaperLib.ProbabilityTheory.beliefCredalSet_nonempty`, `PaperLib.ProbabilityTheory.convex_beliefCredalSet`, `PaperLib.ProbabilityTheory.isClosed_beliefCredalSet`, `PaperLib.ProbabilityTheory.isCompact_beliefCredalSet`, `PaperLib.ProbabilityTheory.isConvexPolyhedron_beliefCredalSet`, `PaperLib.ProbabilityTheory.beliefCredalSet_of_univ_eq_one`, `PaperLib.ProbabilityTheory.beliefCredalSet_of_maxFocalCard_eq_one`.
- `PaperLib.ProbabilityTheory.beliefUpperExpectation`, `PaperLib.ProbabilityTheory.beliefLowerExpectation`, `PaperLib.ProbabilityTheory.beliefLowerExpectation_le_beliefUpperExpectation`, `PaperLib.ProbabilityTheory.beliefUpperExpectation_eq_sum_sup'`, `PaperLib.ProbabilityTheory.beliefLowerExpectation_eq_sum_inf'`, `PaperLib.ProbabilityTheory.IsMassAllocation`, `PaperLib.ProbabilityTheory.mem_beliefCredalSet_iff_exists_isMassAllocation`.
- `PaperLib.ProbabilityTheory.descOwa`, `PaperLib.ProbabilityTheory.uniformSubsetMass`, `PaperLib.ProbabilityTheory.isMassFunction_uniformSubsetMass`, `PaperLib.ProbabilityTheory.beliefUpperExpectation_uniformSubsetMass`, `PaperLib.ProbabilityTheory.beliefLowerExpectation_uniformSubsetMass`.
- `PaperLib.ProbabilityTheory.twoFocalMassFin3`, `PaperLib.ProbabilityTheory.isMassFunction_twoFocalMassFin3`, `PaperLib.ProbabilityTheory.beliefLowerExpectation_lt_beliefUpperExpectation_twoFocalMassFin3`, `PaperLib.ProbabilityTheory.exists_isMassAllocation_twoFocalMassFin3`, `PaperLib.ProbabilityTheory.not_isMassFunction_uniformSubsetMass_zero`, `PaperLib.ProbabilityTheory.exists_nontrivial_beliefLowerExpectation_lt_beliefUpperExpectation`.

**Literature-linked results**

- *theorem, close match* — Supermodularity of belief functions, nonemptiness and polyhedrality of belief credal sets, mass-allocation characterization, and Choquet greedy extremizers. (103 declarations; Dempster 1967; Choquet 1954)

**Sources**: [Shafer 2020](https://doi.org/10.2307/j.ctv10vm1qb), *A Mathematical Theory of Evidence*; [Walley 1991](https://doi.org/10.1007/978-1-4899-3472-7), *Statistical Reasoning with Imprecise Probabilities*; [Wang & Klir 1992](https://doi.org/10.1007/978-1-4757-5303-5), *Fuzzy Measure Theory*; [Dempster 1967](https://doi.org/10.1214/aoms/1177698950), *Upper and Lower Probabilities Induced by a Multivalued Mapping*; [Choquet 1954](https://doi.org/10.5802/aif.53), *Theory of capacities*


### Qualitative Uncertainty Orderings and Finite Representations

`PaperLib.Probability.Decision.BeliefFunction.Qualitative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/BeliefFunction/Qualitative.lean) · 78 public theorems · 17 definitions · 1,104 lines

This module formalizes qualitative uncertainty orderings on `Set W` over an arbitrary universe-polymorphic carrier `W : Type*` and proves complete finite characterizations for normalized capacities, Dempster–Shafer belief functions (Wong–Yao–Bollmann), and finitely additive probability measures (Kraft–Pratt–Seidenberg / Scott), together with strict `Fin 3` separations:

- **Qualitative axioms and measures** (`PaperLib.ProbabilityTheory.IsTotalPreorderRel`, `PaperLib.ProbabilityTheory.IsLinearOrderRel`, `PaperLib.ProbabilityTheory.measurePreorder`, `PaperLib.ProbabilityTheory.SatisfiesQualBounds`, `PaperLib.ProbabilityTheory.SatisfiesQualNontriv`, `PaperLib.ProbabilityTheory.SatisfiesQualMono`, `PaperLib.ProbabilityTheory.SatisfiesQualPM`, `PaperLib.ProbabilityTheory.SatisfiesQualKPS`, `PaperLib.ProbabilityTheory.IsUncertaintyMeasure`, `PaperLib.ProbabilityTheory.IsCapacity`, `PaperLib.ProbabilityTheory.IsFiniteAdditiveProb`, `PaperLib.ProbabilityTheory.AgreesWith`, `PaperLib.ProbabilityTheory.SatisfiesMeasurePM`, `PaperLib.ProbabilityTheory.SatisfiesMeasureKPS`).
- **Finite characterizations** (`PaperLib.ProbabilityTheory.exists_capacity_agreesWith_iff`, `PaperLib.ProbabilityTheory.exists_uncertaintyMeasure_agreesWith_iff`, `PaperLib.ProbabilityTheory.exists_beliefFn_agreesWith_iff`, `PaperLib.ProbabilityTheory.exists_probMeasure_agreesWith_iff`, `PaperLib.ProbabilityTheory.exists_isProbDist_agreesWith_iff`, `PaperLib.ProbabilityTheory.exists_finiteAdditiveProb_agreesWith_iff`, `PaperLib.ProbabilityTheory.exists_probMeasure_agreesWith_linear_iff`, and `Fin 3` separations).

**Public declarations** (extracted from source; the module docstring lists none)

`IsTotalPreorderRel`, `isTotalPreorderRel_def`, `isTotalPreorderRel_iff`, `IsTotalPreorderRel.total`, `IsTotalPreorderRel.trans`, `IsTotalPreorderRel.refl`, `isTotalPreorderRel_le`, `IsLinearOrderRel`, `isLinearOrderRel_def`, `isLinearOrderRel_iff`, `IsLinearOrderRel.isTotalPreorderRel`, `IsLinearOrderRel.antisymm`, `isLinearOrderRel_le`, `measurePreorder`, `measurePreorder_def`, `measurePreorder_iff`, `isTotalPreorderRel_measurePreorder`, `SatisfiesQualBounds`, `satisfiesQualBounds_def`, `satisfiesQualBounds_iff`, `SatisfiesQualNontriv`, `satisfiesQualNontriv_def`, `satisfiesQualNontriv_iff`, `SatisfiesQualMono`, `satisfiesQualMono_def`, `satisfiesQualMono_iff`, `SatisfiesQualPM`, `satisfiesQualPM_def`, `satisfiesQualPM_iff`, `SatisfiesQualKPS`, `satisfiesQualKPS_def`, `satisfiesQualKPS_iff`, `satisfiesQualPM_of_kps_one`, `IsUncertaintyMeasure`, `isUncertaintyMeasure_def`, `isUncertaintyMeasure_iff`, `IsUncertaintyMeasure.mem_Icc`, `IsUncertaintyMeasure.mono`, `IsUncertaintyMeasure.empty_lt_univ`, `IsUncertaintyMeasure.nonempty` …

**Literature-linked results**

- *theorem, close match* — Equivalence between qualitative comparative axioms and representability by uncertainty measures, capacities, belief functions, and finite probability distributions. (78 declarations; Kraft, Pratt & Seidenberg 1959; Scott 1964; Fishburn 1996; Fishburn 1969)

**Sources**: [Shafer 2020](https://doi.org/10.2307/j.ctv10vm1qb), *A Mathematical Theory of Evidence*; [Walley 1991](https://doi.org/10.1007/978-1-4899-3472-7), *Statistical Reasoning with Imprecise Probabilities*; [Kraft, Pratt & Seidenberg 1959](https://doi.org/10.1214/aoms/1177706260), *Intuitive Probability on Finite Sets*; [Scott 1964](https://doi.org/10.1016/0022-2496(64)90002-1), *Measurement structures and linear inequalities*; [Dempster 1967](https://doi.org/10.1214/aoms/1177698950), *Upper and Lower Probabilities Induced by a Multivalued Mapping*; [Fishburn 1996](https://doi.org/10.1006/jmps.1996.0004), *Finite Linear Qualitative Probability*; [Fishburn 1969](https://doi.org/10.1214/aoms/1177697289), *Weak Qualitative Probability on Finite Sets*


### Infinite Sharpness Counterexamples for Qualitative Uncertainty Orderings

`PaperLib.Probability.Decision.BeliefFunction.QualitativeCounterexamples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/BeliefFunction/QualitativeCounterexamples.lean) · 3 public theorems · 7 definitions · 620 lines

This module constructs infinite sharpness counterexamples showing that finiteness of `W` is essential in the finite qualitative representation theorems of `PaperLib.Probability.Decision.BeliefFunction.Qualitative`:

- **Uncountable well-order sharpness** (`PaperLib.ProbabilityTheory.exists_kpsOrder_no_capacity_of_uncountable`, `PaperLib.ProbabilityTheory.exists_infinite_kpsOrder_no_capacity`): over any uncountable type `W` (and hence in every universe `u` via `ULift.{u} ℝ`), the lexicographic order induced by `WellOrderingRel` satisfies `Q1`–`Q3`, `PM`, and `KPS_m` for every `m`, yet agrees with no monotone set function `μ : Set W → ℝ`.
- **Countable dyadic–hyperfilter sharpness** (`PaperLib.ProbabilityTheory.exists_infinite_muKPS_no_probMeasure`): over `W = ℕ`, combining `∑' n ∈ X, (1 / 2) ^ (n + 1)` lexicographically with `Filter.hyperfilter ℕ` yields a normalized capacity satisfying `PM` and `KPS_m` for all `m` that agrees with no finitely additive probability measure.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_kpsOrder_no_capacity_of_uncountable`, `exists_infinite_kpsOrder_no_capacity`, `exists_infinite_muKPS_no_probMeasure`

**Literature-linked results**

- *theorem, close match* — Infinite and uncountable counterexamples showing that Kraft-Pratt-Seidenberg qualitative orders need not admit agreeing capacities or countably additive probability measures. (3 declarations; Kraft, Pratt & Seidenberg 1959; Fishburn 1969; Scott 1964)

**Sources**: [Walley 1991](https://doi.org/10.1007/978-1-4899-3472-7), *Statistical Reasoning with Imprecise Probabilities*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Kraft, Pratt & Seidenberg 1959](https://doi.org/10.1214/aoms/1177706260), *Intuitive Probability on Finite Sets*; [Fishburn 1969](https://doi.org/10.1214/aoms/1177697289), *Weak Qualitative Probability on Finite Sets*; [Scott 1964](https://doi.org/10.1016/0022-2496(64)90002-1), *Measurement structures and linear inequalities*


### Blackwell Sufficiency, Garbling Kernels, and Comparison of Statistical Experiments

`PaperLib.Probability.Decision.BlackwellComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/BlackwellComparison.lean) · 54 public theorems · 8 definitions · 948 lines

This module develops David Blackwell's comparison of statistical experiments via parameter-free Markov garbling kernels, decision-theoretic risk dominance, divergence data-processing inequalities, and the Blackwell–Sherman–Stein equivalence theorem on finite discrete spaces:

1. **Blackwell sufficiency, equivalence, and risk dominance**: `ProbabilityTheory.IsBlackwellSufficient`, `ProbabilityTheory.IsBlackwellEquivalent`, `ProbabilityTheory.BayesRiskDominatesOn`, and `ProbabilityTheory.MinimaxRiskDominatesOn`, paired with Mathlib's DeGroot statistical information `ProbabilityTheory.riskIncrease`.
2. **Structural garbling calculus**: preorder and equivalence-relation laws, pushforward garbling along measurable statistics `T : X → Y` (`ProbabilityTheory.isBlackwellSufficient_map`, `ProbabilityTheory.isBlackwellEquivalent_map_iff`), composition-product enrichment (`ProbabilityTheory.isBlackwellSufficient_compProd`), and extremal experiments (`Kernel.id`, `Kernel.const`, and `Kernel.discard`).
3. **Decision and divergence data processing**: universal Bayes-risk, minimax-risk, and `ProbabilityTheory.riskIncrease` monotonicity under `ProbabilityTheory.IsBlackwellSufficient` (and invariance under `ProbabilityTheory.IsBlackwellEquivalent`), together with contraction of `MeasureTheory.etvDist`, `MeasureTheory.tvDist`, and `InformationTheory.klDiv` on finite kernels.
4. **Blackwell–Sherman–Stein theorem on finite spaces**: four-way `List.TFAE` characterization (`ProbabilityTheory.tfae_isBlackwellSufficient_finite`) equating Markov garbling, universal Bayes-risk dominance, bounded-loss Bayes-risk dominance on the target action space, and universal DeGroot statistical information dominance via geometric Hahn–Banach separation.
5. **Non-vacuity and non-tautology witnesses**: explicit strict separation on `Bool` between the noiseless experiment `Kernel.id` and the uninformative Dirac experiment `Kernel.const Bool (Measure.dirac false)`.

**Main declarations**

- `ProbabilityTheory.IsBlackwellSufficient`: Markov-garbling sufficiency `∃ M, IsMarkovKernel M ∧ Q = M ∘ₖ P`.
- `ProbabilityTheory.IsBlackwellEquivalent`: mutual Blackwell sufficiency of experiments.
- `ProbabilityTheory.BayesRiskDominatesOn`: universal Bayes-risk dominance on a decision space `Z`.
- `ProbabilityTheory.MinimaxRiskDominatesOn`: universal minimax-risk dominance on a decision space `Z`.
- `ProbabilityTheory.IsBlackwellSufficient.bayesRiskDominatesOn`, `ProbabilityTheory.IsBlackwellSufficient.minimaxRiskDominatesOn`, `ProbabilityTheory.IsBlackwellSufficient.riskIncrease_le`: universal decision-theoretic data processing under Blackwell sufficiency.
- `ProbabilityTheory.IsBlackwellSufficient.etvDist_le`, `ProbabilityTheory.IsBlackwellSufficient.tvDist_le`, `ProbabilityTheory.IsBlackwellSufficient.klDiv_le`: total-variation and Kullback–Leibler data-processing inequalities under Blackwell sufficiency.
- `ProbabilityTheory.tfae_isBlackwellSufficient_finite`, `ProbabilityTheory.isBlackwellSufficient_iff_bayesRisk_le_finite`, `ProbabilityTheory.isBlackwellSufficient_iff_forall_bayesRiskDominatesOn_finite`, `ProbabilityTheory.isBlackwellSufficient_iff_forall_riskIncrease_le_finite`: the Blackwell–Sherman–Stein equivalence theorem and explicit `iff` corollaries on finite spaces.

**Sources**: [Blackwell 1953](https://doi.org/10.1214/aoms/1177729032), *Equivalent Comparisons of Experiments*; [Crémer 1982](https://doi.org/10.1016/0022-0531(82)90040-0), *A simple proof of Blackwell's "comparison of experiments" theorem*; [Blackwell 1951](https://doi.org/10.1525/9780520411586-009), *Comparison of Experiments*; [Sion 1958](https://doi.org/10.2140/pjm.1958.8.171), *On general minimax theorems*; [Torgersen 1991](https://doi.org/10.1017/cbo9780511666353), *Comparison of Statistical Experiments*; [Le Cam 1986](https://doi.org/10.1007/978-1-4612-4946-7), *Asymptotic Methods in Statistical Decision Theory*; [Berger 1985](https://doi.org/10.1007/978-1-4757-4286-2), *Statistical Decision Theory and Bayesian Analysis*


### Blackwell–Sherman–Stein Equivalence on Standard Borel Spaces

`PaperLib.Probability.Decision.BlackwellStandardBorel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/BlackwellStandardBorel.lean) · 47 public theorems · 6 definitions · 1,068 lines

This module establishes the Blackwell–Sherman–Stein equivalence theorem between Blackwell Markov garbling sufficiency and convex stochastic order of posterior-belief laws for Markov experiments into standard Borel observation spaces over a finite discrete parameter space:

1. **Standard-belief simplex and posterior laws**: defines the joint experiment measure `ProbabilityTheory.jointExpMeasure`, the regular posterior belief map `ProbabilityTheory.posteriorVec` taking values in `Convex.probSimplex Θ`, and the posterior belief distribution `ProbabilityTheory.posteriorLaw`.
2. **Bayes disintegration identities**: establishes Lebesgue and Bochner disintegration formulas relating integrals against `posteriorVec p P` under the marginal observation law `P ∘ₘ p` to prior-weighted integrals under `P θ`, yielding `∫ v, v ∂(posteriorLaw p P)` equal to the prior vector.
3. **Data-processing conditional expectation identity**: proves that when `Q = M ∘ₖ P`, the posterior vector of `P` under the coupling `(P ∘ₘ p) ⊗ₘ M` has conditional expectation given the garbled observation (and given the garbled posterior vector) almost everywhere equal to the posterior vector of `Q`, establishing `ConvexOrder (posteriorLaw p Q) (posteriorLaw p P)`.
4. **Converse via multidimensional Strassen couplings**: for a full-support prior `p` and standard Borel target space `Y`, lifts a multidimensional Strassen martingale coupling between `posteriorLaw p Q` and `posteriorLaw p P` to an explicit Markov garbling kernel `M : Kernel X Y` with `Q = M ∘ₖ P`, giving `IsBlackwellSufficient P Q ↔ ConvexOrder (posteriorLaw p Q) (posteriorLaw p P)` and `IsBlackwellEquivalent P Q ↔ posteriorLaw p P = posteriorLaw p Q`.
5. **Strict separation witnesses**: explicit witnesses on `(Θ = Bool, X = ℝ, Y = ℝ)` comparing an informative `0`/`1`-Dirac experiment with an uninformative constant experiment.

**Main declarations**

- `ProbabilityTheory.jointExpMeasure`: swapped joint experiment measure `(p ⊗ₘ P).map Prod.swap`.
- `ProbabilityTheory.posteriorVec`: conditional posterior belief vector in `EuclideanSpace ℝ Θ`.
- `ProbabilityTheory.posteriorLaw`: pushforward law of `posteriorVec p P` under `P ∘ₘ p`.
- `ProbabilityTheory.integral_posteriorVec_mul_eq`, `ProbabilityTheory.setIntegral_posteriorVec_eq`, `ProbabilityTheory.integral_id_posteriorLaw`: Bayes integration identities and prior mean.
- `ProbabilityTheory.condExp_posteriorVec_comp_snd_eq`, `ProbabilityTheory.condExp_posteriorVec_comp_posteriorVec_snd_eq`, `ProbabilityTheory.convexOrder_posteriorLaw_of_isBlackwellSufficient`: conditional expectation identity and data processing under Blackwell sufficiency.
- `ProbabilityTheory.isBlackwellSufficient_of_convexOrder_posteriorLaw`, `ProbabilityTheory.isBlackwellSufficient_iff_convexOrder_posteriorLaw`, `ProbabilityTheory.IsBlackwellEquivalent.posteriorLaw_eq`, `ProbabilityTheory.isBlackwellEquivalent_iff_posteriorLaw_eq`: Blackwell–Sherman–Stein equivalence and posterior-law characterization on standard Borel spaces.

**Sources**: [Blackwell 1953](https://doi.org/10.1214/aoms/1177729032), *Equivalent Comparisons of Experiments*; [Crémer 1982](https://doi.org/10.1016/0022-0531(82)90040-0), *A simple proof of Blackwell's "comparison of experiments" theorem*; [Le Cam 1996](https://doi.org/10.1214/lnms/1215453569), *Comparison of experiments---a short review*; [Torgersen 1991](https://doi.org/10.1017/cbo9780511666353), *Comparison of Statistical Experiments*; [Le Cam 1986](https://doi.org/10.1007/978-1-4612-4946-7), *Asymptotic Methods in Statistical Decision Theory*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Bounded Risk Localization and Dual Density Representation of Expected Shortfall

`PaperLib.Probability.Decision.BoundedRiskMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/BoundedRiskMeasure.lean) · 21 public theorems · 0 definitions · 611 lines

This module extends the Rockafellar–Uryasev variational formula, $L^1$ coherence calculus, compact threshold localization, and Radon–Nikodym dual density representation of Expected Shortfall ($\mathrm{CVaR}$) across the entire half-open confidence interval $\beta \in [0, 1)$ (unifying the expectation boundary $\beta = 0$ with interior tail levels $\beta \in (0, 1)$) without atomless or continuity assumptions:

1. **Boundary $\beta = 0$ and $[0, 1)$ calculus**: establishes $\mathrm{ES}_0(X) = \mathbb{E}[X]$ (`ProbabilityTheory.rvExpectedShortfall_zero_eq_integral`), the expectation lower bound $\mathbb{E}[X] \le \mathrm{ES}_\beta(X)$, the Rockafellar–Uryasev upper bound $\mathrm{ES}_\beta(X) \le t + (1 - \beta)^{-1} \mathbb{E}[\max(X - t, 0)]$, and all four Artzner–Delbaen–Eber–Heath coherence axioms on $L^1(P)$ across $\beta \in [0, 1)$.
2. **Compact $[a, b]$ threshold localization for bounded losses**: for random variables satisfying $X \in [a, b]$ $P$-almost everywhere, proves $\mathrm{VaR}_\beta(X) \in [a, b]$ for $\beta \in (0, 1)$, uses `ProbabilityTheory.rvExpectedShortfall_mem_Icc_of_ae_mem_Icc` (from `PaperLib.Probability.Decision.ShortfallStability`) for $\mathrm{ES}_\beta(X) \in [a, b]$, and establishes compact minimization of the Rockafellar–Uryasev excess-loss objective over $t \in [a, b]$ (`ProbabilityTheory.isLeast_rockafellarUryasev_Icc_of_bounded`).
3. **Dual Radon–Nikodym density representation on $L^1(P)$**: for every $\beta \in [0, 1)$ and $X \in \mathcal{L}^1(P)$, proves $\mathbb{E}[X Z] \le \mathrm{ES}_\beta(X)$ for every measurable density $0 \le Z \le (1 - \beta)^{-1}$ a.e. with $\mathbb{E}[Z] = 1$, constructs an attaining measurable density $Z^*$ via fractional mass splitting on the quantile atom $\{X' = \mathrm{VaR}_\beta(X')\}$ (`ProbabilityTheory.exists_dualDensity_integral_mul_eq_rvExpectedShortfall`), and derives the exact `IsGreatest` and `sSup` dual representations.
4. **Sharpness witnesses**: constructs two-point uniform witnesses showing that restricting the Rockafellar–Uryasev threshold interval to a proper subinterval of $[a, b]$ can create a strict minimization gap, and that $\{0, (1 - \beta)^{-1}\}$-valued binary densities without fractional quantile-atom splitting fail to exist on atomic probability spaces.

**Main declarations**

- `ProbabilityTheory.rvExpectedShortfall_zero_eq_integral`, `ProbabilityTheory.integral_le_rvExpectedShortfall`, `ProbabilityTheory.rvExpectedShortfall_mono_ae_Ico`, `ProbabilityTheory.rvExpectedShortfall_le_rockafellarUryasev`, `ProbabilityTheory.isCoherentRiskMeasure_l1ExpectedShortfall_Ico`: boundary expectation identity, Rockafellar–Uryasev inequality, and $L^1$ coherence across $\beta \in [0, 1)$.
- `ProbabilityTheory.valueAtRisk_mem_Icc_of_ae_mem_Icc`, `ProbabilityTheory.rvValueAtRisk_mem_Icc_of_ae_mem_Icc`, `ProbabilityTheory.isLeast_rockafellarUryasev_Icc_of_bounded`, `ProbabilityTheory.rvExpectedShortfall_eq_sInf_rockafellarUryasev_Icc_of_bounded`: compact $[a, b]$ quantile and variational localization for bounded random losses.
- `ProbabilityTheory.integral_mul_le_rvExpectedShortfall`, `ProbabilityTheory.exists_dualDensity_integral_mul_eq_rvExpectedShortfall`, `ProbabilityTheory.isGreatest_dual_rvExpectedShortfall`, `ProbabilityTheory.rvExpectedShortfall_eq_sSup_dual`: dual density inequality, quantile-atom attainment, and supremum representation across $\beta \in [0, 1)$ on $\mathcal{L}^1(P)$.
- `ProbabilityTheory.exists_bounded_strict_gap_subinterval_rockafellarUryasev`, `ProbabilityTheory.not_exists_binary_dualDensity_uniformOn_bool`: sharpness witnesses for compact threshold localization and fractional atom splitting.

**Sources**: [Uryasev 2002](https://doi.org/10.1109/cifer.2000.844598), *Conditional value-at-risk: optimization algorithms and applications*; [Rockafellar & Uryasev 2013](https://doi.org/10.1016/j.sorms.2013.03.001), *The fundamental risk quadrangle in risk management, optimization and statistical estimation*; [Acerbi, Nordio & Sirtori 2001](https://doi.org/10.48550/arxiv.cond-mat/0102304), *Expected Shortfall as a Tool for Financial Risk Management*; [Delbaen 2000](https://doi.org/10.1007/bf02809088), *Coherent risk measures*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Parametric Ambiguity Envelopes and Core Identifications

`PaperLib.Probability.Decision.Capacity.Ambiguity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/Capacity/Ambiguity.lean) · 41 public theorems · 9 definitions · 986 lines

This module formalizes four canonical parametric ambiguity models on finite sample spaces—complete ignorance, $\varepsilon$-contamination, closed total-variation neighborhoods, and interval belief bounds—proving convexity (and total monotonicity where applicable), identifying their credal cores with the defining probability sets, and exhibiting concrete core membership and non-membership witnesses on $\mathrm{Fin}\,4$, proved under standard Lean axioms:

1. **Subset subtype helper**: `PaperLib.ProbabilityTheory.subtype_inter_eq_univ_iff` characterizing when `(K ∩ C).subtype (fun x ↦ x ∈ C)` equals `Finset.univ`.
2. **Complete ignorance**: `PaperLib.ProbabilityTheory.ignoranceSet`, `PaperLib.ProbabilityTheory.ignoranceCapacity`, total monotonicity (`PaperLib.ProbabilityTheory.isBeliefFunction_ignoranceCapacity`), convexity (`PaperLib.ProbabilityTheory.isConvexCapacity_ignoranceCapacity`), and core identification (`PaperLib.ProbabilityTheory.capacityCore_ignoranceCapacity`).
3. **$\varepsilon$-contamination**: `PaperLib.ProbabilityTheory.contaminationSet`, `PaperLib.ProbabilityTheory.contaminationCapacity`, total monotonicity (`PaperLib.ProbabilityTheory.isBeliefFunction_contaminationCapacity`), convexity (`PaperLib.ProbabilityTheory.isConvexCapacity_contaminationCapacity`), and core identification (`PaperLib.ProbabilityTheory.capacityCore_contaminationCapacity`).
4. **Closed total-variation neighborhood**: `PaperLib.ProbabilityTheory.finsetTvDist`, `PaperLib.ProbabilityTheory.variationNbhdSet`, `PaperLib.ProbabilityTheory.variationNbhdCapacity`, convexity (`PaperLib.ProbabilityTheory.isConvexCapacity_variationNbhdCapacity`), and core identification (`PaperLib.ProbabilityTheory.capacityCore_variationNbhdCapacity`).
5. **Interval belief bounds**: `PaperLib.ProbabilityTheory.intervalBeliefSet`, `PaperLib.ProbabilityTheory.intervalBeliefCapacity`, alternate upper-sum formula (`PaperLib.ProbabilityTheory.intervalBeliefCapacity_apply_eq_sub_compl`), convexity (`PaperLib.ProbabilityTheory.isConvexCapacity_intervalBeliefCapacity`), core identification (`PaperLib.ProbabilityTheory.capacityCore_intervalBeliefCapacity`), nonemptiness (`PaperLib.ProbabilityTheory.intervalBeliefSet_nonempty`), and singleton reachability identities.
6. **Separation counterexample**: a four-state counterexample showing that total-variation capacities need not be belief functions (`PaperLib.ProbabilityTheory.exists_variationNbhdCapacity_not_isBeliefFunction_fin_four`).

**Main definitions**

- `PaperLib.ProbabilityTheory.ignoranceSet`: complete-ignorance (vacuous) credal set.
- `PaperLib.ProbabilityTheory.ignoranceCapacity`: complete-ignorance capacity.
- `PaperLib.ProbabilityTheory.contaminationSet`: $\varepsilon$-contamination credal set.
- `PaperLib.ProbabilityTheory.contaminationCapacity`: $\varepsilon$-contamination capacity.
- `PaperLib.ProbabilityTheory.finsetTvDist`: eventwise supremum total-variation distance.
- `PaperLib.ProbabilityTheory.variationNbhdSet`: closed total-variation neighborhood credal set.
- `PaperLib.ProbabilityTheory.variationNbhdCapacity`: closed total-variation neighborhood capacity.
- `PaperLib.ProbabilityTheory.intervalBeliefSet`: interval belief credal set.
- `PaperLib.ProbabilityTheory.intervalBeliefCapacity`: interval belief capacity.

**Main results**

- `PaperLib.ProbabilityTheory.subtype_inter_eq_univ_iff`: characterization of `(K ∩ C).subtype _ = univ`.
- `PaperLib.ProbabilityTheory.isBeliefFunction_ignoranceCapacity`, `PaperLib.ProbabilityTheory.isConvexCapacity_ignoranceCapacity`, `PaperLib.ProbabilityTheory.capacityCore_ignoranceCapacity`, `PaperLib.ProbabilityTheory.sInf_ignoranceSet_sum_eq`: complete ignorance model.
- `PaperLib.ProbabilityTheory.isBeliefFunction_contaminationCapacity`, `PaperLib.ProbabilityTheory.isConvexCapacity_contaminationCapacity`, `PaperLib.ProbabilityTheory.capacityCore_contaminationCapacity`, `PaperLib.ProbabilityTheory.sInf_contaminationSet_sum_eq`: $\varepsilon$-contamination model.
- `PaperLib.ProbabilityTheory.finsetTvDist_le_iff`, `PaperLib.ProbabilityTheory.finsetTvDist_nonneg`, `PaperLib.ProbabilityTheory.finsetTvDist_comm`, `PaperLib.ProbabilityTheory.finsetTvDist_self`, `PaperLib.ProbabilityTheory.isConvexCapacity_variationNbhdCapacity`, `PaperLib.ProbabilityTheory.capacityCore_variationNbhdCapacity`, `PaperLib.ProbabilityTheory.sInf_variationNbhdSet_sum_eq`: closed total-variation neighborhood model.
- `PaperLib.ProbabilityTheory.intervalBeliefCapacity_apply_eq_sub_compl`, `PaperLib.ProbabilityTheory.isConvexCapacity_intervalBeliefCapacity`, `PaperLib.ProbabilityTheory.capacityCore_intervalBeliefCapacity`, `PaperLib.ProbabilityTheory.intervalBeliefSet_nonempty`, `PaperLib.ProbabilityTheory.sInf_intervalBeliefSet_sum_eq`, `PaperLib.ProbabilityTheory.intervalBeliefCapacity_singleton_eq`, `PaperLib.ProbabilityTheory.one_sub_intervalBeliefCapacity_compl_singleton_eq`: interval belief model.
- `PaperLib.ProbabilityTheory.exists_variationNbhdCapacity_not_isBeliefFunction_fin_four`: concrete four-state separation counterexample.

**Sources**: [Walley 1991](https://doi.org/10.1007/978-1-4899-3472-7), *Statistical Reasoning with Imprecise Probabilities*; [Huber & Strassen 1973](https://doi.org/10.1214/aos/1176342363), *Minimax Tests and the Neyman-Pearson Lemma for Capacities*; [Wasserman & Kadane 1990](https://doi.org/10.1214/aos/1176347752), *Bayes' Theorem for Choquet Capacities*


### Finite Capacities, Convex Capacities, and Belief Functions

`PaperLib.Probability.Decision.Capacity.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/Capacity/Basic.lean) · 42 public theorems · 11 definitions · 819 lines

This module formalizes real-valued normalized monotone capacities (`PaperLib.ProbabilityTheory.FiniteCapacity`) on finite sample spaces, convex ($2$-monotone / supermodular) capacities (`PaperLib.ProbabilityTheory.IsConvexCapacity`), and Dempster–Shafer belief functions (totally monotone capacities, `PaperLib.ProbabilityTheory.IsBeliefFunction`), together with canonical constructions and strict separation witnesses on $\mathrm{Fin}\,3$, proved under standard Lean axioms:

1. **Finite capacities**: `PaperLib.ProbabilityTheory.FiniteCapacity` equipped with `DFunLike`, extensionality, empty-set vanishing, full-space normalization, monotonicity, unit-interval bounds, and carrier nonemptiness.
2. **Convex capacities and belief functions**: `PaperLib.ProbabilityTheory.IsConvexCapacity` and its equivalence `PaperLib.ProbabilityTheory.isConvexCapacity_iff_isSubmodular_neg` with submodularity of the negated set function (`TauCeti.IsSubmodular`); `PaperLib.ProbabilityTheory.IsBeliefFunction` via total monotonicity of all finite orders and the implication `PaperLib.ProbabilityTheory.IsBeliefFunction.isConvexCapacity` ($n = 2$ specialization).
3. **Canonical constructions**: probability-distribution capacities (`PaperLib.ProbabilityTheory.FiniteCapacity.ofProbDist`), binary and finite convex mixtures (`PaperLib.ProbabilityTheory.FiniteCapacity.mix`, `PaperLib.ProbabilityTheory.FiniteCapacity.finsetMix`), unanimity games (`PaperLib.ProbabilityTheory.FiniteCapacity.unanimity`), subset extensions (`PaperLib.ProbabilityTheory.FiniteCapacity.extend`), pushforward maps (`PaperLib.ProbabilityTheory.FiniteCapacity.map`), and equivalence pullbacks (`PaperLib.ProbabilityTheory.FiniteCapacity.comap`), along with their convexity and belief preservation theorems.
4. **Separation witnesses on $\mathrm{Fin}\,3$**: explicit normalized capacities on $\mathrm{Fin}\,3$ witnessing that monotonicity does not imply convexity (`PaperLib.ProbabilityTheory.exists_not_isConvexCapacity_fin_three`) and that convexity does not imply total monotonicity (`PaperLib.ProbabilityTheory.exists_isConvexCapacity_not_isBeliefFunction_fin_three`).

**Main definitions**

- `PaperLib.ProbabilityTheory.FiniteCapacity`: normalized monotone real-valued set function on `Finset X`.
- `PaperLib.ProbabilityTheory.IsConvexCapacity`: convex ($2$-monotone / supermodular) capacity predicate.
- `PaperLib.ProbabilityTheory.IsBeliefFunction`: totally monotone capacity (Dempster–Shafer belief function) predicate.
- `PaperLib.ProbabilityTheory.FiniteCapacity.ofProbDist`, `PaperLib.ProbabilityTheory.FiniteCapacity.mix`, `PaperLib.ProbabilityTheory.FiniteCapacity.finsetMix`, `PaperLib.ProbabilityTheory.FiniteCapacity.unanimity`, `PaperLib.ProbabilityTheory.FiniteCapacity.extend`, `PaperLib.ProbabilityTheory.FiniteCapacity.map`, `PaperLib.ProbabilityTheory.FiniteCapacity.comap`: canonical capacity constructions.

**Main results**

- `PaperLib.ProbabilityTheory.FiniteCapacity.nonneg`, `PaperLib.ProbabilityTheory.FiniteCapacity.le_one`, `PaperLib.ProbabilityTheory.FiniteCapacity.mem_Icc`, `PaperLib.ProbabilityTheory.FiniteCapacity.nonempty`: unit-interval bounds and carrier nonemptiness for finite capacities.
- `PaperLib.ProbabilityTheory.isConvexCapacity_iff_isSubmodular_neg`: equivalence between convex capacities and submodularity of the negated set function (`TauCeti.IsSubmodular`).
- `PaperLib.ProbabilityTheory.IsBeliefFunction.isConvexCapacity`: every belief function is a convex capacity.
- `PaperLib.ProbabilityTheory.isConvexCapacity_ofProbDist`, `PaperLib.ProbabilityTheory.isBeliefFunction_ofProbDist`, `PaperLib.ProbabilityTheory.isConvexCapacity_mix`, `PaperLib.ProbabilityTheory.isBeliefFunction_mix`, `PaperLib.ProbabilityTheory.isConvexCapacity_finsetMix`, `PaperLib.ProbabilityTheory.isBeliefFunction_finsetMix`, `PaperLib.ProbabilityTheory.isBeliefFunction_unanimity`, `PaperLib.ProbabilityTheory.isConvexCapacity_unanimity`, `PaperLib.ProbabilityTheory.isConvexCapacity_extend`, `PaperLib.ProbabilityTheory.isConvexCapacity_of_extend`, `PaperLib.ProbabilityTheory.isConvexCapacity_map`, `PaperLib.ProbabilityTheory.isConvexCapacity_comap`: convexity and belief-function preservation laws for canonical capacity constructions.
- `PaperLib.ProbabilityTheory.exists_not_isConvexCapacity_fin_three`, `PaperLib.ProbabilityTheory.exists_isConvexCapacity_not_isBeliefFunction_fin_three`: strict separation witnesses on $\mathrm{Fin}\,3$ between general capacities, convex capacities, and belief functions.

**Sources**: [Denneberg 1994](https://doi.org/10.1007/978-94-017-2434-0), *Non-Additive Measure and Integral*; [Shapley 1971](https://doi.org/10.1007/bf01753431), *Cores of convex games*; [Walley 1991](https://doi.org/10.1007/978-1-4899-3472-7), *Statistical Reasoning with Imprecise Probabilities*


### Core of a Finite Capacity, Lower Envelope Duality, Mixture-Linearity, and Pushforwards

`PaperLib.Probability.Decision.Capacity.Core` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/Capacity/Core.lean) · 26 public theorems · 3 definitions · 833 lines

This module develops the credal core `PaperLib.ProbabilityTheory.capacityCore` of a finite normalized capacity, its greedy marginal characterization and lower-envelope duality for convex capacities, exact Minkowski mixture-linearity, pushforward compatibility, and the lower-probability converse, proved under standard Lean axioms:

1. **Core definition and basic properties**: `PaperLib.ProbabilityTheory.capacityCore`, convexity (`PaperLib.ProbabilityTheory.convex_capacityCore`), compactness (`PaperLib.ProbabilityTheory.isCompact_capacityCore`), singleton core for additive probability distributions (`PaperLib.ProbabilityTheory.capacityCore_ofProbDist`), domain extension characterization (`PaperLib.ProbabilityTheory.mem_capacityCore_extend_iff`), equivalence pullback (`PaperLib.ProbabilityTheory.capacityCore_comap`), and weak superadditivity under binary and finite mixtures (`PaperLib.ProbabilityTheory.mix_mem_capacityCore_mix`, `PaperLib.ProbabilityTheory.finsetMix_mem_capacityCore_finsetMix`).
2. **Greedy core vectors and lower-envelope duality**: equivalence with the negated base polyhedron (`PaperLib.ProbabilityTheory.neg_mem_basePolyhedron_iff_mem_capacityCore`), greedy marginal vectors (`PaperLib.ProbabilityTheory.greedyCoreVec`), core membership (`PaperLib.ProbabilityTheory.IsConvexCapacity.greedyCoreVec_mem_capacityCore`), linear optimization over the core (`PaperLib.ProbabilityTheory.sum_mul_greedyCoreVec_le`, `PaperLib.ProbabilityTheory.le_sum_mul_greedyCoreVec`), nonemptiness (`PaperLib.ProbabilityTheory.IsConvexCapacity.capacityCore_nonempty`), attainment and lower-envelope representation (`PaperLib.ProbabilityTheory.IsConvexCapacity.exists_mem_capacityCore_sum_eq`, `PaperLib.ProbabilityTheory.IsConvexCapacity.isLeast_capacityCore_sum`, `PaperLib.ProbabilityTheory.IsConvexCapacity.sInf_capacityCore_sum_eq`), and core extensionality (`PaperLib.ProbabilityTheory.IsConvexCapacity.ext_of_capacityCore_eq`).
3. **Exact mixture-linearity and pushforward compatibility**: Minkowski mixture-linearity of the core on convex capacities (`PaperLib.ProbabilityTheory.IsConvexCapacity.capacityCore_finsetMix_eq`, `PaperLib.ProbabilityTheory.IsConvexCapacity.capacityCore_mix_eq`) and pushforward compatibility along arbitrary maps (`PaperLib.ProbabilityTheory.IsConvexCapacity.capacityCore_map_eq`).
4. **Lower-probability converse**: domination by lower-envelope capacities (`PaperLib.ProbabilityTheory.subset_capacityCore_of_forall_sInf_eq`) and uniqueness of the representing convex capacity (`PaperLib.ProbabilityTheory.exists_isConvexCapacity_capacityCore_eq_iff`).

**Main definitions**

- `PaperLib.ProbabilityTheory.capacityCore`: the set of probability distributions dominating a capacity eventwise.
- `PaperLib.ProbabilityTheory.greedyCoreVec`: the greedy marginal core vector associated with a capacity and an enumeration via Edmonds' greedy vector of the negated capacity.

**Main results**

- `PaperLib.ProbabilityTheory.convex_capacityCore`, `PaperLib.ProbabilityTheory.isCompact_capacityCore`, `PaperLib.ProbabilityTheory.capacityCore_ofProbDist`, `PaperLib.ProbabilityTheory.mem_capacityCore_extend_iff`, `PaperLib.ProbabilityTheory.capacityCore_comap`: structural and functorial properties of the core.
- `PaperLib.ProbabilityTheory.mix_mem_capacityCore_mix`, `PaperLib.ProbabilityTheory.finsetMix_mem_capacityCore_finsetMix`: weak superadditivity of cores under mixtures.
- `PaperLib.ProbabilityTheory.neg_mem_basePolyhedron_iff_mem_capacityCore`, `PaperLib.ProbabilityTheory.IsConvexCapacity.greedyCoreVec_mem_capacityCore`, `PaperLib.ProbabilityTheory.sum_mul_greedyCoreVec_le`, `PaperLib.ProbabilityTheory.le_sum_mul_greedyCoreVec`, `PaperLib.ProbabilityTheory.sum_greedyCoreVec_chainPrefix`, `PaperLib.ProbabilityTheory.IsConvexCapacity.capacityCore_nonempty`, `PaperLib.ProbabilityTheory.IsConvexCapacity.exists_mem_capacityCore_sum_eq`, `PaperLib.ProbabilityTheory.IsConvexCapacity.isLeast_capacityCore_sum`, `PaperLib.ProbabilityTheory.IsConvexCapacity.sInf_capacityCore_sum_eq`, `PaperLib.ProbabilityTheory.IsConvexCapacity.ext_of_capacityCore_eq`: Edmonds greedy core vectors, linear optimization over the core, and lower-envelope duality.
- `PaperLib.ProbabilityTheory.IsConvexCapacity.capacityCore_finsetMix_eq`, `PaperLib.ProbabilityTheory.IsConvexCapacity.capacityCore_mix_eq`: exact mixture-linearity of the core for convex capacities.
- `PaperLib.ProbabilityTheory.IsConvexCapacity.capacityCore_map_eq`: exact pushforward commutation of the core for convex capacities.
- `PaperLib.ProbabilityTheory.subset_capacityCore_of_forall_sInf_eq`, `PaperLib.ProbabilityTheory.exists_isConvexCapacity_capacityCore_eq_iff`: lower-probability converse characterization.

**Sources**: [Denneberg 1994](https://doi.org/10.1007/978-94-017-2434-0), *Non-Additive Measure and Integral*; [Shapley 1971](https://doi.org/10.1007/bf01753431), *Cores of convex games*; [Huber & Strassen 1973](https://doi.org/10.1214/aos/1176342363), *Minimax Tests and the Neyman-Pearson Lemma for Capacities*


### Walley Coherent Lower and Upper Previsions, Linear Previsions, and Credal Duality

`PaperLib.Probability.Decision.CoherentPrevision.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/CoherentPrevision/Basic.lean) · 106 public theorems · 15 definitions · 1,287 lines

Flags: 2 formalization caveats

This module formalizes Walley's theory of coherent lower and upper previsions on bounded real-valued gambles `ℓ^∞(Ω, ℝ)` over an arbitrary nonempty sample space `Ω`:

1. **Ordered vector space and gamble calculus on `ℓ^∞(Ω, ℝ)`**: `IsOrderedAddMonoid` on `ℓ^∞(Ω, ℝ)`, range infimum/supremum bounds, indicator gambles `indicatorGamble`, and two-valued gambles `twoValGamble`.
2. **Walley linear previsions and finitely additive probability contents**: `IsWalleyLinearPrevision`, equivalence with normalized positive linear functionals `ℓ^∞(Ω, ℝ) →ₚ[ℝ] ℝ`, embedding into `IsSublinearExpectation 1`, and the bijection `walleyLinearPrevisionEquivProbContent` onto normalized nonnegative `AddContent ℝ (Set.univ : Set (Set Ω))` via `PositiveLinearMap.addContentEquiv`.
3. **Coherent lower previsions and Hahn–Banach credal duality**: `IsWalleyCoherentLowerPrevision`, conjugate upper prevision `conjugateUpper`, the Walley–Peng equivalence `IsWalleyCoherentLowerPrevision P_low ↔ IsSublinearExpectation 1 (conjugateUpper P_low)`, credal dual identification `credalSet_eq_dominatingExpectations`, lower-envelope attainment and representation, and the linear-coherence characterization.
4. **Vacuous previsions and `Bool` separation witnesses**: `vacuousLowerPrevision` and `vacuousUpperPrevision` on nonempty `A : Set Ω`, indicator and two-valued gamble evaluations, and a `Bool` separation witness distinguishing vacuous coherent lower previsions from linear ones.

**Main declarations**

- `PaperLib.ProbabilityTheory.instIsOrderedAddMonoidLpReal`, `PaperLib.ProbabilityTheory.bddBelow_range_lp`, `PaperLib.ProbabilityTheory.bddAbove_range_lp`, `PaperLib.ProbabilityTheory.sInf_range_le_apply`, `PaperLib.ProbabilityTheory.apply_le_sSup_range`, `PaperLib.ProbabilityTheory.sInf_range_smul_one`, `PaperLib.ProbabilityTheory.sSup_range_smul_one`, `PaperLib.ProbabilityTheory.indicatorGamble`, `PaperLib.ProbabilityTheory.twoValGamble`: ordered gamble calculus on `ℓ^∞(Ω, ℝ)`.
- `PaperLib.ProbabilityTheory.IsWalleyLinearPrevision`, `PaperLib.ProbabilityTheory.isWalleyLinearPrevision_iff_exists_positiveLinearMap`, `PaperLib.ProbabilityTheory.probOf`, `PaperLib.ProbabilityTheory.toProbContent`, `PaperLib.ProbabilityTheory.walleyLinearPrevisionEquivProbContent`: Walley linear previsions and finitely additive probability content bijection.
- `PaperLib.ProbabilityTheory.IsWalleyCoherentLowerPrevision`, `PaperLib.ProbabilityTheory.conjugateUpper`, `PaperLib.ProbabilityTheory.isWalleyCoherentLowerPrevision_iff_isSublinearExpectation`, `PaperLib.ProbabilityTheory.IsWalleyCoherentLowerPrevision.abs_sub_le`, `PaperLib.ProbabilityTheory.IsWalleyCoherentLowerPrevision.abs_conjugateUpper_sub_le`, `PaperLib.ProbabilityTheory.credalSet`, `PaperLib.ProbabilityTheory.credalSet_eq_dominatingExpectations`, `PaperLib.ProbabilityTheory.IsWalleyCoherentLowerPrevision.exists_mem_credalSet_eq`, `PaperLib.ProbabilityTheory.IsWalleyCoherentLowerPrevision.eq_sInf_credalSet`, `PaperLib.ProbabilityTheory.lowerEnvelope_isWalleyCoherentLowerPrevision`, `PaperLib.ProbabilityTheory.conjugateUpper_lowerEnvelope`, `PaperLib.ProbabilityTheory.isWalleyLinearPrevision_iff_forall_eq_conjugateUpper`: Walley–Peng coherence equivalence and Hahn–Banach credal lower-envelope duality.
- `PaperLib.ProbabilityTheory.vacuousLowerPrevision`, `PaperLib.ProbabilityTheory.vacuousUpperPrevision`, `PaperLib.ProbabilityTheory.isWalleyCoherentLowerPrevision_vacuousLowerPrevision`, `PaperLib.ProbabilityTheory.isSublinearExpectation_vacuousUpperPrevision`, `PaperLib.ProbabilityTheory.evalPositiveLinearMap`, `PaperLib.ProbabilityTheory.credalSet_vacuousLowerPrevision_eq`, `PaperLib.ProbabilityTheory.mem_credalSet_vacuousLowerPrevision_eval`, `PaperLib.ProbabilityTheory.isWalleyLinearPrevision_vacuousLowerPrevision_iff`, `PaperLib.ProbabilityTheory.mem_credalSet_vacuousLowerPrevision_univ_bool_iff`, `PaperLib.ProbabilityTheory.not_isWalleyLinearPrevision_vacuousLowerPrevision_bool`, `PaperLib.ProbabilityTheory.prodGamble`, `PaperLib.ProbabilityTheory.fstGamble`, `PaperLib.ProbabilityTheory.sndGamble`, `PaperLib.ProbabilityTheory.vacuousLowerPrevision_prodGamble`, `PaperLib.ProbabilityTheory.vacuousLowerPrevision_prodGamble_eq_lifted`, `PaperLib.ProbabilityTheory.exists_vacuousLowerPrevision_prodGamble_ne_mul_bool`: vacuous previsions, `Bool` separation witnesses, and vacuous product-box factorisation.

**Literature-linked results**

- *theorem, exact match* — Equivalence of Walley linear previsions with normalized finitely additive contents, credal envelope representation of coherent lower previsions, and vacuous product-box factorization. (106 declarations; Walley 1991; Williams 2007)

**Sources**: [de Finetti 2017](https://doi.org/10.1002/9781119286387), *Theory of Probability*; [Parthasarathy 1977](https://doi.org/10.1007/978-1-349-03365-2), *Introduction to Probability and Measure*; [Walley 1991](https://doi.org/10.1007/978-1-4899-3472-7), *Statistical Reasoning with Imprecise Probabilities*; [Williams 2007](https://doi.org/10.1016/j.ijar.2006.07.019), *Notes on conditional previsions*


### Coherent Previsions, Conditional Events, and Dutch-Book Coherence

`PaperLib.Probability.Decision.CoherentPrevision.ConditionalEvent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/CoherentPrevision/ConditionalEvent.lean) · 54 public theorems · 14 definitions · 890 lines

This module develops de Finetti's foundational theory of conditional events, assessed quantities with the called-off bet convention, and finite-gamble (Dutch-book) coherence for previsions:

1. **Conditional events**: `PaperLib.ProbabilityTheory.ConditionalEvent`, negation `neg`, unconditional embedding `ofEvent`, the called-off conditional indicator `indicator` taking value `x` outside the conditioning event, Goodman–Nguyen conditional event inclusion `IsSubEvent`, and the quasi-conjunction `quasiConjunction` of a nonempty family of conditional events.
2. **Assessed quantities**: `PaperLib.ProbabilityTheory.AssessedQuantity` bundling a simple real-valued payoff `quantity : Ω → ℝ`, a nonempty conditioning event `active : Set Ω`, and a prevision `prevision : ℝ` satisfying the called-off convention off `active`, together with constructors `ofConditional`, `ofConditionalEvent`, and `const`.
3. **Dutch-book coherence**: `PaperLib.ProbabilityTheory.IsCoherent`, symmetric no-strict-sign equivalence, pullback invariance under reindexing (`IsCoherent.comp`), bracketed bounds and convex-hull inclusion (`IsCoherent.exists_le_and_ge`, `IsCoherent.mem_convexHull_image_active`), monotonicity, linear-relation preservation, conditional-event unit-interval and Goodman–Nguyen monotonicity (`IsCoherent.prevision_le_of_isSubEvent`), extension by constant assessments (`IsCoherent.add_const`), and explicit coherent/incoherent witnesses on `Fin 3`.

**Main declarations**

- `PaperLib.ProbabilityTheory.ConditionalEvent`: conditional event `E ∣ H` with nonempty condition `H`.
- `PaperLib.ProbabilityTheory.ConditionalEvent.neg`, `PaperLib.ProbabilityTheory.ConditionalEvent.ofEvent`, `PaperLib.ProbabilityTheory.ConditionalEvent.indicator`, `PaperLib.ProbabilityTheory.ConditionalEvent.IsSubEvent`, `PaperLib.ProbabilityTheory.ConditionalEvent.quasiConjunction`: conditional event operations, called-off indicator, Goodman–Nguyen inclusion, and quasi-conjunction.
- `PaperLib.ProbabilityTheory.AssessedQuantity`: simple real quantity with nonempty active set and called-off prevision, with constructors `ofConditional`, `ofConditionalEvent`, and `const`.
- `PaperLib.ProbabilityTheory.IsCoherent`: de Finetti finite-bet Dutch-book coherence predicate.
- `PaperLib.ProbabilityTheory.isCoherent_iff_no_strict_sign`, `PaperLib.ProbabilityTheory.IsCoherent.comp`, `PaperLib.ProbabilityTheory.IsCoherent.exists_le_and_ge`, `PaperLib.ProbabilityTheory.IsCoherent.mem_convexHull_image_active`, `PaperLib.ProbabilityTheory.IsCoherent.prevision_eq_const`, `PaperLib.ProbabilityTheory.IsCoherent.prevision_le_prevision`, `PaperLib.ProbabilityTheory.IsCoherent.prevision_eq_prevision`, `PaperLib.ProbabilityTheory.IsCoherent.linear_relation`, `PaperLib.ProbabilityTheory.IsCoherent.prevision_mem_Icc_of_conditionalEvent`, `PaperLib.ProbabilityTheory.IsCoherent.prevision_eq_one_of_condition_subset`, `PaperLib.ProbabilityTheory.IsCoherent.prevision_eq_zero_of_disjoint`, `PaperLib.ProbabilityTheory.IsCoherent.prevision_le_of_isSubEvent`, `PaperLib.ProbabilityTheory.IsCoherent.add_const`: core properties of coherent previsions.
- `PaperLib.ProbabilityTheory.isCoherent_fin3ConditionalBook_half`, `PaperLib.ProbabilityTheory.not_isCoherent_fin3ConditionalBook_three_quarters`: separating witnesses on `Fin 3`.

**Literature-linked results**

- *theorem, exact match* — Dutch-book coherence characterizations, probability axioms and Bayes chain rule on conditional events, and Goodman–Nguyen partial-order properties. (54 declarations; de Finetti 2017; Coletti & Scozzafava 1996; Williams 2007)

**Sources**: [Walley 1991](https://doi.org/10.1007/978-1-4899-3472-7), *Statistical Reasoning with Imprecise Probabilities*; [Parthasarathy 1977](https://doi.org/10.1007/978-1-349-03365-2), *Introduction to Probability and Measure*; [de Finetti 2017](https://doi.org/10.1002/9781119286387), *Theory of Probability*; [Coletti & Scozzafava 1996](https://doi.org/10.1142/s021848859600007x), *Characterization of coherent conditional probabilities as a tool for their assessment and extension*; [Williams 2007](https://doi.org/10.1016/j.ijar.2006.07.019), *Notes on conditional previsions*


### Conjunctions of Conditional Events and Fréchet–Hoeffding Bounds

`PaperLib.Probability.Decision.CoherentPrevision.Conjunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/CoherentPrevision/Conjunction.lean) · 41 public theorems · 9 definitions · 1,412 lines

This module formalizes Gilio and Sanfilippo's `n`-ary conjunction of conditional events as a conditional random quantity together with its fundamental coherence, monotonicity, and Fréchet–Hoeffding properties:

1. **Conjunction of conditional events**: `PaperLib.ProbabilityTheory.conjunctionIndicator` and its `AssessedQuantity` bundle `PaperLib.ProbabilityTheory.conjunctionAssessed`, together with the binary explicit specialization `PaperLib.ProbabilityTheory.conjunctionPairIndicator` and the coherent conjunction-book predicate `PaperLib.ProbabilityTheory.IsCoherentConjunctionBook`.
2. **Constructive bottom-up existence and extension**: `IsCoherent.exists_conjunctionBook` and `IsCoherentConjunctionBook.exists_extend`, showing by induction on subset cardinality via de Finetti's Fundamental Theorem of Prevision that every coherent conditional probability assessment extends to a coherent conjunction assessment on finite families.
3. **Bounds, monotonicity, and Fréchet–Hoeffding inequalities**: `IsCoherentConjunctionBook.prevision_mem_Icc`, `IsCoherentConjunctionBook.prevision_le_of_subset`, `IsCoherentConjunctionBook.frechet_hoeffding_bounds`, and binary specialization `IsCoherentConjunctionBook.pair_frechet_hoeffding_bounds`.
4. **Unit and zero absorption laws**: `IsCoherentConjunctionBook.prevision_eq_one_iff`, `IsCoherentConjunctionBook.prevision_eq_zero_of_subset`, `IsCoherentConjunctionBook.exists_ne_zero_of_prevision_pos`, and `IsCoherentConjunctionBook.conjunction_eq_zero_iff`.
5. **Concrete `Fin 4` witness**: `isCoherentConjunctionBook_fin4` demonstrating joint satisfiability on non-trivial strictly fractional values (`x₁ = x₂ = 1 / 2`, `x₁₂ = 3 / 10`).

**Main declarations**

- `PaperLib.ProbabilityTheory.conjunctionActive`: union `⋃ i ∈ S, (e i).condition` of conditioning events.
- `PaperLib.ProbabilityTheory.conjunctionIndicator`, `PaperLib.ProbabilityTheory.conjunctionPairIndicator`, `PaperLib.ProbabilityTheory.conjunctionAssessed`: `n`-ary and binary conjunction random quantities.
- `PaperLib.ProbabilityTheory.IsCoherentConjunctionBook`: coherence of a prevision tuple `(x S)` over all nonempty subsets `S ⊆ F`.
- `PaperLib.ProbabilityTheory.IsCoherent.exists_conjunctionBook`, `PaperLib.ProbabilityTheory.IsCoherentConjunctionBook.exists_extend`: bottom-up coherent extension.
- `PaperLib.ProbabilityTheory.IsCoherentConjunctionBook.prevision_mem_Icc`, `PaperLib.ProbabilityTheory.IsCoherentConjunctionBook.prevision_le_of_subset`, `PaperLib.ProbabilityTheory.IsCoherentConjunctionBook.frechet_hoeffding_bounds`, `PaperLib.ProbabilityTheory.IsCoherentConjunctionBook.pair_frechet_hoeffding_bounds`: monotonicity and Fréchet–Hoeffding bounds.
- `PaperLib.ProbabilityTheory.IsCoherentConjunctionBook.prevision_eq_one_iff`, `PaperLib.ProbabilityTheory.IsCoherentConjunctionBook.prevision_eq_zero_of_subset`, `PaperLib.ProbabilityTheory.IsCoherentConjunctionBook.conjunction_eq_zero_iff`: unit and zero absorption criteria.
- `PaperLib.ProbabilityTheory.isCoherentConjunctionBook_fin4`: explicit non-trivial `Fin 4` witness.

**Literature-linked results**

- *theorem, exact match* — Coherence of conjunction assessments, Goodman–Nguyen monotonicity, and sharp Fréchet–Hoeffding bounds for conjunctions of conditional events. (41 declarations; Gilio & Sanfilippo 2013; Coletti & Scozzafava 1996)

**Sources**: [Walley 1991](https://doi.org/10.1007/978-1-4899-3472-7), *Statistical Reasoning with Imprecise Probabilities*; [de Finetti 2017](https://doi.org/10.1002/9781119286387), *Theory of Probability*; [Gilio & Sanfilippo 2013](https://doi.org/10.1007/s11225-013-9511-6), *Conditional Random Quantities and Compounds of Conditionals*; [Coletti & Scozzafava 1996](https://doi.org/10.1142/s021848859600007x), *Characterization of coherent conditional probabilities as a tool for their assessment and extension*


### Imprecise Decision Theory for Coherent Upper Previsions: Maximality, Γ-Maximinity, and Maximaxity

`PaperLib.Probability.Decision.CoherentPrevision.Decision` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/CoherentPrevision/Decision.lean) · 38 public theorems · 4 definitions · 574 lines

This module develops Walley's and Troffaes's imprecise decision criteria relative to a coherent upper prevision `P_up : E → ℝ` (`IsSublinearExpectation u P_up`) and conjugate lower prevision `lowerExpectation P_up` on an abstract ordered real vector space `E` with gain map `G : X → E` and decision set `S : Set X`.

**Main declarations**

- `PaperLib.ProbabilityTheory.ImpreciseStrictPref`, `PaperLib.ProbabilityTheory.impreciseStrictPref_def`, `PaperLib.ProbabilityTheory.impreciseStrictPref_iff`, `PaperLib.ProbabilityTheory.impreciseStrictPref_irrefl`, `PaperLib.ProbabilityTheory.impreciseStrictPref_asymm`, `PaperLib.ProbabilityTheory.impreciseStrictPref_trans`, `PaperLib.ProbabilityTheory.impreciseStrictPref_iff_forall_dominatingExpectations`: strict preference order and its credal expected-utility dominance characterization.
- `PaperLib.ProbabilityTheory.IsMaximalOn`, `PaperLib.ProbabilityTheory.IsMaximinOn`, `PaperLib.ProbabilityTheory.IsMaximaxOn` (with `_def`, `_iff`, `.mem`, `.not_strictPref`, `.le`): maximality, `Γ`-maximinity, and maximaxity decision criteria.
- `PaperLib.ProbabilityTheory.isMaximalOn_iff_forall_nonneg`, `PaperLib.ProbabilityTheory.isMaximalOn_iff_nonneg_sInf`, `PaperLib.ProbabilityTheory.isMaximalOn_iff_forall_exists_dominatingExpectation`, `PaperLib.ProbabilityTheory.isMaximinOn_iff_eq_sSup`, `PaperLib.ProbabilityTheory.isMaximaxOn_iff_eq_sSup`: equivalent characterizations of maximality, `Γ`-maximinity, and maximaxity.
- `PaperLib.ProbabilityTheory.IsMaximinOn.isMaximalOn`, `PaperLib.ProbabilityTheory.IsMaximaxOn.isMaximalOn`, `PaperLib.ProbabilityTheory.isMaximalOn_iff_isMaximinOn_of_map_neg`, `PaperLib.ProbabilityTheory.isMaximinOn_iff_isMaximaxOn_of_map_neg`, `PaperLib.ProbabilityTheory.IsMaximalOn.mono`, `PaperLib.ProbabilityTheory.IsMaximinOn.mono`, `PaperLib.ProbabilityTheory.IsMaximaxOn.mono`: `Γ`-maximin and maximax imply maximal, coincidence under linear previsions, and subset monotonicity.
- `PaperLib.ProbabilityTheory.impreciseStrictPref_vacuous_iff`, `PaperLib.ProbabilityTheory.isMaximinOn_vacuous_iff`, `PaperLib.ProbabilityTheory.isMaximalOn_vacuous_iff`: vacuous decision-criteria characterizations on `ℓ^∞(Ω, ℝ)`.
- `PaperLib.ProbabilityTheory.exists_isMaximalOn_and_not_isMaximinOn_fin2`, `PaperLib.ProbabilityTheory.exists_not_isMaximalOn_of_impreciseStrictPref_fin2`, `PaperLib.ProbabilityTheory.exists_isMaximinOn_and_isMaximaxOn_fin2`, `PaperLib.ProbabilityTheory.exists_isMaximalOn_not_isMaximinOn_not_isMaximaxOn_bool`, `PaperLib.ProbabilityTheory.exists_isMaximinOn_not_eAdmissible_bool`: two-act and three-act hierarchy separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Strict partial-order laws, unanimous credal-set dominance characterization of imprecise strict preference, and hierarchy among Γ-maximin, maximal, and maximax acts. (38 declarations; Walley 1991; Seidenfeld, Schervish & Kadane 1995)

**Sources**: [de Finetti 2017](https://doi.org/10.1002/9781119286387), *Theory of Probability*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Walley 1991](https://doi.org/10.1007/978-1-4899-3472-7), *Statistical Reasoning with Imprecise Probabilities*; [Seidenfeld, Schervish & Kadane 1995](https://doi.org/10.1214/aos/1034713653), *A representation of partially ordered preferences*


### p-Consistency, p-Entailment, and Conjunction Characterizations

`PaperLib.Probability.Decision.CoherentPrevision.PEntailment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/CoherentPrevision/PEntailment.lean) · 26 public theorems · 6 definitions · 851 lines

This module develops Adams's and Gilio's probabilistic consistency (`p`-consistency) and probabilistic entailment (`p`-entailment) for finite families of conditional events, together with the Gilio–Sanfilippo characterization via conjunctions of conditional events:

1. **`p`-consistency**: `PaperLib.ProbabilityTheory.IsPConsistent`, subset monotonicity, singleton, pointwise, quasi-conjunction, and conjunction-book characterizations.
2. **`p`-entailment**: `PaperLib.ProbabilityTheory.PEntails`, premise monotonicity, tautology and quasi-conjunction criteria, the Adams–Gilio characterization, and singleton specialization.
3. **Conjunction characterizations**: pointwise dominance, conjunction absorption, and the exact equivalences `pEntails_iff_conjunction_eq` and `pEntails_iff_conjunction_le`.
4. **Concrete `Fin 4` witnesses**: nontrivial two-premise Modus Ponens (`fin4ModusPonensBook`) and a transitivity failure witness (`fin4TransitivityBook`).

**Main declarations**

- `PaperLib.ProbabilityTheory.IsPConsistent`, `PaperLib.ProbabilityTheory.isPConsistent_iff_forall_exists`, `PaperLib.ProbabilityTheory.isPConsistent_iff_quasiConjunction`, `PaperLib.ProbabilityTheory.isPConsistent_iff_conjunctionBook_one`: `p`-consistency and its characterizations.
- `PaperLib.ProbabilityTheory.PEntails`, `PaperLib.ProbabilityTheory.PEntails.mono`, `PaperLib.ProbabilityTheory.pEntails_iff_condition_subset_or_exists_quasiConjunction`, `PaperLib.ProbabilityTheory.pEntails_singleton_iff`: `p`-entailment and the Adams–Gilio quasi-conjunction characterization.
- `PaperLib.ProbabilityTheory.conjunctionIndicator_le_of_pEntails`, `PaperLib.ProbabilityTheory.conjunctionIndicator_insert_eq_of_pEntails`, `PaperLib.ProbabilityTheory.pEntails_iff_conjunction_eq`, `PaperLib.ProbabilityTheory.pEntails_iff_conjunction_le`: conjunction characterizations of `p`-entailment.
- `PaperLib.ProbabilityTheory.pEntails_fin4ModusPonensBook`, `PaperLib.ProbabilityTheory.not_pEntails_fin4TransitivityBook`: concrete `Fin 4` witnesses.

**Literature-linked results**

- *theorem, exact match* — Quasi-conjunction and conjunction-book characterizations of p-consistency and Adams–Gilio–Sanfilippo characterizations of p-entailment. (26 declarations; Gilio & Sanfilippo 2013; Coletti & Scozzafava 1996)

**Sources**: [Walley 1991](https://doi.org/10.1007/978-1-4899-3472-7), *Statistical Reasoning with Imprecise Probabilities*; [de Finetti 2017](https://doi.org/10.1002/9781119286387), *Theory of Probability*; [Gilio & Sanfilippo 2013](https://doi.org/10.1007/s11225-013-9511-6), *Conditional Random Quantities and Compounds of Conditionals*; [Coletti & Scozzafava 1996](https://doi.org/10.1142/s021848859600007x), *Characterization of coherent conditional probabilities as a tool for their assessment and extension*


### Fundamental Extension Theorem, Stratified Coherence, and p-Consistency

`PaperLib.Probability.Decision.CoherentPrevision.Representation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/CoherentPrevision/Representation.lean) · 21 public theorems · 6 definitions · 976 lines

Flags: 2 formalization caveats

This module develops de Finetti's extension theory and structural coherence criteria on top of `PaperLib.Probability.Decision.CoherentPrevision.ConditionalEvent`:

1. **Lower and upper coherent previsions**: `PaperLib.ProbabilityTheory.lowerSeparatingSet`, `PaperLib.ProbabilityTheory.upperSeparatingSet`, `PaperLib.ProbabilityTheory.lowerPrevision`, and `PaperLib.ProbabilityTheory.upperPrevision`, defining the sharp interval of coherent extensions for a finite-range payoff `X : Ω → ℝ` conditioned on a nonempty event `H`.
2. **de Finetti's Fundamental Theorem of Prevision**: nonemptiness and mutual ordering of the separating sets, `lowerPrevision ≤ upperPrevision`, exact characterization of coherent one-step extensions (`IsCoherent.coherent_extend_iff_mem_Icc`), and inductive existence of coherent extensions to arbitrary finite families (`IsCoherent.exists_coherent_extend_of_finite`).
3. **Stratified layer and quasi-conjunction criteria**: sufficient stratified weighted-layer criterion (`IsCoherent.of_stratified_layers`), finite-measure single-layer specialization (`IsCoherent.of_nonneg_weights`), and exact characterization of coherent constant-`1` conditional probability assessments via quasi-conjunctions (`isCoherent_const_one_iff_forall_exists`, `isCoherent_const_one_iff_quasiConjunction`).
4. **Separating finite-space witnesses**: explicit `Fin 3` witness with a strict gap `lowerPrevision < upperPrevision` (`strict_prevision_gap_fin3`) and a two-layer stratified coherence witness (`isCoherent_fin3TwoLayerBook`).

**Main declarations**

- `PaperLib.ProbabilityTheory.lowerSeparatingSet`, `PaperLib.ProbabilityTheory.upperSeparatingSet`, `PaperLib.ProbabilityTheory.lowerPrevision`, `PaperLib.ProbabilityTheory.upperPrevision`: lower/upper separating sets and coherent prevision bounds.
- `PaperLib.ProbabilityTheory.IsCoherent.lowerSeparatingSet_nonempty`, `PaperLib.ProbabilityTheory.IsCoherent.upperSeparatingSet_nonempty`, `PaperLib.ProbabilityTheory.IsCoherent.lowerSeparatingSet_le_upperSeparatingSet`, `PaperLib.ProbabilityTheory.IsCoherent.lowerPrevision_le_upperPrevision`, `PaperLib.ProbabilityTheory.IsCoherent.coherent_extend_iff_mem_Icc`, `PaperLib.ProbabilityTheory.IsCoherent.exists_coherent_extend_of_finite`: de Finetti's Fundamental Theorem of Prevision.
- `PaperLib.ProbabilityTheory.IsCoherent.of_stratified_layers`, `PaperLib.ProbabilityTheory.IsCoherent.of_nonneg_weights`, `PaperLib.ProbabilityTheory.isCoherent_const_one_iff_forall_exists`, `PaperLib.ProbabilityTheory.isCoherent_const_one_iff_quasiConjunction`: stratified-layer and quasi-conjunction coherence criteria.
- `PaperLib.ProbabilityTheory.strict_prevision_gap_fin3`, `PaperLib.ProbabilityTheory.isCoherent_fin3TwoLayerBook`: concrete `Fin 3` witnesses.

**Literature-linked results**

- *theorem, exact match* — de Finetti's fundamental extension theorem for coherent conditional previsions and stratified Krauss–Dubins–Coletti–Scozzafava coherence criteria. (21 declarations; de Finetti 2017; Coletti & Scozzafava 1996; Williams 2007)

**Sources**: [Walley 1991](https://doi.org/10.1007/978-1-4899-3472-7), *Statistical Reasoning with Imprecise Probabilities*; [Parthasarathy 1977](https://doi.org/10.1007/978-1-349-03365-2), *Introduction to Probability and Measure*; [de Finetti 2017](https://doi.org/10.1002/9781119286387), *Theory of Probability*; [Coletti & Scozzafava 1996](https://doi.org/10.1142/s021848859600007x), *Characterization of coherent conditional probabilities as a tool for their assessment and extension*; [Williams 2007](https://doi.org/10.1016/j.ijar.2006.07.019), *Notes on conditional previsions*


### Continuity from Below, the Fatou Property, and Föllmer–Schied Duality on $L^\infty$

`PaperLib.Probability.Decision.ConvexRiskDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/ConvexRiskDuality.lean) · 36 public theorems · 7 definitions · 1,262 lines

This module develops the order-topological continuity properties and robust dual representation of convex risk measures on $L^\infty(\Omega, \mathcal{F}, \mu)$ in the loss convention. We prove that continuity from below implies the Fatou property on $L^\infty(\mu)$, establish the Föllmer–Schied representation theorem for Fatou convex risk measures via the Krein–Šmulian separation theorem in the weak-star dual $L^\infty(\mu) \cong (L^1(\mu))^*$, and construct both a non-vacuous continuous-from-below convex risk measure (`essSupRisk`) and a sharpness witness on $(\mathbb{N}, \sum_n 2^{-(n+1)}\delta_n)$ (`essLimsup`) showing that continuity from below cannot be omitted.

**Main declarations**

- `ProbabilityTheory.IsContinuousFromBelowLp`, `ProbabilityTheory.IsFatouLp`: continuity from below and the Fatou property on `Lp ℝ ∞ μ`.
- `ProbabilityTheory.IsMonetaryRiskMeasure.abs_sub_le_norm`: uniform $L^\infty$-Lipschitz bound `|ρ f - ρ g| ≤ ‖f - g‖`.
- `ProbabilityTheory.IsMonetaryRiskMeasure.isFatouLp_of_isContinuousFromBelowLp`: continuity from below implies the Fatou property.
- `ProbabilityTheory.convexConjugateProb`: minimal penalty function on measures `ν`.
- `ProbabilityTheory.IsConvexRiskMeasure.eq_sSup_integral_sub_convexConjugateProb_of_isFatouLp`, `ProbabilityTheory.IsConvexRiskMeasure.eq_sSup_integral_sub_convexConjugateProb`: Föllmer–Schied robust dual representation of Fatou and continuous-from-below convex risk measures on `L^∞(μ)`.
- `ProbabilityTheory.essSupRisk`, `ProbabilityTheory.natGeomMeasure`, `ProbabilityTheory.essLimsup`: non-vacuity and sharpness witnesses.

**Sources**: [Föllmer & Penner 2006](https://doi.org/10.1524/stnd.2006.24.1.61), *Convex risk measures and the dynamics of their penalty functions*; [Cheridito, Delbaen & Kupper 2006](https://doi.org/10.1214/ejp.v11-302), *Dynamic Monetary Risk Measures for Bounded Discrete-Time Processes*; [Delbaen 2000](https://doi.org/10.1007/bf02809088), *Coherent risk measures*; [Biagini & Frittelli 2009](https://doi.org/10.1007/978-3-642-02608-9_1), *On the Extension of the Namioka-Klee Theorem and on the Fatou Property for Risk Measures*; [Kaina & Rüschendorf 2008](https://doi.org/10.1007/s00186-008-0248-3), *On convex risk measures on L_p-spaces*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*


### Cumulative Prospect Theory Risk Measure

`PaperLib.Probability.Decision.CumulativeProspectRisk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/CumulativeProspectRisk.lean) · 58 public theorems · 9 definitions · 1,210 lines

This module develops the Cumulative Prospect Theory (CPT) risk valuation functional of Tversky and Kahneman on arbitrary probability spaces and finite discrete probability laws:

1. **CPT utility and probability weighting predicates** (`ProbabilityTheory.IsCPTUtility`, `ProbabilityTheory.IsCPTWeight`): continuous nonnegative gain and loss utility functions vanishing on the opposite half-line with appropriate monotonicity, and Lipschitz nondecreasing probability distortion weights on `[0, 1]` fixing `0` and `1`.
2. **Continuous and discrete CPT functionals** (`ProbabilityTheory.cptPosPart`, `ProbabilityTheory.cptNegPart`, `ProbabilityTheory.cptRisk`, `ProbabilityTheory.discreteMeasure`, `ProbabilityTheory.discreteCptRisk`): Choquet-style tail integrals, integrability under bounded first moments of transformed gains and losses, and finite-support order-statistic sums.
3. **Calculus, bridges, and counterexamples**: monotonicity (`ProbabilityTheory.cptRisk_mono`), conditional positive homogeneity (`ProbabilityTheory.cptRisk_smul_of_posHom`), exact reduction to expectation under linear utilities and identity weights (`ProbabilityTheory.cptRisk_eq_integral_of_id`), constant evaluation (`ProbabilityTheory.cptRisk_const`), uniform Lipschitz perturbation bounds (`ProbabilityTheory.abs_cptRisk_sub_le_of_lipschitz`), equivalence between `ProbabilityTheory.discreteCptRisk` and `ProbabilityTheory.cptRisk` on finite atomic measures (`ProbabilityTheory.discreteCptRisk_eq_cptRisk`), Tversky–Kahneman and Prelec weighting functions (`ProbabilityTheory.tkWeight`, `ProbabilityTheory.prelecWeight`), and finite non-coherence counterexamples (`Fin 2`).

**Main declarations**

- `ProbabilityTheory.IsCPTUtility`, `ProbabilityTheory.IsCPTWeight`: CPT utility and weighting function predicates.
- `ProbabilityTheory.cptPosPart`, `ProbabilityTheory.cptNegPart`, `ProbabilityTheory.cptRisk`: Choquet gain integral, loss integral, and signed CPT valuation.
- `ProbabilityTheory.discreteMeasure`, `ProbabilityTheory.discreteCptRisk`: atomic finite probability measure and discrete finite-support CPT sum for monotone outcomes.
- `ProbabilityTheory.tkWeight`, `ProbabilityTheory.prelecWeight`: Tversky–Kahneman and Prelec probability weighting functions.
- `ProbabilityTheory.cptRisk_mono`, `ProbabilityTheory.cptRisk_smul_of_posHom`, `ProbabilityTheory.cptRisk_eq_integral_of_id`, `ProbabilityTheory.cptRisk_const`, `ProbabilityTheory.abs_cptRisk_sub_le_of_lipschitz`, `ProbabilityTheory.discreteCptRisk_eq_cptRisk`, `ProbabilityTheory.not_isCoherentRiskMeasure_cptRisk_fin2`: core CPT analytic identities, discrete-continuous bridge, and failure of translation invariance and subadditivity.

**Sources**: [Kahneman & Tversky 1979](https://doi.org/10.2307/1914185), *Prospect Theory: An Analysis of Decision under Risk*; [Prelec 1998](https://doi.org/10.2307/2998573), *The Probability Weighting Function*; [Schmeidler 1989](https://doi.org/10.2307/1911053), *Subjective Probability and Expected Utility without Additivity*; [Wang, Wei & Willmot 2018](https://doi.org/10.1287/moor.2019.1020), *Characterization, Robustness and Aggregation of Signed Choquet Integrals*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Berger 1985](https://doi.org/10.1007/978-1-4757-4286-2), *Statistical Decision Theory and Bayesian Analysis*


### Centered Gumbel Noise and the Multinomial Logit Model

`PaperLib.Probability.Decision.DiscreteChoice.Logit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/DiscreteChoice/Logit.lean) · 17 public theorems · 1 definitions · 458 lines

Flags: 1 formalization caveat

This module specializes the additive random utility surplus and Williams–Daly–Zachary framework of `PaperLib.Probability.Decision.DiscreteChoice.Surplus` to independent centered Gumbel shocks $\varepsilon_j \sim \mathrm{Gumbel}(-\gamma / \beta, 1 / \beta)$ ($\beta > 0$):

1. **Centered Gumbel law**: `ProbabilityTheory.centeredGumbelMeasure β` defines `TauCeti.Probability.gumbelMeasure (-(1 / β) * Real.eulerMascheroniConstant) (1 / β)`, which for `β > 0` is an atomless probability measure with integrable identity and mean `0` (and equals `0` for `β ≤ 0`).
2. **Multinomial logit surplus and choice probabilities**: for i.i.d. `centeredGumbelMeasure β` noise on a nonempty finite alternative set `ι`, `ε` is tie-free (`ProbabilityTheory.isTieFree_of_centeredGumbelMeasure`), the realized maximum `Finset.univ.sup' Finset.univ_nonempty (fun j ↦ u j + ε j ω)` has shifted Gumbel law (`ProbabilityTheory.hasLaw_sup'_add_of_centeredGumbelMeasure`), expected surplus equals `β⁻¹ * Finset.univ.logSumExp (fun j ↦ β * u j)` (`ProbabilityTheory.surplusFun_eq_inv_mul_logSumExp`), weak and strict choice probabilities equal `Finset.univ.softmax (fun j ↦ β * u j) i` (`ProbabilityTheory.choiceProb_eq_softmax_of_centeredGumbelMeasure`, `ProbabilityTheory.strictChoiceProb_eq_softmax_of_centeredGumbelMeasure`), and direct differentiation recovers the softmax gradient and coordinate derivatives (`ProbabilityTheory.hasFDerivAt_inv_mul_logSumExp`, `ProbabilityTheory.hasDerivAt_inv_mul_logSumExp_single`).
3. **Product-space specializations and non-vacuity witnesses**: explicit evaluations on `Measure.pi (fun _ : ι ↦ centeredGumbelMeasure β)` and concrete `Fin 2` witnesses at `β = 1` for `u = 0` (`surplusFun = Real.log 2`, `choiceProb = 1 / 2`) and `u = ![0, Real.log 2]` (`surplusFun = Real.log 3`, `choiceProb 0 = 1 / 3`, `choiceProb 1 = 2 / 3`).

**Main declarations**

- `ProbabilityTheory.centeredGumbelMeasure`, `ProbabilityTheory.centeredGumbelMeasure_def`, `ProbabilityTheory.centeredGumbelMeasure_of_nonpos`, `ProbabilityTheory.isProbabilityMeasure_centeredGumbelMeasure`, `ProbabilityTheory.nullSingletonClass_centeredGumbelMeasure`, `ProbabilityTheory.integrable_id_centeredGumbelMeasure`, `ProbabilityTheory.integral_id_centeredGumbelMeasure`
- `ProbabilityTheory.isTieFree_of_centeredGumbelMeasure`, `ProbabilityTheory.hasLaw_sup'_add_of_centeredGumbelMeasure`, `ProbabilityTheory.surplusFun_eq_inv_mul_logSumExp`, `ProbabilityTheory.surplusFun_pi_centeredGumbelMeasure`, `ProbabilityTheory.choiceProb_eq_softmax_of_centeredGumbelMeasure`, `ProbabilityTheory.strictChoiceProb_eq_softmax_of_centeredGumbelMeasure`, `ProbabilityTheory.choiceProb_pi_centeredGumbelMeasure`, `ProbabilityTheory.hasFDerivAt_inv_mul_logSumExp`, `ProbabilityTheory.hasDerivAt_inv_mul_logSumExp_single`
- `ProbabilityTheory.surplusFun_pi_centeredGumbel_fin2_zero`, `ProbabilityTheory.choiceProb_pi_centeredGumbel_fin2_log_two`

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Hastie, Tibshirani & Friedman 2009](https://doi.org/10.1007/978-0-387-84858-7), *The Elements of Statistical Learning*; [Dagsvik 1994](https://doi.org/10.2307/2951512), *Discrete and Continuous Choice, Max-Stable Processes, and Independence from Irrelevant Attributes*; [Börsch-Supan 1990](https://doi.org/10.1016/0304-4076(90)90126-e), *On the compatibility of nested logit models with utility maximization*; [Brown & Walker 1989](https://doi.org/10.2307/1913773), *The Random Utility Hypothesis and Inference in Demand Systems*


### Ranking-Based Discrete Choice Models, Assortment Regularity, and Consistent Choice Tuples

`PaperLib.Probability.Decision.DiscreteChoice.RankingChoice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/DiscreteChoice/RankingChoice.lean) · 44 public theorems · 5 definitions · 495 lines

This module formalizes finite ranking-based discrete choice models (random preference distributions over permutations $\Sigma = \mathrm{Perm}(\alpha)$) on a finite linearly ordered alternative set $\alpha$:

1. **Top-choice ranking sets** (`ProbabilityTheory.topChoiceFinset`): for an assortment $S \subseteq \alpha$ and alternative $i \in \alpha$, the set $\mathcal{D}_i(S)$ of permutations $\sigma$ preferring $i$ over every $j \in S$, together with minimum-rank equivalence, disjointness, partitioning over nonempty assortments, and assortment monotonicity.
2. **Choice probabilities and expected revenues** (`ProbabilityTheory.rankingChoiceProb`, `ProbabilityTheory.rankingExpectedRevenue`): finite mixture probabilities and linear expected revenues over rankings, establishing simplex conservation (`ProbabilityTheory.IsProbDist`), regularity (antitonicity under assortment enlargement), continuity in ranking weights, and min/max revenue bounds.
3. **Consistent choice tuples** (`ProbabilityTheory.tupleRankings`, `ProbabilityTheory.consistentChoiceTuples`): joint preference intersections across an indexed collection of past assortments and exact partitioning of the permutation group.
4. **Non-vacuity witnesses on `Fin 2`**: genuine ranking-mixture distribution exhibiting strict regularity contraction and consistent vs. inconsistent choice tuples.

**Main declarations**

- `ProbabilityTheory.topChoiceFinset`, `ProbabilityTheory.topChoiceFinset_def`, `ProbabilityTheory.mem_topChoiceFinset`, `ProbabilityTheory.mem_topChoiceFinset_iff_lt`, `ProbabilityTheory.mem_topChoiceFinset_iff_inf'`, `ProbabilityTheory.disjoint_topChoiceFinset`, `ProbabilityTheory.biUnion_topChoiceFinset`, `ProbabilityTheory.topChoiceFinset_subset_of_subset`
- `ProbabilityTheory.rankingChoiceProb`, `ProbabilityTheory.rankingChoiceProb_def`, `ProbabilityTheory.rankingChoiceProb_eq_zero_of_notMem`, `ProbabilityTheory.isProbDist_rankingChoiceProb`, `ProbabilityTheory.rankingChoiceProb_antitone_assortment`, `ProbabilityTheory.continuous_rankingChoiceProb`
- `ProbabilityTheory.rankingExpectedRevenue`, `ProbabilityTheory.rankingExpectedRevenue_def`, `ProbabilityTheory.rankingExpectedRevenue_eq_sum_assortment`, `ProbabilityTheory.continuous_rankingExpectedRevenue`, `ProbabilityTheory.inf'_le_rankingExpectedRevenue`, `ProbabilityTheory.rankingExpectedRevenue_le_sup'`
- `ProbabilityTheory.tupleRankings`, `ProbabilityTheory.consistentChoiceTuples`, `ProbabilityTheory.biUnion_tupleRankings`, `ProbabilityTheory.biUnion_tupleRankings_inter_topChoice`
- `ProbabilityTheory.rankingChoice_fin2_witness`, `ProbabilityTheory.tupleRankings_fin2_witness`

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Mitzenmacher & Upfal 2005](https://doi.org/10.1017/cbo9780511813603), *Probability and Computing: Randomized Algorithms and Probabilistic Analysis*; [Berbeglia & Joret 2015](https://doi.org/10.1007/s00453-019-00610-8), *Assortment Optimisation Under a General Discrete Choice Model: A Tight Analysis of Revenue-Ordered Assortments*; [Kitamura & Stoye 2018](https://doi.org/10.3982/ecta14478), *Nonparametric Analysis of Random Utility Models*; [Varian 1982](https://doi.org/10.2307/1912771), *The Nonparametric Approach to Demand Analysis*


### Random Utility Expected Surplus, Choice Probabilities, and the Williams–Daly–Zachary Theorem

`PaperLib.Probability.Decision.DiscreteChoice.Surplus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/DiscreteChoice/Surplus.lean) · 45 public theorems · 4 definitions · 1,275 lines

This module develops the general theory of expected surplus and discrete choice probabilities for additive random utility models $U_j(\omega) = u_j + \varepsilon_j(\omega)$ over a nonempty finite alternative set $\iota$:

1. **Tie-free noise, expected surplus, and choice probabilities**: `ProbabilityTheory.IsTieFree` captures almost-sure absence of constant-shift ties $\varepsilon_i - \varepsilon_j = c$ ($i \neq j$), alongside the expected surplus functional `ProbabilityTheory.surplusFun` and weak/strict choice probabilities `ProbabilityTheory.choiceProb` and `ProbabilityTheory.strictChoiceProb`.
2. **Tie-free criteria and simplex laws**: Absolute continuity of the joint noise vector with respect to Lebesgue measure (`ProbabilityTheory.IsTieFree.of_absolutelyContinuous`) and pairwise independence of atomless marginals (`ProbabilityTheory.IsTieFree.of_pairwise_indepFun_noAtoms`) both imply `IsTieFree`. Under `IsTieFree`, weak and strict choice probabilities agree (`ProbabilityTheory.choiceProb_eq_strictChoiceProb`) and sum to `1` (`ProbabilityTheory.sum_choiceProb`).
3. **Integrability, convexity, Lipschitz, and recession properties**: Finite-maximum integrability (`ProbabilityTheory.integrable_sup'_add`), constant-shift equivariance, monotonicity, `1`-Lipschitz continuity (`ProbabilityTheory.lipschitzWith_surplusFun`), global convexity (`ProbabilityTheory.convexOn_univ_surplusFun`), and the recession slope `TauCeti.recessionFun` (`ProbabilityTheory.recessionFun_surplusFun`).
4. **Williams–Daly–Zachary theorem and `C¹` regularity**: Without any tie-free hypothesis, right and left directional difference quotients of `surplusFun` converge to `choiceProb` and `strictChoiceProb` respectively (`ProbabilityTheory.tendsto_surplusFun_pos_quotient`, `ProbabilityTheory.tendsto_surplusFun_neg_quotient`). Under `IsTieFree`, `surplusFun` is Fréchet differentiable with derivative given by the choice-probability vector (`ProbabilityTheory.hasFDerivAt_surplusFun`, `ProbabilityTheory.hasGradientAt_surplusFun_euclidean`), hence globally `ContDiff ℝ 1` (`ProbabilityTheory.contDiff_one_surplusFun`), and `choiceProb` is continuous (`ProbabilityTheory.continuous_choiceProb`).
5. **Non-vacuity and sharpness witnesses**: Independent `uniformMeasure 0 1` noise on `Fin 2` yields a tie-free, `C¹` surplus functional with simplex choice probabilities (`ProbabilityTheory.fin2_uniform_isTieFree_contDiff`), whereas deterministic zero noise fails differentiability at `0` (`ProbabilityTheory.fin2_zero_noise_not_differentiableAt`).

**Main declarations**

- `ProbabilityTheory.IsTieFree`, `ProbabilityTheory.isTieFree_def`, `ProbabilityTheory.isTieFree_iff`, `ProbabilityTheory.isTieFree_zero_measure`
- `ProbabilityTheory.surplusFun`, `ProbabilityTheory.surplusFun_def`, `ProbabilityTheory.surplusFun_zero_measure`, `ProbabilityTheory.surplusFun_unique`
- `ProbabilityTheory.choiceProb`, `ProbabilityTheory.choiceProb_def`, `ProbabilityTheory.choiceProb_zero_measure`, `ProbabilityTheory.choiceProb_nonneg`, `ProbabilityTheory.choiceProb_le_one`, `ProbabilityTheory.choiceProb_add_const`, `ProbabilityTheory.choiceProb_unique`
- `ProbabilityTheory.strictChoiceProb`, `ProbabilityTheory.strictChoiceProb_def`, `ProbabilityTheory.strictChoiceProb_zero_measure`, `ProbabilityTheory.strictChoiceProb_nonneg`, `ProbabilityTheory.strictChoiceProb_le_one`, `ProbabilityTheory.strictChoiceProb_add_const`, `ProbabilityTheory.strictChoiceProb_unique`
- `ProbabilityTheory.IsTieFree.of_absolutelyContinuous`, `ProbabilityTheory.IsTieFree.of_pairwise_indepFun_noAtoms`, `ProbabilityTheory.IsTieFree.ae_ne_sub`, `ProbabilityTheory.IsTieFree.ae_unique_maximizer`, `ProbabilityTheory.choiceProb_eq_strictChoiceProb`, `ProbabilityTheory.sum_choiceProb`
- `ProbabilityTheory.integrable_sup'_add`, `ProbabilityTheory.surplusFun_add_const`, `ProbabilityTheory.surplusFun_add_shift`, `ProbabilityTheory.surplusFun_mono`, `ProbabilityTheory.surplusFun_le_add_sup'`, `ProbabilityTheory.add_inf'_le_surplusFun`, `ProbabilityTheory.lipschitzWith_surplusFun`, `ProbabilityTheory.convexOn_univ_surplusFun`, `ProbabilityTheory.tendsto_recessionQuotient_surplusFun`, `ProbabilityTheory.recessionFun_surplusFun`, `ProbabilityTheory.choiceProb_eq_zero_of_ae_abs_le`
- `ProbabilityTheory.tendsto_surplusFun_pos_quotient`, `ProbabilityTheory.tendsto_surplusFun_neg_quotient`, `ProbabilityTheory.hasDerivAt_surplusFun_add_mul_single`, `ProbabilityTheory.hasFDerivAt_surplusFun`, `ProbabilityTheory.hasGradientAt_surplusFun_euclidean`, `ProbabilityTheory.differentiable_surplusFun`, `ProbabilityTheory.contDiff_one_surplusFun`, `ProbabilityTheory.continuous_choiceProb`
- `ProbabilityTheory.fin2_uniform_isTieFree_contDiff`, `ProbabilityTheory.fin2_zero_noise_not_differentiableAt`

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Börsch-Supan 1990](https://doi.org/10.1016/0304-4076(90)90126-e), *On the compatibility of nested logit models with utility maximization*; [Dagsvik 1994](https://doi.org/10.2307/2951512), *Discrete and Continuous Choice, Max-Stable Processes, and Independence from Irrelevant Attributes*; [Brown & Walker 1989](https://doi.org/10.2307/1913773), *The Random Utility Hypothesis and Inference in Demand Systems*


### First-Order Stochastic Dominance, Mean-Variance Risk, and Disutility Risk Measures

`PaperLib.Probability.Decision.DisutilityRisk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/DisutilityRisk.lean) · 48 public theorems · 5 definitions · 1,001 lines

This module extends `PaperLib.Probability.Decision.RiskMeasure` with:

1. **First-order stochastic dominance monotonicity** for Value-at-Risk and Expected Shortfall ($\mathrm{CVaR}$), bridging `ProbabilityTheory.IsStochasticallyDominated` to quantile inequalities, tail-probability inequalities, and almost-sure dominance.
2. **Conditional tail-expectation and endpoint-limit theorems** for Expected Shortfall ($\mathrm{CVaR}$): exact tail-average representation at atomless quantiles, $\alpha \to 0^+$ convergence to the expectation, and $\alpha \to 1^-$ convergence to the essential supremum.
3. **Mean-variance risk functional** `ProbabilityTheory.meanVarianceRisk` and `ProbabilityTheory.rvMeanVarianceRisk`, establishing convexity for $\lambda \ge 0$, cash-translation equivariance, quadratic scaling, and sharp finite counterexamples showing failure of monotonicity and positive homogeneity for every $\lambda > 0$.
4. **Disutility (optimized certainty equivalent) risk functional** `ProbabilityTheory.disutilityObj`, `ProbabilityTheory.disutilityRisk`, and `ProbabilityTheory.rvDisutilityRisk`, establishing translation invariance, monotonicity under both almost-sure dominance and first-order stochastic dominance, convexity, conditional positive homogeneity, exact specialization to Expected Shortfall ($\mathrm{CVaR}$) and entropic risk, and sharp counterexamples to positive homogeneity for non-homogeneous disutilities.

**Main declarations**

- `ProbabilityTheory.isStochasticallyDominated_iff_quantile_le`, `ProbabilityTheory.IsStochasticallyDominated.valueAtRisk_le`, `ProbabilityTheory.IsStochasticallyDominated.expectedShortfall_le`, `ProbabilityTheory.rvValueAtRisk_le_of_isStochasticallyDominated`, `ProbabilityTheory.rvExpectedShortfall_le_of_isStochasticallyDominated`: first-order stochastic dominance calculus for Value-at-Risk and Expected Shortfall.
- `ProbabilityTheory.expectedShortfall_eq_tail_integral`, `ProbabilityTheory.expectedShortfall_eq_cond_tail_integral`, `ProbabilityTheory.rvExpectedShortfall_eq_tail_integral`, `ProbabilityTheory.rvExpectedShortfall_eq_cond_tail_integral`, `ProbabilityTheory.tendsto_expectedShortfall_nhdsGT_zero`, `ProbabilityTheory.tendsto_expectedShortfall_nhdsLT_one_of_ae_le_of_cdf_lt_one`: conditional tail expectation representation and endpoint limits of Expected Shortfall.
- `ProbabilityTheory.meanVarianceRisk`, `ProbabilityTheory.rvMeanVarianceRisk`, `ProbabilityTheory.rvMeanVarianceRisk_add_const`, `ProbabilityTheory.rvMeanVarianceRisk_const_smul`, `ProbabilityTheory.rvMeanVarianceRisk_convex_le`, `ProbabilityTheory.rvMeanVarianceRisk_not_monotone_fin2`, `ProbabilityTheory.rvMeanVarianceRisk_not_posHom_fin2`: mean-variance risk functional and its convexity, cash-translation equivariance, and counterexamples to monotonicity and homogeneity.
- `ProbabilityTheory.disutilityObj`, `ProbabilityTheory.disutilityRisk`, `ProbabilityTheory.rvDisutilityRisk`, `ProbabilityTheory.rvDisutilityRisk_add_const`, `ProbabilityTheory.rvDisutilityRisk_mono_ae`, `ProbabilityTheory.rvDisutilityRisk_le_of_isStochasticallyDominated`, `ProbabilityTheory.rvDisutilityRisk_convex_le`, `ProbabilityTheory.rvDisutilityRisk_const_mul_of_posHom`, `ProbabilityTheory.rvDisutilityRisk_cvarDisutility_eq_rvExpectedShortfall`, `ProbabilityTheory.rvDisutilityRisk_expSubId_eq_entropicRisk`, `ProbabilityTheory.rvDisutilityRisk_expSubId_not_posHom_fin2`: disutility risk measures, coherence/convexity properties, CVaR specialization, and non-homogeneity counterexamples.

**Sources**: [Ogryczak & Ruszczyński 1999](https://doi.org/10.1016/s0377-2217(98)00167-2), *From stochastic dominance to mean-risk models: Semideviations as risk measures*; [Rockafellar & Uryasev 2013](https://doi.org/10.1016/j.sorms.2013.03.001), *The fundamental risk quadrangle in risk management, optimization and statistical estimation*; [Natarajan, Pachamanova & Sim 2009](https://doi.org/10.1287/opre.1080.0683), *Constructing Risk Measures from Uncertainty Sets*; [Uryasev 2002](https://doi.org/10.1109/cifer.2000.844598), *Conditional value-at-risk: optimization algorithms and applications*; [Acerbi, Nordio & Sirtori 2001](https://doi.org/10.48550/arxiv.cond-mat/0102304), *Expected Shortfall as a Tool for Financial Risk Management*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Primal Attainment and Characterizing Equations for $f$-Divergence Induced Risk Measures

`PaperLib.Probability.Decision.DivergenceAttainment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/DivergenceAttainment.lean) · 4 public theorems · 0 definitions · 587 lines

This module establishes the Dommel--Pichler primal infimum attainment and primal--dual characterizing-equation optimality theorems for `ProbabilityTheory.fDivRisk` on arbitrary probability spaces $(\Omega, P)$:

- `ProbabilityTheory.exists_isMin_fDivRiskObj_of_prob_essSup_lt`: exact attainment `(tStar, μStar)` with `0 < tStar` of the primal variational infimum defining `fDivRisk P φ δ X` whenever $\delta > 0$, $\phi$ is finite on $(0, \infty)$, $X \le M$ $P$-a.e. with $M = \mathrm{ess\,sup}_P X$, and $P(X \ge M) < 1 - \bar{\alpha}(\phi, \delta)$.
- `ProbabilityTheory.mem_subdifferential_divConjugate_of_hasDerivAt`: subgradient membership in $\partial\psi(y_0)$ from real differentiability of `(divConjugate φ ·).toReal` at $y_0$.
- `ProbabilityTheory.fDivRisk_eq_dual_of_characterizingEq` and `ProbabilityTheory.fDivRisk_eq_primal_formula_of_characterizingEq`: primal--dual optimality and closed-form evaluation from the Dommel--Pichler characterizing equations.

**Main declarations**

- `ProbabilityTheory.exists_isMin_fDivRiskObj_of_prob_essSup_lt`
- `ProbabilityTheory.mem_subdifferential_divConjugate_of_hasDerivAt`
- `ProbabilityTheory.fDivRisk_eq_dual_of_characterizingEq`
- `ProbabilityTheory.fDivRisk_eq_primal_formula_of_characterizingEq`

**Sources**: [Shapiro 2017](https://doi.org/10.1137/16m1058297), *Distributionally Robust Stochastic Programming*; [Ararat, Hamel & Rudloff 2017](https://doi.org/10.1142/s0219024917500261), *Set-Valued Shortfall and Divergence Risk Measures*; [Zhang 2004](https://doi.org/10.1162/08997660460734047), *Divergence Function, Duality, and Convex Analysis*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Finite-State Strong Duality and Dual Attainment for $f$-Divergence Induced Risk Measures

`PaperLib.Probability.Decision.DivergenceDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/DivergenceDuality.lean) · 27 public theorems · 3 definitions · 1,208 lines

This module establishes the dual distributionally robust maximization representation, dual attainment, empirical uniform specialization, and concrete non-vacuity witnesses for $f$-divergence induced risk measures on finite probability spaces.

**Main declarations**

- `ProbabilityTheory.discreteFDiv`, `ProbabilityTheory.fDivProbBall`: discrete $f$-divergence $D_\phi(q \,\|\, p)$ in `EReal` and feasible probability perturbation ball $\mathcal{Q}_{\phi,\delta}(p) = \{q \in \Delta(\Omega) : q \ll p,\; D_\phi(q \,\|\, p) \le \delta\}$.
- `ProbabilityTheory.mem_fDivProbBall_self`, `ProbabilityTheory.convex_fDivProbBall`, `ProbabilityTheory.isCompact_fDivProbBall`: nonemptiness, convexity, closedness, and compactness of $\mathcal{Q}_{\phi,\delta}(p)$ in $\mathbb{R}^\Omega$.
- `ProbabilityTheory.discreteFDiv_fDivExtension_eq`, `ProbabilityTheory.mem_fDivProbBall_fDivExtension_iff`: exact bridge identifying `discreteFDiv (fDivExtension f) q p` with `InformationTheory.fDiv f hq.toPMF.toMeasure hp.toPMF.toMeasure`.
- `ProbabilityTheory.fDivRisk_toMeasure_eq_iSup`, `ProbabilityTheory.fDivRisk_toMeasure_eq_supEnvelope`, `ProbabilityTheory.exists_isMaxOn_fDivProbBall`: strong primal--dual equality $\rho_{P,\phi,\delta}(X) = \max_{q \in \mathcal{Q}_{\phi,\delta}(p)} \sum_\omega q(\omega) X(\omega)$ via Fenchel--Moreau biconjugation and compact attainment.
- `ProbabilityTheory.fDivRisk_toMeasure_zero_radius`, `ProbabilityTheory.sum_div_le_fDivRisk_uniform`, `ProbabilityTheory.fDivRisk_toMeasure_le_sup`: zero-radius collapse to nominal expectation and empirical mean-to-maximum sandwich bounds.
- `ProbabilityTheory.fDivRisk_fin2_tv_witness`, `ProbabilityTheory.fDivRisk_fin2_strict_delta_witness`: concrete two-state non-vacuity and strict-monotonicity witnesses.

**Sources**: [Shapiro 2017](https://doi.org/10.1137/16m1058297), *Distributionally Robust Stochastic Programming*; [Nguyen, Wainwright & Jordan 2010](https://doi.org/10.1109/tit.2010.2068870), *Estimating Divergence Functionals and the Likelihood Ratio by Convex Risk Minimization*; [Zhang 2004](https://doi.org/10.1162/08997660460734047), *Divergence Function, Duality, and Convex Analysis*; [Sion 1958](https://doi.org/10.2140/pjm.1958.8.171), *On general minimax theorems*; [Ararat, Hamel & Rudloff 2017](https://doi.org/10.1142/s0219024917500261), *Set-Valued Shortfall and Divergence Risk Measures*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Perspective Excess, Bounded Strong Duality, and Endpoint Behavior

`PaperLib.Probability.Decision.DivergenceGeneralDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/DivergenceGeneralDuality.lean) · 9 public theorems · 1 definitions · 749 lines

This module establishes the core finite-dimensional-partition and boundary tools for general-space strong duality of $f$-divergence induced risk measures $\rho_{\phi,\delta}$ on arbitrary probability spaces $(\Omega, P)$:

- `ProbabilityTheory.divPerspective`: nonnegative perspective excess $(t, y) \mapsto \sup_{z \in \mathrm{dom}(\phi)} ((z - 1) y - t \phi(z))^+$ in `ℝ≥0∞`, lower semicontinuous down to $t = 0$.
- `ProbabilityTheory.fDivRisk_eq_iSup_density_of_bdd`: strong duality over `ProbabilityTheory.fDivDensityBall P φ δ` for every bounded measurable loss and $\delta \ge 0$, proved by uniform finite-range discretization and pushforward to `DivergenceDuality`.
- `ProbabilityTheory.fDivRisk_eq_integral_of_forall_gt_one_eq_top`: collapse to expectation when $\phi(z) = \infty$ for all $z > 1$.
- `ProbabilityTheory.exists_subgrad_one_of_interior`: existence of a supporting affine line at $1$ when $1 \in \mathrm{int}(\mathrm{dom}(\phi))$.

**Main declarations**

- `ProbabilityTheory.divPerspective`
- `ProbabilityTheory.fDivRisk_eq_iSup_density_of_bdd`
- `ProbabilityTheory.fDivRisk_eq_integral_of_forall_gt_one_eq_top`
- `ProbabilityTheory.exists_subgrad_one_of_interior`

**Sources**: [Shapiro 2017](https://doi.org/10.1137/16m1058297), *Distributionally Robust Stochastic Programming*; [Zhang 2004](https://doi.org/10.1162/08997660460734047), *Divergence Function, Duality, and Convex Analysis*; [Kaina & Rüschendorf 2008](https://doi.org/10.1007/s00186-008-0248-3), *On convex risk measures on L_p-spaces*; [Ararat, Hamel & Rudloff 2017](https://doi.org/10.1142/s0219024917500261), *Set-Valued Shortfall and Divergence Risk Measures*; [Biagini & Frittelli 2009](https://doi.org/10.1007/978-3-642-02608-9_1), *On the Extension of the Namioka-Klee Theorem and on the Fatou Property for Risk Measures*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


### Regularity of Divergence Extensions and $L^1(P)$ Lower Semicontinuity

`PaperLib.Probability.Decision.DivergenceL1Regularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/DivergenceL1Regularity.lean) · 6 public theorems · 0 definitions · 684 lines

This module supplies the convex-analytic and topological regularity ingredients needed to pass from bounded-loss duality to general-space strong duality on $L^1(P)$ and Orlicz spaces $L^\psi(P)$:

- `ProbabilityTheory.convex_epigraph_fDivExtension` and `ProbabilityTheory.lowerSemicontinuous_fDivExtension`: epigraph convexity and lower semicontinuity of the canonical `ℝ → EReal` divergence extension `ProbabilityTheory.fDivExtension` for any convex generator $f : (0, \infty) \to \mathbb{R}$.
- `ProbabilityTheory.convex_epigraph_ereal_add_linear`, `ProbabilityTheory.lowerSemicontinuous_ereal_add_linear`, and `ProbabilityTheory.fDivDensityBall_add_linear`: invariance of convexity, lower semicontinuity, and the Radon--Nikodym ball `ProbabilityTheory.fDivDensityBall` under affine probability shifts $\phi(z) \mapsto \phi(z) + a (z - 1)$.
- `ProbabilityTheory.lowerSemicontinuous_l1FDivRisk`: lower semicontinuity of `ProbabilityTheory.l1FDivRisk P φ δ` on `Lp ℝ 1 P` for $\delta > 0$ whenever $1$ lies in the interior of $\mathrm{dom}(\phi)$ (`∃ z₁ < 1, φ z₁ ≠ ⊤` and `∃ z₂ > 1, φ z₂ ≠ ⊤`), proved via subgradient normalization at $1$, Markov tail bounds, perspective compactness, and Fatou's lemma.

**Main declarations**

- `ProbabilityTheory.convex_epigraph_fDivExtension`
- `ProbabilityTheory.lowerSemicontinuous_fDivExtension`
- `ProbabilityTheory.convex_epigraph_ereal_add_linear`
- `ProbabilityTheory.lowerSemicontinuous_ereal_add_linear`
- `ProbabilityTheory.fDivDensityBall_add_linear`
- `ProbabilityTheory.lowerSemicontinuous_l1FDivRisk`

**Sources**: [Kaina & Rüschendorf 2008](https://doi.org/10.1007/s00186-008-0248-3), *On convex risk measures on L_p-spaces*; [Biagini & Frittelli 2009](https://doi.org/10.1007/978-3-642-02608-9_1), *On the Extension of the Namioka-Klee Theorem and on the Fatou Property for Risk Measures*; [Föllmer & Penner 2006](https://doi.org/10.1524/stnd.2006.24.1.61), *Convex risk measures and the dynamics of their penalty functions*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*


### Extended-Real Jensen Inequality, Dual Threshold, and Strict Risk Gap for $f$-Divergence Risks

`PaperLib.Probability.Decision.DivergenceOptimality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/DivergenceOptimality.lean) · 5 public theorems · 1 definitions · 533 lines

This module provides the foundational analytic tools for Dommel--Pichler primal attainment on arbitrary probability spaces $(\Omega, P)$:

- `ProbabilityTheory.divBiconjugate_eq_iSup_rat` and `ProbabilityTheory.convex_lsc_ereal_integral_le`: countable rational Fenchel biconjugacy envelope and general 1D Jensen inequality for nonnegative convex lower-semicontinuous extended-real generators on $[0, \infty)$ (no interior continuity needed at boundary endpoints).
- `ProbabilityTheory.maxDualThreshold`, `ProbabilityTheory.maxDualThreshold_def`, and `ProbabilityTheory.maxDualThreshold_add_linear`: tail-probability threshold $\bar{\alpha}(\phi, \delta) = \sup\{\alpha \in [0, 1) \mid \alpha \phi(0) + (1 - \alpha)\phi((1 - \alpha)^{-1}) \le \delta\}$ and its invariance under affine probability shifts $\phi(z) \mapsto \phi(z) + C(z - 1)$.
- `ProbabilityTheory.fDivRisk_lt_essSup_of_prob_lt`: strict risk gap `fDivRisk P φ δ X < (M : EReal)` whenever $\delta > 0$, $1 \in \mathrm{int}(\mathrm{dom}(\phi))$, $X \le M$ $P$-a.e., and $P(X \ge M) < 1 - \bar{\alpha}(\phi, \delta)$.

**Main declarations**

- `ProbabilityTheory.divBiconjugate_eq_iSup_rat`
- `ProbabilityTheory.convex_lsc_ereal_integral_le`
- `ProbabilityTheory.maxDualThreshold`
- `ProbabilityTheory.maxDualThreshold_add_linear`
- `ProbabilityTheory.fDivRisk_lt_essSup_of_prob_lt`

**Sources**: [Shapiro 2017](https://doi.org/10.1137/16m1058297), *Distributionally Robust Stochastic Programming*; [Ararat, Hamel & Rudloff 2017](https://doi.org/10.1142/s0219024917500261), *Set-Valued Shortfall and Divergence Risk Measures*; [Kaina & Rüschendorf 2008](https://doi.org/10.1007/s00186-008-0248-3), *On convex risk measures on L_p-spaces*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


### Orlicz Spaces, $L^p$ Coherence, and Density Balls for $f$-Divergence Risk Measures

`PaperLib.Probability.Decision.DivergenceOrlicz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/DivergenceOrlicz.lean) · 25 public theorems · 4 definitions · 495 lines

This module extends the primal and discrete theory of $f$-divergence induced risk measures from `PaperLib.Probability.Decision.DivergenceRisk` and `PaperLib.Probability.Decision.DivergenceDuality` to arbitrary probability spaces $(\Omega, P)$:

- **Divergence Orlicz space $L^\psi$**: `ProbabilityTheory.MemDivOrlicz` defining $\{X \in L^0(P) : \exists t > 0,\; \mathbb{E}_P[\psi(t |X|)] < \infty\}$, vector-space closure, $L^1(P)$ containment, bounded containment, and finiteness of `fDivRisk P φ δ X` on $L^\psi$.
- **$L^1(P)$ and $L^\infty(P)$ coherence**: `ProbabilityTheory.l1FDivRisk` (extended-real coherent risk axioms on `Lp ℝ 1 P`) and `ProbabilityTheory.lInftyFDivRisk` (`IsCoherentRiskMeasure` on `Lp ℝ ∞ P` via `ProbabilityTheory.isCoherentRiskMeasure_lInftyFDivRisk`).
- **Density balls, weak duality, and pushforward invariance**: `ProbabilityTheory.fDivDensityBall`, `ProbabilityTheory.integrable_mul_of_memDivOrlicz_of_mem_fDivDensityBall`, `ProbabilityTheory.integral_mul_le_fDivRisk_of_mem_fDivDensityBall`, and `ProbabilityTheory.fDivRisk_comp_measurable`.

**Main declarations**

- `ProbabilityTheory.MemDivOrlicz`, `ProbabilityTheory.fDivRisk_lt_top_of_memDivOrlicz`
- `ProbabilityTheory.l1FDivRisk`, `ProbabilityTheory.lInftyFDivRisk`, `ProbabilityTheory.isCoherentRiskMeasure_lInftyFDivRisk`
- `ProbabilityTheory.fDivDensityBall`, `ProbabilityTheory.mem_fDivDensityBall_self`, `ProbabilityTheory.integrable_mul_of_memDivOrlicz_of_mem_fDivDensityBall`, `ProbabilityTheory.integral_mul_le_fDivRisk_of_mem_fDivDensityBall`, `ProbabilityTheory.fDivRisk_comp_measurable`

**Sources**: [Krätschmer, Schied & Zähle 2014](https://doi.org/10.1007/s00780-013-0225-4), *Comparative and qualitative robustness for law-invariant risk measures*; [Föllmer & Penner 2006](https://doi.org/10.1524/stnd.2006.24.1.61), *Convex risk measures and the dynamics of their penalty functions*; [Kaina & Rüschendorf 2008](https://doi.org/10.1007/s00186-008-0248-3), *On convex risk measures on L_p-spaces*; [Shapiro 2017](https://doi.org/10.1137/16m1058297), *Distributionally Robust Stochastic Programming*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


### Strong Duality on Divergence Orlicz Spaces and `fDiv` Measure Balls

`PaperLib.Probability.Decision.DivergenceOrliczDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/DivergenceOrliczDuality.lean) · 3 public theorems · 0 definitions · 544 lines

This module completes the Dommel--Pichler strong duality theory on arbitrary probability spaces $(\Omega, P)$ across the divergence Orlicz space $L^\psi(P)$ and canonical `InformationTheory.fDiv` measure balls:

- `ProbabilityTheory.fDivRisk_eq_iSup_density_of_memDivOrlicz`: exact strong duality $\rho_{\phi,\delta}(X) = \sup_{Z \in M_{\phi,\delta}(P)} \mathbb{E}_P[X Z]$ for every `X ∈ MemDivOrlicz P φ` and every $\delta \ge 0$, assuming `(∃ z₁ < 1, φ z₁ ≠ ⊤) ∨ (∀ z > 1, φ z = ⊤)` (handling $\delta = 0$ both for bounded conjugates and for unbounded conjugates via truncation and dominated convergence).
- `ProbabilityTheory.integrable_of_fDiv_le_of_memDivOrlicz` and `ProbabilityTheory.fDivRisk_eq_iSup_fDiv_le`: Orlicz integrability across an `fDiv` ball and canonical measure-ball strong duality $\rho_{\widehat{f},\delta}(X) = \sup_{Q : D_f(Q \,\|\, P) \le \delta} \mathbb{E}_Q[X]$.

**Main declarations**

- `ProbabilityTheory.fDivRisk_eq_iSup_density_of_memDivOrlicz`
- `ProbabilityTheory.integrable_of_fDiv_le_of_memDivOrlicz`
- `ProbabilityTheory.fDivRisk_eq_iSup_fDiv_le`

**Sources**: [Krätschmer, Schied & Zähle 2014](https://doi.org/10.1007/s00780-013-0225-4), *Comparative and qualitative robustness for law-invariant risk measures*; [Kaina & Rüschendorf 2008](https://doi.org/10.1007/s00186-008-0248-3), *On convex risk measures on L_p-spaces*; [Shapiro 2017](https://doi.org/10.1137/16m1058297), *Distributionally Robust Stochastic Programming*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*


### $f$-Divergence Induced Coherent Risk Measures

`PaperLib.Probability.Decision.DivergenceRisk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/DivergenceRisk.lean) · 62 public theorems · 6 definitions · 1,437 lines

This module develops the primal variational theory of $f$-divergence induced coherent risk measures $\rho_{\phi,\delta}$ on general probability spaces $(\Omega, P)$ for extended-real convex generators $\phi : \mathbb{R} \to \overline{\mathbb{R}}$ supported on $[0, \infty)$ with $\phi(1) = 0$.

**Main declarations**

- `ProbabilityTheory.divConjugate`, `ProbabilityTheory.divConjugateExcess`: Fenchel conjugate $\psi(y) = \sup_{z \in \mathbb{R}} (z y - \phi(z))$ on $\mathbb{R}$ and nonnegative excess $\psi(y) - y$ in $\mathbb{R}_{\ge 0}^\infty$.
- `ProbabilityTheory.fDivExtension`: proper extended-real extension of a convex generator $f : (0, \infty) \to \mathbb{R}$ via its right-hand boundary limit at $0$ and $+\infty$ on $(-\infty, 0)$.
- `ProbabilityTheory.fDivRiskObj`, `ProbabilityTheory.fDivRisk`: primal objective $t (\delta + \mu + \mathbb{E}_P[\psi(X / t - \mu)])$ and $f$-divergence induced risk measure $\rho_{\phi,\delta}(X) = \inf_{t > 0,\, \mu \in \mathbb{R}} \mathrm{obj}(t, \mu)$ in `EReal`.
- `ProbabilityTheory.bcfFDivRisk`, `ProbabilityTheory.isCoherentRiskMeasure_bcfFDivRisk`: real-valued restriction on bounded continuous losses `Ω →ᵇ ℝ` and proof of all four coherence axioms (monotonicity, cash-translation equivariance, positive homogeneity, subadditivity).
- `ProbabilityTheory.fDivRisk_add_linear_eq`, `ProbabilityTheory.fDivRisk_mono_delta`, `ProbabilityTheory.fDivRisk_le_div_mul_of_nonneg`: invariance under linear shifts $\phi(x) + C(x - 1)$, monotonicity in $\delta$, and $\delta$-scaling bound.
- `ProbabilityTheory.integral_mul_le_fDivRisk`, `ProbabilityTheory.integral_le_fDivRisk_of_fDiv_le`, `ProbabilityTheory.fDivRisk_eq_dual_of_fenchelEq`, `ProbabilityTheory.fDivRisk_eq_dual_of_mem_subdifferential`: weak duality against Radon--Nikodym densities and `InformationTheory.fDiv` balls, and primal--dual optimality.
- `ProbabilityTheory.rvExpectedShortfall_le_fDivRisk`: Expected Shortfall ($\mathrm{CVaR}_\alpha$) domination when $\phi(0)\alpha + \phi((1-\alpha)^{-1})(1-\alpha) \le \delta$.

**Sources**: [Shapiro 2017](https://doi.org/10.1137/16m1058297), *Distributionally Robust Stochastic Programming*; [Nguyen, Wainwright & Jordan 2010](https://doi.org/10.1109/tit.2010.2068870), *Estimating Divergence Functionals and the Likelihood Ratio by Convex Risk Minimization*; [Ararat, Hamel & Rudloff 2017](https://doi.org/10.1142/s0219024917500261), *Set-Valued Shortfall and Divergence Risk Measures*; [Föllmer & Penner 2006](https://doi.org/10.1524/stnd.2006.24.1.61), *Convex risk measures and the dynamics of their penalty functions*; [Kaina & Rüschendorf 2008](https://doi.org/10.1007/s00186-008-0248-3), *On convex risk measures on L_p-spaces*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Kusuoka and Spectral Representation for $f$-Divergence Risks

`PaperLib.Probability.Decision.DivergenceSpectral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/DivergenceSpectral.lean) · 5 public theorems · 1 definitions · 539 lines

This module establishes the spectral (Kusuoka-type) representation of $f$-divergence induced risk measures on arbitrary probability spaces $(\Omega, P)$:

- `ProbabilityTheory.spectralBall` and `ProbabilityTheory.fDivRisk_eq_iSup_spectralRiskMeasure`: exact Dommel--Pichler spectral representation $\rho_{P,\phi,\delta}(X) = \sup_{\sigma \in \mathcal{S}_{\phi,\delta}} \rho_\sigma(P_X)$ for every $X \in L^\psi(P)$ via monotone quantile pushforwards and Fréchet--Hoeffding product rearrangement.
- `ProbabilityTheory.cvarSpectrum_mem_spectralBall` and `ProbabilityTheory.rvExpectedShortfall_le_fDivRisk_of_spectralBall`: membership of `cvarSpectrum α` in `spectralBall φ δ` and the resulting $\mathrm{CVaR}$ domination inequality.

**Main declarations**

- `ProbabilityTheory.spectralBall`
- `ProbabilityTheory.fDivRisk_eq_iSup_spectralRiskMeasure`
- `ProbabilityTheory.cvarSpectrum_mem_spectralBall`
- `ProbabilityTheory.rvExpectedShortfall_le_fDivRisk_of_spectralBall`

**Sources**: [Shapiro 2012](https://doi.org/10.1287/moor.1120.0563), *On Kusuoka Representation of Law Invariant Risk Measures*; [Shapiro 2017](https://doi.org/10.1137/16m1058297), *Distributionally Robust Stochastic Programming*; [Acerbi & Simonetti 2002](https://doi.org/10.48550/arxiv.cond-mat/0203607), *Portfolio Optimization with Spectral Measures of Risk*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### General Coherence of Spectral Risk Measures on $L^\infty(P)$ and $L^1(P)$

`PaperLib.Probability.Decision.DivergenceSpectralCoherence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/DivergenceSpectralCoherence.lean) · 7 public theorems · 3 definitions · 442 lines

This module establishes the general coherence theorem for spectral risk measures $\rho_\sigma(P_f) = \int_0^1 \sigma(u)\,F_f^{-1}(u)\,du$ on arbitrary probability spaces $(\Omega, P)$:

- `ProbabilityTheory.lInftySpectralRiskMeasure` and `ProbabilityTheory.isCoherentRiskMeasure_lInftySpectralRiskMeasure`: coherence of every spectral risk measure with `IsRiskSpectrum σ` (including unbounded $L^1$ spectra) on `Lp ℝ ∞ P`, proved via dyadic step-spectrum approximation, finite Kusuoka $\mathrm{CVaR}$ decomposition, and dominated convergence against bounded quantiles.
- `ProbabilityTheory.l1SpectralRiskMeasure` and `ProbabilityTheory.isCoherentRiskMeasure_l1SpectralRiskMeasure`: coherence on `Lp ℝ 1 P` for bounded risk spectra, with `ProbabilityTheory.l1SpectralRiskMeasure_cvarSpectrum` identifying the $\mathrm{CVaR}$ spectrum with `ProbabilityTheory.l1ExpectedShortfall`.

**Main declarations**

- `ProbabilityTheory.lInftySpectralRiskMeasure`
- `ProbabilityTheory.isCoherentRiskMeasure_lInftySpectralRiskMeasure`
- `ProbabilityTheory.l1SpectralRiskMeasure`
- `ProbabilityTheory.isCoherentRiskMeasure_l1SpectralRiskMeasure`
- `ProbabilityTheory.l1SpectralRiskMeasure_cvarSpectrum`

**Sources**: [Shapiro 2012](https://doi.org/10.1287/moor.1120.0563), *On Kusuoka Representation of Law Invariant Risk Measures*; [Acerbi & Simonetti 2002](https://doi.org/10.48550/arxiv.cond-mat/0203607), *Portfolio Optimization with Spectral Measures of Risk*; [Kaina & Rüschendorf 2008](https://doi.org/10.1007/s00186-008-0248-3), *On convex risk measures on L_p-spaces*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### General-Space Hahn--Banach Strong Duality on $L^1(P)$

`PaperLib.Probability.Decision.DivergenceStrongDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/DivergenceStrongDuality.lean) · 2 public theorems · 1 definitions · 584 lines

This module establishes the Hahn--Banach / Fenchel--Moreau strong duality theorem for $f$-divergence induced risk measures $\rho_{\phi,\delta}$ on `Lp ℝ 1 P` over arbitrary probability spaces $(\Omega, P)$ when $\delta > 0$ and $1 \in \mathrm{int}(\mathrm{dom}(\phi))$:

- `ProbabilityTheory.fDivRisk_eq_iSup_density_of_pos_delta`: $\rho_{\phi,\delta}(f) = \sup_{Z \in M_{\phi,\delta}(P) \cap L^\infty(P)} \mathbb{E}_P[f Z]$ for every `f : Lp ℝ 1 P`, guarding against non-integrable $f Z$ pairings outside $L^\psi(P)$ via `MemLp Z ∞ P`.
- `ProbabilityTheory.fDivRisk_eq_iSup_density_of_pos_delta_integrable`: equivalent formulation over all `Z ∈ fDivDensityBall P φ δ` for which `f * Z` is `P`-integrable.

**Main declarations**

- `ProbabilityTheory.fDivRisk_eq_iSup_density_of_pos_delta`
- `ProbabilityTheory.fDivRisk_eq_iSup_density_of_pos_delta_integrable`

**Sources**: [Shapiro 2017](https://doi.org/10.1137/16m1058297), *Distributionally Robust Stochastic Programming*; [Ararat, Hamel & Rudloff 2017](https://doi.org/10.1142/s0219024917500261), *Set-Valued Shortfall and Divergence Risk Measures*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Easy-to-Check Conditions for Effective Scenarios in Total-Variation DRO

`PaperLib.Probability.Decision.EffectiveScenario` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/EffectiveScenario.lean) · 31 public theorems · 7 definitions · 1,271 lines

This module formalizes the static effective-scenario identification theory of Rahimian–Bayraksan–Homem-de-Mello (2019, *Operations Research* 67(5):1409–1432) for finite-state two-stage distributionally robust optimization with total-variation ambiguity sets.

**Main declarations**

- `ProbabilityTheory.IsIdentifiablyEffective`, `ProbabilityTheory.IsIdentifiablyIneffective`: explicit easy-to-check primal-category conditions for scenario effectiveness and ineffectiveness.
- `ProbabilityTheory.not_isIdentifiablyEffective_and_isIdentifiablyIneffective`, `ProbabilityTheory.isIdentifiablyEffective_iff_forall_pos`, `ProbabilityTheory.isIdentifiablyIneffective_iff_forall_eq_zero`: mutual exclusivity and exact worst-case support characterizations (Rahimian et al. 2019, Lemma 1).
- `ProbabilityTheory.tvRisk_eq_of_single_coord_le`, `ProbabilityTheory.exists_pos_isIdentifiablyIneffective_of_abs_sub_lt`: single-coordinate downward perturbation invariance of `tvRisk` and `tvWorstCaseSet`, and $\ell_\infty$-openness of identifiable ineffectiveness.
- `ProbabilityTheory.droInnerSup`, `ProbabilityTheory.droObj`, `ProbabilityTheory.droOptVal`, `ProbabilityTheory.droAssessOptVal`, `ProbabilityTheory.IsEffectiveScenarioSet`: static two-stage DRO objective, assessment problem, and scenario-set effectiveness in `EReal`.
- `ProbabilityTheory.droObj_restricted_lt_droOptVal_of_isIdentifiablyEffective`, `ProbabilityTheory.isEffectiveScenarioSet_singleton_of_isIdentifiablyEffective`: sufficiency of `IsIdentifiablyEffective` for effectiveness (Rahimian et al. 2019, Theorems 2–3).
- `ProbabilityTheory.droAssessOptVal_eq_droOptVal_of_isIdentifiablyIneffective`, `ProbabilityTheory.not_isEffectiveScenarioSet_singleton_of_isIdentifiablyIneffective`: sufficiency of `IsIdentifiablyIneffective` for ineffectiveness via Sion's minimax theorem (Rahimian et al. 2019, Theorem 1).
- `ProbabilityTheory.unidentified_yet_effective_witness_fin2`: concrete `Fin 2` witness showing that an unidentified scenario can still be effective.

**Sources**: [Rahimian, Bayraksan & Homem-de-Mello 2018](https://doi.org/10.1007/s10107-017-1224-6), *Identifying effective scenarios in distributionally robust stochastic programs with total variation distance*; [Sion 1958](https://doi.org/10.2140/pjm.1958.8.171), *On general minimax theorems*; [Shapiro 2017](https://doi.org/10.1137/16m1058297), *Distributionally Robust Stochastic Programming*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Entropic Value-at-Risk, Radon–Nikodym CVaR Duality, and KL Chain Inequalities

`PaperLib.Probability.Decision.EntropicRisk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/EntropicRisk.lean) · 59 public theorems · 8 definitions · 1,480 lines

This module develops Radon–Nikodym density ambiguity budgets (`ProbabilityTheory.rnRiskBudget`, `ProbabilityTheory.finRnAmbiguitySet`), the Radon–Nikodym dual representation of Expected Shortfall and discrete $\mathrm{CVaR}$, single-stage robust $\mathrm{CVaR}$ equivalence under Radon–Nikodym ambiguity, Kullback–Leibler ambiguity budgets (`ProbabilityTheory.klRiskBudget`, `ProbabilityTheory.finKlAmbiguitySet`), Entropic Value-at-Risk (`ProbabilityTheory.entropicValueAtRisk`, `ProbabilityTheory.finEVaR`) and its Ahmadi–Javid / Donsker–Varadhan relative-entropy dual representation, coherence and $\mathrm{CVaR} \le \mathrm{EVaR}$ comparison, the relative-entropy chain inequality under bounded Radon–Nikodym derivatives (`ProbabilityTheory.finKlDiv_le_of_rn_le`), and `Fin 2` witnesses.

**Main declarations**

- `ProbabilityTheory.rnRiskBudget`, `ProbabilityTheory.finRnAmbiguitySet`, `ProbabilityTheory.isGreatest_integral_rnRiskBudget`, `ProbabilityTheory.rvExpectedShortfall_eq_sSup_rnRiskBudget`, `ProbabilityTheory.isGreatest_sum_mul_finRnAmbiguitySet`, `ProbabilityTheory.finCVaR_eq_sSup_finRnAmbiguitySet`, `ProbabilityTheory.sSup_rnRiskBudget_rvExpectedShortfall_eq`, `ProbabilityTheory.isGreatest_finRnAmbiguitySet_finCVaR`, `ProbabilityTheory.sSup_finRnAmbiguitySet_finCVaR_eq`.
- `ProbabilityTheory.klRiskBudget`, `ProbabilityTheory.finKlDiv`, `ProbabilityTheory.finKlAmbiguitySet`, `ProbabilityTheory.entropicValueAtRisk`, `ProbabilityTheory.finEVaR`, `ProbabilityTheory.bcfEntropicValueAtRisk`, `ProbabilityTheory.entropicValueAtRisk_eq_sSup_klRiskBudget`, `ProbabilityTheory.finEVaR_eq_sSup_finKlAmbiguitySet`, `ProbabilityTheory.isCoherentRiskMeasure_bcfEntropicValueAtRisk`, `ProbabilityTheory.rvExpectedShortfall_le_entropicValueAtRisk`, `ProbabilityTheory.finKlDiv_le_of_rn_le`, `ProbabilityTheory.finCVaR_lt_finEVaR_fin2`, `ProbabilityTheory.exists_finKlDiv_gt_neg_log_add_inv_mul`.

**Sources**: [Ahmadi-Javid 2011](https://doi.org/10.1007/s10957-011-9968-2), *Entropic Value-at-Risk: A New Coherent Risk Measure*; [Ahmadi-Javid & Pichler 2017](https://doi.org/10.1007/s11579-017-0197-9), *An analytical study of norms and Banach spaces induced by the entropic value-at-risk*; [Föllmer & Penner 2006](https://doi.org/10.1524/stnd.2006.24.1.61), *Convex risk measures and the dynamics of their penalty functions*; [Dembo & Zeitouni 1998](https://doi.org/10.1007/978-1-4612-5320-4), *Large Deviations Techniques and Applications*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*


### Expectile Risk Measures, Kusuoka Representation, and Dual Norm

`PaperLib.Probability.Decision.Expectile` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/Expectile.lean) · 37 public theorems · 5 definitions · 1,192 lines

Quadratic growth around the variational `L²` expectile minimizer, coherence of expectiles on `Lp ℝ 1 P` for $\alpha \in [1/2, 1)$, the Bellini–Klar–Müller–Rosazza Gianin Kusuoka representation via expected shortfall and spectral risk measures, the dual expectile norm on `Lp ℝ ⊤ P`, and concrete positive and negative witnesses on `TauCeti.Probability.rademacherMeasure` and `Fin 2`.

**Public declarations** (extracted from source; the module docstring lists none)

`measureExpectile_half`, `measureExpectile_dirac`, `expectileLoss_sub_expectile_ge`, `measureExpectile_le_const_mul_integral_of_nonneg`, `l1Expectile`, `isCoherentRiskMeasure_l1Expectile`, `isConvexRiskMeasure_l1Expectile`, `norm_le_l1Expectile_abs`, `mul_norm_le_l1Expectile_abs`, `one_sub_eta_mul_norm_le_l1Expectile_abs`, `l1Expectile_abs_le_mul_norm`, `l1Expectile_abs_nonneg`, `l1Expectile_abs_eq_zero_iff`, `l1Expectile_abs_smul`, `l1Expectile_abs_add_le`, `kusuoka_expectile_le`, `exists_kusuoka_expectile_eq`, `isGreatest_kusuoka_expectile`, `measureExpectile_eq_sSup_kusuoka`, `measureExpectile_eq_sSup_spectralRiskMeasure`, `expectileDualNorm`, `expectileDualNorm_nonneg`, `expectileDualNorm_le_norm`, `expectileDualNorm_zero`, `expectileDualNorm_neg`, `expectileDualNorm_smul`, `expectileDualNorm_add_le`, `expectileDualNorm_eq_sSup`, `expectileDualNorm_eq_zero_iff`, `measureExpectile_rademacherMeasure`, `measureExpectile_half_rademacherMeasure`, `isCoherentRiskMeasure_l1Expectile_fin2`, `l1Expectile_quarter_fin2_add_gt`, `not_isCoherentRiskMeasure_l1Expectile_quarter_fin2`, `not_isConvexRiskMeasure_l1Expectile_quarter_fin2`, `expectileDualNorm_fin2_indicator`

**Sources**: [Newey & Powell 1987](https://doi.org/10.2307/1911031), *Asymmetric Least Squares Estimation and Testing*; [Jones 1994](https://doi.org/10.1016/0167-7152(94)90031-0), *Expectiles and M-quantiles are quantiles*; [Krätschmer, Schied & Zähle 2014](https://doi.org/10.1007/s00780-013-0225-4), *Comparative and qualitative robustness for law-invariant risk measures*; [Peng 2004](https://doi.org/10.1007/978-3-540-44644-6_4), *Nonlinear Expectations, Nonlinear Evaluations and Risk Measures*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*


### Univariate Expectiles, Contraction Operators, and Order Properties

`PaperLib.Probability.Decision.Expectile.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/Expectile/Basic.lean) · 63 public theorems · 6 definitions · 856 lines

Flags: 4 formalization caveats

This module develops univariate expectiles on genuine probability spaces `(Ω, P)` and Borel measures on `ℝ` for integrable real random variables `X : Ω → ℝ` and asymmetry levels `α ∈ (0, 1)`. An `α`-expectile `x` solves the asymmetric first-order balance equation `α * ∫ ω, (X ω - x)⁺ ∂P = (1 - α) * ∫ ω, (X ω - x)⁻ ∂P`, equivalently vanishing of the expectile score `expectileScore P α X x`. Reformulating this equation via the one-sided fixed-point operator `expectileOneSidedOp P α X` yields a contraction on `ℝ` with rate `expectileOneSidedRate α = |2 * α - 1| / max α (1 - α) < 1`, furnishing existence, uniqueness, and geometric iterate convergence via Banach's fixed-point theorem, without requiring second moments or atomlessness.

**Main declarations**

- `PaperLib.ProbabilityTheory.expectileScore`, `PaperLib.ProbabilityTheory.IsExpectile`: expectile score function and first-order balance predicate.
- `PaperLib.ProbabilityTheory.expectileOneSidedOp`, `PaperLib.ProbabilityTheory.expectileOneSidedRate`, `PaperLib.ProbabilityTheory.contractingWith_expectileOneSidedOp`: one-sided fixed-point operator, sharp contraction rate, and Banach contraction theorem on `ℝ`.
- `PaperLib.ProbabilityTheory.expectile`, `PaperLib.ProbabilityTheory.measureExpectile`: canonical expectile functional via `ContractingWith.fixedPoint` on probability spaces for `P`-integrable random variables and `α ∈ Set.Ioo 0 1`, and law-level expectile on `Measure ℝ`, with law invariance (`expectile_eq_measureExpectile_map`, `expectile_eq_of_hasLaw`, `expectile_congr_ae`).
- `PaperLib.ProbabilityTheory.expectileScore_sub_ge_of_le`, `PaperLib.ProbabilityTheory.strictAnti_expectileScore`, `PaperLib.ProbabilityTheory.lipschitzWith_expectileScore`, `PaperLib.ProbabilityTheory.continuous_expectileScore`: score monotonicity gap, strict antitonicity, Lipschitz continuity, and sign characterizations.
- `PaperLib.ProbabilityTheory.expectile_half`, `PaperLib.ProbabilityTheory.expectile_const`, `PaperLib.ProbabilityTheory.expectile_add_const`, `PaperLib.ProbabilityTheory.expectile_const_smul_of_nonneg`, `PaperLib.ProbabilityTheory.expectile_neg`, `PaperLib.ProbabilityTheory.expectile_mono_ae`, `PaperLib.ProbabilityTheory.expectile_mono_alpha`, `PaperLib.ProbabilityTheory.expectile_add_le`, `PaperLib.ProbabilityTheory.le_expectile_add`: mean recovery, equivariance, reflection duality, monotonicity, and subadditivity / superadditivity regimes.
- `PaperLib.ProbabilityTheory.expectile_uniformOn_fin2_quarter`, `PaperLib.ProbabilityTheory.expectile_uniformOn_fin2_three_quarters`, `PaperLib.ProbabilityTheory.expectile_strict_ordering_uniformOn_fin2`, `PaperLib.ProbabilityTheory.expectile_add_lt_uniformOn_fin2`: explicit Bernoulli(1/2) witnesses on `Fin 2`.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Newey & Powell 1987](https://doi.org/10.2307/1911031), *Asymmetric Least Squares Estimation and Testing*; [Bellini, Klar & Müller 2016](https://doi.org/10.1007/s11009-016-9527-2), *Expectiles, Omega Ratios and Stochastic Ordering*; [Jones 1994](https://doi.org/10.1016/0167-7152(94)90031-0), *Expectiles and M-quantiles are quantiles*


### Variational $L^2$ Characterization of Univariate Expectiles

`PaperLib.Probability.Decision.Expectile.Variational` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/Expectile/Variational.lean) · 26 public theorems · 2 definitions · 481 lines

Flags: 1 formalization caveat

This module develops the asymmetric quadratic loss minimization theory of univariate expectiles for square-integrable random variables `X : Ω → ℝ` (`MemLp X 2 P`) on a probability space `(Ω, P)`:

1. Pointwise asymmetric quadratic loss `PaperLib.ProbabilityTheory.expectilePointwiseLoss` and its global continuous differentiability with derivative `2 * ((1 - α) * (y - x)⁻ - α * (y - x)⁺)`.
2. Integrated expectile loss `PaperLib.ProbabilityTheory.expectileLoss`, $L^2$ integrability of truncated squares, differentiation under the integral sign giving `HasDerivAt (expectileLoss P α X) (-2 * expectileScore P α X x) x`, and strict convexity on `Set.univ` for `α ∈ Set.Ioo 0 1`.
3. Variational equivalence showing that `IsMinOn (expectileLoss P α X) Set.univ x`, `IsExpectile P α X x`, and `x = expectile P α X` coincide, yielding existence and uniqueness of the global minimizer.
4. Continuous standard-Gaussian witness on `(ℝ, gaussianReal 0 1)` and boundary-level (`α = 0`) non-uniqueness sharpness witness on `Fin 2`.

**Main declarations**

- `PaperLib.ProbabilityTheory.expectilePointwiseLoss`, `PaperLib.ProbabilityTheory.expectileLoss`: pointwise and integrated asymmetric quadratic loss functionals.
- `PaperLib.ProbabilityTheory.hasDerivAt_expectilePointwiseLoss`, `PaperLib.ProbabilityTheory.hasDerivAt_expectileLoss`: exact global derivatives of the pointwise and expected asymmetric quadratic loss.
- `PaperLib.ProbabilityTheory.strictConvexOn_expectileLoss`, `PaperLib.ProbabilityTheory.convexOn_expectileLoss`: strict convexity and convexity of `expectileLoss P α X` on `ℝ` for `α ∈ Set.Ioo 0 1`.
- `PaperLib.ProbabilityTheory.isMinOn_expectileLoss_iff_isExpectile`, `PaperLib.ProbabilityTheory.isMinOn_expectileLoss_iff_eq_expectile`, `PaperLib.ProbabilityTheory.isMinOn_expectileLoss_expectile`, `PaperLib.ProbabilityTheory.existsUnique_isMinOn_expectileLoss`, `PaperLib.ProbabilityTheory.expectileLoss_expectile_lt`: variational characterization and strict global optimality of `expectile P α X`.
- `PaperLib.ProbabilityTheory.existsUnique_isMinOn_expectileLoss_gaussianReal`, `PaperLib.ProbabilityTheory.expectile_gaussianReal_zero_one_half`, `PaperLib.ProbabilityTheory.pos_expectile_gaussianReal_zero_one_three_quarters`, `PaperLib.ProbabilityTheory.isMinOn_expectileLoss_zero_fin2_nonpos`: Gaussian and boundary-sharpness witnesses.

**Sources**: [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Newey & Powell 1987](https://doi.org/10.2307/1911031), *Asymmetric Least Squares Estimation and Testing*; [Bellini, Klar & Müller 2016](https://doi.org/10.1007/s11009-016-9527-2), *Expectiles, Omega Ratios and Stochastic Ordering*


### Finite-Horizon Markov Decision Processes: Backward Induction and Disturbance Monotonicity

`PaperLib.Probability.Decision.FiniteHorizonMDP.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/FiniteHorizonMDP/Basic.lean) · 59 public theorems · 13 definitions · 878 lines

Operator-theoretic foundations for finite-horizon, non-stationary Markov decision processes on finite state spaces with stage- and state-dependent feasible action sets, directly on canonical `Mathlib` probability mass functions (`PMF`) and supremum-norm value vectors (`S → ℝ`).

**Main declarations**

- `ProbabilityTheory.fhActionVal`, `ProbabilityTheory.fhPolicyBellmanOp`, `ProbabilityTheory.fhOptBellmanOp`, `ProbabilityTheory.fhPolicyValue`, `ProbabilityTheory.fhOptValue`: stagewise $Q$-value operator, deterministic and optimal Bellman operators, and backward-induction policy and optimal value recursions.
- `ProbabilityTheory.IsFhFeasiblePolicy`, `ProbabilityTheory.IsFhStageGreedy`, `ProbabilityTheory.IsFhGreedyPolicy`, `ProbabilityTheory.fhGreedyRule`: feasible Markovian policies, stagewise Bellman greediness, and canonical greedy action selection.
- `ProbabilityTheory.fhPolicyValue_le_fhOptValue`, `ProbabilityTheory.fhPolicyValue_eq_fhOptValue_iff_greedy`, `ProbabilityTheory.exists_fhGreedyPolicy_eq_fhOptValue`: backward-induction verification, optimality characterization, and existence of optimal deterministic Markovian policies.
- `ProbabilityTheory.fhMarkovOp`, `ProbabilityTheory.fhPropagator`, `ProbabilityTheory.fhPolicyValue_eq_sum_propagator`, `ProbabilityTheory.fhOptValue_sub_fhPolicyValue_eq_sum_propagator`, `ProbabilityTheory.norm_fhOptValue_sub_le`: advantage telescoping, approximate greediness error bounds, and reward perturbation stability.
- `ProbabilityTheory.fhDisturbanceKernel`, `ProbabilityTheory.fhDisturbanceReward`, `ProbabilityTheory.fhActionVal_disturbance_eq`, `ProbabilityTheory.fhOptValue_mono_of_dominating`, `ProbabilityTheory.fhOptValue_mono_of_disturbance`: exogenous disturbance pushforward representation and multidimensional value-function monotonicity on partial orders, with a `Fin 2` sharpness witness.

**Sources**: [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [Hinderer 1970](https://doi.org/10.1007/978-3-642-46229-0), *Foundations of Non-stationary Dynamic Programming with Discrete Time Parameter*; [White & White 1989](https://doi.org/10.1016/0377-2217(89)90348-2), *Markov decision processes*; [Jiang & Powell 2015](https://doi.org/10.1287/opre.2015.1425), *An Approximate Dynamic Programming Algorithm for Monotone Value Functions*


### Episodic Stage-Dependent Markov Decision Processes and Simulation Lemma

`PaperLib.Probability.Decision.FiniteHorizonMDP.Episodic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/FiniteHorizonMDP/Episodic.lean) · 79 public theorems · 16 definitions · 1,279 lines

Zero-indexed, stage-dependent finite-horizon episodic Markov decision processes on discrete state and action spaces, built on canonical `Mathlib` probability mass functions (`PMF`) and linked to `PaperLib.ProbabilityTheory.FiniteHorizonMDP`:

- **Stage-dependent episodic MDP** (`ProbabilityTheory.EpisodicMDP`): horizon `horizon : ℕ`, stage-indexed transition kernel `transition : ℕ → S → A → PMF S`, and stage-indexed reward `reward : ℕ → S → A → ℝ`, with embedding `EpisodicMDP.ofFiniteHorizonMDP`.
- **Policy evaluation & Bellman optimality**: zero-indexed randomized policy values (`randPolicyValue`, `randPolicyQValue`, `randPolicyValueLaw`) satisfying backward Bellman consistency for `h < M.horizon` and vanishing for `h ≥ M.horizon`; optimal values (`optValue`, `optQValue`), deterministic optimal policy (`optDetPolicy`), domination of randomized policies (`randPolicyValue_le_optValue`, `randPolicyQValue_le_optQValue`), and uniform bounds.
- **Trajectory PMF & bridge**: zero-indexed trajectory distribution (`trajPMF`, `episodeTrajPMF`), expected-reward equivalence (`randPolicyValue_eq_sum_trajPMF`, `randPolicyValueLaw_zero_eq_sum_episodeTrajPMF`), and stage-shift equivalence (`ofFiniteHorizonMDP_randPolicyValue_eq`).
- **Level-disjoint lifting & simulation lemma**: stage-independent `Option (Fin M.horizon × S)` lifting (`liftedTransition`, `liftedReward`, `liftedMDP`) preserving policy values (`liftedMDP_randPolicyValue_some`), backward value-difference telescoping (`randPolicyValue_sub_step`), trajectory-expectation difference identity (`randPolicyValue_sub_eq_sum_trajPMF`), uniform perturbation bounds (`abs_randPolicyValue_sub_le`, `abs_randPolicyValue_sub_le_of_nonneg_le_one`), and an explicit `Fin 2 × Fin 2` witness (`exists_nontrivial_episodicMDP_witness`).

**Main declarations**

- `ProbabilityTheory.EpisodicMDP`, `ProbabilityTheory.EpisodicMDP.ofFiniteHorizonMDP`.
- `ProbabilityTheory.EpisodicMDP.randPolicyValueRem`, `ProbabilityTheory.EpisodicMDP.randPolicyValue`, `ProbabilityTheory.EpisodicMDP.randPolicyQValue`, `ProbabilityTheory.EpisodicMDP.randPolicyValueLaw`.
- `ProbabilityTheory.EpisodicMDP.optValueRem`, `ProbabilityTheory.EpisodicMDP.optValue`, `ProbabilityTheory.EpisodicMDP.optQValue`, `ProbabilityTheory.EpisodicMDP.optDetPolicy`, `ProbabilityTheory.EpisodicMDP.randPolicyValue_le_optValue`, `ProbabilityTheory.EpisodicMDP.randPolicyValue_optDetPolicy_eq_optValue`.
- `ProbabilityTheory.EpisodicMDP.trajPMF`, `ProbabilityTheory.EpisodicMDP.episodeTrajPMF`, `ProbabilityTheory.EpisodicMDP.randPolicyValue_eq_sum_trajPMF`, `ProbabilityTheory.EpisodicMDP.randPolicyValueLaw_zero_eq_sum_episodeTrajPMF`, `ProbabilityTheory.EpisodicMDP.ofFiniteHorizonMDP_randPolicyValue_eq`.
- `ProbabilityTheory.EpisodicMDP.liftedTransition`, `ProbabilityTheory.EpisodicMDP.liftedReward`, `ProbabilityTheory.EpisodicMDP.liftedMDP`, `ProbabilityTheory.EpisodicMDP.liftedPolicy`, `ProbabilityTheory.EpisodicMDP.liftedMDP_randPolicyValue_some`.
- `ProbabilityTheory.EpisodicMDP.randPolicyValue_sub_step`, `ProbabilityTheory.EpisodicMDP.randPolicyValue_sub_eq_sum_trajPMF`, `ProbabilityTheory.EpisodicMDP.abs_randPolicyValue_sub_le`, `ProbabilityTheory.EpisodicMDP.abs_randPolicyValue_sub_le_of_nonneg_le_one`, `ProbabilityTheory.exists_nontrivial_episodicMDP_witness`.

**Sources**: [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [Ross 1983](https://doi.org/10.1016/c2013-0-11415-8), *Introduction to Stochastic Dynamic Programming*; [Agrawal & Jia 2022](https://doi.org/10.1287/moor.2022.1266), *Optimistic Posterior Sampling for Reinforcement Learning: Worst-Case Regret Bounds*; [White & White 1989](https://doi.org/10.1016/0377-2217(89)90348-2), *Markov decision processes*


### Finite-Horizon MDPs: History Policies, Trajectory Laws, and Simulation Bounds

`PaperLib.Probability.Decision.FiniteHorizonMDP.HistoryPolicy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/FiniteHorizonMDP/HistoryPolicy.lean) · 75 public theorems · 26 definitions · 1,461 lines

History-dependent policy foundations, trajectory-level simulation bounds, and Bellman optimality for time-inhomogeneous finite-horizon Markov decision processes on canonical `Mathlib` probability mass functions (`PMF`):

1. **Transitions, histories, and policy hierarchy**: `FhTransition`, `fhHybridTransition`, `FhHistory`, `FhHistoryPolicy`, `FhMarkovPolicy`, `FhDetMarkovPolicy`, and embeddings.
2. **Prefix laws, trajectories, and visitations**: `fhPrefixPMF`, `fhTrajPMF`, `fhVisitationPMF`, `fhStateVisitationPMF`, and expected trajectory return `fhTrajValue`.
3. **Simulation / model-mismatch bounds**: `abs_fhTrajValue_sub_le_sum_l1`, `fhTrajValue_sub_le_sum_l1`, and nonnegative-reward variants via hybrid model telescoping.
4. **Additive rewards, performance difference, and Bellman optimality**: `fhAdditiveReward`, `fhMarkovV`, `fhMarkovQ`, `fhTrajValue_additive_eq`, `fhTrajValue_additive_sub_eq_sum_advantage`, `fhOptV`, `fhOptPolicy`, `fhTrajValue_additive_le_fhOptV`, and `fhTrajValue_sub_le_sum_reach_subopt`.

**Public declarations** (extracted from source; the module docstring lists none)

`FhTransition`, `fhHybridTransition`, `FhHistory`, `FhHistory.lastState`, `FhHistory.init`, `FhHistory.snoc`, `FhHistoryPolicy`, `FhMarkovPolicy`, `FhDetMarkovPolicy`, `FhMarkovPolicy.toHistoryPolicy`, `FhDetMarkovPolicy.toMarkovPolicy`, `FhDetMarkovPolicy.toHistoryPolicy`, `fhPrefixPMF`, `fhTrajPMF`, `fhVisitationPMF`, `fhStateVisitationPMF`, `fhTrajValue`, `abs_fhTrajValue_sub_le_sum_l1`, `fhTrajValue_sub_le_sum_l1`, `abs_fhTrajValue_sub_le_half_sum_l1`, `abs_fhTrajValue_sub_le_sum_l1_of_nonneg`, `fhTrajValue_sub_le_sum_l1_of_nonneg`, `fhAdditiveReward`, `fhMarkovV`, `fhMarkovQ`, `fhTrajValue_additive_eq`, `fhTrajValue_additive_sub_eq_sum_advantage`, `fhTrajValue_additive_sub_det_eq`, `fhTrajValue_additive_sub_det_det_eq`, `fhOptV`, `fhOptQ`, `fhOptAdv`, `fhOptPolicy`, `fhMarkovV_le_fhOptV`, `fhMarkovV_eq_fhOptV_iff_fhOptQ_eq`, `fhMarkovV_fhOptPolicy_eq`, `fhTrajValue_additive_le_fhOptV`, `fhTrajValue_additive_le_fhOptPolicy`, `fhTrajValue_sub_le_sum_reach_subopt`, `exists_nontrivial_fhMDP_history_witness` …

**Sources**: [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [Hinderer 1970](https://doi.org/10.1007/978-3-642-46229-0), *Foundations of Non-stationary Dynamic Programming with Discrete Time Parameter*; [White & White 1989](https://doi.org/10.1016/0377-2217(89)90348-2), *Markov decision processes*; [Agrawal & Jia 2022](https://doi.org/10.1287/moor.2022.1266), *Optimistic Posterior Sampling for Reinforcement Learning: Worst-Case Regret Bounds*


### Monotone Approximate Dynamic Programming Projection and Adaptive Stepsize Schedules

`PaperLib.Probability.Decision.FiniteHorizonMDP.MonotoneProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/FiniteHorizonMDP/MonotoneProjection.lean) · 33 public theorems · 4 definitions · 779 lines

Flags: 2 formalization caveats

Pointwise monotonicity projection operator $\Pi_M(V, s_0, z)$ on partially ordered state spaces (Jiang and Powell, 2015), non-expansiveness and $\ell_p$ best-approximation optimality, harmonic and George–Powell Search-Then-Converge (STC) stepsize schedules, and exact Robbins–Monro characterizations via `ProbabilityTheory.IsRobbinsMonroStepSize`, all verified under standard Lean axioms.

**Main definitions**

- `ProbabilityTheory.monotoneProj`: Jiang–Powell pointwise monotonicity projection operator $\Pi_M(V, s_0, z)$ on any partially ordered type `(S, ≤)`.
- `ProbabilityTheory.IsMonotoneProjTargetSet`: constraint set $\mathcal{K}(s_0, z) = \{W : S \to \mathbb{R} \mid \mathrm{Monotone}\,W \land W(s_0) = z\}$.
- `ProbabilityTheory.harmonicStepSize`: harmonic stepsize schedule $w / (w + n - 1)$.
- `ProbabilityTheory.stcStepSize`: George–Powell Search-Then-Converge (STC) stepsize schedule.

**Main results**

- `ProbabilityTheory.monotoneProj_self`, `ProbabilityTheory.monotoneProj_idem`, `ProbabilityTheory.monotoneProj_eq_self_of_monotone`, `ProbabilityTheory.monotone_monotoneProj`: point evaluation, idempotence, fixed-point property on monotone functions, and exact preservation of partial-order monotonicity.
- `ProbabilityTheory.abs_monotoneProj_sub_le`, `ProbabilityTheory.abs_monotoneProj_sub_smoothed_le`, `ProbabilityTheory.norm_monotoneProj_sub_le`: pointwise, smoothed-update, and supremum-norm non-expansiveness toward any monotone target $V^*$.
- `ProbabilityTheory.abs_monotoneProj_sub_self_le`, `ProbabilityTheory.sum_rpow_abs_monotoneProj_sub_le`, `ProbabilityTheory.iterated_monotoneProj_error_le`: pointwise and $\ell_p$ best-approximation optimality over $\mathcal{K}(s_0, z)$ and iterated Monotone-ADP stability bounds.
- `ProbabilityTheory.exists_not_nonexpansive_monotoneProj_nonmonotone_target`: `Fin 2` sharpness counterexample showing monotonicity of the target $V^*$ is necessary for non-expansiveness.
- `ProbabilityTheory.isRobbinsMonroStepSize_harmonicStepSize`, `ProbabilityTheory.tsum_harmonicStepSize_sq_le`, `ProbabilityTheory.stcStepSize_power_bounds`, `ProbabilityTheory.isRobbinsMonroStepSize_stcStepSize_iff`, `ProbabilityTheory.tsum_stcStepSize_sq_le`: monotonicity, power-law envelopes, exact Robbins–Monro characterizations, and quantitative $\ell_2$ bounds for harmonic and STC schedules.

**Sources**: [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [Bellman & Dreyfus 1962](https://doi.org/10.1515/9781400874651), *Applied Dynamic Programming*; [Jiang & Powell 2015](https://doi.org/10.1287/opre.2015.1425), *An Approximate Dynamic Programming Algorithm for Monotone Value Functions*; [Topkis 1978](https://doi.org/10.1287/opre.26.2.305), *Minimizing a Submodular Function on a Lattice*


### Asynchronous Finite-Horizon Tabular Q-Learning

`PaperLib.Probability.Decision.FiniteHorizonMDP.QLearning` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/FiniteHorizonMDP/QLearning.lean) · 10 public theorems · 2 definitions · 496 lines

Stage-dependent optimal state-action value functions, asynchronous tabular $Q$-learning iterates, and almost-sure backward-induction convergence for finite-horizon Markov decision processes.

**Main declarations**

- `ProbabilityTheory.fhOptQVal`, `ProbabilityTheory.fhOptQVal_def`, `ProbabilityTheory.fhOptQVal_of_lt`, `ProbabilityTheory.fhOptQVal_of_le`, `ProbabilityTheory.sup'_fhOptQVal_eq_fhOptValue`, `ProbabilityTheory.fhActionVal_fhPolicyValue_le_fhOptQVal`: stage-dependent finite-horizon optimal $Q$-function $Q_t^*(s, a)$ and its Bellman optimality and policy dominance properties.
- `ProbabilityTheory.fhQLearningIter`, `ProbabilityTheory.fhQLearningIter_def`, `ProbabilityTheory.fhQLearningIter_zero`, `ProbabilityTheory.fhQLearningIter_succ`, `ProbabilityTheory.fhQLearningIter_of_le`: asynchronous finite-horizon tabular $Q$-learning iterates on stage- and state-dependent feasible action sets.
- `ProbabilityTheory.fhQLearning_ae_tendsto`: almost-sure convergence of asynchronous finite-horizon tabular $Q$-learning to $Q_t^*(s, a)$ at all epochs $t \le N$ and feasible state-action pairs under Robbins--Monro step sizes, proved by backward induction via martingale-difference noise convergence and contraction-perturbation damping.

**Sources**: [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [Ross 1983](https://doi.org/10.1016/c2013-0-11415-8), *Introduction to Stochastic Dynamic Programming*; [Even-Dar & Mansour 2004](https://doi.org/10.5555/1005332.1005333), *Learning Rates for Q-learning*; [Clifton & Laber 2020](https://doi.org/10.1146/annurev-statistics-031219-041220), *Q-Learning: Theory and Applications*


### Subadditive Dynamic Programming and Puterman's Monotone Optimal Policy Theorem

`PaperLib.Probability.Decision.FiniteHorizonMDP.SubadditivePolicy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/FiniteHorizonMDP/SubadditivePolicy.lean) · 32 public theorems · 7 definitions · 980 lines

Bivariate subadditivity and superadditivity, discrete upper-tail transition kernels, exact discrete Abel summation by parts, first-order stochastic dominance, expectation preservation of subadditivity, Topkis's antitone selection theorem, and Puterman's finite-horizon monotone optimal policy theorem (together with the superadditive monotone dual and `Fin 2` sharpness witnesses).

**Main declarations**

- `ProbabilityTheory.IsSubadditiveOn`, `ProbabilityTheory.IsSuperadditiveOn`: bivariate subadditivity (antitone differences) and superadditivity (isotone differences) on $S \times A'$.
- `ProbabilityTheory.pmfUpperTail`, `ProbabilityTheory.upperTailKernel`: discrete upper-tail distribution and Markov transition kernel $q_t(k \mid s, a) = \sum_{j \ge k} P_t(j \mid s, a)$.
- `ProbabilityTheory.pmf_expectation_eq_summation_by_parts`, `ProbabilityTheory.pmf_expectation_le_iff_pmfUpperTail_le`, `ProbabilityTheory.isSubadditiveOn_expectation_of_upperTail`, `ProbabilityTheory.isSuperadditiveOn_expectation_of_upperTail`: discrete summation by parts, first-order stochastic dominance, and preservation of subadditivity/superadditivity under expectation against monotone value functions.
- `ProbabilityTheory.topkisMaxRule`, `ProbabilityTheory.topkisMinRule`, `ProbabilityTheory.topkisMaxRule_antitone`, `ProbabilityTheory.topkisMinRule_antitone`: Topkis's antitone maximizer selection theorems for subadditive functions.
- `ProbabilityTheory.puterman_antitone_optimal_policy`, `ProbabilityTheory.puterman_monotone_optimal_policy_of_superadditive`: Puterman's finite-horizon monotone optimal policy theorem (subadditive antitone version and superadditive isotone dual), paired with `Fin 2` sharpness counterexamples.

**Sources**: [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [Ross 1983](https://doi.org/10.1016/c2013-0-11415-8), *Introduction to Stochastic Dynamic Programming*; [Topkis 1978](https://doi.org/10.1287/opre.26.2.305), *Minimizing a Submodular Function on a Lattice*; [Jiang & Powell 2015](https://doi.org/10.1287/opre.2015.1425), *An Approximate Dynamic Programming Algorithm for Monotone Value Functions*


### Finite-Sample Quadratic Minimax Estimation, Posterior Mean, and Admissibility

`PaperLib.Probability.Decision.FiniteQuadraticMinimax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/FiniteQuadraticMinimax.lean) · 28 public theorems · 7 definitions · 846 lines

Flags: 1 formalization caveat

This module formalizes finite-sample decision theory under squared-error loss $(y - g(\theta))^2$ for finite parameter and observation spaces $\Theta$ and $\mathcal{X}$, connecting frequentist quadratic risk, Bayes risk, posterior-mean orthogonal projection, range clamping, Sion's minimax theorem, least favorable priors, and admissibility of randomized Markov-kernel estimators.

**Main declarations**

- `finiteQuadRisk`, `finiteQuadBayesRisk`, `finiteQuadMarginal`, `finiteQuadPosteriorMean`: frequentist risk, Bayes risk, marginal mass, and posterior mean with basic API.
- `finiteQuadBayesRisk_eq_posteriorMean_add`, `finiteQuadBayesRisk_posteriorMean_le`, `finiteQuadRisk_clamp_le`: posterior-mean projection, Bayes optimality, and range clamping.
- `finiteQuadMinimaxValue`, `finiteQuadMaximinValue`, `finiteQuadMinimax_eq_maximin`, `exists_finiteQuadMinimax_estimator`, `exists_finiteQuadLeastFavorablePrior`, `finiteQuadMinimax_eq_posteriorMean_of_marginal_pos`: Sion minimax duality and characterization.
- `finiteQuad_admissible_of_unique_bayes`, `isAdmissibleEstimator_deterministic_of_finiteQuad`, `isAdmissibleEstimator_deterministic_of_unique_bayes`: unique-Bayes and Markov-kernel admissibility via conditional-mean Jensen reduction.
- `exists_nontrivial_finiteQuadMinimax_saddle`, `exists_finiteQuadPosteriorMean_nonunique_of_zero_marginal`: saddle-point and sharpness witnesses.

**Sources**: [Blackwell 1953](https://doi.org/10.1214/aoms/1177729032), *Equivalent Comparisons of Experiments*; [Karlin & Rubin 1956](https://doi.org/10.1214/aoms/1177728259), *The Theory of Decision Procedures for Distributions with Monotone Likelihood Ratio*; [Sion 1958](https://doi.org/10.2140/pjm.1958.8.171), *On general minimax theorems*; [Berger 1985](https://doi.org/10.1007/978-1-4757-4286-2), *Statistical Decision Theory and Bayesian Analysis*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Rao 1973](https://doi.org/10.1002/9780470316436), *Linear Statistical Inference and its Applications*


### Shifted Gaussian Linear-Loss Envelope and Optimal Threshold

`PaperLib.Probability.Decision.GaussianLinearLoss` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/GaussianLinearLoss.lean) · 62 public theorems · 4 definitions · 973 lines

This module develops the one-dimensional shifted Gaussian linear-loss optimization problem $$L(a) = \sup_{u \in \mathbb{R}} u\,Q(u - a) = \sup_{u \ge 0} u\,Q(u - a)$$ for $a \in \mathbb{R}$, where $Q(x) = (2\pi)^{-1/2} \int_x^\infty e^{-t^2 / 2}\,\mathrm{d}t$ is `ProbabilityTheory.gaussianQ`.

**Main declarations**

- `ProbabilityTheory.existsUnique_millsRatio_sub_eq`, `ProbabilityTheory.existsUnique_millsRatio_sub_eq_self`, `ProbabilityTheory.gaussianLinearLossArgmax`, `ProbabilityTheory.millsRatio_gaussianLinearLossArgmax_sub`, `ProbabilityTheory.eq_gaussianLinearLossArgmax_of_millsRatio_sub_eq`, `ProbabilityTheory.millsRatio_sub_eq_iff_eq_gaussianLinearLossArgmax`: unique Mills-ratio root characterization of the optimal threshold $t^*(a)$.
- `ProbabilityTheory.gaussianLinearLossArgmax_pos`, `ProbabilityTheory.gaussianLinearLossArgmax_nonneg`, `ProbabilityTheory.gaussianLinearLossArgmax_zero_lt_one`, `ProbabilityTheory.strictAnti_gaussianLinearLossArgmax_sub`, `ProbabilityTheory.strictMono_neg_gaussianLinearLossArgmax_add`, `ProbabilityTheory.hasDerivAt_gaussianLinearLossArgmax`, `ProbabilityTheory.deriv_gaussianLinearLossArgmax`, `ProbabilityTheory.differentiable_gaussianLinearLossArgmax`, `ProbabilityTheory.continuous_gaussianLinearLossArgmax`, `ProbabilityTheory.strictMono_gaussianLinearLossArgmax`, `ProbabilityTheory.monotone_gaussianLinearLossArgmax`: positivity, derivative bounds in $(0, 1)$, continuity, and strict monotonicity of $t^*(a)$ and $-t^*(a) + a$.
- `ProbabilityTheory.gaussianLinearLoss`, `ProbabilityTheory.gaussianLinearLoss_def`, `ProbabilityTheory.gaussianLinearLoss_eq_sq_mul_gaussianPDFReal`, `ProbabilityTheory.gaussianLinearLoss_pos`, `ProbabilityTheory.mul_gaussianQ_le_gaussianLinearLoss`, `ProbabilityTheory.mul_gaussianQ_lt_gaussianLinearLoss`, `ProbabilityTheory.isGreatest_gaussianLinearLoss`, `ProbabilityTheory.isGreatest_gaussianLinearLoss_Ici`, `ProbabilityTheory.gaussianLinearLoss_eq_sSup`, `ProbabilityTheory.gaussianLinearLoss_eq_sSup_Ici`: value function $L(a)$ and unique global maximality on $\mathbb{R}$ and $[0, \infty)$.
- `ProbabilityTheory.hasDerivAt_gaussianLinearLoss`, `ProbabilityTheory.deriv_gaussianLinearLoss`, `ProbabilityTheory.differentiable_gaussianLinearLoss`, `ProbabilityTheory.continuous_gaussianLinearLoss`, `ProbabilityTheory.strictMono_gaussianLinearLoss`, `ProbabilityTheory.monotone_gaussianLinearLoss`, `ProbabilityTheory.strictConvexOn_gaussianLinearLoss`, `ProbabilityTheory.convexOn_gaussianLinearLoss`: envelope derivative, strict monotonicity, and strict convexity of $L(a)$.
- `ProbabilityTheory.linear_le_gaussianLinearLoss`, `ProbabilityTheory.half_mul_le_gaussianLinearLoss`, `ProbabilityTheory.gaussianLinearLoss_le_zero_add`, `ProbabilityTheory.gaussianLinearLoss_zero_mul_sqrt_le`, `ProbabilityTheory.gaussianLinearLoss_le_sqrt`, `ProbabilityTheory.tendsto_gaussianLinearLoss_div_atTop`: two-sided linear and radical envelopes for $a \ge 0$ and asymptotic unit slope $L(a) / a \to 1$.
- `ProbabilityTheory.gaussianRelExcessLoss`, `ProbabilityTheory.gaussianRelExcessLoss_def`, `ProbabilityTheory.gaussianRelExcessLoss_zero`, `ProbabilityTheory.gaussianRelExcessLoss_nonneg`, `ProbabilityTheory.gaussianRelExcessLoss_le_two`, `ProbabilityTheory.gaussianRelExcessLoss_sqrt_pi_div_two`, `ProbabilityTheory.tendsto_gaussianRelExcessLoss_atTop`: relative excess-loss ratio $\rho(a) = a / L(a)$, sharp upper bound $2$, and limit $1$.
- `ProbabilityTheory.gaussianLinearLossArgmax_zero_gt`, `ProbabilityTheory.gaussianLinearLossArgmax_zero_lt`, `ProbabilityTheory.gaussianLinearLoss_zero_gt`, `ProbabilityTheory.four_mul_gaussianLinearLoss_zero_lt`, `ProbabilityTheory.gaussianLinearLoss_one_lt_one`, `ProbabilityTheory.not_gaussianLinearLoss_le_zero_add_neg_one`: certified rational enclosures and negative-axis sharpness witness.

**Sources**: [Neyman & Pearson 1933](https://doi.org/10.1098/rsta.1933.0009), *IX. On the problem of the most efficient tests of statistical hypotheses*; [Karlin & Rubin 1956](https://doi.org/10.1214/aoms/1177728259), *The Theory of Decision Procedures for Distributions with Monotone Likelihood Ratio*; [Guntuboyina 2011](https://doi.org/10.1109/tit.2011.2110791), *Lower Bounds for the Minimax Risk Using f-Divergences, and Applications*; [Berger 1985](https://doi.org/10.1007/978-1-4757-4286-2), *Statistical Decision Theory and Bayesian Analysis*; [Lehmann 1986](https://doi.org/10.1007/978-1-4757-1923-9), *Testing Statistical Hypotheses*; [Casella & Berger 1993](https://doi.org/10.1201/9781003456285), *Statistical Inference*


### Heteroscedastic Two-Gaussian Scale-Weighted Decision Threshold

`PaperLib.Probability.Decision.GaussianThreshold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/GaussianThreshold.lean) · 34 public theorems · 1 definitions · 451 lines

This module develops the one-dimensional heteroscedastic two-Gaussian scale-weighted decision threshold $$\Delta(\mu_1, \sigma_1, \mu_2, \sigma_2) = \frac{\sigma_2}{\sigma_1 + \sigma_2}\,\mu_1 + \frac{\sigma_1}{\sigma_1 + \sigma_2}\,\mu_2$$ on top of Mathlib's `ProbabilityTheory.gaussianReal` and `ProbabilityTheory.gaussianPDFReal`.

**Main declarations**

- `ProbabilityTheory.gaussianScaleThreshold`, `ProbabilityTheory.gaussianScaleThreshold_def`, `ProbabilityTheory.gaussianScaleThreshold_eq_div`: definition and combined-fraction form.
- `ProbabilityTheory.gaussianScaleThreshold_comm`, `ProbabilityTheory.gaussianScaleThreshold_same_mean`, `ProbabilityTheory.gaussianScaleThreshold_same_scale`, `ProbabilityTheory.gaussianScaleThreshold_scale_mul`, `ProbabilityTheory.gaussianScaleThreshold_affine`, `ProbabilityTheory.gaussianScaleThreshold_neg`: symmetry, specializations, scale invariance, and affine equivariance.
- `ProbabilityTheory.lt_gaussianScaleThreshold`, `ProbabilityTheory.gaussianScaleThreshold_lt`, `ProbabilityTheory.gaussianScaleThreshold_mem_Ioo`, `ProbabilityTheory.gaussianScaleThreshold_sub_div_eq`, `ProbabilityTheory.sub_gaussianScaleThreshold_div_eq`, `ProbabilityTheory.gaussianScaleThreshold_sub_div_eq_sub_div`, `ProbabilityTheory.eq_gaussianScaleThreshold_of_sub_div_eq`, `ProbabilityTheory.sub_div_eq_sub_div_iff_eq_gaussianScaleThreshold`: interval localization and unique characterization via equal standardized distance.
- `ProbabilityTheory.gaussianReal_Ioi_gaussianScaleThreshold`, `ProbabilityTheory.gaussianReal_Iio_gaussianScaleThreshold`, `ProbabilityTheory.gaussianReal_Ioi_gaussianScaleThreshold_eq_Iio`, `ProbabilityTheory.gaussianReal_Ioi_eq_Iio_iff_eq_gaussianScaleThreshold`: standardization of both Gaussian tails at $\Delta$ and unique equal-tail characterization.
- `ProbabilityTheory.gaussianReal_Ioi_gaussianScaleThreshold_le_max`, `ProbabilityTheory.gaussianReal_Ioi_gaussianScaleThreshold_lt_max`, `ProbabilityTheory.eq_gaussianScaleThreshold_of_max_tail_le`: minimax optimality and uniqueness among all threshold classifiers on $\mathbb{R}$.
- `ProbabilityTheory.gaussianPDFReal_gaussianScaleThreshold_eq`, `ProbabilityTheory.lt_gaussianScaleThreshold_iff_gaussianPDFReal_lt`, `ProbabilityTheory.gaussianScaleThreshold_lt_iff_gaussianPDFReal_lt`: homoscedastic equal-density coincidence and exact Bayes likelihood-ratio decision regions.
- `ProbabilityTheory.gaussianScaleThreshold_zero_one_three_two`, `ProbabilityTheory.gaussianScaleThreshold_neg_one_one`, `ProbabilityTheory.gaussianReal_Ioi_gaussianScaleThreshold_zero_one_three_two`: concrete heteroscedastic and homoscedastic non-vacuity witnesses.

**Sources**: [Neyman & Pearson 1933](https://doi.org/10.1098/rsta.1933.0009), *IX. On the problem of the most efficient tests of statistical hypotheses*; [Karlin & Rubin 1956](https://doi.org/10.1214/aoms/1177728259), *The Theory of Decision Procedures for Distributions with Monotone Likelihood Ratio*; [Dong, Roth & Su 2022](https://doi.org/10.1111/rssb.12454), *Gaussian Differential Privacy*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Lehmann 1986](https://doi.org/10.1007/978-1-4757-1923-9), *Testing Statistical Hypotheses*; [Casella & Berger 1993](https://doi.org/10.1201/9781003456285), *Statistical Inference*


### Gaussian Total Variation Identities and Kraft's Minimax Theorem

`PaperLib.Probability.Decision.GaussianTotalVariation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/GaussianTotalVariation.lean) · 11 public theorems · 1 definitions · 928 lines

This module provides two foundational tools for asymptotic hypothesis testing in Gaussian models:

1. **Exact Total Variation Distance Between Homoscedastic Multivariate Gaussians**: For a positive-definite covariance matrix $S \in \mathbb{R}^{\iota \times \iota}$ and mean vectors $m_0, m_1 \in \mathbb{R}^\iota$, with Mahalanobis separation $\delta = \sqrt{(m_1 - m_0)^{\mathsf{T}} S^{-1} (m_1 - m_0)}$, the total variation distance satisfies $$D_{\mathrm{TV}}\bigl(\mathcal{N}(m_0, S),\, \mathcal{N}(m_1, S)\bigr) = \frac{1}{2}\,\mathrm{tvDist}\bigl(\mathcal{N}(m_0, S),\, \mathcal{N}(m_1, S)\bigr) = 2\,\Phi\!\left(\frac{\delta}{2}\right) - 1 = F_{\chi^2_1}\!\left(\frac{\delta^2}{4}\right).$$
2. **Kraft's Minimax Theorem**: For any two nonempty convex families $\mathcal{C}_0, \mathcal{C}_1$ of probability densities with respect to a $\sigma$-finite reference measure $\mu$ on $X$, the largest worst-case power--size gap $\inf_{g \in \mathcal{C}_1} \mathbb{E}_g[\psi] - \sup_{f \in \mathcal{C}_0} \mathbb{E}_f[\psi]$ attainable by a randomized test $\psi : X \to [0, 1]$ equals the infimum total variation distance $\inf_{f \in \mathcal{C}_0,\, g \in \mathcal{C}_1} D_{\mathrm{TV}}(P_f, P_g)$ (and every level $q \le \inf D_{\mathrm{TV}}(P_f, P_g)$ is attained by some randomized test $\psi$).

**Main declarations**

- `ProbabilityTheory.gaussianMahalanobisDist`: Mahalanobis distance $\sqrt{(m_1 - m_0)^{\mathsf{T}} S^{-1} (m_1 - m_0)}$ between Gaussian mean vectors.
- `ProbabilityTheory.cdf_chiSquaredMeasure_one_eq_cdf_gaussianReal`: identity $F_{\chi^2_1}(\delta^2 / 4) = 2\,\Phi(|\delta| / 2) - 1$.
- `ProbabilityTheory.tvDist_multivariateGaussian_eq_cdf_gaussianReal` and `ProbabilityTheory.tvDist_multivariateGaussian_eq_cdf_chiSquared`: closed-form total variation distance formulas for homoscedastic multivariate normal distributions.
- `ProbabilityTheory.kraft_minimax_tvDist_of_isFiniteMeasure` and `ProbabilityTheory.kraft_minimax_tvDist`: Kraft's convex-hull total-variation minimax theorem for dominated probability families over finite and $\sigma$-finite measure spaces.

**Sources**: [Guntuboyina 2011](https://doi.org/10.1109/tit.2011.2110791), *Lower Bounds for the Minimax Risk Using f-Divergences, and Applications*; [Reid & Williamson 2009](https://doi.org/10.48550/arxiv.0901.0356), *Information, Divergence and Risk for Binary Experiments*; [Neyman & Pearson 1933](https://doi.org/10.1098/rsta.1933.0009), *IX. On the problem of the most efficient tests of statistical hypotheses*; [Devroye, Györfi & Lugosi 1996](https://doi.org/10.1007/978-1-4612-0711-5), *A Probabilistic Theory of Pattern Recognition*; [Le Cam 1986](https://doi.org/10.1007/978-1-4612-4946-7), *Asymptotic Methods in Statistical Decision Theory*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*


### Importance-Sampling Quantile Estimators and VaR Asymptotic Normality

`PaperLib.Probability.Decision.ImportanceSamplingCLT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/ImportanceSamplingCLT.lean) · 21 public theorems · 3 definitions · 1,130 lines

This module introduces finite-sample importance-sampling (IS) estimators for the cumulative distribution function, Value-at-Risk ($\mathrm{VaR}$), and Conditional Value-at-Risk ($\mathrm{CVaR}$), establishes Radon–Nikodym expectation transfer and uniform tightness helpers, and proves Sun and Hong's (2010) Corollary 1 (IS $\mathrm{VaR}$ central limit theorem):

1. **IS estimators and empirical bridge** (`ProbabilityTheory.isCdfEst`, `ProbabilityTheory.isVaREst`, `ProbabilityTheory.isCVaREst`): monotonicity, right-continuity, finite-sample quantile Galois equivalence on the positive-weight event, almost-everywhere measurability, and exact identification with `ProbabilityTheory.empiricalCdf` and `ProbabilityTheory.tailVaR` when all likelihood weights equal $1$.
2. **Radon–Nikodym and distributional helpers** (`ProbabilityTheory.integral_mul_comp_of_map_withDensity_eq`, `ProbabilityTheory.integral_mul_indicator_of_map_withDensity_eq`, `ProbabilityTheory.tendstoInMeasure_inv_mul_sum`, `ProbabilityTheory.cdf_tailVaR_eq_of_continuousAt`, `MeasureTheory.TendstoInDistribution.eventually_measureReal_abs_gt_lt`).
3. **Sun–Hong IS $\mathrm{VaR}$ Central Limit Theorem** (`ProbabilityTheory.tendstoInDistribution_isVaR` and negated form `ProbabilityTheory.tendstoInDistribution_sub_isVaR`): if i.i.d.\ IS pairs $(Z_i, W_i)$ with $W_i \ge 0$ satisfy $(P \cdot W_0) \circ Z_0^{-1} = \nu$, the target CDF $F = \mathrm{cdf}\,\nu$ is differentiable at $v_\beta = \mathrm{VaR}_\beta^{\mathrm{tail}}(\nu)$ with positive derivative $f_v > 0$, and $W_0 \mathbf{1}_{Z_0 > v_\beta - \delta} \in L^2(P)$ for some $\delta > 0$, then $\sqrt{n}(\hat{v}_{\beta,n}^{\mathrm{IS}} - v_\beta) \xrightarrow{\mathcal{D}} \mathcal{N}(0, \mathrm{Var}(W_0 \mathbf{1}_{Z_0 > v_\beta}) / f_v^2)$.

**Main declarations**

- `ProbabilityTheory.isCdfEst`, `ProbabilityTheory.isVaREst`, `ProbabilityTheory.isCVaREst`, `ProbabilityTheory.isVaREst_le_iff_of_lt`, `ProbabilityTheory.aemeasurable_isVaREst`, `ProbabilityTheory.aemeasurable_isCVaREst`, `ProbabilityTheory.isCdfEst_const_one`, `ProbabilityTheory.isVaREst_const_one`: IS CDF, $\mathrm{VaR}$, and $\mathrm{CVaR}$ estimators and empirical bridge.
- `ProbabilityTheory.integral_mul_comp_of_map_withDensity_eq`, `ProbabilityTheory.integral_mul_indicator_of_map_withDensity_eq`, `ProbabilityTheory.tendstoInMeasure_inv_mul_sum`, `ProbabilityTheory.cdf_tailVaR_eq_of_continuousAt`, `MeasureTheory.TendstoInDistribution.eventually_measureReal_abs_gt_lt`: Radon–Nikodym transfer, weak law in measure, CDF evaluation at quantile, and uniform tightness.
- `ProbabilityTheory.tendstoInDistribution_isVaR`, `ProbabilityTheory.tendstoInDistribution_sub_isVaR`: Sun–Hong IS $\mathrm{VaR}$ CLT.

**Sources**: [Uryasev 2002](https://doi.org/10.1109/cifer.2000.844598), *Conditional value-at-risk: optimization algorithms and applications*; [Cai, Einmahl, de Haan & Zhou 2014](https://doi.org/10.1111/rssb.12069), *Estimation of the Marginal Expected Shortfall: the Mean When a Related Variable is Extreme*; [Rockafellar & Uryasev 2013](https://doi.org/10.1016/j.sorms.2013.03.001), *The fundamental risk quadrangle in risk management, optimization and statistical estimation*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*


### Lower-Tail Value-at-Risk, Lower-Tail CVaR, Envelope Differentiability, and Tail Certificates

`PaperLib.Probability.Decision.LowerCvar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/LowerCvar.lean) · 45 public theorems · 5 definitions · 863 lines

This module develops lower-tail Value-at-Risk (`lowerVaR`, `rvLowerVaR`) and CVaR (`lowerCVaR`, `rvLowerCVaR`), the concave Rockafellar–Uryasev objective (`lowerRockafellarUryasevObj`), duality with Expected Shortfall, endpoint limits (`0⁺`, `1⁻`), coherence, tail certificates, comonotonic composition, the dual bound, and Fréchet envelope differentiability with a `Bool` witness.

**Main declarations**

- `ProbabilityTheory.lowerVaR`, `ProbabilityTheory.lowerCVaR`, `ProbabilityTheory.lowerRockafellarUryasevObj`, `ProbabilityTheory.isGreatest_range_lowerRockafellarUryasevObj`, `ProbabilityTheory.lowerCVaR_eq_neg_expectedShortfall_map_neg`, `ProbabilityTheory.tendsto_lowerCVaR_nhdsLT_one`, `ProbabilityTheory.le_rvLowerCVaR_add`, `ProbabilityTheory.hasFDerivAt_rvLowerCVaR`, `ProbabilityTheory.exists_rvLowerCVaR_deriv_ne_tailConditional_fin2`.

**Sources**: [Uryasev 2002](https://doi.org/10.1109/cifer.2000.844598), *Conditional value-at-risk: optimization algorithms and applications*; [Acerbi, Nordio & Sirtori 2001](https://doi.org/10.48550/arxiv.cond-mat/0102304), *Expected Shortfall as a Tool for Financial Risk Management*; [Shapiro 2012](https://doi.org/10.1287/moor.1120.0563), *On Kusuoka Representation of Law Invariant Risk Measures*; [Rockafellar & Uryasev 2013](https://doi.org/10.1016/j.sorms.2013.03.001), *The fundamental risk quadrangle in risk management, optimization and statistical estimation*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


