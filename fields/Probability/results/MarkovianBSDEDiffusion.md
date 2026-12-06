# Markovian BSDE Diffusion

Area `PaperLib.Probability.MarkovianBSDEDiffusion` of DeepMind's PaperLib: 7 modules, 374 public theorems, 61 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DiffusionRealization` | 23 | Markovian Diffusion Realizations, Aronson Densities, and Stopped BSDE Stability |
| `FeynmanKac` | 81 | Space-Time Dynkin Martingales and the Nonlinear Pardoux–Peng Feynman–Kac Bridge |
| `MartingaleEquation` | 53 | Filtered Backward Martingale Equations, Discounted Linear Pricing, and Grönwall Comparison |
| `MildContraction` | 44 | Backward Mild Feynman–Kac Operators and Bielecki Banach Contractions |
| `MildSemigroup` | 11 | Mild Backward Semigroup Stability, Comparison, Dynamic Programming, and Strong Feller Continuity |
| `SemilinearPDE` | 95 | Semilinear Terminal Parabolic Equations, Whole-Line Comparison, and Kobylanski Linearization |
| `StoppingBMO` | 67 | Stopping-Time BMO Processes, Almost-Sure Markovian BSDEs, and Doléans–Dade Measures |

### Markovian Diffusion Realizations, Aronson Densities, and Stopped BSDE Stability

`PaperLib.Probability.MarkovianBSDEDiffusion.DiffusionRealization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovianBSDEDiffusion/DiffusionRealization.lean) · 23 public theorems · 13 definitions · 723 lines

Infrastructure for uniformly elliptic, spatially Lipschitz multidimensional Markovian diffusions, two-sided Aronson Gaussian transition densities, $L^1$ and fractional state-increment bounds, elliptic diffusion generators, stopped BSDE stochastic calculus on Mathlib's `Matrix.Norms.Frobenius`, shifted standard Brownian motions, and weak forward Kolmogorov adjoint equations.

**Main declarations**

- `PaperLib.ProbabilityTheory.diffusionCovar`, `PaperLib.ProbabilityTheory.diffusionCovar_transpose`, `PaperLib.ProbabilityTheory.IsRegularDiffusionCoeff`, `PaperLib.ProbabilityTheory.IsRegularDiffusionCoeff.mul_frobeniusNormSq_ge`, `PaperLib.ProbabilityTheory.IsRegularDiffusionCoeff.mul_frobeniusNormSq_le`, `PaperLib.ProbabilityTheory.exists_isRegularDiffusionCoeff_identity`, `PaperLib.ProbabilityTheory.not_isRegularDiffusionCoeff_zero_sigma`.
- `PaperLib.ProbabilityTheory.HasAronsonTransitionDensity`, `PaperLib.ProbabilityTheory.HasAronsonTransitionDensity.p_pos`, `PaperLib.ProbabilityTheory.HasAronsonTransitionDensity.eq_of_ae_eq_comp_of_continuous`, `PaperLib.ProbabilityTheory.HasL1IncrementBound`, `PaperLib.ProbabilityTheory.HasL1IncrementBound.rpow_increment_le`.
- `PaperLib.ProbabilityTheory.ellipticDiffusionGenerator`, `PaperLib.ProbabilityTheory.HasDivergenceFormDriftPairing`.
- `PaperLib.ProbabilityTheory.bsdeProductDrift`, `PaperLib.ProbabilityTheory.HasBSDEProductItoFormula`, `PaperLib.ProbabilityTheory.HasStoppedBSDEItoFormula`, `PaperLib.ProbabilityTheory.HasStoppedBSDEDifferenceIsometry`, `PaperLib.ProbabilityTheory.HasStoppedBSDEDifferenceIsometry.z_energy_le`.
- `PaperLib.ProbabilityTheory.IsStandardBrownianOn`, `PaperLib.ProbabilityTheory.HasWeakForwardKolmogorovAdjoint`, `PaperLib.ProbabilityTheory.HasTransitionDensityAdjoint`.

**Sources**: [Stroock & Varadhan 1997](https://doi.org/10.1007/3-540-28999-2), *Multidimensional Diffusion Processes*; [Bass 1998](https://doi.org/10.1007/b97611), *Diffusions and Elliptic Operators*; [Aronson 1967](https://doi.org/10.1090/s0002-9904-1967-11830-5), *Bounds for the fundamental solution of a parabolic equation*; [Pardoux & Peng 1990](https://doi.org/10.1016/0167-6911(90)90082-6), *Adapted solution of a backward stochastic differential equation*; [Yamada & Watanabe 1971](https://doi.org/10.1215/kjm/1250523691), *On the uniqueness of solutions of stochastic differential equations*


### Space-Time Dynkin Martingales and the Nonlinear Pardoux–Peng Feynman–Kac Bridge

`PaperLib.Probability.MarkovianBSDEDiffusion.FeynmanKac` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovianBSDEDiffusion/FeynmanKac.lean) · 81 public theorems · 7 definitions · 1,032 lines

Couples the semilinear backward parabolic PDE (`SemilinearPDE`) to the filtered backward martingale equation (`MartingaleEquation`) along one-dimensional diffusions (`MartingaleProblem`) and physical-measure Black–Scholes delta hedging (`TauCeti.Probability.Finance.BlackScholes.Hedge`).

**Main declarations**

- `ProbabilityTheory.spaceTimeItoGenerator`, `ProbabilityTheory.spaceTimeDynkinProcess`, `ProbabilityTheory.SolvesSpaceTimeDynkinOn`, `ProbabilityTheory.bsdeMarkovValue`, `ProbabilityTheory.bsdeMarkovControl`, `ProbabilityTheory.bsdePathwiseCoupledDriver`, `ProbabilityTheory.SolvesSpaceTimeDynkinOn.isBSDEMartingaleSolution`, `ProbabilityTheory.SolvesSpaceTimeDynkinOn.condExp_bsde_ae_eq`, `ProbabilityTheory.spaceTimeItoGenerator_sq_sub_two_mul`, `ProbabilityTheory.SolvesSpaceTimeDynkinOn.integral_sub_sq_add_two_mul_eq_control_sq`, `ProbabilityTheory.SolvesSpaceTimeDynkinOn.integral_sq_sub_eq_control_sq`, `ProbabilityTheory.SolvesSpaceTimeDynkinOn.integral_sub_sq_eq_control_sq`, `ProbabilityTheory.bsdeSemilinearResidual_eq_zero_on_Ico_of_ae_eq_zero_along_family`, `ProbabilityTheory.blackScholesHedgingDriver`, `ProbabilityTheory.solvesBSDESemilinearAt_blackScholesHedgingDriver_iff`, `ProbabilityTheory.solvesBSDESemilinearAt_blackScholesHedgingDriver_iff_hedgeDrift`, `ProbabilityTheory.solvesBSDESemilinearAt_callPrice`, `ProbabilityTheory.solvesBSDESemilinearAt_putPrice`.

**Sources**: [Pardoux & Rășcanu 2014](https://doi.org/10.1007/978-3-319-05714-9), *Stochastic Differential Equations, Backward SDEs, Partial Differential Equations*; [Zhang 2017](https://doi.org/10.1007/978-1-4939-7256-2), *Backward Stochastic Differential Equations*; [Pardoux & Peng 2005](https://doi.org/10.1007/bfb0007334), *Backward stochastic differential equations and quasilinear parabolic partial differential equations*; [Kac 1949](https://doi.org/10.1090/s0002-9947-1949-0027960-x), *On Distributions of Certain Wiener Functionals*; [Pardoux & Tang 1999](https://doi.org/10.1007/s004409970001), *Forward-backward stochastic differential equations and quasilinear parabolic PDEs*


### Filtered Backward Martingale Equations, Discounted Linear Pricing, and Grönwall Comparison

`PaperLib.Probability.MarkovianBSDEDiffusion.MartingaleEquation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovianBSDEDiffusion/MartingaleEquation.lean) · 53 public theorems · 7 definitions · 1,065 lines

Real-valued backward stochastic differential equations in martingale form on an arbitrary $\mathbb{R}_{\ge 0}$-filtered measure space: $Y_t(\omega) = \xi(\omega) + \int_t^T g(s, \omega, Y_s(\omega))\,\mathrm{d}s - (M_T(\omega) - M_t(\omega))$ for $0 \le t \le T$.

**Main declarations**

- `ProbabilityTheory.bsdeForwardCompensated`, `ProbabilityTheory.IsBSDEMartingaleSolution`, `ProbabilityTheory.IsBSDEMartingaleSolution.terminal_ae_eq`, `ProbabilityTheory.IsBSDEMartingaleSolution.integrable_terminal`, `ProbabilityTheory.IsBSDEMartingaleSolution.condExp_ae_eq`, `ProbabilityTheory.IsBSDEMartingaleSolution.setIntegral_eval_eq`, `ProbabilityTheory.IsBSDEMartingaleSolution.integral_eval_eq`, `ProbabilityTheory.IsBSDEMartingaleSolution.restrict_horizon`, `ProbabilityTheory.IsBSDEMartingaleSolution.ae_eq_of_le_of_le`, `ProbabilityTheory.IsBSDEMartingaleSolution.condExp_intermediate_ae_eq`, `ProbabilityTheory.IsBSDEMartingaleSolution.bsdeForwardCompensated_sub_ae_eq`, `ProbabilityTheory.isBSDEMartingaleSolution_condExp_zero`, `ProbabilityTheory.boolStepFiltration`, `ProbabilityTheory.boolUniformMeasure`, `ProbabilityTheory.boolAnticipativeProcess`, `ProbabilityTheory.exists_isBSDEMartingaleSolution_bool`, `ProbabilityTheory.not_isBSDEMartingaleSolution_anticipative_bool`, `ProbabilityTheory.linearRateBSDEDriver`, `ProbabilityTheory.ae_eq_bondPrice_mul_condExp_of_isBSDEMartingaleSolution`, `ProbabilityTheory.ae_eq_condExp_exp_neg_integral_of_isBSDEMartingaleSolution`, `ProbabilityTheory.bsdeDriverDiscrepancy`, `ProbabilityTheory.integral_abs_sub_le_of_isBSDEMartingaleSolution`, `ProbabilityTheory.ae_eq_of_isBSDEMartingaleSolution`, `ProbabilityTheory.ae_le_of_isBSDEMartingaleSolution`.

**Sources**: [Pardoux & Rășcanu 2014](https://doi.org/10.1007/978-3-319-05714-9), *Stochastic Differential Equations, Backward SDEs, Partial Differential Equations*; [Zhang 2017](https://doi.org/10.1007/978-1-4939-7256-2), *Backward Stochastic Differential Equations*; [Pardoux & Peng 1990](https://doi.org/10.1016/0167-6911(90)90082-6), *Adapted solution of a backward stochastic differential equation*; [Bismut 1973](https://doi.org/10.1016/0022-247x(73)90066-8), *Conjugate convex functions in optimal stochastic control*


### Backward Mild Feynman–Kac Operators and Bielecki Banach Contractions

`PaperLib.Probability.MarkovianBSDEDiffusion.MildContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovianBSDEDiffusion/MildContraction.lean) · 44 public theorems · 6 definitions · 882 lines

Flags: 1 formalization caveat

Building on `PaperLib.Probability.MarkovProcess.PathLawFamily`, this module defines the backward mild Feynman–Kac operator (`ProbabilityTheory.bsdeMildOp`), the bounded mild BSDE solution predicate (`ProbabilityTheory.IsBSDEMildSolution`) and canonical selector (`ProbabilityTheory.bsdeMildSolution`), the Bielecki-weighted Banach carrier (`ProbabilityTheory.bsdeBieleckiSet`, `ProbabilityTheory.bsdeBieleckiUnweight`, `ProbabilityTheory.bsdeBieleckiMap`), and proves strict Banach contraction and global existence and uniqueness of bounded mild BSDE solutions on Borel topological state spaces, together with Wiener positive and negative witnesses on `ℝ`.

**Main declarations**

- `ProbabilityTheory.bsdeMildOp`, `ProbabilityTheory.bsdeMildOp_of_ge`, `ProbabilityTheory.bsdeMildOp_at_terminal`, `ProbabilityTheory.bsdeMildOp_zero_driver`, `ProbabilityTheory.IsBSDEMildSolution`, `ProbabilityTheory.isBSDEMildSolution_iff`, `ProbabilityTheory.bsdeMildSolution`, `ProbabilityTheory.bsdeMildOp_of_ge_eq`, `ProbabilityTheory.bsdeMildSolution_of_ge`, `ProbabilityTheory.bsdeMildSolution_at_terminal`.
- `ProbabilityTheory.bsdeBieleckiUnweight`, `ProbabilityTheory.abs_bsdeBieleckiUnweight_le`, `ProbabilityTheory.bsdeBieleckiSet`, `ProbabilityTheory.isClosed_bsdeBieleckiSet`, `ProbabilityTheory.isClosed_bsdeBieleckiSet_inter`, `ProbabilityTheory.measurable_bsdeBieleckiUnweight`, `ProbabilityTheory.exists_mem_bsdeBieleckiSet_unweight_eq`, `ProbabilityTheory.bsdeBieleckiMap`, `ProbabilityTheory.bsdeBieleckiMap_apply`, `ProbabilityTheory.bsdeBieleckiUnweight_bsdeBieleckiMap`.
- `ProbabilityTheory.abs_bsdeDriver_le_of_lipschitz`, `ProbabilityTheory.IsMarkovPathLawFamily.integrable_eval_of_bdd`, `ProbabilityTheory.IsMarkovPathLawFamily.intervalIntegrable_integral_profile`.
- `ProbabilityTheory.abs_bsdeMildOp_le`, `ProbabilityTheory.measurable_bsdeMildOp`, `ProbabilityTheory.bielecki_bsdeMildOp_sub_le`, `ProbabilityTheory.mapsTo_bsdeBieleckiMap`, `ProbabilityTheory.contractingWith_bsdeBieleckiMap`, `ProbabilityTheory.exists_isBSDEMildSolution_of_mapsTo_bsdeBieleckiMap`, `ProbabilityTheory.existsUnique_isBSDEMildSolution`, `ProbabilityTheory.isBSDEMildSolution_bsdeMildSolution`, `ProbabilityTheory.eq_bsdeMildSolution_of_isBSDEMildSolution`, `ProbabilityTheory.measurable_bsdeMildSolution`, `ProbabilityTheory.bsdeMildSolution_eq_bsdeMildOp`, `ProbabilityTheory.exists_isBSDEMildSolution_real`, `ProbabilityTheory.exists_not_isBSDEMildSolution_real`.

**Sources**: [Pardoux & Rășcanu 2014](https://doi.org/10.1007/978-3-319-05714-9), *Stochastic Differential Equations, Backward SDEs, Partial Differential Equations*; [Ma & Yong 2007](https://doi.org/10.1007/978-3-540-48831-6), *Forward-Backward Stochastic Differential Equations and their Applications*; [Pardoux & Peng 2005](https://doi.org/10.1007/bfb0007334), *Backward stochastic differential equations and quasilinear parabolic partial differential equations*; [Kac 1949](https://doi.org/10.1090/s0002-9947-1949-0027960-x), *On Distributions of Certain Wiener Functionals*; [Pardoux & Peng 1990](https://doi.org/10.1016/0167-6911(90)90082-6), *Adapted solution of a backward stochastic differential equation*; [Delarue 2002](https://doi.org/10.1016/s0304-4149(02)00085-6), *On the existence and uniqueness of solutions to FBSDEs in a non-degenerate case*


### Mild Backward Semigroup Stability, Comparison, Dynamic Programming, and Strong Feller Continuity

`PaperLib.Probability.MarkovianBSDEDiffusion.MildSemigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovianBSDEDiffusion/MildSemigroup.lean) · 11 public theorems · 0 definitions · 745 lines

Building on `PaperLib.Probability.MarkovianBSDEDiffusion.MildContraction`, this module establishes quantitative exponential perturbation stability (depending solely on the second driver's Lipschitz constant `L`), exponential a priori bounds, global monotone comparison, Markov dynamic programming across intermediate maturities, and spatial continuity prior to maturity under `ProbabilityTheory.IsStrongFellerPathFamily` (together with a constant-path discontinuity counterexample on `ℝ`) for bounded mild BSDE solutions.

**Main declarations**

- `ProbabilityTheory.IsBSDEMildSolution.abs_sub_le`, `ProbabilityTheory.abs_bsdeMildSolution_sub_le`, `ProbabilityTheory.abs_bsdeMildSolution_le`.
- `ProbabilityTheory.IsBSDEMildSolution.le`, `ProbabilityTheory.bsdeMildSolution_le_bsdeMildSolution`.
- `ProbabilityTheory.IsBSDEMildSolution.eq_intermediate_mild`, `ProbabilityTheory.bsdeMildSolution_eq_intermediate_mild`.
- `ProbabilityTheory.IsBSDEMildSolution.continuous_spatial`, `ProbabilityTheory.continuous_bsdeMildSolution`, `ProbabilityTheory.bsdeMildSolution_constPathLaw_zero_driver`, `ProbabilityTheory.not_continuous_bsdeMildSolution_constPathLaw_Ici`.

**Sources**: [Pardoux & Rășcanu 2014](https://doi.org/10.1007/978-3-319-05714-9), *Stochastic Differential Equations, Backward SDEs, Partial Differential Equations*; [Ma & Yong 2007](https://doi.org/10.1007/978-3-540-48831-6), *Forward-Backward Stochastic Differential Equations and their Applications*; [Pardoux & Peng 2005](https://doi.org/10.1007/bfb0007334), *Backward stochastic differential equations and quasilinear parabolic partial differential equations*; [Pardoux & Tang 1999](https://doi.org/10.1007/s004409970001), *Forward-backward stochastic differential equations and quasilinear parabolic PDEs*


### Semilinear Terminal Parabolic Equations, Whole-Line Comparison, and Kobylanski Linearization

`PaperLib.Probability.MarkovianBSDEDiffusion.SemilinearPDE` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovianBSDEDiffusion/SemilinearPDE.lean) · 95 public theorems · 13 definitions · 1,113 lines

This module develops the partial-differential analytical foundation for one-dimensional Markovian backward stochastic differential equations (BSDEs): semilinear backward parabolic residuals built from `ProbabilityTheory.itoGenerator`, classical terminal-value Cauchy solutions, subsolutions, and supersolutions on $[0, T] \times \mathbb{R}$, exponential discount gauge covariance, whole-line comparison and classical bounded-difference uniqueness under degenerate diffusion and linear coefficient growth, and Kobylanski's exponential linearization for quadratic-gradient drivers together with closed-form affine travelling waves and separating witnesses.

**Main declarations**

- `ProbabilityTheory.bsdeVolGrad`, `ProbabilityTheory.bsdeSemilinearResidual`, `ProbabilityTheory.SolvesBSDESemilinearAt`, `ProbabilityTheory.IsClassicalBSDESolution`, `ProbabilityTheory.IsClassicalBSDESubsolution`, `ProbabilityTheory.IsClassicalBSDESupersolution`, `ProbabilityTheory.isClassicalBSDESolution_iff_sub_and_super`: BSDE volatility gradient, semilinear parabolic residual, and classical terminal-value solution/subsolution/supersolution predicates on $[0, T] \times \mathbb{R}$.
- `ProbabilityTheory.bsdeDiscountProfile`, `ProbabilityTheory.bsdeDiscountDriver`, `ProbabilityTheory.bsdeSemilinearResidual_bsdeDiscountProfile`, `ProbabilityTheory.isClassicalBSDESolution_bsdeDiscountProfile_iff`, `ProbabilityTheory.le_of_isClassicalBSDESubsolution_of_isClassicalBSDESupersolution`, `ProbabilityTheory.le_of_lipschitz_driver_bsde`, `ProbabilityTheory.eq_of_isClassicalBSDESolution_of_lipschitz_driver`: exponential discount gauge covariance, whole-line semilinear comparison, and Lipschitz classical uniqueness.
- `ProbabilityTheory.quadraticBSDEDriver`, `ProbabilityTheory.kobylanskiLinearDriver`, `ProbabilityTheory.kobylanskiExpTransform`, `ProbabilityTheory.kobylanskiLogTransform`, `ProbabilityTheory.bsdeSemilinearResidual_kobylanskiExpTransform`, `ProbabilityTheory.bsdeSemilinearResidual_kobylanskiLogTransform`, `ProbabilityTheory.isClassicalBSDESolution_quadraticBSDEDriver_iff`, `ProbabilityTheory.quadraticBSDEAffineWave`, `ProbabilityTheory.isClassicalBSDESolution_quadraticBSDEAffineWave`, `ProbabilityTheory.not_solvesBSDESemilinearAt_snd`: Kobylanski exponential linearization, exact residual/solution intertwining, affine travelling waves, and separating witnesses.

**Sources**: [Ladyženskaja, Solonnikov & Ural'ceva 1968](https://doi.org/10.1090/mmono/023), *Linear and Quasi-linear Equations of Parabolic Type*; [Pardoux & Rășcanu 2014](https://doi.org/10.1007/978-3-319-05714-9), *Stochastic Differential Equations, Backward SDEs, Partial Differential Equations*; [Kobylanski 2000](https://doi.org/10.1214/aop/1019160253), *Backward stochastic differential equations and partial differential equations with quadratic growth*; [Pardoux & Peng 2005](https://doi.org/10.1007/bfb0007334), *Backward stochastic differential equations and quasilinear parabolic partial differential equations*; [Briand & Hu 2006](https://doi.org/10.1007/s00440-006-0497-0), *BSDE with quadratic growth and unbounded terminal value*


### Stopping-Time BMO Processes, Almost-Sure Markovian BSDEs, and Doléans–Dade Measures

`PaperLib.Probability.MarkovianBSDEDiffusion.StoppingBMO` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovianBSDEDiffusion/StoppingBMO.lean) · 67 public theorems · 15 definitions · 921 lines

Under standard Lean axioms, foundational infrastructure for multidimensional Markovian backward stochastic differential equations (BSDEs) in stopping-time $\mathrm{BMO}$ spaces, built on Mathlib's canonical Frobenius norm on real matrices (`Matrix.Norms.Frobenius`):

1. **Matrix Frobenius identities**: entry-sum and trace formulas on `Matrix (Fin m) (Fin n) ℝ`.
2. **Deterministic and stopping-time $\mathrm{BMO}$ energy**: slice energy functionals, deterministic $\mathrm{BMO}$ bounds, and stopping-time conditional-expectation $\mathrm{BMO}$ spaces `ProbabilityTheory.IsStoppingTimeBMOOn` with pathwise and Bochner integrability guards, unconditional deterministic-slice bounds, monotonicity, and uniform-bound criteria.
3. **Almost-sure and bounded continuous Markovian BSDE solutions**: $P^{t, x}$-almost-sure pathwise integrability and integral equations `ProbabilityTheory.IsMarkovianBSDESolutionAE` and stopping-time $\mathrm{BMO}$ bounded continuous solutions `ProbabilityTheory.IsBoundedContinuousMarkovianBSDEAE`.
4. **Doléans–Dade exponentials, tilted measures, clamping, and Steinhaus averaging**: exponential density values, tilted measures with absolute continuity and probability-measure criteria, negative-time clamping, and backward Steinhaus time-averaging operators.
5. **Nontrivial filtered Gaussian witnesses**: two-step Gaussian probability space and filtration on $\mathbb{R} \times \mathbb{R}$ yielding positive non-vacuity and negative non-tautology witnesses for stopping-time $\mathrm{BMO}$ and Markovian BSDE solution predicates.

**Main declarations**

- `ProbabilityTheory.frobeniusNorm_sq_eq_sum`, `ProbabilityTheory.frobeniusNorm_sq_eq_trace`, `ProbabilityTheory.frobeniusInner_eq_sum`: Frobenius norm-squared and trace inner-product identities on real matrices.
- `ProbabilityTheory.bmoSliceEnergy`, `ProbabilityTheory.bmoSliceEnergy_nonneg`, `ProbabilityTheory.IsBMOProcessOn`: deterministic $\mathrm{BMO}$ slice energy and process class.
- `ProbabilityTheory.measurable_untopD_zero`, `ProbabilityTheory.IsStoppingTimeBMOClause`, `ProbabilityTheory.IsStoppingTimeBMOOn`, `ProbabilityTheory.IsStoppingTimeBMOOn.slice_integrable`, `ProbabilityTheory.IsStoppingTimeBMOOn.bmoSliceEnergy_le`, `ProbabilityTheory.IsStoppingTimeBMOOn.isBMOProcessOn`, `ProbabilityTheory.IsStoppingTimeBMOOn.mono_bound`, `ProbabilityTheory.isStoppingTimeBMOOn_zero`, `ProbabilityTheory.isStoppingTimeBMOOn_of_bounded`: stopping-time conditional-expectation $\mathrm{BMO}$ processes and structural criteria.
- `ProbabilityTheory.IsMarkovianBSDESolutionAEClause`, `ProbabilityTheory.IsMarkovianBSDESolutionAE`, `ProbabilityTheory.IsBoundedContinuousMarkovianBSDEAE`: $P^{t, x}$-almost-sure and bounded continuous stopping-time $\mathrm{BMO}$ Markovian BSDE solutions.
- `ProbabilityTheory.doleansDadeExpVal`, `ProbabilityTheory.doleansDadeExpVal_zero`, `ProbabilityTheory.IsDoleansDadeMartingale`, `ProbabilityTheory.doleansDadeTiltedMeasure`, `ProbabilityTheory.isProbabilityMeasure_doleansDadeTiltedMeasure`, `ProbabilityTheory.negTimeClamp`, `ProbabilityTheory.steinhausTimeAverage`: Doléans–Dade martingale densities, Girsanov-tilted measures, negative-time clamping, and Steinhaus averaging.
- `ProbabilityTheory.twoStepGaussianMeasure`, `ProbabilityTheory.twoStepGaussianFiltration`, `ProbabilityTheory.twoStepSinProcess`, `ProbabilityTheory.exists_isBMOProcessOn`, `ProbabilityTheory.not_isBMOProcessOn_const`, `ProbabilityTheory.exists_isStoppingTimeBMOOn`, `ProbabilityTheory.not_isStoppingTimeBMOOn_const`, `ProbabilityTheory.exists_isBoundedContinuousMarkovianBSDEAE`, `ProbabilityTheory.exists_isMarkovianBSDESolutionAE`, `ProbabilityTheory.not_isMarkovianBSDESolutionAE_terminal_mismatch`, `ProbabilityTheory.not_isBoundedContinuousMarkovianBSDEAE_terminal_mismatch`: nontrivial filtered Gaussian witnesses.
- `ProbabilityTheory.isDoleansDadeMartingale_gaussianReal`, `ProbabilityTheory.doleansDadeTiltedMeasure_eq_self_of_ae_zero`: standard normal Doléans–Dade unit-mean martingale density and almost-sure zero-tilt invariance.

**Sources**: [Kazamaki 1994](https://doi.org/10.1007/bfb0073585), *Continuous Exponential Martingales and BMO*; [Zhang 2017](https://doi.org/10.1007/978-1-4939-7256-2), *Backward Stochastic Differential Equations*; [John & Nirenberg 1961](https://doi.org/10.1002/cpa.3160140317), *On functions of bounded mean oscillation*; [Doléans-Dade 1970](https://doi.org/10.1007/bf00534595), *Quelques applications de la formule de changement de variables pour les semimartingales*; [Kazamaki 1977](https://doi.org/10.2748/tmj/1178240496), *On a problem of Girsanov*; [Tevzadze 2007](https://doi.org/10.1016/j.spa.2007.05.009), *Solvability of backward stochastic differential equations with quadratic growth*


