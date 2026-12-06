# Tightness

Area `PaperLib.Probability.Tightness` of DeepMind's PaperLib: 1 modules, 79 public theorems, 4 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Tightness` | 79 | Tight Families of Random Variables, Truncated Expectations, and Change-of-Measure Criteria |

### Tight Families of Random Variables, Truncated Expectations, and Change-of-Measure Criteria

`PaperLib.Probability.Tightness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Tightness.lean) · 79 public theorems · 4 definitions · 1,267 lines

Flags: 1 formalization caveat

This module develops general Layer 3 probability infrastructure for tightness of filter-indexed families of random variables, supremum-norm tightness on compact intervals `[0, t]`, truncated expectation characterizations of convergence in measure, and change-of-measure (Girsanov-type) $L^r$ tightness and convergence-in-probability criteria.

**Main declarations**

- `ProbabilityTheory.IsTightENormFamily`, `ProbabilityTheory.isTightENormFamily_iff_ennreal`, `ProbabilityTheory.isTightENormFamily_iff_tendsto_limsup`, `ProbabilityTheory.isTightENormFamily_of_lintegral_rpow_le`: extended-nonnegative tightness along an arbitrary filter `l`, limsup characterization, and Markov $L^r$ criterion.
- `ProbabilityTheory.IsTightFamily`, `ProbabilityTheory.isTightFamily_iff_tendsto_limsup`, `ProbabilityTheory.isTightFamily_principal_iff_isTightMeasureSet_image`, `ProbabilityTheory.isTightFamily_top_iff_isTightMeasureSet_range`, `ProbabilityTheory.IsTightFamily.of_tendstoInMeasure`, `ProbabilityTheory.IsTightFamily.tendstoInMeasure_smul_zero`, `ProbabilityTheory.isTightFamily_inv_smul_of_lintegral_rpow_le`: normed-space tightness along a filter, exact equivalence with Mathlib's `IsTightMeasureSet` on proper normed spaces, algebraic closure, dominance, and convergence-in-measure bridges.
- `ProbabilityTheory.supENormIcc`, `ProbabilityTheory.supENormIcc_smul`, `ProbabilityTheory.supENormIcc_eq_ofReal_sSup`, `ProbabilityTheory.IsTightSupNormIcc`, `ProbabilityTheory.isTightSupNormIcc_smul_iff`, `ProbabilityTheory.IsTightSupNormIcc.eval`, `ProbabilityTheory.IsTightSupNormIcc.eval_random_time`: junk-free `ℝ≥0∞`-valued pathwise supremum norm on `[0, t]` and supremum-norm tightness.
- `ProbabilityTheory.tendstoInMeasure_zero_iff_tendsto_lintegral_min_rpow_one`, `ProbabilityTheory.tendstoInMeasure_zero_iff_tendsto_integral_min_rpow_one`, `ProbabilityTheory.tendstoInMeasure_zero_iff_tendsto_integral_min_norm_one`, `ProbabilityTheory.tendstoInMeasure_zero_iff_tendsto_integral_norm_div_one_add`, `ProbabilityTheory.IsTightFamily.tendsto_integral_min_smul_one`: truncated expectation and Ky Fan rational metric characterizations of convergence in measure.
- `ProbabilityTheory.exists_pos_measure_le_of_ae_pos`, `ProbabilityTheory.exists_pos_eventually_measure_le_of_tendstoInMeasure_one`, `ProbabilityTheory.isTightENormFamily_of_tilted_lintegral_le`, `ProbabilityTheory.isTightENormFamily_of_withDensity_lintegral_le`, `ProbabilityTheory.tendstoInMeasure_zero_of_withDensity_lintegral_tendsto_zero`, `ProbabilityTheory.isTightFamily_of_bdd_integral_rpow_mul`, `ProbabilityTheory.isTightFamily_inv_smul_of_integral_rpow_mul_le`, `ProbabilityTheory.isTightFamily_of_tendstoInMeasure_one_integral_rpow_mul`, `ProbabilityTheory.tendstoInMeasure_zero_of_tendstoInMeasure_one_integral_rpow_mul`: change-of-measure $L^r$ tightness and convergence-in-probability criteria for both fixed a.s. positive densities and varying Radon–Nikodym densities.
- `ProbabilityTheory.isTightFamily_dirac_const`, `ProbabilityTheory.isTightSupNormIcc_dirac_const`, `ProbabilityTheory.not_isTightFamily_nat_cast`, `ProbabilityTheory.exists_tilted_integral_zero_not_isTightFamily`: non-vacuity witnesses and sharpness counterexample for the change-of-measure positivity hypothesis.

**Literature-linked results**

- *theorem, close match* — Filter-indexed tightness of extended-nonnegative and seminormed random families, Markov moment criteria, algebraic closure properties, and supremum-norm tightness on [0, t]. (79 declarations; Prokhorov 1956; Skorokhod 1956)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Prokhorov 1956](https://doi.org/10.1137/1101016), *Convergence of Random Processes and Limit Theorems in Probability Theory*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*


