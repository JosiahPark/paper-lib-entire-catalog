# Skorokhod Space

Area `PaperLib.Probability.SkorokhodSpace` of DeepMind's PaperLib: 28 modules, 1,106 public theorems, 213 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdditiveReduction` | 46 | Additive Reduction, Truncation Convergence, and Step Paths on $D([0, \infty), E)$ |
| `Aldous` | 8 | Aldous' Tightness Criterion and Continuity Loci on $D([0, T], \mathbb{R})$ |
| `AldousModulus` | 18 | Bounded Stopping Times and Aldous' Dyadic Modulus Bound on $\mathcal{D}[0, 1]$ |
| `AldousRebolledo` | 30 | Aldous--Rebolledo Tightness Criterion Interface |
| `Argmax` | 67 | Earliest Maximizer (`argmax`) Functional on $\mathcal{D}[0, 1]$ |
| `ArzelaAscoli` | 19 | Horizon-Truncated Skorokhod Moduli and Arzelà–Ascoli Compactness on `SkorokhodSpace E` |
| `ChentsovTightness` | 10 | Chentsov Three-Point Maximal Inequality and Tightness on `SkorokhodSpace E` |
| `CompactInterval` | 93 | Compact-Interval Skorokhod Space $D([0, T], E)$ and the $J_1$ Metric |
| `CompactifiedReal` | 70 | Compactified Extended-Real Càdlàg Space $D([-\infty, \infty])$ and Conditional Weak Convergence |
| `Compactness` | 52 | Strip Functionals, Moduli of Continuity, and Arzelà–Ascoli Compactness in $\mathcal{D}[0, 1]$ |
| `Convergence` | 31 | Locally Uniform Convergence and Extended Continuous Mapping on $D([0, \infty), E)$ |
| `Cylindrical` | 32 | Second-Countability, Cylindrical $\sigma$-Algebras, and Uniqueness of Laws on Skorokhod Spaces |
| `Eval` | 10 | Coordinate Evaluation Measurability on Second-Countable Skorokhod Spaces |
| `GridApprox` | 75 | Grid Step Approximation, Weak Convergence, and Quasi-Processes on $D([0, \infty), \mathbb{R})$ |
| `HalfLine` | 72 | The Skorokhod Space $D([0, \infty), E)$ and Weak-Convergence Transfer |
| `HalfLineCompactness` | 20 | Relative Compactness and Step-Partition Moduli on $D([0, \infty), \mathbb{R})$ |
| `HalfLineTightness` | 8 | Half-Line Tightness, Aldous Criterion, and C-Tightness on $D([0, \infty), \mathbb{R})$ |
| `IntervalUniform` | 63 | The Compact-Interval Skorokhod Space $D([0, T], E)$ and its $J_1$ Uniformity |
| `LpMetric` | 50 | The $L_p$ Metric on Half-Line Skorokhod Paths |
| `Mitoma` | 17 | Mitoma's Tightness Criterion and Sequential Compactness in $D([0, T], N')$ |
| `MonotoneWalkTightness` | 5 | Tightness of Monotone Random Walks in Skorokhod Space $\mathcal{D}[0, 1]$ |
| `Oscillation` | 56 | Oscillation Modulus, Jump Counts, and $J_1$ Perturbation Bounds on $\mathcal{D}[0, 1]$ |
| `ProkhorovCriterion` | 14 | Fixed Discontinuity Times and Prokhorov Convergence on `SkorokhodSpace E` |
| `SeparableMetric` | 4 | Metrizability, Separability, and Cylindrical $\sigma$-Algebra of `SkorokhodSpace E` |
| `StochasticOrder` | 24 | Pointwise Order and First-Order Stochastic Dominance on Skorokhod Space |
| `Tightness` | 9 | Billingsley Three-Point Tightness and Prokhorov Convergence in $\mathcal{D}[0, 1]$ |
| `TimeReversal` | 92 | Left-Limit Time Reversal on Skorokhod $J_1$ Spaces |
| `UnitInterval` | 111 | Skorokhod Space $\mathcal{D}[0, 1]$ and Billingsley's $J_1$ Metric |

### Additive Reduction, Truncation Convergence, and Step Paths on $D([0, \infty), E)$

`PaperLib.Probability.SkorokhodSpace.AdditiveReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SkorokhodSpace/AdditiveReduction.lean) · 46 public theorems · 3 definitions · 703 lines

Develops reusable additive-perturbation and truncation tools for convergence in distribution on the half-line Skorokhod space `ProbabilityTheory.SkorokhodSpace` ($D([0, \infty), E)$), together with metric diagonal subsequence extraction and canonical càdlàg step-path constructors.

**Main declarations**

- **Diagonal extraction**: `Metric.exists_monotone_tendsto_atTop_tendsto_diag`, `Metric.exists_monotone_tendsto_atTop_tendsto_diag_witness`.
- **Supremum-norm & additive / truncation reduction**: `SkorokhodSpace.lt_supNormAt_iff`, `SkorokhodSpace.le_supNormAt_of_exists`, `SkorokhodSpace.supNormAt_add_le`, `SkorokhodSpace.supNormAt_neg`, `SkorokhodSpace.supNormAt_sub_le`, `SkorokhodSpace.supNormAt_smul`, `tendstoInDistribution_skorokhod_of_dist_truncation`, `tendstoInDistribution_skorokhod_of_truncation`, `tendstoInDistribution_skorokhod_of_truncation_supNormAt`, `tendstoInDistribution_add_of_tendsto_sup_norm_gt`, `tendstoInDistribution_add_of_tendsto_sup_norm_ge`, `tendstoInDistribution_add_of_tendsto_supNormAt_gt`, `tendstoInDistribution_add_of_tendsto_supNormAt_ge`, `tendstoInDistribution_add_of_tendsto_measureReal_supNormAt_gt`, `tendstoInDistribution_add_of_tendsto_measureReal_supNormAt_ge`, `tendstoInDistribution_sub_of_tendsto_sup_norm_gt`, `tendstoInDistribution_add_of_tendsto_sup_norm_gt_witness`, `not_tendstoInDistribution_add_of_pointwise_tendsto_zero`.
- **Step paths & real measurability**: `isCadlag_comp_nat_timeChange`, `timeChangeStepPath`, `continuous_timeChangeStepPath`, `measurable_timeChangeStepPath`, `aemeasurable_timeChangeStepPath`, `natStepPath`, `natStepPath_add`, `natStepPath_sub`, `natStepPath_smul`, `continuous_natStepPath`, `measurable_natStepPath`, `measurable_natStepPath_eval`, `aemeasurable_natStepPath`, `supNormAt_natStepPath_eq`, `supNormAt_natStepPath_le`, `lt_supNormAt_natStepPath_iff`, `measurable_of_eval_real`, `measurable_add_real`, `aemeasurable_add_real`.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Whitt 2002](https://doi.org/10.1007/b97479), *Stochastic-Process Limits*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*


### Aldous' Tightness Criterion and Continuity Loci on $D([0, T], \mathbb{R})$

`PaperLib.Probability.SkorokhodSpace.Aldous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SkorokhodSpace/Aldous.lean) · 8 public theorems · 1 definitions · 651 lines

Develops the relationship between continuous paths and the Skorokhod $J_1$ topology on general compact intervals $[0, T]$ (`ProbabilityTheory.SkorokhodIcc T E`), transfers Aldous' stopping-time tightness criterion from $\mathcal{D}[0, 1]$ (`AldousModulus`) to $D([0, T], \mathbb{R})$ for any horizon $T > 0$, and provides non-vacuity and hypothesis-sharpness witnesses.

**Main declarations**

- **Closedness of continuous paths and uniform closeness at continuous limits**: `ProbabilityTheory.SkorokhodIcc.range_ofContinuous`, `ProbabilityTheory.SkorokhodIcc.isClosed_setOf_continuous`, `ProbabilityTheory.SkorokhodIcc.isClosed_range_ofContinuous`, `ProbabilityTheory.SkorokhodIcc.eventually_forall_mem_uniformity_of_continuous`, `ProbabilityTheory.SkorokhodIcc.eventually_forall_dist_lt_of_continuous`, `ProbabilityTheory.SkorokhodIcc.eventually_forall_abs_sub_lt_of_continuous`, `ProbabilityTheory.SkorokhodIcc.tendsto_iff_tendstoUniformly_of_continuous`, `ProbabilityTheory.SkorokhodIcc.continuousAt_eval_of_continuous`.
- **Uniform supremum functional and Aldous tightness on $D([0, T], \mathbb{R})$ ($T > 0$)**: `ProbabilityTheory.SkorokhodIcc.supAbsFunctional`, `ProbabilityTheory.SkorokhodIcc.supAbsFunctional_def`, `ProbabilityTheory.SkorokhodIcc.supAbsFunctional_const`, `ProbabilityTheory.SkorokhodIcc.supAbsFunctional_zero`, `ProbabilityTheory.SkorokhodIcc.supAbsFunctional_neg`, `ProbabilityTheory.SkorokhodIcc.supAbsFunctional_nonneg`, `ProbabilityTheory.SkorokhodIcc.continuous_supAbsFunctional`, `ProbabilityTheory.SkorokhodIcc.abs_apply_le_supAbsFunctional`, `ProbabilityTheory.SkorokhodIcc.supAbsFunctional_le`, `ProbabilityTheory.isTightMeasureSet_skorokhodIcc_of_aldous_finite`, `ProbabilityTheory.isTightMeasureSet_skorokhodIcc_of_aldous`, `ProbabilityTheory.isTightMeasureSet_skorokhodIcc_of_aldous_natural`.
- **Non-vacuity and sharpness witnesses**: `ProbabilityTheory.exists_isTightMeasureSet_skorokhodIcc_aldous_lipschitz`, `ProbabilityTheory.not_isTightMeasureSet_skorokhodD01_moving_jump`, `ProbabilityTheory.not_isTightMeasureSet_skorokhodIcc_moving_jump`.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Aldous 1978](https://doi.org/10.1214/aop/1176995579), *Stopping Times and Tightness*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*


### Bounded Stopping Times and Aldous' Dyadic Modulus Bound on $\mathcal{D}[0, 1]$

`PaperLib.Probability.SkorokhodSpace.AldousModulus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SkorokhodSpace/AldousModulus.lean) · 18 public theorems · 10 definitions · 1,330 lines

Develops finite-range bounded stopping times on subintervals (`ProbabilityTheory.IsFiniteStoppingTimeOn`), canonical natural filtrations on $\mathcal{D}[0, 1]$ (`ProbabilityTheory.naturalFiltrationD01`) and $D([0, T], \mathbb{R})$ (`ProbabilityTheory.naturalFiltrationIcc`), Aldous' two-scale dyadic step-modulus tail estimate (`measureReal_skorokhodStepModulus_le_of_aldous_two_scale`), and Aldous' tightness criterion on $\mathcal{D}[0, 1]$ (Billingsley, *Convergence of Probability Measures*, 1999, Theorem 16.10; Aldous, *Ann. Probab.* **6** (1978), 335–340).

**Main declarations**

- **Bounded stopping times and natural filtrations**: `ProbabilityTheory.IsFiniteStoppingTimeOn`, `ProbabilityTheory.isFiniteStoppingTimeOn_def`, `ProbabilityTheory.isFiniteStoppingTimeOn_iff`, `ProbabilityTheory.isStoppingTime_coe`, `ProbabilityTheory.isFiniteStoppingTimeOn_const`, `ProbabilityTheory.isFiniteStoppingTimeOn_min_add_const`, `ProbabilityTheory.naturalFiltrationD01`, `ProbabilityTheory.naturalFiltrationD01_def`, `ProbabilityTheory.naturalFiltrationD01_apply`, `ProbabilityTheory.adapted_naturalFiltrationD01`, `ProbabilityTheory.naturalFiltrationIcc`, `ProbabilityTheory.naturalFiltrationIcc_def`, `ProbabilityTheory.naturalFiltrationIcc_apply`, `ProbabilityTheory.adapted_naturalFiltrationIcc`.
- **Two-scale dyadic modulus bound and Aldous tightness on $\mathcal{D}[0, 1]$**: `ProbabilityTheory.measureReal_skorokhodStepModulus_le_of_aldous_two_scale`, `ProbabilityTheory.isTightMeasureSet_skorokhodD01_of_aldous_finite`, `ProbabilityTheory.isTightMeasureSet_skorokhodD01_of_aldous`, `ProbabilityTheory.isTightMeasureSet_skorokhodD01_of_aldous_natural`.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Aldous 1978](https://doi.org/10.1214/aop/1176995579), *Stopping Times and Tightness*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*


### Aldous--Rebolledo Tightness Criterion Interface

`PaperLib.Probability.SkorokhodSpace.AldousRebolledo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SkorokhodSpace/AldousRebolledo.lean) · 30 public theorems · 3 definitions · 881 lines

This module defines the reusable interface for the Aldous--Rebolledo tightness criterion for sequences of real-valued c\`adl\`ag stochastic processes indexed by `ℝ≥0`:

- `ProbabilityTheory.IsSequenceTight`: tightness of the sequence of laws `(P n).map (X n)` in a topological measurable space `E`.
- `ProbabilityTheory.SatisfiesAldousStoppingCondition`: the Aldous stopping-time equicontinuity condition on a horizon `[0, T]` with respect to a sequence of filtrations.
- `ProbabilityTheory.SatisfiesAldousRebolledoCriterion`: the combined hypothesis consisting of c\`adl\`ag sample paths, pointwise marginal tightness on `[0, T]`, and the Aldous stopping condition on `[0, T]`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsSequenceTight`, `isSequenceTight_iff`, `isSequenceTight_def`, `isSequenceTight_iff_exists_isCompact`, `isSequenceTight_of_range_subset`, `isSequenceTight_const`, `isSequenceTight_const_measure`, `isSequenceTight_of_mem_compact`, `IsSequenceTight.subseq`, `IsSequenceTight.comp_continuous`, `SatisfiesAldousStoppingCondition`, `satisfiesAldousStoppingCondition_iff`, `satisfiesAldousStoppingCondition_def`, `satisfiesAldousStoppingCondition_iff_withTop`, `satisfiesAldousStoppingCondition_const`, `satisfiesAldousStoppingCondition_neg`, `satisfiesAldousStoppingCondition_add_const`, `satisfiesAldousStoppingCondition_const_mul`, `satisfiesAldousStoppingCondition_of_uniformLipschitz`, `measurable_uncurry_of_isRightContinuous`, `satisfiesAldousStoppingCondition_mono_horizon`, `SatisfiesAldousRebolledoCriterion`, `satisfiesAldousRebolledoCriterion_iff`, `satisfiesAldousRebolledoCriterion_def`, `satisfiesAldousRebolledoCriterion_neg`, `satisfiesAldousRebolledoCriterion_const_mul`, `satisfiesAldousRebolledoCriterion_mono_horizon`, `satisfiesAldousRebolledoCriterion_const_zero`, `satisfiesAldousRebolledoCriterion_uniformLipschitz`, `not_isSequenceTight_nat_dirac`, `isCadlag_acceleratingJump`, `not_satisfiesAldousStoppingCondition_acceleratingJump`, `not_satisfiesAldousRebolledoCriterion_acceleratingJump`

**Sources**: [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Aldous 1978](https://doi.org/10.1214/aop/1176995579), *Stopping Times and Tightness*; [Rebolledo 1980](https://doi.org/10.1007/bf00587353), *Central limit theorems for local martingales*


### Earliest Maximizer (`argmax`) Functional on $\mathcal{D}[0, 1]$

`PaperLib.Probability.SkorokhodSpace.Argmax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SkorokhodSpace/Argmax.lean) · 67 public theorems · 8 definitions · 819 lines

This module develops the pointwise-modulus operation `ProbabilityTheory.SkorokhodD01.abs` and the earliest-maximizer functional (`argmaxFunctionalI`, `argmaxFunctional`, `argmaxAbsFunctionalI`, `argmaxAbsFunctional`) on Billingsley's Skorokhod space `ProbabilityTheory.SkorokhodD01` ($\mathcal{D}[0, 1]$), following Ferger (2017, Lemmas A.2–A.4).

**Main declarations**

- **Pointwise modulus path**: `SkorokhodD01.abs`, `SkorokhodD01.leftLim_abs`, `lipschitzWith_skorokhodD01_abs`, `continuous_skorokhodD01_abs`, `measurable_skorokhodD01_abs`, `supFunctional_abs` (in `ProbabilityTheory`).
- **Argmax set and earliest maximizer (Ferger Lemma A.2)**: `argmaxSetI`, `upperSemicontinuous_max_apply_leftLim`, `argmaxSetI_nonempty`, `isClosed_argmaxSetI`, `argmaxFunctionalI`, `argmaxFunctional`, `argmaxAbsFunctionalI`, `argmaxAbsFunctional`, `argmaxFunctionalI_mem_argmaxSetI`, `max_apply_leftLim_argmaxFunctionalI`, `argmaxFunctionalI_le_of_mem`, `argmaxFunctional_ofContinuous`, `argmaxAbsFunctional_ofContinuous`.
- **Borel measurability (Ferger Lemma A.3)**: `argmaxFunctionalI_le_iff`, `measurable_argmaxFunctionalI`, `measurable_argmaxFunctional`, `measurable_argmaxAbsFunctionalI`, `measurable_argmaxAbsFunctional`.
- **Continuity at unique maximizers & sharpness (Ferger Lemma A.4)**: `forall_abs_sub_lt_of_dist_ofContinuous_lt`, `continuousAt_argmaxFunctionalI_ofContinuous`, `continuousAt_argmaxFunctional_ofContinuous`, `continuousAt_argmaxAbsFunctionalI_ofContinuous`, `continuousAt_argmaxAbsFunctional_ofContinuous`, `not_continuousAt_argmaxAbsFunctional_const_one`, `not_continuousAt_argmaxFunctional_const_one`, `quadraticPeakPath`, `continuousAt_argmaxFunctional_quadratic_half`, `continuousAt_argmaxAbsFunctional_quadratic_half`.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Whitt 2002](https://doi.org/10.1007/b97479), *Stochastic-Process Limits*; [Kim & Pollard 1990](https://doi.org/10.1214/aos/1176347498), *Cube Root Asymptotics*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*


### Horizon-Truncated Skorokhod Moduli and Arzelà–Ascoli Compactness on `SkorokhodSpace E`

`PaperLib.Probability.SkorokhodSpace.ArzelaAscoli` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SkorokhodSpace/ArzelaAscoli.lean) · 19 public theorems · 7 definitions · 1,287 lines

Flags: 1 formalization caveat

This module develops horizon-truncated Skorokhod moduli and the Arzelà–Ascoli compactness and Prokhorov tightness criteria on `ProbabilityTheory.SkorokhodSpace E` ($D([0, \infty), E)$) under standard Lean axioms:

1. **Horizon-$T$ Skorokhod moduli**: defines `skorokhodModulus3At` and `skorokhodStepModulusAt` on $[0, T]$, establishes `skorokhodStepModulusAt_le_of_skorokhodModulus3At`, and proves its interior-horizon variant `exists_horizon_skorokhodStepModulusAt_le_of_skorokhodModulus3At`.
2. **Arzelà–Ascoli compactness and Prokhorov tightness criteria**: proves `isCompact_closure_of_compact_eval_and_exists_stepModulus`, `isCompact_closure_of_compact_eval_and_stepModulus`, `isCompact_of_compact_eval_and_stepModulus`, and `isTightMeasureSet_of_compact_eval_and_exists_stepModulus` for any metric space `E`.

**Public declarations** (extracted from source; the module docstring lists none)

`skorokhodModulus3At`, `skorokhodStepModulusAt`, `skorokhodStepModulusAt_le_of_skorokhodModulus3At`, `exists_horizon_skorokhodStepModulusAt_le_of_skorokhodModulus3At`, `isCompact_closure_of_compact_eval_and_exists_stepModulus`, `isCompact_closure_of_compact_eval_and_stepModulus`, `isCompact_of_compact_eval_and_stepModulus`, `isTightMeasureSet_of_compact_eval_and_exists_stepModulus`

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*; [Whitt 2002](https://doi.org/10.1007/b97479), *Stochastic-Process Limits*


### Chentsov Three-Point Maximal Inequality and Tightness on `SkorokhodSpace E`

`PaperLib.Probability.SkorokhodSpace.ChentsovTightness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SkorokhodSpace/ChentsovTightness.lean) · 10 public theorems · 1 definitions · 1,259 lines

This module develops Billingsley's metric-space three-point maximal inequality, right-continuous step paths, Chentsov's tightness criterion, and non-vacuity/sharpness witnesses on `ProbabilityTheory.SkorokhodSpace E` ($D([0, \infty), E)$) under standard Lean axioms:

1. **Billingsley's metric-space three-point maximal inequality**: proves `measureReal_threePointMax_metric_le` for processes in pseudometric Borel spaces via dyadic chaining and geometric level weights.
2. **Right-continuous step paths and Chentsov tightness**: defines `stepPathOfSeq`, establishes its measurability (`measurable_stepPathOfSeq`), bounds its three-point modulus (`skorokhodModulus3At_stepPathOfSeq_le`, `measureReal_skorokhodModulus3At_stepPath_le`), and proves `isTightMeasureSet_stepPath_of_chentsov` in compact metric Borel spaces.
3. **Non-vacuity and sharpness witnesses**: proves `exists_isCompact_skorokhodSpace_nontrivial` and `not_isTightMeasureSet_skorokhodSpace_rapid_jumps`.

**Public declarations** (extracted from source; the module docstring lists none)

`measureReal_threePointMax_metric_le`, `stepPathOfSeq`, `measurable_stepPathOfSeq`, `skorokhodModulus3At_stepPathOfSeq_le`, `measureReal_skorokhodModulus3At_stepPath_le`, `isTightMeasureSet_stepPath_of_chentsov`, `exists_isCompact_skorokhodSpace_nontrivial`, `not_isTightMeasureSet_skorokhodSpace_rapid_jumps`

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*


### Compact-Interval Skorokhod Space $D([0, T], E)$ and the $J_1$ Metric

`PaperLib.Probability.SkorokhodSpace.CompactInterval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SkorokhodSpace/CompactInterval.lean) · 93 public theorems · 18 definitions · 841 lines

This module develops the general compact-interval Skorokhod space $D([0, T], E)$ of càdlàg paths from $[0, T]$ (for any $T \in \mathbb{R}_{\ge 0}$) into an arbitrary topological or metric space $E$, equipped with the Skorokhod $J_1$ metric and its Borel $\sigma$-algebra, using standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.IccT`: abbreviation for the compact interval `Set.Icc (0 : ℝ) (T : ℝ)`.
- `ProbabilityTheory.SkorokhodIcc`: the type of càdlàg paths `[0, T] → E`, with `FunLike`, extensionality, constant paths (`const`), continuous-path embedding (`ofContinuous`), point evaluation (`eval`), continuous pushforward (`map`), and `IsContinuousPath`.
- `ProbabilityTheory.TimeChangeIcc`: the group of strictly increasing homeomorphisms of `[0, T]` fixing both endpoints `0` and `T`.
- `ProbabilityTheory.timeChangeIccDist`, `ProbabilityTheory.skorokhodIccSupDist`, `ProbabilityTheory.skorokhodIccJ1Cost`, `ProbabilityTheory.skorokhodIccJ1Dist`: the Skorokhod $J_1$ distortion, supremum distance, cost, and metric on `SkorokhodIcc T E`.
- `ProbabilityTheory.SkorokhodIcc.instMetricSpace`, `ProbabilityTheory.SkorokhodIcc.instMeasurableSpace`, `ProbabilityTheory.SkorokhodIcc.instBorelSpace`: metric and Borel measurable space structures.
- `ProbabilityTheory.SkorokhodIcc.dist_le_supDist`, `ProbabilityTheory.SkorokhodIcc.continuous_ofContinuous`, `ProbabilityTheory.SkorokhodIcc.continuous_eval_at_zero`, `ProbabilityTheory.SkorokhodIcc.continuous_eval_at_end`, `ProbabilityTheory.SkorokhodIcc.continuousAt_eval_of_continuousAt`, `ProbabilityTheory.SkorokhodIcc.continuous_const`: topological bridge theorems.
- `ProbabilityTheory.SkorokhodIcc.stepHalfIcc`, `ProbabilityTheory.SkorokhodIcc.dist_stepHalfIcc_const_zero_pos`, `ProbabilityTheory.SkorokhodIcc.not_isCadlag_strictStepHalfIcc`: positive and negative witnesses.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*; [Whitt 2002](https://doi.org/10.1007/b97479), *Stochastic-Process Limits*


### Compactified Extended-Real Càdlàg Space $D([-\infty, \infty])$ and Conditional Weak Convergence

`PaperLib.Probability.SkorokhodSpace.CompactifiedReal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SkorokhodSpace/CompactifiedReal.lean) · 70 public theorems · 7 definitions · 1,268 lines

This module constructs the Banach space `ProbabilityTheory.CadlagEReal` of real-valued càdlàg functions on the two-point compactification $[-\infty, \infty]$ (`EReal`) with the uniform norm, together with conditional weak convergence in probability (`ProbabilityTheory.TendstoInProbDist`), non-separable Slutsky perturbation, and finite-product Portmanteau outer-integral transfer.

**Main declarations**

- `ProbabilityTheory.IsCadlagEReal`, `ProbabilityTheory.isCadlagEReal_def`, `ProbabilityTheory.isCadlagEReal_iff`, `ProbabilityTheory.isCadlagEReal_iff_isCadlag`, `ProbabilityTheory.IsCadlagEReal.bddAbove_range_abs`, `ProbabilityTheory.isCadlagEReal_indicatorIic`, `ProbabilityTheory.not_isCadlagEReal_indicatorIoi_zero`
- `ProbabilityTheory.CadlagEReal` (`NormedAddCommGroup`, `NormedSpace ℝ`, `CompleteSpace`, `BorelSpace`, `Nontrivial`), `ProbabilityTheory.CadlagEReal.const`, `ProbabilityTheory.CadlagEReal.indicatorIic`, `ProbabilityTheory.CadlagEReal.ofMonoBounded`, `ProbabilityTheory.CadlagEReal.leftLim`, `ProbabilityTheory.CadlagEReal.tendsto_leftLim`, `ProbabilityTheory.CadlagEReal.leftLim_le_apply`, `ProbabilityTheory.CadlagEReal.lipschitzWith_smul_line`, `ProbabilityTheory.CadlagEReal.continuous_smul_line`, `ProbabilityTheory.CadlagEReal.measurable_smul_line`
- `ProbabilityTheory.TendstoInProbDist`, `ProbabilityTheory.tendstoInProbDist_def`, `ProbabilityTheory.tendstoInProbDist_iff`, `ProbabilityTheory.tendstoInProbDist_const`, `ProbabilityTheory.tendstoInProbDist_dirac_real`, `ProbabilityTheory.not_tendstoInProbDist_dirac_real`, `ProbabilityTheory.TendstoInProbDist.map_continuous`, `ProbabilityTheory.TendstoInProbDist.pi`
- `ProbabilityTheory.exists_subseq_ae_tendsto_of_tendstoInMeasure`, `ProbabilityTheory.exists_subseq_ae_tendsto_forall_of_tendstoInMeasure`
- `ProbabilityTheory.tendsto_map_add_of_tendsto_prob_norm_gt`, `ProbabilityTheory.tendstoInProbDist_add_of_tendstoInMeasure_prob_norm_gt`
- `ProbabilityTheory.tendsto_pi_prob_gt_of_tendsto_add`, `ProbabilityTheory.tendsto_integral_pi_prob_gt_of_tendstoInProbDist_add`

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*


### Strip Functionals, Moduli of Continuity, and Arzelà–Ascoli Compactness in $\mathcal{D}[0, 1]$

`PaperLib.Probability.SkorokhodSpace.Compactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SkorokhodSpace/Compactness.lean) · 52 public theorems · 8 definitions · 1,177 lines

Flags: 1 formalization caveat

This module develops strip functionals (`infFunctional`, `supAbsFunctional`) and their Portmanteau inequalities, Billingsley's three-point and step-partition moduli (`skorokhodModulus3`, `skorokhodStepModulus`), their comparison and $J_1$-stability, the Arzelà–Ascoli compactness criterion, and the modulus tightness criterion on `ProbabilityTheory.SkorokhodD01` ($\mathcal{D}[0, 1]$).

**Main declarations**

- Strip functionals & Portmanteau: `ProbabilityTheory.infFunctional`, `ProbabilityTheory.supAbsFunctional`, `ProbabilityTheory.lipschitzWith_infFunctional`, `ProbabilityTheory.lipschitzWith_supAbsFunctional`, `ProbabilityTheory.infFunctional_flatRightInterpD01`, `ProbabilityTheory.supAbsFunctional_flatRightInterpD01`, `ProbabilityTheory.isClosed_strip_Icc`, `ProbabilityTheory.isClosed_strip_Icc_endpoint`, `ProbabilityTheory.isOpen_strip_Ioo`, `ProbabilityTheory.isOpen_strip_Ioo_endpoint`, `ProbabilityTheory.limsup_measure_strip_Icc_le_of_tendstoInDistribution`, `ProbabilityTheory.limsup_measure_strip_Icc_endpoint_le_of_tendstoInDistribution`, `ProbabilityTheory.le_liminf_measure_strip_Ioo_of_tendstoInDistribution`, `ProbabilityTheory.le_liminf_measure_strip_Ioo_endpoint_of_tendstoInDistribution`.
- Moduli & Arzelà–Ascoli: `ProbabilityTheory.skorokhodModulus3`, `ProbabilityTheory.skorokhodStepModulus`, `ProbabilityTheory.skorokhodStepModulus_le_of_skorokhodModulus3`, `ProbabilityTheory.skorokhodStepModulus_le_of_dist_lt`, `ProbabilityTheory.isOpen_skorokhodStepModulus_lt`, `ProbabilityTheory.isClosed_skorokhodStepModulus_ge`, `ProbabilityTheory.isCompact_of_supAbs_le_and_stepModulus`, `ProbabilityTheory.isTightMeasureSet_skorokhodD01_of_modulus`.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Whitt 2002](https://doi.org/10.1007/b97479), *Stochastic-Process Limits*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*


### Locally Uniform Convergence and Extended Continuous Mapping on $D([0, \infty), E)$

`PaperLib.Probability.SkorokhodSpace.Convergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SkorokhodSpace/Convergence.lean) · 31 public theorems · 7 definitions · 893 lines

This module develops pathwise convergence operations, arbitrary continuous post-composition, supremum-norm and coordinate evaluation functionals, and the extended continuous mapping theorem for sequences of Borel maps on the half-line Skorokhod space $D([0, \infty), E)$ (`ProbabilityTheory.SkorokhodSpace`).

**Main declarations**

- **Locally uniform convergence at continuous limits**: `ProbabilityTheory.SkorokhodSpace.tendstoLocallyUniformly_iff_forall_Iic`, `ProbabilityTheory.SkorokhodSpace.tendsto_of_tendstoLocallyUniformly`, `ProbabilityTheory.SkorokhodSpace.tendsto_iff_tendstoLocallyUniformly_of_continuous`, `ProbabilityTheory.SkorokhodSpace.tendsto_iff_forall_Iic_of_continuous`, `ProbabilityTheory.SkorokhodSpace.exists_tendsto_and_not_tendstoLocallyUniformly`.
- **Pairing and algebraic operations on $D([0, \infty), E)$**: `ProbabilityTheory.SkorokhodSpace.pair`, `ProbabilityTheory.SkorokhodSpace.pointwiseSMul`, `ProbabilityTheory.SkorokhodSpace.instMul`, `ProbabilityTheory.SkorokhodSpace.tendstoLocallyUniformly_pair`, `ProbabilityTheory.SkorokhodSpace.tendstoLocallyUniformly_add`, `ProbabilityTheory.SkorokhodSpace.tendstoLocallyUniformly_pointwiseSMul`, `ProbabilityTheory.SkorokhodSpace.tendstoLocallyUniformly_mul`, `ProbabilityTheory.SkorokhodSpace.tendsto_pair_of_tendsto_of_continuous`, `ProbabilityTheory.SkorokhodSpace.tendsto_add_of_tendsto_of_continuous`, `ProbabilityTheory.SkorokhodSpace.tendsto_pointwiseSMul_of_tendsto_of_continuous`, `ProbabilityTheory.SkorokhodSpace.tendsto_mul_of_tendsto_of_continuous`.
- **Post-composition with an arbitrary continuous map**: `ProbabilityTheory.SkorokhodSpace.continuous_map`.
- **Coordinate evaluation and horizon-$T$ supremum norm**: `ProbabilityTheory.SkorokhodSpace.continuousAt_eval_of_continuousAt`, `ProbabilityTheory.SkorokhodSpace.supNormAt`, `ProbabilityTheory.SkorokhodSpace.supNormAt_nonneg`, `ProbabilityTheory.SkorokhodSpace.norm_le_supNormAt`, `ProbabilityTheory.SkorokhodSpace.supNormAt_le`, `ProbabilityTheory.SkorokhodSpace.supNormAt_zero_path`, `ProbabilityTheory.SkorokhodSpace.continuousAt_supNormAt_of_continuous`, `ProbabilityTheory.SkorokhodSpace.measurable_supNormAt`.
- **Extended continuous mapping theorem for sequences of maps**: `MeasureTheory.ProbabilityMeasure.tendsto_map_seq_of_ae_tendsto`, `MeasureTheory.TendstoInDistribution.comp_seq_of_ae_continuous`, `MeasureTheory.TendstoInDistribution.comp_seq_eval`, `ProbabilityTheory.SkorokhodSpace.tendstoInDistribution_comp_seq`.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Whitt 2002](https://doi.org/10.1007/b97479), *Stochastic-Process Limits*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Second-Countability, Cylindrical $\sigma$-Algebras, and Uniqueness of Laws on Skorokhod Spaces

`PaperLib.Probability.SkorokhodSpace.Cylindrical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SkorokhodSpace/Cylindrical.lean) · 32 public theorems · 17 definitions · 1,424 lines

This module establishes the separability, second-countability, coincidence of Borel and cylindrical $\sigma$-algebras, and finite-dimensional uniqueness of probability laws for both the compact-time Skorokhod space `ProbabilityTheory.SkorokhodD01` ($\mathcal{D}[0, 1]$) and the half-line Skorokhod space `ProbabilityTheory.SkorokhodSpace ℝ` ($D([0, \infty), \mathbb{R})$).

**Main declarations**

- **$\mathcal{D}[0, 1]$ separability & second-countability**: `ProbabilityTheory.SkorokhodD01.exists_osc_partition`, `ProbabilityTheory.SkorokhodD01.ratStepFun`, `ProbabilityTheory.SkorokhodD01.ratStepSet`, `ProbabilityTheory.SkorokhodD01.countable_ratStepSet`, `ProbabilityTheory.SkorokhodD01.dense_ratStepSet`, `ProbabilityTheory.SkorokhodD01.instSecondCountableTopology`.
- **$\mathcal{D}[0, 1]$ Borel/cylindrical $\sigma$-algebra & law uniqueness**: `ProbabilityTheory.SkorokhodD01.cylindricalMeasurableSpace`, `ProbabilityTheory.SkorokhodD01.measurable_eval`, `ProbabilityTheory.SkorokhodD01.borel_eq_cylindricalMeasurableSpace`, `ProbabilityTheory.SkorokhodD01.instMeasurableSpace_eq_cylindricalMeasurableSpace`, `ProbabilityTheory.SkorokhodD01.measure_eq_of_cylindrical`, `ProbabilityTheory.SkorokhodD01.measure_eq_of_fin_eval`, `ProbabilityTheory.SkorokhodD01.measure_eq_of_map_eval`.
- **$D([0, \infty), \mathbb{R})$ cutoff rescaling, second-countability, cylindrical $\sigma$-algebra, and law uniqueness**: `ProbabilityTheory.SkorokhodSpace.cutoffFn`, `ProbabilityTheory.SkorokhodSpace.cutoffRescale`, `ProbabilityTheory.SkorokhodSpace.continuous_cutoffRescale`, `ProbabilityTheory.SkorokhodSpace.isInducing_cutoffRescale`, `ProbabilityTheory.SkorokhodSpace.topology_eq_induced_cutoffRescale`, `ProbabilityTheory.SkorokhodSpace.instSecondCountableTopology`, `ProbabilityTheory.SkorokhodSpace.cylindricalMeasurableSpace`, `ProbabilityTheory.SkorokhodSpace.measurable_eval`, `ProbabilityTheory.SkorokhodSpace.borel_eq_cylindricalMeasurableSpace`, `ProbabilityTheory.SkorokhodSpace.instMeasurableSpace_eq_cylindricalMeasurableSpace`, `ProbabilityTheory.SkorokhodSpace.measure_eq_of_cylindrical`, `ProbabilityTheory.SkorokhodSpace.measure_eq_of_fin_eval`, `ProbabilityTheory.SkorokhodSpace.measure_eq_of_map_eval`.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*


### Coordinate Evaluation Measurability on Second-Countable Skorokhod Spaces

`PaperLib.Probability.SkorokhodSpace.Eval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SkorokhodSpace/Eval.lean) · 10 public theorems · 0 definitions · 276 lines

This module proves Borel measurability of coordinate evaluations $x \mapsto x(t)$ ($t \ge 0$) on the half-line Skorokhod space $D([0, \infty), E)$ (`ProbabilityTheory.SkorokhodSpace E`) whenever $E$ is a second-countable pseudometric Borel space.

**Main declarations**

- **Open right-neighborhood approximation sets**: `ProbabilityTheory.SkorokhodSpace.isOpen_exists_mem_Ioo_dist_lt`.
- **Closed-ball preimage representation**: `ProbabilityTheory.SkorokhodSpace.eval_preimage_closedBall_eq_iInter`, `ProbabilityTheory.SkorokhodSpace.measurableSet_eval_preimage_closedBall`.
- **Coordinate evaluation measurability on second-countable spaces**: `ProbabilityTheory.SkorokhodSpace.measurable_eval_of_secondCountable`, `ProbabilityTheory.SkorokhodSpace.aemeasurable_eval_of_secondCountable`, `ProbabilityTheory.SkorokhodSpace.measurable_comp_eval_of_secondCountable`.
- **Witnesses on $\mathbb{R}^2$ (`Fin 2 → ℝ`)**: `ProbabilityTheory.SkorokhodSpace.measurable_eval_fin_two_real`, `ProbabilityTheory.SkorokhodSpace.isCadlag_indicator_Ici_fin_two`, `ProbabilityTheory.SkorokhodSpace.exists_not_continuous_skorokhodSpace_fin_two`, `ProbabilityTheory.SkorokhodSpace.not_isCadlag_indicator_Ioi_fin_two`.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*


### Grid Step Approximation, Weak Convergence, and Quasi-Processes on $D([0, \infty), \mathbb{R})$

`PaperLib.Probability.SkorokhodSpace.GridApprox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SkorokhodSpace/GridApprox.lean) · 75 public theorems · 9 definitions · 1,488 lines

Flags: 1 formalization caveat

Dyadic step approximations on `SkorokhodSpace ℝ`, uniform-to-$J_1$ control and Borel measurability on `SkorokhodSpace ℝ`, Billingsley double-approximation weak-convergence transfer, finite-grid transfer via `stepApprox`, and the canonical i.i.d.-increment quasi-process for Lévy processes.

**Main declarations & source correspondence**

- Corresponds 1-to-1:
- **Uniform-to-$J_1$ & `supNormAt` (`\label{prop:skorokhod_sup_norm_j1_bridge}`)**: `skorokhodCostAt_refl_eq_supNormAt`, `mem_nhds_of_supNormAt_lt`, `tendsto_of_tendsto_supNormAt`, `tendsto_iff_tendsto_supNormAt_of_continuous`, `skorokhodCostAt_symm_lt`, `skorokhodCostAt_comp_lt`, `measurable_add_skorokhodSpace`, `measurable_neg_skorokhodSpace`, `measurable_sub_skorokhodSpace`, `measurable_supNormAt_sub`.
- **Dyadic step approximation (`\label{thm:skorokhod_step_approx}`)**: `stepApprox`, `stepApproxLinearMap`, `measurable_stepApprox`, `continuousAt_stepApprox_of_forall_continuousAt`, `exists_not_continuousAt_stepApprox`, `tendsto_stepApprox`.
- **Double-approximation weak convergence (`\label{thm:billingsley_double_approx}`)**: `MeasureTheory.tendstoInDistribution_of_approx`, `MeasureTheory.tendstoInDistribution_of_approx_limsup`, `MeasureTheory.ProbabilityMeasure.tendsto_of_levyProkhorovDist_approx`, `tendstoInDistribution_of_skorokhodCostAt_approx`, `tendstoInDistribution_of_uniform_approx`, `tendstoInDistribution_of_supNormAt_approx`.
- **Finite-grid transfer (`\label{thm:skorokhod_step_approx_weak_conv}`)**: `tendstoInDistribution_stepApprox_limit`, `tendstoInDistribution_of_stepApprox`, `tendstoInDistribution_of_stepApprox_j1`, `stepFinMap`, `continuous_stepFinMap`, `tendstoInDistribution_stepApprox_of_fidi`, `tendstoInDistribution_of_fidi_of_stepApprox`, `MeasureTheory.TendstoInDistribution.stepApprox_of_ae_continuousAt`.
- **Quasi-process & Lévy bridge (`\label{thm:levy_quasi_process}`)**: `quasiProcess`, `quasiProcessPath`, `quasiProcess_hasIndepIncrements`, `quasiProcess_map_sub_add_grid`, `quasiProcess_map_sub_grid`, `quasiProcess_identDistrib_sub_grid`, `levyPath`, `map_quasiProcessPath_eq_map_stepApprox`, `identDistrib_quasiProcessPath_stepApprox`, `tendstoInDistribution_quasiProcessPath`, `tendsto_map_quasiProcessPath`, `exists_quasiProcessPath_unitPoissonProcess`.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Whitt 2002](https://doi.org/10.1007/b97479), *Stochastic-Process Limits*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*


### The Skorokhod Space $D([0, \infty), E)$ and Weak-Convergence Transfer

`PaperLib.Probability.SkorokhodSpace.HalfLine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SkorokhodSpace/HalfLine.lean) · 72 public theorems · 13 definitions · 1,048 lines

Formalizes the Skorokhod space $D([0, \infty), E)$ (`ProbabilityTheory.SkorokhodSpace`) of càdlàg paths $\mathbb{R}_{\ge 0} \to E$ on Mathlib's `IsCadlag` and `IsRightContinuous`, its Skorokhod $J_1$ uniformity and Borel $\sigma$-algebra, $J_1$-continuity of the continuous-path embedding, continuous linear pushforwards, and the unit-interval Bochner integral functional, and Portmanteau weak-convergence transfer theorems from $C(\mathbb{R}_{\ge 0}, E)$ to $D([0, \infty), E)$.

**Main declarations**

- **Càdlàg helpers**: `ProbabilityTheory.isCadlag_comp_continuous_strictMono`, `ProbabilityTheory.isCadlag_floor_mul`, `ProbabilityTheory.isCadlag_floor_rpow`, `ProbabilityTheory.isBounded_image_Iic_of_isCadlag`, `ProbabilityTheory.stronglyMeasurable_of_isRightContinuous`, `ProbabilityTheory.isCadlag_indicator_Ici_one`, `ProbabilityTheory.not_isCadlag_indicator_Ioi_one`.
- **Skorokhod space $D([0, \infty), E)$**: `ProbabilityTheory.SkorokhodSpace`, `ProbabilityTheory.SkorokhodSpace.const`, `ProbabilityTheory.SkorokhodSpace.ofContinuous`, `ProbabilityTheory.SkorokhodSpace.map`, `ProbabilityTheory.SkorokhodSpace.instNontrivial`, `ProbabilityTheory.SkorokhodSpace.exists_not_continuous_skorokhodSpace`.
- **Skorokhod $J_1$ uniformity**: `ProbabilityTheory.SkorokhodSpace.TimeChange`, `ProbabilityTheory.SkorokhodSpace.timeDistortion`, `ProbabilityTheory.SkorokhodSpace.distSupAt`, `ProbabilityTheory.SkorokhodSpace.skorokhodCostAt`, `ProbabilityTheory.SkorokhodSpace.skorokhodEntourage`, `ProbabilityTheory.SkorokhodSpace.instUniformSpace`, `ProbabilityTheory.SkorokhodSpace.uniformity_hasBasis`, `ProbabilityTheory.SkorokhodSpace.uniformity_hasBasis_nat`, `ProbabilityTheory.SkorokhodSpace.instIsCountablyGeneratedUniformity`, `ProbabilityTheory.SkorokhodSpace.instMeasurableSpace`, `ProbabilityTheory.SkorokhodSpace.instBorelSpace`, `ProbabilityTheory.SkorokhodSpace.nhds_hasBasis`, `ProbabilityTheory.SkorokhodSpace.mem_nhds_iff`, `ProbabilityTheory.SkorokhodSpace.isOpen_iff`, `ProbabilityTheory.SkorokhodSpace.tendsto_iff_forall_skorokhodCostAt`, `ProbabilityTheory.SkorokhodSpace.tendsto_of_uniformOn_Iic`, `ProbabilityTheory.SkorokhodSpace.continuous_ofContinuous`.
- **Continuous functionals**: `ProbabilityTheory.SkorokhodSpace.continuous_map_of_lipschitzWith`, `ProbabilityTheory.SkorokhodSpace.mapCLM`, `ProbabilityTheory.SkorokhodSpace.continuous_mapCLM`, `MeasureTheory.TendstoInDistribution.skorokhodMapCLM`, `ProbabilityTheory.SkorokhodSpace.exists_finset_delta_dist_le`, `ProbabilityTheory.SkorokhodSpace.integrableOn_Ioc_of_skorokhod`, `ProbabilityTheory.SkorokhodSpace.intervalIntegrable`, `ProbabilityTheory.SkorokhodSpace.integralUnitInterval`, `ProbabilityTheory.SkorokhodSpace.integralUnitInterval_eq_setIntegral`, `ProbabilityTheory.SkorokhodSpace.integralUnitInterval_const`, `ProbabilityTheory.SkorokhodSpace.continuous_integralUnitInterval`, `MeasureTheory.TendstoInDistribution.integralUnitInterval`.
- **Weak-convergence transfer**: `ProbabilityTheory.tendstoInDistribution_skorokhod_of_cutoff_approx`, `ProbabilityTheory.tendstoInDistribution_skorokhod_of_continuous_approx`.

**Sources**: [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Whitt 2002](https://doi.org/10.1007/b97479), *Stochastic-Process Limits*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*


### Relative Compactness and Step-Partition Moduli on $D([0, \infty), \mathbb{R})$

`PaperLib.Probability.SkorokhodSpace.HalfLineCompactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SkorokhodSpace/HalfLineCompactness.lean) · 20 public theorems · 5 definitions · 1,209 lines

This module establishes Hausdorff separation and metrizability of `ProbabilityTheory.SkorokhodSpace E` for a metric space `E`, introduces Billingsley's half-line $\delta$-sparse step-partition modulus `ProbabilityTheory.SkorokhodSpace.stepModulusAt`, proves countability of discontinuities and Lebesgue-a.e. pointwise convergence along $J_1$-convergent sequences, proves Billingsley's Arzelà–Ascoli relative compactness theorem on $D([0, \infty), \mathbb{R})$ with its sequential $\limsup$ criterion, and establishes sharpness benchmarks for the all-horizons quantifier and overshooting partition endpoint. All results are proved under standard Lean axioms.

**Main declarations**

- **Separation and metrizability**: `ProbabilityTheory.SkorokhodSpace.instT0Space`, `ProbabilityTheory.SkorokhodSpace.instT2Space`, `ProbabilityTheory.SkorokhodSpace.instMetrizableSpace`.
- **Half-line step-partition modulus**: `ProbabilityTheory.SkorokhodSpace.stepModulusAt`, `ProbabilityTheory.SkorokhodSpace.stepModulusAt_def`, `ProbabilityTheory.SkorokhodSpace.stepModulusAt_le_of_osc_le`, `ProbabilityTheory.SkorokhodSpace.stepModulusAt_add_le`, `ProbabilityTheory.SkorokhodSpace.tendsto_stepModulusAt_nhdsGT_zero`.
- **Discontinuities and a.e. limits**: `ProbabilityTheory.SkorokhodSpace.countable_not_continuousAt`, `ProbabilityTheory.SkorokhodSpace.ae_tendsto_of_tendsto`.
- **Relative compactness**: `ProbabilityTheory.SkorokhodSpace.isCompact_closure_iff_supNormAt_and_stepModulusAt`, `ProbabilityTheory.SkorokhodSpace.isCompact_closure_range_iff_limsup_stepModulusAt`, `ProbabilityTheory.SkorokhodSpace.exists_subseq_tendsto_of_supNormAt_and_limsup_stepModulusAt`.
- **Sharpness**: `ProbabilityTheory.SkorokhodSpace.exists_not_isCompact_closure_of_single_horizon`, `ProbabilityTheory.SkorokhodSpace.exists_convergent_seq_rigid_endpoint_osc_eq_one`.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*; [Whitt 2002](https://doi.org/10.1007/b97479), *Stochastic-Process Limits*


### Half-Line Tightness, Aldous Criterion, and C-Tightness on $D([0, \infty), \mathbb{R})$

`PaperLib.Probability.SkorokhodSpace.HalfLineTightness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SkorokhodSpace/HalfLineTightness.lean) · 8 public theorems · 8 definitions · 892 lines

Probabilistic tightness and weak-convergence criteria on `ProbabilityTheory.SkorokhodSpace`, proved under standard Lean axioms:

- `\label{thm:sk-hlt-modulus}`: `isTightMeasureSet_skorokhodSpace_of_supNormAt_and_stepModulusAt`
- `\label{thm:sk-hlt-aldous}`: `isTightMeasureSet_skorokhodSpace_of_aldous`
- `\label{thm:sk-hlt-ctight}`: `ae_continuous_of_tendsto_skorokhod_of_jump_vanishing`, `ae_continuous_of_tendstoInDistribution_skorokhod_of_jump_vanishing`
- `\label{thm:sk-hlt-subseq}`: `tendstoInDistribution_skorokhod_of_isTightMeasureSet_of_subseq_eq`
- `\label{prop:sk-hlt-witnesses}`: `exists_tight_tendsto_ae_continuous_ramp`, `not_isTightMeasureSet_skorokhodSpace_const_nat`, `exists_tight_tendsto_not_ae_continuous_skorokhodSpace`.

**Public declarations** (extracted from source; the module docstring lists none)

`isTightMeasureSet_skorokhodSpace_of_supNormAt_and_stepModulusAt`, `isTightMeasureSet_skorokhodSpace_of_aldous`, `ae_continuous_of_tendsto_skorokhod_of_jump_vanishing`, `ae_continuous_of_tendstoInDistribution_skorokhod_of_jump_vanishing`, `tendstoInDistribution_skorokhod_of_isTightMeasureSet_of_subseq_eq`, `exists_tight_tendsto_ae_continuous_ramp`, `not_isTightMeasureSet_skorokhodSpace_const_nat`, `exists_tight_tendsto_not_ae_continuous_skorokhodSpace`

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Aldous 1978](https://doi.org/10.1214/aop/1176995579), *Stopping Times and Tightness*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*


### The Compact-Interval Skorokhod Space $D([0, T], E)$ and its $J_1$ Uniformity

`PaperLib.Probability.SkorokhodSpace.IntervalUniform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SkorokhodSpace/IntervalUniform.lean) · 63 public theorems · 17 definitions · 815 lines

Flags: 1 formalization caveat

Develops the general compact-interval Skorokhod space $D([0, T], E)$ (`ProbabilityTheory.SkorokhodIcc T E`) for an arbitrary horizon $T \in \mathbb{R}$ and a general topological or uniform state space $E$, equipped with its Skorokhod $J_1$ uniformity, Borel $\sigma$-algebra, uniform pushforwards, strong-dual evaluation pushforward, and the uniform/metric homeomorphism `skorokhodIccEquivD01` between $D([0, T], \mathbb{R})$ ($T > 0$) and $\mathcal{D}[0, 1]$ (`ProbabilityTheory.SkorokhodD01`), transferring second-countability, coincidence of Borel and cylindrical $\sigma$-algebras, and finite-dimensional uniqueness of probability measures.

**Main declarations**

- **Carrier and algebraic structure**: `ProbabilityTheory.SkorokhodIcc`, `ProbabilityTheory.SkorokhodIcc.const`, `ProbabilityTheory.SkorokhodIcc.ofContinuous`, `ProbabilityTheory.SkorokhodIcc.map`, `ProbabilityTheory.SkorokhodIcc.instNontrivial`, `ProbabilityTheory.SkorokhodIcc.exists_not_continuous`, `ProbabilityTheory.SkorokhodIcc.instAddCommGroup`, `ProbabilityTheory.SkorokhodIcc.instModule`.
- **Time changes and general $J_1$ uniformity**: `ProbabilityTheory.SkorokhodIcc.TimeChange`, `ProbabilityTheory.SkorokhodIcc.timeDistortion`, `ProbabilityTheory.SkorokhodIcc.skorokhodEntourage`, `ProbabilityTheory.SkorokhodIcc.instUniformSpace`, `ProbabilityTheory.SkorokhodIcc.uniformity_hasBasis`, `ProbabilityTheory.SkorokhodIcc.nhds_hasBasis`, `ProbabilityTheory.SkorokhodIcc.instMeasurableSpace`, `ProbabilityTheory.SkorokhodIcc.instBorelSpace`, `ProbabilityTheory.SkorokhodIcc.uniformContinuous_map`, `ProbabilityTheory.SkorokhodIcc.continuous_map_of_uniformContinuous`, `ProbabilityTheory.SkorokhodIcc.uniformContinuous_ofContinuous`, `ProbabilityTheory.SkorokhodIcc.continuous_ofContinuous`, `ProbabilityTheory.SkorokhodIcc.evalDual`, `ProbabilityTheory.SkorokhodIcc.uniformContinuous_evalDual`, `ProbabilityTheory.SkorokhodIcc.continuous_evalDual`.
- **Rescaling equivalence with $\mathcal{D}[0, 1]$ and Borel/cylindrical theory**: `ProbabilityTheory.skorokhodIccUniformEquivD01`, `ProbabilityTheory.skorokhodIccEquivD01`, `ProbabilityTheory.SkorokhodIcc.secondCountableTopology`, `ProbabilityTheory.SkorokhodIcc.metrizableSpace`, `ProbabilityTheory.SkorokhodIcc.measurable_eval`, `ProbabilityTheory.SkorokhodIcc.cylindricalMeasurableSpace`, `ProbabilityTheory.SkorokhodIcc.borel_eq_cylindricalMeasurableSpace`, `ProbabilityTheory.SkorokhodIcc.measure_eq_of_cylindrical`, `ProbabilityTheory.SkorokhodIcc.measure_eq_of_fin_eval`, `ProbabilityTheory.SkorokhodIcc.measure_eq_of_map_eval`.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*; [Mitoma 1983](https://doi.org/10.1214/aop/1176993447), *Tightness of Probabilities on C([0, 1]; Y') and D([0, 1]; Y')*


### The $L_p$ Metric on Half-Line Skorokhod Paths

`PaperLib.Probability.SkorokhodSpace.LpMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SkorokhodSpace/LpMetric.lean) · 50 public theorems · 8 definitions · 1,325 lines

This module equips the half-line Skorokhod space $D([0, \infty), E)$ (`ProbabilityTheory.SkorokhodSpace`) with finite-horizon $L_p$ semimetrics (`lpDistOn`), the discounted half-line $L_p$ metric (`lpHalfLineDist`), and the diamond-free Borel metric space wrapper `ProbabilityTheory.SkorokhodLp`. It proves right-continuity rigidity of `lpDistOn`, continuity of `ofSkorokhod : SkorokhodSpace E → SkorokhodLp p E` from the $J_1$ topology, finite-horizon cutoff transfer of convergence in distribution, and local continuity of occupation-time ratios away from boundary visits.

**Main declarations**

- `ProbabilityTheory.SkorokhodSpace.cutoffZero` and its API (`isCadlag_cutoffZero`, `cutoffZero_def`, `cutoffZero_apply`, `cutoffZero_of_lt`, `cutoffZero_of_le`, `cutoffZero_zero`, `cutoffZero_cutoffZero`, `cutoffZero_zero_path`).
- `ProbabilityTheory.SkorokhodSpace.lpDistOn` and its API (`lpDistOn_def`, `lpDistOn_nonneg`, `lpDistOn_self`, `lpDistOn_symm`, `memLp_sub_Ioc`, `lpDistOn_lt_top`, `lpDistOn_eq_rpow_integral`, `lpDistOn_triangle`, `lpDistOn_mono`, `lpDistOn_eq_zero_iff`, `lpDistOn_cutoffZero_self`, `lpDistOn_cutoffZero_cutoffZero`).
- `ProbabilityTheory.SkorokhodSpace.lpHalfLineDist` and its API (`lpHalfLineDist_def`, `lpHalfLineDist_nonneg`, `lpHalfLineDist_self`, `lpHalfLineDist_symm`, `lpHalfLineDist_le_one`, `lpHalfLineDist_triangle`, `lpHalfLineDist_eq_zero_iff`, `lpHalfLineDist_cutoffZero_le`).
- `ProbabilityTheory.SkorokhodLp` (`ext`, `ofSkorokhod`, `cutoffZero`, `instMetricSpace`, `instMeasurableSpace`, `instBorelSpace`, `continuous_ofSkorokhod`, `measurable_ofSkorokhod`).
- `ProbabilityTheory.tendstoInDistribution_skorokhodLp_of_cutoffZero`, `ProbabilityTheory.SkorokhodLp.occupationRatio`, and `ProbabilityTheory.SkorokhodLp.continuousAt_occupationRatio` (with `_of_borel`, `_of_isOpen`, `_of_isClosed`).
- Step-path witnesses (`ProbabilityTheory.SkorokhodSpace.indicatorIciOne`, `lpDistOn_zero_indicatorIciOne_of_le_one`, `lpDistOn_zero_indicatorIciOne_of_one_le`, `lpHalfLineDist_zero_indicatorIciOne`, `lpHalfLineDist_cutoffZero_two_indicatorIciOne`, `ProbabilityTheory.SkorokhodLp.continuousAt_occupationRatio_zero_witness`).

**Sources**: [Whitt 2002](https://doi.org/10.1007/b97479), *Stochastic-Process Limits*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*; [Guo, Tan & Touzi 2016](https://doi.org/10.1016/j.spa.2016.07.005), *Tightness and duality of martingale transport on the Skorokhod space*


### Mitoma's Tightness Criterion and Sequential Compactness in $D([0, T], N')$

`PaperLib.Probability.SkorokhodSpace.Mitoma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SkorokhodSpace/Mitoma.lean) · 17 public theorems · 0 definitions · 973 lines

Establishes endpoint-evaluation continuity and Hausdorff separation on the general compact-interval Skorokhod space $D([0, T], E)$ (`ProbabilityTheory.SkorokhodIcc T E`), algebraic linearity and forward pushforward of tightness along strong-dual coordinate evaluations (`SkorokhodIcc.evalDual`), the Mitoma–Jakubowski tightness and sequential relative compactness theorem (`mitoma_tightness_skorokhodIcc`) on $D([0, T], N'_\beta)$ (`SkorokhodIcc T (StrongDual ℝ N)`) for a real nuclear Fréchet space $N$ and horizon $T > 0$ (Mitoma, *Ann. Probab.* **11** (1983), 989–999, Theorems 3.1 & 4.1; Jakubowski, *Ann. Inst. H. Poincaré Probab. Statist.* **22** (1986), no. 3, 263–285, Theorem 4.6), its equivalence and subsequential-uniqueness convergence corollaries, and unconditional base-case and sharpness results under standard Lean axioms.

**Main results**

- **Endpoint evaluations, Hausdorff separation, and forward tightness pushforward**: `PaperLib.ProbabilityTheory.SkorokhodIcc.uniformContinuous_eval_zero`, `PaperLib.ProbabilityTheory.SkorokhodIcc.continuous_eval_zero`, `PaperLib.ProbabilityTheory.SkorokhodIcc.uniformContinuous_eval_right`, `PaperLib.ProbabilityTheory.SkorokhodIcc.continuous_eval_right`, `PaperLib.ProbabilityTheory.SkorokhodIcc.instT2Space`, `PaperLib.ProbabilityTheory.SkorokhodIcc.evalDual_zero`, `PaperLib.ProbabilityTheory.SkorokhodIcc.evalDual_add`, `PaperLib.ProbabilityTheory.SkorokhodIcc.evalDual_neg`, `PaperLib.ProbabilityTheory.SkorokhodIcc.evalDual_smul`, `PaperLib.ProbabilityTheory.SkorokhodIcc.evalDual_const`, `PaperLib.ProbabilityTheory.isTightMeasureSet_map_evalDual_of_isTightMeasureSet`.
- **Mitoma–Jakubowski tightness and sequential compactness theorems**: `PaperLib.ProbabilityTheory.mitoma_tightness_skorokhodIcc`, `PaperLib.ProbabilityTheory.jakubowski_sequential_compactness_skorokhodIcc`.
- **Equivalence and subsequential-uniqueness corollaries**: `PaperLib.ProbabilityTheory.isTightMeasureSet_skorokhodIcc_strongDual_iff`, `PaperLib.ProbabilityTheory.exists_subseq_tendsto_skorokhodIcc_strongDual_of_tight`, `PaperLib.ProbabilityTheory.tendsto_skorokhodIcc_strongDual_of_tight_of_subseq_unique`.
- **Zero-dimensional base case and sharpness counterexample**: `PaperLib.ProbabilityTheory.mitoma_tightness_skorokhodIcc_of_subsingleton`, `PaperLib.ProbabilityTheory.not_isTightMeasureSet_skorokhodIcc_strongDual_escaping_dirac`.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Mitoma 1983](https://doi.org/10.1214/aop/1176993447), *Tightness of Probabilities on C([0, 1]; Y') and D([0, 1]; Y')*; [Fonseca-Mora 2020](https://doi.org/10.4064/sm180629-25-11), *Tightness and weak convergence of probabilities on the Skorokhod space on the dual of a nuclear space and applications*


### Tightness of Monotone Random Walks in Skorokhod Space $\mathcal{D}[0, 1]$

`PaperLib.Probability.SkorokhodSpace.MonotoneWalkTightness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SkorokhodSpace/MonotoneWalkTightness.lean) · 5 public theorems · 3 definitions · 870 lines

This module establishes modulus bounds and Prokhorov tightness criteria for flat-right piecewise-constant embeddings `ProbabilityTheory.flatRightInterpD01` of nondecreasing sequences and partial sums of non-negative independent random variables in `ProbabilityTheory.SkorokhodD01`.

**Main declarations**

- `ProbabilityTheory.skorokhodStepModulus_flatRightInterpD01_eq_zero_of_lt`: vanishing of the $\delta$-sparse step-partition modulus of `flatRightInterpD01 f m` when $\delta < 1 / (2m)$ (or $\delta < 1$ for $m = 0$).
- `ProbabilityTheory.skorokhodModulus3_flatRightInterpD01_le_of_monotone`: bound on Billingsley's three-point modulus $w''(\Phi_m(f), 3\delta)$ for nondecreasing sequences with small-increment sum at most $M$ and separated large increments exceeding $a$.
- `ProbabilityTheory.skorokhodStepModulus_flatRightInterpD01_le_of_monotone`: bound $w'(\Phi_m(f), \delta) \le 4M$ under the additional left- and right-boundary large-jump exclusions.
- `ProbabilityTheory.isTightMeasureSet_flatRightInterpD01_of_nonneg_indep`: tightness in $\mathcal{D}[0, 1]$ of laws of flat-right partial-sum processes of non-negative independent triangular arrays satisfying endpoint tightness, small-jump $L^1$ control, and $O(1 / m_n)$ large-jump tail bounds.
- `ProbabilityTheory.exists_isTightMeasureSet_flatRightInterpD01_nonneg_indep`: non-vacuity witness for `isTightMeasureSet_flatRightInterpD01_of_nonneg_indep` via pure-jump Bernoulli triangular arrays on `Fin (n + 1) → Bool` with step counts $m_n = n + 1$ and jump probability $1 / (n + 1)$.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*; [Aldous 1978](https://doi.org/10.1214/aop/1176995579), *Stopping Times and Tightness*


### Oscillation Modulus, Jump Counts, and $J_1$ Perturbation Bounds on $\mathcal{D}[0, 1]$

`PaperLib.Probability.SkorokhodSpace.Oscillation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SkorokhodSpace/Oscillation.lean) · 56 public theorems · 11 definitions · 1,421 lines

Flags: 1 formalization caveat

This module develops the uniform oscillation modulus, jump functional and thresholded jump sets, Borel measurability of jump counts, an additive $J_1$-perturbation inequality, and $J_1$ jump-stability matching bounds on `ProbabilityTheory.SkorokhodD01` ($\mathcal{D}[0, 1]$).

**Main declarations**

- **Cylindrical measurability and uniform supremum helpers**: `ProbabilityTheory.SkorokhodD01.measurable_of_eval`, `ProbabilityTheory.SkorokhodD01.iSup_abs_sub_bddAbove`, `ProbabilityTheory.SkorokhodD01.abs_sub_le_iSup_abs_sub`, `ProbabilityTheory.SkorokhodD01.iSup_abs_sub_nonneg`.
- **Oscillation modulus on $\mathcal{D}[0, 1]$**: `ProbabilityTheory.SkorokhodD01.oscillation`, `ProbabilityTheory.SkorokhodD01.oscillation_of_nonpos`, `ProbabilityTheory.SkorokhodD01.oscillation_const`, `ProbabilityTheory.SkorokhodD01.oscillation_mono`, `ProbabilityTheory.SkorokhodD01.oscillation_neg`, `ProbabilityTheory.SkorokhodD01.oscillation_add_le`, `ProbabilityTheory.SkorokhodD01.oscillation_smul`, `ProbabilityTheory.SkorokhodD01.abs_sub_le_oscillation`, `ProbabilityTheory.SkorokhodD01.oscillation_le_iff`, `ProbabilityTheory.SkorokhodD01.oscillation_rescaled_le`, `ProbabilityTheory.SkorokhodD01.oscillation_comp_le`.
- **Additive $J_1$ perturbation bound**: `ProbabilityTheory.skorokhodJ1Dist_add_le`, `ProbabilityTheory.SkorokhodD01.dist_add_le`.
- **Jump functional, thresholded jump sets, and Borel measurability**: `ProbabilityTheory.SkorokhodD01.jump`, `ProbabilityTheory.SkorokhodD01.jumpSetGt`, `ProbabilityTheory.SkorokhodD01.finite_jumpSetGt`, `ProbabilityTheory.SkorokhodD01.jumpFinsetGt`, `ProbabilityTheory.SkorokhodD01.jumpCountGt`, `ProbabilityTheory.SkorokhodD01.measurable_jumpCountGt`.
- **$J_1$ jump stability and injective matching**: `ProbabilityTheory.exists_inj_jumpFinsetGt_of_skorokhodJ1Dist_le`, `ProbabilityTheory.jumpCountGt_le_of_skorokhodJ1Dist_le`, `ProbabilityTheory.jumpCountGt_sandwich_of_skorokhodJ1Dist_le`.
- **Non-vacuity and sharpness witnesses**: `ProbabilityTheory.SkorokhodD01.stepHalf`, `ProbabilityTheory.SkorokhodD01.stepHalf_jump_half`, `ProbabilityTheory.SkorokhodD01.stepHalf_jumpCountGt_half`, `ProbabilityTheory.SkorokhodD01.stepHalf_jumpCountGt_one`, `ProbabilityTheory.SkorokhodD01.stepHalf_oscillation_of_pos`, `ProbabilityTheory.SkorokhodD01.exists_infinite_jumpSetGt_zero`.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Whitt 2002](https://doi.org/10.1007/b97479), *Stochastic-Process Limits*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*


### Fixed Discontinuity Times and Prokhorov Convergence on `SkorokhodSpace E`

`PaperLib.Probability.SkorokhodSpace.ProkhorovCriterion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SkorokhodSpace/ProkhorovCriterion.lean) · 14 public theorems · 7 definitions · 1,271 lines

This module establishes fixed-discontinuity countability, finite-dimensional law uniqueness, and Prokhorov weak convergence criteria on the half-line Skorokhod space `ProbabilityTheory.SkorokhodSpace E` ($D([0, \infty), E)$) for separable metric and pseudometric Borel state spaces $E$:

1. **Fixed discontinuity times and finite-dimensional uniqueness**: every path in `SkorokhodSpace E` is continuous at $0$, every finite Borel measure on `SkorokhodSpace E` has at most countably many fixed discontinuity times $t \in \mathbb{R}_{\ge 0}$ (none of which is $0$), and probability measures on `SkorokhodSpace E` are uniquely determined by their finite-dimensional distributions on any dense subset $T \subseteq \mathbb{R}_{\ge 0}$.
2. **Prokhorov finite-dimensional and clopen $\pi$-system convergence**: for a separable metric Borel space `E`, tightness together with convergence of finite-dimensional distributions on a co-countable time set (or convergence on finite-dimensional cylinders built from a clopen $\pi$-system generating `borel E` along strictly increasing time grids starting at $0$) implies weak convergence in `ProbabilityMeasure (SkorokhodSpace E)` and convergence in distribution.
3. **Non-vacuity witnesses**: concrete non-degenerate witnesses on `SkorokhodSpace (ℝ × ℝ)` and `SkorokhodSpace ℤ`.

**Main declarations**

- **Fixed discontinuity times and law uniqueness**: `SkorokhodSpace.continuousAt_zero`, `SkorokhodSpace.zero_notMem_not_ae_continuousAt_eval`, `SkorokhodSpace.countable_not_ae_continuousAt_eval`, `SkorokhodSpace.measure_eq_of_cylindrical_of_separable`, `SkorokhodSpace.measure_eq_of_fin_eval_of_separable`, `SkorokhodSpace.measure_eq_of_map_eval_of_separable`, `SkorokhodSpace.measure_eq_of_map_eval_dense`.
- **Prokhorov convergence criteria**: `SkorokhodSpace.tendsto_probabilityMeasure_of_isTightMeasureSet_of_fidi_cocountable`, `SkorokhodSpace.tendsto_probabilityMeasure_of_isTightMeasureSet_of_fidi`, `SkorokhodSpace.tendstoInDistribution_of_isTightMeasureSet_of_fidi_cocountable`, `SkorokhodSpace.tendstoInDistribution_of_isTightMeasureSet_of_fidi`, `SkorokhodSpace.tendsto_probabilityMeasure_of_isTightMeasureSet_of_clopen_piSystem`.
- **Concrete witnesses**: `SkorokhodSpace.exists_distinct_jump_paths_prod_real`, `SkorokhodSpace.exists_tendsto_dirac_skorokhod_int_of_clopen_piSystem`.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*


### Metrizability, Separability, and Cylindrical $\sigma$-Algebra of `SkorokhodSpace E`

`PaperLib.Probability.SkorokhodSpace.SeparableMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SkorokhodSpace/SeparableMetric.lean) · 4 public theorems · 9 definitions · 915 lines

This module develops the foundational topological and Borel-measurability properties of the half-line Skorokhod space `ProbabilityTheory.SkorokhodSpace E` ($D([0, \infty), E)$) for separable metric and pseudometric state spaces $E$:

1. **Hausdorff separation and metrizability**: for any metric space `E`, `SkorokhodSpace E` is $T_0$ (hence $T_2$) and metrizable under its Skorokhod $J_1$ uniformity.
2. **Separability and second-countability**: for any separable pseudometric space `E`, rational piecewise-constant càdlàg step paths with values in a countable dense subset of `E` form a countable dense subset of `SkorokhodSpace E`, making `SkorokhodSpace E` separable and second-countable.
3. **Borel and cylindrical $\sigma$-algebras**: for any separable pseudometric Borel space `E`, every coordinate evaluation $x \mapsto x(t)$ is Borel measurable and the Borel $\sigma$-algebra on `SkorokhodSpace E` coincides with `cylindricalSigmaAlgebra E`.

**Main declarations**

- **Separation and metrizability**: `SkorokhodSpace.instT0Space`, `SkorokhodSpace.instMetrizableSpace`.
- **Separability and second-countability**: `SkorokhodSpace.instSeparableSpace`, `SkorokhodSpace.instSecondCountableTopologyOfSeparable`.
- **Cylindrical $\sigma$-algebra and Borel coincidence**: `SkorokhodSpace.cylindricalSigmaAlgebra`, `SkorokhodSpace.cylindricalSigmaAlgebra_def`, `SkorokhodSpace.measurable_eval_of_separable`, `SkorokhodSpace.borel_eq_cylindricalSigmaAlgebra`, `SkorokhodSpace.instMeasurableSpace_eq_cylindricalSigmaAlgebra`.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*


### Pointwise Order and First-Order Stochastic Dominance on Skorokhod Space

`PaperLib.Probability.SkorokhodSpace.StochasticOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SkorokhodSpace/StochasticOrder.lean) · 24 public theorems · 3 definitions · 519 lines

This module equips the half-line Skorokhod space $D([0, \infty), E)$ (`ProbabilityTheory.SkorokhodSpace`) with its pointwise preorder and partial order, develops first-order stochastic dominance (`ProbabilityTheory.StochasticLe`) on general preordered measurable spaces, and specializes the resulting comparison calculus to Borel probability laws and path functionals on `ProbabilityTheory.SkorokhodSpace ℝ`.

**Main declarations**

- **Pointwise order on $D([0, \infty), E)$**: `ProbabilityTheory.SkorokhodSpace.instPreorder`, `ProbabilityTheory.SkorokhodSpace.instPartialOrder`, `ProbabilityTheory.SkorokhodSpace.le_def`, `ProbabilityTheory.SkorokhodSpace.monotone_eval`, `ProbabilityTheory.SkorokhodSpace.monotone_const`.
- **First-order stochastic dominance on preordered measurable spaces**: `ProbabilityTheory.StochasticLe`, `ProbabilityTheory.stochasticLe_def`, `ProbabilityTheory.StochasticLe.refl`, `ProbabilityTheory.StochasticLe.trans`, `ProbabilityTheory.StochasticLe.map`, `ProbabilityTheory.stochasticLe_iff_lintegral`, `ProbabilityTheory.StochasticLe.lintegral_le`, `ProbabilityTheory.StochasticLe.measure_le_of_isUpperSet`, `ProbabilityTheory.StochasticLe.measureReal_le_of_isUpperSet`, `ProbabilityTheory.StochasticLe.integral_le`, `ProbabilityTheory.stochasticLe_map_of_ae_le`, `IsCoupling.stochasticLe_of_ae_fst_le_snd`.
- **Coordinate tails, joint measurability, positive occupation time, and sharpness on $D([0, \infty), \mathbb{R})$**: `ProbabilityTheory.StochasticLe.measure_eval_gt_le`, `ProbabilityTheory.StochasticLe.measureReal_eval_gt_le`, `ProbabilityTheory.StochasticLe.cdf_eval_le`, `ProbabilityTheory.SkorokhodSpace.measurable_uncurry_eval`, `ProbabilityTheory.SkorokhodSpace.posOccupationTime`, `ProbabilityTheory.SkorokhodSpace.measurable_posOccupationTime`, `ProbabilityTheory.SkorokhodSpace.monotone_posOccupationTime`, `ProbabilityTheory.StochasticLe.lintegral_posOccupationTime_le`, `ProbabilityTheory.SkorokhodSpace.stochasticLe_dirac_const_iff`, `ProbabilityTheory.SkorokhodSpace.exists_cdf_eval_eq_not_stochasticLe`.

**Sources**: [Whitt 2002](https://doi.org/10.1007/b97479), *Stochastic-Process Limits*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Guo, Tan & Touzi 2016](https://doi.org/10.1016/j.spa.2016.07.005), *Tightness and duality of martingale transport on the Skorokhod space*


### Billingsley Three-Point Tightness and Prokhorov Convergence in $\mathcal{D}[0, 1]$

`PaperLib.Probability.SkorokhodSpace.Tightness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SkorokhodSpace/Tightness.lean) · 9 public theorems · 2 definitions · 1,081 lines

This module establishes Billingsley's three-point maximal inequality for independent-increment arrays, the resulting three-point modulus tail bound and tightness criterion for càdlàg partial-sum step processes `flatRightInterpD01`, countability of fixed discontinuity times, dense finite-dimensional uniqueness of laws, the Prokhorov convergence theorem on `ProbabilityTheory.SkorokhodD01` ($\mathcal{D}[0, 1]$), and nontrivial compactness and tightness witnesses.

**Main declarations**

- Billingsley 3-point tightness: `ProbabilityTheory.measureReal_threePointMax_le_of_indep`, `ProbabilityTheory.measureReal_skorokhodModulus3_flatRightInterpD01_le`, `ProbabilityTheory.isTightMeasureSet_flatRightInterpD01_of_tail_bound`.
- Prokhorov convergence: `ProbabilityTheory.countable_not_ae_continuousAt_eval`, `ProbabilityTheory.measure_eq_of_map_eval_dense`, `ProbabilityTheory.tendstoInDistribution_skorokhodD01_of_isTightMeasureSet_of_fidi_cocountable`, `ProbabilityTheory.tendstoInDistribution_skorokhodD01_of_isTightMeasureSet_of_fidi`.
- Non-vacuity witnesses: `ProbabilityTheory.exists_isTightMeasureSet_flatRightInterpD01_gaussian`, `ProbabilityTheory.exists_isCompact_skorokhodD01_nontrivial`.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*; [Aldous 1978](https://doi.org/10.1214/aop/1176995579), *Stopping Times and Tightness*


### Left-Limit Time Reversal on Skorokhod $J_1$ Spaces

`PaperLib.Probability.SkorokhodSpace.TimeReversal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SkorokhodSpace/TimeReversal.lean) · 92 public theorems · 15 definitions · 1,425 lines

Flags: 4 formalization caveats

This module develops left-limit extraction and càdlàg left-limit time reversal on both the compact-interval Skorokhod space `ProbabilityTheory.SkorokhodD01` ($\mathcal{D}[0, 1]$) and the half-line Skorokhod space `ProbabilityTheory.SkorokhodSpace ℝ` ($D([0, \infty), \mathbb{R})$).

**Main declarations**

- **Left limits on `[0, 1]`**: `SkorokhodD01.leftLim`, `SkorokhodD01.leftLim_zero`, `SkorokhodD01.tendsto_nhdsLT_leftLim`, `SkorokhodD01.leftLim_eq_of_tendsto_nhdsLT`, `SkorokhodD01.leftLim_eq_apply_of_continuousAt`, `SkorokhodD01.leftLim_const`, `SkorokhodD01.leftLim_ofContinuous`, `SkorokhodD01.abs_leftLim_sub_le_iSup_abs_sub`.
- **Reflected time changes**: `TimeChange01.reflect`, `TimeChange01.reflect_reflect`, `TimeChange01.reflect_one`, `TimeChange01.reflect_mul`, `TimeChange01.reflect_inv`, `timeChangeDist_reflect`.
- **Left-limit time reversal on $\mathcal{D}[0, 1]$**: `SkorokhodD01.timeReversal`, `SkorokhodD01.timeReversalLinearMap`, `SkorokhodD01.leftLim_timeReversal`, `SkorokhodD01.timeReversal_timeReversal_eq_iff`, `SkorokhodD01.exists_not_continuous_timeReversal_involutive`, `SkorokhodD01.exists_timeReversal_timeReversal_ne`, `skorokhodJ1Cost_timeReversal_reflect_le`, `skorokhodJ1Dist_timeReversal_le`, `lipschitzWith_timeReversal`, `continuous_timeReversal`, `measurable_timeReversal`, `skorokhodJ1Dist_timeReversal_eq`.
- **Half-line left limits, horizon-$T$ reversal, and bridges**: `SkorokhodSpace.leftLim`, `SkorokhodSpace.measurable_leftLim`, `SkorokhodSpace.timeReversalAt`, `SkorokhodSpace.timeReversalAtLinearMap`, `SkorokhodSpace.measurable_timeReversalAt`, `SkorokhodSpace.toSkorokhodD01`, `SkorokhodD01.toSkorokhodSpace`, `SkorokhodSpace.measurable_toSkorokhodD01`, `SkorokhodD01.continuous_toSkorokhodSpace`, `SkorokhodSpace.continuousAt_toSkorokhodD01_of_continuousAt`, `SkorokhodSpace.timeReversal_toSkorokhodD01`, `SkorokhodSpace.continuousAt_timeReversalAt_of_continuousAt`, `SkorokhodSpace.not_continuousAt_timeReversalAt_one_indicator_Ici_one`.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*; [Whitt 2002](https://doi.org/10.1007/b97479), *Stochastic-Process Limits*


### Skorokhod Space $\mathcal{D}[0, 1]$ and Billingsley's $J_1$ Metric

`PaperLib.Probability.SkorokhodSpace.UnitInterval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SkorokhodSpace/UnitInterval.lean) · 111 public theorems · 13 definitions · 1,040 lines

This module develops the real-valued Skorokhod space $\mathcal{D}[0, 1]$ of càdlàg functions on the unit interval `I := Set.Icc (0 : ℝ) 1`, equipped with Billingsley's $J_1$ metric, its Borel $\sigma$-algebra, continuity of point evaluations, flat-right piecewise-constant embeddings with Borel measurability, and the 1-Lipschitz supremum functional criterion refuting weak convergence.

**Main declarations**

- `ProbabilityTheory.IsCadlagOnIcc`, `ProbabilityTheory.isCadlagOnIcc_iff`, `ProbabilityTheory.isCadlagOnIcc_iff_isCadlag`: càdlàg predicate on `[0, 1]`, bridged to Mathlib's `IsCadlag`, with witnesses `ProbabilityTheory.isCadlagOnIcc_indicator_Ici_half` and `ProbabilityTheory.not_isCadlagOnIcc_indicator_Ioi_half`
- `ProbabilityTheory.TimeChange01`: the group of strictly increasing homeomorphisms of `[0, 1]`
- `ProbabilityTheory.SkorokhodD01`: the real vector space $\mathcal{D}[0, 1]$ (`ProbabilityTheory.SkorokhodD01.instAddCommGroup`, `ProbabilityTheory.SkorokhodD01.instModule`, `ProbabilityTheory.SkorokhodD01.const`, `ProbabilityTheory.SkorokhodD01.ofContinuous`, `ProbabilityTheory.SkorokhodD01.exists_not_continuous_skorokhodD01`) with Billingsley's $J_1$ metric `ProbabilityTheory.skorokhodJ1Dist`, Borel $\sigma$-algebra, and evaluation continuity (`ProbabilityTheory.continuous_eval_zero`, `ProbabilityTheory.continuous_eval_one`, `ProbabilityTheory.continuousAt_eval_of_continuousAt`)
- `ProbabilityTheory.flatRightInterpD01`, `ProbabilityTheory.lipschitzWith_flatRightInterpD01_fin`, `ProbabilityTheory.continuous_flatRightInterpD01_fin`, `ProbabilityTheory.measurable_flatRightInterpD01`, `ProbabilityTheory.aemeasurable_flatRightInterpD01`: flat-right step interpolation into `SkorokhodD01` and its 1-Lipschitz continuity/measurability
- `ProbabilityTheory.supFunctional`, `ProbabilityTheory.lipschitzWith_supFunctional`, `ProbabilityTheory.supFunctional_flatRightInterpD01`, `ProbabilityTheory.not_tendsto_probabilityMeasure_skorokhodD01_of_supFunctional`, `ProbabilityTheory.not_tendstoInDistribution_skorokhodD01_of_supFunctional`: the 1-Lipschitz supremum functional and weak non-convergence criterion

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Whitt 2002](https://doi.org/10.1007/b97479), *Stochastic-Process Limits*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*


