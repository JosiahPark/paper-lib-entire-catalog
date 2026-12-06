# Norm Subgaussian Vector

Area `PaperLib.Probability.NormSubgaussianVector` of DeepMind's PaperLib: 3 modules, 78 public theorems, 10 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 24 | Norm-Sub-Gaussian Random Vectors: Definition, Basic Properties, Moments, and Tails |
| `MartingaleConcentration` | 35 | Martingale Concentration for Conditionally Norm-Sub-Gaussian Random Vectors |
| `SumConcentration` | 19 | Dimension-Free Sum Concentration for Norm-Sub-Gaussian Random Vectors |

### Norm-Sub-Gaussian Random Vectors: Definition, Basic Properties, Moments, and Tails

`PaperLib.Probability.NormSubgaussianVector.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/NormSubgaussianVector/Basic.lean) · 24 public theorems · 1 definitions · 433 lines

A random vector `X : Ω → E` taking values in a normed additive commutative group `E` is *norm-sub-Gaussian* with parameter `σ > 0` under a measure `P` if `exp (‖X ω‖ ^ 2 / σ ^ 2)` is `P`-integrable with integral at most `exp 1`.

**Main declarations**

- `ProbabilityTheory.HasNormSubgaussian`, `ProbabilityTheory.hasNormSubgaussian_def`, `ProbabilityTheory.hasNormSubgaussian_iff`, `ProbabilityTheory.HasNormSubgaussian.pos`, `ProbabilityTheory.HasNormSubgaussian.integrable_exp`, `ProbabilityTheory.HasNormSubgaussian.integral_exp_le`: definition, definitional unfolding, simplification characterization, and basic projections.
- `ProbabilityTheory.HasNormSubgaussian.isFiniteMeasure`, `ProbabilityTheory.HasNormSubgaussian.congr`, `ProbabilityTheory.HasNormSubgaussian.identDistrib`, `ProbabilityTheory.HasNormSubgaussian.mono`, `ProbabilityTheory.HasNormSubgaussian.neg`, `ProbabilityTheory.HasNormSubgaussian.const_smul`, `ProbabilityTheory.HasNormSubgaussian.zero`, `ProbabilityTheory.HasNormSubgaussian.of_norm_le`: structural closure and sufficient criteria.
- `ProbabilityTheory.HasNormSubgaussian.integrable_norm`, `ProbabilityTheory.HasNormSubgaussian.integrable_norm_sq`, `ProbabilityTheory.HasNormSubgaussian.integrable`, `ProbabilityTheory.HasNormSubgaussian.memLp_two`, `ProbabilityTheory.HasNormSubgaussian.integrable_norm_sq_mul_exp`, `ProbabilityTheory.HasNormSubgaussian.integral_norm_sq_mul_exp_le`: moment and exponential-moment integrability and the `9 * σ ^ 2` bound.
- `ProbabilityTheory.HasNormSubgaussian.measureReal_norm_sq_ge_le`, `ProbabilityTheory.HasNormSubgaussian.measureReal_norm_sq_gt_le`, `ProbabilityTheory.HasNormSubgaussian.measureReal_norm_sq_gt_delta_le`: exponential tail bounds for `‖X‖ ^ 2`.
- `ProbabilityTheory.hasNormSubgaussian_id_rademacherMeasure`, `ProbabilityTheory.not_hasNormSubgaussian_const_two_one`: positive and negative witnesses on the Rademacher measure.

**Literature-linked results**

- *theorem, close match* — Scaling and domination closure, L2 and quadratic-exponential moment bounds, and Gaussian Chernoff tail inequalities for norm-sub-Gaussian random vectors. (24 declarations; Boucheron, Lugosi & Massart 2013; Ledoux 2005; Pinelis 1994)

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Pinelis 1994](https://doi.org/10.1214/aop/1176988477), *Optimum Bounds for the Distributions of Martingales in Banach Spaces*


### Martingale Concentration for Conditionally Norm-Sub-Gaussian Random Vectors

`PaperLib.Probability.NormSubgaussianVector.MartingaleConcentration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/NormSubgaussianVector/MartingaleConcentration.lean) · 35 public theorems · 2 definitions · 1,456 lines

This module extends `ProbabilityTheory.HasNormSubgaussian` to discrete-time martingale difference sequences in arbitrary real Hilbert spaces using Pinelis's hyperbolic-cosine method:

1. Elementary exponential-kernel and Pinelis `cosh` bounds on real inner product spaces.
2. The conditional norm-sub-Gaussian predicate `ProbabilityTheory.HasCondNormSubgaussian`, its closure API, and sharp unconditional/conditional `L²` moment bounds.
3. Hilbert-space `L²` martingale orthogonality and Pinelis's exponential moment bound.
4. Dimension-free Chernoff and high-probability tail bounds (closed, strict, confidence-level, predictably weighted, and predictably masked forms).
5. A non-independent adapted Hilbert-space martingale witness on `EuclideanSpace ℝ (Fin 2)` and a sharpness counterexample showing necessity of zero conditional mean.

**Main declarations**

- `ProbabilityTheory.exp_mul_sub_sub_one_le_of_nonneg`, `ProbabilityTheory.cosh_mul_norm_add_le_exp_sub`.
- `ProbabilityTheory.HasCondNormSubgaussian`, `ProbabilityTheory.hasCondNormSubgaussian_def`, `ProbabilityTheory.hasCondNormSubgaussian_iff`, `ProbabilityTheory.HasCondNormSubgaussian.pos`, `ProbabilityTheory.HasCondNormSubgaussian.integrable_exp`, `ProbabilityTheory.HasCondNormSubgaussian.condExp_exp_le`, `ProbabilityTheory.HasCondNormSubgaussian.hasNormSubgaussian`, `ProbabilityTheory.hasCondNormSubgaussian_bot_iff`, `ProbabilityTheory.HasCondNormSubgaussian.congr`, `ProbabilityTheory.HasCondNormSubgaussian.mono`, `ProbabilityTheory.HasCondNormSubgaussian.neg`, `ProbabilityTheory.HasCondNormSubgaussian.const_smul`, `ProbabilityTheory.HasCondNormSubgaussian.zero`, `ProbabilityTheory.HasCondNormSubgaussian.of_norm_le`, `ProbabilityTheory.HasCondNormSubgaussian.indicator`, `ProbabilityTheory.HasCondNormSubgaussian.smul_of_abs_le`, `ProbabilityTheory.HasCondNormSubgaussian.of_indep`.
- `ProbabilityTheory.HasNormSubgaussian.integral_norm_sq_le_sq`, `ProbabilityTheory.HasCondNormSubgaussian.condExp_norm_sq_le_sq`, `ProbabilityTheory.integral_norm_sq_le_sq_of_hasCondNormSubgaussian`.
- `ProbabilityTheory.integral_norm_sum_sq_eq_sum`, `ProbabilityTheory.integral_norm_sum_sq_le_sum_sq`, `ProbabilityTheory.integrable_cosh_mul_norm_sum_range`, `ProbabilityTheory.integral_cosh_mul_norm_sum_le`.
- `ProbabilityTheory.measureReal_norm_sum_ge_le`, `ProbabilityTheory.measureReal_norm_sum_ge_sqrt_two_add_sqrt_two_mul_le`, `ProbabilityTheory.measureReal_norm_sum_ge_sqrt_two_add_two_mul_le`, `ProbabilityTheory.measureReal_norm_sum_gt_sqrt_two_add_sqrt_two_mul_le`, `ProbabilityTheory.measureReal_norm_sum_gt_sqrt_two_add_two_mul_le`, `ProbabilityTheory.measureReal_norm_sum_gt_delta_le`, `ProbabilityTheory.measureReal_norm_sum_smul_ge_sqrt_two_add_sqrt_two_mul_le`, `ProbabilityTheory.measureReal_norm_sum_indicator_ge_sqrt_two_add_two_mul_le`.
- `ProbabilityTheory.exists_nontrivial_condNormSubgaussian_martingale_witness`, `ProbabilityTheory.exists_nonzero_condMean_violates_martingale_concentration`.

**Literature-linked results**

- *theorem, close match* — Pinelis hyperbolic-cosine Hilbert-space inequality, exponential moment bounds, and dimension-free tail inequalities for conditionally norm-sub-Gaussian martingale differences. (35 declarations; Pinelis 1994; Pinelis 1992)

**Sources**: [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Pinelis 1994](https://doi.org/10.1214/aop/1176988477), *Optimum Bounds for the Distributions of Martingales in Banach Spaces*; [Pinelis 1992](https://doi.org/10.1007/978-1-4612-0367-4_9), *An Approach to Inequalities for the Distributions of Infinite-Dimensional Martingales*


### Dimension-Free Sum Concentration for Norm-Sub-Gaussian Random Vectors

`PaperLib.Probability.NormSubgaussianVector.SumConcentration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/NormSubgaussianVector/SumConcentration.lean) · 19 public theorems · 7 definitions · 1,166 lines

This module develops the smooth exponential potential method and dimension-free concentration inequalities for finite sums and empirical averages of mutually independent zero-mean norm-sub-Gaussian random vectors in real Hilbert spaces:

1. **Smooth exponential potential and Taylor bound**: defines `ProbabilityTheory.normSubgaussianExpPot lam x = Real.exp (Real.sqrt (1 + lam ^ 2 * ‖x‖ ^ 2))` and establishes its basic properties, its second-order Taylor inequality with integral remainder (`ProbabilityTheory.normSubgaussianExpPot_add_le`), and the single-step expectation bound `ProbabilityTheory.HasNormSubgaussian.integral_normSubgaussianExpPot_add_le` for `0 ≤ lam ≤ 1 / σ`.
2. **Independent-sum exponential moment bounds**: establishes the inductive potential bound `ProbabilityTheory.iIndepFun.integral_normSubgaussianExpPot_sum_le`, the small-tilt MGF bound `ProbabilityTheory.iIndepFun.integral_exp_mul_norm_sum_le_of_hasNormSubgaussian` (`0 ≤ lam ≤ 1 / σ`), and the unrestricted MGF bound `ProbabilityTheory.iIndepFun.integral_exp_mul_norm_sum_le_general` (`0 ≤ lam`).
3. **Hilbert and Euclidean concentration inequalities and Fubini pair bound**: establishes the dimension-free tail bound `ProbabilityTheory.iIndepFun.measureReal_norm_sum_ge_le_of_hasNormSubgaussian`, empirical-average high-probability bounds `ProbabilityTheory.iIndepFun.measureReal_norm_avg_gt_le_of_hasNormSubgaussian` and `ProbabilityTheory.iIndepFun.measureReal_norm_avg_le_of_hasNormSubgaussian`, the finite-dimensional Euclidean corollary `ProbabilityTheory.iIndepFun.measureReal_norm_avg_le_euclidean_of_hasNormSubgaussian`, and the reusable product-measure slice bounds `ProbabilityTheory.IndepFun.measure_pair_mem_le` and `ProbabilityTheory.IndepFun.measureReal_pair_mem_le`.
4. **Positive and sharpness witnesses**: provides a positive `EuclideanSpace ℝ (Fin 2)` witness on a product of Rademacher laws (`ProbabilityTheory.exists_nontrivial_normSubgaussian_sum_witness`), together with sharpness counterexamples showing necessity of zero mean (`ProbabilityTheory.exists_nonzero_mean_violates_norm_avg_concentration`) and mutual independence (`ProbabilityTheory.exists_dependent_copies_violates_norm_avg_concentration`).

**Main declarations**

- `ProbabilityTheory.normSubgaussianExpPot`, `ProbabilityTheory.normSubgaussianExpPot_def`, `ProbabilityTheory.normSubgaussianExpPot_zero`, `ProbabilityTheory.normSubgaussianExpPot_pos`, `ProbabilityTheory.exp_mul_norm_le_normSubgaussianExpPot`, `ProbabilityTheory.continuous_normSubgaussianExpPot`.
- `ProbabilityTheory.normSubgaussianExpPot_add_le`, `ProbabilityTheory.HasNormSubgaussian.integral_normSubgaussianExpPot_add_le`.
- `ProbabilityTheory.iIndepFun.integral_normSubgaussianExpPot_sum_le`, `ProbabilityTheory.iIndepFun.integral_exp_mul_norm_sum_le_of_hasNormSubgaussian`, `ProbabilityTheory.iIndepFun.integral_exp_mul_norm_sum_le_general`.
- `ProbabilityTheory.iIndepFun.measureReal_norm_sum_ge_le_of_hasNormSubgaussian`, `ProbabilityTheory.iIndepFun.measureReal_norm_avg_gt_le_of_hasNormSubgaussian`, `ProbabilityTheory.iIndepFun.measureReal_norm_avg_le_of_hasNormSubgaussian`, `ProbabilityTheory.iIndepFun.measureReal_norm_avg_le_euclidean_of_hasNormSubgaussian`.
- `ProbabilityTheory.IndepFun.measure_pair_mem_le`, `ProbabilityTheory.IndepFun.measureReal_pair_mem_le`.
- `ProbabilityTheory.exists_nontrivial_normSubgaussian_sum_witness`, `ProbabilityTheory.exists_nonzero_mean_violates_norm_avg_concentration`, `ProbabilityTheory.exists_dependent_copies_violates_norm_avg_concentration`.

**Literature-linked results**

- *theorem, close match* — Second-order Taylor potential bound, moment-generating function estimates, and dimension-free concentration inequalities for sums and averages of independent norm-sub-Gaussian Hilbert vectors. (19 declarations; Pinelis 1994; Yurinskii 1976; Ledoux 2005)

**Sources**: [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Pinelis 1994](https://doi.org/10.1214/aop/1176988477), *Optimum Bounds for the Distributions of Martingales in Banach Spaces*; [Yurinskii 1976](https://doi.org/10.1016/0047-259x(76)90001-4), *Exponential inequalities for sums of random vectors*; [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*


