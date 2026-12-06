# Rademacher Menshov

Area `PaperLib.Probability.RademacherMenshov` of DeepMind's PaperLib: 1 modules, 18 public theorems, 7 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `RademacherMenshov` | 18 | Rademacher–Menshov $L^2$ Maximal Inequalities for Orthogonal and Pairwise Independent Arrays |

### Rademacher–Menshov $L^2$ Maximal Inequalities for Orthogonal and Pairwise Independent Arrays

`PaperLib.Probability.RademacherMenshov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RademacherMenshov.lean) · 18 public theorems · 7 definitions · 1,104 lines

This module develops the one-dimensional and multidimensional Rademacher–Menshov $L^2$ maximal inequalities for partial sums of pairwise orthogonal and pairwise independent mean-zero random vectors taking values in a real inner product or Hilbert space:

1. **Rademacher–Menshov constants and integer boxes**: `ProbabilityTheory.rademacherMenshovConst` ($C_{\mathrm{RM}}(d) = (\log(3/2))^{-2d}$), positivity and dimension recurrence, and coordinatewise closed boxes `ProbabilityTheory.boxIcc` in $\mathbb{N}^d$ with membership, nonemptiness, and monotonicity APIs.
2. **Orthogonality and Pythagorean $L^2$ identities**: `ProbabilityTheory.IndepFun.integral_inner_eq_zero` and `ProbabilityTheory.IndepFun.integral_inner_eq_zero_right` (via `IndepFun.integral_bilin` and `innerSL ℝ`), yielding the Pythagorean identities `ProbabilityTheory.integral_norm_sum_sq_eq_of_orthogonal` and `ProbabilityTheory.integral_norm_sum_sq_eq_of_pairwise_indep`.
3. **One-dimensional and multidimensional $L^2$ maximal inequalities**: dyadic Cartesian box decompositions yielding `ProbabilityTheory.integral_sup_norm_sum_Icc_sq_le_rademacherMenshov`, `ProbabilityTheory.integral_sup_norm_boxIcc_sq_le_rademacherMenshov_of_orthogonal`, `ProbabilityTheory.integral_sup_norm_boxIcc_sq_le_rademacherMenshov`, and the extended-nonnegative (`ENNReal`) version `ProbabilityTheory.lintegral_sup_norm_boxIcc_sq_le_rademacherMenshov` without a priori $L^2$ integrability hypotheses.
4. **Product-space Rademacher witness**: `ProbabilityTheory.exists_rademacherMenshov_witness` constructing an explicit product probability space of `Bool`-valued Rademacher random variables verifying $C_{\mathrm{RM}}(d) > 0$ and strict positivity of both sides of the maximal bound in every dimension.

**Main declarations**

- `ProbabilityTheory.rademacherMenshovConst`, `ProbabilityTheory.rademacherMenshovConst_def`, `ProbabilityTheory.rademacherMenshovConst_zero`, `ProbabilityTheory.rademacherMenshovConst_pos`, `ProbabilityTheory.rademacherMenshovConst_succ`.
- `ProbabilityTheory.boxIcc`, `ProbabilityTheory.boxIcc_def`, `ProbabilityTheory.mem_boxIcc`, `ProbabilityTheory.boxIcc_nonempty`, `ProbabilityTheory.boxIcc_mono`.
- `ProbabilityTheory.IndepFun.integral_inner_eq_zero`, `ProbabilityTheory.IndepFun.integral_inner_eq_zero_right`, `ProbabilityTheory.integral_norm_sum_sq_eq_of_orthogonal`, `ProbabilityTheory.integral_norm_sum_sq_eq_of_pairwise_indep`.
- `ProbabilityTheory.integral_sup_norm_sum_Icc_sq_le_rademacherMenshov`, `ProbabilityTheory.integral_sup_norm_boxIcc_sq_le_rademacherMenshov_of_orthogonal`, `ProbabilityTheory.integral_sup_norm_boxIcc_sq_le_rademacherMenshov`, `ProbabilityTheory.lintegral_sup_norm_boxIcc_sq_le_rademacherMenshov`, and `ProbabilityTheory.lintegral_enorm_sup_norm_boxIcc_sq_le_rademacherMenshov`.
- `ProbabilityTheory.exists_rademacherMenshov_witness`.

**Literature-linked results**

- *theorem, close match* — Dimension-inductive Rademacher-Menshov maximal inequality over d-dimensional integer boxes for orthogonal Hilbert-space-valued random fields. (18 declarations; Móricz 1976; Menchoff 1923)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Móricz 1976](https://doi.org/10.1007/bf00532956), *Moment inequalities and the strong laws of large numbers*; [Menchoff 1923](https://doi.org/10.4064/fm-4-1-82-105), *Sur les séries de fonctions orthogonales*


