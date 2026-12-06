# Central Limit Theorem — StudentizedEdgeworth – WishartLogDet

Area `PaperLib.Probability.CentralLimitTheorem` of DeepMind's PaperLib: 183 modules, 2,932 public theorems, 529 definitions. This file is part 3 of 3 (15 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `StudentizedEdgeworth` | 3 | Uniform Two-Term Edgeworth Expansion for Studentized Sample Means |
| `SupremumSlutsky` | 11 | Compact-Set Uniform Convergence in Probability and Supremum Slutsky Transfer |
| `TailSumCLT` | 5 | $\mathcal{F}_\infty$-Stable and $\mathcal{F}_\infty$-Mixing Tail-Sum Martingale CLTs |
| `TailSumMartingale` | 16 | Tail-Sum Martingale Difference Sequences, Lindeberg Bridges, and Stopped Truncations |
| `TriangularArrayCLT` | 6 | Triangular Array Central Limit Theorem for Infinitely Divisible Laws on $\mathbb{R}^d$ |
| `TruncatedCharacteristics` | 30 | Classical Indicator-Truncation Characteristics and Truncated Moments |
| `TruncatedExpansion` | 11 | Truncated Characteristic-Function Expansions on $\mathbb{R}^d$ |
| `UniformIntegrability` | 19 | Varying-Space Uniform Integrability and Williams' Conditional Expectation Theorem |
| `VagueConvergence` | 8 | Vague Convergence Away from Zero on $\mathbb{R}^d$ |
| `WassersteinCLT/MehlerStein` | 6 | Mehler--Ornstein--Uhlenbeck Stein Kernel on Gaussian Space |
| `WassersteinCLT/MehlerSteinVariance` | 2 | Second-Moment Frobenius Bounds for the Mehler--Ornstein--Uhlenbeck Stein Kernel |
| `WassersteinCLT/SteinAveraging` | 4 | Non-Isotropic Whitening and Independent Sample Averaging for Stein Kernels |
| `WassersteinCLT/SteinTransport` | 4 | Stein Kernels and Isotropic Dynamical Transport--Stein Inequality |
| `WeakLawArray` | 22 | Triangular-Array Weak Laws of Large Numbers |
| `WishartLogDet` | 11 | Jonsson's Central Limit Theorem for the Log-Determinant of Wishart Matrices |

### Uniform Two-Term Edgeworth Expansion for Studentized Sample Means

`PaperLib.Probability.CentralLimitTheorem.StudentizedEdgeworth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CentralLimitTheorem/StudentizedEdgeworth.lean) · 3 public theorems · 0 definitions · 1,477 lines

Asymptotic two-term `O(n ^ (-3/2))` Edgeworth expansion for the Studentized sample mean `√n (X̄ - μ) / σ̂` (equivalently `-√n Ȳ ≤ z σ̂_Y` and `-√n Ȳ < z σ̂_Y`) uniformly over compact evaluation intervals `z ∈ [-R, R]` and all probability spaces `(Ω, P)` carrying i.i.d. observations with finite eighth moment and the squared-pair bivariate Cramér condition `HasSqPairCramerCondition ν id`.

**Main declarations**

- `ProbabilityTheory.exists_abs_measureReal_studentized_sub_edgeworthCdf_le`: uniform `O(n ^ (-3/2))` Edgeworth approximation for both `≤` and `<` tail events of standardized Studentized sample means across all probability spaces `(Ω, P)` and `z ∈ [-R, R]`.
- `ProbabilityTheory.exists_abs_measureReal_studentized_sub_edgeworthCdf_le_of_sqPairCramer`: general unstandardized two-term Edgeworth expansion for `P.real {ω | μ ≤ X̄ + z σ̂ / √n}` and `P.real {ω | μ < X̄ + z σ̂ / √n}` on `z ∈ [-R, R]` under `MemLp id 8 ν` and `HasSqPairCramerCondition ν id`.
- `ProbabilityTheory.exists_nontrivial_studentizedEdgeworth`: concrete standard-Gaussian witness on `Measure.pi`.

**Literature-linked results**

- *theorem, close match* — Establishes bivariate Cramér characteristic-function decay, Hermite Fourier identities, oscillatory shift bounds, and uniform one-term and Studentized two-term Edgeworth expansions in `PaperLib.Probability.CentralLimitTheorem.StudentizedEdgeworth`. (3 declarations; Esseen 1945; Hall 1987; Bhattacharya & Ghosh 1978; Vaaler 1985)

**Sources**: [Hall 1992](https://doi.org/10.1007/978-1-4612-4384-7), *The Bootstrap and Edgeworth Expansion*; [Bhattacharya & Ranga Rao 2010](https://doi.org/10.1137/1.9780898719895), *Normal Approximation and Asymptotic Expansions*; [Petrov 1975](https://doi.org/10.1007/978-3-642-65809-9), *Sums of Independent Random Variables*; [Esseen 1945](https://doi.org/10.1007/bf02392223), *Fourier analysis of distribution functions. A mathematical study of the Laplace-Gaussian law*; [Hall 1987](https://doi.org/10.1214/aop/1176992073), *Edgeworth Expansion for Student's t Statistic Under Minimal Moment Conditions*; [Bhattacharya & Ghosh 1978](https://doi.org/10.1214/aos/1176344134), *On the Validity of the Formal Edgeworth Expansion*; [Vaaler 1985](https://doi.org/10.1090/s0273-0979-1985-15349-2), *Some extremal functions in Fourier analysis*; [Prawitz 1972](https://doi.org/10.1080/03461238.1972.10404645), *Limits for a distribution, if the characteristic function is given in a finite domain*


### Compact-Set Uniform Convergence in Probability and Supremum Slutsky Transfer

`PaperLib.Probability.CentralLimitTheorem.SupremumSlutsky` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CentralLimitTheorem/SupremumSlutsky.lean) · 11 public theorems · 0 definitions · 653 lines

This module develops compact-domain uniform convergence in outer measure / probability and varying-space Slutsky convergence in distribution for compact suprema:

1. **Compact-Set Uniform Convergence in Probability**: finite `δ`-net subcovers (`IsCompact.finite_cover_balls`) combined with uniform continuity on compact sets (`IsCompact.uniformContinuousOn_of_continuous`) yield pointwise boundedness above (`MeasureTheory.bddAbove_image_abs_sub_of_lipschitzOn`) and uniform convergence in outer measure / probability `P i {ω | ε < sSup ((fun x ↦ |F i x ω - g x|) '' s)} → 0` (handling `s = ∅`) from pointwise convergence in probability and stochastic Lipschitz control.
2. **Parametric Compact-Supremum Continuity and Supremum Slutsky Transfer**: joint continuity of `f : E_V → E → ℝ` and continuity of `g` on nonempty compact `s` ensure continuity of `v ↦ sSup ((fun x ↦ f v x + g x) '' s)` (`MeasureTheory.continuous_sSup_add_of_isCompact`), allowing `TendstoInDistribution` of `V i → V₀` to transfer to `sSup ((fun x ↦ f (V i ω) x + M_op i x ω) '' s) → sSup ((fun x ↦ f (V₀ ω') x + g x) '' s)` in distribution under uniform convergence of `M_op` to `g` on `s`.
3. **Unmarked Standard-Axiom Witness**: a non-vacuous Gaussian witness on `s = Set.Icc (0 : ℝ) 1` exercising both compact-set uniform convergence in probability and varying-space supremum Slutsky transfer.

**Main declarations**

- `MeasureTheory.bddAbove_image_abs_sub_of_lipschitzOn`, `MeasureTheory.bddAbove_image_abs_sub_of_bdd`: `BddAbove` criteria on compact sets via finite `δ`-nets and uniform continuity.
- `MeasureTheory.tendsto_measure_exists_abs_sub_gt_of_eventually_lipschitzOn`, `MeasureTheory.tendsto_measure_sSup_abs_sub_gt_of_eventually_lipschitzOn`, `MeasureTheory.tendsto_measure_sSup_abs_sub_gt_of_lipschitzOn`, `MeasureTheory.tendsto_measureReal_sSup_abs_sub_gt_of_lipschitzOn`: compact-set uniform convergence in outer measure and probability.
- `MeasureTheory.continuous_sSup_add_of_isCompact`, `MeasureTheory.TendstoInDistribution.sSup_add_of_tendsto_measure_exists`, `MeasureTheory.TendstoInDistribution.sSup_add_of_tendsto_measure_sSup`, `MeasureTheory.TendstoInDistribution.sSup_add_of_lipschitzOn`: parametric compact-supremum continuity and varying-space supremum Slutsky transfer.
- `ProbabilityTheory.exists_compact_uniform_prob_and_slutsky_witness`: Gaussian compact-interval uniform convergence and supremum Slutsky witness.

**Literature-linked results**

- *theorem, close match* — Proves Billingsley converging-together theorems, filter-indexed Lévy continuity, Hilbert-Gaussian Karhunen-Loève quadratic-form laws, Cramér-Wold and normed-space delta method transfers, moment convergence, and compact-set supremum Slutsky theorems in `PaperLib.Probability.CentralLimitTheorem.SupremumSlutsky`. (11 declarations; Cramér & Wold 1936; Pólya 1920; Lindeberg 1922; Esseen 1945)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Cramér & Wold 1936](https://doi.org/10.1112/jlms/s1-11.4.290), *Some Theorems on Distribution Functions*; [Pólya 1920](https://doi.org/10.1007/bf01206525), *Über den zentralen Grenzwertsatz der Wahrscheinlichkeitsrechnung und das Momentenproblem*; [Lindeberg 1922](https://doi.org/10.1007/bf01494395), *Eine neue Herleitung des Exponentialgesetzes in der Wahrscheinlichkeitsrechnung*; [Esseen 1945](https://doi.org/10.1007/bf02392223), *Fourier analysis of distribution functions. A mathematical study of the Laplace-Gaussian law*; [Anscombe 1952](https://doi.org/10.1017/s0305004100076386), *Large-sample theory of sequential estimation*


### $\mathcal{F}_\infty$-Stable and $\mathcal{F}_\infty$-Mixing Tail-Sum Martingale CLTs

`PaperLib.Probability.CentralLimitTheorem.TailSumCLT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CentralLimitTheorem/TailSumCLT.lean) · 5 public theorems · 0 definitions · 1,234 lines

Unlike row-wise triangular arrays converging to a deterministic variance, tail sums `T_tail N = ∑' j, X (N + j)` of an `L²`-bounded martingale typically converge to a **random** asymptotic variance `v : Ω → ℝ` measurable with respect to `⨆ n, ℱ n`. Establishing asymptotic normality after random self-normalization therefore requires $\mathcal{F}_\infty$-stable convergence (Häusler–Luschgy 2015, Exercise 6.7; Heyde 1977) followed by random-scale Slutsky division.

**Main declarations**

- `ProbabilityTheory.IsTailSumMartingaleDiffSeq.tendstoStablyKernel_of_condLindeberg`, `ProbabilityTheory.IsTailSumMartingaleDiffSeq.tendstoStablyKernel_limitProcess_of_condLindeberg`: $\mathcal{F}_\infty$-stable tail-sum martingale CLT under `IsCondLindebergTail`.
- `ProbabilityTheory.IsTailSumMartingaleDiffSeq.tendstoStablyKernel_and_mixing_of_uncondLindeberg`, `ProbabilityTheory.IsTailSumMartingaleDiffSeq.tendstoMixing_limitProcess_of_uncondLindeberg`: $\mathcal{F}_\infty$-stable and self-normalized $\mathcal{F}_\infty$-mixing tail-sum martingale CLTs under `IsUncondLindebergTail`.
- `ProbabilityTheory.exists_tailSumMartingaleDiffSeq_rademacher_witness`: `[Nontrivial]` Rademacher harmonic-step tail-sum martingale witness on `(ℕ → ℝ)`.

**Literature-linked results**

- *theorem, close match* — Establishes characteristic-function criteria for almost sure conditional convergence, Crimaldi's adapted tail-series lemma, Heyde-Crimaldi conditional and stable tail-sum martingale CLTs, and sharpness counterexamples in `PaperLib.Probability.CentralLimitTheorem.TailSumCLT`. (5 declarations; Heyde 1977; Crimaldi 2009; Crimaldi & Pratelli 2004; Aldous & Eagleson 1978)

**Sources**: [Häusler & Luschgy 2015](https://doi.org/10.1007/978-3-319-18329-9), *Stable Convergence and Stable Limit Theorems*; [Hall & Heyde 1980](https://doi.org/10.1016/c2013-0-10818-5), *Martingale Limit Theory and its Application*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Heyde 1977](https://doi.org/10.2307/3213349), *On central limit and iterated logarithm supplements to the martingale convergence theorem*; [Crimaldi 2009](https://openalex.org/W2151399335), *An Almost Sure Conditional Convergence Result and an Application to a Generalized Pólya Urn*; [Crimaldi & Pratelli 2004](https://doi.org/10.1016/j.spa.2004.10.004), *Convergence results for multivariate martingales*; [Aldous & Eagleson 1978](https://doi.org/10.1214/aop/1176995577), *On Mixing and Stability of Limit Theorems*; [McLeish 1974](https://doi.org/10.1214/aop/1176996608), *Dependent Central Limit Theorems and Invariance Principles*


### Tail-Sum Martingale Difference Sequences, Lindeberg Bridges, and Stopped Truncations

`PaperLib.Probability.CentralLimitTheorem.TailSumMartingale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CentralLimitTheorem/TailSumMartingale.lean) · 16 public theorems · 6 definitions · 1,146 lines

For an `L²`-bounded martingale `S` with respect to a discrete-time filtration `ℱ : Filtration ℕ m₀` on a probability space `(Ω, P)`, its increments `X j = S (j + 1) - S j` form a square-integrable martingale difference sequence (`ProbabilityTheory.IsTailSumMartingaleDiffSeq`) whose tail sums `∑' j, X (N + j)` recover the remaining uncertainty `S_∞ - S N`. This module develops:

1. **Definitions and infinite-array bridges**: `ProbabilityTheory.IsTailSumMartingaleDiffSeq`, `ProbabilityTheory.tailShiftFiltration`, `ProbabilityTheory.tailPredictableQuadVar`, `ProbabilityTheory.tailUncondVar`, `ProbabilityTheory.IsCondLindebergTail`, and `ProbabilityTheory.IsUncondLindebergTail`.
2. **Unconditional-to-conditional tail Lindeberg bridge and `L²`/a.s. tail identity**: `ProbabilityTheory.IsUncondLindebergTail.isCondLindebergTail` (`app:lem:uncondit_lind`) and `ProbabilityTheory.IsTailSumMartingaleDiffSeq.tendsto_tail_limitProcess`.
3. **Predictable-stopped bounded martingale array approximation**: `ProbabilityTheory.IsTailSumMartingaleDiffSeq.exists_bounded_stopped_mda_approx`, reducing a tail-sum martingale difference sequence under `IsCondLindebergTail` on `{ω | v ω ≤ K}` to a row-finite uniformly bounded martingale difference array with predictable variance bounded by `K + 2`.

**Main declarations**

- `ProbabilityTheory.IsTailSumMartingaleDiffSeq`, `ProbabilityTheory.tailShiftFiltration`, `ProbabilityTheory.tailPredictableQuadVar`, `ProbabilityTheory.tailUncondVar`, `ProbabilityTheory.IsCondLindebergTail`, `ProbabilityTheory.IsUncondLindebergTail`: square-integrable tail-sum martingale difference sequences, predictable/unconditional tail variances, and conditional/unconditional tail Lindeberg conditions.
- `ProbabilityTheory.IsUncondLindebergTail.isCondLindebergTail`: Markov–Tonelli bridge from `IsUncondLindebergTail` to `IsCondLindebergTail`.
- `ProbabilityTheory.IsTailSumMartingaleDiffSeq.tendsto_tail_limitProcess`: `P`-a.e. and `L²(P)` convergence of finite tail sums to `ℱ.limitProcess S P - S N` with second moment `tailUncondVar X P N`.
- `ProbabilityTheory.IsTailSumMartingaleDiffSeq.exists_bounded_stopped_mda_approx`: bounded predictable-stopped martingale array approximation on `{ω | v ω ≤ K}`.

**Literature-linked results**

- *theorem, close match* — Establishes characteristic-function criteria for almost sure conditional convergence, Crimaldi's adapted tail-series lemma, Heyde-Crimaldi conditional and stable tail-sum martingale CLTs, and sharpness counterexamples in `PaperLib.Probability.CentralLimitTheorem.TailSumMartingale`. (16 declarations; Heyde 1977; Crimaldi 2009; Crimaldi & Pratelli 2004; Aldous & Eagleson 1978)

**Sources**: [Häusler & Luschgy 2015](https://doi.org/10.1007/978-3-319-18329-9), *Stable Convergence and Stable Limit Theorems*; [Hall & Heyde 1980](https://doi.org/10.1016/c2013-0-10818-5), *Martingale Limit Theory and its Application*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Heyde 1977](https://doi.org/10.2307/3213349), *On central limit and iterated logarithm supplements to the martingale convergence theorem*; [Crimaldi 2009](https://openalex.org/W2151399335), *An Almost Sure Conditional Convergence Result and an Application to a Generalized Pólya Urn*; [Crimaldi & Pratelli 2004](https://doi.org/10.1016/j.spa.2004.10.004), *Convergence results for multivariate martingales*; [Aldous & Eagleson 1978](https://doi.org/10.1214/aop/1176995577), *On Mixing and Stability of Limit Theorems*; [McLeish 1974](https://doi.org/10.1214/aop/1176996608), *Dependent Central Limit Theorems and Invariance Principles*


### Triangular Array Central Limit Theorem for Infinitely Divisible Laws on $\mathbb{R}^d$

`PaperLib.Probability.CentralLimitTheorem.TriangularArrayCLT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CentralLimitTheorem/TriangularArrayCLT.lean) · 6 public theorems · 5 definitions · 1,021 lines

Develops Kallenberg's bidirectional infinitely divisible triangular array central limit theorem on $\mathbb{R}^d$ (`EuclideanSpace ℝ (Fin d)`) (Kallenberg 2002, *Foundations of Modern Probability*, Theorem 13.12, Theorem 13.14, and Corollary 13.16), building on `ProbabilityTheory.TendstoVagueAwayFromZero` (`VagueConvergence`) and truncated characteristic function expansions (`TruncatedExpansion`):

1. **Bidirectional triangular array CLT** (`ProbabilityTheory.tendsto_convolutionPower_infDivMeasure_iff`, `ProbabilityTheory.tendsto_iid_array_infDivMeasure_iff`, `ProbabilityTheory.tendstoInDistribution_sum_iid_array_iff`, `ProbabilityTheory.tendstoInDistribution_sum_iid_array_self_iff`): equivalence between row-sum convergence in distribution to `infDivMeasure c` (with `m n → ∞`) and convergence of row jump measures, truncated covariances, and truncated drifts at any continuity radius $h > 0$.
2. **Non-vacuity and sharpness witnesses**: convergence of a $(1/(n+1))$-Bernoulli array to the unit Poisson law on $\mathbb{R}^1$ and two-way failure of the equivalence when $m_n = 1$ is constant.

**Main declarations**

- `ProbabilityTheory.tendsto_convolutionPower_infDivMeasure_iff`, `ProbabilityTheory.tendsto_iid_array_infDivMeasure_iff`, `ProbabilityTheory.tendstoInDistribution_sum_iid_array_iff`, `ProbabilityTheory.tendstoInDistribution_sum_iid_array_self_iff`.
- `ProbabilityTheory.tendsto_bernoulliPoissonArray_infDivMeasure`, `ProbabilityTheory.not_tendsto_iid_array_infDivMeasure_of_const_rowLength`.

**Literature-linked results**

- *theorem, close match* — Establishes portmanteau vague convergence away from zero, truncated characteristic-function expansions, bidirectional infinitely divisible triangular-array CLTs, and univariate, logarithmic, and multivariate alpha-stable domain-of-attraction theorems in `PaperLib.Probability.CentralLimitTheorem.TriangularArrayCLT`. (6 declarations; Logan, Mallows, Rice & Shepp 1973; Basrak & Planinić 2019; Lindeberg 1922; Feller 1936)

**Sources**: [Sato 2013](https://openalex.org/W1562739506), *Lévy processes and infinitely divisible distributions*; [Samorodnitsky & Taqqu 2017](https://doi.org/10.1201/9780203738818), *Stable Non-Gaussian Random Processes*; [Meerschaert & Scheffler 2001](https://openalex.org/W607600043), *Limit Distributions for Sums of Independent Random Vectors: Heavy Tails in Theory and Practice*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Logan, Mallows, Rice & Shepp 1973](https://doi.org/10.1214/aop/1176996846), *Limit Distributions of Self-normalized Sums*; [Basrak & Planinić 2019](https://doi.org/10.1016/j.spl.2019.06.004), *A note on vague convergence of measures*; [Lindeberg 1922](https://doi.org/10.1007/bf01494395), *Eine neue Herleitung des Exponentialgesetzes in der Wahrscheinlichkeitsrechnung*; [Feller 1936](https://doi.org/10.1007/bf01218878), *Über den zentralen Grenzwertsatz der Wahrscheinlichkeitsrechnung*; [Cramér & Wold 1936](https://doi.org/10.1112/jlms/s1-11.4.290), *Some Theorems on Distribution Functions*


### Classical Indicator-Truncation Characteristics and Truncated Moments

`PaperLib.Probability.CentralLimitTheorem.TruncatedCharacteristics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CentralLimitTheorem/TruncatedCharacteristics.lean) · 30 public theorems · 8 definitions · 683 lines

Develops the classical indicator-truncation characteristics $(a, b, \nu)$ on $\mathbb{R}^d$ (`EuclideanSpace ℝ (Fin d)`), their exact bijection with the smooth-truncation `ProbabilityTheory.LevyTriplet`, and the radius-$h$ truncated characteristics $(a^{(h)}, b^{(h)})$:

1. **Indicator-truncation characteristics** (`ProbabilityTheory.InfDivCharacteristics`, `ProbabilityTheory.infDivExponent`, `ProbabilityTheory.infDivMeasure`): exact bijection with `ProbabilityTheory.LevyTriplet`, equality of characteristic exponents and infinitely divisible laws, and uniqueness of representation for `ProbabilityTheory.IsInfinitelyDivisible`.
2. **Truncated characteristics** (`ProbabilityTheory.modifiedCov`, `ProbabilityTheory.modifiedDrift`): radius-$h$ truncated covariance $a^{(h)}$ and adjusted drift $b^{(h)}$ with positive semidefiniteness, one-sided shift formulas across $h = 1$, and exact characteristic-exponent splitting at any truncation radius $h > 0$.

**Main declarations**

- `ProbabilityTheory.InfDivCharacteristics`, `ProbabilityTheory.infDivExponent`, `ProbabilityTheory.InfDivCharacteristics.toLevyTriplet`, `ProbabilityTheory.LevyTriplet.toInfDivCharacteristics`, `ProbabilityTheory.levyKhintchineExponent_toLevyTriplet`, `ProbabilityTheory.infDivExponent_toInfDivCharacteristics`, `ProbabilityTheory.continuous_infDivExponent`, `ProbabilityTheory.infDivExponent_neg`, `ProbabilityTheory.infDivCharacteristics_eq_of_infDivExponent_eq`.
- `ProbabilityTheory.infDivMeasure`, `ProbabilityTheory.isProbabilityMeasure_infDivMeasure`, `ProbabilityTheory.isInfinitelyDivisible_infDivMeasure`, `ProbabilityTheory.charFun_infDivMeasure`, `ProbabilityTheory.infDivMeasure_eq_of_charFun`, `ProbabilityTheory.existsUnique_infDivCharacteristics_of_isInfinitelyDivisible`.
- `ProbabilityTheory.modifiedCov`, `ProbabilityTheory.modifiedCov_def`, `ProbabilityTheory.quadratic_modifiedCov`, `ProbabilityTheory.modifiedCov_posSemidef`.
- `ProbabilityTheory.modifiedDrift`, `ProbabilityTheory.modifiedDrift_def`, `ProbabilityTheory.modifiedDrift_eq_sub_of_le_one`, `ProbabilityTheory.modifiedDrift_eq_sub_lt_of_le_one`, `ProbabilityTheory.modifiedDrift_eq_add_of_one_lt`, `ProbabilityTheory.modifiedDrift_eq_add_le_of_one_lt`, `ProbabilityTheory.modifiedDrift_eq_self_of_one`, `ProbabilityTheory.infDivExponent_eq_truncated`.

**Literature-linked results**

- *theorem, close match* — Establishes portmanteau vague convergence away from zero, truncated characteristic-function expansions, bidirectional infinitely divisible triangular-array CLTs, and univariate, logarithmic, and multivariate alpha-stable domain-of-attraction theorems in `PaperLib.Probability.CentralLimitTheorem.TruncatedCharacteristics`. (31 declarations; Logan, Mallows, Rice & Shepp 1973; Basrak & Planinić 2019; Lindeberg 1922; Feller 1936)

**Sources**: [Sato 2013](https://openalex.org/W1562739506), *Lévy processes and infinitely divisible distributions*; [Samorodnitsky & Taqqu 2017](https://doi.org/10.1201/9780203738818), *Stable Non-Gaussian Random Processes*; [Meerschaert & Scheffler 2001](https://openalex.org/W607600043), *Limit Distributions for Sums of Independent Random Vectors: Heavy Tails in Theory and Practice*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Logan, Mallows, Rice & Shepp 1973](https://doi.org/10.1214/aop/1176996846), *Limit Distributions of Self-normalized Sums*; [Basrak & Planinić 2019](https://doi.org/10.1016/j.spl.2019.06.004), *A note on vague convergence of measures*; [Lindeberg 1922](https://doi.org/10.1007/bf01494395), *Eine neue Herleitung des Exponentialgesetzes in der Wahrscheinlichkeitsrechnung*; [Feller 1936](https://doi.org/10.1007/bf01218878), *Über den zentralen Grenzwertsatz der Wahrscheinlichkeitsrechnung*; [Cramér & Wold 1936](https://doi.org/10.1112/jlms/s1-11.4.290), *Some Theorems on Distribution Functions*


### Truncated Characteristic-Function Expansions on $\mathbb{R}^d$

`PaperLib.Probability.CentralLimitTheorem.TruncatedExpansion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CentralLimitTheorem/TruncatedExpansion.lean) · 11 public theorems · 6 definitions · 844 lines

Develops the complex exponential Taylor bounds, uniform characteristic-function logarithm approximations, and truncated characteristic-function decompositions on $\mathbb{R}^d$ (`EuclideanSpace ℝ (Fin d)`) needed for Kallenberg's triangular array CLT:

1. **Complex exponential Taylor bounds**: `ProbabilityTheory.norm_cexp_I_mul_sub_one_sub_linear_le`, `ProbabilityTheory.norm_cexp_I_mul_sub_one_sub_linear_sub_quad_le`, and `ProbabilityTheory.abs_one_sub_cos_sub_half_sq_le`.
2. **Row truncated moments** (`ProbabilityTheory.truncatedCov`, `ProbabilityTheory.truncatedDrift`): symmetric covariance and drift truncated at radius $h$.
3. **Uniform log-power equivalence**: `ProbabilityTheory.tendsto_charFun_uniform_on_closedBall`, `ProbabilityTheory.tendsto_uniform_mul_sub_one_of_tendsto_charFun_pow`, `ProbabilityTheory.tendsto_charFun_pow_of_tendsto_mul_sub_one`.
4. **Characteristic-function convergence from and to truncated moments**: `ProbabilityTheory.tendsto_mul_charFun_sub_one_of_truncated` and `ProbabilityTheory.tendsto_linearQuad_of_truncated_charFun_pow`.

**Main declarations**

- `ProbabilityTheory.norm_cexp_I_mul_sub_one_sub_linear_le`, `ProbabilityTheory.norm_cexp_I_mul_sub_one_sub_linear_sub_quad_le`, `ProbabilityTheory.abs_one_sub_cos_sub_half_sq_le`.
- `ProbabilityTheory.truncatedCov`, `ProbabilityTheory.truncatedCov_def`, `ProbabilityTheory.truncatedCov_apply`, `ProbabilityTheory.truncatedDrift`, `ProbabilityTheory.truncatedDrift_def`.
- `ProbabilityTheory.tendsto_charFun_uniform_on_closedBall`, `ProbabilityTheory.tendsto_uniform_mul_sub_one_of_tendsto_charFun_pow`, `ProbabilityTheory.tendsto_charFun_pow_of_tendsto_mul_sub_one`, `ProbabilityTheory.tendsto_mul_charFun_sub_one_of_truncated`, `ProbabilityTheory.tendsto_linearQuad_of_truncated_charFun_pow`.

**Literature-linked results**

- *theorem, close match* — Establishes portmanteau vague convergence away from zero, truncated characteristic-function expansions, bidirectional infinitely divisible triangular-array CLTs, and univariate, logarithmic, and multivariate alpha-stable domain-of-attraction theorems in `PaperLib.Probability.CentralLimitTheorem.TruncatedExpansion`. (11 declarations; Logan, Mallows, Rice & Shepp 1973; Basrak & Planinić 2019; Lindeberg 1922; Feller 1936)

**Sources**: [Sato 2013](https://openalex.org/W1562739506), *Lévy processes and infinitely divisible distributions*; [Samorodnitsky & Taqqu 2017](https://doi.org/10.1201/9780203738818), *Stable Non-Gaussian Random Processes*; [Meerschaert & Scheffler 2001](https://openalex.org/W607600043), *Limit Distributions for Sums of Independent Random Vectors: Heavy Tails in Theory and Practice*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Logan, Mallows, Rice & Shepp 1973](https://doi.org/10.1214/aop/1176996846), *Limit Distributions of Self-normalized Sums*; [Basrak & Planinić 2019](https://doi.org/10.1016/j.spl.2019.06.004), *A note on vague convergence of measures*; [Lindeberg 1922](https://doi.org/10.1007/bf01494395), *Eine neue Herleitung des Exponentialgesetzes in der Wahrscheinlichkeitsrechnung*; [Feller 1936](https://doi.org/10.1007/bf01218878), *Über den zentralen Grenzwertsatz der Wahrscheinlichkeitsrechnung*; [Cramér & Wold 1936](https://doi.org/10.1112/jlms/s1-11.4.290), *Some Theorems on Distribution Functions*


### Varying-Space Uniform Integrability and Williams' Conditional Expectation Theorem

`PaperLib.Probability.CentralLimitTheorem.UniformIntegrability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CentralLimitTheorem/UniformIntegrability.lean) · 19 public theorems · 1 definitions · 624 lines

This module develops uniform integrability for indexed families `(X i : Ω i → ℝ)` defined on possibly distinct measure spaces `(Ω i, P i)`, as needed for triangular/infinite martingale arrays and parametric martingale posterior Bernstein–von Mises asymptotics:

1. **Definition and algebraic invariance**: `MeasureTheory.IsUnifIntegrable`, unfolding lemmas, almost-everywhere congruence, pointwise domination, absolute values, constants, singletons, sums, and differences across varying measure spaces.
2. **Bounds, second/fourth-moment criteria, and conditional expectations**: uniform `L¹` bounds on bounded-mass and probability spaces (`sup_integral_abs_le`, `sup_integral_abs_le_prob`), uniform small-measure integral control (`uniform_small_measure`), uniform `L²`-boundedness (`isUnifIntegrable_of_sq_bdd`), uniform fourth-moment boundedness of squares (`isUnifIntegrable_sq_of_pow_four_bdd`), and **Williams' conditional expectation closure** (**Exercise 13.3**: `MeasureTheory.IsUnifIntegrable.condExp`).
3. **Single-space Vitali convergence and sharpness**: `L¹` and mean convergence under a.e. convergence on a probability space (`tendsto_integral_abs_sub_of_tendsto_ae`, `tendsto_integral_of_tendsto_ae`), plus the standard spike counterexample on `(0, 1]` (`MeasureTheory.exists_not_isUnifIntegrable_unitInterval`).

**Main declarations**

- `MeasureTheory.IsUnifIntegrable`, `MeasureTheory.isUnifIntegrable_def`, `MeasureTheory.isUnifIntegrable_iff`: varying-space uniform integrability and unfolding API.
- `MeasureTheory.isUnifIntegrable_zero`, `MeasureTheory.IsUnifIntegrable.congr_ae`, `MeasureTheory.IsUnifIntegrable.mono_abs`, `MeasureTheory.IsUnifIntegrable.abs`, `MeasureTheory.isUnifIntegrable_const`, `MeasureTheory.isUnifIntegrable_singleton`, `MeasureTheory.IsUnifIntegrable.add`, `MeasureTheory.IsUnifIntegrable.sub`: basic closure rules.
- `MeasureTheory.IsUnifIntegrable.sup_integral_abs_le`, `MeasureTheory.IsUnifIntegrable.sup_integral_abs_le_prob`, `MeasureTheory.IsUnifIntegrable.uniform_small_measure`, `MeasureTheory.isUnifIntegrable_of_sq_bdd`, `MeasureTheory.isUnifIntegrable_sq_of_pow_four_bdd`, `MeasureTheory.IsUnifIntegrable.condExp`: uniform bounds, moment criteria, and Williams' conditional expectation theorem.
- `MeasureTheory.IsUnifIntegrable.tendsto_integral_abs_sub_of_tendsto_ae`, `MeasureTheory.IsUnifIntegrable.tendsto_integral_of_tendsto_ae`, `MeasureTheory.exists_not_isUnifIntegrable_unitInterval`: Vitali convergence and sharpness counterexample.

**Literature-linked results**

- *theorem, close match* — Establishes algebraic closure, bounded-moment criteria, uniform small-measure control, and Williams's conditional-expectation preservation of uniform integrability across varying probability spaces. (19 declarations; McLeish 1974; Brown 1971; Dvoretzky 1972)

**Sources**: [Williams 1991](https://doi.org/10.1017/cbo9780511813658), *Probability with Martingales*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [McLeish 1974](https://doi.org/10.1214/aop/1176996608), *Dependent Central Limit Theorems and Invariance Principles*; [Brown 1971](https://doi.org/10.1214/aoms/1177693494), *Martingale Central Limit Theorems*; [Dvoretzky 1972](https://doi.org/10.1525/9780520423671-032), *Asymptotic Normality of Sums of Dependent Random Variables*


### Vague Convergence Away from Zero on $\mathbb{R}^d$

`PaperLib.Probability.CentralLimitTheorem.VagueConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CentralLimitTheorem/VagueConvergence.lean) · 8 public theorems · 4 definitions · 447 lines

Develops vague convergence away from the origin on $\overline{\mathbb{R}^d} \setminus \{0\}$ (`EuclideanSpace ℝ (Fin d)`), matching Kallenberg (2002), *Foundations of Modern Probability*, Chapter 13 / Appendix A2:

1. **Definition** (`ProbabilityTheory.TendstoVagueAwayFromZero`): convergence of integrals against bounded continuous real functions vanishing on a neighborhood of $0$.
2. **Sphere continuity radii** (`ProbabilityTheory.IsLevyMeasure.exists_norm_sphere_eq_zero`): every nondegenerate norm interval $(a, b)$ contains a sphere of $\nu$-measure zero for any Lévy measure $\nu$.
3. **Portmanteau characterization** (`ProbabilityTheory.tendstoVagueAwayFromZero_iff_forall_null_frontier`, `ProbabilityTheory.TendstoVagueAwayFromZero.tendsto_setIntegral_complex`, `ProbabilityTheory.TendstoVagueAwayFromZero.tendsto_measureReal`): equivalence with convergence on Borel continuity sets bounded away from $0$.
4. **Weighted characteristic-function and weak-convergence criteria** (`ProbabilityTheory.tendstoVagueAwayFromZero_of_tendsto_weighted_charFun`, `ProbabilityTheory.tendstoVagueAwayFromZero_of_tendsto_weighted`): sufficient conditions via bounded continuous weights strictly positive away from $0$.

**Main declarations**

- `ProbabilityTheory.TendstoVagueAwayFromZero`, `ProbabilityTheory.tendstoVagueAwayFromZero_iff`.
- `ProbabilityTheory.IsLevyMeasure.exists_norm_sphere_eq_zero`.
- `ProbabilityTheory.TendstoVagueAwayFromZero.tendsto_setIntegral_complex`, `ProbabilityTheory.TendstoVagueAwayFromZero.tendsto_measureReal`, `ProbabilityTheory.tendstoVagueAwayFromZero_of_forall_null_frontier`, `ProbabilityTheory.tendstoVagueAwayFromZero_iff_forall_null_frontier`.
- `ProbabilityTheory.tendstoVagueAwayFromZero_of_tendsto_weighted_charFun`, `ProbabilityTheory.tendstoVagueAwayFromZero_of_tendsto_weighted`.

**Literature-linked results**

- *theorem, close match* — Establishes portmanteau vague convergence away from zero, truncated characteristic-function expansions, bidirectional infinitely divisible triangular-array CLTs, and univariate, logarithmic, and multivariate alpha-stable domain-of-attraction theorems in `PaperLib.Probability.CentralLimitTheorem.VagueConvergence`. (8 declarations; Logan, Mallows, Rice & Shepp 1973; Basrak & Planinić 2019; Lindeberg 1922; Feller 1936)

**Sources**: [Sato 2013](https://openalex.org/W1562739506), *Lévy processes and infinitely divisible distributions*; [Samorodnitsky & Taqqu 2017](https://doi.org/10.1201/9780203738818), *Stable Non-Gaussian Random Processes*; [Meerschaert & Scheffler 2001](https://openalex.org/W607600043), *Limit Distributions for Sums of Independent Random Vectors: Heavy Tails in Theory and Practice*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Logan, Mallows, Rice & Shepp 1973](https://doi.org/10.1214/aop/1176996846), *Limit Distributions of Self-normalized Sums*; [Basrak & Planinić 2019](https://doi.org/10.1016/j.spl.2019.06.004), *A note on vague convergence of measures*; [Lindeberg 1922](https://doi.org/10.1007/bf01494395), *Eine neue Herleitung des Exponentialgesetzes in der Wahrscheinlichkeitsrechnung*; [Feller 1936](https://doi.org/10.1007/bf01218878), *Über den zentralen Grenzwertsatz der Wahrscheinlichkeitsrechnung*; [Cramér & Wold 1936](https://doi.org/10.1112/jlms/s1-11.4.290), *Some Theorems on Distribution Functions*


### Mehler--Ornstein--Uhlenbeck Stein Kernel on Gaussian Space

`PaperLib.Probability.CentralLimitTheorem.WassersteinCLT.MehlerStein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CentralLimitTheorem/WassersteinCLT/MehlerStein.lean) · 6 public theorems · 2 definitions · 1,164 lines

Proves under standard Lean axioms the explicit Mehler--Ornstein--Uhlenbeck Stein kernel representation on Euclidean Gaussian space (I. Nourdin and G. Peccati, *Normal Approximations with Malliavin Calculus*, Cambridge University Press, 2012; M. Ledoux, I. Nourdin, and G. Peccati, *Geom. Funct. Anal.* **25** (2015), 256–306): for any centered $C^2$ map $F \colon \mathbb{R}^n \to \mathbb{R}^\iota$ with polynomial growth of $F, \mathrm{D}F, \mathrm{D}^2 F$, the Mehler kernel $$\tau_F(w)_{ij} = \int_0^\infty e^{-t} \int_{\mathbb{R}^n} \sum_{r=0}^{n-1} \partial_r F_i\bigl(e^{-t} w + \sqrt{1 - e^{-2t}}\,w'\bigr)\, \partial_r F_j(w)\,\mathrm{d}\gamma_n(w')\,\mathrm{d}t$$ is a Borel measurable Stein kernel for $F$ under $\gamma_n = \mathcal{N}(0, I_n)$ whose expectation equals $\mathrm{Cov}(F_\# \gamma_n)$.

**Main definitions**

- `PaperLib.Probability.mehlerKernel`
- `PaperLib.Probability.mehlerSteinKernel`

**Main results**

- `PaperLib.Probability.measurable_mehlerSteinKernel`
- `PaperLib.Probability.integral_mul_eq_integral_mehlerSteinKernel`
- `PaperLib.Probability.hasSteinKernel_mehler_gaussian`
- `PaperLib.Probability.integral_mehlerSteinKernel_eq_covMatrix`

**Literature-linked results**

- *theorem, exact match* — Measurability, Stein kernel integration-by-parts identity, and covariance expectation identity for the Mehler Stein kernel on Gaussian space. (3 declarations; Nourdin & Peccati 2012; Mikulincer 2020)

**Sources**: [Nourdin & Peccati 2012](https://doi.org/10.1017/cbo9781139084659), *Normal Approximations with Malliavin Calculus*; [Mikulincer 2020](https://doi.org/10.1093/imrn/rnaa336), *A CLT in Stein's Distance for Generalized Wishart Matrices and Higher-Order Tensors*


### Second-Moment Frobenius Bounds for the Mehler--Ornstein--Uhlenbeck Stein Kernel

`PaperLib.Probability.CentralLimitTheorem.WassersteinCLT.MehlerSteinVariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CentralLimitTheorem/WassersteinCLT/MehlerSteinVariance.lean) · 2 public theorems · 0 definitions · 729 lines

Proves under standard Lean axioms the Frobenius $L^2$ integrability and variance upper bound for the Mehler--Ornstein--Uhlenbeck Stein kernel `mehlerSteinKernel F` on Gaussian space: $$\int_{\mathbb{R}^n} \|\tau_F(w) - \mathrm{Cov}(F_\# \gamma_n)\|_{\mathrm{HS}}^2 \,\mathrm{d}\gamma_n(w) \le \int_0^\infty e^{-t} \int_{\mathbb{R}^n \times \mathbb{R}^n} \bigl\|A_F\bigl(w, e^{-t} w + \sqrt{1 - e^{-2t}}\,w'\bigr)\bigr\|_{\mathrm{HS}}^2 \,\mathrm{d}(\gamma_n \otimes \gamma_n)(w, w') \,\mathrm{d}t.$$

**Main results**

- `PaperLib.Probability.integrable_frobenius_sq_mehlerSteinKernel_sub`
- `PaperLib.Probability.integral_frobenius_sq_mehlerSteinKernel_le`

**Literature-linked results**

- *theorem, exact match* — Frobenius L^2 integrability and Cauchy--Schwarz variance upper bound for the Mehler Stein kernel under standard Gaussian measure. (2 declarations; Mikulincer 2020; Ledoux, Nourdin & Peccati 2015)

**Sources**: [Mikulincer 2020](https://doi.org/10.1093/imrn/rnaa336), *A CLT in Stein's Distance for Generalized Wishart Matrices and Higher-Order Tensors*; [Nourdin & Peccati 2012](https://doi.org/10.1017/cbo9781139084659), *Normal Approximations with Malliavin Calculus*; [Ledoux, Nourdin & Peccati 2015](https://doi.org/10.1007/s00039-015-0312-0), *Stein's method, logarithmic Sobolev and transport inequalities*


### Non-Isotropic Whitening and Independent Sample Averaging for Stein Kernels

`PaperLib.Probability.CentralLimitTheorem.WassersteinCLT.SteinAveraging` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CentralLimitTheorem/WassersteinCLT/SteinAveraging.lean) · 4 public theorems · 0 definitions · 802 lines

Proves under standard Lean axioms:

1. **Non-isotropic whitening transport--Stein inequality** (M. Ledoux, I. Nourdin, and G. Peccati, *Geom. Funct. Anal.* **25** (2015), no. 1, 256–306): for symmetric positive definite $S \succ 0$ and any Stein kernel $T$ for $X$ under $P$, $$W_2\bigl(X_\# P, \mathcal{N}(0, S)\bigr)^2 \le \|S\|_{\mathrm{op}}\, \|S^{-1}\|_{\mathrm{op}}^2 \int_\Omega \|T(\omega) - S\|_{\mathrm{HS}}^2 \,\mathrm{d}P(\omega).$$
2. **Independent sample averaging for Stein kernels**: if $T$ is a Stein kernel for $X$ under $P$ with $\mathbb{E}[T] = S \succ 0$, then $k^{-1} \sum_{r=1}^k T(\omega_r)$ is a Stein kernel for $k^{-1/2} \sum_{r=1}^k X(\omega_r)$ under $P^{\otimes k}$, yielding $$W_2\bigl(S_k(X_\# P), \mathcal{N}(0, S)\bigr)^2 \le \|S\|_{\mathrm{op}}\, \|S^{-1}\|_{\mathrm{op}}^2\, \frac{1}{k}\int_\Omega \|T(\omega) - S\|_{\mathrm{HS}}^2 \,\mathrm{d}P(\omega).$$

**Main results**

- `PaperLib.Probability.HasSteinKernel.comp_symm_matrix`
- `PaperLib.Probability.wassersteinEDist_two_sq_multivariateGaussian_le_of_hasSteinKernel`
- `PaperLib.Probability.HasSteinKernel.iidScaledSum`
- `PaperLib.Probability.wassersteinEDist_two_sq_iidScaledSumLaw_le_of_hasSteinKernel`

**Literature-linked results**

- *theorem, exact match* — Non-isotropic whitening transport--Stein inequality, preservation of Stein kernels under normalized independent sample sums, and the 1/k Stein-discrepancy W_2 CLT bound. (4 declarations; Mikulincer 2020; Ledoux, Nourdin & Peccati 2015)

**Sources**: [Mikulincer 2020](https://doi.org/10.1093/imrn/rnaa336), *A CLT in Stein's Distance for Generalized Wishart Matrices and Higher-Order Tensors*; [Ledoux, Nourdin & Peccati 2015](https://doi.org/10.1007/s00039-015-0312-0), *Stein's method, logarithmic Sobolev and transport inequalities*


### Stein Kernels and Isotropic Dynamical Transport--Stein Inequality

`PaperLib.Probability.CentralLimitTheorem.WassersteinCLT.SteinTransport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CentralLimitTheorem/WassersteinCLT/SteinTransport.lean) · 4 public theorems · 1 definitions · 1,316 lines

Proves under standard Lean axioms:

1. **Multivariate standard Gaussian integration by parts** and the Hilbert--Schmidt second moment identity $\int \|B g\|_2^2 \,\mathrm{d}\gamma(g) = \|B\|_{\mathrm{HS}}^2$.
2. **Isotropic dynamical transport--Stein inequality** (M. Ledoux, I. Nourdin, and G. Peccati, *Geom. Funct. Anal.* **25** (2015), no. 1, 256–306) via the Benamou--Brenier lower bound along the interpolation $X(t) = \sqrt{1 - t^2}\, X + t G$ on $[0, 1]$: $W_2(X_\# P, \mathcal{N}(0, I))^2 \le \int \|T(\omega) - I\|_{\mathrm{HS}}^2 \,\mathrm{d}P$.

**Main definitions**

- `PaperLib.Probability.HasSteinKernel`: Stein kernel relation on `EuclideanSpace ℝ ι`.

**Main results**

- `PaperLib.Probability.integral_coord_mul_eq_integral_fderiv_stdGaussian`
- `PaperLib.Probability.integral_norm_sq_toEuclideanCLM_stdGaussian`
- `PaperLib.Probability.wassersteinEDist_two_sq_stdGaussian_le_of_hasSteinKernel`

**Literature-linked results**

- *theorem, exact match* — Isotropic quadratic Wasserstein transport--Stein inequality proved under standard Lean axioms. (1 declaration; Ledoux, Nourdin & Peccati 2015)

**Sources**: [Ledoux, Nourdin & Peccati 2015](https://doi.org/10.1007/s00039-015-0312-0), *Stein's method, logarithmic Sobolev and transport inequalities*


### Triangular-Array Weak Laws of Large Numbers

`PaperLib.Probability.CentralLimitTheorem.WeakLawArray` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CentralLimitTheorem/WeakLawArray.lean) · 22 public theorems · 1 definitions · 966 lines

This module develops Durrett's general triangular-array weak law of large numbers and its identically distributed row and square-integrable Chebyshev specializations across varying probability spaces `(Ω n, P n)`:

1. **Symmetric Row Truncation (`ProbabilityTheory.rowTruncVar`)**: threshold truncation `rowTruncVar b x := if |x| ≤ b then x else 0` together with definitional and `@[simp, grind =]` evaluation lemmas, indicator representation, Borel measurability, and unconditional `Lᵖ` membership on finite measure spaces.
2. **Durrett's Triangular-Array Weak Law of Large Numbers**: under row-wise mutual independence (`iIndepFun ((Finset.range (k n)).restrict (X n)) (P n)`), positive normalization scales `0 < b n`, vanishing row-tail exceedance sums `∑ j < k n, (P n).real {ω | b n < |X n j ω|} → 0`, and vanishing normalized truncated second-moment sums `(b n)⁻¹ ^ 2 * ∑ j < k n, ∫ ω, rowTruncVar (b n) (X n j ω) ^ 2 ∂(P n) → 0`, the centered normalized row sums `(∑ j < k n, X n j - μ n) / b n` converge to `0` in `(P n)`-probability (`ℝ≥0∞`-measure and `Measure.real` forms), and `(∑ j < k n, X n j) / b n` converges to `L` in probability whenever `μ n / b n → L`.
3. **Identically Distributed Row and Chebyshev Array Specializations**: row-wise `IdentDistrib (X n j) (X n 0) (P n) (P n)` reductions and pairwise/mutually independent square-integrable Chebyshev weak laws under `∑ j < k n, Var[X n j; P n] / b n ^ 2 → 0`.
4. **Unmarked Standard-Axiom Witnesses**: an infinite-variance heavy-tailed triangular-array WLLN witness with strictly positive truncation tails, and a sharpness counterexample refuting the WLLN when the truncation tail sum fails to vanish.

**Main declarations**

- `ProbabilityTheory.rowTruncVar`, `ProbabilityTheory.rowTruncVar_def`, `ProbabilityTheory.rowTruncVar_of_le`, `ProbabilityTheory.rowTruncVar_of_gt`, `ProbabilityTheory.rowTruncVar_zero`, `ProbabilityTheory.rowTruncVar_eq_indicator`, `ProbabilityTheory.abs_rowTruncVar_le_abs`, `ProbabilityTheory.abs_rowTruncVar_le`, `ProbabilityTheory.abs_rowTruncVar_le_max`, `ProbabilityTheory.measurable_rowTruncVar`, `ProbabilityTheory.memLp_rowTruncVar`: symmetric row truncation and its `Lᵖ` API.
- `ProbabilityTheory.tendsto_measureReal_abs_sum_sub_div_gt_of_rowTruncVar`, `ProbabilityTheory.tendsto_measure_abs_sum_sub_div_gt_of_rowTruncVar`, `ProbabilityTheory.tendsto_measure_abs_sum_div_sub_gt_of_rowTruncVar`, `ProbabilityTheory.tendsto_measureReal_abs_sum_div_sub_gt_of_rowTruncVar`: Durrett's triangular-array weak law of large numbers.
- `ProbabilityTheory.tendsto_measure_abs_sum_sub_div_gt_of_identDistrib`, `ProbabilityTheory.tendsto_measure_abs_sum_div_sub_gt_of_identDistrib`, `ProbabilityTheory.tendsto_measure_abs_sum_sub_integral_div_gt_of_pairwise`, `ProbabilityTheory.tendsto_measure_abs_sum_sub_integral_div_gt_of_variance`, `ProbabilityTheory.tendsto_measureReal_abs_sum_sub_integral_div_gt_of_variance`, `ProbabilityTheory.tendsto_measure_abs_sum_div_sub_gt_of_variance`: identically distributed row and square-integrable Chebyshev array weak laws.
- `ProbabilityTheory.exists_triangular_wlln_witness`, `ProbabilityTheory.exists_triangular_wlln_tail_sharpness_counterexample`: non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Establishes weak laws of large numbers on infinite i.i.d. product measures and general rowwise-independent triangular arrays under tail-exceedance and truncated-variance conditions in `PaperLib.Probability.CentralLimitTheorem.WeakLawArray`. (22 declarations; Etemadi 1981; Hsu & Robbins 1947; Sung, Lisawadi & Volodin 2008; Lindeberg 1922)

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Chow & Teicher 1997](https://doi.org/10.1007/978-1-4612-1950-7), *Probability Theory*; [Petrov 1975](https://doi.org/10.1007/978-3-642-65809-9), *Sums of Independent Random Variables*; [Feller 1968](https://openalex.org/W2587926013), *An Introduction to Probability Theory and Its Applications, Vol. 1*; [Etemadi 1981](https://doi.org/10.1007/bf01013465), *An elementary proof of the strong law of large numbers*; [Hsu & Robbins 1947](https://doi.org/10.1073/pnas.33.2.25), *Complete Convergence and the Law of Large Numbers*; [Sung, Lisawadi & Volodin 2008](https://doi.org/10.4134/jkms.2008.45.1.289), *Weak laws of large numbers for arrays under a condition of uniform integrability*; [Lindeberg 1922](https://doi.org/10.1007/bf01494395), *Eine neue Herleitung des Exponentialgesetzes in der Wahrscheinlichkeitsrechnung*


### Jonsson's Central Limit Theorem for the Log-Determinant of Wishart Matrices

`PaperLib.Probability.CentralLimitTheorem.WishartLogDet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CentralLimitTheorem/WishartLogDet.lean) · 11 public theorems · 1 definitions · 954 lines

Flags: 1 formalization caveat

This module proves Jonsson's central limit theorem for the log-determinant of a standard Gaussian-Gram Wishart matrix in the proportional high-dimensional regime $p(n) / n \to y \in (0, 1)$ under standard Lean axioms.

**Main definitions**

- `ProbabilityTheory.wishartLogDetStd` — the centered and scaled log-determinant statistic $(-2 \log(1 - y))^{-1/2} \bigl(\log \det A - \sum_{j=0}^{p-1} \log(n - (j + 1))\bigr)$.

**Main results**

- `Real.inv_le_polygamma_one` and `Real.polygamma_one_le_inv_add_inv_sq` — two-sided bounds $x^{-1} \le \psi_1(x) \le x^{-1} + x^{-2}$ for the trigamma function on $(0, \infty)$.
- `Real.neg_polygamma_two_le` — upper bound $-\psi_2(x) \le x^{-2} + 2 x^{-3}$ for the tetragamma function on $(0, \infty)$.
- `Real.digamma_sub_log_add_half_inv_le_zero` and `Real.abs_digamma_sub_log_add_half_inv_le` — sharp Bernoulli bounds $-\frac{1}{12 x^2} \le \psi(x) - \log x + \frac{1}{2 x} \le 0$ for the digamma function on $(0, \infty)$.
- `ProbabilityTheory.tendstoInDistribution_log_det_wishartGramMeasure` — Jonsson's central limit theorem for `wishartLogDetStd (p n) n y` under `wishartGramMeasure n 1`.
- `ProbabilityTheory.eventually_measureReal_abs_wishartLogDetStd_gt_le` — Portmanteau tail bound for `|wishartLogDetStd (p n) n y A| > t`.
- `ProbabilityTheory.tendstoInDistribution_log_det_wishartGramMeasure_half` — concrete witness with $p(n) = \lfloor n / 2 \rfloor$ and $y = 1 / 2$.

**Literature-linked results**

- *theorem, close match* — Proves Bartlett's moment factorization, polygamma Taylor expansions, moment-generating function convergence, and Jonsson's high-dimensional central limit theorem for Wishart log-determinants. (11 declarations; Jonsson 1982; Bai & Silverstein 2004; Cai, Liang & Zhou 2015; Curtiss 1942)

**Sources**: [Muirhead 1982](https://doi.org/10.1002/9780470316559), *Aspects of Multivariate Statistical Theory*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Jonsson 1982](https://doi.org/10.1016/0047-259x(82)90080-x), *Some limit theorems for the eigenvalues of a sample covariance matrix*; [Bai & Silverstein 2004](https://doi.org/10.1214/aop/1078415845), *CLT for linear spectral statistics of large-dimensional sample covariance matrices*; [Cai, Liang & Zhou 2015](https://doi.org/10.1016/j.jmva.2015.02.003), *Law of log determinant of sample covariance matrix and optimal estimation of differential entropy for high-dimensional Gaussian distributions*; [Curtiss 1942](https://doi.org/10.1214/aoms/1177731541), *A Note on the Theory of Moment Generating Functions*


