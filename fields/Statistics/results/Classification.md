# Classification

Area `PaperLib.Statistics.Classification` of DeepMind's PaperLib: 16 modules, 933 public theorems, 125 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Agreement` | 51 | Inter-Rater Agreement, Cohen's Kappa, Youden's Index, and Total-Variation Bridges |
| `AlphaLoss` | 93 | Margin Alpha-Loss, Higher-Order Derivatives, Convexity Transitions, and Calibration |
| `BackdoorPoisoning` | 54 | Class-Conditional Subdistributions, Classification Risk, and Clean-Label Backdoor Poisoning |
| `BayesRisk` | 22 | Multiclass Bayes Risk, Posterior Class Probabilities, and Plug-In Excess Risk Bounds |
| `BinormalRoc` | 79 | Unit-Variance Binormal ROC Curves, Single-Point Calibration, and Gaussian AUC |
| `ConfusionMatrix` | 85 | Binary Confusion Matrices, Classification Accuracy, and Matthews Correlation Coefficient |
| `ConfusionMatrix/Basic` | 97 | Binary Confusion Matrices and Classification Metrics |
| `ConfusionMetrics` | 8 | Binary Confusion-Matrix Classification Metrics |
| `FleissKappa` | 36 | Fleiss's Kappa for Multi-Rater Nominal Agreement |
| `LinearDiscriminant` | 61 | Linear Discriminant Analysis, Scatter Matrices, and the Fisher–Rayleigh Quotient |
| `MarginLoss` | 43 | Binary Classification Margin Losses and Fisher Consistency |
| `RandomizedSmoothing` | 47 | Gaussian Randomized Smoothing and Certified Robustness |
| `RelativeMargin` | 64 | Relative-Margin, PERM Two-Stage, and Smoothed Multiclass Surrogate Losses |
| `RocAuc` | 73 | Empirical and Distributional ROC Curves, Trapezoidal Integration, and Mann–Whitney AUC |
| `Softmax` | 26 | Weighted Softmax Functions and Exact Lipschitz Continuity |
| `SurrogateLoss` | 94 | Multiclass Classification Surrogate Losses |

### Inter-Rater Agreement, Cohen's Kappa, Youden's Index, and Total-Variation Bridges

`PaperLib.Statistics.Classification.Agreement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Classification/Agreement.lean) · 51 public theorems · 7 definitions · 680 lines

Flags: 2 formalization caveats

Measure-theoretic inter-rater agreement, Cohen's $\kappa$, binary classification confusion rates, Youden's $J$ statistic, and exact bridges to normalized total-variation distance `ProbabilityTheory.probTvDist` and distributional ROC-AUC `ProbabilityTheory.distributionalAuc`:

1. **Observed agreement, chance agreement, and Cohen's $\kappa$** (`ProbabilityTheory.observedAgreement`, `ProbabilityTheory.chanceAgreement`, `ProbabilityTheory.cohenKappa`): diagonal probabilities under a joint measure `P` on `ι × ι` and the product of its marginals `P.fst.prod P.snd`, finite diagonal sum expansions, `[0, 1]` bounds, vanishing on product measures (`cohenKappa_prod`), and upper bound `cohenKappa_le_one`.
2. **Total-variation bounds for agreement and Cohen's $\kappa$** (`ProbabilityTheory.abs_observedAgreement_sub_chanceAgreement_le_probTvDist`, `ProbabilityTheory.one_sub_chanceAgreement_mul_abs_cohenKappa_le_probTvDist`, `ProbabilityTheory.abs_cohenKappa_le_probTvDist_div`): sharp non-asymptotic bounds comparing `|observedAgreement P - chanceAgreement P|` and `|cohenKappa P|` with `probTvDist P (P.fst.prod P.snd)` (along with half-scaled corollaries).
3. **Binary confusion rates, Youden's $J$, TV identity, and AUC bridge** (`ProbabilityTheory.binaryTpr`, `ProbabilityTheory.binaryTnr`, `ProbabilityTheory.binaryFpr`, `ProbabilityTheory.youdenJ`, `ProbabilityTheory.probTvDist_bool_prod_eq`, `ProbabilityTheory.probTvDist_bool_prod_eq_half_abs_youdenJ`, `ProbabilityTheory.distributionalAuc_boolCond_eq`): exact `Bool × Bool` confusion table identities, the exact `probTvDist` factorization `2 * P.fst.real {true} * P.fst.real {false} * |youdenJ P|`, the balanced specialization `|youdenJ P| / 2`, and the conditional-score AUC identity `distributionalAuc P₁ P₀ = (1 + youdenJ P) / 2`.

**Main declarations**

- `ProbabilityTheory.observedAgreement`, `ProbabilityTheory.observedAgreement_def`, `ProbabilityTheory.observedAgreement_eq_sum`, `ProbabilityTheory.observedAgreement_mem_Icc`.
- `ProbabilityTheory.chanceAgreement`, `ProbabilityTheory.chanceAgreement_def`, `ProbabilityTheory.chanceAgreement_eq_sum`, `ProbabilityTheory.chanceAgreement_mem_Icc`.
- `ProbabilityTheory.cohenKappa`, `ProbabilityTheory.cohenKappa_def`, `ProbabilityTheory.cohenKappa_prod`, `ProbabilityTheory.cohenKappa_le_one`, `ProbabilityTheory.cohenKappa_eq_one_iff`.
- `ProbabilityTheory.abs_observedAgreement_sub_chanceAgreement_le_probTvDist`, `ProbabilityTheory.abs_observedAgreement_sub_chanceAgreement_div_two_le_probTvDist`, `ProbabilityTheory.one_sub_chanceAgreement_mul_abs_cohenKappa_le_probTvDist`, `ProbabilityTheory.half_mul_one_sub_chanceAgreement_mul_abs_cohenKappa_le_probTvDist`, `ProbabilityTheory.abs_cohenKappa_le_probTvDist_div`, `ProbabilityTheory.abs_cohenKappa_le_two_mul_probTvDist_div`.
- `ProbabilityTheory.binaryTpr`, `ProbabilityTheory.binaryTnr`, `ProbabilityTheory.binaryFpr`, `ProbabilityTheory.binaryFpr_eq_one_sub_binaryTnr`, `ProbabilityTheory.youdenJ`, `ProbabilityTheory.youdenJ_eq_binaryTpr_sub_binaryFpr`, `ProbabilityTheory.youdenJ_mem_Icc`, `ProbabilityTheory.youdenJ_prod`.
- `ProbabilityTheory.probTvDist_bool_prod_eq`, `ProbabilityTheory.abs_observedAgreement_sub_chanceAgreement_bool_eq`, `ProbabilityTheory.probTvDist_bool_prod_eq_half_abs_youdenJ`, `ProbabilityTheory.probTvDist_bool_prod_eq_half_youdenJ`, `ProbabilityTheory.distributionalAuc_boolCond_eq`, `ProbabilityTheory.youdenJ_eq_two_mul_distributionalAuc_boolCond_sub_half`.

**Sources**: [Fleiss, Levin & Paik 2003](https://doi.org/10.1002/0471445428), *Statistical Methods for Rates and Proportions*; [Agresti 2002](https://doi.org/10.1002/0471249688), *Categorical Data Analysis*; [Pepe 2003](https://doi.org/10.1093/oso/9780198509844.001.0001), *The Statistical Evaluation of Medical Tests for Classification and Prediction*; [Fluss, Faraggi & Reiser 2005](https://doi.org/10.1002/bimj.200410135), *Estimation of the Youden Index and its Associated Cutoff Point*


### Margin Alpha-Loss, Higher-Order Derivatives, Convexity Transitions, and Calibration

`PaperLib.Statistics.Classification.AlphaLoss` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Classification/AlphaLoss.lean) · 93 public theorems · 8 definitions · 1,372 lines

Flags: 1 formalization caveat

This module develops the analytic, convex-analytic, and classification-calibration theory of the extended-order margin $\alpha$-loss family $\ell_\alpha : \mathbb{R} \to \mathbb{R}$ for $\alpha \in (0, \infty]$ parameterized by `α : ℝ≥0∞` via the unified exponent $1 - \alpha^{-1}.\mathrm{toReal}$:

1. **Margin $\alpha$-loss and joint continuity** (`ProbabilityTheory.marginAlphaLoss`): unified definition on `ℝ≥0∞` interpolating continuously between the exponential loss at $\alpha = 2^{-1}$ ($e^{-z}$), the logistic loss at $\alpha = 1$ ($-\log \sigma(z)$), and the sigmoid $0$--$1$ surrogate loss at $\alpha = \top$ ($1 - \sigma(z)$), with strict positivity, joint continuity on $(0, \infty] \times \mathbb{R}$, parameter continuity on $(0, \infty]$, and limits at $\alpha = 1$ and $\alpha = \top$.
2. **Higher-order derivatives, smoothness, and $1$-Lipschitzness** (`ProbabilityTheory.marginAlphaLossDeriv`, `ProbabilityTheory.marginAlphaLossDeriv2`, `ProbabilityTheory.marginAlphaLossDeriv3`): closed-form first, second, and third derivatives in sigmoid and rational $e^{-z}$ coordinates, $C^\infty$ smoothness, strict antitonicity for $\alpha > 0$, and $|\ell_\alpha'(z)| < 1$ with global $1$-Lipschitzness for $\alpha \ge 1$.
3. **Convexity and quasiconvexity transitions**: strict convexity on $\mathbb{R}$ for $0 < \alpha \le 1$, full second-derivative sign trichotomy around $\log(1 - \alpha^{-1}.\mathrm{toReal})$ and non-convexity when $\alpha > 1$, and global quasiconvexity for all $\alpha > 0$.
4. **Parity, tail monotonicity, and relative derivative bounds**: reflection and cross-order identities at $\alpha = 1$ and $\alpha = \top$, global second-derivative domination $|\ell_\top''(z)| < |\ell_1''(z)|$, exact tail third-derivative equivalence $|\ell_\top'''(z)| < |\ell_1'''(z)| \iff |z| > \log 2$, and closed-ray strict antitonicity of $|\ell_1''|$, $|\ell_\top''|$, and $|\ell_1'''|$ on $[\log(2 + \sqrt{3}), \infty)$.
5. **Conditional $\alpha$-risk and classification-calibration** (`ProbabilityTheory.condAlphaRisk`, `ProbabilityTheory.condAlphaOptMargin`): unique Bayes-optimal margin $z^*_\alpha(\eta) = \alpha.\mathrm{toReal} \cdot \log(\eta / (1 - \eta))$ and sign trichotomy for $0 < \alpha < \top$, closed-form risk and unconstrained infimum $\min(\eta, 1 - \eta)$ at $\alpha = \top$, constrained nonpositive-agreement infimum $R_\alpha(\eta, 0)$, and strict calibration gap for all $\alpha \in (0, \infty]$.
6. **Concrete evaluation and sharpness witnesses**: exact values at $z = 0$, negative curvature and non-convexity of $\ell_\top$ at $z = -1$, and exact origin third derivatives $\ell_1'''(0) = 0 < 1/8 = \ell_\top'''(0)$.

**Main declarations**

- `ProbabilityTheory.marginAlphaLoss`, `ProbabilityTheory.marginAlphaLoss_def`, `ProbabilityTheory.marginAlphaLoss_top`, `ProbabilityTheory.marginAlphaLoss_one`, `ProbabilityTheory.marginAlphaLoss_half`, `ProbabilityTheory.marginAlphaLoss_ofReal`, `ProbabilityTheory.marginAlphaLoss_eq_inv_sub_mul`, `ProbabilityTheory.marginAlphaLoss_pos`, `ProbabilityTheory.marginAlphaLoss_nonneg`, `ProbabilityTheory.continuousOn_marginAlphaLoss_uncurry`, `ProbabilityTheory.continuousOn_marginAlphaLoss_param`, `ProbabilityTheory.continuous_marginAlphaLoss`, `ProbabilityTheory.tendsto_marginAlphaLoss_one`, `ProbabilityTheory.tendsto_marginAlphaLoss_top`.
- `ProbabilityTheory.marginAlphaLossDeriv`, `ProbabilityTheory.marginAlphaLossDeriv2`, `ProbabilityTheory.marginAlphaLossDeriv3`, `ProbabilityTheory.marginAlphaLossDeriv_eq_exp`, `ProbabilityTheory.marginAlphaLossDeriv2_eq_exp`, `ProbabilityTheory.marginAlphaLossDeriv3_eq_exp`, `ProbabilityTheory.hasDerivAt_marginAlphaLoss`, `ProbabilityTheory.deriv_marginAlphaLoss`, `ProbabilityTheory.hasDerivAt_marginAlphaLossDeriv`, `ProbabilityTheory.deriv_marginAlphaLossDeriv`, `ProbabilityTheory.iteratedDeriv_two_marginAlphaLoss`, `ProbabilityTheory.hasDerivAt_marginAlphaLossDeriv2`, `ProbabilityTheory.deriv_marginAlphaLossDeriv2`, `ProbabilityTheory.iteratedDeriv_three_marginAlphaLoss`, `ProbabilityTheory.contDiff_marginAlphaLoss`, `ProbabilityTheory.contDiff_infty_marginAlphaLoss`, `ProbabilityTheory.marginAlphaLossDeriv_neg`, `ProbabilityTheory.strictAnti_marginAlphaLoss`, `ProbabilityTheory.abs_marginAlphaLossDeriv_lt_one`, `ProbabilityTheory.abs_marginAlphaLossDeriv_le_one`, `ProbabilityTheory.lipschitzWith_one_marginAlphaLoss`.
- `ProbabilityTheory.marginAlphaLossDeriv2_pos_of_le_one`, `ProbabilityTheory.strictConvexOn_marginAlphaLoss`, `ProbabilityTheory.convexOn_marginAlphaLoss`, `ProbabilityTheory.marginAlphaLossDeriv2_lt_zero_iff`, `ProbabilityTheory.marginAlphaLossDeriv2_eq_zero_iff`, `ProbabilityTheory.marginAlphaLossDeriv2_pos_iff`, `ProbabilityTheory.marginAlphaLossDeriv2_top_lt_zero_iff`, `ProbabilityTheory.not_convexOn_marginAlphaLoss`, `ProbabilityTheory.quasiconvexOn_marginAlphaLoss`.
- `ProbabilityTheory.marginAlphaLoss_one_neg`, `ProbabilityTheory.marginAlphaLoss_top_add_neg`, `ProbabilityTheory.marginAlphaLossDeriv_one_neg`, `ProbabilityTheory.marginAlphaLossDeriv2_one_neg`, `ProbabilityTheory.marginAlphaLossDeriv3_one_neg`, `ProbabilityTheory.marginAlphaLossDeriv_top_neg`, `ProbabilityTheory.marginAlphaLossDeriv2_top_neg`, `ProbabilityTheory.marginAlphaLossDeriv3_top_neg`, `ProbabilityTheory.marginAlphaLossDeriv_top_eq_neg_deriv2_one`, `ProbabilityTheory.marginAlphaLossDeriv2_top_eq_neg_deriv3_one`, `ProbabilityTheory.abs_marginAlphaLossDeriv2_top_lt_one`, `ProbabilityTheory.abs_marginAlphaLossDeriv2_top_le_one`, `ProbabilityTheory.abs_marginAlphaLossDeriv3_top_lt_one_iff`, `ProbabilityTheory.abs_marginAlphaLossDeriv3_top_lt_one`, `ProbabilityTheory.abs_marginAlphaLossDeriv3_top_le_one`, `ProbabilityTheory.strictAntiOn_abs_marginAlphaLossDeriv2_one_Ici`, `ProbabilityTheory.strictAntiOn_abs_marginAlphaLossDeriv2_top_Ici`, `ProbabilityTheory.strictAntiOn_abs_marginAlphaLossDeriv3_one_Ici`, `ProbabilityTheory.strictAntiOn_abs_marginAlphaLossDeriv2_one`, `ProbabilityTheory.strictAntiOn_abs_marginAlphaLossDeriv2_top`, `ProbabilityTheory.strictAntiOn_abs_marginAlphaLossDeriv3_one`.
- `ProbabilityTheory.condAlphaRisk`, `ProbabilityTheory.condAlphaRisk_def`, `ProbabilityTheory.condAlphaRisk_nonneg`, `ProbabilityTheory.condAlphaOptMargin`, `ProbabilityTheory.condAlphaOptMargin_def`, `ProbabilityTheory.isMinOn_condAlphaRisk_iff`, `ProbabilityTheory.existsUnique_isMinOn_condAlphaRisk`, `ProbabilityTheory.condAlphaOptMargin_pos_iff`, `ProbabilityTheory.condAlphaOptMargin_neg_iff`, `ProbabilityTheory.condAlphaOptMargin_eq_zero_iff`, `ProbabilityTheory.condAlphaRisk_min_lt_zero`, `ProbabilityTheory.condAlphaRisk_top_eq`, `ProbabilityTheory.condAlphaRisk_top_zero`, `ProbabilityTheory.condAlphaRisk_top_lt_zero_iff`, `ProbabilityTheory.csInf_condAlphaRisk_top_eq_min`, `ProbabilityTheory.csInf_condAlphaRisk_nonpos_eq_zero`, `ProbabilityTheory.sInf_condAlphaRisk_lt_sInf_nonpos`.
- `ProbabilityTheory.marginAlphaLoss_one_zero`, `ProbabilityTheory.marginAlphaLoss_half_zero`, `ProbabilityTheory.marginAlphaLoss_top_zero`, `ProbabilityTheory.marginAlphaLossDeriv2_top_neg_one`, `ProbabilityTheory.not_convexOn_marginAlphaLoss_top`, `ProbabilityTheory.marginAlphaLossDeriv3_one_zero`, `ProbabilityTheory.marginAlphaLossDeriv3_top_zero`, `ProbabilityTheory.abs_marginAlphaLossDeriv3_one_zero_lt_top`.

**Sources**: [Sypherd, Díaz, Sankar & Kairouz 2019](https://doi.org/10.1109/isit.2019.8849796), *A Tunable Loss Function for Binary Classification*; [Sypherd, Díaz, Cava et al. 2022](https://doi.org/10.1109/tit.2022.3169440), *A Tunable Loss Function for Robust Classification: Calibration, Landscape, and Generalization*; [Bartlett, Jordan & McAuliffe 2006](https://doi.org/10.1198/016214505000000907), *Convexity, Classification, and Risk Bounds*


### Class-Conditional Subdistributions, Classification Risk, and Clean-Label Backdoor Poisoning

`PaperLib.Statistics.Classification.BackdoorPoisoning` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Classification/BackdoorPoisoning.lean) · 54 public theorems · 9 definitions · 774 lines

Flags: 1 formalization caveat

Reusable statistical theory for multiclass classification under clean-label backdoor data poisoning on general measurable spaces `(X, Y)` and finite sample index types `κ`:

- **Class-conditional subdistributions and law of total expectation**: conditioning a joint probability measure `D` on the target-class event `{p | p.2 = l}` and its complement `{p | p.2 ≠ l}`, with exact total probability and total expectation decompositions valid across all class priors `η ∈ [0, 1]` including boundary priors `η = 0` and `η = 1`.
- **Classification error, poison error, and empirical log-loss risk**: population and empirical zero-one classification error, additive-trigger backdoor poison population error, surrogate upper bounds via `1 - score` and negative log-likelihood (`-log`), and measurability/range API.
- **Clean-label poisoned sample construction and subset risk inequalities**: additive feature perturbation restricted to a subset `I` of target-class indices, exact sample sum decomposition into poisoned and clean indices, and finite-sample subset-to-total empirical expectation inequalities.

**Main definitions**

- `PaperLib.Statistics.Classification.classCondDist`, `PaperLib.Statistics.Classification.classComplCondDist`: class-conditional and complementary class-conditional subdistributions.
- `PaperLib.Statistics.Classification.misclassIndicator`, `PaperLib.Statistics.Classification.populationClassError`, `PaperLib.Statistics.Classification.empiricalClassError`, `PaperLib.Statistics.Classification.poisonPopulationError`, `PaperLib.Statistics.Classification.empiricalLogLossRisk`: zero-one classification error, additive-trigger poison population error, and empirical negative log-likelihood risk.
- `PaperLib.Statistics.Classification.IsCleanLabelPoisonSubset`, `PaperLib.Statistics.Classification.cleanLabelPoisonedSample`: clean-label poison subset predicate and clean-label poisoned sample construction.

**Main results**

- `PaperLib.Statistics.Classification.measureReal_eq_cond_add_compl`, `PaperLib.Statistics.Classification.integral_eq_cond_add_compl`: total probability and total expectation decompositions across all class priors.
- `PaperLib.Statistics.Classification.poisonPopulationError_le_two_mul_integral_one_sub`, `PaperLib.Statistics.Classification.empiricalExpectation_one_sub_le_empiricalLogLossRisk`: surrogate upper bounds for poison error and empirical log-loss.
- `PaperLib.Statistics.Classification.empiricalExpectation_cleanLabelPoisonedSample_eq_split`, `PaperLib.Statistics.Classification.empiricalExpectation_clean_subset_le_mul`, `PaperLib.Statistics.Classification.empiricalExpectation_poison_subset_le_mul`: poisoned-sample empirical expectation decomposition and finite-sample subset risk inequalities.

**Sources**: [Turner, Tsipras & Mądry 2019](https://doi.org/10.48550/arxiv.1912.02771), *Label-Consistent Backdoor Attacks*; [Shafahi, Huang, Najibi et al. 2018](https://doi.org/10.3929/ethz-b-000460348), *Poison Frogs! Targeted Clean-Label Poisoning Attacks on Neural Networks*; [Devroye, Györfi & Lugosi 1996](https://doi.org/10.1007/978-1-4612-0711-5), *A Probabilistic Theory of Pattern Recognition*


### Multiclass Bayes Risk, Posterior Class Probabilities, and Plug-In Excess Risk Bounds

`PaperLib.Statistics.Classification.BayesRisk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Classification/BayesRisk.lean) · 22 public theorems · 4 definitions · 812 lines

Measure-theoretic multiclass classification risk, conditional class posterior probabilities, Bayes plug-in classifiers, exact pairwise excess risk decomposition, Bayes optimality, and $\ell^\infty$ and $\ell^1$ plug-in excess risk bounds:

1. **Multiclass 0-1 classification risk (`ProbabilityTheory.multiclassRisk`)**: misclassification probability `P.real {ω | g (X ω) ≠ Y ω}`, nonnegativity, and unit upper bound on probability spaces.
2. **Posterior class probabilities (`ProbabilityTheory.IsPosteriorClassProb`)**: measurable class posteriors `π : ι → 𝒳 → ℝ` matching `P.real (X ⁻¹' A ∩ {ω | Y ω = k})` on feature events, automatic Bochner integrability and a.e. nonnegativity, a.e. simplex summation (`ae_sum_posterior_eq_one`), and exact characterization via conditional expectation (`isPosteriorClassProb_iff_condExp`).
3. **Bayes plug-in classifiers (`ProbabilityTheory.IsBayesPlugInClassifier`)**: measurable pointwise maximizers of `π`, constructive measurable existence (`exists_isBayesPlugInClassifier`) via deterministic tie-breaking, and softmax plug-in bridge (`isBayesPlugInClassifier_softmax`, `isBayesPlugInClassifier_uniformSoftmax`).
4. **Risk representation, Bayes optimality, and excess risk bounds**:
- Exact risk formula `multiclassRisk_eq_one_sub_integral`.
- Exact pairwise excess risk decomposition `multiclassRisk_sub_eq_integral_sum`.
- Bayes optimality `multiclassRisk_le_of_isBayesPlugInClassifier`.
- Plug-in excess risk bounds `multiclassRisk_sub_le_two_mul_integral_sup` and `multiclassRisk_sub_le_two_mul_sum_integral`.

**Main declarations**

- `ProbabilityTheory.multiclassRisk`, `ProbabilityTheory.multiclassRisk_def`, `ProbabilityTheory.multiclassRisk_nonneg`, `ProbabilityTheory.multiclassRisk_le_one`, `ProbabilityTheory.multiclassRisk_mem_Icc`, `ProbabilityTheory.multiclassRisk_zero`, `ProbabilityTheory.multiclassRisk_comp_eq_zero`.
- `ProbabilityTheory.IsPosteriorClassProb`, `ProbabilityTheory.isPosteriorClassProb_iff`, `ProbabilityTheory.integrable_comp_of_isPosteriorClassProb`, `ProbabilityTheory.ae_nonneg_comp_of_isPosteriorClassProb`, `ProbabilityTheory.ae_sum_posterior_eq_one`, `ProbabilityTheory.condExp_indicator_eq_of_isPosteriorClassProb`, `ProbabilityTheory.isPosteriorClassProb_iff_condExp`.
- `ProbabilityTheory.IsBayesPlugInClassifier`, `ProbabilityTheory.isBayesPlugInClassifier_def`, `ProbabilityTheory.isBayesPlugInClassifier_iff`, `ProbabilityTheory.exists_isBayesPlugInClassifier`, `ProbabilityTheory.isBayesPlugInClassifier_softmax`, `ProbabilityTheory.isBayesPlugInClassifier_uniformSoftmax`.
- `ProbabilityTheory.multiclassRisk_eq_one_sub_integral`, `ProbabilityTheory.multiclassRisk_sub_eq_integral_sum`, `ProbabilityTheory.multiclassRisk_le_of_isBayesPlugInClassifier`, `ProbabilityTheory.multiclassRisk_sub_le_two_mul_integral_sup`, `ProbabilityTheory.multiclassRisk_sub_le_two_mul_sum_integral`.

**Sources**: [Devroye, Györfi & Lugosi 1996](https://doi.org/10.1007/978-1-4612-0711-5), *A Probabilistic Theory of Pattern Recognition*; [Hastie, Tibshirani & Friedman 2009](https://doi.org/10.1007/978-0-387-84858-7), *The Elements of Statistical Learning*


### Unit-Variance Binormal ROC Curves, Single-Point Calibration, and Gaussian AUC

`PaperLib.Statistics.Classification.BinormalRoc` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Classification/BinormalRoc.lean) · 79 public theorems · 6 definitions · 785 lines

This module develops the unit-variance binormal Receiver Operating Characteristic (ROC) model, single-point sensitivity-specificity calibration, and the Gaussian Mann--Whitney--Wilcoxon distributional area-under-the-curve (AUC) identity under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.binormalFpr`, `ProbabilityTheory.binormalSpec`, `ProbabilityTheory.binormalTpr`, `ProbabilityTheory.binormalFpr_eq_one_sub_cdf`, `ProbabilityTheory.binormalFpr_eq_cdf_neg`, `ProbabilityTheory.binormalSpec_add_binormalFpr`, `ProbabilityTheory.binormalTpr_eq_cdf`, `ProbabilityTheory.binormalFpr_mem_Ioo`, `ProbabilityTheory.binormalSpec_mem_Ioo`, `ProbabilityTheory.binormalTpr_mem_Ioo`, `ProbabilityTheory.strictAnti_binormalFpr`, `ProbabilityTheory.strictMono_binormalSpec`, `ProbabilityTheory.strictAnti_binormalTpr`, `ProbabilityTheory.strictMono_binormalTpr_sep`, `ProbabilityTheory.tendsto_binormalFpr_atTop`, `ProbabilityTheory.tendsto_binormalFpr_atBot`, `ProbabilityTheory.tendsto_binormalSpec_atTop`, `ProbabilityTheory.tendsto_binormalSpec_atBot`, `ProbabilityTheory.tendsto_binormalTpr_atTop`, `ProbabilityTheory.tendsto_binormalTpr_atBot`.
- `ProbabilityTheory.binormalRocCurve`, `ProbabilityTheory.binormalRocCurve_zero`, `ProbabilityTheory.binormalRocCurve_one`, `ProbabilityTheory.binormalRocCurve_of_mem_Ioo`, `ProbabilityTheory.binormalRocCurve_mem_Icc`, `ProbabilityTheory.binormalRocCurve_mem_Ioo`, `ProbabilityTheory.binormalRocCurve_binormalFpr`, `ProbabilityTheory.binormalRocCurve_zero_sep`, `ProbabilityTheory.lt_binormalRocCurve_of_pos`, `ProbabilityTheory.strictMonoOn_binormalRocCurve`, `ProbabilityTheory.continuous_binormalRocCurve`.
- `ProbabilityTheory.binormalCalibThresh`, `ProbabilityTheory.binormalCalibSep`, `ProbabilityTheory.binormalSpec_binormalCalibThresh`, `ProbabilityTheory.binormalFpr_binormalCalibThresh`, `ProbabilityTheory.binormalTpr_binormalCalibSep_binormalCalibThresh`, `ProbabilityTheory.binormalRocCurve_binormalCalibSep_one_sub`, `ProbabilityTheory.eq_binormalCalib_iff`, `ProbabilityTheory.binormalCalibSep_pos_iff`, `ProbabilityTheory.strictMonoOn_binormalCalibSep_left`, `ProbabilityTheory.strictMonoOn_binormalCalibSep_right`.
- `ProbabilityTheory.distributionalAuc_gaussianReal_binormal`, `ProbabilityTheory.one_half_lt_distributionalAuc_gaussianReal_iff`, `ProbabilityTheory.integrableOn_binormalRocCurve_Icc`, `ProbabilityTheory.setIntegral_binormalRocCurve_Icc`.

**Sources**: [Pepe 2003](https://doi.org/10.1093/oso/9780198509844.001.0001), *The Statistical Evaluation of Medical Tests for Classification and Prediction*; [Hanley & McNeil 1982](https://doi.org/10.1148/radiology.143.1.7063747), *The meaning and use of the area under a receiver operating characteristic (ROC) curve.*


### Binary Confusion Matrices, Classification Accuracy, and Matthews Correlation Coefficient

`PaperLib.Statistics.Classification.ConfusionMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Classification/ConfusionMatrix.lean) · 85 public theorems · 9 definitions · 937 lines

Flags: 2 formalization caveats

Finite-sample binary confusion-matrix counts, classification accuracy, and Matthews correlation coefficient (Yule's $\phi$-coefficient) over arbitrary finite index types `[Fintype ι]`:

1. **Binary confusion-matrix counts** (`ProbabilityTheory.truePosCount`, `ProbabilityTheory.trueNegCount`, `ProbabilityTheory.falsePosCount`, `ProbabilityTheory.falseNegCount`): counts of `(obs i, pred i)` pairs on `ι → Bool`, four-way sample partition, marginal and agreement decompositions, swap duality, label-negation symmetries, and bijection invariance.
2. **Classification accuracy** (`ProbabilityTheory.accuracyCounts`, `ProbabilityTheory.accuracy`): contingency-table and finite-sample accuracy, `[0, 1]` bounds, agreement-rate representation, swap and simultaneous-negation invariance, bijection invariance, nonempty complement under label negation, and exact `= 1` / `= 0` boundary characterizations.
3. **Matthews correlation coefficient** (`ProbabilityTheory.matthewsDenomSq`, `ProbabilityTheory.matthewsCorrCounts`, `ProbabilityTheory.matthewsCorr`): squared marginal product, Lagrange-type polynomial identity (`ProbabilityTheory.matthewsDenomSq_sub_sq`), determinant bound (`ProbabilityTheory.abs_sub_le_sqrt_matthewsDenomSq`), `[-1, 1]` bounds, symmetries and anti-symmetries under label negation, non-degeneracy characterization (`ProbabilityTheory.matthewsDenomSq_pos_iff`), and exact `= 1` / `= -1` boundary characterizations.
4. **Concrete four-point witnesses**: exact evaluations on `Fin 4` for perfect agreement, complete reversal, and an asymmetric contingency table (`AC = 3 / 4`, `MCC = 1 / Real.sqrt 3`).

**Main declarations**

- `ProbabilityTheory.truePosCount`, `ProbabilityTheory.trueNegCount`, `ProbabilityTheory.falsePosCount`, `ProbabilityTheory.falseNegCount`, `ProbabilityTheory.truePosCount_add_trueNegCount_add_falsePosCount_add_falseNegCount`.
- `ProbabilityTheory.accuracyCounts`, `ProbabilityTheory.accuracy`, `ProbabilityTheory.accuracy_eq_card_filter_div`, `ProbabilityTheory.accuracyCounts_mem_Icc`, `ProbabilityTheory.accuracy_nonneg`, `ProbabilityTheory.accuracy_le_one`, `ProbabilityTheory.accuracy_mem_Icc`, `ProbabilityTheory.accuracy_symm`, `ProbabilityTheory.accuracy_self`, `ProbabilityTheory.accuracy_neg_right`, `ProbabilityTheory.accuracy_neg_both`, `ProbabilityTheory.accuracy_comp_equiv`, `ProbabilityTheory.accuracy_eq_one_iff`, `ProbabilityTheory.accuracy_eq_zero_iff`.
- `ProbabilityTheory.matthewsDenomSq`, `ProbabilityTheory.matthewsCorrCounts`, `ProbabilityTheory.matthewsCorr`, `ProbabilityTheory.matthewsDenomSq_sub_sq`, `ProbabilityTheory.abs_sub_le_sqrt_matthewsDenomSq`, `ProbabilityTheory.matthewsCorrCounts_mem_Icc`, `ProbabilityTheory.matthewsCorrCounts_eq_one_iff`, `ProbabilityTheory.matthewsCorrCounts_eq_neg_one_iff`, `ProbabilityTheory.matthewsCorr_mem_Icc`, `ProbabilityTheory.matthewsCorr_symm`, `ProbabilityTheory.matthewsCorr_neg_both`, `ProbabilityTheory.matthewsCorr_neg_right`, `ProbabilityTheory.matthewsCorr_neg_left`, `ProbabilityTheory.matthewsCorr_comp_equiv`, `ProbabilityTheory.matthewsDenomSq_pos_iff`, `ProbabilityTheory.matthewsCorr_eq_one_iff`, `ProbabilityTheory.matthewsCorr_eq_neg_one_iff`.

**Sources**: [Chicco & Jurman 2020](https://doi.org/10.1186/s12864-019-6413-7), *The advantages of the Matthews correlation coefficient (MCC) over F1 score and accuracy in binary classification evaluation*; [Chicco, Tötsch & Jurman 2021](https://doi.org/10.1186/s13040-021-00244-z), *The Matthews correlation coefficient (MCC) is more reliable than balanced accuracy, bookmaker informedness, and markedness in two-class confusion matrix evaluation*; [Agresti 2002](https://doi.org/10.1002/0471249688), *Categorical Data Analysis*


### Binary Confusion Matrices and Classification Metrics

`PaperLib.Statistics.Classification.ConfusionMatrix.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Classification/ConfusionMatrix/Basic.lean) · 97 public theorems · 15 definitions · 835 lines

Flags: 2 formalization caveats

Finite-sample binary confusion matrices (`ProbabilityTheory.ConfusionMatrix`) parameterized by nonnegative integer cell counts $(\mathrm{TP}, \mathrm{FN}, \mathrm{FP}, \mathrm{TN}) \in \mathbb{N}^4$, marginal and total counts, real-valued binary classification metrics, exact identities and boundary characterizations under positivity guards, an empirical classifier bridge (`ProbabilityTheory.confusionMatrixOfClassifier`) linking directly to `ProbabilityTheory.classificationAccuracy`, and concrete balanced, imbalanced, and sharpness witnesses.

**Main declarations**

- `ProbabilityTheory.ConfusionMatrix`, `ProbabilityTheory.ConfusionMatrix.eta`: extensional four-entry binary confusion matrix structure $(\mathrm{TP}, \mathrm{FN}, \mathrm{FP}, \mathrm{TN})$.
- `ProbabilityTheory.ConfusionMatrix.posTotal`, `ProbabilityTheory.ConfusionMatrix.negTotal`, `ProbabilityTheory.ConfusionMatrix.predPosTotal`, `ProbabilityTheory.ConfusionMatrix.predNegTotal`, `ProbabilityTheory.ConfusionMatrix.total`, `ProbabilityTheory.ConfusionMatrix.total_eq_posTotal_add_negTotal`, `ProbabilityTheory.ConfusionMatrix.total_eq_predPosTotal_add_predNegTotal`: actual and predicted marginal counts and total sample count decompositions.
- `ProbabilityTheory.ConfusionMatrix.accuracy`, `ProbabilityTheory.ConfusionMatrix.truePositiveRate`, `ProbabilityTheory.ConfusionMatrix.trueNegativeRate`, `ProbabilityTheory.ConfusionMatrix.falsePositiveRate`, `ProbabilityTheory.ConfusionMatrix.falseNegativeRate`, `ProbabilityTheory.ConfusionMatrix.balancedAccuracy`, `ProbabilityTheory.ConfusionMatrix.precision`, `ProbabilityTheory.ConfusionMatrix.f1Score`: real-valued classification metrics with unconditional $[0, 1]$ bounds (`*_nonneg`, `*_le_one`, `*_mem_Icc`).
- `ProbabilityTheory.ConfusionMatrix.truePositiveRate_add_falseNegativeRate`, `ProbabilityTheory.ConfusionMatrix.trueNegativeRate_add_falsePositiveRate`, `ProbabilityTheory.ConfusionMatrix.accuracy_eq_weighted_tpr_tnr`, `ProbabilityTheory.ConfusionMatrix.accuracy_eq_balancedAccuracy_of_balanced`, `ProbabilityTheory.ConfusionMatrix.accuracy_eq_one_iff`, `ProbabilityTheory.ConfusionMatrix.balancedAccuracy_eq_one_iff`, `ProbabilityTheory.ConfusionMatrix.f1Score_eq_two_mul_precision_mul_tpr_div`: exact rate-complement laws, class-prior decomposition of accuracy, balanced-class coincidence, unit-score characterizations, and the $F_1$ harmonic-mean identity.
- `ProbabilityTheory.confusionMatrixOfClassifier`, `ProbabilityTheory.total_confusionMatrixOfClassifier`, `ProbabilityTheory.posTotal_confusionMatrixOfClassifier`, `ProbabilityTheory.negTotal_confusionMatrixOfClassifier`, `ProbabilityTheory.accuracy_confusionMatrixOfClassifier_eq`: empirical confusion matrix of a Boolean classifier on a finite sample and exact accuracy bridge to `ProbabilityTheory.classificationAccuracy`.
- `ProbabilityTheory.exists_nontrivial_balanced_confusionMatrix`, `ProbabilityTheory.exists_nontrivial_imbalanced_confusionMatrix`, `ProbabilityTheory.exists_nontrivial_confusionMatrixOfClassifier`, `ProbabilityTheory.exists_confusionMatrix_guard_sharpness`: concrete balanced, imbalanced ($\mathrm{BalancedAccuracy} \ne \mathrm{Accuracy}$), empirical, and denominator-guard witnesses.

**Sources**: [Fawcett 2005](https://doi.org/10.1016/j.patrec.2005.10.010), *An introduction to ROC analysis*; [Chicco, Tötsch & Jurman 2021](https://doi.org/10.1186/s13040-021-00244-z), *The Matthews correlation coefficient (MCC) is more reliable than balanced accuracy, bookmaker informedness, and markedness in two-class confusion matrix evaluation*; [Agresti 2002](https://doi.org/10.1002/0471249688), *Categorical Data Analysis*


### Binary Confusion-Matrix Classification Metrics

`PaperLib.Statistics.Classification.ConfusionMetrics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Classification/ConfusionMetrics.lean) · 8 public theorems · 4 definitions · 293 lines

Flags: 2 formalization caveats

Reusable statistical infrastructure for confusion-matrix binary classification metrics over `ℝ`: accuracy ($\mathrm{AC}$), precision ($\mathrm{PR}$), recall ($\mathrm{RE}$), and Matthews correlation coefficient ($\mathrm{MCC}$), together with exact range bounds ($\mathrm{AC}, \mathrm{PR}, \mathrm{RE} \in [0, 1]$ and $\mathrm{MCC} \in [-1, 1]$), boundary characterizations, and label-swap symmetry.

**Main declarations**

- **Confusion-matrix metrics**: `Statistics.binaryAccuracy`, `Statistics.binaryPrecision`, `Statistics.binaryRecall`, `Statistics.matthewsCorrCoeff`.
- **Range bounds and characterizations**: `Statistics.binaryAccuracy_mem_Icc`, `Statistics.binaryAccuracy_eq_one_iff`, `Statistics.binaryAccuracy_eq_zero_iff`, `Statistics.binaryPrecision_mem_Icc`, `Statistics.binaryPrecision_eq_one_iff`, `Statistics.binaryRecall_mem_Icc`, `Statistics.binaryRecall_eq_one_iff`, `Statistics.matthews_denom_sub_sq_num`, `Statistics.matthewsCorrCoeff_mem_Icc`, `Statistics.matthewsCorrCoeff_eq_one_of_perfect`, `Statistics.matthewsCorrCoeff_eq_neg_one_of_inverted`, `Statistics.matthewsCorrCoeff_swap_classes`, `Statistics.matthewsCorrCoeff_flip_pred`.

**Sources**: [Chicco & Jurman 2020](https://doi.org/10.1186/s12864-019-6413-7), *The advantages of the Matthews correlation coefficient (MCC) over F1 score and accuracy in binary classification evaluation*; [Fawcett 2005](https://doi.org/10.1016/j.patrec.2005.10.010), *An introduction to ROC analysis*


### Fleiss's Kappa for Multi-Rater Nominal Agreement

`PaperLib.Statistics.Classification.FleissKappa` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Classification/FleissKappa.lean) · 36 public theorems · 5 definitions · 661 lines

Flags: 1 formalization caveat

Reusable statistical infrastructure for Fleiss's $\kappa$ coefficient (Fleiss, 1971) measuring inter-rater reliability across $n$ items, $m$ nominal categories, and $N$ raters per item over finite item and category types `ι` and `κ`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Statistics.fleissCategoryProportion`: overall proportion $C_j = \frac{1}{N |\iota|} \sum_{i \in \iota} P(d_i, c_j)$ of ratings assigned to category `j`.
- `Statistics.fleissItemAgreement`: proportion $R_i = \frac{1}{\binom{N}{2}} \sum_{j \in \kappa} \binom{P(d_i, c_j)}{2}$ of agreeing rater pairs on item `i`.
- `Statistics.fleissExpectedAgreement`: expected chance pair agreement $C_E = \sum_{j \in \kappa} C_j^2$.
- `Statistics.fleissObservedAgreement`: mean observed pair agreement $\overline{R} = \frac{1}{|\iota|} \sum_{i \in \iota} R_i$.
- `Statistics.fleissKappa`: Fleiss's $\kappa = (\overline{R} - C_E) / (1 - C_E)$.

**Main results**

- `Statistics.sum_fleissCategoryProportion`, `Statistics.fleissCategoryProportion_mem_Icc`: unit sum and $[0, 1]$ range bounds for category proportions.
- `Statistics.fleissItemAgreement_mem_Icc`, `Statistics.fleissItemAgreement_eq_one_iff`: $[0, 1]$ range bounds and unanimous-item characterization for item pair agreement.
- `Statistics.fleissExpectedAgreement_mem_Icc`, `Statistics.fleissExpectedAgreement_eq_one_iff`: $[0, 1]$ range bounds and single-category concentration characterization for $C_E$.
- `Statistics.fleissObservedAgreement_mem_Icc`, `Statistics.fleissObservedAgreement_eq_one_iff`: $[0, 1]$ range bounds and unanimous-table characterization for $\overline{R}$.
- `Statistics.fleissKappa_le_one`, `Statistics.fleissKappa_eq_one_iff`, `Statistics.fleissKappa_pos_iff`, `Statistics.fleissKappa_eq_zero_iff`, `Statistics.fleissKappa_neg_iff`, `Statistics.fleissKappa_ge_neg_div`: upper bound $\kappa \le 1$, extremal and sign characterizations, and marginal-dependent lower bound $-C_E / (1 - C_E) \le \kappa$.
- `Statistics.fleissKappa_perfect_example`, `Statistics.fleissKappa_disagreement_example`, `Statistics.fleissKappa_chance_example`, `Statistics.fleissKappa_partial_example`: concrete evaluations for $\kappa \in \{1, -1, 0, 1 / 4\}$.

**Sources**: [Fleiss, Levin & Paik 2003](https://doi.org/10.1002/0471445428), *Statistical Methods for Rates and Proportions*; [Falotico & Quatto 2014](https://doi.org/10.1007/s11135-014-0003-1), *Fleiss’ kappa statistic without paradoxes*; [Agresti 2002](https://doi.org/10.1002/0471249688), *Categorical Data Analysis*


### Linear Discriminant Analysis, Scatter Matrices, and the Fisher–Rayleigh Quotient

`PaperLib.Statistics.Classification.LinearDiscriminant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Classification/LinearDiscriminant.lean) · 61 public theorems · 13 definitions · 813 lines

Flags: 1 formalization caveat

Finite-sample algebraic, spectral-rank, and variational theory of multi-class Linear Discriminant Analysis over real feature spaces `δ → ℝ`, proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Statistics.classMean`, `PaperLib.Statistics.overallMean`, `PaperLib.Statistics.classFiber`: sample centroids and class-label fibers.
- `PaperLib.Statistics.classScatter`, `PaperLib.Statistics.centeredClassMatrix`, `PaperLib.Statistics.withinClassScatter`, `PaperLib.Statistics.betweenClassScatter`, `PaperLib.Statistics.totalScatter`: empirical scatter matrices and centered class data matrix.
- `PaperLib.Statistics.translateRows`: uniform row translation of a data matrix.
- `PaperLib.Statistics.fisherRayleighQuotient`, `PaperLib.Statistics.fisherRayleighFDeriv`: generalized Fisher–Rayleigh quotient and its Fréchet differential.

**Main results**

- `PaperLib.Statistics.sum_card_eq_card`, `PaperLib.Statistics.sum_card_smul_classMean`, `PaperLib.Statistics.overallMean_eq_weighted_sum_classMean`, `PaperLib.Statistics.transpose_centeredClassMatrix_mul_self`: partition centroid identities and centered Gram factorization $M_S^\top M_S = S_S$.
- `PaperLib.Statistics.classScatter_mul`, `PaperLib.Statistics.withinClassScatter_mul`, `PaperLib.Statistics.betweenClassScatter_mul`, `PaperLib.Statistics.totalScatter_mul`, `PaperLib.Statistics.betweenClassScatter_translateRows`: projection congruence and uniform row-translation invariance.
- `PaperLib.Statistics.posSemidef_withinClassScatter`, `PaperLib.Statistics.posSemidef_betweenClassScatter`, `PaperLib.Statistics.withinClassScatter_add_betweenClassScatter`, `PaperLib.Statistics.rank_betweenClassScatter_le`: positive semidefiniteness, ANOVA scatter decomposition $S_w + S_b = S_t$, and between-class rank bound $\mathrm{rank}(S_b) \le |\kappa|-1$.
- `PaperLib.Statistics.hasFDerivAt_fisherRayleighQuotient`, `PaperLib.Statistics.fderiv_fisherRayleighQuotient_eq_zero_iff`, `PaperLib.Statistics.fisherRayleighQuotient_le_of_quadForm_le`, `PaperLib.Statistics.fisherRayleighQuotient_eq_of_genEigenvec`: Fréchet stationarity and generalized eigenvalue optimality for the Fisher–Rayleigh quotient.

**Sources**: [Fisher 1936](https://doi.org/10.1111/j.1469-1809.1936.tb02137.x), *THE USE OF MULTIPLE MEASUREMENTS IN TAXONOMIC PROBLEMS*; [Rao 1948](https://doi.org/10.1111/j.2517-6161.1948.tb00008.x), *The Utilization of Multiple Measurements in Problems of Biological Classification*; [Pattern Classification 2012](https://doi.org/10.1007/978-1-4419-1428-6_5195), *Pattern Classification*; [Hastie, Tibshirani & Friedman 2009](https://doi.org/10.1007/978-0-387-84858-7), *The Elements of Statistical Learning*


### Binary Classification Margin Losses and Fisher Consistency

`PaperLib.Statistics.Classification.MarginLoss` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Classification/MarginLoss.lean) · 43 public theorems · 4 definitions · 667 lines

Given a margin loss $V \colon \mathbb{R} \to \mathbb{R}$ scoring real-valued classifier predictions $u \in \mathbb{R}$ via $V(y u)$ on binary labels $y \in \{-1, +1\}$, this module develops the pointwise binary conditional risk $C_V(p, u) = p V(u) + (1 - p) V(-u)$ at positive-class posterior probability $p \in [0, 1]$, the binary Fisher consistency criterion `PaperLib.Statistics.IsFisherConsistent` (classification calibration via the Bartlett--Jordan--McAuliffe infimum-gap condition), upper-truncated margin losses, and canonical margin losses (hinge loss, $\psi$-loss, exponential loss, and logistic loss) together with their Lipschitz regularity, Bayes conditional risk minima, margin saturation, and Fisher consistency, as well as non-consistency counterexamples for constant, linear, and inverted sigmoid losses. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Statistics.binaryConditionalRisk`: pointwise binary conditional risk $C_V(p, u) = p V(u) + (1 - p) V(-u)$.
- `PaperLib.Statistics.IsFisherConsistent`: binary Fisher consistency (classification calibration) requiring a strict conditional-risk gap over wrong-sign margins for every $p \in [0, 1] \setminus \{1 / 2\}$.
- `PaperLib.Statistics.truncMarginLoss`: upper-truncated margin loss $\min(V(u), B)$.
- `PaperLib.Statistics.psiLoss`: truncated hinge ($\psi$) loss $\min(1, \max(0, 1 - u))$ of Shen, Tseng, Zhang, and Wong (2003).

**Main results**

- `PaperLib.Statistics.binaryConditionalRisk_symm`, `PaperLib.Statistics.isFisherConsistent_of_gt_half`, `PaperLib.Statistics.IsFisherConsistent.pos_of_gt_half`, `PaperLib.Statistics.IsFisherConsistent.neg_of_lt_half`, `PaperLib.Statistics.isFisherConsistent_iff_sInf_lt`: label-flip symmetry $(p, u) \mapsto (1 - p, -u)$, reduction to $p \in (1 / 2, 1]$, global-minimizer sign consequences, and equivalence with the `sInf` gap condition when bounded below.
- `PaperLib.Statistics.lipschitzWith_truncMarginLoss`, `PaperLib.Statistics.continuous_truncMarginLoss`: preservation of Lipschitz constants and continuity under upper truncation.
- `PaperLib.Statistics.binaryConditionalRisk_hingeLoss_opt`, `PaperLib.Statistics.two_mul_min_le_binaryConditionalRisk_hingeLoss`, `PaperLib.Statistics.isFisherConsistent_hingeLoss`: exact Bayes conditional risk $2 \min(p, 1 - p)$ and Fisher consistency of `Optimization.hingeLoss`.
- `PaperLib.Statistics.lipschitzWith_one_psiLoss`, `PaperLib.Statistics.continuous_psiLoss`, `PaperLib.Statistics.binaryConditionalRisk_psiLoss_eq_min_of_one_le`, `PaperLib.Statistics.binaryConditionalRisk_psiLoss_eq_min_of_le_neg_one`, `PaperLib.Statistics.min_le_binaryConditionalRisk_psiLoss`, `PaperLib.Statistics.isFisherConsistent_psiLoss`: $1$-Lipschitz regularity, exact Bayes conditional risk $\min(p, 1 - p)$ with margin saturation on $[1, \infty)$ and $(-\infty, -1]$, and Fisher consistency of `PaperLib.Statistics.psiLoss`.
- `PaperLib.Statistics.isFisherConsistent_exp`, `PaperLib.Statistics.isFisherConsistent_logistic`: Fisher consistency of the exponential and logistic losses across all $p \in [0, 1] \setminus \{1 / 2\}$, including $p \in \{0, 1\}$.
- `PaperLib.Statistics.not_isFisherConsistent_const`, `PaperLib.Statistics.not_isFisherConsistent_id`, `PaperLib.Statistics.not_isFisherConsistent_sigmoid`, `PaperLib.Statistics.hingeLoss_and_psiLoss_neg_one`: non-consistency of constant, linear, and inverted sigmoid losses, and explicit evaluations separating unbounded hinge loss from bounded $\psi$-loss.

**Sources**: [Bartlett, Jordan & McAuliffe 2006](https://doi.org/10.1198/016214505000000907), *Convexity, Classification, and Risk Bounds*; [Shen, Tseng, Zhang & Wong 2003](https://doi.org/10.1198/016214503000000639), *On ψ-Learning*; [Zhang 2004](https://doi.org/10.1214/aos/1079120130), *Statistical behavior and consistency of classification methods based on convex risk minimization*


### Gaussian Randomized Smoothing and Certified Robustness

`PaperLib.Statistics.Classification.RandomizedSmoothing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Classification/RandomizedSmoothing.lean) · 47 public theorems · 4 definitions · 990 lines

Isotropic Gaussian randomized smoothing for multi-class classifiers on finite-dimensional real inner product spaces, proving the Gaussian Half-Space Neyman–Pearson Lemma, the Cohen–Rosenfeld–Kolter (2019) $\ell_2$-certified robustness radii, exact finite-sample Clopper–Pearson Monte Carlo certification soundness, and planar half-space tightness witnesses.

**Main declarations**

- `PaperLib.Statistics.gaussianPerturb`, `PaperLib.Statistics.gaussianPerturb_def`, `PaperLib.Statistics.isProbabilityMeasure_gaussianPerturb`, `PaperLib.Statistics.isGaussian_gaussianPerturb`, `PaperLib.Statistics.gaussianPerturb_zero`, `PaperLib.Statistics.gaussianPerturb_eq_multivariateGaussian`: isotropic Gaussian perturbation law `(stdGaussian E).map (fun δ ↦ x + σ • δ)`.
- `PaperLib.Statistics.smoothClassProb`, `PaperLib.Statistics.smoothClassProb_def`, `PaperLib.Statistics.smoothClassProb_nonneg`, `PaperLib.Statistics.smoothClassProb_le_one`, `PaperLib.Statistics.smoothClassProb_eq_stdGaussian_map`, `PaperLib.Statistics.sum_smoothClassProb_eq_one`, `PaperLib.Statistics.randomizedSmooth`, `PaperLib.Statistics.randomizedSmooth_def`, `PaperLib.Statistics.le_smoothClassProb_randomizedSmooth`, `PaperLib.Statistics.randomizedSmooth_eq_of_lt`, `PaperLib.Statistics.randomizedSmooth_eq_of_gt_half`: smoothed class probabilities and majority-vote classifier.
- `PaperLib.Statistics.gaussianQuantile`, `PaperLib.Statistics.gaussianQuantile_def`, `PaperLib.Statistics.gaussianQuantile_half`, `PaperLib.Statistics.cdf_gaussianQuantile`, `PaperLib.Statistics.gaussianQuantile_cdf`, `PaperLib.Statistics.strictMonoOn_gaussianQuantile`, `PaperLib.Statistics.gaussianQuantile_one_sub`, `PaperLib.Statistics.gaussianQuantile_pos_of_gt_half`: standard Gaussian quantile function `Φ⁻¹` and inversion / symmetry / monotonicity API.
- `PaperLib.Statistics.measureReal_stdGaussian_map_add_ge_halfSpace`, `PaperLib.Statistics.measureReal_stdGaussian_map_add_le_halfSpace`, `PaperLib.Statistics.smoothClassProb_add_ge_cdf`, `PaperLib.Statistics.smoothClassProb_add_le_cdf`: Gaussian Half-Space Neyman–Pearson Lemma and shifted class-probability bounds.
- `PaperLib.Statistics.cohen_certifiedRadius`, `PaperLib.Statistics.cohen_certifiedRadius_binary`, `PaperLib.Statistics.cohen_certifiedRadius_of_eq_one`: Cohen–Rosenfeld–Kolter certified $\ell_2$-radius theorems under standard Lean axioms.
- `PaperLib.Statistics.smoothClassProb_clopperPearsonLower_coverage`, `PaperLib.Statistics.cohen_certifiedRadius_clopperPearson`, `PaperLib.Statistics.cohen_certifiedRadius_clopperPearson_of_gt_half`: exact finite-sample Clopper–Pearson lower-bound coverage and Monte Carlo certification soundness for i.i.d. standard Gaussian samples.
- `PaperLib.Statistics.smoothClassProb_halfSpace_fin2_one`, `PaperLib.Statistics.smoothClassProb_halfSpace_fin2_zero`, `PaperLib.Statistics.randomizedSmooth_halfSpace_fin2_certified`, `PaperLib.Statistics.randomizedSmooth_halfSpace_fin2_sharpness`: concrete 2-dimensional half-space classifier evaluations, positive certified radius, and exact tightness witness.

**Sources**: [Cohen, Rosenfeld & Kolter 2019](https://arxiv.org/abs/1902.02918), *Certified Adversarial Robustness via Randomized Smoothing*; [Clopper & Pearson 1934](https://doi.org/10.1093/biomet/26.4.404), *The Use of Confidence or Fiducial Limits Illustrated in the Case of the Binomial*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*


### Relative-Margin, PERM Two-Stage, and Smoothed Multiclass Surrogate Losses

`PaperLib.Statistics.Classification.RelativeMargin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Classification/RelativeMargin.lean) · 64 public theorems · 12 definitions · 706 lines

Reusable theory of multiclass relative-margin-based surrogate losses, permutation-equivariant relative-margin-based (PERM) two-stage surrogates, and kernel-smoothed and product-smoothed multiclass surrogate losses built on `PaperLib.Statistics.Classification.SurrogateLoss`.

**Main definitions**

- `Statistics.Classification.relDiffFirst`, `embedRelScore`: relative-margin coordinate differences `j ↦ x 0 - x j.succ` and canonical right-inverse embedding `g ↦ (0, -g)`.
- `Statistics.Classification.HasRelativeMarginTemplate`, `IsRelativeMarginSurrogate`: characterization of relative-margin-based multiclass surrogates via shift invariance.
- `Statistics.Classification.pairDiffDrop`, `IsTwoStagePermSymmetric`, `HasTwoStagePermTemplate`, `IsTwoStagePermSurrogate`: pairwise margin drops and permutation-equivariant relative-margin-based two-stage surrogates.
- `Statistics.Classification.cdfOfDensity`, `kernelSurrogate`, `productSurrogate`, `productSurrogateTemplate`: cumulative distribution functions of densities, kernel-smoothed multiclass surrogates, and product-based smoothed surrogates with explicit relative-margin templates.

**Sources**: [Tewari & Bartlett 2005](https://doi.org/10.1007/11503415_10), *On the Consistency of Multiclass Classification Methods*; [Zhang 2004](https://doi.org/10.1214/aos/1079120130), *Statistical behavior and consistency of classification methods based on convex risk minimization*; [Ramaswamy & Agarwal 2014](https://doi.org/10.48550/arxiv.1408.2764), *Convex Calibration Dimension for Multiclass Loss Matrices*; [Duchi, Khosravi & Ruan 2018](https://doi.org/10.1214/17-aos1657), *Multiclass classification, information, divergence and surrogate risk*


### Empirical and Distributional ROC Curves, Trapezoidal Integration, and Mann–Whitney AUC

`PaperLib.Statistics.Classification.RocAuc` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Classification/RocAuc.lean) · 73 public theorems · 6 definitions · 909 lines

Flags: 1 formalization caveat

Finite-sample and measure-theoretic Receiver Operating Characteristic (ROC) analysis and the Area Under the ROC Curve (AUC) over arbitrary finite index types `[Fintype ι₁] [Fintype ι₂]` and Borel measures on `ℝ`:

1. **Empirical threshold classifier rates** (`ProbabilityTheory.empiricalTpr`, `ProbabilityTheory.empiricalFpr`): threshold exceedance proportions, `[0, 1]` bounds, threshold antitonicity, score monotonicity, exact `= 1` / `= 0` boundary characterizations, strict-monotone and permutation invariance, and `Set.Ioi` tail identification with `TauCeti.Probability.empiricalMeasureOfFintype`.
2. **ROC comparison kernel and empirical Mann–Whitney–Wilcoxon AUC** (`ProbabilityTheory.rocIndicator`, `ProbabilityTheory.empiricalAuc`): tie-adjusted pairwise kernel (`1`, `1 / 2`, `0`), product-measure integrability, normalized pairwise AUC, `[0, 1]` bounds, swap complement (`empiricalAuc pos neg + empiricalAuc neg pos = 1`), chance self-AUC `1 / 2`, complete-separation characterizations (`= 1` and `= 0`), strict-monotone invariance, strict-antitone reflection, score monotonicity, and permutation invariance.
3. **Exact trapezoidal ROC area equivalence** (`ProbabilityTheory.trapezoidalRocArea`, `ProbabilityTheory.trapezoidalRocArea_eq_empiricalAuc`, `ProbabilityTheory.exists_trapezoidalRocArea_eq_empiricalAuc`): Fawcett's trapezoidal rule theorem equating the trapezoidal ROC polyline integral on any separating threshold grid with `empiricalAuc`, and unconditional existence of such a separating grid covering all scores.
4. **Distributional ROC-AUC** (`ProbabilityTheory.distributionalAuc`): product-measure expectation of `rocIndicator` under `P₁.prod P₀`, `[0, 1]` bounds, swap complement, self-AUC `1 / 2`, strict-inequality plus half-tie decomposition, strict-monotone pushforward invariance, and exact bridge `distributionalAuc_empiricalMeasureOfFintype` to `empiricalAuc`.
5. **Nontrivial concrete witnesses**: evaluations on `Fin 2` (separated, identical, reversed, overlapping, tied), trapezoidal grid evaluation, and Dirac distributional AUC witnesses.

**Main declarations**

- `ProbabilityTheory.empiricalTpr`, `ProbabilityTheory.empiricalFpr`, `ProbabilityTheory.empiricalTpr_mem_Icc`, `ProbabilityTheory.empiricalFpr_mem_Icc`, `ProbabilityTheory.empiricalTpr_antitone`, `ProbabilityTheory.empiricalFpr_antitone`, `ProbabilityTheory.empiricalTpr_eq_one_iff`, `ProbabilityTheory.empiricalTpr_eq_zero_iff`, `ProbabilityTheory.empiricalFpr_eq_one_iff`, `ProbabilityTheory.empiricalFpr_eq_zero_iff`, `ProbabilityTheory.empiricalTpr_eq_measureReal_Ioi`, `ProbabilityTheory.empiricalFpr_eq_measureReal_Ioi`.
- `ProbabilityTheory.rocIndicator`, `ProbabilityTheory.rocIndicator_add_swap`, `ProbabilityTheory.rocIndicator_comp_strictMono`, `ProbabilityTheory.measurable_rocIndicator`, `ProbabilityTheory.integrable_rocIndicator`.
- `ProbabilityTheory.empiricalAuc`, `ProbabilityTheory.empiricalAuc_mem_Icc`, `ProbabilityTheory.empiricalAuc_add_swap`, `ProbabilityTheory.empiricalAuc_self`, `ProbabilityTheory.empiricalAuc_eq_one_iff`, `ProbabilityTheory.empiricalAuc_eq_zero_iff`, `ProbabilityTheory.empiricalAuc_comp_strictMono`, `ProbabilityTheory.empiricalAuc_comp_strictAnti`, `ProbabilityTheory.empiricalAuc_mono_pos`, `ProbabilityTheory.empiricalAuc_anti_neg`, `ProbabilityTheory.empiricalAuc_comp_equiv`.
- `ProbabilityTheory.trapezoidalRocArea`, `ProbabilityTheory.trapezoidalRocArea_eq_empiricalAuc`, `ProbabilityTheory.exists_trapezoidalRocArea_eq_empiricalAuc`.
- `ProbabilityTheory.distributionalAuc`, `ProbabilityTheory.distributionalAuc_mem_Icc`, `ProbabilityTheory.distributionalAuc_add_swap`, `ProbabilityTheory.distributionalAuc_self`, `ProbabilityTheory.distributionalAuc_eq_measureReal_lt_add_half_eq`, `ProbabilityTheory.distributionalAuc_map_strictMono`, `ProbabilityTheory.distributionalAuc_empiricalMeasureOfFintype`.

**Sources**: [Fawcett 2005](https://doi.org/10.1016/j.patrec.2005.10.010), *An introduction to ROC analysis*; [Hanley & McNeil 1982](https://doi.org/10.1148/radiology.143.1.7063747), *The meaning and use of the area under a receiver operating characteristic (ROC) curve.*; [Pepe 2003](https://doi.org/10.1093/oso/9780198509844.001.0001), *The Statistical Evaluation of Medical Tests for Classification and Prediction*


### Weighted Softmax Functions and Exact Lipschitz Continuity

`PaperLib.Statistics.Classification.Softmax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Classification/Softmax.lean) · 26 public theorems · 1 definitions · 530 lines

Flags: 1 formalization caveat

Finite-index weighted softmax probability maps on `ι → ℝ`, together with their bridge to the canonical finite softmax `(Finset.univ : Finset ι).softmax`, positivity, simplex normalization, additive shift invariance, argmax monotonicity, directional derivatives, and global Euclidean and $\ell^1$ Lipschitz bounds:

1. **Weighted softmax (`ProbabilityTheory.weightedSoftmax`) and uniform bridge**: definitional unfolding (`weightedSoftmax_def`, `weightedSoftmax_apply`), bridge to canonical `Finset.softmax` under constant unit weights (`weightedSoftmax_one_eq_softmax`), positivity of the weighted exponential partition function (`sum_weighted_exp_pos`), nonnegativity, unit upper bound, simplex summation to `1`, strict positivity on positive-weight coordinates, translation invariance (`weightedSoftmax_add_const`), and order equivalence (`weightedSoftmax_le_iff`, `weightedSoftmax_lt_iff`, `univ_softmax_le_iff`).
2. **Directional derivative and exact Lipschitz bounds**: directional derivative along affine segments (`hasDerivAt_weightedSoftmax_line`), Lagrange Mean Value Theorem bounds in Euclidean norm (`abs_weightedSoftmax_sub_le_half_euclidean`, `abs_weightedSoftmax_sub_le_euclidean`, `lipschitzWith_weightedSoftmax_euclidean_half`, `lipschitzWith_weightedSoftmax_euclidean`) and $\ell^1$ norm (`abs_weightedSoftmax_sub_le_half_sum`, `abs_weightedSoftmax_sub_le_sum`), as well as continuity (`continuous_weightedSoftmax`) and Borel measurability (`measurable_weightedSoftmax`).
3. **Concrete two-class witnesses**: non-uniform weight evaluation on `Fin 2` (`weightedSoftmax_fin2_nonuniform`) and directional derivative sharpness (`hasDerivAt_weightedSoftmax_fin2_sharp`).

**Main declarations**

- `ProbabilityTheory.weightedSoftmax`, `ProbabilityTheory.weightedSoftmax_def`, `ProbabilityTheory.weightedSoftmax_apply`, `ProbabilityTheory.weightedSoftmax_one_eq_softmax`.
- `ProbabilityTheory.sum_weighted_exp_pos`, `ProbabilityTheory.weightedSoftmax_nonneg`, `ProbabilityTheory.weightedSoftmax_le_one`, `ProbabilityTheory.weightedSoftmax_mem_Icc`, `ProbabilityTheory.sum_weightedSoftmax_eq_one`, `ProbabilityTheory.weightedSoftmax_pos`, `ProbabilityTheory.weightedSoftmax_add_const`, `ProbabilityTheory.weightedSoftmax_le_iff`, `ProbabilityTheory.weightedSoftmax_lt_iff`, `ProbabilityTheory.univ_softmax_le_iff`.
- `ProbabilityTheory.hasDerivAt_weightedSoftmax_line`, `ProbabilityTheory.abs_weightedSoftmax_sub_le_half_euclidean`, `ProbabilityTheory.abs_weightedSoftmax_sub_le_euclidean`, `ProbabilityTheory.lipschitzWith_weightedSoftmax_euclidean_half`, `ProbabilityTheory.lipschitzWith_weightedSoftmax_euclidean`, `ProbabilityTheory.abs_weightedSoftmax_sub_le_half_sum`, `ProbabilityTheory.abs_weightedSoftmax_sub_le_sum`, `ProbabilityTheory.continuous_weightedSoftmax_apply`, `ProbabilityTheory.continuous_weightedSoftmax`, `ProbabilityTheory.measurable_weightedSoftmax_apply`, `ProbabilityTheory.measurable_weightedSoftmax`.
- `ProbabilityTheory.weightedSoftmax_fin2_nonuniform`, `ProbabilityTheory.hasDerivAt_weightedSoftmax_fin2_sharp`.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Hastie, Tibshirani & Friedman 2009](https://doi.org/10.1007/978-0-387-84858-7), *The Elements of Statistical Learning*


### Multiclass Classification Surrogate Losses

`PaperLib.Statistics.Classification.SurrogateLoss` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Classification/SurrogateLoss.lean) · 94 public theorems · 18 definitions · 1,072 lines

Flags: 1 formalization caveat

Reusable theory of multiclass classification surrogate losses under the largest-argmax decision rule `pred x = max (argmax_i x_i)` on `Fin k → ℝ`.

**Main definitions**

- `Statistics.Classification.vecMax`, `argmaxFinset`, `argmaxSet`, `pred`, `marginGap`: coordinate maximum, argmax set, largest-argmax prediction map, and top-two margin gap.
- `Statistics.Classification.discontinuousSurrogate`, `softmaxSurrogate`: indicator and softmax multiclass surrogates.
- `Statistics.Classification.surrogateRisk`, `surrogateRiskSupEReal`, `surrogateRiskSup`, `suboptimalSurrogateRiskSupEReal`, `imageSet`: conditional surrogate reward, optimal and suboptimal extended-real suprema, and support-function link to `Convex.erealSupportFun`.
- `Statistics.Classification.IsSingleStageCalibrated`, `HasLinearOptimalRisk`, `HasAsymptoticIndicatorLimit`, `HasQuadraticTailDecay`, `IsSymmetricSurrogate`, `IsLipschitzSurrogate`: calibration and structural regularity predicates.

**Sources**: [Tewari & Bartlett 2005](https://doi.org/10.1007/11503415_10), *On the Consistency of Multiclass Classification Methods*; [Zhang 2004](https://doi.org/10.1214/aos/1079120130), *Statistical behavior and consistency of classification methods based on convex risk minimization*; [Ramaswamy & Agarwal 2014](https://doi.org/10.48550/arxiv.1408.2764), *Convex Calibration Dimension for Multiclass Loss Matrices*; [Duchi, Khosravi & Ruan 2018](https://doi.org/10.1214/17-aos1657), *Multiclass classification, information, divergence and surrogate risk*; [Hastie, Tibshirani & Friedman 2009](https://doi.org/10.1007/978-0-387-84858-7), *The Elements of Statistical Learning*


