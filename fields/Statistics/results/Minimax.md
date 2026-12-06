# Minimax

Area `PaperLib.Statistics.Minimax` of DeepMind's PaperLib: 9 modules, 225 public theorems, 48 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AssouadL2` | 10 | Hellinger Tensorization and $L^2$ Assouad Hypercube Minimax Lower Bounds |
| `BoundedNoiseHellinger` | 25 | Smooth Compactly Supported Noise Translation and Joint-Law Hellinger Bounds |
| `LowerBounds/AssouadHypercube` | 22 | Assouad's Hypercube Lemma for Minimax Lower Bounds |
| `LowerBounds/FanoYangBarron` | 36 | Generalized Fano and Yang–Barron Minimax Lower Bounds |
| `LowerBounds/LeCamMixture` | 41 | Minimax Risk, Reduction to Testing, and Le Cam Two-Point and Convex-Hull Bounds |
| `Spectral/LinearEstimation` | 24 | Linear Spectral Estimation and Variational Wiener Optimality |
| `Spectral/MinimaxSaddlePoint` | 14 | Saddle-Point Minimax Theory and Unconstrained Indicator Optimization |
| `Spectral/SpectralDensity` | 26 | Multivariate Spectral Density Matrices and Hermitian Quadratic-Trace Duality |
| `Spectral/SpectralUncertainty` | 27 | Spectral Uncertainty Classes and Variational Optimality Theorems |

### Hellinger Tensorization and $L^2$ Assouad Hypercube Minimax Lower Bounds

`PaperLib.Statistics.Minimax.AssouadL2` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Minimax/AssouadL2.lean) · 10 public theorems · 1 definitions · 818 lines

This module provides non-asymptotic tools for minimax lower bounds under $L^2(\nu)$ loss:

1. **Hellinger tensorization and total-variation comparison** (`namespace InformationTheory`):
- `InformationTheory.hellingerAffinity_prod`: multiplicativity of Hellinger affinity under binary product measures on general measurable spaces;
- `InformationTheory.hellingerAffinity_pi_const`: $n$-fold i.i.d. tensorization $\rho(P^{\otimes n}, Q^{\otimes n}) = \rho(P, Q)^n$;
- `InformationTheory.hellingerSq_pi_const_le`: subadditivity $H^2(P^{\otimes n}, Q^{\otimes n}) \le n\, H^2(P, Q)$;
- `InformationTheory.tvDist_le_two_sqrt_hellingerSq`: total-variation bound $\mathrm{TV}(P, Q) \le 2 \sqrt{H^2(P, Q)}$.
2. **$L^2(\nu)$ Assouad hypercube minimax lower bounds** (`namespace ProbabilityTheory`):
- `ProbabilityTheory.l2SqDist`, `ProbabilityTheory.l2SqDist_def`, `ProbabilityTheory.l2SqDist_apply`, `ProbabilityTheory.l2SqDist_eq_ofReal_integral`: extended-nonnegative squared $L^2(\nu)$ discrepancy;
- `ProbabilityTheory.assouad_l2_minimax_ennreal`, `ProbabilityTheory.assouad_l2_minimax`, `ProbabilityTheory.assouad_l2_minimax_randomized_ennreal`, and `ProbabilityTheory.assouad_l2_minimax_randomized`: deterministic and randomized hypercube minimax lower bounds under $L^2(\nu)$ separation.

**Public declarations** (extracted from source; the module docstring lists none)

`hellingerAffinity_pi_const`, `hellingerSq_pi_const_le`, `tvDist_le_two_sqrt_hellingerSq`, `l2SqDist`, `l2SqDist_def`, `l2SqDist_apply`, `l2SqDist_eq_ofReal_integral`, `assouad_l2_minimax_ennreal`, `assouad_l2_minimax`, `assouad_l2_minimax_randomized_ennreal`, `assouad_l2_minimax_randomized`

**Literature-linked results**

- *theorem, exact match* — Product-measure tensorization of Hellinger affinity, subadditivity of squared Hellinger distance, and Le Cam's TV–Hellinger upper bound. (3 declarations; Tsybakov 2008; Le Cam 1986)
- *theorem, exact match* — Deterministic and randomized Assouad hypercube minimax lower bounds for squared L^2 loss. (4 declarations; Assouad 1983; Yu 1997; Tsybakov 2008)

**Sources**: [Tsybakov 2008](https://doi.org/10.1007/b13794), *Introduction to Nonparametric Estimation*; [Wainwright 2019](https://doi.org/10.1017/9781108627771), *High-Dimensional Statistics*; [Le Cam 1986](https://doi.org/10.1007/978-1-4612-4946-7), *Asymptotic Methods in Statistical Decision Theory*; [Assouad 1983](https://doi.org/10.5802/aif.938), *Densité et dimension*; [Yu 1997](https://doi.org/10.1007/978-1-4612-1880-7_29), *Assouad, Fano, and Le Cam*


### Smooth Compactly Supported Noise Translation and Joint-Law Hellinger Bounds

`PaperLib.Statistics.Minimax.BoundedNoiseHellinger` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Minimax/BoundedNoiseHellinger.lean) · 25 public theorems · 3 definitions · 826 lines

This module constructs an explicit symmetric $C^\infty$ compactly supported square-root density, defines scaled-translated additive noise measures and joint regression design-noise laws, and proves non-asymptotic quadratic Hellinger upper bounds in terms of $L^2(\nu)$ regression distance (all proved under standard Lean axioms).

**Main declarations**

- `ProbabilityTheory.compactSmoothUnitSqrtDensity`, `ProbabilityTheory.compactSmoothUnitSqrtDensity_def`, `ProbabilityTheory.compactSmoothUnitSqrtDensity_apply`, `ProbabilityTheory.compactSmoothUnitSqrtDensity_nonneg`, `ProbabilityTheory.compactSmoothUnitSqrtDensity_neg`, `ProbabilityTheory.compactSmoothUnitSqrtDensity_eq_zero_of_abs_ge`, `ProbabilityTheory.contDiff_compactSmoothUnitSqrtDensity`, `ProbabilityTheory.hasCompactSupport_compactSmoothUnitSqrtDensity`, `ProbabilityTheory.integral_sq_compactSmoothUnitSqrtDensity`, `ProbabilityTheory.integral_mul_sq_compactSmoothUnitSqrtDensity_eq_zero`, `ProbabilityTheory.integrable_deriv_sq_compactSmoothUnitSqrtDensity`: explicit symmetric $C^\infty$ square-root density supported in $[-1/2, 1/2]$ with unit $L^2$ norm.
- `ProbabilityTheory.scaledTranslateNoiseMeasure`, `ProbabilityTheory.scaledTranslateNoiseMeasure_def`, `ProbabilityTheory.scaledTranslateNoiseMeasure_apply`, `ProbabilityTheory.isFiniteMeasure_scaledTranslateNoiseMeasure`, `ProbabilityTheory.isProbabilityMeasure_scaledTranslateNoiseMeasure`, `ProbabilityTheory.ae_abs_sub_le_of_scaledTranslateNoiseMeasure`, `ProbabilityTheory.integral_sub_eq_zero_of_scaledTranslateNoiseMeasure`, `ProbabilityTheory.integral_sub_sq_le_of_scaledTranslateNoiseMeasure`, `ProbabilityTheory.hellingerSq_scaledTranslateNoiseMeasure_le`: scaled and translated noise law and quadratic Hellinger bound under location shifts.
- `ProbabilityTheory.jointDesignNoiseMeasure`, `ProbabilityTheory.jointDesignNoiseMeasure_def`, `ProbabilityTheory.jointDesignNoiseMeasure_apply`, `ProbabilityTheory.isProbabilityMeasure_jointDesignNoiseMeasure`, `ProbabilityTheory.hellingerSq_jointDesignNoiseMeasure_le`, `ProbabilityTheory.hellingerSq_pi_jointDesignNoiseMeasure_le`: single-observation and $n$-sample i.i.d. Hellinger bounds for nonparametric regression models $Y = f(X) + \varepsilon$.
- `ProbabilityTheory.hellingerSq_scaledTranslateNoiseMeasure_self_eq_zero`, `ProbabilityTheory.hellingerSq_scaledTranslateNoiseMeasure_eq_two_of_le_abs`: exact zero-shift tightness and disjoint-support saturation for `scaledTranslateNoiseMeasure`.

**Literature-linked results**

- *theorem, exact match* — Quadratic Fisher-information-type upper bounds on squared Hellinger distance for smooth location-shifted bounded noise and i.i.d. regression samples. (3 declarations; Tsybakov 2008; Le Cam 1986)

**Sources**: [Tsybakov 2008](https://doi.org/10.1007/b13794), *Introduction to Nonparametric Estimation*; [Le Cam 1986](https://doi.org/10.1007/978-1-4612-4946-7), *Asymptotic Methods in Statistical Decision Theory*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*


### Assouad's Hypercube Lemma for Minimax Lower Bounds

`PaperLib.Statistics.Minimax.LowerBounds.AssouadHypercube` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Minimax/LowerBounds/AssouadHypercube.lean) · 22 public theorems · 3 definitions · 962 lines

This module formalizes Assouad's hypercube method for minimax risk lower bounds on the Boolean hypercube $\{0, 1\}^d$:

- Boolean hypercube coordinate flips (`PaperLib.Statistics.MinimaxBounds.flipCoord`), coordinate slices (`PaperLib.Statistics.MinimaxBounds.hypercubeSlice`), and uniform slice mixtures (`PaperLib.Statistics.MinimaxBounds.hypercubeSliceMixture`);
- Assouad's master mixture total-variation lower bound (`PaperLib.Statistics.MinimaxBounds.assouad_hypercube_sliceMixture_tv`) and adjacent-edge total-variation bounds (`PaperLib.Statistics.MinimaxBounds.assouad_hypercube_tv_sum`, `PaperLib.Statistics.MinimaxBounds.assouad_hypercube_tv`);
- KL-divergence, Bretagnolle–Huber, and Hellinger-affinity corollaries (`PaperLib.Statistics.MinimaxBounds.assouad_hypercube_kl`, `PaperLib.Statistics.MinimaxBounds.assouad_hypercube_bretagnolleHuber`, `PaperLib.Statistics.MinimaxBounds.assouad_hypercube_hellinger`, `PaperLib.Statistics.MinimaxBounds.assouad_hypercube_hellinger_product`);
- Quadratic upper bound on binary Kullback–Leibler divergence (`PaperLib.Statistics.MinimaxBounds.toReal_binaryKL_le_sq_div`) and canonical minimax lower bounds for Gaussian location models (`PaperLib.Statistics.MinimaxBounds.gaussianLocation_minimax_lower`) and Bernoulli product models (`PaperLib.Statistics.MinimaxBounds.bernoulliProduct_minimax_lower`).

**Main definitions**

- `PaperLib.Statistics.MinimaxBounds.flipCoord`: coordinate flip involution on `Fin d → Bool`.
- `PaperLib.Statistics.MinimaxBounds.hypercubeSlice`: codimension-one slice `{v : Fin d → Bool | v i = b}`.
- `PaperLib.Statistics.MinimaxBounds.hypercubeSliceMixture`: uniform mixture of measures indexed by a codimension-one slice `hypercubeSlice i b`.

**Main results**

- `PaperLib.Statistics.MinimaxBounds.assouad_hypercube_sliceMixture_tv`, `PaperLib.Statistics.MinimaxBounds.assouad_hypercube_tv_sum`, `PaperLib.Statistics.MinimaxBounds.assouad_hypercube_tv`: slice-mixture, edge-sum, and uniform total-variation forms of Assouad's hypercube lemma.
- `PaperLib.Statistics.MinimaxBounds.assouad_hypercube_kl`, `PaperLib.Statistics.MinimaxBounds.assouad_hypercube_bretagnolleHuber`, `PaperLib.Statistics.MinimaxBounds.assouad_hypercube_hellinger`, `PaperLib.Statistics.MinimaxBounds.assouad_hypercube_hellinger_product`: Pinsker KL, Bretagnolle–Huber, Hellinger affinity, and `n`-fold i.i.d. product forms of Assouad's lemma.
- `PaperLib.Statistics.MinimaxBounds.toReal_binaryKL_le_sq_div`, `PaperLib.Statistics.MinimaxBounds.gaussianLocation_minimax_lower`, `PaperLib.Statistics.MinimaxBounds.bernoulliProduct_minimax_lower`: binary KL quadratic bound and minimax lower bounds for Gaussian location and Bernoulli product models.

**Sources**: [Assouad 1983](https://doi.org/10.5802/aif.938), *Densité et dimension*


### Generalized Fano and Yang–Barron Minimax Lower Bounds

`PaperLib.Statistics.Minimax.LowerBounds.FanoYangBarron` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Minimax/LowerBounds/FanoYangBarron.lean) · 36 public theorems · 4 definitions · 1,287 lines

This module establishes the multi-hypothesis Fano testing inequality, generalized Fano minimax lower bounds (in mutual-information, reference-KL, average pairwise-KL, and i.i.d. product-sample forms), and the Yang–Barron global metric-entropy minimax lower bound on canonical measure-theoretic carriers.

**Public declarations** (extracted from source; the module docstring lists none)

`uniformFinMeasure`, `uniformFinMeasure_def`, `uniformFinMeasure_apply`, `uniformFinMeasure_singleton`, `isProbabilityMeasure_uniformFinMeasure`, `uniformFinMeasure_real_singleton`, `uniformMixture`, `uniformMixture_def`, `uniformMixture_apply`, `isProbabilityMeasure_uniformMixture`, `uniformHypothesisJoint`, `uniformHypothesisJoint_def`, `isProbabilityMeasure_uniformHypothesisJoint`, `fst_uniformHypothesisJoint`, `snd_uniformHypothesisJoint`, `klDiv_uniformHypothesisJoint_prod`, `mutualInfo_uniformHypothesisJoint_eq`, `mutualInfo_uniformHypothesisJoint_le_klDiv`, `mutualInfo_uniformHypothesisJoint_eq_iInf_klDiv`, `mutualInfo_uniformHypothesisJoint_le_pairwise_klDiv`, `binaryKL_le_of_log_two`, `avg_error_prob_mem_unitInterval`, `one_sub_inv_mem_unitInterval`, `fano_testing_binaryKL`, `fano_testing_log_pred`, `fano_testing_mutualInfo`, `fano_minimax_mutualInfo`, `fano_minimax_kl_reference`, `fano_minimax_kl_pairwise`, `fano_minimax_kl_pairwise_of_le`, `fano_minimax_iid_sample`, `fano_minimax_iid_sample_of_le`, `IsKLCover`, `isKLCover_def`, `isKLCover_iff`, `klDiv_le_uniformMixture_add_log`, `yangBarron_packing_covering_lower`, `yangBarron_half_lower_of_entropy_balance`, `exists_fano_gaussian_witness`, `exists_yangBarron_cover_witness` …

**Literature-linked results**

- *theorem, exact match* — Generalized Fano testing inequalities and minimax lower bounds in mutual-information, reference-KL, pairwise-KL, and i.i.d. product forms. (7 declarations; Yu 1997; Tsybakov 2008; Wainwright 2019)
- *theorem, exact match* — Yang–Barron global metric-entropy minimax lower bound combining packing separation with KL covering numbers. (3 declarations; Yang & Barron 1999; Wainwright 2019)

**Sources**: [Tsybakov 2008](https://doi.org/10.1007/b13794), *Introduction to Nonparametric Estimation*; [Wainwright 2019](https://doi.org/10.1017/9781108627771), *High-Dimensional Statistics*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Yang & Barron 1999](https://doi.org/10.1214/aos/1017939142), *Information-theoretic determination of minimax rates of convergence*; [Yu 1997](https://doi.org/10.1007/978-1-4612-1880-7_29), *Assouad, Fano, and Le Cam*


### Minimax Risk, Reduction to Testing, and Le Cam Two-Point and Convex-Hull Bounds

`PaperLib.Statistics.Minimax.LowerBounds.LeCamMixture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Minimax/LowerBounds/LeCamMixture.lean) · 41 public theorems · 8 definitions · 884 lines

This module develops the foundational decision-theoretic framework for minimax estimation lower bounds over arbitrary parameter spaces `Θ` and families of probability measures `P : Θ → Measure X`, together with the general reduction from estimation to multi-way hypothesis testing and Le Cam's two-point and convex-hull mixture lower bounds.

**Main declarations**

- `Statistics.MinimaxBounds.metricLoss`, `Statistics.MinimaxBounds.estimatorRisk`, `Statistics.MinimaxBounds.maxRisk`, `Statistics.MinimaxBounds.minimaxRisk`: decision-theoretic minimax risk for measurable deterministic estimators over arbitrary indexed families of probability measures and losses `L : Θ → A → ℝ≥0∞` (including monotone pseudo-metric losses `Φ ∘ dist`).
- `Statistics.MinimaxBounds.randomizedRisk`, `Statistics.MinimaxBounds.randomizedMinimaxRisk`, `Statistics.MinimaxBounds.randomizedMinimaxRisk_le_minimaxRisk`, `Statistics.MinimaxBounds.randomizedMinimaxRisk_eq_probabilityTheory_minimaxRisk`: randomized Markov-kernel minimax risk and exact bridge to `ProbabilityTheory.minimaxRisk`.
- `Statistics.MinimaxBounds.minDistDecoder`, `Statistics.MinimaxBounds.measurable_minDistDecoder`, `Statistics.MinimaxBounds.reduction_to_testing`, `Statistics.MinimaxBounds.minimaxRisk_ge_of_testing_lower`: measurable minimum-distance decoder and general reduction from estimation under a $2\delta$-packing to $M$-way testing.
- `Statistics.MinimaxBounds.one_sub_half_tvDist_le_measureReal_compl_add`, `Statistics.MinimaxBounds.hellingerAffinity_pi`, `Statistics.MinimaxBounds.klDiv_pi`: sharp two-point testing inequality and finite-product tensorization for Hellinger affinity and KL divergence.
- `Statistics.MinimaxBounds.leCam_twoPoint_tv`, `Statistics.MinimaxBounds.leCam_twoPoint_kl`, `Statistics.MinimaxBounds.leCam_twoPoint_bretagnolleHuber`, `Statistics.MinimaxBounds.leCam_twoPoint_hellinger_product`, `Statistics.MinimaxBounds.leCam_twoPoint_chiSq_product`: Le Cam's two-point minimax lower bounds in total variation, KL-Pinsker, Bretagnolle–Huber, $n$-sample Hellinger product, and $n$-sample $\chi^2$ product forms.
- `Statistics.MinimaxBounds.finsetMixture`, `Statistics.MinimaxBounds.leCam_convexHull_mixture_tv`, `Statistics.MinimaxBounds.leCam_convexHull_mixture_chiSq`: Le Cam's two-mixture convex-hull minimax lower bounds for composite hypotheses in total variation and $\chi^2$-divergence forms.
- `Statistics.MinimaxBounds.exists_leCam_gaussian_witness`, `Statistics.MinimaxBounds.exists_leCam_mixture_bernoulli_witness`: concrete non-vacuity witnesses for Gaussian location estimation and two-mixture Bernoulli testing.

**Literature-linked results**

- *theorem, exact match* — General reduction of minimax estimation risk to multi-way hypothesis testing, Pinsker inequality, and TV–Hellinger comparison. (4 declarations; Tsybakov 2008; Wainwright 2019)
- *theorem, exact match* — Le Cam's convex-hull mixture and two-point minimax lower bounds under total variation, KL, Bretagnolle–Huber, Hellinger, and chi-squared divergences. (7 declarations; Le Cam 1973; Yu 1997; Tsybakov 2008; Bretagnolle & Huber 1979)

**Sources**: [Tsybakov 2008](https://doi.org/10.1007/b13794), *Introduction to Nonparametric Estimation*; [Wainwright 2019](https://doi.org/10.1017/9781108627771), *High-Dimensional Statistics*; [Le Cam 1986](https://doi.org/10.1007/978-1-4612-4946-7), *Asymptotic Methods in Statistical Decision Theory*; [Le Cam 1973](https://doi.org/10.1214/aos/1193342380), *Convergence of Estimates Under Dimensionality Restrictions*; [Yu 1997](https://doi.org/10.1007/978-1-4612-1880-7_29), *Assouad, Fano, and Le Cam*; [Bretagnolle & Huber 1979](https://doi.org/10.1007/bf00535278), *Estimation des densités: risque minimax*


### Linear Spectral Estimation and Variational Wiener Optimality

`PaperLib.Statistics.Minimax.Spectral.LinearEstimation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Minimax/Spectral/LinearEstimation.lean) · 24 public theorems · 13 definitions · 1,295 lines

General $L^2$-spectral theory for mean-square optimal linear estimation of integral functionals $A_K \vec{\xi} = \iint_K \vec{a}(s, t)^\top \vec{\xi}(s, t)\,ds\,dt$ of multidimensional homogeneous random fields on $\mathbb{R}^2$ from noisy observations on $\mathbb{R}^2 \setminus K$:

1. **2D spatial Fourier transform and inversion orthogonality**: `ProbabilityTheory.spatialFourierTransform2D` and Fourier-inversion annihilation on functions supported outside a closed target region $K$.
2. **Mean-square error functional and optimal Wiener spectral characteristic**: `ProbabilityTheory.spectralEstimationMSE`, `ProbabilityTheory.wienerSpectralCharacteristic`, exact dual quadratic-form MSE representation (for arbitrary $(F, G)$ given $(F^0, G^0)$), and variational optimality on the admissible subspace `ProbabilityTheory.admissibleSpectralSubspace` ($L_2^{K-}(F^0 + G^0)$) under the minimality condition.

**Main declarations**

- `ProbabilityTheory.spatialFourierTransform2D`, `ProbabilityTheory.norm_spatialFourierTransform2D_le`, `ProbabilityTheory.integral_cexp_neg_smul_spatialFourierTransform2D_eq_zero`.
- `ProbabilityTheory.spectralEstimationMSE`, `ProbabilityTheory.HasFiniteSpectralMSE`, `ProbabilityTheory.wienerSpectralCharacteristic`, `ProbabilityTheory.wienerSignalDual`, `ProbabilityTheory.wienerNoiseDual`, `ProbabilityTheory.spectralEstimationMSE_wiener_eq`.
- `ProbabilityTheory.weightedSpectralNormSq`, `ProbabilityTheory.MemWeightedSpectralL2`, `ProbabilityTheory.outsideDomainHarmonicSpan`, `ProbabilityTheory.admissibleSpectralSubspace`, `ProbabilityTheory.commonAdmissibleSubspace`, `ProbabilityTheory.integrable_inv_quadForm_of_integrable_inv_trace`, `ProbabilityTheory.integral_dotProduct_star_eq_zero_of_mem_admissible`, `ProbabilityTheory.IsOptimalSpectralCharacteristic`, `ProbabilityTheory.isOptimalSpectralCharacteristic_wiener`.

**Literature-linked results**

- *theorem, exact match* — Exact MSE formula and variational optimality of the multivariate Wiener–Kolmogorov spectral characteristic. (2 declarations; Yaglom 1987; Kassam & Poor 1985)

**Sources**: [Yaglom 1987](https://doi.org/10.1007/978-1-4612-4628-2), *Correlation Theory of Stationary and Related Random Functions*; [Brillinger 2001](https://doi.org/10.1137/1.9780898719246), *Time Series: Data Analysis and Theory*; [Brockwell & Davis 1991](https://doi.org/10.1007/978-1-4419-0320-4), *Time Series: Theory and Methods*; [Kassam & Poor 1985](https://doi.org/10.1109/proc.1985.13167), *Robust techniques for signal processing: A survey*


### Saddle-Point Minimax Theory and Unconstrained Indicator Optimization

`PaperLib.Statistics.Minimax.Spectral.MinimaxSaddlePoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Minimax/Spectral/MinimaxSaddlePoint.lean) · 14 public theorems · 4 definitions · 447 lines

Flags: 1 formalization caveat

This module develops general minimax theory for linear spectral estimation over uncertainty sets `D ⊆ (ℝ × ℝ → Matrix (Fin N) (Fin N) ℂ) × (ℝ × ℝ → Matrix (Fin N) (Fin N) ℂ)`, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Least favorable spectral densities and minimax-robust characteristics**: `ProbabilityTheory.IsLeastFavorableSpectralPair` and `ProbabilityTheory.IsMinimaxRobustCharacteristic`.
2. **Saddle-point equivalence and constrained maximization**: `ProbabilityTheory.IsSaddlePointSpectral`, `PaperLib.ProbabilityTheory.isSaddlePointSpectral_iff_constrainedMax`, `ProbabilityTheory.isLeastFavorable_and_isMinimaxRobust_of_saddlePoint`, `ProbabilityTheory.isLeastFavorable_and_isMinimaxRobust_of_constrainedMax`, and `ProbabilityTheory.isLeastFavorable_and_isMinimaxRobust_of_wiener_constrainedMax`.
3. **Unconstrained indicator-penalized optimization equivalence**: `ProbabilityTheory.unconstrainedSpectralObjective` (`Δ_D(F, G) = -Δ(h⁰; F, G) + δ((F, G) | D)`), `ProbabilityTheory.isMin_unconstrainedSpectralObjective_iff`, `ProbabilityTheory.isMin_unconstrainedSpectralObjective_iff_of_nonempty`, `PaperLib.ProbabilityTheory.isSaddlePointSpectral_iff_isMin_unconstrainedSpectralObjective`, and `ProbabilityTheory.isLeastFavorable_and_isMinimaxRobust_of_isMin_unconstrainedSpectralObjective`.

**Main definitions**

- `ProbabilityTheory.IsLeastFavorableSpectralPair`: least favorable spectral density pair `(F₀, G₀) ∈ D` maximizing the optimal spectral MSE over `D`.
- `ProbabilityTheory.IsMinimaxRobustCharacteristic`: minimax-robust admissible spectral characteristic `h₀ ∈ H_D` minimizing the worst-case MSE `sSup` over `D`.
- `ProbabilityTheory.IsSaddlePointSpectral`: saddle point `(h₀, (F₀, G₀))` of `spectralEstimationMSE A` on `H_D × D`.
- `ProbabilityTheory.unconstrainedSpectralObjective`: extended-real indicator-penalized objective `-Δ(A; h₀; F, G) + δ((F, G) | D)`.

**Main results**

- `PaperLib.ProbabilityTheory.isSaddlePointSpectral_iff_constrainedMax`: equivalence between saddle points on `H_D × D` and constrained maximization over `D` for optimal `h⁰ ∈ H_D`.
- `ProbabilityTheory.isLeastFavorable_and_isMinimaxRobust_of_saddlePoint`: saddle-point sufficiency for least-favorable pairs and minimax-robust characteristics.
- `ProbabilityTheory.isLeastFavorable_and_isMinimaxRobust_of_constrainedMax`: constrained maximization sufficiency for optimal characteristics in `commonAdmissibleSubspace K D`.
- `ProbabilityTheory.isMin_unconstrainedSpectralObjective_iff`, `ProbabilityTheory.isMin_unconstrainedSpectralObjective_iff_of_nonempty`: equivalence between finite global minimization of `unconstrainedSpectralObjective` and constrained maximization over `D`.
- `PaperLib.ProbabilityTheory.isSaddlePointSpectral_iff_isMin_unconstrainedSpectralObjective`: equivalence between saddle points on `H_D × D` and finite global minimization of `unconstrainedSpectralObjective`.
- `ProbabilityTheory.isLeastFavorable_and_isMinimaxRobust_of_isMin_unconstrainedSpectralObjective`, `ProbabilityTheory.isLeastFavorable_and_isMinimaxRobust_of_wiener_constrainedMax`: minimax-robust optimality from unconstrained indicator minimization and Wiener optimality.

**Literature-linked results**

- *theorem, exact match* — Saddle-point and constrained-maximization characterization of least favorable spectral density pairs and minimax-robust Wiener characteristics. (5 declarations; Kassam & Poor 1985; Franke 1985)

**Sources**: [Yaglom 1987](https://doi.org/10.1007/978-1-4612-4628-2), *Correlation Theory of Stationary and Related Random Functions*; [Kassam & Poor 1985](https://doi.org/10.1109/proc.1985.13167), *Robust techniques for signal processing: A survey*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Franke 1985](https://doi.org/10.1007/bf00532645), *Minimax-robust prediction of discrete time series*


### Multivariate Spectral Density Matrices and Hermitian Quadratic-Trace Duality

`PaperLib.Statistics.Minimax.Spectral.SpectralDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Minimax/Spectral/SpectralDensity.lean) · 26 public theorems · 3 definitions · 307 lines

Foundational matrix-analytic and measure-theoretic building blocks for multivariate spectral density estimation on $\mathbb{R}^2$:

1. **Hermitian quadratic forms and rank-one trace duality**: `Matrix.starQuadForm`, nonnegativity and reality on positive semidefinite matrices (`Matrix.PosSemidef.starQuadForm_re_nonneg`, `Matrix.PosSemidef.starQuadForm_im_eq_zero`), rank-one trace representation `(Matrix.vecMulVec (star u) v * M).trace = v ⬝ᵥ (M *ᵥ star u)`, and Hermitian invertible congruence identities (`Matrix.hermitian_congr_vecMulVec`, `Matrix.eq_of_isUnit_mul_left_right`).
2. **Loewner complementary slackness trace inequalities**: `Matrix.PosSemidef.re_trace_mul_nonneg_complex` and `Matrix.PosSemidef.re_trace_mul_sub_nonneg_of_trace_eq_zero` for positive semidefinite matrices in the Loewner order.
3. **2D multivariate spectral density matrices**: `ProbabilityTheory.IsSpectralDensity2D` and `ProbabilityTheory.IsPosDefSpectralDensity2D` for integrable, measurable, pointwise positive-semidefinite (respectively positive-definite) $N \times N$ complex matrix functions on $\mathbb{R} \times \mathbb{R}$.

**Main declarations**

- `Matrix.starQuadForm`, `Matrix.PosSemidef.starQuadForm_re_nonneg`, `Matrix.PosSemidef.starQuadForm_im_eq_zero`, `Matrix.trace_vecMulVec_star_mul`, `Matrix.hermitian_congr_vecMulVec`, `Matrix.eq_of_isUnit_mul_left_right`.
- `Matrix.PosSemidef.re_trace_mul_nonneg_complex`, `Matrix.PosSemidef.im_trace_mul_eq_zero`, `Matrix.PosSemidef.re_trace_mul_sub_nonneg_of_trace_eq_zero`, `Matrix.PosSemidef.re_trace_mul_sub_nonneg_of_upper_trace_eq_zero`.
- `ProbabilityTheory.IsSpectralDensity2D`, `ProbabilityTheory.IsPosDefSpectralDensity2D`.

**Literature-linked results**

- *theorem, exact match* — Rank-one trace duality and nonnegativity of the real trace product of positive-semidefinite Hermitian matrices. (2 declarations; Horn & Johnson 2012)

**Sources**: [Yaglom 1987](https://doi.org/10.1007/978-1-4612-4628-2), *Correlation Theory of Stationary and Related Random Functions*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Brillinger 2001](https://doi.org/10.1137/1.9780898719246), *Time Series: Data Analysis and Theory*; [Whittle 1963](https://openalex.org/W1981417294), *On the Fitting of Multivariate Autoregressions, and the Approximate Canonical Factorization of a Spectral Density Matrix*


### Spectral Uncertainty Classes and Variational Optimality Theorems

`PaperLib.Statistics.Minimax.Spectral.SpectralUncertainty` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Minimax/Spectral/SpectralUncertainty.lean) · 27 public theorems · 9 definitions · 1,090 lines

Reusable spectral uncertainty models and first-order Karush–Kuhn–Tucker variational optimality theorems for linear trace functionals $\iint_{\mathbb{R}^2} \mathrm{Re}\,\mathrm{Tr}(M F)\,d\lambda\,d\mu$:

1. **Four strip and integral spectral uncertainty classes (`D_V^U`)**:
- `ProbabilityTheory.traceStripSpectralSet`: trace bounds and trace $\mu$-integral constraints.
- `ProbabilityTheory.diagStripSpectralSet`: diagonal entry bounds and diagonal $\mu$-integral constraints.
- `ProbabilityTheory.weightedStripSpectralSet`: weighted matrix inner-product bounds and $\mu$-integral constraints.
- `ProbabilityTheory.loewnerStripSpectralSet`: Loewner positive-semidefinite matrix bounds and entrywise matrix $\mu$-integral constraints.
2. **Four $L^2$-$\delta$-neighborhood spectral uncertainty classes (`D_{2\delta}`)**:
- `ProbabilityTheory.traceDeltaSpectralSet`: $L^2(\mu)$ trace ball around nominal $G_1$.
- `ProbabilityTheory.diagDeltaSpectralSet`: $L^2(\mu)$ diagonal-entry balls around $G_1$.
- `ProbabilityTheory.weightedDeltaSpectralSet`: $L^2(\mu)$ weighted-pairing ball around $G_1$.
- `ProbabilityTheory.entryDeltaSpectralSet`: $L^2(\mu)$ entrywise balls around $G_1$.
3. **Variational optimality theorems**: first-order KKT sufficiency theorems for linear trace functionals over each of the eight spectral uncertainty classes (and `PosDef` complementary slackness corollaries), with explicit integrability guards on every $\mu$-integral.

**Main declarations**

- `ProbabilityTheory.traceStripSpectralSet`, `ProbabilityTheory.traceDeltaSpectralSet`, `ProbabilityTheory.diagStripSpectralSet`, `ProbabilityTheory.diagDeltaSpectralSet`, `ProbabilityTheory.weightedStripSpectralSet`, `ProbabilityTheory.weightedDeltaSpectralSet`, `ProbabilityTheory.loewnerStripSpectralSet`, `ProbabilityTheory.entryDeltaSpectralSet`.
- `ProbabilityTheory.linearSpectralFunctional`, `ProbabilityTheory.isMaxOn_linearSpectralFunctional_traceStrip`, `ProbabilityTheory.isMaxOn_linearSpectralFunctional_traceDelta`, `ProbabilityTheory.isMaxOn_linearSpectralFunctional_diagStrip`, `ProbabilityTheory.isMaxOn_linearSpectralFunctional_diagDelta`, `ProbabilityTheory.isMaxOn_linearSpectralFunctional_weightedStrip`, `ProbabilityTheory.isMaxOn_linearSpectralFunctional_weightedDelta`, `ProbabilityTheory.isMaxOn_linearSpectralFunctional_weightedDelta_hermitian`, `ProbabilityTheory.isMaxOn_linearSpectralFunctional_loewnerStrip`, `ProbabilityTheory.isMaxOn_linearSpectralFunctional_loewnerStrip_of_posDef`, `ProbabilityTheory.isMaxOn_linearSpectralFunctional_entryDelta`.

**Literature-linked results**

- *theorem, close match* — First-order variational optimality conditions maximizing linear spectral trace functionals over strip and integral-moment uncertainty classes. (8 declarations; Kassam & Poor 1985; Franke 1985; Rockafellar 1970)

**Sources**: [Kassam & Poor 1985](https://doi.org/10.1109/proc.1985.13167), *Robust techniques for signal processing: A survey*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Franke 1985](https://doi.org/10.1007/bf00532645), *Minimax-robust prediction of discrete time series*


