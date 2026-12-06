# Long Range Dependence

Area `PaperLib.Probability.LongRangeDependence` of DeepMind's PaperLib: 9 modules, 298 public theorems, 43 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DehlingTaqqu` | 61 | Dehling–Taqqu Control Function, Increment Bounds, and Uniform Empirical Reduction |
| `DyadicQuantile` | 44 | Dehling–Taqqu Dyadic Quantile Partitions and Multi-Level Chaining on $D([-\infty, \infty])$ |
| `HermiteChaos` | 20 | Multivariate Gaussian Hermite Tilted MGF and Four-Variable Diagram Formula |
| `HermiteRank` | 49 | Gaussian Hermite Rank, Mehler–Hermite Expansions, and Sublevel-Indicator Bessel Bounds |
| `KaramataToeplitz` | 28 | Long-Range Dependent Covariance Sequences and Karamata–Toeplitz Asymptotics |
| `LahiriBootstrap` | 9 | Lahiri's Moving-Block Bootstrap Sample-Mean CLT under Long-Range Dependence |
| `MBBEmpiricalReduction` | 24 | Moving Block Bootstrap Empirical Processes and Three-Term Reduction Bounds |
| `MonotoneChaining` | 13 | Finite-Sample Rademacher Symmetrization and Monotone Dyadic Chaining |
| `StationaryGaussian` | 50 | Stationary Centered Gaussian Sequences, Hermite Partial-Sum Scaling, and Rank-2 Non-Gaussianity |

### Dehling–Taqqu Control Function, Increment Bounds, and Uniform Empirical Reduction

`PaperLib.Probability.LongRangeDependence.DehlingTaqqu` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LongRangeDependence/DehlingTaqqu.lean) · 61 public theorems · 9 definitions · 1,431 lines

Flags: 2 formalization caveats

Canonical Layer 3 module in `ProbabilityTheory` on `CadlagEReal` ($D([-\infty, \infty])$) developing:

1. **Subordinated CDF, Hermite companion, and Dehling–Taqqu control function**: `subordinatedCDF`, `subordinatedCDFCadlag`, `hermiteCompanionFun`, `hermiteCompanion`, `dehlingTaqquControlFun`, and `dehlingTaqquControl`, with monotonicity, endpoint values, left-limit formulas, and right- and left-limit increment domination.
2. **Subordinated empirical process and empirical Hermite remainder**: `subordinatedEmpiricalProcess`, `empiricalHermiteRemainderShift`, and `empiricalHermiteRemainder`, together with `CadlagEReal` finite-sum and left-limit APIs.
3. **Dehling–Taqqu increment bounds, uniform weak reduction, and rank-1 FCLT**: `integral_weighted_sum_sq_le_toeplitz`, `exists_integral_empiricalHermiteRemainderShift_sub_sq_le`, `exists_integral_empiricalHermiteRemainder_sub_sq_le`, `exists_integral_dyadicCellLeftIncrement_empiricalHermiteRemainderShift_sq_le`, `tendstoInMeasure_norm_empiricalHermiteRemainder_zero`, and `tendsto_subordinatedEmpiricalProcess_rank_one`.

**Public declarations** (extracted from source; the module docstring lists none)

`subordinatedCDF`, `subordinatedCDF_def`, `subordinatedCDF_apply`, `subordinatedCDF_bot`, `subordinatedCDF_top`, `subordinatedCDF_coe`, `subordinatedCDF_mono`, `subordinatedCDF_nonneg`, `subordinatedCDF_le_one`, `isCadlagEReal_subordinatedCDF`, `subordinatedCDFCadlag`, `subordinatedCDFCadlag_def`, `subordinatedCDFCadlag_apply`, `subordinatedCDFCadlag_mono`, `subordinatedCDFCadlag_leftLim`, `hermiteCompanionFun`, `hermiteCompanionFun_def`, `hermiteCompanionFun_apply`, `hermiteCompanionFun_bot`, `hermiteCompanionFun_top`, `hermiteCompanionFun_coe`, `hermiteCompanionFun_eq_zero_of_lt_rank`, `isCadlagEReal_hermiteCompanionFun`, `hermiteCompanion`, `hermiteCompanion_def`, `hermiteCompanion_apply`, `hermiteCompanion_leftLim`, `dehlingTaqquControlFun`, `dehlingTaqquControlFun_def`, `dehlingTaqquControlFun_apply`, `isCadlagEReal_dehlingTaqquControlFun`, `dehlingTaqquControl`, `dehlingTaqquControl_def`, `dehlingTaqquControl_apply`, `dehlingTaqquControl_mono`, `dehlingTaqquControl_bot`, `one_le_dehlingTaqquControl_top`, `dehlingTaqquControl_top_pos`, `subordinatedCDF_sub_le_dehlingTaqquControl_sub`, `abs_hermiteCompanion_sub_div_factorial_le_dehlingTaqquControl_sub` …

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LongRangeDependence.DehlingTaqqu (Dehling-Taqqu Control Function, Increment Bounds, and Uniform Empirical Reduction). (15 declarations; Dehling & Taqqu 1989; Giné & Zinn 1984)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LongRangeDependence.DehlingTaqqu (Dehling-Taqqu Control Function, Increment Bounds, and Uniform Empirical Reduction). (15 declarations; Dehling & Taqqu 1989; Giné & Zinn 1984)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LongRangeDependence.DehlingTaqqu (Dehling-Taqqu Control Function, Increment Bounds, and Uniform Empirical Reduction). (15 declarations; Dehling & Taqqu 1989; Giné & Zinn 1984)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LongRangeDependence.DehlingTaqqu (Dehling-Taqqu Control Function, Increment Bounds, and Uniform Empirical Reduction). (15 declarations; Dehling & Taqqu 1989; Giné & Zinn 1984)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LongRangeDependence.DehlingTaqqu (Dehling-Taqqu Control Function, Increment Bounds, and Uniform Empirical Reduction). (1 declaration; Dehling & Taqqu 1989; Giné & Zinn 1984)

**Sources**: [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Pipiras & Taqqu 2017](https://doi.org/10.1017/cbo9781139600347), *Long-Range Dependence and Self-Similarity*; [Dehling & Taqqu 1989](https://doi.org/10.1214/aos/1176347394), *The Empirical Process of some Long-Range Dependent Sequences with an Application to U-Statistics*; [Giné & Zinn 1984](https://doi.org/10.1214/aop/1176993138), *Some Limit Theorems for Empirical Processes*


### Dehling–Taqqu Dyadic Quantile Partitions and Multi-Level Chaining on $D([-\infty, \infty])$

`PaperLib.Probability.LongRangeDependence.DyadicQuantile` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LongRangeDependence/DyadicQuantile.lean) · 44 public theorems · 4 definitions · 807 lines

Flags: 1 formalization caveat

This module develops the Dehling–Taqqu dyadic quantile partition and multi-level chaining framework on the compactified extended-real càdlàg space `ProbabilityTheory.CadlagEReal` ($D([-\infty, \infty])$). Given any monotone control function $\Lambda \in D([-\infty, \infty])$ with $\Lambda(-\infty) = 0$ and $\Lambda(\infty) \ge 0$, the level-$k$ dyadic quantile grid $-\infty = x_{k, 0} \le x_{k, 1} \le \dots \le x_{k, 2^k} = \infty$ refines cleanly across levels, bounds every half-open cell mass $\Lambda(x_{k, i+1}-) - \Lambda(x_{k, i})$ by $\Lambda(\infty) / 2^k$, and yields a telescoping multi-level chaining decomposition and uniform norm bound for arbitrary elements of `ProbabilityTheory.CadlagEReal`.

**Main declarations**

- `ProbabilityTheory.dyadicQuantileEReal`, `ProbabilityTheory.dyadicQuantileEReal_def`, `ProbabilityTheory.dyadicQuantileEReal_zero`, `ProbabilityTheory.dyadicQuantileEReal_two_pow`, `ProbabilityTheory.dyadicQuantileEReal_of_ge`, `ProbabilityTheory.monotone_dyadicQuantileEReal`, `ProbabilityTheory.dyadicQuantileEReal_refine`: dyadic quantile partition points $x_{k, i} \in [-\infty, \infty]$ associated with a control function $\Lambda \in D([-\infty, \infty])$.
- `ProbabilityTheory.le_apply_dyadicQuantileEReal`, `ProbabilityTheory.leftLim_dyadicQuantileEReal_le`, `ProbabilityTheory.leftLim_sub_apply_dyadicQuantileEReal_le`, `ProbabilityTheory.apply_sub_apply_dyadicQuantileEReal_le`: right-continuity lower bound, left-limit upper bound, and $\Lambda(\infty) / 2^k$ cell-mass bounds for monotone controls $\Lambda$.
- `ProbabilityTheory.dyadicChainingIndex`, `ProbabilityTheory.dyadicChainingIndex_def`, `ProbabilityTheory.dyadicChainingIndex_lt`, `ProbabilityTheory.dyadicQuantileEReal_dyadicChainingIndex_le`, `ProbabilityTheory.lt_dyadicQuantileEReal_dyadicChainingIndex_succ`, `ProbabilityTheory.dyadicChainingIndex_succ_eq_or`, `ProbabilityTheory.dyadicQuantileEReal_chaining_mono`, `ProbabilityTheory.abs_dyadicChaining_step_le_sup`: chaining index $i_k(x) < 2^k$, binary refinement $i_{k+1}(x) \in \{2 i_k(x), 2 i_k(x) + 1\}$, and single-step chaining increment bound.
- `ProbabilityTheory.dyadicCellLeftIncrement`, `ProbabilityTheory.dyadicCellLeftIncrement_def`, `ProbabilityTheory.dyadicCellLeftIncrement_add`, `ProbabilityTheory.dyadicCellLeftIncrement_sub`, `ProbabilityTheory.dyadicCellLeftIncrement_smul`, `ProbabilityTheory.dyadicCellLeftIncrement_nonneg_of_monotone`, `ProbabilityTheory.sub_le_dyadicCellLeftIncrement_of_monotone`, `ProbabilityTheory.dyadicCellLeftIncrement_le_apply_sub`, `ProbabilityTheory.sum_dyadicCellLeftIncrement_le`, `ProbabilityTheory.dyadicCellLeftIncrement_control_le`: left-limit cell increments $f(x_{k, i+1}-) - f(x_{k, i})$ on non-empty half-open cells $[x_{k, i}, x_{k, i+1})$, linearity, monotonicity bounds, telescoping sum bound, and $\Lambda(\infty) / 2^k$ control-mass bound.
- `ProbabilityTheory.apply_eq_sum_dyadicChainingIndex_add_sub`, `ProbabilityTheory.norm_le_of_dyadicChaining`: multi-level telescoping chaining identity and uniform norm bound on `CadlagEReal`.
- `ProbabilityTheory.unitRampCadlagEReal`, `ProbabilityTheory.dyadicQuantileEReal_unitRamp_eq`, `ProbabilityTheory.dyadicCellLeftIncrement_unitRamp_eq`, `ProbabilityTheory.not_apply_sub_apply_dyadicQuantileEReal_le_without_monotone`: nontrivial witnesses on the continuous unit-ramp CDF and a counterexample showing failure of the cell-mass bound without monotonicity.

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LongRangeDependence.DyadicQuantile (Dehling-Taqqu Dyadic Quantile Partitions and Multi-Level Chaining on D). (15 declarations; Dehling & Taqqu 1989; Giné & Zinn 1984)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LongRangeDependence.DyadicQuantile (Dehling-Taqqu Dyadic Quantile Partitions and Multi-Level Chaining on D). (15 declarations; Dehling & Taqqu 1989; Giné & Zinn 1984)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LongRangeDependence.DyadicQuantile (Dehling-Taqqu Dyadic Quantile Partitions and Multi-Level Chaining on D). (14 declarations; Dehling & Taqqu 1989; Giné & Zinn 1984)

**Sources**: [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Pipiras & Taqqu 2017](https://doi.org/10.1017/cbo9781139600347), *Long-Range Dependence and Self-Similarity*; [Dehling & Taqqu 1989](https://doi.org/10.1214/aos/1176347394), *The Empirical Process of some Long-Range Dependent Sequences with an Application to U-Statistics*; [Giné & Zinn 1984](https://doi.org/10.1214/aop/1176993138), *Some Limit Theorems for Empirical Processes*


### Multivariate Gaussian Hermite Tilted MGF and Four-Variable Diagram Formula

`PaperLib.Probability.LongRangeDependence.HermiteChaos` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LongRangeDependence/HermiteChaos.lean) · 20 public theorems · 7 definitions · 1,115 lines

Multivariate Gaussian Hermite chaos identities built on `ProbabilityTheory.HasGaussianLaw`, `ProbabilityTheory.gaussianReal`, `Polynomial.hermite`, and `TauCeti`'s Hermite generating function and Gaussian polynomial integrability (`Polynomial.hasSum_hermite_generating_function`, `TauCeti.memLp_two_eval_gaussianReal`).

**Main declarations**

- `ProbabilityTheory.integral_exp_tilt_prod_of_isGaussian`: multivariate tilted Gaussian MGF `∫ ω, ∏ i, exp (t i * X i ω - (t i) ^ 2 / 2) ∂P = exp (∑_{i < j} t i * t j * R i j)`.
- `ProbabilityTheory.integral_hermite_mul_two`: bivariate Hermite covariance formula `∫ ω, H_m(X 0) * H_n(X 1) ∂P = δ_{m n} * m! * (R 0 1) ^ m`.
- `ProbabilityTheory.integral_hermite_two_mul_three`: exact rank-2 triple product `∫ ω, H_2(X 0) * H_2(X 1) * H_2(X 2) ∂P = 8 * R 0 1 * R 1 2 * R 2 0`.
- `ProbabilityTheory.hermiteDiagramTriples`, `ProbabilityTheory.hermiteDiagramWeight`, `ProbabilityTheory.hermiteFourMomentConst` (with `_def`, `_apply`, membership, positivity): combinatorial triples, weights, and fourth-moment constants for four-variable Hermite diagrams.
- `ProbabilityTheory.integral_hermite_mul_four_eq_sum`: exact four-variable Hermite diagram formula.
- `ProbabilityTheory.cov_hermite_mul_eq_sum_connected`, `ProbabilityTheory.abs_cov_hermite_mul_le`: connected-diagram covariance identity and absolute bound.
- `ProbabilityTheory.integral_sum_hermite_pow_four_le`: fourth-moment partial-sum bound for degree-`m` Hermite partial sums of a Gaussian sequence.
- `ProbabilityTheory.integral_hermite_two_cube_gaussianReal`, `ProbabilityTheory.integral_hermite_two_pow_four_gaussianReal`: standard Gaussian witnesses (`8` and `60`).

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LongRangeDependence.HermiteChaos (Multivariate Gaussian Hermite Tilted MGF and Four-Variable Diagram Formula). (15 declarations; Taqqu 1975; Breuer & Major 1983)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LongRangeDependence.HermiteChaos (Multivariate Gaussian Hermite Tilted MGF and Four-Variable Diagram Formula). (5 declarations; Taqqu 1975; Breuer & Major 1983)

**Sources**: [Pipiras & Taqqu 2017](https://doi.org/10.1017/cbo9781139600347), *Long-Range Dependence and Self-Similarity*; [Samorodnitsky & Taqqu 2017](https://doi.org/10.1201/9780203738818), *Stable Non-Gaussian Random Processes*; [Taqqu 1975](https://doi.org/10.1007/bf00532868), *Weak convergence to fractional Brownian motion and to the Rosenblatt process*; [Breuer & Major 1983](https://doi.org/10.1016/0047-259x(83)90019-2), *Central limit theorems for non-linear functionals of Gaussian fields*


### Gaussian Hermite Rank, Mehler–Hermite Expansions, and Sublevel-Indicator Bessel Bounds

`PaperLib.Probability.LongRangeDependence.HermiteRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LongRangeDependence/HermiteRank.lean) · 49 public theorems · 3 definitions · 927 lines

Hermite-rank and bivariate Mehler–Hermite covariance API for square-integrable transforms and sublevel indicators of standard Gaussian variables on top of `TauCeti.gaussianHermiteHilbertBasis`, `TauCeti.hasSum_gaussianHermite_expansion`, `TauCeti.tsum_norm_sq_integral_hermite_mul_gaussianReal`, and `ProbabilityTheory.HasLaw.integral_hermite_mul_hermite_of_correlated`.

**Main declarations**

- **Hermite coefficients**: `ProbabilityTheory.hermiteCoeff`, `hermiteCoeff_def`, `hermiteCoeff_apply`, `hermiteCoeff_zero`, `hermiteCoeff_hermite`, `hermiteCoeff_const`, `hermiteCoeff_congr_ae`, `hermiteCoeff_add`, `hermiteCoeff_sub`, `hermiteCoeff_const_mul`, `hermiteCoeff_neg`, `hermiteCoeff_indicator_zero`, `hermiteCoeff_sublevel_sub`, `gaussianReal_real_sublevel_sub`.
- **Function & indicator Hermite rank**: `ProbabilityTheory.HasFunctionHermiteRank` (`_def`, `_iff`, projections, `.unique`, `hasFunctionHermiteRank_hermite`, `hasFunctionHermiteRank_id`, `hasFunctionHermiteRank_sq`, `not_hasFunctionHermiteRank_const`) and `ProbabilityTheory.HasIndicatorHermiteRank` (`_def`, `_iff`, projections, `.unique`, `hasIndicatorHermiteRank_id`, `hasIndicatorHermiteRank_sq`, `not_hasIndicatorHermiteRank_const`).
- **Parseval & Bessel inequalities**: `summable_hermiteCoeff_sq_div_factorial`, `tsum_hermiteCoeff_sq_div_factorial_eq_integral_sq`, `tsum_hermiteCoeff_tail_sq_div_factorial_le`, `summable_hermiteCoeff_mul_pow`, `tsum_hermiteCoeff_sublevel_sub_sq_div_factorial_le`, `tsum_hermiteCoeff_sublevel_sub_tail_sq_div_factorial_le`.
- **Bivariate Mehler–Hermite covariance & remainder bounds**: `abs_integral_mul_le_one_of_bivariateGaussian`, `hasLaw_pair_of_bivariateGaussian`, `integral_hermite_mul_hermite_of_bivariateGaussian`, `integral_mul_eq_tsum_hermiteCoeff_of_bivariateGaussian`, `integral_centered_mul_eq_tsum_hermiteCoeff_of_bivariateGaussian`, `abs_integral_mul_le_pow_mul_tail_of_bivariateGaussian`, `abs_integral_sub_hermite_remainder_mul_le`, `abs_integral_sub_hermite_sublevel_remainder_mul_le`.

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LongRangeDependence.HermiteRank (Gaussian Hermite Rank, Mehler-Hermite Expansions, and Sublevel-Indicator Bessel Bounds). (15 declarations; Taqqu 1975; Breuer & Major 1983)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LongRangeDependence.HermiteRank (Gaussian Hermite Rank, Mehler-Hermite Expansions, and Sublevel-Indicator Bessel Bounds). (15 declarations; Taqqu 1975; Breuer & Major 1983)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LongRangeDependence.HermiteRank (Gaussian Hermite Rank, Mehler-Hermite Expansions, and Sublevel-Indicator Bessel Bounds). (15 declarations; Taqqu 1975; Breuer & Major 1983)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LongRangeDependence.HermiteRank (Gaussian Hermite Rank, Mehler-Hermite Expansions, and Sublevel-Indicator Bessel Bounds). (4 declarations; Taqqu 1975; Breuer & Major 1983)

**Sources**: [Pipiras & Taqqu 2017](https://doi.org/10.1017/cbo9781139600347), *Long-Range Dependence and Self-Similarity*; [Samorodnitsky & Taqqu 2017](https://doi.org/10.1201/9780203738818), *Stable Non-Gaussian Random Processes*; [Taqqu 1975](https://doi.org/10.1007/bf00532868), *Weak convergence to fractional Brownian motion and to the Rosenblatt process*; [Breuer & Major 1983](https://doi.org/10.1016/0047-259x(83)90019-2), *Central limit theorems for non-linear functionals of Gaussian fields*


### Long-Range Dependent Covariance Sequences and Karamata–Toeplitz Asymptotics

`PaperLib.Probability.LongRangeDependence.KaramataToeplitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LongRangeDependence/KaramataToeplitz.lean) · 28 public theorems · 4 definitions · 1,419 lines

Discrete Karamata power-sum and Toeplitz double-sum asymptotics for long-range dependent (LRD) covariance sequences built on `PaperLib.Analysis.Asymptotics.RegularVariation`, `PaperLib.Analysis.Asymptotics.Karamata`, and `PaperLib.Probability.StochasticProcess.FractionalBrownian`.

**Main declarations**

- `ProbabilityTheory.IsLRDCovarianceSeq`, `isLRDCovarianceSeq_def`, `isLRDCovarianceSeq_iff`, `IsLRDCovarianceSeq.D_pos`, `IsLRDCovarianceSeq.D_lt_one`, `IsLRDCovarianceSeq.isSlowlyVarying`, `IsLRDCovarianceSeq.measurable_L`, `IsLRDCovarianceSeq.tendsto_div`, `IsLRDCovarianceSeq.isSlowlyVarying_pow`, `IsLRDCovarianceSeq.eventually_pos_r`.
- `ProbabilityTheory.fbmIncrementCorr`, `fbmIncrementCorr_def`, `fbmIncrementCorr_apply`, `fbmIncrementCorr_zero`, `fbmIncrementCorr_eq_fbmCov_diff`, `isCovarianceKernel_fbmIncrementCorr`, `fbmIncrementCorr_pos`, `isLRDCovarianceSeq_fbmIncrementCorr`, `not_isLRDCovarianceSeq_zero`, `exists_nontrivial_isLRDCovarianceSeq`, `exists_not_isLRDCovarianceSeq`.
- `ProbabilityTheory.tendsto_sum_rpow_mul_slowlyVarying_div`, `ProbabilityTheory.tendsto_sum_toeplitz_rpow_mul_slowlyVarying_div`.
- `ProbabilityTheory.IsLRDCovarianceSeq.tendsto_sum_toeplitz_pow_div`, `ProbabilityTheory.IsLRDCovarianceSeq.tendsto_sum_toeplitz_abs_pow_div`, `ProbabilityTheory.IsLRDCovarianceSeq.exists_rpow_sandwich_of_tendsto`, `ProbabilityTheory.IsLRDCovarianceSeq.exists_sum_toeplitz_abs_pow_succ_div_le`, `ProbabilityTheory.eventually_one_le_and_two_mul_le_of_isBigO_rpow`, `ProbabilityTheory.IsLRDCovarianceSeq.exists_block_variance_ratio_le_rpow`, `ProbabilityTheory.IsLRDCovarianceSeq.tendsto_avg_crossBlock_diagram_zero`.

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LongRangeDependence.KaramataToeplitz (Long-Range Dependent Covariance Sequences and Karamata-Toeplitz Asymptotics). (15 declarations; Taqqu 1975; Breuer & Major 1983)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LongRangeDependence.KaramataToeplitz (Long-Range Dependent Covariance Sequences and Karamata-Toeplitz Asymptotics). (13 declarations; Taqqu 1975; Breuer & Major 1983)

**Sources**: [Pipiras & Taqqu 2017](https://doi.org/10.1017/cbo9781139600347), *Long-Range Dependence and Self-Similarity*; [Samorodnitsky & Taqqu 2017](https://doi.org/10.1201/9780203738818), *Stable Non-Gaussian Random Processes*; [Taqqu 1975](https://doi.org/10.1007/bf00532868), *Weak convergence to fractional Brownian motion and to the Rosenblatt process*; [Breuer & Major 1983](https://doi.org/10.1016/0047-259x(83)90019-2), *Central limit theorems for non-linear functionals of Gaussian fields*


### Lahiri's Moving-Block Bootstrap Sample-Mean CLT under Long-Range Dependence

`PaperLib.Probability.LongRangeDependence.LahiriBootstrap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LongRangeDependence/LahiriBootstrap.lean) · 9 public theorems · 0 definitions · 1,181 lines

This module formalizes Lahiri's (1993) moving-block bootstrap (MBB) sample-mean central limit theorem for subordinated long-range dependent (LRD) stationary Gaussian sequences:

- **MBB block-mean bounds** for degree-$m$ probabilists' Hermite polynomials $H_m(X_j)$, including the rescaled $L^2$ polynomial decay and convergence in measure to $0$.
- **Conditional variance consistency and fourth-moment Lyapunov bounds** for centered MBB Hermite block sums, combining four-variable Hermite connected-diagram bounds (`HermiteChaos`) with cross-block Karamata–Toeplitz decay (`KaramataToeplitz`).
- **Lahiri's (1993) MBB sample-mean CLT** in conditional weak convergence in probability (`ProbabilityTheory.TendstoInProbDist`) for both $H_m(X_j)$ (via subsequence extraction and the triangular-array Lyapunov/Lindeberg–Feller CLT) and general $L^2(\gamma)$ transforms $G(X_j)$ of function Hermite rank $m$ (via Hermite decomposition and non-separable Slutsky perturbation).

**Main declarations**

- `ProbabilityTheory.exists_integral_mbbMean_hermite_sq_le`, `ProbabilityTheory.exists_integral_rescaled_mbbMean_hermite_sq_le`, `ProbabilityTheory.tendstoInMeasure_rescaled_mbbMean_hermite`: MBB block-mean $L^2$ and in-probability bounds for degree-$m$ Hermite polynomials.
- `ProbabilityTheory.integral_mbbCenteredSum_hermite_sq_le`, `ProbabilityTheory.exists_integral_mbbCenteredSum_hermite_sq_le`, `ProbabilityTheory.tendstoInMeasure_mbbBlockVar_hermite_div_one`, `ProbabilityTheory.tendstoInMeasure_mbbBlockFourthMoment_hermite_div_zero`: conditional variance consistency and fourth-moment Lyapunov negligibility for MBB Hermite block sums.
- `ProbabilityTheory.tendstoInProbDist_mbbCenteredSum_hermite`, `ProbabilityTheory.tendstoInProbDist_mbbCenteredSum_of_functionHermiteRank`: Lahiri's (1993) MBB sample-mean conditional CLT for $H_m(X_j)$ and for any $G$ with `HasFunctionHermiteRank G m`.

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LongRangeDependence.LahiriBootstrap (Lahiri's Moving-Block Bootstrap Sample-Mean CLT under Long-Range Dependence). (9 declarations; Lahiri 1993; Dehling & Taqqu 1989)

**Sources**: [Lahiri 2003](https://doi.org/10.1007/978-1-4757-3803-2), *Resampling Methods for Dependent Data*; [Pipiras & Taqqu 2017](https://doi.org/10.1017/cbo9781139600347), *Long-Range Dependence and Self-Similarity*; [Lahiri 1993](https://doi.org/10.1016/0167-7152(93)90035-h), *On the moving block bootstrap under long range dependence*; [Dehling & Taqqu 1989](https://doi.org/10.1214/aos/1176347394), *The Empirical Process of some Long-Range Dependent Sequences with an Application to U-Statistics*


### Moving Block Bootstrap Empirical Processes and Three-Term Reduction Bounds

`PaperLib.Probability.LongRangeDependence.MBBEmpiricalReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LongRangeDependence/MBBEmpiricalReduction.lean) · 24 public theorems · 3 definitions · 1,049 lines

Flags: 3 formalization caveats

Canonical Layer 3 module in `ProbabilityTheory` on `CadlagEReal` ($D([-\infty, \infty])$) developing the moving block bootstrap (MBB) empirical process and Dehling–Taqqu reduction infrastructure for subordinated long-range dependent stationary Gaussian sequences:

1. **MBB empirical CDF, subordinated empirical process, and Hermite remainder**: `mbbCadlagEmpiricalCDF`, `mbbSubordinatedEmpiricalProcess`, and `mbbEmpiricalHermiteRemainder`, with endpoint values, monotonicity, edge-weight representations, and blockwise centered evaluation and left-limit formulas.
2. **MBB empirical CDF increment $L^2$ bounds**: `exists_integral_mbbCadlagEmpiricalCDF_sub_sq_le`, `exists_integral_dyadicCellLeftIncrement_mbbCadlagEmpiricalCDF_sq_le`, `exists_integral_rescaled_mbbCadlagEmpiricalCDF_sub_sq_le`, and `exists_integral_rescaled_dyadicCellLeftIncrement_mbbCadlagEmpiricalCDF_sq_le`.
3. **MBB conditional and integrated three-term variance decompositions**: `integral_mbbEmpiricalHermiteRemainder_sub_sq_le`, `integral_dyadicCellLeftIncrement_mbbEmpiricalHermiteRemainder_sq_le`, `exists_integral_mbbEmpiricalHermiteRemainder_sub_sq_le`, and `exists_integral_dyadicCellLeftIncrement_mbbEmpiricalHermiteRemainder_sq_le`.

**Public declarations** (extracted from source; the module docstring lists none)

`mbbCadlagEmpiricalCDF`, `mbbCadlagEmpiricalCDF_def`, `mbbCadlagEmpiricalCDF_apply`, `mbbCadlagEmpiricalCDF_bot`, `mbbCadlagEmpiricalCDF_top`, `mbbCadlagEmpiricalCDF_coe`, `mbbCadlagEmpiricalCDF_mono`, `mbbCadlagEmpiricalCDF_eq_edgeWeight_sum`, `mbbCadlagEmpiricalCDF_leftLim`, `mbbSubordinatedEmpiricalProcess`, `mbbSubordinatedEmpiricalProcess_def`, `mbbSubordinatedEmpiricalProcess_apply`, `mbbEmpiricalHermiteRemainder`, `mbbEmpiricalHermiteRemainder_def`, `mbbEmpiricalHermiteRemainder_apply`, `mbbEmpiricalHermiteRemainder_apply_eq_sum`, `mbbEmpiricalHermiteRemainder_leftLim_eq_sum`, `mbbEmpiricalHermiteRemainder_bot`, `mbbEmpiricalHermiteRemainder_top`, `exists_integral_mbbCadlagEmpiricalCDF_sub_sq_le`, `exists_integral_dyadicCellLeftIncrement_mbbCadlagEmpiricalCDF_sq_le`, `exists_integral_rescaled_mbbCadlagEmpiricalCDF_sub_sq_le`, `exists_integral_rescaled_dyadicCellLeftIncrement_mbbCadlagEmpiricalCDF_sq_le`, `integral_mbbEmpiricalHermiteRemainder_sub_sq_le`, `integral_dyadicCellLeftIncrement_mbbEmpiricalHermiteRemainder_sq_le`, `exists_integral_mbbEmpiricalHermiteRemainder_sub_sq_le`, `exists_integral_dyadicCellLeftIncrement_mbbEmpiricalHermiteRemainder_sq_le`

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LongRangeDependence.MBBEmpiricalReduction (Moving Block Bootstrap Empirical Processes and Three-Term Reduction Bounds). (15 declarations; Lahiri 1993; Dehling & Taqqu 1989)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LongRangeDependence.MBBEmpiricalReduction (Moving Block Bootstrap Empirical Processes and Three-Term Reduction Bounds). (9 declarations; Lahiri 1993; Dehling & Taqqu 1989)

**Sources**: [Lahiri 2003](https://doi.org/10.1007/978-1-4757-3803-2), *Resampling Methods for Dependent Data*; [Pipiras & Taqqu 2017](https://doi.org/10.1017/cbo9781139600347), *Long-Range Dependence and Self-Similarity*; [Lahiri 1993](https://doi.org/10.1016/0167-7152(93)90035-h), *On the moving block bootstrap under long range dependence*; [Dehling & Taqqu 1989](https://doi.org/10.1214/aos/1176347394), *The Empirical Process of some Long-Range Dependent Sequences with an Application to U-Statistics*


### Finite-Sample Rademacher Symmetrization and Monotone Dyadic Chaining

`PaperLib.Probability.LongRangeDependence.MonotoneChaining` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LongRangeDependence/MonotoneChaining.lean) · 13 public theorems · 8 definitions · 1,358 lines

This module proves finite-sample Rademacher moment bounds, a universal monotone dyadic chaining maximal inequality, Giné–Zinn symmetrization for i.i.d. uniform draws on `Fin p → Fin N` and `ProbabilityTheory.MBBDraw`, and $p$-independent $L^2$ and $L^1$ uniform cell-supremum bounds for monotone empirical block-count processes on intervals $[a, b) \subseteq [-\infty, \infty]$.

**Main declarations**

- `ProbabilityTheory.sum_rademacher_sq`, `ProbabilityTheory.sum_rademacher_pow_four_le`: exact second-moment identity and Khintchine fourth-moment bound for Rademacher linear forms on `Fin p → Bool`.
- `ProbabilityTheory.avg_rademacher_sup_monotone_sq_le`, `ProbabilityTheory.avg_rademacher_sup_monotone_le`: dimension-free $L^2$ and $L^1$ Rademacher maximal inequalities for finite monotone vector families, with explicit universal constants `305` and `18` (`Real.sqrt 305 < 18`).
- `ProbabilityTheory.sum_centered_sup_monotone_sq_le`: Giné–Zinn symmetrization and monotone chaining $L^2$ bound for centered i.i.d. uniform sums over `Fin p → Fin N`, with constant `1220` (`= 4 * 305`).
- `ProbabilityTheory.integral_mbbUnifProb_finset_sup_monotone_sq_le`, `ProbabilityTheory.integral_mbbUnifProb_finset_sup_monotone_le`: $p$-independent $L^2$ and $L^1$ bounds for `Finset`-suprema of centered monotone processes under `ProbabilityTheory.mbbUnifProb`.
- `ProbabilityTheory.integral_mbbUnifProb_sup_monotone_cell_sq_le`, `ProbabilityTheory.integral_mbbUnifProb_sup_monotone_cell_le`: $p$-independent $L^2$ and $L^1$ bounds for the `sSup` over all $x \in [a, b)$ of centered monotone processes taking finitely many values on $[a, b)$ under `ProbabilityTheory.mbbUnifProb`, with explicit universal constants `1220` and `35` (`Real.sqrt 1220 < 35`).
- `ProbabilityTheory.integral_mbbUnifProb_sSup_indicator_cell_sq_le`, `ProbabilityTheory.integral_mbbUnifProb_sSup_indicator_cell_le`: specialization to moving-block-bootstrap cell indicator counts $f_i(x) = \sum_{s < l} \mathbf{1}_{\{a < Y(i + s) \le x\}}$ on $[a, b)$, with $L^2$ and $L^1$ uniform cell-supremum bounds controlled by the block cell-total counts.
- `ProbabilityTheory.rademacher_moments_two_witness`, `ProbabilityTheory.avg_rademacher_sup_monotone_pos_witness`: nontrivial positive witnesses for $p = 2$.

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LongRangeDependence.MonotoneChaining (Finite-Sample Rademacher Symmetrization and Monotone Dyadic Chaining). (13 declarations; Dehling & Taqqu 1989; Giné & Zinn 1984)

**Sources**: [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Pipiras & Taqqu 2017](https://doi.org/10.1017/cbo9781139600347), *Long-Range Dependence and Self-Similarity*; [Dehling & Taqqu 1989](https://doi.org/10.1214/aos/1176347394), *The Empirical Process of some Long-Range Dependent Sequences with an Application to U-Statistics*; [Giné & Zinn 1984](https://doi.org/10.1214/aop/1176993138), *Some Limit Theorems for Empirical Processes*


### Stationary Centered Gaussian Sequences, Hermite Partial-Sum Scaling, and Rank-2 Non-Gaussianity

`PaperLib.Probability.LongRangeDependence.StationaryGaussian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LongRangeDependence/StationaryGaussian.lean) · 50 public theorems · 5 definitions · 639 lines

Flags: 1 formalization caveat

Canonical Layer 3 API for stationary centered unit-variance Gaussian sequences, long-range dependent (LRD) stationary Gaussian sequences, canonical fractional Gaussian noise realizations, degree-`m` Hermite partial-sum variance/scale asymptotics, and rank-2 non-Gaussianity (positive third moment / skewness).

**Main declarations**

- `ProbabilityTheory.IsStationaryCenteredGaussianSeq` (`_def`, `_iff`, `.isProbabilityMeasure`, `.hasGaussianLaw_fin`, `.hasGaussianLaw_eval`, `.hasLaw_eval`, `.hasGaussianLaw_pair`, `.hasGaussianLaw_triple`, `.hasGaussianLaw_quad`, `.integral_eq_zero`, `.integral_sq_eq_one`, `.integral_mul_eq`, `.r_zero`, `.abs_r_le_one`, `.shift`, `.memLp_two_comp`, `.integral_comp`, `.integral_hermite_eq_zero`, `.integral_hermite_mul_hermite`).
- `ProbabilityTheory.IsLRDStationaryGaussianSeq` (`_def`, `_iff`, `.stationary`, `.lrd`, `.shift`).
- `ProbabilityTheory.fbmIncrementLaw` (`_def`), `isStationaryCenteredGaussianSeq_eval_fbmIncrementLaw`, `isLRDStationaryGaussianSeq_eval_fbmIncrementLaw`, `exists_isLRDStationaryGaussianSeq`, `exists_not_isStationaryCenteredGaussianSeq`.
- `ProbabilityTheory.hermitePartialSumVar` (`_def`, `_apply`, `_zero`), `ProbabilityTheory.hermitePartialSumScale` (`_def`, `_apply`, `_nonneg`, `_sq`), `IsStationaryCenteredGaussianSeq.integral_sum_hermite_sq`, `.integral_sum_hermite_shift_sq`, `.hermitePartialSumVar_nonneg`, `.integral_sum_hermite_pow_four_le`, `.integral_sum_hermite_shift_pow_four_le`, `IsLRDCovarianceSeq.tendsto_hermitePartialSumVar_div`, `.eventually_hermitePartialSumVar_pos`, `.eventually_hermitePartialSumScale_pos`, `IsLRDStationaryGaussianSeq.tendsto_hermitePartialSumScale_sq_div`, `.exists_hermitePartialSumScale_rpow_sandwich`, `.exists_hermitePartialSumVar_block_ratio_le_rpow`.
- `IsStationaryCenteredGaussianSeq.integral_sum_hermite_two_cube_pos`, `IsStationaryCenteredGaussianSeq.not_hasGaussianLaw_sum_hermite_two`, `not_hasGaussianLaw_sum_hermite_two_fbmIncrementLaw`.

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LongRangeDependence.StationaryGaussian (Stationary Centered Gaussian Sequences, Hermite Partial-Sum Scaling, and Rank-2 Non-Gaussianity). (15 declarations; Taqqu 1975; Breuer & Major 1983)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LongRangeDependence.StationaryGaussian (Stationary Centered Gaussian Sequences, Hermite Partial-Sum Scaling, and Rank-2 Non-Gaussianity). (15 declarations; Taqqu 1975; Breuer & Major 1983)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LongRangeDependence.StationaryGaussian (Stationary Centered Gaussian Sequences, Hermite Partial-Sum Scaling, and Rank-2 Non-Gaussianity). (15 declarations; Taqqu 1975; Breuer & Major 1983)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LongRangeDependence.StationaryGaussian (Stationary Centered Gaussian Sequences, Hermite Partial-Sum Scaling, and Rank-2 Non-Gaussianity). (5 declarations; Taqqu 1975; Breuer & Major 1983)

**Sources**: [Pipiras & Taqqu 2017](https://doi.org/10.1017/cbo9781139600347), *Long-Range Dependence and Self-Similarity*; [Samorodnitsky & Taqqu 2017](https://doi.org/10.1201/9780203738818), *Stable Non-Gaussian Random Processes*; [Taqqu 1975](https://doi.org/10.1007/bf00532868), *Weak convergence to fractional Brownian motion and to the Rosenblatt process*; [Breuer & Major 1983](https://doi.org/10.1016/0047-259x(83)90019-2), *Central limit theorems for non-linear functionals of Gaussian fields*


