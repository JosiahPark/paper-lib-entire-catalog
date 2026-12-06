# Pure Jump Process

Area `PaperLib.Probability.PureJumpProcess` of DeepMind's PaperLib: 7 modules, 274 public theorems, 45 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 42 | Pure-Jump Process Interpolation, Poisson Modulus Tails, Dynkin Exit Bounds, and Path Tightness |
| `JumpChain` | 55 | Pure-Jump Markov Chain Realization, Path-Shift Disintegration, and Non-Explosion |
| `JumpSemigroup` | 15 | Conditional Waiting-Time Integrals and Finite-State CTMC Semigroup Identity |
| `LyapunovMoment` | 21 | Lyapunov Non-Explosion, Moment Bounds, Sublevel Truncation, and Dynkin's Formula |
| `MatrixDuhamel` | 52 | Matrix and Banach-Algebra Duhamel Perturbation Formulas |
| `SplitCoupling` | 43 | Two-Way CTMC Split Coupling and Bernoulli Thinning |
| `StoppedChain` | 46 | Domain-Stopped Pure-Jump Chains and Pre-Exit Path-Law Localization |

### Pure-Jump Process Interpolation, Poisson Modulus Tails, Dynkin Exit Bounds, and Path Tightness

`PaperLib.Probability.PureJumpProcess.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/PureJumpProcess/Basic.lean) · 42 public theorems · 7 definitions · 1,465 lines

Flags: 1 formalization caveat

This module develops reusable path-space and large-deviation infrastructure for pure-jump processes on real normed spaces, covering five complementary components:

1. **Piecewise-constant finite-jump paths and piecewise-linear interpolation (`ProbabilityTheory.StepPath`)**: a right-continuous step path on $[0,1]$ with finitely many strictly ordered jump times $0 < t_1 < \dots < t_n < 1$ (`StepPath.eval`), interval jump counts (`StepPath.jumpCount`), and continuous piecewise-linear interpolation (`StepPath.linearInterp`) across the sentinel partition $0 = t_0 < t_1 < \dots < t_n < t_{n+1} = 1$. We prove the uniform supremum-norm approximation bound `StepPath.norm_eval_sub_linearInterp_le` and the modulus-of- continuity jump-count bound `StepPath.norm_linearInterp_sub_le_jumpCount`.
2. **Poisson Chernoff upper-tail bound and sliding-window superexponential decay**: using `ProbabilityTheory.poissonMeasure` and `ProbabilityTheory.poissonMeasure_real_sub_ge_le`, we establish the exact Cramér–Chernoff upper-tail inequality `poissonMeasure_Ici_le`, the monotone sliding-window covering lemma `sup_interval_le_max_sliding_windows`, and the superexponential double limit `tendsto_limsup_poisson_modulus`.
3. **Dynkin Lyapunov exponential exit bound**: for a continuous coercive Lyapunov function $U \ge 1$ with compact sublevel sets, we prove the uniform exponential exit-probability bound `lyapunov_exit_limsup_le` from abstract Markov and stopped-Dynkin inequalities, together with the sublevel-compactness helper `jumpOp_rpow_le_of_compact_sublevel` for `ProbabilityTheory.jumpOp`.
4. **Arzelà–Ascoli exponential tightness criterion on `C(unitInterval, E)`**: on a proper real normed space $E$, uniform-norm confinement plus uniform-on-a-filter-set modulus tails imply `TauCeti.Probability.IsExponentiallyTight` (`isExponentiallyTight_continuousMap_of_modulus_uniform`), and for any cofinite-dominating filter (in particular sequential `atTop : Filter ℕ`) with finite Borel measures, pointwise-in- $\eta$ `limsup` modulus tails alone suffice (`isExponentiallyTight_continuousMap_of_modulus_of_cofinite_le`, `isExponentiallyTight_continuousMap_of_modulus`). We also prove a sharpness counterexample (`exists_not_isExponentiallyTight_continuousMap_atTop_real`) showing that along the continuous filter `atTop : Filter ℝ`, pointwise-in-$\eta$ `limsup` bounds alone do not imply exponential tightness even for probability Dirac measures.
5. **Non-vacuity and sharpness witnesses**: concrete `StepPath ℝ` interpolation witness, explicit Poisson tail witness, and Dirac vs. escaping-Dirac witnesses for exponential tightness on `C(unitInterval, ℝ)`.

**Main declarations**

- `ProbabilityTheory.StepPath`, `ProbabilityTheory.StepPath.sentinel`, `ProbabilityTheory.StepPath.activeIdx`, `ProbabilityTheory.StepPath.eval`, `ProbabilityTheory.StepPath.jumpCount`, `ProbabilityTheory.StepPath.linearInterpFun`, `ProbabilityTheory.StepPath.linearInterp`, `ProbabilityTheory.StepPath.norm_eval_sub_linearInterp_le`, `ProbabilityTheory.StepPath.norm_linearInterp_sub_le_jumpCount`
- `ProbabilityTheory.poissonMeasure_Ici_le`, `ProbabilityTheory.sup_interval_le_max_sliding_windows`, `ProbabilityTheory.tendsto_limsup_poisson_modulus`
- `ProbabilityTheory.lyapunov_exit_limsup_le`, `ProbabilityTheory.jumpOp_rpow_le_of_compact_sublevel`
- `ProbabilityTheory.isExponentiallyTight_continuousMap_of_modulus_uniform`, `ProbabilityTheory.isExponentiallyTight_continuousMap_of_modulus_of_cofinite_le`, `ProbabilityTheory.isExponentiallyTight_continuousMap_of_modulus`, `ProbabilityTheory.exists_not_isExponentiallyTight_continuousMap_atTop_real`
- `ProbabilityTheory.exists_stepPath_interp_witness`, `ProbabilityTheory.exists_poissonMeasure_Ici_witness`, `ProbabilityTheory.isExponentiallyTight_dirac_continuousMap_real`, `ProbabilityTheory.not_isExponentiallyTight_escaping_dirac_continuousMap_real`

**Literature-linked results**

- *theorem, close match* — Establishes uniform step-to-polygonal approximation bounds, Poisson upper-tail Chernoff estimates, Lyapunov exit-probability bounds, and Arzela-Ascoli modulus criteria for exponential tightness in C([0, 1], E). (42 declarations; Skorokhod 1956; Kurtz 1970; Meyn & Tweedie 1993)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Skorokhod 1956](https://doi.org/10.1137/1101022), *Limit Theorems for Stochastic Processes*; [Kurtz 1970](https://doi.org/10.1017/s0021900200026929), *Solutions of ordinary differential equations as limits of pure jump Markov processes*; [Meyn & Tweedie 1993](https://doi.org/10.1017/s0001867800025532), *Stability of Markovian processes III: Foster–Lyapunov criteria for continuous-time processes*


### Pure-Jump Markov Chain Realization, Path-Shift Disintegration, and Non-Explosion

`PaperLib.Probability.PureJumpProcess.JumpChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/PureJumpProcess/JumpChain.lean) · 55 public theorems · 15 definitions · 1,068 lines

Flags: 3 formalization caveats

Canonical pure-jump CTMC path law over `TauCeti.Probability.markovChainLaw` on a countable discrete state space `S` with finite channels `ι`, jump maps `Δ : ι → S → S`, and rates `Φ : ι → S → ℝ`.

**Main declarations**

- `totalJumpRate`, `jumpStepKernel`, `waitingKernel`, `jumpChainKernel`, `jumpChainLaw`, `jumpChainLaw_waiting_gt_real`, `jumpTime`, `jumpCountAt`, `jumpProcess`, `jumpShift`.
- `jumpChainLaw_map_prefix_jumpShift_eq_compProd`, `setLIntegral_jumpShift_disintegration`, `setIntegral_jumpShift_disintegration`.
- `jumpChainLaw_jumpTime_le_bound`, `ae_tendsto_jumpTime_nhds_top`, `ae_jumpCountAt_lt_top`, `ae_tendsto_jumpTime_nhds_top_of_finite`, `ae_jumpCountAt_lt_top_of_finite`.
- `natExpJumpMap`, `natExpJumpRate`, `ae_not_tendsto_jumpTime_natExp`.

**Literature-linked results**

- *theorem, close match* — Proves Markov disintegration under trajectory shifts, joint measurability of jump counts and trajectories, bounded-rate non-explosion criteria via Gamma-type waiting bounds, and finite-time explosion of superlinear exponential-rate chains. (55 declarations; Meyn & Tweedie 1993; Kurtz 1970; Kallenberg 2021)

**Sources**: [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*; [Meyn & Tweedie 1993](https://doi.org/10.1017/s0001867800025532), *Stability of Markovian processes III: Foster–Lyapunov criteria for continuous-time processes*; [Kurtz 1970](https://doi.org/10.1017/s0021900200026929), *Solutions of ordinary differential equations as limits of pure jump Markov processes*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Conditional Waiting-Time Integrals and Finite-State CTMC Semigroup Identity

`PaperLib.Probability.PureJumpProcess.JumpSemigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/PureJumpProcess/JumpSemigroup.lean) · 15 public theorems · 3 definitions · 834 lines

Conditional waiting-time exponential integration along `ProbabilityTheory.jumpChainLaw`, the finite-state renewal integral equation, identification with the matrix exponential semigroup `NormedSpace.exp (t • jumpOpMatrix Δ Φ)`, and exact two-state `Bool` semigroup and absorption witnesses.

**Main declarations**

- `condExp_intervalIntegral_jumpInterval`, `setIntegral_intervalIntegral_jumpInterval`.
- `integral_jumpProcess_renewal`, `integral_jumpProcess_eq_exp_smul_mulVec`.
- `boolFlipJumpMap`, `boolFlipJumpRate`, `isMarkovGenerator_boolFlip`, `integral_jumpProcess_boolFlip_eq`, `boolAbsorbJumpRate`, `ae_jumpProcess_boolAbsorb_true`, `jumpProcess_boolAbsorb_false_prob`, `exists_not_isMarkovGenerator_jumpOpMatrix`.

**Literature-linked results**

- *theorem, close match* — Establishes first-jump renewal integral equations and identifies finite-state pure-jump expectations with the matrix-exponential semigroup exp(t Q) f(x), illustrated on symmetric flip and absorbing two-state chains. (15 declarations; Kurtz 1970; Meyn & Tweedie 1993)

**Sources**: [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*; [Kurtz 1970](https://doi.org/10.1017/s0021900200026929), *Solutions of ordinary differential equations as limits of pure jump Markov processes*; [Meyn & Tweedie 1993](https://doi.org/10.1017/s0001867800025532), *Stability of Markovian processes III: Foster–Lyapunov criteria for continuous-time processes*


### Lyapunov Non-Explosion, Moment Bounds, Sublevel Truncation, and Dynkin's Formula

`PaperLib.Probability.PureJumpProcess.LyapunovMoment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/PureJumpProcess/LyapunovMoment.lean) · 21 public theorems · 3 definitions · 949 lines

Finite-sublevel Lyapunov drift bounds, almost-sure non-explosion, uniform sublevel truncation approximation, and Dynkin's formula for countable-state pure-jump Markov processes realized via `ProbabilityTheory.jumpChainLaw` under standard Lean axioms:

1. **Finite-state exponential Grönwall and Dynkin identities**: if `jumpOp Δ Φ V ≤ c • V` on a finite state space, then `𝔼_{x₀}[V(X_t)] ≤ exp(c * t) * V(x₀)` (`integral_jumpProcess_le_of_finite_drift`), proved via the matrix exponential semigroup.
2. **Countable-state Lyapunov non-explosion and moment bounds**: under a nonnegative Lyapunov function `V : S → ℝ` with finite sublevel sets `{x | V x ≤ B}` and drift `jumpOp Δ Φ V ≤ c • V`, exit probabilities decay as `exp(c' * T) * V(x₀) / B` (`jumpChainLaw_not_staysBefore_le_of_lyapunov`), jump counts are almost surely finite at every horizon (`ae_jumpCountAt_lt_top_of_lyapunov`, `ae_tendsto_jumpTime_nhds_top_of_lyapunov`), and both `lintegral` and Bochner moment bounds hold (`lintegral_jumpProcess_le_of_lyapunov`, `integrable_lyapunov_jumpProcess`, `integral_jumpProcess_le_of_lyapunov`, `integrable_jumpProcess_of_lyapunov`, `abs_integral_jumpProcess_le_of_lyapunov`).
3. **Uniform sublevel truncation and Dynkin's formula**: localized `stoppedJumpRate` approximations for observables dominated in square by a second finite-sublevel Lyapunov function `W` (`abs_integral_jumpProcess_sub_stoppedJumpRate_le_of_eqOn`, `abs_integral_jumpProcess_sub_stoppedJumpRate_le`), and Dynkin's integral identity on countable state spaces (`integral_jumpProcess_sub_eq_integral_jumpOp_of_lyapunov`).
4. **Yule pure-birth non-vacuity and sharpness witnesses**: unbounded total jump rates `n + 1` on `ℕ` (`not_bddAbove_totalJumpRate_yule`), almost-sure non-explosion (`ae_tendsto_jumpTime_nhds_top_yule`, `ae_jumpCountAt_lt_top_yule`), exponential first-moment bound (`integral_jumpProcess_yule_le`), and Dynkin's identity via `W(n) = (n + 1)^2` (`integral_jumpProcess_yule_dynkin`).

**Main declarations**

- `integral_jumpProcess_le_of_finite_drift`, `jumpChainLaw_not_staysBefore_le_of_lyapunov`, `ae_jumpCountAt_lt_top_of_lyapunov`, `ae_tendsto_jumpTime_nhds_top_of_lyapunov`.
- `lintegral_jumpProcess_le_of_lyapunov`, `integrable_lyapunov_jumpProcess`, `integral_jumpProcess_le_of_lyapunov`, `integrable_jumpProcess_of_lyapunov`, `abs_integral_jumpProcess_le_of_lyapunov`.
- `abs_integral_jumpProcess_sub_stoppedJumpRate_le_of_eqOn`, `abs_integral_jumpProcess_sub_stoppedJumpRate_le`, `integral_jumpProcess_sub_eq_integral_jumpOp_of_lyapunov`.
- `yuleJumpMap`, `yuleJumpRate`, `not_bddAbove_totalJumpRate_yule`, `ae_tendsto_jumpTime_nhds_top_yule`, `ae_jumpCountAt_lt_top_yule`, `integral_jumpProcess_yule_le`, `integral_jumpProcess_yule_dynkin`.

**Literature-linked results**

- *theorem, close match* — Proves Foster-Lyapunov exponential moment bounds, almost-sure non-explosion under unbounded jump rates, localization estimates against stopped chains, and Dynkin integral identities applied to the Yule process. (21 declarations; Meyn & Tweedie 1993; Kurtz 1970; Norris 1997)

**Sources**: [Meyn & Tweedie 1993](https://doi.org/10.1007/978-1-4471-3267-7), *Markov Chains and Stochastic Stability*; [Kurtz 1970](https://doi.org/10.1017/s0021900200026929), *Solutions of ordinary differential equations as limits of pure jump Markov processes*; [Meyn & Tweedie 1993](https://doi.org/10.1017/s0001867800025532), *Stability of Markovian processes III: Foster–Lyapunov criteria for continuous-time processes*; [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*


### Matrix and Banach-Algebra Duhamel Perturbation Formulas

`PaperLib.Probability.PureJumpProcess.MatrixDuhamel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/PureJumpProcess/MatrixDuhamel.lean) · 52 public theorems · 7 definitions · 1,476 lines

First- and second-order Duhamel perturbation formulas for exponentials in noncommutative real Banach algebras and finite-state continuous-time Markov jump generators under standard Lean axioms:

1. **First-order Banach-algebra Duhamel (`NormedSpace`)**: `NormedSpace.exp_smul_sub_exp_smul_eq_integral`, `NormedSpace.exp_smul_sub_exp_smul_eq_integral_symm`, `NormedSpace.expFDeriv_smul_apply`, `NormedSpace.hasFDerivAt_exp_smul_comp`, `NormedSpace.hasDerivAt_exp_smul_comp`.
2. **Triangle Fubini & second-order Duhamel (`NormedSpace`)**: `NormedSpace.intervalIntegral_integral_triangle_swap`, `NormedSpace.duhamel_nested_integral_swap`, `NormedSpace.duhamelVariationCLM`, `NormedSpace.hasFDerivAt_integral_exp_smul_mul_exp_smul`, `NormedSpace.hasDerivAt_integral_exp_smul_mul_exp_smul`, `NormedSpace.hasDerivAt_second_order_duhamel`, `NormedSpace.hasDerivAt_deriv_exp_smul_of_contDiffOn`.
3. **Matrix Duhamel & `mulVec` (`Matrix`)**: `Matrix.matrixIntervalIntegral_eq_intervalIntegral`, `Matrix.matrixIntervalIntegral_mulVec_apply`, `Matrix.mulVecLeftCLM`, `Matrix.duhamelIntegralCLM`, `Matrix.exp_smul_sub_exp_smul_eq_matrixIntervalIntegral`, `Matrix.exp_smul_sub_exp_smul_eq_matrixIntervalIntegral_symm`, `Matrix.hasDerivAt_exp_smul_matrix_comp`, `Matrix.hasFDerivAt_exp_smul_matrix_comp`, `Matrix.hasDerivAt_exp_smul_matrix_mulVec`, `Matrix.hasDerivAt_exp_smul_matrix_mulVec_apply`, `Matrix.hasFDerivAt_exp_smul_matrix_mulVec`, `Matrix.hasDerivAt_second_order_matrix_duhamel`, `Matrix.hasDerivAt_second_order_matrix_mulVec`.
4. **Finite-state jump-operator BPA (`ProbabilityTheory`)**: `ProbabilityTheory.jumpOpMatrix`, `ProbabilityTheory.hasDerivAt_exp_smul_jumpOp`, `ProbabilityTheory.hasDerivAt_deriv_exp_smul_jumpOp`, `ProbabilityTheory.hasDerivAt_deriv_exp_smul_jumpOp_of_contDiffOn`.
5. **Witnesses (`Matrix`, `ProbabilityTheory`)**: `Matrix.twoStateGen`, `Matrix.exp_smul_twoStateGen`, `Matrix.noncommFlipGen`, `Matrix.noncommFlipGen_noncomm_witness`, `ProbabilityTheory.noncommFlipGen_bpa_witness`, `Matrix.exists_noncomm_isMarkovGenerator`.

**Main declarations**

- `NormedSpace.exp_smul_sub_exp_smul_eq_integral`, `NormedSpace.exp_smul_sub_exp_smul_eq_integral_symm`, `NormedSpace.hasFDerivAt_exp_smul_comp`, `NormedSpace.hasDerivAt_exp_smul_comp`, `NormedSpace.duhamel_nested_integral_swap`, `NormedSpace.hasDerivAt_second_order_duhamel`.
- `Matrix.hasDerivAt_exp_smul_matrix_mulVec`, `Matrix.hasFDerivAt_exp_smul_matrix_mulVec`, `Matrix.hasDerivAt_second_order_matrix_mulVec`.
- `ProbabilityTheory.jumpOpMatrix`, `ProbabilityTheory.hasDerivAt_exp_smul_jumpOp`, `ProbabilityTheory.hasDerivAt_deriv_exp_smul_jumpOp`.
- `Matrix.noncommFlipGen_noncomm_witness`, `ProbabilityTheory.noncommFlipGen_bpa_witness`.

**Literature-linked results**

- *theorem, close match* — Proves Duhamel variation-of-parameters integral formulas, Frechet and first/second-order parameter derivatives of operator and matrix exponentials exp(t A(s)), and triangular Fubini swap identities. (28 declarations; Wilcox 1967; Moler & Van Loan 2003)
- *theorem, close match* — Establishes row-sum zero and Markov-generator properties of jump operator matrices, first and second parameter derivatives of exp(t Q(s)), closed-form two-state matrix exponentials, and noncommuting generator witnesses. (24 declarations; Kurtz 1970; Moler & Van Loan 2003)

**Sources**: [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*; [Wilcox 1967](https://doi.org/10.1063/1.1705306), *Exponential Operators and Parameter Differentiation in Quantum Physics*; [Moler & Van Loan 2003](https://doi.org/10.1137/s00361445024180), *Nineteen Dubious Ways to Compute the Exponential of a Matrix, Twenty-Five Years Later*; [Kurtz 1970](https://doi.org/10.1017/s0021900200026929), *Solutions of ordinary differential equations as limits of pure jump Markov processes*


### Two-Way CTMC Split Coupling and Bernoulli Thinning

`PaperLib.Probability.PureJumpProcess.SplitCoupling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/PureJumpProcess/SplitCoupling.lean) · 43 public theorems · 4 definitions · 782 lines

Flags: 1 formalization caveat

Universe-polymorphic two-way continuous-time Markov chain split coupling over shared finite channels and clamped Bernoulli Horvitz–Thompson thinning / importance-sampling identities under standard Lean axioms:

1. **Two-way CTMC split coupling (`splitCouplingJumpMap`, `splitCouplingRate`, `splitCouplingLaw`)**: common channel `(i, 0)` jumping jointly at rate $\min(\Phi_1, \Phi_2)$ and marginal excess channels `(i, 1)`, `(i, 2)` jumping independently at rates $\Phi_1 - \min(\Phi_1, \Phi_2)$ and $\Phi_2 - \min(\Phi_1, \Phi_2)$, with total jump rate $\sum_i \max(\Phi_{1,i}, \Phi_{2,i})$ and unconditional marginal generator consistency (`jumpOp_splitCoupling_fst`, `jumpOp_splitCoupling_snd`).
2. **Finite-state marginal semigroup intertwining**: general projection intertwining (`exp_smul_jumpOpMatrix_mulVec_comp`, `integral_jumpProcess_comp_eq_of_jumpOp`, `integral_jumpProcess_fst_eq_of_jumpOp`, `integral_jumpProcess_snd_eq_of_jumpOp`) and its specialization to `splitCouplingLaw` (`integral_splitCouplingLaw_fst`, `integral_splitCouplingLaw_snd`, `integral_splitCouplingLaw_sub`).
3. **Diagonal exact coalescence**: vanishing excess rates on the diagonal and almost-sure pathwise equality (`ae_splitCouplingLaw_diag_chain_eq`, `ae_splitCouplingLaw_diag_jumpProcess_eq`).
4. **Bernoulli thinning / Horvitz–Thompson importance sampling (`bernoulliThinPMF`)**: success probability, unbiasedness of `(if b then v / γ else 0)`, and `min 1 u` cost cap.
5. **Non-vacuity and sharpness witnesses**: concrete `Bool` flip and absorbing split couplings from `(false, true)`, unsubtracted excess-rate counterexample, and zero-probability thinning sharpness.

**Main declarations**

- `splitCouplingJumpMap`, `splitCouplingRate`, `splitCouplingLaw`, `totalJumpRate_splitCouplingRate`, `jumpOp_splitCoupling_fst`, `jumpOp_splitCoupling_snd`.
- `exp_smul_jumpOpMatrix_mulVec_comp`, `integral_jumpProcess_comp_eq_of_jumpOp`, `integral_jumpProcess_fst_eq_of_jumpOp`, `integral_jumpProcess_snd_eq_of_jumpOp`, `integral_splitCouplingLaw_fst`, `integral_splitCouplingLaw_snd`, `integral_splitCouplingLaw_sub`.
- `ae_splitCouplingLaw_diag_chain_eq`, `ae_splitCouplingLaw_diag_jumpProcess_eq`.
- `bernoulliThinPMF`, `measureReal_bernoulliThinPMF_true`, `integral_bernoulliThinPMF_indicator_one`, `integral_bernoulliThinPMF_div`, `integral_bernoulliThinPMF_div_of_nonneg`, `integral_bernoulliThinPMF_min_one_le`.
- `integral_splitCouplingLaw_boolFlip_fst`, `ae_splitCouplingLaw_boolAbsorb_coalesce`, `unsubtracted_splitCoupling_sharpness`, `integral_bernoulliThinPMF_div_zero_ne`.

**Literature-linked results**

- *theorem, close match* — Proves marginal generator preservation, finite-state expectation coupling identities, diagonal coalescence invariance, and importance-weighted Bernoulli thinning bounds for split-coupled pure-jump processes. (43 declarations; Dobrushin 1956; Kurtz 1970; Norris 1997)

**Sources**: [Þórisson 2000](https://doi.org/10.1007/978-1-4612-1236-2), *Coupling, Stationarity, and Regeneration*; [Dobrushin 1956](https://doi.org/10.1137/1101006), *Central Limit Theorem for Nonstationary Markov Chains. I*; [Kurtz 1970](https://doi.org/10.1017/s0021900200026929), *Solutions of ordinary differential equations as limits of pure jump Markov processes*; [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*


### Domain-Stopped Pure-Jump Chains and Pre-Exit Path-Law Localization

`PaperLib.Probability.PureJumpProcess.StoppedChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/PureJumpProcess/StoppedChain.lean) · 46 public theorems · 6 definitions · 951 lines

Flags: 2 formalization caveats

Domain-stopped jump maps and channel rates (`stoppedJumpMap`, `stoppedJumpRate`), finite-prefix and pre-exit trajectory stay events (`JumpChainStaysUpTo`, `JumpChainStaysBefore`), and exact pre-exit path-law localization for countable-state pure-jump Markov processes realized via `ProbabilityTheory.jumpChainLaw` under standard Lean axioms:

1. **Domain-stopped jump systems (`stoppedJumpMap`, `stoppedJumpRate`)**: freezing transitions and zeroing channel rates outside a subset `D : Set S`, together with `jumpChainLaw` invariance with respect to post-jump maps outside `D` (`jumpChainLaw_eq_of_stoppedJumpRate`, `jumpChainLaw_stoppedJumpMap_stoppedJumpRate`).
2. **Stay events and filtration measurability (`JumpChainStaysUpTo`, `JumpChainStaysBefore`)**: finite-step domain containment in `Filtration.piLE n` and continuous-time pre-exit non-explosion up to horizon `T : ℝ≥0`, partitioned by exact jump counts (`jumpChainStaysBefore_iff_exists_jumpCountAt`).
3. **Finite-prefix and pre-exit path-law localization**: congruence of `lintegral`, event probabilities, `IntegrableOn`, and Bochner integrals over `{ω | JumpChainStaysUpTo D n ω}` and `{ω | JumpChainStaysBefore D T ω}` whenever two jump systems `(Δ₁, Φ₁)` and `(Δ₂, Φ₂)` agree on `D`, specialized to point-in-time observables (`setIntegral_jumpChainStaysBefore_jumpProcess_congr`) and pathwise interval integrals (`setIntegral_jumpChainStaysBefore_intervalIntegral_congr`).
4. **Non-vacuity and sharpness witnesses**: exact pre-exit survival probability `exp (-T)` at `{0}` for the explosive `2 ^ n` pure-birth chain, contrasted with global non-explosion of its `{0}`-stopped counterpart (`jumpChainLaw_stoppedJumpRate_natExp_ne`).

**Main declarations**

- `stoppedJumpMap`, `stoppedJumpRate`, `JumpChainStaysUpTo`, `JumpChainStaysBefore`, `jumpChainStaysBefore_iff_exists_jumpCountAt`.
- `measurableSet_piLE_jumpChainStaysUpTo`, `measurableSet_jumpChainStaysUpTo`, `measurableSet_jumpChainStaysBefore`.
- `jumpChainLaw_eq_of_stoppedJumpRate`, `jumpChainLaw_stoppedJumpMap_stoppedJumpRate`.
- `setLIntegral_jumpChainStaysUpTo_congr`, `jumpChainLaw_inter_staysUpTo_eq`, `setIntegral_jumpChainStaysUpTo_congr`.
- `setLIntegral_jumpChainStaysBefore_congr`, `jumpChainLaw_jumpChainStaysBefore_eq`, `jumpChainLaw_real_jumpChainStaysBefore_eq`, `jumpChainLaw_not_jumpChainStaysBefore_eq`, `jumpChainLaw_real_not_jumpChainStaysBefore_eq`, `integrableOn_jumpChainStaysBefore_iff`, `setIntegral_jumpChainStaysBefore_congr`, `setIntegral_jumpChainStaysBefore_jumpProcess_congr`, `setIntegral_jumpChainStaysBefore_intervalIntegral_congr`.
- `jumpChainLaw_real_staysBefore_natExp_zero`, `ae_tendsto_jumpTime_stoppedJumpRate_natExp_zero`, `jumpChainLaw_stoppedJumpRate_natExp_ne`.

**Literature-linked results**

- *theorem, close match* — Establishes measurability of domain-retention events and proves exact coincidence of path-space laws, tail probabilities, and expectations on pre-exit events when jump maps and rates agree on the retention domain. (46 declarations; Meyn & Tweedie 1993; Kurtz 1970)

**Sources**: [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*; [Meyn & Tweedie 1993](https://doi.org/10.1017/s0001867800025532), *Stability of Markovian processes III: Foster–Lyapunov criteria for continuous-time processes*; [Kurtz 1970](https://doi.org/10.1017/s0021900200026929), *Solutions of ordinary differential equations as limits of pure jump Markov processes*


