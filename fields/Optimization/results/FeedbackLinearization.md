# Feedback Linearization

Area `PaperLib.Optimization.FeedbackLinearization` of DeepMind's PaperLib: 7 modules, 272 public theorems, 56 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 62 | Lie Derivatives, Nonlinear Relative Degree, and Feedback-Linearizing Coordinates |
| `BlockBrunovsky` | 21 | Multi-Input Multi-Output Block-Brunovsky Canonical Form and IOSS Lyapunov Function |
| `Brunovsky` | 55 | Brunovsky Canonical Form, Pole Placement, Routh–Hurwitz, and Separation Principle |
| `ChainedForm` | 53 | Three-State Chained Form and Li–Respondek State-Flatness Equivalence |
| `NormalForm` | 33 | Lie Brackets, Adjoint Pairing, Byrnes–Isidori Normal Form, and Zero Dynamics |
| `Stability` | 27 | Local Byrnes–Isidori Completion, Zero-Dynamics Stability, and Actuator Witness |
| `VectorRelativeDegree` | 21 | MIMO Vector Relative Degree and Input-Output Feedback Linearization |

### Lie Derivatives, Nonlinear Relative Degree, and Feedback-Linearizing Coordinates

`PaperLib.Optimization.FeedbackLinearization.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FeedbackLinearization/Basic.lean) · 62 public theorems · 12 definitions · 941 lines

Flags: 1 formalization caveat

Foundational differential-geometric control infrastructure for single-input single-output (SISO) control-affine systems $\dot{x} = f(x) + g(x) u$, $y = h(x)$ on real normed vector spaces:

1. **Lie derivatives (`Dynamics.lieDeriv`, `Dynamics.iteratedLieDeriv`)**: directional derivative $L_V \varphi(x) := D\varphi(x)[V(x)]$, algebraic and analytic calculus (`lieDeriv_const`, `lieDeriv_id`, `lieDeriv_zero_field`, `lieDeriv_clm`, `lieDeriv_add`, `lieDeriv_sub`, `lieDeriv_neg`, `lieDeriv_const_smul`, `lieDeriv_mul`, `lieDeriv_sqrt`), regularity propagation on open sets (`contDiffOn_lieDeriv`, `contDiffOn_iteratedLieDeriv`, `differentiableAt_lieDeriv`, `differentiableAt_iteratedLieDeriv_of_contDiffOn`), and the control-affine trajectory chain rule (`hasDerivAt_comp_of_hasDerivAt_add_smul`).
2. **Open-set diffeomorphisms (`Diffeomorph.ofContDiffOn`)**: constructs a $C^n$ diffeomorphism $U \simeqₘ^n⟮\mathcal{I}(\mathbb{R}, E), \mathcal{I}(\mathbb{R}, F)⟯ V$ between open subsets $U \subseteq E$ and $V \subseteq F$ from mutually inverse $C^n$ maps on $U$ and $V$, with `@[simp, grind =]` coercion evaluation lemmas `Diffeomorph.coe_ofContDiffOn_apply` and `Diffeomorph.coe_ofContDiffOn_symm_apply`.
3. **Nonlinear relative degree and feedback linearization (`Dynamics.HasNonlinearRelativeDegreeOn`, `Dynamics.normalOutputCoord`, `Dynamics.feedbackLinearizingInput`)**: relative degree $r \ge 1$ on $U \subseteq E$, uniqueness on nonempty domains (`Dynamics.HasNonlinearRelativeDegreeOn.unique`), output-derivative normal coordinates $H(x)_i = L_f^i h(x)$ ($0 \le i < r$), the decoupling-canceling linearizing input $u_{\mathrm{lin}}(x, \nu) = (L_g L_f^{r-1} h(x))^{-1}(-L_f^r h(x) + \nu)$, exact integrator-chain trajectory derivatives (`Dynamics.hasDerivAt_normalOutputCoord_lt`, `Dynamics.hasDerivAt_normalOutputCoord_last`, `Dynamics.hasDerivAt_normalOutputCoord_feedbackLinearizing`), and identification of output time derivatives with iterated Lie derivatives (`Dynamics.iteratedDeriv_comp_eq_iteratedLieDeriv_of_hasNonlinearRelativeDegreeOn`).
4. **Concrete non-vacuity and sharpness witnesses on `Fin 2 → ℝ`**: a positive relative-degree-$2$ input-output linearizing witness (including explicit diffeomorphism and trajectory verification) and a negative relative-degree-$1$ sharpness witness.

**Main declarations**

- `Dynamics.lieDeriv`, `Dynamics.lieDeriv_def`, `Dynamics.lieDeriv_const`, `Dynamics.lieDeriv_id`, `Dynamics.lieDeriv_zero_field`, `Dynamics.lieDeriv_clm`, `Dynamics.lieDeriv_add`, `Dynamics.lieDeriv_sub`, `Dynamics.lieDeriv_neg`, `Dynamics.lieDeriv_const_smul`, `Dynamics.lieDeriv_mul`, `Dynamics.lieDeriv_sqrt`, `Dynamics.contDiffOn_lieDeriv`, `Dynamics.differentiableAt_lieDeriv`, `Dynamics.hasDerivAt_comp_of_hasDerivAt_add_smul`.
- `Dynamics.iteratedLieDeriv`, `Dynamics.iteratedLieDeriv_zero`, `Dynamics.iteratedLieDeriv_succ`, `Dynamics.iteratedLieDeriv_one`, `Dynamics.iteratedLieDeriv_two`, `Dynamics.contDiffOn_iteratedLieDeriv`, `Dynamics.differentiableAt_iteratedLieDeriv_of_contDiffOn`.
- `Diffeomorph.ofContDiffOn`, `Diffeomorph.coe_ofContDiffOn_apply`, `Diffeomorph.coe_ofContDiffOn_symm_apply`.
- `Dynamics.HasNonlinearRelativeDegreeOn`, `Dynamics.hasNonlinearRelativeDegreeOn_def`, `Dynamics.hasNonlinearRelativeDegreeOn_iff`, `Dynamics.HasNonlinearRelativeDegreeOn.pos`, `Dynamics.HasNonlinearRelativeDegreeOn.lieDeriv_g_eq_zero`, `Dynamics.HasNonlinearRelativeDegreeOn.decoupling_ne_zero`, `Dynamics.HasNonlinearRelativeDegreeOn.unique`.
- `Dynamics.normalOutputCoord`, `Dynamics.feedbackLinearizingInput`, `Dynamics.hasDerivAt_normalOutputCoord_lt`, `Dynamics.hasDerivAt_normalOutputCoord_last`, `Dynamics.hasDerivAt_normalOutputCoord_feedbackLinearizing`, `Dynamics.iteratedDeriv_comp_eq_iteratedLieDeriv_of_hasNonlinearRelativeDegreeOn`.
- `Dynamics.witnessNonlinearPlantDrift`, `Dynamics.witnessNonlinearPlantInput`, `Dynamics.witnessNonlinearPlantOutput`, `Dynamics.witnessNonlinearPlant_relDegTwo`, `Dynamics.witnessNonlinearPlant_linearizes`, `Dynamics.witnessSharpRelDegOne_hasRelativeDegreeOne`, `Dynamics.witnessSharpRelDegOne_not_hasRelativeDegreeTwo`.

**Literature-linked results**

- *theorem, close match* — Leibniz and chain rules for iterated Lie derivatives, uniqueness of nonlinear relative degree, and reduction of the closed-loop output dynamics to an r-th order linear integrator chain. (58 declarations; Hunt, Su & Meyer 1983)
- *theorem, close match* — Relative-degree verification and exact input-output linearization for the concrete planar nonlinear plant and sharp degree-one counterexample. (4 declarations; Byrnes & Isidori 1991)

**Sources**: [Hunt, Su & Meyer 1983](https://doi.org/10.1109/tac.1983.1103137), *Global transformations of nonlinear systems*; [Byrnes & Isidori 1991](https://doi.org/10.1109/9.90226), *Asymptotic stabilization of minimum phase nonlinear systems*; [Sastry 1999](https://doi.org/10.1007/978-1-4757-3108-8), *Nonlinear Systems*


### Multi-Input Multi-Output Block-Brunovsky Canonical Form and IOSS Lyapunov Function

`PaperLib.Optimization.FeedbackLinearization.BlockBrunovsky` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FeedbackLinearization/BlockBrunovsky.lean) · 21 public theorems · 4 definitions · 635 lines

This module extends the single-channel integrator chain in `PaperLib.Optimization.FeedbackLinearization.Brunovsky` to general multi-input multi-output (MIMO) block-Brunovsky systems over `ℝ` indexed by `(ι : Type*) [Fintype ι] [DecidableEq ι]` with block dimensions `d : ι → ℕ`:

1. **Block-Brunovsky triple (`blockBrunovskyA`, `blockBrunovskyB`, `blockBrunovskyC`)**: block-diagonal integrator chains on `(i : ι) × Fin (d i)` with input matrix `blockBrunovskyB d` and output matrix `blockBrunovskyC d`, shift actions `blockBrunovskyA_mulVec`, `blockBrunovskyA_pow_mulVec_apply`, nilpotency `blockBrunovskyA_pow_maxDeg_eq_zero`, Kalman controllability `isControllable_blockBrunovsky`, and Kalman observability `isObservable_blockBrunovsky`.
2. **Trajectory coordinate identities and deadbeat steering**: coordinate identification `blockBrunovsky_state_coord_eq_output`, output delay formula `blockBrunovsky_output_add_relDeg_eq_input`, state-to-output-window norm bound `blockBrunovsky_state_sqNorm_le_outputWindow`, and finite-step deadbeat zeroing `blockBrunovsky_deadbeat_zero` for any horizon `L ≥ blockBrunovskyMaxDeg d`.
3. **Discrete-time IOSS quadratic Lyapunov function**: constructive existence of a symmetric positive-definite matrix `P` and constants `c₁, c₂ > 0` satisfying the `d_max`-step input-output-to-state stability (IOSS) dissipation inequality `exists_ioss_posDef_blockBrunovsky`.

**Main declarations**

- `Matrix.blockBrunovskyA`, `Matrix.blockBrunovskyA_def`, `Matrix.blockBrunovskyA_apply`, `Matrix.blockBrunovskyB`, `Matrix.blockBrunovskyB_def`, `Matrix.blockBrunovskyB_apply`, `Matrix.blockBrunovskyC`, `Matrix.blockBrunovskyC_def`, `Matrix.blockBrunovskyC_apply`, `Matrix.blockBrunovskyMaxDeg`, `Matrix.blockBrunovskyMaxDeg_def`.
- `Matrix.blockBrunovskyA_mulVec`, `Matrix.blockBrunovskyA_pow_mulVec_apply`, `Matrix.blockBrunovskyB_mulVec`, `Matrix.blockBrunovskyC_mulVec`, `Matrix.blockBrunovskyA_pow_maxDeg_eq_zero`, `Matrix.isControllable_blockBrunovsky`, `Matrix.isObservable_blockBrunovsky`.
- `Matrix.blockBrunovsky_state_coord_eq_output`, `Matrix.blockBrunovsky_output_add_relDeg_eq_input`, `Matrix.blockBrunovsky_state_sqNorm_le_outputWindow`, `Matrix.blockBrunovsky_deadbeat_zero`, `Matrix.blockBrunovsky_deadbeat_norm_sq_le`.
- `Matrix.exists_ioss_posDef_blockBrunovsky`.

**Literature-linked results**

- *theorem, exact match* — Block-shift action, nilpotency at power d_max, Kalman controllability, and Kalman observability of the multi-input multi-output block-Brunovsky canonical form. (17 declarations; Brunovský 1970)
- *theorem, close match* — Finite-window input-output state reconstruction, deadbeat zeroing, and existence of a symmetric positive-definite discrete-time IOSS Lyapunov matrix for block-Brunovsky systems. (4 declarations; Krichman, Sontag & Wang 2001)

**Sources**: [Brunovský 1970](https://openalex.org/W94433250), *A classification of linear controllable systems*; [Krichman, Sontag & Wang 2001](https://doi.org/10.1137/s0363012999365352), *Input-Output-to-State Stability*; [Brockett 2015](https://doi.org/10.1137/1.9781611973884), *Finite Dimensional Linear Systems*


### Brunovsky Canonical Form, Pole Placement, Routh–Hurwitz, and Separation Principle

`PaperLib.Optimization.FeedbackLinearization.Brunovsky` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FeedbackLinearization/Brunovsky.lean) · 55 public theorems · 7 definitions · 1,117 lines

This module develops the finite-dimensional linear control and observer theory for the `r`-th order integrator chain (Brunovsky normal form) over `ℝ`, reusing `Matrix.HasRelativeDegree`, `Matrix.IsControllable`, `Matrix.IsObservable`, `Matrix.IsHurwitzStable`, `Matrix.IsControlledLinearTrajectory`, `Matrix.IsLuenbergerObserverTrajectory`, and the `3 × 3` Routh–Hurwitz criterion from `PaperLib`:

1. **Brunovsky canonical matrices (`brunovskyA`, `brunovskyB`, `brunovskyC`, `brunovskyBCol`, `brunovskyCRow`)**: shift action `brunovskyA_mulVec`, Krylov powers `(A ^ k) *ᵥ b`, exact Markov parameters `markovParam_brunovsky`, relative degree `r` (`hasRelativeDegree_brunovsky`), Kalman controllability (`isControllable_brunovsky`), and Kalman observability (`isObservable_brunovsky`).
2. **Closed-loop state-feedback and Luenberger observer matrices**: `brunovskyStateFeedbackMatrix r K := brunovskyA r - vecMulVec (brunovskyB r) K` and `brunovskyObserverMatrix r L := brunovskyA r - vecMulVec L (brunovskyC r)`, together with the transpose-reversal conjugacy `transpose_brunovskyObserverMatrix_reindex`.
3. **Exact characteristic polynomials**: `charpoly_brunovskyStateFeedbackMatrix` and `charpoly_brunovskyObserverMatrix` for all `r : ℕ`.
4. **Arbitrary pole placement and Hurwitz stabilization**: unique gain synthesis realizing any monic polynomial of degree `r` (`existsUnique_brunovskyStateFeedback_charpoly_eq`, `existsUnique_brunovskyObserver_charpoly_eq`), arbitrary pole placement (`exists_brunovskyStateFeedback_poles`, `exists_brunovskyObserver_poles`), general-degree Hurwitz stabilization (`isHurwitzStable_of_charpoly_eq`, `exists_brunovskyStateFeedback_isHurwitzStable`, `exists_brunovskyObserver_isHurwitzStable`), real negative spectrum specialization, and standalone state-feedback setpoint tracking (`hasDerivAt_brunovskyTrackingError`, `exists_exp_decay_brunovskyTrackingError`, `tendsto_brunovskyTrackingError`, `tendsto_brunovskyOutputTracking_of_stateFeedback`).
5. **Exact `r = 3` Routh–Hurwitz criteria**: `isHurwitzStable_brunovskyStateFeedback_fin_three_iff` and `isHurwitzStable_brunovskyObserver_fin_three_iff`.
6. **General separation principle and coupled Brunovsky convergence**: block upper-triangular Hurwitz separation `isHurwitzStable_fromBlocks_zero₂₁_iff` via `Matrix.charpoly_fromBlocks_zero₂₁`, the coupled observer-feedback error ODE `hasDerivAt_coupledError_of_brunovskyObserverFeedback` (and setpoint-tracking counterpart), uniform exponential decay `exists_exp_decay_coupled_brunovsky`, and asymptotic convergence `tendsto_zero_coupled_brunovsky`.
7. **Concrete `Fin 3` witnesses**: positive triple-pole `-2` witnesses (`K = ![8, 12, 6]`, `L = ![6, 12, 8]`) and sharpness counterexamples (Hopf boundary `![1, 1, 1]`, strict Hopf violation `![2, 1, 1]`, and zero gain `0`).

**Main declarations**

- `Matrix.brunovskyA`, `Matrix.brunovskyA_def`, `Matrix.brunovskyA_apply`, `Matrix.brunovskyB`, `Matrix.brunovskyB_def`, `Matrix.brunovskyB_apply`, `Matrix.brunovskyC`, `Matrix.brunovskyC_def`, `Matrix.brunovskyC_apply`, `Matrix.brunovskyBCol`, `Matrix.brunovskyBCol_def`, `Matrix.brunovskyBCol_apply`, `Matrix.brunovskyCRow`, `Matrix.brunovskyCRow_def`, `Matrix.brunovskyCRow_apply`, `Matrix.brunovskyA_mulVec`, `Matrix.brunovskyA_pow_mulVec_apply`, `Matrix.brunovskyA_mulVec_eq_zero_of_tail_zero`, `Matrix.brunovskyA_pow_mulVec_brunovskyB`, `Matrix.brunovskyA_pow_mulVec_brunovskyB_of_lt`, `Matrix.brunovskyA_pow_mulVec_brunovskyB_of_le`, `Matrix.markovParam_brunovsky`, `Matrix.hasRelativeDegree_brunovsky`, `Matrix.isControllable_brunovsky`, `Matrix.isObservable_brunovsky`.
- `Matrix.brunovskyStateFeedbackMatrix`, `Matrix.brunovskyStateFeedbackMatrix_def`, `Matrix.brunovskyStateFeedbackMatrix_apply`, `Matrix.brunovskyObserverMatrix`, `Matrix.brunovskyObserverMatrix_def`, `Matrix.brunovskyObserverMatrix_apply`, `Matrix.transpose_brunovskyObserverMatrix_reindex`, `Matrix.transpose_brunovskyStateFeedbackMatrix_reindex`.
- `Matrix.charpoly_brunovskyStateFeedbackMatrix`, `Matrix.charpoly_brunovskyObserverMatrix`.
- `Matrix.existsUnique_brunovskyStateFeedback_charpoly_eq`, `Matrix.existsUnique_brunovskyObserver_charpoly_eq`, `Matrix.exists_brunovskyStateFeedback_poles`, `Matrix.exists_brunovskyObserver_poles`, `Matrix.isHurwitzStable_of_charpoly_eq`, `Matrix.exists_brunovskyStateFeedback_isHurwitzStable`, `Matrix.exists_brunovskyObserver_isHurwitzStable`, `Matrix.isHurwitzStable_of_charpoly_eq_prod_sub`, `Matrix.spectrum_eq_range_of_charpoly_eq_prod_sub`, `Matrix.exists_brunovskyStateFeedback_isHurwitzStable_of_neg`, `Matrix.exists_brunovskyObserver_isHurwitzStable_of_neg`, `Matrix.hasDerivAt_brunovskyTrackingError`, `Matrix.exists_exp_decay_brunovskyTrackingError`, `Matrix.tendsto_brunovskyTrackingError`, `Matrix.tendsto_brunovskyOutputTracking_of_stateFeedback`.
- `Matrix.isHurwitzStable_brunovskyStateFeedback_fin_three_iff`, `Matrix.isHurwitzStable_brunovskyObserver_fin_three_iff`.
- `Matrix.isHurwitzStable_fromBlocks_zero₂₁_iff`, `Matrix.isHurwitzStable_fromBlocks_zero₁₂_iff`, `Matrix.hasDerivAt_coupledError_of_brunovskyObserverFeedback`, `Matrix.exists_exp_decay_coupled_brunovsky`, `Matrix.tendsto_zero_coupled_brunovsky`, `Matrix.hasDerivAt_coupledTrackingError_of_brunovskyObserverFeedback`, `Matrix.exists_exp_decay_coupled_tracking_brunovsky`, `Matrix.tendsto_coupled_tracking_brunovsky`.
- `Matrix.exists_fin_three_brunovsky_triple_pole_witness`, `Matrix.exists_fin_three_brunovsky_sharpness_witnesses`.

**Literature-linked results**

- *theorem, close match* — Markov parameters, relative degree, Kalman controllability and observability, transpose duality, and exact characteristic-polynomial coefficient assignment for Brunovsky canonical systems. (33 declarations; Brunovský 1970)
- *theorem, close match* — Hurwitz pole placement, Routh-Hurwitz third-order stability criterion, observer-controller separation principle, and exponential tracking-error decay for Brunovsky integrator chains. (22 declarations; Byrnes & Isidori 1991)

**Sources**: [Brunovský 1970](https://openalex.org/W94433250), *A classification of linear controllable systems*; [Byrnes & Isidori 1991](https://doi.org/10.1109/9.90226), *Asymptotic stabilization of minimum phase nonlinear systems*; [Brockett 2015](https://doi.org/10.1137/1.9781611973884), *Finite Dimensional Linear Systems*


### Three-State Chained Form and Li–Respondek State-Flatness Equivalence

`PaperLib.Optimization.FeedbackLinearization.ChainedForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FeedbackLinearization/ChainedForm.lean) · 53 public theorems · 10 definitions · 1,475 lines

Differential-geometric theory of two-input driftless control-affine systems $\dot{x} = u_0 g_1(x) + u_1 g_2(x)$ and local equivalence to the canonical three-state chained form on real normed vector spaces, following Murray and Sastry (*IEEE Trans. Autom. Control* 38, 700–716, 1993), Martin and Rouchon (*Math. Control Signals Systems* 7, 235–254, 1994), Li and Respondek (*IFAC Proceedings Volumes* 43, 683–688, 2010), and Nijmeijer and van der Schaft (*Nonlinear Dynamical Control Systems*, Springer, 1990).

**Main declarations**

- `Dynamics.driftlessTwoInput`, `Dynamics.driftlessTwoInput_def`, `Dynamics.driftlessTwoInput_apply`, `Dynamics.hasDerivAt_comp_driftlessTwoInput`, `Dynamics.IsSecondInputDecoupledOn`, `Dynamics.isSecondInputDecoupledOn_def`, `Dynamics.isSecondInputDecoupledOn_iff`, `Dynamics.hasDerivAt_output_of_isSecondInputDecoupledOn`, `Dynamics.lieDeriv_second_lieDeriv_first_eq_neg_lieBracket`.
- `Dynamics.flatnessLieMatrix`, `Dynamics.flatnessLieMatrix_def`, `Dynamics.flatnessLieMatrix_apply_zero`, `Dynamics.flatnessLieMatrix_apply_one`, `Dynamics.det_flatnessLieMatrix_eq`, `Dynamics.lieDeriv_second_slope_eq_neg_det_div_sq`.
- `Dynamics.chainedFormField₁`, `Dynamics.chainedFormField₁_def`, `Dynamics.chainedFormField₁_apply_zero`, `Dynamics.chainedFormField₁_apply_one`, `Dynamics.chainedFormField₁_apply_two`, `Dynamics.chainedFormField₂`, `Dynamics.chainedFormField₂_def`, `Dynamics.chainedFormField₂_apply_zero`, `Dynamics.chainedFormField₂_apply_one`, `Dynamics.chainedFormField₂_apply_two`, `Dynamics.chainedFormOutput`, `Dynamics.lieBracket_chainedFormField`, `Dynamics.isSecondInputDecoupledOn_chainedForm`, `Dynamics.lieDeriv_chainedFormField₁_output_zero`, `Dynamics.lieDeriv_chainedFormField₁_output_one`, `Dynamics.lieDeriv_chainedFormField₂_output_zero`, `Dynamics.lieDeriv_chainedFormField₂_output_one`, `Dynamics.lieDeriv_lieBracket_chainedForm_output_zero`, `Dynamics.lieDeriv_lieBracket_chainedForm_output_one`, `Dynamics.det_flatnessLieMatrix_chainedForm`.
- `Dynamics.IsLiRespondekFlatOutputAt`, `Dynamics.IsChainedFormEquivalentAt`, `Dynamics.isLiRespondekFlatOutputAt_iff_det_ne_zero`, `Dynamics.isChainedFormEquivalentAt_of_det_ne_zero`, `Dynamics.det_ne_zero_of_isChainedFormEquivalentAt`, `Dynamics.isChainedFormEquivalentAt_iff_det_ne_zero`, `Dynamics.isChainedFormEquivalentAt_iff_isLiRespondekFlatOutputAt`.
- `Dynamics.involutiveTwoInputField₁`, `Dynamics.involutiveTwoInputField₁_def`, `Dynamics.isLiRespondekFlatOutputAt_chainedForm`, `Dynamics.isChainedFormEquivalentAt_chainedForm`, `Dynamics.involutiveTwoInput_sharpness`.

**Literature-linked results**

- *theorem, close match* — Lie-bracket nonholonomy of the canonical chained form, local diffeomorphic equivalence to chained form, and Frobenius obstruction for involutive two-input driftless distributions. (39 declarations; Martin & Rouchon 1994)
- *theorem, close match* — Determinant criterion on the flatness Lie matrix characterizing flat outputs and local equivalence to the three-dimensional chained form. (14 declarations; van Nieuwstadt, Rathinam & Murray 1998)

**Sources**: [Martin & Rouchon 1994](https://doi.org/10.1007/bf01212271), *Feedback linearization and driftless systems*; [van Nieuwstadt, Rathinam & Murray 1998](https://doi.org/10.1137/s0363012995274027), *Differential Flatness and Absolute Equivalence of Nonlinear Control Systems*; [Sastry 1999](https://doi.org/10.1007/978-1-4757-3108-8), *Nonlinear Systems*


### Lie Brackets, Adjoint Pairing, Byrnes–Isidori Normal Form, and Zero Dynamics

`PaperLib.Optimization.FeedbackLinearization.NormalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FeedbackLinearization/NormalForm.lean) · 33 public theorems · 8 definitions · 969 lines

Normal-form differential-geometric theory for single-input single-output (SISO) control-affine systems $\dot{x} = f(x) + g(x) u$, $y = h(x)$ on real normed vector spaces, complementing `PaperLib.Optimization.FeedbackLinearization.Basic` and `PaperLib.Optimization.FeedbackLinearization.Brunovsky`:

1. **Lie brackets and commutator identity (`Dynamics.lieBracket`)**: $[X, Y](x) := DY(x)[X(x)] - DX(x)[Y(x)]$, skew-symmetry, regularity propagation on open sets (`Dynamics.contDiffOn_lieBracket`), and the commutator identity $L_X(L_Y \varphi) - L_Y(L_X \varphi) = L_{[X, Y]} \varphi$ (`Dynamics.lieDeriv_lieBracket_eq`).
2. **Iterated adjoint vector fields and the Adjoint Pairing Lemma (`Dynamics.adIterated`)**: $\mathrm{ad}_f^0 g = g$, $\mathrm{ad}_f^{m+1} g = [f, \mathrm{ad}_f^m g]$, open-set regularity propagation (`Dynamics.contDiffOn_adIterated`), and the triangular pairing identities $L_{\mathrm{ad}_f^m g}(L_f^i h) = 0$ for $m + i < r - 1$ (`Dynamics.lieDeriv_adIterated_iteratedLieDeriv_eq_zero`) and $L_{\mathrm{ad}_f^m g}(L_f^i h) = (-1)^m L_g L_f^{r-1} h$ for $m + i = r - 1$ (`Dynamics.lieDeriv_adIterated_iteratedLieDeriv_eq_decoupling`).
3. **Linear independence of output differentials and relative degree bound**: at every $x \in U$, the covectors $\{D(L_f^i h)(x)\}_{0 \le i < r}$ are linearly independent over $\mathbb{R}$ (`Dynamics.linearIndependent_fderiv_iteratedLieDeriv`), forcing $r \le \dim_{\mathbb{R}} E$ whenever $E$ is finite-dimensional and $U$ is nonempty (`Dynamics.relDeg_le_finrank`).
4. **Byrnes–Isidori normal form, diffeomorphism equivalence, and zero dynamics**: inverse-chain cancellation for $C^n$ open-set diffeomorphisms ($n \ge 1$) (`Dynamics.fderiv_comp_diffeomorph_symm`, `Dynamics.fderiv_diffeomorph_comp_symm`), forward pushforward and converse pullback of trajectories between $\dot{x} = f(x) + g(x)u$ and the Byrnes–Isidori normal form $(\dot{\eta}, \dot{z})$ (`Dynamics.hasDerivAt_normalForm_of_diffeomorph`, `Dynamics.hasDerivAt_of_normalForm_diffeomorph`, `Dynamics.hasDerivAt_iff_normalForm_diffeomorph`), normal-form decoupling under `feedbackLinearizingInput` (`Dynamics.hasDerivAt_normalForm_feedbackLinearizing`), and output-zeroing zero-dynamics invariance (`Dynamics.hasDerivAt_zero_of_zeroDynamics`, `Dynamics.isConst_of_zeroDynamics`).
5. **Concrete internal-stability separation witnesses on `Fin 2 → ℝ`**: a nonminimum-phase witness ($\dot{\eta} = \eta + z_0$, $\dot{z}_0 = u$, $y = z_0$) whose zero-output trajectory maintains $y(t) \equiv 0$ while $|\eta(t)| = |\eta_0| e^t \to +\infty$ for $\eta_0 \neq 0$, contrasted with a minimum-phase witness ($\dot{\eta} = -\eta + z_0$, $\dot{z}_0 = u$, $y = z_0$) where $\eta(t) = \eta_0 e^{-t} \to 0$.

**Main declarations**

- `Dynamics.lieBracket`, `Dynamics.lieBracket_def`, `Dynamics.lieBracket_self`, `Dynamics.lieBracket_skew`, `Dynamics.lieBracket_zero_left`, `Dynamics.lieBracket_zero_right`, `Dynamics.contDiffOn_lieBracket`, `Dynamics.lieDeriv_lieBracket_eq`.
- `Dynamics.adIterated`, `Dynamics.adIterated_def`, `Dynamics.adIterated_zero`, `Dynamics.adIterated_succ`, `Dynamics.adIterated_one`, `Dynamics.contDiffOn_adIterated`, `Dynamics.lieDeriv_adIterated_iteratedLieDeriv_eq_zero`, `Dynamics.lieDeriv_adIterated_iteratedLieDeriv_eq_decoupling`.
- `Dynamics.linearIndependent_fderiv_iteratedLieDeriv`, `Dynamics.relDeg_le_finrank`.
- `Dynamics.contDiffAt_of_diffeomorph`, `Dynamics.differentiableAt_of_diffeomorph`, `Dynamics.fderiv_comp_diffeomorph_symm`, `Dynamics.fderiv_diffeomorph_comp_symm`, `Dynamics.differentiableAt_normalForm_of_diffeomorph`, `Dynamics.hasDerivAt_normalForm_of_differentiableAt`, `Dynamics.hasDerivAt_normalForm_of_diffeomorph`, `Dynamics.hasDerivAt_of_normalForm_diffeomorph`, `Dynamics.hasDerivAt_iff_normalForm_diffeomorph`, `Dynamics.hasDerivAt_normalForm_feedbackLinearizing`, `Dynamics.hasDerivAt_normalForm_feedbackLinearizing_of_diffeomorph`, `Dynamics.hasDerivAt_zero_of_zeroDynamics`, `Dynamics.isConst_of_zeroDynamics`.
- `Dynamics.witnessNonminPhaseDrift`, `Dynamics.witnessMinPhaseDrift`, `Dynamics.witnessInternalInput`, `Dynamics.witnessInternalOutput`, `Dynamics.witnessInternalCoord`, `Dynamics.witnessNormalDiffeomorph`, `Dynamics.witnessNonminPhase_relDegOne`, `Dynamics.witnessMinPhase_relDegOne`, `Dynamics.witnessNonminPhase_normalForm_and_divergence`, `Dynamics.witnessMinPhase_normalForm_and_convergence`.

**Literature-linked results**

- *theorem, close match* — Skew-symmetry and commutator identity for the Lie bracket, adjoint pairing formulas for relative degree, linear independence of normal differentials, and upper bound r &lt;= dim E. (16 declarations; Respondek 1985)
- *theorem, exact match* — Transformation of nonlinear systems into Byrnes-Isidori normal form, zero-dynamics invariance, and minimum-phase convergence versus non-minimum-phase divergence. (17 declarations; Byrnes & Isidori 1991)

**Sources**: [Byrnes & Isidori 1991](https://doi.org/10.1109/9.90226), *Asymptotic stabilization of minimum phase nonlinear systems*; [Respondek 1985](https://doi.org/10.4064/-14-1-453-467), *Geometric methods in linearization of control systems*; [Haddad & Chellaboina 2008](https://doi.org/10.1515/9781400841042), *Nonlinear Dynamical Systems and Control*


### Local Byrnes–Isidori Completion, Zero-Dynamics Stability, and Actuator Witness

`PaperLib.Optimization.FeedbackLinearization.Stability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FeedbackLinearization/Stability.lean) · 27 public theorems · 8 definitions · 1,412 lines

Local differential-geometric completion to Byrnes–Isidori normal form, continuous-time Lyapunov matrix stability for zero dynamics, and the 4-dimensional square-root actuator normal-form witness, completing `PaperLib.Optimization.FeedbackLinearization.NormalForm`:

1. **Local Byrnes–Isidori completion and full-state feedback linearization**:
- Full-state case $r = \dim_{\mathbb{R}} E$: invertibility of $DH(x)$ at every $x \in U$ (`Dynamics.fderiv_normalOutputCoord_bijective_of_finrank_eq`) and local $C^m$ diffeomorphism realization (`Dynamics.exists_diffeomorph_normalOutputCoord_of_finrank_eq`).
- General completion $r \le \dim_{\mathbb{R}} E$: annihilator hyperplane extension (`Dynamics.exists_annihilator_extension_bijective`), local affine $C^m$ normal-form completion (`Dynamics.exists_diffeomorph_normalForm_local`), and flow-box normal-form completion satisfying $L_g T \equiv 0$ on $U_0$ (`Dynamics.exists_diffeomorph_normalForm_flowBox`, with $C^1$ specialization for $C^r$ data `Dynamics.exists_diffeomorph_normalForm_flowBox_of_contDiffOn`).
2. **Zero-dynamics local exponential stability**:
- Construction of a symmetric positive-definite Lyapunov matrix $P$ solving $P Q_0 + Q_0^\top P = -I$ from a Hurwitz-stable matrix $Q_0$ (`Dynamics.exists_posDef_lyapunovMatrix_of_isHurwitzStable`).
- Quadratic Lyapunov decrease along zero-dynamics trajectories $\dot{\eta} = q_0(\eta)$ near $0$ (`Dynamics.hasDerivAt_lyapunovMatrix_le_of_zeroDynamics`, `Dynamics.exists_ball_lyapunov_expDecay_of_zeroDynamics`), plus general finite-dimensional normed-space local exponential stability (`Dynamics.exists_localExpDecay_of_zeroDynamics_isHurwitzStable`).
3. **4D square-root actuator normal-form witness**:
- Open half-space domain `Dynamics.sqrtActuatorDomain`, target domain `Dynamics.sqrtActuatorTarget`, dynamics `Dynamics.sqrtActuatorDrift` and `Dynamics.sqrtActuatorInput`, output `Dynamics.sqrtActuatorOutput`, internal state `Dynamics.sqrtActuatorInternal`, and global $C^\infty$ diffeomorphism `Dynamics.sqrtActuatorNormalDiffeo`.
- Verification of relative degree $r = 3 < 4$ (`Dynamics.sqrtActuator_relDegThree`), exact internal dynamics $\dot{\eta} = \frac{T_0}{T_1} z_1$ and zero-dynamics constancy (`Dynamics.sqrtActuator_internalDynamics`), and an explicit numerical witness (`Dynamics.sqrtActuator_concrete_witness`).

**Main declarations**

- `Dynamics.fderiv_normalOutputCoord_bijective_of_finrank_eq`, `Dynamics.exists_diffeomorph_normalOutputCoord_of_finrank_eq`, `Dynamics.exists_annihilator_extension_bijective`, `Dynamics.exists_diffeomorph_normalForm_local`, `Dynamics.exists_diffeomorph_normalForm_flowBox`, `Dynamics.exists_diffeomorph_normalForm_flowBox_of_contDiffOn`.
- `Dynamics.exists_posDef_lyapunovMatrix_of_isHurwitzStable`, `Dynamics.hasDerivAt_lyapunovMatrix_le_of_zeroDynamics`, `Dynamics.exists_ball_lyapunov_expDecay_of_zeroDynamics`, `Dynamics.exists_localExpDecay_of_zeroDynamics_isHurwitzStable`.
- `Dynamics.sqrtActuatorDomain`, `Dynamics.sqrtActuatorTarget`, `Dynamics.sqrtActuatorDrift`, `Dynamics.sqrtActuatorInput`, `Dynamics.sqrtActuatorOutput`, `Dynamics.sqrtActuatorInternal`, `Dynamics.sqrtActuatorNormalDiffeo`, `Dynamics.sqrtActuator_relDegThree`, `Dynamics.sqrtActuator_internalDynamics`, `Dynamics.sqrtActuator_concrete_witness`.

**Literature-linked results**

- *theorem, close match* — Local inverse-function diffeomorphism for full relative degree r = n and flow-box normal-form coordinate completion when L_g eta = 0. (7 declarations; Hunt, Su & Meyer 1983)
- *theorem, exact match* — Continuous Lyapunov equation for Hurwitz matrices, local exponential decay of nonlinear zero dynamics with Hurwitz linearization, and concrete 4D relative-degree-three minimum-phase witness. (20 declarations; Byrnes & Isidori 1991)

**Sources**: [Byrnes & Isidori 1991](https://doi.org/10.1109/9.90226), *Asymptotic stabilization of minimum phase nonlinear systems*; [Hunt, Su & Meyer 1983](https://doi.org/10.1109/tac.1983.1103137), *Global transformations of nonlinear systems*; [Haddad & Chellaboina 2008](https://doi.org/10.1515/9781400841042), *Nonlinear Dynamical Systems and Control*


### MIMO Vector Relative Degree and Input-Output Feedback Linearization

`PaperLib.Optimization.FeedbackLinearization.VectorRelativeDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FeedbackLinearization/VectorRelativeDegree.lean) · 21 public theorems · 7 definitions · 510 lines

Flags: 1 formalization caveat

Differential-geometric control infrastructure for square multi-input multi-output (MIMO) control-affine systems $\dot{x} = f(x) + \sum_{j : \mathrm{Fin}\, p} u_j g_j(x)$, $y_i = h_i(x)$ on real normed vector spaces `E : Type*`:

1. **Decoupling matrix and drift derivative vector (`Dynamics.decouplingMatrix`, `Dynamics.driftIteratedVector`)**: the $p \times p$ interaction matrix $A(x)_{i,j} = L_{g_j} L_f^{r_i - 1} h_i(x)$ and drift vector $b(x)_i = L_f^{r_i} h_i(x)$.
2. **Vector relative degree (`Dynamics.HasVectorRelativeDegreeOn`)**: positivity $r_i > 0$, vanishing $L_{g_j} L_f^k h_i(x) = 0$ on $U$ for all $k < r_i - 1$, and invertibility `IsUnit (decouplingMatrix f g h r x)` on $U$, together with monotonicity, uniqueness on nonempty domains (`Dynamics.HasVectorRelativeDegreeOn.unique`), and open-neighborhood persistence of nonsingularity (`Dynamics.exists_isOpen_isUnit_decouplingMatrix`).
3. **MIMO feedback linearization (`Dynamics.mimoFeedbackLinearizingInput`)**: exact cancellation identity `Dynamics.mimoFeedbackLinearizingInput_identity` and closed-loop output time-derivative decoupling `Dynamics.iteratedDeriv_comp_eq_iteratedLieDeriv_of_hasVectorRelativeDegreeOn`, `Dynamics.iteratedDeriv_comp_last_of_hasVectorRelativeDegreeOn`, and `Dynamics.iteratedDeriv_comp_mimoFeedbackLinearizing`.
4. **Concrete non-vacuity and sharpness witnesses on `Fin 3 → ℝ`**: a 2-input 2-output system with vector relative degree `(2, 1)` on `{x | x 1 ≠ 0}` and a negative sharpness witness at `x 1 = 0`.

**Main declarations**

- `Dynamics.decouplingMatrix`, `Dynamics.decouplingMatrix_def`, `Dynamics.decouplingMatrix_apply`, `Dynamics.driftIteratedVector`, `Dynamics.driftIteratedVector_def`, `Dynamics.driftIteratedVector_apply`.
- `Dynamics.HasVectorRelativeDegreeOn`, `Dynamics.hasVectorRelativeDegreeOn_def`, `Dynamics.hasVectorRelativeDegreeOn_iff`, `Dynamics.HasVectorRelativeDegreeOn.pos`, `Dynamics.HasVectorRelativeDegreeOn.lieDeriv_g_eq_zero`, `Dynamics.HasVectorRelativeDegreeOn.isUnit_decouplingMatrix`, `Dynamics.HasVectorRelativeDegreeOn.det_decouplingMatrix_ne_zero`, `Dynamics.HasVectorRelativeDegreeOn.mono`, `Dynamics.HasVectorRelativeDegreeOn.unique`, `Dynamics.exists_isOpen_isUnit_decouplingMatrix`.
- `Dynamics.mimoFeedbackLinearizingInput`, `Dynamics.mimoFeedbackLinearizingInput_def`, `Dynamics.mimoFeedbackLinearizingInput_identity`, `Dynamics.iteratedDeriv_comp_eq_iteratedLieDeriv_of_hasVectorRelativeDegreeOn`, `Dynamics.iteratedDeriv_comp_last_of_hasVectorRelativeDegreeOn`, `Dynamics.iteratedDeriv_comp_mimoFeedbackLinearizing`.
- `Dynamics.witnessMimoDrift`, `Dynamics.witnessMimoInput`, `Dynamics.witnessMimoOutput`, `Dynamics.witnessMimo_hasVectorRelativeDegreeOn`, `Dynamics.witnessMimo_linearizes`, `Dynamics.witnessMimoSharp_not_hasVectorRelativeDegreeOn`.
- Following A. Isidori, *Nonlinear Control Systems*, 3rd ed., Springer, 1995, Section 5.1 (Definition 5.1.1 and Proposition 5.1.2):
- `\label{def:fl-vector-relative-degree}`: `Dynamics.decouplingMatrix`, `Dynamics.driftIteratedVector`, `Dynamics.HasVectorRelativeDegreeOn`, `Dynamics.mimoFeedbackLinearizingInput`.
- `\label{prop:fl-vector-rel-deg-properties}`: `Dynamics.HasVectorRelativeDegreeOn.mono`, `Dynamics.HasVectorRelativeDegreeOn.unique`, `Dynamics.exists_isOpen_isUnit_decouplingMatrix`, `Dynamics.mimoFeedbackLinearizingInput_identity`.
- `\label{thm:fl-mimo-io-linearization}`: `Dynamics.iteratedDeriv_comp_eq_iteratedLieDeriv_of_hasVectorRelativeDegreeOn`, `Dynamics.iteratedDeriv_comp_last_of_hasVectorRelativeDegreeOn`, `Dynamics.iteratedDeriv_comp_mimoFeedbackLinearizing`.
- `\label{rem:fl-mimo-witnesses}`: `Dynamics.witnessMimo_hasVectorRelativeDegreeOn`, `Dynamics.witnessMimo_linearizes`, `Dynamics.witnessMimoSharp_not_hasVectorRelativeDegreeOn`.

**Literature-linked results**

- *theorem, close match* — Characterization and uniqueness of MIMO vector relative degree, nonvanishing determinant of the decoupling matrix, and openness of the nonsingular locus. (17 declarations; Hirschorn 1979)
- *theorem, close match* — Exact input-output decoupling of multi-input multi-output nonlinear systems into independent linear integrator chains and singular-decoupling counterexample. (4 declarations; Nijmeijer & Respondek 1988)

**Sources**: [Nijmeijer & Respondek 1988](https://doi.org/10.1109/9.14420), *Dynamic input-output decoupling of nonlinear control systems*; [Hirschorn 1979](https://doi.org/10.1109/tac.1979.1102181), *Invertibility of multivariable nonlinear control systems*; [Sastry 1999](https://doi.org/10.1007/978-1-4757-3108-8), *Nonlinear Systems*


