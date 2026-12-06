# Optimal Search

Area `PaperLib.Optimization.OptimalSearch` of DeepMind's PaperLib: 7 modules, 303 public theorems, 50 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Asymptotics` | 7 | Uniform-Homogeneous Explicit Water-Filling and Asymptotic Detection Certainty |
| `Basic` | 79 | Optimal Search Carriers, Regular Detection Functions, and Plan Classes |
| `Defs` | 98 | Stationary-Target Optimal Search: Definitions and Regularity |
| `DiscreteExistence` | 2 | Arkin--Stone Existence of Uniformly Optimal Discrete Search Plans |
| `Existence` | 2 | Arkin--Stone Existence of Uniformly Optimal Euclidean Search Plans |
| `Stone` | 39 | Stone's Characterization of Uniformly Optimal Search Plans |
| `WaterFilling` | 76 | Koopman–Stone Water-Filling Optimality |

### Uniform-Homogeneous Explicit Water-Filling and Asymptotic Detection Certainty

`PaperLib.Optimization.OptimalSearch.Asymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/OptimalSearch/Asymptotics.lean) · 7 public theorems · 0 definitions · 191 lines

Explicit equal-sharing closed forms for Stone's canonical water-filling search plan under uniform prior distributions and spatially homogeneous sensors (including Koopman's homogeneous random-search law), together with pointwise effort divergence on the positive-density support and asymptotic certainty of target detection as cumulative search effort diverges to `+∞`.

**Main declarations**

- `Optimization.OptimalSearch.waterFillingPlan_uniform_homogeneous`, `Optimization.OptimalSearch.subjectiveDetectionProb_waterFillingPlan_uniform_homogeneous`, `Optimization.OptimalSearch.subjectiveDetectionProb_waterFillingPlan_uniform_one_sub_exp`.
- `Optimization.OptimalSearch.gt_invMarginalReturn_invTotalMarginal`, `Optimization.OptimalSearch.tendsto_invMarginalReturn_invTotalMarginal_atTop`, `Optimization.OptimalSearch.tendsto_waterFillingPlan_atTop`, `Optimization.OptimalSearch.tendsto_subjectiveDetectionProb_waterFillingPlan_atTop`.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Koopman 1957](https://doi.org/10.1287/opre.5.5.613), *The theory of search. III. The optimum distribution of searching effort*; [Scutari, Palomar & Barbarossa 2008](https://doi.org/10.1109/tit.2008.924723), *Asynchronous Iterative Water-Filling for Gaussian Frequency-Selective Interference Channels*


### Optimal Search Carriers, Regular Detection Functions, and Plan Classes

`PaperLib.Optimization.OptimalSearch.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/OptimalSearch/Basic.lean) · 79 public theorems · 12 definitions · 912 lines

Foundational measure-theoretic and analytic theory for optimal search allocations and sequential search plans over an ambient measurable space `(X, μ)` restricted to a possibility region `s`: target densities (`IsTargetDensityOn`), allocations and effort cost (`IsAllocationOn`, `effortCost`), Koopman–de Guenin regular detection functions (`IsDetectionFunctionOn`, `detectionDeriv`, `IsRegularDetectionOn`, `IsHomogeneousDetectionOn`) with strict concavity, strict `1 / y` marginal-return bound, and spatially varying Koopman exponential sensors `(x, y) ↦ 1 - exp (-w x * y)`, substitution measurability and integrability, subjective detection probability concavity, nonemptiness of `InPlanClass`, static-to-dynamic uniform optimality reduction, and `Measure.count` countable/`Finset` bridges.

**Main declarations**

- `Optimization.OptimalSearch.IsTargetDensityOn`, `Optimization.OptimalSearch.IsAllocationOn`, `Optimization.OptimalSearch.effortCost`.
- `Optimization.OptimalSearch.IsDetectionFunctionOn`, `Optimization.OptimalSearch.detectionDeriv`, `Optimization.OptimalSearch.IsRegularDetectionOn`, `Optimization.OptimalSearch.IsHomogeneousDetectionOn`, `Optimization.OptimalSearch.IsRegularDetectionOn.strictMonoOn`, `Optimization.OptimalSearch.IsRegularDetectionOn.strictConcaveOn`, `Optimization.OptimalSearch.IsRegularDetectionOn.sub_lt_detectionDeriv_mul`, `Optimization.OptimalSearch.IsRegularDetectionOn.sub_le_detectionDeriv_mul`, `Optimization.OptimalSearch.IsRegularDetectionOn.detectionDeriv_lt_one_div`, `Optimization.OptimalSearch.IsRegularDetectionOn.detectionDeriv_le_one_div`, `Optimization.OptimalSearch.IsRegularDetectionOn.tendsto_detectionDeriv_atTop`, `Optimization.OptimalSearch.IsRegularDetectionOn.measurable_indicator_detectionDeriv`, `Optimization.OptimalSearch.isRegularDetectionOn_one_sub_exp_mul`, `Optimization.OptimalSearch.isRegularDetectionOn_one_sub_exp`.
- `Optimization.OptimalSearch.subjectiveDetectionProb`, `Optimization.OptimalSearch.aestronglyMeasurable_detection_comp_mul`, `Optimization.OptimalSearch.integrableOn_detection_comp_mul`, `Optimization.OptimalSearch.subjectiveDetectionProb_concave_combo`, `Optimization.OptimalSearch.IsEffortSchedule`, `Optimization.OptimalSearch.IsSearchPlanOn`, `Optimization.OptimalSearch.InPlanClass`, `Optimization.OptimalSearch.inPlanClass_mul_targetDensity`, `Optimization.OptimalSearch.nonempty_inPlanClass`, `Optimization.OptimalSearch.IsUniformlyOptimalPlan`, `Optimization.OptimalSearch.isUniformlyOptimalPlan_iff_forall_allocation`.
- `Optimization.OptimalSearch.effortCost_count`, `Optimization.OptimalSearch.subjectiveDetectionProb_count`, `Optimization.OptimalSearch.effortCost_count_finset`, `Optimization.OptimalSearch.subjectiveDetectionProb_count_finset`.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Aliprantis & Border 2014](https://doi.org/10.1007/978-3-662-03961-8), *Infinite Dimensional Analysis: A Hitchhiker's Guide*; [Koopman 1956](https://doi.org/10.1287/opre.4.5.503), *The theory of search. II. Target detection*; [Koopman 1957](https://doi.org/10.1287/opre.5.5.613), *The theory of search. III. The optimum distribution of searching effort*; [Weitzman 1979](https://doi.org/10.2307/1910412), *Optimal search for the best alternative*


### Stationary-Target Optimal Search: Definitions and Regularity

`PaperLib.Optimization.OptimalSearch.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/OptimalSearch/Defs.lean) · 98 public theorems · 20 definitions · 1,090 lines

Flags: 1 formalization caveat

Foundational definitions and elementary analytic/measure-theoretic properties for the Koopman–Stone stationary-target optimal search problem on a measurable space `(α : Type*) [MeasurableSpace α]` with search space `X : Set α` and base measure `μ : Measure α`:

1. **Target densities, allocations, and detection probability** (`Optimization.IsTargetPDF`, `Optimization.IsAllocation`, `Optimization.allocationCost`, `Optimization.detectionProb`).
2. **Search plans, budgets, and uniform optimality** (`Optimization.IsSearchPlan`, `Optimization.IsBudgetSearchPlan`, `Optimization.IsUniformlyOptimal`).
3. **Regular and exhaustive detection functions** (`Optimization.IsRegularDetection`, `Optimization.IsExhaustiveDetection`, `Optimization.expDetection`, `Optimization.expDetectionDeriv`).
4. **Marginal attractiveness, total effort, and Stone search plans** (`Optimization.marginalAttractiveness`, `Optimization.invMarginalAttractiveness`, `Optimization.totalEffort`, `Optimization.invTotalEffort`, `Optimization.stoneSearchPlan`).
5. **Searched regions, posterior densities, and additional effort** (`Optimization.searchedRegion`, `Optimization.posteriorDenom`, `Optimization.posteriorDensity`, `Optimization.additionalEffort`).

**Main declarations**

- **Target densities & allocations**: `Optimization.IsTargetPDF`, `Optimization.isTargetPDF_def`, `Optimization.IsTargetPDF.of_measurable`, `Optimization.IsTargetPDF.aestronglyMeasurable`, `Optimization.IsTargetPDF.nonneg`, `Optimization.IsTargetPDF.integral_eq_one`, `Optimization.IsTargetPDF.integrableOn`, `Optimization.IsTargetPDF.measure_pos_of_pos`, `Optimization.IsAllocation`, `Optimization.isAllocation_def`, `Optimization.IsAllocation.of_measurable`, `Optimization.IsAllocation.aestronglyMeasurable`, `Optimization.IsAllocation.nonneg`, `Optimization.IsAllocation.integrableOn`, `Optimization.allocationCost`, `Optimization.allocationCost_def`, `Optimization.allocationCost_nonneg`, `Optimization.detectionProb`, `Optimization.detectionProb_def`, `Optimization.detectionProb_nonneg`, `Optimization.detectionProb_le_one`, `Optimization.one_sub_detectionProb_eq`.
- **Search plans & optimality**: `Optimization.IsSearchPlan`, `Optimization.isSearchPlan_def`, `Optimization.IsSearchPlan.isAllocation`, `Optimization.IsSearchPlan.monotoneOn`, `Optimization.IsBudgetSearchPlan`, `Optimization.isBudgetSearchPlan_def`, `Optimization.IsBudgetSearchPlan.isSearchPlan`, `Optimization.IsBudgetSearchPlan.cost_eq`, `Optimization.IsUniformlyOptimal`, `Optimization.isUniformlyOptimal_def`, `Optimization.IsUniformlyOptimal.isBudgetSearchPlan`, `Optimization.IsUniformlyOptimal.le`.
- **Detection functions**: `Optimization.IsRegularDetection`, `Optimization.isRegularDetection_def`, `Optimization.IsRegularDetection.continuousOn`, `Optimization.IsExhaustiveDetection`, `Optimization.isExhaustiveDetection_def`, `Optimization.expDetection`, `Optimization.expDetectionDeriv`, `Optimization.isRegularDetection_expDetection`, `Optimization.isExhaustiveDetection_expDetection`.
- **Stone search plan**: `Optimization.marginalAttractiveness`, `Optimization.marginalAttractiveness_apply`, `Optimization.invMarginalAttractiveness`, `Optimization.invMarginalAttractiveness_def`, `Optimization.invMarginalAttractiveness_nonneg`, `Optimization.totalEffort`, `Optimization.totalEffort_def`, `Optimization.totalEffort_nonneg`, `Optimization.invTotalEffort`, `Optimization.invTotalEffort_def`, `Optimization.invTotalEffort_nonneg`, `Optimization.stoneSearchPlan`, `Optimization.stoneSearchPlan_def`, `Optimization.stoneSearchPlan_apply_pos`, `Optimization.stoneSearchPlan_apply_nonpos`, `Optimization.stoneSearchPlan_nonneg`.
- **Posterior updates**: `Optimization.searchedRegion`, `Optimization.searchedRegion_def`, `Optimization.mem_searchedRegion_iff`, `Optimization.posteriorDenom`, `Optimization.posteriorDenom_def`, `Optimization.posteriorDensity`, `Optimization.posteriorDensity_def`, `Optimization.posteriorDensity_apply`, `Optimization.additionalEffort`, `Optimization.additionalEffort_apply`.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Koopman 1956](https://doi.org/10.1287/opre.4.5.503), *The theory of search. II. Target detection*; [Koopman 1957](https://doi.org/10.1287/opre.5.5.613), *The theory of search. III. The optimum distribution of searching effort*; [Weitzman 1979](https://doi.org/10.2307/1910412), *Optimal search for the best alternative*


### Arkin--Stone Existence of Uniformly Optimal Discrete Search Plans

`PaperLib.Optimization.OptimalSearch.DiscreteExistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/OptimalSearch/DiscreteExistence.lean) · 2 public theorems · 5 definitions · 530 lines

Existence of uniformly optimal dynamic search plans on countable discrete spaces under counting measure `Measure.count` without differentiability of the detection function, when `d x` is continuous, concave, and nondecreasing on `[0, ∞)` for every `x ∈ s` and `E` is nonnegative and monotone on `[0, ∞)`. The proof uses Tychonoff product compactness of the budget simplex, uniform series continuity, strictly concave exponential tie-breaking, budget exhaustion, and convex-swap budget monotonicity.

**Main declarations**

- `Optimization.OptimalSearch.exists_uniformlyOptimalPlan_count`
- `Optimization.OptimalSearch.exists_uniformlyOptimalPlan_count_of_isEffortSchedule`

**Sources**: [Aliprantis & Border 2014](https://doi.org/10.1007/978-3-662-03961-8), *Infinite Dimensional Analysis: A Hitchhiker's Guide*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Koopman 1957](https://doi.org/10.1287/opre.5.5.613), *The theory of search. III. The optimum distribution of searching effort*; [Weitzman 1979](https://doi.org/10.2307/1910412), *Optimal search for the best alternative*


### Arkin--Stone Existence of Uniformly Optimal Euclidean Search Plans

`PaperLib.Optimization.OptimalSearch.Existence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/OptimalSearch/Existence.lean) · 2 public theorems · 7 definitions · 1,286 lines

Existence of uniformly optimal dynamic search plans on `EuclideanSpace ℝ (Fin n)` (`0 < n`) under Lebesgue `volume` without differentiability of the detection function, when `d x` is monotone and right-continuous on `[0, ∞)` for every `x ∈ s`, `x ↦ d x y` is a.e. strongly measurable on `volume.restrict s` for every `y ≥ 0`, and `E` is nonnegative and monotone on `[0, ∞)`. The proof constructs upper and lower Lagrangian maximizer envelopes `y⁺` and `y⁻`, verifies measurability via countable rational suprema, establishes Topkis single-crossing monotonicity in the multiplier, handles saturation envelopes `y∞`, and splits jump regions across nested open balls centered at the origin.

**Main declarations**

- `Optimization.OptimalSearch.exists_uniformlyOptimalPlan_euclidean`
- `Optimization.OptimalSearch.exists_uniformlyOptimalPlan_euclidean_of_isEffortSchedule`

**Sources**: [Aliprantis & Border 2014](https://doi.org/10.1007/978-3-662-03961-8), *Infinite Dimensional Analysis: A Hitchhiker's Guide*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Koopman 1957](https://doi.org/10.1287/opre.5.5.613), *The theory of search. III. The optimum distribution of searching effort*; [Weitzman 1979](https://doi.org/10.2307/1910412), *Optimal search for the best alternative*


### Stone's Characterization of Uniformly Optimal Search Plans

`PaperLib.Optimization.OptimalSearch.Stone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/OptimalSearch/Stone.lean) · 39 public theorems · 0 definitions · 1,234 lines

Analytical and measure-theoretic characterization of Stone search plans for stationary-target optimal search on a measurable space `(α : Type*) [MeasurableSpace α]` with search space `X : Set α` and base measure `μ : Measure α`:

1. **Regular detection calculus bounds** (`Optimization.IsRegularDetection.mul_deriv_lt_sub`, `Optimization.IsRegularDetection.sub_lt_mul_deriv`, `Optimization.IsRegularDetection.mul_deriv_le`, `Optimization.IsRegularDetection.mul_deriv_le_one`, `Optimization.IsRegularDetection.lt_one`, `Optimization.IsRegularDetection.tendsto_deriv_atTop_zero`).
2. **Inverse marginal attractiveness** (`Optimization.invMarginalAttractiveness_eq_zero_of_gt`, `Optimization.invMarginalAttractiveness_spec`, `Optimization.invMarginalAttractiveness_eq_of_eq`, `Optimization.invMarginalAttractiveness_le_div`, `Optimization.invMarginalAttractiveness_antitoneOn`, `Optimization.invMarginalAttractiveness_strictAntiOn`, `Optimization.continuousOn_invMarginalAttractiveness`, `Optimization.tendsto_invMarginalAttractiveness_nhdsWithin_zero`, `Optimization.invMarginalAttractiveness_expDetection`).
3. **Total effort and generalized inverse** (`Optimization.aestronglyMeasurable_invMarginalAttractiveness`, `Optimization.integrableOn_invMarginalAttractiveness`, `Optimization.totalEffort_le_one_div`, `Optimization.totalEffort_antitoneOn`, `Optimization.strictAntiOn_totalEffort`, `Optimization.totalEffort_strictAntiOn`, `Optimization.continuousOn_totalEffort`, `Optimization.tendsto_totalEffort_nhdsWithin_zero`, `Optimization.invTotalEffort_pos`, `Optimization.invTotalEffort_le_one_div`, `Optimization.totalEffort_invTotalEffort`, `Optimization.invTotalEffort_totalEffort`, `Optimization.invTotalEffort_eq_of_eq`, `Optimization.invTotalEffort_strictAntiOn`, `Optimization.tendsto_invTotalEffort_atTop`).
4. **Stone's optimality characterization** (`Optimization.stoneSearchPlan_pointwise_le`, `Optimization.stoneSearchPlan_isBudgetSearchPlan`, `Optimization.stoneSearchPlan_isUniformlyOptimal`).
5. **Posterior target density updates and unit-interval example** (`Optimization.posteriorDenom_stoneSearchPlan_pos`, `Optimization.posteriorDensity_stoneSearchPlan_eq_on_compl`, `Optimization.posteriorDensity_stoneSearchPlan_eq_on_searched_expDetection`, `Optimization.expUnitInterval_stoneSearchPlan_eq`, `Optimization.expUnitInterval_detectionProb_eq`, `Optimization.expUnitInterval_isUniformlyOptimal`).

**Public declarations** (extracted from source; the module docstring lists none)

`IsRegularDetection.mul_deriv_lt_sub`, `IsRegularDetection.sub_lt_mul_deriv`, `IsRegularDetection.mul_deriv_le`, `IsRegularDetection.mul_deriv_le_one`, `IsRegularDetection.lt_one`, `IsRegularDetection.tendsto_deriv_atTop_zero`, `invMarginalAttractiveness_eq_zero_of_gt`, `invMarginalAttractiveness_spec`, `invMarginalAttractiveness_eq_of_eq`, `invMarginalAttractiveness_le_div`, `invMarginalAttractiveness_antitoneOn`, `invMarginalAttractiveness_strictAntiOn`, `continuousOn_invMarginalAttractiveness`, `tendsto_invMarginalAttractiveness_nhdsWithin_zero`, `invMarginalAttractiveness_expDetection`, `aestronglyMeasurable_invMarginalAttractiveness`, `integrableOn_invMarginalAttractiveness`, `totalEffort_le_one_div`, `totalEffort_antitoneOn`, `strictAntiOn_totalEffort`, `totalEffort_strictAntiOn`, `continuousOn_totalEffort`, `tendsto_totalEffort_nhdsWithin_zero`, `invTotalEffort_pos`, `invTotalEffort_le_one_div`, `totalEffort_invTotalEffort`, `invTotalEffort_totalEffort`, `invTotalEffort_eq_of_eq`, `invTotalEffort_strictAntiOn`, `tendsto_invTotalEffort_atTop`, `stoneSearchPlan_pointwise_le`, `stoneSearchPlan_isBudgetSearchPlan`, `stoneSearchPlan_isUniformlyOptimal`, `posteriorDenom_stoneSearchPlan_pos`, `posteriorDensity_stoneSearchPlan_eq_on_compl`, `posteriorDensity_stoneSearchPlan_eq_on_searched_expDetection`, `expUnitInterval_stoneSearchPlan_eq`, `expUnitInterval_detectionProb_eq`, `expUnitInterval_isUniformlyOptimal`

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Aliprantis & Border 2014](https://doi.org/10.1007/978-3-662-03961-8), *Infinite Dimensional Analysis: A Hitchhiker's Guide*; [Koopman 1957](https://doi.org/10.1287/opre.5.5.613), *The theory of search. III. The optimum distribution of searching effort*; [Koopman 1956](https://doi.org/10.1287/opre.4.5.503), *The theory of search. II. Target detection*


### Koopman–Stone Water-Filling Optimality

`PaperLib.Optimization.OptimalSearch.WaterFilling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/OptimalSearch/WaterFilling.lean) · 76 public theorems · 6 definitions · 1,325 lines

Measure-theoretic Koopman–Stone water-filling theory for optimal stationary search under regular detection functions over an ambient measurable space `(X, μ)` restricted to a possibility region `s`.

**Main declarations**

- `Optimization.OptimalSearch.marginalReturn`, `Optimization.OptimalSearch.maxMarginalReturn`, `Optimization.OptimalSearch.maxMarginalReturn_pos`, `Optimization.OptimalSearch.aestronglyMeasurable_marginalReturn`.
- `Optimization.OptimalSearch.invMarginalReturn`, `Optimization.OptimalSearch.marginalReturn_invMarginalReturn`, `Optimization.OptimalSearch.lt_invMarginalReturn_iff`, `Optimization.OptimalSearch.invMarginalReturn_eq_iSup_rat`, `Optimization.OptimalSearch.invMarginalReturn_lt_div`, `Optimization.OptimalSearch.aestronglyMeasurable_invMarginalReturn`, `Optimization.OptimalSearch.invMarginalReturn_le_div`, `Optimization.OptimalSearch.isAllocationOn_invMarginalReturn`.
- `Optimization.OptimalSearch.totalInvMarginal`, `Optimization.OptimalSearch.invTotalMarginal`, `Optimization.OptimalSearch.tendsto_totalInvMarginal_nhdsWithin_lt`, `Optimization.OptimalSearch.totalInvMarginal_invTotalMarginal`, `Optimization.OptimalSearch.invTotalMarginal_eq_ofReal_of_totalInvMarginal_eq`, `Optimization.OptimalSearch.strictAntiOn_invTotalMarginal`, `Optimization.OptimalSearch.continuousOn_toReal_invTotalMarginal`, `Optimization.OptimalSearch.continuousOn_invTotalMarginal`.
- `Optimization.OptimalSearch.waterFillingPlan`, `Optimization.OptimalSearch.inPlanClass_waterFillingPlan`, `Optimization.OptimalSearch.subjectiveDetectionProb_le_waterFillingPlan`, `Optimization.OptimalSearch.isUniformlyOptimalPlan_waterFillingPlan`, `Optimization.OptimalSearch.subjectiveDetectionProb_eq_waterFillingPlan_iff`, `Optimization.OptimalSearch.subjectiveDetectionProb_lt_waterFillingPlan`.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Koopman 1957](https://doi.org/10.1287/opre.5.5.613), *The theory of search. III. The optimum distribution of searching effort*; [Scutari, Palomar & Barbarossa 2008](https://doi.org/10.1109/tit.2008.924723), *Asynchronous Iterative Water-Filling for Gaussian Frequency-Selective Interference Channels*


