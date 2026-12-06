# Generic Chaining

Area `PaperLib.Probability.GenericChaining` of DeepMind's PaperLib: 24 modules, 757 public theorems, 117 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdditiveBernstein` | 10 | Additive Two-Distance Bernstein Generic Chaining (Finite Index Sets) |
| `Basic` | 55 | Generic Chaining Functionals and Admissible Sequences |
| `BednorzEntropy` | 32 | Bednorz Conditional Entropy Bounds, Minimax Duality, and Gaussian Lower Bounds |
| `BernsteinChaining` | 20 | Talagrand's Two-Distance Bernstein Generic Chaining Theorem |
| `BoundedAdditiveBernstein` | 11 | Bounded-Set Additive Two-Distance Bernstein Generic Chaining |
| `BoundedBernstein` | 8 | Bounded-Set Two-Distance Bernstein Generic Chaining |
| `Defs` | 136 | Generic Chaining Foundations: Pseudo-Quasimetrics, $\gamma_2$, and Dudley's Bound |
| `DualSudakov` | 29 | Gaussian Shift Inequality, Dual Sudakov Minoration, and Maximal Inequalities |
| `FerniqueIntegral` | 28 | Fernique–Talagrand Integral Functional and $\gamma_2$ Equivalence |
| `FerniqueTalagrand` | 30 | Fernique–Talagrand Majorizing Measure Theorem |
| `GammaAlpha` | 40 | General Talagrand $\gamma_\alpha$ Functionals, Dudley Integral, and Splicing Transfer |
| `GaussianChaos` | 38 | Suprema of Gaussian Chaos Processes: Definitions, Second Moments, and Decoupling |
| `GaussianChaosTail` | 11 | Suprema of Gaussian Chaos Processes: `L^p` Bootstrap and Exponential Tail Bounds |
| `GrowthFunctional` | 44 | Talagrand's Growth Functional Theorem and Truncated Chaining Corollaries |
| `HalfSpaceCover` | 36 | Gaussian Half-Space Covering from Majorizing Measures |
| `LatalaChaos` | 6 | Latała's Gaussian Chaos Moment and Tail Inequalities |
| `MajorizingMeasure` | 24 | Talagrand's Majorizing Measures Theorem |
| `PartitionBridge` | 15 | Partition-to-Subset Comparison, $\gamma_\alpha$ Subadditivity, and Dirksen's Mixed-Tail Chaining |
| `PartitionNorm` | 46 | Tensor Partition Norms and Decoupled Gaussian Chaos Bounds |
| `PointwiseMeasureChain` | 15 | Pointwise Ball-Mass Functionals and Measure-Generated Admissible Chains |
| `SubgaussianCovariance` | 22 | Sub-Gaussian Matrix Deviation and Sample Covariance Quadratic-Form Supremum |
| `SudakovGrowth` | 19 | Gaussian Width, Sudakov Minoration, Borell–TIS Concentration, and Talagrand's Growth Condition |
| `Supremum` | 39 | Talagrand's Generic Chaining Supremum Inequality |
| `UniformConvexity` | 43 | Uniform $p$-Convexity, Talagrand's $\ell_2$ Entropy Chaining, and Euclidean Ball Bounds |

### Additive Two-Distance Bernstein Generic Chaining (Finite Index Sets)

`PaperLib.Probability.GenericChaining.AdditiveBernstein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GenericChaining/AdditiveBernstein.lean) · 10 public theorems · 2 definitions · 964 lines

This module formalizes Talagrand's **additive** two-distance Bernstein generic chaining tail inequality on finite nonempty index sets `T`, where the deviation parameter `u > 0` multiplies only the diameters `Δ₁, Δ₂` rather than the generic chaining functionals `γ₁` and `γ₂`: `μ.real {ω | 64 * (γ₁ + γ₂) + 2 * (u * Δ₁ + √u * Δ₂) < sup_{t ∈ T} |X t ω - X t₀ ω|} ≤` `4 * exp (-u)`.

**Main declarations**

- `ProbabilityTheory.bernstein_chaining_additive_tail_base_lt`, `ProbabilityTheory.bernstein_chaining_additive_tail_base_sq_lt`, `ProbabilityTheory.bernstein_chaining_additive_tail_lt`, `ProbabilityTheory.bernstein_chaining_additive_tail_sq_lt`: finite-set additive two-distance Bernstein chaining tail inequalities.
- `ProbabilityTheory.bernstein_chaining_additive_sup_tail_lt_of_base_tail`, `ProbabilityTheory.bernstein_chaining_additive_sup_tail_lt_of_base_ae_zero`: non-centered finite-set supremum tail bounds via base-point splitting.
- `ProbabilityTheory.bernstein_chaining_subgaussian_additive_tail_base_lt`, `ProbabilityTheory.bernstein_chaining_subgaussian_additive_tail_lt`: finite-set sub-Gaussian (`HasSubgaussianMGF`) additive tail inequalities.
- `ProbabilityTheory.exists_additive_bernstein_chaining_finset_witness`, `ProbabilityTheory.exists_not_additive_bernstein_tail_fin2`: positive and negative non-vacuity witnesses on `Fin 2 → ℝ`.

**Literature-linked results**

- *theorem, exact match* — Proves Talagrand's additive two-distance Bernstein generic chaining tail inequality on finite index sets, separating diameter-scaled deviations from gamma_2 + gamma_1. (10 declarations; Talagrand 2014; Talagrand 2005; Dirksen 2015)

**Sources**: [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Talagrand 2014](https://doi.org/10.1007/978-3-642-54075-2), *Upper and Lower Bounds for Stochastic Processes*; [Talagrand 2005](https://doi.org/10.1007/3-540-27499-5), *The Generic Chaining*; [Dirksen 2015](https://doi.org/10.1214/ejp.v20-3760), *Tail bounds via generic chaining*


### Generic Chaining Functionals and Admissible Sequences

`PaperLib.Probability.GenericChaining.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GenericChaining/Basic.lean) · 55 public theorems · 4 definitions · 1,384 lines

Flags: 2 formalization caveats

This module introduces admissible sequences of finite approximating subsets and Talagrand's generic chaining functionals `γ_p(T, d)` on arbitrary index sets equipped with extended or real-valued distance functions, together with their fundamental structural properties and volumetric / finite-set upper bounds for `γ_1`.

**Main declarations**

- `ProbabilityTheory.IsAdmissibleSeq`, `ProbabilityTheory.isAdmissibleSeq_def`, `ProbabilityTheory.isAdmissibleSeq_const_singleton`, `ProbabilityTheory.exists_isAdmissibleSeq_iff`, `ProbabilityTheory.IsAdmissibleSeq.image`: nested sequences `S₀ ⊆ S₁ ⊆ ⋯ ⊆ T` of finite subsets with `|S₀| = 1` and `|Sₙ| ≤ 2^(2^n)`.
- `ProbabilityTheory.ennrealGamma`, `ProbabilityTheory.ennrealGamma_def`, `ProbabilityTheory.gammaFunctional`, `ProbabilityTheory.gammaFunctional_def`: extended-real and real-valued generic chaining functionals `γ_p(T, d)`.
- `ProbabilityTheory.ennrealGamma_empty`, `ProbabilityTheory.gammaFunctional_empty`, `ProbabilityTheory.ennrealGamma_singleton`, `ProbabilityTheory.gammaFunctional_singleton`, `ProbabilityTheory.gammaFunctional_nonneg`, `ProbabilityTheory.ennrealGamma_mono_dist`, `ProbabilityTheory.gammaFunctional_mono_dist`, `ProbabilityTheory.ennrealGamma_const_mul`, `ProbabilityTheory.gammaFunctional_const_mul`, `ProbabilityTheory.ennrealGamma_mono_subset_of_exists_closest`, `ProbabilityTheory.ennrealGamma_mono_finset_subset`, `ProbabilityTheory.ennrealGamma_mono_subset`, `ProbabilityTheory.ennrealGamma_image_le`, `ProbabilityTheory.ennrealGamma_image_of_dist_eq`: basic API, scaling, subset monotonicity, and Lipschitz / isometric pushforwards.
- `ProbabilityTheory.ennrealGamma_finset_ne_top`, `ProbabilityTheory.exists_isAdmissibleSeq_tsum_le`, `ProbabilityTheory.ennrealGamma_one_finset_of_card_le_one`, `ProbabilityTheory.ennrealGamma_one_finset_le`, `ProbabilityTheory.gammaFunctional_one_finset_le`: finiteness, near-optimal admissible sequence extraction, and logarithmic finite-set `γ_1` bound.
- `ProbabilityTheory.ennrealGamma_one_le_of_subset_closedBall`, `ProbabilityTheory.ennrealGamma_one_ne_top_of_subset_closedBall`, `ProbabilityTheory.gammaFunctional_one_le_of_subset_closedBall`, `ProbabilityTheory.exists_ennrealGamma_one_le_of_subset_closedBall`: volumetric upper bound `γ_1(T, ‖· - ·‖) ≤ C · r · dim E` on subsets of closed balls in finite-dimensional real normed spaces via `TauCeti.exists_finset_isCover_of_subset_closedBall`.
- `ProbabilityTheory.ennrealGamma_pair_real_dist`, `ProbabilityTheory.gammaFunctional_pair_real_dist`: exact evaluation `γ_p({0, 1}, dist) = 1` on `ℝ` as a nontrivial non-vacuity witness.

**Literature-linked results**

- *theorem, close match* — Establishes monotonicity, Lipschitz scaling, finite-set cardinality bounds, Dudley entropy comparisons, and Euclidean volumetric bounds for gamma_p(T, d). (55 declarations; Talagrand 2014; Talagrand 2005; Dudley 1967)

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Talagrand 2014](https://doi.org/10.1007/978-3-642-54075-2), *Upper and Lower Bounds for Stochastic Processes*; [Talagrand 2005](https://doi.org/10.1007/3-540-27499-5), *The Generic Chaining*; [Talagrand 1996](https://doi.org/10.1214/aop/1065725175), *Majorizing measures: the generic chaining*; [Dudley 1967](https://doi.org/10.1016/0022-1236(67)90017-1), *The sizes of compact subsets of Hilbert space and continuity of Gaussian processes*


### Bednorz Conditional Entropy Bounds, Minimax Duality, and Gaussian Lower Bounds

`PaperLib.Probability.GenericChaining.BednorzEntropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GenericChaining/BednorzEntropy.lean) · 32 public theorems · 6 definitions · 1,247 lines

Flags: 2 formalization caveats

Develops Bednorz's conditional-entropy multiscale partition bounds, Hahn–Banach minimax duality on normalized finite metric spaces, isometric Hilbert realization of centered Gaussian processes, improved Sudakov minoration on separated ball families, Talagrand's majorizing measure lower bound for general `IsGaussianProcess`, and concrete two-point / `Fin 2` witnesses.

**Main declarations**

- **Bednorz partitions, conditional entropy & minimax**: `IsIncreasingMetricPartitionSeq`, `partitionCondEntropy`, `partitionCondCrossEntropy`, `ofReal_partitionCondEntropy_le_partitionCondCrossEntropy`, `ferniqueIntegral_le_tsum_partition_ratio`, `bednorzFunctional_le_tsum_partition_ratio`, `bednorzFunctional_self_le_tsum_condEntropy`, `iInf_iSup_ferniqueIntegral_le_two_mul_iSup_bednorzFunctional_self`.
- **Gaussian Hilbert realization, ball Sudakov & Talagrand lower bound**: `exists_isometric_inner_stdGaussian_of_isGaussianProcess`, `sudakovBallConst1`, `sudakovBallConst2`, `sudakov_minoration_balls_isGaussianProcess`, `ferniqueGaussianLowerConst`, `iInf_iSup_ferniqueIntegral_le_const_mul_integral_sup'_of_isGaussianProcess`.
- **Witnesses**: `ferniqueIntegral_uniform_two_point`, `ferniqueIntegral_dirac_two_point_eq_top`, `exists_fin_two_ferniqueIntegral_witness`.

**Literature-linked results**

- *theorem, close match* — Proves conditional-entropy multiscale partition bounds, Hahn-Banach minimax measure duality, separated-ball Sudakov minoration, and Gaussian lower bounds. (32 declarations; Talagrand 2005; Fernique 1975; Talagrand 1987)

**Sources**: [Talagrand 2014](https://doi.org/10.1007/978-3-642-54075-2), *Upper and Lower Bounds for Stochastic Processes*; [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Talagrand 2005](https://doi.org/10.1007/3-540-27499-5), *The Generic Chaining*; [Fernique 1975](https://doi.org/10.1007/bfb0080190), *Regularité des trajectoires des fonctions aléatoires gaussiennes*; [Talagrand 1987](https://doi.org/10.1007/bf02392556), *Regularity of Gaussian processes*


### Talagrand's Two-Distance Bernstein Generic Chaining Theorem

`PaperLib.Probability.GenericChaining.BernsteinChaining` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GenericChaining/BernsteinChaining.lean) · 20 public theorems · 3 definitions · 1,477 lines

This module formalizes Talagrand's two-distance Bernstein generic chaining inequality for stochastic processes satisfying mixed sub-Gaussian / sub-exponential increment bounds, together with its integrability, expectation, and finite Gaussian process upper bound corollaries.

**Main declarations**

- `ProbabilityTheory.HasBernsteinIncrements`, `ProbabilityTheory.hasBernsteinIncrements_def`, `ProbabilityTheory.HasBernsteinIncrements.ae_eq_of_dist_eq_zero`: two-distance mixed Bernstein increment condition and zero-distance a.e. equality.
- `ProbabilityTheory.hasBernsteinIncrements_of_min_tail`, `ProbabilityTheory.hasBernsteinIncrements_of_subGamma_tail`, `ProbabilityTheory.hasBernsteinIncrements_of_subGaussian_tail`, `ProbabilityTheory.hasBernsteinIncrements_of_hasSubgaussianMGF`: bridges from `min (u^2 / d₂^2) (u / d₁)` tails, sub-gamma tails, sub-Gaussian tails, and Mathlib's `HasSubgaussianMGF`.
- `ProbabilityTheory.bernstein_chaining_tail_lt`, `ProbabilityTheory.bernstein_chaining_tail_sq_lt`, `ProbabilityTheory.bernstein_chaining_tail_le`, `ProbabilityTheory.bernstein_chaining_tail_one_le_lt`, `ProbabilityTheory.bernstein_chaining_tail_one_le`: Talagrand's two-distance Bernstein chaining tail inequalities for finite index sets `T`.
- `ProbabilityTheory.bernstein_chaining_integrable_sup_abs_sub`, `ProbabilityTheory.bernstein_chaining_integrable_sup_abs_sub_base`, `ProbabilityTheory.bernstein_chaining_integral_sup_abs_sub_le`, `ProbabilityTheory.bernstein_chaining_integral_sup_abs_sub_base_le`: integrability and expectation upper bounds for `sup_{s, t ∈ T} |X s - X t|` and `sup_{t ∈ T} |X t - X t₀|` in terms of `γ_1(T, d₁) + γ_2(T, d₂)`.
- `ProbabilityTheory.gaussian_process_integrable_sup`, `ProbabilityTheory.gaussian_process_integral_sup_le`: finite Gaussian process upper bound `E[sup_{t ∈ T} ⟨g, t⟩] ≤ C · γ_2(T, ‖· - ·‖₂)`.
- `ProbabilityTheory.exists_hasBernsteinIncrements_two_point`, `ProbabilityTheory.exists_not_hasBernsteinIncrements_two_point`: nontrivial 2-point non-vacuity and non-tautology witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves Talagrand's two-distance Bernstein generic chaining tail and expectation bounds for mixed sub-Gaussian/sub-exponential increment processes. (20 declarations; Talagrand 2014; Talagrand 2005; Dirksen 2015)

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Talagrand 2014](https://doi.org/10.1007/978-3-642-54075-2), *Upper and Lower Bounds for Stochastic Processes*; [Talagrand 2005](https://doi.org/10.1007/3-540-27499-5), *The Generic Chaining*; [Dirksen 2015](https://doi.org/10.1214/ejp.v20-3760), *Tail bounds via generic chaining*


### Bounded-Set Additive Two-Distance Bernstein Generic Chaining

`PaperLib.Probability.GenericChaining.BoundedAdditiveBernstein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GenericChaining/BoundedAdditiveBernstein.lean) · 11 public theorems · 0 definitions · 671 lines

This module extends Talagrand's additive two-distance Bernstein generic chaining tail inequality (`ProbabilityTheory.bernstein_chaining_additive_tail_base_lt` and its corollaries) from finite index sets to nonempty bounded subsets `T ⊆ ℝ^d` for sample-continuous processes via monotone finite `1 / (k + 1)`-net approximations. It also provides non-centered single-variable suprema, sub-Gaussian (`HasSubgaussianMGF`), and weighted Gaussian (`weightedEuclideanDist`) tail inequalities together with a positive witness on `Metric.closedBall (0 : Fin 2 → ℝ) 1`.

**Main declarations**

- `ProbabilityTheory.bernstein_chaining_bounded_additive_tail_base_lt`, `ProbabilityTheory.bernstein_chaining_bounded_additive_tail_base_sq_lt`, `ProbabilityTheory.bernstein_chaining_bounded_additive_tail_lt`, `ProbabilityTheory.bernstein_chaining_bounded_additive_tail_sq_lt`: bounded-set additive two-distance Bernstein chaining tail inequalities.
- `ProbabilityTheory.bernstein_chaining_bounded_additive_sup_tail_lt_of_base_tail`, `ProbabilityTheory.bernstein_chaining_bounded_additive_sup_tail_lt_of_base_ae_zero`: non-centered bounded-set supremum tail bounds via base-point splitting.
- `ProbabilityTheory.bernstein_chaining_bounded_subgaussian_additive_tail_base_lt`, `ProbabilityTheory.bernstein_chaining_bounded_subgaussian_additive_tail_lt`: bounded-set sub-Gaussian (`HasSubgaussianMGF`) additive tail inequalities.
- `ProbabilityTheory.weighted_gaussian_finset_additive_sup_tail_lt`, `ProbabilityTheory.weighted_gaussian_bounded_additive_sup_tail_lt`: finite-set and bounded-set weighted Gaussian (`weightedEuclideanDist`) additive supremum tail inequalities.
- `ProbabilityTheory.exists_additive_bernstein_chaining_bounded_witness`: positive non-vacuity witness on `Metric.closedBall (0 : Fin 2 → ℝ) 1`.

**Literature-linked results**

- *theorem, close match* — Extends Talagrand's additive two-distance Bernstein generic chaining tail bounds from finite sets to sample-continuous processes on bounded subsets of R^d. (11 declarations; Talagrand 2014; Talagrand 2005; Dirksen 2015)

**Sources**: [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Talagrand 2014](https://doi.org/10.1007/978-3-642-54075-2), *Upper and Lower Bounds for Stochastic Processes*; [Talagrand 2005](https://doi.org/10.1007/3-540-27499-5), *The Generic Chaining*; [Dirksen 2015](https://doi.org/10.1214/ejp.v20-3760), *Tail bounds via generic chaining*


### Bounded-Set Two-Distance Bernstein Generic Chaining

`PaperLib.Probability.GenericChaining.BoundedBernstein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GenericChaining/BoundedBernstein.lean) · 8 public theorems · 0 definitions · 507 lines

This module extends Talagrand's two-distance Bernstein generic chaining tail and expectation inequalities from finite index sets to general nonempty bounded subsets `T ⊆ ℝ^d` for sample-continuous stochastic processes via monotone finite `1 / (k + 1)`-net approximations.

**Main declarations**

- `ProbabilityTheory.bernstein_chaining_bounded_tail_lt`, `ProbabilityTheory.bernstein_chaining_bounded_tail_sq_lt`, `ProbabilityTheory.bernstein_chaining_bounded_tail_one_le_lt`: bounded-set two-distance Bernstein generic chaining tail inequalities for sample-continuous processes (`u > 0`, squared-parameter `u > 0`, and linear-in-`u` for `u ≥ 1`).
- `ProbabilityTheory.bernstein_chaining_bounded_integrable_sup_abs_sub`, `ProbabilityTheory.bernstein_chaining_bounded_integral_sup_abs_sub_le`, `ProbabilityTheory.bernstein_chaining_bounded_integrable_sup_abs_sub_base`, `ProbabilityTheory.bernstein_chaining_bounded_integral_sup_abs_sub_base_le`: integrability and expectation upper bounds `𝔼[sup |X s - X t|] ≤ 512 * (γ_1(T, d₁) + γ_2(T, d₂))` (and base-point versions `sup |X t - X t₀|`) on bounded subsets of `ℝ^d`.

**Literature-linked results**

- *theorem, close match* — Extends two-distance Bernstein generic chaining tail and expectation inequalities to sample-continuous processes indexed by bounded subsets of R^d. (8 declarations; Talagrand 2014; Talagrand 2005; Dirksen 2015)

**Sources**: [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Talagrand 2014](https://doi.org/10.1007/978-3-642-54075-2), *Upper and Lower Bounds for Stochastic Processes*; [Talagrand 2005](https://doi.org/10.1007/3-540-27499-5), *The Generic Chaining*; [Dirksen 2015](https://doi.org/10.1214/ejp.v20-3760), *Tail bounds via generic chaining*


### Generic Chaining Foundations: Pseudo-Quasimetrics, $\gamma_2$, and Dudley's Bound

`PaperLib.Probability.GenericChaining.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GenericChaining/Defs.lean) · 136 public theorems · 18 definitions · 1,307 lines

Foundational theory of Talagrand's generic chaining functional $\gamma_2(T, d)$ on pseudo-$K$-quasimetric spaces, nested admissible partition sequences ($N_0 = 1$, $N_{h+1} = 2^{2^{h+1}}$), entropy numbers $e_n(T, d)$, canonical Voronoi-refinement partitions, Dudley's entropy-series upper bounds, symmetric seminorm bounds, and sharpness witnesses.

**Main declarations**

- **Pseudo-quasimetrics & diameters**: `IsPseudoQuasiMetric`, `MeasureTheory.QuasiMetric.IsQuasiMetric.toPseudoQuasiMetric`, `isPseudoQuasiMetric_dist`, `isPseudoQuasiMetric_seminorm`, `isPseudoQuasiMetric_{zero,comp,const_mul,max,add,finset_sup'}`, `quasiClosedBall`, `quasiOpenBall`, `quasiClosedBallOn`, `quasiOpenBallOn`, `quasiEDiam`, `quasiDiam`.
- **Admissible partitions & $\gamma_2$**: `admissibleCard`, `IsAdmissiblePartitionSeq`, `cellOf`, `IsAdmissiblePartitionSeq.exists_pullback`, `exists_isAdmissiblePartitionSeq_singleton_tail_of_le`, `ennrealCellCost`, `ennrealGamma2`, `gamma2`, `quasiEDiam_le_ennrealGamma2`, `ennrealGamma2_mono`, `ennrealGamma2_const_mul`, `ennrealGamma2_le_of_lipschitz`, `ennrealGamma2_lt_top_of_finite`.
- **Entropy numbers & Dudley bounds**: `HasQuasiCover`, `HasExternalQuasiCover`, `HasExternalQuasiCover.toInternal`, `ennrealEntropyNumber`, `entropyNumber`, `IsPseudoQuasiMetric.exists_isAdmissiblePartitionSeq_of_externalCovers`, `IsPseudoQuasiMetric.ennrealGamma2_le_quasiEDiam_add_dyadicEntropy`, `IsPseudoQuasiMetric.ennrealGamma2_le_dudley`, `IsPseudoQuasiMetric.ennrealGamma2_le_five_mul_dudley`, `IsPseudoQuasiMetric.gamma2_le_five_mul_dudley`, `ennrealGamma2_seminorm_le_seven_mul_dyadicEntropy`, `ennrealGamma2_closedBall_seminorm_le_seven_mul_dyadicEntropy`.
- **Witnesses**: `isPseudoQuasiMetric_sq_sub_two`, `not_isPseudoQuasiMetric_sq_sub_one`, `not_isQuasiMetric_zero_real`, `not_isPseudoQuasiMetric_asymm_fin2`, `ennrealGamma2_univ_fin2_discrete`, `gamma2_univ_fin2_discrete`, `not_isAdmissiblePartitionSeq_fin2_const_singletons`.

**Literature-linked results**

- *theorem, close match* — Proves equivalence of admissible-subset and admissible-partition formulations of gamma_2 together with Dudley's metric-entropy upper bound on pseudo-quasimetric spaces. (136 declarations; Talagrand 2014; Talagrand 2005; Dudley 1967)

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Talagrand 2014](https://doi.org/10.1007/978-3-642-54075-2), *Upper and Lower Bounds for Stochastic Processes*; [Talagrand 2005](https://doi.org/10.1007/3-540-27499-5), *The Generic Chaining*; [Dudley 1967](https://doi.org/10.1016/0022-1236(67)90017-1), *The sizes of compact subsets of Hilbert space and continuity of Gaussian processes*


### Gaussian Shift Inequality, Dual Sudakov Minoration, and Maximal Inequalities

`PaperLib.Probability.GenericChaining.DualSudakov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GenericChaining/DualSudakov.lean) · 29 public theorems · 0 definitions · 1,083 lines

This module develops three foundational Gaussian tools on an arbitrary finite-dimensional real inner product space `E` equipped with the standard Gaussian probability measure `stdGaussian E`:

1. **Gaussian shift lower bound for symmetric sets** (Cameron–Martin density identity and AM–GM averaging): for every measurable set `K : Set E` symmetric under negation (`∀ x ∈ K, -x ∈ K`) and every shift `y : E`, `exp (-‖y‖² / 2) * (stdGaussian E).real K ≤ (stdGaussian E).real (y +ᵥ K)`.
2. **Pajor–Tomczak-Jaegermann dual Sudakov minoration** (packing and covering bounds): for any seminorm `p : Seminorm ℝ E`, any `ε > 0`, and any finite `2 ε`-separated subset `F` of the unit Euclidean ball, `|F| ≤ 2 exp (2 (𝔼[p(g)] / ε)²)` (with general parametric bound for every `α > 1`). Maximal separated nets yield explicit covering sets in `Metric.closedBall (0 : E) 1` at arbitrary scale `ε > 0`, arbitrary cardinality budget `N ≥ 2`, and the dyadic entropy scale `2 ^ (2 ^ h)` with covering radius `2 √6 · 2 ^ (-h / 2) · 𝔼[p(g)]`.
3. **Gaussian maximum upper bounds (first and second moments)**: for any finite nonempty family of vectors `(a_i)_{i ∈ s}` in `E` with `‖a_i‖ ≤ M`, the standard Gaussian projections `⟪a_i, g⟫` are `‖a_i‖²`-sub-Gaussian and satisfy `𝔼[max_{i ∈ s} |⟪a_i, g⟫|] ≤ √(2 log (2 |s|)) · M` and `𝔼[(max_{i ∈ s} |⟪a_i, g⟫|)²] ≤ (8 / 3) log (2 |s|) · M²`, along with sharp `2 ≤ |s|` specializations and zero-defaulted forms valid for empty sets.

**Main declarations**

- `ProbabilityTheory.stdGaussian_vadd_eq_lintegral`: Cameron–Martin shift identity for measurable sets under `stdGaussian E`.
- `ProbabilityTheory.exp_neg_norm_sq_div_two_mul_stdGaussian_le_vadd`, `ProbabilityTheory.exp_neg_norm_sq_div_two_mul_stdGaussian_real_le_vadd`: Gaussian shift lower bound for measurable symmetric sets in `ℝ≥0∞` and `ℝ`.
- `ProbabilityTheory.integral_seminorm_stdGaussian_eq_zero_iff`, `ProbabilityTheory.integral_seminorm_stdGaussian_pos_iff`: vanishing and positivity of `∫ g, p g ∂stdGaussian E` characterized by `p = 0`.
- `ProbabilityTheory.dual_sudakov_packing_card_le_param`, `ProbabilityTheory.dual_sudakov_packing_card_le`, `ProbabilityTheory.dual_sudakov_packing_card_le_of_le`: dual Sudakov packing bounds for separated finite subsets of the unit Euclidean ball.
- `ProbabilityTheory.dual_sudakov_exists_finset_cover_of_pos`, `ProbabilityTheory.dual_sudakov_exists_cover_card_le`, `ProbabilityTheory.dual_sudakov_exists_cover`: existence of finite `p`-covers of the unit Euclidean ball at scale `ε > 0`, cardinality budget `N ≥ 2`, and dyadic entropy level `2 ^ (2 ^ h)`.
- `ProbabilityTheory.hasSubgaussianMGF_inner_stdGaussian`: sub-Gaussian MGF of linear observables `g ↦ ⟪a, g⟫_ℝ` under `stdGaussian E`.
- `ProbabilityTheory.integrable_exp_mul_sq_gaussianReal_zero_one`, `ProbabilityTheory.integral_exp_mul_sq_gaussianReal_zero_one`: quadratic exponential moment of the standard real Gaussian for `c < 1 / 2`.
- `ProbabilityTheory.integrable_sup'_abs_inner_stdGaussian`, `ProbabilityTheory.integrable_sup'_abs_inner_sq_stdGaussian`, `ProbabilityTheory.integral_sup'_abs_inner_indexed_le`, `ProbabilityTheory.integral_sup'_abs_inner_indexed_le_of_two_le_card`, `ProbabilityTheory.integral_sup'_abs_inner_indexed_sq_le`, `ProbabilityTheory.integral_sup'_abs_inner_indexed_sq_le_of_two_le_card`, `ProbabilityTheory.integral_sup'_abs_inner_le`, `ProbabilityTheory.integral_sup'_abs_inner_le_of_two_le_card`, `ProbabilityTheory.integral_sup'_abs_inner_sq_le`, `ProbabilityTheory.integral_sup'_abs_inner_sq_le_of_two_le_card`, `ProbabilityTheory.integral_abs_inner_max_le`, `ProbabilityTheory.integral_abs_inner_max_sq_le`: first- and second-moment upper bounds for maxima of Gaussian linear observables.
- `ProbabilityTheory.exists_stdGaussian_shift_witness_fin_two`, `ProbabilityTheory.exists_dual_sudakov_witness_fin_two`, `ProbabilityTheory.exists_dual_sudakov_cover_empty`: concrete non-vacuity and zero-dimensional witnesses on `EuclideanSpace ℝ (Fin 2)` and `EuclideanSpace ℝ Empty`.

**Literature-linked results**

- *theorem, exact match* — Proves the symmetric Gaussian shift lower bound, dual Sudakov packing-entropy minoration on Euclidean spaces, and Gaussian maximal inequalities. (29 declarations; Pajor & Tomczak-Jaegermann 1986; Cameron & Martin 1944; Bogachev 1998)

**Sources**: [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Pajor & Tomczak-Jaegermann 1986](https://doi.org/10.1090/s0002-9939-1986-0845980-8), *Subspaces of Small Codimension of Finite-Dimensional Banach Spaces*; [Cameron & Martin 1944](https://doi.org/10.2307/1969276), *Transformations of Wiener Integrals Under Translations*; [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*


### Fernique–Talagrand Integral Functional and $\gamma_2$ Equivalence

`PaperLib.Probability.GenericChaining.FerniqueIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GenericChaining/FerniqueIntegral.lean) · 28 public theorems · 7 definitions · 677 lines

Flags: 1 formalization caveat

Develops the measure-theoretic Fernique–Talagrand majorizing measure integral $\int_0^{\mathrm{diam}(T)} \sqrt{\log_2(1 / \mu(\overline{B}(t, \varepsilon)))}\,d\varepsilon$, Bednorz's averaged functional, two-sided equivalence with Talagrand's $\gamma_2$ functional on finite metric spaces, and Fernique's majorizing measure upper bound for sub-Gaussian processes.

**Main declarations**

- **Fernique & Bednorz functionals**: `ferniqueIntegrand`, `ferniqueIntegral`, `ferniqueIntegralReal`, `bednorzFunctional`, `ferniqueIntegrand_anti`, `measurable_ferniqueIntegrand`, `ferniqueIntegral_Ioo_eq`, `ferniqueIntegral_Icc_eq`, `bednorzFunctional_dirac`, `iSup_ferniqueIntegral_eq_iSup_bednorzFunctional`.
- **Equivalence with $\gamma_2$ & Fernique upper bound**: `ofReal_diam_le_three_mul_iSup_ferniqueIntegral`, `ennrealGamma_two_le_three_mul_ennrealGamma2`, `ferniqueGammaUpperConst`, `ennrealGamma2_le_const_mul_iSup_ferniqueIntegral`, `ennrealGamma_two_le_const_mul_iSup_ferniqueIntegral`, `gammaFunctional_two_le_const_mul_iSup_ferniqueIntegral`, `ferniqueGammaLowerConst`, `iInf_iSup_ferniqueIntegral_le_const_mul_ennrealGamma2`, `ferniqueSubgaussianConst`, `integral_sup'_abs_sub_le_const_mul_iSup_ferniqueIntegral`, `integral_sup'_le_const_mul_iInf_iSup_ferniqueIntegral`.

**Literature-linked results**

- *theorem, close match* — Establishes two-sided equivalence between the Fernique-Talagrand majorizing measure integral and Talagrand's gamma_2 functional on finite metric spaces. (28 declarations; Fernique 1975; Talagrand 2014; Talagrand 1996)

**Sources**: [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Fernique 1975](https://doi.org/10.1007/bfb0080190), *Regularité des trajectoires des fonctions aléatoires gaussiennes*; [Talagrand 2014](https://doi.org/10.1007/978-3-642-54075-2), *Upper and Lower Bounds for Stochastic Processes*; [Talagrand 1996](https://doi.org/10.1214/aop/1065725175), *Majorizing measures: the generic chaining*


### Fernique–Talagrand Majorizing Measure Theorem

`PaperLib.Probability.GenericChaining.FerniqueTalagrand` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GenericChaining/FerniqueTalagrand.lean) · 30 public theorems · 5 definitions · 1,374 lines

Flags: 1 formalization caveat

Proves the dimension-free, universal-constant Fernique–Talagrand majorizing measure theorem for canonical Gaussian processes on any finite-dimensional real inner product space `E` under `stdGaussian E`, together with dimension-free convex-hull invariance of `γ₂` on arbitrary subsets.

**Main declarations**

- **Gaussian width & Borell–TIS concentration**: `gaussianWidthFinset`, `gaussianLogSumExp`, `hasSubgaussianMGF_sup'_inner_sub_integral`, `integral_sup'_gaussianWidthFinset_sub_le`.
- **Sudakov–Fernique & Sudakov minoration**: `sudakov_fernique_le`, `const_mul_sqrt_log_le_integral_sup'_pi_gaussian`, `sudakov_minoration_inner`.
- **Fernique–Talagrand & convex-hull invariance**: `ferniqueTalagrandUpperConst`, `ferniqueTalagrandLowerConst`, `gamma2_le_const_mul_gaussianWidthFinset`, `gaussianWidthFinset_le_six_mul_gamma2`, `fernique_talagrand_two_sided`, `ennrealGamma2_convexHull_le_const_mul_ennrealGamma2`, `gamma2_convexHull_set_le_const_mul_gamma2`, `gamma2_convexHull_le_const_mul_gamma2`, `gamma2_le_const_mul_gamma2_of_subset_convexHull`, `exists_fernique_talagrand_witness_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Proves the dimension-free Fernique-Talagrand majorizing measure theorem equating Gaussian width up to universal constants with gamma_2, plus convex-hull invariance of gamma_2. (30 declarations; Talagrand 1987; Fernique 1975; Talagrand 2014; Talagrand 1996)

**Sources**: [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Talagrand 1987](https://doi.org/10.1007/bf02392556), *Regularity of Gaussian processes*; [Fernique 1975](https://doi.org/10.1007/bfb0080190), *Regularité des trajectoires des fonctions aléatoires gaussiennes*; [Talagrand 2014](https://doi.org/10.1007/978-3-642-54075-2), *Upper and Lower Bounds for Stochastic Processes*; [Talagrand 1996](https://doi.org/10.1214/aop/1065725175), *Majorizing measures: the generic chaining*


### General Talagrand $\gamma_\alpha$ Functionals, Dudley Integral, and Splicing Transfer

`PaperLib.Probability.GenericChaining.GammaAlpha` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GenericChaining/GammaAlpha.lean) · 40 public theorems · 13 definitions · 1,457 lines

Flags: 1 formalization caveat

Extends `PaperLib.Probability.GenericChaining.Defs` to general Talagrand functionals $\gamma_\alpha(T, d)$ ($\alpha > 0$) on pseudo-$K$-quasimetric spaces.

**Main declarations**

- **General $\gamma_\alpha$ functional**: `ennrealCellCostAlpha`, `ennrealGammaAlpha`, `gammaAlpha`, `quasiEDiam_le_ennrealGammaAlpha`, `ennrealGammaAlpha_mono`, `ennrealGammaAlpha_le_of_lipschitz`, `ennrealGammaAlpha_const_mul`, `IsPseudoQuasiMetric.ennrealGammaAlpha_le_dyadicEntropy`.
- **Dudley integral & counterexample**: `metricEntropyIntegrand`, `dudleyAlphaConst`, `ennrealGammaAlpha_dist_le_const_mul_lintegral_metricEntropy`, `ennrealGammaAlpha_dist_le_const_mul_lintegral_metricEntropy_Ioo`, `not_lintegral_metricEntropy_le_const_mul_gammaAlpha`.
- **Splicing transfer & witnesses**: `localPolyConst`, `splicingTransferConst`, `ennrealGammaAlpha_le_of_near_localPolyCover`, `ennrealGammaAlpha_le_of_cthickening_localPolyCover`, `ennrealGammaAlpha_univ_fin2_discrete`, `gammaAlpha_univ_fin2_discrete`.

**Literature-linked results**

- *theorem, close match* — Proves specialization at alpha = 2, generalized Dudley entropy-integral bounds, and multiscale partition-splicing transfer inequalities for gamma_alpha. (40 declarations; Talagrand 2014; Talagrand 2005; Dirksen 2015; Dudley 1967)

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Talagrand 2014](https://doi.org/10.1007/978-3-642-54075-2), *Upper and Lower Bounds for Stochastic Processes*; [Talagrand 2005](https://doi.org/10.1007/3-540-27499-5), *The Generic Chaining*; [Dirksen 2015](https://doi.org/10.1214/ejp.v20-3760), *Tail bounds via generic chaining*; [Dudley 1967](https://doi.org/10.1016/0022-1236(67)90017-1), *The sizes of compact subsets of Hilbert space and continuity of Gaussian processes*


### Suprema of Gaussian Chaos Processes: Definitions, Second Moments, and Decoupling

`PaperLib.Probability.GenericChaining.GaussianChaos` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GenericChaining/GaussianChaos.lean) · 38 public theorems · 4 definitions · 1,056 lines

Flags: 3 formalization caveats

This module develops the foundational definitions, exact second-moment identities, and Gaussian decoupling infrastructure for the Krahmer–Mendelson–Rauhut (2014) inequality for suprema of real and proper complex Gaussian chaos processes `sup_{A ∈ 𝒜} |‖A ξ‖₂² - ‖A‖_F²|`. The finite-set `L^p` generic chaining bootstrap (`finset_real_gaussianChaos_lp_le`), exponential tail bounds, extension to bounded matrix sets, and the complex chaos theorem via realification are proved in `PaperLib.Probability.GenericChaining.GaussianChaosTail`.

**Main declarations**

- `ProbabilityTheory.matrixFrobRadius`, `ProbabilityTheory.matrixOpRadius`, `ProbabilityTheory.matrixOpDist`, `ProbabilityTheory.matrixChaosSup`: Frobenius and `ℓ²`-operator radii, operator distance, and Gaussian chaos supremum on sets of matrices over an `RCLike` field `𝕜` (using canonical `Matrix.matrixFrobNorm`).
- `ProbabilityTheory.integral_norm_sq_mulVec_pi_gaussianReal`, `ProbabilityTheory.map_sqrt_two_complexToRealPi_properComplexGaussianMeasure`, `ProbabilityTheory.matrixFrobNorm_realifyScaled`, `ProbabilityTheory.norm_sq_mulVec_realifyScaled`, `ProbabilityTheory.integral_norm_sq_mulVec_properComplexGaussianMeasure`: exact second-moment identity `𝔼[‖A ξ‖₂²] = ‖A‖_F²` for standard real and proper complex Gaussian vectors and the realification bridge lemmas.
- `ProbabilityTheory.integrable_rpow_of_subgaussian_tail`, `ProbabilityTheory.integrable_norm_mulVec_rpow_pi_gaussianReal`, `ProbabilityTheory.integrable_finset_chaos_rpow`, `ProbabilityTheory.decoupling_finset_real_gaussianChaos_lp_le`, `ProbabilityTheory.measureReal_abs_inner_gt_pi_gaussianReal`, `ProbabilityTheory.integral_abs_inner_rpow_le_pi_gaussianReal`, `ProbabilityTheory.norm_mulVec_lp_le_pi_gaussianReal`, `ProbabilityTheory.inner_mulVec_eq_dot_transpose`, `ProbabilityTheory.norm_transpose_mulVec_le`, `ProbabilityTheory.single_matrix_decoupled_lp_le`: reusable sub-Gaussian `L^p` tail integration, Gaussian orthogonal decoupling for finite-set matrix chaos, linear/norm `L^p` Gaussian moment bounds, and single-matrix decoupled bounds.

**Literature-linked results**

- *theorem, close match* — Establishes exact second-moment identities, realification reductions for complex matrices, and decoupling bounds for quadratic Gaussian chaos processes. (38 declarations; Krahmer, Mendelson & Rauhut 2014; Talagrand 2014; Latała 2006)

**Sources**: [Foucart & Rauhut 2013](https://doi.org/10.1007/978-0-8176-4948-7), *A Mathematical Introduction to Compressive Sensing*; [de la Peña & Giné 1999](https://doi.org/10.1007/978-1-4612-0537-1), *Decoupling: From Dependence to Independence*; [Krahmer, Mendelson & Rauhut 2014](https://doi.org/10.1002/cpa.21504), *Suprema of Chaos Processes and the Restricted Isometry Property*; [Talagrand 2014](https://doi.org/10.1007/978-3-642-54075-2), *Upper and Lower Bounds for Stochastic Processes*; [Latała 2006](https://doi.org/10.1214/009117906000000421), *Estimates of moments and tails of Gaussian chaoses*


### Suprema of Gaussian Chaos Processes: `L^p` Bootstrap and Exponential Tail Bounds

`PaperLib.Probability.GenericChaining.GaussianChaosTail` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GenericChaining/GaussianChaosTail.lean) · 11 public theorems · 0 definitions · 1,380 lines

This module completes the Krahmer–Mendelson–Rauhut (2014) inequality for suprema of real and proper complex Gaussian chaos processes `sup_{A ∈ 𝒜} |‖A ξ‖₂² - ‖A‖_F²|`, building on `PaperLib.Probability.GenericChaining.GaussianChaos`.

**Main declarations**

- `ProbabilityTheory.finset_real_gaussianChaos_lp_le`: finite-set real `L^p` (`p ≥ 1`) bootstrap.
- `ProbabilityTheory.ennrealGamma_two_matrixOpDist_ne_top`, `ProbabilityTheory.gammaFunctional_two_matrixOpDist_image_le`: finiteness of `γ_2(𝒜, d_op)` on bounded sets and Lipschitz pushforward bridge to `MajorizingMeasure`.
- `ProbabilityTheory.measurable_matrixChaosSup`: Borel measurability of `matrixChaosSup 𝒜`.
- `ProbabilityTheory.gaussianChaos_real_tail_le`, `ProbabilityTheory.exists_gaussianChaos_real_tail_le`: real KMR exponential tail bound.
- `ProbabilityTheory.l2_opNorm_realify`, `ProbabilityTheory.l2_opNorm_realifyScaled`: exact `ℓ²`-operator norm identities for realification and its `1 / √2` rescaling.
- `ProbabilityTheory.gaussianChaos_complex_tail_le`, `ProbabilityTheory.exists_gaussianChaos_complex_tail_le`: complex KMR exponential tail bound.
- `ProbabilityTheory.exists_gaussianChaos_complex_witness`: `Fin 2` non-vacuity witness.

**Literature-linked results**

- *theorem, exact match* — Proves the Krahmer-Mendelson-Rauhut Lp moment bootstrap and exponential tail bounds for suprema of real and proper complex quadratic Gaussian chaos processes. (11 declarations; Krahmer, Mendelson & Rauhut 2014; Talagrand 2014; Latała 2006)

**Sources**: [Foucart & Rauhut 2013](https://doi.org/10.1007/978-0-8176-4948-7), *A Mathematical Introduction to Compressive Sensing*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Krahmer, Mendelson & Rauhut 2014](https://doi.org/10.1002/cpa.21504), *Suprema of Chaos Processes and the Restricted Isometry Property*; [Talagrand 2014](https://doi.org/10.1007/978-3-642-54075-2), *Upper and Lower Bounds for Stochastic Processes*; [Latała 2006](https://doi.org/10.1214/009117906000000421), *Estimates of moments and tails of Gaussian chaoses*


### Talagrand's Growth Functional Theorem and Truncated Chaining Corollaries

`PaperLib.Probability.GenericChaining.GrowthFunctional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GenericChaining/GrowthFunctional.lean) · 44 public theorems · 12 definitions · 1,442 lines

Flags: 1 formalization caveat

Reusable Layer 3 theory of Talagrand's growth-functional method for bounding $\gamma_2(T, d)$ on any pseudo-$K$-quasimetric space (`IsPseudoQuasiMetric d K`, arbitrary `T : Set X`):

1. **Separated set families & packing-covering duality**: `IsSeparatedSetFamily` (one-sided), `IsTwoSidedSeparatedSetFamily` (two-sided), pairwise disjointness for $r > 2 K$, ratio monotonicity, and `IsPseudoQuasiMetric.exists_quasiCover_of_forall_not_separated`.
2. **Multiscale growth conditions & horizon**: `SatisfiesTwoSidedGrowthCondition`, `SatisfiesGrowthCondition`, `SatisfiesTruncatedTwoSidedGrowthCondition`, `SatisfiesTruncatedGrowthCondition`, `exists_add_le_iff_inf'_add_le`, and `growthHorizon k`.
3. **Talagrand's Growth Functional Theorem**: greedy tree with 3-scale telescoping (`R (j + 3) ≤ a_j / r` under sharp `4 * K ^ 2 ≤ r`): two-sided `200 * (r / c_star) * F 0 T + 50 * K * quasiDiam d T`; one-sided (all `r ≥ 4` via `r' = K ^ 2 * r`) `200 * (K ^ 2 * r / c_star) * F 0 T + 50 * K * quasiDiam d T`.
4. **Truncated Growth Functional Corollaries**: tail-sum extension beyond `growthHorizon k` (`+ 1200 * r * L` two-sided, `+ 1200 * K ^ 2 * r * L` one-sided).
5. **Non-vacuity & sharpness witnesses**: `Fin 4` discrete metric witness exercising `h = 0`, sharpness of `2 * K < r` (`K = 2, r = 4` on `ℝ`), concrete `growthHorizon` values, and negative non-tautology witnesses on `Fin 2` and `Fin 4`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsSeparatedSetFamily`, `isSeparatedSetFamily_iff`, `IsTwoSidedSeparatedSetFamily`, `isTwoSidedSeparatedSetFamily_iff`, `IsTwoSidedSeparatedSetFamily.toOneSided`, `IsSeparatedSetFamily.mono_sets`, `IsTwoSidedSeparatedSetFamily.mono_sets`, `IsSeparatedSetFamily.anti_radius_param`, `IsTwoSidedSeparatedSetFamily.toOneSided_of_le`, `IsPseudoQuasiMetric.pairwiseDisjoint_of_isSeparatedSetFamily`, `IsPseudoQuasiMetric.exists_quasiCover_of_forall_not_separated`, `SatisfiesTwoSidedGrowthCondition`, `satisfiesTwoSidedGrowthCondition_iff`, `SatisfiesGrowthCondition`, `satisfiesGrowthCondition_iff`, `SatisfiesTruncatedTwoSidedGrowthCondition`, `satisfiesTruncatedTwoSidedGrowthCondition_iff`, `SatisfiesTruncatedGrowthCondition`, `satisfiesTruncatedGrowthCondition_iff`, `SatisfiesTwoSidedGrowthCondition.anti_level_of_le`, `exists_add_le_iff_inf'_add_le`, `SatisfiesGrowthCondition.toTwoSided_of_le`, `SatisfiesGrowthCondition.toTwoSided`, `SatisfiesTwoSidedGrowthCondition.toTruncated`, `SatisfiesGrowthCondition.toTruncated`, `SatisfiesTruncatedGrowthCondition.toTwoSided_of_le`, `growthHorizon`, `bddAbove_growthHorizon_set`, `growthHorizon_eq_sSup_rpow`, `le_growthHorizon_of_two_mul_two_pow_le`, `lt_two_mul_two_pow_of_growthHorizon_lt`, `le_growthHorizon_of_rpow_two_pow_le`, `rpow_lt_rpow_two_pow_of_growthHorizon_lt`, `IsPseudoQuasiMetric.ennrealGamma2_le_of_twoSidedGrowth`, `IsPseudoQuasiMetric.gamma2_le_of_twoSidedGrowth`, `IsPseudoQuasiMetric.ennrealGamma2_le_of_growth`, `IsPseudoQuasiMetric.gamma2_le_of_growth`, `IsPseudoQuasiMetric.ennrealGamma2_le_of_truncatedTwoSidedGrowth`, `IsPseudoQuasiMetric.gamma2_le_of_truncatedTwoSidedGrowth`, `IsPseudoQuasiMetric.ennrealGamma2_le_of_truncatedGrowth` …

**Literature-linked results**

- *theorem, exact match* — Proves Talagrand's growth-functional theorem bounding gamma_2(T, d) on pseudo-quasimetric spaces under full and truncated growth conditions. (44 declarations; Talagrand 2014; Talagrand 2005; Talagrand 1996)

**Sources**: [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Talagrand 2014](https://doi.org/10.1007/978-3-642-54075-2), *Upper and Lower Bounds for Stochastic Processes*; [Talagrand 2005](https://doi.org/10.1007/3-540-27499-5), *The Generic Chaining*; [Talagrand 1996](https://doi.org/10.1214/aop/1065725175), *Majorizing measures: the generic chaining*


### Gaussian Half-Space Covering from Majorizing Measures

`PaperLib.Probability.GenericChaining.HalfSpaceCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GenericChaining/HalfSpaceCover.lean) · 36 public theorems · 1 definitions · 1,424 lines

This module establishes Talagrand's Gaussian half-space covering theorem for bounded subsets of `Fin d → ℝ` as a geometric consequence of the Majorizing Measures Theorem: whenever a bounded set `T ⊆ Fin d → ℝ` has pointwise nonnegative linear suprema `sup_{t ∈ T} ∑ i, t i * g i ≥ 0` and strictly positive Gaussian expectation `E = ∫ g, sup_{t ∈ T} ∑ i, t i * g i ∂γ_d > 0`, for every `ε > 0` there exists a dimension-free constant `L = L(ε) > 0` such that the upper excursion set `{g | L * E ≤ sup_{t ∈ T} ∑ i, t i * g i}` is covered by a sequence of closed affine half-spaces of total standard Gaussian measure at most `ε`. We also establish origin-containing, symmetric, and random-vector corollaries, together with standard Lean axioms non-vacuity and sharpness counterexamples showing that both `0 < E` and `∀ g, 0 ≤ sup_{t ∈ T} ∑ i, t i * g i` are essential.

**Main declarations**

- `ProbabilityTheory.IsClosedHalfSpace`, `isClosedHalfSpace_def`, `IsClosedHalfSpace.nonempty`, `IsClosedHalfSpace.ne_univ`, `not_isClosedHalfSpace_empty`, `not_isClosedHalfSpace_univ`, `not_isClosedHalfSpace_fin_zero`, `IsClosedHalfSpace.isClosed`, `IsClosedHalfSpace.measurableSet`, `IsClosedHalfSpace.convex`, `IsClosedHalfSpace.not_isBounded`, `isClosedHalfSpace_iff_exists_norm_sq_eq_one`: closed affine half-spaces in `Fin d → ℝ` and their unit-normal characterization.
- `ProbabilityTheory.hasLaw_sum_mul_pi_gaussianReal`, `hasLaw_sum_mul_pi_gaussianReal_of_sum_sq_eq_one`, `map_sum_mul_pi_gaussianReal_of_sum_sq_eq_one`, `measure_halfSpace_pi_gaussianReal_of_sum_sq_eq_one`, `measureReal_halfSpace_pi_gaussianReal_of_sum_sq_eq_one`, `measureReal_Ici_gaussianReal_zero`, `measureReal_Ici_gaussianReal_pos`, `measureReal_Ici_gaussianReal_le_exp`, `half_sub_le_measureReal_Ici_gaussianReal`, `nonneg_of_measureReal_Ici_gaussianReal_le_half`, `measureReal_halfSpace_pi_gaussianReal_le_exp_of_sum_sq_eq_one`, `measureReal_halfSpace_pi_gaussianReal_le_exp`, `nonneg_of_measureReal_halfSpace_pi_gaussianReal_le_half`: exact standard Gaussian half-space laws, median identity, sub-Gaussian tail bounds, and positivity of the threshold when mass is at most `1 / 2`.
- `ProbabilityTheory.integrable_sSup_inner_pi_gaussianReal`, `exists_isClosedHalfSpace_cover_sSup_gaussian_of_eps`, `exists_isClosedHalfSpace_cover_sSup_gaussian`, `exists_isClosedHalfSpace_cover_sSup_gaussian_of_zero_mem`, `exists_isClosedHalfSpace_cover_sSup_gaussian_of_symm`, `exists_isClosedHalfSpace_cover_sSup_of_hasLaw_gaussian_of_eps`, `exists_isClosedHalfSpace_cover_sSup_of_hasLaw_gaussian`: Talagrand's Gaussian half-space covering theorem and its origin-containing, symmetric, and random-vector corollaries.
- `ProbabilityTheory.exists_isClosedHalfSpace_fin_two`, `exists_not_isClosedHalfSpace_fin_two`, `exists_halfSpace_cover_unit_ball_witness`, `not_exists_halfSpace_cover_singleton_zero`, `exists_two_point_not_exists_halfSpace_cover`: non-vacuity witnesses and sharpness counterexamples refuting the covering theorem when either `0 < E` or `∀ g, 0 ≤ sSup ...` is omitted.

**Literature-linked results**

- *theorem, close match* — Proves Talagrand's Gaussian half-space covering theorem from the majorizing measures theorem for bounded sets with nonnegative Gaussian suprema. (36 declarations; Talagrand 2014; Talagrand 2005; Talagrand 1987)

**Sources**: [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Talagrand 2014](https://doi.org/10.1007/978-3-642-54075-2), *Upper and Lower Bounds for Stochastic Processes*; [Talagrand 2005](https://doi.org/10.1007/3-540-27499-5), *The Generic Chaining*; [Talagrand 1987](https://doi.org/10.1007/bf02392556), *Regularity of Gaussian processes*


### Latała's Gaussian Chaos Moment and Tail Inequalities

`PaperLib.Probability.GenericChaining.LatalaChaos` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GenericChaining/LatalaChaos.lean) · 6 public theorems · 0 definitions · 479 lines

Flags: **1 megatheorem** (stated, not proved) · 2 results depend on megatheorems

Canonical higher-order Gaussian chaos moment inequality (Latała 2006), its `L^2` and exponential tail `@[megatheorem_corollary]` consequences, and base cases and sharpness (under standard Lean axioms) counterexamples.

**Megatheorems (literature results taken as axioms)**

- `latala_gaussian_chaos_moments_le` — Latała's Gaussian chaos moment inequality [Latała 2006; Boucheron, Lugosi & Massart 2013]

**Main declarations**

- **Canonical megatheorem**: `ProbabilityTheory.latala_gaussian_chaos_moments_le`: for `q ≥ 2`, there exists `L_q > 0` bounding `‖decoupledGaussianChaos a‖_{L^p}` for all `p ≥ 2` by `L_q * ∑ P, p ^ (|P| / 2) * tensorPartitionNorm a P`.
- **`@[megatheorem_corollary]` consequences**:
- `ProbabilityTheory.latala_gaussian_chaos_l2_le`: `L^2` moment specialization (`p = 2`).
- `ProbabilityTheory.latala_gaussian_chaos_abs_tail_le`: exponential tail bound for `u ≥ 0` via Markov's inequality at `p = max 2 u`.
- **Base cases and sharpness (under standard Lean axioms)**:
- `ProbabilityTheory.latala_gaussian_chaos_moments_two_base`: `q = 2` base case (`L_2 = 16`).
- `ProbabilityTheory.latala_gaussian_chaos_abs_tail_two_base`: `q = 2` exponential tail bound (`K_2 = 64 * exp 1`).
- `ProbabilityTheory.latala_gaussian_chaos_moments_degenerate`: zero-tensor (`a = 0`) and empty-coordinate (`∃ r, n r = 0`) base cases.
- `ProbabilityTheory.not_latala_gaussian_chaos_without_independence`: sharpness counterexample showing that coupled standard Gaussian vectors `g 0 = g 1 ~ N(0, I_m)` with `a = I_m` violate any universal constant `L` at `p = 2` as `m → ∞`.

**Literature-linked results**

- *theorem, exact match* — Axiomatized as a PaperLib megatheorem. States Latała's moment inequality bounding the Lp moments of a decoupled or homogeneous higher-order Gaussian chaos in terms of sums of tensor partition norms. (1 declaration; Latała 2006; Boucheron, Lugosi & Massart 2013)
- *theorem, close match* — Derives L^2 moment bounds, exponential tail corollaries, order-two base cases, and independence-necessity counterexamples for Latała's Gaussian chaos inequality. (6 declarations; Latała 2006; Talagrand 2014)

**Sources**: [de la Peña & Giné 1999](https://doi.org/10.1007/978-1-4612-0537-1), *Decoupling: From Dependence to Independence*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Latała 2006](https://doi.org/10.1214/009117906000000421), *Estimates of moments and tails of Gaussian chaoses*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Talagrand 2014](https://doi.org/10.1007/978-3-642-54075-2), *Upper and Lower Bounds for Stochastic Processes*


### Talagrand's Majorizing Measures Theorem

`PaperLib.Probability.GenericChaining.MajorizingMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GenericChaining/MajorizingMeasure.lean) · 24 public theorems · 8 definitions · 1,403 lines

This module establishes Talagrand's Majorizing Measures Theorem for finite and general bounded subsets of `ℝ^d` under weighted $L_2(\mu)$ metrics.

**Main declarations**

- `ProbabilityTheory.weightedEuclideanDist` (with `_def`, `_self`, `_nonneg`, `_comm`, `_triangle`, `_eq_euclideanDist_mul_sqrt`, `_one`), `map_mul_sqrt_pi_gaussianReal`: weighted $L_2(\mu)$ metric on `Fin d → ℝ` and weighted Gaussian pushforward.
- `ProbabilityTheory.gammaFunctional_two_le_gaussianWidth`, `gaussianWidth_le_gammaFunctional_two`, `majorizing_measures_finset_standard`, `integrable_finset_sup'_weighted_gaussian`, `integral_finset_sup'_weighted_eq_gaussianWidth`, `majorizing_measures_finset_weighted`, `integrable_finset_sup'_abs_weighted_gaussian`, `majorizing_measures_finset_weighted_abs_of_symm`: Talagrand's Majorizing Measures Theorem on finite (and symmetric finite) sets.
- `ProbabilityTheory.integrable_sSup_weighted_gaussian`, `integrable_sSup_abs_weighted_gaussian`, `ennrealGamma_two_weighted_ne_top_of_isBounded`, `gammaFunctional_two_le_integral_sSup_weighted`, `integral_sSup_weighted_le_gammaFunctional_two`, `majorizing_measures_bounded_weighted`, `majorizing_measures_bounded_weighted_abs_of_symm`: Talagrand's Majorizing Measures Theorem on general nonempty bounded (and symmetric) sets.
- `ProbabilityTheory.exists_majorizing_measures_unit_ball_witness`: non-vacuity witness on `Metric.closedBall (0 : Fin 2 → ℝ) 1`.

**Literature-linked results**

- *theorem, exact match* — Proves Talagrand's majorizing measures theorem on finite and general bounded subsets of R^d under weighted Gaussian L2 metrics. (24 declarations; Talagrand 1987; Talagrand 2014; Talagrand 2005; Talagrand 1996)

**Sources**: [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Talagrand 1987](https://doi.org/10.1007/bf02392556), *Regularity of Gaussian processes*; [Talagrand 2014](https://doi.org/10.1007/978-3-642-54075-2), *Upper and Lower Bounds for Stochastic Processes*; [Talagrand 2005](https://doi.org/10.1007/3-540-27499-5), *The Generic Chaining*; [Talagrand 1996](https://doi.org/10.1214/aop/1065725175), *Majorizing measures: the generic chaining*


### Partition-to-Subset Comparison, $\gamma_\alpha$ Subadditivity, and Dirksen's Mixed-Tail Chaining

`PaperLib.Probability.GenericChaining.PartitionBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GenericChaining/PartitionBridge.lean) · 15 public theorems · 1 definitions · 1,161 lines

This module bridges the admissible-partition formulation (`ennrealGammaAlpha`, `gammaAlpha`) and admissible-subset formulation (`ennrealGamma`, `gammaFunctional`) of Talagrand's generic chaining functionals, establishes subadditivity of $\gamma_\alpha$ under addition of distance functions, derives finite-cardinality logarithmic bounds for $\gamma_1$ and $\gamma_2$, and deduces Dirksen's mixed-tail generic chaining integrability and expectation inequalities from Talagrand's two-distance Bernstein chaining theorem.

**Main declarations**

- **Partition-to-subset comparison**: `ProbabilityTheory.ennrealGamma_le_mul_ennrealGammaAlpha`, `ProbabilityTheory.gammaFunctional_le_mul_gammaAlpha_of_ne_top`, `ProbabilityTheory.gammaFunctional_le_mul_gammaAlpha`.
- **Subadditivity of $\gamma_\alpha$**: `ProbabilityTheory.ennrealGammaAlpha_add_le`, `ProbabilityTheory.gammaAlpha_add_le_of_ne_top`, `ProbabilityTheory.gammaAlpha_add_le`.
- **Finite discrete and diameter bounds**: `ProbabilityTheory.gammaAlpha_one_le_mul_log_card`, `ProbabilityTheory.gammaAlpha_discrete_one_le`, `ProbabilityTheory.gammaAlpha_discrete_two_le`, `ProbabilityTheory.gammaAlpha_le_mul_sqrt_log_card`.
- **Dirksen mixed-tail generic chaining**: `ProbabilityTheory.dirksen_mixed_tail_chaining_integrable`, `ProbabilityTheory.dirksen_mixed_tail_chaining`.
- **Finite calculations and sharpness examples**: `ProbabilityTheory.ennrealGammaAlpha_univ_fin4_discrete`, `ProbabilityTheory.gammaAlpha_univ_fin4_discrete`, `ProbabilityTheory.gammaFunctional_univ_fin4_discrete`, `ProbabilityTheory.gammaAlpha_not_subadditive_fin5`, `ProbabilityTheory.not_integrable_mixed_tail_of_infinite_measure`.

**Literature-linked results**

- *theorem, exact match* — Bridges admissible-partition and admissible-subset gamma_alpha functionals, proves subadditivity of gamma_alpha, and establishes Dirksen's mixed-tail generic chaining bounds. (15 declarations; Dirksen 2015; Talagrand 2014; Talagrand 2005)

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Dirksen 2015](https://doi.org/10.1214/ejp.v20-3760), *Tail bounds via generic chaining*; [Talagrand 2014](https://doi.org/10.1007/978-3-642-54075-2), *Upper and Lower Bounds for Stochastic Processes*; [Talagrand 2005](https://doi.org/10.1007/3-540-27499-5), *The Generic Chaining*


### Tensor Partition Norms and Decoupled Gaussian Chaos Bounds

`PaperLib.Probability.GenericChaining.PartitionNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GenericChaining/PartitionNorm.lean) · 46 public theorems · 12 definitions · 822 lines

Formalizes Latała's (2006) tensor partition norms `‖A‖_{\mathcal{P}}` on order-`q` real tensors, norm/continuity/measurability/separability properties, `q = 2` matrix identifications, decoupled Gaussian chaos processes, and the `q = 2` Latała `L^p` moment inequality.

**Main declarations**

- `ProbabilityTheory.TensorCoord`, `ProbabilityTheory.BlockCoord`, `ProbabilityTheory.tensorBlockRestrict`, `ProbabilityTheory.tensorBlockSplitEquiv`, `ProbabilityTheory.tensorFrobNorm`, `ProbabilityTheory.tensorPartitionNorm` (norm, continuity, measurability, metric equivalence, `tensorPartitionNorm_indiscrete`, `separable_range_tensor`)
- `ProbabilityTheory.finpartition_fin_two_eq`, `ProbabilityTheory.sum_finpartition_fin_two`, `ProbabilityTheory.matrixOfFinTwoTensor`, `ProbabilityTheory.tensorPartitionNorm_fin_two_indiscrete`, `ProbabilityTheory.tensorPartitionNorm_fin_two_discrete`
- `ProbabilityTheory.decoupledGaussianChaos` (`abs_decoupledGaussianChaos_sub_le`, zero-mean), `ProbabilityTheory.latala_gaussian_chaos_moments_two_le`, `ProbabilityTheory.exists_fin_two_partitionNorm_witness`

**Literature-linked results**

- *theorem, close match* — Establishes seminorm, continuity, and order-two operator/Frobenius identifications for tensor partition norms together with the order-two Latała moment inequality. (46 declarations; Latała 2006; Boucheron, Lugosi & Massart 2013)

**Sources**: [de la Peña & Giné 1999](https://doi.org/10.1007/978-1-4612-0537-1), *Decoupling: From Dependence to Independence*; [Foucart & Rauhut 2013](https://doi.org/10.1007/978-0-8176-4948-7), *A Mathematical Introduction to Compressive Sensing*; [Latała 2006](https://doi.org/10.1214/009117906000000421), *Estimates of moments and tails of Gaussian chaoses*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*


### Pointwise Ball-Mass Functionals and Measure-Generated Admissible Chains

`PaperLib.Probability.GenericChaining.PointwiseMeasureChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GenericChaining/PointwiseMeasureChain.lean) · 15 public theorems · 5 definitions · 788 lines

Foundational pointwise Fernique–Talagrand ball-mass functional, joint measurability, ambient measure restriction onto finite subsets via measurable nearest-point projection, and single-metric measure-generated pointwise admissible chains.

**Main declarations**

- **Metric separability**: `SeparableFor`, `separableFor_def`, `separableFor_iff`, `SeparableFor.subset`, `separableFor_dist_iff_separableSpace`.
- **Pointwise ball-mass functional**: `pointwiseBallMassFunctional`, `pointwiseBallMassFunctional_def`, `pointwiseBallMassFunctional_apply`, `pointwiseBallMassFunctional_eq_zero_of_dist_nonpos`, `pointwiseBallMassFunctional_eq_zero_of_dist_eq_zero`, `IsPseudoQuasiMetric.pointwiseBallMassFunctional_self`, `pointwiseBallMassFunctional_mono_measure`, `pointwiseBallMassFunctional_const_mul`.
- **Measurability**: `measurableSet_quasiClosedBall`, `measurable_measure_quasiClosedBall`, `measurable_pointwiseBallMassFunctional`.
- **Ambient measure restriction**: `exists_probMeasure_finset_ball_mass_le`.
- **Pointwise measure-generated admissible chains**: `pointwiseChainConst`, `pointwiseChainConst_def`, `pointwiseChainConst_pos`, `exists_admissibleSeq_pointwise_le`.

**Literature-linked results**

- *theorem, close match* — Establishes joint measurability, nearest-point measure projection onto finite subsets, and construction of admissible chains controlled by pointwise ball-mass integrals. (16 declarations; Fernique 1975; Talagrand 2014; Talagrand 1996)

**Sources**: [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Fernique 1975](https://doi.org/10.1007/bfb0080190), *Regularité des trajectoires des fonctions aléatoires gaussiennes*; [Talagrand 2014](https://doi.org/10.1007/978-3-642-54075-2), *Upper and Lower Bounds for Stochastic Processes*; [Talagrand 1996](https://doi.org/10.1214/aop/1065725175), *Majorizing measures: the generic chaining*


### Sub-Gaussian Matrix Deviation and Sample Covariance Quadratic-Form Supremum

`PaperLib.Probability.GenericChaining.SubgaussianCovariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GenericChaining/SubgaussianCovariance.lean) · 22 public theorems · 3 definitions · 1,338 lines

Flags: 1 formalization caveat

This module proves Vershynin's sub-Gaussian matrix deviation inequality and Pilanci–Wainwright's sample covariance quadratic-form supremum bound for mutually independent isotropic `σ`-sub-Gaussian random vectors on `Fin d → ℝ`, entirely from first principles via Talagrand's additive bounded-set generic chaining (`BoundedAdditiveBernstein`) and Majorizing Measures (`MajorizingMeasure`).

**Main declarations**

- `ProbabilityTheory.gaussianAbsWidth` (with `_def`, `_empty`, `_nonneg`, `_mono`, `_finset_le_sqrt_log`, `gammaFunctional_two_le_gaussianAbsWidth`): the absolute Gaussian width `W(Y) = 𝔼_{g ~ N(0, I_d)}[sup_{η ∈ Y} |⟨g, η⟩|]` on `Fin d → ℝ`.
- `ProbabilityTheory.empCovSqrtNorm`, `ProbabilityTheory.empCovQuadDev` (with `_def`, `_nonneg`, `empCovQuadDev_eq_sq_sub`, `abs_empCovQuadDev_le_of_abs_empCovSqrtNorm_sub_one_le`, `continuous_empCovSqrtNorm`, `continuous_empCovQuadDev`): empirical normalized Euclidean norm and quadratic-form covariance deviation processes.
- `ProbabilityTheory.hasTwoSidedSubGammaMGF_mul_sub_integral_of_hasSubgaussianMGF`: polarization sub-gamma MGF bound `(1024 * K₁^2 * K₂^2, 8 * K₁ * K₂)` for `U * V - ∫ U * V`.
- `ProbabilityTheory.one_le_sigma_of_isotropic`: isotropy lower bound `1 ≤ σ` for an isotropic `σ`-sub-Gaussian vector when `1 ≤ d` and `1 ≤ n`.
- `ProbabilityTheory.measureReal_abs_empCovSqrtNorm_sub_one_ge_le`: all-regime sub-Gaussian Euclidean norm concentration for a single unit direction `η`.
- `ProbabilityTheory.hasBernsteinIncrements_empCovSqrtNorm`: purely sub-Gaussian increments (`d₁ = 0`, `d₂ x y = (257 * σ^2 / √n) * euclideanDist d x y`) of `empCovSqrtNorm` on the unit sphere `{η : Fin d → ℝ | euclideanDist d η 0 = 1}`.
- `ProbabilityTheory.subgaussian_empCovSqrtNorm_sup_tail_lt`: **Vershynin's sub-Gaussian matrix deviation inequality** on arbitrary nonempty subsets of the Euclidean unit sphere.
- `ProbabilityTheory.subgaussian_empCovQuadDev_sup_tail_lt`, `ProbabilityTheory.pilanci_wainwright_quadDev_sup_le`, `ProbabilityTheory.pilanci_wainwright_quadDev_sup_le_of_le_sq`: **Pilanci–Wainwright quadratic-form sample covariance deviation inequalities** (general all-`u`, `δ ∈ (0, 1]`, and `δ ∈ (0, σ^2]` regimes).
- `ProbabilityTheory.exists_subgaussian_cov_witness`: positive non-vacuity witness on `Fin 2 → ℝ` with standard Gaussian vectors.

**Literature-linked results**

- *theorem, close match* — Proves Vershynin's sub-Gaussian matrix deviation inequality and Pilanci-Wainwright's sample covariance quadratic-form supremum bound via generic chaining. (22 declarations; Vershynin 2018; Wainwright 2019; Pilanci & Wainwright 2014)

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Foucart & Rauhut 2013](https://doi.org/10.1007/978-0-8176-4948-7), *A Mathematical Introduction to Compressive Sensing*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Wainwright 2019](https://doi.org/10.1017/9781108627771), *High-Dimensional Statistics*; [Pilanci & Wainwright 2014](https://doi.org/10.1109/isit.2014.6874967), *Randomized Sketches of Convex Programs With Sharp Guarantees*


### Gaussian Width, Sudakov Minoration, Borell–TIS Concentration, and Talagrand's Growth Condition

`PaperLib.Probability.GenericChaining.SudakovGrowth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GenericChaining/SudakovGrowth.lean) · 19 public theorems · 8 definitions · 1,479 lines

Flags: 1 formalization caveat

Finite-dimensional Gaussian geometry for Talagrand's majorizing measures theorem on `Fin d → ℝ`: Euclidean distance and Gaussian width, Sudakov minoration with explicit constant `1 / 200`, Borell–TIS sub-Gaussian concentration for finite Gaussian maxima via Log-Sum-Exp smoothing and the Maurey–Pisier inequality, Talagrand's growth condition, and Talagrand's abstract partitioning tree construction yielding an admissible chaining sequence controlled by `gaussianWidth`.

**Main declarations**

- `ProbabilityTheory.euclideanDist`, `euclideanDist_def`, `euclideanDist_nonneg`, `euclideanDist_self`, `euclideanDist_comm`, `euclideanDist_triangle`, `euclideanDist_eq_norm_toLp_sub`.
- `ProbabilityTheory.gaussianWidth`, `gaussianWidth_def`, `gaussianWidth_empty`, `gaussianWidth_singleton`, `gaussianWidth_nonneg`, `gaussianWidth_mono`, `gaussianWidth_translate`.
- `ProbabilityTheory.sudakov_minoration`: Sudakov minoration (`c_S = 1 / 200`).
- `ProbabilityTheory.hasSubgaussianMGF_sup'_sub_integral_pi_gaussianReal`: Borell–TIS sub-Gaussian concentration for finite Gaussian maxima.
- `ProbabilityTheory.talagrand_growth_condition`: Talagrand's growth condition (`r₀ = 1600`, `c_G = 1 / 400`).
- `ProbabilityTheory.exists_admissible_chaining_le_gaussianWidth`: Talagrand's abstract partitioning theorem (`C_MM = 200000000`).
- `ProbabilityTheory.exists_fin_two_gaussianWidth_witness`: non-vacuity witness on `Fin 2 → ℝ`.

**Literature-linked results**

- *theorem, close match* — Verifies Sudakov minoration, Borell-TIS concentration, and Talagrand's growth condition for the Gaussian width functional on R^d. (19 declarations; Talagrand 2014; Talagrand 2005; Borell 1975; Tsirelson, Ibragimov & Sudakov 1976)

**Sources**: [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Talagrand 2014](https://doi.org/10.1007/978-3-642-54075-2), *Upper and Lower Bounds for Stochastic Processes*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Talagrand 2005](https://doi.org/10.1007/3-540-27499-5), *The Generic Chaining*; [Borell 1975](https://doi.org/10.1007/bf01425510), *The Brunn-Minkowski inequality in Gauss space*; [Tsirelson, Ibragimov & Sudakov 1976](https://doi.org/10.1007/bfb0077482), *Norms of Gaussian sample functions*


### Talagrand's Generic Chaining Supremum Inequality

`PaperLib.Probability.GenericChaining.Supremum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GenericChaining/Supremum.lean) · 39 public theorems · 1 definitions · 1,365 lines

Proves Talagrand's generic chaining upper bound (Talagrand 2014, Theorem 2.2.18) for processes with sub-Gaussian increment tails on an arbitrary set `T : Set X` and distance function `d : X → X → ℝ`:

1. **Division-free sub-Gaussian increment tails (`HasSubgaussianTailOn`)**: avoids `0 / 0` when `d x y = 0`, forces `V x =ᵐ[μ] V y` when `d x y ≤ 0`, proves exact equivalence with the division forms, converts `α`-scaled tails, and bridges `HasSubgaussianMGF`, independent bounded centered sums, `TauCeti.Probability.rademacherMeasure`, and discrete cubes `ι → Bool`.
2. **Layer-cake tail integration**: turns sub-Gaussian tails above `u₀ > 0` into `lintegral`, `Integrable`, and Bochner `integral` bounds via `integral_exp_mul_Ioi`.
3. **Finite-set generic chaining**: uses nestedness of `IsAdmissiblePartitionSeq` (at most `2 ^ (2 ^ (h + 1))` increment pairs at scale `h`) and cell stabilization (zero `K`-dependence, no quasimetric axioms needed). Yields constant `6 * (1 + √(log (max pref 2)))` in general, and `6` (pairwise `12`) for `pref = 2`.
4. **Monotone exhaustion & separable sets**: lifts via `lintegral_iSup'` to countable exhaustions and separable subsets (`[TopologicalSpace.SeparableSpace T]`, automatic under `[SecondCountableTopology X]`) with a.e. continuous paths.
5. **Non-vacuity & non-tautology witnesses**: concrete positive and negative witnesses on `Fin 2 → Bool`.

**Public declarations** (extracted from source; the module docstring lists none)

`HasSubgaussianTailOn`, `hasSubgaussianTailOn_iff`, `hasSubgaussianTailOn_empty`, `HasSubgaussianTailOn.mono_set`, `HasSubgaussianTailOn.mono_dist`, `HasSubgaussianTailOn.mono_pref`, `HasSubgaussianTailOn.ae_eq_of_dist_le_zero`, `HasSubgaussianTailOn.measureReal_ge_le`, `hasSubgaussianTailOn_iff_div`, `hasSubgaussianTailOn_iff_div_lt`, `hasSubgaussianTailOn_of_exp_neg_alpha_div`, `hasSubgaussianTailOn_of_hasSubgaussianMGF`, `hasSubgaussianTailOn_sum_of_iIndepFun_mem_Icc`, `hasSubgaussianTailOn_pi_rademacherMeasure`, `hasSubgaussianTailOn_uniformBool_rademacher`, `lintegral_le_of_subgaussian_tail`, `integrable_of_subgaussian_tail`, `integral_le_of_subgaussian_tail`, `measureReal_sup'_abs_sub_gt_le_of_isAdmissiblePartitionSeq`, `lintegral_sup'_abs_sub_le_ennrealGamma2`, `lintegral_sup'_abs_sub_le_six_mul_ennrealGamma2`, `integrable_sup'_abs_sub_of_hasSubgaussianTailOn`, `integral_sup'_abs_sub_le_gamma2`, `integral_sup'_abs_sub_le_six_mul_gamma2`, `IsPseudoQuasiMetric.integral_sup'_abs_sub_le_six_mul_gamma2`, `integral_sup'_sub_le_gamma2`, `integral_sup'_sub_le_six_mul_gamma2`, `integral_sup'_le_gamma2_of_centered`, `integral_sup'_le_six_mul_gamma2_of_centered`, `integral_sup'_abs_sub_pair_le_gamma2`, `integral_sup'_abs_sub_pair_le_twelve_mul_gamma2`, `lintegral_iSup_abs_sub_le_ennrealGamma2`, `lintegral_iSup_abs_sub_le_ennrealGamma2_of_separable`, `integral_sSup_abs_sub_le_gamma2_of_separable`, `integral_sSup_abs_sub_le_six_mul_gamma2_of_separable`, `integral_sSup_le_six_mul_gamma2_of_separable_centered`, `integral_sSup_abs_sub_le_six_mul_gamma2_of_secondCountable`, `exists_rademacher_fin_two_chaining_witness`, `not_hasSubgaussianTailOn_fin_two`

**Literature-linked results**

- *theorem, exact match* — Proves Talagrand's generic chaining supremum expectation and tail inequalities for stochastic processes with sub-Gaussian increments. (39 declarations; Talagrand 2014; Talagrand 2005; Talagrand 1996)

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Talagrand 2014](https://doi.org/10.1007/978-3-642-54075-2), *Upper and Lower Bounds for Stochastic Processes*; [Talagrand 2005](https://doi.org/10.1007/3-540-27499-5), *The Generic Chaining*; [Talagrand 1996](https://doi.org/10.1214/aop/1065725175), *Majorizing measures: the generic chaining*


### Uniform $p$-Convexity, Talagrand's $\ell_2$ Entropy Chaining, and Euclidean Ball Bounds

`PaperLib.Probability.GenericChaining.UniformConvexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GenericChaining/UniformConvexity.lean) · 43 public theorems · 4 definitions · 1,381 lines

Develops Talagrand's uniform-convexity generic chaining bound, volumetric and dual Sudakov dyadic entropy estimates on Euclidean balls, and Gaussian / $\gamma_2$ bounds for $\ell_2 \to \ell_\infty$ operator seminorms:

1. **Quantitative uniform $p$-convexity**: `IsUniformlyPConvex`, equivalence with `TauCeti.modulusOfConvexity`, homogeneous radius-`R` contraction, `UniformConvexSpace`, and `2`-uniform convexity of real inner product spaces (`η = 1 / 8`).
2. **Talagrand's $\ell_2$ dyadic entropy bound (`thm:unif-convex` / Talagrand Thm. 4.1.11)**: `ennrealGamma2_subset_closedBall_le_sqrt_tsum_entropy` (factor `19400 + 9600 / √η`) and its inner-product specialization `ennrealGamma2_subset_closedBall_innerProductSpace_le_sqrt_tsum_entropy` (exact parallelogram constant `c_uc = 1 / 4`, factor `6600`), plus `ℝ` forms.
3. **Euclidean unit-ball chaining (`cor:gamma2-ball`)**: volumetric covering (`exists_finset_cover_euclideanClosedBall`, `entropyNumber_euclideanClosedBall_seminorm_le`), dual Sudakov (`entropyNumber_closedBall_le_dualSudakov`), and dyadic entropy splitting (`ennrealGamma2_euclideanClosedBall_le_add_sqrt_log_sSup`, `gamma2_euclideanClosedBall_le_dualSudakov`, `gamma2_euclideanClosedBall_le_dualSudakov_max`).
4. **Operator $\ell_2 \to \ell_\infty$ seminorms (`lem:cov1`)**: `opLinftySeminorm`, `opRow`, `norm_eq_sup_norm_opRow`, Gaussian maxima (`integral_opLinftySeminorm_stdGaussian_le*`), dyadic entropy (`entropyNumber_opLinftySeminorm_closedBall_le*`), and `gamma2` bounds (`gamma2_closedBall_opLinftySeminorm_le*`, factor `396000`).
5. **Witnesses**: `exists_nontrivial_uniformlyTwoConvex_gamma2_witness`, `not_isUniformlyPConvex_pi_fin_two`, `not_forall_entropyNumber_opLinftySeminorm_le_mul_sqrt_log`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsUniformlyPConvex`, `isUniformlyPConvex_iff`, `IsUniformlyPConvex.mono_eta`, `IsUniformlyPConvex.eta_mul_two_rpow_le_one`, `IsUniformlyPConvex.le_modulusOfConvexity`, `isUniformlyPConvex_iff_modulusOfConvexity`, `IsUniformlyPConvex.norm_midpoint_le_of_le`, `IsUniformlyPConvex.uniformConvexSpace`, `norm_midpoint_sq_add_quarter_norm_sub_sq_le`, `isUniformlyPConvex_innerProductSpace`, `modulusOfConvexity_innerProductSpace_ge`, `IsUniformlyPConvex.norm_midpoint_sq_le`, `ennrealGamma2_subset_closedBall_le_sqrt_tsum_entropy`, `gamma2_subset_closedBall_le_sqrt_tsum_entropy`, `ennrealGamma2_subset_closedBall_innerProductSpace_le_sqrt_tsum_entropy`, `gamma2_subset_closedBall_innerProductSpace_le_sqrt_tsum_entropy`, `ennrealEntropyNumber_closedBall_le_dualSudakov`, `entropyNumber_closedBall_le_dualSudakov`, `exists_finset_cover_euclideanClosedBall`, `ennrealEntropyNumber_euclideanClosedBall_seminorm_le`, `entropyNumber_euclideanClosedBall_seminorm_le`, `ennrealGamma2_euclideanClosedBall_le_add_sqrt_log_sSup`, `ennrealGamma2_euclideanClosedBall_le_dualSudakov`, `gamma2_euclideanClosedBall_le_dualSudakov`, `gamma2_euclideanClosedBall_le_dualSudakov_max`, `opLinftySeminorm`, `opLinftySeminorm_apply`, `opLinftySeminorm_le_opNorm_mul_norm`, `opRow`, `inner_opRow_left`, `inner_opRow_right`, `norm_opRow_le`, `norm_eq_sup_norm_opRow`, `integral_opLinftySeminorm_stdGaussian_le`, `integral_opLinftySeminorm_stdGaussian_le_of_two_le_card`, `entropyNumber_opLinftySeminorm_closedBall_le`, `entropyNumber_opLinftySeminorm_closedBall_le_of_two_le_card`, `ennrealGamma2_closedBall_opLinftySeminorm_ne_top`, `gamma2_closedBall_opLinftySeminorm_le_of_two_le_card`, `gamma2_closedBall_opLinftySeminorm_le` …

**Literature-linked results**

- *theorem, close match* — Proves Talagrand's uniform-convexity generic chaining bound, dyadic volumetric and dual Sudakov entropy bounds on Euclidean balls, and l2-to-l_infty Gaussian width bounds. (43 declarations; Talagrand 2014; Talagrand 2005; Pajor & Tomczak-Jaegermann 1986)

**Sources**: [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Talagrand 2014](https://doi.org/10.1007/978-3-642-54075-2), *Upper and Lower Bounds for Stochastic Processes*; [Pajor & Tomczak-Jaegermann 1986](https://doi.org/10.1090/s0002-9939-1986-0845980-8), *Subspaces of Small Codimension of Finite-Dimensional Banach Spaces*; [Talagrand 2005](https://doi.org/10.1007/3-540-27499-5), *The Generic Chaining*


