# Levy Process — QuasiInfinitelyDivisibleExt – WienerHopf

Area `PaperLib.Probability.LevyProcess` of DeepMind's PaperLib: 116 modules, 3,210 public theorems, 591 definitions. This file is part 2 of 2 (37 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `QuasiInfinitelyDivisibleExt` | 40 | Quasi-Infinitely Divisible Probability Measures |
| `RaoEnergy` | 59 | Rao's Energy Functional, Hu–Sun–Zhang Fubini Bounds, and Sectorial Criteria |
| `RealCumulantDeriv` | 16 | Cumulant Derivatives and Exponential-Moment Transfer for 1D Infinitely Divisible Laws |
| `RealExponentialMoments` | 55 | One-Dimensional Lévy–Khintchine Representation and Real Exponential Moments |
| `RealLevySemigroup` | 13 | Real Lévy Process Convolution Semigroups, Triplets, and Exponential Moments |
| `ReflectedOde` | 16 | Two-Sided Reflected ODEs via Bielecki Contraction and Adaptedness |
| `ReflectedScaleExit` | 21 | Unconditional Reflected Exit Formulas, Scale-Function Renewal, and Expected Exit Times |
| `RenormalizedResolvent` | 40 | Renormalized Zero Resolvents and Skewed Harmonic Profiles |
| `ResolventDensity` | 14 | Unconditional Spitzer Expectation Identities, Tonelli CDF Identities, and Resolvent Densities |
| `ScaleFunction` | 49 | Analytic Theory of Scale Functions for Spectrally One-Sided Lévy Processes |
| `ScaleFunctionExistence` | 9 | Unconditional Existence of Scale Functions and Two-Sided Exit Formulas |
| `SelfDecomposable` | 78 | Self-Decomposable Distributions on $\mathbb{R}$ and Sato's $a$-Remainder Triplets |
| `SkorokhodAldous` | 18 | Aldous Tightness in Skorokhod Space and Lévy Process Bridges |
| `SkorokhodDifferential` | 43 | Pathwise Stability, Continuity, and Right-Differential Equations for Skorokhod Reflection |
| `SkorokhodReflection` | 64 | Pathwise Skorokhod Reflection, First-Upcrossing Times, and Boundary Integral Equations |
| `SpectrallyOneSided` | 34 | Spectrally One-Sided Lévy Processes: Laplace Exponents and First-Passage Theory |
| `StableDifferenceMoment` | 20 | Negative Fractional Moments of Differences of Independent Positive Strictly `α`-Stable Variables |
| `StableExitRate` | 19 | Small-Deviation Strip Exit Rate for Strictly `α`-Stable Lévy Processes |
| `StableProkhorov` | 13 | Prokhorov's Functional Limit Theorem for Strictly $\alpha$-Stable Random Walks |
| `StableTubeSupport` | 12 | Open-Tube Support and Target-Hitting Positivity for Strictly `α`-Stable Lévy Processes |
| `StationaryOrnsteinUhlenbeck` | 9 | Stationary Distributions of Lévy-Driven Ornstein–Uhlenbeck Processes |
| `StorageErgodic` | 26 | Storage Workload Markov Chains, Harris Recurrence, and Cesàro Ergodic Theorems |
| `StorageWorkload` | 48 | Storage Workload Reflection, Kella–Boxma–Mandjes Transform, and Pollaczek–Khintchine |
| `StreamTractability` | 20 | Turnstile Stream Tractability and the Fourier–Hahn–Lévy Conjecture |
| `SubordinatorCumulants` | 12 | Cumulants of Pure-Jump Subordinators and Independent Convolutions |
| `SubordinatorFourier` | 54 | Fourier Exponents, Power-Law Integral Bounds, and Independent Sums of Subordinators |
| `SubordinatorLIL` | 7 | Bertoin's Law of the Iterated Logarithm for Subordinators |
| `SymmetricDynkin` | 14 | Closed-Ball Strict Exit Times and Stopped Pure-Jump Dynkin Identities |
| `SymmetricGenerator` | 19 | Symmetric Nonlocal Jump Generators and Small-Jump Second Moment Bounds |
| `SymmetricStable` | 13 | Open-Ball Exit Times and Quasi-Left-Continuity for Symmetric Lévy Processes |
| `TemperedStable` | 71 | Pure-Jump Finite-Variation Lévy Exponents, Tail Moments, and Tempered Stable Families |
| `TemperedStableSubordinator` | 29 | Tempered `α`-Stable Subordinators: Exponential Tilting, Fractional Moments, and PRM Realization |
| `TwoSidedExit` | 54 | Two-Sided Exit Theory, Strong Markov Property, and Pistorius Reflected Exit Formulas |
| `TwoSidedRegulator` | 26 | Canonical Two-Sided Skorokhod Regulators, Solution Problem, and Adaptedness |
| `TwoSidedSkorokhod` | 25 | Two-Sided Skorokhod Reflection on `[a, b]` |
| `UnitPoissonProcess` | 16 | Unit-Rate Poisson Processes, Independent Families, and Functional Strong Law |
| `WienerHopf` | 18 | Continuous-Time Wiener–Hopf Factorization, Spitzer's Identity, and Overflow at Zero |

### Quasi-Infinitely Divisible Probability Measures

`PaperLib.Probability.LevyProcess.QuasiInfinitelyDivisibleExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LevyProcess/QuasiInfinitelyDivisibleExt.lean) · 40 public theorems · 5 definitions · 946 lines

Flags: 1 formalization caveat

Algebraic and Fourier-analytic foundations of quasi-infinitely divisible probability measures under standard Lean axioms (`IsConvQuasiInfinitelyDivisible`, 1D Euclidean bridges, compound Poisson and Gamma laws, continuous Bernoulli laws and separation witnesses, and Lévy–Khintchine second-difference and bounded-step modulus lower bounds).

**Public declarations** (extracted from source; the module docstring lists none)

`IsConvQuasiInfinitelyDivisible`, `isConvQuasiInfinitelyDivisible_def`, `isConvQuasiInfinitelyDivisible_iff`, `IsConvQuasiInfinitelyDivisible.isProbabilityMeasure`, `IsConvQuasiInfinitelyDivisible.exists_infinitelyDivisible_conv`, `IsInfinitelyDivisible.isConvQuasiInfinitelyDivisible`, `isQuasiInfinitelyDivisible_dirac_zero`, `IsConvQuasiInfinitelyDivisible.conv`, `IsConvQuasiInfinitelyDivisible.map`, `isInfinitelyDivisible_map_addEquiv_iff`, `isQuasiInfinitelyDivisible_map_addEquiv_iff`, `isInfinitelyDivisible_dirac_of_module`, `isQuasiInfinitelyDivisible_dirac`, `IsInfinitelyDivisible.affineMap`, `IsConvQuasiInfinitelyDivisible.affineMap`, `isInfinitelyDivisible_real_iff_euclideanSpace`, `isQuasiInfinitelyDivisible_real_iff_euclideanSpace`, `IsConvQuasiInfinitelyDivisible.charFun_ne_zero`, `IsInfinitelyDivisible.charFun_real_ne_zero`, `IsConvQuasiInfinitelyDivisible.charFun_real_ne_zero`, `isInfinitelyDivisible_compoundPoisson`, `isInfinitelyDivisible_gammaMeasure`, `charFun_gammaMeasure_one`, `continuousBernoulliPDFReal`, `continuousBernoulliPDFReal_def`, `continuousBernoulliPDFReal_of_notMem_Icc`, `continuousBernoulliPDFReal_half_of_mem_Icc`, `continuousBernoulliPDFReal_of_mem_Icc_of_ne_half`, `continuousBernoulliPDFReal_nonneg`, `measurable_continuousBernoulliPDFReal`, `continuousBernoulliMeasure`, `continuousBernoulliMeasure_def`, `continuousBernoulliMeasure_half`, `isProbabilityMeasure_continuousBernoulliMeasure`, `charFun_continuousBernoulliMeasure_of_ne_half`, `isQuasiInfinitelyDivisible_continuousBernoulliMeasure`, `isQuasiInfinitelyDivisible_continuousBernoulliMeasure_two_thirds`, `charFun_continuousBernoulliMeasure_half_two_pi`, `not_isQuasiInfinitelyDivisible_continuousBernoulliMeasure_half`, `IsInfinitelyDivisible.pow_four_norm_charFun_le` …

**Literature-linked results**

- *theorem, close match* — Establishes algebraic closure properties, continuous-Bernoulli separation witnesses, and logarithmic second-difference modulus bounds for quasi-infinitely divisible laws. (40 declarations; Lindner, Pan & Sato 2018; Puri & Goldie 1979)

**Sources**: [Applebaum 2009](https://doi.org/10.1017/cbo9780511809781), *Lévy Processes and Stochastic Calculus*; [Berg & Forst 1975](https://doi.org/10.1007/978-3-642-66128-0), *Potential Theory on Locally Compact Abelian Groups*; [Lindner, Pan & Sato 2018](https://doi.org/10.1090/tran/7249), *On quasi-infinitely divisible distributions*; [Puri & Goldie 1979](https://doi.org/10.1017/s0021900200046271), *Poisson mixtures and quasi-infinite divisibility of distributions*


### Rao's Energy Functional, Hu–Sun–Zhang Fubini Bounds, and Sectorial Criteria

`PaperLib.Probability.LevyProcess.RaoEnergy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LevyProcess/RaoEnergy.lean) · 59 public theorems · 11 definitions · 963 lines

Fourier-analytic energy theory for a complex symbol $\psi : \mathbb{R}^d \to \mathbb{C}$ with $\mathrm{Re}(\psi) \ge 0$ and finite Borel measures $\nu$ on $\mathbb{R}^d$ via `MeasureTheory.charFun ν`.

**Main definitions**

- `ProbabilityTheory.realPartA`, `ProbabilityTheory.absOneAddPsiB`: the shifted real part $A_\psi(z) = 1 + \mathrm{Re}(\psi(z))$ and modulus $B_\psi(z) = \|1 + \psi(z)\|$.
- `ProbabilityTheory.HasFiniteOneEnergy`, `ProbabilityTheory.oneEnergy`: finite $1$-energy measures and the $1$-energy integral $\mathcal{E}_1(\psi, \nu) = \int (A_\psi / B_\psi^2) \|\hat{\nu}\|^2\,dz$.
- `ProbabilityTheory.raoFunctionalC`, `ProbabilityTheory.raoTruncatedFunctionalC`: Rao's resolvent functional $c(\lambda)$ and its truncated counterpart $c_{\le \lambda}(\lambda)$ on $\{A_\psi \le \lambda\}$.
- `ProbabilityTheory.SatisfiesRaoEnergyCriterion`, `ProbabilityTheory.HasBoundedRaoTruncatedFunctional`: Rao's vanishing-limit energy criterion $c(\lambda) \to 0$ and existence of a finite $\lambda \to \infty$ limit of $c(\lambda)$ for every finite $1$-energy measure.
- `ProbabilityTheory.SatisfiesKandaForstCondition`, `ProbabilityTheory.SatisfiesRaoCondition`: the Kanda–Forst and generalized Rao sectorial growth conditions on $|\mathrm{Im}\,\psi|$.

**Main results**

- `ProbabilityTheory.tendsto_sub_raoTruncatedFunctionalC_zero` and `ProbabilityTheory.tendsto_raoFunctionalC_iff_tendsto_raoTruncatedFunctionalC`: DCT tail reduction showing $c(\lambda) - c_{\le \lambda}(\lambda) \to 0$ as $\lambda \to \infty$.
- `ProbabilityTheory.integral_Ico_mul_setIntegral_rao_eq`: Fubini interchange on $[a, b) \times s$ for the weighted Rao resolvent kernel.
- `ProbabilityTheory.lintegral_Ici_inv_mul_raoKernel_le` and `ProbabilityTheory.setIntegral_Ici_inv_mul_setIntegral_le_mul_le`: Hu–Sun–Zhang radial and Tonelli bounds on the low-ratio region $\{B_\psi \le A_\psi f(A_\psi)\}$.
- `ProbabilityTheory.satisfiesRaoEnergyCriterion_iff_tendsto_gt_mul_of_hasBounded`: high-ratio characterization of Rao's energy criterion.
- `ProbabilityTheory.SatisfiesRaoCondition.satisfiesRaoEnergyCriterion_of_hasBounded` and `ProbabilityTheory.SatisfiesKandaForstCondition.satisfiesRaoEnergyCriterion`: sectorial criteria implying Rao's energy criterion.

**Literature-linked results**

- *theorem, close match* — Establishes Fubini energy bounds, equivalences among bounded Rao energy functionals, and sufficiency of sectorial conditions for Rao's energy criterion. (59 declarations; Silverstein 1977; Chung & Walsh 2005; Le Jan 1983)

**Sources**: [Berg & Forst 1975](https://doi.org/10.1007/978-3-642-66128-0), *Potential Theory on Locally Compact Abelian Groups*; [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Silverstein 1977](https://doi.org/10.1007/bf00535011), *The sector condition implies that semipolar sets are quasi-polar*; [Chung & Walsh 2005](https://doi.org/10.1007/0-387-28696-9), *Markov Processes, Brownian Motion, and Time Symmetry*; [Le Jan 1983](https://doi.org/10.2969/jmsj/03510037), *Quasi-continuous functions and Hunt processes*


### Cumulant Derivatives and Exponential-Moment Transfer for 1D Infinitely Divisible Laws

`PaperLib.Probability.LevyProcess.RealCumulantDeriv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LevyProcess/RealCumulantDeriv.lean) · 16 public theorems · 0 definitions · 759 lines

Develops real-variable cumulant differentiation, convolution-based weight transfer, and quadratic and weighted exponential Lévy-measure integrability for one-dimensional infinitely divisible probability distributions on $\mathbb{R}$ relative to `ProbabilityTheory.RealLevyTriplet`:

1. **Characteristic-exponent bound and canonical triplet evaluations**: proves the second-order Fourier remainder bound `norm_cexp_mul_I_sub_one_sub_le_half_sq`, the direct characteristic function representation `charFun_eq_exp_realLevyExponent`, infinite divisibility of `gaussianReal` and `compoundPoissonSemigroup` on $\mathbb{R}$, and exact evaluations of `RealLevyTriplet.ofInfinitelyDivisible`.
2. **Convolution weight transfer and weighted Lévy integrability**: establishes the general submultiplicative/subadditive weight-transfer theorem `lintegral_levyMeasure_restrict_lt_top_of_conv` and deduces `integrable_exp_abs_levyMeasure_restrict`, `integrable_sq_levyMeasure`, `integrable_sq_levyMeasure_Iic`, `integrable_sq_mul_exp_levyMeasure_Ioi`, `integrable_abs_mul_exp_levyMeasure_restrict`, and `integrable_realLevyExpKernel` from a two-sided exponential moment $\int e^{B|x|}\,\mathrm{d}\nu$.
3. **Closed-interval CGF identity and cumulant derivatives**: derives `cgf_eq_realLevyExp` on $[-B, B]$ from `RealExponentialMoments` and differentiates under the integral sign over $\mathbb{R}$ to obtain `deriv_cgf_eq_realLevy` on $(-B, B)$ and `iteratedDeriv_two_cgf_zero_eq_realLevy` at $0$.

**Main declarations**

- `ProbabilityTheory.norm_cexp_mul_I_sub_one_sub_le_half_sq`, `ProbabilityTheory.charFun_eq_exp_realLevyExponent`, `ProbabilityTheory.IsInfinitelyDivisible.gaussianReal`, `ProbabilityTheory.realLevyTriplet_ofInfinitelyDivisible_gaussianReal`, `ProbabilityTheory.IsInfinitelyDivisible.compoundPoissonSemigroup`, `ProbabilityTheory.realLevyTriplet_ofInfinitelyDivisible_compoundPoisson`.
- `ProbabilityTheory.lintegral_levyMeasure_restrict_lt_top_of_conv`, `ProbabilityTheory.integrable_exp_abs_levyMeasure_restrict`, `ProbabilityTheory.integrable_sq_levyMeasure`, `ProbabilityTheory.integrable_sq_levyMeasure_Iic`, `ProbabilityTheory.integrable_sq_mul_exp_levyMeasure_Ioi`, `ProbabilityTheory.integrable_abs_mul_exp_levyMeasure_restrict`, `ProbabilityTheory.integrable_realLevyExpKernel`.
- `ProbabilityTheory.cgf_eq_realLevyExp`, `ProbabilityTheory.deriv_cgf_eq_realLevy`, `ProbabilityTheory.iteratedDeriv_two_cgf_zero_eq_realLevy`.

**Literature-linked results**

- *theorem, close match* — Proves real-variable cumulant differentiation formulas and transfers exponential and quadratic moment integrability between 1D infinitely divisible laws and their Lévy measures. (16 declarations; Embrechts, Goldie & Veraverbeke 1979; de Acosta 1980; Kallenberg 2021)

**Sources**: [Applebaum 2009](https://doi.org/10.1017/cbo9780511809781), *Lévy Processes and Stochastic Calculus*; [Kyprianou 2014](https://doi.org/10.1007/978-3-642-37632-0), *Fluctuations of Lévy Processes with Applications: Introductory Lectures*; [Embrechts, Goldie & Veraverbeke 1979](https://doi.org/10.1007/bf00535504), *Subexponentiality and infinite divisibility*; [de Acosta 1980](https://doi.org/10.1214/aop/1176994786), *Exponential Moments of Vector Valued Random Series and Triangular Arrays*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### One-Dimensional Lévy–Khintchine Representation and Real Exponential Moments

`PaperLib.Probability.LevyProcess.RealExponentialMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LevyProcess/RealExponentialMoments.lean) · 55 public theorems · 15 definitions · 1,453 lines

Establishes the canonical one-dimensional Lévy–Khintchine theory on $\mathbb{R}$ relative to the unit-ball truncation $x \mapsto x \mathbf{1}_{\{|x| \le 1\}}$, exact distributional specializations, and Sato's exponential-moment characterization and moment/cumulant generating function identities (Sato Theorems 25.3 and 25.17):

1. **Canonical 1D isometry and unit-ball triplets** (`ProbabilityTheory.realEquivEuc1`, `ProbabilityTheory.RealLevyTriplet`, `ProbabilityTheory.RealLevyTriplet.toLevyTriplet`, `ProbabilityTheory.RealLevyTriplet.ofLevyTriplet`, `ProbabilityTheory.RealLevyTriplet.equivLevyTriplet`): explicit bijection between unit-ball 1D triplets and `LevyTriplet 1`, driven by the truncation-difference bound `ProbabilityTheory.abs_div_one_add_sq_sub_indicator_le`.
2. **One-dimensional Lévy–Khintchine representation** (`ProbabilityTheory.realLevyExponent`, `ProbabilityTheory.realLevyMeasure`, `ProbabilityTheory.charFun_realLevyMeasure`, `ProbabilityTheory.existsUnique_realLevyTriplet_of_isInfinitelyDivisible`, `ProbabilityTheory.RealLevyTriplet.ofInfinitelyDivisible`): pushforward identification, uniqueness, and existence for every infinitely divisible probability measure on $\mathbb{R}$.
3. **Exact specializations** (`ProbabilityTheory.realLevyMeasure_gaussian`, `ProbabilityTheory.realLevyMeasure_compoundPoisson_shift`, `ProbabilityTheory.realLevyMeasure_poisson_affine`): real Gaussians, shifted compound Poisson laws, and affine-transformed Poisson distributions.
4. **Real exponential moments and cumulants** (`ProbabilityTheory.realLevyCumulant`, `ProbabilityTheory.integrable_exp_mul_realLevyMeasure_iff`, `ProbabilityTheory.integrable_realLevyCumulantKernel_of_integrableOn`, `ProbabilityTheory.mgf_id_realLevyMeasure`, `ProbabilityTheory.cgf_id_realLevyMeasure`, `ProbabilityTheory.integrableOn_exp_mul_of_nonpos`): big-jump / small-jump factorization at threshold $1$, uniform second-moment approximation for bounded jumps via `TauCeti.tendsto_lintegral_of_sq_bound`, and automatic positive exponential moments for spectrally negative laws.
5. **Non-vacuity and sharpness witnesses**: Gaussian plus negative-Dirac positive witness, an affine Poisson witness, and the geometric-tail discrete measure $\sum_{n \ge 2} 2^{-n} \delta_n$ witnessing sharpness at $p = 1$.

**Main declarations**

- `ProbabilityTheory.realEquivEuc1`, `ProbabilityTheory.abs_div_one_add_sq_sub_indicator_le`, `ProbabilityTheory.integrable_realLevyTruncDiff`.
- `ProbabilityTheory.RealLevyTriplet`, `ProbabilityTheory.RealLevyTriplet.toLevyTriplet`, `ProbabilityTheory.RealLevyTriplet.ofLevyTriplet`, `ProbabilityTheory.RealLevyTriplet.equivLevyTriplet`.
- `ProbabilityTheory.realLevyKernel`, `ProbabilityTheory.realLevyExponent`, `ProbabilityTheory.realLevyMeasure`, `ProbabilityTheory.charFun_realLevyMeasure`, `ProbabilityTheory.isInfinitelyDivisible_realLevyMeasure`, `ProbabilityTheory.existsUnique_realLevyTriplet_of_isInfinitelyDivisible`, `ProbabilityTheory.RealLevyTriplet.ofInfinitelyDivisible`.
- `ProbabilityTheory.realLevyMeasure_gaussian`, `ProbabilityTheory.realLevyMeasure_compoundPoisson_shift`, `ProbabilityTheory.realLevyMeasure_poisson_affine`.
- `ProbabilityTheory.realLevyCumulantKernel`, `ProbabilityTheory.realLevyCumulant`, `ProbabilityTheory.integrable_exp_mul_realLevyMeasure_iff`, `ProbabilityTheory.integrable_realLevyCumulantKernel_of_integrableOn`, `ProbabilityTheory.mgf_id_realLevyMeasure`, `ProbabilityTheory.cgf_id_realLevyMeasure`, `ProbabilityTheory.integrableOn_exp_mul_of_nonpos`.
- `ProbabilityTheory.posWitnessTriplet`, `ProbabilityTheory.sharpWitnessTriplet`.

**Literature-linked results**

- *theorem, exact match* — Proves that E[exp(c X)] &lt; infinity holds if and only if the large-jump restriction of the Lévy measure integrates exp(c x), and establishes exact MGF/CGF formulas. (55 declarations; Embrechts, Goldie & Veraverbeke 1979; de Acosta 1980; Applebaum 2004)

**Sources**: [Applebaum 2009](https://doi.org/10.1017/cbo9780511809781), *Lévy Processes and Stochastic Calculus*; [Kyprianou 2014](https://doi.org/10.1007/978-3-642-37632-0), *Fluctuations of Lévy Processes with Applications: Introductory Lectures*; [Embrechts, Goldie & Veraverbeke 1979](https://doi.org/10.1007/bf00535504), *Subexponentiality and infinite divisibility*; [de Acosta 1980](https://doi.org/10.1214/aop/1176994786), *Exponential Moments of Vector Valued Random Series and Triangular Arrays*; [Applebaum 2004](https://doi.org/10.1017/cbo9780511755323), *Lévy Processes and Stochastic Calculus*


### Real Lévy Process Convolution Semigroups, Triplets, and Exponential Moments

`PaperLib.Probability.LevyProcess.RealLevySemigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LevyProcess/RealLevySemigroup.lean) · 13 public theorems · 2 definitions · 409 lines

Establishes the correspondence between real càdlàg Lévy processes, their marginal convolution semigroups, their canonical one-dimensional unit-ball Lévy triplets, and their characteristic and cumulant-generating functions:

1. **Convolution semigroup and triplet scaling** (`ProbabilityTheory.IsLevyProcess.isConvSemigroup_map`, `ProbabilityTheory.RealLevyTriplet.smul`, `ProbabilityTheory.realLevyExponent_smul`, `ProbabilityTheory.realLevyCumulant_smul`).
2. **Marginal characteristic function and law** (`ProbabilityTheory.IsLevyProcess.realLevyTriplet`, `ProbabilityTheory.IsLevyProcess.charFun_map_eq`, `ProbabilityTheory.IsLevyProcess.map_eq_realLevyMeasure_smul`).
3. **Exponential-moment and cumulant formulas** (`ProbabilityTheory.IsLevyProcess.integrable_exp_mul_iff`, `ProbabilityTheory.IsLevyProcess.cgf_eq_mul_realLevyCumulant`, `ProbabilityTheory.realLevyCumulant_le_of_nonpos`), including the quadratic upper bound on positive cumulants for spectrally negative triplets.
4. **Threshold selection** (`ProbabilityTheory.exists_pos_measure_Ici_pos_and_singleton_zero`): existence of an atom-free positive truncation level with positive tail mass.

**Main declarations**

- `ProbabilityTheory.IsLevyProcess.isConvSemigroup_map`, `ProbabilityTheory.RealLevyTriplet.smul`, `ProbabilityTheory.realLevyExponent_smul`, `ProbabilityTheory.realLevyCumulant_smul`.
- `ProbabilityTheory.IsLevyProcess.realLevyTriplet`, `ProbabilityTheory.IsLevyProcess.realLevyTriplet_def`, `ProbabilityTheory.IsLevyProcess.charFun_map_eq`, `ProbabilityTheory.IsLevyProcess.map_eq_realLevyMeasure_smul`.
- `ProbabilityTheory.IsLevyProcess.integrable_exp_mul_iff`, `ProbabilityTheory.IsLevyProcess.cgf_eq_mul_realLevyCumulant`, `ProbabilityTheory.realLevyCumulant_le_of_nonpos`, `ProbabilityTheory.exists_pos_measure_Ici_pos_and_singleton_zero`.

**Literature-linked results**

- *theorem, close match* — Proves convolution-semigroup laws, time-t characteristic function formulas, and exponential-moment/MGF characterizations for real càdlàg Lévy processes. (13 declarations; Kallenberg 2021; Applebaum 2004; Embrechts, Goldie & Veraverbeke 1979)

**Sources**: [Applebaum 2009](https://doi.org/10.1017/cbo9780511809781), *Lévy Processes and Stochastic Calculus*; [Kyprianou 2014](https://doi.org/10.1007/978-3-642-37632-0), *Fluctuations of Lévy Processes with Applications: Introductory Lectures*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Applebaum 2004](https://doi.org/10.1017/cbo9780511755323), *Lévy Processes and Stochastic Calculus*; [Embrechts, Goldie & Veraverbeke 1979](https://doi.org/10.1007/bf00535504), *Subexponentiality and infinite divisibility*


### Two-Sided Reflected ODEs via Bielecki Contraction and Adaptedness

`PaperLib.Probability.LevyProcess.ReflectedOde` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LevyProcess/ReflectedOde.lean) · 16 public theorems · 8 definitions · 886 lines

Flags: 1 formalization caveat

This module establishes existence, uniqueness, continuous path regularity, and raw-filtration strong adaptedness for two-sided reflected ordinary differential equations on `[a, b]` driven by continuous paths and locally Lipschitz drifts `μ(t, z)`.

**Main declarations**

- Driving integral path and fixed-point solution operators: `twoSidedSkorokhodOdeDriver`, `twoSidedSkorokhodOdeReflect`, `twoSidedSkorokhodOdeLower`, `twoSidedSkorokhodOdeUpper`, `twoSidedSkorokhodOdeDriver_def`, `twoSidedSkorokhodOdeDriver_apply`, `twoSidedSkorokhodOdeLower_def`, `twoSidedSkorokhodOdeLower_apply`, `twoSidedSkorokhodOdeUpper_def`, `twoSidedSkorokhodOdeUpper_apply`.
- Existence, regularity, and uniqueness: `continuousOn_twoSidedSkorokhodOdeReflect`, `twoSidedSkorokhodOdeReflect_eq`, `twoSidedSkorokhodOdeReflect_mem_Icc`, `twoSidedSkorokhodOdeReflect_zero`, `isTwoSidedSkorokhodSolution_twoSidedSkorokhodOdeReflect`, `eqOn_of_twoSidedSkorokhodOdeSolution`, `existsUnique_twoSidedSkorokhodOdeSolution`.
- Raw-filtration strong adaptedness: `stronglyAdapted_twoSidedSkorokhodOdeReflect`, `stronglyAdapted_twoSidedSkorokhodOdeLower`, `stronglyAdapted_twoSidedSkorokhodOdeUpper`.

**Literature-linked results**

- *theorem, close match* — Proves global existence, uniqueness, continuity, and raw-filtration adaptedness for two-sided reflected ODEs via Bielecki-weighted Banach contraction. (17 declarations; Kruk, Lehoczky, Ramanan & Shreve 2007; Lions & Sznitman 1984; Tanaka 1979)

**Sources**: [Whitt 2002](https://doi.org/10.1007/b97479), *Stochastic-Process Limits*; [Protter 2005](https://doi.org/10.1007/978-3-662-10061-5), *Stochastic Integration and Differential Equations*; [Kruk, Lehoczky, Ramanan & Shreve 2007](https://doi.org/10.1214/009117906000000890), *An explicit formula for the Skorokhod map on [0, a]*; [Lions & Sznitman 1984](https://doi.org/10.1002/cpa.3160370408), *Stochastic differential equations with reflecting boundary conditions*; [Tanaka 1979](https://doi.org/10.32917/hmj/1206135203), *Stochastic differential equations with reflecting boundary condition in convex regions*


### Unconditional Reflected Exit Formulas, Scale-Function Renewal, and Expected Exit Times

`PaperLib.Probability.LevyProcess.ReflectedScaleExit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LevyProcess/ReflectedScaleExit.lean) · 21 public theorems · 0 definitions · 1,009 lines

This module completes the unconditional fluctuation-theory API for reflected spectrally one-sided Lévy processes on top of `ScaleFunctionExistence.lean` and `TwoSidedExit.lean`:

1. **Unconditional Pistorius reflected exit Laplace transforms**: combining `hasTwoSidedExitFormulas_canonicalScaleFunction` / `hasTwoSidedExitFormulas_of_isScaleFunction` with `pistorius_inventory_exit_laplace` and `pistorius_storage_exit_laplace` for both `canonicalScaleFunction` (`r > 0`) and arbitrary `IsScaleFunction ψ r W` (`r ≥ 0`).
2. **Scale-function renewal equation**: for any $0$-scale function $W_0$ and $r > 0$, $$W^{(r)}(x) = W_0(x) + r \int_0^x W_0(y)\, W^{(r)}(x - y)\, \mathrm{d}y = W_0(x) + r \int_0^x W^{(r)}(y)\, W_0(x - y)\, \mathrm{d}y \qquad (x \ge 0),$$ proved via Tonelli's theorem for Laplace transforms and Lerch uniqueness.
3. **Automatic $r \downarrow 0$ convergence and regularity of $W_0$**: uniform convergence $W^{(r)} \to W_0$ on compact intervals $[0, M]$ as $r \downarrow 0$, monotonicity, strict positivity on $(0, \infty)$, log-concavity, right-differentiability of $W_0$, and convergence of both $\bar{W}^{(r)}(x) \to \bar{W}_0(x)$ and right derivatives $W^{(r)\prime}_+(u) \to W_0'(u+)$ via an elementary renewal-equation squeeze.
4. **Unconditional expected reflected exit times**: finite almost sure overflow, integrability, and exact expectation formulas for both inventory and storage reflections as $r \downarrow 0$.
5. **Sharp boundary counterexample**: deterministic unit positive drift $L(t) = t$ (zero inflow $X \equiv 0$, $Y(t) = -t$) showing that $W_0(y) = \mathbf{1}_{[0,\infty)}(y)$ has $W_0'(u+) = 0$ and infinite storage overflow time $\tau^{\mathrm{stor}}(u) = \infty$.

**Main declarations**

- `ProbabilityTheory.ae_firstUpCrossing_skorokhodReflect_zero_eq_zero`: almost sure instantaneous upcrossing of level `0` for the reflected spectrally negative process starting at `0`.
- `ProbabilityTheory.pistorius_inventory_exit_laplace_canonical`, `ProbabilityTheory.pistorius_inventory_exit_laplace_of_isScaleFunction`, `ProbabilityTheory.pistorius_storage_exit_laplace_canonical`, `ProbabilityTheory.pistorius_storage_exit_laplace_of_isScaleFunction`: unconditional Pistorius reflected exit Laplace transforms.
- `ProbabilityTheory.scaleFunction_renewal_eq`, `ProbabilityTheory.scaleFunction_renewal_eq_comm`: Volterra renewal equation connecting `canonicalScaleFunction P L ψ r` (`r > 0`) and any $0$-scale function $W_0$.
- `ProbabilityTheory.le_canonicalScaleFunction_of_isScaleFunction_zero`, `ProbabilityTheory.tendsto_canonicalScaleFunction_nhdsGT`, `ProbabilityTheory.monotoneOn_of_isScaleFunction_zero`, `ProbabilityTheory.pos_of_pos_of_isScaleFunction_zero`, `ProbabilityTheory.logConcaveOn_of_isScaleFunction_zero`, `ProbabilityTheory.hasDerivWithinAt_rightDeriv_of_isScaleFunction_zero`, `ProbabilityTheory.tendsto_scaleFunctionBar_canonicalScaleFunction_nhdsGT`, `ProbabilityTheory.tendsto_rightDeriv_canonicalScaleFunction_nhdsGT`: automatic $r \downarrow 0$ convergence and regularity of $0$-scale functions.
- `ProbabilityTheory.expected_inventory_exit_time_of_isScaleFunction_zero`, `ProbabilityTheory.expected_storage_exit_time_of_isScaleFunction_zero`: unconditional expected reflected exit times for inventory and storage models.
- `ProbabilityTheory.isScaleFunction_zero_unitDrift`, `ProbabilityTheory.rightDeriv_unitDrift_zero_eq_zero`, `ProbabilityTheory.firstUpCrossing_skorokhodReflect_neg_id_eq_top`, `ProbabilityTheory.storage_exit_time_zero_inflow_eq_top`: sharp boundary counterexample for $W_0'(u+) = 0$.

**Literature-linked results**

- *theorem, exact match* — Establishes unconditional Pistorius reflected exit Laplace transforms, scale-function renewal convolution identities, and expected reflected exit-time formulas. (21 declarations; Pistorius 2004; Avram, Kyprianou & Pistorius 2004; Kuznetsov, Kyprianou & Rivero 2012; Zhou 2007)

**Sources**: [Kyprianou 2014](https://doi.org/10.1007/978-3-642-37632-0), *Fluctuations of Lévy Processes with Applications: Introductory Lectures*; [Kyprianou 2006](https://doi.org/10.1007/978-3-540-31343-4), *Introductory Lectures on Fluctuations of Lévy Processes with Applications*; [Pistorius 2004](https://doi.org/10.1023/b:jotp.0000020481.14371.37), *On Exit and Ergodicity of the Spectrally One-Sided Lévy Process Reflected at Its Infimum*; [Avram, Kyprianou & Pistorius 2004](https://doi.org/10.1214/aoap/1075828052), *Exit problems for spectrally negative Lévy processes and applications to (Canadized) Russian options*; [Kuznetsov, Kyprianou & Rivero 2012](https://doi.org/10.1007/978-3-642-31407-0_2), *The Theory of Scale Functions for Spectrally Negative Lévy Processes*; [Zhou 2007](https://doi.org/10.1017/s0021900200003703), *Exit Problems for Spectrally Negative Lévy Processes Reflected at Either the Supremum or the Infimum*


### Renormalized Zero Resolvents and Skewed Harmonic Profiles

`PaperLib.Probability.LevyProcess.RenormalizedResolvent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LevyProcess/RenormalizedResolvent.lean) · 40 public theorems · 5 definitions · 491 lines

Foundational analytic theory of renormalized zero resolvents $h(x) = \lim_{q \downarrow 0} (r_q(0) - r_q(-x))$ and skewed harmonic profiles $h^{(\gamma)}(x) = h(x) + \gamma \sigma_{\mathrm{inv}} x$ associated with a one-dimensional resolvent density family $(r_q)_{q > 0}$, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Definitions & basic identities**: `renormalizedResolventApprox` ($h_q$), `symmRenormalizedResolvent` ($h^B(x) = h(x) + h(-x)$), and `skewRenormalizedResolvent` ($h^{(\gamma)}(x) = h(x) + \gamma \sigma_{\mathrm{inv}} x$).
2. **Subadditivity, continuity, and asymptotic slopes**: `IsRenormalizedZeroResolvent` and its nonnegativity, subadditive Lipschitz bound $|h(x) - h(y)| \le h^B(x - y)$, directional asymptotic slopes of $h^{(\gamma)}$ and $h^B$ at $+\infty$ and $-\infty$, and $L^1(P)$ convergence $h_q(Y) \to h(Y)$ as $q \downarrow 0$.
3. **Brownian resolvent witness**: explicit verification `isRenormalizedZeroResolvent_brownian` for $r_q(x) = (2q)^{-1/2} \exp(-\sqrt{2q}\,|x|)$, $h(x) = |x|$, and $\sigma_{\mathrm{inv}} = 1$.

**Main definitions**

- `ProbabilityTheory.renormalizedResolventApprox`, `ProbabilityTheory.symmRenormalizedResolvent`, `ProbabilityTheory.skewRenormalizedResolvent`.
- `ProbabilityTheory.IsRenormalizedZeroResolvent`.
- `ProbabilityTheory.brownianResolventDensity`.

**Main results**

- `ProbabilityTheory.isRenormalizedZeroResolvent_iff`, `ProbabilityTheory.IsRenormalizedZeroResolvent.nonneg`, `ProbabilityTheory.IsRenormalizedZeroResolvent.abs_sub_le`, `ProbabilityTheory.IsRenormalizedZeroResolvent.abs_sub_le_symm`, `ProbabilityTheory.IsRenormalizedZeroResolvent.tendsto_skew_div_atTop`, `ProbabilityTheory.IsRenormalizedZeroResolvent.tendsto_skew_div_abs_atBot`, `ProbabilityTheory.IsRenormalizedZeroResolvent.tendsto_symm_div_atTop`, `ProbabilityTheory.IsRenormalizedZeroResolvent.tendsto_symm_div_neg_atBot`, `ProbabilityTheory.IsRenormalizedZeroResolvent.tendsto_integral_abs_sub`.
- `ProbabilityTheory.isRenormalizedZeroResolvent_brownian`.

**Literature-linked results**

- *theorem, close match* — Proves subadditivity, continuity, asymptotic slope formulas, and harmonic properties of renormalized zero resolvents and skewed profiles. (40 declarations; Bertoin 1997; Kuznetsov, Kyprianou & Rivero 2012)

**Sources**: [Chung & Walsh 2005](https://doi.org/10.1007/0-387-28696-9), *Markov Processes, Brownian Motion, and Time Symmetry*; [Kyprianou 2014](https://doi.org/10.1007/978-3-642-37632-0), *Fluctuations of Lévy Processes with Applications: Introductory Lectures*; [Bertoin 1997](https://doi.org/10.1214/aoap/1034625257), *Exponential decay and ergodicity of completely asymmetric Lévy processes in a finite interval*; [Kuznetsov, Kyprianou & Rivero 2012](https://doi.org/10.1007/978-3-642-31407-0_2), *The Theory of Scale Functions for Spectrally Negative Lévy Processes*


### Unconditional Spitzer Expectation Identities, Tonelli CDF Identities, and Resolvent Densities

`PaperLib.Probability.LevyProcess.ResolventDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LevyProcess/ResolventDensity.lean) · 14 public theorems · 6 definitions · 1,474 lines

Fluctuation-theoretic resolvent-density infrastructure for spectrally negative Lévy processes:

1. **Spitzer expectation identities & Tonelli CDF identities**: proves the unconditional continuous-time Spitzer integrability (`HasLaplaceExponent.integrableOn_spitzer_posPart`) and identity (`HasLaplaceExponent.spitzer_expectation_exp_eq_inv_laplaceRightInverse`) for every spectrally negative Lévy process with `ψ → +∞` via dyadic approximation, Fatou's lemma, and a difference-kernel dominated convergence argument (together with the power-law small-time bound corollaries and Tonelli CDF identities for `max 0 (t - Y)` on `(-∞, t]` and `[0, t]`).
2. **Resolvent (`q`-potential) density**: derives the explicit convolution representation of the `Exp(q)`-horizon law of a spectrally negative Lévy process via Wiener–Hopf factorization, proves differentiability and strict positivity of `deriv (laplaceRightInverse ψ) q`, proves the explicit positive half-line formula `u_q(x) = Φ'(q) * exp (-Φ(q) * x)`, proves the negative half-line cancellation identity linking `L`, `inf L`, and `u_q(-u)`, and provides a concrete deterministic positive-drift witness.

**Main declarations**

- `ProbabilityTheory.HasLaplaceExponent.integrableOn_spitzer_posPart`, `ProbabilityTheory.HasLaplaceExponent.spitzer_expectation_exp_eq_inv_laplaceRightInverse`.
- `ProbabilityTheory.spitzer_expectation_exp_of_rpow_bound`, `ProbabilityTheory.spitzer_expectation_exp_eq_inv_laplaceRightInverse_of_rpow_bound`.
- `ProbabilityTheory.integral_Iic_prob_le_eq_integral_posPart`, `ProbabilityTheory.integral_Icc_zero_prob_le_eq_integral_posPart`.
- `ProbabilityTheory.resolventDensity`, `ProbabilityTheory.resolventDensity_def`, `ProbabilityTheory.resolventDensity_nonneg`.
- `ProbabilityTheory.HasLaplaceExponent.integral_exp_neg_prob_L_eq_convolution`, `ProbabilityTheory.HasLaplaceExponent.hasDerivAt_laplaceRightInverse`, `ProbabilityTheory.HasLaplaceExponent.deriv_laplaceRightInverse_pos`, `ProbabilityTheory.HasLaplaceExponent.resolventDensity_of_pos`, `ProbabilityTheory.HasLaplaceExponent.prob_L_exp_lt_neg_add_resolventDensity`.
- `ProbabilityTheory.resolventDensity_linearDrift_witness`.

**Literature-linked results**

- *theorem, exact match* — Proves the unconditional continuous-time Spitzer Laplace identity and expresses q-potential measures in terms of the q-resolvent density. (14 declarations; Kuznetsov, Kyprianou & Rivero 2012; Bertoin 1997; Spitzer 1956)

**Sources**: [Kyprianou 2014](https://doi.org/10.1007/978-3-642-37632-0), *Fluctuations of Lévy Processes with Applications: Introductory Lectures*; [Dębicki & Mandjes 2015](https://doi.org/10.1007/978-3-319-20693-6), *Queues and Lévy Fluctuation Theory*; [Kuznetsov, Kyprianou & Rivero 2012](https://doi.org/10.1007/978-3-642-31407-0_2), *The Theory of Scale Functions for Spectrally Negative Lévy Processes*; [Bertoin 1997](https://doi.org/10.1214/aoap/1034625257), *Exponential decay and ergodicity of completely asymmetric Lévy processes in a finite interval*; [Spitzer 1956](https://doi.org/10.1090/s0002-9947-1956-0079851-x), *A combinatorial lemma and its application to probability theory*


### Analytic Theory of Scale Functions for Spectrally One-Sided Lévy Processes

`PaperLib.Probability.LevyProcess.ScaleFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LevyProcess/ScaleFunction.lean) · 49 public theorems · 6 definitions · 1,060 lines

Flags: 1 formalization caveat

This module develops the general analytic theory of $r$-scale functions $W^{(r)}$ ($r \ge 0$) associated with a Laplace exponent $\psi : \mathbb{R} \to \mathbb{R}$:

1. **Right inverse $\Phi(r)$** (`ProbabilityTheory.laplaceRightInverse`): for convex continuous $\psi$ on $[0, \infty)$ with $\psi(0) = 0$ and $\lim_{w \to \infty} \psi(w) = \infty$, we establish nonnegativity, the identity $\psi(\Phi(r)) = r$, strict positivity of $\psi(w) - r$ above $\Phi(r)$, strict monotonicity of $\psi$ on $[\Phi(0), \infty)$, strict monotonicity, positivity, continuity, and divergence of $\Phi$ on $[0, \infty)$.
2. **Scale functions and Lerch uniqueness** (`ProbabilityTheory.IsScaleFunction`): a nonnegative function vanishing on $(-\infty, 0)$ and continuous on $[0, \infty)$ whose Laplace transform on $(\Phi(r), \infty)$ equals $(\psi(w) - r)^{-1}$. Using Laplace-transform determinacy of finite measures on $\mathbb{R}_{\ge 0}$, any two $r$-scale functions for the same $(\psi, r)$ agree everywhere (`ProbabilityTheory.IsScaleFunction.eq_of_isScaleFunction`).
3. **Integrated scale functions** (`ProbabilityTheory.scaleFunctionBar` and `ProbabilityTheory.scaleFunctionK`): $\bar{W}(x) = \int_0^x W(y)\,\mathrm{d}y$ and $K^{(r)}(x) = 1 + r \int_0^x W^{(r)}(y)\,\mathrm{d}y$, with nonnegativity, monotonicity, continuity, and fundamental-theorem derivatives.
4. **Right derivatives and log-concavity** (`ProbabilityTheory.rightDeriv`): right-sided differentiability on $(0, \infty)$ for strictly positive log-concave functions.
5. **Expected exit times via $r \downarrow 0$ differentiation**: monotone-convergence equivalence between $\lim_{r \downarrow 0} (1 - \mathbb{E}[e^{-r\tau}]) / r = c$ and integrability / expectation $\mathbb{E}[\tau] = c$ for measurable $\tau : \Omega \to [0, \infty]$, together with the two $r \downarrow 0$ limit formulas for Pistorius's reflected exit-time Laplace transforms.
6. **Concrete positive and negative witnesses**: exponential drift $\psi(w) = w$ ($r \ge 0$), Brownian motion $\psi(w) = w^2 / 2$ ($r = 0$ and $r > 0$), and the zero-function negative witness.

**Main declarations**

- `ProbabilityTheory.laplaceRightInverse`, `ProbabilityTheory.laplaceRightInverse_def`, `ProbabilityTheory.laplaceRightInverse_nonneg`, `ProbabilityTheory.psi_laplaceRightInverse_eq`, `ProbabilityTheory.psi_gt_of_gt_laplaceRightInverse`, `ProbabilityTheory.strictMonoOn_psi_Ici_laplaceRightInverse_zero`, `ProbabilityTheory.laplaceRightInverse_strictMono`, `ProbabilityTheory.laplaceRightInverse_pos_of_pos`, `ProbabilityTheory.continuousOn_laplaceRightInverse`, `ProbabilityTheory.tendsto_laplaceRightInverse_atTop`: right inverse $\Phi(r)$ of a convex Laplace exponent $\psi$.
- `ProbabilityTheory.IsScaleFunction`, `ProbabilityTheory.isScaleFunction_iff`, `ProbabilityTheory.IsScaleFunction.eq_of_isScaleFunction`: canonical $r$-scale function predicate and Lerch Laplace-transform uniqueness.
- `ProbabilityTheory.scaleFunctionBar`, `ProbabilityTheory.scaleFunctionBar_def`, `ProbabilityTheory.scaleFunctionK`, `ProbabilityTheory.scaleFunctionK_def`: integrated scale functions $\bar{W}$ and $K^{(r)}$ with derivative and monotonicity APIs.
- `ProbabilityTheory.rightDeriv`, `ProbabilityTheory.rightDeriv_def`, `ProbabilityTheory.hasDerivWithinAt_rightDeriv_of_logConcave`: right derivative and right-differentiability of positive log-concave functions.
- `ProbabilityTheory.ae_ne_top_and_integral_eq_of_tendsto_one_sub_expNeg_div`, `ProbabilityTheory.tendsto_one_sub_integral_exp_neg_div_nhdsGT`, `ProbabilityTheory.tendsto_one_sub_scaleFunctionK_div_nhdsGT`, `ProbabilityTheory.tendsto_one_sub_pistoriusStorage_div_nhdsGT`: $r \downarrow 0$ differentiation for expected exit times and scale-function quotients.
- `ProbabilityTheory.isScaleFunction_drift`, `ProbabilityTheory.isScaleFunction_brownian_zero`, `ProbabilityTheory.isScaleFunction_brownian_pos`, `ProbabilityTheory.not_isScaleFunction_drift_zero`: explicit positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Establishes convexity/monotonicity of Phi(r), uniqueness and exponential tilting of r-scale functions, and closed-form Brownian-with-drift scale functions. (49 declarations; Kuznetsov, Kyprianou & Rivero 2012; Avram, Kyprianou & Pistorius 2004; Avram, Palmowski & Pistorius 2007)

**Sources**: [Kyprianou 2014](https://doi.org/10.1007/978-3-642-37632-0), *Fluctuations of Lévy Processes with Applications: Introductory Lectures*; [Kyprianou 2006](https://doi.org/10.1007/978-3-540-31343-4), *Introductory Lectures on Fluctuations of Lévy Processes with Applications*; [Kuznetsov, Kyprianou & Rivero 2012](https://doi.org/10.1007/978-3-642-31407-0_2), *The Theory of Scale Functions for Spectrally Negative Lévy Processes*; [Avram, Kyprianou & Pistorius 2004](https://doi.org/10.1214/aoap/1075828052), *Exit problems for spectrally negative Lévy processes and applications to (Canadized) Russian options*; [Avram, Palmowski & Pistorius 2007](https://doi.org/10.1214/105051606000000709), *On the optimal dividend problem for a spectrally negative Lévy process*


### Unconditional Existence of Scale Functions and Two-Sided Exit Formulas

`PaperLib.Probability.LevyProcess.ScaleFunctionExistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LevyProcess/ScaleFunctionExistence.lean) · 9 public theorems · 5 definitions · 1,351 lines

This module establishes the unconditional existence, log-concavity, and full two-sided exit identities for $r$-scale functions ($r > 0$) of any spectrally negative Lévy process whose Laplace exponent diverges at $+\infty$, building on the canonical scale function construction (`CanonicalScaleFunction.lean`) and the strong Markov framework (`TwoSidedExit.lean`).

**Main declarations**

- `ProbabilityTheory.upper_exit_canonicalScaleFunction`: two-sided upper exit Laplace transform $\mathbb{E}_x[e^{-r \tau_u^+} \mathbf{1}\{\tau_u^+ < \tau_0^-\}] = W^{(r)}(x) / W^{(r)}(u)$.
- `ProbabilityTheory.logConcaveOn_canonicalScaleFunction`: concavity of $\log W^{(r)}$ on $(0, \infty)$.
- `ProbabilityTheory.isScaleFunction_canonicalScaleFunction`: unconditional proof that `canonicalScaleFunction P L ψ r` satisfies `IsScaleFunction ψ r` for every `r > 0`.
- `ProbabilityTheory.eq_canonicalScaleFunction_of_isScaleFunction`: uniqueness corollary identifying any $r$-scale function with `canonicalScaleFunction P L ψ r`.
- `ProbabilityTheory.integral_expNeg_firstDownCrossing_eq`: one-sided downward first-passage Laplace transform $\mathbb{E}_x[e^{-r \tau_0^-}] = K^{(r)}(x) - (r / \Phi(r)) W^{(r)}(x)$.
- `ProbabilityTheory.lower_exit_canonicalScaleFunction`: two-sided lower exit Laplace transform $\mathbb{E}_x[e^{-r \tau_0^-} \mathbf{1}\{\tau_0^- < \tau_u^+\}] = K^{(r)}(x) - (K^{(r)}(u) / W^{(r)}(u)) W^{(r)}(x)$.
- `ProbabilityTheory.hasTwoSidedExitFormulas_canonicalScaleFunction`, `ProbabilityTheory.hasTwoSidedExitFormulas_of_isScaleFunction`: unconditional `HasTwoSidedExitFormulas` for `r > 0`.
- `ProbabilityTheory.isScaleFunction_canonicalScaleFunction_linearDrift_witness`: concrete nontrivial witness on deterministic positive linear drift.

**Literature-linked results**

- *theorem, exact match* — Proves unconditional existence, log-concavity, and upper and lower two-sided exit Laplace-transform formulas in terms of canonical r-scale functions. (9 declarations; Kuznetsov, Kyprianou & Rivero 2012; Bertoin 1997; Avram, Kyprianou & Pistorius 2004)

**Sources**: [Kyprianou 2014](https://doi.org/10.1007/978-3-642-37632-0), *Fluctuations of Lévy Processes with Applications: Introductory Lectures*; [Kyprianou 2006](https://doi.org/10.1007/978-3-540-31343-4), *Introductory Lectures on Fluctuations of Lévy Processes with Applications*; [Kuznetsov, Kyprianou & Rivero 2012](https://doi.org/10.1007/978-3-642-31407-0_2), *The Theory of Scale Functions for Spectrally Negative Lévy Processes*; [Bertoin 1997](https://doi.org/10.1214/aoap/1034625257), *Exponential decay and ergodicity of completely asymmetric Lévy processes in a finite interval*; [Avram, Kyprianou & Pistorius 2004](https://doi.org/10.1214/aoap/1075828052), *Exit problems for spectrally negative Lévy processes and applications to (Canadized) Russian options*


### Self-Decomposable Distributions on $\mathbb{R}$ and Sato's $a$-Remainder Triplets

`PaperLib.Probability.LevyProcess.SelfDecomposable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LevyProcess/SelfDecomposable.lean) · 78 public theorems · 16 definitions · 1,398 lines

One-dimensional self-decomposable probability measures, $a$-remainder factorizations, the unit-ball truncation Lévy–Khintchine bridge to `LevyTriplet 1`, Sato's general $a$-remainder Lévy triplet theorem, and concrete positive and negative witnesses.

**Main declarations**

- `ProbabilityTheory.IsARemainder`, `ProbabilityTheory.isARemainder_def`, `ProbabilityTheory.isARemainder_iff`, `ProbabilityTheory.IsARemainder.charFun_eq`, `ProbabilityTheory.isARemainder_iff_charFun`, `ProbabilityTheory.isARemainder_unique`, `ProbabilityTheory.isARemainder_unique_of_isInfinitelyDivisible`.
- `ProbabilityTheory.IsSelfDecomposable`, `ProbabilityTheory.isSelfDecomposable_def`, `ProbabilityTheory.isSelfDecomposable_iff`, `ProbabilityTheory.isSelfDecomposable_conv`, `ProbabilityTheory.isSelfDecomposable_dirac`.
- `ProbabilityTheory.satoLevyDensity`, `ProbabilityTheory.satoLevyMeasure`, `ProbabilityTheory.IsSatoKFunction`, `ProbabilityTheory.realUnitBallLevyIntegrand`, `ProbabilityTheory.realUnitBallCharExp`, `ProbabilityTheory.realUnitBallLevyMeasure`, `ProbabilityTheory.charFun_realUnitBallLevyMeasure`, `ProbabilityTheory.pureJumpLevyMeasure`, `ProbabilityTheory.charFun_pureJumpLevyMeasure`, `ProbabilityTheory.pureJumpLevyMeasure_add`, `ProbabilityTheory.pureJumpLevyMeasure_smul_eq_compoundPoisson`, `ProbabilityTheory.pureJumpLevyMeasure_dirac`.
- `ProbabilityTheory.aRemainderK`, `ProbabilityTheory.aRemainderLevyDensity`, `ProbabilityTheory.aRemainderLevyMeasure`, `ProbabilityTheory.aRemainderSigma`, `ProbabilityTheory.aRemainderDrift`, `ProbabilityTheory.realUnitBallCharExp_aRemainder`, `ProbabilityTheory.isARemainder_realUnitBallLevyMeasure_sato`, `ProbabilityTheory.isSelfDecomposable_realUnitBallLevyMeasure_sato`, `ProbabilityTheory.isARemainder_pureJumpLevyMeasure_sato`.
- `ProbabilityTheory.gammaSatoK`, `ProbabilityTheory.isSatoKFunction_gammaSatoK`, `ProbabilityTheory.isSelfDecomposable_gammaMeasure`, `ProbabilityTheory.isARemainder_gammaMeasure_one`, `ProbabilityTheory.not_isSelfDecomposable_symmBernoulli`.

**Literature-linked results**

- *theorem, exact match* — Proves uniqueness of a-remainders, infinite divisibility and Sato's k(x)/|x| Lévy-density representation of self-decomposable laws, and explicit Gamma witnesses. (78 declarations; Sato & Yamazato 1984; Vervaat 1979; Barndorff-Nielsen & Halgreen 1977; Barndorff-Nielsen & Shephard 2001)

**Sources**: [Applebaum 2009](https://doi.org/10.1017/cbo9780511809781), *Lévy Processes and Stochastic Calculus*; [Samorodnitsky & Taqqu 2017](https://doi.org/10.1201/9780203738818), *Stable Non-Gaussian Random Processes*; [Sato & Yamazato 1984](https://doi.org/10.1016/0304-4149(84)90312-0), *Operator-selfdecomposable distributions as limit distributions of processes of Ornstein–Uhlenbeck type*; [Vervaat 1979](https://doi.org/10.1017/s0001867800033024), *On a stochastic difference equation and a representation of non-negative infinitely divisible random variables*; [Barndorff-Nielsen & Halgreen 1977](https://doi.org/10.1007/bf00533162), *Infinite divisibility of the hyperbolic and generalized inverse Gaussian distributions*; [Barndorff-Nielsen & Shephard 2001](https://doi.org/10.1111/1467-9868.00282), *Non-Gaussian Ornstein–Uhlenbeck-based Models and Some of Their Uses in Financial Economics*


### Aldous Tightness in Skorokhod Space and Lévy Process Bridges

`PaperLib.Probability.LevyProcess.SkorokhodAldous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LevyProcess/SkorokhodAldous.lean) · 18 public theorems · 9 definitions · 1,447 lines

Building on `PaperLib.Probability.LevyProcess.BillingsleyMetric` and `PaperLib.Probability.LevyProcess.PolarStableMeasure`, this module proves Aldous's stopping-time tightness criterion on `ProbabilityTheory.SkorokhodD01` and establishes the bridge between `IsLevyProcess` and `IsLevyTripletProcess`. The compound Poisson Lévy process construction, characteristic function, and sharpness witnesses live in `PaperLib.Probability.LevyProcess.CompoundPoissonLevy`.

**Main declarations**

- Clamped stopping times: `ProbabilityTheory.clampStop`, `ProbabilityTheory.clampStop_def`, `ProbabilityTheory.clampStop_coe`, `ProbabilityTheory.clampStop_top`, `ProbabilityTheory.clampStopAdd`, `ProbabilityTheory.clampStopAdd_def`, `ProbabilityTheory.clampStopAdd_coe_val`, `ProbabilityTheory.clampStopAdd_top`, `ProbabilityTheory.clampStop_le_clampStopAdd`, `ProbabilityTheory.measurable_of_adapted_skorokhodD01`, `ProbabilityTheory.exists_isStoppingTime_finite_range_tendsto`.
- Aldous tightness: `ProbabilityTheory.exists_skorokhodStepModulus_lt_of_isCompact`, `ProbabilityTheory.aldous_isTightMeasureSet_skorokhodD01`, `ProbabilityTheory.isTight_of_aldous`, `ProbabilityTheory.aldous_isTightMeasureSet_skorokhodD01_eventually`.
- Lévy–Khintchine bridge: `ProbabilityTheory.isLevyTripletProcess_of_isLevyProcess`, `ProbabilityTheory.IsLevyProcess.charFun_eq_exp_mul`, `ProbabilityTheory.isLevyProcess_of_isLevyTripletProcess`, `ProbabilityTheory.isLevyProcess_of_adapted_isLevyTripletProcess`, `ProbabilityTheory.isLevyProcess_iff_existsUnique_isLevyTripletProcess`.

**Literature-linked results**

- *theorem, exact match* — Proves Aldous's stopping-time tightness criterion on D[0, 1] and bridges càdlàg Lévy processes with Lévy-triplet processes. (18 declarations; Aldous 1978; Ethier & Kurtz 1986)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Aldous 1978](https://doi.org/10.1214/aop/1176995579), *Stopping Times and Tightness*; [Ethier & Kurtz 1986](https://doi.org/10.1002/9780470316658), *Markov Processes*


### Pathwise Stability, Continuity, and Right-Differential Equations for Skorokhod Reflection

`PaperLib.Probability.LevyProcess.SkorokhodDifferential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LevyProcess/SkorokhodDifferential.lean) · 43 public theorems · 0 definitions · 842 lines

Pathwise algebraic identities, semigroup restart laws, initial-value and increment monotonicity, sharp $(1, 2)$-Lipschitz sup-norm stability, path continuity and $K$-Lipschitz preservation, forward and two-sided derivatives, and comparison and uniqueness for forward Skorokhod right-differential equations on `ProbabilityTheory.skorokhodRegulator` and `ProbabilityTheory.skorokhodReflect`.

**Main declarations**

- Algebraic, monotonicity, and semigroup laws: `skorokhodReflect_eq_max_sub_sInf`, `skorokhodReflect_zero_eq_max`, `skorokhodReflect_nonneg_of_bddBelow`, `monotoneOn_skorokhodRegulator_Icc`, `skorokhodReflect_eq_max_sSup`, `skorokhodReflect_eq_max_skorokhodReflect_zero`, `skorokhodRegulator_eq_of_eqOn`, `skorokhodReflect_eq_of_eqOn`, `skorokhodRegulator_add_const`, `skorokhodReflect_add_const`, `skorokhodRegulator_const_mul`, `skorokhodReflect_const_mul`, `skorokhodRegulator_anti_init`, `skorokhodReflect_mono_init`, `skorokhodRegulator_le_of_le`, `skorokhodReflect_le_of_increment_le`, `skorokhodRegulator_add`, `skorokhodReflect_add`.
- Stability, continuity, and Lipschitz regularity: `abs_skorokhodRegulator_sub_le`, `abs_skorokhodReflect_sub_le`, `abs_skorokhodRegulator_sub_le_sSup`, `abs_skorokhodReflect_sub_le_sSup`, `skorokhodRegulator_sub_le_of_sub_le`, `continuousOn_skorokhodRegulator`, `continuousOn_skorokhodReflect`, `lipschitzOnWith_skorokhodRegulator`, `lipschitzOnWith_skorokhodReflect`.
- Forward and two-sided reflection derivatives: `skorokhodRegulator_eventuallyEq_Ici_of_pos`, `skorokhodRegulator_eventuallyEq_nhds_of_pos`, `hasDerivWithinAt_skorokhodRegulator_Ici_of_pos`, `hasDerivWithinAt_skorokhodReflect_Ici_of_pos`, `hasDerivWithinAt_skorokhodReflect_Ici_of_eq_zero`, `hasDerivWithinAt_skorokhodReflect_Ici`, `hasDerivWithinAt_skorokhodRegulator_Ici`, `hasDerivAt_skorokhodRegulator_of_pos`, `hasDerivAt_skorokhodReflect_of_pos`, `skorokhodRegulator_eq_of_pos_Ioo`, `skorokhodReflect_sub_eq_of_pos_Ioo`.
- Forward Skorokhod right-differential equations: `le_of_hasDerivWithinAt_skorokhod`, `eqOn_of_hasDerivWithinAt_skorokhod`, `eqOn_skorokhodReflect_of_hasDerivWithinAt`, `eq_skorokhodReflect_of_hasDerivWithinAt_Ici`, `exists_skorokhodReflect_piecewiseLinear_witness`.

**Literature-linked results**

- *theorem, close match* — Proves sharp (1, 2)-Lipschitz sup-norm stability, semigroup restart identities, K-Lipschitz preservation, and right-derivative comparison/uniqueness for Skorokhod reflection. (43 declarations; Tanaka 1979; Lions & Sznitman 1984; Kruk, Lehoczky, Ramanan & Shreve 2007)

**Sources**: [Whitt 2002](https://doi.org/10.1007/b97479), *Stochastic-Process Limits*; [Asmussen 2003](https://doi.org/10.1007/b97236), *Applied Probability and Queues*; [Tanaka 1979](https://doi.org/10.32917/hmj/1206135203), *Stochastic differential equations with reflecting boundary condition in convex regions*; [Lions & Sznitman 1984](https://doi.org/10.1002/cpa.3160370408), *Stochastic differential equations with reflecting boundary conditions*; [Kruk, Lehoczky, Ramanan & Shreve 2007](https://doi.org/10.1214/009117906000000890), *An explicit formula for the Skorokhod map on [0, a]*


### Pathwise Skorokhod Reflection, First-Upcrossing Times, and Boundary Integral Equations

`PaperLib.Probability.LevyProcess.SkorokhodReflection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LevyProcess/SkorokhodReflection.lean) · 64 public theorems · 10 definitions · 1,067 lines

Flags: 1 formalization caveat

Deterministic Skorokhod reflection at $0$ for càdlàg paths on $[0, \infty)$, left-limit supremum formulas, Stieltjes Skorokhod existence/uniqueness, first-upcrossing times, and storage/inventory boundary integral equations.

**Main declarations**

- `leftLim0`, `skorokhodRegulator`, `skorokhodReflect`, `stieltjesOfNonnegMono`, `IsSkorokhodSolution`, `isSkorokhodSolution_skorokhodReflect`, `eq_skorokhodReflect_of_isSkorokhodSolution`, `firstUpCrossing`, `sSup_gt_iff_firstUpCrossing_lt`, `zeroLevelIndicator`, `IsStorageIntegralSolution`, `IsInventoryStieltjesSolution`, `IsInventoryNetDeficitSolution`, `inventoryRegulator_jump_eq`, `inventoryRegulator_eq_tsum_overshoot_of_pureJump`.

**Literature-linked results**

- *theorem, exact match* — Proves existence and uniqueness of Stieltjes Skorokhod solutions at 0, running-supremum first-upcrossing dualities, and storage/inventory boundary integral equations. (64 declarations; Tanaka 1979; Lions & Sznitman 1984; Kella & Whitt 1992)

**Sources**: [Whitt 2002](https://doi.org/10.1007/b97479), *Stochastic-Process Limits*; [Asmussen 2003](https://doi.org/10.1007/b97236), *Applied Probability and Queues*; [Tanaka 1979](https://doi.org/10.32917/hmj/1206135203), *Stochastic differential equations with reflecting boundary condition in convex regions*; [Lions & Sznitman 1984](https://doi.org/10.1002/cpa.3160370408), *Stochastic differential equations with reflecting boundary conditions*; [Kella & Whitt 1992](https://doi.org/10.1017/s002190020004314x), *Useful martingales for stochastic storage processes with Lévy input*


### Spectrally One-Sided Lévy Processes: Laplace Exponents and First-Passage Theory

`PaperLib.Probability.LevyProcess.SpectrallyOneSided` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LevyProcess/SpectrallyOneSided.lean) · 34 public theorems · 3 definitions · 1,481 lines

Fluctuation theory for spectrally one-sided real càdlàg Lévy processes: Laplace exponents (`HasLaplaceExponent`, `HasNegLaplaceExponent`), zero-drift subordinator asymptotics, convexity, continuity, and divergence of the Laplace exponent, measurability of `firstUpCrossing`, Wald's exponential stopping identity for first upward passage times, exponential-horizon running-supremum tail and moment formulas, and a linear-drift non-vacuity witness.

**Main declarations**

- `ProbabilityTheory.HasLaplaceExponent`, `ProbabilityTheory.HasNegLaplaceExponent`, `ProbabilityTheory.hasNegLaplaceExponent_iff_hasLaplaceExponent_neg`, `ProbabilityTheory.hasLaplaceExponent_id_sub_of_hasZeroDriftSubordinatorLaw`, `ProbabilityTheory.hasNegLaplaceExponent_sub_id_of_hasZeroDriftSubordinatorLaw`, `ProbabilityTheory.tendsto_subordinator_laplaceExponent_div_atTop`.
- `ProbabilityTheory.HasLaplaceExponent.psi_zero`, `ProbabilityTheory.HasLaplaceExponent.convexOn_psi`, `ProbabilityTheory.HasLaplaceExponent.continuousOn_psi`, `ProbabilityTheory.HasLaplaceExponent.psi_lt_of_lt`, `ProbabilityTheory.HasLaplaceExponent.psi_gt_of_gt`, `ProbabilityTheory.HasLaplaceExponent.tendsto_psi_atTop`, `ProbabilityTheory.HasLaplaceExponent.existsUnique_psi_eq_of_tendsto`, `ProbabilityTheory.HasLaplaceExponent.existsUnique_psi_eq`.
- `ProbabilityTheory.IsLevyProcess.measurable_firstUpCrossing`, `ProbabilityTheory.HasLaplaceExponent.integral_exp_neg_firstUpCrossing_eq`, `ProbabilityTheory.HasLaplaceExponent.integral_exp_neg_prob_sSup_gt_eq`, `ProbabilityTheory.HasLaplaceExponent.integrable_sSup_Icc`, `ProbabilityTheory.HasLaplaceExponent.integral_exp_neg_sSup_eq`, `ProbabilityTheory.HasLaplaceExponent.lintegral_exp_neg_exp_mul_sSup_eq`.
- `ProbabilityTheory.hasLaplaceExponent_linearDrift_witness`, `ProbabilityTheory.not_hasLaplaceExponent_witness`, `ProbabilityTheory.not_hasNegLaplaceExponent_witness`.

**Literature-linked results**

- *theorem, exact match* — Proves convexity and divergence of the Laplace exponent, Wald's exponential stopping identity for upward first passage, and exponential-horizon running-supremum laws. (34 declarations; Bertoin 1997; Avram, Kyprianou & Pistorius 2004; Kuznetsov, Kyprianou & Rivero 2012)

**Sources**: [Kyprianou 2014](https://doi.org/10.1007/978-3-642-37632-0), *Fluctuations of Lévy Processes with Applications: Introductory Lectures*; [Kyprianou 2006](https://doi.org/10.1007/978-3-540-31343-4), *Introductory Lectures on Fluctuations of Lévy Processes with Applications*; [Bertoin 1997](https://doi.org/10.1214/aoap/1034625257), *Exponential decay and ergodicity of completely asymmetric Lévy processes in a finite interval*; [Avram, Kyprianou & Pistorius 2004](https://doi.org/10.1214/aoap/1075828052), *Exit problems for spectrally negative Lévy processes and applications to (Canadized) Russian options*; [Kuznetsov, Kyprianou & Rivero 2012](https://doi.org/10.1007/978-3-642-31407-0_2), *The Theory of Scale Functions for Spectrally Negative Lévy Processes*


### Negative Fractional Moments of Differences of Independent Positive Strictly `α`-Stable Variables

`PaperLib.Probability.LevyProcess.StableDifferenceMoment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LevyProcess/StableDifferenceMoment.lean) · 20 public theorems · 0 definitions · 1,320 lines

Complex Laplace--characteristic analytic continuation, Fourier-inversion bounded densities, small-ball bounds, negative fractional-moment integrability, and exact positive-part fractional moments for the difference $Y_1 - Y_2$ of two independent nonnegative strictly $\alpha$-stable random variables with $\alpha \in (0, 1)$ and Laplace transforms $\mathbb{E}[e^{-t Y_i}] = e^{-t^\alpha \ell_i}$ ($\ell_i > 0$).

**Main declarations**

- `ProbabilityTheory.integrable_cexp_neg_mul`, `ProbabilityTheory.integral_cexp_neg_mul_eq`, `ProbabilityTheory.integral_cexp_I_mul_eq`, `ProbabilityTheory.norm_integral_cexp_I_mul_eq`: complex Laplace transform on $\{\mathrm{Re}\,z \ge 0\}$, characteristic function, and modulus decay.
- `ProbabilityTheory.charFun_map_sub_eq`, `ProbabilityTheory.integrable_charFun_map_sub`, `ProbabilityTheory.hasBoundedDensity_map_sub`, `ProbabilityTheory.exists_measureReal_abs_sub_le_mul`: characteristic function, $L^1$ Fourier inversion, continuous bounded density, and linear small-ball bound for $Y_1 - Y_2$.
- `ProbabilityTheory.integrable_abs_sub_rpow`, `ProbabilityTheory.integrable_max_sub_zero_rpow`: finiteness of $\mathbb{E}[|Y_1 - Y_2|^p]$ and $\mathbb{E}[(Y_1 - Y_2)_+^p]$ for all $p \in (-1, 0)$.
- `ProbabilityTheory.integral_max_sub_zero_rpow`: exact fractional moment formula for $\mathbb{E}[(Y_1 - Y_2)_+^p]$ ($p \in (-1, 0)$).
- `ProbabilityTheory.integral_exp_neg_mul_div_sq_gaussianReal`, `ProbabilityTheory.indepFun_stableHalf_prod`, `ProbabilityTheory.charFunDensity_map_sub_zero_eq`, `ProbabilityTheory.not_integrable_abs_sub_rpow_neg_one`, `ProbabilityTheory.not_integrable_max_sub_zero_rpow_neg_one`: Gaussian $\alpha = 1/2$ non-vacuity witnesses, exact density at zero, and sharpness at $p = -1$.

**Literature-linked results**

- *theorem, close match* — Establishes analytic Laplace continuation, bounded smooth densities, small-ball bounds, and exact fractional moments for differences of independent positive alpha-stable variables. (20 declarations; Pruitt 1981; Rosiński 2007)

**Sources**: [Samorodnitsky & Taqqu 2017](https://doi.org/10.1201/9780203738818), *Stable Non-Gaussian Random Processes*; [Schilling, Song & Vondraček 2012](https://doi.org/10.1515/9783110269338), *Bernstein Functions*; [Pruitt 1981](https://doi.org/10.1214/aop/1176994266), *The Growth of Random Walks and Lévy Processes*; [Rosiński 2007](https://doi.org/10.1016/j.spa.2006.10.003), *Tempering stable processes*


### Small-Deviation Strip Exit Rate for Strictly `α`-Stable Lévy Processes

`PaperLib.Probability.LevyProcess.StableExitRate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LevyProcess/StableExitRate.lean) · 19 public theorems · 5 definitions · 1,365 lines

This module establishes pathwise `α`-self-similarity, intensity scaling, Markov renewal identities, exact submultiplicativity, and the existence, strict positivity, and scaling laws of the small-deviation strip exit-rate constant `C_*(α, c₀) ∈ (0, ∞)` for the canonical strictly `α`-stable spectrally one-sided Lévy processes (`1 < α < 2`, `c₀ > 0`), building on `PaperLib.Probability.LevyProcess.StableTubeSupport`.

**Main declarations**

- `strictlyAlphaStableLaw_strip_scale`, `strictlyAlphaStableLaw_strip_scale_c0`
- `stableStripSupProb`, `stableStripSupProb_zero`, `stableStripSupProb_antitoneOn`, `stableStripSupProb_add_le`, `stableStripSupProb_one_lt_one`
- `stableExitRate`, `stableExitRate_pos`, `stableExitRate_eq_mul_one`
- `tendsto_neg_div_log_stableStripSupProb`, `tendsto_neg_div_log_strictlyAlphaStablePosProcess_strip_half`, `tendsto_neg_div_log_strictlyAlphaStablePosProcess_strip`, `tendsto_neg_div_log_strictlyAlphaStableNegProcess_strip_half`, `tendsto_neg_div_log_strictlyAlphaStableNegProcess_strip`, `exists_stableExitRate_three_halves`

**Literature-linked results**

- *theorem, close match* — Proves alpha-self-similarity strip scaling, Markov submultiplicativity, and existence, strict positivity, and scaling laws of the strip exit-rate constant. (19 declarations; Bertoin 1997; Pruitt 1981)

**Sources**: [Samorodnitsky & Taqqu 2017](https://doi.org/10.1201/9780203738818), *Stable Non-Gaussian Random Processes*; [Kyprianou 2014](https://doi.org/10.1007/978-3-642-37632-0), *Fluctuations of Lévy Processes with Applications: Introductory Lectures*; [Bertoin 1997](https://doi.org/10.1214/aoap/1034625257), *Exponential decay and ergodicity of completely asymmetric Lévy processes in a finite interval*; [Pruitt 1981](https://doi.org/10.1214/aop/1176994266), *The Growth of Random Walks and Lévy Processes*


### Prokhorov's Functional Limit Theorem for Strictly $\alpha$-Stable Random Walks

`PaperLib.Probability.LevyProcess.StableProkhorov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LevyProcess/StableProkhorov.lean) · 13 public theorems · 4 definitions · 1,000 lines

This module establishes Prokhorov's functional limit theorem on the Skorokhod space `ProbabilityTheory.SkorokhodD01` ($\mathcal{D}[0, 1]$) for rescaled i.i.d. partial-sum processes $t \mapsto n^{-1/\alpha} \sum_{j < \lfloor n t \rfloor} X_j$ in the domain of normal attraction of a mean-zero totally skewed strictly $\alpha$-stable Lévy process ($\alpha \in (1, 2)$), together with finite-dimensional characteristic-function convergence, Portmanteau strip and endpoint inequalities for discrete partial sums, and a `[Nontrivial]` non-vacuity witness on the centered Pareto($\alpha$) distribution.

**Main declarations**

- `ProbabilityTheory.tendstoInDistribution_stable_fidi_of_right_tail`, `ProbabilityTheory.tendstoInDistribution_stable_fidi_of_left_tail`: convergence in distribution of all finite-dimensional marginals of the rescaled partial-sum process to the canonical strictly $\alpha$-stable spectrally positive / negative Lévy process.
- `ProbabilityTheory.tendstoInDistribution_skorokhodD01_stable_of_right_tail`, `ProbabilityTheory.tendstoInDistribution_skorokhodD01_stable_of_left_tail`: Prokhorov's functional limit theorem in `SkorokhodD01` for centered i.i.d. walks with one-sided Pareto tails.
- `ProbabilityTheory.limsup_measure_walk_strip_Icc_le_of_right_tail`, `ProbabilityTheory.limsup_measure_walk_strip_Icc_endpoint_le_of_right_tail`, `ProbabilityTheory.le_liminf_measure_walk_strip_Ioo_of_right_tail`, `ProbabilityTheory.le_liminf_measure_walk_strip_Ioo_endpoint_of_right_tail`, and their `_of_left_tail` counterparts: Portmanteau upper and lower bounds for discrete partial-sum strip and endpoint events.
- `ProbabilityTheory.exists_tendstoInDistribution_skorokhodD01_stable_centeredPareto`: `[Nontrivial]` non-vacuity witness on `ℕ → ℝ` with `centeredParetoMeasure α` innovations.

**Literature-linked results**

- *theorem, exact match* — Proves Prokhorov's functional limit theorem in Skorokhod space D[0, 1] for heavy-tailed random walks attracted to a strictly alpha-stable Lévy process, together with Portmanteau strip bounds. (13 declarations; Prokhorov 1956; Billingsley 1999; Aldous 1978)

**Sources**: [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Whitt 2002](https://doi.org/10.1007/b97479), *Stochastic-Process Limits*; [Prokhorov 1956](https://doi.org/10.1137/1101016), *Convergence of Random Processes and Limit Theorems in Probability Theory*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Aldous 1978](https://doi.org/10.1214/aop/1176995579), *Stopping Times and Tightness*


### Open-Tube Support and Target-Hitting Positivity for Strictly `α`-Stable Lévy Processes

`PaperLib.Probability.LevyProcess.StableTubeSupport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LevyProcess/StableTubeSupport.lean) · 12 public theorems · 0 definitions · 886 lines

This module establishes the small-jump Doob envelope, the large-jump Poisson sawtooth approximation, and positive open-tube target-hitting probabilities for the canonical strictly `α`-stable spectrally one-sided Lévy processes (`1 < α < 2`, `c₀ > 0`) constructed in `PaperLib.Probability.LevyProcess.AlphaStableProcess`. It also provides shared Poisson random measure and càdlàg tube-measurability infrastructure reused by `PaperLib.Probability.LevyProcess.StableExitRate`.

**Main declarations**

- `isPRM_strictlyAlphaStableLaw`, `integral_id_strictlyAlphaStableLevyMeasure_Ioi`, `doob_prmCompBand_sub_Ioc`, `forall_Icc_le_iff_rat_and_right`
- `measurableSet_strictlyAlphaStablePosProcess_tube`, `measurableSet_strictlyAlphaStablePosProcess_strip`
- `strictlyAlphaStablePosProcess_tube_target_pos`, `strictlyAlphaStablePosProcess_openTube_target_pos`, `strictlyAlphaStablePosProcess_openTube_target_pos_unit`, `strictlyAlphaStableNegProcess_openTube_target_pos`, `strictlyAlphaStableNegProcess_openTube_target_pos_unit`, `strictlyAlphaStablePosProcess_strip_pos`

**Literature-linked results**

- *theorem, close match* — Proves small-jump Doob maximal bounds, Poisson large-jump sawtooth control, and strictly positive open-tube target-hitting probabilities for strictly alpha-stable spectrally one-sided processes. (12 declarations; Pruitt 1981; Bertoin 1997)

**Sources**: [Samorodnitsky & Taqqu 2017](https://doi.org/10.1201/9780203738818), *Stable Non-Gaussian Random Processes*; [Kyprianou 2014](https://doi.org/10.1007/978-3-642-37632-0), *Fluctuations of Lévy Processes with Applications: Introductory Lectures*; [Pruitt 1981](https://doi.org/10.1214/aop/1176994266), *The Growth of Random Walks and Lévy Processes*; [Bertoin 1997](https://doi.org/10.1214/aoap/1034625257), *Exponential decay and ergodicity of completely asymmetric Lévy processes in a finite interval*


### Stationary Distributions of Lévy-Driven Ornstein–Uhlenbeck Processes

`PaperLib.Probability.LevyProcess.StationaryOrnsteinUhlenbeck` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LevyProcess/StationaryOrnsteinUhlenbeck.lean) · 9 public theorems · 2 definitions · 900 lines

Develops the theory of invariant probability measures for the Lévy-driven Ornstein–Uhlenbeck transition semigroup `levyOUTransitionKernel` on $\mathbb{R}^d$ (`EuclideanSpace ℝ (Fin d)`), culminating in Sato's logarithmic-moment characterization:

1. **Fourier criterion and automatic infinite divisibility** (`invariant_levyOUTransitionKernel_iff_charFun`, `isInfinitelyDivisible_of_invariant_levyOUTransitionKernel`, `charFun_levyOUTransitionKernel_of_invariant`).
2. **Sato's logarithmic-moment characterization** (`exists_invariant_levyOUTransitionKernel_iff_log_moment`): an invariant probability measure exists if and only if $\int_{\{\|y\| > 2\}} \log \|y\|\,d\nu(y) < \infty$ for the canonical Lévy measure $\nu$ of the background driving law.
3. **Concrete positive and negative witnesses** (`exists_invariant_levyOUTransitionKernel_stdGaussian`, `exists_invariant_levyOUTransitionKernel_compoundPoisson`, `logParetoJumpMeasure`, `not_exists_invariant_levyOUTransitionKernel_logPareto`).

**Main declarations**

- `ProbabilityTheory.invariant_levyOUTransitionKernel_iff_charFun`: characteristic-function criterion for invariance of a probability measure under `levyOUTransitionKernel`.
- `ProbabilityTheory.isInfinitelyDivisible_of_invariant_levyOUTransitionKernel`: every invariant probability measure is infinitely divisible.
- `ProbabilityTheory.charFun_levyOUTransitionKernel_of_invariant`: transition characteristic function expressed via the stationary log-characteristic function.
- `ProbabilityTheory.exists_invariant_levyOUTransitionKernel_iff_log_moment`: Sato's logarithmic-moment necessary and sufficient condition for existence of a stationary law.
- `ProbabilityTheory.logParetoJumpMeasure`, `ProbabilityTheory.not_exists_invariant_levyOUTransitionKernel_logPareto`: finite Lévy measure witness failing the logarithmic moment condition.

**Literature-linked results**

- *theorem, exact match* — Proves Sato and Yamazato's theorem that a Lévy-driven OU semigroup admits an invariant probability measure if and only if the Lévy measure has finite logarithmic moment outside the unit ball. (9 declarations; Sato & Yamazato 1984; Barndorff-Nielsen & Shephard 2001; Klüppelberg, Lindner & Maller 2004)

**Sources**: [Applebaum 2009](https://doi.org/10.1017/cbo9780511809781), *Lévy Processes and Stochastic Calculus*; [Samorodnitsky & Taqqu 2017](https://doi.org/10.1201/9780203738818), *Stable Non-Gaussian Random Processes*; [Sato & Yamazato 1984](https://doi.org/10.1016/0304-4149(84)90312-0), *Operator-selfdecomposable distributions as limit distributions of processes of Ornstein–Uhlenbeck type*; [Barndorff-Nielsen & Shephard 2001](https://doi.org/10.1111/1467-9868.00282), *Non-Gaussian Ornstein–Uhlenbeck-based Models and Some of Their Uses in Financial Economics*; [Klüppelberg, Lindner & Maller 2004](https://doi.org/10.1239/jap/1091543413), *A continuous-time GARCH process driven by a Lévy process: stationarity and second-order behaviour*


### Storage Workload Markov Chains, Harris Recurrence, and Cesàro Ergodic Theorems

`PaperLib.Probability.LevyProcess.StorageErgodic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LevyProcess/StorageErgodic.lean) · 26 public theorems · 2 definitions · 1,418 lines

Grid-sampled and exponential-horizon embedded Markov transition kernels for the unit-release Skorokhod storage workload driven by a càdlàg Lévy process or driftless subordinator, their semigroup and power identities, stationary invariance and total-variation convergence to `stationaryStorageLaw`, global Harris recurrence, Markov chain path-law realizations, pathwise Cesàro ergodic theorems, and explicit gamma, zero-jump, and boundary sharpness witnesses.

**Main declarations**

- `storageKernel`, `storageKernel_def`, `isMarkovKernel_storageKernel`, `storageKernel_apply`, `storageKernel_comp_eq_add`, `storageKernel_pow_eq`, `storageKernel_invariant_stationaryStorageLaw`, `tendsto_tvDist_storageKernel_pow`, `isHarrisRecurrent_storageKernel`.
- `storageExpKernel`, `storageExpKernel_def`, `isMarkovKernel_storageExpKernel`, `storageExpKernel_apply`, `storageExpKernel_invariant_stationaryStorageLaw`, `storageExpKernel_pow_apply`, `tendsto_tvDist_storageExpKernel_pow`, `isHarrisRecurrent_storageExpKernel`.
- `hasLaw_storageWorkload_nat_markovChainLaw`, `ae_tendsto_cesaro_storageWorkload_grid`, `ae_tendsto_cesaro_storageWorkload_grid_succ`, `hasLaw_storageWorkload_exp_markovChainLaw`, `ae_tendsto_cesaro_storageWorkload_exp`, `ae_tendsto_cesaro_storageWorkload_exp_succ`.
- `gammaStorage_markovChain_witness`, `zeroJumpStorage_markovChain_witness`, `storageKernel_pow_zero_ne_witness`.

**Literature-linked results**

- *theorem, close match* — Establishes Markov semigroup identities, global Harris recurrence, total-variation convergence to the stationary storage law, and pathwise Cesàro ergodic theorems. (26 declarations; Prabhu 1980; Kella & Whitt 1992; Dębicki & Mandjes 2015)

**Sources**: [Meyn, Tweedie & Glynn 2009](https://doi.org/10.1017/cbo9780511626630), *Markov Chains and Stochastic Stability*; [Asmussen 2003](https://doi.org/10.1007/b97236), *Applied Probability and Queues*; [Prabhu 1980](https://doi.org/10.1007/978-1-4684-0113-4), *Stochastic Storage Processes*; [Kella & Whitt 1992](https://doi.org/10.1017/s002190020004314x), *Useful martingales for stochastic storage processes with Lévy input*; [Dębicki & Mandjes 2015](https://doi.org/10.1007/978-3-319-20693-6), *Queues and Lévy Fluctuation Theory*


### Storage Workload Reflection, Kella–Boxma–Mandjes Transform, and Pollaczek–Khintchine

`PaperLib.Probability.LevyProcess.StorageWorkload` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LevyProcess/StorageWorkload.lean) · 48 public theorems · 4 definitions · 1,488 lines

Pathwise Skorokhod storage workload for subordinator input and unit release rate, its Laplace exponent, the Kella–Boxma–Mandjes (2006) finite-time double Laplace transform and emptiness identity, past-future increment independence and shift invariance, the stationary storage law under subcritical mean jump rate, the generalized Pollaczek–Khintchine transform, total-variation convergence, and explicit gamma and deterministic witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`storageWorkload`, `storageWorkload_def`, `storageWorkload_apply`, `storageWorkload_zero`, `storageWorkload_nonneg`, `storageWorkload_le_add`, `sub_le_storageWorkload`, `storageWorkload_mono_init`, `abs_storageWorkload_sub_le`, `storageWorkload_eq_of_sInf_le`, `storageWorkload_add`, `IsLevyProcess.measurable_storageWorkload`, `IsLevyProcess.measurable_storageWorkload_uncurry`, `subordinatorStorageExponent`, `subordinatorStorageExponent_def`, `subordinatorStorageExponent_zero`, `subordinatorStorageExponent_sub_ge`, `subordinatorStorageExponent_pos_of_mean_lt_one`, `strictMonoOn_subordinatorStorageExponent_of_mean_lt_one`, `tendsto_subordinatorStorageExponent_atTop`, `tendsto_subordinatorStorageExponent_atTop_of_mean_lt_one`, `hasDerivWithinAt_subordinatorStorageExponent_zero`, `tendsto_subordinatorStorageExponent_div_nhdsGT`, `HasZeroDriftSubordinatorLaw.hasLaplaceExponent_id_sub`, `HasZeroDriftSubordinatorLaw.integrable_eval`, `HasZeroDriftSubordinatorLaw.integral_eval_eq`, `HasZeroDriftSubordinatorLaw.integral_exp_neg_storageWorkload_mul_sub_eq`, `HasZeroDriftSubordinatorLaw.integral_exp_neg_storageWorkload_eq`, `HasZeroDriftSubordinatorLaw.integral_exp_neg_probReal_storageWorkload_eq_zero`, `IsLevyProcess.indepFun_past_future_increments`, `IsLevyProcess.isLevyProcess_shift`, `IsLevyProcess.identDistrib_shift_fin`, `IsLevyProcess.identDistrib_shift`, `IsSubordinator.isSubordinator_shift`, `HasZeroDriftSubordinatorLaw.hasZeroDriftSubordinatorLaw_shift`, `HasZeroDriftSubordinatorLaw.ae_tendsto_id_sub_atBot`, `stationaryStorageLaw`, `stationaryStorageLaw_def`, `IsLevyProcess.isProbabilityMeasure_stationaryStorageLaw`, `stationaryStorageLaw_Iio_zero_eq_zero` …

**Literature-linked results**

- *theorem, exact match* — Proves the transient double Laplace transform and emptiness identity, stationary invariance under subcritical drift, and the generalized Pollaczek-Khintchine formula. (48 declarations; Kella & Whitt 1992; Kella & Boxma 2013; Asmussen 2003)

**Sources**: [Prabhu 1980](https://doi.org/10.1007/978-1-4684-0113-4), *Stochastic Storage Processes*; [Dębicki & Mandjes 2015](https://doi.org/10.1007/978-3-319-20693-6), *Queues and Lévy Fluctuation Theory*; [Kella & Whitt 1992](https://doi.org/10.1017/s002190020004314x), *Useful martingales for stochastic storage processes with Lévy input*; [Kella & Boxma 2013](https://doi.org/10.1017/s0021900200013474), *Useful Martingales for Stochastic Storage Processes with Lévy-Type Input*; [Kendall 1957](https://doi.org/10.1111/j.2517-6161.1957.tb00257.x), *Some Problems in the Theory of Dams*; [Asmussen 2003](https://doi.org/10.1007/b97236), *Applied Probability and Queues*


### Turnstile Stream Tractability and the Fourier–Hahn–Lévy Conjecture

`PaperLib.Probability.LevyProcess.StreamTractability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LevyProcess/StreamTractability.lean) · 20 public theorems · 7 definitions · 528 lines

Flags: states conjecture(s)

Develops the one-dimensional integer restriction `ProbabilityTheory.levyCharExponent1D` of unit-ball Lévy–Khintchine characteristic exponents (Sato, *Lévy Processes and Infinitely Divisible Distributions*, Cambridge Univ. Press, 1999, §8), its Hermitian symmetry, nonnegativity, and quadratic submultiplicativity, together with turnstile stream tractability `ProbabilityTheory.IsStreamTractable`, Hermitian and general Fourier–Hahn–Lévy estimability, the Fourier–Hahn–Lévy conjecture `ProbabilityTheory.FourierHahnLevyConjecture` of Pettie and Wang, and non-vacuity and sharpness witnesses under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.levyCharExponent1D`, `ProbabilityTheory.levyCharExponent1D_zero`, `ProbabilityTheory.levyCharExponent1D_neg`, `ProbabilityTheory.re_levyCharExponent1D_nonneg`, `ProbabilityTheory.re_levyCharExponent1D_mul_le`.
- `ProbabilityTheory.IsStreamTractable`, `ProbabilityTheory.IsHermitianFourierHahnLevyEstimable`, `ProbabilityTheory.IsFourierHahnLevyEstimable`, `ProbabilityTheory.isFourierHahnLevyEstimable_iff_hermitian`, `ProbabilityTheory.FourierHahnLevyConjecture`.
- `ProbabilityTheory.isStreamTractable_zero`, `ProbabilityTheory.isFourierHahnLevyEstimable_zero`, `ProbabilityTheory.isStreamTractable_id`, `ProbabilityTheory.isFourierHahnLevyEstimable_id`, `ProbabilityTheory.not_isHermitianFourierHahnLevyEstimable_id`, `ProbabilityTheory.not_isFourierHahnLevyEstimable_fourthPower`.

**Literature-linked results**

- *conjecture, close match* — Formalizes the open Fourier-Hahn-Lévy conjecture asserting that every turnstile stream-tractable integer function is estimable via 1D unit-ball Lévy characteristic exponents. (1 declaration; Indyk 2000; Kallenberg 2021)
- *theorem, close match* — Proves quadratic submultiplicativity of 1D Lévy exponents, Hermitian reduction of Fourier-Hahn-Lévy estimability, and tractability/impossibility witnesses on Z. (20 declarations; Indyk 2000; Kallenberg 2021)

**Sources**: [Applebaum 2009](https://doi.org/10.1017/cbo9780511809781), *Lévy Processes and Stochastic Calculus*; [Samorodnitsky & Taqqu 2017](https://doi.org/10.1201/9780203738818), *Stable Non-Gaussian Random Processes*; [Indyk 2000](https://doi.org/10.1109/sfcs.2000.892082), *Stable distributions, pseudorandom generators, embeddings and data stream computation*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Cumulants of Pure-Jump Subordinators and Independent Convolutions

`PaperLib.Probability.LevyProcess.SubordinatorCumulants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LevyProcess/SubordinatorCumulants.lean) · 12 public theorems · 0 definitions · 830 lines

Develops the exponential-integrability, moment-generating, cumulant-generating, and classical cumulant theory for pure-jump subordinators (Cont & Tankov Proposition 3.13) and convolutions of real probability measures:

1. **PRM bridge and exponential moments** (`mem_integrableExpSet_pureJumpLevyMeasure`, `zero_mem_interior_integrableExpSet_pureJumpLevyMeasure`, `mgf_id_pureJumpLevyMeasure`, `cgf_id_pureJumpLevyMeasure`): identifies `pureJumpLevyMeasure 0 Q hfv` as the time-`1` law of `prmSubordinator Q`, computes `mgf id` and `cgf id` on `(-∞, r)` when `Q` has an exponential moment at `r > 0`, and establishes polynomial-exponential integrability `integrable_pow_mul_exp_of_subordinator`.
2. **Subordinator cumulant formulas** (`cumulant_id_pureJumpLevyMeasure_one`, `cumulant_id_pureJumpLevyMeasure`, `cumulant_id_pureJumpLevyMeasure_zero_drift`): proves $\kappa_1 = \gamma_0 + \int x\,Q(dx)$ and $\kappa_k = \int x^k\,Q(dx)$ for $k \ge 2$ via dominated differentiation under the integral sign.
3. **Convolution and shift cumulants** (`zero_mem_interior_integrableExpSet_conv`, `cumulant_id_conv`, `cumulant_id_dirac_conv_one`, `cumulant_id_dirac_conv_of_two_le`).

**Main declarations**

- `ProbabilityTheory.mem_integrableExpSet_pureJumpLevyMeasure`, `ProbabilityTheory.zero_mem_interior_integrableExpSet_pureJumpLevyMeasure`, `ProbabilityTheory.mgf_id_pureJumpLevyMeasure`, `ProbabilityTheory.cgf_id_pureJumpLevyMeasure`, `ProbabilityTheory.integrable_pow_mul_exp_of_subordinator`.
- `ProbabilityTheory.cumulant_id_pureJumpLevyMeasure_one`, `ProbabilityTheory.cumulant_id_pureJumpLevyMeasure`, `ProbabilityTheory.cumulant_id_pureJumpLevyMeasure_zero_drift`.
- `ProbabilityTheory.zero_mem_interior_integrableExpSet_conv`, `ProbabilityTheory.cumulant_id_conv`, `ProbabilityTheory.cumulant_id_dirac_conv_one`, `ProbabilityTheory.cumulant_id_dirac_conv_of_two_le`.

**Literature-linked results**

- *theorem, close match* — Computes exact moment-generating and cumulant-generating functions of pure-jump subordinators and identifies their k-th cumulants with k-th Lévy-measure moments. (12 declarations; Kyprianou 2014; Embrechts, Goldie & Veraverbeke 1979)

**Sources**: [Applebaum 2009](https://doi.org/10.1017/cbo9780511809781), *Lévy Processes and Stochastic Calculus*; [Schilling, Song & Vondraček 2012](https://doi.org/10.1515/9783110269338), *Bernstein Functions*; [Kyprianou 2014](https://doi.org/10.1007/978-3-642-37632-0), *Fluctuations of Lévy Processes with Applications: Introductory Lectures*; [Embrechts, Goldie & Veraverbeke 1979](https://doi.org/10.1007/bf00535504), *Subexponentiality and infinite divisibility*


### Fourier Exponents, Power-Law Integral Bounds, and Independent Sums of Subordinators

`PaperLib.Probability.LevyProcess.SubordinatorFourier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LevyProcess/SubordinatorFourier.lean) · 54 public theorems · 3 definitions · 935 lines

Characteristic exponents for pure-jump subordinators on $\mathbb{R}$ and `EuclideanSpace ℝ (Fin 1)`, power-law trigonometric integral bounds on $(0, 1]$, and product-space independent superposition of càdlàg subordinators and PRM realizations.

**Public declarations** (extracted from source; the module docstring lists none)

`isSubordinatorLevyMeasure_zero`, `IsSubordinatorLevyMeasure.add`, `IsSubordinatorLevyMeasure.integrableOn_min_one`, `IsSubordinatorLevyMeasure.integrableOn_one_sub_exp`, `IsSubordinatorLevyMeasure.integrableOn_one_sub_cos`, `IsSubordinatorLevyMeasure.integrableOn_sin`, `IsSubordinatorLevyMeasure.integrableOn_abs_sin`, `subordinatorCharExponent`, `subordinatorCharExponent_def`, `subordinatorCharExponent_zero`, `subordinatorCharExponentFinOne`, `subordinatorCharExponentFinOne_apply`, `subordinatorCharExponentFinOne_zero`, `re_subordinatorCharExponent`, `re_subordinatorCharExponent_nonneg`, `im_subordinatorCharExponent`, `abs_im_subordinatorCharExponent_le`, `continuous_subordinatorCharExponent`, `measurable_subordinatorCharExponent`, `continuous_subordinatorCharExponentFinOne`, `measurable_subordinatorCharExponentFinOne`, `subordinatorCharExponent_add`, `subordinatorCharExponent_dirac_one_pi`, `HasZeroDriftSubordinatorLaw.charFun_eq`, `charFun_prmSubordinator`, `subordinatorDensityMeasure`, `subordinatorDensityMeasure_def`, `subordinatorDensityMeasure_zero`, `subordinatorDensityMeasure_add`, `restrict_Ioi_subordinatorDensityMeasure`, `integral_subordinatorDensityMeasure`, `isSubordinatorLevyMeasure_subordinatorDensityMeasure`, `isSubordinatorLevyMeasure_subordinatorDensityMeasure_half`, `setIntegral_Ioc_zero_rpow`, `setIntegral_Ioc_rpow`, `setIntegral_Ioc_zero_abs_mul_div_rpow`, `setIntegral_Ioc_inv_abs_one_div_rpow`, `setIntegral_Ioc_zero_inv_abs_one_sub_cos_div_rpow_ge`, `one_div_eight_mul_rpow_le_setIntegral_Ioc_zero_inv_abs`, `setIntegral_Ioc_half_inv_abs_one_sub_cos_div_rpow_ge` …

**Literature-linked results**

- *theorem, close match* — Establishes trigonometric small-jump integral bounds, exact PRM subordinator characteristic functions, and closure under independent sums. (54 declarations; Kyprianou 2014; Kallenberg 2021)

**Sources**: [Schilling, Song & Vondraček 2012](https://doi.org/10.1515/9783110269338), *Bernstein Functions*; [Applebaum 2009](https://doi.org/10.1017/cbo9780511809781), *Lévy Processes and Stochastic Calculus*; [Kyprianou 2014](https://doi.org/10.1007/978-3-642-37632-0), *Fluctuations of Lévy Processes with Applications: Introductory Lectures*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Bertoin's Law of the Iterated Logarithm for Subordinators

`PaperLib.Probability.LevyProcess.SubordinatorLIL` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LevyProcess/SubordinatorLIL.lean) · 7 public theorems · 1 definitions · 1,038 lines

Bertoin's law of the iterated logarithm at $+\infty$ for subordinators whose Bernstein Laplace exponent $f$ is regularly varying of index $\gamma \in (0, 1)$ at $0^+$ (Bertoin, *Lévy Processes*, 1996, Ch. III, Theorem 14; Fristedt–Pruitt 1971) under standard Lean axioms. For any local inverse $\varphi$ of $f$ near $0^+$ and $g(t) = \log(\log t) / \varphi(t^{-1} \log(\log t))$, almost surely $\liminf_{t \to \infty} D_t / g(t) = \gamma (1 - \gamma)^{(1 - \gamma) / \gamma}$ in `EReal` and `ℝ`, simplifying on $f(s) = s^\gamma$ to $g(t) = t^{1 / \gamma} (\log \log t)^{1 - 1 / \gamma}$.

**Main declarations**

- `ProbabilityTheory.subordinatorLILScale`, `ProbabilityTheory.subordinatorLILScale_def`, `ProbabilityTheory.subordinatorLILScale_apply`
- `ProbabilityTheory.invFunOn_bernstein_eventually_nhdsGT_zero`
- `ProbabilityTheory.bertoin_liminf_subordinator_ereal`, `ProbabilityTheory.bertoin_liminf_subordinator`, `ProbabilityTheory.bertoin_liminf_subordinator_invFunOn`
- `ProbabilityTheory.rpow_bernstein_regularlyVarying_and_lilScale`

**Literature-linked results**

- *theorem, exact match* — Proves the Fristedt-Pruitt-Bertoin liminf law of the iterated logarithm at infinity for subordinators with regularly varying Laplace exponent of index gamma in (0, 1). (7 declarations; Fristedt & Pruitt 1971; Pruitt 1981)

**Sources**: [Kyprianou 2014](https://doi.org/10.1007/978-3-642-37632-0), *Fluctuations of Lévy Processes with Applications: Introductory Lectures*; [Schilling, Song & Vondraček 2012](https://doi.org/10.1515/9783110269338), *Bernstein Functions*; [Fristedt & Pruitt 1971](https://doi.org/10.1007/bf00563135), *Lower functions for increasing random walks and subordinators*; [Pruitt 1981](https://doi.org/10.1214/aop/1176994266), *The Growth of Random Walks and Lévy Processes*


### Closed-Ball Strict Exit Times and Stopped Pure-Jump Dynkin Identities

`PaperLib.Probability.LevyProcess.SymmetricDynkin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LevyProcess/SymmetricDynkin.lean) · 14 public theorems · 3 definitions · 1,028 lines

This module develops the closed-ball strict exit time and stopped pure-jump Dynkin identities for symmetric pure-jump Lévy processes on $\mathbb{R}^d$ (`EuclideanSpace ℝ (Fin d)`), building on `PaperLib.Probability.LevyProcess.SymmetricGenerator`:

1. **Closed-ball strict exit time** (`ProbabilityTheory.closedBallExitTime`): rational-skeleton representation (`ProbabilityTheory.setOf_closedBallExitTime_lt_ofReal`), measurability (`ProbabilityTheory.measurable_closedBallExitTime`), monotonicity in radius, and boundary norm lower bound at finite exit (`ProbabilityTheory.le_norm_eval_closedBallExitTime`).
2. **Stopped pure-jump Dynkin identities**: finite-horizon stopped expectation identity (`ProbabilityTheory.integral_eval_min_closedBallExitTime_sub_eq`), infinite-horizon upper bound (`ProbabilityTheory.lintegral_closedBallExitTime_le`), almost-sure finiteness (`ProbabilityTheory.ae_closedBallExitTime_lt_top`), integrability of $\tau_\rho^x$, terminal stopped Dynkin identity (`ProbabilityTheory.integral_eval_closedBallExitTime_eq`), and exterior lower bound (`ProbabilityTheory.le_lintegral_closedBallExitTime`).
3. **Non-vacuity and separation witnesses**: explicit symmetric compound Poisson witness and asymmetric separation witness showing reflection symmetry of $\nu$ is essential.

**Main declarations**

- `ProbabilityTheory.closedBallExitTime`, `ProbabilityTheory.closedBallExitTime_def`, `ProbabilityTheory.closedBallExitTime_apply`, `ProbabilityTheory.closedBallExitTime_mono`, `ProbabilityTheory.setOf_closedBallExitTime_lt_ofReal`, `ProbabilityTheory.measurable_closedBallExitTime`, `ProbabilityTheory.le_norm_eval_closedBallExitTime`, `ProbabilityTheory.integral_eval_min_closedBallExitTime_sub_eq`, `ProbabilityTheory.lintegral_closedBallExitTime_le`, `ProbabilityTheory.ae_closedBallExitTime_lt_top`, `ProbabilityTheory.integrable_toReal_closedBallExitTime`, `ProbabilityTheory.integral_eval_closedBallExitTime_eq`, `ProbabilityTheory.le_lintegral_closedBallExitTime`.

**Literature-linked results**

- *theorem, close match* — Proves measurability via rational skeletons, stopped Dynkin generator identities, and mean closed-ball exit-time bounds for symmetric pure-jump Lévy processes. (14 declarations; Pruitt 1981; Ethier & Kurtz 1986)

**Sources**: [Applebaum 2009](https://doi.org/10.1017/cbo9780511809781), *Lévy Processes and Stochastic Calculus*; [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Pruitt 1981](https://doi.org/10.1214/aop/1176994266), *The Growth of Random Walks and Lévy Processes*; [Ethier & Kurtz 1986](https://doi.org/10.1002/9780470316658), *Markov Processes*


### Symmetric Nonlocal Jump Generators and Small-Jump Second Moment Bounds

`PaperLib.Probability.LevyProcess.SymmetricGenerator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LevyProcess/SymmetricGenerator.lean) · 19 public theorems · 2 definitions · 1,177 lines

This module develops the analytic and semigroup prerequisites for symmetric pure-jump Lévy processes on $\mathbb{R}^d$ (`EuclideanSpace ℝ (Fin d)`), building on `PaperLib.Probability.LevyProcess.LevyKhintchine`:

1. **Symmetric nonlocal jump generator** (`ProbabilityTheory.symJumpGenerator`): defined via the symmetrized second difference $\frac{1}{2} \int (f(x+y) + f(x-y) - 2 f(x))\,\mathrm{d}\nu(y)$, uniform quadratic Taylor bounds on closed balls inside $C^2$ domains, $\nu$-integrability for arbitrary Lévy measures, and equivalence for symmetric Lévy measures with both the unit-ball compensated gradient integral and the principal-value limit as $\varepsilon \to 0^+$.
2. **Small-jump second moment bound**: preservation of zero drift, zero Gaussian covariance, and reflection symmetry under `LevyTriplet.smallJump`, reflection symmetry of the associated Lévy–Khintchine semigroup, and the Fatou characteristic-function bound $\int \|w\|^2\,\mathrm{d}P_t^{\tau_\eta}(w) \le t \int_{\|z\| < \eta} \|z\|^2\,\mathrm{d}\nu(z)$.
3. **Uniform short-time semigroup differentiation** (`ProbabilityTheory.uniform_tendsto_semigroup_generator_closedBall`): uniform convergence on $\overline{B}(0, \rho)$ of $h^{-1}(\int f(y+w)\,\mathrm{d}P_h^\tau(w) - f(y))$ to `symJumpGenerator τ.levyMeasure f y` as $h \to 0^+$.

**Main declarations**

- `ProbabilityTheory.symJumpGenerator`, `ProbabilityTheory.exists_abs_symJumpDiff_le_of_contDiffOn_ball`, `ProbabilityTheory.integrable_symJumpDiff_of_contDiffAt`, `ProbabilityTheory.integrable_symJumpDiff_of_mem_closedBall`, `ProbabilityTheory.symJumpGenerator_eq_integral_closedBall_comp`, `ProbabilityTheory.tendsto_setIntegral_compl_norm_eq_symJumpGenerator`.
- `ProbabilityTheory.LevyTriplet.smallJump_drift_eq_zero`, `ProbabilityTheory.LevyTriplet.smallJump_cov_eq_zero`, `ProbabilityTheory.LevyTriplet.map_neg_smallJump_levyMeasure`, `ProbabilityTheory.map_neg_levyKhintchineSemigroup`, `ProbabilityTheory.integrable_norm_sq_levyKhintchineSemigroup_smallJump`, `ProbabilityTheory.integral_norm_sq_levyKhintchineSemigroup_smallJump_le`.
- `ProbabilityTheory.uniform_tendsto_semigroup_generator_closedBall`.

**Literature-linked results**

- *theorem, close match* — Establishes quadratic C2 Taylor bounds, Lévy-integrability, and semigroup generator limits for symmetric pure-jump Lévy processes on R^d. (19 declarations; Ethier & Kurtz 1986; Berg & Forst 1975; Pruitt 1981)

**Sources**: [Applebaum 2009](https://doi.org/10.1017/cbo9780511809781), *Lévy Processes and Stochastic Calculus*; [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Ethier & Kurtz 1986](https://doi.org/10.1002/9780470316658), *Markov Processes*; [Berg & Forst 1975](https://doi.org/10.1007/978-3-642-66128-0), *Potential Theory on Locally Compact Abelian Groups*; [Pruitt 1981](https://doi.org/10.1214/aop/1176994266), *The Growth of Random Walks and Lévy Processes*


### Open-Ball Exit Times and Quasi-Left-Continuity for Symmetric Lévy Processes

`PaperLib.Probability.LevyProcess.SymmetricStable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LevyProcess/SymmetricStable.lean) · 13 public theorems · 2 definitions · 1,434 lines

Develops open-ball exit potential theory for càdlàg Lévy processes on $\mathbb{R}^d$ (`EuclideanSpace ℝ (Fin d)`), building on `PaperLib.Probability.LevyProcess.SymmetricDynkin` and `PaperLib.Probability.LevyProcess.LevyKhintchineDecomp`:

1. **Open-ball first exit time** (`ProbabilityTheory.openBallExitTime`): pathwise definition, monotonicity in radius, closed-ball sandwich bounds, and spatial and temporal scaling laws.
2. **Blumenthal immediate boundary exit** (`ProbabilityTheory.ae_openBallExitTime_eq_zero_of_le_norm`): for a reflection-symmetric càdlàg Lévy process starting on or outside $\partial B(0, r)$ ($r > 0$), $\tau_r^x = 0$ a.s.
3. **Quasi-left-continuity along concentric balls and open-ball Dynkin identity** (`ProbabilityTheory.ae_openBallExitTime_eq_iSup_closedBallExitTime`, `ProbabilityTheory.aemeasurable_openBallExitTime`, `ProbabilityTheory.ae_openBallExitTime_lt_top`, `ProbabilityTheory.integrable_toReal_openBallExitTime`, `ProbabilityTheory.integral_toReal_openBallExitTime_eq`): approximation of $\tau_r^x$ by strict exit times $\tau_{\rho_n}^{\mathrm{cl}, x}$ along interior radii $\rho_n \uparrow r$ and the exact mean exit time formula $\mathbb{E}[\tau_r^x] = f(x) / c$.

**Main declarations**

- `ProbabilityTheory.openBallExitTime`, `ProbabilityTheory.openBallExitTime_def`, `ProbabilityTheory.openBallExitTime_apply`, `ProbabilityTheory.openBallExitTime_mono`, `ProbabilityTheory.closedBallExitTime_le_openBallExitTime`, `ProbabilityTheory.openBallExitTime_le_closedBallExitTime`, `ProbabilityTheory.openBallExitTime_smul`, `ProbabilityTheory.openBallExitTime_time_smul`.
- `ProbabilityTheory.ae_openBallExitTime_eq_zero_of_le_norm`, `ProbabilityTheory.ae_openBallExitTime_eq_iSup_closedBallExitTime`, `ProbabilityTheory.aemeasurable_openBallExitTime`, `ProbabilityTheory.ae_openBallExitTime_lt_top`, `ProbabilityTheory.integrable_toReal_openBallExitTime`, `ProbabilityTheory.integral_toReal_openBallExitTime_eq`.

**Literature-linked results**

- *theorem, close match* — Proves spatial/temporal exit-time scaling, immediate boundary exit, and quasi-left-continuous approximation of open-ball exit times from closed-ball exit times. (13 declarations; Pruitt 1981; Pittenger & Shih 1973; Applebaum 2009)

**Sources**: [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Chung & Walsh 2005](https://doi.org/10.1007/0-387-28696-9), *Markov Processes, Brownian Motion, and Time Symmetry*; [Pruitt 1981](https://doi.org/10.1214/aop/1176994266), *The Growth of Random Walks and Lévy Processes*; [Pittenger & Shih 1973](https://doi.org/10.1090/s0002-9947-1973-0336827-2), *Coterminal families and the strong Markov property*; [Applebaum 2009](https://doi.org/10.1017/cbo9780511809781), *Lévy Processes and Stochastic Calculus*


### Pure-Jump Finite-Variation Lévy Exponents, Tail Moments, and Tempered Stable Families

`PaperLib.Probability.LevyProcess.TemperedStable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LevyProcess/TemperedStable.lean) · 71 public theorems · 12 definitions · 1,080 lines

Flags: 1 formalization caveat

Pure-jump finite-variation Lévy–Khintchine exponents (`pureJumpCharExp`, `pureJumpCharFun`), polynomial tail-moment criteria (`HasLevyTailMoment`, `integrable_id_iff_hasLevyTailMoment_one`), the compound Poisson bridge (`pureJumpCharFun_eq_charFun_compoundPoissonMeasure`), two-sided `α`-stable (`twoSidedStableLevyMeasure`), CGMY tempered stable (`cgmyLevyMeasure`, `cgmyCharExp`), Variance Gamma (`vgLevyMeasure`), and concrete witnesses.

**Main declarations**

- `ProbabilityTheory.pureJumpCharExp`, `ProbabilityTheory.pureJumpCharFun`, `ProbabilityTheory.pureJumpCharFun_eq_charFun_compoundPoissonMeasure`: pure-jump finite-variation Lévy–Khintchine characteristic exponent and compound Poisson bridge.
- `ProbabilityTheory.HasLevyTailMoment`, `ProbabilityTheory.integrable_id_iff_hasLevyTailMoment_one`, `ProbabilityTheory.hasLevyTailMoment_smul_iff_integrable_abs_rpow`: polynomial tail-moment criteria for Lévy measures.
- `ProbabilityTheory.twoSidedStableLevyMeasure`, `ProbabilityTheory.cgmyLevyMeasure`, `ProbabilityTheory.cgmyCharExp`, `ProbabilityTheory.pureJumpCharExp_cgmyLevyMeasure`: two-sided $\alpha$-stable and CGMY tempered stable Lévy measures and characteristic exponents.
- `ProbabilityTheory.vgLevyMeasure`, `ProbabilityTheory.vgLevyMeasure_eq_gamma_add_neg`, `ProbabilityTheory.pureJumpCharFun_vgLevyMeasure`, `ProbabilityTheory.pureJumpCharFun_vgLevyMeasure_eq_charFun_gamma_conv`, `ProbabilityTheory.pureJumpCharFun_vgLevyMeasure_mcc`: Variance Gamma Lévy measure, difference-of-Gammas decomposition, and $(C,G,M)$ / $(\sigma,\nu,\theta)$ characteristic functions.
- `ProbabilityTheory.witness_alphaStable_half`, `ProbabilityTheory.witness_twoSidedStable_infiniteVariation`, `ProbabilityTheory.witness_cgmy_half`, `ProbabilityTheory.witness_vg_unit`: concrete positive and negative boundary witnesses.

**Literature-linked results**

- *theorem, exact match* — Establishes polynomial tail-moment equivalences, compound Poisson bridges, and closed-form CGMY and Variance Gamma characteristic exponents. (71 declarations; Rosiński 2007; Samorodnitsky & Taqqu 2017; Barndorff-Nielsen 1997)

**Sources**: [Applebaum 2009](https://doi.org/10.1017/cbo9780511809781), *Lévy Processes and Stochastic Calculus*; [Kyprianou 2014](https://doi.org/10.1007/978-3-642-37632-0), *Fluctuations of Lévy Processes with Applications: Introductory Lectures*; [Rosiński 2007](https://doi.org/10.1016/j.spa.2006.10.003), *Tempering stable processes*; [Samorodnitsky & Taqqu 2017](https://doi.org/10.1201/9780203738818), *Stable Non-Gaussian Random Processes*; [Barndorff-Nielsen 1997](https://doi.org/10.1111/1467-9469.00045), *Normal Inverse Gaussian Distributions and Stochastic Volatility Modelling*


### Tempered `α`-Stable Subordinators: Exponential Tilting, Fractional Moments, and PRM Realization

`PaperLib.Probability.LevyProcess.TemperedStableSubordinator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LevyProcess/TemperedStableSubordinator.lean) · 29 public theorems · 10 definitions · 1,021 lines

Theory of positive strictly `α`-stable subordinator marginals (`0 < α < 1`, `t > 0`) and their exponentially tilted tempered `α`-stable counterparts (`λ > 0`), proved under standard Lean axioms:

- **Positive strictly `α`-stable subordinator marginal law** (`0 < α < 1`, `t > 0`): explicit Zolotarev scale `(t cos(π α / 2))^{1/α}` and location `s tan(π α / 2)` parameterizing `TauCeti.Probability.stableMeasure α 1 s m` so that the one-sided Laplace transform equals `exp(-t u^α)` for `u ≥ 0`, concentrated on `(0, ∞)` with Lebesgue density `positiveStableSubordinatorPDFReal α t`.
- **Exponentially tilted tempered `α`-stable subordinator marginal law** (`0 < α < 1`, `λ > 0`, `t > 0`): Esscher tilt `(positiveStableSubordinatorMeasure α t).tilted (fun x ↦ -λ x)`, explicit Lebesgue density `exp(-λ x + λ^α t) * positiveStableSubordinatorPDFReal α t x`, moment-generating function `exp(-t ((u + λ)^α - λ^α))` for `u > -λ`, finiteness of fractional moments `∫ x^q` for all `q ≥ 0`, and exact large-time fractional moment asymptotics `(∫ x^q ∂ν_t) / (α λ^{α - 1} t)^q → 1` as `t → ∞` for `q > 0`.
- **Tempered `α`-stable subordinator process and canonical Poisson random measure realization**: the process predicate `IsTemperedStableSubordinator`, fractional moment asymptotics for any realization, and existence via the canonical driftless PRM subordinator driven by the Lévy measure `(α / Γ(1 - α)) exp(-λ x) x^{-(α + 1)} dx` on `(0, ∞)`.

**Main declarations**

- `ProbabilityTheory.positiveStableSubordinatorScale`, `ProbabilityTheory.positiveStableSubordinatorLocation`, `ProbabilityTheory.positiveStableSubordinatorMeasure`, `ProbabilityTheory.positiveStableSubordinatorPDFReal`, `ProbabilityTheory.mgf_id_positiveStableSubordinatorMeasure_neg`, `ProbabilityTheory.ae_pos_positiveStableSubordinatorMeasure`, `ProbabilityTheory.positiveStableSubordinatorMeasure_eq_withDensity`.
- `ProbabilityTheory.temperedStableSubordinatorMeasure`, `ProbabilityTheory.temperedStableSubordinatorPDFReal`, `ProbabilityTheory.isProbabilityMeasure_temperedStableSubordinatorMeasure`, `ProbabilityTheory.ae_pos_temperedStableSubordinatorMeasure`, `ProbabilityTheory.temperedStableSubordinatorMeasure_eq_withDensity`, `ProbabilityTheory.mgf_id_temperedStableSubordinatorMeasure_neg`, `ProbabilityTheory.integrable_rpow_temperedStableSubordinatorMeasure`, `ProbabilityTheory.tendsto_integral_rpow_temperedStableSubordinatorMeasure_div`.
- `ProbabilityTheory.IsTemperedStableSubordinator`, `ProbabilityTheory.IsTemperedStableSubordinator.tendsto_integral_rpow_div`, `ProbabilityTheory.temperedStableSubordinatorLevyMeasure`, `ProbabilityTheory.temperedStableSubordinator`, `ProbabilityTheory.temperedStableSubordinatorLaw`, `ProbabilityTheory.isSubordinatorLevyMeasure_temperedStableSubordinatorLevyMeasure`, `ProbabilityTheory.integral_Ioi_one_sub_exp_temperedStableSubordinatorLevyMeasure`, `ProbabilityTheory.isTemperedStableSubordinator_temperedStableSubordinator`.

**Literature-linked results**

- *theorem, exact match* — Proves exact one-sided Laplace transforms, Esscher tilting identities, closed-form fractional moments, and PRM realization of tempered alpha-stable subordinators. (29 declarations; Rosiński 2007; Samorodnitsky & Taqqu 2017)

**Sources**: [Schilling, Song & Vondraček 2012](https://doi.org/10.1515/9783110269338), *Bernstein Functions*; [Kyprianou 2014](https://doi.org/10.1007/978-3-642-37632-0), *Fluctuations of Lévy Processes with Applications: Introductory Lectures*; [Rosiński 2007](https://doi.org/10.1016/j.spa.2006.10.003), *Tempering stable processes*; [Samorodnitsky & Taqqu 2017](https://doi.org/10.1201/9780203738818), *Stable Non-Gaussian Random Processes*


### Two-Sided Exit Theory, Strong Markov Property, and Pistorius Reflected Exit Formulas

`PaperLib.Probability.LevyProcess.TwoSidedExit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LevyProcess/TwoSidedExit.lean) · 54 public theorems · 8 definitions · 1,482 lines

Fluctuation theory for real càdlàg Lévy processes:

1. `firstDownCrossing` and càdlàg crossing bounds.
2. `levyFiltration`, `IsRightStoppingTime`, `IsLevyProcess.strongMarkov_integral_mul`, and `IsLevyProcess.integral_expNeg_add_of_strongMarkov`.
3. `HasTwoSidedExitFormulas`, `HasTwoSidedExitFormulas.logConcaveOn`, and right-differentiability.
4. Pistorius reflected exit Laplace transforms (`pistorius_inventory_exit_laplace`, `pistorius_storage_exit_laplace`).
5. Expected reflected exit times (`r ↓ 0`) and concrete witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`firstDownCrossing`, `firstDownCrossing_anti_level`, `firstDownCrossing_mono_path`, `firstUpCrossing_neg_eq_firstDownCrossing`, `firstDownCrossing_neg_eq_firstUpCrossing`, `firstUpCrossing_add_const`, `firstDownCrossing_add_const`, `firstDownCrossing_lt_ofReal_iff`, `sInf_lt_iff_firstDownCrossing_lt`, `IsLevyProcess.measurable_firstDownCrossing`, `le_eval_firstUpCrossing_of_isCadlag`, `eval_firstDownCrossing_le_of_isCadlag`, `firstUpCrossing_ne_firstDownCrossing_of_lt`, `levyFiltration`, `levyFiltration_mono`, `measurable_eval_levyFiltration`, `IsRightStoppingTime`, `isRightStoppingTime_iff`, `isRightStoppingTime_min`, `IsPreStoppingEvent`, `isPreStoppingEvent_iff`, `IsRightStoppingTime.isPreStoppingEvent_univ`, `IsRightStoppingTime.isPreStoppingEvent_lt`, `IsLevyProcess.levyFiltration_le`, `IsRightStoppingTime.measurable`, `IsLevyProcess.isRightStoppingTime_firstUpCrossing`, `IsLevyProcess.isRightStoppingTime_firstDownCrossing`, `reflectedUpCrossingQ`, `measurable_reflectedUpCrossingQ`, `reflectedUpCrossingQ_eq_firstUpCrossing_skorokhodReflect`, `IsLevyProcess.isRightStoppingTime_firstUpCrossing_skorokhodReflect`, `IsLevyProcess.measurable_firstUpCrossing_skorokhodReflect`, `IsLevyProcess.indepFun_past_future`, `IsLevyProcess.identDistrib_future_fin`, `postShiftQ`, `IsLevyProcess.measurable_postShiftQ`, `IsLevyProcess.strongMarkov_integral_mul_bcf`, `IsLevyProcess.strongMarkov_integral_mul`, `IsLevyProcess.integral_expNeg_add_of_strongMarkov`, `HasTwoSidedExitFormulas` …

**Literature-linked results**

- *theorem, exact match* — Proves the strong Markov property at right stopping times, log-concavity of scale functions, and Pistorius's Laplace transforms for exit times of reflected Lévy processes. (54 declarations; Pistorius 2004; Avram, Kyprianou & Pistorius 2004; Kuznetsov, Kyprianou & Rivero 2012; Pittenger & Shih 1973)

**Sources**: [Kyprianou 2014](https://doi.org/10.1007/978-3-642-37632-0), *Fluctuations of Lévy Processes with Applications: Introductory Lectures*; [Kyprianou 2006](https://doi.org/10.1007/978-3-540-31343-4), *Introductory Lectures on Fluctuations of Lévy Processes with Applications*; [Pistorius 2004](https://doi.org/10.1023/b:jotp.0000020481.14371.37), *On Exit and Ergodicity of the Spectrally One-Sided Lévy Process Reflected at Its Infimum*; [Avram, Kyprianou & Pistorius 2004](https://doi.org/10.1214/aoap/1075828052), *Exit problems for spectrally negative Lévy processes and applications to (Canadized) Russian options*; [Kuznetsov, Kyprianou & Rivero 2012](https://doi.org/10.1007/978-3-642-31407-0_2), *The Theory of Scale Functions for Spectrally Negative Lévy Processes*; [Pittenger & Shih 1973](https://doi.org/10.1090/s0002-9947-1973-0336827-2), *Coterminal families and the strong Markov property*


### Canonical Two-Sided Skorokhod Regulators, Solution Problem, and Adaptedness

`PaperLib.Probability.LevyProcess.TwoSidedRegulator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LevyProcess/TwoSidedRegulator.lean) · 26 public theorems · 5 definitions · 1,143 lines

This module develops the Jordan regulator decomposition `(L, U)` of the Kruk–Lehoczky–Ramanan–Shreve two-sided Skorokhod shift on `[a, b]`, Tanaka-type existence and uniqueness for `IsTwoSidedSkorokhodSolution`, raw-filtration strong adaptedness for pathwise continuous processes, and nontrivial / sharpness witnesses, formalized under standard Lean axioms.

**Main declarations**

- Jordan regulators and Stieltjes complementarity: `twoSidedSkorokhodLower`, `twoSidedSkorokhodUpper`, `twoSidedSkorokhodLower_def`, `twoSidedSkorokhodLower_apply`, `twoSidedSkorokhodUpper_def`, `twoSidedSkorokhodUpper_apply`, `twoSidedSkorokhodUpper_sub_lower`, `twoSidedSkorokhodLower_zero`, `twoSidedSkorokhodUpper_zero`, `twoSidedSkorokhodLower_eq_of_eqOn`, `twoSidedSkorokhodUpper_eq_of_eqOn`, `monotoneOn_twoSidedSkorokhodLower`, `monotoneOn_twoSidedSkorokhodUpper`, `continuousOn_twoSidedSkorokhodLower`, `continuousOn_twoSidedSkorokhodUpper`, `stieltjesProcessIntegral_eq_setIntegral_stieltjesFunction`, `stieltjesFunction_measure_restrict_Ioc_eq`.
- Canonical two-sided Skorokhod problem: `IsTwoSidedSkorokhodSolution`, `isTwoSidedSkorokhodSolution_iff`, `isTwoSidedSkorokhodSolution_twoSidedSkorokhodReflect`, `eqOn_reflect_of_isTwoSidedSkorokhodSolution`, `eqOn_of_isTwoSidedSkorokhodSolution`.
- Raw-filtration strong adaptedness: `stronglyAdapted_twoSidedSkorokhodShift`, `stronglyAdapted_twoSidedSkorokhodReflect`, `stronglyAdapted_twoSidedSkorokhodLower`, `stronglyAdapted_twoSidedSkorokhodUpper`.
- Witnesses: `exists_twoSidedSkorokhod_bothBarriers_witness`, `exists_twoSidedSkorokhodReflect_sharp_lipschitz_witness`, `exists_nonUnique_isTwoSidedSkorokhodSolution_eq_endpoints`.

**Literature-linked results**

- *theorem, exact match* — Proves Stieltjes boundary complementarity, Tanaka existence and uniqueness of two-sided Skorokhod solutions on [a, b], and raw-filtration strong adaptedness. (26 declarations; Kruk, Lehoczky, Ramanan & Shreve 2007; Tanaka 1979; Lions & Sznitman 1984)

**Sources**: [Whitt 2002](https://doi.org/10.1007/b97479), *Stochastic-Process Limits*; [Asmussen 2003](https://doi.org/10.1007/b97236), *Applied Probability and Queues*; [Kruk, Lehoczky, Ramanan & Shreve 2007](https://doi.org/10.1214/009117906000000890), *An explicit formula for the Skorokhod map on [0, a]*; [Tanaka 1979](https://doi.org/10.32917/hmj/1206135203), *Stochastic differential equations with reflecting boundary condition in convex regions*; [Lions & Sznitman 1984](https://doi.org/10.1002/cpa.3160370408), *Stochastic differential equations with reflecting boundary conditions*


### Two-Sided Skorokhod Reflection on `[a, b]`

`PaperLib.Probability.LevyProcess.TwoSidedSkorokhod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LevyProcess/TwoSidedSkorokhod.lean) · 25 public theorems · 2 definitions · 1,055 lines

Explicit Kruk–Lehoczky–Ramanan–Shreve (2007) two-sided Skorokhod shift and reflection maps on a closed interval `[a, b]`, supremum-norm stability, semigroup restart laws, continuity, local monotonicity, and bounded variation, formalized under standard Lean axioms.

**Main declarations**

- Explicit Kruk–Lehoczky–Ramanan–Shreve map and bounds: `twoSidedSkorokhodShift`, `twoSidedSkorokhodReflect`, `twoSidedSkorokhodShift_def`, `twoSidedSkorokhodShift_apply`, `twoSidedSkorokhodReflect_def`, `twoSidedSkorokhodReflect_apply`, `twoSidedSkorokhodShift_zero_eq`, `twoSidedSkorokhodReflect_zero_eq`, `twoSidedSkorokhodShift_zero`, `twoSidedSkorokhodReflect_zero`, `twoSidedSkorokhodShift_eq_of_eqOn`, `twoSidedSkorokhodReflect_eq_of_eqOn`, `twoSidedSkorokhodReflect_mem_Icc`.
- Stability, semigroup restart, continuity, local monotonicity, and bounded variation: `abs_twoSidedSkorokhodShift_sub_le`, `abs_twoSidedSkorokhodReflect_sub_le`, `twoSidedSkorokhodShift_add`, `twoSidedSkorokhodReflect_add`, `abs_twoSidedSkorokhodShift_sub_le_of_osc`, `continuousOn_twoSidedSkorokhodShift`, `continuousOn_twoSidedSkorokhodReflect`, `monotoneOn_twoSidedSkorokhodShift_of_gt`, `antitoneOn_twoSidedSkorokhodShift_of_lt`, `twoSidedSkorokhodShift_eq_of_Icc`, `twoSidedSkorokhodReflect_lt_of_osc`, `lt_twoSidedSkorokhodReflect_of_osc`, `monotoneOn_or_antitoneOn_twoSidedSkorokhodShift_of_osc`, `boundedVariationOn_twoSidedSkorokhodShift`.

**Literature-linked results**

- *theorem, exact match* — Proves sup-norm Lipschitz stability, semigroup restart identities, continuity preservation, and bounded variation for the explicit two-sided Skorokhod map on [a, b]. (25 declarations; Kruk, Lehoczky, Ramanan & Shreve 2007)

**Sources**: [Whitt 2002](https://doi.org/10.1007/b97479), *Stochastic-Process Limits*; [Asmussen 2003](https://doi.org/10.1007/b97236), *Applied Probability and Queues*; [Kruk, Lehoczky, Ramanan & Shreve 2007](https://doi.org/10.1214/009117906000000890), *An explicit formula for the Skorokhod map on [0, a]*


### Unit-Rate Poisson Processes, Independent Families, and Functional Strong Law

`PaperLib.Probability.LevyProcess.UnitPoissonProcess` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LevyProcess/UnitPoissonProcess.lean) · 16 public theorems · 2 definitions · 446 lines

This module defines unit-rate Poisson processes on arbitrary probability spaces as càdlàg subordinators vanishing on `(-∞, 0]` with Poisson one-dimensional marginals, constructs independent families indexed by arbitrary types on infinite product probability spaces, and proves almost sure integer-valuedness together with the scalar functional strong law of large numbers (Ethier--Kurtz, 1986; Pang--Talreja--Whitt, 2007).

**Main declarations**

- `ProbabilityTheory.IsUnitPoissonProcess`, `ProbabilityTheory.isUnitPoissonProcess_iff`: characterization of a real-valued unit-rate Poisson process on `(Ω, P)` and projection API (`.isSubordinator`, `.isLevyProcess`, `.isProbabilityMeasure`, `.zero_of_nonpos`, `.monotoneOn`, `.nonneg`, `.isCadlag`, `.hasLaw`).
- `ProbabilityTheory.isUnitPoissonProcess_unitPoissonProcess`: canonical realization via the Poisson random measure subordinator of `δ₁`.
- `ProbabilityTheory.IsUnitPoissonProcess.ae_natCast_range`: almost every sample path takes values in `ℕ` simultaneously at all `t ∈ ℝ`.
- `ProbabilityTheory.IsIndepUnitPoissonFamily`, `ProbabilityTheory.isIndepUnitPoissonFamily_iff`, `ProbabilityTheory.exists_indepUnitPoissonFamily`: universe-polymorphic construction of mutually independent unit-rate Poisson processes indexed by any `ι : Type u`.
- `ProbabilityTheory.IsUnitPoissonProcess.ae_tendsto_div_atTop`, `ProbabilityTheory.IsUnitPoissonProcess.ae_tendstoUniformlyOn_scaled`: almost sure asymptotic rate `N(u)/u → 1` and compact-uniform convergence of `u ↦ N(n u)/n` to `id`.
- `ProbabilityTheory.not_isUnitPoissonProcess_deterministic_drift`: negative sharpness witness showing deterministic unit-speed drift is not a unit-rate Poisson process.

**Literature-linked results**

- *theorem, close match* — Constructs infinite independent families of unit-rate Poisson processes and proves almost-sure integer-valuedness and the uniform functional strong law of large numbers. (16 declarations; Ethier & Kurtz 1986; Pang, Talreja & Whitt 2007)

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Whitt 2002](https://doi.org/10.1007/b97479), *Stochastic-Process Limits*; [Ethier & Kurtz 1986](https://doi.org/10.1002/9780470316658), *Markov Processes*; [Pang, Talreja & Whitt 2007](https://doi.org/10.1214/06-ps091), *Martingale proofs of many-server heavy-traffic limits for Markovian queues*


### Continuous-Time Wiener–Hopf Factorization, Spitzer's Identity, and Overflow at Zero

`PaperLib.Probability.LevyProcess.WienerHopf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LevyProcess/WienerHopf.lean) · 18 public theorems · 1 definitions · 1,447 lines

Analyticity of Laplace exponents and negative Wiener–Hopf factors, continuous-time Wiener–Hopf factorization at an independent `Exp(q)` horizon via dyadic limits of `PaperLib.Probability.discrete_wienerHopf_factorization`, continuous-time Spitzer expectation identities, analytic continuation of the negative Wiener–Hopf factor for spectrally negative Lévy processes, and unified `u = 0` overflow theorems (infinite-variation and driftless-subordinator Takács).

**Main declarations**

- `HasLaplaceExponent.analyticOnNhd_psi`, `IsLevyProcess.analyticOnNhd_laplace_sInf_exp`, `IsLevyProcess.identDistrib_sub_sSup_eq_sInf`, `IsLevyProcess.wienerHopf_bounded_factorization`, `IsLevyProcess.wienerHopf_charFun_factorization`, `HasLaplaceExponent.integrable_exp_mul_sSup_Icc`, `HasLaplaceExponent.integral_exp_neg_exp_mul_sSup_eq`, `HasLaplaceExponent.wienerHopf_exp_factorization`, `spitzer_expectation_exp_of_bound`, `spitzer_expectation_exp_of_subordinator`, `HasLaplaceExponent.laplace_sInf_exp_mul_psi_sub_eq`, `HasLaplaceExponent.laplace_sInf_exp_eq`, `HasLaplaceExponent.integral_exp_neg_prob_sInf_eq_zero_of_tendsto_atTop`, `HasLaplaceExponent.integral_exp_neg_prob_sInf_eq_zero`, `prob_sSup_sub_id_pos_of_tendsto_psi_div`, `probReal_sSup_sub_id_pos_of_tendsto_psi_div`, `prob_sSup_sub_id_pos_of_zeroDriftSubordinator`, `laplace_sInf_exp_linearDrift_witness`.

**Literature-linked results**

- *theorem, exact match* — Proves continuous-time Wiener-Hopf factorization at an independent exponential horizon, continuous-time Spitzer identities, and zero-threshold overflow formulas. (18 declarations; Spitzer 1956; Bertoin 1997; Kuznetsov, Kyprianou & Rivero 2012; Dębicki & Mandjes 2015)

**Sources**: [Kyprianou 2014](https://doi.org/10.1007/978-3-642-37632-0), *Fluctuations of Lévy Processes with Applications: Introductory Lectures*; [Kyprianou 2006](https://doi.org/10.1007/978-3-540-31343-4), *Introductory Lectures on Fluctuations of Lévy Processes with Applications*; [Spitzer 1956](https://doi.org/10.1090/s0002-9947-1956-0079851-x), *A combinatorial lemma and its application to probability theory*; [Bertoin 1997](https://doi.org/10.1214/aoap/1034625257), *Exponential decay and ergodicity of completely asymmetric Lévy processes in a finite interval*; [Kuznetsov, Kyprianou & Rivero 2012](https://doi.org/10.1007/978-3-642-31407-0_2), *The Theory of Scale Functions for Spectrally Negative Lévy Processes*; [Dębicki & Mandjes 2015](https://doi.org/10.1007/978-3-319-20693-6), *Queues and Lévy Fluctuation Theory*


