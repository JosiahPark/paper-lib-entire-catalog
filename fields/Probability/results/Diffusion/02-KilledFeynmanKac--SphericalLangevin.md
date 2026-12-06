# Diffusion — KilledFeynmanKac – SphericalLangevin

Area `PaperLib.Probability.Diffusion` of DeepMind's PaperLib: 207 modules, 5,641 public theorems, 970 definitions. This file is part 2 of 3 (84 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `KilledFeynmanKac` | 45 | Killed Feynman–Kac Semigroups, Law Invariance, Continuity, and Chapman–Kolmogorov Identity |
| `LampertiTransform` | 55 | The Lamperti Transform, Generator Intertwining, and Geometric Brownian Realizations |
| `LangevinFokkerPlanck/Basic` | 33 | Overdamped Langevin Fokker–Planck Operators, Elliptic Uniqueness, and Parabolic Positivity |
| `LangevinFokkerPlanck/Uniqueness` | 10 | Stationary and Parabolic Uniqueness for Overdamped Langevin Fokker–Planck Equations |
| `LinearDiffusion` | 24 | Correlated Wiener Processes, Linear Diffusions, and Matrix-Valued Itô Integrals |
| `LocalAdditiveSDE` | 34 | Local Pathwise Additive SDEs, Non-Explosion Bounds, and Bounded-Interval Lamperti Lifts |
| `LocalNeumannLift` | 3 | Local Screened Neumann $C^2_c$ Lifts on Possibly Unbounded $C^{2,\alpha}$ Domains |
| `LogConcaveGibbs` | 12 | Log-Concave Gibbs Measures, Gradient Moments, Ball Averaging, and Neighbor Counts |
| `MalaDiscrepancy` | 6 | MALA Detailed Balance and $n$-Step ULA Discrepancy Bounds |
| `MartingaleFactorization` | 1 | Self-Contained `ℱ₀`-Weighted Martingale CLT Under Fourth-Moment Control |
| `MartingaleProblem` | 63 | The Stroock–Varadhan Martingale Problem, Dynkin's Formula, and Brownian Realizations |
| `MartingaleTightness` | 13 | Martingale Tightness for Bounded-Coefficient Diffusions |
| `McKeanVlasov` | 48 | McKean–Vlasov Stochastic Differential Equations and Interacting Particle Systems |
| `MeanFieldFlow/AveragedDissipation` | 4 | Time-Averaged Entropy Dissipation Along Positive-Time Regular Flows |
| `MeanFieldFlow/Basic` | 56 | Multi-Player Pairwise Interactions, Cross-Hessian, and Uniform Constants on Flat Tori |
| `MeanFieldFlow/Dissipation` | 26 | Proximal-Gibbs Densities, $W_1$ Gradient Bounds, and Entropy Dissipation |
| `MeanFieldFlow/Flow` | 50 | Proximal-Gibbs Measures, Time-Averaged Mean-Field Flows, and Stationary Witness |
| `MetastableRenewal` | 30 | Metastable Markov Renewal Excursions, Uniform Integrability, Hierarchy Absorption, and Scaling |
| `MuckenhouptPoincare` | 77 | Invariant Densities, Muckenhoupt–Poincaré Inequality, and Asymptotic Variance for 1D Diffusions |
| `MultivariateOUErgodic` | 6 | Stationary Path-Space Measure, Ergodicity, and Birkhoff Theorem for OU Diffusions |
| `MultivariateOULaw` | 15 | Canonical Path-Space Law, Feller Property, and Gaussian Marginals for OU Diffusions |
| `MultivariateOUPathwise` | 11 | Pathwise Multivariate Ornstein–Uhlenbeck Diffusions |
| `MultivariateOUStability` | 13 | Invariant-Measure Uniqueness, Non-Hurwitz Instability, and Isotropic OU Laws |
| `MultivariateOUStationary` | 29 | Stationary Distributions, Lyapunov Convergence, and Invariance for OU Diffusions |
| `MultivariateOrnsteinUhlenbeck` | 44 | Multivariate Affine Ornstein–Uhlenbeck Semigroups and Transition Kernels |
| `NeumannPathUniqueness` | 7 | Uniqueness of Reflected Brownian Path-Law Families via Screened Neumann Resolvent |
| `NoncompactAdjoint` | 13 | Non-Compact Generator-Adjoint Vanishing and Cutoff-Commutator Criteria |
| `OrnsteinUhlenbeck` | 36 | Ornstein–Uhlenbeck Transition Kernel, Mehler Specialization, and Reversible Invariance |
| `OrnsteinUhlenbeckCovariance` | 17 | Pathwise Ornstein–Uhlenbeck Process: Wiener Integral, Covariance, Gaussianity, and Markov Law |
| `OrnsteinUhlenbeckSmoothing/Basic` | 44 | Multivariate Ornstein--Uhlenbeck Smoothing and Reverse Conditional Laws |
| `OrnsteinUhlenbeckSmoothing/MehlerRegularity` | 8 | Mehler Integration-by-Parts Higher-Derivative $L^2$ Regularity |
| `OrnsteinUhlenbeckSmoothing/MehlerSemigroup` | 35 | Multivariate Ornstein--Uhlenbeck (Mehler) Semigroup and Generator |
| `OrnsteinUhlenbeckSmoothing/ReverseMoments` | 16 | Reverse Kernel Fourth-Moment Control and Second-Order Witnesses |
| `OrnsteinUhlenbeckSmoothing/SecondOrderTweedie` | 37 | Second-Order Multivariate Tweedie Identity and OU Log-Hessian |
| `OrnsteinUhlenbeckSmoothing/SemigroupPropagation` | 9 | Ornstein--Uhlenbeck Channel Semigroup and Score Propagation |
| `OrnsteinUhlenbeckSmoothing/TiltMoments` | 25 | Exponential-Quadratic-Linear Tilts and Moment Integrability |
| `OrnsteinUhlenbeckSmoothing/TransportPerturbation` | 17 | Smoothed-Measure Transport Perturbation along the Ornstein--Uhlenbeck Flow |
| `OrnsteinUhlenbeckSmoothing/Tweedie` | 13 | Multivariate Tweedie Formula and Gaussian Smoothing Witness |
| `OverdampedLangevin` | 40 | Overdamped Langevin SDEs, Synchronous Coupling, and Moment Bounds |
| `OverdampedLangevinInvariance` | 6 | Stationary Gibbs Invariance for Overdamped Langevin Diffusions |
| `OverdampedLangevinSDE` | 74 | Overdamped Langevin SDE: Generators, Adjoints, Coupled Operators, and Envelope Bounds |
| `OverdampedLangevinTorus` | 45 | Overdamped Langevin Dynamics on the Flat Torus |
| `ParabolicGenerator` | 41 | Euclidean Parabolic Diffusion Generators and the Langevin Bochner Identity |
| `PathSpaceDuhamel` | 35 | Half-Line Continuous-Path Convergence, Varying-Space Skorokhod Transfer, and the Duhamel Map |
| `PathwiseReflectedSDE` | 69 | Pathwise Two-Barrier Reflected Additive-Noise SDEs |
| `PathwiseStationaryOU` | 27 | Pathwise Stationary Ornstein–Uhlenbeck Flow Bridges and Pullback Energy Integrals |
| `PhaseFokkerPlanck` | 50 | Periodic Phase-Difference Fokker–Planck Theory |
| `PoincareSpectralGap` | 12 | Poincaré-to-Spectral-Gap Exponential Decay for 1D Ergodic Feller Diffusions |
| `PoissonBracket` | 14 | One-Dimensional Diffusion Poisson Equation and Stationary Continuous-Bracket Martingale |
| `PolygonalBrownianInvariance` | 3 | Two-Dimensional Polygonal Brownian Invariance and Duhamel Pushforward |
| `PolygonalTightness` | 22 | Discrete Burkholder 4th-Moment Inequality and Polygonal Martingale Tightness |
| `PolyharmonicExit` | 58 | Polyharmonic Heat Kernels, Killed Exit Series, and Gaussian Sub-Markov Base Case |
| `ProjectedDiffusion` | 44 | Projected Diffusion Generators, Marginal Invariance, and Block Fokker–Planck Adjoints |
| `PropagationOfChaos/Basic` | 14 | Classical Propagation of Chaos and Empirical Tightness |
| `PropagationOfChaos/Conditional` | 13 | Conditional Propagation of Chaos on Polish Borel Spaces |
| `PropagationOfChaos/EmpiricalPairing` | 10 | Exponential-Moment Uniform Integrability and Empirical Pairing Weak Convergence |
| `PropagationOfChaos/Examples` | 12 | Non-Vacuity Witnesses for Propagation of Chaos Predicates |
| `PropagationOfChaos/ExchangeableSample` | 28 | Finite Exchangeability, Sampling With/Without Replacement, and Conditional Slutsky |
| `PropagationOfChaos/RandomHolder` | 26 | Random-Subset Hölder Inequalities and Inverse-Cardinality Moments |
| `RayleighSharpness` | 17 | Non-Compact Ornstein–Uhlenbeck Witnesses and the Rayleigh Logarithmic Counterexample |
| `RectifiedFlow/CovarianceDynamics` | 14 | Eldan Covariance Dynamics and Rectified Flow Trace-Cube Bounds |
| `RectifiedFlow/CoveringCovariance` | 23 | Metric-Entropy Typical Sets and Posterior Covariance Trace Bounds |
| `RectifiedFlow/Defs` | 102 | Rectified Flow Linear Interpolation Channel, Posterior, and Tweedie Identities |
| `RectifiedFlow/FokkerPlanck` | 14 | Stochastic Localization Law, Disintegration, and Fokker–Planck Generator |
| `RectifiedFlow/SteinScoreError` | 5 | Multivariate Gaussian Stein Identities and Rectified Flow Score-Error Bounds |
| `RectifiedFlow/TiltCalculus` | 51 | Exponential-Quadratic-Linear Tilt Calculus and Backward Heat Identities |
| `ReflectedBrownianMotion` | 54 | Reflected Brownian Motion and the Skorokhod Problem on Smooth Domains |
| `ReflectedLangevin/EntropyDissipation` | 8 | Weighted Sobolev $H^1(\mu)$, Positive-Time De Bruijn Dissipation, and Entropy Decay |
| `ReflectedLangevin/SynchronousCoupling` | 33 | Convex Normal Cones, Constrained Gibbs Laws, and Local-Time Synchronous Coupling |
| `ReflectedLangevin/WassersteinExamples` | 8 | Deterministic Contractive Semigroups, Weyl Chambers, and Wasserstein Bounds |
| `ReflectedPiecewiseSDE` | 17 | Reflected Piecewise-Continuous SDEs via Time-Changed Skorokhod Reflection |
| `ReverseOUConvergence` | 8 | Early-Stopping Regularity and Relative-Stepsize Grids for Discretized Reverse-OU |
| `ReversibleBernstein` | 3 | Bernstein Concentration for Stationary Reversible 1D Ergodic Diffusions |
| `ReversibleDiffusion` | 2 | Detailed-Balance Reversibility for 1D Ergodic Feller Diffusions |
| `RiemannianBrownian` | 71 | Riemannian Brownian Motion, Explosion Time, and Geodesic Ball Volume |
| `RiemannianBrownianExistence` | 3 | Existence and Non-Explosion Promotion of Riemannian Brownian Motion |
| `ScaleFluctuation` | 36 | Regular Diffusion Scale Triples and Perturbed Sub-Gaussian Rate Functionals |
| `ScaleSpeed` | 72 | Feller's Scale Function, Speed Measure, Boundary Exit Potentials, and Green Kernels |
| `SchwartzPolynomialGrowth` | 132 | Polynomial Lyapunov Weights, Weighted Supremum Spaces, and Smooth Polynomial-Growth Observables |
| `ShiftScaleSemigroup` | 19 | Shift-Scale Semigroup Propagation, Singular Feynman–Kac Identity, and Hard-Set Non-Exponentiality |
| `SkorokhodProjection` | 16 | Deterministic Multidimensional Skorokhod Reflection Map on $C^{2,\alpha}$ Domains |
| `SkorokhodWienerLaw` | 5 | Multidimensional Wiener Pushforward of the Skorokhod Map and Reflected Brownian Existence |
| `SlowPathTightness` | 1 | Uniform Path-Space Tightness for Bounded-Coefficient Slow Diffusions |
| `SphericalLangevin` | 86 | Spherical Langevin Dynamics, Generators, and Ergodic Statistics |

### Killed Feynman–Kac Semigroups, Law Invariance, Continuity, and Chapman–Kolmogorov Identity

`PaperLib.Probability.Diffusion.KilledFeynmanKac` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/KilledFeynmanKac.lean) · 45 public theorems · 6 definitions · 1,281 lines

This module develops the foundational semigroup theory of killed Feynman–Kac operators associated with multivariate additive-noise SDEs `dX_t = φ₁(X_t) dt + (diffSqrt A) dW_t` (`A.PosSemidef`, globally Lipschitz drift `φ₁`) on `Euc(d) = EuclideanSpace ℝ (Fin d)`:

1. **Extended exponential, zero indicator, occupation penalty, and killed Feynman–Kac semigroups**: `PaperLib.ProbabilityTheory.expExt`, `PaperLib.ProbabilityTheory.deltaZeroIndicator`, `PaperLib.ProbabilityTheory.occupationPenalty`, `PaperLib.ProbabilityTheory.killedFeynmanKac`, and `PaperLib.ProbabilityTheory.killedFeynmanKacExt` with their `_def`, `_apply`, positivity, bound, measurability, continuity, and bridge APIs.
2. **Measurability, law invariance, joint space-time continuity, and Chapman–Kolmogorov semigroup**: `PaperLib.ProbabilityTheory.measurable_intervalIntegral_pathwiseFlow`, `PaperLib.ProbabilityTheory.killedFeynmanKac_eq_integral_of_isStandardBrownianVec`, `PaperLib.ProbabilityTheory.killedFeynmanKac_eq_integral_of_isAdditiveNoiseProcess`, `PaperLib.ProbabilityTheory.killedFeynmanKacExt_eq_integral_of_isStandardBrownianVec`, `PaperLib.ProbabilityTheory.continuous_uncurry_killedFeynmanKac`, `PaperLib.ProbabilityTheory.continuousOn_killedFeynmanKac_time`, `PaperLib.ProbabilityTheory.killedFeynmanKac_add`, and `PaperLib.ProbabilityTheory.killedFeynmanKac_add_comm`.

**Public declarations** (extracted from source; the module docstring lists none)

`expExt`, `expExt_def`, `expExt_top`, `expExt_zero`, `expExt_ofReal`, `expExt_nonneg`, `expExt_le_one`, `expExt_antitone`, `continuous_expExt`, `measurable_expExt`, `tendsto_expExt_of_tendsto`, `deltaZeroIndicator`, `deltaZeroIndicator_def`, `deltaZeroIndicator_zero`, `deltaZeroIndicator_of_ne_zero`, `deltaZeroIndicator_nonneg`, `deltaZeroIndicator_le_one`, `measurable_deltaZeroIndicator`, `occupationPenalty`, `occupationPenalty_def`, `occupationPenalty_apply`, `occupationPenalty_zero_left`, `occupationPenalty_of_pos`, `occupationPenalty_of_le_zero`, `occupationPenalty_indicator`, `measurable_occupationPenalty`, `killedFeynmanKac`, `killedFeynmanKac_def`, `killedFeynmanKac_apply`, `killedFeynmanKac_zero`, `killedFeynmanKac_q_zero`, `killedFeynmanKac_nonneg`, `abs_killedFeynmanKac_le`, `abs_killedFeynmanKac_le_exp`, `killedFeynmanKacExt`, `killedFeynmanKacExt_def`, `killedFeynmanKacExt_apply`, `killedFeynmanKacExt_zero`, `killedFeynmanKacExt_q_zero`, `killedFeynmanKacExt_nonneg` …

**Sources**: [Kac 1949](https://doi.org/10.1090/s0002-9947-1949-0027960-x), *On Distributions of Certain Wiener Functionals*; [Kopec 2014](https://doi.org/10.1093/imanum/dru016), *Weak backward error analysis for overdamped Langevin processes*; [Hudson & Li 2020](https://doi.org/10.1137/18m1222533), *Coarse-Graining of Overdamped Langevin Dynamics via the Mori-Zwanzig Formalism*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Stroock & Varadhan 1997](https://doi.org/10.1007/3-540-28999-2), *Multidimensional Diffusion Processes*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*


### The Lamperti Transform, Generator Intertwining, and Geometric Brownian Realizations

`PaperLib.Probability.Diffusion.LampertiTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/LampertiTransform.lean) · 55 public theorems · 6 definitions · 829 lines

This module formalizes Lamperti's variance-stabilizing coordinate transformation for one-dimensional diffusions with strictly positive $C^1$ volatility, its global order-isomorphism and inverse $C^2$ regularity theory, exact Itô generator intertwining with unit-volatility diffusions, equivalence of Stroock–Varadhan martingale problems across the Lamperti diffeomorphism, and the martingale-problem realization of geometric Brownian motion:

1. **Lamperti transform and local $C^2$ regularity** (`ProbabilityTheory.lampertiTransform`, `ProbabilityTheory.hasDerivAt_lampertiTransform`, `ProbabilityTheory.deriv_lampertiTransform`, `ProbabilityTheory.deriv_deriv_lampertiTransform`, `ProbabilityTheory.contDiff_lampertiTransform`, `ProbabilityTheory.strictMono_lampertiTransform`): anchored integral $\Lambda(x) = \int_{x_0}^x \sigma(u)^{-1}\,\mathrm{d}u$, pointwise derivatives $\Lambda'(x) = 1/\sigma(x) > 0$ and $\Lambda''(x) = -\sigma'(x)/\sigma(x)^2$, $C^2(\mathbb{R})$ smoothness, and strict monotonicity assuming only $\sigma \in C^1(\mathbb{R})$ and $\sigma > 0$.
2. **Global order isomorphism, inverse $C^2$ regularity, and reduced drift** (`ProbabilityTheory.tendsto_lampertiTransform_atTop`, `ProbabilityTheory.tendsto_lampertiTransform_atBot`, `ProbabilityTheory.surjective_lampertiTransform`, `ProbabilityTheory.lampertiOrderIso`, `ProbabilityTheory.lampertiOrderIsoOfBounded`, `ProbabilityTheory.lampertiInv`, `ProbabilityTheory.lampertiReducedDrift`, `ProbabilityTheory.deriv_lampertiOrderIso_symm`, `ProbabilityTheory.deriv_deriv_lampertiOrderIso_symm`, `ProbabilityTheory.contDiff_lampertiOrderIso_symm`): divergence at $\pm\infty$ under upper bounds on $\sigma$, surjectivity via the intermediate value theorem, global order isomorphism $\Lambda : \mathbb{R} \simeq_o \mathbb{R}$, $C^2(\mathbb{R})$ inverse $\Psi = \Lambda^{-1}$ with $\Psi' = \sigma \circ \Psi$ and $\Psi'' = (\sigma \cdot \sigma') \circ \Psi$, and the Lamperti reduced drift $\tilde{b}(y) = b(\Psi(y))/\sigma(\Psi(y)) - \frac{1}{2}\sigma'(\Psi(y))$.
3. **Itô generator intertwining** (`ProbabilityTheory.itoGenerator_comp_lampertiTransform_of_eq`, `ProbabilityTheory.itoGenerator_comp_lampertiTransform`, `ProbabilityTheory.itoGenerator_unit_comp_lampertiOrderIso_symm`, `ProbabilityTheory.itoGenerator_comp_lampertiTransform_of_bounded`, `ProbabilityTheory.itoGenerator_unit_comp_lampertiOrderIsoOfBounded_symm`): local and global intertwining $\mathcal{A}_{b,\sigma}(g \circ \Lambda) = (\mathcal{A}_{\tilde{b},1} g) \circ \Lambda$ and $\mathcal{A}_{\tilde{b},1}(f \circ \Psi) = (\mathcal{A}_{b,\sigma} f) \circ \Psi$ derived via the Bakry–Émery diffusion chain rule `ProbabilityTheory.isDiffusionOperatorOn_itoGenerator`.
4. **Martingale-problem equivalence and geometric Brownian realizations** (`ProbabilityTheory.isMartingaleProblemSolution_comp_lampertiTransform_iff`, `ProbabilityTheory.isMartingaleProblemSolution_comp_lampertiTransform_iff_of_bounded`, `ProbabilityTheory.IsGeometricBrownianTestFun`, `ProbabilityTheory.isMartingaleProblemSolution_geometricBrownianMotion`, `ProbabilityTheory.not_isMartingaleProblemSolution_geometricBrownianMotion_zero`): two-way transfer of `(itoGenerator b σ, C²(ℝ))` martingale-problem solutions under $\Lambda$, test-function class $\mathcal{D}_{\mathrm{GBM}}(s)$ with non-constant positive and negative witnesses, martingale-problem realization for `TauCeti.Probability.geometricBrownianMotion`, and a separating non-example on nontrivial filtered Brownian probability spaces.

**Main declarations**

- `ProbabilityTheory.lampertiTransform`, `ProbabilityTheory.lampertiInv`, `ProbabilityTheory.lampertiReducedDrift`: Lamperti coordinate map, inverse map, and reduced unit-volatility drift.
- `ProbabilityTheory.lampertiOrderIso`, `ProbabilityTheory.lampertiOrderIsoOfBounded`, `ProbabilityTheory.contDiff_lampertiTransform`, `ProbabilityTheory.contDiff_lampertiOrderIso_symm`: $C^2$ order isomorphism $\mathbb{R} \simeq_o \mathbb{R}$ and $C^2$ regularity of $\Lambda$ and $\Lambda^{-1}$.
- `ProbabilityTheory.itoGenerator_comp_lampertiTransform_of_eq`, `ProbabilityTheory.itoGenerator_comp_lampertiTransform`, `ProbabilityTheory.itoGenerator_unit_comp_lampertiOrderIso_symm`: local and global Itô generator intertwining identities.
- `ProbabilityTheory.isMartingaleProblemSolution_comp_lampertiTransform_iff`, `ProbabilityTheory.IsGeometricBrownianTestFun`, `ProbabilityTheory.isMartingaleProblemSolution_geometricBrownianMotion`: martingale-problem transfer across $\Lambda$ and geometric Brownian realization.

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Lamperti 1964](https://doi.org/10.1215/kjm/1250524711), *A simple construction of certain diffusion processes*; [Feller 1954](https://doi.org/10.1090/s0002-9947-1954-0063607-6), *Diffusion Processes in One Dimension*


### Overdamped Langevin Fokker–Planck Operators, Elliptic Uniqueness, and Parabolic Positivity

`PaperLib.Probability.Diffusion.LangevinFokkerPlanck.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/LangevinFokkerPlanck/Basic.lean) · 33 public theorems · 2 definitions · 1,364 lines

Foundational calculus, distributional duality, weighted elliptic gradient uniqueness, and global parabolic strict positivity for the overdamped Langevin Fokker–Planck operator $$\mathcal{L}_{-\nabla\Psi, v}(p)(x) = \nabla \cdot \bigl(p(x)\,\nabla\Psi(x)\bigr) + \frac{v}{2}\,\Delta p(x)$$ and its formal $L^2(\mathbb{R}^d)$ adjoint backward generator $$\mathcal{L}^*_{-\nabla\Psi, v}(f)(x) = -\bigl\langle \nabla\Psi(x), \nabla f(x) \bigr\rangle + \frac{v}{2}\,\Delta f(x)$$ on `EuclideanSpace ℝ (Fin d)`:

1. **Operator calculus, `∇`/`Δ` bridges, linearity, and harmonic-potential benchmarks**: `langevinFokkerPlanck`, `langevinGenerator`, bridges `eucGrad_eq_gradient` and `eucLaplacian_eq_laplacian`, Leibniz product expansion `langevinFokkerPlanck_eq_inner_add`, parameter linearity (`langevinFokkerPlanck_add_param`, `langevinFokkerPlanck_sub_param`, `langevinFokkerPlanck_smul_param`, `langevinFokkerPlanck_add_smul_param`), density linearity (`langevinFokkerPlanck_add`, `langevinFokkerPlanck_sub`, `langevinFokkerPlanck_const_mul`), and positive/negative Gaussian and uniform-density benchmarks on the harmonic potential.
2. **Gibbs equilibrium and self-adjoint weighted-divergence factorization**: `langevinFokkerPlanck_gibbs_eq_zero`, `langevinFokkerPlanck_exp_mul_eq_eucDiv`, `eucDiv_exp_smul_eucGrad_eq_langevinGenerator`, and `langevinFokkerPlanck_exp_mul_eq_exp_mul_langevinGenerator`.
3. **Formal $L^2(\mathrm{volume})$ adjoint duality and weak–classical stationarity equivalence**: `integral_langevinGenerator_mul_eq_integral_mul_langevinFokkerPlanck` (requiring no decay of $\Psi$ or $p$ at infinity) and `forall_langevinFokkerPlanck_eq_zero_iff_forall_integral_langevinGenerator_eq_zero`.
4. **Weighted elliptic gradient uniqueness and drift identification under linear growth**: `smul_eucGrad_eq_zero_of_eucDiv_eq_zero` (proved by bounded arctangent cutoff testing and dominated convergence), `eucGrad_eq_zero_of_eucDiv_eq_zero_of_dense`, `eucGrad_eq_zero_of_eucDiv_eq_zero_of_pos`, and `eucGrad_eq_eucGrad_of_langevinFokkerPlanck_eq`.
5. **Global parabolic strict positivity**: `pos_of_langevinFokkerPlanck_evolution` and `pos_of_langevinFokkerPlanck_evolution_of_integral_eq_one` (proved via the Gibbs-tilted ratio $q(x, t) = e^{2\Psi(x)/v} p(x, t)$ and a moving-cylinder polynomial barrier).

**Main declarations**

- `ProbabilityTheory.eucGrad_eq_gradient`, `ProbabilityTheory.eucLaplacian_eq_laplacian`: identifications of `eucGrad` and `eucLaplacian` with `∇` and `Δ`.
- `ProbabilityTheory.langevinFokkerPlanck`, `ProbabilityTheory.langevinGenerator`, `ProbabilityTheory.langevinFokkerPlanck_eq_inner_add`, `ProbabilityTheory.langevinFokkerPlanck_add_param`, `ProbabilityTheory.langevinFokkerPlanck_sub_param`, `ProbabilityTheory.langevinFokkerPlanck_smul_param`, `ProbabilityTheory.langevinFokkerPlanck_add_smul_param`, `ProbabilityTheory.langevinFokkerPlanck_add`, `ProbabilityTheory.langevinFokkerPlanck_sub`, `ProbabilityTheory.langevinFokkerPlanck_const_mul`: overdamped Langevin Fokker–Planck and backward generator operators and their linearity laws.
- `ProbabilityTheory.langevinFokkerPlanck_gibbs_eq_zero`, `ProbabilityTheory.langevinFokkerPlanck_exp_mul_eq_eucDiv`, `ProbabilityTheory.eucDiv_exp_smul_eucGrad_eq_langevinGenerator`, `ProbabilityTheory.langevinFokkerPlanck_exp_mul_eq_exp_mul_langevinGenerator`: Gibbs stationarity and symmetric weighted-divergence factorizations.
- `ProbabilityTheory.integral_langevinGenerator_mul_eq_integral_mul_langevinFokkerPlanck`, `forall_langevinFokkerPlanck_eq_zero_iff_forall_integral_langevinGenerator_eq_zero`: formal $L^2$ adjoint duality and equivalence of classical and distributional stationarity.
- `ProbabilityTheory.smul_eucGrad_eq_zero_of_eucDiv_eq_zero`, `ProbabilityTheory.eucGrad_eq_zero_of_eucDiv_eq_zero_of_dense`, `ProbabilityTheory.eucGrad_eq_zero_of_eucDiv_eq_zero_of_pos`, `ProbabilityTheory.eucGrad_eq_eucGrad_of_langevinFokkerPlanck_eq`: weighted elliptic gradient uniqueness and Fokker–Planck drift recovery under linear growth.
- `ProbabilityTheory.pos_of_langevinFokkerPlanck_evolution`, `ProbabilityTheory.pos_of_langevinFokkerPlanck_evolution_of_integral_eq_one`: global strict positivity of classical Langevin Fokker–Planck evolutions on $(0, T]$.

**Sources**: [Bakry & Émery 1985](https://doi.org/10.1007/bfb0075847), *Diffusions hypercontractives*; [Feller 1952](https://doi.org/10.2307/1969644), *The Parabolic Differential Equations and the Associated Semi-Groups of Transformations*; [Otto 2001](https://doi.org/10.1081/pde-100002243), *The Geometry of Dissipative Evolution Equations: The Porous Medium Equation*; [Pavliotis 2014](https://doi.org/10.1007/978-1-4939-1323-7), *Stochastic Processes and Applications*; [Bogachev, Krylov, Röckner & Shaposhnikov 2015](https://doi.org/10.1090/surv/207), *Fokker–Planck–Kolmogorov Equations*; [Helffer & Nier 2005](https://doi.org/10.1007/b104762), *Hypoelliptic Estimates and Spectral Theory for Fokker-Planck Operators and Witten Laplacians*


### Stationary and Parabolic Uniqueness for Overdamped Langevin Fokker–Planck Equations

`PaperLib.Probability.Diffusion.LangevinFokkerPlanck.Uniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/LangevinFokkerPlanck/Uniqueness.lean) · 10 public theorems · 4 definitions · 1,081 lines

Elliptic uniqueness of stationary densities, parabolic $L^1(\mathbb{R}^d)$ uniqueness of classical evolutions, stationarity-versus-constancy equivalence, and sharpness benchmarks for $\mathcal{L}_{-\nabla\Psi, v}(p) = \nabla \cdot (p\,\nabla\Psi) + \frac{v}{2}\,\Delta p$ on `EuclideanSpace ℝ (Fin d)` under linear gradient growth $\|\nabla\Psi(x)\| \le K(1 + \|x\|)$.

**Main declarations**

- `ProbabilityTheory.langevinFokkerPlanck_mul_sq`: Fokker–Planck carré du champ identity.
- `ProbabilityTheory.eq_mul_of_langevinFokkerPlanck_eq_zero`, `ProbabilityTheory.eq_of_langevinFokkerPlanck_eq_zero_of_integral_eq`, `ProbabilityTheory.eq_gibbs_of_langevinFokkerPlanck_eq_zero`: proportionality, equal-mass uniqueness, and Gibbs characterization of stationary densities.
- `ProbabilityTheory.eq_zero_of_langevinFokkerPlanck_evolution_zero_init`, `ProbabilityTheory.eq_of_langevinFokkerPlanck_evolution`, `ProbabilityTheory.eq_of_langevinFokkerPlanck_evolution_of_nonneg`, `ProbabilityTheory.forall_eq_init_iff_langevinFokkerPlanck_init_eq_zero`: parabolic $L^1(\mathbb{R}^d)$ uniqueness of classical evolutions and stationarity equivalence.
- `ProbabilityTheory.exists_ne_langevinFokkerPlanck_zero_diffusivity_eq_zero`, `ProbabilityTheory.exists_signed_ne_zero_langevinFokkerPlanck_eq_zero`: sharpness benchmarks.

**Sources**: [Feller 1952](https://doi.org/10.2307/1969644), *The Parabolic Differential Equations and the Associated Semi-Groups of Transformations*; [Bakry & Émery 1985](https://doi.org/10.1007/bfb0075847), *Diffusions hypercontractives*; [Otto 2001](https://doi.org/10.1081/pde-100002243), *The Geometry of Dissipative Evolution Equations: The Porous Medium Equation*; [Bogachev, Krylov, Röckner & Shaposhnikov 2015](https://doi.org/10.1090/surv/207), *Fokker–Planck–Kolmogorov Equations*; [Pavliotis 2014](https://doi.org/10.1007/978-1-4939-1323-7), *Stochastic Processes and Applications*; [Helffer & Nier 2005](https://doi.org/10.1007/b104762), *Hypoelliptic Estimates and Spectral Theory for Fokker-Planck Operators and Witten Laplacians*


### Correlated Wiener Processes, Linear Diffusions, and Matrix-Valued Itô Integrals

`PaperLib.Probability.Diffusion.LinearDiffusion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/LinearDiffusion.lean) · 24 public theorems · 6 definitions · 872 lines

This module develops finite-dimensional correlated Brownian motion, controlled linear additive-noise diffusions, pathwise variation-of-constants Ornstein–Uhlenbeck flows, and matrix-valued Itô integrals driven by independent filtered Brownian coordinates under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.IsCorrelatedWienerProcess`, `ProbabilityTheory.IsCorrelatedWienerProcess.isProbabilityMeasure`, `ProbabilityTheory.IsCorrelatedWienerProcess.indepFun_disjoint_increments`: filtered `S`-correlated Wiener processes on `n → ℝ` and independence of disjoint increments.
- `ProbabilityTheory.correlatedWienerFromIndep`, `ProbabilityTheory.correlatedWienerFromIndep_def`, `ProbabilityTheory.correlatedWienerFromIndep_apply`, `ProbabilityTheory.continuous_correlatedWienerFromIndep`, `ProbabilityTheory.isCorrelatedWienerProcess_correlatedWienerFromIndep`, `ProbabilityTheory.isCorrelatedWienerProcess_multiWiener`: construction of correlated Wiener processes `L *ᵥ B` from independent filtered Brownian motions and on canonical product Wiener space via `CFC.sqrt S`.
- `ProbabilityTheory.IsLinearDiffusionSolution`, `ProbabilityTheory.IsLinearDiffusionSolution.ae_eq_zero`: pathwise integral solutions of `dx_t = (A x_t + B u_t) dt + dW_t`.
- `ProbabilityTheory.linearDiffusionFlow`, `ProbabilityTheory.linearDiffusionFlow_def`, `ProbabilityTheory.linearDiffusionFlow_zero`, `ProbabilityTheory.continuous_linearDiffusionFlow`, `ProbabilityTheory.linearDiffusionFlow_integral_eq`, `ProbabilityTheory.isLinearDiffusionSolution_linearFeedback`: variation-of-constants Ornstein–Uhlenbeck flow and closed-loop linear feedback realizations.
- `ProbabilityTheory.matrixItoIntegral`, `ProbabilityTheory.matrixItoIntegral_def`, `ProbabilityTheory.matrixItoIntegral_apply`, `ProbabilityTheory.matrixItoIntegral_zero_ae`, `ProbabilityTheory.integral_matrixItoIntegral_apply_eq_zero`, `ProbabilityTheory.integral_mul_matrixItoIntegral_apply`, `ProbabilityTheory.integral_sq_matrixItoIntegral_apply`: matrix-valued Itô integrals with entrywise zero mean, bilinear covariance, and Itô isometry.
- Positive and negative `Fin 2` witnesses on `MultiWienerSpace (Fin 2)`: `ProbabilityTheory.isCorrelatedWienerProcess_multiWiener_finTwo_one`, `ProbabilityTheory.not_isCorrelatedWienerProcess_zero_finTwo_one`, `ProbabilityTheory.not_isCorrelatedWienerProcess_neg_one_finTwo`, `ProbabilityTheory.isLinearDiffusionSolution_ou_finTwo`, `ProbabilityTheory.not_isLinearDiffusionSolution_zero_finTwo`.

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Øksendal 2003](https://doi.org/10.1007/978-3-642-14394-6), *Stochastic Differential Equations*; [Doob 1942](https://doi.org/10.2307/1968873), *The Brownian Movement and Stochastic Equations*; [Uhlenbeck & Ornstein 1930](https://doi.org/10.1103/physrev.36.823), *On the Theory of the Brownian Motion*; [Liptser & Shiryayev 1977](https://doi.org/10.1007/978-1-4757-1665-8), *Statistics of Random Processes I*


### Local Pathwise Additive SDEs, Non-Explosion Bounds, and Bounded-Interval Lamperti Lifts

`PaperLib.Probability.Diffusion.LocalAdditiveSDE` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/LocalAdditiveSDE.lean) · 34 public theorems · 5 definitions · 934 lines

Flags: 2 formalization caveats

Pathwise well-posedness and Itô lifting for 1D locally Lipschitz additive-noise SDEs and bounded-interval diffusions under standard Lean axioms:

1. **Wiener path-law uniqueness**: `map_continuousPath_eq_canonicalWienerMeasure`, `exists_continuousPath_ae_eq_and_map_eq_canonicalWienerMeasure`.
2. **Locally Lipschitz pathwise gluing**: `clampSymm`, `eq_of_solvesPathwiseAdditiveSDE_of_locallyLipschitz`, `localAdditiveSDESolution`, `isStronglyPredictable_localAdditiveSDESolution`, `isItoProcess_localAdditiveSDESolution_of_ae_solves`, `isItoProcess_comp_lampertiInv_of_solvesPathwiseAdditiveSDE`.
3. **Global non-explosion**: `solvesPathwiseAdditiveSDE_localAdditiveSDESolution_of_bddAbove_bddBelow_Iic`, `existsUnique_solvesPathwiseAdditiveSDE_of_bddAbove_bddBelow_Iic`.
4. **Bounded-interval $C^2$ Lamperti lift**: `boundedIntervalLampertiOrderIso`, `boundedIntervalLampertiInv`, `contDiff_boundedIntervalLampertiInv`, `isItoProcess_boundedIntervalLampertiInv_of_ae_solves`, `exists_boundedInterval_itoProcess_of_bddAbove_bddBelow_Iic`.
5. **Witnesses**: `exists_nontrivial_localAdditiveSDESolution_isItoProcess`, `not_solvesPathwiseAdditiveSDE_localAdditiveSDESolution_sq`.

**Public declarations** (extracted from source; the module docstring lists none)

`map_continuousPath_eq_canonicalWienerMeasure`, `exists_continuousPath_ae_eq_and_map_eq_canonicalWienerMeasure`, `clampSymm`, `lipschitzWith_clampSymm_of_lipschitzOnWith`, `LocallyLipschitz.lipschitzOnWith_of_isCompact`, `LocallyLipschitz.exists_lipschitzWith_clampSymm`, `eq_of_solvesPathwiseAdditiveSDE_of_locallyLipschitz`, `localAdditiveSDESolution`, `eq_localAdditiveSDESolution_of_solvesPathwiseAdditiveSDE`, `isStronglyPredictable_localAdditiveSDESolution`, `isItoProcess_localAdditiveSDESolution_of_ae_solves`, `isItoProcess_comp_lampertiInv_of_solvesPathwiseAdditiveSDE`, `solvesPathwiseAdditiveSDE_localAdditiveSDESolution_of_bddAbove_bddBelow_Iic`, `existsUnique_solvesPathwiseAdditiveSDE_of_bddAbove_bddBelow_Iic`, `hasStrictDerivAt_lampertiTransform_of_mem_Ioo`, `continuousOn_lampertiTransform_Ioo`, `strictMonoOn_lampertiTransform_Ioo`, `boundedIntervalLampertiOrderIso`, `boundedIntervalLampertiInv`, `boundedIntervalLampertiInv_mem_Ioo`, `boundedIntervalLampertiInv_zero`, `boundedIntervalLampertiInv_lampertiTransform`, `boundedIntervalLampertiInv_eq_orderIso_symm`, `lampertiTransform_boundedIntervalLampertiInv`, `continuous_boundedIntervalLampertiInv`, `deriv_boundedIntervalLampertiInv`, `contDiff_boundedIntervalLampertiInv`, `deriv_deriv_boundedIntervalLampertiInv`, `isItoProcess_boundedIntervalLampertiInv_of_ae_solves`, `exists_boundedInterval_itoProcess_of_bddAbove_bddBelow_Iic`, `exists_nontrivial_localAdditiveSDESolution_isItoProcess`, `not_solvesPathwiseAdditiveSDE_localAdditiveSDESolution_sq`

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Lamperti 1964](https://doi.org/10.1215/kjm/1250524711), *A simple construction of certain diffusion processes*; [Doob 1942](https://doi.org/10.2307/1968873), *The Brownian Movement and Stochastic Equations*; [Stroock & Varadhan 1969](https://doi.org/10.1002/cpa.3160220304), *Diffusion processes with continuous coefficients, I*


### Local Screened Neumann $C^2_c$ Lifts on Possibly Unbounded $C^{2,\alpha}$ Domains

`PaperLib.Probability.Diffusion.LocalNeumannLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/LocalNeumannLift.lean) · 3 public theorems · 2 definitions · 1,469 lines

This module establishes the elliptic boundary-regularity and test-function lifting infrastructure for the Stroock–Varadhan reflected Brownian submartingale problem on general (possibly unbounded) open Euclidean domains $\Omega \subseteq \mathbb{R}^d$ ($d \ge 1$) with uniformly $C^{2,\alpha}$ defining-function boundaries ($\alpha \in (0, 1)$):

1. **Global $H^1(\Omega)$ Lax–Milgram weak solution on possibly unbounded domains**: proves existence, uniqueness, and $\|u\|_{L^\infty(\Omega)} \le M_g / \lambda$ for weak solutions of $-\Delta u + 2\lambda u = 2 g$ with compactly supported forcing $g$.
2. **Consistent compact-ball $C^2_c(\mathbb{R}^d)$ lifts**: glues interior smooth representatives and even-reflected conormal boundary Schauder lifts to a continuous representative $u_{\mathrm{cl}}$ on $\overline{\Omega}$ bounded by $M_g / \lambda$, and builds for each $R > 0$ a lift $V_R \in C^2_c(\mathbb{R}^d)$ agreeing with $u_{\mathrm{cl}}$ on $\overline{\Omega} \cap B(0, R + 3/2)$ and solving the screened Neumann problem on $\overline{\Omega} \cap \overline{B(0, R + 1)}$.
3. **Outer-annulus defining-function barrier and global test pairs**: adds a nonnegative defining barrier $\Phi_R$ supported outside $\overline{B(0, R)}$ to produce globally admissible test pairs $\psi_R^\pm \in C^2_c(\mathbb{R}^d)$ with $\langle \nabla\psi_R^\pm, \mathbf{n}_\Omega \rangle \ge 0$ across all of $\partial\Omega$.

**Main results**

- `PaperLib.ProbabilityTheory.exists_weakScreenedNeumann_unbounded`
- `PaperLib.ProbabilityTheory.exists_compactBall_neumann_lift`
- `PaperLib.ProbabilityTheory.exists_screenedNeumann_testPair`

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Local Screened Neumann $C^2_c$ Lifts on Possibly Unbounded $C^{2,\alpha}$ Domains. (3 declarations; Gilbarg & Trudinger 2001; Stroock & Varadhan 1971)

**Sources**: [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Stroock & Varadhan 1971](https://doi.org/10.1002/cpa.3160240206), *Diffusion processes with boundary conditions*


### Log-Concave Gibbs Measures, Gradient Moments, Ball Averaging, and Neighbor Counts

`PaperLib.Probability.Diffusion.LogConcaveGibbs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/LogConcaveGibbs.lean) · 12 public theorems · 1 definitions · 981 lines

Analytic and probabilistic estimates for strongly log-concave Gibbs measures $\gamma_f(\mathrm{d}x) \propto \exp(-f(x))\,\mathrm{d}x$ on finite-dimensional real inner product spaces, isotropic ball averaging for finite-difference gradients, and i.i.d. neighbor counts:

1. **Integrability, moments, and Gaussian identity**: for $\mu$-strongly convex $f : E \to \mathbb{R}$ ($\mu > 0$), $\|x\|^k \exp(-f(x))$ is integrable for all $k \in \mathbb{N}$, `MeasureTheory.gibbsMeasure volume 1 f` is a probability measure with finite first and second moments (`TauCeti.HasFiniteMoment`), and $x \mapsto \frac{1}{2}\|x\|^2$ gives `stdGaussian E`.
2. **Gradient second moment bound and harmonic sharpness**: for differentiable $\mu$-strongly convex $f : \mathrm{EuclideanSpace}\,\mathbb{R}\,(\mathrm{Fin}\,d) \to \mathbb{R}$ ($\mu > 0$) with $L$-Lipschitz gradient ($L \ge 0$), $\|\nabla f\|^2$ is $\gamma_f$-integrable with $\int \|\nabla f(x)\|^2\,\mathrm{d}\gamma_f(x) \le L d$, sharp at $x \mapsto \frac{1}{2}\|x\|^2$.
3. **Euclidean ball directional averaging**: for $d > 0$ and $\eta > 0$, $\frac{d}{\mathrm{vol}(B_\eta(0))} \int_{B_\eta(0)} \frac{\langle v, z\rangle}{\|z\|^2} z\, \mathrm{d}z = v$, giving the $\frac{1}{2} L \eta d$ finite-difference gradient bound.
4. **Asymptotic i.i.d. neighbor count**: for i.i.d. $(W_k)_{k \ge 0}$ with common Borel probability law $\nu$ on a second-countable normed space, $R > 0$, and $M \in \mathbb{N}$, the probability that more than $M$ indices $j \in \{1, \dots, N-1\}$ satisfy $\|W_j - W_0\| < R$ tends to $1$.

**Main declarations**

- `ProbabilityTheory.integrable_exp_neg_of_strongConvexOn`, `ProbabilityTheory.isProbabilityMeasure_gibbsMeasure_of_strongConvexOn`, `ProbabilityTheory.integrable_norm_pow_exp_neg_of_strongConvexOn`, `ProbabilityTheory.hasFiniteMoment_one_gibbsMeasure_of_strongConvexOn`, `ProbabilityTheory.hasFiniteMoment_two_gibbsMeasure_of_strongConvexOn`,
- `ProbabilityTheory.gibbsMeasure_half_norm_sq_eq_stdGaussian_of_inner`
- `ProbabilityTheory.integrable_norm_gradient_sq_gibbsMeasure`, `ProbabilityTheory.integral_norm_gradient_sq_gibbsMeasure_le_of_nonneg`, `ProbabilityTheory.integral_norm_gradient_sq_stdGaussian`
- `ProbabilityTheory.integral_closedBall_inner_smul_div_sq`, `ProbabilityTheory.norm_sub_integral_closedBall_finiteDiff_le`
- `ProbabilityTheory.tendsto_measure_card_ball_gt_one`

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Bogachev, Krylov, Röckner & Shaposhnikov 2015](https://doi.org/10.1090/surv/207), *Fokker–Planck–Kolmogorov Equations*; [Dalalyan 2016](https://doi.org/10.1111/rssb.12183), *Theoretical Guarantees for Approximate Sampling from Smooth and Log-Concave Densities*; [Durmus & Moulines 2017](https://doi.org/10.1214/16-aap1238), *Nonasymptotic convergence analysis for the unadjusted Langevin algorithm*; [Bakry & Émery 1985](https://doi.org/10.1007/bfb0075847), *Diffusions hypercontractives*


### MALA Detailed Balance and $n$-Step ULA Discrepancy Bounds

`PaperLib.Probability.Diffusion.MalaDiscrepancy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/MalaDiscrepancy.lean) · 6 public theorems · 2 definitions · 380 lines

This module establishes the Metropolis-adjusted Langevin algorithm (MALA) detailed balance identity, $n$-step telescoping bounds for the ULA Markov kernel, and $O(h^{3/2})$ one-step expected MALA log-acceptance-ratio estimates for $C^2$ potentials under standard Lean axioms:

1. `ProbabilityTheory.malaLogRatio`, `ProbabilityTheory.malaAccept`, `ProbabilityTheory.mala_detailed_balance`: pointwise detailed balance against $\exp(-U(x))$.
2. `ProbabilityTheory.abs_integral_eulerMaruyamaUlaKernel_pow_sub_integral_le`: $n$-step telescoping bound between $(Q_h)^n \circ_m \nu$ and $\nu$ for bounded measurable observables.
3. `ProbabilityTheory.malaLogRatio_integral_le`: trapezoidal quadrature and gradient-difference estimate yielding $\int |r_h(x, x - h\nabla U(x) + z)|\,\mathrm{d}\mathcal{N}(0, 2hI_d)(z) = O(h^{3/2})$.

**Public declarations** (extracted from source; the module docstring lists none)

`malaLogRatio`, `malaAccept`, `mala_detailed_balance`, `abs_integral_eulerMaruyamaUlaKernel_pow_sub_integral_le`, `malaLogRatio_integral_le`

**Sources**: [Meyn, Tweedie & Glynn 2009](https://doi.org/10.1017/cbo9780511626630), *Markov Chains and Stochastic Stability*; [Kloeden & Platen 1992](https://doi.org/10.1007/978-3-662-12616-5), *Numerical Solution of Stochastic Differential Equations*; [Roberts & Tweedie 1996](https://doi.org/10.2307/3318418), *Exponential Convergence of Langevin Distributions and Their Discrete Approximations*; [Roberts & Rosenthal 1998](https://doi.org/10.1111/1467-9868.00123), *Optimal Scaling of Discrete Approximations to Langevin Diffusions*; [Durmus & Moulines 2017](https://doi.org/10.1214/16-aap1238), *Nonasymptotic convergence analysis for the unadjusted Langevin algorithm*


### Self-Contained `ℱ₀`-Weighted Martingale CLT Under Fourth-Moment Control

`PaperLib.Probability.Diffusion.MartingaleFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/MartingaleFactorization.lean) · 1 public theorems · 0 definitions · 810 lines

This module proves a reusable `ℱ₀`-weighted martingale central limit theorem under fourth-moment control (`ProbabilityTheory.tendsto_integral_exp_initial_add_martingale_sum_of_fourth_moment`). Given a martingale difference array `ξ` with predictable quadratic variation converging in probability to `v : ℝ≥0` and vanishing fourth-moment sum `∑_{j < k n} E[(ξ n j)^4] → 0`, together with an `ℱ n 0`-measurable initial vector `Y₀ n` converging in distribution to `Y₀'`, the joint characteristic function of `(Y₀ n, ∑_{j < k n} ξ n j)` factorizes asymptotically into the product of the characteristic function of `Y₀'` and the Gaussian factor `exp(-v / 2)`.

**Main declarations**

- `ProbabilityTheory.tendsto_integral_exp_initial_add_martingale_sum_of_fourth_moment`: asymptotic characteristic-function factorization for an `ℱ₀`-measurable initial vector plus a fourth-moment-controlled martingale difference sum.

**Sources**: [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [McLeish 1974](https://doi.org/10.1214/aop/1176996608), *Dependent Central Limit Theorems and Invariance Principles*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*


### The Stroock–Varadhan Martingale Problem, Dynkin's Formula, and Brownian Realizations

`PaperLib.Probability.Diffusion.MartingaleProblem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/MartingaleProblem.lean) · 63 public theorems · 4 definitions · 1,007 lines

This module formalizes the Stroock–Varadhan martingale problem on filtered measure spaces, Dynkin's pathwise, conditional, and expectation formulas, harmonic/subharmonic/superharmonic martingale comparison principles, quadratic carré du champ compensators, state-space intertwining functoriality, and constant-coefficient and pure Brownian realizations with separating non-examples.

**Main declarations**

- `ProbabilityTheory.dynkinProcess`, `ProbabilityTheory.IsMartingaleProblemSolution`, `ProbabilityTheory.intervalIntegrable_zero_coe_iff_integrableOn_Icc`, `ProbabilityTheory.isMartingaleProblemSolution_iff_integrableOn_Icc`.
- `ProbabilityTheory.dynkinProcess_sub`, `ProbabilityTheory.dynkinProcess_sq_eq`, `ProbabilityTheory.dynkinProcess_sq_eq_of_eq_zero`, `ProbabilityTheory.IsMartingaleProblemSolution.condExp_dynkinProcess_sub`, `ProbabilityTheory.IsMartingaleProblemSolution.integrable_intervalIntegral`, `ProbabilityTheory.IsMartingaleProblemSolution.integral_comp_sub_eq`, `ProbabilityTheory.IsMartingaleProblemSolution.martingale_comp_of_eq_zero`, `ProbabilityTheory.IsMartingaleProblemSolution.submartingale_comp_of_nonneg`, `ProbabilityTheory.IsMartingaleProblemSolution.supermartingale_comp_of_nonpos`, `ProbabilityTheory.IsMartingaleProblemSolution.martingale_dynkinProcess_sq`, `ProbabilityTheory.IsMartingaleProblemSolution.martingale_sq_sub_carreDuChamp`, `ProbabilityTheory.IsMartingaleProblemSolution.map`.
- `ProbabilityTheory.IsContDiffOneBounded`, `ProbabilityTheory.IsContDiffTwoBounded`, `ProbabilityTheory.isContDiffOneBounded_sin`, `ProbabilityTheory.isContDiffTwoBounded_sin`, `ProbabilityTheory.isContDiffTwoBounded_cos`, `ProbabilityTheory.not_isContDiffOneBounded_id`, `ProbabilityTheory.not_isContDiffTwoBounded_id`, `ProbabilityTheory.isMartingaleProblemSolution_affine_preBrownian`, `ProbabilityTheory.isMartingaleProblemSolution_preBrownian`, `ProbabilityTheory.isMartingaleProblemSolution_preBrownian_of_isRightContinuous`, `ProbabilityTheory.isMartingaleProblemSolution_preBrownian_of_continuous`, `ProbabilityTheory.isMartingaleProblemSolution_preBrownian_quadratic`, `ProbabilityTheory.not_isMartingaleProblemSolution_drift_laplacian`, `ProbabilityTheory.not_isMartingaleProblemSolution_preBrownian_drift_laplacian`, `ProbabilityTheory.exists_isMartingaleProblemSolution_gaussianReal`.

**Sources**: [Stroock & Varadhan 1997](https://doi.org/10.1007/3-540-28999-2), *Multidimensional Diffusion Processes*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Stroock & Varadhan 1969](https://doi.org/10.1002/cpa.3160220304), *Diffusion processes with continuous coefficients, I*; [Stroock & Varadhan 1969](https://doi.org/10.1002/cpa.3160220404), *Diffusion processes with continuous coefficients, II*


### Martingale Tightness for Bounded-Coefficient Diffusions

`PaperLib.Probability.Diffusion.MartingaleTightness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/MartingaleTightness.lean) · 13 public theorems · 2 definitions · 1,446 lines

This module develops general continuous-path martingale transfer, stopped sampling, and fourth-moment tightness criteria for multivariate diffusions with bounded continuous coefficients (under standard Lean axioms):

1. **Canonical path-space martingale transfer and stopped sampling**: `PaperLib.ProbabilityTheory.canonical_martingale_of_ae_continuous`, `PaperLib.ProbabilityTheory.integral_mul_stopped_sub_eq_zero`, and `PaperLib.ProbabilityTheory.martingale_of_cylinder_integral_eq_zero`.
2. **Fourth-moment dyadic modulus-of-continuity bound**: `PaperLib.ProbabilityTheory.measure_modulusOfContinuity_ge_le_of_fourth_moment`.
3. **Smooth product cutoffs and uniform compact containment**: `PaperLib.ProbabilityTheory.smoothCutoffFin` and `PaperLib.ProbabilityTheory.compact_containment_of_canonical_martingales`.

**Main declarations**

- `PaperLib.ProbabilityTheory.canonical_martingale_of_ae_continuous`, `PaperLib.ProbabilityTheory.integral_mul_stopped_sub_eq_zero`, `PaperLib.ProbabilityTheory.martingale_of_cylinder_integral_eq_zero`.
- `PaperLib.ProbabilityTheory.measure_modulusOfContinuity_ge_le_of_fourth_moment`.
- `PaperLib.ProbabilityTheory.smoothCutoffFin`, `PaperLib.ProbabilityTheory.compact_containment_of_canonical_martingales`.

**Sources**: [Stroock & Varadhan 1997](https://doi.org/10.1007/3-540-28999-2), *Multidimensional Diffusion Processes*


### McKean–Vlasov Stochastic Differential Equations and Interacting Particle Systems

`PaperLib.Probability.Diffusion.McKeanVlasov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/McKeanVlasov.lean) · 48 public theorems · 3 definitions · 634 lines

Canonical definitions and foundational APIs for scalar McKean–Vlasov SDEs and interacting `n`-particle Itô SDE systems on filtered probability spaces, built on `TauCeti.Probability.empiricalFiniteMeasure`:

1. **Scalar McKean–Vlasov SDEs (`ProbabilityTheory.IsScalarMcKeanVlasovSDESolution`)**: strong continuous Itô-process solutions of $\mathrm{d}X_t = b(X_t, \mathcal{L}(X_t))\,\mathrm{d}t + \sigma(X_t, \mathcal{L}(X_t))\,\mathrm{d}W_t$ built on `ProbabilityTheory.IsItoProcess`.
2. **Interacting particle SDE systems (`ProbabilityTheory.IsParticleSystemSDESolution`, `ProbabilityTheory.IsMeanFieldParticleSDESolution`)**: multi-Brownian $L^2$ solutions in `EuclideanSpace ℝ (Fin n)` with canonical empirical-measure interaction `(TauCeti.Probability.empiricalFiniteMeasure ν^n_t : Measure ℝ)`, symmetric mean-field specialization for scalar $(b_0, \sigma_0)$, and coordinatewise integral reduction.
3. **Domain-authentic witnesses**: positive witnesses on `SingleWienerSpace` and `MultiWienerSpace (Fin 2)`, plus a separating negative witness at `X = 0` under unit volatility.

**Main declarations**

- `ProbabilityTheory.IsScalarMcKeanVlasovSDESolution` (`_def`, `_iff`, projections, `isScalarMcKeanVlasovSDESolution_of_isItoProcess`).
- `ProbabilityTheory.IsParticleSystemSDESolution` (`_def`, `_iff`, projections, `ae_eq_coord`).
- `ProbabilityTheory.IsMeanFieldParticleSDESolution` (`_def`, `_iff`, `isMeanFieldParticleSDESolution_iff_isParticleSystemSDESolution`, projections).
- `ProbabilityTheory.exists_isScalarMcKeanVlasovSDESolution_witness`, `ProbabilityTheory.exists_isScalarMcKeanVlasovSDESolution_meanDrift_witness`, `ProbabilityTheory.exists_isMeanFieldParticleSDESolution_witness`, `ProbabilityTheory.exists_not_isScalarMcKeanVlasovSDESolution_witness`.

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Stroock & Varadhan 1997](https://doi.org/10.1007/3-540-28999-2), *Multidimensional Diffusion Processes*; [McKean 1966](https://doi.org/10.1073/pnas.56.6.1907), *A class of Markov processes associated with nonlinear parabolic equations*; [Pavliotis 2014](https://doi.org/10.1007/978-1-4939-1323-7), *Stochastic Processes and Applications*


### Time-Averaged Entropy Dissipation Along Positive-Time Regular Flows

`PaperLib.Probability.Diffusion.MeanFieldFlow.AveragedDissipation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/MeanFieldFlow/AveragedDissipation.lean) · 4 public theorems · 1 definitions · 1,074 lines

This module proves continuous differentiability and the nonnegativity-of-KL dissipation bound for $t \mapsto \mathcal{H}(\hat{\nu}_t^i \mid \rho_t^i)$ along positive-time regular flows `PaperLib.ProbabilityTheory.IsRegularTimeAveragedFlow` via $L \log L$-dominated differentiation under the Duhamel representation:

1. `PaperLib.ProbabilityTheory.hasDerivAt_klDiv_proximalRefMeasure_nuHat`: exact derivative formula on $(0, \infty)$.
2. `PaperLib.ProbabilityTheory.continuousOn_klDiv_proximalRefMeasure_nuHat`: continuity of the derivative on $(0, \infty)$.
3. `PaperLib.ProbabilityTheory.deriv_klDiv_proximalRefMeasure_nuHat_le`: dissipation upper bound replacing $\int \log(\hat{p}_t^i / q_t^i)(p_t^i - \hat{p}_t^i)$ with $\mathcal{H}(\nu_t^i \mid \rho_t^i) - \mathcal{H}(\hat{\nu}_t^i \mid \rho_t^i)$.

**Main declarations**

- `PaperLib.ProbabilityTheory.averagedEntropyDissipationRHS`, `PaperLib.ProbabilityTheory.averagedEntropyDissipationRHS_def`, `PaperLib.ProbabilityTheory.hasDerivAt_klDiv_proximalRefMeasure_nuHat`, `PaperLib.ProbabilityTheory.continuousOn_klDiv_proximalRefMeasure_nuHat`, `PaperLib.ProbabilityTheory.deriv_klDiv_proximalRefMeasure_nuHat_le`.

**Sources**: [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*; [Carmona & Delarue 2018](https://doi.org/10.1007/978-3-319-58920-6), *Probabilistic Theory of Mean Field Games with Applications I*; [Hu, Ren, Šiška & Szpruch 2021](https://doi.org/10.1214/20-aihp1140), *Mean-field Langevin dynamics and energy landscape of neural networks*; [Holley & Stroock 1988](https://doi.org/10.1007/bf01224127), *Simulated annealing via Sobolev inequalities*; [Jordan, Kinderlehrer & Otto 1998](https://doi.org/10.1137/s0036141096303359), *The Variational Formulation of the Fokker-Planck Equation*; [Carrillo, McCann & Villani 2003](https://doi.org/10.4171/rmi/376), *Kinetic equilibration rates for granular media and related equations: entropy dissipation and mass transportation estimates*


### Multi-Player Pairwise Interactions, Cross-Hessian, and Uniform Constants on Flat Tori

`PaperLib.Probability.Diffusion.MeanFieldFlow.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/MeanFieldFlow/Basic.lean) · 56 public theorems · 17 definitions · 1,032 lines

Flags: 2 formalization caveats

This module defines $C^2$ multi-player pairwise interaction potentials on products of flat tori $\prod_{i=1}^K \mathbb{T}^{d_i}$ (`Dynamics.EuclideanTorus (dims i)`), together with:

1. **Pairwise and multi-player convolutions**: `PairwiseInteraction`, `IsPairwiseZeroSum`, `playerLoss`, `interactionStar`, `signedInteractionStar`, `multiInteraction`, joint continuity, $C^2$ smoothing of convolutions against finite measures (`isTorusContDiff_interactionStar`, `isTorusContDiff_multiInteraction`), and differentiation under the integral (`torusGrad_interactionStar`, `torusGrad_multiInteraction`).
2. **Coordinate-free cross-Hessian**: `crossHessian`, lift evaluations (`crossHessian_mk`, `crossHessian_mk_mk`), joint continuity (`continuous_crossHessian`), and skew-adjointness `crossHessian I j i zⱼ zᵢ = -(crossHessian I i j zᵢ zⱼ).adjoint` under `IsPairwiseZeroSum`.
3. **Uniform interaction constants and bounds**: `interactionSupNorm`, `interactionCrossLipConst`, `interactionM0`, `interactionOsc`, `interactionM1`, `interactionM2`, `interactionGradLip`, row/column-sum bounds, `interactionOsc ≤ 2 * interactionM0`, and pointwise/gradient bounds for `interactionStar` and `multiInteraction`.

**Main declarations**

- `PaperLib.ProbabilityTheory.PairwiseInteraction`, `PaperLib.ProbabilityTheory.IsPairwiseZeroSum`, `PaperLib.ProbabilityTheory.isPairwiseZeroSum_def`, `PaperLib.ProbabilityTheory.isPairwiseZeroSum_iff`, `PaperLib.ProbabilityTheory.isTorusContDiff_pot_left`, `PaperLib.ProbabilityTheory.isTorusContDiff_pot_right`, `PaperLib.ProbabilityTheory.continuous_pot`, `PaperLib.ProbabilityTheory.playerLoss`, `PaperLib.ProbabilityTheory.interactionStar`, `PaperLib.ProbabilityTheory.signedInteractionStar`, `PaperLib.ProbabilityTheory.multiInteraction`, `PaperLib.ProbabilityTheory.isTorusContDiff_interactionStar`, `PaperLib.ProbabilityTheory.torusGrad_interactionStar`, `PaperLib.ProbabilityTheory.isTorusContDiff_multiInteraction`, `PaperLib.ProbabilityTheory.torusGrad_multiInteraction`.
- `PaperLib.ProbabilityTheory.crossHessian`, `PaperLib.ProbabilityTheory.crossHessian_def`, `PaperLib.ProbabilityTheory.crossHessian_mk`, `PaperLib.ProbabilityTheory.crossHessian_mk_mk`, `PaperLib.ProbabilityTheory.continuous_crossHessian`, `PaperLib.ProbabilityTheory.IsPairwiseZeroSum.crossHessian_eq_neg_adjoint`, `PaperLib.ProbabilityTheory.IsPairwiseZeroSum.norm_crossHessian_symm`.
- `PaperLib.ProbabilityTheory.interactionSupNorm`, `PaperLib.ProbabilityTheory.interactionCrossLipConst`, `PaperLib.ProbabilityTheory.interactionM0`, `PaperLib.ProbabilityTheory.interactionOsc`, `PaperLib.ProbabilityTheory.interactionM1`, `PaperLib.ProbabilityTheory.interactionM2`, `PaperLib.ProbabilityTheory.interactionGradLip`, `PaperLib.ProbabilityTheory.IsPairwiseZeroSum.interactionCrossLipConst_symm`, `PaperLib.ProbabilityTheory.interactionOsc_le_two_mul_interactionM0`, `PaperLib.ProbabilityTheory.sum_interactionCrossLipConst_erase_le_interactionM2`, `IsPairwiseZeroSum.sum_interactionCrossLipConst_erase_left_le_interactionM2`, `PaperLib.ProbabilityTheory.abs_interactionStar_pot_le`, `PaperLib.ProbabilityTheory.abs_multiInteraction_le_interactionM0`, `PaperLib.ProbabilityTheory.norm_torusGrad_multiInteraction_le_interactionGradLip`.

**Sources**: [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*; [Carmona & Delarue 2018](https://doi.org/10.1007/978-3-319-58920-6), *Probabilistic Theory of Mean Field Games with Applications I*; [McKean 1966](https://doi.org/10.1073/pnas.56.6.1907), *A class of Markov processes associated with nonlinear parabolic equations*; [Carrillo, McCann & Villani 2003](https://doi.org/10.4171/rmi/376), *Kinetic equilibration rates for granular media and related equations: entropy dissipation and mass transportation estimates*; [Lasry & Lions 2007](https://doi.org/10.1007/s11537-007-0657-8), *Mean field games*


### Proximal-Gibbs Densities, $W_1$ Gradient Bounds, and Entropy Dissipation

`PaperLib.Probability.Diffusion.MeanFieldFlow.Dissipation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/MeanFieldFlow/Dissipation.lean) · 26 public theorems · 3 definitions · 1,307 lines

Flags: 2 formalization caveats

This module develops the entropy-dissipation identities and cross-Hessian $W_1$ upper bounds along positive-time regular flows `PaperLib.ProbabilityTheory.IsRegularTimeAveragedFlow`:

1. **Proximal-Gibbs densities and relative Fisher information**: `proximalGibbsDensity`, `proximalGibbs_eq_withDensity`, `torusRelFisher`, and `klDiv_le_mul_torusRelFisher`.
2. **Interaction-gradient $W_1$ bound and regular-flow differentiation helpers**: `norm_torusGrad_signedInteractionStar_le` ($\Vert \nabla_{x_i} W_{ij} \star (\mu - \mu') \Vert_\infty \le c_{ij}\,\mathcal{W}_1(\mu, \mu')$), joint continuity of `proximalPotential` and its time derivative, and partition-function differentiation (`klDiv_withDensity_proximalRefMeasure_eq`, `hasDerivAt_partition_proximalRefMeasure`, `div_partition_proximalRefMeasure_eq`).
3. **Proximal entropy dissipation**: continuous differentiability of $t \mapsto \mathcal{H}(\nu_t^i \mid \rho_t^i)$ on $(0, \infty)$ with exact dissipation identity (`hasDerivAt_klDiv_proximalRefMeasure_nu`, `continuousOn_klDiv_proximalRefMeasure_nu`) and $W_1$ dissipation upper bound (`deriv_klDiv_proximalRefMeasure_nu_le`).

**Main declarations**

- `PaperLib.ProbabilityTheory.integral_withDensity_ofReal_mul`, `PaperLib.ProbabilityTheory.integral_density_eq_one`, `PaperLib.ProbabilityTheory.integral_exp_neg_div_pos_of_continuous`, `PaperLib.ProbabilityTheory.proximalGibbsDensity`, `PaperLib.ProbabilityTheory.proximalGibbsDensity_def`, `PaperLib.ProbabilityTheory.proximalGibbsDensity_apply`, `PaperLib.ProbabilityTheory.proximalGibbsDensity_pos`, `PaperLib.ProbabilityTheory.proximalGibbsDensity_pos_of_continuous`, `PaperLib.ProbabilityTheory.isTorusContDiff_proximalGibbsDensity`, `PaperLib.ProbabilityTheory.continuous_proximalGibbsDensity`, `PaperLib.ProbabilityTheory.integral_proximalGibbsDensity_eq_one`, `PaperLib.ProbabilityTheory.proximalGibbs_eq_withDensity`.
- `PaperLib.ProbabilityTheory.torusRelFisher`, `PaperLib.ProbabilityTheory.torusRelFisher_def`, `PaperLib.ProbabilityTheory.torusRelFisher_self`, `PaperLib.ProbabilityTheory.torusRelFisher_nonneg`, `PaperLib.ProbabilityTheory.klDiv_le_mul_torusRelFisher`.
- `PaperLib.ProbabilityTheory.norm_torusGrad_signedInteractionStar_le`, `PaperLib.ProbabilityTheory.continuousOn_proximalPotential_prod`, `PaperLib.ProbabilityTheory.continuousOn_proximalPotentialDot_prod`, `PaperLib.ProbabilityTheory.klDiv_withDensity_proximalRefMeasure_eq`, `PaperLib.ProbabilityTheory.hasDerivAt_partition_proximalRefMeasure`, `PaperLib.ProbabilityTheory.div_partition_proximalRefMeasure_eq`, `PaperLib.ProbabilityTheory.integral_proximalPotentialDot_sub`.
- `PaperLib.ProbabilityTheory.proximalEntropyDissipationRHS`, `PaperLib.ProbabilityTheory.proximalEntropyDissipationRHS_def`, `PaperLib.ProbabilityTheory.hasDerivAt_klDiv_proximalRefMeasure_nu`, `PaperLib.ProbabilityTheory.continuousOn_klDiv_proximalRefMeasure_nu`, `PaperLib.ProbabilityTheory.deriv_klDiv_proximalRefMeasure_nu_le`.

**Sources**: [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*; [Carmona & Delarue 2018](https://doi.org/10.1007/978-3-319-58920-6), *Probabilistic Theory of Mean Field Games with Applications I*; [Jordan, Kinderlehrer & Otto 1998](https://doi.org/10.1137/s0036141096303359), *The Variational Formulation of the Fokker-Planck Equation*; [Carrillo, McCann & Villani 2003](https://doi.org/10.4171/rmi/376), *Kinetic equilibration rates for granular media and related equations: entropy dissipation and mass transportation estimates*; [Hu, Ren, Šiška & Szpruch 2021](https://doi.org/10.1214/20-aihp1140), *Mean-field Langevin dynamics and energy landscape of neural networks*; [Holley & Stroock 1988](https://doi.org/10.1007/bf01224127), *Simulated annealing via Sobolev inequalities*


### Proximal-Gibbs Measures, Time-Averaged Mean-Field Flows, and Stationary Witness

`PaperLib.Probability.Diffusion.MeanFieldFlow.Flow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/MeanFieldFlow/Flow.lean) · 50 public theorems · 15 definitions · 995 lines

This module defines proximal-Gibbs reference measures, relative-entropy Lyapunov functionals, weak and positive-time regular time-averaged mean-field Fokker–Planck flows, and the stationary non-uniform two-player cosine witness:

1. **Proximal-Gibbs reference measures**: `proximalGibbs`, `isProbabilityMeasure_proximalGibbs`, `IsTorusLogSobolev.proximalGibbs`, and `klDiv_proximalGibbs_eq_freeEnergy`.
2. **Mean-field Lyapunov functionals**: `proximalPotential`, `proximalRefMeasure`, `componentEntropy`, `rEntropy`, `hatREntropy`, and `sLyapunov`.
3. **Weak and positive-time regular flows**: `cumAvgRate`, `IsWeakTimeAveragedFlow` (Duhamel formula, $\partial_t V_t^i$), and `IsRegularTimeAveragedFlow` (parabolic PDE, $L \log L$ and lower bounds, Duhamel density identity, finite `sLyapunov`).
4. **Stationary Gibbs witness**: `twoPlayerCosInteraction`, `nuStar`, `nuStar_ne_euclideanTorusHaar`, `isRegularTimeAveragedFlow_twoPlayerCosInteraction_nuStar`, and `sLyapunov_twoPlayerCosInteraction_nuStar`.

**Main declarations**

- `PaperLib.ProbabilityTheory.proximalGibbs`, `PaperLib.ProbabilityTheory.proximalGibbs_def`, `PaperLib.ProbabilityTheory.isProbabilityMeasure_proximalGibbs`, `PaperLib.ProbabilityTheory.IsTorusLogSobolev.proximalGibbs`, `PaperLib.ProbabilityTheory.klDiv_proximalGibbs_ne_top_iff`, `PaperLib.ProbabilityTheory.klDiv_proximalGibbs_eq_freeEnergy`.
- `PaperLib.ProbabilityTheory.proximalPotential`, `PaperLib.ProbabilityTheory.proximalRefMeasure`, `PaperLib.ProbabilityTheory.isProbabilityMeasure_proximalRefMeasure`, `PaperLib.ProbabilityTheory.componentEntropy`, `PaperLib.ProbabilityTheory.componentEntropyReal`, `PaperLib.ProbabilityTheory.rEntropy`, `PaperLib.ProbabilityTheory.hatREntropy`, `PaperLib.ProbabilityTheory.sLyapunov`, `PaperLib.ProbabilityTheory.sLyapunovReal`.
- `PaperLib.ProbabilityTheory.cumAvgRate`, `PaperLib.ProbabilityTheory.IsWeakTimeAveragedFlow`, `PaperLib.ProbabilityTheory.isWeakTimeAveragedFlow_iff`, `PaperLib.ProbabilityTheory.IsWeakTimeAveragedFlow.duhamel_integral`, `PaperLib.ProbabilityTheory.IsWeakTimeAveragedFlow.hasDerivAt_proximalPotential`.
- `PaperLib.ProbabilityTheory.IsRegularTimeAveragedFlow`, `PaperLib.ProbabilityTheory.isRegularTimeAveragedFlow_iff`, `PaperLib.ProbabilityTheory.IsRegularTimeAveragedFlow.hasTorusWeakGrad_sqrt`, `PaperLib.ProbabilityTheory.IsRegularTimeAveragedFlow.sLyapunov_ne_top`.
- `PaperLib.ProbabilityTheory.twoPlayerCosInteraction`, `PaperLib.ProbabilityTheory.isPairwiseZeroSum_twoPlayerCosInteraction`, `PaperLib.ProbabilityTheory.interactionM2_twoPlayerCosInteraction_eq_zero`, `PaperLib.ProbabilityTheory.nuStar`, `PaperLib.ProbabilityTheory.nuStarDensity`, `PaperLib.ProbabilityTheory.nuStar_ne_euclideanTorusHaar`, `PaperLib.ProbabilityTheory.isRegularTimeAveragedFlow_twoPlayerCosInteraction_nuStar`, `PaperLib.ProbabilityTheory.sLyapunov_twoPlayerCosInteraction_nuStar`.

**Sources**: [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*; [Carmona & Delarue 2018](https://doi.org/10.1007/978-3-319-58920-6), *Probabilistic Theory of Mean Field Games with Applications I*; [Jordan, Kinderlehrer & Otto 1998](https://doi.org/10.1137/s0036141096303359), *The Variational Formulation of the Fokker-Planck Equation*; [McKean 1966](https://doi.org/10.1073/pnas.56.6.1907), *A class of Markov processes associated with nonlinear parabolic equations*; [Hu, Ren, Šiška & Szpruch 2021](https://doi.org/10.1214/20-aihp1140), *Mean-field Langevin dynamics and energy landscape of neural networks*; [Holley & Stroock 1988](https://doi.org/10.1007/bf01224127), *Simulated annealing via Sobolev inequalities*


### Metastable Markov Renewal Excursions, Uniform Integrability, Hierarchy Absorption, and Scaling

`PaperLib.Probability.Diffusion.MetastableRenewal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/MetastableRenewal.lean) · 30 public theorems · 2 definitions · 1,264 lines

Reusable Layer 3 theory for geometric Markov renewal excursion series, $L^2$ uniform integrability of geometrically stopped cycle sums, multi-scale hierarchy absorption, and renewal/periodic homogenization scaling limits:

1. **Geometric excursion renewal series & exit ratio asymptotics**: exact window bounds for geometric excursion series and asymptotic ratio limits under multiplicative `(1 ± η)` envelopes.
2. **$L^2$ uniform integrability & geometric cycle moments**: $L^1$ uniform integrability from uniform $L^2$ bounds, the arithmetico-geometric sum `∑' k, (k + 1) * q ^ k = 1 / (1 - q) ^ 2`, first- and second-moment bounds for geometrically stopped cycle sums, and rescaled UI.
3. **Multi-scale hierarchy absorption**: Bernoulli escape bound `1 - (1 - δ) ^ n ≤ n * δ`, geometric block decay, and hierarchy occupation convergence under fast-entry / slow-exit scales.
4. **Renewal & periodic homogenization scaling bridge**: Slutsky scalar-product convergence in measure, random-time-scale LLNs (from a.s. LLN and Anscombe oscillation), homogenization drift transfer, and Lyapunov/Lindeberg–Feller CLTs for periodic cycle increments.
5. **Concrete `[Nontrivial]` witnesses & sharpness**: geometric coin-flip cycle witness on `ℕ` and heavy-tailed `p = 0` sharpness counterexample.

**Main declarations**

- `ProbabilityTheory.excursionSeries_ratio_bounds`, `ProbabilityTheory.tendsto_excursionSeries_ratio`, `ProbabilityTheory.tendsto_excursionSeries_ratio_of_tendsto_zero`: geometric excursion series ratio bounds and asymptotic exit ratio limits.
- `ProbabilityTheory.uniformIntegrable_of_norm_sq_bdd`, `ProbabilityTheory.uniformIntegrable_of_secondMoment_bdd`, `ProbabilityTheory.tsum_nat_add_one_mul_rpow`, `ProbabilityTheory.integrable_natCast_of_tail_le_geometric`, `ProbabilityTheory.integrable_sq_natCast_of_tail_le_geometric`, `ProbabilityTheory.integral_cycleSum_le`, `ProbabilityTheory.le_integral_cycleSum`, `ProbabilityTheory.integral_cycleSum_sq_le`, `ProbabilityTheory.uniformIntegrable_scaled_cycleSum`, `ProbabilityTheory.uniformIntegrable_rpow_cycleSum`: $L^2$ uniform integrability and geometric-stopped cycle moment bounds.
- `ProbabilityTheory.one_sub_rpow_le_mul`, `ProbabilityTheory.tendsto_one_sub_pow_atTop_zero`, `ProbabilityTheory.tendsto_hierarchyAbsorption_of_scaleSeparation`: Bernoulli escape inequality and multi-scale hierarchy absorption theorem.
- `ProbabilityTheory.tendstoInMeasure_smul_const`, `ProbabilityTheory.tendstoInMeasure_comp_randomIndex_of_tendsto_ae`, `ProbabilityTheory.tendstoInMeasure_randomTime_div`, `ProbabilityTheory.tendstoInMeasure_randomTime_div_of_anscombe`, `ProbabilityTheory.tendstoInMeasure_homogenized_of_randomTime`, `ProbabilityTheory.isLindebergArray_periodicCycle_of_moment_bdd`, `ProbabilityTheory.tendstoInDistribution_periodicCycle_of_moment_bdd`, `ProbabilityTheory.tendstoInDistribution_periodicCycle_of_tendsto_var`: renewal scaling laws and periodic cycle CLT bridges.
- `ProbabilityTheory.geomCoinMeasure`, `ProbabilityTheory.heavyTailNatMeasure`, `ProbabilityTheory.exists_metastableRenewal_witness`, `ProbabilityTheory.exists_cycleSum_unbounded_secondMoment_of_zero_escape`: `[Nontrivial]` geometric witness and `p = 0` sharpness counterexample.

**Sources**: [Freidlin & Wentzell 2012](https://doi.org/10.1007/978-3-642-25847-3), *Random Perturbations of Dynamical Systems*; [Meyn, Tweedie & Glynn 2009](https://doi.org/10.1017/cbo9780511626630), *Markov Chains and Stochastic Stability*; [Meyn & Tweedie 1993](https://doi.org/10.1017/s0001867800025532), *Stability of Markovian processes III: Foster–Lyapunov criteria for continuous-time processes*; [Pardoux & Veretennikov 2001](https://doi.org/10.1214/aop/1015345596), *On the Poisson Equation and Diffusion Approximation. I*


### Invariant Densities, Muckenhoupt–Poincaré Inequality, and Asymptotic Variance for 1D Diffusions

`PaperLib.Probability.Diffusion.MuckenhouptPoincare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/MuckenhouptPoincare.lean) · 77 public theorems · 17 definitions · 1,488 lines

`ProbabilityTheory.IsErgodicDiffusionCoeff`, `diffusionInvariantDensity`/`diffusionInvariantMeasure` (with `scaleDeriv`/`speedDensity` bridges and tail bounds), `variance_le_muckenhouptPoincare` / `variance_le_diffusionPoincareConst`, `diffusionAsympVarSq_le_two_mul_poincare`, OU `gaussianReal 0 1`, and Brownian non-example.

**Main declarations**

- `IsErgodicDiffusionCoeff`, `diffusionPotentialG`, `diffusionInvariantZ`, `diffusionInvariantDensity`, `diffusionInvariantMeasure`, `diffusionFlux`, `diffusionCdf`, `diffusionComplCdf`, `diffusionMuckenhouptPos`, `diffusionMuckenhouptPosReal`, `diffusionMuckenhouptNeg`, `diffusionMuckenhouptNegReal`, `diffusionPoincareConst`, `variance_le_muckenhouptPoincare`, `variance_le_diffusionPoincareConst`, `diffusionCenteredObs`, `diffusionTailIntegral`, `diffusionTailIntegral_eq_neg_Iic`, `diffusionAsympVarSq`, `diffusionAsympVar`, `diffusionAsympVarSq_le_two_mul_poincare`, `isErgodicDiffusionCoeff_ou`, `diffusionInvariantMeasure_ou_eq_gaussianReal`, `not_isErgodicDiffusionCoeff_zero_drift`.

**Sources**: [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Muckenhoupt 1972](https://doi.org/10.4064/sm-44-1-31-38), *Hardy's inequality with weights*; [Kipnis & Varadhan 1986](https://doi.org/10.1007/bf01210789), *Central limit theorem for additive functionals of reversible Markov processes and applications to simple exclusions*; [Bakry & Émery 1985](https://doi.org/10.1007/bfb0075847), *Diffusions hypercontractives*


### Stationary Path-Space Measure, Ergodicity, and Birkhoff Theorem for OU Diffusions

`PaperLib.Probability.Diffusion.MultivariateOUErgodic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/MultivariateOUErgodic.lean) · 6 public theorems · 3 definitions · 826 lines

This module constructs the stationary path-space law of the multivariate affine Ornstein–Uhlenbeck diffusion $$\mathrm{d}X_t = (-M X_t + b)\,\mathrm{d}t + \sigma_0\,\mathrm{d}W_t$$ on $C(\mathbb{R}_{\ge 0}, \mathbb{R}^\iota)$ and establishes its stationarity, shift invariance, shift ergodicity, and continuous-time Birkhoff ergodic theorem from arbitrary initial states under Hurwitz stability and standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.multivariateOUStationaryPathLaw`, `ProbabilityTheory.multivariateOUStationaryPathLaw_def`, `ProbabilityTheory.instIsProbabilityMeasureMultivariateOUStationaryPathLaw`, `ProbabilityTheory.hasLaw_eval_multivariateOUStationaryPathLaw`: stationary path-space probability measure obtained by binding `multivariateOUStationaryMeasure M b σ₀` with `multivariateOUPathLaw M b σ₀`, and its time-$t$ stationary Gaussian marginals.
- `ProbabilityTheory.measurePreserving_pathShift_multivariateOUStationaryPathLaw`, `ProbabilityTheory.ergodic_pathShift_multivariateOUStationaryPathLaw`: measure preservation and ergodicity of the unit-time path shift `pathShift 1` under `multivariateOUStationaryPathLaw M b σ₀` (covering both $\sigma_0 = 0$ and $\sigma_0 \ne 0$ via Pinsker's inequality and $\pi$-$\lambda$ factorization).
- `ProbabilityTheory.ae_tendsto_timeAvg_multivariateOUPathLaw`, `ProbabilityTheory.IsIndepBrownian.ae_tendsto_timeAvg_multivariateOUPathwise`: continuous-time Birkhoff ergodic convergence $T^{-1} \int_0^T f(X_t)\,\mathrm{d}t \to \int f\,\mathrm{d}\pi$ almost surely from every initial point $x_0 \in \mathbb{R}^\iota$ for quadratic-Lipschitz observables via synchronous coupling.

**Sources**: [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Uhlenbeck & Ornstein 1930](https://doi.org/10.1103/physrev.36.823), *On the Theory of the Brownian Motion*; [Doob 1942](https://doi.org/10.2307/1968873), *The Brownian Movement and Stochastic Equations*; [Pavliotis 2014](https://doi.org/10.1007/978-1-4939-1323-7), *Stochastic Processes and Applications*


### Canonical Path-Space Law, Feller Property, and Gaussian Marginals for OU Diffusions

`PaperLib.Probability.Diffusion.MultivariateOULaw` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/MultivariateOULaw.lean) · 15 public theorems · 6 definitions · 953 lines

This module constructs the canonical continuous-path representation and path-space law of the multivariate affine Ornstein–Uhlenbeck diffusion $$\mathrm{d}X_t = (-M X_t + b)\,\mathrm{d}t + \sigma_0\,\mathrm{d}W_t$$ on $C(\mathbb{R}_{\ge 0}, \mathbb{R}^\iota)$ and proves its Feller, Markov, and Gaussian marginal properties under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.canonicalWienerFamilyMeasure`, `ProbabilityTheory.canonicalWienerFamilyMeasure_def`, `ProbabilityTheory.instIsProbabilityMeasureCanonicalWienerFamilyMeasure`, `ProbabilityTheory.canonicalWienerFamilyProcess`, `ProbabilityTheory.canonicalWienerFamilyProcess_def`, `ProbabilityTheory.canonicalWienerFamilyProcess_apply`, `ProbabilityTheory.isIndepBrownian_canonicalWienerFamilyProcess`: canonical product Wiener probability measure on $\iota \to C(\mathbb{R}_{\ge 0}, \mathbb{R})$ and its coordinate independent Brownian motion.
- `ProbabilityTheory.multivariateOUPathMap`, `ProbabilityTheory.multivariateOUPathMap_def`, `ProbabilityTheory.multivariateOUPathMap_apply`, `ProbabilityTheory.multivariateOUPathMap_zero`, `ProbabilityTheory.continuous_multivariateOUPathMap`, `ProbabilityTheory.measurable_multivariateOUPathMap`: continuous-path Ornstein–Uhlenbeck solution map into $C(\mathbb{R}_{\ge 0}, \mathbb{R}^\iota)$ and its joint continuity and measurability.
- `ProbabilityTheory.multivariateOUPathLaw`, `ProbabilityTheory.multivariateOUPathLaw_def`, `ProbabilityTheory.instIsProbabilityMeasureMultivariateOUPathLaw`, `ProbabilityTheory.isMarkovPathLawFamily_multivariateOUPathLaw`, `ProbabilityTheory.isFellerPathLawFamily_multivariateOUPathLaw`: canonical path-space law family and its Markov and Feller properties.
- `ProbabilityTheory.hasLaw_eval_multivariateOUPathLaw`, `ProbabilityTheory.IsIndepBrownian.exists_path_hasLaw_multivariateOUPathLaw`, `ProbabilityTheory.IsIndepBrownian.hasLaw_multivariateOUPathwise`: finite-horizon Gaussian marginal laws and continuous-path law transfer for arbitrary independent Brownian motions.

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Uhlenbeck & Ornstein 1930](https://doi.org/10.1103/physrev.36.823), *On the Theory of the Brownian Motion*; [Doob 1942](https://doi.org/10.2307/1968873), *The Brownian Movement and Stochastic Equations*; [Pavliotis 2014](https://doi.org/10.1007/978-1-4939-1323-7), *Stochastic Processes and Applications*


### Pathwise Multivariate Ornstein–Uhlenbeck Diffusions

`PaperLib.Probability.Diffusion.MultivariateOUPathwise` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/MultivariateOUPathwise.lean) · 11 public theorems · 1 definitions · 505 lines

This module constructs Doob's pathwise integration-by-parts representation of the multivariate affine Ornstein–Uhlenbeck SDE $$\mathrm{d}X_t = (-M X_t + b)\,\mathrm{d}t + \sigma_0\,\mathrm{d}W_t$$ on `EuclideanSpace ℝ ι`, proves the initial condition, path continuity, affine separation from the deterministic mean flow, the pathwise integral equation, global uniqueness without Lipschitz hypotheses, the pathwise time-shift cocycle identity, and strong filtration adaptedness under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.multivariateOUPathwise`, `ProbabilityTheory.multivariateOUPathwise_def`, `ProbabilityTheory.multivariateOUPathwise_apply`, `ProbabilityTheory.multivariateOUPathwise_zero`: pathwise Duhamel/integration-by-parts construction and initial value.
- `ProbabilityTheory.continuous_multivariateOUPathwise`, `ProbabilityTheory.multivariateOUPathwise_sub_mean`, `ProbabilityTheory.multivariateOUPathwise_eq_add_initial`: sample-path continuity and affine initial-state decomposition.
- `ProbabilityTheory.multivariateOUPathwise_eq_integral`, `ProbabilityTheory.eq_multivariateOUPathwise_of_integral_eq`, `ProbabilityTheory.existsUnique_continuous_multivariateOU_integral_eq`: pathwise integral equation and global uniqueness of continuous solutions.
- `ProbabilityTheory.multivariateOUPathwise_add`, `ProbabilityTheory.stronglyAdapted_multivariateOUPathwise`: pathwise time-shift cocycle and strong filtration adaptedness.

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Øksendal 2003](https://doi.org/10.1007/978-3-642-14394-6), *Stochastic Differential Equations*; [Doob 1942](https://doi.org/10.2307/1968873), *The Brownian Movement and Stochastic Equations*; [Uhlenbeck & Ornstein 1930](https://doi.org/10.1103/physrev.36.823), *On the Theory of the Brownian Motion*


### Invariant-Measure Uniqueness, Non-Hurwitz Instability, and Isotropic OU Laws

`PaperLib.Probability.Diffusion.MultivariateOUStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/MultivariateOUStability.lean) · 13 public theorems · 0 definitions · 940 lines

This module develops uniqueness and nonexistence criteria for invariant probability measures of the multivariate affine Ornstein–Uhlenbeck transition kernel $$\mathrm{d}X_t = (-M X_t + b)\,\mathrm{d}t + \sigma_0\,\mathrm{d}B_t$$ on `EuclideanSpace ℝ ι`, together with equilibrium-centered eigenvector growth bounds and exact isotropic product-Gaussian specializations under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.eq_multivariateOUStationaryMeasure_of_invariant`, `ProbabilityTheory.existsUnique_invariant_multivariateOUKernel`: uniqueness of the stationary Gaussian invariant probability measure for every step size $t > 0$ when $-M$ is Hurwitz stable.
- `ProbabilityTheory.sq_mul_le_trace_multivariateOUCov_of_not_isHurwitzStable`, `ProbabilityTheory.not_exists_invariant_multivariateOUKernel_of_not_isHurwitzStable`, `ProbabilityTheory.mul_sq_mul_le_trace_multivariateOUCov_of_orthonormal_left_kernel`: linear covariance-trace growth along unstable eigendirections and orthonormal left-kernel modes, and nonexistence of invariant probability measures when $-M$ fails to be Hurwitz stable and $\sigma_0 \ne 0$.
- `ProbabilityTheory.multivariateOUMean_eq_of_toEuclideanLin_eq`, `ProbabilityTheory.multivariateOUMean_add_eigenvector`, `ProbabilityTheory.norm_multivariateOUMean_add_eigenvector_ge`: equilibrium invariance and exponential divergence along eigenvectors without assuming invertibility of $M$.
- `ProbabilityTheory.multivariateOUStationaryMean_smul_one`, `ProbabilityTheory.multivariateOUStationaryCov_smul_one`, `ProbabilityTheory.integral_norm_sq_multivariateOUStationaryMeasure_smul_one`, `ProbabilityTheory.map_ofLp_multivariateGaussian_diagonal`, `ProbabilityTheory.map_slices_multivariateOUStationaryMeasure_smul_one`: closed-form isotropic scalar-drift stationary laws, product factorization of diagonal multivariate Gaussians, and row-slice independence under $M = \alpha I$.

**Sources**: [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Pavliotis 2014](https://doi.org/10.1007/978-1-4939-1323-7), *Stochastic Processes and Applications*; [Uhlenbeck & Ornstein 1930](https://doi.org/10.1103/physrev.36.823), *On the Theory of the Brownian Motion*; [Doob 1942](https://doi.org/10.2307/1968873), *The Brownian Movement and Stochastic Equations*; [Meyn & Tweedie 1993](https://doi.org/10.1017/s0001867800025532), *Stability of Markovian processes III: Foster–Lyapunov criteria for continuous-time processes*


### Stationary Distributions, Lyapunov Convergence, and Invariance for OU Diffusions

`PaperLib.Probability.Diffusion.MultivariateOUStationary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/MultivariateOUStationary.lean) · 29 public theorems · 3 definitions · 878 lines

This module bridges the finite-horizon Ornstein–Uhlenbeck covariance to the continuous controllability Gramian, constructs the stationary Gaussian mean, covariance, and probability measure, proves exponential convergence of means, covariances, and second moments under Hurwitz stability, characterizes the stationary covariance as the unique solution of the continuous algebraic Lyapunov equation, and establishes stationary invariance under the transition kernel for $$\mathrm{d}X_t = (-M X_t + b)\,\mathrm{d}t + \sigma_0\,\mathrm{d}B_t$$ on `EuclideanSpace ℝ ι` under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.multivariateOUCov_eq_continuousControllabilityGramian`: exact bridge identifying `multivariateOUCov M σ₀ t` with `Matrix.continuousControllabilityGramian (-M) (σ₀ • 1) t` for all $t \ge 0$.
- `ProbabilityTheory.multivariateOUStationaryMean`, `ProbabilityTheory.multivariateOUStationaryMean_def`, `ProbabilityTheory.multivariateOUStationaryMean_apply`, `ProbabilityTheory.multivariateOUStationaryMean_zero`, `ProbabilityTheory.mulVec_ofLp_multivariateOUStationaryMean`, `ProbabilityTheory.toEuclideanLin_multivariateOUStationaryMean`, `ProbabilityTheory.multivariateOUStationaryCov`, `ProbabilityTheory.multivariateOUStationaryCov_def`, `ProbabilityTheory.multivariateOUStationaryCov_apply`, `ProbabilityTheory.multivariateOUStationaryCov_zero_vol`, `ProbabilityTheory.isSymm_multivariateOUStationaryCov`, `ProbabilityTheory.posSemidef_multivariateOUStationaryCov`, `ProbabilityTheory.posDef_multivariateOUStationaryCov`, `ProbabilityTheory.multivariateOUStationaryMeasure`, `ProbabilityTheory.multivariateOUStationaryMeasure_def`, `ProbabilityTheory.instIsProbabilityMeasureMultivariateOUStationaryMeasure`, `ProbabilityTheory.integral_id_multivariateOUStationaryMeasure`, `ProbabilityTheory.covMatrix_multivariateOUStationaryMeasure`: stationary mean $\mu_\infty = M^{-1} b$, infinite-horizon Gramian covariance $\Sigma_\infty$, and Gaussian stationary probability measure $\pi = \mathcal{N}(\mu_\infty, \Sigma_\infty)$ with strict positive definiteness when $-M$ is Hurwitz stable and $\sigma_0 \ne 0$.
- `ProbabilityTheory.multivariateOUMean_sub_multivariateOUStationaryMean`, `ProbabilityTheory.multivariateOUMean_multivariateOUStationaryMean`, `ProbabilityTheory.exists_norm_multivariateOUMean_sub_le`, `ProbabilityTheory.tendsto_multivariateOUMean`, `ProbabilityTheory.tendsto_multivariateOUCov`, `ProbabilityTheory.multivariateOUStationaryCov_eq_add_propagator`, `ProbabilityTheory.exists_l2_opNorm_multivariateOUCov_sub_le`: Hurwitz exponential contraction and convergence of deterministic means and finite-horizon covariances.
- `ProbabilityTheory.mul_multivariateOUStationaryCov_add_mul_transpose`, `ProbabilityTheory.eq_multivariateOUStationaryCov_of_mul_add_mul_transpose_eq`, `ProbabilityTheory.existsUnique_mul_add_mul_transpose_eq`, `ProbabilityTheory.integral_norm_sq_multivariateOUStationaryMeasure`, `ProbabilityTheory.exists_abs_integral_norm_sq_multivariateOUKernel_sub_le`, `ProbabilityTheory.tendsto_integral_norm_sq_multivariateOUKernel`: continuous algebraic Lyapunov equation existence and uniqueness, stationary second moment, and exponential second-moment convergence.
- `ProbabilityTheory.invariant_multivariateOUKernel`: invariance of the stationary Gaussian measure $\pi$ under the Ornstein–Uhlenbeck transition kernel $P_t$ for $t \ge 0$ when $-M$ is Hurwitz stable.

**Sources**: [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Liptser & Shiryayev 1977](https://doi.org/10.1007/978-1-4757-1665-8), *Statistics of Random Processes I*; [Uhlenbeck & Ornstein 1930](https://doi.org/10.1103/physrev.36.823), *On the Theory of the Brownian Motion*; [Doob 1942](https://doi.org/10.2307/1968873), *The Brownian Movement and Stochastic Equations*; [Pavliotis 2014](https://doi.org/10.1007/978-1-4939-1323-7), *Stochastic Processes and Applications*


### Multivariate Affine Ornstein–Uhlenbeck Semigroups and Transition Kernels

`PaperLib.Probability.Diffusion.MultivariateOrnsteinUhlenbeck` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/MultivariateOrnsteinUhlenbeck.lean) · 44 public theorems · 4 definitions · 839 lines

Flags: 1 formalization caveat

This module develops the matrix-exponential propagator, affine drift semigroup, finite-horizon Gramian covariance matrices solving the differential Lyapunov equation, strict positive definiteness under nondegenerate noise, Markov Gaussian transition kernels, Chapman–Kolmogorov composition, exact first and second moments, dimension-free fourth-moment bounds, and scalar specializations for $\mathrm{d}X_t = (-M X_t + b)\,\mathrm{d}t + \sigma_0\,\mathrm{d}B_t$ on `EuclideanSpace ℝ ι` under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.multivariateOUPropagator`, `ProbabilityTheory.multivariateOUMean`: matrix propagator $\exp(-t M)$ and affine drift flow $m(t, x_0)$.
- `ProbabilityTheory.multivariateOUCov`: finite-horizon Gramian covariance $\Sigma_t$ with symmetry, positive semidefiniteness, strict positive definiteness (`σ₀ ≠ 0`, `0 < t`), differential Lyapunov equation, trace derivative, and semigroup cocycle identity.
- `ProbabilityTheory.multivariateOUKernel`, `ProbabilityTheory.integral_norm_pow_four_multivariateGaussian_zero_le`: Markov Gaussian transition kernel family with Chapman–Kolmogorov law and first, second, and fourth moments.
- `ProbabilityTheory.multivariateOUPropagator_fin_one`, `ProbabilityTheory.multivariateOUMean_fin_one`, `ProbabilityTheory.multivariateOUCov_fin_one`: one-dimensional closed-form specialization on `Fin 1` and coupled `Fin 2` nondegeneracy checks.

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Uhlenbeck & Ornstein 1930](https://doi.org/10.1103/physrev.36.823), *On the Theory of the Brownian Motion*; [Doob 1942](https://doi.org/10.2307/1968873), *The Brownian Movement and Stochastic Equations*; [Pavliotis 2014](https://doi.org/10.1007/978-1-4939-1323-7), *Stochastic Processes and Applications*


### Uniqueness of Reflected Brownian Path-Law Families via Screened Neumann Resolvent

`PaperLib.Probability.Diffusion.NeumannPathUniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/NeumannPathUniqueness.lean) · 7 public theorems · 2 definitions · 1,433 lines

This module proves uniqueness of reflected Brownian continuous-path law families on (possibly unbounded) open Euclidean domains $\Omega \subseteq \mathbb{R}^d$ with uniformly $C^{2,\alpha}$ defining-function boundaries ($\alpha \in (0, 1)$) by combining the compact-ball $C^2_c$ screened Neumann test-function pairs of `PaperLib.Probability.Diffusion.LocalNeumannLift` with exponentially damped optional stopping, Weierstrass Laplace-transform injectivity, smooth convolution approximation, and Markov finite-dimensional marginal induction.

**Main definitions**

- `PaperLib.ProbabilityTheory.IsNeumannSubmartingaleFamily`: Stroock–Varadhan Neumann submartingale continuous-path law family predicate on $\Omega \subseteq \mathbb{R}^d$.

**Main results**

- `PaperLib.ProbabilityTheory.isNeumannSubmartingaleFamily_iff`: logical characterization of `IsNeumannSubmartingaleFamily`.
- `PaperLib.ProbabilityTheory.submartingale_exp_damped`: exponential damping transfers the Dynkin submartingale property for $\psi \in C^2(\mathbb{R}^d)$ with bounded $\psi$ and $\Delta\psi$ to $N_t^\psi(\omega) = e^{-\lambda t}\psi(\omega_t) - \psi(\omega_0) - \int_0^t e^{-\lambda s}(\frac{1}{2}\Delta\psi(\omega_s) - \lambda\psi(\omega_s))\,\mathrm{d}s$.
- `PaperLib.ProbabilityTheory.integral_stopped_submartingale_nonneg`: nonnegativity of the stopped expectation $\mathbb{E}[N_\sigma] \ge 0$ for continuous submartingales with $N_0 = 0$ at bounded stopping times $\sigma \le T$.
- `PaperLib.ProbabilityTheory.laplace_integral_eq_of_isNeumannSubmartingaleFamily`: screened Neumann resolvent identification of the Laplace transform $\int_0^\infty e^{-\lambda s} \mathbb{E}_{P_z}[g(\omega_s)]\,\mathrm{d}s = u_{\mathrm{cl}}(z)$ for $g \in C^\infty_c(\mathbb{R}^d)$.
- `PaperLib.ProbabilityTheory.eq_of_laplace_integral_eq`: injectivity of the Laplace transform on bounded continuous functions $\mathbb{R}_{\ge 0} \to \mathbb{R}$.
- `PaperLib.ProbabilityTheory.eval_map_eq_of_isNeumannSubmartingaleFamily`: equality of one-time marginals $(P_1(z)) \circ \mathrm{eval}_t^{-1} = (P_2(z)) \circ \mathrm{eval}_t^{-1}$.
- `PaperLib.ProbabilityTheory.isNeumannSubmartingaleFamily_unique`: global uniqueness $P_1 = P_2$ of Neumann submartingale path-law families on uniformly $C^{2,\alpha}$ defining-function domains.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Uniqueness of Reflected Brownian Path-Law Families via Screened Neumann Resolvent. (7 declarations; Stroock & Varadhan 1971; Ethier & Kurtz 1987; Kallenberg 2021)

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Stroock & Varadhan 1971](https://doi.org/10.1002/cpa.3160240206), *Diffusion processes with boundary conditions*; [Ethier & Kurtz 1987](https://doi.org/10.2307/2531839), *Markov Processes: Characterization and Convergence.*


### Non-Compact Generator-Adjoint Vanishing and Cutoff-Commutator Criteria

`PaperLib.Probability.Diffusion.NoncompactAdjoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/NoncompactAdjoint.lean) · 13 public theorems · 0 definitions · 715 lines

On a compact state space, an invariant probability measure $m$ of a Markov diffusion with generator $L$ automatically satisfies $\int L F\,\mathrm{d}m = 0$ for every smooth observable $F$. On a non-compact state space, integrability $F, L F \in L^1(m)$ together with compactly supported stationarity $\int L\varphi\,\mathrm{d}m = 0$ ($\varphi \in C_c^2$) does **not** suffice to force $\int L F\,\mathrm{d}m = 0$, because probability flux can escape to infinity or an open boundary.

**Main declarations**

- `ProbabilityTheory.lyapunov_domination_iff_tendsto_div_zero`, `ProbabilityTheory.stopped_lyapunov_integral_le_exp_mul`, `ProbabilityTheory.stopped_lyapunov_integral_le_exp_mul_prob`, `ProbabilityTheory.tendsto_stopped_integral_of_lyapunov`, `ProbabilityTheory.tendsto_stopped_setIntegral_Ioc`, `ProbabilityTheory.ae_dynkin_formula_of_stopped_lyapunov`, `ProbabilityTheory.integral_eq_zero_of_stopped_lyapunov`, `ProbabilityTheory.integral_eq_zero_of_stopped_supermartingale_lyapunov`.
- `ProbabilityTheory.cutoff_commutator_eq_carreDuChamp`, `ProbabilityTheory.integral_eq_zero_of_cutoff_commutator`, `ProbabilityTheory.integral_eq_zero_of_carreDuChamp_cutoff`, `ProbabilityTheory.bilinearCarreDuChamp_diffusionGenerator_of_nhds`, `ProbabilityTheory.abs_bilinearCarreDuChamp_diffusionGenerator_le`.

**Sources**: [Bogachev, Krylov, Röckner & Shaposhnikov 2015](https://doi.org/10.1090/surv/207), *Fokker–Planck–Kolmogorov Equations*; [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Meyn & Tweedie 1993](https://doi.org/10.1017/s0001867800025532), *Stability of Markovian processes III: Foster–Lyapunov criteria for continuous-time processes*; [Bakry & Émery 1985](https://doi.org/10.1007/bfb0075847), *Diffusions hypercontractives*


### Ornstein–Uhlenbeck Transition Kernel, Mehler Specialization, and Reversible Invariance

`PaperLib.Probability.Diffusion.OrnsteinUhlenbeck` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/OrnsteinUhlenbeck.lean) · 36 public theorems · 6 definitions · 634 lines

Flags: 2 formalization caveats

This module constructs the one-dimensional Ornstein–Uhlenbeck Gaussian Markov transition kernel, semigroup, stationary Gaussian probability measure, and variance-form differential generator, and establishes the Chapman–Kolmogorov composition law, Mehler specialization, and reversible stationary invariance:

1. **Gaussian transition kernel, semigroup, stationary law, and generator** (`ProbabilityTheory.ornsteinUhlenbeckMean`, `ProbabilityTheory.ornsteinUhlenbeckVar`, `ProbabilityTheory.ornsteinUhlenbeckKernel`, `ProbabilityTheory.ornsteinUhlenbeckSemigroup`, `ProbabilityTheory.ornsteinUhlenbeckStationaryMeasure`, `ProbabilityTheory.ornsteinUhlenbeckGenerator`): conditional mean $m_t(x) = \mu + e^{-\gamma t}(x - \mu)$, conditional variance $v_t = \frac{\sigma^2}{2\gamma}(1 - e^{-2\gamma t})$, Markov kernel $\kappa_t(x, \cdot) = \mathcal{N}(m_t(x), v_t)$, standard-Gaussian expectation representation of $P_t f$, stationary Gaussian law $\pi_{\gamma,\mu,\sigma}$, and generator $\mathcal{L}_{\mathrm{OU}}$.
2. **Chapman–Kolmogorov semigroup law and Mehler specialization** (`ProbabilityTheory.ornsteinUhlenbeckKernel_zero`, `ProbabilityTheory.ornsteinUhlenbeckKernel_add`, `ProbabilityTheory.ornsteinUhlenbeckSemigroup_add`, `ProbabilityTheory.ornsteinUhlenbeckSemigroup_eq_mehler`, `ProbabilityTheory.mehler_add`): kernel composition $\kappa_{s+t} = \kappa_t \circ \kappa_s$, semigroup property on `MeasureTheory.IsBoundedMeasurable` observables, and coincidence at $(1, 0, \sqrt{2})$ with `TauCeti.Probability.mehler`.
3. **Reversibility, stationary invariance, $L^2$ symmetry, and non-invariance witness** (`ProbabilityTheory.isReversible_ornsteinUhlenbeckKernel`, `ProbabilityTheory.invariant_ornsteinUhlenbeckKernel`, `ProbabilityTheory.integral_mul_ornsteinUhlenbeckSemigroup_comm`, `ProbabilityTheory.not_invariant_ornsteinUhlenbeckKernel_of_ne`): planar Gaussian reflection proof of detailed balance and $L^2(\pi_{\gamma,\mu,\sigma})$ self-adjointness, together with non-invariance of shifted Gaussian measures $\mathcal{N}(\nu, \frac{\sigma^2}{2\gamma})$ for $\nu \ne \mu$ and $t > 0$.

**Main declarations**

- `ProbabilityTheory.ornsteinUhlenbeckMean`, `ProbabilityTheory.ornsteinUhlenbeckVar`, `ProbabilityTheory.ornsteinUhlenbeckKernel`, `ProbabilityTheory.ornsteinUhlenbeckSemigroup`, `ProbabilityTheory.ornsteinUhlenbeckStationaryMeasure`, `ProbabilityTheory.ornsteinUhlenbeckGenerator`: conditional Gaussian moments, Markov kernel, semigroup, stationary law, and differential generator of the Ornstein–Uhlenbeck process.
- `ProbabilityTheory.ornsteinUhlenbeckKernel_add`, `ProbabilityTheory.ornsteinUhlenbeckSemigroup_add`, `ProbabilityTheory.ornsteinUhlenbeckSemigroup_eq_mehler`, `ProbabilityTheory.mehler_add`: Chapman–Kolmogorov kernel composition, semigroup law, and coincidence with `TauCeti.Probability.mehler` at $(1, 0, \sqrt{2})$.
- `ProbabilityTheory.isReversible_ornsteinUhlenbeckKernel`, `ProbabilityTheory.invariant_ornsteinUhlenbeckKernel`, `ProbabilityTheory.integral_mul_ornsteinUhlenbeckSemigroup_comm`, `ProbabilityTheory.not_invariant_ornsteinUhlenbeckKernel_of_ne`: detailed-balance reversibility, stationarity, $L^2(\pi_{\gamma,\mu,\sigma})$ symmetry, and negative witness for shifted Gaussian laws.

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Uhlenbeck & Ornstein 1930](https://doi.org/10.1103/physrev.36.823), *On the Theory of the Brownian Motion*; [Doob 1942](https://doi.org/10.2307/1968873), *The Brownian Movement and Stochastic Equations*; [Gardiner 1983](https://doi.org/10.1007/978-3-662-02377-8), *Handbook of Stochastic Methods*


### Pathwise Ornstein–Uhlenbeck Process: Wiener Integral, Covariance, Gaussianity, and Markov Law

`PaperLib.Probability.Diffusion.OrnsteinUhlenbeckCovariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/OrnsteinUhlenbeckCovariance.lean) · 17 public theorems · 2 definitions · 828 lines

This module bridges Doob's pathwise Langevin process `ProbabilityTheory.ornsteinUhlenbeckPathwise` (from `PaperLib.Probability.Diffusion.BakryEmery`) to the Paley–Wiener–Zygmund `L²` integral `IsPreBrownianReal.wienerIntegralL2` and establishes its Gaussian process law, exact covariance, strict upper-tail monotonicity, and Markovian conditional-residual independence.

**Main declarations**

- `ProbabilityTheory.IsPreBrownianReal.wienerIntegralL2_restriction_eq`: cross-horizon consistency.
- `ProbabilityTheory.IsBrownianReal.ornsteinUhlenbeckPathwise_ae_eq_wienerIntegralL2`, `ProbabilityTheory.IsBrownianReal.memLp_ornsteinUhlenbeckPathwise`, `ProbabilityTheory.IsBrownianReal.integral_ornsteinUhlenbeckPathwise`.
- `ProbabilityTheory.IsBrownianReal.covariance_ornsteinUhlenbeckPathwise`, `ProbabilityTheory.IsBrownianReal.covariance_ornsteinUhlenbeckPathwise_std`, `ProbabilityTheory.IsBrownianReal.variance_ornsteinUhlenbeckPathwise`, `ProbabilityTheory.IsBrownianReal.strictMono_variance_ornsteinUhlenbeckPathwise`.
- `ProbabilityTheory.IsBrownianReal.isGaussianProcess_ornsteinUhlenbeckPathwise`, `ProbabilityTheory.IsBrownianReal.hasLaw_ornsteinUhlenbeckPathwise`, `ProbabilityTheory.IsBrownianReal.strictMono_probReal_Ioi_ornsteinUhlenbeckPathwise`, `ProbabilityTheory.IsBrownianReal.strictMonoOn_probReal_Ioi_ornsteinUhlenbeckPathwise`.
- `ProbabilityTheory.IsBrownianReal.indepFun_sub_mean_ornsteinUhlenbeckPathwise`, `ProbabilityTheory.IsBrownianReal.indepFun_sub_mean_ornsteinUhlenbeckPathwise_eval`, `ProbabilityTheory.IsBrownianReal.hasLaw_sub_mean_ornsteinUhlenbeckPathwise`.
- `ProbabilityTheory.exists_gluedWiener_ornsteinUhlenbeckCovariance_witness`, `ProbabilityTheory.not_integral_gluedWiener_ornsteinUhlenbeckPathwise_drift_eq_zero`.

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Doob 1942](https://doi.org/10.2307/1968873), *The Brownian Movement and Stochastic Equations*; [Uhlenbeck & Ornstein 1930](https://doi.org/10.1103/physrev.36.823), *On the Theory of the Brownian Motion*


### Multivariate Ornstein--Uhlenbeck Smoothing and Reverse Conditional Laws

`PaperLib.Probability.Diffusion.OrnsteinUhlenbeckSmoothing.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/OrnsteinUhlenbeckSmoothing/Basic.lean) · 44 public theorems · 5 definitions · 702 lines

Flags: 2 formalization caveats

This module develops the forward Ornstein--Uhlenbeck (OU) smoothing channel `U = √(1 - σ ^ 2) • X + σ • Z` on a finite-dimensional real inner product space `E`, with independent standard Gaussian noise `Z ~ stdGaussian E` and `X ~ P`:

- `PaperLib.ProbabilityTheory.ouPerturb`: the affine noise map `(x, z) ↦ √(1 - σ ^ 2) • x + σ • z`.
- `PaperLib.ProbabilityTheory.ouKernelPDF`: the isotropic Gaussian transition density `κ_σ(u, x)` for `0 < σ` (vanishing for `σ ≤ 0`).
- `PaperLib.ProbabilityTheory.ouLaw`: the smoothed marginal law `(P.prod (stdGaussian E)).map (ouPerturb σ)`.
- `PaperLib.ProbabilityTheory.ouSmoothedPDF`: the continuous, everywhere strictly positive, unit-integral Lebesgue density `q_P(u, σ) = ∫ x, κ_σ(u, x) ∂P` of `ouLaw P σ` for `0 < σ`.
- `PaperLib.ProbabilityTheory.ouReverseKernel`: the reverse Markov kernel matching `Kernel.id` at `σ = 0` and `expQuadLinearTilt P ((√(1 - σ ^ 2) / σ ^ 2) • u) ((1 - σ ^ 2) / σ ^ 2)` for `0 < σ ∧ σ ≤ 1`.
- `PaperLib.ProbabilityTheory.compProd_ouLaw_ouReverseKernel_eq` and `PaperLib.ProbabilityTheory.condDistrib_fst_ouPerturb_ae_eq`: joint disintegration and `condDistrib` identification `condDistrib Prod.fst (ouPerturb σ) (P.prod (stdGaussian E)) =ᵐ[ouLaw P σ] ouReverseKernel P σ` for `0 ≤ σ ∧ σ ≤ 1`.

**Main declarations**

- `PaperLib.ProbabilityTheory.ouPerturb`, `PaperLib.ProbabilityTheory.ouKernelPDF`, `PaperLib.ProbabilityTheory.ouKernelPDF_eq_mul_expQuadLinearWeight`.
- `PaperLib.ProbabilityTheory.ouLaw`, `PaperLib.ProbabilityTheory.ouSmoothedPDF`, `PaperLib.ProbabilityTheory.map_add_smul_stdGaussian`, `PaperLib.ProbabilityTheory.ouLaw_eq_withDensity`, `PaperLib.ProbabilityTheory.hasPDF_ouLaw`, `PaperLib.ProbabilityTheory.pdf_ouLaw`, `PaperLib.ProbabilityTheory.integral_ouSmoothedPDF_eq_one`.
- `PaperLib.ProbabilityTheory.ouReverseKernel`, `PaperLib.ProbabilityTheory.isMarkovKernel_ouReverseKernel`, `PaperLib.ProbabilityTheory.ouReverseKernel_eq_withDensity`, `PaperLib.ProbabilityTheory.integral_ouReverseKernel_eq_div`, `PaperLib.ProbabilityTheory.compProd_ouLaw_ouReverseKernel_eq`, `PaperLib.ProbabilityTheory.condDistrib_fst_ouPerturb_ae_eq`.

**Sources**: [Efron 2011](https://doi.org/10.1198/jasa.2011.tm11181), *Tweedie's Formula and Selection Bias*; [Robbins 1992](https://doi.org/10.1007/978-1-4612-0919-5_26), *An Empirical Bayes Approach to Statistics*; [Bakry & Émery 1985](https://doi.org/10.1007/bfb0075847), *Diffusions hypercontractives*; [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Mehler Integration-by-Parts Higher-Derivative $L^2$ Regularity

`PaperLib.Probability.Diffusion.OrnsteinUhlenbeckSmoothing.MehlerRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/OrnsteinUhlenbeckSmoothing/MehlerRegularity.lean) · 8 public theorems · 5 definitions · 1,487 lines

This module proves $C^\infty$ smoothing, exact multivariate Mehler integration-by-parts formulas, and dimension-free higher-derivative $L^2(\gamma)$ regularity bounds for the multivariate Ornstein--Uhlenbeck (Mehler) semigroup `ProbabilityTheory.stdGaussianMehler` on a finite-dimensional real inner product space `E` equipped with its standard Gaussian probability measure `stdGaussian E`: $$P_t g(x) = \int_E g\bigl(e^{-t} x + \sigma(t)\,z\bigr)\,\mathrm{d}\gamma(z), \qquad \sigma(t) = \sqrt{1 - e^{-2t}}.$$

**Main results**

- `PaperLib.ProbabilityTheory.contDiff_stdGaussianMehler`: for $t > 0$ and $g \in L^2(\gamma)$, $P_t g \in C^\infty(E)$.
- `PaperLib.ProbabilityTheory.iteratedFDeriv_stdGaussianMehler_eq_hermiteProd`: exact multivariate Mehler integration-by-parts formula expressing $D^m(P_t g)(x)(b_{r(0)}, \dots, b_{r(m-1)})$ in terms of multivariate probabilists' Hermite products `ProbabilityTheory.hermiteProd`.
- `PaperLib.ProbabilityTheory.iteratedFDeriv_stdGaussianMehler_succ_eq_fderiv_hermiteProd`: order $k + 1$ variant for $f \in C^1(E)$ with $f \in L^2(\gamma)$ and $\|Df\| \in L^2(\gamma)$, shifting one derivative onto $Df$ and the remaining $k$ derivatives onto `hermiteProd`.
- `PaperLib.ProbabilityTheory.sum_iteratedFDeriv_stdGaussianMehler_sq_le` and `PaperLib.ProbabilityTheory.norm_iteratedFDeriv_stdGaussianMehler_sq_le`: pointwise Hilbert--Schmidt and operator-norm squared bounds on $D^{k+1}(P_t f)(x)$.
- `PaperLib.ProbabilityTheory.integral_norm_iteratedFDeriv_stdGaussianMehler_sq_le` and `PaperLib.ProbabilityTheory.eLpNorm_norm_iteratedFDeriv_stdGaussianMehler_le`: dimension-free $L^2(\gamma)$ higher-derivative regularity estimates for $D^{k+1}(P_t f)$.
- `PaperLib.ProbabilityTheory.integral_norm_iteratedFDeriv_stdGaussianMehler_sq_le_zero_deriv`: zero-derivative $L^2(\gamma)$ smoothing bound for $D^k(P_t g)$ when $g \in L^2(\gamma)$.

**Literature-linked results**

- *theorem, exact match* — C^infty smoothing and multivariate Hermite integration-by-parts derivative formulas for the Ornstein--Uhlenbeck (Mehler) semigroup on L^2(γ) and C^1 ∩ H^1(γ). (3 declarations; Bakry & Émery 1985; Bogachev 1998)
- *theorem, exact match* — Pointwise Hilbert--Schmidt, operator-norm, and dimension-free L^2(γ) higher-derivative regularity bounds for the multivariate Ornstein--Uhlenbeck semigroup via Bessel's inequality in the Hermite basis. (5 declarations; Ledoux, Nourdin & Peccati 2015; Bonis 2020)

**Sources**: [Bakry & Émery 1985](https://doi.org/10.1007/bfb0075847), *Diffusions hypercontractives*; [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Ledoux, Nourdin & Peccati 2015](https://doi.org/10.1007/s00039-015-0312-0), *Stein's method, logarithmic Sobolev and transport inequalities*; [Bonis 2020](https://doi.org/10.1007/s00440-020-00989-4), *Stein's method for normal approximation in Wasserstein distances with application to the multivariate central limit theorem*; [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*


### Multivariate Ornstein--Uhlenbeck (Mehler) Semigroup and Generator

`PaperLib.Probability.Diffusion.OrnsteinUhlenbeckSmoothing.MehlerSemigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/OrnsteinUhlenbeckSmoothing/MehlerSemigroup.lean) · 35 public theorems · 2 definitions · 1,422 lines

Flags: 2 formalization caveats

This module develops the analytical and probabilistic properties of the multivariate Ornstein--Uhlenbeck (Mehler) semigroup `ProbabilityTheory.stdGaussianMehler` on a finite-dimensional real inner product space `E` equipped with its standard Gaussian probability measure `stdGaussian E`: $$P_t f(x) = \int_E f\bigl(e^{-t} x + \sigma(t)\,y\bigr)\,\mathrm{d}\gamma(y), \qquad \sigma(t) = \sqrt{1 - e^{-2t}}.$$

**Main definitions**

- `PaperLib.ProbabilityTheory.ouSigma`: the Ornstein--Uhlenbeck noise scale $\sigma(t) = \sqrt{1 - e^{-2t}}$.
- `PaperLib.ProbabilityTheory.ouGenerator`: the Ornstein--Uhlenbeck generator $\mathcal{L}_{\mathrm{OU}} f(x) = \Delta f(x) - \langle x, \nabla f(x) \rangle$.

**Main results**

- `PaperLib.ProbabilityTheory.stdGaussianMehler_smul`, `PaperLib.ProbabilityTheory.stdGaussianMehler_sub`, `PaperLib.ProbabilityTheory.stdGaussianMehler_mono`, `PaperLib.ProbabilityTheory.abs_stdGaussianMehler_le`, `PaperLib.ProbabilityTheory.lipschitzWith_stdGaussianMehler`, `PaperLib.ProbabilityTheory.continuous_stdGaussianMehler_of_polyGrowth`, `PaperLib.ProbabilityTheory.continuous_stdGaussianMehler_of_bounded`, `PaperLib.ProbabilityTheory.integral_ouLaw_ouSigma_eq_integral_stdGaussianMehler`: algebraic, monotonicity, Lipschitz contraction, continuity, and forward-channel duality properties.
- `PaperLib.ProbabilityTheory.integral_stdGaussianMehler_eq`, `PaperLib.ProbabilityTheory.stdGaussianMehler_add`, `PaperLib.ProbabilityTheory.stdGaussianMehler_add_of_polyGrowth`, `PaperLib.ProbabilityTheory.integral_mul_stdGaussianMehler_comm`, `PaperLib.ProbabilityTheory.integral_mul_stdGaussianMehler_comm_of_bounded`, `PaperLib.ProbabilityTheory.memLp_stdGaussianMehler`, `PaperLib.ProbabilityTheory.integral_stdGaussianMehler_sq_le`: Gaussian invariance, semigroup composition law, $L^2(\gamma)$ symmetry, and $L^2(\gamma)$ contraction.
- `PaperLib.ProbabilityTheory.hasFDerivAt_stdGaussianMehler`, `PaperLib.ProbabilityTheory.fderiv_stdGaussianMehler`, `PaperLib.ProbabilityTheory.hasGradientAt_stdGaussianMehler_of_polyGrowth`, `PaperLib.ProbabilityTheory.gradient_stdGaussianMehler_of_polyGrowth`, `PaperLib.ProbabilityTheory.hasDerivAt_stdGaussianMehler`, `PaperLib.ProbabilityTheory.hasDerivAt_stdGaussianMehler_eq_ouGenerator`: spatial derivative commutation and the forward/backward Kolmogorov differential equations.

**Literature-linked results**

- *theorem, exact match* — Proves algebraic, Lipschitz, continuity, duality, Gaussian invariance, semigroup composition, L^2(γ) symmetry and contraction, derivative commutation, and forward/backward Kolmogorov equations for the multivariate Ornstein-Uhlenbeck semigroup. (35 declarations; Bakry & Émery 1985; Nelson 1973)

**Sources**: [Bakry & Émery 1985](https://doi.org/10.1007/bfb0075847), *Diffusions hypercontractives*; [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Nelson 1973](https://doi.org/10.1016/0022-1236(73)90025-6), *The free Markoff field*; [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*


### Reverse Kernel Fourth-Moment Control and Second-Order Witnesses

`PaperLib.Probability.Diffusion.OrnsteinUhlenbeckSmoothing.ReverseMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/OrnsteinUhlenbeckSmoothing/ReverseMoments.lean) · 16 public theorems · 0 definitions · 915 lines

This module establishes uniform fourth-moment bounds for the reverse Ornstein--Uhlenbeck (OU) Markov kernel `PaperLib.ProbabilityTheory.ouReverseKernel (ouLaw P σ₀) σ u` under strong posterior log-concavity, together with exact second-order Tweedie witnesses on `stdGaussian E` and `Measure.dirac (0 : ℝ)`:

- `PaperLib.ProbabilityTheory.integral_exp_neg_mul_norm_sq_sub`, `PaperLib.ProbabilityTheory.integral_norm_sub_pow_four_mul_exp_neg_mul_norm_sq`: scaled isotropic Gaussian normalizing and fourth-moment integrals.
- `PaperLib.ProbabilityTheory.integral_norm_sub_pow_four_ouReverseKernel_le`: uniform fourth-moment bound around the MAP/tilt minimizer $x^\star$ when $\|\nabla^2 \log q_P(y, \sigma_0)\| \le L &lt; (1
- \sigma^2) / \sigma^2$.
- `PaperLib.ProbabilityTheory.integral_integral_norm_sub_pow_four_ouReverseKernel_le` and `PaperLib.ProbabilityTheory.integral_norm_sub_mean_pow_four_ouReverseKernel_le`: centering-free pairwise and posterior-mean fourth-moment bounds with explicit factor $16$.
- `PaperLib.ProbabilityTheory.integral_integral_norm_sub_pow_four_ouReverseKernel_le_of_le` and `PaperLib.ProbabilityTheory.integral_integral_norm_sub_pow_four_ouReverseKernel_le_sigma_pow_four`: small-noise $O(\sigma^4)$ fourth-moment estimates when $2 L \sigma^2 \le (1 - \sigma^2)/2$ and $\sigma^2 \le 1/2$.
- `PaperLib.ProbabilityTheory.secondOrderTweedie_norm_sq_stdGaussian`, `PaperLib.ProbabilityTheory.secondOrderTweedie_stdGaussian_norm_sq`, `PaperLib.ProbabilityTheory.ouScore_ouLaw_stdGaussian`, `PaperLib.ProbabilityTheory.ouSmoothedPDF_dirac_zero`, `PaperLib.ProbabilityTheory.ouScore_dirac_zero`, `PaperLib.ProbabilityTheory.ouLogHessian_dirac_zero`, `PaperLib.ProbabilityTheory.secondOrderTweedie_dirac_zero`, `PaperLib.ProbabilityTheory.ouResidual_dirac_zero`, `PaperLib.ProbabilityTheory.secondOrderTweedie_norm_sq_dirac_zero`: exact second-order Tweedie verifications on `stdGaussian E` and `Measure.dirac (0 : ℝ)`.

**Main declarations**

- `PaperLib.ProbabilityTheory.integral_exp_neg_mul_norm_sq_sub`, `PaperLib.ProbabilityTheory.integral_norm_sub_pow_four_mul_exp_neg_mul_norm_sq`.
- `PaperLib.ProbabilityTheory.integral_norm_sub_pow_four_ouReverseKernel_le`, `PaperLib.ProbabilityTheory.integral_integral_norm_sub_pow_four_ouReverseKernel_le`, `PaperLib.ProbabilityTheory.integral_norm_sub_mean_pow_four_ouReverseKernel_le`, `PaperLib.ProbabilityTheory.integral_integral_norm_sub_pow_four_ouReverseKernel_le_of_le`, `PaperLib.ProbabilityTheory.integral_integral_norm_sub_pow_four_ouReverseKernel_le_sigma_pow_four`.
- `PaperLib.ProbabilityTheory.secondOrderTweedie_norm_sq_stdGaussian`, `PaperLib.ProbabilityTheory.secondOrderTweedie_stdGaussian_norm_sq`, `PaperLib.ProbabilityTheory.secondOrderTweedie_dirac_zero`, `PaperLib.ProbabilityTheory.secondOrderTweedie_norm_sq_dirac_zero`.

**Sources**: [Efron 2011](https://doi.org/10.1198/jasa.2011.tm11181), *Tweedie's Formula and Selection Bias*; [Bakry & Émery 1985](https://doi.org/10.1007/bfb0075847), *Diffusions hypercontractives*; [Bobkov & Ledoux 1998](https://doi.org/10.1006/jfan.1997.3187), *On Modified Logarithmic Sobolev Inequalities for Bernoulli and Poisson Measures*; [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*


### Second-Order Multivariate Tweedie Identity and OU Log-Hessian

`PaperLib.Probability.Diffusion.OrnsteinUhlenbeckSmoothing.SecondOrderTweedie` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/OrnsteinUhlenbeckSmoothing/SecondOrderTweedie.lean) · 37 public theorems · 3 definitions · 840 lines

This module extends `PaperLib.Probability.Diffusion.OrnsteinUhlenbeckSmoothing.Tweedie` with the second-order differential calculus of Ornstein--Uhlenbeck (OU) smoothed densities and the second-order multivariate Tweedie covariance identities:

- `PaperLib.ProbabilityTheory.ouScore` and `PaperLib.ProbabilityTheory.ouLogHessian`: the OU score vector field $s_P(u, \sigma) = \nabla_u \log q_P(u, \sigma)$ and its Fr\'echet derivative (log-Hessian) $\nabla_u^2 \log q_P(u, \sigma)$.
- `PaperLib.ProbabilityTheory.ouResidual`: the centered reverse residual $(u - \sqrt{1 - \sigma^2}\,x) + \sigma^2 s_P(u, \sigma)$, which has conditional mean zero under `ouReverseKernel P σ u` for $0 < \sigma \le 1$.
- `PaperLib.ProbabilityTheory.hasFDerivAt_gradient_ouSmoothedPDF`, `PaperLib.ProbabilityTheory.hasFDerivAt_ouScore`, `PaperLib.ProbabilityTheory.isSymmetric_ouLogHessian`, `PaperLib.ProbabilityTheory.continuous_ouScore`, `PaperLib.ProbabilityTheory.continuous_ouLogHessian`: second-order differentiation under the integral sign for any finite Borel measure $P$ and $\sigma > 0$, requiring no moment assumptions on $P$.
- `PaperLib.ProbabilityTheory.secondOrderTweedie_uncentered_quadratic`, `PaperLib.ProbabilityTheory.secondOrderTweedie_quadratic`, `PaperLib.ProbabilityTheory.secondOrderTweedie_norm_sq`, `PaperLib.ProbabilityTheory.secondOrderTweedie_uncentered_norm_sq`, `PaperLib.ProbabilityTheory.secondOrderTweedie_clm`, `PaperLib.ProbabilityTheory.secondOrderTweedie_inner_sq_le`, `PaperLib.ProbabilityTheory.secondOrderTweedie_norm_sq_le`: the second-order multivariate Tweedie identities and conditional covariance bounds under `ouReverseKernel P σ u`.

**Main declarations**

- `PaperLib.ProbabilityTheory.ouScore`, `PaperLib.ProbabilityTheory.ouLogHessian`, `PaperLib.ProbabilityTheory.ouResidual`.
- `PaperLib.ProbabilityTheory.hasFDerivAt_gradient_ouSmoothedPDF`, `PaperLib.ProbabilityTheory.hasFDerivAt_ouScore`, `PaperLib.ProbabilityTheory.isSymmetric_ouLogHessian`.
- `PaperLib.ProbabilityTheory.integral_ouResidual_eq_zero`, `PaperLib.ProbabilityTheory.secondOrderTweedie_uncentered_quadratic`, `PaperLib.ProbabilityTheory.secondOrderTweedie_quadratic`, `PaperLib.ProbabilityTheory.secondOrderTweedie_norm_sq`, `PaperLib.ProbabilityTheory.secondOrderTweedie_clm`, `PaperLib.ProbabilityTheory.secondOrderTweedie_norm_sq_le`.

**Sources**: [Efron 2011](https://doi.org/10.1198/jasa.2011.tm11181), *Tweedie's Formula and Selection Bias*; [Robbins 1992](https://doi.org/10.1007/978-1-4612-0919-5_26), *An Empirical Bayes Approach to Statistics*; [Bakry & Émery 1985](https://doi.org/10.1007/bfb0075847), *Diffusions hypercontractives*; [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Ornstein--Uhlenbeck Channel Semigroup and Score Propagation

`PaperLib.Probability.Diffusion.OrnsteinUhlenbeckSmoothing.SemigroupPropagation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/OrnsteinUhlenbeckSmoothing/SemigroupPropagation.lean) · 9 public theorems · 0 definitions · 478 lines

This module establishes the semigroup composition law for forward Ornstein--Uhlenbeck (OU) channels and proves the score-propagation identity relating the score of a doubly smoothed measure to the conditional expectation of the intermediate score under the reverse Markov kernel:

- `PaperLib.ProbabilityTheory.ouLaw_ouLaw`, `PaperLib.ProbabilityTheory.ouSmoothedPDF_comp`, `PaperLib.ProbabilityTheory.ouScore_comp`: semigroup composition of OU marginal laws, smoothed densities, and score vector fields under noise scales $\sigma_1, \sigma_2$.
- `PaperLib.ProbabilityTheory.integral_gradient_eq_zero_of_integrable`: multivariate divergence theorem $\int_E \nabla f(x)\,\mathrm{d}x = 0$ for integrable differentiable scalar functions with integrable gradient.
- `PaperLib.ProbabilityTheory.integrable_gradient_ouSmoothedPDF` and `PaperLib.ProbabilityTheory.hasGradientAt_ouKernelPDF_right`: global $L^1$ integrability of $\nabla q_P(\cdot, \sigma)$ and differentiation of $\kappa_\sigma(u, x)$ in the source variable $x$.
- `PaperLib.ProbabilityTheory.integrable_ouScore_ouReverseKernel`, `PaperLib.ProbabilityTheory.ouScore_comp_eq_integral_ouScore`, `PaperLib.ProbabilityTheory.ouScore_eq_integral_ouScore_comp`: reverse-kernel integrability of the intermediate score and the score-propagation identity $\sqrt{1 - \sigma_2^2}\,s_{P_{\sigma_1}}(u, \sigma_2) = \int_E s_P(x, \sigma_1)\,\mathrm{d}R_{P_{\sigma_1}, \sigma_2}(u)(x)$.

**Main declarations**

- `PaperLib.ProbabilityTheory.ouLaw_ouLaw`, `PaperLib.ProbabilityTheory.ouSmoothedPDF_comp`, `PaperLib.ProbabilityTheory.ouScore_comp`.
- `PaperLib.ProbabilityTheory.integral_gradient_eq_zero_of_integrable`, `PaperLib.ProbabilityTheory.integrable_gradient_ouSmoothedPDF`, `PaperLib.ProbabilityTheory.hasGradientAt_ouKernelPDF_right`.
- `PaperLib.ProbabilityTheory.integrable_ouScore_ouReverseKernel`, `PaperLib.ProbabilityTheory.ouScore_comp_eq_integral_ouScore`, `PaperLib.ProbabilityTheory.ouScore_eq_integral_ouScore_comp`.

**Sources**: [Bakry & Émery 1985](https://doi.org/10.1007/bfb0075847), *Diffusions hypercontractives*; [Efron 2011](https://doi.org/10.1198/jasa.2011.tm11181), *Tweedie's Formula and Selection Bias*; [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Exponential-Quadratic-Linear Tilts and Moment Integrability

`PaperLib.Probability.Diffusion.OrnsteinUhlenbeckSmoothing.TiltMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/OrnsteinUhlenbeckSmoothing/TiltMoments.lean) · 25 public theorems · 3 definitions · 336 lines

This module develops multivariate exponential-quadratic-linear tilts of Borel measures on real inner product spaces $E$, governed by potentials $\psi_{v, s}(x) = \langle v, x \rangle - \frac{s}{2}\|x\|^2$ for $v \in E$ and $s \in \mathbb{R}$. It proves uniform moment control and integrability when $s > 0$, Lebesgue density formulas under `withDensity`, composition closure `(P_{v₁, s₁})_{v₂, s₂} = P_{v₁ + v₂, s₁ + s₂}`, and normalization/expectation identities.

**Main declarations**

- `PaperLib.ProbabilityTheory.expQuadLinearWeight`: potential $x \mapsto \langle v, x \rangle - \frac{s}{2}\|x\|^2$.
- `PaperLib.ProbabilityTheory.expQuadPartition`: normalizing integral $\int_E \exp(\langle v, x \rangle - \frac{s}{2}\|x\|^2)\,\mathrm{d}P(x)$.
- `PaperLib.ProbabilityTheory.expQuadLinearTilt`: normalized measure `P.tilted (expQuadLinearWeight v s)`.
- `PaperLib.ProbabilityTheory.integrable_norm_pow_mul_expQuadLinearWeight`: for any finite Borel measure $P$ and $s > 0$, $x \mapsto \|x\|^k \exp(\psi_{v, s}(x))$ is uniformly bounded and $P$-integrable for every $k \in \mathbb{N}$.
- `PaperLib.ProbabilityTheory.isProbabilityMeasure_expQuadLinearTilt`, `PaperLib.ProbabilityTheory.integrable_norm_pow_expQuadLinearTilt`, `PaperLib.ProbabilityTheory.integrable_id_expQuadLinearTilt`: probability normalization and all-order norm and identity integrability under $P_{v, s}$ for $s > 0$.
- `PaperLib.ProbabilityTheory.expQuadLinearTilt_withDensity_ofReal`, `PaperLib.ProbabilityTheory.integral_expQuadLinearTilt_withDensity_ofReal`: Lebesgue density representation for $P = \mu.\mathrm{withDensity}(\mathrm{ENNReal.ofReal} \circ p)$.
- `PaperLib.ProbabilityTheory.expQuadLinearTilt_tilted_eq`, `PaperLib.ProbabilityTheory.expQuadLinearTilt_tilted_eq_of_pos`: tilt semigroup closure.

**Sources**: [Bobkov & Ledoux 1998](https://doi.org/10.1006/jfan.1997.3187), *On Modified Logarithmic Sobolev Inequalities for Bernoulli and Poisson Measures*; [Efron 2011](https://doi.org/10.1198/jasa.2011.tm11181), *Tweedie's Formula and Selection Bias*; [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*


### Smoothed-Measure Transport Perturbation along the Ornstein--Uhlenbeck Flow

`PaperLib.Probability.Diffusion.OrnsteinUhlenbeckSmoothing.TransportPerturbation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/OrnsteinUhlenbeckSmoothing/TransportPerturbation.lean) · 17 public theorems · 3 definitions · 1,416 lines

Flags: 2 formalization caveats

This module develops quantitative quadratic Wasserstein (`W₂`) contraction, smoothing perturbation, continuity-equation, Benamou--Brenier action, and relative-entropy bounds along the forward Ornstein--Uhlenbeck (OU) measure flow `ouFlowLaw P t = ouLaw P (ouSigma t)` on a finite-dimensional real inner product space `E`, proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.ProbabilityTheory.ouFlowLaw`: the time-parametrized forward Ornstein--Uhlenbeck measure flow `P ↦ ouLaw P (ouSigma t)`.
- `PaperLib.ProbabilityTheory.ouFlowVelocity`: the OU probability-flow velocity field `v_t(u) = -(u + ouScore P (ouSigma t) u)`.

**Main results**

- `PaperLib.ProbabilityTheory.ouFlowLaw_zero`, `PaperLib.ProbabilityTheory.ouFlowLaw_stdGaussian`, `PaperLib.ProbabilityTheory.ouFlowLaw_add`: initial value, Gaussian invariance, and semigroup composition of `ouFlowLaw`.
- `PaperLib.ProbabilityTheory.wassersteinEDist_two_ouFlowLaw_le`, `PaperLib.ProbabilityTheory.wassersteinEDist_two_ouFlowLaw_stdGaussian_le`: synchronous-coupling exponential `W₂` contraction `W₂(P_t, Q_t) ≤ e^{-t} W₂(P, Q)`.
- `PaperLib.ProbabilityTheory.wassersteinEDist_two_sq_self_ouFlowLaw_le`, `PaperLib.ProbabilityTheory.wassersteinEDist_two_sq_self_ouFlowLaw_le_of_isotropic`, `PaperLib.ProbabilityTheory.wassersteinEDist_two_sq_ouFlowLaw_sub_le`, `PaperLib.ProbabilityTheory.wassersteinEDist_two_le_ouFlowLaw_add`: quantitative smoothing perturbation bounds between `P`, `P_s`, and `P_t`, and the smoothed triangle inequality.
- `PaperLib.ProbabilityTheory.integral_norm_sq_ouFlowVelocity_le`: Tweedie--Jensen `L²(P_t)` score velocity bound.
- `PaperLib.ProbabilityTheory.isContinuityEquation_ouFlowLaw`, `PaperLib.ProbabilityTheory.wassersteinEDist_two_sq_ouFlowLaw_le_benamouBrenierAction`, `PaperLib.ProbabilityTheory.wassersteinEDist_two_ouFlowLaw_le_integral_eLpNorm`: the OU Fokker--Planck continuity equation and resulting Benamou--Brenier and reparametrized `L²`-speed `W₂` estimates.
- `PaperLib.ProbabilityTheory.klDiv_ouFlowLaw_stdGaussian_le`, `PaperLib.ProbabilityTheory.wassersteinEDist_two_sq_ouFlowLaw_stdGaussian_le_klDiv`: finite-KL upper bound and Talagrand / Otto--Villani quadratic transportation--entropy bound along the OU flow.

**Literature-linked results**

- *theorem, exact match* — Establishes initial-value, Gaussian-invariance, and semigroup properties of the OU flow together with synchronous-coupling W₂ contraction and smoothing perturbation inequalities. (11 declarations; Villani 2008; Bakry & Émery 1985)
- *theorem, exact match* — Proves the Tweedie-Jensen L² score velocity bound, the distributional OU Fokker-Planck continuity equation, and the resulting Benamou-Brenier and reparametrized L²-speed W₂ estimates. (4 declarations; Benamou & Brenier 2000; Ambrosio, Gigli & Savaré 2008)
- *theorem, exact match* — Establishes the explicit finite relative-entropy upper bound and Talagrand / Otto-Villani quadratic transportation-entropy inequality along the forward Ornstein-Uhlenbeck flow. (2 declarations; Otto & Villani 2000; Villani 2008)

**Sources**: [Bakry & Émery 1985](https://doi.org/10.1007/bfb0075847), *Diffusions hypercontractives*; [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*; [Benamou & Brenier 2000](https://doi.org/10.1007/s002110050002), *A computational fluid mechanics solution to the Monge-Kantorovich mass transfer problem*; [Ambrosio, Gigli & Savaré 2008](https://doi.org/10.1007/978-3-7643-8722-8), *Gradient Flows*; [Otto & Villani 2000](https://doi.org/10.1006/jfan.1999.3557), *Generalization of an Inequality by Talagrand and Links with the Logarithmic Sobolev Inequality*


### Multivariate Tweedie Formula and Gaussian Smoothing Witness

`PaperLib.Probability.Diffusion.OrnsteinUhlenbeckSmoothing.Tweedie` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/OrnsteinUhlenbeckSmoothing/Tweedie.lean) · 13 public theorems · 0 definitions · 393 lines

This module proves differentiability under the integral sign for the Ornstein--Uhlenbeck smoothed density `PaperLib.ProbabilityTheory.ouSmoothedPDF` and derives the multivariate Tweedie score identity expressing `∇ (fun y ↦ Real.log (ouSmoothedPDF P σ y)) u` in terms of the reverse kernel `PaperLib.ProbabilityTheory.ouReverseKernel P σ u` and `condDistrib`. It also provides exact verification on `stdGaussian E` and a Cauchy sharpness witness for the quadratic tilt parameter `s > 0`.

**Main declarations**

- `PaperLib.ProbabilityTheory.hasGradientAt_ouKernelPDF_left`, `PaperLib.ProbabilityTheory.norm_ouKernelPDF_gradient_le`: pointwise spatial gradient of `ouKernelPDF` and its uniform global bound.
- `PaperLib.ProbabilityTheory.hasGradientAt_ouSmoothedPDF`, `PaperLib.ProbabilityTheory.hasGradientAt_log_ouSmoothedPDF`: Fréchet differentiability and gradient of `ouSmoothedPDF P σ` and `log ∘ ouSmoothedPDF P σ` for every finite Borel measure `P` and `σ > 0`.
- `PaperLib.ProbabilityTheory.gradient_log_ouSmoothedPDF_sigma_one`: exact score `-u` at `σ = 1`.
- `PaperLib.ProbabilityTheory.gradient_log_ouSmoothedPDF_eq_ouReverseKernel`, `PaperLib.ProbabilityTheory.gradient_log_ouSmoothedPDF_eq_condDistrib`: multivariate Tweedie formula relating the score to the conditional expectation under `ouReverseKernel` and `condDistrib`.
- `PaperLib.ProbabilityTheory.ouLaw_stdGaussian`, `PaperLib.ProbabilityTheory.ouSmoothedPDF_stdGaussian`, `PaperLib.ProbabilityTheory.gradient_log_ouSmoothedPDF_stdGaussian`, `PaperLib.ProbabilityTheory.integral_id_ouReverseKernel_stdGaussian`: standard Gaussian fixed-point identities.
- `PaperLib.ProbabilityTheory.integrable_id_expQuadLinearTilt_cauchy`, `PaperLib.ProbabilityTheory.not_integrable_id_expQuadLinearTilt_cauchy_zero`: sharpness of `s > 0` for moment existence on `cauchyMeasure`.

**Sources**: [Efron 2011](https://doi.org/10.1198/jasa.2011.tm11181), *Tweedie's Formula and Selection Bias*; [Robbins 1992](https://doi.org/10.1007/978-1-4612-0919-5_26), *An Empirical Bayes Approach to Statistics*; [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Overdamped Langevin SDEs, Synchronous Coupling, and Moment Bounds

`PaperLib.Probability.Diffusion.OverdampedLangevin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/OverdampedLangevin.lean) · 40 public theorems · 9 definitions · 1,391 lines

Flags: 1 formalization caveat

This module develops the pathwise theory of multi-dimensional overdamped Langevin stochastic differential equations on $\mathbb{R}^d$, quantitative Grönwall and synchronous-coupling contraction bounds, uniform second-moment estimates, and Markov transition kernels under standard Lean axioms:

1. **Multi-dimensional Wiener path and Wiener measure on $[0, 1]$** (`ProbabilityTheory.euclideanWienerMeasure`, `ProbabilityTheory.euclideanWienerPath`, `ProbabilityTheory.integral_norm_sq_euclideanWienerPath_sub_zero`, `ProbabilityTheory.integral_norm_pow_four_euclideanWienerPath_sub_zero_le`): product Wiener law on `Fin d → C(unitInterval, ℝ)`, continuous Euclidean Brownian trajectories, and second- and fourth-moment bounds for increments.
2. **Pathwise overdamped Langevin integral equation and Picard well-posedness** (`ProbabilityTheory.SolvesOverdampedLangevin`, `ProbabilityTheory.overdampedLangevinPath`, `ProbabilityTheory.solvesOverdampedLangevin_overdampedLangevinPath`, `ProbabilityTheory.eq_overdampedLangevinPath_of_solvesOverdampedLangevin`, `ProbabilityTheory.existsUnique_solvesOverdampedLangevin`, `ProbabilityTheory.continuous_overdampedLangevinPath`): global existence, pathwise uniqueness, and continuous dependence on initial state and driving trajectory under globally Lipschitz drift.
3. **Synchronous-coupling contraction, drift perturbation, and $L^2$ moment bounds** (`ProbabilityTheory.norm_overdampedLangevinPath_sub_le_of_strongMonotone`, `ProbabilityTheory.norm_overdampedLangevinPath_le`, `ProbabilityTheory.norm_overdampedLangevinPath_drift_sub_le`, `ProbabilityTheory.integral_norm_sq_overdampedLangevinPath_le`): exponential pathwise contraction under strong monotonicity of $\nabla U$, drift comparison bounds, and uniform second-moment bounds under Wiener measure.
4. **Overdamped Langevin Markov transition kernel** (`ProbabilityTheory.overdampedLangevinStep`, `ProbabilityTheory.overdampedLangevinKernel`, `ProbabilityTheory.overdampedLangevinKernel_apply`, `ProbabilityTheory.overdampedLangevinKernel_zero_vol`, `ProbabilityTheory.exists_nontrivial_overdampedLangevin_contraction_witness`): unit-time transition kernel, zero-volatility Dirac collapse, and non-trivial contraction witness.

**Main declarations**

- `ProbabilityTheory.euclideanWienerMeasure`, `ProbabilityTheory.euclideanWienerPath`, `ProbabilityTheory.integral_norm_sq_euclideanWienerPath_sub_zero`, `ProbabilityTheory.integral_norm_pow_four_euclideanWienerPath_sub_zero_le`.
- `ProbabilityTheory.SolvesOverdampedLangevin`, `ProbabilityTheory.overdampedLangevinPath`, `ProbabilityTheory.existsUnique_solvesOverdampedLangevin`, `ProbabilityTheory.continuous_overdampedLangevinPath`.
- `ProbabilityTheory.norm_overdampedLangevinPath_sub_le_of_strongMonotone`, `ProbabilityTheory.norm_overdampedLangevinPath_drift_sub_le`, `ProbabilityTheory.integral_norm_sq_overdampedLangevinPath_le`.
- `ProbabilityTheory.overdampedLangevinStep`, `ProbabilityTheory.overdampedLangevinKernel`, `ProbabilityTheory.overdampedLangevinKernel_apply`, `ProbabilityTheory.overdampedLangevinKernel_zero_vol`, `ProbabilityTheory.exists_nontrivial_overdampedLangevin_contraction_witness`.

**Sources**: [Pavliotis 2014](https://doi.org/10.1007/978-1-4939-1323-7), *Stochastic Processes and Applications*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Roberts & Tweedie 1996](https://doi.org/10.2307/3318418), *Exponential Convergence of Langevin Distributions and Their Discrete Approximations*; [Durmus & Moulines 2017](https://doi.org/10.1214/16-aap1238), *Nonasymptotic convergence analysis for the unadjusted Langevin algorithm*; [Eberle, Guillin & Zimmer 2019](https://doi.org/10.1214/18-aop1299), *Couplings and quantitative contraction rates for Langevin dynamics*


### Stationary Gibbs Invariance for Overdamped Langevin Diffusions

`PaperLib.Probability.Diffusion.OverdampedLangevinInvariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/OverdampedLangevinInvariance.lean) · 6 public theorems · 0 definitions · 619 lines

This module proves the classical stationarity (invariance) theorem for the overdamped Langevin stochastic differential equation $$Y_t = Y_0 - \int_0^t \nabla f(Y_s)\,ds + \sqrt{2}\,B_t$$ on $\mathbb{R}^d$ driven by a standard $d$-dimensional Brownian motion $B$ with an $L$-smooth, $\mu$-strongly convex potential $f : \mathbb{R}^d \to \mathbb{R}$ ($\mu > 0$, $L \ge 0$), together with its gradient second-moment corollary and base-case and sharpness theorems under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `ProbabilityTheory.hasLaw_pathwiseFlow_gibbsMeasure`: theorem asserting that if $Y_0$ is distributed according to `MeasureTheory.gibbsMeasure volume 1 f` and is independent of a standard Brownian motion `B`, then the pathwise solution `pathwiseFlow (fun x ↦ -gradient f x) (fun s ↦ √2 • B s ω) (Y₀ ω) t` has law `MeasureTheory.gibbsMeasure volume 1 f` for all $t \ge 0$ (proved by reducing $t > 0$ via diffusive space-time rescaling $z \mapsto \sqrt{t}\,z$, $s \mapsto t u$ to unit-time Gibbs stationarity `invariant_overdampedLangevinKernel_gibbsMeasure`).
- `ProbabilityTheory.integral_norm_gradient_sq_pathwiseFlow_le`: gradient second-moment bound $\mathbb{E}\|\nabla f(Y_t)\|^2 \le L d$ for all $t \ge 0$.
- Base-case and sharpness theorems:
- `ProbabilityTheory.hasLaw_pathwiseFlow_gibbsMeasure_zero`: base case $t = 0$.
- `ProbabilityTheory.hasLaw_pathwiseFlow_gibbsMeasure_fin_zero`: base case $d = 0$.
- `ProbabilityTheory.not_isProbabilityMeasure_gibbsMeasure_zero`: sharpness of $\mu > 0$ strong convexity ($f = 0$ fails to define a Gibbs probability measure in dimension $d \ge 1$).
- `ProbabilityTheory.not_hasLaw_pathwiseFlow_zeroNoise_stdGaussian`: sharpness of the Brownian driving noise (for $f(x) = \frac{1}{2}\|x\|^2$ in dimension $d \ge 1$ with zero noise, the deterministic flow $Y_t = e^{-t} Y_0$ does not preserve `stdGaussian` for $t > 0$).

**Sources**: [Bogachev, Krylov, Röckner & Shaposhnikov 2015](https://doi.org/10.1090/surv/207), *Fokker–Planck–Kolmogorov Equations*; [Pavliotis 2014](https://doi.org/10.1007/978-1-4939-1323-7), *Stochastic Processes and Applications*; [Roberts & Tweedie 1996](https://doi.org/10.2307/3318418), *Exponential Convergence of Langevin Distributions and Their Discrete Approximations*; [Bakry & Émery 1985](https://doi.org/10.1007/bfb0075847), *Diffusions hypercontractives*


### Overdamped Langevin SDE: Generators, Adjoints, Coupled Operators, and Envelope Bounds

`PaperLib.Probability.Diffusion.OverdampedLangevinSDE` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/OverdampedLangevinSDE.lean) · 74 public theorems · 14 definitions · 1,330 lines

This module develops foundational operators, structural regularity and contractivity conditions, global strong well-posedness, discrete-time drift envelope bounds, and multidimensional Ornstein–Uhlenbeck theory for overdamped Langevin diffusions on `EuclideanSpace ℝ (Fin d)` under standard Lean axioms:

1. **Differential, adjoint, and coupled generators**:
- Overdamped Langevin generator `PaperLib.ProbabilityTheory.overdampedGenerator` ($\mathcal{L}_b^\beta f = \langle b, \nabla f \rangle + \beta^{-1} \Delta f$), directional derivative operator `PaperLib.ProbabilityTheory.directionalDerivOp` ($\widetilde{\mathcal{L}}_F f = \langle F, \nabla f \rangle$), drift perturbation decompositions (`PaperLib.ProbabilityTheory.overdampedGenerator_add_drift`, `PaperLib.ProbabilityTheory.overdampedGenerator_add_smul`), and linearity lemmas;
- Formal $L^2(\rho_0)$ adjoints `PaperLib.ProbabilityTheory.densityDirectionalAdjoint`, `PaperLib.ProbabilityTheory.overdampedDensityAdjointGenerator`, and symmetry in the reversible regime $b = \beta^{-1} \nabla \log \rho_0$ (`PaperLib.ProbabilityTheory.overdampedDensityAdjointGenerator_eq_self_of_reversible`);
- Synchronous coupled generator `PaperLib.ProbabilityTheory.overdampedCoupledGenerator` for two drifts $(b_1, b_2)$ on `EuclideanSpace ℝ (Fin d) × EuclideanSpace ℝ (Fin d)` and its action on constants and separable sum/difference observables (`PaperLib.ProbabilityTheory.overdampedCoupledGenerator_const`, `PaperLib.ProbabilityTheory.overdampedCoupledGenerator_productSum`, `PaperLib.ProbabilityTheory.overdampedCoupledGenerator_productSub`).
2. **Structural conditions, SDE well-posedness, and discrete drift envelopes**:
- Contractivity at infinity (`PaperLib.ProbabilityTheory.IsContractiveAtInfDrift`), smooth polynomial-growth vector fields (`PaperLib.ProbabilityTheory.IsPolyGrowthVectorField`), and smooth reference probability densities (`PaperLib.ProbabilityTheory.IsSmoothRefDensity`);
- Overdamped noise dispersion `PaperLib.ProbabilityTheory.overdampedNoiseDispersion`, diffusivity-matching identities (`PaperLib.ProbabilityTheory.norm_sq_overdampedNoiseDispersion`, `PaperLib.ProbabilityTheory.sum_norm_sq_overdampedNoiseDispersion`), strong $L^2$ SDE solutions `PaperLib.ProbabilityTheory.IsOverdampedSDE` (requiring `0 < β`), and global strong well-posedness (`PaperLib.ProbabilityTheory.exists_isOverdampedSDE`, `PaperLib.ProbabilityTheory.exists_isOverdampedSDE_add_smul`);
- Fréchet directional inner-product bounds `PaperLib.ProbabilityTheory.inner_fderiv_le_of_lipschitz` and `PaperLib.ProbabilityTheory.inner_fderiv_add_smul_le` on real inner product spaces;
- Piecewise-affine discrete Euler drift envelope `PaperLib.ProbabilityTheory.discreteDriftEnvelope` above cutoff `PaperLib.ProbabilityTheory.discreteDriftCutoff`, with nonnegativity, measurability, monotonicity, and the two-point contraction estimate `PaperLib.ProbabilityTheory.norm_add_smul_sub_le_discreteDriftEnvelope`.
3. **Polynomial-growth closure and Ornstein–Uhlenbeck theory**:
- Closure of `IsPolyGrowthVectorField` under addition, scalar multiplication, and subtraction, and closure of $C^\infty_{\mathrm{poly}}(\mathbb{R}^d)$ (`ProbabilityTheory.IsPolyGrowthSmooth`) under all differential and adjoint operators above;
- Arbitrary-dimension Ornstein–Uhlenbeck lemmas covering contractivity at infinity, Lipschitz regularity, smooth polynomial-growth drift and log-density, Gaussian normalization, reversible adjoint identity, and global strong SDE well-posedness.

**Main definitions**

- `PaperLib.ProbabilityTheory.overdampedGenerator`, `PaperLib.ProbabilityTheory.directionalDerivOp`, `PaperLib.ProbabilityTheory.densityDirectionalAdjointConst`, `PaperLib.ProbabilityTheory.densityDirectionalAdjoint`, `PaperLib.ProbabilityTheory.overdampedDensityAdjointGenerator`, `PaperLib.ProbabilityTheory.productSum`, `PaperLib.ProbabilityTheory.overdampedCoupledGenerator`.
- `PaperLib.ProbabilityTheory.IsContractiveAtInfDrift`, `PaperLib.ProbabilityTheory.IsPolyGrowthVectorField`, `PaperLib.ProbabilityTheory.IsSmoothRefDensity`, `PaperLib.ProbabilityTheory.overdampedNoiseDispersion`, `PaperLib.ProbabilityTheory.IsOverdampedSDE`.
- `PaperLib.ProbabilityTheory.discreteDriftCutoff`, `PaperLib.ProbabilityTheory.discreteDriftEnvelope`.

**Main results**

- `PaperLib.ProbabilityTheory.overdampedGenerator_add_drift`, `PaperLib.ProbabilityTheory.overdampedGenerator_add_smul`, `PaperLib.ProbabilityTheory.overdampedDensityAdjointGenerator_eq_self_of_reversible`, `PaperLib.ProbabilityTheory.overdampedCoupledGenerator_const`, `PaperLib.ProbabilityTheory.overdampedCoupledGenerator_productSum`, `PaperLib.ProbabilityTheory.overdampedCoupledGenerator_productSub`.
- `PaperLib.ProbabilityTheory.norm_sq_overdampedNoiseDispersion`, `PaperLib.ProbabilityTheory.sum_norm_sq_overdampedNoiseDispersion`, `PaperLib.ProbabilityTheory.not_isOverdampedSDE_of_nonpos`, `PaperLib.ProbabilityTheory.exists_isOverdampedSDE`, `PaperLib.ProbabilityTheory.exists_isOverdampedSDE_add_smul`, `PaperLib.ProbabilityTheory.inner_fderiv_le_of_lipschitz`, `PaperLib.ProbabilityTheory.inner_fderiv_add_smul_le`, `PaperLib.ProbabilityTheory.monotoneOn_discreteDriftEnvelope`, `PaperLib.ProbabilityTheory.norm_add_smul_sub_le_discreteDriftEnvelope`.
- `PaperLib.ProbabilityTheory.isPolyGrowthSmooth_directionalDerivOp`, `PaperLib.ProbabilityTheory.isPolyGrowthSmooth_overdampedGenerator`, `PaperLib.ProbabilityTheory.isPolyGrowthSmooth_overdampedDensityAdjointGenerator`, `PaperLib.ProbabilityTheory.isContractiveAtInfDrift_neg_smul_id`, `PaperLib.ProbabilityTheory.lipschitzWith_neg_smul_id`, `PaperLib.ProbabilityTheory.isPolyGrowthVectorField_neg_smul_id`, `PaperLib.ProbabilityTheory.isPolyGrowthSmooth_neg_mul_norm_sq_sub`, `PaperLib.ProbabilityTheory.isSmoothRefDensity_gaussian`, `PaperLib.ProbabilityTheory.overdampedDensityAdjointGenerator_ornsteinUhlenbeck`, `PaperLib.ProbabilityTheory.exists_isOverdampedSDE_ornsteinUhlenbeck`.

**Sources**: [Pavliotis 2014](https://doi.org/10.1007/978-1-4939-1323-7), *Stochastic Processes and Applications*; [Bogachev, Krylov, Röckner & Shaposhnikov 2015](https://doi.org/10.1090/surv/207), *Fokker–Planck–Kolmogorov Equations*; [Roberts & Tweedie 1996](https://doi.org/10.2307/3318418), *Exponential Convergence of Langevin Distributions and Their Discrete Approximations*; [Durmus & Moulines 2017](https://doi.org/10.1214/16-aap1238), *Nonasymptotic convergence analysis for the unadjusted Langevin algorithm*; [Kloeden & Platen 1992](https://doi.org/10.1007/978-3-662-12616-5), *Numerical Solution of Stochastic Differential Equations*


### Overdamped Langevin Dynamics on the Flat Torus

`PaperLib.Probability.Diffusion.OverdampedLangevinTorus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/OverdampedLangevinTorus.lean) · 45 public theorems · 10 definitions · 820 lines

Reversible overdamped Langevin diffusions with space-dependent symmetric positive-semidefinite diffusion matrices on the unit flat torus $\mathbb{T}^d = (\mathbb{R}/\mathbb{Z})^d$:

1. **Drift and infinitesimal generator**: drift vector field, infinitesimal generator, and martingale-problem characterization over smooth test functions $C^\infty(\mathbb{T}^d)$.
2. **Gibbs-weighted Dirichlet energy, Rayleigh quotient, and spectral gap**: nonnegativity, scaling, additivity, Loewner monotonicity, and strict positivity for constant positive scalar diffusions via `UnitAddTorus.gibbs_poincare_inequality`.
3. **Weighted $L^p_V$ normalization and admissible diffusion sets**: weighted $L^p_V$ functional and norm, uniformly elliptic diffusion classes, pointwise weighted norm bounds, and integrability of the Dirichlet and weighted $L^p_V$ integrands.

**Main definitions**

- `PaperLib.ProbabilityTheory.torusLangevinDrift`, `PaperLib.ProbabilityTheory.torusLangevinGenerator`, `PaperLib.ProbabilityTheory.IsTorusLangevinMartingaleSolution`: reversible overdamped Langevin drift, infinitesimal generator, and smooth martingale-problem formulation on $\mathbb{T}^d$.
- `PaperLib.ProbabilityTheory.torusDirichletEnergy`, `PaperLib.ProbabilityTheory.torusRayleighQuotient`, `PaperLib.ProbabilityTheory.torusLangevinSpectralGap`: Gibbs-weighted Dirichlet form, Rayleigh quotient, and variational spectral gap.
- `PaperLib.ProbabilityTheory.torusWeightedLpFunctional`, `PaperLib.ProbabilityTheory.torusWeightedLpNorm`, `PaperLib.ProbabilityTheory.torusEllipticDiffusionSet`, `PaperLib.ProbabilityTheory.torusAdmissibleDiffusionSet`: weighted $L^p_V$ functional and norm, weighted uniformly elliptic diffusion set, and $L^p_V$-ball admissible diffusion set.

**Main results**

- `PaperLib.ProbabilityTheory.torusDirichletEnergy_nonneg`, `PaperLib.ProbabilityTheory.torusDirichletEnergy_mono`, `PaperLib.ProbabilityTheory.torusDirichletEnergy_const_scalar`: nonnegativity, a.e. Loewner monotonicity, and scalar-diffusion evaluation of the Gibbs-weighted Dirichlet energy.
- `PaperLib.ProbabilityTheory.torusLangevinSpectralGap_nonneg`, `PaperLib.ProbabilityTheory.torusLangevinSpectralGap_le_rayleigh`, `PaperLib.ProbabilityTheory.le_torusLangevinSpectralGap`, `PaperLib.ProbabilityTheory.torusLangevinSpectralGap_smul`, `PaperLib.ProbabilityTheory.torusLangevinSpectralGap_mono`, `PaperLib.ProbabilityTheory.torusLangevinSpectralGap_pos_const`: nonnegativity, variational upper and lower bounds, positive homogeneity, Loewner monotonicity, and strict positivity for constant positive scalar diffusions.
- `PaperLib.ProbabilityTheory.torusWeightedLpNorm_rpow_eq`, `PaperLib.ProbabilityTheory.torusWeightedLpNorm_smul_diff`, `PaperLib.ProbabilityTheory.torusWeightedLpNorm_mono`, `PaperLib.ProbabilityTheory.torusWeightedLpNorm_le_iff`, `PaperLib.ProbabilityTheory.torusEllipticDiffusionSet_ae_norm_mul_exp_neg_le`, `PaperLib.ProbabilityTheory.torusDirichletEnergy_integrable_of_mem_elliptic`, `PaperLib.ProbabilityTheory.torusWeightedLpFunctional_integrable_of_mem_elliptic`: weighted $L^p_V$ power identity, scaling, Loewner monotonicity, arbitrary-radius ball characterization, a.e. weighted norm bound for $b > 0$, and integrability of the Dirichlet and weighted $L^p_V$ integrands.

**Sources**: [Pavliotis 2014](https://doi.org/10.1007/978-1-4939-1323-7), *Stochastic Processes and Applications*; [Hsu 2002](https://doi.org/10.1090/gsm/038), *Stochastic Analysis on Manifolds*; [Bakry & Émery 1985](https://doi.org/10.1007/bfb0075847), *Diffusions hypercontractives*; [Bogachev, Krylov, Röckner & Shaposhnikov 2015](https://doi.org/10.1090/surv/207), *Fokker–Planck–Kolmogorov Equations*


### Euclidean Parabolic Diffusion Generators and the Langevin Bochner Identity

`PaperLib.Probability.Diffusion.ParabolicGenerator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/ParabolicGenerator.lean) · 41 public theorems · 6 definitions · 1,336 lines

Foundational Euclidean second-order non-divergence diffusion generators, backward parabolic operators, classical parabolic solution predicates with $C([0, T] \times \mathbb{R}^d) \cap C^{1, 2}([0, T) \times \mathbb{R}^d)$ regularity, the pointwise Euclidean Bochner / Bakry–Émery $\Gamma_2$ identity, and a parabolic maximum-principle uniqueness theorem on `EuclideanSpace ℝ (Fin d)` (all proved under standard Lean axioms):

1. **Hessian matrix calculus**: `eucHessianMatrix`, algebraic linearity (`eucHessianMatrix_const`, `eucHessianMatrix_zero`, `eucHessianMatrix_add`, `eucHessianMatrix_smul`, `eucHessianMatrix_neg`, `eucHessianMatrix_sub`), trace–Laplacian identity `trace_eucHessianMatrix`, and Schwarz symmetry (`eucHessian_comm`, `eucHessianMatrix_isSymm`).
2. **Non-divergence diffusion generator and backward parabolic operator**: `eucDiffusionGenerator`, `eucParabolicOp`, `IsClassicalParabolicSolution`, `IsClassicalLinearParabolicSolution`, `eucLangevinOp`, trace–inner-product representations (`eucDiffusionGenerator_eq_trace_add_inner`, `eucDiffusionGenerator_eq_trace_mul_add_inner`), bridge to the overdamped Langevin generator (`eucDiffusionGenerator_one_neg_eucGrad`, `eucLangevinOp_eq_langevinGenerator`), and linearity of classical linear parabolic solutions (`IsClassicalLinearParabolicSolution.sub`).
3. **Pointwise Euclidean Bochner / Bakry–Émery $\Gamma_2$ identities**: `eucLaplacian_norm_sq_eucGrad` for the Euclidean Laplacian ($v \in C^3(\mathbb{R}^d)$) and `bochner_eucLangevinOp` for the Langevin generator $\mathcal{L}_h v = \Delta v - \langle \nabla h, \nabla v \rangle$ ($h \in C^2(\mathbb{R}^d)$, $v \in C^3(\mathbb{R}^d)$).
4. **Harmonic-potential and regularity benchmarks**: explicit evaluations of `eucLangevinOp`, `bochner_eucLangevinOp`, a time-varying backward Ornstein–Uhlenbeck classical parabolic solution for the quadratic potential $q(x) = \frac{1}{2}\|x\|^2$, and a negative regularity witness `not_isClassicalLinearParabolicSolution_jump` ruling out discontinuous jump solutions.
5. **Parabolic maximum principle and Ornstein–Uhlenbeck uniqueness**: Phragmén–Lindelöf uniqueness `IsClassicalLinearParabolicSolution.eqOn_Icc_of_ornsteinUhlenbeck` for polynomially growing classical solutions of the backward Ornstein–Uhlenbeck linear parabolic terminal-value problem.

**Main declarations**

- `ProbabilityTheory.eucHessianMatrix`, `ProbabilityTheory.trace_eucHessianMatrix`, `ProbabilityTheory.eucHessian_comm`, `ProbabilityTheory.eucHessianMatrix_isSymm`: Hessian matrix, trace identity, and Schwarz symmetry for $C^2$ functions.
- `ProbabilityTheory.eucDiffusionGenerator`, `ProbabilityTheory.eucParabolicOp`, `ProbabilityTheory.IsClassicalParabolicSolution`, `ProbabilityTheory.IsClassicalLinearParabolicSolution`, `ProbabilityTheory.eucLangevinOp`: non-divergence diffusion generator, parabolic operator, classical $C([0, T] \times \mathbb{R}^d) \cap C^{1, 2}([0, T) \times \mathbb{R}^d)$ solution predicates, and Langevin generator.
- `ProbabilityTheory.eucDiffusionGenerator_eq_trace_add_inner`, `ProbabilityTheory.eucDiffusionGenerator_one_neg_eucGrad`, `ProbabilityTheory.eucLangevinOp_eq_langevinGenerator`, `ProbabilityTheory.IsClassicalLinearParabolicSolution.sub`: operator representations, Langevin bridge, and linear parabolic solution differences.
- `ProbabilityTheory.eucLaplacian_norm_sq_eucGrad`, `ProbabilityTheory.bochner_eucLangevinOp`: pointwise Euclidean Laplacian and Langevin Bochner / Bakry–Émery $\Gamma_2$ identities.
- `ProbabilityTheory.eucLangevinOp_half_norm_sq`, `ProbabilityTheory.bochner_eucLangevinOp_half_norm_sq`, `ProbabilityTheory.isClassicalLinearParabolicSolution_ornsteinUhlenbeck_half_norm_sq`, `ProbabilityTheory.isClassicalParabolicSolution_ornsteinUhlenbeck_half_norm_sq`, `ProbabilityTheory.not_isClassicalLinearParabolicSolution_jump`: concrete quadratic-potential, backward Ornstein–Uhlenbeck, and jump-discontinuity witnesses.
- `ProbabilityTheory.IsClassicalLinearParabolicSolution.eqOn_Icc_of_ornsteinUhlenbeck`: Phragmén–Lindelöf uniqueness for backward Ornstein–Uhlenbeck linear parabolic solutions with polynomial growth.

**Sources**: [Stroock & Varadhan 1997](https://doi.org/10.1007/3-540-28999-2), *Multidimensional Diffusion Processes*; [Bogachev, Krylov, Röckner & Shaposhnikov 2015](https://doi.org/10.1090/surv/207), *Fokker–Planck–Kolmogorov Equations*; [Bakry & Émery 1985](https://doi.org/10.1007/bfb0075847), *Diffusions hypercontractives*; [Stroock & Varadhan 1969](https://doi.org/10.1002/cpa.3160220304), *Diffusion processes with continuous coefficients, I*


### Half-Line Continuous-Path Convergence, Varying-Space Skorokhod Transfer, and the Duhamel Map

`PaperLib.Probability.Diffusion.PathSpaceDuhamel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/PathSpaceDuhamel.lean) · 35 public theorems · 8 definitions · 840 lines

This module develops three reusable domain-agnostic path-space pillars on `[0, ∞)`:

1. **Half-line continuous-path Polish structure and compact-interval restriction criterion** (`ContinuousMap.instPolishSpaceOfLocallyCompact`, `ContinuousMap.restrictIccReal`, `MeasureTheory.isTightMeasureSet_continuousMap_nnreal_of_restrict_Icc`, `MeasureTheory.tendstoInDistribution_continuousMap_nnreal_iff_restrict_Icc`, `MeasureTheory.tendstoInDistribution_continuousMap_nnreal_of_restrict_Icc`, `MeasureTheory.tendstoInDistribution_continuousMap_nnreal_of_restrictIccReal`).
2. **Varying-space Skorokhod cutoff and continuous approximation transfer** (`ProbabilityTheory.SkorokhodSpace.stepPath`, `ProbabilityTheory.SkorokhodSpace.continuous_stepPath`, `ProbabilityTheory.SkorokhodSpace.measurable_stepPath`, `ProbabilityTheory.uniformThickeningVarying`, `ProbabilityTheory.stopContinuousMap`, `ProbabilityTheory.truncStepPath`, `ProbabilityTheory.skorokhodExitClosure`, `ProbabilityTheory.tendstoInDistribution_skorokhod_of_cutoff_approx_varying`, `ProbabilityTheory.tendstoInDistribution_skorokhod_of_continuous_approx_varying`).
3. **Continuous Ornstein–Uhlenbeck Duhamel pathwise map** (`ProbabilityTheory.ouDuhamelMap`, `ProbabilityTheory.continuous_ouDuhamelMap`, `ProbabilityTheory.abs_ouDuhamelMap_sub_le_of_le`, `ProbabilityTheory.ouDuhamelMap_eq_ornsteinUhlenbeckPathwise`, `ProbabilityTheory.ouDuhamelMap_smul_eq_ornsteinUhlenbeckPathwise`, `ProbabilityTheory.eq_ouDuhamelMap_of_langevin_perturbation`).

**Main declarations**

- `ContinuousMap.instPolishSpaceOfLocallyCompact`, `ContinuousMap.restrictIccReal`, `MeasureTheory.isTightMeasureSet_continuousMap_nnreal_of_restrict_Icc`, `MeasureTheory.tendstoInDistribution_continuousMap_nnreal_iff_restrict_Icc`, `MeasureTheory.tendstoInDistribution_continuousMap_nnreal_of_restrict_Icc`, `MeasureTheory.tendstoInDistribution_continuousMap_nnreal_of_restrictIccReal`.
- `ProbabilityTheory.SkorokhodSpace.stepPath`, `ProbabilityTheory.SkorokhodSpace.continuous_stepPath`, `ProbabilityTheory.SkorokhodSpace.measurable_stepPath`, `ProbabilityTheory.uniformThickeningVarying`, `ProbabilityTheory.stopContinuousMap`, `ProbabilityTheory.truncStepPath`, `ProbabilityTheory.skorokhodExitClosure`, `ProbabilityTheory.tendstoInDistribution_skorokhod_of_cutoff_approx_varying`, `ProbabilityTheory.tendstoInDistribution_skorokhod_of_continuous_approx_varying`.
- `ProbabilityTheory.ouDuhamelMap`, `ProbabilityTheory.continuous_ouDuhamelMap`, `ProbabilityTheory.abs_ouDuhamelMap_sub_le_of_le`, `ProbabilityTheory.ouDuhamelMap_eq_ornsteinUhlenbeckPathwise`, `ProbabilityTheory.ouDuhamelMap_smul_eq_ornsteinUhlenbeckPathwise`, `ProbabilityTheory.eq_ouDuhamelMap_of_langevin_perturbation`, `ProbabilityTheory.exists_ouDuhamelMap_witness`.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Pathwise Two-Barrier Reflected Additive-Noise SDEs

`PaperLib.Probability.Diffusion.PathwiseReflectedSDE` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/PathwiseReflectedSDE.lean) · 69 public theorems · 8 definitions · 1,358 lines

This module develops deterministic pathwise well-posedness, quantitative Grönwall stability, Stieltjes boundary-support integrals, and filtration adaptedness for one-dimensional additive-noise Skorokhod reflected integral equations on a nondegenerate compact interval $[\alpha, \beta]$ ($\alpha < \beta$) over $\mathbb{R}_{\ge 0}$: $$Z_t = z_0 + \int_0^t b(Z_s)\,\mathrm{d}s + (w_t - w_0) + \ell^+_t - \ell^-_t, \qquad Z_t \in [\alpha, \beta],$$ driven by a continuous trajectory $w : \mathbb{R}_{\ge 0} \to \mathbb{R}$, initial pre-jump state $z_0 \in \mathbb{R}$, and a drift $b : \mathbb{R} \to \mathbb{R}$ that is Lipschitz on $[\alpha, \beta]$.

**Main declarations**

- `ProbabilityTheory.SolvesPathwiseTwoBarrierSDE`: predicate for pathwise two-barrier reflected additive-noise SDE solutions $(Z, \ell^+, \ell^-)$ on $[\alpha, \beta]$.
- `ProbabilityTheory.solvesPathwiseTwoBarrierSDE_iff_eq_twoBarrierReflect`: equivalence with the global Skorokhod operators `RoughPath.twoBarrierReflect`, `twoBarrierRegPos`, and `twoBarrierRegNeg`.
- `ProbabilityTheory.abs_sub_le_of_solvesPathwiseTwoBarrierSDE`, `ProbabilityTheory.SolvesPathwiseTwoBarrierSDE.unique`: Grönwall stability and uniqueness.
- `ProbabilityTheory.picardTwoBarrierSDE`, `ProbabilityTheory.pathwiseTwoBarrierSDESolution`, `ProbabilityTheory.pathwiseTwoBarrierRegPos`, `ProbabilityTheory.pathwiseTwoBarrierRegNeg`, `ProbabilityTheory.existsUnique_solvesPathwiseTwoBarrierSDE`: Picard scheme and global well-posedness.
- `ProbabilityTheory.pathwiseTwoBarrierStieltjesPos`, `ProbabilityTheory.pathwiseTwoBarrierStieltjesNeg`, `ProbabilityTheory.setIntegral_comp_pathwiseTwoBarrierReflect_pos`, `ProbabilityTheory.setIntegral_comp_pathwiseTwoBarrierReflect_neg`: Stieltjes regulator measures and boundary-support integral identities.
- `ProbabilityTheory.stronglyAdapted_pathwiseTwoBarrierSDESolution`, `ProbabilityTheory.stronglyAdapted_pathwiseTwoBarrierRegPos`, `ProbabilityTheory.stronglyAdapted_pathwiseTwoBarrierRegNeg`: strong $(\mathcal{F}_t)$-adaptedness.

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Kruk, Lehoczky, Ramanan & Shreve 2007](https://doi.org/10.1214/009117906000000890), *An explicit formula for the Skorokhod map on [0, a]*; [Lions & Sznitman 1984](https://doi.org/10.1002/cpa.3160370408), *Stochastic differential equations with reflecting boundary conditions*


### Pathwise Stationary Ornstein–Uhlenbeck Flow Bridges and Pullback Energy Integrals

`PaperLib.Probability.Diffusion.PathwiseStationaryOU` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/PathwiseStationaryOU.lean) · 27 public theorems · 1 definitions · 617 lines

This module bridges the canonical two-sided Wiener and Ornstein–Uhlenbeck library (`PaperLib.Probability.BrownianMotion.TwoSidedWiener`) to infinite-dimensional random dynamical systems (`PaperLib.Dynamics.InfiniteDimensional.RandomDynamicalSystem`) and establishes the differentiable Langevin identity and pullback energy integrals under standard Lean axioms:

1. **Metric dynamical system bridges**: `Dynamics.Random.IsMeasurableFlow`, `MeasureTheory.IsFamilyErgodic`, and `Dynamics.Random.IsMetricDynamicalSystem` instances for `PaperLib.ProbabilityTheory.wienerShift` on `PaperLib.ProbabilityTheory.twoSidedWienerMeasure` and for `PaperLib.ProbabilityTheory.temperedWienerShift` on `PaperLib.ProbabilityTheory.temperedWienerMeasure`, together with forward/backward shift cancellation identities.
2. **Langevin differentiability, path measurability, and OU temperedness**: differentiability of `s ↦ ouVar (temperedWienerShift s ω) - ω s` with derivative `-ouVar (temperedWienerShift t ω)`, the general interval Langevin identity on `[a, b]`, Borel measurability of the trajectory map into `C(Set.Icc a b, ℝ)`, and `Dynamics.Random.IsTemperedRVAt`/`IsTemperedRV` for `ouVar`.
3. **Pullback Ornstein–Uhlenbeck energy integral (`PaperLib.ProbabilityTheory.ouPullbackIntegral`)**: the improper pullback integral `∫_{-∞}^0 exp(lam * s - 2 * α * ouVar (θ_s ω) + 2 * α * ∫_s^0 ouVar (θ_r ω) dr) ds`, its half-line integrability, nonnegativity and strict positivity, monotone interval-integral convergence, Borel measurability, deterministic temperedness, pullback decay against any squared tempered observable, and exact/nontrivial evaluations at `0` and `negRampPath`.

**Main declarations**

- `PaperLib.ProbabilityTheory.temperedWienerShift_comp_neg`, `PaperLib.ProbabilityTheory.temperedWienerShift_neg_comp`, `PaperLib.ProbabilityTheory.isMeasurableFlow_wienerShift`, `PaperLib.ProbabilityTheory.isFamilyErgodic_wienerShift`, `PaperLib.ProbabilityTheory.isMetricDynamicalSystem_wienerShift`, `PaperLib.ProbabilityTheory.isMeasurableFlow_temperedWienerShift`, `PaperLib.ProbabilityTheory.isFamilyErgodic_temperedWienerShift`, `PaperLib.ProbabilityTheory.isMetricDynamicalSystem_temperedWienerShift`.
- `PaperLib.ProbabilityTheory.hasDerivAt_ouVar_sub_eval`, `PaperLib.ProbabilityTheory.integral_ouVar_temperedWienerShift`, `PaperLib.ProbabilityTheory.measurable_ouVar_traj_Icc`, `PaperLib.ProbabilityTheory.isTemperedRVAt_abs_ouVar`, `PaperLib.ProbabilityTheory.isTemperedRVAt_ouVar`, `PaperLib.ProbabilityTheory.isTemperedRV_ouVar`.
- `PaperLib.ProbabilityTheory.ouPullbackIntegral`, `PaperLib.ProbabilityTheory.ouPullbackIntegral_def`, `PaperLib.ProbabilityTheory.ouPullbackIntegral_apply`, `PaperLib.ProbabilityTheory.integrableOn_ouPullbackIntegrand`, `PaperLib.ProbabilityTheory.ouPullbackIntegral_nonneg`, `PaperLib.ProbabilityTheory.ouPullbackIntegral_pos`, `PaperLib.ProbabilityTheory.tendsto_intervalIntegral_ouPullbackIntegral`, `PaperLib.ProbabilityTheory.intervalIntegral_ouPullbackIntegral_le`, `PaperLib.ProbabilityTheory.measurable_ouPullbackIntegral`, `PaperLib.ProbabilityTheory.isTemperedRVAt_ouPullbackIntegral`, `PaperLib.ProbabilityTheory.isTemperedRV_ouPullbackIntegral`, `PaperLib.ProbabilityTheory.tendsto_exp_pullback_mul_tempered_sq`, `PaperLib.ProbabilityTheory.ouPullbackIntegral_zero`, `PaperLib.ProbabilityTheory.ouPullbackIntegral_negRampPath_gt`.

**Sources**: [Arnold 1998](https://doi.org/10.1007/978-3-662-12878-7), *Random Dynamical Systems*; [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Doob 1942](https://doi.org/10.2307/1968873), *The Brownian Movement and Stochastic Equations*; [Uhlenbeck & Ornstein 1930](https://doi.org/10.1103/physrev.36.823), *On the Theory of the Brownian Motion*


### Periodic Phase-Difference Fokker–Planck Theory

`PaperLib.Probability.Diffusion.PhaseFokkerPlanck` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/PhaseFokkerPlanck.lean) · 50 public theorems · 7 definitions · 876 lines

Periodic autocorrelation and averaged common/independent noise covariance for phase oscillators, the mean-difference coordinate equivalence and second-order two-body Fokker–Planck decoupling for factored two-phase densities, and the Nakao–Arai–Kawamura stationary phase-difference distribution with its pure-common-noise synchronization divergence and an explicit sinusoidal example.

**Main definitions**

- `ProbabilityTheory.periodicAutocorrelation`: the $2\pi$-phase average $\gamma(\psi) = (2\pi)^{-1}\int_0^{2\pi} \Gamma(\theta)\Gamma(\psi + \theta)\,\mathrm{d}\theta$.
- `ProbabilityTheory.commonIndepPhaseCovariance`: instantaneous phase-diffusion covariance matrix under common noise $\Gamma_1$ and independent noise $\Gamma_2$.
- `ProbabilityTheory.avgCommonIndepPhaseCovariance`: period-averaged phase-diffusion covariance matrix expressed via `periodicAutocorrelation`.
- `ProbabilityTheory.meanDiffCoordEquiv`: linear coordinate equivalence $(\psi_1, \psi_2) \mapsto \bigl(\frac{\psi_1 + \psi_2}{2}, \psi_1 - \psi_2\bigr)$.
- `ProbabilityTheory.factoredTwoPhaseDensity`: two-phase density $R(\psi_1, \psi_2) = Q\bigl(\frac{\psi_1 + \psi_2}{2}\bigr) P(\psi_1 - \psi_2)$ factored in mean and difference coordinates.
- `ProbabilityTheory.phaseDiffDiffusionCoeff`: effective phase-difference diffusion coefficient $D(\delta\phi) = \gamma_1(0) - \gamma_1(\delta\phi) + \gamma_2(0)$.
- `ProbabilityTheory.stationaryPhaseDiffDist`: Nakao–Arai–Kawamura stationary phase-difference distribution $P^*(\delta\phi) = p_0 / D(\delta\phi)$.

**Main results**

- `ProbabilityTheory.periodicAutocorrelation_zero_nonneg`, `ProbabilityTheory.periodicAutocorrelation_periodic`, `ProbabilityTheory.periodicAutocorrelation_neg`, `ProbabilityTheory.periodicAutocorrelation_le_zero`, `ProbabilityTheory.abs_periodicAutocorrelation_le_zero`, `ProbabilityTheory.periodAverage_commonIndepPhaseCovariance_eq_avg`: nonnegativity at $0$, $2\pi$-periodicity, evenness, Cauchy–Schwarz bound $|\gamma(\psi)| \le \gamma(0)$, and period-averaging covariance reduction.
- `ProbabilityTheory.hasDerivAt_factoredTwoPhaseDensity_left`, `ProbabilityTheory.hasDerivAt_factoredTwoPhaseDensity_right`, `ProbabilityTheory.hasDerivAt_second_factoredTwoPhaseDensity_left`, `ProbabilityTheory.hasDerivAt_second_factoredTwoPhaseDensity_right`, `ProbabilityTheory.hasDerivAt_mixed_factoredTwoPhaseDensity`, `ProbabilityTheory.hasDerivAt_mixed_mul_factoredTwoPhaseDensity`, `ProbabilityTheory.twoBodyFokkerPlanck_factoredTwoPhaseDensity_decoupling`: first- and second-order partial derivatives of factored densities and exact two-body Fokker–Planck decoupling.
- `ProbabilityTheory.phaseDiffDiffusionCoeff_pos`, `ProbabilityTheory.stationaryPhaseDiffDist_pos`, `ProbabilityTheory.hasDerivAt_phaseDiffDiffusionCoeff_mul_stationaryPhaseDiffDist`, `ProbabilityTheory.hasDerivAt_second_phaseDiffDiffusionCoeff_mul_stationaryPhaseDiffDist`, `ProbabilityTheory.periodic_stationaryPhaseDiffDist`, `ProbabilityTheory.stationaryPhaseDiffDist_neg`, `ProbabilityTheory.stationaryPhaseDiffDist_le_zero`, `ProbabilityTheory.tendsto_stationaryPhaseDiffDist_zero_atTop`, `ProbabilityTheory.twoBodyFokkerPlanck_factoredTwoPhaseDensity_stationary`: zero-flux and second-derivative stationarity, periodicity, evenness, global maximum at $\delta\phi = 0$, and divergence as $\gamma_2(0) \to 0^+$.
- `ProbabilityTheory.periodicAutocorrelation_sin`, `ProbabilityTheory.periodicAutocorrelation_sin_zero`, `ProbabilityTheory.phaseDiffDiffusionCoeff_sin`, `ProbabilityTheory.phaseDiffDiffusionCoeff_sin_pos`, `ProbabilityTheory.stationaryPhaseDiffDist_sin_pi_lt_zero`: explicit sinusoidal example $\Gamma_1(\theta) = \sin\theta$ establishing strict non-constancy $P^*(\pi) < P^*(0)$.

**Sources**: [Gardiner 1983](https://doi.org/10.1007/978-3-662-02377-8), *Handbook of Stochastic Methods*; [Pavliotis 2014](https://doi.org/10.1007/978-1-4939-1323-7), *Stochastic Processes and Applications*; [Nakao, Arai & Kawamura 2007](https://doi.org/10.1103/physrevlett.98.184101), *Noise-Induced Synchronization and Clustering in Ensembles of Uncoupled Limit-Cycle Oscillators*; [Bogachev, Krylov, Röckner & Shaposhnikov 2015](https://doi.org/10.1090/surv/207), *Fokker–Planck–Kolmogorov Equations*


### Poincaré-to-Spectral-Gap Exponential Decay for 1D Ergodic Feller Diffusions

`PaperLib.Probability.Diffusion.PoincareSpectralGap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/PoincareSpectralGap.lean) · 12 public theorems · 3 definitions · 1,495 lines

Proves under standard Lean axioms that the self-adjoint $L^2(\pi)$ Markov transition semigroup $P_t$ (`PaperLib.ProbabilityTheory.ergodicDiffusionL2Op`) of the canonical reversible Feller diffusion (`ergodicDiffusionPathLaw b σ`) associated with any ergodic one-dimensional diffusion coefficient pair `(b, σ)` satisfies exponential decay on $\mathbf{1}^\perp \subset L^2(\pi)$ at rate $1 / C_P$, where $C_P = \mathrm{diffusionPoincareConst}\,b\,(\sigma^2)$: $$\|P_t u\|_{L^2(\pi)} \le e^{-t / C_P} \|u\|_{L^2(\pi)} \qquad (t \ge 0,\ \langle u, \mathbf{1} \rangle_\pi = 0).$$

**Main declarations**

- `PaperLib.ProbabilityTheory.ergodicDiffusionL2Op`
- `PaperLib.ProbabilityTheory.ergodicDiffusionL2Op_zero`
- `PaperLib.ProbabilityTheory.norm_ergodicDiffusionL2Op_le`
- `PaperLib.ProbabilityTheory.ergodicDiffusionL2Op_ergodicConstOne`
- `PaperLib.ProbabilityTheory.inner_ergodicDiffusionL2Op_symm`
- `PaperLib.ProbabilityTheory.ergodicDiffusionL2Op_toLp_ae`
- `PaperLib.ProbabilityTheory.inner_ergodicDiffusionL2Op_toLp`
- `PaperLib.ProbabilityTheory.ergodicDiffusionL2Op_add`
- `PaperLib.ProbabilityTheory.inner_ergodicDiffusionL2Op_self_nonneg`
- `PaperLib.ProbabilityTheory.continuousOn_ergodicDiffusionL2Op`
- `PaperLib.ProbabilityTheory.norm_ergodicDiffusionL2Op_le_exp_of_inner_constOne_eq_zero`

**Sources**: [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*


### One-Dimensional Diffusion Poisson Equation and Stationary Continuous-Bracket Martingale

`PaperLib.Probability.Diffusion.PoissonBracket` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/PoissonBracket.lean) · 14 public theorems · 4 definitions · 1,309 lines

This module constructs explicit $C^2_b(\mathbb{R})$ solutions to the one-dimensional diffusion Poisson equation $\mathcal{L}u = -g$ for centered compactly supported continuous observables and establishes the continuous-bracket martingale property of the associated Dynkin process under the stationary continuous-path law from standard Lean axioms:

1. **$C^2_b(\mathbb{R})$ algebra closure and explicit 1D Poisson solution**:
- `ProbabilityTheory.isContDiffTwoBounded_sq`: squaring preserves `IsContDiffTwoBounded`.
- `ProbabilityTheory.diffusionPoissonDeriv`, `ProbabilityTheory.diffusionPoissonSol`: explicit flux-normalized tail-integral derivative $v_g = 2 R_g / \ell$ and zero-anchored primitive $u_g(x) = \int_0^x v_g(y)\,\mathrm{d}y$, with `ProbabilityTheory.diffusionPoissonSol_properties` proving $u_g \in C^2_b(\mathbb{R})$, $\mathcal{L}u_g = -g$, $\int a (u_g')^2\,\mathrm{d}\pi = \mathcal{V}_\pi(g)^2$, and $\mathrm{Var}_\pi(u_g) \le (C_P / 2)\,\mathcal{V}_\pi(g)^2$.
2. **Stationary continuous-bracket Dynkin martingale**:
- `ProbabilityTheory.diffusionPoissonBracket` and `ProbabilityTheory.isContinuousBracketMartingale_diffusionPoissonSol`: the Dynkin martingale $M^{u_g}_t(\omega)$ and occupation bracket $A^{u_g}_t(\omega) = \int_0^t a(\omega_s) u_g'(\omega_s)^2\,\mathrm{d}s$ form a `ProbabilityTheory.IsContinuousBracketMartingale` under `stationaryDiffusionPathLaw`.
3. **Non-vacuity witness on Ornstein–Uhlenbeck coefficients**:
- `ProbabilityTheory.exists_diffusionPoissonSol_ou_nontrivial`.

**Main declarations**

- `ProbabilityTheory.diffusionPoissonDeriv`, `ProbabilityTheory.diffusionPoissonSol`, `ProbabilityTheory.diffusionPoissonBracket`.
- `ProbabilityTheory.isContDiffTwoBounded_sq`, `ProbabilityTheory.diffusionPoissonSol_properties`, `ProbabilityTheory.isContinuousBracketMartingale_diffusionPoissonSol`.
- `ProbabilityTheory.exists_diffusionPoissonSol_ou_nontrivial`.

**Sources**: [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Pardoux & Veretennikov 2001](https://doi.org/10.1214/aop/1015345596), *On the Poisson Equation and Diffusion Approximation. I*; [Kipnis & Varadhan 1986](https://doi.org/10.1007/bf01210789), *Central limit theorem for additive functionals of reversible Markov processes and applications to simple exclusions*


### Two-Dimensional Polygonal Brownian Invariance and Duhamel Pushforward

`PaperLib.Probability.Diffusion.PolygonalBrownianInvariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/PolygonalBrownianInvariance.lean) · 3 public theorems · 2 definitions · 1,116 lines

This module proves joint convergence in distribution of an `ℱ₀`-measurable initial state and a pair of rate-`c n` piecewise-linear polygonal martingale paths in `(ℝ × ℝ) × C(ℝ≥0, ℝ × ℝ)` to an independent pair `(Y₀', scaledWienerPath2D v₁ v₂)`, and pushes this joint path limit forward along the continuous two-dimensional Ornstein–Uhlenbeck Duhamel map `ouDuhamelMap2D`.

**Main declarations**

- `ProbabilityTheory.tendstoInDistribution_initial_and_polygonal_brownian2D`: joint convergence in distribution of `(Y₀ n, (polygonalPath (c n) d₁, polygonalPath (c n) d₂))` in `(ℝ × ℝ) × C(ℝ≥0, ℝ × ℝ)` to `(fun p ↦ (Y₀' p.1, scaledWienerPath2D v₁ v₂ p.2))` under `P'.prod (stdWienerInfinitePi.prod stdWienerInfinitePi)`.
- `ProbabilityTheory.tendstoInDistribution_ouDuhamelMap2D_of_initial_and_martingale_diff`: continuous pushforward along `ouDuhamelMap2D α₁ α₂` for a general initial limit law `Y₀'`.
- `ProbabilityTheory.tendstoInDistribution_ouDuhamelMap2D_of_martingale_diff`: specialization to the stationary Gaussian initial law, converging in `C(ℝ≥0, ℝ × ℝ)` to `stationaryIndependentOU2D α₁ α₂ v₁ v₂` under `stationaryOU2DMeasure α₁ α₂ v₁ v₂`.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [McLeish 1974](https://doi.org/10.1214/aop/1176996608), *Dependent Central Limit Theorems and Invariance Principles*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*


### Discrete Burkholder 4th-Moment Inequality and Polygonal Martingale Tightness

`PaperLib.Probability.Diffusion.PolygonalTightness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/PolygonalTightness.lean) · 22 public theorems · 3 definitions · 1,237 lines

This module proves the discrete Burkholder 4th-moment inequality, Doob's maximal 4th-moment bound for discrete martingale differences, and tightness of rate-`c n` piecewise-linear polygonal martingale paths on `C(Set.Icc (0 : ℝ) N, ℝ)` and `C(Set.Icc (0 : ℝ) N, ℝ × ℝ)`.

**Main declarations**

- `ProbabilityTheory.integral_sum_pow_four_le_of_martingale_diff`: discrete Burkholder 4th-moment inequality `∫ (∑_{k < m} d_k)^4 ≤ 4 A² m² + 3 B m`.
- `ProbabilityTheory.integral_pow_four_partialSups_abs_sum_le`: Doob–Burkholder maximal 4th-moment bound `∫ (max_{k ≤ m} |∑_{j < k} d_j|)^4 ≤ 16 A² m² + 12 B m`.
- `ProbabilityTheory.measureReal_exists_le_abs_sum_ge_le_of_martingale_diff`: maximal tail bound.
- `ProbabilityTheory.polygonalPath`, `ProbabilityTheory.polygonalPathIcc`: rate-`c` piecewise-linear polygonal partial-sum path in `C(ℝ≥0, E)` and its restriction to `C(Set.Icc (0 : ℝ) N, E)`.
- `ProbabilityTheory.isTightMeasureSet_polygonalPath_Icc_of_martingale_diff`: tightness of rate-`c n` polygonal martingale paths on `C(Set.Icc (0 : ℝ) N, ℝ)`.
- `ProbabilityTheory.isTightMeasureSet_polygonalPath_prod_Icc`: product tightness on `C(Set.Icc (0 : ℝ) N, ℝ × ℝ)`.
- `ProbabilityTheory.polygonalTrajectory`, `ProbabilityTheory.dist_stepPath_polygonalTrajectory_le`, `ProbabilityTheory.abs_polygonalTrajectory_sub_ouDuhamelMap_le`, `ProbabilityTheory.abs_state_le_discrete_gronwall`: continuous piecewise-linear trajectory interpolation, pathwise Langevin–Duhamel perturbation bound, and discrete integrating-factor Grönwall state bound.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [McLeish 1974](https://doi.org/10.1214/aop/1176996608), *Dependent Central Limit Theorems and Invariance Principles*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*


### Polyharmonic Heat Kernels, Killed Exit Series, and Gaussian Sub-Markov Base Case

`PaperLib.Probability.Diffusion.PolyharmonicExit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/PolyharmonicExit.lean) · 58 public theorems · 6 definitions · 946 lines

This module develops the canonical analytical objects governing discrete-time first-exit series for one-dimensional $2N$-th order polyharmonic heat equations $$\frac{\partial u}{\partial t} = (-1)^{N-1} \frac{\partial^{2N} u}{\partial x^{2N}},$$ establishes their algebraic and measure-theoretic operator API, proves the Gaussian ($N = 1$) evaluation and exact sub-Markov exit-series bound (giving the $N = 1$ boundary-layer estimate with sharp constant $1$), and establishes sharpness counterexamples demonstrating the necessity of nonnegative discounting ($\lambda \ge 0$) and exterior growth control.

**Main declarations**

- `PaperLib.ProbabilityTheory.polyharmonicHeatSymbol`: Fourier symbol $\mathrm{e}^{-t u^{2N}}$ of the $2N$-th order polyharmonic heat operator, with `_def`, `@[simp, grind =]` evaluation lemmas, positivity, semigroup identity, and $L^1(\mathbb{R})$ integrability.
- `PaperLib.ProbabilityTheory.polyharmonicHeatKernel`: real-valued polyharmonic heat-type kernel $p_N(t; x) = (2\pi)^{-1} \int_{\mathbb{R}} \mathrm{e}^{-t u^{2N}} \cos(ux)\,\mathrm{d}u$, with spatial evenness, uniform pointwise bound, and self-similar $t^{-1/(2N)}$ scaling.
- `PaperLib.ProbabilityTheory.polyharmonicKilledOp`, `PaperLib.ProbabilityTheory.polyharmonicExteriorOp`: one-step interior killed and exterior exit integral operators on $(\min(a, b), \max(a, b))$ and its complement, with endpoint-swap symmetry, ordered-interval (`a < b`) and degenerate (`a = b`) specializations, support congruence, and scalar homogeneity.
- `PaperLib.ProbabilityTheory.polyharmonicExitStep`, `PaperLib.ProbabilityTheory.polyharmonicExitSeries`: discounted $m$-step exit functional and infinite exit-step series, with step-$0$ evaluation, one-step recurrence, endpoint-swap symmetry, exterior congruence, and scalar homogeneity.
- `PaperLib.ProbabilityTheory.polyharmonicHeatKernel_one_eq_gaussian`, `PaperLib.ProbabilityTheory.polyharmonicHeatKernel_one_pos`, `PaperLib.ProbabilityTheory.integral_polyharmonicHeatKernel_one`: explicit Gaussian formula $(4\pi t)^{-1/2} \mathrm{e}^{-x^2/(4t)}$, strict positivity, and unit total mass at $N = 1$.
- `PaperLib.ProbabilityTheory.abs_polyharmonicExitStep_one_le_iterate`, `PaperLib.ProbabilityTheory.sum_range_iterate_polyharmonicKilledOp_one_const_le`, `PaperLib.ProbabilityTheory.summable_polyharmonicExitStep_one_of_bdd`, `PaperLib.ProbabilityTheory.abs_polyharmonicExitSeries_one_le_of_bdd`, `PaperLib.ProbabilityTheory.polyharmonicExitSeries_one_boundary_layer_bound`: exact $N = 1$ sub-Markov comparison, finite partial-sum bound $\le B$, summability, uniform exit-series bound $\le B$, and boundary-layer specialization with constant $1$.
- `PaperLib.ProbabilityTheory.exists_neg_lam_not_summable_polyharmonicExitStep_one`, `PaperLib.ProbabilityTheory.not_integrableOn_polyharmonicHeatKernel_one_mul_exp_pow_four`: sharpness counterexamples showing divergence for $\lambda < 0$ on boundary-layer data and failure of exterior integrability for super-Gaussian growth $\mathrm{e}^{y^4}$.

**Literature-linked results**

- *theorem, close match* — Proves spatial evenness, pointwise kernel estimates, self-similar t^(-1/(2N)) scaling, and basic bounds on killed polyharmonic exit series. (58 declarations; Spitzer 1956; Kreĭn 1962; Lachal 2003)

**Sources**: [Spitzer 1964](https://doi.org/10.1007/978-1-4684-6257-9), *Principles of Random Walk*; [Èskin 2008](https://doi.org/10.1090/mmono/052), *Boundary Value Problems for Elliptic Pseudodifferential Equations*; [Taylor 2011](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I. Basic Theory*; [Spitzer 1956](https://doi.org/10.1090/s0002-9947-1956-0079851-x), *A combinatorial lemma and its application to probability theory*; [Kreĭn 1962](https://doi.org/10.1090/trans2/022/07), *Integral equations on a half-line with kernel depending upon the difference of the arguments*; [Lachal 2003](https://doi.org/10.1214/ejp.v8-178), *Distributions of Sojourn Time, Maximum and Minimum for Pseudo-Processes Governed by Higher-Order Heat-Type Equations*


### Projected Diffusion Generators, Marginal Invariance, and Block Fokker–Planck Adjoints

`PaperLib.Probability.Diffusion.ProjectedDiffusion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/ProjectedDiffusion.lean) · 44 public theorems · 12 definitions · 1,074 lines

This module develops conditional-kernel projections of diffusion coefficients, split-coordinate slow/fast generators and marginal infinitesimal invariance via measure disintegration, block formal $L^2$ Fokker–Planck adjoint operators and kernel-splitting criteria, the Gibbs free-energy logarithmic coordinate derivative identity, and separating `[Nontrivial]` Gaussian witnesses:

1. **Conditional kernel projection of coefficients** (`projectedDrift`, `projectedCovar`): averaging drift and diffusion-matrix coefficients against a Markov kernel $\kappa$, transferring uniform norm bounds, matrix symmetry, uniform ellipticity $\zeta \|v\|_2^2 \le v^\top A v$, and positive semidefiniteness.
2. **Split-coordinate generators and marginal invariance** (`slowDiffusionGenerator`, `fastDiffusionGenerator`): product-space slow and fast multivariate generators, annihilation of $h \circ \mathrm{fst}$ by `fastDiffusionGenerator`, exact disintegration against $\rho = \rho_{\mathrm{fst}} \otimes_{\mathrm{m}} \rho_{\mathrm{cond}}$, and marginal infinitesimal invariance `integral_projectedGenerator_eq_zero_of_invariant`.
3. **Block formal $L^2$ Fokker–Planck adjoints** (`fpAdjointX`, `fpAdjointXY`, `fpAdjointSliceY`, `fpAdjointY`, `fpAdjointFull`): vanishing of the vertical integral of `fpAdjointY`, product-density factorization `fpAdjointY_mul`, and the kernel-splitting equivalence `fpAdjointFull_eq_zero_and_eq_frozen_iff`.
4. **Gibbs free-energy logarithmic derivative** (`coordPartial_log_integral_exp_neg`): differentiation under the integral sign for $\partial_i \log \int \exp(-V(x, y))\,\mathrm{d}\mu(y)$.
5. **Nontrivial two-coordinate Gaussian witnesses** on `(Fin 1 → ℝ) × (Fin 1 → ℝ)`: separable Gaussian stationary witness where both `fpAdjointX` and `fpAdjointY` vanish, and a coupled-drift negative witness where `fpAdjointY ≠ 0`.

**Main declarations**

- `ProbabilityTheory.projectedDrift`, `ProbabilityTheory.norm_projectedDrift_le_of_norm_le`: conditional kernel drift projection and uniform bound transfer.
- `ProbabilityTheory.projectedCovar`, `ProbabilityTheory.isSymm_projectedCovar`, `ProbabilityTheory.dotProduct_projectedCovar_ge`, `ProbabilityTheory.posSemidef_projectedCovar`: conditional kernel covariance projection, symmetry, uniform ellipticity, and positive semidefiniteness preservation.
- `ProbabilityTheory.slowDiffusionGenerator`, `ProbabilityTheory.fastDiffusionGenerator`, `ProbabilityTheory.fastDiffusionGenerator_comp_fst`, `ProbabilityTheory.integral_projectedGenerator_eq_integral_slow`, `ProbabilityTheory.integral_projectedGenerator_eq_zero_of_invariant`: split-coordinate generators, disintegration identity, and marginal infinitesimal invariance.
- `ProbabilityTheory.fpAdjointX`, `ProbabilityTheory.fpAdjointXY`, `ProbabilityTheory.fpAdjointSliceY`, `ProbabilityTheory.fpAdjointY`, `ProbabilityTheory.fpAdjointFull`, `ProbabilityTheory.integral_fpAdjointY_eq_zero`, `ProbabilityTheory.fpAdjointY_mul`, `ProbabilityTheory.fpAdjointFull_eq_zero_and_eq_frozen_iff`: block Fokker–Planck adjoint operators, vertical flux vanishing, product factorization, and kernel-splitting equivalence.
- `ProbabilityTheory.coordPartial_log_integral_exp_neg`: free-energy / Gibbs logarithmic coordinate derivative identity.
- `ProbabilityTheory.separableGaussianPotential`, `ProbabilityTheory.fpAdjointX_separableGaussian`, `ProbabilityTheory.fpAdjointY_separableGaussian`, `ProbabilityTheory.fpAdjointY_coupled_ne_zero`: nontrivial separable and coupled Gaussian witnesses on `(Fin 1 → ℝ) × (Fin 1 → ℝ)`.

**Sources**: [Bogachev, Krylov, Röckner & Shaposhnikov 2015](https://doi.org/10.1090/surv/207), *Fokker–Planck–Kolmogorov Equations*; [Stroock & Varadhan 1997](https://doi.org/10.1007/3-540-28999-2), *Multidimensional Diffusion Processes*; [Pavliotis 2014](https://doi.org/10.1007/978-1-4939-1323-7), *Stochastic Processes and Applications*; [Pardoux & Veretennikov 2001](https://doi.org/10.1214/aop/1015345596), *On the Poisson Equation and Diffusion Approximation. I*


### Classical Propagation of Chaos and Empirical Tightness

`PaperLib.Probability.Diffusion.PropagationOfChaos.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/PropagationOfChaos/Basic.lean) · 14 public theorems · 3 definitions · 1,277 lines

This module establishes Sznitman's classical propagation of chaos on Polish Borel spaces, together with almost-everywhere extensionality of random probability measures, empirical tightness for index-excluding exchangeable arrays, and the joint empirical measure and conditional joint law constructions used in `PaperLib.Probability.Diffusion.PropagationOfChaos.Conditional`, built upon `PaperLib.Probability.Diffusion.PropagationOfChaos.ExchangeableSample` and TauCeti's canonical `TauCeti.Probability.empiricalMeasureOfFintype`.

**Main definitions**

- `PaperLib.ProbabilityTheory.jointEmpiricalMeasure`: joint empirical probability measure `(card κ)⁻¹ ∑ⱼ δ_{(x, yⱼ)} = δ_x ⊗ ((card κ)⁻¹ ∑ⱼ δ_{yⱼ})`.
- `PaperLib.ProbabilityTheory.condJointLaw`: conditional joint law `x ↦ δ_x ⊗ η(x)` associated with a probability kernel `η : α → ProbabilityMeasure β`.

**Main results**

- `PaperLib.ProbabilityTheory.ae_eq_probabilityMeasure_of_forall_integral_ae_eq`, `PaperLib.ProbabilityTheory.isTightMeasureSet_empiricalMeasure_of_excluding`: almost-everywhere extensionality of random probability measures from bounded continuous test integrals, and tightness of empirical-measure laws for index-excluding exchangeable arrays from tightness of a single non-excluded marginal.
- `PaperLib.ProbabilityTheory.jointEmpiricalMeasure_eq_diracProba_prod`, `PaperLib.ProbabilityTheory.condJointLaw_eq_map`, `PaperLib.ProbabilityTheory.measurable_condJointLaw`, `PaperLib.ProbabilityTheory.continuousAt_condJointLaw`: product factorization, pushforward characterization, measurability, and pointwise continuity of joint empirical measures and conditional joint laws.
- `PaperLib.ProbabilityTheory.abs_integral_boundedContinuousFunction_le_norm`, `PaperLib.ProbabilityTheory.tendsto_probabilityMeasure_of_isTightMeasureSet_of_ultrafilter`: uniform integral bound for bounded continuous functions and Prokhorov's ultrafilter convergence criterion on Hausdorff Borel spaces.
- `PaperLib.ProbabilityTheory.tendstoInDistribution_empiricalMeasure_of_pair`, `PaperLib.ProbabilityTheory.tendstoInMeasure_empiricalMeasure_of_pair`, `PaperLib.ProbabilityTheory.tendstoInDistribution_prefix_of_empiricalMeasure`, `PaperLib.ProbabilityTheory.tendstoInDistribution_empiricalMeasure_iff_forall_marginals`: Sznitman's classical propagation of chaos: pairwise (`k = 2`) sufficiency in distribution and in probability (Lévy–Prokhorov metric), empirical-to-`r`-marginal convergence, and full equivalence between empirical-measure convergence to a deterministic law `η` and `r`-marginal convergence to `η^{⊗ Fin r}` for all `r : ℕ`.

**Literature-linked results**

- *theorem, close match* — Establishes Sznitman equivalence between empirical-measure convergence in distribution, pair convergence in probability, and convergence of finite-dimensional k-particle marginals via tightness and ultrafilter compactness. (14 declarations; Sznitman 1991; Fournier & Guillin 2014; Kallenberg 2021)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Sznitman 1991](https://doi.org/10.1007/bfb0085169), *Topics in propagation of chaos*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Fournier & Guillin 2014](https://doi.org/10.1007/s00440-014-0583-7), *On the rate of convergence in Wasserstein distance of the empirical measure*


### Conditional Propagation of Chaos on Polish Borel Spaces

`PaperLib.Probability.Diffusion.PropagationOfChaos.Conditional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/PropagationOfChaos/Conditional.lean) · 13 public theorems · 3 definitions · 1,355 lines

This module establishes conditional propagation of chaos on Polish Borel spaces—strictly generalizing locally compact formulations—for triangular particle arrays coupled to a macro state.

**Main definitions**

- `PaperLib.ProbabilityTheory.IsConvenientArray`: convenient triangular arrays excluding a distinguished index `i₀ n` with almost-everywhere continuous conditional joint law `condJointLaw η ∘ X`.
- `PaperLib.ProbabilityTheory.SatisfiesCondPropagationOfChaos`: conditional propagation of chaos for a convenient triangular array toward a limit `(X, η)`.

**Main results**

- `PaperLib.ProbabilityTheory.IsConvenientArray.isExchangeableExcluding`, `PaperLib.ProbabilityTheory.IsConvenientArray.dependsContinuouslyOn`, `PaperLib.ProbabilityTheory.isConvenientArray_of_ae_continuousAt`: projections and continuity constructor for convenient arrays.
- `PaperLib.ProbabilityTheory.map_triple_eq_bind_of_condIndepFun`: bridge from conditional independence `CondIndepFun` and regular conditional distributions `condDistrib` to the conditional product mixture law `(μ'.map X).bind (x ↦ δ_x ⊗ (η x ⊗ η x))`.
- `PaperLib.ProbabilityTheory.isProbabilityMeasure_bind_dirac_prod_pair`, `PaperLib.ProbabilityTheory.isProbabilityMeasure_bind_dirac_prod_pi`: probability-measure instances for conditional product mixtures.
- `PaperLib.ProbabilityTheory.tendstoInDistribution_jointEmpiricalMeasure_of_triple`, `PaperLib.ProbabilityTheory.tendstoInDistribution_prefix_of_jointEmpiricalMeasure`, `PaperLib.ProbabilityTheory.tendstoInDistribution_jointEmpiricalMeasure_iff_forall_marginals`: conditional propagation of chaos on Polish Borel spaces: triple (`k = 3`, i.e. `(Xn n, Yn n j₁, Yn n j₂)`) sufficiency for `(Xn n, jointEmpiricalMeasure (Xn n) (Yn n)) →ᵈ (X, condJointLaw η ∘ X)`, forward convergence of arbitrary `r`-tuples avoiding `i₀ n`, and full equivalence.

**Literature-linked results**

- *theorem, close match* — Proves convenient-array criteria from almost-sure continuity and establishes equivalence between conditional propagation of chaos, joint empirical-measure weak convergence, and conditional product-law convergence of finite prefixes. (13 declarations; Sznitman 1991; Mischler, Mouhot & Wennberg 2013; Kallenberg 2021)

**Sources**: [Kallenberg 2005](https://doi.org/10.1007/0-387-28861-9), *Probabilistic Symmetries and Invariance Principles*; [Sznitman 1991](https://doi.org/10.1007/bfb0085169), *Topics in propagation of chaos*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Mischler, Mouhot & Wennberg 2013](https://doi.org/10.1007/s00440-013-0542-8), *A new approach to quantitative propagation of chaos for drift, diffusion and jump processes*


### Exponential-Moment Uniform Integrability and Empirical Pairing Weak Convergence

`PaperLib.Probability.Diffusion.PropagationOfChaos.EmpiricalPairing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/PropagationOfChaos/EmpiricalPairing.lean) · 10 public theorems · 1 definitions · 1,082 lines

This module develops exponential-moment uniform integrability criteria, Fatou limit-integrability transfer, and weak convergence of unbounded continuous empirical pairings for propagation of chaos and mean-field limits:

1. **Exponential-Moment Uniform Integrability**: uniform `L¹`, `L²`, and cross-space tail-integral decay from uniform or eventual (`atTop`) exponential moment bounds, together with `MeasureTheory.UniformIntegrable` on finite measure spaces.
2. **Empirical Pairing Weak Convergence**: Fatou limit-integrability transfer for random probability measures and convergence in distribution `(X_n, ∫ φ dν_n) →ᵈ (X, ∫ φ dν)` (single and finite-family vector forms) for unbounded continuous `φ : γ → E` into finite-dimensional normed spaces under uniform tail-integrability.
3. **Examples and Sharpness**: standard Gaussian example of exponential-moment uniform integrability and the escaping-spike counterexample showing that convergence in distribution without uniform integrability fails to preserve expectations.

**Main results**

- `PaperLib.ProbabilityTheory.uniform_moment_and_tail_of_exp_norm_le`: uniform `L¹`, `L²`, and cross-space tail-integral decay from a uniform exponential moment bound.
- `PaperLib.ProbabilityTheory.uniformIntegrable_one_of_exp_norm_le`: `L¹` uniform integrability on a finite measure space from a uniform exponential moment bound.
- `PaperLib.ProbabilityTheory.uniform_tail_of_eventually_exp_norm_le`: uniform tail-integral decay across a sequence from pointwise integrability and an eventual exponential moment bound.
- `PaperLib.ProbabilityTheory.uniformIntegrable_one_of_eventually_exp_norm_le`: `L¹` uniform integrability on a finite measure space from an eventual exponential moment bound.
- `PaperLib.ProbabilityTheory.measurable_probabilityMeasure_integral`: measurability of the empirical pairing `ν ↦ ∫ z, φ z ∂ν` for continuous `φ : γ → E` into a second-countable real normed space.
- `ae_integrable_and_integrable_integral_norm_of_tendstoInDistribution_of_tail` (in `PaperLib.ProbabilityTheory`): Fatou limit-integrability transfer for random probability measures converging in distribution under an eventual tail-integral bound.
- `PaperLib.ProbabilityTheory.tendstoInDistribution_prodMk_integral_of_tail`: convergence in distribution of `(X_n, ∫ φ dν_n)` to `(X, ∫ φ dν)` under uniform tail-integrability.
- `PaperLib.ProbabilityTheory.tendstoInDistribution_prodMk_pi_integral_of_tail`: finite-family vector form of empirical pairing convergence in distribution.
- `PaperLib.ProbabilityTheory.uniformIntegrable_id_gaussianReal`: standard Gaussian example of exponential-moment uniform integrability.
- `PaperLib.ProbabilityTheory.escapingSpike_tendstoInDistribution_zero_and_not_uniformIntegrable`: escaping-spike counterexample showing that weak convergence without uniform integrability fails to preserve expectations.

**Literature-linked results**

- *theorem, close match* — Derives uniform integrability and tail decay from uniform exponential-norm moment bounds, proves weak convergence of random probability measures paired with linear-growth observables, and constructs an escaping-spike sharpness counterexample. (10 declarations; Sznitman 1991; Fournier & Guillin 2014; Kallenberg 2021)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Sznitman 1991](https://doi.org/10.1007/bfb0085169), *Topics in propagation of chaos*; [Fournier & Guillin 2014](https://doi.org/10.1007/s00440-014-0583-7), *On the rate of convergence in Wasserstein distance of the empirical measure*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Non-Vacuity Witnesses for Propagation of Chaos Predicates

`PaperLib.Probability.Diffusion.PropagationOfChaos.Examples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/PropagationOfChaos/Examples.lean) · 12 public theorems · 0 definitions · 264 lines

This module provides positive and negative `[Nontrivial]` witnesses on authentic carriers (`Bool`, `ℝ`) for the exchangeability, continuous-dependence, convenient-array, and conditional propagation of chaos predicates defined in `PaperLib.Probability.Diffusion.PropagationOfChaos.ExchangeableSample` and `PaperLib.Probability.Diffusion.PropagationOfChaos.Conditional`.

**Main results**

- `PaperLib.ProbabilityTheory.exists_isTupleExchangeable_bool`, `PaperLib.ProbabilityTheory.exists_not_isTupleExchangeable_bool`
- `PaperLib.ProbabilityTheory.exists_isJointlyExchangeable_bool`, `PaperLib.ProbabilityTheory.exists_not_isJointlyExchangeable_bool`
- `PaperLib.ProbabilityTheory.exists_isExchangeableExcluding_bool`, `PaperLib.ProbabilityTheory.exists_not_isExchangeableExcluding_bool`
- `PaperLib.ProbabilityTheory.exists_dependsContinuouslyOn_real`, `PaperLib.ProbabilityTheory.exists_not_dependsContinuouslyOn_gaussianReal`
- `PaperLib.ProbabilityTheory.exists_isConvenientArray_bool`, `PaperLib.ProbabilityTheory.exists_not_isConvenientArray_bool`
- `PaperLib.ProbabilityTheory.exists_satisfiesCondPropagationOfChaos_bool`, `PaperLib.ProbabilityTheory.exists_not_satisfiesCondPropagationOfChaos_bool`

**Literature-linked results**

- *theorem, close match* — Constructs positive witnesses and separating counterexamples for tuple exchangeability, joint exchangeability, single-index excluded exchangeability, continuous distributional dependence, convenient arrays, and conditional propagation of chaos. (12 declarations; Sznitman 1991; Diaconis & Freedman 1980)

**Sources**: [Kallenberg 2005](https://doi.org/10.1007/0-387-28861-9), *Probabilistic Symmetries and Invariance Principles*; [Sznitman 1991](https://doi.org/10.1007/bfb0085169), *Topics in propagation of chaos*; [Diaconis & Freedman 1980](https://doi.org/10.1214/aop/1176994663), *Finite Exchangeable Sequences*


### Finite Exchangeability, Sampling With/Without Replacement, and Conditional Slutsky

`PaperLib.Probability.Diffusion.PropagationOfChaos.ExchangeableSample` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/PropagationOfChaos/ExchangeableSample.lean) · 28 public theorems · 4 definitions · 1,279 lines

This module establishes foundational probabilistic tools for finite-population symmetries, uniform sampling with and without replacement from jointly exchangeable arrays, continuous functional dependence, metric and conditional Slutsky theorems, and discrete conditional kernel weak convergence.

**Main definitions**

- `PaperLib.ProbabilityTheory.IsTupleExchangeable`: permutation invariance of the joint law of a family of random variables.
- `PaperLib.ProbabilityTheory.IsJointlyExchangeable`: simultaneous permutation invariance of the joint law of a coupled node-edge array `(X, M)`.
- `PaperLib.ProbabilityTheory.IsExchangeableExcluding`: invariance of `(X, Y)` under permutations fixing a distinguished index `i₀`.
- `PaperLib.ProbabilityTheory.DependsContinuouslyOn`: a.e.-continuous functional dependence of one random variable on another.

**Main results**

- `PaperLib.ProbabilityTheory.IsJointlyExchangeable.isTupleExchangeable`, `PaperLib.ProbabilityTheory.IsJointlyExchangeable.isExchangeableExcluding`, `PaperLib.ProbabilityTheory.IsTupleExchangeable.map_comp_eq_of_injective`, `PaperLib.ProbabilityTheory.IsTupleExchangeable.map_single_eq`, `PaperLib.ProbabilityTheory.IsTupleExchangeable.map_pair_eq`, `PaperLib.ProbabilityTheory.IsJointlyExchangeable.map_comp_eq_of_injective`, `PaperLib.ProbabilityTheory.IsExchangeableExcluding.map_comp_eq_of_injective`, `PaperLib.ProbabilityTheory.IsExchangeableExcluding.map_pair_eq`, `PaperLib.ProbabilityTheory.IsExchangeableExcluding.map_triple_eq`: projection and injective marginal invariance lemmas for exchangeable families.
- `PaperLib.ProbabilityTheory.map_sample_eq_prefix_of_injective`, `PaperLib.ProbabilityTheory.measureReal_not_injective_le`, `PaperLib.ProbabilityTheory.tendstoInDistribution_sample_of_injective`, `PaperLib.ProbabilityTheory.tendstoInDistribution_sample_withReplacement`: exact law equivalence for independent injective (without-replacement) sampling, birthday collision probability bound, and weak-convergence transfer for independent uniform with-replacement sampling.
- `PaperLib.ProbabilityTheory.dependsContinuouslyOn_const`, `PaperLib.ProbabilityTheory.dependsContinuouslyOn_of_continuous`, `PaperLib.ProbabilityTheory.DependsContinuouslyOn.trans`: closure and transitivity of a.e.-continuous functional dependence.
- `PaperLib.ProbabilityTheory.tendstoInDistribution_of_dist_tendsto_zero`: varying-space metric Slutsky perturbation lemma.
- `PaperLib.ProbabilityTheory.tendstoInDistribution_of_dependsContinuouslyOn`: conditional Slutsky theorem lifting marginal pair convergence `(X_n k, Y_n k) →ᵈ (X k, Y k)` and joint convergence `X_n →ᵈ X` to full joint convergence `(X_n, Y_n) →ᵈ (X, Y)` when each `Y k` depends continuously on `X k`.
- `PaperLib.ProbabilityTheory.tendstoInDistribution_prodMk_of_integral_indicator_eq`, `PaperLib.ProbabilityTheory.tendstoInDistribution_prodMk_of_iCondIndepFun`: weak convergence of pairs `(X_n, B_n)` with finite discrete second coordinate controlled by a.e.-continuous conditional probabilities.

**Literature-linked results**

- *theorem, close match* — Establishes injective-tuple marginal invariance, birthday-collision bounds between sampling with and without replacement, Slutsky-type stability of continuous distributional dependence, and finite-prefix limits under conditional independence. (28 declarations; Diaconis & Freedman 1980; Sznitman 1991; Kallenberg 2021)

**Sources**: [Kallenberg 2005](https://doi.org/10.1007/0-387-28861-9), *Probabilistic Symmetries and Invariance Principles*; [Diaconis & Freedman 1980](https://doi.org/10.1214/aop/1176994663), *Finite Exchangeable Sequences*; [Sznitman 1991](https://doi.org/10.1007/bfb0085169), *Topics in propagation of chaos*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Random-Subset Hölder Inequalities and Inverse-Cardinality Moments

`PaperLib.Probability.Diffusion.PropagationOfChaos.RandomHolder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/PropagationOfChaos/RandomHolder.lean) · 26 public theorems · 1 definitions · 1,148 lines

Flags: 1 formalization caveat

This module develops random-subset geometric-mean inequalities and inverse-cardinality moment estimates for interacting particle systems and propagation of chaos on random graphs:

1. **Random-Subset Hölder / AM-GM Inequality**: pointwise AM-GM and exchangeable set-integral / conditional-probability upper bounds on the random geometric mean over a measurable random `Finset I`, together with a conditional-probability integral upper bound.
2. **Inverse-Cardinality Moments**: Hoeffding-type exponential lower-tail concentration and non-asymptotic / `limsup` inverse-cardinality `ℓ`-th moment bounds for both conditionally independent (`iCondIndepFun`) and unconditionally independent (`iIndepSet`) subset indicators.

**Main definitions**

- `PaperLib.ProbabilityTheory.randomSubsetGeomMean`: geometric mean of a family `X : I → Ω → ℝ` over a random finite subset `S : Ω → Finset I`, with empty-product convention `1`.

**Main results**

- `PaperLib.ProbabilityTheory.exp_inv_card_mul_sum_eq_randomSubsetGeomMean`: exact identity between the exponential empirical average over `S ω` and `randomSubsetGeomMean S (exp ∘ Y) ω`.
- `PaperLib.ProbabilityTheory.prod_rpow_inv_card_le_one_add_sum_div_card` and `PaperLib.ProbabilityTheory.randomSubsetGeomMean_le_one_add_sum_div_card`: pointwise AM-GM upper bounds including the empty-subset convention.
- `PaperLib.ProbabilityTheory.measureReal_mem_mul_card_eq_integral_card`: expected subset cardinality under permutation invariance of `(X i, 1_{i ∈ S})`.
- `PaperLib.ProbabilityTheory.integral_randomSubsetGeomMean_le_one_add_card_mul_setIntegral`, `PaperLib.ProbabilityTheory.integral_randomSubsetGeomMean_le_integral_card_mul_cond_add_one`, and `PaperLib.ProbabilityTheory.integral_randomSubsetGeomMean_le_of_decide`: random-subset Hölder / AM-GM bounds in set-integral, conditional-probability, and Boolean-indicator forms.
- `PaperLib.ProbabilityTheory.integral_cond_le_div_of_measureReal_ge`: upper bound on conditional expectations given an event of probability at least `δ > 0`.
- `PaperLib.ProbabilityTheory.measureReal_card_le_half_inter_le_exp_of_iCondIndepFun` and `PaperLib.ProbabilityTheory.measureReal_card_le_half_le_exp_of_iIndepSet`: Hoeffding exponential lower-tail bounds for conditionally and unconditionally independent subset indicators.
- `PaperLib.ProbabilityTheory.setIntegral_div_card_pow_le_measureReal_mul_of_iCondIndepFun`, `PaperLib.ProbabilityTheory.setIntegral_div_card_pow_le_of_iCondIndepFun`, `PaperLib.ProbabilityTheory.setIntegral_div_card_pow_le_of_iCondIndepFun_decide`, and `PaperLib.ProbabilityTheory.integral_div_card_pow_le_of_iIndepSet`: non-asymptotic inverse-cardinality `ℓ`-th moment bounds.
- `PaperLib.ProbabilityTheory.card_mul_le_integral_card` and `PaperLib.ProbabilityTheory.card_mul_le_integral_card_of_condExp`: expected cardinality lower bounds.
- `PaperLib.ProbabilityTheory.limsup_integral_div_card_pow_le_of_iCondIndepFun` and `PaperLib.ProbabilityTheory.limsup_integral_div_card_pow_le_of_iCondIndepFun_decide`: asymptotic `limsup` inverse-cardinality `ℓ`-th moment bounds.

**Literature-linked results**

- *theorem, close match* — Proves weighted AM-GM inequalities for random-subset geometric means, Hoeffding exponential lower-tail bounds for conditionally independent subset indicators, and inverse-power cardinality moment bounds. (26 declarations; Hoeffding 1963; Sznitman 1991; Kallenberg 2021)

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Sznitman 1991](https://doi.org/10.1007/bfb0085169), *Topics in propagation of chaos*; [Hoeffding 1963](https://doi.org/10.1080/01621459.1963.10500830), *Probability Inequalities for Sums of Bounded Random Variables*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Non-Compact Ornstein–Uhlenbeck Witnesses and the Rayleigh Logarithmic Counterexample

`PaperLib.Probability.Diffusion.RayleighSharpness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/RayleighSharpness.lean) · 17 public theorems · 1 definitions · 928 lines

This module establishes non-compact generator-adjoint vanishing for the one-dimensional Ornstein–Uhlenbeck generator `ProbabilityTheory.ornsteinUhlenbeckGenerator` and proves the sharpness of finite-energy carré du champ hypotheses via the two-dimensional radial Ornstein–Uhlenbeck generator and its stationary Rayleigh probability measure, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Ornstein–Uhlenbeck polynomial-growth vanishing**: `ornsteinUhlenbeckGenerator γ μ σ f` is continuous for $f \in C^2(\mathbb{R})$, satisfies $\int_{\mathbb{R}} \mathcal{L}_{\mathrm{OU}}\varphi\,\mathrm{d}\pi_{\gamma,\mu,\sigma} = 0$ for every $\varphi \in C_c^2(\mathbb{R})$, and extends by carré du champ cutoff commutators to all $C^2(\mathbb{R})$ observables whose values and first two derivatives have polynomial growth, including $F(x) = x^2$ with quartic Lyapunov domination $V(x) = 1 + (x - \mu)^4$.
2. **Rayleigh logarithmic sharpness counterexample**: for the two-dimensional radial Ornstein–Uhlenbeck generator `PaperLib.ProbabilityTheory.radialOUGenerator` ($(L_{\mathrm{rad}} f)(r) = \bigl(\frac{1}{2 r} - r\bigr) f'(r) + \frac{1}{2} f''(r)$) and its stationary Rayleigh probability measure `ProbabilityTheory.rayleighMeasure (1 / √2)` ($\mathrm{d}m(r) = 2 r e^{-r^2}\mathbf{1}_{(0, \infty)}(r)\,\mathrm{d}r$), $\int L_{\mathrm{rad}}\varphi\,\mathrm{d}m = 0$ for all $\varphi \in C_c^2(\mathbb{R})$ and both $\log$ and $L_{\mathrm{rad}}(\log)$ belong to $L^1(m)$, yet $\int (L_{\mathrm{rad}} \log)\,\mathrm{d}m = -1 \ne 0$ and $\Gamma_{L_{\mathrm{rad}}}(\log, \log) \notin L^1(m)$.

**Main definitions**

- `PaperLib.ProbabilityTheory.radialOUGenerator`: two-dimensional radial Ornstein–Uhlenbeck differential generator $(L_{\mathrm{rad}} f)(r) = (\frac{1}{2 r} - r) f'(r) + \frac{1}{2} f''(r)$.

**Main results**

- `PaperLib.ProbabilityTheory.continuous_ornsteinUhlenbeckGenerator`, `PaperLib.ProbabilityTheory.integral_ornsteinUhlenbeckGenerator_eq_zero_of_hasCompactSupport`, `PaperLib.ProbabilityTheory.integral_ornsteinUhlenbeckGenerator_eq_zero_of_poly_growth`, `PaperLib.ProbabilityTheory.integral_ornsteinUhlenbeckGenerator_sq_eq_zero`, `PaperLib.ProbabilityTheory.exists_unbounded_ornsteinUhlenbeck_generator_integral_eq_zero`: continuity, compact-support stationarity, polynomial-growth generator-adjoint vanishing, and unbounded quadratic Lyapunov realization for `ProbabilityTheory.ornsteinUhlenbeckGenerator`.
- `PaperLib.ProbabilityTheory.radialOUGenerator_def`, `PaperLib.ProbabilityTheory.radialOUGenerator_eq_diffusionGenerator`, `PaperLib.ProbabilityTheory.radialOUGenerator_apply`, `PaperLib.ProbabilityTheory.radialOUGenerator_const`: definitional and pointwise API for `PaperLib.ProbabilityTheory.radialOUGenerator`.
- `PaperLib.ProbabilityTheory.integral_radialOUGenerator_eq_zero_of_hasCompactSupport`, `PaperLib.ProbabilityTheory.integrable_log_rayleighMeasure`, `PaperLib.ProbabilityTheory.radialOUGenerator_log_of_pos`, `PaperLib.ProbabilityTheory.ae_radialOUGenerator_log_rayleighMeasure`, `PaperLib.ProbabilityTheory.integrable_radialOUGenerator_log_rayleighMeasure`, `PaperLib.ProbabilityTheory.integral_radialOUGenerator_log_rayleighMeasure`, `PaperLib.ProbabilityTheory.integral_radialOUGenerator_log_rayleighMeasure_ne_zero`, `PaperLib.ProbabilityTheory.not_integrable_carreDuChamp_radialOUGenerator_log`: compact-support invariance under `rayleighMeasure (1 / √2)` contrasted with logarithmic integrability, $\int (L_{\mathrm{rad}} \log)\,\mathrm{d}m = -1 \ne 0$, and non-integrability of the carré du champ $\Gamma_{L_{\mathrm{rad}}}(\log, \log)$.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


### Eldan Covariance Dynamics and Rectified Flow Trace-Cube Bounds

`PaperLib.Probability.Diffusion.RectifiedFlow.CovarianceDynamics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/RectifiedFlow/CovarianceDynamics.lean) · 14 public theorems · 0 definitions · 958 lines

This module proves Eldan's differential equations for the expected posterior covariance `∫ u, tiltCov P u s ∂(slLaw P s)` at `s > 0` and `s = 0⁺`, their exact reparametrization along the Rectified Flow channel `rectifiedFlowLaw P t` on `[0, 1)`, the Frobenius norm squared differential identity and trace-cube lower bound, and an explicit symmetric two-point Rademacher example on `EuclideanSpace ℝ (Fin 1)`.

**Main declarations**

- `PaperLib.ProbabilityTheory.hasDerivAt_integral_tiltCov`, `PaperLib.ProbabilityTheory.hasDerivWithinAt_integral_tiltCov_zero`, `PaperLib.ProbabilityTheory.hasDerivAt_integral_trace_tiltCov`, `PaperLib.ProbabilityTheory.hasDerivWithinAt_integral_trace_tiltCov_zero`: Eldan's covariance derivative identities on `(0, ∞)` and at `s = 0⁺`.
- `PaperLib.ProbabilityTheory.integral_rectifiedFlowCondCov_eq_slLaw`, `PaperLib.ProbabilityTheory.hasDerivAt_integral_rectifiedFlowCondCov`, `PaperLib.ProbabilityTheory.hasDerivWithinAt_integral_rectifiedFlowCondCov_zero`, `PaperLib.ProbabilityTheory.hasDerivAt_integral_trace_rectifiedFlowCondCov`, `PaperLib.ProbabilityTheory.hasDerivWithinAt_integral_trace_rectifiedFlowCondCov_zero`: Rectified Flow posterior covariance dynamics on `[0, 1)`.
- `PaperLib.ProbabilityTheory.hasDerivAt_integral_frobenius_sq_tiltCov`, `PaperLib.ProbabilityTheory.deriv_integral_frobenius_sq_tiltCov_ge`, `PaperLib.ProbabilityTheory.hasDerivAt_integral_frobenius_sq_rectifiedFlowCondCov`, `PaperLib.ProbabilityTheory.deriv_integral_frobenius_sq_rectifiedFlowCondCov_ge`: Frobenius norm squared derivative identities and trace-cube lower bounds.
- `PaperLib.ProbabilityTheory.exists_nontrivial_eldan_covariance_dynamics`: explicit symmetric two-point Rademacher example on `EuclideanSpace ℝ (Fin 1)`.

**Sources**: [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*; [Eldan 2013](https://doi.org/10.1007/s00039-013-0214-y), *Thin Shell Implies Spectral Gap Up to Polylog via a Stochastic Localization Scheme*; [Chen 2021](https://doi.org/10.1007/s00039-021-00558-4), *An Almost Constant Lower Bound of the Isoperimetric Coefficient in the KLS Conjecture*


### Metric-Entropy Typical Sets and Posterior Covariance Trace Bounds

`PaperLib.Probability.Diffusion.RectifiedFlow.CoveringCovariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/RectifiedFlow/CoveringCovariance.lean) · 23 public theorems · 4 definitions · 1,109 lines

This module develops metric-entropy typical sets, Gaussian concentration tail bounds, and exponential-quadratic-linear tilt posterior covariance trace bounds on `EuclideanSpace ℝ (Fin d)`:

1. **Metric-entropy typical sets and Gaussian concentration**: given a support set `S` covered by `M` closed balls of radius `ε₀` around `centers : Fin M → EuclideanSpace ℝ (Fin d)`, we construct a greedy disjoint measurable partition `disjointBallCover`, the heavy-cell index finset `heavyCoverIndices`, the Gaussian typical set `gaussianTypicalSet`, and the linear interpolation typical set `rfTypicalSet`. We prove concentration tail bounds under both `stdGaussian` and the interpolation law `(P.prod (stdGaussian _)).map (t • · + (1 - t) • ·)`, together with a finite-cover extraction lemma from `Metric.coveringNumber`.
2. **Posterior covariance trace bound**: for `t ∈ (0, 1)` and `x ∈ rfTypicalSet P S centers ε₀ Λ t`, we bound `Matrix.trace (TauCeti.covMatrix Q_x)` for the exponential-quadratic-linear tilt `Q_x = expQuadLinearTilt P ((t / (1 - t) ^ 2) • x) (t ^ 2 / (1 - t) ^ 2)` via likelihood-ratio truncation across heavy covering cells.

**Main declarations**

- `PaperLib.ProbabilityTheory.disjointBallCover`, `PaperLib.ProbabilityTheory.heavyCoverIndices`, `PaperLib.ProbabilityTheory.gaussianTypicalSet`, `PaperLib.ProbabilityTheory.rfTypicalSet`: typical-set definitions and measurability/disjointness APIs.
- `PaperLib.ProbabilityTheory.measureReal_compl_gaussianTypicalSet_le`, `PaperLib.ProbabilityTheory.measureReal_compl_rfTypicalSet_le`, `PaperLib.ProbabilityTheory.exists_centers_of_coveringNumber_le`: Gaussian and interpolation typical-set concentration bounds and `Metric.minimalCover` center extraction.
- `PaperLib.ProbabilityTheory.trace_covMatrix_expQuadLinearTilt_le_of_mem_rfTypicalSet`, `PaperLib.ProbabilityTheory.trace_covMatrix_expQuadLinearTilt_le_of_supp_eq_one`: posterior covariance trace bounds on `rfTypicalSet`.

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Eldan 2013](https://doi.org/10.1007/s00039-013-0214-y), *Thin Shell Implies Spectral Gap Up to Polylog via a Stochastic Localization Scheme*; [Chen 2021](https://doi.org/10.1007/s00039-021-00558-4), *An Almost Constant Lower Bound of the Isoperimetric Coefficient in the KLS Conjecture*


### Rectified Flow Linear Interpolation Channel, Posterior, and Tweedie Identities

`PaperLib.Probability.Diffusion.RectifiedFlow.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/RectifiedFlow/Defs.lean) · 102 public theorems · 11 definitions · 1,491 lines

Flags: 2 formalization caveats

Foundational probabilistic and differential-analytic framework for the linear interpolation (rectified flow) coupling $X_t = t X_1 + (1 - t) X_0$ between an arbitrary target probability measure $P$ on a finite-dimensional real inner product space $E$ ($X_1 \sim P$) and an independent standard Gaussian source $X_0 \sim \mathrm{stdGaussian}\ E$:

1. **Scale reparametrization and Ornstein--Uhlenbeck reduction**: $\sigma_t = \sqrt{t^2 + (1 - t)^2} > 0$ (`PaperLib.ProbabilityTheory.rectifiedFlowScale`) and $\tilde{\sigma}_t = (1 - t) / \sigma_t$ (`PaperLib.ProbabilityTheory.rectifiedFlowOUSigma`) reduce `PaperLib.ProbabilityTheory.rectifiedFlowInterp` to a rescaled Ornstein--Uhlenbeck channel.
2. **Marginal law, Lebesgue density, and reverse conditional kernel**: `PaperLib.ProbabilityTheory.rectifiedFlowLaw`, `PaperLib.ProbabilityTheory.rectifiedFlowPDF`, `PaperLib.ProbabilityTheory.rectifiedFlowPosterior`, and `PaperLib.ProbabilityTheory.rectifiedFlowPosteriorKernel`, with Lebesgue density representation, strict positivity, smoothness, and `condDistrib` disintegration.
3. **Posterior mean, posterior covariance matrix, true velocity, and score**: `PaperLib.ProbabilityTheory.rectifiedFlowCondMean`, `PaperLib.ProbabilityTheory.rectifiedFlowCondCov`, `PaperLib.ProbabilityTheory.rectifiedFlowVelocity`, and `PaperLib.ProbabilityTheory.rectifiedFlowScore`.
4. **First- and second-order Tweedie identities and smoothness**: affine bridges between $\mu_{1|t}(x)$, $v_t(x)$, and $s_t(x)$ for $t \in (0, 1)$, Fr\'echet derivative formulas expressing $D\mu_{1|t}(x)$, $Dv_t(x)$, and $Ds_t(x)$ via $\mathrm{Cov}_{1|t}(x)$, and $C^2$ regularity.
5. **Non-vacuity witnesses**: exact closed-form evaluations for $P = \mathrm{stdGaussian}$ and $P = \delta_0$.

**Main declarations**

- `PaperLib.ProbabilityTheory.rectifiedFlowScale`, `PaperLib.ProbabilityTheory.rectifiedFlowOUSigma`, `PaperLib.ProbabilityTheory.rectifiedFlowInterp`, `PaperLib.ProbabilityTheory.rectifiedFlowInterp_eq_smul_ouPerturb`.
- `PaperLib.ProbabilityTheory.rectifiedFlowLaw`, `PaperLib.ProbabilityTheory.rectifiedFlowPDF`, `PaperLib.ProbabilityTheory.rectifiedFlowLaw_eq_withDensity`, `PaperLib.ProbabilityTheory.rectifiedFlowPDF_pos`, `PaperLib.ProbabilityTheory.contDiff_rectifiedFlowPDF`.
- `PaperLib.ProbabilityTheory.rectifiedFlowPosterior`, `PaperLib.ProbabilityTheory.rectifiedFlowPosteriorKernel`, `PaperLib.ProbabilityTheory.rectifiedFlowPosterior_eq_expQuadLinearTilt`, `PaperLib.ProbabilityTheory.rectifiedFlowPosterior_zero`, `PaperLib.ProbabilityTheory.condDistrib_fst_rectifiedFlowInterp_ae_eq`.
- `PaperLib.ProbabilityTheory.rectifiedFlowCondMean`, `PaperLib.ProbabilityTheory.rectifiedFlowCondCov`, `PaperLib.ProbabilityTheory.rectifiedFlowVelocity`, `PaperLib.ProbabilityTheory.rectifiedFlowScore`, `PaperLib.ProbabilityTheory.posSemidef_rectifiedFlowCondCov`, `PaperLib.ProbabilityTheory.isHermitian_rectifiedFlowCondCov`.
- `PaperLib.ProbabilityTheory.rectifiedFlowCondMean_eq_score`, `PaperLib.ProbabilityTheory.rectifiedFlowVelocity_eq_score`, `PaperLib.ProbabilityTheory.hasFDerivAt_rectifiedFlowCondMean`, `PaperLib.ProbabilityTheory.hasFDerivAt_rectifiedFlowVelocity`, `PaperLib.ProbabilityTheory.fderiv_rectifiedFlowVelocity`, `PaperLib.ProbabilityTheory.hasFDerivAt_rectifiedFlowScore`, `PaperLib.ProbabilityTheory.fderiv_rectifiedFlowScore`, `PaperLib.ProbabilityTheory.contDiff_rectifiedFlowCondMean`, `PaperLib.ProbabilityTheory.contDiff_rectifiedFlowVelocity`, `PaperLib.ProbabilityTheory.contDiff_rectifiedFlowScore`.

**Sources**: [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*; [Benamou & Brenier 2000](https://doi.org/10.1007/s002110050002), *A computational fluid mechanics solution to the Monge-Kantorovich mass transfer problem*; [Efron 2011](https://doi.org/10.1198/jasa.2011.tm11181), *Tweedie's Formula and Selection Bias*; [Eldan 2013](https://doi.org/10.1007/s00039-013-0214-y), *Thin Shell Implies Spectral Gap Up to Polylog via a Stochastic Localization Scheme*; [Stein 1981](https://doi.org/10.1214/aos/1176345632), *Estimation of the Mean of a Multivariate Normal Distribution*


### Stochastic Localization Law, Disintegration, and Fokker–Planck Generator

`PaperLib.Probability.Diffusion.RectifiedFlow.FokkerPlanck` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/RectifiedFlow/FokkerPlanck.lean) · 14 public theorems · 3 definitions · 768 lines

Flags: 1 formalization caveat

This module constructs the Gaussian-smoothed stochastic localization density (`slDensity`), marginal law (`slLaw`), and time-dependent expectation (`slExpectation`) on `EuclideanSpace ℝ ι`, proves the posterior disintegration identity `integral_tiltRatio_slLaw`, and establishes the Fokker–Planck generator derivative `hasDerivAt_slExpectation` for bounded-support measures under standard Lean axioms.

**Main declarations**

- `PaperLib.ProbabilityTheory.slDensity`, `PaperLib.ProbabilityTheory.slLaw`, `PaperLib.ProbabilityTheory.slExpectation`: stochastic localization density, marginal probability law, and expectation functional.
- `PaperLib.ProbabilityTheory.slDensity_eq_integral`, `PaperLib.ProbabilityTheory.slDensity_pos`, `PaperLib.ProbabilityTheory.slLaw_eq_withDensity`, `PaperLib.ProbabilityTheory.integrable_slDensity`, `PaperLib.ProbabilityTheory.integral_tiltRatio_slLaw`: Gaussian convolution density and disintegration.
- `PaperLib.ProbabilityTheory.hasDerivAt_slExpectation`: Fokker–Planck generator differentiation formula.

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Eldan 2013](https://doi.org/10.1007/s00039-013-0214-y), *Thin Shell Implies Spectral Gap Up to Polylog via a Stochastic Localization Scheme*; [Chen 2021](https://doi.org/10.1007/s00039-021-00558-4), *An Almost Constant Lower Bound of the Isoperimetric Coefficient in the KLS Conjecture*; [Otto & Villani 2000](https://doi.org/10.1006/jfan.1999.3557), *Generalization of an Inequality by Talagrand and Links with the Logarithmic Sobolev Inequality*


### Multivariate Gaussian Stein Identities and Rectified Flow Score-Error Bounds

`PaperLib.Probability.Diffusion.RectifiedFlow.SteinScoreError` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/RectifiedFlow/SteinScoreError.lean) · 5 public theorems · 0 definitions · 1,294 lines

This module proves the coordinatewise first-order Gaussian Stein integration-by-parts identity, the second-moment multivariate Gaussian Stein identity for `⟪z, h z⟫_ℝ ^ 2`, and the conditional posterior score-error bound for `C²` vector fields under linear Gaussian interpolation `X_t = t X_1 + (1 - t) Z` on `EuclideanSpace ℝ (Fin d)`.

**Main declarations**

- `PaperLib.ProbabilityTheory.integral_coord_mul_stdGaussian`: coordinatewise first-order Gaussian Stein identity on `EuclideanSpace ℝ (Fin d)`.
- `PaperLib.ProbabilityTheory.integral_inner_sq_stdGaussian_eq_stein`, `PaperLib.ProbabilityTheory.integral_inner_sq_stdGaussian_eq_stein_of_bounded`: second-moment multivariate Gaussian Stein vector-field identity.
- `PaperLib.ProbabilityTheory.abs_integral_rectifiedFlow_residual_inner_le`, `PaperLib.ProbabilityTheory.abs_integral_rectifiedFlow_residual_inner_le_of_bounded`: conditional posterior score-error inequality under `rectifiedFlowLaw P t`.

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Stein 1981](https://doi.org/10.1214/aos/1176345632), *Estimation of the Mean of a Multivariate Normal Distribution*; [Efron 2011](https://doi.org/10.1198/jasa.2011.tm11181), *Tweedie's Formula and Selection Bias*


### Exponential-Quadratic-Linear Tilt Calculus and Backward Heat Identities

`PaperLib.Probability.Diffusion.RectifiedFlow.TiltCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/RectifiedFlow/TiltCalculus.lean) · 51 public theorems · 7 definitions · 1,425 lines

Flags: 1 formalization caveat

This module develops the multivariate tilt-moment calculus for exponential-quadratic-linear tilted probability measures `expQuadLinearTilt P u s` on `EuclideanSpace ℝ ι`:

1. **Posterior tilt moments and coordinate derivatives**: defines `tiltMean`, `tiltCov`, `eucCoordPartial`, and Euclidean `laplacian`, establishing symmetry, positive semidefiniteness, and Frobenius/trace-cube matrix inequalities (`sum_sq_le_trace_sq_of_posSemidef`, `trace_pow_three_bounds_of_posSemidef`).
2. **Unnormalized tilt functionals and backward heat equation**: defines `tiltUnnorm` and proves spatial/temporal differentiability and the backward heat equations `∂_s tiltUnnorm P h u s = -(1 / 2) Δ_u tiltUnnorm P h u s` and `∂_s expQuadPartition P u s = -(1 / 2) Δ_u expQuadPartition P u s` for `s > 0`.
3. **Posterior ratios, third central moments, and Fokker--Planck generator identities**: defines `tiltRatio`, proves `∂_{u_k} tiltMean_i = tiltCov_{i, k}` and `∂_{u_k} tiltCov_{i, j} = E[(X_i - μ_i)(X_j - μ_j)(X_k - μ_k)]`, and establishes the pointwise Fokker--Planck generator identities `generator_tiltMean_apply` (`= 0`) and `generator_tiltCov_apply` (`= -(tiltCov ^ 2) i j`).

**Main declarations**

- `PaperLib.ProbabilityTheory.tiltMean`, `PaperLib.ProbabilityTheory.tiltCov`, `PaperLib.ProbabilityTheory.eucCoordPartial`, `PaperLib.ProbabilityTheory.laplacian`, `PaperLib.ProbabilityTheory.tiltUnnorm`, `PaperLib.ProbabilityTheory.tiltRatio`.
- `PaperLib.ProbabilityTheory.sum_sq_le_trace_sq_of_posSemidef`, `PaperLib.ProbabilityTheory.trace_pow_three_bounds_of_posSemidef`, `PaperLib.ProbabilityTheory.trace_tiltCov_le_integral_norm_sub_sq`.
- `PaperLib.ProbabilityTheory.hasDerivAt_tiltUnnorm_eq_neg_half_laplacian`, `PaperLib.ProbabilityTheory.hasDerivAt_expQuadPartition`, `PaperLib.ProbabilityTheory.eucCoordPartial_tiltMean`, `PaperLib.ProbabilityTheory.eucCoordPartial_tiltCov`.
- `PaperLib.ProbabilityTheory.generator_tiltMean_apply`, `PaperLib.ProbabilityTheory.generator_tiltCov_apply`.

**Sources**: [Ambrosio, Gigli & Savaré 2008](https://doi.org/10.1007/978-3-7643-8722-8), *Gradient Flows*; [Eldan 2013](https://doi.org/10.1007/s00039-013-0214-y), *Thin Shell Implies Spectral Gap Up to Polylog via a Stochastic Localization Scheme*; [Efron 2011](https://doi.org/10.1198/jasa.2011.tm11181), *Tweedie's Formula and Selection Bias*; [Chen 2021](https://doi.org/10.1007/s00039-021-00558-4), *An Almost Constant Lower Bound of the Isoperimetric Coefficient in the KLS Conjecture*


### Reflected Brownian Motion and the Skorokhod Problem on Smooth Domains

`PaperLib.Probability.Diffusion.ReflectedBrownianMotion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/ReflectedBrownianMotion.lean) · 54 public theorems · 8 definitions · 1,162 lines

Flags: 1 formalization caveat

This module formulates the Stroock–Varadhan Neumann submartingale problem (`IsReflectedBrownianPathLaw`) and the Lions–Sznitman Skorokhod stochastic differential equation realization (`HasSkorokhodRealization`) on `EuclideanSpace ℝ (Fin d)`, establishes homogeneous Neumann martingale consequences, translation invariance, flat-boundary coordinate Brownian projections, and sharpness witnesses, proves the Stroock–Varadhan existence-and-uniqueness and Lions–Sznitman Skorokhod realization theorems on uniformly $C^{2,\alpha}$ defining-function domains, and derives the canonical selector `reflectedBrownianPathLaw` and its equivariance API.

**Main declarations**

- `ProbabilityTheory.euclPathAddConst`, `ProbabilityTheory.euclPathCoord`, `ProbabilityTheory.IsReflectedBrownianPathLaw`, `ProbabilityTheory.isReflectedBrownianPathLaw_iff`, `ProbabilityTheory.IsReflectedBrownianPathLaw.martingale_of_neumann`, `ProbabilityTheory.IsReflectedBrownianPathLaw.integral_dynkin_eq_zero_of_neumann`, `ProbabilityTheory.IsReflectedBrownianPathLaw.shift`, `ProbabilityTheory.reflectedBrownianPathLaw`.
- `ProbabilityTheory.stieltjesOfMonotonePath`, `ProbabilityTheory.HasSkorokhodRealization`, `ProbabilityTheory.hasSkorokhodRealization_iff`, `ProbabilityTheory.HasSkorokhodRealization.map_coord_eq_wienerPathLaw_of_normal_zero`.
- `ProbabilityTheory.isReflectedBrownianPathLaw_empty`, `ProbabilityTheory.existsUnique_isReflectedBrownianPathLaw_empty`, `ProbabilityTheory.reflectedBrownianPathLaw_empty`, `ProbabilityTheory.realToFin1Path`, `ProbabilityTheory.fin1WienerPathLaw`, `ProbabilityTheory.isReflectedBrownianPathLaw_univ_fin1`, `ProbabilityTheory.hasSkorokhodRealization_univ_fin1`, `ProbabilityTheory.isReflectedBrownianPathLaw_constPathLaw_fin0`, `ProbabilityTheory.not_isReflectedBrownianPathLaw_constPathLaw_univ`, `ProbabilityTheory.not_isReflectedBrownianPathLaw_fin1WienerPathLaw_halfSpace`.
- `ProbabilityTheory.existsUnique_isReflectedBrownianPathLaw`, `ProbabilityTheory.hasSkorokhodRealization_of_isReflectedBrownianPathLaw`, `ProbabilityTheory.isReflectedBrownianPathLaw_reflectedBrownianPathLaw`, `ProbabilityTheory.eq_reflectedBrownianPathLaw_of_isReflectedBrownianPathLaw`, `ProbabilityTheory.eq_of_isReflectedBrownianPathLaw`, `ProbabilityTheory.hasSkorokhodRealization_reflectedBrownianPathLaw`, `ProbabilityTheory.reflectedBrownianPathLaw_image_add_right`, `ProbabilityTheory.reflectedBrownianPathLaw_add_eq_map`, `ProbabilityTheory.map_coord_reflectedBrownianPathLaw_eq_wienerPathLaw`.

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Stroock & Varadhan 1971](https://doi.org/10.1002/cpa.3160240206), *Diffusion processes with boundary conditions*; [Lions & Sznitman 1984](https://doi.org/10.1002/cpa.3160370408), *Stochastic differential equations with reflecting boundary conditions*; [Watanabe 1971](https://doi.org/10.1215/kjm/1250523692), *On stochastic differential equations for multi-dimensional diffusion processes with boundary conditions*


### Weighted Sobolev $H^1(\mu)$, Positive-Time De Bruijn Dissipation, and Entropy Decay

`PaperLib.Probability.Diffusion.ReflectedLangevin.EntropyDissipation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/ReflectedLangevin/EntropyDissipation.lean) · 8 public theorems · 2 definitions · 1,139 lines

This module develops the weighted Sobolev space $H^1(\mu)$, positive-time de Bruijn Fisher-information dissipation, exponential relative-entropy decay under logarithmic Sobolev inequalities, and an initial-time square-root regularity counterexample (proved under standard Lean axioms):

1. **Weighted Sobolev space $H^1(\mu)$ via $C^1_c$ closure** (`PaperLib.MeasureTheory.MemSobolevH1`, `PaperLib.MeasureTheory.memSobolevH1_of_contDiff_hasCompactSupport`, `PaperLib.MeasureTheory.memSobolevH1_of_contDiff`, `PaperLib.MeasureTheory.logSobolev_memSobolevH1_of_hasCompactSupport`): $C^1_c(\mathbb{R}^d)$ approximability of `(f, g)` in $L^2(\mu) \times L^2(\mu; \mathbb{R}^d)$, density of $C^1 \cap H^1(\mu)$, and extension of $C^1_c$ logarithmic Sobolev inequalities to arbitrary `(f, g) ∈ H^1(\mu)` with automatic `f^2 log (f^2) ∈ L^1(\mu)` integrability.
2. **Positive-time $H^1(\mu)$ de Bruijn dissipation and relative-entropy decay** (`PaperLib.ProbabilityTheory.HasPositiveTimeDeBruijn`, `PaperLib.ProbabilityTheory.klDiv_comp_le_two_rho_of_hasPositiveTimeDeBruijn`, `PaperLib.ProbabilityTheory.klDiv_comp_le_of_hasPositiveTimeDeBruijn`): sharp $e^{-2\rho t}$ and $e^{-\rho t}$ Kullback–Leibler decay for all initial probability measures $\nu_0$ (including $\mathrm{klDiv}(\nu_0, \mu) = \infty$), proved via data-processing monotonicity on $(0, t]$, integral Grönwall on $[a, t]$, and the $a \downarrow 0$ limit.
3. **Initial-time square-root regularity counterexample** (`PaperLib.ProbabilityTheory.exists_klDiv_lt_top_and_not_memSobolevH1_sqrt`): discontinuous density $h_0 = 2 \cdot \mathbf{1}_{(0, 1)}$ against uniform probability measure on $(-1, 1)$ with $\mathrm{klDiv}(h_0 \mu, \mu) = \log 2 < \infty$ whose square root $\sqrt{h_0}$ admits no weak gradient in $H^1(\mu)$, illustrating why square-root $H^1(\mu)$ regularity in positive-time de Bruijn dissipation is restricted to strictly positive times $s > 0$.

**Main definitions**

- `PaperLib.MeasureTheory.MemSobolevH1`.
- `PaperLib.ProbabilityTheory.HasPositiveTimeDeBruijn`.

**Main results**

- `PaperLib.MeasureTheory.memSobolevH1_of_contDiff_hasCompactSupport`, `PaperLib.MeasureTheory.memSobolevH1_of_contDiff`, `PaperLib.MeasureTheory.logSobolev_memSobolevH1_of_hasCompactSupport`.
- `PaperLib.ProbabilityTheory.klDiv_comp_le_two_rho_of_hasPositiveTimeDeBruijn`, `PaperLib.ProbabilityTheory.klDiv_comp_le_of_hasPositiveTimeDeBruijn`.
- `PaperLib.ProbabilityTheory.exists_klDiv_lt_top_and_not_memSobolevH1_sqrt`.

**Sources**: [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*; [Otto & Villani 2000](https://doi.org/10.1006/jfan.1999.3557), *Generalization of an Inequality by Talagrand and Links with the Logarithmic Sobolev Inequality*; [Stam 1959](https://doi.org/10.1016/s0019-9958(59)90348-1), *Some inequalities satisfied by the quantities of information of Fisher and Shannon*


### Convex Normal Cones, Constrained Gibbs Laws, and Local-Time Synchronous Coupling

`PaperLib.Probability.Diffusion.ReflectedLangevin.SynchronousCoupling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/ReflectedLangevin/SynchronousCoupling.lean) · 33 public theorems · 5 definitions · 815 lines

This module develops the normal-cone closure, gradient monotonicity, constrained Boltzmann–Gibbs normalization, integral Grönwall inequality, and local-time synchronous-coupling Wasserstein contraction theory for reflected overdamped Langevin diffusions on convex domains:

1. **Normal-cone closure and gradient monotonicity** (`PaperLib.Optimization.normalCone_subset_closure`, `PaperLib.Optimization.inner_sub_nonneg_of_mem_normalCone_closure`, `PaperLib.StrongConvexOn.inner_gradient_sub_ge`): closure persistence of `Optimization.normalCone` and $\rho$-monotonicity of Fréchet gradients of `StrongConvexOn` potentials on convex sets.
2. **Constrained Boltzmann–Gibbs probability laws** (`PaperLib.ProbabilityTheory.constrainedPartitionFun`, `PaperLib.ProbabilityTheory.constrainedGibbsMeasure`, `PaperLib.ProbabilityTheory.integrableOn_exp_neg_of_strongConvexOn`, `PaperLib.ProbabilityTheory.constrainedPartitionFun_pos_of_strongConvexOn`, `PaperLib.ProbabilityTheory.isProbabilityMeasure_constrainedGibbsMeasure`, `PaperLib.ProbabilityTheory.constrainedGibbsMeasure_compl_eq_zero`, `PaperLib.ProbabilityTheory.constrainedGibbsMeasure_closure_compl_eq_zero`): Gaussian-dominated integrability, strict positivity of the partition function, probability normalization, and support concentration on `S` and `closure S`.
3. **Euclidean $L^p$ Kantorovich–Wasserstein functional and `TauCeti.wassersteinEDist` bridge** (`PaperLib.ProbabilityTheory.IsEuclideanCoupling`, `PaperLib.ProbabilityTheory.euclideanWassersteinDist`, `PaperLib.ProbabilityTheory.euclideanWassersteinDist_eq_wassersteinEDist`).
4. **Integral Grönwall inequality and local-time synchronous coupling contraction** (`PaperLib.ProbabilityTheory.le_mul_exp_of_continuousOn_integral_sub_le`, `PaperLib.ProbabilityTheory.IsLocalTimeSynchronousCoupling`, `PaperLib.ProbabilityTheory.synchronousCoupling_norm_le_of_localTime`, `PaperLib.ProbabilityTheory.euclideanWassersteinDist_map_pair_le_of_synchronousCoupling`, `PaperLib.ProbabilityTheory.euclideanWassersteinDist_comp_le_of_synchronousCoupling`): pathwise contraction $\|X_t - Y_t\| \le e^{-\rho t}\|X_0 - Y_0\|$ under boundary local-time normal reflection and global $W_p$ contraction for Markov kernel families extended outside `closure S` via `Optimization.metricProj (closure S)`.

**Main definitions**

- `PaperLib.ProbabilityTheory.constrainedPartitionFun`, `PaperLib.ProbabilityTheory.constrainedGibbsMeasure`.
- `PaperLib.ProbabilityTheory.IsEuclideanCoupling`, `PaperLib.ProbabilityTheory.euclideanWassersteinDist`.
- `PaperLib.ProbabilityTheory.IsLocalTimeSynchronousCoupling`.

**Main results**

- `PaperLib.Optimization.normalCone_subset_closure`, `PaperLib.Optimization.inner_sub_nonneg_of_mem_normalCone_closure`, `PaperLib.StrongConvexOn.inner_gradient_sub_ge`.
- `PaperLib.ProbabilityTheory.integrableOn_exp_neg_of_strongConvexOn`, `PaperLib.ProbabilityTheory.constrainedPartitionFun_pos_of_strongConvexOn`, `PaperLib.ProbabilityTheory.isProbabilityMeasure_constrainedGibbsMeasure`, `PaperLib.ProbabilityTheory.constrainedGibbsMeasure_compl_eq_zero`, `PaperLib.ProbabilityTheory.constrainedGibbsMeasure_closure_compl_eq_zero`.
- `PaperLib.ProbabilityTheory.euclideanWassersteinDist_eq_wassersteinEDist`.
- `PaperLib.ProbabilityTheory.le_mul_exp_of_continuousOn_integral_sub_le`, `PaperLib.ProbabilityTheory.synchronousCoupling_norm_le_of_localTime`, `PaperLib.ProbabilityTheory.euclideanWassersteinDist_map_pair_le_of_synchronousCoupling`, `PaperLib.ProbabilityTheory.euclideanWassersteinDist_comp_le_of_synchronousCoupling`.

**Sources**: [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Tanaka 1979](https://doi.org/10.32917/hmj/1206135203), *Stochastic differential equations with reflecting boundary condition in convex regions*; [Lions & Sznitman 1984](https://doi.org/10.1002/cpa.3160370408), *Stochastic differential equations with reflecting boundary conditions*; [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*


### Deterministic Contractive Semigroups, Weyl Chambers, and Wasserstein Bounds

`PaperLib.Probability.Diffusion.ReflectedLangevin.WassersteinExamples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/ReflectedLangevin/WassersteinExamples.lean) · 8 public theorems · 2 definitions · 306 lines

Under standard Lean axioms, this module develops closed type-$A_{d-1}$ Weyl chambers, the deterministic exponential-contractive transition semigroup $P^{\mathrm{det},\rho}_t(x, \cdot) = \delta_{e^{-\rho t} x}$, its `ProbabilityTheory.IsMarkovSemigroup`, Dirac stationarity, and Weyl-chamber invariance properties, unconditional $L^p$ Kantorovich–Wasserstein contraction for $\rho \ge 0$, and an explicit $W_2$-expansive counterexample demonstrating necessity of $\rho \ge 0$:

1. **Closed Weyl chamber and nonnegative cone invariance** (`PaperLib.ProbabilityTheory.closedWeylChamber`, `PaperLib.ProbabilityTheory.smul_mem_closedWeylChamber`): non-increasing coordinate cone `{x ∈ ℝ^d | ∀ i j, i ≤ j → x j ≤ x i}` preserved under nonnegative scalar multiplication.
2. **Deterministic contractive transition semigroup** (`PaperLib.ProbabilityTheory.detContractiveSemigroup`, `PaperLib.ProbabilityTheory.isMarkovSemigroup_detContractiveSemigroup`): kernel family `P^{det, ρ}_t = Kernel.deterministic (x ↦ exp (-ρ * t) • x)` for `t ≥ 0` and `Kernel.id` for `t < 0`, realizing `ProbabilityTheory.IsMarkovSemigroup`, leaving `Measure.dirac 0` stationary, and preserving `closedWeylChamber d`.
3. **Unconditional $W_p$ contraction and negative-curvature counterexample** (`PaperLib.ProbabilityTheory.euclideanWassersteinDist_detContractiveSemigroup_le`, `PaperLib.ProbabilityTheory.exists_expansive_wasserstein_of_neg_strongConvex`): $e^{-\rho t}$ contraction in `euclideanWassersteinDist p` (`ρ ≥ 0`, `p ≥ 1`, `t ≥ 0`) via `euclideanWassersteinDist_comp_le_of_synchronousCoupling` with quadratic potential `U(x) = (ρ / 2) * ‖x‖ ^ 2` on `Set.univ`, together with strict $W_2$ expansion on `EuclideanSpace ℝ (Fin 1)` when $\rho = -1 < 0$.

**Main definitions**

- `PaperLib.ProbabilityTheory.closedWeylChamber`.
- `PaperLib.ProbabilityTheory.detContractiveSemigroup`.

**Main results**

- `PaperLib.ProbabilityTheory.mem_closedWeylChamber_iff`, `PaperLib.ProbabilityTheory.smul_mem_closedWeylChamber`.
- `PaperLib.ProbabilityTheory.detContractiveSemigroup_zero`, `PaperLib.ProbabilityTheory.detContractiveSemigroup_of_neg`, `PaperLib.ProbabilityTheory.detContractiveSemigroup_apply_of_nonneg`.
- `PaperLib.ProbabilityTheory.isMarkovSemigroup_detContractiveSemigroup`.
- `PaperLib.ProbabilityTheory.euclideanWassersteinDist_detContractiveSemigroup_le`.
- `PaperLib.ProbabilityTheory.exists_expansive_wasserstein_of_neg_strongConvex`.

**Sources**: [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*; [Tanaka 1979](https://doi.org/10.32917/hmj/1206135203), *Stochastic differential equations with reflecting boundary condition in convex regions*; [Lions & Sznitman 1984](https://doi.org/10.1002/cpa.3160370408), *Stochastic differential equations with reflecting boundary conditions*


### Reflected Piecewise-Continuous SDEs via Time-Changed Skorokhod Reflection

`PaperLib.Probability.Diffusion.ReflectedPiecewiseSDE` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/ReflectedPiecewiseSDE.lean) · 17 public theorems · 2 definitions · 1,499 lines

This module constructs weak reflected diffusions `R_t = Q(Y_{α_t})` solving one-dimensional upper-barrier reflected SDEs with compactly supported piecewise-continuous drift `μ` and uniformly elliptic piecewise-continuous volatility `σ` on `(ℕ → C(unitInterval, ℝ), stdWienerInfinitePi)`, building on `PaperLib.Probability.Diffusion.TimeChangeIto` and `PaperLib.Probability.StochasticCalculus.ItoFormula.CadlagMeyerIto`:

1. **Pathwise definitions and adaptedness (`PaperLib.ProbabilityTheory`)**: `timeChangedReflectedProcess`, `timeChangedReflectedRegulator`, continuity, monotonicity, upper barrier bound `R_t ≤ b`, strong adaptedness to `reflectedSDEFiltration`, and flat-off regulator constancy `timeChangedReflectedRegulator_eq_of_lt_Ioo`.
2. **Reflected piecewise SDE realization**: `IsCompactPiecewiseSDE.ae_timeChangedReflectedProcess_sde` via `itoIntegral_timeChanged_comp_ae_eq`, the `C¹` piecewise-`C²` Meyer–Itô formula, and zero occupation time on `Q(Y_u)`.
3. **Lower-barrier hitting time and exponential Lyapunov bound**: `IsCompactPiecewiseSDE.isStoppingTime_hitting_timeChangedReflectedProcess` and finite expected hitting time `IsCompactPiecewiseSDE.lintegral_hittingTime_timeChangedReflectedProcess_le`.

**Main declarations**

- `PaperLib.ProbabilityTheory.timeChangedReflectedProcess`, `PaperLib.ProbabilityTheory.timeChangedReflectedRegulator`
- `PaperLib.ProbabilityTheory.IsCompactPiecewiseSDE.timeChangedReflectedRegulator_eq_of_lt_Ioo`
- `PaperLib.ProbabilityTheory.IsCompactPiecewiseSDE.stronglyAdapted_timeChangedReflectedProcess`
- `PaperLib.ProbabilityTheory.IsCompactPiecewiseSDE.stronglyAdapted_timeChangedReflectedRegulator`
- `PaperLib.ProbabilityTheory.IsCompactPiecewiseSDE.ae_timeChangedReflectedProcess_sde`
- `PaperLib.ProbabilityTheory.IsCompactPiecewiseSDE.` `isStoppingTime_hitting_timeChangedReflectedProcess`
- `PaperLib.ProbabilityTheory.IsCompactPiecewiseSDE.` `lintegral_hittingTime_timeChangedReflectedProcess_le`

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Lions & Sznitman 1984](https://doi.org/10.1002/cpa.3160370408), *Stochastic differential equations with reflecting boundary conditions*; [Kruk, Lehoczky, Ramanan & Shreve 2007](https://doi.org/10.1214/009117906000000890), *An explicit formula for the Skorokhod map on [0, a]*; [Lamperti 1964](https://doi.org/10.1215/kjm/1250524711), *A simple construction of certain diffusion processes*


### Early-Stopping Regularity and Relative-Stepsize Grids for Discretized Reverse-OU

`PaperLib.Probability.Diffusion.ReverseOUConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/ReverseOUConvergence.lean) · 8 public theorems · 2 definitions · 867 lines

This module proves $L^1$-translation modulus propagation for Gaussian reverse-OU transitions, derives the unconditional $O(\sqrt{t_0})$ early-stopping total-variation estimate for compactly supported $L^1$-regular distributions, defines relative step-size admissible grids (`PaperLib.ProbabilityTheory.IsAdmissibleOUGrid`), and constructs explicit two-phase exponential-then-linear grids (`PaperLib.ProbabilityTheory.exists_admissible_ouTimeGrid`) under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `PaperLib.ProbabilityTheory.HasL1TranslationModulus`, `PaperLib.ProbabilityTheory.HasL1TranslationModulus.isFiniteMeasure`, `PaperLib.ProbabilityTheory.hasL1TranslationModulus_bind_ouReverseStepKernel`, `PaperLib.ProbabilityTheory.probTvDist_ouMarginal_le_of_hasL1TranslationModulus`: $L^1$-translation modulus, Gaussian-mixture smoothing bound, and unconditional early-stopping total-variation estimate.
- `PaperLib.ProbabilityTheory.IsAdmissibleOUGrid`, `PaperLib.ProbabilityTheory.IsAdmissibleOUGrid.succ_le_one_add_mul`, `PaperLib.ProbabilityTheory.IsAdmissibleOUGrid.succ_le_two_mul`, `PaperLib.ProbabilityTheory.exists_admissible_ouTimeGrid`: relative step-size admissible time grids and two-phase exponential-then-linear schedule construction.

**Sources**: [Kloeden & Platen 1992](https://doi.org/10.1007/978-3-662-12616-5), *Numerical Solution of Stochastic Differential Equations*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Anderson 1982](https://doi.org/10.1016/0304-4149(82)90051-5), *Reverse-time diffusion equation models*; [Haussmann & Pardoux 1986](https://doi.org/10.1214/aop/1176992362), *Time Reversal of Diffusions*; [Efron 2011](https://doi.org/10.1198/jasa.2011.tm11181), *Tweedie's Formula and Selection Bias*


### Bernstein Concentration for Stationary Reversible 1D Ergodic Diffusions

`PaperLib.Probability.Diffusion.ReversibleBernstein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/ReversibleBernstein.lean) · 3 public theorems · 0 definitions · 370 lines

Proves under standard Lean axioms the finite-time additive-functional Bernstein deviation inequalities (both asymptotic-variance and Poincaré-variance forms) for the canonical reversible Feller diffusion `ergodicDiffusionPathLaw b σ` associated with any ergodic one-dimensional diffusion coefficient pair `(b, σ)` (`IsErgodicDiffusionCoeff b σ`), by optimizing the Chernoff parameter in the sub-gamma exponential moment bound `ergodicDiffusionPathLaw_mgf_le`.

**Main declarations**

- `PaperLib.ProbabilityTheory.ergodicDiffusionPathLaw_bernstein_asympVar`
- `PaperLib.ProbabilityTheory.ergodicDiffusionPathLaw_bernstein_poincare`
- `PaperLib.ProbabilityTheory.ergodicDiffusionPathLaw_bernstein`

**Sources**: [Gao, Guillin & Wu 2014](https://doi.org/10.1137/s0040585x97986667), *Bernstein-type Concentration Inequalities for Symmetric Markov Processes*; [Aeckerle-Willems & Strauch 2021](https://doi.org/10.1214/20-aihp1144), *Concentration of scalar ergodic diffusions and some statistical implications*


### Detailed-Balance Reversibility for 1D Ergodic Feller Diffusions

`PaperLib.Probability.Diffusion.ReversibleDiffusion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/ReversibleDiffusion.lean) · 2 public theorems · 0 definitions · 604 lines

Proves under standard Lean axioms that the canonical Feller diffusion path law family `PaperLib.ProbabilityTheory.ergodicDiffusionPathLaw b σ` associated with any ergodic one-dimensional diffusion coefficient pair `(b, σ)` (`IsErgodicDiffusionCoeff b σ`) has transition kernels reversible with respect to `diffusionInvariantMeasure b (fun y ↦ σ y ^ 2)` and therefore forms a `ProbabilityTheory.IsReversibleDiffusionPathFamily b σ`.

**Main declarations**

- `PaperLib.ProbabilityTheory.isReversible_diffusionPathTransitionKernel_ergodic`
- `PaperLib.ProbabilityTheory.isReversibleDiffusionPathFamily_ergodicDiffusionPathLaw`

**Sources**: [Feller 1954](https://doi.org/10.1090/s0002-9947-1954-0063607-6), *Diffusion Processes in One Dimension*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*


### Riemannian Brownian Motion, Explosion Time, and Geodesic Ball Volume

`PaperLib.Probability.Diffusion.RiemannianBrownian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/RiemannianBrownian.lean) · 71 public theorems · 9 definitions · 1,290 lines

This module develops the Stroock–Varadhan martingale-problem formulation of exploding and global Riemannian Brownian motion on $C^2$ Riemannian manifolds, the explosion time on the Alexandroff one-point compactification, stochastic completeness across sample-space universes, geodesic ball Riemannian volume under Hopf–Rinow completeness, unconditional non-explosion on compact manifolds, stochastic completeness of subsingleton manifolds, the realization of filtered real Brownian motion as Riemannian Brownian motion on $\mathbb{R}$, and analytical sharpness and clamped-logarithm reduction properties for Grigor'yan's volume-growth integral. Every result in this module is proved under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.onePointZeroExt`, `ProbabilityTheory.continuous_onePointZeroExt`, `ProbabilityTheory.exists_abs_onePointZeroExt_le`: zero-at-infinity extension on `OnePoint X`, continuity, and uniform boundedness for continuous compactly supported functions.
- `ProbabilityTheory.halfLaplaceBeltrami`, `ProbabilityTheory.smoothCompactSupportDomain`, `ProbabilityTheory.onePointHalfLaplaceBeltrami`: the Riemannian Brownian generator $\frac{1}{2}\Delta_M$, smooth compactly supported observable domain $C^\infty_{\mathrm{c}}(M)$, and its one-point extension.
- `ProbabilityTheory.explosionTime`, `ProbabilityTheory.IsExplodingRiemannianBrownianMotion`, `ProbabilityTheory.IsRiemannianBrownianMotion`, `ProbabilityTheory.IsRiemannianBrownianMotion.toIsExplodingRiemannianBrownianMotion`, `ProbabilityTheory.IsStochasticallyComplete`, `ProbabilityTheory.IsStochasticallyComplete.ae_explosionTime_eq_top`: explosion time on `OnePoint M`, exploding and global Riemannian Brownian motion predicates, stochastic completeness, and sample-space universe transfer.
- `ProbabilityTheory.geodesicBallVolume`, `ProbabilityTheory.riemannianVolume_ball_lt_top_of_isGeodesicallyCompleteAt`, `ProbabilityTheory.geodesicBallVolume_mono_of_isGeodesicallyCompleteAt`, `ProbabilityTheory.geodesicBallVolume_pos_of_isGeodesicallyCompleteAt`, `ProbabilityTheory.riemannianVolume_euclidean_eq_volume`, `ProbabilityTheory.geodesicBallVolume_euclidean`: geodesic ball Riemannian volume, Hopf–Rinow finiteness, monotonicity, positivity, and Euclidean identification.
- `ProbabilityTheory.ae_explosionTime_eq_top_of_compactSpace`, `ProbabilityTheory.isStochasticallyComplete_of_subsingleton`, `ProbabilityTheory.isStochasticallyComplete_euclidean_zero`, `ProbabilityTheory.isRiemannianBrownianMotion_add_preBrownian`, `ProbabilityTheory.isRiemannianBrownianMotion_real_of_preBrownian`: unconditional base cases on compact manifolds, subsingleton manifolds, and flat $\mathbb{R}$.
- `ProbabilityTheory.not_intervalIntegrable_grigoryan_pole`, `ProbabilityTheory.integral_div_max_log_exp_cube_le`, `ProbabilityTheory.not_tendsto_integral_div_max_log_exp_cube`, `ProbabilityTheory.tendsto_integral_div_max_log_one_of_tendsto_integral_div_log`: super-quadratic Azencott volume-profile sharpness and clamped-logarithm reduction for Grigor'yan's integral.

**Sources**: [Hsu 2002](https://doi.org/10.1090/gsm/038), *Stochastic Analysis on Manifolds*; [Grigor'yan 2012](https://doi.org/10.1090/amsip/047), *Heat Kernel and Analysis on Manifolds*; [Grigor'yan 1999](https://doi.org/10.1090/s0273-0979-99-00776-4), *Analytic and geometric background of recurrence and non-explosion of the Brownian motion on Riemannian manifolds*; [Hsu 1989](https://doi.org/10.1214/aop/1176991267), *Heat Semigroup on a Complete Riemannian Manifold*; [Stroock & Varadhan 1969](https://doi.org/10.1002/cpa.3160220304), *Diffusion processes with continuous coefficients, I*


### Existence and Non-Explosion Promotion of Riemannian Brownian Motion

`PaperLib.Probability.Diffusion.RiemannianBrownianExistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/RiemannianBrownianExistence.lean) · 3 public theorems · 1 definitions · 1,496 lines

Glues the truncated extrinsic Hsu–Itô SDE solutions from `PaperLib.Probability.Diffusion.ExtrinsicBrownianSDE` along concentric geodesic-ball exit times on `ℱ₀.ambientNullAugmentation P₀` to construct an exploding Riemannian Brownian motion on `OnePoint M` (`exists_isExplodingRiemannianBrownianMotion`), and promotes non-exploding realizations to global `M`-valued Riemannian Brownian motions (`exists_isRiemannianBrownianMotion_of_ae_explosionTime_eq_top`, `isStochasticallyComplete_of_forall_ae_explosionTime_eq_top`).

**Public declarations** (extracted from source; the module docstring lists none)

`exists_isExplodingRiemannianBrownianMotion`, `exists_isRiemannianBrownianMotion_of_ae_explosionTime_eq_top`, `isStochasticallyComplete_of_forall_ae_explosionTime_eq_top`

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Existence and Non-Explosion Promotion of Riemannian Brownian Motion. (3 declarations; Grigor'yan 1999; Grigor'yan 2012; Hsu 2002)

**Sources**: [Grigor'yan 2012](https://doi.org/10.1090/amsip/047), *Heat Kernel and Analysis on Manifolds*; [Hsu 2002](https://doi.org/10.1090/gsm/038), *Stochastic Analysis on Manifolds*; [Grigor'yan 1999](https://doi.org/10.1090/s0273-0979-99-00776-4), *Analytic and geometric background of recurrence and non-explosion of the Brownian motion on Riemannian manifolds*


### Regular Diffusion Scale Triples and Perturbed Sub-Gaussian Rate Functionals

`PaperLib.Probability.Diffusion.ScaleFluctuation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/ScaleFluctuation.lean) · 36 public theorems · 6 definitions · 1,370 lines

Flags: 3 formalization caveats

This module develops the general analytical theory (under standard Lean axioms) of regularly bounded volume, time, and lower-order fluctuation scale triples `(v, Ψ, h)` for diffusions on metric measure spaces, together with their exact inverse scaling laws and perturbed Legendre–Fenchel sub-Gaussian off-diagonal rate functionals:

1. **Regularly bounded diffusion scale triples (`ProbabilityTheory.IsDiffusionScaleTriple`)**: couples continuous strictly increasing unbounded scale bijections `v, Ψ : [0, ∞) → [0, ∞)` satisfying two-sided polynomial-growth ratio bounds with exponents `0 < α₁ ≤ α₂` and `1 < β₁ ≤ β₂` alongside a continuous non-increasing fluctuation function `h : (0, ∞) → [1, ∞)` satisfying `h(s) / h(t) ≤ C_h (t / s)^{ε_h}` for `0 < s ≤ t`.
2. **Inverse time-scale bijection (`ProbabilityTheory.scaleHomeomorphInv`)**: generalized inverse on `[0, ∞)`, exact two-sided left/right inverse identities, strict monotonicity, and the two-sided inverse ratio inequality `C_Ψ^{-1 / β₂} (t / s)^{1 / β₂} ≤ Ψ⁻¹(t) / Ψ⁻¹(s) ≤ C_Ψ^{1 / β₁} (t / s)^{1 / β₁}`.
3. **Canonical power-logarithmic scale triple (`ProbabilityTheory.powerScaleFun`, `ProbabilityTheory.logFluctuationFun`, `ProbabilityTheory.isDiffusionScaleTriple_power_log`)**: proves that `(r^α, r^β, log(e + r⁻¹))` satisfies `IsDiffusionScaleTriple` for every `α > 0`, `β > 1`, and `ε_h > 0` with explicit constant `C_h = 2 + (e ε_h)⁻¹`, together with the sharpness counterexample `ProbabilityTheory.not_isDiffusionScaleTriple_linear` at `β = 1`.
4. **Perturbed Legendre–Fenchel sub-Gaussian rate (`ProbabilityTheory.perturbedSubGaussianRate`, `ProbabilityTheory.powerSubGaussianConst`)**: defines `Φ_κ(r, t) = sup_{s > 0} (r / Ψ⁻¹(s h(s)^κ) - t / s)`, proves boundedness above, strict positivity, spatial scaling ratio upper bound, the exact Young–Legendre closed form `Φ_0(r, t) = c_β (r^β / t)^{1 / (β - 1)}` for `Ψ(r) = r^β`, the perturbed power lower bound, and the general scale-triple comparison bound between `Φ_κ` and `Φ_0`.

**Main declarations**

- `ProbabilityTheory.IsDiffusionScaleTriple`: regularly bounded volume, exit-time, and fluctuation scale triple `(v, Ψ, h)`.
- `ProbabilityTheory.scaleHomeomorphInv`: inverse of a continuous strictly increasing unbounded scale function on `[0, ∞)`.
- `ProbabilityTheory.IsDiffusionScaleTriple.scaleHomeomorphInv_ratio_lower`, `ProbabilityTheory.IsDiffusionScaleTriple.scaleHomeomorphInv_ratio_upper`: two-sided power-ratio estimates for `Ψ⁻¹`.
- `ProbabilityTheory.powerScaleFun`, `ProbabilityTheory.logFluctuationFun`, `ProbabilityTheory.isDiffusionScaleTriple_power_log`, `ProbabilityTheory.not_isDiffusionScaleTriple_linear`: canonical power-logarithmic scale triple and `β > 1` sharpness counterexample.
- `ProbabilityTheory.powerSubGaussianConst`, `ProbabilityTheory.perturbedSubGaussianRate`: Legendre–Fenchel sub-Gaussian rate functional and Young–Legendre prefactor.
- `ProbabilityTheory.perturbedSubGaussianRate_power_zero`, `ProbabilityTheory.le_perturbedSubGaussianRate_power`, `ProbabilityTheory.IsDiffusionScaleTriple.perturbedSubGaussianRate_zero_ratio_upper`, `ProbabilityTheory.IsDiffusionScaleTriple.le_perturbedSubGaussianRate`: exact power-law evaluation, spatial ratio bound, and general perturbed rate lower bounds.

**Sources**: [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Grigor'yan 2012](https://doi.org/10.1090/amsip/047), *Heat Kernel and Analysis on Manifolds*; [Fitzsimmons, Hambly & Kumagai 1994](https://doi.org/10.1007/bf02099425), *Transition density estimates for Brownian motion on affine nested fractals*; [Grigor'yan 1999](https://doi.org/10.1090/s0273-0979-99-00776-4), *Analytic and geometric background of recurrence and non-explosion of the Brownian motion on Riemannian manifolds*


### Feller's Scale Function, Speed Measure, Boundary Exit Potentials, and Green Kernels

`PaperLib.Probability.Diffusion.ScaleSpeed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/ScaleSpeed.lean) · 72 public theorems · 9 definitions · 971 lines

This module develops Feller's one-dimensional scale and speed calculus, harmonic classification, divergence-form integration by parts, and symmetric Wronskian Green potentials on top of `ProbabilityTheory.diffusionGenerator`:

1. **Scale derivative, scale function, speed measure, and harmonic exit probability** (`scaleDeriv`, `scaleFunction`, `speedDensity`, `speedMeasure`, `harmonicExitProb`): anchored at a basepoint $x_0 \in \mathbb{R}$, together with basepoint shift transformations and basepoint invariance of `harmonicExitProb`.
2. **Scale harmonicity, natural-scale drift elimination, harmonic uniqueness, and Feller divergence form**: strict positivity of $s'$ and $m$, $C^2$ smoothness and strict monotonicity of $S$, $\mathcal{L}_{b,a} S = 0$, drift elimination $\mathcal{L}_{b,a}(g \circ S)(x) = \frac{1}{2} a(x) s'(x)^2 g''(S(x))$, global $C^2$ harmonic classification on $[l, r]$, the pointwise Feller divergence identity $(\mathcal{L}_{b,a} f)(x) = \frac{1}{m(x)} (f' / s')'(x)$, Dirichlet integration by parts, and the scale martingale.
3. **Symmetric Wronskian Green kernel, Poisson inversion, and mean-exit-time potentials** (`greenKernel`, `diffusionGreenPotential`, `meanExitPotential`): symmetry, interior strict positivity, Dirichlet boundary vanishing, the two-integral Wronskian decomposition on $[l, r]$, interior twice-differentiability and Poisson inversion $-(\mathcal{L}_{b,a} u)(x) = \psi(x)$ on $(l, r)$, and closed-form Brownian mean-exit and constant-drift exit-probability formulas.

**Main declarations**

- `ProbabilityTheory.scaleDeriv`, `ProbabilityTheory.scaleFunction`: scale derivative $s'(x) = \exp(-\int_{x_0}^x \frac{2 b(u)}{a(u)}\,\mathrm{d}u)$ and scale function $S(x) = \int_{x_0}^x s'(y)\,\mathrm{d}y$.
- `ProbabilityTheory.speedDensity`, `ProbabilityTheory.speedMeasure`: speed density $m(x) = \frac{2}{a(x) s'(x)}$ and speed measure $M(\mathrm{d}x) = m(x)\,\mathrm{d}x$.
- `ProbabilityTheory.harmonicExitProb`, `ProbabilityTheory.harmonic_eq_affine_harmonicExitProb`: two-point harmonic exit function $u_{l,r}(x) = \frac{S(x) - S(l)}{S(r) - S(l)}$ and global $C^2$ harmonic uniqueness.
- `ProbabilityTheory.diffusionGenerator_comp_scaleFunction`, `ProbabilityTheory.diffusionGenerator_eq_divergence_form`, `ProbabilityTheory.integral_speedDensity_diffusionGenerator_eq`, `ProbabilityTheory.IsMartingaleProblemSolution.martingale_scaleFunction_comp`: natural-scale drift elimination, Feller divergence form, Dirichlet integration by parts, and scale martingale.
- `ProbabilityTheory.greenKernel`, `ProbabilityTheory.diffusionGreenPotential`, `ProbabilityTheory.meanExitPotential`, `ProbabilityTheory.neg_diffusionGenerator_greenPotential`: symmetric Dirichlet Green kernel, Green potential operator, mean-exit-time potential, and interior Dirichlet Poisson inversion.

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Feller 1952](https://doi.org/10.2307/1969644), *The Parabolic Differential Equations and the Associated Semi-Groups of Transformations*; [Feller 1954](https://doi.org/10.1090/s0002-9947-1954-0063607-6), *Diffusion Processes in One Dimension*; [Borodin & Salminen 2002](https://doi.org/10.1007/978-3-0348-8163-0), *Handbook of Brownian Motion - Facts and Formulae*


### Polynomial Lyapunov Weights, Weighted Supremum Spaces, and Smooth Polynomial-Growth Observables

`PaperLib.Probability.Diffusion.SchwartzPolynomialGrowth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/SchwartzPolynomialGrowth.lean) · 132 public theorems · 10 definitions · 1,495 lines

This module develops polynomial Lyapunov weights, weighted supremum spaces $B_V^\infty$ with normalized weighted total-variation distances and mean-zero projections, and smooth polynomial-growth observable spaces $\mathscr{S}(\mathbb{R}^d)$ and $C_\ell^m(\mathbb{R}^d)$ on `EuclideanSpace ℝ (Fin d)`:

1. **Polynomial Lyapunov weights** (`ProbabilityTheory.polyLyapunovWeight`): $W_n(x) = 1 + \|x\|^n$ on any seminormed additive commutative group, with measurability, exponent monotonicity, translation subadditivity, and Gaussian exponential domination.
2. **Weighted supremum spaces, normalized weighted TV, and mean-zero projection** (`ProbabilityTheory.weightedSupNorm`, `ProbabilityTheory.InWeightedSupSpace`, `ProbabilityTheory.measureWeightedTVDist`, `ProbabilityTheory.meanZeroProj`): supremum norm characterizations, closure properties, equivalence with `ProbabilityTheory.HasPolynomialGrowth` across polynomial weights, the overlap identity $1 - d_{\mathrm{TV}}(\mu, \nu) = (\mu \wedge \nu)(\Omega)$ for probability measures, and boundedness of mean-zero projection on $B_V^\infty$.
3. **Euclidean calculus, multi-index partial derivatives, $C_\ell^m$, and $\mathscr{S}$** (`ProbabilityTheory.eucGrad_add`, `ProbabilityTheory.eucPartial_const_mul`, `ProbabilityTheory.eucLaplacian_add`, `ProbabilityTheory.eucMultiPartial`, `ProbabilityTheory.InPolyDerivSpace`, `ProbabilityTheory.polyDerivNorm`, `ProbabilityTheory.IsPolyGrowthSmooth`): linearity and constant-shift calculus for gradients, partials, and Laplacians, Schwarz symmetry, multi-index commutation and regularity, algebra closure of $\mathscr{S}$, mean-value pseudo-Lipschitz estimate, and exponential separation.

**Main declarations**

- `ProbabilityTheory.polyLyapunovWeight`, `ProbabilityTheory.measurable_polyLyapunovWeight`, `ProbabilityTheory.polyLyapunovWeight_mono`, `ProbabilityTheory.polyLyapunovWeight_add_le`, `ProbabilityTheory.polyLyapunovWeight_le_exp_sq`: polynomial Lyapunov weight API.
- `ProbabilityTheory.weightedSupNorm`, `ProbabilityTheory.InWeightedSupSpace`, `ProbabilityTheory.exists_inWeightedSupSpace_polyLyapunovWeight_iff`: weighted supremum norm and polynomial-growth equivalence.
- `ProbabilityTheory.measureWeightedTVDist`, `ProbabilityTheory.one_sub_measureWeightedTVDist_one_eq_inf_real_univ`, `ProbabilityTheory.meanZeroProj`, `ProbabilityTheory.inWeightedSupSpace_and_weightedSupNorm_meanZeroProj_le`: normalized weighted total variation and mean-zero projection bounds.
- `ProbabilityTheory.eucGrad_add`, `ProbabilityTheory.eucPartial_const_mul`, `ProbabilityTheory.eucLaplacian_add`, `ProbabilityTheory.eucMultiPartial`, `ProbabilityTheory.eucPartial_comm`, `ProbabilityTheory.InPolyDerivSpace`, `ProbabilityTheory.polyDerivNorm`, `ProbabilityTheory.IsPolyGrowthSmooth`, `ProbabilityTheory.IsPolyGrowthSmooth.mul`, `ProbabilityTheory.IsPolyGrowthSmooth.eucLaplacian`, `ProbabilityTheory.exists_abs_sub_le_of_isPolyGrowthSmooth`, `ProbabilityTheory.isPolyGrowthSmooth_norm_sq`, `ProbabilityTheory.not_isPolyGrowthSmooth_exp_coord`: Euclidean calculus, multi-index partial calculus, and smooth polynomial-growth observable spaces.

**Sources**: [Meyn, Tweedie & Glynn 2009](https://doi.org/10.1017/cbo9780511626630), *Markov Chains and Stochastic Stability*; [Bogachev, Krylov, Röckner & Shaposhnikov 2015](https://doi.org/10.1090/surv/207), *Fokker–Planck–Kolmogorov Equations*; [Meyn & Tweedie 1993](https://doi.org/10.1017/s0001867800025532), *Stability of Markovian processes III: Foster–Lyapunov criteria for continuous-time processes*; [Da Prato 2004](https://doi.org/10.1007/978-3-0348-7909-5), *Kolmogorov Equations for Stochastic PDEs*


### Shift-Scale Semigroup Propagation, Singular Feynman–Kac Identity, and Hard-Set Non-Exponentiality

`PaperLib.Probability.Diffusion.ShiftScaleSemigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/ShiftScaleSemigroup.lean) · 19 public theorems · 1 definitions · 1,447 lines

This module develops the semigroup propagation, singular occupation-penalty approximation, extremum sign constraints, hard-set `δ₀` reduction, and 1D Brownian non-exponentiality theorems on `Euc(d) = EuclideanSpace ℝ (Fin d)`:

1. **Right-differentiability and exponential eigenfunction / affine propagation**: `PaperLib.ProbabilityTheory.hasDerivWithinAt_killedFeynmanKac`, `PaperLib.ProbabilityTheory.killedFeynmanKac_eq_exp_mul_of_eigen`, `PaperLib.ProbabilityTheory.killedFeynmanKac_shiftScale_of_pos`, and `PaperLib.ProbabilityTheory.kolmogorovExpectationSolution_of_shiftScale` (exact transfer-semigroup propagation `Q_t^0 χ = exp (-α t) χ + (β / α) (exp (-α t) - 1)`).
2. **Singular occupation-penalty Feynman–Kac identity**: `PaperLib.ProbabilityTheory.killedFeynmanKacExt_occupationPenalty_of_shiftScale` proves `Q_t^{∞, occupationPenalty ε₂ χ} χ x = exp (-ε₁ t) χ x` whenever `0 ≤ χ ≤ 1` is `C²` with bounded derivatives, `-(L₀ χ) = α χ + β`, `β ≤ 0`, `ε₁ = α + β`, and `ε₂ = -β`, via shifted positive regularizations `ψ_δ = χ + δ`, `q_δ = (ε₂ (1 - χ) + ε₁ δ) / (χ + δ)`.
3. **Automatic extremum sign bounds**: `PaperLib.ProbabilityTheory.kolmogorovOperator_nonneg_of_isLocalMin`, `PaperLib.ProbabilityTheory.kolmogorovOperator_nonpos_of_isLocalMax`, `PaperLib.ProbabilityTheory.shiftScale_signs_of_zero_one`, and `PaperLib.ProbabilityTheory.killedFeynmanKacExt_occupationPenalty_of_shiftScale_extrema` infer `β ≤ 0` and `0 ≤ α + β` automatically when `0 ≤ χ ≤ 1` attains `0` and `1`.
4. **Hard-set `δ₀` reduction, staying-probability sandwich, and 1D Brownian non-exponentiality**: `PaperLib.ProbabilityTheory.hardSetHoldingProb` (`_def`, `_apply`, `_zero`, `_nonneg`, `_le_one`), `PaperLib.ProbabilityTheory.killedFeynmanKacExt_occupationPenalty_indicator`, `PaperLib.ProbabilityTheory.hardSetHoldingProb_eq_measure`, `PaperLib.ProbabilityTheory.measure_stay_le_hardSetHoldingProb`, `PaperLib.ProbabilityTheory.hardSetHoldingProb_le_measure_stay_closure`, and `PaperLib.ProbabilityTheory.not_hardSetHoldingProb_eq_exp_1d`.

**Public declarations** (extracted from source; the module docstring lists none)

`hasDerivWithinAt_killedFeynmanKac`, `killedFeynmanKac_eq_exp_mul_of_eigen`, `killedFeynmanKac_shiftScale_of_pos`, `kolmogorovExpectationSolution_of_shiftScale`, `killedFeynmanKacExt_occupationPenalty_of_shiftScale`, `kolmogorovOperator_nonneg_of_isLocalMin`, `kolmogorovOperator_nonpos_of_isLocalMax`, `shiftScale_signs_of_zero_one`, `killedFeynmanKacExt_occupationPenalty_of_shiftScale_extrema`, `hardSetHoldingProb`, `hardSetHoldingProb_def`, `hardSetHoldingProb_apply`, `hardSetHoldingProb_zero`, `hardSetHoldingProb_nonneg`, `hardSetHoldingProb_le_one`, `killedFeynmanKacExt_occupationPenalty_indicator`, `hardSetHoldingProb_eq_measure`, `measure_stay_le_hardSetHoldingProb`, `hardSetHoldingProb_le_measure_stay_closure`, `not_hardSetHoldingProb_eq_exp_1d`

**Sources**: [Kac 1949](https://doi.org/10.1090/s0002-9947-1949-0027960-x), *On Distributions of Certain Wiener Functionals*; [Kopec 2014](https://doi.org/10.1093/imanum/dru016), *Weak backward error analysis for overdamped Langevin processes*; [Duong, Lamacz, Peletier et al. 2018](https://doi.org/10.1088/1361-6544/aaced5), *Quantification of coarse-graining error in Langevin and overdamped Langevin dynamics*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Stroock & Varadhan 1997](https://doi.org/10.1007/3-540-28999-2), *Multidimensional Diffusion Processes*; [Pavliotis 2014](https://doi.org/10.1007/978-1-4939-1323-7), *Stochastic Processes and Applications*


### Deterministic Multidimensional Skorokhod Reflection Map on $C^{2,\alpha}$ Domains

`PaperLib.Probability.Diffusion.SkorokhodProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/SkorokhodProjection.lean) · 16 public theorems · 7 definitions · 1,450 lines

Global pathwise well-posedness, uniform dyadic step convergence, joint compact-open continuity, stopping causality, and semiflow cocycle identities for the multidimensional Skorokhod reflection map on open domains satisfying `TauCeti.PDE.HasCkHolderDefiningBoundary 2 α r₀ M Ω`.

**Main definitions**

- `PaperLib.ProbabilityTheory.monotonePathStieltjes`, `PaperLib.ProbabilityTheory.IsSkorokhodSolution`.
- `PaperLib.ProbabilityTheory.skorokhodMap`, `PaperLib.ProbabilityTheory.skorokhodLocalTime`.

**Main results**

- `PaperLib.ProbabilityTheory.IsSkorokhodSolution.unique`, `PaperLib.ProbabilityTheory.existsUnique_isSkorokhodSolution`, `PaperLib.ProbabilityTheory.isSkorokhodSolution_skorokhodMap`.
- `PaperLib.ProbabilityTheory.tendsto_skorokhodStep_uniformlyOn`, `PaperLib.ProbabilityTheory.continuousOn_skorokhodMap`, `PaperLib.ProbabilityTheory.continuousOn_skorokhodLocalTime`.
- `PaperLib.ProbabilityTheory.skorokhodMap_pathStop`, `PaperLib.ProbabilityTheory.skorokhodMap_pathShift`, `PaperLib.ProbabilityTheory.skorokhodLocalTime_pathStop`, `PaperLib.ProbabilityTheory.skorokhodLocalTime_pathShift`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Deterministic Multidimensional Skorokhod Reflection Map on $C^{2,\alpha}$ Domains. (16 declarations; Lions & Sznitman 1984; Saisho 1987)

**Sources**: [Stroock & Varadhan 1997](https://doi.org/10.1007/3-540-28999-2), *Multidimensional Diffusion Processes*; [Pavliotis 2014](https://doi.org/10.1007/978-1-4939-1323-7), *Stochastic Processes and Applications*; [Lions & Sznitman 1984](https://doi.org/10.1002/cpa.3160370408), *Stochastic differential equations with reflecting boundary conditions*; [Saisho 1987](https://doi.org/10.1007/bf00699100), *Stochastic differential equations for multi-dimensional domain with reflecting boundary*


### Multidimensional Wiener Pushforward of the Skorokhod Map and Reflected Brownian Existence

`PaperLib.Probability.Diffusion.SkorokhodWienerLaw` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/SkorokhodWienerLaw.lean) · 5 public theorems · 3 definitions · 1,450 lines

Pushing the $d$-dimensional canonical Wiener measure `PaperLib.ProbabilityTheory.euclWienerMeasure` forward through the deterministic Skorokhod reflection map `PaperLib.ProbabilityTheory.skorokhodMap` yields a continuous-path law family `PaperLib.ProbabilityTheory.skorokhodWienerPathLaw` on $C(\mathbb{R}_{\ge 0}, \mathbb{R}^d)$. On any open domain $\Omega \subseteq \mathbb{R}^d$ with a uniformly $C^{2,\alpha}$ defining-function boundary (`TauCeti.PDE.HasCkHolderDefiningBoundary`), this family simultaneously admits a pathwise Lions–Sznitman Skorokhod SDE realization started at every $z \in \overline{\Omega}$ and solves the Stroock–Varadhan reflected Brownian submartingale problem.

**Main definitions**

- `PaperLib.ProbabilityTheory.HasSkorokhodSDE`, `PaperLib.ProbabilityTheory.IsReflectedBrownianLaw`, `PaperLib.ProbabilityTheory.skorokhodWienerPathLaw`.

**Main results**

- `PaperLib.ProbabilityTheory.skorokhodWienerPathLaw_of_mem_closure`, `PaperLib.ProbabilityTheory.skorokhodWienerPathLaw_of_notMem_closure`.
- `PaperLib.ProbabilityTheory.hasSkorokhodSDE_skorokhodWienerPathLaw`, `PaperLib.ProbabilityTheory.isMarkovPathLawFamily_skorokhodWienerPathLaw`, `PaperLib.ProbabilityTheory.isReflectedBrownianLaw_skorokhodWienerPathLaw`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Multidimensional Wiener Pushforward of the Skorokhod Map and Reflected Brownian Existence. (5 declarations; Lions & Sznitman 1984; Stroock & Varadhan 1971; Saisho 1987)

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Lions & Sznitman 1984](https://doi.org/10.1002/cpa.3160370408), *Stochastic differential equations with reflecting boundary conditions*; [Stroock & Varadhan 1971](https://doi.org/10.1002/cpa.3160240206), *Diffusion processes with boundary conditions*; [Saisho 1987](https://doi.org/10.1007/bf00699100), *Stochastic differential equations for multi-dimensional domain with reflecting boundary*


### Uniform Path-Space Tightness for Bounded-Coefficient Slow Diffusions

`PaperLib.Probability.Diffusion.SlowPathTightness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/SlowPathTightness.lean) · 1 public theorems · 0 definitions · 1,413 lines

This module builds on `PaperLib.Probability.Diffusion.MartingaleTightness` to prove `PaperLib.ProbabilityTheory.isTightMeasureSet_slow_paths_of_bounded_drift_cov`: any sequence of adapted, a.s. continuous processes `(θ n, Y n)` solving the slow martingale problem over `CompactSupportC2Domain (Fin d → ℝ)` with globally continuous, uniformly bounded coefficients `(b, A)` and tight initial laws `(P n).map (Y n 0)` has tight path laws on `C(ℝ≥0, Fin d → ℝ)`.

**Main declarations**

- `PaperLib.ProbabilityTheory.isTightMeasureSet_slow_paths_of_bounded_drift_cov`
- `\label{spt:sec}`: section overview.
- `\label{spt:thm-tightness}`: `PaperLib.ProbabilityTheory.isTightMeasureSet_slow_paths_of_bounded_drift_cov`.

**Sources**: [Stroock & Varadhan 1997](https://doi.org/10.1007/3-540-28999-2), *Multidimensional Diffusion Processes*; [Pavliotis 2014](https://doi.org/10.1007/978-1-4939-1323-7), *Stochastic Processes and Applications*


### Spherical Langevin Dynamics, Generators, and Ergodic Statistics

`PaperLib.Probability.Diffusion.SphericalLangevin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/SphericalLangevin.lean) · 86 public theorems · 12 definitions · 933 lines

This module formalizes overdamped Langevin diffusions and Brownian motion on the `√N`-scaled Euclidean sphere `Metric.scaledSphere N` in `EuclideanSpace ℝ (Fin N)` via ambient Itô stochastic differential equations with Stratonovich-to-Itô radial drift correction, together with the associated Markov generator, carré du champ, Dynkin process, and augmented ergodic trajectory statistics. Every result in this module is proved under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.sphericalLangevinDrift`, `ProbabilityTheory.sphericalLangevinDiff`: overdamped spherical Langevin drift `β • ∇_{S_N} V(x) - (κ_N / 2) • x` and tangent-projected dispersion columns `Q_x e_j`, with radial orthogonality, trace-norm-squared identity `∑ j, ‖σ_j(x)‖^2 = N - 1`, and exact Itô radial drift cancellation `2 ⟪x, b(x)⟫ + ∑ j, ‖σ_j(x)‖^2 = 0` on `Metric.scaledSphere N`.
- `ProbabilityTheory.IsSphericalLangevinDynamics`, `ProbabilityTheory.IsSphericalBrownianMotion`: strong `L²` Itô SDE predicates constrained almost surely to `Metric.scaledSphere N`, with continuity, initial-value identification, and specialization to `V = 0`, `β = 0`.
- `ProbabilityTheory.sphericalLangevinGenerator`, `ProbabilityTheory.sphericalBrownianGenerator`, `ProbabilityTheory.sphericalCarreDuChamp`, `ProbabilityTheory.sphericalDynkinProcess`: intrinsic generator `(1 / 2) Δ_{S_N} f + β ⟪∇_{S_N} V, ∇_{S_N} f⟫`, carré du champ `Γ(f, g) = (1 / 2) ⟪∇_{S_N} f, ∇_{S_N} g⟫`, coordinate eigenfunction action, and Dynkin additive functional.
- `ProbabilityTheory.ergodicTimeAverage`, `ProbabilityTheory.ergodicSecondMoment`, `ProbabilityTheory.augmentOne`, `ProbabilityTheory.augmentedErgodicSecondMoment`: finite-horizon trajectory time averages, empirical second-moment matrices, unit-augmented embeddings `x ↦ (x, 1) ∈ ℝ^{N+1}`, symmetry, and block decomposition of the augmented second moment matrix.
- Concrete `N = 3` positive and negative witnesses on `Metric.scaledSphere 3`.

**Sources**: [Hsu 2002](https://doi.org/10.1090/gsm/038), *Stochastic Analysis on Manifolds*; [Pavliotis 2014](https://doi.org/10.1007/978-1-4939-1323-7), *Stochastic Processes and Applications*; [Bakry & Émery 1985](https://doi.org/10.1007/bfb0075847), *Diffusions hypercontractives*; [Hsu 1989](https://doi.org/10.1214/aop/1176991267), *Heat Semigroup on a Complete Riemannian Manifold*


