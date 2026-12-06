# Distributed Delay

Area `PaperLib.Dynamics.DistributedDelay` of DeepMind's PaperLib: 9 modules, 376 public theorems, 51 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BieleckiWellPosedness` | 9 | Bielecki Well-Posedness for Measure-Distributed Linear Delay Equations |
| `CharacteristicStability` | 35 | Characteristic Stability, Hurwitz Continuation, and Hopf Branches for Delay Equations |
| `DelayContinuity` | 22 | Constant-Delay Equivalence, Joint Continuity, and Measure Specializations |
| `ErlangChain` | 75 | Erlang Distributed-Delay Kernels, Dirac-Delta Asymptotics, and the Linear Chain Trick |
| `ExponentialShapelet` | 52 | Half-Line Laguerre Functions and the Exponential Shapelet Basis |
| `Kernel` | 120 | Distributed Delay Kernels, Mean-Delay Rescaling, and Laplace–Fourier Calculus |
| `LaplaceResolvent` | 13 | Half-Line Laplace Transforms and Resolvent Convexity for Linear Delay Equations |
| `LinearChainStability` | 20 | MacDonald's Linear Chain Stability and Quartic Routh–Hurwitz Boundaries |
| `MeasureLinear` | 30 | Measure-Distributed Linear Delay Differential Equations |

### Bielecki Well-Posedness for Measure-Distributed Linear Delay Equations

`PaperLib.Dynamics.DistributedDelay.BieleckiWellPosedness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DistributedDelay/BieleckiWellPosedness.lean) · 9 public theorems · 7 definitions · 694 lines

Flags: 1 formalization caveat

This module establishes global existence, uniqueness, and delay-uniform exponential growth bounds for autonomous measure-distributed linear delay differential equations on general real Banach spaces using an exponentially weighted Bielecki contraction on spaces of continuous trajectories.

**Main declarations**

- `Dynamics.existsUnique_isMeasureDelaySol_of_bounded`, `Dynamics.existsUnique_isMeasureDelaySol_of_bddSupport`: global well-posedness via Bielecki contraction.
- `Dynamics.measureDelaySol`, `Dynamics.constantDelaySol`: canonical global solutions.
- `Dynamics.isMeasureDelaySol_measureDelaySol`, `Dynamics.eq_measureDelaySol`, `Dynamics.isMeasureDelaySol_measureDelaySol_of_bounded`, `Dynamics.isMeasureDelaySol_measureDelaySol_of_bddSupport`: canonical solution characterizations.
- `Dynamics.norm_measureDelaySol_le`: delay-uniform exponential bound $\|u_\mu(t)\| \le C \mathrm{e}^{|\alpha| t}$ for probability measures $\mu$ on $[0, \infty)$.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Dynamics.DistributedDelay.BieleckiWellPosedness` covering global existence, uniqueness, and delay-uniform exponential growth bounds for autonomous measure-distributed linear delay differential equations on real Banach spaces via exponentially weighted Bielecki contractions. (9 declarations; Hale & Verduyn Lunel 1993; Diekmann, van Gils, Verduyn Lunel & Walther 2012; Corduneanu 1991)

**Sources**: [Hale & Verduyn Lunel 1993](https://doi.org/10.1007/978-1-4612-4342-7), *Introduction to Functional Differential Equations*; [Diekmann, van Gils, Verduyn Lunel & Walther 2012](https://openalex.org/W1937028141), *Delay Equations: Functional-, Complex-, and Nonlinear Analysis*; [Corduneanu 1991](https://doi.org/10.1017/cbo9780511569395), *Integral Equations and Applications*


### Characteristic Stability, Hurwitz Continuation, and Hopf Branches for Delay Equations

`PaperLib.Dynamics.DistributedDelay.CharacteristicStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DistributedDelay/CharacteristicStability.lean) · 35 public theorems · 5 definitions · 930 lines

Complex-analytic and linear-trajectory theory of distributed delay equations and their rescaled characteristic functions $\Delta_\tau(z) = z + \tau a + \tau b\, G(z)$ (`Dynamics.delayCharFun`):

1. **Linear Distributed-Delay Equations & Characteristic Function**: `Dynamics.IsLinearMeasureDelaySol`, `Dynamics.IsComplexMeasureDelaySol`, `Dynamics.isComplexMeasureDelaySol_cexp_iff`, `Dynamics.exists_lyapunovUnstable_linearMeasureDelaySol`, `Dynamics.IsSpectrallyStable`, and `Dynamics.HasPosRealRoot`.
2. **Small-Delay Stability & Hurwitz Continuation**: `Dynamics.delayCharFun_zero_ne_zero`, `Dynamics.delayCharFun_mul_I_eq_zero_iff`, `Dynamics.norm_le_of_delayCharFun_eq_zero`, `Dynamics.isSpectrallyStable_of_le_inv`, `Dynamics.isSpectrallyStable_iff_of_no_imag_roots`, `Dynamics.isSpectrallyStable_of_lt_critical_delay`, and `Dynamics.isSpectrallyStable_forall_of_no_imag_roots`.
3. **Holomorphic Eigenvalue Branch Continuation, Transversality & Global Instability**: `Dynamics.deriv_delayCharFun_mul_I_ne_zero`, `Dynamics.exists_hopf_eigenvalue_branch`, `Dynamics.hasPosRealRoot_of_gt_of_all_crossings_neg`, and concrete witnesses `Dynamics.isSpectrallyStable_exp_neg_of_lt_pi_div_two`, `Dynamics.hasPosRealRoot_exp_neg_of_pi_div_two_lt`, and `Dynamics.isSpectrallyStable_inv_add_one`.

**Main declarations**

- `Dynamics.IsLinearMeasureDelaySol`, `Dynamics.IsComplexMeasureDelaySol`, `Dynamics.isComplexMeasureDelaySol_cexp_iff`, `Dynamics.exists_lyapunovUnstable_linearMeasureDelaySol`
- `Dynamics.delayCharFun`, `Dynamics.IsSpectrallyStable`, `Dynamics.HasPosRealRoot`
- `Dynamics.isSpectrallyStable_of_le_inv`, `Dynamics.isSpectrallyStable_iff_of_no_imag_roots`, `Dynamics.isSpectrallyStable_of_lt_critical_delay`, `Dynamics.isSpectrallyStable_forall_of_no_imag_roots`
- `Dynamics.deriv_delayCharFun_mul_I_ne_zero`, `Dynamics.exists_hopf_eigenvalue_branch`, `Dynamics.hasPosRealRoot_of_gt_of_all_crossings_neg`
- `Dynamics.isSpectrallyStable_exp_neg_of_lt_pi_div_two`, `Dynamics.hasPosRealRoot_exp_neg_of_pi_div_two_lt`, `Dynamics.isSpectrallyStable_inv_add_one`

**Literature-linked results**

- *theorem, exact match* — Proves the existence of Hopf eigenvalue branches crossing the imaginary axis for distributed-delay characteristic functions, following Cooke–Grossman and Hale–Verduyn Lunel. (1 declaration; Cooke & Grossman 1982; Hale & Verduyn Lunel 1993; Diekmann, van Gils, Verduyn Lunel & Walther 2012)
- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Dynamics.DistributedDelay.CharacteristicStability` covering complex-analytic characteristic functions of linear distributed-delay equations, spectral stability, Hurwitz continuation, and Hopf eigenvalue branches. (34 declarations; Cooke & Grossman 1982; Hale & Verduyn Lunel 1993; Diekmann, van Gils, Verduyn Lunel & Walther 2012; Smith 2011)

**Sources**: [Hale & Verduyn Lunel 1993](https://doi.org/10.1007/978-1-4612-4342-7), *Introduction to Functional Differential Equations*; [Diekmann, van Gils, Verduyn Lunel & Walther 2012](https://openalex.org/W1937028141), *Delay Equations: Functional-, Complex-, and Nonlinear Analysis*; [Smith 2011](https://doi.org/10.1007/978-1-4419-7646-8), *An Introduction to Delay Differential Equations with Applications to the Life Sciences*; [Cooke & Grossman 1982](https://doi.org/10.1016/0022-247x(82)90243-8), *Discrete delay, distributed delay and stability switches*


### Constant-Delay Equivalence, Joint Continuity, and Measure Specializations

`PaperLib.Dynamics.DistributedDelay.DelayContinuity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DistributedDelay/DelayContinuity.lean) · 22 public theorems · 0 definitions · 632 lines

This module connects the measure-distributed linear delay equation (`Dynamics.IsMeasureDelaySol`) to constant-delay equations (`Dynamics.IsConstantDelaySol`), finite discrete multi-delay sums of Dirac masses, and absolutely continuous kernel measures (`Dynamics.IsTimeDelayKernel`). It further develops the canonical solution API for `Dynamics.constantDelaySol`, explicit closed forms at zero delay or locally constant initial history, and joint continuity of `constantDelaySol` in `(δ, t) ∈ [0, ∞) × ℝ` via a weighted Bielecki estimate.

**Main declarations**

- `Dynamics.isMeasureDelaySol_dirac_iff`, `Dynamics.existsUnique_isConstantDelaySol`, `Dynamics.isConstantDelaySol_constantDelaySol`, `Dynamics.eq_constantDelaySol`, `Dynamics.constantDelaySol_eq_measureDelaySol_dirac`: Dirac reduction and canonical solution API for constant-delay equations.
- `Dynamics.norm_constantDelaySol_le`, `Dynamics.constantDelaySol_zero_history`, `Dynamics.constantDelaySol_add`, `Dynamics.constantDelaySol_smul`, `Dynamics.constantDelaySol_neg`, `Dynamics.constantDelaySol_sub`, `Dynamics.constantDelaySol_zero_delay`, `Dynamics.constantDelaySol_const_initial`: growth bound, linearity, and explicit short-horizon / zero-delay formulas.
- `Dynamics.continuous_constantDelaySol_uncurry`, `Dynamics.continuous_constantDelaySol_delay`, `Dynamics.continuous_constantDelaySol_max_delay`, `Dynamics.aestronglyMeasurable_constantDelaySol_delay`: joint continuity in `(δ, t)` and measurability in the delay parameter.
- `Dynamics.isMeasureDelaySol_finset_sum_dirac_iff`, `Dynamics.existsUnique_isMeasureDelaySol_finset_sum_dirac`: discrete multi-delay equivalence and well-posedness.
- `Dynamics.isTimeDelayKernel_measure_isProbabilityMeasure`, `Dynamics.isTimeDelayKernel_measure_Iio_eq_zero`, `Dynamics.integral_distributedMemory_eq`: measure-theoretic embedding of `IsTimeDelayKernel` densities.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Dynamics.DistributedDelay.DelayContinuity` covering equivalence between measure-distributed delay equations and constant-delay, finite discrete multi-delay, and kernel-density delay equations, together with joint continuous dependence on delay measures and histories. (22 declarations; Hale & Verduyn Lunel 1993; Diekmann, van Gils, Verduyn Lunel & Walther 2012; Corduneanu 1991; Smith 2011)

**Sources**: [Hale & Verduyn Lunel 1993](https://doi.org/10.1007/978-1-4612-4342-7), *Introduction to Functional Differential Equations*; [Diekmann, van Gils, Verduyn Lunel & Walther 2012](https://openalex.org/W1937028141), *Delay Equations: Functional-, Complex-, and Nonlinear Analysis*; [Smith 2011](https://doi.org/10.1007/978-1-4419-7646-8), *An Introduction to Delay Differential Equations with Applications to the Life Sciences*; [Corduneanu 1991](https://doi.org/10.1017/cbo9780511569395), *Integral Equations and Applications*


### Erlang Distributed-Delay Kernels, Dirac-Delta Asymptotics, and the Linear Chain Trick

`PaperLib.Dynamics.DistributedDelay.ErlangChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DistributedDelay/ErlangChain.lean) · 75 public theorems · 8 definitions · 1,456 lines

This module develops the analytic and differential theory of Erlang (integer-shape Gamma) distributed-delay kernels, their Dirac-delta concentration and $1/N$ Hille--Taylor asymptotics, and the linear chain trick on general real Banach spaces in `Dynamics`.

**Main declarations**

- `Dynamics.IsTimeDelayKernel`, `Dynamics.distributedMemory`, `Dynamics.erlangKernel`, `Dynamics.delayKernelMean`, `Dynamics.delayKernelVariance`, `Dynamics.delayKernelRelativeWidth`.
- `Dynamics.erlangKernel_eq_gammaPDFReal`, `Dynamics.isTimeDelayKernel_erlangKernel`, `Dynamics.delayKernelMean_erlangKernel`, `Dynamics.delayKernelVariance_erlangKernel`, `Dynamics.delayKernelRelativeWidth_erlangKernel`, `Dynamics.integral_Ioi_pow_four_sub_erlangKernel_self`, `Dynamics.integral_erlangKernel_conv`, `Dynamics.hasDerivWithinAt_erlangKernel_one_Ici`, `Dynamics.hasDerivWithinAt_erlangKernel_succ_Ici`, `Dynamics.hasDerivAt_erlangKernel_succ`.
- `Dynamics.tendsto_integral_erlangKernel_smul`, `Dynamics.tendsto_distributedMemory_erlangKernel_self`, `Dynamics.abs_distributedMemory_erlangKernel_sub_le`, `Dynamics.tendsto_mul_distributedMemory_erlangKernel_sub`.
- `Dynamics.IsBoundedOnPast`, `Dynamics.hasDerivAt_distributedMemory_erlangKernel_one`, `Dynamics.distributedMemory_erlangKernel_one_distributedMemory`, `Dynamics.hasDerivAt_distributedMemory_erlangKernel_succ`, `Dynamics.integral_erlangKernel_smul_deriv_one`, `Dynamics.integral_erlangKernel_smul_deriv_succ`, `Dynamics.forall_hasDerivAt_erlangChain_iff`, `Dynamics.unboundedPastChainWitness`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Dynamics.DistributedDelay.ErlangChain` covering Erlang (integer-shape Gamma) distributed-delay kernels, Dirac-delta concentration and 1/N Hille–Taylor asymptotics, and MacDonald's linear chain trick on real Banach spaces. (75 declarations; MacDonald 1978; Cushing 1977; Smith 2011)

**Sources**: [MacDonald 1978](https://doi.org/10.1007/978-3-642-93107-9), *Time Lags in Biological Models*; [Cushing 1977](https://doi.org/10.1007/978-3-642-93073-7), *Integrodifferential Equations and Delay Models in Population Dynamics*; [Smith 2011](https://doi.org/10.1007/978-1-4419-7646-8), *An Introduction to Delay Differential Equations with Applications to the Life Sciences*


### Half-Line Laguerre Functions and the Exponential Shapelet Basis

`PaperLib.Dynamics.DistributedDelay.ExponentialShapelet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DistributedDelay/ExponentialShapelet.lean) · 52 public theorems · 7 definitions · 813 lines

This module develops half-line orthonormal Laguerre functions and Bergé's exponential shapelet basis for distributed-delay memory kernels on `L²((0, ∞))`:

- **Half-line Laguerre functions and exponential shapelets**: defines `Dynamics.halfLineLaguerreFun` of order `α > -1` and scale `β > 0` by multiplying the `Gamma(α + 1, 2 / β)`-orthonormal Laguerre polynomials by `√(gammaPDFReal (α + 1) (2 / β))`, specializes to `α = 0` to obtain the exponential shapelets `Dynamics.exponentialShapelet`, and defines the shapelet expansion coefficients `Dynamics.exponentialShapeletCoeff` and finite partial sums `Dynamics.exponentialShapeletPartialSum`.
- **Unitary weight-stripping isomorphism and `L²((0, ∞))` Hilbert basis**: constructs the linear isometric equivalence `Dynamics.gammaToHalfLineL2Equiv` from `Lp 𝕜 2 (gammaMeasure (α + 1) (2 / β))` onto `Lp 𝕜 2 (volume.restrict (Set.Ioi 0))` via `TauCeti.weightL2Isometry`, transports the Gamma-weighted Laguerre Hilbert basis along it to obtain `Dynamics.halfLineLaguerreHilbertBasis` and `Dynamics.exponentialShapeletHilbertBasis`, and establishes half-line `L²` orthonormality, unconditional `HasSum` expansion, `L²` partial-sum convergence, and Parseval's identity.
- **Gamma-PDF superposition, constant total integral, sparsity, and memory convergence**: decomposes every `exponentialShapelet β n` as an explicit finite binomial combination of integer-shape Gamma densities `gammaPDFReal (k + 1) (1 / β)`, proves `L¹` integrability with `n`-independent total integral `√(2 * β)`, exhibits exact single-mode sparsity for the matched exponential delay kernel `gammaPDFReal 1 (1 / T)`, and proves quantitative Cauchy–Schwarz bounds and convergence for truncated shapelet distributed-memory integrals.

**Main declarations**

- `Dynamics.halfLineLaguerreFun`, `Dynamics.halfLineLaguerreFun_def`, `Dynamics.halfLineLaguerreFun_of_neg`, `Dynamics.halfLineLaguerreFun_of_pos`, `Dynamics.measurable_halfLineLaguerreFun`.
- `Dynamics.exponentialShapelet`, `Dynamics.exponentialShapelet_def`, `Dynamics.exponentialShapelet_of_neg`, `Dynamics.exponentialShapelet_of_nonneg`, `Dynamics.exponentialShapelet_zero_index`, `Dynamics.exponentialShapelet_one_index`, `Dynamics.exponentialShapelet_eq_halfLineLaguerreFun_of_pos`, `Dynamics.exponentialShapelet_ae_eq_halfLineLaguerreFun_Ioi`, `Dynamics.measurable_exponentialShapelet`, `Dynamics.continuousOn_exponentialShapelet_Ici`.
- `Dynamics.exponentialShapeletCoeff`, `Dynamics.exponentialShapeletCoeff_def`, `Dynamics.exponentialShapeletCoeff_zero_right`, `Dynamics.exponentialShapeletCoeff_add`, `Dynamics.exponentialShapeletCoeff_smul`, `Dynamics.exponentialShapeletCoeff_neg`, `Dynamics.exponentialShapeletPartialSum`, `Dynamics.exponentialShapeletPartialSum_def`, `Dynamics.exponentialShapeletPartialSum_zero`, `Dynamics.exponentialShapeletPartialSum_succ`, `Dynamics.exponentialShapeletPartialSum_of_neg`.
- `Dynamics.gammaToHalfLineL2Equiv`, `Dynamics.coeFn_gammaToHalfLineL2Equiv`, `Dynamics.coeFn_gammaToHalfLineL2Equiv_symm`, `Dynamics.halfLineLaguerreHilbertBasis`, `Dynamics.halfLineLaguerreHilbertBasis_apply`, `Dynamics.coeFn_halfLineLaguerreHilbertBasis`, `Dynamics.exponentialShapeletHilbertBasis`, `Dynamics.exponentialShapeletHilbertBasis_def`, `Dynamics.coeFn_exponentialShapeletHilbertBasis`, `Dynamics.memLp_exponentialShapelet_Ioi`, `Dynamics.integral_Ioi_exponentialShapelet_mul`, `Dynamics.repr_exponentialShapeletHilbertBasis_real`, `Dynamics.hasSum_exponentialShapelet`, `Dynamics.memLp_exponentialShapeletPartialSum_Ioi`, `Dynamics.tendsto_lp_exponentialShapeletPartialSum`, `Dynamics.tendsto_eLpNorm_sub_exponentialShapeletPartialSum`, `Dynamics.hasSum_sq_exponentialShapeletCoeff`, `Dynamics.summable_sq_exponentialShapeletCoeff`, `Dynamics.tsum_sq_exponentialShapeletCoeff`.
- `Dynamics.exponentialShapelet_eq_sum_gammaPDFReal`, `Dynamics.exponentialShapelet_eq_sum_erlangKernel`, `Dynamics.distributedMemory_exponentialShapelet_eq_sum`, `Dynamics.integrable_exponentialShapelet`, `Dynamics.integrableOn_exponentialShapelet_Ioi`, `Dynamics.integral_Ioi_exponentialShapelet`, `Dynamics.integral_exponentialShapelet`, `Dynamics.exponentialShapeletCoeff_gammaPDFReal_one`, `Dynamics.exponentialShapeletCoeff_gammaPDFReal_one_zero`, `Dynamics.exponentialShapeletCoeff_gammaPDFReal_one_succ`, `Dynamics.memLp_gammaPDFReal_one_Ioi`, `Dynamics.integral_Ioi_sq_gammaPDFReal_one`, `Dynamics.abs_integral_Ioi_sub_exponentialShapeletPartialSum_le`, `Dynamics.tendsto_integral_Ioi_exponentialShapeletPartialSum_mul`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Dynamics.DistributedDelay.ExponentialShapelet` covering half-line orthonormal Laguerre functions and Bergé's exponential shapelet Hilbert basis for distributed-delay memory kernels in L^2((0, infty)). (53 declarations; Bergé, Massey, Baghi & Touboul 2019; Szegő 1939)

**Sources**: [Szegő 1939](https://doi.org/10.1090/coll/023), *Orthogonal Polynomials*; [MacDonald 1978](https://doi.org/10.1007/978-3-642-93107-9), *Time Lags in Biological Models*; [Bergé, Massey, Baghi & Touboul 2019](https://doi.org/10.1093/mnras/stz787), *Exponential shapelets: basis functions for data analysis of isolated features*


### Distributed Delay Kernels, Mean-Delay Rescaling, and Laplace–Fourier Calculus

`PaperLib.Dynamics.DistributedDelay.Kernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DistributedDelay/Kernel.lean) · 120 public theorems · 16 definitions · 1,334 lines

Domain-agnostic distributed-delay kernel theory on $[0, \infty)$:

1. Delay densities (`IsDelayDensity`, generalizing `Dynamics.IsTimeDelayKernel`), finite mean delay (`HasFiniteMeanDelay`, `meanDelay`, bridged to `Dynamics.delayKernelMean`), exponential moments (`HasExpMoment`), and mean-delay rescaling (`rescaledKernel`, `unrescaledKernel`).
2. Borel-measure and density Laplace/cosine/sine transforms (`measureLaplace`, `measureCos`, `measureSin`, `kernelLaplace`, `kernelCos`, `kernelSin`), Dirac evaluations, bounds, continuity/holomorphy, first-moment Lipschitz bound, and derivatives.
3. Canonical uniform (`uniformDelayKernel`, `normalizedUniformKernel`) and Erlang/gamma (`erlangDelayKernel`, `normalizedErlangKernel`, specializing `Dynamics.erlangKernel`) kernels and sharpness witnesses.

**Main declarations**

- `Dynamics.IsDelayDensity`, `Dynamics.IsTimeDelayKernel.isDelayDensity`, `Dynamics.HasFiniteMeanDelay`, `Dynamics.meanDelay`, `Dynamics.meanDelay_eq_delayKernelMean`, `Dynamics.HasExpMoment`, `Dynamics.rescaledKernel`, `Dynamics.unrescaledKernel`, `Dynamics.measureLaplace`, `Dynamics.measureCos`, `Dynamics.measureSin`, `Dynamics.kernelLaplace`, `Dynamics.kernelCos`, `Dynamics.kernelSin`, `Dynamics.norm_kernelLaplace_sub_one_le`, `Dynamics.continuousOn_kernelLaplace`, `Dynamics.differentiableOn_kernelLaplace_re_pos`, `Dynamics.hasDerivAt_kernelCos`, `Dynamics.hasDerivAt_kernelSin`, `Dynamics.hasDerivAt_kernelLaplace_of_hasExpMoment`, `Dynamics.deriv_kernelLaplace_mul_I`, `Dynamics.uniformDelayKernel`, `Dynamics.normalizedUniformKernel`, `Dynamics.erlangDelayKernel`, `Dynamics.normalizedErlangKernel`, `Dynamics.erlangDelayKernel_eq_gammaPDFReal`, `Dynamics.isDelayDensity_pareto_not_hasFiniteMeanDelay`, `Dynamics.hasFiniteMeanDelay_pareto_not_hasExpMoment`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Dynamics.DistributedDelay.Kernel` covering distributed-delay densities on [0, infty), mean-delay rescaling, exponential moments, Erlang and uniform delay kernels, and Laplace–Fourier transform calculus. (120 declarations; Cooke & Grossman 1982; Cushing 1977; MacDonald 1978; Smith 2011)

**Sources**: [Cushing 1977](https://doi.org/10.1007/978-3-642-93073-7), *Integrodifferential Equations and Delay Models in Population Dynamics*; [MacDonald 1978](https://doi.org/10.1007/978-3-642-93107-9), *Time Lags in Biological Models*; [Smith 2011](https://doi.org/10.1007/978-1-4419-7646-8), *An Introduction to Delay Differential Equations with Applications to the Life Sciences*; [Cooke & Grossman 1982](https://doi.org/10.1016/0022-247x(82)90243-8), *Discrete delay, distributed delay and stability switches*


### Half-Line Laplace Transforms and Resolvent Convexity for Linear Delay Equations

`PaperLib.Dynamics.DistributedDelay.LaplaceResolvent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DistributedDelay/LaplaceResolvent.lean) · 13 public theorems · 2 definitions · 587 lines

This module develops the half-line Laplace transform and moment-generating theory for measure-distributed linear delay differential equations on $\mathbb{R}$ with constant initial history $\phi \equiv c$. It establishes integrability on $(0, \infty)$ for spectral parameters $s > |\alpha|$, explicit scalar resolvent formulas in terms of the delay moment-generating integral $m_s(\mu) = \int \mathrm{e}^{-s\tau}\,\mathrm{d}\mu(\tau)$, the exact Jensen--resolvent defect identity comparing averaged point-delay transforms with the $\mu$-distributed transform, and the Dirac characterization of equality.

**Main declarations**

- `Dynamics.delayLaplaceMGF`: delay moment-generating integral $m_s(\mu)$.
- `Dynamics.delayLaplaceMGF_pos`, `Dynamics.delayLaplaceMGF_le_one`: positivity and unit bound on probability measures supported on $[0, \infty)$.
- `Dynamics.delayLaplaceTransform`: half-line Laplace transform $L_\mu(s)$ for constant history.
- `Dynamics.integrableOn_Ioi_delayLaplace`, `Dynamics.integrableOn_Ioi_constantDelayLaplace`: half-line Lebesgue integrability for $s > |\alpha|$.
- `Dynamics.integral_delayLaplaceTransform_eq`, `Dynamics.integral_constantDelayLaplaceTransform_eq`: explicit scalar resolvent formulas.
- `Dynamics.integral_delayLaplaceTransform_sub_eq`: exact Jensen--resolvent defect identity.
- `Dynamics.integral_delayLaplaceTransform_eq_iff`: Dirac characterization of transform equality.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Dynamics.DistributedDelay.LaplaceResolvent` covering half-line Laplace transforms, moment-generating functions, explicit scalar resolvent formulas, and resolvent convexity for measure-distributed linear delay equations. (13 declarations; Diekmann, van Gils, Verduyn Lunel & Walther 2012; Hale & Verduyn Lunel 1993; Corduneanu 1991)

**Sources**: [Diekmann, van Gils, Verduyn Lunel & Walther 2012](https://openalex.org/W1937028141), *Delay Equations: Functional-, Complex-, and Nonlinear Analysis*; [Hale & Verduyn Lunel 1993](https://doi.org/10.1007/978-1-4612-4342-7), *Introduction to Functional Differential Equations*; [Corduneanu 1991](https://doi.org/10.1017/cbo9780511569395), *Integral Equations and Applications*


### MacDonald's Linear Chain Stability and Quartic Routh–Hurwitz Boundaries

`PaperLib.Dynamics.DistributedDelay.LinearChainStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DistributedDelay/LinearChainStability.lean) · 20 public theorems · 3 definitions · 668 lines

This module develops two domain-agnostic pillars for linear-chain stability of distributed-delay differential equations with Erlang memory kernels, building on `PaperLib.Dynamics.DistributedDelay.ErlangChain` and `PaperLib.Analysis.ODE.QuarticRouthHurwitz`:

1. **Cubic and quartic Routh–Hurwitz strict instability and Hopf boundaries (`Polynomial`)**:
- `Polynomial.exists_re_pos_of_cubic_of_lt`, `Polynomial.exists_re_pos_of_quartic_of_lt`, and `Polynomial.quartic_hopf_boundary`.
2. **MacDonald's linear chain trick, Jacobian characteristic polynomial, and nonlinear local exponential stability (`ODE`)**:
- `ODE.linearChainField`, `ODE.erlangChainState`, `ODE.erlangChainState_succ_eq_distributedMemory`, `ODE.hasDerivAt_erlangChainState_succ`, and `ODE.isSol_linearChainField_iff_ide`.
- `ODE.linearChainJacobian`, `ODE.charpoly_linearChainJacobian`, and `ODE.aeval_charpoly_linearChainJacobian` (`(X - C α) * (X + C γ) ^ p - C β * C γ ^ p`, valid for all `p : ℕ` including `p = 0`), plus `ODE.hasFDerivAt_linearChainField_const`, `ODE.exists_ball_localExpDecay_linearChainField`, and `ODE.exists_quartic_linearChain_witnesses`.

**Main declarations**

- `Polynomial.exists_re_pos_of_cubic_of_lt`, `Polynomial.exists_re_pos_of_quartic_of_lt`, `Polynomial.quartic_hopf_boundary`.
- `ODE.linearChainField`, `ODE.linearChainField_def`, `ODE.linearChainField_zero`, `ODE.linearChainField_succ`, `ODE.erlangChainState`, `ODE.erlangChainState_def`, `ODE.erlangChainState_zero`, `ODE.erlangChainState_succ`, `ODE.erlangChainState_succ_eq_distributedMemory`, `ODE.hasDerivAt_erlangChainState_succ`, `ODE.isSol_linearChainField_iff_ide`.
- `ODE.linearChainJacobian`, `ODE.linearChainJacobian_def`, `ODE.linearChainJacobian_zero`, `ODE.linearChainJacobian_succ`, `ODE.charpoly_linearChainJacobian`, `ODE.aeval_charpoly_linearChainJacobian`, `ODE.hasFDerivAt_linearChainField_const`, `ODE.exists_ball_localExpDecay_linearChainField`, `ODE.exists_quartic_linearChain_witnesses`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Dynamics.DistributedDelay.LinearChainStability` covering MacDonald's linear-chain ODE reduction for Erlang distributed-delay equations, Jacobian matrices, and cubic and quartic Routh–Hurwitz Hopf stability boundaries. (20 declarations; MacDonald 1978; Cooke & Grossman 1982; Smith 2011)

**Sources**: [MacDonald 1978](https://doi.org/10.1007/978-3-642-93107-9), *Time Lags in Biological Models*; [Cushing 1977](https://doi.org/10.1007/978-3-642-93073-7), *Integrodifferential Equations and Delay Models in Population Dynamics*; [Smith 2011](https://doi.org/10.1007/978-1-4419-7646-8), *An Introduction to Delay Differential Equations with Applications to the Life Sciences*; [Cooke & Grossman 1982](https://doi.org/10.1016/0022-247x(82)90243-8), *Discrete delay, distributed delay and stability switches*


### Measure-Distributed Linear Delay Differential Equations

`PaperLib.Dynamics.DistributedDelay.MeasureLinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/DistributedDelay/MeasureLinear.lean) · 30 public theorems · 3 definitions · 356 lines

This module introduces the foundational Banach-space definitions and Volterra integral characterizations for autonomous linear delay differential equations with feedback distributed against a finite Borel measure $\mu$ on $[0, \infty)$: $$u'(t) = \alpha \int u(t - \tau)\,\mathrm{d}\mu(\tau) \quad (t \ge 0), \qquad u(t) = \phi(t) \quad (t \le 0).$$ Global existence, uniqueness via Bielecki contraction, canonical solution constructors, and delay-uniform growth bounds live in `PaperLib.Dynamics.DistributedDelay.BieleckiWellPosedness`.

**Main declarations**

- `Dynamics.pointDelayOp`: linear point-delay operator $(L_{\alpha, \delta} w)(t) = \alpha w(t - \delta)$.
- `Dynamics.IsConstantDelaySol`: solution predicate for $v'(t) = \alpha v(t - \delta)$ on $[0, \infty)$.
- `Dynamics.IsMeasureDelaySol`: solution predicate for the $\mu$-distributed delay equation.
- `Dynamics.isConstantDelaySol_iff_integral`, `Dynamics.isMeasureDelaySol_iff_integral`: equivalences with the Volterra integral equations.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Dynamics.DistributedDelay.MeasureLinear` covering foundational Banach-space definitions and Volterra integral characterizations for autonomous linear delay differential equations with feedback distributed against a finite Borel measure. (30 declarations; Hale & Verduyn Lunel 1993; Diekmann, van Gils, Verduyn Lunel & Walther 2012; Corduneanu 1991)

**Sources**: [Hale & Verduyn Lunel 1993](https://doi.org/10.1007/978-1-4612-4342-7), *Introduction to Functional Differential Equations*; [Diekmann, van Gils, Verduyn Lunel & Walther 2012](https://openalex.org/W1937028141), *Delay Equations: Functional-, Complex-, and Nonlinear Analysis*; [Corduneanu 1991](https://doi.org/10.1017/cbo9780511569395), *Integral Equations and Applications*


