# Weak Convergence

Area `PaperLib.Probability.WeakConvergence` of DeepMind's PaperLib: 10 modules, 215 public theorems, 48 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ContinuousMapping` | 9 | Mann–Wald Continuous Mapping in Probability |
| `FerniqueParametrization` | 16 | Fernique's Almost-Sure Skorokhod Parametrization on Polish Spaces |
| `HilbertTightness` | 7 | Hilbert-Space Tightness, Disintegration Tightness, and Prohorov Gaussian Limits |
| `MultivariateCdf` | 65 | Multivariate Cumulative Distribution Functions and the Helly–Bray Theorem |
| `MultivariatePolya` | 26 | Multivariate Kolmogorov Distance and the Multivariate Pólya Theorem |
| `Pushforward` | 6 | Weak Convergence of Pushforwards Along Compactly Converging Maps |
| `RaoEquicontinuous` | 5 | Rao's Uniform Weak-Convergence Theorem on Equicontinuous Families |
| `SkorokhodRepresentation` | 12 | Skorokhod's Representation Theorem on the Real Line and Polish Spaces |
| `TorusEquidistribution` | 59 | Multivariate Torus Fourier Criteria and High-Dispersion Equidistribution |
| `Varadarajan` | 10 | Varadarajan's Theorem on Finite-Dimensional Real Normed Spaces |

### Mann–Wald Continuous Mapping in Probability

`PaperLib.Probability.WeakConvergence.ContinuousMapping` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/WeakConvergence/ContinuousMapping.lean) · 9 public theorems · 0 definitions · 308 lines

This module develops the Mann–Wald continuous mapping theorem for probability measures and random elements at almost-everywhere continuity points under standard Lean axioms:

1. **Almost-everywhere continuous mapping**: probability-one continuity-set transfer (`MeasureTheory.ae_continuousAt_of_measureReal_eq_one`) and almost-sure continuous mapping (`MeasureTheory.ae_tendsto_comp_of_ae_continuousAt`, `MeasureTheory.ae_tendsto_comp_of_measureReal_eq_one`).
2. **Convergence in measure and in distribution**: Mann–Wald continuous mapping for `MeasureTheory.TendstoInMeasure` (`MeasureTheory.TendstoInMeasure.comp_of_ae_continuousAt'`, `MeasureTheory.TendstoInMeasure.comp_of_ae_continuousAt`, `MeasureTheory.TendstoInMeasure.comp_of_measureReal_eq_one`) and for `MeasureTheory.TendstoInDistribution` (`MeasureTheory.TendstoInDistribution.comp_of_ae_continuousAt_limit`, `MeasureTheory.TendstoInDistribution.comp_of_measureReal_eq_one`).
3. **Sharpness witness**: a Borel-measurable threshold indicator refuting continuous mapping at a point-mass discontinuity (`ProbabilityTheory.not_tendstoInDistribution_indicator_Ioi_of_dirac`).

**Main declarations**

- `MeasureTheory.ae_continuousAt_of_measureReal_eq_one`, `MeasureTheory.ae_tendsto_comp_of_ae_continuousAt`, `MeasureTheory.ae_tendsto_comp_of_measureReal_eq_one`: probability-one continuity transfer and almost-everywhere Mann–Wald continuous mapping.
- `MeasureTheory.TendstoInMeasure.comp_of_ae_continuousAt'`, `MeasureTheory.TendstoInMeasure.comp_of_ae_continuousAt`, `MeasureTheory.TendstoInMeasure.comp_of_measureReal_eq_one`: Mann–Wald continuous mapping for `MeasureTheory.TendstoInMeasure`.
- `MeasureTheory.TendstoInDistribution.comp_of_ae_continuousAt_limit`, `MeasureTheory.TendstoInDistribution.comp_of_measureReal_eq_one`: Mann–Wald continuous mapping for `MeasureTheory.TendstoInDistribution` from sample-space almost-everywhere continuity.
- `ProbabilityTheory.not_tendstoInDistribution_indicator_Ioi_of_dirac`: hypothesis sharpness witness.

**Literature-linked results**

- *theorem, exact match* — Almost-everywhere continuity pushforward preservation of weak convergence and discontinuity counterexamples. (9 declarations; Mann & Wald 1943; Prokhorov 1956)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Mann & Wald 1943](https://doi.org/10.1214/aoms/1177731415), *On Stochastic Limit and Order Relationships*; [Prokhorov 1956](https://doi.org/10.1137/1101016), *Convergence of Random Processes and Limit Theorems in Probability Theory*


### Fernique's Almost-Sure Skorokhod Parametrization on Polish Spaces

`PaperLib.Probability.WeakConvergence.FerniqueParametrization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/WeakConvergence/FerniqueParametrization.lean) · 16 public theorems · 17 definitions · 1,461 lines

This module proves Fernique's universal almost-sure parametrization theorem (1988) for Borel probability measures on Polish spaces under standard Lean axioms, together with base-case and sharpness witnesses:

1. **Fernique parametrizations (`IsFerniqueParametrization`, `IsFerniqueParametrizationIcc`)**: a map `Φ : ProbabilityMeasure Y → unitInterval → Y` (or `ℝ → Y` with `volume.restrict (Icc 0 1)`) such that every `Φ ν` is measurable with law `ν` and weak convergence `νs n → ν₀` is equivalent to `volume`-almost-sure convergence `Φ (νs n) ω → Φ ν₀ ω`.
2. **Randomized dyadic ball partition trees (`exists_null_frontier_randomized_ball_tree`)**: on any nonempty separable metric space with dense sequence `a : ℕ → Y`, randomizing ball radii in `[2 ^ (-(k + 2)), 2 ^ (-(k + 1))]` under product Lebesgue measure produces nested countable Borel partitions whose cell boundaries are simultaneously `ν₀`-null almost surely.
3. **Existence of Fernique parametrizations (`exists_ferniqueParametrization`, `exists_ferniqueParametrization_Icc`)**: constructing the universal realization on `((ℕ × ℕ → unitInterval) × unitInterval)` and transporting it to `unitInterval` via a measure-preserving Borel coding.
4. **Base-case and sharpness results**: Dirac specialization (`IsFerniqueParametrization.dirac_ae`), failure of continuous realizations for `(1 / 2) (δ₀ + δ₁)` on `ℝ` (`not_exists_continuous_realization_half_dirac`), and failure of everywhere convergence after null-set modification (`exists_modified_ferniqueParametrization_not_forall_tendsto`).

**Main declarations**

- `MeasureTheory.ProbabilityMeasure.IsFerniqueParametrization`, `MeasureTheory.ProbabilityMeasure.IsFerniqueParametrizationIcc`: universal almost-sure Skorokhod parametrization predicates on `unitInterval` and `(ℝ, volume.restrict (Set.Icc 0 1))`.
- `MeasureTheory.Measure.exists_null_frontier_randomized_ball_tree`: existence of randomized dyadic ball partition trees with almost-surely `ν₀`-null cell boundaries.
- `MeasureTheory.ProbabilityMeasure.exists_ferniqueParametrization`, `MeasureTheory.ProbabilityMeasure.exists_ferniqueParametrization_Icc`: Fernique's parametrization theorem on arbitrary Polish Borel spaces.
- `MeasureTheory.ProbabilityMeasure.IsFerniqueParametrization.dirac_ae`, `MeasureTheory.ProbabilityMeasure.not_exists_continuous_realization_half_dirac`, `MeasureTheory.ProbabilityMeasure.not_continuous_ferniqueParametrization_half_dirac`, `MeasureTheory.ProbabilityMeasure.exists_modified_ferniqueParametrization_not_forall_tendsto`: base-case specialization and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Universal Fernique measurable parametrization of Polish probability measures over the unit interval sending weak convergence to almost-everywhere convergence. (16 declarations; Blackwell & Dubins 1983; Skorokhod 1956)

**Sources**: [Bogachev 2018](https://doi.org/10.1090/surv/234), *Weak Convergence of Measures*; [Dudley 2002](https://doi.org/10.1017/cbo9780511755347), *Real Analysis and Probability*; [Blackwell & Dubins 1983](https://doi.org/10.1090/s0002-9939-1983-0718998-0), *An Extension of Skorohod's Almost Sure Representation Theorem*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*


### Hilbert-Space Tightness, Disintegration Tightness, and Prohorov Gaussian Limits

`PaperLib.Probability.WeakConvergence.HilbertTightness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/WeakConvergence/HilbertTightness.lean) · 7 public theorems · 4 definitions · 805 lines

This module establishes tightness criteria for probability measures on separable real Hilbert spaces and product spaces, together with a Prohorov weak-convergence theorem for Hilbert-valued sequences whose finite-dimensional projections converge to a Gaussian law:

1. **Tightness of normalized sums of independent Hilbert-space random elements**: `MeasureTheory.isTightMeasureSet_range_inv_sqrt_smul_sum` proves that for a sequence `{X_i}_{i ∈ ℕ}` of independent centered random elements in a separable real Hilbert space `H` with uniformly bounded second moments and uniformly decaying tail projections onto the orthogonal complements of finite spans `span {b 0, ..., b (J - 1)}` of an orthonormal basis `b`, the laws of `n⁻¹/² • ∑ i < n, X i` form a uniformly tight family of Borel probability measures on `H`. We also provide the i.i.d. specialization `MeasureTheory.isTightMeasureSet_range_inv_sqrt_smul_sum_iid` and a sharpness counterexample `MeasureTheory.not_isTightMeasureSet_unbounded_secondMoment` showing that pointwise finite second moments without uniform tail control do not imply tightness.
2. **Marginal and joint tightness under conditional disintegration**: `MeasureTheory.isTightMeasureSet_fst_of_disintegration`, `MeasureTheory.isTightMeasureSet_fst_of_indexed_disintegration`, and `MeasureTheory.isTightMeasureSet_prod_of_disintegration` deduce uniform tightness of marginal and joint probability measures from uniform tightness of conditional disintegration kernels.
3. **Prohorov Gaussian weak convergence on separable real Hilbert spaces**: `ProbabilityTheory.tendsto_hilbertGaussian_of_isTightMeasureSet_of_tendsto_inner` combines Prohorov compactness with characteristic-function uniqueness to prove that a tight sequence of probability measures on `H` whose one-dimensional inner-product projections converge weakly to those of `ProbabilityTheory.hilbertGaussian 0 C` converges weakly on `H` to `ProbabilityTheory.hilbertGaussian 0 C`.

**Main declarations**

- `MeasureTheory.isTightMeasureSet_range_inv_sqrt_smul_sum`: uniform tightness of normalized sums of independent mean-zero Hilbert-space random elements with uniformly decaying tail projections.
- `MeasureTheory.isTightMeasureSet_range_inv_sqrt_smul_sum_iid`: uniform tightness for identically distributed square-integrable mean-zero Hilbert-space random elements.
- `MeasureTheory.not_isTightMeasureSet_unbounded_secondMoment`: sharpness counterexample showing pointwise finite second moments alone do not yield tightness.
- `MeasureTheory.isTightMeasureSet_fst_of_disintegration`, `MeasureTheory.isTightMeasureSet_fst_of_indexed_disintegration`, `MeasureTheory.isTightMeasureSet_prod_of_disintegration`: marginal and joint tightness from conditional disintegration families.
- `ProbabilityTheory.tendsto_hilbertGaussian_of_isTightMeasureSet_of_tendsto_inner`: Prohorov weak convergence to `ProbabilityTheory.hilbertGaussian 0 C` from tightness and 1D projection limits.

**Literature-linked results**

- *theorem, close match* — Disintegration marginals of tight measure families, normalized sum tightness in separable Hilbert spaces, and weak Gaussian convergence from tightness plus one-dimensional projections. (7 declarations; Prokhorov 1956)

**Sources**: [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Prokhorov 1956](https://doi.org/10.1137/1101016), *Convergence of Random Processes and Limit Theorems in Probability Theory*


### Multivariate Cumulative Distribution Functions and the Helly–Bray Theorem

`PaperLib.Probability.WeakConvergence.MultivariateCdf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/WeakConvergence/MultivariateCdf.lean) · 65 public theorems · 6 definitions · 1,186 lines

This module develops joint cumulative distribution functions on `EuclideanSpace ℝ (Fin d)` and establishes the multivariate Helly–Bray characterization of weak convergence and convergence in distribution:

1. **Orthants and joint cumulative distribution functions**: the closed lower orthant `ProbabilityTheory.lowerOrthant`, strict lower orthant `ProbabilityTheory.strictLowerOrthant`, strict upper orthant `ProbabilityTheory.upperOrthant`, and joint cumulative distribution function `ProbabilityTheory.multivariateCdf`; their topological interior, closure, frontier, and Borel measurability properties; bounds, monotonicity, pushforward evaluation, zero-dimensional evaluation, and compatibility in dimension one with `ProbabilityTheory.cdf`.
2. **Continuity points, boundary nullness, and density**: coordinate-attainment characterization of `frontier (lowerOrthant x)` and its inclusion in the union of axis-parallel coordinate hyperplanes, the exact null-boundary characterization `ContinuousAt (multivariateCdf μ) x ↔ μ (frontier (lowerOrthant x)) = 0`, sufficient coordinate-hyperplane nullness `∀ i, μ {y | y i = x i} = 0`, and topological density of continuity points and dense coordinate product grids in `EuclideanSpace ℝ (Fin d)` for every finite Borel measure.
3. **Orthant inclusion–exclusion and multivariate Helly–Bray theorem**: half-open coordinate boxes `ProbabilityTheory.orthantBox` and corner vertices `ProbabilityTheory.orthantCorner` (with grid closure `ProbabilityTheory.orthantCorner_mem_of_forall_mem`), the exact `2 ^ d`-term alternating inclusion–exclusion identity expressing `μ.real (orthantBox a b)` via `multivariateCdf μ`, weak convergence from pointwise convergence on products of dense coordinate sets, and the multivariate Helly–Bray equivalences for `MeasureTheory.ProbabilityMeasure` and `MeasureTheory.TendstoInDistribution`.
4. **Upper-orthant non-complementarity and boundary sharpness in dimension `2 ≤ d`**: disjointness of `lowerOrthant x` and `upperOrthant x` (`1 ≤ d`), nonemptiness of the mixed-sign complement `(lowerOrthant x ∪ upperOrthant x)ᶜ` (`2 ≤ d`), explicit `d`-dimensional Dirac counterexamples to upper-orthant complementarity, single-point convergence transfer, and null-boundary transfer at continuity points of `multivariateCdf`, and an atomless planar random vector supported on an open vertical segment whose strict upper orthant has boundary of probability `1`.

**Main declarations**

- `ProbabilityTheory.lowerOrthant`, `ProbabilityTheory.strictLowerOrthant`, `ProbabilityTheory.upperOrthant`, `ProbabilityTheory.multivariateCdf`: Euclidean orthants and joint cumulative distribution function on `EuclideanSpace ℝ (Fin d)`.
- `ProbabilityTheory.interior_lowerOrthant`, `ProbabilityTheory.frontier_lowerOrthant`, `ProbabilityTheory.frontier_lowerOrthant_eq_setOf_exists_eq`, `ProbabilityTheory.frontier_lowerOrthant_subset_iUnion_coord_eq`, `ProbabilityTheory.closure_upperOrthant`, `ProbabilityTheory.frontier_upperOrthant`: exact topological interior, closure, boundary, and coordinate-hyperplane formulas for orthants.
- `ProbabilityTheory.multivariateCdf_map_fin_one_eq_cdf`: compatibility of `multivariateCdf` on `EuclideanSpace ℝ (Fin 1)` with `ProbabilityTheory.cdf` on `ℝ`.
- `ProbabilityTheory.measure_frontier_lowerOrthant_eq_zero_of_continuousAt_multivariateCdf`, `ProbabilityTheory.continuousAt_multivariateCdf_of_measure_frontier_lowerOrthant_eq_zero`, `ProbabilityTheory.continuousAt_multivariateCdf_iff_measure_frontier_lowerOrthant_eq_zero`, `ProbabilityTheory.measure_frontier_lowerOrthant_eq_zero_of_forall_coord_null`, `ProbabilityTheory.continuousAt_multivariateCdf_of_forall_coord_null`, `ProbabilityTheory.dense_setOf_forall_coord_null`, `ProbabilityTheory.dense_continuousAt_multivariateCdf`: null-boundary equivalence for continuity, coordinate-hyperplane continuity criterion, and density of continuity points.
- `ProbabilityTheory.orthantBox`, `ProbabilityTheory.orthantCorner`, `ProbabilityTheory.orthantCorner_mem_of_forall_mem`, `ProbabilityTheory.indicator_orthantBox_eq_sum_indicator_lowerOrthant`, `ProbabilityTheory.measureReal_orthantBox_eq_sum_multivariateCdf`: half-open boxes, corner vertices, grid vertex-selection closure, and `2 ^ d`-term orthant inclusion–exclusion.
- `MeasureTheory.ProbabilityMeasure.tendsto_of_tendsto_multivariateCdf_of_forall_dense`, `MeasureTheory.ProbabilityMeasure.tendsto_iff_forall_continuousAt_tendsto_multivariateCdf`, `MeasureTheory.tendstoInDistribution_iff_forall_continuousAt_tendsto_multivariateCdf`, `MeasureTheory.tendstoInDistribution_iff_forall_continuousAt_tendsto_measureReal_le`: dense-product criterion and multivariate Helly–Bray theorem.
- `ProbabilityTheory.disjoint_lowerOrthant_upperOrthant`, `ProbabilityTheory.compl_lowerOrthant_union_upperOrthant`, `ProbabilityTheory.nonempty_compl_lowerOrthant_union_upperOrthant`, `ProbabilityTheory.upperOrthant_noncomplement_dirac_discrepancy`, `ProbabilityTheory.upperOrthant_positive_frontier_weak_limit_discrepancy`, `ProbabilityTheory.exists_atomless_continuousAt_multivariateCdf_frontier_upperOrthant_eq_one`: `d`-dimensional upper-orthant non-complementarity, Dirac weak-limit boundary counterexamples, and planar atomless sharpness witness.

**Literature-linked results**

- *theorem, close match* — Closed and open orthants, inclusion-exclusion box probabilities, continuity-point characterizations, and multivariate CDF criteria for weak convergence. (65 declarations; Ranga Rao 1962; Prokhorov 1956)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Bhattacharya & Ranga Rao 2010](https://doi.org/10.1137/1.9780898719895), *Normal Approximation and Asymptotic Expansions*; [Ranga Rao 1962](https://doi.org/10.1214/aoms/1177704588), *Relations between Weak and Uniform Convergence of Measures with Applications*; [Prokhorov 1956](https://doi.org/10.1137/1101016), *Convergence of Random Processes and Limit Theorems in Probability Theory*


### Multivariate Kolmogorov Distance and the Multivariate Pólya Theorem

`PaperLib.Probability.WeakConvergence.MultivariatePolya` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/WeakConvergence/MultivariatePolya.lean) · 26 public theorems · 1 definitions · 895 lines

Flags: 1 formalization caveat

This module develops the multivariate Kolmogorov supremum metric and the multivariate Pólya theorem under standard Lean axioms:

1. **Multivariate Kolmogorov supremum distance and marginal continuity**: the joint supremum distance `ProbabilityTheory.multivariateKolmogorovDist` on `EuclideanSpace ℝ (Fin d) → ℝ`, its order and triangle-inequality API, the exact equivalence `ProbabilityTheory.continuous_multivariateCdf_iff_forall_coord_null` between global continuity of `multivariateCdf μ` and atomlessness of all univariate coordinate marginals, and the marginal-increment bound `ProbabilityTheory.abs_multivariateCdf_sub_le_sum_coord`.
2. **Multivariate Pólya theorem and non-degenerate Gaussian specializations**: uniform convergence `multivariateKolmogorovDist → 0` of joint cumulative distribution functions along weakly convergent probability measures and random vectors whose limit has atomless coordinate marginals, two-sequence triangle-inequality comparisons, and specializations to `ProbabilityTheory.multivariateGaussian m S` when `S.PosSemidef` and `∀ j, 0 < S j j`.
3. **Sharpness counterexamples**: a degenerate zero-covariance Gaussian limit (`d ≥ 1`) where `multivariateKolmogorovDist = 1` identically, and a jointly atomless rank-one bivariate Gaussian limit (`d = 2`) proving that `NullSingletonClass` alone does not suffice.

**Main declarations**

- `ProbabilityTheory.multivariateKolmogorovDist`, `ProbabilityTheory.multivariateKolmogorovDist_def`, `ProbabilityTheory.multivariateKolmogorovDist_nonneg`, `ProbabilityTheory.multivariateKolmogorovDist_self`, `ProbabilityTheory.multivariateKolmogorovDist_comm`, `ProbabilityTheory.bddAbove_range_abs_multivariateCdf_sub`, `ProbabilityTheory.abs_sub_le_multivariateKolmogorovDist`, `ProbabilityTheory.abs_multivariateCdf_sub_le_multivariateKolmogorovDist`, `ProbabilityTheory.multivariateKolmogorovDist_le_iff`, `ProbabilityTheory.multivariateKolmogorovDist_multivariateCdf_le_iff`, `ProbabilityTheory.multivariateKolmogorovDist_multivariateCdf_le_one`, `ProbabilityTheory.multivariateKolmogorovDist_triangle`, `ProbabilityTheory.multivariateKolmogorovDist_multivariateCdf_triangle`, `ProbabilityTheory.continuous_multivariateCdf_iff_forall_coord_null`, `ProbabilityTheory.abs_multivariateCdf_sub_le_sum_coord`: multivariate Kolmogorov metric, coordinate-null continuity equivalence, and marginal-increment bound.
- `MeasureTheory.ProbabilityMeasure.tendsto_multivariateKolmogorovDist_of_tendsto`, `MeasureTheory.ProbabilityMeasure.tendsto_multivariateKolmogorovDist_same`, `MeasureTheory.TendstoInDistribution.tendsto_multivariateKolmogorovDist`, `MeasureTheory.TendstoInDistribution.tendsto_multivariateKolmogorovDist_same`: multivariate Pólya theorem and two-sequence comparison.
- `ProbabilityTheory.coord_null_multivariateGaussian`, `ProbabilityTheory.continuous_multivariateCdf_multivariateGaussian`, `ProbabilityTheory.tendsto_multivariateKolmogorovDist_multivariateGaussian`, `ProbabilityTheory.tendsto_multivariateKolmogorovDist_same_multivariateGaussian`, `MeasureTheory.TendstoInDistribution.tendsto_multivariateKolmogorovDist_gaussian`, `ProbabilityTheory.tendsto_multivariateKolmogorovDist_same_gaussian_law`: positive-diagonal `ProbabilityTheory.multivariateGaussian` specializations.
- `ProbabilityTheory.not_tendsto_multivariateKolmogorovDist_dirac_zero`, `ProbabilityTheory.not_tendsto_multivariateKolmogorovDist_rank_one_gaussian`: hypothesis sharpness counterexamples.

**Literature-linked results**

- *theorem, exact match* — Multivariate Kolmogorov supremum distance and uniform orthant CDF convergence to atom-free marginal limits. (26 declarations; Ranga Rao 1962)

**Sources**: [Bhattacharya & Ranga Rao 2010](https://doi.org/10.1137/1.9780898719895), *Normal Approximation and Asymptotic Expansions*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Ranga Rao 1962](https://doi.org/10.1214/aoms/1177704588), *Relations between Weak and Uniform Convergence of Measures with Applications*


### Weak Convergence of Pushforwards Along Compactly Converging Maps

`PaperLib.Probability.WeakConvergence.Pushforward` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/WeakConvergence/Pushforward.lean) · 6 public theorems · 0 definitions · 418 lines

This module proves that weak convergence of Borel probability measures on an open subset `D` of a proper metric space is preserved under pushforward along continuous maps converging uniformly on compact subsets of `D`, along any filter:

1. **Compact uniform composition (`MeasureTheory.tendstoUniformlyOn_comp_of_isCompact`)**: if `f i → f₀` uniformly on a compact set `K` along an arbitrary filter `l`, `f₀` is continuous on `K`, and `g` is continuous on the target metric space, then `g ∘ f i → g ∘ f₀` uniformly on `K` along `l`.
2. **Metric open-set cutoff exhaustion and pushforward stability**:
- `MeasureTheory.exists_cutoff_exhaustion_isOpen`: compact cutoff exhaustion of an open subset `D` of a proper metric space by bounded continuous functions `0 ≤ χ k ≤ 1`.
- `MeasureTheory.ProbabilityMeasure.tendsto_map_of_tendstoUniformlyOn_compact`: if `μs i → μ` weakly in `ProbabilityMeasure D` for an open subset `D ⊆ E` of a proper metric space and `f i → f₀` uniformly on compact subsets of `D`, then `(μs i).map (f i) → μ.map f₀` weakly along `l`.
- `MeasureTheory.ProbabilityMeasure.tendsto_map_of_tendstoUniformlyOn_compact_subset`: ambient-compact-subset formulation for `K ⊆ D` compact in `E`.
- `MeasureTheory.ProbabilityMeasure.tendsto_map_of_tendstoUniformlyOn_compact_univ`: global formulation on `ProbabilityMeasure E`.
- `MeasureTheory.ProbabilityMeasure.tendsto_map_prod_of_tendstoUniformlyOn_compact`: joint product-measure pushforward stability `((μs i).prod (νs i)).map (F i) → (μ.prod ν).map F₀` for weakly convergent marginal families on proper metric spaces.

**Main declarations**

- `MeasureTheory.tendstoUniformlyOn_comp_of_isCompact`
- `MeasureTheory.exists_cutoff_exhaustion_isOpen`
- `MeasureTheory.ProbabilityMeasure.tendsto_map_of_tendstoUniformlyOn_compact`
- `MeasureTheory.ProbabilityMeasure.tendsto_map_of_tendstoUniformlyOn_compact_subset`
- `MeasureTheory.ProbabilityMeasure.tendsto_map_of_tendstoUniformlyOn_compact_univ`
- `MeasureTheory.ProbabilityMeasure.tendsto_map_prod_of_tendstoUniformlyOn_compact`

**Literature-linked results**

- *theorem, close match* — Weak convergence of pushforward measures along sequences of maps converging uniformly on compact sets. (6 declarations; Prokhorov 1956; Mann & Wald 1943)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Bogachev 2018](https://doi.org/10.1090/surv/234), *Weak Convergence of Measures*; [Prokhorov 1956](https://doi.org/10.1137/1101016), *Convergence of Random Processes and Limit Theorems in Probability Theory*; [Mann & Wald 1943](https://doi.org/10.1214/aoms/1177731415), *On Stochastic Limit and Order Relationships*


### Rao's Uniform Weak-Convergence Theorem on Equicontinuous Families

`PaperLib.Probability.WeakConvergence.RaoEquicontinuous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/WeakConvergence/RaoEquicontinuous.lean) · 5 public theorems · 4 definitions · 428 lines

This module establishes **Rao's theorem** (R. R. Rao, *Relations between weak and uniform convergence of measures with applications*, Ann. Math. Statist. 33 (1962), Theorem 3.2; see also Bogachev, *Weak Convergence of Measures*, Theorem 2.2.8): if a sequence (or filter) of Borel probability measures `μs` converges weakly to `μ` and forms a tight family together with `μ` (which is automatic for weakly convergent sequences on any Polish space), then integrals converge **uniformly** across any uniformly bounded pointwise equicontinuous family `f : ι → E → ℝ`.

**Main declarations**

- `MeasureTheory.ProbabilityMeasure.tendsto_integral_uniformly_of_equicontinuous_of_isTight`: filter-general uniform weak convergence under an explicit tightness hypothesis on normal `T2` spaces.
- `MeasureTheory.ProbabilityMeasure.tendsto_integral_uniformly_of_equicontinuous`: Rao's theorem for weakly convergent sequences of probability measures on a Polish Borel space.
- `MeasureTheory.ProbabilityMeasure.tendsto_iSup_abs_integral_sub_of_equicontinuous`: supremum formulation `⨆ i, |∫ f i dμₙ - ∫ f i dμ| → 0`.
- `MeasureTheory.exists_not_uniform_integral_of_not_equicontinuous` and `MeasureTheory.exists_not_uniform_integral_of_not_bounded`: counterexamples showing neither equicontinuity nor uniform boundedness can be omitted.

**Literature-linked results**

- *theorem, exact match* — Uniform convergence of integrals over bounded equicontinuous function families under weakly convergent probability measures and sharpness counterexamples. (6 declarations; Ranga Rao 1962)

**Sources**: [Bogachev 2018](https://doi.org/10.1090/surv/234), *Weak Convergence of Measures*; [Bhattacharya & Ranga Rao 2010](https://doi.org/10.1137/1.9780898719895), *Normal Approximation and Asymptotic Expansions*; [Ranga Rao 1962](https://doi.org/10.1214/aoms/1177704588), *Relations between Weak and Uniform Convergence of Measures with Applications*


### Skorokhod's Representation Theorem on the Real Line and Polish Spaces

`PaperLib.Probability.WeakConvergence.SkorokhodRepresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/WeakConvergence/SkorokhodRepresentation.lean) · 12 public theorems · 10 definitions · 1,140 lines

This module proves Skorokhod's representation theorem both on the real line (via generalized inverse quantile functions and `ProbabilityTheory.IsCdf`) and on arbitrary Polish spaces (via nested null-frontier Borel partition trees on `[0, 1)`), together with counterexamples demonstrating that changing the underlying probability space can be necessary and that weak convergence cannot be omitted:

1. **Real-line quantile convergence and `IsCdf` Skorokhod representation**: pointwise convergence `ProbabilityTheory.tendsto_quantile_of_tendsto_of_continuousWithinAt` of `Measure.quantile` at interior continuity levels along arbitrary filters, almost-everywhere convergence `ProbabilityTheory.ae_tendsto_quantile_of_tendsto_probabilityMeasure` on `(0, 1)`, the measure-level real-line representation `ProbabilityTheory.exists_measurable_cdf_ae_tendsto_volume_Ioo_of_tendsto`, Borel measurability `ProbabilityTheory.IsCdf.measurable_genInvCdf`, and the functional cumulative distribution function representations `ProbabilityTheory.IsCdf.ae_tendsto_genInvCdf_of_forall_continuousAt_tendsto` and `ProbabilityTheory.IsCdf.exists_ae_tendsto_of_forall_continuousAt_tendsto`.
2. **Null-frontier measurable partition trees**: existence `MeasureTheory.Measure.exists_null_frontier_partition_tree` of a refining sequence of countable Borel partitions of any separable metric space into sets of `μ`-null frontier whose closures have diameter at most `(1 / 2) ^ k` at depth `k ≥ 1`.
3. **General Polish-space Skorokhod representation**: measure-level Skorokhod coupling `MeasureTheory.ProbabilityMeasure.exists_measurable_ae_tendsto_of_tendsto` on `(ℝ, volume.restrict (Set.Ico 0 1))` and random-element Skorokhod coupling `MeasureTheory.TendstoInDistribution.exists_identDistrib_ae_tendsto` for families of random elements taking values in an arbitrary Polish Borel space `E`.
4. **Counterexamples and sharpness of hypotheses**: the explicit alternating Rademacher sequence on `(0, 1)` (`ProbabilityTheory.tendstoInDistribution_altRademacher_not_ae_tendsto_and_skorokhod`, `ProbabilityTheory.exists_tendstoInDistribution_not_ae_tendsto_and_skorokhod`) that converges in distribution and admits an almost-surely convergent Skorokhod coupling while diverging pointwise everywhere on its original space, and an alternating Dirac sequence (`ProbabilityTheory.not_exists_ae_tendsto_coupling_of_alternating_dirac`) admitting no almost-surely convergent coupling on any probability space.

**Main declarations**

- `ProbabilityTheory.tendsto_quantile_of_tendsto_of_continuousWithinAt`, `ProbabilityTheory.ae_tendsto_quantile_of_tendsto_probabilityMeasure`: interior continuity-point and almost-everywhere quantile convergence along weakly convergent families on `ℝ`.
- `ProbabilityTheory.exists_measurable_cdf_ae_tendsto_volume_Ioo_of_tendsto`, `ProbabilityTheory.IsCdf.measurable_genInvCdf`, `ProbabilityTheory.IsCdf.ae_tendsto_genInvCdf_of_forall_continuousAt_tendsto`, `ProbabilityTheory.IsCdf.exists_ae_tendsto_of_forall_continuousAt_tendsto`: real-line Skorokhod representation theorems for `ProbabilityMeasure ℝ`, `ProbabilityTheory.cdf`, and `ProbabilityTheory.IsCdf`.
- `MeasureTheory.Measure.exists_null_frontier_partition_tree`: nested countable Borel partition trees with null boundaries and exponentially shrinking closure diameters on separable metric spaces.
- `MeasureTheory.ProbabilityMeasure.exists_measurable_ae_tendsto_of_tendsto`, `MeasureTheory.TendstoInDistribution.exists_identDistrib_ae_tendsto`: Skorokhod's representation theorem on general Polish Borel spaces.
- `ProbabilityTheory.tendstoInDistribution_altRademacher_not_ae_tendsto_and_skorokhod`, `ProbabilityTheory.exists_tendstoInDistribution_not_ae_tendsto_and_skorokhod`, `ProbabilityTheory.not_exists_ae_tendsto_coupling_of_alternating_dirac`: counterexamples showing that changing the probability space can be necessary and that weak convergence cannot be omitted.

**Literature-linked results**

- *theorem, exact match* — Quantile-inverse and hierarchical partition-tree constructions of almost-surely convergent couplings on Polish spaces for weakly convergent laws. (12 declarations; Skorokhod 1956; Blackwell & Dubins 1983)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*; [Blackwell & Dubins 1983](https://doi.org/10.1090/s0002-9939-1983-0718998-0), *An Extension of Skorohod's Almost Sure Representation Theorem*


### Multivariate Torus Fourier Criteria and High-Dispersion Equidistribution

`PaperLib.Probability.WeakConvergence.TorusEquidistribution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/WeakConvergence/TorusEquidistribution.lean) · 59 public theorems · 5 definitions · 1,196 lines

Flags: 1 formalization caveat

This module develops Fourier weak-convergence criteria on the multivariate unit additive torus `UnitAddTorus d`, the almost-everywhere continuous box-chart pushforward to half-open boxes `[0, p)^d`, and high-dispersion random-scaling equidistribution theorems (Engel; Billingsley) for real random variables whose characteristic functions vanish at infinity:

1. **Multivariate torus Haar probability and Fourier weak convergence**: the product Haar probability measure `ProbabilityTheory.unitTorusHaar` on `UnitAddTorus d` (`[Fintype d]`), its Fourier monomial moments `ProbabilityTheory.integral_mFourier_unitTorusHaar`, the Stone– Weierstrass characterization `MeasureTheory.ProbabilityMeasure.tendsto_iff_forall_integral_mFourier_tendsto` of weak convergence along arbitrary filters via `UnitAddTorus.mFourier`, convergence to Haar probability `MeasureTheory.ProbabilityMeasure.tendsto_unitTorusHaar_iff`, and moment uniqueness `MeasureTheory.ProbabilityMeasure.ext_of_forall_integral_mFourier_eq`.
2. **Positive-period modular reduction and torus-to-box chart transport**: the positive-period fractional-part reduction `Real.modPos p x = p * Int.fract (x / p)` on `[0, p)`, the measurable box chart `ProbabilityTheory.unitTorusToBox` mapping `UnitAddTorus d` onto `[0, p)^d`, the pushforward uniform box law `ProbabilityTheory.uniformBoxProbabilityMeasure`, pushforward identification `(unitTorusHaar d).map (unitTorusToBox d p) = Measure.pi (fun _ ↦ uniformMeasure 0 p)`, seam discontinuity locus control and `unitTorusHaar d`-almost-everywhere continuity, weak-limit pushforward along arbitrary filters (`ProbabilityMeasure.tendsto_map_unitTorusToBox`), and Weyl's criterion in distribution on `[0, p)^d` and `[0, 1)^d`.
3. **Vanishing characteristic functions and high-dispersion random scaling**: equivalence between `cocompact ℝ`, `comap abs atTop`, and `atTop`/`atBot` decay of `charFun μ`; Riemann–Lebesgue vanishing for `HasPDF` laws and nonnegative normalized `SchwartzMap ℝ ℝ` densities; and the multivariate random-scaling equidistribution theorem showing that `fun ω i ↦ Real.modPos p (x₀ t i + g i t * X ω)` (and `Int.fract (x₀ t i + g i t * X ω)`) converges in distribution to `(uniformMeasure 0 p)^d` whenever `charFun (P.map X) → 0` at infinity and `|∑ i, (m i : ℝ) * g i t| → ∞` for every nonzero integer frequency `m : d → ℤ`.
4. **Domain-authentic positive and hypothesis-sharpness witnesses**: planar equidistribution of `(Int.fract (t * x), Int.fract (t ^ 2 * x))` and `(Int.fract (t * x), Int.fract (√2 * t * x))` under standard Gaussian and normalized Gaussian Schwartz laws, failure for degenerate `X = 0` (necessity of vanishing characteristic function), and failure for collinear scaling `(t, t)` supported on the diagonal of `ℝ²` for every random variable `X` (necessity of frequency divergence).

**Main declarations**

- `ProbabilityTheory.unitTorusHaar`, `ProbabilityTheory.integral_mFourier_unitTorusHaar`: canonical Haar probability measure on `UnitAddTorus d` and its Fourier monomial integrals.
- `MeasureTheory.ProbabilityMeasure.tendsto_iff_forall_integral_mFourier_tendsto`, `MeasureTheory.ProbabilityMeasure.tendsto_unitTorusHaar_iff`, `MeasureTheory.ProbabilityMeasure.ext_of_forall_integral_mFourier_eq`: multivariate torus Fourier weak-convergence criterion and uniqueness.
- `Real.modPos`, `ProbabilityTheory.unitTorusToBox`, `ProbabilityTheory.uniformBoxProbabilityMeasure`, `ProbabilityTheory.map_unitTorusToBox_unitTorusHaar`, `ProbabilityTheory.ae_continuousAt_unitTorusToBox`, `MeasureTheory.ProbabilityMeasure.tendsto_map_unitTorusToBox`, `ProbabilityTheory.tendsto_modPos_of_weyl`, `ProbabilityTheory.tendstoInDistribution_modPos_of_weyl`, `ProbabilityTheory.tendsto_fract_of_weyl`, `ProbabilityTheory.tendstoInDistribution_fract_of_weyl`: modular reduction on `[0, p)`, torus-to-box chart pushforward, and Weyl's criterion in distribution.
- `ProbabilityTheory.tendsto_charFun_cocompact_iff_comap_abs`, `ProbabilityTheory.tendsto_charFun_cocompact_iff_atBot_and_atTop`, `ProbabilityTheory.tendsto_charFun_cocompact_of_hasPDF`, `ProbabilityTheory.isProbabilityMeasure_withDensity_schwartz`, `ProbabilityTheory.tendsto_charFun_withDensity_schwartz_cocompact`, `ProbabilityTheory.tendsto_modPos_add_mul_of_tendsto_charFun_zero`, `ProbabilityTheory.tendstoInDistribution_modPos_add_mul_of_tendsto_charFun_zero`, `ProbabilityTheory.tendsto_fract_add_mul_of_tendsto_charFun_zero`, `ProbabilityTheory.tendstoInDistribution_fract_add_mul_of_tendsto_charFun_zero`, `ProbabilityTheory.tendstoInDistribution_fract_add_mul_atTop_of_hasPDF`: Riemann–Lebesgue vanishing for `HasPDF` and Schwartz densities, and high-dispersion random-scaling equidistribution.
- `ProbabilityTheory.tendstoInDistribution_fract_gaussian_linear_sq`, `ProbabilityTheory.tendstoInDistribution_fract_gaussian_irrational_pair`, `ProbabilityTheory.schwartzGaussianPDF`, `ProbabilityTheory.tendstoInDistribution_fract_schwartzGaussian_linear_sq`, `ProbabilityTheory.not_tendsto_fract_mul_zero_uniformMeasure`, `ProbabilityTheory.not_tendsto_fract_diagonal_pi_uniformMeasure`: positive Gaussian/Schwartz witnesses and sharpness counterexamples.

**Literature-linked results**

- *theorem, close match* — Haar measure on the d-dimensional unit torus, multidimensional Weyl exponential-sum equidistribution criterion, Kronecker irrational rotations, and Riemann-sum equidistribution consequences. (60 declarations; Kiss & Tichy 1987; Niven 1961)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Bogachev 2018](https://doi.org/10.1090/surv/234), *Weak Convergence of Measures*; [Kiss & Tichy 1987](https://doi.org/10.3792/pjaa.63.205), *On uniform distribution of sequences*; [Niven 1961](https://doi.org/10.1090/s0002-9947-1961-0120214-8), *Uniform Distribution of Sequences of Integers*


### Varadarajan's Theorem on Finite-Dimensional Real Normed Spaces

`PaperLib.Probability.WeakConvergence.Varadarajan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/WeakConvergence/Varadarajan.lean) · 10 public theorems · 1 definitions · 555 lines

This module establishes Varadarajan's theorem on the almost-sure weak convergence of empirical probability measures for pairwise independent, identically distributed random vectors, first on `EuclideanSpace ℝ (Fin d)` (`d ≥ 0`) and then on arbitrary finite-dimensional real normed Borel spaces:

1. **Euclidean Varadarajan theorem**: for any pairwise independent sequence `X : ℕ → Ω → EuclideanSpace ℝ (Fin d)` of almost-everywhere measurable (in particular, measurable) random vectors with common law `P`, the empirical measures `TauCeti.Probability.empiricalMeasure (fun i ↦ X i ω) n` converge weakly to `P.toProbabilityMeasure` for `μ`-almost every `ω`. The proof applies Etemadi's strong law of large numbers (`ProbabilityTheory.strong_law_ae`) to the orthant indicators `1_{lowerOrthant q}` over the countable rational coordinate grid `ℚ ^ d`, takes the countable almost-sure intersection, and concludes via the dense-grid multivariate Helly–Bray criterion (`MeasureTheory.ProbabilityMeasure.tendsto_of_tendsto_multivariateCdf_of_forall_dense`).
2. **Transfer to finite-dimensional real normed Borel spaces and product spaces**: via a continuous linear equivalence `E ≃L[ℝ] EuclideanSpace ℝ (Fin (Module.finrank ℝ E))`, pushforward continuity of `ProbabilityMeasure.map`, and pushforward compatibility of `TauCeti.Probability.empiricalMeasure`, the theorem extends to any finite-dimensional real normed Borel space `E`, and specializes to the canonical coordinate process on `(ℕ → E, Measure.infinitePi fun _ ↦ P)`.
3. **Examples and necessity of hypotheses**: concrete planar examples on `EuclideanSpace ℝ (Fin 2)` (both a two-point symmetric distribution and an atomless distribution pushed forward from Lebesgue measure on `(0, 1)`), together with explicit counterexamples showing that neither identical distribution nor pairwise independence can be omitted.

**Main declarations**

- `ProbabilityTheory.ae_tendsto_empiricalMeasure_euclideanSpace_of_aemeasurable`, `ProbabilityTheory.ae_tendsto_empiricalMeasure_euclideanSpace`: almost-sure weak convergence of empirical probability measures on `EuclideanSpace ℝ (Fin d)` for pairwise independent identically distributed random vectors.
- `ProbabilityTheory.ae_tendsto_empiricalMeasure_of_finiteDimensional_of_aemeasurable`, `ProbabilityTheory.ae_tendsto_empiricalMeasure_of_finiteDimensional`: transfer of Varadarajan's theorem to arbitrary finite-dimensional real normed Borel spaces `E`.
- `ProbabilityTheory.ae_tendsto_empiricalMeasure_infinitePi`: canonical product-space specialization on `(ℕ → E, Measure.infinitePi fun _ ↦ P)` for the coordinate projections `fun i ω ↦ ω i`.
- `ProbabilityTheory.exists_nontrivial_ae_tendsto_empiricalMeasure_planar`, `ProbabilityTheory.exists_atomless_ae_tendsto_empiricalMeasure_planar`: non-Dirac and atomless examples on `EuclideanSpace ℝ (Fin 2)`.
- `ProbabilityTheory.not_tendsto_empiricalMeasure_alternating_planar`, `ProbabilityTheory.exists_pairwise_indep_not_tendsto_empiricalMeasure_planar`, `ProbabilityTheory.exists_identDistrib_not_ae_tendsto_empiricalMeasure_planar`: counterexamples showing necessity of both identical distribution and pairwise independence.

**Literature-linked results**

- *theorem, close match* — Almost-sure weak convergence of empirical measures for independent identically distributed sequences on Euclidean and countable-product spaces, with pairwise-independent counterexamples. (10 declarations; Ranga Rao 1962; Prokhorov 1956)

**Sources**: [Dudley 2002](https://doi.org/10.1017/cbo9780511755347), *Real Analysis and Probability*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Ranga Rao 1962](https://doi.org/10.1214/aoms/1177704588), *Relations between Weak and Uniform Convergence of Measures with Applications*; [Prokhorov 1956](https://doi.org/10.1137/1101016), *Convergence of Random Processes and Limit Theorems in Probability Theory*


