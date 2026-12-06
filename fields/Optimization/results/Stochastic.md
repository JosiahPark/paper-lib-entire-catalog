# Stochastic

Area `PaperLib.Optimization.Stochastic` of DeepMind's PaperLib: 39 modules, 1,494 public theorems, 259 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Core/RobbinsSiegmundSGD` | 48 | Robbins–Siegmund Convergence and Stochastic Gradient Descent Rates |
| `Core/SVRGVarianceReduction` | 30 | Variance-Reduced Finite-Sum Optimization: SVRG Variance Bounds and Linear Convergence |
| `DivergenceDRO/Ambiguity` | 61 | Divergence Ambiguity Balls, Sublinearity, Uniform Lipschitz Convergence, and Deviations |
| `DivergenceDRO/CVaR` | 41 | Bounded Likelihood-Ratio CVaR Ambiguity Balls, Mixture Duality, and Generalized Deviations |
| `DivergenceDRO/ChiSqSensitivity` | 10 | $L^2$ Modified $\chi^2$ Worst-Case Sensitivity and Exact Bounded Attainment |
| `DivergenceDRO/SmoothSensitivity` | 35 | Smooth $f$-Divergence Worst-Case Sensitivity |
| `GaussianConic` | 59 | Second-Order Cone Reformulation of Linear Gaussian Chance Constraints and Expected Shortfall |
| `InverseQuantile` | 83 | Inverse Quantile Optimization for Finite-State Markov Decision Processes |
| `KernelDRO/Attainment` | 7 | Dual Attainment, Measurable Strong Duality, and DR-CVaR Attainment for Kernel MMD-DRO |
| `KernelDRO/Basic` | 62 | Kernel Maximum Mean Discrepancy Ambiguity Balls, Bootstrap Statistics, and Concentration |
| `KernelDRO/Duality` | 25 | Strong Duality, Representer Equivalence, and Stochastic Minimax for Kernel MMD-DRO |
| `MinimaxOracle` | 45 | Stochastic First-Order Oracles, Sequential Interaction Laws, and Noisy Binary Search Bounds |
| `MomentChance/Bonferroni` | 16 | Joint versus Individual Chance Constraints and Bonferroni Allocation |
| `MomentChance/GaussianHalfspace` | 55 | Gaussian Affine Halfspaces and Block-Bordered Semidefinite Duality |
| `MomentChance/MeanCovariance` | 36 | Mean–Covariance Ambiguity Sets and the El Ghaoui–Oks–Oustry Halfspace Theorem |
| `MomentChance/QuadraticCVaR/ChanceEquiv` | 4 | Distributionally Robust Quadratic Chance Constraints via CVaR and SDP |
| `MomentChance/QuadraticCVaR/MomentDuality` | 24 | Quadratic Worst-Case CVaR Moment Matrices and Semidefinite Duality |
| `PhiDivergenceDRO/Basic` | 40 | Discrete $\varphi$-Divergence Ambiguity Balls and Conjugate Strong Duality |
| `PhiDivergenceDRO/Reformulations` | 34 | Squared Hellinger RSOCP and Total Variation LP Reformulations |
| `ScenarioApproach/Basic` | 86 | Scenario Programs, Violation Probability, Support Scenarios, and Lagrangian Dual Filtering |
| `ScenarioApproach/CompressionDominance` | 2 | Helly Beta Tail Dominance in Scenario Optimization |
| `ScenarioApproach/CompressionUnion` | 8 | Finite-Sample Compression Union Bounds and Uniform Sharpness in Scenario Optimization |
| `ScenarioApproach/ConvexSupport` | 55 | Convex Scenario Support Bounds, Lexicographic Scenario Solvers, and Measurability |
| `ScenarioApproach/ExactFeasibility` | 16 | Subsamples, Leave-One-Out Support, and Exact Beta Distribution in Scenario Optimization |
| `ScenarioApproach/TailCalibration` | 63 | Binomial-Beta Tail Calibration, Sample Complexity Growth, and Posterior Scenario Risk |
| `ScenarioOptimization/BinomialTail` | 25 | Binomial Scenario Tails, Hypergeometric Counting, and Boolean Interval Partitions |
| `ScenarioOptimization/CampiGaratti` | 17 | The Campi--Garatti Feasibility Theorem, Epigraph Programs, and Nested Chance Constraints |
| `ScenarioOptimization/HellySupport` | 6 | Helly Support Sets and Finite-Sample Convex Scenario Counting |
| `ScenarioOptimization/NestedChance` | 28 | Nested Markov-Kernel Chance Constraints, Risk Splitting, and Scenario Sharpness Witnesses |
| `ScenarioShortfall` | 34 | Scenario-Based Empirical Shortfall Optimization: Definitions, Regularity, and Sharpness |
| `ScenarioShortfallLaw` | 4 | Exact Beta Distribution Law for Empirical Shortfall Scenario Optimization |
| `ScenarioTheory/Basic` | 64 | Foundations of Scenario Theory |
| `ScenarioTheory/BetaTail` | 6 | Beta Density Moments and Bernstein–Hausdorff Tail Identification |
| `ScenarioTheory/Exchangeability` | 18 | Ghost-Sample Exchangeability Moment Bounds for Scenario Selection |
| `ScenarioTheory/VariationalInequality` | 10 | Scenario Support Cardinality for Polyhedral Variational Inequalities |
| `StochasticRecourse/Basic` | 85 | Two-Stage Stochastic Recourse Objectives and Value Functionals |
| `StochasticRecourse/InformationValue` | 97 | Expected Value of Perfect Information, Value of the Stochastic Solution, and Madansky Bounds |
| `StochasticSearch` | 68 | Stochastic Search, Log-Expectation Score Gradients, and Natural-Gradient MPPI Equivalence |
| `TimeSeriesAggregation/Basic` | 87 | Chronological Interval Partitions, Sliding-Window Clustering, and TSA Bounds |

### Robbins–Siegmund Convergence and Stochastic Gradient Descent Rates

`PaperLib.Optimization.Stochastic.Core.RobbinsSiegmundSGD` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Stochastic/Core/RobbinsSiegmundSGD.lean) · 48 public theorems · 5 definitions · 1,488 lines

Flags: 1 formalization caveat

Unified Hilbert-space theory for Robbins–Siegmund almost-sure supermartingale convergence, projected and unconstrained SGD rates, and mini-batch variance reduction under standard Lean axioms.

**Main Results**

- `Optimization.Stochastic.Core.IsRobbinsSiegmundSequence`, `Optimization.Stochastic.Core.robbinsSiegmund_almostSure_supermartingale`, and `Optimization.Stochastic.Core.robbinsSiegmund_almostSure_of_summable_integral`: almost-sure convergence of nonnegative adapted processes with summable dissipation.
- `Optimization.Stochastic.Core.projSgdStep`, `Optimization.Stochastic.Core.weightedAvgIterate`, `Optimization.Stochastic.Core.uniformAvgIterate`, `Optimization.Stochastic.Core.norm_projSgdStep_sub_sq_le`, and `Optimization.Stochastic.Core.integral_inner_eq_zero_of_condExp_zero`: projected SGD step, weighted iterate averaging, distance contraction, and orthogonality.
- `Optimization.Stochastic.Core.sgd_convex_averaged_rate`: `O(G D / √T)` convergence rate of uniformly averaged projected SGD for convex objectives.
- `Optimization.Stochastic.Core.sgd_smoothConvex_averaged_rate` and `Optimization.Stochastic.Core.sgd_smoothConvex_expectedSmoothness_averaged_rate`: `O(L D² / T + σ D / √T)` rate for smooth convex SGD under bounded variance / expected smoothness.
- `Optimization.Stochastic.Core.sgd_stronglyConvex_stich_polynomial_rate`, `Optimization.Stochastic.Core.sgd_stronglyConvex_expWeighted_rate`, and `Optimization.Stochastic.Core.sgd_stronglyConvex_stich_exp_rate`: Robbins–Monro polynomial-averaged `O(L² D² / (μ T²) + σ² / (μ T))` rate, exponentially weighted rate, and Stich two-phase exponential-decay rate `O(L D² exp(-μ T / (2 L)) + σ² / (μ T))`.
- `Optimization.Stochastic.Core.minibatch_variance_reduction_identity` and `Optimization.Stochastic.Core.minibatch_variance_eq_div_card`: exact `1 / B` variance scaling for pairwise independent Hilbert-space mini-batches.

**Literature-linked results**

- *theorem, close match* — Robbins–Siegmund almost-sure supermartingale convergence, O(1/sqrt(T)) nonsmooth projected SGD rate, smooth convex and strongly convex SGD rates, and mini-batch variance scaling. (48 declarations; Robbins & Siegmund 1985; Nemirovski, Juditsky, Lan & Shapiro 2009)

**Sources**: [Lan 2020](https://doi.org/10.1007/978-3-030-39568-1), *First-order and Stochastic Optimization Methods for Machine Learning*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Robbins & Siegmund 1985](https://doi.org/10.1007/978-1-4612-5110-1_10), *A Convergence Theorem for Non Negative Almost Supermartingales and Some Applications*; [Nemirovski, Juditsky, Lan & Shapiro 2009](https://doi.org/10.1137/070704277), *Robust Stochastic Approximation Approach to Stochastic Programming*


### Variance-Reduced Finite-Sum Optimization: SVRG Variance Bounds and Linear Convergence

`PaperLib.Optimization.Stochastic.Core.SVRGVarianceReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Stochastic/Core/SVRGVarianceReduction.lean) · 30 public theorems · 8 definitions · 1,022 lines

Flags: 2 formalization caveats

Stochastic Variance Reduced Gradient (SVRG, Johnson–Zhang Option I) for minimizing a finite-sum objective `F(x) = n⁻¹ ∑_{i < n} f_i(x)` on a real inner product space `H`, where every component `f_i` is convex and `L`-smooth (`TauCeti.HasLipschitzGrad L (f i) (g i)`) and `F` is `μ`-strongly convex with global minimizer `xStar`.

**Main declarations**

- `Optimization.Stochastic.Core.svrgGradEst`, `svrgGradEst_def`, `svrgGradEst_eq_katyushaGradEst`, `svrgGradEst_self`, `svrgGradEst_avg_eq`: SVRG variance-reduced gradient estimator, exact identification with `TauCeti.katyushaGradEst`, vanishing snapshot difference, and unbiasedness.
- `Optimization.Stochastic.Core.svrg_avg_norm_grad_sub_sq_le`, `Optimization.Stochastic.Core.svrg_secondMoment_bounded_by_suboptimality`, `Optimization.Stochastic.Core.svrg_variance_bounded_by_suboptimality`: Johnson–Zhang component-wise cocoercivity at the optimum, second-moment bound, and suboptimality-controlled variance reduction.
- `Optimization.Stochastic.Core.svrgInnerIter`, `svrgEpochUpdate`, `svrgSnapshot`, `svrgContractionFactor`, `svrgMeasure`, `svrgOracleCalls`, `svrgEpochsForTol`: Option I multi-epoch SVRG dynamics, explicit contraction factor, uniform finite product measure, and oracle-complexity parameters.
- `Optimization.Stochastic.Core.svrg_one_step_expected_dist_sq_le`, `Optimization.Stochastic.Core.svrg_one_epoch_expected_suboptimality_le`, `Optimization.Stochastic.Core.svrg_geometric_epoch_convergence`, `Optimization.Stochastic.Core.svrg_linear_rate_three_quarters`, `Optimization.Stochastic.Core.svrg_oracle_complexity_bound`: one-step distance recursion, one-epoch contraction, `S`-epoch geometric convergence, canonical `3 / 4` tuning, and explicit `O((n + L / μ) (1 + log(Δ₀ / ε)))` gradient oracle complexity.
- `Optimization.Stochastic.Core.exists_nontrivial_svrg_witness`, `Optimization.Stochastic.Core.svrg_single_step_diverges_of_large_stepsize`, `Optimization.Stochastic.Core.svrg_epoch_diverges_of_large_stepsize`: non-degenerate positive non-interpolating quadratic witness and large-stepsize divergence sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Unbiasedness of svrgGradEst, second-moment variance bound by objective suboptimality, single-epoch contraction, geometric multi-epoch linear convergence, and O((n + L/mu) log(1/epsilon)) complexity. (30 declarations; Johnson & Zhang 2013; Xiao & Zhang 2014)

**Sources**: [Lan 2020](https://doi.org/10.1007/978-3-030-39568-1), *First-order and Stochastic Optimization Methods for Machine Learning*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Johnson & Zhang 2013](https://openalex.org/W2107438106), *Accelerating Stochastic Gradient Descent using Predictive Variance Reduction*; [Xiao & Zhang 2014](https://doi.org/10.1137/140961791), *A Proximal Stochastic Gradient Method with Progressive Variance Reduction*


### Divergence Ambiguity Balls, Sublinearity, Uniform Lipschitz Convergence, and Deviations

`PaperLib.Optimization.Stochastic.DivergenceDRO.Ambiguity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Stochastic/DivergenceDRO/Ambiguity.lean) · 61 public theorems · 5 definitions · 1,302 lines

Reusable measure-theoretic and functional-analytic foundations for divergence-based distributionally robust optimization (DRO). All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Divergence ambiguity balls, worst-case expectations, and ambiguity costs**: `PaperLib.Optimization.Stochastic.DivergenceDRO.divergenceAmbiguityBall`, `PaperLib.Optimization.Stochastic.DivergenceDRO.worstCaseExpectation`, and `PaperLib.Optimization.Stochastic.DivergenceDRO.ambiguityCost` for extended-nonnegative discrepancy functionals `d : Measure Ω → Measure Ω → ℝ≥0∞` on arbitrary measurable spaces, with negative-budget emptiness, self-membership for `0 ≤ ε`, zero-budget singleton collapse, and boundedness-above guarantees.
2. **Monotonicity, sublinear calculus, and $L^\infty$ perturbation stability**: nonnegativity of `ambiguityCost`, budget monotonicity, discrepancy anti-monotonicity, constant evaluation, shift invariance, nonnegative homogeneity, subadditivity, and uniform perturbation bounds (both under explicit integrability/boundedness and for bounded measurable objectives).
3. **Finite-state uniform Lipschitz and joint convergence**: from pointwise small-budget convergence `Φ ε X / g ε → S X` of eventually nonnegative sublinear functionals on a finite space `[Fintype Ω]` to uniform `ℓ¹` Lipschitz estimates and joint `(ε, δ) → (0⁺, 0⁺)` convergence, specialized directly to `PaperLib.Optimization.Stochastic.DivergenceDRO.ambiguityCost`.
4. **Generalized measures of deviation and point-mass collapse**: `PaperLib.Optimization.Stochastic.DivergenceDRO.IsGeneralizedDeviation` (domain closure under addition, nonnegative scaling, and constant shifts, plus nonnegativity, a.e.-constancy characterization, positive homogeneity, constant-shift invariance, and subadditivity), verification for scaled $L^2$ standard deviations `X ↦ α * √(ProbabilityTheory.variance X P)` (`0 < α`) on probability spaces, and collapse on Dirac point masses `Measure.dirac ω₀`.
5. **Non-vacuity and sharpness examples on `Bool`**: negative-budget emptiness, positive ambiguity cost separation, nontrivial standard-deviation generalized deviation, and sharpness refutations for non-shift-invariant and degenerate functionals.

**Main declarations**

- `PaperLib.Optimization.Stochastic.DivergenceDRO.divergenceAmbiguityBall`, `PaperLib.Optimization.Stochastic.DivergenceDRO.divergenceAmbiguityBall_def`, `PaperLib.Optimization.Stochastic.DivergenceDRO.mem_divergenceAmbiguityBall_iff`, `PaperLib.Optimization.Stochastic.DivergenceDRO.divergenceAmbiguityBall_eq_empty_of_neg`, `PaperLib.Optimization.Stochastic.DivergenceDRO.mem_divergenceAmbiguityBall_self`, `PaperLib.Optimization.Stochastic.DivergenceDRO.divergenceAmbiguityBall_nonempty`, `PaperLib.Optimization.Stochastic.DivergenceDRO.divergenceAmbiguityBall_zero_eq_singleton`, `PaperLib.Optimization.Stochastic.DivergenceDRO.worstCaseExpectation`, `PaperLib.Optimization.Stochastic.DivergenceDRO.worstCaseExpectation_def`, `PaperLib.Optimization.Stochastic.DivergenceDRO.worstCaseExpectation_zero`, `PaperLib.Optimization.Stochastic.DivergenceDRO.ambiguityCost`, `PaperLib.Optimization.Stochastic.DivergenceDRO.ambiguityCost_def`, `PaperLib.Optimization.Stochastic.DivergenceDRO.ambiguityCost_zero`, `PaperLib.Optimization.Stochastic.DivergenceDRO.bddAbove_image_divergenceAmbiguityBall_of_bdd`.
- `PaperLib.Optimization.Stochastic.DivergenceDRO.integral_le_worstCaseExpectation`, `PaperLib.Optimization.Stochastic.DivergenceDRO.ambiguityCost_nonneg`, `PaperLib.Optimization.Stochastic.DivergenceDRO.integral_le_worstCaseExpectation_of_bdd`, `PaperLib.Optimization.Stochastic.DivergenceDRO.ambiguityCost_nonneg_of_bdd`, `PaperLib.Optimization.Stochastic.DivergenceDRO.divergenceAmbiguityBall_mono_budget`, `PaperLib.Optimization.Stochastic.DivergenceDRO.worstCaseExpectation_mono_budget`, `PaperLib.Optimization.Stochastic.DivergenceDRO.ambiguityCost_mono_budget`, `PaperLib.Optimization.Stochastic.DivergenceDRO.ambiguityCost_nonneg_of_le_budget`, `PaperLib.Optimization.Stochastic.DivergenceDRO.worstCaseExpectation_mono_budget_of_bdd`, `PaperLib.Optimization.Stochastic.DivergenceDRO.ambiguityCost_mono_budget_of_bdd`, `PaperLib.Optimization.Stochastic.DivergenceDRO.divergenceAmbiguityBall_antitone_div`, `PaperLib.Optimization.Stochastic.DivergenceDRO.worstCaseExpectation_le_of_div_le`, `PaperLib.Optimization.Stochastic.DivergenceDRO.ambiguityCost_le_of_div_le`.
- `PaperLib.Optimization.Stochastic.DivergenceDRO.worstCaseExpectation_const`, `PaperLib.Optimization.Stochastic.DivergenceDRO.ambiguityCost_const`, `PaperLib.Optimization.Stochastic.DivergenceDRO.worstCaseExpectation_add_const`, `PaperLib.Optimization.Stochastic.DivergenceDRO.ambiguityCost_add_const`, `PaperLib.Optimization.Stochastic.DivergenceDRO.worstCaseExpectation_const_mul_of_nonneg`, `PaperLib.Optimization.Stochastic.DivergenceDRO.worstCaseExpectation_smul_of_nonneg`, `PaperLib.Optimization.Stochastic.DivergenceDRO.ambiguityCost_const_mul_of_nonneg`, `PaperLib.Optimization.Stochastic.DivergenceDRO.ambiguityCost_smul_of_nonneg`, `PaperLib.Optimization.Stochastic.DivergenceDRO.worstCaseExpectation_add_le`, `PaperLib.Optimization.Stochastic.DivergenceDRO.ambiguityCost_add_le`, `PaperLib.Optimization.Stochastic.DivergenceDRO.abs_worstCaseExpectation_sub_le`, `PaperLib.Optimization.Stochastic.DivergenceDRO.abs_ambiguityCost_sub_le`, and their `_of_measurable_of_bdd` specializations (`worstCaseExpectation_add_const_of_measurable_of_bdd`, `PaperLib.Optimization.Stochastic.DivergenceDRO.ambiguityCost_add_const_of_measurable_of_bdd`, `PaperLib.Optimization.Stochastic.DivergenceDRO.worstCaseExpectation_add_le_of_measurable_of_bdd`, `PaperLib.Optimization.Stochastic.DivergenceDRO.ambiguityCost_add_le_of_measurable_of_bdd`, `abs_worstCaseExpectation_sub_le_of_measurable_of_bdd`, `PaperLib.Optimization.Stochastic.DivergenceDRO.abs_ambiguityCost_sub_le_of_measurable_of_bdd`).
- `PaperLib.Optimization.Stochastic.DivergenceDRO.exists_lipschitz_of_pointwise_tendsto_fintype`, `PaperLib.Optimization.Stochastic.DivergenceDRO.tendsto_joint_of_pointwise_tendsto_fintype`, and their `ambiguityCost` specializations (`exists_lipschitz_ambiguityCost_of_pointwise_tendsto_fintype`, `tendsto_joint_ambiguityCost_of_pointwise_tendsto_fintype`).
- `PaperLib.Optimization.Stochastic.DivergenceDRO.IsGeneralizedDeviation`, `PaperLib.Optimization.Stochastic.DivergenceDRO.isGeneralizedDeviation_def`, `PaperLib.Optimization.Stochastic.DivergenceDRO.isGeneralizedDeviation_iff`, `PaperLib.Optimization.Stochastic.DivergenceDRO.IsGeneralizedDeviation.add_mem`, `PaperLib.Optimization.Stochastic.DivergenceDRO.IsGeneralizedDeviation.smul_mem_of_nonneg`, `PaperLib.Optimization.Stochastic.DivergenceDRO.IsGeneralizedDeviation.add_const_mem`, `PaperLib.Optimization.Stochastic.DivergenceDRO.IsGeneralizedDeviation.nonneg`, `PaperLib.Optimization.Stochastic.DivergenceDRO.IsGeneralizedDeviation.eq_zero_iff`, `PaperLib.Optimization.Stochastic.DivergenceDRO.IsGeneralizedDeviation.map_smul_of_nonneg`, `PaperLib.Optimization.Stochastic.DivergenceDRO.IsGeneralizedDeviation.map_add_const`, `PaperLib.Optimization.Stochastic.DivergenceDRO.IsGeneralizedDeviation.add_le`, `PaperLib.Optimization.Stochastic.DivergenceDRO.IsGeneralizedDeviation.eq_zero_of_ae_const`, `PaperLib.Optimization.Stochastic.DivergenceDRO.IsGeneralizedDeviation.pos_of_not_ae_const`.
- `PaperLib.Optimization.Stochastic.DivergenceDRO.isGeneralizedDeviation_mul_sqrt_variance`, `PaperLib.Optimization.Stochastic.DivergenceDRO.eq_zero_of_isGeneralizedDeviation_dirac` (and `eq_zero_of_isGeneralizedDeviation_dirac_of_aemeasurable`).

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in Stochastic.DivergenceDRO.Ambiguity (Divergence Ambiguity Balls, Sublinearity, Uniform Lipschitz Convergence, and Deviations). (15 declarations; Ben-Tal, den Hertog, De Waegenaere et al. 2012; Duchi & Namkoong 2021; Zhu & Fukushima 2009)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in Stochastic.DivergenceDRO.Ambiguity (Divergence Ambiguity Balls, Sublinearity, Uniform Lipschitz Convergence, and Deviations). (15 declarations; Ben-Tal, den Hertog, De Waegenaere et al. 2012; Duchi & Namkoong 2021; Zhu & Fukushima 2009)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in Stochastic.DivergenceDRO.Ambiguity (Divergence Ambiguity Balls, Sublinearity, Uniform Lipschitz Convergence, and Deviations). (16 declarations; Ben-Tal, den Hertog, De Waegenaere et al. 2012; Duchi & Namkoong 2021; Zhu & Fukushima 2009)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in Stochastic.DivergenceDRO.Ambiguity (Divergence Ambiguity Balls, Sublinearity, Uniform Lipschitz Convergence, and Deviations). (15 declarations; Ben-Tal, den Hertog, De Waegenaere et al. 2012; Duchi & Namkoong 2021; Zhu & Fukushima 2009)

**Sources**: [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Csiszár 1967](https://openalex.org/W3127518054), *Information-type measures of difference of probability distributions and indirect observation*; [Ben-Tal, den Hertog, De Waegenaere et al. 2012](https://doi.org/10.1287/mnsc.1120.1641), *Robust Solutions of Optimization Problems Affected by Uncertain Probabilities*; [Duchi & Namkoong 2021](https://doi.org/10.1214/20-aos2004), *Learning models with uniform performance via distributionally robust optimization*; [Zhu & Fukushima 2009](https://doi.org/10.1287/opre.1080.0684), *Worst-Case Conditional Value-at-Risk with Application to Robust Portfolio Management*


### Bounded Likelihood-Ratio CVaR Ambiguity Balls, Mixture Duality, and Generalized Deviations

`PaperLib.Optimization.Stochastic.DivergenceDRO.CVaR` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Stochastic/DivergenceDRO/CVaR.lean) · 41 public theorems · 6 definitions · 1,039 lines

Measure-theoretic primal–dual equivalence between bounded likelihood-ratio interval ambiguity balls and mean–$\mathrm{CVaR}$ mixtures on arbitrary probability spaces, together with the generalized-deviation characterization of $\mathrm{CVaR}_{P, \alpha} - \mathbb{E}_P$:

1. **Likelihood-ratio interval ambiguity balls**: `PaperLib.Optimization.cvarAmbiguityBall`, the extended-nonnegative indicator discrepancy `PaperLib.Optimization.cvarIntervalDiv` bridging directly to `PaperLib.Optimization.Stochastic.DivergenceDRO.divergenceAmbiguityBall`, `PaperLib.Optimization.Stochastic.DivergenceDRO.worstCaseExpectation`, and `PaperLib.Optimization.Stochastic.DivergenceDRO.ambiguityCost`, with self-membership, singleton collapse at $\varepsilon = 0$ and $\alpha = 0$, and monotonicity in the ambiguity budget $\varepsilon$.
2. **Exact mean–$\mathrm{CVaR}$ mixture duality and explicit tail-tilted attainment**: transfer of $L^1(P)$ integrability to every measure in the ball, the primal upper bound $\mathbb{E}_Q[X] \le (1 - \varepsilon)\mathbb{E}_P[X] + \varepsilon\,\mathrm{CVaR}_{P, \alpha}(X)$, an explicit tail-tilted attaining probability measure constructed from the quantile level $t = \mathrm{VaR}_{P, \alpha}(X)$, exact formulas for `PaperLib.Optimization.cvarWorstCaseExpectation` and `PaperLib.Optimization.cvarAmbiguityCost`, and exact linear small-budget sensitivity as $\varepsilon \to 0^+$.
3. **Generalized-deviation characterization of $\mathrm{CVaR}_{P, \alpha} - \mathbb{E}_P$**: `PaperLib.Optimization.cvarDeviation` satisfies nonnegativity, subadditivity, positive homogeneity, constant-shift invariance, and the Rockafellar–Uryasev tail-excess decomposition showing that `cvarDeviation P α X = 0` iff $X$ is $P$-almost surely constant for $\alpha \in (0, 1)$, yielding `PaperLib.Optimization.Stochastic.DivergenceDRO.IsGeneralizedDeviation` on $L^1(P)$.
4. **Non-vacuity and sharpness witnesses on `Bool`**: exact computation for the symmetric Bernoulli distribution on `Bool`, strict positivity of the ambiguity cost and deviation at $\alpha = 1/2$, and failure of `PaperLib.Optimization.Stochastic.DivergenceDRO.IsGeneralizedDeviation` at $\alpha = 0$.

**Main declarations**

- `PaperLib.Optimization.cvarAmbiguityBall`, `PaperLib.Optimization.cvarAmbiguityBall_def`, `PaperLib.Optimization.mem_cvarAmbiguityBall_iff`, `PaperLib.Optimization.cvarIntervalDiv`, `PaperLib.Optimization.cvarIntervalDiv_def`, `PaperLib.Optimization.cvarIntervalDiv_eq_zero_iff`, `PaperLib.Optimization.cvarIntervalDiv_eq_top_iff`, `PaperLib.Optimization.cvarIntervalDiv_self`, `PaperLib.Optimization.divergenceAmbiguityBall_cvarIntervalDiv`, `PaperLib.Optimization.cvarWorstCaseExpectation`, `PaperLib.Optimization.cvarWorstCaseExpectation_def`, `PaperLib.Optimization.worstCaseExpectation_cvarIntervalDiv`, `PaperLib.Optimization.cvarAmbiguityCost`, `PaperLib.Optimization.cvarAmbiguityCost_def`, `PaperLib.Optimization.ambiguityCost_cvarIntervalDiv`.
- `PaperLib.Optimization.mem_cvarAmbiguityBall_self`, `PaperLib.Optimization.cvarAmbiguityBall_nonempty`, `PaperLib.Optimization.cvarAmbiguityBall_zero_right`, `PaperLib.Optimization.cvarAmbiguityBall_zero_left`, `PaperLib.Optimization.cvarAmbiguityBall_mono_budget`.
- `PaperLib.Optimization.integrable_of_mem_cvarAmbiguityBall`, `PaperLib.Optimization.rvExpectedShortfall_zero_eq_integral`, `PaperLib.Optimization.integral_le_mean_cvar_of_mem_cvarAmbiguityBall`, `PaperLib.Optimization.exists_max_cvarAmbiguityBall`, `PaperLib.Optimization.isGreatest_image_cvarAmbiguityBall`, `PaperLib.Optimization.bddAbove_image_cvarAmbiguityBall`, `PaperLib.Optimization.cvarWorstCaseExpectation_eq`, `PaperLib.Optimization.cvarAmbiguityCost_eq`, `PaperLib.Optimization.tendsto_cvarAmbiguityCost_div_nhdsGT_zero`.
- `PaperLib.Optimization.cvarDeviation`, `PaperLib.Optimization.cvarDeviation_def`, `PaperLib.Optimization.cvarDeviation_apply`, `PaperLib.Optimization.cvarDeviation_congr_ae`, `PaperLib.Optimization.cvarDeviation_zero_left`, `PaperLib.Optimization.cvarDeviation_nonneg`, `PaperLib.Optimization.cvarDeviation_add_le`, `PaperLib.Optimization.cvarDeviation_smul_of_nonneg`, `PaperLib.Optimization.cvarDeviation_add_const`, `PaperLib.Optimization.cvarDeviation_eq_tail_excess_sum`, `PaperLib.Optimization.cvarDeviation_eq_zero_iff_ae_eq_const`, `PaperLib.Optimization.isGeneralizedDeviation_cvarDeviation`.
- `PaperLib.Optimization.isGeneralizedDeviation_cvarDeviation_half_bool`, `PaperLib.Optimization.cvarDeviation_uniformBoolMeasure_indicator`, `PaperLib.Optimization.cvarWorstCaseExpectation_uniformBoolMeasure_indicator`, `PaperLib.Optimization.cvarAmbiguityCost_uniformBoolMeasure_indicator`, `PaperLib.Optimization.not_isGeneralizedDeviation_cvarDeviation_zero_bool`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in Stochastic.DivergenceDRO.CVaR (Bounded Likelihood-Ratio CVaR Ambiguity Balls, Mixture Duality, and Generalized Deviations). (15 declarations; Ben-Tal, den Hertog, De Waegenaere et al. 2012; Duchi & Namkoong 2021; Zhu & Fukushima 2009)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in Stochastic.DivergenceDRO.CVaR (Bounded Likelihood-Ratio CVaR Ambiguity Balls, Mixture Duality, and Generalized Deviations). (15 declarations; Ben-Tal, den Hertog, De Waegenaere et al. 2012; Duchi & Namkoong 2021; Zhu & Fukushima 2009)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in Stochastic.DivergenceDRO.CVaR (Bounded Likelihood-Ratio CVaR Ambiguity Balls, Mixture Duality, and Generalized Deviations). (11 declarations; Ben-Tal, den Hertog, De Waegenaere et al. 2012; Duchi & Namkoong 2021; Zhu & Fukushima 2009)

**Sources**: [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Csiszár 1967](https://openalex.org/W3127518054), *Information-type measures of difference of probability distributions and indirect observation*; [Ben-Tal, den Hertog, De Waegenaere et al. 2012](https://doi.org/10.1287/mnsc.1120.1641), *Robust Solutions of Optimization Problems Affected by Uncertain Probabilities*; [Duchi & Namkoong 2021](https://doi.org/10.1214/20-aos2004), *Learning models with uniform performance via distributionally robust optimization*; [Zhu & Fukushima 2009](https://doi.org/10.1287/opre.1080.0684), *Worst-Case Conditional Value-at-Risk with Application to Robust Portfolio Management*


### $L^2$ Modified $\chi^2$ Worst-Case Sensitivity and Exact Bounded Attainment

`PaperLib.Optimization.Stochastic.DivergenceDRO.ChiSqSensitivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Stochastic/DivergenceDRO/ChiSqSensitivity.lean) · 10 public theorems · 1 definitions · 642 lines

Non-asymptotic bounds, exact bounded attainment, and small-budget $\sqrt{\delta}$ sensitivity expansions for modified $\chi^2$-divergence ambiguity balls `PaperLib.Optimization.fDivAmbiguityBall modChiSqGen P δ`:

1. **$L^2$ modified $\chi^2$ sensitivity and exact bounded attainment**: global $L^2(P)$ bound `√(2 * δ) * √(variance X P)`, $L^2(P)$ stability, exact bounded attainment for `2 * δ * M ^ 2 ≤ variance X P`, and general $L^2(P)$ truncation limit.
2. **Non-vacuity and zero-curvature sharpness witnesses on `Bool`**: closed-form evaluation on the symmetric Bernoulli measure on `Bool`, strict positivity, and quartic ($\kappa = 0$) divergence.

**Main declarations**

- `PaperLib.Optimization.integrable_of_mem_fDivAmbiguityBall_modChiSqGen`, `PaperLib.Optimization.bddAbove_image_fDivAmbiguityBall_modChiSqGen`, `PaperLib.Optimization.fDivAmbiguityCost_modChiSqGen_le`, `PaperLib.Optimization.abs_fDivAmbiguityCost_modChiSqGen_sub_le`, `PaperLib.Optimization.fDivAmbiguityCost_modChiSqGen_eq_of_bdd`, `PaperLib.Optimization.tendsto_fDivAmbiguityCost_modChiSqGen_div_nhdsGT_zero`.
- `PaperLib.Optimization.modChiSqDiv_bernoulli_uniformBoolMeasure`, `PaperLib.Optimization.fDivAmbiguityCost_modChiSqGen_uniformBoolMeasure_indicator`, `PaperLib.Optimization.exists_pos_fDivAmbiguityCost_modChiSqGen_bool`, `PaperLib.Optimization.not_tendsto_fDivAmbiguityCost_div_sqrt_pow_four_bool`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in Stochastic.DivergenceDRO.ChiSqSensitivity (Modified Worst-Case Sensitivity and Exact Bounded Attainment). (10 declarations; Ben-Tal, den Hertog, De Waegenaere et al. 2012; Duchi & Namkoong 2021; Zhu & Fukushima 2009)

**Sources**: [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Ben-Tal, den Hertog, De Waegenaere et al. 2012](https://doi.org/10.1287/mnsc.1120.1641), *Robust Solutions of Optimization Problems Affected by Uncertain Probabilities*; [Duchi & Namkoong 2021](https://doi.org/10.1214/20-aos2004), *Learning models with uniform performance via distributionally robust optimization*; [Zhu & Fukushima 2009](https://doi.org/10.1287/opre.1080.0684), *Worst-Case Conditional Value-at-Risk with Application to Robust Portfolio Management*


### Smooth $f$-Divergence Worst-Case Sensitivity

`PaperLib.Optimization.Stochastic.DivergenceDRO.SmoothSensitivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Stochastic/DivergenceDRO/SmoothSensitivity.lean) · 35 public theorems · 5 definitions · 1,119 lines

Non-asymptotic bounds and small-budget $\sqrt{\delta}$ sensitivity expansions for Csiszár $f$-divergence ambiguity balls:

1. **General $f$-divergence ambiguity balls and modified $\chi^2$ bridge**: `PaperLib.Optimization.fDivAmbiguityBall`, `PaperLib.Optimization.fDivWorstCaseExpectation`, `PaperLib.Optimization.fDivAmbiguityCost`, `PaperLib.Optimization.modChiSqGen`, and `PaperLib.Optimization.modChiSqDiv`, with absolute-continuity transfer, almost-everywhere bounded sublinear calculus, and `modChiSqDiv μ ν = (1 / 2 : ℝ≥0∞) * chiSqDiv μ ν`.
2. **Smooth $f$-divergence sensitivity ($\phi(1 + h) = \frac{\kappa}{2} h^2 + o(h^2)$)**: derivation from second derivatives via Cauchy's mean value theorem, global nonnegativity, uniform non-asymptotic upper bounds, first-order $\sqrt{\delta}$-sensitivity `√(2 / κ) * √(variance X P)`, and uniform convergence across uniformly bounded families.

**Main declarations**

- `PaperLib.Optimization.fDivAmbiguityBall` (`_def`, `mem_..._iff`, `_eq_empty_of_neg`, `mem_..._self`, `_nonempty`, `absolutelyContinuous_of_mem_fDivAmbiguityBall`), `PaperLib.Optimization.fDivWorstCaseExpectation` (`_def`), `PaperLib.Optimization.fDivAmbiguityCost` (`_def`, `_eq`).
- `PaperLib.Optimization.integrable_of_mem_fDivAmbiguityBall_of_ae_bdd`, `PaperLib.Optimization.bddAbove_image_fDivAmbiguityBall_of_ae_bdd`, `PaperLib.Optimization.fDivAmbiguityCost_nonneg_of_ae_bdd`, `PaperLib.Optimization.fDivAmbiguityCost_mono_budget_of_ae_bdd`, `PaperLib.Optimization.fDivAmbiguityCost_add_const_of_ae_bdd`, `PaperLib.Optimization.fDivAmbiguityCost_smul_of_nonneg`, `PaperLib.Optimization.fDivAmbiguityCost_add_le_of_ae_bdd`.
- `PaperLib.Optimization.modChiSqGen` (`_def`, `_apply`, `_one`, `_nonneg`, `convexOn_modChiSqGen`), `PaperLib.Optimization.modChiSqDiv` (`_def`, `_eq_half_chiSqDiv`, `_self`, `_eq_zero_iff`), `PaperLib.Optimization.mem_fDivAmbiguityBall_modChiSqGen_iff`, `PaperLib.Optimization.fDivAmbiguityBall_modChiSqGen_zero`, `PaperLib.Optimization.fDivAmbiguityBall_modChiSqGen_eq_empty_of_neg`, `PaperLib.Optimization.fDivAmbiguityCost_modChiSqGen_zero`.
- `PaperLib.Optimization.tendsto_sub_half_mul_sq_div_sq_of_hasDerivAt`, `PaperLib.Optimization.fDivSubgrad_eq_zero_of_tendsto_quad`, `PaperLib.Optimization.nonneg_of_convexOn_of_tendsto_quad`, `PaperLib.Optimization.fDivAmbiguityCost_le_smooth`, `PaperLib.Optimization.tendsto_uniform_fDivAmbiguityCost_div_smooth`, `PaperLib.Optimization.tendsto_fDivAmbiguityCost_div_nhdsGT_zero_smooth`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in Stochastic.DivergenceDRO.SmoothSensitivity (Smooth -Divergence Worst-Case Sensitivity). (15 declarations; Ben-Tal, den Hertog, De Waegenaere et al. 2012; Duchi & Namkoong 2021; Zhu & Fukushima 2009)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in Stochastic.DivergenceDRO.SmoothSensitivity (Smooth -Divergence Worst-Case Sensitivity). (16 declarations; Ben-Tal, den Hertog, De Waegenaere et al. 2012; Duchi & Namkoong 2021; Zhu & Fukushima 2009)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in Stochastic.DivergenceDRO.SmoothSensitivity (Smooth -Divergence Worst-Case Sensitivity). (4 declarations; Ben-Tal, den Hertog, De Waegenaere et al. 2012; Duchi & Namkoong 2021; Zhu & Fukushima 2009)

**Sources**: [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Csiszár 1967](https://openalex.org/W3127518054), *Information-type measures of difference of probability distributions and indirect observation*; [Ben-Tal, den Hertog, De Waegenaere et al. 2012](https://doi.org/10.1287/mnsc.1120.1641), *Robust Solutions of Optimization Problems Affected by Uncertain Probabilities*; [Duchi & Namkoong 2021](https://doi.org/10.1214/20-aos2004), *Learning models with uniform performance via distributionally robust optimization*; [Zhu & Fukushima 2009](https://doi.org/10.1287/opre.1080.0684), *Worst-Case Conditional Value-at-Risk with Application to Robust Portfolio Management*


### Second-Order Cone Reformulation of Linear Gaussian Chance Constraints and Expected Shortfall

`PaperLib.Optimization.Stochastic.GaussianConic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Stochastic/GaussianConic.lean) · 59 public theorems · 2 definitions · 968 lines

This module develops the exact deterministic second-order cone reformulation of linear Gaussian chance constraints and Gaussian Conditional Value-at-Risk ($\mathrm{CVaR}$, or Expected Shortfall) under standard Lean axioms, following Boyd and Vandenberghe (*Convex Optimization*, 2004, Section 4.4.2), Rockafellar and Uryasev (2000), and Shapiro, Dentcheva, and Ruszczyński (*Lectures on Stochastic Programming*, 2009):

1. **Affine functionals of multivariate and diagonal Gaussian laws**: `ChanceConstrained.diagonalCovMatrix` and `ChanceConstrained.diagonalGaussianMeasure`, together with pushforward scalar Gaussian laws, exact expectations, exact variances, and Euclidean norm standard deviations of affine functionals `fun ξ ↦ c + ⟪a, ξ⟫` under positive-semidefinite `ProbabilityTheory.multivariateGaussian m S` and `fun ξ ↦ c ± ∑ i, a i * ξ i` under `ChanceConstrained.diagonalGaussianMeasure σ`.
2. **Exact quantile and Lorentz second-order cone chance-constraint equivalences**: upper-tail, lower-tail, tightened two-sided box, and centered symmetric interval chance constraints for all violation probabilities `η ∈ Set.Ioo (0 : ℝ) 1` across both positive and zero variances, Lorentz cone membership in `ProperCone.secondOrderCone` and convexity of the feasible set for `η ∈ Set.Ioc (0 : ℝ) (1 / 2)`, and a sharpness counterexample proving non-convexity for every `η ∈ Set.Ioo (1 / 2 : ℝ) 1`.
3. **Closed-form Gaussian Expected Shortfall ($\mathrm{CVaR}$) and convex SOCP epigraph**: closed-form evaluation `ChanceConstrained.expectedShortfall_gaussianReal` for all `μ : ℝ`, `v : ℝ≥0`, and `ϱ ∈ Set.Ioo (0 : ℝ) 1`, affine specializations under multivariate and diagonal Gaussian measures, second-order cone epigraph equivalences, and global convexity across the entire tail range `ϱ ∈ Set.Ioo (0 : ℝ) 1`.

**Main declarations**

- `ChanceConstrained.diagonalCovMatrix`, `ChanceConstrained.diagonalGaussianMeasure`, `ChanceConstrained.posSemidef_diagonalCovMatrix`, `ChanceConstrained.map_affine_inner_multivariateGaussian`, `ChanceConstrained.map_affine_diagonalGaussianMeasure`, `ChanceConstrained.variance_affine_inner_multivariateGaussian`, `ChanceConstrained.variance_affine_diagonalGaussianMeasure`, `ChanceConstrained.sqrt_variance_affine_diagonalGaussianMeasure`.
- `ChanceConstrained.gaussianReal_Iic_ge_iff`, `ChanceConstrained.gaussianReal_Ici_ge_iff`, `ChanceConstrained.gaussianReal_Icc_symm_ge_iff`, `ChanceConstrained.multivariateGaussian_inner_le_iff`, `ChanceConstrained.diagonalGaussianMeasure_sum_le_iff`, `ChanceConstrained.diagonalGaussianMeasure_affine_le_iff`, `ChanceConstrained.diagonalGaussianMeasure_affine_mem_Icc_iff`, `ChanceConstrained.diagonalGaussianMeasure_sum_le_iff_mem_secondOrderCone`, `ChanceConstrained.convex_diagonalGaussian_chanceSet`, `ChanceConstrained.not_convex_diagonalGaussian_chance_of_gt_half`.
- `ChanceConstrained.integral_Ioi_mul_gaussianPDFReal_zero_one`, `ChanceConstrained.expectedShortfall_gaussianReal`, `ChanceConstrained.rvExpectedShortfall_multivariateGaussian_affine`, `ChanceConstrained.rvExpectedShortfall_diagonalGaussianMeasure_affine`, `ChanceConstrained.rvExpectedShortfall_diagonalGaussianMeasure_affine_le_iff_exists_norm_le`, `ChanceConstrained.rvExpectedShortfall_diagonalGaussianMeasure_affine_le_iff_mem_secondOrderCone`, `ChanceConstrained.convexOn_rvExpectedShortfall_diagonalGaussianMeasure_affine`.

**Literature-linked results**

- *theorem, close match* — Pushforward Gaussian laws, exact expectations and Euclidean standard deviations of affine functionals, and exact Lorentz second-order cone reformulations of Gaussian chance and CVaR constraints. (61 declarations; Zhu & Fukushima 2009; Andersson, Mausser, Rosen & Uryasev 2001)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Zhu & Fukushima 2009](https://doi.org/10.1287/opre.1080.0684), *Worst-Case Conditional Value-at-Risk with Application to Robust Portfolio Management*; [Andersson, Mausser, Rosen & Uryasev 2001](https://doi.org/10.1007/pl00011399), *Credit risk optimization with Conditional Value-at-Risk criterion*


### Inverse Quantile Optimization for Finite-State Markov Decision Processes

`PaperLib.Optimization.Stochastic.InverseQuantile` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Stochastic/InverseQuantile.lean) · 83 public theorems · 24 definitions · 1,445 lines

This module develops reusable theory for inverse quantile-criterion optimization in finite-state Markov decision processes (MDPs), covering the next-state quantile objective, finite piecewise-constant plateau structure, optimal action correspondences and deterministic tie-breaking selectors, average Hamming loss over state–action datasets, single-parameter and state-partitioned inverse quantile optimization, modal-action data lower bounds, uniform realizability exactness, and concrete `Fin 3` positive and sharpness witnesses showing that sharing modal actions does not by itself eliminate partition loss gaps.

**Main declarations**

- **Next-state quantile objective and support infimum**: `PaperLib.Optimization.quantileObj`, `PaperLib.Optimization.essInfSupport`, `PaperLib.Optimization.quantileObjExt`, `PaperLib.Optimization.essInfSupport_eq_min'`, `PaperLib.Optimization.essInfSupport_le_quantileObj`, `PaperLib.Optimization.monotoneOn_quantileObj`, `PaperLib.Optimization.monotoneOn_quantileObjExt`, `PaperLib.Optimization.quantileObj_mem_support`, `PaperLib.Optimization.setIntegral_Ioo_quantileObj_eq_sum`.
- **Finite piecewise-constant plateau structure**: `PaperLib.Optimization.cdfThresholds`, `PaperLib.Optimization.allCdfThresholds`, `PaperLib.Optimization.finite_image_quantileObj_Ioc`, `PaperLib.Optimization.finite_image_quantileObjExt_Icc`, `PaperLib.Optimization.quantileObj_eq_of_cdf_interval`, `PaperLib.Optimization.quantileObj_eqOn_of_disjoint_cdfThresholds`, `PaperLib.Optimization.quantileObj_eqOn_Ioo_of_disjoint_allCdfThresholds`.
- **Optimal action correspondence and tie-breaking selectors**: `PaperLib.Optimization.optActionSet`, `PaperLib.Optimization.optActionSet_nonempty`, `PaperLib.Optimization.IsArgmaxSelector`, `PaperLib.Optimization.canonicalArgmaxSelector`, `PaperLib.Optimization.isArgmaxSelector_canonicalArgmaxSelector`.
- **Average Hamming loss and inverse quantile optimization**: `PaperLib.Optimization.avgHammingLoss`, `PaperLib.Optimization.avgHammingLoss_nonneg`, `PaperLib.Optimization.avgHammingLoss_le_one`, `PaperLib.Optimization.avgHammingLoss_eq_zero_iff`, `PaperLib.Optimization.singleQuantileLoss`, `PaperLib.Optimization.partitionedQuantileLoss`, `PaperLib.Optimization.optPartitionedQuantileLoss`, `PaperLib.Optimization.finite_image_singleQuantileLoss`, `PaperLib.Optimization.exists_isMinOn_singleQuantileLoss`, `PaperLib.Optimization.finite_image_partitionedQuantileLoss`, `PaperLib.Optimization.exists_isMinOn_partitionedQuantileLoss`, `PaperLib.Optimization.optPartitionedQuantileLoss_le_of_refines`, `PaperLib.Optimization.optPartitionedQuantileLoss_id_le`.
- **Modal-action lower bounds, uniform realizability, and sharpness**: `PaperLib.Optimization.actionCount`, `PaperLib.Optimization.stateCount`, `PaperLib.Optimization.maxActionCount`, `PaperLib.Optimization.modalLowerBound`, `PaperLib.Optimization.modalLowerBound_le_partitionedQuantileLoss`, `PaperLib.Optimization.modalLowerBound_le_optPartitionedQuantileLoss`, `PaperLib.Optimization.optPartitionedQuantileLoss_eq_modalLowerBound_of_uniformRealizable`, `PaperLib.Optimization.optPartitionedQuantileLoss_eq_of_refines_of_uniformRealizable`, `PaperLib.Optimization.exists_fin3_modalPartition_strict_gap` (along with a private `Fin 3` positive uniform-realizability witness).

**Sources**: [Koenker 2005](https://doi.org/10.1017/cbo9780511754098), *Quantile Regression*; [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [de Castro & Galvao 2019](https://doi.org/10.3982/ecta15146), *Dynamic Quantile Models of Rational Behavior*


### Dual Attainment, Measurable Strong Duality, and DR-CVaR Attainment for Kernel MMD-DRO

`PaperLib.Optimization.Stochastic.KernelDRO.Attainment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Stochastic/KernelDRO/Attainment.lean) · 7 public theorems · 2 definitions · 1,106 lines

This module establishes positive-radius dual attainment, bounded measurable strong duality, and exact distributionally robust conditional value-at-risk (DR-CVaR) equivalence for reproducing kernel Hilbert space (RKHS) maximum mean discrepancy (MMD) ambiguity balls:

1. **Weak-$*$ dual attainment for `ε > 0`**: via Banach--Alaoglu compactness in `WeakDual ℝ hk.KolmogorovSpace` and Riesz representation (`InnerProductSpace.toDual`), both standard MMD-DRO dual problems and DR-CVaR dual problems attain their optimal values whenever `ε > 0` (without requiring separability of `hk.KolmogorovSpace` or `Ξ`).
2. **Strong duality and DR-CVaR minimax for bounded measurable losses**: on a compact metric Borel space `Ξ` with jointly continuous positive-semidefinite kernel `k`, upper semicontinuous envelope relaxation combined with finite measurable cover approximation inside `mmdAmbiguityBall hk μ₀ ε` yields strong duality, minimax interchange, and exact semi-infinite RKHS equivalence for arbitrary bounded measurable losses when `ε > 0`.
3. **Positive-radius indicator witnesses on `[0, 1]`**: concrete Gaussian RBF witnesses showing how positive radius `ε > 0` restores strong duality and attainment for the discontinuous indicator `1_{(0, 1]}` and its DR-CVaR counterpart.

**Main declarations**

- `PaperLib.Optimization.exists_mmdDRODual_attained_of_pos_eps`: dual attainment for bounded-above measurable losses on arbitrary measurable spaces when `ε > 0`.
- `PaperLib.Optimization.exists_mmdDRCVaR_dual_attained_of_pos_eps`: infimal attainment in the semi-infinite RKHS DR-CVaR dual problem for bounded measurable losses when `ε > 0` and `α ∈ (0, 1)`.
- `PaperLib.Optimization.mmdDROPrimalVal_eq_mmdDRODualVal_of_bounded_measurable_of_pos_eps`: strong duality for arbitrary bounded measurable losses on compact metric Borel spaces when `ε > 0`.
- `PaperLib.Optimization.sup_inf_cvar_obj_eq_inf_sup_of_bounded_measurable_of_pos_eps`: stochastic minimax interchange for bounded measurable CVaR losses when `ε > 0` and `α ∈ (0, 1)`.
- `PaperLib.Optimization.sup_cvar_obj_nonpos_iff_exists_rkhs_of_bounded_measurable_of_pos_eps`: exact semi-infinite RKHS characterization of nonpositive worst-case CVaR when `ε > 0`.
- `PaperLib.Optimization.mmdDRO_dual_attained_indicator_Ioc` and `PaperLib.Optimization.mmdDRCVaR_attained_indicator_Ioc`: concrete Gaussian RBF witnesses on `[0, 1]`.

**Sources**: [Berlinet & Thomas-Agnan 2004](https://doi.org/10.1007/978-1-4419-9096-9), *Reproducing Kernel Hilbert Spaces in Probability and Statistics*; [Muandet, Fukumizu, Sriperumbudur & Schölkopf 2017](https://doi.org/10.1561/9781680832891), *Kernel Mean Embedding of Distributions: A Review and Beyond*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Zhu, Jitkrittum, Diehl & Schölkopf 2020](https://doi.org/10.48550/arxiv.2006.06981), *Kernel Distributionally Robust Optimization*; [Staib & Jegelka 2019](https://doi.org/10.48550/arxiv.1905.10943), *Distributionally Robust Optimization and Generalization in Kernel Methods*; [Muandet, Fukumizu, Sriperumbudur & Schölkopf 2017](https://doi.org/10.1561/2200000060), *Kernel Mean Embedding of Distributions: A Review and Beyond*; [Gretton, Borgwardt, Rasch et al. 2012](https://doi.org/10.5555/2188385.2188410), *A kernel two-sample test*


### Kernel Maximum Mean Discrepancy Ambiguity Balls, Bootstrap Statistics, and Concentration

`PaperLib.Optimization.Stochastic.KernelDRO.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Stochastic/KernelDRO/Basic.lean) · 62 public theorems · 8 definitions · 944 lines

This module develops Hilbert-space geometry, empirical $V$-statistic calculus, and dimension-free finite-sample concentration for distributionally robust optimization (DRO) over reproducing kernel Hilbert space (RKHS) maximum mean discrepancy (MMD) ambiguity balls on general measurable spaces:

1. **Bounded-kernel bounds & Bochner integrability (`PaperLib.Matrix.PosSemidef`)**: Cauchy--Schwarz bounds, feature-norm and RKHS evaluation bounds under $k(\xi, \xi) \le C$, strong measurability on second-countable spaces, Bochner integrability, $\int_\Xi g\,\mathrm{d}\mu = \langle g, m_k(\mu) \rangle$, and $\|m_k(P)\| \le \sqrt{C}$ for probability measures.
2. **MMD & ambiguity balls (`PaperLib.Matrix.PosSemidef`, `PaperLib.Optimization`)**: $\mathrm{MMD}_k(\mu, \nu) = \|m_k(\mu) - m_k(\nu)\|$, pseudometric and double-integral identities, $\mathcal{B}_k(\mu_0, \varepsilon)$, emptiness for $\varepsilon < 0$, center membership, monotonicity, and convexity.
3. **Empirical feature means, bootstrap $V$-statistics & quantiles**: empirical feature means, equality with `TauCeti.Probability.empiricalFiniteMeasure` KMEs, squared/unsquared bootstrap MMD $V$-statistics, Hilbert-norm identities for all $N \in \mathbb{N}$, and `empiricalOrderQuantile`.
4. **Dimension-free finite-sample MMD concentration (`PaperLib.Optimization`)**: second-moment identity and $\sqrt{C/N}$ expectation bound, bounded differences ($2\sqrt{C}/N$), McDiarmid's tail bound, and $(1 - \delta)$ empirical ball coverage at radius $\ge \sqrt{C/N} + \sqrt{2C\log(1/\delta)/N}$.
5. **Gaussian RBF witnesses on $\mathbb{R}$ (`PaperLib.Optimization`)**: strict Dirac separation and finite-sample concentration under `ProbabilityTheory.gaussianReal 0 1`.

**Main declarations**

- `PaperLib.Matrix.PosSemidef.mmd`, `PaperLib.Matrix.PosSemidef.mmd_sq_eq_integral`, `PaperLib.Matrix.PosSemidef.abs_apply_le_sqrt_mul_sqrt`, `PaperLib.Matrix.PosSemidef.abs_apply_le_of_diag_le`, `PaperLib.Matrix.PosSemidef.norm_kolmogorovFeature_le_sqrt`, `PaperLib.Matrix.PosSemidef.abs_rkhs_apply_le_sqrt_mul_norm`, `PaperLib.Matrix.PosSemidef.stronglyMeasurable_kolmogorovFeature_of_continuous`, `PaperLib.Matrix.PosSemidef.integrable_kolmogorovFeature_of_stronglyMeasurable_of_le`, `PaperLib.Matrix.PosSemidef.integrable_rkhs_apply`, `PaperLib.Matrix.PosSemidef.integral_rkhs_apply_eq_inner`, `PaperLib.Matrix.PosSemidef.norm_kernelMeanEmbedding_le_sqrt`, `PaperLib.Optimization.mmdAmbiguityBall`, `PaperLib.Optimization.mmdAmbiguityBall_eq_empty_of_neg`, `PaperLib.Optimization.self_mem_mmdAmbiguityBall`, `PaperLib.Optimization.mmdAmbiguityBall_mono`, `PaperLib.Optimization.mem_mmdAmbiguityBall_convex_comb`, `PaperLib.Optimization.convex_mmdAmbiguityBall`.
- `PaperLib.Matrix.PosSemidef.empiricalFeatureMean`, `PaperLib.Matrix.PosSemidef.kernelMeanEmbedding_empiricalFiniteMeasure`, `PaperLib.Matrix.PosSemidef.kernelMeanEmbedding_empiricalFiniteMeasure_of_measurableSingleton`, `PaperLib.Optimization.bootstrapMMDSq`, `PaperLib.Optimization.bootstrapMMD`, `PaperLib.Optimization.bootstrapMMDSq_eq_norm_sub_sq`, `PaperLib.Optimization.bootstrapMMD_eq_norm_sub`, `PaperLib.Optimization.bootstrapMMD_eq_mmd_empiricalFiniteMeasure`, `PaperLib.Optimization.empiricalOrderQuantile`, `PaperLib.Optimization.empiricalOrderQuantile_mono`.
- `PaperLib.Optimization.mmdConcentrationRadius`, `PaperLib.Optimization.empiricalKMEDev`, `PaperLib.Optimization.integral_empiricalKMEDev_sq`, `PaperLib.Optimization.integral_empiricalKMEDev_sq_le`, `PaperLib.Optimization.integral_empiricalKMEDev_le`, `PaperLib.Optimization.hasBoundedDifferences_empiricalKMEDev`, `PaperLib.Optimization.measureReal_empiricalKMEDev_ge_le`, `PaperLib.Optimization.measureReal_empiricalKMEDev_le_mmdConcentrationRadius`, `PaperLib.Optimization.measureReal_mem_mmdAmbiguityBall_empiricalFiniteMeasure`, `PaperLib.Optimization.gaussianRBF_mmd_dirac_zero_one_pos`, `PaperLib.Optimization.gaussianRBF_mem_mmdAmbiguityBall_gaussianReal`.

**Sources**: [Berlinet & Thomas-Agnan 2004](https://doi.org/10.1007/978-1-4419-9096-9), *Reproducing Kernel Hilbert Spaces in Probability and Statistics*; [Muandet, Fukumizu, Sriperumbudur & Schölkopf 2017](https://doi.org/10.1561/9781680832891), *Kernel Mean Embedding of Distributions: A Review and Beyond*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Gretton, Borgwardt, Rasch et al. 2012](https://doi.org/10.5555/2188385.2188410), *A kernel two-sample test*; [Muandet, Fukumizu, Sriperumbudur & Schölkopf 2017](https://doi.org/10.1561/2200000060), *Kernel Mean Embedding of Distributions: A Review and Beyond*


### Strong Duality, Representer Equivalence, and Stochastic Minimax for Kernel MMD-DRO

`PaperLib.Optimization.Stochastic.KernelDRO.Duality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Stochastic/KernelDRO/Duality.lean) · 25 public theorems · 10 definitions · 1,492 lines

Fenchel--Rockafellar strong duality, primal attainment, orthogonal-projection representer equivalence, hypothesis sharpness witnesses, and Sion minimax interchange for distributionally robust optimization over RKHS maximum mean discrepancy (MMD) ambiguity balls.

**Main declarations**

- `PaperLib.Optimization.mmdDROPrimalVal`, `mmdDRODualObj`, `mmdDRODualVal`, `mmdDROPrimalVal_le_mmdDRODualVal`, `rkhsFeatureComb`, `exists_rkhs_sampled_dual_iff_exists_gram_representer`: weak duality and Gram representer.
- `PaperLib.Optimization.continuousMapOfRKHS`, `isCompact_probabilityMeasure_mmdAmbiguityBall`, `mmdDROPrimalVal_eq_mmdDRODualVal_of_continuous`, `exists_isMaxOn_mmdAmbiguityBall_of_continuous` (and `_of_upperSemicontinuous`): weak compactness, strong duality, and primal attainment.
- `PaperLib.Optimization.mmdDRO_duality_gap_indicator_Ioc`, `mmdDRO_dual_not_attained_indicator_Ici`, `sup_inf_cvar_obj_eq_inf_sup_of_continuous` (`_of_upperSemicontinuous`), `sup_cvar_obj_nonpos_iff_forall_pos_exists_rkhs`: sharpness & CVaR.

**Sources**: [Berlinet & Thomas-Agnan 2004](https://doi.org/10.1007/978-1-4419-9096-9), *Reproducing Kernel Hilbert Spaces in Probability and Statistics*; [Muandet, Fukumizu, Sriperumbudur & Schölkopf 2017](https://doi.org/10.1561/9781680832891), *Kernel Mean Embedding of Distributions: A Review and Beyond*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Staib & Jegelka 2019](https://doi.org/10.48550/arxiv.1905.10943), *Distributionally Robust Optimization and Generalization in Kernel Methods*; [Zhu, Jitkrittum, Diehl & Schölkopf 2020](https://doi.org/10.48550/arxiv.2006.06981), *Kernel Distributionally Robust Optimization*; [Gretton, Borgwardt, Rasch et al. 2012](https://doi.org/10.5555/2188385.2188410), *A kernel two-sample test*; [Muandet, Fukumizu, Sriperumbudur & Schölkopf 2017](https://doi.org/10.1561/2200000060), *Kernel Mean Embedding of Distributions: A Review and Beyond*


### Stochastic First-Order Oracles, Sequential Interaction Laws, and Noisy Binary Search Bounds

`PaperLib.Optimization.Stochastic.MinimaxOracle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Stochastic/MinimaxOracle.lean) · 45 public theorems · 9 definitions · 1,039 lines

Reusable optimization-oracle and sequential information-theoretic foundations for minimax oracle complexity lower bounds in smooth and locally Polyak–Łojasiewicz stochastic optimization:

1. **Stochastic first-order oracle predicates (`PaperLib.Optimization.IsBatchSmoothOracle`, `PaperLib.Optimization.IsBoundedGradOracle`)**: unbiased mean-squared batch-smooth stochastic gradient oracles and uniformly bounded stochastic gradient oracles on real normed spaces, together with monotonicity, Lipschitz expectation bounds, and the inner-product-space variance inequality `∫ z, ‖gv x z - g x‖ ^ 2 ∂PZ ≤ G ^ 2`.
2. **Adaptive sequential interaction laws and KL chain rule (`PaperLib.ProbabilityTheory.seqObsLaw`)**: inductive $T$-round adaptive query-observation joint laws via `MeasureTheory.Measure.compProd` (`⊗ₘ`), the exact one-step relative-entropy chain rule (`PaperLib.ProbabilityTheory.klDiv_seqObsLaw_succ`), time-additive and a.e.-localized KL upper bounds (`PaperLib.ProbabilityTheory.klDiv_seqObsLaw_le`), and scalar additive Gaussian query bounds (`PaperLib.ProbabilityTheory.klDiv_gaussianReal_seqObsLaw_le`).
3. **Noisy binary search lower bound (`PaperLib.ProbabilityTheory.nbsKernel`, `PaperLib.ProbabilityTheory.noisyBinarySearch_lower_bound`)**: Bernoulli comparison oracle kernel on `Fin N`, quadratic and mutual-information KL bounds via `InformationTheory.binaryKL`, and Fano-based lower bounds `((1 - δ) * Real.log N - Real.log 2) / (16 * p ^ 2) ≤ T` for both `p ∈ Set.Ioo 0 (1 / 4]` and `p ∈ Set.Ioo 0 (1 / 2)`.
4. **Non-vacuity & sharpness witnesses**: private concrete `[Nontrivial E]` witness on `EuclideanSpace ℝ (Fin 2)` satisfying both `IsBatchSmoothOracle` and `IsBoundedGradOracle` with strict sharpness failures, plus private concrete `Fin 4` adaptive noisy binary search witnesses.

**Main declarations**

- **Oracle predicates**: `PaperLib.Optimization.IsBatchSmoothOracle`, `PaperLib.Optimization.isBatchSmoothOracle_def`, `PaperLib.Optimization.isBatchSmoothOracle_iff`, `PaperLib.Optimization.IsBatchSmoothOracle.mono`, `PaperLib.Optimization.IsBatchSmoothOracle.norm_grad_sub_le`, `PaperLib.Optimization.IsBoundedGradOracle`, `PaperLib.Optimization.isBoundedGradOracle_def`, `PaperLib.Optimization.isBoundedGradOracle_iff`, `PaperLib.Optimization.IsBoundedGradOracle.mono`, `PaperLib.Optimization.variance_le_sq_of_isBoundedGradOracle`.
- **Sequential interaction & KL bounds**: `PaperLib.ProbabilityTheory.seqHistEquiv`, `PaperLib.ProbabilityTheory.seqObsLaw`, `PaperLib.ProbabilityTheory.seqObsLaw_zero`, `PaperLib.ProbabilityTheory.seqObsLaw_succ`, `PaperLib.ProbabilityTheory.isProbabilityMeasure_seqObsLaw`, `PaperLib.ProbabilityTheory.klDiv_seqObsLaw_succ`, `PaperLib.ProbabilityTheory.klDiv_seqObsLaw_le_sum`, `PaperLib.ProbabilityTheory.klDiv_seqObsLaw_le`, `PaperLib.ProbabilityTheory.gaussianObsKernel`, `PaperLib.ProbabilityTheory.klDiv_gaussianReal_seqObsLaw_le_of_ae`, `PaperLib.ProbabilityTheory.klDiv_gaussianReal_seqObsLaw_le`.
- **Noisy binary search**: `PaperLib.ProbabilityTheory.nbsKernel`, `PaperLib.ProbabilityTheory.nbsKernel_def`, `PaperLib.ProbabilityTheory.nbsKernel_apply`, `PaperLib.ProbabilityTheory.klDiv_nbsKernel_le_of_mem_Ioo`, `PaperLib.ProbabilityTheory.klDiv_nbsKernel_le`, `PaperLib.ProbabilityTheory.noisyBinarySearch_lower_bound`, `PaperLib.ProbabilityTheory.noisyBinarySearch_lower_bound_log_two`, `PaperLib.ProbabilityTheory.noisyBinarySearch_lower_bound_of_mem_Ioo`.

**Literature-linked results**

- *theorem, close match* — Proves variance and expected-smoothness bounds for stochastic first-order oracles, the KL-divergence chain rule for T-round adaptive sequential policies, Gaussian and binary-symmetric KL bounds, and minimax noisy binary search lower bounds. (45 declarations; Agarwal, Bartlett, Ravikumar & Wainwright 2009)

**Sources**: [Wainwright & Jordan 2007](https://doi.org/10.1561/9781601981851), *Graphical Models, Exponential Families, and Variational Inference*; [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*; [Agarwal, Bartlett, Ravikumar & Wainwright 2009](https://arxiv.org/abs/1009.0571), *Information-theoretic lower bounds on the oracle complexity of convex optimization*


### Joint versus Individual Chance Constraints and Bonferroni Allocation

`PaperLib.Optimization.Stochastic.MomentChance.Bonferroni` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Stochastic/MomentChance/Bonferroni.lean) · 16 public theorems · 0 definitions · 321 lines

This module establishes the three structural relationships between joint chance constraints (JCCs), individual chance constraints (ICCs), and additive risk-budget allocations:

1. **Distributionally robust joint implies individual**: whenever a decision `x` is distributionally robust JCC feasible at risk tolerance `ε` across a family `Pset` of finite measures, each constituent constraint `g j` holds with `Measure.real` at least `1 - ε` under every `P ∈ Pset`.
2. **Bonferroni sum-budget sufficiency**: for any probability measure `P` (and pointwise across any ambiguity set `Pset` of probability measures), allocating risk budgets `εs : Fin m → ℝ` with `∑ j, εs j ≤ ε` across measurable individual constraint events guarantees joint chance-constraint feasibility at level `ε`, specializing for `m ≠ 0` to the uniform split `ε / m`.
3. **Failure of unadjusted individual-to-joint implication**: on `EuclideanSpace ℝ (Fin 2)` under the standard bivariate Gaussian `ProbabilityTheory.multivariateGaussian 0 1`, for every interior risk tolerance `ε ∈ Set.Ioo 0 1`, each coordinate threshold `ζ j ≤ gaussianReliabilityIndex ε` has exact probability `1 - ε`, whereas the joint quadrant event has exact probability `(1 - ε) ^ 2 < 1 - ε`, refuting both single-measure and singleton distributionally robust JCC feasibility without risk-budget adjustment.

**Main declarations**

- `PaperLib.ChanceConstrained.isDRJCCFeasible_fin_one_iff`, `PaperLib.ChanceConstrained.IsDRJCCFeasible.measureReal_ge_of_mem`, `PaperLib.ChanceConstrained.IsDRJCCFeasible.forall_icc`, `PaperLib.ChanceConstrained.IsDRJCCFeasible.implies_icc`.
- `PaperLib.ChanceConstrained.isMeasureJCCFeasible_of_bonferroni`, `PaperLib.ChanceConstrained.isMeasureJCCFeasible_of_uniform_bonferroni`, `PaperLib.ChanceConstrained.isDRJCCFeasible_of_bonferroni`, `PaperLib.ChanceConstrained.isDRJCCFeasible_of_uniform_bonferroni`.
- `PaperLib.ChanceConstrained.multivariateGaussian_zero_one_coord_le`, `PaperLib.ChanceConstrained.multivariateGaussian_zero_one_forall_le`, `PaperLib.ChanceConstrained.bivariateStdGaussian_coord_le`, `PaperLib.ChanceConstrained.bivariateStdGaussian_coord_zero_le`, `PaperLib.ChanceConstrained.bivariateStdGaussian_coord_one_le`, `PaperLib.ChanceConstrained.bivariateStdGaussian_joint_le`, `PaperLib.ChanceConstrained.bivariateStdGaussian_joint_lt_one_sub`, `PaperLib.ChanceConstrained.not_isMeasureJCCFeasible_bivariateStdGaussian`.

**Sources**: [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Nemirovski & Shapiro 2006](https://doi.org/10.1137/050622328), *Convex Approximations of Chance Constrained Programs*; [Zymler, Kuhn & Rustem 2013](https://doi.org/10.1007/s10107-011-0494-7), *Distributionally robust joint chance constraints with second-order moment information*


### Gaussian Affine Halfspaces and Block-Bordered Semidefinite Duality

`PaperLib.Optimization.Stochastic.MomentChance.GaussianHalfspace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Stochastic/MomentChance/GaussianHalfspace.lean) · 55 public theorems · 6 definitions · 883 lines

This module develops the exact deterministic second-order cone reformulation of affine chance constraints under multivariate Gaussian measures and the block-bordered semidefinite programming duality for the directional standard deviation penalty $\kappa \lVert S^{1/2} v \rVert$:

1. **Gaussian reliability index and matrix square-root geometry**: the negated standard Gaussian lower quantile `PaperLib.ChanceConstrained.gaussianReliabilityIndex`, its cumulative distribution inversion, median vanishing, sign thresholds, and strict antitonicity on $(0, 1)$, together with Euclidean norm and kernel characterizations of the positive-semidefinite matrix square root `(CFC.sqrt S).toEuclideanLin v`.
2. **Exact second-order cone equivalence for Gaussian halfspaces**: across all thresholds $\varepsilon \in (0, 1)$ and all positive-semidefinite covariance matrices $S$ (including singular covariances and zero-variance directions), the affine chance constraint $\gamma_{m, S}(\{\zeta : c + \langle v, \zeta \rangle \le 0\}) \ge 1 - \varepsilon$ is equivalent to $c + \langle v, m \rangle + \kappa_{\mathrm{G}}(\varepsilon) \lVert S^{1/2} v \rVert \le 0$.
3. **Block-bordered semidefinite duality, rank-one attainment, and singular sharpness**: the $(I \sqcup \{*\}) \times (I \sqcup \{*\})$ bordered matrix `PaperLib.ChanceConstrained.stdDevBorderedMatrix`, feasibility predicate `PaperLib.ChanceConstrained.IsStdDevSDPFeasible`, linear trace objective `PaperLib.ChanceConstrained.stdDevSDPObj`, weak duality for $\kappa \ge 0$, universal infimum identity for $\kappa > 0$, explicit rank-one optimal attainment when $S^{1/2} v \ne 0$ or $v = 0$ (hence unconditionally when $S$ is positive definite), and strict non-attainment when $S^{1/2} v = 0$ with $v \ne 0$.

**Main declarations**

- `PaperLib.ChanceConstrained.gaussianReliabilityIndex`, `PaperLib.ChanceConstrained.cdf_neg_gaussianReliabilityIndex`, `PaperLib.ChanceConstrained.cdf_gaussianReliabilityIndex`, `PaperLib.ChanceConstrained.gaussianReliabilityIndex_inv_two`, `PaperLib.ChanceConstrained.gaussianReliabilityIndex_one_half`, `PaperLib.ChanceConstrained.gaussianReliabilityIndex_pos_iff`, `PaperLib.ChanceConstrained.gaussianReliabilityIndex_nonneg_iff`, `PaperLib.ChanceConstrained.gaussianReliabilityIndex_neg_iff`, `PaperLib.ChanceConstrained.strictAntiOn_gaussianReliabilityIndex`.
- `PaperLib.ChanceConstrained.norm_sqrt_toEuclideanLin_sq`, `PaperLib.ChanceConstrained.norm_sqrt_toEuclideanLin_eq_sqrt_inner`, `PaperLib.ChanceConstrained.sqrt_toEuclideanLin_eq_zero_iff`, `PaperLib.ChanceConstrained.sqrt_toEuclideanLin_eq_zero_iff_of_posDef`.
- `PaperLib.ChanceConstrained.multivariateGaussian_halfspace_ge_iff`.
- `PaperLib.ChanceConstrained.stdDevBorderedMatrix`, `PaperLib.ChanceConstrained.IsStdDevSDPFeasible`, `PaperLib.ChanceConstrained.stdDevSDPObj`, `PaperLib.ChanceConstrained.stdDevOptMatrix`, `PaperLib.ChanceConstrained.stdDevOptSlack`.
- `PaperLib.ChanceConstrained.mul_norm_sqrt_le_stdDevSDPObj`, `PaperLib.ChanceConstrained.nonempty_stdDevSDPObj_set`, `PaperLib.ChanceConstrained.bddBelow_stdDevSDPObj_set`, `PaperLib.ChanceConstrained.sInf_stdDevSDPObj_eq`, `PaperLib.ChanceConstrained.exists_isLeast_stdDevSDPObj_of_ne_zero_or_eq_zero`, `PaperLib.ChanceConstrained.exists_isLeast_stdDevSDPObj_of_posDef`, `PaperLib.ChanceConstrained.z_pos_and_stdDevSDPObj_pos_of_sqrt_eq_zero`, `PaperLib.ChanceConstrained.not_exists_stdDevSDPObj_eq_zero_of_sqrt_eq_zero`, `PaperLib.ChanceConstrained.sInf_eq_zero_and_not_exists_stdDevSDPObj_eq_zero_fin_two`.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Calafiore & El Ghaoui 2006](https://doi.org/10.1007/s10957-006-9084-x), *On Distributionally Robust Chance-Constrained Linear Programs*


### Mean–Covariance Ambiguity Sets and the El Ghaoui–Oks–Oustry Halfspace Theorem

`PaperLib.Optimization.Stochastic.MomentChance.MeanCovariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Stochastic/MomentChance/MeanCovariance.lean) · 36 public theorems · 9 definitions · 991 lines

Flags: 2 formalization caveats

This module develops distributionally robust affine chance constraints over mean–covariance ambiguity sets on finite-dimensional Euclidean spaces:

1. **Mean–covariance ambiguity set and Cantelli reliability index**: the set `PaperLib.ChanceConstrained.meanCovAmbiguitySet m S` of Borel probability measures `P` on `EuclideanSpace ℝ ι` with `MemLp id 2 P`, Bochner expectation `m`, and coordinate covariance matrix `TauCeti.covMatrix P = S`, together with the Cantelli reliability index `PaperLib.ChanceConstrained.cantelliReliabilityIndex ε = √((1 - ε) / ε)`, its positivity, squared inversion on `(0, 1]`, and strict antitonicity on `(0, 1)`.
2. **Nonemptiness and directional projection moments**: multivariate Gaussian membership for positive-semidefinite `S`, necessity of `S.PosSemidef`, the characterization `(meanCovAmbiguitySet m S).Nonempty ↔ S.PosSemidef`, Dirac membership at zero covariance, and `L^2` integrability, expectation `⟪v, m⟫`, and variance `⟪v, S.toEuclideanLin v⟫ = ‖(CFC.sqrt S).toEuclideanLin v‖ ^ 2` of linear projections `ζ ↦ ⟪v, ζ⟫`.
3. **Extremal two-point–Rademacher lift**: explicit finite-support probability measure `PaperLib.ChanceConstrained.extremalMeanCovMeasure m S w s` constructed over `Bool × (ι → Bool)` by combining a two-point Cantelli law along a unit direction `w` with an orthogonal Rademacher projection and pushing through `m + S^{1/2} ·`, proving membership in `meanCovAmbiguitySet m S` and upper-branch halfspace tail control `≤ s ^ 2 / (1 + s ^ 2)`.
4. **El Ghaoui–Oks–Oustry exact second-order cone reformulation and Gaussian comparison**: exact equivalence between worst-case halfspace satisfaction at level `1 - ε` across `meanCovAmbiguitySet m S` and the deterministic second-order cone inequality `c + ⟪v, m⟫ + cantelliReliabilityIndex ε * ‖(CFC.sqrt S).toEuclideanLin v‖ ≤ 0` for all positive-semidefinite `S` and `ε ∈ (0, 1)`, domination `gaussianReliabilityIndex ε ≤ cantelliReliabilityIndex ε`, and a concrete two-dimensional witness on `Fin 2` demonstrating strict conservatism over the Gaussian law at `ε = 1 / 2`.

**Main declarations**

- `PaperLib.ChanceConstrained.meanCovAmbiguitySet`, `PaperLib.ChanceConstrained.mem_meanCovAmbiguitySet_iff`.
- `PaperLib.ChanceConstrained.cantelliReliabilityIndex`, `PaperLib.ChanceConstrained.cantelliReliabilityIndex_nonneg`, `PaperLib.ChanceConstrained.cantelliReliabilityIndex_pos`, `PaperLib.ChanceConstrained.cantelliReliabilityIndex_one`, `PaperLib.ChanceConstrained.cantelliReliabilityIndex_inv_two`, `PaperLib.ChanceConstrained.cantelliReliabilityIndex_one_half`, `PaperLib.ChanceConstrained.sq_cantelliReliabilityIndex`, `PaperLib.ChanceConstrained.cantelliReliabilityIndex_lt_cantelliReliabilityIndex`, `PaperLib.ChanceConstrained.strictAntiOn_cantelliReliabilityIndex`.
- `PaperLib.ChanceConstrained.multivariateGaussian_mem_meanCovAmbiguitySet`, `PaperLib.ChanceConstrained.posSemidef_of_mem_meanCovAmbiguitySet`, `PaperLib.ChanceConstrained.nonempty_meanCovAmbiguitySet_iff`, `PaperLib.ChanceConstrained.dirac_mem_meanCovAmbiguitySet_zero`, `PaperLib.ChanceConstrained.memLp_inner_of_mem_meanCovAmbiguitySet`, `PaperLib.ChanceConstrained.integral_inner_of_mem_meanCovAmbiguitySet`, `PaperLib.ChanceConstrained.variance_inner_of_mem_meanCovAmbiguitySet`, `PaperLib.ChanceConstrained.variance_inner_eq_norm_sqrt_sq_of_mem_meanCovAmbiguitySet`.
- `PaperLib.ChanceConstrained.extremalTwoPointVal`, `PaperLib.ChanceConstrained.rademacherSignVec`, `PaperLib.ChanceConstrained.extremalAtomWeight`, `PaperLib.ChanceConstrained.extremalLiftStdVec`, `PaperLib.ChanceConstrained.inner_extremalLiftStdVec`, `PaperLib.ChanceConstrained.extremalLiftMap`, `PaperLib.ChanceConstrained.extremalMeanCovMeasure`, `PaperLib.ChanceConstrained.extremalMeanCovMeasure_mem_meanCovAmbiguitySet`, `PaperLib.ChanceConstrained.extremalMeanCovMeasure_halfspace_le`.
- `PaperLib.ChanceConstrained.forall_mem_meanCovAmbiguitySet_halfspace_ge_iff`, `PaperLib.ChanceConstrained.gaussianReliabilityIndex_le_cantelliReliabilityIndex`, `PaperLib.ChanceConstrained.gaussianReliabilityIndex_lt_cantelliReliabilityIndex_of_ge_one_half`, `PaperLib.ChanceConstrained.gaussianReliabilityIndex_one_half_lt_cantelliReliabilityIndex_one_half`, `PaperLib.ChanceConstrained.multivariateGaussian_halfspace_ge_and_not_forall_meanCov_fin_two`.

**Sources**: [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [El Ghaoui, Oks & Oustry 2003](https://doi.org/10.1287/opre.51.4.543.16101), *Worst-Case Value-At-Risk and Robust Portfolio Optimization: A Conic Programming Approach*; [Calafiore & El Ghaoui 2006](https://doi.org/10.1007/s10957-006-9084-x), *On Distributionally Robust Chance-Constrained Linear Programs*; [Bertsimas & Popescu 2005](https://doi.org/10.1137/s1052623401399903), *Optimal Inequalities in Probability Theory: A Convex Optimization Approach*


### Distributionally Robust Quadratic Chance Constraints via CVaR and SDP

`PaperLib.Optimization.Stochastic.MomentChance.QuadraticCVaR.ChanceEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Stochastic/MomentChance/QuadraticCVaR/ChanceEquiv.lean) · 4 public theorems · 0 definitions · 863 lines

Building on `PaperLib.Optimization.Stochastic.MomentChance.QuadraticCVaR.MomentDuality`, this module establishes the exact Zymler–Kuhn–Rustem worst-case Conditional Value-at-Risk ($\mathrm{CVaR}$) and semidefinite programming (SDP) equivalences for quadratic chance constraints over mean–covariance ambiguity sets `PaperLib.ChanceConstrained.meanCovAmbiguitySet m S` on `EuclideanSpace ℝ ι`:

1. **Quadratic boundary density**: for every real quadratic form `L` on `EuclideanSpace ℝ ι`, whenever `{x | 0 < L x}` is nonempty, every point `x₀` with `L x₀ = 0` is a limit of strict-positivity points (`L x > 0`).
2. **Worst-case quadratic chance-constraint SDP and CVaR equivalence (Lemma 1 + Lemma 2)**: under `S.PosDef`, symmetric `Q`, and `ρ ∈ Set.Ioo 0 1`, exact equivalence between
- `∀ P ∈ meanCovAmbiguitySet m S, 1 - ρ ≤ P.real {ξ | L ξ ≤ 0}`,
- `∀ P ∈ meanCovAmbiguitySet m S, rvExpectedShortfall P (1 - ρ) L ≤ 0` (`PaperLib.ChanceConstrained.forall_mem_meanCovAmbiguitySet_quad_le_zero_iff_cvar`), and
- `∃ β M, IsQuadCVaRSDPFeasible Q q q₀ β M ∧ β + ρ⁻¹ * inner ℝ (momentAugMatrix m S) M ≤ 0` (`PaperLib.ChanceConstrained.forall_mem_meanCovAmbiguitySet_quad_le_zero_iff_sdp`).
3. **Non-vacuity and boundary sharpness witnesses**: explicit `Fin 1` non-vacuity witness `PaperLib.ChanceConstrained.exists_quadCVaR_witness_fin_one` and `ρ = 0` boundary sharpness counterexample `PaperLib.ChanceConstrained.not_forall_mem_meanCovAmbiguitySet_quad_le_zero_of_rho_zero`.

**Main declarations**

- `PaperLib.ChanceConstrained.forall_mem_meanCovAmbiguitySet_quad_le_zero_iff_sdp`.
- `PaperLib.ChanceConstrained.forall_mem_meanCovAmbiguitySet_quad_le_zero_iff_cvar`.
- `PaperLib.ChanceConstrained.exists_quadCVaR_witness_fin_one`.
- `PaperLib.ChanceConstrained.not_forall_mem_meanCovAmbiguitySet_quad_le_zero_of_rho_zero`.

**Sources**: [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Zymler, Kuhn & Rustem 2013](https://doi.org/10.1007/s10107-011-0494-7), *Distributionally robust joint chance constraints with second-order moment information*; [El Ghaoui, Oks & Oustry 2003](https://doi.org/10.1287/opre.51.4.543.16101), *Worst-Case Value-At-Risk and Robust Portfolio Optimization: A Conic Programming Approach*; [Bertsimas & Popescu 2005](https://doi.org/10.1137/s1052623401399903), *Optimal Inequalities in Probability Theory: A Convex Optimization Approach*


### Quadratic Worst-Case CVaR Moment Matrices and Semidefinite Duality

`PaperLib.Optimization.Stochastic.MomentChance.QuadraticCVaR.MomentDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Stochastic/MomentChance/QuadraticCVaR/MomentDuality.lean) · 24 public theorems · 7 definitions · 1,323 lines

This module develops second-order moment matrix representations, weak duality, spectral atomic lifting, and conic Slater strong duality (with primal and dual attainment) for worst-case Conditional Value-at-Risk ($\mathrm{CVaR}$) of inhomogeneous quadratic functions over mean–covariance ambiguity sets `PaperLib.ChanceConstrained.meanCovAmbiguitySet m S` on `EuclideanSpace ℝ ι`:

1. **Second-order moment matrix and quadratic expectations**: `PaperLib.ChanceConstrained.momentAugMatrix m S` representing the homogeneous `(ι ⊕ Unit)` second-moment matrix with `(1 / 2) • (S + Sᵀ) + m mᵀ`, `m`, `mᵀ`, and `1`; positive semidefiniteness under `S.PosSemidef`, strict positive definiteness under `S.PosDef`, `L¹` integrability of inhomogeneous quadratics under every `P ∈ meanCovAmbiguitySet m S`, and exact expectation identity `∫ ξ, (ξ ⊕ᵥ 1) ⬝ᵥ N *ᵥ (ξ ⊕ᵥ 1) ∂P = inner ℝ (momentAugMatrix m S) N`.
2. **Quadratic CVaR SDP feasibility and weak duality**: `PaperLib.ChanceConstrained.quadShiftMat`, `PaperLib.ChanceConstrained.IsQuadCVaRSDPFeasible`, and weak duality `PaperLib.ChanceConstrained.rvExpectedShortfall_quad_le_sdp`.
3. **Spectral atomic lifting**: `PaperLib.ChanceConstrained.sumLiftVec`, `PaperLib.ChanceConstrained.exists_finset_atomic_eq_of_posSemidef`, and `PaperLib.ChanceConstrained.exists_discrete_measure_of_atomic_decomp` converting positive semidefinite `(ι ⊕ Unit)` moment matrices into finitely supported probability measures in `meanCovAmbiguitySet m S`.
4. **Worst-case quadratic CVaR strong SDP duality and attainment**: under `S.PosDef`, symmetric `Q`, and `ρ ∈ Set.Ioo 0 1`, exact conic Slater duality and attainment (`PaperLib.ChanceConstrained.exists_worstCase_measure_and_sdp_opt`, `PaperLib.ChanceConstrained.sSup_rvExpectedShortfall_quad_eq_sdp`).

**Main declarations**

- `PaperLib.ChanceConstrained.momentAugMatrix`, `PaperLib.ChanceConstrained.momentAugMatrix_def`, `PaperLib.ChanceConstrained.toMatrix_momentAugMatrix`, `PaperLib.ChanceConstrained.posSemidef_momentAugMatrix`, `PaperLib.ChanceConstrained.posDef_momentAugMatrix`, `PaperLib.ChanceConstrained.integrable_inhomogQuad_of_mem_meanCovAmbiguitySet`, `PaperLib.ChanceConstrained.integral_sumElim_dotProduct_mulVec_of_mem_meanCovAmbiguitySet`.
- `PaperLib.ChanceConstrained.quadShiftMat`, `PaperLib.ChanceConstrained.quadShiftMat_def`, `PaperLib.ChanceConstrained.toMatrix_quadShiftMat`, `PaperLib.ChanceConstrained.IsQuadCVaRSDPFeasible`, `PaperLib.ChanceConstrained.rvExpectedShortfall_quad_le_sdp`.
- `PaperLib.ChanceConstrained.sumLiftVec`, `PaperLib.ChanceConstrained.exists_finset_atomic_eq_of_posSemidef`, `PaperLib.ChanceConstrained.exists_discrete_measure_of_atomic_decomp`.
- `PaperLib.ChanceConstrained.exists_worstCase_measure_and_sdp_opt`, `PaperLib.ChanceConstrained.sSup_rvExpectedShortfall_quad_eq_sdp`.

**Sources**: [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Zymler, Kuhn & Rustem 2013](https://doi.org/10.1007/s10107-011-0494-7), *Distributionally robust joint chance constraints with second-order moment information*; [Bertsimas & Popescu 2005](https://doi.org/10.1137/s1052623401399903), *Optimal Inequalities in Probability Theory: A Convex Optimization Approach*


### Discrete $\varphi$-Divergence Ambiguity Balls and Conjugate Strong Duality

`PaperLib.Optimization.Stochastic.PhiDivergenceDRO.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Stochastic/PhiDivergenceDRO/Basic.lean) · 40 public theorems · 6 definitions · 1,469 lines

Flags: 1 formalization caveat

Reusable foundations for discrete $\varphi$-divergence distributionally robust optimization over finite probability distributions:

1. **Nonnegative-domain extension and Fenchel conjugate**: `Optimization.posExtend` extends $\varphi : \mathbb{R} \to \overline{\mathbb{R}}$ by $+\infty$ on $(-\infty, 0)$, preserving epigraph convexity (`Optimization.convex_epigraph_posExtend`), and `Optimization.posFenchelConjugate` specializes `TauCeti.fenchelConjugate` to the standard multiplication pairing on $\mathbb{R}$, yielding monotonicity, Fenchel–Young bounds, and normalization at $0$ and $1$.
2. **Extended-real perspective conjugate**: `Optimization.posPerspConjugate` defines $(\lambda, w) \mapsto \sup_{s \ge 0,\, \varphi(s) < \infty} (s w - \lambda \varphi(s))$, matching $\lambda \varphi^*(w / \lambda)$ for $\lambda > 0$, capturing the indicator recession behavior at $\lambda = 0$ (`Optimization.posPerspConjugate_zero_of_nonpos`, `Optimization.posPerspConjugate_zero_of_pos`), and preserving joint epigraph convexity under affine $\lambda$ and convex $g$ (`Optimization.convex_epigraph_posPerspConjugate_comp`).
3. **Discrete $\varphi$-divergence and ambiguity balls**: `Optimization.discretePhiDiv` and `Optimization.phiDivAmbiguityBall` over finite probability distributions `ProbabilityTheory.IsProbDist`, establishing nonnegativity, self-vanishing, convexity, closedness, and compactness via `PaperLib.Optimization.SimplexMixture.isCompact_isProbDist`.
4. **Lagrangian weak duality, Slater strong duality, and zero-radius duality**: `Optimization.phiDivDualObj`, unconditional weak duality `Optimization.sum_mul_le_phiDivDualObj`, primal and dual attainment `Optimization.exists_isMinOn_phiDivDualObj_of_pos` for $\delta > 0$ via convex separation on `EuclideanSpace ℝ (Fin 3)`, strong duality `Optimization.iSup_phiDivAmbiguityBall_eq_iInf_phiDivDualObj`, and zero-radius duality `Optimization.iSup_phiDivAmbiguityBall_eq_iInf_phiDivDualObj_of_zero`, complemented by a concrete Pearson $\chi^2$ witness on $\mathrm{Fin}\,2$.

**Main declarations**

- `Optimization.posExtend`, `Optimization.posExtend_def`, `Optimization.posExtend_of_nonneg`, `Optimization.posExtend_of_neg`, `Optimization.convex_epigraph_posExtend`.
- `Optimization.posFenchelConjugate`, `Optimization.posFenchelConjugate_def`, `Optimization.posFenchelConjugate_eq_iSup`, `Optimization.mul_sub_le_posFenchelConjugate`, `Optimization.posFenchelConjugate_le_iff`, `Optimization.monotone_posFenchelConjugate`, `Optimization.coe_le_posFenchelConjugate_of_one`, `Optimization.posFenchelConjugate_zero_of_nonneg`.
- `Optimization.posPerspConjugate`, `Optimization.posPerspConjugate_def`, `Optimization.le_posPerspConjugate`, `Optimization.posPerspConjugate_le_iff`, `Optimization.monotone_posPerspConjugate_right`, `Optimization.posPerspConjugate_ne_bot`, `Optimization.posPerspConjugate_eq_mul_of_pos`, `Optimization.posPerspConjugate_zero_of_nonpos`, `Optimization.posPerspConjugate_zero_of_nonpos_of_ne_top`, `Optimization.posPerspConjugate_zero_of_pos`, `Optimization.convex_epigraph_posPerspConjugate_comp`.
- `Optimization.discretePhiDiv`, `Optimization.discretePhiDiv_def`, `Optimization.discretePhiDiv_apply`, `Optimization.discretePhiDiv_self`, `Optimization.discretePhiDiv_nonneg`, `Optimization.convex_discretePhiDiv_le`, `Optimization.isClosed_discretePhiDiv_le`.
- `Optimization.phiDivAmbiguityBall`, `Optimization.phiDivAmbiguityBall_def`, `Optimization.mem_phiDivAmbiguityBall_iff`, `Optimization.mem_phiDivAmbiguityBall_self`, `Optimization.convex_phiDivAmbiguityBall`, `Optimization.isClosed_phiDivAmbiguityBall`, `Optimization.isCompact_phiDivAmbiguityBall`.
- `Optimization.phiDivDualObj`, `Optimization.phiDivDualObj_def`, `Optimization.phiDivDualObj_apply`, `Optimization.sum_mul_le_phiDivDualObj`, `Optimization.exists_isMinOn_phiDivDualObj_of_pos`, `Optimization.iSup_phiDivAmbiguityBall_eq_iInf_phiDivDualObj`, `Optimization.iSup_phiDivAmbiguityBall_eq_iInf_phiDivDualObj_of_zero`, `Optimization.pearsonChiSq_strong_duality_witness`.

**Literature-linked results**

- *theorem, exact match* — Fenchel–Young and recession properties of perspective conjugates, convexity and nonnegativity of discretePhiDiv, and strong duality equating worst-case expectation over phi-divergence balls to the dual infimum. (40 declarations; Ben-Tal, den Hertog, De Waegenaere et al. 2012; Nemirovski, Juditsky, Lan & Shapiro 2009)

**Sources**: [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*; [Ben-Tal, den Hertog, De Waegenaere et al. 2012](https://doi.org/10.1287/mnsc.1120.1641), *Robust Solutions of Optimization Problems Affected by Uncertain Probabilities*; [Nemirovski, Juditsky, Lan & Shapiro 2009](https://doi.org/10.1137/070704277), *Robust Stochastic Approximation Approach to Stochastic Programming*


### Squared Hellinger RSOCP and Total Variation LP Reformulations

`PaperLib.Optimization.Stochastic.PhiDivergenceDRO.Reformulations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Stochastic/PhiDivergenceDRO/Reformulations.lean) · 34 public theorems · 4 definitions · 1,196 lines

Closed-form conjugate evaluations, tractable finite-dimensional reformulations, and sharp uniform-simplex radius bounds for discrete $\varphi$-divergence distributionally robust optimization, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Squared Hellinger divergence (`Optimization.hellingerPhi`)**:
- Generator properties: nonnegativity, strict positivity away from $1$, epigraph convexity via concavity of $\sqrt{\cdot}$, and lower semicontinuity of its nonnegative-domain extension.
- Closed-form Fenchel conjugate `Optimization.posFenchelConjugate_hellingerPhi` and perspective conjugates `Optimization.posPerspConjugate_hellingerPhi` ($\lambda > 0$) and `Optimization.posPerspConjugate_hellingerPhi_zero` ($\lambda = 0$).
- Rotated second-order cone programming (RSOCP) reformulations `Optimization.phiDivDualObj_hellinger_eq_sInf_rsocp` and `Optimization.iSup_phiDivAmbiguityBall_hellinger_eq_sInf_rsocp` for all $\delta \ge 0$.
- Sharp maximum squared Hellinger radius `2 * (1 - 1 / √T)` around the uniform distribution on a nonempty finite set of cardinality $T$ (`Optimization.discretePhiDiv_hellinger_uniform_le`, `Optimization.exists_isGreatest_discretePhiDiv_hellinger_uniform`).
2. **Total variation divergence (`Optimization.variationPhi`)**:
- Generator properties: nonnegativity, strict positivity away from $1$, epigraph convexity, and lower semicontinuity of its nonnegative-domain extension.
- Closed-form Fenchel conjugate `Optimization.posFenchelConjugate_variationPhi` and perspective conjugate `Optimization.posPerspConjugate_variationPhi` for all $\lambda \ge 0$.
- Linear programming (LP) reformulations `Optimization.phiDivDualObj_variation_eq_sInf_lp` and `Optimization.iSup_phiDivAmbiguityBall_variation_eq_sInf_lp` for all $\delta \ge 0$.

**Main definitions**

- `Optimization.hellingerPhi`: squared Hellinger divergence generator on `[0, ∞)`.
- `Optimization.IsHellingerRSOCPFeasible`: feasibility predicate for the Hellinger RSOCP subproblem.
- `Optimization.variationPhi`: total variation divergence generator on `[0, ∞)`.
- `Optimization.IsVariationLPFeasible`: feasibility predicate for the total variation LP subproblem.

**Main results**

- `Optimization.posFenchelConjugate_hellingerPhi`, `Optimization.posPerspConjugate_hellingerPhi`, `Optimization.posPerspConjugate_hellingerPhi_zero`: closed-form Fenchel and perspective conjugates of `Optimization.hellingerPhi`.
- `Optimization.phiDivDualObj_hellinger_eq_sInf_rsocp`, `Optimization.iSup_phiDivAmbiguityBall_hellinger_eq_sInf_rsocp`: exact RSOCP dual reformulation of squared Hellinger DRO for all $\delta \ge 0$.
- `Optimization.discretePhiDiv_hellinger_uniform_le`, `Optimization.exists_isGreatest_discretePhiDiv_hellinger_uniform`: sharp maximum squared Hellinger divergence bound `2 * (1 - 1 / √|ι|)` from the uniform distribution.
- `Optimization.posFenchelConjugate_variationPhi`, `Optimization.posPerspConjugate_variationPhi`: closed-form Fenchel and perspective conjugates of `Optimization.variationPhi`.
- `Optimization.phiDivDualObj_variation_eq_sInf_lp`, `Optimization.iSup_phiDivAmbiguityBall_variation_eq_sInf_lp`: exact LP dual reformulation of total variation DRO for all $\delta \ge 0$.

**Literature-linked results**

- *theorem, exact match* — Closed-form Fenchel and perspective conjugates of squared Hellinger and total-variation generators, exact RSOCP and LP dual reformulations, and sharp uniform-distribution radius bounds. (34 declarations; Ben-Tal, den Hertog, De Waegenaere et al. 2012)

**Sources**: [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Ben-Tal, den Hertog, De Waegenaere et al. 2012](https://doi.org/10.1287/mnsc.1120.1641), *Robust Solutions of Optimization Problems Affected by Uncertain Probabilities*


### Scenario Programs, Violation Probability, Support Scenarios, and Lagrangian Dual Filtering

`PaperLib.Optimization.Stochastic.ScenarioApproach.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Stochastic/ScenarioApproach/Basic.lean) · 86 public theorems · 16 definitions · 955 lines

Foundational infrastructure for scenario optimization over an arbitrary decision space `X` and uncertainty space `Ξ`:

1. **Scenario feasible sets (`PaperLib.Optimization.scenarioFeasibleSet`)**: finite-sample intersections `X₀ ∩ ⋂ i ∈ s, Xset (ω i)`, index-set antitonicity, single-scenario removal supersets, preservation of convexity, closedness, and compactness (without Hausdorff separation), and exact equivalence with zero-risk sample-based joint chance constraints (`ChanceConstrained.IsSampleJCCFeasible` at `ε = 0` for `1 ≤ n`).
2. **Scenario violation probability (`PaperLib.Optimization.scenarioViolationProb`)**: real-valued violation mass `P.real {ξ | x ∉ Xset ξ}`, probability-measure bounds and complementation `1 - P.real {ξ | x ∈ Xset ξ}`, exact equivalence with measure-theoretic joint chance constraints (`ChanceConstrained.IsMeasureJCCFeasible`), and Tonelli Borel measurability on `σ`-finite spaces (`PaperLib.Optimization.measurable_scenarioViolationProb`).
3. **Support scenarios, sample complexity, and Helly dimension**: strict-improvement support scenarios (`PaperLib.Optimization.IsSupportScenario`, `PaperLib.Optimization.supportScenarioFinset`), optimal-value and unique-minimizer characterizations (`PaperLib.Optimization.isSupportScenario_iff_sInf_lt`, `PaperLib.Optimization.IsUniqueMinOn`, `PaperLib.Optimization.isSupportScenario_iff_ne_of_isUniqueMin`), empirical sample complexity (`PaperLib.Optimization.sampleComplexity`), and almost-sure Helly bounds and Helly dimension (`PaperLib.Optimization.IsHellyBound`, `PaperLib.Optimization.hellyDimension`).
4. **Lagrangian KKT saddle-point dual filter (`PaperLib.Optimization.IsScenarioKKTSaddle`)**: vector inequality scenario sets (`PaperLib.Optimization.ineqScenarioSet`), active dual multiplier scenarios (`PaperLib.Optimization.activeDualScenarios`), reduced dual support-search sets (`PaperLib.Optimization.dualSupportSearch`), global optimality of `xStar` on active dual scenarios, inclusion `supportScenarioFinset ⊆ dualSupportSearch ⊆ activeDualScenarios`, exactness under inactive non-obstruction, and a concrete one-dimensional benchmark on `Set.Icc (0 : ℝ) 10`.

**Main declarations**

- `PaperLib.Optimization.scenarioFeasibleSet`, `PaperLib.Optimization.scenarioViolationProb`, `PaperLib.Optimization.measurable_scenarioViolationProb`.
- `PaperLib.Optimization.IsSupportScenario`, `PaperLib.Optimization.supportScenarioFinset`, `PaperLib.Optimization.IsUniqueMinOn`, `PaperLib.Optimization.isSupportScenario_iff_sInf_lt`, `PaperLib.Optimization.isSupportScenario_iff_ne_of_isUniqueMin`, `PaperLib.Optimization.sampleComplexity`, `PaperLib.Optimization.IsHellyBound`, `PaperLib.Optimization.hellyDimension`.
- `PaperLib.Optimization.ineqScenarioSet`, `PaperLib.Optimization.IsScenarioKKTSaddle`, `PaperLib.Optimization.activeDualScenarios`, `PaperLib.Optimization.dualSupportSearch`, `PaperLib.Optimization.IsScenarioKKTSaddle.le_on_activeDualScenarios`, `PaperLib.Optimization.IsScenarioKKTSaddle.supportScenarioFinset_subset_dualSupportSearch`, `PaperLib.Optimization.IsScenarioKKTSaddle.dualSupportSearch_eq_supportScenarioFinset`.

**Literature-linked results**

- *theorem, close match* — Antitonicity of scenario feasible sets and exact recovery of support scenarios via active Lagrangian multipliers at KKT saddle points. (3 declarations; Campi & Garatti 2018)

**Sources**: [Campi & Garatti 2018](https://doi.org/10.1137/1.9781611975444), *Introduction to the Scenario Approach*; [Calafiore & Campi 2004](https://doi.org/10.1007/s10107-003-0499-y), *Uncertain convex programs: randomized solutions and confidence levels*


### Helly Beta Tail Dominance in Scenario Optimization

`PaperLib.Optimization.Stochastic.ScenarioApproach.CompressionDominance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Stochastic/ScenarioApproach/CompressionDominance.lean) · 2 public theorems · 10 definitions · 1,312 lines

General finite-sample reliability bounds for scenario programs over an arbitrary measurable decision space `X` and probability uncertainty space `(Ξ, P)`:

1. **Campi–Garatti general Beta tail dominance under Helly support bound (`PaperLib.Optimization.campiGaratti_prob_violation_gt_le` and `PaperLib.Optimization.campiGaratti_prob_violation_gt_le_of_minSampleSize`)**: uniform-tie-breaking lifting to `Ξ × [0, 1]` and `X × [0, 1] × ([0, 1]^{2h})` reducing Helly-bounded compression `|(leaveOneOutSupport sol M ω)| ≤ h` to the full-support exact theorem, establishing `(P^N).real {ω | ε < scenarioViolationProb P Xset (sol N ω)} ≤ scenarioBinomialTail N h ε` and the sample-size threshold guarantee `≤ β` for `minScenarioSampleSize h ε β ≤ N`.

**Main declarations**

- `PaperLib.Optimization.campiGaratti_prob_violation_gt_le`, `PaperLib.Optimization.campiGaratti_prob_violation_gt_le_of_minSampleSize`.

**Literature-linked results**

- *theorem, close match* — Campi-Garatti finite-sample binomial/Beta tail dominance bounding the probability that scenario violation exceeds epsilon. (2 declarations; Campi & Garatti 2008)

**Sources**: [Campi & Garatti 2008](https://doi.org/10.1137/07069821x), *The Exact Feasibility of Randomized Solutions of Uncertain Convex Programs*; [Campi & Garatti 2018](https://doi.org/10.1137/1.9781611975444), *Introduction to the Scenario Approach*


### Finite-Sample Compression Union Bounds and Uniform Sharpness in Scenario Optimization

`PaperLib.Optimization.Stochastic.ScenarioApproach.CompressionUnion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Stochastic/ScenarioApproach/CompressionUnion.lean) · 8 public theorems · 2 definitions · 354 lines

General finite-sample compression bounds and sharp lower-bound witnesses for scenario programs over an arbitrary measurable decision space `X` and probability uncertainty space `(Ξ, P)`:

1. **Finite-sample compression union bound (`PaperLib.Optimization.compression_union_prob_violation_gt_le`)**: without permutation invariance or consistency, any measurable event `Ω_le` admitting a compression subset `I` of cardinality at most `j` satisfies `(P^N).real {ω ∈ Ω_le | ε < scenarioViolationProb P Xset (sol N ω)} ≤` `∑ s ∈ Finset.range (j + 1), N.choose s * (1 - ε) ^ (N - s)`.
2. **One-dimensional uniform sharpness witness (`PaperLib.Optimization.uniformMaxSolver_prob_violation_gt_eq`)**: on `X = ℝ`, `Ξ = ℝ` with `P = volume.restrict [0, 1]` and `Xset ξ = Set.Ici ξ`, the sample maximum attains `(1 - ε) ^ N = scenarioBinomialTail N 1 ε` identically on `[0, 1]`.

**Main declarations**

- `PaperLib.Optimization.compression_union_prob_violation_gt_le`.
- `PaperLib.Optimization.uniformUnitIntervalMeasure`, `PaperLib.Optimization.uniformMaxSolver`, `PaperLib.Optimization.uniformMaxSolver_prob_violation_gt_eq`, `PaperLib.Optimization.uniformMaxSolver_prob_violation_gt_eq_pow`.

**Literature-linked results**

- *theorem, close match* — Finite-sample compression union bound for violation probability and exact sharpness equality for the uniform maximum solver. (3 declarations; Campi & Garatti 2018)

**Sources**: [Campi & Garatti 2018](https://doi.org/10.1137/1.9781611975444), *Introduction to the Scenario Approach*; [Mohajerin Esfahani, Sutter & Lygeros 2015](https://doi.org/10.1109/tac.2014.2330702), *Performance Bounds for the Scenario Approach and an Extension to a Class of Non-Convex Programs*


### Convex Scenario Support Bounds, Lexicographic Scenario Solvers, and Measurability

`PaperLib.Optimization.Stochastic.ScenarioApproach.ConvexSupport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Stochastic/ScenarioApproach/ConvexSupport.lean) · 55 public theorems · 17 definitions · 1,474 lines

Convex geometric and measurable-selection infrastructure for scenario optimization over finite-dimensional affine subspaces:

1. **Calafiore--Campi convex support bound via Radon's theorem (`PaperLib.Optimization.card_supportScenarioFinset_le_finrank`, `PaperLib.Optimization.isHellyBound_finrank`, `PaperLib.Optimization.hellyDimension_le_finrank`)**: any `d + 2` candidate points inside a `d`-dimensional affine subspace `A` admit a Radon split into disjoint convex combinations with equal barycenter, bounding strict-improvement support scenarios (`sampleComplexity ≤ d`).
2. **Canonical lexicographic convex scenario solver (`PaperLib.Optimization.lexScenarioSolver`, `PaperLib.Optimization.lexSampleSolver`, `PaperLib.Optimization.lexSupportFinset`, `PaperLib.Optimization.lexCompressionFinset`)**: stagewise minimization of `c` followed by the `d` affine coordinates (`PaperLib.Optimization.affineSubspaceCoord A`) selects a unique feasible point that is permutation-invariant, consistent under satisfied constraints, admits support and greedy compression finsets of cardinality `≤ d`, and is Borel measurable under closed graphs.
3. **Two-dimensional convex support sharpness (`PaperLib.Optimization.sampleComplexity_planarSharpness_eq_finrank`)**: concrete box witness in `Fin 2 → ℝ` attaining `sampleComplexity = 2 = d`.

**Main declarations**

- `PaperLib.Optimization.card_supportScenarioFinset_le_finrank`, `PaperLib.Optimization.sampleComplexity_le_finrank`, `PaperLib.Optimization.isHellyBound_finrank`, `PaperLib.Optimization.hellyDimension_le_finrank`.
- `PaperLib.Optimization.affineSubspaceCoord`, `PaperLib.Optimization.lexTuple`, `PaperLib.Optimization.LexLt`, `PaperLib.Optimization.lexStageSet`, `PaperLib.Optimization.lexSetMinimizer`, `PaperLib.Optimization.lexScenarioSolver`, `PaperLib.Optimization.lexSampleSolver`, `PaperLib.Optimization.lexSampleSolver_perm`, `PaperLib.Optimization.lexScenarioSolver_mem_scenarioFeasibleSet`, `PaperLib.Optimization.lexScenarioSolver_isMinOn`, `PaperLib.Optimization.lexScenarioSolver_eq_of_subset_of_mem`, `PaperLib.Optimization.lexSupportFinset`, `PaperLib.Optimization.lexSampleSupportFinset`, `PaperLib.Optimization.supportScenarioFinset_subset_lexSupportFinset`, `PaperLib.Optimization.card_lexSupportFinset_le_finrank`, `PaperLib.Optimization.lexCompressionFinset`, `PaperLib.Optimization.lexSampleCompressionFinset`, `PaperLib.Optimization.card_lexCompressionFinset_le_finrank`, `PaperLib.Optimization.lexScenarioSolver_lexCompressionFinset`, `PaperLib.Optimization.lexSampleSolver_orderEmbOfFin_lexSampleCompressionFinset`, `PaperLib.Optimization.measurable_lexSampleSolver`.
- `PaperLib.Optimization.planarSharpnessX0`, `PaperLib.Optimization.planarSharpnessXset`, `PaperLib.Optimization.planarSharpnessCost`, `PaperLib.Optimization.planarSharpnessOmega`, `PaperLib.Optimization.supportScenarioFinset_planarSharpness`, `PaperLib.Optimization.sampleComplexity_planarSharpness`, `PaperLib.Optimization.sampleComplexity_planarSharpness_eq_finrank`.

**Literature-linked results**

- *theorem, close match* — Helly upper bound showing support-scenario cardinality and Helly dimension are at most the ambient finite dimension, with planar sharpness witness. (4 declarations; Calafiore & Campi 2004)

**Sources**: [Calafiore & Campi 2004](https://doi.org/10.1007/s10107-003-0499-y), *Uncertain convex programs: randomized solutions and confidence levels*; [Campi & Garatti 2008](https://doi.org/10.1137/07069821x), *The Exact Feasibility of Randomized Solutions of Uncertain Convex Programs*


### Subsamples, Leave-One-Out Support, and Exact Beta Distribution in Scenario Optimization

`PaperLib.Optimization.Stochastic.ScenarioApproach.ExactFeasibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Stochastic/ScenarioApproach/ExactFeasibility.lean) · 16 public theorems · 4 definitions · 734 lines

Finite-sample support definitions and exact distributional reliability guarantees for scenario programs over an arbitrary measurable decision space `X` and probability uncertainty space `(Ξ, P)`:

1. **Subsamples, coordinate deletion, and leave-one-out support (`PaperLib.Optimization.subSample`, `PaperLib.Optimization.removeCoord`, `PaperLib.Optimization.leaveOneOutSupport`)**: order-preserving restriction `ω|_I` onto a finite coordinate subset `I : Finset (Fin M)`, single-coordinate deletion `ω_{-i}`, Borel measurability of the leave-one-out support set `S*_M(ω) = {i : Fin M | sol (M - 1) (removeCoord ω i) ≠ sol M ω}`, and permutation equivariance under symmetric sample solvers.
2. **Campi–Garatti exact Beta distribution under full support (`PaperLib.Optimization.campiGaratti_exact_beta_of_full_support` and `PaperLib.Optimization.campiGaratti_prob_violation_gt_eq_of_full_support`)**: for `1 ≤ h ≤ N` and a symmetric, consistent, almost-surely feasible solver family whose leave-one-out support has exact cardinality `h` almost surely, the violation probability `scenarioViolationProb P Xset (sol N ω)` follows the exact `ProbabilityTheory.betaMeasure h (N - h + 1)` law, yielding `(P^N).real {ω | ε < scenarioViolationProb P Xset (sol N ω)} = scenarioBinomialTail N h ε` for all `ε ∈ [0, 1]`.

**Main declarations**

- `PaperLib.Optimization.subSample`, `PaperLib.Optimization.removeCoord`, `PaperLib.Optimization.leaveOneOutSupport`, `PaperLib.Optimization.leaveOneOutSupport_comp_perm`.
- `PaperLib.Optimization.campiGaratti_exact_beta_of_full_support`, `PaperLib.Optimization.campiGaratti_prob_violation_gt_eq_of_full_support`.

**Literature-linked results**

- *theorem, close match* — Exact Beta distribution and exact tail-probability identity of the violation probability for fully supported permutation-invariant scenario programs. (4 declarations; Campi & Garatti 2008)

**Sources**: [Campi & Garatti 2008](https://doi.org/10.1137/07069821x), *The Exact Feasibility of Randomized Solutions of Uncertain Convex Programs*


### Binomial-Beta Tail Calibration, Sample Complexity Growth, and Posterior Scenario Risk

`PaperLib.Optimization.Stochastic.ScenarioApproach.TailCalibration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Stochastic/ScenarioApproach/TailCalibration.lean) · 63 public theorems · 3 definitions · 857 lines

Flags: 1 formalization caveat

Reusable analytic and probabilistic calibration infrastructure for scenario optimization (`PaperLib.Optimization.scenarioBinomialTail`, `PaperLib.Optimization.minScenarioSampleSize`, and `PaperLib.Optimization.scenarioPosteriorRisk`):

1. **Scenario binomial tail polynomial and Beta upper-tail bridges**: `PaperLib.Optimization.scenarioBinomialTail` evaluates `B(N, h, ε) = ∑ i ∈ Finset.range h, (N.choose i : ℝ) * ε ^ i * (1 - ε) ^ (N - i)`, with exact identities at boundary parameters (`h = 0`, `h = 1`, `ε = 0`, `ε = 1`, and `N < h`), nonnegativity and unit upper bound on `[0, 1]`, continuity on `ℝ`, equivalence with the lower tail of `ProbabilityTheory.binomial`, and exact bridges on `1 ≤ h ≤ N`, `ε ∈ [0, 1]` to `1 - TauCeti.regularizedIncompleteBeta h (N - h + 1) ε`, the upper tail of `ProbabilityTheory.betaMeasure h (N - h + 1)`, the normalized factorial Beta integral, and strict antitonicity on `[0, 1]`.
2. **Diagonal and Pascal recurrences, monotonicity, and asymptotic decay**: exact diagonal recurrence relating `B(N + 1, j + 1, ε)` to `B(N, j, ε)`, exact Pascal step relating `B(N + 1, j, ε)` to `B(N, j, ε)`, antitonicity in `N` (strict on `(0, 1)` for `1 ≤ h` and `h - 1 ≤ N`), monotonicity in `h` (strict on `(0, 1)` for `h₁ < h₂` and `h₁ ≤ N`), and geometric-polynomial decay `B(N, h, ε) → 0` as `N → ∞` for `ε ∈ (0, 1]`.
3. **Minimum scenario sample size and strict complexity growth**: `PaperLib.Optimization.minScenarioSampleSize` defines `N_min(h, ε, β) = sInf {N | B(N, h, ε) ≤ β}`, with nonemptiness of the feasible sample-size set for `ε ∈ (0, 1]` and `0 < β`, exact threshold equivalence `N_min(h, ε, β) ≤ N ↔ B(N, h, ε) ≤ β`, support lower bound `h ≤ N_min(h, ε, β)` for `β ∈ (0, 1)`, antitonicity in `ε` and `β`, and strict growth `N_min(j, ε, β) < N_min(j + 1, ε, β)` (`StrictMono`) for `ε, β ∈ (0, 1)`.
4. **Exact a-posteriori scenario risk calibration**: `PaperLib.Optimization.scenarioPosteriorRisk` inverts `ε ↦ B(N, h, ε)` via `TauCeti.inverseRegularizedIncompleteBeta h (N - h + 1) (1 - β)` for `1 ≤ h ≤ N` (with boundary values `0` at `h = 0` and `1` for `N < h`), establishing membership in `(0, 1)`, unique root characterization on `[0, 1]`, exact order-reversing Galois equivalences against `scenarioBinomialTail`, monotonicity in `h`, antitonicity in `N` and `β`, the closed-form root `1 - β ^ (1 / N)` at `h = 1`, and concrete rational benchmarks.

**Main declarations**

- `PaperLib.Optimization.scenarioBinomialTail`, `PaperLib.Optimization.scenarioBinomialTail_def`, `PaperLib.Optimization.scenarioBinomialTail_eq_binomial_lt`, `PaperLib.Optimization.scenarioBinomialTail_eq_one_sub_regularizedIncompleteBeta`, `PaperLib.Optimization.scenarioBinomialTail_eq_betaMeasure_Ioi`, `PaperLib.Optimization.scenarioBinomialTail_eq_factorial_integral`, `PaperLib.Optimization.strictAntiOn_scenarioBinomialTail`.
- `PaperLib.Optimization.scenarioBinomialTail_succ_succ`, `PaperLib.Optimization.scenarioBinomialTail_succ_left`, `PaperLib.Optimization.scenarioBinomialTail_anti_left`, `PaperLib.Optimization.scenarioBinomialTail_mono_right`, `PaperLib.Optimization.tendsto_scenarioBinomialTail_atTop`.
- `PaperLib.Optimization.minScenarioSampleSize`, `PaperLib.Optimization.minScenarioSampleSize_def`, `PaperLib.Optimization.nonempty_scenarioBinomialTail_le`, `PaperLib.Optimization.scenarioBinomialTail_minScenarioSampleSize_le`, `PaperLib.Optimization.minScenarioSampleSize_le_iff`, `PaperLib.Optimization.le_minScenarioSampleSize`, `PaperLib.Optimization.minScenarioSampleSize_lt_succ`, `PaperLib.Optimization.strictMono_minScenarioSampleSize`.
- `PaperLib.Optimization.scenarioPosteriorRisk`, `PaperLib.Optimization.scenarioPosteriorRisk_def`, `PaperLib.Optimization.scenarioPosteriorRisk_mem_Ioo`, `PaperLib.Optimization.scenarioBinomialTail_scenarioPosteriorRisk`, `PaperLib.Optimization.scenarioPosteriorRisk_le_iff`, `PaperLib.Optimization.lt_scenarioPosteriorRisk_iff`, `PaperLib.Optimization.scenarioPosteriorRisk_mono_right`, `PaperLib.Optimization.scenarioPosteriorRisk_anti_left`, `PaperLib.Optimization.scenarioPosteriorRisk_one_right`.

**Literature-linked results**

- *theorem, close match* — Recurrence and monotonicity laws for the scenario binomial tail and posterior violation risk. (4 declarations; Campi & Garatti 2018)

**Sources**: [Campi & Garatti 2008](https://doi.org/10.1137/07069821x), *The Exact Feasibility of Randomized Solutions of Uncertain Convex Programs*; [Campi & Garatti 2018](https://doi.org/10.1007/s10107-016-1056-9), *Wait-and-judge scenario optimization*


### Binomial Scenario Tails, Hypergeometric Counting, and Boolean Interval Partitions

`PaperLib.Optimization.Stochastic.ScenarioOptimization.BinomialTail` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Stochastic/ScenarioOptimization/BinomialTail.lean) · 25 public theorems · 3 definitions · 1,123 lines

Reusable combinatorial and analytic foundations for convex scenario optimization: lower binomial tails `PaperLib.ChanceConstrained.scenarioBinomialTail`, explicit Chernoff-type sample-complexity upper bounds `PaperLib.ChanceConstrained.scenarioSampleBound`, hypergeometric scenario tails `PaperLib.ChanceConstrained.hypergeomScenarioTail`, exact and order-bounded Boolean-cube interval-partition counting on `Finset (Fin M)`, and the asymptotic convergence of normalized hypergeometric scenario tails to `PaperLib.ChanceConstrained.scenarioBinomialTail`.

**Main definitions**

- `PaperLib.ChanceConstrained.scenarioBinomialTail`
- `PaperLib.ChanceConstrained.scenarioSampleBound`
- `PaperLib.ChanceConstrained.hypergeomScenarioTail`

**Main results**

- `PaperLib.ChanceConstrained.scenarioBinomialTail_succ_left`
- `PaperLib.ChanceConstrained.antitoneOn_scenarioBinomialTail`
- `PaperLib.ChanceConstrained.antitone_scenarioBinomialTail_left`
- `PaperLib.ChanceConstrained.scenarioBinomialTail_lt_of_scenarioSampleBound_le`
- `PaperLib.ChanceConstrained.scenarioBinomialTail_le_of_scenarioSampleBound_le`
- `PaperLib.ChanceConstrained.hypergeomScenarioTail_eq_sum_Icc`
- `PaperLib.ChanceConstrained.card_powersetCard_compl_topSet_eq`
- `PaperLib.ChanceConstrained.card_powersetCard_compl_topSet_ge_le`
- `PaperLib.ChanceConstrained.tendsto_hypergeomScenarioTail_div_choose`

**Literature-linked results**

- *theorem, close match* — Explicit sample-complexity guarantee ensuring binomial tail below beta, Boolean interval-partition counting bound, and hypergeometric-to-binomial convergence. (4 declarations; Campi & Garatti 2011)

**Sources**: [Campi & Garatti 2011](https://doi.org/10.1007/s10957-010-9754-6), *A Sampling-and-Discarding Approach to Chance-Constrained Optimization: Feasibility and Optimality*; [Campi & Garatti 2008](https://doi.org/10.1137/07069821x), *The Exact Feasibility of Randomized Solutions of Uncertain Convex Programs*


### The Campi--Garatti Feasibility Theorem, Epigraph Programs, and Nested Chance Constraints

`PaperLib.Optimization.Stochastic.ScenarioOptimization.CampiGaratti` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Stochastic/ScenarioOptimization/CampiGaratti.lean) · 17 public theorems · 4 definitions · 1,467 lines

Measure-theoretic measurable selection and distribution-free finite-sample feasibility guarantees for convex scenario optimization in namespace `PaperLib.ChanceConstrained`:

- **Carathéodory joint measurability and violation probability measurability** (`PaperLib.ChanceConstrained.measurable_violationProb`, `PaperLib.ChanceConstrained.measurable_satisfiedProb`): in any finite-dimensional real normed Borel space `E`, if `z ↦ g z ξ` is continuous for each `ξ` and `ξ ↦ g z ξ` is measurable for each `z`, then `z ↦ P.real {ξ | 0 < g z ξ}` and `z ↦ P.real {ξ | g z ξ ≤ 0}` are Borel-measurable.
- **Measurable selection without boundedness** (`PaperLib.ChanceConstrained.measurable_scenarioOptimizer`): via countable dense approximation on compact subsets and radial convexity across sphere boundaries, the unique scenario optimizer `zstar : (Fin N → Ξ) → E` is measurable without requiring compactness or boundedness of `Z`.
- **Campi--Garatti distribution-free tail bound and sample complexity** (`PaperLib.ChanceConstrained.measureReal_violation_gt_le_scenarioBinomialTail`, `PaperLib.ChanceConstrained.measureReal_satisfied_ge_of_scenarioBinomialTail_le`, `PaperLib.ChanceConstrained.measureReal_satisfied_ge_of_scenarioSampleBound_le`): combining finite-pool hypergeometric counting with permutation invariance, Chebyshev concentration, and the binomial limit yields the universal bound `PaperLib.ChanceConstrained.scenarioBinomialTail`.
- **Epigraph scenario guarantees** (`PaperLib.ChanceConstrained.measurable_epigraphOptimizer`, `PaperLib.ChanceConstrained.measureReal_epigraph_violation_gt_le_scenarioBinomialTail`, `PaperLib.ChanceConstrained.measureReal_epigraph_satisfied_ge_of_scenarioBinomialTail_le`, `measureReal_epigraph_marginal_satisfied_ge_of_scenarioBinomialTail_le`, `PaperLib.ChanceConstrained.measureReal_epigraph_satisfied_ge_of_scenarioSampleBound_le`): lifting sample-dependent convex objectives `Jtilde : E → Ξ → ℝ` to `E × ℝ` yields `(d + 1)`-dimensional joint cost-and-feasibility guarantees (including `d = 0`).
- **Nested Markov-kernel scenario guarantees** (`PaperLib.ChanceConstrained.measureReal_nested_satisfied_ge_of_scenarioBinomialTail_le`, `PaperLib.ChanceConstrained.measureReal_forall_nested_satisfied_ge_of_scenarioBinomialTail_le`, `PaperLib.ChanceConstrained.measureReal_epigraph_nested_satisfied_ge_of_scenarioBinomialTail_le`): combining scenario feasibility bounds on `P_θ ⊗ₘ κ` with Markov-kernel risk splitting yields finite-sample guarantees for nested epistemic--aleatoric chance constraints.

**Main results**

- `PaperLib.ChanceConstrained.measurable_violationProb`, `PaperLib.ChanceConstrained.measurable_satisfiedProb`, `PaperLib.ChanceConstrained.measurable_scenarioOptimizer`, `PaperLib.ChanceConstrained.existsUnique_isMinOn_tuple_of_succ_le`, `PaperLib.ChanceConstrained.measureReal_violation_gt_le_scenarioBinomialTail`, `PaperLib.ChanceConstrained.measureReal_satisfied_ge_of_scenarioBinomialTail_le`, `PaperLib.ChanceConstrained.measureReal_satisfied_ge_of_scenarioSampleBound_le`, `PaperLib.ChanceConstrained.measurable_epigraphOptimizer`, `PaperLib.ChanceConstrained.measureReal_epigraph_violation_gt_le_scenarioBinomialTail`, `PaperLib.ChanceConstrained.measureReal_nested_satisfied_ge_of_scenarioBinomialTail_le`, `PaperLib.ChanceConstrained.measureReal_epigraph_nested_satisfied_ge_of_scenarioBinomialTail_le`.

**Literature-linked results**

- *theorem, close match* — Measurable selection and Campi-Garatti finite-sample feasibility bounds for standard, epigraph, and nested chance-constrained convex scenario programs. (7 declarations; Campi & Garatti 2008)

**Sources**: [Campi & Garatti 2008](https://doi.org/10.1137/07069821x), *The Exact Feasibility of Randomized Solutions of Uncertain Convex Programs*; [Campi & Garatti 2011](https://doi.org/10.1007/s10957-010-9754-6), *A Sampling-and-Discarding Approach to Chance-Constrained Optimization: Feasibility and Optimality*


### Helly Support Sets and Finite-Sample Convex Scenario Counting

`PaperLib.Optimization.Stochastic.ScenarioOptimization.HellySupport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Stochastic/ScenarioOptimization/HellySupport.lean) · 6 public theorems · 6 definitions · 1,268 lines

Convex-geometric foundations bridging arbitrary finite-dimensional convex scenario programs to Boolean interval partitions and hypergeometric scenario tails in namespace `PaperLib.ChanceConstrained`:

- **Finite-curve avoidance on product cubes (`PaperLib.ChanceConstrained.exists_forall_ne_coordGraph`)**: for any infinite parameter set `I`, dimension `M : ℕ`, and finite family `G` of coordinate graphs in `I ^ M`, there exists `ε : Fin M → I` simultaneously avoiding every coordinate graph.
- **Helly support sets and uniqueness transfer (`PaperLib.ChanceConstrained.exists_finset_card_le_finrank_isMinOn`, `PaperLib.ChanceConstrained.eq_of_isMinOn_of_subset`)**: any minimizer `zstar` of a convex objective `J₀` over `Z ∩ ⋂ j ∈ W, K j` in a finite-dimensional real vector space `E` remains a minimizer over a subfamily `I₀ ⊆ W` of cardinality `#I₀ ≤ Module.finrank ℝ E`, and uniqueness on `I₀` transfers to `W`.
- **Multisample propagation from `(d + 1)`-tuples (`PaperLib.ChanceConstrained.existsUnique_isMinOn_of_forall_tuple`, `PaperLib.ChanceConstrained.exists_finset_card_le_finrank_of_forall_tuple`)**: if every `N₀`-tuple (`Module.finrank ℝ E + 1 ≤ N₀`) from a family of convex constraints admits a unique minimizer of `J₀`, then every nonempty finite subfamily admits a unique minimizer together with a support subset of cardinality at most `Module.finrank ℝ E`.
- **Finite-sample hypergeometric scenario violation bound (`PaperLib.ChanceConstrained.ncard_violation_ge_le_hypergeomScenarioTail`)**: via polytope restriction, lower-semicontinuous simplex convex roof construction, strict quadratic regularization, closed constraint thickening, finite-curve avoidance, and intersection closure of minimal active support sets, at most `PaperLib.ChanceConstrained.hypergeomScenarioTail M N d k` subsets of size `N` incur `k` or more empirical constraint violations on an `M`-scenario pool.

**Main results**

- `PaperLib.ChanceConstrained.exists_forall_ne_coordGraph`
- `PaperLib.ChanceConstrained.exists_finset_card_le_finrank_isMinOn`
- `PaperLib.ChanceConstrained.eq_of_isMinOn_of_subset`
- `PaperLib.ChanceConstrained.exists_finset_card_le_finrank_of_forall_tuple`
- `PaperLib.ChanceConstrained.existsUnique_isMinOn_of_forall_tuple`
- `PaperLib.ChanceConstrained.ncard_violation_ge_le_hypergeomScenarioTail`

**Literature-linked results**

- *theorem, close match* — Existence of minimal support subsets of cardinality at most finrank and finite-population hypergeometric counting bound for violated scenarios. (5 declarations; Calafiore & Campi 2004)

**Sources**: [Calafiore & Campi 2004](https://doi.org/10.1007/s10107-003-0499-y), *Uncertain convex programs: randomized solutions and confidence levels*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*


### Nested Markov-Kernel Chance Constraints, Risk Splitting, and Scenario Sharpness Witnesses

`PaperLib.Optimization.Stochastic.ScenarioOptimization.NestedChance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Stochastic/ScenarioOptimization/NestedChance.lean) · 28 public theorems · 4 definitions · 788 lines

Measure-theoretic Markov-kernel reductions from joint epistemic--aleatoric chance constraints on `P_θ ⊗ₘ κ` to nested chance constraints on `P_θ` and `κ`, simultaneous risk-splitting trade-offs lifted to outer scenario multisample spaces, and canonical sharpness and counterexample witnesses for convex scenario optimization:

- exactness of `PaperLib.ChanceConstrained.scenarioBinomialTail` in dimension `d = 1` under the uniform probability law `PaperLib.ChanceConstrained.unitIntervalProb` on `[0, 1]` and sample maximum `PaperLib.ChanceConstrained.maxSample`;
- failure of the `d = 1` bound at `N = 1` without `(d + 1)`-sample feasibility on the fair Bernoulli space `PaperLib.ChanceConstrained.fairBoolProb`;
- failure of the `d`-dimensional scenario bound under sample-average strictly convex objectives (while the `(d + 1)`-dimensional epigraph bound holds) using `PaperLib.ChanceConstrained.boolSign`;
- strict conservatism of the Markov-kernel joint-to-nested chance constraint reduction.

**Main definitions**

- `PaperLib.ChanceConstrained.unitIntervalProb`
- `PaperLib.ChanceConstrained.maxSample`
- `PaperLib.ChanceConstrained.boolSign`
- `PaperLib.ChanceConstrained.fairBoolProb`

**Main results**

- `PaperLib.ChanceConstrained.measurableSet_nested_chance`
- `PaperLib.ChanceConstrained.measureReal_nested_of_compProd_ge`
- `PaperLib.ChanceConstrained.forall_measureReal_nested_of_compProd_ge`
- `PaperLib.ChanceConstrained.measureReal_forall_nested_of_compProd_ge`
- `PaperLib.ChanceConstrained.measureReal_violation_gt_eq_scenarioBinomialTail_dim_one`
- `PaperLib.ChanceConstrained.counterexample_without_succ_dim_feasibility`
- `PaperLib.ChanceConstrained.counterexample_sample_average_objective`
- `PaperLib.ChanceConstrained.strict_conservatism_markov_nested`

**Literature-linked results**

- *theorem, close match* — Markov-kernel reductions from joint product chance constraints to nested chance constraints and strict-conservatism / hypothesis-sharpness counterexamples. (5 declarations; Campi & Garatti 2018)

**Sources**: [Campi & Garatti 2018](https://doi.org/10.1137/1.9781611975444), *Introduction to the Scenario Approach*


### Scenario-Based Empirical Shortfall Optimization: Definitions, Regularity, and Sharpness

`PaperLib.Optimization.Stochastic.ScenarioShortfall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Stochastic/ScenarioShortfall.lean) · 34 public theorems · 7 definitions · 794 lines

Flags: 2 formalization caveats

Reusable theory for scenario-based empirical Conditional Value-at-Risk (Expected Shortfall) optimization on a decision domain `Xset ⊆ X` and a probability uncertainty space `(Ξ, P)`, under standard Lean axioms:

1. **Empirical top-`m` sum, empirical CVaR, unique minimizers, and shortfall**: `ChanceConstrained.empiricalTopSum`, `ChanceConstrained.empiricalCVaR`, `ChanceConstrained.IsEmpiricalCVaRUniqueMinimizer`, `ChanceConstrained.empiricalCVaRSolution`, `ChanceConstrained.shortfallThreshold`, `ChanceConstrained.shortfallProb`, and `ChanceConstrained.HasNoSimultaneousSampleTie`.
2. **Variational representation, symmetry, convexity, continuity, and Borel measurability**: representation of `empiricalCVaR` as a finite supremum over `m`-subsets (`ChanceConstrained.empiricalCVaR_eq_sup'_powersetCard`), permutation invariance of `empiricalCVaR`, `empiricalCVaRSolution`, and `shortfallThreshold`, convexity and continuity preservation (`ChanceConstrained.empiricalCVaR_convexOn`, `ChanceConstrained.empiricalCVaR_continuousOn`), and Borel measurability of the unique empirical CVaR minimizer (`ChanceConstrained.measurable_empiricalCVaRSolution`) via epigraph reduction to `ChanceConstrained.measurable_scenarioSolution_of_convex`.
3. **Zero-dimensional base case and hypothesis-sharpness counterexamples**: `ChanceConstrained.shortfallProb_hasLaw_beta_of_subsingleton` (`X` a subsingleton, `d = 0`), together with `ChanceConstrained.not_shortfallProb_hasLaw_beta_of_dirac` (Dirac point mass) and `ChanceConstrained.not_shortfallProb_hasLaw_beta_of_const` (constant objective).

**Main declarations**

- `ChanceConstrained.empiricalTopSum`, `ChanceConstrained.empiricalCVaR`, `ChanceConstrained.IsEmpiricalCVaRUniqueMinimizer`, `ChanceConstrained.empiricalCVaRSolution`, `ChanceConstrained.shortfallThreshold`, `ChanceConstrained.shortfallProb`, `ChanceConstrained.HasNoSimultaneousSampleTie`.
- `ChanceConstrained.empiricalCVaR_eq_sup'_powersetCard`, `ChanceConstrained.empiricalCVaR_comp_perm`, `ChanceConstrained.empiricalCVaRSolution_comp_perm`, `ChanceConstrained.shortfallThreshold_comp_perm`, `ChanceConstrained.empiricalCVaR_convexOn`, `ChanceConstrained.empiricalCVaR_continuousOn`, `ChanceConstrained.measurable_empiricalCVaR`, `ChanceConstrained.measurable_empiricalCVaRSolution`.
- `ChanceConstrained.shortfallProb_hasLaw_beta_of_subsingleton`, `ChanceConstrained.not_shortfallProb_hasLaw_beta_of_dirac`, `ChanceConstrained.not_shortfallProb_hasLaw_beta_of_const`.

**Literature-linked results**

- *theorem, close match* — m-subset supremum representation, permutation symmetry, convexity, continuity, and Borel measurability of empirical CVaR programs, zero-dimensional base case, and tie-assumption sharpness. (34 declarations; Ramponi & Campi 2017; Campi & Garatti 2008; Andersson, Mausser, Rosen & Uryasev 2001)

**Sources**: [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Birge & Louveaux 2011](https://doi.org/10.1007/978-1-4614-0237-4), *Introduction to Stochastic Programming*; [Ramponi & Campi 2017](https://doi.org/10.1016/j.ejor.2017.11.022), *Expected shortfall: Heuristics and certificates*; [Campi & Garatti 2008](https://doi.org/10.1137/07069821x), *The Exact Feasibility of Randomized Solutions of Uncertain Convex Programs*; [Andersson, Mausser, Rosen & Uryasev 2001](https://doi.org/10.1007/pl00011399), *Credit risk optimization with Conditional Value-at-Risk criterion*


### Exact Beta Distribution Law for Empirical Shortfall Scenario Optimization

`PaperLib.Optimization.Stochastic.ScenarioShortfallLaw` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Stochastic/ScenarioShortfallLaw.lean) · 4 public theorems · 1 definitions · 1,395 lines

Complete proof, under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), of the Ramponi–Campi (2018, *European Journal of Operational Research* 267(3), 1003–1013, Theorem 3.1) exact Beta distribution theorem for scenario-based empirical Conditional Value-at-Risk (Expected Shortfall) optimization:

1. **Local equality and two-way subset consistency**: if a subset `I` of samples contains all entries strictly dominating the remaining samples at `xStar` (with at least `m` dominating samples), continuity and convexity imply that `empiricalCVaR m` agrees locally on `I` and the full sample, so unique minimizers on `I` and on the full sample coincide.
2. **Almost-sure strict separation at rank `h = m + d`**: combining `HasNoSimultaneousSampleTie` on `(d + 2)`-tuples with subset consistency and Fubini–Tonelli against atomlessness of `P.map (f x)` shows that for every `M > m + d`, `P^M`-almost surely the `(m + d + 1)`-th largest sampled objective value at the empirical CVaR minimizer is strictly smaller than the `(m + d)`-th largest value.
3. **Exchangeability, moment identity, and Hausdorff determinacy**: the top-`(m + d)` index set is permutation-equivariant and has cardinality `m + d` almost surely, yielding `∫ (1 - shortfallProb)^k dP^N = N.choose (m + d) / (N + k).choose (m + d)` for all `k : ℕ`, which uniquely determines the law `betaMeasure (m + d) (N + 1 - m - d)`.
4. **Main theorem and tail certificates**: `PaperLib.ChanceConstrained.ramponi_campi_shortfallProb_hasLaw_beta` together with the cumulative Beta CDF, Euler Gamma integral, and binomial upper-tail sum corollaries.

**Main declarations**

- `PaperLib.ChanceConstrained.ramponi_campi_shortfallProb_hasLaw_beta`,
- `PaperLib.ChanceConstrained.ramponi_campi_prob_shortfallProb_le_eq_cdf`,
- `PaperLib.ChanceConstrained.ramponi_campi_prob_shortfallProb_le_eq_integral`,
- `PaperLib.ChanceConstrained.ramponi_campi_prob_shortfallProb_le_eq_binomial_tail`.

**Literature-linked results**

- *theorem, exact match* — Ramponi–Campi exact Beta(m + d, N - m - d + 1) law for out-of-sample shortfall probability of empirical CVaR scenario minimizers, together with CDF, Euler Beta integral, and binomial tail identities. (4 declarations; Ramponi & Campi 2017; Campi & Garatti 2008)

**Sources**: [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Ramponi & Campi 2017](https://doi.org/10.1016/j.ejor.2017.11.022), *Expected shortfall: Heuristics and certificates*; [Campi & Garatti 2008](https://doi.org/10.1137/07069821x), *The Exact Feasibility of Randomized Solutions of Uncertain Convex Programs*


### Foundations of Scenario Theory

`PaperLib.Optimization.Stochastic.ScenarioTheory.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Stochastic/ScenarioTheory/Basic.lean) · 64 public theorems · 13 definitions · 1,038 lines

Domain-agnostic infrastructure for scenario optimization, compression-based generalization, and non-convex set-valued violation guarantees in `PaperLib.ScenarioTheory`:

1. **Violation probabilities**: `PaperLib.ScenarioTheory.pointViolation` and `PaperLib.ScenarioTheory.setViolation` with domain guards for totalized `sSup` and `Measure.real`, monotonicity, unseen-sample bounds, and automatic measurability of `{δ | S ⊆ C δ}` on second-countable spaces.
2. **A posteriori violation curve**: `PaperLib.ScenarioTheory.epsAposteriori` solving `∑ i ∈ Finset.range K, (K.choose i : ℝ) * (1 - ε) ^ (K - i) = β` uniquely in `(0, 1)`.
3. **Sample algorithms & compression**: `PaperLib.ScenarioTheory.subSample`, `PaperLib.ScenarioTheory.IsConsistentAlg`, `PaperLib.ScenarioTheory.IsCompressionIndexSet`, `PaperLib.ScenarioTheory.IsSupportIndex`, `PaperLib.ScenarioTheory.supportIndexSet`, `PaperLib.ScenarioTheory.IsNonDegenerateAlg`.
4. **Compression-learning probability bound**: Fubini/Tonelli union bound over `Measure.pi` via `MeasurableEquiv.piEquivPiSubtypeProd`, with a posteriori and fixed-cardinal specializations.
5. **Nontrivial witnesses**: 1D interval threshold witness on `volume.restrict (Set.Icc (0 : ℝ) 1)` (`K = 2`) and `Fin 3` cyclic 3-constraint sharpness witness (`K = 2`) refuting the convex Campi–Garatti bound `(1 - ε)^2`.

**Main definitions**

- `PaperLib.ScenarioTheory.pointViolation`, `PaperLib.ScenarioTheory.setViolation`, `PaperLib.ScenarioTheory.epsAposteriori`, `PaperLib.ScenarioTheory.subSample`, `PaperLib.ScenarioTheory.IsConsistentAlg`, `PaperLib.ScenarioTheory.IsCompressionIndexSet`, `PaperLib.ScenarioTheory.IsSupportIndex`, `PaperLib.ScenarioTheory.supportIndexSet`, `PaperLib.ScenarioTheory.IsNonDegenerateAlg`.

**Main results**

- `PaperLib.ScenarioTheory.measurableSet_subset_of_continuous_measurable`, `PaperLib.ScenarioTheory.sum_choose_mul_one_sub_epsAposteriori_eq`, `PaperLib.ScenarioTheory.eq_epsAposteriori_of_sum_choose_eq`.
- `PaperLib.ScenarioTheory.measureReal_setViolation_gt_le`, `PaperLib.ScenarioTheory.measureReal_setViolation_gt_epsAposteriori_le`, `PaperLib.ScenarioTheory.measureReal_setViolation_gt_const_le_of_card_le`, `PaperLib.ScenarioTheory.measureReal_setViolation_gt_epsAposteriori_le_of_alg`.
- `PaperLib.ScenarioTheory.unitIntervalMeasure`, `PaperLib.ScenarioTheory.intervalThresholdAlg`, `PaperLib.ScenarioTheory.cyclicFinThreeConstraint`, `PaperLib.ScenarioTheory.cyclicFinThreeAlg`, `PaperLib.ScenarioTheory.campiGarattiConvexBound_cyclicFinThree_lt`.

**Literature-linked results**

- *theorem, close match* — Basic violation monotonicity and demonstration that the convex Campi-Garatti bound fails for non-convex cyclic constraint systems. (5 declarations; Campi & Garatti 2018)

**Sources**: [Campi & Garatti 2018](https://doi.org/10.1007/s10107-016-1056-9), *Wait-and-judge scenario optimization*; [Campi & Garatti 2018](https://doi.org/10.1137/1.9781611975444), *Introduction to the Scenario Approach*


### Beta Density Moments and Bernstein–Hausdorff Tail Identification

`PaperLib.Optimization.Stochastic.ScenarioTheory.BetaTail` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Stochastic/ScenarioTheory/BetaTail.lean) · 6 public theorems · 2 definitions · 585 lines

Bernstein–Hausdorff moment tail identification showing that a `[0, 1]`-valued random variable matching the `Beta(d, K - d + 1)` survival moments `(K.choose d) / ((K + m).choose d)` for all `m : ℕ` has exact tail probability `∑ i ∈ Finset.range d, C(K, i) * ε ^ i * (1 - ε) ^ (K - i)`.

**Main definitions**

- `PaperLib.ScenarioTheory.betaDensity`: Beta density on `[0, 1]`.

**Main results**

- `PaperLib.ScenarioTheory.betaDensity_integral_pow`, `PaperLib.ScenarioTheory.betaDensity_integral_zero_to`: Beta density moments and exact CDF binomial identity.
- `PaperLib.ScenarioTheory.measureReal_lt_eq_sum_choose_of_forall_integral_one_sub_pow`, `PaperLib.ScenarioTheory.measureReal_lt_eq_sum_choose_of_isLocalRule`: Bernstein–Hausdorff moment tail identification and scenario-theoretic exact binomial tail formula.

**Literature-linked results**

- *theorem, close match* — Beta density moment and CDF identities and Bernstein-Hausdorff moment identification yielding the exact binomial tail probability. (4 declarations; Campi & Garatti 2008)

**Sources**: [Campi & Garatti 2008](https://doi.org/10.1137/07069821x), *The Exact Feasibility of Randomized Solutions of Uncertain Convex Programs*


### Ghost-Sample Exchangeability Moment Bounds for Scenario Selection

`PaperLib.Optimization.Stochastic.ScenarioTheory.Exchangeability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Stochastic/ScenarioTheory/Exchangeability.lean) · 18 public theorems · 7 definitions · 523 lines

Selection-rule locality (`restrictSample`, `IsFeasibleRule`, `IsPermutationInvariant`, `IsLocalRule`, `IsCompressionSet`, `supportSamples`) and the Campi–Garatti / Paccagnan–Campi ghost-sample exchangeability moment formulas on product probability spaces `Measure.pi`.

**Main definitions**

- `PaperLib.ScenarioTheory.restrictSample`, `PaperLib.ScenarioTheory.IsFeasibleRule`, `PaperLib.ScenarioTheory.IsPermutationInvariant`, `PaperLib.ScenarioTheory.IsLocalRule`, `PaperLib.ScenarioTheory.IsCompressionSet`, `PaperLib.ScenarioTheory.supportSamples`.

**Main results**

- `PaperLib.ScenarioTheory.isLocalRule_embedding`, `PaperLib.ScenarioTheory.isCompressionSet_of_subset`, `PaperLib.ScenarioTheory.supportSamples_subset_of_isCompressionSet`: selection-rule locality API.
- `PaperLib.ScenarioTheory.integral_one_sub_pow_eq_of_isLocalRule`, `PaperLib.ScenarioTheory.integral_one_sub_pow_eq_of_supportSamples`, `PaperLib.ScenarioTheory.le_integral_one_sub_pow_of_isLocalRule`: exchangeability moment formulas.

**Literature-linked results**

- *theorem, close match* — Ghost-sample exchangeability survival-moment equalities and inequalities on product probability spaces. (4 declarations; Campi & Garatti 2008)

**Sources**: [Campi & Garatti 2008](https://doi.org/10.1137/07069821x), *The Exact Feasibility of Randomized Solutions of Uncertain Convex Programs*; [Campi & Garatti 2018](https://doi.org/10.1137/1.9781611975444), *Introduction to the Scenario Approach*


### Scenario Support Cardinality for Polyhedral Variational Inequalities

`PaperLib.Optimization.Stochastic.ScenarioTheory.VariationalInequality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Stochastic/ScenarioTheory/VariationalInequality.lean) · 10 public theorems · 0 definitions · 469 lines

Conic Carathéodory representations, polyhedral Farkas–KKT support-cardinality bounds for Stampacchia variational inequalities (including submodule and aggregative support-rank reductions), and concrete 3-constraint witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Main results**

- `PaperLib.ScenarioTheory.exists_linearIndependent_sum_eq_of_mem_span`, `PaperLib.ScenarioTheory.exists_linearIndependent_sum_eq_of_mem_span_submodule`, `PaperLib.ScenarioTheory.exists_linearIndependent_sum_eq_of_mem_span_adjoint`: conic Carathéodory theorem.
- `PaperLib.ScenarioTheory.mem_hull_active_normals_of_isVariationalInequalitySol`, `PaperLib.ScenarioTheory.exists_card_le_finrank_submodule_isVariationalInequalitySol`, `PaperLib.ScenarioTheory.exists_card_le_finrank_isVariationalInequalitySol`, `PaperLib.ScenarioTheory.exists_card_le_finrank_adjoint_isVariationalInequalitySol`, `PaperLib.ScenarioTheory.exists_card_le_finrank_aggregative_isVariationalInequalitySol`: polyhedral Farkas–KKT support-cardinality bounds for variational inequalities.
- `PaperLib.ScenarioTheory.exists_three_constraint_vi_support_reduction_fin2`, `PaperLib.ScenarioTheory.exists_three_constraint_aggregative_vi_reduction_fin2`: 2D polyhedral and aggregative support-reduction witnesses.

**Literature-linked results**

- *theorem, close match* — Conic Caratheodory linear independence and Farkas-KKT support-cardinality bounds (including submodule and aggregative rank reductions) for polyhedral Stampacchia variational inequalities. (5 declarations; Facchinei & Pang 2004)

**Sources**: [Facchinei & Pang 2004](https://doi.org/10.1007/b97544), *Finite-Dimensional Variational Inequalities and Complementarity Problems*; [Campi & Garatti 2018](https://doi.org/10.1137/1.9781611975444), *Introduction to the Scenario Approach*


### Two-Stage Stochastic Recourse Objectives and Value Functionals

`PaperLib.Optimization.Stochastic.StochasticRecourse.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Stochastic/StochasticRecourse/Basic.lean) · 85 public theorems · 14 definitions · 778 lines

Flags: 1 formalization caveat

Reusable optimization infrastructure over `ℝ` for two-stage stochastic recourse models in both measure-theoretic (`MeasureTheory.Measure`) and finite-scenario (`[Fintype S]`) formulations:

1. **Attainment and negation-duality bridges on `ℝ`**: infimal image attainment `sInf_image_eq_of_isMinOn` (paired with `Optimization.sSup_image_eq_of_isMaxOn` from `PaperLib.Optimization.Minimax.DanskinEnvelope`), boundedness from attained extrema, and unconditional negation duality `sInf ((fun x ↦ -g x) '' X) = -sSup (g '' X)`.
2. **Scenario probability simplex**: `IsScenarioSimplex` for finite scenario weight vectors `p : S → ℝ` (`0 ≤ p s` and `∑ s, p s = 1`), basic bounds, existence of a positive-weight scenario, and the canonical uniform distribution `uniformScenarioWeights` on nonempty finite scenario types.
3. **Measure-theoretic and finite-scenario expected objectives and mean scenarios**: `expectedObjective`, `expectedScenarioPoint`, `weightedObjective`, and `weightedScenarioPoint`, with linearity, monotonicity, constant-evaluation, and convex-domain preservation APIs.
4. **Recourse Problem (`RP`) and Wait-and-See (`WS`) value functionals**: `recourseSupVal`, `recourseInfVal`, `waitAndSeeSupVal`, `waitAndSeeInfVal`, and their finite-scenario counterparts `weightedRecourseSupVal`, `weightedRecourseInfVal`, `weightedWaitAndSeeSupVal`, `weightedWaitAndSeeInfVal`, together with attained-optimizer evaluation lemmas and exact cost-payoff negation duality `f = -v`.

**Main definitions**

- `PaperLib.Optimization.IsScenarioSimplex`, `PaperLib.Optimization.uniformScenarioWeights`.
- `PaperLib.Optimization.expectedObjective`, `PaperLib.Optimization.expectedScenarioPoint`, `PaperLib.Optimization.weightedObjective`, `PaperLib.Optimization.weightedScenarioPoint`.
- `PaperLib.Optimization.recourseSupVal`, `PaperLib.Optimization.recourseInfVal`, `PaperLib.Optimization.waitAndSeeSupVal`, `PaperLib.Optimization.waitAndSeeInfVal`, `PaperLib.Optimization.weightedRecourseSupVal`, `PaperLib.Optimization.weightedRecourseInfVal`, `PaperLib.Optimization.weightedWaitAndSeeSupVal`, `PaperLib.Optimization.weightedWaitAndSeeInfVal`.

**Main results**

- **Attainment & negation bridges**: `sInf_image_eq_of_isMinOn`, `bddAbove_image_of_isMaxOn`, `bddBelow_image_of_isMinOn`, `sInf_image_neg`, `sSup_image_neg`.
- **Scenario simplex**: `IsScenarioSimplex.nonneg`, `IsScenarioSimplex.sum_eq_one`, `IsScenarioSimplex.le_one`, `IsScenarioSimplex.exists_pos`, `uniformScenarioWeights_pos`, `isScenarioSimplex_uniformScenarioWeights`.
- **Expected & weighted objectives and mean scenarios**: `expectedObjective_neg`, `expectedObjective_const`, `expectedObjective_smul`, `expectedObjective_add`, `expectedObjective_sub`, `expectedObjective_mono_ae`, `expectedObjective_mono`, `expectedScenarioPoint_const`, `expectedScenarioPoint_mem_of_convex`, `weightedObjective_neg`, `weightedObjective_const`, `weightedObjective_const_of_isScenarioSimplex`, `weightedObjective_smul`, `weightedObjective_add`, `weightedObjective_sub`, `weightedObjective_mono_of_pos`, `weightedObjective_mono`, `weightedScenarioPoint_const`, `weightedScenarioPoint_const_of_isScenarioSimplex`, `weightedScenarioPoint_mem_of_convex`.
- **Recourse and Wait-and-See value functionals**: `le_recourseSupVal`, `recourseInfVal_le`, `recourseSupVal_eq_of_isMaxOn`, `recourseInfVal_eq_of_isMinOn`, `waitAndSeeSupVal_eq_integral_of_ae_isMaxOn`, `waitAndSeeInfVal_eq_integral_of_ae_isMinOn`, `recourseInfVal_neg`, `recourseSupVal_neg`, `waitAndSeeInfVal_neg`, `waitAndSeeSupVal_neg`, `le_weightedRecourseSupVal`, `weightedRecourseInfVal_le`, `weightedRecourseSupVal_eq_of_isMaxOn`, `weightedRecourseInfVal_eq_of_isMinOn`, `weightedWaitAndSeeSupVal_eq_sum_of_isMaxOn`, `weightedWaitAndSeeInfVal_eq_sum_of_isMinOn`, `weightedRecourseInfVal_neg`, `weightedRecourseSupVal_neg`, `weightedWaitAndSeeInfVal_neg`, `weightedWaitAndSeeSupVal_neg`.
- **Fixed-decision Jensen bounds & scenario-envelope convexity/concavity**: `weightedObjective_le_map_weightedScenarioPoint`, `map_weightedScenarioPoint_le_weightedObjective`, `expectedObjective_le_map_expectedScenarioPoint`, `map_expectedScenarioPoint_le_expectedObjective`, `convexOn_sInf_scenario`, `concaveOn_sSup_scenario`.

**Literature-linked results**

- *theorem, close match* — Real infimum-supremum negation duality, linearity and monotonicity of expected objectives, fixed-decision convex/concave Jensen bounds, and convexity/concavity preservation of recourse envelopes. (85 declarations; Walkup & Wets 1967; Birge 1982; Huang, Ziemba & Ben-Tal 1977)

**Sources**: [Birge & Louveaux 2011](https://doi.org/10.1007/978-1-4614-0237-4), *Introduction to Stochastic Programming*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Walkup & Wets 1967](https://doi.org/10.1137/0115113), *Stochastic Programs with Recourse*; [Birge 1982](https://doi.org/10.1007/bf01585113), *The value of the stochastic solution in stochastic linear programs with fixed recourse*; [Huang, Ziemba & Ben-Tal 1977](https://doi.org/10.1287/opre.25.2.315), *Bounds on the Expectation of a Convex Function of a Random Variable: With Applications to Stochastic Programming*


### Expected Value of Perfect Information, Value of the Stochastic Solution, and Madansky Bounds

`PaperLib.Optimization.Stochastic.StochasticRecourse.InformationValue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Stochastic/StochasticRecourse/InformationValue.lean) · 97 public theorems · 11 definitions · 1,050 lines

Core stochastic programming inequalities and characterizations over `ℝ` (Madansky 1960; Birge and Louveaux, Ch. 4) built on `PaperLib.Optimization.Stochastic.StochasticRecourse.Basic`:

1. **EVPI and VSS functionals**: measure-theoretic (`evpiMax`, `vssMax`, `evpiMin`, `vssMin`) and finite-scenario (`weightedEvpiMax`, `weightedVssMax`, `weightedEvpiMin`, `weightedVssMin`), negation invariance under `f = -v`, and attained-optimizer representations.
2. **Birge–Louveaux nonnegativity**: `0 ≤ evpi` and `0 ≤ vss` in both measure-theoretic and finite-scenario settings and in both supremum/infimum and attained forms.
3. **Exact zero-gap characterizations**: `EVPI = 0` iff an attained `RP` optimizer is scenario-wise optimal `μ`-a.e. (or for all `0 < p s`); `VSS = 0` iff `xEV ∈ X` optimizes the expected objective over `X`.
4. **Madansky's inequality and four-term chains**: slicewise bounds (`RP ≤ EV`, `EV ≤ RP`), envelope and joint-concavity/convexity Madansky bounds (`WS ≤ EV`, `EV ≤ WS`), and the full chains `EMS ≤ RP ≤ WS ≤ EV` and `EV ≤ WS ≤ RP ≤ EEV`.
5. **Two-scenario (`Fin 2`) sharpness witnesses**: strict positivity, simultaneous zero, separation (`VSS = 0 < EVPI`), non-concave counterexample, and bilinear slicewise-concave counterexample showing necessity of joint concavity.

**Main definitions**

- `PaperLib.Optimization.evpiMax`, `PaperLib.Optimization.vssMax`, `PaperLib.Optimization.evpiMin`, `PaperLib.Optimization.vssMin`.
- `PaperLib.Optimization.weightedEvpiMax`, `PaperLib.Optimization.weightedVssMax`, `PaperLib.Optimization.weightedEvpiMin`, `PaperLib.Optimization.weightedVssMin`.

**Main results**

- `PaperLib.Optimization.evpiMax_nonneg`, `PaperLib.Optimization.vssMax_nonneg`, `PaperLib.Optimization.evpiMin_nonneg`, `PaperLib.Optimization.vssMin_nonneg`, `PaperLib.Optimization.weightedEvpiMax_nonneg`, `PaperLib.Optimization.weightedVssMax_nonneg`, `PaperLib.Optimization.weightedEvpiMin_nonneg`, `PaperLib.Optimization.weightedVssMin_nonneg`.
- `PaperLib.Optimization.evpiMax_eq_zero_iff_ae_sSup_eq_of_isMaxOn`, `PaperLib.Optimization.evpiMax_eq_zero_iff_of_isMaxOn`, `PaperLib.Optimization.evpiMin_eq_zero_iff_of_isMinOn`, `PaperLib.Optimization.weightedEvpiMax_eq_zero_iff_of_isMaxOn`, `PaperLib.Optimization.weightedEvpiMin_eq_zero_iff_of_isMinOn`, `PaperLib.Optimization.vssMax_eq_zero_iff`, `PaperLib.Optimization.vssMax_eq_zero_iff_of_isMaxOn`, `PaperLib.Optimization.vssMin_eq_zero_iff_of_isMinOn`, `PaperLib.Optimization.weightedVssMax_eq_zero_iff_of_isMaxOn`, `PaperLib.Optimization.weightedVssMin_eq_zero_iff_of_isMinOn`.
- `PaperLib.Optimization.weightedWaitAndSeeSupVal_le_sSup_weightedScenarioPoint`, `PaperLib.Optimization.sInf_weightedScenarioPoint_le_weightedWaitAndSeeInfVal`, `PaperLib.Optimization.birge_louveaux_max_chain`, `PaperLib.Optimization.birge_louveaux_min_chain`.
- `PaperLib.Optimization.exists_fin_two_evpiMax_pos_and_vssMax_pos`, `PaperLib.Optimization.exists_fin_two_evpiMax_eq_zero_and_vssMax_eq_zero`, `PaperLib.Optimization.exists_fin_two_vssMax_eq_zero_and_evpiMax_pos`, `PaperLib.Optimization.exists_fin_two_nonconcave_madansky_counterexample`, `PaperLib.Optimization.exists_fin_two_slicewise_concave_ws_gt_ev`.

**Literature-linked results**

- *theorem, exact match* — Sign-reversal invariance, Birge–Louveaux nonnegativity of EVPI and VSS, exact zero-gap optimality characterizations, Madansky's inequality, and the four-term WS-RP-EV-EEV chain. (97 declarations; Birge 1982; Huang, Ziemba & Ben-Tal 1977; Walkup & Wets 1967)

**Sources**: [Birge & Louveaux 2011](https://doi.org/10.1007/978-1-4614-0237-4), *Introduction to Stochastic Programming*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Birge 1982](https://doi.org/10.1007/bf01585113), *The value of the stochastic solution in stochastic linear programs with fixed recourse*; [Huang, Ziemba & Ben-Tal 1977](https://doi.org/10.1287/opre.25.2.315), *Bounds on the Expectation of a Convex Function of a Random Variable: With Applications to Stochastic Programming*; [Walkup & Wets 1967](https://doi.org/10.1137/0115113), *Stochastic Programs with Recourse*


### Stochastic Search, Log-Expectation Score Gradients, and Natural-Gradient MPPI Equivalence

`PaperLib.Optimization.Stochastic.StochasticSearch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Stochastic/StochasticSearch.lean) · 68 public theorems · 4 definitions · 1,363 lines

Flags: 2 formalization caveats

Domain-agnostic foundations for derivative-free stochastic search, score-function (log-derivative) gradient identities, multivariate Gaussian location scores, covariance-preconditioned natural-gradient / Model Predictive Path Integral ($\mathrm{MPPI}$) equivalence, shift-invariant Boltzmann / softmax sample weights, and diminishing non-summable step-size schedules:

1. **Parametric log-expectation score-function identities**: normalized importance weights `Optimization.normalizedDensityWeight`, unit-mass normalization, and Banach-space Fréchet (`Optimization.hasFDerivAt_log_integral_mul`) and scalar 1D (`Optimization.hasDerivAt_log_integral_mul`) log-expectation score formulas.
2. **Multivariate Gaussian location score and natural-gradient MPPI equivalence**: location score and gradient of `TauCeti.Probability.multivariateGaussianPDFReal` (`Optimization.hasFDerivAt_multivariateGaussianPDFReal`, `Optimization.hasGradientAt_multivariateGaussianPDFReal`), precision coercivity and uniform Gaussian domination (`Optimization.exists_pos_norm_sq_le_inner_inv`, `Optimization.exists_integrable_fderiv_bound_multivariateGaussianPDFReal`), Gaussian log-expectation score and Fisher-preconditioned MPPI identities (`Optimization.hasFDerivAt_log_integral_multivariateGaussian`, `Optimization.hasGradientAt_log_integral_multivariateGaussian`, `Optimization.toEuclideanLin_cov_log_integral_grad`, `Optimization.mppiPreconditionedStep_eq`), unconditional exponential-shaping specializations (`exp (-J x / lam)`), and linear-map equivariance (`Optimization.mppiSampleUpdate`, `Optimization.linearMap_mppiUpdate_eq`).
3. **Finite-sample shifted Boltzmann / softmax weights**: `Optimization.shiftedBoltzmannWeight`, `Finset.softmax` equivalence, shift invariance, overflow/underflow bounds at `s.inf' hs J` (`Optimization.exp_neg_sub_min_le_one`, `Optimization.one_le_sum_exp_neg_sub_min`), and convex-hull enclosure (`Optimization.shiftedBoltzmannWeight_smul_mem_convexHull`).
4. **Diminishing non-summable step-size schedules and witnesses**: `Optimization.IsDiminishingNonSummableStepSize`, Robbins–Monro bridge (`ProbabilityTheory.IsRobbinsMonroStepSize.isDiminishingNonSummableStepSize`), polynomial window $p \in (0, 1]$, and concrete 2D anisotropic Gaussian (`diag(1, 4)`) and 3-sample witnesses.

**Main declarations**

- `Optimization.normalizedDensityWeight`, `Optimization.normalizedDensityWeight_def`, `Optimization.normalizedDensityWeight_apply`, `Optimization.normalizedDensityWeight_nonneg`, `Optimization.integral_normalizedDensityWeight_mul_eq_one`, `Optimization.integral_normalizedDensityWeight_mul_eq_one_of_pos`, `Optimization.hasFDerivAt_integral_mul`, `Optimization.hasFDerivAt_log_integral_mul`, `Optimization.hasFDerivAt_log_integral_mul_normalized`, `Optimization.hasDerivAt_integral_mul`, `Optimization.hasDerivAt_log_integral_mul`, `Optimization.hasDerivAt_log_integral_mul_normalized`.
- `Optimization.hasFDerivAt_multivariateGaussianPDFReal`, `Optimization.hasGradientAt_multivariateGaussianPDFReal`, `Optimization.exists_pos_norm_sq_le_inner_inv`, `Optimization.exists_integrable_fderiv_bound_multivariateGaussianPDFReal`, `Optimization.hasFDerivAt_log_integral_multivariateGaussian`, `Optimization.hasGradientAt_log_integral_multivariateGaussian`, `Optimization.gradient_log_integral_multivariateGaussian`, `Optimization.toEuclideanLin_cov_log_integral_grad`, `Optimization.mppiPreconditionedStep_eq`, `Optimization.mppiPreconditionedStep_one_eq`.
- `Optimization.integral_exp_neg_div_pos_of_bddBelow`, `Optimization.integral_exp_neg_div_multivariateGaussian_pos`, `Optimization.integral_exp_neg_div_multivariateGaussian_pos_of_nonneg`, `Optimization.hasFDerivAt_log_integral_exp_multivariateGaussian`, `Optimization.hasGradientAt_log_integral_exp_multivariateGaussian`, `Optimization.toEuclideanLin_cov_log_integral_exp_grad`, `Optimization.toEuclideanLin_cov_log_integral_exp_grad_of_nonneg`, `Optimization.mppiPreconditionedStep_exp_eq`, `Optimization.mppiSampleUpdate`, `Optimization.mppiSampleUpdate_def`, `Optimization.mppiSampleUpdate_apply`, `Optimization.linearMap_mppiUpdate_finset_eq`, `Optimization.linearMap_mppiUpdate_eq`, `Optimization.linearMap_mppiSampleUpdate_eq`.
- `Optimization.shiftedBoltzmannWeight`, `Optimization.shiftedBoltzmannWeight_def`, `Optimization.shiftedBoltzmannWeight_apply`, `Optimization.shiftedBoltzmannWeight_eq_softmax_sub`, `Optimization.shiftedBoltzmannWeight_eq_softmax`, `Optimization.shiftedBoltzmannWeight_shift_invariance`, `Optimization.shiftedBoltzmannWeight_shift_invariance_apply`, `Optimization.shiftedBoltzmannWeight_nonneg`, `Optimization.shiftedBoltzmannWeight_pos`, `Optimization.shiftedBoltzmannWeight_le_one`, `Optimization.sum_shiftedBoltzmannWeight_eq_one`, `Optimization.isSimplexWeightOn_shiftedBoltzmannWeight`, `Optimization.exp_neg_sub_min_pos`, `Optimization.exp_neg_sub_min_le_one`, `Optimization.exp_neg_sub_min_mem_Ioc`, `Optimization.one_le_sum_exp_neg_sub_min`, `Optimization.sum_exp_neg_sub_min_le_card`, `Optimization.shiftedBoltzmannWeight_smul_mem_convexHull`.
- `Optimization.IsDiminishingNonSummableStepSize`, `Optimization.isDiminishingNonSummableStepSize_def`, `Optimization.isDiminishingNonSummableStepSize_iff`, `Optimization.IsDiminishingNonSummableStepSize.pos`, `Optimization.IsDiminishingNonSummableStepSize.nonneg`, `Optimization.IsDiminishingNonSummableStepSize.tendsto_zero`, `Optimization.IsDiminishingNonSummableStepSize.not_summable`, `Optimization.IsDiminishingNonSummableStepSize.tendsto_stepClock_atTop`, `Optimization.IsDiminishingNonSummableStepSize.const_mul`, `Optimization.IsDiminishingNonSummableStepSize.shift`, `ProbabilityTheory.IsRobbinsMonroStepSize.isDiminishingNonSummableStepSize`, `Optimization.isDiminishingNonSummableStepSize_polyStepSize_iff`, `Optimization.isDiminishingNonSummableStepSize_one_div_succ`, `Optimization.isDiminishingNonSummableStepSize_one_div_sqrt_succ`, `Optimization.not_isDiminishingNonSummableStepSize_const_one`, `Optimization.not_isDiminishingNonSummableStepSize_one_div_sq_succ`, `Optimization.witness_anisotropic_mppi_fin2`, `Optimization.witness_shiftedBoltzmann_overflow_guard_fin3`.

**Literature-linked results**

- *theorem, close match* — Banach and scalar log-expectation score-function derivative identities, multivariate Gaussian location scores, covariance-preconditioned natural-gradient MPPI equivalence, and shift invariance of Boltzmann weights. (68 declarations; Williams, Drews, Goldfain et al. 2018; Wierstra, Schaul, Peters & Schmidhuber 2008)

**Sources**: [Spall 2003](https://doi.org/10.1002/0471722138), *Introduction to Stochastic Search and Optimization*; [Lan 2020](https://doi.org/10.1007/978-3-030-39568-1), *First-order and Stochastic Optimization Methods for Machine Learning*; [Williams, Drews, Goldfain et al. 2018](https://doi.org/10.1109/tro.2018.2865891), *Information-Theoretic Model Predictive Control: Theory and Applications to Autonomous Driving*; [Wierstra, Schaul, Peters & Schmidhuber 2008](https://doi.org/10.1109/cec.2008.4631255), *Natural Evolution Strategies*


### Chronological Interval Partitions, Sliding-Window Clustering, and TSA Bounds

`PaperLib.Optimization.Stochastic.TimeSeriesAggregation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Stochastic/TimeSeriesAggregation/Basic.lean) · 87 public theorems · 14 definitions · 1,099 lines

Reusable optimization infrastructure over `ℝ` for Time-Series Aggregation (TSA) in multi-period and stochastic operational planning models:

1. **Chronological interval partitions (`PaperLib.Optimization.IsChronoCluster`, `PaperLib.Optimization.IsChronoPartition`)**: contiguous interval clusters in `Fin K` and strictly chronologically ordered partitions `Fin R → Finset (Fin K)`, bridging directly to `Optimization.IsScenarioPartition` from `PaperLib.Optimization.StochasticProgramming.ScenarioGrouping`. Includes `clusterMin` and `clusterMax` endpoint characterizations, `Finset.Icc` equality, cluster cardinality identities, sum decompositions, strict monotonicity of cluster bounds, adjacent boundary identity `(clusterMax h ⟨r, _⟩).val + 1 = (clusterMin h ⟨r + 1, hr⟩).val`, canonical singleton and trivial chronological partitions, and bridge to `Optimization.consecBlock`.
2. **Cluster centroids, radius bounds, and sliding-window clustering (`PaperLib.Optimization.clusterCentroid`, `PaperLib.Optimization.SatisfiesClusterRadius`, `PaperLib.Optimization.IsSlidingWindowPartition`)**: centroids in `EuclideanSpace ℝ (Fin d)` bridged to `TauCeti.finiteMean`, `Finset.centerMass`, `convexHull`, and `Optimization.incrementalCentroid`; radius monotonicity and diameter bounds; greedy sliding-window partitioning; and unconditional existence (`PaperLib.Optimization.exists_isSlidingWindowPartition`) for any `a` and `ζ ≥ 0`.
3. **Basic cluster aggregation inequalities**:
- **Cluster-extrema linear bounds** (`PaperLib.Optimization.sum_mul_le_sup'_mul_sum`, `PaperLib.Optimization.neg_sup'_mul_sum_le_sum_neg_mul`, `PaperLib.Optimization.inf'_mul_sum_le_sum_mul`) under nonnegativity `0 ≤ e k`, paired with counterexamples for negative `e k` and for replacing cluster maxima with cluster means.
- **Single-cluster arithmetic-progression ramping bounds** (`PaperLib.Optimization.clusterMean_le_clusterMin_add_ramp`, `PaperLib.Optimization.clusterMean_le_clusterMax_add_ramp`) bounding the cluster mean in terms of cluster endpoints and half-width ramp slack `Rramp * (|S| - 1) / 2`.

**Main declarations**

- **Chronological clusters & partitions**: `IsChronoCluster`, `IsChronoCluster.eq_Icc`, `IsChronoCluster.mem_iff_le`, `IsChronoCluster.card_eq`, `isChronoCluster_Icc`, `isChronoCluster_singleton`, `isChronoCluster_univ`, `IsChronoPartition`, `IsChronoPartition.isScenarioPartition`, `clusterMin`, `clusterMax`, `IsChronoPartition.cluster_eq_Icc`, `IsChronoPartition.mem_iff_Icc`, `IsChronoPartition.card_cluster_eq`, `IsChronoPartition.sum_card_eq`, `IsChronoPartition.card_le_len`, `IsChronoPartition.sum_cluster_sum_eq`, `IsChronoPartition.clusterMin_strictMono`, `IsChronoPartition.clusterMax_strictMono`, `IsChronoPartition.clusterMin_zero`, `IsChronoPartition.clusterMax_last`, `IsChronoPartition.clusterMax_succ_eq_clusterMin`, `chronoSingletonPartition`, `chronoTrivialPartition`, `isChronoPartition_consecBlock`.
- **Centroids, radius & sliding-window partitions**: `clusterCentroid`, `clusterCentroid_eq_centerMass`, `clusterCentroid_eq_finiteMean`, `clusterCentroid_mem_convexHull`, `incrementalCentroid_clusterCentroid`, `SatisfiesClusterRadius`, `satisfiesClusterRadius_of_pairwise_dist`, `dist_le_two_mul_of_satisfiesClusterRadius`, `satisfiesClusterRadius_pair_iff`, `IsSlidingWindowPartition`, `IsSlidingWindowPartition.greedy_next`, `IsSlidingWindowPartition.greedy_succ_val`, `exists_isSlidingWindowPartition`.
- **Cluster aggregation inequalities & sharpness**: `sum_mul_le_sup'_mul_sum`, `neg_sup'_mul_sum_le_sum_neg_mul`, `inf'_mul_sum_le_sum_mul`, `exists_neg_sup'_mul_sum_gt_sum_neg_mul_of_neg`, `exists_neg_mean_mul_sum_gt_sum_neg_mul`, `clusterMean`, `clusterMean_mul_card`, `clusterMean_le_clusterMin_add_ramp`, `clusterMean_le_clusterMax_add_ramp`.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Ward 1963](https://doi.org/10.1080/01621459.1963.10500845), *Hierarchical Grouping to Optimize an Objective Function*; [Kotzur, Markewitz, Robinius & Stolten 2018](https://doi.org/10.1016/j.apenergy.2018.01.023), *Time series aggregation for energy system design: Modeling seasonal storage*; [Kotzur, Markewitz, Robinius & Stolten 2017](https://doi.org/10.1016/j.renene.2017.10.017), *Impact of different time series aggregation methods on optimal energy system design*


