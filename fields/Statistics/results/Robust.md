# Robust

Area `PaperLib.Statistics.Robust` of DeepMind's PaperLib: 22 modules, 911 public theorems, 145 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BreakdownPoint` | 26 | Finite-Sample and Asymptotic Replacement Breakdown Points |
| `Contamination` | 63 | Huber Contamination Neighborhoods, Measure Trimming Sets, and Total Variation Overlap |
| `CovarianceTrimming` | 19 | Bounded-Covariance Resilience and Spectral Subset Trimming in Euclidean Space |
| `FiniteHypothesisSelection` | 21 | Improper 2-Robust Finite-Class Hypothesis Selection via Cell Projection |
| `FiniteSampleBreakdown` | 21 | Finite-Sample Hamming Neighborhoods and Breakdown Points of Point Estimators |
| `GeometricMedian` | 58 | Geometric Median Robustness, Hilbert-Space Existence, and Finite-Sample Breakdown |
| `GeometricMedianExt` | 45 | Geometric Median in Normed and Hilbert Spaces, Breakdown Point, and Concentration |
| `HardThresholding` | 52 | Subset Strong Convexity, Smoothness, and Hard-Thresholding Robust Regression |
| `HuberLoss` | 54 | Adaptive Huber Loss, Conditional Moment Bounds, and Penalized M-Estimation |
| `LinearRegression` | 35 | Robust Linear Regression, Square-Root Lasso, and Holder Dual Adversarial Risk |
| `MedianTrimmedMean` | 26 | Median-Anchored Nearest-Neighbor Trimmed Mean and Breakdown Bounds |
| `Qualitative` | 60 | Qualitative, Asymptotic, and Finite-Sample Robustness of Estimators |
| `QuantileHuber` | 96 | Asymmetric Huber Quantile Regression, Quantile Optimality, and Wasserstein Projection |
| `RenyiPseudodistance` | 44 | Minimum Rényi Pseudodistance Estimators: Criterion, Equations, and Sandwich Simplification |
| `ScatterLoss` | 63 | Scatter M-Estimation Loss Functions, Weight Bounds, and Parametric Limits |
| `ScatterMEstimator` | 30 | Complex Scatter Matrix M-Estimators and Hermitian Matrix Calculus |
| `TrimmedMean` | 41 | Symmetrically Trimmed Mean and Coordinate-Wise Trimmed Mean |
| `TrimmedMean/Basic` | 59 | Univariate Trimmed Mean: Estimators, Equivariance, and Deterministic Robustness |
| `TrimmedMean/Concentration` | 5 | Univariate Trimmed Mean: High-Probability Concentration and Breakdown |
| `TrimmedMean/QuantileBounds` | 9 | Univariate Trimmed Mean: Indicator Tail Bounds, Population Quantiles, and Clipped Means |
| `UniformTrimming` | 53 | Set-Level Kolmogorov Distances, Uniform Trimming Classes, and Quantile Composition Isometry |
| `YatracosSelection` | 31 | Measurable Yatracos Hypothesis Selection on Countably Generated Spaces |

### Finite-Sample and Asymptotic Replacement Breakdown Points

`PaperLib.Statistics.Robust.BreakdownPoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Robust/BreakdownPoint.lean) · 26 public theorems · 7 definitions · 481 lines

Flags: 2 formalization caveats

This module formalizes finite-sample and asymptotic replacement breakdown points (Huber 1984; Lopuhaä and Rousseeuw 1991) for real-valued estimators `est : (ι → ℝ) → ℝ` under standard Lean axioms:

1. **Coordinate replacement and breakdown counts**: `PaperLib.Statistics.Robust.replaceSubvec` replaces coordinates of a baseline vector `y₀ : ι → α` on an index subset `I : Finset ι` by arbitrary values `δ : ι → α`. `PaperLib.Statistics.Robust.IsBreakdownCount` characterizes corruption counts `k` (`1 ≤ k ≤ Fintype.card ι`) at which there exists a `k`-subset `I` whose replacement drives `|est (replaceSubvec y₀ I δ)|` unbounded above, and `PaperLib.Statistics.Robust.IsBreakdownCount.mono` establishes monotonicity in `k`.
2. **Finite-sample and asymptotic breakdown points**: `PaperLib.Statistics.Robust.finiteSampleBreakdownPoint` defines the finite-sample breakdown point as `(Nat.find h : ℝ) / Fintype.card ι` when a breakdown count exists and `1` otherwise, lying in `[0, 1]`. `PaperLib.Statistics.Robust.HasAsympBreakdownPoint` and `PaperLib.Statistics.Robust.asympBreakdownPoint` capture the large-sample limit along `Filter.atTop` for sequences of estimators on `Fin N → ℝ`.
3. **Coordinate projections, difference-in-means, and constant estimators**: Any coordinate projection `fun y ↦ y i₀` breaks down at `k = 1` with finite-sample breakdown point `(Fintype.card ι : ℝ)⁻¹`. On the fixed-size binary set `PaperLib.Statistics.Robust.binarySumSet N m` with `1 ≤ m < N`, the difference-in-means estimator `fun y ↦ PaperLib.Statistics.Robust.diffInMeans y z` breaks down at `k = 1`, yielding finite-sample breakdown point `(N : ℝ)⁻¹` and asymptotic breakdown point `0`, in contrast to constant estimators whose finite-sample and asymptotic breakdown points equal `1`.

**Main declarations**

- `PaperLib.Statistics.Robust.replaceSubvec`, `PaperLib.Statistics.Robust.replaceSubvec_apply`, `PaperLib.Statistics.Robust.replaceSubvec_of_mem`, `PaperLib.Statistics.Robust.replaceSubvec_of_notMem`.
- `PaperLib.Statistics.Robust.IsBreakdownCount`, `PaperLib.Statistics.Robust.isBreakdownCount_iff`, `PaperLib.Statistics.Robust.IsBreakdownCount.mono`.
- `PaperLib.Statistics.Robust.finiteSampleBreakdownPoint`, `PaperLib.Statistics.Robust.finiteSampleBreakdownPoint_eq_of_natFind`, `PaperLib.Statistics.Robust.finiteSampleBreakdownPoint_eq_div_of_min`, `PaperLib.Statistics.Robust.finiteSampleBreakdownPoint_eq_one_of_not_exists`, `PaperLib.Statistics.Robust.finiteSampleBreakdownPoint_nonneg`, `PaperLib.Statistics.Robust.finiteSampleBreakdownPoint_le_one`, `PaperLib.Statistics.Robust.finiteSampleBreakdownPoint_le_of_isBreakdownCount`, `PaperLib.Statistics.Robust.isBreakdownCount_eval_one`, `PaperLib.Statistics.Robust.finiteSampleBreakdownPoint_eval_eq_inv`.
- `PaperLib.Statistics.Robust.HasAsympBreakdownPoint`, `PaperLib.Statistics.Robust.hasAsympBreakdownPoint_iff`, `PaperLib.Statistics.Robust.asympBreakdownPoint`, `PaperLib.Statistics.Robust.asympBreakdownPoint_def`, `PaperLib.Statistics.Robust.asympBreakdownPoint_eq_of_has`.
- `PaperLib.Statistics.Robust.binarySumSet`, `PaperLib.Statistics.Robust.mem_binarySumSet_iff`, `PaperLib.Statistics.Robust.binarySumSet_nonempty`, `PaperLib.Statistics.Robust.diffInMeans`, `PaperLib.Statistics.Robust.diffInMeans_apply`, `PaperLib.Statistics.Robust.isBreakdownCount_diffInMeans_one`, `PaperLib.Statistics.Robust.finiteSampleBreakdownPoint_diffInMeans_eq_inv`, `PaperLib.Statistics.Robust.hasAsympBreakdownPoint_diffInMeans_zero`, `PaperLib.Statistics.Robust.asympBreakdownPoint_diffInMeans_zero`, `PaperLib.Statistics.Robust.finiteSampleBreakdownPoint_const_eq_one`, `PaperLib.Statistics.Robust.hasAsympBreakdownPoint_const`, `PaperLib.Statistics.Robust.asympBreakdownPoint_const`.

**Sources**: [Huber 1984](https://doi.org/10.1214/aos/1176346396), *Finite Sample Breakdown of M- and P-Estimators*; [Lopuhaä & Rousseeuw 1991](https://doi.org/10.1214/aos/1176347978), *Breakdown Points of Affine Equivariant Estimators of Multivariate Location and Covariance Matrices*; [Hampel, Ronchetti, Rousseeuw & Stahel 2005](https://doi.org/10.1002/9781118186435), *Robust Statistics: The Approach Based on Influence Functions*; [Huber & Ronchetti 2009](https://doi.org/10.1002/9780470434697), *Robust Statistics*


### Huber Contamination Neighborhoods, Measure Trimming Sets, and Total Variation Overlap

`PaperLib.Statistics.Robust.Contamination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Robust/Contamination.lean) · 63 public theorems · 6 definitions · 960 lines

This module develops Huber's $\alpha$-contamination neighborhoods $\mathcal{V}_\alpha(P_0)$, the dual $\alpha$-trimming sets $R_\alpha(P)$ on general measurable spaces, their total variation overlap characterization on Mathlib's `MeasureTheory.tvDist`, and their cumulative distribution function counterparts on `ℝ` built directly on `ProbabilityTheory.IsCdf`:

1. **Huber $\alpha$-contamination neighborhoods**: `ProbabilityTheory.contaminationNeighborhood`, probability inheritance, reflexivity, zero-measure exclusion, $\alpha = 0$ reduction, monotonicity, convex combination closure, and `[Nontrivial]` witnesses on `ℝ`.
2. **$\alpha$-trimming sets $R_\alpha(P)$**: setwise domination (`ProbabilityTheory.measureTrimmingSet`), Radon–Nikodym (`ProbabilityTheory.IsMeasureTrimmingRN`), and down-weighting (`ProbabilityTheory.IsMeasureTrimmingWeight`), with full three-way equivalence, set equalities, $\alpha = 0$ reduction, monotonicity, convex combination closure, and witnesses on `ℝ`.
3. **Huber–trimming duality and total variation overlap**: $P \in \mathcal{V}_\alpha(P_0) \iff P_0 \in R_\alpha(P)$, four-way `List.TFAE`, and `tvDist P Q ≤ 2 * α` (Mathlib normalization `tvDist P Q = 2 * sup_A |P A - Q A|`) characterized by overlapping contamination neighborhoods and nonemptiness of $R_\alpha(P) \cap R_\alpha(Q)$.
4. **CDF-level contamination and domination sets**: `ProbabilityTheory.cdfContaminationNeighborhood` and `ProbabilityTheory.cdfDominationSet` on `ProbabilityTheory.IsCdf`, `ProbabilityTheory.IsCdf.comb`, convexity, monotonicity, measure-to-CDF correspondences, CDF Huber–domination duality, and `[Nontrivial]` witnesses.

**Main declarations**

- `ProbabilityTheory.contaminationNeighborhood`, `ProbabilityTheory.contaminationNeighborhood_zero`, `ProbabilityTheory.contaminationNeighborhood_mono`, `ProbabilityTheory.mem_contaminationNeighborhood_smul_add_smul`: Huber's $\alpha$-contamination neighborhoods on general measurable spaces.
- `ProbabilityTheory.measureTrimmingSet`, `ProbabilityTheory.IsMeasureTrimmingRN`, `ProbabilityTheory.IsMeasureTrimmingWeight`, `ProbabilityTheory.tfae_mem_measureTrimmingSet`, `ProbabilityTheory.measureTrimmingSet_zero`, `ProbabilityTheory.measureTrimmingSet_mono`, `ProbabilityTheory.mem_measureTrimmingSet_smul_add_smul`: setwise, Radon–Nikodym, and down-weighting characterizations of $\alpha$-trimming sets.
- `ProbabilityTheory.mem_contaminationNeighborhood_iff_mem_measureTrimmingSet`, `ProbabilityTheory.tfae_mem_contaminationNeighborhood_and_trimming`, `ProbabilityTheory.tvDist_le_of_mem_contaminationNeighborhood`, `ProbabilityTheory.tvDist_le_of_mem_contaminationNeighborhood_of_mem`, `ProbabilityTheory.tvDist_le_iff_exists_mem_contaminationNeighborhood`, `ProbabilityTheory.tvDist_le_iff_nonempty_inter_measureTrimmingSet`: Huber–trimming duality and total variation overlap characterization.
- `ProbabilityTheory.cdfContaminationNeighborhood`, `ProbabilityTheory.cdfDominationSet`, `ProbabilityTheory.IsCdf.comb`, `ProbabilityTheory.convex_cdfContaminationNeighborhood`, `ProbabilityTheory.mem_contaminationNeighborhood_iff_cdf_mem_cdfContaminationNeighborhood`, `ProbabilityTheory.mem_cdfDominationSet_iff_mem_cdfContaminationNeighborhood`, `ProbabilityTheory.mem_measureTrimmingSet_iff_cdf_mem_cdfDominationSet`, `ProbabilityTheory.image_cdf_measureTrimmingSet_eq_cdfDominationSet`: CDF-level contamination, domination, and measure-to-CDF correspondence.

**Sources**: [Huber 1964](https://doi.org/10.1214/aoms/1177703732), *Robust Estimation of a Location Parameter*; [Tukey 1960](https://openalex.org/W3044681081), *A survey of sampling from contaminated distributions*; [Huber 1981](https://doi.org/10.1002/0471725250), *Robust Statistics*; [Huber & Ronchetti 2009](https://doi.org/10.1002/9780470434697), *Robust Statistics*


### Bounded-Covariance Resilience and Spectral Subset Trimming in Euclidean Space

`PaperLib.Statistics.Robust.CovarianceTrimming` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Robust/CovarianceTrimming.lean) · 19 public theorems · 6 definitions · 741 lines

Flags: 1 formalization caveat

This module develops finite-sample empirical covariance matrices, directional variance bounds via top eigenvalues, subset-resilience inequalities, and deterministic dimension-free robust mean estimation under bounded second-moment / spectral covariance assumptions on `EuclideanSpace ℝ (Fin d)`:

1. **Subset means and empirical covariance matrices**: `ProbabilityTheory.subsetVecMean r S` computes `(1 / S.card) • ∑ i ∈ S, r i` over a subset `S : Finset (Fin N)` of vectors `r : Fin N → EuclideanSpace ℝ (Fin d)`, satisfying exact centering `∑ i ∈ S, (r i - subsetVecMean r S) = 0` for nonempty `S` (`ProbabilityTheory.sum_sub_subsetVecMean_eq_zero`). Its empirical covariance matrix `ProbabilityTheory.empCovMatrix r S` is real symmetric (`ProbabilityTheory.isHermitian_empCovMatrix`) and positive semidefinite (`ProbabilityTheory.posSemidef_empCovMatrix`), with quadratic form `⟪v, (empCovMatrix r S).toEuclideanLin v⟫_ℝ = (1 / S.card) * ∑ i ∈ S, ⟪r i - μ_S, v⟫_ℝ ^ 2` (`ProbabilityTheory.inner_toEuclideanLin_empCovMatrix`).
2. **Spectral covariance bounds and resilience**: For `0 < d`, bounding the largest eigenvalue `λ_max(empCovMatrix r S) ≤ σ ^ 2` is equivalent to the directional variance bound `(1 / S.card) * ∑ i ∈ S, ⟪r i - μ_S, v⟫_ℝ ^ 2 ≤ σ ^ 2 * ‖v‖ ^ 2` (`ProbabilityTheory.avg_inner_sq_le_of_eigenvalues₀_zero_le`, `ProbabilityTheory.eigenvalues₀_zero_empCovMatrix_le_of_forall_inner_le`), and holds automatically with `σ = R₀` whenever every `i ∈ S` satisfies `‖r i - μ_S‖ ≤ R₀` (`ProbabilityTheory.eigenvalues₀_zero_empCovMatrix_le_of_norm_sub_le`). By Cauchy–Schwarz, any nonempty subset `T ⊆ S` obeys the resilience bound `‖μ_T - μ_S‖ ≤ (√((S \ T).card * S.card) / T.card) * σ` (`ProbabilityTheory.norm_subsetVecMean_sub_subsetVecMean_le`).
3. **Dimension-free bounded-covariance robust mean estimation**: `ProbabilityTheory.covTrimmedSubset r α` selects a nonempty subset `S` of size at least `(1 - α) * N` minimizing `λ_max(empCovMatrix r S)` (requiring no knowledge of the clean subset `H`), and `ProbabilityTheory.covTrimmedMean r α` outputs `subsetVecMean r (covTrimmedSubset r α)`. Whenever `0 ≤ α < 1 / 2`, `H` has size at least `(1 - α) * N`, and `λ_max(empCovMatrix r H) ≤ σ ^ 2`, we obtain the dimension-free bound `‖covTrimmedMean r α - subsetVecMean r H‖ ≤ (2 * √α / (1 - 2 * α)) * σ` (`ProbabilityTheory.norm_covTrimmedMean_sub_mean_le`), specializing for `0 ≤ α < 1 / 4` to `4 * σ * √α` (`ProbabilityTheory.norm_covTrimmedMean_sub_mean_le_four`).
4. **Non-vacuity and `α = 1 / 2` breakdown sharpness**: `ProbabilityTheory.covTrimmedMean_witness` exhibits explicit recovery on a `Fin 5` sample in `EuclideanSpace ℝ (Fin 2)`, while `ProbabilityTheory.covTrimmedMean_sharpness_half` shows that no estimator oblivious to `H` can guarantee finite error at `α = 1 / 2` even when `σ = 0`.

**Main declarations**

- `ProbabilityTheory.subsetVecMean`, `ProbabilityTheory.subsetVecMean_def`, `ProbabilityTheory.subsetVecMean_empty`, `ProbabilityTheory.sum_sub_subsetVecMean_eq_zero`, `ProbabilityTheory.norm_subsetVecMean_sub_le_of_mem_le`: subset empirical mean and centering.
- `ProbabilityTheory.empCovMatrix`, `ProbabilityTheory.empCovMatrix_def`, `ProbabilityTheory.empCovMatrix_apply`, `ProbabilityTheory.isHermitian_empCovMatrix`, `ProbabilityTheory.posSemidef_empCovMatrix`, `ProbabilityTheory.inner_toEuclideanLin_empCovMatrix`: empirical covariance matrix and Rayleigh quadratic form identity.
- `ProbabilityTheory.avg_inner_sq_le_of_eigenvalues₀_zero_le`, `ProbabilityTheory.eigenvalues₀_zero_empCovMatrix_le_of_forall_inner_le`, `ProbabilityTheory.eigenvalues₀_zero_empCovMatrix_le_of_norm_sub_le`, `ProbabilityTheory.norm_subsetVecMean_sub_subsetVecMean_le`: spectral variance and resilience inequalities.
- `ProbabilityTheory.covTrimmedSubset`, `ProbabilityTheory.covTrimmedSubset_def`, `ProbabilityTheory.covTrimmedMean`, `ProbabilityTheory.covTrimmedMean_def`, `ProbabilityTheory.norm_covTrimmedMean_sub_mean_le`, `ProbabilityTheory.norm_covTrimmedMean_sub_mean_le_four`: deterministic spectral-variance trimmed mean and dimension-free `O(σ √α)` error bounds.
- `ProbabilityTheory.covTrimmedMean_witness`, `ProbabilityTheory.covTrimmedMean_sharpness_half`: non-vacuity witness and `α = 1 / 2` breakdown sharpness.

**Sources**: [Steinhardt, Charikar & Valiant 2018](https://arxiv.org/abs/1703.04940), *Resilience: A Criterion for Learning in the Presence of Arbitrary Outliers*; [Diakonikolas & Kane 2019](https://arxiv.org/abs/1911.05911), *Recent Advances in Algorithmic High-Dimensional Robust Statistics*; [Diakonikolas & Kane 2023](https://doi.org/10.1017/9781108943161), *Algorithmic High-Dimensional Robust Statistics*


### Improper 2-Robust Finite-Class Hypothesis Selection via Cell Projection

`PaperLib.Statistics.Robust.FiniteHypothesisSelection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Robust/FiniteHypothesisSelection.lean) · 21 public theorems · 9 definitions · 1,112 lines

Flags: 1 formalization caveat

This module constructs and analyzes an improper $2$-robust finite-class distribution selector `ProbabilityTheory.improperCellSelect` on arbitrary countably generated measurable spaces `(X : Type*) [MeasurableSpace X] [CountablyGenerated X]` with full joint Giry measurability in both the candidate family `H : Fin m → ProbabilityMeasure X` and the sample `S : Fin n → X`:

1. **Jointly measurable Radon–Nikodym weights**: Uses `ProbabilityTheory.Kernel.density` relative to the mixture measure `∑ j, (H j : Measure X)` to define `ProbabilityTheory.cellDensityWeight` in `[0, 1]`, jointly measurable on `(Fin m → ProbabilityMeasure X) × X` and satisfying `∫ x in A, cellDensityWeight H i x ∂(∑ j, (H j : Measure X)) = (H i : Measure X).real A`.
2. **Quantized density cells and conditional cell measures**: Partitions `X` into `N_grid^m` jointly measurable cells `densityCellIdx N_grid H x = c` (`c : Fin m → Fin N_grid`) and builds the measurable cell-conditioned measure `ProbabilityTheory.cellProjectMeasure`.
3. **Improper 2-robust selector**: Defines `ProbabilityTheory.improperCellSelect` by weighting the cell-conditioned measures with empirical cell event frequencies (`ProbabilityTheory.sampleEventFreq`), proves joint Giry measurability (`ProbabilityTheory.measurable_improperCellSelect`), the deterministic $2$-robustness bound in normalized total variation `(1 / 2 : ℝ) * MeasureTheory.tvDist` (`ProbabilityTheory.half_tvDist_improperCellSelect_le_of_l1`), and the high-probability sample complexity theorem via Weissman's $\ell_1$ concentration inequality (`ProbabilityTheory.improperCellSelect_tvDist_confidence`).
4. **Non-vacuity and sharpness witnesses**: Concrete Boolean witnesses verifying all $2$-robust selection guarantees and illustrating strictness of the $n = 0$ boundary fallback.

**Main declarations**

- `ProbabilityTheory.cellDensityWeight`, `ProbabilityTheory.cellDensityWeight_nonneg`, `ProbabilityTheory.cellDensityWeight_le_one`, `ProbabilityTheory.measurable_cellDensityWeight`, `ProbabilityTheory.setIntegral_cellDensityWeight`, `ProbabilityTheory.setLIntegral_cellDensityWeight`: jointly measurable bounded candidate densities.
- `ProbabilityTheory.densityCellIdx`, `ProbabilityTheory.densityCellIdx_def`, `ProbabilityTheory.measurableSet_densityCellIdx_eq`, `ProbabilityTheory.densityCellIdx_bounds`, `ProbabilityTheory.cellProjectMeasure`, `ProbabilityTheory.cellProjectMeasure_apply`, `ProbabilityTheory.measurable_cellProjectMeasure`: quantized cell partition and measurable projections.
- `ProbabilityTheory.improperCellSelect`, `ProbabilityTheory.improperCellSelect_zero`, `ProbabilityTheory.improperCellSelect_apply`, `ProbabilityTheory.measurable_improperCellSelect`, `ProbabilityTheory.half_tvDist_improperCellSelect_le_of_l1`, `ProbabilityTheory.improperCellGridSize`, `ProbabilityTheory.improperCellSampleComplexity`, `ProbabilityTheory.improperCellSampleComplexity_pos`, `ProbabilityTheory.improperCellSelect_tvDist_confidence`: improper $2$-robust finite-class selection and sample complexity guarantee.
- `ProbabilityTheory.exists_nontrivial_improperCellSelect_witness`, `ProbabilityTheory.exists_improperCellSelect_sharpness`: non-vacuity and fallback sharpness witnesses.

**Sources**: [Yatracos 1985](https://doi.org/10.1214/aos/1176349553), *Rates of Convergence of Minimum Distance Estimators and Kolmogorov's Entropy*; [Devroye & Lugosi 2001](https://doi.org/10.1007/978-1-4613-0125-7), *Combinatorial Methods in Density Estimation*; [Diakonikolas & Kane 2023](https://doi.org/10.1017/9781108943161), *Algorithmic High-Dimensional Robust Statistics*


### Finite-Sample Hamming Neighborhoods and Breakdown Points of Point Estimators

`PaperLib.Statistics.Robust.FiniteSampleBreakdown` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Robust/FiniteSampleBreakdown.lean) · 21 public theorems · 6 definitions · 377 lines

Flags: 2 formalization caveats

This module develops the general finite-sample breakdown-point framework of Donoho and Huber (1983) for point estimators $T : \mathcal{X}^n \to E$ taking values in a pseudometric or normed space:

1. **Sample Hamming balls**: `ProbabilityTheory.sampleHammingBall` defines the neighborhood $\mathcal{B}_H(X, m)$ of size-$n$ datasets differing from $X : \mathrm{Fin}\ n \to \mathcal{X}$ in at most $m$ coordinates, together with reflexivity, monotonicity, and full-corruption characterization at $m \ge n$.
2. **Finite-sample breakdown counts and breakdown points**:
- `ProbabilityTheory.EstimatorBreaksAt`, `ProbabilityTheory.HasEstimatorBreakdown`, `ProbabilityTheory.estimatorBreakdownENat`, `ProbabilityTheory.estimatorBreakdownCount`, and `ProbabilityTheory.estimatorBreakdownPoint` ($\varepsilon^*(T, X) = m^* / n$).
- Monotonicity in the corruption budget, lower-bound criteria from bounded image diameters, and the minimal-count characterization of `estimatorBreakdownCount`.
3. **Donoho–Huber universal location breakdown upper bound**: `ProbabilityTheory.estimatorBreaksAt_half_ceil_of_translationEquivariant` and `ProbabilityTheory.estimatorBreakdownPoint_le_of_translationEquivariant` prove under standard Lean axioms that for every $n \ge 1$ and every translation-equivariant estimator $T(Y + c) = T(Y) + c$ on a nontrivial real normed space, corrupting $\lceil n / 2 \rceil = \lfloor (n + 1) / 2 \rfloor$ observations breaks $T$, so $\varepsilon^*(T, X) \le \lceil n / 2 \rceil / n$ (which equals $1 / 2$ whenever $n$ is even).
4. **Concrete sample-mean witness**: `ProbabilityTheory.estimatorBreakdownPoint_sampleMean` proves that the arithmetic sample mean on $\mathbb{R}$ breaks under a single corrupted observation ($\varepsilon^*(\bar{X}_n, X) = 1 / n$ for every $n \ge 1$).

**Main declarations**

- `ProbabilityTheory.sampleHammingBall`, `ProbabilityTheory.mem_sampleHammingBall_iff`, `ProbabilityTheory.mem_sampleHammingBall_iff_card`, `ProbabilityTheory.self_mem_sampleHammingBall`, `ProbabilityTheory.sampleHammingBall_mono`, `ProbabilityTheory.sampleHammingBall_eq_univ`.
- `ProbabilityTheory.EstimatorBreaksAt`, `ProbabilityTheory.HasEstimatorBreakdown`, `ProbabilityTheory.estimatorBreakdownENat`, `ProbabilityTheory.estimatorBreakdownCount`, `ProbabilityTheory.estimatorBreakdownPoint`.
- `ProbabilityTheory.estimatorBreaksAt_half_ceil_of_translationEquivariant`, `ProbabilityTheory.estimatorBreakdownCount_le_half_ceil_of_translationEquivariant`, `ProbabilityTheory.estimatorBreakdownPoint_le_of_translationEquivariant`, `ProbabilityTheory.estimatorBreakdownPoint_sampleMean`.

**Sources**: [Huber 1984](https://doi.org/10.1214/aos/1176346396), *Finite Sample Breakdown of M- and P-Estimators*; [Donoho & Gasko 1992](https://doi.org/10.1214/aos/1176348890), *Breakdown properties of location estimates based on halfspace depth and projected outlyingness*; [Lopuhaä & Rousseeuw 1991](https://doi.org/10.1214/aos/1176347978), *Breakdown Points of Affine Equivariant Estimators of Multivariate Location and Covariance Matrices*; [Huber & Ronchetti 2009](https://doi.org/10.1002/9780470434697), *Robust Statistics*; [Hampel, Ronchetti, Rousseeuw & Stahel 2005](https://doi.org/10.1002/9781118186435), *Robust Statistics: The Approach Based on Influence Functions*


### Geometric Median Robustness, Hilbert-Space Existence, and Finite-Sample Breakdown

`PaperLib.Statistics.Robust.GeometricMedian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Robust/GeometricMedian.lean) · 58 public theorems · 5 definitions · 822 lines

This module develops the variational, geometric, and finite-sample robustness theory of exact and approximate geometric medians for finite samples in pseudometric spaces, normed spaces, and real inner product spaces under standard Lean axioms:

1. **Unnormalized geometric median sum and approximate geometric medians**: `geometricMedianSum x y = ∑ i, dist y (x i)`, additive `ε`-approximate geometric medians `IsAddApproxGeometricMedian`, multiplicative `(1 + ε)`-approximate geometric medians `IsMulApproxGeometricMedian`, equivalence with `empiricalFrechetMedianSet` at `ε = 0`, reindexing, bijective-isometry, and translation equivariance, and conversion from multiplicative to additive slack against any exact median.
2. **Orthogonal projection contraction and existence in real inner product spaces**: Pythagorean contraction `geometricMedianSum_starProjection_le` onto any submodule with orthogonal projection containing the sample, strict contraction outside the submodule, localization of exact medians inside `Submodule.span ℝ (Set.range x)`, and unconditional existence `empiricalFrechetMedianSet_nonempty_of_innerProductSpace` in arbitrary (possibly infinite-dimensional and incomplete) real inner product spaces.
3. **Gross-corruption bounds for additive approximate geometric medians**: Linear and squared metric deviation bounds relative to any clean-subset anchor when fewer than half of the sample points are corrupted, together with normed-space specializations to the clean sample mean `(G.card : ℝ)⁻¹ • ∑ i ∈ G, x i` in both cardinality and corruption-ratio forms.
4. **Finite-sample replacement breakdown and sharpness witnesses**: Hamming corruption neighborhoods `hammingCorruptedWithin`, uniform replacement resilience `IsCorruptionResilientAt`, optimal `< 1 / 2` resilience for additive `ε`-approximate and exact geometric medians, majority-point capture and `≥ 1 / 2` breakdown (yielding the exact threshold `2 * m < Fintype.card ι` in nontrivial real inner product spaces), single-corruption sample-mean steering and `m = 1` breakdown of the sample mean, and `m = 1` breakdown of multiplicative `(1 + ε)`-approximate geometric medians for every `0 < ε`.

**Main declarations**

- `ProbabilityTheory.geometricMedianSum`, `ProbabilityTheory.IsAddApproxGeometricMedian`, `ProbabilityTheory.IsMulApproxGeometricMedian`, `ProbabilityTheory.IsMulApproxGeometricMedian.isAddApproxGeometricMedian`: unnormalized distance sum, additive and multiplicative approximate geometric medians, and slack conversion.
- `ProbabilityTheory.geometricMedianSum_starProjection_le`, `ProbabilityTheory.geometricMedianSum_starProjection_lt`, `ProbabilityTheory.mem_submodule_of_mem_empiricalFrechetMedianSet`, `ProbabilityTheory.empiricalFrechetMedianSet_nonempty_of_innerProductSpace`: orthogonal projection contraction, subspace localization, and existence in real inner product spaces.
- `ProbabilityTheory.IsAddApproxGeometricMedian.card_sub_mul_dist_le`, `ProbabilityTheory.IsAddApproxGeometricMedian.dist_sq_le_of_corrupt_lt_good`, `ProbabilityTheory.IsAddApproxGeometricMedian.norm_sub_cleanMean_sq_le`, `ProbabilityTheory.IsAddApproxGeometricMedian.norm_sub_cleanMean_sq_le_of_div`: linear, squared, and clean-mean gross-corruption bounds.
- `ProbabilityTheory.hammingCorruptedWithin`, `ProbabilityTheory.IsCorruptionResilientAt`, `ProbabilityTheory.isCorruptionResilientAt_isAddApproxGeometricMedian`, `ProbabilityTheory.isCorruptionResilientAt_empiricalFrechetMedianSet_iff`, `ProbabilityTheory.not_isCorruptionResilientAt_sampleMean`, `ProbabilityTheory.not_isCorruptionResilientAt_isMulApproxGeometricMedian_zero`: replacement breakdown theory and sharpness witnesses.

**Sources**: [Minsker 2015](https://doi.org/10.3150/14-bej645), *Geometric median and robust estimation in Banach spaces*; [Haldane 1948](https://doi.org/10.1093/biomet/35.3-4.414), *Note on the Median of a Multivariate Distribution*; [Lugosi & Mendelson 2019](https://doi.org/10.1007/s10208-019-09427-x), *Mean Estimation and Regression Under Heavy-Tailed Distributions: A Survey*; [Diakonikolas & Kane 2023](https://doi.org/10.1017/9781108943161), *Algorithmic High-Dimensional Robust Statistics*; [Huber & Ronchetti 2009](https://doi.org/10.1002/9780470434697), *Robust Statistics*


### Geometric Median in Normed and Hilbert Spaces, Breakdown Point, and Concentration

`PaperLib.Statistics.Robust.GeometricMedianExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Robust/GeometricMedianExt.lean) · 45 public theorems · 4 definitions · 805 lines

Spatial (Fermat–Weber / Haldane) geometric median on normed and Hilbert spaces, existence on proper normed spaces and finite-dimensional linear-seminorm pullbacks, Minsker's sharp deterministic Hilbert-space breakdown bound below contamination fraction `1 / 2`, exponential binary Kullback–Leibler concentration, heavy-tailed second-moment tail bounds, and planar witnesses. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `ProbabilityTheory.geometricMedianLoss`: Fermat–Weber objective `∑ i : ι, ‖y i - z‖`.
- `ProbabilityTheory.IsGeometricMedian`: global minimizer predicate for `geometricMedianLoss`.
- `ProbabilityTheory.geometricMedian`: canonical geometric median selector on proper normed groups.
- `ProbabilityTheory.minskerBreakdownConst`: Minsker's breakdown constant `C_α = (1 - α) / √(1 - 2 α)`.

**Main results**

- `ProbabilityTheory.continuous_geometricMedianLoss`, `ProbabilityTheory.convexOn_geometricMedianLoss`, `ProbabilityTheory.geometricMedianLoss_add_right`, `ProbabilityTheory.geometricMedianLoss_sub_right`, `ProbabilityTheory.geometricMedianLoss_comp_equiv`, `ProbabilityTheory.geometricMedianLoss_comp_isometry`, `ProbabilityTheory.isGeometricMedian_add_right`, `ProbabilityTheory.isGeometricMedian_comp_isometryEquiv`: continuity, convexity, and equivariance of the geometric median objective and minimizer predicate.
- `ProbabilityTheory.norm_sub_le_two_mul_of_isGeometricMedian`, `ProbabilityTheory.norm_sub_le_of_isGeometricMedian`: `2 * r` ball containment in general seminormed groups and sharp `r` ball containment in real inner product spaces.
- `ProbabilityTheory.exists_isGeometricMedian`, `ProbabilityTheory.isGeometricMedian_geometricMedian`, `ProbabilityTheory.exists_isMin_sum_norm_comp`, `ProbabilityTheory.exists_isMin_sum_norm_comp_of_finiteDimensional`: existence on proper normed groups and finite-dimensional linear-seminorm pullbacks `z ↦ ∑ i, ‖L (y i - z)‖`.
- `ProbabilityTheory.minskerBreakdownConst_pos`, `ProbabilityTheory.one_lt_minskerBreakdownConst`, `ProbabilityTheory.minskerBreakdownConst_three_eighths`, `ProbabilityTheory.minskerBreakdownConst_sqrt_three_div`, `ProbabilityTheory.bernoulliKL_pos`, `ProbabilityTheory.one_ninth_le_bernoulliKL_one_ninth_three_eighths`, `ProbabilityTheory.bernoulliKL_one_ninth_three_eighths_ge`: analytic bounds on `minskerBreakdownConst` and `bernoulliKL`.
- `ProbabilityTheory.norm_sub_le_minskerBreakdownConst_mul_of_isGeometricMedian`, `ProbabilityTheory.norm_geometricMedian_sub_le_minskerBreakdownConst_mul`: Minsker's deterministic Hilbert-space breakdown bound below contamination fraction `1 / 2`.
- `ProbabilityTheory.measureReal_card_filter_gt_ge_le_exp_bernoulliKL`, `ProbabilityTheory.measureReal_card_filter_gt_lt_le_exp_bernoulliKL`, `ProbabilityTheory.measureReal_gt_minskerBreakdownConst_mul_le`, `ProbabilityTheory.measureReal_ge_four_mul_of_second_moment_le`, `ProbabilityTheory.measureReal_gt_four_mul_of_second_moment_le`: Bernoulli Kullback–Leibler Chernoff bounds, exponential Hilbert-space concentration, and `4 R` second-moment tail bounds.
- `ProbabilityTheory.exists_euclidean_outlier_resistance`, `ProbabilityTheory.exists_breakdown_at_half`: planar outlier-resistance and `1 / 2`-breakdown sharpness witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Sources**: [Minsker 2015](https://doi.org/10.3150/14-bej645), *Geometric median and robust estimation in Banach spaces*; [Haldane 1948](https://doi.org/10.1093/biomet/35.3-4.414), *Note on the Median of a Multivariate Distribution*; [Huber & Ronchetti 2009](https://doi.org/10.1002/9780470434697), *Robust Statistics*; [Diakonikolas & Kane 2023](https://doi.org/10.1017/9781108943161), *Algorithmic High-Dimensional Robust Statistics*


### Subset Strong Convexity, Smoothness, and Hard-Thresholding Robust Regression

`PaperLib.Statistics.Robust.HardThresholding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Robust/HardThresholding.lean) · 52 public theorems · 9 definitions · 1,185 lines

Subset Gram matrices, Subset Strong Convexity (SSC), Subset Strong Smoothness (SSS), smallest-residual hard thresholding, subset ordinary least squares, and the iterative hard-thresholding robust regression (`TORRENT`) convergence and exact-recovery theory of Bhatia, Jain, and Kar (2015), *Robust Regression via Hard Thresholding* (NeurIPS 28, pp. 721–729). All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Matrix.subsetGram`: subset Gram matrix $G_S(X) = X_S^{\mathsf{T}} X_S$ over `S : Finset ι`.
- `Matrix.HasSubsetStrongConvexity`: uniform lower spectral bound (SSC) on all `m`-row subset Gram matrices.
- `Matrix.HasSubsetStrongSmoothness`: uniform upper spectral bound (SSS) on all `k`-row subset Gram matrices.
- `ProbabilityTheory.IsSmallestResidualSet`, `ProbabilityTheory.smallestResidualSet`: smallest-`m`-residual hard-thresholding active-set predicate and canonical selector.
- `ProbabilityTheory.subsetOls`: subset ordinary least-squares estimator over an active set `S`.
- `ProbabilityTheory.torrentActiveSet`, `ProbabilityTheory.torrentEstimate`: active-set and parameter-iterate sequences of the `TORRENT` algorithm.

**Main results**

- `Matrix.isSymm_subsetGram`, `Matrix.isHermitian_subsetGram`, `Matrix.posSemidef_subsetGram`, `Matrix.dotProduct_subsetGram_mulVec`, `Matrix.subsetGram_mono`: symmetry, positive semidefiniteness, quadratic-form identity, and monotonicity of subset Gram matrices.
- `Matrix.hasSubsetStrongConvexity_iff_forall_minEigenvalue`, `Matrix.hasSubsetStrongSmoothness_iff_forall_maxEigenvalue`: extremal-eigenvalue characterizations of SSC and SSS.
- `Matrix.HasSubsetStrongConvexity.posDef_subsetGram`, `Matrix.HasSubsetStrongSmoothness.sum_mulVec_sq_le`, `Matrix.HasSubsetStrongSmoothness.dotProduct_sum_smul_row_le`, `Matrix.seventeen_mul_lt_card_of_ssc_sss`: positive definiteness, sparse forward/dual quadratic bounds, and the $17 k < N$ breakdown sparsity bound.
- `ProbabilityTheory.norm_subsetOls_sub_le`, `ProbabilityTheory.sqrt_sum_sq_le_of_isSmallestResidualSet`, `ProbabilityTheory.sqrt_sum_sq_torrentActiveSet_le`, `ProbabilityTheory.sqrt_sum_sq_torrentActiveSet_le_exp`, `ProbabilityTheory.norm_torrentEstimate_sub_le_exp_log_four`, `ProbabilityTheory.norm_torrentEstimate_sub_le_of_card_scale`, `ProbabilityTheory.torrentActiveSet_disjoint_support_of_lt_min`, `ProbabilityTheory.torrentEstimate_eq_of_lt_min`: one-step error and residual contraction bounds, global geometric convergence, and finite-step exact parameter recovery of `TORRENT`.
- `ProbabilityTheory.torrentActiveSet_smul_design`, `ProbabilityTheory.torrentEstimate_smul_design_sub`, `ProbabilityTheory.exists_torrent_exact_recovery_witness`, `ProbabilityTheory.exists_scaled_design_torrentEstimate_gt`: design-scale equivariance, exact-recovery witness, and sharpness of the $\sqrt{\lambda_m}$ denominator.

**Sources**: [Bhatia, Jain & Kar 2015](https://arxiv.org/abs/1506.02428), *Robust Regression via Hard Thresholding*; [Diakonikolas & Kane 2023](https://doi.org/10.1017/9781108943161), *Algorithmic High-Dimensional Robust Statistics*


### Adaptive Huber Loss, Conditional Moment Bounds, and Penalized M-Estimation

`PaperLib.Statistics.Robust.HuberLoss` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Robust/HuberLoss.lean) · 54 public theorems · 4 definitions · 1,212 lines

Flags: 1 formalization caveat

This module develops the real-analytic, probabilistic, and Hilbert-space M-estimation theory of Huber's loss $\ell_\gamma$ and clamped score function $\psi_\gamma$ ($\gamma \ge 0$), building on `Optimization.huber`, `Optimization.huberDeriv`, and `Optimization.monotone_huberDeriv` from `PaperLib.Optimization.FirstOrder.SilverStepsize`:

1. **Huber loss and derivative**: `ProbabilityTheory.AdaptiveHuber.huberLoss` (alias of `Optimization.huber`), `ProbabilityTheory.AdaptiveHuber.huberDeriv` (alias of `Optimization.huberDeriv`), quadratic/linear regime characterizations, symmetry, nonnegativity, linear and quadratic domination, Lipschitz regularity, and exact scaling bridge to `VariationalAnalysis.huberLoss`.
2. **Calculus, convexity, and truncated quadratic coercivity**: global differentiability `ProbabilityTheory.AdaptiveHuber.hasDerivAt_huberLoss`, global convexity `ProbabilityTheory.AdaptiveHuber.convexOn_huberLoss`, monotonicity pairing via `Optimization.monotone_huberDeriv`, and the truncated quadratic coercivity inequality $\min(|u|, \gamma / 2) |u| \le (\psi_\gamma(e) - \psi_\gamma(e - u)) u$ for $|e| \le \gamma / 2$.
3. **Unconditional and conditional moment bounds and sharpness**: truncation bias bounds $|\mathbb{E}[\psi_\gamma(\varepsilon)]| \le v \gamma^{-\kappa}$ and $|\mathbb{E}[\psi_\gamma(\varepsilon) \mid \mathcal{G}]| \le v \gamma^{-\kappa}$, second-moment bounds $\mathbb{E}[\psi_\gamma(\varepsilon)^2] \le 2 v \gamma^{1 - \kappa}$ for $0 \le \kappa \le 1$, conditional Young/Lyapunov bridge for $\kappa \ge 1$, and a concrete Rademacher witness proving sharpness of the restriction $\kappa \le 1$.
4. **Penalized Huber M-estimation on real Hilbert spaces**: `ProbabilityTheory.AdaptiveHuber.huberEmpiricalObjective`, Fréchet differentiability and gradient formula, $(2\lambda)$-strong convexity, existence and uniqueness of the minimizer `ProbabilityTheory.AdaptiveHuber.huberEmpiricalMinimizer` on complete real Hilbert spaces, variational optimality and normal equations, finite-sample energy bound, continuity and Borel measurability in the sample `(X, y)`, and a concrete nontrivial witness.

**Main declarations**

- `ProbabilityTheory.AdaptiveHuber.huberLoss`, `ProbabilityTheory.AdaptiveHuber.huberDeriv`, `ProbabilityTheory.AdaptiveHuber.huberLoss_def`, `ProbabilityTheory.AdaptiveHuber.huberDeriv_def`, `ProbabilityTheory.AdaptiveHuber.huberLoss_of_abs_le`, `ProbabilityTheory.AdaptiveHuber.huberLoss_of_lt_abs`, `ProbabilityTheory.AdaptiveHuber.huberLoss_neg`, `ProbabilityTheory.AdaptiveHuber.huberLoss_zero`, `ProbabilityTheory.AdaptiveHuber.huberLoss_nonneg`, `ProbabilityTheory.AdaptiveHuber.huberLoss_le_mul_abs`, `ProbabilityTheory.AdaptiveHuber.huberLoss_le_sq_div_two`, `ProbabilityTheory.AdaptiveHuber.huberDeriv_eq_ite`, `ProbabilityTheory.AdaptiveHuber.huberDeriv_of_abs_le`, `ProbabilityTheory.AdaptiveHuber.huberDeriv_of_le`, `ProbabilityTheory.AdaptiveHuber.huberDeriv_of_le_neg`, `ProbabilityTheory.AdaptiveHuber.huberDeriv_neg`, `ProbabilityTheory.AdaptiveHuber.abs_huberDeriv_le`, `ProbabilityTheory.AdaptiveHuber.abs_huberDeriv_le_abs`, `ProbabilityTheory.AdaptiveHuber.lipschitzWith_huberLoss`, `ProbabilityTheory.AdaptiveHuber.abs_huberLoss_sub_le`, `ProbabilityTheory.AdaptiveHuber.lipschitzWith_huberDeriv`, `ProbabilityTheory.AdaptiveHuber.huberLoss_eq_mul_variationalHuberLoss`.
- `ProbabilityTheory.AdaptiveHuber.hasDerivAt_huberLoss`, `ProbabilityTheory.AdaptiveHuber.convexOn_huberLoss`, `ProbabilityTheory.AdaptiveHuber.abs_huberDeriv_sub_le`, `ProbabilityTheory.AdaptiveHuber.huberDeriv_sub_mul_nonneg`, `ProbabilityTheory.AdaptiveHuber.huberDeriv_sub_mul_eq_sq`, `ProbabilityTheory.AdaptiveHuber.min_abs_half_mul_abs_le_huberDeriv_sub_mul`.
- `ProbabilityTheory.AdaptiveHuber.abs_sub_huberDeriv_le_rpow`, `ProbabilityTheory.AdaptiveHuber.abs_integral_huberDeriv_le`, `ProbabilityTheory.AdaptiveHuber.abs_condExp_huberDeriv_ae_le`, `ProbabilityTheory.AdaptiveHuber.huberDeriv_sq_le_two_mul_rpow`, `ProbabilityTheory.AdaptiveHuber.integral_huberDeriv_sq_le`, `ProbabilityTheory.AdaptiveHuber.condExp_huberDeriv_sq_ae_le`, `ProbabilityTheory.AdaptiveHuber.sq_le_young_rpow`, `ProbabilityTheory.AdaptiveHuber.condExp_sq_ae_le_rpow_of_one_le`, `ProbabilityTheory.AdaptiveHuber.exists_integral_huberDeriv_sq_gt_of_gt_one`.
- `ProbabilityTheory.AdaptiveHuber.huberEmpiricalObjective`, `ProbabilityTheory.AdaptiveHuber.huberEmpiricalObjective_def`, `ProbabilityTheory.AdaptiveHuber.huberEmpiricalObjective_empty`, `ProbabilityTheory.AdaptiveHuber.huberEmpiricalObjective_nonneg`, `ProbabilityTheory.AdaptiveHuber.hasFDerivAt_huberLoss_inner`, `ProbabilityTheory.AdaptiveHuber.hasFDerivAt_huberEmpiricalObjective`, `ProbabilityTheory.AdaptiveHuber.hasGradientAt_huberEmpiricalObjective`, `ProbabilityTheory.AdaptiveHuber.huberEmpiricalObjective_convexOn`, `ProbabilityTheory.AdaptiveHuber.strongConvexOn_huberEmpiricalObjective`, `ProbabilityTheory.AdaptiveHuber.huberEmpiricalObjective_strongConvex_ineq`, `ProbabilityTheory.AdaptiveHuber.existsUnique_huberEmpiricalMinimizer`, `ProbabilityTheory.AdaptiveHuber.huberEmpiricalMinimizer`, `ProbabilityTheory.AdaptiveHuber.huberEmpiricalMinimizer_spec`, `ProbabilityTheory.AdaptiveHuber.huberEmpiricalMinimizer_unique`, `ProbabilityTheory.AdaptiveHuber.huberEmpiricalObjective_le_of_huberEmpiricalMinimizer`, `ProbabilityTheory.AdaptiveHuber.huberEmpiricalMinimizer_variational`, `ProbabilityTheory.AdaptiveHuber.huberEmpiricalMinimizer_normal_eq`, `ProbabilityTheory.AdaptiveHuber.continuous_huberEmpiricalMinimizer`, `ProbabilityTheory.AdaptiveHuber.measurable_huberEmpiricalMinimizer`, `ProbabilityTheory.AdaptiveHuber.norm_sq_huberEmpiricalMinimizer_le`, `ProbabilityTheory.AdaptiveHuber.huberEmpiricalMinimizer_fin_one_witness`.

**Sources**: [Huber 1964](https://doi.org/10.1214/aoms/1177703732), *Robust Estimation of a Location Parameter*; [Sun, Zhou & Fan 2020](https://doi.org/10.1080/01621459.2018.1543124), *Adaptive Huber Regression*; [Huber 1973](https://doi.org/10.1214/aos/1176342503), *Robust Regression: Asymptotics, Conjectures and Monte Carlo*; [Huber & Ronchetti 2009](https://doi.org/10.1002/9780470434697), *Robust Statistics*; [Huber 1981](https://doi.org/10.1002/0471725250), *Robust Statistics*


### Robust Linear Regression, Square-Root Lasso, and Holder Dual Adversarial Risk

`PaperLib.Statistics.Robust.LinearRegression` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Robust/LinearRegression.lean) · 35 public theorems · 6 definitions · 828 lines

Deterministic worst-case robust linear regression over matrix perturbation sets, equivalence of column-wise Euclidean perturbations with Square-Root Lasso (Xu, Caramanis, and Mannor 2008; Belloni, Chernozhukov, and Wang 2011), and closed-form Hölder dual representation and convexity of sample-wise $\ell_p$-adversarial linear regression risk:

1. **Empirical adversarial and Square-Root Lasso objectives**: `ProbabilityTheory.empiricalAdvRisk`, `ProbabilityTheory.dualAdvRisk`, and `ProbabilityTheory.sqrtLassoObj`, with nonnegativity and boundary-evaluation identities.
2. **Finite-dimensional $\ell_p$/$\ell_q$ Hölder duality and dual norm attainment**: `ProbabilityTheory.abs_dotProduct_le_lp_mul_lq` and `ProbabilityTheory.exists_norm_eq_one_and_dotProduct_eq` on `WithLp p (κ → ℝ)` and `WithLp q (κ → ℝ)` across all conjugate exponent pairs $p, q \in [1, \infty]$.
3. **Closed-form inner maximization and convexity of empirical adversarial risk**: `ProbabilityTheory.isGreatest_advPerturbation`, `ProbabilityTheory.empiricalAdvRisk_eq_dual`, `ProbabilityTheory.convexOn_dualAdvRisk`, and `ProbabilityTheory.convexOn_empiricalAdvRisk`.
4. **Worst-case robust linear risk and column-wise Square-Root Lasso equivalence**: `ProbabilityTheory.robustLinearRisk`, `ProbabilityTheory.colL2UncertaintySet`, `ProbabilityTheory.rowLpUncertaintySet`, `ProbabilityTheory.isGreatest_robustLinearRisk_colL2`, `ProbabilityTheory.robustLinearRisk_colL2_eq_sqrtLassoObj`, `ProbabilityTheory.isMinOn_robustLinearRisk_colL2_iff`, `ProbabilityTheory.setOf_isMinOn_robustLinearRisk_colL2_eq`, `ProbabilityTheory.convexOn_sqrtLassoObj`, `ProbabilityTheory.convexOn_robustLinearRisk_colL2`, and a non-diagonal `Fin 2` witness `ProbabilityTheory.exists_nontrivial_fin2_robustLinearRegression_witness`.

**Main declarations**

- `ProbabilityTheory.empiricalAdvRisk`, `ProbabilityTheory.dualAdvRisk`, `ProbabilityTheory.sqrtLassoObj`.
- `ProbabilityTheory.abs_dotProduct_le_lp_mul_lq`, `ProbabilityTheory.exists_norm_eq_one_and_dotProduct_eq`.
- `ProbabilityTheory.isGreatest_advPerturbation`, `ProbabilityTheory.empiricalAdvRisk_eq_dual`, `ProbabilityTheory.convexOn_dualAdvRisk`, `ProbabilityTheory.convexOn_empiricalAdvRisk`.
- `ProbabilityTheory.robustLinearRisk`, `ProbabilityTheory.colL2UncertaintySet`, `ProbabilityTheory.rowLpUncertaintySet`.
- `ProbabilityTheory.isGreatest_robustLinearRisk_colL2`, `ProbabilityTheory.robustLinearRisk_colL2_eq_sqrtLassoObj`, `ProbabilityTheory.isMinOn_robustLinearRisk_colL2_iff`, `ProbabilityTheory.setOf_isMinOn_robustLinearRisk_colL2_eq`, `ProbabilityTheory.convexOn_sqrtLassoObj`, `ProbabilityTheory.convexOn_robustLinearRisk_colL2`, `ProbabilityTheory.exists_nontrivial_fin2_robustLinearRegression_witness`.

**Sources**: [Xu, Caramanis & Mannor 2010](https://doi.org/10.1109/tit.2010.2048503), *Robust Regression and Lasso*; [Belloni, Chernozhukov & Wang 2011](https://doi.org/10.1093/biomet/asr043), *Square-Root Lasso: Pivotal Recovery of Sparse Signals via Conic Programming*; [Wainwright 2019](https://doi.org/10.1017/9781108627771), *High-Dimensional Statistics*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Median-Anchored Nearest-Neighbor Trimmed Mean and Breakdown Bounds

`PaperLib.Statistics.Robust.MedianTrimmedMean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Robust/MedianTrimmedMean.lean) · 26 public theorems · 4 definitions · 843 lines

This module develops one-dimensional geometric medians ($L^1$ empirical risk minimizers), their order-statistic bracketing and high-breakdown deterministic error bounds under $(1 - \alpha)$ inlier concentration, and the median-anchored nearest-neighbor trimmed mean in both one dimension and Euclidean space `EuclideanSpace ℝ (Fin d)`:

1. **One-dimensional geometric median and breakdown bound**: `ProbabilityTheory.IsGeometricMedian1D` characterizes $L^1$ minimizers of a finite real sample `r : Fin N → ℝ`. Every $L^1$ minimizer lies between the central order statistics `TauCeti.orderStatistic ⟨(N - 1) / 2, _⟩ r` and `TauCeti.orderStatistic ⟨N / 2, _⟩ r` (`ProbabilityTheory.orderStatistic_le_of_isGeometricMedian1D`, `ProbabilityTheory.le_orderStatistic_of_isGeometricMedian1D`), and every point in that central interval—in particular `ProbabilityTheory.centralSampleMedian r`—is a one-dimensional geometric median (`ProbabilityTheory.isGeometricMedian1D_centralSampleMedian`). When an inlier subset `H ⊆ Finset.univ` of cardinality at least `(1 - α) * N` (`0 ≤ α < 1 / 2`) lies within radius `ρ` of `μ`, every geometric median satisfies `|m - μ| ≤ ρ` (`ProbabilityTheory.abs_sub_le_of_isGeometricMedian1D`, `ProbabilityTheory.abs_centralSampleMedian_sub_le`), which implies the relaxed radical bound `(1 - α) * Real.sqrt (1 / (1 - 2 * α)) * ρ` via `ProbabilityTheory.one_le_mul_sqrt_inv_sub_two_mul`.
2. **Nearest-neighbor selector and median-anchored trimmed mean**: `ProbabilityTheory.nearestNeighbors r c k` selects the `k` sample indices sorted first by distance `|r i - c|` via `Tuple.sort`, with exact cardinality `k` for `k ≤ N` (`ProbabilityTheory.card_nearestNeighbors`) and separation from complement indices (`ProbabilityTheory.abs_sub_le_of_mem_nearestNeighbors`). Averaging over `nearestNeighbors` anchored at `centralSampleMedian r` defines `ProbabilityTheory.medianTrimmedMean1D` on `ℝ` and its coordinatewise lifting `ProbabilityTheory.coordMedianTrimmedMean` on `EuclideanSpace ℝ (Fin d)`.
3. **Sharp finite-sample breakdown bounds and tightness witness**: For any nearest-`k` subset `S` around any 1D geometric median `m` with `(1 - α) * N ≤ S.card ≤ H.card`, the deviation from the clean sample mean over `H` is bounded by `(4 * α / (1 - α)) * ρ` (`ProbabilityTheory.abs_subset_mean_sub_mean_le_of_nearest`), specializing to `ProbabilityTheory.abs_medianTrimmedMean1D_sub_mean_le` in `1`D and `ProbabilityTheory.norm_coordMedianTrimmedMean_sub_mean_le` in `EuclideanSpace ℝ (Fin d)` (with factor `Real.sqrt d`), together with the relaxed `(α / (1 - α)) * (2 + 2 * √((1 - α)^2 / (1 - 2 * α)))` corollary and a concrete `N = 6` witness `ProbabilityTheory.medianTrimmedMean1D_sharpness_witness` refuting replacement of `4` by `2 + √((1 - α)^2 / (1 - 2 * α))`.

**Main declarations**

- `ProbabilityTheory.IsGeometricMedian1D`, `ProbabilityTheory.isGeometricMedian1D_def`, `ProbabilityTheory.isGeometricMedian1D_iff`, `ProbabilityTheory.isGeometricMedian1D_of_mem_Icc_orderStatistic`, `ProbabilityTheory.isGeometricMedian1D_centralSampleMedian`, `ProbabilityTheory.orderStatistic_le_of_isGeometricMedian1D`, `ProbabilityTheory.le_orderStatistic_of_isGeometricMedian1D`, `ProbabilityTheory.isGeometricMedian1D_iff_mem_Icc_orderStatistic`: 1D geometric median and exact central order-statistic characterization.
- `ProbabilityTheory.abs_sub_le_of_isGeometricMedian1D`, `ProbabilityTheory.abs_centralSampleMedian_sub_le`, `ProbabilityTheory.one_le_sqrt_sq_div_sub_two_mul`, `ProbabilityTheory.one_le_mul_sqrt_inv_sub_two_mul`, `ProbabilityTheory.abs_centralSampleMedian_sub_le_feng`: sharp deterministic breakdown bound for 1D geometric medians and its radical relaxation.
- `ProbabilityTheory.nearestNeighbors`, `ProbabilityTheory.nearestNeighbors_def`, `ProbabilityTheory.card_nearestNeighbors`, `ProbabilityTheory.abs_sub_le_of_mem_nearestNeighbors`, `ProbabilityTheory.abs_sub_le_of_mem_nearestNeighbors_of_subset_bound`, `ProbabilityTheory.medianTrimmedMean1D`, `ProbabilityTheory.medianTrimmedMean1D_def`, `ProbabilityTheory.coordMedianTrimmedMean`, `ProbabilityTheory.coordMedianTrimmedMean_def`, `ProbabilityTheory.coordMedianTrimmedMean_apply`: nearest-neighbor selector and median-anchored trimmed mean in `ℝ` and `EuclideanSpace ℝ (Fin d)`.
- `ProbabilityTheory.abs_subset_mean_sub_mean_le_of_nearest`, `ProbabilityTheory.abs_medianTrimmedMean1D_sub_mean_le`, `ProbabilityTheory.norm_coordMedianTrimmedMean_sub_mean_le`, `ProbabilityTheory.four_mul_div_le_mul_two_add_two_mul_sqrt`, `ProbabilityTheory.abs_medianTrimmedMean1D_sub_mean_le_two_add_two_sqrt`, `ProbabilityTheory.norm_coordMedianTrimmedMean_sub_mean_le_two_add_two_sqrt`, `ProbabilityTheory.medianTrimmedMean1D_sharpness_witness`: sharp `(4 * α / (1 - α)) * ρ` error bounds and `N = 6` tightness witness.

**Sources**: [Yin, Chen, Kannan & Bartlett 2018](https://arxiv.org/abs/1803.01498), *Byzantine-Robust Distributed Learning: Towards Optimal Statistical Rates*; [Lugosi & Mendelson 2019](https://doi.org/10.1007/s10208-019-09427-x), *Mean Estimation and Regression Under Heavy-Tailed Distributions: A Survey*; [Diakonikolas & Kane 2023](https://doi.org/10.1017/9781108943161), *Algorithmic High-Dimensional Robust Statistics*; [Huber & Ronchetti 2009](https://doi.org/10.1002/9780470434697), *Robust Statistics*


### Qualitative, Asymptotic, and Finite-Sample Robustness of Estimators

`PaperLib.Statistics.Robust.Qualitative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Robust/Qualitative.lean) · 60 public theorems · 9 definitions · 1,116 lines

This module develops general criteria for qualitative, asymptotic, and finite-sample robustness of sequences of estimators `T_hat : ℕ → Ω → Γ` (`1 ≤ n`) on a statistical model `P : Θ → ProbabilityMeasure Ω`, built on `Metric.IsMetricFun`, `Metric.AreEquivalentMetrics`, `Topology.MetrizesTopology`, and `MeasureTheory.metrizesTopology_levyProkhorovDist`:

1. **Qualitative, asymptotic, and finite-sample robustness**: `ProbabilityTheory.IsQualitativelyRobust`, `ProbabilityTheory.IsAsymptoticallyRobust`, `ProbabilityTheory.IsFiniteSampleRobust`, decomposition into asymptotic and finite-sample robustness, single-`n` characterization, equicontinuity in `levyProkhorovDist`, metric invariance, and monotonicity.
2. **Asymptotic continuity and generalized Hampel–Huber criterion**: `ProbabilityTheory.IsAsymptoticallyContinuousAt`, `ProbabilityTheory.IsAsymptoticallyContinuous`, `ProbabilityTheory.isAsymptoticallyRobust_of_comp` (requiring only `[PseudoMetricSpace Υ]`), `ProbabilityTheory.isAsymptoticallyRobust_of_id`, and expectation/variance criteria.
3. **Weak-consistency converse and finite-sample criteria**: `ProbabilityTheory.continuousOn_of_isAsymptoticallyRobust_of_tendstoInProbability` via bounded continuous cutoffs, continuous and a.e.-continuous finite-sample mapping criteria, and finite-horizon sup-metric product bridges via `TauCeti.Probability.prefixProj`.
4. **Non-vacuity and separation witnesses on `ℝ`**: the i.i.d. Gaussian sample mean and witnesses separating asymptotic and finite-sample robustness.

**Public declarations** (extracted from source; the module docstring lists none)

`IsQualitativelyRobust`, `IsAsymptoticallyRobust`, `IsFiniteSampleRobust`, `isQualitativelyRobust_iff_lt`, `isQualitativelyRobust_iff_isAsymptoticallyRobust_and_isFiniteSampleRobust`, `isFiniteSampleRobust_iff_forall_eq`, `isQualitativelyRobust_iff_equicontinuous`, `IsQualitativelyRobust.congr_metric`, `isQualitativelyRobust_iff_of_areEquivalentMetrics`, `IsAsymptoticallyRobust.congr_metric`, `isAsymptoticallyRobust_iff_of_areEquivalentMetrics`, `IsFiniteSampleRobust.congr_metric`, `isFiniteSampleRobust_iff_of_areEquivalentMetrics`, `IsQualitativelyRobust.mono_domain`, `IsAsymptoticallyRobust.mono_domain`, `IsFiniteSampleRobust.mono_domain`, `IsQualitativelyRobust.mono_codomain`, `IsAsymptoticallyRobust.mono_codomain`, `IsFiniteSampleRobust.mono_codomain`, `IsAsymptoticallyContinuousAt`, `IsAsymptoticallyContinuous`, `isAsymptoticallyContinuousAt_of_continuousAt`, `isAsymptoticallyContinuous_of_continuous`, `isAsymptoticallyContinuous_of_equicontinuous`, `levyProkhorovDist_dirac_le_of_measure_gt_le`, `isAsymptoticallyRobust_of_comp`, `isAsymptoticallyRobust_of_id`, `isAsymptoticallyRobust_of_integral_dist_le`, `isAsymptoticallyRobust_of_variance_le`, `isAsymptoticallyRobust_of_variance_le_id`, `tendsto_dirac_map_of_tendsto_measure_dist`, `forall_dist_lt_of_isAsymptoticallyRobust_of_tendstoInProbability`, `continuousOn_of_isAsymptoticallyRobust_of_tendstoInProbability`, `isFiniteSampleRobust_of_comp_ae_continuous`, `isFiniteSampleRobust_of_comp_continuous`, `dist_fin_pi_eq_sup'`, `isFiniteSampleRobust_of_prefixProj_continuous`, `isFiniteSampleRobust_of_prefixProj_ae_continuous`, `gaussianLocationPathModel`, `realPathSampleMean` …

**Sources**: [Hampel 1971](https://doi.org/10.1214/aoms/1177693054), *A General Qualitative Definition of Robustness*; [Hampel, Ronchetti, Rousseeuw & Stahel 2005](https://doi.org/10.1002/9781118186435), *Robust Statistics: The Approach Based on Influence Functions*; [Huber 1981](https://doi.org/10.1002/0471725250), *Robust Statistics*


### Asymmetric Huber Quantile Regression, Quantile Optimality, and Wasserstein Projection

`PaperLib.Statistics.Robust.QuantileHuber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Robust/QuantileHuber.lean) · 96 public theorems · 8 definitions · 1,355 lines

This module develops the analytical, convex-optimization, and measure-theoretic foundations of quantile regression, asymmetric Huber smoothing, and uniform mid-quantile $1$-Wasserstein approximation in `ProbabilityTheory` on top of `PaperLib.Statistics.quantileLoss`:

1. **Loss functions and discrete quantile carriers**: symmetric Huber loss (`huberLoss`), clipped linear Huber score (`huberDeriv`), asymmetric quantile weight (`quantileWeight`), asymmetric quantile Huber loss (`quantileHuberLoss`), bridge identities for `PaperLib.Statistics.quantileLoss`, mid-quantile grid levels (`midQuantileLevel`), and uniform discrete quantile mixtures (`uniformQuantilePMF`), together with symmetry, nonnegativity, envelope, scaling, and expectation identities (`integral_uniformQuantilePMF_id`).
2. **Everywhere differentiability, convexity, and small-threshold convergence**: global derivatives `hasDerivAt_huberLoss` and `hasDerivAt_quantileHuberLoss` (including across the weight jump at `ν = 0` via `huberDeriv κ 0 = 0`), non-differentiability of `PaperLib.Statistics.quantileLoss` at `0`, convexity (`convexOn_huberLoss`, `convexOn_quantileLoss`, `convexOn_quantileHuberLoss`), global `κ`-Lipschitz continuity, uniform `κ / 2` approximation bounds, and small-threshold convergence `tendsto_quantileHuberLoss_div`.
3. **Population quantile and $1$-Wasserstein optimality**: characterization of expected quantile risk minimizers via one-sided cumulative probabilities (`isMinOn_integral_quantileLoss_iff`) with attainment at `MeasureTheory.Measure.quantile`, differentiation under the integral sign and score-equation optimality for expected quantile Huber risk (`hasDerivAt_integral_quantileHuberLoss`, `isMinOn_integral_quantileHuberLoss_iff`), and global optimality of `μ.quantile (midQuantileLevel N i)` for piecewise-constant $L^1(0, 1)$ quantile approximation (`integral_Ioo_abs_quantile_sub_piecewise_ge`).
4. **Concrete benchmarks and smoothness contrast**: explicit non-degenerate asymmetric two-atom distribution on `Fin 2` (`asymmetricTwoPointPMF`, `asymmetricTwoPointLaw`) computing exact `midQuantileLevel 2` minimizers, uniform mixture mean vs. true mean separation, exact Huber M-estimator location strictly between mean and median, and non-differentiability of `PaperLib.Statistics.quantileLoss (1 / 2)` at `0` vs. global differentiability of `quantileHuberLoss (1 / 2) 1`.

**Main declarations**

- `ProbabilityTheory.huberLoss`, `ProbabilityTheory.huberDeriv`, `ProbabilityTheory.quantileWeight`, `ProbabilityTheory.quantileHuberLoss`, `ProbabilityTheory.quantileLoss_eq_quantileWeight_mul_abs`, `ProbabilityTheory.midQuantileLevel`, `ProbabilityTheory.uniformQuantilePMF`, `ProbabilityTheory.integral_uniformQuantilePMF_id`.
- `ProbabilityTheory.continuous_huberDeriv`, `ProbabilityTheory.hasDerivAt_huberLoss`, `ProbabilityTheory.hasDerivAt_quantileHuberLoss`, `ProbabilityTheory.convexOn_huberLoss`, `ProbabilityTheory.convexOn_quantileLoss`, `ProbabilityTheory.convexOn_quantileHuberLoss`, `ProbabilityTheory.tendsto_quantileHuberLoss_div`.
- `ProbabilityTheory.isMinOn_integral_quantileLoss_iff`, `ProbabilityTheory.isMinOn_integral_quantileLoss_quantile`, `ProbabilityTheory.hasDerivAt_integral_quantileHuberLoss`, `ProbabilityTheory.isMinOn_integral_quantileHuberLoss_iff`, `ProbabilityTheory.integral_Ioo_abs_quantile_sub_piecewise_ge`.
- `ProbabilityTheory.asymmetricTwoPointPMF`, `ProbabilityTheory.asymmetricTwoPointLaw`, `ProbabilityTheory.asymmetricTwoPointLaw_quantile_midQuantileLevel_zero`, `ProbabilityTheory.asymmetricTwoPointLaw_quantile_midQuantileLevel_one`, `ProbabilityTheory.isMinOn_integral_quantileLoss_asymmetricTwoPointLaw`, `ProbabilityTheory.isMinOn_integral_quantileHuberLoss_asymmetricTwoPointLaw`, `ProbabilityTheory.not_differentiableAt_quantileLoss_one_half_zero`, `ProbabilityTheory.differentiable_quantileHuberLoss_one_half_one`.

**Sources**: [Huber 1964](https://doi.org/10.1214/aoms/1177703732), *Robust Estimation of a Location Parameter*; [Koenker & Bassett 1978](https://doi.org/10.2307/1913643), *Regression Quantiles*; [Koenker 2005](https://doi.org/10.1017/cbo9780511754098), *Quantile Regression*; [Huber & Ronchetti 2009](https://doi.org/10.1002/9780470434697), *Robust Statistics*


### Minimum Rényi Pseudodistance Estimators: Criterion, Equations, and Sandwich Simplification

`PaperLib.Statistics.Robust.RenyiPseudodistance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Robust/RenyiPseudodistance.lean) · 44 public theorems · 13 definitions · 1,499 lines

Parametric estimating-equation and asymptotic variance-covariance theory for minimum Rényi pseudodistance estimators (MRPDEs) over `EuclideanSpace ℝ ι` (companion to `PaperLib.InformationTheory.Renyi.Pseudodistance`):

1. **Parametric MRPDE functionals**: `rpdKappa`, `rpdXi`, `rpdBiasVec`, `rpdPsi`, `rpdEstScore`, `rpdEmpCriterion`, `rpdJMat`, `rpdSMat`, `rpdKMat`, `rpdSensMat`, and `rpdSandwichCov`.
2. **Gradient, stationarity, and sandwich matrix simplifications**: bias-shift gradient formulas, empirical criterion stationarity equivalence, Fisher consistency, symmetry and positive semidefiniteness of `rpdSMat`, `rpdKMat`, and `rpdSandwichCov`, sensitivity simplification `rpdSensMat_eq_rpdSMat`, score-covariance decomposition `rpdKMat_eq`, and `α = 0` collapse.
3. **Active non-vacuity and sharpness witnesses**: 1D Gaussian location model and 1D exponential rate model demonstrating nonzero bias shifts `c_{2α} - c_α ≠ 0`.

**Main declarations**

- `ProbabilityTheory.rpdKappa`, `ProbabilityTheory.rpdXi`, `ProbabilityTheory.rpdBiasVec`, `ProbabilityTheory.rpdPsi`, `ProbabilityTheory.rpdEstScore`, `ProbabilityTheory.rpdEmpCriterion`, `ProbabilityTheory.rpdJMat`, `ProbabilityTheory.rpdSMat`, `ProbabilityTheory.rpdKMat`, `ProbabilityTheory.rpdSensMat`, `ProbabilityTheory.rpdSandwichCov`.
- `ProbabilityTheory.rpdXi_eq_inv_add_one_smul_grad_rpdKappa`, `ProbabilityTheory.rpdBiasVec_eq_grad_log_rpdKappa`, `ProbabilityTheory.hasGradientAt_rpdEmpCriterion`, `ProbabilityTheory.fderiv_rpdEmpCriterion_eq_zero_iff`, `ProbabilityTheory.integral_rpdEstScore_eq_zero`, `ProbabilityTheory.rpdSMat_eq_integral_sub`, `ProbabilityTheory.isSymm_rpdSMat`, `ProbabilityTheory.posSemidef_rpdSMat`, `ProbabilityTheory.isSymm_rpdKMat`, `ProbabilityTheory.posSemidef_rpdKMat`, `ProbabilityTheory.posSemidef_rpdSandwichCov`, `ProbabilityTheory.rpdSensMat_eq_rpdSMat`, `ProbabilityTheory.rpdKMat_eq`, `ProbabilityTheory.rpdXi_zero_eq_zero`, `ProbabilityTheory.rpdBiasVec_zero_eq_zero`, `ProbabilityTheory.rpdSMat_zero_eq_rpdJMat`, `ProbabilityTheory.rpdKMat_zero_eq_rpdJMat`, `ProbabilityTheory.rpdSandwichCov_zero_eq`.
- `ProbabilityTheory.exists_mrpde_gaussian_witness`, `ProbabilityTheory.exists_rpdBiasVec_exponential_ne_witness`.

**Sources**: [Broniatowski, Toma & Vajda 2012](https://doi.org/10.1016/j.jspi.2012.03.019), *Decomposable pseudodistances and applications in statistical estimation*; [Toma & Broniatowski 2011](https://doi.org/10.1016/j.jmva.2010.07.010), *Dual divergence estimators and tests: Robustness results*; [Basu, Harris, Hjort & Jones 1998](https://doi.org/10.1093/biomet/85.3.549), *Robust and efficient estimation by minimising a density power divergence*; [Hampel, Ronchetti, Rousseeuw & Stahel 2005](https://doi.org/10.1002/9781118186435), *Robust Statistics: The Approach Based on Influence Functions*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*


### Scatter M-Estimation Loss Functions, Weight Bounds, and Parametric Limits

`PaperLib.Statistics.Robust.ScatterLoss` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Robust/ScatterLoss.lean) · 63 public theorems · 13 definitions · 617 lines

This module develops the real-analytic theory of scalar loss functions, weight functions, and $\psi$-functions governing scatter and covariance M-estimators, proved under standard Lean axioms:

1. **General scatter loss class**:
- `ProbabilityTheory.IsScatterLoss`: continuity and monotonicity on $[0, \infty)$ together with convexity of $x \mapsto \rho(\mathrm{e}^x)$ on $\mathbb{R}$.
2. **Classical parametric loss families and uniform weight bounds**:
- Gaussian (`gaussScatterLoss`, `gaussScatterWeight`, `gaussScatterPsi`),
- Huber (`huberScatterLoss`, `huberScatterWeight`, `huberScatterPsi`),
- Complex circularly-symmetric multivariate-$t$ (`mvtScatterLoss`, `mvtScatterWeight`, `mvtScatterPsi`), parameterized by complex dimension $N$ (real dimension $2N$),
- Tyler (`tylerScatterLoss`, `tylerScatterWeight`, `tylerScatterPsi`), together with derivatives, log-exponential convexity, weight antitonicity, and uniform bounds on $[0, \infty)$ (`gaussScatterWeight_bdd`, `huberScatterWeight_bdd`, `mvtScatterWeight_bdd`).
3. **Limiting regimes and loss-class separation**:
- Convergence of complex multivariate-$t$ loss and weights to Tyler's loss (up to $N \log 2$) and weights as $\nu \to 0^+$, rescaled Huber-to-Tyler weight identity for $0 < c < \sqrt{t}$, vanishing of Huber loss as $c \to 0^+$, intrinsic failure of `IsScatterLoss` for any real-valued extension of Tyler's loss to $t = 0$ (`not_isScatterLoss_of_eqOn_tylerScatterLoss`, `not_isScatterLoss_tylerScatterLoss`), and a concrete separation witness (`scatterLoss_family_witness`).

**Main declarations**

- `ProbabilityTheory.IsScatterLoss`, `ProbabilityTheory.isScatterLoss_def`, `ProbabilityTheory.isScatterLoss_iff`.
- `ProbabilityTheory.gaussScatterLoss`, `ProbabilityTheory.gaussScatterWeight`, `ProbabilityTheory.gaussScatterPsi`, `ProbabilityTheory.isScatterLoss_gaussScatterLoss`, `ProbabilityTheory.gaussScatterWeight_bdd`.
- `ProbabilityTheory.huberScatterLoss`, `ProbabilityTheory.huberScatterWeight`, `ProbabilityTheory.huberScatterPsi`, `ProbabilityTheory.hasDerivAt_huberScatterLoss`, `ProbabilityTheory.isScatterLoss_huberScatterLoss`, `ProbabilityTheory.antitoneOn_huberScatterWeight`, `ProbabilityTheory.huberScatterWeight_bdd`.
- `ProbabilityTheory.mvtScatterLoss`, `ProbabilityTheory.mvtScatterWeight`, `ProbabilityTheory.mvtScatterPsi`, `ProbabilityTheory.hasDerivAt_mvtScatterLoss`, `ProbabilityTheory.isScatterLoss_mvtScatterLoss`, `ProbabilityTheory.hasDerivAt_mvtScatterWeight`, `ProbabilityTheory.antitoneOn_mvtScatterWeight`, `ProbabilityTheory.mvtScatterWeight_bdd`.
- `ProbabilityTheory.tylerScatterLoss`, `ProbabilityTheory.tylerScatterWeight`, `ProbabilityTheory.tylerScatterPsi`, `ProbabilityTheory.hasDerivAt_tylerScatterLoss`, `ProbabilityTheory.not_isScatterLoss_of_eqOn_tylerScatterLoss`, `ProbabilityTheory.not_isScatterLoss_tylerScatterLoss`.
- `ProbabilityTheory.tendsto_mvtScatterLoss_nhdsGT_zero`, `ProbabilityTheory.tendsto_mvtScatterWeight_nhdsGT_zero`, `ProbabilityTheory.mul_huberScatterWeight_eq_tylerScatterWeight`, `ProbabilityTheory.tendsto_huberScatterLoss_nhdsGT_zero`, `ProbabilityTheory.scatterLoss_family_witness`.

**Sources**: [Maronna 1976](https://doi.org/10.1214/aos/1176343347), *Robust M-Estimators of Multivariate Location and Scatter*; [Tyler 1987](https://doi.org/10.1214/aos/1176350263), *A Distribution-Free M-Estimator of Multivariate Scatter*; [Kent & Tyler 1991](https://doi.org/10.1214/aos/1176348388), *Redescending M-Estimates of Multivariate Location and Scatter*; [Maronna, Martin & Yohai 2006](https://doi.org/10.1002/0470010940), *Robust Statistics: Theory and Methods*; [Huber & Ronchetti 2009](https://doi.org/10.1002/9780470434697), *Robust Statistics*


### Complex Scatter Matrix M-Estimators and Hermitian Matrix Calculus

`PaperLib.Statistics.Robust.ScatterMEstimator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Robust/ScatterMEstimator.lean) · 30 public theorems · 4 definitions · 709 lines

M-estimation for complex Hermitian scatter and covariance matrices on canonical `Mathlib` and `TauCeti` carriers (`Matrix.sampleCovariance`), proved under standard Lean axioms:

1. Weighted sample covariance matrices (`weightedSampleCovMatrix`, reducing to `Matrix.sampleCovariance` at unit weights), M-estimator objectives (`scatterMObjective`), Gaussian global optimality at `Matrix.sampleCovariance`, and Tyler scale invariance, consistency-factor scaling (`tylerConsistencyFactor`), and unit mean normalized weights.
2. Complex Hermitian matrix calculus along $t \mapsto S_0 + t H$ and rank-one updates $a a^{\mathsf{H}}$, giving Jaffer's stationarity condition (`jaffer_condition_of_isLocalMin`).

**Main declarations**

- `ProbabilityTheory.weightedSampleCovMatrix`, `ProbabilityTheory.scatterMObjective`, `ProbabilityTheory.tylerConsistencyFactor`.
- `Matrix.PosDef.det_re_pos`, `Matrix.PosDef.neg_log_det_inv_re`, `ProbabilityTheory.scatterMObjective_gaussScatterLoss`, `ProbabilityTheory.scatterMObjective_gaussScatterLoss_le`, `ProbabilityTheory.scatterMObjective_gaussScatterLoss_eq_iff`, `ProbabilityTheory.scatterMObjective_tylerScatterLoss_smul`, `ProbabilityTheory.tylerConsistencyFactor_smul`, `ProbabilityTheory.tylerNormalizedWeight_smul`, `ProbabilityTheory.weightedSampleCovMatrix_tylerNormalized_smul`, `ProbabilityTheory.mean_tylerNormalizedWeight_eq_one`.
- `Matrix.hasDerivAt_inv_add_smul`, `Matrix.hasDerivAt_log_det_re_add_smul`, `Matrix.hasDerivAt_neg_log_det_inv_re_add_smul`, `Matrix.hasDerivAt_quadForm_inv_add_smul`, `Matrix.re_dotProduct_inv_mul_vecMulVec_mul_inv`, `ProbabilityTheory.hasDerivAt_scatterMObjective_add_smul_vecMulVec`, `ProbabilityTheory.jaffer_condition_of_isLocalMin`.

**Sources**: [Ollila, Tyler, Koivunen & Poor 2012](https://doi.org/10.1109/tsp.2012.2212433), *Complex Elliptically Symmetric Distributions: Survey, New Results and Applications*; [Maronna 1976](https://doi.org/10.1214/aos/1176343347), *Robust M-Estimators of Multivariate Location and Scatter*; [Tyler 1987](https://doi.org/10.1214/aos/1176350263), *A Distribution-Free M-Estimator of Multivariate Scatter*; [Maronna, Martin & Yohai 2006](https://doi.org/10.1002/0470010940), *Robust Statistics: Theory and Methods*


### Symmetrically Trimmed Mean and Coordinate-Wise Trimmed Mean

`PaperLib.Statistics.Robust.TrimmedMean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Robust/TrimmedMean.lean) · 41 public theorems · 3 definitions · 826 lines

Flags: 1 formalization caveat

This module develops the univariate symmetrically trimmed mean `ProbabilityTheory.trimmedMean` and its multivariate Euclidean counterpart `ProbabilityTheory.coordTrimmedMean` under standard Lean axioms, building directly on `TauCeti.orderStatistic`, `ProbabilityTheory.sampleMean`, and `ProbabilityTheory.centralSampleMedian`.

**Main declarations**

- `ProbabilityTheory.trimmedMean`, `ProbabilityTheory.trimmedMean_def`, `ProbabilityTheory.trimmedMean_apply`, `ProbabilityTheory.trimmedMean_apply_of_lt`, `ProbabilityTheory.trimmedMean_of_le`: univariate symmetrically `f`-trimmed mean and its valid and degenerate regime evaluations.
- `ProbabilityTheory.trimmedMean_eq_sum_of_monotone_comp`, `ProbabilityTheory.trimmedMean_eq_sum_symm_of_monotone_comp`: equivalence with averaging over any sorting permutation `σ : Equiv.Perm (Fin n)` satisfying `Monotone (x ∘ σ)`.
- `ProbabilityTheory.trimmedMean_const`, `ProbabilityTheory.trimmedMean_comp_perm`, `ProbabilityTheory.trimmedMean_mono`, `ProbabilityTheory.le_trimmedMean_of_forall_le`, `ProbabilityTheory.trimmedMean_le_of_forall_le`, `ProbabilityTheory.trimmedMean_lt_of_forall_lt`, `ProbabilityTheory.trimmedMean_affine`, `ProbabilityTheory.trimmedMean_add_const`, `ProbabilityTheory.trimmedMean_sub_const`, `ProbabilityTheory.trimmedMean_smul_nonneg`, `ProbabilityTheory.trimmedMean_neg`, `ProbabilityTheory.trimmedMean_const_mul`, `ProbabilityTheory.trimmedMean_zero_trim`, `ProbabilityTheory.trimmedMean_middle_odd`, `ProbabilityTheory.measurable_trimmedMean`: algebraic, order, boundary-parameter (`f = 0` sample mean and `n = 2 * m + 1, f = m` central sample median), and Borel measurability properties.
- `ProbabilityTheory.exists_sub_le_trimmedMean_sub_and_le_sub`, `ProbabilityTheory.abs_trimmedMean_sub_le_max_abs`, `ProbabilityTheory.abs_trimmedMean_sub_le_sum_abs`, `ProbabilityTheory.abs_trimmedMean_sub_le_l2`, `ProbabilityTheory.lipschitzWith_trimmedMean_euclidean`, `ProbabilityTheory.continuous_trimmedMean_euclidean`: coordinate-difference sandwich bounds and sharp `ℓ∞`, `ℓ¹`, and Euclidean `ℓ²` Lipschitz stability.
- `ProbabilityTheory.coordTrimmedMean`, `ProbabilityTheory.coordTrimmedMean_def`, `ProbabilityTheory.coordTrimmedMean_apply`, `ProbabilityTheory.coordTrimmedMean_of_le`, `ProbabilityTheory.coordTrimmedMean_const`, `ProbabilityTheory.coordTrimmedMean_comp_perm`, `ProbabilityTheory.coordTrimmedMean_add_const`, `ProbabilityTheory.coordTrimmedMean_sub_const`, `ProbabilityTheory.coordTrimmedMean_smul`, `ProbabilityTheory.coordTrimmedMean_neg`, `ProbabilityTheory.coordTrimmedMean_zero_trim`, `ProbabilityTheory.norm_coordTrimmedMean_sub_le`, `ProbabilityTheory.exists_trimmedMean_midpoint_ne`, `ProbabilityTheory.exists_coordTrimmedMean_midpoint_ne`, `ProbabilityTheory.exists_linearMap_coordTrimmedMean_ne`: multivariate coordinate-wise trimmed mean, equivariance, Euclidean perturbation bound, and `Fin 3` witnesses of non-affinity and failure of general linear equivariance.

**Sources**: [Tukey 1960](https://openalex.org/W3044681081), *A survey of sampling from contaminated distributions*; [Yin, Chen, Kannan & Bartlett 2018](https://arxiv.org/abs/1803.01498), *Byzantine-Robust Distributed Learning: Towards Optimal Statistical Rates*; [Huber & Ronchetti 2009](https://doi.org/10.1002/9780470434697), *Robust Statistics*; [Huber 1981](https://doi.org/10.1002/0471725250), *Robust Statistics*


### Univariate Trimmed Mean: Estimators, Equivariance, and Deterministic Robustness

`PaperLib.Statistics.Robust.TrimmedMean.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Robust/TrimmedMean/Basic.lean) · 59 public theorems · 14 definitions · 976 lines

Flags: 3 formalization caveats

This module defines the sample-splitting univariate Lugosi–Mendelson trimmed mean estimator on finite samples `Fin M → ℝ`, establishing interval clipping and empirical quantile APIs, measurability and equivariance laws, good-inlier sets, and deterministic adversarial invariance under strong and Huber contamination.

**Main declarations**

- `ProbabilityTheory.clipInterval`, `ProbabilityTheory.firstHalfSample`, `ProbabilityTheory.secondHalfSample`, `ProbabilityTheory.trimLowerIdx`, `ProbabilityTheory.trimUpperIdx`, `ProbabilityTheory.trimLowerQuantile`, `ProbabilityTheory.trimUpperQuantile`: interval truncation, sample splitting, and empirical quantile endpoints.
- `ProbabilityTheory.trimmedMeanSC`, `ProbabilityTheory.huberTrimLevel`, `ProbabilityTheory.trimmedMeanHuber`, `ProbabilityTheory.trimmedMeanSCConst`, `ProbabilityTheory.trimmedMeanHuberConst`: strong-contamination and Huber-contamination trimmed mean estimators, measurability, shift equivariance, positive homogeneity, and negation symmetry.
- `ProbabilityTheory.trimSCGoodSet`, `ProbabilityTheory.trimHuberGoodSet`, `ProbabilityTheory.abs_trimmedMeanSC_sub_le_of_mem_trimSCGoodSet`, `ProbabilityTheory.abs_trimmedMeanHuber_sub_le_of_mem_trimHuberGoodSet`: measurable good-inlier sets and deterministic adversarial robustness guarantees.

**Sources**: [Lugosi & Mendelson 2021](https://doi.org/10.1214/20-aos1961), *Robust multivariate mean estimation: The optimality of trimmed mean*; [Lugosi & Mendelson 2019](https://doi.org/10.1007/s10208-019-09427-x), *Mean Estimation and Regression Under Heavy-Tailed Distributions: A Survey*; [Diakonikolas & Kane 2023](https://doi.org/10.1017/9781108943161), *Algorithmic High-Dimensional Robust Statistics*; [Huber & Ronchetti 2009](https://doi.org/10.1002/9780470434697), *Robust Statistics*


### Univariate Trimmed Mean: High-Probability Concentration and Breakdown

`PaperLib.Statistics.Robust.TrimmedMean.Concentration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Robust/TrimmedMean/Concentration.lean) · 5 public theorems · 0 definitions · 899 lines

This module establishes non-asymptotic high-probability concentration inequalities for the sample-splitting Lugosi–Mendelson trimmed mean under strong adversarial contamination and random Huber contamination, together with a breakdown-point counterexample demonstrating the necessity of the contamination-level guard.

**Main declarations**

- `ProbabilityTheory.measureReal_not_mem_trimSCGoodSet_le`, `ProbabilityTheory.measureReal_abs_trimmedMeanSC_sub_gt_le`: high-probability good-set membership and sub-Gaussian concentration under strong contamination.
- `ProbabilityTheory.measureReal_not_mem_trimHuberGoodSet_le`, `ProbabilityTheory.measureReal_abs_trimmedMeanHuber_sub_gt_le`: high-probability good-set membership and sub-Gaussian concentration under random Huber contamination.
- `ProbabilityTheory.exists_counterexample_trimmedMean_breakdown`: breakdown-point counterexample for the unguarded Huber-contamination trimmed mean bound.

**Sources**: [Lugosi & Mendelson 2021](https://doi.org/10.1214/20-aos1961), *Robust multivariate mean estimation: The optimality of trimmed mean*; [Lugosi & Mendelson 2019](https://doi.org/10.1007/s10208-019-09427-x), *Mean Estimation and Regression Under Heavy-Tailed Distributions: A Survey*; [Diakonikolas & Kane 2023](https://doi.org/10.1017/9781108943161), *Algorithmic High-Dimensional Robust Statistics*; [Huber & Ronchetti 2009](https://doi.org/10.1002/9780470434697), *Robust Statistics*


### Univariate Trimmed Mean: Indicator Tail Bounds, Population Quantiles, and Clipped Means

`PaperLib.Statistics.Robust.TrimmedMean.QuantileBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Robust/TrimmedMean/QuantileBounds.lean) · 9 public theorems · 0 definitions · 757 lines

This module establishes the probabilistic prerequisites for the Lugosi–Mendelson trimmed mean estimator: upper and lower Bernstein indicator sum concentration inequalities, Chebyshev outer quantile bounds and second-moment inner quantile bounds for real laws, bias and variance bounds for interval-clipped random variables, and finite-sample concentration of empirical averages of clipped i.i.d. observations.

**Main declarations**

- `ProbabilityTheory.measureReal_sum_indicator_ge_le`, `ProbabilityTheory.measureReal_sum_indicator_le_three_quarters_le`: one-sided Bernstein concentration inequalities for sums of independent indicator events.
- `ProbabilityTheory.quantile_lower_outer_ge`, `ProbabilityTheory.quantile_upper_outer_le`, `ProbabilityTheory.quantile_lower_inner_le`, `ProbabilityTheory.quantile_upper_inner_ge`: Chebyshev outer and first/second-moment inner bounds on population quantiles.
- `ProbabilityTheory.abs_integral_clipInterval_sub_le`, `ProbabilityTheory.integral_clipInterval_sub_sq_le`, `ProbabilityTheory.measureReal_abs_avg_clipInterval_sub_gt_le`: bias, variance, and Bernstein concentration bounds for empirical averages of interval-clipped i.i.d. random variables.

**Sources**: [Lugosi & Mendelson 2021](https://doi.org/10.1214/20-aos1961), *Robust multivariate mean estimation: The optimality of trimmed mean*; [Lugosi & Mendelson 2019](https://doi.org/10.1007/s10208-019-09427-x), *Mean Estimation and Regression Under Heavy-Tailed Distributions: A Survey*; [Diakonikolas & Kane 2023](https://doi.org/10.1017/9781108943161), *Algorithmic High-Dimensional Robust Statistics*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*


### Set-Level Kolmogorov Distances, Uniform Trimming Classes, and Quantile Composition Isometry

`PaperLib.Statistics.Robust.UniformTrimming` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Robust/UniformTrimming.lean) · 53 public theorems · 6 definitions · 895 lines

This module develops the functional-analytic and quantile infrastructure for uniform $\alpha$-trimming classes $\mathcal{C}_\alpha$, CDF trimming sets $R_\alpha(F)$, and set-level Kolmogorov distances:

1. **Metric extensions and set-level Kolmogorov distances**: public metric inequalities for `ProbabilityTheory.kolmogorovCdfDist`, the set-level distances `ProbabilityTheory.kolmogorovCdfDistSet` and `ProbabilityTheory.kolmogorovSmirnovDistSet` bridged via `ProbabilityTheory.cdf`, sequential closedness characterization of vanishing set distance, and the general `PseudoMetricSpace` closure characterization `ProbabilityTheory.infDist_eq_zero_iff_mem_of_isClosed`.
2. **Uniform $\alpha$-trimming classes and Arzelà–Ascoli sequential compactness**: `ProbabilityTheory.uniformTrimmingSet`, `ProbabilityTheory.cdfTrimmingSet`, unit-interval clamped extensions `ProbabilityTheory.unitClampFun` built directly on `Mathlib`'s `Set.projIcc`, convexity, monotonicity in $\alpha$, `IsCdf` preservation, nontrivial positive and negative witnesses, and Arzelà–Ascoli sequential compactness `ProbabilityTheory.exists_subseq_tendsto_sSup_Icc_of_mem_uniformTrimmingSet` in the uniform norm on $[0, 1]$ and in `kolmogorovCdfDist`.
3. **Extended quantile composition and domination characterization**: `ProbabilityTheory.quantileComp` ($\Gamma = F_0 \circ F^{-1}$ extended to $[0, 1]$ with boundary values $0$ and $1$), its monotonicity and continuity under continuous strictly increasing $F$, the Kolmogorov isometry bridge `ProbabilityTheory.kolmogorovCdfDist_comp_eq_sSup_Icc_quantileComp`, and the slope-domination representation `ProbabilityTheory.exists_mem_uniformTrimmingSet_comp_eq_of_le_sub` realizing any dominated CDF $G$ as $h \circ F$ for $h \in \mathcal{C}_\alpha$.

**Main declarations**

- `ProbabilityTheory.kolmogorovCdfDist_nonneg`, `ProbabilityTheory.kolmogorovCdfDist_le_one_of_mem_Icc`, `ProbabilityTheory.kolmogorovCdfDist_triangle`, `ProbabilityTheory.abs_kolmogorovCdfDist_sub_le`, `ProbabilityTheory.kolmogorovCdfDist_eq_zero_iff`: metric properties of `kolmogorovCdfDist`.
- `ProbabilityTheory.kolmogorovCdfDistSet`, `ProbabilityTheory.kolmogorovSmirnovDistSet`, `ProbabilityTheory.kolmogorovCdfDistSet_eq_zero_iff_mem_of_seqClosed`, `ProbabilityTheory.kolmogorovSmirnovDistSet_eq_kolmogorovCdfDistSet_image`, `ProbabilityTheory.infDist_eq_zero_iff_mem_of_isClosed`: set-level Kolmogorov distances and zero-distance closure criteria.
- `ProbabilityTheory.uniformTrimmingSet`, `ProbabilityTheory.cdfTrimmingSet`, `ProbabilityTheory.unitClampFun`, `ProbabilityTheory.convex_uniformTrimmingSet`, `ProbabilityTheory.convex_cdfTrimmingSet`, `ProbabilityTheory.IsCdf.comp_mem_uniformTrimmingSet`, `ProbabilityTheory.exists_subseq_tendsto_sSup_Icc_of_mem_uniformTrimmingSet`: uniform and CDF trimming classes, unit clamping, and Arzelà–Ascoli sequential compactness.
- `ProbabilityTheory.quantileComp`, `ProbabilityTheory.continuousOn_quantileComp_of_continuous_strictMono`, `ProbabilityTheory.kolmogorovCdfDist_comp_eq_sSup_Icc_quantileComp`, `ProbabilityTheory.exists_mem_uniformTrimmingSet_comp_eq_of_le_sub`: extended quantile composition, Kolmogorov isometry bridge, and continuous CDF domination factorization.

**Sources**: [Huber 1964](https://doi.org/10.1214/aoms/1177703732), *Robust Estimation of a Location Parameter*; [Huber 1981](https://doi.org/10.1002/0471725250), *Robust Statistics*; [Huber & Ronchetti 2009](https://doi.org/10.1002/9780470434697), *Robust Statistics*


### Measurable Yatracos Hypothesis Selection on Countably Generated Spaces

`PaperLib.Statistics.Robust.YatracosSelection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Robust/YatracosSelection.lean) · 31 public theorems · 9 definitions · 1,012 lines

Flags: 1 formalization caveat

This module formalizes finite-class Yatracos (Scheffé) hypothesis selection on arbitrary countably generated measurable spaces `(X : Type*) [MeasurableSpace X] [CountablyGenerated X]` with full joint Giry measurability in both the candidate family `H : Fin m → ProbabilityMeasure X` and the sample `S : Fin n → X`:

1. **Countably generated total variation coding and measurability**: Expresses normalized total variation `(1 / 2 : ℝ) * MeasureTheory.tvDist` between probability measures as a countable supremum over the canonical generating set algebra `TauCeti.MeasureTheory.ProbabilityMeasureCodeIndex X`, yielding joint measurability `ProbabilityTheory.measurable_tvDist` on `ProbabilityMeasure X × ProbabilityMeasure X`.
2. **Measurable approximate Yatracos test sets**: Constructs `ProbabilityTheory.approxYatracosCode`, a jointly measurable selector into `ProbabilityMeasureCodeIndex X` witnessing `(1 / 2 : ℝ) * MeasureTheory.tvDist` within any `τ > 0`, together with uniform Hoeffding concentration over arbitrary finite measurable set families (`ProbabilityTheory.uniform_hoeffding_set_confidence`).
3. **Proper 3-robust Yatracos selection**: Defines `ProbabilityTheory.yatracosScoreWith`, `ProbabilityTheory.yatracosSelectorWith`, `ProbabilityTheory.yatracosSelector`, and `ProbabilityTheory.yatracosSelection`, proves joint measurability (`ProbabilityTheory.measurable_yatracosSelection`), the deterministic `3`-robustness inequality (`ProbabilityTheory.half_tvDist_yatracosSelectorWith_le`), and the high-probability sample complexity guarantee (`ProbabilityTheory.yatracosSelection_tvDist_confidence`).
4. **Concrete examples on `Bool`**: Explicit two-candidate examples illustrating the selection guarantee and the failure of the additive approximation bound at `τ = 0`.

**Main declarations**

- `ProbabilityTheory.half_tvDist_eq_iSup_probabilityMeasureCodeIndex`, `ProbabilityTheory.measurable_tvDist`, `ProbabilityTheory.measurable_tvDist_left`, `ProbabilityTheory.measurable_tvDist_right`: coding supremum representation and Giry measurability of `MeasureTheory.tvDist`.
- `ProbabilityTheory.approxYatracosCode`, `ProbabilityTheory.half_tvDist_le_abs_approxYatracosCode_add`, `ProbabilityTheory.measurableSet_approxYatracosCode_eq`: measurable approximate Scheffé witness selection.
- `ProbabilityTheory.sampleEventFreq`, `ProbabilityTheory.uniform_hoeffding_set_confidence`: empirical event frequency and finite-family uniform Hoeffding concentration.
- `ProbabilityTheory.yatracosMatrix`, `ProbabilityTheory.yatracosScoreWith`, `ProbabilityTheory.yatracosSelectorWith`, `ProbabilityTheory.yatracosSelector`, `ProbabilityTheory.yatracosSelection`, `ProbabilityTheory.measurable_yatracosSelection`, `ProbabilityTheory.half_tvDist_yatracosSelectorWith_le`, `ProbabilityTheory.half_tvDist_yatracosSelection_le_of_forall`, `ProbabilityTheory.yatracosSampleComplexity`, `ProbabilityTheory.yatracosSelection_tvDist_confidence`: proper 3-robust finite-class Yatracos hypothesis selection.
- `ProbabilityTheory.exists_nontrivial_yatracosSelection_witness`, `ProbabilityTheory.exists_yatracosSelection_sharpness`: concrete `Bool` examples.

**Sources**: [Yatracos 1985](https://doi.org/10.1214/aos/1176349553), *Rates of Convergence of Minimum Distance Estimators and Kolmogorov's Entropy*; [Devroye & Lugosi 2001](https://doi.org/10.1007/978-1-4613-0125-7), *Combinatorial Methods in Density Estimation*; [Hoeffding 1963](https://doi.org/10.1080/01621459.1963.10500830), *Probability Inequalities for Sums of Bounded Random Variables*; [Diakonikolas & Kane 2023](https://doi.org/10.1017/9781108943161), *Algorithmic High-Dimensional Robust Statistics*


