# Rational Stability

Area `PaperLib.NumericalAnalysis.RationalStability` of DeepMind's PaperLib: 1 modules, 72 public theorems, 10 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 72 | Rational Stability Functions and Second-Order $L_0$-Stable Propagators |

### Rational Stability Functions and Second-Order $L_0$-Stable Propagators

`PaperLib.NumericalAnalysis.RationalStability.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/RationalStability/Basic.lean) · 72 public theorems · 10 definitions · 935 lines

Reusable real-axis stability and order-of-accuracy theory for rational amplification functions of linear ordinary differential equation time-stepping schemes $\dot{x} = A x$:

1. Real-axis $A_0$-stability (`IsA0Stable`), $L_0$-stability (`IsL0Stable`), their link to complex $A$-stability (`Dahlquist.IsAStableAmplification`), and asymptotic order of approximation to the exponential (`HasExpOrder`, with general order-1 and order-2 criteria).
2. The one-parameter $\theta$-method / Padé rational amplification family `thetaAmplification`, special cases ($a = 0$ explicit Euler, $a = 1$ implicit Euler, $a = 1/2$ Crank–Nicolson with oscillation witness), and complete $A_0$- and $L_0$-stability parameter classifications.
3. The Twizell–Gumel–Arigu (1996) second-order $L_0$-stable (SOL0S) rational family `twizellAmplification`: discriminant `twizellDiscriminant`, factored poles `twizellR1` / `twizellR2`, Vieta identities, second-order accuracy, unconditional $A_0$- and $L_0$-stability on $(1/2, 2 - \sqrt{2}]$, and parameter-regime sharpness witnesses.
4. Matrix-valued rational propagators `matrixThetaPropagator` and `matrixTwizellPropagator` (diagonal action, similarity invariance, eigenvector action) alongside the exact matrix exponential ODE derivative and semigroup law (`hasDerivAt_exp_smul_mulVec`, `exp_add_smul_mulVec`).

**Main declarations**

- `NumericalAnalysis.IsA0Stable`, `NumericalAnalysis.IsL0Stable`, `NumericalAnalysis.IsL0Stable.isA0Stable`, `NumericalAnalysis.IsL0Stable.tendsto_atBot_zero`, `NumericalAnalysis.isA0Stable_of_isAStableAmplification`.
- `NumericalAnalysis.HasExpOrder`, `NumericalAnalysis.hasExpOrder_one_iff`, `NumericalAnalysis.hasExpOrder_two_iff`.
- `NumericalAnalysis.thetaAmplification`, `NumericalAnalysis.thetaAmplification_zero`, `NumericalAnalysis.thetaAmplification_one`, `NumericalAnalysis.thetaAmplification_half`, `NumericalAnalysis.thetaAmplification_zero_hasExpOrder_one`, `NumericalAnalysis.not_thetaAmplification_zero_hasExpOrder_two`, `NumericalAnalysis.not_isA0Stable_thetaAmplification_zero`, `NumericalAnalysis.not_isL0Stable_thetaAmplification_zero`, `NumericalAnalysis.thetaAmplification_one_hasExpOrder_one`, `NumericalAnalysis.not_thetaAmplification_one_hasExpOrder_two`, `NumericalAnalysis.isA0Stable_thetaAmplification_one`, `NumericalAnalysis.isL0Stable_thetaAmplification_one`, `NumericalAnalysis.thetaAmplification_one_pos`, `NumericalAnalysis.thetaAmplification_half_hasExpOrder_two`, `NumericalAnalysis.isA0Stable_thetaAmplification_half`, `NumericalAnalysis.not_isL0Stable_thetaAmplification_half`, `NumericalAnalysis.thetaAmplification_half_neg`, `NumericalAnalysis.tendsto_thetaAmplification_atBot`, `NumericalAnalysis.isA0Stable_thetaAmplification_iff`, `NumericalAnalysis.isL0Stable_thetaAmplification_iff`.
- `NumericalAnalysis.twizellDiscriminant`, `NumericalAnalysis.twizellR1`, `NumericalAnalysis.twizellR2`, `NumericalAnalysis.twizellR1_add_twizellR2`, `NumericalAnalysis.twizellR1_mul_twizellR2`, `NumericalAnalysis.one_sub_twizellR1_mul_one_sub_twizellR2`, `NumericalAnalysis.twizellDiscriminant_nonneg`, `NumericalAnalysis.twizellDiscriminant_pos`, `NumericalAnalysis.twizellR1_pos`, `NumericalAnalysis.twizellR2_pos`, `NumericalAnalysis.twizellR1_lt_twizellR2`, `NumericalAnalysis.twizell_param_eps`, `NumericalAnalysis.twizellDiscriminant_boundary`, `NumericalAnalysis.twizellR1_boundary`, `NumericalAnalysis.twizellR2_boundary`, `NumericalAnalysis.twizellAmplification`, `NumericalAnalysis.twizellAmplification_eq_poly_div`, `NumericalAnalysis.twizellAmplification_hasExpOrder_two`, `NumericalAnalysis.twizellAmplification_denom_pos`, `NumericalAnalysis.twizellAmplification_isA0Stable`, `NumericalAnalysis.twizellAmplification_tendsto_atBot_zero`, `NumericalAnalysis.twizellAmplification_isL0Stable`, `NumericalAnalysis.twizellR1_neg_of_lt_half`, `NumericalAnalysis.twizellR1_real_pole`, `NumericalAnalysis.twizellDiscriminant_neg`.
- `NumericalAnalysis.matrixThetaPropagator`, `NumericalAnalysis.matrixTwizellPropagator`, `NumericalAnalysis.matrixThetaPropagator_diagonal`, `NumericalAnalysis.matrixTwizellPropagator_diagonal`, `NumericalAnalysis.matrixThetaPropagator_conj`, `NumericalAnalysis.matrixTwizellPropagator_conj`, `NumericalAnalysis.matrixThetaPropagator_mulVec_eigen`, `NumericalAnalysis.matrixTwizellPropagator_mulVec_eigen`, `NumericalAnalysis.hasDerivAt_exp_smul_mulVec`, `NumericalAnalysis.exp_add_smul_mulVec`.

**Literature-linked results**

- *theorem, exact match* — Implication from L_0- to A_0-stability, damping at -infinity, second-order exponential accuracy criterion, and eigenvector action of the Twizell-Gumel-Arigu propagator. (4 declarations; Hairer & Wanner 1996; Twizell, Gumel & Arigu 1996)

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*; [Twizell, Gumel & Arigu 1996](https://doi.org/10.1007/bf02127712), *Second-order, L_0-stable methods for the heat equation with time-dependent boundary conditions*


