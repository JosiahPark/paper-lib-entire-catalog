# Sufficiency

Area `PaperLib.Statistics.Sufficiency` of DeepMind's PaperLib: 12 modules, 402 public theorems, 64 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basu` | 22 | Ancillarity, Conditional Sufficiency, and Basu's Theorem |
| `BasuAncillarity` | 24 | Sufficiency, Bounded Completeness, Basu's Theorems, and $L^1$-Denseness Criteria |
| `CentralSigmaField` | 23 | Central Dimension Reduction Sigma-Fields |
| `CochranSampleMean` | 31 | Cochran's Decomposition for Normal Sample Means and Residual Sums of Squares |
| `Factorization` | 21 | Statistical Sufficiency, Discrete Fisher–Neyman Factorization, and Exponential Families |
| `GaussianCompleteness` | 10 | Completeness of Full-Rank Exponential Families and Lehmann–Scheffé Uniqueness |
| `GroupInvariance` | 74 | Parametric Identifiability, Group Invariance, and Maximal Invariants |
| `HalmosSavage` | 53 | Sufficiency, Halmos–Savage Dominance, Fisher–Neyman Factorization, and Minimal Sufficiency |
| `LehmannScheffe` | 65 | Unbiased Estimation, Neyman–Fisher Density Factorization, and the Lehmann–Scheffé Theorem |
| `NeymanFisher` | 29 | Measure-Theoretic Sufficiency and the Neyman–Fisher Factorization Theorem |
| `SampleMeanGaussian` | 12 | Normal Characterization by Independence of Sample Mean and Residual Vector |
| `TwoMeasureSufficiency` | 38 | Ancillarity, Two-Measure Sufficiency, Basu's Theorem, and Neyman–Pearson Optimality |

### Ancillarity, Conditional Sufficiency, and Basu's Theorem

`PaperLib.Statistics.Sufficiency.Basu` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sufficiency/Basu.lean) · 22 public theorems · 2 definitions · 710 lines

General measure-theoretic formulation of ancillary statistics, parameter-invariant conditional expectations given a sufficient statistic (together with Neyman–Fisher Radon–Nikodym density factorization criteria), Basu's theorem proving stochastic independence of a complete sufficient statistic and an ancillary statistic, dominated-subfamily completeness extensions, completeness of the univariate Gaussian location family, and concrete positive and sharpness examples.

**Main definitions**

- `ProbabilityTheory.IsAncillaryFamily`: ancillary statistic predicate requiring `(P θ₁).map A = (P θ₂).map A` for all `θ₁, θ₂ : Θ`.
- `ProbabilityTheory.HasInvariantCondExp`: sufficiency of `T : Ω → S` with respect to an auxiliary statistic `A : Ω → V` via parameter-free measurable factorizations `g ∘ T` of the conditional probabilities `(P θ)[(A ⁻¹' B).indicator 1 | comap T]`.

**Main results**

- `ProbabilityTheory.condExp_indicator_withDensity_comp_ae_eq`, `ProbabilityTheory.hasInvariantCondExp_of_withDensity_comp`, `ProbabilityTheory.hasInvariantCondExp_of_factorization_pos`: invariance of conditional probabilities under `T`-measurable Radon–Nikodym densities and Neyman–Fisher factorizations.
- `ProbabilityTheory.basu_indepFun_of_invariantCondExp`, `ProbabilityTheory.basu_indepFun_of_dominated`, `ProbabilityTheory.basu_indepFun_of_absolutelyContinuous`: Basu's theorem and its extensions when completeness holds on a dominating subfamily `Θ₀ : Set Θ`.
- `ProbabilityTheory.isCompleteFamily_gaussianReal`, `ProbabilityTheory.indepFun_add_sub_prod_gaussianReal`: completeness of the Gaussian location family `{N(μ, v) : μ ∈ ℝ}` (`v ≠ 0`) and Gaussian sum/difference independence `(X₁ + X₂) ⟂ᵢ (X₁ - X₂)` for independent `N(μ, 1)` coordinates.
- `ProbabilityTheory.exists_ancillary_invariantCondExp_not_indepFun`: sharpness counterexample showing `IsAncillaryFamily` and `HasInvariantCondExp` do not imply `IndepFun` when completeness is dropped.

**Literature-linked results**

- *theorem, exact match* — Basu's (1955) theorem proving stochastic independence of a complete sufficient statistic and an ancillary statistic, with Gaussian sum/difference specialization. (4 declarations; Basu 2010; Lehmann & Casella 1998)

**Sources**: [Lehmann & Casella 1998](https://doi.org/10.1007/b98854), *Theory of Point Estimation*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Basu 2010](https://doi.org/10.1007/978-1-4419-5825-9_14), *On Statistics Independent of a Complete Sufficient Statistic*


### Sufficiency, Bounded Completeness, Basu's Theorems, and $L^1$-Denseness Criteria

`PaperLib.Statistics.Sufficiency.BasuAncillarity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sufficiency/BasuAncillarity.lean) · 24 public theorems · 13 definitions · 1,180 lines

General measure-theoretic theory of sufficient, minimal sufficient, boundedly complete, ancillary, and maximal ancillary sub-$\sigma$-algebras for statistical experiments $\mathcal{P} = \{P_\theta : \theta \in \Theta\}$ on a measurable space $(\Omega, \mathcal{B}_0)$. All results are proved under standard Lean axioms.

**Main definitions**

- `ProbabilityTheory.IsMutuallyACFamily`, `ProbabilityTheory.ContainsNullSets`, `ProbabilityTheory.IsEssentialSubσAlg`, `ProbabilityTheory.IsEssentialEquivSubσAlg`: mutual absolute continuity, null-set inclusion, and essential sub-$\sigma$-algebra inclusion and equivalence up to $\mathcal{P}$-null sets.
- `ProbabilityTheory.IsBoundedlyCompleteSubσAlg`, `ProbabilityTheory.IsCompleteSubσAlg`, `ProbabilityTheory.IsSufficientSubσAlg`, `ProbabilityTheory.IsMinimalSufficientSubσAlg`, `ProbabilityTheory.IsAncillarySubσAlg`, `ProbabilityTheory.IsMaximalAncillarySubσAlg`: statistical sub-$\sigma$-algebra predicates.
- `ProbabilityTheory.lrSubσAlg`, `ProbabilityTheory.condLR`, `ProbabilityTheory.lrSubmodule`: likelihood-ratio sub-$\sigma$-algebra, conditional likelihood ratios, and their $L^1$ linear span.

**Main results**

- `ProbabilityTheory.basu_first`, `ProbabilityTheory.not_basu_first_without_mutualAC`: Basu's First Theorem under mutual absolute continuity, together with a sharpness witness on `Bool` when mutual absolute continuity fails.
- `ProbabilityTheory.basu_second`: Basu's Second Theorem (independence of boundedly complete sufficient and ancillary sub-$\sigma$-algebras).
- `ProbabilityTheory.basu_third_essential`, `ProbabilityTheory.basu_third`: Basu's Third Theorem characterizing maximal ancillary sub-$\sigma$-algebras generated together with a boundedly complete sufficient sub-$\sigma$-algebra.
- `ProbabilityTheory.isMinimalSufficientSubσAlg_lrSubσAlg`: minimal sufficiency of `lrSubσAlg`.
- `ProbabilityTheory.isBoundedlyCompleteSubσAlg_iff_dense_lrSubmodule`, `ProbabilityTheory.isBoundedlyCompleteSubσAlg_iff_condLR_dense`: Farrell–Hallin–Werker–Zhou $L^1$-denseness characterization of bounded completeness.
- `ProbabilityTheory.isBoundedlyCompleteSubσAlg_iSup_iff`: convergent-filtration bounded completeness theorem when each finite-stage likelihood-ratio span lies in the $L^1$ closure of the limit likelihood-ratio span.

**Literature-linked results**

- *theorem, close match* — Basu's first, second, and third theorems on sufficiency/ancillarity/independence, minimal sufficiency of the likelihood-ratio sigma-algebra, and L^1-denseness characterization of bounded completeness. (5 declarations; Basu 2010; Lehmann & Romano 2005)

**Sources**: [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Lehmann & Casella 1998](https://doi.org/10.1007/b98854), *Theory of Point Estimation*; [Basu 2010](https://doi.org/10.1007/978-1-4419-5825-9_14), *On Statistics Independent of a Complete Sufficient Statistic*; [Bahadur 1954](https://doi.org/10.1214/aoms/1177728715), *Sufficiency and Statistical Decision Functions*


### Central Dimension Reduction Sigma-Fields

`PaperLib.Statistics.Sufficiency.CentralSigmaField` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sufficiency/CentralSigmaField.lean) · 23 public theorems · 5 definitions · 1,319 lines

Null-completed sub-$\sigma$-algebras, sufficient dimension-reduction (SDR) $\sigma$-fields $\mathcal{G} \subseteq \overline{\sigma(X)}$ satisfying $Y \perp\!\!\!\perp X \mid \mathcal{G}$, the conditional-probability sufficiency characterization, equivalence with conditional independence on standard Borel spaces, and existence, inclusion minimality, and uniqueness of the central dimension-reduction $\sigma$-field $\mathcal{S}_{Y \mid X}$ under $\sigma$-finite conditional domination, proved under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.nullCompleteSubalgebra`: $P$-null completion of a sub-$\sigma$-algebra inside an ambient $\sigma$-algebra `m₀`, together with `le_nullCompleteSubalgebra`, `nullCompleteSubalgebra_le`, `nullCompleteSubalgebra_mono`, `nullCompleteSubalgebra_idem`, `condExp_nullCompleteSubalgebra_ae_eq`, `aestronglyMeasurable_of_le_nullCompleteSubalgebra`, and `measurable_of_ae_eq_of_nullCompleteSubalgebra`.
- `ProbabilityTheory.IsSDRSigmaField`, `ProbabilityTheory.IsCompleteSDRSigmaField`, `ProbabilityTheory.centralSDRSigmaField`: dimension-reduction $\sigma$-fields, $P$-complete SDR $\sigma$-fields, and the central SDR $\sigma$-field $\mathcal{S}_{Y \mid X}$.
- `ProbabilityTheory.isSDRSigmaField_iff_forall_condExp_ae_eq`, `ProbabilityTheory.isSDRSigmaField_iff_isCompleteSDRSigmaField_nullCompleteSubalgebra`, `ProbabilityTheory.isCompleteSDRSigmaField_nullCompleteSubalgebra_comap`, `ProbabilityTheory.isSDRSigmaField_iff_condIndep`: conditional-probability sufficiency characterization of SDR $\sigma$-fields, null-completion equivalence, full-covariate completion, and standard-Borel `CondIndep` equivalence.
- `ProbabilityTheory.isCompleteSDRSigmaField_centralSDRSigmaField`, `ProbabilityTheory.centralSDRSigmaField_le`, `ProbabilityTheory.eq_centralSDRSigmaField_of_isMinimum`: existence, inclusion minimality, and uniqueness of $\mathcal{S}_{Y \mid X}$ under $\sigma$-finite conditional domination.

**Literature-linked results**

- *theorem, close match* — Conditional-independence characterization of SDR sigma-fields and existence/uniqueness of the minimal complete central dimension-reduction sigma-field under mutual absolute continuity. (3 declarations; Cook 1998)

**Sources**: [Cook 1998](https://doi.org/10.1002/9780470316931), *Regression Graphics: Ideas for Studying Regressions Through Graphics*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Cochran's Decomposition for Normal Sample Means and Residual Sums of Squares

`PaperLib.Statistics.Sufficiency.CochranSampleMean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sufficiency/CochranSampleMean.lean) · 31 public theorems · 1 definitions · 858 lines

Flags: 1 formalization caveat

Finite-sample algebraic identities (parallel-axis decomposition, affine equivariance, nonnegativity and vanishing locus, and the two-sample pooled-mean identity) together with Cochran's theorem factorizing the joint law of `(sampleMean X, sampleSumSqDev X / σ ^ 2)` into independent normal and chi-squared laws, and the two-sample pooled-mean and contrast factorization.

**Main declarations**

- `ProbabilityTheory.sampleSumSqDev`: residual sum of squared deviations `∑ i, (x i - sampleMean x) ^ 2` over any finite index type `{ι : Type*} [Fintype ι]` (together with `_def`, `_apply`, `@[fun_prop]` measurability, reindexing invariance, and the bridge `ProbabilityTheory.sampleSumSqDev_eq_centeredL2Norm_sq`).
- `ProbabilityTheory.sum_sq_sub_const_eq_sampleSumSqDev_add`, `ProbabilityTheory.sum_sq_eq_sumSqDev_add_mul_sampleMean_sq`, `ProbabilityTheory.sampleSumSqDev_add_const`, `ProbabilityTheory.sampleSumSqDev_const_mul`, `ProbabilityTheory.sampleSumSqDev_nonneg`, `ProbabilityTheory.sampleSumSqDev_eq_zero_iff`, `ProbabilityTheory.sampleSumSqDev_eq_zero_iff_eq`, `ProbabilityTheory.weightedSumSq_decomp`: algebraic identities for sample means, residual sums of squares, and two-sample weighted sums of squares.
- `ProbabilityTheory.map_sampleMean_sampleSumSqDev_pi_gaussianReal`, `ProbabilityTheory.hasLaw_sampleMean_pi_gaussianReal`, `ProbabilityTheory.hasLaw_sampleSumSqDev_div_sq_pi_gaussianReal`, `ProbabilityTheory.indepFun_sampleMean_sampleSumSqDev_pi_gaussianReal`, and random-variable `HasLaw` transfer theorems (`ProbabilityTheory.hasLaw_sampleMean_sampleSumSqDev_of_iIndepFun`, `ProbabilityTheory.hasLaw_sampleMean_of_iIndepFun`, `ProbabilityTheory.hasLaw_sampleSumSqDev_div_sq_of_iIndepFun`, `ProbabilityTheory.indepFun_sampleMean_sampleSumSqDev_of_iIndepFun`), plus `Fin n` specializations (`_fin`): Cochran's theorem for i.i.d. `N(μ, σ ^ 2)` observations (`[Nonempty ι]`, `0 < σ`).
- `ProbabilityTheory.hasLaw_twoSample_pooledMean_contrast_of_indepFun`, `ProbabilityTheory.indepFun_twoSample_pooledMean_contrast_of_hasLaw`, `ProbabilityTheory.hasLaw_twoSample_pooledMean_of_indepFun`, `ProbabilityTheory.hasLaw_twoSample_contrast_of_indepFun`, `ProbabilityTheory.hasLaw_twoSample_contrast_sq_div_sq_of_indepFun`: two-sample pooled-mean and normalized-contrast factorization.
- `ProbabilityTheory.sum_sq_fin_two_zero_two_witness`, `ProbabilityTheory.map_sampleMean_sampleSumSqDev_pi_gaussianReal_two_zero_one`: concrete nontrivial witnesses (`n = 2`, `μ = 0`, `σ = 1`).

**Literature-linked results**

- *theorem, exact match* — Parallel-axis sum-of-squares identity and Cochran's (1934) theorem proving normal/chi-squared laws and stochastic independence of the sample mean and residual sum of squares. (5 declarations; Cochran 1934; Lehmann & Casella 1998)

**Sources**: [Lehmann & Casella 1998](https://doi.org/10.1007/b98854), *Theory of Point Estimation*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [Cochran 1934](https://doi.org/10.1017/s0305004100016595), *The distribution of quadratic forms in a normal system, with applications to the analysis of covariance*


### Statistical Sufficiency, Discrete Fisher–Neyman Factorization, and Exponential Families

`PaperLib.Statistics.Sufficiency.Factorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sufficiency/Factorization.lean) · 21 public theorems · 1 definitions · 1,197 lines

This module develops measure-theoretic statistical sufficiency via parameter-free Markov reconstruction kernels, structural invariance properties, the discrete Fisher–Neyman factorization theorem, and canonical discrete exponential-family sufficiency characterizations:

1. **Statistical sufficiency (`ProbabilityTheory.IsSufficientStatistic`)**: a measurable statistic $T : \Omega \to S$ is sufficient for a parametrized family of measures $P : \Theta \to \mathrm{Measure}\,\Omega$ if there exists a parameter-free Markov kernel $\kappa : \mathrm{Kernel}\,S\,\Omega$ reconstructing $P(\theta) = \kappa \circ_m (P(\theta)_* T)$ for all $\theta \in \Theta$.
2. **Structural invariance and conditional-law characterization**: sufficiency of the identity map, invariance under measurable equivalences, left-invertible maps, and countable-domain injective reparametrizations (`ProbabilityTheory.IsSufficientStatistic.comp_of_injectiveOn`), equivalence with Blackwell sufficiency (`ProbabilityTheory.IsSufficientStatistic.isBlackwellSufficient`), and parameter-independence of conditional probabilities on fibers in the support of $T$ (`ProbabilityTheory.IsSufficientStatistic.cond_eq_of_mem_support`).
3. **Discrete Fisher–Neyman factorization**: on any countable discrete sample space $\Omega$, if $P(\theta)\{\omega\} = h(\omega)\,g(\theta, T(\omega))$ with $h(\omega) < \infty$, then $T$ is sufficient for $P$ (`ProbabilityTheory.isSufficientStatistic_of_factorization`), constructed explicitly via normalized fiber sums of $h$.
4. **Canonical discrete exponential-family sufficiency**:
- Sample sum sufficiency for i.i.d. Bernoulli trials (`ProbabilityTheory.isSufficientStatistic_sum_bernoulli`) and generalized Rademacher $\pm 1$ trials (`ProbabilityTheory.isSufficientStatistic_sum_generalizedRademacher`).
- Category-count vector sufficiency for i.i.d. categorical trials on the standard simplex (`ProbabilityTheory.isSufficientStatistic_counts_categorical`).
- Necessary and sufficient injectivity criterion for scalar weighted sums of i.i.d. interior categorical trials (`ProbabilityTheory.isSufficientStatistic_weighted_categorical_iff`), together with a concrete non-sufficiency witness (`n = 2`, `I = Fin 3`, `w = ![-1, 0, 1]`) and a positive base-$(n + 1)$ scalar encoding witness (`ProbabilityTheory.isSufficientStatistic_base_encoding_categorical`).

**Main declarations**

- `ProbabilityTheory.IsSufficientStatistic`: sufficiency predicate via Markov kernels, with `ProbabilityTheory.isSufficientStatistic_def` and `ProbabilityTheory.isSufficientStatistic_iff`.
- `ProbabilityTheory.isSufficientStatistic_id`, `ProbabilityTheory.IsSufficientStatistic.comp_param`, `ProbabilityTheory.IsSufficientStatistic.comp_leftInverse`, `ProbabilityTheory.IsSufficientStatistic.comp_equiv`, `ProbabilityTheory.IsSufficientStatistic.comp_of_injectiveOn`, `ProbabilityTheory.IsSufficientStatistic.comp_of_injective`, `ProbabilityTheory.IsSufficientStatistic.map_sampleSpace_of_injectiveOn`: structural invariance under reparametrization, postcomposition, and pushforward.
- `ProbabilityTheory.isBlackwellSufficient_map_iff_isSufficientStatistic`, `ProbabilityTheory.IsSufficientStatistic.isBlackwellSufficient`, `ProbabilityTheory.IsSufficientStatistic.isBlackwellSufficient_top`: bridge to Blackwell sufficiency (`ProbabilityTheory.IsBlackwellSufficient`).
- `ProbabilityTheory.IsSufficientStatistic.cond_eq_of_mem_support`: parameter-invariance of conditional probabilities `(P θ)[A | T ⁻¹' {t}]` on support atoms of `T`.
- `ProbabilityTheory.isSufficientStatistic_of_factorization`: discrete Fisher–Neyman factorization theorem on countable spaces.
- `ProbabilityTheory.isSufficientStatistic_sum_bernoulli`, `ProbabilityTheory.isSufficientStatistic_sum_generalizedRademacher`, `ProbabilityTheory.isSufficientStatistic_sum_generalizedRademacher_Ioo`, `ProbabilityTheory.isSufficientStatistic_counts_categorical`, `ProbabilityTheory.isSufficientStatistic_weighted_categorical_iff`, `ProbabilityTheory.not_isSufficientStatistic_weighted_fin3_fin2`, `ProbabilityTheory.isSufficientStatistic_base_encoding_categorical`: canonical discrete exponential-family sufficiency theorems and concrete witnesses.

**Literature-linked results**

- *theorem, close match* — Equivalence with Blackwell sufficiency, discrete Fisher–Neyman factorization sufficiency, and sufficiency of canonical Bernoulli sum and categorical count statistics. (4 declarations; Halmos & Savage 1949; Lehmann & Casella 1998)

**Sources**: [Lehmann & Casella 1998](https://doi.org/10.1007/b98854), *Theory of Point Estimation*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Halmos & Savage 1949](https://doi.org/10.1214/aoms/1177730032), *Application of the Radon-Nikodym Theorem to the Theory of Sufficient Statistics*


### Completeness of Full-Rank Exponential Families and Lehmann–Scheffé Uniqueness

`PaperLib.Statistics.Sufficiency.GaussianCompleteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sufficiency/GaussianCompleteness.lean) · 10 public theorems · 1 definitions · 1,019 lines

Univariate and multivariate full-rank exponential-family completeness (via coordinate-by-coordinate Wick rotation from real moment-generating functions to Fourier characteristic functions), the three-parameter normal–chi-squared completeness specialization, the general complete-family predicate and Lehmann–Scheffé UMVUE theorems, and concrete positive and negative witnesses.

**Main declarations**

- `ProbabilityTheory.ae_eq_zero_of_integral_exp_mul_eq_zero`: univariate exponential-family completeness for any $\sigma$-finite measure on $\mathbb{R}$.
- `ProbabilityTheory.ae_eq_zero_of_integral_exp_sum_mul_eq_zero`: $k$-parameter full-rank exponential-family completeness for any $\sigma$-finite measure on $\mathrm{Fin}\,k \to \mathbb{R}$.
- `ProbabilityTheory.ae_eq_zero_of_normal_chiSq_integral_eq_zero`: three-parameter normal–chi-squared completeness on $\mathbb{R} \times \mathbb{R} \times \mathbb{R}$.
- `ProbabilityTheory.IsCompleteFamily`: completeness predicate for a family of measures, with `ProbabilityTheory.isCompleteFamily_iff`, `ProbabilityTheory.IsCompleteFamily.ae_eq_zero`, and `ProbabilityTheory.IsCompleteFamily.map_measurableEquiv`.
- `ProbabilityTheory.lehmann_scheffe_unique`: almost-everywhere uniqueness of unbiased estimators depending on a complete statistic.
- `ProbabilityTheory.lehmann_scheffe_umvue`: Lehmann–Scheffé UMVUE characterization combining completeness and sufficiency with Hilbert-space Rao–Blackwellization.
- `ProbabilityTheory.ae_eq_zero_of_normal_chiSq_cone_witness`: positive witness on a non-rectangular cone in $\mathbb{R}^3$.
- `ProbabilityTheory.not_isCompleteFamily_gaussianReal_zero`: negative witness showing the centered Gaussian scale family $\{N(0, \sigma^2) : \sigma > 0\}$ is not complete.

**Literature-linked results**

- *theorem, exact match* — Multivariate full-rank exponential-family completeness via Laplace–Fourier analytic continuation, normal–chi-squared completeness, and Lehmann–Scheffé UMVUE uniqueness and optimality. (4 declarations; Lehmann & Scheffé 2011; Lehmann & Romano 2005)

**Sources**: [Lehmann & Casella 1998](https://doi.org/10.1007/b98854), *Theory of Point Estimation*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Lehmann & Scheffé 2011](https://doi.org/10.1007/978-1-4614-1412-4_23), *Completeness, Similar Regions, and Unbiased Estimation-Part I*


### Parametric Identifiability, Group Invariance, and Maximal Invariants

`PaperLib.Statistics.Sufficiency.GroupInvariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sufficiency/GroupInvariance.lean) · 74 public theorems · 22 definitions · 1,072 lines

Flags: 1 formalization caveat

Foundational framework for parametric identifiability, generic (almost-everywhere) identifiability, moment-based identifiability bridges, group-invariant statistics and maximal invariants, and the subspace location-scale and location (shift) groups acting on linear-model sample spaces.

**Main declarations**

- `Statistics.IsIdentifiedAt`, `Statistics.IsIdentifiedOn`, `Statistics.IsGenericallyIdentifiedOn`: pointwise, uniform, and almost-everywhere parametric identifiability on a parameter set `Θ_I`.
- `Statistics.IsIdentifiedFromMomentAt`, `Statistics.IsIdentifiedFromMomentOn`, `Statistics.IsGenericallyIdentifiedFromMomentOn`, `Statistics.IsIdentifiedAt.of_isIdentifiedFromMomentAt`, `Statistics.IsIdentifiedOn.of_isIdentifiedFromMomentOn`, `Statistics.IsGenericallyIdentifiedOn.of_isGenericallyIdentifiedFromMomentOn`: identifiability from a moment or functional mapping `m : Θ → M` and transfer to the full sampling family `P : Θ → Measure Y`.
- `Statistics.IsGroupInvariantStatistic`, `Statistics.IsMaximalInvariant`, `Statistics.IsMaximalInvariant.orbit_eq_iff`, `Statistics.IsMaximalInvariant.exists_factor_of_isGroupInvariantStatistic`, `Statistics.IsMaximalInvariant.exists_measurable_factor_of_section`: group-invariant statistics, maximal invariants, orbit equivalence, and factorization of every invariant statistic through a maximal invariant.
- `Statistics.IsGroupInvariantModel`, `Statistics.IsGroupInvariantExpectation`, `Statistics.not_isIdentifiedFrom_invariantStatistic_of_maximalInvariant_law_eq`, `Statistics.not_isIdentifiedFrom_invariantStatistic_of_section`: group invariance of parametric models and expectations, and non-identifiability from invariant statistics whenever two distinct parameters induce the same distribution of a maximal invariant.
- `Statistics.SubspaceLocationScale`, `Statistics.SubspaceShift`, `Statistics.toSubspaceLocationScale`, `Statistics.toSubspaceLocationScale_injective`, `Statistics.locationScaleAction`, `Statistics.shiftAction`, `Statistics.DesignSpace`, `Statistics.locationScaleMeasEquiv`, `Statistics.shiftMeasEquiv`, `Statistics.normalizedAnnihilator`, `Statistics.isMaximalInvariant_annihilator_shift`, `Statistics.isMaximalInvariant_normalized_annihilator_locationScale`, `Statistics.exists_maximalInvariant_annihilator_of_injective`: the subspace location-scale group $\mathcal{G}_X$ and location subgroup $\mathcal{G}_X^1$, their measurable actions on $\mathbb{R}^{\iota}$, and maximal invariants $C y$ and $\|C y\|_2^{-1} C y$ for any annihilator matrix $C$ with $C X = 0$ and $\ker(C) \subseteq \mathrm{ran}(X)$.
- `Statistics.isMaximalInvariant_finThreeTwo_annihilator_shift`, `Statistics.isMaximalInvariant_finThreeTwo_normalizedAnnihilator`, `Statistics.finThreeTwo_invariantStatistic_not_identified_witness`: concrete non-degenerate $\mathrm{Fin}\,3 \times \mathrm{Fin}\,2$ linear-regression witnesses.

**Literature-linked results**

- *theorem, close match* — Universal factorization of group-invariant statistics through maximal invariants, non-identifiability across equal maximal-invariant laws, and maximal invariance of linear-model residual annihilators. (4 declarations; Lehmann & Romano 2005; Eaton 1989)

**Sources**: [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Eaton 1989](https://openalex.org/W1595105216), *Group Invariance Applications in Statistics*


### Sufficiency, Halmos–Savage Dominance, Fisher–Neyman Factorization, and Minimal Sufficiency

`PaperLib.Statistics.Sufficiency.HalmosSavage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sufficiency/HalmosSavage.lean) · 53 public theorems · 9 definitions · 1,229 lines

Measure-theoretic statistical sufficiency and minimal sufficiency for dominated probability families under standard Lean axioms.

**Main declarations**

- **Core predicates**: `ProbabilityTheory.IsSufficientSigma`, `ProbabilityTheory.IsCondExpSufficient`, `ProbabilityTheory.IsMinimalSufficientSigma`, `ProbabilityTheory.IsMinimalCondExpSufficient`, `ProbabilityTheory.LikelihoodProportionalOn`, `ProbabilityTheory.LikelihoodProportional`.
- **Halmos–Savage dominance**: `ProbabilityTheory.exists_countable_dominating_probMeasure`.
- **Fisher–Neyman factorization**: `ProbabilityTheory.isSufficientSigma_of_withDensity_measurable`, `ProbabilityTheory.isSufficientSigma_of_factorization_ennreal`, `ProbabilityTheory.isCondExpSufficient_of_factorization_ennreal`, `ProbabilityTheory.isSufficientSigma_of_factorization`, `ProbabilityTheory.isCondExpSufficient_of_factorization`, `ProbabilityTheory.rnDeriv_ae_eq_condExp_of_isSufficientSigma`, `ProbabilityTheory.exists_factorization_of_isSufficientSigma`, `ProbabilityTheory.exists_factorization_of_isCondExpSufficient`, `ProbabilityTheory.isSufficientSigma_iff_factorization`, `ProbabilityTheory.isCondExpSufficient_iff_factorization`, `ProbabilityTheory.IsSufficientSigma.mono_of_dominated`, `ProbabilityTheory.IsCondExpSufficient.of_comp_dominated`.
- **Minimal sufficiency**: `ProbabilityTheory.isMinimalCondExpSufficient_of_countable_likelihood_ratio`, `ProbabilityTheory.isMinimalCondExpSufficient_of_likelihood_ratio_countable`, `ProbabilityTheory.isMinimalCondExpSufficient_of_likelihood_ratio_separable`, `ProbabilityTheory.isMinimalCondExpSufficient_of_likelihood_ratio_count`, `ProbabilityTheory.isMinimalSufficientSigma_of_exists_measurable_factor`.
- **Bernoulli witnesses**: `ProbabilityTheory.bernoulliTwo_sum_isCondExpSufficient`, `ProbabilityTheory.bernoulliTwo_sum_isMinimalCondExpSufficient`, `ProbabilityTheory.bernoulliTwo_const_not_isCondExpSufficient`.

**Literature-linked results**

- *theorem, exact match* — Halmos–Savage (1949) countable dominating probability measure lemma, measure-theoretic Fisher–Neyman factorization equivalence, and likelihood-ratio minimal sufficiency criteria. (4 declarations; Halmos & Savage 1949; Bahadur 1954; Lehmann & Casella 1998)

**Sources**: [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Lehmann & Casella 1998](https://doi.org/10.1007/b98854), *Theory of Point Estimation*; [Halmos & Savage 1949](https://doi.org/10.1214/aoms/1177730032), *Application of the Radon-Nikodym Theorem to the Theory of Sufficient Statistics*; [Bahadur 1954](https://doi.org/10.1214/aoms/1177728715), *Sufficiency and Statistical Decision Functions*


### Unbiased Estimation, Neyman–Fisher Density Factorization, and the Lehmann–Scheffé Theorem

`PaperLib.Statistics.Sufficiency.LehmannScheffe` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sufficiency/LehmannScheffe.lean) · 65 public theorems · 5 definitions · 997 lines

Estimator-level theory of unbiasedness, $U$-estimability, and uniformly minimum variance unbiased estimators (UMVUEs), Neyman–Fisher conditional-expectation sufficiency from factorized densities, penalized / maximum a posteriori log-likelihood reduction through sufficient statistics, the Rao–Blackwell and Lehmann–Scheffé UMVUE existence and uniqueness theorems, and Gaussian location and scale non-vacuity and sharpness witnesses. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `ProbabilityTheory.IsUnbiasedEstimator`: unbiasedness of an estimator `δ : Ω → ℝ` for a parametric functional `f : Θ → ℝ` under a family of measures `P : Θ → Measure Ω`.
- `ProbabilityTheory.IsUEstimable`: second-moment $U$-estimability of `f : Θ → ℝ` under `P`.
- `ProbabilityTheory.IsUMVUE`: uniformly minimum variance unbiased estimator of `f` under `P`.
- `ProbabilityTheory.HasFactorizedDensity`: Neyman–Fisher density factorization `P θ = μ.withDensity (fun ω ↦ g θ (T ω) * k ω)` through a statistic `T : Ω → S`.
- `ProbabilityTheory.IsStatisticSufficientFor`: conditional-expectation sufficiency of `T` for square-integrable observables under `P`.

**Main results**

- `ProbabilityTheory.isUMVUE_iff_mse_le`, `ProbabilityTheory.IsUMVUE.ae_eq_of_isUMVUE`: mean-squared-error characterization of UMVUEs and almost-everywhere uniqueness via the $L^2$ parallelogram identity.
- `ProbabilityTheory.condExp_withDensity_comp_ae_eq`, `ProbabilityTheory.condExp_eq_comp_of_hasFactorizedDensity`, `ProbabilityTheory.isStatisticSufficientFor_of_hasFactorizedDensity`, `ProbabilityTheory.isStatisticSufficientFor_of_hasFactorizedDensity_ofReal`: conditional expectation invariance under $\sigma(T)$-measurable reweighting and the Neyman–Fisher factorization sufficiency theorem on arbitrary base measures.
- `ProbabilityTheory.isMaxOn_add_prior_iff_of_logLikelihood_decomp`, `ProbabilityTheory.argmaxSet_eq_of_logLikelihood_decomp`, `ProbabilityTheory.isMaxOn_log_add_prior_iff_of_density_factorization`, `ProbabilityTheory.argmaxSet_log_add_prior_eq_of_density_factorization`: penalized log-likelihood and maximum a posteriori (MAP) maximizer reduction through factorized densities.
- `ProbabilityTheory.rao_blackwell_of_isStatisticSufficientFor`, `ProbabilityTheory.ae_eq_of_complete_unbiased_comp`, `ProbabilityTheory.isUMVUE_of_complete_sufficient_unbiased`, `ProbabilityTheory.variance_eq_iff_ae_eq_of_complete_sufficient_unbiased`, `ProbabilityTheory.exists_isUMVUE_of_complete_sufficient`, `ProbabilityTheory.exists_isUMVUE_iff_isUEstimable_of_complete_sufficient`: Rao–Blackwell variance reduction and the Lehmann–Scheffé UMVUE characterization and existence theorems.
- `ProbabilityTheory.isCompleteFamily_gaussianReal_loc`, `ProbabilityTheory.isUMVUE_id_gaussianReal_loc`, `ProbabilityTheory.isUMVUE_sq_sub_var_gaussianReal_loc`, `ProbabilityTheory.exists_unbiased_comp_not_ae_eq_gaussianReal_zero`, `ProbabilityTheory.not_isUMVUE_id_gaussianReal_zero`: Gaussian location UMVUEs and centered Gaussian scale sharpness counterexamples.

**Literature-linked results**

- *theorem, exact match* — Neyman–Fisher density factorization sufficiency, Rao–Blackwell conditional-expectation variance reduction, and the Lehmann–Scheffé UMVUE uniqueness and existence equivalence. (4 declarations; Lehmann & Scheffé 2011; Lehmann & Casella 1998)

**Sources**: [Lehmann & Casella 1998](https://doi.org/10.1007/b98854), *Theory of Point Estimation*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [Lehmann & Scheffé 2011](https://doi.org/10.1007/978-1-4614-1412-4_23), *Completeness, Similar Regions, and Unbiased Estimation-Part I*


### Measure-Theoretic Sufficiency and the Neyman–Fisher Factorization Theorem

`PaperLib.Statistics.Sufficiency.NeymanFisher` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sufficiency/NeymanFisher.lean) · 29 public theorems · 2 definitions · 1,420 lines

Measure-theoretic sufficiency for sub-$\sigma$-algebras (`ProbabilityTheory.IsSufficientSigmaAlgebra`) and measurable statistics (`ProbabilityTheory.IsCondExpSufficientStatistic`), equivalence with parameter-free conditional expectations of bounded measurable functions, composition invariance, the unconditional Neyman–Fisher factorization theorem (proved under standard Lean axioms via Lebesgue conditional expectation against a dominating $\sigma$-finite density measure and Halmos–Savage countable mixture exhaustion, together with the dominated converse), maximum-likelihood factorization invariance, and positive and negative witnesses on canonical Gaussian families.

**Main declarations**

- `ProbabilityTheory.IsSufficientSigmaAlgebra`: sufficiency of a sub-$\sigma$-algebra $m \le m_0$ for a family of measures $P : \Theta \to \mathrm{Measure}\,\Omega$, with `ProbabilityTheory.isSufficientSigmaAlgebra_def`, `ProbabilityTheory.isSufficientSigmaAlgebra_iff`, `ProbabilityTheory.IsSufficientSigmaAlgebra.le`, `ProbabilityTheory.IsSufficientSigmaAlgebra.condExp_indicator`, `ProbabilityTheory.isSufficientSigmaAlgebra_congr`, `ProbabilityTheory.IsSufficientSigmaAlgebra.condExp_bounded`, and `ProbabilityTheory.isSufficientSigmaAlgebra_iff_bounded`.
- `ProbabilityTheory.IsCondExpSufficientStatistic`: sufficiency of a measurable statistic $T : \Omega \to S$ via its generated sub-$\sigma$-algebra `MeasurableSpace.comap T mS`, with `ProbabilityTheory.isCondExpSufficientStatistic_def`, `ProbabilityTheory.isCondExpSufficientStatistic_iff`, `ProbabilityTheory.IsCondExpSufficientStatistic.measurable`, `ProbabilityTheory.IsCondExpSufficientStatistic.isSufficientSigmaAlgebra`, `ProbabilityTheory.IsCondExpSufficientStatistic.exists_measurable_condExp_indicator`, `ProbabilityTheory.IsCondExpSufficientStatistic.exists_measurable_condExp_bounded`, `ProbabilityTheory.IsCondExpSufficientStatistic.comp`, `ProbabilityTheory.IsCondExpSufficientStatistic.comp_of_leftInverse`, `ProbabilityTheory.IsCondExpSufficientStatistic.comp_measurableEmbedding`, `ProbabilityTheory.IsCondExpSufficientStatistic.comp_measurableEquiv`, and `ProbabilityTheory.isCondExpSufficientStatistic_id`.
- `ProbabilityTheory.IsCondExpSufficientStatistic.of_withDensity_comp`, `ProbabilityTheory.neyman_fisher_factorization_ennreal`, `ProbabilityTheory.neyman_fisher_factorization`, `ProbabilityTheory.exists_withDensity_factorization_of_isCondExpSufficientStatistic`, and `ProbabilityTheory.neyman_fisher_factorization_iff`: Neyman–Fisher factorization theorem and its dominated converse.
- `ProbabilityTheory.mle_factorization_invariance` and `ProbabilityTheory.mle_factorization_invariance_ennreal`: invariance of maximum-likelihood maximizers under Neyman–Fisher density factorization.
- `ProbabilityTheory.isCondExpSufficientStatistic_gaussianReal_id`, `ProbabilityTheory.isCondExpSufficientStatistic_sampleMean_pi_gaussianReal`, `ProbabilityTheory.not_isCondExpSufficientStatistic_const_gaussianReal`, and `ProbabilityTheory.gaussianReal_pi_mle_iff_eq_sampleMean`: positive and negative witnesses on canonical Gaussian location families.

**Literature-linked results**

- *theorem, exact match* — Measure-theoretic Neyman–Fisher Radon–Nikodym factorization theorem, maximum-likelihood invariance under density factorization, and Gaussian sample-mean sufficiency. (4 declarations; Halmos & Savage 1949; Lehmann & Casella 1998)

**Sources**: [Lehmann & Casella 1998](https://doi.org/10.1007/b98854), *Theory of Point Estimation*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Halmos & Savage 1949](https://doi.org/10.1214/aoms/1177730032), *Application of the Radon-Nikodym Theorem to the Theory of Sufficient Statistics*


### Normal Characterization by Independence of Sample Mean and Residual Vector

`PaperLib.Statistics.Sufficiency.SampleMeanGaussian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sufficiency/SampleMeanGaussian.lean) · 12 public theorems · 0 definitions · 881 lines

Finite-second-moment Kac–Bernstein–Kagan–Linnik–Rao characterization of univariate normal laws via stochastic independence of the empirical sample mean `ProbabilityTheory.sampleMean` and the centered residual vector `ProbabilityTheory.centerVec`, proved under standard Lean axioms.

**Main results**

- `PaperLib.ProbabilityTheory.hasDerivAt_charFun_of_integrable`, `PaperLib.ProbabilityTheory.hasDerivAt_deriv_charFun_of_memLp_two`: first and second derivatives of the characteristic function `MeasureTheory.charFun` of a finite real Borel measure under first- and second-moment integrability.
- `PaperLib.ProbabilityTheory.charFun_eq_gaussian_of_add_sub_eq`, `PaperLib.ProbabilityTheory.eq_gaussianReal_of_charFun_add_sub_eq`: solution of the centered characteristic-function functional equation `φ(s + u) φ(s - u) φ(s)^m = φ(s)^(m + 2) φ(u) φ(-u)` under finite second moment and identification of the underlying probability measure with `gaussianReal`.
- `PaperLib.ProbabilityTheory.indepFun_cramerWold_centerVec_of_centered`: shift-invariant transfer of independence from a shifted vector `ω ↦ (i ↦ X i ω - ν)` to `centerVec`.
- `PaperLib.ProbabilityTheory.indepFun_sampleMean_centerVec_pi_gaussianReal`, `PaperLib.ProbabilityTheory.indepFun_sampleMean_centerVec_of_iIndepFun_gaussianReal`: independence of `sampleMean` and `centerVec` for arbitrary finite-sample i.i.d. `gaussianReal` families (including degenerate zero variance).
- `PaperLib.ProbabilityTheory.indepFun_sampleMean_centerVec_iff_hasLaw_gaussianReal`: for `2 ≤ n` and i.i.d. square-integrable real random variables `X : Fin n → Ω → ℝ`, independence of `sampleMean` and `centerVec` holds if and only if each `X i` has law `gaussianReal (∫ X₀) (Var[X₀])`.
- `PaperLib.ProbabilityTheory.indepFun_sampleMean_centerVec_stdGaussian_fin_two`, `PaperLib.ProbabilityTheory.indepFun_sampleMean_centerVec_rademacher_fin_one`, `PaperLib.ProbabilityTheory.not_exists_hasLaw_gaussianReal_rademacher_fin_one`, `PaperLib.ProbabilityTheory.exists_fin_one_indepFun_sampleMean_centerVec_not_gaussianReal`: positive `n = 2` Gaussian witness and `n = 1` Rademacher sharpness counterexample.

**Literature-linked results**

- *theorem, close match* — Kac–Bernstein–Kagan–Linnik–Rao characterization of univariate normal distributions by stochastic independence of the sample mean and centered residual vector for n >= 2. (3 declarations; Kac 1939)

**Sources**: [Lehmann & Casella 1998](https://doi.org/10.1007/b98854), *Theory of Point Estimation*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Kac 1939](https://doi.org/10.2307/2371328), *On a Characterization of the Normal Distribution*


### Ancillarity, Two-Measure Sufficiency, Basu's Theorem, and Neyman–Pearson Optimality

`PaperLib.Statistics.Sufficiency.TwoMeasureSufficiency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sufficiency/TwoMeasureSufficiency.lean) · 38 public theorems · 3 definitions · 1,029 lines

Develops the measure-theoretic foundations of ancillary statistics, two-measure sufficiency in the sense of Halmos–Savage and Bahadur, Basu's independence theorems (both in two-measure density factorization form and in parametric complete-sufficient family form, together with the Gaussian location-family residual specialization), and general-density Neyman–Pearson threshold optimality on top of `PaperLib.Probability.Decision.NeymanPearson`, `PaperLib.Statistics.Clustering.Standardization`, and `PaperLib.Statistics.Sufficiency.GaussianCompleteness`. All results are proved under standard Lean axioms.

**Main declarations**

- Ancillarity and two-measure sufficiency: `ProbabilityTheory.IsAncillaryStat` (with `isAncillaryStat_def`, `isAncillaryStat_iff`, `IsAncillaryStat.refl`, `IsAncillaryStat.symm`, `IsAncillaryStat.trans`, `IsAncillaryStat.comp`, `isAncillaryStat_of_hasLaw`, `IsAncillaryStat.hasLaw_iff`, `IsAncillaryStat.indepFun_iff`), `ProbabilityTheory.IsTwoMeasureSufficient` (with `isTwoMeasureSufficient_def`, `isTwoMeasureSufficient_iff`, `IsTwoMeasureSufficient.map_absolutelyContinuous`, `IsTwoMeasureSufficient.absolutelyContinuous`, `isTwoMeasureSufficient_of_withDensity_comp`, `exists_withDensity_comp_of_isTwoMeasureSufficient`, `IsTwoMeasureSufficient.of_comp`).
- Basu's independence theorems: `ProbabilityTheory.map_prod_eq_prod_of_withDensity_comp_of_indepFun`, `ProbabilityTheory.isAncillaryStat_of_withDensity_comp_of_indepFun`, `ProbabilityTheory.indepFun_of_withDensity_comp_of_indepFun`, `ProbabilityTheory.isAncillaryStat_of_isTwoMeasureSufficient_of_indepFun`, `ProbabilityTheory.indepFun_of_isTwoMeasureSufficient_of_indepFun`, `ProbabilityTheory.basu_indepFun`, `ProbabilityTheory.basu_indepFun_of_bdd`.
- Gaussian location-family residual ancillarity and Basu independence: `ProbabilityTheory.indepFun_sub_sampleMean_sampleMean_pi_gaussianReal`, `ProbabilityTheory.hasLaw_sub_sampleMean_eq_zero_mean_pi_gaussianReal`, `ProbabilityTheory.isAncillaryStat_sub_sampleMean_pi_gaussianReal`, `ProbabilityTheory.indepFun_sub_sampleMean_sampleMean_of_iIndepFun`, `ProbabilityTheory.hasLaw_sub_sampleMean_eq_zero_mean_of_iIndepFun`.
- General-density Neyman–Pearson optimality: `ProbabilityTheory.sub_mul_indicator_gt_sub_nonneg`, `ProbabilityTheory.sub_mul_indicator_ge_sub_nonneg`, `ProbabilityTheory.isMostPowerfulTest_statThresholdTest_of_withDensity`, `ProbabilityTheory.isMostPowerfulTest_indicator_Ioi_of_withDensity`, `ProbabilityTheory.isMostPowerfulTest_indicator_Ici_of_withDensity`, `ProbabilityTheory.withDensity_eq_withDensity_div`, `ProbabilityTheory.isMostPowerfulTest_statThresholdTest_div_of_withDensity`.
- Concrete nontrivial witnesses: `ProbabilityTheory.exists_isTwoMeasureSufficient_not_ancillary_bool`, `ProbabilityTheory.exists_not_isTwoMeasureSufficient_prod_bool`, `ProbabilityTheory.exists_isTwoMeasureSufficient_not_ancillary_gaussian`.

**Literature-linked results**

- *theorem, close match* — Two-measure density factorization, Basu's independence theorem, Gaussian residual independence, and Neyman–Pearson optimality of sufficient-statistic likelihood-ratio threshold tests. (4 declarations; Basu 2010; Lehmann & Romano 2005; Halmos & Savage 1949)

**Sources**: [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Lehmann & Casella 1998](https://doi.org/10.1007/b98854), *Theory of Point Estimation*; [Halmos & Savage 1949](https://doi.org/10.1214/aoms/1177730032), *Application of the Radon-Nikodym Theorem to the Theory of Sufficient Statistics*; [Bahadur 1954](https://doi.org/10.1214/aoms/1177728715), *Sufficiency and Statistical Decision Functions*; [Basu 2010](https://doi.org/10.1007/978-1-4419-5825-9_14), *On Statistics Independent of a Complete Sufficient Statistic*


