# Decision Theory

Area `PaperLib.Statistics.DecisionTheory` of DeepMind's PaperLib: 9 modules, 388 public theorems, 114 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ConformalEValueKnockoff/ExchangeableConformal` | 29 | Exchangeable Rank Order and Split/Full Conformal Coverage |
| `ConformalEValueKnockoff/VilleKnockoffControl` | 51 | Ville's Inequality, Anytime-Valid e-Processes, and Knockoff+ Supermartingale FDR |
| `ConformalEValueKnockoff/WeightedConformalGap` | 16 | Non-Exchangeable Weighted Conformal Prediction Gap and Covariate Shift |
| `ElicitabilityBregmanInterop/SavageBregmanBridge` | 30 | Pointwise & Measure Consistency and the Savage--Bregman Bridge |
| `ErrorMetrics/Basic` | 55 | Finite-Sample Regression and Forecast Error Metrics |
| `ErrorMetrics/RiskInheritance` | 8 | Inheritance of Regularity Properties by Population Risk Functionals |
| `ErrorMetrics/SupervisedLoss` | 54 | Supervised Loss Functions, Nemitski Growth Conditions, and Risk Functionals |
| `MinimaxBayesAdmissible/WaldMinimaxStein` | 81 | Wald Decision Theory, Minimax Duality, Rao–Blackwellization, and James–Stein Dominance |
| `WaldMinimaxBayes/BayesAdmissibilityMinimax` | 64 | Wald Decision Theory, Bayes Admissibility, Minimax Duality, and Complete-Class Theorem |

### Exchangeable Rank Order and Split/Full Conformal Coverage

`PaperLib.Statistics.DecisionTheory.ConformalEValueKnockoff.ExchangeableConformal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/DecisionTheory/ConformalEValueKnockoff/ExchangeableConformal.lean) · 29 public theorems · 8 definitions · 895 lines

Flags: 1 formalization caveat

Finite-sample distribution-free coverage guarantees for split and full conformal prediction under exchangeability, proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Statistics.DecisionTheory.conformalRankCount`: upper-tail conformal rank count `#{j ∈ Fin (n + 1) | s i ≤ s j}` of coordinate `i` among `n + 1` nonconformity scores.
- `PaperLib.Statistics.DecisionTheory.conformalRankPValue`: normalized conformal rank p-value `(1 / (n + 1)) * #{j ∈ Fin (n + 1) | s i ≤ s j}` in `(0, 1]`.
- `PaperLib.Statistics.DecisionTheory.splitConformalQuantile`: inflated finite-sample split conformal quantile in `EReal`, defined via `ProbabilityTheory.empiricalQuantile` at `ProbabilityTheory.conformalLevel`.
- `PaperLib.Statistics.DecisionTheory.splitConformalPredSet`: split conformal prediction set `{y | (s x y : EReal) ≤ splitConformalQuantile α (cal scores)}`.
- `PaperLib.Statistics.DecisionTheory.fullConformalScore`: multiset-symmetric full conformal nonconformity score `Δ (Finset.univ.val.map z) (z j)`.
- `PaperLib.Statistics.DecisionTheory.fullConformalPredRegion`, `PaperLib.Statistics.DecisionTheory.strictFullConformalPredRegion`: non-strict and strict full conformal prediction regions.
- `PaperLib.Statistics.DecisionTheory.splitConformalMiscoverageRisk`: decision-theoretic miscoverage risk of split conformal prediction at level `α`.

**Main results**

- `PaperLib.Statistics.DecisionTheory.one_le_conformalRankCount`, `PaperLib.Statistics.DecisionTheory.conformalRankCount_le`, `PaperLib.Statistics.DecisionTheory.conformalRankCount_comp_perm`, `PaperLib.Statistics.DecisionTheory.measurable_conformalRankCount`, `PaperLib.Statistics.DecisionTheory.conformalRankPValue_pos`, `PaperLib.Statistics.DecisionTheory.conformalRankPValue_le_one`, `PaperLib.Statistics.DecisionTheory.conformalRankPValue_comp_perm`, `PaperLib.Statistics.DecisionTheory.measurable_conformalRankPValue`: bounds, permutation equivariance, and Borel measurability for conformal rank counts and rank p-values.
- `PaperLib.Statistics.DecisionTheory.le_splitConformalQuantile_iff_lt_rankPValue`: exact finite-sample duality between the inflated split conformal quantile and the upper-tail conformal rank p-value for all `α ∈ [0, 1]`, allowing arbitrary score ties.
- `PaperLib.Statistics.DecisionTheory.splitConformalPredSet_eq_splitConformalRegion`: identification of `splitConformalPredSet` with `ProbabilityTheory.splitConformalRegion` across all `α : ℝ`.
- `PaperLib.Statistics.DecisionTheory.fullConformalScore_comp_perm`, `PaperLib.Statistics.DecisionTheory.strictFullConformalPredRegion_subset`, `PaperLib.Statistics.DecisionTheory.splitConformalMiscoverageRisk_nonneg`: permutation equivariance, region inclusion, and risk nonnegativity.
- `PaperLib.Statistics.DecisionTheory.splitConformal_miscoverageRisk_le`: distribution-free split conformal miscoverage risk control `≤ α` under exchangeability.
- `PaperLib.Statistics.DecisionTheory.splitConformal_tieFree_grid_coverage_eq`: exact coverage equality `1 - α` on the grid `α = k / (n + 1)` (`1 ≤ k ≤ n`) under tie-free exchangeable scores.
- `PaperLib.Statistics.DecisionTheory.exchangeableRank_conformalCoverage_bounds`: two-sided split conformal coverage bounds and full / strict-full conformal coverage bounds under exchangeability.

**Sources**: [Lei, G’Sell, Rinaldo et al. 2018](https://doi.org/10.1080/01621459.2017.1307116), *Distribution-Free Predictive Inference for Regression*; [Vovk, Gammerman & Shafer 2022](https://doi.org/10.1007/978-3-031-06649-8), *Algorithmic Learning in a Random World*; [Shafer & Vovk 2007](https://doi.org/10.48550/arxiv.0706.3188), *A tutorial on conformal prediction*


### Ville's Inequality, Anytime-Valid e-Processes, and Knockoff+ Supermartingale FDR

`PaperLib.Statistics.DecisionTheory.ConformalEValueKnockoff.VilleKnockoffControl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/DecisionTheory/ConformalEValueKnockoff/VilleKnockoffControl.lean) · 51 public theorems · 10 definitions · 1,176 lines

Finite-sample sequential testing and multiple-testing control via supermartingales, proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Ville's inequality and anytime-valid e-processes**: the anytime-valid Type-I rejection event `PaperLib.Statistics.DecisionTheory.anytimeTypeIEvent`, the canonical e-to-p calibrator `PaperLib.Statistics.DecisionTheory.canonicalEToP`, composite-null e-processes `PaperLib.Statistics.DecisionTheory.IsCompositeEProcess`, Ville maximal and optional-stopping bounds, anytime-valid Type-I error and confidence-sequence coverage, and closure under subconvex mixtures and independent products.
2. **Barber–Candès Knockoff+ backward urn supermartingale and exact FDR control**: discrete-time backward filtration `PaperLib.Statistics.DecisionTheory.knockoffUrnFiltration` and ratio supermartingale `PaperLib.Statistics.DecisionTheory.knockoffUrnRatio` on `Fin m → Bool` under the uniform hypercube measure `PaperLib.Statistics.DecisionTheory.knockoffUrnMeasure`, exact initial expectation `1 - 2^{-m}`, optional-stopping bounds, and exact finite-sample FDR control for Knockoff+ under null sign-flip invariance and Model-X knockoffs.

**Main definitions**

- `PaperLib.Statistics.DecisionTheory.anytimeTypeIEvent`: anytime-valid Type-I rejection event `{ω | ∃ n : ℕ, 1 / α ≤ E n ω}`.
- `PaperLib.Statistics.DecisionTheory.canonicalEToP`: canonical admissible e-to-p calibrator `e ↦ if e ≤ 1 then 1 else 1 / e`.
- `PaperLib.Statistics.DecisionTheory.IsCompositeEProcess`: predicate asserting that `E` is an e-process under every measure `P ∈ ℋ`.
- `PaperLib.Statistics.DecisionTheory.knockoffUrnMeasure`, `PaperLib.Statistics.DecisionTheory.knockoffUrnPosCount`, `PaperLib.Statistics.DecisionTheory.knockoffUrnNegCount`, `PaperLib.Statistics.DecisionTheory.knockoffUrnObs`, `PaperLib.Statistics.DecisionTheory.knockoffUrnFiltration`, `PaperLib.Statistics.DecisionTheory.knockoffUrnRatio`: uniform measure, remaining sign counts, observable, backward filtration, and urn ratio supermartingale for Barber–Candès Knockoff+.

**Main results**

- `PaperLib.Statistics.DecisionTheory.ville_supermartingale_anytimeValid_bounds`: Ville's anytime-valid maximal bound and unbounded optional-stopping bound for nonnegative supermartingales.
- `PaperLib.Statistics.DecisionTheory.eProcess_ville_anytimeValid_typeI`: anytime-valid Type-I error, optional stopping, canonical e-to-p calibration, and test-supermartingale specialization for composite-null e-processes.
- `PaperLib.Statistics.DecisionTheory.eProcessConfidenceSeq_anytimeValid_coverage`: simultaneous anytime-valid coverage `≥ 1 - α` for `eProcessConfidenceSeq` and its running intersection.
- `PaperLib.Statistics.DecisionTheory.eProcess_convexMixture_and_indepProduct`: subconvex mixture closure for composite e-processes and independent-product closure for composite e-variables.
- `PaperLib.Statistics.DecisionTheory.supermartingale_knockoffUrnRatio`, `PaperLib.Statistics.DecisionTheory.integral_knockoffUrnRatio_zero`, `PaperLib.Statistics.DecisionTheory.knockoffUrn_stoppedRatio_integral_le_one`: backward urn supermartingale property, exact initial expectation `1 - 2^{-m}`, and optional stopping bound.
- `PaperLib.Statistics.DecisionTheory.knockoffPlusSet_eq_knockoffSelection`, `PaperLib.Statistics.DecisionTheory.isNullSignFlipInvariant_iff_hasCondNullSignFlips`, `PaperLib.Statistics.DecisionTheory.knockoffPlus_supermartingale_fdr_le_q`, `PaperLib.Statistics.DecisionTheory.knockoffPlus_modelX_fdr_le_q`: Knockoff+ equivalences and exact finite-sample and Model-X FDR control.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Non-Exchangeable Weighted Conformal Prediction Gap and Covariate Shift

`PaperLib.Statistics.DecisionTheory.ConformalEValueKnockoff.WeightedConformalGap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/DecisionTheory/ConformalEValueKnockoff/WeightedConformalGap.lean) · 16 public theorems · 5 definitions · 1,249 lines

Flags: 1 formalization caveat

Finite-sample coverage bounds for weighted conformal prediction under non-exchangeability and likelihood-ratio covariate shift, proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`). All public declarations live in `namespace PaperLib.Statistics.DecisionTheory`.

**Main definitions**

- `weightedConformalQuantile`: weighted empirical conformal quantile `Q_level(∑ wCalib_i δ_{s_i} + wTest δ_{+∞})` in `EReal`.
- `conformalPredictionSet`: weighted conformal prediction set `{y ∈ Yset | score x y ≤ q}`.
- `jointScoreLaw` and `swappedJointScoreLaw`: joint score distribution and calibration-test swapped distribution.
- `weightedConformalTVPenalty`: total-variation non-exchangeability penalty.

**Main results**

- `barberCandes_weightedConformal_tvGap`: Barber–Candès–Ramdas–Tibshirani non-exchangeable coverage gap `≥ 1 - α - weightedConformalTVPenalty`.
- `barberCandes_weightedConformal_exchangeable_collapse`: exact `1 - α` collapse under pairwise calibration-test swap invariance.
- `barberCandes_weightedConformal_indep_marginal_tvGap`: independent non-identical marginal total-variation coverage lower bound.
- `covariateShift_weightedConformal_exact_coverage`: exact finite-sample coverage under likelihood-ratio covariate shift.

**Sources**: [Barber, Candès, Ramdas & Tibshirani 2023](https://doi.org/10.1214/23-aos2276), *Conformal prediction beyond exchangeability*; [Tibshirani, Barber, Candès & Ramdas 2019](https://doi.org/10.48550/arxiv.1904.06019), *Conformal Prediction Under Covariate Shift*; [Angelopoulos & Bates 2023](https://doi.org/10.1561/2200000101), *Conformal Prediction: A Gentle Introduction*


### Pointwise & Measure Consistency and the Savage--Bregman Bridge

`PaperLib.Statistics.DecisionTheory.ElicitabilityBregmanInterop.SavageBregmanBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/DecisionTheory/ElicitabilityBregmanInterop/SavageBregmanBridge.lean) · 30 public theorems · 0 definitions · 754 lines

This module connects density-level and measure-level scoring-rule elicitability and identifiability (`PaperLib.Statistics.Estimation.Elicitability.Measure`) with the pointwise Bregman divergence calculus (`PaperLib.Statistics.IsotonicRegression.Bregman`), establishing Savage's consistency theorem and Pythagorean expectation decomposition under standard Lean axioms.

**Main declarations**

- In `namespace PaperLib.Statistics.DecisionTheory`:
- **Density / random-variable / measure-law consistency bridge**:
- `isConsistent_iff_isMeasureConsistent_law`, `isStrictlyConsistent_iff_isMeasureStrictlyConsistent`, `isMeasureConsistent_withDensity_image_iff`, `isMeasureStrictlyConsistent_withDensity_image_iff`, `isElicitable_iff_isMeasureElicitable_law`, `isIdentifiable_iff_isMeasureIdentifiable_law`.
- `isMeasureConsistent_map_image_iff`, `isMeasureStrictlyConsistent_map_image_iff`, `integrable_comp_of_hasLaw_withDensity`, `integral_comp_eq_of_hasLaw_withDensity`, `meanSet_eq_meanMeasureSet_withDensity`.
- **Savage's theorem and Bregman Pythagorean expectation decomposition**:
- `integrable_bregmanPointwiseLoss`, `bregmanPointwiseLoss_pythagoreanExpectation_decomp`, `bregmanPointwiseLoss_pythagoreanExpectation_rv`, `bregmanPointwiseLoss_expectation_at_mean_eq_jensenGap`, `bregmanPointwiseLoss_jensen_ineq`.
- `bregmanPointwiseLoss_add_affine_eq`, `bregmanPointwiseLoss_const_mul_eq`, `measurable_bregmanPointwiseLoss_of_convexOn_differentiable`.
- `bregmanPointwiseLoss_consistent_mean`, `bregmanPointwiseLoss_strictlyConsistent_mean`, `bregmanPointwiseLoss_strictlyConsistent_meanSet`, `bregmanPointwiseLoss_mean_elicitable`, `bregmanPointwiseLoss_expectedScore_le_on`, `bregmanPointwiseLoss_expectedScore_lt_on`.
- `hasDerivAt_bregmanPointwiseLoss_forecast`, `bregmanDerivIdentFun_isMeasureStrictlyIdentifiable_mean`.
- **Concrete benchmarks and sharpness witnesses**:
- `bregmanPointwiseLoss_sqrtQuad_strictlyConsistent_mean`, `bregmanPointwiseLoss_id_consistent_not_strict_mean`, `bregmanPointwiseLoss_negSq_not_consistent_mean`.

**Sources**: [Savage 1971](https://doi.org/10.1080/01621459.1971.10482346), *Elicitation of Personal Probabilities and Expectations*; [Gneiting & Raftery 2007](https://doi.org/10.1198/016214506000001437), *Strictly Proper Scoring Rules, Prediction, and Estimation*; [Banerjee, Guo & Wang 2005](https://doi.org/10.1109/tit.2005.850145), *On the Optimality of Conditional Expectation as a Bregman Predictor*; [Gneiting 2011](https://doi.org/10.1198/jasa.2011.r10138), *Making and Evaluating Point Forecasts*


### Finite-Sample Regression and Forecast Error Metrics

`PaperLib.Statistics.DecisionTheory.ErrorMetrics.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/DecisionTheory/ErrorMetrics/Basic.lean) · 55 public theorems · 4 definitions · 863 lines

Finite-sample regression and forecast discrepancy metrics over arbitrary finite index sets `s : Finset ι`, extending `ProbabilityTheory.sampleMAE` and `PaperLib.Statistics.sampleRMSE`:

1. **Subset MAE, MSE, MAXE, and RMSLE**: `PaperLib.Statistics.sampleMAEOn`, `PaperLib.Statistics.sampleMSE`, `PaperLib.Statistics.sampleMAXE`, and `PaperLib.Statistics.sampleRMSLE`, together with `_def`, `@[simp, grind =] _apply`, nonnegativity, self-vanishing, symmetry, nonempty zero characterizations (including the domain-guarded `PaperLib.Statistics.sampleRMSLE_eq_zero_iff` under `-1 < p i ∧ -1 < a i`), and exact bridges to `ProbabilityTheory.sampleMAE`, `PaperLib.Statistics.sampleRMSE`, and `Statistics.residualSumSquares`.
2. **Finite-sample $L^1$--$L^2$--$L^\infty$ inequality hierarchy**: unconditional Cauchy--Schwarz (`PaperLib.Statistics.sampleMAEOn_le_sampleRMSE`, `PaperLib.Statistics.sampleMAEOn_sq_le_sampleMSE`), supremum bounds (`PaperLib.Statistics.sampleRMSE_le_sampleMAXE`, `PaperLib.Statistics.sampleMSE_le_sampleMAXE_sq`), Hölder interpolation (`PaperLib.Statistics.sampleMSE_le_sampleMAEOn_mul_sampleMAXE`), and sharp cardinality reverse bounds (`PaperLib.Statistics.sampleMAXE_div_card_le_sampleMAEOn`, `PaperLib.Statistics.sampleRMSE_le_sqrt_card_mul_sampleMAEOn`).
3. **Scaling homogeneity and optimization equivalence**: degree-$1$ positive homogeneity of `sampleMAEOn`, `sampleMAXE`, and `sampleRMSE`, degree-$2$ homogeneity of `sampleMSE`, and the constrained/unconstrained minimizer equivalence `PaperLib.Statistics.isMinOn_sampleRMSE_iff_isMinOn_sampleMSE`.
4. **Logarithmic damping and asymptotic outlier dominance**: unit-shift logarithmic contraction `PaperLib.Statistics.abs_log_one_add_sub_log_one_add_le`, the global damping bound `PaperLib.Statistics.sampleRMSLE_le_sampleRMSE` on nonnegative inputs, and asymptotic separation under single-coordinate outlier growth (`PaperLib.Statistics.tendsto_sampleRMSLE_div_sampleRMSE_update`, `PaperLib.Statistics.tendsto_sampleMAEOn_div_sampleMSE_update`).
5. **Strict separation and sharpness witnesses**: concrete `Fin 2` and `Fin 3` separation witnesses together with domain-guard sharpness witnesses on $(-1, \infty)$.

**Main declarations**

- `PaperLib.Statistics.sampleMAEOn`, `PaperLib.Statistics.sampleMAEOn_univ_eq_sampleMAE`, `PaperLib.Statistics.sampleMAEOn_eq_zero_iff`: finite-subset mean absolute error and bridge to `ProbabilityTheory.sampleMAE`.
- `PaperLib.Statistics.sampleMSE`, `PaperLib.Statistics.sampleMSE_eq_sampleRMSE_sq`, `PaperLib.Statistics.sampleMSE_univ_eq_residualSumSquares_div`, `PaperLib.Statistics.sampleMSE_eq_zero_iff`: finite-subset mean squared error and bridges to `PaperLib.Statistics.sampleRMSE` and `Statistics.residualSumSquares`.
- `PaperLib.Statistics.sampleMAXE`, `PaperLib.Statistics.abs_sub_le_sampleMAXE`, `PaperLib.Statistics.sampleMAXE_le_iff`, `PaperLib.Statistics.sampleMAXE_eq_zero_iff`: finite-subset maximum absolute error.
- `PaperLib.Statistics.sampleRMSLE`, `PaperLib.Statistics.sampleRMSLE_eq_zero_iff`, `PaperLib.Statistics.exists_sampleRMSLE_eq_zero_of_neg`: finite-subset root mean squared logarithmic error and guarded zero characterization.
- `PaperLib.Statistics.sampleMAEOn_le_sampleRMSE`, `PaperLib.Statistics.sampleMAEOn_sq_le_sampleMSE`, `PaperLib.Statistics.sampleRMSE_le_sampleMAXE`, `PaperLib.Statistics.sampleMSE_le_sampleMAXE_sq`, `PaperLib.Statistics.sampleMAEOn_le_sampleMAXE`, `PaperLib.Statistics.sampleMSE_le_sampleMAEOn_mul_sampleMAXE`, `PaperLib.Statistics.sampleMAXE_div_card_le_sampleMAEOn`, `PaperLib.Statistics.sampleRMSE_le_sqrt_card_mul_sampleMAEOn`: finite-sample inequality hierarchy.
- `PaperLib.Statistics.sampleMAEOn_const_mul`, `PaperLib.Statistics.sampleMAXE_const_mul`, `PaperLib.Statistics.sampleRMSE_const_mul`, `PaperLib.Statistics.sampleMSE_const_mul`, `PaperLib.Statistics.isMinOn_sampleRMSE_iff_isMinOn_sampleMSE`: positive scaling laws and RMSE/MSE minimizer equivalence.
- `PaperLib.Statistics.abs_log_one_add_sub_log_one_add_le`, `PaperLib.Statistics.sampleRMSLE_le_sampleRMSE`, `PaperLib.Statistics.tendsto_sampleRMSLE_div_sampleRMSE_update`, `PaperLib.Statistics.tendsto_sampleMAEOn_div_sampleMSE_update`: logarithmic contraction, damping bound, and single-outlier asymptotic scaling.
- `PaperLib.Statistics.exists_finTwo_strict_errorMetric_separation`, `PaperLib.Statistics.exists_finThree_strict_errorMetric_separation`, `PaperLib.Statistics.exists_finTwo_sampleRMSLE_gt_sampleRMSE_of_neg`: concrete strict separation and hypothesis-sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Cauchy-Schwarz / L1-L2-Linf comparison inequalities relating MAE, MSE, RMSE, and MAXE. (7 declarations; Wasserman 2004)

**Sources**: [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [Steinwart & Christmann 2008](https://doi.org/10.1007/978-0-387-77242-4), *Support Vector Machines*


### Inheritance of Regularity Properties by Population Risk Functionals

`PaperLib.Statistics.DecisionTheory.ErrorMetrics.RiskInheritance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/DecisionTheory/ErrorMetrics/RiskInheritance.lean) · 8 public theorems · 0 definitions · 983 lines

Inheritance of lower semicontinuity, continuity, Lipschitz continuity, local Lipschitz continuity, and Fréchet differentiability from supervised loss functions to their population risk functionals $\mathcal{R}_{L, P}(f) = \int_{X \times Y} L(x, y, f(x))\, \mathrm{d}P(x, y)$ under Nemitski growth conditions (Steinwart and Christmann, 2008, Chapters 2.2 and 2.4):

1. **Lower semicontinuity (`PaperLib.Statistics.riskENNReal_le_liminf_of_tendstoInMeasure`)**: Fatou-based lower semicontinuity on $\mathcal{L}_0(P_X)$ under convergence in $P_X$-measure.
2. **Integrability and continuity (`PaperLib.Statistics.integrable_loss_of_memLp_top`, `PaperLib.Statistics.integrable_loss_of_memLp`, `PaperLib.Statistics.continuous_risk_Lp_top`, `PaperLib.Statistics.continuous_risk_Lp`)**: integrability and continuity of $\mathcal{R}_{L, P}$ on $L_\infty(P_X)$ for $P$-integrable Nemitski losses and on $L_p(P_X)$ ($1 \le p < \infty$) for $P$-integrable Nemitski losses of order $p$.
3. **Lipschitz and Fréchet regularity (`PaperLib.Statistics.lipschitzWith_risk_Lp_top`, `PaperLib.Statistics.locallyLipschitz_risk_Lp_top`, `PaperLib.Statistics.hasFDerivAt_risk_Lp_top`)**: uniform and local Lipschitz continuity of $\mathcal{R}_{L, P}$ on $L_\infty(P_X)$, together with its bounded linear Fréchet derivative $g \mapsto \int g(x) L'(x, y, f_0(x))\,\mathrm{d}P(x,y)$.

**Main declarations**

- `PaperLib.Statistics.riskENNReal_le_liminf_of_tendstoInMeasure`.
- `PaperLib.Statistics.integrable_loss_of_memLp_top`, `PaperLib.Statistics.integrable_loss_of_memLp`, `PaperLib.Statistics.continuous_risk_Lp_top`, `PaperLib.Statistics.continuous_risk_Lp`.
- `PaperLib.Statistics.lipschitzWith_risk_Lp_top`, `PaperLib.Statistics.locallyLipschitz_risk_Lp_top`, `PaperLib.Statistics.hasFDerivAt_risk_Lp_top`.

**Literature-linked results**

- *theorem, exact match* — Fatou lower semicontinuity, integrability under Nemitski bounds, continuity, Lipschitz and local Lipschitz continuity, and Frechet differentiability of population risk functionals. (8 declarations; Steinwart & Christmann 2008)

**Sources**: [Steinwart & Christmann 2008](https://doi.org/10.1007/978-0-387-77242-4), *Support Vector Machines*


### Supervised Loss Functions, Nemitski Growth Conditions, and Risk Functionals

`PaperLib.Statistics.DecisionTheory.ErrorMetrics.SupervisedLoss` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/DecisionTheory/ErrorMetrics/SupervisedLoss.lean) · 54 public theorems · 17 definitions · 658 lines

Foundational theory of supervised learning loss functions $L : X \times Y \times \mathbb{R} \to [0, \infty)$, their regularity and growth properties (continuity, differentiability, convexity, uniform Lipschitz and local Lipschitz continuity, and Nemitski bounds), and population, empirical, and regularized risk functionals (Steinwart and Christmann, 2008, Chapters 2.2 and 2.4):

1. **Supervised loss regularity classes (`PaperLib.Statistics.IsSupervisedLoss`, `PaperLib.Statistics.IsDistanceBasedLoss`, `PaperLib.Statistics.IsMarginBasedLoss`, `PaperLib.Statistics.IsContinuousLoss`, `PaperLib.Statistics.IsDifferentiableLoss`, `PaperLib.Statistics.IsConvexLoss`, `PaperLib.Statistics.IsLipschitzLoss`, `PaperLib.Statistics.IsLocallyLipschitzLoss`, `PaperLib.Statistics.IsBoundedLoss`)**: joint measurability, nonnegativity, continuity, partial differentiability (`PaperLib.Statistics.lossDeriv`), convexity, and uniform Lipschitz/local Lipschitz continuity with respect to the third argument.
2. **Nemitski growth conditions (`PaperLib.Statistics.IsNemitskiLoss`, `PaperLib.Statistics.IsPIntegrableNemitskiLoss`, `PaperLib.Statistics.IsNemitskiLossOfOrder`)**: separation bounds $L(x, y, t) \le b(x, y) + h(|t|)$, $P$-integrable Nemitski losses, order-$p$ polynomial growth, and `PaperLib.Statistics.isPIntegrableNemitskiLoss_iff_riskENNReal_zero_lt_top` for locally Lipschitz losses.
3. **Population, empirical, and regularized risk (`PaperLib.Statistics.riskENNReal`, `PaperLib.Statistics.risk`, `PaperLib.Statistics.empiricalSupervisedRisk`, `PaperLib.Statistics.regularizedRisk`)**: extended nonnegative and real-valued population risks, finite-sample empirical averages, regularized objectives, and convexity of the risk functional (`PaperLib.Statistics.convex_riskENNReal`, `PaperLib.Statistics.convexOn_risk_Lp`).

**Main declarations**

- `PaperLib.Statistics.IsSupervisedLoss`, `PaperLib.Statistics.IsDistanceBasedLoss`, `PaperLib.Statistics.IsMarginBasedLoss`, `PaperLib.Statistics.IsContinuousLoss`, `PaperLib.Statistics.IsDifferentiableLoss`, `PaperLib.Statistics.lossDeriv`, `PaperLib.Statistics.IsConvexLoss`, `PaperLib.Statistics.IsLipschitzLoss`, `PaperLib.Statistics.IsLocallyLipschitzLoss`, `PaperLib.Statistics.IsBoundedLoss`.
- `PaperLib.Statistics.IsNemitskiLoss`, `PaperLib.Statistics.IsPIntegrableNemitskiLoss`, `PaperLib.Statistics.IsNemitskiLossOfOrder`, `PaperLib.Statistics.isPIntegrableNemitskiLoss_iff_riskENNReal_zero_lt_top`.
- `PaperLib.Statistics.riskENNReal`, `PaperLib.Statistics.risk`, `PaperLib.Statistics.empiricalSupervisedRisk`, `PaperLib.Statistics.regularizedRisk`, `PaperLib.Statistics.convex_riskENNReal`, `PaperLib.Statistics.convexOn_risk_Lp`.

**Literature-linked results**

- *theorem, exact match* — Regularity implications among loss classes, finite-risk characterization of P-integrable Nemitski losses, and convexity of population risk functionals on L^p. (7 declarations; Steinwart & Christmann 2008)

**Sources**: [Steinwart & Christmann 2008](https://doi.org/10.1007/978-0-387-77242-4), *Support Vector Machines*


### Wald Decision Theory, Minimax Duality, Rao–Blackwellization, and James–Stein Dominance

`PaperLib.Statistics.DecisionTheory.MinimaxBayesAdmissible.WaldMinimaxStein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/DecisionTheory/MinimaxBayesAdmissible/WaldMinimaxStein.lean) · 81 public theorems · 34 definitions · 1,403 lines

Flags: 2 formalization caveats

This module presents a unified formalization of classical statistical decision theory and point estimation under standard Lean axioms:

1. **Wald Decision Problems & Risk Calculus**: `StatisticalDecisionProblem`, `frequentistRisk`, `bayesRisk`, `minBayesRisk`, `maxRisk`, `minimaxRisk`, `Dominates`, `StrictlyDominates`, `IsAdmissible`, `IsBayesRule`, `IsMinimax`, `IsEqualizerRule`, `IsLeastFavorablePrior`, mixture linearity (`mixKernel`, `mixPrior`), and weak minimax duality.
2. **Admissibility of Bayes Rules**: `uniqueBayesRule_isAdmissible`, `strictlyPositiveCountablePrior_bayesRule_isAdmissible`, and `strictlyPositiveDiscretePrior_bayesRule_isAdmissible`.
3. **Lehmann Minimax & Finite von Neumann Minimax**: `leastFavorablePrior_equalizer_isMinimax`, `boundedRisk_bayesRule_isMinimax`, `limitBayesRule_leastFavorableSeq_isMinimax`, `iSupBayesRule_leastFavorableSeq_isMinimax`, and `finiteDecisionGame_vonNeumann_minimax`.
4. **Rao–Blackwell Domination & Pythagorean MSE**: `IsSufficientConditionalVersion`, `raoBlackwell_preserves_unbiasedness`, `raoBlackwell_convexLoss_dominates`, `raoBlackwell_strictConvexLoss_strictlyDominates`, `raoBlackwell_quadraticRisk_pythagorean`, and `raoBlackwell_quadraticRisk_lt_iff`.
5. **Stein's Identity & James–Stein Dominance (`d ≥ 3`)**: `jamesSteinEstimatorShrink`, `jamesSteinOptimal`, `steinIdentity_gaussian`, `gaussianMLE_risk_eq_dim`, `jamesSteinShrink_exactRisk_identity`, `jamesSteinShrink_dominates_mle_of_mem_Ioo`, `jamesStein_dominates_mle_dimGeThree`, and `jamesStein_dominates_mle_fin`.
6. **Non-Vacuity & Sharpness Examples**: binary testing (`binaryTestingProblem`), 2-trial Bernoulli Rao–Blackwell (`bernoulliPairProb`, `bernoulliPairMeasure`, `bernoulliPairSum`, `bernoulliPairFirst`, `bernoulliPairMean`, `bernoulliPair_not_sufficientConditionalVersion_self`), and internal `d = 3` / threshold James–Stein witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`StatisticalDecisionProblem`, `frequentistRisk`, `frequentistRisk_def`, `frequentistRisk_apply`, `bayesRisk`, `bayesRisk_def`, `bayesRisk_apply`, `minBayesRisk`, `minBayesRisk_def`, `maxRisk`, `maxRisk_def`, `minimaxRisk`, `minimaxRisk_def`, `Dominates`, `dominates_def`, `dominates_iff`, `StrictlyDominates`, `strictlyDominates_def`, `strictlyDominates_iff`, `IsAdmissible`, `isAdmissible_def`, `isAdmissible_iff`, `IsBayesRule`, `isBayesRule_def`, `isBayesRule_iff`, `IsMinimax`, `isMinimax_def`, `isMinimax_iff`, `IsEqualizerRule`, `isEqualizerRule_def`, `isEqualizerRule_iff`, `IsLeastFavorablePrior`, `isLeastFavorablePrior_def`, `isLeastFavorablePrior_iff`, `frequentistRisk_le_maxRisk`, `minBayesRisk_le_bayesRisk`, `minimaxRisk_le_maxRisk`, `minBayesRisk_le_minimaxRisk`, `bayesRisk_le_maxRisk`, `bayesRisk_mono_of_dominates` …

**Sources**: [Wald 1949](https://doi.org/10.1214/aoms/1177730030), *Statistical Decision Functions*; [Lehmann & Casella 1998](https://doi.org/10.1007/b98854), *Theory of Point Estimation*; [Berger 1985](https://doi.org/10.1007/978-1-4757-4286-2), *Statistical Decision Theory and Bayesian Analysis*; [Blackwell 1947](https://doi.org/10.1214/aoms/1177730497), *Conditional Expectation and Unbiased Sequential Estimation*; [James & Stein 1992](https://doi.org/10.1007/978-1-4612-0919-5_30), *Estimation with Quadratic Loss*; [Stein 1981](https://doi.org/10.1214/aos/1176345632), *Estimation of the Mean of a Multivariate Normal Distribution*; [Sion 1958](https://doi.org/10.2140/pjm.1958.8.171), *On general minimax theorems*


### Wald Decision Theory, Bayes Admissibility, Minimax Duality, and Complete-Class Theorem

`PaperLib.Statistics.DecisionTheory.WaldMinimaxBayes.BayesAdmissibilityMinimax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/DecisionTheory/WaldMinimaxBayes/BayesAdmissibilityMinimax.lean) · 64 public theorems · 36 definitions · 1,476 lines

This module develops Wald's statistical decision theory over Mathlib's canonical Markov-kernel risk definitions (`ProbabilityTheory.avgRisk`, `ProbabilityTheory.bayesRisk`, and `ProbabilityTheory.minimaxRisk`), together with finite-game minimax duality via Sion's minimax theorem (`Mathlib.Topology.Sion`) and Wald's complete-class theorem via geometric Hahn--Banach separation (`Mathlib.Analysis.LocallyConvex.Separation`).

**Main declarations**

- `PaperLib.Statistics.DecisionTheory.WaldMinimaxBayes.StatisticalDecisionProblem`: a statistical decision problem with parameter space `Θ`, observation space `𝓧`, action space `𝓐`, Markov data-generating kernel `model : ProbabilityTheory.Kernel Θ 𝓧`, and nonnegative extended-real loss `loss : Θ → 𝓐 → ℝ≥0∞`.
- `PaperLib.Statistics.DecisionTheory.WaldMinimaxBayes.frequentistRisk`, `PaperLib.Statistics.DecisionTheory.WaldMinimaxBayes.bayesRisk`, `PaperLib.Statistics.DecisionTheory.WaldMinimaxBayes.minBayesRisk`, `PaperLib.Statistics.DecisionTheory.WaldMinimaxBayes.maxRisk`, `PaperLib.Statistics.DecisionTheory.WaldMinimaxBayes.minimaxRisk`: frequentist, prior-averaged Bayes, minimal Bayes, worst-case frequentist, and minimax risks, with bridges to Mathlib's `ProbabilityTheory.avgRisk`, `ProbabilityTheory.bayesRisk`, and `ProbabilityTheory.minimaxRisk`, monotonicity, and convex mixture linearity.
- `PaperLib.Statistics.DecisionTheory.WaldMinimaxBayes.IsBayesRule`, `PaperLib.Statistics.DecisionTheory.WaldMinimaxBayes.Dominates`, `PaperLib.Statistics.DecisionTheory.WaldMinimaxBayes.StrictlyDominates`, `PaperLib.Statistics.DecisionTheory.WaldMinimaxBayes.IsAdmissible`, `PaperLib.Statistics.DecisionTheory.WaldMinimaxBayes.IsMinimax`, `PaperLib.Statistics.DecisionTheory.WaldMinimaxBayes.IsEqualizerRule`, `PaperLib.Statistics.DecisionTheory.WaldMinimaxBayes.IsLeastFavorablePrior`: decision-theoretic optimality and dominance predicates.
- `PaperLib.Statistics.DecisionTheory.WaldMinimaxBayes.uniqueBayes_isAdmissible`, `PaperLib.Statistics.DecisionTheory.WaldMinimaxBayes.strictlyPositivePrior_bayes_isAdmissible`: admissibility of unique Bayes rules and of finite-risk Bayes rules under strictly positive finite priors on finite parameter spaces.
- `PaperLib.Statistics.DecisionTheory.WaldMinimaxBayes.equalizerBayes_isMinimax`, `PaperLib.Statistics.DecisionTheory.WaldMinimaxBayes.leastFavorableSeq_minimax`: minimaxity and least favorability of constant-risk / bounded-risk Bayes rules and limiting-Bayes sequences.
- `PaperLib.Statistics.DecisionTheory.WaldMinimaxBayes.FiniteRandomizedRule`, `PaperLib.Statistics.DecisionTheory.WaldMinimaxBayes.finiteGame_exists_saddlePoint`, `PaperLib.Statistics.DecisionTheory.WaldMinimaxBayes.finiteGame_vonNeumann_minimax`, `PaperLib.Statistics.DecisionTheory.WaldMinimaxBayes.finiteGame_admissible_isBayes`, `PaperLib.Statistics.DecisionTheory.WaldMinimaxBayes.finiteGame_bayesRules_completeClass`: finite decision games parameterized by standard simplices (`Convexity.StdSimplex`), bridges to Markov kernels and probability measures, von Neumann minimax equality and saddle-point existence, and Wald's complete-class theorem that every admissible randomized rule is Bayes.
- `PaperLib.Statistics.DecisionTheory.WaldMinimaxBayes.binaryTestingProblem`: concrete 2-state, 2-observation, 2-action binary hypothesis testing problem (with internal non-vacuity witnesses).

**Sources**: [Wald 1949](https://doi.org/10.1214/aoms/1177730030), *Statistical Decision Functions*; [Berger 1985](https://doi.org/10.1007/978-1-4757-4286-2), *Statistical Decision Theory and Bayesian Analysis*; [Lehmann & Casella 1998](https://doi.org/10.1007/b98854), *Theory of Point Estimation*; [Sion 1958](https://doi.org/10.2140/pjm.1958.8.171), *On general minimax theorems*; [Karlin 1958](https://doi.org/10.1214/aoms/1177706620), *Admissibility for Estimation with Quadratic Loss*; [Abernethy, Agarwal, Bartlett & Rakhlin 2009](https://doi.org/10.48550/arxiv.0903.5328), *A Stochastic View of Optimal Regret through Minimax Duality*


