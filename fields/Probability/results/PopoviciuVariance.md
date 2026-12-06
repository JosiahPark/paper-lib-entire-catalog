# Popoviciu Variance

Area `PaperLib.Probability.PopoviciuVariance` of DeepMind's PaperLib: 1 modules, 22 public theorems, 2 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `PopoviciuVariance` | 22 | Popoviciu and Bhatia–Davis Variance Equality Characterizations |

### Popoviciu and Bhatia–Davis Variance Equality Characterizations

`PaperLib.Probability.PopoviciuVariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/PopoviciuVariance.lean) · 22 public theorems · 2 definitions · 653 lines

This module complements Mathlib's `ProbabilityTheory.variance_le_sub_mul_sub` (Bhatia–Davis) and `ProbabilityTheory.variance_le_sq_of_bounded` (Popoviciu) with exact algebraic defect identities, necessary and sufficient equality characterizations on general probability spaces, a `PMF` and `Finset`-weighted probability space bridge without extraneous `[DecidableEq]` assumptions, and sharpness and boundary witnesses.

**Main declarations**

- `ProbabilityTheory.sub_mul_sub_sub_variance_eq_integral`, `ProbabilityTheory.sq_sub_variance_eq_integral_add`: exact variance defect identities relating `(b - μ[X]) * (μ[X] - a) - Var[X; μ]` and `((b - a) / 2) ^ 2 - Var[X; μ]` to `∫ ω, (b - X ω) * (X ω - a) ∂μ` and `(μ[X] - (a + b) / 2) ^ 2`.
- `ProbabilityTheory.variance_eq_sub_mul_sub_iff`: Bhatia–Davis equality characterization, `Var[X; μ] = (b - μ[X]) * (μ[X] - a) ↔ ∀ᵐ ω ∂μ, X ω = a ∨ X ω = b`.
- `ProbabilityTheory.variance_eq_sq_of_bounded_iff_ae_and_integral`, `ProbabilityTheory.variance_eq_sq_of_bounded_iff`, `ProbabilityTheory.variance_eq_sq_of_bounded_iff_measureReal`: Popoviciu equality characterizations in almost-everywhere plus mean form (all `a ≤ b`) and exact half-mass endpoint forms (for `a < b`).
- `ProbabilityTheory.finsetWeightPMF`, `ProbabilityTheory.finsetWeightMeasure`, `ProbabilityTheory.integral_finsetWeightMeasure`, `ProbabilityTheory.variance_finsetWeightMeasure`, `ProbabilityTheory.finsetWeightMeasure_real_setOf`: `PMF` and discrete `Measure` bridge for nonnegative unit-sum weights on an arbitrary `Finset ι`, reusing `IsProbDist.toPMF`.
- `ProbabilityTheory.finset_variance_le_sub_mul_sub`, `ProbabilityTheory.finset_variance_eq_sub_mul_sub_iff`, `ProbabilityTheory.finset_variance_le_sq_of_bounded`, `ProbabilityTheory.finset_variance_eq_sq_of_bounded_iff`, `ProbabilityTheory.finset_mem_pair_of_variance_eq_sq`: `Finset`-weighted Bhatia–Davis and Popoviciu bounds, equality characterizations, and full-support endpoint membership.
- `ProbabilityTheory.exists_finTwo_popoviciu_eq_witness`, `ProbabilityTheory.exists_finTwo_bhatia_davis_eq_witness`, `ProbabilityTheory.const_variance_eq_sq_and_measure_ne_half`: two-point symmetric and asymmetric extremal witnesses on `Fin 2` and degenerate `a = b` boundary counterexample.

**Literature-linked results**

- *theorem, exact match* — Bhatia-Davis and Popoviciu variance upper bounds for bounded random variables together with iff characterization of equality by two-point boundary laws. (23 declarations; Bhatia & Davis 2000)

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Bhatia & Davis 2000](https://doi.org/10.1080/00029890.2000.12005203), *A Better Bound on the Variance*


