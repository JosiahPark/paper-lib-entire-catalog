# Process

Area `PaperLib.Probability.Process` of DeepMind's PaperLib: 28 modules, 859 public theorems, 184 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BalancedAllocation/Basic` | 81 | Balanced Allocation Processes: Load Vectors, Gap, and Prefix Majorization |
| `BalancedAllocation/NoisyChoice` | 34 | Balanced Allocation Processes: Noisy Two-Choice Models and Simulation Hierarchy |
| `BalancedAllocation/NoisyReductions` | 20 | Balanced Allocation Processes: Noisy Comparison Reductions and Two-Choice Rank Law |
| `BalancedAllocation/Potentials` | 71 | Balanced Allocation Processes: Potential Functions |
| `BifractionalIncrement` | 3 | Houdré–Villa Lower Increment Bound for Bifractional Brownian Motion |
| `CovarianceKernelClosure` | 7 | Structural and Analytic Closure Properties of Real Covariance Kernels |
| `DiscreteWeakConvergence` | 27 | Weak Convergence of Discrete-Time Processes on Countable State Spaces |
| `DownwardCondExp` | 10 | Downward Conditional Expectations and Total Variation Convergence |
| `FilteredLikelihood` | 32 | Filtered Likelihood Ratios and Predictable Hellinger Increments |
| `IntegratedWienerKernel` | 32 | Integrated Wiener Process Kernels, Derivative Stacks, and Spatiotemporal Kronecker Kernels |
| `KolmogorovChentsov` | 34 | Dyadic Chaining and the Kolmogorov–Chentsov Continuous Modification Theorem |
| `KolmogorovContinuity/Sphere` | 22 | Kolmogorov–Chentsov Hölder Continuity on the Unit 2-Sphere |
| `LaplaceMixtureCovariance` | 26 | Laplace-Mixture Stationary Covariance Kernels and Fluctuation-Dissipation Relations |
| `MetricKolmogorovChentsov` | 12 | Metric-Entropy Kolmogorov–Chentsov Moment Chaining and Tightness |
| `Modification` | 48 | Modifications of Stochastic Processes and Galmarino's Causality Test |
| `NthFractionalBrownian` | 31 | Nth-Order Fractional Brownian Motion: Kernel, Integral Recursion, and Existence |
| `Optional` | 78 | Optional $\sigma$-Algebra, the Chung–Doob–Meyer Hierarchy, and Strict-Past Measurability |
| `PathDifferentiability` | 13 | Rational Difference-Quotient Criteria and Pathwise Differentiability Transfer |
| `PredictableAbsoluteContinuity` | 3 | Discrete-Time Predictable Absolute Continuity |
| `ProgressiveL2` | 25 | Hilbert Space of Square-Integrable Progressively Measurable Processes |
| `RyllNardzewski` | 1 | Ryll–Nardzewski Theorem on Natural Boundaries of Random Power Series |
| `SpectralRepresentation/ContinuousTime` | 53 | Continuous-Parameter Cramér–Rozanov Spectral Representation and Lévy–Rozanov Inversion |
| `SpectralRepresentation/CramerRozanov` | 34 | The Multivariate Discrete-Time Cramér–Rozanov Spectral Representation |
| `SpectralRepresentation/OrthogonallyScattered` | 26 | Orthogonally Scattered Random Measures and Polarized Complex Spectral Measures |
| `SpectralRepresentation/SpectralDensity` | 30 | Spectral Density Matrices, Discrete Lévy–Rozanov Inversion, and Sharpness Witnesses |
| `SubPsiProcess` | 73 | Vector-Valued Sub-$\psi$ Processes, Canonical CGF Generators, and Quadratic Betting |
| `TrifractionalBrownian` | 32 | Trifractional Brownian Motion: Covariance Kernel, Laplace Representation, and Existence |
| `TrifractionalSmoothness` | 1 | Trifractional Brownian Motion: Pathwise $C^2$ Regularity on `(0, ∞)` |

### Balanced Allocation Processes: Load Vectors, Gap, and Prefix Majorization

`PaperLib.Probability.Process.BalancedAllocation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Process/BalancedAllocation/Basic.lean) · 81 public theorems · 19 definitions · 937 lines

Flags: 1 formalization caveat

Foundational definitions and general theory for sequential balls-into-bins allocation processes on `n` bins over a filtered probability space `(Ω, ℱ, μ)`.

**Main declarations**

- `ProbabilityTheory.BalancedAllocation.loadVec`: cumulative bin load vector after `t` allocations.
- `ProbabilityTheory.BalancedAllocation.normalizedLoad`: centered load vector `x_i - t / n`.
- `ProbabilityTheory.BalancedAllocation.rankPerm`: descending-load bin permutation.
- `ProbabilityTheory.BalancedAllocation.sortedNormalizedLoad`: non-increasingly sorted normalized load vector `y_1 ≥ ⋯ ≥ y_n`.
- `ProbabilityTheory.BalancedAllocation.gap`: maximum normalized load `max_i x_i - t / n`.
- `ProbabilityTheory.BalancedAllocation.overloadedBins` and `ProbabilityTheory.BalancedAllocation.underloadedBins`: index sets `{i | y_i ≥ 0}` and `{i | y_i < 0}`.
- `ProbabilityTheory.BalancedAllocation.stepDiff` and `ProbabilityTheory.BalancedAllocation.posPart`: discrete step increment `X_{t+1} - X_t` and positive part `max u 0`.
- `ProbabilityTheory.BalancedAllocation.IsProbAllocVec`, `ProbabilityTheory.BalancedAllocation.oneChoiceProbVec`, `ProbabilityTheory.BalancedAllocation.twoChoiceProbVec`: probability allocation vectors and the canonical one-choice and two-choice distributions.
- `ProbabilityTheory.BalancedAllocation.PrefixMajorizes`: prefix-sum majorization on `Fin n → ℝ`, its equivalence with `TauCeti.MajorizedBy` on antitone equal-sum vectors, Abel summation (`prefixMajorizes_sum_mul_le`), and mass-transfer monotonicity (`prefixMajorizes_shift_left`).
- `ProbabilityTheory.BalancedAllocation.AllocationProcess` and `ProbabilityTheory.BalancedAllocation.HasProbAllocVec`: adapted sequential allocation processes and their one-step conditional expectation formula (`HasProbAllocVec.condExp_apply`).

**Literature-linked results**

- *theorem, exact match* — Proves prefix majorization coupling inequalities, conservation laws, and stochastic domination bounds for balanced allocation processes. (81 declarations; Azar, Broder, Karlin & Upfal 1999; Berenbrink, Czumaj, Steger & Vöcking 2006; Peres, Talwar & Wieder 2015)

**Sources**: [Mitzenmacher & Upfal 2005](https://doi.org/10.1017/cbo9780511813603), *Probability and Computing: Randomized Algorithms and Probabilistic Analysis*; [Marshall, Olkin & Arnold 2010](https://doi.org/10.1007/978-0-387-68276-1), *Inequalities: Theory of Majorization and Its Applications*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Azar, Broder, Karlin & Upfal 1999](https://doi.org/10.1137/s0097539795288490), *Balanced Allocations*; [Berenbrink, Czumaj, Steger & Vöcking 2006](https://doi.org/10.1137/s009753970444435x), *Balanced Allocations: The Heavily Loaded Case*; [Peres, Talwar & Wieder 2015](https://doi.org/10.1002/rsa.20558), *Graphical balanced allocations and the (1 + β)-choice process*


### Balanced Allocation Processes: Noisy Two-Choice Models and Simulation Hierarchy

`PaperLib.Probability.Process.BalancedAllocation.NoisyChoice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Process/BalancedAllocation/NoisyChoice.lean) · 34 public theorems · 16 definitions · 1,108 lines

Reusable theory of one-choice and two-sample balls-into-bins allocation processes over a filtered probability space `(Ω, ℱ, μ)`, including adversarial comparison errors, adversarial load estimation, greedy-bounded and myopic comparison models, delayed and batched information models, general noisy comparison models, and Gaussian load-noise probabilities.

**Main declarations**

- `ProbabilityTheory.BalancedAllocation.IsOneChoice` and `ProbabilityTheory.BalancedAllocation.IsOneChoice.hasProbAllocVec`: uniform one-choice processes and their canonical uniform probability allocation vector.
- `ProbabilityTheory.BalancedAllocation.TwoSampleProcess`: sequential allocation processes that sample two independent uniform candidate bins per step and allocate to one of them, with marginal identities (`TwoSampleProcess.condExp_sample₁_eq`, `TwoSampleProcess.condExp_sample₂_eq`) and the universal `2 / n` allocation bound (`TwoSampleProcess.condExp_ballBin_le_two_div`, `TwoSampleProcess.probAllocVec_le_two_div`).
- `ProbabilityTheory.BalancedAllocation.IsTwoChoice`, `ProbabilityTheory.BalancedAllocation.IsAdvComp`, `ProbabilityTheory.BalancedAllocation.IsAdvLoad`, `ProbabilityTheory.BalancedAllocation.IsGreedyBounded`, `ProbabilityTheory.BalancedAllocation.IsMyopicComp`, `ProbabilityTheory.BalancedAllocation.IsDelay`, `ProbabilityTheory.BalancedAllocation.IsBatched`, `ProbabilityTheory.BalancedAllocation.IsNoisyComp`, `ProbabilityTheory.BalancedAllocation.gaussianNoiseProb`, and `ProbabilityTheory.BalancedAllocation.IsGaussianNoisyLoad`: noiseless, adversarial, delayed, batched, and probabilistic noisy two-choice comparison models.
- Simulation hierarchy theorems (`isAdvComp_mono`, `isAdvComp_zero_iff_isTwoChoice`, `IsTwoChoice.isAdvComp`, `IsAdvLoad.isAdvComp_two_mul`, `IsGreedyBounded.isAdvComp`, `IsMyopicComp.isAdvComp`, `IsBatched.isDelay`, `isDelay_one_iff_isTwoChoice`, `IsBatched.isTwoChoice_of_one`, `IsDelay.isAdvComp_pred`, `IsBatched.isAdvComp_pred`) and Gaussian noise probability properties (`gaussianNoiseProb_mem_Icc`, `gaussianNoiseProb_monotone`, `tendsto_gaussianNoiseProb_atTop`).
- `ProbabilityTheory.BalancedAllocation.exists_nontrivial_twoChoiceProcess`: explicit non-vacuity witness on the infinite product probability space `(ℕ → (Fin 2 × Fin 2) × Bool)`.

**Literature-linked results**

- *theorem, exact match* — Proves rank-distribution simulation inequalities and majorization comparisons across noisy and two-choice allocation models. (34 declarations; Peres, Talwar & Wieder 2015; Azar, Broder, Karlin & Upfal 1999; Berenbrink, Czumaj, Steger & Vöcking 2006)

**Sources**: [Mitzenmacher & Upfal 2005](https://doi.org/10.1017/cbo9780511813603), *Probability and Computing: Randomized Algorithms and Probabilistic Analysis*; [Marshall, Olkin & Arnold 2010](https://doi.org/10.1007/978-0-387-68276-1), *Inequalities: Theory of Majorization and Its Applications*; [Durrett 2019](https://doi.org/10.1017/9781108591034), *Probability*; [Peres, Talwar & Wieder 2015](https://doi.org/10.1002/rsa.20558), *Graphical balanced allocations and the (1 + β)-choice process*; [Azar, Broder, Karlin & Upfal 1999](https://doi.org/10.1137/s0097539795288490), *Balanced Allocations*; [Berenbrink, Czumaj, Steger & Vöcking 2006](https://doi.org/10.1137/s009753970444435x), *Balanced Allocations: The Heavily Loaded Case*


### Balanced Allocation Processes: Noisy Comparison Reductions and Two-Choice Rank Law

`PaperLib.Probability.Process.BalancedAllocation.NoisyReductions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Process/BalancedAllocation/NoisyReductions.lean) · 20 public theorems · 4 definitions · 754 lines

Embedding of noiseless two-choice, greedy-bounded, myopic, and `(1 + β)`-choice balanced allocation processes into the general probabilistic noisy comparison framework `IsNoisyComp`, together with the exact rank-order conditional expectation identities for any noiseless two-choice process regardless of tie-breaking rule.

**Main declarations**

- `ProbabilityTheory.BalancedAllocation.greedyBoundedNoiseProb`, `ProbabilityTheory.BalancedAllocation.myopicNoiseProb`, and `ProbabilityTheory.BalancedAllocation.onePlusBetaNoiseProb`: comparison accuracy profiles for greedy-bounded, myopic, and `(1 + β)`-choice models, with range and monotonicity lemmas.
- `ProbabilityTheory.BalancedAllocation.IsOnePlusBeta`: the `(1 + β)`-choice balanced allocation model (`β ∈ [0, 1]`) as a constant-accuracy noisy comparison process with profile `1 / 2 + β / 2`.
- `ProbabilityTheory.BalancedAllocation.IsTwoChoice.isNoisyComp`, `ProbabilityTheory.BalancedAllocation.IsTwoChoice.isOnePlusBeta_one`, `ProbabilityTheory.BalancedAllocation.IsGreedyBounded.isNoisyComp`, and `ProbabilityTheory.BalancedAllocation.IsMyopicComp.isNoisyComp`: reductions embedding noiseless two-choice, greedy-bounded, and myopic models into `IsNoisyComp`.
- `ProbabilityTheory.BalancedAllocation.IsTwoChoice.condExp_load_apply` and `ProbabilityTheory.BalancedAllocation.IsTwoChoice.condExp_normLoad_apply`: exact one-step conditional expectation formulas for observables of the chosen bin's load and normalized load under any noiseless two-choice process, governed by `twoChoiceProbVec n`.

**Literature-linked results**

- *theorem, close match* — Proves monotonicity, bounds, and exact reduction theorems placing greedy-bounded, myopic, and (1+beta)-choice allocations inside IsNoisyComp. (20 declarations; Peres, Talwar & Wieder 2015; Azar, Broder, Karlin & Upfal 1999; Berenbrink, Czumaj, Steger & Vöcking 2006)

**Sources**: [Mitzenmacher & Upfal 2005](https://doi.org/10.1017/cbo9780511813603), *Probability and Computing: Randomized Algorithms and Probabilistic Analysis*; [Marshall, Olkin & Arnold 2010](https://doi.org/10.1007/978-0-387-68276-1), *Inequalities: Theory of Majorization and Its Applications*; [Shiryaev 1996](https://doi.org/10.1007/978-1-4757-2539-1), *Probability*; [Peres, Talwar & Wieder 2015](https://doi.org/10.1002/rsa.20558), *Graphical balanced allocations and the (1 + β)-choice process*; [Azar, Broder, Karlin & Upfal 1999](https://doi.org/10.1137/s0097539795288490), *Balanced Allocations*; [Berenbrink, Czumaj, Steger & Vöcking 2006](https://doi.org/10.1137/s009753970444435x), *Balanced Allocations: The Heavily Loaded Case*


### Balanced Allocation Processes: Potential Functions

`PaperLib.Probability.Process.BalancedAllocation.Potentials` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Process/BalancedAllocation/Potentials.lean) · 71 public theorems · 12 definitions · 809 lines

Flags: 1 formalization caveat

Reusable potential-function library for sequential balls-into-bins allocation processes on `n` bins. Provides deterministic bounds, permutation invariance, one-step Lipschitz/smoothness inequalities, and process-level measurability and integrability for the standard potential hierarchy used in balanced-allocation analyses.

**Main declarations**

- `ProbabilityTheory.BalancedAllocation.maxAbsNormLoad`: maximum absolute normalized load `max_i |y_i|`, with permutation invariance, domination of `gap`, and unit one-step variation.
- `ProbabilityTheory.BalancedAllocation.absPotential` and `ProbabilityTheory.BalancedAllocation.quadPotential`: absolute value potential `∑_i |y_i|` and quadratic potential `∑_i y_i^2`, Cauchy–Schwarz comparison `absPotential_sq_le_n_mul_quadPotential`, and the exact one-step quadratic identity `quadPotential_update_sub`.
- `ProbabilityTheory.BalancedAllocation.coshPotential`: hyperbolic cosine potential `∑_i (exp (γ y_i) + exp (-γ y_i))`, logarithmic bound on `maxAbsNormLoad`, and multiplicative one-step smoothness `coshPotential_update_le`.
- `ProbabilityTheory.BalancedAllocation.shiftedCoshPotential`: shifted hyperbolic cosine potential `∑_i (exp (α (y_i - z)^+) + exp (α (-y_i - z)^+))`, logarithmic bound on `maxAbsNormLoad`, and one-step smoothness `shiftedCoshPotential_update_le`.
- `ProbabilityTheory.BalancedAllocation.superExpPotential`: one-sided super-exponential potential `∑_i exp (φ (y_i - z)^+)`, logarithmic gap bound `gap_le_add_log_superExpPotential`, Markov-type bin-counting bound `card_ge_le_of_superExpPotential`, and one-step smoothness `superExpPotential_update_le`.
- `ProbabilityTheory.BalancedAllocation.AllocationProcess.maxAbsNormLoadAt`, `absPotentialAt`, `quadPotentialAt`, `coshPotentialAt`, `shiftedCoshPotentialAt`, `superExpPotentialAt`: process-level observables with `ℱ t`-strong measurability and integrability under finite measures.

**Literature-linked results**

- *theorem, exact match* — Proves permutation invariance, gap domination, and one-step expected exponential/cosh potential drift inequalities. (71 declarations; Peres, Talwar & Wieder 2015; Berenbrink, Czumaj, Steger & Vöcking 2006; Azar, Broder, Karlin & Upfal 1999)

**Sources**: [Mitzenmacher & Upfal 2005](https://doi.org/10.1017/cbo9780511813603), *Probability and Computing: Randomized Algorithms and Probabilistic Analysis*; [Marshall, Olkin & Arnold 2010](https://doi.org/10.1007/978-0-387-68276-1), *Inequalities: Theory of Majorization and Its Applications*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Peres, Talwar & Wieder 2015](https://doi.org/10.1002/rsa.20558), *Graphical balanced allocations and the (1 + β)-choice process*; [Berenbrink, Czumaj, Steger & Vöcking 2006](https://doi.org/10.1137/s009753970444435x), *Balanced Allocations: The Heavily Loaded Case*; [Azar, Broder, Karlin & Upfal 1999](https://doi.org/10.1137/s0097539795288490), *Balanced Allocations*


### Houdré–Villa Lower Increment Bound for Bifractional Brownian Motion

`PaperLib.Probability.Process.BifractionalIncrement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Process/BifractionalIncrement.lean) · 3 public theorems · 0 definitions · 382 lines

This module establishes the lower increment second-moment bound of Houdré and Villa (2003) for bifractional Brownian motion with parameters `0 < H ≤ 1` and `0 < K ≤ 1`:

1. `ProbabilityTheory.le_bifbmCov_increment`: `2 ^ (-K) * |t - s| ^ (2 * H * K) ≤ bifbmCov H K t t + bifbmCov H K s s - 2 * bifbmCov H K s t` for all `s t : ℝ≥0`.
2. `ProbabilityTheory.IsBifractionalBrownianMotion.le_integral_sub_sq`: `2 ^ (-K) * |t - s| ^ (2 * H * K) ≤ ∫ ω, (X t ω - X s ω) ^ 2 ∂P` for any bifractional Brownian motion `X` with parameters `0 < H ≤ 1` and `0 < K ≤ 1`.
3. `ProbabilityTheory.not_le_bifbmCov_increment_two_half`: sharpness counterexample showing that the lower increment bound fails at `(H, K) = (2, 1 / 2)` (`H > 1`).

**Main declarations**

- `ProbabilityTheory.le_bifbmCov_increment`
- `ProbabilityTheory.IsBifractionalBrownianMotion.le_integral_sub_sq`
- `ProbabilityTheory.not_le_bifbmCov_increment_two_half`

**Literature-linked results**

- *theorem, exact match* — Proves the Houdre-Villa lower bound on bifractional Brownian increment variances and exhibits failure beyond the valid parameter regime. (3 declarations; Houdré & Villa 2003; Russo & Tudor 2006; Lei & Nualart 2009)

**Sources**: [Biagini, Hu, Øksendal & Zhang 2008](https://doi.org/10.1007/978-1-84628-797-8), *Stochastic Calculus for Fractional Brownian Motion and Applications*; [Samorodnitsky & Taqqu 2017](https://doi.org/10.1201/9780203738818), *Stable Non-Gaussian Random Processes*; [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Houdré & Villa 2003](https://doi.org/10.1090/conm/336/06034), *An example of infinite dimensional quasi-helix*; [Russo & Tudor 2006](https://doi.org/10.1016/j.spa.2005.11.013), *On bifractional Brownian motion*; [Lei & Nualart 2009](https://doi.org/10.1016/j.spl.2008.10.009), *A decomposition of the bifractional Brownian motion and some applications*


### Structural and Analytic Closure Properties of Real Covariance Kernels

`PaperLib.Probability.Process.CovarianceKernelClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Process/CovarianceKernelClosure.lean) · 7 public theorems · 0 definitions · 134 lines

This module extends `ProbabilityTheory.IsCovarianceKernel` with finite-tuple positive semidefiniteness equivalences, rank-one kernels, finite-sum and countable-series closures, and filter-limit closure:

1. **Finite-Tuple Characterization**: `ProbabilityTheory.isCovarianceKernel_iff_forall_fin` equates `IsCovarianceKernel K` with positive semidefiniteness of every indexed Gram matrix `(K (x i) (x j))_{i, j : Fin m}`.
2. **Rank-One, Finite-Sum, and Infinite-Series Closures**: `ProbabilityTheory.isCovarianceKernel_rankOne`, `ProbabilityTheory.isCovarianceKernel_finset_sum`, `ProbabilityTheory.isCovarianceKernel_tsum`, and `ProbabilityTheory.isCovarianceKernel_tsum_rankOne` for nonnegative-weighted Karhunen–Loève expansions `∑' i, λ i * (f i x * f i y)`.
3. **Pointwise Filter-Limit Closure and Counterexamples**: `ProbabilityTheory.isCovarianceKernel_of_tendsto` (via `PaperLib.ProbabilityTheory.isCovarianceKernel_iff_posSemidef` and `Matrix.PosSemidef.of_tendsto`), together with the negated rank-one counterexample `ProbabilityTheory.not_isCovarianceKernel_neg_rankOne`.

**Main declarations**

- `ProbabilityTheory.isCovarianceKernel_iff_forall_fin`.
- `ProbabilityTheory.isCovarianceKernel_rankOne`, `ProbabilityTheory.isCovarianceKernel_finset_sum`, `ProbabilityTheory.isCovarianceKernel_of_tendsto`, `ProbabilityTheory.isCovarianceKernel_tsum`, `ProbabilityTheory.isCovarianceKernel_tsum_rankOne`.
- `ProbabilityTheory.not_isCovarianceKernel_neg_rankOne`.

**Literature-linked results**

- *theorem, close match* — Proves finite-tuple PSD characterizations, closure under finite sums, infinite series, and limits, and non-PSD negative counterexamples. (8 declarations; Aronszajn 1950; Wahba 1990)

**Sources**: [Berlinet & Thomas-Agnan 2004](https://doi.org/10.1007/978-1-4419-9096-9), *Reproducing Kernel Hilbert Spaces in Probability and Statistics*; [Janson 1997](https://doi.org/10.1017/cbo9780511526169), *Gaussian Hilbert Spaces*; [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Aronszajn 1950](https://doi.org/10.1090/s0002-9947-1950-0051437-7), *Theory of reproducing kernels*; [Wahba 1990](https://doi.org/10.1137/1.9781611970128), *Spline Models for Observational Data*


### Weak Convergence of Discrete-Time Processes on Countable State Spaces

`PaperLib.Probability.Process.DiscreteWeakConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Process/DiscreteWeakConvergence.lean) · 27 public theorems · 4 definitions · 985 lines

Arbitrary-filter weak convergence (`MeasureTheory.ProbabilityMeasure` and `MeasureTheory.TendstoInDistribution`) on countable discrete spaces, `ℕ → α`, `(ℕ → α) × (ℕ → β)`, `ℕ+ → β`, and `(ℕ → α) × (ℕ+ → β)` (without `[l.IsCountablyGenerated]`):

1. **Countable discrete spaces**: `Tendsto μ l (𝓝 ν)` in `ProbabilityMeasure Ω` iff every singleton mass `(μ i : Measure Ω).real {x}` converges to `(ν : Measure Ω).real {x}`, with the corresponding `TendstoInDistribution` equivalence.
2. **Sequence spaces `ℕ → α`**: via Tychonoff compactness of `Set.univ.pi F` and finite-prefix cylinder approximation, weak convergence in `ProbabilityMeasure (ℕ → α)` is equivalent to convergence of all finite-prefix pushforwards along `TauCeti.Probability.prefixProj α N` and to convergence of all cylinder probabilities `{x | ∀ j : Fin N, x j = w j}`.
3. **Product and `ℕ+` path spaces**: homeomorphisms `piNatProdHomeomorph`, `piPNatHomeomorph`, and `piNatProdPiPNatHomeomorph` transport finite-prefix and cylinder characterizations to `(ℕ → α) × (ℕ → β)`, `ℕ+ → β`, and `(ℕ → α) × (ℕ+ → β)`.
4. **Witnesses**: truncated-zero Dirac laws on `ℕ → ℕ` converge to `Measure.dirac 0`, whereas alternating `Ber(1/2)` laws on `ℕ → Bool` have constant 1D marginals yet do not converge weakly.

**Main declarations**

- `MeasureTheory.tendsto_probabilityMeasure_iff_forall_tendsto_singleton_of_countable`, `MeasureTheory.tendstoInDistribution_iff_forall_tendsto_probReal_singleton_of_countable`
- `MeasureTheory.continuous_prefixProj`, `MeasureTheory.tendsto_probabilityMeasure_pi_nat_iff_prefix`, `MeasureTheory.tendsto_probabilityMeasure_pi_nat_iff_forall_prefix_singleton`, `MeasureTheory.tendstoInDistribution_pi_nat_iff_prefix`, `MeasureTheory.tendstoInDistribution_pi_nat_iff_forall_prefix_singleton`
- `MeasureTheory.piNatProdHomeomorph`, `MeasureTheory.piPNatHomeomorph`, `MeasureTheory.piNatProdPiPNatHomeomorph`, and the `pi_pnat`, `prod_pi_nat`, and `prod_pi_nat_pnat` weak-convergence and `TendstoInDistribution` equivalences
- `MeasureTheory.tendsto_probabilityMeasure_dirac_truncZero`, `MeasureTheory.exists_forall_tendsto_eval_not_tendsto_probabilityMeasure_pi_nat`

**Literature-linked results**

- *theorem, close match* — Proves singleton-mass and finite-prefix weak convergence characterizations for discrete-time processes. (27 declarations; Kallenberg 2021; Pollard 2001; Durrett 2019)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Dudley 2002](https://doi.org/10.1017/cbo9780511755347), *Real Analysis and Probability*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Pollard 2001](https://doi.org/10.1017/cbo9780511811555), *A User's Guide to Measure Theoretic Probability*; [Durrett 2019](https://doi.org/10.1017/9781108591034), *Probability*


### Downward Conditional Expectations and Total Variation Convergence

`PaperLib.Probability.Process.DownwardCondExp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Process/DownwardCondExp.lean) · 10 public theorems · 0 definitions · 433 lines

This module develops Banach-valued downward $L^p$, $L^2$, and $L^1$ conditional expectation convergence along antitone sequences of sub-$\sigma$-algebras, collapse onto $\mu$-trivial sub-$\sigma$-algebras, and downward convergence of restricted total variation distance.

**Main declarations**

- `MeasureTheory.tendsto_eLpNorm_condExp_antitone`, `MeasureTheory.tendsto_eLpNorm_two_condExp_antitone`, `MeasureTheory.tendsto_eLpNorm_one_condExp_antitone`, `MeasureTheory.tendsto_integral_norm_condExp_antitone`, `MeasureTheory.tendsto_integral_abs_condExp_antitone`: Banach-valued and real-valued downward $L^p$, $L^2$, and $L^1$ convergence of `μ[f | 𝒢 n]` toward `μ[f | ⨅ k, 𝒢 k]`.
- `MeasureTheory.condExp_of_trivial_sigma_finite`, `MeasureTheory.condExp_of_trivial_sigma`, `MeasureTheory.tendsto_integral_abs_condExp_antitone_of_trivial_finite`, `MeasureTheory.tendsto_integral_abs_condExp_antitone_of_trivial`: collapse of conditional expectations onto $\mu$-trivial sub-$\sigma$-algebras and resulting downward $L^1$ convergence to the global mean.
- `MeasureTheory.tendsto_tvDist_trim_antitone`: downward convergence of restricted total variation distance `tvDist (P.trim (h𝒢_le n)) (Q.trim (h𝒢_le n))` toward `tvDist (P.trim (iInf_le_of_le 0 (h𝒢_le 0))) (Q.trim (iInf_le_of_le 0 (h𝒢_le 0)))`.

**Literature-linked results**

- *theorem, exact match* — Proves Banach-valued downward L^p, L^2, and L^1 conditional expectation convergence and total variation convergence along antitone filtrations. (10 declarations; Revuz & Yor 1999; Dellacherie & Meyer 1978; Pollard 2001)

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Neveu 1975](https://doi.org/10.1016/s0924-6509(09)x7006-6), *Discrete-Parameter Martingales*; [Shiryaev 1996](https://doi.org/10.1007/978-1-4757-2539-1), *Probability*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Dellacherie & Meyer 1978](https://doi.org/10.1016/s0304-0208(08)x7141-5), *Probabilities and Potential*; [Pollard 2001](https://doi.org/10.1017/cbo9780511811555), *A User's Guide to Measure Theoretic Probability*


### Filtered Likelihood Ratios and Predictable Hellinger Increments

`PaperLib.Probability.Process.FilteredLikelihood` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Process/FilteredLikelihood.lean) · 32 public theorems · 3 definitions · 970 lines

Flags: 1 formalization caveat

This module defines the discrete-time filtered Radon–Nikodym density process, the one-step likelihood ratio, and the predictable Hellinger increment associated with two measures along a filtration, establishes the martingale property of the filtered density process and Bayes' one-step conditional expectation change-of-measure formula, and derives the countable step-kernel Hellinger series representation.

**Main declarations**

- `ProbabilityTheory.filteredRnDeriv`, `ProbabilityTheory.likelihoodRatioStep`, `ProbabilityTheory.predictableHellingerStep`: filtered Radon–Nikodym density process, one-step likelihood ratio, and predictable Hellinger increment, with `_def`, `@[simp]` `_apply`, measurability, nonnegativity, and integrability APIs.
- `ProbabilityTheory.ae_of_ae_of_trim_ac`: transfer of measurable almost-everywhere properties under trimmed absolute continuity.
- `ProbabilityTheory.martingale_filteredRnDeriv`: martingale property of `filteredRnDeriv ℱ P Q` under `Q` assuming local absolute continuity at every finite horizon.
- `ProbabilityTheory.condExp_mul_likelihoodRatioStep_ae_eq`, `ProbabilityTheory.condExp_likelihoodRatioStep_ae_eq_one`: Bayes' one-step conditional expectation identity and unit conditional mean of the one-step likelihood ratio.
- `ProbabilityTheory.predictableHellingerStep_ae_eq_two_mul_one_sub`, `ProbabilityTheory.predictableHellingerStep_ae_eq_two_mul_one_sub_inv_sqrt`: `Q`- and `P`-conditional-expectation formulas for `predictableHellingerStep`.
- `ProbabilityTheory.summable_sq_sqrt_sub_of_hasSum`, `ProbabilityTheory.predictableHellingerStep_ae_eq_tsum_sq_sqrt`: summability and explicit countable step-kernel Hellinger series formula for `predictableHellingerStep`.

**Literature-linked results**

- *theorem, exact match* — Proves the martingale property of filtered Radon-Nikodym processes and Hellinger increment bounds. (32 declarations; Kabanov, Liptser & Shiryaev 1979; Kabanov, Liptser & Shiryaev 1980)

**Sources**: [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Liptser & Shiryayev 1977](https://doi.org/10.1007/978-1-4757-1665-8), *Statistics of Random Processes I*; [Shiryaev 1996](https://doi.org/10.1007/978-1-4757-2539-1), *Probability*; [Kabanov, Liptser & Shiryaev 1979](https://doi.org/10.1070/sm1979v035n05abeh001615), *Absolute Continuity and Singularity of Locally Absolutely Continuous Probability Distributions. I*; [Kabanov, Liptser & Shiryaev 1980](https://doi.org/10.1070/sm1980v036n01abeh001760), *Absolute Continuity and Singularity of Locally Absolutely Continuous Probability Distributions. II*


### Integrated Wiener Process Kernels, Derivative Stacks, and Spatiotemporal Kronecker Kernels

`PaperLib.Probability.Process.IntegratedWienerKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Process/IntegratedWienerKernel.lean) · 32 public theorems · 6 definitions · 636 lines

This module develops the covariance kernel theory for $\nu$-fold integrated Wiener processes ($\nu \in \mathbb{N}$), their full $(\nu + 1)$-component derivative state-space vectors, and separable spatiotemporal products over arbitrary spatial index sets:

1. **$\nu$-fold integrated Wiener kernel (`ProbabilityTheory.iwpKernel`)**: defines the Volterra-type integral kernel `iwpKernel ν s t = ∫ τ in (0 : ℝ)..min s t, ((s - τ)^ν / ν!) * ((t - τ)^ν / ν!)` for `s, t : ℝ≥0`, establishes symmetry and boundary vanishing, evaluates `iwpKernel 0 s t = min s t`, `iwpKernel ν t t = t ^ (2 * ν + 1) / ((2 * ν + 1) * (ν!) ^ 2)`, and the cubic spline kernel `iwpKernel 1 s t = min(s, t)^2 * (3 max(s, t) - min(s, t)) / 6`, and bridges `iwpKernel 1` to `IsBrownianReal.covariance_integratedBrownian`.
2. **Full $(\nu + 1)$-derivative stack kernel (`ProbabilityTheory.iwpDerivativeKernel`)**: defines the joint covariance kernel on `ℝ≥0 × Fin (ν + 1)` coupling derivative orders `p, q : Fin (ν + 1)` via `ν - p` and `ν - q`, proves positive-semidefiniteness (`isCovarianceKernel_iwpDerivativeKernel`) via an explicit truncated-power feature representation on `[0, T]`, deduces `isCovarianceKernel_iwpKernel`, and realizes the canonical centered Gaussian state-space process via `ProbabilityTheory.gaussianProcessLaw`.
3. **Separable spatiotemporal covariance kernels and Kronecker factorization**: defines `ProbabilityTheory.spatiotemporalKernel` on `T × S`, proves positive-semidefiniteness via Kronecker products of principal Gram matrices (`isCovarianceKernel_spatiotemporalKernel`), specializes `gaussianProcessLaw` to spatiotemporal and integrated-Wiener processes, and proves that the grid matrix `ProbabilityTheory.spatiotemporalDiffusion` factors as `spatialGramMatrix K_T t ⊗ₖ spatialGramMatrix K_S x` and is symmetric and positive semidefinite.
4. **Non-degenerate witness (`ProbabilityTheory.exists_spatiotemporal_iwp_kernel_witness`)**: instantiates the full integrated Wiener, derivative-stack, and Kronecker spatiotemporal package explicitly at `ν = 1` with `K_S x y = x * y`.

**Main declarations**

- `ProbabilityTheory.iwpKernel`, `ProbabilityTheory.iwpKernel_def`, `ProbabilityTheory.iwpKernel_apply`, `ProbabilityTheory.iwpKernel_symm`, `ProbabilityTheory.iwpKernel_zero_left`, `ProbabilityTheory.iwpKernel_zero_right`, `ProbabilityTheory.iwpKernel_zero_eq`, `ProbabilityTheory.iwpKernel_self`, `ProbabilityTheory.iwpKernel_one_eq`, `ProbabilityTheory.iwpKernel_one_eq_covariance_integratedBrownian`, `ProbabilityTheory.isCovarianceKernel_iwpKernel`.
- `ProbabilityTheory.iwpDerivativeKernel`, `ProbabilityTheory.iwpDerivativeKernel_def`, `ProbabilityTheory.iwpDerivativeKernel_apply`, `ProbabilityTheory.iwpDerivativeKernel_symm`, `ProbabilityTheory.iwpDerivativeKernel_zero_order`, `ProbabilityTheory.isCovarianceKernel_iwpDerivativeKernel`, `ProbabilityTheory.iwpDerivativeKernel_gaussianProcessLaw_spec`.
- `ProbabilityTheory.spatiotemporalKernel`, `ProbabilityTheory.spatiotemporalKernel_def`, `ProbabilityTheory.spatiotemporalKernel_apply`, `ProbabilityTheory.spatiotemporalKernel_symm`, `ProbabilityTheory.isCovarianceKernel_spatiotemporalKernel`, `ProbabilityTheory.spatiotemporalKernel_gaussianProcessLaw_spec`, `ProbabilityTheory.spatiotemporal_iwp_gaussianProcessLaw_spec`.
- `ProbabilityTheory.spatialGramMatrix`, `ProbabilityTheory.spatialGramMatrix_def`, `ProbabilityTheory.spatialGramMatrix_apply`, `ProbabilityTheory.spatialGramMatrix_isSymm`, `ProbabilityTheory.spatialGramMatrix_posSemidef`.
- `ProbabilityTheory.spatiotemporalDiffusion`, `ProbabilityTheory.spatiotemporalDiffusion_def`, `ProbabilityTheory.spatiotemporalDiffusion_apply`, `ProbabilityTheory.spatiotemporalKernel_grid_eq_kronecker`, `ProbabilityTheory.spatiotemporalDiffusion_isSymm`, `ProbabilityTheory.spatiotemporalDiffusion_posSemidef`.
- `ProbabilityTheory.exists_spatiotemporal_iwp_kernel_witness`.

**Literature-linked results**

- *theorem, close match* — Proves symmetry, positive semidefiniteness, closed-form boundary evaluations, and covariance realization of integrated Brownian motion. (32 declarations; Aronszajn 1950)

**Sources**: [Wahba 1990](https://doi.org/10.1137/1.9781611970128), *Spline Models for Observational Data*; [Berlinet & Thomas-Agnan 2004](https://doi.org/10.1007/978-1-4419-9096-9), *Reproducing Kernel Hilbert Spaces in Probability and Statistics*; [Janson 1997](https://doi.org/10.1017/cbo9780511526169), *Gaussian Hilbert Spaces*; [Aronszajn 1950](https://doi.org/10.1090/s0002-9947-1950-0051437-7), *Theory of reproducing kernels*


### Dyadic Chaining and the Kolmogorov–Chentsov Continuous Modification Theorem

`PaperLib.Probability.Process.KolmogorovChentsov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Process/KolmogorovChentsov.lean) · 34 public theorems · 5 definitions · 1,006 lines

Dyadic floor projections on `ℝ≥0`, deterministic dyadic chaining and local/global Hölder bounds in pseudometric spaces, maximal dyadic increment moment and Borel–Cantelli tail bounds for `IsAEKolmogorovProcess`, the Kolmogorov–Chentsov continuous and locally `γ`-Hölder modification theorem (almost-sure, universal, Borel-measurable, and raw-filtration `StronglyAdapted`), and sharpness at the critical exponent `q = 1`.

**Main declarations**

- `ProbabilityTheory.dyadicFloorTime`, `ProbabilityTheory.dist_dyadicFloorTime_succ_le`, `ProbabilityTheory.dist_le_of_tendsto_dyadicFloorTime`, `ProbabilityTheory.exists_tendstoUniformlyOn_dyadicFloorTime`, `ProbabilityTheory.holderOnWith_of_tendsto_dyadicFloorTime`.
- `ProbabilityTheory.IsKolmogorovProcess.lintegral_iSup_dyadic_edist_rpow_le`, `ProbabilityTheory.IsAEKolmogorovProcess.lintegral_iSup_dyadic_edist_rpow_le`, `ProbabilityTheory.IsAEKolmogorovProcess.tsum_measure_iSup_dyadic_edist_gt_ne_top`.
- `ProbabilityTheory.IsAEKolmogorovProcess.exists_ae_holderOnWith_isModification`, `ProbabilityTheory.IsAEKolmogorovProcess.exists_forall_holderOnWith_isModification`, `ProbabilityTheory.IsAEKolmogorovProcess.exists_measurable_forall_holderOnWith_isModification`, `ProbabilityTheory.IsAEKolmogorovProcess.exists_stronglyAdapted_ae_holderOnWith_isModification`.
- `ProbabilityTheory.unitJumpProcess`, `ProbabilityTheory.isKolmogorovProcess_unitJumpProcess`, `ProbabilityTheory.not_exists_ae_continuous_isModification_unitJumpProcess`, `ProbabilityTheory.exists_isKolmogorovProcess_gt_one_Icc`.

**Literature-linked results**

- *theorem, exact match* — Proves almost-sure, universal pathwise, Borel-measurable, and strongly adapted Kolmogorov-Chentsov Holder modification theorems. (34 declarations; Talagrand 2014; Dudley 1999)

**Sources**: [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Talagrand 2014](https://doi.org/10.1007/978-3-642-54075-2), *Upper and Lower Bounds for Stochastic Processes*; [Dudley 1999](https://doi.org/10.1017/cbo9780511665622), *Uniform Central Limit Theorems*


### Kolmogorov–Chentsov Hölder Continuity on the Unit 2-Sphere

`PaperLib.Probability.Process.KolmogorovContinuity.Sphere` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Process/KolmogorovContinuity/Sphere.lean) · 22 public theorems · 4 definitions · 684 lines

Flags: 1 formalization caveat

This module proves the Kolmogorov–Chentsov Hölder modification theorem on the unit 2-sphere `Metric.sphere (0 : EuclideanSpace ℝ (Fin 3)) 1` via antipodal equatorial stereographic charts mapping open caps bi-Lipschitzly into `[-2, 2] × [-2, 2]`, deduces the geodesic-metric Hölder bound in `TauCeti.sphereDist`, establishes simultaneous `γ`-Hölder regularity (`0 < γ < β`) for centered Gaussian random fields on `S²` with increment variance `O(d_S²(x, y)^{2 β})`, and provides two non-degenerate Gaussian field witnesses on `S²` (`β = 1` and `β = 1 / 2`).

**Main declarations**

- `MemHolder.sphereDist_bound`: chordal-to-geodesic Hölder bound in `TauCeti.sphereDist`.
- `ProbabilityTheory.sphereStereoCap`, `ProbabilityTheory.sphereChartRectToPlane`, `ProbabilityTheory.sphereStereoChartInv`, `ProbabilityTheory.sphereStereoChart`: open stereographic caps and bi-Lipschitz compact-square charts on unit 2-spheres.
- `ProbabilityTheory.IsAEKolmogorovProcess.exists_holderModification_sphere`: continuous `γ`-Hölder modification on `S²` for `0 < γ < (q - 2) / p` (`2 < q`), unique up to indistinguishability.
- `ProbabilityTheory.IsGaussianProcess.isAEKolmogorovProcess_sphere_of_var_le`, `ProbabilityTheory.exists_holderModification_sphere_of_isGaussianProcess`: all-order even Kolmogorov moment bounds and simultaneous `γ`-Hölder (`0 < γ < β`) continuous modification for centered Gaussian random fields on `S²`.
- `ProbabilityTheory.exists_holderModification_sphere_linearCoordinate_witness`, `ProbabilityTheory.exists_holderModification_sphere_sqrtInner_witness`: non-degenerate Gaussian random field witnesses on `S²` at `β = 1` and `β = 1 / 2`.

**Literature-linked results**

- *theorem, close match* — Proves bi-Lipschitz distortion bounds across stereographic caps and derives the Kolmogorov-Chentsov Holder modification theorem on S^2. (22 declarations; Lang & Schwab 2015)

**Sources**: [Marinucci & Peccati 2011](https://doi.org/10.1017/cbo9780511751677), *Random Fields on the Sphere*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Lang & Schwab 2015](https://doi.org/10.1214/14-aap1067), *Isotropic Gaussian random fields on the sphere: Regularity, fast simulation and stochastic partial differential equations*


### Laplace-Mixture Stationary Covariance Kernels and Fluctuation-Dissipation Relations

`PaperLib.Probability.Process.LaplaceMixtureCovariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Process/LaplaceMixtureCovariance.lean) · 26 public theorems · 2 definitions · 867 lines

This module develops the theory of completely monotone stationary covariance functions represented as Laplace transforms of finite positive spectral measures on $[0, \infty)$, together with their companion relaxation response functions, fluctuation-dissipation identities, positive-semidefinite kernel structure, and asymptotic Cesàro cross-covariance inequalities:

1. **Laplace-mixture covariance and response functions**: for an asymptotic floor $c_\infty \in \mathbb{R}$ and a measure $\mu$ on $\mathbb{R}$, `laplaceMixtureCov cInf μ τ = cInf + ∫ a, Real.exp (-a * τ) ∂μ` and `laplaceMixtureResp μ τ = ∫ a, a * Real.exp (-a * τ) ∂μ`, with endpoint evaluations, monotonicity on $[0, \infty)$, and exponential convergence to $c_\infty$ under a spectral gap $\mu((-\infty, \iota)) = 0$ ($\iota > 0$).
2. **Fluctuation-dissipation relation and integrated response**: for every finite measure $\mu$ concentrated on $[0, \infty)$ and every lag $\tau > 0$, `laplaceMixtureCov cInf μ` is differentiable at $\tau$ with derivative `-laplaceMixtureResp μ τ`, yielding the integrated fluctuation-dissipation identity on compact subintervals of $(0, \infty)$ as well as global increment Lipschitz bounds when $\int a\,\mathrm{d}\mu(a) < \infty$.
3. **Positive-semidefinite covariance kernel and asymptotic Cesàro variance bound**: for $c_\infty \ge 0$ and $\mu$ finite and concentrated on $[0, \infty)$, `(t, s) ↦ laplaceMixtureCov cInf μ |t - s|` satisfies `ProbabilityTheory.IsCovarianceKernel`, and any $L^2$ process asymptotically governed by a time-translation-invariant covariance limit $c_{\mathrm{tti}}(\tau) \to c_\infty$ and cross-correlation limit $c_*$ satisfies the intrinsic variance inequality $\mathbb{E}[X_*^2] + c_\infty - 2 c_* \ge 0$.
4. **Sharpness and saturation witnesses**: exact single-mode Ornstein-Uhlenbeck evaluation for a weighted Dirac spectral measure and failure of decay to $c_\infty$ at zero spectral gap.

**Main declarations**

- `ProbabilityTheory.laplaceMixtureCov`, `ProbabilityTheory.laplaceMixtureResp`: Laplace-mixture stationary covariance and companion response functions.
- `ProbabilityTheory.laplaceMixtureCov_zero`, `ProbabilityTheory.laplaceMixtureCov_zero_sub`, `ProbabilityTheory.antitoneOn_laplaceMixtureCov`, `ProbabilityTheory.laplaceMixtureCov_sub_le_exp`, `ProbabilityTheory.tendsto_laplaceMixtureCov_atTop`: endpoint mass, monotonicity, and spectral-gap exponential convergence.
- `ProbabilityTheory.hasDerivAt_laplaceMixtureCov`, `ProbabilityTheory.deriv_laplaceMixtureCov`, `ProbabilityTheory.neg_deriv_laplaceMixtureCov`, `ProbabilityTheory.intervalIntegral_laplaceMixtureResp`, `ProbabilityTheory.abs_laplaceMixtureCov_sub_le`, `ProbabilityTheory.two_mul_laplaceMixtureCov_zero_sub_le`: fluctuation-dissipation theorem, integrated response, and increment Lipschitz bounds.
- `ProbabilityTheory.isCovarianceKernel_exp_neg_mul_abs_sub`, `ProbabilityTheory.isCovarianceKernel_laplaceMixtureCov`: positive-semidefinite kernel property.
- `ProbabilityTheory.nonneg_secondMoment_add_ttiInf_sub_two_mul_crossLim`: asymptotic Cesàro positive-semidefiniteness bound for approximately stationary $L^2$ processes.
- `ProbabilityTheory.laplaceMixtureCov_smul_dirac`, `ProbabilityTheory.laplaceMixtureResp_smul_dirac`, `ProbabilityTheory.not_tendsto_laplaceMixtureCov_dirac_zero`: single-mode saturation and zero-gap counterexample.

**Literature-linked results**

- *theorem, exact match* — Proves positive semidefiniteness via Bernstein-Widder representation, monotonicity, and fluctuation-dissipation integral identities. (26 declarations; Schoenberg 1938; Aronszajn 1950)

**Sources**: [Schilling, Song & Vondraček 2012](https://doi.org/10.1515/9783110269338), *Bernstein Functions*; [Widder 1942](https://doi.org/10.1515/9781400876457), *The Laplace Transform*; [Berlinet & Thomas-Agnan 2004](https://doi.org/10.1007/978-1-4419-9096-9), *Reproducing Kernel Hilbert Spaces in Probability and Statistics*; [Schoenberg 1938](https://doi.org/10.2307/1968466), *Metric Spaces and Completely Monotone Functions*; [Aronszajn 1950](https://doi.org/10.1090/s0002-9947-1950-0051437-7), *Theory of reproducing kernels*


### Metric-Entropy Kolmogorov–Chentsov Moment Chaining and Tightness

`PaperLib.Probability.Process.MetricKolmogorovChentsov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Process/MetricKolmogorovChentsov.lean) · 12 public theorems · 3 definitions · 1,394 lines

Quantitative multi-dimensional Kolmogorov–Chentsov $L^p$ Hölder seminorm, $L^p$ supremum, Bochner-integral, high-probability equicontinuity, and $C(T, F)$-tightness theorems for continuous stochastic processes indexed by compact subsets `T : Set E` of an arbitrary finite-dimensional real normed space `E` of dimension `d = Module.finrank ℝ E`.

**Main declarations**

- `ProbabilityTheory.metricKolmogorovHolderConst`, `ProbabilityTheory.metricKolmogorovHolderConst_def`, `ProbabilityTheory.metricKolmogorovSupConst`, `ProbabilityTheory.metricKolmogorovSupConst_def`.
- `ProbabilityTheory.lintegral_iSup_holder_edist_rpow_le_of_kolmogorov`, `ProbabilityTheory.lintegral_iSup_edist_rpow_le_of_kolmogorov`, `ProbabilityTheory.integrable_sSup_dist_rpow_of_kolmogorov`, `ProbabilityTheory.integral_sSup_dist_rpow_le_of_kolmogorov`, `ProbabilityTheory.integral_sSup_dist_pow_le_of_kolmogorov`.
- `ProbabilityTheory.exists_holder_and_norm_bound_prob_ge_of_kolmogorov`, `ProbabilityTheory.isTightMeasureSet_continuousMap_of_kolmogorov`.
- `ProbabilityTheory.exists_metricKolmogorovChentsov_witness`, `ProbabilityTheory.exists_kolmogorov_critical_holder_gt`, `ProbabilityTheory.exists_kolmogorov_critical_not_isTightMeasureSet`.

**Literature-linked results**

- *theorem, close match* — Proves quantitative L^p Holder seminorm, supremum expectation, high-probability equicontinuity, and C(T, F)-tightness theorems. (12 declarations; Ledoux & Talagrand 1991; Boucheron, Lugosi & Massart 2013)

**Sources**: [Talagrand 2014](https://doi.org/10.1007/978-3-642-54075-2), *Upper and Lower Bounds for Stochastic Processes*; [Dudley 1999](https://doi.org/10.1017/cbo9780511665622), *Uniform Central Limit Theorems*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*


### Modifications of Stochastic Processes and Galmarino's Causality Test

`PaperLib.Probability.Process.Modification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Process/Modification.lean) · 48 public theorems · 3 definitions · 767 lines

This module develops the theory of modifications of stochastic processes, invariance of single-time, finite-dimensional, and product-space path laws under modifications, path-regularity upgrades from modification to indistinguishability on countable, separable, and second-countable linearly ordered index spaces, strict separation counterexamples, and Galmarino's causality test characterizing stopping times for the canonical filtration `MeasureTheory.Filtration.piLE` on trajectory space.

**Main declarations**

- ### Re-exported from `PaperLib.Probability.StochasticProcess.Modification`
- `ProbabilityTheory.IsModification`: coordinatewise almost-everywhere equality `∀ t, X t =ᵐ[P] Y t` of stochastic processes.
- `ProbabilityTheory.Indistinguishable.isModification`: indistinguishability implies modification.
- `ProbabilityTheory.isAEKolmogorovProcess_iff_exists_isModification`: characterization of `IsAEKolmogorovProcess` via existence of a `IsKolmogorovProcess` modification.
- `ProbabilityTheory.IsModification.identDistrib_eval`, `ProbabilityTheory.IsModification.map_eval_eq`, `ProbabilityTheory.IsModification.map_restrict_eq`: single-time and restricted-law invariance.
- `ProbabilityTheory.IsModification.indistinguishable_of_countable`: upgrade from modification to indistinguishability on countable index sets.
- ### Defined in this module
- `ProbabilityTheory.IsKolmogorovProcess.isAEKolmogorovProcess_of_isModification`, `ProbabilityTheory.IsAEKolmogorovProcess.congr_isModification`: permanence of `IsAEKolmogorovProcess` under `IsModification`.
- `ProbabilityTheory.IsModification.ae_eq_finset_restrict`, `ProbabilityTheory.IsModification.identDistrib_finset_restrict`, `ProbabilityTheory.IsModification.map_pi_eq`, `ProbabilityTheory.IsModification.map_pi_eq_of_isFiniteMeasure`, `ProbabilityTheory.IsModification.identDistrib_pi`: invariance of finite-dimensional and full trajectory laws under modifications.
- `ProbabilityTheory.indistinguishable_iff_isModification_of_countable`: equivalence of modification and indistinguishability on countable index sets.
- `ProbabilityTheory.IsModification.indistinguishable_of_ae_continuous`, `ProbabilityTheory.indistinguishable_iff_isModification_of_ae_continuous`: upgrade from modification to indistinguishability for almost surely continuous processes on separable spaces.
- `ProbabilityTheory.eq_of_isRightContinuous_of_eqOn`, `ProbabilityTheory.eq_of_isLeftContinuous_of_eqOn`, `ProbabilityTheory.IsModification.indistinguishable_of_ae_isRightContinuous`, `ProbabilityTheory.indistinguishable_iff_isModification_of_ae_isRightContinuous`, `ProbabilityTheory.IsModification.indistinguishable_of_ae_isLeftContinuous`, `ProbabilityTheory.indistinguishable_iff_isModification_of_ae_isLeftContinuous`, `ProbabilityTheory.IsModification.indistinguishable_of_ae_isCadlag`, `ProbabilityTheory.IsModification.indistinguishable_of_ae_isCaglad`: deterministic uniqueness and indistinguishability upgrades for right- and left-continuous processes on general second-countable linear orders.
- `ProbabilityTheory.diagonalSpikeProcess`, `ProbabilityTheory.isModification_diagonalSpikeProcess_zero`, `ProbabilityTheory.not_indistinguishable_diagonalSpikeProcess_zero`, `ProbabilityTheory.exists_ne_and_indistinguishable_Icc`: strict separation between modification and indistinguishability and nontrivial indistinguishable distinct processes on `[0, 1]`.
- `MeasureTheory.IsGalmarinoCausal`, `MeasureTheory.IsStoppingTime.isGalmarinoCausal`, `MeasureTheory.IsStoppingTime.eq_of_forall_le_eq`, `MeasureTheory.isStoppingTime_piLE_iff_isGalmarinoCausal`, `MeasureTheory.tfae_isStoppingTime_piLE`: Galmarino's causality test on canonical trajectory space `Π i, X i`.
- `MeasureTheory.binaryLookaheadTime`, `MeasureTheory.measurableSet_binaryLookaheadTime_le`, `MeasureTheory.not_isGalmarinoCausal_binaryLookaheadTime`, `MeasureTheory.not_isStoppingTime_piLE_binaryLookaheadTime`: one-step lookahead witness separating product measurability of level sets from Galmarino causality.

**Literature-linked results**

- *theorem, exact match* — Proves invariance of finite-dimensional and product-space path laws under modifications and formalizes Galmarino's stopping-time test. (48 declarations; Karatzas & Shreve 1998; Kallenberg 2021)

**Sources**: [Dellacherie & Meyer 1978](https://doi.org/10.1016/s0304-0208(08)x7141-5), *Probabilities and Potential*; [Rogers & Williams 2000](https://doi.org/10.1017/cbo9780511805141), *Diffusions, Markov Processes and Martingales*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Nth-Order Fractional Brownian Motion: Kernel, Integral Recursion, and Existence

`PaperLib.Probability.Process.NthFractionalBrownian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Process/NthFractionalBrownian.lean) · 31 public theorems · 7 definitions · 1,408 lines

This module defines the `n`-th order fractional Brownian motion (`n`-fBm) normalization constant `nfbmConst` and covariance kernel `nfbmCov` for arbitrary order `n : ℕ` and Hurst parameter `H : ℝ`, establishes the double-integral recursion relating `(n + 1, H)` to `(n, H - 1)` via the Fundamental Theorem of Calculus, defines the process predicate `IsNthOrderFractionalBrownianMotion`, proves existence of an everywhere-continuous `(n - 1)`-times continuously differentiable realization on `(0, ∞)` for every `n ≥ 1` and `n - 1 < H < n` by inductive integration and characteristic-function Gaussianity, deduces positive semidefiniteness `isCovarianceKernel_nfbmCov` (with a sharp negative witness at `H = 3 / 2, n = 1`), and transfers `C¹` (`n ≥ 2`) and `C²` (`n ≥ 3`) path regularity to arbitrary `n`-fBm realizations.

**Main declarations**

- `ProbabilityTheory.nfbmConst`, `ProbabilityTheory.nfbmConst_def`, `ProbabilityTheory.nfbmConst_apply`, `ProbabilityTheory.nfbmConst_pos`, `ProbabilityTheory.nfbmConst_pos_of_Ioo`, `ProbabilityTheory.nfbmConst_eq_const_sub_one`: normalization constant `C_H = (Γ(2H + 1) |sin(πH)|)⁻¹`, positivity, and shift recurrence.
- `ProbabilityTheory.nfbmCov`, `ProbabilityTheory.nfbmCov_def`, `ProbabilityTheory.nfbmCov_apply`, `ProbabilityTheory.nfbmCov_symm`, `ProbabilityTheory.nfbmCov_zero_left`, `ProbabilityTheory.nfbmCov_zero_right`, `ProbabilityTheory.nfbmCov_one_apply`, `ProbabilityTheory.nfbmCov_smul`, `ProbabilityTheory.nfbmCov_self`, `ProbabilityTheory.nfbmCov_self_pos`: `n`-th order fractional Brownian covariance kernel, symmetry, boundary vanishing, `n = 1` reduction, `2H`-self-similarity, and closed-form diagonal positivity.
- `ProbabilityTheory.nfbmCov_succ_eq_integral`: double-integral recursion from `(n, H - 1)` to `(n + 1, H)`.
- `ProbabilityTheory.IsNthOrderFractionalBrownianMotion`, `ProbabilityTheory.IsNthOrderFractionalBrownianMotion.isProbabilityMeasure`, `ProbabilityTheory.IsNthOrderFractionalBrownianMotion.aemeasurable`, `ProbabilityTheory.IsNthOrderFractionalBrownianMotion.integrable_eval`, `ProbabilityTheory.IsNthOrderFractionalBrownianMotion.memLp_two_eval`, `ProbabilityTheory.IsNthOrderFractionalBrownianMotion.variance_eval`, `ProbabilityTheory.IsNthOrderFractionalBrownianMotion.hasLaw_eval`, `ProbabilityTheory.IsNthOrderFractionalBrownianMotion.eval_zero_ae_eq_zero`, `ProbabilityTheory.IsNthOrderFractionalBrownianMotion.hasLaw_sub`, `ProbabilityTheory.IsNthOrderFractionalBrownianMotion.integral_sub_sq`, `ProbabilityTheory.IsNthOrderFractionalBrownianMotion.congr`: `n`-th order fractional Brownian motion predicate and marginal/increment laws.
- `ProbabilityTheory.exists_contDiff_isNthOrderFractionalBrownianMotion`, `ProbabilityTheory.isCovarianceKernel_nfbmCov`, `ProbabilityTheory.not_isCovarianceKernel_nfbmCov_two_one`, `ProbabilityTheory.IsNthOrderFractionalBrownianMotion.ae_contDiffOn_Ioi_one`, `ProbabilityTheory.IsNthOrderFractionalBrownianMotion.ae_contDiffOn_Ioi_two`, `ProbabilityTheory.not_isNthOrderFractionalBrownianMotion_zero`: inductive `C^{n - 1}` realization, positive semidefiniteness with sharpness witness, law-transfer path smoothness (`C¹` for `n ≥ 2`, `C²` for `n ≥ 3`), and a proof that the zero process fails to be an `n`-fBm.

**Literature-linked results**

- *theorem, exact match* — Proves positivity, symmetry, integral recursion from (n-1)-fBm, and Kolmogorov existence of n-th order fractional Brownian motion. (31 declarations; Perrin, Harba, Berzin-Joseph et al. 2001; Ma 2013)

**Sources**: [Biagini, Hu, Øksendal & Zhang 2008](https://doi.org/10.1007/978-1-84628-797-8), *Stochastic Calculus for Fractional Brownian Motion and Applications*; [Samorodnitsky & Taqqu 2017](https://doi.org/10.1201/9780203738818), *Stable Non-Gaussian Random Processes*; [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Perrin, Harba, Berzin-Joseph et al. 2001](https://doi.org/10.1109/78.917808), *nth-order fractional Brownian motion and fractional Gaussian noises*; [Ma 2013](https://doi.org/10.1137/s0040585x97986230), *The Schoenberg-Lévy Kernel and Relationships among Fractional Brownian Motion, Bifractional Brownian Motion, and Others*


### Optional $\sigma$-Algebra, the Chung–Doob–Meyer Hierarchy, and Strict-Past Measurability

`PaperLib.Probability.Process.Optional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Process/Optional.lean) · 78 public theorems · 7 definitions · 943 lines

This module develops the optional $\sigma$-algebra $\mathcal{O}(\mathcal{F})$ generated by right-closed stochastic rays $\llbracket \tau, \infty \llbracket$ of stopping times, optional and strongly optional processes, bounded stochastic-interval generation, the Chung–Doob–Meyer inclusion hierarchy $\mathcal{P}(\mathcal{F}) \le \mathcal{O}(\mathcal{F}) \le \mathrm{Prog}(\mathcal{F})$ with its discrete-time collapse on $\mathbb{N}$, announced stopping times and predictable measurability of their stochastic intervals and graphs, the strict-past $\sigma$-algebra $\mathcal{F}_{\tau-}$ and the Dellacherie–Meyer strict-past measurability theorem, and a discrete coin-flip separation witness.

**Main declarations**

- `MeasureTheory.Filtration.rayOptional`: optional $\sigma$-algebra on `ι × Ω`.
- `MeasureTheory.IsRayOptional`, `MeasureTheory.IsStronglyRayOptional`, `MeasureTheory.IsStronglyRayOptional.indicator_ge`, `MeasureTheory.IsStronglyRayOptional.ite_ge`: optional and strongly optional stochastic processes and preorder ray cutoffs.
- `MeasureTheory.Filtration.rayOptional_eq_generateFrom_Ico`: generation of `ℱ.rayOptional` by bounded half-open stochastic intervals `⟦σ, τ⟦`.
- `MeasureTheory.Filtration.predictable_le_rayOptional`, `MeasureTheory.Filtration.rayOptional_le_progressive`: Chung–Doob–Meyer hierarchy `ℱ.predictable ≤ ℱ.rayOptional ≤ ℱ.progressive`.
- `MeasureTheory.Filtration.rayOptional_eq_progressive_nat`, `MeasureTheory.isStronglyRayOptional_iff_stronglyAdapted_nat`, `MeasureTheory.isRayOptional_iff_adapted_nat`: discrete-time collapse on `ℕ`.
- `MeasureTheory.IsAnnouncedBy`, `MeasureTheory.IsAnnouncedStoppingTime`: announcing sequences and announced stopping times, with predictable measurability of `⟦τ, ∞⟦`, `⟦⊥, τ⟦`, and `⟦τ⟧`.
- `MeasureTheory.strictPast`: strict-past $\sigma$-algebra $\mathcal{F}_{\tau-}$ of a random time.
- `MeasureTheory.IsStronglyPredictable.stronglyMeasurable_strictPast_stoppedValue`: the Dellacherie–Meyer strict-past measurability theorem for predictable stopped values.
- `MeasureTheory.coinStepFiltration`, `MeasureTheory.coinJumpProcess`: `[Nontrivial]` discrete coin-flip witness separating `predictable` from `optional` and `strictPast` from `IsStoppingTime.measurableSpace`.

**Literature-linked results**

- *theorem, exact match* — Proves equivalence of optional, progressive, and adapted hierarchy inclusions and Dellacherie-Meyer strict-past F_{tau-} theorems. (78 declarations; Protter 2005; Jacod & Shiryaev 2003)

**Sources**: [Dellacherie & Meyer 1978](https://doi.org/10.1016/s0304-0208(08)x7141-5), *Probabilities and Potential*; [Dellacherie & Meyer 1982](https://doi.org/10.1016/s0304-0208(08)x7175-0), *Probabilities and Potential B - Theory of Martingales*; [Chung & Williams 1990](https://doi.org/10.1007/978-1-4612-4480-6), *Introduction to Stochastic Integration*; [Protter 2005](https://doi.org/10.1007/978-3-662-10061-5), *Stochastic Integration and Differential Equations*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*


### Rational Difference-Quotient Criteria and Pathwise Differentiability Transfer

`PaperLib.Probability.Process.PathDifferentiability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Process/PathDifferentiability.lean) · 13 public theorems · 4 definitions · 955 lines

This module establishes countable rational difference-quotient characterizations of `C¹` and `C²` regularity for real functions on open intervals `(a, b) ⊆ ℝ` and uses them to show that `C¹` and `C²` sample-path regularity on `(0, ∞)` is a measurable path-space event transferred across stochastic processes having the same law on `ℝ≥0 → ℝ`.

**Main declarations**

- `ProbabilityTheory.hasRationalC1QuotientsOn`, `ProbabilityTheory.hasRationalC1QuotientsOn_def`, `ProbabilityTheory.hasRationalC1QuotientsOn_iff`: countable rational Cauchy difference-quotient predicate on `(a, b)` for first-order differentiability.
- `ProbabilityTheory.hasRationalC2QuotientsOn`, `ProbabilityTheory.hasRationalC2QuotientsOn_def`, `ProbabilityTheory.hasRationalC2QuotientsOn_iff`: countable rational forward-slope Cauchy predicate on `(a, b)` for second-order differentiability.
- `ProbabilityTheory.measurableSet_setOf_hasRationalC1QuotientsOn`, `ProbabilityTheory.measurableSet_setOf_hasRationalC2QuotientsOn`: measurability of the rational `C¹` and `C²` path events on `ℝ≥0 → ℝ`.
- `ProbabilityTheory.hasRationalC1QuotientsOn_of_contDiffOn`, `ProbabilityTheory.contDiffOn_one_of_hasRationalC1QuotientsOn`, `ProbabilityTheory.hasRationalC2QuotientsOn_of_contDiffOn`, `ProbabilityTheory.contDiffOn_two_of_hasRationalC2QuotientsOn`: equivalence between `C¹`/`C²` regularity on `(0, ∞)` (via compact subintervals) and the rational Cauchy criteria.
- `ProbabilityTheory.exists_measurable_indistinguishable_of_ae_continuousOn_Ioi`: construction of a coordinatewise measurable indistinguishable modification on `ℝ≥0` from a.e. measurability and a.s. continuity on `(0, ∞)`.
- `ProbabilityTheory.ae_contDiffOn_Ioi_one_of_map_eq`, `ProbabilityTheory.ae_contDiffOn_Ioi_two_of_map_eq`: transfer of `P`-a.s. `C¹` and `C²` sample-path regularity on `(0, ∞)` across processes sharing the same law on `ℝ≥0 → ℝ`.

**Literature-linked results**

- *theorem, close match* — Proves Borel measurability of the event of C^1 or C^2 path regularity and transfers regularity between process modifications. (13 declarations; Revuz & Yor 1999; Karatzas & Shreve 1998)

**Sources**: [Dudley 2002](https://doi.org/10.1017/cbo9780511755347), *Real Analysis and Probability*; [Pollard 2001](https://doi.org/10.1017/cbo9780511811555), *A User's Guide to Measure Theoretic Probability*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*


### Discrete-Time Predictable Absolute Continuity

`PaperLib.Probability.Process.PredictableAbsoluteContinuity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Process/PredictableAbsoluteContinuity.lean) · 3 public theorems · 3 definitions · 1,190 lines

This module proves the discrete-time Kabanov–Liptser–Shiryaev / Jacod–Shiryaev predictable absolute continuity theorem characterizing `P.trim (iSup_le ℱ.le) ≪ Q.trim (iSup_le ℱ.le)` via the `P`-almost sure summability of `predictableHellingerStep ℱ P Q`, together with product Bernoulli separation witnesses on `ℕ → Bool`.

**Main declarations**

- `ProbabilityTheory.absolutelyContinuous_trim_iSup_iff_ae_summable_predictableHellingerStep`: discrete-time Kabanov–Liptser–Shiryaev / Jacod–Shiryaev predictable absolute continuity theorem.
- `ProbabilityTheory.exists_nontrivial_absolutelyContinuous_trim_iSup`, `ProbabilityTheory.exists_nontrivial_not_absolutelyContinuous_trim_iSup`: product Bernoulli separation witnesses on `ℕ → Bool`.

**Literature-linked results**

- *theorem, exact match* — Proves equivalence between absolute continuity on the supremum sigma-algebra and almost-sure summability of predictable Hellinger steps. (3 declarations; Kabanov, Liptser & Shiryaev 1979; Kabanov, Liptser & Shiryaev 1980)

**Sources**: [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Liptser & Shiryayev 1977](https://doi.org/10.1007/978-1-4757-1665-8), *Statistics of Random Processes I*; [Shiryaev 1996](https://doi.org/10.1007/978-1-4757-2539-1), *Probability*; [Kabanov, Liptser & Shiryaev 1979](https://doi.org/10.1070/sm1979v035n05abeh001615), *Absolute Continuity and Singularity of Locally Absolutely Continuous Probability Distributions. I*; [Kabanov, Liptser & Shiryaev 1980](https://doi.org/10.1070/sm1980v036n01abeh001760), *Absolute Continuity and Singularity of Locally Absolutely Continuous Probability Distributions. II*


### Hilbert Space of Square-Integrable Progressively Measurable Processes

`PaperLib.Probability.Process.ProgressiveL2` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Process/ProgressiveL2.lean) · 25 public theorems · 8 definitions · 1,223 lines

This module constructs the Hilbert space $\mathcal{A}$ of square-integrable progressively measurable real-valued processes on a finite deterministic horizon $[0, T]$ (continuous time) as well as its discrete-time counterpart over a finite adapted time grid $\mathbb{T} \cong \mathrm{Fin}\,(N + 1)$.

**Main declarations**

- `ProbabilityTheory.SeparableSigmaAlgebra`, `ProbabilityTheory.separableSigmaAlgebra_def`, `ProbabilityTheory.separableSigmaAlgebra_iff`, `ProbabilityTheory.separableSigmaAlgebra_of_countablyGenerated`, `ProbabilityTheory.separableSigmaAlgebra_of_isCountablyGenerated`, `ProbabilityTheory.SeparableSigmaAlgebra.isSeparable_trim`: separable sub-$\sigma$-algebras via countable $\mathbb{P}$-symmetric-difference density.
- `ProbabilityTheory.progTimeMeasure`, `ProbabilityTheory.IntervalProgressiveL2`, `ProbabilityTheory.progressive_le_prod_Icc`, `ProbabilityTheory.instCompleteSpaceIntervalProgressiveL2`, `ProbabilityTheory.IntervalProgressiveL2.inner_eq_integral`, `ProbabilityTheory.IntervalProgressiveL2.norm_sq_eq_integral`, `ProbabilityTheory.IntervalProgressiveL2.inner_eq_expectation_integral`, `ProbabilityTheory.IntervalProgressiveL2.inner_eq_expectation_intervalIntegral`, `ProbabilityTheory.IsLeftContinuousFiltration`, `ProbabilityTheory.IntervalProgressiveL2.separableSpace_of_isLeftContinuous`: continuous-time Hilbert space of $\mathbb{F}$-progressive $L^2(\mathrm{d}t \otimes \mathbb{P})$ processes on $[0, T] \times \Omega$ and its separability theorem.
- `ProbabilityTheory.discreteAdaptedSigma`, `ProbabilityTheory.discreteAdaptedMeasure`, `ProbabilityTheory.DiscreteAdaptedL2`, `ProbabilityTheory.discreteAdaptedSigma_le_prod`, `ProbabilityTheory.instCompleteSpaceDiscreteAdaptedL2`, `ProbabilityTheory.DiscreteAdaptedL2.inner_eq_integral`, `ProbabilityTheory.DiscreteAdaptedL2.separableSpace`: discrete-time finite-grid Hilbert space of adapted square-integrable processes and its separability theorem.
- `ProbabilityTheory.exists_nontrivial_separableSpace_intervalProgressiveL2`, `ProbabilityTheory.exists_not_separableSigmaAlgebra`: `[Nontrivial]` positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Proves separability and Hilbert-space completeness of progressively measurable L^2 processes. (25 declarations; Revuz & Yor 1999; Dellacherie & Meyer 1982)

**Sources**: [Chung & Williams 1990](https://doi.org/10.1007/978-1-4612-4480-6), *Introduction to Stochastic Integration*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Protter 2005](https://doi.org/10.1007/978-3-662-10061-5), *Stochastic Integration and Differential Equations*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Dellacherie & Meyer 1982](https://doi.org/10.1016/s0304-0208(08)x7175-0), *Probabilities and Potential B - Theory of Martingales*


### Ryll–Nardzewski Theorem on Natural Boundaries of Random Power Series

`PaperLib.Probability.Process.RyllNardzewski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Process/RyllNardzewski.lean) · 1 public theorems · 9 definitions · 1,180 lines

This module proves the classical theorem of Ryll–Nardzewski (1953) characterizing independent complex random power series with convergence radius `1` that fail to have the unit circle as a natural boundary almost surely: following Kahane's proof via Kolmogorov's zero–one law, coordinate-swap invariance on sequence space, and rotation gluing, there exists a deterministic centering power series `g : ℂ⟦X⟧` such that `(PowerSeries.mk (fun j ↦ a j ω) - g).radius > 1` almost surely.

**Main declarations**

- `ProbabilityTheory.ryllNardzewski_naturalBoundary`: unconditional proof under standard Lean axioms of the Ryll–Nardzewski dichotomy for independent measurable coefficient sequences on any probability space `(Ω, μ)`.

**Literature-linked results**

- *theorem, exact match* — Proves Ryll-Nardzewski's theorem solving Blackwell's conjecture that either the unit circle is almost surely a natural boundary or a deterministic power series translates analyticity. (1 declaration; Ryll-Nardzewski 1953)

**Sources**: [Dudley 2002](https://doi.org/10.1017/cbo9780511755347), *Real Analysis and Probability*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Ryll-Nardzewski 1953](https://doi.org/10.4064/sm-13-1-30-36), *D. Blackwell's conjecture on power series with random coefficients*


### Continuous-Parameter Cramér–Rozanov Spectral Representation and Lévy–Rozanov Inversion

`PaperLib.Probability.Process.SpectralRepresentation.ContinuousTime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Process/SpectralRepresentation/ContinuousTime.lean) · 53 public theorems · 12 definitions · 982 lines

Hilbert-space and harmonic-analytic spectral representation of multivariate continuous-parameter (`t : ℝ`) wide-sense stationary processes in `L²(Ω, P; ℂ)`, continuous-parameter Lévy–Rozanov interval inversion, and probability-space base-case and continuity-sharpness witnesses.

**Main declarations (in `PaperLib.ProbabilityTheory`)**

- `IsMultiWideSenseStationaryCont`, `stationaryContCorrMatrix`, `IsMultiWideSenseStationaryCont.isPosDefKernel_stationaryContCorrMatrix`, `IsMultiWideSenseStationaryCont.continuous_toLp`, `continuous_stationaryContCorrMatrix_apply`
- `bochnerRealMeasure`, `charFun_bochnerRealMeasure`, `integral_exp_bochnerRealMeasure`, `eq_bochnerRealMeasure`, `expCharLp`, `span_expCharLp_closure_eq_top`
- `contSpectralControlMeasure`, `contCramerRozanovMeasure`, `contSpectralDistMatrix`, `contCramerRozanovMeasure_stochIntegral_expCharLp_ae`, `stationaryContCorrMatrix_eq_integral_contSpectralDistMatrix`, `integral_mul_conj_contCramerRozanovMeasure`
- `tendsto_contLevyRozanov_interval_general`, `tendsto_contLevyRozanov_interval`, `harmonicOscillatorCont`, `contSpectralControlMeasure_harmonicOscillatorCont`, `discontinuousSpikeKernel`, `not_exists_isFiniteMeasure_integral_exp_discontinuousSpikeKernel`

**Literature-linked results**

- *theorem, close match* — Establishes mean-square continuity equivalences, Bochner spectral measure representations, multivariate continuous-time Cramér–Rozanov isometric stochastic spectral representations, Lévy–Rozanov interval inversion, and discontinuous kernel counterexamples. (53 declarations; Cramér 1940; Khintchine 1934; Bochner 1933)

**Sources**: [Brockwell & Davis 1991](https://doi.org/10.1007/978-1-4419-0320-4), *Time Series: Theory and Methods*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Cramér 1940](https://doi.org/10.2307/1968827), *On the Theory of Stationary Random Processes*; [Khintchine 1934](https://doi.org/10.1007/bf01449156), *Korrelationstheorie der stationären stochastischen Prozesse*; [Bochner 1933](https://doi.org/10.1007/bf01452844), *Monotone Funktionen, Stieltjessche Integrale und harmonische Analyse*


### The Multivariate Discrete-Time Cramér–Rozanov Spectral Representation

`PaperLib.Probability.Process.SpectralRepresentation.CramerRozanov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Process/SpectralRepresentation/CramerRozanov.lean) · 34 public theorems · 10 definitions · 1,011 lines

This module establishes the discrete-time multivariate Cramér–Rozanov spectral representation for `q`-dimensional wide-sense stationary sequences in `L²(Ω, P; ℂ)`:

1. **Multivariate wide-sense stationary sequences (`IsMultiWideSenseStationarySeq`)**: square-integrable two-sided complex sequences `η : Fin q → ℤ → Ω → ℂ` with shift-invariant expectations and cross-correlations, together with the real-valued counterpart `IsMultiWideSenseStationarySeqReal`, complexification `toComplex`, correlation matrix sequence `stationaryCorrMatrix`, and matrix-valued positive definiteness `isPosDefKernel_stationaryCorrMatrix`.
2. **Herglotz spectral measures on `[0, 2π)` and trigonometric `L²` density (`herglotzIcoMeasure`, `fourierModeLp`, `span_fourierModeLp_closure_eq_top`)**: pushes `TauCeti.herglotzMeasure` from `Circle` onto `[0, 2π) ⊆ ℝ` via `AddCircle.homeomorphCircle'` and `AddCircle.measurableEquivIco`, proves moment representation and uniqueness among finite Borel measures concentrated on `[0, 2π)`, and proves density of the trigonometric polynomials `span {ω ↦ exp(i ω n) : n ∈ ℤ}` in `Lp ℂ 2 μ` for every finite Borel measure `μ` on `ℝ` with `μ (Set.Ico 0 (2 * π))ᶜ = 0`.
3. **Cramér–Rozanov random spectral measures and cross-spectral distribution matrix (`spectralControlMeasure`, `cramerRozanovMeasure`, `spectralDistMatrix`)**: constructs the componentwise orthogonally scattered random measures `Φ_u` via Kolmogorov's isometric extension and the complex cross-spectral vector measures `F_{uν}` via four-term polarization, establishing the `P`-a.s. harmonic representation `η_u(n) = ∫ exp(i ω n) Φ_u(dω)`, cross-orthogonality `𝔼[Φ_u(Δ₁) conj(Φ_ν(Δ₂))] = F_{uν}(Δ₁ ∩ Δ₂)`, correlation integral recovery `B_{uν}(τ) = ∫ᵛ exp(i ω τ) dF_{uν}`, and concentration on `[0, 2π)`.

**Main declarations**

- `PaperLib.ProbabilityTheory.IsMultiWideSenseStationarySeq`, `PaperLib.ProbabilityTheory.IsMultiWideSenseStationarySeqReal`, `PaperLib.ProbabilityTheory.IsMultiWideSenseStationarySeqReal.toComplex`, `PaperLib.ProbabilityTheory.stationaryCorrMatrix`, `PaperLib.ProbabilityTheory.IsMultiWideSenseStationarySeq.isPosDefKernel_stationaryCorrMatrix`: multivariate wide-sense stationary sequences and positive-definite correlation kernels.
- `PaperLib.ProbabilityTheory.herglotzIcoMeasure`, `PaperLib.ProbabilityTheory.herglotzIcoMeasure_compl_Ico`, `PaperLib.ProbabilityTheory.integral_exp_herglotzIcoMeasure`, `PaperLib.ProbabilityTheory.eq_herglotzIcoMeasure`, `PaperLib.ProbabilityTheory.fourierModeLp`, `PaperLib.ProbabilityTheory.span_fourierModeLp_closure_eq_top`: Herglotz representing measures on `[0, 2π)` and trigonometric `L²` density.
- `PaperLib.ProbabilityTheory.spectralControlMeasure`, `PaperLib.ProbabilityTheory.cramerRozanovMeasure`, `PaperLib.ProbabilityTheory.spectralDistMatrix`: Cramér–Rozanov random spectral measures and cross-spectral distribution matrix.
- `PaperLib.ProbabilityTheory.cramerRozanovMeasure_stochIntegral_fourierModeLp`, `PaperLib.ProbabilityTheory.integral_mul_conj_cramerRozanovMeasure`, `PaperLib.ProbabilityTheory.integral_mul_conj_cramerRozanovMeasure_of_disjoint`, `PaperLib.ProbabilityTheory.integral_mul_conj_cramerRozanovMeasure_self`, `PaperLib.ProbabilityTheory.spectralDistMatrix_diag_apply`, `PaperLib.ProbabilityTheory.stationaryCorrMatrix_eq_integral_spectralDistMatrix`, `PaperLib.ProbabilityTheory.spectralDistMatrix_apply_eq_zero_of_disjoint_Ico`, `PaperLib.ProbabilityTheory.variation_spectralDistMatrix_compl_Ico`: multivariate Cramér–Rozanov representation, cross-orthogonality, and correlation recovery.

**Literature-linked results**

- *theorem, close match* — Proves matrix positive-definiteness of stationary cross-correlations, Herglotz measure representation on `[0, 2π)`, Fourier-mode completeness, the multivariate discrete-time Cramér–Rozanov spectral representation, and orthogonal increment covariance identities. (34 declarations; Cramér 1940; Wiener & Masani 1957; Rosenberg 1964)

**Sources**: [Brockwell & Davis 1991](https://doi.org/10.1007/978-1-4419-0320-4), *Time Series: Theory and Methods*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Cramér 1940](https://doi.org/10.2307/1968827), *On the Theory of Stationary Random Processes*; [Wiener & Masani 1957](https://doi.org/10.1007/bf02404472), *The prediction theory of multivariate stochastic processes: I. The regularity condition*; [Rosenberg 1964](https://doi.org/10.1215/s0012-7094-64-03128-x), *The square-integrability of matrix-valued functions with respect to a non-negative Hermitian measure*


### Orthogonally Scattered Random Measures and Polarized Complex Spectral Measures

`PaperLib.Probability.Process.SpectralRepresentation.OrthogonallyScattered` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Process/SpectralRepresentation/OrthogonallyScattered.lean) · 26 public theorems · 7 definitions · 901 lines

Flags: 2 formalization caveats

This module develops the Hilbert-space and vector-measure foundations for the spectral representation of second-order stationary processes in `L²(Ω, P; ℂ)`:

1. **Orthogonally scattered `L²(P)`-valued random measures (`OrthogonallyScatteredMeasure`)**: modeled canonically via Kolmogorov's isometric stochastic spectral integral `stochIntegral : Lp ℂ 2 μ →ₗᵢ[ℂ] Lp ℂ 2 P` over a finite control measure `μ` on a measurable space `Λ`.
2. **Countably additive random vector measure (`OrthogonallyScatteredMeasure.toVectorMeasure`)**: assigns to each measurable set `Δ ⊆ Λ` the random variable `Φ.stochIntegral (1_Δ)` in `Lp ℂ 2 P`, forming a genuine `MeasureTheory.VectorMeasure Λ (Lp ℂ 2 P)` whose values on disjoint measurable sets are orthogonal in `L²(P)` and satisfy `𝔼[|Φ(Δ)|²] = μ.real Δ`.
3. **Kolmogorov's isometric extension (`OrthogonallyScatteredMeasure.ofSpanDense`)**: constructs the unique `OrthogonallyScatteredMeasure` sending a dense-span family `e : ι → Lp ℂ 2 μ` to an `L²(P)` family `Z : ι → Lp ℂ 2 P` with matching Gram inner products `⟪Z i, Z j⟫_ℂ = ⟪e i, e j⟫_ℂ`, without any finiteness restriction on the index type `ι`.
4. **Polarized complex cross-spectral measures (`polarizedComplexMeasure`)**: combines four finite positive measures `ν₁, ν₂, ν₃, ν₄` on `Λ` via complex polarization `4⁻¹ * (ν₁ - ν₂ + i ν₃ - i ν₄)` into a `VectorMeasure Λ ℂ` of finite total variation, proves the pairing integral formula against `ContinuousLinearMap.mul ℝ ℂ`, and establishes sesquilinear cross-covariance identification for pairs of orthogonally scattered measures.

**Main declarations (in `PaperLib.ProbabilityTheory`)**

- `OrthogonallyScatteredMeasure`: orthogonally scattered `L²(P)`-valued random spectral measure with control measure `μ`.
- `OrthogonallyScatteredMeasure.id`: canonical self-representation on `(Λ, μ)`.
- `OrthogonallyScatteredMeasure.toVectorMeasure`: the induced countably additive `VectorMeasure Λ (Lp ℂ 2 P)`.
- `OrthogonallyScatteredMeasure.stochIntegral_indicatorConstLp`, `OrthogonallyScatteredMeasure.integral_mul_conj_stochIntegral`, `OrthogonallyScatteredMeasure.integral_mul_conj_toVectorMeasure`, `OrthogonallyScatteredMeasure.integral_mul_conj_toVectorMeasure_of_disjoint`, `OrthogonallyScatteredMeasure.integral_mul_conj_toVectorMeasure_self`: stochastic integral and `L²(P)` orthogonality calculus.
- `OrthogonallyScatteredMeasure.norm_linearCombination_sq_eq`, `OrthogonallyScatteredMeasure.ofSpanDense`, `OrthogonallyScatteredMeasure.ofSpanDense_stochIntegral_apply`, `OrthogonallyScatteredMeasure.eq_ofSpanDense_of_forall_stochIntegral_eq`, `OrthogonallyScatteredMeasure.ext_of_span_dense`: Kolmogorov isometric extension and uniqueness from a dense-span family.
- `polarizedComplexMeasure`, `variation_polarizedComplexMeasure_le`, `isFiniteMeasure_variation_polarizedComplexMeasure`, `integral_polarizedComplexMeasure_of_integrable`, `integral_polarizedComplexMeasure`: polarized complex vector measures, finite total variation, and vector-measure integration.
- `OrthogonallyScatteredMeasure.integral_mul_conj_toVectorMeasure_eq_polarized`: cross-spectral expectation identity from agreement on a dense-span family.

**Literature-linked results**

- *theorem, close match* — Establishes countable additivity, disjoint-set orthogonality, isometric linear-combination norm identities, dense-span uniqueness, and polarized cross-covariance integral representations for orthogonally scattered random measures. (26 declarations; Cramér 1940; Rosenberg 1964)

**Sources**: [Brockwell & Davis 1991](https://doi.org/10.1007/978-1-4419-0320-4), *Time Series: Theory and Methods*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Cramér 1940](https://doi.org/10.2307/1968827), *On the Theory of Stationary Random Processes*; [Rosenberg 1964](https://doi.org/10.1215/s0012-7094-64-03128-x), *The square-integrability of matrix-valued functions with respect to a non-negative Hermitian measure*


### Spectral Density Matrices, Discrete Lévy–Rozanov Inversion, and Sharpness Witnesses

`PaperLib.Probability.Process.SpectralRepresentation.SpectralDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Process/SpectralRepresentation/SpectralDensity.lean) · 30 public theorems · 4 definitions · 1,387 lines

Flags: 1 formalization caveat

This module completes the discrete-time spectral theory of multivariate wide-sense stationary sequences on top of `PaperLib.Probability.Process.SpectralRepresentation.CramerRozanov`:

1. **Discrete spectral density matrices under `ℓ¹(ℤ)` correlation summability (`discreteSpectralDensity`)**: proves continuity on `ℝ`, `2π`-periodicity, Fourier inversion `B_{uν}(τ) = ∫_{[0, 2π)} e^{iωτ} f_{uν}(ω) dω`, Borel subset recovery `F_{uν}(A) = ∫_A f_{uν}(λ) dλ` for all measurable `A ⊆ [0, 2π)`, Hermitian symmetry `(f(ω)).IsHermitian`, and positive semidefiniteness `(f(ω)).PosSemidef`.
2. **Discrete Lévy–Rozanov interval inversion formula (`tendsto_levyRozanov_interval_general`, `tendsto_levyRozanov_interval`)**: establishes uniform boundedness (`≤ 1 + 2π`) and pointwise convergence (`→ (π - θ)/2` on `(0, 2π)`) of the Dirichlet sine partial sums `∑_{k=1}^N sin(kθ)/k`, and proves recovery of `spectralDistMatrix hη u ν (Set.Ioo λ₁ λ₂)` from truncated correlation series at continuity endpoints `0 < λ₁ < λ₂ < 2π`.
3. **Nontrivial base-case and sharpness witnesses (under standard Lean axioms) (`whiteNoiseStationarySeq`, `diracModeStationarySeq`)**:
- odd-Fourier white noise on `(AddCircle (2π), haarAddCircle)` with flat spectral density `(2π)⁻¹` and uniform spectral measure on `[0, 2π)`;
- centered unit-variance time-constant sequences with atomic Dirac spectrum at `{0}`, refuting both `ℓ¹(ℤ)` correlation summability and existence of any Lebesgue-integrable spectral density on `[0, 2π)`.

**Main declarations**

- `PaperLib.ProbabilityTheory.discreteSpectralDensity`, `PaperLib.ProbabilityTheory.continuous_discreteSpectralDensity_apply`, `PaperLib.ProbabilityTheory.norm_discreteSpectralDensity_apply_le`, `PaperLib.ProbabilityTheory.norm_discreteSpectralDensity_stationaryCorrMatrix_le`, `PaperLib.ProbabilityTheory.stationaryCorrMatrix_eq_setIntegral_discreteSpectralDensity`, `PaperLib.ProbabilityTheory.spectralDistMatrix_apply_eq_setIntegral_discreteSpectralDensity`, `PaperLib.ProbabilityTheory.isHermitian_discreteSpectralDensity_of_isPosDefKernel`, `PaperLib.ProbabilityTheory.isHermitian_discreteSpectralDensity`, `PaperLib.ProbabilityTheory.posSemidef_discreteSpectralDensity`: discrete spectral density matrix, uniform `ℓ¹(ℤ)` norm bound, Fourier/Borel recovery, and Hermitian positive semidefiniteness.
- `PaperLib.ProbabilityTheory.abs_sum_Icc_sin_div_le`, `PaperLib.ProbabilityTheory.tendsto_sum_Icc_sin_div`, `PaperLib.ProbabilityTheory.tendsto_levyRozanov_interval_general`, `PaperLib.ProbabilityTheory.tendsto_levyRozanov_interval`: Dirichlet sine partial-sum estimates and discrete Lévy–Rozanov interval inversion.
- `PaperLib.ProbabilityTheory.whiteNoiseStationarySeq`, `PaperLib.ProbabilityTheory.isMultiWideSenseStationarySeq_whiteNoiseStationarySeq`, `PaperLib.ProbabilityTheory.discreteSpectralDensity_whiteNoiseStationarySeq`, `PaperLib.ProbabilityTheory.spectralDistMatrix_whiteNoiseStationarySeq`: concrete orthonormal white-noise witness with flat spectral density `(2π)⁻¹`.
- `PaperLib.ProbabilityTheory.isMultiWideSenseStationarySeq_timeConstant`, `PaperLib.ProbabilityTheory.not_summable_stationaryCorrMatrix_timeConstant`, `PaperLib.ProbabilityTheory.spectralDistMatrix_timeConstant_singleton_zero`, `PaperLib.ProbabilityTheory.not_exists_integrableOn_spectralDistMatrix_timeConstant`, `PaperLib.ProbabilityTheory.diracModeStationarySeq`: atomic Dirac time-constant witness demonstrating sharpness of `ℓ¹(ℤ)` summability.

**Literature-linked results**

- *theorem, close match* — Proves continuity, `2π`-periodicity, Hermitian positive-semidefiniteness, and Borel subset recovery for discrete spectral density matrices, discrete Lévy–Rozanov interval inversion at atoms, and white-noise versus pure-atom sharpness witnesses. (30 declarations; Wiener & Masani 1957; Wiener & Masani 1958; Cramér 1940)

**Sources**: [Brockwell & Davis 1991](https://doi.org/10.1007/978-1-4419-0320-4), *Time Series: Theory and Methods*; [Stein & Weiss 1972](https://doi.org/10.1515/9781400883899), *Introduction to Fourier Analysis on Euclidean Spaces*; [Wiener & Masani 1957](https://doi.org/10.1007/bf02404472), *The prediction theory of multivariate stochastic processes: I. The regularity condition*; [Wiener & Masani 1958](https://doi.org/10.1007/bf02392423), *The prediction theory of multivariate stochastic processes, II: The linear predictor*; [Cramér 1940](https://doi.org/10.2307/1968827), *On the Theory of Stationary Random Processes*


### Vector-Valued Sub-$\psi$ Processes, Canonical CGF Generators, and Quadratic Betting

`PaperLib.Probability.Process.SubPsiProcess` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Process/SubPsiProcess.lean) · 73 public theorems · 15 definitions · 1,312 lines

Flags: 3 formalization caveats

This module develops the paper-independent theory of vector-valued sub-$\psi$ processes over a real inner product space $E$, canonical cumulant-generating-function (CGF) bounds, predictable exponential supermartingale processes, admissible parameter domains, and quadratic betting functions under standard Lean axioms:

1. **Canonical CGF generators ($\psi_N$, $\psi_{E,c}$, $\psi_{G,c}$)** and maximal scale $\lambda_{\max}(c)$: `psiNormal`, `psiExp`, `psiGamma`, and `psiMaxScale`, together with nonnegativity, monotonicity, and the sub-exponential / sub-gamma comparison and symmetry bounds.
2. **Sub-$\psi$ generator axioms**: `IsSubPsiGenerator`, its monotonicity, slope limit at zero, and right-continuity at zero, plus verification for `psiNormal`, `psiGamma c`, and `psiExp c`.
3. **Quadratic operator scaling and exponential processes**: `gammaPsi`, `subPsiExpProcess`, `subPsiDomain`, and `IsSubPsiProcess`, together with a concrete Rademacher coin-flip witness on `Bool` for `psiNormal` and identity variance increment.
4. **Quadratic betting functions**: `chiBetting` and `quadBettingJ`, proving positivity of the quadratic denominator `1 + u + u ^ 2 / 3`, the universal quadratic upper bound `u ^ 2 / 6`, and the two-sided envelope inequality `chiBetting u ≤ quadBettingJ b` for `|u| ≤ b`.

**Main declarations**

- `ProbabilityTheory.psiNormal`, `ProbabilityTheory.psiExp`, `ProbabilityTheory.psiGamma`, `ProbabilityTheory.psiMaxScale`: canonical sub-Gaussian, sub-exponential, and sub-gamma CGF generators and maximal scale function.
- `ProbabilityTheory.IsSubPsiGenerator`, `ProbabilityTheory.isSubPsiGenerator_psiNormal`, `ProbabilityTheory.isSubPsiGenerator_psiGamma`, `ProbabilityTheory.isSubPsiGenerator_psiExp`: sub-$\psi$ generator predicate, structural properties, and canonical instantiations.
- `ProbabilityTheory.gammaPsi`, `ProbabilityTheory.subPsiExpProcess`, `ProbabilityTheory.subPsiDomain`, `ProbabilityTheory.IsSubPsiProcess`, `ProbabilityTheory.exists_nontrivial_isSubPsiProcess`: Hilbert-space operator quadratic form, predictable exponential process, admissible domain, sub-$\psi$ process predicate, and concrete witness.
- `ProbabilityTheory.chiBetting`, `ProbabilityTheory.quadBettingJ`: quadratic betting and two-sided envelope functions with their `u ^ 2 / 6` bounds.

**Literature-linked results**

- *theorem, exact match* — Establishes convexity, monotonicity, quadratic operator scaling, and supermartingale time-uniform Chernoff bounds for sub-psi processes. (73 declarations; Howard, Ramdas, McAuliffe & Sekhon 2020; Howard, Ramdas, McAuliffe & Sekhon 2021)

**Sources**: [de la Peña, Lai & Shao 2009](https://doi.org/10.1007/978-3-540-85636-8), *Self-Normalized Processes*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Howard, Ramdas, McAuliffe & Sekhon 2020](https://doi.org/10.1214/18-ps321), *Time-uniform Chernoff bounds via nonnegative supermartingales*; [Howard, Ramdas, McAuliffe & Sekhon 2021](https://doi.org/10.1214/20-aos1991), *Time-uniform, nonparametric, nonasymptotic confidence sequences*


### Trifractional Brownian Motion: Covariance Kernel, Laplace Representation, and Existence

`PaperLib.Probability.Process.TrifractionalBrownian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Process/TrifractionalBrownian.lean) · 32 public theorems · 5 definitions · 808 lines

This module develops trifractional Brownian motion (trifBm) for `(H, K) ∈ (0, ∞) × (0, 1)`:

1. **Covariance kernel (`ProbabilityTheory.trifbmCov`)**: symmetry, diagonal variances, boundary/`K = 1` vanishing, `(H * K)`-self-similarity, nonnegativity, increment variance.
2. **Laplace representation and positive semidefiniteness**: `trifbmLaplaceWeight`, `trifbmLaplaceFactor`, the product Laplace integral identity `integral_trifbmLaplaceFactor_mul`, `IsCovarianceKernel (trifbmCov H K)` (`0 < K ≤ 1`), and `not_isCovarianceKernel_trifbmCov_two`.
3. **Process predicate (`ProbabilityTheory.IsTrifractionalBrownianMotion`)**: centered Gaussian process with covariance `trifbmCov H K`, a.s. continuous paths, marginal/increment laws, modification stability, and `not_isTrifractionalBrownianMotion_zero`.
4. **Gaussian Kolmogorov criterion (`ProbabilityTheory.isAEKolmogorovProcess_of_gaussian_var_le`)**: general `(p, p * q / 2)` a.e. Kolmogorov bound for centered Gaussian processes on a `[PseudoMetricSpace T]` from `Var[X t - X s; P] ≤ C * dist s t ^ q`.
5. **Kolmogorov–Chentsov realization (`0 < H ≤ 1`, `0 < K < 1`)**: global increment variance bound and everywhere-continuous locally `γ`-Hölder (`0 < γ < H * K`) realization on `ℝ≥0 → ℝ`.

**Main declarations**

- `ProbabilityTheory.trifbmCov`, `trifbmCov_def`, `trifbmCov_apply`, `trifbmCov_symm`, `trifbmCov_self`, `trifbmCov_zero_left`, `trifbmCov_zero_right`, `trifbmCov_one_right_apply`, `trifbmCov_one_right`, `trifbmCov_smul`, `trifbmCov_nonneg`, `trifbmCov_increment_var_eq`.
- `ProbabilityTheory.trifbmLaplaceWeight`, `trifbmLaplaceWeight_def`, `trifbmLaplaceWeight_pos`, `ProbabilityTheory.trifbmLaplaceFactor`, `trifbmLaplaceFactor_def`, `trifbmLaplaceFactor_apply`, `integrableOn_trifbmLaplaceFactor_mul`, `integral_trifbmLaplaceFactor_mul`, `isCovarianceKernel_trifbmCov`, `not_isCovarianceKernel_trifbmCov_two`.
- `ProbabilityTheory.IsTrifractionalBrownianMotion`, `.isProbabilityMeasure`, `.aemeasurable`, `.integrable_eval`, `.memLp_two_eval`, `.variance_eval`, `.hasLaw_eval`, `.eval_zero_ae_eq_zero`, `.hasLaw_sub`, `.integral_sub_sq`, `.congr`, `ProbabilityTheory.not_isTrifractionalBrownianMotion_zero`.
- `ProbabilityTheory.isAEKolmogorovProcess_of_gaussian_var_le`, `ProbabilityTheory.exists_continuous_isTrifractionalBrownianMotion`.

**Literature-linked results**

- *theorem, exact match* — Proves symmetry, scaling, Laplace-integral Schoenberg positivity, and Kolmogorov existence for trifractional Brownian motion. (32 declarations; Ma 2013; Russo & Tudor 2006; Houdré & Villa 2003)

**Sources**: [Biagini, Hu, Øksendal & Zhang 2008](https://doi.org/10.1007/978-1-84628-797-8), *Stochastic Calculus for Fractional Brownian Motion and Applications*; [Samorodnitsky & Taqqu 2017](https://doi.org/10.1201/9780203738818), *Stable Non-Gaussian Random Processes*; [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Ma 2013](https://doi.org/10.1137/s0040585x97986230), *The Schoenberg-Lévy Kernel and Relationships among Fractional Brownian Motion, Bifractional Brownian Motion, and Others*; [Russo & Tudor 2006](https://doi.org/10.1016/j.spa.2005.11.013), *On bifractional Brownian motion*; [Houdré & Villa 2003](https://doi.org/10.1090/conm/336/06034), *An example of infinite dimensional quasi-helix*


### Trifractional Brownian Motion: Pathwise $C^2$ Regularity on `(0, ∞)`

`PaperLib.Probability.Process.TrifractionalSmoothness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Process/TrifractionalSmoothness.lean) · 1 public theorems · 12 definitions · 915 lines

This module establishes `P`-almost sure `C²` sample-path differentiability on `(0, ∞)` for any trifractional Brownian motion with parameters `0 < H` and `0 < K < 1` by coupling the process with its first two formal time derivatives in a three-component Gaussian jet generated by the Laplace kernel representation (`ProbabilityTheory.trifbmLaplaceFactor`) and transferring the rational `C²` event via `ProbabilityTheory.ae_contDiffOn_Ioi_two_of_map_eq`.

**Main declarations**

- `ProbabilityTheory.IsTrifractionalBrownianMotion.ae_contDiffOn_Ioi`: `P`-almost surely `C²` sample paths `t ↦ Z (Real.toNNReal t) ω` on `Set.Ioi 0` for any trifractional Brownian motion `Z` with `0 < H` and `0 < K < 1`.

**Literature-linked results**

- *theorem, exact match* — Proves almost-sure C^2 differentiability on (0, infinity) for trifractional Brownian paths via derivative covariance regularity. (1 declaration; Ma 2013; Lei & Nualart 2009; Russo & Tudor 2006)

**Sources**: [Biagini, Hu, Øksendal & Zhang 2008](https://doi.org/10.1007/978-1-84628-797-8), *Stochastic Calculus for Fractional Brownian Motion and Applications*; [Talagrand 2014](https://doi.org/10.1007/978-3-642-54075-2), *Upper and Lower Bounds for Stochastic Processes*; [Dudley 1999](https://doi.org/10.1017/cbo9780511665622), *Uniform Central Limit Theorems*; [Ma 2013](https://doi.org/10.1137/s0040585x97986230), *The Schoenberg-Lévy Kernel and Relationships among Fractional Brownian Motion, Bifractional Brownian Motion, and Others*; [Lei & Nualart 2009](https://doi.org/10.1016/j.spl.2008.10.009), *A decomposition of the bifractional Brownian motion and some applications*; [Russo & Tudor 2006](https://doi.org/10.1016/j.spa.2005.11.013), *On bifractional Brownian motion*


