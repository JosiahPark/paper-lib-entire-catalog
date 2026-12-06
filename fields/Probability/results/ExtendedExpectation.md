# Extended Expectation

Area `PaperLib.Probability.ExtendedExpectation` of DeepMind's PaperLib: 1 modules, 40 public theorems, 3 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 40 | Extended Expectations, Symmetrized Truncations, and Simons's Marginal Theorem |

### Extended Expectations, Symmetrized Truncations, and Simons's Marginal Theorem

`PaperLib.Probability.ExtendedExpectation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ExtendedExpectation/Basic.lean) · 40 public theorems · 3 definitions · 826 lines

Flags: 1 formalization caveat

This module develops extended-real (`EReal`-valued) expectations for real-valued random variables on arbitrary measure spaces together with Simons's (1977) two-variable marginal expectation theorem and its sharpness witness via the standard Cauchy law.

**Main declarations**

- `ProbabilityTheory.HasDefinedExtendedExpectation`, `ProbabilityTheory.hasDefinedExtendedExpectation_def`, `ProbabilityTheory.extendedExpectation`, `ProbabilityTheory.extendedExpectation_def`, `ProbabilityTheory.hasDefinedExtendedExpectation_iff_posPart_negPart`, `ProbabilityTheory.extendedExpectation_eq_posPart_sub_negPart`, `ProbabilityTheory.HasDefinedExtendedExpectation.of_integrable`, `ProbabilityTheory.extendedExpectation_of_integrable`, `ProbabilityTheory.hasDefinedExtendedExpectation_const`, `ProbabilityTheory.hasDefinedExtendedExpectation_zero`, `ProbabilityTheory.extendedExpectation_const`, `ProbabilityTheory.extendedExpectation_zero`, `ProbabilityTheory.hasDefinedExtendedExpectation_neg_iff`, `ProbabilityTheory.extendedExpectation_neg`, `ProbabilityTheory.hasDefinedExtendedExpectation_congr_ae`, `ProbabilityTheory.extendedExpectation_congr_ae`, `ProbabilityTheory.IdentDistrib.hasDefinedExtendedExpectation_iff`, `ProbabilityTheory.IdentDistrib.extendedExpectation_eq`, `ProbabilityTheory.hasDefinedExtendedExpectation_dirac`, `ProbabilityTheory.extendedExpectation_dirac`, `ProbabilityTheory.extendedExpectation_dirac_of_measurable`, `ProbabilityTheory.hasDefinedExtendedExpectation_of_nonneg_ae`, `ProbabilityTheory.extendedExpectation_eq_lintegral_of_nonneg_ae`, `ProbabilityTheory.extendedExpectation_nonneg_of_ae`, `ProbabilityTheory.extendedExpectation_mono_ae`.
- `ProbabilityTheory.symmetrizedTrunc`, `ProbabilityTheory.symmetrizedTrunc_def`, `ProbabilityTheory.symmetrizedTrunc_zero`, `ProbabilityTheory.symmetrizedTrunc_neg_of_nonneg`, `ProbabilityTheory.continuous_symmetrizedTrunc`, `ProbabilityTheory.measurable_symmetrizedTrunc`, `ProbabilityTheory.abs_symmetrizedTrunc_le`, `ProbabilityTheory.symmetrizedTrunc_eq_self`, `ProbabilityTheory.integrable_symmetrizedTrunc_comp`, `ProbabilityTheory.IdentDistrib.integral_symmetrizedTrunc_eq`, `ProbabilityTheory.posPart_symmetrizedTrunc_add_mono`, `ProbabilityTheory.negPart_symmetrizedTrunc_add_mono`, `ProbabilityTheory.posPart_symmetrizedTrunc_add_eq_of_max_abs_le`, `ProbabilityTheory.negPart_symmetrizedTrunc_add_eq_of_max_abs_le`, `ProbabilityTheory.tendsto_posPart_symmetrizedTrunc_add`, `ProbabilityTheory.tendsto_negPart_symmetrizedTrunc_add`.
- `ProbabilityTheory.extendedExpectation_add_eq_of_identDistrib`: Simons's two-variable marginal expectation theorem on finite measure spaces.
- `ProbabilityTheory.exists_identDistrib_extendedExpectation_add_defined_and_not_defined`: standard Cauchy sharpness witness showing that the definedness hypotheses cannot be dropped.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Strassen 1965](https://doi.org/10.1214/aoms/1177700153), *The Existence of Probability Measures with Given Marginals*; [Etemadi 1981](https://doi.org/10.1007/bf01013465), *An elementary proof of the strong law of large numbers*


