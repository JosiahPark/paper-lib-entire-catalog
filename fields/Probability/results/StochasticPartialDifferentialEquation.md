# Stochastic Partial Differential Equation

Area `PaperLib.Probability.StochasticPartialDifferentialEquation` of DeepMind's PaperLib: 12 modules, 525 public theorems, 83 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ConvolutionCompactness` | 9 | Arzelà–Ascoli Compactness of Damped Spectral Convolution Operators |
| `DiscreteOrnsteinUhlenbeck` | 66 | Finite-Dimensional Continuous and Discrete Ornstein–Uhlenbeck Covariances |
| `DissipativeMild` | 27 | Dissipative Mild Semilinear Evolutions and Wasserstein Ergodicity |
| `MildSemilinear` | 46 | Semilinear Mild Stochastic Evolution Equations and Da Prato–Zabczyk Contraction Theory |
| `MildSolution` | 51 | Mild Stochastic Convolutions, Weak Mild Solutions, Continuous Path Laws, and Exit Times |
| `NuclearMartingaleProblem` | 50 | The Generalized Ornstein–Uhlenbeck Martingale Problem on Nuclear Dual Spaces |
| `OrnsteinUhlenbeck` | 37 | Infinite-Dimensional Ornstein–Uhlenbeck Covariances, Lyapunov Equations, and Invariant Gaussians |
| `ReactionDiffusion` | 60 | One-Dimensional Dirichlet Reaction–Diffusion State Spaces, Dissipative Coefficients, and Solutions |
| `SpectralDamping` | 33 | Spectral Damping, Fractional Semigroup Integrals, and Factorization Bounds |
| `SpectralGalerkin` | 69 | Analytic Spectral Semigroups, Galerkin Projections, and Exponential Moments |
| `SpectralHeat` | 31 | Modal Stochastic Heat Equations, Dimension Thresholds, and Temporal Regularity |
| `WienerIntegral` | 46 | Hilbert-Space Covariance Regularity, $Q$-Wiener Processes, and the Elementary Itô Isometry |

### Arzelà–Ascoli Compactness of Damped Spectral Convolution Operators

`PaperLib.Probability.StochasticPartialDifferentialEquation.ConvolutionCompactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticPartialDifferentialEquation/ConvolutionCompactness.lean) · 9 public theorems · 0 definitions · 1,401 lines

Continuity in time and Arzelà–Ascoli relative compactness in $C([0, T], H)$ of bounded $L^p((0, T); H)$ balls under the Da Prato–Zabczyk damped factorization operator `ProbabilityTheory.factorizationOp` and the damped Burgers fractional-power convolution operator `ProbabilityTheory.burgersConvOp` on real Hilbert spaces with diverging eigenvalues $\lambda_k \to +\infty$, proved under standard Lean axioms, together with an infinite-dimensional Dirichlet $\ell^2(\mathbb{N}, \mathbb{R})$ witness and a constant-spectrum sharpness counterexample showing the necessity of $\lambda_k \to +\infty$.

**Main declarations**

- `ProbabilityTheory.continuousOn_factorizationOp`: continuity of `t ↦ factorizationOp b ev hev η lam f t` on `[0, T]` when `ev k → ∞`, `1 < p`, `1 / p < η ≤ 1`, `0 < T`, `0 ≤ lam`, and `f ∈ L^p((0, T); H)`.
- `ProbabilityTheory.isCompact_closure_image_factorizationOp`: Arzelà–Ascoli relative compactness in `C(Icc 0 T, H)` of the image of an $L^p((0, T); H)$ ball of radius $R^{1/p}$ under `factorizationOp b ev hev η lam`.
- `ProbabilityTheory.continuousOn_burgersConvOp`, `ProbabilityTheory.isCompact_closure_image_burgersConvOp`: continuity on `[0, T]` and Arzelà–Ascoli relative compactness in `C(Icc 0 T, H)` of bounded $L^p((0, T); H)$ balls under `burgersConvOp b ev hev ϑ lam` for $\vartheta \in (0, 1)$ and $p > (1 - \vartheta)^{-1}$.
- `ProbabilityTheory.continuousOn_burgersConvOp_half`, `ProbabilityTheory.isCompact_closure_image_burgersConvOp_half`: specialization to the Burgers spatial gradient exponent $\vartheta = 1 / 2$ for $p > 2$.
- `ProbabilityTheory.witness_convolutionCompactness_l2`: infinite-dimensional witness on `lp (fun _ : ℕ ↦ ℝ) 2` with Dirichlet eigenvalues `((k + 1) * π) ^ 2` instantiating both `isCompact_closure_image_factorizationOp` ($\eta = 1 / 3$, $p = 4$) and `isCompact_closure_image_burgersConvOp` ($\vartheta = 3 / 4$, $p = 5$).
- `ProbabilityTheory.not_isCompact_closure_image_factorizationOp_const`, `ProbabilityTheory.witness_sharpness_const_spectrum_l2`: sharpness witness for constant spectrum $\lambda_k \equiv 1$ on `lp (fun _ : ℕ ↦ ℝ) 2`, where the images of the constant-in-time basis inputs $f_k(s) = b_k$ ($\int_0^1 \Vert f_k(s)\Vert^p\,\mathrm{d}s = 1$) under `factorizationOp b (fun _ ↦ 1) hev 1 0` have pairwise terminal distance $\sqrt{2}(1 - e^{-1}) > 0$ at $t = 1$ and non-compact closure in $C([0, 1], \ell^2)$.

**Literature-linked results**

- *theorem, exact match* — Continuity and Arzelà–Ascoli relative compactness in C([0, T]; H) of the damped factorization and fractional Burgers convolution operators under diverging eigenvalues. (9 declarations; Da Prato, Kwapień & Zabczyk 1988; Gątarek & Gołdys 1994; Da Prato, Debussche & Temam 1994)

**Sources**: [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Da Prato, Kwapień & Zabczyk 1988](https://doi.org/10.1080/17442508708833480), *Regularity of Solutions of Linear Stochastic Equations in Hilbert Spaces*; [Gątarek & Gołdys 1994](https://doi.org/10.1080/17442509408833868), *On weak solutions of stochastic equations in Hilbert spaces*; [Da Prato, Debussche & Temam 1994](https://doi.org/10.1007/bf01194987), *Stochastic Burgers' equation*


### Finite-Dimensional Continuous and Discrete Ornstein–Uhlenbeck Covariances

`PaperLib.Probability.StochasticPartialDifferentialEquation.DiscreteOrnsteinUhlenbeck` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticPartialDifferentialEquation/DiscreteOrnsteinUhlenbeck.lean) · 66 public theorems · 8 definitions · 950 lines

Flags: 1 formalization caveat

Finite-dimensional continuous-time matrix Lyapunov equations with general (possibly non-symmetric) drift, discrete-time matrix Ornstein–Uhlenbeck / Stein equations over `[RCLike 𝕜]`, and closed-form scalar complex modal discrete Ornstein–Uhlenbeck covariances.

**Main declarations**

- `Matrix.generalLyapunovMap`, `Matrix.generalLyapunovMap_of_isSymm`, `Matrix.generalLyapunovMap_smul_one_of_skew`, `Matrix.generalLyapunovMap_add_smul_one_of_skew`: general continuous-time matrix Lyapunov operator and hyperbolic–diffusive decoupling.
- `Matrix.posDef_add_transpose_iff_exists_coercive`, `Matrix.dotProduct_exp_neg_smul_mulVec_le`, `Matrix.norm_exp_neg_smul_le_of_coercive`, `Matrix.tendsto_exp_neg_smul_atTop_of_coercive`, `Matrix.duhamelCov`, `Matrix.stationaryDuhamelCov`, `Matrix.generalLyapunovMap_duhamelCov`, `Matrix.eq_of_generalLyapunovMap_eq_of_tendsto_exp`, `Matrix.existsUnique_generalLyapunovMap_of_posDef_add_transpose`, `Matrix.existsUnique_projected_generalLyapunovMap`, `Matrix.projected_generalLyapunovMap_smul_eq_iff`: coercivity, Duhamel covariance, and subspace Lyapunov uniqueness.
- `Matrix.discreteOUCov`, `Matrix.discreteOUCov_sub_conj`, `Matrix.stationaryDiscreteOUCov`, `Matrix.stationaryDiscreteOUCov_stein_eq`, `Matrix.eq_stationaryDiscreteOUCov_of_stein_eq`, `Matrix.existsUnique_stein_eq_of_norm_pow_le`, `Matrix.existsUnique_stein_eq_of_norm_lt_one`, `Matrix.discreteOULagCov`: discrete-time matrix OU / Stein theory and lag correlations.
- `ProbabilityTheory.scalarDiscreteOUVar`, `ProbabilityTheory.scalarDiscreteOUVar_eq`, `ProbabilityTheory.tendsto_scalarDiscreteOUVar_atTop`, `ProbabilityTheory.scalar_stein_eq_iff`, `ProbabilityTheory.scalarDiscreteOULagCov`, `ProbabilityTheory.scalarDiscreteOUVar_exp_sampling_eq_ouCovarianceOp`: scalar modal formulas and continuous-time sampling bridge.
- `Matrix.generalLyapunovMap_finTwo_nonsymm_witness`, `Matrix.discreteOUCov_finTwo_contraction_witness`, `Matrix.not_exists_stein_eq_finTwo_one`, `ProbabilityTheory.scalarDiscreteOUVar_unstable_witness`: concrete `Fin 2` and boundary witnesses.

**Literature-linked results**

- *theorem, close match* — Hyperbolic–diffusive Lyapunov decoupling, Duhamel integral Lyapunov identities, contractive discrete-time Stein equation uniqueness, and closed-form modal OU variances. (66 declarations; Barnett & Storey 1968; Young 1980; Uhlenbeck & Ornstein 1930)

**Sources**: [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Lord, Powell & Shardlow 2014](https://doi.org/10.1017/cbo9781139017329), *An Introduction to Computational Stochastic PDEs*; [Barnett & Storey 1968](https://doi.org/10.1093/imamat/4.1.33), *Some Applications of the Lyapunov Matrix Equation*; [Young 1980](https://doi.org/10.1080/00207178008961035), *Formulae for the solution of Lyapunov matrix equations*; [Uhlenbeck & Ornstein 1930](https://doi.org/10.1103/physrev.36.823), *On the Theory of the Brownian Motion*


### Dissipative Mild Semilinear Evolutions and Wasserstein Ergodicity

`PaperLib.Probability.StochasticPartialDifferentialEquation.DissipativeMild` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticPartialDifferentialEquation/DissipativeMild.lean) · 27 public theorems · 6 definitions · 1,227 lines

General $W_2$-contracting Markov kernels and semigroups, moment-free invariant measure existence and uniqueness, moment inheritance, $C^1_q$ exponential ergodicity, Galerkin ODE dissipation, finite-mode Galerkin invariance, Duhamel energy bounds, synchronous pathwise contraction, and dissipative pathwise a priori bounds for spectral semilinear mild evolutions.

**Main declarations**

- `ProbabilityTheory.IsW2ContractingKernel`, `ProbabilityTheory.IsW2ContractingSemigroup`, `ProbabilityTheory.IsW2ContractingKernel.invariantMeasure`, `ProbabilityTheory.IsW2ContractingKernel.unique_invariant_probabilityMeasure`, `ProbabilityTheory.IsW2ContractingSemigroup.invariantMeasure`, `ProbabilityTheory.IsW2ContractingSemigroup.unique_invariant_probabilityMeasure`, `ProbabilityTheory.IsW2ContractingSemigroup.integrable_norm_rpow_invariantMeasure`, `ProbabilityTheory.IsW2ContractingSemigroup.abs_integral_sub_invariant_le`: $W_2$-contracting Markov evolutions, moment-free uniqueness, moment inheritance, and $C^1_q$ ergodicity.
- `ProbabilityTheory.norm_sub_le_exp_of_galerkin`, `ProbabilityTheory.mem_galerkinSubspace_of_isMildSemilinearSolution`, `ProbabilityTheory.spectral_duhamel_energy_bound`, `ProbabilityTheory.norm_sub_le_exp_of_isMildSemilinearSolution`, `ProbabilityTheory.norm_sub_le_exp_dissipative_of_isMildSemilinearSolution`: Galerkin ODE dissipation, Galerkin invariance, Duhamel energy inequality, synchronous contraction, and dissipative a priori bounds.
- Witnesses: `ProbabilityTheory.witness_isW2ContractingKernel_real`, `ProbabilityTheory.witness_dissipative_mild_l2`.

**Literature-linked results**

- *theorem, close match* — Banach contraction on W₂, invariant-measure existence and uniqueness, Lipschitz exponential ergodicity, Galerkin dissipation, and synchronous pathwise contraction. (27 declarations; Hairer & Mattingly 2008; Da Prato & Zabczyk 1992)

**Sources**: [Da Prato & Zabczyk 1996](https://doi.org/10.1017/cbo9780511662829), *Ergodicity for Infinite Dimensional Systems*; [Prévôt & Röckner 2007](https://doi.org/10.1007/978-3-540-70781-3), *A Concise Course on Stochastic Partial Differential Equations*; [Hairer & Mattingly 2008](https://doi.org/10.1214/08-aop392), *Spectral gaps in Wasserstein distances and the 2D stochastic Navier–Stokes equations*; [Da Prato & Zabczyk 1992](https://doi.org/10.1016/0022-0396(92)90111-y), *Non-explosion, boundedness, and ergodicity for stochastic semilinear equations*


### Semilinear Mild Stochastic Evolution Equations and Da Prato–Zabczyk Contraction Theory

`PaperLib.Probability.StochasticPartialDifferentialEquation.MildSemilinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticPartialDifferentialEquation/MildSemilinear.lean) · 46 public theorems · 4 definitions · 999 lines

Flags: 1 formalization caveat

Pathwise mild semilinear evolution equations $u(t) = S(t) x_0 + \int_0^t S_{\mathbb{R}}(t - s) F(s, u(s))\,\mathrm{d}s + (z(t) - S(t) z(0))$ on real Banach spaces $X$ driven by strongly continuous semigroups $(S(t))_{t \ge 0}$ and continuous additive perturbations $z : \mathbb{R}_{\ge 0} \to X$.

**Main declarations**

- `ProbabilityTheory.mildSemilinearPicard`, `ProbabilityTheory.IsMildSemilinearSolution`: mild Duhamel Picard operator and mild semilinear solution predicate on Banach spaces.
- `ProbabilityTheory.isMildSemilinearSolution_zero_drift`, `ProbabilityTheory.isMildSemilinearSolution_stateIndependent_drift`, `ProbabilityTheory.not_exists_isMildSemilinearSolution_sq`: Duhamel compatibility and Riccati blowup obstruction.
- `ProbabilityTheory.norm_sub_le_of_isMildSemilinearSolution`, `ProbabilityTheory.sSup_norm_sub_le_of_isMildSemilinearSolution`, `ProbabilityTheory.IsMildSemilinearSolution.unique`: Grönwall–Duhamel stability and uniqueness.
- `ProbabilityTheory.mildSemilinearIter`, `ProbabilityTheory.mildSemilinearSolution`, `ProbabilityTheory.existsUnique_isMildSemilinearSolution`, `ProbabilityTheory.mildSemilinearSolution_add`: Picard–Bielecki well-posedness and cocycle law.
- `ProbabilityTheory.stronglyAdapted_mildSemilinearSolution`, `ProbabilityTheory.memLp_sSup_norm_mildSemilinearSolution`: strong filtration adaptedness and $L^p$ maximal moment bounds on $[0, T]$.

**Literature-linked results**

- *theorem, close match* — Global existence, uniqueness, Picard convergence rates, and Gronwall Lipschitz continuous dependence on initial data and additive perturbations for mild semilinear evolutions. (46 declarations; Da Prato & Zabczyk 1992; Da Prato, Debussche & Temam 1994)

**Sources**: [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Liu & Röckner 2015](https://doi.org/10.1007/978-3-319-22354-4), *Stochastic Partial Differential Equations: An Introduction*; [Da Prato & Zabczyk 1992](https://doi.org/10.1016/0022-0396(92)90111-y), *Non-explosion, boundedness, and ergodicity for stochastic semilinear equations*; [Da Prato, Debussche & Temam 1994](https://doi.org/10.1007/bf01194987), *Stochastic Burgers' equation*


### Mild Stochastic Convolutions, Weak Mild Solutions, Continuous Path Laws, and Exit Times

`PaperLib.Probability.StochasticPartialDifferentialEquation.MildSolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticPartialDifferentialEquation/MildSolution.lean) · 51 public theorems · 15 definitions · 816 lines

Flags: 1 formalization caveat

Separability of Hilbert spaces with countable orthonormal bases, continuous Banach-subspace spectral embeddings and basis-symmetric linear operators, uniformly right-invertible diffusion and local Hölder / linear-growth / state-Lipschitz coefficient predicates, Hilbert-space damped and singular mild stochastic convolutions, weak mild solutions of spectral parabolic and Burgers-type stochastic partial differential equations, continuous-path laws and finite-horizon uniqueness criteria, extended-real first exit times, and positive and sharpness witnesses under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.separableSpace_of_hilbertBasis`, `ProbabilityTheory.secondCountableTopology_of_hilbertBasis`: separability and second countability of real inner product spaces admitting a countable Hilbert basis.
- `ProbabilityTheory.IsSpectralEmbedding`, `ProbabilityTheory.IsSymmetricOnBasis`: continuous Banach-subspace spectral embedding predicate and symmetry of bounded linear operators on a lifted orthonormal basis, with vector-space closure lemmas (`isSymmetricOnBasis_zero`, `IsSymmetricOnBasis.add`, `IsSymmetricOnBasis.sub`, `IsSymmetricOnBasis.smul`, `IsSymmetricOnBasis.sum`).
- `ProbabilityTheory.IsRightInvertibleDiffusion`, `ProbabilityTheory.IsLocallyHolderOn`, `ProbabilityTheory.HasLinearGrowth`, `ProbabilityTheory.IsGloballyLipschitzInState`: uniform bounded measurable right-invertibility (`IsRightInvertibleDiffusion.mono`) and state-regularity predicates (`IsLocallyHolderOn.uniformContinuous_at_time`, `IsLocallyHolderOn.continuous_at_time`, `IsGloballyLipschitzInState.isLocallyHolderOn`).
- `ProbabilityTheory.IsMildStochasticConv`, `ProbabilityTheory.IsSingularMildStochasticConv`: damped and Da Prato–Zabczyk singular mild stochastic convolutions against cylindrical Brownian motion, with zero and subtraction linearity (`isMildStochasticConv_zero`, `isMildStochasticConv_sub`).
- `ProbabilityTheory.IsFeedbackBurgersMildSolution`, `ProbabilityTheory.IsBurgersWeakMildSolution`, `ProbabilityTheory.IsWeakMildSolution`, `ProbabilityTheory.isWeakMildSolution_iff_burgers_zero`: feedback Burgers, Burgers, and parabolic weak mild solution predicates and zero-nonlinearity equivalence.
- `ProbabilityTheory.pathLaw`, `ProbabilityTheory.pathLawOn`, `ProbabilityTheory.HasSamePathLaw`, `ProbabilityTheory.pathLawOn_eq_of_forall_integral_eq`, `ProbabilityTheory.pathLaw_eq_of_forall_map_pathRestrict_eq`, `ProbabilityTheory.hasSamePathLaw_of_forall_pathLawOn_eq`: continuous-path laws on `C(ℝ≥0, S)` and `C(Set.Icc 0 T, S)` and finite-horizon uniqueness criteria.
- `ProbabilityTheory.nnrealExitTime`, `ProbabilityTheory.nnrealExitTime_gt_of_forall_mem_Icc`: extended-real first exit time from a state-space subset `K` and strict lower bound from compact time-interval containment.
- `ProbabilityTheory.isSpectralEmbedding_dirichlet_l2`, `ProbabilityTheory.exists_isWeakMildSolution_zero_noise`, `ProbabilityTheory.not_isRightInvertibleDiffusion_zero`, `ProbabilityTheory.not_hasLinearGrowth_sq_real`, `ProbabilityTheory.not_isLocallyHolderOn_zero_exponent`: positive and hypothesis-sharpness witnesses under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Separability from countable Hilbert bases, coefficient predicate implications, path-law equivalence criteria from finite-horizon restrictions, and stopping-time properties of exit times. (51 declarations; Da Prato & Zabczyk 2014; Da Prato, Kwapień & Zabczyk 1988; Gątarek & Gołdys 1994)

**Sources**: [Prévôt & Röckner 2007](https://doi.org/10.1007/978-3-540-70781-3), *A Concise Course on Stochastic Partial Differential Equations*; [Peszat & Zabczyk 2007](https://doi.org/10.1017/cbo9780511721373), *Stochastic Partial Differential Equations with Lévy Noise*; [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Da Prato, Kwapień & Zabczyk 1988](https://doi.org/10.1080/17442508708833480), *Regularity of Solutions of Linear Stochastic Equations in Hilbert Spaces*; [Gątarek & Gołdys 1994](https://doi.org/10.1080/17442509408833868), *On weak solutions of stochastic equations in Hilbert spaces*; [Da Prato, Debussche & Temam 1994](https://doi.org/10.1007/bf01194987), *Stochastic Burgers' equation*


### The Generalized Ornstein–Uhlenbeck Martingale Problem on Nuclear Dual Spaces

`PaperLib.Probability.StochasticPartialDifferentialEquation.NuclearMartingaleProblem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticPartialDifferentialEquation/NuclearMartingaleProblem.lean) · 50 public theorems · 9 definitions · 1,178 lines

Formalizes the dual cylinder filtration, generalized Ornstein–Uhlenbeck drift and quadratic martingale functionals, the Holley–Stroock martingale problem on $D([0, T], N')$ (`SkorokhodIcc T (StrongDual ℝ N)`) for a real nuclear Fréchet space $N$, its well-posedness, continuous-path concentration, and conditional characteristic function theorems, Gaussian one-time marginals, and zero-noise and negative-variance sharpness theorems under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.dualCylinderFiltration`, `ProbabilityTheory.measurable_evalDual_at`, `ProbabilityTheory.stronglyMeasurable_evalDual_at`, `ProbabilityTheory.martingale_dualCylinderFiltration_iff`, `ProbabilityTheory.martingale_of_forall_dualCylinder_integral_eq_zero`.
- `ProbabilityTheory.IsNuclearTestSemigroup`, `ProbabilityTheory.IsSymmetricNonnegBilin`, `ProbabilityTheory.ouDriftMartingale`, `ProbabilityTheory.ouQuadMartingale`, `ProbabilityTheory.isClosed_range_ofContinuous_strongDual`, `ProbabilityTheory.stronglyMeasurable_integral_iccExtend_evalDual`, `ProbabilityTheory.stronglyAdapted_ouDriftMartingale`, `ProbabilityTheory.stronglyAdapted_ouQuadMartingale`, `ProbabilityTheory.IsGeneralizedOUMartingaleLaw`, `ProbabilityTheory.IsGeneralizedOUMartingaleLaw.integral_eval_zero_mul`.
- `ProbabilityTheory.holleyStroock_existsUnique_generalizedOUMartingaleLaw`, `ProbabilityTheory.holleyStroock_continuous_generalizedOUMartingaleLaw`, `ProbabilityTheory.holleyStroock_condExp_cexp_generalizedOUMartingaleLaw`, `ProbabilityTheory.existsUnique_isGeneralizedOUMartingaleLaw`, `ProbabilityTheory.generalizedOULaw`, `ProbabilityTheory.isGeneralizedOUMartingaleLaw_generalizedOULaw`, `ProbabilityTheory.eq_generalizedOULaw_of_isGeneralizedOUMartingaleLaw`, `ProbabilityTheory.IsGeneralizedOUMartingaleLaw.measure_range_ofContinuous`, `ProbabilityTheory.IsGeneralizedOUMartingaleLaw.condExp_cexp_eval`, `ProbabilityTheory.IsGeneralizedOUMartingaleLaw.map_eval_eq_gaussianReal`, `ProbabilityTheory.map_eval_generalizedOULaw_eq_gaussianReal`.
- `ProbabilityTheory.isGeneralizedOUMartingaleLaw_dirac_zero`, `ProbabilityTheory.existsUnique_isGeneralizedOUMartingaleLaw_zero`, `ProbabilityTheory.not_exists_isGeneralizedOUMartingaleLaw_of_neg`.
- ## (R. Holley and D. W. Stroock, *Publ. Res. Inst. Math. Sci.* **14**(3) (1978), 741–788; C. Kipnis and C. Landim, *Scaling Limits of Interacting Particle Systems*, Springer, 1999):
- `\label{def:spde-nuclear-ou-filtration}`: `ProbabilityTheory.dualCylinderFiltration`, `ProbabilityTheory.measurable_evalDual_at`, `ProbabilityTheory.stronglyMeasurable_evalDual_at`.
- `\label{thm:spde-nuclear-ou-cylinder-martingale}`: `ProbabilityTheory.martingale_dualCylinderFiltration_iff`, `ProbabilityTheory.martingale_of_forall_dualCylinder_integral_eq_zero`.
- `\label{def:spde-nuclear-ou-martingale-problem}`: `ProbabilityTheory.IsNuclearTestSemigroup`, `ProbabilityTheory.isNuclearTestSemigroup_zero_const_id`, `ProbabilityTheory.IsSymmetricNonnegBilin`, `ProbabilityTheory.isSymmetricNonnegBilin_zero`, `ProbabilityTheory.ouDriftMartingale`, `ProbabilityTheory.ouQuadMartingale`, `ProbabilityTheory.IsGeneralizedOUMartingaleLaw`.
- `\label{prop:spde-nuclear-ou-adapted-polarization}`: `ProbabilityTheory.isClosed_range_ofContinuous_strongDual`, `ProbabilityTheory.stronglyMeasurable_integral_iccExtend_evalDual`, `ProbabilityTheory.stronglyMeasurable_ouDriftMartingale`, `ProbabilityTheory.stronglyAdapted_ouDriftMartingale`, `ProbabilityTheory.stronglyMeasurable_ouQuadMartingale`, `ProbabilityTheory.stronglyAdapted_ouQuadMartingale`, `ProbabilityTheory.IsGeneralizedOUMartingaleLaw.evalDual_mem_range_ofContinuous`, `ProbabilityTheory.IsGeneralizedOUMartingaleLaw.map_eval_zero`, `ProbabilityTheory.IsGeneralizedOUMartingaleLaw.martingale_ouDriftMartingale`, `ProbabilityTheory.IsGeneralizedOUMartingaleLaw.martingale_ouQuadMartingale`, `ProbabilityTheory.IsGeneralizedOUMartingaleLaw.integral_eval_zero`, `ProbabilityTheory.IsGeneralizedOUMartingaleLaw.integral_eval_zero_sq`, `ProbabilityTheory.IsGeneralizedOUMartingaleLaw.integral_eval_zero_mul`.
- `\label{thm:spde-holley-stroock-ou}`: `ProbabilityTheory.holleyStroock_existsUnique_generalizedOUMartingaleLaw`, `ProbabilityTheory.holleyStroock_continuous_generalizedOUMartingaleLaw`, `ProbabilityTheory.holleyStroock_condExp_cexp_generalizedOUMartingaleLaw`.
- `\label{cor:spde-nuclear-ou-law-marginals}`: `ProbabilityTheory.existsUnique_isGeneralizedOUMartingaleLaw`, `ProbabilityTheory.generalizedOULaw`, `ProbabilityTheory.isGeneralizedOUMartingaleLaw_generalizedOULaw`, `ProbabilityTheory.eq_generalizedOULaw_of_isGeneralizedOUMartingaleLaw`, `ProbabilityTheory.IsGeneralizedOUMartingaleLaw.measure_range_ofContinuous`, `ProbabilityTheory.IsGeneralizedOUMartingaleLaw.condExp_cexp_eval`, `ProbabilityTheory.IsGeneralizedOUMartingaleLaw.map_eval_eq_gaussianReal`, `ProbabilityTheory.map_eval_generalizedOULaw_eq_gaussianReal`.
- `\label{thm:spde-nuclear-ou-zero-sharpness}`: `ProbabilityTheory.isGeneralizedOUMartingaleLaw_dirac_zero`, `ProbabilityTheory.existsUnique_isGeneralizedOUMartingaleLaw_zero`, `ProbabilityTheory.not_exists_isGeneralizedOUMartingaleLaw_of_neg`.

**Literature-linked results**

- *theorem, exact match* — Well-posedness, continuous-path concentration, conditional characteristic function formula, Gaussian marginals, and sharpness for the generalized Ornstein–Uhlenbeck martingale problem on nuclear duals. (50 declarations; Holley & Stroock 1978; Mitoma 1983; Walsh 1986)

**Sources**: [Ethier & Kurtz 1986](https://doi.org/10.1002/9780470316658), *Markov Processes*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Holley & Stroock 1978](https://doi.org/10.2977/prims/1195188837), *Generalized Ornstein-Uhlenbeck Processes and Infinite Particle Branching Brownian Motions*; [Mitoma 1983](https://doi.org/10.1214/aop/1176993447), *Tightness of Probabilities on C([0, 1]; Y') and D([0, 1]; Y')*; [Walsh 1986](https://doi.org/10.1007/bfb0074920), *An introduction to stochastic partial differential equations*


### Infinite-Dimensional Ornstein–Uhlenbeck Covariances, Lyapunov Equations, and Invariant Gaussians

`PaperLib.Probability.StochasticPartialDifferentialEquation.OrnsteinUhlenbeck` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticPartialDifferentialEquation/OrnsteinUhlenbeck.lean) · 37 public theorems · 5 definitions · 954 lines

Flags: 2 formalization caveats

This module formalizes covariance operator flows, Hilbert–Schmidt trace regularization, exponential stationarity, infinite-dimensional algebraic Lyapunov uniqueness, and invariant Gaussian probability measures for linear Ornstein–Uhlenbeck evolutions on real Hilbert spaces:

1. **Finite-horizon and stationary covariance forms and operators**: continuous bilinear forms and bounded operators $\langle Q_t x, y \rangle_H = \int_0^t \langle R T_{\mathbb{R}}(s) x, T_{\mathbb{R}}(s) y \rangle_H\,\mathrm{d}s$ and $\langle Q_\infty x, y \rangle_H = \int_0^\infty \langle R T_{\mathbb{R}}(s) x, T_{\mathbb{R}}(s) y \rangle_H\,\mathrm{d}s$ under exponential stability $\Vert T_{\mathbb{R}}(s) \Vert \le M e^{-\gamma s}$ ($\gamma > 0$), with explicit Bochner integrability guards on $(0, \infty)$.
2. **Scalar specialization and non-decay obstruction**: closed-form scalar variance $\frac{\sigma^2}{2\gamma}(1 - e^{-2\gamma t})$ and Mehler stationary variance $\frac{\sigma^2}{2\gamma}$ on $\mathbb{R}$, contrasted with linear variance growth $Q_t = t\,\mathrm{id}_{\mathbb{R}}$ and Lyapunov insolubility for $T = \mathrm{id}_{\mathbb{R}}$.
3. **Positivity, cocycle law, Loewner monotonicity, and Hilbert–Schmidt trace identity**: symmetry, positivity, $Q_{s+t} = Q_s + S(s) Q_t S(s)^*$ ($S(s) = T(s)^*$), Loewner monotonicity, and the separability-free Parseval–Tonelli identity $\sum_{i \in I} \langle Q_t e_i, e_i \rangle_H = \int_0^t \mathcal{E}_{\mathrm{HS}}(S(s) G)\,\mathrm{d}s$ in $[0, \infty]$.
4. **Exponential stationarity, algebraic Lyapunov uniqueness, and invariant Gaussian measures**: operator-norm bounds, geometric convergence $Q_t \to Q_\infty$, fixed-point invariance $S(t) Q_\infty S(t)^* + Q_t = Q_\infty$, existence and uniqueness on $\mathrm{dom}(D)$ for $\langle P D x, y \rangle_H + \langle P x, D y \rangle_H = -\langle R x, y \rangle_H$, centered Gaussian invariance $(S(t)_\# \nu) * \mu_t = \nu$, and shifted-mean non-invariance.

**Main declarations**

- `ProbabilityTheory.ouCovarianceBilin`, `ProbabilityTheory.ouCovarianceOp`, `ProbabilityTheory.stationaryOUCovarianceBilin`, `ProbabilityTheory.stationaryOUCovarianceOp`: finite-horizon and stationary Ornstein–Uhlenbeck covariance bilinear forms and bounded operators.
- `ProbabilityTheory.ouCovarianceOp_add`, `ProbabilityTheory.ouCovarianceOp_mono`, `ProbabilityTheory.tsum_ofReal_inner_ouCovarianceOp_eq_lintegral_hilbertSchmidtEnergy`, `ProbabilityTheory.summable_inner_ouCovarianceOp_iff`: cocycle law, Loewner monotonicity, and Hilbert–Schmidt trace regularization identity.
- `ProbabilityTheory.norm_stationaryOUCovarianceOp_le`, `ProbabilityTheory.norm_stationaryOUCovarianceOp_sub_ouCovarianceOp_le`, `ProbabilityTheory.tendsto_ouCovarianceOp_atTop`, `ProbabilityTheory.adjoint_comp_stationaryOUCovarianceOp_comp_add_ouCovarianceOp`: stationary operator-norm bound, geometric convergence rate, and fixed-point invariance.
- `ProbabilityTheory.stationaryOUCovarianceOp_lyapunov_eq`, `ProbabilityTheory.lyapunov_eq_iff_eq_stationaryOUCovarianceOp`: existence and uniqueness for the infinite-dimensional algebraic Lyapunov equation on `T.generator.domain`.
- `ProbabilityTheory.map_adjoint_conv_eq_self_of_stationaryOUCovarianceOp`, `ProbabilityTheory.map_adjoint_map_add_conv_ne_of_ne`: centered Gaussian invariance under the Ornstein–Uhlenbeck transition step and shifted-mean non-invariance.

**Literature-linked results**

- *theorem, close match* — Hilbert–Schmidt trace regularization, exponential convergence to stationarity, algebraic Lyapunov uniqueness, and invariant centered Gaussian measures for Hilbert-space Ornstein–Uhlenbeck semigroups. (37 declarations; Da Prato, Kwapień & Zabczyk 1988; Da Prato & Zabczyk 1992)

**Sources**: [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Da Prato & Zabczyk 1996](https://doi.org/10.1017/cbo9780511662829), *Ergodicity for Infinite Dimensional Systems*; [Da Prato, Kwapień & Zabczyk 1988](https://doi.org/10.1080/17442508708833480), *Regularity of Solutions of Linear Stochastic Equations in Hilbert Spaces*; [Uhlenbeck & Ornstein 1930](https://doi.org/10.1103/physrev.36.823), *On the Theory of the Brownian Motion*; [Da Prato & Zabczyk 1992](https://doi.org/10.1016/0022-0396(92)90111-y), *Non-explosion, boundedness, and ergodicity for stochastic semilinear equations*


### One-Dimensional Dirichlet Reaction–Diffusion State Spaces, Dissipative Coefficients, and Solutions

`PaperLib.Probability.StochasticPartialDifferentialEquation.ReactionDiffusion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticPartialDifferentialEquation/ReactionDiffusion.lean) · 60 public theorems · 20 definitions · 1,198 lines

Flags: 1 formalization caveat

Functional-analytic state spaces, contractive $L^2$ embedding, Dirichlet sine-series heat semigroup, Nemytskii composition operators, dissipative polynomial-growth and local/global state-Lipschitz coefficient predicates (following Cerrai, *Stochastic Reaction–Diffusion Systems*, 2003), damped mild stochastic convolutions, weak mild solution predicates, and cubic FitzHugh–Nagumo / Ginzburg–Landau and superlinear sharpness witnesses for 1D $r$-component stochastic reaction–diffusion systems with homogeneous Dirichlet boundary conditions on $[0, 1]$, proved under standard Lean axioms.

**Main declarations**

- State spaces, $L^2$ embedding, Dirichlet heat semigroup, and Nemytskii operators: `ProbabilityTheory.RDStateSpace`, `ProbabilityTheory.RDL2Space`, `ProbabilityTheory.norm_rdStateSpace_eq`, `ProbabilityTheory.completeSpace_rdStateSpace`, `ProbabilityTheory.secondCountableTopology_rdStateSpace`, `ProbabilityTheory.separableSpace_rdStateSpace`, `ProbabilityTheory.rdEmbedL2`, `ProbabilityTheory.rdEmbedL2_ae_eq`, `ProbabilityTheory.norm_rdEmbedL2_apply_le`, `ProbabilityTheory.norm_rdEmbedL2_le`, `ProbabilityTheory.injective_rdEmbedL2`, `ProbabilityTheory.dirichletSineMode`, `ProbabilityTheory.integral_dirichletSineMode_mul`, `ProbabilityTheory.dirichletEigenvalue`, `ProbabilityTheory.dirichletHeatKernel`, `ProbabilityTheory.rdHeatSemigroup`, `ProbabilityTheory.rdHeatSemigroupMap`, `ProbabilityTheory.rdNemytskiiEval`, `ProbabilityTheory.rdNemytskiiMap`.
- Dissipative polynomial-growth and state-Lipschitz coefficient predicates: `ProbabilityTheory.IsDissipativePolyRDCoeffs`, `ProbabilityTheory.IsLocallyLipschitzRDCoeffs`, `ProbabilityTheory.IsGloballyLipschitzRDCoeffs`, `ProbabilityTheory.IsGloballyLipschitzRDCoeffs.isLocallyLipschitzRDCoeffs`.
- Mild stochastic convolutions, weak mild solutions, and cubic/sharpness witnesses: `ProbabilityTheory.memℓp_rdSineCouplingSeq`, `ProbabilityTheory.rdSineCouplingVec`, `ProbabilityTheory.IsReactionDiffusionMildConv`, `ProbabilityTheory.isReactionDiffusionMildConv_zero`, `ProbabilityTheory.isReactionDiffusionMildConv_sub`, `ProbabilityTheory.IsReactionDiffusionFeedbackSolution`, `ProbabilityTheory.continuous_sub_of_isReactionDiffusionFeedbackSolution`, `ProbabilityTheory.tendsto_rdExitProb_zero`, `ProbabilityTheory.IsReactionDiffusionMildSolution`, `ProbabilityTheory.exists_isDissipativePolyRDCoeffs_cubic`, `ProbabilityTheory.not_isDissipativePolyRDCoeffs_superlinear_pos`.

**Literature-linked results**

- *theorem, close match* — Separability, contractive Dirichlet heat smoothing, Nemytskii continuity and growth bounds, and FitzHugh–Nagumo / Ginzburg–Landau dissipative polynomial witnesses. (60 declarations; Cerrai 2003; Cerrai & Röckner 2004; Walsh 1986)

**Sources**: [Cerrai 2001](https://doi.org/10.1007/b80743), *Second Order PDE's in Finite and Infinite Dimension*; [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Cerrai 2003](https://doi.org/10.1007/s00440-002-0230-6), *Stochastic reaction-diffusion systems with multiplicative noise and non-Lipschitz reaction term*; [Cerrai & Röckner 2004](https://doi.org/10.1214/aop/1079021473), *Large deviations for stochastic reaction-diffusion systems with multiplicative noise and non-Lipschitz reaction term*; [Walsh 1986](https://doi.org/10.1007/bfb0074920), *An introduction to stochastic partial differential equations*


### Spectral Damping, Fractional Semigroup Integrals, and Factorization Bounds

`PaperLib.Probability.StochasticPartialDifferentialEquation.SpectralDamping` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticPartialDifferentialEquation/SpectralDamping.lean) · 33 public theorems · 3 definitions · 1,064 lines

Flags: 1 formalization caveat

Spectral damping, heat-trace decay, Parseval Hilbert–Schmidt estimates for symmetric operators on embedded Banach spaces, damped fractional-power semigroup integrals, Hölder–damping exponent selection, compactness of spectral heat semigroups, and Da Prato–Zabczyk / Burgers convolution $L^p \to L^\infty$ factorization bounds on real Hilbert spaces under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.HasSpectralSummabilityGap`: eigenvalue spectral summability gap predicate ($0 < c \le \lambda_k$, $0 < \eta_0 < 1$, $\sum_k \lambda_k^{-(1-\eta)} < \infty$ for $\eta \in (0, \eta_0)$) with `_def`, `_iff`, `pos_at`, `nonneg_at`, `tendsto_atTop`, positive 1D Dirichlet Laplacian witness (`hasSpectralSummabilityGap_dirichletLaplacian`), and negative constant-spectrum witness (`not_hasSpectralSummabilityGap_const`).
- `ProbabilityTheory.rpow_mul_rpow_le_add`, `ProbabilityTheory.exp_neg_two_mul_le_rpow`, `ProbabilityTheory.HasSpectralSummabilityGap.exists_damped_trace_bound`, `ProbabilityTheory.HasSpectralSummabilityGap.exists_integrated_damped_trace_bound`: damped spectral heat-trace decay and singular time-integrated trace bounds.
- `ProbabilityTheory.tsum_inner_sq_eq_norm_sq_of_symm`, `ProbabilityTheory.norm_sq_apply_le_of_norm_le`, `ProbabilityTheory.tsum_norm_sq_damped_spectralSemigroupOp_le`: Parseval Hilbert–Schmidt bounds for symmetric bounded operators on embedded Banach spaces.
- `ProbabilityTheory.norm_spectralWeightedSemigroup_le_exact`, `ProbabilityTheory.integral_exp_neg_mul_norm_spectralWeightedSemigroup_le`, `ProbabilityTheory.integral_exp_neg_mul_le_inv`: exact fractional-power smoothing constant $(\vartheta / e)^\vartheta t^{-\vartheta}$ and damped Abel–Laplace integral bounds.
- `ProbabilityTheory.exists_holder_damping_exponents`, `ProbabilityTheory.exists_burgers_holder_damping_exponents`: Hölder–damping exponent selection.
- `ProbabilityTheory.isCompactOperator_spectralSemigroupOp`, `ProbabilityTheory.factorizationOp`, `ProbabilityTheory.norm_factorizationOp_rpow_le`, `ProbabilityTheory.burgersConvOp`, `ProbabilityTheory.norm_burgersConvOp_rpow_le`, `ProbabilityTheory.witness_spectralDamping_l2`: compactness of `HilbertBasis.spectralSemigroupOp`, $L^p \to L^\infty$ factorization and Burgers convolution operator bounds, and a nontrivial $\ell^2(\mathbb{N}, \mathbb{R})$ witness.

**Literature-linked results**

- *theorem, close match* — Dirichlet Laplacian spectral gap witness, Parseval Hilbert–Schmidt bounds, fractional semigroup kernel integrals, compactness, and L^p-to-L^∞ factorization bounds. (33 declarations; Da Prato, Kwapień & Zabczyk 1988; Da Prato, Debussche & Temam 1994)

**Sources**: [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Prévôt & Röckner 2007](https://doi.org/10.1007/978-3-540-70781-3), *A Concise Course on Stochastic Partial Differential Equations*; [Da Prato, Kwapień & Zabczyk 1988](https://doi.org/10.1080/17442508708833480), *Regularity of Solutions of Linear Stochastic Equations in Hilbert Spaces*; [Da Prato, Debussche & Temam 1994](https://doi.org/10.1007/bf01194987), *Stochastic Burgers' equation*


### Analytic Spectral Semigroups, Galerkin Projections, and Exponential Moments

`PaperLib.Probability.StochasticPartialDifferentialEquation.SpectralGalerkin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticPartialDifferentialEquation/SpectralGalerkin.lean) · 69 public theorems · 6 definitions · 1,271 lines

Flags: 3 formalization caveats

Analytic spectral heat semigroups, finite-mode spectral Galerkin projections, parabolic fractional smoothing, temporal Hölder and integrated Parseval estimates, conditional exponential moment telescoping, and finite-mode Gaussian exponential and polynomial moments on real Hilbert spaces.

**Main declarations**

- `HilbertBasis`: `spectralSemigroupOp`, `spectralSemigroup`, `galerkinProj`, `galerkinSubspace`, `spectralSmoothingConst`, `spectralWeightedSemigroup`, fractional Galerkin tail bounds, parabolic smoothing, temporal fractional Hölder bounds, and integrated Parseval bounds.
- `ProbabilityTheory`: `integral_exp_le_of_condExp_le`, `integral_exp_le_rpow_mul_exp_geom`, `integral_exp_le_max_mul_exp_div`, `integrable_exp_mul_sq_of_hasLaw_gaussianReal`, `integral_exp_mul_sq_le_of_hasLaw_gaussianReal`, `integrable_exp_mul_norm_sq_sum_basis`, `integral_exp_mul_norm_sq_sum_basis_le`, `memLp_two_mul_of_integrable_exp_norm_sq`, `integral_norm_pow_two_mul_le_of_integrable_exp_norm_sq`.
- Witnesses: `HilbertBasis.witness_spectralGalerkin_l2`.

**Literature-linked results**

- *theorem, close match* — Self-adjoint contraction semigroup properties, fractional Galerkin tail rates, parabolic smoothing inequalities, temporal Hölder bounds, and Gaussian exponential moments. (70 declarations; Jentzen & Kloeden 2009; Yan 2005; Da Prato, Kwapień & Zabczyk 1988)

**Sources**: [Lord, Powell & Shardlow 2014](https://doi.org/10.1017/cbo9781139017329), *An Introduction to Computational Stochastic PDEs*; [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Jentzen & Kloeden 2009](https://doi.org/10.1098/rspa.2008.0325), *Overcoming the order barrier in the numerical approximation of stochastic partial differential equations with additive space–time noise*; [Yan 2005](https://doi.org/10.1137/040605278), *Galerkin Finite Element Methods for Stochastic Parabolic Partial Differential Equations*; [Da Prato, Kwapień & Zabczyk 1988](https://doi.org/10.1080/17442508708833480), *Regularity of Solutions of Linear Stochastic Equations in Hilbert Spaces*


### Modal Stochastic Heat Equations, Dimension Thresholds, and Temporal Regularity

`PaperLib.Probability.StochasticPartialDifferentialEquation.SpectralHeat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticPartialDifferentialEquation/SpectralHeat.lean) · 31 public theorems · 4 definitions · 890 lines

Flags: 3 formalization caveats

This module formalizes spectral trace regularity, Weyl spatial-dimension thresholds under cylindrical space-time white noise, exact one-dimensional Sturm–Liouville Dirichlet traces, and Gaussian hypercontractive Kolmogorov temporal regularity exponents for diagonalizable linear stochastic heat and fractional parabolic equations:

1. **Modal stochastic heat variances and fractional spectral noise sums**: finite-horizon modal variances $v_k(t) = q_k \frac{1 - e^{-2\lambda_k t}}{2\lambda_k}$, stationary modal variances $v_k(\infty) = \frac{q_k}{2\lambda_k}$, the temporal Hölder constant $C_\theta = \frac{1 + 2^\theta}{2}$, and the extended-real fractional spectral noise sum $\mathcal{S}_\theta(\lambda, q) = \sum_{k=0}^\infty q_k \lambda_k^{\theta - 1} \in [0, \infty]$.
2. **Equivalence of finite-horizon and stationary trace regularity and diagonal $\ell^2$ bridge**: uniform two-sided comparison $(1 - e^{-2\lambda_* t}) v_k(\infty) \le v_k(t) \le v_k(\infty)$ under $\lambda_k \ge \lambda_* > 0$, equivalence of finite-horizon and stationary trace summability for every $t > 0$, and coordinatewise identification of the infinite-dimensional Ornstein–Uhlenbeck covariance operators $Q_t$ and $Q_\infty$ on $\ell^2(\mathbb{N}, \mathbb{R})$.
3. **Sharp Weyl spatial-dimension threshold and Sturm–Liouville Dirichlet trace**: under cylindrical white noise ($q_k = 1$) and Weyl power-law bounds $c_1 (k + 1)^{2\alpha / d} \le \lambda_k \le c_2 (k + 1)^{2\alpha / d}$, modal trace summability holds if and only if $d < 2\alpha$; for the second-order stochastic heat equation ($\alpha = 1$), summability holds if and only if $d = 1$ (with exact stationary Dirichlet trace $\ell^2 / 12$ on $(0, \ell)$) and fails for every $d \ge 2$.
4. **Fractional temporal increment bounds and Gaussian Kolmogorov continuity**: exponential interpolation inequalities $1 - e^{-x} \le x^\theta$ and $1 - e^{-2x} \le 2^\theta x^\theta$ for $\theta \in (0, 1]$, modal increment variance bounds controlled by $C_\theta (t - s)^\theta \sum_k q_k \lambda_k^{\theta - 1}$, even-moment hypercontractivity and `ProbabilityTheory.IsKolmogorovProcess` with exponents $(2m, m\theta)$ for linear observables of Hilbert-space processes with centered Gaussian increments, and the sharp $\theta < 1/2$ temporal regularity threshold on $(0, \ell)$.

**Main declarations**

- `ProbabilityTheory.modalHeatVariance`, `ProbabilityTheory.stationaryModalHeatVariance`, `ProbabilityTheory.spectralHolderConst`, `ProbabilityTheory.spectralNoiseSum`: modal finite-time and stationary variances, temporal Hölder constant, and extended-real fractional spectral sum.
- `ProbabilityTheory.summable_modalHeatVariance_iff_stationary`, `ProbabilityTheory.ouCovarianceOp_ofLpMultiplication_diagonalCLM_apply`, `ProbabilityTheory.stationaryOUCovarianceOp_ofLpMultiplication_diagonalCLM_apply`: trace-class regularity equivalence and coordinatewise Ornstein–Uhlenbeck covariance formulas on $\ell^2(\mathbb{N}, \mathbb{R})$.
- `ProbabilityTheory.summable_modalHeatVariance_weyl_iff`, `ProbabilityTheory.summable_modalHeatVariance_secondOrder_iff`, `ProbabilityTheory.hasSum_stationaryModalHeatVariance_dirichletLaplacian`, `ProbabilityTheory.tsum_stationaryModalHeatVariance_dirichletLaplacian`: sharp $d < 2\alpha$ and $d = 1$ dimension thresholds and exact $\ell^2 / 12$ Dirichlet trace.
- `ProbabilityTheory.tsum_modalHeatIncrement_le`, `ProbabilityTheory.integral_abs_inner_sub_pow_two_mul_le`, `ProbabilityTheory.isKolmogorovProcess_inner_of_isGaussian_sub`, `ProbabilityTheory.summable_rpow_dirichletLaplacian_iff`: fractional increment series bound, Gaussian hypercontractive $(2m)$-th moment estimate, Kolmogorov continuity condition, and 1D temporal regularity regime $\theta < 1/2$.

**Literature-linked results**

- *theorem, close match* — Stationary convergence of modal variances, 1D Dirichlet trace convergence vs higher-dimensional cylindrical white-noise blowup, and Kolmogorov temporal regularity exponents. (31 declarations; Walsh 1986; Da Prato, Kwapień & Zabczyk 1988; Jentzen & Kloeden 2009)

**Sources**: [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Lord, Powell & Shardlow 2014](https://doi.org/10.1017/cbo9781139017329), *An Introduction to Computational Stochastic PDEs*; [Walsh 1986](https://doi.org/10.1007/bfb0074920), *An introduction to stochastic partial differential equations*; [Da Prato, Kwapień & Zabczyk 1988](https://doi.org/10.1080/17442508708833480), *Regularity of Solutions of Linear Stochastic Equations in Hilbert Spaces*; [Jentzen & Kloeden 2009](https://doi.org/10.1098/rspa.2008.0325), *Overcoming the order barrier in the numerical approximation of stochastic partial differential equations with additive space–time noise*


### Hilbert-Space Covariance Regularity, $Q$-Wiener Processes, and the Elementary Itô Isometry

`PaperLib.Probability.StochasticPartialDifferentialEquation.WienerIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticPartialDifferentialEquation/WienerIntegral.lean) · 46 public theorems · 3 definitions · 997 lines

This module develops infinite-dimensional Gaussian stochastic calculus on real Hilbert spaces: the Parseval–Tonelli covariance trace identity, filtered $Q$-Wiener processes, scalar/rank-one pre-Brownian bridges, linear pushforwards, cylindrical white-noise obstructions, and the elementary operator-valued Hilbert-space Itô stochastic integral with its Hilbert–Schmidt isometry.

**Main declarations**

- `ProbabilityTheory.IsFilteredQWiener`, `ProbabilityTheory.elementaryStochasticIntegral`: filtered $Q$-Wiener process predicate and pathwise elementary operator-valued stochastic integral.
- `ProbabilityTheory.isFilteredQWiener_id_real_iff`, `TauCeti.Probability.IsFilteredPreBrownianReal.isFilteredQWiener_smul`: scalar pre-Brownian equivalence and rank-one Hilbert-space embedding.
- `ProbabilityTheory.hasSum_inner_covarianceOperator`, `ProbabilityTheory.summable_inner_covarianceOperator`, `ProbabilityTheory.tsum_inner_covarianceOperator`: Parseval–Tonelli covariance trace identity.
- `ProbabilityTheory.IsFilteredQWiener.integral_norm_sub_sq`, `ProbabilityTheory.IsFilteredQWiener.summable_inner_of_lt`, `ProbabilityTheory.not_exists_isFilteredQWiener_id_of_not_finiteDimensional`, `ProbabilityTheory.not_exists_isFilteredQWiener_id_lp_nat`: increment second-moment trace, finite-trace necessity, and cylindrical white-noise non-existence.
- `ProbabilityTheory.IsFilteredQWiener.comp_clm`, `ProbabilityTheory.IsFilteredQWiener.hilbertSchmidtEnergy_comp_ne_top`, `ProbabilityTheory.IsFilteredQWiener.integral_norm_comp_sub_sq`: linear pushforward and Hilbert–Schmidt increment identity.
- `ProbabilityTheory.IsSimplePredictableStep`, `ProbabilityTheory.IsFilteredQWiener.memLp_elementaryStochasticIntegral`, `ProbabilityTheory.IsFilteredQWiener.integral_elementaryStochasticIntegral_eq_zero`, `ProbabilityTheory.IsFilteredQWiener.integral_inner_step_sub_eq_zero`, `ProbabilityTheory.IsFilteredQWiener.integral_norm_elementaryStochasticIntegral_sq`: simple predictable steps, $L^2$ integrability, mean-zero orthogonality, and elementary Itô isometry.

**Literature-linked results**

- *theorem, close match* — Parseval–Tonelli covariance trace identity, scalar projection Brownian bridges, infinite-dimensional identity-covariance obstruction, and the Hilbert–Schmidt elementary Itô isometry. (46 declarations; Da Prato, Kwapień & Zabczyk 1988; Dalang 1999; Walsh 1986)

**Sources**: [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Prévôt & Röckner 2007](https://doi.org/10.1007/978-3-540-70781-3), *A Concise Course on Stochastic Partial Differential Equations*; [Liu & Röckner 2015](https://doi.org/10.1007/978-3-319-22354-4), *Stochastic Partial Differential Equations: An Introduction*; [Da Prato, Kwapień & Zabczyk 1988](https://doi.org/10.1080/17442508708833480), *Regularity of Solutions of Linear Stochastic Equations in Hilbert Spaces*; [Dalang 1999](https://doi.org/10.1214/ejp.v4-43), *Extending the Martingale Measure Stochastic Integral With Applications to Spatially Homogeneous S.P.D.E.'s*; [Walsh 1986](https://doi.org/10.1007/bfb0074920), *An introduction to stochastic partial differential equations*


