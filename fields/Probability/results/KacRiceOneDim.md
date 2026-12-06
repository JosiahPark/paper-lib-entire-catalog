# Kac Rice One Dim

Area `PaperLib.Probability.KacRiceOneDim` of DeepMind's PaperLib: 10 modules, 186 public theorems, 45 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 37 | One-Dimensional Kac–Rice Foundations |
| `FirstMoment` | 29 | One-Dimensional Kac–Rice First-Moment Density and Expectation Formula |
| `LevelBulinskaya` | 35 | One-Dimensional Level-Crossing Stabilization and `C¹` Bulinskaya Lemma |
| `LevelFirstMoment` | 29 | One-Dimensional Arbitrary-Level Kac–Rice First-Moment Formula |
| `LevelSecondDensity` | 14 | One-Dimensional Arbitrary-Level Kac–Rice 2-Jet Densities and Difference-Quotient Limits |
| `LevelSecondMoment` | 13 | One-Dimensional Arbitrary-Level Kac–Rice Second-Moment and Variance Formulas |
| `LevelSeparatedMoment` | 2 | One-Dimensional Arbitrary-Level Separated-Interval Second-Moment Formulas |
| `Moments` | 5 | One-Dimensional Kac–Rice Factorial Second-Moment and Variance Formulas |
| `SecondMoment` | 15 | One-Dimensional Kac–Rice 2-Jet Density and Separated Second Moment |
| `SupremumBound` | 7 | One-Dimensional Kac–Rice Supremum Bound (Azaïs–Wschebor Proposition 4.1) |

### One-Dimensional Kac–Rice Foundations

`PaperLib.Probability.KacRiceOneDim.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/KacRiceOneDim/Basic.lean) · 37 public theorems · 3 definitions · 1,477 lines

Reusable Layer 3 foundations under standard Lean axioms for one-dimensional Kac–Rice formulas on compact intervals:

1. **Joint Gaussianity of `(Y, Y')`**: difference quotients of a centered sample-path differentiable Gaussian process converge in `L²(P)` to `deriv (Y · ω) s`, giving joint Gaussianity and exact covariance formulas in terms of partial derivatives `r₁₀`, `r₀₁`, `r₁₁` of `r`.
2. **Bulinskaya's Lemma in 1D & zero-set finiteness**: uniform nondegeneracy of `(Y t, deriv Y t)` and `C²` sample paths yield almost surely no double zeros on `[a, b]` and finite zero sets.
3. **Dyadic sign-change monotonicity**: `dyadicSignChanges a b p f` is monotone in `p` when dyadic grid points avoid zeros, bounded above by zero-set cardinality, and eventually equal to `Set.ncard {t ∈ [a, b] | f t = 0}` under no double zeros, with positive/negative witnesses.

**Main declarations**

- `ProbabilityTheory.IsGaussianProcess`: `aemeasurable_deriv`, `hasGaussianLaw_deriv`, `integral_deriv_eq_zero`, `hasGaussianLaw_eval_deriv_euclidean`, `hasGaussianLaw_eval_deriv`, `integral_deriv_mul_eq`, `integral_mul_deriv_eq`, `integral_deriv_mul_deriv_eq`, `hasGaussianLaw_pair_deriv`, `hasGaussianLaw_quad_deriv`
- `ProbabilityTheory`: `hasLaw_multivariateGaussian_of_hasGaussianLaw`, `ae_no_double_zero_Icc`, `ae_ne_zero_countable`, `exists_isGaussianProcess_no_double_zero_witness`
- `Real`: `finite_zeroSet_of_no_double_zero`, `dyadicGridPoint`, `dyadicSignChanges`, `dyadicSignChanges_mono`, `dyadicSignChanges_le_encard`, `dyadicSignChanges_le_ncard`, `eventually_dyadicSignChanges_eq_ncard`, `exists_dyadicSignChanges_eq_ncard_linear_witness`, `not_dyadicSignChanges_eq_ncard_sq_witness`, `not_dyadicSignChanges_le_ncard_infinite_zeros_witness`

**Sources**: [Azaïs & Wschebor 2009](https://doi.org/10.1002/9780470434642), *Level Sets and Extrema of Random Processes and Fields*; [Adler & Taylor 2007](https://doi.org/10.1007/978-0-387-48116-6), *Random Fields and Geometry*; [Leadbetter, Lindgren & Rootzén 1983](https://doi.org/10.1007/978-1-4612-5449-2), *Extremes and Related Properties of Random Sequences and Processes*; [Ylvisaker 1965](https://doi.org/10.1214/aoms/1177700077), *The Expected Number of Zeros of a Stationary Gaussian Process*; [Kratz 2006](https://doi.org/10.1214/154957806000000087), *Level crossings and other level functionals of stationary Gaussian processes*; [Bulinskaya 1961](https://doi.org/10.1137/1106059), *On the Mean Number of Crossings of a Level by a Stationary Gaussian Process*; [Kac 1943](https://doi.org/10.1090/s0002-9904-1943-07912-8), *On the average number of real roots of a random algebraic equation*; [Rice 1944](https://doi.org/10.1002/j.1538-7305.1944.tb00874.x), *Mathematical Analysis of Random Noise*


### One-Dimensional Kac–Rice First-Moment Density and Expectation Formula

`PaperLib.Probability.KacRiceOneDim.FirstMoment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/KacRiceOneDim/FirstMoment.lean) · 29 public theorems · 6 definitions · 1,370 lines

Flags: 2 formalization caveats

standard Lean axioms Layer 3 formalization of the canonical one-dimensional first-moment Kac–Rice jet density, Sheppard's orthant sign-change formula, and the first-moment 1D Kac–Rice theorem for centered Gaussian processes on compact intervals:

1. **1-jet covariance and first-moment Kac–Rice density**: partial derivatives `r10`, `r01`, `r11`, the `2 × 2` 1-jet covariance matrix `kacCovPair`, conditional variance `kacCondVar`, and the canonical 1D first-moment Kac–Rice density `kacRiceDensity1`, together with `kacRiceDensity1_eq`.
2. **Sheppard's formula and the first-moment Kac–Rice theorem**: exact orthant sign-change probability `P {ω | X ω * Z ω < 0} = arccos ρ / π` (`measure_mul_lt_zero_of_hasGaussianLaw`), the Tonelli expectation identity (`lintegral_ncard_zeroSet_Icc_eq`), `L¹` integrability (`integrable_ncard_zeroSet_Icc`), the Bochner expectation formula (`integral_ncard_zeroSet_Icc_eq`), and the stationary cosine witness (`exists_integral_ncard_zeroSet_cos_witness`).

**Main declarations**

- `ProbabilityTheory`: `r10`, `r01`, `r11`, `kacCovPair`, `kacCondVar`, `kacRiceDensity1`, `kacRiceDensity1_eq`, `measure_mul_lt_zero_of_hasGaussianLaw`, `hasDerivAt_and_continuousOn_r10_r01_r11`, `exists_uniform_diff_quotients_c2`, `continuousOn_kacRiceDensity1`, `ae_no_double_zero_and_ne_zero_countable_Icc`, `aemeasurable_dyadicSignChanges`, `aemeasurable_ncard_zeroSet_Icc`, `lintegral_ncard_zeroSet_Icc_eq`, `integrable_ncard_zeroSet_Icc`, `integral_ncard_zeroSet_Icc_eq`, `isGaussianProcess_inner_stdGaussian`, `exists_integral_ncard_zeroSet_cos_witness`

**Sources**: [Azaïs & Wschebor 2009](https://doi.org/10.1002/9780470434642), *Level Sets and Extrema of Random Processes and Fields*; [Adler & Taylor 2007](https://doi.org/10.1007/978-0-387-48116-6), *Random Fields and Geometry*; [Rice 1944](https://doi.org/10.1002/j.1538-7305.1944.tb00874.x), *Mathematical Analysis of Random Noise*; [Ylvisaker 1965](https://doi.org/10.1214/aoms/1177700077), *The Expected Number of Zeros of a Stationary Gaussian Process*; [Kac 1943](https://doi.org/10.1090/s0002-9904-1943-07912-8), *On the average number of real roots of a random algebraic equation*


### One-Dimensional Level-Crossing Stabilization and `C¹` Bulinskaya Lemma

`PaperLib.Probability.KacRiceOneDim.LevelBulinskaya` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/KacRiceOneDim/LevelBulinskaya.lean) · 35 public theorems · 3 definitions · 935 lines

Reusable foundations in Lean with standard axioms for one-dimensional level-crossing, upcrossing, and downcrossing counts on compact intervals, together with Bulinskaya's non-tangential crossing lemma under `C¹` sample-path regularity:

1. **Dyadic level crossings, upcrossings, and downcrossings**: discrete level-`u` crossing counts `dyadicLevelCrossings`, `dyadicUpcrossings`, and `dyadicDowncrossings` on `[a, b]`, their additive decomposition and sign-reversal symmetry, monotonicity in the dyadic mesh level `p` when grid points avoid `u`, finiteness and strict-derivative partition of non-tangential level sets, left-endpoint `Ioc` versus `Icc` cardinality invariance when `f a ≠ u`, upper bounds, eventual stabilization to `Set.ncard`, and concrete linear and tangential-parabola witnesses.
2. **`C¹` Bulinskaya's lemma at an arbitrary level `u`**: countable-set level avoidance (`ae_ne_level_countable`) and Bulinskaya's 1961 dyadic covering theorem (`ae_no_tangential_crossing_Icc`), showing that a process with `C¹` sample paths on an open neighborhood of `[a, b]` and univariate Gaussian marginals on `[a, b]` whose variances are uniformly bounded below by `c > 0` almost surely has no tangential level crossings on `[a, b]`, without requiring `C²` paths or finite derivative variance. We deduce almost-everywhere measurability of the exact level-crossing, upcrossing, and downcrossing counts, and exhibit a nontrivial `C¹` (non-`C²`) Gaussian process witness.

**Main declarations**

- `Real`: `dyadicLevelCrossings`, `dyadicLevelCrossings_def`, `dyadicLevelCrossings_eq_dyadicSignChanges_sub`, `dyadicUpcrossings`, `dyadicUpcrossings_def`, `dyadicUpcrossings_zero`, `dyadicDowncrossings`, `dyadicDowncrossings_def`, `dyadicDowncrossings_zero`, `dyadicLevelCrossings_eq_add`, `dyadicDowncrossings_eq_dyadicUpcrossings_neg`, `dyadicUpcrossings_mono_step`, `dyadicUpcrossings_mono`, `dyadicDowncrossings_mono`, `dyadicLevelCrossings_mono`, `finite_levelSet_of_no_tangential`, `ncard_levelSet_eq_upcrossing_add_downcrossing`, `ncard_levelSet_Ioc_eq_Icc`, `ncard_upcrossing_Ioc_eq_Icc`, `ncard_downcrossing_Ioc_eq_Icc`, `dyadicUpcrossings_le_ncard`, `dyadicDowncrossings_le_ncard`, `dyadicLevelCrossings_le_ncard`, `eventually_dyadicLevelCrossings_eq_ncard`, `eventually_dyadicUpcrossings_eq_ncard`, `eventually_dyadicDowncrossings_eq_ncard`, `exists_dyadicUpcrossings_eq_ncard_linear_witness`, `not_ncard_levelSet_eq_upcrossing_add_downcrossing_sq_witness`
- `ProbabilityTheory`: `ae_ne_level_countable`, `ae_no_tangential_crossing_Icc`, `ae_no_tangential_and_ne_level_countable_Icc`, `aemeasurable_dyadicUpcrossings`, `aemeasurable_dyadicDowncrossings`, `aemeasurable_dyadicLevelCrossings`, `aemeasurable_ncard_upcrossing_Icc`, `aemeasurable_ncard_downcrossing_Icc`, `aemeasurable_ncard_levelSet_Icc`, `exists_isGaussianProcess_c1_no_tangential_crossing_witness`

**Sources**: [Azaïs & Wschebor 2009](https://doi.org/10.1002/9780470434642), *Level Sets and Extrema of Random Processes and Fields*; [Leadbetter, Lindgren & Rootzén 1983](https://doi.org/10.1007/978-1-4612-5449-2), *Extremes and Related Properties of Random Sequences and Processes*; [Cramér & Leadbetter 1965](https://doi.org/10.1214/aoms/1177699794), *The Moments of the Number of Crossings of a Level by a Stationary Normal Process*; [Kratz 2006](https://doi.org/10.1214/154957806000000087), *Level crossings and other level functionals of stationary Gaussian processes*; [Bulinskaya 1961](https://doi.org/10.1137/1106059), *On the Mean Number of Crossings of a Level by a Stationary Gaussian Process*; [Rice 1945](https://doi.org/10.1002/j.1538-7305.1945.tb00453.x), *Mathematical Analysis of Random Noise*


### One-Dimensional Arbitrary-Level Kac–Rice First-Moment Formula

`PaperLib.Probability.KacRiceOneDim.LevelFirstMoment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/KacRiceOneDim/LevelFirstMoment.lean) · 29 public theorems · 5 definitions · 1,479 lines

One-dimensional Kac–Rice first-moment formulas at an arbitrary threshold level `u : ℝ` under `C¹` sample-path and `C²` covariance regularity (standard Lean axioms):

1. **Level-`u` 1-jet Kac–Rice densities**: `upcrossingDensity1`, `downcrossingDensity1`, and `levelCrossingDensity1` defined via the bivariate 1-jet Gaussian density, with `_def` unfolding lemmas, nonnegativity, additive decomposition `levelCrossingDensity1_eq_add`, sign-reversal symmetry `downcrossingDensity1_eq_upcrossingDensity1_neg`, stationary/uncorrelated closed forms when `r10 r s s = 0`, and the zero-level bridge `levelCrossingDensity1_zero_eq_kacRiceDensity1`.
2. **`C¹` 1-jet Gaussianity and continuity**: `hasGaussianLaw_and_covMatrix_pair_deriv_c1` for `C¹` sample paths and `C²` covariance, plus continuity of `upcrossingDensity1`, `downcrossingDensity1`, and `levelCrossingDensity1` on `[a, b]`.
3. **Arbitrary-level first-moment 1D Kac–Rice theorems**: `lintegral_ncard_upcrossing_Icc_eq`, `integrable_ncard_upcrossing_Icc`, `integral_ncard_upcrossing_Icc_eq`, and `integral_ncard_upcrossing_Ioc_eq`, together with the corresponding downcrossing and total level-crossing theorems, proved via `C¹` Bulinskaya stabilization and uniform Gaussian-tail convergence of bivariate finite-difference densities.
4. **Non-vacuity witness**: `exists_integral_ncard_upcrossing_cos_witness` on the stationary cosine wave at nonzero level `u = 1` over `[0, 2π]`.

**Main declarations**

- `ProbabilityTheory`: `upcrossingDensity1`, `downcrossingDensity1`, `levelCrossingDensity1`, `upcrossingDensity1_def`, `downcrossingDensity1_def`, `levelCrossingDensity1_def`, `upcrossingDensity1_nonneg`, `downcrossingDensity1_nonneg`, `levelCrossingDensity1_nonneg`, `levelCrossingDensity1_eq_add`, `downcrossingDensity1_eq_upcrossingDensity1_neg`, `upcrossingDensity1_eq_of_r10_eq_zero`, `downcrossingDensity1_eq_of_r10_eq_zero`, `levelCrossingDensity1_eq_of_r10_eq_zero`, `levelCrossingDensity1_zero_eq_kacRiceDensity1`, `hasGaussianLaw_and_covMatrix_pair_deriv_c1`, `continuousOn_upcrossingDensity1`, `continuousOn_downcrossingDensity1`, `continuousOn_levelCrossingDensity1`, `lintegral_ncard_upcrossing_Icc_eq`, `integrable_ncard_upcrossing_Icc`, `integral_ncard_upcrossing_Icc_eq`, `integral_ncard_upcrossing_Ioc_eq`, `lintegral_ncard_downcrossing_Icc_eq`, `integrable_ncard_downcrossing_Icc`, `integral_ncard_downcrossing_Icc_eq`, `integral_ncard_downcrossing_Ioc_eq`, `lintegral_ncard_levelSet_Icc_eq`, `integrable_ncard_levelSet_Icc`, `integral_ncard_levelSet_Icc_eq`, `integral_ncard_levelSet_Ioc_eq`, `exists_integral_ncard_upcrossing_cos_witness`

**Sources**: [Azaïs & Wschebor 2009](https://doi.org/10.1002/9780470434642), *Level Sets and Extrema of Random Processes and Fields*; [Leadbetter, Lindgren & Rootzén 1983](https://doi.org/10.1007/978-1-4612-5449-2), *Extremes and Related Properties of Random Sequences and Processes*; [Rice 1944](https://doi.org/10.1002/j.1538-7305.1944.tb00874.x), *Mathematical Analysis of Random Noise*; [Rice 1945](https://doi.org/10.1002/j.1538-7305.1945.tb00453.x), *Mathematical Analysis of Random Noise*; [Kratz 2006](https://doi.org/10.1214/154957806000000087), *Level crossings and other level functionals of stationary Gaussian processes*; [Bulinskaya 1961](https://doi.org/10.1137/1106059), *On the Mean Number of Crossings of a Level by a Stationary Gaussian Process*; [Cramér & Leadbetter 1965](https://doi.org/10.1214/aoms/1177699794), *The Moments of the Number of Crossings of a Level by a Stationary Normal Process*


### One-Dimensional Arbitrary-Level Kac–Rice 2-Jet Densities and Difference-Quotient Limits

`PaperLib.Probability.KacRiceOneDim.LevelSecondDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/KacRiceOneDim/LevelSecondDensity.lean) · 14 public theorems · 5 definitions · 1,349 lines

Flags: 2 formalization caveats

Reusable foundations in Lean with standard axioms for arbitrary-level 2-jet Kac–Rice densities, their off-diagonal regularity, and uniform 4D finite-difference Gaussian probability limits:

1. **Level-`u` 2-jet Kac–Rice densities**: `upcrossingDensity2` and `levelCrossingDensity2`, with `_def` unfolding equations, diagonal vanishing `@[simp, grind =]` `_diag`, nonnegativity (`upcrossingDensity2_nonneg`, `levelCrossingDensity2_nonneg`), pointwise domination `upcrossingDensity2_le_levelCrossingDensity2`, and zero-level bridge `levelCrossingDensity2_zero_eq_kacRiceDensity2`.
2. **Off-diagonal continuity and box measurability**: `continuousOn_offDiag_upcrossingDensity2`, `continuousOn_offDiag_levelCrossingDensity2`, `aestronglyMeasurable_upcrossingDensity2_Icc`, and `aestronglyMeasurable_levelCrossingDensity2_Icc` via dominated Gaussian-tail bounds for the 4D finite-difference kernel.
3. **Uniform 4D dyadic difference-quotient density convergence**: `tendsto_dyadic_upcross_diffQuotient_two` and `tendsto_dyadic_levelCross_diffQuotient_two` on disjoint compact subintervals `[a₁, b₁]` and `[a₂, b₂]`.

**Main declarations**

- `ProbabilityTheory`: `upcrossingDensity2`, `levelCrossingDensity2`, `upcrossingDensity2_def`, `levelCrossingDensity2_def`, `upcrossingDensity2_diag`, `levelCrossingDensity2_diag`, `upcrossingDensity2_nonneg`, `levelCrossingDensity2_nonneg`, `upcrossingDensity2_le_levelCrossingDensity2`, `levelCrossingDensity2_zero_eq_kacRiceDensity2`, `continuousOn_offDiag_upcrossingDensity2`, `continuousOn_offDiag_levelCrossingDensity2`, `aestronglyMeasurable_upcrossingDensity2_Icc`, `aestronglyMeasurable_levelCrossingDensity2_Icc`, `tendsto_dyadic_upcross_diffQuotient_two`, `tendsto_dyadic_levelCross_diffQuotient_two`

**Sources**: [Azaïs & Wschebor 2009](https://doi.org/10.1002/9780470434642), *Level Sets and Extrema of Random Processes and Fields*; [Leadbetter, Lindgren & Rootzén 1983](https://doi.org/10.1007/978-1-4612-5449-2), *Extremes and Related Properties of Random Sequences and Processes*; [Cramér & Leadbetter 1965](https://doi.org/10.1214/aoms/1177699794), *The Moments of the Number of Crossings of a Level by a Stationary Normal Process*; [Kratz 2006](https://doi.org/10.1214/154957806000000087), *Level crossings and other level functionals of stationary Gaussian processes*; [Geman 1972](https://doi.org/10.1214/aoms/1177692560), *On the Variance of the Number of Zeros of a Stationary Gaussian Process*


### One-Dimensional Arbitrary-Level Kac–Rice Second-Moment and Variance Formulas

`PaperLib.Probability.KacRiceOneDim.LevelSecondMoment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/KacRiceOneDim/LevelSecondMoment.lean) · 13 public theorems · 7 definitions · 1,379 lines

Reusable foundations in Lean with standard axioms for one-dimensional Kac–Rice second-moment, factorial second-moment, and variance formulas at an arbitrary threshold level `u : ℝ` under `C¹` sample-path and `C²` covariance regularity, publicly re-exporting `PaperLib.Probability.KacRiceOneDim.LevelSeparatedMoment` and `PaperLib.Probability.KacRiceOneDim.LevelSecondDensity`:

1. **Monotone dyadic off-diagonal exhaustion (`C¹` paths)**: unconditional Tonelli factorial second moments `lintegral_ncard_upcrossing_mul_sub_one_Icc_eq` and `lintegral_ncard_levelSet_mul_sub_one_Icc_eq` over `[a, b] ×ˢ [a, b]`.
2. **`L²` integrability, Bochner factorial second moment, and variance**: under `IntegrableOn` of `upcrossingDensity2 r u` (or `levelCrossingDensity2 r u`) on `[a, b] ×ˢ [a, b]`, establishes `MemLp ... 2 P` (`memLp_two_ncard_upcrossing_Icc`, `memLp_two_ncard_levelSet_Icc`), Bochner factorial second moments (`integral_ncard_upcrossing_sq_sub_Icc_eq`, `integral_ncard_levelSet_sq_sub_Icc_eq`), and exact Kac–Rice variance identities on `[a, b]` and `(a, b]` in both iterated and product-box integral forms (`variance_ncard_upcrossing_Icc_eq`, `variance_ncard_upcrossing_Icc_eq_prod`, `variance_ncard_upcrossing_Ioc_eq`, `variance_ncard_levelSet_Icc_eq`, `variance_ncard_levelSet_Icc_eq_prod`, `variance_ncard_levelSet_Ioc_eq`).
3. **Nonzero-level non-vacuity witness**: `exists_variance_ncard_upcrossing_cubic_witness` for the 4D Gaussian cubic polynomial on `[0, 1]` at level `u = 1`.

**Main declarations**

- `ProbabilityTheory`: `lintegral_ncard_upcrossing_mul_sub_one_Icc_eq`, `lintegral_ncard_levelSet_mul_sub_one_Icc_eq`, `memLp_two_ncard_upcrossing_Icc`, `integral_ncard_upcrossing_sq_sub_Icc_eq`, `variance_ncard_upcrossing_Icc_eq`, `variance_ncard_upcrossing_Icc_eq_prod`, `variance_ncard_upcrossing_Ioc_eq`, `memLp_two_ncard_levelSet_Icc`, `integral_ncard_levelSet_sq_sub_Icc_eq`, `variance_ncard_levelSet_Icc_eq`, `variance_ncard_levelSet_Icc_eq_prod`, `variance_ncard_levelSet_Ioc_eq`, `exists_variance_ncard_upcrossing_cubic_witness`

**Sources**: [Azaïs & Wschebor 2009](https://doi.org/10.1002/9780470434642), *Level Sets and Extrema of Random Processes and Fields*; [Leadbetter, Lindgren & Rootzén 1983](https://doi.org/10.1007/978-1-4612-5449-2), *Extremes and Related Properties of Random Sequences and Processes*; [Cramér & Leadbetter 1965](https://doi.org/10.1214/aoms/1177699794), *The Moments of the Number of Crossings of a Level by a Stationary Normal Process*; [Kratz 2006](https://doi.org/10.1214/154957806000000087), *Level crossings and other level functionals of stationary Gaussian processes*; [Geman 1972](https://doi.org/10.1214/aoms/1177692560), *On the Variance of the Number of Zeros of a Stationary Gaussian Process*


### One-Dimensional Arbitrary-Level Separated-Interval Second-Moment Formulas

`PaperLib.Probability.KacRiceOneDim.LevelSeparatedMoment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/KacRiceOneDim/LevelSeparatedMoment.lean) · 2 public theorems · 0 definitions · 540 lines

Reusable foundations in Lean with standard axioms for the separated-interval product crossing expectation (Step A) at an arbitrary threshold level `u : ℝ` under `C¹` sample-path and `C²` covariance regularity, publicly re-exporting `PaperLib.Probability.KacRiceOneDim.LevelSecondDensity`:

1. **Separated-interval upcrossing product expectation**: `lintegral_ncard_upcrossing_mul_Icc_disjoint_eq` on disjoint compact subintervals `[a₁, b₁]` and `[a₂, b₂]` of `[a, b]`.
2. **Separated-interval total level-crossing product expectation**: `lintegral_ncard_levelSet_mul_Icc_disjoint_eq` on disjoint compact subintervals `[a₁, b₁]` and `[a₂, b₂]` of `[a, b]`.

**Main declarations**

- `ProbabilityTheory`: `lintegral_ncard_upcrossing_mul_Icc_disjoint_eq`, `lintegral_ncard_levelSet_mul_Icc_disjoint_eq`

**Sources**: [Azaïs & Wschebor 2009](https://doi.org/10.1002/9780470434642), *Level Sets and Extrema of Random Processes and Fields*; [Leadbetter, Lindgren & Rootzén 1983](https://doi.org/10.1007/978-1-4612-5449-2), *Extremes and Related Properties of Random Sequences and Processes*; [Cramér & Leadbetter 1965](https://doi.org/10.1214/aoms/1177699794), *The Moments of the Number of Crossings of a Level by a Stationary Normal Process*; [Kratz 2006](https://doi.org/10.1214/154957806000000087), *Level crossings and other level functionals of stationary Gaussian processes*


### One-Dimensional Kac–Rice Factorial Second-Moment and Variance Formulas

`PaperLib.Probability.KacRiceOneDim.Moments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/KacRiceOneDim/Moments.lean) · 5 public theorems · 7 definitions · 1,028 lines

Reusable foundations under standard Lean axioms for the global factorial second-moment and variance one-dimensional Kac–Rice theorems for centered `C²` Gaussian processes on compact intervals, publicly re-exporting `PaperLib.Probability.KacRiceOneDim.SecondMoment` (and transitively `PaperLib.Probability.KacRiceOneDim.FirstMoment`):

1. **Unconditional Tonelli factorial second moment (`lintegral_ncard_zeroSet_mul_sub_one_Icc_eq`)**: via monotone dyadic off-diagonal exhaustion combining deterministic zero-pair stabilization with Step A (`lintegral_ncard_zeroSet_mul_Icc_disjoint_eq`), valid without assuming prior integrability of `kacRiceDensity2`.
2. **`L²` integrability, Bochner factorial second moment, and variance**: under `IntegrableOn (Function.uncurry (kacRiceDensity2 r)) (Set.Icc a b ×ˢ Set.Icc a b) volume`, establishes `MemLp ... 2 P` (`memLp_two_ncard_zeroSet_Icc`), the iterated-integral factorial second-moment formula (`integral_ncard_zeroSet_sq_sub_Icc_eq`), and the Kac–Rice variance formula (`variance_ncard_zeroSet_Icc_eq`).
3. **4D random cubic polynomial witness (`exists_variance_ncard_zeroSet_cubic_witness`)**: concrete `[Nontrivial]` Gaussian polynomial witness `Y t ω = ω₀ + ω₁ t + ω₂ t² + ω₃ t³` on `[0, 1]` satisfying every 1-jet, 2-jet `PosDef`, and `IntegrableOn` hypothesis.

**Main declarations**

- `ProbabilityTheory`: `lintegral_ncard_zeroSet_mul_sub_one_Icc_eq`, `memLp_two_ncard_zeroSet_Icc`, `integral_ncard_zeroSet_sq_sub_Icc_eq`, `variance_ncard_zeroSet_Icc_eq`, `exists_variance_ncard_zeroSet_cubic_witness`

**Sources**: [Azaïs & Wschebor 2009](https://doi.org/10.1002/9780470434642), *Level Sets and Extrema of Random Processes and Fields*; [Adler & Taylor 2007](https://doi.org/10.1007/978-0-387-48116-6), *Random Fields and Geometry*; [Cramér & Leadbetter 1965](https://doi.org/10.1214/aoms/1177699794), *The Moments of the Number of Crossings of a Level by a Stationary Normal Process*; [Geman 1972](https://doi.org/10.1214/aoms/1177692560), *On the Variance of the Number of Zeros of a Stationary Gaussian Process*; [Cuzick 1976](https://doi.org/10.1214/aop/1176996026), *A Central Limit Theorem for the Number of Zeros of a Stationary Gaussian Process*


### One-Dimensional Kac–Rice 2-Jet Density and Separated Second Moment

`PaperLib.Probability.KacRiceOneDim.SecondMoment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/KacRiceOneDim/SecondMoment.lean) · 15 public theorems · 8 definitions · 1,399 lines

Flags: 2 formalization caveats

Reusable foundations under standard Lean axioms for the canonical one-dimensional second-moment Kac–Rice jet density `kacRiceDensity2` and the separated-interval product zero-count Kac–Rice theorem for centered `C²` Gaussian processes:

1. **2-jet covariance and second-moment Kac–Rice density**: `2 × 2` blocks `kacCovBlock11`, `kacCovBlock12`, `kacCovBlock22`, the `4 × 4` block 2-jet covariance matrix `kacCovQuad`, its Schur complement `kacSchurCov`, and the canonical second-moment Kac–Rice density `kacRiceDensity2`, together with `det_kacCovQuad_eq`, `kacSchurCov_posDef`, `kacRiceDensity2_nonneg`, and the 4D Gaussian density identity `kacRiceDensity2_eq_integral_multivariateGaussianPDFReal`.
2. **Kernel continuity, measurability, and separated-interval second moment**: off-diagonal continuity `continuousOn_offDiag_kacRiceDensity2`, box measurability `aestronglyMeasurable_kacRiceDensity2_Icc`, and exact `ℝ≥0∞` product zero-count expectation on disjoint subintervals `[a₁, b₁]` and `[a₂, b₂]` (`lintegral_ncard_zeroSet_mul_Icc_disjoint_eq`) via 4D finite-difference Gaussian densities and dominated kernel continuity.

**Main declarations**

- `ProbabilityTheory`: `kacCovBlock11`, `kacCovBlock12`, `kacCovBlock22`, `kacCovQuad`, `kacSchurCov`, `det_kacCovQuad_eq`, `kacSchurCov_posDef`, `kacRiceDensity2`, `kacRiceDensity2_eq_integral_multivariateGaussianPDFReal`, `continuousOn_kacCovQuad`, `continuousOn_offDiag_kacRiceDensity2`, `aestronglyMeasurable_kacRiceDensity2_Icc`, `lintegral_ncard_zeroSet_mul_Icc_disjoint_eq`

**Sources**: [Azaïs & Wschebor 2009](https://doi.org/10.1002/9780470434642), *Level Sets and Extrema of Random Processes and Fields*; [Adler & Taylor 2007](https://doi.org/10.1007/978-0-387-48116-6), *Random Fields and Geometry*; [Cramér & Leadbetter 1965](https://doi.org/10.1214/aoms/1177699794), *The Moments of the Number of Crossings of a Level by a Stationary Normal Process*; [Cuzick 1978](https://doi.org/10.1214/aop/1176995611), *Local Nondeterminism and the Zeros of Gaussian Processes*; [Geman 1972](https://doi.org/10.1214/aoms/1177692560), *On the Variance of the Number of Zeros of a Stationary Gaussian Process*; [Kratz 2006](https://doi.org/10.1214/154957806000000087), *Level crossings and other level functionals of stationary Gaussian processes*


### One-Dimensional Kac–Rice Supremum Bound (Azaïs–Wschebor Proposition 4.1)

`PaperLib.Probability.KacRiceOneDim.SupremumBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/KacRiceOneDim/SupremumBound.lean) · 7 public theorems · 1 definitions · 1,134 lines

Formalization under standard Lean axioms of the Rice supremum bound (Azaïs–Wschebor Proposition 4.1) for centered, sample-path continuous, unit-variance Gaussian processes with `C²` covariance kernel on compact intervals:

1. **Bivariate Gaussian upcrossing-quadrant bound (`measureReal_le_and_gt_of_hasGaussianLaw`)**: for a centered bivariate unit-variance Gaussian vector `(X, Y)` with correlation `ρ` (`|ρ| < 1`), proves `P.real {ω | X ω ≤ u ∧ u < Y ω} ≤ Real.arccos ρ / (2 * Real.pi) * Real.exp (-(u ^ 2) / 2)` for every `u : ℝ` via polar coordinates on a symmetric rotational decomposition and reflection symmetry for `u < 0`.
2. **One-sided and two-sided Rice supremum bounds (`prob_exists_gt_Icc_le_rice`, `prob_sSup_gt_Icc_le_rice`, `prob_exists_abs_gt_Icc_le_rice`, `prob_sSup_abs_gt_Icc_le_rice`)**: exhausts the crossing event by monotone dyadic upcrossing events, applies the bivariate quadrant bound on each dyadic subinterval, and passes to the Riemann integral limit via uniform second-order difference-quotient convergence of `1 - r(t, t + h)`.
3. **Non-vacuity and sharpness witnesses (`prob_exists_gt_cos_witness`, `prob_exists_gt_singleton_eq`)**: instantiates the bound on the stationary cosine process `Z t ω = ω 0 * cos t + ω 1 * sin t` over `[0, π]` and proves exact equality at degenerate intervals `a = b`.

**Main declarations**

- `ProbabilityTheory`: `measureReal_le_and_gt_of_hasGaussianLaw`, `prob_exists_gt_Icc_le_rice`, `prob_sSup_gt_Icc_le_rice`, `prob_exists_abs_gt_Icc_le_rice`, `prob_sSup_abs_gt_Icc_le_rice`, `prob_exists_gt_cos_witness`, `prob_exists_gt_singleton_eq`

**Sources**: [Azaïs & Wschebor 2009](https://doi.org/10.1002/9780470434642), *Level Sets and Extrema of Random Processes and Fields*; [Adler & Taylor 2007](https://doi.org/10.1007/978-0-387-48116-6), *Random Fields and Geometry*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Rice 1945](https://doi.org/10.1002/j.1538-7305.1945.tb00453.x), *Mathematical Analysis of Random Noise*; [Kratz 2006](https://doi.org/10.1214/154957806000000087), *Level crossings and other level functionals of stationary Gaussian processes*


