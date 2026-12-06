# Stochastic Control

Area `PaperLib.Probability.StochasticControl` of DeepMind's PaperLib: 11 modules, 161 public theorems, 49 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ControllabilityGramian` | 35 | Carathéodory Controllability Gramians and Minimum-Norm Steering |
| `CovarianceSteering` | 12 | Finite-Horizon Optimal Covariance Steering for Linear Itô Systems |
| `CovarianceSteeringSolvable` | 9 | Solvable Finite-Horizon Covariance Steering Cases |
| `DetWienerIntegral` | 19 | Deterministic-Kernel Multidimensional Wiener–Itô Integrals on `(a, b]` |
| `FundamentalMatrix` | 16 | Carathéodory Fundamental Transition Matrices and Variation of Constants |
| `LinearSDE` | 27 | Finite-Horizon Linear Itô SDEs: Predictable Processes, Time Shifts, and Uniqueness |
| `LinearSDEFlow` | 10 | Two-Point Flow, Expectation Formula, Superposition, and Closed-Loop Linear Itô SDEs |
| `LinearSDEVariation` | 3 | Stochastic Variation of Constants and Linear Itô SDE Existence |
| `ProcCovariance` | 15 | Process Covariance, Itô Orthogonality, and Open-Loop Covariance Steering |
| `RiccatiODE` | 9 | Carathéodory Backward Matrix Riccati Equations |
| `StochasticLQ` | 6 | Finite-Horizon Stochastic Linear-Quadratic Optimal Control and Normal Exponential Contraction |

### Carathéodory Controllability Gramians and Minimum-Norm Steering

`PaperLib.Probability.StochasticControl.ControllabilityGramian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticControl/ControllabilityGramian.lean) · 35 public theorems · 7 definitions · 1,414 lines

Flags: 2 formalization caveats

This module develops finite-horizon controllability Gramians, Artstein predictor time-shift identities, and minimum-norm open-loop steering controls for non-autonomous linear systems $\dot{x}(t) = A(t) x(t) + B(t) u(t)$ whose state and input matrices are Lebesgue strongly measurable and locally essentially bounded (Carathéodory regularity):

1. **Carathéodory controllability Gramian (`Matrix.caratheodoryGramian`)**: $$G(t_0, t_1) = \int_{t_0}^{t_1} \Phi_A(t_1, s)\,B(s)\,B(s)^\top\,\Phi_A(t_1, s)^\top\,ds,$$ with unconditional symmetry (`Matrix.transpose_caratheodoryGramian`, `Matrix.isSymm_caratheodoryGramian`), transition-matrix factorization (`Matrix.caratheodoryGramian_eq_mul_integral_mul`), separate endpoint continuity on $[0, T]$ (`Matrix.continuousOn_caratheodoryGramian_left`, `Matrix.continuousOn_caratheodoryGramian_right`), vanishing terminal limit (`Matrix.tendsto_caratheodoryGramian_left_self`), and almost-everywhere congruence (`Matrix.caratheodoryGramian_congr_Icc`).
2. **Quadratic form, positive semidefiniteness, monotonicity, and invertibility**: the quadratic-form integral identity `Matrix.dotProduct_caratheodoryGramian_mulVec`, positive semidefiniteness `Matrix.posSemidef_caratheodoryGramian`, Loewner monotonicity in the initial time `Matrix.posSemidef_sub_caratheodoryGramian_of_le`, and equivalence between positive definiteness and invertibility `Matrix.posDef_caratheodoryGramian_iff_isUnit`.
3. **Predictor / Artstein time-shift Gramian identity**: Carathéodory regularity of the predictor input $s \mapsto \Phi_A(s, s + h) B(s + h)$ on $[0, T - h]$ and the exact congruence identity `Matrix.caratheodoryGramian_predictorShift`, yielding `Matrix.isUnit_caratheodoryGramian_predictorShift_iff` and `Matrix.posDef_caratheodoryGramian_predictorShift_iff`.
4. **Deterministic minimum-norm steering (`Matrix.caratheodorySteeringControl`)**: Borel and Carathéodory regularity, exact endpoint steering and Carathéodory ODE trajectory verification (`Matrix.variationOfConstants_caratheodorySteeringControl`, `Matrix.trajectory_caratheodorySteeringControl`), exact quadratic energy identity (`Matrix.integral_dotProduct_caratheodorySteeringControl`), and minimum-$L^2$-norm optimality (`Matrix.integral_dotProduct_caratheodorySteeringControl_le`).
5. **Autonomous Kalman bridge and non-autonomous `Fin 2` witness**: `Matrix.caratheodoryGramian_const_eq_mul_weightedControllabilityGramian_mul`, `Matrix.posDef_caratheodoryGramian_const_of_isControllable`, `Matrix.isControllable_iff_posDef_caratheodoryGramian_const`, and `Matrix.exists_caratheodoryGramian_steering_fin_two_witness`.

**Public declarations** (extracted from source; the module docstring lists none)

`caratheodoryGramian`, `caratheodoryGramian_def`, `caratheodoryGramian_self`, `caratheodoryGramian_zero_input`, `transpose_caratheodoryGramian`, `isSymm_caratheodoryGramian`, `caratheodoryGramian_eq_mul_integral_mul`, `continuousOn_caratheodoryGramian_left`, `continuousOn_caratheodoryGramian_right`, `tendsto_caratheodoryGramian_left_self`, `caratheodoryGramian_congr_Icc`, `dotProduct_caratheodoryGramian_mulVec`, `posSemidef_caratheodoryGramian`, `posSemidef_sub_caratheodoryGramian_of_le`, `posDef_caratheodoryGramian_iff_isUnit`, `aestronglyMeasurable_fundamentalMatrix_mul_shift`, `exists_ae_norm_fundamentalMatrix_mul_shift_le`, `caratheodoryGramian_predictorShift`, `isUnit_caratheodoryGramian_predictorShift_iff`, `posDef_caratheodoryGramian_predictorShift_iff`, `caratheodorySteeringControl`, `caratheodorySteeringControl_def`, `caratheodorySteeringControl_of_mem_Icc`, `caratheodorySteeringControl_of_notMem_Icc`, `caratheodorySteeringControl_zero_input`, `stronglyMeasurable_caratheodorySteeringControl`, `aestronglyMeasurable_caratheodorySteeringControl`, `exists_ae_norm_caratheodorySteeringControl_le`, `intervalIntegrable_mulVec_caratheodorySteeringControl`, `variationOfConstants_caratheodorySteeringControl`, `trajectory_caratheodorySteeringControl`, `integral_dotProduct_caratheodorySteeringControl`, `integral_dotProduct_caratheodorySteeringControl_le`, `caratheodoryGramian_const_eq_mul_weightedControllabilityGramian_mul`, `posDef_caratheodoryGramian_const_of_isControllable`, `isControllable_iff_posDef_caratheodoryGramian_const`, `exists_caratheodoryGramian_steering_fin_two_witness`

**Sources**: [Fleming & Soner 2006](https://doi.org/10.1007/0-387-31071-1), *Controlled Markov Processes and Viscosity Solutions*; [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Artstein 1982](https://doi.org/10.1109/tac.1982.1103023), *Linear systems with delayed controls: A reduction*; [Chen, Georgiou & Pavon 2015](https://doi.org/10.1109/tac.2015.2457791), *Optimal Steering of a Linear Stochastic System to a Final Probability Distribution, Part II*


### Finite-Horizon Optimal Covariance Steering for Linear Itô Systems

`PaperLib.Probability.StochasticControl.CovarianceSteering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticControl/CovarianceSteering.lean) · 12 public theorems · 2 definitions · 1,101 lines

Flags: 1 formalization caveat

Finite-horizon optimal covariance steering for linear Itô SDEs driven by cross-orthogonal continuous filtered Brownian motions, under standard Lean axioms:

1. `covarianceSteeringCost` and `Matrix.IsCovarianceRiccati` (integral covariance Riccati predicate).
2. `covarianceSteering_completion_of_squares`, closed-loop admissibility, optimality, and uniqueness, and moment/covariance propagation formulas (`vecMean_linearItoVariation`, `vecCov_linearItoVariation`).

**Public declarations** (extracted from source; the module docstring lists none)

`covarianceSteeringCost`, `covarianceSteeringCost_def`, `covarianceSteeringCost_eq_stochasticLQCost`, `covarianceSteeringCost_nonneg`, `IsCovarianceRiccati`, `isCovarianceRiccati_def`, `isCovarianceRiccati_iff`, `isCovarianceRiccati_congr_Icc`, `covarianceSteering_completion_of_squares`, `isLinearItoProcessOn_covarianceRiccati_closedLoop`, `covarianceSteering_feedback_optimal`, `covarianceSteering_feedback_unique`, `vecMean_linearItoVariation`, `vecCov_linearItoVariation`

**Sources**: [Fleming & Soner 2006](https://doi.org/10.1007/0-387-31071-1), *Controlled Markov Processes and Viscosity Solutions*; [Øksendal 2003](https://doi.org/10.1007/978-3-642-14394-6), *Stochastic Differential Equations*; [Chen, Georgiou & Pavon 2015](https://doi.org/10.1109/tac.2015.2457791), *Optimal Steering of a Linear Stochastic System to a Final Probability Distribution, Part II*; [Wonham 1968](https://doi.org/10.1137/0306044), *On a Matrix Riccati Equation of Stochastic Control*; [Liu, Rapakoulias & Tsiotras 2024](https://doi.org/10.1109/tac.2024.3472788), *Optimal Covariance Steering for Discrete-Time Linear Stochastic Systems*


### Solvable Finite-Horizon Covariance Steering Cases

`PaperLib.Probability.StochasticControl.CovarianceSteeringSolvable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticControl/CovarianceSteeringSolvable.lean) · 9 public theorems · 7 definitions · 1,016 lines

This module develops explicit closed-form solvable regimes for finite-horizon optimal covariance steering of linear Itô SDEs under standard Lean axioms, together with cross-orthogonality of time-shifted multi-Brownian coordinates:

1. **Scalar (`Fin 1`) closed-form Riccati flow and covariance homeomorphism**: explicit Riccati curve `PaperLib.Matrix.isCovarianceRiccati_scalar_const`, closed-loop fundamental matrix `PaperLib.Matrix.fundamentalMatrix_scalar_closedLoop`, terminal covariance map `PaperLib.ProbabilityTheory.scalarCovarianceMap`, explicit homeomorphism `PaperLib.ProbabilityTheory.scalarCovarianceHomeomorph` from `Set.Iio (1 / T)` onto `Set.Ioi (0 : ℝ)`, and complete stochastic optimal covariance steering `PaperLib.ProbabilityTheory.scalar_covarianceSteering_solvable`.
2. **Arbitrary-dimension deterministic (`σ = 0`, `A = 0, B = 1, R = 1`) square-root steering**: explicit matrix square-root construction `PaperLib.ProbabilityTheory.covarianceSteering_det_const_solvable` for arbitrary symmetric positive definite initial and terminal covariances.
3. **Cross-orthogonality of time-shifted multi-Brownian coordinates**: `PaperLib.ProbabilityTheory.isCrossOrthogonalBrownian_shifted_multiWiener` on `MultiWienerSpace κ` for any deterministic shift `t₀ : ℝ≥0`.

**Public declarations** (extracted from source; the module docstring lists none)

`isCovarianceRiccati_scalar_const`, `fundamentalMatrix_scalar_closedLoop`, `scalarCovarianceMap`, `scalarCovarianceMap_def`, `scalarCovarianceMap_apply`, `scalarCovarianceHomeomorph`, `scalarCovarianceHomeomorph_apply`, `scalarCovarianceMap_scalarCovarianceHomeomorph_symm`, `scalar_covarianceSteering_solvable`, `covarianceSteering_det_const_solvable`, `isCrossOrthogonalBrownian_shifted_multiWiener`

**Sources**: [Fleming & Soner 2006](https://doi.org/10.1007/0-387-31071-1), *Controlled Markov Processes and Viscosity Solutions*; [Øksendal 2003](https://doi.org/10.1007/978-3-642-14394-6), *Stochastic Differential Equations*; [Chen, Georgiou & Pavon 2015](https://doi.org/10.1109/tac.2015.2457791), *Optimal Steering of a Linear Stochastic System to a Final Probability Distribution, Part II*


### Deterministic-Kernel Multidimensional Wiener–Itô Integrals on `(a, b]`

`PaperLib.Probability.StochasticControl.DetWienerIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticControl/DetWienerIntegral.lean) · 19 public theorems · 1 definitions · 798 lines

Flags: 1 formalization caveat

This module develops deterministic-kernel multidimensional Wiener–Itô stochastic integrals on half-open intervals `(a, b]` over raw filtrations under standard Lean axioms, together with Carathéodory `BrownianIntegrable` constructors and deterministic $L^2$ predictability criteria:

1. **Deterministic-kernel multidimensional Wiener–Itô integrals (`detWienerIntegralIoc`)**: `ProbabilityTheory.detWienerIntegralIoc`, `detWienerIntegralIoc_def`, `detWienerIntegralIoc_apply`, `detWienerIntegralIoc_of_le`, `detWienerIntegralIoc_self`, `detWienerIntegralIoc_zero`.
2. **Measurability, `L²(P)` integrability, zero mean, and algebraic calculus**: `ProbabilityTheory.brownianIntegrable_Ioc_of_le`, `ProbabilityTheory.brownianIntegrable_Ioc_of_bounded`, `ProbabilityTheory.isPredictableL2ProcessOn_of_memLp_Icc`, `ProbabilityTheory.stronglyMeasurable_detWienerIntegralIoc_coord`, `ProbabilityTheory.stronglyMeasurable_detWienerIntegralIoc`, `ProbabilityTheory.memLp_detWienerIntegralIoc_coord`, `ProbabilityTheory.memLp_detWienerIntegralIoc`, `ProbabilityTheory.integral_detWienerIntegralIoc_eq_zero`, `ProbabilityTheory.detWienerIntegralIoc_congr_ae`, `ProbabilityTheory.detWienerIntegralIoc_add_ae_eq`, `ProbabilityTheory.detWienerIntegralIoc_sub_ae_eq`, `ProbabilityTheory.mulVec_detWienerIntegralIoc_ae_eq`, `ProbabilityTheory.detWienerIntegralIoc_split_ae_eq`, and `ProbabilityTheory.detWienerIntegralIoc_zero_left_ae_eq`.

**Public declarations** (extracted from source; the module docstring lists none)

`detWienerIntegralIoc`, `detWienerIntegralIoc_def`, `detWienerIntegralIoc_apply`, `detWienerIntegralIoc_of_le`, `detWienerIntegralIoc_self`, `detWienerIntegralIoc_zero`, `isPredictableL2ProcessOn_of_memLp_Icc`, `brownianIntegrable_Ioc_of_le`, `brownianIntegrable_Ioc_of_bounded`, `stronglyMeasurable_detWienerIntegralIoc_coord`, `stronglyMeasurable_detWienerIntegralIoc`, `memLp_detWienerIntegralIoc_coord`, `memLp_detWienerIntegralIoc`, `integral_detWienerIntegralIoc_eq_zero`, `detWienerIntegralIoc_congr_ae`, `detWienerIntegralIoc_add_ae_eq`, `detWienerIntegralIoc_sub_ae_eq`, `mulVec_detWienerIntegralIoc_ae_eq`, `detWienerIntegralIoc_split_ae_eq`, `detWienerIntegralIoc_zero_left_ae_eq`

**Sources**: [Øksendal 2003](https://doi.org/10.1007/978-3-642-14394-6), *Stochastic Differential Equations*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Itô 1944](https://doi.org/10.3792/pia/1195572786), *Stochastic integral*; [Wonham 1968](https://doi.org/10.1137/0306044), *On a Matrix Riccati Equation of Stochastic Control*


### Carathéodory Fundamental Transition Matrices and Variation of Constants

`PaperLib.Probability.StochasticControl.FundamentalMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticControl/FundamentalMatrix.lean) · 16 public theorems · 8 definitions · 1,447 lines

Flags: 1 formalization caveat

This module develops the Carathéodory two-parameter fundamental transition matrix $\Phi_M(t, s) \in \mathbb{R}^{n \times n}$ generated by Lebesgue-measurable, locally essentially bounded matrix-valued drift functions $M : \mathbb{R} \to \mathbb{R}^{n \times n}$, together with inhomogeneous variation of constants (Duhamel's formula):

1. **Carathéodory fundamental transition matrix (`Matrix.fundamentalMatrix`)**: `Matrix.fundamentalMatrix M t s` solves $\Phi_M(t, s) = I + \int_s^t M(u)\,\Phi_M(u, s)\,du$ on any compact interval where $M$ is measurable and essentially bounded (defaulting to $I$ outside), with `Matrix.fundamentalMatrix_self`, `Matrix.fundamentalMatrix_eq_integral`, `Matrix.continuousOn_fundamentalMatrix` (and left/right projections), `Matrix.fundamentalMatrix_mul_fundamentalMatrix`, `Matrix.isUnit_fundamentalMatrix`, `Matrix.fundamentalMatrix_inv`, `Matrix.fundamentalMatrix_eq_integral_right`, `Matrix.fundamentalMatrix_congr_Icc`, `Matrix.eq_fundamentalMatrix_of_hasDerivAt`, `Matrix.fundamentalMatrix_const`, and `Matrix.fundamentalMatrix_zero`.
2. **Inhomogeneous Carathéodory variation of constants**: `Matrix.eq_variationOfConstants_of_eq_integral` and `Matrix.variationOfConstants_eq_integral` showing that $x(t) = \Phi_M(t, s) x_s + \int_s^t \Phi_M(t, u) f(u)\,du$ is the unique continuous solution on $[0, T]$ to $x(t) = x_s + \int_s^t (M(u) x(u) + f(u))\,du$.
3. **Concrete non-autonomous and non-commuting `Fin 2` witnesses**: `Matrix.exists_fundamentalMatrix_fin_two_witness`.

**Public declarations** (extracted from source; the module docstring lists none)

`fundamentalMatrix`, `fundamentalMatrix_self`, `fundamentalMatrix_eq_integral`, `continuousOn_fundamentalMatrix`, `continuousOn_fundamentalMatrix_left`, `continuousOn_fundamentalMatrix_right`, `fundamentalMatrix_mul_fundamentalMatrix`, `isUnit_fundamentalMatrix`, `fundamentalMatrix_inv`, `fundamentalMatrix_eq_integral_right`, `fundamentalMatrix_congr_Icc`, `eq_fundamentalMatrix_of_hasDerivAt`, `fundamentalMatrix_const`, `fundamentalMatrix_zero`, `variationOfConstants_eq_integral`, `eq_variationOfConstants_of_eq_integral`, `exists_fundamentalMatrix_fin_two_witness`

**Sources**: [Fleming & Soner 2006](https://doi.org/10.1007/0-387-31071-1), *Controlled Markov Processes and Viscosity Solutions*; [Kloeden & Platen 1992](https://doi.org/10.1007/978-3-662-12616-5), *Numerical Solution of Stochastic Differential Equations*; [Artstein 1982](https://doi.org/10.1109/tac.1982.1103023), *Linear systems with delayed controls: A reduction*; [Wonham 1968](https://doi.org/10.1137/0306044), *On a Matrix Riccati Equation of Stochastic Control*


### Finite-Horizon Linear Itô SDEs: Predictable Processes, Time Shifts, and Uniqueness

`PaperLib.Probability.StochasticControl.LinearSDE` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticControl/LinearSDE.lean) · 27 public theorems · 4 definitions · 1,024 lines

Flags: 1 formalization caveat

This module develops the foundational predictable-$L^2$ and uniqueness theory for finite-horizon linear Itô stochastic differential equations with Carathéodory matrix drifts, predictable $L^2$ forcing, and delayed controls under standard Lean axioms:

1. **Predictable $L^2$ vector processes and zero-extended time shifts**: `ProbabilityTheory.IsPredictableL2ProcessOn` (with algebraic closure, horizon monotonicity, bounded Borel matrix action `mulVec_of_bounded`, and fixed-time adaptedness) and `ProbabilityTheory.timeShiftZero` (preserving predictability and exact pathwise / $L^2$ energy).
2. **Finite-horizon linear Itô SDEs and pathwise uniqueness**: `ProbabilityTheory.IsLinearItoProcessOn`, the stopped global `IsMultiItoProcess` bridge (`isMultiItoProcess_min`), initial-value identification (`zero_ae_eq`), explicit Duhamel candidate `ProbabilityTheory.linearItoVariation`, and pathwise / fixed-time uniqueness on `[0, T]` (`ae_eqOn_Icc_of_isLinearItoProcessOn`, `ae_eq_of_isLinearItoProcessOn`).

**Public declarations** (extracted from source; the module docstring lists none)

`isCrossOrthogonalBrownian_subsingleton`, `IsPredictableL2ProcessOn`, `isPredictableL2ProcessOn_def`, `isPredictableL2ProcessOn_iff`, `IsPredictableL2ProcessOn.zero`, `IsPredictableL2ProcessOn.add`, `IsPredictableL2ProcessOn.smul`, `IsPredictableL2ProcessOn.neg`, `IsPredictableL2ProcessOn.sub`, `IsPredictableL2ProcessOn.mono`, `isPredictableL2ProcessOn_of_bounded`, `IsPredictableL2ProcessOn.mulVec_of_bounded`, `IsPredictableL2ProcessOn.stronglyMeasurable_eval`, `timeShiftZero`, `timeShiftZero_def`, `timeShiftZero_apply`, `timeShiftZero_of_le`, `timeShiftZero_of_lt`, `timeShiftZero_zero`, `setIntegral_timeShiftZero`, `integral_setIntegral_norm_sq_timeShiftZero`, `IsPredictableL2ProcessOn.timeShiftZero`, `IsLinearItoProcessOn`, `isLinearItoProcessOn_def`, `isLinearItoProcessOn_iff`, `linearItoVariation`, `linearItoVariation_def`, `IsLinearItoProcessOn.isMultiItoProcess_min`, `IsLinearItoProcessOn.zero_ae_eq`, `IsLinearItoProcessOn.ae_eqOn_Icc_of_isLinearItoProcessOn`, `IsLinearItoProcessOn.ae_eq_of_isLinearItoProcessOn`

**Sources**: [Fleming & Soner 2006](https://doi.org/10.1007/0-387-31071-1), *Controlled Markov Processes and Viscosity Solutions*; [Øksendal 2003](https://doi.org/10.1007/978-3-642-14394-6), *Stochastic Differential Equations*; [Bismut 1976](https://doi.org/10.1137/0314028), *Linear Quadratic Optimal Stochastic Control with Random Coefficients*; [Artstein 1982](https://doi.org/10.1109/tac.1982.1103023), *Linear systems with delayed controls: A reduction*


### Two-Point Flow, Expectation Formula, Superposition, and Closed-Loop Linear Itô SDEs

`PaperLib.Probability.StochasticControl.LinearSDEFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticControl/LinearSDEFlow.lean) · 10 public theorems · 1 definitions · 786 lines

This module develops the flow, first-moment, superposition, and state-feedback invariance properties of finite-horizon linear Itô stochastic differential equations under standard Lean axioms:

1. **Two-point flow and Duhamel representation**: `ProbabilityTheory.IsLinearItoProcessOn.ae_eq_detWienerIntegralIoc` and `ProbabilityTheory.IsLinearItoProcessOn.two_point_ae_eq`, expressing `X t₁` almost surely in terms of `X t₀`, the Carathéodory fundamental matrix `Matrix.fundamentalMatrix`, and `ProbabilityTheory.detWienerIntegralIoc` on `(t₀, t₁]`.
2. **Expectation variation-of-constants formula**: `ProbabilityTheory.IsLinearItoProcessOn.integral_eq_variationOfConstants` and `ProbabilityTheory.IsLinearItoProcessOn.integral_eq_zero_of_zero`, computing `∫ ω, X t ω ∂P` via the deterministic Duhamel formula for `∫ ω, X₀ ω ∂P` and `∫ ω, f s ω ∂P`.
3. **Linear superposition and scaling**: `ProbabilityTheory.IsLinearItoProcessOn.smul`, `ProbabilityTheory.IsLinearItoProcessOn.neg`, `ProbabilityTheory.IsLinearItoProcessOn.add`, and `ProbabilityTheory.IsLinearItoProcessOn.sub`.
4. **Closed-loop state-feedback invariance**: `ProbabilityTheory.isLinearItoProcessOn_closedLoop_iff` and `ProbabilityTheory.IsLinearItoProcessOn.closedLoop`, moving linear state feedback `B * K * X` between the forcing and the Carathéodory drift generator.

**Public declarations** (extracted from source; the module docstring lists none)

`IsLinearItoProcessOn.two_point_ae_eq`, `IsLinearItoProcessOn.ae_eq_detWienerIntegralIoc`, `IsLinearItoProcessOn.integral_eq_variationOfConstants`, `IsLinearItoProcessOn.integral_eq_zero_of_zero`, `IsLinearItoProcessOn.smul`, `IsLinearItoProcessOn.neg`, `IsLinearItoProcessOn.add`, `IsLinearItoProcessOn.sub`, `isLinearItoProcessOn_closedLoop_iff`, `IsLinearItoProcessOn.closedLoop`

**Sources**: [Fleming & Soner 2006](https://doi.org/10.1007/0-387-31071-1), *Controlled Markov Processes and Viscosity Solutions*; [Øksendal 2003](https://doi.org/10.1007/978-3-642-14394-6), *Stochastic Differential Equations*; [Bismut 1976](https://doi.org/10.1137/0314028), *Linear Quadratic Optimal Stochastic Control with Random Coefficients*; [Wonham 1968](https://doi.org/10.1137/0306044), *On a Matrix Riccati Equation of Stochastic Control*


### Stochastic Variation of Constants and Linear Itô SDE Existence

`PaperLib.Probability.StochasticControl.LinearSDEVariation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticControl/LinearSDEVariation.lean) · 3 public theorems · 6 definitions · 1,479 lines

This module establishes the finite-horizon existence and variation-of-constants identification for linear Itô stochastic differential equations with Carathéodory matrix drift under standard Lean axioms:

1. **Stochastic Duhamel existence**: `ProbabilityTheory.isLinearItoProcessOn_linearItoVariation`, proving via Carathéodory variation of constants and weighted stochastic Fubini (`weighted_stochastic_fubini_Ioc_ae_eq`) that `ProbabilityTheory.linearItoVariation` solves `IsLinearItoProcessOn`.
2. **Pathwise and fixed-time identification**: `ProbabilityTheory.IsLinearItoProcessOn.ae_eqOn_Icc_linearItoVariation` and `ProbabilityTheory.IsLinearItoProcessOn.ae_eq_linearItoVariation`, identifying every solution to `IsLinearItoProcessOn` with `linearItoVariation` almost surely on `[0, T]`.

**Public declarations** (extracted from source; the module docstring lists none)

`isLinearItoProcessOn_linearItoVariation`, `IsLinearItoProcessOn.ae_eqOn_Icc_linearItoVariation`, `IsLinearItoProcessOn.ae_eq_linearItoVariation`

**Sources**: [Fleming & Soner 2006](https://doi.org/10.1007/0-387-31071-1), *Controlled Markov Processes and Viscosity Solutions*; [Øksendal 2003](https://doi.org/10.1007/978-3-642-14394-6), *Stochastic Differential Equations*; [Bismut 1976](https://doi.org/10.1137/0314028), *Linear Quadratic Optimal Stochastic Control with Random Coefficients*; [Wonham 1968](https://doi.org/10.1137/0306044), *On a Matrix Riccati Equation of Stochastic Control*


### Process Covariance, Itô Orthogonality, and Open-Loop Covariance Steering

`PaperLib.Probability.StochasticControl.ProcCovariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticControl/ProcCovariance.lean) · 15 public theorems · 1 definitions · 1,320 lines

This module builds directly on `ProbabilityTheory.vecMean`, `ProbabilityTheory.vecCov`, `ProbabilityTheory.IsVecUncorrelated`, `ProbabilityTheory.detWienerIntegralIoc`, `ProbabilityTheory.IsLinearItoProcessOn`, and `Matrix.caratheodorySteeringControl` to develop second-order covariance calculus for deterministic-kernel multidimensional Wiener–Itô integrals and exact finite-horizon open-loop covariance steering for linear Itô SDEs under standard Lean axioms:

1. **Vector moment congruence and orthogonal additivity helpers**: `ProbabilityTheory.vecMean_congr_ae`, `ProbabilityTheory.vecCov_congr_ae`, `ProbabilityTheory.isVecUncorrelated_of_integral_mul_eq_zero`, `ProbabilityTheory.isVecUncorrelated_of_integral_mul_eq_zero_left`, `ProbabilityTheory.vecCov_add_of_integral_mul_eq_zero`, and `ProbabilityTheory.vecCov_add_of_integral_mul_eq_zero_left`.
2. **Itô orthogonality, covariance matrix, and quadratic expectations of `detWienerIntegralIoc`**: `ProbabilityTheory.integral_mul_detWienerIntegralIoc_eq_zero`, `ProbabilityTheory.isVecUncorrelated_detWienerIntegralIoc_of_stronglyMeasurable`, `ProbabilityTheory.integral_detWienerIntegralIoc_mul_detWienerIntegralIoc`, `ProbabilityTheory.vecCov_detWienerIntegralIoc`, `ProbabilityTheory.vecCov_add_detWienerIntegralIoc`, and `ProbabilityTheory.integral_quadForm_add_detWienerIntegralIoc`.
3. **Non-delayed finite-horizon open-loop covariance steering**: `ProbabilityTheory.exists_isLinearItoProcessOn_vecCov_eq_of_init`, `ProbabilityTheory.exists_isLinearItoProcessOn_vecCov_eq`, and the concrete `Fin 2` non-vacuity witness `ProbabilityTheory.exists_linearItoProcessOn_vecCov_eq_fin_two`.

**Public declarations** (extracted from source; the module docstring lists none)

`vecMean_congr_ae`, `vecCov_congr_ae`, `isVecUncorrelated_of_integral_mul_eq_zero`, `isVecUncorrelated_of_integral_mul_eq_zero_left`, `vecCov_add_of_integral_mul_eq_zero`, `vecCov_add_of_integral_mul_eq_zero_left`, `integral_mul_detWienerIntegralIoc_eq_zero`, `isVecUncorrelated_detWienerIntegralIoc_of_stronglyMeasurable`, `integral_detWienerIntegralIoc_mul_detWienerIntegralIoc`, `vecCov_detWienerIntegralIoc`, `vecCov_add_detWienerIntegralIoc`, `integral_quadForm_add_detWienerIntegralIoc`, `exists_isLinearItoProcessOn_vecCov_eq_of_init`, `exists_isLinearItoProcessOn_vecCov_eq`, `exists_linearItoProcessOn_vecCov_eq_fin_two`

**Sources**: [Fleming & Soner 2006](https://doi.org/10.1007/0-387-31071-1), *Controlled Markov Processes and Viscosity Solutions*; [Øksendal 2003](https://doi.org/10.1007/978-3-642-14394-6), *Stochastic Differential Equations*; [Chen, Georgiou & Pavon 2015](https://doi.org/10.1109/tac.2015.2457791), *Optimal Steering of a Linear Stochastic System to a Final Probability Distribution, Part II*; [Wonham 1968](https://doi.org/10.1137/0306044), *On a Matrix Riccati Equation of Stochastic Control*


### Carathéodory Backward Matrix Riccati Equations

`PaperLib.Probability.StochasticControl.RiccatiODE` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticControl/RiccatiODE.lean) · 9 public theorems · 11 definitions · 1,465 lines

Flags: 1 formalization caveat

This module develops global existence, positive semidefiniteness, uniqueness, and almost-everywhere congruence for the finite-horizon Carathéodory backward matrix differential Riccati equation on $[0, T]$ under standard Lean axioms:

1. **Carathéodory backward Riccati solution (`Matrix.backwardRiccati`)**: solves $P(t) = G + \int_t^T (A(s)^\top P(s) + P(s) A(s) + Q(s) - P(s) B(s) R(s)^{-1} B(s)^\top P(s))\,ds$ on $[0, T]$ under measurable, essentially bounded $A, B, Q$, symmetric positive semidefinite $Q, G$, and uniformly coercive symmetric $R(s)$, via the Joseph-stabilized \emph{a priori} linear majorant bound and weighted Bielecki Picard contraction on radially truncated symmetric matrices.
2. **Structural properties and uniqueness**: `Matrix.backwardRiccati_terminal`, `Matrix.continuous_backwardRiccati`, `Matrix.continuousOn_backwardRiccati`, `Matrix.isSymm_backwardRiccati`, `Matrix.posSemidef_backwardRiccati`, `Matrix.backwardRiccati_eq_integral`, `Matrix.eq_backwardRiccati_of_eq_integral`, `Matrix.backwardRiccati_congr_Icc`, and `Matrix.backwardRiccati_zero`.

**Public declarations** (extracted from source; the module docstring lists none)

`backwardRiccati`, `backwardRiccati_terminal`, `continuous_backwardRiccati`, `continuousOn_backwardRiccati`, `isSymm_backwardRiccati`, `posSemidef_backwardRiccati`, `backwardRiccati_eq_integral`, `eq_backwardRiccati_of_eq_integral`, `backwardRiccati_congr_Icc`, `backwardRiccati_zero`

**Sources**: [Fleming & Soner 2006](https://doi.org/10.1007/0-387-31071-1), *Controlled Markov Processes and Viscosity Solutions*; [Ma & Yong 2007](https://doi.org/10.1007/978-3-540-48831-6), *Forward-Backward Stochastic Differential Equations and their Applications*; [Wonham 1968](https://doi.org/10.1137/0306044), *On a Matrix Riccati Equation of Stochastic Control*; [Bismut 1976](https://doi.org/10.1137/0314028), *Linear Quadratic Optimal Stochastic Control with Random Coefficients*


### Finite-Horizon Stochastic Linear-Quadratic Optimal Control and Normal Exponential Contraction

`PaperLib.Probability.StochasticControl.StochasticLQ` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticControl/StochasticLQ.lean) · 6 public theorems · 1 definitions · 1,387 lines

Flags: 1 formalization caveat

This module establishes the finite-horizon stochastic linear-quadratic (LQ) completion-of-squares identity and optimal feedback synthesis for linear Itô stochastic differential equations driven by cross-orthogonal Brownian motions, together with the spectral contraction bound for normal real matrices, under standard Lean axioms:

1. **Normal-matrix exponential contraction (`Matrix`)**:
- `Matrix.l2_opNorm_exp_smul_le_of_normal`: if `H : Matrix n n ℝ` is normal (`H * Hᵀ = Hᵀ * H`) and every eigenvalue `μ ∈ spectrum ℂ (H.map Complex.ofRealHom)` satisfies `μ.re ≤ -k`, then `‖NormedSpace.exp (t • H)‖ ≤ Real.exp (-k * t)` for all `t ≥ 0`.
2. **Finite-horizon stochastic LQ optimality (`ProbabilityTheory`)**:
- `ProbabilityTheory.stochasticLQCost` and `ProbabilityTheory.stochasticLQCost_def`: expected quadratic running and terminal cost functional on `[0, T]`.
- `ProbabilityTheory.stochasticLQ_completion_of_squares`: exact completion-of-squares identity in terms of `Matrix.backwardRiccati` and feedback gain `K_ric s = (R s)⁻¹ * (B s)ᵀ * P s`.
- `ProbabilityTheory.le_stochasticLQCost`: universal lower bound on all admissible controls.
- `ProbabilityTheory.isLinearItoProcessOn_lqOptimal` and `ProbabilityTheory.stochasticLQCost_lqOptimal_le`: closed-loop admissibility via `ProbabilityTheory.linearItoVariation` and global optimality of the Riccati feedback law `U_opt s ω = - (K_ric (s : ℝ) *ᵥ X_opt s ω)`.

**Public declarations** (extracted from source; the module docstring lists none)

`l2_opNorm_exp_smul_le_of_normal`, `stochasticLQCost`, `stochasticLQCost_def`, `stochasticLQ_completion_of_squares`, `le_stochasticLQCost`, `isLinearItoProcessOn_lqOptimal`, `stochasticLQCost_lqOptimal_le`

**Sources**: [Fleming & Soner 2006](https://doi.org/10.1007/0-387-31071-1), *Controlled Markov Processes and Viscosity Solutions*; [Øksendal 2003](https://doi.org/10.1007/978-3-642-14394-6), *Stochastic Differential Equations*; [Wonham 1968](https://doi.org/10.1137/0306044), *On a Matrix Riccati Equation of Stochastic Control*; [Bismut 1976](https://doi.org/10.1137/0314028), *Linear Quadratic Optimal Stochastic Control with Random Coefficients*


