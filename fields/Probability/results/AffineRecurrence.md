# Affine Recurrence

Area `PaperLib.Probability.AffineRecurrence` of DeepMind's PaperLib: 4 modules, 115 public theorems, 18 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 54 | Polar Multivariate Regular Variation, Matrix Recurrence Products, and Top Lyapunov Exponents |
| `CausalConvergence` | 18 | Almost-Sure Causal Convergence of Stationary Ergodic Affine Recurrences |
| `GuivarchLePage` | 6 | The Guivarc'h–Le Page Power-Law Tail Megatheorem for Affine Stochastic Recurrences |
| `Semigroup` | 37 | Matrix Semigroups, Proximality, Dominant Eigenvalues, and Strong Irreducibility |

### Polar Multivariate Regular Variation, Matrix Recurrence Products, and Top Lyapunov Exponents

`PaperLib.Probability.AffineRecurrence.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AffineRecurrence/Basic.lean) · 54 public theorems · 11 definitions · 697 lines

Flags: 3 formalization caveats

Polar multivariate regular variation on Euclidean unit spheres, forward and backward matrix recurrence products, deterministic and stochastic causal affine recurrence series, lower-truncated logarithms and negative top Lyapunov exponents, and $n$-fold matrix product laws with their spectral moment radius.

**Main declarations**

- Polar multivariate regular variation: `ProbabilityTheory.evalOnUnitDirection`, `ProbabilityTheory.IsMultivariateRegularlyVarying`, `ProbabilityTheory.isMultivariateRegularlyVarying_iff`, `ProbabilityTheory.IsMultivariateRegularlyVarying.α_pos`, `ProbabilityTheory.IsMultivariateRegularlyVarying.isRegularlyVarying_norm`, `ProbabilityTheory.not_isMultivariateRegularlyVarying_zero`, `ProbabilityTheory.isMultivariateRegularlyVarying_pareto_single`.
- Matrix products and causal recurrence series (`namespace ProbabilityTheory.AffineRecurrence`): `matrixProd`, `sreProd`, `tupleMatrixProd`, `causalSeries`, `causalSolution`, `causalSeries_eq_mulVec_add`, `opNorm_smul_one`, `norm_mulVec_le_opNorm_mul_norm_toLp`.
- Lower-truncated logarithm and negative top Lyapunov condition: `truncLog`, `HasNegativeTopLyapunov`, `hasNegativeTopLyapunov_const_smul_one`, `not_hasNegativeTopLyapunov_const_smul_one`.
- Matrix product laws and spectral moment radius: `prodLaw`, `momentSpectralRadius`, `prodLaw_eq_map_matrixProd`, `momentSpectralRadius_eq_matrixProd`.

**Sources**: [Buraczewski, Damek & Mikosch 2016](https://doi.org/10.1007/978-3-319-29679-1), *Stochastic Models with Power-Law Tails*; [Resnick 1987](https://doi.org/10.1007/978-0-387-75953-1), *Extreme Values, Regular Variation and Point Processes*; [Kesten 1973](https://doi.org/10.1007/bf02392040), *Random difference equations and renewal theory for products of random matrices*; [Basrak, Davis & Mikosch 2002](https://doi.org/10.1214/aoap/1031863174), *A characterization of multivariate regular variation*; [Goldie 1991](https://doi.org/10.1214/aoap/1177005985), *Implicit Renewal Theory and Tails of Solutions of Random Equations*


### Almost-Sure Causal Convergence of Stationary Ergodic Affine Recurrences

`PaperLib.Probability.AffineRecurrence.CausalConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AffineRecurrence/CausalConvergence.lean) · 18 public theorems · 0 definitions · 1,009 lines

Lipschitz regularity of the lower-truncated logarithm, subexponential Birkhoff and orbital growth bounds for ergodic transformations, exponential contraction of backward matrix recurrence products under negative top Lyapunov exponents, and Brandt's almost-sure convergence, fixed-point, and stationarity theorems for causal affine stochastic recurrence equations driven by ergodic or i.i.d. sequences.

**Main declarations**

- Truncated logarithm regularity (`namespace ProbabilityTheory.AffineRecurrence`): `truncLog_eq_log_max`, `abs_truncLog_sub_truncLog_le`.
- Ergodic Birkhoff and orbital growth bounds: `ae_birkhoff_subexponential_bound`, `ae_tendsto_iterate_div_nat_zero`, `ae_iterate_subexponential_bound`.
- Stationary ergodic contraction and Brandt causal convergence: `ae_norm_sreProd_le_exp_of_ergodic_one`, `ae_norm_sreProd_le_exp_of_ergodic`, `ae_summable_causalSolution_of_ergodic_one`, `ae_summable_causalSolution_of_ergodic`, `ae_causalSolution_eq_mulVec_add_of_ergodic`, `aemeasurable_causalSolution`, `identDistrib_triple_causalSolution_of_measurePreserving`, `identDistrib_causalSolution_of_measurePreserving`.
- I.I.D. causal convergence specializations: `ae_norm_sreProd_le_exp_of_iid`, `ae_summable_causalSolution_of_iid`, `ae_causalSolution_eq_mulVec_add_of_iid`, `identDistrib_triple_causalSolution_of_iid`, `identDistrib_causalSolution_of_iid`.

**Sources**: [Buraczewski, Damek & Mikosch 2016](https://doi.org/10.1007/978-3-319-29679-1), *Stochastic Models with Power-Law Tails*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Bougerol & Picard 1992](https://doi.org/10.1214/aop/1176989526), *Strict Stationarity of Generalized Autoregressive Processes*; [Kesten 1973](https://doi.org/10.1007/bf02392040), *Random difference equations and renewal theory for products of random matrices*


### The Guivarc'h–Le Page Power-Law Tail Megatheorem for Affine Stochastic Recurrences

`PaperLib.Probability.AffineRecurrence.GuivarchLePage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AffineRecurrence/GuivarchLePage.lean) · 6 public theorems · 2 definitions · 779 lines

Flags: **1 megatheorem** (stated, not proved) · 4 results depend on megatheorems

Canonical missing-pillar `megatheorem` for Guivarc'h and Le Page (2016, Theorem 5.2) / Buraczewski, Damek, and Mikosch (2016, Theorem 4.4.18) characterizing multivariate regular variation and directional Pareto tails of the unique causal stationary solution to an i.i.d. multivariate affine stochastic recurrence equation $V_t = M_t V_{t-1} + Q_t$, together with its `@[megatheorem_corollary]` consequences and hypothesis-sharpness counterexamples (under standard Lean axioms) showing that both the affine fixed-point exclusion and the unit spectral moment root condition are indispensable.

**Megatheorems (literature results taken as axioms)**

- `guivarch_le_page_affine_sre` — Guivarc'h–Le Page Theorem for Multivariate Affine Stochastic Recurrence Equations [Guivarc'h & Le Page 2016; Kesten 1973]

**Main declarations**

- Canonical megatheorem (`namespace ProbabilityTheory.AffineRecurrence`): `guivarch_le_page_affine_sre`.
- `@[megatheorem_corollary]` consequences: `isMultivariateRegularlyVarying_causalSolution`, `guivarch_le_page_affine_sre_of_momentSpectralRadius`, `isRegularlyVarying_norm_causalSolution`, `exists_pos_directional_tail_causalSolution`.
- Hypothesis-sharpness counterexamples (under standard Lean axioms): `exists_homogeneous_trap_counterexample`, `exists_uniform_contraction_counterexample`.

**Sources**: [Buraczewski, Damek & Mikosch 2016](https://doi.org/10.1007/978-3-319-29679-1), *Stochastic Models with Power-Law Tails*; [Resnick 1987](https://doi.org/10.1007/978-0-387-75953-1), *Extreme Values, Regular Variation and Point Processes*; [Guivarc'h & Le Page 2016](https://doi.org/10.1214/15-aihp668), *Spectral gap properties for linear random walks and Pareto's asymptotics for affine stochastic recursions*; [Kesten 1973](https://doi.org/10.1007/bf02392040), *Random difference equations and renewal theory for products of random matrices*; [Goldie 1991](https://doi.org/10.1214/aoap/1177005985), *Implicit Renewal Theory and Tails of Solutions of Random Equations*


### Matrix Semigroups, Proximality, Dominant Eigenvalues, and Strong Irreducibility

`PaperLib.Probability.AffineRecurrence.Semigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AffineRecurrence/Semigroup.lean) · 37 public theorems · 5 definitions · 692 lines

Multiplicative subsemigroups generated by sets of real square matrices, proximal matrices and their unique simple dominant real eigenvalues, strong irreducibility (ruling out forward-invariant finite unions of nonzero proper subspaces), the combined irreducibility–proximality condition (Condition IP) on matrix laws, structural witnesses and invariance counterexamples, and elementary rational-incommensurability of $\log 2$ and $\log 3$ for non-arithmeticity.

**Main declarations**

- Generated matrix semigroups (`namespace ProbabilityTheory.AffineRecurrence`): `matrixSemigroup`, `mem_matrixSemigroup_iff`, `mem_matrixSemigroup_of_mem`, `mul_mem_matrixSemigroup`, `matrixProd_mem_matrixSemigroup`, `sreProd_mem_matrixSemigroup`, `mem_matrixSemigroup_iff_exists_fin_prod`.
- Proximal matrices and dominant eigenvalues: `IsProximalMatrix`, `isProximalMatrix_iff_real`, `dominantRealEigenvalue`, `dominantRealEigenvalue_spec`, `dominantRealEigenvalue_isRoot`, `dominantRealEigenvalue_unique`, `dominantRealEigenvalue_ne_zero_of_isUnit_det`, `dominantRealEigenvalue_ne_zero_of_nontrivial`, `isProximalMatrix_diagonal_single`, `dominantRealEigenvalue_diagonal_single`, `isProximalMatrix_of_unique`, `dominantRealEigenvalue_of_unique`, `not_isProximalMatrix_zero`, `not_isProximalMatrix_one`.
- Strong irreducibility and Condition IP: `IsStronglyIrreducible`, `isStronglyIrreducible_univ`, `isStronglyIrreducible_of_subsingleton`, `not_isStronglyIrreducible_singleton_one`, `exists_zero_subspace_invariant`, `exists_reducible_diagonal_with_zero_in_semigroup`, `SatisfiesConditionIP`.
- Non-arithmeticity witness: `exp_I_mul_log_two_or_three_ne_one`, `exp_I_mul_log_two_or_three_div_two_ne_one`.

**Sources**: [Buraczewski, Damek & Mikosch 2016](https://doi.org/10.1007/978-3-319-29679-1), *Stochastic Models with Power-Law Tails*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Guivarc'h & Le Page 2016](https://doi.org/10.1214/15-aihp668), *Spectral gap properties for linear random walks and Pareto's asymptotics for affine stochastic recursions*; [Kesten 1973](https://doi.org/10.1007/bf02392040), *Random difference equations and renewal theory for products of random matrices*


