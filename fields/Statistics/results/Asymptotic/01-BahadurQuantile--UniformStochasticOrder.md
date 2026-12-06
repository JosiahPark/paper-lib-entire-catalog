# Asymptotic — BahadurQuantile – UniformStochasticOrder

Area `PaperLib.Statistics.Asymptotic` of DeepMind's PaperLib: 99 modules, 2,321 public theorems, 406 definitions. This file is part 1 of 2 (90 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BahadurQuantile/Basic` | 31 | Local Quantile Regularity, Sample Quantiles, and Concentration Preliminaries |
| `BahadurQuantile/Normality` | 10 | Bahadur Sample-Quantile Corollaries, Multivariate CLT, and Sharpness Counterexample |
| `BahadurQuantile/Representation` | 1 | Bahadur (1966) Strong Representation Theorem for Sample Quantiles |
| `CaratheodoryUSLLN` | 4 | Vector-Valued Dominated Carathéodory Uniform Strong Law of Large Numbers |
| `CompositeWilks` | 56 | Composite Wilks Likelihood-Ratio Theorem and Schur-Complement Profile Information |
| `ConcomitantLStatistic` | 16 | Linear Functions of Concomitants of Order Statistics and Sandström's CLT |
| `ConcomitantProjection` | 20 | Hoeffding–Sandström Projection and Conditional Residual Orthogonality |
| `ConcomitantVariance` | 7 | Influence Function and Asymptotic Variance Equivalence for Concomitant L-Statistics |
| `Contiguity/Basic` | 25 | Contiguity of Measure Sequences: Definitions, Characterizations, and Tightness Transfer |
| `Contiguity/LeCamFirst` | 11 | Le Cam's First Lemma and Gaussian Shift Separation Witnesses |
| `Contiguity/LeCamThird` | 7 | Le Cam's Third Lemma and Multivariate Gaussian Mean Shift |
| `Contiguity/Remote` | 39 | Remote Contiguity and Rescaled Likelihood-Ratio Tightness |
| `ContingencyQuadForm` | 3 | Contingency-Table Pearson Quadratic Form and Cubic Mutual-Information Expansion |
| `ContingencyWilks` | 6 | Wilks' Theorem and Chi-Squared Calibration for Finite Contingency Tables |
| `ConvexArgmin` | 22 | Hjort–Pollard Convex Argmin Perturbation and Asymptotic Normality |
| `CrossFitSample` | 34 | Cross-Fit Sample Partitions, Out-of-Fold $\sigma$-Algebras, and Conditional Expectations |
| `DegenerateUStatistic` | 9 | Degenerate Order-2 $U$-Statistics, Hilbert–Schmidt Spectral Expansion, and Weak Limits |
| `DeltaMethod` | 10 | Multivariate Delta Method, Slutsky Perturbations, and Tightness in Normed Spaces |
| `DeltaMethodBias` | 33 | Second-Order Delta-Method Bias, Bias Correction, and Jensen Upward Bias |
| `EmpiricalCharFun` | 68 | Empirical Characteristic Functions, Weighted GMM Efficiency, and Cramér–Rao Dominance |
| `EmpiricalLikelihood` | 41 | One-Dimensional Empirical Likelihood and Wilks' Theorem |
| `EmpiricalLikelihood/Asymptotic` | 21 | Triangular-Array Wilks Asymptotics for Empirical, Adjusted, and Transformed Empirical Likelihood |
| `EmpiricalLikelihood/Basic` | 53 | Profile Empirical Likelihood, Adjusted Empirical Likelihood, and Transformed Empirical Likelihood |
| `EmpiricalLikelihood/Lorenz` | 32 | Gastwirth Lorenz Curves, Empirical Estimators, and Truncated-Mean Bahadur Asymptotics |
| `FiducialAsymptotics` | 2 | Multivariate Differentiability in Quadratic Mean |
| `FiducialConditions` | 15 | Domain-Scoped i.i.d. Fiducial Bernstein–von Mises Conditions |
| `FrechetAntimean` | 43 | Fréchet Antimean Consistency and Extrinsic Focal Projections |
| `GaussianConfidence` | 23 | Finite-Sample Kolmogorov Gaussian Perturbation Bounds and Confidence Intervals |
| `GaussianMixtureEM` | 30 | Symmetric Two-Component Isotropic Gaussian Mixtures, EM Dynamics, and $W_1$ Coupling Bounds |
| `HajekConvolution/Basic` | 8 | Foundations for the Hájek–Le Cam Convolution Theorem |
| `HajekConvolution/BowlShaped` | 21 | Bowl-Shaped Loss Functions, Ball Regularity, and Gaussian Convolution Trace Bounds |
| `HajekConvolution/Convolution` | 2 | The Hájek–Le Cam Convolution Theorem |
| `HajekConvolution/Efficiency` | 5 | Hájek–Le Cam Covariance Bounds, Efficiency Characterizations, and Witnesses |
| `HajekConvolution/LocalMinimax` | 10 | The Le Cam–Hájek Local Asymptotic Minimax Theorem |
| `HajekConvolution/MinimaxApproximation` | 26 | Lipschitz Bowl Approximations, Gaussian Prior Tilting, and Cube Partitioning |
| `HessianMEstimator` | 21 | Euclidean Hessian Calculus, Bahadur Representation, and Extremum-Estimator Normality |
| `HigherOrderBias/BiasExpansion` | 8 | Vitali Convergence, Higher-Order Bias Expansion, and Two-Dimensional Witness |
| `HigherOrderBias/CoxSnell` | 41 | Cox--Snell Cumulants and Post-Inversion Score-Difference Expansion |
| `HigherOrderBias/PenalizedMEstimator` | 16 | Penalized $M$- and $Z$-Estimators: Existence, Consistency, Bahadur Linearization, and Normality |
| `HigherOrderLikelihood` | 33 | Block Observed Information, Determinant-Area Invariance, and Saddlepoint Curvature |
| `HoeffdingDecomposition` | 43 | Higher-Order Hoeffding Decomposition and Exact $U$-Statistic Variance Formula |
| `JackknifeEmpiricalLikelihood` | 21 | Jackknife Empirical Likelihood and Wilks' Theorem for $U$-Statistics |
| `JackknifeUStatistic` | 23 | Jackknife Theory and Pseudo-Value Asymptotics for $U$-Statistics |
| `LeCamDistance` | 33 | Le Cam Deficiency and Le Cam Distance Between Statistical Experiments |
| `LocalAsymptoticNormality` | 29 | Local Asymptotic Normality, Mutual Contiguity, and Shifted Central Score Law |
| `LpStochasticOrder` | 46 | `L^p` Stochastic Order, High-Probability Localization, and Markov Bridges |
| `LugannaniRice` | 20 | Barndorff–Nielsen's Modified Signed Likelihood Root and the Lugannani–Rice Formula |
| `MEstimator` | 34 | Consistency, Argmax Rates, and Bahadur Linearization of $M$- and $Z$-Estimators |
| `MartingaleArgmin/Basic` | 6 | Deterministic Quadratic Perturbation and First-Order Remainder Moduli |
| `MartingaleArgmin/Chaining` | 13 | Predictable Truncation, Lenglart Control, and Freedman Dyadic Chaining |
| `MartingaleArgmin/Normality` | 5 | $\sqrt{n}$-Tightness, Bahadur Representation, and Asymptotic Normality |
| `MartingaleLAN/Expansion` | 6 | Martingale Quadratic Expansion of Log-Likelihood Ratios (Hallin–van den Akker–Werker) |
| `MartingaleLAN/Lenglart` | 6 | Lenglart Predictable Domination and Quadratic Variation Stabilization |
| `MaximumLikelihood/Basic` | 37 | Parametric Log-Likelihood, Score, Fisher Matrix, and Cramér–Lehmann Regularity |
| `MaximumLikelihood/Consistency` | 8 | Strong Consistency of Local Maximum Likelihood Estimators and Gaussian Witnesses |
| `MaximumLikelihood/Normality` | 12 | Score CLT, Bahadur Expansion, Quadratic LLR Expansion, and MLE Asymptotic Normality |
| `MinimaxLowerBounds` | 35 | Minimax Risk Lower Bounds: Le Cam, Fano, and Assouad |
| `MixtureEMContraction` | 2 | Local Finite-Sample EM Contraction for Symmetric Two-Component Gaussian Mixtures |
| `MixtureEMGram` | 5 | Uniform Sparse Gram Bounds and Local EM Contraction for Gaussian Mixtures |
| `MixtureEMScore` | 6 | Sub-Gaussian Score Concentration for Symmetric Two-Component Gaussian Mixture EM |
| `MultivariateSalicru` | 32 | Multivariate Salicrú Divergence Tests, Independent Two-Sample Differences, and Confidence Duality |
| `OneSidedLAN` | 10 | One-Sided Linear-Density LAN Without Upper Boundedness |
| `OuterProbability` | 22 | Convergence in Outer Probability and Stochastic Order Notation |
| `OuterStochasticOrder` | 15 | Outer Stochastic Order Calculus, Moment Criteria, and Exponential Tail Bounds |
| `PerturbedZero` | 17 | Perturbed-Zero Existence, Uniqueness, and Linearization for $C^1$ Estimating Equations |
| `PitmanEfficiency` | 39 | Linear-Density LAN, Local Limiting Power, LAN Power Bound, and Pitman Efficiency |
| `RandomStochasticOrder` | 55 | Asymptotic Stochastic Order ($O_p$ and $o_p$) with Random Rates and Event Restriction |
| `RelativeEfficiency` | 26 | Asymptotic Normality and Asymptotic Relative Efficiency of Estimators |
| `RiemannianMEstimator` | 40 | Compact × Convex Strong Consistency and Riemannian Normal-Coordinate Huber Sandwich CLT |
| `SalicruTest` | 34 | Salicrú Two-Sample Divergence Tests, Quadratic-Remainder Chi-Squared Asymptotics, and Duality |
| `SemialgebraicParameter` | 77 | Semialgebraic Parameter Spaces, Zariski Boundaries, and Chernoff Regularity |
| `SingularQuadForm` | 17 | Singular Gaussian Quadratic Forms and Asymptotic Moore–Penrose Wald Theory |
| `StochasticEquicontinuity` | 16 | Stochastic Equicontinuity, Uniform Convergence in Probability, and Extremum Estimator Consistency |
| `StochasticEquicontinuityExt` | 30 | Stochastic Equicontinuity and Uniform Convergence for Extremum Estimators |
| `StochasticLandau` | 60 | Stochastic Landau Calculus (`o_p` and `O_p`) |
| `StochasticOrder` | 48 | Filter-Indexed Stochastic Order Calculus |
| `StochasticOrderMoments` | 9 | Moment Bridges, Bounded Convergence, and Localization for Stochastic Orders |
| `TwoSample/Asymptotics` | 1 | Two-Sample $U$-Statistics: Fixed-Ratio Central Limit Theorem |
| `TwoSample/Basic` | 40 | Two-Sample $U$-Statistics: Hoeffding Decomposition and ANOVA Identity |
| `TwoSample/Cairoli` | 6 | Two-Sample $U$-Statistics: $L^2$ Remainder and Cairoli Doob Maximal Inequality |
| `UStatistic` | 39 | Hoeffding $U$-Statistic Hájek Projection and Asymptotic Normality |
| `UStatisticConcentration` | 36 | McDiarmid Concentration and Asymptotic Stochastic Boundedness for Ordered $U$-Statistics |
| `UStatisticDecoupling` | 22 | de la Peña's Convex Decoupling Inequality for $U$-Statistics |
| `UStatisticLaplace` | 16 | Decoupled Multi-Sample Laplace Inequality and $U$-Statistic Cumulant Bounds |
| `UStatisticLaw` | 22 | Korolyuk–Borovskich Strong Law of Large Numbers for $U$-Statistics |
| `UStatisticMoment` | 50 | Empirical Increasing-Tuple $U$-Statistics, Sparse Variance, and Fourth Central Moments |
| `UStatisticSLLN` | 6 | Strong Law of Large Numbers and Finite-Prefix Perturbation for $U$-Statistics |
| `UStatisticWLLN` | 6 | Weak Law of Large Numbers for $U$-Statistics |
| `UniformSLLN` | 36 | Uniform Strong Law of Large Numbers and Strong Consistency of $M$-Estimators |
| `UniformStochasticOrder` | 47 | Uniform Stochastic Order, Weak Convergence, Equicontinuity, and Integrability |

### Local Quantile Regularity, Sample Quantiles, and Concentration Preliminaries

`PaperLib.Statistics.Asymptotic.BahadurQuantile.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/BahadurQuantile/Basic.lean) · 31 public theorems · 4 definitions · 952 lines

Flags: 2 formalization caveats

This module defines local `C²` quantile regularity (`ProbabilityTheory.IsSmoothAtQuantile`), sample quantiles via `TauCeti.orderStatistic` (`ProbabilityTheory.sampleQuantile`), upper exceedance counts (`ProbabilityTheory.upperExceedCount`), and proves the Step 1 Hoeffding rate and Step 2 grid empirical-oscillation prerequisites for Bahadur's (1966) strong representation theorem (`PaperLib.Statistics.Asymptotic.BahadurQuantile.Representation`).

**Main declarations**

- `ProbabilityTheory.IsSmoothAtQuantile` — local `C²` regularity of `cdf μ` with positive derivative in an open neighborhood of `μ.quantile p` (`p ∈ Set.Ioo 0 1`).
- `ProbabilityTheory.IsSmoothAtQuantile.cdf_quantile`, `ProbabilityTheory.IsSmoothAtQuantile.hasDerivAt_cdf_quantile`, `ProbabilityTheory.IsSmoothAtQuantile.deriv_cdf_quantile_pos`, `ProbabilityTheory.IsSmoothAtQuantile.strictMonoOn_cdf`, `ProbabilityTheory.IsSmoothAtQuantile.continuousOn_cdf`, `ProbabilityTheory.IsSmoothAtQuantile.measure_singleton_eq_zero`, `ProbabilityTheory.isSmoothAtQuantile_uniformMeasure` — local regularity API and uniform witness.
- `ProbabilityTheory.sampleQuantileIdx`, `ProbabilityTheory.sampleQuantile`, `ProbabilityTheory.upperExceedCount` — `p`-th sample quantile via `TauCeti.orderStatistic` and upper exceedance count, with measurability and exact odd-sample median identification (`ProbabilityTheory.sampleQuantileIdx_half_odd`, `ProbabilityTheory.sampleQuantile_eq_orderStatistic`).

**Sources**: [Serfling 1980](https://doi.org/10.1002/9780470316481), *Approximation Theorems of Mathematical Statistics*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Bahadur 1966](https://doi.org/10.1214/aoms/1177699450), *A Note on Quantiles in Large Samples*; [Hoeffding 1963](https://doi.org/10.1080/01621459.1963.10500830), *Probability Inequalities for Sums of Bounded Random Variables*


### Bahadur Sample-Quantile Corollaries, Multivariate CLT, and Sharpness Counterexample

`PaperLib.Statistics.Asymptotic.BahadurQuantile.Normality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/BahadurQuantile/Normality.lean) · 10 public theorems · 1 definitions · 867 lines

This module builds on `PaperLib.Statistics.Asymptotic.BahadurQuantile.Basic` and `PaperLib.Statistics.Asymptotic.BahadurQuantile.Representation` to establish:

1. **Univariate corollaries** of Bahadur's (1966) strong representation:
- `ProbabilityTheory.tendsto_bahadur_remainder_zero_ae`: the Bahadur remainder converges to `0` almost surely;
- `ProbabilityTheory.tendsto_sampleQuantile_ae`: almost-sure strong consistency of sample quantiles via the strong law of large numbers;
- `ProbabilityTheory.tendstoInDistribution_sampleQuantile`: asymptotic normality `√n * f₀ * (sampleQuantile X p n - μ.quantile p) → N(0, p * (1 - p))` via the CLT and Slutsky's theorem.
2. **Multivariate asymptotic normality**: joint convergence in distribution of `√n * (Y_{n,j} - μ_j)` to `multivariateGaussian 0 (D * Σ * D)` with diagonal scale matrix `D = Matrix.diagonal (fun j ↦ (deriv (cdf (H.map (· j))) (μ_j))⁻¹)` and covariance `Σ j k = H.real {x | x j ≤ μ_j ∧ x k ≤ μ_k} - p j * p k`, together with the symmetry identity `ProbabilityTheory.quantileCovMatrix_eq_upper` and positive semidefiniteness `ProbabilityTheory.posSemidef_quantileScale_mul_cov` (`ProbabilityTheory.tendstoInDistribution_mvSampleQuantile`).
3. **Sharpness counterexample** (`ProbabilityTheory.bahadur_log_div_n_rate_false_uniform`): for i.i.d. `uniformMeasure 0 1` samples and `p = 1 / 2`, the remainder exceeds `C * log n / n` infinitely often with probability `1` for every `C > 0`.

**Main declarations**

- `ProbabilityTheory.tendsto_bahadur_remainder_zero_ae`
- `ProbabilityTheory.tendsto_sampleQuantile_ae`
- `ProbabilityTheory.tendstoInDistribution_sampleQuantile`
- `ProbabilityTheory.quantileCovMatrix`
- `ProbabilityTheory.quantileCovMatrix_symm`
- `ProbabilityTheory.quantileCovMatrix_diag`
- `ProbabilityTheory.quantileCovMatrix_eq_upper`
- `ProbabilityTheory.posSemidef_quantileScale_mul_cov`
- `ProbabilityTheory.tendstoInDistribution_mvSampleQuantile`
- `ProbabilityTheory.bahadur_log_div_n_rate_false_uniform`

**Sources**: [Serfling 1980](https://doi.org/10.1002/9780470316481), *Approximation Theorems of Mathematical Statistics*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Lehmann 1999](https://doi.org/10.1007/b98855), *Elements of Large-Sample Theory*; [Bahadur 1966](https://doi.org/10.1214/aoms/1177699450), *A Note on Quantiles in Large Samples*; [Kiefer 1967](https://doi.org/10.1214/aoms/1177698690), *On Bahadur's Representation of Sample Quantiles*; [Ghosh 1971](https://doi.org/10.1214/aoms/1177693063), *A New Proof of the Bahadur Representation of Quantiles and an Application*


### Bahadur (1966) Strong Representation Theorem for Sample Quantiles

`PaperLib.Statistics.Asymptotic.BahadurQuantile.Representation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/BahadurQuantile/Representation.lean) · 1 public theorems · 0 definitions · 694 lines

This module proves Bahadur's (1966) almost-sure strong representation theorem (`ProbabilityTheory.bahadur_quantile_representation`) by combining the Step 1 Hoeffding bound from `PaperLib.Statistics.Asymptotic.BahadurQuantile.Basic` with a Bernstein grid-oscillation estimate on `O(n ^ (1 / 4))` grid points, local monotonicity of `upperExceedCount` and `cdf`, and a second-order Taylor remainder bound.

**Main declarations**

- `ProbabilityTheory.bahadur_quantile_representation` — Bahadur (1966) almost-sure representation with remainder `O(log n / n ^ (1 / 4))`.

**Sources**: [Serfling 1980](https://doi.org/10.1002/9780470316481), *Approximation Theorems of Mathematical Statistics*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Bahadur 1966](https://doi.org/10.1214/aoms/1177699450), *A Note on Quantiles in Large Samples*


### Vector-Valued Dominated Carathéodory Uniform Strong Law of Large Numbers

`PaperLib.Statistics.Asymptotic.CaratheodoryUSLLN` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/CaratheodoryUSLLN.lean) · 4 public theorems · 0 definitions · 274 lines

This module extends the scalar dominated Carathéodory uniform strong law of large numbers (`PaperLib.Probability.EmpiricalProcess.UniformStrongLaw`, `PaperLib.ProbabilityTheory.uniform_strong_law_ae_compact`) to pushforward-law limits and finite-dimensional real normed vector spaces on compact subsets of pseudometric parameter spaces, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Real-valued pushforward-law form**: rewrites the almost-sure uniform limit on a compact subset `K` of a pseudometric space as `θ ↦ ∫ x, F θ x ∂(μ.map (X 0))`.
2. **Euclidean vector-valued U-SLLN**: coordinatewise extension of `PaperLib.ProbabilityTheory.uniform_strong_law_ae_compact` to `EuclideanSpace ℝ (Fin d)`.
3. **Finite-dimensional vector-valued U-SLLN**: extension to arbitrary finite-dimensional real normed spaces `E` via a finite basis continuous linear equivalence, together with its pushforward-law variant.

**Main results**

- `PaperLib.ProbabilityTheory.ae_tendstoUniformlyOn_sampleAvg_map_of_continuousOn`: real-valued dominated Carathéodory uniform strong law of large numbers with pushforward-law limit.
- `PaperLib.ProbabilityTheory.ae_tendstoUniformlyOn_sampleAvg_euclidean_of_continuousOn`: Euclidean vector-valued dominated Carathéodory U-SLLN.
- `PaperLib.ProbabilityTheory.ae_tendstoUniformlyOn_sampleAvg_of_continuousOn_finiteDimensional` and `PaperLib.ProbabilityTheory.ae_tendstoUniformlyOn_sampleAvg_map_of_continuousOn_finiteDimensional` (general finite-dimensional vector-valued dominated Carathéodory U-SLLN and pushforward-law form).

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Jennrich 1969](https://doi.org/10.1214/aoms/1177697731), *Asymptotic Properties of Non-Linear Least Squares Estimators*; [Newey & McFadden 1994](https://doi.org/10.1016/s1573-4412(05)80005-4), *Chapter 36 Large sample estimation and hypothesis testing*


### Composite Wilks Likelihood-Ratio Theorem and Schur-Complement Profile Information

`PaperLib.Statistics.Asymptotic.CompositeWilks` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/CompositeWilks.lean) · 56 public theorems · 10 definitions · 1,029 lines

Following Wilks (1938), Lehmann (1999, *Elements of Large-Sample Theory*, §7.7), and van der Vaart (1998, *Asymptotic Statistics*, Chapter 16), this module formalizes the asymptotic chi-squared distribution of the composite log-likelihood ratio test statistic when testing an interest subvector while profiling over nuisance parameters:

1. **Partitioned parameter space and composite log-likelihood ratio statistic**: block concatenation and projections `ProbabilityTheory.euclidJoin`, `ProbabilityTheory.euclidFst`, and `ProbabilityTheory.euclidSnd` on `EuclideanSpace ℝ (K₁ ⊕ K₂)`, the interest projection matrix `ProbabilityTheory.interestProjMatrix`, the nuisance Fisher information block `ProbabilityTheory.nuisanceBlockMatrix`, and `ProbabilityTheory.compositeWilksLRStat`.
2. **Block positive definiteness and Schur-complement Mahalanobis difference identity**: positive definiteness of `nuisanceBlockMatrix I₀_mat` and `V_ψ := J * I₀_mat⁻¹ * Jᵀ`, the Schur-complement inverse formula `V_ψ⁻¹ = I₁₁ - I₁₂ * I₂₂⁻¹ * I₂₁` (`ProbabilityTheory.inv_interestProjMatrix_mul_inv_mul_transpose`), and the exact quadratic cancellation `ProbabilityTheory.mahalanobisForm_sub_nuisanceBlockMatrix_eq`.
3. **Composite Wilks likelihood-ratio chi-squared limit theorem**: asymptotic equivalence in probability to the effective interest Mahalanobis form (`ProbabilityTheory.tendsto_measureReal_abs_compositeWilksLRStat_sub_mahalanobisForm_ge`) and weak convergence to `chiSquaredMeasure (Fintype.card K₁)` (`ProbabilityTheory.tendstoInDistribution_compositeWilksLRStat_chiSquared`).
4. **Prefix-split specialization on `Fin k` and correlated-nuisance sharpness examples**: `ProbabilityTheory.finPrefixSplitEquiv` (`r ≤ k`), `ProbabilityTheory.euclidFinPrefixSplitEquiv`, `ProbabilityTheory.tendstoInDistribution_compositeWilksLRStat_finPrefix_chiSquared`, and sharpness and distributional examples on `Fin 1 ⊕ Fin 1`.

**Main declarations**

- `ProbabilityTheory.euclidJoin`, `ProbabilityTheory.euclidFst`, `ProbabilityTheory.euclidSnd`, `ProbabilityTheory.interestProjMatrix`, `ProbabilityTheory.nuisanceBlockMatrix`, `ProbabilityTheory.compositeWilksLRStat`.
- `ProbabilityTheory.posDef_nuisanceBlockMatrix`, `ProbabilityTheory.posDef_interestProjMatrix_mul_inv_mul_transpose`, `ProbabilityTheory.interestProjMatrix_mul_inv_mul_transpose_mul_schur`, `ProbabilityTheory.inv_interestProjMatrix_mul_inv_mul_transpose`, `ProbabilityTheory.mahalanobisForm_sub_nuisanceBlockMatrix_eq`.
- `ProbabilityTheory.tendsto_measureReal_abs_compositeWilksLRStat_sub_mahalanobisForm_ge`, `ProbabilityTheory.tendstoInDistribution_compositeWilksLRStat_chiSquared`.
- `ProbabilityTheory.finPrefixSplitEquiv`, `ProbabilityTheory.euclidFinPrefixSplitEquiv`, `ProbabilityTheory.euclidFinPrefixSplitMeasurableEquiv`, `ProbabilityTheory.tendstoInDistribution_compositeWilksLRStat_finPrefix_chiSquared`, `ProbabilityTheory.exists_correlated_nuisance_schur_sharpness`, `ProbabilityTheory.exists_compositeWilksLRStat_chiSquared_witness`.

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Lehmann 1999](https://doi.org/10.1007/b98855), *Elements of Large-Sample Theory*; [Wilks 1938](https://doi.org/10.1214/aoms/1177732360), *The Large-Sample Distribution of the Likelihood Ratio for Testing Composite Hypotheses*


### Linear Functions of Concomitants of Order Statistics and Sandström's CLT

`PaperLib.Statistics.Asymptotic.ConcomitantLStatistic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/ConcomitantLStatistic.lean) · 16 public theorems · 12 definitions · 1,458 lines

Flags: 1 formalization caveat

Given an i.i.d. sample $(X_1, Y_1), \dots, (X_n, Y_n)$ from a bivariate distribution $\mu$ on $\mathbb{R} \times \mathbb{R}$, let $X_{(0)} \le \dots \le X_{(n-1)}$ denote the order statistics of the first coordinates via the sorting permutation $\pi = \mathrm{Tuple.sort}(X)$ and let $Y_{[i]} := Y_{\pi(i)}$ be the concomitant paired with $X_{(i)}$. Yang (1981) and Sandström (1987) introduced the concomitant $L$-statistic functional $$T_n(J, h) = \frac{1}{n} \sum_{i = 0}^{n - 1} J\!\left(\frac{i + 1}{n}\right) h(X_{(i)}, Y_{[i]}),$$ which estimates $T(J, h) = \int J(F_X(x)) h(x, y)\,d\mu(x, y)$, and established its asymptotic normality $\sqrt{n}(T_n(J, h) - T(J, h)) / \sigma \xrightarrow{d} \mathcal{N}(0, 1)$ under regularity of the weight function $J$, local bounded variation and tail integrability of the conditional regression $\alpha_h(x) = \mathbb{E}[h(X, Y) \mid X = x]$, square-integrability of $h(X, Y)$, continuity of $F_X$, and $\sigma^2 > 0$.

**Main declarations**

- `ProbabilityTheory.concomitantLStatistic`: the concomitant $L$-statistic $T_n(J, h)$ defined canonically via `Tuple.sort` and `TauCeti.orderStatistic`.
- `ProbabilityTheory.condMeanGivenFst` and `ProbabilityTheory.condVarGivenFst`: conditional expectation $\alpha_h(x) = \mathbb{E}[h(X, Y) \mid X = x]$ and conditional variance $\tau_h^2(x) = \mathrm{Var}(h(X, Y) \mid X = x)$ via `ProbabilityTheory.condDistrib`.
- `ProbabilityTheory.sandstromConcomitantVar11By`, `ProbabilityTheory.sandstromConcomitantVarBy`, `ProbabilityTheory.sandstromConcomitantVar11`, `ProbabilityTheory.sandstromConcomitantVar22`, `ProbabilityTheory.sandstromConcomitantVar`: the first-order empirical-process variance $\sigma_{11}^2$, conditional-residual variance $\sigma_{22}^2$, and total asymptotic variance $\sigma^2 = \sigma_{11}^2 + \sigma_{22}^2$ (parameterized by a regular regression version $\alpha$ or evaluated at `condMeanGivenFst μ h`).
- `ProbabilityTheory.sandstrom_concomitant_lstatistic_clt`: Sandström's (1987, *Metrika* **34**, 129–142, Theorem 1) asymptotic normality theorem for standardized concomitant $L$-statistics, proved unconditionally under standard Lean axioms.
- `ProbabilityTheory.sandstrom_concomitant_lstatistic_clt_yDep_witness`: joint non-vacuity witness on `unitUniformMeasure.prod unitUniformMeasure` with $J = \mathrm{id}$, genuine $y$-dependent $h(x, y) = x + y$, $\alpha(x) = x + 1/2$, and $\sigma^2 = 1/45 + 1/36 = 1/20 > 0$.
- `ProbabilityTheory.sandstrom_concomitant_lstatistic_clt_unit_weight`, `ProbabilityTheory.not_exists_sandstrom_clt_without_nonzero_var`, `ProbabilityTheory.condMean_condVar_integrable_not_memLp_two`: base case for $J \equiv 1$ via the classical i.i.d. central limit theorem and hypothesis-sharpness witnesses for $\sigma^2 > 0$ and $h \in L^2(\mu)$.

**Sources**: [Serfling 1980](https://doi.org/10.1002/9780470316481), *Approximation Theorems of Mathematical Statistics*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Yang 1981](https://doi.org/10.1080/01621459.1981.10477700), *Linear Functions of Concomitants of Order Statistics with Application to Nonparametric Estimation of a Regression Function*; [Sandström 1987](https://doi.org/10.1007/bf02613140), *Asymptotic normality of linear functions of concomitants of order statistics*


### Hoeffding–Sandström Projection and Conditional Residual Orthogonality

`PaperLib.Statistics.Asymptotic.ConcomitantProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/ConcomitantProjection.lean) · 20 public theorems · 3 definitions · 1,064 lines

Paper-independent U-statistic projection and conditional disintegration infrastructure for linear functions of concomitants of order statistics:

1. **Almost-sure injectivity and empirical-CDF reindexing**: under $\mu^{\otimes n}$ for any measurable map $f : \Omega \to \alpha$ whose pushforward $\mu.\mathrm{map}\,f$ is atomless (`NullSingletonClass`), the coordinates $k \mapsto f(z_k)$ are almost surely pairwise distinct, so sorted-rank weights $J((i + 1)/n)$ match empirical-CDF weights $J(\hat{F}_X(X_k))$.
2. **Conditional mean $L^2$ regularity and residual orthogonality**: for Borel measurable $h \in L^2(\mu)$ on $\mathbb{R} \times \mathbb{R}$, the conditional regression $\alpha_h(x) = \int h(x, y)\,d\kappa(x)(y)$ lies in $L^2(\mu_X)$, the conditional residual $\varepsilon(x, y) = h(x, y) - \alpha_h(x)$ is orthogonal to every $L^2(\mu_X)$ function of $x$, and under $\mu^{\otimes n}$ any $X$-measurable bounded weight $g(X_0, \dots, X_{n-1})$ satisfies $\mathbb{E}[g(X)\,\varepsilon(X_j, Y_j)\,\varepsilon(X_k, Y_k)] = 0$ whenever $j \neq k$.
3. **Hoeffding–Sandström degree-2 U-statistic kernel**: exact symmetry, $L^2$ membership, centering, first-order projection $2 g_1(x, y) = \psi_1(x) + J(F_X(x))(h(x, y) - \alpha_h(x))$, algebraic reduction of `orderedUStatistic`, and variance identity $4\,\mathrm{Var}_\mu(g_1) = \mathrm{Var}_{\mu_X}(\psi_1) + \sigma_{22}^2$.

**Main declarations**

- `MeasureTheory.ae_injective_comp_pi`: almost-sure injectivity of $k \mapsto f(z_k)$ under $\mu^{\otimes n}$ when $\mu.\mathrm{map}\,f$ has no atoms.
- `ProbabilityTheory.sum_orderStatistic_eq_sum_empiricalCdf`: empirical-CDF reindexing of sorted-rank sums when first coordinates are injective.
- `ProbabilityTheory.measurable_condDistrib_integral`, `ProbabilityTheory.memLp_two_condDistrib_integral`, `ProbabilityTheory.ae_integral_condDistrib_residual_eq_zero`, `ProbabilityTheory.integral_fst_mul_condDistrib_residual_eq_zero`, `ProbabilityTheory.integral_pi_mul_condDistrib_residual_mul_eq_zero`: conditional regression $L^2$ regularity and single- and two-coordinate residual orthogonality.
- `ProbabilityTheory.sandstromInteractionKernel`, `ProbabilityTheory.sandstromUStatKernel`, `ProbabilityTheory.isSymmetricKernel_sandstromUStatKernel`, `ProbabilityTheory.memLp_two_sandstromUStatKernel`, `ProbabilityTheory.uStatMean_sandstromUStatKernel`, `ProbabilityTheory.two_mul_uStatProj1_sandstromUStatKernel`, `ProbabilityTheory.orderedUStatistic_sandstromUStatKernel_eq`, `ProbabilityTheory.four_mul_variance_uStatProj1_sandstromUStatKernel`, `ProbabilityTheory.sandstromUStatKernel_unitUniform_witness`: Hoeffding–Sandström kernel decomposition and non-vacuity witness on `unitUniformMeasure.prod unitUniformMeasure`.

**Sources**: [Serfling 1980](https://doi.org/10.1002/9780470316481), *Approximation Theorems of Mathematical Statistics*; [Koroljuk & Borovskich 1994](https://doi.org/10.1007/978-94-017-3515-5), *Theory of U-Statistics*; [Sandström 1987](https://doi.org/10.1007/bf02613140), *Asymptotic normality of linear functions of concomitants of order statistics*; [Hoeffding 1948](https://doi.org/10.1214/aoms/1177730196), *A Class of Statistics with Asymptotically Normal Distribution*


### Influence Function and Asymptotic Variance Equivalence for Concomitant L-Statistics

`PaperLib.Statistics.Asymptotic.ConcomitantVariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/ConcomitantVariance.lean) · 7 public theorems · 1 definitions · 1,459 lines

Given a Borel probability measure $\nu$ on $\mathbb{R}$ with atomless cumulative distribution function $F(x) = \nu((-\infty, x])$, a $C^1([0, 1])$ weight function $J$, and a right-continuous locally bounded-variation regression function $\alpha \in L^2(\nu)$ satisfying $\int_{-\infty}^{\infty} \sqrt{F(x)(1 - F(x))}\,|d\alpha(x)| < \infty$ in the improper Lebesgue–Stieltjes sense (`ImproperStieltjesIntegrable`), this file defines the first-order Hoeffding–Sandström influence function $$\psi_1(z) = J(F(z))\alpha(z) - \int J(F(x))\alpha(x)\,d\nu(x) + \int \bigl(\mathbf{1}_{z \le x} - F(x)\bigr) J'(F(x))\alpha(x)\,d\nu(x)$$ and proves unconditionally under standard Lean axioms that Sandström's double improper Lebesgue–Stieltjes variance $\sigma_{11}^2$ coincides with $\mathrm{Var}_\nu(\psi_1)$.

**Main declarations**

- `ProbabilityTheory.exists_c1_extension_Icc01`: every function differentiable on `[0, 1]` with continuous `deriv` on `[0, 1]` admits a globally $C^1(\mathbb{R})$ extension agreeing with `J` and `deriv J` on `[0, 1]`.
- `ProbabilityTheory.sandstromInfluence`: the centered influence function $\psi_1$.
- `ProbabilityTheory.memLp_two_sandstromInfluence` and `ProbabilityTheory.integral_sandstromInfluence`: $\psi_1 \in L^2(\nu)$ with $\mathbb{E}_\nu[\psi_1] = 0$.
- `ProbabilityTheory.improperStieltjesIntegral_inner_cov_cdf_eq`: explicit Stieltjes evaluation of the inner covariance integral $\int_{-\infty}^\infty (\min(F(x), F(z)) - F(x) F(z)) J(F(x)) J(F(z))\,d\alpha(x) = -J(F(z)) \int_{(-\infty, z]} \psi_1(x)\,d\nu(x)$.
- `ProbabilityTheory.sandstromConcomitantVar11_eq_variance`: outer integration by parts and Fubini identity establishing $\sigma_{11}^2 = \mathrm{Var}_\nu(\psi_1)$.
- `ProbabilityTheory.sandstromInfluence_witness`: explicit evaluation on `unitUniformMeasure` with $J(u) = u$ and $\alpha(x) = x$, yielding $\sigma_{11}^2 = 1/45$.

**Sources**: [Serfling 1980](https://doi.org/10.1002/9780470316481), *Approximation Theorems of Mathematical Statistics*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Sandström 1987](https://doi.org/10.1007/bf02613140), *Asymptotic normality of linear functions of concomitants of order statistics*


### Contiguity of Measure Sequences: Definitions, Characterizations, and Tightness Transfer

`PaperLib.Statistics.Asymptotic.Contiguity.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/Contiguity/Basic.lean) · 25 public theorems · 2 definitions · 388 lines

Asymptotic contiguity and mutual contiguity (`MeasureTheory.IsContiguous`, `MeasureTheory.IsMutuallyContiguous`) of indexed families of measures along filters, their preorder and filter-stability properties, real-mass and uniform-domination criteria, transfer of convergence in probability and in measure, the quantitative sequential `ε`-`δ` characterization along `atTop`, and Prokhorov tightness transfer on Hausdorff and Polish Borel spaces.

**Main declarations**

- `MeasureTheory.IsContiguous`, `MeasureTheory.isContiguous_def`, `MeasureTheory.isContiguous_iff`, `MeasureTheory.isContiguous_iff_tendsto_measureReal`, `MeasureTheory.IsContiguous.tendsto_measureReal`: contiguity of indexed measure families along a filter `l` and its real-mass characterization for finite measures.
- `MeasureTheory.IsMutuallyContiguous`, `MeasureTheory.isMutuallyContiguous_def`, `MeasureTheory.isMutuallyContiguous_iff`: mutual contiguity of indexed measure families.
- `MeasureTheory.IsContiguous.refl`, `MeasureTheory.IsContiguous.trans`, `MeasureTheory.isContiguous_bot`, `MeasureTheory.IsContiguous.mono_filter`, `MeasureTheory.IsContiguous.congr`, `MeasureTheory.IsMutuallyContiguous.refl`, `MeasureTheory.IsMutuallyContiguous.symm`, `MeasureTheory.IsMutuallyContiguous.trans`: preorder, equivalence, filter restriction, and eventual congruence properties.
- `MeasureTheory.isContiguous_of_measureReal_le`, `MeasureTheory.isMutuallyContiguous_of_abs_measureReal_sub_le`, `MeasureTheory.IsContiguous.tendsto_measureReal_dist_ge`, `MeasureTheory.IsContiguous.tendsto_measureReal_dist_ge_outer`, `MeasureTheory.IsContiguous.tendsto_measureReal_dist_ge_of_aemeasurable`, `MeasureTheory.IsContiguous.tendsto_measureReal_dist_ge_of_superset`, `MeasureTheory.IsContiguous.tendstoInMeasure`: linear domination, uniform discrepancy, and transfer of convergence in probability and in measure.
- `MeasureTheory.isContiguous_atTop_iff_forall_pos_exists_lt`, `MeasureTheory.IsContiguous.comp_strictMono`, `MeasureTheory.isTightMeasureSet_range_map_of_isContiguous`, `MeasureTheory.isTightMeasureSet_range_map_of_isContiguous_polish`: sequential `ε`-`δ` characterization, subsequence stability, and tightness transfer.

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Le Cam 1986](https://doi.org/10.1007/978-1-4612-4946-7), *Asymptotic Methods in Statistical Decision Theory*; [Le Cam & Yang 2000](https://doi.org/10.1007/978-1-4612-1166-2), *Asymptotics in Statistics*; [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*


### Le Cam's First Lemma and Gaussian Shift Separation Witnesses

`PaperLib.Statistics.Asymptotic.Contiguity.LeCamFirst` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/Contiguity/LeCamFirst.lean) · 11 public theorems · 2 definitions · 544 lines

Le Cam's first lemma characterizing asymptotic contiguity via the distributional limit of the Radon–Nikodym derivative `((Q i).rnDeriv (P i) ·).toReal` under `P i`, together with its Gaussian log-likelihood mutual contiguity corollary and active positive/negative Gaussian shift witnesses on `ℝ`.

**Main declarations**

- `MeasureTheory.integral_le_one_of_tendstoInDistribution_rnDeriv`: any nonnegative integrable distributional limit `L` of `((Q i).rnDeriv (P i) ·).toReal` along a nontrivial filter satisfies `∫ ω', L ω' ∂P' ≤ 1`.
- `MeasureTheory.tendsto_singularPart_univ_of_tendstoInDistribution_rnDeriv_integral_eq_one`, `MeasureTheory.isContiguous_of_tendstoInDistribution_rnDeriv_integral_eq_one`: unit expectation `∫ ω', L ω' ∂P' = 1` forces vanishing singular mass and contiguity `IsContiguous l Q P`.
- `MeasureTheory.integral_eq_one_of_isContiguous_of_tendstoInDistribution_rnDeriv`, `MeasureTheory.isContiguous_atTop_iff_integral_eq_one_of_tendstoInDistribution_rnDeriv`: sequential converse and unit-expectation equivalence along `atTop`.
- `ProbabilityTheory.integral_exp_gaussianReal_neg_half_var`, `MeasureTheory.isMutuallyContiguous_of_tendstoInDistribution_gaussianReal`, `MeasureTheory.isMutuallyContiguous_of_eventually_ac_tendstoInDistribution_gaussianReal`: Gaussian log-likelihood criterion for mutual contiguity `IsMutuallyContiguous l P Q`.
- `ProbabilityTheory.isMutuallyContiguous_gaussianReal_inv_nat_add_one`, `ProbabilityTheory.not_isContiguous_gaussianReal_nat`, `ProbabilityTheory.not_isMutuallyContiguous_gaussianReal_nat`: positive and negative Gaussian shift separation witnesses on `ℝ`.

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Le Cam 1986](https://doi.org/10.1007/978-1-4612-4946-7), *Asymptotic Methods in Statistical Decision Theory*; [Le Cam & Yang 2000](https://doi.org/10.1007/978-1-4612-1166-2), *Asymptotics in Statistics*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Le Cam's Third Lemma and Multivariate Gaussian Mean Shift

`PaperLib.Statistics.Asymptotic.Contiguity.LeCamThird` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/Contiguity/LeCamThird.lean) · 7 public theorems · 2 definitions · 683 lines

General density-tilting form of Le Cam's third lemma (both approximate-density and Radon–Nikodym versions), the multivariate Gaussian exponential-tilt identity, and the multivariate Gaussian shift theorems (general approximate-density, eventual absolute-continuity, and affine-score LAN specializations).

**Main declarations**

- `MeasureTheory.isProbabilityMeasure_withDensity_of_integral_eq_one`: `P'.withDensity (ENNReal.ofReal ∘ L)` is a probability measure whenever `0 ≤ᵐ[P'] L` and `∫ ω', L ω' ∂P' = 1`.
- `MeasureTheory.tendstoInDistribution_withDensity_of_approx_density`, `MeasureTheory.tendstoInDistribution_withDensity_of_tendstoInDistribution_rnDeriv`: Le Cam's third lemma transferring joint convergence of `(X_seq i, L_seq i)` under `P i` to convergence of `X_seq i` under `Q i` toward the `L`-tilted limit law.
- `ProbabilityTheory.withDensity_exp_map_eq_multivariateGaussian`: exponential tilting of a jointly Gaussian pair `(X, Λ)` shifts the marginal law of `X` from `multivariateGaussian μ S` to `multivariateGaussian (μ + τ) S`.
- `ProbabilityTheory.tendstoInDistribution_multivariateGaussian_shift`, `ProbabilityTheory.tendstoInDistribution_multivariateGaussian_shift_of_eventually_ac`, `ProbabilityTheory.tendstoInDistribution_multivariateGaussian_shift_of_linear_expansion`: multivariate Gaussian shift theorems and their affine-score LAN specialization.

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Le Cam 1986](https://doi.org/10.1007/978-1-4612-4946-7), *Asymptotic Methods in Statistical Decision Theory*; [Le Cam & Yang 2000](https://doi.org/10.1007/978-1-4612-1166-2), *Asymptotics in Statistics*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Remote Contiguity and Rescaled Likelihood-Ratio Tightness

`PaperLib.Statistics.Asymptotic.Contiguity.Remote` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/Contiguity/Remote.lean) · 39 public theorems · 6 definitions · 1,001 lines

Flags: 2 formalization caveats

This module develops asymptotic remote contiguity (`MeasureTheory.IsRemotelyContiguous`) of indexed measure families at arbitrary rate sequences `d : ι → ℝ` along filters, together with its real-mass event characterization, comparison with classical contiguity (`MeasureTheory.IsContiguous`) at constant unit rate, quantitative sequential `ε`-`δ` characterization along `atTop`, the rescaled extended-real inverse Radon–Nikodym ratio `MeasureTheory.rescaledInvRnDeriv`, Prokhorov subsequential weak convergence on `ℝ≥0∞` with `ℝ≥0`-supported sublimits (`MeasureTheory.HasTightRescaledInvRnDerivSubseq`), and concrete Bernoulli/Dirac separation and sharpness witnesses on `Bool`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `MeasureTheory.IsRemotelyContiguous`: `[0, 1]` test-function remote contiguity of indexed measure families at rate `d` along a filter `l`.
- `MeasureTheory.invRnDerivENNReal`: extended-real inverse `(P.rnDeriv Q ω)⁻¹` in `ℝ≥0∞`.
- `MeasureTheory.rescaledInvRnDeriv`: rescaled inverse Radon–Nikodym ratio `ENNReal.ofReal d * (P.rnDeriv Q ω)⁻¹` in `ℝ≥0∞`.
- `MeasureTheory.HasTightRescaledInvRnDerivSubseq`: Prokhorov subsequential weak-convergence condition on `ℝ≥0∞` with `ℝ≥0`-supported sublimits.
- `MeasureTheory.bernoulliInvAddTwoBool`: weighted Bernoulli measure on `Bool` placing mass `(n + 2)⁻¹` on `true`.

**Main results**

- `MeasureTheory.IsRemotelyContiguous.tendsto_measureReal`, `MeasureTheory.isRemotelyContiguous_iff_measureReal_isLittleO`, `MeasureTheory.isRemotelyContiguous_const_one_iff_isContiguous`: event specialization, measurable `o(d)` characterization, and equivalence with `IsContiguous` at unit rate.
- `MeasureTheory.IsRemotelyContiguous.refl_one`, `MeasureTheory.isRemotelyContiguous_bot`, `MeasureTheory.IsRemotelyContiguous.of_isBigO`, `MeasureTheory.IsRemotelyContiguous.refl_of_isBigO_one`, `MeasureTheory.IsRemotelyContiguous.of_isContiguous_of_isBigO_one`, `MeasureTheory.IsRemotelyContiguous.congr`, `MeasureTheory.IsRemotelyContiguous.mono_filter`, `MeasureTheory.IsRemotelyContiguous.comp_tendsto`, `MeasureTheory.IsRemotelyContiguous.comp_strictMono`, `MeasureTheory.IsRemotelyContiguous.of_measureReal_le_mul`, `MeasureTheory.isRemotelyContiguous_atTop_iff_forall_pos_exists_lt`: structural laws and sequential `ε`-`δ` characterization.
- `MeasureTheory.tendsto_integral_of_rescaledInvRnDeriv_tight`, `MeasureTheory.isRemotelyContiguous_of_rescaledInvRnDeriv_tight`, `MeasureTheory.isRemotelyContiguous_of_forall_rescaledInvRnDeriv_lt`, `MeasureTheory.isRemotelyContiguous_of_eventually_rnDeriv_lt_mul`, `MeasureTheory.isRemotelyContiguous_of_eventually_rnDeriv_ge`: asymptotic tail-tightness and lower-tail Radon–Nikodym criteria for remote contiguity.
- `MeasureTheory.hasTightRescaledInvRnDerivSubseq_iff_eventually_tail_lt`, `MeasureTheory.isRemotelyContiguous_atTop_of_hasTightRescaledInvRnDerivSubseq`: Prokhorov subsequential weak-convergence equivalence on `ℝ≥0∞` and Kleijn's remote contiguity lemma.
- `MeasureTheory.exists_isRemotelyContiguous_not_isContiguous_bool`, `MeasureTheory.not_isRemotelyContiguous_singular_dirac_bool`, `MeasureTheory.tendsto_map_rescaledInvRnDeriv_singular_dirac_bool`, `MeasureTheory.not_hasTightRescaledInvRnDerivSubseq_singular_dirac_bool`: separation and `ℝ≥0` vs. `ℝ≥0∞` sharpness witnesses on `Bool`.

**Sources**: [Ghosal & van der Vaart 2017](https://doi.org/10.1017/9781139029834), *Fundamentals of Nonparametric Bayesian Inference*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [van der Pas, Kleijn & van der Vaart 2014](https://doi.org/10.1214/14-ejs962), *The horseshoe estimator: Posterior concentration around nearly black vectors*


### Contingency-Table Pearson Quadratic Form and Cubic Mutual-Information Expansion

`PaperLib.Statistics.Asymptotic.ContingencyQuadForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/ContingencyQuadForm.lean) · 3 public theorems · 1 definitions · 665 lines

Flags: 1 formalization caveat

This module defines the Pearson contingency-table quadratic form `ProbabilityTheory.contingencyQuadForm` for finite bivariate probability mass functions and establishes two fundamental deterministic tools:

1. Exact nonnegativity `ProbabilityTheory.contingencyQuadForm_nonneg` for every zero-sum table perturbation `δ : α × β → ℝ` around positive marginals `p₁ : PMF α`, `p₂ : PMF β`.
2. The global cubic-norm quadratic approximation `ProbabilityTheory.exists_bound_two_mul_toReal_mutualInfo_sub_contingencyQuadForm`: around any positive product distribution `p₁.prod p₂`, `|2 I(q) - Q_{p₁, p₂}(q - p₁ ⊗ p₂)| ≤ C ‖q - p₁ ⊗ p₂‖₂³` uniformly over all `q : PMF (α × β)`.

**Main declarations**

- `ProbabilityTheory.contingencyQuadForm`, `ProbabilityTheory.contingencyQuadForm_def`, `ProbabilityTheory.contingencyQuadForm_nonneg`.
- `ProbabilityTheory.exists_bound_two_mul_toReal_mutualInfo_sub_contingencyQuadForm`.

**Sources**: Agresti 2013, *Categorical Data Analysis*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*


### Wilks' Theorem and Chi-Squared Calibration for Finite Contingency Tables

`PaperLib.Statistics.Asymptotic.ContingencyWilks` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/ContingencyWilks.lean) · 6 public theorems · 3 definitions · 1,331 lines

This module establishes Wilks' chi-squared limit theorem for mutual information on finite contingency tables via the whitened orthogonal-projection factorization onto the `(r - 1)(s - 1)`-dimensional interaction subspace, together with asymptotic level-`α` chi-squared test calibration and an active non-vacuity witness on `Bool × Bool`.

**Main declarations**

- `ProbabilityTheory.tendstoInDistribution_two_mul_toReal_mutualInfo_empiricalPMF_succ_chiSquared`, `ProbabilityTheory.tendstoInDistribution_two_mul_toReal_mutualInfo_empiricalPMF_chiSquared`, `ProbabilityTheory.tendstoInDistribution_two_mul_toReal_mutualInfo_empiricalPMF_of_eq_prod`: Wilks' theorem `2 n I(p̂_n) →_d χ²_{(|α| - 1)(|β| - 1)}` for finite contingency tables under independence and full support.
- `ProbabilityTheory.tendsto_measureReal_le_chiSquaredQuantile_contingency`, `ProbabilityTheory.tendsto_measureReal_gt_chiSquaredQuantile_contingency`: asymptotic acceptance (`1 - α`) and rejection (`α`) probability calibration when `2 ≤ |α|` and `2 ≤ |β|`.
- `ProbabilityTheory.exists_contingencyWilks_witness`: active non-vacuity witness on `ℕ → Bool × Bool` equipped with `Measure.infinitePi` of the uniform product law.

**Sources**: Agresti 2013, *Categorical Data Analysis*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Wilks 1938](https://doi.org/10.1214/aoms/1177732360), *The Large-Sample Distribution of the Likelihood Ratio for Testing Composite Hypotheses*


### Hjort–Pollard Convex Argmin Perturbation and Asymptotic Normality

`PaperLib.Statistics.Asymptotic.ConvexArgmin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/ConvexArgmin.lean) · 22 public theorems · 2 definitions · 859 lines

This module develops the deterministic and stochastic argmin perturbation theory of Pollard's and Hjort–Pollard's convexity lemma (Pollard, 1991; Hjort and Pollard, 1993) for nonsmooth convex $M$-estimators on Euclidean spaces:

1. **Half-quadratic linear model** (`ProbabilityTheory.halfQuadLinearObj`): the canonical local quadratic approximation $u \mapsto \frac{1}{2}\langle u, M u \rangle - \langle U, u \rangle$ on `EuclideanSpace ℝ ι`, its convexity when $M$ is positive semidefinite, and its exact completing-the-square identity, global minimization, and strict uniqueness at $M^{-1} U$ when $M$ is positive definite.
2. **Deterministic ray-convexity and ball confinement**: on an arbitrary real seminormed space $E$, if a globally convex function $W : E \to \mathbb{R}$ strictly exceeds $W(u_*) + \mathrm{tol}$ on the sphere $\|b - u_*\| = \delta$, ray convexity along the segment from $u_*$ to $u$ forces $W(u) > W(u_*) + \mathrm{tol}$ throughout the exterior $\|u - u_*\| \ge \delta$, confining every $\mathrm{tol}$-near-minimizer strictly inside $B(u_*, \delta)$. Combining this with uniform approximation to `halfQuadLinearObj M U` on a closed ball yields quantitative perturbation bounds around $M^{-1} U$ without differentiability of $W$.
3. **Stochastic convex Bahadur linearization and Huber–White / Bartlett Gaussian limits**: over arbitrary filters `l : Filter J` and varying probability spaces `(Ω j, P j)`, norm tightness of the linear score `U j`, high-probability global convexity and minimization of `W j ω` at `u_hat j ω`, and high-probability uniform approximation on bounded balls yield the first-order Bahadur representation `‖u_hat j ω - M⁻¹.toEuclideanLin (U j ω)‖ → 0` in probability, distributional convergence `u_hat j → M⁻¹ Z` along countably generated filters (extracting norm tightness automatically from `TendstoInDistribution U l Z P P'`), Huber–White sandwich covariance $M^{-1} S (M^{-1})^{\top}$, and Bartlett inverse-information covariance $M^{-1}$ when $S = M$.
4. **Examples and sharpness**: an active two-dimensional $\ell_1$-penalized (Lasso / soft-thresholding) non-quadratic convex example satisfying all hypotheses of the Bartlett information-equality theorem, together with a continuous one-dimensional non-convex counterexample agreeing identically ($\eta = 0$) with `halfQuadLinearObj 1 0` on `Metric.closedBall 0 1` whose global minimizer lies at norm $2 > 1$.

**Main declarations**

- `ProbabilityTheory.halfQuadLinearObj`, `ProbabilityTheory.halfQuadLinearObj_def`, `ProbabilityTheory.halfQuadLinearObj_apply`, `ProbabilityTheory.halfQuadLinearObj_zero_right`, `ProbabilityTheory.convexOn_univ_halfQuadLinearObj`, `ProbabilityTheory.halfQuadLinearObj_sub_min_eq`, `ProbabilityTheory.isMinOn_univ_halfQuadLinearObj`, `ProbabilityTheory.eq_inv_toEuclideanLin_of_isMinOn_halfQuadLinearObj`.
- `ProbabilityTheory.lt_of_convexOn_univ_of_sphere_lt`, `ProbabilityTheory.norm_sub_lt_of_convexOn_univ_of_sphere_lt`, `ProbabilityTheory.norm_sub_lt_of_convexOn_univ_of_isMinOn`, `ProbabilityTheory.norm_sub_inv_toEuclideanLin_lt_of_convexOn_quad_approx`, `ProbabilityTheory.norm_sub_inv_toEuclideanLin_lt_of_convexOn_closedBall_zero`.
- `ProbabilityTheory.tendsto_measureReal_bahadur_of_convexOn_quad_approx`, `ProbabilityTheory.tendsto_measureReal_bahadur_of_convexOn_envelope`, `ProbabilityTheory.tendstoInDistribution_of_convexOn_quad_approx`, `ProbabilityTheory.tendstoInDistribution_of_convexOn_envelope`, `ProbabilityTheory.tendstoInDistribution_huber_sandwich_of_convexOn_quad_approx`, `ProbabilityTheory.tendstoInDistribution_huber_sandwich_of_convexOn_envelope`, `ProbabilityTheory.tendstoInDistribution_information_equality_of_convexOn_quad_approx`, `ProbabilityTheory.tendstoInDistribution_information_equality_of_convexOn_envelope`.
- `ProbabilityTheory.exists_convexOn_l1_information_equality_witness`, `ProbabilityTheory.exists_not_convexOn_argmin_outside_ball`.

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Hjort & Pollard 2011](https://doi.org/10.48550/arxiv.1107.3806), *Asymptotics for minimisers of convex processes*; [Pollard 1991](https://doi.org/10.1017/s0266466600004394), *Asymptotics for Least Absolute Deviation Regression Estimators*


### Cross-Fit Sample Partitions, Out-of-Fold $\sigma$-Algebras, and Conditional Expectations

`PaperLib.Statistics.Asymptotic.CrossFitSample` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/CrossFitSample.lean) · 34 public theorems · 5 definitions · 785 lines

This module develops measure-theoretic infrastructure for $K$-fold cross-fitting on i.i.d. product probability spaces, proved unconditionally under standard Lean axioms:

- `ProbabilityTheory.iidSampleMeasure`: the `n`-fold i.i.d. product measure on `Fin n → Ω`, together with its probability-measure instance and rectangle evaluation identity.
- `ProbabilityTheory.foldIndices` and `ProbabilityTheory.compFoldIndices`: fold and complementary-fold index sets for an assignment `κ : ι → K`, disjointness and covering lemmas, and fiberwise finite-sum partitioning (`ProbabilityTheory.sum_eq_sum_foldIndices`).
- `ProbabilityTheory.mCompFold`: the out-of-fold $\sigma$-algebra generated by coordinates `Z j` with `κ j ≠ k`, with measurability lemmas for single coordinates and out-of-fold sub-sample restrictions.
- `ProbabilityTheory.indep_foldIndices_mCompFold` and `ProbabilityTheory.indep_eval_mCompFold_of_mem`: independence between fold coordinates and the out-of-fold $\sigma$-algebra under a product probability measure.
- `ProbabilityTheory.condExp_mCompFold_eval_comp_ae_eq` and `ProbabilityTheory.condExp_mCompFold_ae_eq_integral`: conditional expectation reduction for single-coordinate maps and for jointly measurable functions `F Z (Z i)` via coordinate splitting (`Equiv.piSplitAt`) and Fubini's theorem.
- `ProbabilityTheory.integral_mul_condExp_mCompFold`, `ProbabilityTheory.integral_mul_eq_integral_of_ne_mem_foldIndices`, and `ProbabilityTheory.integral_mul_eq_zero_of_ne_mem_foldIndices`: pull-out expectation identities and conditional orthogonality of distinct indices inside the same fold.
- `ProbabilityTheory.exists_crossFitSample_witness`: non-degenerate four-sample two-fold standard Gaussian witness verifying fold disjointness, independence, conditional expectations, and within-fold orthogonality.

**Main declarations**

- `ProbabilityTheory.iidSampleMeasure`, `ProbabilityTheory.iidSampleMeasure_def`, `ProbabilityTheory.instIsProbabilityMeasureIidSampleMeasure`, `ProbabilityTheory.iidSampleMeasure_pi`.
- `ProbabilityTheory.foldIndices`, `ProbabilityTheory.compFoldIndices`, `ProbabilityTheory.sum_eq_sum_foldIndices`.
- `ProbabilityTheory.mCompFold`, `ProbabilityTheory.mCompFold_le`, `ProbabilityTheory.measurable_eval_mCompFold_of_ne`, `ProbabilityTheory.measurable_comp_restrict_compFold`.
- `ProbabilityTheory.indep_foldIndices_mCompFold`, `ProbabilityTheory.indep_eval_mCompFold_of_mem`.
- `ProbabilityTheory.condExp_mCompFold_eval_comp_ae_eq`, `ProbabilityTheory.condExp_mCompFold_ae_eq_integral`, `ProbabilityTheory.condExp_mCompFold_ae_eq_integral_iidSample`.
- `ProbabilityTheory.integral_mul_condExp_mCompFold`, `ProbabilityTheory.integral_mul_mCompFold_eq_integral`, `ProbabilityTheory.integral_mul_eq_integral_of_ne_mem_foldIndices`, `ProbabilityTheory.integral_mul_eq_zero_of_ne_mem_foldIndices`.
- `ProbabilityTheory.exists_crossFitSample_witness`.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [Chernozhukov, Chetverikov, Demirer et al. 2017](https://doi.org/10.1111/ectj.12097), *Double/debiased machine learning for treatment and structural parameters*


### Degenerate Order-2 $U$-Statistics, Hilbert–Schmidt Spectral Expansion, and Weak Limits

`PaperLib.Statistics.Asymptotic.DegenerateUStatistic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/DegenerateUStatistic.lean) · 9 public theorems · 2 definitions · 1,478 lines

$L^2$ variance formula, separable-free Hilbert–Schmidt spectral expansion, and weighted chi-square weak limit theorems for degenerate symmetric order-$2$ $U$-statistics `ProbabilityTheory.orderedUStatistic` under product probability laws $\mu^{\otimes n}$.

**Main declarations**

- `ProbabilityTheory.integral_sq_orderedUStatistic_of_degenerate`, `ProbabilityTheory.integral_mul_orderedUStatistic_sq_le_of_degenerate`: exact $L^2$ variance and uniform $4 \int h^2\,\mathrm{d}\mu^{\otimes 2}$ bound.
- `ProbabilityTheory.exists_spectralExpansion_of_isSymmetricKernel`: separable-free spectral expansion in $L^2(\mu^{\otimes 2})$.
- `ProbabilityTheory.tendstoInDistribution_mul_orderedUStatistic_of_spectralExpansion`, `ProbabilityTheory.tendstoInDistribution_mul_orderedUStatistic_degenerate`, `ProbabilityTheory.tendstoInDistribution_mul_orderedUStatistic_prod_degenerate`: weighted chi-square weak limit theorems for $n U_n(h)$ and product kernels $h_X \otimes h_Y$.
- `ProbabilityTheory.rademacherPairProd_deg_var_witness`, `ProbabilityTheory.tendstoInDistribution_rademacherPairProd_degenerate_witness`, `ProbabilityTheory.nonDegenerate_abs_var_diverges_witness`: Rademacher variance, $Z^2 - 1$ limit, and sharpness witnesses.

**Sources**: [Serfling 1980](https://doi.org/10.1002/9780470316481), *Approximation Theorems of Mathematical Statistics*; [Koroljuk & Borovskich 1994](https://doi.org/10.1007/978-94-017-3515-5), *Theory of U-Statistics*; Lee 1990, *U-Statistics: Theory and Practice*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*


### Multivariate Delta Method, Slutsky Perturbations, and Tightness in Normed Spaces

`PaperLib.Statistics.Asymptotic.DeltaMethod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/DeltaMethod.lean) · 10 public theorems · 0 definitions · 528 lines

This module develops asymptotic distributional calculus for sequences and filter-indexed families of random elements taking values in real normed spaces across varying probability spaces `(Ω i, μ i)`:

1. **Normed-space Slutsky perturbation lemmas**: stability of `MeasureTheory.TendstoInDistribution` under additive and subtractive `o_P(1)` perturbations `V i` (`μ i {ω | ε ≤ ‖V i ω‖} → 0`) across varying probability spaces `(Ω i, μ i)`.
2. **Multivariate Fréchet delta method**: asymptotic normality and general distributional transfer `a i • (φ (X i ω) - φ x₀) → D (Y ω')` from `a i • (X i ω - x₀) → Y` when `a i → +∞` and `HasFDerivAt φ D x₀`, together with scalar-gradient `ProbabilityTheory.gaussianReal` and Jacobian-matrix `ProbabilityTheory.multivariateGaussian` specializations.
3. **Asymptotic norm tightness (`O_P(1)`) and non-vanishing (`not o_P(1)`)**: uniform upper tail bounds `μ i {ω | M < ‖W i ω‖} ≤ ENNReal.ofReal δ` and liminf lower tail bounds `μ' {ω' | Z ω' ≠ 0} - ENNReal.ofReal δ ≤ l.liminf (fun i ↦ μ i {ω | c < ‖W i ω‖})` from convergence in distribution.

**Main declarations**

- `MeasureTheory.tendstoInDistribution_add_of_tendstoInProbability`, `MeasureTheory.tendstoInDistribution_sub_of_tendstoInProbability`: additive and subtractive normed-space Slutsky perturbation lemmas across varying probability spaces.
- `MeasureTheory.tendstoInDistribution_smul_fderiv_of_hasFDerivAt`, `MeasureTheory.tendstoInDistribution_smul_fderiv_of_aemeasurable_comp`: multivariate Fréchet delta method in real normed Borel spaces.
- `ProbabilityTheory.tendstoInDistribution_smul_fderiv_gaussianReal`, `ProbabilityTheory.tendstoInDistribution_smul_fderiv_multivariateGaussian`: scalar-gradient and rectangular-Jacobian Gaussian delta methods.
- `MeasureTheory.tendstoInDistribution_norm_tight`, `MeasureTheory.tendstoInDistribution_norm_pos_liminf`, `MeasureTheory.exists_pos_liminf_measure_norm_gt_of_ne_zero`, `MeasureTheory.tendstoInDistribution_norm_not_vanishing`: weak-convergence norm tightness (`O_P(1)`) and non-vanishing (`not o_P(1)`) tail bounds.

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Oehlert 1992](https://doi.org/10.1080/00031305.1992.10475842), *A Note on the Delta Method*; [Pinelis & Molzon 2016](https://doi.org/10.1214/16-ejs1133), *Optimal-order bounds on the rate of convergence to normality in the multivariate delta method*


### Second-Order Delta-Method Bias, Bias Correction, and Jensen Upward Bias

`PaperLib.Statistics.Asymptotic.DeltaMethodBias` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/DeltaMethodBias.lean) · 33 public theorems · 2 definitions · 1,473 lines

Flags: 2 formalization caveats

Finite-sample second-order delta-method bias theory for sample means of i.i.d. real random variables, the second-order bias-corrected plug-in estimator, and strict Jensen upward bias for inverse and negative-power functionals (under standard Lean axioms):

1. `ProbabilityTheory.sampleVarOfMean` (`unbiasedSampleVariance x / (Fintype.card ι : ℝ)`), with invariances, measurability, `variance_sampleMean_eq_div`, and exact unbiasedness.
2. Higher central moments of `sampleMean` and `sampleVarOfMean`: exact third-moment identity, fourth-moment bounds, third absolute moment bound, second-moment bounds on `sampleVarOfMean`, and exact covariance identity.
3. `ProbabilityTheory.deltaMethodBiasCorrected`, `O(m⁻¹)` uncorrected bound, `O(m⁻³/²)` Taylor expansion and `C³` bias-correction bound, and `O(m⁻²)` `C⁴` bias-correction bound.
4. Jensen upward bias `integral_inv_add_ge`, `integral_inv_add_strict_lt_of_variance_pos`, `integral_rpow_neg_add_ge`, `integral_rpow_neg_add_strict_lt_of_variance_pos`, and the two-point witness `exists_twoPoint_inv_bias_strict`.

**Public declarations** (extracted from source; the module docstring lists none)

`sampleVarOfMean`, `sampleVarOfMean_nonneg`, `sampleVarOfMean_const_mul`, `measurable_sampleVarOfMean`, `sampleVarOfMean_eq_sum_div`, `variance_sampleMean_eq_sum_div`, `variance_sampleMean_eq_div`, `integral_sampleVarOfMean_eq_variance_sampleMean`, `integral_sampleMean_sub_pow_three_eq`, `integral_sampleMean_sub_pow_four_le_of_variance_le`, `integral_sampleMean_sub_pow_four_le`, `integral_abs_sampleMean_sub_pow_three_le`, `integral_sampleVarOfMean_sq_le`, `integral_sampleVarOfMean_sq_le_four_div`, `integral_sub_sampleMean_mul_sampleVarOfMean_eq`, `deltaMethodBiasCorrected`, `abs_integral_comp_sampleMean_sub_le`, `abs_integral_comp_sampleMean_sub_taylor_le`, `abs_integral_deltaMethodBiasCorrected_sub_le`, `abs_integral_deltaMethodBiasCorrected_sub_le_of_contDiff_four`, `integral_rpow_neg_add_ge`, `integral_rpow_neg_add_strict_lt_of_variance_pos`, `integral_inv_add_ge`, `integral_inv_add_strict_lt_of_variance_pos`, `exists_twoPoint_inv_bias_strict`

**Sources**: [Lehmann 1999](https://doi.org/10.1007/b98855), *Elements of Large-Sample Theory*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Oehlert 1992](https://doi.org/10.1080/00031305.1992.10475842), *A Note on the Delta Method*; [Quenouille 1956](https://doi.org/10.1093/biomet/43.3-4.353), *Notes on Bias in Estimation*


### Empirical Characteristic Functions, Weighted GMM Efficiency, and Cramér–Rao Dominance

`PaperLib.Statistics.Asymptotic.EmpiricalCharFun` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/EmpiricalCharFun.lean) · 68 public theorems · 11 definitions · 997 lines

Flags: 5 formalization caveats

This module develops finite-grid empirical characteristic function (ECF) covariance calculus, weighted generalized method of moments (GMM) sandwich efficiency, Kronecker-separable information factorization, nonparametric Stein location-score Fisher efficiency bounds, Cramér–Rao Loewner dominance for time-series covariance matrices, and multi-lag block characteristic function factorization.

**Main declarations**

- `ProbabilityTheory.empiricalCharFun`, `ProbabilityTheory.ecfMomentScore`, `ProbabilityTheory.ecfCovKernel`, `ProbabilityTheory.ecfCovMatrix`, `ProbabilityTheory.ecfCovKernel_eq_integral`, `ProbabilityTheory.star_ecfCovKernel`, `ProbabilityTheory.isHermitian_ecfCovMatrix`, `ProbabilityTheory.posSemidef_ecfCovMatrix`: empirical characteristic function, centered Fourier moment score, Hermitian covariance kernel, and positive semidefiniteness of the discrete ECF covariance matrix.
- `ProbabilityTheory.gmmQuadForm`, `ProbabilityTheory.gmmHessian`, `ProbabilityTheory.gmmScoreCov`, `ProbabilityTheory.gmmSandwichCov`, `ProbabilityTheory.gmmSandwichCov_self`, `ProbabilityTheory.posSemidef_gmmSandwichCov_sub_optimal`: weighted GMM quadratic form, sandwich covariance matrix, optimal weighting collapse, and Gauss–Markov Loewner optimality.
- `ProbabilityTheory.separableJacobian`, `ProbabilityTheory.kronecker_inv`, `ProbabilityTheory.isHermitian_kronecker_inv`, `ProbabilityTheory.separableJacobian_conjTranspose_mul_kronecker_inv_mul`, `ProbabilityTheory.re_dotProduct_mulVec_inv_pos`, `ProbabilityTheory.im_dotProduct_mulVec_inv_eq_zero`, `ProbabilityTheory.inv_separableJacobian_conjTranspose_mul_kronecker_inv_mul`: Kronecker-product inversion and exact factorization of separable Jacobian information matrices.
- `InformationTheory.HasLocationScore.integral_cexp_mul_score`, `ProbabilityTheory.ecfLocationDeriv`, `ProbabilityTheory.integral_norm_score_sub_ecf_sq_eq`, `ProbabilityTheory.ecf_info_le_locationFisherInfo`, `ProbabilityTheory.posSemidef_variance_inv_sub_fisher_inv_smul`, `ProbabilityTheory.posDef_variance_inv_sub_fisher_inv_smul_of_not_gaussian`, `ProbabilityTheory.posDef_variance_inv_sub_fisher_inv_smul_iff`: Fourier integration by parts for Stein location scores, discrete ECF Fisher information bound, and Cramér–Rao Loewner dominance with Gaussian rigidity.
- `ProbabilityTheory.blockCharFun`, `ProbabilityTheory.blockCharFun_eq_prod_of_iIndepFun`: multi-lag block characteristic functions and product factorization under independence.
- `ProbabilityTheory.not_exists_bimodalGaussianMixture_eq_gaussianReal`, `ProbabilityTheory.posDef_cramerRao_gap_bimodalGaussianMixture`, `ProbabilityTheory.cramerRao_gap_gaussianReal_eq_zero`, `ProbabilityTheory.posDef_ecfCovMatrix_gaussianReal_onePoint`: nontrivial Gaussian, bimodal mixture, and positive-definite grid witnesses.

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Feuerverger & McDunnough 1981](https://doi.org/10.1111/j.2517-6161.1981.tb01143.x), *On the Efficiency of Empirical Characteristic Function Procedures*; [Csörgő 1981](https://doi.org/10.1007/bf00535160), *Multivariate empirical characteristic functions*; [Hansen 1982](https://doi.org/10.2307/1912775), *Large Sample Properties of Generalized Method of Moments Estimators*; [Carrasco & Florens 2000](https://doi.org/10.1017/s0266466600166010), *Generalization of GMM to a Continuum of Moment Conditions*


### One-Dimensional Empirical Likelihood and Wilks' Theorem

`PaperLib.Statistics.Asymptotic.EmpiricalLikelihood` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/EmpiricalLikelihood.lean) · 41 public theorems · 10 definitions · 1,189 lines

Flags: 6 formalization caveats

This module formalizes Owen's (1988, 1990) one-dimensional empirical likelihood method for a finite tuple of real estimating-equation or pseudo-value observations `v : ι → ℝ`:

1. **Simplex likelihood maximum at uniform weights**: for any nonnegative weight vector `p : ι → ℝ` on a nonempty finite index type `ι` with `∑ i, p i = 1`, the scaled product satisfies `∏ i, (Fintype.card ι : ℝ) * p i ≤ 1` (`ProbabilityTheory.prod_card_mul_le_one_of_sum_eq_one`), equivalently `∏ i, p i ≤ (Fintype.card ι : ℝ)⁻¹ ^ Fintype.card ι` (`ProbabilityTheory.prod_le_inv_card_pow_of_sum_eq_one`), attained at the uniform weights `p i = (Fintype.card ι : ℝ)⁻¹` (`ProbabilityTheory.prod_uniform_eq_inv_card_pow`).
2. **Empirical likelihood moments, dual score, Gibbs optimality, and multiplier uniqueness**: empirical first and second moments `ProbabilityTheory.empLikMean` and `ProbabilityTheory.empLikSecondMoment`, the dual score function `ProbabilityTheory.empLikScore`, dual weights `ProbabilityTheory.empLikWeight`, and the dual multiplier predicate `ProbabilityTheory.IsEmpLikMultiplier`. Whenever `t` is an empirical likelihood multiplier, the dual weights are strictly positive, sum to `1`, satisfy the moment constraint `∑ i, empLikWeight v t i * v i = 0`, globally maximize `∏ i, (Fintype.card ι : ℝ) * p i` over all probability weights `p` satisfying `∑ i, p i * v i = 0` (`ProbabilityTheory.IsEmpLikMultiplier.prod_card_mul_le`), and are unique whenever `0 < empLikSecondMoment v` (`ProbabilityTheory.IsEmpLikMultiplier.eq_of_empLikSecondMoment_pos`).
3. **Quantitative multiplier existence and deterministic Taylor remainder bound**: under `0 < empLikSecondMoment v`, `∀ i, |v i| ≤ M`, and `M * |empLikMean v| ≤ empLikSecondMoment v / 4`, a unique dual multiplier `t` exists with `|t| ≤ 2 * |empLikMean v| / empLikSecondMoment v`, `∀ i, |t * v i| ≤ 1 / 2`, and `|t - empLikMean v / empLikSecondMoment v| ≤ 8 * M * (empLikMean v) ^ 2 / (empLikSecondMoment v) ^ 2` (`ProbabilityTheory.exists_isEmpLikMultiplier_of_bound`), yielding an explicit bound on the deviation `|empLikWilksStat v - empLikSelfNormSq v|` between the empirical likelihood Wilks statistic and the self-normalized squared `t`-statistic (`ProbabilityTheory.abs_empLikWilksStat_sub_empLikSelfNormSq_le`).
4. **Asymptotic $\chi^2_1$ Wilks limit theorem for pseudo-value arrays**: for any triangular array `V : (n : ℕ) → Ω n → Fin (n + 1) → ℝ` whose scaled sample mean `√(n + 1) * empLikMean (V n ω)` converges in distribution to `gaussianReal 0 ⟨σSq, _⟩` (`0 < σSq`), whose empirical second moment `empLikSecondMoment (V n ω)` converges in probability to `σSq`, and whose maximum `max_i |V n ω i| / √(n + 1)` vanishes in probability, the self-normalized square `empLikSelfNormSq (V n ω)` converges in distribution to `chiSquaredMeasure 1` (`ProbabilityTheory.tendstoInDistribution_empLikSelfNormSq`), the Taylor remainder `|empLikWilksStat (V n ω) - empLikSelfNormSq (V n ω)|` vanishes in probability (`ProbabilityTheory.tendsto_measureReal_abs_empLikWilksStat_sub_empLikSelfNormSq_ge`), and the empirical likelihood Wilks statistic `empLikWilksStat (V n ω)` converges in distribution to `chiSquaredMeasure 1` (`ProbabilityTheory.tendstoInDistribution_empLikWilksStat`).

**Main declarations**

- `ProbabilityTheory.prod_card_mul_le_one_of_sum_eq_one`, `ProbabilityTheory.prod_le_inv_card_pow_of_sum_eq_one`, `ProbabilityTheory.prod_uniform_eq_inv_card_pow`
- `ProbabilityTheory.empLikMean`, `ProbabilityTheory.empLikSecondMoment`, `ProbabilityTheory.empLikScore`, `ProbabilityTheory.empLikWeight`, `ProbabilityTheory.IsEmpLikMultiplier`
- `ProbabilityTheory.IsEmpLikMultiplier.empLikWeight_pos`, `ProbabilityTheory.IsEmpLikMultiplier.sum_empLikWeight_eq_one`, `ProbabilityTheory.IsEmpLikMultiplier.sum_empLikWeight_mul_eq_zero`, `ProbabilityTheory.IsEmpLikMultiplier.prod_card_mul_le`, `ProbabilityTheory.IsEmpLikMultiplier.eq_of_empLikSecondMoment_pos`
- `ProbabilityTheory.exists_isEmpLikMultiplier_of_bound`, `ProbabilityTheory.empLikLambda`, `ProbabilityTheory.empLikLogRatio`, `ProbabilityTheory.empLikRatio`, `ProbabilityTheory.empLikWilksStat`, `ProbabilityTheory.empLikSelfNormSq`, `ProbabilityTheory.abs_empLikWilksStat_sub_empLikSelfNormSq_le`
- `ProbabilityTheory.tendstoInDistribution_empLikSelfNormSq`, `ProbabilityTheory.tendsto_measureReal_abs_empLikWilksStat_sub_empLikSelfNormSq_ge`, `ProbabilityTheory.tendstoInDistribution_empLikWilksStat`
- `ProbabilityTheory.empLikWilksStat_pair_neg_one_one`, `ProbabilityTheory.exists_isEmpLikMultiplier_pair_neg_one_three`

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [Owen 1988](https://doi.org/10.1093/biomet/75.2.237), *Empirical Likelihood Ratio Confidence Intervals for a Single Functional*; [Owen 1990](https://doi.org/10.1214/aos/1176347494), *Empirical Likelihood Ratio Confidence Regions*


### Triangular-Array Wilks Asymptotics for Empirical, Adjusted, and Transformed Empirical Likelihood

`PaperLib.Statistics.Asymptotic.EmpiricalLikelihood.Asymptotic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/EmpiricalLikelihood/Asymptotic.lean) · 21 public theorems · 4 definitions · 1,389 lines

This module establishes the triangular-array Wilks $\chi^2_1$ asymptotic theory for Owen's profile empirical likelihood (EL), Chen–Variyath–Abraham's adjusted empirical likelihood (AEL), Jing–Tsao–Zhou's transformed empirical likelihood (TEL), and Stewart–Ning's transformed adjusted empirical likelihood (TAEL), together with Lagrange multiplier consistency, Studentized scale-ratio transfer, and asymptotic $(1 - \alpha)$ confidence-region coverage under standard Lean axioms.

**Main declarations**

- Extended-real statistics: `PaperLib.ProbabilityTheory.aelLogLikRatioEReal`, `PaperLib.ProbabilityTheory.aelLogLikRatioEReal_def`, `PaperLib.ProbabilityTheory.telLogLikRatioEReal`, `PaperLib.ProbabilityTheory.telLogLikRatioEReal_def`, `PaperLib.ProbabilityTheory.taelLogLikRatioEReal`, `PaperLib.ProbabilityTheory.taelLogLikRatioEReal_def`, `PaperLib.ProbabilityTheory.aelLogLikRatioEReal_of_pos`, `PaperLib.ProbabilityTheory.aelLogLikRatioEReal_le_ofReal_iff`, `PaperLib.ProbabilityTheory.telLogLikRatioEReal_of_pos`, `PaperLib.ProbabilityTheory.telLogLikRatioEReal_le_ofReal_iff`, `PaperLib.ProbabilityTheory.taelLogLikRatioEReal_of_pos`, `PaperLib.ProbabilityTheory.taelLogLikRatioEReal_le_ofReal_iff`.
- Triangular-array feasibility, multiplier consistency, and Wilks $\chi^2_1$ theorems: `PaperLib.ProbabilityTheory.tendsto_measureReal_empLikProfile_eq_zero`, `PaperLib.ProbabilityTheory.tendsto_measureReal_empLikLambda_ge`, `PaperLib.ProbabilityTheory.tendstoInDistribution_empLikWilksStat_scaled`, `PaperLib.ProbabilityTheory.tendsto_measureReal_aelLambda_ge`, `PaperLib.ProbabilityTheory.tendstoInDistribution_aelLogLikRatio_chiSquared`, `PaperLib.ProbabilityTheory.tendstoInDistribution_telLogLikRatio_chiSquared`, `PaperLib.ProbabilityTheory.tendstoInDistribution_taelLogLikRatio_chiSquared`.
- Studentized scale-ratio transfer and coverage: `PaperLib.ProbabilityTheory.tendstoInDistribution_div_mul_chiSquared`, `PaperLib.ProbabilityTheory.tendsto_measureReal_empLogLikRatioEReal_le_quantile`, `PaperLib.ProbabilityTheory.tendsto_measureReal_aelLogLikRatioEReal_le_quantile`, `PaperLib.ProbabilityTheory.tendsto_measureReal_telLogLikRatioEReal_le_quantile`, `PaperLib.ProbabilityTheory.tendsto_measureReal_taelLogLikRatioEReal_le_quantile`.

**Literature-linked results**

- *theorem, exact match* — Triangular-array Wilks chi-squared_1 convergence and asymptotic confidence-region coverage for profile empirical likelihood. (2 declarations; Owen 1988)
- *theorem, exact match* — Wilks chi-squared_1 convergence and asymptotic coverage for adjusted empirical likelihood (AEL). (2 declarations; Chen, Variyath & Abraham 2008)
- *theorem, exact match* — Wilks chi-squared_1 convergence and asymptotic coverage for transformed and transformed-adjusted empirical likelihood (TEL/TAEL). (4 declarations; Jing, Tsao & Zhou 2017)

**Sources**: [Owen 2001](https://doi.org/10.1201/9781420036152), *Empirical Likelihood*; [Owen 1988](https://doi.org/10.1093/biomet/75.2.237), *Empirical Likelihood Ratio Confidence Intervals for a Single Functional*; [Chen, Variyath & Abraham 2008](https://doi.org/10.1198/106186008x321068), *Adjusted Empirical Likelihood and its Properties*; [Jing, Tsao & Zhou 2017](https://doi.org/10.1002/cjs.11328), *Transforming the empirical likelihood towards better accuracy*


### Profile Empirical Likelihood, Adjusted Empirical Likelihood, and Transformed Empirical Likelihood

`PaperLib.Statistics.Asymptotic.EmpiricalLikelihood.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/EmpiricalLikelihood/Basic.lean) · 53 public theorems · 11 definitions · 1,179 lines

Foundational theory extending `PaperLib.Statistics.Asymptotic.EmpiricalLikelihood` with the primal simplex profile empirical likelihood, extended-real `ℝ≥0∞` log-likelihood ratios, Chen–Variyath–Abraham's adjusted empirical likelihood (AEL, 2008), Jing–Tsao–Zhou's transformed empirical likelihood (TEL, 2017), and Stewart–Ning's transformed adjusted empirical likelihood (TAEL, 2020):

1. **Primal profile empirical likelihood and extended-real `ℝ≥0∞` ratio (`empLikProfile`, `empLikProfileRatio`, `empLogLikRatioEReal`)**: supremum of probability-simplex weights satisfying the zero-mean constraint `∑ i, p i * w i = 0`, AM-GM upper bound and attainment from `PaperLib.Statistics.Asymptotic.EmpiricalLikelihood`, strict positivity iff `w = 0` or `w` is two-sided, convex-hull feasibility `empLikProfile_pos_of_mean_lt_sq`, general two-sided multiplier existence for `IsEmpLikMultiplier`, exact primal-dual agreement with `empLikWeight` / `empLikRatio` / `empLikWilksStat`, extended-real `⊤` guard at infeasible configurations, and Borel measurability `measurable_empLikProfile` via `measurable_empLikLambda`.
2. **Adjusted empirical likelihood (`aelAugment`, `aelProfile`, `aelRatio`, `aelLogLikRatio`)**: artificial pseudo-observation `-a * empLikMean w` appended via `Fin.snoc`, guaranteeing strictly positive profile likelihood, `IsEmpLikMultiplier` existence, and Borel measurability for every sample configuration when `0 < n` and `0 < a`.
3. **Transformed empirical likelihood (`telTransform`, `telLogLikRatio`, `taelLogLikRatio`)**: calibration `ℓ ↦ ℓ * max (1 - ℓ / n) (1 - γ)`, piecewise forms, nonnegativity, upper bound by `empLikWilksStat` and `aelLogLikRatio`, quadratic closeness `|telTransform n γ ℓ - ℓ| ≤ ℓ ^ 2 / n`, strict monotonicity and bijectivity on `[0, ∞)` for `γ ≤ 1 / 2`, sharpness failure of strict monotonicity for `1 / 2 < γ`, and Borel measurability.

**Main declarations**

- Primal profile empirical likelihood and `empLikWilksStat` bridges: `PaperLib.ProbabilityTheory.empLikProfile`, `PaperLib.ProbabilityTheory.empLikProfile_def`, `PaperLib.ProbabilityTheory.empLikProfile_nonneg`, `PaperLib.ProbabilityTheory.empLikProfile_le_inv_card_pow`, `PaperLib.ProbabilityTheory.empLikProfile_eq_inv_card_pow_of_sum_eq_zero`, `PaperLib.ProbabilityTheory.empLikProfile_zero`, `PaperLib.ProbabilityTheory.empLikProfile_pos_iff`, `PaperLib.ProbabilityTheory.empLikProfile_pos_of_mean_lt_sq`, `PaperLib.ProbabilityTheory.empLikSecondMoment_pos_iff`, `PaperLib.ProbabilityTheory.exists_isEmpLikMultiplier_of_two_sided`, `PaperLib.ProbabilityTheory.exists_isEmpLikMultiplier_of_pos`, `PaperLib.ProbabilityTheory.empLikProfile_eq_of_isEmpLikMultiplier`, `PaperLib.ProbabilityTheory.empLikProfile_pos_of_isEmpLikMultiplier`, `PaperLib.ProbabilityTheory.empLikProfileRatio`, `PaperLib.ProbabilityTheory.empLikProfileRatio_def`, `PaperLib.ProbabilityTheory.empLikProfileRatio_nonneg`, `PaperLib.ProbabilityTheory.empLikProfileRatio_le_one`, `PaperLib.ProbabilityTheory.empLikProfileRatio_eq_empLikRatio_of_pos`, `PaperLib.ProbabilityTheory.empLikWilksStat_eq_two_sum_log`, `PaperLib.ProbabilityTheory.empLikWilksStat_eq_neg_two_mul_log_of_pos`, `PaperLib.ProbabilityTheory.empLikWilksStat_eq_zero_of_empLikProfile_eq_zero`, `PaperLib.ProbabilityTheory.empLikWilksStat_nonneg`, `PaperLib.ProbabilityTheory.empLikWilksStat_zero`, `PaperLib.ProbabilityTheory.empLogLikRatioEReal`, `PaperLib.ProbabilityTheory.empLogLikRatioEReal_def`, `PaperLib.ProbabilityTheory.empLogLikRatioEReal_of_pos`, `PaperLib.ProbabilityTheory.empLogLikRatioEReal_of_eq_zero`, `PaperLib.ProbabilityTheory.empLogLikRatioEReal_toReal_eq_empLikWilksStat`, `PaperLib.ProbabilityTheory.measurable_empLikProfile`.
- Adjusted empirical likelihood: `PaperLib.ProbabilityTheory.aelAugment`, `PaperLib.ProbabilityTheory.aelAugment_def`, `PaperLib.ProbabilityTheory.aelAugment_castSucc`, `PaperLib.ProbabilityTheory.aelAugment_last`, `PaperLib.ProbabilityTheory.aelProfile`, `PaperLib.ProbabilityTheory.aelProfile_def`, `PaperLib.ProbabilityTheory.aelRatio`, `PaperLib.ProbabilityTheory.aelRatio_def`, `PaperLib.ProbabilityTheory.aelLogLikRatio`, `PaperLib.ProbabilityTheory.aelLogLikRatio_def`, `PaperLib.ProbabilityTheory.aelProfile_pos`, `PaperLib.ProbabilityTheory.aelLogLikRatio_nonneg`, `PaperLib.ProbabilityTheory.exists_ael_multiplier`, `PaperLib.ProbabilityTheory.measurable_aelLogLikRatio`.
- Transformed empirical likelihood: `PaperLib.ProbabilityTheory.telTransform`, `PaperLib.ProbabilityTheory.telTransform_def`, `PaperLib.ProbabilityTheory.telTransform_zero_right`, `PaperLib.ProbabilityTheory.telLogLikRatio`, `PaperLib.ProbabilityTheory.telLogLikRatio_def`, `PaperLib.ProbabilityTheory.taelLogLikRatio`, `PaperLib.ProbabilityTheory.taelLogLikRatio_def`, `PaperLib.ProbabilityTheory.telTransform_eq_ite`, `PaperLib.ProbabilityTheory.telTransform_half_eq_ite`, `PaperLib.ProbabilityTheory.telTransform_nonneg`, `PaperLib.ProbabilityTheory.telTransform_le_self`, `PaperLib.ProbabilityTheory.abs_telTransform_sub_le`, `PaperLib.ProbabilityTheory.strictMonoOn_telTransform`, `PaperLib.ProbabilityTheory.not_strictMonoOn_telTransform_of_half_lt`, `PaperLib.ProbabilityTheory.bijOn_telTransform_Ici`, `PaperLib.ProbabilityTheory.telLogLikRatio_le_empLikWilksStat`, `PaperLib.ProbabilityTheory.taelLogLikRatio_le_aelLogLikRatio`, `PaperLib.ProbabilityTheory.measurable_telLogLikRatio`, `PaperLib.ProbabilityTheory.measurable_taelLogLikRatio`.

**Literature-linked results**

- *theorem, exact match* — Existence of empirical likelihood Lagrange multipliers, primal-dual profile identity, and Wilks statistic log-sum identity. (4 declarations; Owen 2001)
- *theorem, exact match* — Strict positivity of the adjusted empirical likelihood profile and universal existence of AEL Lagrange multipliers. (2 declarations; Chen, Variyath & Abraham 2008)

**Sources**: [Owen 2001](https://doi.org/10.1201/9781420036152), *Empirical Likelihood*; [Owen 1990](https://doi.org/10.1214/aos/1176347494), *Empirical Likelihood Ratio Confidence Regions*; [Qin & Lawless 1994](https://doi.org/10.1214/aos/1176325370), *Empirical Likelihood and General Estimating Equations*; [Chen, Variyath & Abraham 2008](https://doi.org/10.1198/106186008x321068), *Adjusted Empirical Likelihood and its Properties*; [Jing, Tsao & Zhou 2017](https://doi.org/10.1002/cjs.11328), *Transforming the empirical likelihood towards better accuracy*


### Gastwirth Lorenz Curves, Empirical Estimators, and Truncated-Mean Bahadur Asymptotics

`PaperLib.Statistics.Asymptotic.EmpiricalLikelihood.Lorenz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/EmpiricalLikelihood/Lorenz.lean) · 32 public theorems · 10 definitions · 1,486 lines

This module develops population and empirical Gastwirth Lorenz and generalized Lorenz curves on $\mathbb{R}$, establishes their $45^\circ$ equality-line bounds, defines plug-in empirical truncated variance estimators, and proves the Yang–Qin–Belinga-Hall (2012) Bahadur–quantile asymptotics for truncated sample means.

**Main declarations**

- `PaperLib.MeasureTheory.Measure.generalizedLorenzCurve`, `PaperLib.MeasureTheory.Measure.quantileLorenzCurve`, `PaperLib.MeasureTheory.Measure.lorenzCurve`: Gastwirth generalized Lorenz curve $\theta(t)$, quantile Lorenz integral $\int_0^t F^{-1}(u)\,du$, and normalized Lorenz curve $L(t) = \theta(t) / \mu$.
- `PaperLib.MeasureTheory.Measure.generalizedLorenzCurve_eq_quantileLorenzCurve_of_cdf_eq`, `generalizedLorenzCurve_eq_quantileLorenzCurve_of_noAtoms`, `generalizedLorenzCurve_nonneg`, `monotoneOn_generalizedLorenzCurve`: quantile integral representation, nonnegativity, and monotonicity on $[0, 1]$.
- `PaperLib.MeasureTheory.Measure.lorenzCurve_le_cdf_quantile`, `lorenzCurve_le_of_cdf_eq`, `lorenzCurve_le_of_noAtoms`, `quantileLorenzCurve_div_le`: $45^\circ$ equality-line bounds.
- `PaperLib.ProbabilityTheory.sampleQuantileOfFintype`, `empiricalGeneralizedLorenz`, `empiricalLorenz`, `measurable_sampleQuantileOfFintype`, `measurable_empiricalGeneralizedLorenz`, `measurable_empiricalLorenz`, `empiricalLorenz_le_empiricalCdf`: finite-sample empirical quantile and Lorenz estimators, measurability, and equality-line bound.
- `PaperLib.ProbabilityTheory.empiricalTruncatedVar`, `PaperLib.ProbabilityTheory.empiricalExcessTruncatedVar`: plug-in variance estimators for truncated and excess truncated observations.
- `PaperLib.ProbabilityTheory.truncated_variances_pos`, `tendstoInProbability_sqrt_mul_sampleQuantileOfFintype_sub_tight`, `tendstoInProbability_average_What_sq`, `tendstoInDistribution_inv_sqrt_sum_What`, `tendstoInProbability_inv_sqrt_max_What`, `tendstoInProbability_empiricalTruncatedVar`, `tendstoInProbability_empiricalExcessTruncatedVar`: asymptotic variance positivity, $\sqrt{n}$-tightness, truncated second-moment convergence, truncated-mean CLT, maximal-term negligibility, and plug-in variance consistency.

**Literature-linked results**

- *theorem, exact match* — Equivalence of integral and quantile representations of the generalized Lorenz curve and 45-degree equality-line upper bounds. (3 declarations; Gastwirth 1971)
- *theorem, exact match* — Root-n quantile tightness, asymptotic normality of truncated-mean empirical likelihood estimating terms, and consistency of plug-in truncated variance estimators. (4 declarations; Qin, Yang & Belinga-Hall 2012)

**Sources**: [Gastwirth 1971](https://doi.org/10.2307/1909675), *A General Definition of the Lorenz Curve*; [Qin, Yang & Belinga-Hall 2012](https://doi.org/10.1007/s10463-012-0355-z), *Empirical likelihood-based inferences for the Lorenz curve*; [Owen 2001](https://doi.org/10.1201/9781420036152), *Empirical Likelihood*


### Multivariate Differentiability in Quadratic Mean

`PaperLib.Statistics.Asymptotic.FiducialAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/FiducialAsymptotics.lean) · 2 public theorems · 1 definitions · 583 lines

This module formalizes multivariate differentiability in quadratic mean (DQM) for parametric families of probability measures on a measurable space (van der Vaart, *Asymptotic Statistics*, 1998, Chapter 7), together with a cubic Taylor-remainder sufficiency criterion and a proof that every nondegenerate multivariate Gaussian location family is differentiable in quadratic mean. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Statistics.QuadraticMeanDifferentiableAt`: structure bundling the conditions for a parametric family `P : EuclideanSpace ℝ I₀ → Measure Ω` to be differentiable in quadratic mean at `θ₀` with score `score : Ω → EuclideanSpace ℝ I₀` and positive-definite Fisher information matrix `I₀_mat : Matrix I₀ I₀ ℝ`.

**Main results**

- `PaperLib.Statistics.quadraticMeanDifferentiableAt_of_taylor_remainder`: sufficiency criterion deriving `QuadraticMeanDifferentiableAt` from a cubic `L²(P θ₀)` square-root Radon–Nikodym remainder bound near `0`.
- `PaperLib.Statistics.multivariateGaussian_quadraticMeanDifferentiableAt`: every nondegenerate multivariate Gaussian location family `θ ↦ ProbabilityTheory.multivariateGaussian θ S` with positive-definite covariance `S` is differentiable in quadratic mean at every `θ₀` with score `ω ↦ S⁻¹.toEuclideanLin (ω - θ₀)` and Fisher information matrix `S⁻¹`.

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*


### Domain-Scoped i.i.d. Fiducial Bernstein–von Mises Conditions

`PaperLib.Statistics.Asymptotic.FiducialConditions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/FiducialConditions.lean) · 15 public theorems · 8 definitions · 1,158 lines

This module defines `PaperLib.Statistics.FiducialBvMConditions`, formalizing the domain-scoped, density-coupled i.i.d. regularity bundle for the localized generalized fiducial Bernstein–von Mises theorem:

1. Every parametric quantity and assumption is scoped to an open parameter domain `paramDomain : Set (EuclideanSpace ℝ I₀)` containing `Metric.closedBall θ₀ D`.
2. A single i.i.d. sampling experiment `P₀ : EuclideanSpace ℝ I₀ → Measure Ω₀` is coupled explicitly to the per-observation density `p₀ · θ` (`θ ∈ paramDomain`) via `P₀ θ = dataRef₀.withDensity (fun x ↦ ENNReal.ofReal (p₀ x θ))` with `SigmaFinite dataRef₀` and joint measurability on `Ω₀ × paramDomain`; sample-size-`m n` likelihoods `∏ k : Fin (m n), p₀ (ω k) θ` induce the `m n`-fold product measure `Measure.pi fun _ : Fin (m n) ↦ P₀ θ`.
3. Both split likelihood factors `p₁ n · θ` and `p₂ n · θ` induce genuine finite measures `P^1_θ` and `P^2_θ` with respect to `Measure.pi fun _ : Fin (m n) ↦ dataRef₀` for every `θ ∈ paramDomain`, and the dominating majorant `γ` is nonnegative and Lebesgue integrable.
4. Assumption A5 includes both the `P^⊗(m n)_θ` and `P^1_θ` exponential test error bounds with the rate factor `m n * min (dist θ θ₀ ^ 2) 1`.

**Main declarations**

- `PaperLib.Statistics.FiducialBvMConditions`: i.i.d., domain-scoped, density-coupled regularity bundle for Assumptions A1–A5.
- `PaperLib.Statistics.FiducialBvMConditions.P`, `PaperLib.Statistics.FiducialBvMConditions.dataRef`, `PaperLib.Statistics.FiducialBvMConditions.r`, `PaperLib.Statistics.FiducialBvMConditions.score`, `PaperLib.Statistics.FiducialBvMConditions.p`: derived `m n`-fold product sampling measures, reference measures, local scaling rate `Real.sqrt (m n)`, additive score, and product likelihood.
- `PaperLib.Statistics.FiducialBvMConditions.posDef_fisher`, `PaperLib.Statistics.FiducialBvMConditions.hr_pos`, `PaperLib.Statistics.FiducialBvMConditions.hr_top`, `PaperLib.Statistics.FiducialBvMConditions.isProbabilityMeasure_sample`, `PaperLib.Statistics.FiducialBvMConditions.sample_eq_withDensity`, `PaperLib.Statistics.FiducialBvMConditions.measurable_p_indicator`, `PaperLib.Statistics.FiducialBvMConditions.shifted_mem_closedBall`, `PaperLib.Statistics.FiducialBvMConditions.shifted_mem_paramDomain`, `PaperLib.Statistics.FiducialBvMConditions.p_nonneg_of_mem`, `PaperLib.Statistics.FiducialBvMConditions.exists_exp_test_bound_of_dist`: structural properties and uniform outer-ball exponential test bounds under standard Lean axioms.

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Hannig, Iyer, Lai & Lee 2016](https://doi.org/10.1080/01621459.2016.1165102), *Generalized Fiducial Inference: A Review and New Results*; [Borgert & Hannig 2026](https://doi.org/10.1214/26-ba1618), *A Bernstein–von Mises Theorem for Generalized Fiducial Distributions*; [Hannig 2009](https://openalex.org/W2320340254), *On Generalized Fiducial Inference*


### Fréchet Antimean Consistency and Extrinsic Focal Projections

`PaperLib.Statistics.Asymptotic.FrechetAntimean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/FrechetAntimean.lean) · 43 public theorems · 11 definitions · 1,067 lines

Flags: 2 formalization caveats

This module develops the asymptotic consistency theory and extrinsic Hilbert-space geometry of Fréchet means and Fréchet antimeans (maximizers of expected squared distance) on compact metric spaces:

1. The Fréchet squared-distance criterion `frechetSqFun Q p = ∫ x, dist p x ^ 2 ∂Q`, its nonnegativity, evaluation on Dirac and finite weighted Dirac measures, and its bridge to `TauCeti.Probability.empiricalMeasure` and `ProbabilityTheory.sampleAvgCriterion`.
2. The Fréchet mean and Fréchet antimean predicates (`IsFrechetMean`, `IsFrechetAntimean`) and antimean solution set (`frechetAntimeanSet`), building on `ProbabilityTheory.frechetMeanSet` from `PaperLib.Statistics.Estimation.FrechetMean.Basic`.
3. Uniform Lipschitz continuity of `frechetSqFun Q` on compact metric spaces, nonemptiness and compactness of `frechetMeanSet Q` and `frechetAntimeanSet Q`, almost-sure uniform convergence of empirical Fréchet criteria (`ae_tendsto_sup_abs_frechetSqFun_empirical_zero`), and Ziezold / Patrangenaru–Guo–Yao strong consistency into `Metric.thickening` neighborhoods and unique population limits.
4. Extrinsic Hilbert-space geometry: nearest and farthest projection sets (`nearestProjSet`, `farthestProjSet`), nonfocal and $\alpha$-nonfocal loci (`IsNonfocal`, `IsAlphaNonfocal`), canonical projection selectors (`nearestProj`, `farthestProj`), the Hilbert-space variance–bias decomposition, identification of chordal Fréchet antimeans and means with farthest and nearest projections of the extrinsic mean, equivalence of $\alpha$-nonfocality of the extrinsic mean with uniqueness of the Fréchet antimean, and continuity of `farthestProj` on the $\alpha$-nonfocal locus.
5. Active non-vacuity witnesses on the unit circle in `EuclideanSpace ℝ (Fin 2)` contrasting a unique $\alpha$-nonfocal Fréchet antimean against a focal two-point distribution with multiple antimeans.

**Main declarations**

- `ProbabilityTheory.frechetSqFun`, `ProbabilityTheory.frechetSqFun_def`, `ProbabilityTheory.frechetSqFun_nonneg`, `ProbabilityTheory.frechetSqFun_dirac`, `ProbabilityTheory.frechetSqFun_sum_smul_dirac`, `ProbabilityTheory.frechetSqFun_empiricalMeasure_eq_sampleAvgCriterion`: Fréchet squared-distance criterion and empirical-measure bridge.
- `ProbabilityTheory.IsFrechetMean`, `ProbabilityTheory.IsFrechetAntimean`, `ProbabilityTheory.frechetAntimeanSet`, `ProbabilityTheory.isFrechetMean_iff_mem_frechetMeanSet`: Fréchet mean and antimean predicates and antimean set.
- `ProbabilityTheory.abs_frechetSqFun_sub_le`, `ProbabilityTheory.continuous_frechetSqFun`, `ProbabilityTheory.nonempty_frechetMeanSet`, `ProbabilityTheory.isCompact_frechetMeanSet`, `ProbabilityTheory.nonempty_frechetAntimeanSet`, `ProbabilityTheory.isCompact_frechetAntimeanSet`: Lipschitz continuity and compact existence.
- `ProbabilityTheory.ae_tendsto_sup_abs_frechetSqFun_empirical_zero`, `ProbabilityTheory.ae_eventually_frechetAntimeanSet_subset_thickening`, `ProbabilityTheory.ae_tendsto_of_mem_frechetAntimeanSet`, `ProbabilityTheory.ae_eventually_frechetMeanSet_subset_thickening`, `ProbabilityTheory.ae_tendsto_of_mem_frechetMeanSet`: almost-sure uniform convergence and strong consistency.
- `ProbabilityTheory.nearestProjSet`, `ProbabilityTheory.farthestProjSet`, `ProbabilityTheory.IsNonfocal`, `ProbabilityTheory.IsAlphaNonfocal`, `ProbabilityTheory.nearestProj`, `ProbabilityTheory.farthestProj`, `ProbabilityTheory.integral_norm_sub_sq_eq_add_norm_sq`, `ProbabilityTheory.frechetAntimeanSet_eq_preimage_farthestProjSet`, `ProbabilityTheory.frechetMeanSet_eq_preimage_nearestProjSet`, `ProbabilityTheory.isAlphaNonfocal_mean_iff_unique_frechetAntimean`, `ProbabilityTheory.continuousOn_farthestProj`: extrinsic Hilbert-space projection theory.
- `ProbabilityTheory.exists_frechetAntimean_circle_witnesses`: active non-vacuity witnesses on the unit circle in `EuclideanSpace ℝ (Fin 2)`.

**Sources**: [Patrangenaru & Ellingson 2015](https://doi.org/10.1201/b18969), *Nonparametric Statistics on Manifolds and Their Applications to Object Data Analysis*; [Bhattacharya & Bhattacharya 2012](https://doi.org/10.1017/cbo9781139094764), *Nonparametric Inference on Manifolds*; [Bhattacharya & Patrangenaru 2003](https://doi.org/10.1214/aos/1046294456), *Large sample theory of intrinsic and extrinsic sample means on manifolds*; [Patrangenaru, Yao & Guo 2016](https://doi.org/10.1007/978-3-319-41582-6_12), *Extrinsic Means and Antimeans*; [Wang, Patrangenaru & Guo 2020](https://doi.org/10.1016/j.jmva.2020.104600), *A Central Limit Theorem for extrinsic antimeans and estimation of Veronese–Whitney means and antimeans on planar Kendall shape spaces*; [Ziezold 1977](https://doi.org/10.1007/978-94-010-9910-3_63), *On Expected Figures and a Strong Law of Large Numbers for Random Elements in Quasi-Metric Spaces*


### Finite-Sample Kolmogorov Gaussian Perturbation Bounds and Confidence Intervals

`PaperLib.Statistics.Asymptotic.GaussianConfidence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/GaussianConfidence.lean) · 23 public theorems · 2 definitions · 585 lines

Flags: 1 formalization caveat

This module develops a reusable, universe-polymorphic finite-sample theory for the Kolmogorov distance of a real-valued random variable to the standard normal distribution `N(0, 1)`, stability of this distance under additive and studentized scale perturbations, and coverage error bounds for symmetric Gaussian confidence intervals constructed via `PaperLib.Statistics.gaussianQuantile`.

**Main definitions**

- `PaperLib.Statistics.kolmogorovGaussianDist`: Kolmogorov distance from the law of `T : Ω → ℝ` under a measure `P` to the standard normal distribution `gaussianReal 0 1`.
- `PaperLib.Statistics.gaussianConfidenceInterval`: symmetric two-sided Gaussian confidence interval `[center - z_{1 - α/2} * halfScale, center + z_{1 - α/2} * halfScale]`.

**Main results**

- `PaperLib.Statistics.bddAbove_range_abs_measureReal_le_sub_gaussianCDF`, `PaperLib.Statistics.kolmogorovGaussianDist_nonneg`, `PaperLib.Statistics.abs_measureReal_le_sub_gaussianCDF_le`, `PaperLib.Statistics.kolmogorovGaussianDist_le_iff`, `PaperLib.Statistics.kolmogorovGaussianDist_eq_zero_of_hasLaw`, `PaperLib.Statistics.kolmogorovGaussianDist_div_eq_zero_of_hasLaw`, `PaperLib.Statistics.abs_measureReal_lt_sub_gaussianCDF_le`: basic properties of the Gaussian Kolmogorov distance, exact Gaussian invariance, and strict-inequality tail approximation.
- `PaperLib.Statistics.abs_measureReal_add_le_sub_gaussianCDF_le`, `PaperLib.Statistics.kolmogorovGaussianDist_add_le`, `PaperLib.Statistics.kolmogorovGaussianDist_add_le_of_hasLaw_gaussian`, `PaperLib.Statistics.kolmogorovGaussianDist_le_of_abs_sub_le`, `PaperLib.Statistics.kolmogorovGaussianDist_div_scale_le`, `PaperLib.Statistics.kolmogorovGaussianDist_studentized_perturbation_le`: finite-sample Slutsky bounds for additive, scale-ratio, and combined studentized perturbations in Kolmogorov distance.
- `PaperLib.Statistics.mem_gaussianConfidenceInterval_iff`, `PaperLib.Statistics.mem_gaussianConfidenceInterval_iff_abs_div_le`, `PaperLib.Statistics.abs_measureReal_mem_gaussianConfidenceInterval_sub_le`, `PaperLib.Statistics.measureReal_mem_gaussianConfidenceInterval_eq_of_hasLaw`, `PaperLib.Statistics.tendsto_measureReal_mem_gaussianConfidenceInterval`, `PaperLib.Statistics.tendsto_abs_measureReal_mem_gaussianConfidenceInterval_sub`: membership characterizations, finite-sample coverage error guarantees, exact normal coverage, and asymptotic coverage under vanishing Kolmogorov distance.
- `PaperLib.Statistics.measureReal_mem_gaussianConfidenceInterval_stdGaussian_half`, `PaperLib.Statistics.kolmogorovGaussianDist_stdGaussian_add_const_bounds`: nontrivial witnesses on the standard Gaussian space verifying exact coverage, strict positivity, and the perturbation bound.

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Lehmann 1999](https://doi.org/10.1007/b98855), *Elements of Large-Sample Theory*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*


### Symmetric Two-Component Isotropic Gaussian Mixtures, EM Dynamics, and $W_1$ Coupling Bounds

`PaperLib.Statistics.Asymptotic.GaussianMixtureEM` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/GaussianMixtureEM.lean) · 30 public theorems · 8 definitions · 1,463 lines

Flags: 2 formalization caveats

This module develops the symmetric two-component isotropic Gaussian mixture model `(1 / 2) N(μ, σ² I_d) + (1 / 2) N(-μ, σ² I_d)` on `EuclideanSpace ℝ (Fin d)`, its finite-sample and population Expectation-Maximization (EM) operators, exact first-order Wasserstein (`W_1`) coupling inequalities and zero-noise identities, the local finite-sample EM contraction guarantee of Balakrishnan, Wainwright, and Yu (*Ann. Statist.* **45** (2017), 77–120), and an unconditional global finite-sample squared-error and `W_1` estimation guarantee via sphere-net second-moment estimation, all proved under standard Lean axioms.

**Main declarations**

- `Statistics.symTwoGmmMeasure`, `Statistics.isProbabilityMeasure_symTwoGmmMeasure`, `Statistics.symTwoGmmMeasure_neg`, `Statistics.symTwoGmmMeasure_zero`, `Statistics.symTwoGmmMeasure_zero_noise`, `Statistics.integral_id_symTwoGmmMeasure`.
- `Statistics.symTwoGmmEmStep`, `Statistics.symTwoGmmPopEmOp`, `Statistics.IsSymTwoGmmEmTrajectory`, `Statistics.symTwoGmmEmTrajectory`, `Statistics.IsSymTwoGmmEmTrajectory.eq_zero_of_zero`.
- `Statistics.wassersteinEDist_one_symTwoGmmMeasure_le`, `Statistics.wassersteinEDist_one_symTwoGmmMeasure_le_min`, `Statistics.wassersteinEDist_one_symTwoGmmMeasure_zero_noise`, `Statistics.wassersteinEDist_one_symTwoGmmMeasure_neg_lt`, `Statistics.not_em_contraction_at_zero_init`.
- `Statistics.balakrishnanWainwrightYu_symTwoGMM_em_error`, `Statistics.balakrishnanWainwrightYu_symTwoGMM_em_wasserstein_error`.
- `Statistics.symTwoGmm_global_sq_error`, `Statistics.wassersteinEDist_one_symTwoGmmMeasure_global_rate`.

**Sources**: [Wainwright 2019](https://doi.org/10.1017/9781108627771), *High-Dimensional Statistics*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [Balakrishnan, Wainwright & Yu 2017](https://doi.org/10.1214/16-aos1435), *Statistical guarantees for the EM algorithm: From population to sample-based analysis*


### Foundations for the Hájek–Le Cam Convolution Theorem

`PaperLib.Statistics.Asymptotic.HajekConvolution.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/HajekConvolution/Basic.lean) · 8 public theorems · 2 definitions · 458 lines

This module defines the optimal inverse-information influence component `optimalInfluenceScore` and the Hájek–Le Cam residual sequence `hajekResidualSeq`, and establishes the characteristic-function, tightness, and Gaussian-convolution cancellation tools used to prove the Hájek–Le Cam convolution theorem:

1. **Influence score and residual sequence**: `optimalInfluenceScore` and `hajekResidualSeq` with definitional and `@[simp, grind =]` evaluation lemmas.
2. **Analytic continuation and tilted-invariance characteristic function**: `cexp_weighted_analytic_continuation` extends exponential-tilt identities from real parameters to the complex plane for joint laws with Gaussian second marginal, and `hajek_joint_charFun_of_tilted_invariance` derives the exact joint characteristic function of `(U, Δ)` from local regularity invariance under exponential tilting.
3. **Joint tightness and Gaussian convolution cancellation**: `isTightMeasureSet_range_prodMk_of_tendstoInDistribution` lifts marginal distributional convergence on Polish Borel spaces to joint tightness, and `conv_multivariateGaussian_injective` proves left cancellation of multivariate Gaussian convolution on finite measures.

**Main declarations**

- `ProbabilityTheory.optimalInfluenceScore`, `ProbabilityTheory.optimalInfluenceScore_def`, `ProbabilityTheory.optimalInfluenceScore_apply`: the optimal inverse-information score component.
- `ProbabilityTheory.hajekResidualSeq`, `ProbabilityTheory.hajekResidualSeq_def`, `ProbabilityTheory.hajekResidualSeq_apply`: the Hájek–Le Cam residual sequence.
- `ProbabilityTheory.cexp_weighted_analytic_continuation`, `ProbabilityTheory.hajek_joint_charFun_of_tilted_invariance`: analytic continuation of complex-exponentially weighted Gaussian tilts and the joint characteristic function factorization.
- `ProbabilityTheory.isTightMeasureSet_range_prodMk_of_tendstoInDistribution`, `ProbabilityTheory.conv_multivariateGaussian_injective`: joint tightness from marginal distributional limits and injectivity of convolution with `multivariateGaussian 0 S`.

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Le Cam & Yang 2000](https://doi.org/10.1007/978-1-4612-1166-2), *Asymptotics in Statistics*; [Ibragimov & Has'minskii 1981](https://doi.org/10.1007/978-1-4899-0027-2), *Statistical Estimation*; [Hájek 1970](https://doi.org/10.1007/bf00533669), *A characterization of limiting distributions of regular estimates*


### Bowl-Shaped Loss Functions, Ball Regularity, and Gaussian Convolution Trace Bounds

`PaperLib.Statistics.Asymptotic.HajekConvolution.BowlShaped` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/HajekConvolution/BowlShaped.lean) · 21 public theorems · 1 definitions · 792 lines

This module defines bowl-shaped loss functions (`ProbabilityTheory.IsBowlShaped`) with their structural, truncation, norm-power, and Gaussian-shift Anderson inequalities, establishes that local regularity on an open ball around `0` extends to global local regularity in sequential LAN experiments (`ProbabilityTheory.isLocallyRegularEstimator_of_ball`), and proves second-moment trace bounds for Gaussian convolutions (`ProbabilityTheory.integral_sq_norm_multivariateGaussian`, `ProbabilityTheory.lintegral_sq_norm_conv_ge_trace`, `ProbabilityTheory.integral_sq_norm_conv_ge_trace`).

**Main declarations**

- `ProbabilityTheory.IsBowlShaped`, `ProbabilityTheory.isBowlShaped_def`, `ProbabilityTheory.isBowlShaped_iff`: bowl-shaped loss functions and their structural, truncation, norm-power, and Gaussian shift API (`IsBowlShaped.le_lintegral_add_of_isGaussian`, `IsBowlShaped.le_integral_sub_of_multivariateGaussian`).
- `ProbabilityTheory.isLocallyRegularEstimator_of_ball`, `ProbabilityTheory.isLocallyRegularEstimator_of_ball_of_hasFDerivAt`: ball regularity implies full local regularity in a LAN experiment with positive definite Fisher information.
- `ProbabilityTheory.integral_sq_norm_multivariateGaussian`, `ProbabilityTheory.lintegral_sq_norm_conv_ge_trace`, `ProbabilityTheory.integral_sq_norm_conv_ge_trace`: Gaussian second-moment trace identity and convolution trace lower bound.

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Le Cam 1986](https://doi.org/10.1007/978-1-4612-4946-7), *Asymptotic Methods in Statistical Decision Theory*; [Ibragimov & Has'minskii 1981](https://doi.org/10.1007/978-1-4899-0027-2), *Statistical Estimation*; [Anderson 1955](https://doi.org/10.1090/s0002-9939-1955-0069229-1), *The Integral of a Symmetric Unimodal Function over a Symmetric Convex Set and Some Probability Inequalities*; [Hájek 1972](https://doi.org/10.1525/9780520325883-012), *Local asymptotic minimax and admissibility in estimation*


### The Hájek–Le Cam Convolution Theorem

`PaperLib.Statistics.Asymptotic.HajekConvolution.Convolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/HajekConvolution/Convolution.lean) · 2 public theorems · 0 definitions · 495 lines

Within a sequential locally asymptotically normal (LAN) experiment with positive definite Fisher information matrix `I₀_mat`, every locally regular estimator sequence `T` for a directionally or Fréchet differentiable target `ψ` splits asymptotically into the optimal inverse-information score component `optimalInfluenceScore J I₀_mat Δ` plus an asymptotically independent residual sequence `hajekResidualSeq r ψ θ₀ T J I₀_mat Δ` with a unique limiting Borel probability law `ν` satisfying `M = (multivariateGaussian 0 (J * I₀_mat⁻¹ * J.transpose)).conv ν`.

**Main declarations**

- `ProbabilityTheory.existsUnique_hajek_convolution`: the Hájek–Le Cam convolution theorem under directional differentiability of `ψ` along the local rate `r`.
- `ProbabilityTheory.existsUnique_hajek_convolution_of_hasFDerivAt`: Fréchet-differentiable specialization of `ProbabilityTheory.existsUnique_hajek_convolution`.

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Le Cam 1986](https://doi.org/10.1007/978-1-4612-4946-7), *Asymptotic Methods in Statistical Decision Theory*; [Ibragimov & Has'minskii 1981](https://doi.org/10.1007/978-1-4899-0027-2), *Statistical Estimation*; [Hájek 1970](https://doi.org/10.1007/bf00533669), *A characterization of limiting distributions of regular estimates*


### Hájek–Le Cam Covariance Bounds, Efficiency Characterizations, and Witnesses

`PaperLib.Statistics.Asymptotic.HajekConvolution.Efficiency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/HajekConvolution/Efficiency.lean) · 5 public theorems · 0 definitions · 374 lines

As consequences of the Hájek–Le Cam convolution theorem (`ProbabilityTheory.existsUnique_hajek_convolution`), this module establishes:

1. **Second-moment inheritance and Loewner covariance lower bound**: `memLp_two_and_covMatrix_of_hajek_convolution` and `hajek_covMatrix_lower_bound` prove that finite second moment of `M` transfers to the residual law `ν`, `TauCeti.covMatrix M = S + TauCeti.covMatrix ν`, and `(TauCeti.covMatrix M - J * I₀_mat⁻¹ * J.transpose).PosSemidef`.
2. **Efficiency characterizations**: `hajek_efficiency_iff_dirac_zero` and `hajek_efficiency_iff_asymptotic_linearity` characterize achievement of the optimal Gaussian limit law by `ν = Measure.dirac 0` and by asymptotic linearity with the efficient influence function.
3. **Active non-vacuity witness**: `exists_gaussian_shift_lan_efficient_and_inefficient_witness` constructs a 2-dimensional Gaussian shift LAN experiment exhibiting both an efficient locally regular estimator and a strictly inefficient convolved law.

**Main declarations**

- `ProbabilityTheory.memLp_two_and_covMatrix_of_hajek_convolution`, `ProbabilityTheory.hajek_covMatrix_lower_bound`: second-moment inheritance, additive covariance matrix decomposition, and Loewner covariance lower bound.
- `ProbabilityTheory.hajek_efficiency_iff_dirac_zero`, `ProbabilityTheory.hajek_efficiency_iff_asymptotic_linearity`: point-mass and asymptotic linearity characterizations of asymptotically efficient locally regular estimators.
- `ProbabilityTheory.exists_gaussian_shift_lan_efficient_and_inefficient_witness`: active `[Nontrivial]` 2D Gaussian shift LAN witness on `EuclideanSpace ℝ (Fin 2)`.

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Le Cam 1986](https://doi.org/10.1007/978-1-4612-4946-7), *Asymptotic Methods in Statistical Decision Theory*; [Ibragimov & Has'minskii 1981](https://doi.org/10.1007/978-1-4899-0027-2), *Statistical Estimation*; [Hájek 1970](https://doi.org/10.1007/bf00533669), *A characterization of limiting distributions of regular estimates*


### The Le Cam–Hájek Local Asymptotic Minimax Theorem

`PaperLib.Statistics.Asymptotic.HajekConvolution.LocalMinimax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/HajekConvolution/LocalMinimax.lean) · 10 public theorems · 1 definitions · 1,456 lines

This module proves the Le Cam–Hájek local asymptotic minimax lower bound for bowl-shaped loss functions (`ProbabilityTheory.localAsymptoticMinimax_min_bowlShaped`, `ProbabilityTheory.localAsymptoticMinimax_bowlShaped`) and their quadratic-loss trace specializations (`ProbabilityTheory.localAsymptoticMinimax_sq_trace`), together with a Gaussian-shift attainment witness (`ProbabilityTheory.exists_localAsymptoticMinimax_witness`) and an asymmetric loss sharpness counterexample (`ProbabilityTheory.not_isBowlShaped_unsymmetric_witness`).

**Main declarations**

- `ProbabilityTheory.localAsymptoticMinimax_min_bowlShaped`, `ProbabilityTheory.localAsymptoticMinimax_min_bowlShaped_tendsto`: truncated Le Cam–Hájek local asymptotic minimax lower bounds for bowl-shaped loss functions.
- `ProbabilityTheory.localAsymptoticMinimax_bowlShaped`, `ProbabilityTheory.localAsymptoticMinimax_bowlShaped_tendsto`: untruncated `ℝ≥0∞` Le Cam–Hájek local asymptotic minimax lower bounds.
- `ProbabilityTheory.localAsymptoticMinimax_min_sq_trace`, `ProbabilityTheory.localAsymptoticMinimax_sq_trace`, `ProbabilityTheory.localAsymptoticMinimax_sq_trace_liminf`, `ProbabilityTheory.localAsymptoticMinimax_sq_trace_real`: quadratic-loss trace lower bounds.
- `ProbabilityTheory.exists_localAsymptoticMinimax_witness`, `ProbabilityTheory.not_isBowlShaped_unsymmetric_witness`: `[Nontrivial]` Gaussian-shift attainment witness and asymmetric loss sharpness counterexample.

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Le Cam 1986](https://doi.org/10.1007/978-1-4612-4946-7), *Asymptotic Methods in Statistical Decision Theory*; [Ibragimov & Has'minskii 1981](https://doi.org/10.1007/978-1-4899-0027-2), *Statistical Estimation*; [Hájek 1972](https://doi.org/10.1525/9780520325883-012), *Local asymptotic minimax and admissibility in estimation*


### Lipschitz Bowl Approximations, Gaussian Prior Tilting, and Cube Partitioning

`PaperLib.Statistics.Asymptotic.HajekConvolution.MinimaxApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/HajekConvolution/MinimaxApproximation.lean) · 26 public theorems · 10 definitions · 1,040 lines

Flags: 1 formalization caveat

This module provides the analytical approximation toolkit for the Le Cam–Hájek local asymptotic minimax theorem: Lipschitz sublevel-distance minorants (`ProbabilityTheory.bowlStepApprox`), centered multivariate Gaussian prior-posterior covariance identities (`ProbabilityTheory.lamPriorCov`, `ProbabilityTheory.lamPostCov`, `ProbabilityTheory.lamMargCov`) with Anderson-shift bounds, and measurable grid partitioning of `[-R, R]^{I₀}` (`ProbabilityTheory.lamCube`, `ProbabilityTheory.lamSubCube`, `ProbabilityTheory.lamSubCubeCenter`).

**Main declarations**

- `ProbabilityTheory.bowlStepApprox`, `ProbabilityTheory.bowlStepApprox_def`: Lipschitz minorant approximating `min b (W u)` monotonically from below while preserving `IsBowlShaped` termwise.
- `ProbabilityTheory.lamPriorCov`, `ProbabilityTheory.lamPostCov`, `ProbabilityTheory.lamMargCov`: Gaussian prior, posterior, and marginal covariances and their Anderson shift inequality (`ProbabilityTheory.anderson_tilted_gaussian_le`, `ProbabilityTheory.exists_tau_bowl_min_le`).
- `ProbabilityTheory.lamCube`, `ProbabilityTheory.lamSubCube`, `ProbabilityTheory.lamSubCubeCenter`, `ProbabilityTheory.lamSubCube_partition`, `ProbabilityTheory.tail_exp_integrableOn_and_tonelli`: cube exhaustion, finite subcube partitioning, and exponential tilt integrability.

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Le Cam 1986](https://doi.org/10.1007/978-1-4612-4946-7), *Asymptotic Methods in Statistical Decision Theory*; [Ibragimov & Has'minskii 1981](https://doi.org/10.1007/978-1-4899-0027-2), *Statistical Estimation*; [Hájek 1972](https://doi.org/10.1525/9780520325883-012), *Local asymptotic minimax and admissibility in estimation*; [Anderson 1955](https://doi.org/10.1090/s0002-9939-1955-0069229-1), *The Integral of a Symmetric Unimodal Function over a Symmetric Convex Set and Some Probability Inequalities*


### Euclidean Hessian Calculus, Bahadur Representation, and Extremum-Estimator Normality

`PaperLib.Statistics.Asymptotic.HessianMEstimator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/HessianMEstimator.lean) · 21 public theorems · 0 definitions · 1,295 lines

This module develops coordinatewise Euclidean Hessian mean-value calculus, root-rate Bahadur linearizations (including two-sequence difference expansions for bootstrap extremum estimators), and sandwich Gaussian asymptotic normality following Whitney K. Newey and Daniel McFadden (1994, *Handbook of Econometrics*, Vol. IV, Ch. 36, Theorem 3.1):

1. **Euclidean gradient and Hessian calculus**: coordinate formula and interior extremum stationarity for Mathlib's Riesz gradient `gradient`, coordinatewise Lagrange mean-value expansion along segments for `ProbabilityTheory.euclidHessianMatrix` without `C²` regularity, and symmetry for twice Fréchet-differentiable criteria.
2. **Bahadur representation and sandwich normality**: linear Bahadur representation and two-sequence bootstrap difference expansion, and multivariate Gaussian sandwich asymptotic normality `(H_lim θ₀)⁻¹ * Σ_mat * ((H_lim θ₀)⁻¹)ᵀ`.
3. **Non-vacuity and boundary sharpness**: an active two-dimensional quadratic extremum-estimator normality witness and a one-dimensional half-line boundary counterexample refuting Gaussian asymptotic normality when `θ₀ ∉ interior Θ`.

**Main declarations**

- `ProbabilityTheory.gradient_eq_zero_of_isLocalMin`, `ProbabilityTheory.gradient_eq_zero_of_isLocalMax`, `ProbabilityTheory.gradient_eq_zero_of_isMinOn_of_mem_interior`, `ProbabilityTheory.gradient_eq_zero_of_isMaxOn_of_mem_interior`, `ProbabilityTheory.gradient_apply`, `ProbabilityTheory.exists_euclidHessianMatrix_mvt_segment`, `ProbabilityTheory.exists_euclidHessianMatrix_mvt_ball`, `ProbabilityTheory.isSymm_euclidHessianMatrix_of_eventually`.
- `ProbabilityTheory.tendsto_prob_bahadur_mEstimator_of_rate`, `ProbabilityTheory.tendsto_prob_bahadur_mEstimator`, `ProbabilityTheory.tendsto_prob_bahadur_mEstimator_opNorm`, `ProbabilityTheory.tendsto_prob_bahadur_sub_of_bahadur`, `ProbabilityTheory.tendsto_prob_bahadur_sub_mEstimator`, `ProbabilityTheory.tendstoInDistribution_mEstimator_of_rate`, `ProbabilityTheory.tendstoInDistribution_mEstimator_multivariateGaussian`, `ProbabilityTheory.tendstoInDistribution_mEstimator_opNorm_multivariateGaussian`, `ProbabilityTheory.tendstoInDistribution_mEstimator_symm_multivariateGaussian`, `ProbabilityTheory.tendstoInDistribution_mEstimator_isMinOn_multivariateGaussian`, `ProbabilityTheory.tendstoInDistribution_mEstimator_isMaxOn_multivariateGaussian`.
- `ProbabilityTheory.exists_quadratic_mEstimator_normality_witness`, `ProbabilityTheory.exists_boundary_mEstimator_nonGaussian_counterexample`.

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Lehmann 1999](https://doi.org/10.1007/b98855), *Elements of Large-Sample Theory*; [Newey & McFadden 1994](https://doi.org/10.1016/s1573-4412(05)80005-4), *Chapter 36 Large sample estimation and hypothesis testing*


### Vitali Convergence, Higher-Order Bias Expansion, and Two-Dimensional Witness

`PaperLib.Statistics.Asymptotic.HigherOrderBias.BiasExpansion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/HigherOrderBias/BiasExpansion.lean) · 8 public theorems · 15 definitions · 1,433 lines

This module builds on `PaperLib.Statistics.Asymptotic.HigherOrderBias.CoxSnell` to upgrade convergence in probability of the scaled estimator difference $n(\hat{\theta}_{\mathrm{pen}, n} - \hat{\theta}_{\mathrm{MLE}, n})$ to $L^1$ and expectation convergence via Vitali's convergence theorem, derive the $O(n^{-1})$ first-order bias shift identity, and verify the full pipeline on a private two-dimensional anisotropic curved-family non-vacuity witness:

1. **Vitali $L^1$ convergence and $O(n^{-1})$ first-order bias shift**: defines the vector-valued estimator bias `PaperLib.Statistics.vecEstimatorBias`, proves Vitali's convergence theorem `PaperLib.Statistics.tendsto_integral_of_uniformIntegrable_tendstoInMeasure` and a second-moment uniform integrability criterion `PaperLib.Statistics.uniformIntegrable_one_of_sq_integral_le`, deduces scaled expectation convergence `PaperLib.Statistics.tendsto_integral_penalizedSubMLE_scaled`, and combines this with the Cox--Snell MLE bias expansion to establish `PaperLib.Statistics.tendsto_bias_sub_coxSnell_sub_penalty` and its local cubic-remainder counterpart `PaperLib.Statistics.tendsto_bias_sub_coxSnell_sub_penalty_of_cubicBound`: $n\bigl(\mathrm{Bias}(\hat{\theta}_{\mathrm{pen}, n}, \theta_0) - n^{-1}(b_{\mathrm{CS}}(\theta_0) + I(\theta_0)^{-1}\mathbf{a}(\theta_0))\bigr) \to 0$.
2. **Private two-dimensional anisotropic witness**: constructs a private non-vacuity witness on a two-dimensional anisotropic Gamma-rate exponential family over a four-point Rademacher product space, exhibiting non-vanishing Cox--Snell bias $b_{\mathrm{CS}} = (1/4, 1/9)$, vanishing Jeffreys-centered penalty gradient under Jeffreys' prior, determinant-prior cancellation $b_{\mathrm{CS}} + I(\theta_0)^{-1}\mathbf{a}(\theta_0) = 0$, local cubic derivative control, and exact finite-sample bias elimination for $n \ge 1$.

**Main declarations**

- `PaperLib.Statistics.vecEstimatorBias`, `PaperLib.Statistics.vecEstimatorBias_def`, `PaperLib.Statistics.vecEstimatorBias_apply`, `PaperLib.Statistics.vecEstimatorBias_eq_integral_sub`.
- `PaperLib.Statistics.tendsto_integral_of_uniformIntegrable_tendstoInMeasure`, `PaperLib.Statistics.uniformIntegrable_one_of_sq_integral_le`.
- `PaperLib.Statistics.tendsto_integral_penalizedSubMLE_scaled`, `PaperLib.Statistics.tendsto_bias_sub_coxSnell_sub_penalty`, `PaperLib.Statistics.tendsto_bias_sub_coxSnell_sub_penalty_of_cubicBound`.

**Literature-linked results**

- *theorem, exact match* — Vitali convergence theorem and second-order n(E[θ̂_n] - θ₀) → b_CS(θ₀) + I(θ₀)⁻¹ a(θ₀) asymptotic bias expansion for penalized MLEs. (5 declarations; Cox & Snell 1968; Firth 1993; Kallenberg 2021)

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Lehmann 1999](https://doi.org/10.1007/b98855), *Elements of Large-Sample Theory*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Cox & Snell 1968](https://doi.org/10.1111/j.2517-6161.1968.tb00724.x), *A General Definition of Residuals*; [Firth 1993](https://doi.org/10.1093/biomet/80.1.27), *Bias reduction of maximum likelihood estimates*


### Cox--Snell Cumulants and Post-Inversion Score-Difference Expansion

`PaperLib.Statistics.Asymptotic.HigherOrderBias.CoxSnell` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/HigherOrderBias/CoxSnell.lean) · 41 public theorems · 14 definitions · 1,339 lines

Flags: 2 formalization caveats

This module formalizes the Cox--Snell higher-order cumulant tensors for parametric statistical models, the Cordeiro--Klein matrix-vectorization identity, Jeffreys-volume-centered log-determinant penalty gradients, and the post-inversion $O(n^{-1})$ score-difference expansion between penalized and unpenalized maximum likelihood estimators:

1. **Cox--Snell cumulants and Cordeiro--Klein matrix representation**: defines third-order coordinate derivatives `PaperLib.Statistics.coordPartial3`, and—for a parametric family of measures `P : EuclideanSpace ℝ (Fin d) → Measure Ω`—expected second-order log-likelihood matrices `PaperLib.Statistics.expectedHessianMat`, expected third-order derivative arrays `PaperLib.Statistics.expectedThirdDeriv`, and partial derivatives of expected Hessians `PaperLib.Statistics.derivExpectedHessian` (differentiating with respect to both integrand and measure `P ϑ`, thereby capturing the score--Hessian covariance term $\kappa_{ij,l}$); defines the Cox--Snell cumulant combination `PaperLib.Statistics.coxSnellCumulantEntry` ($a_{ij}^l = \kappa_{ij}^{(l)} - \frac{1}{2}\kappa_{ijl}$), the triple-sum bias coordinate `PaperLib.Statistics.coxSnellBiasEntry`, and the Cordeiro--Klein matrix-vectorized action `PaperLib.Statistics.coxSnellCumulantAction` ($K^{-1} A \mathrm{vec}(K^{-1})$), proving their exact equality `PaperLib.Statistics.coxSnellBias_eq_cordeiroKlein` for symmetric information matrices $K$.
2. **Penalty gradient identities and post-inversion score-difference expansion**: defines `PaperLib.Statistics.logPriorSubHalfLogDet` and `PaperLib.Statistics.jeffreysCenteredPenaltyGrad` (the Riemannian-MAP / Jeffreys-volume-centered log-prior gradient $\nabla \log \pi - \frac{1}{2}\nabla \log\det I$), proves the exact gradient and Jacobi trace identities (`PaperLib.Statistics.hasGradientAt_logDet_of_det_pos`, `PaperLib.Statistics.hasGradientAt_logPriorSubHalfLogDet`, `PaperLib.Statistics.hasGradientAt_logPriorSubHalfLogDet_trace`), exact vanishing under Jeffreys' prior (`PaperLib.Statistics.jeffreysCenteredPenaltyGrad_eq_zero_of_jeffreys`), and the determinant-proportional prior identity (`PaperLib.Statistics.jeffreysCenteredPenaltyGrad_eq_half_logDet_of_det`). Proves the post-inversion score-difference asymptotic expansion `PaperLib.Statistics.tendsto_estimatorDiff_scaled_inMeasure` showing $n(\hat{\theta}_{\mathrm{pen}, n} - \hat{\theta}_{\mathrm{MLE}, n}) \xrightarrow{p} I(\theta_0)^{-1}\mathbf{a}(\theta_0)$ and $\hat{\theta}_{\mathrm{pen}, n} - \hat{\theta}_{\mathrm{MLE}, n} - n^{-1} I(\theta_0)^{-1}\mathbf{a}(\theta_0) = o_P(n^{-1})$, together with `PaperLib.Statistics.tendsto_postInversion_taylorRemainder_of_cubicBound` deriving both conclusions from a local third-derivative bound $\|\nabla^2(\nabla \ell_n)(\vartheta)\| \le C n$.

**Main declarations**

- `PaperLib.Statistics.coordPartial3`, `PaperLib.Statistics.expectedHessianMat`, `PaperLib.Statistics.expectedThirdDeriv`, `PaperLib.Statistics.derivExpectedHessian`, `PaperLib.Statistics.coxSnellCumulantEntry`, `PaperLib.Statistics.coxSnellBiasEntry`, `PaperLib.Statistics.cordeiroKleinMat`, `PaperLib.Statistics.matrixVec`, `PaperLib.Statistics.coxSnellCumulantAction`, `PaperLib.Statistics.coxSnellBiasVec`, `PaperLib.Statistics.coxSnellBias_eq_cordeiroKlein`.
- `PaperLib.Statistics.logPriorSubHalfLogDet`, `PaperLib.Statistics.jeffreysCenteredPenaltyGrad`, `PaperLib.Statistics.hasGradientAt_logDet_of_det_pos`, `PaperLib.Statistics.hasGradientAt_logPriorSubHalfLogDet`, `PaperLib.Statistics.hasGradientAt_logPriorSubHalfLogDet_trace`, `PaperLib.Statistics.jeffreysCenteredPenaltyGrad_eq_zero_of_jeffreys`, `PaperLib.Statistics.jeffreysCenteredPenaltyGrad_eq_half_logDet_of_det`.
- `PaperLib.Statistics.obsInfoCLM`, `PaperLib.Statistics.scoreTaylorRemainder`, `PaperLib.Statistics.tendsto_estimatorDiff_scaled_inMeasure`, `PaperLib.Statistics.tendsto_postInversion_taylorRemainder_of_cubicBound`.

**Literature-linked results**

- *theorem, exact match* — Equivalence of Cox–Snell triple sum with Cordeiro–Klein matrix vectorization, Jacobi log-det gradient, vanishing penalty shift under Jeffreys' prior, determinant-prior ½ log det I equivalence, and n(θ̂_pen - θ̂_MLE) →_P I⁻¹ a. (7 declarations; Cox & Snell 1968; Cordeiro & Klein 1994; Firth 1993; Jeffreys 1946)

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Lehmann 1999](https://doi.org/10.1007/b98855), *Elements of Large-Sample Theory*; [Cox & Snell 1968](https://doi.org/10.1111/j.2517-6161.1968.tb00724.x), *A General Definition of Residuals*; [Cordeiro & Klein 1994](https://doi.org/10.1016/0167-7152(94)90100-7), *Bias correction in ARMA models*; [Firth 1993](https://doi.org/10.1093/biomet/80.1.27), *Bias reduction of maximum likelihood estimates*; [Jeffreys 1946](https://doi.org/10.1098/rspa.1946.0056), *An invariant form for the prior probability in estimation problems*


### Penalized $M$- and $Z$-Estimators: Existence, Consistency, Bahadur Linearization, and Normality

`PaperLib.Statistics.Asymptotic.HigherOrderBias.PenalizedMEstimator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/HigherOrderBias/PenalizedMEstimator.lean) · 16 public theorems · 6 definitions · 1,473 lines

This module develops the finite-dimensional Euclidean theory of penalized $M$-estimators and penalized $Z$-estimating equations:

1. **Penalized empirical criteria and first-order optimality**: defines `ProbabilityTheory.penalizedEmpiricalCriterion` and `ProbabilityTheory.penalizedScoreEquation`, proves Fréchet differentiability of the penalized empirical criterion, and derives the first-order estimating equation `penalizedScoreEquation ψ gradPen lam x θ_hat = 0` at interior local minimizers.
2. **Existence and consistency in probability**: proves global minimizer existence on compact parameter sets and with probability tending to `1` under stochastic coercivity on closed parameter sets, together with consistency in probability of approximate penalized $M$-estimators under vanishing regularization $\lambda_n \to 0$.
3. **Bahadur linear expansion at perturbation rate $n^{-1/2} + |\lambda_n|$ and Gaussian normality**: proves the $O_P(n^{-1/2} + |\lambda_n|)$ convergence rate and first-order Bahadur representation $(\hat{\theta}_n - \theta_0) + A^{-1} \Psi_n(\theta_0) = o_P(n^{-1/2} + |\lambda_n|)$, together with Huber sandwich normality $\mathcal{N}(0, A^{-1} B A^{-1})$ and Fisher information normality $\mathcal{N}(0, I_0^{-1})$ when $n^{1/2} \lambda_n \to 0$.
4. **Active two-dimensional witness**: constructs an explicit non-degenerate Ridge-penalized anisotropic quadratic $M$-estimator on `EuclideanSpace ℝ (Fin 2)` witnessing existence, score optimality, consistency, Bahadur rate expansion, and sandwich normality.

**Main declarations**

- `ProbabilityTheory.penalizedEmpiricalCriterion`, `ProbabilityTheory.penalizedEmpiricalCriterion_def`, `ProbabilityTheory.penalizedEmpiricalCriterion_apply`, `ProbabilityTheory.penalizedScoreEquation`, `ProbabilityTheory.penalizedScoreEquation_def`, `ProbabilityTheory.penalizedScoreEquation_apply`, `ProbabilityTheory.hasFDerivAt_penalizedEmpiricalCriterion`, `ProbabilityTheory.penalizedScoreEquation_eq_zero_of_isLocalMin`.
- `ProbabilityTheory.exists_eventually_isMinOn_penalizedCriterion_of_compact`, `ProbabilityTheory.tendsto_measureReal_exists_isMinOn_penalizedCriterion_of_compact`, `ProbabilityTheory.exists_eventually_isMinOn_penalizedCriterion_of_stochasticallyCoercive`, `ProbabilityTheory.tendsto_measureReal_penalizedMEstimator_of_compact`, `ProbabilityTheory.tendsto_measureReal_penalizedMEstimator_of_stochasticallyCoercive`.
- `ProbabilityTheory.tendsto_penalizedZEstimator_bahadur_rate`, `ProbabilityTheory.tendstoInDistribution_penalizedMEstimator_sandwich`, `ProbabilityTheory.tendstoInDistribution_penalizedMEstimator_fisher`.
- `ProbabilityTheory.exists_penalizedMEstimator_2d_witness`.

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Lehmann 1999](https://doi.org/10.1007/b98855), *Elements of Large-Sample Theory*; [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Huber 1967](https://openalex.org/W2099756352), *The behavior of maximum likelihood estimates under nonstandard conditions*; [Firth 1993](https://doi.org/10.1093/biomet/80.1.27), *Bias reduction of maximum likelihood estimates*; [He & Shao 1996](https://doi.org/10.1214/aos/1032181172), *A general Bahadur representation of M-estimators and its application to linear regression with nonstochastic designs*


### Block Observed Information, Determinant-Area Invariance, and Saddlepoint Curvature

`PaperLib.Statistics.Asymptotic.HigherOrderLikelihood` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/HigherOrderLikelihood.lean) · 33 public theorems · 5 definitions · 934 lines

This module develops reusable algebraic and analytical primitives for higher-order likelihood inference:

1. **Block observed information and Schur complements**: `blockObservedInfo`, determinant factorization `det_blockObservedInfo_eq_mul_schur`, bridge to `PaperLib.ProbabilityTheory.partialFisherInfo` (`det_blockObservedInfo_eq_mul_partialFisherInfo`), and the profile observed information identity (`profileObsInfo_eq_det_blockObservedInfo_div`).
2. **Exponential-family determinant-area identity and reparametrization invariance**: exact normal projection factorization (`det_fromCols_replicateCol_sq`, `abs_det_fromCols_replicateCol`), affine nuisance reparametrization invariance (`abs_det_fromCols_div_sqrt_det_invariant`), and Wald-type vs. determinant-ratio equivalence (`abs_dotProduct_firstRow_inv_div_norm_eq`).
3. **Andrews–Fraser–Wong curvature polynomial and canonical array expectations**: `afwCurvaturePoly`, exact Gaussian half-line integral vanishing (`integral_Iic_zero_gaussianPDFReal_mul_afwCurvaturePoly`), and exact vanishing of the $O(n^{-1/2})$ and $O(n^{-1})$ Gaussian expectations (`afwDeltaOne`, `afwDeltaTwo`, `afwLogPerturb`, `integral_afwDeltaOne_gaussianReal`, `integral_afwDeltaTwo_add_half_sq_gaussianReal`, `integral_afwDensityApprox_sub_one_isBigO`).

**Main declarations**

- `PaperLib.ProbabilityTheory.blockObservedInfo`, `PaperLib.ProbabilityTheory.det_blockObservedInfo_eq_mul_schur`, `PaperLib.ProbabilityTheory.det_blockObservedInfo_eq_mul_partialFisherInfo`, `PaperLib.ProbabilityTheory.partialFisherInfo_eq_det_blockObservedInfo_div`, `PaperLib.ProbabilityTheory.profileObsInfo_eq_det_blockObservedInfo_div`.
- `PaperLib.ProbabilityTheory.det_transpose_mul_self_nonneg`, `PaperLib.ProbabilityTheory.det_fromCols_replicateCol_sq`, `PaperLib.ProbabilityTheory.abs_det_fromCols_replicateCol`, `PaperLib.ProbabilityTheory.det_transpose_mul_self_mul`, `PaperLib.ProbabilityTheory.det_fromCols_add_mulVec_mul`, `PaperLib.ProbabilityTheory.abs_det_fromCols_div_sqrt_det_invariant`, `PaperLib.ProbabilityTheory.abs_dotProduct_firstRow_inv_div_norm_eq`.
- `PaperLib.ProbabilityTheory.afwCurvaturePoly`, `PaperLib.ProbabilityTheory.hasDerivAt_gaussianPDFReal_mul_afwAntideriv`, `PaperLib.ProbabilityTheory.integral_Iic_zero_gaussianPDFReal_mul_afwCurvaturePoly`, `PaperLib.ProbabilityTheory.integral_gaussianPDFReal_mul_afwCurvaturePoly`, `PaperLib.ProbabilityTheory.afwDeltaOne`, `PaperLib.ProbabilityTheory.afwDeltaTwo`, `PaperLib.ProbabilityTheory.afwLogPerturb`, `PaperLib.ProbabilityTheory.integral_afwDeltaOne_gaussianReal`, `PaperLib.ProbabilityTheory.integral_afwDeltaTwo_add_half_sq_gaussianReal`, `PaperLib.ProbabilityTheory.integral_afwDensityApprox_sub_one_isBigO`.

**Sources**: [Severini 2000](https://doi.org/10.1093/oso/9780198506508.001.0001), *Likelihood Methods in Statistics*; [Brazzale, Davison & Reid 2007](https://doi.org/10.1017/cbo9780511611131), *Applied Asymptotics*; [Efron & Hinkley 1978](https://doi.org/10.1093/biomet/65.3.457), *Assessing the Accuracy of the Maximum Likelihood Estimator: Observed Versus Expected Fisher Information*; [Fraser, Reid & Wu 1999](https://doi.org/10.1093/biomet/86.2.249), *A simple general formula for tail probabilities for frequentist and Bayesian inference*; [Andrews, Fraser & Wong 2004](https://doi.org/10.1016/j.jspi.2003.12.021), *Computation of distribution functions from likelihood information near observed data*


### Higher-Order Hoeffding Decomposition and Exact $U$-Statistic Variance Formula

`PaperLib.Statistics.Asymptotic.HoeffdingDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/HoeffdingDecomposition.lean) · 43 public theorems · 8 definitions · 1,453 lines

Flags: 1 formalization caveat

Classical Hoeffding decomposition of symmetric square-integrable kernels, completely degenerate (canonical) kernels, cross-subset $L^2$-orthogonality on i.i.d. paired samples, and Hoeffding's exact finite-sample $U$-statistic variance expansion over orthogonal ANOVA components.

**Public declarations** (extracted from source; the module docstring lists none)

`IsCanonicalKernel`, `isCanonicalKernel_def`, `isCanonicalKernel_iff`, `isCanonicalKernel_zero`, `IsCanonicalKernel.congr_ae`, `isCanonicalKernel_succ_iff_insertNth`, `isCanonicalKernel_succ_iff_snoc`, `IsSymmetricKernel.isCanonicalKernel_iff_zero`, `IsCanonicalKernel.integral_eq_zero`, `hoeffdingCondProj`, `hoeffdingCondProj_def`, `hoeffdingCondProj_of_lt`, `hoeffdingCondProj_zero`, `hoeffdingCondProj_zero_eq_uStatMean`, `hoeffdingCondProj_self`, `hoeffdingCondProj_one_eq_integral_finCons`, `hoeffdingComp`, `hoeffdingComp_def`, `hoeffdingComp_zero`, `hoeffdingComp_one`, `hoeffdingComp_one_eq_uStatProj1`, `hoeffdingComp_two`, `hoeffdingComp_two_fin_two`, `sum_hoeffdingComp_eq_hoeffdingCondProj`, `hoeffdingComp_eq_sub_sum`, `sum_hoeffdingComp_self`, `sum_powerset_hoeffdingComp_eq`, `IsSymmetricKernel.hoeffdingCondProj`, `IsSymmetricKernel.hoeffdingComp`, `Measurable.hoeffdingCondProj`, `Measurable.hoeffdingComp`, `Integrable.hoeffdingCondProj`, `Integrable.hoeffdingComp`, `MemLp.hoeffdingCondProj`, `MemLp.hoeffdingComp`, `isCanonicalKernel_hoeffdingComp`, `integral_mul_canonical_pi_eq_zero_of_ne`, `integral_mul_canonical_eq_zero_of_ne`, `hoeffdingVarComp`, `hoeffdingVarComp_def` …

**Sources**: [Serfling 1980](https://doi.org/10.1002/9780470316481), *Approximation Theorems of Mathematical Statistics*; [Koroljuk & Borovskich 1994](https://doi.org/10.1007/978-94-017-3515-5), *Theory of U-Statistics*; Lee 1990, *U-Statistics: Theory and Practice*; [Hoeffding 1948](https://doi.org/10.1214/aoms/1177730196), *A Class of Statistics with Asymptotically Normal Distribution*


### Jackknife Empirical Likelihood and Wilks' Theorem for $U$-Statistics

`PaperLib.Statistics.Asymptotic.JackknifeEmpiricalLikelihood` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/JackknifeEmpiricalLikelihood.lean) · 21 public theorems · 5 definitions · 797 lines

Flags: 1 formalization caveat

This module builds jackknife empirical likelihood (JEL) for Hoeffding's complete ordered $U$-statistics (`ProbabilityTheory.orderedUStatistic`) of arbitrary degree $r + 1$ by combining one-dimensional empirical likelihood (`PaperLib.Statistics.Asymptotic.EmpiricalLikelihood`) with jackknife pseudo-value asymptotics (`PaperLib.Statistics.Asymptotic.JackknifeUStatistic`). All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `ProbabilityTheory.uStatJelPseudoValue`: centered Tukey delete-one jackknife pseudo-values `V_i(x) - θ` for `orderedUStatistic h`.
- `ProbabilityTheory.uStatJelLambda`: JEL Lagrange multiplier `λ_n(θ)`.
- `ProbabilityTheory.uStatJelLogRatio`: JEL log-likelihood ratio `log R_n(θ)`.
- `ProbabilityTheory.uStatJelRatio`: JEL likelihood ratio `R_n(θ)`.
- `ProbabilityTheory.uStatJelWilksStat`: JEL Wilks statistic `-2 log R_n(θ)`.

**Main results**

- `ProbabilityTheory.existsUnique_isEmpLikMultiplier_of_exists_neg_pos`, `ProbabilityTheory.isEmpLikMultiplier_empLikLambda_of_exists_neg_pos`, `ProbabilityTheory.exists_isEmpLikMultiplier_iff_exists_neg_pos`, `ProbabilityTheory.not_exists_isEmpLikMultiplier_of_nonneg_of_pos`, `ProbabilityTheory.inf'_lt_zero_lt_sup'_iff`: finite-sample open convex-hull characterization of existence, uniqueness, and sharpness for 1D empirical likelihood Lagrange multipliers.
- `ProbabilityTheory.avg_uStatJelPseudoValue`, `ProbabilityTheory.empLikMean_uStatJelPseudoValue`, `ProbabilityTheory.uStatJelWilksStat_nonneg`, `ProbabilityTheory.measurable_uStatJelWilksStat`, `ProbabilityTheory.existsUnique_isEmpLikMultiplier_uStatJelPseudoValue_of_inf_lt_lt_sup`: exact sample mean, nonnegativity, measurability, and finite-sample multiplier existence for `uStatJelWilksStat`.
- `ProbabilityTheory.tendstoInDistribution_uStatJelWilksStat`: Jing--Yuan--Zhou (2009) $\chi^2_1$ Wilks limit theorem for arbitrary-degree $U$-statistics with positive first-order projection variance.
- `ProbabilityTheory.uStatJelWilksStat_rademacherPairProd_pos_witness`, `ProbabilityTheory.uStatJelWilksStat_rademacherPairProd_balanced_witness`, `ProbabilityTheory.not_exists_isEmpLikMultiplier_uStatJelPseudoValue_rademacherPairProd_ones`: concrete degree-2 positive, balanced, and one-sided witnesses on `Fin 3 → ℝ`.

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Serfling 1980](https://doi.org/10.1002/9780470316481), *Approximation Theorems of Mathematical Statistics*; [Jing, Yuan & Zhou 2009](https://doi.org/10.1198/jasa.2009.tm08260), *Jackknife Empirical Likelihood*; [Owen 1988](https://doi.org/10.1093/biomet/75.2.237), *Empirical Likelihood Ratio Confidence Intervals for a Single Functional*; [Owen 1990](https://doi.org/10.1214/aos/1176347494), *Empirical Likelihood Ratio Confidence Regions*


### Jackknife Theory and Pseudo-Value Asymptotics for $U$-Statistics

`PaperLib.Statistics.Asymptotic.JackknifeUStatistic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/JackknifeUStatistic.lean) · 23 public theorems · 3 definitions · 1,469 lines

This module develops the finite-sample Quenouille–Tukey delete-one jackknife identities and the asymptotic pseudo-value projection and variance-consistency theory for Hoeffding's complete ordered $U$-statistics (`ProbabilityTheory.orderedUStatistic`) and empirical increasing-tuple $U$-statistics (`ProbabilityTheory.empiricalUStat`), including leave-one-out recurrence and pseudo-value decomposition, Quenouille–Tukey replicate-mean/bias/pseudo-value-average identities, Hoeffding's sharp $(r + 1) / n$ variance bound via Efron–Stein, the $O(n^{-1})$ mean-square Hájek projection remainder bound, the $L^1$ and in-probability weak law of large numbers on product spaces, Arvesen's (1969) jackknife second-moment consistency, the $o_p(n^{1/2})$ maximal pseudo-value bound, and concrete degree-$2$ witnesses for `ProbabilityTheory.rademacherPairProd` on $\mathrm{Fin}\,3 \to \mathbb{R}$.

**Main declarations**

- `ProbabilityTheory.orderedUStatistic_finSucc_eq_jackknifeReplicate_add`, `ProbabilityTheory.jackknifePseudoValue_orderedUStatistic_eq`, `ProbabilityTheory.jackknifeMean_orderedUStatistic`, `ProbabilityTheory.jackknifeBias_orderedUStatistic`, `ProbabilityTheory.jackknifeBiasCorrected_orderedUStatistic`, `ProbabilityTheory.avg_jackknifePseudoValue_orderedUStatistic`, `ProbabilityTheory.jackknifeMean_empiricalUStat`, `ProbabilityTheory.jackknifeBias_empiricalUStat`, `ProbabilityTheory.jackknifeBiasCorrected_empiricalUStat`, `ProbabilityTheory.avg_jackknifePseudoValue_empiricalUStat`: leave-one-out decomposition and Quenouille–Tukey identities for `orderedUStatistic` and `empiricalUStat`.
- `ProbabilityTheory.variance_orderedUStatistic_pi_le_mul_div`, `ProbabilityTheory.uStatJackknifeRem`, `ProbabilityTheory.uStatJackknifeRem_def`, `ProbabilityTheory.uStatJackknifeRem_eq_sub`, `ProbabilityTheory.integral_uStatJackknifeRem_sq_le`: sharp $m / n$ $U$-statistic variance bound, jackknife pseudo-value projection remainder, leave-one-out decomposition, and explicit $O(n^{-1})$ $L^2$ remainder bound.
- `ProbabilityTheory.tendsto_integral_avg_uStatJackknifeRem_sq`, `ProbabilityTheory.tendsto_measureReal_exists_abs_uStatJackknifeRem_ge_sqrt`, `ProbabilityTheory.tendsto_integral_abs_avg_sub_pi`, `ProbabilityTheory.tendsto_measureReal_abs_avg_sub_ge_pi`, `ProbabilityTheory.tendsto_integral_abs_avg_jackknifePseudoValue_sub_sq`, `ProbabilityTheory.tendsto_measureReal_abs_avg_jackknifePseudoValue_sub_sq_ge`, `ProbabilityTheory.tendsto_measureReal_exists_abs_jackknifePseudoValue_sub_ge_sqrt`: remainder convergence, $L^1$ weak law of large numbers, Arvesen's jackknife second-moment consistency, and maximal pseudo-value bound.
- `ProbabilityTheory.jackknifeMean_orderedUStatistic_rademacherPairProd`, `ProbabilityTheory.jackknifePseudoValue_orderedUStatistic_rademacherPairProd`: concrete degree-$2$ witnesses for `rademacherPairProd` on $\mathrm{Fin}\,3 \to \mathbb{R}$.

**Sources**: [Serfling 1980](https://doi.org/10.1002/9780470316481), *Approximation Theorems of Mathematical Statistics*; Lee 1990, *U-Statistics: Theory and Practice*; [Arvesen 1969](https://doi.org/10.1214/aoms/1177697287), *Jackknifing $U$-Statistics*; [Quenouille 1956](https://doi.org/10.1093/biomet/43.3-4.353), *Notes on Bias in Estimation*; [Efron & Stein 1981](https://doi.org/10.1214/aos/1176345462), *The Jackknife Estimate of Variance*


### Le Cam Deficiency and Le Cam Distance Between Statistical Experiments

`PaperLib.Statistics.Asymptotic.LeCamDistance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/LeCamDistance.lean) · 33 public theorems · 3 definitions · 592 lines

Flags: 1 formalization caveat

This module formalizes Lucien Le Cam's one-sided deficiency $\delta(P, Q)$ and symmetric Le Cam distance $\Delta_{\mathrm{LC}}(P, Q)$ between Markov statistical experiments $P : \mathrm{Kernel}\; \Theta\; \mathcal{X}$ and $Q : \mathrm{Kernel}\; \Theta\; \mathcal{Y}$ sharing a common parameter space $\Theta$, measured in the probability-scale total-variation distance `ProbabilityTheory.probTvDist`, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.ProbabilityTheory.leCamDeficiency`: one-sided Le Cam deficiency between statistical experiments.
- `PaperLib.ProbabilityTheory.leCamDistance`: symmetric Le Cam distance between statistical experiments.
- `PaperLib.ProbabilityTheory.binaryExperiment`: binary statistical experiment on `Bool` from a pair of measures.

**Main results**

- `PaperLib.ProbabilityTheory.leCamDeficiency_eq_sInf_of_exists`, `PaperLib.ProbabilityTheory.leCamDeficiency_eq_one_of_not_exists`, `PaperLib.ProbabilityTheory.leCamDeficiency_nonneg`, `PaperLib.ProbabilityTheory.leCamDeficiency_le_one`, `PaperLib.ProbabilityTheory.leCamDeficiency_self`, `PaperLib.ProbabilityTheory.leCamDeficiency_le_of_isMarkovKernel`, `PaperLib.ProbabilityTheory.leCamDeficiency_le_of_isMarkovKernel_forall`, `PaperLib.ProbabilityTheory.leCamDeficiency_eq_zero_of_isBlackwellSufficient`, `PaperLib.ProbabilityTheory.leCamDeficiency_triangle`, `PaperLib.ProbabilityTheory.leCamDeficiency_comp_right_le`, `PaperLib.ProbabilityTheory.leCamDeficiency_le_comp_left`, `PaperLib.ProbabilityTheory.leCamDeficiency_map_right_le`, `PaperLib.ProbabilityTheory.leCamDeficiency_le_map_left`, `PaperLib.ProbabilityTheory.leCamDeficiency_le_iSup_probTvDist`: Le Cam deficiency and its metric/DPI API.
- `PaperLib.ProbabilityTheory.leCamDistance_nonneg`, `PaperLib.ProbabilityTheory.leCamDistance_le_one`, `PaperLib.ProbabilityTheory.leCamDistance_self`, `PaperLib.ProbabilityTheory.leCamDistance_comm`, `PaperLib.ProbabilityTheory.leCamDistance_eq_zero_of_isBlackwellEquivalent`, `PaperLib.ProbabilityTheory.leCamDistance_triangle`, `PaperLib.ProbabilityTheory.leCamDistance_le_iSup_probTvDist`: symmetric Le Cam distance.
- `PaperLib.ProbabilityTheory.binaryExperiment_apply`, `PaperLib.ProbabilityTheory.instIsMarkovKernelBinaryExperiment`, `PaperLib.ProbabilityTheory.comp_binaryExperiment_false`, `PaperLib.ProbabilityTheory.comp_binaryExperiment_true`, `PaperLib.ProbabilityTheory.leCamDeficiency_binaryExperiment_le`, `PaperLib.ProbabilityTheory.leCamDistance_binaryExperiment_le_max`, `PaperLib.ProbabilityTheory.leCamDistance_binaryExperiment_le_of_kernels`, `PaperLib.ProbabilityTheory.leCamDistance_id_const_bool`: binary experiment specialization and exact `Bool` separation witness.

**Sources**: [Le Cam 1986](https://doi.org/10.1007/978-1-4612-4946-7), *Asymptotic Methods in Statistical Decision Theory*; [Le Cam & Yang 1990](https://openalex.org/W3147513489), *Asymptotics in statistics : some basic concepts*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*


### Local Asymptotic Normality, Mutual Contiguity, and Shifted Central Score Law

`PaperLib.Statistics.Asymptotic.LocalAsymptoticNormality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/LocalAsymptoticNormality.lean) · 29 public theorems · 2 definitions · 698 lines

Local asymptotic normality (LAN), introduced by Le Cam (1960), approximates the local log-likelihood ratios `Λ i h` of a statistical experiment family `P i (θ₀ + (r i)⁻¹ • h)` by the quadratic expansion `⟪h, Δ i ω⟫ - (1 / 2) * ⟪h, I₀_mat.toEuclideanLin h⟫ + R_i(h)` of a Gaussian shift experiment with central score `Δ` and symmetric positive semidefinite Fisher information matrix `I₀_mat`. Within a LAN experiment, local alternatives are mutually contiguous with the base law (and hence pairwise mutually contiguous), the central score shifts linearly by `I₀_mat.toEuclideanLin h` under `P i (θ₀ + (r i)⁻¹ • h)`, and pairwise log-likelihood ratios satisfy a shifted quadratic score expansion.

**Main declarations**

- `ProbabilityTheory.HasLAN`, `ProbabilityTheory.hasLAN_def`, `ProbabilityTheory.hasLAN_iff`, `ProbabilityTheory.HasLAN.of_tendstoInDistribution`: local asymptotic normality of a parametric probability measure family `P` at `θ₀` with rate `r`, central score `Δ`, log-likelihood ratios `Λ`, and Fisher information matrix `I₀_mat`.
- `ProbabilityTheory.IsLocallyRegularEstimator`, `ProbabilityTheory.isLocallyRegularEstimator_def`, `ProbabilityTheory.isLocallyRegularEstimator_iff`, `ProbabilityTheory.isLocallyRegularEstimator_id_iff`: local regularity of an estimator family `T` for a target map `ψ` at `θ₀` with rate `r` and limiting law `M`.
- `ProbabilityTheory.HasLAN.tendstoInDistribution_llr`, `ProbabilityTheory.HasLAN.isMutuallyContiguous_base`, `ProbabilityTheory.HasLAN.isMutuallyContiguous`, `ProbabilityTheory.HasLAN.tendstoInDistribution_score_shift`, `ProbabilityTheory.HasLAN.llr_sub_algebraic_eq`, `ProbabilityTheory.HasLAN.tendsto_measureReal_llr_sub_remainder`: Gaussian log-likelihood limit, mutual contiguity of local perturbations, shifted central score law, and pairwise log-likelihood quadratic expansion under local alternatives.
- `ProbabilityTheory.exists_gaussian_shift_lan_and_regular_estimator_witness`: active `[Nontrivial]` 2D Gaussian shift LAN model on `EuclideanSpace ℝ (Fin 2)` exhibiting both positive and negative witnesses for `HasLAN` and `IsLocallyRegularEstimator`.

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Le Cam 1986](https://doi.org/10.1007/978-1-4612-4946-7), *Asymptotic Methods in Statistical Decision Theory*; [Le Cam & Yang 1990](https://openalex.org/W3147513489), *Asymptotics in statistics : some basic concepts*; [Le Cam 1960](https://openalex.org/W579617869), *Locally asymptotically normal families of distributions : certain approximations to families of distributions & thier use in the theory of estimation & testing hypotheses*


### `L^p` Stochastic Order, High-Probability Localization, and Markov Bridges

`PaperLib.Statistics.Asymptotic.LpStochasticOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/LpStochasticOrder.lean) · 46 public theorems · 8 definitions · 956 lines

This module develops division-free `L^p` stochastic order predicates (`O_{L^p}`, `o_{L^p}`), dimension-varying normed-space stochastic order predicates (`O_{ℙ^*, ‖·‖}`, `o_{ℙ^*, ‖·‖}`, `O_{P, ‖·‖}`, `o_{P, ‖·‖}`), asymptotic and polynomial high-probability events, Markov bridges from `L^p` bounds to stochastic order, multiplication laws for real-valued stochastic order, and high-probability localization principles along an arbitrary filter `l : Filter ι` over possibly varying measure spaces `(Ω i, ℱ i, P i)` and seminormed spaces `E i`.

**Main declarations**

- `ProbabilityTheory.IsLpBigO`, `ProbabilityTheory.isLpBigO_def`, `ProbabilityTheory.isLpBigO_iff`
- `ProbabilityTheory.IsLpLittleO`, `ProbabilityTheory.isLpLittleO_def`, `ProbabilityTheory.isLpLittleO_iff`
- `ProbabilityTheory.IsNormOuterBigO`, `ProbabilityTheory.isNormOuterBigO_def`, `ProbabilityTheory.isNormOuterBigO_iff`
- `ProbabilityTheory.IsNormOuterLittleO`, `ProbabilityTheory.isNormOuterLittleO_def`, `ProbabilityTheory.isNormOuterLittleO_iff`
- `ProbabilityTheory.IsNormStochasticBigO`, `ProbabilityTheory.isNormStochasticBigO_def`, `ProbabilityTheory.isNormStochasticBigO_iff`
- `ProbabilityTheory.IsNormStochasticLittleO`, `ProbabilityTheory.isNormStochasticLittleO_def`, `ProbabilityTheory.isNormStochasticLittleO_iff`
- `ProbabilityTheory.IsAsympHighProb`, `ProbabilityTheory.isAsympHighProb_def`, `ProbabilityTheory.isAsympHighProb_iff`
- `ProbabilityTheory.IsPolyHighProb`, `ProbabilityTheory.isPolyHighProb_def`, `ProbabilityTheory.isPolyHighProb_iff`
- `ProbabilityTheory.IsPolyHighProb.isAsympHighProb`, `ProbabilityTheory.IsAsympHighProb.inter`, `ProbabilityTheory.IsAsympHighProb.mono`
- `ProbabilityTheory.IsLpLittleO.isLpBigO`, `ProbabilityTheory.IsLpBigO.isNormOuterBigO`, `ProbabilityTheory.IsLpLittleO.isNormOuterLittleO`, `ProbabilityTheory.IsLpBigO.isOuterBigO`, `ProbabilityTheory.IsLpLittleO.isOuterLittleO`, `ProbabilityTheory.IsLpBigO.isStochasticBigO`, `ProbabilityTheory.IsLpLittleO.isStochasticLittleO`, `ProbabilityTheory.IsLpBigO.add`, `ProbabilityTheory.IsLpLittleO.add`, `ProbabilityTheory.IsLpBigO.const_smul`, `ProbabilityTheory.IsLpLittleO.const_smul`, `ProbabilityTheory.IsLpBigO.mono_rate`, `ProbabilityTheory.IsLpLittleO.mono_rate`
- `ProbabilityTheory.IsOuterBigO.mul_real`, `ProbabilityTheory.IsOuterLittleO.mul_outerBigO_real`, `ProbabilityTheory.IsOuterBigO.mul_outerLittleO_real`, `ProbabilityTheory.IsOuterLittleO.mul_real`, `ProbabilityTheory.IsStochasticBigO.mul`, `ProbabilityTheory.IsStochasticLittleO.mul_bigO`, `ProbabilityTheory.IsStochasticBigO.mul_littleO`, `ProbabilityTheory.IsStochasticLittleO.mul`
- `ProbabilityTheory.IsNormOuterBigO.of_bound_on_highProb`, `ProbabilityTheory.IsNormOuterLittleO.of_bound_on_highProb`, `ProbabilityTheory.IsOuterBigO.of_bound_on_highProb`, `ProbabilityTheory.IsOuterLittleO.of_bound_on_highProb`, `ProbabilityTheory.IsNormOuterLittleO.sub_indicator_of_highProb`
- `ProbabilityTheory.exists_lpStochasticOrder_witness`

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Barndorff–Nielsen's Modified Signed Likelihood Root and the Lugannani–Rice Formula

`PaperLib.Statistics.Asymptotic.LugannaniRice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/LugannaniRice.lean) · 20 public theorems · 2 definitions · 992 lines

Flags: 2 formalization caveats

This module formalizes the analytical core of Barndorff–Nielsen's $r^*$ transformation and the Lugannani–Rice saddlepoint tail approximation under standard Lean axioms:

1. **Modified signed likelihood root and Lugannani–Rice CDF**: `rStar` and `lugannaniRiceCDF`, reflection symmetries (`rStar_neg_neg`, `lugannaniRiceCDF_neg_neg`), and the exact density exponent identity (`rStar_sq_half_eq`).
2. **Jacobi derivative expansion**: `hasDerivAt_rStar_comp`, `hasDerivAt_rStar_jacobi`, and `rStar_jacobi_expansion`, establishing the general derivative of $s \mapsto r^*(s, q(s))$ and the $O(n^{-3/2})$ expansions of $r^*(r, q_n(r))$, $\frac{d}{dr} r^*(r, q_n(r))$, and the induced density factor $\exp(-r^2/2)\,(r/q_n(r))\,(dr^*/dr)^{-1}$.
3. **Asymptotic equivalence of $\Phi(r^*)$ and the Lugannani–Rice formula**: `tendsto_cdf_rStar_sub_lugannaniRice_isBigO_of_tendsto` and its fixed-$r$ specialization `tendsto_cdf_rStar_sub_lugannaniRice_isBigO`.
4. **Third-order normalizing-constant cancellation and sharpness**: `isBigO_mul_one_add_div_sub_one` and `renormalize_density_cancels_const`, together with exact Gaussian full-line and half-line moments (`integral_gaussianPDFReal_mul_linear_eq_zero`, `integral_Iic_gaussianPDFReal_mul_linear`) showing that constant $O(n^{-1})$ density perturbations cancel under renormalization whereas linear perturbations $k r$ ($k \neq 0$) leave a nonzero $O(n^{-1})$ tail integral.

**Main declarations**

- `ProbabilityTheory.rStar`, `ProbabilityTheory.lugannaniRiceCDF`, `ProbabilityTheory.rStar_sq_half_eq`, `ProbabilityTheory.lugannaniRiceCDF_neg_neg`.
- `ProbabilityTheory.hasDerivAt_rStar_comp`, `ProbabilityTheory.hasDerivAt_rStar_jacobi`, `ProbabilityTheory.rStar_jacobi_expansion`.
- `ProbabilityTheory.tendsto_cdf_rStar_sub_lugannaniRice_isBigO_of_tendsto`, `ProbabilityTheory.tendsto_cdf_rStar_sub_lugannaniRice_isBigO`.
- `ProbabilityTheory.isBigO_mul_one_add_div_sub_one`, `ProbabilityTheory.renormalize_density_cancels_const`, `ProbabilityTheory.integral_gaussianPDFReal_mul_linear_eq_zero`, `ProbabilityTheory.integral_Iic_gaussianPDFReal_mul_linear`, `ProbabilityTheory.integral_Iic_gaussianPDFReal_mul_linear_ne_zero`.

**Sources**: [Severini 2000](https://doi.org/10.1093/oso/9780198506508.001.0001), *Likelihood Methods in Statistics*; [Brazzale, Davison & Reid 2007](https://doi.org/10.1017/cbo9780511611131), *Applied Asymptotics*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Barndorff-Nielsen 1986](https://doi.org/10.2307/2336207), *Inference on Full or Partial Parameters Based on the Standardized Signed Log Likelihood Ratio*; [Barndorff-Nielsen 1991](https://doi.org/10.1093/biomet/78.3.557), *Modified Signed Log Likelihood Ratio*; [Lugannani & Rice 1980](https://doi.org/10.1017/s0001867800050278), *Saddle point approximation for the distribution of the sum of independent random variables*


### Consistency, Argmax Rates, and Bahadur Linearization of $M$- and $Z$-Estimators

`PaperLib.Statistics.Asymptotic.MEstimator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/MEstimator.lean) · 34 public theorems · 7 definitions · 1,114 lines

This module develops the three-stage asymptotic theory of point estimators defined as approximate maximizers of random criteria ($M$-estimators) or approximate zeros of normed-space estimating equations ($Z$-estimators): (1) measurable vanishing-tolerance predicates and population identifiability, (2) Wald–van der Vaart compactness identifiability and uniform-envelope consistency in probability, and (3) quadratic argmax $O_P(r_i^{-1})$ rate bounds, normed-space Bahadur representation and distributional convergence $-V^{-1}(Z)$ without third derivatives, and finite-dimensional Huber sandwich covariance $V^{-1} \Sigma (V^{-1})^{\top}$ collapsing to $V^{-1}$ under Bartlett's identity $\Sigma = V$.

**Main declarations**

- `ProbabilityTheory.IsApproxMaximizer`, `ProbabilityTheory.IsWellSeparatedMaximizer`, `ProbabilityTheory.IsApproxZEstimatorAtRate`, `ProbabilityTheory.IsApproxZEstimator`, `ProbabilityTheory.HasIdentifiableZero`: estimator and identifiability predicates.
- `ProbabilityTheory.isWellSeparatedMaximizer_of_compact`, `ProbabilityTheory.hasIdentifiableZero_of_compact`, `ProbabilityTheory.exists_measurable_superset_tendsto_of_isApproxMaximizer`, `ProbabilityTheory.tendsto_measureReal_dist_ge_of_isApproxMaximizer`, `ProbabilityTheory.tendsto_measureReal_dist_ge_of_isApproxZEstimator`: Wald–van der Vaart consistency theorems.
- `MeasureTheory.TendstoInDistribution.exists_eventually_measureReal_norm_ge_lt`, `ProbabilityTheory.mul_dist_le_of_quadratic_curvature`, `ProbabilityTheory.uniformTight_mul_dist_of_quadratic_curvature`, `ProbabilityTheory.tendsto_bahadur_representation_of_zEstimator`, `ProbabilityTheory.tendstoInDistribution_of_zEstimator_bahadur`, `ProbabilityTheory.tendstoInDistribution_huber_sandwich_multivariateGaussian`, `ProbabilityTheory.tendstoInDistribution_information_equality_multivariateGaussian`: uniform tightness of weakly convergent sequences, quadratic argmax rate bounds, normed-space Bahadur linearization, and Huber sandwich normality.
- `ProbabilityTheory.exists_wellSeparated_and_identifiableZero_witnesses`, `ProbabilityTheory.exists_approxMaximizer_and_approxZEstimator_witnesses`, `ProbabilityTheory.exists_approxZEstimatorAtRate_witnesses`, `ProbabilityTheory.exists_huber_sandwich_normality_witness`: `[Nontrivial]` separation and active 2D Gaussian sandwich witnesses.

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Newey & McFadden 1994](https://doi.org/10.1016/s1573-4412(05)80005-4), *Chapter 36 Large sample estimation and hypothesis testing*; [Huber 1964](https://doi.org/10.1214/aoms/1177703732), *Robust Estimation of a Location Parameter*; [Huber 1967](https://openalex.org/W2099756352), *The behavior of maximum likelihood estimates under nonstandard conditions*


### Deterministic Quadratic Perturbation and First-Order Remainder Moduli

`PaperLib.Statistics.Asymptotic.MartingaleArgmin.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/MartingaleArgmin/Basic.lean) · 6 public theorems · 0 definitions · 282 lines

This module provides the deterministic analytical backbone for smoothness-minimal asymptotic normality of quadratic martingale $M$-estimators:

1. Exact completing-the-square coercivity and minimizer perturbation bounds for quadratic objectives approximated uniformly on a closed ball.
2. Uniform vanishing Lipschitz moduli for first-order Taylor remainders of compactly parametrized differentiable mean functions with continuous gradients (zero second-derivative hypotheses).

**Main declarations**

- `ProbabilityTheory.exists_pos_mul_sq_le_inner_toEuclideanLin`, `ProbabilityTheory.quadObj_sub_min_eq`, `ProbabilityTheory.mul_sq_norm_sub_inv_toEuclideanLin_le_of_quad_approx`, `ProbabilityTheory.norm_sub_inv_toEuclideanLin_le_of_quad_approx`.
- `ProbabilityTheory.exists_vanishing_lipschitz_modulus_of_hasGradientAt`, `ProbabilityTheory.exists_vanishing_lipschitz_modulus_of_differentiableOn`.

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Pollard 1984](https://doi.org/10.1007/978-1-4612-5254-2), *Convergence of Stochastic Processes*; [Pakes & Pollard 1989](https://doi.org/10.2307/1913622), *Simulation and the Asymptotics of Optimization Estimators*


### Predictable Truncation, Lenglart Control, and Freedman Dyadic Chaining

`PaperLib.Statistics.Asymptotic.MartingaleArgmin.Chaining` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/MartingaleArgmin/Chaining.lean) · 13 public theorems · 6 definitions · 1,044 lines

This module establishes the martingale empirical-process infrastructure needed for smoothness-minimal asymptotic normality of nonlinear least-squares and quadratic martingale $M$-estimators:

1. Predictable Lenglart control of maximal increments `max_{1 ≤ i ≤ n} |e_i| > √n` under the conditional Lindeberg condition.
2. Explicit integer-grid dyadic chaining nets on closed Euclidean balls and Freedman's exponential tail bound for truncated martingale empirical processes.
3. Local rescaled supremum convergence in probability on `√n`-shrinking balls for Lipschitz predictable remainders with vanishing modulus `ω_mod r → 0`.

**Main declarations**

- `ProbabilityTheory.gridEntropyConst`, `ProbabilityTheory.gridEntropyConst_def`, `ProbabilityTheory.chainConst`, `ProbabilityTheory.chainConst_def`, `ProbabilityTheory.chainConst_pos`, `ProbabilityTheory.condVarSum`, `ProbabilityTheory.condVarSum_def`, `ProbabilityTheory.lindebergSum`, `ProbabilityTheory.lindebergSum_def`, `ProbabilityTheory.truncDiff`, `ProbabilityTheory.centeredTruncDiff`.
- `ProbabilityTheory.tendsto_measureReal_exists_abs_gt_sqrt_of_condLindeberg`, `ProbabilityTheory.freedman_chaining_truncated_ball_sup`, `ProbabilityTheory.ae_abs_Z_sub_Z_bar_le`, `ProbabilityTheory.tendsto_measureReal_exists_ball_sup_martingale_lipschitz_zero`.

**Sources**: [Hall & Heyde 1980](https://doi.org/10.1016/c2013-0-10818-5), *Martingale Limit Theory and its Application*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Freedman 1975](https://doi.org/10.1214/aop/1176996452), *On Tail Probabilities for Martingales*; [Lenglart 1977](https://openalex.org/W79899082), *Relation de domination entre deux processus*


### $\sqrt{n}$-Tightness, Bahadur Representation, and Asymptotic Normality

`PaperLib.Statistics.Asymptotic.MartingaleArgmin.Normality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/MartingaleArgmin/Normality.lean) · 5 public theorems · 6 definitions · 1,482 lines

This module combines the deterministic quadratic minimizer perturbation lemmas from `PaperLib.Statistics.Asymptotic.MartingaleArgmin.Basic` with the Freedman dyadic chaining bounds from `PaperLib.Statistics.Asymptotic.MartingaleArgmin.Chaining` to prove:

1. $\sqrt{n}$-tightness of adaptive nonlinear least-squares / quadratic martingale $M$-estimators via dyadic shell peeling (`uniformTight_sqrt_smul_sub_of_nls_martingale`).
2. Bahadur asymptotic linearity in probability (`tendsto_measureReal_bahadur_nls_martingale`).
3. Unwhitened and empirically whitened multivariate Gaussian asymptotic normality (`tendstoInDistribution_nls_martingale_multivariateGaussian`, `tendstoInDistribution_whitened_nls_martingale_multivariateGaussian`).
4. An active `[Nontrivial]` non-vacuity witness on `EuclideanSpace ℝ (Fin 2)` (`exists_martingale_nls_asymptotic_normality_witness`).

**Main declarations**

- `ProbabilityTheory.uniformTight_sqrt_smul_sub_of_nls_martingale`, `ProbabilityTheory.tendsto_measureReal_bahadur_nls_martingale`, `ProbabilityTheory.tendstoInDistribution_nls_martingale_multivariateGaussian`, `ProbabilityTheory.tendstoInDistribution_whitened_nls_martingale_multivariateGaussian`, `ProbabilityTheory.exists_martingale_nls_asymptotic_normality_witness`.

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Hall & Heyde 1980](https://doi.org/10.1016/c2013-0-10818-5), *Martingale Limit Theory and its Application*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Pakes & Pollard 1989](https://doi.org/10.2307/1913622), *Simulation and the Asymptotics of Optimization Estimators*; [He & Shao 1996](https://doi.org/10.1214/aos/1032181172), *A general Bahadur representation of M-estimators and its application to linear regression with nonstochastic designs*; [Freedman 1975](https://doi.org/10.1214/aop/1176996452), *On Tail Probabilities for Martingales*; [Lenglart 1977](https://openalex.org/W79899082), *Relation de domination entre deux processus*


### Martingale Quadratic Expansion of Log-Likelihood Ratios (Hallin–van den Akker–Werker)

`PaperLib.Statistics.Asymptotic.MartingaleLAN.Expansion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/MartingaleLAN/Expansion.lean) · 6 public theorems · 5 definitions · 1,344 lines

This module proves the general martingale quadratic expansion of log-likelihood ratios of Hallin, van den Akker, and Werker (2015, Proposition 1) in both scalar and multivariate (`EuclideanSpace ℝ ι`) forms under standard Lean axioms, together with non-vacuity and conditional-unbiasedness sharpness witnesses on `(ℕ → ℝ)` with `TauCeti.Probability.rademacherMeasure`.

**Main declarations**

- `ProbabilityTheory.tendsto_measureReal_sum_log_sub_quad_of_martingaleDiff`: scalar Hallin–van den Akker–Werker (2015, Prop. 1) quadratic log-likelihood ratio expansion.
- `ProbabilityTheory.rowPredictableCovMatrix`, `ProbabilityTheory.tendsto_measureReal_sum_log_sub_quad_multivariate`: multivariate `EuclideanSpace ℝ ι` quadratic log-likelihood expansion with bounded direction sequence `u n`.
- `ProbabilityTheory.exists_martingaleLAN_rademacher_witness`, `ProbabilityTheory.exists_not_martingaleLAN_uncentered_likelihood_counterexample`: non-vacuity and Display-(5)-sharpness witnesses.

**Sources**: [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Hall & Heyde 1980](https://doi.org/10.1016/c2013-0-10818-5), *Martingale Limit Theory and its Application*; [Le Cam & Yang 2000](https://doi.org/10.1007/978-1-4612-1166-2), *Asymptotics in Statistics*; [Hallin, van den Akker & Werker 2015](https://doi.org/10.1007/978-3-319-12442-1_9), *On Quadratic Expansions of Log-Likelihoods and a General Asymptotic Linearity Result*


### Lenglart Predictable Domination and Quadratic Variation Stabilization

`PaperLib.Statistics.Asymptotic.MartingaleLAN.Lenglart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/MartingaleLAN/Lenglart.lean) · 6 public theorems · 0 definitions · 552 lines

This module establishes the Lenglart predictable-truncation domination theorem and the equivalence in probability between optional and predictable quadratic variations for square-integrable martingale difference arrays under `ProbabilityTheory.IsCondLindebergArray`:

1. **Lenglart predictable-truncation domination** (`ProbabilityTheory.tendsto_measureReal_sum_nonneg_ge_zero_of_condExp`): predictable stopping truncation converts convergence in probability of cumulative conditional expectations of nonnegative integrable increments to convergence in probability of the sums.
2. **Row-maximum negligibility** (`ProbabilityTheory.tendsto_measureReal_fold_max_abs_ge_zero_of_condLindeberg`): under `ProbabilityTheory.IsCondLindebergArray`, row maxima `max_{j < k n} |ξ n j|` converge to `0` in `(P n)`-probability.
3. **Quadratic variation stabilization** (`ProbabilityTheory.tendsto_measureReal_sum_sq_sub_rowPredictableQuadVar_zero`): under `ProbabilityTheory.IsCondLindebergArray` and tightness in probability of `ProbabilityTheory.rowPredictableQuadVar`, the optional quadratic variation `∑ j ∈ Finset.range (k n), ξ n j ^ 2` and predictable quadratic variation `rowPredictableQuadVar ξ ℱ k P n` agree up to `o_P(1)`.

**Main declarations**

- `ProbabilityTheory.fold_max_zero_nonneg`, `ProbabilityTheory.fold_max_zero_le`, `ProbabilityTheory.le_fold_max_zero`
- `ProbabilityTheory.tendsto_measureReal_sum_nonneg_ge_zero_of_condExp`
- `ProbabilityTheory.tendsto_measureReal_fold_max_abs_ge_zero_of_condLindeberg`
- `ProbabilityTheory.tendsto_measureReal_sum_sq_sub_rowPredictableQuadVar_zero`

**Sources**: [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Hall & Heyde 1980](https://doi.org/10.1016/c2013-0-10818-5), *Martingale Limit Theory and its Application*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Lenglart 1977](https://openalex.org/W79899082), *Relation de domination entre deux processus*


### Parametric Log-Likelihood, Score, Fisher Matrix, and Cramér–Lehmann Regularity

`PaperLib.Statistics.Asymptotic.MaximumLikelihood.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/MaximumLikelihood/Basic.lean) · 37 public theorems · 9 definitions · 603 lines

Flags: 3 formalization caveats

Foundational definitions and regularity API for finite-dimensional parametric maximum likelihood estimation on `EuclideanSpace ℝ ι`:

1. **Sample log-likelihood, score vector, Hessian matrix, and Fisher information**: `ProbabilityTheory.singleLogLik`, `ProbabilityTheory.iidLogLik`, `ProbabilityTheory.singleScoreVec`, `ProbabilityTheory.singleHessianMat`, `ProbabilityTheory.iidScoreVec`, `ProbabilityTheory.iidHessianMat`, `ProbabilityTheory.parametricDensityMeasure`, and `ProbabilityTheory.densityFisherMatrix`.
2. **Cramér–Lehmann regularity**: `ProbabilityTheory.IsCramerRegularDensity` packages common measurable support `S`, positive normalized densities on open `U ∋ θ₀`, $C^2$ log-likelihoods on `U`, measurable scores and Hessians, centered $L^2(P₀)$ score, Bartlett identity with `I₀.PosDef`, and a local integrable Lipschitz Hessian envelope, together with basic probability, support, and coercivity consequences.
3. **Second-order Taylor bounds**: uniform quadratic expansions for `singleScoreVec`, `singleLogLik`, and `iidLogLik` under local Lipschitz Hessian control.

**Public declarations** (extracted from source; the module docstring lists none)

`singleLogLik`, `singleLogLik_def`, `singleLogLik_apply`, `iidLogLik`, `iidLogLik_def`, `iidLogLik_apply`, `exp_iidLogLik_eq_prod`, `singleScoreVec`, `singleScoreVec_def`, `singleScoreVec_ofLp`, `singleHessianMat`, `singleHessianMat_def`, `singleHessianMat_apply`, `iidScoreVec`, `iidScoreVec_def`, `iidScoreVec_ofLp`, `iidHessianMat`, `iidHessianMat_def`, `iidHessianMat_apply`, `iidScoreVec_eq_sum`, `iidScoreVec_eq_zero_of_isLocalMax`, `singleScoreVec_ofLp_eq_div`, `inner_singleScoreVec_eq_fderiv`, `inner_iidScoreVec_eq_fderiv`, `iidHessianMat_eq_sum`, `singleHessianMat_apply_eq_sub`, `parametricDensityMeasure`, `parametricDensityMeasure_def`, `densityFisherMatrix`, `densityFisherMatrix_def`, `densityFisherMatrix_apply`, `isSymm_densityFisherMatrix`, `IsCramerRegularDensity`, `isCramerRegularDensity_def`, `isCramerRegularDensity_iff`, `IsCramerRegularDensity.posDef_densityFisherMatrix`, `IsCramerRegularDensity.isProbabilityMeasure_parametricDensityMeasure`, `IsCramerRegularDensity.parametricDensityMeasure_compl_eq_zero`, `IsCramerRegularDensity.ae_mem_support`, `IsCramerRegularDensity.ae_forall_mem_support_of_hasLaw` …

**Sources**: [Cramér 1946](https://doi.org/10.1515/9781400883868), *Mathematical Methods of Statistics (PMS-9)*; [Lehmann 1999](https://doi.org/10.1007/b98855), *Elements of Large-Sample Theory*; [Casella & Berger 1993](https://doi.org/10.1201/9781003456285), *Statistical Inference*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*


### Strong Consistency of Local Maximum Likelihood Estimators and Gaussian Witnesses

`PaperLib.Statistics.Asymptotic.MaximumLikelihood.Consistency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/MaximumLikelihood/Consistency.lean) · 8 public theorems · 2 definitions · 435 lines

Flags: 1 formalization caveat

Following Cramér (1946) and Lehmann (1999, *Elements of Large-Sample Theory*, Chapter 7), this module establishes strong consistency of measurable local maximizers under `ProbabilityTheory.IsCramerRegularDensity`, together with multivariate Gaussian location regularity and unidentifiable non-regularity witnesses:

1. **Support-clamped log-likelihood**: `ProbabilityTheory.clampedIidLogLik` restricts the sample log-likelihood to observations in the measurable support `S` for global measurable selection.
2. **Strong consistency**: `ProbabilityTheory.exists_stronglyConsistent_localMax_iidLogLik` constructs measurable estimators via Kuratowski–Ryll-Nardzewski selection on closed balls around `θ₀` that converge a.s. to `θ₀` and eventually attain unconstrained local maxima of `iidLogLik` and `∏ i, f (X i) θ` with vanishing score `iidScoreVec = 0`.
3. **Gaussian and non-regularity witnesses**: `ProbabilityTheory.densityFisherMatrix_gaussianLocation`, `ProbabilityTheory.isCramerRegularDensity_gaussianLocation`, `ProbabilityTheory.not_isCramerRegularDensity_const`, and `ProbabilityTheory.not_isCramerRegularDensity_const_gaussianPDFReal`.

**Public declarations** (extracted from source; the module docstring lists none)

`clampedIidLogLik`, `clampedIidLogLik_def`, `clampedIidLogLik_apply`, `clampedIidLogLik_eq_iidLogLik`, `exists_stronglyConsistent_localMax_iidLogLik`, `densityFisherMatrix_gaussianLocation`, `isCramerRegularDensity_gaussianLocation`, `not_isCramerRegularDensity_const`, `not_isCramerRegularDensity_const_gaussianPDFReal`

**Sources**: [Cramér 1946](https://doi.org/10.1515/9781400883868), *Mathematical Methods of Statistics (PMS-9)*; [Lehmann 1999](https://doi.org/10.1007/b98855), *Elements of Large-Sample Theory*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Fahrmeir & Kaufmann 1985](https://doi.org/10.1214/aos/1176346597), *Consistency and Asymptotic Normality of the Maximum Likelihood Estimator in Generalized Linear Models*


### Score CLT, Bahadur Expansion, Quadratic LLR Expansion, and MLE Asymptotic Normality

`PaperLib.Statistics.Asymptotic.MaximumLikelihood.Normality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/MaximumLikelihood/Normality.lean) · 12 public theorems · 3 definitions · 718 lines

Following Cramér (1946), Lehmann (1999, *Elements of Large-Sample Theory*, Chapter 7), and van der Vaart (1998, *Asymptotic Statistics*, Chapter 5), this module proves asymptotic normality and quadratic log-likelihood expansions for consistent score roots under `ProbabilityTheory.IsCramerRegularDensity`:

1. **Normalized score sum and score CLT**: `ProbabilityTheory.normalizedScoreSum` converges in distribution to `multivariateGaussian 0 (densityFisherMatrix ν f θ₀)` (`ProbabilityTheory.tendstoInDistribution_normalizedScoreSum`).
2. **Convergence in probability of consistent score roots**: `a.s.` convergence implies norm convergence in probability (`ProbabilityTheory.tendsto_measureReal_norm_sub_ge_of_ae_tendsto`), and Carathéodory measurability yields `iidScoreVec ≠ 0` in probability tending to `0` (`ProbabilityTheory.tendsto_measureReal_iidScoreVec_ne_zero_of_ae`).
3. **Bahadur representation and quadratic LLR expansion**: consistent score roots satisfy `√m • (θ_hat m - θ₀) - I₀⁻¹ (normalizedScoreSum f X θ₀ m) → 0` in probability (`ProbabilityTheory.tendsto_measureReal_bahadur_remainder_iidScoreVec`), and both `√m`-tight and Bahadur estimators admit a second-order LLR remainder tending to `0` in probability (`ProbabilityTheory.tendsto_measureReal_llr_quadratic_remainder_iidScoreVec`).
4. **Asymptotic normality**: `√m • (θ_hat m - θ₀)` converges in distribution to `multivariateGaussian 0 (densityFisherMatrix ν f θ₀)⁻¹` (`ProbabilityTheory.tendstoInDistribution_sqrt_smul_sub_of_iidScoreVec`).

**Public declarations** (extracted from source; the module docstring lists none)

`normalizedScoreSum`, `normalizedScoreSum_def`, `normalizedScoreSum_apply`, `tendsto_measureReal_norm_sub_ge_of_ae_tendsto`, `tendstoInDistribution_normalizedScoreSum`, `tendsto_measureReal_iidScoreVec_ne_zero_of_ae`, `tendsto_measureReal_bahadur_remainder_iidScoreVec`, `iidLogLik_sub_eq_quadratic_add_remainder`, `tendsto_measureReal_llr_quadratic_remainder_of_tight`, `tendsto_measureReal_llr_quadratic_remainder_of_bahadur`, `tendsto_measureReal_llr_quadratic_remainder_iidScoreVec`, `tendstoInDistribution_sqrt_smul_sub_of_bahadur`, `tendstoInDistribution_sqrt_smul_sub_of_iidScoreVec`

**Sources**: [Cramér 1946](https://doi.org/10.1515/9781400883868), *Mathematical Methods of Statistics (PMS-9)*; [Lehmann 1999](https://doi.org/10.1007/b98855), *Elements of Large-Sample Theory*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*


### Minimax Risk Lower Bounds: Le Cam, Fano, and Assouad

`PaperLib.Statistics.Asymptotic.MinimaxLowerBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/MinimaxLowerBounds.lean) · 35 public theorems · 0 definitions · 1,306 lines

This module extends `PaperLib.Statistics.HighDimensional.MinimaxRisk` inside `namespace ProbabilityTheory` with total-variation, Bretagnolle–Huber Kullback–Leibler, Hellinger, and deterministic Bochner-integral forms of Le Cam's two-point method, generalized Fano's inequality, and Assouad's hypercube lemma on arbitrary measurable spaces and finite index sets.

**Main declarations**

- **Le Cam's two-point method**: `ProbabilityTheory.leCam_twoPoint_testing`, `ProbabilityTheory.leCam_twoPoint_testing_kernel`, `ProbabilityTheory.leCam_twoPoint_kernel_of_isLossSeparated`, `ProbabilityTheory.leCam_twoPoint_of_isLossSeparated`, `ProbabilityTheory.leCam_twoPoint_kernel`, `ProbabilityTheory.leCam_twoPoint`, `ProbabilityTheory.leCam_twoPoint_real`, `ProbabilityTheory.leCam_twoPoint_real_iSup`, `ProbabilityTheory.leCam_twoPoint_kl_of_isLossSeparated`, `ProbabilityTheory.leCam_twoPoint_kl`, `ProbabilityTheory.leCam_twoPoint_kl_exp`, `ProbabilityTheory.leCam_twoPoint_kl_real`, `ProbabilityTheory.leCam_twoPoint_kl_exp_real`, `ProbabilityTheory.leCam_twoPoint_hellinger`, `ProbabilityTheory.leCam_twoPoint_hellingerAffinity`, `ProbabilityTheory.leCam_twoPoint_hellingerAffinity_sq`, `ProbabilityTheory.leCam_twoPoint_sq_dist`, `ProbabilityTheory.leCam_twoPoint_sq_dist_real`.
- **Generalized Fano's inequality**: `ProbabilityTheory.fano_testing`, `ProbabilityTheory.fano_minimaxRisk_of_isPairwiseLossSeparated`, `ProbabilityTheory.fano_minimaxRisk`, `ProbabilityTheory.fano_minimaxRisk_of_le`, `ProbabilityTheory.fano_minimax`, `ProbabilityTheory.fano_minimax_sq_dist`.
- **Assouad's hypercube lemma**: `ProbabilityTheory.assouad_minimaxRisk_of_isLossSeparated`, `ProbabilityTheory.assouad_minimaxRisk_pinsker`, `ProbabilityTheory.assouad_minimaxRisk`, `ProbabilityTheory.assouad_minimaxRisk_kl`, `ProbabilityTheory.assouad_minimaxRisk_kl_exp`, `ProbabilityTheory.assouad_minimax`, `ProbabilityTheory.assouad_minimax_kl`, `ProbabilityTheory.assouad_minimax_kl_exp`.
- **Concrete non-vacuity and sharpness witnesses**: `ProbabilityTheory.exists_leCam_twoPoint_witness_bool`, `ProbabilityTheory.exists_fano_minimaxRisk_witness_fin3`, `ProbabilityTheory.exists_assouad_minimaxRisk_witness_fin2_bool`.

**Sources**: [Tsybakov 2008](https://doi.org/10.1007/b13794), *Introduction to Nonparametric Estimation*; [Wainwright 2019](https://doi.org/10.1017/9781108627771), *High-Dimensional Statistics*; [Le Cam 1986](https://doi.org/10.1007/978-1-4612-4946-7), *Asymptotic Methods in Statistical Decision Theory*; [Assouad 1983](https://doi.org/10.5802/aif.938), *Densité et dimension*


### Local Finite-Sample EM Contraction for Symmetric Two-Component Gaussian Mixtures

`PaperLib.Statistics.Asymptotic.MixtureEMContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/MixtureEMContraction.lean) · 2 public theorems · 1 definitions · 449 lines

This module assembles the sub-Gaussian true-parameter score concentration (`PaperLib.Statistics.Asymptotic.MixtureEMScore`) and uniform sparse Gram / local derivative contraction bounds (`PaperLib.Statistics.Asymptotic.MixtureEMGram`) to prove the finite-sample EM contraction guarantee of Balakrishnan, Wainwright, and Yu (*Ann. Statist.* **45** (2017), 77–120, Corollary 2) under standard Lean axioms.

**Main results**

- `PaperLib.Statistics.symTwoGmm_em_local_contraction_unit`: unit-scale finite-sample EM contraction under standard Gaussian noise.
- `PaperLib.Statistics.symTwoGmm_em_local_contraction`: scale-general finite-sample EM contraction for symmetric two-component isotropic Gaussian mixtures.

**Sources**: [Wainwright 2019](https://doi.org/10.1017/9781108627771), *High-Dimensional Statistics*; [Balakrishnan, Wainwright & Yu 2017](https://doi.org/10.1214/16-aos1435), *Statistical guarantees for the EM algorithm: From population to sample-based analysis*


### Uniform Sparse Gram Bounds and Local EM Contraction for Gaussian Mixtures

`PaperLib.Statistics.Asymptotic.MixtureEMGram` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/MixtureEMGram.lean) · 5 public theorems · 0 definitions · 844 lines

This module proves deterministic quarter-cover and binomial-entropy estimates, a uniform sparse Gram upper bound for independent standard multivariate Gaussian samples, and deterministic local contraction and one-step stability bounds for the sample EM iteration of a symmetric two-component spherical Gaussian mixture under standard Lean axioms.

**Main results**

- `PaperLib.Statistics.sum_inner_sq_le_two_mul_of_sphere_quarter_cover`: a `(1/4)`-cover of the unit sphere controls sparse Gram quadratic forms up to a factor of `2`.
- `PaperLib.Statistics.choose_le_exp_mul_div_pow`: standard binomial entropy upper bound.
- `PaperLib.Statistics.uniform_sparse_gram_gaussian_bound`: uniform high-probability sparse Gram upper bound over all nonempty subsets `S ⊆ Fin n` and all unit vectors.
- `PaperLib.Statistics.em_unit_contraction_of_sparse_gram_and_score`: deterministic local EM contraction under true-parameter score and uniform sparse Gram bounds.
- `PaperLib.Statistics.em_unit_one_step_of_full_gram`: deterministic small-sample one-step EM stability under a full Gram operator-norm bound.

**Sources**: [Wainwright 2019](https://doi.org/10.1017/9781108627771), *High-Dimensional Statistics*; [Balakrishnan, Wainwright & Yu 2017](https://doi.org/10.1214/16-aos1435), *Statistical guarantees for the EM algorithm: From population to sample-based analysis*


### Sub-Gaussian Score Concentration for Symmetric Two-Component Gaussian Mixture EM

`PaperLib.Statistics.Asymptotic.MixtureEMScore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/MixtureEMScore.lean) · 6 public theorems · 0 definitions · 714 lines

This module proves sub-Gaussian concentration of the finite-sample Expectation-Maximization (EM) update evaluated at the true parameter for a symmetric two-component isotropic Gaussian mixture on `EuclideanSpace ℝ (Fin d)`, under standard Lean axioms.

**Main results**

- `PaperLib.Statistics.hasSubgaussianMGF_comp_gaussianReal_of_lipschitz`: Lipschitz functions of a standard normal variable have sub-Gaussian moment generating functions.
- `PaperLib.Statistics.map_inner_prod_multivariateGaussian_one`: orthonormal pair projections of a standard multivariate Gaussian are independent standard normals.
- `PaperLib.Statistics.integral_tanh_mul_add_gaussianReal` and `PaperLib.Statistics.integral_tanh_inner_smul_multivariateGaussian_one`: one-dimensional and multivariate population EM fixed-point identities at the true parameter.
- `PaperLib.Statistics.hasSubgaussianMGF_inner_tanh_sub_multivariateGaussian_one`: unit projections of the centered EM score are sub-Gaussian with variance proxy `8`.
- `PaperLib.Statistics.symTwoGmmEmStep_at_true_concentration`: finite-sample high-probability concentration of the EM update evaluated at the true parameter.

**Sources**: [Wainwright 2019](https://doi.org/10.1017/9781108627771), *High-Dimensional Statistics*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Balakrishnan, Wainwright & Yu 2017](https://doi.org/10.1214/16-aos1435), *Statistical guarantees for the EM algorithm: From population to sample-based analysis*


### Multivariate Salicrú Divergence Tests, Independent Two-Sample Differences, and Confidence Duality

`PaperLib.Statistics.Asymptotic.MultivariateSalicru` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/MultivariateSalicru.lean) · 32 public theorems · 3 definitions · 1,341 lines

This module extends `PaperLib.Statistics.Asymptotic.SalicruTest` to finite-dimensional Euclidean parameter spaces `EuclideanSpace ℝ κ`, one-sample divergence statistics, independent two-sample product spaces without sample-ratio convergence assumptions, complex-plane isometric transport, and multivariate dual confidence regions:

1. **One-sample Salicrú statistic and harmonic-ratio bridge**: `oneSampleDivergenceStat` defines $2 N v \, d(\theta_1, \theta_2)$ with vanishing/symmetry/nonnegativity lemmas, exact factorization of `twoSampleDivergenceStat`, and $N_2(i) / (N_1(i) + N_2(i)) \to 1$ when $N_1(i) / N_2(i) \to 0$ and $N_2(i) > 0$.
2. **Independent two-sample Gaussian scaled-difference theorems without ratio limits**: on `(P₁ i).prod (P₂ i)`, if `√(N₁ i) • (θ₁ i - θ₀)` and `√(N₂ i) • (θ₂ i - θ₀)` converge in distribution to `multivariateGaussian 0 S` (`S.PosSemidef`) as `N₁ i, N₂ i → ∞`, then `√((N₁ i * N₂ i) / (N₁ i + N₂ i)) • (θ₁ i ω.1 - θ₂ i ω.2)` converges in distribution to the same law with **no** convergence assumption on `N₁ i / (N₁ i + N₂ i)`, together with univariate real counterparts and the one-shot univariate product $\chi^2_1$ theorem.
3. **Multivariate quadratic-remainder $\chi^2_{|\kappa|}$ limit theorems and confidence duality**: when `D` vanishes on the diagonal near `θ₀` and has off-diagonal expansion `(2 * v)⁻¹ * mahalanobisForm S` (`S.PosDef`), both `twoSampleDivergenceStat` (general and product) and `oneSampleDivergenceStat` converge in distribution to `TauCeti.Probability.chiSquaredMeasure (Fintype.card κ)` with level-`α` calibration and asymptotic `(1 - α)` coverage of dual confidence regions.
4. **Complex-plane isometric bridge and active witness**: `complexEuclideanEquiv` gives `ℂ ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin 2)`, and `exists_tendstoInDistribution_twoSampleDivergenceStat_prod_chiSquared_two_witness` instantiates the product theorem on `EuclideanSpace ℝ (Fin 2)` with non-diagonal covariance and oscillating sample-size ratios.

**Main declarations**

- `ProbabilityTheory.oneSampleDivergenceStat`, `ProbabilityTheory.twoSampleDivergenceStat_eq_div_mul_oneSampleDivergenceStat`, `ProbabilityTheory.tendsto_div_add_eq_one_of_tendsto_div_zero`, `ProbabilityTheory.tendsto_sqrt_div_add_eq_one_of_tendsto_div_zero`
- `ProbabilityTheory.tendstoInDistribution_twoSample_sub_multivariateGaussian`, `ProbabilityTheory.tendstoInDistribution_twoSample_sub_of_gaussianReal`, `ProbabilityTheory.tendstoInDistribution_twoSample_sub_gaussianReal`, `ProbabilityTheory.tendstoInDistribution_twoSampleDivergenceStat_prod_chiSquared_one`
- `ProbabilityTheory.tendsto_measureReal_abs_twoSampleDivergenceStat_sub_mahalanobisForm_ge`, `ProbabilityTheory.tendstoInDistribution_twoSampleDivergenceStat_chiSquared`
- `ProbabilityTheory.tendsto_measureReal_le_chiSquaredQuantile_twoSampleDivergenceStat_multivariate`
- `ProbabilityTheory.tendsto_measureReal_gt_chiSquaredQuantile_twoSampleDivergenceStat_multivariate`
- `ProbabilityTheory.tendstoInDistribution_twoSampleDivergenceStat_prod_chiSquared`, `ProbabilityTheory.tendsto_measureReal_le_chiSquaredQuantile_twoSampleDivergenceStat_prod`, `ProbabilityTheory.tendsto_measureReal_gt_chiSquaredQuantile_twoSampleDivergenceStat_prod`
- `ProbabilityTheory.tendsto_measureReal_abs_oneSampleDivergenceStat_sub_mahalanobisForm_ge`, `ProbabilityTheory.tendstoInDistribution_oneSampleDivergenceStat_chiSquared`, `ProbabilityTheory.tendsto_measureReal_le_chiSquaredQuantile_oneSampleDivergenceStat`, `ProbabilityTheory.tendsto_measureReal_gt_chiSquaredQuantile_oneSampleDivergenceStat`, `ProbabilityTheory.tendsto_measureReal_mem_dualConfidenceRegion_oneSampleDivergenceStat`, `tendsto_measureReal_mem_dualConfidenceRegion_twoSampleDivergenceStat_multivariate`
- `ProbabilityTheory.complexEuclideanEquiv`, `ProbabilityTheory.tendstoInDistribution_complexEuclideanEquiv_iff`, `exists_tendstoInDistribution_twoSampleDivergenceStat_prod_chiSquared_two_witness`

**Sources**: [Pardo 2010](https://doi.org/10.1201/9781420034813), *Statistical Inference Based on Divergence Measures*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Salicrú, Morales, Menéndez & Pardo 1994](https://doi.org/10.1006/jmva.1994.1068), *On the Applications of Divergence Type Measures in Testing Statistical Hypotheses*


### One-Sided Linear-Density LAN Without Upper Boundedness

`PaperLib.Statistics.Asymptotic.OneSidedLAN` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/OneSidedLAN.lean) · 10 public theorems · 0 definitions · 1,026 lines

Local asymptotic normality, mutual contiguity, Le Cam's third-lemma Gaussian mean shift, and the asymptotic Neyman–Pearson power envelope for one-sided (`h ≥ 0`) linear-density perturbations `linearPerturbPi μ ω n (toLp 2 ![h / √n])` assuming only `MemLp ω 2 μ`, `∫ ω ∂μ = 0`, and essential lower boundedness `∃ c, ∀ᵐ x ∂μ, -c ≤ ω x` — with no upper bound on `ω`.

**Main declarations**

- `ProbabilityTheory.eventually_linearPerturbPi_eq_withDensity_of_bddBelow`, `ProbabilityTheory.eventually_ac_linearPerturbPi_of_bddBelow`, `ProbabilityTheory.eventually_rnDeriv_linearPerturbPi_of_bddBelow`: eventual exact product density, absolute continuity, and log-likelihood Radon–Nikodym representation for `h ≥ 0`.
- `ProbabilityTheory.tendsto_measureReal_llr_sub_quadratic_of_bddBelow`: quadratic expansion of the log-likelihood ratio in `Measure.pi`-probability via a uniform one-sided `log (1 + u)` tail bound, dominated convergence, and the strong law of large numbers for `ω ^ 2`.
- `ProbabilityTheory.tendstoInDistribution_llr_linearPerturbPi_of_bddBelow`, `ProbabilityTheory.isMutuallyContiguous_linearPerturbPi_of_bddBelow`: Gaussian log-likelihood limit and mutual contiguity via Le Cam's first lemma.
- `ProbabilityTheory.tendstoInDistribution_scalar_shift_of_bddBelow`, `ProbabilityTheory.tendstoInDistribution_llr_shift_linearPerturbPi_of_bddBelow`: one-sided scalar Le Cam third-lemma shift and shifted log-likelihood distribution under local alternatives.
- `ProbabilityTheory.limsup_integral_le_power_bound_of_bddBelow`: asymptotic LAN power upper bound `1 - Φ(z_α - h * √I₀)` for all `[0, 1]`-valued tests of asymptotic size `≤ α`.
- `ProbabilityTheory.exists_oneSidedLAN_unbounded_above_unitUniform_witness`: concrete `[Nontrivial]` unbounded-above `L²` score `ω(x) = x ^ (-(1 / 4 : ℝ)) - 4 / 3` on `unitUniformMeasure` demonstrating applicability strictly beyond essentially bounded scores.

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Le Cam 1986](https://doi.org/10.1007/978-1-4612-4946-7), *Asymptotic Methods in Statistical Decision Theory*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Le Cam & Yang 1990](https://openalex.org/W3147513489), *Asymptotics in statistics : some basic concepts*


### Convergence in Outer Probability and Stochastic Order Notation

`PaperLib.Statistics.Asymptotic.OuterProbability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/OuterProbability.lean) · 22 public theorems · 6 definitions · 462 lines

This module develops Hoffmann-Jørgensen / van der Vaart–Wellner convergence in outer probability and outer/ordinary stochastic order predicates (`o_{ℙ^*}`, `O_{ℙ^*}`, `o_P`, `O_P`) along an arbitrary filter `l : Filter ι` over possibly varying measurable spaces `(Ω i, ℱ i, P i)`:

1. **Convergence in outer probability** (`ProbabilityTheory.TendstoInOuterProb`, `ProbabilityTheory.TendstoInOuterProbZero`): defined directly via Mathlib's `Measure` (which by Carathéodory's formula `MeasureTheory.measure_eq_iInf` already equals the outer measure on arbitrary subsets), together with exact equivalence to `MeasureTheory.TendstoInMeasure` on a fixed measure space (`tendstoInOuterProb_const_iff_tendstoInMeasure`).
2. **Stochastic order calculus** (`ProbabilityTheory.IsOuterLittleO`, `ProbabilityTheory.IsOuterBigO`, `ProbabilityTheory.IsStochasticLittleO`, `ProbabilityTheory.IsStochasticBigO`): division-free definitions along any real rate sequence `a : ι → ℝ`, closure under addition and real scalar multiplication, and the implications `o_{ℙ^*}(a) → O_{ℙ^*}(a)` and `o_P(a) → O_P(a)`.
3. **Non-degenerate witnesses** (`ProbabilityTheory.exists_outerProbability_witnesses`): concrete real-domain Gaussian witnesses demonstrating both satisfaction and failure of `IsOuterLittleO` and `IsOuterBigO`.

**Main declarations**

- `ProbabilityTheory.TendstoInOuterProb`, `ProbabilityTheory.tendstoInOuterProb_def`, `ProbabilityTheory.tendstoInOuterProb_iff`
- `ProbabilityTheory.TendstoInOuterProbZero`, `ProbabilityTheory.tendstoInOuterProbZero_def`, `ProbabilityTheory.tendstoInOuterProbZero_iff`
- `ProbabilityTheory.IsOuterLittleO`, `ProbabilityTheory.isOuterLittleO_def`, `ProbabilityTheory.isOuterLittleO_iff`
- `ProbabilityTheory.IsOuterBigO`, `ProbabilityTheory.isOuterBigO_def`, `ProbabilityTheory.isOuterBigO_iff`
- `ProbabilityTheory.IsStochasticLittleO`, `ProbabilityTheory.isStochasticLittleO_def`, `ProbabilityTheory.isStochasticLittleO_iff`
- `ProbabilityTheory.IsStochasticBigO`, `ProbabilityTheory.isStochasticBigO_def`, `ProbabilityTheory.isStochasticBigO_iff`
- `ProbabilityTheory.tendstoInOuterProb_refl`, `ProbabilityTheory.tendstoInOuterProb_const_iff_tendstoInMeasure`, `ProbabilityTheory.isOuterLittleO_one_iff_tendstoInOuterProbZero`
- `ProbabilityTheory.IsOuterLittleO.isOuterBigO`, `ProbabilityTheory.IsStochasticLittleO.isStochasticBigO`, `ProbabilityTheory.IsOuterLittleO.add`, `ProbabilityTheory.IsOuterBigO.add`, `ProbabilityTheory.IsOuterLittleO.const_smul`, `ProbabilityTheory.IsOuterBigO.const_smul`
- `ProbabilityTheory.exists_outerProbability_witnesses`

**Sources**: [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*


### Outer Stochastic Order Calculus, Moment Criteria, and Exponential Tail Bounds

`PaperLib.Statistics.Asymptotic.OuterStochasticOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/OuterStochasticOrder.lean) · 15 public theorems · 0 definitions · 511 lines

This module extends `PaperLib.Statistics.Asymptotic.OuterProbability` and `PaperLib.Statistics.Asymptotic.StochasticLandau` with outer subtraction, domination, moment, and exponential-tail criteria for outer and ordinary stochastic order (`o_{ℙ^*}`, `O_{ℙ^*}`, `o_P`, `O_P`) along a filter `l : Filter ι` over possibly varying measurable spaces `(Ω i, ℱ i, P i)`:

1. **Outer subtraction**: subtraction closure (`IsOuterLittleO.sub`, `IsOuterBigO.sub`) complementing the addition, negation, and finite-sum calculus in `StochasticLandau`.
2. **Domination and rate calculus**: a.e. scalar-multiple norm domination (`of_ae_le_mul`), max-rate addition (`add_max_rate`), and deterministic index-dependent scaling (`smul_deterministic`), building on pointwise norm domination (`of_norm_le`) and rate monotonicity (`mono_rate`) from `StochasticLandau`.
3. **Moment and exponential tail criteria**: Markov $L^1$ criteria, Chebyshev $L^2$ criterion, and sub-Gaussian exponential tail criteria, handling vanishing rates `a i = 0` via `MeasureTheory.integral_eq_zero_iff_of_nonneg_ae`.
4. **Concrete Gaussian witnesses**: `exists_outerStochasticOrder_witnesses` under `gaussianReal 0 1`.

**Main results**

- `ProbabilityTheory.IsOuterLittleO.sub`, `ProbabilityTheory.IsOuterBigO.sub`: subtraction closure for outer stochastic order.
- `ProbabilityTheory.IsStochasticBigO.of_ae_le_mul`, `ProbabilityTheory.IsStochasticLittleO.of_ae_le_mul`: almost-everywhere scalar-multiple norm domination.
- `ProbabilityTheory.IsOuterBigO.add_max_rate`, `ProbabilityTheory.IsStochasticBigO.add_max_rate`, `ProbabilityTheory.IsStochasticBigO.smul_deterministic`, `ProbabilityTheory.IsStochasticLittleO.smul_deterministic`: max-rate addition and deterministic index-dependent scalar multiplication.
- `ProbabilityTheory.isOuterBigO_of_integral_norm_le`, `ProbabilityTheory.isStochasticBigO_of_integral_norm_le`, `ProbabilityTheory.isStochasticLittleO_of_integral_norm_le`: Markov $L^1$ moment criteria for `O_{ℙ^*}`, `O_P`, and `o_P`.
- `ProbabilityTheory.isStochasticBigO_of_integral_norm_sq_le`: Chebyshev $L^2$ moment criterion for `O_P`.
- `ProbabilityTheory.isOuterBigO_of_exp_tail`, `ProbabilityTheory.isStochasticBigO_of_exp_tail`: sub-Gaussian / exponential tail criteria for `O_{ℙ^*}` and `O_P`.
- `ProbabilityTheory.exists_outerStochasticOrder_witnesses`: concrete standard normal witnesses separating the criteria.

**Sources**: [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*


### Perturbed-Zero Existence, Uniqueness, and Linearization for $C^1$ Estimating Equations

`PaperLib.Statistics.Asymptotic.PerturbedZero` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/PerturbedZero.lean) · 17 public theorems · 1 definitions · 626 lines

This module develops quantitative Banach-space and Euclidean perturbation theory for zeros of $C^1$ estimating equations $f(x) + \delta f(x) = 0$ near an isolated regular root $x_0$ of $f(x) = 0$:

1. **Perturbed Newton operator**: `ProbabilityTheory.perturbedNewtonMap` defines $T(x) = x - J_0^{-1}(f(x) + \delta f(x))$ for a continuous linear equivalence $J_0 : E \simeq_L F$, with fixed-point equivalence $T(x) = x \iff f(x) + \delta f(x) = 0$ and Fréchet derivative $-J_0^{-1} \circ ((f'(x) - J_0) + \delta f'(x))$.
2. **Local Banach-space $C^1$ contraction and linearization**: on a closed ball $\overline{B}(x_0, r)$ where $\|J_0^{-1}\|\,\|f'(x) - J_0\| \le 1/4$, $\|J_0^{-1}\|\,\|\delta f'(x)\| \le 1/4$, and $\|J_0^{-1}\|\,\|\delta f(x_0)\| \le r/2$, the perturbed Newton operator is a $(1/2)$-contraction mapping $\overline{B}(x_0, r)$ into itself. The Banach fixed-point theorem (`ContractingWith`) yields a unique root $x^* \in \overline{B}(x_0, r)$ of $f + \delta f = 0$, the quantitative error bound $\|x^* - x_0\| \le 2 \|J_0^{-1}\|\,\|\delta f(x_0)\|$, and the first-order Bahadur-type linearization bound $\|(x^* - x_0) + J_0^{-1}\delta f(x_0)\| \le \|J_0^{-1}\|(M_1 + M_2)\|x^* - x_0\|$.
3. **Existential $C^1$ local and global-compact perturbed-zero theorems**: when $x_0$ lies in the interior of $D_0$ and $f'$ is continuous at $x_0$ with $f'(x_0) = J_0$, small $C^1$ perturbations admit a unique zero in every sufficiently small closed ball around $x_0$; when in addition $D_0$ is compact and $x_0$ is the unique zero of $f$ on $D_0$, the perturbed equation admits a unique zero on all of $D_0$, lying inside $D_0 \cap B(x_0, d)$ for any prescribed $d > 0$.
4. **Euclidean specialization and sharpness counterexamples**: specializations to `EuclideanSpace ℝ (Fin p)` with nonsingular Jacobian matrix `J₀ : Matrix (Fin p) (Fin p) ℝ` (`IsUnit J₀.det`), and counterexamples demonstrating that both global uniqueness of the unperturbed zero on $D_0$ and the interior-point condition $x_0 \in \mathrm{int}(D_0)$ are indispensable.

**Main declarations**

- `ProbabilityTheory.perturbedNewtonMap`, `ProbabilityTheory.perturbedNewtonMap_def`, `ProbabilityTheory.perturbedNewtonMap_apply`, `ProbabilityTheory.perturbedNewtonMap_eq_self_iff`, `ProbabilityTheory.isFixedPt_perturbedNewtonMap_iff`, `ProbabilityTheory.hasFDerivAt_perturbedNewtonMap`.
- `ProbabilityTheory.lipschitzOnWith_perturbedNewtonMap_closedBall`, `ProbabilityTheory.mapsTo_perturbedNewtonMap_closedBall`, `ProbabilityTheory.contractingWith_perturbedNewtonMap_closedBall`, `ProbabilityTheory.norm_sub_add_symm_le_of_perturbed_zero`, `ProbabilityTheory.existsUnique_local_perturbed_zero_of_c1`.
- `ProbabilityTheory.exists_local_perturbed_zero_of_c1`, `ProbabilityTheory.exists_global_perturbed_zero_of_compact`.
- `ProbabilityTheory.existsUnique_local_perturbed_zero_euclidean`, `ProbabilityTheory.exists_local_perturbed_zero_euclidean`, `ProbabilityTheory.exists_global_perturbed_zero_euclidean`.
- `ProbabilityTheory.counterexample_nonunique_global_perturbed_zero`, `ProbabilityTheory.counterexample_boundary_perturbed_zero`.

**Sources**: [Ortega & Rheinboldt 2000](https://doi.org/10.1137/1.9780898719468), *Iterative Solution of Nonlinear Equations in Several Variables*; [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Newey & McFadden 1994](https://doi.org/10.1016/s1573-4412(05)80005-4), *Chapter 36 Large sample estimation and hypothesis testing*


### Linear-Density LAN, Local Limiting Power, LAN Power Bound, and Pitman Efficiency

`PaperLib.Statistics.Asymptotic.PitmanEfficiency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/PitmanEfficiency.lean) · 39 public theorems · 5 definitions · 1,182 lines

Flags: 3 formalization caveats

One-dimensional asymptotic testing theory built on `ProbabilityTheory.HasLAN`, Le Cam's third lemma, and `TauCeti`'s Gaussian quantile/CDF API: linear-density perturbation i.i.d. LAN (`linearPerturbPi`), scalar Le Cam third-lemma shift, Pitman local limiting power (van der Vaart Thm. 14.7), LAN asymptotic power upper bound (van der Vaart Thm. 15.4), Pitman slope/ARE bounds, and a sharp `[Nontrivial]` witness on `unitUniformMeasure`.

**Main declarations**

- `ProbabilityTheory.linearPerturbMeasure`, `ProbabilityTheory.linearPerturbPi`, `ProbabilityTheory.hasLAN_linearPerturbPi`, `ProbabilityTheory.HasLAN.tendstoInDistribution_scalar_shift`.
- `ProbabilityTheory.normalUpperQuantile`, `ProbabilityTheory.cdf_normalUpperQuantile`, `ProbabilityTheory.tendsto_measureReal_gt_of_tendstoInDistribution_gaussianReal`, `ProbabilityTheory.tendsto_measureReal_pitman_local_power`, `ProbabilityTheory.tendsto_measureReal_pitman_local_power_std`.
- `ProbabilityTheory.HasLAN.limsup_integral_le_power_bound`, `ProbabilityTheory.HasLAN.pitman_slope_le_sqrt_fisherInfo`, `ProbabilityTheory.HasLAN.pitman_slope_sq_le_fisherInfo`, `ProbabilityTheory.pitmanARE`, `ProbabilityTheory.pitmanEfficiency`, `ProbabilityTheory.HasLAN.pitmanEfficiency_le_one`, `ProbabilityTheory.exists_linearPerturb_unitUniform_lan_power_sharp_witness`.

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Lehmann 1999](https://doi.org/10.1007/b98855), *Elements of Large-Sample Theory*; [Noether 1955](https://doi.org/10.1214/aoms/1177728593), *On a Theorem of Pitman*; [van Eeden 1963](https://doi.org/10.1214/aoms/1177703876), *The Relation Between Pitman's Asymptotic Relative Efficiency of Two Tests and the Correlation Coefficient Between Their Test Statistics*; [Rothe 1981](https://doi.org/10.1214/aos/1176345470), *Some Properties of the Asymptotic Relative Pitman Efficiency*


### Asymptotic Stochastic Order ($O_p$ and $o_p$) with Random Rates and Event Restriction

`PaperLib.Statistics.Asymptotic.RandomStochasticOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/RandomStochasticOrder.lean) · 55 public theorems · 4 definitions · 823 lines

This module develops a universe-polymorphic calculus of asymptotic stochastic order ($O_p$ and $o_p$) for sequences in a seminormed additive commutative group, with random real-valued rates and restriction to an arbitrary event $E \subseteq \Omega$. All results are proved under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.IsBigOpOn`, `ProbabilityTheory.isBigOpOn_def`, `ProbabilityTheory.isBigOpOn_iff`, `ProbabilityTheory.IsBigOp`, `ProbabilityTheory.isBigOp_def`, `ProbabilityTheory.isBigOp_iff`, `ProbabilityTheory.IsLittleOpOn`, `ProbabilityTheory.isLittleOpOn_def`, `ProbabilityTheory.isLittleOpOn_iff`, `ProbabilityTheory.IsLittleOp`, `ProbabilityTheory.isLittleOp_def`, `ProbabilityTheory.isLittleOp_iff`: event-restricted and global $O_p$ and $o_p$ API.
- `ProbabilityTheory.isBigOp_one_iff_isStochBounded`, `ProbabilityTheory.isLittleOp_one_iff_tendstoInMeasure_zero`: bridges to `IsStochBounded` and `MeasureTheory.TendstoInMeasure`.
- `ProbabilityTheory.IsLittleOpOn.isBigOpOn`, `ProbabilityTheory.IsLittleOp.isBigOp`, `ProbabilityTheory.IsBigOpOn.mono_event`, `ProbabilityTheory.IsLittleOpOn.mono_event`, `ProbabilityTheory.IsBigOp.isBigOpOn`, `ProbabilityTheory.IsLittleOp.isLittleOpOn`, `ProbabilityTheory.IsBigOpOn.of_norm_le`, `ProbabilityTheory.IsLittleOpOn.of_norm_le`, `ProbabilityTheory.IsBigOpOn.of_eventually_norm_le_const_mul`, `ProbabilityTheory.isBigOpOn_const`, `ProbabilityTheory.isBigOp_const`, `ProbabilityTheory.isLittleOpOn_zero`, `ProbabilityTheory.isLittleOp_zero`: structural lemmas.
- `ProbabilityTheory.IsBigOpOn.add`, `ProbabilityTheory.IsLittleOpOn.add`, `ProbabilityTheory.IsBigOpOn.neg`, `ProbabilityTheory.IsLittleOpOn.neg`, `ProbabilityTheory.IsBigOpOn.sub`, `ProbabilityTheory.IsLittleOpOn.sub`, `ProbabilityTheory.IsBigOpOn.smul`, `ProbabilityTheory.IsLittleOpOn.smul`, `ProbabilityTheory.IsBigOpOn.smul_isBigOpOn`, `ProbabilityTheory.IsBigOpOn.smul_isLittleOpOn`, `ProbabilityTheory.IsLittleOpOn.smul_isBigOpOn`, `ProbabilityTheory.IsBigOpOn.mul`, `ProbabilityTheory.IsBigOpOn.mul_isLittleOpOn`, `ProbabilityTheory.IsLittleOpOn.mul_isBigOpOn`, `ProbabilityTheory.isBigOpOn_iff_inv_smul_one`, `ProbabilityTheory.isLittleOpOn_iff_inv_smul_one`, `ProbabilityTheory.isBigOpOn_mul_rate`, `ProbabilityTheory.isLittleOpOn_mul_rate`: algebraic calculus and rate rescaling.
- `ProbabilityTheory.isBigOpOn_one_of_integral_norm_le`, `ProbabilityTheory.isBigOp_one_of_integral_norm_le`, `ProbabilityTheory.isLittleOpOn_one_of_ae_tendsto_zero`, `ProbabilityTheory.isBigOp_one_of_aeStronglyMeasurable`, `ProbabilityTheory.isBigOpOn_one_of_ae_tendsto`, `ProbabilityTheory.isLittleOpOn_one_of_integral_norm_sq_tendsto_zero`, `ProbabilityTheory.IsBigOpOn.comp_lipschitz`, `ProbabilityTheory.IsLittleOpOn.comp_lipschitz`: convergence criteria and local Lipschitz composition.
- `ProbabilityTheory.exists_isBigOpOn_witness`, `ProbabilityTheory.exists_isBigOp_not_isLittleOp`: non-vacuity and sharpness witnesses.

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*


### Asymptotic Normality and Asymptotic Relative Efficiency of Estimators

`PaperLib.Statistics.Asymptotic.RelativeEfficiency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/RelativeEfficiency.lean) · 26 public theorems · 3 definitions · 481 lines

Flags: 1 formalization caveat

Standardized asymptotic normality, asymptotic relative efficiency (ARE) of real-valued estimator sequences along general filters, algebraic laws for ARE, and rate-rescaling transfer from Gaussian limit laws, proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.ProbabilityTheory.IsAsympNormalStd`: standardized asymptotic normality of an estimator sequence `(est i - θ) / σ i → gaussianReal 0 1` in distribution with `0 < σ i` eventually.
- `PaperLib.ProbabilityTheory.HasAsympRelativeEfficiency`: asymptotic relative efficiency `e` of `est₁` relative to `est₂` via `σ₂ i ^ 2 / σ₁ i ^ 2 → e`.
- `PaperLib.ProbabilityTheory.asympRelEfficiency`: functional asymptotic relative efficiency `Filter.limUnder l (fun i ↦ σ₂ i ^ 2 / σ₁ i ^ 2)`.

**Main results**

- `PaperLib.ProbabilityTheory.isAsympNormalStd_iff`, `PaperLib.ProbabilityTheory.IsAsympNormalStd.eventually_pos`, `PaperLib.ProbabilityTheory.IsAsympNormalStd.tendstoInDistribution`, `PaperLib.ProbabilityTheory.IsAsympNormalStd.mono_filter`: characterizations and filter monotonicity for standardized asymptotic normality.
- `PaperLib.ProbabilityTheory.hasAsympRelativeEfficiency_iff`, `PaperLib.ProbabilityTheory.HasAsympRelativeEfficiency.isAsympNormalStd_left`, `PaperLib.ProbabilityTheory.HasAsympRelativeEfficiency.isAsympNormalStd_right`, `PaperLib.ProbabilityTheory.HasAsympRelativeEfficiency.tendsto_ratio_sq`, `PaperLib.ProbabilityTheory.HasAsympRelativeEfficiency.mono_filter`, `PaperLib.ProbabilityTheory.asympRelEfficiency_apply`, `PaperLib.ProbabilityTheory.asympRelEfficiency_eq_of_tendsto`: characterizations and limit identification for asymptotic relative efficiency.
- `PaperLib.ProbabilityTheory.HasAsympRelativeEfficiency.nonneg`, `PaperLib.ProbabilityTheory.HasAsympRelativeEfficiency.asympRelEfficiency_eq`, `PaperLib.ProbabilityTheory.HasAsympRelativeEfficiency.unique`, `PaperLib.ProbabilityTheory.hasAsympRelativeEfficiency_self`, `PaperLib.ProbabilityTheory.HasAsympRelativeEfficiency.symm_inv`, `PaperLib.ProbabilityTheory.HasAsympRelativeEfficiency.trans_mul`: nonnegativity, uniqueness, reflexivity, reciprocal symmetry, and multiplicative transitivity of ARE.
- `PaperLib.ProbabilityTheory.isAsympNormalStd_of_tendstoInDistribution_gaussianReal`, `PaperLib.ProbabilityTheory.hasAsympRelativeEfficiency_of_tendstoInDistribution_gaussianReal`: rate-scaling transfer from centered Gaussian limit laws along arbitrary filters.

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Lehmann 1999](https://doi.org/10.1007/b98855), *Elements of Large-Sample Theory*; [Serfling 1980](https://doi.org/10.1002/9780470316481), *Approximation Theorems of Mathematical Statistics*


### Compact × Convex Strong Consistency and Riemannian Normal-Coordinate Huber Sandwich CLT

`PaperLib.Statistics.Asymptotic.RiemannianMEstimator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/RiemannianMEstimator.lean) · 40 public theorems · 7 definitions · 1,479 lines

Formalizes compact × convex slice-minimizer consistency on `Θ₁ ×ˢ Θ₂` and lifts the Euclidean Huber sandwich CLT and plug-in whitening Slutsky theorems to Riemannian normal coordinates.

**Main declarations**

- `ProbabilityTheory.{sliceArgmin,globalArgmin,convex_min_boundary}`, `ProbabilityTheory.exists_bounded_open_slice_minimizers_subset`, `ProbabilityTheory.nonempty_and_isCompact_globalArgmin_of_compact_convex`, `ProbabilityTheory.{tendsto,ae_tendsto}_argmin_of_{uniform,ae_uniform}_tendsto_compact_convex`.
- `TauCeti.Manifold.{maximalGeodesic_sub,riemannianExp_neg_curveVelocity,normalExp,coordLog}`, `TauCeti.Manifold.{gradCoord,hessCoordMatrix,normalCoordHessian}`, `TauCeti.Manifold.{mfderiv_riemannianLog_neg_curveVelocity,normalCoordHessian_eq_hessian}`, `TauCeti.Manifold.normalCoordHessian_eq_mvfderiv_normalCoordinateField`.
- `ProbabilityTheory.tendstoInDistribution_riemannian_huber_sandwich_multivariateGaussian`, `ProbabilityTheory.tendsto_measureReal_hessCoordMatrix_sub_ge`, `ProbabilityTheory.tendstoInDistribution_riemannian_empirical_hessian_slutsky`, `ProbabilityTheory.tendstoInDistribution_riemannian_sandwich_whitened_slutsky`, `ProbabilityTheory.tendstoInDistribution_riemannian_information_equality_slutsky`, `ProbabilityTheory.exists_{compact_convex_argmin,riemannian_huber_sandwich_circle}_witness`.

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Bhattacharya & Bhattacharya 2012](https://doi.org/10.1017/cbo9781139094764), *Nonparametric Inference on Manifolds*; [Patrangenaru & Ellingson 2015](https://doi.org/10.1201/b18969), *Nonparametric Statistics on Manifolds and Their Applications to Object Data Analysis*; [Bhattacharya & Patrangenaru 2003](https://doi.org/10.1214/aos/1046294456), *Large sample theory of intrinsic and extrinsic sample means on manifolds*; [Bhattacharya & Patrangenaru 2005](https://doi.org/10.1214/009053605000000093), *Large sample theory of intrinsic and extrinsic sample means on manifolds—II*


### Salicrú Two-Sample Divergence Tests, Quadratic-Remainder Chi-Squared Asymptotics, and Duality

`PaperLib.Statistics.Asymptotic.SalicruTest` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/SalicruTest.lean) · 34 public theorems · 3 definitions · 801 lines

Flags: 1 formalization caveat

This module formalizes the general two-sample divergence test statistic of Salicrú et al. (1994), asymptotic chi-squared quantile calibration for arbitrary sequences of test statistics converging in distribution to a positive-degree chi-squared law, the bivariate quadratic-remainder $\chi^2_1$ limit theorem for two-sample divergence statistics, and Lehmann–Romano confidence-region duality for threshold and chi-squared acceptance regions:

1. **Two-sample Salicrú divergence statistic and chi-squared decision regions**: `ProbabilityTheory.twoSampleDivergenceStat` defines the harmonic-size scaled statistic `2 * N₁ * N₂ / (N₁ + N₂) * v * d θ₁ θ₂`, paired with level-`α` chi-squared acceptance and rejection sets `ProbabilityTheory.chiSquaredAcceptSet` and `ProbabilityTheory.chiSquaredRejectSet`.
2. **Chi-squared quantile calibration and asymptotic level control**: exact CDF-quantile inversion `ProbabilityTheory.cdf_chiSquaredMeasure_quantile`, positivity `ProbabilityTheory.chiSquaredMeasure_quantile_pos`, and asymptotic acceptance/rejection limits `ProbabilityTheory.tendsto_measureReal_le_chiSquaredQuantile` and `ProbabilityTheory.tendsto_measureReal_gt_chiSquaredQuantile` for any family of statistics converging in distribution to `TauCeti.Probability.chiSquaredMeasure k` (`0 < k`).
3. **Bivariate quadratic-remainder $\chi^2_1$ asymptotic theorem**: when `r₁, r₂` converge in probability to `r₀`, their standardized difference `Z i ω = √((N₁ i * N₂ i) / (N₁ i + N₂ i)) * (r₁ i ω - r₂ i ω) / σ` converges in distribution to `gaussianReal 0 1`, and a bivariate contrast `D` vanishes on the diagonal near `r₀` with quadratic Hessian limit `1 / (2 * v * σ ^ 2)` off the diagonal, the quadratic remainder `twoSampleDivergenceStat (N₁ i) (N₂ i) v D (r₁ i ω) (r₂ i ω) - (Z i ω) ^ 2` vanishes in probability (`ProbabilityTheory.tendsto_measureReal_abs_twoSampleDivergenceStat_sub_sq_ge`), yielding the $\chi^2_1$ weak limit `ProbabilityTheory.tendstoInDistribution_twoSampleDivergenceStat_chiSquared_one` and asymptotic level-`α` calibration.
4. **Confidence-region duality bridge**: exact identification of `ProbabilityTheory.dualConfidenceRegion` for sublevel and chi-squared acceptance sets, finite-sample equivalence with `ProbabilityTheory.IsConfidenceRegion`, and asymptotic `(1 - α)`-coverage under chi-squared weak limits.
5. **Active non-vacuity witness**: `ProbabilityTheory.exists_tendstoInDistribution_twoSampleDivergenceStat_chiSquared_one_witness` instantiates the core theorem on `(ℝ, gaussianReal 0 1)` with a non-quadratic contrast `D x y = (x - y) ^ 2 / 2 + (x - y) ^ 4` whose remainder is genuinely nonzero at every finite sample size.

**Main declarations**

- `ProbabilityTheory.twoSampleDivergenceStat`, `ProbabilityTheory.chiSquaredAcceptSet`, `ProbabilityTheory.chiSquaredRejectSet`
- `ProbabilityTheory.cdf_chiSquaredMeasure_quantile`, `ProbabilityTheory.chiSquaredMeasure_quantile_pos`, `ProbabilityTheory.tendsto_measureReal_le_chiSquaredQuantile`, `ProbabilityTheory.tendsto_measureReal_gt_chiSquaredQuantile`
- `ProbabilityTheory.tendsto_measureReal_abs_twoSampleDivergenceStat_sub_sq_ge`, `ProbabilityTheory.tendstoInDistribution_twoSampleDivergenceStat_chiSquared_one`, `ProbabilityTheory.tendsto_measureReal_le_chiSquaredQuantile_twoSampleDivergenceStat`, `ProbabilityTheory.tendsto_measureReal_gt_chiSquaredQuantile_twoSampleDivergenceStat`
- `ProbabilityTheory.dualConfidenceRegion_sublevel_eq`, `ProbabilityTheory.dualConfidenceRegion_chiSquaredAcceptSet_eq`, `ProbabilityTheory.isConfidenceRegion_dualConfidenceRegion_sublevel_iff`, `ProbabilityTheory.isConfidenceRegion_dualConfidenceRegion_chiSquaredAcceptSet_iff`, `ProbabilityTheory.tendsto_measureReal_mem_dualConfidenceRegion_chiSquaredAcceptSet`, `ProbabilityTheory.tendsto_measureReal_mem_dualConfidenceRegion_twoSampleDivergenceStat`
- `ProbabilityTheory.exists_tendstoInDistribution_twoSampleDivergenceStat_chiSquared_one_witness`

**Sources**: [Pardo 2010](https://doi.org/10.1201/9781420034813), *Statistical Inference Based on Divergence Measures*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Salicrú, Morales, Menéndez & Pardo 1994](https://doi.org/10.1006/jmva.1994.1068), *On the Applications of Divergence Type Measures in Testing Statistical Hypotheses*


### Semialgebraic Parameter Spaces, Zariski Boundaries, and Chernoff Regularity

`PaperLib.Statistics.Asymptotic.SemialgebraicParameter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/SemialgebraicParameter.lean) · 77 public theorems · 14 definitions · 1,138 lines

Flags: 1 formalization caveat

Real algebraic and variational geometry of constrained and singular statistical parameter spaces in `EuclideanSpace ℝ (Fin k)` and real seminormed spaces:

1. **Semialgebraic sets and real Zariski closure**: `IsSemialgebraicSet` and `euclideanZariskiClosure` via `TauCeti.IsSemialgebraic` and `MvPolynomial.zariskiClosure`, with Boolean laws, polynomial sign loci, idempotence, and union distributivity.
2. **Relative Zariski interior and boundary**: `IsZariskiRelOpen`, `zariskiRelInterior`, and `zariskiRelBoundary`, partition of `S`, open-slice and singleton boundary vanishing, and evaluation on `[a, b)` in `EuclideanSpace ℝ (Fin 1)`.
3. **Algebraic components, Jacobian rank, and parameter singularities**: `IsRealAlgebraicSet`, `IsIrreducibleAlgebraicSet`, `IsAlgebraicComponent`, `jacobianRowSpan`, `jacobianRank`, `genericJacobianRank`, `IsParameterSingularity`, and nonsingularity of affine subspaces.
4. **Chernoff regularity and Drton's theorem**: `IsChernoffRegularAt`, convex, interior, exterior, and continuous linear equivalence laws, and `IsSemialgebraicSet.isChernoffRegularAt`.
5. **Benchmark witnesses**: coordinate cross `{x | x 0 * x 1 = 0}`, cuspidal cubic `{x | x 1 ^ 2 - x 0 ^ 3 = 0}`, and `VariationalAnalysis.dyadicZeroSet`.

**Main definitions**

- `PaperLib.ProbabilityTheory.IsSemialgebraicSet`, `PaperLib.ProbabilityTheory.euclideanZariskiClosure`, `PaperLib.ProbabilityTheory.IsZariskiRelOpen`, `PaperLib.ProbabilityTheory.zariskiRelInterior`, `PaperLib.ProbabilityTheory.zariskiRelBoundary`.
- `PaperLib.ProbabilityTheory.IsRealAlgebraicSet`, `PaperLib.ProbabilityTheory.IsIrreducibleAlgebraicSet`, `PaperLib.ProbabilityTheory.IsAlgebraicComponent`, `PaperLib.ProbabilityTheory.jacobianRowSpan`, `PaperLib.ProbabilityTheory.jacobianRank`, `PaperLib.ProbabilityTheory.genericJacobianRank`, `PaperLib.ProbabilityTheory.IsParameterSingularity`.
- `PaperLib.ProbabilityTheory.IsChernoffRegularAt`.

**Main results**

- `PaperLib.ProbabilityTheory.euclideanZariskiClosure_union`, `PaperLib.ProbabilityTheory.zariskiRelBoundary_singleton`, `PaperLib.ProbabilityTheory.zariskiRelBoundary_Ico_fin1`.
- In `PaperLib.ProbabilityTheory`: `not_isParameterSingularity_of_euclideanZariskiClosure_eq_translate_submodule`, `not_isParameterSingularity_affineSubspace`.
- `PaperLib.ProbabilityTheory.IsSemialgebraicSet.isChernoffRegularAt`.
- `PaperLib.ProbabilityTheory.isParameterSingularity_coordinateCross_zero`, `PaperLib.ProbabilityTheory.isParameterSingularity_cuspidalCubic_zero`, `PaperLib.ProbabilityTheory.not_isChernoffRegularAt_dyadicZeroSet_zero`.

**Literature-linked results**

- *theorem, exact match* — Nonsingularity of affine subspaces and Chernoff regularity of convex sets, interior points, and general semialgebraic parameter sets (Drton 2009). (4 declarations; Bochnak, Coste & Roy 1998; Chernoff 1954; Drton 2009)

**Sources**: [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Watanabe 2009](https://doi.org/10.1017/cbo9780511800474), *Algebraic Geometry and Statistical Learning Theory*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Drton 2009](https://doi.org/10.1214/07-aos571), *Likelihood ratio tests and singularities*; [Chernoff 1954](https://doi.org/10.1214/aoms/1177728725), *On the Distribution of the Likelihood Ratio*; [Self & Liang 1987](https://doi.org/10.1080/01621459.1987.10478472), *Asymptotic Properties of Maximum Likelihood Estimators and Likelihood Ratio Tests Under Nonstandard Conditions*


### Singular Gaussian Quadratic Forms and Asymptotic Moore–Penrose Wald Theory

`PaperLib.Statistics.Asymptotic.SingularQuadForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/SingularQuadForm.lean) · 17 public theorems · 4 definitions · 818 lines

This module develops the exact finite-sample distribution and asymptotic limit theory of Euclidean quadratic forms weighted by the Moore–Penrose pseudoinverse `S.pinv` of a possibly singular positive semidefinite covariance matrix `S`, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Spectral, kernel, and Borel-measurability properties of `Matrix.pinv`**: unitary spectral representation of the Moore–Penrose pseudoinverse of any Hermitian matrix, nonnegativity and kernel/strict-positivity characterizations of `matrixQuadForm S.pinv μ` for `S.PosSemidef`, and Borel measurability of `Matrix.pinv` on arbitrary finite index types.
2. **Cochran–Mathai–Provost singular Gaussian quadratic form theorem**: exact noncentral and central chi-squared pushforward and `HasLaw` identifications for `matrixQuadForm S.pinv` under `multivariateGaussian m S` with `S.rank` degrees of freedom.
3. **Singular Wald asymptotic chi-squared convergence and divergence under alternatives**: asymptotic equivalence between the empirical singular Wald statistic `n * matrixQuadForm (S_hat n).pinv (Y n)` and the oracle form `matrixQuadForm S.pinv (√n • Y n)`, asymptotic `chiSquaredMeasure (S.rank : ℝ)` convergence under `√n • Y n → N(0, S)` and entrywise consistency `(S_hat n).pinv → S.pinv`, and divergence in probability above every threshold `M` under fixed alternatives `Y n → μ` with `S.pinv.toEuclideanLin μ ≠ 0`.
4. **Explicit `Fin 2` positive and kernel-sharpness witnesses**: concrete rank-1 singular covariance witnesses on `S = !![1, -1; -1, 1]`.

**Main results**

- `Matrix.IsHermitian.pinv_eq_spectral`, `Matrix.PosSemidef.matrixQuadForm_pinv_nonneg`, `Matrix.PosSemidef.ker_pinv_toEuclideanLin_eq_ker_toEuclideanLin`, `Matrix.PosSemidef.matrixQuadForm_pinv_eq_zero_iff`, `Matrix.PosSemidef.zero_lt_matrixQuadForm_pinv_iff`, `Matrix.measurable_pinv_of_fintype`: spectral formula, definite locus, and Borel measurability of `Matrix.pinv`.
- `ProbabilityTheory.continuous_matrixQuadForm`, `ProbabilityTheory.map_matrixQuadForm_pinv_multivariateGaussian`, `ProbabilityTheory.hasLaw_matrixQuadForm_pinv_multivariateGaussian_noncentral`, `ProbabilityTheory.map_matrixQuadForm_pinv_multivariateGaussian_zero`, `ProbabilityTheory.hasLaw_matrixQuadForm_pinv_multivariateGaussian`: continuity and exact (noncentral and central) chi-squared laws of singular Gaussian quadratic forms.
- `ProbabilityTheory.tendstoInDistribution_matrixQuadForm_pinv_chiSquared`, `ProbabilityTheory.tendsto_measureReal_abs_singularWaldStat_sub_matrixQuadForm_pinv_ge`, `ProbabilityTheory.tendstoInDistribution_singularWaldStat_chiSquared`, `ProbabilityTheory.tendsto_measureReal_singularWaldStat_gt_of_pinv_toEuclideanLin_ne_zero`: singular Wald asymptotic chi-squared limit and divergence under non-orthogonal alternatives.
- `ProbabilityTheory.exists_fin_two_singular_gaussian_quadForm_chiSquared`, `ProbabilityTheory.exists_fin_two_singular_quadForm_ker_zero`: explicit `Fin 2` rank-1 singular chi-squared and kernel-sharpness witnesses.

**Sources**: [Mathai & Provost 1992](https://openalex.org/W182452766), *Quadratic Forms in Random Variables: Theory and Applications*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Moore 1977](https://doi.org/10.1080/01621459.1977.10479921), *Generalized Inverses, Wald's Method, and the Construction of Chi-Squared Tests of Fit*


### Stochastic Equicontinuity, Uniform Convergence in Probability, and Extremum Estimator Consistency

`PaperLib.Statistics.Asymptotic.StochasticEquicontinuity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/StochasticEquicontinuity.lean) · 16 public theorems · 2 definitions · 628 lines

This module develops general asymptotic tools for convergence in probability and extremum estimation on compact metric parameter spaces:

1. **Stochastic boundedness and $L^2$ convergence in probability**: `ProbabilityTheory.IsStochBounded`, Markov's inequality criterion (`ProbabilityTheory.isStochBounded_of_integral_le`), closure under sums and scalar products, Chebyshev's $L^2$ convergence-in-probability criterion (`ProbabilityTheory.tendstoInMeasure_const_of_integral_sq_tendsto_zero`), and arithmetic rules for sequences converging in probability to constants.
2. **Stochastic Lipschitz equicontinuity and uniform convergence in probability on compact sets (Newey–McFadden Lemma 2.9)**: `ProbabilityTheory.IsStochLipschitzOn` and `ProbabilityTheory.exists_measurable_envelope_tendstoInMeasure_of_isCompact`, which constructs a measurable uniform discrepancy envelope $U_n(\omega) \ge \sup_{\theta \in K} |L_n(\theta, \omega)
- L_\infty(\theta)|$ converging to $0$ in probability whenever $K$ is compact, $L_\infty$ is continuous on $K$, $L_n(\theta) \overset{p}{\to} L_\infty(\theta)$ pointwise on $K$, and $L_n$ is stochastically Lipschitz on $K$.
3. **Consistency of extremum estimators in probability (Newey–McFadden Theorem 2.1)**: `ProbabilityTheory.tendstoInMeasure_argmin_of_isCompact`, bridging uniform convergence in probability and unique minimization on compact sets to `ProbabilityTheory.tendsto_measureReal_dist_ge_of_isApproxMaximizer` from `PaperLib.Statistics.Asymptotic.MEstimator`.

**Main declarations**

- `ProbabilityTheory.IsStochBounded`, `ProbabilityTheory.isStochBounded_def`, `ProbabilityTheory.isStochBounded_iff`, `ProbabilityTheory.isStochBounded_of_integral_le`, `ProbabilityTheory.isStochBounded_const`, `ProbabilityTheory.IsStochBounded.add`, `ProbabilityTheory.IsStochBounded.const_mul`: stochastic boundedness ($O_p(1)$).
- `ProbabilityTheory.tendstoInMeasure_const_of_integral_sq_tendsto_zero`, `ProbabilityTheory.tendstoInMeasure_const_of_tendsto`, `ProbabilityTheory.tendstoInMeasure_add_const`, `ProbabilityTheory.tendstoInMeasure_sub_const`, `ProbabilityTheory.tendstoInMeasure_const_mul_const`, `ProbabilityTheory.tendstoInMeasure_mul_const`: $L^2$ and arithmetic convergence in probability.
- `ProbabilityTheory.IsStochLipschitzOn`, `ProbabilityTheory.isStochLipschitzOn_def`, `ProbabilityTheory.isStochLipschitzOn_iff`, `ProbabilityTheory.exists_measurable_envelope_tendstoInMeasure_of_isCompact`: stochastic Lipschitz equicontinuity and uniform convergence in probability on compact metric sets.
- `ProbabilityTheory.tendstoInMeasure_argmin_of_isCompact`: consistency in probability of approximate minimizers on compact metric sets.

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Newey & McFadden 1994](https://doi.org/10.1016/s1573-4412(05)80005-4), *Chapter 36 Large sample estimation and hypothesis testing*; [Newey 1991](https://doi.org/10.2307/2938179), *Uniform Convergence in Probability and Stochastic Equicontinuity*; [Andrews 1994](https://doi.org/10.2307/2951475), *Asymptotics for Semiparametric Econometric Models Via Stochastic Equicontinuity*


### Stochastic Equicontinuity and Uniform Convergence for Extremum Estimators

`PaperLib.Statistics.Asymptotic.StochasticEquicontinuityExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/StochasticEquicontinuityExt.lean) · 30 public theorems · 1 definitions · 830 lines

This module develops stochastic boundedness (`O_P(1)`), uniform convergence in probability on compact parameter spaces under stochastic Hölder equicontinuity, and consistency of exact and `o_P(1)`-approximate extremum estimators (maximizers and minimizers) following Whitney K. Newey and Daniel McFadden (1994, *Handbook of Econometrics*, Vol. IV, Ch. 36):

1. **Stochastic boundedness (`ProbabilityTheory.IsTightInProb`)**: `O_P(1)` closure under constants, dominated absolute values, sums, differences, products, convergence in probability or measure, distributional convergence, and `O_P(1) * o_P(1) = o_P(1)`.
2. **Uniform convergence from stochastic Hölder equicontinuity**: pointwise convergence in probability plus stochastic `α`-Hölder equicontinuity (`0 < α`) on a compact pseudometric set `Θ` with continuous limit `Q₀` implies uniform convergence in probability over `Θ` in both existential and `sSup` forms.
3. **Extremum-estimator consistency on compact parameter sets**: consistency in probability (and `TendstoInMeasure` on a fixed finite measure space) for exact and `o_P(1)`-approximate maximizers and minimizers when `Q₀` is continuous on compact `Θ` with a unique extremizer `θ₀ ∈ Θ`.

**Main declarations**

- `ProbabilityTheory.IsTightInProb`, `ProbabilityTheory.isTightInProb_def`, `ProbabilityTheory.isTightInProb_iff`, `ProbabilityTheory.IsTightInProb.const`, `ProbabilityTheory.IsTightInProb.mono_abs`, `ProbabilityTheory.IsTightInProb.neg`, `ProbabilityTheory.IsTightInProb.add`, `ProbabilityTheory.IsTightInProb.sub`, `ProbabilityTheory.IsTightInProb.mul`, `ProbabilityTheory.IsTightInProb.of_tendsto_prob`, `ProbabilityTheory.IsTightInProb.of_tendstoInMeasure`, `ProbabilityTheory.IsTightInProb.norm_of_tendstoInDistribution`, `ProbabilityTheory.IsTightInProb.of_tendstoInDistribution`, `ProbabilityTheory.IsTightInProb.tendsto_mul_zero_of_tendsto_prob`.
- `ProbabilityTheory.bddAbove_abs_sub_image_of_holder`, `ProbabilityTheory.tendsto_prob_exists_of_stochastic_holder`, `ProbabilityTheory.tendsto_prob_sSup_of_stochastic_holder`, `ProbabilityTheory.tendsto_prob_sSup_of_nonneg_stochastic_holder`.
- `ProbabilityTheory.tendsto_prob_dist_of_approx_max_of_uniform`, `ProbabilityTheory.tendsto_prob_dist_of_exists_uniform_of_unique_max`, `ProbabilityTheory.tendsto_prob_dist_of_approx_max_of_sSup`, `ProbabilityTheory.tendsto_prob_dist_of_uniform_of_unique_max`, `ProbabilityTheory.tendsto_prob_dist_of_continuousOn_sSup_of_unique_max`, `ProbabilityTheory.tendsto_prob_dist_of_approx_min_of_uniform`, `ProbabilityTheory.tendsto_prob_dist_of_exists_uniform_of_unique_min`, `ProbabilityTheory.tendsto_prob_dist_of_approx_min_of_sSup`, `ProbabilityTheory.tendsto_prob_dist_of_uniform_of_unique_min`, `ProbabilityTheory.tendsto_prob_dist_of_continuousOn_sSup_of_unique_min`, `ProbabilityTheory.tendstoInMeasure_of_approx_max_of_uniform`, `ProbabilityTheory.tendstoInMeasure_of_unique_max_of_uniform`, `ProbabilityTheory.tendstoInMeasure_of_unique_min_of_uniform`.

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Newey & McFadden 1994](https://doi.org/10.1016/s1573-4412(05)80005-4), *Chapter 36 Large sample estimation and hypothesis testing*; [Newey 1991](https://doi.org/10.2307/2938179), *Uniform Convergence in Probability and Stochastic Equicontinuity*; [Andrews 1994](https://doi.org/10.2307/2951475), *Asymptotics for Semiparametric Econometric Models Via Stochastic Equicontinuity*


### Stochastic Landau Calculus (`o_p` and `O_p`)

`PaperLib.Statistics.Asymptotic.StochasticLandau` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/StochasticLandau.lean) · 60 public theorems · 0 definitions · 718 lines

This module develops the general stochastic Landau calculus (`o_p(a_i)` and `O_p(a_i)`) along an arbitrary filter `l : Filter ι` over possibly varying measurable spaces `(Ω i, ℱ i, P i)`, bridging `ProbabilityTheory.IsStochasticLittleO`, `ProbabilityTheory.IsStochasticBigO`, `ProbabilityTheory.IsOuterLittleO`, `ProbabilityTheory.IsOuterBigO`, `ProbabilityTheory.IsStochBounded`, `MeasureTheory.TendstoInMeasure`, and `MeasureTheory.TendstoInDistribution`:

1. **Bridges**: equivalence between unit-rate `IsStochasticLittleO` on a fixed measure space and `MeasureTheory.TendstoInMeasure` to `0`, specialization to `R i ω - c`, and equivalence between sequential unit-rate `IsStochasticBigO` on a fixed finite measure space and `IsStochBounded`.
2. **Rate normalization**: when `∀ᶠ i in l, a i ≠ 0`, outer and measurable stochastic order conditions at rate `a` reduce to unit rate for `(a i)⁻¹ • R i ω`.
3. **Algebraic and comparison calculus**: closure under zero, negation, subtraction, addition, constant scalar multiplication, finite sums, scalar-vector products (`o_p(a) • O_p(b) = o_p(ab)`, `O_p(a) • o_p(b) = o_p(ab)`, `O_p(a) • O_p(b) = O_p(ab)`, `o_p(a) • o_p(b) = o_p(ab)` and real `mul` specializations), norm domination, rate monotonicity, and composition with deterministic `Asymptotics.IsBigO` / `IsLittleO`.
4. **Continuous mapping and weak-convergence boundedness**: point continuity preservation for `TendstoInMeasure` to a constant and `O_p(1)` from `TendstoInDistribution`.

**Main declarations**

- Bridges: `isStochasticLittleO_const_one_iff_tendstoInMeasure`, `IsStochasticLittleO.tendstoInMeasure`, `isOuterBigO_const_one_iff_isStochBounded`, `isStochasticBigO_const_one_iff_isStochBounded`
- Rate normalization: `isOuterLittleO_iff_div`, `isStochasticLittleO_iff_div`, `isOuterBigO_iff_div`, `isStochasticBigO_iff_div`
- Linear and product calculus: `IsStochasticLittleO.add`, `IsStochasticBigO.add`, `IsStochasticLittleO.neg`, `IsStochasticBigO.neg`, `IsStochasticLittleO.sub`, `IsStochasticBigO.sub`, `IsStochasticLittleO.const_smul`, `IsStochasticBigO.const_smul`, `IsStochasticLittleO.finset_sum`, `IsStochasticBigO.finset_sum`, `IsStochasticLittleO.smul_isStochasticBigO`, `IsStochasticBigO.smul_isStochasticLittleO`, `IsStochasticBigO.smul_isStochasticBigO`, `IsStochasticLittleO.smul_isStochasticLittleO`, `IsStochasticLittleO.mul_isStochasticBigO`, `IsStochasticBigO.mul_isStochasticBigO`
- Comparison and mapping: `IsStochasticLittleO.of_norm_le`, `IsStochasticBigO.of_norm_le`, `IsStochasticLittleO.mono_rate`, `IsStochasticBigO.mono_rate`, `tendstoInMeasure_comp_continuousAt`, `tendstoInDistribution_isStochasticBigO_one`

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Lehmann 1999](https://doi.org/10.1007/b98855), *Elements of Large-Sample Theory*


### Filter-Indexed Stochastic Order Calculus

`PaperLib.Statistics.Asymptotic.StochasticOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/StochasticOrder.lean) · 48 public theorems · 5 definitions · 857 lines

This module extends filter-indexed stochastic boundedness (`ProbabilityTheory.IsBigOInProbabilityAt`, $O_{\mathbb{P}}$) from `PaperLib.Statistics.Asymptotic.UStatisticConcentration` with the companion asymptotic stochastic-order predicates $o_{\mathbb{P}}$, $\Omega_{\mathbb{P}}$, $\omega_{\mathbb{P}}$, $\Theta_{\mathbb{P}}$, and the with-high-probability predicate `ProbabilityTheory.WithHighProbabilityAt`, parameterized over an arbitrary filter $l$ on an index type $\iota$ and a family of measures $\mu_k$ on measurable spaces $\Omega_k$.

**Main declarations**

- `ProbabilityTheory.IsLittleOInProbabilityAt`, `ProbabilityTheory.IsBigOmegaInProbabilityAt`, `ProbabilityTheory.IsLittleOmegaInProbabilityAt`, `ProbabilityTheory.IsBigThetaInProbabilityAt`, `ProbabilityTheory.WithHighProbabilityAt` (with `_def` and `@[simp]` `_iff` unfolding APIs).
- `ProbabilityTheory.isBigOInProbabilityAt_iff_le`, `ProbabilityTheory.isBigOInProbabilityAt_iff_div`, `ProbabilityTheory.isLittleOInProbabilityAt_iff_le`, `ProbabilityTheory.isLittleOInProbabilityAt_iff_div`, `ProbabilityTheory.isBigOmegaInProbabilityAt_iff_div`, `ProbabilityTheory.isLittleOmegaInProbabilityAt_iff_div`: weak-inequality and ratio characterizations under eventually nonzero scales.
- `ProbabilityTheory.withHighProbabilityAt_of_tendsto_compl_zero`, `ProbabilityTheory.withHighProbabilityAt_iff_compl`, `ProbabilityTheory.WithHighProbabilityAt.mono`, `ProbabilityTheory.WithHighProbabilityAt.inter`, `ProbabilityTheory.WithHighProbabilityAt.of_eventually_ae`, `ProbabilityTheory.WithHighProbabilityAt.mono_filter`: closure properties of high-probability events.
- Algebraic calculus, asymptotic scale-transfer bridges, high-probability bridges, deterministic embeddings, and Markov's inequality bridge (`IsLittleOInProbabilityAt.add`, `sub`, `neg`, `const_mul`, `of_ae_abs_le`, `mul_isBigO`, `isBigOInProbabilityAt`, `withHighProbabilityAt_abs_lt`; `IsBigOInProbabilityAt.isLittleOInProbabilityAt_of_isLittleO`; `IsBigOmegaInProbabilityAt.isLittleOmegaInProbabilityAt_of_isLittleO`, `mono`, `of_ae_abs_ge`; `IsLittleOmegaInProbabilityAt.isBigOmegaInProbabilityAt`, `withHighProbabilityAt_ge`; `IsBigThetaInProbabilityAt.of_ae_abs_eq`, `mono_asymp`; `isLittleOInProbabilityAt_of_deterministic`, `isBigThetaInProbabilityAt_of_deterministic`, `isBigOInProbabilityAt_of_ae_nonneg_integral_le`).
- `ProbabilityTheory.isBigOInProbabilityAt_and_not_isLittleOInProbabilityAt_dirac`, `ProbabilityTheory.isBigThetaInProbabilityAt_nat_succ_dirac`, `ProbabilityTheory.withHighProbabilityAt_fin_uniform`: non-vacuity and separation witnesses.

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Moment Bridges, Bounded Convergence, and Localization for Stochastic Orders

`PaperLib.Statistics.Asymptotic.StochasticOrderMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/StochasticOrderMoments.lean) · 9 public theorems · 0 definitions · 400 lines

This module complements `PaperLib.Statistics.Asymptotic.StochasticOrder` with moment-to-stochastic-order bridges (Markov $L^1$ and Chebyshev $L^2$ bounds), a bounded $L^1$-convergence theorem from $o_{\mathbb{P}}(1)$, equivalence between $o_{\mathbb{P}}(1)$ on a fixed finite measure space and `MeasureTheory.TendstoInMeasure`, multiplicative closure of $o_{\mathbb{P}}$, and localization of $O_{\mathbb{P}}$ and $o_{\mathbb{P}}$ onto events holding with high probability (`ProbabilityTheory.WithHighProbabilityAt`).

**Main results**

- `PaperLib.ProbabilityTheory.IsLittleOInProbabilityAt.mul`: product of two $o_{\mathbb{P}}$ families.
- `PaperLib.ProbabilityTheory.isBigOInProbabilityAt_of_withHighProbabilityAt`, `PaperLib.ProbabilityTheory.isLittleOInProbabilityAt_of_withHighProbabilityAt`: localization of $O_{\mathbb{P}}(r)$ and $o_{\mathbb{P}}(r)$ onto measurable high-probability events.
- `PaperLib.ProbabilityTheory.isLittleOInProbabilityAt_one_iff_tendstoInMeasure`: equivalence of $o_{\mathbb{P}}(1)$ with `MeasureTheory.TendstoInMeasure` on a fixed finite measure space.
- `PaperLib.ProbabilityTheory.isLittleOInProbabilityAt_of_tendsto_integral_abs`, `PaperLib.ProbabilityTheory.isBigOInProbabilityAt_of_bounded_integral_abs`, `PaperLib.ProbabilityTheory.isBigOInProbabilityAt_of_bounded_integral_sq`: $L^1$ and $L^2$ Markov and Chebyshev moment bridges.
- `PaperLib.ProbabilityTheory.tendsto_integral_abs_of_isLittleOInProbabilityAt_of_bdd`: bounded $L^1$ convergence from $o_{\mathbb{P}}(1)$ on probability spaces.
- Strict inclusion $o_{\mathbb{P}}(1) \subsetneq O_{\mathbb{P}}(1)$ on `(unitInterval, volume)`: see the separation theorem `PaperLib.ProbabilityTheory.exists_isBigOInProbabilityAt_not_isLittleOInProbabilityAt_unitInterval`

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*


### Two-Sample $U$-Statistics: Fixed-Ratio Central Limit Theorem

`PaperLib.Statistics.Asymptotic.TwoSample.Asymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/TwoSample/Asymptotics.lean) · 1 public theorems · 0 definitions · 558 lines

Two-sample Hoeffding $U$-statistic central limit theorem under fixed sample allocation ratio $m_i / (m_i + n_i) \to \lambda \in (0, 1)$, together with nondegenerate and strictly degenerate uniform-measure examples on $(\mathbb{R}, \mathrm{Unif}([0, 1]))$, proved under standard Lean axioms.

**Main results**

- `PaperLib.Statistics.Asymptotic.tendstoInDistribution_twoSampleUStat`: $\sqrt{m_i + n_i}\,(U_{m_i, n_i}(h; X, Y) - \Delta) \xrightarrow{d} \mathcal{N}(0, \mathrm{Var}(\varphi_1) / \lambda + \mathrm{Var}(\varphi_2) / (1 - \lambda))$.

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Two-Sample $U$-Statistics: Hoeffding Decomposition and ANOVA Identity

`PaperLib.Statistics.Asymptotic.TwoSample.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/TwoSample/Basic.lean) · 40 public theorems · 7 definitions · 499 lines

Flags: 2 formalization caveats

Definitions, measurability, $L^p$ preservation, unbiasedness, first-order Hájek projections, doubly centered Hoeffding ANOVA kernel, exact algebraic remainder identity, and variance decomposition for degree-$(1, 1)$ two-sample $U$-statistics on arbitrary probability spaces $(\alpha, \mu)$ and $(\beta, \nu)$, proved strictly under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.twoSampleUStat`, `ProbabilityTheory.twoSampleUStatMean`: empirical two-sample $U$-statistic $(m n)^{-1} \sum_{i, j} h(x_i, y_j)$ and its mean $\Delta = \mathbb{E}[h(X, Y)]$.
- `ProbabilityTheory.twoSampleProjLeft`, `ProbabilityTheory.twoSampleProjRight`: centered first-order projections $\varphi_1(x) = \int h(x, y)\,\mathrm{d}\nu(y) - \Delta$ and $\varphi_2(y) = \int h(x, y)\,\mathrm{d}\mu(x) - \Delta$.
- `ProbabilityTheory.twoSampleDegenerateKernel`, `ProbabilityTheory.twoSampleHajekProj`, `ProbabilityTheory.twoSampleUStatRemainder`: doubly centered ANOVA kernel $W$, Hájek projection $\widehat{U}_{m, n}$, and exact remainder identity `twoSampleUStatRemainder_eq_sum_degenerateKernel`.
- `ProbabilityTheory.variance_twoSampleDegenerateKernel_eq`, `ProbabilityTheory.integral_sq_twoSampleDegenerateKernel_eq`: exact Hoeffding ANOVA identity $\mathrm{Var}(h) = \mathrm{Var}(\varphi_1) + \mathrm{Var}(\varphi_2) + \mathrm{Var}(W)$.

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Serfling 1980](https://doi.org/10.1002/9780470316481), *Approximation Theorems of Mathematical Statistics*; [Koroljuk & Borovskich 1994](https://doi.org/10.1007/978-94-017-3515-5), *Theory of U-Statistics*; [Hoeffding 1948](https://doi.org/10.1214/aoms/1177730196), *A Class of Statistics with Asymptotically Normal Distribution*


### Two-Sample $U$-Statistics: $L^2$ Remainder and Cairoli Doob Maximal Inequality

`PaperLib.Statistics.Asymptotic.TwoSample.Cairoli` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/TwoSample/Cairoli.lean) · 6 public theorems · 1 definitions · 675 lines

Two-parameter martingale orthogonality, exact $O((m n)^{-1})$ $L^2$ remainder identities, and Cairoli's two-parameter Doob $L^2$ maximal inequality ($16 M N \int W^2$) for doubly centered kernels on independent i.i.d. sequences over arbitrary probability spaces, proved strictly under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.integral_sq_twoSampleDegenerateSum_infinitePi_eq`, `ProbabilityTheory.integral_sq_twoSampleDegenerateSum_eq`: exact $L^2$ orthogonality of rectangular sums $\sum_{i < a} \sum_{j < b} W(X_i, Y_j)$.
- `ProbabilityTheory.integral_sq_twoSampleUStatRemainder_eq`, `ProbabilityTheory.integral_sq_twoSampleUStatRemainder_le_of_abs_le`: exact fixed-sample $L^2$ remainder formula and $C^2 / (m n)$ bound.
- `ProbabilityTheory.integral_sq_sup_twoSampleDegenerateSum_infinitePi_le`, `ProbabilityTheory.integral_sq_sup_twoSampleDegenerateSum_le`: Cairoli's two-parameter Doob $L^2$ maximal inequality.

**Sources**: [Koroljuk & Borovskich 1994](https://doi.org/10.1007/978-94-017-3515-5), *Theory of U-Statistics*; [Serfling 1980](https://doi.org/10.1002/9780470316481), *Approximation Theorems of Mathematical Statistics*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Hoeffding 1948](https://doi.org/10.1214/aoms/1177730196), *A Class of Statistics with Asymptotically Normal Distribution*; [Cairoli 1970](https://doi.org/10.1007/bfb0059329), *Une inégalité pour martingales à indices multiples et ses applications*


### Hoeffding $U$-Statistic Hájek Projection and Asymptotic Normality

`PaperLib.Statistics.Asymptotic.UStatistic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/UStatistic.lean) · 39 public theorems · 6 definitions · 1,176 lines

Flags: 1 formalization caveat

First-order Hájek projection, exact $O(n^{-2})$ $L^2$-remainder bounds, and univariate and joint bivariate central limit theorems for Hoeffding's complete ordered $U$-statistics `ProbabilityTheory.orderedUStatistic` with symmetric $L^2$ kernels under $\mu^{\otimes n}$.

**Main declarations**

- `IsSymmetricKernel`, `uStatMean`, `uStatProj1`, `uStatHajekProj`: kernel symmetry, mean $\theta = \mathbb{E}[h]$, first-order projection $g_1$, and linear Hájek projection $\hat{U}_n$.
- `integral_uStatProj1`, `memLp_two_uStatProj1`, `variance_uStatProj1_le`, `variance_uStatHajekProj_pi`: centering, $L^2(\mu)$, variance contraction, projection variance.
- `covariance_comp_embedding_eq_zero_of_disjoint`, `covariance_comp_embedding_eq_of_card_inter_eq_one`, `abs_covariance_comp_embedding_le`: overlap-indexed pairwise kernel covariances.
- `covariance_orderedUStatistic_uStatHajekProj_pi`, `integral_sub_uStatHajekProj_sq_le`, `tendsto_integral_sqrt_mul_sub_uStatHajekProj_sq`, `tendsto_measureReal_abs_sqrt_mul_sub_uStatHajekProj_ge`: projection orthogonality, $O(n^{-2})$ $L^2$-remainder bound, and $L^2$/in-probability remainder convergence.
- `tendstoInDistribution_orderedUStatistic`, `uStatScoreCovMatrix`, `posSemidef_uStatScoreCovMatrix`, `tendstoInDistribution_orderedUStatistic_score_pair`: Hoeffding's univariate CLT and joint bivariate CLT with a centered linear score sum.
- `not_isSymmetricKernel_eval_zero_fin_two`, `exists_uStat_nondegenerate_witness`, `exists_uStat_degenerate_witness`: nontrivial degree-$2$ witnesses on $\mathbb{R}$.

**Sources**: [Serfling 1980](https://doi.org/10.1002/9780470316481), *Approximation Theorems of Mathematical Statistics*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Koroljuk & Borovskich 1994](https://doi.org/10.1007/978-94-017-3515-5), *Theory of U-Statistics*; Lee 1990, *U-Statistics: Theory and Practice*; [Hoeffding 1948](https://doi.org/10.1214/aoms/1177730196), *A Class of Statistics with Asymptotically Normal Distribution*


### McDiarmid Concentration and Asymptotic Stochastic Boundedness for Ordered $U$-Statistics

`PaperLib.Statistics.Asymptotic.UStatisticConcentration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/UStatisticConcentration.lean) · 36 public theorems · 2 definitions · 854 lines

This module establishes finite-sample bounded-differences concentration inequalities and filter-indexed stochastic boundedness (`ProbabilityTheory.IsBigOInProbabilityAt`, $O_{\mathbb{P}}$) for Hoeffding's complete ordered $U$-statistics `ProbabilityTheory.orderedUStatistic` under product probability measures $\mu^{\otimes \kappa}$.

**Main declarations**

- `ProbabilityTheory.card_embedding_mem_range_mul_card`: double-counting incidence identity $|\{e : \iota \hookrightarrow \kappa \mid j_0 \in \mathrm{range}(e)\}| \cdot |\kappa| = |\iota| \cdot |\iota \hookrightarrow \kappa|$.
- `ProbabilityTheory.abs_orderedUStatistic_sub_le_of_mem_Icc`, `ProbabilityTheory.abs_orderedUStatistic_update_sub_le_of_mem_Icc`: single-coordinate oscillation bound $|U_\iota(h; x) - U_\iota(h; x')| \le (b - a)|\iota| / |\kappa|$ for $[a, b]$-valued kernels.
- `ProbabilityTheory.measurable_orderedUStatistic`: measurability of `orderedUStatistic` for a measurable real-valued kernel.
- `ProbabilityTheory.hasSubgaussianMGF_orderedUStatistic_sub_integral_pi`: McDiarmid sub-Gaussian moment-generating-function bound for centered complete ordered $U$-statistics under $\mu^{\otimes \kappa}$.
- `ProbabilityTheory.measureReal_abs_orderedUStatistic_sub_integral_ge_le`, `ProbabilityTheory.measureReal_abs_orderedUStatistic_sub_integral_gt_le`, `ProbabilityTheory.measureReal_abs_orderedUStatistic_sub_integral_ge_le_unit`, `ProbabilityTheory.measureReal_abs_orderedUStatistic_sub_integral_gt_le_unit`, `ProbabilityTheory.measureReal_abs_orderedUStatistic_sub_integral_gt_quantile_le`: Hoeffding--Arcones--Giné two-sided exponential tail bounds and high-probability quantile inversion on $[a, b]$ and $[0, 1]$.
- `ProbabilityTheory.IsBigOInProbabilityAt`, `ProbabilityTheory.isBigOInProbabilityAt_def`, `ProbabilityTheory.isBigOInProbabilityAt_iff`, `ProbabilityTheory.isBigOInProbabilityAt_top_iff`, `ProbabilityTheory.IsBigOInProbability.isBigOInProbabilityAt`, `ProbabilityTheory.IsBigOInProbabilityAt.const_mul`, `ProbabilityTheory.IsBigOInProbabilityAt.add`, `ProbabilityTheory.IsBigOInProbabilityAt.sub`, `ProbabilityTheory.IsBigOInProbabilityAt.mul`, `ProbabilityTheory.IsBigOInProbabilityAt.mono`, `ProbabilityTheory.IsBigOInProbabilityAt.of_abs_le`, `ProbabilityTheory.isBigOInProbabilityAt_of_sqrt_log_tail`, `ProbabilityTheory.isBigOInProbabilityAt_sqrt_log_div_of_tail`, `ProbabilityTheory.isBigOInProbabilityAt_sqrt_log_mul_div_of_tail`, `ProbabilityTheory.isBigOInProbabilityAt_orderedUStatistic_inv_sqrt`, `ProbabilityTheory.isBigOInProbabilityAt_orderedUStatistic_sqrt_log_div`: filter-indexed stochastic boundedness $O_{\mathbb{P}}(r)$, algebraic calculus, and general $\sqrt{\log / b}$ tail-to-rate bridges.
- `ProbabilityTheory.abs_orderedUStatistic_unitProduct_sub_eq`, `ProbabilityTheory.abs_orderedUStatistic_unitProduct_sub_eq_fin_two_fin_three`, `ProbabilityTheory.unitProductKernel`, `ProbabilityTheory.integral_unitProductKernel_volume`, `ProbabilityTheory.measureReal_abs_orderedUStatistic_unitProductKernel_ge_le`, `ProbabilityTheory.isBigOInProbabilityAt_orderedUStatistic_unitProductKernel`, `ProbabilityTheory.not_isBigOInProbabilityAt_uncentered_unitProductKernel`: exact oscillation attainment and positive/negative concentration witnesses on `unitInterval` with Lebesgue measure.

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Serfling 1980](https://doi.org/10.1002/9780470316481), *Approximation Theorems of Mathematical Statistics*; Lee 1990, *U-Statistics: Theory and Practice*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Hoeffding 1963](https://doi.org/10.1080/01621459.1963.10500830), *Probability Inequalities for Sums of Bounded Random Variables*; [McDiarmid 1989](https://doi.org/10.1017/cbo9781107359949.008), *On the method of bounded differences*


### de la Peña's Convex Decoupling Inequality for $U$-Statistics

`PaperLib.Statistics.Asymptotic.UStatisticDecoupling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/UStatisticDecoupling.lean) · 22 public theorems · 11 definitions · 1,472 lines

Universal convex decoupling inequality for symmetric $L^1$ $U$-statistic kernels over product probability measures (de la Peña, *Ann. Probab.* 20 (1992), 1877–1892): for $0 \le k \le n$, any probability measure $\alpha$ on $S$, any symmetric measurable $\Phi \in L^1(\alpha^{\otimes k})$, and any $\Psi : \mathbb{R} \to \mathbb{R}$ convex and nondecreasing on $[0, \infty)$, the convex expectation of $\sum_{e : \mathrm{Fin}\,k \hookrightarrow \mathrm{Fin}\,n} \Phi(X \circ e)$ under $\alpha^{\otimes n}$ is bounded by that of $C_k \sum_e \Phi(r \mapsto X^r(e(r)))$ over $k$ independent sample copies, with explicit constant `ProbabilityTheory.deLaPenaConst`.

**Main declarations**

- `ProbabilityTheory.deLaPenaConst`, `ProbabilityTheory.uStatOffDiagSum`, `ProbabilityTheory.decoupledUStatOffDiagSum`: decoupling constant $C_k$ and off-diagonal sums.
- `ProbabilityTheory.lintegral_de_la_pena_decoupling`, `ProbabilityTheory.ereal_de_la_pena_decoupling`, `ProbabilityTheory.integral_de_la_pena_decoupling`: convex decoupling under standard Lean axioms.
- `ProbabilityTheory.lintegral_exp_uStat_le_decoupled`, `ProbabilityTheory.lintegral_exp_orderedUStatistic_le_decoupled`, `ProbabilityTheory.lintegral_de_la_pena_decoupling_of_iIndepFun`, `ProbabilityTheory.integral_de_la_pena_decoupling_of_iIndepFun`, `ProbabilityTheory.deLaPenaConst_three`, `ProbabilityTheory.exists_rademacher_decoupling_witness`: exponential and `iIndepFun` corollaries and concrete witnesses.

**Sources**: [de la Peña & Giné 1999](https://doi.org/10.1007/978-1-4612-0537-1), *Decoupling: From Dependence to Independence*; [Koroljuk & Borovskich 1994](https://doi.org/10.1007/978-94-017-3515-5), *Theory of U-Statistics*; [de la Peña 1992](https://doi.org/10.1214/aop/1176989533), *Decoupling and Khintchine's Inequalities for $U$-Statistics*; [de la Peña & Montgomery-Smith 1995](https://doi.org/10.1214/aop/1176988291), *Decoupling Inequalities for the Tail Probabilities of Multivariate $U$-Statistics*


### Decoupled Multi-Sample Laplace Inequality and $U$-Statistic Cumulant Bounds

`PaperLib.Statistics.Asymptotic.UStatisticLaplace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/UStatisticLaplace.lean) · 16 public theorems · 4 definitions · 1,293 lines

This module establishes the inductive multi-sample Hölder–Jensen Laplace inequality over row-product probability spaces and combines it with de la Peña's convex decoupling inequality to bound the scaled cumulant-generating function of an order-$k$ $U$-statistic in terms of a single-block exponential moment (Liu and Wu, *Stochastic Process. Appl.* 130 (2020), 633–651):

1. **General decoupled multi-sample exponential-moment and Laplace bounds**: for $1 \le k \le n$, independent coordinate rows $(X^r_i)_{0 \le r < k,\, 0 \le i < n}$ with marginals $\mu_{i, r}$, and measurable functions $\Phi_e : (\mathrm{Fin}\,k \to S) \to \mathbb{R}$ indexed by $e : \mathrm{Fin}\,k \hookrightarrow \mathrm{Fin}\,n$, the normalized exponential moment of $\sum_e \Phi_e(r \mapsto X^r_{e(r)})$ is bounded in both multiplicative $\mathbb{R}_{\ge 0\infty}$ and logarithmic $\mathrm{EReal}$ forms by products/sums of single-block exponential moments at scale $(n - k + 1)^{-1}$.
2. **$U$-statistic cumulant-generating function bounds**: for $2 \le k \le n$, any probability measure $\alpha$ on $S$, any measurable kernel $W \in L^1(\alpha^{\otimes k})$ (without assuming symmetry), and $\lambda > 0$, kernel symmetrization, de la Peña decoupling, the multi-sample Laplace inequality, and $L^p$ monotonicity yield $n^{-1} \log \int \exp(\lambda n U_n(W))\,\mathrm{d}\alpha^{\otimes n} \le k^{-1} \log \int \exp(k C_k \lambda |W|)\,\mathrm{d}\alpha^{\otimes k}$.
3. **Gaussian pair-kernel witness**: on $S = \mathbb{R}$ with $\alpha = \mathcal{N}(0, 1)$, $k = 2$, and unbounded kernel $W(y) = y_0 + y_1$, the scaled cumulant-generating function equals $2\lambda^2 > 0$ identically for all $n \ge 2$ while the upper bound is strictly finite.

**Main declarations**

- `ProbabilityTheory.lintegral_exp_decoupled_le_prod_rpow`, `ProbabilityTheory.lintegral_exp_decoupled_le_prod_marginal_rpow`, `ProbabilityTheory.ereal_log_lintegral_exp_decoupled_le_sum`, `ProbabilityTheory.ereal_log_lintegral_exp_decoupled_le_sum_marginal`, `ProbabilityTheory.lintegral_exp_decoupled_le_prod_rpow_of_iIndepFun`, `ProbabilityTheory.ereal_log_lintegral_exp_decoupled_le_sum_of_iIndepFun`: multi-sample decoupled exponential-moment and Laplace bounds.
- `ProbabilityTheory.lintegral_exp_abs_symmetrizeKernel_le`, `ProbabilityTheory.lintegral_exp_abs_orderedUStatistic_rpow_le`, `ProbabilityTheory.lintegral_exp_orderedUStatistic_rpow_le`, `ProbabilityTheory.ereal_inv_mul_log_lintegral_exp_abs_orderedUStatistic_le`, `ProbabilityTheory.ereal_inv_mul_log_lintegral_exp_orderedUStatistic_le`, `ProbabilityTheory.ereal_inv_mul_log_lintegral_exp_orderedUStatistic_le_of_iIndepFun`: desymmetrization and $U$-statistic cumulant-generating function bounds.
- `ProbabilityTheory.orderedUStatistic_finTwo_add`, `ProbabilityTheory.ereal_inv_mul_log_lintegral_exp_orderedUStatistic_finTwo_add_gaussianReal`, `ProbabilityTheory.ereal_inv_mul_log_lintegral_exp_finTwo_add_gaussianReal_lt_top`, `ProbabilityTheory.gaussian_pair_laplace_witness`: concrete Gaussian pair-kernel identities and finiteness witness.

**Sources**: [de la Peña & Giné 1999](https://doi.org/10.1007/978-1-4612-0537-1), *Decoupling: From Dependence to Independence*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Liu & Wu 2019](https://doi.org/10.1016/j.spa.2019.01.008), *Large deviations for empirical measures of mean-field Gibbs measures*; [de la Peña 1992](https://doi.org/10.1214/aop/1176989533), *Decoupling and Khintchine's Inequalities for $U$-Statistics*; [Hoeffding 1963](https://doi.org/10.1080/01621459.1963.10500830), *Probability Inequalities for Sums of Bounded Random Variables*


### Korolyuk–Borovskich Strong Law of Large Numbers for $U$-Statistics

`PaperLib.Statistics.Asymptotic.UStatisticLaw` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/UStatisticLaw.lean) · 22 public theorems · 3 definitions · 529 lines

This module establishes the almost-sure strong law of large numbers for Hoeffding's complete ordered $U$-statistics `ProbabilityTheory.orderedUStatistic` under sole first-moment integrability $L^1(\alpha^{\otimes k})$, following Hoeffding (1961) and Korolyuk and Borovskich (*Theory of $U$-Statistics*, Kluwer, 1994, Corollary 3.1.1):

1. **Kernel symmetrization**: `ProbabilityTheory.symmetrizeKernel` averages a real order-$k$ kernel $\Phi : (\mathrm{Fin}\,k \to S) \to \mathbb{R}$ over $\mathfrak{S}_k$, preserving measurability, product-measure integrability and expectation, and `orderedUStatistic` for every sample index type.
2. **Prefix-permutation reverse filtration**: `ProbabilityTheory.prefixPermSigma` forms the antitone family $(\mathcal{G}_n)_{n \in \mathbb{N}}$ of path-space sub-$\sigma$-algebras invariant under coordinate permutations of $\mathbb{N}$ fixing $\{n, n + 1, \dots\}$, whose infimum equals the exchangeable $\sigma$-algebra `TauCeti.Probability.exchangeableSigma`. For $k \le n$, `orderedUStatistic` on the first $n$ path coordinates equals the conditional expectation of the symmetrized kernel evaluation given $\mathcal{G}_n$ almost surely under $\alpha^{\otimes \mathbb{N}}$.
3. **Strong law of large numbers**: combining Lévy's downward reverse-martingale convergence theorem with the Hewitt–Savage zero-one law yields almost-sure convergence of `orderedUStatistic` to $\int \Phi\,\mathrm{d}\alpha^{\otimes k}$ both on canonical path space $\alpha^{\otimes \mathbb{N}}$ and for general i.i.d. sequences on probability spaces.
4. **Concrete witnesses**: non-degenerate Gaussian multiplicative pair-kernel convergence on $\mathbb{R}$ and finite-sample $n < k$ boundary separation.

**Main declarations**

- `ProbabilityTheory.symmetrizeKernel`, `ProbabilityTheory.symmetrizeKernel_def`, `ProbabilityTheory.symmetrizeKernel_apply`, `ProbabilityTheory.symmetrizeKernel_eq_self`, `ProbabilityTheory.isSymmetricKernel_symmetrizeKernel`, `ProbabilityTheory.measurable_symmetrizeKernel`, `ProbabilityTheory.integrable_symmetrizeKernel_pi`, `ProbabilityTheory.integral_symmetrizeKernel_pi`, `ProbabilityTheory.orderedUStatistic_symmetrizeKernel`: kernel symmetrization and invariance.
- `ProbabilityTheory.prefixPermSigma`, `ProbabilityTheory.prefixPermSigma_def`, `ProbabilityTheory.mem_prefixPermSigma_iff`, `ProbabilityTheory.prefixPermSigma_le`, `ProbabilityTheory.antitone_prefixPermSigma`, `ProbabilityTheory.iInf_prefixPermSigma_eq_exchangeableSigma`, `ProbabilityTheory.iInf_prefixPermSigma_le_exchangeableSigma`, `ProbabilityTheory.measurable_prefixPermSigma_orderedUStatistic`, `ProbabilityTheory.orderedUStatistic_ae_eq_condExp_prefixPermSigma`: reverse-martingale API.
- `ProbabilityTheory.ae_tendsto_orderedUStatistic_infinitePi`, `ProbabilityTheory.ae_tendsto_orderedUStatistic_of_iIndepFun`, `ProbabilityTheory.ae_tendsto_orderedUStatistic_of_identDistrib`: strong law of large numbers.
- `ProbabilityTheory.orderedUStatistic_fin_of_lt`, `ProbabilityTheory.ae_tendsto_orderedUStatistic_mul_gaussianReal`, `ProbabilityTheory.orderedUStatistic_lt_eq_zero_and_ae_tendsto_one`: concrete witnesses.

**Sources**: [Koroljuk & Borovskich 1994](https://doi.org/10.1007/978-94-017-3515-5), *Theory of U-Statistics*; [Serfling 1980](https://doi.org/10.1002/9780470316481), *Approximation Theorems of Mathematical Statistics*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Hoeffding 1961](https://openalex.org/W31494007), *The strong law of large numbers for u-statistics.*


### Empirical Increasing-Tuple $U$-Statistics, Sparse Variance, and Fourth Central Moments

`PaperLib.Statistics.Asymptotic.UStatisticMoment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/UStatisticMoment.lean) · 50 public theorems · 7 definitions · 984 lines

Flags: 1 formalization caveat

Finite-sample moment and concentration inequalities for empirical increasing-tuple $U$-statistics $U_{n, d}(h; x) = \binom{n}{d}^{-1} \sum_{e : \mathrm{Fin}\,d \hookrightarrow_o \mathrm{Fin}\,n} h(x \circ e)$: incidence counts on `Fin d ↪o Fin n`, equivalence with `orderedUStatistic` for symmetric kernels (`IsSymmetricKernel`), sparse graphical-model variance bounds over overlapping order embeddings, graph-theoretic four-tuple overlap counting yielding exact $O(n^{-2})$ fourth central moment bounds for all $1 \le d \le n$, Markov tail and maximal deviation union bounds across $p$ coordinates, and explicit Rademacher non-vacuity, tightness, and sharpness witnesses.

**Main declarations**

- Sec. 1 (`\label{def:empirical_u_stat}`): `card_orderEmbedding_fin`, `card_orderEmbedding_mem_range`, `empiricalUStat`, `empiricalUStat_eq_orderedUStatistic`, `measurable_empiricalUStat`, `memLp_empiricalUStat`, `integrable_empiricalUStat`, `integral_empiricalUStat_eq`.
- Sec. 2 (`\label{prop:sparse_order_emb_variance}`): `overlappingOrderEmbPairs`, `card_overlappingOrderEmbPairs_le_pow`, `variance_sum_orderEmbedding_le_mul_choose_sq`, `variance_sum_orderEmbedding_le_pow_mul`, `variance_sum_orderEmbedding_le_two_mul_pow_mul`, `variance_sum_orderEmbedding_le_of_indepFun`, `integral_sq_sum_orderEmbedding_le_pow_mul`, `variance_avg_orderEmbedding_le`, `variance_empiricalUStat_le`.
- Sec. 3 (`\label{lem:non_isolated_four_tuples_card}`): `HasNonIsolatedOverlap`, `nonIsolatedFourTuples`, `card_nonIsolatedFourTuples_le_nat`, `card_nonIsolatedFourTuples_le_real`, `card_nonIsolatedFourTuples_div_le`, `card_nonIsolatedFourTuples_div_le_seven`.
- Sec. 4 (`\label{thm:u_stat_fourth_moment_and_tail}`): `integral_pow_four_sum_orderEmbedding_le_card`, `integral_pow_four_avg_orderEmbedding_le`, `integral_prod_fin4_eq_zero_of_not_hasNonIsolatedOverlap`, `integral_sub_pow_four_le_sixteen_mul`, `integral_empiricalUStat_sub_pow_four_le`, `integral_empiricalUStat_sub_pow_four_le_seven`, `integral_empiricalUStat_sub_pow_four_le_of_uncentered`, `integral_empiricalUStat_sub_pow_four_pi_le`, `measureReal_abs_empiricalUStat_sub_ge_le`, `measureReal_abs_empiricalUStat_sub_ge_le_seven`, `measureReal_exists_abs_empiricalUStat_sub_ge_le`.
- Sec. 5 (`\label{prop:u_stat_fourth_moment_witnesses}`): `exists_empiricalUStat_fourth_moment_witness`, `exists_variance_sum_orderEmbedding_tight_witness`, `empiricalUStat_const_lt_witness`, `empiricalUStat_ne_orderedUStatistic_of_not_symmetric`.

**Sources**: [Serfling 1980](https://doi.org/10.1002/9780470316481), *Approximation Theorems of Mathematical Statistics*; [Koroljuk & Borovskich 1994](https://doi.org/10.1007/978-94-017-3515-5), *Theory of U-Statistics*; Lee 1990, *U-Statistics: Theory and Practice*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Hoeffding 1948](https://doi.org/10.1214/aoms/1177730196), *A Class of Statistics with Asymptotically Normal Distribution*


### Strong Law of Large Numbers and Finite-Prefix Perturbation for $U$-Statistics

`PaperLib.Statistics.Asymptotic.UStatisticSLLN` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/UStatisticSLLN.lean) · 6 public theorems · 0 definitions · 352 lines

This module extends `PaperLib.Statistics.Asymptotic.UStatisticMoment` with a deterministic finite-prefix perturbation inequality and Hoeffding's strong law of large numbers for the canonical empirical increasing-tuple $U$-statistic `ProbabilityTheory.empiricalUStat` (and its permutation-averaged counterpart `ProbabilityTheory.orderedUStatistic` for symmetric kernels), proved under standard Lean axioms.

**Main results**

- `PaperLib.ProbabilityTheory.abs_empiricalUStat_sub_le_of_tail`: deterministic finite-prefix perturbation bound showing that changing the first `N₀` coordinates of a sample of size `n` alters a bounded degree-`d` $U$-statistic by at most `2 * M * N₀ * d / n` plus the empirical $U$-statistic of a nonnegative tail error envelope.
- `PaperLib.ProbabilityTheory.measurePreserving_tuple_of_iid`: any injective `d`-tuple of indices from an i.i.d. sequence `X : ℕ → Ω → S` with marginal law `ν` induces a measure-preserving map into the product measure `Measure.pi (fun _ : Fin d ↦ ν)`.
- `PaperLib.ProbabilityTheory.measureReal_abs_empiricalUStat_sub_ge_le_of_iid`: explicit $O(n^{-2})$ fourth central moment Markov tail inequality for `empiricalUStat` along an infinite i.i.d. sequence.
- `PaperLib.ProbabilityTheory.tendsto_empiricalUStat_ae_of_memLp_four`, `PaperLib.ProbabilityTheory.tendsto_empiricalUStat_ae`, and `PaperLib.ProbabilityTheory.tendsto_orderedUStatistic_ae`: almost-sure convergence `empiricalUStat d h (fun i : Fin n ↦ X i ω) → ∫ y, h y ∂Measure.pi (fun _ ↦ ν)` as `n → ∞` under fourth-moment integrability (`MemLp h 4`) and under uniform boundedness (`|h| ≤ M`), proved via fourth-moment concentration and the first Borel–Cantelli lemma.

**Sources**: [Serfling 1980](https://doi.org/10.1002/9780470316481), *Approximation Theorems of Mathematical Statistics*; [Koroljuk & Borovskich 1994](https://doi.org/10.1007/978-94-017-3515-5), *Theory of U-Statistics*; Lee 1990, *U-Statistics: Theory and Practice*; [Hoeffding 1961](https://openalex.org/W31494007), *The strong law of large numbers for u-statistics.*


### Weak Law of Large Numbers for $U$-Statistics

`PaperLib.Statistics.Asymptotic.UStatisticWLLN` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/UStatisticWLLN.lean) · 6 public theorems · 1 definitions · 620 lines

This module establishes the weak law of large numbers (convergence in probability) for Hoeffding's empirical increasing-tuple $U$-statistic `ProbabilityTheory.empiricalUStat` and complete ordered $U$-statistic `ProbabilityTheory.orderedUStatistic` under the sharp first-moment integrability assumption $h \in L^1(\mu^{\otimes (r + 1)})$ (under standard Lean axioms).

**Main results**

- `ProbabilityTheory.tendsto_measureReal_abs_empiricalUStat_sub_ge`: convergence in probability of `empiricalUStat (r + 1) h` to `uStatMean μ h` under $\mu^{\otimes n}$ for any kernel $h \in L^1(\mu^{\otimes (r + 1)})$.
- `ProbabilityTheory.tendsto_measureReal_abs_orderedUStatistic_sub_ge`: convergence in probability of `orderedUStatistic h` to `uStatMean μ h` under $\mu^{\otimes n}$ for any symmetric kernel $h \in L^1(\mu^{\otimes (r + 1)})$.
- `ProbabilityTheory.tendstoInMeasure_empiricalUStat` and `ProbabilityTheory.tendstoInMeasure_orderedUStatistic`: `MeasureTheory.TendstoInMeasure` counterparts along an i.i.d. sequence $X : \mathbb{N} \to \Omega \to \alpha$ on a shared probability space $(\Omega, P)$.
- `ProbabilityTheory.exists_uStatWeakLaw_witness`: non-vacuity witness exhibiting a symmetric kernel on $\mathrm{Fin}\,2 \to \mathbb{R}$ under `unitUniformMeasure` belonging to $L^1 \setminus L^2$ (strictly beyond $L^2$ CLT and $L^4$ SLLN hypotheses) that satisfies the weak law with `uStatMean = 4`.
- `ProbabilityTheory.not_tendsto_measureReal_abs_orderedUStatistic_sub_ge_wrong_limit`: sharpness witness showing convergence in probability fails for any candidate limit other than `uStatMean μ h`.

**Sources**: [Serfling 1980](https://doi.org/10.1002/9780470316481), *Approximation Theorems of Mathematical Statistics*; [Koroljuk & Borovskich 1994](https://doi.org/10.1007/978-94-017-3515-5), *Theory of U-Statistics*; Lee 1990, *U-Statistics: Theory and Practice*; [Hoeffding 1961](https://openalex.org/W31494007), *The strong law of large numbers for u-statistics.*


### Uniform Strong Law of Large Numbers and Strong Consistency of $M$-Estimators

`PaperLib.Statistics.Asymptotic.UniformSLLN` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/UniformSLLN.lean) · 36 public theorems · 5 definitions · 822 lines

Flags: 2 formalization caveats

This module develops the almost-sure asymptotic consistency theory for $M$-estimators on compact pseudometric and metric parameter spaces:

1. Elementary Kullback–Leibler and logarithmic Lipschitz inequalities on $(0, \infty)$ and $[m, \infty)$.
2. Lipschitz criterion families, finite-sample criterion and envelope averages, and deterministic finite-net uniform convergence on compact subsets of pseudometric spaces.
3. Andrews's (1992) Theorem 3(b) almost-sure uniform strong law of large numbers (U-SLLN), together with its pairwise-independent identically-distributed specialization via Etemadi's strong law.
4. Regenerative ratio rescaling for cumulative criteria decomposed into completed cycles plus an asymptotically negligible partial-cycle remainder, in both deterministic and almost-sure forms.
5. Strong consistency of exact and $o(1)$-approximate $M$-estimators on compact metric parameter sets, bridging strict identifiability to `ProbabilityTheory.IsWellSeparatedMaximizer` from `PaperLib.Statistics.Asymptotic.MEstimator`.

**Main declarations**

- `Real.log_sub_div_le_log_sub_one`, `Real.log_sub_div_lt_log_sub_one`, `Real.log_sub_div_eq_log_sub_one_iff`, `Real.abs_log_sub_log_le_div`, `Real.abs_log_sub_log_le_abs_sub`: elementary Kullback–Leibler and logarithmic Lipschitz bounds.
- `ProbabilityTheory.IsLipschitzCriterionFamily`, `ProbabilityTheory.sampleAvgCriterion`, `ProbabilityTheory.sampleAvgEnvelope`, `ProbabilityTheory.isLipschitzCriterionFamily_sampleAvgCriterion`, `ProbabilityTheory.uniform_tendsto_of_lipschitz_of_dense_of_isCompact`, `ProbabilityTheory.uniform_tendsto_sampleAvgCriterion_of_isCompact`: Lipschitz criterion families and deterministic finite-net uniform convergence on compact sets.
- `ProbabilityTheory.ae_uniform_tendsto_sampleAvgCriterion`, `ProbabilityTheory.ae_uniform_tendsto_sampleAvgCriterion_of_iid`: Andrews's almost-sure U-SLLN and its pairwise-independent identically-distributed specialization.
- `ProbabilityTheory.tendsto_uniform_ratio_rescaling_with_remainder`, `ProbabilityTheory.tendsto_uniform_ratio_rescaling`, `ProbabilityTheory.ae_uniform_tendsto_ratio_rescaling_with_remainder`: regenerative ratio rescaling with partial-cycle remainder.
- `ProbabilityTheory.IsEmpiricalMaximizerOn`, `ProbabilityTheory.IsKLIdentifiableOn`, `ProbabilityTheory.isKLIdentifiableOn_const_mul_iff`, `ProbabilityTheory.isKLIdentifiableOn_add_const_iff`, `ProbabilityTheory.isWellSeparatedMaximizer_subtype_of_isKLIdentifiableOn`, `ProbabilityTheory.exists_gap_of_isKLIdentifiableOn`, `ProbabilityTheory.tendsto_of_uniform_tendsto_of_approx_maximizer`, `ProbabilityTheory.tendsto_of_uniform_tendsto_of_isEmpiricalMaximizerOn`, `ProbabilityTheory.ae_tendsto_of_ae_uniform_tendsto_of_approx_maximizer`, `ProbabilityTheory.ae_tendsto_of_ae_uniform_tendsto_of_isEmpiricalMaximizerOn`: strong consistency of exact and approximate $M$-estimators.
- `ProbabilityTheory.exists_isLipschitzCriterionFamily_witnesses`, `ProbabilityTheory.exists_isEmpiricalMaximizerOn_and_isKLIdentifiableOn_witnesses`, `ProbabilityTheory.exists_mEstimator_strong_consistency_witness`: `[Nontrivial]` separation and active strong-consistency witnesses.

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Newey & McFadden 1994](https://doi.org/10.1016/s1573-4412(05)80005-4), *Chapter 36 Large sample estimation and hypothesis testing*; [Andrews 1992](https://doi.org/10.1017/s0266466600012780), *Generic Uniform Convergence*; [Etemadi 1981](https://doi.org/10.1007/bf01013465), *An elementary proof of the strong law of large numbers*; [Jennrich 1969](https://doi.org/10.1214/aoms/1177697731), *Asymptotic Properties of Non-Linear Least Squares Estimators*


### Uniform Stochastic Order, Weak Convergence, Equicontinuity, and Integrability

`PaperLib.Statistics.Asymptotic.UniformStochasticOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/UniformStochasticOrder.lean) · 47 public theorems · 6 definitions · 1,356 lines

This module develops uniform-in-model asymptotic probability and statistics over an arbitrary index set `ι` of sample-size-dependent measures `μ : ι → (n : ℕ) → Measure (Ω n)` on measurable spaces `Ω n`. This unified setup covers both a fixed sample space indexed by a family of distributions and triangular arrays or product sample spaces varying with the sample size `n`.

**Main definitions**

- `ProbabilityTheory.TendstoUniformlyInProb`: uniform convergence in probability of sequences `X n` and `Y n` over all models `i : ι`.
- `ProbabilityTheory.IsUniformLittleOp` and `ProbabilityTheory.IsUniformBigOp`: uniform stochastic order relations $o_{\mathcal{P}}(a_n)$ and $O_{\mathcal{P}}(a_n)$ on real seminormed spaces.
- `ProbabilityTheory.TendstoUniformlyInDist`: uniform weak convergence in distribution along arbitrary parameter sequences `seq : ℕ → ι`.
- `ProbabilityTheory.IsUniformlyAsympEquicontinuous`: uniform asymptotic stochastic equicontinuity of stochastic processes indexed by a pseudometric space `T`.
- `ProbabilityTheory.IsUniformlyIntegrable`: uniform integrability across both the sample size `n` and the model index `i : ι`.

**Main results**

- `ProbabilityTheory.tendstoUniformlyInProb_iff_forall_seq` and `ProbabilityTheory.tendstoUniformlyInProb_iff_sSup`: sequential and supremum characterizations of uniform convergence in probability.
- `ProbabilityTheory.tendstoUniformlyInProb_of_tendsto_integral_norm` and `ProbabilityTheory.tendstoUniformlyInProb_of_tendsto_integral_sq`: uniform Markov and $L^2$ criteria, together with the singleton bridge to `MeasureTheory.TendstoInMeasure`.
- Uniform stochastic order algebra (`IsUniformLittleOp.isUniformBigOp`, `IsUniformLittleOp.smul_isUniformBigOp`, `IsUniformBigOp.smul_isUniformLittleOp`, `IsUniformBigOp.smul_isUniformBigOp`, and `isUniformBigOp_of_bdd_integral_norm`).
- Uniform continuous mapping (`TendstoUniformlyInDist.continuous_comp`) and uniform Slutsky perturbation (`TendstoUniformlyInDist.add_isUniformLittleOp`).
- Davidson's uniform convergence theorem (`tendstoUniformlyInProb_sup_of_asympEquicontinuous` and `tendstoUniformlyInProb_sSup_of_asympEquicontinuous`): uniform stochastic equicontinuity and pointwise uniform convergence in probability on a totally bounded pseudometric space imply uniform convergence in probability of the supremum.
- Uniform Vitali convergence (`tendsto_integral_abs_zero_of_isUniformlyIntegrable`) and the uniform $L^{1+\delta}$ sufficiency criterion (`isUniformlyIntegrable_of_uniform_Lp_bound`).
- Concrete examples illustrating the main notions and a spike counterexample showing that convergence in probability without uniform integrability need not yield $L^1$ convergence.

**Sources**: [Davidson 1994](https://doi.org/10.1093/0198774036.001.0001), *Stochastic Limit Theory*; [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


