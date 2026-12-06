# Time Integration — TwoStageSplitting – YoshidaSplitting

Area `PaperLib.NumericalAnalysis.TimeIntegration` of DeepMind's PaperLib: 254 modules, 12,209 public theorems, 2,107 definitions. This file is part 4 of 4 (12 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `TwoStageSplitting/Basic` | 90 | Two-Stage Symmetric Splitting Integrators, Stability Intervals, and BCSS Bound |
| `TwoStageSplitting/Constrained` | 84 | Constrained Two-Stage Symplectic Splitting Integrators (Generalized RATTLE) |
| `TwoStageSplitting/Expectation` | 15 | Harmonic Energy-Error Expectation and HMC Acceptance Rate for Symplectic Maps |
| `VariableStep` | 47 | Variable-Step Non-Autonomous Time Integration and WRMS Norms |
| `VariableStepBDF/Basic` | 44 | Variable-Step $\mathrm{BDF}2$ Weights, Truncation Bounds, and Zero-Stability Threshold |
| `VariableStepBDF/Convergence` | 20 | Variable-Step $\mathrm{BDF}2$ Lyapunov Propagation and Global ODE Convergence |
| `VariationalIntegrator` | 79 | Discrete Variational Integrators and Planar Implicit Symplectic Pairs |
| `VolumePreserving` | 145 | Volume-Preserving Integrators, Special Symplectic Tableaus, and Divergence-Free Classes |
| `WMethods` | 58 | Transformed Rosenbrock–W Methods, Order Conditions, and Stability Equivalence |
| `WSGD` | 61 | Grünwald–Letnikov Weights and Weighted Shifted Grünwald Difference Quadrature |
| `WeaklySingularGronwall` | 11 | Dixon–McKee Weakly Singular Discrete Volterra–Grönwall Inequalities |
| `YoshidaSplitting` | 32 | Three-Operator Trotter, Strang, and Yoshida Splitting in Banach and C*-Algebras |

### Two-Stage Symmetric Splitting Integrators, Stability Intervals, and BCSS Bound

`PaperLib.NumericalAnalysis.TimeIntegration.TwoStageSplitting.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/TwoStageSplitting/Basic.lean) · 90 public theorems · 14 definitions · 1,277 lines

Flags: 1 formalization caveat

Foundational theory of the one-parameter family of two-stage palindromic splitting integrators $\psi_h(b) = \varphi_{b h}^B \circ \varphi_{h / 2}^A \circ \varphi_{(1 - 2 b) h}^B \circ \varphi_{h / 2}^A \circ \varphi_{b h}^B$ on separable Hamiltonian and oscillatory systems (McLachlan 1995; Blanes–Casas–Sanz-Serna 2014):

1. **Stage weights, half-step factorization, and FSAL force reuse**: `NumericalAnalysis.twoStageWeights`, `NumericalAnalysis.twoStageHalf1Weights`, `NumericalAnalysis.twoStageHalf2Weights`, consistency, palindromic time-reversibility, symplecticity via `SeparableSplitting`, exact $b = 1 / 4$ equivalence to two velocity-Verlet substeps of size $h / 2$, and `NumericalAnalysis.twoStageFusedWeights` proving that $I \ge 1$ steps require only $2 I + 1$ kick evaluations (First Same As Last).
2. **Standard harmonic oscillator propagator and sharp stability intervals**: `NumericalAnalysis.twoStageOscillatorMatrix`, closed-form entries $(A_h, B_h, -C_h)$, unit determinant, time-reversal conjugation, exact $I$-step trigonometric power formula, stability limit `NumericalAnalysis.twoStageStabilityLimit` uniquely maximized at $b = 1 / 4$ with length $4$, uniform orbit boundedness on $(0, \mathrm{stab}(b))$, period-$2$ removable resonance $M = -I_2$ at $(2\sqrt{2}, 1/4)$, and Jordan-block / exponential instability at and beyond the stability threshold.
3. **BCSS energy-error bound $\rho(h, b)$ and separation witnesses**: `NumericalAnalysis.bcssRhoReal`, `NumericalAnalysis.bcssRhoRaw`, and `NumericalAnalysis.bcssRho` (resolving the removable singularity at $(2\sqrt{2}, 1/4)$), nonnegativity, strict monotonicity and continuity on the stable regime, blowup at and beyond `twoStageStabilityLimit`, and concrete instability separation witnesses.

**Main declarations**

- `NumericalAnalysis.twoStageWeights`, `NumericalAnalysis.twoStageHalf1Weights`, `NumericalAnalysis.twoStageHalf2Weights`, `NumericalAnalysis.twoStageFusedWeights`, `NumericalAnalysis.isConsistentWeights_twoStageWeights`, `NumericalAnalysis.isTimeSymmetricWeights_twoStageWeights`, `NumericalAnalysis.splittingStep_twoStageWeights_neg_self`, `NumericalAnalysis.isSymplecticFDerivAt_twoStageWeights`, `NumericalAnalysis.splittingStep_twoStageWeights_eq_half_comp`, `NumericalAnalysis.splittingStep_twoStageWeights_quarter`, `NumericalAnalysis.kickCount_twoStageFusedWeights`, `NumericalAnalysis.driftCount_twoStageFusedWeights`, `NumericalAnalysis.splittingStep_twoStageFusedWeights`.
- `NumericalAnalysis.twoStageOscA`, `NumericalAnalysis.twoStageOscB`, `NumericalAnalysis.twoStageOscC`, `NumericalAnalysis.twoStageStabilityDenom`, `NumericalAnalysis.twoStageOscillatorMatrix`, `NumericalAnalysis.twoStageOscillatorStep`, `NumericalAnalysis.twoStageOscillatorStep_eq_splittingStep`, `NumericalAnalysis.det_twoStageOscillatorMatrix`, `NumericalAnalysis.twoStageOscillatorMatrix_pow_of_abs_lt_one`, `NumericalAnalysis.twoStageOscillatorMatrix_pow_bounded`, `NumericalAnalysis.twoStageOscillatorMatrix_unbounded_of_neg`, `NumericalAnalysis.twoStageOscillatorMatrix_unbounded_of_eq_zero`, `NumericalAnalysis.twoStageStabilityLimit`, `NumericalAnalysis.twoStageStabilityLimit_le_four`, `NumericalAnalysis.twoStageOscillatorMatrix_quarter_pow_bounded`, `NumericalAnalysis.twoStageOscillatorMatrix_quarter_four_unbounded`, `NumericalAnalysis.twoStageOscillatorMatrix_pow_bounded_of_lt_limit`, `NumericalAnalysis.twoStageOscillatorMatrix_stabilityLimit_unbounded`.
- `NumericalAnalysis.bcssRhoReal`, `NumericalAnalysis.bcssRhoRaw`, `NumericalAnalysis.bcssRho`, `NumericalAnalysis.bcssRho_eq_bcssRhoRaw_of_pos`, `NumericalAnalysis.div_two_mul_eq_bcssRhoReal`, `NumericalAnalysis.bcssRho_quarter_two_sqrt_two`, `NumericalAnalysis.bcssRho_eq_top_at_stabilityLimit`, `NumericalAnalysis.exists_lt_bcssRho_eq_top_of_gt_limit`, `NumericalAnalysis.strictMonoOn_bcssRhoReal_quarter`, `NumericalAnalysis.continuousOn_bcssRhoReal_quarter`, `NumericalAnalysis.continuousOn_bcssRhoReal_Ico_limit`, `NumericalAnalysis.continuousOn_bcssRhoReal_of_lt`, `NumericalAnalysis.exists_twoStage_stability_separation_witness`.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Leimkuhler & Reich 2005](https://doi.org/10.1017/cbo9780511614118), *Simulating Hamiltonian Dynamics*; [McLachlan 1995](https://doi.org/10.1137/0916010), *On the Numerical Integration of Ordinary Differential Equations by Symmetric Composition Methods*; [Blanes, Casas & Sanz-Serna 2014](https://doi.org/10.1137/130932740), *Numerical Integrators for the Hybrid Monte Carlo Method*; [McLachlan & Quispel 2002](https://doi.org/10.1017/s0962492902000053), *Splitting methods*


### Constrained Two-Stage Symplectic Splitting Integrators (Generalized RATTLE)

`PaperLib.NumericalAnalysis.TimeIntegration.TwoStageSplitting.Constrained` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/TwoStageSplitting/Constrained.lean) · 84 public theorems · 19 definitions · 1,434 lines

Extension of symmetric two-stage splitting integrators to holonomically constrained Hamiltonian systems $\dot q = M^{-1} p$, $\dot p = -\nabla V(q) + g'(q)^\top \lambda$, $g(q) = 0$, $g'(q) M^{-1} p = 0$ via generalized RATTLE half-steps (Leimkuhler–Skeel 1994; Fernández-Pendás–Akhmatskaya–Sanz-Serna 2016):

1. **Constrained manifold and generalized RATTLE steps**: `NumericalAnalysis.IsConstrainedPosition`, `NumericalAnalysis.IsConstrainedVelocity`, `NumericalAnalysis.IsConstrainedState`, `NumericalAnalysis.IsConstrainedTangent`, `NumericalAnalysis.IsGeneralizedRattleStep`, `NumericalAnalysis.IsStandardRattleStep`, `NumericalAnalysis.IsConstrainedTwoStageHalf1Step`, `NumericalAnalysis.IsConstrainedTwoStageHalf2Step`, `NumericalAnalysis.IsConstrainedTwoStageStep`, with `_def`/`_iff` APIs and unscaled multiplier bridges.
2. **Canonical symplectic form and Hessian symmetry**: `NumericalAnalysis.canonicalSymplecticForm`, relation to `SeparableSplitting.pairingSymplecticForm`, `NumericalAnalysis.IsConstrainedSymplecticAt`, composition and iteration laws, and `NumericalAnalysis.hasSymmetricFDerivAt_adjoint_fderiv`.
3. **Leimkuhler–Skeel symplecticity theorem**: `NumericalAnalysis.isGeneralizedRattleUpdate_symplectic`, `NumericalAnalysis.isGeneralizedRattleStep_symplectic`, `NumericalAnalysis.isConstrainedTwoStageHalf1Step_symplectic`, `NumericalAnalysis.isConstrainedTwoStageHalf2Step_symplectic`, and `NumericalAnalysis.isConstrainedTwoStageStep_symplectic`.
4. **Algebraic and geometric properties**: exact time-reversibility under $h \mapsto -h$ and $p \mapsto -p$, $b = 1 / 4$ specialization to standard RATTLE of step $h / 2$, unconstrained ($g = 0$) reduction to `SeparableSplitting.splittingStep`, and velocity-projection multiplier uniqueness.
5. **Concrete non-degenerate intended-domain witness and sharpness**: circular pendulum $g(q) = (\|q\|^2 - L^2)/2$ on `EuclideanSpace ℝ (Fin 2)` with an explicit differentiable local branch, nonzero Lagrange multipliers, non-degenerate symplectic tangent basis verification, and asymmetric-mass non-symplecticity witness.

**Main declarations**

- `NumericalAnalysis.IsConstrainedPosition`, `NumericalAnalysis.IsConstrainedVelocity`, `NumericalAnalysis.IsConstrainedState`, `NumericalAnalysis.IsConstrainedTangent`, `NumericalAnalysis.IsGeneralizedRattleStep`, `NumericalAnalysis.IsStandardRattleStep`, `NumericalAnalysis.IsConstrainedTwoStageHalf1Step`, `NumericalAnalysis.IsConstrainedTwoStageHalf2Step`, `NumericalAnalysis.IsConstrainedTwoStageStep`.
- `NumericalAnalysis.canonicalSymplecticForm`, `NumericalAnalysis.IsConstrainedSymplecticAt`, `NumericalAnalysis.hasSymmetricFDerivAt_adjoint_fderiv`, `NumericalAnalysis.isGeneralizedRattleUpdate_symplectic`, `NumericalAnalysis.isGeneralizedRattleStep_symplectic`, `NumericalAnalysis.isConstrainedTwoStageStep_symplectic`.
- `NumericalAnalysis.IsConstrainedTwoStageStep.reverse_neg`, `NumericalAnalysis.IsConstrainedTwoStageStep.reverse_velFlip`, `NumericalAnalysis.isConstrainedTwoStageStep_quarter_iff`, `NumericalAnalysis.isConstrainedTwoStageStep_zero_constraint_iff`, `NumericalAnalysis.IsConstrainedVelocity.existsUnique_multiplier_of_bijective`, `NumericalAnalysis.IsConstrainedVelocity.scalar_multiplier_iff`.
- `NumericalAnalysis.sphereConstraint`, `NumericalAnalysis.pendulumBranch`, `NumericalAnalysis.pendulumBranch_isConstrainedSymplecticAt`, `NumericalAnalysis.pendulum_twoStageStep_witness`, `NumericalAnalysis.not_isConstrainedSymplecticAt_asymmetricMass`.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Leimkuhler & Reich 2005](https://doi.org/10.1017/cbo9780511614118), *Simulating Hamiltonian Dynamics*; [Andersen 1983](https://doi.org/10.1016/0021-9991(83)90014-1), *Rattle: A velocity version of the shake algorithm for molecular dynamics calculations*; [Leimkuhler & Skeel 1994](https://doi.org/10.1006/jcph.1994.1085), *Symplectic Numerical Integrators in Constrained Hamiltonian Systems*; [Fernández-Pendás, Akhmatskaya & Sanz-Serna 2016](https://doi.org/10.1016/j.jcp.2016.09.035), *Adaptive multi-stage integrators for optimal energy conservation in molecular simulations*


### Harmonic Energy-Error Expectation and HMC Acceptance Rate for Symplectic Maps

`PaperLib.NumericalAnalysis.TimeIntegration.TwoStageSplitting.Expectation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/TwoStageSplitting/Expectation.lean) · 15 public theorems · 2 definitions · 1,020 lines

Exact expected harmonic-oscillator energy error and closed-form Hybrid Monte Carlo (HMC) Metropolis acceptance probability for $2 \times 2$ symplectic maps and two-stage symmetric splitting integrators (Blanes–Casas–Sanz-Serna 2014):

- `NumericalAnalysis.harmonicEnergyError`, `NumericalAnalysis.integral_harmonicEnergyError_eq_trace`, `NumericalAnalysis.integrable_prod_gaussianReal_moments`, the exact $I$-step identity `NumericalAnalysis.integral_harmonicEnergyError_twoStage_eq` ($\mathbb{E}[\Delta] = \sin^2(I \theta)\,\rho(h, b)$), the BCSS inequality $0 \le \mathbb{E}[\Delta] \le \rho(h, b)$ (`NumericalAnalysis.integral_harmonicEnergyError_twoStage_le`), exact energy conservation at the period-$2$ resonance `(2 * √2, 1/4)` (`NumericalAnalysis.harmonicEnergyError_quarter_two_sqrt_two`), and multidimensional normal-mode superposition (`NumericalAnalysis.sum_integral_harmonicEnergyError_le`).
2. **Closed-form HMC Metropolis acceptance probability**: `NumericalAnalysis.hmcAcceptanceFactor`, strict anti-monotonicity `NumericalAnalysis.strictAntiOn_hmcAcceptanceFactor`, the exact Gaussian acceptance identity `NumericalAnalysis.integral_hmcAccept_symplectic_eq` ($\mathbb{E}[\min(1, e^{-\Delta})] = \frac{4}{\pi}\arctan(\sqrt{1 + s/2} - \sqrt{s/2})$ for $M \in \mathrm{SL}_2(\mathbb{R})$ with $s = \mathbb{E}[\Delta]$), and its two-stage specialization `NumericalAnalysis.integral_hmcAccept_twoStage_eq` with lower bound `NumericalAnalysis.hmcAcceptanceFactor_bcssRhoReal_le_integral_hmcAccept_twoStage`.

**Main declarations**

- `NumericalAnalysis.harmonicEnergyError`, `NumericalAnalysis.harmonicEnergyError_def`, `NumericalAnalysis.harmonicEnergyError_one`, `NumericalAnalysis.harmonicEnergyError_expand`, `NumericalAnalysis.integral_harmonicEnergyError_eq_trace`, `NumericalAnalysis.integrable_prod_gaussianReal_moments`, `NumericalAnalysis.integral_harmonicEnergyError_twoStage_eq`, `NumericalAnalysis.integral_harmonicEnergyError_twoStage_le`, `NumericalAnalysis.harmonicEnergyError_quarter_two_sqrt_two`, `NumericalAnalysis.sum_integral_harmonicEnergyError_le`.
- `NumericalAnalysis.hmcAcceptanceFactor`, `NumericalAnalysis.hmcAcceptanceFactor_def`, `NumericalAnalysis.hmcAcceptanceFactor_zero`, `NumericalAnalysis.strictAntiOn_hmcAcceptanceFactor`, `NumericalAnalysis.integral_hmcAccept_symplectic_eq`, `NumericalAnalysis.integral_hmcAccept_twoStage_eq`, `NumericalAnalysis.hmcAcceptanceFactor_bcssRhoReal_le_integral_hmcAccept_twoStage`.

**Sources**: [Leimkuhler & Reich 2005](https://doi.org/10.1017/cbo9780511614118), *Simulating Hamiltonian Dynamics*; [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Blanes, Casas & Sanz-Serna 2014](https://doi.org/10.1137/130932740), *Numerical Integrators for the Hybrid Monte Carlo Method*; [Predescu & Lippert 2012](https://doi.org/10.1080/00268976.2012.681311), *Computationally efficient molecular dynamics integrators with improved sampling accuracy*


### Variable-Step Non-Autonomous Time Integration and WRMS Norms

`PaperLib.NumericalAnalysis.TimeIntegration.VariableStep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/VariableStep.lean) · 47 public theorems · 5 definitions · 816 lines

This module develops variable-step non-autonomous one-step rollouts, discrete Grönwall global stability bounds over arbitrary non-uniform meshes, unconditional increment Lipschitz regularity for non-autonomous explicit Runge–Kutta schemes, and weighted root-mean-square (WRMS) norms with componentwise adaptive tolerance weights. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `NumericalAnalysis.nonautoVariableRollout`: variable-step non-autonomous one-step rollout `y_{m+1} = Φ (θ m) (θ (m + 1) - θ m) y_m` along a time mesh `θ : ℕ → ℝ`.
- `NumericalAnalysis.nonautoLocalError`: non-autonomous one-step local truncation error `Φ t₀ h (v t₀) - v (t₀ + h)` along a reference trajectory `v : ℝ → E`.
- `NumericalAnalysis.HasNonautoLipschitzIncrement`: non-autonomous increment Lipschitz regularity `‖(Φ t h u - u) - (Φ t h v - v)‖ ≤ h * Λ * ‖u - v‖` on `[t₀, tF]`.
- `NumericalAnalysis.wrmsNorm`: weighted root-mean-square (WRMS) norm `√(N⁻¹ * ∑ j, (x j / w j) ^ 2)` on `Fin N → ℝ`.
- `NumericalAnalysis.wrmsWeights`: standard adaptive ODE/DAE tolerance weights `w_j = reltol * |y_j| + abstol_j`.

**Main results**

- `NumericalAnalysis.nonautoVariableRollout_uniform_grid_succ`, `NumericalAnalysis.nonautoVariableRollout_const_grid`: uniform-grid and autonomous `iterate` specializations of `nonautoVariableRollout`.
- `NumericalAnalysis.HasNonautoLipschitzIncrement.norm_sub_le`, `NumericalAnalysis.HasNonautoLipschitzIncrement.mono_interval`: one-step Lipschitz continuity and interval monotonicity for increment-Lipschitz propagators.
- `NumericalAnalysis.norm_nonautoVariableRollout_sub_le_exp`, `NumericalAnalysis.norm_nonautoVariableRollout_sub_le_of_local_bound`, `NumericalAnalysis.norm_nonautoVariableRollout_sub_le_of_hasNonautoLipschitz`, `NumericalAnalysis.norm_nonautoVariableRollout_sub_le_of_hasNonautoLipschitz_of_zero_step`: variable-step discrete Grönwall global stability and uniform-horizon convergence bounds.
- `ButcherTableau.norm_explicitStagesNonauto_sub_le`, `ButcherTableau.norm_explicitStepNonauto_increment_sub_le`, `ButcherTableau.norm_explicitStepNonauto_sub_le`, `ButcherTableau.hasNonautoLipschitzIncrement_explicitStepNonauto`, `ButcherTableau.norm_nonautoVariableRollout_explicitStepNonauto_sub_le`: stage stability, increment Lipschitz regularity, and variable-step convergence for non-autonomous explicit Runge–Kutta methods.
- `ButcherTableau.forwardEulerTableau_explicitStepNonauto_eq`, `ButcherTableau.hasNonautoLipschitzIncrement_forwardEuler_explicitStepNonauto`, `ButcherTableau.heunTableau_explicitStepNonauto_eq`, `ButcherTableau.heunTableau_explicitStepNonauto_linear_apply`, `ButcherTableau.heunTableau_explicitStepNonauto_lipschitz_gt`: Forward Euler and Heun specializations and quadratic Lipschitz separation on scalar linear test ODEs.
- `NumericalAnalysis.wrmsNorm_nonneg`, `NumericalAnalysis.wrmsNorm_zero`, `NumericalAnalysis.wrmsNorm_smul`, `NumericalAnalysis.wrmsNorm_neg`, `NumericalAnalysis.wrmsNorm_eq_zero_iff`, `NumericalAnalysis.wrmsNorm_add_le`, `NumericalAnalysis.wrmsNorm_sub_le`, `NumericalAnalysis.abs_wrmsNorm_sub_wrmsNorm_le`, `NumericalAnalysis.wrmsNorm_le_of_forall_abs_div_le`, `NumericalAnalysis.abs_div_le_sqrt_mul_wrmsNorm`, `NumericalAnalysis.wrmsWeights_pos`, `NumericalAnalysis.wrmsNorm_wrmsWeights_le_one_of_le`: WRMS norm axioms, Cauchy–Schwarz triangle inequality, componentwise equivalence bounds, and adaptive tolerance-weight criteria.

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*


### Variable-Step $\mathrm{BDF}2$ Weights, Truncation Bounds, and Zero-Stability Threshold

`PaperLib.NumericalAnalysis.TimeIntegration.VariableStepBDF.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/VariableStepBDF/Basic.lean) · 44 public theorems · 7 definitions · 786 lines

Algebraic, polynomial-exactness, Taylor-truncation, and zero-stability foundations for variable-step two-step backward differentiation formulas ($\mathrm{vBDF}2$) on non-uniform temporal grids in normed vector spaces:

- **Step-ratio weights & operators**: `vBDF2Coeff0`, `vBDF2Coeff1`, `vBDF2Coeff2`, `vBDF2RatioFactor`, `vBDF2ZeroStabBound = 1 + √2`, linear extrapolation `vBDF2Extrap`, and three-level backward difference `vBDF2Diff`.
- **Moment identities & difference telescoping**: zero-sum property `vBDF2Coeff_sum_eq_zero`, affine exactness of `vBDF2Extrap`, quadratic polynomial exactness of `vBDF2Diff`, and normalized first-difference telescoping `vBDF2Coeff0_smul_diff_sub_ratio_eq`.
- **Completeness-free Taylor truncation bounds**: sharp $O(\Delta t^2)$ extrapolation bound `norm_vBDF2Extrap_sub_le` and sharp $O(\Delta t^3)$ Peano-antiderivative truncation bound `norm_vBDF2_truncation_le` on any real seminormed space without `CompleteSpace`.
- **Grigorieff silver-ratio zero-stability threshold & supercritical blow-up**: strict monotonicity `strictMonoOn_vBDF2RatioFactor`, `vBDF2RatioFactor_lt_one_iff` ($\vartheta(\rho) < 1 \iff \rho < 1 + \sqrt{2}$), and unbounded homogeneous divergence for $\rho > 1 + \sqrt{2}$ (`tendsto_atTop_of_vBDF2_homogeneous_gt_bound`, `tendsto_atTop_of_vBDF2_homogeneous_five_halves`).

**Main declarations**

- `NumericalAnalysis.vBDF2Coeff0`, `NumericalAnalysis.vBDF2Coeff1`, `NumericalAnalysis.vBDF2Coeff2`, `NumericalAnalysis.vBDF2RatioFactor`, `NumericalAnalysis.vBDF2ZeroStabBound`, `NumericalAnalysis.vBDF2Extrap`, `NumericalAnalysis.vBDF2Diff`.
- `NumericalAnalysis.vBDF2Coeff_sum_eq_zero`, `NumericalAnalysis.vBDF2_linear_comb_eq_diff`, `NumericalAnalysis.vBDF2Coeff0_smul_diff_sub_ratio_eq`, `NumericalAnalysis.vBDF2Extrap_affine_exact`, `NumericalAnalysis.vBDF2Diff_quadratic_exact`.
- `NumericalAnalysis.norm_vBDF2Extrap_sub_le`, `NumericalAnalysis.norm_vBDF2Extrap_sub_le_of_rhoMin`, `NumericalAnalysis.norm_vBDF2_truncation_le`, `NumericalAnalysis.norm_vBDF2Diff_sub_deriv_le`.
- `NumericalAnalysis.strictMonoOn_vBDF2RatioFactor`, `NumericalAnalysis.vBDF2RatioFactor_eq_one_at_bound`, `NumericalAnalysis.vBDF2RatioFactor_lt_one_iff`, `NumericalAnalysis.tendsto_atTop_of_vBDF2_homogeneous_gt_bound`, `NumericalAnalysis.tendsto_atTop_of_vBDF2_homogeneous_five_halves`.

**Sources**: [Hairer, Nørsett & Wanner 1987](https://doi.org/10.1007/978-3-662-12607-3), *Solving Ordinary Differential Equations I*; [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Grigorieff 1983](https://doi.org/10.1007/bf01389580), *Stability of multistep-methods on variable grids*; [Becker 1998](https://doi.org/10.1007/bf02510406), *A second order backward difference method with variable steps for a parabolic problem*; [Emmrich 2005](https://doi.org/10.1007/bf02935787), *Stability and error of the variable two-step BDF for semilinear parabolic problems*; [Guglielmi & Zennaro 2001](https://doi.org/10.1007/s211-001-8010-0), *On the zero-stability of variable stepsize multistep methods: the spectral radius approach*; [Calvo, Grande & Grigorieff 1990](https://doi.org/10.1007/bf01386395), *On the zero stability of the variable order variable stepsize BDF-Formulas*


### Variable-Step $\mathrm{BDF}2$ Lyapunov Propagation and Global ODE Convergence

`PaperLib.NumericalAnalysis.TimeIntegration.VariableStepBDF.Convergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/VariableStepBDF/Convergence.lean) · 20 public theorems · 4 definitions · 993 lines

Discrete Lyapunov stability, three-level implicit Lipschitz error propagation, Banach contraction step solvability, and global $O(\Delta t_{\max}^2)$ convergence for variable-step two-step backward differentiation formulas ($\mathrm{vBDF}2$) on non-uniform grids. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `NumericalAnalysis.vBDF2Lyapunov`: Grigorieff's two-step discrete Lyapunov functional $\mathcal{V}_\vartheta(e_{\mathrm{curr}}, e_{\mathrm{prev}}) = \|e_{\mathrm{curr}}\| + \frac{\vartheta}{1 - \vartheta}\|e_{\mathrm{curr}} - e_{\mathrm{prev}}\|$.
- `NumericalAnalysis.vBDF2StepThreshold`: explicit positive implicit step-size threshold $h_{\max}(\rho_{\max}, L) = \frac{1 - \vartheta(\rho_{\max})}{2(L + 1)}$.
- `NumericalAnalysis.vBDF2StabilityConst`: explicit global stability constant $C_{\mathrm{stab}}(T, \rho_{\max}, L)$.

**Main results**

- `NumericalAnalysis.norm_le_vBDF2Lyapunov`, `NumericalAnalysis.norm_prev_le_vBDF2Lyapunov`, `NumericalAnalysis.vBDF2Lyapunov_step_le`: coercivity and one-step telescoping bounds.
- `NumericalAnalysis.norm_error_le_of_vBDF2_zero_stability`, `NumericalAnalysis.norm_error_le_of_vBDF2_defect_bound`: step-size-free zero-stability and master three-level implicit Lipschitz defect propagation.
- `NumericalAnalysis.existsUnique_vBDF2Diff_eq`: Banach contraction solvability of one implicit $\mathrm{vBDF}2$ step.
- `NumericalAnalysis.norm_vBDF2_ode_error_le`, `NumericalAnalysis.norm_vBDF2_ode_error_le_sq`, `NumericalAnalysis.exists_nonuniform_geometric_vBDF2_convergence`: global $O(\Delta t_{\max}^2)$ ODE convergence on variable grids and geometric-mesh realization.

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*


### Discrete Variational Integrators and Planar Implicit Symplectic Pairs

`PaperLib.NumericalAnalysis.TimeIntegration.VariationalIntegrator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/VariationalIntegrator.lean) · 79 public theorems · 20 definitions · 978 lines

Discrete variational mechanics on real normed spaces `E` and planar `2 × 2` implicit symplectic transition criteria:

1. Two-point discrete action sums, fixed-endpoint variations, discrete Euler–Lagrange equations, discrete Hamilton's principle (`↔`), discrete Legendre transforms, and momentum matching.
2. Three-point / internal-stage discrete action sums (collocation/Lobatto variational integrators), joint first variation, stage discrete Hamilton's principle (`↔`), stage discrete Legendre transforms, and momentum matching (`↔`).
3. Bridge between `TauCeti.stdSymplecticForm` and `SeparableSplitting.pairingSymplecticForm`, planar `2 × 2` matrix action on `ℝ × ℝ`, determinant-equals-symplecticity (`↔`), implicit linear symplectic pairs, and Fréchet symplecticity / unit Jacobian determinant of nonlinear transition maps.
4. Non-vacuity and sharpness witnesses across all three parts.

**Main declarations**

- Two-point variational mechanics: `discreteActionSum`, `IsFixedEndpointVariation`, `IsDiscreteEulerLagrange`, `IsScalarDiscreteEulerLagrange`, `discreteMomentumMinus`, `discreteMomentumPlus`, `scalarDiscreteMomentumMinus`, `scalarDiscreteMomentumPlus`, `hasDerivAt_discreteActionSum`, `hasDerivAt_discreteActionSum_of_isFixedEndpointVariation`, `isStationary_discreteActionSum_iff_isDiscreteEulerLagrange`, `isStationary_discreteActionSum_iff_isScalarDiscreteEulerLagrange`, `isDiscreteEulerLagrange_iff_exists_momentum`, `isScalarDiscreteEulerLagrange_iff_exists_momentum`.
- Stage variational mechanics: `stageDiscreteActionSum`, `IsStageInternalStationary`, `IsStageDiscreteEulerLagrange`, `IsScalarStageInternalStationary`, `IsScalarStageDiscreteEulerLagrange`, `stageDiscreteMomentumMinus`, `stageDiscreteMomentumPlus`, `scalarStageMomentumMinus`, `scalarStageMomentumPlus`, `hasDerivAt_stageDiscreteActionSum`, `isStationary_stageDiscreteActionSum_iff`, `isStationary_stageDiscreteActionSum_iff_scalar`, `isStageDiscreteEulerLagrange_iff_exists_momentum`, `stageStationarity_iff_exists_momentum`, `scalarStageStationarity_iff_exists_momentum`.
- Planar implicit symplectic pairs: `stdSymplecticForm_eq_pairingSymplecticForm`, `prodToFinTwo`, `finTwoToProd`, `matrixToProdCLM`, `stdSymplecticForm_matrixToProdCLM`, `stdSymplecticForm_matrixToProdCLM_iff`, `isSymplecticLinear_matrixToProdCLM_iff`, `det_inv_mul_eq_one`, `implicitSymplecticPair_linear`, `comp_matrixToProdCLM_iff_mulVec`, `implicitSymplecticTransition`, `implicitSymplecticTransition_of_mulVec`.
- Witnesses: `isScalarDiscreteEulerLagrange_freeParticle_affine`, `not_isStationary_freeParticle_spike`, `isStageStationary_midpointQuadratic_affine`, `not_isStageInternalStationary_midpointQuadratic_offset`, `implicitSymplecticPair_crankNicolson`, `not_isSymplecticLinear_diagTwoOne`.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Leimkuhler & Reich 2005](https://doi.org/10.1017/cbo9780511614118), *Simulating Hamiltonian Dynamics*; [Marsden & West 2001](https://doi.org/10.1017/s096249290100006x), *Discrete mechanics and variational integrators*


### Volume-Preserving Integrators, Special Symplectic Tableaus, and Divergence-Free Classes

`PaperLib.NumericalAnalysis.TimeIntegration.VolumePreserving` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/VolumePreserving.lean) · 145 public theorems · 32 definitions · 1,136 lines

Special symplectic Runge–Kutta Butcher tableaus, canonical 2-stage Gauss–Legendre and equal-node symplectic tableaus, coordinate Jacobian calculus for volume-preserving maps and divergence-free vector fields on `n → ℝ`, and the Bader–McLaren–Quispel–Webb classes $\mathcal{H}$, $\mathcal{S}$, $\mathcal{F}^{(\infty)}$, and $\mathcal{F}^{(2)}$.

**Main declarations**

- `ButcherTableau.HasNonzeroWeights`, `ButcherTableau.IsSpecialSymplecticTableau`, `ButcherTableau.diagWeightMatrix`, `ButcherTableau.rankOneWeightMatrix`, `gaussLegendreTwoTableau`, `equalNodeSymplecticTwoTableau`.
- `NumericalAnalysis.jacobianMatrix`, `NumericalAnalysis.differentiable_mulVec`, `NumericalAnalysis.differentiableAt_mulVec`, `NumericalAnalysis.IsVolumePreservingMap`, `NumericalAnalysis.IsDivergenceFree`.
- `NumericalAnalysis.trace_eq_zero_of_conj_eq_neg_transpose`, `NumericalAnalysis.trace_eq_zero_of_conj_eq_neg`, `NumericalAnalysis.IsInClassH`, `NumericalAnalysis.IsInClassS`, `NumericalAnalysis.IsHamiltonianVectorField`, `NumericalAnalysis.partitionedVectorField`, `NumericalAnalysis.partialJacobian1`, `NumericalAnalysis.partialJacobian2`, `NumericalAnalysis.IsInClassFInfty`, `NumericalAnalysis.IsInClassF2`, `NumericalAnalysis.threeDimRotationMatrix`, `NumericalAnalysis.diagOneTwoNegThreeMatrix`, `NumericalAnalysis.exists_vp_class_separation_witnesses`.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Blanes & Casas 2016](https://doi.org/10.1201/b21563), *A Concise Introduction to Geometric Numerical Integration*; [Kang & Zai-jiu 1995](https://doi.org/10.1007/s002110050153), *Volume-preserving algorithms for source-free dynamical systems*; [Wuispel 1995](https://doi.org/10.1016/0375-9601(95)00586-r), *Volume-preserving integrators*


### Transformed Rosenbrock–W Methods, Order Conditions, and Stability Equivalence

`PaperLib.NumericalAnalysis.TimeIntegration.WMethods` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/WMethods.lean) · 58 public theorems · 14 definitions · 860 lines

Flags: 3 formalization caveats

Extends `PaperLib.NumericalAnalysis.TimeIntegration.RosenbrockWanner`, `PaperLib.NumericalAnalysis.TimeIntegration.ExplicitHeun`, and `PaperLib.NumericalAnalysis.TimeIntegration.AlgebraicStability` with the Jacobian-free transformed formulation of linearly implicit Rosenbrock–W methods (`Hairer–Wanner, Sec. IV.7`), reduction to explicit Runge–Kutta schemes when `J = 0`, classical $W$-method order conditions up to order three, and the Butcher stability-function equivalence:

1. **Row sums and lower-triangular $\Gamma$-invertibility**: `alphaRowSum`, `gammaRowSum`, `IsLowerGammaWithDiag.isLowerTriangular`, `IsLowerGammaWithDiag.det_gamma`, `IsLowerGammaWithDiag.isUnit_gamma`, `IsLowerGammaWithDiag.isLowerTriangular_gamma_inv`, `IsLowerGammaWithDiag.gamma_inv_diag`.
2. **Jacobian-free transformed coefficients and stage equivalence**: `transformedAlpha`, `transformedC`, `transformedWeights`, `IsTransformedStageSol`, `transformedUpdate`, `gammaMulStages`, `gammaInvMulStages`, exact equivalence `isTransformedStageSol_iff_isMatrixStageSol` with `IsMatrixStageSol`, `transformedUpdate_gammaMulStages`, and direct linear-invariant preservation `IsTransformedStageSol.dotProduct_update`.
3. **Explicit Runge–Kutta reduction at `J = 0` and $W$-method order conditions**: `explicitButcher`, `transformedUpdate_zero_jacobian`, `IsWOrderTwo`, `IsWOrderThree`.
4. **Butcher stability-function bridge**: `stabilityButcher` with matrix `α + Γ` and scalar linear test-problem equivalence `transformedUpdate_scalar_linear_eq_stabilityFunction`.
5. **Non-vacuity and sharpness witnesses**: exact transformed coefficients, $L$-stability via `backwardEulerTableau`, and order-2 failure for `rosenbrockEulerTableau`.

**Main declarations**

- `NumericalAnalysis.RosenbrockWannerTableau.alphaRowSum`, `NumericalAnalysis.RosenbrockWannerTableau.gammaRowSum`, `NumericalAnalysis.RosenbrockWannerTableau.IsLowerGammaWithDiag.isUnit_gamma`, `NumericalAnalysis.RosenbrockWannerTableau.transformedAlpha`, `NumericalAnalysis.RosenbrockWannerTableau.transformedC`, `NumericalAnalysis.RosenbrockWannerTableau.transformedWeights`.
- `NumericalAnalysis.RosenbrockWannerTableau.IsTransformedStageSol`, `NumericalAnalysis.RosenbrockWannerTableau.transformedUpdate`, `NumericalAnalysis.RosenbrockWannerTableau.gammaMulStages`, `NumericalAnalysis.RosenbrockWannerTableau.gammaInvMulStages`, `NumericalAnalysis.RosenbrockWannerTableau.isTransformedStageSol_iff_isMatrixStageSol`, `NumericalAnalysis.RosenbrockWannerTableau.transformedUpdate_gammaMulStages`, `NumericalAnalysis.RosenbrockWannerTableau.IsTransformedStageSol.dotProduct_update`.
- `NumericalAnalysis.RosenbrockWannerTableau.explicitButcher`, `NumericalAnalysis.RosenbrockWannerTableau.transformedUpdate_zero_jacobian`, `NumericalAnalysis.RosenbrockWannerTableau.IsWOrderTwo`, `NumericalAnalysis.RosenbrockWannerTableau.IsWOrderThree`, `NumericalAnalysis.RosenbrockWannerTableau.stabilityButcher`, `NumericalAnalysis.RosenbrockWannerTableau.transformedUpdate_scalar_linear_eq_stabilityFunction`.
- `NumericalAnalysis.RosenbrockWannerTableau.rosenbrockEulerTableau_stabilityButcher_isLStable`, `NumericalAnalysis.RosenbrockWannerTableau.not_rosenbrockEulerTableau_isWOrderTwo`.

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Kunkel & Mehrmann 2006](https://doi.org/10.4171/017), *Differential-Algebraic Equations: Analysis and Numerical Solution*; [Steihaug & Wolfbrandt 1979](https://doi.org/10.1090/s0025-5718-1979-0521273-8), *An attempt to avoid exact Jacobian and nonlinear equations in the numerical solution of stiff differential equations*; [Rang & Angermann 2005](https://doi.org/10.1007/s10543-005-0035-y), *New Rosenbrock W-Methods of Order 3 for Partial Differential Algebraic Equations of Index 1*


### Grünwald–Letnikov Weights and Weighted Shifted Grünwald Difference Quadrature

`PaperLib.NumericalAnalysis.TimeIntegration.WSGD` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/WSGD.lean) · 61 public theorems · 10 definitions · 1,100 lines

Reusable analytical theory for Grünwald–Letnikov fractional difference coefficients, the second-order weighted and shifted Grünwald difference (WSGD) quadrature of shift $(0, -1)$ (Tian–Zhou–Deng), unit-circle sectoriality of the WSGD generating symbol, first- and second-order rational-exponential approximation bounds on complex strips, and the second-order Banach-space Taylor formula with integral remainder.

**Main declarations**

- `NumericalAnalysis.grunwaldCoeff`, `NumericalAnalysis.grunwaldCoeffGamma`, `NumericalAnalysis.grunwaldCoeff_succ`, `NumericalAnalysis.grunwaldCoeff_neg_of_pos`, `NumericalAnalysis.abs_grunwaldCoeff_le_one`, `NumericalAnalysis.grunwaldCoeff_eq_grunwaldCoeffGamma`, `NumericalAnalysis.grunwaldCoeff_eq_grunwaldCoeffGamma_of_mem_Ioo`, `NumericalAnalysis.hasSum_grunwaldCoeff`, `NumericalAnalysis.hasSum_grunwaldCoeff_real`: Grünwald fractional difference coefficients $g_j^{(\alpha)} = (-1)^j \binom{\alpha}{j}$, their recurrence, sign/magnitude bounds, Gamma-function equivalence, and binomial generating series.
- `NumericalAnalysis.wsgdWeight`, `NumericalAnalysis.wsgdGamma`, `NumericalAnalysis.wsgdSymbol`, `NumericalAnalysis.wsgdIntegralWeight`, `NumericalAnalysis.wsgdCorrection`, `NumericalAnalysis.wsgdCorrectionExt`, `NumericalAnalysis.wsgdCorrection_eq_wsgdCorrectionExt`, `NumericalAnalysis.hasSum_wsgdWeight`, `NumericalAnalysis.wsgdSymbol_cpow_eq`, `NumericalAnalysis.wsgdSymbol_cpow_eq_of_pos`, `NumericalAnalysis.wsgdSymbol_cpow_eq_wsgdGamma_div`, `NumericalAnalysis.wsgdSymbol_cpow_eq_wsgdGamma_div_of_pos`, `NumericalAnalysis.hasSum_wsgdIntegralWeight`, `NumericalAnalysis.wsgdCorrection_eq_mul_wsgdSymbol`, `NumericalAnalysis.wsgdCorrectionExt_eq_mul_wsgdSymbol`, `NumericalAnalysis.wsgdSymbol_cpow_mul_eq_cpow_sub_one_mul_wsgdCorrection`: WSGD shift-$(0, -1)$ weights, generating symbols, fractional-integral Cauchy-product weights, initial correction factor (and its removable-singularity-free analytic extension), and exact generating-series and algebraic identities.
- `NumericalAnalysis.wsgdPhaseAngle`, `NumericalAnalysis.hasDerivAt_wsgdPhaseAngle`, `NumericalAnalysis.monotone_wsgdPhaseAngle`, `NumericalAnalysis.arg_wsgdSymbol_cpow_exp_I_mul`, `NumericalAnalysis.wsgdSymbol_cpow_exp_I_mul_mem_closedSector_diff_zero`, `NumericalAnalysis.abs_arg_wsgdSymbol_cpow_exp_I_mul_le`, `NumericalAnalysis.wsgdSymbol_cpow_exp_zero_notMem_closedSector_diff_zero`, `NumericalAnalysis.wsgdSymbol_cpow_exp_two_pi_notMem_closedSector_diff_zero`, `NumericalAnalysis.wsgdSymbol_cpow_exp_pi_mem_closedSector_diff_zero`: unit-circle sectoriality $a_\tau(e^{i\theta})^\alpha \in \overline{\Sigma}_{\alpha\pi/2} \setminus \{0\}$ for $\theta \in (0, 2\pi)$, nonstrict argument bound on $[0, 2\pi]$, positive interior witness at $\theta = \pi$, and endpoint vanishing counterexamples at $\theta \in \{0, 2\pi\}$.
- `NumericalAnalysis.expFirstOrderDiff`, `NumericalAnalysis.expSecondOrderDiff`, `NumericalAnalysis.one_sub_exp_neg_ne_zero`, `NumericalAnalysis.one_sub_exp_neg_two_pi_I`, `NumericalAnalysis.exists_norm_expFirstOrderDiff_le`, `NumericalAnalysis.exists_norm_tau_mul_exp_div_one_sub_sub_inv_le`, `NumericalAnalysis.exists_norm_expSecondOrderDiff_le`, `NumericalAnalysis.exists_norm_zpow_neg_two_sub_tau_sq_mul_exp_div_sq_le`: dimensionless and scaled first- and second-order rational-exponential approximation bounds on bounded strips $|\mathrm{Im}\, w| \le 3\pi/2$ and pole sharpness at $w = 2\pi i$.
- `NumericalAnalysis.taylor_second_order_intervalIntegral`, `NumericalAnalysis.taylor_second_order_integral_remainder`: second-order Banach-space Taylor expansion with linear-kernel Bochner integral remainder.

**Sources**: [Podlubny 1999](https://doi.org/10.1016/s0076-5392(99)x8001-5), *Fractional Differential Equations*; [Diethelm 2010](https://doi.org/10.1007/978-3-642-14574-2), *The Analysis of Fractional Differential Equations*; [Tian, Zhou & Deng 2015](https://doi.org/10.1090/s0025-5718-2015-02917-2), *A class of second order difference approximations for solving space fractional diffusion equations*


### Dixon–McKee Weakly Singular Discrete Volterra–Grönwall Inequalities

`PaperLib.NumericalAnalysis.TimeIntegration.WeaklySingularGronwall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/WeaklySingularGronwall.lean) · 11 public theorems · 0 definitions · 560 lines

This module develops the theory of Dixon–McKee (1986) weakly singular discrete Volterra–Grönwall inequalities on uniform time grids $\tau > 0$ for arbitrary singular exponent $\beta \in [0, 1)$, together with their parabolic $\beta = 1/2$ specializations and shifted-index semigroup variants.

**Main declarations**

- `sum_Icc_step_rpow_neg_le`, `sum_Icc_step_rpow_neg_mul_exp_le`: uniform-grid singular step-Riemann-sum bounds for $\tau (r \tau)^{-\beta}$ and its exponentially damped Laplace–Gamma bound $\Gamma(1 - \beta) \alpha^{\beta - 1}$.
- `weakly_singular_discrete_gronwall`, `weakly_singular_discrete_gronwall_mono`: general Dixon–McKee weakly singular discrete Grönwall inequalities for constant and non-decreasing forcing sequences.
- `weakly_singular_discrete_gronwall_shifted`: shifted-index parabolic semigroup variant with explicit last-step $C_0 \tau^{1 - \beta} u_{n-1}$ term.
- `weakly_singular_discrete_gronwall_half`, `weakly_singular_discrete_gronwall_shifted_half`: parabolic $\beta = 1/2$ specializations using $\Gamma(1/2) = \sqrt{\pi}$.
- `weakly_singular_discrete_gronwall_active_witness`, `sum_Icc_step_rpow_neg_sharp_at_one`, `weakly_singular_discrete_gronwall_sharp_abs_neg`, `weakly_singular_discrete_gronwall_sharp_A_neg`: concrete example and sharpness results.

**Sources**: [Diethelm 2010](https://doi.org/10.1007/978-3-642-14574-2), *The Analysis of Fractional Differential Equations*; [Podlubny 1999](https://doi.org/10.1016/s0076-5392(99)x8001-5), *Fractional Differential Equations*; [Dixon & McKee 1986](https://doi.org/10.1002/zamm.19860661107), *Weakly Singular Discrete Gronwall Inequalities*


### Three-Operator Trotter, Strang, and Yoshida Splitting in Banach and C*-Algebras

`PaperLib.NumericalAnalysis.TimeIntegration.YoshidaSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/YoshidaSplitting.lean) · 32 public theorems · 12 definitions · 1,132 lines

This module develops unitary C*-algebra perturbation utilities, three-operator Lie–Trotter, symmetric Strang–Marchuk, and fourth-order Yoshida splitting schemes in arbitrary real Banach algebras and unital C*-algebras, sharp explicit local error bounds, and a non-commuting `2 × 2` skew-Hermitian witness.

**Main declarations**

- `NumericalAnalysis.norm_mem_unitary_le_one`, `NumericalAnalysis.exp_mem_unitary_of_skew`, `NumericalAnalysis.exp_sub_exp_eq_integral`, `NumericalAnalysis.norm_exp_sub_exp_le_of_skew`.
- `NumericalAnalysis.yoshidaX`, `NumericalAnalysis.yoshidaY`, `NumericalAnalysis.two_mul_yoshidaX_add_yoshidaY`, `NumericalAnalysis.two_mul_yoshidaX_cube_add_yoshidaY_cube`, `NumericalAnalysis.yoshidaX_pos`, `NumericalAnalysis.yoshidaY_neg`, `NumericalAnalysis.trotterThreeStep`, `NumericalAnalysis.strangThreeStep`, `NumericalAnalysis.yoshidaThreeStep`, `NumericalAnalysis.yoshidaThreeStep_eq_thirteen_factors`, `NumericalAnalysis.strangThreeStep_neg_mul`, `NumericalAnalysis.strangThreeStep_mul_neg`, `NumericalAnalysis.yoshidaThreeStep_neg_mul`, `NumericalAnalysis.yoshidaThreeStep_mul_neg`, `NumericalAnalysis.trotterThreeStep_mem_unitary`, `NumericalAnalysis.strangThreeStep_mem_unitary`, `NumericalAnalysis.yoshidaThreeStep_mem_unitary`.
- `NumericalAnalysis.norm_exp_sub_sum_le`, `NumericalAnalysis.norm_exp_sub_trotterThreeStep_le`, `NumericalAnalysis.norm_exp_sub_strangThreeStep_le`, `NumericalAnalysis.norm_exp_sub_yoshidaThreeStep_le`, `NumericalAnalysis.norm_exp_sub_trotterThreeStep_le_of_skew`, `NumericalAnalysis.norm_exp_sub_strangThreeStep_le_of_skew`, `NumericalAnalysis.norm_exp_sub_yoshidaThreeStep_le_of_skew`.
- `NumericalAnalysis.trotterThreeStep_noncomm_witness`.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Blanes & Casas 2016](https://doi.org/10.1201/b21563), *A Concise Introduction to Geometric Numerical Integration*; [Yoshida 1990](https://doi.org/10.1016/0375-9601(90)90092-3), *Construction of higher order symplectic integrators*; [Strang 1968](https://doi.org/10.1137/0705041), *On the Construction and Comparison of Difference Schemes*; [Trotter 1959](https://doi.org/10.1090/s0002-9939-1959-0108732-6), *On the Product of Semi-Groups of Operators*; [McLachlan & Quispel 2002](https://doi.org/10.1017/s0962492902000053), *Splitting methods*


