# Markov Process — RateEvolution – WeightedNash

Area `PaperLib.Probability.MarkovProcess` of DeepMind's PaperLib: 207 modules, 6,874 public theorems, 1,256 definitions. This file is part 3 of 3 (38 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `RateEvolution` | 75 | Time-Inhomogeneous Markov Evolution Families and Nonlinear Simplex Flows |
| `ResolventMatrix` | 49 | CTMC Resolvent Matrices and Transition Semigroup Laplace Transforms |
| `ResolventReward` | 70 | Transient Cumulative Markov Rewards, Volterra Renewal, and Laplace Equations |
| `ReverseDuality` | 43 | Reverse Markov Duality, Generator Hamiltonians, and Irreducible CTMC Ergodicity |
| `ReversibleRateMatrix` | 62 | Reversible Finite-State Negative Generators, Discrete Elliptic BVPs, and Square-Root Rates |
| `ReversibleSemigroup` | 36 | Reversible Continuous-Time Markov Semigroups, Spectral Gaps, and Pointwise Mixing Bounds |
| `ReversibleSpectralGap` | 58 | Reversible CTMC Generators, Variational Spectral Gap, and Lie–Trotter Splitting |
| `RobustMDP` | 63 | Discounted Rectangular Robust Markov Decision Processes |
| `SensitivityOptimization` | 56 | Continuous-Time Markov Chain Sensitivity, Poisson Potentials, and Optimization |
| `SeparationDiscrepancy` | 41 | Measure-Theoretic Separation Discrepancy, Total Variation Bounds, and Density Lower Bounds |
| `SequenceEvolution` | 78 | Context-Dependent Sequence Evolution CTMCs |
| `SequencePathFactorization` | 12 | Independent-Site Factorization of Sequence Jump-Path Measures |
| `SequencePathMeasure` | 29 | Sequence Jump-Path Space and Endpoint-Conditioned Path Measures |
| `SpectralHeatTrace` | 13 | Perron–Frobenius Simplicity, Mercer Heat Trace, and Eigenvalue Asymptotics |
| `SphericalHeatKernel` | 25 | Spectral Heat Kernels on Round Spheres, Ultraspherical Profile, and Heat Equation |
| `SphericalHeatPositivity` | 10 | Parabolic Positivity, Radial Monotonicity, Semigroup Limit, and Antipodal Separation |
| `SphericalUltraspherical` | 27 | Spherical Harmonics Eigenvalues, Two-Point Transitivity, and Ultraspherical Radial Polynomials |
| `StoppedFeynmanKac` | 24 | Bielecki Contraction, Strong Feller Regularity, and Stopped FKPP Dynamic Programming |
| `StrongFellerUniqueness` | 9 | Strong Feller Continuity and Doob's Uniqueness Theorem |
| `StrongStationaryTime` | 24 | Diaconis–Fill Strong Stationary Times, Kernel Intertwining, and Sharpness Criteria |
| `SubgeometricErgodicity` | 4 | Subgeometric Polynomial $f$-Variation Ergodicity for Markov Kernels and Semigroups |
| `SuperPoincare` | 79 | Orlicz Dual Norms, Time-Changed Super-Poincaré Inequalities, and Energy-Sublevel Compactness |
| `TransitionDuality` | 27 | Excessive Functions, Excessive Measures, and Transition Duality |
| `TwoParameterSemigroup` | 50 | Two-Parameter Markov Semigroups, Evolution Systems of Measures, and Weak Convergence |
| `TwoPointHunt` | 5 | Two-Point Symmetric Dirichlet Form Hunt Process Witness |
| `TwoScaleHeatKernel/CaloricHolder` | 4 | Two-Scale Caloric Hölder Regularity and Weak Bakry–Émery Monotonicity |
| `TwoScaleHeatKernel/Defs` | 92 | Two-Scale Volume Regularity, Symmetric Heat Kernels, Sub-Gaussian Bounds, and Weak Bakry–Émery |
| `TwoScaleHeatKernel/Euclidean` | 15 | Euclidean Heat Kernels and Weak Bakry–Émery Sharpness Counterexamples |
| `TwoScaleHeatKernel/ReflectedSplit` | 12 | Neumann-Split Brownian Motion and Lower-HKE Sharpness Counterexample |
| `UnichainErgodicity` | 31 | Continuous-Time Unichain Ergodicity and Kernel Hitting-Time Tail Bounds |
| `UniformizedDrift` | 79 | Uniformizable Countable-State CTMCs: Drift, Foster–Lyapunov, and Steady-State Zero Drift |
| `UniformizedErgodicity` | 17 | Uniformizable Countable-State CTMCs: Hajek–BGT Drift Bounds and Ergodic Convergence |
| `UniformizedPath` | 40 | Canonical Uniformized Path Realization for Finite-State CTMCs |
| `UnscentedFilter` | 95 | Unscented Transform, Sigma-Point Quadrature, and the Unscented Kalman Filter |
| `VarentropyCutoff` | 47 | Unbounded Local Poincaré Inequalities and Varentropy Cutoff Criteria |
| `WassersteinHarris` | 26 | Weak-Harris Wasserstein Exponential Ergodicity for Markov Kernels and Semigroups |
| `WeightedErgodicity` | 40 | Weighted Total-Variation Harris Ergodicity for Markov Kernels and Semigroups |
| `WeightedNash` | 66 | Weighted Nash Inequalities and Bakry–Bolley–Gentil–Maheux Estimates |

### Time-Inhomogeneous Markov Evolution Families and Nonlinear Simplex Flows

`PaperLib.Probability.MarkovProcess.RateEvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovProcess/RateEvolution.lean) · 75 public theorems · 13 definitions · 1,480 lines

Flags: 2 formalization caveats

Locally integrable time-dependent Markov generator controls on a finite state space `S`, their unique forward and backward Carathéodory stochastic evolution families, controlled probability flows on `EuclideanSpace ℝ S`, and global `C¹` autonomous Lipschitz nonlinear Kolmogorov flows on the probability simplex.

**Main declarations**

- `Matrix.totalOffDiagRate`, `Matrix.norm_le_totalOffDiagRate`, `Matrix.IsLocallyIntegrableGenerator`, `Matrix.shiftGenerator`, `Matrix.concatGenerator`.
- `Matrix.markovEvolution`, `Matrix.markovEvolution_self`, `Matrix.continuousOn_markovEvolution`, `Matrix.absolutelyContinuousOnInterval_markovEvolution`, `Matrix.markovEvolution_eq_one_add_integral`, `Matrix.markovEvolution_apply_eq_one_add_integral`, `Matrix.ae_hasDerivAt_markovEvolution`, `Matrix.eqOn_markovEvolution_of_eq_integral`, `Matrix.markovEvolution_comp`, `Matrix.markovEvolution_eq_one_add_integral_left`, `Matrix.ae_hasDerivAt_markovEvolution_left`, `Matrix.isStochasticMatrix_markovEvolution`, `Matrix.markovEvolution_diag_ge_exp`, `Matrix.markovEvolution_const`.
- `Matrix.markovFlow`, `Matrix.markovFlow_zero`, `Matrix.markovFlow_linear`, `Matrix.markovFlow_eq_add_integral`, `Matrix.ae_hasDerivAt_markovFlow`, `Matrix.eqOn_markovFlow_of_ac`, `Matrix.markovFlow_mem_simplex`, `Matrix.markovFlow_coord_ge_exp`, `Matrix.markovFlow_shiftGenerator`, `Matrix.markovFlow_concatGenerator`, `Matrix.abs_markovFlow_le_mul_markovFlow`, `Matrix.sum_abs_markovFlow_le`.
- `Matrix.kolmogorovDrift`, `Matrix.nonlinearMarkovFlow`, `Matrix.nonlinearMarkovFlow_zero`, `Matrix.nonlinearMarkovFlow_mem_simplex`, `Matrix.hasDerivAt_nonlinearMarkovFlow`, `Matrix.nonlinearMarkovFlow_eq_add_integral`, `Matrix.eqOn_nonlinearMarkovFlow_of_eq_integral`, `Matrix.eq_nonlinearMarkovFlow_of_hasDerivAt`, `Matrix.nonlinearMarkovFlow_coord_ge_exp`, `Matrix.nonlinearMarkovFlow_coord_pos`, `Matrix.l1_dist_le_exp_mul_integral_residual`.
- `Matrix.isLocallyIntegrableGenerator_flipGeneratorFinTwo`, `Matrix.markovEvolution_flipGeneratorFinTwo`, `Matrix.not_isLocallyIntegrableGenerator_const_one_fin_two`.

**Literature-linked results**

- *theorem, close match* — Forward and backward integral equations, stochasticity and diagonal lower bounds for time-inhomogeneous Markov evolution families, and simplex invariance of nonlinear Kolmogorov flows. (75 declarations; Kolokoltsov 2010; Ethier & Kurtz 1986; Anderson 1991)

**Sources**: [Engel & Nagel 2000](https://doi.org/10.1007/b97696), *One-Parameter Semigroups for Linear Evolution Equations*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Kolokoltsov 2010](https://doi.org/10.1017/cbo9780511760303), *Nonlinear Markov Processes and Kinetic Equations*; [Ethier & Kurtz 1986](https://doi.org/10.1002/9780470316658), *Markov Processes*; [Anderson 1991](https://doi.org/10.1007/978-1-4612-3038-0), *Continuous-Time Markov Chains*


### CTMC Resolvent Matrices and Transition Semigroup Laplace Transforms

`PaperLib.Probability.MarkovProcess.ResolventMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovProcess/ResolventMatrix.lean) · 49 public theorems · 2 definitions · 527 lines

Develops the resolvent matrix `s • 1 - Q` of a finite-state continuous-time Markov chain (CTMC) generator `Q : Matrix S S ℝ` and the unilateral Laplace transform of the transition semigroup `t ↦ NormedSpace.exp (t • Q)`:

1. **CTMC resolvent matrix and Varah's $\ell^\infty$ bound** (`Matrix.ctmcResolventMat`): row dominance margin `s` for `0 ≤ s` under `Matrix.IsMarkovGenerator`, strict row diagonal dominance and unit invertibility for `0 < s`, Varah's lower and inverse $\ell^\infty$ bounds `s * ‖u‖ ≤ ‖(s • 1 - Q) *ᵥ u‖` and `‖(s • 1 - Q)⁻¹ *ᵥ b‖ ≤ s⁻¹ * ‖b‖`, and unique solvability of both right and left componentwise linear equations.
2. **Semigroup Laplace transform and Kolmogorov Laplace equations** (`Matrix.ctmcTransitionLaplace`): entrywise integrability on `(0, ∞)` for `0 < s`, the resolvent identity `ctmcTransitionLaplace Q s = (ctmcResolventMat Q s)⁻¹`, entrywise nonnegativity, row mass `s⁻¹`, `L∞` operator norm `s⁻¹` on nonempty state spaces, and componentwise forward and backward Kolmogorov Laplace equations.

**Main declarations**

- `Matrix.ctmcResolventMat`, `Matrix.rowDomMargin_ctmcResolventMat`, `Matrix.isStrictlyRowDiagDominant_ctmcResolventMat`, `Matrix.isUnit_ctmcResolventMat`, `Matrix.mul_norm_le_norm_ctmcResolventMat_mulVec`, `Matrix.norm_inv_ctmcResolventMat_mulVec_le`, `Matrix.ctmcResolventMat_mulVec_eq_iff_eq_inv_mulVec`, `Matrix.vecMul_ctmcResolventMat_eq_iff_eq_vecMul_inv`, `Matrix.existsUnique_ctmcResolventMat_componentwise_mulVec`, `Matrix.existsUnique_ctmcResolventMat_componentwise_vecMul`.
- `Matrix.ctmcTransitionLaplace`, `Matrix.integrableOn_exp_neg_mul_exp_smul_apply`, `Matrix.ctmcTransitionLaplace_mul_ctmcResolventMat`, `Matrix.ctmcTransitionLaplace_eq_inv_ctmcResolventMat`, `Matrix.ctmcResolventMat_mul_ctmcTransitionLaplace`, `Matrix.sum_ctmcTransitionLaplace_row`, `Matrix.linfty_opNorm_ctmcTransitionLaplace_eq`, `Matrix.ctmcTransitionLaplace_forward_eq`, `Matrix.ctmcTransitionLaplace_forward_departure_eq`, `Matrix.ctmcTransitionLaplace_backward_eq`.

**Literature-linked results**

- *theorem, close match* — Strict row diagonal dominance, Varah l-infinity inverse bounds, identification of the semigroup Laplace transform with the resolvent inverse, and Kolmogorov Laplace equations. (49 declarations; Varah 1975; Anderson 1991; Horn & Johnson 2012)

**Sources**: [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*; [Engel & Nagel 2000](https://doi.org/10.1007/b97696), *One-Parameter Semigroups for Linear Evolution Equations*; [Varah 1975](https://doi.org/10.1016/0024-3795(75)90112-3), *A lower bound for the smallest singular value of a matrix*; [Anderson 1991](https://doi.org/10.1007/978-1-4612-3038-0), *Continuous-Time Markov Chains*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Transient Cumulative Markov Rewards, Volterra Renewal, and Laplace Equations

`PaperLib.Probability.MarkovProcess.ResolventReward` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovProcess/ResolventReward.lean) · 70 public theorems · 4 definitions · 1,121 lines

Flags: 1 formalization caveat

Develops the transient cumulative Markov reward calculus `V(t) = ∫ u in 0..t, NormedSpace.exp (u • Q) *ᵥ r` on finite-state continuous-time Markov chains (building on `PaperLib.Probability.MarkovProcess.ResolventMatrix`):

1. **Effective reward rate and cumulative reward properties** (`ProbabilityTheory.ctmcRewardRate`, `ProbabilityTheory.ctmcCumReward`): holding-plus-jump reward rate, linearity and time-rate rescaling, nonnegativity and monotonicity under Metzler generators, linear growth `‖V(t)‖ ≤ t * ‖r‖` under Markov generators, semigroup additivity, and two-stage piecewise-homogeneous Markov composition.
2. **Differential equation, uniqueness, first-step conditioning, and Volterra renewal** (`ProbabilityTheory.ctmcCondFirstJump`): affine ODE `V'(t) = r + Q *ᵥ V(t)` with `V(0) = 0` and uniqueness on `[0, t]` and `ℝ`, first-step conditioning against `expMeasure (departureRate Q i)` yielding the Volterra renewal equation (and `r i * t` at absorbing states where `departureRate Q i = 0`).
3. **Laplace transform of cumulative reward and Lerch uniqueness** (`ProbabilityTheory.ctmcCumRewardLaplace`): integrability on `(0, ∞)` for `0 < s`, the resolvent linear system `(s • 1 - Q) *ᵥ \tilde{V}(s) = s⁻¹ • r` and componentwise departure-rate equations, and time-domain uniqueness via Lerch's theorem.
4. **Positive and sharpness witnesses** on `Matrix.flipGeneratorFinTwo` (`0 < s` vs `s = 0`) and `1 : Matrix (Fin 2) (Fin 2) ℝ` (failing `Matrix.IsMarkovGenerator`).

**Main declarations**

- `ProbabilityTheory.ctmcRewardRate`, `ProbabilityTheory.ctmcCumReward`, `ProbabilityTheory.ctmcCumReward_add`, `ProbabilityTheory.ctmcCumReward_smul`, `ProbabilityTheory.ctmcCumReward_nonneg`, `ProbabilityTheory.norm_ctmcCumReward_le`, `ProbabilityTheory.ctmcCumReward_add_time`, `ProbabilityTheory.integral_vecMul_exp_smul_dotProduct`, `ProbabilityTheory.twoStageCumReward_eq`.
- `ProbabilityTheory.hasDerivAt_ctmcCumReward`, `ProbabilityTheory.eq_ctmcCumReward_of_hasDerivAt_of_Ioo`, `ProbabilityTheory.ctmcCondFirstJump`, `ProbabilityTheory.integral_ctmcCondFirstJump_expMeasure`, `ProbabilityTheory.ctmcCumReward_eq_volterra_of_pos_departureRate`, `ProbabilityTheory.ctmcCumReward_eq_integral_ctmcCondFirstJump_expMeasure`, `ProbabilityTheory.ctmcCumReward_eq_mul_of_departureRate_eq_zero`.
- `ProbabilityTheory.ctmcCumRewardLaplace`, `ProbabilityTheory.integrableOn_exp_neg_mul_ctmcCumReward_apply`, `ProbabilityTheory.ctmcResolventMat_mulVec_ctmcCumRewardLaplace`, `ProbabilityTheory.ctmcCumRewardLaplace_eq_smul_inv_mulVec`, `ProbabilityTheory.eqOn_ctmcCumReward_of_resolvent_laplace_eq`, `ProbabilityTheory.eq_ctmcCumReward_on_Ici_of_resolvent_laplace_eq`.

**Literature-linked results**

- *theorem, close match* — Differential and Volterra first-jump renewal equations for cumulative Markov rewards, resolvent Laplace linear systems, and Lerch uniqueness. (69 declarations; van Dijk 1988; Ciardo, Marie, Sericola & Trivedi 1990; Anderson 1991)

**Sources**: [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*; [van Dijk 1988](https://doi.org/10.1017/s000186780001795x), *Perturbation theory for Markov reward processes with applications to queueing systems*; [Ciardo, Marie, Sericola & Trivedi 1990](https://doi.org/10.1109/12.59855), *Performability analysis using semi-Markov reward processes*; [Anderson 1991](https://doi.org/10.1007/978-1-4612-3038-0), *Continuous-Time Markov Chains*


### Reverse Markov Duality, Generator Hamiltonians, and Irreducible CTMC Ergodicity

`PaperLib.Probability.MarkovProcess.ReverseDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovProcess/ReverseDuality.lean) · 43 public theorems · 4 definitions · 941 lines

Reverse operator duality for continuous-time Markov processes on finite state spaces, time-reversed generator correspondences, invariant subspaces of generator Hamiltonians, and standard Lean axioms irreducibility-based ergodicity for finite-state continuous-time Markov chains:

1. **Reverse Markov duality and measure evolution**: `ProbabilityTheory.IsReverseDualOperator` ($R W = Q^{\mathsf{T}} R$), `ProbabilityTheory.IsReverseDualFamily`, transpose symmetry, bridge to conventional duality `ProbabilityTheory.IsDualOperator` under time reversal via `Matrix.reversedGenerator`, power and matrix-exponential transfer, general reverse-dual measure evolution `ProbabilityTheory.vecMul_exp_smul_eq_of_isReverseDualOperator`, reversible intertwining `ProbabilityTheory.intertwine_of_isReversibleMeasure_of_isReverseDualOperator`, and reversible measure evolution `ProbabilityTheory.vecMul_exp_smul_eq_of_isReversibleMeasure`.
2. **Generator Hamiltonians and invariant subspaces**: `Matrix.generatorHamiltonian` ($H = -W^{\mathsf{T}}$), stationarity as zero-eigenvector condition, reverse duality and intertwining in Hamiltonian form, and finite-dimensional `H`-invariant subspaces spanned by dual measure families (`Module.finrank_span_le`).
3. **Irreducible finite-state CTMC ergodicity**: uniformization primitivity `Matrix.IsMarkovGenerator.isPrimitive_uniformizedChain_of_isIrreducible` from `Matrix.offDiagPart` irreducibility, Perron–Frobenius existence and uniqueness of a strictly positive stationary distribution `Matrix.IsMarkovGenerator.existsUnique_stationary_isProbDist_of_isIrreducible`, continuous-time total-variation and pointwise convergence to equilibrium, and asymptotic convergence along reverse-dual measure families.

**Main declarations**

- `ProbabilityTheory.IsReverseDualOperator`, `ProbabilityTheory.IsReverseDualFamily`, `ProbabilityTheory.isReverseDualOperator_transpose_iff`, `ProbabilityTheory.isReverseDualOperator_iff_isDualOperator_transpose`, `ProbabilityTheory.IsReverseDualOperator.pow`, `ProbabilityTheory.IsReverseDualOperator.exp_smul`, `ProbabilityTheory.IsReverseDualFamily.exp_smul`.
- `Matrix.reversedGenerator`, `Matrix.isMarkovGenerator_reversedGenerator`, `ProbabilityTheory.isReverseDualOperator_iff_isDualOperator_reversedGenerator`.
- `ProbabilityTheory.vecMul_eq_sum_of_isReverseDualOperator`, `ProbabilityTheory.vecMul_exp_smul_eq_of_isReverseDualOperator`, `ProbabilityTheory.intertwine_of_isReversibleMeasure_of_isReverseDualOperator`, `ProbabilityTheory.IsReversibleMeasure.exp_smul`, `ProbabilityTheory.vecMul_exp_smul_eq_of_isIntertwined`, `ProbabilityTheory.vecMul_exp_smul_eq_of_isReversibleMeasure`.
- `Matrix.generatorHamiltonian`, `Matrix.generatorHamiltonian_mulVec_eq_zero_iff`, `ProbabilityTheory.isReverseDualOperator_iff_generatorHamiltonian`, `ProbabilityTheory.intertwine_iff_generatorHamiltonian`, `Matrix.exp_neg_smul_generatorHamiltonian`, `Matrix.generatorHamiltonian_mulVec_mem_span_of_intertwine`, `Matrix.exp_neg_smul_generatorHamiltonian_mulVec_mem_span_of_intertwine`.
- `Matrix.IsMarkovGenerator.isPrimitive_uniformizedChain_of_isIrreducible`, `Matrix.IsMarkovGenerator.exists_pos_stationary_isProbDist_of_isIrreducible`, `Matrix.IsMarkovGenerator.eq_of_vecMul_eq_zero_of_isIrreducible`, `Matrix.IsMarkovGenerator.existsUnique_stationary_isProbDist_of_isIrreducible`, `Matrix.IsMarkovGenerator.pos_of_isStationary_isProbDist_of_isIrreducible`, `Matrix.IsMarkovGenerator.tendsto_ctmcMaxTvDist_of_isIrreducible`, `Matrix.IsMarkovGenerator.tendsto_tvDistVec_vecMul_exp_smul_of_isIrreducible`, `Matrix.IsMarkovGenerator.tendsto_vecMul_exp_smul_apply_of_isIrreducible`, `ProbabilityTheory.IsReversibleMeasure.vecMul_eq_zero`, `ProbabilityTheory.tendsto_vecMul_exp_smul_of_isReversibleMeasure_of_tendsto`, `ProbabilityTheory.tendsto_vecMul_exp_smul_of_isIrreducible_of_isReversibleMeasure`.

**Literature-linked results**

- *theorem, close match* — Equivalence of reverse duality with conventional duality under time reversal, Hamiltonian invariant subspaces, and Perron-Frobenius ergodicity for irreducible finite-state CTMCs. (43 declarations; Jansen & Kurtz 2014; Levin, Peres & Wilmer 2008; Anderson 1991)

**Sources**: [Liggett 1985](https://doi.org/10.1007/978-1-4613-8542-4), *Interacting Particle Systems*; [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*; [Jansen & Kurtz 2014](https://doi.org/10.1214/12-ps206), *On the notion(s) of duality for Markov processes*; [Levin, Peres & Wilmer 2008](https://doi.org/10.1090/mbk/058), *Markov Chains and Mixing Times*; [Anderson 1991](https://doi.org/10.1007/978-1-4612-3038-0), *Continuous-Time Markov Chains*


### Reversible Finite-State Negative Generators, Discrete Elliptic BVPs, and Square-Root Rates

`PaperLib.Probability.MarkovProcess.ReversibleRateMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovProcess/ReversibleRateMatrix.lean) · 62 public theorems · 10 definitions · 1,052 lines

Flags: 2 formalization caveats

Finite-state reversible negative Markov generators `Lstar` (so `Q = -Lstar` is a conservative Markov generator in detailed balance with a strictly positive weight vector `π : I → ℝ`), discrete `ℓ²(π)` Dirichlet forms and spectral orthogonality, maximum principles and unique solvability for discrete Dirichlet boundary-value problems (governing discrete mean holding times and forward committors), and the Lie--Fackeldey--Weber square-root Boltzmann discretization on finite simple graphs.

**Main declarations**

- `PaperLib.ProbabilityTheory.piWeightedInner`: discrete `π`-weighted inner product on `I → ℝ`, with `piWeightedInner_def`, `piWeightedInner_apply`, `piWeightedInner_comm`, linearity, and positivity (`piWeightedInner_self_nonneg`, `piWeightedInner_self_pos_iff`).
- `PaperLib.ProbabilityTheory.IsReversibleNegGenerator`: `π`-reversibility of a negative Markov generator `Lstar : Matrix I I ℝ`, with `isReversibleNegGenerator_def`, `isReversibleNegGenerator_iff`, projections, `IsReversibleNegGenerator.mulVec_const_eq_zero`, `IsReversibleNegGenerator.vecMul_neg_eq_zero`, `IsReversibleNegGenerator.vecMul_eq_zero`, Dirichlet-form symmetry (`IsReversibleNegGenerator.piWeightedInner_mulVec_eq`, `IsReversibleNegGenerator.piWeightedInner_mulVec_comm`, `IsReversibleNegGenerator.piWeightedInner_mulVec_self_nonneg`), and eigenfunction properties (`IsReversibleNegGenerator.sum_pi_mul_eq_zero_of_mulVec_eq_smul`, `IsReversibleNegGenerator.piWeightedInner_one_eq_zero_of_mulVec_eq_smul`, `IsReversibleNegGenerator.pos_of_mulVec_eq_smul`).
- `PaperLib.ProbabilityTheory.boltzmannWeight`, `PaperLib.ProbabilityTheory.sqrtNegGenerator`: Boltzmann weights and square-root negative generators on finite simple graphs, with `isReversibleNegGenerator_sqrtNegGenerator`, `canReachCompl_sqrtNegGenerator_of_connected`, `isStochasticMatrix_exp_neg_smul_sqrtNegGenerator`, and `detailedBalance_exp_neg_smul_sqrtNegGenerator`.
- `PaperLib.ProbabilityTheory.CanReachCompl`, `PaperLib.ProbabilityTheory.le_of_mulVec_nonpos_on_of_canReachCompl`, `PaperLib.ProbabilityTheory.ge_of_mulVec_nonneg_on_of_canReachCompl`, `PaperLib.ProbabilityTheory.eq_of_mulVec_eq_on_of_canReachCompl`, `PaperLib.ProbabilityTheory.existsUnique_discreteDirichletBVP`: discrete maximum/minimum principles, comparison, and unique solvability of the discrete Dirichlet boundary-value problem.
- `PaperLib.ProbabilityTheory.discreteMeanHoldingTime`, `PaperLib.ProbabilityTheory.discreteForwardCommittor`: canonical discrete mean holding times and forward committor functions with `_spec`, `_eq_iff`, positivity, domain monotonicity, and `[0, 1]` bounds.
- `PaperLib.ProbabilityTheory.directedCycleNegGeneratorFinThree`, `PaperLib.ProbabilityTheory.not_isReversibleNegGenerator_directedCycleFinThree`, `PaperLib.ProbabilityTheory.not_canReachCompl_zero_fin_two`: concrete `Fin 3` and `Fin 2` counterexamples for reversibility and complement reachability.

**Sources**: [Diaconis & Saloff-Coste 1996](https://doi.org/10.1214/aoap/1034968224), *Logarithmic Sobolev inequalities for finite Markov chains*; [Jerrum, Son, Tetali & Vigoda 2004](https://doi.org/10.1214/105051604000000639), *Elementary bounds on Poincaré and log-Sobolev constants for decomposable Markov chains*; [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*; [Levin, Peres & Wilmer 2008](https://doi.org/10.1090/mbk/058), *Markov Chains and Mixing Times*; [Häggström 2002](https://doi.org/10.1017/cbo9780511613586), *Finite Markov Chains and Algorithmic Applications*


### Reversible Continuous-Time Markov Semigroups, Spectral Gaps, and Pointwise Mixing Bounds

`PaperLib.Probability.MarkovProcess.ReversibleSemigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovProcess/ReversibleSemigroup.lean) · 36 public theorems · 1 definitions · 990 lines

Flags: 1 formalization caveat

Detailed balance, stationarity, and irreducibility criteria for finite-state continuous-time Markov semigroups `NormedSpace.exp (t • Q)`; sharp discrete-time pointwise reversible mixing bounds via weighted $\ell^2(\pi)$ spectral contraction; the canonical continuous-time spectral gap `Matrix.markovSpectralGap` with rate-independence and positive-homogeneity laws; Saloff-Coste's pointwise continuous-time reversible mixing inequality via lazy Poisson uniformization; and generator-semigroup entrywise and row-norm exponential decay bounds.

**Main declarations**

- `Matrix.vecMul_eq_zero_of_isReversibleMeasure`, `Matrix.IsMarkovGenerator.vecMul_eq_zero_of_isReversibleMeasure`, `Matrix.isReversibleMeasure_exp_smul`, `Matrix.detailedBalance_exp_smul`, `Matrix.isStationaryMeasure_exp_smul`, `Matrix.sum_stationary_mul_exp_smul`, `Matrix.IsMarkovGenerator.isStationaryMeasure_of_isReversibleMeasure`, `Matrix.pos_of_isIrreducible_uniformizedChain`, `Matrix.pos_of_isIrreducible_uniformizedChain_of_isReversibleMeasure`, `Matrix.isIrreducible_uniformizedChain_of_offDiag_pos`, `Matrix.uniformizedChain_two_mul_eq_lazyChain`.
- `Matrix.abs_pow_sub_stationary_le_sqrt_sub`, `Matrix.abs_pow_sub_stationary_le`.
- `Matrix.markovSpectralGap`, `Matrix.markovSpectralGap_def`, `Matrix.markovSpectralGap_zero`, `Matrix.markovSpectralGap_eq_zero_of_subsingleton`, `Matrix.markovSpectralGap_eq_sInf`, `Matrix.markovSpectralGap_eq`, `Matrix.markovSpectralGap_smul`, `Matrix.markovSpectralGap_nonneg`, `Matrix.markovSpectralGap_pos`, `Matrix.abs_exp_smul_sub_stationary_le_sqrt_sub`, `Matrix.abs_exp_smul_sub_stationary_le`.
- `Matrix.mul_exp_smul_apply_eq_sum_sub_const`, `Matrix.exp_smul_mul_apply_eq_sum_sub_const`, `Matrix.sum_abs_row_of_isMarkovGenerator`, `Matrix.abs_mul_exp_smul_le`, `Matrix.abs_exp_smul_mul_le`, `Matrix.abs_mul_exp_smul_le_departureRate`, `Matrix.sum_abs_mul_exp_smul_row_le`, `Matrix.sum_abs_exp_smul_mul_row_le`.
- `Matrix.isReversibleMeasure_flipGeneratorFinTwo`, `Matrix.markovSpectralGap_flipGeneratorFinTwo`, `Matrix.markovSpectralGap_flipGeneratorFinTwo_pos`, `Matrix.abs_exp_smul_flipGeneratorFinTwo_sub_half_le`, `Matrix.not_tendsto_exp_smul_zero_sub_half`.

**Literature-linked results**

- *theorem, close match* — Detailed-balance preservation under matrix exponentials, lazy uniformization, spectral-gap positivity, and Saloff-Coste pointwise reversible mixing bounds. (35 declarations; Saloff-Coste 1997; Levin, Peres & Wilmer 2008; Diaconis & Stroock 1991)

**Sources**: [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Saloff-Coste 1997](https://doi.org/10.1007/bfb0092621), *Lectures on finite Markov chains*; [Levin, Peres & Wilmer 2008](https://doi.org/10.1090/mbk/058), *Markov Chains and Mixing Times*; [Diaconis & Stroock 1991](https://doi.org/10.1214/aoap/1177005980), *Geometric Bounds for Eigenvalues of Markov Chains*


### Reversible CTMC Generators, Variational Spectral Gap, and Lie–Trotter Splitting

`PaperLib.Probability.MarkovProcess.ReversibleSpectralGap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovProcess/ReversibleSpectralGap.lean) · 58 public theorems · 7 definitions · 1,152 lines

Flags: 1 formalization caveat

Develops reversible finite-state continuous-time Markov chain generators (`IsReversibleGenerator`), continuous-time Dirichlet forms (`ctmcDirichletForm`) unified with discrete-time Markov Dirichlet forms (`Matrix.dirichletForm` on `uniformizedChain`) and resistor-network Dirichlet forms (`ElectricalNetwork.ResistorNetwork.dirichletForm`), the variational spectral gap (`ctmcSpectralGap`) with its symmetrized matrix eigenvalue identity, `EuclideanSpace` inner-product equivalence (`toPiEuclideanEquiv`), and real eigenfunction attainment, $\ell^2(\pi)$ semigroup contraction, ultracontractive $2t$ composition bounds, Lie–Trotter generator splitting (`Q₁ + Q₂`), and reversibility / spectral-gap witnesses.

**Main declarations**

- `Matrix.IsReversibleGenerator`, `Matrix.ctmcDirichletForm`, `Matrix.ctmcDirichletForm_eq_dirichletForm_uniformizedChain`, `Matrix.ctmcDirichletForm_self_eq_dirichletEnergy_uniformizedChain`, `Matrix.IsReversibleGenerator.toResistorNetwork`, `Matrix.IsReversibleGenerator.ctmcDirichletForm_eq_resistorNetwork_dirichletForm`, `Matrix.ctmcDirichletForm_eq_half_sum`, `Matrix.ctmcDirichletForm_self_nonneg`.
- `Matrix.ctmcSpectralGap`, `Matrix.ctmcSpectralGap_mul_ctmcVar_le`, `Matrix.toPiEuclideanEquiv`, `Matrix.ctmcDirichletForm_eq_euclidean_inner`, `Matrix.ctmcSpectralGap_eq_eigenvaluesInc`, `Matrix.exists_eigenfunction_ctmcSpectralGap`, `Matrix.half_mul_exp_neg_ctmcSpectralGap_le_ctmcMaxTvDist`.
- `Matrix.ctmcVar_exp_smul_mulVec_le`, `Matrix.l2DivVec_exp_add_smul_le`, `Matrix.l2DivVec_exp_smul_le`, `Matrix.le_ctmcSpectralGap_of_l2DivVec_le_mul_exp`.
- `Matrix.exp_two_mul_smul_div_sub_one`, `Matrix.linfDivVec_exp_two_mul_le_sup_sq`, `Matrix.linfDivVec_exp_two_mul_le_div_mul_exp`, `Matrix.sepDistVec_exp_two_mul_le_div_mul_exp`.
- `Matrix.isStochasticMatrix_lieTrotter_pow`, `Matrix.vecMul_exp_smul_add_eq_self`, `Matrix.vecMul_lieTrotter_pow_eq_self`, `Matrix.linfty_opNorm_lieTrotter_pow_sub_le`, `Matrix.tvDistVec_lieTrotter_pow_le`, `Matrix.ctmcSpectralGap_flipGeneratorFinTwo`.

**Literature-linked results**

- *theorem, close match* — Identification with uniformized and resistor-network Dirichlet forms, symmetrized eigenvalue attainment, l2 variance contraction, 2t ultracontractive bounds, and Lie-Trotter splitting error estimates. (58 declarations; Levin, Peres & Wilmer 2008; Saloff-Coste 1997; Diaconis & Stroock 1991)

**Sources**: [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*; [Levin, Peres & Wilmer 2008](https://doi.org/10.1090/mbk/058), *Markov Chains and Mixing Times*; [Saloff-Coste 1997](https://doi.org/10.1007/bfb0092621), *Lectures on finite Markov chains*; [Diaconis & Stroock 1991](https://doi.org/10.1214/aoap/1177005980), *Geometric Bounds for Eigenvalues of Markov Chains*


### Discounted Rectangular Robust Markov Decision Processes

`PaperLib.Probability.MarkovProcess.RobustMDP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovProcess/RobustMDP.lean) · 63 public theorems · 18 definitions · 1,135 lines

This module develops the theory of discounted $(s, a)$-rectangular Robust Markov Decision Processes (RMDPs) and Robust Markov Chains (RMCs) over finite state spaces under standard Lean axioms.

**Main definitions**

- `PaperLib.MarkovDecision.IsProbDist`: probability distributions `p : S → ℝ` with `0 ≤ p` and `∑ s, p s = 1`.
- `PaperLib.MarkovDecision.IsRowStochastic`: row-stochastic matrices `P : Matrix S S ℝ`.
- `PaperLib.MarkovDecision.discountedValue`: infinite-horizon discounted Markov chain value `∑' k : ℕ, (γ ^ k) • ((P ^ k) *ᵥ c)`.
- `PaperLib.MarkovDecision.RobustMarkovChain`: discounted robust Markov chains over a finite state space `S` with compact nonempty state-wise uncertainty sets.
- `PaperLib.MarkovDecision.RobustMDP`: discounted $(s, a)$-rectangular robust Markov decision processes over finite state and action spaces.

**Main results**

- `PaperLib.MarkovDecision.isCompact_setOf_isProbDist`: the probability simplex in `S → ℝ` is compact.
- `PaperLib.MarkovDecision.IsRowStochastic.isUnit_one_sub_smul`: `1 - γ • P` is invertible for `0 ≤ γ < 1` and row-stochastic `P`.
- `PaperLib.MarkovDecision.IsRowStochastic.le_of_one_sub_smul_mulVec_le`: discrete maximum principle (inverse positivity) `(1 - γ • P) *ᵥ u ≤ (1 - γ • P) *ᵥ v → u ≤ v`.
- `PaperLib.MarkovDecision.RobustMarkovChain.contractingWith_bellmanOp`: the robust Markov chain Bellman operator is `γ`-contractive in the supremum norm.
- `PaperLib.MarkovDecision.RobustMarkovChain.norm_policyIteration_sub_optimalValue_le`: monotonicity and `γ ^ t` convergence of adversary policy iteration on RMCs.
- `PaperLib.MarkovDecision.RobustMDP.contractingWith_bellmanOp`: the $(s, a)$-rectangular RMDP Bellman operator is `γ`-contractive in the supremum norm.
- `PaperLib.MarkovDecision.RobustMDP.norm_policyIteration_sub_optimalValue_le`: antitonicity and `γ ^ t` convergence of agent policy iteration on RMDPs.

**Sources**: [Iyengar 2005](https://doi.org/10.1287/moor.1040.0129), *Robust Dynamic Programming*; [Nilim & Ghaoui 2005](https://doi.org/10.1287/opre.1050.0216), *Robust Control of Markov Decision Processes with Uncertain Transition Matrices*; [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*


### Continuous-Time Markov Chain Sensitivity, Poisson Potentials, and Optimization

`PaperLib.Probability.MarkovProcess.SensitivityOptimization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovProcess/SensitivityOptimization.lean) · 56 public theorems · 11 definitions · 1,330 lines

Flags: 2 formalization caveats

Stationary average reward theory, Poisson equations and normalized performance potentials, Cao's performance difference equation and parametric sensitivity derivatives, interval optimality corollaries, and block-upper-Hessenberg stationary factorizations for finite-state continuous-time Markov chains (`Matrix.IsMarkovGenerator`):

1. **Stationary average reward and continuous-time ergodic limit**: `ProbabilityTheory.ctmcAvgReward` and the quantitative and asymptotic Cesàro ergodic averaging theorem `ProbabilityTheory.tendsto_cesaro_integral_vecMul_exp_smul` via matrix interval integrals and semigroup stochasticity.
2. **Continuous-time Poisson equation and performance potential**: `ProbabilityTheory.IsCTMCPoissonPotential`, `ProbabilityTheory.IsNormCTMCPoissonPotential`, `ProbabilityTheory.ctmcFundamentalShift`, `ProbabilityTheory.ctmcPotential`, invertibility from uniformized unichain structure (`ProbabilityTheory.isUnit_ctmcFundamentalShift_of_isUnichain`), stationary recovery, existence and uniqueness of normalized Poisson potentials, and affine reward invariance.
3. **Cao's performance difference equation, sensitivity derivative, and interval optimization**: `ProbabilityTheory.ctmc_performance_difference`, entrywise matrix-inverse continuity (`ProbabilityTheory.continuousAt_inv_of_isUnit`), exact parametric derivative `ProbabilityTheory.hasDerivAt_ctmcAvgReward`, and monotonicity, constancy, and boundary-optimality corollaries on `[0, 1]`.
4. **Block-upper-Hessenberg stationary factorization**: block stationary recursion and full characterization for finite block-upper-Hessenberg generators with level-0 resets.
5. **Non-vacuity and sharpness witnesses**: concrete two-state parameterized Markov generators and rewards on `Fin 2` (plus a block-upper-Hessenberg birth-death witness).

**Main declarations**

- `ProbabilityTheory.ctmcAvgReward`, `ProbabilityTheory.abs_cesaro_integral_sub_ctmcAvgReward_le`, `ProbabilityTheory.tendsto_cesaro_integral_vecMul_exp_smul`.
- `ProbabilityTheory.IsCTMCPoissonPotential`, `ProbabilityTheory.IsNormCTMCPoissonPotential`, `ProbabilityTheory.ctmcFundamentalShift`, `ProbabilityTheory.isUnit_ctmcFundamentalShift_of_isUnichain`, `ProbabilityTheory.stationary_eq_ones_vecMul_inv_ctmcFundamentalShift`, `ProbabilityTheory.ctmcPotential`, `ProbabilityTheory.isNormCTMCPoissonPotential_ctmcPotential`, `ProbabilityTheory.eq_of_isNormCTMCPoissonPotential`, `ProbabilityTheory.ctmcPotential_add`, `ProbabilityTheory.ctmcPotential_smul`, `ProbabilityTheory.ctmcPotential_const_eq_zero`, `ProbabilityTheory.ctmcPotential_affine_reward`.
- `ProbabilityTheory.ctmc_performance_difference`, `ProbabilityTheory.continuousAt_inv_of_isUnit`, `ProbabilityTheory.hasDerivAt_ctmcAvgReward`, `ProbabilityTheory.strictMonoOn_of_deriv_pos_Ioo`, `ProbabilityTheory.strictAntiOn_of_deriv_neg_Ioo`, `ProbabilityTheory.constOn_of_deriv_zero_Ioo`, `ProbabilityTheory.unique_max_one_of_strictMonoOn`, `ProbabilityTheory.unique_max_zero_of_strictAntiOn`, `ProbabilityTheory.eq_zero_of_isLocalMax_Ioo`.
- `ProbabilityTheory.subBlock`, `ProbabilityTheory.IsBlockUpperHessenberg`, `ProbabilityTheory.blockHessenbergStep`, `ProbabilityTheory.blockHessenberg_succ_eq_of_vecMul_eq_zero`, `ProbabilityTheory.vecMul_eq_zero_iff_blockHessenberg`.
- `ProbabilityTheory.twoStatePerturbedGenerator`, `ProbabilityTheory.twoStatePerturbedReward`.

**Literature-linked results**

- *theorem, close match* — Cesaro ergodic reward convergence, existence and uniqueness of normalized Poisson potentials, Cao's performance difference and sensitivity derivative formulas, and block-Hessenberg stationary factorizations. (56 declarations; Cao 2000; van Dijk 1988; Horn & Johnson 2012)

**Sources**: [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*; [Cao 2000](https://doi.org/10.1016/s0005-1098(99)00207-1), *A unified approach to Markov decision problems and performance sensitivity analysis*; [van Dijk 1988](https://doi.org/10.1017/s000186780001795x), *Perturbation theory for Markov reward processes with applications to queueing systems*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Measure-Theoretic Separation Discrepancy, Total Variation Bounds, and Density Lower Bounds

`PaperLib.Probability.MarkovProcess.SeparationDiscrepancy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovProcess/SeparationDiscrepancy.lean) · 41 public theorems · 2 definitions · 648 lines

Flags: 1 formalization caveat

This module develops the measure-theoretic separation discrepancy $\mathfrak{s}(\mu, \nu) = \mathrm{ess\,sup}_\nu\bigl(1 - \frac{d\mu}{d\nu}\bigr)$ between measures on a general measurable space $(E, \mathcal{E})$, establishes its unit-interval range, reflexivity, faithfulness on probability measures, and scalar lower-domination upper bounds, connects it to canonical total variation distance (`MeasureTheory.etvDist`, `MeasureTheory.tvDist`) and finite probability distributions (`PMF`, `ProbabilityTheory.IsProbDist`), and proves pointwise lower bounds for continuous densities with respect to `MeasureTheory.Measure.IsOpenPosMeasure` reference and volume measures.

**Main declarations**

- `ProbabilityTheory.ennrealSeparationDiscrepancy`, `ProbabilityTheory.separationDiscrepancy`, `ProbabilityTheory.ofReal_separationDiscrepancy`, `ProbabilityTheory.toReal_ennrealSeparationDiscrepancy_of_measure_univ_le`, `ProbabilityTheory.separationDiscrepancy_eq_toReal`: extended-nonnegative and real-valued separation discrepancy and their finiteness-preserving coercion bridges between $\mathbb{R}_{\ge 0}^\infty$ and $\mathbb{R}$.
- `ProbabilityTheory.separationDiscrepancy_nonneg`, `ProbabilityTheory.separationDiscrepancy_le_one`, `ProbabilityTheory.separationDiscrepancy_mem_Icc`, `ProbabilityTheory.separationDiscrepancy_self`, `ProbabilityTheory.separationDiscrepancy_eq_zero_iff`, `ProbabilityTheory.separationDiscrepancy_pos_iff`, `ProbabilityTheory.separationDiscrepancy_le_of_le_smul`, `ProbabilityTheory.separationDiscrepancy_dirac_eq_one_of_ne`: unit-interval range, reflexivity, faithful separation characterization on probability measures, scalar lower-domination bound, and maximal separation of distinct Dirac point masses, together with nontrivial positive and negative witnesses on `Bool` and `[Nontrivial E]`.
- `ProbabilityTheory.one_sub_div_le_separationDiscrepancy`, `ProbabilityTheory.abs_measureReal_sub_le_separationDiscrepancy`, `ProbabilityTheory.etvDist_le_two_mul_ennrealSeparationDiscrepancy`, `ProbabilityTheory.tvDist_le_two_mul_separationDiscrepancy`, `ProbabilityTheory.half_sum_abs_sub_le_separationDiscrepancy_pmf`, `ProbabilityTheory.half_sum_abs_sub_le_separationDiscrepancy_isProbDist`: measurable-event ratio lower bound, eventwise mass-difference bound, comparison with signed-norm total variation distance (`MeasureTheory.etvDist`, `MeasureTheory.tvDist`), and discrete $\ell^1$ bridges for `PMF` and `ProbabilityTheory.IsProbDist`.
- `ProbabilityTheory.one_sub_continuous_density_le_separationDiscrepancy`, `ProbabilityTheory.one_sub_mul_measureReal_univ_le_separationDiscrepancy`, `ProbabilityTheory.div_measureReal_univ_le_continuous_density`: pointwise continuous-density and volume-normalized transition-density lower bounds on topological spaces equipped with `OpensMeasurableSpace` and `MeasureTheory.Measure.IsOpenPosMeasure`.

**Literature-linked results**

- *theorem, close match* — Unit-interval bounds, faithfulness on probability measures, scalar lower-domination estimates, total-variation comparison inequalities, and continuous-density lower bounds. (41 declarations; Aldous & Diaconis 1986; Aldous & Diaconis 1987; Levin, Peres & Wilmer 2008)

**Sources**: [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Aldous & Diaconis 1986](https://doi.org/10.1080/00029890.1986.11971821), *Shuffling Cards and Stopping Times*; [Aldous & Diaconis 1987](https://doi.org/10.1016/0196-8858(87)90006-6), *Strong uniform times and finite random walks*; [Levin, Peres & Wilmer 2008](https://doi.org/10.1090/mbk/058), *Markov Chains and Mixing Times*


### Context-Dependent Sequence Evolution CTMCs

`PaperLib.Probability.MarkovProcess.SequenceEvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovProcess/SequenceEvolution.lean) · 78 public theorems · 20 definitions · 1,032 lines

Flags: 8 formalization caveats

Finite-alphabet continuous-time Markov chains (CTMCs) for sequence evolution on `Fin n → α`, comparing context-dependent single-site substitution models (DSMs) against their underlying independent-site models (ISMs). The module formalizes local context-dependent rate specifications, conservative Q-matrices as `Matrix.IsMarkovGenerator` instances, the Kronecker-sum decomposition and exact product-form transition matrix exponential of the independent-site model, finite transition-set rate extrema, and single-jump exit-rate variation bounds. All results are proved under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.ContextDependentRates`, `ProbabilityTheory.ismModel`: context-dependent single-site substitution model and its independent-site specialization.
- `ProbabilityTheory.tgamma`, `ProbabilityTheory.siteExitRate`, `ProbabilityTheory.seqExitRate`, `ProbabilityTheory.siteExitRate_update_of_not_mem`: context-dependent transition rates, sitewise and total exit rates, and locality under updates.
- `ProbabilityTheory.dsmRateMatrix`, `ProbabilityTheory.isMarkovGenerator_dsmRateMatrix`, `ProbabilityTheory.departureRate_dsmRateMatrix`: context-dependent sequence-space rate matrix, Hamming-distance support, Markov generator property, and departure rate identity.
- `ProbabilityTheory.ismSiteRateMatrix`, `ProbabilityTheory.ismRateMatrix`, `ProbabilityTheory.singleSiteLiftMatrix`, `ProbabilityTheory.ismRateMatrix_eq_sum_singleSiteLift`, `ProbabilityTheory.exp_smul_ismRateMatrix_eq_prod`: independent-site single-site and joint rate matrices, Kronecker-sum decomposition, and exact product-form transition semigroup identity.
- `ProbabilityTheory.phiMax`, `ProbabilityTheory.phiMin`, `ProbabilityTheory.phiStar`, `ProbabilityTheory.gammaMax`, `ProbabilityTheory.gammaMin`, `ProbabilityTheory.gammaStar`, `ProbabilityTheory.tgammaMax`, `ProbabilityTheory.tgammaMin`, `ProbabilityTheory.abs_seqExitRate_update_sub_le`, `ProbabilityTheory.abs_seqExitRate_ismModel_update_sub_le`: finite-set rate extrema and single-jump total exit-rate variation bounds.
- `ProbabilityTheory.twoSiteBoolModel`: non-degenerate two-site binary context-dependent witness model.

**Literature-linked results**

- *theorem, close match* — Markov generator properties of dependent- and independent-site sequence rate matrices, Kronecker-sum decomposition and product matrix exponential for independent sites, and exit-rate variation bounds. (78 declarations; Jensen & Pedersen 2000; Hobolth & Stone 2009; Anderson 1991)

**Sources**: [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*; [Liggett 1985](https://doi.org/10.1007/978-1-4613-8542-4), *Interacting Particle Systems*; [Jensen & Pedersen 2000](https://doi.org/10.1017/s0001867800010053), *Probabilistic models of DNA sequence evolution with context dependent rates of substitution*; [Hobolth & Stone 2009](https://doi.org/10.1214/09-aoas247), *Simulation from endpoint-conditioned, continuous-time Markov chains on a finite state space, with applications to molecular evolution*; [Anderson 1991](https://doi.org/10.1007/978-1-4612-3038-0), *Continuous-Time Markov Chains*


### Independent-Site Factorization of Sequence Jump-Path Measures

`PaperLib.Probability.MarkovProcess.SequencePathFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovProcess/SequencePathFactorization.lean) · 12 public theorems · 3 definitions · 1,427 lines

This module defines the per-site projection maps `siteProjection` and `allSitesProjection` from the single-site sequence jump-path space `SeqJumpPath α n` to single-site CTMC jump paths `CTMCJumpPath α`. For any context-dependent sequence evolution model `M : ContextDependentRates α n`, we prove that the independent-site path density factorizes pointwise across sites on the ordered time simplex, establish the simplex-interleaving measure-preservation theorem pushing forward the restricted sequence reference measure to the product of restricted single-site reference measures, and deduce that under the independent-site endpoint-conditioned path measure `ismSeqPathMeasure`, the per-site jump-path projections are jointly independent with marginals equal to the single-site endpoint-conditioned Markov bridge laws `endpointCondPathMeasure (ismSiteRateMatrix M i)`. All theorems are proved under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.siteProjection`, `ProbabilityTheory.allSitesProjection`, `ProbabilityTheory.measurable_siteProjection`, `ProbabilityTheory.measurable_allSitesProjection`, `ProbabilityTheory.sum_siteProjection_length`: per-site jump-path projections, measurability, and jump-count conservation.
- `ProbabilityTheory.seqJumpPathAdmissible_iff_forall_siteProjection`, `ProbabilityTheory.ismSeqPathDensity_eq_prod`: sitewise admissibility characterization and pointwise factorization of the independent-site path density.
- `ProbabilityTheory.map_allSitesProjection_seqPathRefMeasure_restrict`, `ProbabilityTheory.map_allSitesProjection_ismSeqPathMeasure`, `ProbabilityTheory.integral_prod_siteProjection_ismSeqPathMeasure`: simplex-interleaving pushforward identity, measure-theoretic site independence under `ismSeqPathMeasure`, and product expectation factorization.
- `ProbabilityTheory.map_allSitesProjection_ismSeqPathMeasure_twoSiteBoolModel`: concrete two-site binary witness.

**Literature-linked results**

- *theorem, close match* — Jump-count conservation, sitewise factorization of independent-site path densities, simplex-interleaving reference-measure pushforward, and joint independence of site bridges. (12 declarations; Hobolth & Stone 2009; Jensen & Pedersen 2000)

**Sources**: [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Hobolth & Stone 2009](https://doi.org/10.1214/09-aoas247), *Simulation from endpoint-conditioned, continuous-time Markov chains on a finite state space, with applications to molecular evolution*; [Jensen & Pedersen 2000](https://doi.org/10.1017/s0001867800010053), *Probabilistic models of DNA sequence evolution with context dependent rates of substitution*


### Sequence Jump-Path Space and Endpoint-Conditioned Path Measures

`PaperLib.Probability.MarkovProcess.SequencePathMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovProcess/SequencePathMeasure.lean) · 29 public theorems · 10 definitions · 1,065 lines

Flags: 1 formalization caveat

This module constructs the canonical single-site jump-path space `SeqJumpPath α n` and its Lebesgue–counting reference measure `seqPathRefMeasure α n` for continuous-time Markov chains on finite sequence spaces `Fin n → α`. For context-dependent sequence evolution models (`ContextDependentRates α n`), we define the dependent-site and independent-site path densities and endpoint-conditioned path measures, prove path-integral marginalization to the matrix exponential transition probability, establish strict positivity of all transition probabilities at positive horizon, and prove mutual absolute continuity between dependent-site and independent-site endpoint-conditioned path measures. All theorems are proved under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.SeqJumpPath`, `ProbabilityTheory.seqPathRefMeasure`, `ProbabilityTheory.instSigmaFiniteSeqPathRefMeasure`, `ProbabilityTheory.lintegral_seqPathRefMeasure`, `ProbabilityTheory.integral_seqPathRefMeasure`: sequence jump-path space and reference measure.
- `ProbabilityTheory.seqState`, `ProbabilityTheory.SeqJumpPathAdmissible`, `ProbabilityTheory.hammingDist_le_length_of_seqJumpPathAdmissible`, `ProbabilityTheory.exists_site_eq_of_seqJumpPathAdmissible`, `ProbabilityTheory.toCTMCJumpPath`, `ProbabilityTheory.admissibleSeqPathEquivHammingOne`: sequence state trajectory, path admissibility, Hamming-distance lower bound, and canonical bijection with Hamming-1 CTMC jump paths.
- `ProbabilityTheory.dsmSeqPathDensity`, `ProbabilityTheory.dsmSeqPathDensity_eq_ctmcPathDensity`, `ProbabilityTheory.dsmSeqPathDensity_eq_summation_by_parts`, `ProbabilityTheory.integrable_dsmSeqPathDensity`, `ProbabilityTheory.integral_dsmSeqPathDensity_eq_exp_smul`, `ProbabilityTheory.exp_smul_dsmRateMatrix_pos`, `ProbabilityTheory.ismSeqPathDensity`, `ProbabilityTheory.dsmSeqPathMeasure`, `ProbabilityTheory.ismSeqPathMeasure`, `ProbabilityTheory.isProbabilityMeasure_dsmSeqPathMeasure`, `ProbabilityTheory.isProbabilityMeasure_ismSeqPathMeasure`, `ProbabilityTheory.dsmSeqPathDensity_eq_zero_iff`, `ProbabilityTheory.dsmSeqPathMeasure_ac_ismSeqPathMeasure`, `ProbabilityTheory.ismSeqPathMeasure_ac_dsmSeqPathMeasure`: path densities, marginalization, transition positivity, and mutually absolutely continuous endpoint-conditioned path measures.
- `ProbabilityTheory.exp_smul_dsmRateMatrix_twoSiteBoolModel_pos`, `ProbabilityTheory.isProbabilityMeasure_dsmSeqPathMeasure_twoSiteBoolModel`: concrete two-site binary witness.

**Literature-linked results**

- *theorem, close match* — Path-integral marginalization to the matrix exponential transition probability, strict positivity of finite-horizon transition probabilities, and mutual absolute continuity of dependent- and independent-site bridge laws. (29 declarations; Hobolth & Stone 2009; Jensen & Pedersen 2000; Anderson 1991)

**Sources**: [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Hobolth & Stone 2009](https://doi.org/10.1214/09-aoas247), *Simulation from endpoint-conditioned, continuous-time Markov chains on a finite state space, with applications to molecular evolution*; [Jensen & Pedersen 2000](https://doi.org/10.1017/s0001867800010053), *Probabilistic models of DNA sequence evolution with context dependent rates of substitution*; [Anderson 1991](https://doi.org/10.1007/978-1-4612-3038-0), *Continuous-Time Markov Chains*


### Perron–Frobenius Simplicity, Mercer Heat Trace, and Eigenvalue Asymptotics

`PaperLib.Probability.MarkovProcess.SpectralHeatTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovProcess/SpectralHeatTrace.lean) · 13 public theorems · 0 definitions · 697 lines

Perron–Frobenius strict sign constancy, simplicity, uniform $L^\infty$ boundedness, and uniform local lower bounds for ground states of strictly positive integral kernels, Mercer's diagonal heat-trace identity $\int_E p(t, x, x)\,\mathrm{d}\mu(x) = \sum_{n=0}^\infty e^{-\lambda_n t}$, and elementary two-sided Cheng–Li / Metafune–Spina eigenvalue asymptotics relating small-time heat-trace asymptotics $t^{-\gamma}$ to power-law eigenvalue growth $(n + 1)^{1 / \gamma}$.

**Main declarations**

- `ProbabilityTheory.groundState_pos_or_neg_of_pos_kernel`, `ProbabilityTheory.abs_groundState_eigenfunction_of_pos_kernel`, `ProbabilityTheory.groundState_simple_of_pos_kernel`, `ProbabilityTheory.abs_groundState_le_of_kernel_l2_bound`, `ProbabilityTheory.exists_pos_lower_bound_groundState_on`.
- `ProbabilityTheory.integral_diag_heatKernel_eq_tsum_exp`, `ProbabilityTheory.eigenvalue_lower_bound_of_heatTrace_le`, `ProbabilityTheory.eigenvalue_asymptotics_of_heatTrace_bounds`, `ProbabilityTheory.eigenvalue_asymptotics_of_diag_heatKernel_bounds`, `ProbabilityTheory.heatTrace_asymptotics_of_eigenvalue_bounds`.
- `ProbabilityTheory.exists_groundState_bool_witness`, `ProbabilityTheory.exists_heatTrace_asymptotics_rpow_witness`, `ProbabilityTheory.not_summable_heatTrace_const_eigenvalues`.

**Literature-linked results**

- *theorem, close match* — Perron-Frobenius ground-state sign constancy and simplicity for positive integral kernels, Mercer's diagonal heat-trace identity, and two-sided heat-trace and eigenvalue power-law asymptotics. (13 declarations; Davies 1989; Mercer 1909; Cheng & Li 1981)

**Sources**: [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*; [Mercer 1909](https://doi.org/10.1098/rsta.1909.0016), *Functions of positive and negative type, and their connection with the theory of integral equations*; [Cheng & Li 1981](https://doi.org/10.1007/bf02566216), *Heat kernel estimates and lower bound of eigenvalues*


### Spectral Heat Kernels on Round Spheres, Ultraspherical Profile, and Heat Equation

`PaperLib.Probability.MarkovProcess.SphericalHeatKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovProcess/SphericalHeatKernel.lean) · 25 public theorems · 4 definitions · 1,139 lines

Flags: 2 formalization caveats

Standard Lean axioms spectral heat-kernel theory on the unit round sphere `S^d = Metric.sphere (0 : EuclideanSpace ℝ (Fin (d + 1))) 1` (`d : ℕ`), equipped with Laplace–Beltrami operator `Δ_{S^d}`, Riemannian surface measure `volume.toSphere`, total area `TauCeti.roundSphereVolume d`, and uniform probability measure `uniformSphereMeasure`:

1. **Definitions and spectral summability**: `PaperLib.ProbabilityTheory.sphericalHeatKernel`, `PaperLib.ProbabilityTheory.radialHeatProfile`, `PaperLib.ProbabilityTheory.sphericalHeatSemigroup`, and `PaperLib.ProbabilityTheory.sphericalHeatMeasure`, with uniform Weierstrass convergence, joint continuity on `(0, ∞) × S^d × S^d`, symmetry, `O(d + 1)`-invariance, and two-point inner-product invariance.
2. **Spectral reproduction, unit mass, and Chapman–Kolmogorov semigroup**: for `Y ∈ sphericalHarmonicSubmodule (Fin (d + 1)) k`, `∫ y, P^{(d)}_t(x, y) Y(y) dvol = exp(-λ_{d, k} t) Y(x)`, unit integral `1`, and `∫ z, P^{(d)}_s(x, z) P^{(d)}_t(z, y) dvol = P^{(d)}_{s+t}(x, y)`.
3. **Entire ultraspherical radial representation and classical heat equation (`1 ≤ d`)**: `P^{(d)}_t(x, y) = radialHeatProfile d t ⟪x, y⟫`, where `radialHeatProfile d t` extends to an entire real-analytic function on `ℝ`, satisfies the exact dimension-shift derivative identity `deriv (radialHeatProfile d t) s = 2π exp(-d t) radialHeatProfile (d + 2) t s`, gives `ContMDiff (𝓡 d) 𝓘(ℝ) ⊤ (sphericalHeatKernel d t x)`, and solves `∂_t P^{(d)}_t(x, y) = Δ_{S^d, y} P^{(d)}_t(x, y)` everywhere on `(0, ∞) × S^d × S^d`.

**Main definitions**

- `PaperLib.ProbabilityTheory.sphericalHeatKernel`, `PaperLib.ProbabilityTheory.radialHeatProfile`, `PaperLib.ProbabilityTheory.sphericalHeatSemigroup`, `PaperLib.ProbabilityTheory.sphericalHeatMeasure`.

**Main results**

- `PaperLib.ProbabilityTheory.summable_sphericalHeatKernel_series`, `PaperLib.ProbabilityTheory.continuousOn_sphericalHeatKernel`, `PaperLib.ProbabilityTheory.sphericalHeatKernel_symm`, `PaperLib.ProbabilityTheory.sphericalHeatKernel_unitSphereEquiv`, `PaperLib.ProbabilityTheory.sphericalHeatKernel_eq_of_inner_eq`.
- `PaperLib.ProbabilityTheory.integral_sphericalHeatKernel_mul_harmonic`, `PaperLib.ProbabilityTheory.integral_sphericalHeatKernel`, `PaperLib.ProbabilityTheory.chapmanKolmogorov_sphericalHeatKernel`.
- `PaperLib.ProbabilityTheory.sphericalHeatKernel_eq_radialHeatProfile`, `PaperLib.ProbabilityTheory.analyticOnNhd_radialHeatProfile`, `PaperLib.ProbabilityTheory.hasDerivAt_radialHeatProfile`, `PaperLib.ProbabilityTheory.contMDiff_sphericalHeatKernel`, `PaperLib.ProbabilityTheory.hasDerivAt_sphericalHeatKernel_time`, `PaperLib.ProbabilityTheory.laplaceBeltrami_sphericalHeatKernel`, `PaperLib.ProbabilityTheory.hasDerivAt_sphericalHeatKernel_eq_laplaceBeltrami`.

**Literature-linked results**

- *theorem, close match* — Establishes uniform spectral series convergence, orthogonal invariance, Chapman–Kolmogorov semigroup reproduction, zonal radial representation, and the classical heat equation for the spherical heat kernel. (25 declarations; Andrews, Askey & Roy 1999; Coulibaly-Pasquier & Miclo 2021)

**Sources**: [Chavel 1984](https://doi.org/10.1016/s0079-8169(08)x6051-9), *Eigenvalues in Riemannian Geometry*; [Hsu 2002](https://doi.org/10.1090/gsm/038), *Stochastic Analysis on Manifolds*; [Stein & Weiss 1972](https://doi.org/10.1515/9781400883899), *Introduction to Fourier Analysis on Euclidean Spaces*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Coulibaly-Pasquier & Miclo 2021](https://doi.org/10.24033/msmf.479), *On the evolution by duality of domains on manifolds*


### Parabolic Positivity, Radial Monotonicity, Semigroup Limit, and Antipodal Separation

`PaperLib.Probability.MarkovProcess.SphericalHeatPositivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovProcess/SphericalHeatPositivity.lean) · 10 public theorems · 0 definitions · 756 lines

Standard Lean axioms positivity, semigroup convergence, geodesic radial monotonicity, strict antipodal positivity, and exact antipodal separation discrepancy for `PaperLib.ProbabilityTheory.sphericalHeatKernel` and `PaperLib.ProbabilityTheory.radialHeatProfile` (`d : ℕ`):

1. **Parabolic minimum principle**: finite spherical-harmonic heat sums nonnegative at `t = 0` remain nonnegative for all `t ≥ 0` (`PaperLib.ProbabilityTheory.nonneg_harmonicHeatSum`).
2. **Everywhere nonnegativity and explicit `d = 0` evaluation**: `0 ≤ P^{(d)}_t(x, y)` everywhere (`PaperLib.ProbabilityTheory.sphericalHeatKernel_nonneg`), unit-mass probability measure (`PaperLib.ProbabilityTheory.isProbabilityMeasure_sphericalHeatMeasure`), uniform `C(S^d, ℝ)` semigroup convergence `T_t φ → φ` as `t → 0⁺` (`PaperLib.ProbabilityTheory.tendsto_sphericalHeatSemigroup`), and `P^{(0)}_t(x, -x) = 0` (`PaperLib.ProbabilityTheory.sphericalHeatKernel_zero_dim_eq`, `PaperLib.ProbabilityTheory.sphericalHeatKernel_zero_dim_antipode`).
3. **Geodesic radial monotonicity and strict antipodal positivity (`1 ≤ d`)**: `s ↦ f_{d, t}(s)` is nondecreasing on `[-1, 1]` (`PaperLib.ProbabilityTheory.monotoneOn_radialHeatProfile`), minimizing `P^{(d)}_t(x, ·)` at the antipode `-x` (`PaperLib.ProbabilityTheory.sphericalHeatKernel_antipode_le`) with strictly positive minimum `0 < P^{(d)}_t(x, -x)` (`PaperLib.ProbabilityTheory.sphericalHeatKernel_antipode_pos`).
4. **Exact antipodal separation discrepancy (`1 ≤ d`)**: `s(P^{(d)}_t(x, ·) vol, μ_{S^d}) = 1 - |S^d| P^{(d)}_t(x, -x)` (`PaperLib.ProbabilityTheory.separationDiscrepancy_sphericalHeatMeasure`).

**Main results**

- `PaperLib.ProbabilityTheory.nonneg_harmonicHeatSum`.
- `PaperLib.ProbabilityTheory.sphericalHeatKernel_zero_dim_eq`, `PaperLib.ProbabilityTheory.sphericalHeatKernel_zero_dim_antipode`, `PaperLib.ProbabilityTheory.sphericalHeatKernel_nonneg`, `PaperLib.ProbabilityTheory.isProbabilityMeasure_sphericalHeatMeasure`, `PaperLib.ProbabilityTheory.tendsto_sphericalHeatSemigroup`.
- `PaperLib.ProbabilityTheory.monotoneOn_radialHeatProfile`, `PaperLib.ProbabilityTheory.sphericalHeatKernel_antipode_le`, `PaperLib.ProbabilityTheory.sphericalHeatKernel_antipode_pos`, `PaperLib.ProbabilityTheory.separationDiscrepancy_sphericalHeatMeasure`.

**Literature-linked results**

- *theorem, close match* — Proves parabolic positivity, radial monotonicity along geodesics, strict antipodal positivity, ergodic convergence to uniform measure, and the antipodal evaluation of separation discrepancy for the spherical heat kernel. (10 declarations; Coulibaly-Pasquier & Miclo 2021; Arnaudon, Coulibaly-Pasquier & Miclo 2024)

**Sources**: [Chavel 1984](https://doi.org/10.1016/s0079-8169(08)x6051-9), *Eigenvalues in Riemannian Geometry*; [Hsu 2002](https://doi.org/10.1090/gsm/038), *Stochastic Analysis on Manifolds*; [Coulibaly-Pasquier & Miclo 2021](https://doi.org/10.24033/msmf.479), *On the evolution by duality of domains on manifolds*; [Arnaudon, Coulibaly-Pasquier & Miclo 2024](https://doi.org/10.5802/jep.258), *Couplings of Brownian motions with set-valued dual processes on Riemannian manifolds*


### Spherical Harmonics Eigenvalues, Two-Point Transitivity, and Ultraspherical Radial Polynomials

`PaperLib.Probability.MarkovProcess.SphericalUltraspherical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovProcess/SphericalUltraspherical.lean) · 27 public theorems · 4 definitions · 1,021 lines

Standard Lean axioms spectral and polynomial infrastructure for the heat kernel on the `d`-sphere `S^d = Metric.sphere (0 : EuclideanSpace ℝ (Fin (d + 1))) 1` (`d : ℕ`):

1. **Eigenvalues and dimension bounds**: `PaperLib.ProbabilityTheory.sphericalEigenvalue d k := k * (k + d - 1)`, with nonnegativity, positivity for `1 ≤ d, 1 ≤ k`, quadratic lower bound `k² / 2 ≤ λ_{d, k}` (`2 ≤ k`), shift identity `λ_{d, k + 1} = λ_{d + 2, k} + d`, `d = 0` harmonic vanishing for `2 ≤ k`, and general harmonic dimension bounds `dim Y_k(S^d) ≤ (d + k).choose d ≤ (k + 1)^d`.
2. **Two-point orthogonal transitivity**: any pairs `(x₁, y₁)` and `(x₂, y₂)` on a unit sphere with `⟪x₁, y₁⟫ = ⟪x₂, y₂⟫` are conjugate under a single ambient linear isometry (`PaperLib.ProbabilityTheory.exists_linearIsometryEquiv_sphere_eq_of_inner_eq`).
3. **Normalized ultraspherical radial polynomials**: `PaperLib.ProbabilityTheory.sphericalZonalCoeff` and `PaperLib.ProbabilityTheory.sphericalZonalPoly`, satisfying the ultraspherical ODE `(1 - s²) p_{d, k}''(s) - d s p_{d, k}'(s) = -λ_{d, k} p_{d, k}(s)`, the coefficient growth bound `|a_{d, k, j}| ≤ (dim Y_k(S^d)) * 2 ^ (4k + d)`, the exact derivative-shift identity `p'_{d, k + 1} = (d + 1) * p_{d + 2, k}`, and the zonal harmonic identification `Z_k(y, x) = p_{d, k}(⟪x, y⟫)` for all `1 ≤ d`.

**Main definitions**

- `PaperLib.ProbabilityTheory.sphericalEigenvalue`, `PaperLib.ProbabilityTheory.sphericalZonalCoeff`, `PaperLib.ProbabilityTheory.sphericalZonalPoly`.

**Main results**

- `PaperLib.ProbabilityTheory.sphericalEigenvalue_def`, `PaperLib.ProbabilityTheory.sphericalEigenvalue_nonneg`, `PaperLib.ProbabilityTheory.sphericalEigenvalue_pos`, `PaperLib.ProbabilityTheory.sphericalEigenvalue_ge_half_sq`, `PaperLib.ProbabilityTheory.sphericalEigenvalue_add_two`.
- `PaperLib.ProbabilityTheory.finrank_harmonicSubmodule_fin_one`, `PaperLib.ProbabilityTheory.finrank_harmonicSubmodule_le_choose`, `PaperLib.ProbabilityTheory.finrank_harmonicSubmodule_le_pow`, `PaperLib.ProbabilityTheory.zonalHarmonic_fin_one_eq_zero`.
- `PaperLib.ProbabilityTheory.exists_linearIsometryEquiv_sphere_eq_of_inner_eq`.
- `PaperLib.ProbabilityTheory.sphericalZonalPoly_ode`, `PaperLib.ProbabilityTheory.abs_sphericalZonalCoeff_le`, `PaperLib.ProbabilityTheory.derivative_sphericalZonalPoly_succ`, `PaperLib.ProbabilityTheory.zonalHarmonic_eq_eval_sphericalZonalPoly`.

**Literature-linked results**

- *theorem, close match* — Establishes harmonic-space dimension bounds, two-point orthogonal transitivity on spheres, ultraspherical differential equations and derivative shift recurrences, and identification of zonal spherical harmonics with ultraspherical polynomials. (27 declarations; Andrews, Askey & Roy 1999)

**Sources**: [Stein & Weiss 1972](https://doi.org/10.1515/9781400883899), *Introduction to Fourier Analysis on Euclidean Spaces*; [Chavel 1984](https://doi.org/10.1016/s0079-8169(08)x6051-9), *Eigenvalues in Riemannian Geometry*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*


### Bielecki Contraction, Strong Feller Regularity, and Stopped FKPP Dynamic Programming

`PaperLib.Probability.MarkovProcess.StoppedFeynmanKac` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovProcess/StoppedFeynmanKac.lean) · 24 public theorems · 0 definitions · 887 lines

Building on `PaperLib.Probability.MarkovProcess.FeynmanKac` and `PaperLib.Probability.MarkovProcess.PathStopping`, this module establishes global existence, uniqueness, bounds, spatial regularity, projection intertwining, and stopping-time dynamic programming for generalized Fisher–Kolmogorov–Petrovskii–Piskunov (FKPP) solutions driven by continuous-path Markov families. All results are proved unconditionally under standard Lean axioms.

**Main results**

- `PaperLib.ProbabilityTheory.existsUnique_isFKPPDuhamelSolution`, `PaperLib.ProbabilityTheory.existsUnique_isFKPPGeneralizedSolution`, `PaperLib.ProbabilityTheory.isFKPPGeneralizedSolution_fkppGeneralizedSolution`, `PaperLib.ProbabilityTheory.eq_fkppGeneralizedSolution_of_isFKPPGeneralizedSolution`, `PaperLib.ProbabilityTheory.isFKPPDuhamelSolution_fkppGeneralizedSolution`, `PaperLib.ProbabilityTheory.measurable_fkppGeneralizedSolution`, `PaperLib.ProbabilityTheory.fkppGeneralizedSolution_nonneg`, `PaperLib.ProbabilityTheory.fkppGeneralizedSolution_le_one`, `PaperLib.ProbabilityTheory.fkppGeneralizedSolution_mem_Icc`, `PaperLib.ProbabilityTheory.fkppGeneralizedSolution_eq_fkppFeynmanKacOp`, `PaperLib.ProbabilityTheory.fkppGeneralizedSolution_eq_fkppDuhamelOp`, `PaperLib.ProbabilityTheory.fkppGeneralizedSolution_le_exp_mul_integral`, `PaperLib.ProbabilityTheory.exists_isFKPPGeneralizedSolution_real`, `PaperLib.ProbabilityTheory.exists_isFKPPDuhamelSolution_real`.
- `PaperLib.ProbabilityTheory.continuous_fkppGeneralizedSolution`.
- `PaperLib.ProbabilityTheory.fkppFeynmanKacOp_comp_proj`, `PaperLib.ProbabilityTheory.fkppGeneralizedSolution_comp_proj`, `PaperLib.ProbabilityTheory.fkppGeneralizedSolution_eq_of_proj`.
- `PaperLib.ProbabilityTheory.IsFKPPGeneralizedSolution.integrable_stopped_payoff`, `PaperLib.ProbabilityTheory.integrable_fkppGeneralizedSolution_stopped`, `PaperLib.ProbabilityTheory.IsFKPPGeneralizedSolution.eq_stopped_integral`, `PaperLib.ProbabilityTheory.IsFKPPGeneralizedSolution.eq_intermediate_integral`, `PaperLib.ProbabilityTheory.fkppGeneralizedSolution_eq_stopped_integral`, `PaperLib.ProbabilityTheory.fkppGeneralizedSolution_eq_intermediate_integral`.

**Literature-linked results**

- *theorem, close match* — Bielecki-weighted Banach contraction existence and uniqueness for generalized FKPP solutions, positive-time strong Feller spatial continuity, projection intertwining, and stopped dynamic programming. (24 declarations; McKean 1975; Stroock & Varadhan 1997)

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Ethier & Kurtz 1986](https://doi.org/10.1002/9780470316658), *Markov Processes*; [McKean 1975](https://doi.org/10.1002/cpa.3160280302), *Application of Brownian motion to the equation of Kolmogorov-Petrovskii-Piskunov*; [Stroock & Varadhan 1997](https://doi.org/10.1007/3-540-28999-2), *Multidimensional Diffusion Processes*


### Strong Feller Continuity and Doob's Uniqueness Theorem

`PaperLib.Probability.MarkovProcess.StrongFellerUniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovProcess/StrongFellerUniqueness.lean) · 9 public theorems · 1 definitions · 569 lines

This module formalizes strong Feller continuity for finite transition kernels on topological measurable spaces, its relationship with weak Feller continuity and kernel composition, and Doob's theorem on the uniqueness of invariant probability measures for strong Feller, open-set irreducible Markov kernels and continuous-time Markov semigroups:

1. **Strong Feller transition kernels** (`ProbabilityTheory.IsStrongFellerKernel`): finite transition kernels $Q : \mathrm{Kernel}\, X\, Y$ mapping every bounded measurable observable $f : Y \to \mathbb{R}$ to a continuous expectation function $x \mapsto \int_Y f(y)\,Q(x, dy)$, with `_def` and `_iff` characterizations, integrability, continuity of `measureReal`, weak Feller implication, constant-kernel and discrete-domain criteria, and composition / positive-power closure.
2. **Doob's uniqueness theorem (discrete and continuous time)**: every strong Feller, open-set irreducible Markov kernel `Q` on a topological measurable space with `[OpensMeasurableSpace S]` admits at most one invariant probability measure via `IsStrongFellerKernel.invariant_eq_of_isOpenSetIrreducible`, proved using lattice meet invariance, mutual singularity of residual parts, and contradiction on open sublevel sets; together with continuous-time semigroup corollaries (`IsMarkovSemigroup.invariant_eq_of_isStrongFellerKernel` and `_at`).
3. **Examples and counterexamples**: discrete- and continuous-time examples on `Bool`, separation of strong Feller from weak Feller via `Kernel.id : Kernel ℝ ℝ`, and a counterexample via `Kernel.id : Kernel Bool Bool` showing that open-set irreducibility cannot be dropped.

**Main declarations**

- `ProbabilityTheory.IsStrongFellerKernel`, `ProbabilityTheory.isStrongFellerKernel_def`, `ProbabilityTheory.isStrongFellerKernel_iff`, `ProbabilityTheory.IsStrongFellerKernel.isFiniteKernel`, `ProbabilityTheory.IsStrongFellerKernel.integrable`, `ProbabilityTheory.IsStrongFellerKernel.continuous_integral`, `ProbabilityTheory.IsStrongFellerKernel.isWeakFellerKernel`, `ProbabilityTheory.IsStrongFellerKernel.continuous_measureReal_apply`, `ProbabilityTheory.isStrongFellerKernel_const`, `ProbabilityTheory.isStrongFellerKernel_of_discreteTopology`, `ProbabilityTheory.isStrongFellerKernel_comp_of_isFiniteKernel`, `ProbabilityTheory.isStrongFellerKernel_comp`, `ProbabilityTheory.isStrongFellerKernel_comp_of_isWeakFellerKernel`, `ProbabilityTheory.IsStrongFellerKernel.pow_succ`: strong Feller continuity predicate and API.
- `ProbabilityTheory.IsStrongFellerKernel.invariant_eq_of_isOpenSetIrreducible`: Doob's uniqueness theorem for strong Feller, open-set irreducible Markov kernels.
- `ProbabilityTheory.IsMarkovSemigroup.invariant_eq_of_isStrongFellerKernel`, `ProbabilityTheory.IsMarkovSemigroup.invariant_eq_of_isStrongFellerKernel_at`: continuous-time Markov semigroup corollaries.
- `ProbabilityTheory.exists_isStrongFellerKernel_isOpenSetIrreducible_bool`, `ProbabilityTheory.exists_isMarkovSemigroup_isStrongFellerKernel_bool`, `ProbabilityTheory.not_isStrongFellerKernel_id_real`, `ProbabilityTheory.exists_isWeakFellerKernel_not_isStrongFellerKernel`, `ProbabilityTheory.exists_isStrongFellerKernel_not_unique_invariant_bool`: examples, separation from weak Feller, and sharpness of open-set irreducibility.

**Literature-linked results**

- *theorem, exact match* — Weak Feller and composition closure properties of strong Feller kernels and Doob's theorem on uniqueness of invariant probability measures under open-set irreducibility. (23 declarations; Da Prato & Zabczyk 1996; Doob 1948)

**Sources**: [Meyn & Tweedie 1993](https://doi.org/10.1007/978-1-4471-3267-7), *Markov Chains and Stochastic Stability*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Da Prato & Zabczyk 1996](https://doi.org/10.1017/cbo9780511662829), *Ergodicity for Infinite Dimensional Systems*; [Doob 1948](https://doi.org/10.1090/s0002-9947-1948-0025097-6), *Asymptotic properties of Markoff transition probabilities*


### Diaconis–Fill Strong Stationary Times, Kernel Intertwining, and Sharpness Criteria

`PaperLib.Probability.MarkovProcess.StrongStationaryTime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovProcess/StrongStationaryTime.lean) · 24 public theorems · 4 definitions · 728 lines

This module develops Diaconis–Fill strong stationary times (in both inclusive $\{\tau \le t\}$ and strict $\{\tau < t\}$ forms) and sharp strong stationary times for general stochastic processes $X : T \to \Omega \to E$ over a preordered or linearly ordered time index $T$, establishes the Diaconis–Fill tail upper bounds on `ProbabilityTheory.separationDiscrepancy` and Markov-kernel / dual-process intertwining upper bounds, proves discrete atomic halting-state and continuous first-countable support-avoidance / metric-ball sharpness criteria, and exhibits nontrivial positive and negative witnesses.

**Main declarations**

- `ProbabilityTheory.IsStrongStationaryTime`, `ProbabilityTheory.IsStrictStrongStationaryTime`, `ProbabilityTheory.IsSharpStrongStationaryTime`, `ProbabilityTheory.IsSharpStrictStrongStationaryTime`: inclusive ($\{\tau \le t\}$) and strict ($\{\tau < t\}$) Diaconis–Fill strong stationary times and sharp strong stationary times, with `@[simp, grind =]` `_iff` characterizations.
- `ProbabilityTheory.separationDiscrepancy_le_of_isStrongStationaryTime`, `ProbabilityTheory.separationDiscrepancy_le_of_isStrictStrongStationaryTime`, `ProbabilityTheory.separationDiscrepancy_le_prob_gt_of_isStrongStationaryTime`, `ProbabilityTheory.separationDiscrepancy_le_prob_ge_of_isStrictStrongStationaryTime`, `ProbabilityTheory.separationDiscrepancy_bind_le_of_eq_on_event`, `ProbabilityTheory.separationDiscrepancy_map_le_of_bind_eq_on_lt`: inclusive and strict Diaconis–Fill tail bounds and Markov-kernel intertwining upper bounds.
- `ProbabilityTheory.isSharpStrongStationaryTime_of_atom_avoidance`, `ProbabilityTheory.separationDiscrepancy_eq_prob_ge_of_atom_avoidance`, `ProbabilityTheory.separationDiscrepancy_bind_eq_of_shrinking_events`, `ProbabilityTheory.separationDiscrepancy_bind_eq_of_notMem_support`, `ProbabilityTheory.separationDiscrepancy_bind_eq_of_ball_null`, `ProbabilityTheory.isSharpStrictStrongStationaryTime_of_ball_null`: atomic halting-state, asymptotic rare-event, first-countable support-avoidance, and metric shrinking-ball sharpness criteria.
- `ProbabilityTheory.isSharpStrongStationaryTime_const_bot`, `ProbabilityTheory.not_isStrongStationaryTime_dirac_of_ne`, `ProbabilityTheory.not_isStrictStrongStationaryTime_dirac_of_ne`, `ProbabilityTheory.isSharpStrictStrongStationaryTime_bool_step`: nontrivial positive and negative witnesses on general measurable spaces and `Bool`.

**Literature-linked results**

- *theorem, close match* — Diaconis-Fill tail bounds on separation discrepancy, kernel intertwining upper bounds, and atomic halting-state and metric-ball support-avoidance sharpness criteria. (24 declarations; Aldous & Diaconis 1986; Aldous & Diaconis 1987; Levin, Peres & Wilmer 2008)

**Sources**: [Häggström 2002](https://doi.org/10.1017/cbo9780511613586), *Finite Markov Chains and Algorithmic Applications*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Aldous & Diaconis 1986](https://doi.org/10.1080/00029890.1986.11971821), *Shuffling Cards and Stopping Times*; [Aldous & Diaconis 1987](https://doi.org/10.1016/0196-8858(87)90006-6), *Strong uniform times and finite random walks*; [Levin, Peres & Wilmer 2008](https://doi.org/10.1090/mbk/058), *Markov Chains and Mixing Times*


### Subgeometric Polynomial $f$-Variation Ergodicity for Markov Kernels and Semigroups

`PaperLib.Probability.MarkovProcess.SubgeometricErgodicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovProcess/SubgeometricErgodicity.lean) · 4 public theorems · 4 definitions · 1,479 lines

Standard Lean axioms formalization of quantitative polynomial $f$-variation convergence for discrete-time Markov kernels and continuous-time Markov semigroups satisfying a polynomial subgeometric Foster–Lyapunov drift condition and small-set Doeblin minorization:

1. **Time-shifted concave coupling and two-point polynomial decay** (`PaperLib.Probability.efVariationDist_pow_le_of_subgeometric_drift`): using an explicit Doeblin-coupled Markov kernel on `S × S` and the concave time-shifted Lyapunov family $r \mapsto (r^{1 - \alpha} + \delta n)^{1 / (1 - \alpha)}$, proves $\bar{d}_{W^\eta}(\kappa^n(x, \cdot), \kappa^n(y, \cdot)) \le C (1 + W(x) + W(y)) (n + 1)^{-(1 - \eta) / (1 - \alpha)}$ for every $\eta \in [0, 1)$.
2. **Discrete-time stationary polynomial $f$-variation ergodicity** (`PaperLib.Probability.efVariationDist_pow_invariant_le_of_subgeometric_drift`): combining the Foster–Lyapunov invariant moment bound $\int W^\alpha \,\mathrm{d}\pi \le B_1/c_1$ with tail truncation at $u = (n + 1)^{1 / (1 - \alpha)}$ yields $\bar{d}_{W^\eta}(\kappa^n(x, \cdot), \pi) \le C W(x) (n + 1)^{-(\alpha - \eta) / (1 - \alpha)}$ for every $\eta \in [0, \alpha)$.
3. **Continuous-time Markov semigroup lifting** (`PaperLib.Probability.efVariationDist_semigroup_invariant_le_of_subgeometric_drift`): lifts discrete-time polynomial $f$-variation ergodicity along the unit-step skeleton `P 1` under short-time Lyapunov growth control on `[0, 1]` to all $t \ge 0$.

**Main results**

- `PaperLib.Probability.isMarkovKernel_pow`
- `PaperLib.Probability.efVariationDist_pow_le_of_subgeometric_drift`
- `PaperLib.Probability.efVariationDist_pow_invariant_le_of_subgeometric_drift`
- `PaperLib.Probability.efVariationDist_semigroup_invariant_le_of_subgeometric_drift`

**Literature-linked results**

- *theorem, close match* — Discrete-time two-point coupling decay, discrete-time stationary polynomial f-variation ergodicity, and continuous-time Markov semigroup subgeometric polynomial ergodicity under polynomial Foster-Lyapunov drift and small-set Doeblin minorization. (3 declarations; Douc, Fort & Guillin 2008; Fort & Roberts 2005)

**Sources**: [Meyn & Tweedie 1993](https://doi.org/10.1007/978-1-4471-3267-7), *Markov Chains and Stochastic Stability*; [Hairer & Mattingly 2011](https://doi.org/10.1007/978-3-0348-0021-1_7), *Yet Another Look at Harris' Ergodic Theorem for Markov Chains*; [Douc, Fort & Guillin 2008](https://doi.org/10.1016/j.spa.2008.03.007), *Subgeometric rates of convergence of f-ergodic strong Markov processes*; [Fort & Roberts 2005](https://doi.org/10.1214/105051605000000115), *Subgeometric ergodicity of strong Markov processes*


### Orlicz Dual Norms, Time-Changed Super-Poincaré Inequalities, and Energy-Sublevel Compactness

`PaperLib.Probability.MarkovProcess.SuperPoincare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovProcess/SuperPoincare.lean) · 79 public theorems · 10 definitions · 1,476 lines

Flags: 5 formalization caveats

Reusable Layer 3 infrastructure for Orlicz dual (Amemiya) norms, time-changed Dirichlet forms, global/local super-Poincaré inequalities, generalized inverses with Wang's ultracontractivity integral criterion and $L^1 \to L^2$ ultracontractivity, and compactness/obstruction criteria for $L^2(\mu)$ energy sublevels and operators.

**Main declarations**

- `MeasureTheory`: `youngOfReal`, `isYoungFunction_youngOfReal`, `eOrliczDualNorm`, `orliczDualNorm`, `eOrliczDualNorm_eq_zero_iff`, factor-1 Orlicz–Hölder (`lintegral_enorm_mul_le_eLuxemburgNorm_mul_eOrliczDualNorm`, `integral_abs_mul_le_luxemburg_mul_orliczDualNorm`), `eOrliczDualNorm_le_two_mul_eLuxemburgNorm_youngComplement`, and factor-1 sharpness (`not_factor_one_luxemburg_holder_powerYoung_two`).
- `ProbabilityTheory`: `timeChangedMeasure`, `integral_timeChangedGenerator_mul_eq_neg_form`, `SatisfiesSuperPoincare`, `SatisfiesLocalSuperPoincare`, time-change transfer theorems (`integral_sq_timeChangedMeasure_le_of_orlicz`, `integral_sq_timeChangedMeasure_le_of_orlicz_luxemburg`, `satisfiesSuperPoincare_timeChanged_of_orlicz`, `satisfiesSuperPoincare_timeChangedMeasure_of_orlicz_luxemburg`, `satisfiesSuperPoincare_timeChanged_of_hardy`), `genMonoInv`, `genAntiInv`, `SatisfiesUltracontractivityIntegral` (comparison, power-law, stretched-exponential, `q = 1` sharpness, and `exists_ultracontractive_l1_to_l2_of_superPoincare`), and energy-sublevel / `IsCompactOperator` compactness and obstruction criteria (`totallyBounded_energySublevel_of_satisfiesSuperPoincare`, `isCompactOperator_of_mapsTo_energySublevel`, `isCompactOperator_of_satisfiesSuperPoincare`, `not_satisfiesSuperPoincare_of_scaling_family`, `not_totallyBounded_energySublevel_of_orthogonal`, `not_isCompactOperator_of_orthogonal_dissipation`, `not_isCompactOperator_semigroup_of_disjoint`).

**Literature-linked results**

- *theorem, close match* — Factor-1 Orlicz-Holder inequality, time-change transfer for super-Poincare inequalities, L1-to-L2 ultracontractivity under Wang's integral criterion, and compactness of energy sublevels. (79 declarations; Wang 2000; Cattiaux, Guillin, Wang & Wu 2009; Davies 1989)

**Sources**: [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Wang 2000](https://doi.org/10.1006/jfan.1999.3516), *Functional Inequalities for Empty Essential Spectrum*; [Cattiaux, Guillin, Wang & Wu 2009](https://doi.org/10.1016/j.jfa.2009.01.003), *Lyapunov conditions for Super Poincaré inequalities*; [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*


### Excessive Functions, Excessive Measures, and Transition Duality

`PaperLib.Probability.MarkovProcess.TransitionDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovProcess/TransitionDuality.lean) · 27 public theorems · 4 definitions · 547 lines

This module develops semigroup potential theory and time-reversal duality for continuous-time Markov chains governed by a sub-conservative `Q`-matrix `Q : QMatrix S` on a countable discrete state space `S`:

1. **`Q`-excessive and `Q`-harmonic functions**: `ProbabilityTheory.QMatrix.IsExcessiveFn` and `ProbabilityTheory.QMatrix.IsHarmonicFn`, including closure under nonnegative linear combinations, pointwise infima, `Filter.liminf`, and the resolvent columns `x ↦ Q.resolventENN x z`.
2. **`Q`-excessive and stationary measures**: `ProbabilityTheory.QMatrix.IsExcessiveMeasure` and `ProbabilityTheory.QMatrix.IsCTMCStationaryMeasure`, including closure under nonnegative linear combinations, `Filter.liminf`, and the resolvent rows `y ↦ Q.resolventENN x y`.
3. **Time-reversal duality (`Q.dual`)**: using forward and backward Volterra minimality, we prove the sub-duality inequality `ENNReal.ofReal (π x) * Q.transProbENN t x y ≤ ENNReal.ofReal (π y) * Q̂.transProbENN t y x` for every strictly positive `Q`-subinvariant weight `π`, deduce that `x ↦ ENNReal.ofReal (π x)` is a `Q`-excessive measure, and establish exact transition and resolvent duality `π x * P_t(x, y) = π y * P̂_t(y, x)` and `π x * G(x, y) = π y * Ĝ(y, x)` when `(Q̂)̂ = Q`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsExcessiveFn`, `IsHarmonicFn`, `isExcessiveFn_resolvent_col`, `IsExcessiveMeasure`, `IsCTMCStationaryMeasure`, `isExcessiveMeasure_resolvent_row`, `transProbENN_dual_le`, `isExcessiveMeasure_of_subinvariant`, `transProbENN_dual`, `transProb_dual`, `resolventENN_dual_le`, `resolventENN_dual`, `resolvent_dual`

**Literature-linked results**

- *theorem, close match* — Closure properties and resolvent examples of excessive functions and measures, sub-duality under subinvariant weights, and exact transition and resolvent time-reversal duality. (27 declarations; Norris 1997; Anderson 1991; Jansen & Kurtz 2014)

**Sources**: [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*; [Anderson 1991](https://doi.org/10.1007/978-1-4612-3038-0), *Continuous-Time Markov Chains*; [Jansen & Kurtz 2014](https://doi.org/10.1214/12-ps206), *On the notion(s) of duality for Markov processes*


### Two-Parameter Markov Semigroups, Evolution Systems of Measures, and Weak Convergence

`PaperLib.Probability.MarkovProcess.TwoParameterSemigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovProcess/TwoParameterSemigroup.lean) · 50 public theorems · 5 definitions · 812 lines

This module develops the general theory of inhomogeneous (two-parameter) Markov transition semigroups and evolution systems of measures on measurable and topological spaces, together with asymptotic merging, weak-convergence bridges, and limiting-law identification:

1. **Two-parameter Markov semigroups and transition operators**: `ProbabilityTheory.IsTwoParamMarkovSemigroup` (Markovianity for `0 ≤ s ≤ t`, diagonal identity `Q s s = Kernel.id`, and forward Chapman–Kolmogorov law `Q s u = Q t u ∘ₖ Q s t`), transition expectation operator `ProbabilityTheory.twoParamSemigroupOp`, composition identity via `Kernel.integral_comp`, and the homogeneous embedding `ProbabilityTheory.twoParamSemigroupOfSemigroup` from `ProbabilityTheory.IsMarkovSemigroup`.
2. **Evolution systems of measures**: `ProbabilityTheory.IsEvolutionSystemOfMeasures` (`μ t` is a probability measure for `t ≥ 0` and `(Q s t) ∘ₘ (μ s) = μ t` for `0 ≤ s ≤ t`), dual expectation identity `∫ twoParamSemigroupOp Q s t h ∂(μ s) = ∫ h ∂(μ t)`, constant evolution systems from autonomous invariant measures, and forward pushforward evolution systems `t ↦ (Q 0 t) ∘ₘ ν`.
3. **Asymptotic merging, weak convergence, and limiting-law identification**: dominated-convergence transfer from evolution-system weak convergence + point-merging to pointwise weak convergence of `Q s t x` (in both `E →ᵇ ℝ` and `ProbabilityMeasure E` forms), uniqueness of evolution systems in weak difference under point-merging, and uniqueness of weak limits on `[HasOuterApproxClosed E] [BorelSpace E]` spaces with identification of autonomous invariant limits.
4. **Reset two-parameter semigroup and examples on `Bool`**: `ProbabilityTheory.resetTwoParamSemigroup`, its constant evolution system and weak convergence, and counterexamples on `Bool` showing non-uniqueness of evolution systems for the identity semigroup and illustrating failure of the diagonal and flow axioms.

**Main declarations**

- `ProbabilityTheory.IsTwoParamMarkovSemigroup`, `ProbabilityTheory.twoParamSemigroupOp`, `ProbabilityTheory.twoParamSemigroupOfSemigroup`, `ProbabilityTheory.isTwoParamMarkovSemigroup_twoParamSemigroupOfSemigroup`: two-parameter Markov semigroups, transition operators, and embedding of autonomous semigroups.
- `ProbabilityTheory.IsEvolutionSystemOfMeasures`, `ProbabilityTheory.IsEvolutionSystemOfMeasures.integral_eq`, `ProbabilityTheory.isEvolutionSystemOfMeasures_const_of_invariant`, `ProbabilityTheory.isEvolutionSystemOfMeasures_comp_zero`: evolution systems of measures and homogeneous/initial-measure bridges.
- `ProbabilityTheory.tendsto_twoParamSemigroupOp_of_tendsto_evolution`, `ProbabilityTheory.tendsto_probMeasure_max_of_tendsto_evolution`, `ProbabilityTheory.tendsto_integral_sub_of_evolution_of_merging`: asymptotic merging and weak convergence of two-parameter semigroups and evolution systems.
- `ProbabilityTheory.eq_of_eq_on_nonneg_of_tendsto_integral`, `ProbabilityTheory.eq_of_tendsto_probMeasure_of_eventuallyEq`, `ProbabilityTheory.eq_and_unique_invariant_of_semigroup_tendsto_of_eq`, `ProbabilityTheory.eq_and_unique_invariant_of_esm_semigroup`: uniqueness of weak limits and autonomous limiting-law identification.
- `ProbabilityTheory.resetTwoParamSemigroup`, `ProbabilityTheory.exists_resetTwoParamSemigroup_weak_convergent_bool`, `ProbabilityTheory.not_unique_esm_const_id_bool`, `ProbabilityTheory.not_isTwoParamMarkovSemigroup_const_dirac_bool`, `ProbabilityTheory.not_isEvolutionSystemOfMeasures_resetTwoParamSemigroup_bool`: two-parameter reset semigroup and examples/counterexamples on `Bool`.

**Literature-linked results**

- *theorem, close match* — Forward Chapman-Kolmogorov composition laws, dual expectation invariance along evolution systems of measures, asymptotic merging weak convergence, and uniqueness of invariant and evolution laws. (50 declarations; Da Prato & Zabczyk 1996; Ethier & Kurtz 1986; Engel & Nagel 2000)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Da Prato & Zabczyk 1996](https://doi.org/10.1017/cbo9780511662829), *Ergodicity for Infinite Dimensional Systems*; [Ethier & Kurtz 1986](https://doi.org/10.1002/9780470316658), *Markov Processes*; [Engel & Nagel 2000](https://doi.org/10.1007/b97696), *One-Parameter Semigroups for Linear Evolution Equations*


### Two-Point Symmetric Dirichlet Form Hunt Process Witness

`PaperLib.Probability.MarkovProcess.TwoPointHunt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovProcess/TwoPointHunt.lean) · 5 public theorems · 11 definitions · 1,467 lines

Explicit standard-Lean-axiom rate-1 Poisson parity Hunt process on `OnePoint (Fin 2)` associated with `SymmetricDirichletForm.twoPointDirichletForm`.

**Main declarations**

- `ProbabilityTheory.SymmetricDirichletForm.twoPointDirichletForm` and `ProbabilityTheory.SymmetricDirichletForm.twoPointDirichletForm_isRegular`.
- `ProbabilityTheory.twoPointHuntProcess` and `ProbabilityTheory.twoPointHuntProcess_exists`.

**Literature-linked results**

- *theorem, close match* — Regularity of the two-point symmetric Dirichlet form and existence of its associated Hunt process. (5 declarations; Fukushima, Oshima & Takeda 2011; Kigami 2011)

**Sources**: [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Kigami 2011](https://doi.org/10.1090/s0065-9266-2011-00632-5), *Resistance forms, quasisymmetric maps and heat kernel estimates*


### Two-Scale Caloric Hölder Regularity and Weak Bakry–Émery Monotonicity

`PaperLib.Probability.MarkovProcess.TwoScaleHeatKernel.CaloricHolder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovProcess/TwoScaleHeatKernel/CaloricHolder.lean) · 4 public theorems · 0 definitions · 261 lines

Caloric Hölder regularity theory (`ProbabilityTheory.SatisfiesWeakBE`) under standard Lean axioms for symmetric conservative heat kernels on metric measure spaces:

- Downward monotonicity in the caloric Hölder exponents $(\kappa_1, \kappa_2)$ for any symmetric conservative heat kernel (`PaperLib.ProbabilityTheory.SatisfiesWeakBE.mono_exponents`).
- Single-scale ($\beta_1 = \beta_2 = \beta$, $\kappa_1 = \kappa_2 = \kappa$) and four-regime piecewise specializations of `ProbabilityTheory.SatisfiesWeakBE` (`PaperLib.ProbabilityTheory.SatisfiesWeakBE.singleScale_bound`, `PaperLib.ProbabilityTheory.SatisfiesWeakBE.piecewise_bound`).
- Sharpness of the two-sided lower heat kernel bound via the Neumann-split reflected Brownian kernel on $(\mathbb{R}, \mathrm{volume})$, which satisfies two-scale volume regularity $\mathrm{VR}(1, 1)$, symmetric conservative heat-kernel compatibility, and the two-scale Gaussian upper bound, yet fails `SatisfiesWeakBE` for all exponents $\kappa_1, \kappa_2 \in \mathbb{R}$ (`PaperLib.ProbabilityTheory.splitHeatKernel_upperHKE_not_satisfiesWeakBE`).

**Main results**

- `PaperLib.ProbabilityTheory.SatisfiesWeakBE.mono_exponents`, `PaperLib.ProbabilityTheory.SatisfiesWeakBE.singleScale_bound`, `PaperLib.ProbabilityTheory.SatisfiesWeakBE.piecewise_bound`
- `PaperLib.ProbabilityTheory.splitHeatKernel_upperHKE_not_satisfiesWeakBE`

**Literature-linked results**

- *theorem, close match* — Weak Bakry-Emery caloric Holder exponent monotonicity, single-scale and piecewise specializations, and Neumann-split upper-HKE sharpness counterexample. (4 declarations; Kumagai & Sturm 2005; Barlow, Bass & Kumagai 2006; Barlow, Grigor'yan & Kumagai 2012)

**Sources**: [Grigor'yan 2012](https://doi.org/10.1090/amsip/047), *Heat Kernel and Analysis on Manifolds*; [Kigami 2001](https://doi.org/10.1017/cbo9780511470943), *Analysis on Fractals*; [Kumagai & Sturm 2005](https://doi.org/10.1215/kjm/1250281992), *Construction of diffusion processes on fractals, d-sets, and general metric measure spaces*; [Barlow, Bass & Kumagai 2006](https://doi.org/10.2969/jmsj/1149166785), *Stability of parabolic Harnack inequalities on metric measure spaces*; [Barlow, Grigor'yan & Kumagai 2012](https://doi.org/10.2969/jmsj/06441091), *On the equivalence of parabolic Harnack inequalities and heat kernel estimates*


### Two-Scale Volume Regularity, Symmetric Heat Kernels, Sub-Gaussian Bounds, and Weak Bakry–Émery

`PaperLib.Probability.MarkovProcess.TwoScaleHeatKernel.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovProcess/TwoScaleHeatKernel/Defs.lean) · 92 public theorems · 6 definitions · 1,307 lines

Flags: 1 formalization caveat

Foundational metric-measure-space predicates and two-scale profile calculus (in Lean with standard axioms) for two-scale volume regularity $\mathrm{VR}(\alpha_1, \alpha_2)$, symmetric conservative heat kernels $(T_t, p_t)$, two-scale sub-Gaussian heat kernel estimates $\mathrm{HKE}(\alpha_1, \alpha_2, \beta_1, \beta_2)$, and the weak Bakry–Émery caloric Hölder condition $\mathrm{wBE}(\kappa_1, \kappa_2)$:

- `ProbabilityTheory.twoScaleProfile`: the two-scale growth profile $\sigma_{\alpha,\beta}(r) = r^\alpha \mathbf{1}_{(0,1]}(r) + r^\beta \mathbf{1}_{(1,\infty)}(r)$ (guarded $0$ for $r \le 0$), with monotonicity, scaling/multiplication bounds, power and inversion laws, ratio comparisons, and finite-sum equivalence.
- `ProbabilityTheory.HasTwoScaleVolumeRegularity`: two-scale Ahlfors volume regularity $c \sigma_{\alpha_1, \alpha_2}(r) \le \mu(B(x, r)) \le C \sigma_{\alpha_1, \alpha_2}(r)$ on a metric measure space, automatically yielding local finiteness, full support, and volume doubling.
- `ProbabilityTheory.heatKernelOp` and `ProbabilityTheory.IsSymmetricHeatKernel`: pointwise Markov integral operator $P_t f(x) = \int_X p_t(x, y) f(y)\,d\mu(y)$ and compatibility of a measurable, symmetric, nonnegative, conservative Chapman–Kolmogorov transition density $p_t$ with a strongly continuous symmetric contraction semigroup $T$ on $L^2(X, \mu)$.
- `ProbabilityTheory.HasTwoScaleSubGaussianHKE`: two-sided two-scale sub-Gaussian upper and lower bounds for $p_t(x, y)$ with $0 < \alpha_i$, $2 \le \beta_i \le 1 + \alpha_i$, and equivalence to the piecewise off-diagonal exponential form ($t < d(x, y)$ vs. $d(x, y) \le t$).
- `ProbabilityTheory.SatisfiesWeakBE`: weak Bakry–Émery caloric Hölder estimate $\mathrm{wBE}(\kappa_1, \kappa_2)$ on bounded measurable functions and its $L^\infty$ (`eLpNorm f ∞ μ`) equivalence.

**Main declarations**

- `ProbabilityTheory.twoScaleProfile`, `ProbabilityTheory.monotone_twoScaleProfile`, `ProbabilityTheory.strictMonoOn_twoScaleProfile`, `ProbabilityTheory.continuous_twoScaleProfile`
- `ProbabilityTheory.HasTwoScaleVolumeRegularity`, `ProbabilityTheory.HasTwoScaleVolumeRegularity.measure_ball_two_mul_le`
- `ProbabilityTheory.heatKernelOp`, `ProbabilityTheory.IsSymmetricHeatKernel`, `ProbabilityTheory.IsSymmetricHeatKernel.heatKernelOp_add_time`
- `ProbabilityTheory.HasTwoScaleSubGaussianHKE`, `ProbabilityTheory.hasTwoScaleSubGaussianHKE_iff_piecewise`
- `ProbabilityTheory.SatisfiesWeakBE`, `ProbabilityTheory.SatisfiesWeakBE.satisfiesWeakBE_iff_eLpNorm`

**Literature-linked results**

- *theorem, close match* — Algebraic properties of twoScaleProfile, semigroup identities for symmetric heat kernels, and scaling compatibility of HKE and weak Bakry-Emery predicates. (92 declarations; Kumagai & Sturm 2005; Barlow, Bass & Kumagai 2006; Grigor'yan & Telcs 2012)

**Sources**: [Grigor'yan 2012](https://doi.org/10.1090/amsip/047), *Heat Kernel and Analysis on Manifolds*; [Kigami 2001](https://doi.org/10.1017/cbo9780511470943), *Analysis on Fractals*; [Kumagai & Sturm 2005](https://doi.org/10.1215/kjm/1250281992), *Construction of diffusion processes on fractals, d-sets, and general metric measure spaces*; [Barlow, Bass & Kumagai 2006](https://doi.org/10.2969/jmsj/1149166785), *Stability of parabolic Harnack inequalities on metric measure spaces*; [Grigor'yan & Telcs 2012](https://doi.org/10.1214/11-aop645), *Two-sided estimates of heat kernels on metric measure spaces*


### Euclidean Heat Kernels and Weak Bakry–Émery Sharpness Counterexamples

`PaperLib.Probability.MarkovProcess.TwoScaleHeatKernel.Euclidean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovProcess/TwoScaleHeatKernel/Euclidean.lean) · 15 public theorems · 2 definitions · 727 lines

Flags: 1 formalization caveat

Unconditional constructions and proofs (under standard Lean axioms) illustrating the two-scale volume regularity, symmetric heat-kernel, sub-Gaussian HKE, and weak Bakry–Émery predicates on Euclidean spaces:

- `ProbabilityTheory.euclideanHeatKernel` and `ProbabilityTheory.euclideanHeatSemigroup`: the standard Brownian transition density $p_t(x, y) = (2\pi t)^{-d/2} \exp(-\|x - y\|^2 / (2t))$ and associated $L^2$-contraction semigroup on any finite-dimensional real inner product space $E$ (covering both $\mathbb{R}$ and $\mathbb{R}^2$), satisfying `HasTwoScaleVolumeRegularity` (for `[Nontrivial E]`), `IsSymmetricHeatKernel`, and `HasTwoScaleSubGaussianHKE` with $\alpha = d$ and $\beta = 2$.
- `ProbabilityTheory.satisfiesWeakBE_realHeatKernel`: unconditional proof of `SatisfiesWeakBE volume (euclideanHeatKernel ℝ) 2 2 1 1` on $\mathbb{R}$ ($\alpha_i = 1$, $\beta_i = 2$, $\kappa_i = \beta_i - \alpha_i = 1$) via the exact Gaussian total-variation identity $\int_{\mathbb{R}} |p_t(x, z) - p_t(y, z)|\,dz = 2 \int_{-|x - y|/2}^{|x - y|/2} p_t(0, u)\,du$.
- `ProbabilityTheory.not_satisfiesWeakBE_of_one_lt_realHeatKernel`: exponent sharpness on $\mathbb{R}$, showing `SatisfiesWeakBE volume (euclideanHeatKernel ℝ) 2 2 κ₁ κ₂` fails for every $\kappa_1 > 1$.
- `ProbabilityTheory.gaussian2D_satisfies_VR_and_HKE_eq` and `ProbabilityTheory.not_satisfiesWeakBE_sub_gaussian2D`: $\alpha_i < \beta_i$ sharpness on $\mathbb{R}^2$, where `HasTwoScaleVolumeRegularity`, `IsSymmetricHeatKernel`, and `HasTwoScaleSubGaussianHKE` all hold with $\alpha_i = \beta_i = 2$, while $\kappa_i = 0$ fails `SatisfiesWeakBE`.

**Main declarations**

- `ProbabilityTheory.euclideanHeatKernel`, `ProbabilityTheory.euclideanHeatSemigroup`
- `ProbabilityTheory.hasTwoScaleVolumeRegularity_euclidean`, `ProbabilityTheory.isSymmetricHeatKernel_euclideanHeatKernel`, `ProbabilityTheory.hasTwoScaleSubGaussianHKE_euclideanHeatKernel`
- `ProbabilityTheory.satisfiesWeakBE_realHeatKernel`, `ProbabilityTheory.not_satisfiesWeakBE_of_one_lt_realHeatKernel`
- `ProbabilityTheory.gaussian2D_satisfies_VR_and_HKE_eq`, `ProbabilityTheory.not_satisfiesWeakBE_sub_gaussian2D`

**Literature-linked results**

- *theorem, close match* — Unconditional verification of volume regularity, symmetric heat-kernel axioms, two-sided sub-Gaussian estimates, and weak Bakry-Emery bounds on Euclidean space. (15 declarations; Barlow, Grigor'yan & Kumagai 2012; Grigor'yan 1999)

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Grigor'yan 2012](https://doi.org/10.1090/amsip/047), *Heat Kernel and Analysis on Manifolds*; [Barlow, Grigor'yan & Kumagai 2012](https://doi.org/10.2969/jmsj/06441091), *On the equivalence of parabolic Harnack inequalities and heat kernel estimates*; [Grigor'yan 1999](https://doi.org/10.1090/s0273-0979-99-00776-4), *Analytic and geometric background of recurrence and non-explosion of the Brownian motion on Riemannian manifolds*


### Neumann-Split Brownian Motion and Lower-HKE Sharpness Counterexample

`PaperLib.Probability.MarkovProcess.TwoScaleHeatKernel.ReflectedSplit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovProcess/TwoScaleHeatKernel/ReflectedSplit.lean) · 12 public theorems · 4 definitions · 1,120 lines

Flags: 1 formalization caveat

Unconditional construction (under standard Lean axioms) of Neumann-split reflected Brownian motion on $(-\infty, 0) \sqcup [0, \infty)$:

- `ProbabilityTheory.splitHeatKernel`: transition density $p_t^{\mathrm{split}}(x, y) = K_{t/2}(x - y) + K_{t/2}(x + y)$ when $x, y$ lie in the same component $[0, \infty)$ or $(-\infty, 0)$, and $0$ across $0$.
- `ProbabilityTheory.splitHeatSemigroup`: strongly continuous symmetric contraction semigroup on $L^2(\mathbb{R}, \mathrm{volume})$ built via half-line projections and even reflections.
- `ProbabilityTheory.isSymmetricHeatKernel_splitHeatKernel`: proof that `(splitHeatSemigroup, splitHeatKernel)` satisfies `IsSymmetricHeatKernel`.
- `ProbabilityTheory.splitHeatKernel_le_two_mul_euclidean`: pointwise upper bound $p_t^{\mathrm{split}}(x, y) \le 2\,p_t^{\mathbb{R}}(x, y)$, yielding the two-scale Gaussian upper HKE bound `splitHeatKernel_upper_hke`.
- `ProbabilityTheory.not_satisfiesWeakBE_splitHeatKernel`: proof that `SatisfiesWeakBE volume splitHeatKernel 2 2 κ₁ κ₂` fails for every $\kappa_1, \kappa_2 \in \mathbb{R}$, showing that volume regularity, symmetry, conservativity, and the Gaussian upper HKE bound alone do not imply $\mathrm{wBE}(\kappa_1, \kappa_2)$ without the lower HKE bound.

**Main declarations**

- `ProbabilityTheory.splitHeatKernel`, `ProbabilityTheory.splitHeatSemigroup`
- `ProbabilityTheory.isSymmetricHeatKernel_splitHeatKernel`
- `ProbabilityTheory.splitHeatKernel_le_two_mul_euclidean`, `ProbabilityTheory.splitHeatKernel_upper_hke`
- `ProbabilityTheory.not_satisfiesWeakBE_splitHeatKernel`

**Literature-linked results**

- *theorem, close match* — Symmetric contraction semigroup properties, upper Gaussian estimates, and counterexample refuting global lower HKE on split domains. (12 declarations; Barlow, Bass & Kumagai 2006; Barlow, Grigor'yan & Kumagai 2012)

**Sources**: [Grigor'yan 2012](https://doi.org/10.1090/amsip/047), *Heat Kernel and Analysis on Manifolds*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Barlow, Bass & Kumagai 2006](https://doi.org/10.2969/jmsj/1149166785), *Stability of parabolic Harnack inequalities on metric measure spaces*; [Barlow, Grigor'yan & Kumagai 2012](https://doi.org/10.2969/jmsj/06441091), *On the equivalence of parabolic Harnack inequalities and heat kernel estimates*


### Continuous-Time Unichain Ergodicity and Kernel Hitting-Time Tail Bounds

`PaperLib.Probability.MarkovProcess.UnichainErgodicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovProcess/UnichainErgodicity.lean) · 31 public theorems · 1 definitions · 837 lines

This module develops continuous-time Markov chain (CTMC) unichain ergodicity via Poisson uniformization together with geometric tail bounds and polynomial moment integrability for finite-state Markov kernel hitting times into reachable closed sets:

1. **Aperiodicity from diagonal positivity and strict uniformization**: any entrywise nonnegative matrix with strictly positive diagonal entries has strictly positive diagonal powers and is aperiodic (`Matrix.pow_apply_self_pos_of_nonneg`, `Matrix.isAperiodic_of_nonneg_of_diag_pos`). Consequently, for any finite-state Markov generator `Q` and uniformization rate `Λ` strictly dominating all departure rates, `uniformizedChain Q Λ` is aperiodic (`Matrix.IsMarkovGenerator.isAperiodic_uniformizedChain`).
2. **Unichain equivalence and continuous-time convergence to equilibrium**: for `0 < Λ` dominating all departure rates of a Markov generator `Q`, `uniformizedChain Q Λ` is unichain if and only if `Q` admits a unique stationary probability distribution `π` (`Matrix.IsMarkovGenerator.isUnichain_uniformizedChain_iff`, `Matrix.IsMarkovGenerator.isUnichain_uniformizedChain_iff_of_le`). In this regime, the CTMC semigroup `NormedSpace.exp (t • Q)` converges to `π` as `t → ∞` in worst-case total variation (`Matrix.IsMarkovGenerator.tendsto_ctmcMaxTvDist_of_isUnichain`, `Matrix.IsMarkovGenerator.tendsto_ctmcMaxTvDist_of_unique_stationary`), pointwise initial distribution total variation (`Matrix.IsMarkovGenerator.tendsto_tvDistVec_vecMul_exp_smul_of_isUnichain`, `Matrix.IsMarkovGenerator.tendsto_tvDistVec_vecMul_exp_smul_of_unique_stationary`), and entrywise state probabilities (`Matrix.IsMarkovGenerator.tendsto_vecMul_exp_smul_apply_of_isUnichain`, `Matrix.IsMarkovGenerator.tendsto_vecMul_exp_smul_apply_of_unique_stationary`), without requiring irreducibility of `Q`.
3. **Kernel hitting-time geometric tail decay and moment integrability**: on a finite measurable space, if a Markov kernel `κ` leaves a measurable set `A` invariant (`∀ x ∈ A, κ x Aᶜ = 0`) and reaches `A` with positive probability from every state (`∀ x, ∃ n, 0 < (κ ^ n) x A`), there exist `M > 0` and `p₀ ∈ (0, 1]` such that `(κ ^ M) x A ≥ ENNReal.ofReal p₀` for all `x` (`ProbabilityTheory.Kernel.exists_uniform_step_pos_of_isClosed`). Iterating the Markov property at multiples of `M` yields geometric tail decay `markovChainLaw (Measure.dirac x) κ {w | (k * M : ℕ∞) < hittingAfter (fun n w ↦ w n) A 0 w} ≤` `ENNReal.ofReal ((1 - p₀) ^ k)` (`ProbabilityTheory.Kernel.markovChainLaw_hittingAfter_gt_mul_le`), establishing integrability of all polynomial moments `(ENat.toNat (hittingAfter ...) : ℝ) ^ r` and dominated path functions under any finite initial measure (`ProbabilityTheory.Kernel.integrable_pow_hittingAfter_of_finite`, `ProbabilityTheory.Kernel.integrable_of_le_pow_hittingAfter`, `ProbabilityTheory.Kernel.integrable_of_le_add_pow_hittingAfter`, `ProbabilityTheory.Kernel.integrable_rpow_hittingAfter_of_finite`, `ProbabilityTheory.Kernel.integrable_of_le_rpow_hittingAfter`).
4. **Concrete `[Nontrivial]` witnesses**: a 3-state absorbing unichain generator `Matrix.absorbingUnichainGenFinThree` that is not irreducible (illustrating both CTMC unichain convergence and finite-state hitting-time moment integrability), contrasted with the zero generator on `Fin 2`.

**Main declarations**

- `Matrix.pow_apply_self_pos_of_nonneg`, `Matrix.isAperiodic_of_nonneg_of_diag_pos`, `Matrix.IsMarkovGenerator.isAperiodic_uniformizedChain`.
- `Matrix.IsMarkovGenerator.isUnichain_uniformizedChain_iff_of_le`, `Matrix.IsMarkovGenerator.isUnichain_uniformizedChain_iff`, `Matrix.IsUnichain.tendsto_maxTvDist_of_isAperiodic`, `Matrix.IsMarkovGenerator.tendsto_ctmcMaxTvDist_of_unique_stationary`, `Matrix.IsMarkovGenerator.tendsto_ctmcMaxTvDist_of_isUnichain`, `Matrix.IsMarkovGenerator.tendsto_tvDistVec_vecMul_exp_smul_of_unique_stationary`, `Matrix.IsMarkovGenerator.tendsto_tvDistVec_vecMul_exp_smul_of_isUnichain`, `Matrix.IsMarkovGenerator.tendsto_vecMul_exp_smul_apply_of_unique_stationary`, `Matrix.IsMarkovGenerator.tendsto_vecMul_exp_smul_apply_of_isUnichain`, `Matrix.IsMarkovGenerator.exists_tvDistVec_vecMul_exp_le_of_isUnichain`, `Matrix.IsMarkovGenerator.ctmcMaxTvDist_ctmcMixingTime_le_of_isUnichain`.
- `ProbabilityTheory.Kernel.pow_apply_monotone_of_isClosed`, `ProbabilityTheory.Kernel.exists_uniform_step_pos_of_isClosed`, `ProbabilityTheory.Kernel.markovChainLaw_hittingAfter_gt_mul_le`, `ProbabilityTheory.Kernel.integrable_pow_hittingAfter_of_finite`, `ProbabilityTheory.Kernel.integrable_of_le_pow_hittingAfter`, `ProbabilityTheory.Kernel.integrable_of_le_add_pow_hittingAfter`, `ProbabilityTheory.Kernel.integrable_rpow_hittingAfter_of_finite`, `ProbabilityTheory.Kernel.integrable_of_le_rpow_hittingAfter`.
- `Matrix.absorbingUnichainGenFinThree`, `Matrix.isMarkovGenerator_absorbingUnichainGenFinThree`, `Matrix.isUnichain_uniformizedChain_absorbingUnichainGenFinThree`, `Matrix.not_isIrreducible_uniformizedChain_absorbingUnichainGenFinThree`, `Matrix.tendsto_vecMul_exp_smul_absorbingUnichainGenFinThree`, `ProbabilityTheory.Kernel.integrable_pow_hittingAfter_absorbingUnichainGenFinThree`, `Matrix.not_isUnichain_uniformizedChain_zero_fin_two`, `Matrix.exists_not_tendsto_vecMul_exp_smul_zero_fin_two`.

**Literature-linked results**

- *theorem, close match* — Strict-uniformization aperiodicity, unichain characterization of unique CTMC stationarity, continuous-time total-variation ergodicity, and geometric tail and polynomial moment bounds for hitting times. (31 declarations; Norris 1997; Puterman 1994; Anderson 1991)

**Sources**: [Meyn & Tweedie 1993](https://doi.org/10.1007/978-1-4471-3267-7), *Markov Chains and Stochastic Stability*; [Levin, Peres & Wilmer 2008](https://doi.org/10.1090/mbk/058), *Markov Chains and Mixing Times*; [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*; [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [Anderson 1991](https://doi.org/10.1007/978-1-4612-3038-0), *Continuous-Time Markov Chains*


### Uniformizable Countable-State CTMCs: Drift, Foster–Lyapunov, and Steady-State Zero Drift

`PaperLib.Probability.MarkovProcess.UniformizedDrift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovProcess/UniformizedDrift.lean) · 79 public theorems · 7 definitions · 833 lines

Flags: 1 formalization caveat

Reusable, universe-polymorphic theory of uniformizable continuous-time Markov chains (CTMCs) on countable state spaces:

1. **Exit rates, uniformizability, and the uniformized kernel**: `exitRate`, `IsUniformizableRate`, `unifMatrix`, `unifKernel`, Markovity, self-loop aperiodicity, and rate-scaling invariance.
2. **CTMC semigroup, kernel, and generator drift**: `ctmcSemigroup`, `ctmcKernel`, `ctmcDrift`, and the step-expectation bridge `(unifKernel q Λ)` to `ctmcDrift q V x / Λ`.
3. **Foster–Lyapunov positive recurrence and steady-state zero drift**: `isPositiveRecurrent_unifKernel_of_drift`, `existsUnique_invariant_unifKernel_of_drift`, `tsum_ctmcDrift_eq_zero_of_invariant`, `tsum_ctmcDrift_eq_zero_of_invariant_of_summable`.

**Public declarations** (extracted from source; the module docstring lists none)

`exitRate`, `exitRate_def`, `exitRate_apply`, `exitRate_eq_tsum_indicator`, `exitRate_nonneg`, `exitRate_congr_offDiag`, `exitRate_zero`, `exitRate_smul`, `le_exitRate_of_ne`, `IsUniformizableRate`, `isUniformizableRate_def`, `isUniformizableRate_iff`, `IsUniformizableRate.pos`, `IsUniformizableRate.ne_zero`, `IsUniformizableRate.hasNonnegOffDiag`, `IsUniformizableRate.offDiag_nonneg`, `IsUniformizableRate.summable_offDiag`, `IsUniformizableRate.exitRate_le`, `IsUniformizableRate.mono`, `IsUniformizableRate.congr_offDiag`, `unifMatrix`, `unifMatrix_def`, `unifMatrix_apply`, `unifMatrix_diag`, `unifMatrix_of_ne`, `unifMatrix_nonneg`, `summable_unifMatrix`, `tsum_unifMatrix`, `isStochasticMatrix_unifMatrix`, `unifMatrix_diag_pos`, `unifMatrix_scale_eq`, `unifKernel`, `unifKernel_def`, `isMarkovKernel_unifKernel`, `unifKernel_apply_singleton`, `unifKernel_apply_singleton_real`, `unifKernel_apply_singleton_self_pos`, `period_unifKernel_eq_one`, `isAperiodic_unifKernel_of_forall_exitRate_lt`, `isAperiodic_unifKernel_two_mul` …

**Literature-linked results**

- *theorem, close match* — Self-loop aperiodicity and rate-scaling invariance of uniformized kernels, drift identity between generator and uniformized step, Foster-Lyapunov positive recurrence, and steady-state zero drift. (79 declarations; Meyn & Tweedie 1993; Jensen 1953; Anderson 1991)

**Sources**: [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Meyn & Tweedie 1993](https://doi.org/10.1007/978-1-4471-3267-7), *Markov Chains and Stochastic Stability*; [Jensen 1953](https://doi.org/10.1080/03461238.1953.10419459), *Markoff chains as an aid in the study of Markoff processes*; [Anderson 1991](https://doi.org/10.1007/978-1-4612-3038-0), *Continuous-Time Markov Chains*


### Uniformizable Countable-State CTMCs: Hajek–BGT Drift Bounds and Ergodic Convergence

`PaperLib.Probability.MarkovProcess.UniformizedErgodicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovProcess/UniformizedErgodicity.lean) · 17 public theorems · 1 definitions · 840 lines

Extends `PaperLib.Probability.MarkovProcess.UniformizedDrift` with stationary tail and moment bounds under bounded jump increments and continuous-time total-variation convergence:

1. **Hajek / Bertsimas–Gamarnik–Tsitsiklis (BGT) drift bounds**: `measureReal_gt_le_of_ctmcDrift` (geometric tail bound) and `tsum_mul_le_of_ctmcDrift` (stationary first-moment bound).
2. **Continuous-time total-variation ergodicity**: `tendsto_tvDist_ctmcSemigroup_of_invariant`, `tendsto_tvDist_ctmcSemigroup_of_invariant_of_exitRate_lt`, `tendsto_tvDist_ctmcSemigroup_two_mul_of_invariant`, and `tendsto_ctmcSemigroup_of_invariant`.
3. **Infinite-state M/M/1 and non-uniformizable witnesses**: `mm1Rates`, `mm1Rates_ergodic_and_hajek_bounds`, `exists_infinite_mm1_witness`, and `exists_not_isUniformizableRate_nat`.

**Public declarations** (extracted from source; the module docstring lists none)

`measureReal_gt_le_of_ctmcDrift`, `tsum_mul_le_of_ctmcDrift`, `tendsto_tvDist_ctmcSemigroup_of_invariant`, `tendsto_tvDist_ctmcSemigroup_of_invariant_of_exitRate_lt`, `tendsto_tvDist_ctmcSemigroup_two_mul_of_invariant`, `tendsto_ctmcSemigroup_of_invariant`, `mm1Rates`, `mm1Rates_def`, `mm1Rates_apply`, `exitRate_mm1Rates_zero`, `exitRate_mm1Rates_succ`, `isUniformizableRate_mm1Rates`, `isIrreducible_unifKernel_mm1Rates`, `ctmcDrift_mm1Rates_natCast_zero`, `ctmcDrift_mm1Rates_natCast_succ`, `mm1Rates_ergodic_and_hajek_bounds`, `exists_infinite_mm1_witness`, `exists_not_isUniformizableRate_nat`

**Literature-linked results**

- *theorem, close match* — Hajek and Bertsimas-Gamarnik-Tsitsiklis stationary geometric tail and first-moment drift bounds, continuous-time total-variation ergodicity, and infinite-state M/M/1 stability. (17 declarations; Hajek 1982; Bertsimas, Gamarnik & Tsitsiklis 2001; Anderson 1991)

**Sources**: [Meyn & Tweedie 1993](https://doi.org/10.1007/978-1-4471-3267-7), *Markov Chains and Stochastic Stability*; [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*; [Hajek 1982](https://doi.org/10.1017/s0001867800020619), *Hitting-time and occupation-time bounds implied by drift analysis with applications*; [Bertsimas, Gamarnik & Tsitsiklis 2001](https://doi.org/10.1214/aoap/1015345407), *Performance of Multiclass Markovian Queueing Networks Via Piecewise Linear Lyapunov Functions*; [Anderson 1991](https://doi.org/10.1007/978-1-4612-3038-0), *Continuous-Time Markov Chains*


### Canonical Uniformized Path Realization for Finite-State CTMCs

`PaperLib.Probability.MarkovProcess.UniformizedPath` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovProcess/UniformizedPath.lean) · 40 public theorems · 7 definitions · 1,366 lines

Flags: 2 formalization caveats

This module constructs the canonical sample-path realization of a finite-state continuous-time Markov chain (CTMC) with Markov generator `Q : Matrix S S ℝ` via Poisson uniformization, using `TauCeti.Probability.renewalCountNat` for the rate-`Λ` exponential renewal clock and `TauCeti.Probability.markovChainLaw` for the embedded discrete-time Markov chain.

**Main declarations**

- `ProbabilityTheory.unifRate`, `ProbabilityTheory.unifRate_pos`, `ProbabilityTheory.maxDepartureRate_le_unifRate`: strictly positive canonical uniformization clock rate `Q.maxDepartureRate + 1`.
- `ProbabilityTheory.uniformizedMarkovKernel`, `ProbabilityTheory.uniformizedMarkovKernel_apply_singleton`, `ProbabilityTheory.uniformizedMarkovKernel_pow_apply_singleton`: canonical Markov kernel for the uniformized transition matrix `Q.uniformizedChain (unifRate Q)`.
- `ProbabilityTheory.expSeqLaw`, `ProbabilityTheory.uniformizedCTMCLaw`, `ProbabilityTheory.uniformizedCTMCLawDirac`: canonical product path measure combining i.i.d. exponential inter-arrival times with `TauCeti.Probability.markovChainLaw`.
- `ProbabilityTheory.GoodClock`, `ProbabilityTheory.ae_goodClock_expSeq`, `ProbabilityTheory.uniformizedCTMC`, `ProbabilityTheory.uniformizedCTMC_zero`, `ProbabilityTheory.isRightContinuous_comp_uniformizedCTMC`, `ProbabilityTheory.isCadlag_comp_uniformizedCTMC`, `ProbabilityTheory.measurable_uniformizedCTMC`, `ProbabilityTheory.measurable_uniformizedCTMC_eval`: canonical càdlàg path process and its measurability.
- `ProbabilityTheory.integral_uniformizedCTMC_eq_exp_smul_mulVec`, `ProbabilityTheory.integral_uniformizedCTMC_eq_integral_exp_smul_mulVec`, `ProbabilityTheory.continuousOn_integral_uniformizedCTMC`, `ProbabilityTheory.hasDerivWithinAt_integral_uniformizedCTMC`, `ProbabilityTheory.hasDerivAt_integral_uniformizedCTMC`: exact matrix-exponential marginals and forward Kolmogorov ODE.
- `ProbabilityTheory.integral_mul_uniformizedCTMC_eq_exp_smul`, `ProbabilityTheory.integral_mul_dynkin_uniformizedCTMC_eq_zero`, `ProbabilityTheory.integral_sq_sub_uniformizedCTMC_eq_of_mulVec_eq_zero`: finite-past Markov property, Dynkin martingale identity, and second-moment variance identity for harmonic observables.
- Non-vacuity and sharpness witnesses on `Fin 2` via `Matrix.flipGeneratorFinTwo`.

**Literature-linked results**

- *theorem, close match* — Universal cadlag sample-path regularity, coincidence of path-law expectations with the matrix exponential semigroup, Kolmogorov derivatives, and Dynkin martingale orthogonality. (40 declarations; Jensen 1953; Grassmann 1977; Norris 1997)

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Levin, Peres & Wilmer 2008](https://doi.org/10.1090/mbk/058), *Markov Chains and Mixing Times*; [Jensen 1953](https://doi.org/10.1080/03461238.1953.10419459), *Markoff chains as an aid in the study of Markoff processes*; [Grassmann 1977](https://doi.org/10.1016/0305-0548(77)90007-7), *Transient solutions in Markovian queueing systems*; [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*


### Unscented Transform, Sigma-Point Quadrature, and the Unscented Kalman Filter

`PaperLib.Probability.MarkovProcess.UnscentedFilter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovProcess/UnscentedFilter.lean) · 95 public theorems · 17 definitions · 1,009 lines

Flags: 2 formalization caveats

Direct lower-triangular Cholesky factorization and left matrix square roots, symmetric Julier–Uhlmann sigma-point ensembles and exact second-order moment matching, single-step unscented Kalman filter operators, the exact Joseph-type centered residual decomposition proving positive semidefiniteness and positive definiteness of the posterior covariance without linearization, single-pass and two-stage redrawn affine reductions to the linear Kalman filter, and a coupled two-state nonlinear benchmark on `Fin 2`.

**Main declarations**

- `Matrix.choleskyFactor`, `Matrix.isLowerTriangular_choleskyFactor`, `Matrix.choleskyFactor_diag_pos`, `Matrix.choleskyFactor_mul_transpose`, `Matrix.eq_choleskyFactor_iff`, `Matrix.det_choleskyFactor_pos`, `Matrix.isUnit_choleskyFactor`: direct lower-triangular positive-diagonal Cholesky factor of $S \succ 0$ from the unipotent $L D L^\top$ decomposition, triangular uniqueness, determinant positivity, and invertibility.
- `Matrix.IsLeftSqrt`, `Matrix.IsLeftSqrt.isSymm`, `Matrix.IsLeftSqrt.posSemidef`, `Matrix.isLeftSqrt_smul`, `Matrix.isLeftSqrt_choleskyFactor`, `Matrix.isLeftSqrt_cfcSqrt`: left matrix square roots $X X^\top = P$, scalar scaling, and Cholesky / `CFC.sqrt` existence.
- `ProbabilityTheory.SigmaPointIdx`, `ProbabilityTheory.sigmaPointIdxEquivOptionSum`, `ProbabilityTheory.finSigmaPointIdxEquiv`, `ProbabilityTheory.ukfWeight`, `ProbabilityTheory.ukfSigmaPoint`, `ProbabilityTheory.weightedVecMean`, `ProbabilityTheory.weightedSampleCov`, `ProbabilityTheory.weightedVecMean_ukfSigmaPoint`, `ProbabilityTheory.weightedSampleCov_ukfSigmaPoint`, `ProbabilityTheory.weightedSampleCov_ukfSigmaPoint_of_isLeftSqrt`: symmetric $2|\iota| + 1$ Julier–Uhlmann sigma points, weights, affine equivariance, and exact moment matching.
- `ProbabilityTheory.ukfForecastPts`, `ProbabilityTheory.ukfObsPts`, `ProbabilityTheory.ukfPredCov`, `ProbabilityTheory.ukfCrossCov`, `ProbabilityTheory.ukfInnovCov`, `ProbabilityTheory.ukfGain`, `ProbabilityTheory.ukfAnalysisState`, `ProbabilityTheory.ukfAnalysisCov`, `ProbabilityTheory.ukfAnalysisCov_eq_sub_quad`, `ProbabilityTheory.ukfAnalysisCov_eq_joseph_residual`, `ProbabilityTheory.posSemidef_ukfAnalysisCov`, `ProbabilityTheory.posDef_ukfAnalysisCov`: unscented Kalman filter step, quadratic reduction, exact Joseph residual decomposition, and posterior positivity.
- `ProbabilityTheory.ukfCrossCov_affine`, `ProbabilityTheory.ukfInnovCov_affine`, `ProbabilityTheory.ukfGain_affine`, `ProbabilityTheory.ukfAnalysisCov_affine`, `ProbabilityTheory.ukfCrossCov_redrawn_affine`, `ProbabilityTheory.ukfInnovCov_redrawn_affine`, `ProbabilityTheory.ukfGain_redrawn_affine`, `ProbabilityTheory.ukfAnalysisCov_redrawn_affine`, `ProbabilityTheory.exists_nonlinear_ukf_benchmark_fin_two`: single-pass and two-stage redrawn affine Kalman bridges and coupled nonlinear `Fin 2` benchmark.

**Literature-linked results**

- *theorem, close match* — Cholesky uniqueness and invertibility, exact second-order moment matching of sigma points, Joseph-form posterior covariance positive definiteness, and exact reduction to the linear Kalman filter under affine maps. (95 declarations; Moireau & Chapelle 2010; van der Merwe & Wan 2004)

**Sources**: [Bain & Crisan 2008](https://doi.org/10.1007/978-0-387-76896-0), *Fundamentals of Stochastic Filtering*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Moireau & Chapelle 2010](https://doi.org/10.1051/cocv/2010006), *Reduced-order Unscented Kalman Filtering with application to parameter identification in large-dimensional systems*; [van der Merwe & Wan 2004](https://doi.org/10.1109/icassp.2003.1201778), *Gaussian mixture sigma-point particle filters for sequential probabilistic inference in dynamic state-space models*


### Unbounded Local Poincaré Inequalities and Varentropy Cutoff Criteria

`PaperLib.Probability.MarkovProcess.VarentropyCutoff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovProcess/VarentropyCutoff.lean) · 47 public theorems · 5 definitions · 1,453 lines

Extends the Bakry–Émery local Poincaré inequality from bounded measurable observables to arbitrary measurable observables via symmetric truncation, establishes continuous-time $L^2(\pi)$ spectral-gap contraction and Salez's varentropy mixing-window bound for reversible finite-state Markov chains, and formalizes continuous-time total-variation cutoff (`HasContCutoff`) together with Salez's varentropy cutoff criterion and non-vacuity / non-tautology witnesses.

**Main declarations**

- `ProbabilityTheory.symmTrunc`, `ProbabilityTheory.eCarreDuChamp`: symmetric $[-n, n]$-truncation and extended nonnegative carré du champ.
- `ProbabilityTheory.memLp_and_variance_le_two_mul_of_nonneg_iter_bound`, `ProbabilityTheory.memLp_and_variance_le_inv_mul_of_pos_iter_bound`: unbounded Bakry–Émery local Poincaré inequalities for nonnegative and strictly positive curvature.
- `ProbabilityTheory.rateOneGenerator`, `ProbabilityTheory.isMarkovGenerator_toMatrix_sub_one`, `ProbabilityTheory.poissonSemigroup_eq_mulVec_exp`, `ProbabilityTheory.ctmcRowMeasure`: rate-$1$ generator $P - I$ of a finite Markov kernel and its time-$t$ row laws.
- `ProbabilityTheory.stationaryVar_poissonSemigroup_le`: continuous-time $L^2(\pi)$ Poincaré contraction.
- `ProbabilityTheory.tvDistVec_vecMul_exp_add_le_of_relVarentropy`, `ProbabilityTheory.ctmcMixingTime_sub_le_of_relVarentropy`: Salez's varentropy mixing-window bounds.
- `ProbabilityTheory.HasContCutoff`, `ProbabilityTheory.hasContCutoff_of_window_ratio_tendsto_zero`, `ProbabilityTheory.hasContCutoff_of_mixingTime_div_relaxationTime_varentropy`: continuous-time cutoff and varentropy cutoff criterion.

**Literature-linked results**

- *theorem, close match* — Unbounded Bakry-Emery local Poincare inequalities via symmetric truncation, continuous-time L2 spectral-gap contraction, varentropy mixing-window bounds, and varentropy cutoff criteria. (47 declarations; Salez 2023; Bakry & Émery 1985; Chen & Saloff-Coste 2008)

**Sources**: [Levin, Peres & Wilmer 2008](https://doi.org/10.1090/mbk/058), *Markov Chains and Mixing Times*; [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Salez 2023](https://doi.org/10.4171/jems/1348), *Cutoff for non-negatively curved Markov chains*; [Bakry & Émery 1985](https://doi.org/10.1007/bfb0075847), *Diffusions hypercontractives*; [Chen & Saloff-Coste 2008](https://doi.org/10.1214/ejp.v13-474), *The Cutoff Phenomenon for Ergodic Markov Processes*


### Weak-Harris Wasserstein Exponential Ergodicity for Markov Kernels and Semigroups

`PaperLib.Probability.MarkovProcess.WassersteinHarris` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovProcess/WassersteinHarris.lean) · 26 public theorems · 2 definitions · 1,278 lines

This module proves the Hairer–Mattingly–Scheutzow (2011) / Butkovsky (2014) weak-Harris Wasserstein exponential ergodicity theory under standard Lean axioms for discrete-time Markov kernels and continuous-time Markov semigroups on a complete separable metric space:

1. **Cost Wasserstein distance and weighted Hölder cost** (`ProbabilityTheory.costWasserstein`, `ProbabilityTheory.weightedHolderCost`): Kantorovich optimal transport cost `TauCeti.transportCost (fun z ↦ ENNReal.ofReal (c z.1 z.2)) μ ν` for a real cost function `c`, together with the Hairer–Mattingly–Scheutzow weighted Hölder cost `(d x y) ^ ε * (1 + β * V x + β * V y) ^ (1 - ε)`.
2. **Duality lifting for Markov kernels**: on a Polish Borel space, for any cost `c` with lower-semicontinuous `ENNReal.ofReal` lift (and `weightedHolderCost d V β ε` via Polish Borel topology refinement when `V` is merely Borel measurable), a pointwise kernel contraction `costWasserstein c (κ x) (κ y) ≤ ENNReal.ofReal ρ * ENNReal.ofReal (c x y)` lifts to measures `costWasserstein c (κ ∘ₘ μ) (κ ∘ₘ ν) ≤ ENNReal.ofReal ρ * costWasserstein c μ ν` via strong Kantorovich duality over bounded continuous potentials, with zero measurable-selection axiom.
3. **One-step and iterated contraction under weak-Harris hypotheses**: combining geometric Foster–Lyapunov drift `∫ V ∂(κ x) ≤ γV * V x + KV` (`V ≥ 1`, `γV ∈ [0, 1)`, `KV ≥ 0`), local `d`-contraction on `{d x y < 1}`, and a `d`-small sublevel set `{V ≤ R}` with `R > 2 * KV / (1 - γV)`, Hölder's inequality across couplings produces `β > 0` and `ρ ∈ (0, 1)` giving pointwise, measure-level, and `n`-step contraction in `costWasserstein (weightedHolderCost d V β ε)`, as well as global `1`-Lipschitzness of `κ` in `costWasserstein d`.
4. **Discrete-time weak-Harris existence, uniqueness, and geometric convergence**: assuming `d` dominates the truncated ambient metric `min (dist x y) 1 ≤ c₀ * d x y`, countable gluing of near-optimal couplings produces a unique `κ`-invariant probability measure `π` with `Integrable V π` and `∫ V ∂π ≤ KV / (1 - γV)`, and for every `ε ∈ (0, 1)` geometric convergence `(costWasserstein d ((κ ^ n) x) π).toReal ≤ C * ρ ^ n * (V x) ^ (1 - ε)` (and for `d ^ ε`).
5. **Continuous-time Markov semigroup lifting**: for a continuous-time Markov semigroup `P` whose skeleton `P t₀` (`t₀ > 0`) satisfies the discrete-time weak-Harris hypotheses together with a uniform short-time `costWasserstein d`-Lipschitz bound on `[0, t₀]`, `P` admits a unique semigroup-invariant probability measure `π` and exponential convergence `(costWasserstein d (P t x) π).toReal ≤ C * Real.exp (-ξ * t) * (V x) ^ (1 - ε)`.
6. **Nontrivial positive and negative witnesses on `ℝ`**: explicit continuous-time reset semigroup on `ℝ` with `d x y = min (dist x y) 1` and nonconstant Lyapunov function `V x = 1 + |x|` witnessing all hypotheses and exponential convergence, alongside `Kernel.id` on `ℝ` refuting invariant-measure uniqueness when contraction / `d`-smallness is dropped.

**Main declarations**

- `ProbabilityTheory.costWasserstein`, `ProbabilityTheory.costWasserstein_def`, `ProbabilityTheory.costWasserstein_dirac_dirac`, `ProbabilityTheory.costWasserstein_self`, `ProbabilityTheory.costWasserstein_comm`, `ProbabilityTheory.costWasserstein_mono`, `ProbabilityTheory.costWasserstein_const_mul`, `ProbabilityTheory.costWasserstein_le_lintegral`, `ProbabilityTheory.costWasserstein_triangle`, `ProbabilityTheory.costWasserstein_eq_zero_iff`: Kantorovich transport distance for real costs.
- `ProbabilityTheory.weightedHolderCost`, `ProbabilityTheory.weightedHolderCost_def`, `ProbabilityTheory.weightedHolderCost_apply`, `ProbabilityTheory.weightedHolderCost_nonneg`, `ProbabilityTheory.weightedHolderCost_self`, `ProbabilityTheory.weightedHolderCost_comm`, `ProbabilityTheory.rpow_le_weightedHolderCost`, `ProbabilityTheory.dist_le_weightedHolderCost`: weighted Hölder transport cost.
- `ProbabilityTheory.costWasserstein_comp_le_mul_of_lowerSemicontinuous`, `ProbabilityTheory.costWasserstein_comp_le_mul_of_weightedHolderCost`: duality-based lifting of pointwise kernel transport bounds to measure pushforwards.
- `ProbabilityTheory.costWasserstein_weightedHolderCost_contraction_pointwise`, `ProbabilityTheory.costWasserstein_weightedHolderCost_comp_contraction`, `ProbabilityTheory.costWasserstein_weightedHolderCost_pow_comp_contraction`, `ProbabilityTheory.costWasserstein_comp_le_of_local_contraction`: one-step, measure-level, and iterated weak-Harris contraction and global `1`-Lipschitzness in `costWasserstein d`.
- `ProbabilityTheory.existsUnique_invariant_geometric_ergodic_of_weak_harris`: discrete-time Hairer–Mattingly–Scheutzow / Butkovsky weak-Harris Wasserstein geometric ergodicity theorem.
- `ProbabilityTheory.existsUnique_invariant_exponential_ergodic_of_semigroup_weak_harris`: continuous-time Markov semigroup weak-Harris Wasserstein exponential ergodicity theorem.
- `ProbabilityTheory.exists_semigroup_weak_harris_exponential_ergodic_real`, `ProbabilityTheory.not_unique_invariant_id_real`: nontrivial positive and negative witnesses on `ℝ`.

**Literature-linked results**

- *theorem, close match* — Kantorovich duality lifting of pointwise kernel contractions on Polish spaces and weak-Harris geometric and exponential Wasserstein ergodicity for Markov kernels and semigroups. (26 declarations; Hairer, Mattingly & Scheutzow 2009; Butkovsky 2014; Hairer & Mattingly 2011)

**Sources**: [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*; [Meyn & Tweedie 1993](https://doi.org/10.1007/978-1-4471-3267-7), *Markov Chains and Stochastic Stability*; [Hairer, Mattingly & Scheutzow 2009](https://doi.org/10.1007/s00440-009-0250-6), *Asymptotic coupling and a general form of Harris' theorem with applications to stochastic delay equations*; [Butkovsky 2014](https://doi.org/10.1214/13-aap922), *Subgeometric rates of convergence of Markov processes in the Wasserstein metric*; [Hairer & Mattingly 2011](https://doi.org/10.1007/978-3-0348-0021-1_7), *Yet Another Look at Harris' Ergodic Theorem for Markov Chains*


### Weighted Total-Variation Harris Ergodicity for Markov Kernels and Semigroups

`PaperLib.Probability.MarkovProcess.WeightedErgodicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovProcess/WeightedErgodicity.lean) · 40 public theorems · 3 definitions · 1,415 lines

This module develops Hairer–Mattingly's weighted total-variation contraction and Harris ergodic theory for discrete-time Markov kernels and continuous-time Markov semigroups on arbitrary measurable spaces without topological or countability assumptions:

1. **Weighted total-variation distance** (`ProbabilityTheory.weightedTVDist`): dual supremum over measurable observables `|h| ≤ W`, exact Jordan–Hahn representation against `(μ - μ ⊓ ν) + (ν - μ ⊓ ν)`, linearity in affine weights `1 + β * V`, faithfulness on finite measures when `1 ≤ W`, triangle inequality, and weight-comparison bounds.
2. **Discrete-time Hairer–Mattingly contraction and Harris ergodicity**: under Foster–Lyapunov geometric drift `∫ V ∂(κ x) ≤ γ * V x + K` (`γ ∈ [0, 1)`, `K ≥ 0`) and small-set Doeblin minorization `IsSmallSetDoeblinMinorized κ {x | V x ≤ R} α ν` (`R > 2 * K / (1 - γ)`, `α > 0`), contraction of `weightedTVDist (1 + β₀ * V)` along `μ ↦ μ.bind κ`, existence and unconditional uniqueness of the `κ`-invariant probability measure `π`, invariant moment bound `∫ V ∂π ≤ K / (1 - γ)`, and geometric ergodicity in `weightedTVDist (1 + V)`.
3. **Continuous-time Markov semigroups** (`ProbabilityTheory.IsMarkovSemigroup`): semigroup lifting of the discrete-time Hairer–Mattingly theorem under finite-horizon exponential drift and skeleton minorization at step `T > 0`, yielding a unique semigroup-invariant probability measure `π` with `∫ V ∂π ≤ b / δ`, exponential convergence in `weightedTVDist V`, and a weight-comparison corollary.
4. **Reset semigroup and nontrivial witnesses**: `ProbabilityTheory.resetSemigroup` on arbitrary measurable spaces, a concrete nonconstant-weight exponential-ergodicity witness on `Bool`, and negative witnesses on `Bool` refuting uniqueness without drift/minorization and refuting the semigroup identity law.

**Main declarations**

- `ProbabilityTheory.weightedTVDist`, `ProbabilityTheory.weightedTVDist_eq_integral_sub_inf`, `ProbabilityTheory.weightedTVDist_one`, `ProbabilityTheory.weightedTVDist_one_add_mul`, `ProbabilityTheory.weightedTVDist_triangle`, `ProbabilityTheory.weightedTVDist_eq_zero_iff`, `ProbabilityTheory.weightedTVDist_le_mul_of_le_mul`, `ProbabilityTheory.weightedTVDist_le_inv_mul_of_mul_le`: weighted total-variation distance and its Jordan–Hahn duality and comparison API.
- `ProbabilityTheory.weightedTVDist_comp_contraction_of_drift_minorization`, `ProbabilityTheory.integrable_and_integral_le_of_drift_invariant`, `ProbabilityTheory.existsUnique_invariant_of_drift_minorization`, `ProbabilityTheory.weightedTVDist_pow_invariant_le_of_drift_minorization`, `ProbabilityTheory.existsUnique_invariant_geometric_ergodic_of_drift_minorization`: Hairer–Mattingly contraction and discrete-time Harris geometric ergodicity.
- `ProbabilityTheory.IsMarkovSemigroup`, `ProbabilityTheory.existsUnique_invariant_of_semigroup_drift_minorization`, `ProbabilityTheory.existsUnique_invariant_exponential_ergodic_of_semigroup_drift_minorization`, `ProbabilityTheory.weightedTVDist_exponential_decay_of_weight_equiv`: continuous-time Markov semigroup lifting and weight-comparison exponential decay.
- `ProbabilityTheory.resetSemigroup`, `ProbabilityTheory.isMarkovSemigroup_resetSemigroup`, `ProbabilityTheory.exists_isMarkovSemigroup_exponential_ergodic_bool`, `ProbabilityTheory.not_unique_invariant_const_id_bool`, `ProbabilityTheory.not_isMarkovSemigroup_const_dirac_bool`: continuous-time reset semigroup and nontrivial positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Jordan-Hahn representation of weighted total variation, Hairer-Mattingly weighted contraction under Foster-Lyapunov drift and small-set minorization, and discrete- and continuous-time Harris exponential ergodicity. (40 declarations; Hairer & Mattingly 2011; Down, Meyn & Tweedie 1995; Del Moral, Ledoux & Miclo 2003)

**Sources**: [Meyn & Tweedie 1993](https://doi.org/10.1007/978-1-4471-3267-7), *Markov Chains and Stochastic Stability*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Hairer & Mattingly 2011](https://doi.org/10.1007/978-3-0348-0021-1_7), *Yet Another Look at Harris' Ergodic Theorem for Markov Chains*; [Down, Meyn & Tweedie 1995](https://doi.org/10.1214/aop/1176987798), *Exponential and Uniform Ergodicity of Markov Processes*; [Del Moral, Ledoux & Miclo 2003](https://doi.org/10.1007/s00440-003-0270-6), *On contraction properties of Markov kernels*


### Weighted Nash Inequalities and Bakry–Bolley–Gentil–Maheux Estimates

`PaperLib.Probability.MarkovProcess.WeightedNash` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovProcess/WeightedNash.lean) · 66 public theorems · 6 definitions · 1,125 lines

Bakry–Bolley–Gentil–Maheux (BBGM) weighted Nash inequalities, constant and exponential Lyapunov functions, forward $L^1(V\,\mathrm{d}\mu) \to L^2(\mu)$ semigroup decay and pointwise weighted heat kernel upper bounds for power-law and general rate functions, and general as well as power-law converse weighted Nash theorems via short-time energy and Rayleigh-quotient retention bounds.

**Main declarations**

- `ProbabilityTheory.IsLyapunovFunction`, `ProbabilityTheory.IsExpLyapunovFunction`, `ProbabilityTheory.IsLyapunovFunction.of_isExpLyapunovFunction_zero`, `ProbabilityTheory.SatisfiesWeightedNashInequality`, `ProbabilityTheory.SatisfiesGeneralWeightedNash`.
- `ProbabilityTheory.integral_sq_semigroup_le_of_weightedNash`, `ProbabilityTheory.integral_sq_semigroup_le_of_weightedNash_and_lyapunov`, `ProbabilityTheory.integral_sq_semigroup_le_of_weightedNash_exp`, `ProbabilityTheory.heatKernel_le_of_semigroup_weightedL1_to_L2`, `ProbabilityTheory.heatKernel_le_of_weightedNash_and_lyapunov`, `ProbabilityTheory.heatKernel_le_of_weightedNash_exp`, `ProbabilityTheory.weightedNash_of_semigroup_weightedL1_to_L2`, `ProbabilityTheory.weightedNash_of_heatKernel_upperBound`.
- `ProbabilityTheory.bbgmTailIntegral`, `ProbabilityTheory.bbgmTailIntegral_strictAntiOn`, `ProbabilityTheory.tendsto_bbgmTailIntegral_atTop`, `ProbabilityTheory.hasDerivAt_bbgmTailIntegral`, `ProbabilityTheory.integral_sq_semigroup_le_of_generalWeightedNash`, `ProbabilityTheory.integral_sq_semigroup_le_of_generalWeightedNash_and_lyapunov`, `ProbabilityTheory.heatKernel_le_of_generalWeightedNash_and_lyapunov`.
- `ProbabilityTheory.bbgmConverseRate`, `ProbabilityTheory.exp_retention_of_rayleigh_antitone`, `ProbabilityTheory.converseRate_le_of_semigroup_weightedL1_to_L2`, `ProbabilityTheory.generalWeightedNash_of_semigroup_weightedL1_to_L2`, `ProbabilityTheory.generalWeightedNash_of_semigroup_weightedL1_to_L2_half`, `ProbabilityTheory.converseRate_le_of_heatKernel_upperBound`, `ProbabilityTheory.generalWeightedNash_of_heatKernel_upperBound`.

**Literature-linked results**

- *theorem, close match* — Weighted L1-to-L2 semigroup decay and pointwise heat-kernel upper bounds from weighted Nash inequalities and Lyapunov functions, together with converse weighted Nash characterizations. (66 declarations; Nash 1958; Coulhon 1996; Röckner & Wang 2001; Cattiaux, Guillin, Wang & Wu 2009)

**Sources**: [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*; [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Nash 1958](https://doi.org/10.2307/2372841), *Continuity of Solutions of Parabolic and Elliptic Equations*; [Coulhon 1996](https://doi.org/10.1006/jfan.1996.0140), *Ultracontractivity and Nash Type Inequalities*; [Röckner & Wang 2001](https://doi.org/10.1006/jfan.2001.3776), *Weak Poincaré Inequalities and L2-Convergence Rates of Markov Semigroups*; [Cattiaux, Guillin, Wang & Wu 2009](https://doi.org/10.1016/j.jfa.2009.01.003), *Lyapunov conditions for Super Poincaré inequalities*


