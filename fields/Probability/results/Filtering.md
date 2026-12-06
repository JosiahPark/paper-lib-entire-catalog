# Filtering

Area `PaperLib.Probability.Filtering` of DeepMind's PaperLib: 26 modules, 1,271 public theorems, 252 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BayesStability` | 48 | Discrete Bayesian Filter Contraction, Softmax Perturbation, and Drift Concentration |
| `BoltzmannGibbs` | 98 | Oscillation Seminorms, Dobrushin Contraction, and Boltzmann–Gibbs Operators |
| `CorrelatedNoiseKalman` | 57 | Matrix Quadratic Gain Loss and Correlated-Noise Single-Step Kalman Filtering |
| `EnsembleFilter` | 108 | Bayesian Tempering Schedules, Ensemble Square Root Filters, and Effective Sample Size |
| `FeedbackParticleFilter` | 78 | Continuous-Time Nonlinear Filtering and Feedback Particle Filters |
| `FeynmanKacSemigroup` | 78 | Discrete-Time Feynman–Kac Semigroups, Uniform Mixing, and Weak-Sense Error Propagation |
| `ImplicitSampling` | 52 | Implicit Sampling, Gaussian Quadratic-Form Completion, and Inverse-CDF Resampling |
| `InnovationLikelihood` | 10 | Gaussian Innovation Log-Likelihood and Spectral Identities |
| `KalmanBoundedness` | 32 | Uniform Covariance Boundedness of Discrete-Time Kalman Filters under UCO and UCC |
| `KalmanBucy` | 70 | Continuous-Time Kalman–Bucy Homotopy and Riccati–Lyapunov Equations |
| `KalmanRecursion` | 115 | Linear-Gaussian State-Space Realizations and Two-Stage Kalman Covariance Recursion |
| `KalmanStateStability` | 17 | Closed-Loop Exponential Stability and State Boundedness of Kalman Filters |
| `LinearObservation` | 34 | Finite-Dimensional Linear-Gaussian Observation Conditioning |
| `LinearPredictor` | 59 | Population Best Linear Prediction, Stacked Normal Equations, and Hilbert-Space Linear Innovations |
| `MixtureCLT` | 6 | Mixture-Perturbed Central Limit Theorem Stability and Particle Non-Vacuity Witnesses |
| `MultilevelParticle` | 51 | Multilevel Feynman–Kac Interacting Particle Systems and Exact Unbiasedness |
| `MultilevelParticleBounds` | 7 | Non-Asymptotic Mean-Square Error Bounds for Multilevel Particle Systems |
| `ParticleCLT` | 21 | Multinomial Feynman–Kac Particle Central Limit Theorem |
| `ParticleConvergence` | 15 | Multinomial Feynman–Kac Particle $L^2$ Convergence and Uniform Mixing Error Bounds |
| `ParticleModel` | 26 | Sequential Multinomial Feynman–Kac Particle Trajectory Model and Genealogical Laws |
| `ProjectiveContraction` | 34 | Hilbert Projective Metric, Mixing Kernels, and Birkhoff Contraction |
| `RauchTungStriebel` | 32 | Affine Kalman Filtering, Rauch–Tung–Striebel Smoothing, and Variational Optimality |
| `ThorntonBierman` | 55 | Square-Root-Free Thornton–Bierman UD Covariance Updates |
| `UnscentedTransform` | 80 | Scaled Unscented Transform and Sigma-Point Moment Propagation |
| `WonhamDrift` | 55 | Wonham Drift Filter for Finite-State Signals in Brownian Noise |
| `ZakaiEquation` | 33 | Zakai Stochastic Partial Differential Equation and Feynman–Kac Functional |

### Discrete Bayesian Filter Contraction, Softmax Perturbation, and Drift Concentration

`PaperLib.Probability.Filtering.BayesStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Filtering/BayesStability.lean) · 48 public theorems · 5 definitions · 1,426 lines

Flags: 1 formalization caveat

Reusable stability and concentration infrastructure for discrete-time Bayesian filters and softmax parameterizations:

1. **Finite softmax perturbation and score-range bounds**: `IsProbDist` membership, sharp $\ell_\infty \to \ell_1$ (`1`-Lipschitz) and `tvDistVec` (`1/2`-Lipschitz) bounds, segment-capped coordinatewise and column-sum Lipschitz estimates, and ratio / score-range entrywise bounds.
2. **Discrete channel pushforwards, minimum-overlap contraction, and Bayesian filter stability**: `ProbabilityTheory.pushDist`, `ProbabilityTheory.kernelOverlap` (bridged to `Matrix.dobrushinCoeff`), Dobrushin contraction, `ProbabilityTheory.bayesPosteriorDist`, `ProbabilityTheory.bayesFilterStep`, McDonald–Yüksel expected prior stability, channel perturbation, `[0, 1]` measure change, and the combined one-step filter mismatch bound.
3. **Freedman time-average concentration under affine conditional drift**: high-probability upper bounds on $\frac{1}{T} \sum_{t=0}^{T-1} X_t$ for adapted $[0, 1]$-valued processes satisfying $\mathbb{E}[X_{t+1} \mid \mathcal{F}_t] \le \alpha X_t + c$ ($\alpha \in [0, 1)$, $c \ge 0$).

**Main declarations**

- Softmax bounds: `ProbabilityTheory.isProbDist_softmax_univ`, `Finset.sum_abs_softmax_sub_le`, `Finset.sum_abs_softmax_sub_le_of_forall_le`, `ProbabilityTheory.tvDistVec_softmax_le`, `ProbabilityTheory.tvDistVec_softmax_le_of_forall_le`, `Finset.abs_softmax_univ_sub_le_of_forall_le`, `Finset.sum_abs_softmax_col_sub_le`, `Finset.softmax_div_softmax`, `Finset.one_div_le_softmax_univ_of_forall_abs_sub_le`, `Finset.softmax_univ_le_one_div_of_forall_abs_sub_le`, `Finset.one_div_le_softmax_univ_of_forall_abs_le`, `Finset.softmax_univ_le_one_div_of_forall_abs_le`.
- Discrete channels & Bayes filter: `ProbabilityTheory.pushDist`, `ProbabilityTheory.isProbDist_pushDist`, `ProbabilityTheory.pushDist_comp`, `ProbabilityTheory.kernelOverlap`, `ProbabilityTheory.le_kernelOverlap_of_forall_le`, `ProbabilityTheory.kernelOverlap_eq_one_sub_sup'_tvDistVec`, `ProbabilityTheory.one_sub_kernelOverlap_eq_dobrushinCoeff`, `ProbabilityTheory.tvDistVec_pushDist_le`, `ProbabilityTheory.tvDistVec_pushDist_le_sup'`, `ProbabilityTheory.tvDistVec_pushDist_le_of_forall_le`, `ProbabilityTheory.bayesPosteriorDist`, `ProbabilityTheory.isProbDist_bayesPosteriorDist`, `ProbabilityTheory.sum_pushDist_tvDistVec_bayesPosteriorDist_le`, `ProbabilityTheory.sum_pushDist_tvDistVec_bayesPosteriorDist_channel_le_sup'`, `ProbabilityTheory.sum_pushDist_tvDistVec_bayesPosteriorDist_channel_le`, `ProbabilityTheory.sum_mul_le_add_tvDistVec`, `ProbabilityTheory.bayesFilterStep`, `ProbabilityTheory.isProbDist_bayesFilterStep`, `ProbabilityTheory.sum_pushDist_tvDistVec_bayesFilterStep_le`.
- Drift concentration & witnesses: `ProbabilityTheory.measureReal_timeAvg_le_of_condExp_affine_drift`, `Finset.not_exists_lt_one_sum_abs_softmax_sub_le_fin2`, `ProbabilityTheory.exists_fin2_bayesFilterStep_strict_contraction`, `ProbabilityTheory.exists_bool_condExp_affine_drift_concentration`.

**Literature-linked results**

- *theorem, close match* — Finite softmax Lipschitz bounds, Dobrushin contraction for channel pushforwards, McDonald-Yüksel expected prior and channel stability bounds, and Freedman affine-drift time-average concentration. (48 declarations; McDonald & Yüksel 2020; Freedman 1975)

**Sources**: [Del Moral 2004](https://doi.org/10.1007/978-1-4684-9393-1), *Feynman-Kac Formulae*; [Bain & Crisan 2008](https://doi.org/10.1007/978-0-387-76896-0), *Fundamentals of Stochastic Filtering*; [McDonald & Yüksel 2020](https://doi.org/10.1214/20-ecp333), *Exponential filter stability via Dobrushin's coefficient*; [Freedman 1975](https://doi.org/10.1214/aop/1176996452), *On Tail Probabilities for Martingales*


### Oscillation Seminorms, Dobrushin Contraction, and Boltzmann–Gibbs Operators

`PaperLib.Probability.Filtering.BoltzmannGibbs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Filtering/BoltzmannGibbs.lean) · 98 public theorems · 8 definitions · 896 lines

Flags: 3 formalization caveats

Supremum and oscillation seminorms on bounded observables, the convex unit-oscillation class, Bochner measure-observable pairings, `[0, 1]`-normalized total variation duality, oscillation contraction and pairwise minorization bounds for canonical Dobrushin coefficients (`ProbabilityTheory.dobrushinCoeff`, reused from `PaperLib.Probability.Coupling.DoeblinMinorization`), and Del Moral's Boltzmann–Gibbs measure transformation with its perturbation identity and total-variation stability bounds.

**Main declarations**

- `ProbabilityTheory.supNorm`, `ProbabilityTheory.osc`, `ProbabilityTheory.oscNorm`, `ProbabilityTheory.MemOscOne`, `ProbabilityTheory.oscOneSet`, `ProbabilityTheory.convex_oscOneSet`: supremum, oscillation, and convex unit-oscillation class.
- `ProbabilityTheory.measureEval`, `ProbabilityTheory.probTvDist_le_iff`, `ProbabilityTheory.abs_measureEval_sub_le_probTvDist_mul_osc`: Bochner pairing, `[0, 1]` total variation distance, and supremum / oscillation duality.
- `ProbabilityTheory.kernelMarkovOp`, `ProbabilityTheory.dobrushinCoeff_eq_sSup_probTvDist`, `ProbabilityTheory.probTvDist_apply_le_dobrushinCoeff`, `ProbabilityTheory.dobrushinCoeff_le_of_forall_probTvDist_le`, `ProbabilityTheory.osc_kernelMarkovOp_le`, `ProbabilityTheory.osc_markovStepOp_le`, `ProbabilityTheory.probTvDist_bind_le_dobrushinCoeff_mul`, `ProbabilityTheory.dobrushinCoeff_le_one_sub_of_pairwise_minorization`: `[0, 1]`-normalized bridges, oscillation contraction, and pairwise Doeblin minorization for canonical `ProbabilityTheory.dobrushinCoeff` (with `dobrushinCoeff`, `dobrushinCoeff_comp_le`, `tvDist_comp_le_mul_dobrushinCoeff`, and `IsDoeblinMinorized.dobrushinCoeff_le` reused directly from `PaperLib.Probability.Coupling.DoeblinMinorization`).
- `ProbabilityTheory.boltzmannGibbs`, `ProbabilityTheory.isProbabilityMeasure_boltzmannGibbs`, `ProbabilityTheory.measureEval_boltzmannGibbs_sub`, `ProbabilityTheory.abs_measureEval_boltzmannGibbs_sub_le`: Boltzmann–Gibbs transformation, perturbation identity, and total-variation stability.

**Literature-linked results**

- *theorem, exact match* — Total variation duality against unit-oscillation observables, Dobrushin oscillation contraction, pairwise minorization bounds, and Boltzmann-Gibbs perturbation and stability inequalities. (98 declarations; Del Moral & Guionnet 2001)

**Sources**: [Del Moral 2004](https://doi.org/10.1007/978-1-4684-9393-1), *Feynman-Kac Formulae*; [Bain & Crisan 2008](https://doi.org/10.1007/978-0-387-76896-0), *Fundamentals of Stochastic Filtering*; [Del Moral & Guionnet 2001](https://doi.org/10.1016/s0246-0203(00)01064-5), *On the stability of interacting processes with applications to filtering and genetic algorithms*


### Matrix Quadratic Gain Loss and Correlated-Noise Single-Step Kalman Filtering

`PaperLib.Probability.Filtering.CorrelatedNoiseKalman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Filtering/CorrelatedNoiseKalman.lean) · 57 public theorems · 10 definitions · 801 lines

General matrix quadratic gain-loss identities, Loewner/trace optimality, Fréchet trace calculus, and single-step Kalman filtering with prior-measurement cross-covariance `C`.

**Main declarations**

- `Matrix.traceMulTransposeCLM`, `ProbabilityTheory.quadGainLoss` (completion of squares, Loewner and trace optimality, exact `fderiv`), `kalmanCorrInnovCov`, `kalmanCorrFilterGain`, `kalmanCorrMeasUpdateCov`, `kalmanCorrJosephCov` (block factorizations, optimality, `fderiv`, and `Fin 2` positive/negative sharpness witnesses).

**Literature-linked results**

- *theorem, close match* — Completion of squares, Loewner and trace optimality of the correlated-noise Kalman gain, Fréchet derivative of trace loss, and block positive-definiteness criteria. (57 declarations; Sorenson 1970; Gevers & Kailath 1973)

**Sources**: [Bierman 1977](https://doi.org/10.1016/s0076-5392(08)x6052-7), *Factorization Methods for Discrete Sequential Estimation*; [Bain & Crisan 2008](https://doi.org/10.1007/978-0-387-76896-0), *Fundamentals of Stochastic Filtering*; [Sorenson 1970](https://doi.org/10.1109/mspec.1970.5213471), *Least-squares estimation: from Gauss to Kalman*; [Gevers & Kailath 1973](https://doi.org/10.1109/tac.1973.1100419), *An innovations approach to least-squares estimation--Part VI: Discrete-time innovations representations and recursive estimation*


### Bayesian Tempering Schedules, Ensemble Square Root Filters, and Effective Sample Size

`PaperLib.Probability.Filtering.EnsembleFilter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Filtering/EnsembleFilter.lean) · 108 public theorems · 21 definitions · 1,030 lines

Flags: 1 formalization caveat

Foundational theory for nonlinear Bayesian ensemble data assimilation:

1. **Gaussian observation mismatches, likelihoods, and tempering schedules**: Mahalanobis losses `obsQuadraticForm`, Gaussian likelihoods `gaussianObsLikelihood`, $T$-step schedules `IsTemperingSchedule` and `uniformTemperingSchedule`, bridge densities `artificialMeasureDensity`, and transition factors `intermediateLikelihoodFactor`.
2. **Ensemble moments, covariance inflation, and rejuvenation**: empirical means `ensembleMean`, centered covariances `centeredEnsembleCov`, anomalies `ensembleAnomalyMatrix`, Bessel-corrected covariances `ensembleCovarianceMatrix`, multiplicative inflation `inflateEnsemble`, and subspace rejuvenation `rejuvenationPerturbationMatrix` and `rejuvenateEnsemble`.
3. **Tempered Ensemble Square Root Filters (ESRF) and Kong's Effective Sample Size (ESS)**: precision matrices `esrfPrecisionMatrix`, unbiased square roots `IsUnbiasedEnsembleSquareRoot`, Kalman–Woodbury identities, ESRF updates `esrfWeights`, `esrfFilterCoeffs`, and `esrfAnalysisEnsemble`, importance weights `normalizeWeights` valued in finite probability distributions `IsProbDist` (reused from `PaperLib.Probability.ProbabilityMassFunction.Basic`), Kong's ESS `effectiveSampleSize`, and ESS triggers `IsESSTriggered`.

**Main declarations**

- `ProbabilityTheory.obsQuadraticForm`, `ProbabilityTheory.gaussianObsLikelihood`, `ProbabilityTheory.IsTemperingSchedule`, `ProbabilityTheory.uniformTemperingSchedule`, `ProbabilityTheory.artificialMeasureDensity`, `ProbabilityTheory.intermediateLikelihoodFactor`.
- `ProbabilityTheory.ensembleMean`, `ProbabilityTheory.centeredEnsembleCov`, `ProbabilityTheory.ensembleAnomalyMatrix`, `ProbabilityTheory.ensembleCovarianceMatrix`, `ProbabilityTheory.ensembleCovarianceMatrix_eq_div_mul_centeredEnsembleCov`, `ProbabilityTheory.inflateEnsemble`, `ProbabilityTheory.rejuvenationPerturbationMatrix`, `ProbabilityTheory.rejuvenateEnsemble`, `ProbabilityTheory.rejuvenationPerturbationMatrix_mul_transpose_eq_sq_smul_cov`.
- `ProbabilityTheory.esrfPrecisionMatrix`, `ProbabilityTheory.IsUnbiasedEnsembleSquareRoot`, `ProbabilityTheory.exists_isUnbiasedEnsembleSquareRoot_esrfPrecisionMatrix_fin_two`, `ProbabilityTheory.kalman_woodbury_ensemble_precision_identity`, `ProbabilityTheory.kalman_posterior_covariance_eq_sub_gain_mul`, `ProbabilityTheory.esrfWeights`, `ProbabilityTheory.esrfFilterCoeffs`, `ProbabilityTheory.esrfAnalysisEnsemble`, `ProbabilityTheory.ensembleCovarianceMatrix_esrfAnalysisEnsemble_kalman_identity`.
- `ProbabilityTheory.normalizeWeights`, `ProbabilityTheory.isProbDist_normalizeWeights`, `ProbabilityTheory.effectiveSampleSize`, `ProbabilityTheory.IsESSTriggered`, `ProbabilityTheory.IsProbDist.one_le_effectiveSampleSize`, `ProbabilityTheory.IsProbDist.effectiveSampleSize_le_card`.

**Literature-linked results**

- *theorem, close match* — Likelihood telescoping across tempering bridges, positive semidefiniteness and Woodbury identities for ensemble updates, and exact Gaussian consistency in the infinite-ensemble limit. (108 declarations; Katzfuss, Stroud & Wikle 2016; Schillings & Stuart 2017)

**Sources**: [Bain & Crisan 2008](https://doi.org/10.1007/978-0-387-76896-0), *Fundamentals of Stochastic Filtering*; [Del Moral 2004](https://doi.org/10.1007/978-1-4684-9393-1), *Feynman-Kac Formulae*; [Katzfuss, Stroud & Wikle 2016](https://doi.org/10.1080/00031305.2016.1141709), *Understanding the Ensemble Kalman Filter*; [Schillings & Stuart 2017](https://doi.org/10.1137/16m105959x), *Analysis of the Ensemble Kalman Filter for Inverse Problems*


### Continuous-Time Nonlinear Filtering and Feedback Particle Filters

`PaperLib.Probability.Filtering.FeedbackParticleFilter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Filtering/FeedbackParticleFilter.lean) · 78 public theorems · 19 definitions · 1,058 lines

Coordinate differential operators, weighted symmetric-quadratic matrix divergence identities, deterministic-innovation Fokker–Planck consistency (Yang–Mehta–Meyn), and closed-form multivariate Kalman–Bucy and nonlinear-sensor Gaussian solutions on $\mathbb{R}^n$ (`Fin n → ℝ`).

**Main declarations**

- `diffusionCov`, `matrixColDiv`, `matrixDoubleDiv`, `vecDirectionalDeriv`, `fokkerPlanckOp`, `backwardDiffusionGen`, `IsPoissonFilterGain`, `gradGainMatrix`, `IsScalarPoissonPotential`, `stratGainCorrection`, `scalarStratGainCorrection`, `kushnerDrift`, `kushnerInnovCoeff`, `detFpfControl`, `detFpfDrift`, `IsPoissonFilterGain.detFpfDrift_eq_kushnerDrift`, `gaussianVecDensity`, `kalmanBucyPotential`, `isPoissonFilterGain_kalmanBucy_gaussianVecDensity`, `stdGaussianDensityVec`, `quadSensorPotential`, `isScalarPoissonPotential_quadSensor_stdGaussian`, `vecDirectionalDeriv_quadSensor_ne_divergence_smul_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Exactness of the feedback particle filter Fokker-Planck evolution against the Kushner-Stratonovich posterior density equation under solutions of the weighted Poisson gain equation. (78 declarations; Yang, Mehta & Meyn 2013)

**Sources**: [Bain & Crisan 2008](https://doi.org/10.1007/978-0-387-76896-0), *Fundamentals of Stochastic Filtering*; [Del Moral 2004](https://doi.org/10.1007/978-1-4684-9393-1), *Feynman-Kac Formulae*; [Yang, Mehta & Meyn 2013](https://doi.org/10.1109/tac.2013.2258825), *Feedback Particle Filter*


### Discrete-Time Feynman–Kac Semigroups, Uniform Mixing, and Weak-Sense Error Propagation

`PaperLib.Probability.Filtering.FeynmanKacSemigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Filtering/FeynmanKacSemigroup.lean) · 78 public theorems · 18 definitions · 1,419 lines

Flags: 5 formalization caveats

Discrete-time Feynman–Kac prediction-updating theory over time-indexed measurable spaces $(E_t, \mathcal{E}_t)_{t \in \mathbb{N}}$ built on `BoltzmannGibbs`: regular triples, composite kernels, normalized/unnormalized flows, nonlinear semigroups, composite potentials and Markov kernels, telescoping decompositions, Del Moral's general and uniform exponential stability bounds, concrete witnesses on `Bool` and `ℝ`, and backward-propagated test functions.

**Main declarations**

- Core operators & flows: `IsRegularFeynmanKac`, `feynmanKacCompKernel`, `feynmanKacStep`, `feynmanKacFlow`, `feynmanKacUnnormFlow`, `feynmanKacPredRef`, `feynmanKacSemigroup`, `feynmanKacPotentialKernel`, `feynmanKacCompPotentialKernel`, `feynmanKacCompPotential`, `feynmanKacMarkovKernel`.
- Semigroup representation & telescoping: `feynmanKacCompKernel_comp`, `feynmanKacSemigroup_comp`, `feynmanKacFlow_eq_semigroup`, `measureEval_sub_feynmanKacFlow_eq_sum`, `measureEval_sub_feynmanKacFlow_eq_init_add_sum`, `feynmanKacSemigroup_eq_boltzmannGibbs_bind`, `measureEval_feynmanKacSemigroup_eq_div`, `measureEval_feynmanKacFlow_eq_unnorm_div`.
- General & uniform stability: `abs_measureEval_feynmanKacSemigroup_sub_le`, `probTvDist_feynmanKacSemigroup_le`, `abs_measureEval_feynmanKacStep_sub_le`, `probTvDist_feynmanKacStep_le`, `IsUniformMixing`, `HasUniformPotentialRatio`, `sum_one_sub_pow_div_le`, `dobrushinCoeff_feynmanKacCompKernel_le`, `feynmanKacCompPotential_le_mul`, `sInf_feynmanKacCompPotential_div_supNorm_ge`, `supNorm_feynmanKacCompPotential_div_measureEval_le`, `oscNorm_feynmanKacCompPotential_div_measureEval_le`, `dobrushinCoeff_feynmanKacMarkovKernel_le`, `probTvDist_feynmanKacSemigroup_le_uniform`, `abs_measureEval_sub_feynmanKacFlow_le_sum_probTvDist`.
- Witnesses & backward test functions: `exists_regular_uniform_feynmanKac_bool`, `exists_not_isRegularFeynmanKac_bool`, `not_isUniformMixing_id_bool`, `not_hasUniformPotentialRatio_exp_real`, `feynmanKacBackwardRaw`, `feynmanKacBackwardOsc`, `feynmanKacBackwardSup`, `abs_measureEval_feynmanKacSemigroup_sub_le_backwardOsc`, `abs_measureEval_feynmanKacSemigroup_sub_le_backwardSup`, `abs_measureEval_feynmanKacSemigroup_sub_le_backwardOsc_uniform`, `abs_measureEval_sub_feynmanKacFlow_le_sum_backwardOsc_uniform`.

**Literature-linked results**

- *theorem, exact match* — Semigroup cocycle identities, Boltzmann-Gibbs decomposition of multi-step Feynman-Kac flows, backward oscillation bounds, and total-variation forgetting estimates. (78 declarations; Del Moral & Guionnet 2001; Le Gland & Oudjane 2004)

**Sources**: [Del Moral 2004](https://doi.org/10.1007/978-1-4684-9393-1), *Feynman-Kac Formulae*; [Bain & Crisan 2008](https://doi.org/10.1007/978-0-387-76896-0), *Fundamentals of Stochastic Filtering*; [Del Moral & Guionnet 2001](https://doi.org/10.1016/s0246-0203(00)01064-5), *On the stability of interacting processes with applications to filtering and genetic algorithms*; [Le Gland & Oudjane 2004](https://doi.org/10.1214/aoap/1075828050), *Stability and uniform approximation of nonlinear filters using the Hilbert metric and application to particle filters*


### Implicit Sampling, Gaussian Quadratic-Form Completion, and Inverse-CDF Resampling

`PaperLib.Probability.Filtering.ImplicitSampling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Filtering/ImplicitSampling.lean) · 52 public theorems · 11 definitions · 1,250 lines

Flags: 1 formalization caveat

Reusable infrastructure for implicit particle filtering, Gaussian quadratic-form completion, Woodbury determinant/remainder factorizations, standard-Gaussian change-of-variables importance weighting on `EuclideanSpace ℝ (Fin m)`, and unbiased inverse-CDF resampling.

**Main declarations**

- `ProbabilityTheory.kalmanPosteriorMean`, `ProbabilityTheory.kalmanPosteriorMean_eq_add_gain`, `ProbabilityTheory.kalmanRemainderQuadForm`, `ProbabilityTheory.kalmanRemainderQuadForm_nonneg`, `ProbabilityTheory.quadForm_add_meas_eq_posterior_add_remainder`, `ProbabilityTheory.quadForm_add_obsQuadraticForm_eq`, `ProbabilityTheory.det_kalmanMeasUpdateCov_mul_det_kalmanInnovCov`, `ProbabilityTheory.multivariateGaussianPDFReal_prior_mul_obs_eq`, `ProbabilityTheory.multivariateGaussianPDFReal_mul_gaussianObsLikelihood_eq`, `ProbabilityTheory.quadForm_factor_solve`, `ProbabilityTheory.quadForm_threeTerm_bridge`, `ProbabilityTheory.quadForm_twoStep_bridge`.
- `ProbabilityTheory.implicitWeight`, `ProbabilityTheory.implicitExactWeight`, `ProbabilityTheory.lintegral_pushforward_stdGaussian_mul_implicitExactWeight`, `ProbabilityTheory.integral_pushforward_stdGaussian_mul_implicitExactWeight`, `ProbabilityTheory.integral_pushforward_stdGaussian_mul_implicitWeight`, `ProbabilityTheory.integrableOn_implicitWeight_mul_iff`, `ProbabilityTheory.integral_pushforward_stdGaussian_ratio_eq`, `ProbabilityTheory.implicitSampling_normalizingConst_pos_and_integrable`, `ProbabilityTheory.lintegral_affine_stdGaussian_mul_implicitExactWeight`, `ProbabilityTheory.integral_affine_stdGaussian_eq`.
- `ProbabilityTheory.resamplingCumWeight`, `ProbabilityTheory.resamplingIndex`, `ProbabilityTheory.measurable_resamplingIndex`, `ProbabilityTheory.uniformMeasure_resamplingIndex_eq`, `ProbabilityTheory.integral_resampling_eq`, `ProbabilityTheory.integral_avg_resampling_eq`, `ProbabilityTheory.normalizeWeights_const_mul`, `ProbabilityTheory.uniformMeasure_resamplingIndex_normalizeWeights_eq`, `ProbabilityTheory.integral_avg_resampling_implicitWeight_eq`.
- `ProbabilityTheory.exists_implicitSampling_coupled_fin_two_witness`, `ProbabilityTheory.exists_quadForm_completion_fails_of_singular_prior`, `ProbabilityTheory.exists_quadForm_completion_fails_of_indefinite_prior`, `ProbabilityTheory.exists_quadForm_completion_fails_of_singular_meas`.

**Literature-linked results**

- *theorem, exact match* — Exact Gaussian reference identity for implicit sampling weights, unbiasedness of weighted empirical proposals, and multinomial resampling selection probabilities. (52 declarations; Chorin & Tu 2009)

**Sources**: [Del Moral 2004](https://doi.org/10.1007/978-1-4684-9393-1), *Feynman-Kac Formulae*; [Bain & Crisan 2008](https://doi.org/10.1007/978-0-387-76896-0), *Fundamentals of Stochastic Filtering*; [Chorin & Tu 2009](https://doi.org/10.1073/pnas.0909196106), *Implicit sampling for particle filters*


### Gaussian Innovation Log-Likelihood and Spectral Identities

`PaperLib.Probability.Filtering.InnovationLikelihood` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Filtering/InnovationLikelihood.lean) · 10 public theorems · 7 definitions · 599 lines

Single-step and $K$-step Gaussian innovation log-likelihood functionals, their state-space specialization along the two-stage Kalman filter recursion, conventional constant-prefactor rearrangements, univariate Gaussian density bridge, orthogonal-diagonal spectral decompositions, and expected Mahalanobis quadratic-form and expected log-likelihood identities on probability spaces.

**Main declarations**

- `ProbabilityTheory.gaussianInnovLogLikelihoodStep`, `ProbabilityTheory.gaussianInnovLogLikelihood`, `ProbabilityTheory.gaussianInnovLogLikelihoodConst`, `ProbabilityTheory.stateSpaceInnovLogLikelihood`: single-step, $K$-step, normalization constant, and linear state-space Gaussian innovation log-likelihood functionals.
- `ProbabilityTheory.gaussianInnovLogLikelihood_eq_neg_half_mul`, `ProbabilityTheory.gaussianInnovLogLikelihood_eq_const_sub`: conventional $K$-step constant-prefactor rearrangements.
- `ProbabilityTheory.exp_gaussianInnovLogLikelihoodStep_eq_univariate`, `ProbabilityTheory.exp_gaussianInnovLogLikelihoodStep_eq_gaussianPDFReal`, `ProbabilityTheory.gaussianInnovLogLikelihood_one_fin_one_one_zero`, `ProbabilityTheory.gaussianInnovLogLikelihood_one_fin_one_one_zero_neg`, `ProbabilityTheory.exp_gaussianInnovLogLikelihood_one_fin_one_one_zero`: univariate Gaussian density bridge and sign-convention calibration at $K = 1$, $n_z = \mathrm{Fin}\,1$, $R_e = I_1$, $e = 0$.
- `ProbabilityTheory.det_eq_det_diagonal_of_orthogonal_diagonal`, `ProbabilityTheory.det_eq_prod_of_orthogonal_diagonal`, `ProbabilityTheory.inv_eq_of_orthogonal_diagonal`, `ProbabilityTheory.quadForm_eq_diagonal_of_orthogonal_diagonal`, `ProbabilityTheory.quadForm_eq_of_orthogonal_diagonal`, `ProbabilityTheory.gaussianInnovLogLikelihoodStep_eq_of_orthogonal_diagonal`, `ProbabilityTheory.gaussianInnovLogLikelihood_eq_of_orthogonal_diagonal`, `ProbabilityTheory.gaussianInnovLogLikelihoodStep_eq_sum_of_pos`, `ProbabilityTheory.gaussianInnovLogLikelihood_eq_sum_of_pos`: orthogonal-diagonal spectral identities and positive-eigenvalue scalar coordinate decompositions.
- `ProbabilityTheory.integrable_dotProduct_mulVec`, `ProbabilityTheory.integrable_gaussianInnovLogLikelihoodStep`, `ProbabilityTheory.integral_dotProduct_inv_mulVec`, `ProbabilityTheory.integral_gaussianInnovLogLikelihoodStep`, `ProbabilityTheory.integral_gaussianInnovLogLikelihood`: expected Mahalanobis quadratic form and expected single-step and $K$-step Gaussian innovation log-likelihood identities.

**Literature-linked results**

- *theorem, close match* — Additive decomposition of the joint Gaussian log-density into sequential Kalman innovation log-likelihood increments, concavity in precision, and Fisher score identities. (30 declarations; Gevers & Kailath 1973; Sorenson 1970)

**Sources**: [Bierman 1977](https://doi.org/10.1016/s0076-5392(08)x6052-7), *Factorization Methods for Discrete Sequential Estimation*; [Bain & Crisan 2008](https://doi.org/10.1007/978-0-387-76896-0), *Fundamentals of Stochastic Filtering*; [Gevers & Kailath 1973](https://doi.org/10.1109/tac.1973.1100419), *An innovations approach to least-squares estimation--Part VI: Discrete-time innovations representations and recursive estimation*; [Sorenson 1970](https://doi.org/10.1109/mspec.1970.5213471), *Least-squares estimation: from Gauss to Kalman*


### Uniform Covariance Boundedness of Discrete-Time Kalman Filters under UCO and UCC

`PaperLib.Probability.Filtering.KalmanBoundedness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Filtering/KalmanBoundedness.lean) · 32 public theorems · 14 definitions · 1,161 lines

Uniform positive-definite covariance bounds for discrete-time linear time-varying Kalman filters under uniform complete observability (UCO) and uniform complete controllability (UCC).

**Main declarations**

- `ProbabilityTheory.kalmanForwardTransition`, `ProbabilityTheory.kalmanTransition`: discrete-time state-transition matrix product and its bidirectional invertible extension.
- `ProbabilityTheory.kalmanInfoMatrix`, `ProbabilityTheory.kalmanControlMatrix`, `ProbabilityTheory.IsUniformlyCompletelyObservable`, `ProbabilityTheory.IsUniformlyCompletelyControllable`: finite-horizon observability information and controllability Gramian matrices and uniform observability/controllability predicates.
- `ProbabilityTheory.posDef_filteredCov`, `ProbabilityTheory.posDef_predictedCov`, `ProbabilityTheory.kalmanMeasUpdateCov_mono`, `ProbabilityTheory.filteredCov_mono`: positive-definiteness propagation and Loewner monotonicity of the Kalman covariance recursion.
- `ProbabilityTheory.filteredCov_le_of_uco_ucc`, `ProbabilityTheory.le_filteredCov_of_uco_ucc`, `ProbabilityTheory.exists_posDef_bounds_filteredCov`: Jazwinski's uniform upper and lower Loewner covariance bounds under UCO and UCC.

**Literature-linked results**

- *theorem, close match* — Loewner upper and lower bounds on filtered and predicted error covariances under uniform complete observability and uniform complete controllability. (32 declarations; Sorenson 1970; Gevers & Kailath 1973)

**Sources**: [Bierman 1977](https://doi.org/10.1016/s0076-5392(08)x6052-7), *Factorization Methods for Discrete Sequential Estimation*; [Bain & Crisan 2008](https://doi.org/10.1007/978-0-387-76896-0), *Fundamentals of Stochastic Filtering*; [Sorenson 1970](https://doi.org/10.1109/mspec.1970.5213471), *Least-squares estimation: from Gauss to Kalman*; [Gevers & Kailath 1973](https://doi.org/10.1109/tac.1973.1100419), *An innovations approach to least-squares estimation--Part VI: Discrete-time innovations representations and recursive estimation*


### Continuous-Time Kalman–Bucy Homotopy and Riccati–Lyapunov Equations

`PaperLib.Probability.Filtering.KalmanBucy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Filtering/KalmanBucy.lean) · 70 public theorems · 8 definitions · 1,026 lines

Continuous-time Bayesian linear-Gaussian homotopy flows, precision-interpolated Langevin / Ornstein–Uhlenbeck moment dynamics, and coupled Riccati–Lyapunov equations over $\mathbb{R}$: matrix inverse calculus and Riccati precision linearization; `kalmanBucyGain`, `kalmanBucyCov`, and `kalmanBucyMean` bridging $(m_0, \Sigma_0)$ at $\tau = 0$ to `kalmanFilterGain` and `kalmanMeasUpdateCov` at $\tau = 1$ with Woodbury identities and exact ODEs; `langevinPrecision`, `langevinCov`, and `langevinMean` with Riccati/drift ODEs and $\tau \to +\infty$ convergence; `matrixIntervalIntegral`, $(\Sigma_s^{-1} P_s \Sigma_s^{-1})' = R_s$, Loewner bounds $0 \preceq P_\tau \preceq \tau\,\Sigma_\tau M \Sigma_\tau$, and non-diagonal `Fin 2` witnesses.

**Main declarations**

- `continuousAt_matrix_nonsing_inv`, `differentiableAt_matrix_nonsing_inv`, `hasDerivAt_matrix_nonsing_inv`, `hasDerivAt_nonsing_inv_of_riccati`, `kalmanBucyGain`, `kalmanBucyCov`, `kalmanBucyMean`, `kalmanBucyGain_one`, `kalmanBucyCov_one`, `kalmanBucyCov_eq_inv_precision`, `posDef_kalmanBucyCov`, `hasDerivAt_kalmanBucyCov`, `hasDerivAt_kalmanBucyMean`, `langevinPrecision`, `langevinCov`, `langevinMean`, `posDef_langevinCov`, `hasDerivAt_langevinCov`, `hasDerivAt_langevinMean`, `tendsto_langevinCov_atTop`, `tendsto_langevinMean_atTop`, `matrixIntervalIntegral`, `posSemidef_matrixIntervalIntegral`, `hasDerivAt_inv_mul_mul_inv_of_riccati_lyapunov`, `coupled_lyapunov_eq_mul_matrixIntervalIntegral`, `coupled_lyapunov_eq_smul_of_const_forcing`, `posDef_coupled_lyapunov_one_sub_half_smul`, `coupled_lyapunov_loewner_bounds`, `planarCoupledCovFinTwo`, `exists_kalmanBucy_and_coupled_lyapunov_fin_two`.

**Literature-linked results**

- *theorem, close match* — Symmetry, positive definiteness, Riccati differential identities, scalar Ornstein-Uhlenbeck closed-form solutions, and planar coupled covariance witnesses. (70 declarations; Wonham 1964; Kailath & Frost 1968)

**Sources**: [Bain & Crisan 2008](https://doi.org/10.1007/978-0-387-76896-0), *Fundamentals of Stochastic Filtering*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Wonham 1964](https://doi.org/10.1137/0302028), *Some Applications of Stochastic Differential Equations to Optimal Nonlinear Filtering*; [Kailath & Frost 1968](https://doi.org/10.1109/tac.1968.1099019), *An innovations approach to least-squares estimation--Part II: Linear smoothing in additive white noise*


### Linear-Gaussian State-Space Realizations and Two-Stage Kalman Covariance Recursion

`PaperLib.Probability.Filtering.KalmanRecursion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Filtering/KalmanRecursion.lean) · 115 public theorems · 27 definitions · 1,237 lines

Single-step and sequential two-stage Kalman filter recursions, algebraic equivalence of conventional, Joseph-stabilized, Riccati, and Sherman–Morrison–Woodbury precision forms of the posterior covariance and Kalman gain, and discrete-time linear state-space trajectories with second-order white-noise and Gaussian realizations on canonical `Matrix` and vector sequences.

**Main declarations**

- `ProbabilityTheory.kalmanInnovCov`, `ProbabilityTheory.kalmanFilterGain`, `ProbabilityTheory.kalmanMeasUpdateCov`, `ProbabilityTheory.kalmanTimeUpdateCov`, `ProbabilityTheory.kalmanCovarianceStep`: single-step innovation covariance, Kalman gain, measurement-updated covariance, time-updated covariance, and forward Riccati operator.
- `ProbabilityTheory.joseph_completion_of_squares_of_isUnit`, `ProbabilityTheory.joseph_completion_of_squares`, `ProbabilityTheory.kalmanMeasUpdateCov_eq_joseph`, `ProbabilityTheory.kalmanMeasUpdateCov_eq_inv_precision`, `ProbabilityTheory.inv_kalmanMeasUpdateCov_eq_precision`, `ProbabilityTheory.kalmanFilterGain_eq_mul_inv`: completion of squares, Joseph identity, Sherman–Morrison–Woodbury precision identities, and posterior gain formula.
- `ProbabilityTheory.vecMean`, `ProbabilityTheory.vecCov`, `ProbabilityTheory.IsVecUncorrelated`, `ProbabilityTheory.IsWellPosedStateSpaceCov`, `ProbabilityTheory.stateTrajectory`, `ProbabilityTheory.measurementSeq`, `ProbabilityTheory.ShockSpace`, `ProbabilityTheory.shockFamily`, `ProbabilityTheory.IsSecondOrderRealization`, `ProbabilityTheory.IsGaussianRealization`, `ProbabilityTheory.IsGaussianRealization.isSecondOrderRealization`: vector moments, state-space trajectories, shock family, and Gaussian-to-second-order realization bridge.
- `ProbabilityTheory.filteredCov`, `ProbabilityTheory.predictedCov`, `ProbabilityTheory.seqInnovCov`, `ProbabilityTheory.seqKalmanGain`, `ProbabilityTheory.filteredState`, `ProbabilityTheory.predictedState`, `ProbabilityTheory.seqInnovation`: sequential two-stage Kalman recursions and their positivity, Riccati, and Woodbury propagation theorems.

**Literature-linked results**

- *theorem, exact match* — Orthogonality of innovations, minimum mean-square error optimality among affine estimators, Riccati covariance recursion, and exact Gaussian conditional law characterization. (115 declarations; Sorenson 1970; Gevers & Kailath 1973)

**Sources**: [Bierman 1977](https://doi.org/10.1016/s0076-5392(08)x6052-7), *Factorization Methods for Discrete Sequential Estimation*; [Bain & Crisan 2008](https://doi.org/10.1007/978-0-387-76896-0), *Fundamentals of Stochastic Filtering*; [Sorenson 1970](https://doi.org/10.1109/mspec.1970.5213471), *Least-squares estimation: from Gauss to Kalman*; [Gevers & Kailath 1973](https://doi.org/10.1109/tac.1973.1100419), *An innovations approach to least-squares estimation--Part VI: Discrete-time innovations representations and recursive estimation*


### Closed-Loop Exponential Stability and State Boundedness of Kalman Filters

`PaperLib.Probability.Filtering.KalmanStateStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Filtering/KalmanStateStability.lean) · 17 public theorems · 2 definitions · 1,461 lines

This module develops closed-loop transition operators, quadratic Lyapunov contraction under uniform complete observability (UCO) and uniform complete controllability (UCC), and uniform state-estimate boundedness for discrete-time linear time-varying Kalman filters (Jazwinski Theorem 7.4).

**Main declarations**

- `ProbabilityTheory.kalmanClosedLoopStep`, `ProbabilityTheory.kalmanClosedLoopTransition`: one-step closed-loop transition matrix $\Psi_k = (I - K_k H_k) F_k$ and multi-step product $\Psi(m, k)$.
- `ProbabilityTheory.one_sub_seqKalmanGain_mul_predictedCov`, `ProbabilityTheory.kalmanClosedLoopStep_eq_filteredCov_mul_inv`, `ProbabilityTheory.filteredState_succ_eq_closedLoop`, `ProbabilityTheory.filteredState_eq_closedLoop_sum`: algebraic identities relating the closed-loop transition operator to posterior precision and the affine state recursion.
- `ProbabilityTheory.closedLoop_lyapunov_step_le`, `ProbabilityTheory.closedLoop_lyapunov_window_contraction`: one-step Lyapunov dissipation and $L$-step quadratic contraction of $V_k(x) = x^\top P_{k|k}^{-1} x$ under UCO, UCC, and uniform system bounds.
- `ProbabilityTheory.exists_exp_decay_kalmanClosedLoopTransition`, `ProbabilityTheory.exists_norm_filteredState_le_of_uco_ucc`: exponential stability of $\Psi(m, k)$ and uniform boundedness of $\hat{x}_{m|m}$ under bounded inputs and measurements.
- `ProbabilityTheory.exists_kalmanStateStability_witness`, `ProbabilityTheory.exists_unbounded_filteredState_without_matrix_bounds`: positive non-vacuity and sharpness witnesses on `Fin 1`.

**Literature-linked results**

- *theorem, close match* — Quadratic Lyapunov decrease along bounded Riccati covariance sequences and exponential contraction of the homogeneous Kalman estimation error. (17 declarations; Sorenson 1970; Gevers & Kailath 1973)

**Sources**: [Bierman 1977](https://doi.org/10.1016/s0076-5392(08)x6052-7), *Factorization Methods for Discrete Sequential Estimation*; [Bain & Crisan 2008](https://doi.org/10.1007/978-0-387-76896-0), *Fundamentals of Stochastic Filtering*; [Sorenson 1970](https://doi.org/10.1109/mspec.1970.5213471), *Least-squares estimation: from Gauss to Kalman*; [Gevers & Kailath 1973](https://doi.org/10.1109/tac.1973.1100419), *An innovations approach to least-squares estimation--Part VI: Discrete-time innovations representations and recursive estimation*


### Finite-Dimensional Linear-Gaussian Observation Conditioning

`PaperLib.Probability.Filtering.LinearObservation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Filtering/LinearObservation.lean) · 34 public theorems · 3 definitions · 758 lines

This module develops finite-dimensional linear-Gaussian observation conditioning, connecting the general block-Gaussian conditional kernel (`TauCeti.Probability.condDistrib_multivariateGaussian`, `EuclideanSpace.gaussianCondMean`, `Matrix.gaussianCondCov`) with the Kalman filter update operators (`ProbabilityTheory.kalmanInnovCov`, `ProbabilityTheory.kalmanFilterGain`, `ProbabilityTheory.kalmanMeasUpdateCov`).

**Main declarations**

- `ProbabilityTheory.linearObsJointMean`, `ProbabilityTheory.linearObsJointMean_def`, `ProbabilityTheory.linearObsJointMean_inl`, `ProbabilityTheory.linearObsJointMean_inr`, `ProbabilityTheory.sumEquivProd_linearObsJointMean`, `ProbabilityTheory.linearObsJointMean_zero`: joint mean $(m_0, H m_0)$ and coordinate API.
- `ProbabilityTheory.linearObsJointCov`, `ProbabilityTheory.linearObsJointCov_def`, `ProbabilityTheory.linearObsJointCov_submatrix_inl_inl`, `ProbabilityTheory.linearObsJointCov_submatrix_inl_inr`, `ProbabilityTheory.linearObsJointCov_submatrix_inr_inl`, `ProbabilityTheory.linearObsJointCov_submatrix_inr_inr`, `ProbabilityTheory.isSymm_linearObsJointCov`, `ProbabilityTheory.posSemidef_linearObsJointCov`, `ProbabilityTheory.posDef_linearObsJointCov`: joint covariance block matrix and positivity.
- `ProbabilityTheory.map_linearObs_noiseless`, `ProbabilityTheory.map_linearObs_noisy`, `ProbabilityTheory.condDistrib_linearObs_noiseless`, `ProbabilityTheory.condDistrib_linearObs_noisy`: joint Gaussian pushforward laws and regular conditional distributions via `TauCeti.Probability.condDistrib_multivariateGaussian`.
- `ProbabilityTheory.gaussianCondMean_linearObsJointCov_of_posDef`, `ProbabilityTheory.gaussianCondMean_linearObsJointCov_zero_of_posDef`, `ProbabilityTheory.gaussianCondCov_linearObsJointCov_of_posDef`, `ProbabilityTheory.gaussianCondCov_linearObsJointCov_eq_joseph`, `ProbabilityTheory.gaussianCondCov_linearObsJointCov_eq_inv_precision`, `ProbabilityTheory.gaussianCondKernel_linearObsJointCov_of_posDef`, `ProbabilityTheory.condDistrib_linearObs_noisy_of_posDef`: Kalman, Joseph, and Sherman–Morrison–Woodbury posterior identities under positive-definite innovation covariance.
- `ProbabilityTheory.kalmanFilterGain_zero_of_isUnit`, `ProbabilityTheory.gaussianCondCov_linearObsJointCov_eq_zero_of_isUnit`, `ProbabilityTheory.gaussianCondMean_linearObsJointCov_of_isUnit`, `ProbabilityTheory.gaussianCondKernel_linearObsJointCov_of_isUnit`, `ProbabilityTheory.condDistrib_linearObs_noiseless_of_isUnit`, `ProbabilityTheory.linearObsContraction_mulVec`: invertible-observation collapse and posterior-covariance contraction identity.
- `ProbabilityTheory.map_kalmanSample_eq_multivariateGaussian`, `ProbabilityTheory.map_kalmanSample_condMean_eq_gaussianCondKernel`, `ProbabilityTheory.map_kalmanObsUpdate_eq_gaussianCondKernel`: prior-plus-noise posterior sampling theorems.
- `ProbabilityTheory.exists_linearObs_singular_sharpness`: rank-deficient observation example where `gaussianCondCov` remains positive semidefinite while $H C H^\top$ fails `PosDef`.

**Literature-linked results**

- *theorem, close match* — Symmetry, Schur-complement factorization, positive definiteness, and exact conditional mean and covariance formulas for linear-Gaussian observations. (35 declarations; Sorenson 1970)

**Sources**: [Bierman 1977](https://doi.org/10.1016/s0076-5392(08)x6052-7), *Factorization Methods for Discrete Sequential Estimation*; [Bain & Crisan 2008](https://doi.org/10.1007/978-0-387-76896-0), *Fundamentals of Stochastic Filtering*; [Sorenson 1970](https://doi.org/10.1109/mspec.1970.5213471), *Least-squares estimation: from Gauss to Kalman*


### Population Best Linear Prediction, Stacked Normal Equations, and Hilbert-Space Linear Innovations

`PaperLib.Probability.Filtering.LinearPredictor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Filtering/LinearPredictor.lean) · 59 public theorems · 10 definitions · 793 lines

This module develops two complementary layers of linear prediction theory for finite-dimensional random vectors and two-sided $L^2(\mu)$ observation processes:

1. **Population best linear predictors, stacked normal equations, and empirical Gram risk**: extended-real Lebesgue mean-squared prediction risk (`ProbabilityTheory.populationPredictionRisk`), population best linear predictors (`ProbabilityTheory.IsBestLinearPredictor`) with coordinatewise $L^2(\mu)$ residuals, first-order orthogonality / normal equations (`ProbabilityTheory.IsBestLinearPredictor.integral_mul_residual_eq_zero`), stacked sample data and residual matrices (`ProbabilityTheory.stackedMatrix`, `ProbabilityTheory.stackedResidualMatrix`), stacked normal equations, joint concatenated processes (`ProbabilityTheory.jointProcess`), and stacked-matrix identities for `PaperLib.Matrix.empiricalGram` (`ProbabilityTheory.smul_empiricalGram_stackedMatrix`, `ProbabilityTheory.empiricalGram_stackedMatrix`, `ProbabilityTheory.empiricalGram_const_row`, `ProbabilityTheory.dotProduct_empiricalGram_stackedMatrix_mulVec_eq_norm_sq`).
2. **Hilbert-space past-observation subspaces and linear innovations in $L^2(\mu)$**: algebraic and closed past-observation subspaces (`ProbabilityTheory.pastObservationSubmodule`, `ProbabilityTheory.closedPastObservationSubmodule`), coordinatewise orthogonal-projection best linear predictors (`ProbabilityTheory.hilbertLinearPredictorLp`) and linear innovations (`ProbabilityTheory.hilbertLinearInnovationLp`), past orthogonality, mutual uncorrelatedness across distinct integer times (`ProbabilityTheory.hilbertLinearInnovationLp_inner_ne_eq_zero`), uniqueness characterizations (`ProbabilityTheory.eq_hilbertLinearPredictorLp_of_mem_of_orthog`, `ProbabilityTheory.eq_hilbertLinearInnovationLp_of_mem_of_orthog`), and nontrivial witnesses in `Lp ℝ 2 μ`.

**Main declarations**

- `ProbabilityTheory.stackedMatrix`, `ProbabilityTheory.stackedResidualMatrix`, `ProbabilityTheory.jointProcess`.
- `ProbabilityTheory.smul_empiricalGram_stackedMatrix`, `ProbabilityTheory.empiricalGram_stackedMatrix`, `ProbabilityTheory.empiricalGram_const_row`, `ProbabilityTheory.dotProduct_empiricalGram_stackedMatrix_mulVec_eq_norm_sq`.
- `ProbabilityTheory.populationPredictionRisk`, `ProbabilityTheory.IsBestLinearPredictor`, `ProbabilityTheory.isBestLinearPredictor_iff`, `ProbabilityTheory.IsBestLinearPredictor.memLp_residual`, `ProbabilityTheory.IsBestLinearPredictor.risk_le`, `ProbabilityTheory.IsBestLinearPredictor.risk_lt_top`, `ProbabilityTheory.IsBestLinearPredictor.memLp_response`.
- `ProbabilityTheory.isBestLinearPredictor_one_of_eq`, `ProbabilityTheory.exists_isBestLinearPredictor_fin_two`, `ProbabilityTheory.exists_not_isBestLinearPredictor_fin_two`.
- `ProbabilityTheory.IsBestLinearPredictor.integral_mul_residual_eq_zero`, `ProbabilityTheory.integral_stackedMatrix_col_dotProduct_stackedResidualMatrix_col_eq_zero`, `ProbabilityTheory.integral_stackedMatrix_col_vecMul_sub_eq_zero`.
- `ProbabilityTheory.pastObservationSubmodule`, `ProbabilityTheory.closedPastObservationSubmodule`, `ProbabilityTheory.hilbertLinearPredictorLp`, `ProbabilityTheory.hilbertLinearInnovationLp`.
- `ProbabilityTheory.hilbertLinearPredictorLp_mem`, `ProbabilityTheory.hilbertLinearPredictorLp_add_innovation`, `ProbabilityTheory.hilbertLinearInnovationLp_mem_curr`, `ProbabilityTheory.hilbertLinearInnovationLp_inner_mem_eq_zero`, `ProbabilityTheory.hilbertLinearInnovationLp_inner_past_eq_zero`, `ProbabilityTheory.hilbertLinearInnovationLp_inner_ne_eq_zero`, `ProbabilityTheory.eq_hilbertLinearPredictorLp_of_mem_of_orthog`, `ProbabilityTheory.eq_hilbertLinearInnovationLp_of_mem_of_orthog`.
- `ProbabilityTheory.exists_hilbertLinearInnovationLp_ne_zero`, `ProbabilityTheory.exists_hilbertLinearInnovationLp_eq_zero`.

**Literature-linked results**

- *theorem, exact match* — Normal equations, orthogonality of Hilbert innovations across time, equivalence of Hilbert L2 projection with matrix best linear prediction, and Gramian uniqueness. (59 declarations; Gevers & Kailath 1973; Sorenson 1970)

**Sources**: [Bierman 1977](https://doi.org/10.1016/s0076-5392(08)x6052-7), *Factorization Methods for Discrete Sequential Estimation*; [Kallenberg 2002](https://doi.org/10.1007/978-1-4757-4015-8), *Foundations of Modern Probability*; [Gevers & Kailath 1973](https://doi.org/10.1109/tac.1973.1100419), *An innovations approach to least-squares estimation--Part VI: Discrete-time innovations representations and recursive estimation*; [Sorenson 1970](https://doi.org/10.1109/mspec.1970.5213471), *Least-squares estimation: from Gauss to Kalman*


### Mixture-Perturbed Central Limit Theorem Stability and Particle Non-Vacuity Witnesses

`PaperLib.Probability.Filtering.MixtureCLT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Filtering/MixtureCLT.lean) · 6 public theorems · 0 definitions · 634 lines

This module proves weak-CLT stability under sub-$\sqrt{S}$ repeated-draw mixture perturbations (including $r(S) = \lceil S^\alpha \rceil$ for $0 < \alpha < 1/2$, allowing zero asymptotic variance $v = 0$), together with non-vacuity and sharpness witnesses for the multinomial Feynman–Kac particle CLT and controlled-repetition mixtures under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.tendstoInDistribution_sqrt_mul_mixture_sub`, `ProbabilityTheory.tendsto_probabilityMeasure_sqrt_mul_mixture_sub`: weak-CLT stability under general sub-$\sqrt{S}$ contamination $r(S) / \sqrt{S - r(S)} \to 0$ (including zero variance $v = 0$).
- `ProbabilityTheory.tendstoInDistribution_sqrt_mul_ceil_rpow_mixture_sub`, `ProbabilityTheory.tendsto_probabilityMeasure_sqrt_mul_ceil_rpow_mixture_sub`: specialization to controlled-repetition power-law contamination $r(S) = \lceil S^\alpha \rceil$ for $0 < \alpha < 1/2$.
- `ProbabilityTheory.exists_pos_feynmanKacWeightedAsympVar_bool`: non-degenerate two-state Feynman–Kac witness with strictly positive asymptotic variances `feynmanKacAsympVar` and `feynmanKacWeightedAsympVar`.
- `ProbabilityTheory.not_tendsto_probabilityMeasure_sqrt_mul_ceil_half_mixture`: sharpness counterexample showing failure of convergence at the critical exponent $\alpha = 1/2$.

**Literature-linked results**

- *theorem, close match* — Distributional convergence of rescaled Feynman-Kac particle errors under deterministic and ceiling-power sample sizes, together with non-convergence counterexamples at critical exponent. (6 declarations; Chopin 2004)

**Sources**: [Del Moral 2004](https://doi.org/10.1007/978-1-4684-9393-1), *Feynman-Kac Formulae*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Chopin 2004](https://doi.org/10.1214/009053604000000698), *Central limit theorem for sequential Monte Carlo methods and its application to Bayesian inference*


### Multilevel Feynman–Kac Interacting Particle Systems and Exact Unbiasedness

`PaperLib.Probability.Filtering.MultilevelParticle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Filtering/MultilevelParticle.lean) · 51 public theorems · 12 definitions · 1,144 lines

Flags: 2 formalization caveats

Universe-polymorphic discrete-time Feynman–Kac interacting particle systems with variable population sizes $(N_p)_{p \in \mathbb{N}}$, selection-mutation transition kernels with fallback under empirical extinction, empirical particle flows, backward potential operators, empirical product-measure $L^2$ orthogonality, and exact martingale unbiasedness for nonnegative bounded potentials under standard Lean axioms.

**Main declarations**

- Selection-mutation kernels: `ProbabilityTheory.measureEval_empiricalFiniteMeasure`, `ProbabilityTheory.boltzmannGibbs_empiricalFiniteMeasure_of_pos`, `ProbabilityTheory.feynmanKacParticleStepOne`, `ProbabilityTheory.feynmanKacParticleStepKernel`.
- Multilevel trajectory space & law: `ProbabilityTheory.FeynmanKacParticleTraj`, `ProbabilityTheory.feynmanKacParticleZeroEquiv`, `ProbabilityTheory.feynmanKacParticleSnocEquiv`, `ProbabilityTheory.feynmanKacParticlePrefix`, `ProbabilityTheory.feynmanKacParticleMeasure`, `ProbabilityTheory.isProbabilityMeasure_feynmanKacParticleMeasure`, `ProbabilityTheory.measurePreserving_feynmanKacParticlePrefix`, `ProbabilityTheory.integral_feynmanKacParticleMeasure_succ`.
- Empirical estimators & backward potential operator: `ProbabilityTheory.feynmanKacParticleEmpMeasure`, `ProbabilityTheory.feynmanKacParticleUnnorm`, `ProbabilityTheory.isBoundedMeasurable_feynmanKacParticleUnnorm`, `ProbabilityTheory.feynmanKacBackwardPotentialOp`, `ProbabilityTheory.measureEval_feynmanKacBackwardPotentialOp_zero`, `ProbabilityTheory.measureEval_unnormFlow_feynmanKacBackwardPotentialOp`.
- Empirical product $L^2$ bound & exact unbiasedness: `ProbabilityTheory.integral_empiricalFiniteMeasure_pi`, `ProbabilityTheory.integral_sq_empiricalFiniteMeasure_sub_pi_le`, `ProbabilityTheory.integral_feynmanKacParticleUnnorm_eq`.

**Literature-linked results**

- *theorem, close match* — Martingale increment telescoping of unnormalized particle estimators across generations and measurability/unbiasedness identities. (51 declarations; Jasra, Kamatani, Law & Zhou 2017)

**Sources**: [Del Moral 2004](https://doi.org/10.1007/978-1-4684-9393-1), *Feynman-Kac Formulae*; [Bain & Crisan 2008](https://doi.org/10.1007/978-0-387-76896-0), *Fundamentals of Stochastic Filtering*; [Jasra, Kamatani, Law & Zhou 2017](https://doi.org/10.1137/17m1111553), *Multilevel Particle Filters*


### Non-Asymptotic Mean-Square Error Bounds for Multilevel Particle Systems

`PaperLib.Probability.Filtering.MultilevelParticleBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Filtering/MultilevelParticleBounds.lean) · 7 public theorems · 0 definitions · 753 lines

Cérou–Del Moral–Guyader and Del Moral–Jasra–Law–Zhou non-asymptotic $L^2$ error bounds for the variable-sample-size Feynman–Kac interacting particle systems defined in `PaperLib.Probability.Filtering.MultilevelParticle`, covering orthogonal martingale variance decomposition, discrete Grönwall normalizing-constant second-moment bounds, uniform mixing root-mean-square error bounds, and exponential sharpness witnesses on `Bool` at unit sample size under standard Lean axioms.

**Main declarations**

- Orthogonal martingale $L^2$ variance bounds: `ProbabilityTheory.integral_sq_feynmanKacParticleUnnorm_sub_le_sum`, `ProbabilityTheory.integral_sq_feynmanKacParticleUnnorm_one_sub_le_sum`.
- Discrete Grönwall normalizing-constant and RMSE bounds: `ProbabilityTheory.integral_sq_feynmanKacParticleUnnorm_one_le`, `ProbabilityTheory.rmse_feynmanKacParticleUnnorm_le`.
- Uniform mixing specialization and unit-sample sharpness: `ProbabilityTheory.rmse_feynmanKacParticleUnnorm_le_of_uniformMixing`, `ProbabilityTheory.integral_sq_feynmanKacParticleUnnorm_bernoulli_eq`, `ProbabilityTheory.exists_regular_uniform_particle_rmse_bool`.

**Literature-linked results**

- *theorem, close match* — Generational L2 variance bounds, root-mean-square error O(N^{-1/2}) estimates under uniform mixing, and exact Bernoulli variance witnesses. (7 declarations; Jasra, Kamatani, Law & Zhou 2017; Del Moral & Guionnet 2001)

**Sources**: [Del Moral 2004](https://doi.org/10.1007/978-1-4684-9393-1), *Feynman-Kac Formulae*; [Bain & Crisan 2008](https://doi.org/10.1007/978-0-387-76896-0), *Fundamentals of Stochastic Filtering*; [Jasra, Kamatani, Law & Zhou 2017](https://doi.org/10.1137/17m1111553), *Multilevel Particle Filters*; [Del Moral & Guionnet 2001](https://doi.org/10.1016/s0246-0203(00)01064-5), *On the stability of interacting processes with applications to filtering and genetic algorithms*


### Multinomial Feynman–Kac Particle Central Limit Theorem

`PaperLib.Probability.Filtering.ParticleCLT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Filtering/ParticleCLT.lean) · 21 public theorems · 8 definitions · 1,308 lines

This module proves Del Moral's central limit theorem for sequential multinomial Feynman–Kac particle empirical prediction measures $\eta_t^S$, Boltzmann–Gibbs updated empirical measures $\widehat{\eta}_t^S = \Psi_{G_t}(\eta_t^S)$, and terminal importance-reweighted empirical measures $\Psi_g(\eta_t^S)$ under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.feynmanKacPredTestFun`: backward-propagated centered observable $h_i^{(t)}(x) = \frac{G_{i,t}(x)}{\eta_i(G_{i,t})}(P_{i,t} h(x) - \eta_t(h))$.
- `ProbabilityTheory.feynmanKacAsympVar`, `ProbabilityTheory.feynmanKacAsympVarNN`, `ProbabilityTheory.feynmanKacReweightedAsympVar`, `ProbabilityTheory.feynmanKacReweightedAsympVarNN`, `ProbabilityTheory.feynmanKacWeightedAsympVar`, `ProbabilityTheory.feynmanKacWeightedAsympVarNN`: Del Moral's generational asymptotic variances for prediction, general terminal Boltzmann–Gibbs reweighting, and model-updated empirical measures.
- `ProbabilityTheory.tendstoInDistribution_sqrt_mul_measureEval_feynmanKacParticleEmpirical_sub`: multinomial Feynman–Kac particle prediction CLT in `TendstoInDistribution` and `ProbabilityMeasure ℝ` weak-convergence forms.
- `ProbabilityTheory.tendstoInDistribution_sqrt_mul_measureEval_feynmanKacParticleWeighted_sub`: Boltzmann–Gibbs terminal-reweighted and model-updated particle CLTs in both forms.

**Literature-linked results**

- *theorem, exact match* — Central limit theorems for empirical, updated, and self-normalized Feynman-Kac particle approximations with explicit multi-generation asymptotic variance. (20 declarations; Chopin 2004; Del Moral & Guionnet 2001)

**Sources**: [Del Moral 2004](https://doi.org/10.1007/978-1-4684-9393-1), *Feynman-Kac Formulae*; [Bain & Crisan 2008](https://doi.org/10.1007/978-0-387-76896-0), *Fundamentals of Stochastic Filtering*; [Chopin 2004](https://doi.org/10.1214/009053604000000698), *Central limit theorem for sequential Monte Carlo methods and its application to Bayesian inference*; [Del Moral & Guionnet 2001](https://doi.org/10.1016/s0246-0203(00)01064-5), *On the stability of interacting processes with applications to filtering and genetic algorithms*


### Multinomial Feynman–Kac Particle $L^2$ Convergence and Uniform Mixing Error Bounds

`PaperLib.Probability.Filtering.ParticleConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Filtering/ParticleConvergence.lean) · 15 public theorems · 1 definitions · 1,498 lines

Local sampling $L^2$ martingale variance, uniform-in-horizon $O(S^{-1})$ $L^2$ error bounds under $m$-step mixing, and unconditional $L^2$ and in-probability laws of large numbers for multinomial Feynman–Kac particle filters.

**Main declarations**

- `ProbabilityTheory.feynmanKacParticleDiff`: centered single-particle martingale difference $h(\xi_i^{(j)}(\omega)) - \widehat{\eta}_i^S(\omega)(h)$.
- `ProbabilityTheory.integral_sq_feynmanKacParticleLocalError`: exact $L^2$ local-sampling variance identity $\mathbb{E}[((\eta_i^S - \widehat{\eta}_i^S)(h))^2] = S^{-1}\mathbb{E}[\widehat{\eta}_i^S((h - \widehat{\eta}_i^S(h))^2)] \le \mathrm{osc}(h)^2 / (4S)$.
- `ProbabilityTheory.integral_sq_measureEval_sub_feynmanKacFlow_le_uniform`: uniform $O(S^{-1})$ $L^2$ error bound under `IsUniformMixing` and `HasUniformPotentialRatio`.
- `ProbabilityTheory.tendsto_integral_sq_measureEval_feynmanKacParticleEmpirical`, `ProbabilityTheory.tendsto_measureReal_abs_measureEval_feynmanKacParticleEmpirical_sub_ge`, `ProbabilityTheory.tendsto_integral_sq_measureEval_feynmanKacParticleWeighted`, `ProbabilityTheory.tendsto_measureReal_abs_measureEval_feynmanKacParticleWeighted_sub_ge`: unconditional $L^2$ and in-probability laws of large numbers under `IsRegularFeynmanKac`.

**Literature-linked results**

- *theorem, exact match* — Conditional centering, L2 propagation-of-chaos error recursion, and almost sure / in-probability convergence of Feynman-Kac empirical measures. (15 declarations; Del Moral & Guionnet 2001; Le Gland & Oudjane 2004)

**Sources**: [Del Moral 2004](https://doi.org/10.1007/978-1-4684-9393-1), *Feynman-Kac Formulae*; [Bain & Crisan 2008](https://doi.org/10.1007/978-0-387-76896-0), *Fundamentals of Stochastic Filtering*; [Del Moral & Guionnet 2001](https://doi.org/10.1016/s0246-0203(00)01064-5), *On the stability of interacting processes with applications to filtering and genetic algorithms*; [Le Gland & Oudjane 2004](https://doi.org/10.1214/aoap/1075828050), *Stability and uniform approximation of nonlinear filters using the Hilbert metric and application to particle filters*


### Sequential Multinomial Feynman–Kac Particle Trajectory Model and Genealogical Laws

`PaperLib.Probability.Filtering.ParticleModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Filtering/ParticleModel.lean) · 26 public theorems · 15 definitions · 1,034 lines

Flags: 1 formalization caveat

This module constructs the canonical sequential trajectory probability space and Ionescu–Tulcea probability law for an $S$-particle multinomial Feynman–Kac particle system over measurable state spaces $(E_t)_{t \in \mathbb{N}}$ under standard Lean axioms, together with its empirical prediction measures, Boltzmann–Gibbs updated measures, sequential and generation filtrations, and conditional parent-selection and transition expectations.

**Main declarations**

- `ProbabilityTheory.FeynmanKacParticleSpace`: canonical sequential trajectory space for an $S$-particle multinomial Feynman–Kac system.
- `ProbabilityTheory.feynmanKacParticle`, `ProbabilityTheory.feynmanKacParentIndex`: state $\xi_t^{(j)}(\omega) \in E_t$ and parent index $I_t^{(j)}(\omega) \in \mathrm{Fin}\,S$.
- `ProbabilityTheory.feynmanKacParticleLaw`, `ProbabilityTheory.isProbabilityMeasure_feynmanKacParticleLaw`: Ionescu–Tulcea trajectory law and probability-measure instance under `IsRegularFeynmanKac`.
- `ProbabilityTheory.feynmanKacParticleEmpirical`, `ProbabilityTheory.feynmanKacParticleWeighted`: prediction empirical measure $\eta_t^S$ and updated weighted measure $\widehat{\eta}_t^S = \Psi_{G_t}(\eta_t^S)$.
- `ProbabilityTheory.feynmanKacParticleFiltration`, `ProbabilityTheory.feynmanKacGenerationFiltration`: sequential step filtration and generation filtration.
- `ProbabilityTheory.condExp_indicator_feynmanKacParentIndex_ae_eq`, `ProbabilityTheory.condExp_feynmanKacParticle_succ_ae_eq`, `ProbabilityTheory.condExp_measureEval_feynmanKacParticleEmpirical_succ_ae_eq`: conditional genealogical parent-selection and one-step Feynman–Kac transition laws.

**Literature-linked results**

- *theorem, exact match* — Conditional independence of particles given the current generation, Markov kernel regularity, and adaptedness of empirical Feynman-Kac functionals. (26 declarations; Del Moral & Guionnet 2001; Chopin 2004)

**Sources**: [Del Moral 2004](https://doi.org/10.1007/978-1-4684-9393-1), *Feynman-Kac Formulae*; [Bain & Crisan 2008](https://doi.org/10.1007/978-0-387-76896-0), *Fundamentals of Stochastic Filtering*; [Del Moral & Guionnet 2001](https://doi.org/10.1016/s0246-0203(00)01064-5), *On the stability of interacting processes with applications to filtering and genetic algorithms*; [Chopin 2004](https://doi.org/10.1214/009053604000000698), *Central limit theorem for sequential Monte Carlo methods and its application to Bayesian inference*


### Hilbert Projective Metric, Mixing Kernels, and Birkhoff Contraction

`PaperLib.Probability.Filtering.ProjectiveContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Filtering/ProjectiveContraction.lean) · 34 public theorems · 5 definitions · 1,288 lines

Flags: 1 formalization caveat

Comparability of nonnegative measures, Hilbert's projective pseudometric on nonnegative measures (`ProbabilityTheory.hilbertProjEDist` and `ProbabilityTheory.hilbertProjDist`), Le Gland–Oudjane's total-variation comparison inequalities and one-step mixing-kernel bounds (`ProbabilityTheory.IsProjectiveMixingKernel`), Birkhoff's projective contraction theorem for Markov kernels via cone decomposition (`TauCeti.log_birkhoff_cross_ratio_le`), projective invariance under the Boltzmann–Gibbs transformation (`ProbabilityTheory.boltzmannGibbs`), and Bayes filter update contraction.

**Main declarations**

- **Comparability and Hilbert projective pseudometric**: `ProbabilityTheory.ComparableMeasures`, `ProbabilityTheory.comparableMeasures_def`, `ProbabilityTheory.comparableMeasures_iff`, `ProbabilityTheory.comparableMeasures_refl`, `ProbabilityTheory.ComparableMeasures.symm`, `ProbabilityTheory.ComparableMeasures.trans`, `ProbabilityTheory.comparableMeasures_smul_left`, `ProbabilityTheory.comparableMeasures_smul_right`, `ProbabilityTheory.hilbertProjEDist`, `ProbabilityTheory.hilbertProjDist`, `ProbabilityTheory.hilbertProjEDist_def`, `ProbabilityTheory.hilbertProjDist_def`, `ProbabilityTheory.hilbertProjDist_nonneg`, `ProbabilityTheory.hilbertProjDist_le_of_bounds`, `ProbabilityTheory.hilbertProjDist_self`, `ProbabilityTheory.hilbertProjDist_comm`, `ProbabilityTheory.hilbertProjDist_smul_left`, `ProbabilityTheory.hilbertProjDist_smul_right`, `ProbabilityTheory.hilbertProjDist_triangle`.
- **Total-variation comparison and projective mixing kernels**: `ProbabilityTheory.probTvDist_le_tanh_quarter_hilbertProjDist`, `ProbabilityTheory.tvDist_le_two_mul_tanh_quarter_hilbertProjDist`, `ProbabilityTheory.tvDist_le_two_div_log_three_mul_hilbertProjDist`, `ProbabilityTheory.probTvDist_le_one_div_log_three_mul_hilbertProjDist`, `ProbabilityTheory.IsProjectiveMixingKernel`, `ProbabilityTheory.isProjectiveMixingKernel_def`, `ProbabilityTheory.isProjectiveMixingKernel_iff`, `ProbabilityTheory.IsProjectiveMixingKernel.comparableMeasures_bind`, `ProbabilityTheory.IsProjectiveMixingKernel.hilbertProjDist_bind_le_four_mul_log_inv`, `ProbabilityTheory.IsProjectiveMixingKernel.hilbertProjDist_bind_le_inv_sq_mul_tvDist`, and the non-probability finite-measure sharpness counterexamples `ProbabilityTheory.not_tvDist_le_hilbertProjDist_two_smul` and `ProbabilityTheory.exists_mixing_not_hilbertProjDist_bind_le_inv_sq_mul_tvDist`.
- **Birkhoff contraction and Boltzmann–Gibbs update stability**: `ProbabilityTheory.IsProjectiveMixingKernel.hilbertProjDist_bind_le`, `ProbabilityTheory.hilbertProjDist_boltzmannGibbs_eq`, `ProbabilityTheory.hilbertProjDist_boltzmannGibbs_le`, `ProbabilityTheory.IsProjectiveMixingKernel.hilbertProjDist_boltzmannGibbs_bind_le_sharp`, `ProbabilityTheory.IsProjectiveMixingKernel.hilbertProjDist_boltzmannGibbs_bind_le`, `ProbabilityTheory.IsProjectiveMixingKernel.comparableMeasures_boltzmannGibbs_bind`, `ProbabilityTheory.IsProjectiveMixingKernel.hilbertProjDist_boltzmannGibbs_bind_le_of_prob`.

**Literature-linked results**

- *theorem, exact match* — Scale invariance, triangle inequality, total-variation comparison, invariance under positive potential multiplication, and Birkhoff hyperbolic-tangent contraction. (34 declarations; Le Gland & Oudjane 2004)

**Sources**: [Del Moral 2004](https://doi.org/10.1007/978-1-4684-9393-1), *Feynman-Kac Formulae*; [Bain & Crisan 2008](https://doi.org/10.1007/978-0-387-76896-0), *Fundamentals of Stochastic Filtering*; [Le Gland & Oudjane 2004](https://doi.org/10.1214/aoap/1075828050), *Stability and uniform approximation of nonlinear filters using the Hilbert metric and application to particle filters*


### Affine Kalman Filtering, Rauch–Tung–Striebel Smoothing, and Variational Optimality

`PaperLib.Probability.Filtering.RauchTungStriebel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Filtering/RauchTungStriebel.lean) · 32 public theorems · 7 definitions · 1,060 lines

Finite-horizon affine-Gaussian state-space filtering and smoothing on canonical `EuclideanSpace` and `Matrix` carriers:

1. **Forward Affine Kalman Filter (`affineKalmanFilterForward`)**: two-stage prediction and measurement update over `Fin (n + 1)` time steps, with strict positive definiteness of all predicted and updated error covariances (`posDef_affineKalmanFilterForward_pPred`, `posDef_affineKalmanFilterForward_pUpd`).
2. **Backward Rauch–Tung–Striebel (RTS) Smoother (`rtsSmootherGain`, `rtsSmootherBackward`, `rtsSmoother`)**: backward smoother recursion, Joseph-like positive semidefiniteness decomposition, and strict positive definiteness of smoothed error covariances (`posDef_rtsSmoother_pSmooth`).
3. **Variational Optimality (`linearGaussianTrajNegLogPost`, `rtsSmoother_eq_unique_minimizer`)**: exact Bellman–Riccati completion-of-squares decomposition of the trajectory negative log-posterior showing that `rtsSmoother` produces the unique global MAP trajectory minimizer.
4. **Sequential vs. Stacked Measurement Update (`sequential_kalman_update_eq_stacked`)**: information-form mean update identity and exact equivalence between sequential Kalman updates for `(H₁, R₁, y₁)` followed by `(H₂, R₂, y₂)` and the single stacked update for `Sum.elim H₁ H₂` with block-diagonal covariance `Matrix.fromBlocks R₁ 0 0 R₂`.
5. **Non-Degenerate `Fin 2` Positive and Negative Sharpness Benchmarks**.

**Main declarations**

- `ProbabilityTheory.affineKalmanFilterForward`, `ProbabilityTheory.posDef_affineKalmanFilterForward_pPred`, `ProbabilityTheory.posDef_affineKalmanFilterForward_pUpd`.
- `ProbabilityTheory.rtsSmootherGain`, `ProbabilityTheory.rtsSmootherBackward`, `ProbabilityTheory.rtsSmoother`, `ProbabilityTheory.rtsSmootherBackward_snd_eq_joseph`, `ProbabilityTheory.posDef_rtsSmootherBackward_pSmooth`, `ProbabilityTheory.posDef_rtsSmoother_pSmooth`.
- `ProbabilityTheory.linearGaussianTrajNegLogPost`, `ProbabilityTheory.linearGaussianMargNegLogLik`, `ProbabilityTheory.linearGaussianTrajNegLogPost_eq_const_add_sum_sq`, `ProbabilityTheory.linearGaussianTrajNegLogPost_rtsSmoother_eq_margNegLogLik`, `ProbabilityTheory.linearGaussianTrajNegLogPost_rtsSmoother_le`, `ProbabilityTheory.linearGaussianTrajNegLogPost_rtsSmoother_lt`, `ProbabilityTheory.rtsSmoother_eq_unique_minimizer`, `ProbabilityTheory.existsUnique_minimizer_linearGaussianTrajNegLogPost`.
- `ProbabilityTheory.inv_kalmanMeasUpdateCov_toEuclideanLin_kalmanUpdatedMean`, `ProbabilityTheory.sequential_kalman_update_eq_stacked`.
- `ProbabilityTheory.exists_rts_smoother_variational_fin_two`, `ProbabilityTheory.exists_not_posDef_rtsSmoother_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Exact equivalence between the backward Rauch-Tung-Striebel recursion and global minimization of the joint linear-Gaussian trajectory quadratic objective. (32 declarations; Rauch, Tung & Striebel 1965)

**Sources**: [Bierman 1977](https://doi.org/10.1016/s0076-5392(08)x6052-7), *Factorization Methods for Discrete Sequential Estimation*; [Bain & Crisan 2008](https://doi.org/10.1007/978-0-387-76896-0), *Fundamentals of Stochastic Filtering*; [Rauch, Tung & Striebel 1965](https://doi.org/10.2514/3.3166), *Maximum likelihood estimates of linear dynamic systems*


### Square-Root-Free Thornton–Bierman UD Covariance Updates

`PaperLib.Probability.Filtering.ThorntonBierman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Filtering/ThorntonBierman.lean) · 55 public theorems · 9 definitions · 969 lines

Square-root-free $U D U^\top$ covariance factorization algorithms for discrete-time linear state-space filtering: Thornton's backward modified weighted Gram–Schmidt (MWGS) time update and Bierman's forward scalar measurement update. Both recursions use only rational field arithmetic, preserve upper unitriangularity (`Matrix.IsUpperUnitriangular`) over arbitrary fields, preserve strict diagonal positivity over linearly ordered fields, and bridge directly to `ProbabilityTheory.kalmanTimeUpdateCov`, `ProbabilityTheory.kalmanInnovCov`, `ProbabilityTheory.kalmanFilterGain`, and `ProbabilityTheory.kalmanMeasUpdateCov`.

**Main declarations**

- `ProbabilityTheory.borderUpperRight`, `ProbabilityTheory.thorntonPivotScalar`, `ProbabilityTheory.thorntonOffDiagCol`, `ProbabilityTheory.thorntonDeflate`, `ProbabilityTheory.thorntonMWGS`, `ProbabilityTheory.thorntonTimeUpdateGen`, `ProbabilityTheory.thorntonTimeUpdateWeights`: bordered upper-triangular matrix, Thornton's backward MWGS UD recursion, and stacked time-update pre-array.
- `ProbabilityTheory.eq_of_isUpperUnitriangular_mul_diagonal_mul_transpose_eq`, `ProbabilityTheory.posDef_mul_diagonal_mul_transpose_iff`, `ProbabilityTheory.thorntonMWGS_mul_diagonal_mul_transpose`, `ProbabilityTheory.thorntonMWGS_pos_and_eq_of_dotProduct_mulVec_pos`: global uniqueness, `PosDef` characterization, exact weighted Gram reconstruction, and ordered-field positivity.
- `ProbabilityTheory.biermanCarry`, `ProbabilityTheory.biermanScalarUpdate`, `ProbabilityTheory.isUpperUnitriangular_biermanScalarUpdate`, `ProbabilityTheory.biermanScalarUpdate_gain_eq`, `ProbabilityTheory.biermanScalarUpdate_mul_diagonal_mul_transpose`, `ProbabilityTheory.biermanScalarUpdate_diag_pos`: Bierman forward carry, scalar UD update, unipotent triangularity, rank-one covariance identity, and strict positivity preservation.
- `ProbabilityTheory.thorntonMWGS_kalmanTimeUpdateCov`, `ProbabilityTheory.biermanScalarUpdate_kalmanMeasUpdateCov`, `ProbabilityTheory.biermanScalarUpdate_kalmanMeasUpdateCov_fin_one`, `ProbabilityTheory.thorntonBierman_coupled_two_state_example`: bridges to `kalmanTimeUpdateCov`, `kalmanInnovCov`, `kalmanFilterGain`, `kalmanMeasUpdateCov`, and coupled two-state example.

**Literature-linked results**

- *theorem, exact match* — Exact algebraic equivalence of Thornton's MWGS time update and Bierman's scalar measurement update with the full-matrix Kalman covariance recursion, preserving positive diagonal entries. (55 declarations; Thornton & Bierman 1978; Bierman 1974)

**Sources**: [Bierman 1977](https://doi.org/10.1016/s0076-5392(08)x6052-7), *Factorization Methods for Discrete Sequential Estimation*; [Bain & Crisan 2008](https://doi.org/10.1007/978-0-387-76896-0), *Fundamentals of Stochastic Filtering*; [Thornton & Bierman 1978](https://doi.org/10.1109/tac.1978.1101863), *Filtering and error analysis via the UDU-transpose covariance factorization*; [Bierman 1974](https://doi.org/10.1016/0005-1098(74)90020-x), *Sequential square root filtering and smoothing of discrete linear systems*


### Scaled Unscented Transform and Sigma-Point Moment Propagation

`PaperLib.Probability.Filtering.UnscentedTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Filtering/UnscentedTransform.lean) · 80 public theorems · 15 definitions · 972 lines

Julier and Uhlmann's scaled unscented transform (UT) propagates a mean vector `m : ι → ℝ` and square-root covariance factor `L : Matrix ι ι ℝ` (`L * Lᵀ = P`) through an arbitrary map `f : (ι → ℝ) → (κ → ℝ)` via `(2 * Fintype.card ι + 1)` symmetric sigma points indexed by `UTIdx ι = Option (ι ⊕ ι)`. This module develops:

1. **Scaled unscented parameters and weights**: composite shift `utLambda`, radial spread `utSpread`, central weights `utMeanWeight0` and `utCovWeight0`, off-center weight `utSideWeight`, positivity criteria, and the `α = 1 / 1000, κ = 3 - M` specialization.
2. **Sigma-point indexing, points, and column matrices**: `UTIdx`, explicit `Fin (2 * M + 1)` bijection `utIdxFinEquiv`, indexed weights `utMeanWeight` and `utCovWeight`, sigma points `utSigmaPoint` and `utSigmaPointFin`, and directional matrices `utPosMatrix` and `utNegMatrix` with outer-product decompositions `utPosMatrix_eq_sum_vecMulVec` and `utNegMatrix_eq_sum_vecMulVec`.
3. **Propagated moments, affine exactness, and Gaussian bridges**: `utMean` and `utCov`, three-part and `Fin (2 * M + 1)` sum decompositions, weight-sum identities, exactness on `id` and all affine maps `x ↦ B *ᵥ x + d`, symmetry and positive semidefiniteness under `0 ≤ utCovWeight0` and `0 ≤ card + lam`, and bridges to `TauCeti.cholesky`, `CFC.sqrt`, and affine pushforwards of `ProbabilityTheory.multivariateGaussian` (`TauCeti.covMatrix`).
4. **Block-diagonal square-root localization and sharpness witnesses**: transpose-product and `PosSemidef`/`PosDef` characterizations for `Matrix.blockDiagonal'`, single-block sigma-point localization (`utSigmaPoint_blockDiagonal'_inl_ne`, `utSigmaPoint_blockDiagonal'_inr_ne`), a nonlinear positive-definite `Fin 2` witness, and a sharpness counterexample when `utCovWeight0 < 0`.

**Main declarations**

- `ProbabilityTheory.utLambda`, `ProbabilityTheory.utSpread`, `ProbabilityTheory.utMeanWeight0`, `ProbabilityTheory.utCovWeight0`, `ProbabilityTheory.utSideWeight`: scaled UT parameters and scalar weights.
- `ProbabilityTheory.UTIdx`, `ProbabilityTheory.utIdxFinEquiv`, `ProbabilityTheory.utMeanWeight`, `ProbabilityTheory.utCovWeight`, `ProbabilityTheory.utSigmaPoint`, `ProbabilityTheory.utSigmaPointFin`, `ProbabilityTheory.utPosMatrix`, `ProbabilityTheory.utNegMatrix`: sigma-point index set, `Fin (2 * M + 1)` equivalence, weights, sigma points, and positive/negative column matrices.
- `ProbabilityTheory.utMean`, `ProbabilityTheory.utCov`, `ProbabilityTheory.utMean_eq_three_parts`, `ProbabilityTheory.utCov_eq_three_parts`, `ProbabilityTheory.utMean_id`, `ProbabilityTheory.utCov_id`, `ProbabilityTheory.utMean_affine`, `ProbabilityTheory.utCov_affine`, `ProbabilityTheory.isSymm_utCov`, `ProbabilityTheory.posSemidef_utCov`: propagated unscented moments, exactness on affine maps, symmetry, and positive semidefiniteness.
- `ProbabilityTheory.toLp_utMean_affine_eq_integral_map_multivariateGaussian`, `ProbabilityTheory.utCov_cfcSqrt_affine_eq_covMatrix_map_multivariateGaussian`, `ProbabilityTheory.utCov_cholesky_affine_eq_covMatrix_map_multivariateGaussian`: bridges to `CFC.sqrt`, `TauCeti.cholesky`, Bochner expectation, and `TauCeti.covMatrix` of affine Gaussian pushforwards.
- `ProbabilityTheory.utBlockDiagonal_mul_transpose`, `ProbabilityTheory.posSemidef_utBlockDiagonal_iff`, `ProbabilityTheory.posDef_utBlockDiagonal_iff`, `ProbabilityTheory.utSigmaPoint_blockDiagonal'_inl_ne`, `ProbabilityTheory.utSigmaPoint_blockDiagonal'_inr_ne`, `ProbabilityTheory.exists_not_posSemidef_utCov_of_neg_weight0`, `ProbabilityTheory.exists_posDef_utCov_fin_two`: block-diagonal square-root localization and nontrivial positive/negative witnesses.

**Literature-linked results**

- *theorem, close match* — Weight normalization, exactness of the unscented transform on affine maps and quadratic forms, and positive-semidefiniteness criteria for unscented covariances. (80 declarations; Mariani & Ghisi 2007; Moireau & Chapelle 2010)

**Sources**: [Bain & Crisan 2008](https://doi.org/10.1007/978-0-387-76896-0), *Fundamentals of Stochastic Filtering*; [Bierman 1977](https://doi.org/10.1016/s0076-5392(08)x6052-7), *Factorization Methods for Discrete Sequential Estimation*; [Mariani & Ghisi 2007](https://doi.org/10.1007/s11071-006-9118-9), *Unscented Kalman filtering for nonlinear structural dynamics*; [Moireau & Chapelle 2010](https://doi.org/10.1051/cocv/2010006), *Reduced-order Unscented Kalman Filtering with application to parameter identification in large-dimensional systems*


### Wonham Drift Filter for Finite-State Signals in Brownian Noise

`PaperLib.Probability.Filtering.WonhamDrift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Filtering/WonhamDrift.lean) · 55 public theorems · 8 definitions · 1,485 lines

This module formalizes the Bayesian filtering theory (Wonham filter) for observing a discrete finite-state signal $X$ corrupted by additive Brownian noise $\xi_t = \sigma X t + B_t$, together with measure-change expectations, Gaussian cumulative-distribution formulas on intervals, Markov sufficiency of $\xi_T$ over the path history $\{\xi_s\}_{0 \le s \le T}$, long-time posterior consistency, unimodality of interior posterior shares, and the deterministic time-dependent information-rate extension.

**Main declarations**

- **Algebraic Wonham filter and symmetries**:
- `ProbabilityTheory.wonhamWeight`, `ProbabilityTheory.wonhamDenom`, `ProbabilityTheory.wonhamPosterior`, `ProbabilityTheory.wonhamThreshold`
- `ProbabilityTheory.gaussianPDFReal_drift_eq_mul_wonhamWeight`, `ProbabilityTheory.wonhamPosterior_eq_of_gaussianPDFReal`
- `ProbabilityTheory.wonhamPosterior_add_const`, `ProbabilityTheory.wonhamPosterior_mul_const`
- `ProbabilityTheory.wonhamThreshold_symm`, `ProbabilityTheory.wonhamPosterior_lt_iff_of_lt`, `ProbabilityTheory.wonhamPosterior_lt_iff_of_gt`
- **Signal-plus-noise process, measure change, and Bayes optimality**: `ProbabilityTheory.driftSignalProcess`, `ProbabilityTheory.map_driftSignalProcess`, `ProbabilityTheory.probReal_driftSignalProcess_eq_sum`, `ProbabilityTheory.probReal_driftSignalProcess_eq_integral_wonhamDenom`, `ProbabilityTheory.integral_comp_driftSignalProcess_eq_integral_wonhamDenom`, `ProbabilityTheory.probReal_Ioo_driftSignalProcess`, `ProbabilityTheory.probReal_Iio_driftSignalProcess`, `ProbabilityTheory.probReal_Ioi_driftSignalProcess`, `ProbabilityTheory.condExp_indicator_eq_wonhamPosterior`, `ProbabilityTheory.condExp_indicator_eq_wonhamPosterior_history`.
- **Long-time consistency, monotonicity, and unimodality**: `ProbabilityTheory.ae_tendsto_driftSignalProcess_div`, `ProbabilityTheory.ae_tendsto_wonhamPosterior_self`, `ProbabilityTheory.hasDerivAt_wonhamPosterior`, `ProbabilityTheory.strictAnti_wonhamPosterior_of_min`, `ProbabilityTheory.strictMono_wonhamPosterior_of_max`, `ProbabilityTheory.existsUnique_wonhamPosterior_criticalPoint`, `ProbabilityTheory.wonhamPosterior_le_criticalPoint`, `ProbabilityTheory.wonhamPosterior_criticalPoint_lt_one`, `ProbabilityTheory.probReal_wonhamPosterior_max_eq_zero_of_criticalPoint_lt`.
- **Time-dependent rate and domain-authentic witness**: `ProbabilityTheory.timeDepWonhamWeight`, `ProbabilityTheory.timeDepWonhamDenom`, `ProbabilityTheory.timeDepWonhamPosterior`, `ProbabilityTheory.condExp_indicator_eq_timeDepWonhamPosterior`, `ProbabilityTheory.exists_nontrivial_wonhamDrift_witness`.

**Literature-linked results**

- *theorem, exact match* — Kallianpur-Striebel Bayes formula for finite-state drift signals in Brownian noise, simplex invariance, and Itô SDE derivation of the Wonham filter. (55 declarations; Wonham 1964)

**Sources**: [Bain & Crisan 2008](https://doi.org/10.1007/978-0-387-76896-0), *Fundamentals of Stochastic Filtering*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Wonham 1964](https://doi.org/10.1137/0302028), *Some Applications of Stochastic Differential Equations to Optimal Nonlinear Filtering*


### Zakai Stochastic Partial Differential Equation and Feynman–Kac Functional

`PaperLib.Probability.Filtering.ZakaiEquation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Filtering/ZakaiEquation.lean) · 33 public theorems · 9 definitions · 788 lines

Flags: 2 formalization caveats

Measure-theoretic and stochastic-analytic foundations for nonlinear continuous-time stochastic filtering and the Zakai SPDE (Zakai 1969; Pardoux 1979; Kunita 1982; Benth, Deck, Potthoff, and Våge 1998; Janson 1997).

**Main declarations**

- `MeasureTheory.eLpNorm_toReal_integral_le`, `MeasureTheory.condExp_integral_comm_of_ae_eq`, `MeasureTheory.condExp_integral_comm`: Minkowski `L^q` inequality and `condExp` Fubini theorem.
- `ProbabilityTheory.IsPreBrownianReal.parametricWienerIntegral`, `ProbabilityTheory.aestronglyMeasurable_parametricWienerIntegral`, `ProbabilityTheory.memLp_uncurry_parametricWienerIntegral`, `ProbabilityTheory.parametricWienerIntegral_ae_eq`, `ProbabilityTheory.parametricWienerIntegral_const_ae_eq`: parametric Wiener integral.
- `ProbabilityTheory.zakaiSignalGenerator`, `ProbabilityTheory.zakaiAdjointDrift`, `ProbabilityTheory.zakaiAdjointPotential`, `ProbabilityTheory.zakaiFormalAdjoint`, `ProbabilityTheory.zakaiAdjointPotential_id_zero`, `ProbabilityTheory.IsZakaiSPDESolution`: Zakai operators and weak SPDE solutions.
- `ProbabilityTheory.toLpTimeMeasure`, `ProbabilityTheory.zakaiTimeRevIntegrand`, `ProbabilityTheory.norm_sq_toLpTimeMeasure_timeRev_eq`, `ProbabilityTheory.memLp_zakaiTimeRevIntegrand`, `ProbabilityTheory.zakaiFeynmanKac`, `ProbabilityTheory.eLpNorm_toReal_zakaiFeynmanKac_le`, `ProbabilityTheory.memLp_zakaiFeynmanKac`, `ProbabilityTheory.isZakaiSPDESolution_zero`: Zakai Feynman–Kac functional, time-reversal `L²` identity, `L^q` bounds, and zero benchmark.

**Literature-linked results**

- *theorem, exact match* — Integration-by-parts duality for the Zakai generator, L2 moment bounds on the stochastic Feynman-Kac functional, and linearity/stability properties of weak Zakai solutions. (33 declarations; Zakai 1969; Pardoux 1980)

**Sources**: [Bain & Crisan 2008](https://doi.org/10.1007/978-0-387-76896-0), *Fundamentals of Stochastic Filtering*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Zakai 1969](https://doi.org/10.1007/bf00536382), *On the optimal filtering of diffusion processes*; [Pardoux 1980](https://doi.org/10.1080/17442507908833142), *Stochastic partial differential equations and filtering of diffusion processes*


