# Chance Constrained

Area `PaperLib.Optimization.ChanceConstrained` of DeepMind's PaperLib: 26 modules, 948 public theorems, 157 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 131 | Single Joint Chance Constraints, Bilevel Equivalence, ALSO-X, and CVaR Dominance |
| `ConvexScenario` | 9 | Perturbation Non-Degeneracy Elimination for Convex Scenario Programs |
| `ConvexScenarioMeasurability` | 10 | Borel Measurability of Convex Scenario Optimization Maps and Active-Support Events |
| `EllipsoidalGuarantee` | 12 | Ellipsoidal and Ellipsoidal-Box Chance-Constraint Guarantees |
| `EmpiricalTrimming` | 22 | Empirical `(1 - α)`-Trimmings and Measure-Theoretic Coincidence |
| `GaussianEllipsoid` | 42 | Standard Normal Quantile Galois Calculus, Ellipsoidal Sets, and Gaussian Chance Constraints |
| `GeneratingApprox` | 50 | Nemirovski–Shapiro Generating-Function Safe Convex Approximations for Ambiguous Chance Constraints |
| `LpDualAttainment` | 5 | Exact $\ell_p$--$\ell_{p^*}$ Dual-Norm Attainment over Finite-Dimensional Unit Balls |
| `OrderStatisticDiscard` | 31 | Order-Statistic Discarding and Binomial Tail Sample Bounds |
| `Partition` | 118 | Scenario-Partitioned Chance-Constrained Programming |
| `PartitionWitnesses` | 10 | Nontrivial `Fin 3` Witnesses for Scenario-Partitioned Chance-Constrained Programming |
| `PerturbedRiskLevel` | 64 | Perturbed Risk Levels and Relative Variation Distance |
| `RectangularScenario` | 42 | Rectangular Scenario Bounding Boxes and Margellos–Goulart–Lygeros Sample Bounds |
| `SampleBounds` | 57 | Sample-Based Concentration Bounds, Replications, and Penalty Reformulations |
| `ScenarioApproach` | 10 | Convex Scenario Approach and Distributionally Robust RVD Guarantees |
| `ScenarioBetaBound` | 29 | Scenario-Approach Binomial-Beta Tail and Expected-Violation Identities |
| `ScenarioBetaMeasure` | 1 | Moment-Uniqueness Beta-Tail Inequality for Scenario Measures |
| `ScenarioCascade` | 70 | Iterative Support-Discarding Cascade in Scenario Optimization |
| `ScenarioSubproblem` | 34 | Scenario Optimization Subproblems, Radon Support Bound, and Non-Degeneracy |
| `TrimmingAggregate` | 12 | Aggregate Pushforward Comparison and Boundary-Alignment Equality for Trimmings Sets |
| `TrimmingAmbiguity` | 24 | Minimum Transportation Budget and Trimmings-Based 1-Wasserstein Ambiguity Sets |
| `TrimmingDuality` | 28 | Support Functions and Exact Finite-LP Duality for Contextual Trimmings Sets |
| `TrimmingMinimax` | 7 | Worst-Case CVaR Minimax Exchange and Finite-LP DRJCC Certification for Trimmings Sets |
| `TrimmingUnivariate` | 8 | Continuous LP Reduction for Univariate Piecewise-Linear Sums over Trimmings Sets |
| `WassersteinDualNorm` | 53 | Wasserstein Ambiguity Balls and Bi-Affine Dual-Norm Robustification |
| `WassersteinWorstCase` | 69 | Worst-Case 1-Wasserstein Chance Constraints, Halfspace Distance, and Worst-Case Value-at-Risk |

### Single Joint Chance Constraints, Bilevel Equivalence, ALSO-X, and CVaR Dominance

`PaperLib.Optimization.ChanceConstrained.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ChanceConstrained/Basic.lean) · 131 public theorems · 26 definitions · 1,161 lines

Reusable infrastructure for single Joint Chance Constraints (JCCs), Individual Chance Constraints (ICCs), Distributionally Robust JCCs (DRJCCs), Jiang–Xie (2022) bilevel equivalence (sample-based and measure-theoretic), Original ALSO-X relaxation and bisection, and sample CVaR with Jensen infeasibility certificates and ALSO-X dominance.

**Main declarations**

- `ChanceConstrained.JointSatisfied`, `ChanceConstrained.jointSatisfiedEvent`, `ChanceConstrained.IsMeasureJCCFeasible`, `ChanceConstrained.IsMeasureSJCCLevelFeasible`, `ChanceConstrained.IsDRJCCFeasible`, `ChanceConstrained.sampleJCCRate`, `ChanceConstrained.sampleJCCViolationRate`, `ChanceConstrained.IsSampleJCCFeasible`, `ChanceConstrained.IsSampleSJCCLevelFeasible`, `ChanceConstrained.IsBilevelLowerFeasible`, `ChanceConstrained.bilevelObj`, `ChanceConstrained.zeroSlackRate`, `ChanceConstrained.tightSlack`, `ChanceConstrained.tightActivation`, `ChanceConstrained.IsMeasureBilevelLowerFeasible`, `ChanceConstrained.measureBilevelObj`, `ChanceConstrained.IsALSOXLowerFeasible`, `ChanceConstrained.alsoxLowerFeasibleSet`, `ChanceConstrained.alsoxObj`, `ChanceConstrained.IsALSOXFeasible`, `ChanceConstrained.alsoxBisectStep`, `ChanceConstrained.alsoxBisectIter`, `ChanceConstrained.alsoxBisectMid`, `ChanceConstrained.IsSampleCVaRFeasible`, `ChanceConstrained.IsStrictSampleCVaRFeasible`.

**Sources**: [Nemirovski & Shapiro 2006](https://doi.org/10.1137/050622328), *Convex Approximations of Chance Constrained Programs*; [Jiang & Xie 2022](https://doi.org/10.1287/opre.2021.2225), *ALSO-X and ALSO-X+: Better Convex Approximations for Chance Constrained Programs*; [Pagnoncelli, Ahmed & Shapiro 2009](https://doi.org/10.1007/s10957-009-9523-6), *Sample Average Approximation Method for Chance Constrained Programming: Theory and Applications*; [Uryasev 2002](https://doi.org/10.1109/cifer.2000.844598), *Conditional value-at-risk: optimization algorithms and applications*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Prékopa 1995](https://doi.org/10.1007/978-94-017-3087-7), *Stochastic Programming*


### Perturbation Non-Degeneracy Elimination for Convex Scenario Programs

`PaperLib.Optimization.ChanceConstrained.ConvexScenario` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ChanceConstrained/ConvexScenario.lean) · 9 public theorems · 1 definitions · 1,232 lines

Reusable regularity infrastructure building on `PaperLib.Optimization.ChanceConstrained.ConvexScenarioMeasurability` and `PaperLib.Optimization.ChanceConstrained.ScenarioApproach`, establishing coercivity-based existence/uniqueness of scenario minimizers and removing Campi–Garatti non-degeneracy and measurability-callback hypotheses for continuous convex scenario programs on finite-dimensional real normed spaces `X`:

1. **Coercivity and strictly convex existence/uniqueness**: `ChanceConstrained.bddSublevel_of_norm_sq_le`, `ChanceConstrained.exists_isScenarioUniqueMinimizer_of_strictConvexOn_of_bddSublevel`, and `ChanceConstrained.ae_isScenarioUniqueMinimizer_of_strictConvexOn_of_bddSublevel`.
2. **Perturbation elimination of Campi–Garatti non-degeneracy**: `ChanceConstrained.prob_violationProb_gt_le_scenarioTailBound_convex`, `ChanceConstrained.expectedViolationProb_scenario_le_div_convex`, `ChanceConstrained.prob_violationProb_gt_le_scenarioTailBound_rvd_convex`, and `ChanceConstrained.expectedViolationProb_scenario_le_rvd_convex`, plus strictly-convex coercive specializations (`prob_violationProb_gt_le_scenarioTailBound_rvd_of_strictConvexOn`, `expectedViolationProb_scenario_le_rvd_of_strictConvexOn`).

**Main declarations**

- `ChanceConstrained.bddSublevel_of_norm_sq_le`, `ChanceConstrained.exists_isScenarioUniqueMinimizer_of_strictConvexOn_of_bddSublevel`, `ChanceConstrained.ae_isScenarioUniqueMinimizer_of_strictConvexOn_of_bddSublevel`.
- `ChanceConstrained.prob_violationProb_gt_le_scenarioTailBound_convex`, `ChanceConstrained.expectedViolationProb_scenario_le_div_convex`, `ChanceConstrained.prob_violationProb_gt_le_scenarioTailBound_rvd_convex`, `ChanceConstrained.expectedViolationProb_scenario_le_rvd_convex`, `ChanceConstrained.prob_violationProb_gt_le_scenarioTailBound_rvd_of_strictConvexOn`, `ChanceConstrained.expectedViolationProb_scenario_le_rvd_of_strictConvexOn`.

**Sources**: [Campi & Garatti 2008](https://doi.org/10.1137/07069821x), *The Exact Feasibility of Randomized Solutions of Uncertain Convex Programs*; [Mohajerin Esfahani, Sutter & Lygeros 2015](https://doi.org/10.1109/tac.2014.2330702), *Performance Bounds for the Scenario Approach and an Extension to a Class of Non-Convex Programs*; [Campi & Garatti 2018](https://doi.org/10.1137/1.9781611975444), *Introduction to the Scenario Approach*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*


### Borel Measurability of Convex Scenario Optimization Maps and Active-Support Events

`PaperLib.Optimization.ChanceConstrained.ConvexScenarioMeasurability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ChanceConstrained/ConvexScenarioMeasurability.lean) · 10 public theorems · 2 definitions · 795 lines

Reusable regularity infrastructure building on `PaperLib.Optimization.ChanceConstrained.ScenarioApproach`:

1. **Carathéodory joint measurability**: `ChanceConstrained.measurable_uncurry_on_closed`, proving joint measurability of `(x, δ) ↦ if x ∈ Xset then g x δ else 0` when `Xset` is closed in a finite-dimensional real normed space `X`, `x ↦ g x δ` is continuous on `Xset`, and `δ ↦ g x δ` is measurable for each `x ∈ Xset`.
2. **Closed-set unique-minimizer event measurability**: `ChanceConstrained.measurableSet_exists_isScenarioUniqueMinimizer_of_isClosed`.
3. **Borel measurability of scenario solution and active-support events**: `ChanceConstrained.measurable_scenarioSolution_of_convex` and `ChanceConstrained.measurableSet_supportConstraints_eq_univ_of_convex`.

**Main declarations**

- `ChanceConstrained.measurable_uncurry_on_closed`
- `ChanceConstrained.measurableSet_exists_isScenarioUniqueMinimizer_of_isClosed`
- `ChanceConstrained.measurable_scenarioSolution_of_convex`
- `ChanceConstrained.measurableSet_supportConstraints_eq_univ_of_convex`

**Sources**: [Campi & Garatti 2008](https://doi.org/10.1137/07069821x), *The Exact Feasibility of Randomized Solutions of Uncertain Convex Programs*; [Castaing & Valadier 1977](https://doi.org/10.1007/bfb0087685), *Convex Analysis and Measurable Multifunctions*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


### Ellipsoidal and Ellipsoidal-Box Chance-Constraint Guarantees

`PaperLib.Optimization.ChanceConstrained.EllipsoidalGuarantee` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ChanceConstrained/EllipsoidalGuarantee.lean) · 12 public theorems · 0 definitions · 773 lines

Reusable chance-constraint guarantees for Gaussian and independent bounded sub-Gaussian uncertainties over ellipsoids and box-truncated ellipsoids:

1. **Gaussian halfspace quantile guarantee and ellipsoid equivalence**: `ChanceConstrained.quantile_gaussianReal_zero_one_nonneg`, `ChanceConstrained.gaussian_halfspace_chance_of_quantile_le`, and `ChanceConstrained.gaussian_halfspace_ellipsoid_iff`.
2. **Conditioned Gaussian ellipsoidal-box guarantee**: `ChanceConstrained.gaussian_cond_ellipsoidalBox_chance_guarantee`, `ChanceConstrained.gaussian_cond_ellipsoidalBox_chance_guarantee_cond`, and `ChanceConstrained.gaussian_cond_ellipsoidalBox_chance_guarantee_cond_real`.
3. **Hoeffding ellipsoidal-box guarantee for independent zero-mean bounded uncertainties**: `ChanceConstrained.hoeffding_ellipsoidalBox_chance_guarantee`, `ChanceConstrained.hoeffding_ellipsoidalBox_chance_guarantee_log`, `ChanceConstrained.hoeffding_ellipsoidalBox_chance_guarantee_of_one_le`, and `ChanceConstrained.hoeffding_ellipsoidalBox_chance_guarantee_of_quarter_one_le`.
4. **Non-vacuity and sharpness witnesses**: `ChanceConstrained.gaussian_singular_fin2_witness` and `ChanceConstrained.hoeffding_covariance_condition_sharp_witness`.

**Main declarations**

- `ChanceConstrained.quantile_gaussianReal_zero_one_nonneg`
- `ChanceConstrained.gaussian_halfspace_chance_of_quantile_le`
- `ChanceConstrained.gaussian_halfspace_ellipsoid_iff`
- `ChanceConstrained.gaussian_cond_ellipsoidalBox_chance_guarantee`
- `ChanceConstrained.gaussian_cond_ellipsoidalBox_chance_guarantee_cond`
- `ChanceConstrained.gaussian_cond_ellipsoidalBox_chance_guarantee_cond_real`
- `ChanceConstrained.hoeffding_ellipsoidalBox_chance_guarantee`
- `ChanceConstrained.hoeffding_ellipsoidalBox_chance_guarantee_log`
- `ChanceConstrained.hoeffding_ellipsoidalBox_chance_guarantee_of_one_le`
- `ChanceConstrained.hoeffding_ellipsoidalBox_chance_guarantee_of_quarter_one_le`
- `ChanceConstrained.gaussian_singular_fin2_witness`
- `ChanceConstrained.hoeffding_covariance_condition_sharp_witness`

**Sources**: [Ben-Tal & Nemirovski 2000](https://doi.org/10.1007/pl00011380), *Robust solutions of Linear Programming problems contaminated with uncertain data*; [Hoeffding 1963](https://doi.org/10.1080/01621459.1963.10500830), *Probability Inequalities for Sums of Bounded Random Variables*; [Calafiore & El Ghaoui 2006](https://doi.org/10.1007/s10957-006-9084-x), *On Distributionally Robust Chance-Constrained Linear Programs*; [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*; [Prékopa 1995](https://doi.org/10.1007/978-94-017-3087-7), *Stochastic Programming*


### Empirical `(1 - α)`-Trimmings and Measure-Theoretic Coincidence

`PaperLib.Optimization.ChanceConstrained.EmpiricalTrimming` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ChanceConstrained/EmpiricalTrimming.lean) · 22 public theorems · 2 definitions · 623 lines

Reusable theory for empirical `(1 - α)`-trimming weight polytopes and empirical probability trimmings on measurable and metric spaces:

1. **Empirical `(1 - α)`-trimming weights**: `ChanceConstrained.IsEmpiricalTrimmingWeights` on `Fin N → ℝ` (compactness, convexity, and nonemptiness characterization `0 < α ∧ α ≤ 1` for `0 < N`).
2. **Empirical `(1 - α)`-trimmings set**: `ChanceConstrained.empiricalTrimmingSet` on `Measure Ξ`, including `ChanceConstrained.nonempty_empiricalTrimmingSet_iff`, `ChanceConstrained.empiricalTrimmingSet_one`, antitonicity in `α`, convex-combination closure, the exact set-equality bridge `ChanceConstrained.empiricalTrimmingSet_eq_measureTrimmingSet` to `ProbabilityTheory.measureTrimmingSet` (handling repeated sample points via proportional mass splitting), weak compactness `ChanceConstrained.isCompact_empiricalTrimmingSet_probabilityMeasure`, and `W₁`-compactness `ChanceConstrained.isCompact_empiricalTrimmingSet_wassersteinSpace`.
3. **Non-tautology exclusion witness**: `ChanceConstrained.dirac_two_notMem_empiricalTrimmingSet_real_fin3` verifying that a Dirac point mass at a sample point exceeds the `(1 - 1 / 2)`-trimming weight bound while a spread trimming belongs to `empiricalTrimmingSet`.

**Main declarations**

- `ChanceConstrained.IsEmpiricalTrimmingWeights`, `ChanceConstrained.isEmpiricalTrimmingWeights_def`, `ChanceConstrained.isEmpiricalTrimmingWeights_iff`, `ChanceConstrained.IsEmpiricalTrimmingWeights.nonneg`, `ChanceConstrained.IsEmpiricalTrimmingWeights.le_bound`, `ChanceConstrained.IsEmpiricalTrimmingWeights.sum_eq_one`, `ChanceConstrained.IsEmpiricalTrimmingWeights.isWeightVec`, `ChanceConstrained.IsEmpiricalTrimmingWeights.domain_pos_le`, `ChanceConstrained.isCompact_setOf_isEmpiricalTrimmingWeights`, `ChanceConstrained.convex_setOf_isEmpiricalTrimmingWeights`, `ChanceConstrained.nonempty_setOf_isEmpiricalTrimmingWeights_iff`.
- `ChanceConstrained.empiricalTrimmingSet`, `ChanceConstrained.empiricalTrimmingSet_def`, `ChanceConstrained.mem_empiricalTrimmingSet_iff`, `ChanceConstrained.nonempty_empiricalTrimmingSet_iff`, `ChanceConstrained.isProbabilityMeasure_of_mem_empiricalTrimmingSet`, `ChanceConstrained.empiricalFiniteMeasure_mem_empiricalTrimmingSet`, `ChanceConstrained.empiricalTrimmingSet_one`, `ChanceConstrained.empiricalTrimmingSet_antitone_alpha`, `ChanceConstrained.convex_empiricalTrimmingSet`, `ChanceConstrained.empiricalTrimmingSet_eq_measureTrimmingSet`, `ChanceConstrained.isCompact_empiricalTrimmingSet_probabilityMeasure`, `ChanceConstrained.isCompact_empiricalTrimmingSet_wassersteinSpace`, `ChanceConstrained.dirac_two_notMem_empiricalTrimmingSet_real_fin3`.

**Sources**: [Álvarez-Esteban, del Barrio, Cuesta-Albertos & Matrán 2008](https://doi.org/10.1198/016214508000000274), *Trimmed Comparison of Distributions*; [Gordaliza 1991](https://doi.org/10.1016/0021-9045(91)90072-i), *Best approximations to random variables based on trimming procedures*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Villani 2013](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport: Old and New*


### Standard Normal Quantile Galois Calculus, Ellipsoidal Sets, and Gaussian Chance Constraints

`PaperLib.Optimization.ChanceConstrained.GaussianEllipsoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ChanceConstrained/GaussianEllipsoid.lean) · 42 public theorems · 1 definitions · 668 lines

Exact variational, geometric, and probabilistic equivalence between multivariate Gaussian linear chance constraints, second-order cone inequalities, and deterministic robust linear inequalities over affine ellipsoidal uncertainty sets:

- **Standard normal quantile Galois and sign calculus (`ProbabilityTheory.stdNormalQuantile`)**: infimum representation $\Phi^{-1}(p) = \inf \{x \in \mathbb{R} \mid p \le \Phi(x)\}$, boundary evaluations on $(-\infty, 0]$ and $[1, \infty)$, Galois correspondence on $(0, 1)$, monotonicity and order-embedding characterizations on $(0, 1)$, and confidence-level sign trichotomy for $\Phi^{-1}(1 - \varepsilon)$.
- **Euclidean ball support functions and ellipsoidal robust counterparts**: unconditional support function $\sigma_{\overline{B}_2(0, \rho)}(y) = \rho \|y\|$ and norm-attaining maximizers in real inner product spaces, conjugate divergence for $\{1, 0\}$-valued indicators, and affine ellipsoidal sets $\mathcal{E}(\mu, D, \rho) = \{\mu + D z \mid \|z\|_2 \le \rho\}$ with their convexity, compactness, support function, and second-order cone robust counterpart.
- **Multivariate Gaussian linear chance constraints**: positive semidefiniteness and quadratic form of $\Sigma = D D^{\mathsf{T}}$, univariate Gaussian projection of $\mathcal{N}(\mu, D D^{\mathsf{T}})$, nondegenerate quantile equivalence across $\varepsilon \in (0, 1)$, unconditional high-confidence equivalence ($\varepsilon \in (0, 1/2]$) across all rank regimes, bridge to `ChanceConstrained.IsMeasureJCCFeasible`, and sharpness counterexamples for $\varepsilon \in (1/2, 1)$.

**Main declarations**

- `ProbabilityTheory.stdNormalQuantile_eq_sInf`, `ProbabilityTheory.stdNormalQuantile_of_nonpos`, `ProbabilityTheory.stdNormalQuantile_of_one_lt`, `ProbabilityTheory.stdNormalQuantile_one`, `ProbabilityTheory.stdNormalQuantile_le_iff`, `ProbabilityTheory.lt_stdNormalQuantile_iff`, `ProbabilityTheory.monotoneOn_stdNormalQuantile`, `ProbabilityTheory.stdNormalQuantile_lt_iff`, `ProbabilityTheory.le_stdNormalQuantile_iff`, `ProbabilityTheory.stdNormalQuantile_lt_stdNormalQuantile_iff`, `ProbabilityTheory.stdNormalQuantile_le_stdNormalQuantile_iff`, `ProbabilityTheory.stdNormalQuantile_one_sub_nonneg_iff`, `ProbabilityTheory.stdNormalQuantile_one_sub_pos_iff`, `ProbabilityTheory.stdNormalQuantile_one_sub_neg_iff`.
- `Optimization.supportFun_closedBall_of_neg`, `Optimization.supportFun_closedBall`, `Optimization.exists_mem_closedBall_inner_eq`, `Optimization.forall_mem_closedBall_inner_le_iff`, `Optimization.fenchelConjugate_zeroOneIndicator_eq_top`.
- `Optimization.ellipsoidalSet`, `Optimization.mem_ellipsoidalSet_iff`, `Optimization.convex_ellipsoidalSet`, `Optimization.isCompact_ellipsoidalSet`, `Optimization.forall_mem_closedBall_inner_add_toEuclideanLin_le_iff`, `Optimization.forall_mem_ellipsoidalSet_inner_le_iff`, `Optimization.supportFun_ellipsoidalSet`.
- `Optimization.posSemidef_mul_transpose_self`, `Optimization.dotProduct_mul_transpose_self_mulVec`, `Optimization.map_inner_multivariateGaussian_mul_transpose_self`, `Optimization.gaussian_chance_le_iff_of_norm_ne_zero`, `Optimization.gaussian_chance_le_iff_socp`, `Optimization.gaussian_chance_le_iff_forall_closedBall`, `Optimization.gaussian_chance_le_iff_forall_ellipsoidalSet`, `Optimization.isMeasureJCCFeasible_multivariateGaussian_iff`, `Optimization.exists_closedBall_vacuous_not_gaussian_chance_of_half_lt`.

**Sources**: [Calafiore & El Ghaoui 2006](https://doi.org/10.1007/s10957-006-9084-x), *On Distributionally Robust Chance-Constrained Linear Programs*; [Ben-Tal & Nemirovski 2000](https://doi.org/10.1007/pl00011380), *Robust solutions of Linear Programming problems contaminated with uncertain data*; [Nemirovski & Shapiro 2006](https://doi.org/10.1137/050622328), *Convex Approximations of Chance Constrained Programs*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*; [Prékopa 1995](https://doi.org/10.1007/978-94-017-3087-7), *Stochastic Programming*


### Nemirovski–Shapiro Generating-Function Safe Convex Approximations for Ambiguous Chance Constraints

`PaperLib.Optimization.ChanceConstrained.GeneratingApprox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ChanceConstrained/GeneratingApprox.lean) · 50 public theorems · 4 definitions · 933 lines

Theory of generating-function-based safe convex approximations of individual and ambiguous chance constraints (Nemirovski–Shapiro 2007):

1. **Step indicator and Nemirovski–Shapiro generating functions**: `ChanceConstrained.posStep`, `ChanceConstrained.IsGeneratingFunction` (with `_def`, `_iff`, projections), basic calculus of generating functions (nonnegativity, monotonicity, convexity, `1 ≤ γ 0`, `atBot` limit `0`), linear lower-bound extraction `exists_pos_linear_lower_bound` on `[0, ∞)`, and convexity of the real perspective `TauCeti.realPerspective γ` on `ℝ × (0, ∞)`.
2. **Concrete generating functions**: piecewise linear hinge `ChanceConstrained.pwlGenFun`, exponential `Real.exp`, and higher-order piecewise power `ChanceConstrained.piecewisePowGenFun` (`n ≥ 1`, specializing to piecewise quadratic for `n = 2`), all verified to satisfy `IsGeneratingFunction` (via `TauCeti.convexOn_univ_of_convexOn_Iic_Ici`).
3. **Measure-theoretic and distributionally robust safe approximations**: pointwise domination `posStep ≤ γ`, scaled expectation bound `α > 0`, unscaled and scaled infimum safe approximation theorems (`measureReal_pos_le_of_integral_gen_le`, `measureReal_pos_le_of_sInf_scaled_le`, and DRJCC versions on `ChanceConstrained.IsDRJCCFeasible` with `m = 1`).
4. **Moment-based upper-envelope inequalities**: first-moment linear envelope on `m_j^L ≤ E[ζ_j] ≤ m_j^U` (`integral_sub_weighted_le`, `integral_sub_weighted_le_of_nonneg`), piecewise-linear integral safe bound (`measureReal_pos_le_of_integral_pwl_le`), true MGF and log-MGF Bernstein/Chernoff bounds using `ProbabilityTheory.mgf` and `iIndepFun` (`measureReal_pos_le_of_mgf_bound`, `measureReal_pos_le_of_log_mgf_bound`), and second-moment mean-variance bounds via `TauCeti.Probability.variance_weighted_coordinate_sum` (`integral_sq_sub_weighted_eq`, `integral_sq_weighted_sub_le`, `measureReal_pos_le_of_mean_variance_bounds`).
5. **Nontrivial positive and negative witnesses**: verification on nondegenerate binary and independent coordinate laws, plus scaled-infimum separation witnesses.

**Main declarations**

- `ChanceConstrained.posStep`, `ChanceConstrained.IsGeneratingFunction`, `ChanceConstrained.IsGeneratingFunction.posStep_le`, `ChanceConstrained.IsGeneratingFunction.posStep_le_inv_mul`, `ChanceConstrained.IsGeneratingFunction.continuous`, `ChanceConstrained.IsGeneratingFunction.exists_pos_linear_lower_bound`, `ChanceConstrained.IsGeneratingFunction.convexOn_realPerspective`.
- `ChanceConstrained.pwlGenFun`, `ChanceConstrained.isGeneratingFunction_pwlGenFun`, `ChanceConstrained.isGeneratingFunction_exp`, `ChanceConstrained.piecewisePowGenFun`, `ChanceConstrained.isGeneratingFunction_piecewisePowGenFun`.
- `ChanceConstrained.integral_posStep_eq_measureReal`, `ChanceConstrained.measureReal_pos_le_of_integral_gen_le`, `ChanceConstrained.measureReal_pos_le_of_scaled_integral_le`, `ChanceConstrained.measureReal_pos_le_of_sInf_scaled_le`, `ChanceConstrained.isDRJCCFeasible_of_forall_measureReal_pos_le`, `ChanceConstrained.isDRJCCFeasible_of_forall_integral_gen_le`, `ChanceConstrained.isDRJCCFeasible_of_forall_sInf_scaled_le`, `ChanceConstrained.convex_generatingApproxSet`.
- `ChanceConstrained.integral_sub_weighted_le`, `ChanceConstrained.integral_sub_weighted_le_of_nonneg`, `ChanceConstrained.measureReal_pos_le_of_integral_pwl_le`, `ChanceConstrained.measureReal_pos_le_of_mgf_bound`, `ChanceConstrained.measureReal_pos_le_of_log_mgf_bound`, `ChanceConstrained.integral_sq_sub_weighted_eq`, `ChanceConstrained.integral_sq_weighted_sub_le`, `ChanceConstrained.measureReal_pos_le_of_mean_variance_bounds`.
- `ChanceConstrained.exists_isGeneratingFunction_witnesses`, `ChanceConstrained.exists_sInf_scaled_separation_witness`.

**Sources**: [Nemirovski & Shapiro 2006](https://doi.org/10.1137/050622328), *Convex Approximations of Chance Constrained Programs*; [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*


### Exact $\ell_p$--$\ell_{p^*}$ Dual-Norm Attainment over Finite-Dimensional Unit Balls

`PaperLib.Optimization.ChanceConstrained.LpDualAttainment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ChanceConstrained/LpDualAttainment.lean) · 5 public theorems · 0 definitions · 236 lines

Attainment of the $\ell_{p^*}$ dual norm over the closed $\ell_p$ unit ball in $\mathbb{R}^\iota$ across all Hölder conjugate exponent pairs $p, q \in [1, \infty]$ ($p^{-1} + q^{-1} = 1$), the greatest-element and scaled worst-case linear inequality characterizations under standard Lean axioms, and sharpness of the nonnegativity hypothesis $\gamma \ge 0$.

**Main declarations**

- `ChanceConstrained.exists_dualNorm_attainment`: existence of $z^* \in \mathbb{R}^\iota$ with $\|z^*\|_p \le 1$ and $\langle c, z^* \rangle = \|c\|_q$.
- `ChanceConstrained.isGreatest_dotProduct_unitBall`: $\|c\|_q$ as the greatest element of $\{\langle c, z \rangle : \|z\|_p \le 1\}$.
- `ChanceConstrained.forall_unitBall_mul_dotProduct_le_iff`: equivalence $(\forall z,\; \|z\|_p \le 1 \Rightarrow \gamma \langle c, z \rangle \le \tau) \iff \gamma \|c\|_q \le \tau$ for $\gamma \ge 0$.
- `ChanceConstrained.forall_unitBall_dotProduct_le_iff`: unscaled equivalence $(\forall z,\; \|z\|_p \le 1 \Rightarrow \langle c, z \rangle \le \tau) \iff \|c\|_q \le \tau$.
- `ChanceConstrained.not_forall_unitBall_mul_dotProduct_le_of_neg`: sharpness of $\gamma \ge 0$ in `ChanceConstrained.forall_unitBall_mul_dotProduct_le_iff` for arbitrary $\gamma < 0$ and nonzero $c$.

**Sources**: [Bertsimas, Pachamanova & Sim 2004](https://doi.org/10.1016/j.orl.2003.12.007), *Robust linear optimization under general norms*; [Brezis 2011](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Order-Statistic Discarding and Binomial Tail Sample Bounds

`PaperLib.Optimization.ChanceConstrained.OrderStatisticDiscard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ChanceConstrained/OrderStatisticDiscard.lean) · 31 public theorems · 2 definitions · 740 lines

Cumulative distribution function `ChanceConstrained.binomialCdf` for $\mathrm{Bin}(N, p)$, first-order stochastic antitonicity in $p \in [0, 1]$, Alamo's logarithmic-radical sample-size bound, the strictly increasing Borel-measurable embedding `ChanceConstrained.ennrealUnitEmbed` from $[0, \infty]$ into $[0, 1]$, measurability of extended-real order-statistic sublevel and implication events, the extended-real order-statistic probabilistic scaling theorem `ChanceConstrained.orderStatistic_scaling` (atoms allowed) proved under standard Lean axioms, and explicit non-vacuity and boundary-sharpness witnesses.

**Main declarations**

- `ChanceConstrained.binomialCdf`, `ChanceConstrained.binomialCdf_def`, `ChanceConstrained.binomialCdf_zero_left`, `ChanceConstrained.binomialCdf_zero_prob`, `ChanceConstrained.binomialCdf_one_prob_of_lt`, `ChanceConstrained.binomialCdf_nonneg`, `ChanceConstrained.binomialCdf_mono_left`, `ChanceConstrained.binomialCdf_eq_one_of_le`, `ChanceConstrained.binomialCdf_le_one`, `ChanceConstrained.binomialCdf_eq_binomial_real`, `ChanceConstrained.binomialCdf_anti_prob`, `ChanceConstrained.lt_of_binomialCdf_le`: binomial cumulative distribution function, boundary evaluations, bridge to `ProbabilityTheory.binomial`, first-order stochastic antitonicity on $[0, 1]$, and strict sample-size bound $r < N$.
- `ChanceConstrained.binomialCdf_le_of_alamo_bound`: Alamo's logarithmic-radical sample-size bound for binomial lower tails.
- `ChanceConstrained.ennrealUnitEmbed`, `ChanceConstrained.ennrealUnitEmbed_def`, `ChanceConstrained.ennrealUnitEmbed_coe`, `ChanceConstrained.ennrealUnitEmbed_top`, `ChanceConstrained.ennrealUnitEmbed_zero`, `ChanceConstrained.ennrealUnitEmbed_nonneg`, `ChanceConstrained.ennrealUnitEmbed_le_one`, `ChanceConstrained.ennrealUnitEmbed_lt_one_iff`, `ChanceConstrained.strictMono_ennrealUnitEmbed`, `ChanceConstrained.ennrealUnitEmbed_lt_iff`, `ChanceConstrained.ennrealUnitEmbed_le_iff`, `ChanceConstrained.ennrealUnitEmbed_injective`, `ChanceConstrained.ennrealUnitEmbed_inj`, `ChanceConstrained.measurable_ennrealUnitEmbed`: strictly increasing Borel-measurable embedding $\psi : [0, \infty] \to [0, 1]$ and order API.
- `ChanceConstrained.measurableSet_measureReal_Iio_orderStatistic_le`, `ChanceConstrained.measurableSet_lt_measureReal_Iio_orderStatistic`, `ChanceConstrained.measurableSet_pos_orderStatistic_imp_measureReal_Iio_le`: measurability of extended-real order-statistic scaling events.
- `ChanceConstrained.orderStatistic_scaling`: extended-real order-statistic probabilistic scaling guarantee for i.i.d. $[0, \infty]$-valued random variables with arbitrary atoms.
- `ChanceConstrained.alamo_bound_witness_and_sharpness`, `ChanceConstrained.orderStatistic_scaling_witness`: explicit sample-bound, positive-discarding, boundary-sharpness, and two-point $\{0, \infty\}$ probability-law witnesses.

**Sources**: [Alamo, Tempo & Camacho 2009](https://doi.org/10.1109/tac.2009.2031207), *Randomized Strategies for Probabilistic Solutions of Uncertain Feasibility and Optimization Problems*; [Campi & Garatti 2011](https://doi.org/10.1007/s10957-010-9754-6), *A Sampling-and-Discarding Approach to Chance-Constrained Optimization: Feasibility and Optimality*; [Campi & Garatti 2018](https://doi.org/10.1137/1.9781611975444), *Introduction to the Scenario Approach*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


### Scenario-Partitioned Chance-Constrained Programming

`PaperLib.Optimization.ChanceConstrained.Partition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ChanceConstrained/Partition.lean) · 118 public theorems · 15 definitions · 1,367 lines

Flags: 1 formalization caveat

Finite-support weighted joint chance constraints (JCCs) and their scenario-partitioned lower-bound relaxations and upper-bound restrictions over `Finpartition (Finset.univ : Finset S)`:

1. **Subset feasible regions and scenario/part classification**: `ChanceConstrained.partFeasibleSet`, `ChanceConstrained.feasibleScenarios`, `ChanceConstrained.infeasibleScenarios`, `ChanceConstrained.feasibleParts`, and `ChanceConstrained.infeasibleParts`.
2. **Subset weights**: `ChanceConstrained.partMinWeight` and `ChanceConstrained.partSumWeight`.
3. **Weighted JCC and partitioned approximations**: `ChanceConstrained.IsWeightedJCCFeasible`, `ChanceConstrained.IsLowerPartitionFeasible`, and `ChanceConstrained.IsUpperPartitionFeasible`, with violated-mass and `Optimization.IsBinary` characterizations.
4. **Extended-real optimal values in `WithTop ℝ`**: `ChanceConstrained.weightedJCCVal`, `ChanceConstrained.lowerPartitionVal`, `ChanceConstrained.upperPartitionVal`, and `ChanceConstrained.subsetMinCost` (taking value `⊤` when infeasible).
5. **Relaxation, restriction, refinement, coarsening, and `⊥` exactness**: lower-bound relaxation and upper-bound restriction hierarchies, refinement/coarsening and `Finpartition.mergeParts` monotonicity, and exactness on the discrete singleton partition `⊥`.
6. **Equiprobable cardinality characterization**: `ChanceConstrained.uniformScenarioWeight` and floor-cardinality reformulations of JCC and lower-partition feasibility.
7. **Weighted quantile lower bound**: `ChanceConstrained.exists_le_mem_of_isWeightedJCCFeasible`, `ChanceConstrained.subsetMinCost_quantile_le_weightedJCCVal`, and `ChanceConstrained.le_weightedJCCVal_of_quantile_bound` (with concrete `Fin 3` witnesses and sharpness counterexamples in `PaperLib.Optimization.ChanceConstrained.PartitionWitnesses`).

**Main declarations**

- `ChanceConstrained.partFeasibleSet`, `ChanceConstrained.feasibleScenarios`, `ChanceConstrained.infeasibleScenarios`, `ChanceConstrained.feasibleParts`, `ChanceConstrained.infeasibleParts`, `ChanceConstrained.card_feasibleParts_le_of_le`, `ChanceConstrained.card_feasibleParts_bot`, `ChanceConstrained.card_infeasibleParts_bot`.
- `ChanceConstrained.partMinWeight`, `ChanceConstrained.partSumWeight`, `ChanceConstrained.partMinWeight_eq_inf'_subparts`, `ChanceConstrained.sum_partSumWeight_parts`, `ChanceConstrained.sum_partMinWeight_parts_le`.
- `ChanceConstrained.IsWeightedJCCFeasible`, `ChanceConstrained.IsLowerPartitionFeasible`, `ChanceConstrained.IsUpperPartitionFeasible`, `ChanceConstrained.isWeightedJCCFeasible_iff_exists_binary`, `ChanceConstrained.isLowerPartitionFeasible_iff_exists_binary`, `ChanceConstrained.isUpperPartitionFeasible_iff_exists_binary`.
- `ChanceConstrained.weightedJCCVal`, `ChanceConstrained.lowerPartitionVal`, `ChanceConstrained.upperPartitionVal`, `ChanceConstrained.subsetMinCost`, `ChanceConstrained.le_lowerPartitionVal_iff`, `ChanceConstrained.subsetMinCost_mono_of_subset`.
- `ChanceConstrained.isLowerPartitionFeasible_of_isWeightedJCCFeasible`, `ChanceConstrained.lowerPartitionVal_le_weightedJCCVal`, `ChanceConstrained.isLowerPartitionFeasible_of_le`, `ChanceConstrained.lowerPartitionVal_anti`, `ChanceConstrained.isWeightedJCCFeasible_of_isUpperPartitionFeasible`, `ChanceConstrained.weightedJCCVal_le_upperPartitionVal`, `ChanceConstrained.isUpperPartitionFeasible_of_le`, `ChanceConstrained.upperPartitionVal_mono`, `ChanceConstrained.lowerPartitionVal_bot`, `ChanceConstrained.upperPartitionVal_bot`.
- `ChanceConstrained.uniformScenarioWeight`, `ChanceConstrained.isWeightedJCCFeasible_uniform_iff`, `ChanceConstrained.isLowerPartitionFeasible_uniform_iff`, `ChanceConstrained.isLowerPartitionFeasible_uniform_iff_card_feasibleParts`, `ChanceConstrained.isLowerPartitionFeasible_uniform_of_card_parts_le`.
- `ChanceConstrained.exists_le_mem_of_isWeightedJCCFeasible`, `ChanceConstrained.subsetMinCost_quantile_le_weightedJCCVal`, `ChanceConstrained.le_weightedJCCVal_of_quantile_bound`.

**Sources**: [Ahmed, Luedtke, Song & Xie 2017](https://doi.org/10.1007/s10107-016-1029-z), *Nonanticipative duality, relaxations, and formulations for chance-constrained stochastic programs*; [Song & Luedtke 2015](https://doi.org/10.1137/140967337), *An Adaptive Partition-Based Approach for Solving Two-Stage Stochastic Programs with Fixed Recourse*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*


### Nontrivial `Fin 3` Witnesses for Scenario-Partitioned Chance-Constrained Programming

`PaperLib.Optimization.ChanceConstrained.PartitionWitnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ChanceConstrained/PartitionWitnesses.lean) · 10 public theorems · 3 definitions · 364 lines

Concrete `Fin 3` and `ℝ` witnesses exercising the chance-constrained and scenario-partitioned feasibility predicates, strict approximation hierarchy, and sharpness of weight nonnegativity from `PaperLib.Optimization.ChanceConstrained.Partition`:

1. `ChanceConstrained.finThreeSplitPartition` (`{{0}, {1, 2}}`).
2. Positive and negative witnesses for `ChanceConstrained.IsWeightedJCCFeasible`, `ChanceConstrained.IsLowerPartitionFeasible`, and `ChanceConstrained.IsUpperPartitionFeasible`.
3. Strict value hierarchy witness `lowerPartitionVal < weightedJCCVal < upperPartitionVal` (`1 < 2 < 3`).
4. Sharpness counterexample showing that dropping `∀ s, 0 ≤ p s` invalidates both `IsWeightedJCCFeasible → IsLowerPartitionFeasible` and `lowerPartitionVal ≤ weightedJCCVal`, even when `∑ s, p s = 1` and `0 ≤ τ ≤ 1`.

**Main declarations**

- `ChanceConstrained.finThreeSplitPartition`, `ChanceConstrained.finThreeSplitPartition_def`, `ChanceConstrained.parts_finThreeSplitPartition`.
- `ChanceConstrained.exists_isWeightedJCCFeasible_fin_three`, `ChanceConstrained.exists_not_isWeightedJCCFeasible_fin_three`.
- `ChanceConstrained.exists_isLowerPartitionFeasible_fin_three`, `ChanceConstrained.exists_not_isLowerPartitionFeasible_fin_three`.
- `ChanceConstrained.exists_isUpperPartitionFeasible_fin_three`, `ChanceConstrained.exists_not_isUpperPartitionFeasible_fin_three`.
- `ChanceConstrained.exists_strict_partition_hierarchy_fin_three`.
- `ChanceConstrained.exists_signed_weight_not_lowerPartitionFeasible_fin_three`.

**Sources**: [Ahmed, Luedtke, Song & Xie 2017](https://doi.org/10.1007/s10107-016-1029-z), *Nonanticipative duality, relaxations, and formulations for chance-constrained stochastic programs*; [Song & Luedtke 2015](https://doi.org/10.1137/140967337), *An Adaptive Partition-Based Approach for Solving Two-Stage Stochastic Programs with Fixed Recourse*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*


### Perturbed Risk Levels and Relative Variation Distance

`PaperLib.Optimization.ChanceConstrained.PerturbedRiskLevel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ChanceConstrained/PerturbedRiskLevel.lean) · 64 public theorems · 8 definitions · 1,378 lines

Reusable theory for distributionally robust chance-constrained optimization via **perturbed risk levels** (PRLs) and the **relative variation distance** (RVD):

1. **Violation events and violation probabilities**: `ChanceConstrained.violationEvent` and `ChanceConstrained.violationProb`, together with measurability, `[0, 1]` bounds, and the equivalence with `ChanceConstrained.IsMeasureJCCFeasible` for single-constraint JCCs (`Fin 1`).
2. **Perturbed risk levels (PRLs)**: `ChanceConstrained.prlSet`, `ChanceConstrained.perturbedRiskLevel`, and `ChanceConstrained.IsPerturbedRiskLevel`, with boundedness, zero/one membership, worst-case probability supremum bounds, and monotonicity.
3. **Relative variation distance (RVD)**: `ChanceConstrained.rvd`, domination characterizations (`ChanceConstrained.rvd_le_iff`, `ChanceConstrained.rvd_le_ofReal_iff`), absolute-continuity characterization, exact Radon–Nikodym essential-supremum formula, bridge to `InformationTheory.maxDiv` (`ChanceConstrained.rvd_eq_exp_maxDiv`), positive definiteness on probability measures (`ChanceConstrained.rvd_eq_one_iff`), density/differential formulas (`ChanceConstrained.rvd_withDensity_eq_essSup`, `ChanceConstrained.rvd_withDensity_eq_iSup_of_continuous`), and countable discrete formula.
4. **RVD ambiguity ball and exact PRL**: `ChanceConstrained.rvdAmbiguityBall`, membership and domination bounds, admissibility of `ε ↦ ε / M` (`ChanceConstrained.isPerturbedRiskLevel_rvd`), and exact optimality (`ChanceConstrained.isGreatest_prlSet_rvdAmbiguityBall` for atomless standard Borel probability measures, `ChanceConstrained.isGreatest_prlSet_rvdAmbiguityBall_of_nonAtomic` on general non-atomic probability spaces, and `ChanceConstrained.isGreatest_prlSet_one` at `ε = 1`).
5. **Distributionally robust violation & randomized guarantees**: one-level / DRJCC feasibility transfer (`ChanceConstrained.violationProb_le_of_isPerturbedRiskLevel`, `ChanceConstrained.isDRJCCFeasible_of_isMeasureJCCFeasible_prl`), two-level finite-sample tail probability transfer (`ChanceConstrained.prob_violationProb_gt_le_of_isPerturbedRiskLevel`), layer-cake expectation bound (`ChanceConstrained.integral_le_intervalIntegral_of_measureReal_gt_le`, `ChanceConstrained.expectedViolationProb_le_integral`), and integration-by-parts moment bound (`ChanceConstrained.intervalIntegral_eq_add_integral_mul_deriv`, `ChanceConstrained.expectedViolationProb_le_add_integral_deriv`).

**Main declarations**

- `ChanceConstrained.violationEvent`, `ChanceConstrained.violationProb`, `ChanceConstrained.violationProb_le_iff_isMeasureJCCFeasible`.
- `ChanceConstrained.prlSet`, `ChanceConstrained.perturbedRiskLevel`, `ChanceConstrained.IsPerturbedRiskLevel`, `ChanceConstrained.isGreatest_prlSet_one`.
- `ChanceConstrained.rvd`, `ChanceConstrained.rvd_le_iff`, `ChanceConstrained.rvd_le_ofReal_iff`, `ChanceConstrained.rvd_eq_essSup_rnDeriv`, `ChanceConstrained.rvd_eq_exp_maxDiv`, `ChanceConstrained.rvd_eq_one_iff`, `ChanceConstrained.rvd_withDensity_le_of_forall_div_le`, `ChanceConstrained.rvd_withDensity_eq_essSup`, `ChanceConstrained.rvd_withDensity_eq_iSup_of_continuous`, `ChanceConstrained.rvd_eq_iSup_of_countable`.
- `ChanceConstrained.rvdAmbiguityBall`, `ChanceConstrained.isPerturbedRiskLevel_rvd`, `ChanceConstrained.isGreatest_prlSet_rvdAmbiguityBall`, `ChanceConstrained.perturbedRiskLevel_rvdAmbiguityBall`, `ChanceConstrained.isGreatest_prlSet_rvdAmbiguityBall_of_nonAtomic`.
- `ChanceConstrained.violationProb_le_of_isPerturbedRiskLevel`, `ChanceConstrained.isDRJCCFeasible_of_isMeasureJCCFeasible_prl`, `ChanceConstrained.prob_violationProb_gt_le_of_isPerturbedRiskLevel`, `ChanceConstrained.integral_le_intervalIntegral_of_measureReal_gt_le`, `ChanceConstrained.expectedViolationProb_le_integral`, `ChanceConstrained.intervalIntegral_eq_add_integral_mul_deriv`, `ChanceConstrained.expectedViolationProb_le_add_integral_deriv`.

**Sources**: [Mohajerin Esfahani, Sutter & Lygeros 2015](https://doi.org/10.1109/tac.2014.2330702), *Performance Bounds for the Scenario Approach and an Extension to a Class of Non-Convex Programs*; [Calafiore & Fagiano 2013](https://doi.org/10.1109/tac.2012.2203054), *Robust Model Predictive Control via Scenario Optimization*; [Campi & Garatti 2018](https://doi.org/10.1137/1.9781611975444), *Introduction to the Scenario Approach*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*


### Rectangular Scenario Bounding Boxes and Margellos–Goulart–Lygeros Sample Bounds

`PaperLib.Optimization.ChanceConstrained.RectangularScenario` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ChanceConstrained/RectangularScenario.lean) · 42 public theorems · 9 definitions · 1,414 lines

This file develops the rectangular scenario bounding-box method in chance-constrained optimization (Margellos, Goulart, and Lygeros, *IEEE Trans. Automat. Control* 59(8):2258–2263, 2014; Alamo, Tempo, and Luque, *Proc. Amer. Control Conf.*, 2010):

1. **Hyperrectangle vertices and convex-hull representation**: `ChanceConstrained.boxVertex` parametrizes the `2 ^ |ι|` extreme vertices of `Set.Icc lower upper` in `ι → ℝ` via Boolean masks `v : ι → Bool`. Whenever `lower ≤ upper`, `Set.Icc lower upper` equals `convexHull ℝ (Set.range (boxVertex lower upper))`, yielding exact equivalence between robust constraint satisfaction over `Set.Icc lower upper` and finite verification at all `2 ^ |ι|` vertices for convex-in-`ξ` constraints and affine recourse systems `A *ᵥ (z + Z *ᵥ ξ) ≤ b`.
2. **Sample bounding box**: `ChanceConstrained.sampleBoxLower`, `ChanceConstrained.sampleBoxUpper`, and `ChanceConstrained.sampleBoundingBox` construct the coordinatewise minimal enclosing hyperrectangle of `N` sample draws (`0 < N`), with sample membership, minimal-enclosure optimality, Borel measurability, and measurability of probability coverage `ω ↦ P.real (sampleBoundingBox hN ω)`.
3. **Margellos–Goulart–Lygeros sample bound and confidence guarantees**: `ChanceConstrained.margellosSampleBound` encodes `⌈(1 / η) * (e / (e - 1)) * (2 * p - 1 + log (1 / β))⌉₊`. Via Alamo–Tempo–Luque Chernoff bounding of the binomial tail and an elementary sequential lexicographic peeling argument with independent uniform tie-breaking, any probability measure `P` on `ι → ℝ` satisfies `(P^N).real {ω | P.real (sampleBoundingBox hN ω) < 1 - η} ≤ β`, giving confidence `1 - β` for joint chance constraints enforced at the `2 ^ |ι|` sample-box vertices.
4. **Concrete examples and sharpness**: two-dimensional (`Fin 2 → ℝ`) affine recourse verification, failure of vertex equivalence without convexity in `ξ`, and zero coverage for single-sample (`N = 1`) bounding boxes under atomless product laws.

**Main declarations**

- `ChanceConstrained.boxVertex`, `ChanceConstrained.mem_convexHull_range_boxVertex`, `ChanceConstrained.convexHull_range_boxVertex`, `ChanceConstrained.forall_mem_Icc_le_iff_forall_boxVertex`, `ChanceConstrained.forall_mem_Icc_jointSatisfied_iff_forall_boxVertex`, `ChanceConstrained.forall_mem_Icc_mulVec_affine_le_iff_forall_boxVertex`, `ChanceConstrained.isMeasureJCCFeasible_of_boxVertex`, `ChanceConstrained.measureReal_mulVec_affine_ge_of_boxVertex`.
- `ChanceConstrained.sampleBoxLower`, `ChanceConstrained.sampleBoxUpper`, `ChanceConstrained.sampleBoundingBox`, `ChanceConstrained.sampleBoxLower_le_sampleBoxUpper`, `ChanceConstrained.mem_sampleBoundingBox_self`, `ChanceConstrained.sampleBoundingBox_subset_Icc_iff`, `ChanceConstrained.measurableSet_sampleBoundingBox`, `ChanceConstrained.measurable_measureReal_sampleBoundingBox`.
- `ChanceConstrained.margellosSampleBound`, `ChanceConstrained.two_mul_le_margellosSampleBound`, `ChanceConstrained.pos_of_margellosSampleBound`, `ChanceConstrained.binomialTail_le_of_margellosSampleBound`, `ChanceConstrained.measureReal_sampleBoundingBox_lt_le_binomialTail`, `ChanceConstrained.measureReal_sampleBoundingBox_lt_le_beta`, `ChanceConstrained.measureReal_sampleBoundingBox_ge_one_sub_beta`, `ChanceConstrained.measureReal_isMeasureJCCFeasible_of_sampleBoxVertex_ge_one_sub_beta`, `ChanceConstrained.measureReal_mulVec_affine_of_sampleBoxVertex_ge_one_sub_beta`.

**Sources**: [Alamo, Tempo & Camacho 2009](https://doi.org/10.1109/tac.2009.2031207), *Randomized Strategies for Probabilistic Solutions of Uncertain Feasibility and Optimization Problems*; [Campi & Garatti 2008](https://doi.org/10.1137/07069821x), *The Exact Feasibility of Randomized Solutions of Uncertain Convex Programs*; [Campi & Garatti 2018](https://doi.org/10.1137/1.9781611975444), *Introduction to the Scenario Approach*; [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*


### Sample-Based Concentration Bounds, Replications, and Penalty Reformulations

`PaperLib.Optimization.ChanceConstrained.SampleBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ChanceConstrained/SampleBounds.lean) · 57 public theorems · 6 definitions · 909 lines

Reusable probability and optimization infrastructure for sample-based joint chance-constrained programming (JCC) under standard Lean axioms:

1. **Hoeffding concentration for empirical JCC rates (Luedtke–Ahmed 2008)**: upper- and lower-tail exponential concentration bounds for `ChanceConstrained.sampleJCCViolationRate`, lower-bound feasibility probability under conservative risk budgets `γ ≤ γHat`, explicit sample-size thresholds `ChanceConstrained.luedtkeAhmedLowerSampleBound` and `ChanceConstrained.luedtkeAhmedLowerSampleSize`, bad-decision tail bounds under `γHat ≤ γ`, and finite-decision sample average approximation (SAA) union-bound and `Filter.Tendsto` convergence.
2. **$M$-replication lower-bound confidence amplification**: deterministic optimal-value lower bound over sampled feasible decisions, independent $M$-replication union amplification from `1 - δ` to `1 - δ ^ M`, and confidence amplification for the minimum of $M$ replication estimators.
3. **$L^1$ hinge penalty reformulation and cardinality equivalence**: signed violation-split feasibility `ChanceConstrained.IsViolationSplit`, canonical tight violation and surplus slacks `ChanceConstrained.tightViolationSlack` and `ChanceConstrained.tightSurplusSlack`, minimality and complementarity characterizations, bridges to `ChanceConstrained.sampleJCCRate` and `ChanceConstrained.sampleJCCViolationRate`, exact ceiling/floor cardinality equivalence, and Lagrange penalty monotonicity.
4. **Binomial normal-quantile upper bound**: `ChanceConstrained.binomialNormalUpperBound`, closed form via `Real.erfInv`, conservative dominance, worst-case variance bound, anti-monotonicity in sample size `N` and risk level `δ`, and boundary evaluations at `0` and `1`.
5. **Penalty-sign sharpness**: a negative-penalty counterexample showing that objective monotonicity reverses when `α < 0`.

**Main declarations**

- **Hoeffding & SAA**: `ChanceConstrained.measureReal_sampleJCCViolationRate_ge_le`, `ChanceConstrained.measureReal_sampleJCCViolationRate_le_le`, `ChanceConstrained.le_measureReal_isSampleJCCFeasible`, `ChanceConstrained.luedtkeAhmedLowerSampleBound`, `ChanceConstrained.luedtkeAhmedLowerSampleSize`, `ChanceConstrained.exp_neg_two_mul_le_of_luedtkeAhmedLowerSampleSize_le`, `ChanceConstrained.one_sub_le_measureReal_isSampleJCCFeasible_of_sampleSize`, `ChanceConstrained.measureReal_isSampleJCCFeasible_le_of_not_isMeasureJCCFeasible`, `ChanceConstrained.measureReal_exists_bad_isSampleJCCFeasible_le`, `ChanceConstrained.tendsto_measureReal_forall_isSampleJCCFeasible_implies`.
- **$M$-replication**: `ChanceConstrained.sInf_image_isSampleJCCFeasible_le`, `ChanceConstrained.one_sub_pow_le_measureReal_iUnion`, `ChanceConstrained.one_sub_le_measureReal_iUnion`, `ChanceConstrained.one_sub_pow_le_measureReal_inf'_le`, `ChanceConstrained.one_sub_le_measureReal_inf'_le`.
- **$L^1$ hinge & cardinality**: `ChanceConstrained.IsViolationSplit`, `ChanceConstrained.tightViolationSlack`, `ChanceConstrained.tightSurplusSlack`, `ChanceConstrained.isViolationSplit_tight`, `ChanceConstrained.sum_tightViolationSlack_le_of_isViolationSplit`, `ChanceConstrained.eq_tightViolationSlack_of_isViolationSplit_of_mul_eq_zero`, `ChanceConstrained.sampleJCCRate_fin_one_eq_card_div`, `ChanceConstrained.sampleJCCViolationRate_fin_one_eq_card_div`, `ChanceConstrained.ceil_one_sub_mul_le_card_iff_card_compl_le_floor_mul`, `ChanceConstrained.isSampleJCCFeasible_fin_one_iff_ceil_card_le`, `ChanceConstrained.isSampleJCCFeasible_fin_one_iff_card_le_floor`, `ChanceConstrained.penalty_sum_anti_and_obj_mono`.
- **Binomial normal bound & sharpness**: `ChanceConstrained.binomialNormalUpperBound`, `ChanceConstrained.binomialNormalUpperBound_eq_erfInv`, `ChanceConstrained.le_binomialNormalUpperBound`, `ChanceConstrained.binomialNormalUpperBound_le_worstCase`, `ChanceConstrained.binomialNormalUpperBound_anti_sampleSize`, `ChanceConstrained.binomialNormalUpperBound_anti_delta`, `ChanceConstrained.binomialNormalUpperBound_zero`, `ChanceConstrained.binomialNormalUpperBound_one`, `ChanceConstrained.exists_negative_penalty_reverses_obj_mono`.

**Sources**: [Luedtke & Ahmed 2008](https://doi.org/10.1137/070702928), *A Sample Approximation Approach for Optimization with Probabilistic Constraints*; [Pagnoncelli, Ahmed & Shapiro 2009](https://doi.org/10.1007/s10957-009-9523-6), *Sample Average Approximation Method for Chance Constrained Programming: Theory and Applications*; [Hoeffding 1963](https://doi.org/10.1080/01621459.1963.10500830), *Probability Inequalities for Sums of Bounded Random Variables*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Prékopa 1995](https://doi.org/10.1007/978-94-017-3087-7), *Stochastic Programming*


### Convex Scenario Approach and Distributionally Robust RVD Guarantees

`PaperLib.Optimization.ChanceConstrained.ScenarioApproach` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ChanceConstrained/ScenarioApproach.lean) · 10 public theorems · 2 definitions · 1,129 lines

Reusable theory for the **convex scenario approach** (Calafiore–Campi; Campi–Garatti) and its distributionally robust extensions under the **relative variation distance** (RVD), building on `PaperLib.Optimization.ChanceConstrained.ScenarioSubproblem` and `PaperLib.Optimization.ChanceConstrained.ScenarioBetaMeasure`:

1. **Measurability and product-measure subset factorization**: `ChanceConstrained.measurable_subsample`, `ChanceConstrained.measurableSet_violationEvent_scenarioSolution`, and `ChanceConstrained.measurable_violationProb_scenarioSolution`, plus binomial-moment pushforward identities feeding `ChanceConstrained.scenario_measure_tail_bound`.
2. **Finite-sample scenario guarantees and RVD bounds**: unconditional leave-one-out expected violation bound `ChanceConstrained.expectedViolationProb_scenario_le_div`, exact binomial-tail probability bound `ChanceConstrained.prob_violationProb_gt_le_scenarioTailBound`, and two-level and one-level distributionally robust RVD guarantees `ChanceConstrained.prob_violationProb_gt_le_scenarioTailBound_rvd` and `ChanceConstrained.expectedViolationProb_scenario_le_rvd`.
3. **Non-degenerate continuous witness**: `ChanceConstrained.exists_nonDegenerate_scenario_witness`, instantiating all hypotheses simultaneously on `[0, ∞)` under the uniform distribution on `[0, 1]` and verifying exact attainment of `scenarioTailBound 2 1 (1 / 2) = 1 / 4`.

**Main declarations**

- `ChanceConstrained.measurable_subsample`, `ChanceConstrained.measurableSet_violationEvent_scenarioSolution`, `ChanceConstrained.measurable_violationProb_scenarioSolution`, `ChanceConstrained.expectedViolationProb_scenario_le_div`, `ChanceConstrained.prob_violationProb_gt_le_scenarioTailBound_of_card_le`, `ChanceConstrained.prob_violationProb_gt_le_scenarioTailBound`, `ChanceConstrained.prob_violationProb_gt_le_scenarioTailBound_rvd`, `ChanceConstrained.expectedViolationProb_scenario_le_rvd`, `ChanceConstrained.exists_nonDegenerate_scenario_witness`.

**Sources**: [Campi & Garatti 2008](https://doi.org/10.1137/07069821x), *The Exact Feasibility of Randomized Solutions of Uncertain Convex Programs*; [Mohajerin Esfahani, Sutter & Lygeros 2015](https://doi.org/10.1109/tac.2014.2330702), *Performance Bounds for the Scenario Approach and an Extension to a Class of Non-Convex Programs*; [Calafiore & Fagiano 2013](https://doi.org/10.1109/tac.2012.2203054), *Robust Model Predictive Control via Scenario Optimization*; [Campi & Garatti 2018](https://doi.org/10.1137/1.9781611975444), *Introduction to the Scenario Approach*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*


### Scenario-Approach Binomial-Beta Tail and Expected-Violation Identities

`PaperLib.Optimization.ChanceConstrained.ScenarioBetaBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ChanceConstrained/ScenarioBetaBound.lean) · 29 public theorems · 4 definitions · 497 lines

Reusable analytic and combinatorial infrastructure for the scenario-approach binomial tail probability bound, its exact Beta density derivative, first-moment expectations, and relative-variation-distance (RVD) rescaled expected-violation identities:

1. **Binomial PMF polynomial**: `ChanceConstrained.binomPMF`, nonnegativity on `[0, 1]`, unit sum over `{0, ..., N}`, endpoint values at `0` and `1`, and continuity.
2. **Scenario-approach binomial tail bound**: `ChanceConstrained.scenarioTailBound` as the partial binomial sum `∑ i ∈ Finset.range d, binomPMF N i ε`, boundary values at `d = 0`, `ε = 0`, and `ε = 1`, `[0, 1]` range bounds, and continuity.
3. **Scenario-approach Beta density**: `ChanceConstrained.scenarioBetaDensity`, telescoping derivative identity `ChanceConstrained.hasDerivAt_one_sub_scenarioTailBound`, unit mass `ChanceConstrained.integral_scenarioBetaDensity`, first moment `ChanceConstrained.integral_mul_scenarioBetaDensity`, and direct tail integral `ChanceConstrained.integral_scenarioTailBound`.
4. **RVD-rescaled Beta density and expected violation**: `ChanceConstrained.rvdScenarioBetaDensity`, scaling identity, chain-rule derivative `ChanceConstrained.hasDerivAt_one_sub_scenarioTailBound_div`, closed-form RVD Beta first moment `ChanceConstrained.integral_mul_rvdScenarioBetaDensity` via binomial expansion of `(1 - M⁻¹) + M⁻¹ * (1 - ε)`, and combined expected-violation integral `ChanceConstrained.integral_scenarioTailBound_div`.

**Main declarations**

- `ChanceConstrained.binomPMF`, `ChanceConstrained.binomPMF_def`, `ChanceConstrained.binomPMF_nonneg`, `ChanceConstrained.sum_binomPMF_eq_one`, `ChanceConstrained.binomPMF_zero_right`, `ChanceConstrained.binomPMF_one_right`, `ChanceConstrained.continuous_binomPMF`.
- `ChanceConstrained.scenarioTailBound`, `ChanceConstrained.scenarioTailBound_def`, `ChanceConstrained.scenarioTailBound_zero_dim`, `ChanceConstrained.scenarioTailBound_at_zero`, `ChanceConstrained.scenarioTailBound_at_one`, `ChanceConstrained.scenarioTailBound_nonneg`, `ChanceConstrained.scenarioTailBound_le_one`, `ChanceConstrained.continuous_scenarioTailBound`.
- `ChanceConstrained.scenarioBetaDensity`, `ChanceConstrained.scenarioBetaDensity_def`, `ChanceConstrained.scenarioBetaDensity_zero_dim`, `ChanceConstrained.scenarioBetaDensity_nonneg`, `ChanceConstrained.continuous_scenarioBetaDensity`, `ChanceConstrained.hasDerivAt_one_sub_scenarioTailBound`, `ChanceConstrained.integral_scenarioBetaDensity`, `ChanceConstrained.integral_mul_scenarioBetaDensity`, `ChanceConstrained.integral_scenarioTailBound`.
- `ChanceConstrained.rvdScenarioBetaDensity`, `ChanceConstrained.rvdScenarioBetaDensity_def`, `ChanceConstrained.rvdScenarioBetaDensity_zero_dim`, `ChanceConstrained.rvdScenarioBetaDensity_eq_div_mul`, `ChanceConstrained.continuous_rvdScenarioBetaDensity`, `ChanceConstrained.hasDerivAt_one_sub_scenarioTailBound_div`, `ChanceConstrained.integral_mul_rvdScenarioBetaDensity`, `ChanceConstrained.integral_scenarioTailBound_div`, `ChanceConstrained.scenarioBetaBound_witness_two_one_two`.

**Sources**: [Campi & Garatti 2008](https://doi.org/10.1137/07069821x), *The Exact Feasibility of Randomized Solutions of Uncertain Convex Programs*; [Campi & Garatti 2018](https://doi.org/10.1007/s10107-016-1056-9), *Wait-and-judge scenario optimization*; [Campi & Garatti 2018](https://doi.org/10.1137/1.9781611975444), *Introduction to the Scenario Approach*


### Moment-Uniqueness Beta-Tail Inequality for Scenario Measures

`PaperLib.Optimization.ChanceConstrained.ScenarioBetaMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ChanceConstrained/ScenarioBetaMeasure.lean) · 1 public theorems · 0 definitions · 859 lines

Reusable analytic-measure infrastructure proving the binomial-tail lower bound `ChanceConstrained.scenario_measure_tail_bound` for any family of finite measures on `ℝ` satisfying the binomial-moment normalization.

**Main declarations**

- `ChanceConstrained.scenario_measure_tail_bound`.

**Sources**: [Campi & Garatti 2008](https://doi.org/10.1137/07069821x), *The Exact Feasibility of Randomized Solutions of Uncertain Convex Programs*; [Campi & Garatti 2018](https://doi.org/10.1137/1.9781611975444), *Introduction to the Scenario Approach*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*


### Iterative Support-Discarding Cascade in Scenario Optimization

`PaperLib.Optimization.ChanceConstrained.ScenarioCascade` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ChanceConstrained/ScenarioCascade.lean) · 70 public theorems · 15 definitions · 1,461 lines

Reusable theory for **iterative support-discarding cascades** in fully-supported non-degenerate scenario optimization (Romao, Papachristodoulou, and Margellos, *On the exact feasibility of convex scenario programs with discarded constraints*, IEEE Trans. Autom. Control 68(4), 1986–2001, 2023):

1. **Subproblem support constraints and iterative cascade**: `supportConstraintsOn`, `cascadeKeptFrom`, `cascadeKept`, `cascadeSupportFrom`, `cascadeSupport`, `cascadeSolutionFrom`, `cascadeSolution`, `cascadeDiscarded`, `cascadeTotalSupport`, `cascadeCombinedViolationEvent`, `cascadeCombinedViolationProb`, and `IsScenarioFullySupported`.
2. **Deterministic cascade factorization**: `cascadeTotalSupport_eq_iff` and stage-wise support, solution, and violation-probability invariance.
3. **Moment-uniqueness Beta identity and Beta density bridge**: `measureReal_Icc_eq_pow_of_binom_moments`, `eq_withDensity_pow_of_binom_moments`, `binom_integral_Icc_eq_one_sub_scenarioTailBound_of_binom_moments`, and `betaPDFReal_nat_eq_scenarioBetaDensity`.
4. **Exact finite-sample Beta law and violation guarantees**: `aemeasurable_cascadeSolution_of_measurable_scenarioSolution`, `measurable_cascadeSolution_of_measurable_scenarioSolution`, `prob_cascadeCombinedViolationProb_le_eq`, `prob_cascadeViolationProb_le_ge`, `prob_cascadeViolationProb_le_eq_of_nested`, `map_cascadeCombinedViolationProb_eq_beta`, and `map_cascadeViolationProb_eq_beta_of_nested`.

**Public declarations** (extracted from source; the module docstring lists none)

`supportConstraintsOn`, `supportConstraintsOn_def`, `supportConstraintsOn_subset`, `supportConstraintsOn_univ`, `supportConstraintsOn_comp_eq`, `supportConstraintsOn_eq_image_subsample`, `card_supportConstraintsOn_eq_subsample`, `cascadeKeptFrom`, `cascadeKeptFrom_zero`, `cascadeKeptFrom_succ`, `cascadeKeptFrom_antitone`, `cascadeKeptFrom_subset`, `cascadeKeptFrom_comp_eq`, `cascadeKept`, `cascadeKept_def`, `cascadeKept_zero`, `cascadeKept_succ`, `cascadeKept_antitone`, `cascadeKeptFrom_eq_image_subsample`, `cascadeSupportFrom`, `cascadeSupportFrom_def`, `cascadeSupportFrom_subset_kept`, `cascadeSupportFrom_subset`, `cascadeSupportFrom_comp_eq`, `disjoint_cascadeSupportFrom`, `cascadeSupport`, `cascadeSupport_def`, `cascadeSupport_subset_kept`, `disjoint_cascadeSupport`, `cascadeSupportFrom_eq_image_subsample`, `cascadeSolutionFrom`, `cascadeSolutionFrom_def`, `cascadeSolutionFrom_comp_eq`, `cascadeSolution`, `cascadeSolution_def`, `cascadeSolution_zero`, `cascadeSolutionFrom_eq_subsample`, `cascadeDiscarded`, `cascadeDiscarded_def`, `cascadeDiscarded_zero` …

**Sources**: [Romao, Papachristodoulou & Margellos 2023](https://doi.org/10.1109/tac.2022.3165320), *On the Exact Feasibility of Convex Scenario Programs With Discarded Constraints*; [Campi & Garatti 2011](https://doi.org/10.1007/s10957-010-9754-6), *A Sampling-and-Discarding Approach to Chance-Constrained Optimization: Feasibility and Optimality*; [Campi & Garatti 2018](https://doi.org/10.1007/s10107-016-1056-9), *Wait-and-judge scenario optimization*; [Campi & Garatti 2018](https://doi.org/10.1137/1.9781611975444), *Introduction to the Scenario Approach*


### Scenario Optimization Subproblems, Radon Support Bound, and Non-Degeneracy

`PaperLib.Optimization.ChanceConstrained.ScenarioSubproblem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ChanceConstrained/ScenarioSubproblem.lean) · 34 public theorems · 7 definitions · 641 lines

Flags: 1 formalization caveat

Reusable structural theory for convex scenario subproblems, support constraints, Radon's theorem cardinality bound, and Campi–Garatti non-degeneracy:

1. **Scenario subproblems, unique minimizers, and support constraints**: `ChanceConstrained.scenarioFeasibleSet`, `ChanceConstrained.IsScenarioUniqueMinimizer`, `ChanceConstrained.scenarioSolution`, `ChanceConstrained.supportConstraints`, `ChanceConstrained.subsample`, and `ChanceConstrained.activeSupportEvent`, together with convexity, monotonicity, reindexing invariance, and active-constraint characterizations.
2. **Radon support-cardinality bound**: `ChanceConstrained.card_le_finrank_of_forall_erase_cost_lt`, `ChanceConstrained.card_supportConstraints_le_finrank`, and `ChanceConstrained.exists_subset_card_eq_finrank_isScenarioUniqueMinimizer`, proved on arbitrary finite-dimensional real vector spaces via Radon's theorem (`Convex.radon_partition`).
3. **Campi–Garatti non-degeneracy and support factorization**: `ChanceConstrained.IsScenarioNonDegenerate` and the exact support-set characterization `ChanceConstrained.supportConstraints_eq_iff_of_nonDegenerate`.

**Main declarations**

- `ChanceConstrained.scenarioFeasibleSet`, `ChanceConstrained.convex_scenarioFeasibleSet`, `ChanceConstrained.IsScenarioUniqueMinimizer`, `ChanceConstrained.scenarioSolution`, `ChanceConstrained.supportConstraints`, `ChanceConstrained.subsample`, `ChanceConstrained.activeSupportEvent`, `ChanceConstrained.supportConstraints_eq_univ_iff_mem_activeSupportEvent`.
- `ChanceConstrained.card_le_finrank_of_forall_erase_cost_lt`, `ChanceConstrained.card_supportConstraints_le_finrank`, `ChanceConstrained.exists_subset_card_eq_finrank_isScenarioUniqueMinimizer`.
- `ChanceConstrained.IsScenarioNonDegenerate`, `ChanceConstrained.supportConstraints_eq_iff_of_nonDegenerate`.

**Sources**: [Campi & Garatti 2008](https://doi.org/10.1137/07069821x), *The Exact Feasibility of Randomized Solutions of Uncertain Convex Programs*; [Campi & Garatti 2018](https://doi.org/10.1007/s10107-016-1056-9), *Wait-and-judge scenario optimization*; [Campi & Garatti 2018](https://doi.org/10.1137/1.9781611975444), *Introduction to the Scenario Approach*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*


### Aggregate Pushforward Comparison and Boundary-Alignment Equality for Trimmings Sets

`PaperLib.Optimization.ChanceConstrained.TrimmingAggregate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ChanceConstrained/TrimmingAggregate.lean) · 12 public theorems · 5 definitions · 1,001 lines

Reusable theory for coordinatewise aggregate pushforwards of trimmings-based 1-Wasserstein ambiguity sets in `ChanceConstrained`:

1. **Aggregate coordinate map**: `ChanceConstrained.aggCoordMap` with continuity, measurability, and `1`-Lipschitzness.
2. **Aggregate pushforward comparison and boundary-alignment equality**: `ChanceConstrained.map_aggCoordMap_mem_trimmingsWassersteinBall`, `ChanceConstrained.minTransportBudget_aggCoordMap_le`, `ChanceConstrained.sSup_integral_aggCoordMap_le`, `ChanceConstrained.minTransportBudget_aggCoordMap_eq_of_aligned`, `ChanceConstrained.trimmingsWassersteinBall_agg_eq_map_of_aligned`, and `ChanceConstrained.sSup_integral_aggCoordMap_eq_of_aligned`.
3. **Non-vacuity and strict-gap counterexample witness**: `ChanceConstrained.trimmings_aggregate_strict_gap_witness`.

**Main declarations**

- `ChanceConstrained.aggCoordMap`, `ChanceConstrained.aggCoordMap_def`, `ChanceConstrained.aggCoordMap_apply`, `ChanceConstrained.continuous_aggCoordMap`, `ChanceConstrained.measurable_aggCoordMap`, `ChanceConstrained.lipschitzWith_aggCoordMap`.
- `ChanceConstrained.map_aggCoordMap_mem_trimmingsWassersteinBall`, `ChanceConstrained.minTransportBudget_aggCoordMap_le`, `ChanceConstrained.sSup_integral_aggCoordMap_le`, `ChanceConstrained.minTransportBudget_aggCoordMap_eq_of_aligned`, `ChanceConstrained.trimmingsWassersteinBall_agg_eq_map_of_aligned`, `ChanceConstrained.sSup_integral_aggCoordMap_eq_of_aligned`, `ChanceConstrained.trimmings_aggregate_strict_gap_witness`.

**Sources**: [Álvarez-Esteban, del Barrio, Cuesta-Albertos & Matrán 2008](https://doi.org/10.1198/016214508000000274), *Trimmed Comparison of Distributions*; [Mohajerin Esfahani & Kuhn 2015](https://doi.org/10.1007/s10107-017-1172-1), *Data-Driven Distributionally Robust Optimization Using the Wasserstein Metric: Performance Guarantees and Tractable Reformulations*; [Villani 2013](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport: Old and New*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*


### Minimum Transportation Budget and Trimmings-Based 1-Wasserstein Ambiguity Sets

`PaperLib.Optimization.ChanceConstrained.TrimmingAmbiguity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ChanceConstrained/TrimmingAmbiguity.lean) · 24 public theorems · 4 definitions · 903 lines

Flags: 1 formalization caveat

Reusable optimization and optimal-transport infrastructure for minimum transportation budgets and trimmings-based 1-Wasserstein distributionally robust ambiguity sets built on `PaperLib.Optimization.ChanceConstrained.EmpiricalTrimming`:

1. **Minimum transportation budget**: sorted-order greedy weights `ChanceConstrained.minTransportWeights`, closed-form budget formula `ChanceConstrained.minTransportBudgetFormula` (with explicit floor expansion and greedy optimality), optimization infimum `ChanceConstrained.minTransportBudget`, exact equality `ChanceConstrained.minTransportBudget_eq_formula` via Kantorovich–Rubinstein weak duality, and attainment `ChanceConstrained.exists_optimal_minTransportBudget` on proper spaces.
2. **Trimmings-based 1-Wasserstein ambiguity sets**: `ChanceConstrained.trimmingsWassersteinBall` with monotonicity in radius and support, antitonicity in `α`, collapse to `ChanceConstrained.empiricalWassersteinBall` at `α = 1`, exact nonemptiness threshold `ChanceConstrained.trimmingsWassersteinBall_nonempty_iff`, convex-combination closure, and weak compactness `ChanceConstrained.isCompact_trimmingsWassersteinBall_probabilityMeasure` on Polish Borel metric spaces with compact support.
3. **Non-vacuity and sharpness witnesses**: concrete `N = 3, α = 1 / 2` witnesses on `ℝ` for the minimum transportation budget, emptiness below budget, nonemptiness at and above budget, and strict enlargement over `ChanceConstrained.empiricalWassersteinBall`.

**Main declarations**

- `ChanceConstrained.minTransportWeights`, `ChanceConstrained.minTransportWeights_def`, `ChanceConstrained.minTransportWeights_nonneg`, `ChanceConstrained.isEmpiricalTrimmingWeights_minTransportWeights`, `ChanceConstrained.minTransportBudgetFormula`, `ChanceConstrained.minTransportBudgetFormula_def`, `ChanceConstrained.minTransportBudgetFormula_nonneg`, `ChanceConstrained.minTransportBudgetFormula_eq_add`, `ChanceConstrained.minTransportBudgetFormula_one`, `ChanceConstrained.minTransportBudgetFormula_le_sum_mul_infDist`, `ChanceConstrained.minTransportBudget`, `ChanceConstrained.minTransportBudget_def`, `ChanceConstrained.minTransportBudget_nonneg`, `ChanceConstrained.minTransportBudget_eq_formula`, `ChanceConstrained.exists_optimal_minTransportBudget`.
- `ChanceConstrained.trimmingsWassersteinBall`, `ChanceConstrained.trimmingsWassersteinBall_def`, `ChanceConstrained.mem_trimmingsWassersteinBall_iff`, `ChanceConstrained.trimmingsWassersteinBall_mono_radius`, `ChanceConstrained.trimmingsWassersteinBall_mono_support`, `ChanceConstrained.trimmingsWassersteinBall_antitone_alpha`, `ChanceConstrained.trimmingsWassersteinBall_one_eq_empiricalWassersteinBall`, `ChanceConstrained.trimmingsWassersteinBall_nonempty_iff`, `ChanceConstrained.convex_trimmingsWassersteinBall`, `ChanceConstrained.isCompact_trimmingsWassersteinBall_probabilityMeasure`.
- `ChanceConstrained.minTransportBudget_real_fin3_witness`, `ChanceConstrained.trimmingsWassersteinBall_real_fin3_empty_lt`, `ChanceConstrained.dirac_three_mem_trimmingsWassersteinBall_real_fin3`.

**Sources**: [Álvarez-Esteban, del Barrio, Cuesta-Albertos & Matrán 2008](https://doi.org/10.1198/016214508000000274), *Trimmed Comparison of Distributions*; [Mohajerin Esfahani & Kuhn 2015](https://doi.org/10.1007/s10107-017-1172-1), *Data-Driven Distributionally Robust Optimization Using the Wasserstein Metric: Performance Guarantees and Tractable Reformulations*; [Gordaliza 1991](https://doi.org/10.1016/0021-9045(91)90072-i), *Best approximations to random variables based on trimming procedures*; [Villani 2013](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport: Old and New*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*


### Support Functions and Exact Finite-LP Duality for Contextual Trimmings Sets

`PaperLib.Optimization.ChanceConstrained.TrimmingDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ChanceConstrained/TrimmingDuality.lean) · 28 public theorems · 12 definitions · 1,331 lines

Flags: 1 formalization caveat

Reusable duality theory for trimmings-based 1-Wasserstein distributionally robust optimization over contextual box supports:

1. **Support function and coordinate box evaluation**: `ChanceConstrained.setSupportFun` with `_def`, lower/upper bound characterizations (`ChanceConstrained.le_setSupportFun_of_mem`, `ChanceConstrained.setSupportFun_le_iff`), and closed-form coordinate box evaluations (`ChanceConstrained.setSupportFun_box`, `ChanceConstrained.setSupportFun_box_eq_posPart`, `ChanceConstrained.setSupportFun_box_eq_abs`).
2. **Exact finite-LP dual for contextual trimmings ambiguity sets**: `ChanceConstrained.IsTrimmingsAffineDualFeasible` and `ChanceConstrained.trimmingsAffineDualObj`, together with unconditional strong duality and simultaneous attainment (`ChanceConstrained.exists_isGreatest_trimmingsWassersteinBall_and_isLeast_dual`, `ChanceConstrained.sSup_integral_max_affine_eq_sInf_dual`) over contextual box supports `{zStar} × ∏ m, [l m, u m]` via a perspective finite LP and `LinearProgramming.exists_isIneqPrimalOptimal_and_isIneqDualOptimal_of_feasible`.
3. **Non-vacuity and sharpness witnesses**: concrete `Fin 2 → ℝ` witnesses for box support evaluation and exact contextual trimmings duality with active dual multipliers.

**Main declarations**

- `ChanceConstrained.setSupportFun`, `ChanceConstrained.setSupportFun_def`, `ChanceConstrained.le_setSupportFun_of_mem`, `ChanceConstrained.setSupportFun_le_iff`, `ChanceConstrained.bddAbove_dotProduct_image_box`, `ChanceConstrained.boxSupportMaximizer`, `ChanceConstrained.boxSupportMaximizer_def`, `ChanceConstrained.boxSupportMaximizer_apply`, `ChanceConstrained.boxSupportMaximizer_mem`, `ChanceConstrained.isGreatest_dotProduct_image_box`, `ChanceConstrained.setSupportFun_box`, `ChanceConstrained.dotProduct_boxSupportMaximizer_eq_setSupportFun`, `ChanceConstrained.setSupportFun_box_eq_posPart`, `ChanceConstrained.setSupportFun_box_eq_abs`.
- `ChanceConstrained.IsTrimmingsAffineDualFeasible`, `ChanceConstrained.isTrimmingsAffineDualFeasible_def`, `ChanceConstrained.isTrimmingsAffineDualFeasible_iff`, `ChanceConstrained.trimmingsAffineDualObj`, `ChanceConstrained.trimmingsAffineDualObj_def`, `ChanceConstrained.trimmingsAffineDualObj_apply`, `ChanceConstrained.exists_isGreatest_trimmingsWassersteinBall_and_isLeast_dual`, `ChanceConstrained.sSup_integral_max_affine_eq_sInf_dual`.
- `ChanceConstrained.setSupportFun_box_fin2_witness`, `ChanceConstrained.trimmings_duality_fin2_witness`.

**Sources**: [Mohajerin Esfahani & Kuhn 2015](https://doi.org/10.1007/s10107-017-1172-1), *Data-Driven Distributionally Robust Optimization Using the Wasserstein Metric: Performance Guarantees and Tractable Reformulations*; [Gao & Kleywegt 2023](https://doi.org/10.1287/moor.2022.1275), *Distributionally Robust Stochastic Optimization with Wasserstein Distance*; [Álvarez-Esteban, del Barrio, Cuesta-Albertos & Matrán 2008](https://doi.org/10.1198/016214508000000274), *Trimmed Comparison of Distributions*; [Villani 2013](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport: Old and New*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Bachem & Kern 1992](https://doi.org/10.1007/978-3-642-58152-6), *Linear Programming Duality*


### Worst-Case CVaR Minimax Exchange and Finite-LP DRJCC Certification for Trimmings Sets

`PaperLib.Optimization.ChanceConstrained.TrimmingMinimax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ChanceConstrained/TrimmingMinimax.lean) · 7 public theorems · 2 definitions · 813 lines

Reusable minimax and chance-constraint certification theory for trimmings-based 1-Wasserstein distributionally robust optimization, building on `PaperLib.Optimization.ChanceConstrained.TrimmingDuality` and `PaperLib.Optimization.ChanceConstrained.WassersteinWorstCase`:

1. **Worst-case CVaR minimax exchange**: Sion minimax exchange over weakly compact trimmings-based Wasserstein balls embedded in `WeakDual ℝ (Ξ →ᵇ ℝ)` (`ChanceConstrained.sSup_rvExpectedShortfall_eq_sInf_cvar`).
2. **Conservative DRJCC implication**: uniform Expected Shortfall `≤ 0` over `ChanceConstrained.trimmingsWassersteinBall` certifies the distributionally robust chance constraint `1 - ε ≤ Q.real {x | φ x.snd ≤ 0}` (`ChanceConstrained.forall_measureReal_le_of_sSup_rvExpectedShortfall_le_zero`).
3. **Combined finite-LP CVaR duality and DRJCC certification**: combining the minimax exchange with exact contextual trimmings LP duality gives the value identity `ChanceConstrained.sSup_rvExpectedShortfall_max_affine_eq_sInf_dual`, the `≤ 0` equivalence `ChanceConstrained.sSup_rvExpectedShortfall_max_affine_le_zero_iff_sInf_dual`, the attained existential LP characterization `ChanceConstrained.sInf_cvar_max_affine_dual_le_zero_iff_exists`, and the end-to-end DRJCC certificate `ChanceConstrained.forall_measureReal_max_affine_le_of_exists_dual_le_zero`.
4. **Non-vacuity and budget-sharpness witness**: concrete `ℝ × PiLp 1 (Fin 2 → ℝ)` witness (`ChanceConstrained.trimmings_cvar_drjcc_fin2_witness`) certifying DRJCC feasibility at `ρ = 1 / 4` where the loss takes strictly positive values on `S`, together with a budget-sharp violation at `ρ = 1 / 2`.

**Main declarations**

- `ChanceConstrained.sSup_rvExpectedShortfall_eq_sInf_cvar`, `ChanceConstrained.forall_measureReal_le_of_sSup_rvExpectedShortfall_le_zero`, `ChanceConstrained.sSup_rvExpectedShortfall_max_affine_eq_sInf_dual`, `ChanceConstrained.sSup_rvExpectedShortfall_max_affine_le_zero_iff_sInf_dual`, `ChanceConstrained.sInf_cvar_max_affine_dual_le_zero_iff_exists`, `ChanceConstrained.forall_measureReal_max_affine_le_of_exists_dual_le_zero`, `ChanceConstrained.trimmings_cvar_drjcc_fin2_witness`.

**Sources**: [Sion 1958](https://doi.org/10.2140/pjm.1958.8.171), *On general minimax theorems*; [Zhu & Fukushima 2009](https://doi.org/10.1287/opre.1080.0684), *Worst-Case Conditional Value-at-Risk with Application to Robust Portfolio Management*; [Mohajerin Esfahani & Kuhn 2015](https://doi.org/10.1007/s10107-017-1172-1), *Data-Driven Distributionally Robust Optimization Using the Wasserstein Metric: Performance Guarantees and Tractable Reformulations*; [Schultz & Tiedemann 2006](https://doi.org/10.1007/s10107-005-0658-4), *Conditional Value-at-Risk in Stochastic Programs with Mixed-Integer Recourse*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Simon 2011](https://doi.org/10.1017/cbo9780511910135), *Convexity*


### Continuous LP Reduction for Univariate Piecewise-Linear Sums over Trimmings Sets

`PaperLib.Optimization.ChanceConstrained.TrimmingUnivariate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ChanceConstrained/TrimmingUnivariate.lean) · 8 public theorems · 4 definitions · 621 lines

Reusable univariate piecewise-linear convexity and continuous linear-programming strong duality for expected sums of maxima of affine functions over trimmings-based 1-Wasserstein ambiguity sets in `ChanceConstrained`:

1. **Univariate piecewise-linear sums**: `ChanceConstrained.sumMaxAffine`, continuity `ChanceConstrained.continuous_sumMaxAffine`, and global convexity `ChanceConstrained.convexOn_sumMaxAffine`.
2. **Continuous dual LP and exact strong duality**: `ChanceConstrained.IsTrimmingsUnivariateDualFeasible` and `ChanceConstrained.trimmingsUnivariateDualObj`, together with simultaneous primal/dual attainment (`ChanceConstrained.exists_isGreatest_integral_sumMaxAffine_and_isLeast_univariateDual`) and sup-inf identity (`ChanceConstrained.sSup_integral_sumMaxAffine_eq_sInf_univariateDual`) over `{zStar} × Set.Icc l u`.

**Main declarations**

- `ChanceConstrained.sumMaxAffine`, `ChanceConstrained.sumMaxAffine_def`, `ChanceConstrained.continuous_sumMaxAffine`, `ChanceConstrained.convexOn_sumMaxAffine`.
- `ChanceConstrained.IsTrimmingsUnivariateDualFeasible`, `ChanceConstrained.isTrimmingsUnivariateDualFeasible_def`, `ChanceConstrained.isTrimmingsUnivariateDualFeasible_iff`, `ChanceConstrained.trimmingsUnivariateDualObj`, `ChanceConstrained.trimmingsUnivariateDualObj_def`, `ChanceConstrained.exists_isGreatest_integral_sumMaxAffine_and_isLeast_univariateDual`, `ChanceConstrained.sSup_integral_sumMaxAffine_eq_sInf_univariateDual`.

**Sources**: [Mohajerin Esfahani & Kuhn 2015](https://doi.org/10.1007/s10107-017-1172-1), *Data-Driven Distributionally Robust Optimization Using the Wasserstein Metric: Performance Guarantees and Tractable Reformulations*; [Gao & Kleywegt 2023](https://doi.org/10.1287/moor.2022.1275), *Distributionally Robust Stochastic Optimization with Wasserstein Distance*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Villani 2013](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport: Old and New*


### Wasserstein Ambiguity Balls and Bi-Affine Dual-Norm Robustification

`PaperLib.Optimization.ChanceConstrained.WassersteinDualNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ChanceConstrained/WassersteinDualNorm.lean) · 53 public theorems · 7 definitions · 753 lines

Foundational definitions and theorems for distributionally robust chance-constrained optimization:

1. **Wasserstein ambiguity balls**: `ChanceConstrained.wassersteinAmbiguityBall` and `ChanceConstrained.empiricalWassersteinBall` built on `TauCeti.wassersteinEDist` and `TauCeti.Probability.empiricalFiniteMeasure`, with radius and support monotonicity, self-membership, nonemptiness, zero-radius singleton collapse on Polish Borel spaces, and nontrivial Dirac/empirical witnesses on `ℝ`.
2. **Closed-ball worst-case robustification**: `ChanceConstrained.ballUpperBound` over `Metric.closedBall` with totalized-`sSup` domain guards, monotonicity in radius, and zero-radius collapse on metric spaces.
3. **Bi-affine evaluation and dual-norm reformulations**: `ChanceConstrained.biaffineEval`, `ChanceConstrained.biaffineDualUpper`, finite-dimensional Hölder inequality `ChanceConstrained.abs_dotProduct_le_piLp_norm_mul` on `PiLp`, exact worst-case perturbations and attainment over `ℓ₁` and `ℓ∞` balls (`ChanceConstrained.worstCasePerturbationL1`, `ChanceConstrained.worstCasePerturbationLInf`), and the linear epigraph reformulation for `ℓ₁ / ℓ∞`.

**Main declarations**

- `ChanceConstrained.wassersteinAmbiguityBall`, `ChanceConstrained.empiricalWassersteinBall`, `ChanceConstrained.wassersteinAmbiguityBall_mono_radius`, `ChanceConstrained.wassersteinAmbiguityBall_mono_support`, `ChanceConstrained.self_mem_wassersteinAmbiguityBall`, `ChanceConstrained.empiricalMeasure_mem_empiricalWassersteinBall`, `ChanceConstrained.empiricalWassersteinBall_nonempty`, `ChanceConstrained.wassersteinAmbiguityBall_zero_eq_singleton`, `ChanceConstrained.empiricalWassersteinBall_zero_eq_singleton`.
- `ChanceConstrained.ballUpperBound`, `ChanceConstrained.le_ballUpperBound_of_mem_closedBall`, `ChanceConstrained.le_ballUpperBound_self`, `ChanceConstrained.ballUpperBound_le_iff`, `ChanceConstrained.ballUpperBound_mono_rho`, `ChanceConstrained.ballUpperBound_zero`.
- `ChanceConstrained.biaffineEval`, `ChanceConstrained.biaffineDualUpper`, `ChanceConstrained.abs_dotProduct_le_piLp_norm_mul`, `ChanceConstrained.biaffineEval_le_biaffineDualUpper`, `ChanceConstrained.biaffineDualUpper_zero`, `ChanceConstrained.biaffineDualUpper_mono_rho`, `ChanceConstrained.biaffineEval_le_biaffineDualUpper_self`.
- `ChanceConstrained.worstCasePerturbationL1`, `ChanceConstrained.dist_toLp_one_worstCasePerturbationL1_le`, `ChanceConstrained.biaffineEval_worstCasePerturbationL1`, `ChanceConstrained.isGreatest_biaffineEval_over_l1Ball`, `ChanceConstrained.ballUpperBound_biaffineEval_l1_eq_top`.
- `ChanceConstrained.worstCasePerturbationLInf`, `ChanceConstrained.dist_toLp_top_worstCasePerturbationLInf_le`, `ChanceConstrained.biaffineEval_worstCasePerturbationLInf`, `ChanceConstrained.isGreatest_biaffineEval_over_lInfBall`, `ChanceConstrained.ballUpperBound_biaffineEval_lInf_eq_one`.
- `ChanceConstrained.biaffineDualUpper_top_le_iff_exists`, `ChanceConstrained.biaffineDualUpper_top_le_iff_exists_forall_abs_le`.

**Sources**: [Mohajerin Esfahani & Kuhn 2015](https://doi.org/10.1007/s10107-017-1172-1), *Data-Driven Distributionally Robust Optimization Using the Wasserstein Metric: Performance Guarantees and Tractable Reformulations*; [Gao & Kleywegt 2023](https://doi.org/10.1287/moor.2022.1275), *Distributionally Robust Stochastic Optimization with Wasserstein Distance*; [Xie 2021](https://doi.org/10.1007/s10107-019-01445-5), *On distributionally robust chance constrained programs with Wasserstein distance*; [Bertsimas, Pachamanova & Sim 2004](https://doi.org/10.1016/j.orl.2003.12.007), *Robust linear optimization under general norms*; [Villani 2013](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport: Old and New*; [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*


### Worst-Case 1-Wasserstein Chance Constraints, Halfspace Distance, and Worst-Case Value-at-Risk

`PaperLib.Optimization.ChanceConstrained.WassersteinWorstCase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ChanceConstrained/WassersteinWorstCase.lean) · 69 public theorems · 16 definitions · 1,473 lines

Flags: 2 formalization caveats

Theory for distributionally robust chance-constrained optimization under the 1-Wasserstein ambiguity ball:

1. **Halfspace distance via dual norm**: `ChanceConstrained.closedHalfspace` and `ChanceConstrained.openHalfspace`, with exact dual-norm formulas `ChanceConstrained.infDist_closedHalfspace_eq`, `ChanceConstrained.infDist_strictHalfspace_eq`, `ChanceConstrained.infDist_lt_halfspace_compl_eq`, and `ChanceConstrained.infDist_le_halfspace_compl_eq` on nontrivial real normed spaces.
2. **Worst-case Value-at-Risk and suprema equivalence**: `ChanceConstrained.varLevelSet`, `ChanceConstrained.wcVarLevelSet`, and `ChanceConstrained.wcVaR`, together with the intersection identity `ChanceConstrained.wcVarLevelSet_eq_iInter_varLevelSet`, bridge to `ProbabilityTheory.rvValueAtRisk`, and exact worst-case supremum identity `ChanceConstrained.wcVaR_eq_sSup_rvValueAtRisk` (both on `EReal` and on `ℝ`).
3. **Worst-case 1-Wasserstein probability over an empirical ball**: closest-point attainment on proper spaces (`ChanceConstrained.exists_closestUnsafePoint`), sorted-sample threshold indices `ChanceConstrained.worstCaseUnsafeCount`, `ChanceConstrained.worstCaseSplitIdx`, and `ChanceConstrained.worstCaseSplitFrac`, explicit discrete worst-case distribution `ChanceConstrained.worstCaseMeasure` and coupling `ChanceConstrained.worstCaseCoupling`, feasibility in `ChanceConstrained.empiricalWassersteinBall`, and exact optimality via Kantorovich–Rubinstein weak duality (`TauCeti.ofReal_integral_sub_integral_le_wassersteinEDist_one`).
4. **Deterministic reformulation and Big-$M$ linearization**: exact equivalence between the 1-Wasserstein distributionally robust chance constraint for arbitrary (unsorted) samples and the finite-dimensional deterministic system (`ChanceConstrained.drcc_iff_exists_deterministic`), its halfspace specialization (`ChanceConstrained.drcc_openHalfspace_iff_exists_deterministic`), and its binary Big-$M$ reformulation (`ChanceConstrained.drcc_openHalfspace_iff_exists_bigM`) using `Optimization.IsBinary`.

**Main declarations**

- `ChanceConstrained.closedHalfspace`, `ChanceConstrained.openHalfspace`, `ChanceConstrained.infDist_closedHalfspace_eq`, `ChanceConstrained.infDist_strictHalfspace_eq`, `ChanceConstrained.infDist_lt_halfspace_compl_eq`, `ChanceConstrained.infDist_le_halfspace_compl_eq`, `ChanceConstrained.infDist_closedHalfspace_real_witness`.
- `ChanceConstrained.varLevelSet`, `ChanceConstrained.wcVarLevelSet`, `ChanceConstrained.wcVaR`, `ChanceConstrained.wcVarLevelSet_eq_iInter_varLevelSet`, `ChanceConstrained.rvValueAtRisk_eq_sInf_varLevelSet`, `ChanceConstrained.wcVaR_eq_sSup_rvValueAtRisk`, `ChanceConstrained.wcVaR_ereal_eq_sSup_rvValueAtRisk`, `ChanceConstrained.wcVaR_dirac_fin2_witness`.
- `ChanceConstrained.exists_closestUnsafePoint`, `ChanceConstrained.worstCaseUnsafeCount`, `ChanceConstrained.worstCaseSplitIdx`, `ChanceConstrained.worstCaseSplitFrac`, `ChanceConstrained.worstCaseMeasure`, `ChanceConstrained.worstCaseCoupling`, `ChanceConstrained.worstCaseMeasure_mem_empiricalWassersteinBall`, `ChanceConstrained.worstCaseMeasure_real_compl_eq_one`, `ChanceConstrained.worstCaseMeasure_real_compl_eq_div`, `ChanceConstrained.measureReal_compl_le_worstCaseMeasure_real_compl`, `ChanceConstrained.isGreatest_measureReal_compl_empiricalWassersteinBall`.
- `ChanceConstrained.drcc_iff_exists_deterministic`, `ChanceConstrained.drcc_openHalfspace_iff_exists_deterministic`, `ChanceConstrained.drcc_openHalfspace_iff_exists_bigM`, `ChanceConstrained.drcc_openHalfspace_real_witness`.

**Sources**: [Xie 2021](https://doi.org/10.1007/s10107-019-01445-5), *On distributionally robust chance constrained programs with Wasserstein distance*; [Chen, Kuhn & Wiesemann 2024](https://doi.org/10.1287/opre.2022.2330), *Technical Note - Data-Driven Chance Constrained Programs over Wasserstein Balls*; [Mohajerin Esfahani & Kuhn 2015](https://doi.org/10.1007/s10107-017-1172-1), *Data-Driven Distributionally Robust Optimization Using the Wasserstein Metric: Performance Guarantees and Tractable Reformulations*; [Zhu & Fukushima 2009](https://doi.org/10.1287/opre.1080.0684), *Worst-Case Conditional Value-at-Risk with Application to Robust Portfolio Management*; [Villani 2013](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport: Old and New*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*


