# Monte Carlo

Area `PaperLib.Probability.MonteCarlo` of DeepMind's PaperLib: 66 modules, 2,815 public theorems, 477 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AcceptanceComplement` | 16 | Generalized Acceptance–Complement Sampling, Uniform Recycling, Box–Muller, and Inversion |
| `AdaptiveStrongLaw` | 23 | Adaptive Markov Chain Strong Law of Large Numbers |
| `AnnealedImportance` | 64 | Annealed Importance Sampling and Common Random Numbers |
| `BernoulliFactory/Basic` | 59 | Foundations of Bernoulli Factories: Interval Hölder Spaces and Bernstein Ladders |
| `BernoulliFactory/Debiasing` | 45 | Hurwitz Zeta Truncation and Coupled Hypergeometric Debiasing |
| `BernoulliFactory/HoltzNazarovPeres` | 14 | Holtz–Nazarov–Peres Smooth Bernstein Factory Theorem |
| `BlockGibbs` | 74 | Indexed Coordinate-Block Metropolis-within-Gibbs and Two-Stage Preconditioned Scans |
| `BlockMetropolis` | 44 | Partial-Coordinate Block Proposals and Block Metropolis–Hastings Kernels |
| `BoltzmannAnnealing` | 39 | Simulated Annealing and Low-Temperature Boltzmann–Gibbs Concentration |
| `BoostedAllocation` | 40 | Sample Allocation and Reuse Optimality for Second-Order Boosted Monte Carlo Estimators |
| `ControlVariate` | 60 | Affine Estimator Mixing and Control Variate Variance Reduction |
| `CovGaussianRWMH` | 22 | Covariance-Adapted Gaussian Random-Walk Metropolis–Hastings Kernels |
| `DelayedAcceptance` | 33 | Two-Stage Christen–Fox Delayed-Acceptance Markov Chain Monte Carlo |
| `DiscreteRejection/Basic` | 77 | Unbounded Geometric Retry and Terminating Radix-B Fractional Comparison |
| `DiscreteRejection/GeometricCost` | 72 | Stopped Trace Law and Wald Cost Identities for Geometric Retry Sampling |
| `DiscreteRepair` | 10 | Discrete Proposal Repair on Gaussian Partitions |
| `Ergodicity` | 36 | Spectral $L^2$ Ergodicity of Everywhere-Positive Metropolis–Hastings Kernels |
| `ExcursionImportance/Basic` | 68 | Excursion Events, Importance Mixture, and Adler–Blanchet–Liu Estimator |
| `ExcursionImportance/Gaussian` | 18 | Chebyshev Replica Efficiency and Gaussian Excursion Importance Sampling |
| `ExtendedOneLiner` | 99 | Extended One-Liner Distributions and Elementary Expression DAGs |
| `GaussianAcceptance` | 38 | Log-Scale Metropolis Acceptance, Gaussian Acceptance Moments, and Optimal Scaling |
| `HMC` | 65 | Hamiltonian Monte Carlo Kernels, MALA Equivalence, and Harmonic Witness |
| `HarrisMetropolis` | 32 | Harris Recurrence, Ergodicity, and Mixing of 1D Random-Walk Metropolis–Hastings Chains |
| `ImportanceSampling` | 60 | Importance Sampling and the Cross-Entropy Method |
| `ImportanceSamplingExt` | 38 | Importance Sampling for Unnormalized Densities |
| `KernelAutocorrelation` | 27 | Stationary Markov-Kernel Autocorrelation, Path-Law Covariance, and Spectral Representation |
| `Leapfrog/Basic` | 79 | Momentum Flip and Störmer–Verlet Leapfrog Integrator |
| `Leapfrog/Hamiltonian` | 37 | Separable Mass-Matrix Hamiltonians and Energy Conservation |
| `Leapfrog/InvolutionKernel` | 18 | Involution Metropolis Kernels and Auxiliary Marginalization |
| `LpError` | 32 | Monte Carlo $L^p$ ($p \ge 2$) Sample-Average Error Bounds and Unit-Cube Moments |
| `MarsagliaTail` | 14 | Marsaglia's Normal Tail Rejection Method |
| `MaureyApproximation` | 23 | Maurey's Empirical Method and Exact $L^2$ Monte Carlo Approximation |
| `MetropolisExtremal` | 6 | Extremal Index Zero for Heavy-Tailed 1D Random-Walk Metropolis–Hastings Chains |
| `MetropolisHastings` | 64 | Metropolis–Hastings Kernels, Accept–Reject Transitions, and Normalized Density Measures |
| `MetropolisMinorization/Doeblin` | 18 | Doeblin Minorization and Independent-Proposal Metropolis–Hastings |
| `MetropolisMinorization/LaplaceDrift` | 27 | Laplace Random-Walk Exponential Moments and Foster–Lyapunov Drift |
| `MetropolisMinorization/RandomWalk` | 29 | Uniform-Interval Random-Walk Metropolis Kernels and Small-Set Minorization |
| `Multilevel/Allocation` | 34 | Multi-Level Monte Carlo Cost, Variance, and Giles Optimal Sample Allocation |
| `Multilevel/Basic` | 60 | Multi-Level Monte Carlo Estimators, Empirical Moments, and Telescoping |
| `Multilevel/BivariatePowerSum` | 77 | Bivariate Power Sums, Sample Covariance, and Coupled Variance Factors |
| `Multilevel/Complexity` | 43 | Giles's Multilevel Monte Carlo Complexity Theorem, Lagrange Optimality, and Witnesses |
| `Multilevel/CoupledVariance` | 38 | Mixed Central Moments, Bivariate Sample Covariance Variance, and Multilevel Variance Estimation |
| `Multilevel/GeometricComplexity` | 26 | Multi-Level Monte Carlo Complexity and Three-Regime Giles Bounds |
| `Multilevel/Hilbert` | 86 | Hilbert-Space Multi-Level Monte Carlo Moments, Telescoping, and Variance Decomposition |
| `Multilevel/PowerSumMoments` | 75 | Finite-Sample Power Sums, Fourth $h$-Statistic, Polyache, and Variance Factors |
| `Multilevel/SampleVarianceMoments` | 14 | Higher-Order Sample Moments, Unbiased $h$-Statistics, and Cho's Variance Formula |
| `NearestSampleEstimator/Consistency` | 20 | Almost-Sure Consistency of Continuous Stochastic Gradient (CSG) Estimators |
| `NearestSampleEstimator/Weights` | 44 | Nearest-Sample Voronoi Partitions and Integration Weights |
| `PreconditionedCrankNicolson` | 56 | Prior-Reversible Metropolis–Hastings, Preconditioned Crank–Nicolson, and Blockwise MwG |
| `PseudoMarginal` | 33 | Pseudo-Marginal and Generalized Importance-Sampling Markov Chain Monte Carlo |
| `RandomGridBoosting/Basic` | 48 | Alfonsi–Bally Random-Grid Boosting: Operators, Seminorms, and Witnesses |
| `RandomGridBoosting/Convergence` | 8 | Alfonsi–Bally Random-Grid Boosting: Arbitrary-Order Semigroup Convergence |
| `RejectionSampling` | 84 | Von Neumann Rejection Sampling and Bounding-Domain Indicator Filtering |
| `RheeGlynn/CoupledChain` | 79 | Coupled Markov Chain Unbiased Estimators and Lagged Path Laws |
| `RheeGlynn/IncrementBounds` | 14 | Two-Level Coupled Increment Bounds and Markov Chain Witnesses for Glynn–Rhee Estimators |
| `RheeGlynn/RandomizedTelescoping` | 71 | Rhee–Glynn Single-Term Randomized Telescoping and Cost–Variance Regimes |
| `RwmhTorus` | 37 | Position-Dependent Random Walk Metropolis–Hastings on the Unit Flat Torus |
| `SampleAverage` | 48 | Sample Average Approximation, Combinatorial Unbiasedness, and Optimality Bias |
| `SampleAverageConvergence` | 15 | Sample-Mean Variance Estimators and Finite-Decision SAA Asymptotic Convergence |
| `SequentialMonteCarlo/ParticleFilter` | 25 | Variable-Population Feynman–Kac Particle Filters |
| `SequentialMonteCarlo/Resampling` | 65 | Sequential Monte Carlo Resampling Schemes |
| `SpeculativeSampling` | 21 | Discrete Speculative Sampling Kernels and Maximal Coupling Optimality |
| `StratifiedResampling` | 64 | Stratified Resampling and Discrete Weight Relative-Entropy Diagnostics |
| `UnbiasedMCMC` | 75 | Unbiased Markov Chain Monte Carlo Estimators via Lag-1 Couplings |
| `ZigguratPartition` | 11 | Ziggurat Partitions of the Standard Normal Density |
| `ZigguratSampler` | 24 | The Marsaglia--Tsang Ziggurat Sampler and Exact Standard Normal Law |

### Generalized Acceptance–Complement Sampling, Uniform Recycling, Box–Muller, and Inversion

`PaperLib.Probability.MonteCarlo.AcceptanceComplement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/AcceptanceComplement.lean) · 16 public theorems · 3 definitions · 1,123 lines

Flags: 2 formalization caveats

This module develops generalized acceptance–complement sampling, uniform variate recycling, continuous density proposal repair, Box–Muller normal generation, and categorical inversion on canonical `Mathlib` and `TauCeti` measure-theoretic probability spaces:

1. Generalized acceptance–complement (`acceptanceResidualMeasure`, `hasLaw_acceptanceComplement`, `hasLaw_acceptanceComplement_lt`).
2. Uniform & two-branch recycling (`hasLaw_acceptanceComplement_recycle_pos`, `hasLaw_twoBranch_recycle`).
3. Continuous density proposal repair (`hasLaw_densityAcceptanceComplement_recycle`).
4. Box–Muller normal pairs & categorical inversion (`hasLaw_boxMuller`, `categoricalInversion`, `hasLaw_categoricalInversion`).

**Main declarations**

- `ProbabilityTheory.acceptanceResidualMeasure`, `acceptanceResidualMeasure_def`, `acceptanceResidualMeasure_apply`, `isProbabilityMeasure_acceptanceResidualMeasure`.
- `ProbabilityTheory.hasLaw_acceptanceComplement`, `hasLaw_acceptanceComplement_lt`, `hasLaw_acceptanceComplement_recycle_pos`, `hasLaw_twoBranch_recycle`.
- `ProbabilityTheory.acceptanceResidualMeasure_withDensity`, `ProbabilityTheory.hasLaw_densityAcceptanceComplement_recycle`.
- `ProbabilityTheory.hasLaw_boxMuller`, `categoricalInversion`, `categoricalInversion_def`, `measurable_categoricalInversion`, `hasLaw_categoricalInversion`.
- `ProbabilityTheory.witness_boxMuller_uniformProd`, `ProbabilityTheory.witness_acceptanceComplement_sharpness`.

**Literature-linked results**

- *theorem, close match* — Exactness of generalized acceptance-complement sampling, uniform recycling, continuous density proposal repair, Box-Muller normal pairs, and categorical inversion. (16 declarations; Kronmal & Peterson 1979; Box & Muller 1958; Robert & Casella 2004)

**Sources**: [Devroye 1986](https://doi.org/10.1007/978-1-4613-8643-8), *Non-Uniform Random Variate Generation*; [Asmussen & Glynn 2007](https://doi.org/10.1007/978-0-387-69033-9), *Stochastic Simulation: Algorithms and Analysis*; [Kronmal & Peterson 1979](https://doi.org/10.1080/00031305.1979.10482697), *On the Alias Method for Generating Random Variables from a Discrete Distribution*; [Box & Muller 1958](https://doi.org/10.1214/aoms/1177706645), *A Note on the Generation of Random Normal Deviates*; [Robert & Casella 2004](https://doi.org/10.1007/978-1-4757-4145-2), *Monte Carlo Statistical Methods*


### Adaptive Markov Chain Strong Law of Large Numbers

`PaperLib.Probability.MonteCarlo.AdaptiveStrongLaw` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/AdaptiveStrongLaw.lean) · 23 public theorems · 6 definitions · 1,480 lines

This module proves the adaptive Markov chain strong law of large numbers (Fort–Moulines–Priouret) via small-set Doeblin minorization, the Poisson equation on the invariant support, and predictable martingale-difference strong laws.

**Main declarations**

- `ProbabilityTheory.sliceKernel`, `ProbabilityTheory.paramKernelPow`: parameterized Markov kernels `K(ϑ, ·)` and their measurable `m`-step iterates `(ϑ, x) ↦ (K_ϑ)^m(x, ·)`.
- `ProbabilityTheory.tvDist_pow_sliceKernel_invariant_le`: uniform small-set Doeblin geometric mixing toward the common invariant probability measure `π`.
- `ProbabilityTheory.poissonSolution`, `ProbabilityTheory.poissonSolution_eq_add_kernel`, `ProbabilityTheory.abs_poissonSolution_sub_le`: Poisson potential solving `(I - K_ϑ) U_ϑ = f - π(f)` on `S` together with uniform total-variation Lipschitz sensitivity in `ϑ`.
- `ProbabilityTheory.condExp_uncurry_ae_eq_integral_kernel`: conditional expectation identity for bounded measurable functions of `(Θ_k, X_{k+1})` given `ℱ_k`.
- `ProbabilityTheory.ae_tendsto_cesaro_adaptiveMarkov`, `ProbabilityTheory.ae_tendsto_cesaro_adaptiveMarkov_univ`: almost-sure Cesàro convergence for adaptive Markov chains under `∑ D_k / (k + 1) < ∞`.
- `ProbabilityTheory.exists_adaptiveMarkov_slln_bool_witness`, `ProbabilityTheory.exists_cesaro_diverge_when_harmonic_tv_diverges`: nontrivial positive and sharpness witnesses on `Bool`.

**Literature-linked results**

- *theorem, close match* — Small-set Doeblin geometric mixing, Poisson potential total-variation sensitivity, and Fort-Moulines-Priouret almost-sure Cesaro convergence for adaptive Markov chains. (23 declarations; Fort, Moulines & Priouret 2011; Andrieu & Moulines 2006; Roberts & Rosenthal 2007)

**Sources**: [Meyn & Tweedie 1993](https://doi.org/10.1007/978-1-4471-3267-7), *Markov Chains and Stochastic Stability*; [Robert & Casella 2004](https://doi.org/10.1007/978-1-4757-4145-2), *Monte Carlo Statistical Methods*; [Fort, Moulines & Priouret 2011](https://doi.org/10.1214/11-aos938), *Convergence of Adaptive and Interacting Markov Chain Monte Carlo Algorithms*; [Andrieu & Moulines 2006](https://doi.org/10.1214/105051606000000286), *On the Ergodicity Properties of Some Adaptive MCMC Algorithms*; [Roberts & Rosenthal 2007](https://doi.org/10.1239/jap/1183667414), *Coupling and Ergodicity of Adaptive Markov Chain Monte Carlo Algorithms*


### Annealed Importance Sampling and Common Random Numbers

`PaperLib.Probability.MonteCarlo.AnnealedImportance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/AnnealedImportance.lean) · 64 public theorems · 15 definitions · 1,290 lines

Flags: 1 formalization caveat

This module develops finite-state Annealed Importance Sampling (AIS), single-site Metropolis dynamics on binary spin configurations $C \to \mathbb{Z}/2\mathbb{Z}$, geometric annealing schedules, multi-chain independent replica averaging, and Common Random Numbers (CRN) coupling on canonical `Matrix` transition operators (`ProbabilityTheory.IsStochasticMatrix`, `ProbabilityTheory.IsStationaryMeasure`, `ProbabilityTheory.IsReversibleMeasure`) and finite probability distributions (`ProbabilityTheory.IsProbDist`):

1. **Finite-state stochastic matrices, stationary distributions, and single-site Metropolis dynamics**: entry upper bounds `ProbabilityTheory.IsStochasticMatrix.entry_le_one`, Chapman–Kolmogorov stationarity closure `ProbabilityTheory.IsStationaryMeasure.mul`, involutive single-coordinate spin flips `ProbabilityTheory.singleFlip`, single-site Metropolis transition matrices `ProbabilityTheory.singleSiteMetropolis` with reversibility `ProbabilityTheory.isReversibleMeasure_singleSiteMetropolis` (pointwise detailed balance `ProbabilityTheory.detailedBalance_singleSiteMetropolis`) and Boltzmann stationarity `ProbabilityTheory.isStationaryMeasure_singleSiteMetropolis`, and sequential site sweeps `ProbabilityTheory.metropolisSweep`.
2. **AIS path measures and exact partition-function unbiasedness**: finite-horizon trajectory probabilities `ProbabilityTheory.aisPathProb` (`ProbabilityTheory.isProbDist_aisPathProb`), path probability mass functions `ProbabilityTheory.aisPathPMF` and measures `ProbabilityTheory.aisPathMeasure`, unnormalized importance weights `ProbabilityTheory.aisWeight`, and exact unbiasedness `ProbabilityTheory.integral_aisWeight_eq_partition` for the target partition function $\sum_y f_T(y)$.
3. **Geometric annealing schedules and base distributions**: geometric interpolation potentials `ProbabilityTheory.geometricAnnealPotential`, unbiasedness `ProbabilityTheory.integral_aisWeight_geometricAnnealPotential` (specialized to Metropolis sweeps in `ProbabilityTheory.integral_aisWeight_geometricAnnealPotential_metropolisSweep`), and explicit instantiations for uniform base laws `ProbabilityTheory.uniformConfigProb` (`ProbabilityTheory.isProbDist_uniformConfigProb`) and product Bernoulli base laws `ProbabilityTheory.bernoulliProductProb` (`ProbabilityTheory.isProbDist_bernoulliProductProb`).
4. **Multi-chain averaging, uniform step simulation, and Common Random Numbers (CRN)**: $K$-chain empirical weight averages `ProbabilityTheory.aisMeanWeight` with product-measure expectation preservation `ProbabilityTheory.integral_aisMeanWeight_pi`, deterministic uniform step simulation `ProbabilityTheory.metropolisStep` pushed forward from `TauCeti.Probability.uniformMeasure 0 1` to `ProbabilityTheory.singleSiteMetropolis` (`ProbabilityTheory.measureReal_metropolisStep_uniform`), paired-difference variance identity `ProbabilityTheory.crn_paired_variance_eq` and reduction `ProbabilityTheory.crn_paired_variance_le_of_nonneg_cov`, and exact nonnegativity of coupled Metropolis step covariances `ProbabilityTheory.covariance_metropolisStep_uniform_nonneg`.
5. **Concrete witnesses on `Fin 1 → ZMod 2`**: nontriviality of `Fin 1 → ZMod 2` and explicit two-state Ising witnesses for Metropolis invariance, geometric AIS partition estimation, and strict CRN variance reduction.

**Main declarations**

- `ProbabilityTheory.IsStochasticMatrix.entry_le_one`, `ProbabilityTheory.IsStationaryMeasure.mul`.
- `ProbabilityTheory.singleFlip`, `ProbabilityTheory.singleFlip_apply`, `ProbabilityTheory.singleFlip_self`, `ProbabilityTheory.singleFlip_of_ne`, `ProbabilityTheory.singleFlip_singleFlip`, `ProbabilityTheory.singleFlip_ne`, `ProbabilityTheory.singleFlip_injective`, `ProbabilityTheory.singleFlip_eq_iff`.
- `ProbabilityTheory.singleSiteMetropolis`, `ProbabilityTheory.singleSiteMetropolis_def`, `ProbabilityTheory.singleSiteMetropolis_singleFlip`, `ProbabilityTheory.singleSiteMetropolis_self`, `ProbabilityTheory.singleSiteMetropolis_of_ne`, `ProbabilityTheory.isStochasticMatrix_singleSiteMetropolis`, `ProbabilityTheory.detailedBalance_singleSiteMetropolis`, `ProbabilityTheory.isReversibleMeasure_singleSiteMetropolis`, `ProbabilityTheory.isStationaryMeasure_singleSiteMetropolis`, `ProbabilityTheory.metropolisSweep`, `ProbabilityTheory.metropolisSweep_nil`, `ProbabilityTheory.metropolisSweep_cons`, `ProbabilityTheory.metropolisSweep_singleton`, `ProbabilityTheory.isStochasticMatrix_metropolisSweep`, `ProbabilityTheory.isStationaryMeasure_metropolisSweep`.
- `ProbabilityTheory.aisPathProb`, `ProbabilityTheory.aisPathProb_apply`, `ProbabilityTheory.aisPathProb_nonneg`, `ProbabilityTheory.sum_aisPathProb_eq_one`, `ProbabilityTheory.isProbDist_aisPathProb`, `ProbabilityTheory.aisPathPMF`, `ProbabilityTheory.aisPathPMF_apply`, `ProbabilityTheory.aisPathMeasure`, `ProbabilityTheory.aisPathMeasure_def`, `ProbabilityTheory.isProbabilityMeasure_aisPathMeasure`, `ProbabilityTheory.aisPathMeasure_singleton`, `ProbabilityTheory.aisWeight`, `ProbabilityTheory.aisWeight_apply`, `ProbabilityTheory.sum_aisPathProb_mul_aisWeight`, `ProbabilityTheory.integral_aisWeight_eq_partition`.
- `ProbabilityTheory.geometricAnnealPotential`, `ProbabilityTheory.geometricAnnealPotential_apply`, `ProbabilityTheory.geometricAnnealPotential_pos`, `ProbabilityTheory.geometricAnnealPotential_zero`, `ProbabilityTheory.geometricAnnealPotential_last`, `ProbabilityTheory.integral_aisWeight_geometricAnnealPotential`, `ProbabilityTheory.integral_aisWeight_geometricAnnealPotential_metropolisSweep`, `ProbabilityTheory.uniformConfigProb`, `ProbabilityTheory.uniformConfigProb_apply`, `ProbabilityTheory.uniformConfigProb_pos`, `ProbabilityTheory.sum_uniformConfigProb_eq_one`, `ProbabilityTheory.isProbDist_uniformConfigProb`, `ProbabilityTheory.integral_aisWeight_geometricAnnealPotential_uniform`, `ProbabilityTheory.bernoulliProductProb`, `ProbabilityTheory.bernoulliProductProb_apply`, `ProbabilityTheory.bernoulliProductProb_pos`, `ProbabilityTheory.sum_bernoulliProductProb_eq_one`, `ProbabilityTheory.isProbDist_bernoulliProductProb`, `ProbabilityTheory.integral_aisWeight_geometricAnnealPotential_bernoulli`.
- `ProbabilityTheory.aisMeanWeight`, `ProbabilityTheory.aisMeanWeight_apply`, `ProbabilityTheory.integral_aisMeanWeight_pi`, `ProbabilityTheory.metropolisStep`, `ProbabilityTheory.metropolisStep_apply`, `ProbabilityTheory.measureReal_metropolisStep_uniform`, `ProbabilityTheory.measureReal_metropolisStep_uniform_of_nonneg`, `ProbabilityTheory.crn_paired_variance_eq`, `ProbabilityTheory.crn_paired_variance_le_of_nonneg_cov`, `ProbabilityTheory.crn_paired_variance_lt_of_pos_cov`, `ProbabilityTheory.covariance_metropolisStep_uniform_eq`, `ProbabilityTheory.covariance_metropolisStep_uniform_nonneg`, `ProbabilityTheory.variance_metropolisStep_crn_le`.
- `ProbabilityTheory.nontrivial_fin_one_zmod_two`, `ProbabilityTheory.twoStateIsingWeight`, `ProbabilityTheory.twoStateIsingWeight_pos`, `ProbabilityTheory.twoStateIsing_metropolisSweep_witness`, `ProbabilityTheory.twoStateIsing_ais_witness`, `ProbabilityTheory.twoStateIsing_crn_witness`.

**Literature-linked results**

- *theorem, close match* — Detailed balance of single-site Metropolis sweeps, unbiased partition-function estimation under annealed importance sampling, and common-random-numbers variance reduction. (64 declarations; Neal 2001; Gelman & Meng 1998; Asmussen & Glynn 2007)

**Sources**: [Liu 2004](https://doi.org/10.1007/978-0-387-76371-2), *Monte Carlo Strategies in Scientific Computing*; [Robert & Casella 2004](https://doi.org/10.1007/978-1-4757-4145-2), *Monte Carlo Statistical Methods*; [Neal 2001](https://doi.org/10.1023/a:1008923215028), *Annealed Importance Sampling*; [Gelman & Meng 1998](https://doi.org/10.1214/ss/1028905934), *Simulating Normalizing Constants: From Importance Sampling to Bridge Sampling to Path Sampling*; [Asmussen & Glynn 2007](https://doi.org/10.1007/978-0-387-69033-9), *Stochastic Simulation: Algorithms and Analysis*


### Foundations of Bernoulli Factories: Interval Hölder Spaces and Bernstein Ladders

`PaperLib.Probability.MonteCarlo.BernoulliFactory.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/BernoulliFactory/Basic.lean) · 59 public theorems · 5 definitions · 1,496 lines

Flags: 1 formalization caveat

This module develops the foundational analytic, combinatorial, and probabilistic machinery for Bernoulli factories and unbiased probability estimation on `[0, 1]`, working under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- **Interval Hölder differentiability spaces** (`PaperLib.Real.MemHolderDiffIcc`): the nested smoothness scale $C^\rho[0, 1]$ ($\rho > 0$), coinciding with `ContDiffOn ℝ k f (Set.Icc 0 1)` at positive integer orders $\rho = k \in \mathbb{N}$ and requiring `HolderOnWith` regularity of exponent $\rho - \lfloor \rho \rfloor \in (0, 1)$ for `iteratedDerivWithin ⌊ρ⌋₊ f (Set.Icc 0 1)` at non-integer orders, together with nesting, $C^n$ embedding, non-integer exponent density, Keane–O'Brien interior polynomial domination, and Robbins' two-sided non-asymptotic factorial bounds.
- **Coefficient Bernstein polynomials and hypergeometric lifts** (`PaperLib.ProbabilityTheory.bernsteinCoeffPoly`, `PaperLib.ProbabilityTheory.hypergeomLift`): binomial expectation representation, Vandermonde semigroup transitivity, degree-elevation invariance, subsample binomial expectation, and falling-factorial domination.
- **Bernstein ladders, Robbins coefficient gap, Nacu–Peres $C^2$ ladder, and Bernoulli coin realization** (`PaperLib.ProbabilityTheory.IsLowerBernsteinLadder`, `PaperLib.ProbabilityTheory.IsUpperBernsteinLadder`): single-step characterizations, telescoping increment bounds, polynomial monotonicity, Robbins' uniform coefficient gap estimate, the explicit Nacu–Peres $O(n^{-1})$ ladder, and randomization of an unbiased `[0, 1]` estimator.

**Main definitions**

- `PaperLib.Real.MemHolderDiffIcc`: interval smoothness scale $C^\rho[0, 1]$ for $\rho > 0$.
- `PaperLib.ProbabilityTheory.bernsteinCoeffPoly`: degree-`n` Bernstein polynomial associated with a coefficient sequence `c : ℕ → ℝ`.
- `PaperLib.ProbabilityTheory.hypergeomLift`: hypergeometric degree-elevation lift of a triangular array.
- `PaperLib.ProbabilityTheory.IsLowerBernsteinLadder`, `PaperLib.ProbabilityTheory.IsUpperBernsteinLadder`: lower and upper Bernstein ladders on `[0, 1]`.

**Main results**

- `PaperLib.Real.memHolderDiffIcc_natCast_iff`, `PaperLib.Real.memHolderDiffIcc_of_not_natCast_iff`, `PaperLib.Real.MemHolderDiffIcc.congr`, `PaperLib.Real.MemHolderDiffIcc.continuousOn`, `PaperLib.Real.memHolderDiffIcc_of_contDiffOn`, `PaperLib.Real.MemHolderDiffIcc.mono`, `PaperLib.Real.exists_not_natCast_mem_Ioo`, `PaperLib.Real.exists_not_intCast_mem_Ioo`, `PaperLib.Real.exists_min_pow_le_min_of_continuousOn_mapsTo_Ioo`, `PaperLib.Real.robbins_factorial_bounds`.
- `PaperLib.ProbabilityTheory.integral_binomial_eq_bernsteinCoeffPoly`, `PaperLib.ProbabilityTheory.hypergeomLift_one_sub`, `PaperLib.ProbabilityTheory.hypergeomLift_succ_eq`, `PaperLib.ProbabilityTheory.hypergeomLift_trans`, `PaperLib.ProbabilityTheory.bernsteinCoeffPoly_hypergeomLift`, `PaperLib.ProbabilityTheory.integral_hypergeomLift_binomial`, `PaperLib.ProbabilityTheory.hypergeomLift_le_pow_mul_bernsteinCoeffPoly`.
- `PaperLib.ProbabilityTheory.isLowerBernsteinLadder_iff_succ`, `PaperLib.ProbabilityTheory.isUpperBernsteinLadder_iff_succ`, `PaperLib.ProbabilityTheory.hypergeomLift_sub_nonneg_of_step`, `PaperLib.ProbabilityTheory.hypergeomLift_sub_le_of_step`, `PaperLib.ProbabilityTheory.IsLowerBernsteinLadder.hypergeomLift_sub_nonneg`, `PaperLib.ProbabilityTheory.hypergeomLift_sub_le_of_isUpperBernsteinLadder`, `PaperLib.ProbabilityTheory.IsLowerBernsteinLadder.bernsteinCoeffPoly_mono`, `PaperLib.ProbabilityTheory.IsLowerBernsteinLadder.bernsteinCoeffPoly_le`, `PaperLib.ProbabilityTheory.IsUpperBernsteinLadder.bernsteinCoeffPoly_antitone`, `PaperLib.ProbabilityTheory.IsUpperBernsteinLadder.le_bernsteinCoeffPoly`, `PaperLib.ProbabilityTheory.sub_le_of_bernsteinCoeffPoly_sub_le`, `PaperLib.ProbabilityTheory.nacu_peres_c2_bernstein_ladder`, `PaperLib.ProbabilityTheory.hasLaw_bernoulli_of_unbiased_ae_mem_Icc`.

**Literature-linked results**

- *theorem, close match* — Hypergeometric transitivity and binomial-expectation identities, monotone convergence of Bernstein ladders, Nacu-Peres C^2 ladder construction, and unbiased [0, 1] coin synthesis. (59 declarations; Keane & O'Brien 1994; Nacu & Peres 2005; Łatuszyński, Kosmidis, Papaspiliopoulos & Roberts 2010)

**Sources**: [Devroye 1986](https://doi.org/10.1007/978-1-4613-8643-8), *Non-Uniform Random Variate Generation*; [Robert & Casella 2004](https://doi.org/10.1007/978-1-4757-4145-2), *Monte Carlo Statistical Methods*; [Keane & O'Brien 1994](https://doi.org/10.1145/175007.175019), *A Bernoulli factory*; [Nacu & Peres 2005](https://doi.org/10.1214/105051604000000549), *Fast simulation of new coins from old*; [Łatuszyński, Kosmidis, Papaspiliopoulos & Roberts 2010](https://doi.org/10.1002/rsa.20333), *Simulating events of unknown probabilities via reverse time martingales*


### Hurwitz Zeta Truncation and Coupled Hypergeometric Debiasing

`PaperLib.Probability.MonteCarlo.BernoulliFactory.Debiasing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/BernoulliFactory/Debiasing.lean) · 45 public theorems · 5 definitions · 1,489 lines

Flags: 2 formalization caveats

This module formalizes the Hurwitz zeta truncation law, the coupled Rhee–Glynn hypergeometric estimator, and its unbiasedness, deterministic `[0, 1]` support, variance `≤ f(p)(1 - f(p)) ≤ 1/4` bounds, and canonical product probability space realizations, working under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- **Hurwitz zeta tail series** (`PaperLib.Real.hurwitzZetaTail`): summability (`PaperLib.Real.summable_nat_add_rpow_neg`), positivity (`PaperLib.Real.hurwitzZetaTail_pos`), tail recursion (`PaperLib.Real.hurwitzZetaTail_eq_add_succ`), antitonicity (`PaperLib.Real.hurwitzZetaTail_antitone_nat`), shifted indicator summation (`PaperLib.Real.hasSum_hurwitzZetaTail_Ici`), and two-sided power sandwich bounds (`PaperLib.Real.hurwitzZetaTail_bounds`).
- **Hurwitz power-law truncation measure** (`PaperLib.ProbabilityTheory.hurwitzZetaMeasure`): probability measure property (`PaperLib.ProbabilityTheory.isProbabilityMeasure_hurwitzZetaMeasure`), singleton mass and survival probability formulas (`PaperLib.ProbabilityTheory.hurwitzZetaMeasure_real_singleton`, `PaperLib.ProbabilityTheory.hurwitzZetaMeasure_real_Ici`, `PaperLib.ProbabilityTheory.hurwitzZetaMeasure_real_Ici_pos`), and almost-sure truncation support (`PaperLib.ProbabilityTheory.ae_le_of_hasLaw_hurwitzZetaMeasure`).
- **Coupled Rhee–Glynn hypergeometric estimator** (`PaperLib.ProbabilityTheory.debiasedBernsteinEstimator`): base-level evaluation (`PaperLib.ProbabilityTheory.debiasedBernsteinEstimator_at_base`), dual involution (`PaperLib.ProbabilityTheory.debiasedBernsteinEstimator_one_sub`), one-sided ladder bounds (`PaperLib.ProbabilityTheory.debiasedBernsteinEstimator_nonneg`, `PaperLib.ProbabilityTheory.debiasedBernsteinEstimator_le_one`), Tonelli unbiasedness for lower and upper ladders (`PaperLib.ProbabilityTheory.debiasedBernsteinEstimator_lower_unbiased`, `PaperLib.ProbabilityTheory.debiasedBernsteinEstimator_upper_unbiased`), quantitative `[0, 1]` support and `f(p)(1 - f(p)) ≤ 1 / 4` variance bounds (`PaperLib.ProbabilityTheory.debiasedBernsteinEstimator_mem_Icc_eventually`, `PaperLib.ProbabilityTheory.debiasedBernsteinEstimator_unbiased_mem_Icc_and_variance_le`), and the canonical two- and three-factor product probability spaces (`PaperLib.ProbabilityTheory.hurwitzBernoulliMeasure`, `PaperLib.ProbabilityTheory.hurwitzBernoulliUniformMeasure`, and exact `Ber(f(p))` output law `PaperLib.ProbabilityTheory.hasLaw_debiasedIndicator_hurwitzBernoulliUniformMeasure`).

**Main definitions**

- `PaperLib.Real.hurwitzZetaTail`: the Hurwitz zeta tail series `∑_{j = 0}^∞ (j + k)^(-s)` for `s > 1` and `k ≥ 1`.
- `PaperLib.ProbabilityTheory.hurwitzZetaMeasure`: the `(s, k)`-Hurwitz power-law truncation probability measure on `ℕ`.
- `PaperLib.ProbabilityTheory.debiasedBernsteinEstimator`: the coupled Rhee–Glynn hypergeometric debiasing estimator associated with a triangular array `a`.
- `PaperLib.ProbabilityTheory.hurwitzBernoulliMeasure`: the canonical product probability measure `hurwitzZetaMeasure s k ⊗ Ber(p)^ℕ` on `ℕ × (ℕ → ℕ)`.
- `PaperLib.ProbabilityTheory.hurwitzBernoulliUniformMeasure`: the three-factor product probability measure `hurwitzZetaMeasure s k ⊗ Ber(p)^ℕ ⊗ Unif[0, 1]` on `ℕ × (ℕ → ℕ) × ℝ`.

**Main results**

- `PaperLib.Real.hurwitzZetaTail_def`, `PaperLib.Real.hurwitzZetaTail_of_gt`, `PaperLib.Real.hurwitzZetaTail_of_le_one`, `PaperLib.Real.hurwitzZetaTail_zero_right`, `PaperLib.Real.summable_nat_add_rpow_neg`, `PaperLib.Real.hurwitzZetaTail_pos`, `PaperLib.Real.hurwitzZetaTail_eq_add_succ`, `PaperLib.Real.hurwitzZetaTail_antitone_nat`, `PaperLib.Real.hasSum_hurwitzZetaTail_Ici`, `PaperLib.Real.hurwitzZetaTail_bounds`.
- `PaperLib.ProbabilityTheory.hurwitzZetaMeasure_def`, `PaperLib.ProbabilityTheory.hurwitzZetaMeasure_of_le_one`, `PaperLib.ProbabilityTheory.hurwitzZetaMeasure_zero_right`, `PaperLib.ProbabilityTheory.isProbabilityMeasure_hurwitzZetaMeasure`, `PaperLib.ProbabilityTheory.hurwitzZetaMeasure_real_singleton`, `PaperLib.ProbabilityTheory.hurwitzZetaMeasure_real_Ici`, `PaperLib.ProbabilityTheory.hurwitzZetaMeasure_real_Ici_self`, `PaperLib.ProbabilityTheory.hurwitzZetaMeasure_real_Ici_pos`, `PaperLib.ProbabilityTheory.ae_le_of_hasLaw_hurwitzZetaMeasure`.
- `PaperLib.ProbabilityTheory.debiasedBernsteinEstimator_def`, `PaperLib.ProbabilityTheory.debiasedBernsteinEstimator_at_base`, `PaperLib.ProbabilityTheory.debiasedBernsteinEstimator_one_sub`, `PaperLib.ProbabilityTheory.debiasedBernsteinEstimator_nonneg`, `PaperLib.ProbabilityTheory.debiasedBernsteinEstimator_le_one`, `PaperLib.ProbabilityTheory.debiasedBernsteinEstimator_lower_unbiased`, `PaperLib.ProbabilityTheory.debiasedBernsteinEstimator_upper_unbiased`, `PaperLib.ProbabilityTheory.debiasedBernsteinEstimator_mem_Icc_eventually`, `PaperLib.ProbabilityTheory.debiasedBernsteinEstimator_unbiased_mem_Icc_and_variance_le`.
- `PaperLib.ProbabilityTheory.hurwitzBernoulliMeasure_def`, `PaperLib.ProbabilityTheory.isProbabilityMeasure_hurwitzBernoulliMeasure`, `PaperLib.ProbabilityTheory.hasLaw_fst_hurwitzBernoulliMeasure`, `PaperLib.ProbabilityTheory.iIndepFun_snd_hurwitzBernoulliMeasure`, `PaperLib.ProbabilityTheory.hasLaw_snd_hurwitzBernoulliMeasure`, `PaperLib.ProbabilityTheory.hasLaw_eval_snd_hurwitzBernoulliMeasure`, `PaperLib.ProbabilityTheory.indepFun_fst_snd_hurwitzBernoulliMeasure`.
- `PaperLib.ProbabilityTheory.hurwitzBernoulliUniformMeasure_def`, `PaperLib.ProbabilityTheory.isProbabilityMeasure_hurwitzBernoulliUniformMeasure`, `PaperLib.ProbabilityTheory.hasLaw_fst_hurwitzBernoulliUniformMeasure`, `PaperLib.ProbabilityTheory.hasLaw_fst_snd_hurwitzBernoulliUniformMeasure`, `PaperLib.ProbabilityTheory.iIndepFun_eval_snd_hurwitzBernoulliUniformMeasure`, `PaperLib.ProbabilityTheory.hasLaw_eval_snd_hurwitzBernoulliUniformMeasure`, `PaperLib.ProbabilityTheory.hasLaw_snd_snd_hurwitzBernoulliUniformMeasure`, `PaperLib.ProbabilityTheory.indepFun_fst_snd_hurwitzBernoulliUniformMeasure`, `PaperLib.ProbabilityTheory.indepFun_snd_snd_fst_snd_hurwitzBernoulliUniformMeasure`, `PaperLib.ProbabilityTheory.hasLaw_debiasedIndicator_hurwitzBernoulliUniformMeasure`.

**Literature-linked results**

- *theorem, close match* — Integral comparison bounds for Hurwitz zeta tails, unbiasedness and [0, 1]-boundedness of randomized telescoping Bernstein estimators, and finite-variance guarantees. (45 declarations; Rhee & Glynn 2015; Nacu & Peres 2005; Łatuszyński, Kosmidis, Papaspiliopoulos & Roberts 2010)

**Sources**: [Devroye 1986](https://doi.org/10.1007/978-1-4613-8643-8), *Non-Uniform Random Variate Generation*; [Robert & Casella 2004](https://doi.org/10.1007/978-1-4757-4145-2), *Monte Carlo Statistical Methods*; [Rhee & Glynn 2015](https://doi.org/10.1287/opre.2015.1404), *Unbiased Estimation with Square Root Convergence for SDE Models*; [Nacu & Peres 2005](https://doi.org/10.1214/105051604000000549), *Fast simulation of new coins from old*; [Łatuszyński, Kosmidis, Papaspiliopoulos & Roberts 2010](https://doi.org/10.1002/rsa.20333), *Simulating events of unknown probabilities via reverse time martingales*


### Holtz–Nazarov–Peres Smooth Bernstein Factory Theorem

`PaperLib.Probability.MonteCarlo.BernoulliFactory.HoltzNazarovPeres` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/BernoulliFactory/HoltzNazarovPeres.lean) · 14 public theorems · 2 definitions · 1,495 lines

Formalization under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) of the Holtz–Nazarov–Peres smooth Bernstein factory theorem across the interval Hölder differentiability scale `PaperLib.Real.MemHolderDiffIcc`, together with its standard consequences (individual uniform polynomial rates, Robbins coefficient gap, eventual uniform interior separation, and arbitrary real smoothness via non-integer interpolation), the coupled Hurwitz–Rhee–Glynn debiased Bernoulli factory for $\rho > 3$, affine and $C^2$ base cases, and hypothesis-sharpness counterexamples.

**Main results**

- `PaperLib.ProbabilityTheory.holtz_nazarov_peres_bernstein_factory`: main smooth Bernstein factory theorem for non-integer regularity `ρ > 0`.
- `PaperLib.ProbabilityTheory.holtz_nazarov_peres_abs_sub_le`, `PaperLib.ProbabilityTheory.holtz_nazarov_peres_coeff_gap`, `PaperLib.ProbabilityTheory.holtz_nazarov_peres_interior_separation`, `PaperLib.ProbabilityTheory.exists_bernstein_ladder_of_memHolderDiffIcc_lt`, `PaperLib.ProbabilityTheory.exists_bernstein_ladder_rate_of_lt`, `PaperLib.ProbabilityTheory.holtz_nazarov_peres_debiased_factory`: standard corollaries, arbitrary real smoothness interpolation, and coupled debiased Bernoulli factory for `ρ > 3`.
- `PaperLib.ProbabilityTheory.affine_bernstein_ladder_baseCase`, `PaperLib.ProbabilityTheory.c2_bernstein_ladder_baseCase`, `PaperLib.ProbabilityTheory.not_exists_isLowerBernsteinLadder_sq_sub_half`, `PaperLib.ProbabilityTheory.sq_sub_half_sharpness`, `PaperLib.ProbabilityTheory.not_exists_isUpperBernsteinLadder_one_sub_sq_sub_half`, `PaperLib.ProbabilityTheory.continuousOn_of_isLowerBernsteinLadder_of_isUpperBernsteinLadder`, `PaperLib.ProbabilityTheory.not_exists_bernstein_ladders_stepIcc`: affine and $C^2$ base cases and hypothesis-sharpness counterexamples.

**Literature-linked results**

- *theorem, exact match* — Holtz-Nazarov-Peres characterization of optimal O(n^(-alpha/2)) Bernstein factory ladders for C^(k, beta) functions and sharpness counterexamples at exponent alpha = 2. (14 declarations; Holtz, Nazarov & Peres 2010; Nacu & Peres 2005; Keane & O'Brien 1994)

**Sources**: [Devroye 1986](https://doi.org/10.1007/978-1-4613-8643-8), *Non-Uniform Random Variate Generation*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Holtz, Nazarov & Peres 2010](https://doi.org/10.1007/s00365-010-9108-5), *New Coins from Old, Smoothly*; [Nacu & Peres 2005](https://doi.org/10.1214/105051604000000549), *Fast simulation of new coins from old*; [Keane & O'Brien 1994](https://doi.org/10.1145/175007.175019), *A Bernoulli factory*


### Indexed Coordinate-Block Metropolis-within-Gibbs and Two-Stage Preconditioned Scans

`PaperLib.Probability.MonteCarlo.BlockGibbs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/BlockGibbs.lean) · 74 public theorems · 11 definitions · 899 lines

Coordinate-block prior-reversible proposal lifts on finite product spaces `MeasureTheory.Measure.pi`, two-stage Christen–Fox Delayed-Acceptance Boltzmann–Gibbs kernels on general measurable spaces, and sequential multi-block preconditioned Crank–Nicolson (pCN) scans on indexed products of second-countable real Banach spaces ($|\beta| \le 1$), together with continuum three-block non-vacuity and uncentered sharpness witnesses.

**Main declarations**

- `ProbabilityTheory.coordBlockProposal`, `ProbabilityTheory.isReversible_coordBlockProposal`, `ProbabilityTheory.invariant_coordBlockProposal`, `ProbabilityTheory.invariant_of_invariant_coordBlockProposal`, `ProbabilityTheory.coordGibbsStep`, `ProbabilityTheory.isMarkovKernel_coordGibbsStep`, `ProbabilityTheory.isReversible_coordGibbsStep_gibbsPosterior`, `ProbabilityTheory.invariant_coordGibbsStep_gibbsPosterior`.
- `ProbabilityTheory.isFiniteKernel_acceptRejectKernel`, `ProbabilityTheory.gibbsDelayedAcceptProb`, `ProbabilityTheory.delayedAcceptanceProb_exp_neg_eq_gibbsDelayedAcceptProb`, `ProbabilityTheory.twoStageGibbsKernel`, `ProbabilityTheory.twoStageGibbsKernel_eq_delayedAcceptanceKernel`, `ProbabilityTheory.isMarkovKernel_twoStageGibbsKernel`, `ProbabilityTheory.twoStageGibbsKernel_self_potential`, `ProbabilityTheory.isReversible_twoStageGibbsKernel_withDensity`, `ProbabilityTheory.invariant_twoStageGibbsKernel_withDensity`, `ProbabilityTheory.isReversible_twoStageGibbsKernel_gibbsPosterior`, `ProbabilityTheory.invariant_twoStageGibbsKernel_gibbsPosterior`.
- `ProbabilityTheory.kernelScan`, `ProbabilityTheory.isMarkovKernel_kernelScan`, `ProbabilityTheory.invariant_kernelScan`, `ProbabilityTheory.coordPcnProposal`, `ProbabilityTheory.coordPcnProposalZero`, `ProbabilityTheory.isReversible_coordPcnProposal`, `ProbabilityTheory.coordTwoStagePcnStep`, `ProbabilityTheory.coordTwoStagePcnZeroStep`, `ProbabilityTheory.isReversible_coordTwoStagePcnStep_gibbsPosterior`, `ProbabilityTheory.invariant_coordTwoStagePcnStep_gibbsPosterior`, `ProbabilityTheory.coordTwoStagePcnScan`, `ProbabilityTheory.coordTwoStagePcnSweeps`, `ProbabilityTheory.isMarkovKernel_coordTwoStagePcnScan`, `ProbabilityTheory.invariant_coordTwoStagePcnScan_gibbsPosterior`, `ProbabilityTheory.isMarkovKernel_coordTwoStagePcnSweeps`, `ProbabilityTheory.invariant_coordTwoStagePcnSweeps_gibbsPosterior`.
- `ProbabilityTheory.coordTwoStagePcnScan_fin3_witness`, `ProbabilityTheory.not_invariant_coordBlockProposal_pcn_uncentered`, `ProbabilityTheory.not_isReversible_coordBlockProposal_pcn_uncentered`.

**Literature-linked results**

- *theorem, close match* — Reversibility and Gibbs-posterior stationarity of coordinate-block updates, two-stage delayed-acceptance Gibbs kernels, and multi-block preconditioned Crank-Nicolson scans. (74 declarations; Christen & Fox 2005; Hairer, Stuart & Vollmer 2014; Tierney 1998)

**Sources**: [Robert & Casella 2004](https://doi.org/10.1007/978-1-4757-4145-2), *Monte Carlo Statistical Methods*; [Brooks, Gelman, Jones & Meng 2011](https://doi.org/10.1201/b10905), *Handbook of Markov Chain Monte Carlo*; [Christen & Fox 2005](https://doi.org/10.1198/106186005x76983), *Markov Chain Monte Carlo Using an Approximation*; [Hairer, Stuart & Vollmer 2014](https://doi.org/10.1214/13-aap982), *Spectral Gaps for a Metropolis-Hastings Algorithm in Infinite Dimensions*; [Tierney 1994](https://doi.org/10.1214/aos/1176325750), *Markov Chains for Exploring Posterior Distributions*; [Tierney 1998](https://doi.org/10.1214/aoap/1027961031), *A Note on Metropolis-Hastings Kernels for General State Spaces*


### Partial-Coordinate Block Proposals and Block Metropolis–Hastings Kernels

`PaperLib.Probability.MonteCarlo.BlockMetropolis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/BlockMetropolis.lean) · 44 public theorems · 6 definitions · 828 lines

Flags: 1 formalization caveat

Measure-theoretic infrastructure for partial-coordinate (blockwise) proposal kernels and Metropolis–Hastings transition kernels on finite-dimensional Euclidean spaces `EuclideanSpace ℝ ι`:

1. **Partial-coordinate block proposals**: coordinatewise subset updates `ProbabilityTheory.blockCoordUpdate`, single-subset proposal kernels `ProbabilityTheory.blockSubsetProposal`, nonnegative subset-mixture proposal kernels `ProbabilityTheory.blockMixtureProposal`, and uniform $d$-element subset weights `ProbabilityTheory.uniformSubsetWeights`.
2. **Lebesgue reversibility**: volume-reversibility of `ProbabilityTheory.blockSubsetProposal` and `ProbabilityTheory.blockMixtureProposal` whenever coordinate increment laws are symmetric under negation (`ProbabilityTheory.isReversible_blockSubsetProposal_volume`, `ProbabilityTheory.isReversible_blockMixtureProposal_volume`).
3. **Partial-coordinate Metropolis–Hastings**: `ProbabilityTheory.partialCoordMHKernel` with Gibbs acceptance at temperature parameter $T$, Markov conservation, detailed balance and stationarity with respect to unnormalized Boltzmann tilts, `ProbabilityTheory.normalizedDensityMeasure`, and `ProbabilityTheory.boltzmannTempMeasure`, together with isotropic centered Gaussian coordinate increments `ProbabilityTheory.gaussianCoordMeasures`.
4. **Non-vacuity and sharpness witnesses**: concrete planar (`Fin 2`, $d = 1$) Gaussian partial-coordinate Metropolis–Hastings targeting `ProbabilityTheory.stdGaussian` and an asymmetric Dirac-increment counterexample refuting Lebesgue reversibility without symmetry.

**Main declarations**

- **Block proposals and subset mixtures**: `ProbabilityTheory.blockCoordUpdate`, `ProbabilityTheory.blockSubsetProposal`, `ProbabilityTheory.blockMixtureProposal`, `ProbabilityTheory.uniformSubsetWeights`, `ProbabilityTheory.isMarkovKernel_blockSubsetProposal`, `ProbabilityTheory.isMarkovKernel_blockMixtureProposal`, `ProbabilityTheory.sum_powersetCard_uniformSubsetWeights`.
- **Lebesgue reversibility**: `ProbabilityTheory.isReversible_blockSubsetProposal_volume`, `ProbabilityTheory.isReversible_blockMixtureProposal_volume`.
- **Partial-coordinate Metropolis–Hastings**: `ProbabilityTheory.partialCoordMHKernel`, `ProbabilityTheory.gaussianCoordMeasures`, `ProbabilityTheory.isMarkovKernel_partialCoordMHKernel`, `ProbabilityTheory.isReversible_partialCoordMHKernel_withDensity`, `ProbabilityTheory.invariant_partialCoordMHKernel_withDensity`, `ProbabilityTheory.isReversible_partialCoordMHKernel_normalizedDensityMeasure`, `ProbabilityTheory.invariant_partialCoordMHKernel_normalizedDensityMeasure`, `ProbabilityTheory.isReversible_partialCoordMHKernel_boltzmannTempMeasure`, `ProbabilityTheory.invariant_partialCoordMHKernel_boltzmannTempMeasure`.
- **Non-vacuity and sharpness witnesses**: `ProbabilityTheory.isMarkovKernel_fin2_gaussian_partialCoordMH`, `ProbabilityTheory.isReversible_fin2_gaussian_partialCoordMH`, `ProbabilityTheory.invariant_fin2_gaussian_partialCoordMH`, `ProbabilityTheory.not_isReversible_blockSubsetProposal_asymmetric`.

**Literature-linked results**

- *theorem, close match* — Lebesgue reversibility of symmetric coordinate-subset proposals and detailed balance and Boltzmann stationarity of partial-coordinate Metropolis-Hastings kernels. (44 declarations; Tierney 1994; Roberts & Rosenthal 2004; Geman & Geman 1993)

**Sources**: [Robert & Casella 2004](https://doi.org/10.1007/978-1-4757-4145-2), *Monte Carlo Statistical Methods*; [Liu 2004](https://doi.org/10.1007/978-0-387-76371-2), *Monte Carlo Strategies in Scientific Computing*; [Tierney 1994](https://doi.org/10.1214/aos/1176325750), *Markov Chains for Exploring Posterior Distributions*; [Hastings 1970](https://doi.org/10.1093/biomet/57.1.97), *Monte Carlo Sampling Methods Using Markov Chains and Their Applications*; [Geman & Geman 1993](https://doi.org/10.1080/02664769300000058), *Stochastic Relaxation, Gibbs Distributions and the Bayesian Restoration of Images*; [Roberts & Rosenthal 2004](https://doi.org/10.1214/154957804100000024), *General state space Markov chains and MCMC algorithms*


### Simulated Annealing and Low-Temperature Boltzmann–Gibbs Concentration

`PaperLib.Probability.MonteCarlo.BoltzmannAnnealing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/BoltzmannAnnealing.lean) · 39 public theorems · 5 definitions · 780 lines

Flags: 1 formalization caveat

Measure-theoretic Boltzmann–Gibbs target measures at temperature $T > 0$, Metropolis–Hastings and prior-reversible detailed balance and ergodicity, quantitative low-temperature concentration on sublevel sets, inhomogeneous simulated annealing Markov chains, and continuous/sharpness witnesses.

**Main declarations**

- **Boltzmann–Gibbs target measures**: `ProbabilityTheory.boltzmannUnnormDensity`, `ProbabilityTheory.boltzmannTempPartition`, `ProbabilityTheory.boltzmannTempMeasure`, `ProbabilityTheory.boltzmannTempMeasure_eq_gibbsPosterior`, `ProbabilityTheory.isProbabilityMeasure_boltzmannTempMeasure`, `ProbabilityTheory.isProbabilityMeasure_boltzmannTempMeasure_of_bddBelow`, `ProbabilityTheory.boltzmannTempMeasure_add_const`.
- **Metropolis–Hastings reversibility and ergodicity**: `ProbabilityTheory.isReversible_mhKernel_boltzmannTempMeasure`, `ProbabilityTheory.invariant_mhKernel_boltzmannTempMeasure`, `ProbabilityTheory.isReversible_acceptRejectKernel_gibbsAcceptProb_boltzmannTempMeasure`, `ProbabilityTheory.invariant_acceptRejectKernel_gibbsAcceptProb_boltzmannTempMeasure`, `ProbabilityTheory.tendsto_tvDist_pow_mhKernel_boltzmannTempMeasure_zero`, `ProbabilityTheory.tendsto_tvDist_pow_mhKernel_boltzmannTempMeasure_apply_zero`.
- **Low-temperature sublevel concentration**: `ProbabilityTheory.boltzmannTempMeasure_sublevel_ge`, `ProbabilityTheory.boltzmannTempMeasure_compl_sublevel_le`, `ProbabilityTheory.tendsto_boltzmannTempMeasure_sublevel_one`, `ProbabilityTheory.tendsto_boltzmannTempMeasure_restrict_sublevel_one_of_isCompact`.
- **Inhomogeneous simulated annealing Markov chains**: `ProbabilityTheory.inhomogeneousMarkovKernel`, `ProbabilityTheory.isMarkovKernel_inhomogeneousMarkovKernel`, `ProbabilityTheory.saStageKernel`, `ProbabilityTheory.isMarkovKernel_saStageKernel`, `ProbabilityTheory.sublevel_prob_ge_of_tvDist_boltzmannTempMeasure`, `ProbabilityTheory.tendsto_sublevel_one_of_tendsto_tvDist_boltzmannTempMeasure`.
- **Non-vacuity and sharpness witnesses**: `ProbabilityTheory.boltzmannTempMeasure_Icc_sq_concentration_witness`, `ProbabilityTheory.not_tendsto_boltzmannTempMeasure_dirac_sublevel_one`.

**Literature-linked results**

- *theorem, close match* — Metropolis-Hastings reversibility and ergodicity for Boltzmann-Gibbs measures together with low-temperature concentration on minimal sublevel sets. (39 declarations; Hajek 1988; Geman & Geman 1993; Tierney 1994)

**Sources**: [Robert & Casella 2004](https://doi.org/10.1007/978-1-4757-4145-2), *Monte Carlo Statistical Methods*; [Liu 2004](https://doi.org/10.1007/978-0-387-76371-2), *Monte Carlo Strategies in Scientific Computing*; [Hajek 1988](https://doi.org/10.1287/moor.13.2.311), *Cooling Schedules for Optimal Annealing*; [Geman & Geman 1993](https://doi.org/10.1080/02664769300000058), *Stochastic Relaxation, Gibbs Distributions and the Bayesian Restoration of Images*; [Tierney 1994](https://doi.org/10.1214/aos/1176325750), *Markov Chains for Exploring Posterior Distributions*


### Sample Allocation and Reuse Optimality for Second-Order Boosted Monte Carlo Estimators

`PaperLib.Probability.MonteCarlo.BoostedAllocation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/BoostedAllocation.lean) · 40 public theorems · 17 definitions · 998 lines

Given a second-order Alfonsi–Bally random-grid boosted semigroup approximation $\widehat{\mathcal{P}}^{2, n}(Q) = Q_1^n + \sum_{k=0}^{n-1} Q_1^{n-1-k}(Q_2^n - Q_1) Q_1^k$, its linear evaluation can be estimated either from independent coarse and fine-correction sample blocks ($\Theta_{\mathrm{I}}$) or by reusing coarse trajectories inside the coupled fine-correction block ($\Theta_{\mathrm{D}}$). This module develops both estimators, their exact Bochner expectations and variances, closed-form Cauchy–Schwarz optimal sample allocations, and strict computational cost dominance of sample reuse under nonpositive coarse–correction covariance, all proved under standard Lean axioms:

1. **Independent and sample-reusing boosted estimators, variances, costs, and allocations**: empirical estimators `PaperLib.ProbabilityTheory.boostedIndepEstimator` and `PaperLib.ProbabilityTheory.boostedDepEstimator` built on `ProbabilityTheory.mcSampleMean`, theoretical variance and cost functionals (`PaperLib.ProbabilityTheory.boostedIndepVariance`, `PaperLib.ProbabilityTheory.boostedIndepCost`, `PaperLib.ProbabilityTheory.boostedDepVariance`, `PaperLib.ProbabilityTheory.boostedDepCost`), and continuous optimal sample allocations (`PaperLib.ProbabilityTheory.boostedIndepOptM1`, `PaperLib.ProbabilityTheory.boostedIndepOptM2`, `PaperLib.ProbabilityTheory.boostedDepOptM1`, `PaperLib.ProbabilityTheory.boostedDepOptM2`).
2. **Bochner expectations, random-grid bridges, and exact variance formulas**: expectation identities `PaperLib.ProbabilityTheory.integral_boostedIndepEstimator_eq` and `PaperLib.ProbabilityTheory.integral_boostedDepEstimator_eq`, unbiasedness bridges to `ProbabilityTheory.randomGridBoostedOp` via `ProbabilityTheory.eval_randomGridBoostedOp_two_eq_add_integral`, and exact probability-space variance formulas `PaperLib.ProbabilityTheory.variance_boostedIndepEstimator_eq` and `PaperLib.ProbabilityTheory.variance_boostedDepEstimator_eq`.
3. **Global sample-allocation optimality and strict cost dominance**: variance attainment, closed forms, and global Cauchy–Schwarz cost optimality for both regimes, together with strict cost dominance `PaperLib.ProbabilityTheory.boostedDepCost_opt_lt_boostedIndepCost_opt` when $\Gamma \le 0$ and a concrete probability-space existence theorem `PaperLib.ProbabilityTheory.exists_variance_boostedDepEstimator_lt_indep`.

**Main definitions**

- `PaperLib.ProbabilityTheory.boostedIndepEstimator`, `PaperLib.ProbabilityTheory.boostedDepEstimator`: independent-block and sample-reusing second-order boosted Monte Carlo estimators.
- `PaperLib.ProbabilityTheory.boostedIndepVariance`, `PaperLib.ProbabilityTheory.boostedIndepCost`, `PaperLib.ProbabilityTheory.boostedDepVariance`, `PaperLib.ProbabilityTheory.boostedDepCost`: theoretical variance and computational cost functionals for both regimes.
- `PaperLib.ProbabilityTheory.boostedIndepOptM1`, `PaperLib.ProbabilityTheory.boostedIndepOptM2`, `PaperLib.ProbabilityTheory.boostedDepOptM1`, `PaperLib.ProbabilityTheory.boostedDepOptM2`: continuous Cauchy–Schwarz optimal sample allocations for target tolerance $\varepsilon$.

**Main results**

- `PaperLib.ProbabilityTheory.integrable_boostedIndepEstimator`, `PaperLib.ProbabilityTheory.integrable_boostedDepEstimator`, `PaperLib.ProbabilityTheory.memLp_boostedIndepEstimator`, `PaperLib.ProbabilityTheory.memLp_boostedDepEstimator`: Bochner integrability and $L^p$ closure.
- `PaperLib.ProbabilityTheory.integral_boostedIndepEstimator_eq`, `PaperLib.ProbabilityTheory.integral_boostedDepEstimator_eq`, `PaperLib.ProbabilityTheory.integral_boostedIndepEstimator_eq_eval_randomGridBoostedOp_two`, `PaperLib.ProbabilityTheory.integral_boostedDepEstimator_eq_eval_randomGridBoostedOp_two`: Bochner expectation identities and unbiasedness bridges to `randomGridBoostedOp`.
- `PaperLib.ProbabilityTheory.variance_boostedIndepEstimator_eq`, `PaperLib.ProbabilityTheory.variance_boostedDepEstimator_eq`: exact probability-space variance formulas for independent-block and sample-reusing estimators.
- `PaperLib.ProbabilityTheory.boostedIndepVariance_opt_eq`, `PaperLib.ProbabilityTheory.boostedIndepCost_opt_eq`, `PaperLib.ProbabilityTheory.boostedIndepCost_opt_le`: exact variance attainment, closed-form cost, and global optimality in the independent-sample regime.
- `PaperLib.ProbabilityTheory.boostedDepOptM2_le_boostedDepOptM1`, `PaperLib.ProbabilityTheory.boostedDepVariance_opt_eq`, `PaperLib.ProbabilityTheory.boostedDepCost_opt_eq`, `PaperLib.ProbabilityTheory.boostedDepCost_opt_le`, `PaperLib.ProbabilityTheory.boostedDepCost_opt_lt_boostedIndepCost_opt`, `PaperLib.ProbabilityTheory.exists_variance_boostedDepEstimator_lt_indep`: feasibility ordering, variance attainment, global optimality, strict cost dominance of sample reuse, and a concrete finite probability space exhibiting strict variance reduction.

**Literature-linked results**

- *theorem, close match* — Exact Bochner expectations and variances, Cauchy-Schwarz optimal sample allocations, and strict computational cost dominance of trajectory reuse. (40 declarations; Talay & Tubaro 1990; Giles 2008; Giles 2015)

**Sources**: [Glasserman 2003](https://doi.org/10.1007/978-0-387-21617-1), *Monte Carlo Methods in Financial Engineering*; [Asmussen & Glynn 2007](https://doi.org/10.1007/978-0-387-69033-9), *Stochastic Simulation: Algorithms and Analysis*; [Talay & Tubaro 1990](https://doi.org/10.1080/07362999008809220), *Expansion of the Global Error for Numerical Schemes Solving Stochastic Differential Equations*; [Giles 2008](https://doi.org/10.1287/opre.1070.0496), *Multilevel Monte Carlo Path Simulation*; [Giles 2015](https://doi.org/10.1017/s096249291500001x), *Multilevel Monte Carlo Methods*


### Affine Estimator Mixing and Control Variate Variance Reduction

`PaperLib.Probability.MonteCarlo.ControlVariate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/ControlVariate.lean) · 60 public theorems · 7 definitions · 863 lines

Flags: 4 formalization caveats

This module develops general affine two-estimator mixing and optimal control variate variance reduction (Ross, *Simulation*, 6th ed., Chapter 9) for real-valued square-integrable random variables under probability measures (`ProbabilityTheory.variance`, `ProbabilityTheory.covariance`) and their finite-sample empirical counterparts (`ProbabilityTheory.sampleVariance`, `ProbabilityTheory.sampleCovariance`):

1. **Affine mixing combinator**: `ProbabilityTheory.affineMix` (`_def`, endpoint and diagonal simplifications `_zero_left`, `_one_left`, `_self`, symmetry `_sub_one_comm`, control-variate shifts `_eq_add_mul_sub` and `_eq_sub_mul_sub`, target-error decomposition `_sub_target`, and translation/scaling equivariance).
2. **Population expectation, unbiasedness, and quadratic variance calculus**: linearity of Bochner integration (`ProbabilityTheory.integral_affineMix`), preservation of unbiasedness across all affine weights (`ProbabilityTheory.integral_affineMix_eq_of_eq`), $L^p$ integrability closure (`ProbabilityTheory.memLp_affineMix`), difference-variance expansion (`ProbabilityTheory.variance_sub_eq`), and exact bilinear and quadratic expansions of mixed variance (`ProbabilityTheory.variance_affineMix`, `ProbabilityTheory.variance_affineMix_quadratic`).
3. **Optimal mixing weights and unconditional global variance minimization**: `ProbabilityTheory.optimalMixWeight` and `ProbabilityTheory.optimalScaledMixWeight` (`_def`, `ProbabilityTheory.optimalScaledMixWeight_eq_optimalMixWeight_div`), completion of the square (`ProbabilityTheory.variance_affineMix_sub_optimalMixWeight`), unconditional global optimality (`ProbabilityTheory.variance_affineMix_optimalMixWeight_le`, valid even when $\mathrm{Var}_\mu(X - Y) = 0$), endpoint dominance (`_le_left`, `_le_right`, `_lt_left`, `_lt_right`), closed-form minimum variance (`ProbabilityTheory.variance_affineMix_optimalMixWeight_eq`, `ProbabilityTheory.variance_affineMix_optimalMixWeight_eq_sub`), strict uniqueness under $0 < \mathrm{Var}_\mu(X - Y)$ (`ProbabilityTheory.variance_affineMix_eq_min_iff`), extrapolation characterizations (`ProbabilityTheory.one_lt_optimalMixWeight_iff`, `ProbabilityTheory.optimalMixWeight_lt_zero_iff`, `ProbabilityTheory.optimalMixWeight_mem_Icc_iff`), and scaled optimality (`ProbabilityTheory.variance_affineMix_optimalScaledMixWeight_le`).
4. **Empirical sample-moment counterparts and discrete-uniform bridge**: `ProbabilityTheory.optimalSampleMixWeight`, `ProbabilityTheory.optimalScaledSampleMixWeight`, `ProbabilityTheory.sampleMean_affineMix`, `ProbabilityTheory.centerVec_affineMix`, `ProbabilityTheory.sampleVariance_affineMix`, `ProbabilityTheory.sampleVariance_affineMix_quadratic`, `ProbabilityTheory.sampleVariance_affineMix_optimalSampleMixWeight_le`, `ProbabilityTheory.sampleVariance_affineMix_optimalSampleMixWeight_eq`, `ProbabilityTheory.sampleVariance_affineMix_eq_min_iff`, `ProbabilityTheory.sampleVariance_affineMix_optimalScaledSampleMixWeight_le`, and discrete uniform bridges (`ProbabilityTheory.variance_uniformOn_univ_eq_sampleVariance`, `ProbabilityTheory.covariance_uniformOn_univ_eq_sampleCovariance`, `ProbabilityTheory.optimalMixWeight_uniformOn_univ_eq_optimalSampleMixWeight`).
5. **Non-degenerate extrapolation and sharpness witnesses**: concrete three-point witnesses on `Fin 3` establishing strict variance reduction with extrapolated optimal weight $\alpha^* = 3 / 2 > 1$ when $\mathrm{Cov}(X, Y) > \mathrm{Var}(X) > 0$ (`ProbabilityTheory.exists_extrapolated_optimalSampleMixWeight_strict_reduction`, `ProbabilityTheory.exists_extrapolated_optimalMixWeight_strict_reduction`) and non-uniqueness when $\mathrm{Var}_\mu(X - Y) = 0$ on a non-constant estimator (`ProbabilityTheory.exists_nonunique_affineMix_minimizer_of_variance_sub_eq_zero`).

**Main declarations**

- `ProbabilityTheory.affineMix`, `ProbabilityTheory.optimalMixWeight`, `ProbabilityTheory.optimalScaledMixWeight`, `ProbabilityTheory.optimalSampleMixWeight`, `ProbabilityTheory.optimalScaledSampleMixWeight`.
- `ProbabilityTheory.integral_affineMix`, `ProbabilityTheory.integral_affineMix_eq_of_eq`, `ProbabilityTheory.memLp_affineMix`, `ProbabilityTheory.variance_sub_eq`, `ProbabilityTheory.variance_affineMix`, `ProbabilityTheory.variance_affineMix_quadratic`.
- `ProbabilityTheory.variance_affineMix_optimalMixWeight_le`, `ProbabilityTheory.variance_affineMix_optimalMixWeight_le_left`, `ProbabilityTheory.variance_affineMix_optimalMixWeight_le_right`, `ProbabilityTheory.variance_affineMix_optimalMixWeight_eq`, `ProbabilityTheory.variance_affineMix_eq_min_iff`, `ProbabilityTheory.optimalScaledMixWeight_eq_optimalMixWeight_div`, `ProbabilityTheory.variance_affineMix_optimalScaledMixWeight_le`.
- `ProbabilityTheory.sampleVariance_affineMix`, `ProbabilityTheory.sampleVariance_affineMix_optimalSampleMixWeight_le`, `ProbabilityTheory.sampleVariance_affineMix_optimalSampleMixWeight_eq`, `ProbabilityTheory.sampleVariance_affineMix_eq_min_iff`, `ProbabilityTheory.variance_uniformOn_univ_eq_sampleVariance`, `ProbabilityTheory.covariance_uniformOn_univ_eq_sampleCovariance`.
- `ProbabilityTheory.exists_extrapolated_optimalSampleMixWeight_strict_reduction`, `ProbabilityTheory.exists_extrapolated_optimalMixWeight_strict_reduction`, `ProbabilityTheory.exists_nonunique_affineMix_minimizer_of_variance_sub_eq_zero`.

**Literature-linked results**

- *theorem, close match* — Unbiasedness preservation, quadratic variance expansions, and global population and empirical variance minimization for optimal control-variate mixing. (60 declarations; Rubinstein & Kroese 2016; Robert & Casella 2004; Glynn & Iglehart 1989)

**Sources**: [Asmussen & Glynn 2007](https://doi.org/10.1007/978-0-387-69033-9), *Stochastic Simulation: Algorithms and Analysis*; [Glasserman 2003](https://doi.org/10.1007/978-0-387-21617-1), *Monte Carlo Methods in Financial Engineering*; [Rubinstein & Kroese 2016](https://doi.org/10.1002/9781118631980), *Simulation and the Monte Carlo Method*; [Robert & Casella 2004](https://doi.org/10.1007/978-1-4757-4145-2), *Monte Carlo Statistical Methods*; [Glynn & Iglehart 1989](https://doi.org/10.1287/mnsc.35.11.1367), *Importance Sampling for Stochastic Simulations*


### Covariance-Adapted Gaussian Random-Walk Metropolis–Hastings Kernels

`PaperLib.Probability.MonteCarlo.CovGaussianRWMH` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/CovGaussianRWMH.lean) · 22 public theorems · 2 definitions · 1,102 lines

This module develops total-variation Lipschitz stability and uniform small-set Doeblin minorization for covariance-adapted Gaussian random-walk Metropolis–Hastings (RWMH) kernels on `EuclideanSpace ℝ ι`, following Vihola (2011).

**Main declarations**

- **Covariance-adapted Gaussian RWMH kernel**: `ProbabilityTheory.covGaussianRWStepPDF`, `ProbabilityTheory.covGaussianRWMHKernel`, Markov, reversibility, stationarity, and support preservation (`ProbabilityTheory.covGaussianRWMHKernel_apply_support_compl`, `ProbabilityTheory.covGaussianRWMHKernel_comp_apply_compl_eq_zero`).
- **TV contraction for accept–reject and symmetric MH kernels**: `ProbabilityTheory.tvDist_acceptRejectKernel_le` and `ProbabilityTheory.tvDist_mhKernel_le_proposal_of_symm`.
- **Exact Gaussian KL divergence**: `ProbabilityTheory.klDiv_multivariateGaussian_zero`.
- **TV-Lipschitz bound (Vihola Proposition 26(i))**: `ProbabilityTheory.tvDist_multivariateGaussian_zero_le_frobenius` and `ProbabilityTheory.tvDist_covGaussianRWMHKernel_le_frobenius`.
- **Uniform small-set Doeblin minorization (Vihola Theorem 7)**: `ProbabilityTheory.isSmallSetDoeblinMinorized_covGaussianRWMHKernel`.
- **Non-vacuity and sharpness witnesses**: `ProbabilityTheory.exists_covGaussianRWMHKernel_doeblin_witness` and `ProbabilityTheory.exists_tvDist_covGaussian_unbounded_without_lower_bound`.

**Literature-linked results**

- *theorem, exact match* — Gaussian Kullback-Leibler divergence formula, Frobenius total-variation Lipschitz stability, and Vihola's uniform small-set Doeblin minorization for covariance-adapted Gaussian RWMH. (22 declarations; Vihola 2011; Vihola 2012; Haario, Saksman & Tamminen 2001)

**Sources**: [Meyn & Tweedie 1993](https://doi.org/10.1007/978-1-4471-3267-7), *Markov Chains and Stochastic Stability*; [Robert & Casella 2004](https://doi.org/10.1007/978-1-4757-4145-2), *Monte Carlo Statistical Methods*; [Vihola 2011](https://doi.org/10.1016/j.spa.2011.08.006), *On the Stability and Ergodicity of Adaptive Scaling Metropolis Algorithms*; [Vihola 2012](https://doi.org/10.1007/s11222-011-9269-5), *Robust Adaptive Metropolis Algorithm with Coerced Acceptance Rate*; [Haario, Saksman & Tamminen 2001](https://doi.org/10.2307/3318737), *An Adaptive Metropolis Algorithm*


### Two-Stage Christen–Fox Delayed-Acceptance Markov Chain Monte Carlo

`PaperLib.Probability.MonteCarlo.DelayedAcceptance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/DelayedAcceptance.lean) · 33 public theorems · 4 definitions · 663 lines

Flags: 1 formalization caveat

When evaluating a fine-resolution unnormalized target density $\widetilde{\pi} : \Theta \to [0, \infty]$ at every Markov chain Monte Carlo proposal is computationally expensive, Christen and Fox's two-stage Delayed-Acceptance scheme first screens candidates through an inexpensive Stage-1 kernel $K_1$ reversible with respect to a surrogate measure $\widehat{\mu}(\mathrm{d}\theta) = \widehat{\pi}(\theta)\,\nu(\mathrm{d}\theta)$, and evaluates $\widetilde{\pi}$ only on proposals accepted by $K_1$:

1. **Stage-2 Delayed-Acceptance ratios, effective Stage-1 density, and Delayed-Acceptance kernel**: the Stage-2 acceptance probability `ProbabilityTheory.delayedAcceptanceProb`, the effective Stage-1 off-diagonal proposal density `ProbabilityTheory.effectiveStageOneDensity`, and the two-stage Delayed-Acceptance transition kernel `ProbabilityTheory.delayedAcceptanceKernel`.
2. **Cross-balance identities and Stage-2 proposal cancellation**: unit bounds, self-density reduction `ProbabilityTheory.delayedAcceptanceProb_self_density`, pointwise cross-balance `ProbabilityTheory.mul_delayedAcceptanceProb_eq_min` and `ProbabilityTheory.cross_balance_delayedAcceptanceProb`, importance-weight balance `ProbabilityTheory.div_mul_delayedAcceptanceProb_comm`, and exact cancellation of the Stage-1 effective density inside the Stage-2 Metropolis–Hastings ratio `ProbabilityTheory.mhAcceptProb_effectiveStageOneDensity_eq_delayedAcceptanceProb`.
3. **Christen–Fox kernel-level reversibility, stationarity, and continuum witnesses**: self-density identity `ProbabilityTheory.delayedAcceptanceKernel_self_density`, Markov preservation `ProbabilityTheory.isMarkovKernel_delayedAcceptanceKernel`, detailed balance `ProbabilityTheory.isReversible_delayedAcceptanceKernel` and stationarity `ProbabilityTheory.invariant_delayedAcceptanceKernel` under $\nu$-almost-everywhere support domination $\widehat{\pi}(\theta) = 0 \implies \widetilde{\pi}(\theta) = 0$, rescaled and `ProbabilityTheory.normalizedDensityMeasure` variants, specialization to `ProbabilityTheory.mhKernel`, a continuum witness on $\mathbb{R}$ over `TauCeti.Probability.uniformMeasure 0 1`, and a counterexample demonstrating the sharpness of the support-domination hypothesis.

**Main declarations**

- `ProbabilityTheory.delayedAcceptanceProb`, `ProbabilityTheory.effectiveStageOneDensity`, `ProbabilityTheory.delayedAcceptanceKernel`.
- `ProbabilityTheory.delayedAcceptanceProb_le_one`, `ProbabilityTheory.delayedAcceptanceProb_self_density`, `ProbabilityTheory.mul_delayedAcceptanceProb_eq_min`, `ProbabilityTheory.cross_balance_delayedAcceptanceProb`, `ProbabilityTheory.div_mul_delayedAcceptanceProb_comm`, `ProbabilityTheory.mhAcceptProb_effectiveStageOneDensity_eq_delayedAcceptanceProb`.
- `ProbabilityTheory.delayedAcceptanceKernel_self_density`, `ProbabilityTheory.isMarkovKernel_delayedAcceptanceKernel`, `ProbabilityTheory.isReversible_delayedAcceptanceKernel`, `ProbabilityTheory.invariant_delayedAcceptanceKernel`, `ProbabilityTheory.isReversible_delayedAcceptanceKernel_smul`, `ProbabilityTheory.invariant_delayedAcceptanceKernel_smul`, `ProbabilityTheory.isReversible_delayedAcceptanceKernel_normalizedDensityMeasure`, `ProbabilityTheory.invariant_delayedAcceptanceKernel_normalizedDensityMeasure`, `ProbabilityTheory.isReversible_delayedAcceptanceKernel_mhKernel`, `ProbabilityTheory.invariant_delayedAcceptanceKernel_mhKernel`.
- `ProbabilityTheory.continuumWitnessTargetDensity`, `ProbabilityTheory.continuum_delayedAcceptanceKernel_witness`, `ProbabilityTheory.not_isReversible_delayedAcceptanceKernel_dirac_zero_density`.

**Literature-linked results**

- *theorem, exact match* — Pointwise cross-balance, Stage-1 proposal density cancellation, and detailed balance and target invariance of Christen-Fox delayed-acceptance kernels. (33 declarations; Christen & Fox 2005; Tierney 1998; Hastings 1970)

**Sources**: [Robert & Casella 2004](https://doi.org/10.1007/978-1-4757-4145-2), *Monte Carlo Statistical Methods*; [Brooks, Gelman, Jones & Meng 2011](https://doi.org/10.1201/b10905), *Handbook of Markov Chain Monte Carlo*; [Christen & Fox 2005](https://doi.org/10.1198/106186005x76983), *Markov Chain Monte Carlo Using an Approximation*; [Tierney 1998](https://doi.org/10.1214/aoap/1027961031), *A Note on Metropolis-Hastings Kernels for General State Spaces*; [Hastings 1970](https://doi.org/10.1093/biomet/57.1.97), *Monte Carlo Sampling Methods Using Markov Chains and Their Applications*


### Unbounded Geometric Retry and Terminating Radix-B Fractional Comparison

`PaperLib.Probability.MonteCarlo.DiscreteRejection.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/DiscreteRejection/Basic.lean) · 77 public theorems · 19 definitions · 1,411 lines

This module develops exact discrete rejection-sampling primitives in the `PMF` and `ProbabilityTheory` namespaces on top of `PaperLib.Probability.ProbabilityMassFunction.Subdistribution`:

1. **Unbounded geometric retry (`PMF.retryPMF`)**: given `μ : PMF (Option α)` with strict positive acceptance probability (`μ none < 1`), `PMF.retryPMF μ hacc` normalizes `μ (some a)` by `1 - μ none`, connects directly to `PMF.filter`, and proves pointwise convergence of the finite-horizon retry distribution `PMF.firstSome r μ` from `PaperLib.Probability.ProbabilityMassFunction.Subdistribution` to `PMF.retryPMF μ hacc`, along with exact finite-horizon truncation residuals, `Bool × α` trial conditioning (`PMF.optionOfBoolProd`), randomized acceptance kernels (`PMF.rejectionTrialPMF`), and acceptance-predicate filtering (`PMF.acceptPredOptionPMF`).
2. **Terminating radix-$B$ fractional comparison**: big-endian radix-$B$ digit extraction (`ProbabilityTheory.radixDigit`, `ProbabilityTheory.radixDigits`), positional value (`ProbabilityTheory.radixDigitVal`, `ProbabilityTheory.radixFracEval`), the canonical bijection `(Fin D → Fin B) ≃ Fin (B ^ D)` (`ProbabilityTheory.radixDigitValEquiv`) and exact prefix counts, the sequential early-exit digit comparison loop (`ProbabilityTheory.radixCompareStepPMF`, `ProbabilityTheory.radixCompareLoopPMF`) over uniform digits `PMF.uniformFin B hB`, exact coupling to `PMF.iidPMF`, exact Bernoulli acceptance probability `(radixDigitVal B D d) / B ^ D`, dyadic rational fractional-part representation (`ProbabilityTheory.dyadicFractDigit`, `ProbabilityTheory.radixFracEval_dyadicFractDigit`), worst-case step bound `≤ D`, and exact expected step count $\sum_{k=0}^{D-1} B^{-k} \le B / (B - 1) \le 2$ for $B \ge 2$.
3. **Non-vacuity and sharpness witnesses**: concrete `Fin 2` biased retry witness, concrete base-$4$ two-digit radix comparison witness, negative dyadic rational fractional-part witness, and combined rejection-with-radix-comparison witness on `Fin 2`.

**Main declarations**

- `PMF.retryPMF`, `PMF.retryPMF_def`, `PMF.retryPMF_apply`, `PMF.retryPMF_toReal_apply`, `PMF.map_some_retryPMF_eq_filter`, `PMF.retryPMF_eq_map_filter`, `PMF.tendsto_firstSome_none_zero`, `PMF.tendsto_firstSome_some_retryPMF`, `PMF.toReal_retryPMF_sub_firstSome_some`, `PMF.tsum_toReal_retryPMF_sub_firstSome_some`.
- `PMF.optionOfBoolProd`, `PMF.retryPMF_optionOfBoolProd_apply`, `PMF.retryPMF_optionOfBoolProd_eq_map_filter`, `PMF.coinPMF`, `PMF.rejectionTrialPMF`, `PMF.retryPMF_rejectionTrialPMF_apply`, `PMF.retryPMF_rejectionTrialPMF_eq_target`, `PMF.retryPMF_rejectionTrialPMF_eq_target_of_envelope`, `PMF.acceptPredOptionPMF`, `PMF.retryPMF_acceptPredOptionPMF_eq_map_filter`.
- `PMF.uniformFin`, `ProbabilityTheory.radixDigit`, `ProbabilityTheory.radixDigits`, `ProbabilityTheory.radixDigitVal`, `ProbabilityTheory.radixFracEval`, `ProbabilityTheory.radixDigitVal_lt`, `ProbabilityTheory.radixDigitValEquiv`, `ProbabilityTheory.card_filter_radixDigitVal_lt`.
- `ProbabilityTheory.radixCompareStepPMF`, `ProbabilityTheory.radixCompareLoopPMF`, `ProbabilityTheory.radixCompareEval`, `ProbabilityTheory.radixCompareLoopPMF_eq_map_iidPMF`, `ProbabilityTheory.mem_support_radixCompareLoopPMF_steps_le`, `ProbabilityTheory.map_fst_radixCompareLoopPMF_true`, `ProbabilityTheory.tsum_steps_radixCompareLoopPMF`, `ProbabilityTheory.tsum_steps_radixCompareLoopPMF_le`, `ProbabilityTheory.tsum_steps_radixCompareLoopPMF_le_two`, `ProbabilityTheory.dyadicFractDigit`, `ProbabilityTheory.radixFracEval_dyadicFractDigit`, `ProbabilityTheory.map_fst_radixCompareLoopPMF_dyadicFractDigit`.
- `PMF.exists_biased_retryPMF_witness`, `ProbabilityTheory.exists_radixCompareLoopPMF_four_witness`, `ProbabilityTheory.exists_dyadicFract_neg_witness`, `PMF.exists_rejection_radix_witness`.

**Literature-linked results**

- *theorem, close match* — Exact target normalization of unbounded geometric retry, finite-horizon truncation decay, and exact Bernoulli acceptance and step-count bounds for radix-B digit comparison. (77 declarations; Knuth & Yao 1976; Kronmal & Peterson 1979; Robert & Casella 2004)

**Sources**: [Devroye 1986](https://doi.org/10.1007/978-1-4613-8643-8), *Non-Uniform Random Variate Generation*; [Asmussen & Glynn 2007](https://doi.org/10.1007/978-0-387-69033-9), *Stochastic Simulation: Algorithms and Analysis*; [Knuth & Yao 1976](https://openalex.org/W2996041333), *The Complexity of Nonuniform Random Number Generation*; [Kronmal & Peterson 1979](https://doi.org/10.1080/00031305.1979.10482697), *On the Alias Method for Generating Random Variables from a Discrete Distribution*; [Robert & Casella 2004](https://doi.org/10.1007/978-1-4757-4145-2), *Monte Carlo Statistical Methods*


### Stopped Trace Law and Wald Cost Identities for Geometric Retry Sampling

`PaperLib.Probability.MonteCarlo.DiscreteRejection.GeometricCost` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/DiscreteRejection/GeometricCost.lean) · 72 public theorems · 16 definitions · 1,449 lines

This module models full stopped execution traces of unbounded geometric retry sampling over an arbitrary round state space `β : Type*` without finiteness or countability assumptions, and derives exact Wald-type cost identities, event-entry bounds, and two-stage subroutine cost theorems in the `PMF` and `ProbabilityTheory` namespaces:

1. **Stopped execution traces (`PMF.RetryTrace`, `PMF.retryTracePMF`)**:
- `PMF.RetryTrace β := Σ k : ℕ, (Fin k → β) × β` represents `k` rejected rounds followed by one accepting round (`PMF.traceLength t = t.1 + 1`, `PMF.traceAccept t = t.2.2`).
- `PMF.traceCost cost t` sums an arbitrary per-round nonnegative cost `cost : β → ℝ` over all `t.1 + 1` rounds, and `PMF.traceEventCount S t` counts entries into `S : Set β` across both rejected and accepted rounds.
- `PMF.geometricPMF` constructs the geometric `PMF` on `ℕ` for `0 < p ≤ 1` and bridges via `PMF.toMeasure` to `ProbabilityTheory.geometricMeasure`.
- `PMF.retryTracePMF round decode hacc` samples the failure count geometrically, draws `k` i.i.d. failing rounds via `PMF.iidPMF` conditioned on `{b | decode b = none}` (handling zero failure probability smoothly), and draws the accepting round conditioned on `{b | (decode b).isSome}`, with exact pointwise evaluations and marginals matching `ProbabilityTheory.geometricMeasure` and `PMF.retryPMF`.
2. **Exact Wald / geometric-stopping cost identities**:
- Via `ℝ≥0∞`-expectation linearity (`PMF.tsum_traceCost_ennreal_retryTracePMF`), proves summability (`PMF.summable_traceCost_retryTracePMF`) and the exact identity `PMF.tsum_traceCost_retryTracePMF`: `∑' t, (retryTracePMF round decode hacc t).toReal * traceCost cost t =` `(∑' b, (round b).toReal * cost b) / (1 - (round.map decode none).toReal)`.
- Specializes to bounded costs, total round counts (`PMF.tsum_traceLength_retryTracePMF`, bridged to `ProbabilityTheory.tsum_add_one_mul_geometricMeasure`), and event-entry counts (`PMF.tsum_traceEventCount_retryTracePMF`, `PMF.tsum_traceEventCount_retryTracePMF_le`).
- Proves two-stage subroutine expected cost theorems (`PMF.tsum_traceCost_bind_inner`, `PMF.tsum_traceCost_bind_inner_of_bdd`) for `outer.bind inner` with `Option α × ℕ` steps.
3. **Non-vacuity and sharpness witnesses**:
- Concrete `Fin 3` event-entry witness separating `PMF.traceEventCount` from failure-only counts when accepting outcomes also lie inside `S`.
- Concrete two-stage bounded-step witness.

**Main declarations**

- `PMF.RetryTrace`, `PMF.traceLength`, `PMF.traceAccept`, `PMF.traceCost`, `PMF.traceEventCount`.
- `PMF.geometricPMF`, `PMF.geometricUnitInterval`, `PMF.toMeasure_geometricPMF`, `PMF.tsum_add_one_mul_geometricPMF`.
- `PMF.retryFailPMF`, `PMF.retryAcceptPMF`, `PMF.retryTracePMF`, `PMF.retryTracePMF_apply`, `PMF.retryTracePMF_toReal_apply`, `PMF.map_fst_retryTracePMF`, `PMF.toMeasure_map_fst_retryTracePMF`, `PMF.map_traceAccept_retryTracePMF`, `PMF.map_decode_traceAccept_retryTracePMF`, `PMF.map_getD_decode_traceAccept_retryTracePMF`.
- `PMF.summable_traceCost_retryTracePMF`, `PMF.tsum_traceCost_retryTracePMF`, `PMF.tsum_traceCost_retryTracePMF_of_bdd`, `PMF.tsum_traceLength_retryTracePMF`, `PMF.tsum_traceLength_retryTracePMF_eq_tsum_geometricMeasure`, `PMF.tsum_traceEventCount_retryTracePMF`, `PMF.tsum_traceEventCount_retryTracePMF_le`, `PMF.tsum_traceCost_bind_inner`, `PMF.tsum_traceCost_bind_inner_of_bdd`.
- `PMF.exists_retryTracePMF_event_entry_witness`, `PMF.exists_twoStage_bounded_step_witness`.

**Literature-linked results**

- *theorem, close match* — Exact geometric marginals, accepted-output laws, Wald expected-cost identities, event-entry bounds, and two-stage subroutine cost formulas for retry traces. (72 declarations; Wald 1944; Knuth & Yao 1976; Kallenberg 2021)

**Sources**: [Devroye 1986](https://doi.org/10.1007/978-1-4613-8643-8), *Non-Uniform Random Variate Generation*; [Asmussen & Glynn 2007](https://doi.org/10.1007/978-0-387-69033-9), *Stochastic Simulation: Algorithms and Analysis*; [Wald 1944](https://doi.org/10.1214/aoms/1177731235), *On Cumulative Sums of Random Variables*; [Knuth & Yao 1976](https://openalex.org/W2996041333), *The Complexity of Nonuniform Random Number Generation*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Discrete Proposal Repair on Gaussian Partitions

`PaperLib.Probability.MonteCarlo.DiscreteRepair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/DiscreteRepair.lean) · 10 public theorems · 1 definitions · 791 lines

Flags: 1 formalization caveat

This module develops discrete proposal repair on monotone partitions of a standard normal variate `Z ~ N(0, 1)` indexed by an arbitrary excluded subset `S ⊆ ℤ` with `0 < ∑'_{k ∈ S} π_k`:

1. The discrete acceptance probability `discreteRepairAcceptance` on `K = ⌊T_prop Z⌋`.
2. Measurability `measurable_discreteRepairAcceptance`, almost-everywhere bounds `ae_mem_Icc_discreteRepairAcceptance`, independence preservation `indepFun_discreteRepair_pair`, exact expectation `integral_discreteRepairAcceptance`, and residual-measure characterization `acceptanceResidualMeasure_discreteRepair`.
3. Direct non-recycled discrete proposal repair `hasLaw_discreteRepair` (pairing `K` accepted with probability `A` with an independent draw `R` proportional to `(π_k)_{k ∈ S}`), together with the uniform-recycled variant `hasLaw_discreteRepair_recycle`.
4. A concrete infinite-`S` non-vacuity witness `witness_discreteRepair_infiniteSet`.

**Main declarations**

- `ProbabilityTheory.discreteRepairAcceptance`, `discreteRepairAcceptance_def`, `discreteRepairAcceptance_apply`.
- `ProbabilityTheory.measurable_discreteRepairAcceptance`, `ProbabilityTheory.ae_mem_Icc_discreteRepairAcceptance`, `ProbabilityTheory.indepFun_discreteRepair_pair`, `ProbabilityTheory.integral_discreteRepairAcceptance`, `ProbabilityTheory.acceptanceResidualMeasure_discreteRepair`.
- `ProbabilityTheory.hasLaw_discreteRepair`, `ProbabilityTheory.hasLaw_discreteRepair_recycle`, `ProbabilityTheory.witness_discreteRepair_infiniteSet`.

**Literature-linked results**

- *theorem, close match* — Measurability, residual-measure characterization, and exact target-law recovery for non-recycled and uniform-recycled discrete Gaussian partition repair. (10 declarations; Kronmal & Peterson 1979; Marsaglia & Tsang 2000; Asmussen & Glynn 2007)

**Sources**: [Devroye 1986](https://doi.org/10.1007/978-1-4613-8643-8), *Non-Uniform Random Variate Generation*; [Robert & Casella 2004](https://doi.org/10.1007/978-1-4757-4145-2), *Monte Carlo Statistical Methods*; [Kronmal & Peterson 1979](https://doi.org/10.1080/00031305.1979.10482697), *On the Alias Method for Generating Random Variables from a Discrete Distribution*; [Marsaglia & Tsang 2000](https://doi.org/10.18637/jss.v005.i08), *The Ziggurat Method for Generating Random Variables*; [Asmussen & Glynn 2007](https://doi.org/10.1007/978-0-387-69033-9), *Stochastic Simulation: Algorithms and Analysis*


### Spectral $L^2$ Ergodicity of Everywhere-Positive Metropolis–Hastings Kernels

`PaperLib.Probability.MonteCarlo.Ergodicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/Ergodicity.lean) · 36 public theorems · 4 definitions · 1,060 lines

Topology-free, (under standard Lean axioms) $L^2$-spectral and total-variation ergodicity for Metropolis–Hastings kernels with everywhere-positive proposal densities on arbitrary $\sigma$-finite measurable spaces, with specialization to isotropic Gaussian random-walk MH on `EuclideanSpace ℝ ι`.

**Main declarations**

- **Abstract Hilbert-space spectral convergence**: `tendsto_pow_apply_one_sub_sq_zero`, `tendsto_pow_apply_zero_of_isSymmetric_of_norm_le_one`.
- **Reversible Markov $L^2$ operator**: `markovOpFun`, `markovOp`, `norm_markovOp_le`, `inner_markovOp_eq`, `integral_sq_sub_compProd_eq`, `integral_sq_add_compProd_eq`.
- **General MH $L^2$ and TV ergodicity**: `isProbabilityMeasure_normalizedDensityMeasure_ofReal`, `prod_absolutelyContinuous_compProd_mhKernel`, `tendsto_pow_markovOp_mhKernel_zero`, `tendsto_tvDist_pow_mhKernel_comp_zero_of_ac`, `acceptRejectRejectionProb_mhKernel_lt_one`, `abs_integral_sub_integral_le_mul_tvDist`, `tendsto_tvDist_pow_mhKernel_comp_zero`, `tendsto_tvDist_pow_mhKernel_apply_zero`, `tendsto_integral_pow_mhKernel_comp`.
- **Gaussian RWMH ergodicity & sharpness witnesses**: `gaussianRWStepPDF`, `gaussianRWMHKernel`, `isMarkovKernel_gaussianRWMHKernel`, `isReversible_gaussianRWMHKernel`, `invariant_gaussianRWMHKernel`, `tendsto_tvDist_pow_gaussianRWMHKernel_comp_zero`, `tendsto_tvDist_pow_gaussianRWMHKernel_apply_zero`, `tendsto_integral_pow_gaussianRWMHKernel_comp`, `tendsto_tvDist_pow_gaussianRWMHKernel_stdGaussian_fin1`, `not_tendsto_tvDist_pow_mhKernel_diagonal_bool`.

**Literature-linked results**

- *theorem, close match* — Spectral contraction convergence on Hilbert space and total-variation ergodicity for everywhere-positive proposal Metropolis-Hastings and Gaussian RWMH kernels. (36 declarations; Roberts & Tweedie 1996; Mengersen & Tweedie 1996; Tierney 1994; Roberts & Rosenthal 2004)

**Sources**: [Meyn & Tweedie 1993](https://doi.org/10.1007/978-1-4471-3267-7), *Markov Chains and Stochastic Stability*; [Robert & Casella 2004](https://doi.org/10.1007/978-1-4757-4145-2), *Monte Carlo Statistical Methods*; [Roberts & Tweedie 1996](https://doi.org/10.1093/biomet/83.1.95), *Geometric convergence and central limit theorems for multidimensional Hastings and Metropolis algorithms*; [Tierney 1994](https://doi.org/10.1214/aos/1176325750), *Markov Chains for Exploring Posterior Distributions*; [Roberts & Rosenthal 2004](https://doi.org/10.1214/154957804100000024), *General state space Markov chains and MCMC algorithms*; [Mengersen & Tweedie 1996](https://doi.org/10.1214/aos/1033066201), *Rates of Convergence of the Hastings and Metropolis Algorithms*


### Excursion Events, Importance Mixture, and Adler–Blanchet–Liu Estimator

`PaperLib.Probability.MonteCarlo.ExcursionImportance.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/ExcursionImportance/Basic.lean) · 68 public theorems · 10 definitions · 783 lines

Flags: 3 formalization caveats

General (non-Gaussian) foundation for the Adler–Blanchet–Liu importance-sampling estimator of finite-grid excursion probabilities: discrete marginal and grid excursion events, excursion counts, scalar relative bias, conditional mixture measure $\mathbb{Q}_T(b)$, estimator $\widehat{w}_T(b)$, restricted-measure representation, absolute continuity, a.e. bounds, change-of-measure formula, exact unbiasedness, exact second-moment identity, and $|T|^2 - 1$ relative variance bounds.

**Main declarations**

- `ProbabilityTheory.marginalExcursionEvent`, `ProbabilityTheory.gridExcursionEvent`, `ProbabilityTheory.excursionCount`, `ProbabilityTheory.relativeBias`, `ProbabilityTheory.marginalExcursionProb`, `ProbabilityTheory.gridExcursionProb`, `ProbabilityTheory.excursionMarginalSum`, `ProbabilityTheory.excursionSelectionWeight`, `ProbabilityTheory.excursionImportanceMeasure`, `ProbabilityTheory.excursionEstimator`.
- `ProbabilityTheory.excursionImportanceMeasure_eq_smul_sum_restrict`, `ProbabilityTheory.excursionImportanceMeasure_absolutelyContinuous`, `ProbabilityTheory.isProbabilityMeasure_excursionImportanceMeasure`, `ProbabilityTheory.ae_excursionCount_bounds_excursionImportanceMeasure`, `ProbabilityTheory.ae_excursionEstimator_bounds_excursionImportanceMeasure`, `ProbabilityTheory.memLp_excursionEstimator_excursionImportanceMeasure`.
- `ProbabilityTheory.integral_mul_excursionEstimator_excursionImportanceMeasure`, `ProbabilityTheory.integral_excursionEstimator_excursionImportanceMeasure`, `ProbabilityTheory.integral_sq_excursionEstimator_excursionImportanceMeasure`, `ProbabilityTheory.variance_excursionEstimator_le_card_sq_sub_one_mul`, `ProbabilityTheory.variance_excursionEstimator_div_sq_le_card_sq_sub_one`, `ProbabilityTheory.variance_excursionEstimator_div_sq_le_card_sq`, `ProbabilityTheory.variance_excursionEstimator_mul_sup'_sq_le`.

**Literature-linked results**

- *theorem, exact match* — Absolute continuity, change-of-measure unbiasedness, exact second-moment identity, and quadratic grid-size relative variance bounds for the Adler-Blanchet-Liu estimator. (68 declarations; Adler, Blanchet & Liu 2012; Blanchet & Glynn 2008; Glynn & Iglehart 1989)

**Sources**: [Asmussen & Glynn 2007](https://doi.org/10.1007/978-0-387-69033-9), *Stochastic Simulation: Algorithms and Analysis*; [Rubinstein & Kroese 2016](https://doi.org/10.1002/9781118631980), *Simulation and the Monte Carlo Method*; [Adler, Blanchet & Liu 2012](https://doi.org/10.1214/11-aap792), *Efficient Monte Carlo for High Excursions of Gaussian Random Fields*; [Blanchet & Glynn 2008](https://doi.org/10.1214/07-aap485), *Efficient Rare-Event Simulation for the Maximum of Heavy-Tailed Random Walks*; [Glynn & Iglehart 1989](https://doi.org/10.1287/mnsc.35.11.1367), *Importance Sampling for Stochastic Simulations*


### Chebyshev Replica Efficiency and Gaussian Excursion Importance Sampling

`PaperLib.Probability.MonteCarlo.ExcursionImportance.Gaussian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/ExcursionImportance/Gaussian.lean) · 18 public theorems · 0 definitions · 497 lines

This module develops general Chebyshev strong-efficiency replica bounds, their specialization to Adler–Blanchet–Liu excursion estimators, and threshold-uniform Gaussian excursion importance sampling:

1. **Chebyshev replica concentration and strong efficiency**: pairwise-independent replica tail bounds accounting for discretization relative bias $\beta_{\mathrm{rel}}(w, w_T)$, sample-size guarantees, and strict $<\alpha$ bounds under strict variance domination.
2. **Adler–Blanchet–Liu replica concentration**: specialization to identically distributed Adler–Blanchet–Liu replicas and measurable pushforwards of $\mathbb{Q}_T(b)$-distributed draws.
3. **Gaussian excursion importance sampling**: strict positivity of upper Gaussian tails `ProbabilityTheory.gaussianReal_real_Ioi_pos` and positive-variance Gaussian marginal excursion probabilities, threshold-uniform unbiasedness, relative variance $\le |T|^2 - 1$, and replica concentration for marginal Gaussian families and `ProbabilityTheory.IsGaussianProcess`, together with the linear Gaussian process family $X_j(x) = c_j x$ on $(\mathbb{R}, \mathcal{N}(m, v))$.

**Main declarations**

- `ProbabilityTheory.measureReal_abs_replicaMean_div_sub_one_gt_le_of_variance_le`, `ProbabilityTheory.measureReal_abs_replicaMean_div_sub_one_gt_le_alpha_of_variance_le`, `ProbabilityTheory.measureReal_abs_replicaMean_div_sub_one_gt_lt_of_variance_lt`, `ProbabilityTheory.measureReal_abs_replicaMean_div_sub_one_gt_le`, `ProbabilityTheory.measureReal_abs_replicaMean_div_sub_one_gt_le_alpha`, `ProbabilityTheory.measureReal_abs_replicaMean_div_sub_one_gt_lt`.
- `ProbabilityTheory.measureReal_abs_excursionReplicaMean_div_sub_one_gt_le`, `ProbabilityTheory.measureReal_abs_excursionReplicaMean_div_sub_one_gt_lt`, `ProbabilityTheory.measureReal_abs_excursionDrawMean_div_sub_one_gt_lt`.
- `ProbabilityTheory.gaussianReal_real_Ioi_pos`, `ProbabilityTheory.marginalExcursionProb_pos_of_hasGaussianLaw`, `ProbabilityTheory.excursionMarginalSum_pos_of_hasGaussianLaw`, `ProbabilityTheory.gridExcursionProb_pos_of_hasGaussianLaw`, `ProbabilityTheory.isProbabilityMeasure_excursionImportanceMeasure_of_hasGaussianLaw`, `ProbabilityTheory.integral_excursionEstimator_of_hasGaussianLaw`, `ProbabilityTheory.variance_excursionEstimator_div_sq_le_of_hasGaussianLaw`, `ProbabilityTheory.measureReal_abs_excursionReplicaMean_lt_of_hasGaussianLaw`, `ProbabilityTheory.excursionMarginalSum_pos_of_isGaussianProcess`, `ProbabilityTheory.gridExcursionProb_pos_of_isGaussianProcess`, `ProbabilityTheory.isProbabilityMeasure_excursionImportanceMeasure_of_isGaussianProcess`, `ProbabilityTheory.integral_excursionEstimator_of_isGaussianProcess`, `ProbabilityTheory.variance_excursionEstimator_div_sq_le_of_isGaussianProcess`, `ProbabilityTheory.gaussianProcess_excursion_unbiased_variance`, `ProbabilityTheory.measureReal_abs_excursionReplicaMean_lt_of_isGaussianProcess`, `ProbabilityTheory.isGaussianProcess_linear_gaussianReal`.

**Literature-linked results**

- *theorem, exact match* — Chebyshev strong-efficiency replica concentration bounds and threshold-uniform Gaussian process excursion importance-sampling guarantees. (18 declarations; Adler, Blanchet & Liu 2012; Blanchet & Glynn 2008)

**Sources**: [Asmussen & Glynn 2007](https://doi.org/10.1007/978-0-387-69033-9), *Stochastic Simulation: Algorithms and Analysis*; [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Adler, Blanchet & Liu 2012](https://doi.org/10.1214/11-aap792), *Efficient Monte Carlo for High Excursions of Gaussian Random Fields*; [Blanchet & Glynn 2008](https://doi.org/10.1214/07-aap485), *Efficient Rare-Event Simulation for the Maximum of Heavy-Tailed Random Walks*


### Extended One-Liner Distributions and Elementary Expression DAGs

`PaperLib.Probability.MonteCarlo.ExtendedOneLiner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/ExtendedOneLiner.lean) · 99 public theorems · 58 definitions · 1,246 lines

This module formalizes elementary expression directed acyclic graphs (DAGs) and $k$-simple probability distribution families generated by pushing forward $k$ independent standard uniform variates through elementary expressions:

1. **Elementary operators and acyclic expression DAGs**: `ProbabilityTheory.ElemUnaryOp`, `ProbabilityTheory.ElemBinaryOp`, `ProbabilityTheory.DagRef`, `ProbabilityTheory.DagNode`, `ProbabilityTheory.ExtendedOneLiner`, `ProbabilityTheory.ExtendedOneLiner.eval`, and joint measurability `ProbabilityTheory.ExtendedOneLiner.measurable_eval`.
2. **$k$-simple distribution families and probability-space bridges**: `ProbabilityTheory.IsKSimpleOn`, `ProbabilityTheory.IsKSimple`, `ProbabilityTheory.IsKSimpleOn.hasLaw`, and `ProbabilityTheory.IsKSimple.hasLaw`.
3. **Compositional DAG expression builders with node sharing (`letE`)**: `ProbabilityTheory.DagExpr`, `ProbabilityTheory.DagExpr.compile`, `ProbabilityTheory.DagExpr.eval`, `ProbabilityTheory.DagExpr.eval_compile`, `ProbabilityTheory.DagExpr.letE`, piecewise comparison indicators `DagExpr.indGt`, `DagExpr.indGe`, `DagExpr.iteGt`, `DagExpr.iteGe`, and elementary helpers `DagExpr.powPos`, `DagExpr.sqrtGuarded`, `DagExpr.maxDag`, `DagExpr.minDag`, and `DagExpr.posPart`.
4. **Canonical witnesses and $0$-simplicity sharpness**: `ProbabilityTheory.isKSimple_uniform`, `ProbabilityTheory.isKSimple_exponential`, `ProbabilityTheory.isKSimple_normal` ($2$-simple via Box–Muller), `ProbabilityTheory.eq_dirac_of_isZeroSimple`, and `ProbabilityTheory.not_isZeroSimple_uniform`.

**Main declarations**

- `ProbabilityTheory.ElemUnaryOp`, `ProbabilityTheory.ElemBinaryOp`, `ProbabilityTheory.DagRef`, `ProbabilityTheory.DagNode`, `ProbabilityTheory.ExtendedOneLiner`, `ProbabilityTheory.ExtendedOneLiner.eval`, `ProbabilityTheory.ExtendedOneLiner.measurable_eval`.
- `ProbabilityTheory.IsKSimpleOn`, `ProbabilityTheory.IsKSimple`, `ProbabilityTheory.IsKSimpleOn.hasLaw`, `ProbabilityTheory.IsKSimple.hasLaw`.
- `ProbabilityTheory.DagExpr`, `ProbabilityTheory.DagExpr.compile`, `ProbabilityTheory.DagExpr.eval`, `ProbabilityTheory.DagExpr.eval_compile`, `ProbabilityTheory.DagExpr.const`, `ProbabilityTheory.DagExpr.unif`, `ProbabilityTheory.DagExpr.param`, `ProbabilityTheory.DagExpr.letE`, `ProbabilityTheory.DagExpr.indGt`, `ProbabilityTheory.DagExpr.indGe`, `ProbabilityTheory.DagExpr.iteGt`, `ProbabilityTheory.DagExpr.iteGe`, `ProbabilityTheory.DagExpr.powPos`, `ProbabilityTheory.DagExpr.sqrtGuarded`, `ProbabilityTheory.DagExpr.maxDag`, `ProbabilityTheory.DagExpr.minDag`, `ProbabilityTheory.DagExpr.posPart`.
- `ProbabilityTheory.isKSimple_uniform`, `ProbabilityTheory.isKSimple_exponential`, `ProbabilityTheory.isKSimple_normal`, `ProbabilityTheory.isKSimple_gaussianReal`, `ProbabilityTheory.eq_dirac_of_isZeroSimple`, `ProbabilityTheory.not_isZeroSimple_uniform`.

**Literature-linked results**

- *theorem, close match* — Joint measurability of elementary expression DAG evaluation, compilation correctness, and k-simplicity of uniform, exponential, and Box-Muller Gaussian laws. (99 declarations; Box & Muller 1958; Asmussen & Glynn 2007; Kallenberg 2021)

**Sources**: [Devroye 1986](https://doi.org/10.1007/978-1-4613-8643-8), *Non-Uniform Random Variate Generation*; [Rubinstein & Kroese 2016](https://doi.org/10.1002/9781118631980), *Simulation and the Monte Carlo Method*; [Box & Muller 1958](https://doi.org/10.1214/aoms/1177706645), *A Note on the Generation of Random Normal Deviates*; [Asmussen & Glynn 2007](https://doi.org/10.1007/978-0-387-69033-9), *Stochastic Simulation: Algorithms and Analysis*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Log-Scale Metropolis Acceptance, Gaussian Acceptance Moments, and Optimal Scaling

`PaperLib.Probability.MonteCarlo.GaussianAcceptance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/GaussianAcceptance.lean) · 38 public theorems · 4 definitions · 883 lines

Log-scale Metropolis acceptance function, exact expectations of Gaussian Metropolis–Hastings acceptance observables, Mills-ratio calculus of the longitudinal second-moment function, and existence and uniqueness of optimal scaling maximizers.

**Main declarations**

- `ProbabilityTheory.mhLogAccept` (`_def`, `_apply`, `_nonneg`, `_le_one`, `_of_nonneg`, `_of_nonpos`, `continuous_mhLogAccept`, `lipschitzWith_mhLogAccept`), `ProbabilityTheory.mhLogAcceptDeriv` (`_def`, `_apply`), and `ProbabilityTheory.abs_mhLogAccept_sub_sub_mul_le`.
- `ProbabilityTheory.gaussianAcceptSecondMoment` (`_def`, `_apply`), `ProbabilityTheory.integral_mhLogAccept_gaussianReal`, `ProbabilityTheory.integral_sub_mul_mhLogAccept_gaussianReal`, `ProbabilityTheory.integral_sq_sub_mul_mhLogAccept_gaussianReal`, `ProbabilityTheory.gaussianAcceptSecondMoment_pos`, `ProbabilityTheory.integral_sub_mul_exp_indicator_lt_zero_gaussianReal`, and `HasLaw` corollaries.
- `ProbabilityTheory.gaussianAcceptSecondMoment_zero`, `ProbabilityTheory.hasDerivAt_gaussianAcceptSecondMoment`, `ProbabilityTheory.deriv_gaussianAcceptSecondMoment_neg`, `ProbabilityTheory.strictAntiOn_gaussianAcceptSecondMoment`, `ProbabilityTheory.gaussianAcceptSecondMoment_lt_two_mul_cdf`.
- `ProbabilityTheory.powerGaussianTail` (`_def`, `_apply`), `ProbabilityTheory.existsUnique_powerGaussianTail_root`, `ProbabilityTheory.isStrictMaxOn_powerGaussianTail`, `ProbabilityTheory.existsUnique_longitudinalSpeed_root`, `ProbabilityTheory.isStrictMaxOn_longitudinalSpeed`.

**Literature-linked results**

- *theorem, exact match* — Closed-form Gaussian Metropolis acceptance expectations, strict monotonicity of the longitudinal second moment, and existence and uniqueness of optimal scaling maximizers. (38 declarations; Roberts, Gelman & Gilks 1997; Roberts & Rosenthal 2001)

**Sources**: [Robert & Casella 2004](https://doi.org/10.1007/978-1-4757-4145-2), *Monte Carlo Statistical Methods*; [Brooks, Gelman, Jones & Meng 2011](https://doi.org/10.1201/b10905), *Handbook of Markov Chain Monte Carlo*; [Roberts, Gelman & Gilks 1997](https://doi.org/10.1214/aoap/1034625254), *Weak Convergence and Optimal Scaling of Random Walk Metropolis Algorithms*; [Roberts & Rosenthal 2001](https://doi.org/10.1214/ss/1015346320), *Optimal Scaling for Various Metropolis-Hastings Algorithms*


### Hamiltonian Monte Carlo Kernels, MALA Equivalence, and Harmonic Witness

`PaperLib.Probability.MonteCarlo.HMC` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/HMC.lean) · 65 public theorems · 12 definitions · 988 lines

Full Hamiltonian Monte Carlo (HMC) transition kernels on Euclidean space `EuclideanSpace ℝ ι`, their equivalence with preconditioned Metropolis-Adjusted Langevin Algorithm (MALA) at a single leapfrog step, two-stage Delayed-Acceptance HMC, and non-degeneracy witnesses:

1. **Boltzmann densities, phase-space densities, and HMC kernels**: Boltzmann target densities `ProbabilityTheory.hmcBoltzmannDensity`, joint position–momentum phase densities `ProbabilityTheory.hmcPhaseDensity`, phase-space and Hamiltonian-difference acceptance probabilities `ProbabilityTheory.hmcPhaseAcceptProb` and `ProbabilityTheory.hmcHamiltonianAcceptProb`, phase-space and marginalized HMC kernels `ProbabilityTheory.hmcPhaseKernel`, `ProbabilityTheory.hmcKernel`, and `ProbabilityTheory.hmcBoltzmannKernel`, and the auxiliary-variable HMC step map `ProbabilityTheory.hmcStep`.
2. **HMC detailed balance, auxiliary sampling, and two-stage Delayed Acceptance**: momentum-flip invariance, reduction of `ProbabilityTheory.hmcPhaseAcceptProb` on Boltzmann densities to `ProbabilityTheory.hmcHamiltonianAcceptProb`, Markov conservation, exact pushforward equivalence between `ProbabilityTheory.hmcStep` on $\mathcal{N}(0, M) \otimes \mathrm{Unif}(0, 1)$ and `ProbabilityTheory.hmcKernel`, reversibility and invariance with respect to `volume.withDensity`, and two-stage Christen–Fox Delayed-Acceptance HMC via `ProbabilityTheory.delayedAcceptanceKernel`.
3. **Preconditioned MALA and single-step HMC equivalence**: preconditioned drift means `ProbabilityTheory.malaDriftMean`, Gaussian transition densities `ProbabilityTheory.malaProposalDensity`, MALA kernels `ProbabilityTheory.malaKernel` and `ProbabilityTheory.malaBoltzmannKernel`, forward/reverse drift and acceptance-ratio identities, affine pushforward of $\mathcal{N}(0, M)$, and exact kernel equality `ProbabilityTheory.hmcKernel_one_eq_malaKernel` and `ProbabilityTheory.hmcBoltzmannKernel_one_eq_malaBoltzmannKernel`.
4. **Non-degeneracy and planar harmonic oscillator witness**: strict non-degeneracy `ProbabilityTheory.hmcBoltzmannKernel_one_ne_id` on every nonempty finite-dimensional Euclidean space, and the planar harmonic witness `ProbabilityTheory.hmcBoltzmannKernel_harmonic_ne_id` and `ProbabilityTheory.hmcBoltzmannKernel_harmonic_eq_malaBoltzmannKernel` on `EuclideanSpace ℝ (Fin 2)` using `ProbabilityTheory.hmcHarmonicPotential`.

**Main declarations**

- `ProbabilityTheory.hmcBoltzmannDensity`, `ProbabilityTheory.hmcPhaseDensity`, `ProbabilityTheory.hmcPhaseAcceptProb`, `ProbabilityTheory.hmcHamiltonianAcceptProb`, `ProbabilityTheory.hmcPhaseKernel`, `ProbabilityTheory.hmcKernel`, `ProbabilityTheory.hmcBoltzmannKernel`, `ProbabilityTheory.hmcStep`.
- `ProbabilityTheory.hmcPhaseDensity_momentumFlip`, `ProbabilityTheory.hmcPhaseAcceptProb_momentumFlip_right`, `ProbabilityTheory.hmcPhaseAcceptProb_hmcBoltzmannDensity_eq_hmcHamiltonianAcceptProb`, `ProbabilityTheory.isMarkovKernel_hmcPhaseKernel`, `ProbabilityTheory.isMarkovKernel_hmcKernel`, `ProbabilityTheory.isMarkovKernel_hmcBoltzmannKernel`, `ProbabilityTheory.map_hmcStep_prod_eq_hmcKernel`, `ProbabilityTheory.isReversible_hmcKernel`, `ProbabilityTheory.invariant_hmcKernel`, `ProbabilityTheory.isReversible_hmcBoltzmannKernel`, `ProbabilityTheory.invariant_hmcBoltzmannKernel`.
- `ProbabilityTheory.isMarkovKernel_delayedAcceptanceKernel_hmcKernel`, `ProbabilityTheory.isReversible_delayedAcceptanceKernel_hmcKernel`, `ProbabilityTheory.invariant_delayedAcceptanceKernel_hmcKernel`.
- `ProbabilityTheory.malaDriftMean`, `ProbabilityTheory.malaProposalDensity`, `ProbabilityTheory.malaKernel`, `ProbabilityTheory.malaBoltzmannKernel`, `ProbabilityTheory.leapfrogTrajectory_one_fst_eq_malaDriftMean_add`, `ProbabilityTheory.sub_malaDriftMean_leapfrogTrajectory_one_fst`, `ProbabilityTheory.mhAcceptProb_malaProposalDensity_eq_hmcPhaseAcceptProb`, `ProbabilityTheory.map_leapfrogTrajectory_one_fst_multivariateGaussian`, `ProbabilityTheory.hmcKernel_one_eq_malaKernel`, `ProbabilityTheory.hmcBoltzmannKernel_one_eq_malaBoltzmannKernel`.
- `ProbabilityTheory.hmcBoltzmannKernel_one_ne_id`, `ProbabilityTheory.hmcBoltzmannKernel_harmonic_eq_malaBoltzmannKernel`, `ProbabilityTheory.hmcBoltzmannKernel_harmonic_ne_id`.

**Literature-linked results**

- *theorem, close match* — Momentum-flip symmetry, HMC detailed balance and Boltzmann invariance, two-stage delayed-acceptance HMC, and exact equivalence of single-step HMC with preconditioned MALA. (65 declarations; Neal 2011; Roberts & Tweedie 1996; Girolami & Calderhead 2011; Christen & Fox 2005)

**Sources**: [Brooks, Gelman, Jones & Meng 2011](https://doi.org/10.1201/b10905), *Handbook of Markov Chain Monte Carlo*; [Leimkuhler & Reich 2005](https://doi.org/10.1017/cbo9780511614118), *Simulating Hamiltonian Dynamics*; [Neal 2011](https://doi.org/10.1201/9781003453420-2), *MCMC Using Hamiltonian Dynamics*; [Roberts & Tweedie 1996](https://doi.org/10.2307/3318418), *Exponential Convergence of Langevin Distributions and Their Discrete Approximations*; [Girolami & Calderhead 2011](https://doi.org/10.1111/j.1467-9868.2010.00765.x), *Riemann Manifold Langevin and Hamiltonian Monte Carlo Methods*; [Christen & Fox 2005](https://doi.org/10.1198/106186005x76983), *Markov Chain Monte Carlo Using an Approximation*


### Harris Recurrence, Ergodicity, and Mixing of 1D Random-Walk Metropolis–Hastings Chains

`PaperLib.Probability.MonteCarlo.HarrisMetropolis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/HarrisMetropolis.lean) · 32 public theorems · 4 definitions · 1,473 lines

Reusable Layer 3 theory covering Harris recurrence from pointwise total-variation ergodicity, Bradley's (2007, Theorem 21.5) $\alpha$-mixing bridge for stationary Markov chains, and minorization, strong aperiodicity, $L^2(\pi)$ spectral ergodicity, total-variation ergodicity, Harris recurrence, and $\alpha$-mixing for 1D Random-Walk Metropolis–Hastings chains with connected support $\{f > 0\}$ and locally positive symmetric proposal density $h$.

**Public declarations** (extracted from source; the module docstring lists none)

`IsHarrisRecurrentOn`, `isHarrisRecurrentOn_def`, `isHarrisRecurrentOn_iff`, `IsHarrisRecurrentOn.mono_set`, `isHarrisRecurrentOn_of_tendsto_tvDist`, `measurable_etvDist_kernel`, `measurable_tvDist_kernel`, `abs_markovChainLaw_inter_sub_mul_le_integral_tvDist`, `tendsto_integral_tvDist_pow_zero`, `bradley_alpha_mixing_of_ae_tendsto_tvDist`, `rwmhProposalDensity`, `rwmhProposalDensity_def`, `measurable_uncurry_rwmhProposalDensity`, `rwmhProposalDensity_symm`, `lintegral_rwmhProposalDensity_eq_one`, `rwmhKernel`, `rwmhKernel_def`, `isMarkovKernel_rwmhKernel`, `isReversible_rwmhKernel`, `invariant_rwmhKernel`, `rwmhKernel_eq_acceptRejectKernel_of_symm`, `rwmhStep`, `rwmhStep_def`, `map_rwmhStep_eq_rwmhKernel`, `rwmhKernel_minorization_volume`, `isSmallSetDoeblinMinorized_rwmhKernel`, `rwmh_rejection_prob_pos_of_antitone`, `rwmh_rejection_prob_pos_of_monotone`, `strip_absolutelyContinuous_compProd_rwmhKernel`, `tendsto_pow_markovOp_rwmhKernel_zero`, `tendsto_tvDist_pow_rwmhKernel_comp_zero_of_ac`, `tendsto_tvDist_pow_rwmhKernel_comp_zero`, `tendsto_tvDist_pow_rwmhKernel_apply_zero`, `isHarrisRecurrentOn_rwmhKernel`, `rwmhKernel_harris_ergodic_mixing`, `rwmhKernel_exp_unif_witness`

**Literature-linked results**

- *theorem, close match* — Harris recurrence from total-variation ergodicity, Bradley's stationary Markov alpha-mixing criterion, and minorization, ergodicity, and mixing of connected-support 1D RWMH chains. (32 declarations; Mengersen & Tweedie 1996; Roberts & Tweedie 1996; Bradley 2005; Roberts & Rosenthal 2004)

**Sources**: [Meyn & Tweedie 1993](https://doi.org/10.1007/978-1-4471-3267-7), *Markov Chains and Stochastic Stability*; [Robert & Casella 2004](https://doi.org/10.1007/978-1-4757-4145-2), *Monte Carlo Statistical Methods*; [Mengersen & Tweedie 1996](https://doi.org/10.1214/aos/1033066201), *Rates of Convergence of the Hastings and Metropolis Algorithms*; [Roberts & Tweedie 1996](https://doi.org/10.1093/biomet/83.1.95), *Geometric convergence and central limit theorems for multidimensional Hastings and Metropolis algorithms*; [Bradley 2005](https://doi.org/10.1214/154957805100000104), *Basic Properties of Strong Mixing Conditions. A Survey and Some Open Questions*; [Roberts & Rosenthal 2004](https://doi.org/10.1214/154957804100000024), *General state space Markov chains and MCMC algorithms*


### Importance Sampling and the Cross-Entropy Method

`PaperLib.Probability.MonteCarlo.ImportanceSampling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/ImportanceSampling.lean) · 60 public theorems · 6 definitions · 1,316 lines

Flags: 4 formalization caveats

Measure-theoretic importance sampling (IS) and Cross-Entropy Method (CEM) optimization theory: importance weights, pointwise estimators, $N$-sample Monte Carlo estimators, Radon--Nikodym and reference-density change-of-measure unbiasedness, $N$-sample unbiasedness and $1/N$ variance scaling, the second-moment identity, Cauchy--Schwarz second-moment lower bound, exact zero-variance optimal importance density, equivalence of Kullback--Leibler minimization with weighted log-likelihood maximization (both density-tilted and event-conditional forms), and closed-form weighted maximum likelihood updates for categorical, exponential-rate, and joint categorical--exponential cross-entropy families, together with concrete witnesses.

**Main declarations**

- `ProbabilityTheory.isWeight`, `ProbabilityTheory.isEstimator`, `ProbabilityTheory.isSampleMean`.
- `ProbabilityTheory.isEstimator_integrable_iff`, `ProbabilityTheory.integral_isEstimator_eq`, `ProbabilityTheory.integral_mul_toReal_rnDeriv_eq`.
- `ProbabilityTheory.integral_isSampleMean_eq`, `ProbabilityTheory.variance_isSampleMean_eq`, `ProbabilityTheory.integral_sq_isEstimator_eq`.
- `ProbabilityTheory.sq_integral_abs_le_integral_sq_isEstimator`, `ProbabilityTheory.variance_isEstimator_eq_zero_of_proportional`.
- `ProbabilityTheory.ceKlDiv_eq_sub_weightedLogLikelihood`, `ProbabilityTheory.ce_klDiv_le_iff_weightedLogLikelihood_ge`, `ProbabilityTheory.ce_klDiv_cond_le_iff_setIntegral_log_ge`.
- `ProbabilityTheory.ceEmpiricalLogLik`, `ProbabilityTheory.ceCategoricalOpt`, `ProbabilityTheory.ce_categorical_mle_le`, `ProbabilityTheory.ceExponentialRateOpt`, `ProbabilityTheory.ce_exponential_mle_le`, `ProbabilityTheory.ce_categoricalExponential_mle_le`.
- `ProbabilityTheory.bernoulli_is_variance_strictly_lt_crude`, `ProbabilityTheory.twoCategory_exponential_ce_mle_witness`.

**Literature-linked results**

- *theorem, close match* — Change-of-measure unbiasedness, zero-variance optimal importance densities, KL-to-weighted-log-likelihood equivalence, and closed-form cross-entropy MLE optimality. (60 declarations; de Boer, Kroese, Mannor & Rubinstein 2005; Glynn & Iglehart 1989; Robert & Casella 2004)

**Sources**: [Rubinstein & Kroese 2004](https://doi.org/10.1007/978-1-4757-4321-0), *The Cross-Entropy Method*; [Asmussen & Glynn 2007](https://doi.org/10.1007/978-0-387-69033-9), *Stochastic Simulation: Algorithms and Analysis*; [de Boer, Kroese, Mannor & Rubinstein 2005](https://doi.org/10.1007/s10479-005-5724-z), *A Tutorial on the Cross-Entropy Method*; [Glynn & Iglehart 1989](https://doi.org/10.1287/mnsc.35.11.1367), *Importance Sampling for Stochastic Simulations*; [Robert & Casella 2004](https://doi.org/10.1007/978-1-4757-4145-2), *Monte Carlo Statistical Methods*


### Importance Sampling for Unnormalized Densities

`PaperLib.Probability.MonteCarlo.ImportanceSamplingExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/ImportanceSamplingExt.lean) · 38 public theorems · 6 definitions · 948 lines

Flags: 4 formalization caveats

This module develops measure-theoretic importance sampling for normalizing constants of unnormalized nonnegative densities, connecting the variance and Chebyshev sample complexity of the i.i.d. importance estimator to the Pearson $\chi^2$-divergence and squared $L^2$-norm of the Radon–Nikodym density ratio, together with finite discrete and uniform specializations. All theorems are proved under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.densityRatioL2`, `ProbabilityTheory.toReal_densityRatioL2_eq_integral_sq_rnDeriv`, `ProbabilityTheory.toReal_klDiv_le_log_densityRatioL2`: squared $L^2$-norm of the density ratio $\chi^2(\pi \| \mu) + 1$ and the logarithmic KL upper bound.
- `ProbabilityTheory.normalizedMeasure`, `ProbabilityTheory.isProbabilityMeasure_normalizedMeasure`, `ProbabilityTheory.normalizedMeasure_absolutelyContinuous`, `ProbabilityTheory.normalizedMeasure_ac_normalizedMeasure`, `ProbabilityTheory.rnDeriv_normalizedMeasure_ae`, `ProbabilityTheory.integral_normalizedMeasure`: probability measures normalized from unnormalized densities and their Radon–Nikodym calculus.
- `ProbabilityTheory.importanceWeight`, `ProbabilityTheory.importanceEstimator`, `ProbabilityTheory.integrable_importanceWeight`, `ProbabilityTheory.integral_importanceWeight_eq_ratio`, `ProbabilityTheory.chiSqDiv_normalizedMeasure_ne_top_iff_integrable_sq`, `ProbabilityTheory.toReal_densityRatioL2_eq_integral_sq_div_sq`, `ProbabilityTheory.integral_sq_div_sq_smul_invariant`: importance weights, $L^2$ second-moment characterization of $\chi^2$-finiteness, and scale invariance.
- `ProbabilityTheory.integral_importanceEstimator_eq`, `ProbabilityTheory.variance_importanceEstimator_eq`, `ProbabilityTheory.chebyshev_importanceEstimator_relError`, `ProbabilityTheory.chebyshev_importanceEstimator_relError_lt`, `ProbabilityTheory.importanceSampleComplexity`, `ProbabilityTheory.importanceSampleComplexity_le_ceil`: unbiasedness, exact variance, relative-error Chebyshev concentration, and sample complexity ceiling bound.
- `ProbabilityTheory.weightedDiscreteMeasure`, `ProbabilityTheory.isProbabilityMeasure_weightedDiscreteMeasure`, `ProbabilityTheory.weightedDiscreteMeasure_real_singleton`, `ProbabilityTheory.chiSqDiv_weightedDiscrete_uniform_ne_top`, `ProbabilityTheory.toReal_densityRatioL2_weightedDiscrete_uniform`, `ProbabilityTheory.toReal_densityRatioL2_weightedDiscrete_uniform_le`, `ProbabilityTheory.toReal_klDiv_weightedDiscrete_uniform`: specialization to weighted finite discrete distributions against the uniform distribution.
- `ProbabilityTheory.exists_bool_importanceSampling_witness`: concrete non-degenerate witness on `Bool`.

**Literature-linked results**

- *theorem, close match* — Logarithmic KL-to-chi-squared bounds, exact variance identity in terms of Pearson chi-squared divergence, and Chebyshev relative-error sample complexity bounds. (38 declarations; Agapiou, Papaspiliopoulos, Sanz-Alonso & Stuart 2017; Gelman & Meng 1998; Glynn & Iglehart 1989)

**Sources**: [Liu 2004](https://doi.org/10.1007/978-0-387-76371-2), *Monte Carlo Strategies in Scientific Computing*; [Robert & Casella 2004](https://doi.org/10.1007/978-1-4757-4145-2), *Monte Carlo Statistical Methods*; [Agapiou, Papaspiliopoulos, Sanz-Alonso & Stuart 2017](https://doi.org/10.1214/17-sts611), *Importance Sampling: Intrinsic Dimension and Computational Cost*; [Gelman & Meng 1998](https://doi.org/10.1214/ss/1028905934), *Simulating Normalizing Constants: From Importance Sampling to Bridge Sampling to Path Sampling*; [Glynn & Iglehart 1989](https://doi.org/10.1287/mnsc.35.11.1367), *Importance Sampling for Stochastic Simulations*


### Stationary Markov-Kernel Autocorrelation, Path-Law Covariance, and Spectral Representation

`PaperLib.Probability.MonteCarlo.KernelAutocorrelation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/KernelAutocorrelation.lean) · 27 public theorems · 2 definitions · 750 lines

Flags: 1 formalization caveat

Lag-$\ell$ stationary autocovariance and normalized autocorrelation for discrete-time Markov kernels, exact two-time path-law covariance identities under `TauCeti.Probability.markovChainLaw`, orthonormal eigenfamily spectral expansions in real inner product spaces and $L^2(\pi)$, finite-state reversible spectral autocorrelation formulas and bounds via `Matrix.secondEigenvalueAbs`, and concrete non-vacuity and sharpness witnesses.

**Main declarations**

- **Stationary lag-$\ell$ autocovariance and autocorrelation**: `ProbabilityTheory.kernelAutocov`, `ProbabilityTheory.kernelAutocov_zero`, `ProbabilityTheory.kernelAutocov_const`, `ProbabilityTheory.kernelAutocov_const_mul`, `ProbabilityTheory.inner_pow_markovOp_eq_kernelAutocov`, `ProbabilityTheory.inner_pow_markovOp_toLp_eq_kernelAutocov`, `ProbabilityTheory.kernelAutocorr`, `ProbabilityTheory.kernelAutocorr_zero`, `ProbabilityTheory.kernelAutocorr_add_const`, `ProbabilityTheory.kernelAutocorr_const_mul`, `ProbabilityTheory.abs_kernelAutocorr_le_one`.
- **Two-time path-law representation**: `ProbabilityTheory.map_pair_zero_markovChainLaw_eq_compProd`, `ProbabilityTheory.integral_mul_markovChainLaw_eq_kernelAutocov`.
- **Orthonormal eigenfamily spectral expansions**: `ProbabilityTheory.inner_pow_eq_sum_sq_mul_pow_of_orthonormal`, `ProbabilityTheory.abs_sum_sq_mul_pow_div_le_pow`, `ProbabilityTheory.abs_inner_pow_div_norm_sq_le_pow_of_orthonormal`, `ProbabilityTheory.kernelAutocov_eq_sum_sq_mul_pow_of_orthonormal`, `ProbabilityTheory.kernelAutocorr_eq_sum_sq_mul_pow_div_of_orthonormal`, `ProbabilityTheory.abs_kernelAutocorr_le_pow_of_orthonormal`.
- **Finite-state reversible spectral autocorrelation**: `ProbabilityTheory.l2Inner_pow_mulVec_eq_sum_meanZeroEigenvalues`, `ProbabilityTheory.abs_l2Inner_pow_mulVec_div_le_secondEigenvalueAbs_pow`, `ProbabilityTheory.kernelAutocov_toKernel_eq_l2Inner`, `ProbabilityTheory.abs_kernelAutocorr_toKernel_le_secondEigenvalueAbs_pow`.
- **Non-vacuity and sharpness witnesses**: `ProbabilityTheory.flipChainFinTwo_autocorr_witness`, `ProbabilityTheory.not_exists_real_spectral_autocov_directed_cycle_fin3`.

**Literature-linked results**

- *theorem, close match* — Two-time Markov chain path-law covariance representation, orthonormal eigenfamily spectral expansions, and geometric autocorrelation bounds via the second eigenvalue. (27 declarations; Geyer 1992; Roberts & Rosenthal 2004; Norris 1997)

**Sources**: [Meyn & Tweedie 1993](https://doi.org/10.1007/978-1-4471-3267-7), *Markov Chains and Stochastic Stability*; [Liu 2004](https://doi.org/10.1007/978-0-387-76371-2), *Monte Carlo Strategies in Scientific Computing*; [Geyer 1992](https://doi.org/10.1214/ss/1177011137), *Practical Markov Chain Monte Carlo*; [Roberts & Rosenthal 2004](https://doi.org/10.1214/154957804100000024), *General state space Markov chains and MCMC algorithms*; [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*


### Momentum Flip and Störmer–Verlet Leapfrog Integrator

`PaperLib.Probability.MonteCarlo.Leapfrog.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/Leapfrog/Basic.lean) · 79 public theorems · 12 definitions · 709 lines

Momentum negation `ProbabilityTheory.momentumFlip`, momentum kicks `ProbabilityTheory.momentumKick`, position drifts `ProbabilityTheory.positionDrift`, single-step and $L$-step Störmer–Verlet leapfrog maps `ProbabilityTheory.leapfrogStep` and `ProbabilityTheory.leapfrogTrajectory`, the momentum-flipped involution `ProbabilityTheory.flippedLeapfrog`, time-reversal conjugation, bundled measurable equivalences, and Lebesgue volume preservation on Euclidean phase space.

**Main declarations**

- `ProbabilityTheory.momentumFlip`, `ProbabilityTheory.momentumKick`, `ProbabilityTheory.positionDrift`, `ProbabilityTheory.leapfrogStep`, `ProbabilityTheory.leapfrogTrajectory`, `ProbabilityTheory.flippedLeapfrog`, `ProbabilityTheory.separableHamiltonian_momentumFlip`, `ProbabilityTheory.flippedLeapfrog_involutive`.
- `ProbabilityTheory.momentumFlipMeasurableEquiv`, `ProbabilityTheory.positionDriftMeasurableEquiv`, `ProbabilityTheory.momentumKickMeasurableEquiv`, `ProbabilityTheory.leapfrogStepMeasurableEquiv`, `ProbabilityTheory.leapfrogTrajectoryMeasurableEquiv`, `ProbabilityTheory.flippedLeapfrogMeasurableEquiv`.
- `ProbabilityTheory.measurePreserving_momentumFlip`, `ProbabilityTheory.measurePreserving_positionDrift`, `ProbabilityTheory.measurePreserving_momentumKick`, `ProbabilityTheory.measurePreserving_leapfrogStep`, `ProbabilityTheory.measurePreserving_leapfrogTrajectory`, `ProbabilityTheory.measurePreserving_flippedLeapfrog`.

**Literature-linked results**

- *theorem, exact match* — Time-reversibility, momentum-flipped involutivity, and exact Lebesgue volume preservation of Stormer-Verlet leapfrog trajectories on Euclidean phase space. (79 declarations; Neal 2011; Girolami & Calderhead 2011)

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Leimkuhler & Reich 2005](https://doi.org/10.1017/cbo9780511614118), *Simulating Hamiltonian Dynamics*; [Neal 2011](https://doi.org/10.1201/9781003453420-2), *MCMC Using Hamiltonian Dynamics*; [Girolami & Calderhead 2011](https://doi.org/10.1111/j.1467-9868.2010.00765.x), *Riemann Manifold Langevin and Hamiltonian Monte Carlo Methods*


### Separable Mass-Matrix Hamiltonians and Energy Conservation

`PaperLib.Probability.MonteCarlo.Leapfrog.Hamiltonian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/Leapfrog/Hamiltonian.lean) · 37 public theorems · 7 definitions · 412 lines

Quadratic mass-matrix kinetic energies, separable Hamiltonians, continuous-time Hamiltonian trajectories, exact energy conservation, centered multivariate Gaussian log-density bridges to `TauCeti.Probability.multivariateGaussianPDFReal`, and planar harmonic oscillator witnesses on `EuclideanSpace ℝ ι × EuclideanSpace ℝ ι`.

**Main declarations**

- `ProbabilityTheory.hmcKineticEnergy`, `ProbabilityTheory.separableHamiltonian`, `ProbabilityTheory.IsHamiltonianTrajectory`, `ProbabilityTheory.hmcGaussianLogDensity`, `ProbabilityTheory.hasFDerivAt_hmcKineticEnergy`, `ProbabilityTheory.hasGradientAt_hmcKineticEnergy`, `ProbabilityTheory.gradient_hmcKineticEnergy`, `ProbabilityTheory.exp_hmcGaussianLogDensity_eq_multivariateGaussianPDFReal`, `ProbabilityTheory.hasDerivAt_separableHamiltonian_of_isHamiltonianTrajectory`, `ProbabilityTheory.separableHamiltonian_eq_of_isHamiltonianTrajectory`.
- `ProbabilityTheory.hmcHarmonicPotential`, `ProbabilityTheory.planarHarmonicTrajectoryPos`, `ProbabilityTheory.planarHarmonicTrajectoryNeg`, `ProbabilityTheory.isHamiltonianTrajectory_planarHarmonicTrajectoryPos`, `ProbabilityTheory.not_isHamiltonianTrajectory_planarHarmonicTrajectoryNeg`.

**Literature-linked results**

- *theorem, close match* — Frechet gradient of quadratic kinetic energy, multivariate Gaussian momentum density bridge, and exact energy conservation along Hamiltonian trajectories. (37 declarations; Neal 2011; Girolami & Calderhead 2011)

**Sources**: [Leimkuhler & Reich 2005](https://doi.org/10.1017/cbo9780511614118), *Simulating Hamiltonian Dynamics*; [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Neal 2011](https://doi.org/10.1201/9781003453420-2), *MCMC Using Hamiltonian Dynamics*; [Girolami & Calderhead 2011](https://doi.org/10.1111/j.1467-9868.2010.00765.x), *Riemann Manifold Langevin and Hamiltonian Monte Carlo Methods*


### Involution Metropolis Kernels and Auxiliary Marginalization

`PaperLib.Probability.MonteCarlo.Leapfrog.InvolutionKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/Leapfrog/InvolutionKernel.lean) · 18 public theorems · 2 definitions · 311 lines

Deterministic-proposal involution Metropolis kernels `ProbabilityTheory.involutionMetropolisKernel`, auxiliary marginalized kernels `ProbabilityTheory.marginalAuxKernel`, product density factorization for `ProbabilityTheory.normalizedDensityMeasure` via `MeasureTheory.prod_withDensity`, and detailed balance (`ProbabilityTheory.Kernel.IsReversible`) and stationarity (`ProbabilityTheory.Kernel.Invariant`) on general measurable spaces.

**Main declarations**

- `ProbabilityTheory.involutionMetropolisKernel`, `ProbabilityTheory.marginalAuxKernel`, `ProbabilityTheory.isMarkovKernel_involutionMetropolisKernel`, `ProbabilityTheory.isReversible_involutionMetropolisKernel`, `ProbabilityTheory.invariant_involutionMetropolisKernel`, `ProbabilityTheory.normalizedDensityMeasure_prod`, `ProbabilityTheory.isMarkovKernel_marginalAuxKernel`, `ProbabilityTheory.isReversible_marginalAuxKernel`, `ProbabilityTheory.invariant_marginalAuxKernel`, `ProbabilityTheory.isReversible_marginalAuxKernel_withDensity`, `ProbabilityTheory.invariant_marginalAuxKernel_withDensity`.

**Literature-linked results**

- *theorem, exact match* — Detailed balance and target invariance of deterministic involution Metropolis kernels and their auxiliary-variable marginalizations. (18 declarations; Tierney 1998; Neal 2011)

**Sources**: [Brooks, Gelman, Jones & Meng 2011](https://doi.org/10.1201/b10905), *Handbook of Markov Chain Monte Carlo*; [Robert & Casella 2004](https://doi.org/10.1007/978-1-4757-4145-2), *Monte Carlo Statistical Methods*; [Tierney 1998](https://doi.org/10.1214/aoap/1027961031), *A Note on Metropolis-Hastings Kernels for General State Spaces*; [Neal 2011](https://doi.org/10.1201/9781003453420-2), *MCMC Using Hamiltonian Dynamics*


### Monte Carlo $L^p$ ($p \ge 2$) Sample-Average Error Bounds and Unit-Cube Moments

`PaperLib.Probability.MonteCarlo.LpError` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/LpError.lean) · 32 public theorems · 2 definitions · 949 lines

This module develops reusable probabilistic $L^p$ tools for Monte Carlo error analysis and Euclidean integration:

1. **First-moment & $L^p$ realization + Lyapunov monotonicity**: realization of an integrable variable at or below its mean, Lyapunov $L^p \le L^q$ monotonicity on probability spaces, $L^p$ norm/magnitude realization, and realization extraction preserving an a.e. predicate.
2. **Euclidean unit cube $[0, 1]^d$ and its uniform probability measure**: compactness, measurability, unit Lebesgue volume, `ProbabilityTheory.euclideanUnitCubeMeasure`, the moment bound $(\int_{[0, 1]^d} \|x\|^q\,\mathrm{d}x)^{1/q} \le d^{1/2}$, and unit-cube Lyapunov.
3. **Rio / Marcinkiewicz–Zygmund $L^p$ ($p \ge 2$) inequality and Monte Carlo error**: two-step $L^p$ smoothness (via $t \mapsto (\mathbb{E}[|X + t Y|^p] + \varepsilon)^{2/p}$ and Hölder), finite-sum and sample-average $L^p$ bounds, and Fubini bounds on $P \otimes \nu$.
4. **Non-vacuity and sharpness witnesses**: membership/non-membership on $[0, 1]^1$, exact $p = 2$ Rademacher sharpness on `Fin 2 → Bool`, and a counterexample without mean zero.

**Main declarations**

- `ProbabilityTheory.rpow_integral_norm_rpow_le_of_le`, `ProbabilityTheory.rpow_integral_abs_rpow_mono`, `ProbabilityTheory.exists_rpow_integral_norm_rpow_le`, `ProbabilityTheory.exists_rpow_integral_abs_rpow_le`, `ProbabilityTheory.exists_le_of_rpow_integral_rpow_le`, `ProbabilityTheory.exists_mem_and_le_of_rpow_integral_rpow_le`.
- `ProbabilityTheory.euclideanUnitCube`, `ProbabilityTheory.euclideanUnitCubeMeasure`, `ProbabilityTheory.volume_euclideanUnitCube`, `ProbabilityTheory.integral_euclideanUnitCubeMeasure`, `ProbabilityTheory.memLp_norm_euclideanUnitCubeMeasure`, `ProbabilityTheory.rpow_integral_norm_euclideanUnitCubeMeasure_le`, `ProbabilityTheory.rpow_setIntegral_euclideanUnitCube_abs_rpow_le_of_le`.
- `ProbabilityTheory.rpow_integral_abs_add_rpow_le_of_indepFun_mean_zero`, `ProbabilityTheory.rpow_integral_abs_sum_le_of_iIndepFun_mean_zero`, `ProbabilityTheory.rpow_integral_abs_integral_sub_sampleAvg_le`, `ProbabilityTheory.rpow_integral_abs_integral_sub_sampleAvg_le_two_mul_p`, `ProbabilityTheory.integrable_abs_integral_sub_sampleAvg_rpow_prod`, `ProbabilityTheory.rpow_integral_prod_abs_integral_sub_sampleAvg_le`, `ProbabilityTheory.rpow_integral_integral_abs_integral_sub_sampleAvg_le`.

**Literature-linked results**

- *theorem, close match* — Lyapunov Lp monotonicity, Euclidean unit-cube moment bounds, and Rio-Marcinkiewicz-Zygmund Lp sample-average Monte Carlo error bounds. (32 declarations; Rio 2009; Kallenberg 2021; Asmussen & Glynn 2007)

**Sources**: [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Rio 2009](https://doi.org/10.1007/s10959-008-0155-9), *Moment Inequalities for Sums of Dependent Random Variables under Projective Conditions*; [Asmussen & Glynn 2007](https://doi.org/10.1007/978-0-387-69033-9), *Stochastic Simulation: Algorithms and Analysis*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Marsaglia's Normal Tail Rejection Method

`PaperLib.Probability.MonteCarlo.MarsagliaTail` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/MarsagliaTail.lean) · 14 public theorems · 4 definitions · 362 lines

Flags: 1 formalization caveat

This module formalizes Marsaglia's normal tail rejection algorithm (1964) for exact sampling from the standard normal law `ProbabilityTheory.gaussianReal 0 1` conditioned on $(r, \infty)$ or $\{x \in \mathbb{R} \mid r < |x|\}$ for any threshold $r > 0$:

- `ProbabilityTheory.marsagliaTailProposal`: bivariate exponential proposal map $(u_1, u_2) \mapsto (r - \ln u_1 / r, -\ln u_2)$.
- `ProbabilityTheory.marsagliaTailAcceptSet`: acceptance region $\{(u_1, u_2) \in (0, 1)^2 \mid (-\ln u_1 / r)^2 < 2(-\ln u_2)\}$ and its measurability `ProbabilityTheory.measurableSet_marsagliaTailAcceptSet`.
- `ProbabilityTheory.marsagliaTailAcceptProb_eq`: exact single-trial acceptance probability $r e^{r^2/2} \sqrt{2\pi}\,Q(r)$.
- `ProbabilityTheory.marsagliaTailLaw` and `ProbabilityTheory.marsagliaTailLaw_eq_cond_gaussianReal`: conditioned positive-tail law and its exact identification with `ProbabilityTheory.cond (gaussianReal 0 1) (Set.Ioi r)`.
- `ProbabilityTheory.marsagliaTailSignedLaw` and `ProbabilityTheory.marsagliaTailSignedLaw_eq_cond_gaussianReal`: symmetric signed tail law and its exact identification with `ProbabilityTheory.cond (gaussianReal 0 1) {x | r < |x|}`.

**Main declarations**

- `ProbabilityTheory.marsagliaTailProposal`, `ProbabilityTheory.marsagliaTailProposal_apply`
- `ProbabilityTheory.marsagliaTailAcceptSet`, `ProbabilityTheory.marsagliaTailAcceptSet_def`, `ProbabilityTheory.mem_marsagliaTailAcceptSet`, `ProbabilityTheory.measurableSet_marsagliaTailAcceptSet`
- `ProbabilityTheory.marsagliaTailLaw`, `ProbabilityTheory.marsagliaTailLaw_def`, `ProbabilityTheory.marsagliaTailAcceptProb_eq`, `ProbabilityTheory.marsagliaTailLaw_eq_cond_gaussianReal`, `ProbabilityTheory.isProbabilityMeasure_marsagliaTailLaw`, `ProbabilityTheory.ae_Ioi_marsagliaTailLaw`
- `ProbabilityTheory.marsagliaTailSignedLaw`, `ProbabilityTheory.marsagliaTailSignedLaw_def`, `ProbabilityTheory.marsagliaTailSignedLaw_apply`, `ProbabilityTheory.marsagliaTailSignedLaw_eq_cond_gaussianReal`, `ProbabilityTheory.isProbabilityMeasure_marsagliaTailSignedLaw`, `ProbabilityTheory.ae_abs_gt_marsagliaTailSignedLaw`

**Literature-linked results**

- *theorem, exact match* — Closed-form Mills-ratio acceptance probability and exact identification of Marsaglia's tail sampler with conditioned standard Gaussian measures. (14 declarations; Marsaglia 1964; Marsaglia & Tsang 2000)

**Sources**: [Devroye 1986](https://doi.org/10.1007/978-1-4613-8643-8), *Non-Uniform Random Variate Generation*; [Rubinstein & Kroese 2016](https://doi.org/10.1002/9781118631980), *Simulation and the Monte Carlo Method*; [Marsaglia 1964](https://doi.org/10.1080/00401706.1964.10490150), *Generating a Variable from the Tail of the Normal Distribution*; [Marsaglia & Tsang 2000](https://doi.org/10.18637/jss.v005.i08), *The Ziggurat Method for Generating Random Variables*


### Maurey's Empirical Method and Exact $L^2$ Monte Carlo Approximation

`PaperLib.Probability.MonteCarlo.MaureyApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/MaureyApproximation.lean) · 23 public theorems · 3 definitions · 567 lines

Flags: 1 formalization caveat

Develops the measure-theoretic formulation of Maurey's empirical sampling method for functions represented as expectations $F(x) = \int_\Omega \varphi(x, \omega)\,\mu(\mathrm{d}\omega)$:

1. **Canonical Maurey definitions**: population mean `ProbabilityTheory.maureyMean`, $N$-sample empirical average `ProbabilityTheory.maureyEmpirical`, and $\pi$-averaged kernel variance `ProbabilityTheory.maureyVariance`, together with nonnegativity, iterated and product squared integral representations, $L^2(\pi)$ regularity of the mean, integrability of section variances, and the second-moment bound `ProbabilityTheory.maureyVariance_le_integral_sq` under `MemLp (Function.uncurry φ) 2 (π.prod μ)`.
2. **Exact pointwise and $L^2(\pi)$ empirical variance identities**: under i.i.d. sampling $P = \mu^{\otimes N}$ with $N > 0$, the exact pointwise identity $\mathbb{E}_P[(F(x) - \widehat{F}_N(x))^2] = \mathrm{Var}_\mu(\varphi(x, \cdot)) / N$, product-space integrability on $P \otimes \pi$, the Fubini $L^2(\pi)$ identity $\mathbb{E}_P[\|F - \widehat{F}_N\|_{L^2(\pi)}^2] = V_\pi(\varphi) / N$, and existence of an explicit $N$-point empirical realization achieving $\|F - \widehat{F}_N\|_{L^2(\pi)}^2 \le V_\pi(\varphi) / N$ (and $\le V / N$ whenever $V_\pi(\varphi) \le V$).
3. **Non-vacuity and sharpness witnesses**: exact $N = 2$ symmetric Bernoulli / Rademacher model on `Fin 2` with non-constant variance (`1` and `4`), exact $N = 4$ attainment of the rate equality, and an $N = 0$ sharpness counterexample where the $1 / N$ rate fails.

**Main declarations**

- `ProbabilityTheory.maureyMean`, `ProbabilityTheory.maureyMean_def`, `ProbabilityTheory.maureyMean_apply`.
- `ProbabilityTheory.maureyEmpirical`, `ProbabilityTheory.maureyEmpirical_def`, `ProbabilityTheory.maureyEmpirical_apply`, `ProbabilityTheory.maureyEmpirical_zero`.
- `ProbabilityTheory.maureyVariance`, `ProbabilityTheory.maureyVariance_def`, `ProbabilityTheory.maureyVariance_nonneg`, `ProbabilityTheory.maureyVariance_eq_integral_sq`, `ProbabilityTheory.maureyVariance_eq_integral_prod_sq`, `ProbabilityTheory.maureyVariance_le_integral_sq`, `ProbabilityTheory.maureyVariance_le_integral_prod_sq`.
- `ProbabilityTheory.integral_maureyMean_sub_maureyEmpirical_sq`, `ProbabilityTheory.integrable_maureyMean_sub_maureyEmpirical_sq_prod`, `ProbabilityTheory.integral_integral_maureyMean_sub_maureyEmpirical_sq`, `ProbabilityTheory.exists_maureyEmpirical_integral_sq_le`, `ProbabilityTheory.exists_maureyEmpirical_integral_sq_le_of_le`, `ProbabilityTheory.exists_maureyEmpirical_integral_sq_le_integral_sq_div`.
- `ProbabilityTheory.exists_maurey_rademacher_finTwo_witness`, `ProbabilityTheory.exists_maurey_rademacher_finFour_attainment_witness`, `ProbabilityTheory.exists_maurey_zero_samples_counterexample`.

**Literature-linked results**

- *theorem, close match* — Pointwise and Fubini L2 empirical variance identities and Barron-Maurey N-point empirical approximation bounds. (23 declarations; Barron 1993; Boucheron, Lugosi & Massart 2013)

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Barron 1993](https://doi.org/10.1109/18.256500), *Universal approximation bounds for superpositions of a sigmoidal function*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*


### Extremal Index Zero for Heavy-Tailed 1D Random-Walk Metropolis–Hastings Chains

`PaperLib.Probability.MonteCarlo.MetropolisExtremal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/MetropolisExtremal.lean) · 6 public theorems · 0 definitions · 732 lines

Stationary one-dimensional Random-Walk Metropolis–Hastings (RWMH) Markov chains with a long-tailed target density (equivalently, satisfying the single-step tail-ratio condition `(1 - F (u + m)) / (1 - F u) → 1` for some `m > 0`) and a measurable normalized increment density have Leadbetter extremal index `θ = 0` (Roberts–Rosenthal–Segers–Sousa, 2006).

**Main declarations**

- `ProbabilityTheory.isLongTailed_of_exists_tendsto_tail_ratio`: single-step tail-ratio convergence `(1 - F (u + m)) / (1 - F u) → 1` for one `m > 0` implies `IsLongTailed F` (including `HasInfiniteRightEndpoint F` and `(1 - F (u + K)) / (1 - F u) → 1` for all `K > 0`).
- `ProbabilityTheory.isLongTailed_cdf_of_exists_tendsto_tail_ratio`: probability-measure corollary for `cdf π`.
- `ProbabilityTheory.measure_Ioo_proposal_le_rwmhKernel`: one-step displacement lower bound `μ_h (Ioo (-c) c) ≤ rwmhKernel f h x (Ioo (x - c) (x + c))` for `c > 0`.
- `ProbabilityTheory.pow_measureReal_Ioo_le_markovChainLaw_forall_gt`: `r`-step stay-above lower bound `(μ_h.real (Ioo (-(K / r)) (K / r))) ^ r ≤ (markovChainLaw (Measure.dirac x) (rwmhKernel f h)).real {ω | ∀ i ≤ r, u < ω i}` for `x > u + K`, `K > 0`, `r ≥ 1`.
- `ProbabilityTheory.hasExtremalIndex_zero_rwmhKernel`: extremal index `0` for stationary heavy-tailed 1D RWMH chains (`HasExtremalIndex (fun n ω ↦ ω n) (markovChainLaw π (rwmhKernel f h)) π 0`).
- `ProbabilityTheory.rwmhKernel_pareto_unif_harris_mixing_extremal_zero`: concrete heavy-tailed Pareto–Uniform witness simultaneously satisfying `rwmhKernel_harris_ergodic_mixing` and `hasExtremalIndex_zero_rwmhKernel`.

**Literature-linked results**

- *theorem, close match* — Long-tailedness from single-step tail-ratio limits, multi-step stay-above lower bounds, and vanishing Leadbetter extremal index for heavy-tailed 1D RWMH chains. (6 declarations; Leadbetter 1983; Mengersen & Tweedie 1996; Roberts & Rosenthal 2004)

**Sources**: [Leadbetter, Lindgren & Rootzén 1983](https://doi.org/10.1007/978-1-4612-5449-2), *Extremes and Related Properties of Random Sequences and Processes*; [Resnick 2007](https://doi.org/10.1007/978-0-387-45024-7), *Heavy-Tail Phenomena: Probabilistic and Statistical Modeling*; [Leadbetter 1983](https://doi.org/10.1007/bf00532484), *Extremes and local dependence in stationary sequences*; [Mengersen & Tweedie 1996](https://doi.org/10.1214/aos/1033066201), *Rates of Convergence of the Hastings and Metropolis Algorithms*; [Roberts & Rosenthal 2004](https://doi.org/10.1214/154957804100000024), *General state space Markov chains and MCMC algorithms*


### Metropolis–Hastings Kernels, Accept–Reject Transitions, and Normalized Density Measures

`PaperLib.Probability.MonteCarlo.MetropolisHastings` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/MetropolisHastings.lean) · 64 public theorems · 8 definitions · 928 lines

Flags: 2 formalization caveats

This module develops the general measure-space theory of accept–reject and Metropolis–Hastings Markov transition kernels on arbitrary measurable spaces, together with normalized density target measures and bridges to `TauCeti.Probability.uniformMeasure` and `TauCeti.Probability.laplaceMeasure`:

1. **Metropolis–Hastings and symmetric target-ratio acceptance probabilities**: unnormalized Metropolis–Hastings ratios `ProbabilityTheory.mhAcceptProb` and symmetric proposal ratios `ProbabilityTheory.targetRatioAcceptProb`, pointwise flux detailed balance `ProbabilityTheory.flux_balance_mhAcceptProb`, symmetric proposal simplification, real-density lifting via `ENNReal.ofReal`, and joint measurability.
2. **General accept–reject transition kernels and auxiliary uniform sampling**: rejection weights `ProbabilityTheory.acceptRejectRejectionProb`, s-finite accept–reject kernels `ProbabilityTheory.acceptRejectKernel`, setwise evaluation and Lebesgue integration, Markov conservation, and pushforward equivalence of the deterministic selection map `ProbabilityTheory.acceptRejectStep` against `TauCeti.Probability.uniformMeasure 0 1`.
3. **Proposal density kernels, swap-invariance reversibility, and normalized density measures**: reference-measure proposal kernels `ProbabilityTheory.proposalDensityKernel`, Metropolis–Hastings kernels `ProbabilityTheory.mhKernel`, coordinate-swap characterization of `ProbabilityTheory.Kernel.IsReversible`, detailed balance and stationarity of `ProbabilityTheory.mhKernel`, normalized density measures `ProbabilityTheory.normalizedDensityMeasure` with Bochner integration formulas, and exact identification of normalized two-sided exponential Lebesgue densities with `TauCeti.Probability.laplaceMeasure`.

**Main declarations**

- `ProbabilityTheory.mhAcceptProb`, `ProbabilityTheory.targetRatioAcceptProb`, `ProbabilityTheory.mul_mhAcceptProb_eq_min`, `ProbabilityTheory.flux_balance_mhAcceptProb`, `ProbabilityTheory.mul_targetRatioAcceptProb_eq_min`, `ProbabilityTheory.mhAcceptProb_eq_targetRatioAcceptProb_of_symm`, `ProbabilityTheory.mhAcceptProb_ofReal_toReal`.
- `ProbabilityTheory.acceptRejectRejectionProb`, `ProbabilityTheory.acceptRejectKernel`, `ProbabilityTheory.acceptRejectStep`, `ProbabilityTheory.isMarkovKernel_acceptRejectKernel`, `ProbabilityTheory.isReversible_acceptRejectKernel_of_accepted`, `ProbabilityTheory.map_acceptRejectStep_prod_eq_acceptRejectKernel`.
- `ProbabilityTheory.proposalDensityKernel`, `ProbabilityTheory.mhKernel`, `ProbabilityTheory.isMarkovKernel_mhKernel`, `ProbabilityTheory.mhKernel_eq_acceptRejectKernel_of_symm`, `ProbabilityTheory.mhKernel_const_one_eq_acceptRejectKernel`, `ProbabilityTheory.isReversible_of_map_swap_compProd`, `ProbabilityTheory.isReversible_iff_map_swap_compProd`, `ProbabilityTheory.isReversible_smul_measure`, `ProbabilityTheory.invariant_smul_measure`, `ProbabilityTheory.isReversible_mhKernel`, `ProbabilityTheory.invariant_mhKernel`.
- `ProbabilityTheory.normalizedDensityMeasure`, `ProbabilityTheory.isProbabilityMeasure_normalizedDensityMeasure`, `ProbabilityTheory.integral_normalizedDensityMeasure`, `ProbabilityTheory.isReversible_mhKernel_normalizedDensityMeasure`, `ProbabilityTheory.invariant_mhKernel_normalizedDensityMeasure`, `ProbabilityTheory.normalizedDensityMeasure_exp_neg_abs_eq_laplaceMeasure`.

**Literature-linked results**

- *theorem, exact match* — Pointwise flux balance, auxiliary uniform step representation, swap-measure reversibility, and invariance of general state-space Metropolis-Hastings kernels. (64 declarations; Hastings 1970; Tierney 1994; Tierney 1998; Roberts & Rosenthal 2004)

**Sources**: [Robert & Casella 2004](https://doi.org/10.1007/978-1-4757-4145-2), *Monte Carlo Statistical Methods*; [Meyn & Tweedie 1993](https://doi.org/10.1007/978-1-4471-3267-7), *Markov Chains and Stochastic Stability*; [Hastings 1970](https://doi.org/10.1093/biomet/57.1.97), *Monte Carlo Sampling Methods Using Markov Chains and Their Applications*; [Tierney 1994](https://doi.org/10.1214/aos/1176325750), *Markov Chains for Exploring Posterior Distributions*; [Tierney 1998](https://doi.org/10.1214/aoap/1027961031), *A Note on Metropolis-Hastings Kernels for General State Spaces*; [Roberts & Rosenthal 2004](https://doi.org/10.1214/154957804100000024), *General state space Markov chains and MCMC algorithms*


### Doeblin Minorization and Independent-Proposal Metropolis–Hastings

`PaperLib.Probability.MonteCarlo.MetropolisMinorization.Doeblin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/MetropolisMinorization/Doeblin.lean) · 18 public theorems · 2 definitions · 312 lines

This module develops uniform Doeblin minorization of Markov transition kernels, geometric total-variation contraction, independent-proposal Metropolis–Hastings minorization, and explicit continuum witnesses on `ℝ`:

1. **Uniform Doeblin minorization and total-variation contraction**: `ProbabilityTheory.SatisfiesDoeblinMinorization`, `ProbabilityTheory.HasPosDoeblinMinorization`, upper bound $\varepsilon \le 1$, and $1$-step and $n$-step `MeasureTheory.tvDist` contraction.
2. **Independent-proposal Metropolis–Hastings minorization**: domination $p \le M g$ yields Doeblin minorization of `ProbabilityTheory.mhKernel` against `ProbabilityTheory.normalizedDensityMeasure` with constant $(Z_p / M)_{\mathbb{R}}$, plus good-region minorization for probability proposals and uniform-measure continuum witnesses.

**Main declarations**

- `ProbabilityTheory.SatisfiesDoeblinMinorization`, `ProbabilityTheory.HasPosDoeblinMinorization`, `ProbabilityTheory.le_one_of_satisfiesDoeblinMinorization`, `ProbabilityTheory.tvDist_bind_le_of_satisfiesDoeblinMinorization`, `ProbabilityTheory.tvDist_bind_pow_le_of_satisfiesDoeblinMinorization`.
- `ProbabilityTheory.lintegral_le_and_satisfiesDoeblinMinorization_mhKernel_independent`, `ProbabilityTheory.satisfiesDoeblinMinorization_mhKernel_independent`, `ProbabilityTheory.hasPosDoeblinMinorization_mhKernel_independent`, `ProbabilityTheory.satisfiesDoeblinMinorization_mhKernel_const_one_of_good_set`.
- `ProbabilityTheory.satisfiesDoeblinMinorization_uniform_exp_neg_max`, `ProbabilityTheory.hasPosDoeblinMinorization_uniform_exp_neg_max`, `ProbabilityTheory.exists_hasPosDoeblinMinorization_real`.

**Literature-linked results**

- *theorem, exact match* — Geometric total-variation contraction under Doeblin minorization and Mengersen-Tweedie uniform minorization for bounded-weight independent Metropolis-Hastings. (18 declarations; Mengersen & Tweedie 1996; Tierney 1994; Roberts & Rosenthal 2004)

**Sources**: [Meyn & Tweedie 1993](https://doi.org/10.1007/978-1-4471-3267-7), *Markov Chains and Stochastic Stability*; [Robert & Casella 2004](https://doi.org/10.1007/978-1-4757-4145-2), *Monte Carlo Statistical Methods*; [Mengersen & Tweedie 1996](https://doi.org/10.1214/aos/1033066201), *Rates of Convergence of the Hastings and Metropolis Algorithms*; [Tierney 1994](https://doi.org/10.1214/aos/1176325750), *Markov Chains for Exploring Posterior Distributions*; [Roberts & Rosenthal 2004](https://doi.org/10.1214/154957804100000024), *General state space Markov chains and MCMC algorithms*


### Laplace Random-Walk Exponential Moments and Foster–Lyapunov Drift

`PaperLib.Probability.MonteCarlo.MetropolisMinorization.LaplaceDrift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/MetropolisMinorization/LaplaceDrift.lean) · 27 public theorems · 3 definitions · 554 lines

This module develops exact piecewise exponential moments, strict drift multiplier bounds, global Foster–Lyapunov exponential drift, and continuum non-uniformity witnesses for uniform-interval random-walk Metropolis kernels targeting two-sided Laplace densities on $\mathbb{R}$:

1. **Laplace target density and drift multiplier**: `ProbabilityTheory.laplaceUnnormDensity`, `ProbabilityTheory.laplaceDriftMultiplier`, identification with `TauCeti.Probability.laplaceMeasure`, exponential target moments, and strict contraction $0 < c_{\beta, s, \delta} < 1$ for $0 < s < \beta$ and $\delta > 0$.
2. **Exact piecewise exponential moments and global Foster–Lyapunov drift**: closed-form one-step moments on $|x| \ge \delta$, $\delta / 2 \le |x| \le \delta$, and $|x| \le \delta / 2$, global Foster–Lyapunov inequality, and concrete two-step minorization and non-Doeblin witnesses.

**Main declarations**

- `ProbabilityTheory.laplaceUnnormDensity`, `ProbabilityTheory.laplaceDriftMultiplier`, `ProbabilityTheory.normalizedDensityMeasure_laplaceUnnormDensity`, `ProbabilityTheory.integral_exp_abs_normalizedDensityMeasure_laplaceUnnormDensity`, `ProbabilityTheory.laplaceDriftMultiplier_pos`, `ProbabilityTheory.laplaceDriftMultiplier_lt_one`.
- `ProbabilityTheory.integral_exp_abs_rwMetropolisKernel_laplaceUnnormDensity_of_ge`, `ProbabilityTheory.integral_exp_abs_rwMetropolisKernel_laplaceUnnormDensity_of_mem_Icc_half`, `ProbabilityTheory.integral_exp_abs_rwMetropolisKernel_laplaceUnnormDensity_of_abs_le_half`, `ProbabilityTheory.integral_exp_abs_rwMetropolisKernel_laplaceUnnormDensity_le`.
- `ProbabilityTheory.rwMetropolisKernel_laplace_two_sq_real_ge`, `ProbabilityTheory.not_hasPosDoeblinMinorization_rwMetropolisKernel_laplace_two_pow`, `ProbabilityTheory.exists_isMarkovKernel_not_hasPosDoeblinMinorization_real`.

**Literature-linked results**

- *theorem, close match* — Piecewise closed-form exponential moments, global Foster-Lyapunov drift contraction, and failure of uniform Doeblin minorization for Laplace random-walk Metropolis. (27 declarations; Mengersen & Tweedie 1996; Roberts & Tweedie 1996; Roberts & Rosenthal 2004)

**Sources**: [Meyn & Tweedie 1993](https://doi.org/10.1007/978-1-4471-3267-7), *Markov Chains and Stochastic Stability*; [Robert & Casella 2004](https://doi.org/10.1007/978-1-4757-4145-2), *Monte Carlo Statistical Methods*; [Mengersen & Tweedie 1996](https://doi.org/10.1214/aos/1033066201), *Rates of Convergence of the Hastings and Metropolis Algorithms*; [Roberts & Tweedie 1996](https://doi.org/10.1093/biomet/83.1.95), *Geometric convergence and central limit theorems for multidimensional Hastings and Metropolis algorithms*; [Roberts & Rosenthal 2004](https://doi.org/10.1214/154957804100000024), *General state space Markov chains and MCMC algorithms*


### Uniform-Interval Random-Walk Metropolis Kernels and Small-Set Minorization

`PaperLib.Probability.MonteCarlo.MetropolisMinorization.RandomWalk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/MetropolisMinorization/RandomWalk.lean) · 29 public theorems · 3 definitions · 619 lines

Flags: 1 formalization caveat

This module develops compactly supported uniform-interval random-walk Metropolis kernels on $\mathbb{R}$, their reversibility, Bochner expectations for continuous observables, support propagation, failure of global Doeblin minorization, and two-step small-set Lebesgue minorization:

1. **Random-walk Metropolis kernels on $\mathbb{R}$**: `ProbabilityTheory.rwStepDensity`, `ProbabilityTheory.rwMetropolisKernel`, detailed balance and invariance, continuous Bochner expectations, $k$-step support on $[x - k\delta, x + k\delta]$, and failure of global Doeblin minorization (`ProbabilityTheory.not_hasPosDoeblinMinorization_rwMetropolisKernel_pow`).
2. **Two-step small-set Lebesgue minorization**: `ProbabilityTheory.rwSmallSetMeasure`, extended-real and real-valued two-step minorization over $[-\delta, \delta]$, and positivity of the minorization weight when $0 < m \le p \le M < \infty$ on $[-\delta, \delta]$.

**Main declarations**

- `ProbabilityTheory.rwStepDensity`, `ProbabilityTheory.rwMetropolisKernel`, `ProbabilityTheory.rwMetropolisKernel_eq_acceptRejectKernel`, `ProbabilityTheory.integrable_rwMetropolisKernel_of_continuous`, `ProbabilityTheory.integral_rwMetropolisKernel_of_continuous`, `ProbabilityTheory.rwMetropolisKernel_pow_apply_Icc`, `ProbabilityTheory.not_hasPosDoeblinMinorization_rwMetropolisKernel_pow`.
- `ProbabilityTheory.rwSmallSetMeasure`, `ProbabilityTheory.isProbabilityMeasure_rwSmallSetMeasure`, `ProbabilityTheory.rwMetropolisKernel_sq_ge_rwSmallSetMeasure`, `ProbabilityTheory.rwMetropolisKernel_sq_real_ge_rwSmallSetMeasure`, `ProbabilityTheory.pos_and_rwMetropolisKernel_sq_real_ge_rwSmallSetMeasure`.

**Literature-linked results**

- *theorem, close match* — Reversibility, bounded k-step support propagation, failure of global Doeblin minorization, and two-step small-set Lebesgue minorization for uniform-interval RWMH. (29 declarations; Mengersen & Tweedie 1996; Roberts & Tweedie 1996; Roberts & Rosenthal 2004)

**Sources**: [Meyn & Tweedie 1993](https://doi.org/10.1007/978-1-4471-3267-7), *Markov Chains and Stochastic Stability*; [Robert & Casella 2004](https://doi.org/10.1007/978-1-4757-4145-2), *Monte Carlo Statistical Methods*; [Mengersen & Tweedie 1996](https://doi.org/10.1214/aos/1033066201), *Rates of Convergence of the Hastings and Metropolis Algorithms*; [Roberts & Tweedie 1996](https://doi.org/10.1093/biomet/83.1.95), *Geometric convergence and central limit theorems for multidimensional Hastings and Metropolis algorithms*; [Roberts & Rosenthal 2004](https://doi.org/10.1214/154957804100000024), *General state space Markov chains and MCMC algorithms*


### Multi-Level Monte Carlo Cost, Variance, and Giles Optimal Sample Allocation

`PaperLib.Probability.MonteCarlo.Multilevel.Allocation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/Multilevel/Allocation.lean) · 34 public theorems · 8 definitions · 466 lines

This module develops computational cost, total variance, theoretical MSE, and Giles's optimal sample allocation for Multi-Level Monte Carlo (MLMC) estimators:

- Total computational cost (`ProbabilityTheory.mlmcTotalCost`), total MLMC variance (`ProbabilityTheory.mlmcTotalVariance`), theoretical MLMC MSE (`ProbabilityTheory.mlmcTheoreticalMSE`), and tolerance acceptability (`ProbabilityTheory.IsAcceptableMLMCMSE`), together with bridges to `ProbabilityTheory.randomMLMCEstimator`.
- Giles continuous and discrete ceiling sample allocations (`ProbabilityTheory.mlmcOptimalSampleReal`, `ProbabilityTheory.mlmcOptimalSampleCount`), unweighted ratio-sum allocations (`ProbabilityTheory.mlmcRatioSampleReal`, `ProbabilityTheory.mlmcRatioSampleCount`), exact variance attainment, discrete ceiling bounds, global Cauchy--Schwarz cost optimality, and the non-unit-cost ratio-sum counterexample.

**Main declarations**

- `ProbabilityTheory.mlmcTotalCost`, `ProbabilityTheory.mlmcTotalVariance`, `ProbabilityTheory.mlmcTheoreticalMSE`, `ProbabilityTheory.IsAcceptableMLMCMSE`, `ProbabilityTheory.mlmcOptimalSampleReal`, `ProbabilityTheory.mlmcOptimalSampleCount`, `ProbabilityTheory.mlmcRatioSampleReal`, `ProbabilityTheory.mlmcRatioSampleCount`, `ProbabilityTheory.mlmcTotalVariance_mlmcOptimalSampleReal_eq`, `ProbabilityTheory.mlmcTotalCost_mlmcOptimalSampleReal_eq`, `ProbabilityTheory.mlmcTotalVariance_mlmcOptimalSampleCount_le`, `ProbabilityTheory.mlmcTotalCost_mlmcOptimalSampleCount_le`, `ProbabilityTheory.sq_sum_sqrt_mul_le_mlmcTotalVariance_mul_mlmcTotalCost`, `ProbabilityTheory.mlmcTotalCost_mlmcOptimalSampleReal_le`

**Literature-linked results**

- *theorem, exact match* — Variance attainment, ceiling cost bounds, and Cauchy-Schwarz global cost optimality of Giles's multilevel Monte Carlo sample allocation. (34 declarations; Giles 2008; Giles 2015; Heinrich 2001)

**Sources**: [Glasserman 2003](https://doi.org/10.1007/978-0-387-21617-1), *Monte Carlo Methods in Financial Engineering*; [Kloeden & Platen 1992](https://doi.org/10.1007/978-3-662-12616-5), *Numerical Solution of Stochastic Differential Equations*; [Giles 2008](https://doi.org/10.1287/opre.1070.0496), *Multilevel Monte Carlo Path Simulation*; [Giles 2015](https://doi.org/10.1017/s096249291500001x), *Multilevel Monte Carlo Methods*; [Heinrich 2001](https://doi.org/10.1007/3-540-45346-6_5), *Multilevel Monte Carlo Methods*


### Multi-Level Monte Carlo Estimators, Empirical Moments, and Telescoping

`PaperLib.Probability.MonteCarlo.Multilevel.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/Multilevel/Basic.lean) · 60 public theorems · 10 definitions · 702 lines

Flags: 5 formalization caveats

This module develops Monte Carlo and Multi-Level Monte Carlo (MLMC) estimator primitives, finite-sample empirical moments, and measure-theoretic telescoping and bias--variance decompositions:

1. Measure-theoretic estimator bias (`ProbabilityTheory.estimatorBias`), mean squared error (`ProbabilityTheory.meanSquaredError`), empirical Monte Carlo sample mean (`ProbabilityTheory.mcSampleMean`), and Bessel-corrected sample variance (`ProbabilityTheory.mcSampleBesselVariance`), together with bridges to `Finset.expect` and `TauCeti.finiteMean`, the Huygens--Steiner centered sum-of-squares identity (`ProbabilityTheory.sum_sq_sub_mcSampleMean`), and Bessel unbiasedness under homoscedastic pairwise uncorrelated observations (`ProbabilityTheory.integral_mcSampleBesselVariance_eq`).
2. Multi-level correction differences (`ProbabilityTheory.mlmcLevelDiff`), unified, split, and random MLMC estimators (`ProbabilityTheory.mlmcEstimator`, `ProbabilityTheory.mlmcSplitEstimator`, `ProbabilityTheory.randomMLMCEstimator`), empirical sample bias (`ProbabilityTheory.sampleBias`), and guarded empirical sample MSE (`ProbabilityTheory.sampleMSE`), together with pointwise and Bochner telescoping, $L^p$ integrability closure, pairwise-independent MLMC variance, and bias--variance MSE decomposition.

**Main declarations**

- `ProbabilityTheory.estimatorBias`, `ProbabilityTheory.meanSquaredError`, `ProbabilityTheory.mcSampleMean`, `ProbabilityTheory.mcSampleBesselVariance`, `ProbabilityTheory.mcSampleMean_eq_expect`, `ProbabilityTheory.mcSampleMean_eq_finiteMean`, `ProbabilityTheory.sum_sq_sub_mcSampleMean`, `ProbabilityTheory.covariance_mcSampleMean_mcSampleMean`, `ProbabilityTheory.integral_mcSampleBesselVariance_eq`
- `ProbabilityTheory.mlmcLevelDiff`, `ProbabilityTheory.mlmcEstimator`, `ProbabilityTheory.mlmcSplitEstimator`, `ProbabilityTheory.randomMLMCEstimator`, `ProbabilityTheory.sampleBias`, `ProbabilityTheory.sampleMSE`, `ProbabilityTheory.sum_mlmcLevelDiff_eq`, `ProbabilityTheory.meanSquaredError_eq_variance_add_estimatorBias_sq`, `ProbabilityTheory.integral_sum_mlmcLevelDiff_eq`, `ProbabilityTheory.variance_randomMLMCEstimator_eq`, `ProbabilityTheory.meanSquaredError_randomMLMCEstimator_eq`

**Literature-linked results**

- *theorem, exact match* — Huygens-Steiner identity, Bessel variance unbiasedness, telescoping expectation identity, pairwise-independent level variance additivity, and MLMC MSE decomposition. (60 declarations; Giles 2008; Giles 2015; Heinrich 2001)

**Sources**: [Asmussen & Glynn 2007](https://doi.org/10.1007/978-0-387-69033-9), *Stochastic Simulation: Algorithms and Analysis*; [Glasserman 2003](https://doi.org/10.1007/978-0-387-21617-1), *Monte Carlo Methods in Financial Engineering*; [Giles 2008](https://doi.org/10.1287/opre.1070.0496), *Multilevel Monte Carlo Path Simulation*; [Giles 2015](https://doi.org/10.1017/s096249291500001x), *Multilevel Monte Carlo Methods*; [Heinrich 2001](https://doi.org/10.1007/3-540-45346-6_5), *Multilevel Monte Carlo Methods*


### Bivariate Power Sums, Sample Covariance, and Coupled Variance Factors

`PaperLib.Probability.MonteCarlo.Multilevel.BivariatePowerSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/Multilevel/BivariatePowerSum.lean) · 77 public theorems · 5 definitions · 857 lines

Flags: 2 formalization caveats

This module develops deterministic finite-sample bivariate power sums, Bessel-corrected sample covariance, population and sample variance-of-sample-covariance factors, coupled level-difference variance estimators, and finite-sample sign witnesses:

1. **Finite-sample bivariate power sums** (`ProbabilityTheory.bivariatePowerSum`): $S^{a,b}(N, x, y) = \sum_{n=0}^{N-1} x_n^a y_n^b$, equipped with `_def`, `@[simp, grind =]` `_apply`, boundary evaluations at $N = 0, 1$, sample-count recursion, congruence, symmetry (`ProbabilityTheory.bivariatePowerSum_comm`), specialization to univariate `ProbabilityTheory.powerSum` at zero exponents and on equal sequences, bilinear homogeneity, binomial shift expansion (`ProbabilityTheory.bivariatePowerSum_add_const`), and degree-$4$ multiple-sum monomial expansions.
2. **Bessel-corrected sample covariance** (`ProbabilityTheory.mcSampleCovariance`): $s_N(x, y) = (N - 1)^{-1} \sum_{n=0}^{N-1} (x_n - \bar{x}_N)(y_n - \bar{y}_N)$, with symmetry, diagonal specialization to `ProbabilityTheory.mcSampleBesselVariance`, unconditional shift invariance, bilinear scaling, the polarization identity `ProbabilityTheory.mcSampleBesselVariance_sub_eq_mcSampleCovariance` expressing $S_N^2(u) - S_N^2(v) = s_N(u + v, u - v)$, and the exact bivariate power-sum identity `ProbabilityTheory.mcSampleCovariance_eq_bivariatePowerSum` for all $N \in \mathbb{N}$.
3. **Population and sample bivariate covariance variance factors** (`ProbabilityTheory.bivariateCovPopFactor`, `ProbabilityTheory.bivariateCovSampleFactor`, `ProbabilityTheory.coupledVarDiffSampleFactor`): $V_{2,N}^{\mathrm{biv}}(\mu_{2,0}, \mu_{0,2}, \mu_{1,1}, \mu_{2,2}) = \mu_{2,2} + \frac{\mu_{2,0}\mu_{0,2}}{N - 1} - \frac{N - 2}{N - 1}\mu_{1,1}^2$, its unbiased symmetric degree-$4$ sample estimator $\widehat{V}_{2,N}^{\mathrm{biv}}(x, y)$ (totalized to $0$ when $N \le 3$), and the coupled difference estimator $\widehat{V}_{2,N}^{\mathrm{diff}}(u, v) = \widehat{V}_{2,N}^{\mathrm{biv}}(u + v, u - v)$, together with symmetry, bilinear quadratic scaling, unconditional two-parameter translation invariance, diagonal specialization to `ProbabilityTheory.mcSampleVarFactor`, boundary reductions on $(u, u)$, $(u, 0)$, and $(0, v)$, and explicit $N = 4$ negativity and positivity witnesses.

**Main declarations**

- `ProbabilityTheory.bivariatePowerSum`, `ProbabilityTheory.bivariatePowerSum_def`, `ProbabilityTheory.bivariatePowerSum_apply`, `ProbabilityTheory.bivariatePowerSum_comm`, `ProbabilityTheory.bivariatePowerSum_zero_right_exp`, `ProbabilityTheory.bivariatePowerSum_zero_left_exp`, `ProbabilityTheory.bivariatePowerSum_self_eq_powerSum`, `ProbabilityTheory.bivariatePowerSum_const_mul`, `ProbabilityTheory.bivariatePowerSum_add_const`
- `ProbabilityTheory.mcSampleCovariance`, `ProbabilityTheory.mcSampleCovariance_def`, `ProbabilityTheory.mcSampleCovariance_apply`, `ProbabilityTheory.mcSampleCovariance_comm`, `ProbabilityTheory.mcSampleCovariance_self_eq_mcSampleBesselVariance`, `ProbabilityTheory.mcSampleCovariance_add_const`, `ProbabilityTheory.mcSampleCovariance_const_mul`, `ProbabilityTheory.mcSampleBesselVariance_sub_eq_mcSampleCovariance`, `ProbabilityTheory.mcSampleCovariance_eq_bivariatePowerSum`
- `ProbabilityTheory.bivariateCovPopFactor`, `ProbabilityTheory.bivariateCovPopFactor_def`, `ProbabilityTheory.bivariateCovPopFactor_apply`, `ProbabilityTheory.bivariateCovPopFactor_self_eq_sampleVarPopFactor`, `ProbabilityTheory.bivariateCovPopFactor_nonneg`
- `ProbabilityTheory.bivariateCovSampleFactor`, `ProbabilityTheory.bivariateCovSampleFactor_def`, `ProbabilityTheory.bivariateCovSampleFactor_apply`, `ProbabilityTheory.bivariateCovSampleFactor_comm`, `ProbabilityTheory.bivariateCovSampleFactor_const_mul`, `ProbabilityTheory.bivariateCovSampleFactor_add_const`, `ProbabilityTheory.bivariateCovSampleFactor_self_eq_mcSampleVarFactor`
- `ProbabilityTheory.coupledVarDiffSampleFactor`, `ProbabilityTheory.coupledVarDiffSampleFactor_def`, `ProbabilityTheory.coupledVarDiffSampleFactor_apply`, `ProbabilityTheory.coupledVarDiffSampleFactor_self`, `ProbabilityTheory.coupledVarDiffSampleFactor_zero_right`, `ProbabilityTheory.coupledVarDiffSampleFactor_zero_left`, `ProbabilityTheory.coupledVarDiffSampleFactor_const_mul`, `ProbabilityTheory.coupledVarDiffSampleFactor_add_const`, `ProbabilityTheory.exists_bivariateCovSampleFactor_neg`, `ProbabilityTheory.exists_bivariateCovSampleFactor_pos`, `ProbabilityTheory.exists_coupledVarDiffSampleFactor_neg`, `ProbabilityTheory.exists_coupledVarDiffSampleFactor_pos`

**Literature-linked results**

- *theorem, close match* — Binomial shift invariance, variance-difference polarization via sample covariance, power-sum representations, and fourth-degree symmetric covariance-variance identities. (77 declarations; Halmos 1946; Fisher 1930; Bierig & Chernov 2015)

**Sources**: [Serfling 1980](https://doi.org/10.1002/9780470316481), *Approximation Theorems of Mathematical Statistics*; [Asmussen & Glynn 2007](https://doi.org/10.1007/978-0-387-69033-9), *Stochastic Simulation: Algorithms and Analysis*; [Halmos 1946](https://doi.org/10.1214/aoms/1177731020), *The Theory of Unbiased Estimation*; [Fisher 1930](https://doi.org/10.1112/plms/s2-30.1.199), *Moments and Product Moments of Sampling Distributions*; [Bierig & Chernov 2015](https://doi.org/10.1007/s00211-014-0676-3), *Convergence Analysis of Multilevel Monte Carlo Variance Estimators and Application for Random Obstacle Problems*


### Giles's Multilevel Monte Carlo Complexity Theorem, Lagrange Optimality, and Witnesses

`PaperLib.Probability.MonteCarlo.Multilevel.Complexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/Multilevel/Complexity.lean) · 43 public theorems · 5 definitions · 1,372 lines

This module establishes Giles's Multilevel Monte Carlo (MLMC) complexity theorem (Giles 2015, Theorem 1), its measure-theoretic realization via `ProbabilityTheory.randomMLMCEstimator`, companion Lagrange and relative-tolerance characterizations, Monte Carlo vs.\ MLMC complexity exponent gaps, and unconditional regime and sharpness witnesses:

1. **Giles level counts, envelope sample allocations, and complexity cost factors**: `ProbabilityTheory.gilesLevelCount` (`_def`, `_apply`, `_pos`, bias decay `ProbabilityTheory.mul_two_pow_neg_gilesLevelCount_lt`, exponential upper bound `ProbabilityTheory.two_pow_gilesLevelCount_le`, and logarithmic growth `ProbabilityTheory.gilesLevelCount_add_one_le`, `ProbabilityTheory.exists_gilesLevelCount_add_one_le_mul_neg_log`), `ProbabilityTheory.gilesEnvelopeSampleCount` (`_def`, `_apply`, `_pos`), and `ProbabilityTheory.gilesCostFactor` (`_def`, `_apply`, regime specializations `_of_lt`, `_of_eq`, `_of_gt`, nonnegativity, and positivity).
2. **Geometric sum bounds and Giles's MLMC Complexity Theorem**: finite geometric sum bounds across negative, zero, and positive exponents, the ceiling dominance inequality `ProbabilityTheory.rpow_neg_div_le_gilesCostFactor` under $\alpha \ge \min(\beta, w) / 2$, explicit MSE and uniform cost bounds (`ProbabilityTheory.mlmcTheoreticalMSE_gilesEnvelopeSampleCount_lt`, `ProbabilityTheory.exists_mlmcTotalCost_gilesEnvelopeSampleCount_le`), the abstract complexity theorem `ProbabilityTheory.giles_mlmc_complexity_bounds`, and the full probability-space theorem `ProbabilityTheory.giles_randomMLMCEstimator_complexity`.
3. **Lagrange first-order optimality, relative tolerance, and MC-vs-MLMC exponent gaps**: the MLMC Lagrangian `ProbabilityTheory.mlmcLagrange` (`_def`, `_apply`), coordinate and multiplier derivatives (`ProbabilityTheory.hasDerivAt_mlmcLagrange`, `ProbabilityTheory.deriv_mlmcLagrange_eq`, `ProbabilityTheory.deriv_mlmcLagrange_eq_zero_iff`, `ProbabilityTheory.deriv_mlmcLagrange_eq_zero_iff_mlmcOptimalSampleReal`, `ProbabilityTheory.hasDerivAt_mlmcLagrange_multiplier`), relative-tolerance rescaling (`ProbabilityTheory.giles_relative_mlmc_complexity`, `ProbabilityTheory.giles_relative_randomMLMCEstimator_complexity`), and Monte Carlo vs.\ MLMC complexity gap theorems (`ProbabilityTheory.mlmc_exponent_lt_mc_exponent`, `ProbabilityTheory.two_lt_mc_exponent`, `ProbabilityTheory.exists_gilesCostFactor_le_mcCost`).
4. **Unconditional non-vacuity and sharpness witnesses**: concrete Rademacher infinite-product probability-space witnesses (`ProbabilityTheory.giles_randomMLMCEstimator_regime_witness`, `ProbabilityTheory.giles_mlmc_regime_one_witness`, `ProbabilityTheory.giles_mlmc_regime_two_witness`, `ProbabilityTheory.giles_mlmc_regime_three_witness`) instantiating all three regimes ($w < \beta$, $\beta = w$, $\beta < w$), together with the integer-rounding sharpness counterexample `ProbabilityTheory.not_exists_uniform_mlmcTotalCost_eq_inv_sq`.

**Main declarations**

- `ProbabilityTheory.gilesLevelCount`, `ProbabilityTheory.gilesEnvelopeSampleCount`, `ProbabilityTheory.gilesCostFactor`, `ProbabilityTheory.mlmcLagrange`.
- `ProbabilityTheory.mul_two_pow_neg_gilesLevelCount_lt`, `ProbabilityTheory.two_pow_gilesLevelCount_le`, `ProbabilityTheory.gilesLevelCount_add_one_le`, `ProbabilityTheory.exists_gilesLevelCount_add_one_le_mul_neg_log`, `ProbabilityTheory.rpow_neg_div_le_gilesCostFactor`.
- `ProbabilityTheory.giles_mlmc_complexity_bounds`, `ProbabilityTheory.giles_randomMLMCEstimator_complexity`, `ProbabilityTheory.giles_relative_mlmc_complexity`, `ProbabilityTheory.giles_relative_randomMLMCEstimator_complexity`.
- `ProbabilityTheory.hasDerivAt_mlmcLagrange`, `ProbabilityTheory.deriv_mlmcLagrange_eq_zero_iff`, `ProbabilityTheory.deriv_mlmcLagrange_eq_zero_iff_mlmcOptimalSampleReal`, `ProbabilityTheory.mlmc_exponent_lt_mc_exponent`, `ProbabilityTheory.two_lt_mc_exponent`, `ProbabilityTheory.exists_gilesCostFactor_le_mcCost`.
- `ProbabilityTheory.giles_mlmc_regime_one_witness`, `ProbabilityTheory.giles_mlmc_regime_two_witness`, `ProbabilityTheory.giles_mlmc_regime_three_witness`, `ProbabilityTheory.giles_randomMLMCEstimator_regime_witness`, `ProbabilityTheory.not_exists_uniform_mlmcTotalCost_eq_inv_sq`.

**Literature-linked results**

- *theorem, exact match* — Giles's three-regime multilevel Monte Carlo complexity theorem, Lagrangian stationarity characterization of optimal sample counts, and complexity exponent improvements over standard Monte Carlo. (43 declarations; Giles 2015; Giles 2008; Cliffe, Giles, Scheichl & Teckentrup 2011; Heinrich 2001)

**Sources**: [Kloeden & Platen 1992](https://doi.org/10.1007/978-3-662-12616-5), *Numerical Solution of Stochastic Differential Equations*; [Glasserman 2003](https://doi.org/10.1007/978-0-387-21617-1), *Monte Carlo Methods in Financial Engineering*; [Giles 2015](https://doi.org/10.1017/s096249291500001x), *Multilevel Monte Carlo Methods*; [Giles 2008](https://doi.org/10.1287/opre.1070.0496), *Multilevel Monte Carlo Path Simulation*; [Cliffe, Giles, Scheichl & Teckentrup 2011](https://doi.org/10.1007/s00791-011-0160-x), *Multilevel Monte Carlo Methods and Applications to Elliptic PDEs with Random Coefficients*; [Heinrich 2001](https://doi.org/10.1007/3-540-45346-6_5), *Multilevel Monte Carlo Methods*


### Mixed Central Moments, Bivariate Sample Covariance Variance, and Multilevel Variance Estimation

`PaperLib.Probability.MonteCarlo.Multilevel.CoupledVariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/Multilevel/CoupledVariance.lean) · 38 public theorems · 6 definitions · 1,433 lines

This module establishes the measure-theoretic theory of bivariate sample covariance variance, unbiased estimation of coupled fine--coarse variance-difference variance, and multilevel Bessel-variance telescoping estimation:

1. **Mixed central moments and Cauchy--Schwarz bounds** (`ProbabilityTheory.mixedCentralMoment`): $\mu_{a,b}(X, Y; \mu) = \int_\Omega (X - \mathbb{E}[X])^a (Y - \mathbb{E}[Y])^b\,\mathrm{d}\mu$, with `_def`, `@[simp, grind =]` `_apply`, symmetry, zero-exponent and diagonal reductions to `ProbabilityTheory.centralMoment`, identification $\mu_{1,1}(X, Y; \mu) = \mathrm{Cov}_\mu(X, Y)$, distributional invariance under paired `IdentDistrib`, the Cauchy--Schwarz inequalities $\mu_{1,1}^2 \le \mu_{2,2}$ and $\mu_{1,1}^2 \le \mu_{2,0}\mu_{0,2}$ for $X, Y \in L^4(\mu)$, and nonnegativity `ProbabilityTheory.bivariateCovPopFactor_mixedCentralMoment_nonneg` for $N \ge 2$.
2. **Expectation, variance, and unbiased variance-factor estimation for sample covariance and coupled variance differences**: for independent pairs $(X_n, Y_n)_{n < N}$ in $L^4(\mu)$ with common moments (and in particular i.i.d. pairs), unbiasedness of sample covariance (`ProbabilityTheory.integral_mcSampleCovariance_eq`), exact sample-covariance variance (`ProbabilityTheory.variance_mcSampleCovariance_eq`), coupled variance-difference variance (`ProbabilityTheory.variance_sub_mcSampleBesselVariance_eq`) for $N \ge 2$, and unbiasedness of `ProbabilityTheory.bivariateCovSampleFactor` and `ProbabilityTheory.coupledVarDiffSampleFactor` (`ProbabilityTheory.integral_bivariateCovSampleFactor_eq`, `ProbabilityTheory.integral_coupledVarDiffSampleFactor_eq_mul_variance`) for $N \ge 4$.
3. **Multilevel Bessel-variance telescoping estimator** (`ProbabilityTheory.mlmcVarianceLevelTerm`, `ProbabilityTheory.mlmcVarianceEstimator`, `ProbabilityTheory.randomMLMCVarianceLevelTerm`, `ProbabilityTheory.randomMLMCVarianceEstimator`): exact expectation telescoping to $\mathrm{Var}_\mu(U_{L-1, 0})$ (`ProbabilityTheory.integral_randomMLMCVarianceEstimator_eq`), levelwise-independent variance additivity (`ProbabilityTheory.variance_randomMLMCVarianceEstimator_eq`), and bias--variance MSE decomposition (`ProbabilityTheory.meanSquaredError_randomMLMCVarianceEstimator_eq`), together with a concrete four-sample independent Rademacher-pair non-vacuity witness (`ProbabilityTheory.exists_iid_four_coupledVariance_witness`).

**Main declarations**

- `ProbabilityTheory.mixedCentralMoment`, `ProbabilityTheory.mixedCentralMoment_def`, `ProbabilityTheory.mixedCentralMoment_apply`, `ProbabilityTheory.mixedCentralMoment_comm`, `ProbabilityTheory.mixedCentralMoment_zero_right`, `ProbabilityTheory.mixedCentralMoment_self_eq_centralMoment`, `ProbabilityTheory.sq_mixedCentralMoment_one_one_le_two_two`, `ProbabilityTheory.sq_mixedCentralMoment_one_one_le_mul`, `ProbabilityTheory.bivariateCovPopFactor_mixedCentralMoment_nonneg`
- `ProbabilityTheory.memLp_mcSampleCovariance_two`, `ProbabilityTheory.integrable_bivariateCovSampleFactor`, `ProbabilityTheory.integrable_coupledVarDiffSampleFactor`, `ProbabilityTheory.integral_mcSampleCovariance_eq`, `ProbabilityTheory.variance_mcSampleCovariance_eq`, `ProbabilityTheory.variance_sub_mcSampleBesselVariance_eq`, `ProbabilityTheory.integral_bivariateCovSampleFactor_eq`, `ProbabilityTheory.integral_coupledVarDiffSampleFactor_eq_mul_variance`
- `ProbabilityTheory.mlmcVarianceLevelTerm`, `ProbabilityTheory.mlmcVarianceEstimator`, `ProbabilityTheory.randomMLMCVarianceLevelTerm`, `ProbabilityTheory.randomMLMCVarianceEstimator`, `ProbabilityTheory.integral_randomMLMCVarianceEstimator_eq`, `ProbabilityTheory.variance_randomMLMCVarianceEstimator_eq`, `ProbabilityTheory.meanSquaredError_randomMLMCVarianceEstimator_eq`, `ProbabilityTheory.exists_iid_four_coupledVariance_witness`

**Literature-linked results**

- *theorem, close match* — Exact variance of Bessel sample covariance, variance of coupled fine-minus-coarse sample variances, and unbiasedness of fourth-degree bivariate variance factors. (38 declarations; Bierig & Chernov 2015; Halmos 1946; Fisher 1930)

**Sources**: [Serfling 1980](https://doi.org/10.1002/9780470316481), *Approximation Theorems of Mathematical Statistics*; [Asmussen & Glynn 2007](https://doi.org/10.1007/978-0-387-69033-9), *Stochastic Simulation: Algorithms and Analysis*; [Bierig & Chernov 2015](https://doi.org/10.1007/s00211-014-0676-3), *Convergence Analysis of Multilevel Monte Carlo Variance Estimators and Application for Random Obstacle Problems*; [Halmos 1946](https://doi.org/10.1214/aoms/1177731020), *The Theory of Unbiased Estimation*; [Giles 2015](https://doi.org/10.1017/s096249291500001x), *Multilevel Monte Carlo Methods*; [Fisher 1930](https://doi.org/10.1112/plms/s2-30.1.199), *Moments and Product Moments of Sampling Distributions*


### Multi-Level Monte Carlo Complexity and Three-Regime Giles Bounds

`PaperLib.Probability.MonteCarlo.Multilevel.GeometricComplexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/Multilevel/GeometricComplexity.lean) · 26 public theorems · 1 definitions · 1,047 lines

This module develops geometric mesh scaling, three-regime finite geometric-sum estimates, bias-driven finest-level selection, Giles's three-regime computational complexity theorem for Multi-Level Monte Carlo (MLMC) estimators, measure-theoretic probability-space bridges, and dyadic mesh realizations across all three complexity regimes:

1. Geometric mesh sizes `ProbabilityTheory.mlmcMeshSize` ($h_\ell = h_0 M^{-\ell}$ for $M > 0$ and $h_0 > 0$) with real-power scaling and monotonicity lemmas.
2. Geometric-sum bounds over $\ell \in \{0, \dots, L\}$ for $\sum_{\ell=0}^L M^{\theta \ell}$ in the three regimes $\theta < 0$, $\theta = 0$, and $\theta > 0$ (`ProbabilityTheory.sum_rpow_mul_le_of_neg`, `ProbabilityTheory.sum_rpow_mul_of_zero`, `ProbabilityTheory.sum_rpow_mul_le_of_pos`), together with bias-driven level-selection theorems (`ProbabilityTheory.exists_mlmcLevel_bias_lt`, `ProbabilityTheory.exists_mlmcLevel_bias_lt_of_le_one`) handling both the $L = 0$ and $L \ge 1$ regimes.
3. Giles's three-regime MLMC complexity theorem (`ProbabilityTheory.exists_mlmcOptimalSampleCount_complexity`, together with the split regime theorems `ProbabilityTheory.exists_mlmcOptimalSampleCount_complexity_of_gamma_lt_beta`, `ProbabilityTheory.exists_mlmcOptimalSampleCount_complexity_of_beta_eq_gamma`, and `ProbabilityTheory.exists_mlmcOptimalSampleCount_complexity_of_beta_lt_gamma`) with constant $c_4 > 0$ independent of $\varepsilon \in (0, e^{-1})$, and the measure-theoretic `ProbabilityTheory.randomMLMCEstimator` bridge (`ProbabilityTheory.meanSquaredError_randomMLMCEstimator_lt_of_isAcceptableMLMCMSE`, `ProbabilityTheory.exists_randomMLMCEstimator_complexity`, and `ProbabilityTheory.exists_randomMLMCEstimator_complexity_lt`).
4. Concrete dyadic mesh realizations (`ProbabilityTheory.exists_dyadic_mlmcOptimalSampleCount_complexity`, `ProbabilityTheory.exists_dyadic_mlmcComplexity_gamma_lt_beta`, `ProbabilityTheory.exists_dyadic_mlmcComplexity_beta_eq_gamma`, `ProbabilityTheory.exists_dyadic_mlmcComplexity_beta_lt_gamma`) instantiating all three asymptotic complexity regimes.

**Main declarations**

- `ProbabilityTheory.mlmcMeshSize`, `ProbabilityTheory.mlmcMeshSize_rpow_eq`, `ProbabilityTheory.mlmcMeshSize_antitone`, `ProbabilityTheory.mlmcMeshSize_rpow_antitone`, `ProbabilityTheory.mlmcMeshSize_rpow_monotone_of_nonpos`
- `ProbabilityTheory.sum_rpow_mul_le_of_neg`, `ProbabilityTheory.sum_rpow_mul_of_zero`, `ProbabilityTheory.sum_rpow_mul_le_of_pos`
- `ProbabilityTheory.exists_mlmcLevel_bias_lt`, `ProbabilityTheory.exists_mlmcLevel_bias_lt_of_le_one`
- `ProbabilityTheory.exists_mlmcOptimalSampleCount_complexity_of_gamma_lt_beta`, `ProbabilityTheory.exists_mlmcOptimalSampleCount_complexity_of_beta_eq_gamma`, `ProbabilityTheory.exists_mlmcOptimalSampleCount_complexity_of_beta_lt_gamma`, `ProbabilityTheory.exists_mlmcOptimalSampleCount_complexity`
- `ProbabilityTheory.meanSquaredError_randomMLMCEstimator_lt_of_isAcceptableMLMCMSE`, `ProbabilityTheory.exists_randomMLMCEstimator_complexity`, `ProbabilityTheory.exists_randomMLMCEstimator_complexity_lt`
- `ProbabilityTheory.exists_dyadic_mlmcOptimalSampleCount_complexity`, `ProbabilityTheory.exists_dyadic_mlmcComplexity_gamma_lt_beta`, `ProbabilityTheory.exists_dyadic_mlmcComplexity_beta_eq_gamma`, `ProbabilityTheory.exists_dyadic_mlmcComplexity_beta_lt_gamma`

**Literature-linked results**

- *theorem, exact match* — Finite geometric-sum bounds across negative, critical, and positive exponents and Giles's three-regime computational complexity bounds on geometric meshes. (26 declarations; Giles 2008; Giles 2015; Cliffe, Giles, Scheichl & Teckentrup 2011)

**Sources**: [Kloeden & Platen 1992](https://doi.org/10.1007/978-3-662-12616-5), *Numerical Solution of Stochastic Differential Equations*; [Asmussen & Glynn 2007](https://doi.org/10.1007/978-0-387-69033-9), *Stochastic Simulation: Algorithms and Analysis*; [Giles 2008](https://doi.org/10.1287/opre.1070.0496), *Multilevel Monte Carlo Path Simulation*; [Cliffe, Giles, Scheichl & Teckentrup 2011](https://doi.org/10.1007/s00791-011-0160-x), *Multilevel Monte Carlo Methods and Applications to Elliptic PDEs with Random Coefficients*; [Giles 2015](https://doi.org/10.1017/s096249291500001x), *Multilevel Monte Carlo Methods*


### Hilbert-Space Multi-Level Monte Carlo Moments, Telescoping, and Variance Decomposition

`PaperLib.Probability.MonteCarlo.Multilevel.Hilbert` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/Multilevel/Hilbert.lean) · 86 public theorems · 8 definitions · 1,420 lines

This module develops bias, mean squared error (MSE), variance, orthogonality and independence additivity, and Multi-Level Monte Carlo (MLMC) telescoping and MSE decomposition for random variables taking values in a general real Hilbert space $H$, following Bierig and Chernov (2015) and the consistent-space Hilbert MLMC framework:

1. **Hilbert-space estimator moments and bias--variance decomposition**: `ProbabilityTheory.hilbertBias`, `ProbabilityTheory.hilbertMSE`, and `ProbabilityTheory.hilbertVariance`, with nonnegativity, scaling, shift invariance, the second-moment identity `ProbabilityTheory.hilbertVariance_eq_integral_norm_sq_sub`, `ProbabilityTheory.hilbertMSE_eq_hilbertVariance_add_norm_sq_bias`, and `ProbabilityTheory.hilbertMSE_integral_eq_hilbertVariance`.
2. **Continuous linear operators and isometry invariance**: `ProbabilityTheory.hilbertBias_comp_continuousLinearMap`, `ProbabilityTheory.hilbertVariance_continuousLinearMap_comp_le`, `ProbabilityTheory.hilbertMSE_continuousLinearMap_comp_le`, `ProbabilityTheory.hilbertBias_isometry_comp`, `ProbabilityTheory.hilbertVariance_isometry_comp`, and `ProbabilityTheory.hilbertMSE_isometry_comp`.
3. **Orthogonality and independence additivity**: bilinear expansions (`ProbabilityTheory.hilbertVariance_add_eq`, `ProbabilityTheory.hilbertVariance_sum_eq_sum_sum`), orthogonal additivity (`ProbabilityTheory.hilbertVariance_add_of_integral_inner_eq_zero`, `ProbabilityTheory.hilbertVariance_sum_of_integral_inner_eq_zero`), independence factorization (`ProbabilityTheory.integral_inner_eq_inner_integral_of_indepFun`, `ProbabilityTheory.integral_inner_sub_mean_eq_zero_of_indepFun`), and Bienaymé additivity (`ProbabilityTheory.hilbertVariance_add_of_indepFun`, `ProbabilityTheory.hilbertVariance_sum_of_pairwise_indepFun`).
4. **Hilbert-space MLMC estimators, telescoping, and MSE decomposition**: `ProbabilityTheory.hilbertMLMCLevelDiff`, `ProbabilityTheory.hilbertMLMCEstimator`, and `ProbabilityTheory.hilbertRandomMLMCEstimator`, pointwise and Bochner telescoping, $L^p(\mu)$ closure, unbiasedness, level-wise variance decomposition (`ProbabilityTheory.hilbertVariance_hilbertRandomMLMCEstimator_eq`), and MLMC MSE decomposition (`ProbabilityTheory.hilbertMSE_hilbertRandomMLMCEstimator_eq`).
5. **Scalar bridges and Euclidean witnesses**: identifications at $H = \mathbb{R}$ (`ProbabilityTheory.hilbertBias_real_eq_estimatorBias`, `ProbabilityTheory.hilbertMSE_real_eq_meanSquaredError`, `ProbabilityTheory.hilbertVariance_real_eq_variance`, `ProbabilityTheory.hilbertMLMCLevelDiff_real_eq_mlmcLevelDiff`, `ProbabilityTheory.hilbertRandomMLMCEstimator_real_eq_randomMLMCEstimator`), and concrete non-degenerate Rademacher product witnesses on `EuclideanSpace ℝ (Fin 2)` (`ProbabilityTheory.hilbert_variance_decomposition_witness`, `ProbabilityTheory.hilbert_mlmc_two_level_witness`).

**Main declarations**

- `ProbabilityTheory.hilbertBias`, `ProbabilityTheory.hilbertMSE`, `ProbabilityTheory.hilbertVariance`, `ProbabilityTheory.hilbertMLMCLevelDiff`, `ProbabilityTheory.hilbertMLMCEstimator`, `ProbabilityTheory.hilbertRandomMLMCEstimator`
- `ProbabilityTheory.hilbertVariance_eq_integral_norm_sq_sub`, `ProbabilityTheory.hilbertMSE_eq_hilbertVariance_add_norm_sq_bias`, `ProbabilityTheory.hilbertMSE_integral_eq_hilbertVariance`
- `ProbabilityTheory.hilbertBias_comp_continuousLinearMap`, `ProbabilityTheory.hilbertVariance_isometry_comp`
- `ProbabilityTheory.integral_inner_eq_inner_integral_of_indepFun`, `ProbabilityTheory.integral_inner_sub_mean_eq_zero_of_indepFun`, `ProbabilityTheory.hilbertVariance_add_of_integral_inner_eq_zero`, `ProbabilityTheory.hilbertVariance_add_of_indepFun`, `ProbabilityTheory.hilbertVariance_sum_of_pairwise_indepFun`
- `ProbabilityTheory.sum_hilbertMLMCLevelDiff_eq`, `ProbabilityTheory.integral_sum_hilbertMLMCLevelDiff_eq`, `ProbabilityTheory.integral_hilbertRandomMLMCEstimator_eq`, `ProbabilityTheory.hilbertVariance_hilbertRandomMLMCEstimator_eq`, `ProbabilityTheory.hilbertMSE_hilbertRandomMLMCEstimator_eq`
- `ProbabilityTheory.hilbertVariance_real_eq_variance`, `ProbabilityTheory.hilbertMSE_real_eq_meanSquaredError`
- `ProbabilityTheory.hilbert_variance_decomposition_witness`, `ProbabilityTheory.hilbert_mlmc_two_level_witness`

**Literature-linked results**

- *theorem, exact match* — Hilbert-space bias-variance decomposition, isometry invariance, orthogonal and pairwise-independent variance additivity, and Hilbert MLMC telescoping MSE identities. (86 declarations; Bierig & Chernov 2015; Heinrich 2001; Cliffe, Giles, Scheichl & Teckentrup 2011)

**Sources**: [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Kloeden & Platen 1992](https://doi.org/10.1007/978-3-662-12616-5), *Numerical Solution of Stochastic Differential Equations*; [Bierig & Chernov 2015](https://doi.org/10.1007/s00211-014-0676-3), *Convergence Analysis of Multilevel Monte Carlo Variance Estimators and Application for Random Obstacle Problems*; [Heinrich 2001](https://doi.org/10.1007/3-540-45346-6_5), *Multilevel Monte Carlo Methods*; [Cliffe, Giles, Scheichl & Teckentrup 2011](https://doi.org/10.1007/s00791-011-0160-x), *Multilevel Monte Carlo Methods and Applications to Elliptic PDEs with Random Coefficients*


### Finite-Sample Power Sums, Fourth $h$-Statistic, Polyache, and Variance Factors

`PaperLib.Probability.MonteCarlo.Multilevel.PowerSumMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/Multilevel/PowerSumMoments.lean) · 75 public theorems · 5 definitions · 657 lines

Flags: 4 formalization caveats

This module develops deterministic finite-sample power sums, higher-order unbiased symmetric sample-moment statistics, population and sample variance-of-sample-variance factors, finite-sample sign witnesses, and $L^4$ power-sum integrability guards:

1. **Finite-sample power sums** (`ProbabilityTheory.powerSum`): $S_r(N, y) = \sum_{n=0}^{N-1} y_n^r$, equipped with `_def`, `@[simp, grind =]` `_apply`, boundary evaluations, sample-count recursion, congruence, homogeneity, parity, binomial shift expansions, degree-$4$ monomial product expansions, and the exact bridge from `ProbabilityTheory.mcSampleBesselVariance` to `powerSum` for all $N \in \mathbb{N}$ (`ProbabilityTheory.mcSampleBesselVariance_eq_powerSum`).
2. **Dwyer's fourth $h$-statistic and Tracy--Gupta polyache** (`ProbabilityTheory.hStat4`, `ProbabilityTheory.polyache22`): unbiased symmetric estimators of the fourth central moment $\mu_4$ and squared variance $\mu_2^2$ for $N \ge 4$ (totalized to $0$ for $N \le 3$), with exact degree-$4$ homogeneity and unconditional shift invariance for all $N \in \mathbb{N}$.
3. **Population and sample variance-of-sample-variance factors** (`ProbabilityTheory.sampleVarPopFactor`, `ProbabilityTheory.mcSampleVarFactor`): $V_2(N, \mu_2, \mu_4) = \mu_4 - \mu_2^2 (N - 3)/(N - 1)$ and its $h$-statistic estimator $\widehat{V}_{2,N}(y) = h_4(N, y) - h_{\{2,2\}}(N, y) (N - 3)/(N - 1)$, with nonnegativity of $V_2$ for $N \ge 2$ when $\mu_2^2 \le \mu_4$ and finite-sample sign witnesses showing that $\widehat{V}_{2,4}$ takes both negative ($-32/9$ on $(-1, -1, 1, 1)$) and positive ($2500$ on $(0, 0, 0, 10)$) values.
4. **Central-moment nonnegativity and $L^4$ power-sum integrability**: distributional invariance of central moments (`ProbabilityTheory.IdentDistrib.centralMoment_eq`), the bound $\mu_2(Y; \mu)^2 \le \mu_4(Y; \mu)$ (`ProbabilityTheory.sq_centralMoment_two_le_centralMoment_four`), nonnegativity `ProbabilityTheory.sampleVarPopFactor_centralMoment_nonneg` for $Y \in L^4(\mu)$, fourfold product integrability (`ProbabilityTheory.integrable_mul_four_of_memLp_four`), and integrability of $S_r(N, Y)$ ($r \le 4$) and degree-$4$ power-sum monomials.

**Main declarations**

- `ProbabilityTheory.powerSum`, `ProbabilityTheory.powerSum_def`, `ProbabilityTheory.powerSum_apply`, `ProbabilityTheory.powerSum_const_mul`, `ProbabilityTheory.powerSum_add_const`, `ProbabilityTheory.mcSampleBesselVariance_eq_powerSum`
- `ProbabilityTheory.hStat4`, `ProbabilityTheory.hStat4_def`, `ProbabilityTheory.hStat4_apply`, `ProbabilityTheory.hStat4_const_mul`, `ProbabilityTheory.hStat4_add_const`
- `ProbabilityTheory.polyache22`, `ProbabilityTheory.polyache22_def`, `ProbabilityTheory.polyache22_apply`, `ProbabilityTheory.polyache22_const_mul`, `ProbabilityTheory.polyache22_add_const`
- `ProbabilityTheory.sampleVarPopFactor`, `ProbabilityTheory.sampleVarPopFactor_def`, `ProbabilityTheory.sampleVarPopFactor_apply`, `ProbabilityTheory.sampleVarPopFactor_nonneg`, `ProbabilityTheory.sampleVarPopFactor_centralMoment_nonneg`
- `ProbabilityTheory.mcSampleVarFactor`, `ProbabilityTheory.mcSampleVarFactor_def`, `ProbabilityTheory.mcSampleVarFactor_apply`, `ProbabilityTheory.mcSampleVarFactor_const_mul`, `ProbabilityTheory.mcSampleVarFactor_add_const`, `ProbabilityTheory.exists_mcSampleVarFactor_neg`, `ProbabilityTheory.exists_mcSampleVarFactor_pos`
- `ProbabilityTheory.sq_centralMoment_two_le_centralMoment_four`, `ProbabilityTheory.IdentDistrib.centralMoment_eq`, `ProbabilityTheory.integrable_mul_four_of_memLp_four`, `ProbabilityTheory.integrable_powerSum`

**Literature-linked results**

- *theorem, close match* — Shift invariance, homogeneity, degree-four power-sum product expansions, and nonnegativity of population variance-of-variance factors. (75 declarations; Halmos 1946; Fisher 1930; Bierig & Chernov 2015)

**Sources**: [Serfling 1980](https://doi.org/10.1002/9780470316481), *Approximation Theorems of Mathematical Statistics*; [McCullagh 2018](https://doi.org/10.1201/9781351077118), *Tensor Methods in Statistics*; [Halmos 1946](https://doi.org/10.1214/aoms/1177731020), *The Theory of Unbiased Estimation*; [Fisher 1930](https://doi.org/10.1112/plms/s2-30.1.199), *Moments and Product Moments of Sampling Distributions*; [Bierig & Chernov 2015](https://doi.org/10.1007/s00211-014-0676-3), *Convergence Analysis of Multilevel Monte Carlo Variance Estimators and Application for Random Obstacle Problems*


### Higher-Order Sample Moments, Unbiased $h$-Statistics, and Cho's Variance Formula

`PaperLib.Probability.MonteCarlo.Multilevel.SampleVarianceMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/Multilevel/SampleVarianceMoments.lean) · 14 public theorems · 1 definitions · 808 lines

This module establishes $L^2$/$L^4$ integrability, centered degree-$4$ power-sum expectations, Cho's exact variance formula for the Bessel-corrected sample variance, unbiasedness of Dwyer's fourth $h$-statistic, the Tracy--Gupta polyache, and the sample variance-of-variance estimator, and a concrete four-coordinate i.i.d. Rademacher witness:

1. **Measurability and $L^2$/$L^4$ integrability** (`ProbabilityTheory.memLp_mcSampleBesselVariance_two`, `ProbabilityTheory.integrable_hStat4`, `ProbabilityTheory.integrable_polyache22`, `ProbabilityTheory.integrable_mcSampleVarFactor`): on any probability space, $L^4(\mu)$ membership of $Y_0, \dots, Y_{N-1}$ implies $S_N^2(Y) \in L^2(\mu)$ and Bochner integrability of $h_4(N, Y)$, $h_{\{2,2\}}(N, Y)$, and $\widehat{V}_{2,N}(Y)$.
2. **Unbiasedness and Cho's variance formula**: via centered fourfold-product expectations for independent common-moment (and in particular i.i.d.) $L^4(\mu)$ observations, unbiasedness `ProbabilityTheory.integral_hStat4_eq` and `ProbabilityTheory.integral_polyache22_eq` for $N \ge 4$, Cho's sample-variance variance identity `ProbabilityTheory.variance_mcSampleBesselVariance_eq` for $N \ge 2$, and unbiasedness `ProbabilityTheory.integral_mcSampleVarFactor_eq` and `ProbabilityTheory.integral_mcSampleVarFactor_eq_mul_variance` for $N \ge 4$.
3. **Joint non-vacuity witness** (`ProbabilityTheory.exists_iid_four_sampleMoments_witness`): four i.i.d. symmetric $\{-1, +1\}$ Rademacher coordinates on `Fin 4 → Bool` jointly satisfying all hypotheses with $\mu_2 = \mu_4 = 1$, $\mathrm{Var}(S_4^2) = 1/6$, and $\mathbb{E}[\widehat{V}_{2,4}] = 2/3$.

**Main declarations**

- `ProbabilityTheory.memLp_mcSampleBesselVariance_two`, `ProbabilityTheory.integrable_hStat4`, `ProbabilityTheory.integrable_polyache22`, `ProbabilityTheory.integrable_mcSampleVarFactor`
- `ProbabilityTheory.integral_hStat4_eq_of_moments`, `ProbabilityTheory.integral_hStat4_eq`, `ProbabilityTheory.integral_polyache22_eq_of_moments`, `ProbabilityTheory.integral_polyache22_eq`
- `ProbabilityTheory.variance_mcSampleBesselVariance_eq_of_moments`, `ProbabilityTheory.variance_mcSampleBesselVariance_eq`, `ProbabilityTheory.integral_mcSampleVarFactor_eq_of_moments`, `ProbabilityTheory.integral_mcSampleVarFactor_eq`, `ProbabilityTheory.integral_mcSampleVarFactor_eq_mul_variance`
- `ProbabilityTheory.exists_iid_four_sampleMoments_witness`

**Literature-linked results**

- *theorem, close match* — Fourth-moment integrability, exact finite-sample variance of Bessel-corrected sample variance, and unbiasedness of the fourth h-statistic, polyache, and variance-of-variance estimator. (14 declarations; Halmos 1946; Fisher 1930; Bierig & Chernov 2015)

**Sources**: [Serfling 1980](https://doi.org/10.1002/9780470316481), *Approximation Theorems of Mathematical Statistics*; [McCullagh 2018](https://doi.org/10.1201/9781351077118), *Tensor Methods in Statistics*; [Halmos 1946](https://doi.org/10.1214/aoms/1177731020), *The Theory of Unbiased Estimation*; [Fisher 1930](https://doi.org/10.1112/plms/s2-30.1.199), *Moments and Product Moments of Sampling Distributions*; [Bierig & Chernov 2015](https://doi.org/10.1007/s00211-014-0676-3), *Convergence Analysis of Multilevel Monte Carlo Variance Estimators and Application for Random Obstacle Problems*


### Almost-Sure Consistency of Continuous Stochastic Gradient (CSG) Estimators

`PaperLib.Probability.MonteCarlo.NearestSampleEstimator.Consistency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/NearestSampleEstimator/Consistency.lean) · 20 public theorems · 0 definitions · 981 lines

Asymptotic consistency theory for nearest-sample Voronoi integration estimators (Grieshammer–Pflug–Stingl–Uihlein 2023, Lemma 4.6 and Remark 4.2): measure-support inclusions and boundedness under binary products, joint mutual independence and product laws for independent random processes, bi-Lipschitz equivalence of definite seminorms on finite-dimensional normed spaces, uniform almost-sure nearest-sample dispersion vanishing, and almost-sure convergence $\|J(u_n) - \widehat{J}_{n+1}(u_n)\| \to 0$ on totally bounded domains, proper spaces, Lipschitz integrands, norm-induced distances, and two-source product uncertainties, together with non-vacuity and sharpness witnesses.

**Main declarations**

- `PaperLib.ProbabilityTheory.support_prod_subset`, `PaperLib.ProbabilityTheory.support_prod_eq`, `PaperLib.ProbabilityTheory.isBounded_support_prod`, `PaperLib.ProbabilityTheory.totallyBounded_support_prod`: support inclusion/identity and preservation of boundedness and total boundedness under `Measure.prod`.
- `PaperLib.ProbabilityTheory.iIndepFun_prod_of_indepFun_of_measurable`, `PaperLib.ProbabilityTheory.iIndepFun_prod_of_indepFun`, `PaperLib.ProbabilityTheory.identDistrib_prod_of_indepFun`: joint mutual independence and product distribution for two independent stochastic processes.
- `PaperLib.ProbabilityTheory.seminorm_le_const_mul_norm`, `PaperLib.ProbabilityTheory.exists_lipschitzWith_seminorm_of_finiteDimensional`, `PaperLib.ProbabilityTheory.continuous_seminorm_of_finiteDimensional`, `PaperLib.ProbabilityTheory.seminorm_bilipschitz_of_eq_zero`: Lipschitz continuity and bi-Lipschitz equivalence of definite seminorms in finite dimensions.
- `PaperLib.ProbabilityTheory.ae_eventually_nearestSampleDist_lt`: uniform almost-sure nearest-sample dispersion vanishing over `μ.support`.
- `PaperLib.ProbabilityTheory.integrable_of_uniformContinuousOn_totallyBounded_support`, `PaperLib.ProbabilityTheory.integrable_of_uniformContinuousOn_support`, `PaperLib.ProbabilityTheory.ae_tendsto_norm_integral_sub_csgEstimator_zero`, `PaperLib.ProbabilityTheory.ae_tendsto_csgEstimator_of_lipschitzOn`, `PaperLib.ProbabilityTheory.ae_tendsto_csgEstimator_of_continuousOn`, `PaperLib.ProbabilityTheory.ae_tendsto_csgEstimator_dist_of_continuousOn`, `PaperLib.ProbabilityTheory.ae_tendsto_csgEstimator_seminorm_of_continuousOn`, `PaperLib.ProbabilityTheory.ae_tendsto_csgEstimator_prod_seminorm_of_continuousOn`: almost-sure CSG integral consistency across pseudometric, Lipschitz, proper-space, finite-dimensional seminorm, and independent two-source product settings.
- `PaperLib.ProbabilityTheory.ae_tendsto_csgEstimator_twoAtom_infinitePi`, `PaperLib.ProbabilityTheory.ae_not_tendsto_csgEstimator_dependent_twoAtom`, `PaperLib.ProbabilityTheory.not_tendsto_csgEstimator_const_dirac`: infinite-product non-vacuity witness and sharpness counterexamples for independence and identical distribution.

**Literature-linked results**

- *theorem, close match* — Uniform almost-sure vanishing of nearest-sample dispersion on totally bounded supports and almost-sure consistency of nearest-sample Voronoi integration estimators. (20 declarations; Cover & Hart 1967; Stone 1977; Györfi, Kohler, Krzyżak & Walk 2002)

**Sources**: [Devroye, Györfi & Lugosi 1996](https://doi.org/10.1007/978-1-4612-0711-5), *A Probabilistic Theory of Pattern Recognition*; [Graf & Luschgy 2000](https://doi.org/10.1007/bfb0103945), *Foundations of Quantization for Probability Distributions*; [Cover & Hart 1967](https://doi.org/10.1109/tit.1967.1053964), *Nearest Neighbor Pattern Classification*; [Stone 1977](https://doi.org/10.1214/aos/1176343886), *Consistent Nonparametric Regression*; [Györfi, Kohler, Krzyżak & Walk 2002](https://doi.org/10.1007/b97848), *A Distribution-Free Theory of Nonparametric Regression*


### Nearest-Sample Voronoi Partitions and Integration Weights

`PaperLib.Probability.MonteCarlo.NearestSampleEstimator.Weights` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/NearestSampleEstimator/Weights.lean) · 44 public theorems · 9 definitions · 653 lines

Deterministic nearest-sample Voronoi partitions, canonical tie-breaking minimization on `Fin K`, exact measure integration weights, piecewise-constant nearest-sample interpolants and Bochner integral identities, quadrature (pseudoexact) and empirical nearest-sample integration weights (prefixed `csg` for continuous stochastic gradient estimators), and limited-memory eviction indices for general parametric integrals $J(u) = \int_X j(u, x)\,d\mu(x)$.

**Main declarations**

- `PaperLib.ProbabilityTheory.minWeightIdx`, `PaperLib.ProbabilityTheory.minWeightIdx_eq_iff`, `PaperLib.ProbabilityTheory.minWeightIdx_le`, `PaperLib.ProbabilityTheory.minWeightIdx_lt_of_lt`: canonical minimal-index argmin on `Fin K` (`[NeZero K]`), serving also as the limited-memory eviction index for integration weights.
- `PaperLib.ProbabilityTheory.nearestSampleIdx`, `PaperLib.ProbabilityTheory.nearestSampleIdx_def`, `PaperLib.ProbabilityTheory.nearestSampleIdx_eq_iff`, `PaperLib.ProbabilityTheory.nearestSampleIdx_le`, `PaperLib.ProbabilityTheory.nearestSampleIdx_lt_of_lt`, `PaperLib.ProbabilityTheory.measurable_nearestSampleIdx`: canonical tie-breaking nearest-sample index minimizing $k \mapsto \delta((u, x), (u_k, x_k))$.
- `PaperLib.ProbabilityTheory.voronoiSlice`, `PaperLib.ProbabilityTheory.voronoiSlice_def`, `PaperLib.ProbabilityTheory.mem_voronoiSlice_iff`, `PaperLib.ProbabilityTheory.pairwise_disjoint_voronoiSlice`, `PaperLib.ProbabilityTheory.iUnion_voronoiSlice_eq_univ`, `PaperLib.ProbabilityTheory.measurableSet_voronoiSlice`: Voronoi slices $M_k^K(u) = \{x \in X : \tau_\delta(u, x; K) = k\}$, partition identities, and measurability.
- `PaperLib.ProbabilityTheory.csgExactWeight`, `PaperLib.ProbabilityTheory.csgExactWeight_def`, `PaperLib.ProbabilityTheory.csgExactWeight_nonneg`, `PaperLib.ProbabilityTheory.sum_csgExactWeight_eq_one`, `PaperLib.ProbabilityTheory.csgInterpolant`, `PaperLib.ProbabilityTheory.csgEstimator`, `PaperLib.ProbabilityTheory.integrable_csgInterpolant`, `PaperLib.ProbabilityTheory.integral_csgInterpolant_eq_csgEstimator`: exact measure weights, piecewise-constant nearest-sample interpolant, nearest-sample estimator, and Bochner integral representation $\int_X \widehat{j}_K(u, x)\,d\mu(x) = \widehat{J}_K(u)$.
- `PaperLib.ProbabilityTheory.csgQuadratureWeight`, `PaperLib.ProbabilityTheory.csgEmpiricalWeight`, `PaperLib.ProbabilityTheory.csgQuadratureWeight_nonneg`, `PaperLib.ProbabilityTheory.sum_csgQuadratureWeight_eq_sum`, `PaperLib.ProbabilityTheory.sum_csgQuadratureWeight_eq_one`, `PaperLib.ProbabilityTheory.csgQuadratureWeight_eq_csgExactWeight_diracSum`, `PaperLib.ProbabilityTheory.csgEmpiricalWeight_nonneg`, `PaperLib.ProbabilityTheory.sum_csgEmpiricalWeight_eq_one`: quadrature (pseudoexact) and empirical nearest-sample weights and their discrete-measure representation.
- `PaperLib.ProbabilityTheory.twoAtomProbMeasure`, `PaperLib.ProbabilityTheory.csgExactWeight_twoAtomProbMeasure_zero`, `PaperLib.ProbabilityTheory.csgExactWeight_twoAtomProbMeasure_one`, `PaperLib.ProbabilityTheory.csgEstimator_twoAtomProbMeasure`, `PaperLib.ProbabilityTheory.csgExactWeight_twoAtomProbMeasure_collapsed`: concrete two-atom evaluation and tie-breaking examples.

**Literature-linked results**

- *theorem, close match* — Measurable Voronoi partition identities, unit-sum conservation of nearest-sample weights, and Bochner integral representation of nearest-sample estimators. (44 declarations; Cover & Hart 1967; Stone 1977; Devroye, Györfi & Lugosi 1996)

**Sources**: [Graf & Luschgy 2000](https://doi.org/10.1007/bfb0103945), *Foundations of Quantization for Probability Distributions*; [Györfi, Kohler, Krzyżak & Walk 2002](https://doi.org/10.1007/b97848), *A Distribution-Free Theory of Nonparametric Regression*; [Cover & Hart 1967](https://doi.org/10.1109/tit.1967.1053964), *Nearest Neighbor Pattern Classification*; [Stone 1977](https://doi.org/10.1214/aos/1176343886), *Consistent Nonparametric Regression*; [Devroye, Györfi & Lugosi 1996](https://doi.org/10.1007/978-1-4612-0711-5), *A Probabilistic Theory of Pattern Recognition*


### Prior-Reversible Metropolis–Hastings, Preconditioned Crank–Nicolson, and Blockwise MwG

`PaperLib.Probability.MonteCarlo.PreconditionedCrankNicolson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/PreconditionedCrankNicolson.lean) · 56 public theorems · 10 definitions · 964 lines

General measure-space prior-reversible Metropolis–Hastings (Tierney), the preconditioned Crank–Nicolson (pCN) Gaussian MCMC kernel on real Banach spaces (Cotter–Roberts–Stuart–White), and coordinate-block / Metropolis-within-Gibbs (MwG) stationarity theorems on product spaces:

1. **Prior-reversible Metropolis–Hastings**: potential-difference acceptance `ProbabilityTheory.gibbsAcceptProb`, detailed balance of `acceptRejectKernel` for density tilts `μ₀.withDensity L` under `μ₀`-reversible proposals (`ProbabilityTheory.isReversible_acceptRejectKernel_withDensity`), and reversibility/invariance for `ProbabilityTheory.gibbsPosterior`.
2. **Preconditioned Crank–Nicolson (pCN)**: affine proposal map `ProbabilityTheory.pcnProposalMap`, Markov proposal kernel `ProbabilityTheory.pcnProposalKernel`, Banach-space Gaussian reversibility `ProbabilityTheory.isReversible_pcnProposalKernel` via dual characteristic functions, and the pCN MCMC kernel `ProbabilityTheory.pcnKernel`.
3. **Coordinate-block lifts and Metropolis-within-Gibbs (MwG)**: block/product proposals `ProbabilityTheory.blockFirstProposal`, `ProbabilityTheory.blockSecondProposal`, and `ProbabilityTheory.jointProductProposal`, product-measure reversibility, two-block MwG scan `ProbabilityTheory.mwgKernel`, joint Gibbs kernel `ProbabilityTheory.jointGibbsKernel`, and hybrid base-measure density-prior block updates.
4. **Non-vacuity and sharpness witnesses**: positive pCN witness on `gaussianReal 0 1` and negative sharpness witness refuting invariance/reversibility of uncentered pCN on `gaussianReal 1 1`.

**Main declarations**

- `ProbabilityTheory.gibbsAcceptProb`, `ProbabilityTheory.gibbsAcceptProb_eq_targetRatioAcceptProb`, `ProbabilityTheory.isReversible_acceptRejectKernel_withDensity`, `ProbabilityTheory.invariant_acceptRejectKernel_withDensity`, `ProbabilityTheory.gibbsPosterior_eq_smul_withDensity`, `ProbabilityTheory.isReversible_acceptRejectKernel_gibbsAcceptProb_gibbsPosterior`, `ProbabilityTheory.invariant_acceptRejectKernel_gibbsAcceptProb_gibbsPosterior`.
- `ProbabilityTheory.pcnProposalMap`, `ProbabilityTheory.pcnProposalKernel`, `ProbabilityTheory.isReversible_pcnProposalKernel`, `ProbabilityTheory.isReversible_pcnProposalKernel_zero`, `ProbabilityTheory.pcnKernel`, `ProbabilityTheory.isMarkovKernel_pcnKernel`, `ProbabilityTheory.isReversible_pcnKernel_gibbsPosterior`, `ProbabilityTheory.invariant_pcnKernel_gibbsPosterior`.
- `ProbabilityTheory.blockFirstProposal`, `ProbabilityTheory.blockSecondProposal`, `ProbabilityTheory.jointProductProposal`, `ProbabilityTheory.isReversible_jointProductProposal`, `ProbabilityTheory.isReversible_blockFirstProposal`, `ProbabilityTheory.isReversible_blockSecondProposal`, `ProbabilityTheory.mwgKernel`, `ProbabilityTheory.isMarkovKernel_mwgKernel`, `ProbabilityTheory.invariant_mwgKernel_gibbsPosterior`, `ProbabilityTheory.jointGibbsKernel`, `ProbabilityTheory.isMarkovKernel_jointGibbsKernel`, `ProbabilityTheory.isReversible_jointGibbsKernel_gibbsPosterior`, `ProbabilityTheory.invariant_jointGibbsKernel_gibbsPosterior`, `ProbabilityTheory.isReversible_blockFirst_withDensity_gibbsPosterior`, `ProbabilityTheory.invariant_hybridMwg_gibbsPosterior`.
- `ProbabilityTheory.pcnKernel_gaussianReal_witness`, `ProbabilityTheory.not_invariant_pcnProposalKernel_uncentered`, `ProbabilityTheory.not_isReversible_pcnProposalKernel_uncentered`.

**Literature-linked results**

- *theorem, close match* — Gaussian reversibility of the preconditioned Crank-Nicolson proposal via characteristic functions and Gibbs-posterior detailed balance and invariance for pCN and blockwise MwG kernels. (56 declarations; Hairer, Stuart & Vollmer 2014; Beskos, Roberts, Stuart & Voß 2008; Tierney 1998)

**Sources**: [Brooks, Gelman, Jones & Meng 2011](https://doi.org/10.1201/b10905), *Handbook of Markov Chain Monte Carlo*; [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Hairer, Stuart & Vollmer 2014](https://doi.org/10.1214/13-aap982), *Spectral Gaps for a Metropolis-Hastings Algorithm in Infinite Dimensions*; [Beskos, Roberts, Stuart & Voß 2008](https://doi.org/10.1142/s0219493708002378), *MCMC Methods for Diffusion Bridges*; [Tierney 1998](https://doi.org/10.1214/aoap/1027961031), *A Note on Metropolis-Hastings Kernels for General State Spaces*


### Pseudo-Marginal and Generalized Importance-Sampling Markov Chain Monte Carlo

`PaperLib.Probability.MonteCarlo.PseudoMarginal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/PseudoMarginal.lean) · 33 public theorems · 9 definitions · 923 lines

Flags: 2 formalization caveats

When an unnormalized marginal target density $\pi(\theta) = \int_{\mathrm{Aux}} \pi_{\mathrm{ext}}(\theta, a)\,\nu_{\mathrm{Aux}}(\mathrm{d}a)$ is intractable, Pseudo-Marginal and Generalized Importance-Sampling Metropolis–Hastings (GIMH) algorithms replace $\pi(\theta)$ by an unbiased importance-sampling Monte Carlo estimate over $K$ auxiliary particles on an extended state space:

1. **Importance-sampling marginal likelihood estimator and $O(1/K)$ variance decay**: `ProbabilityTheory.importanceMarginalEstimator`, `ProbabilityTheory.auxSampleProductMeasure`, `ProbabilityTheory.integral_importanceMarginalEstimator_eq_setIntegral`, `ProbabilityTheory.integral_importanceMarginalEstimator_eq`, `ProbabilityTheory.variance_importanceMarginalEstimator_eq_div`, and `ProbabilityTheory.mse_importanceMarginalEstimator_eq_div`.
2. **Extended pseudo-marginal target density and Metropolis–Hastings ratio identity**: `ProbabilityTheory.pseudoMarginalDensity`, `ProbabilityTheory.pseudoMarginalDensity_eq_mul_prod`, `ProbabilityTheory.pseudoMarginalAcceptRatio_eq`, `ProbabilityTheory.integral_pseudoMarginalDensity_snd_eq`, and `ProbabilityTheory.map_fst_pseudoMarginalMeasure`.
3. **Pseudo-Marginal Metropolis–Hastings kernel and concrete witness**: `ProbabilityTheory.pseudoMarginalMHKernel`, `ProbabilityTheory.isMarkovKernel_pseudoMarginalMHKernel`, `ProbabilityTheory.isReversible_pseudoMarginalMHKernel`, `ProbabilityTheory.invariant_pseudoMarginalMHKernel`, and `ProbabilityTheory.pseudoMarginalMHKernel_bool_witness`.
4. **Generalized Importance-Sampling / Pseudo-Marginal Delayed-Acceptance (GIMH) kernel**: `ProbabilityTheory.gimhAuxKernel`, `ProbabilityTheory.gimhAuxKernel_def`, `ProbabilityTheory.gimhStageOneKernel`, `ProbabilityTheory.isMarkovKernel_gimhStageOneKernel`, `ProbabilityTheory.isReversible_gimhStageOneKernel`, `ProbabilityTheory.gimhStageOneDensity`, `ProbabilityTheory.gimhStageOneDensity_def`, `ProbabilityTheory.gimhTargetDensity`, `ProbabilityTheory.gimhTargetDensity_def`, `ProbabilityTheory.gimhKernel`, `ProbabilityTheory.isMarkovKernel_gimhKernel`, `ProbabilityTheory.isReversible_gimhKernel`, and `ProbabilityTheory.invariant_gimhKernel`.

**Public declarations** (extracted from source; the module docstring lists none)

`importanceMarginalEstimator`, `importanceMarginalEstimator_def`, `importanceMarginalEstimator_apply`, `auxSampleProductMeasure`, `auxSampleProductMeasure_def`, `auxSampleProductMeasure_apply`, `isProbabilityMeasure_auxSampleProductMeasure`, `integral_importanceMarginalEstimator_eq_setIntegral`, `integral_importanceMarginalEstimator_eq`, `variance_importanceMarginalEstimator_eq_div`, `mse_importanceMarginalEstimator_eq_div`, `pseudoMarginalDensity`, `pseudoMarginalDensity_def`, `pseudoMarginalDensity_apply`, `pseudoMarginalDensity_nonneg`, `measurable_pseudoMarginalDensity`, `measurable_uncurry_pseudoMarginalDensity`, `pseudoMarginalDensity_eq_mul_prod`, `pseudoMarginalAcceptRatio_eq`, `integral_pseudoMarginalDensity_snd_eq`, `map_fst_pseudoMarginalMeasure`, `pseudoMarginalMHKernel`, `pseudoMarginalMHKernel_def`, `isMarkovKernel_pseudoMarginalMHKernel`, `isReversible_pseudoMarginalMHKernel`, `invariant_pseudoMarginalMHKernel`, `gimhAuxKernel`, `gimhAuxKernel_def`, `gimhStageOneKernel`, `gimhStageOneKernel_def`, `isMarkovKernel_gimhStageOneKernel`, `gimhStageOneDensity`, `gimhStageOneDensity_def`, `gimhTargetDensity`, `gimhTargetDensity_def`, `isReversible_gimhStageOneKernel`, `gimhKernel`, `gimhKernel_def`, `isMarkovKernel_gimhKernel`, `isReversible_gimhKernel` …

**Literature-linked results**

- *theorem, exact match* — Unbiasedness and inverse-particle-count variance decay of the marginal estimator, exact marginal target preservation, and Andrieu-Roberts reversibility of pseudo-marginal MCMC. (33 declarations; Andrieu & Roberts 2009; Christen & Fox 2005; Tierney 1998)

**Sources**: [Robert & Casella 2004](https://doi.org/10.1007/978-1-4757-4145-2), *Monte Carlo Statistical Methods*; [Brooks, Gelman, Jones & Meng 2011](https://doi.org/10.1201/b10905), *Handbook of Markov Chain Monte Carlo*; [Andrieu & Roberts 2009](https://doi.org/10.1214/07-aos574), *The Pseudo-Marginal Approach for Efficient Monte Carlo Computations*; [Christen & Fox 2005](https://doi.org/10.1198/106186005x76983), *Markov Chain Monte Carlo Using an Approximation*; [Tierney 1998](https://doi.org/10.1214/aoap/1027961031), *A Note on Metropolis-Hastings Kernels for General State Spaces*


### Alfonsi–Bally Random-Grid Boosting: Operators, Seminorms, and Witnesses

`PaperLib.Probability.MonteCarlo.RandomGridBoosting.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/RandomGridBoosting/Basic.lean) · 48 public theorems · 10 definitions · 776 lines

Flags: 1 formalization caveat

Foundational objects for Alfonsi and Bally's random-grid boosting of linear evolution semigroups $(P_t)_{t \ge 0}$ approximated by one-step schemes across geometric time steps $h_l = T / n^l$:

1. Geometric time steps `ProbabilityTheory.gridTimeStep`, recursive boosted step operators `ProbabilityTheory.boostedStepOp`, horizon operators `ProbabilityTheory.randomGridBoostedOp`, low-order formulas ($\nu = 1, 2, 3$), and the uniform random-grid integral representation `ProbabilityTheory.eval_randomGridBoostedOp_two_eq_add_integral`.
2. Subspace seminorms (`ProbabilityTheory.IsSubspaceSeminorm`, `ProbabilityTheory.IsSubspaceSeminorm.toSeminorm`), local consistency (`ProbabilityTheory.HasRandomGridConsistency`), uniform stability (`ProbabilityTheory.HasRandomGridStability`), the two-scale error identity `ProbabilityTheory.sub_boostedStepOp_add_two_eq`, submodule invariance, and exponential–Euler (`ProbabilityTheory.expSemigroupOp`, `ProbabilityTheory.eulerStepOp`) positive and negative witnesses.

**Main declarations**

- `ProbabilityTheory.gridTimeStep`, `ProbabilityTheory.boostedStepOp`, `ProbabilityTheory.randomGridBoostedOp`, `ProbabilityTheory.eval_randomGridBoostedOp_two_eq_add_integral`.
- `ProbabilityTheory.IsSubspaceSeminorm`, `ProbabilityTheory.IsSubspaceSeminorm.toSeminorm`, `ProbabilityTheory.HasRandomGridConsistency`, `ProbabilityTheory.HasRandomGridStability`.
- `ProbabilityTheory.sub_boostedStepOp_add_two_eq`, `ProbabilityTheory.boostedStepOp_mem_submodule`, `ProbabilityTheory.randomGridBoostedOp_mem_submodule`.
- `ProbabilityTheory.expSemigroupOp`, `ProbabilityTheory.eulerStepOp`, `ProbabilityTheory.hasRandomGridConsistency_expSemigroupOp_eulerStepOp`, `ProbabilityTheory.hasRandomGridStability_expSemigroupOp_eulerStepOp`.

**Literature-linked results**

- *theorem, close match* — Uniform random-grid integral representation, two-scale boosted step error decomposition, submodule invariance, and consistency and stability of exponential-Euler semigroups. (48 declarations; Talay & Tubaro 1990; Rhee & Glynn 2015)

**Sources**: [Kloeden & Platen 1992](https://doi.org/10.1007/978-3-662-12616-5), *Numerical Solution of Stochastic Differential Equations*; [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Talay & Tubaro 1990](https://doi.org/10.1080/07362999008809220), *Expansion of the Global Error for Numerical Schemes Solving Stochastic Differential Equations*; [Rhee & Glynn 2015](https://doi.org/10.1287/opre.2015.1404), *Unbiased Estimation with Square Root Convergence for SDE Models*


### Alfonsi–Bally Random-Grid Boosting: Arbitrary-Order Semigroup Convergence

`PaperLib.Probability.MonteCarlo.RandomGridBoosting.Convergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/RandomGridBoosting/Convergence.lean) · 8 public theorems · 0 definitions · 846 lines

Arbitrary-order semigroup error bounds for Alfonsi and Bally's random-grid boosting operators built in `PaperLib.Probability.MonteCarlo.RandomGridBoosting.Basic`:

1. First-order Talay–Tubaro step bound `ProbabilityTheory.talay_tubaro_boostedStepOp_one_bound`.
2. Inductive arbitrary-order step bound `ProbabilityTheory.alfonsi_bally_boostedStepOp_bound`.
3. Horizon-level convergence rates `ProbabilityTheory.alfonsi_bally_randomGridBoostedOp_convergence`, `ProbabilityTheory.alfonsi_bally_randomGridBoostedOp_single_seminorm`, `ProbabilityTheory.alfonsi_bally_randomGridBoostedOp_natCast`, the asymptotic seminorm convergence `ProbabilityTheory.tendsto_randomGridBoostedOp_seminorm_zero`, the explicit boosted-Euler rate `ProbabilityTheory.norm_expSemigroupOp_sub_randomGridBoostedOp_eulerStepOp_le`, and norm convergence `ProbabilityTheory.tendsto_randomGridBoostedOp_eulerStepOp`.

**Main declarations**

- `ProbabilityTheory.talay_tubaro_boostedStepOp_one_bound`.
- `ProbabilityTheory.alfonsi_bally_boostedStepOp_bound`.
- `ProbabilityTheory.alfonsi_bally_randomGridBoostedOp_convergence`, `ProbabilityTheory.alfonsi_bally_randomGridBoostedOp_single_seminorm`, `ProbabilityTheory.alfonsi_bally_randomGridBoostedOp_natCast`, `ProbabilityTheory.tendsto_randomGridBoostedOp_seminorm_zero`.
- `ProbabilityTheory.norm_expSemigroupOp_sub_randomGridBoostedOp_eulerStepOp_le`, `ProbabilityTheory.tendsto_randomGridBoostedOp_eulerStepOp`.

**Literature-linked results**

- *theorem, close match* — First-order Talay-Tubaro error bound and inductive arbitrary-order seminorm convergence rates for random-grid boosted semigroup approximations. (8 declarations; Talay & Tubaro 1990; Rhee & Glynn 2015)

**Sources**: [Kloeden & Platen 1992](https://doi.org/10.1007/978-3-662-12616-5), *Numerical Solution of Stochastic Differential Equations*; [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Talay & Tubaro 1990](https://doi.org/10.1080/07362999008809220), *Expansion of the Global Error for Numerical Schemes Solving Stochastic Differential Equations*; [Rhee & Glynn 2015](https://doi.org/10.1287/opre.2015.1404), *Unbiased Estimation with Square Root Convergence for SDE Models*


### Von Neumann Rejection Sampling and Bounding-Domain Indicator Filtering

`PaperLib.Probability.MonteCarlo.RejectionSampling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/RejectionSampling.lean) · 84 public theorems · 10 definitions · 874 lines

Flags: 1 formalization caveat

This module develops von Neumann acceptance–rejection sampling on general measurable spaces, bounding-domain indicator filtering, geometric trial-count expectations, deterministic multi-sample stream extraction, and continuum witnesses on the unit interval:

1. Envelopes (`ProbabilityTheory.IsRejectionEnvelope`, `ProbabilityTheory.IsAERejectionEnvelope`), supremum envelopes (`ProbabilityTheory.supRejectionEnvelope`) with compact attainment, and auxiliary acceptance events (`ProbabilityTheory.rejectionAcceptEvent`, `ProbabilityTheory.normRejectionAcceptEvent`) against `TauCeti.Probability.uniformMeasure`.
2. Global acceptance rates (`ProbabilityTheory.rejectionAcceptProb`), normalized target measures (`ProbabilityTheory.rejectionTargetMeasure` via `ProbabilityTheory.normalizedDensityMeasure`), accepted laws (`ProbabilityTheory.rejectionAcceptedLaw`), von Neumann exactness, and bounding-domain indicator filtering $\mathbf{1}_\Omega D$ on $B \supseteq \Omega$.
3. Stream extractors (`ProbabilityTheory.rejectionAcceptedPrefix`, `ProbabilityTheory.rejectionSampleExtractor`), geometric trial-count expectations under `ProbabilityTheory.geometricMeasure`, and continuum linear witnesses on $[0, 1]$.

**Main declarations**

- `ProbabilityTheory.IsRejectionEnvelope`, `ProbabilityTheory.IsAERejectionEnvelope`, `ProbabilityTheory.supRejectionEnvelope`, `ProbabilityTheory.rejectionAcceptEvent`, `ProbabilityTheory.normRejectionAcceptEvent`, `ProbabilityTheory.exists_mem_eq_supRejectionEnvelope`, `ProbabilityTheory.uniformMeasure_real_rejectionAcceptEvent_slice`, `ProbabilityTheory.uniformMeasure_real_normRejectionAcceptEvent_slice`.
- `ProbabilityTheory.rejectionAcceptProb`, `ProbabilityTheory.rejectionTargetMeasure`, `ProbabilityTheory.rejectionAcceptedLaw`, `ProbabilityTheory.rejectionAcceptProb_eq`, `ProbabilityTheory.rejectionAcceptedLaw_eq_rejectionTargetMeasure`, `ProbabilityTheory.rejectionAcceptedLaw_real_apply`, `ProbabilityTheory.rejectionAcceptedLaw_cond_indicator_eq`, `ProbabilityTheory.rejectionAcceptedLaw_cond_indicator_eq_rejectionTargetMeasure`.
- `ProbabilityTheory.rejectionAcceptedPrefix`, `ProbabilityTheory.rejectionSampleExtractor`, `ProbabilityTheory.integral_add_one_geometricMeasure`, `ProbabilityTheory.tsum_add_one_mul_geometricMeasure`, `ProbabilityTheory.sum_range_integral_add_one_geometricMeasure`, `ProbabilityTheory.length_rejectionSampleExtractor`, `ProbabilityTheory.rejectionAcceptedLaw_uniformMeasure_id_one_real_Icc`.

**Literature-linked results**

- *theorem, close match* — Exact target-measure recovery of von Neumann acceptance-rejection sampling, bounding-domain indicator filtering, and inverse-acceptance-rate geometric trial expectations. (84 declarations; Asmussen & Glynn 2007; Rubinstein & Kroese 2016; Liu 2004)

**Sources**: [Devroye 1986](https://doi.org/10.1007/978-1-4613-8643-8), *Non-Uniform Random Variate Generation*; [Robert & Casella 2004](https://doi.org/10.1007/978-1-4757-4145-2), *Monte Carlo Statistical Methods*; [Asmussen & Glynn 2007](https://doi.org/10.1007/978-0-387-69033-9), *Stochastic Simulation: Algorithms and Analysis*; [Rubinstein & Kroese 2016](https://doi.org/10.1002/9781118631980), *Simulation and the Monte Carlo Method*; [Liu 2004](https://doi.org/10.1007/978-0-387-76371-2), *Monte Carlo Strategies in Scientific Computing*


### Coupled Markov Chain Unbiased Estimators and Lagged Path Laws

`PaperLib.Probability.MonteCarlo.RheeGlynn.CoupledChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/RheeGlynn/CoupledChain.lean) · 79 public theorems · 10 definitions · 1,418 lines

Flags: 1 formalization caveat

Reusable measure-theoretic theory of Glynn–Rhee (2014) single-time and Jacob–O'Leary–Atchadé (2020) time-averaged coupled Markov chain unbiased estimators, one-step lagged coupled Markov chain path laws, and unbiasedness and finite $L^2$ variance under geometric meeting tails.

**Main declarations**

- `ProbabilityTheory.coupledMeetingTime`, `ProbabilityTheory.coupledMeetingTimeNat`: lag-1 meeting time `inf {n ≥ 1 | X n ω = Y n ω}` in `ℕ∞` and its `ℕ` extraction, with order, finiteness, and measurability characterizations.
- `ProbabilityTheory.IsPathwiseFaithful`, `ProbabilityTheory.IsFaithfulPair`: pathwise and almost-everywhere post-meeting coalescence predicates with one-step propagation criteria.
- `ProbabilityTheory.glynnRheeEstimator`, `ProbabilityTheory.glynnRheeTimeAvgEstimator`, `ProbabilityTheory.glynnRheeIncrementEstimator`, `ProbabilityTheory.glynnRheeTimeAvgIncrementEstimator`: single-time, time-averaged, and two-level coupled increment Glynn–Rhee estimators.
- `ProbabilityTheory.laggedCoupledInit`: one-step lagged initial coupling measure `(K ∥ₖ Kernel.id) ∘ₘ νCheck`, together with marginal and `markovChainLaw` lag identities and diagonal-preservation faithfulness (`ProbabilityTheory.isFaithfulPair_markovChainLaw_of_diagonalCoupling`).
- `ProbabilityTheory.glynnRheeTimeAvgEstimator_eq_cesaro`, `ProbabilityTheory.glynnRheeEstimator_eq_add_sum_Ico`, `ProbabilityTheory.hasSum_glynnRheeEstimator_sub`: exact Cesàro average and faithful truncation identities.
- `ProbabilityTheory.glynnRheeSecondMomentBound`, `ProbabilityTheory.integral_glynnRheeEstimator_eq`, `ProbabilityTheory.memLp_glynnRheeEstimator`, `ProbabilityTheory.integral_sq_glynnRheeEstimator_le`, `ProbabilityTheory.integral_glynnRheeTimeAvgEstimator_eq`, `ProbabilityTheory.memLp_glynnRheeTimeAvgEstimator`, `ProbabilityTheory.integral_sq_glynnRheeTimeAvgEstimator_le`: unbiasedness and quantitative $L^2$ bounds under geometric meeting tails.

**Literature-linked results**

- *theorem, exact match* — Faithful telescoping series identities, Cesaro time-averaging representations, and exact equilibrium unbiasedness and finite second moments under geometric meeting-time tails. (79 declarations; Glynn & Rhee 2014; Jacob, O'Leary & Atchadé 2020)

**Sources**: [Þórisson 2000](https://doi.org/10.1007/978-1-4612-1236-2), *Coupling, Stationarity, and Regeneration*; [Asmussen & Glynn 2007](https://doi.org/10.1007/978-0-387-69033-9), *Stochastic Simulation: Algorithms and Analysis*; [Glynn & Rhee 2014](https://doi.org/10.1239/jap/1417528487), *Exact Estimation for Markov Chain Equilibrium Expectations*; [Jacob, O'Leary & Atchadé 2020](https://doi.org/10.1111/rssb.12336), *Unbiased Markov Chain Monte Carlo Methods with Couplings*


### Two-Level Coupled Increment Bounds and Markov Chain Witnesses for Glynn–Rhee Estimators

`PaperLib.Probability.MonteCarlo.RheeGlynn.IncrementBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/RheeGlynn/IncrementBounds.lean) · 14 public theorems · 2 definitions · 1,166 lines

Develops the Heng–Jasra–Law–Tarakanov two-level coupled increment cancellation and quantitative Hölder–Minkowski $L^2$ bounds for `ProbabilityTheory.glynnRheeIncrementEstimator` and `ProbabilityTheory.glynnRheeTimeAvgIncrementEstimator`, together with `[Nontrivial]` Markov chain witnesses and faithfulness-sharpness counterexamples on `ℝ`.

**Main declarations**

- `ProbabilityTheory.indicator_sub_indicator_eq_max_coupledMeetingTime`, `ProbabilityTheory.ae_indicator_sub_indicator_eq_max_coupledMeetingTime`, `ProbabilityTheory.ae_hasSum_glynnRheeIncrementEstimator`: two-level indicator cancellation and joint-survival series representation.
- `ProbabilityTheory.glynnRheeIncrementL2Const`, `ProbabilityTheory.glynnRheeTimeAvgIncrementL2Const`, `ProbabilityTheory.memLp_glynnRheeIncrementEstimator`, `ProbabilityTheory.integral_sq_glynnRheeIncrementEstimator_le`, `ProbabilityTheory.memLp_glynnRheeTimeAvgIncrementEstimator`, `ProbabilityTheory.integral_sq_glynnRheeTimeAvgIncrementEstimator_le`: quantitative Hölder–Minkowski $L^2$ bounds uniform in the discretization scale `δ`.
- `ProbabilityTheory.exists_glynnRheeEstimator_unbiased_l2_real_witness`, `ProbabilityTheory.exists_not_unbiased_glynnRheeEstimator_without_faithful_real`: `[Nontrivial]` positive Markov chain witness via `laggedCoupledInit` / `markovChainLaw` and faithfulness-sharpness counterexample on `ℝ`.

**Literature-linked results**

- *theorem, close match* — Two-level meeting-time indicator cancellation and Holder-Minkowski L2 bounds for coupled Markov chain increment estimators. (14 declarations; Glynn & Rhee 2014; Jacob, O'Leary & Atchadé 2020; Rhee & Glynn 2015)

**Sources**: [Þórisson 2000](https://doi.org/10.1007/978-1-4612-1236-2), *Coupling, Stationarity, and Regeneration*; [Asmussen & Glynn 2007](https://doi.org/10.1007/978-0-387-69033-9), *Stochastic Simulation: Algorithms and Analysis*; [Glynn & Rhee 2014](https://doi.org/10.1239/jap/1417528487), *Exact Estimation for Markov Chain Equilibrium Expectations*; [Jacob, O'Leary & Atchadé 2020](https://doi.org/10.1111/rssb.12336), *Unbiased Markov Chain Monte Carlo Methods with Couplings*; [Rhee & Glynn 2015](https://doi.org/10.1287/opre.2015.1404), *Unbiased Estimation with Square Root Convergence for SDE Models*


### Rhee–Glynn Single-Term Randomized Telescoping and Cost–Variance Regimes

`PaperLib.Probability.MonteCarlo.RheeGlynn.RandomizedTelescoping` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/RheeGlynn/RandomizedTelescoping.lean) · 71 public theorems · 7 definitions · 1,427 lines

Flags: 3 formalization caveats

This module develops the domain-agnostic measure-theoretic theory of McLeish (2011) and Rhee–Glynn (2015) single-term randomized telescoping unbiased estimation and dyadic cost–variance phase regimes:

1. Guarded single-term randomized telescoping (`ProbabilityTheory.rheeGlynnSingleTerm`), shifted dyadic geometric level PMF (`ProbabilityTheory.geometricLevelPMF`), and randomized level cost (`ProbabilityTheory.randomizedLevelCost`), with countable indicator expansions and a.e. lemmas.
2. Weighted $\ell^2$-to-$\ell^1$ Cauchy–Schwarz bridge (`ProbabilityTheory.summable_integral_abs_of_summable_integral_sq_div`, `ProbabilityTheory.sq_tsum_integral_abs_le_tsum_integral_sq_div`).
3. Exact $L^1(\mu)$ and $L^2(\mu)$ characterizations under level disintegration and independence, termwise expectation and second-moment series, exact telescoping unbiasedness equivalence, variance, MSE, and $M$-replicate `ProbabilityTheory.mcSampleMean` MSE scaling.
4. Shifted geometric cost–variance regimes: variance convergence for $0 < r < 2\beta$, finite expected cost and $\mathcal{O}(1 + \varepsilon^{-2})$ complexity for $1 < r < 2\beta$, and integrable $q$-th fractional moments ($0 < q < \min(1, r)$) with polynomial Markov tail bounds covering subcritical regularity $\beta \le 1 / 2$.
5. Concrete `[Nontrivial]` product-geometric witnesses and sharpness counterexamples.

**Main declarations**

- `ProbabilityTheory.rheeGlynnSingleTerm`, `ProbabilityTheory.geometricLevelPMF`, `ProbabilityTheory.randomizedLevelCost`
- `ProbabilityTheory.hasSum_geometricLevelPMF_add`, `ProbabilityTheory.tsum_geometricLevelPMF_eq_one`
- `ProbabilityTheory.summable_integral_abs_of_summable_integral_sq_div`, `ProbabilityTheory.sq_tsum_integral_abs_le_tsum_integral_sq_div`
- `ProbabilityTheory.integrable_rheeGlynnSingleTerm_iff`, `ProbabilityTheory.integral_rheeGlynnSingleTerm_eq_tsum`, `ProbabilityTheory.estimatorBias_rheeGlynnSingleTerm_eq_zero_iff`, `ProbabilityTheory.memLp_rheeGlynnSingleTerm_two_iff`, `ProbabilityTheory.integral_sq_rheeGlynnSingleTerm_eq_tsum`, `ProbabilityTheory.variance_rheeGlynnSingleTerm_eq`, `ProbabilityTheory.meanSquaredError_mcSampleMean_rheeGlynnSingleTerm_eq`
- `ProbabilityTheory.summable_integral_sq_div_geometricLevelPMF`, `ProbabilityTheory.tsum_integral_sq_div_geometricLevelPMF_le`, `ProbabilityTheory.integrable_randomizedLevelCost_geometricLevelPMF`, `ProbabilityTheory.integral_randomizedLevelCost_geometricLevelPMF_le`, `ProbabilityTheory.integrable_randomizedLevelCost_rpow_geometricLevelPMF`, `ProbabilityTheory.exists_measureReal_gt_randomizedLevelCost_le`

**Literature-linked results**

- *theorem, exact match* — Exact L1 unbiasedness, L2 variance series characterization, and square-root convergence cost-variance regimes for single-term randomized telescoping estimators. (71 declarations; Rhee & Glynn 2015; McLeish 2011; Glynn & Rhee 2014)

**Sources**: [Asmussen & Glynn 2007](https://doi.org/10.1007/978-0-387-69033-9), *Stochastic Simulation: Algorithms and Analysis*; [Glasserman 2003](https://doi.org/10.1007/978-0-387-21617-1), *Monte Carlo Methods in Financial Engineering*; [Rhee & Glynn 2015](https://doi.org/10.1287/opre.2015.1404), *Unbiased Estimation with Square Root Convergence for SDE Models*; [McLeish 2011](https://doi.org/10.1515/mcma.2011.013), *A General Method for Debiasing a Monte Carlo Estimator*; [Glynn & Rhee 2014](https://doi.org/10.1239/jap/1417528487), *Exact Estimation for Markov Chain Equilibrium Expectations*


### Position-Dependent Random Walk Metropolis–Hastings on the Unit Flat Torus

`PaperLib.Probability.MonteCarlo.RwmhTorus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/RwmhTorus.lean) · 37 public theorems · 13 definitions · 685 lines

Flags: 1 formalization caveat

This module develops the core constructions and elementary properties of position-dependent Random Walk Metropolis–Hastings (RWMH) on the $d$-dimensional unit flat torus $\mathbb{T}^d = (\mathbb{R} / \mathbb{Z})^d$.

**Public declarations** (extracted from source; the module docstring lists none)

`rwmhProposalDisp`, `rwmhProposalDisp_def`, `rwmhProposalDisp_zero_dt`, `rwmhProposalDisp_zero_G`, `rwmhProposal`, `rwmhProposal_def`, `rwmhProposal_zero_dt`, `rwmhProposal_zero_G`, `rwmhReverseGaussian`, `rwmhReverseGaussian_def`, `rwmhReverseGaussian_zero_G`, `rwmhReverseGaussian_const_one`, `rwmhAcceptRatio`, `rwmhAcceptRatio_def`, `rwmhAcceptRatio_nonneg`, `rwmhAcceptRatio_le_one`, `rwmhAcceptRatio_const_one_diffusion`, `rwmhAcceptRatio_const_zero_potential_const_one_diffusion`, `rwmhAcceptRatio_pos_of_posDef`, `rwmhAcceptRatio_pos_of_elliptic`, `rwmhAcceptRatio_const_one_diffusion_eq_gibbsDensity_div`, `rwmhStepDisp`, `rwmhStepDisp_def`, `rwmhTorusStep`, `rwmhTorusStep_def`, `rwmhTorusStep_eq_ite`, `rwmhChain`, `rwmhChain_def`, `rwmhChain_zero`, `rwmhChain_succ`, `rwmhInterpPath`, `rwmhInterpPath_def`, `rwmhInterpPath_nat_mul`, `rwmhInterpPath_eq_chain_of_coe_eq`, `rwmhInterpPath_zero`, `continuous_rwmhInterpPath`, `rwmhInterpContinuousMap`, `rwmhInterpContinuousMap_def`, `rwmhInterpContinuousMap_apply`, `rwmhStepNoiseMeasure` …

**Literature-linked results**

- *theorem, close match* — Acceptance-ratio bounds, elliptic positivity, constant-diffusion Gibbs reduction, and path continuity for position-dependent RWMH on the unit torus. (36 declarations; Girolami & Calderhead 2011; Roberts, Gelman & Gilks 1997; Roberts & Tweedie 1996)

**Sources**: [Robert & Casella 2004](https://doi.org/10.1007/978-1-4757-4145-2), *Monte Carlo Statistical Methods*; [Kloeden & Platen 1992](https://doi.org/10.1007/978-3-662-12616-5), *Numerical Solution of Stochastic Differential Equations*; [Girolami & Calderhead 2011](https://doi.org/10.1111/j.1467-9868.2010.00765.x), *Riemann Manifold Langevin and Hamiltonian Monte Carlo Methods*; [Roberts, Gelman & Gilks 1997](https://doi.org/10.1214/aoap/1034625254), *Weak Convergence and Optimal Scaling of Random Walk Metropolis Algorithms*; [Roberts & Tweedie 1996](https://doi.org/10.2307/3318418), *Exponential Convergence of Langevin Distributions and Their Discrete Approximations*


### Sample Average Approximation, Combinatorial Unbiasedness, and Optimality Bias

`PaperLib.Probability.MonteCarlo.SampleAverage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/SampleAverage.lean) · 48 public theorems · 6 definitions · 689 lines

Flags: 2 formalization caveats

This module develops the finite-population combinatorial theory and measure-theoretic stochastic programming bounds for Sample Average Approximation (SAA):

1. **SAA empirical objectives, subsample expectations, and sample-size rules**: indexed SAA empirical objectives `ProbabilityTheory.saaIndexedObjective` (bridged to `TauCeti.finiteMean` and `Finset.expect`), finite-decision SAA optimal values `ProbabilityTheory.saaOptimalValue`, finite-subsample empirical expectations `ProbabilityTheory.saaSubsampleExpectation` (bridged to `Finset.expect`), two-stage recourse total costs `ProbabilityTheory.saaTwoStageCost`, and fractional ceiling sample counts `ProbabilityTheory.saaSampleCount`.
2. **Linearity, monotonicity, and $k$-subset double-sum identities**: algebraic linearity, monotonicity, constant preservation, single-average rewrite of two-stage costs on nonempty subsamples, element-containment counts in `Finset.powersetCard`, and both $k$-subset double-sum factorization identities over `Finset.powersetCard`.
3. **Sample-size bounds and combinatorial unbiasedness**: sharp bounds $1 \le N_{\mathrm{SAA}}(\rho, N) \le N$ and exact unbiasedness of both `ProbabilityTheory.saaSubsampleExpectation` and `ProbabilityTheory.saaTwoStageCost` when averaged uniformly over `S.powersetCard k` ($1 \le k \le |S|$), specialized to fractional sample counts $k = N_{\mathrm{SAA}}(\rho, |S|)$.
4. **Mak–Morton–Wood optimality bias, optimal-value stability, and finite-decision sample complexity**: pointwise unbiasedness and Bienaymé $L^2(\mu)$ variance $\sigma^2 / |\iota|$, Bochner integrability and Mak–Morton–Wood downward optimality bias $\mathbb{E}[\min_{x \in D} \widehat{f}(x)] \le \min_{x \in D} \mathbb{E}[\widehat{f}(x)]$ with an explicit strict-inequality witness (`<`) on a two-element decision set under `ProbabilityTheory.bernoulliMeasure`, uniform optimal-value Lipschitz stability, and Chebyshev finite-decision sample-complexity tail bounds.

**Main declarations**

- `ProbabilityTheory.saaIndexedObjective`, `ProbabilityTheory.saaOptimalValue`, `ProbabilityTheory.saaSubsampleExpectation`, `ProbabilityTheory.saaTwoStageCost`, `ProbabilityTheory.saaSampleCount`, `ProbabilityTheory.saaIndexedObjective_eq_finiteMean`, `ProbabilityTheory.saaSubsampleExpectation_eq_expect`.
- `ProbabilityTheory.saaTwoStageCost_eq_saaSubsampleExpectation`, `ProbabilityTheory.card_filter_mem_powersetCard`, `ProbabilityTheory.sum_powersetCard_sum_eq_choose_pred`, `ProbabilityTheory.card_mul_sum_powersetCard_sum_eq`.
- `ProbabilityTheory.one_le_saaSampleCount`, `ProbabilityTheory.saaSampleCount_le`, `ProbabilityTheory.saaSubsampleExpectation_powersetCard_eq`, `ProbabilityTheory.saaTwoStageCost_powersetCard_eq`, `ProbabilityTheory.saaSubsampleExpectation_powersetCard_saaSampleCount_eq`, `ProbabilityTheory.saaTwoStageCost_powersetCard_saaSampleCount_eq`.
- `ProbabilityTheory.integral_saaIndexedObjective_eq`, `ProbabilityTheory.variance_saaIndexedObjective_eq`, `ProbabilityTheory.integrable_saaOptimalValue`, `ProbabilityTheory.integral_saaOptimalValue_le_inf'_integral`, `ProbabilityTheory.strict_mak_morton_wood_bias_bernoulli`, `ProbabilityTheory.exists_strict_mak_morton_wood_bias`, `ProbabilityTheory.abs_inf'_sub_inf'_le_sup'_abs`, `ProbabilityTheory.measureReal_abs_saaOptimalValue_sub_gt_le`.

**Literature-linked results**

- *theorem, exact match* — Uniform k-subset combinatorial unbiasedness, Mak-Morton-Wood downward optimality-value bias, and finite-decision SAA concentration bounds. (48 declarations; Kleywegt, Shapiro & Homem-de-Mello 2002; Mak, Morton & Wood 1999)

**Sources**: [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Asmussen & Glynn 2007](https://doi.org/10.1007/978-0-387-69033-9), *Stochastic Simulation: Algorithms and Analysis*; [Kleywegt, Shapiro & Homem-de-Mello 2002](https://doi.org/10.1137/s1052623499363220), *The Sample Average Approximation Method for Stochastic Discrete Optimization*; [Mak, Morton & Wood 1999](https://doi.org/10.1016/s0167-6377(98)00054-6), *Monte Carlo Bounding Techniques for Determining Solution Quality in Stochastic Programs*


### Sample-Mean Variance Estimators and Finite-Decision SAA Asymptotic Convergence

`PaperLib.Probability.MonteCarlo.SampleAverageConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/SampleAverageConvergence.lean) · 15 public theorems · 1 definitions · 317 lines

Flags: 1 formalization caveat

This module develops sample-mean variance estimators and asymptotic Sample Average Approximation (SAA) convergence on finite decision sets under standard Lean axioms:

1. **Sample-mean variance estimator (`ProbabilityTheory`)**: `ProbabilityTheory.mcSampleMeanVariance` estimating the variance of the $N$-sample Monte Carlo mean by $(N(N-1))^{-1} \sum_{n=0}^{N-1} (y_n - \bar{y}_N)^2 = S_N^2(y) / N$, its unbiasedness (`V / N`) under homoscedastic pairwise uncorrelated $L^2(\mu)$ observations via `ProbabilityTheory.integral_mcSampleBesselVariance_eq`, and the centered-sum identity `ProbabilityTheory.sum_sub_mcSampleMean_eq_zero`.
2. **Asymptotic SAA convergence (`ProbabilityTheory`)**: deterministic argmin stability under uniform objective approximation (`ProbabilityTheory.mem_argmin_of_abs_sub_lt`), almost-sure convergence of finite-decision SAA optimal values (`ProbabilityTheory.tendsto_saaOptimalValue_ae_infinitePi`) and eventual inclusion of empirical argmins inside true optimal solutions (`ProbabilityTheory.eventually_saaOptimalArgmin_subset_ae_infinitePi`) via the strong law of large numbers on i.i.d. product measures, and convergence in probability (`ProbabilityTheory.tendsto_measureReal_saaOptimalValue_sub_gt_zero`) via `ProbabilityTheory.measureReal_abs_saaOptimalValue_sub_gt_le`.

**Main declarations**

- `ProbabilityTheory.mcSampleMeanVariance`, `ProbabilityTheory.mcSampleMeanVariance_def`, `ProbabilityTheory.mcSampleMeanVariance_apply`, `ProbabilityTheory.mcSampleMeanVariance_zero`, `ProbabilityTheory.mcSampleMeanVariance_one`, `ProbabilityTheory.mcSampleMeanVariance_nonneg`, `ProbabilityTheory.mcSampleMeanVariance_eq_div_mcSampleBesselVariance`, `ProbabilityTheory.mcSampleMeanVariance_add_const`, `ProbabilityTheory.mcSampleMeanVariance_const`, `ProbabilityTheory.mcSampleMeanVariance_const_mul`, `ProbabilityTheory.integral_mcSampleMeanVariance_eq`, `ProbabilityTheory.sum_sub_mcSampleMean_eq_zero`.
- `ProbabilityTheory.mem_argmin_of_abs_sub_lt`, `ProbabilityTheory.tendsto_saaOptimalValue_ae_infinitePi`, `ProbabilityTheory.eventually_saaOptimalArgmin_subset_ae_infinitePi`, `ProbabilityTheory.tendsto_measureReal_saaOptimalValue_sub_gt_zero`.

**Literature-linked results**

- *theorem, exact match* — Unbiasedness of the sample-mean variance estimator and almost-sure and in-probability convergence of finite-decision SAA optimal values and argmin sets. (16 declarations; Kleywegt, Shapiro & Homem-de-Mello 2002; Mak, Morton & Wood 1999; Asmussen & Glynn 2007)

**Sources**: [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Serfling 1980](https://doi.org/10.1002/9780470316481), *Approximation Theorems of Mathematical Statistics*; [Kleywegt, Shapiro & Homem-de-Mello 2002](https://doi.org/10.1137/s1052623499363220), *The Sample Average Approximation Method for Stochastic Discrete Optimization*; [Asmussen & Glynn 2007](https://doi.org/10.1007/978-0-387-69033-9), *Stochastic Simulation: Algorithms and Analysis*; [Mak, Morton & Wood 1999](https://doi.org/10.1016/s0167-6377(98)00054-6), *Monte Carlo Bounding Techniques for Determining Solution Quality in Stochastic Programs*


### Variable-Population Feynman–Kac Particle Filters

`PaperLib.Probability.MonteCarlo.SequentialMonteCarlo.ParticleFilter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/SequentialMonteCarlo/ParticleFilter.lean) · 25 public theorems · 8 definitions · 1,305 lines

Flags: 4 formalization caveats

Self-normalized particle weights on the standard simplex, predictive and Boltzmann–Gibbs-updated empirical particle measures, variable-population sequential Monte Carlo (SMC) transition kernels and marginal particle laws over time-indexed measurable spaces $(E_t, \mathcal{E}_t)_{t \in \mathbb{N}}$, deterministic Boltzmann–Gibbs perturbation-ratio bounds, non-asymptotic $L^2$ error recursion $\kappa_t$ for arbitrary $L^2$-consistent resampling schemes, asymptotic convergence ($L^2$, in probability, and in expectation) along diverging particle schedules, a private variable-population funnel witness on `Bool`, and an unbounded-potential integrability counterexample on `ℝ`.

**Main declarations**

- All public declarations live in `namespace PaperLib.ProbabilityTheory`:
- Normalized weights & empirical measures: `smcNormalizedWeights`, `smcNormalizedWeights_def`, `smcNormalizedWeights_weights_of_pos`, `smcNormalizedWeights_weights_of_nonpos`, `measurable_smcNormalizedWeights`, `smcPredictiveEmpirical`, `smcPredictiveEmpirical_def`, `smcUpdatedEmpirical`, `smcUpdatedEmpirical_def`, `measureEval_smcPredictiveEmpirical`, `measureEval_smcUpdatedEmpirical_eq_simplexEval`.
- SMC kernels & marginal laws: `smcStepKernel`, `smcStepKernel_of_measurable`, `integral_smcStepKernel`, `smcMarginalLaw`, `smcMarginalLaw_zero`, `smcMarginalLaw_succ`.
- Non-asymptotic $L^2$ error propagation: `smcL2Bound`, `smcL2Bound_zero`, `smcL2Bound_succ`, `boltzmannGibbs_ratio_error_le`, `l2_measureEval_smcPredictiveEmpirical_sub_feynmanKacFlow_le`, `l2_measureEval_smcUpdatedEmpirical_sub_boltzmannGibbs_le`.
- Asymptotic convergence: `tendsto_smcL2Bound_zero`, `tendsto_l2_measureEval_smcPredictiveEmpirical`, `tendsto_inProbability_measureEval_smcPredictiveEmpirical`, `tendsto_mean_smcPredictiveEmpirical`, `tendsto_l2_measureEval_smcUpdatedEmpirical`, `tendsto_inProbability_measureEval_smcUpdatedEmpirical`, `tendsto_mean_smcUpdatedEmpirical`.
- Concrete counterexample: `unbounded_potential_not_integrable_counterexample`.

**Sources**: [Del Moral 2004](https://doi.org/10.1007/978-1-4684-9393-1), *Feynman-Kac Formulae*; [Chopin & Papaspiliopoulos 2020](https://doi.org/10.1007/978-3-030-47845-2), *An Introduction to Sequential Monte Carlo*


### Sequential Monte Carlo Resampling Schemes

`PaperLib.Probability.MonteCarlo.SequentialMonteCarlo.Resampling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/SequentialMonteCarlo/Resampling.lean) · 65 public theorems · 12 definitions · 1,448 lines

Flags: 1 formalization caveat

Cumulative simplex distributions and generalized inverse CDFs, multinomial, stratified, and systematic resampling Markov kernels on `Convexity.StdSimplex ℝ≥0 (Fin (n + 1))`, $L^2$ consistency, exact variance identities, universal variance dominance of stratified over multinomial resampling, unit count discrepancy and marginal count variance dominance of systematic resampling, and explicit variance-inflation and $L^2$-inconsistency counterexamples for unshuffled systematic resampling.

**Main declarations**

- All declarations live in `namespace PaperLib.ProbabilityTheory`:
- `simplexCumSum`, `simplexPrevCumSum`, `simplexInvCDF`, `simplexInvCDF_eq_iff`, `measurable_simplexInvCDF_uncurry`: cumulative weight sums and measurable generalized inverse CDF on the finite standard simplex.
- `simplexEval`, `offspringCount`, `resampledMean`, `resampledMean_eq_measureEval_empiricalMeasure`: simplex expectation, offspring count vector, and empirical average with `empiricalMeasureOfFintype` bridge.
- `multinomialResampleKernel`, `stratifiedResampleKernel`, `systematicResampleKernel`, `IsConsistentResamplingKernel`, `map_offspringCount_multinomialResampleKernel`: canonical resampling Markov kernels and $L^2$-consistency predicate.
- `variance_resampledMean_multinomialResampleKernel`, `mse_resampledMean_multinomialResampleKernel_le_osc`, `mse_resampledMean_multinomialResampleKernel_le_supNorm`, `variance_offspringCount_multinomialResampleKernel`, `isConsistentResamplingKernel_multinomial`: multinomial unbiasedness, variance, oscillation/supremum MSE bounds, count variance, and $L^2$ consistency.
- `stratifiedMarginalMeasure`, `average_stratifiedMarginalMeasure`, `variance_resampledMean_multinomialResampleKernel_sub_stratifiedResampleKernel`, `variance_resampledMean_stratifiedResampleKernel_le_multinomial`, `isConsistentResamplingKernel_stratified`: stratified marginal laws, exact variance-difference identity, universal variance dominance, and $L^2$ consistency.
- `integral_resampledMean_systematicResampleKernel`, `ae_abs_offspringCount_sub_le_one_systematicResampleKernel`, `variance_offspringCount_systematicResampleKernel_le_multinomial`, `systematicResampleKernel_var_gt_multinomial_example`, `systematicResampleKernel_alternating_mse_eq_one`, `not_exists_uniform_consistent_systematic`: systematic unbiasedness, unit count discrepancy, marginal count variance dominance, variance-inflation witness, and uniform $L^2$-consistency failure.

**Sources**: [Douc & Cappé 2005](https://doi.org/10.1109/ispa.2005.195385), *Comparison of resampling schemes for particle filtering*; [Del Moral 2004](https://doi.org/10.1007/978-1-4684-9393-1), *Feynman-Kac Formulae*; [Chopin & Papaspiliopoulos 2020](https://doi.org/10.1007/978-3-030-47845-2), *An Introduction to Sequential Monte Carlo*


### Discrete Speculative Sampling Kernels and Maximal Coupling Optimality

`PaperLib.Probability.MonteCarlo.SpeculativeSampling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/SpeculativeSampling.lean) · 21 public theorems · 4 definitions · 419 lines

Flags: 2 formalization caveats

This module develops discrete single-draft speculative sampling transition kernels on finite state spaces (Leviathan, Kalman, and Matias, *ICML* 2023):

1. **Speculative acceptance probability and residual distribution** (`ProbabilityTheory.speculativeAcceptProb`, `ProbabilityTheory.speculativeResidualMass`, `ProbabilityTheory.speculativeResidualDist`): given a proposal distribution `p` and target distribution `q` on a finite type `Ω`, a proposed state `y` is accepted with probability `min 1 (q y / p y)` (taken to be `1` when `p y = 0`) and otherwise resampled from the normalized positive residual `(q - min p q) / (1 - ∑ x, min (p x) (q x))`, whose denominator equals `ProbabilityTheory.finTvDist p q`.
2. **Exact target preservation and diagonal identity** (`ProbabilityTheory.speculativeKernel`, `ProbabilityTheory.speculativeKernel_diag_eq_speculativeAcceptProb`, `ProbabilityTheory.sum_mul_speculativeKernel_eq`, `ProbabilityTheory.speculativeAcceptRate_eq_one_sub_finTvDist`): pushing `p` forward through `speculativeKernel p q` recovers `q` identically, the diagonal retention probability at every `y` equals `speculativeAcceptProb p q y` (since a rejected proposal `q y < p y` has zero residual density), and the overall acceptance rate equals `1 - finTvDist p q`.
3. **Maximal coupling optimality and `PMF` bridge** (`ProbabilityTheory.sum_diag_speculativeKernel_eq_speculativeAcceptRate`, `ProbabilityTheory.sum_diag_le_speculativeAcceptRate`, `ProbabilityTheory.bind_toPMF_speculativeKernel`): among all Markov transition kernels pushing `p` forward to `q`, `speculativeKernel p q` maximizes the state-retention probability `∑ y, p y * M y y`, and its `PMF.bind` pushforward recovers `hq.toPMF`.

**Main declarations**

- `ProbabilityTheory.speculativeAcceptProb`, `ProbabilityTheory.speculativeResidualMass`, `ProbabilityTheory.speculativeResidualDist`, `ProbabilityTheory.speculativeKernel`.
- `ProbabilityTheory.speculativeResidualMass_eq_finTvDist`, `ProbabilityTheory.isProbDist_speculativeResidualDist`, `ProbabilityTheory.speculativeResidualDist_eq_zero_of_lt`, `ProbabilityTheory.speculativeKernel_diag_eq_speculativeAcceptProb`, `ProbabilityTheory.isProbDist_speculativeKernel`, `ProbabilityTheory.sum_mul_speculativeKernel_eq`, `ProbabilityTheory.speculativeAcceptRate_eq_sum_min`, `ProbabilityTheory.speculativeAcceptRate_eq_one_sub_finTvDist`, `ProbabilityTheory.speculativeAcceptRate_eq_one_iff`.
- `ProbabilityTheory.sum_diag_speculativeKernel_eq_speculativeAcceptRate`, `ProbabilityTheory.sum_diag_le_speculativeAcceptRate`, `ProbabilityTheory.bind_toPMF_speculativeKernel`, `ProbabilityTheory.exists_nontrivial_speculativeAcceptRate_eq_one`, `ProbabilityTheory.exists_nontrivial_speculativeAcceptRate_lt_one`.

**Literature-linked results**

- *theorem, close match* — Exact target distribution preservation, total-variation acceptance-rate identity, and Dobrushin maximal-coupling optimality of the speculative sampling kernel. (32 declarations; Dobrushin 1970; Tierney 1998; Robert & Casella 2004)

**Sources**: [Þórisson 2000](https://doi.org/10.1007/978-1-4612-1236-2), *Coupling, Stationarity, and Regeneration*; [Devroye 1986](https://doi.org/10.1007/978-1-4613-8643-8), *Non-Uniform Random Variate Generation*; [Dobrushin 1970](https://doi.org/10.1137/1115049), *Prescribing a System of Random Variables by Conditional Distributions*; [Tierney 1998](https://doi.org/10.1214/aoap/1027961031), *A Note on Metropolis-Hastings Kernels for General State Spaces*; [Robert & Casella 2004](https://doi.org/10.1007/978-1-4757-4145-2), *Monte Carlo Statistical Methods*


### Stratified Resampling and Discrete Weight Relative-Entropy Diagnostics

`PaperLib.Probability.MonteCarlo.StratifiedResampling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/StratifiedResampling.lean) · 64 public theorems · 8 definitions · 1,287 lines

Flags: 1 formalization caveat

Reusable foundations for discrete importance-weight diagnostics via relative entropy against uniform weights (`PaperLib.ProbabilityTheory.weightRelEntropy`) and one-dimensional stratified resampling on `Fin J` (`PaperLib.ProbabilityTheory.stratifiedPoint`, `PaperLib.ProbabilityTheory.cumWeightLower`, `PaperLib.ProbabilityTheory.cumWeightUpper`, `PaperLib.ProbabilityTheory.stratifiedCount`, `PaperLib.ProbabilityTheory.stratifiedCountClosed`, and `PaperLib.ProbabilityTheory.stratifiedJitterMeasure`), following Douc–Cappé (2005) and Hol–Schön–Gustafsson (2006).

**Main declarations**

- All declarations live in `namespace PaperLib.ProbabilityTheory`:
- `weightRelEntropy`: discrete Kullback–Leibler divergence of a weight vector on a finite type against the uniform distribution, with `0 * log 0 = 0`.
- `ofReal_weightRelEntropy_eq_klDiv`: exact identification of `ENNReal.ofReal (weightRelEntropy w)` with `InformationTheory.klDiv` between atomic Dirac measures.
- `weightRelEntropy_nonneg`, `weightRelEntropy_eq_zero_iff`, `weightRelEntropy_le_log_card`, `weightRelEntropy_single_one`, `weightRelEntropy_eq_log_card_iff`: sharp relative-entropy sandwich bounds and endpoint rigidity characterizations for `ProbabilityTheory.IsProbDist`.
- `stratifiedPoint`, `cumWeightLower`, `cumWeightUpper`: stratified grid points `((k : ℝ) + u k) / J` and half-open cumulative weight intervals partitioning `[0, 1)`.
- `stratifiedCount`, `stratifiedCountClosed`, `sum_stratifiedCount`, `stratifiedCount_uniform`, `abs_stratifiedCount_sub_mul_lt_two`: offspring multiplicity counts, deterministic particle conservation, exact preservation of uniform weights, integer trapping bounds, and `< 2` discrepancy.
- `stratifiedJitterMeasure`, `stratifiedCountClosed_ae_eq_stratifiedCount`, `integral_stratifiedCount`, `integral_stratified_empirical_mean`: product uniform jitter law on `[0, 1)^J`, almost-everywhere agreement of half-open and closed interval counts, and exact unbiasedness of offspring counts and resampled empirical expectations.

**Sources**: [Chopin & Papaspiliopoulos 2020](https://doi.org/10.1007/978-3-030-47845-2), *An Introduction to Sequential Monte Carlo*; [Del Moral 2004](https://doi.org/10.1007/978-1-4684-9393-1), *Feynman-Kac Formulae*; [Douc & Cappé 2005](https://doi.org/10.1109/ispa.2005.195385), *Comparison of resampling schemes for particle filtering*; [Kitagawa 1996](https://doi.org/10.1080/10618600.1996.10474692), *Monte Carlo Filter and Smoother for Non-Gaussian Nonlinear State Space Models*; [Liu & Chen 1998](https://doi.org/10.1080/01621459.1998.10473765), *Sequential Monte Carlo Methods for Dynamic Systems*; [Chopin 2004](https://doi.org/10.1214/009053604000000698), *Central limit theorem for sequential Monte Carlo methods and its application to Bayesian inference*


### Unbiased Markov Chain Monte Carlo Estimators via Lag-1 Couplings

`PaperLib.Probability.MonteCarlo.UnbiasedMCMC` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/UnbiasedMCMC.lean) · 75 public theorems · 17 definitions · 1,489 lines

General Jacob–O'Leary–Atchadé (JOA) coupled Markov chain Monte Carlo unbiased estimation theory on arbitrary measurable spaces under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), covering:

1. **Path-level JOA estimators and lag-1 meeting time**: `joaMeetingTime`, `joaTruncEstimator`, `joaEstimator`, and `joaTimeAvgEstimator` into any Banach space `E`, with time-average weights.
2. **Tail-moment $L^l$ integrability and convergence**: polynomial tail theorem under the sharp exponent condition $\beta (1/l - 1/p) > 1$ for $p > l \ge 1$ with uniform $L^p$ bounds on $f(Y_t)$ and $f(Z_t)$, plus exponential tail corollaries for all $1 \le l < p$.
3. **Unbiasedness via telescoping and $L^1$ convergence**: exact expectation identity $\mathbb{E}[H_k] = \int f \, \mathrm{d}\pi$ under marginal equality, faithfulness, and converging marginal expectations, plus stationary, total-variation, and time-averaged versions.
4. **Canonical lag-1 coupled Markov chain law**: `joaChainMeasure` on `Ω × (ℕ → Ω × Ω)` with identical marginals $(P^t) \circ_m \pi_0$ and almost-sure faithfulness.
5. **Exponential meeting-time tails under Foster–Lyapunov drift and diagonal minorization**: single-Lyapunov contraction bound yielding geometric tails $\mathbb{P}(\tau > n) \le K \rho^n$, with specialization to `Kernel.smallSetCouplingKernel` and concrete 3-state witnesses into `ℝ` and `Fin 2 → ℝ`.

**Public declarations** (extracted from source; the module docstring lists none)

`joaMeetingTime`, `joaMeetingTime_def`, `one_le_joaMeetingTime`, `joaMeetingTime_le_coe_iff`, `joaMeetingTime_lt_coe_iff`, `coe_lt_joaMeetingTime_iff`, `joaMeetingTime_eq_top_iff`, `joaMeetingTime_eq_one_add_hittingAfter`, `measurableSet_coe_lt_joaMeetingTime`, `measurableSet_joaMeetingTime_eq_top`, `joaTruncEstimator`, `joaTruncEstimator_def`, `joaTruncEstimator_of_le`, `joaTruncEstimator_succ`, `joaTruncEstimator_sub_eq`, `joaTruncEstimator_eq_sum_of_faithful`, `joaEstimator`, `joaEstimator_def`, `joaTruncEstimator_eq_joaEstimator_of_le`, `joaEstimator_eq_sum_of_lt_top`, `joaEstimator_eq_of_le`, `tendsto_joaTruncEstimator_of_lt_top`, `joaTimeAvgEstimator`, `joaTimeAvgEstimator_def`, `joaTimeAvgEstimator_self`, `joaTimeAvgEstimator_eq_of_lt_top`, `ae_lt_top_of_polyTail`, `aestronglyMeasurable_joaTruncEstimator`, `memLp_joaTruncEstimator`, `tendsto_eLpNorm_joaTruncEstimator_of_polyTail`, `memLp_joaEstimator_of_polyTail`, `memLp_joaEstimator_of_polyTail_succ`, `tendsto_eLpNorm_joaTruncEstimator_of_expTail`, `memLp_joaEstimator_of_expTail`, `memLp_joaTimeAvgEstimator_of_expTail`, `integral_joaTruncEstimator_eq`, `integral_joaEstimator_eq`, `integral_joaEstimator_eq_of_stationary`, `norm_integral_sub_integral_le_mul_tvDist`, `integral_joaEstimator_eq_of_tendsto_tvDist` …

**Literature-linked results**

- *theorem, exact match* — Polynomial and geometric meeting-time tail Lp integrability, exact equilibrium unbiasedness, and geometric meeting tails under Foster-Lyapunov drift and small-set minorization. (75 declarations; Jacob, O'Leary & Atchadé 2020; Glynn & Rhee 2014; Roberts & Rosenthal 2004)

**Sources**: [Þórisson 2000](https://doi.org/10.1007/978-1-4612-1236-2), *Coupling, Stationarity, and Regeneration*; [Meyn & Tweedie 1993](https://doi.org/10.1007/978-1-4471-3267-7), *Markov Chains and Stochastic Stability*; [Jacob, O'Leary & Atchadé 2020](https://doi.org/10.1111/rssb.12336), *Unbiased Markov Chain Monte Carlo Methods with Couplings*; [Glynn & Rhee 2014](https://doi.org/10.1239/jap/1417528487), *Exact Estimation for Markov Chain Equilibrium Expectations*; [Roberts & Rosenthal 2004](https://doi.org/10.1214/154957804100000024), *General state space Markov chains and MCMC algorithms*


### Ziggurat Partitions of the Standard Normal Density

`PaperLib.Probability.MonteCarlo.ZigguratPartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/ZigguratPartition.lean) · 11 public theorems · 5 definitions · 617 lines

This module formalizes $Z$-layer Ziggurat partitions of the unnormalized standard normal envelope $\phi_0(x) = \exp(-x^2 / 2)$ on $[0, \infty)$ and establishes their constructive existence for all layer counts $Z \ge 2$:

- `ProbabilityTheory.ZigguratPartition Z`: structure encoding horizontal abscissas $0 = x_0 < x_1 < \dots < x_Z$, ordinates $1 = y_0 > y_1 > \dots > y_{Z-1} > y_Z = 0$ with $y_z = \exp(-x_z^2 / 2)$ for $z < Z$, equal upper strip areas $x_{z+1}(y_z - y_{z+1}) = A$, base rectangle area $x_Z y_{Z-1} = A$, and tail integral $\int_{x_{Z-1}}^\infty e^{-x^2/2}\,\mathrm{d}x = (x_Z - x_{Z-1}) y_{Z-1}$.
- `ProbabilityTheory.ZigguratPartition.strictAnti_yGrid`, `ProbabilityTheory.ZigguratPartition.layerArea_eq_base`, `ProbabilityTheory.ZigguratPartition.tail_integral_eq`, and `ProbabilityTheory.ZigguratPartition.strip_area_eq`: monotonicity and equal-area laws.
- `ProbabilityTheory.exists_zigguratPartition`: constructive analytic existence of a `ProbabilityTheory.ZigguratPartition Z` for every integer $Z \ge 2$ via backward recurrence and the Intermediate Value Theorem.

**Main declarations**

- `ProbabilityTheory.ZigguratPartition`
- `ProbabilityTheory.ZigguratPartition.xGrid_nonneg`, `ProbabilityTheory.ZigguratPartition.xGrid_pos_of_pos`, `ProbabilityTheory.ZigguratPartition.xGrid_succ_pos`, `ProbabilityTheory.ZigguratPartition.yGrid_zero`, `ProbabilityTheory.ZigguratPartition.yGrid_pos`, `ProbabilityTheory.ZigguratPartition.strictAnti_yGrid`, `ProbabilityTheory.ZigguratPartition.antitoneOn_yGrid`, `ProbabilityTheory.ZigguratPartition.layerArea_eq_base`, `ProbabilityTheory.ZigguratPartition.tail_integral_eq`, `ProbabilityTheory.ZigguratPartition.strip_area_eq`
- `ProbabilityTheory.exists_zigguratPartition`

**Literature-linked results**

- *theorem, exact match* — Grid monotonicity, strip-to-base equal-area identities, and constructive existence of a standard normal Ziggurat partition for every layer count at least two. (11 declarations; Marsaglia & Tsang 2000; Marsaglia 1964)

**Sources**: [Devroye 1986](https://doi.org/10.1007/978-1-4613-8643-8), *Non-Uniform Random Variate Generation*; [Rubinstein & Kroese 2016](https://doi.org/10.1002/9781118631980), *Simulation and the Monte Carlo Method*; [Marsaglia & Tsang 2000](https://doi.org/10.18637/jss.v005.i08), *The Ziggurat Method for Generating Random Variables*; [Marsaglia 1964](https://doi.org/10.1080/00401706.1964.10490150), *Generating a Variable from the Tail of the Normal Distribution*


### The Marsaglia--Tsang Ziggurat Sampler and Exact Standard Normal Law

`PaperLib.Probability.MonteCarlo.ZigguratSampler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MonteCarlo/ZigguratSampler.lean) · 24 public theorems · 11 definitions · 917 lines

This module formalizes the single-step Marsaglia--Tsang Ziggurat sampler associated with any `ProbabilityTheory.ZigguratPartition Z` ($Z \ge 2$) and proves unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) that its conditioned output recovers the standard normal distribution `ProbabilityTheory.gaussianReal 0 1` identically:

- `ProbabilityTheory.ZigguratPartition.layerDensity`: unnormalized accepted sub-density on layer $z \in \mathrm{Fin}\,Z$, its universal telescoping representation `ProbabilityTheory.ZigguratPartition.layerDensity_eq_min_sub_min`, and the pointwise telescoping sum identity `ProbabilityTheory.ZigguratPartition.sum_layerDensity_eq`.
- `ProbabilityTheory.ZigguratPartition.layerFastAcceptProb` and `ProbabilityTheory.ZigguratPartition.fastAcceptProb`: fast-path acceptance probabilities $x_z / x_{z+1}$ and $\frac{1}{Z} \sum_{z=0}^{Z-1} \frac{x_z}{x_{z+1}} < 1$.
- `ProbabilityTheory.ZigguratPartition.proposalSpaceMeasure`, `ProbabilityTheory.ZigguratPartition.acceptEvent`, `ProbabilityTheory.ZigguratPartition.stepValue`, `ProbabilityTheory.ZigguratPartition.acceptedSubLaw`, and `ProbabilityTheory.ZigguratPartition.acceptedLaw`: single-step product proposal space, acceptance event, output value, accepted sub-probability measure, and conditioned accepted law.
- `ProbabilityTheory.ZigguratPartition.acceptedSubLaw_eq_smul_gaussianReal`, `ProbabilityTheory.ZigguratPartition.acceptProb_eq`, `ProbabilityTheory.ZigguratPartition.acceptedLaw_eq_gaussianReal`, and `ProbabilityTheory.ZigguratPartition.map_stepValue_cond_acceptEvent`: exact acceptance probability $\sqrt{2\pi}/(2ZA)$ and exact recovery of `ProbabilityTheory.gaussianReal 0 1`.

**Main definitions**

- `ProbabilityTheory.ZigguratPartition.layerDensity`: layer accepted sub-density on `ℝ`.
- `ProbabilityTheory.ZigguratPartition.layerFastAcceptProb`, `ProbabilityTheory.ZigguratPartition.fastAcceptProb`: layerwise and global fast-path acceptance probabilities.
- `ProbabilityTheory.ZigguratPartition.layerIndexMeasure`, `ProbabilityTheory.ZigguratPartition.proposalSpaceMeasure`, `ProbabilityTheory.ZigguratPartition.proposalX`, `ProbabilityTheory.ZigguratPartition.proposalY`, `ProbabilityTheory.ZigguratPartition.acceptEvent`, `ProbabilityTheory.ZigguratPartition.stepValue`, `ProbabilityTheory.ZigguratPartition.acceptedSubLaw`, `ProbabilityTheory.ZigguratPartition.acceptedLaw`: single-step Ziggurat probability space, acceptance region, output map, accepted sub-law, and conditioned output law.

**Main results**

- `ProbabilityTheory.ZigguratPartition.layerDensity_of_lt`, `ProbabilityTheory.ZigguratPartition.layerDensity_last`, `ProbabilityTheory.ZigguratPartition.layerDensity_eq_min_sub_min`, `ProbabilityTheory.ZigguratPartition.sum_layerDensity_eq`, `ProbabilityTheory.ZigguratPartition.layerDensity_nonneg`, `ProbabilityTheory.ZigguratPartition.continuous_layerDensity`, `ProbabilityTheory.ZigguratPartition.measurable_layerDensity`: telescoping sub-density identities and regularity.
- `ProbabilityTheory.ZigguratPartition.layerFastAcceptProb_apply`, `ProbabilityTheory.ZigguratPartition.layerFastAcceptProb_zero`, `ProbabilityTheory.ZigguratPartition.layerFastAcceptProb_nonneg`, `ProbabilityTheory.ZigguratPartition.layerFastAcceptProb_lt_one`, `ProbabilityTheory.ZigguratPartition.fastAcceptProb_def`, `ProbabilityTheory.ZigguratPartition.fastAcceptProb_eq_avg`, `ProbabilityTheory.ZigguratPartition.fastAcceptProb_nonneg`, `ProbabilityTheory.ZigguratPartition.fastAcceptProb_lt_one`: fast-path acceptance bounds.
- `ProbabilityTheory.ZigguratPartition.proposalX_apply`, `ProbabilityTheory.ZigguratPartition.proposalY_apply`, `ProbabilityTheory.ZigguratPartition.measurableSet_acceptEvent`, `ProbabilityTheory.ZigguratPartition.measurable_stepValue`: proposal evaluations and measurability.
- `ProbabilityTheory.ZigguratPartition.acceptedSubLaw_eq_smul_gaussianReal`, `ProbabilityTheory.ZigguratPartition.acceptProb_eq`, `ProbabilityTheory.ZigguratPartition.cond_acceptedSubLaw_univ`, `ProbabilityTheory.ZigguratPartition.acceptedLaw_eq_gaussianReal`, `ProbabilityTheory.ZigguratPartition.map_stepValue_cond_acceptEvent`: exact acceptance rate and standard normal recovery.

**Literature-linked results**

- *theorem, exact match* — Pointwise layer-density telescoping to the Gaussian envelope and exact recovery of the standard normal distribution by the Marsaglia-Tsang Ziggurat sampler. (24 declarations; Marsaglia & Tsang 2000; Marsaglia 1964)

**Sources**: [Devroye 1986](https://doi.org/10.1007/978-1-4613-8643-8), *Non-Uniform Random Variate Generation*; [Asmussen & Glynn 2007](https://doi.org/10.1007/978-0-387-69033-9), *Stochastic Simulation: Algorithms and Analysis*; [Marsaglia & Tsang 2000](https://doi.org/10.18637/jss.v005.i08), *The Ziggurat Method for Generating Random Variables*; [Marsaglia 1964](https://doi.org/10.1080/00401706.1964.10490150), *Generating a Variable from the Tail of the Normal Distribution*


