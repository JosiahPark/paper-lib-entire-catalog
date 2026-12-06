# Linear Quadratic Gaussian

Area `PaperLib.Probability.LinearQuadraticGaussian` of DeepMind's PaperLib: 12 modules, 447 public theorems, 59 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 72 | Finite-Horizon LQG Moments, Riccati Decoupling, and Predictor Kalman Bounds |
| `LinearItoMoment` | 30 | Vector Cross-Moments, $C^1$-Quadratic Expectations, and Lyapunov–Itô Equations |
| `LinearItoSDE` | 43 | Vector Multi-Brownian Itô Processes, Linear SDEs, and $L^2$ Grönwall Uniqueness |
| `LinearLyapODE` | 10 | Backward Carathéodory Linear Lyapunov–Itô Matrix ODEs |
| `NonAnticipatingL2` | 66 | Half-Line Non-Anticipating $L^2_w$ Spaces, Steklov Predictable Isometry, and Control Drift Bounds |
| `Picard` | 17 | Global Strong Existence for Linear Multi-Brownian Itô SDEs via Picard Iteration |
| `Sensorimotor` | 87 | Coupled Multiplicative-Noise Sensorimotor LQG Control and Estimation |
| `StochasticRiccati` | 46 | Continuous-Time Stochastic Control Riccati Differential Equations |
| `StochasticRiccatiBellman` | 8 | Bellman–Kalaba Monotone Policy Iteration for Stochastic Riccati ODEs |
| `StochasticRiccatiExistence` | 8 | Global Existence, Uniqueness, and Comparison for Continuous-Time Stochastic Riccati ODEs |
| `TimeItoQuad` | 13 | AC Time-Varying Matrix Quadratic Itô Formulas |
| `TimeVaryingObservability` | 47 | Time-Varying Observability, Kalman–Riccati Monotonicity, and Bounded Error Covariance |

### Finite-Horizon LQG Moments, Riccati Decoupling, and Predictor Kalman Bounds

`PaperLib.Probability.LinearQuadraticGaussian.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LinearQuadraticGaussian/Basic.lean) · 72 public theorems · 8 definitions · 1,187 lines

Flags: 1 formalization caveat

Reusable Layer 3 foundations for finite-horizon linear-quadratic-Gaussian (LQG) control and predictor-form Kalman filtering, built directly on `Matrix.lqrControlHessian`, `Matrix.lqrGain`, `Matrix.riccatiStep`, `Matrix.riccatiIter`, `ProbabilityTheory.kalmanInnovCov`, `ProbabilityTheory.kalmanFilterGain`, `ProbabilityTheory.kalmanCovarianceStep`, `ProbabilityTheory.vecMean`, `ProbabilityTheory.vecCov`, `ProbabilityTheory.IsVecUncorrelated`, `ProbabilityTheory.ensembleMean`, and `ProbabilityTheory.ensembleCovarianceMatrix`:

1. **Vector raw second moments, cross-covariance, and quadratic expectations**: raw second-moment matrix `ProbabilityTheory.vecSecondMoment`, algebraic mean-covariance decomposition `ProbabilityTheory.secondMomentMatrix`, the expectation identity $\mathbb{E}[X^\top Q X] = \mathrm{tr}(Q\,\mathrm{Cov}(X)) + \mathbb{E}[X]^\top Q \mathbb{E}[X]$, and cross-covariance `ProbabilityTheory.vecCrossCov` with block-matrix assembly.
2. **Unbiasedness of Bessel-corrected ensemble moments**: mean unbiasedness `ProbabilityTheory.vecMean_ensembleMean` and covariance unbiasedness `ProbabilityTheory.integral_ensembleCovarianceMatrix` for pairwise uncorrelated ensembles of size $K \ge 2$.
3. **Time-varying finite-horizon LQR recursion, scaling invariance, and block decoupling**: scalar-scaling identities for matrix inverses, LQR gains, and Riccati steps; backward time-varying cost-to-go recursion `ProbabilityTheory.lqrCostToGoTV` linked to `Matrix.riccatiIter`; and block-diagonal decoupling under independent nonzero scalar rescaling.
4. **Predictor Kalman filter recursion, trace optimality, and observation-noise compensation**: predictor gain `ProbabilityTheory.predictorKalmanGain`, time-varying error covariance `ProbabilityTheory.predictorKalmanCovTV`, candidate-gain completion of squares, Loewner and unique trace optimality, `ProbabilityTheory.posSemidef_predictorKalmanNoise_le`, and the sharp scalar quarter bound.
5. **Stacked closed-loop transition matrix**: `ProbabilityTheory.closedLoopTransitionMatrix`, proving invariance of the mean diagonal and separation of the estimation error.

**Main declarations**

- `ProbabilityTheory.vecSecondMoment`, `ProbabilityTheory.secondMomentMatrix`, `ProbabilityTheory.vecSecondMoment_eq_secondMomentMatrix`, `ProbabilityTheory.integral_dotProduct_mulVec_eq_trace_vecSecondMoment`, `ProbabilityTheory.integral_dotProduct_mulVec_eq_trace_add`, `ProbabilityTheory.vecCrossCov`, `ProbabilityTheory.vecCov_sum_eq_fromBlocks`.
- `ProbabilityTheory.vecMean_ensembleMean`, `ProbabilityTheory.integral_ensembleCovarianceMatrix`.
- `ProbabilityTheory.matrix_inv_smul_real`, `ProbabilityTheory.lqrControlHessian_smul`, `ProbabilityTheory.lqrGain_smul`, `ProbabilityTheory.riccatiStep_smul`, `ProbabilityTheory.lqrCostToGoTV`, `ProbabilityTheory.posSemidef_lqrCostToGoTV`, `ProbabilityTheory.isSymm_lqrCostToGoTV`, `ProbabilityTheory.lqrCostToGoTV_smul`, `ProbabilityTheory.lqrCostToGoTV_const_eq_riccatiIter`, `ProbabilityTheory.lqrGain_fromBlocks`, `ProbabilityTheory.riccatiStep_fromBlocks`, `ProbabilityTheory.lqrCostToGoTV_fromBlocks`, `ProbabilityTheory.lqrGain_lqrCostToGoTV_fromBlocks_independent_smul`.
- `ProbabilityTheory.predictorKalmanGain`, `ProbabilityTheory.predictorKalmanCovTV`, `ProbabilityTheory.predictorKalmanCandidateStep`, `ProbabilityTheory.predictorKalmanCandidateStep_eq_kalmanCovarianceStep_add`, `ProbabilityTheory.posSemidef_predictorKalmanCandidateStep_sub`, `ProbabilityTheory.trace_kalmanCovarianceStep_le_predictorKalmanCandidateStep`, `ProbabilityTheory.trace_predictorKalmanCandidateStep_eq_iff`, `ProbabilityTheory.posDef_inv_sub_inv_add_mul_inv_add`, `ProbabilityTheory.posSemidef_inv_sub_inv_add_mul_inv_add`, `ProbabilityTheory.posSemidef_predictorKalmanNoise_le`, `ProbabilityTheory.kalmanNoise_scalar_le_div_four`, `ProbabilityTheory.kalmanNoise_scalar_eq_div_four_iff`.
- `ProbabilityTheory.closedLoopTransitionMatrix`, `ProbabilityTheory.closedLoopTransitionMatrix_mulVec`, `ProbabilityTheory.closedLoopTransitionMatrix_mulVec_diag`, `ProbabilityTheory.closedLoopTransitionMatrix_mulVec_sub`.
- Non-vacuity witnesses: `ProbabilityTheory.exists_vecSecondMoment_nontrivial_fin_two`, `ProbabilityTheory.exists_predictorKalmanNoise_le_fin_two`, `ProbabilityTheory.exists_lqrGain_fromBlocks_independent_smul_fin_two`.

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LinearQuadraticGaussian.Basic (Finite-Horizon LQG Moments, Riccati Decoupling, and Predictor Kalman Bounds). (15 declarations; Bougerol 1993; Wonham 1968)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LinearQuadraticGaussian.Basic (Finite-Horizon LQG Moments, Riccati Decoupling, and Predictor Kalman Bounds). (15 declarations; Bougerol 1993; Wonham 1968)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LinearQuadraticGaussian.Basic (Finite-Horizon LQG Moments, Riccati Decoupling, and Predictor Kalman Bounds). (15 declarations; Bougerol 1993; Wonham 1968)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LinearQuadraticGaussian.Basic (Finite-Horizon LQG Moments, Riccati Decoupling, and Predictor Kalman Bounds). (15 declarations; Bougerol 1993; Wonham 1968)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LinearQuadraticGaussian.Basic (Finite-Horizon LQG Moments, Riccati Decoupling, and Predictor Kalman Bounds). (12 declarations; Bougerol 1993; Wonham 1968)

**Sources**: [Gibbs 2011](https://doi.org/10.1002/9780470890042), *Advanced Kalman Filtering, Least-Squares and Modeling*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Bougerol 1993](https://doi.org/10.1137/0331041), *Kalman Filtering with Random Coefficients and Contractions*; [Wonham 1968](https://doi.org/10.1137/0306044), *On a Matrix Riccati Equation of Stochastic Control*


### Vector Cross-Moments, $C^1$-Quadratic Expectations, and Lyapunov–Itô Equations

`PaperLib.Probability.LinearQuadraticGaussian.LinearItoMoment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LinearQuadraticGaussian/LinearItoMoment.lean) · 30 public theorems · 1 definitions · 1,203 lines

This module completes the linear Itô stochastic differential equation pillar in `PaperLib.Probability.LinearQuadraticGaussian` by establishing:

1. **Cross-orthogonality on subsingleton noise index types and `vecCrossMoment`**: `ProbabilityTheory.isCrossOrthogonalBrownian_of_subsingleton` (showing single-channel and empty driving families automatically satisfy `IsCrossOrthogonalBrownian`) and the raw vector cross-moment matrix `ProbabilityTheory.vecCrossMoment` on `EuclideanSpace ℝ n`, together with its symmetry, positive semidefiniteness, trace, quadratic-form, and linear-equivariance API.
2. **Cross-moment and $C^1$-matrix quadratic expectation identities (`IsVectorMultiItoProcess.vecCrossMoment_sub_eq`, `IsVectorMultiItoProcess.integral_quadForm_sub_eq_of_hasDerivWithinAt`)**: Entrywise and matrix-level second-moment integral equations, path continuity of `t ↦ vecCrossMoment P (X t) (Z t)`, and the general time-varying $C^1$-matrix quadratic formula $$\mathbb{E}\bigl[x(T)^\top Q(T) x(T)\bigr] - \mathbb{E}\bigl[\xi_0^\top Q(0) \xi_0\bigr] = \int_0^T \mathbb{E}\!\left[x(s)^\top \dot{Q}(s) x(s) + 2\,x(s)^\top Q(s) a(s) + \sum_{j \in \iota} b^{(j)}(s)^\top Q(s) b^{(j)}(s)\right] ds$$ together with its constant symmetric matrix specialization `IsVectorMultiItoProcess.integral_quadForm_const_sub_eq` and product-measure form `IsVectorMultiItoProcess.integral_quadForm_const_sub_eq_prod`.
3. **Homogeneous Lyapunov–Itô integral equation and autonomous ODE (`IsLinearItoSDESolution.vecCrossMoment_homog_eq`, `IsLinearItoSDESolution.hasDerivWithinAt_vecCrossMoment_homog_const_apply`)**: For homogeneous linear multi-Brownian Itô SDEs $dx_t = A(t) x_t\,dt + \sum_{j \in \iota} C_j(t) x_t\,dW^{(j)}_t$, proves the raw second-moment integral equation $$P(t) = \mathbb{E}[\xi_0 \xi_0^\top] + \int_0^t \Bigl(A(s) P(s) + P(s) A(s)^\top + \sum_{j \in \iota} C_j(s) P(s) C_j(s)^\top\Bigr)\,ds,$$ and in the autonomous case $A(s) \equiv A_0$, $C_j(s) \equiv C_{0,j}$ establishes $C^1([0, \infty))$ regularity and right-sided / interior derivatives $\dot{P}(t) = A_0 P(t) + P(t) A_0^\top + \sum_{j \in \iota} C_{0,j} P(t) C_{0,j}^\top$.
4. **Domain-authentic positive and sharpness witnesses**: A coupled $2 \times 2$ autonomous SDE on `MultiWienerSpace (Fin 2)` with active off-diagonal Itô noise transfer (`exists_linearItoSDE_lyapunov_ode_fin_two`) and a duplicate-channel counterexample on `MultiWienerSpace (Fin 1)` proving sharpness of `IsCrossOrthogonalBrownian` (`exists_not_lyapunov_ito_without_crossOrthogonal`).

**Main declarations**

- `ProbabilityTheory.isCrossOrthogonalBrownian_of_subsingleton`
- `ProbabilityTheory.vecCrossMoment`, `ProbabilityTheory.vecCrossMoment_def`, `ProbabilityTheory.vecCrossMoment_apply`, `ProbabilityTheory.vecCrossMoment_eq_vecSecondMoment`, `ProbabilityTheory.isSymm_vecCrossMoment_self`, `ProbabilityTheory.posSemidef_vecCrossMoment_self`, `ProbabilityTheory.trace_vecCrossMoment_self`, `ProbabilityTheory.integral_dotProduct_mulVec_eq_trace_vecCrossMoment`, `ProbabilityTheory.vecCrossMoment_mulVec`, `ProbabilityTheory.vecCrossMoment_congr_ae`
- `ProbabilityTheory.IsVectorMultiItoProcess.vecCrossMoment_sub_apply_raw`, `ProbabilityTheory.IsVectorMultiItoProcess.vecCrossMoment_sub_apply`, `ProbabilityTheory.IsVectorMultiItoProcess.vecCrossMoment_sub_eq`, `ProbabilityTheory.IsVectorMultiItoProcess.continuous_vecCrossMoment`
- `ProbabilityTheory.IsVectorMultiItoProcess.integral_quadForm_sub_eq_of_hasDerivWithinAt`, `ProbabilityTheory.IsVectorMultiItoProcess.integral_quadForm_const_sub_eq`, `ProbabilityTheory.IsVectorMultiItoProcess.integral_quadForm_const_sub_eq_prod`
- `ProbabilityTheory.IsLinearItoSDESolution.vecCrossMoment_homog_apply`, `ProbabilityTheory.IsLinearItoSDESolution.vecCrossMoment_homog_eq`, `ProbabilityTheory.IsLinearItoSDESolution.hasDerivWithinAt_vecCrossMoment_homog_const_apply`, `ProbabilityTheory.IsLinearItoSDESolution.hasDerivAt_vecCrossMoment_homog_const_apply`, `ProbabilityTheory.IsLinearItoSDESolution.contDiffOn_vecCrossMoment_homog_const_apply`
- `ProbabilityTheory.exists_linearItoSDE_lyapunov_ode_fin_two`, `ProbabilityTheory.exists_not_lyapunov_ito_without_crossOrthogonal`

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LinearQuadraticGaussian.LinearItoMoment (Vector Cross-Moments, C1-Quadratic Expectations, and Lyapunov-Itô Equations). (15 declarations; Bismut 1976; Tang 2003)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LinearQuadraticGaussian.LinearItoMoment (Vector Cross-Moments, C1-Quadratic Expectations, and Lyapunov-Itô Equations). (15 declarations; Bismut 1976; Tang 2003)

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Øksendal 2003](https://doi.org/10.1007/978-3-642-14394-6), *Stochastic Differential Equations*; [Bismut 1976](https://doi.org/10.1137/0314028), *Linear Quadratic Optimal Stochastic Control with Random Coefficients*; [Tang 2003](https://doi.org/10.1137/s0363012901387550), *General Linear Quadratic Optimal Stochastic Control Problems with Random Coefficients: Linear Stochastic Hamilton Systems and Backward Stochastic Riccati Equations*


### Vector Multi-Brownian Itô Processes, Linear SDEs, and $L^2$ Grönwall Uniqueness

`PaperLib.Probability.LinearQuadraticGaussian.LinearItoSDE` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LinearQuadraticGaussian/LinearItoSDE.lean) · 43 public theorems · 3 definitions · 1,177 lines

This module develops vector-valued (`EuclideanSpace ℝ n`) $L^2$ multi-Brownian Itô processes and the stability and uniqueness theory of time-inhomogeneous affine-linear stochastic differential equations driven by a finite family of filtered Brownian motions `(W k)_{k : ι}` on an arbitrary filtered probability space `(Ω, mΩ, ℱ, P)`: $$dX_t = \bigl(A(t)\,X_t + b_t\bigr)\,dt + \sum_{k \in \iota} \bigl(C_k(t)\,X_t + \sigma_{k,t}\bigr)\,dW^{(k)}_t, \qquad X_0 = \xi_0.$$

**Main declarations**

- `ProbabilityTheory.stronglyMeasurable_euclidean_iff`, `ProbabilityTheory.isStronglyPredictable_euclidean_iff`, `ProbabilityTheory.ae_continuous_euclidean_iff`, `ProbabilityTheory.memLp_two_euclidean_iff`, `ProbabilityTheory.integral_norm_sq_euclidean_eq`, `ProbabilityTheory.forall_brownianIntegrable_ofLp_iff`
- `ProbabilityTheory.IsVectorMultiItoProcess`, `ProbabilityTheory.isVectorMultiItoProcess_def`, `ProbabilityTheory.isVectorMultiItoProcess_iff`, `ProbabilityTheory.IsVectorMultiItoProcess.add`, `ProbabilityTheory.IsVectorMultiItoProcess.smul`, `ProbabilityTheory.IsVectorMultiItoProcess.sub`
- `ProbabilityTheory.IsLinearItoSDESolution`, `ProbabilityTheory.isLinearItoSDESolution_def`, `ProbabilityTheory.isLinearItoSDESolution_iff`, `ProbabilityTheory.isLinearItoSDESolution_iff_isVectorMultiItoProcess`, `ProbabilityTheory.IsLinearItoSDESolution.add`, `ProbabilityTheory.IsLinearItoSDESolution.smul`, `ProbabilityTheory.IsLinearItoSDESolution.sub`
- `ProbabilityTheory.IsLinearItoSDESolution.integral_norm_sq_le_exp`, `ProbabilityTheory.IsLinearItoSDESolution.memLp_sSup_norm_Icc`, `ProbabilityTheory.IsLinearItoSDESolution.integral_sq_sSup_norm_le`, `ProbabilityTheory.IsLinearItoSDESolution.integral_norm_sq_sub_le`, `ProbabilityTheory.IsLinearItoSDESolution.integral_sq_sSup_norm_sub_le`, `ProbabilityTheory.IsLinearItoSDESolution.indist`

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LinearQuadraticGaussian.LinearItoSDE (Vector Multi-Brownian Itô Processes, Linear SDEs, and L2 Grönwall Uniqueness). (15 declarations; Bismut 1976; Tang 2003)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LinearQuadraticGaussian.LinearItoSDE (Vector Multi-Brownian Itô Processes, Linear SDEs, and L2 Grönwall Uniqueness). (15 declarations; Bismut 1976; Tang 2003)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LinearQuadraticGaussian.LinearItoSDE (Vector Multi-Brownian Itô Processes, Linear SDEs, and L2 Grönwall Uniqueness). (13 declarations; Bismut 1976; Tang 2003)

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Øksendal 2003](https://doi.org/10.1007/978-3-642-14394-6), *Stochastic Differential Equations*; [Bismut 1976](https://doi.org/10.1137/0314028), *Linear Quadratic Optimal Stochastic Control with Random Coefficients*; [Tang 2003](https://doi.org/10.1137/s0363012901387550), *General Linear Quadratic Optimal Stochastic Control Problems with Random Coefficients: Linear Stochastic Hamilton Systems and Backward Stochastic Riccati Equations*


### Backward Carathéodory Linear Lyapunov–Itô Matrix ODEs

`PaperLib.Probability.LinearQuadraticGaussian.LinearLyapODE` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LinearQuadraticGaussian/LinearLyapODE.lean) · 10 public theorems · 1 definitions · 746 lines

This module establishes global existence, uniqueness, symmetry preservation, stochastic quadratic representation, Loewner positivity, Loewner monotonicity, and exponential state-energy lower bounds under standard Lean axioms for non-autonomous backward Carathéodory linear Lyapunov–Itô matrix ODEs on `[a, b]`: $$P(t) = F + \int_t^b \Bigl(Q(s) + A(s)^\top P(s) + P(s) A(s) + \sum_{k \in \iota} C_k(s)^\top P(s) C_k(s)\Bigr)\,ds.$$

**Main declarations**

- `ProbabilityTheory.linearLyapItoRHS`, `ProbabilityTheory.linearLyapItoRHS_def`, `ProbabilityTheory.linearLyapItoRHS_apply`, `ProbabilityTheory.linearLyapItoRHS_transpose`
- `ProbabilityTheory.existsUnique_backward_linearLyapIto`
- `ProbabilityTheory.isSymm_of_backward_linearLyapIto`
- `ProbabilityTheory.dotProduct_mulVec_backward_linearLyapIto_eq`
- `ProbabilityTheory.posSemidef_of_backward_linearLyapIto`
- `ProbabilityTheory.loewner_mono_of_backward_linearLyapIto`
- `ProbabilityTheory.smul_one_le_of_backward_linearLyapIto`
- `ProbabilityTheory.exists_not_posSemidef_backward_linearLyapIto`

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LinearQuadraticGaussian.LinearLyapODE (Backward Carathéodory Linear Lyapunov-Itô Matrix ODEs). (10 declarations; Bismut 1976; Tang 2003)

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Øksendal 2003](https://doi.org/10.1007/978-3-642-14394-6), *Stochastic Differential Equations*; [Bismut 1976](https://doi.org/10.1137/0314028), *Linear Quadratic Optimal Stochastic Control with Random Coefficients*; [Tang 2003](https://doi.org/10.1137/s0363012901387550), *General Linear Quadratic Optimal Stochastic Control Problems with Random Coefficients: Linear Stochastic Hamilton Systems and Backward Stochastic Riccati Equations*


### Half-Line Non-Anticipating $L^2_w$ Spaces, Steklov Predictable Isometry, and Control Drift Bounds

`PaperLib.Probability.LinearQuadraticGaussian.NonAnticipatingL2` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LinearQuadraticGaussian/NonAnticipatingL2.lean) · 66 public theorems · 12 definitions · 1,167 lines

Reusable Layer 3 foundations for continuous-time stochastic optimal control on $\mathbb{R}_{\ge 0}$: trimmed predictable and progressive $L^2_w$ Banach/Hilbert spaces, Banach-space Steklov predictable modification, the surjective linear isometric equivalence `PredictableL2 ℱ P E ≃ₗᵢ[ℝ] ProgressiveL2 ℱ P E` without filtration completeness or right-continuity assumptions, and Euclidean Brownian-integrability and $L^2(P)$ control-drift bounds.

**Main declarations**

- `MeasureTheory.Filtration.predictableHalfLineMeasure`, `progressiveHalfLineMeasure`, `stronglyMeasurable_progressive_iff`, and trimming dictionary lemmas.
- `ProbabilityTheory.PredictableL2`, `ProbabilityTheory.ProgressiveL2`, `predictableL2IsoProgressiveL2`, `ProgressiveL2.predictableRep`, `ProgressiveL2.ofProg`.
- `ProbabilityTheory.ProgressiveL2.ofDeterministic`, `ProgressiveL2.shortPulse`, `ProgressiveL2.truncateIoc`.
- `MeasureTheory.IsStronglyProgressive.exists_isStronglyPredictable_ae_eq`, `exists_isStronglyPredictable_ae_eq_prod`.
- `ProbabilityTheory.ProgressiveL2.brownianIntegrable_predictableRep_coord`, `ae_integrableOn_mulVec_predictableRep`, `isStronglyProgressive_integral_mulVec_predictableRep`, `memLp_integral_mulVec_predictableRep_coord`, `integral_sq_integral_mulVec_predictableRep_le`, `ae_integral_mulVec_predictableRep_ofProg_eq`.
- `ProbabilityTheory.exists_progressiveL2_filteredBrownian_nontrivial_fin_two`, `not_isStronglyProgressive_const_eval_of_pos`.

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LinearQuadraticGaussian.NonAnticipatingL2 (Half-Line Non-Anticipating weighted L2 Spaces, Steklov Predictable Isometry, and Control Drift Bounds). (15 declarations; Bismut 1976; Tang 2003)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LinearQuadraticGaussian.NonAnticipatingL2 (Half-Line Non-Anticipating weighted L2 Spaces, Steklov Predictable Isometry, and Control Drift Bounds). (15 declarations; Bismut 1976; Tang 2003)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LinearQuadraticGaussian.NonAnticipatingL2 (Half-Line Non-Anticipating weighted L2 Spaces, Steklov Predictable Isometry, and Control Drift Bounds). (15 declarations; Bismut 1976; Tang 2003)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LinearQuadraticGaussian.NonAnticipatingL2 (Half-Line Non-Anticipating weighted L2 Spaces, Steklov Predictable Isometry, and Control Drift Bounds). (15 declarations; Bismut 1976; Tang 2003)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LinearQuadraticGaussian.NonAnticipatingL2 (Half-Line Non-Anticipating weighted L2 Spaces, Steklov Predictable Isometry, and Control Drift Bounds). (6 declarations; Bismut 1976; Tang 2003)

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Øksendal 2003](https://doi.org/10.1007/978-3-642-14394-6), *Stochastic Differential Equations*; [Bismut 1976](https://doi.org/10.1137/0314028), *Linear Quadratic Optimal Stochastic Control with Random Coefficients*; [Tang 2003](https://doi.org/10.1137/s0363012901387550), *General Linear Quadratic Optimal Stochastic Control Problems with Random Coefficients: Linear Stochastic Hamilton Systems and Backward Stochastic Riccati Equations*


### Global Strong Existence for Linear Multi-Brownian Itô SDEs via Picard Iteration

`PaperLib.Probability.LinearQuadraticGaussian.Picard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LinearQuadraticGaussian/Picard.lean) · 17 public theorems · 3 definitions · 1,423 lines

Flags: 1 formalization caveat

This module constructs global strong $L^2$ solutions to time-inhomogeneous affine-linear stochastic differential equations driven by a finite family of continuous filtered Brownian motions `(W k)_{k : ι}` on an arbitrary filtered probability space `(Ω, mΩ, ℱ, P)` (without requiring filtration completeness, right-continuity, or cross-orthogonality of the Brownian channels): $$dX_t = \bigl(A(t)\,X_t + b_t\bigr)\,dt + \sum_{k \in \iota} \bigl(C_k(t)\,X_t + \sigma_{k,t}\bigr)\,dW^{(k)}_t, \qquad X_0 = \xi_0.$$

**Main declarations**

- `ProbabilityTheory.brownianIntegrable_mulVec_coord`
- `ProbabilityTheory.linearItoSDEStep`, `ProbabilityTheory.linearItoSDEStep_def`, `ProbabilityTheory.linearItoSDEStep_apply`, `ProbabilityTheory.isVectorMultiItoProcess_linearItoSDEStep`
- `ProbabilityTheory.linearItoSDEIter`, `ProbabilityTheory.linearItoSDEIter_zero`, `ProbabilityTheory.linearItoSDEIter_succ`, `ProbabilityTheory.isVectorMultiItoProcess_linearItoSDEIter`
- `ProbabilityTheory.linearItoSDE`, `ProbabilityTheory.linearItoSDE_def`, `ProbabilityTheory.isLinearItoSDESolution_linearItoSDE`, `ProbabilityTheory.exists_isLinearItoSDESolution`, `ProbabilityTheory.indist_linearItoSDE_of_isLinearItoSDESolution`, `ProbabilityTheory.tendsto_integral_sq_sSup_norm_linearItoSDEIter_sub`
- `ProbabilityTheory.linearItoSDE_zero_indist`, `ProbabilityTheory.linearItoSDE_add_indist`, `ProbabilityTheory.linearItoSDE_smul_indist`, `ProbabilityTheory.linearItoSDE_sub_indist`

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LinearQuadraticGaussian.Picard (Global Strong Existence for Linear Multi-Brownian Itô SDEs via Picard Iteration). (15 declarations; Bismut 1976; Tang 2003)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LinearQuadraticGaussian.Picard (Global Strong Existence for Linear Multi-Brownian Itô SDEs via Picard Iteration). (2 declarations; Bismut 1976; Tang 2003)

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Øksendal 2003](https://doi.org/10.1007/978-3-642-14394-6), *Stochastic Differential Equations*; [Bismut 1976](https://doi.org/10.1137/0314028), *Linear Quadratic Optimal Stochastic Control with Random Coefficients*; [Tang 2003](https://doi.org/10.1137/s0363012901387550), *General Linear Quadratic Optimal Stochastic Control Problems with Random Coefficients: Linear Stochastic Hamilton Systems and Backward Stochastic Riccati Equations*


### Coupled Multiplicative-Noise Sensorimotor LQG Control and Estimation

`PaperLib.Probability.LinearQuadraticGaussian.Sensorimotor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LinearQuadraticGaussian/Sensorimotor.lean) · 87 public theorems · 14 definitions · 1,462 lines

Flags: 3 formalization caveats

Reusable Layer 3 foundations for Todorov's (2005) generalized linear-quadratic sensorimotor (LQS) optimal control and estimation framework with control-dependent and state-dependent multiplicative noise on canonical `Matrix` carriers over $\mathbb{R}$, built directly on `PaperLib.Probability.LinearQuadraticGaussian.Basic`, `Matrix.lqrControlHessian`, `Matrix.lqrGain`, `Matrix.riccatiStep`, `ProbabilityTheory.kalmanInnovCov`, `ProbabilityTheory.predictorKalmanGain`, `ProbabilityTheory.predictorKalmanCovTV`, and `ProbabilityTheory.vecSecondMoment`:

1. **Multiplicative-noise covariance and Hessian operators**: `ProbabilityTheory.multiplicativeNoiseCov`, `ProbabilityTheory.sensoControlNoiseHessian`, and `ProbabilityTheory.sensoStateNoiseCov`, with symmetry, positive semidefiniteness, scalar-scaling, and zero-noise identities.
2. **Coupled sensorimotor gains and invertibility**: augmented control Hessian `ProbabilityTheory.sensoControlHessian`, sensorimotor control gain `ProbabilityTheory.sensoControlGain` (with nonzero scalar scaling invariance and exact reduction to `Matrix.lqrGain` at zero control-dependent noise), augmented innovation covariance `ProbabilityTheory.sensoInnovCov`, and sensorimotor estimator gain `ProbabilityTheory.sensoEstimatorGain` (reducing identically to `predictorKalmanGain` at zero state-dependent noise).
3. **Coupled backward cost-to-go recursion $(Z_t^x, Z_t^e)$**: single-step operators `ProbabilityTheory.sensoCostToGoXStep` and `ProbabilityTheory.sensoCostToGoEStep`, stabilized Joseph identity `ProbabilityTheory.sensoCostToGoXStep_eq_joseph`, symmetry and positive semidefiniteness preservation, finite-horizon backward recursion `ProbabilityTheory.sensoCostToGoTV`, uniform scalar homogeneity and gain invariance, and exact zero-noise reduction of $Z_t^x$ to `ProbabilityTheory.lqrCostToGoTV`.
4. **Coupled forward error-moment recursion $(P_t^e, P_t^{\hat{x}}, P_t^{\hat{x} e})$**: single-step operators `ProbabilityTheory.sensoErrorCovStep`, `ProbabilityTheory.sensoEstSecondMomentStep`, and `ProbabilityTheory.sensoCrossCovStep`, stabilized Joseph identity `ProbabilityTheory.sensoErrorCovStep_eq_joseph`, total state second-moment conservation, forward trajectory recursion `ProbabilityTheory.sensoCovTrajTV`, cross-moment vanishing under zero internal noise, and exact zero-noise reduction of $P_t^e$ to `ProbabilityTheory.predictorKalmanCovTV`.
5. **Measure-theoretic multiplicative-noise second-moment collapse**: Kronecker-delta collapse `ProbabilityTheory.vecSecondMoment_sum_smul_mulVec`, feedback specialization `ProbabilityTheory.vecSecondMoment_sum_smul_neg_mulVec_eq_multiplicativeNoiseCov`, and cross-moment vanishing lemmas under independence.

**Main declarations**

- `ProbabilityTheory.multiplicativeNoiseCov`, `ProbabilityTheory.sensoControlNoiseHessian`, `ProbabilityTheory.sensoStateNoiseCov`.
- `ProbabilityTheory.sensoControlHessian`, `ProbabilityTheory.sensoControlGain`, `ProbabilityTheory.sensoInnovCov`, `ProbabilityTheory.sensoEstimatorGain`, `ProbabilityTheory.sensoControlGain_smul`, `ProbabilityTheory.sensoControlGain_zero`, `ProbabilityTheory.sensoEstimatorGain_zero`.
- `ProbabilityTheory.sensoCostToGoXStep`, `ProbabilityTheory.sensoCostToGoEStep`, `ProbabilityTheory.sensoCostToGoXStep_eq_joseph`, `ProbabilityTheory.posSemidef_sensoCostToGoXStep`, `ProbabilityTheory.posSemidef_sensoCostToGoEStep`, `ProbabilityTheory.sensoCostToGoTV`, `ProbabilityTheory.isSymm_sensoCostToGoTV`, `ProbabilityTheory.posSemidef_sensoCostToGoTV`, `ProbabilityTheory.sensoCostToGoTV_smul`, `ProbabilityTheory.sensoControlGain_sensoCostToGoTV_smul`, `ProbabilityTheory.sensoCostToGoTV_fst_zero_noise`.
- `ProbabilityTheory.sensoErrorCovStep`, `ProbabilityTheory.sensoEstSecondMomentStep`, `ProbabilityTheory.sensoCrossCovStep`, `ProbabilityTheory.sensoErrorCovStep_eq_joseph`, `ProbabilityTheory.posSemidef_sensoErrorCovStep_of_sensoEstimatorGain`, `ProbabilityTheory.sensoErrorCovStep_add_estSecondMomentStep_add_crossCovStep`, `ProbabilityTheory.sensoCovTrajTV`, `ProbabilityTheory.sensoCovTrajTV_snd_snd_eq_zero_of_zero_internalNoise`, `ProbabilityTheory.sensoCovTrajTV_fst_zero_noise`.
- `ProbabilityTheory.vecSecondMoment_sum_smul_mulVec`, `ProbabilityTheory.vecSecondMoment_sum_smul_neg_mulVec_eq_multiplicativeNoiseCov`, `ProbabilityTheory.integral_sum_smul_mulVec_cross_eq_zero`, `ProbabilityTheory.integral_sum_smul_mulVec_cross_eq_zero_of_indepFun`, `ProbabilityTheory.integral_sum_smul_mulVec_mul_eq_zero`.
- Non-vacuity and separation witnesses on `Fin 2`: `ProbabilityTheory.exists_sensoControlGain_ne_lqrGain_fin_two`, `ProbabilityTheory.exists_sensoEstimatorGain_ne_predictorKalmanGain_fin_two`, `ProbabilityTheory.exists_vecSecondMoment_sum_smul_mulVec_fin_two`.

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LinearQuadraticGaussian.Sensorimotor (Coupled Multiplicative-Noise Sensorimotor LQG Control and Estimation). (15 declarations; Bismut 1976; Bougerol 1993)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LinearQuadraticGaussian.Sensorimotor (Coupled Multiplicative-Noise Sensorimotor LQG Control and Estimation). (15 declarations; Bismut 1976; Bougerol 1993)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LinearQuadraticGaussian.Sensorimotor (Coupled Multiplicative-Noise Sensorimotor LQG Control and Estimation). (15 declarations; Bismut 1976; Bougerol 1993)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LinearQuadraticGaussian.Sensorimotor (Coupled Multiplicative-Noise Sensorimotor LQG Control and Estimation). (15 declarations; Bismut 1976; Bougerol 1993)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LinearQuadraticGaussian.Sensorimotor (Coupled Multiplicative-Noise Sensorimotor LQG Control and Estimation). (15 declarations; Bismut 1976; Bougerol 1993)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LinearQuadraticGaussian.Sensorimotor (Coupled Multiplicative-Noise Sensorimotor LQG Control and Estimation). (12 declarations; Bismut 1976; Bougerol 1993)

**Sources**: [Øksendal 2003](https://doi.org/10.1007/978-3-642-14394-6), *Stochastic Differential Equations*; [Gibbs 2011](https://doi.org/10.1002/9780470890042), *Advanced Kalman Filtering, Least-Squares and Modeling*; [Bismut 1976](https://doi.org/10.1137/0314028), *Linear Quadratic Optimal Stochastic Control with Random Coefficients*; [Bougerol 1993](https://doi.org/10.1137/0331041), *Kalman Filtering with Random Coefficients and Contractions*


### Continuous-Time Stochastic Control Riccati Differential Equations

`PaperLib.Probability.LinearQuadraticGaussian.StochasticRiccati` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LinearQuadraticGaussian/StochasticRiccati.lean) · 46 public theorems · 9 definitions · 1,481 lines

Flags: 2 formalization caveats

This module defines the operators, solution predicates, algebraic Joseph/completion-of-squares identities, matrix Loewner/resolvent bounds, Carathéodory uniqueness, and symmetry preservation under standard Lean axioms for the continuous-time stochastic linear-quadratic Riccati differential equation (SRDE) on $[a, b]$: $$-\dot{P}(t) = Q(t) + A(t)^\top P(t) + P(t) A(t) + \sum_{k \in \iota} C_k(t)^\top P(t) C_k(t)

**Main declarations**

- `ProbabilityTheory.stochRiccatiHessian`, `ProbabilityTheory.stochRiccatiCrossLeft`, `ProbabilityTheory.stochRiccatiCross`, `ProbabilityTheory.stochRiccatiGain`, `ProbabilityTheory.stochRiccatiRHS`, `ProbabilityTheory.stochRiccatiClosedLoopQ`, `ProbabilityTheory.stochRiccatiClosedLoopRHS` and their `_def` / `_apply` lemmas.
- `ProbabilityTheory.stochRiccati_vector_completion_of_squares`, `ProbabilityTheory.stochRiccatiClosedLoopRHS_sub_stochRiccatiRHS`, `ProbabilityTheory.stochRiccatiRHS_eq_closedLoopRHS`.
- `ProbabilityTheory.posSemidef_fromBlocks_zero_iff`, `ProbabilityTheory.posSemidef_stochRiccatiClosedLoopQ`.
- `ProbabilityTheory.IsStochRiccatiSolOn`, `ProbabilityTheory.isStochRiccatiSolOn_def`, `ProbabilityTheory.isStochRiccatiSolOn_iff`, `ProbabilityTheory.IsStochRiccatiSolOn.hasDerivWithinAt_of_continuousOn`, `ProbabilityTheory.isStochRiccatiSolOn_of_hasDerivWithinAt`, `ProbabilityTheory.stochRiccatiRev`, `ProbabilityTheory.isStochRiccatiSolOn_iff_reverse`.
- `ProbabilityTheory.posDef_of_smul_one_le`, `ProbabilityTheory.abs_entry_inv_le_of_smul_one_le`, `ProbabilityTheory.linfty_opNorm_inv_le_of_smul_one_le`, `ProbabilityTheory.matrix_inv_sub_inv`.
- `ProbabilityTheory.eqOn_of_isStochRiccatiSolOn`, `ProbabilityTheory.isSymm_of_isStochRiccatiSolOn`.

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LinearQuadraticGaussian.StochasticRiccati (Continuous-Time Stochastic Control Riccati Differential Equations). (15 declarations; Wonham 1968; Rami, Moore & Zhou 2002; Tang 2003)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LinearQuadraticGaussian.StochasticRiccati (Continuous-Time Stochastic Control Riccati Differential Equations). (15 declarations; Wonham 1968; Rami, Moore & Zhou 2002; Tang 2003)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LinearQuadraticGaussian.StochasticRiccati (Continuous-Time Stochastic Control Riccati Differential Equations). (15 declarations; Wonham 1968; Rami, Moore & Zhou 2002; Tang 2003)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LinearQuadraticGaussian.StochasticRiccati (Continuous-Time Stochastic Control Riccati Differential Equations). (1 declaration; Wonham 1968; Rami, Moore & Zhou 2002; Tang 2003)

**Sources**: [Ma & Yong 2007](https://doi.org/10.1007/978-3-540-48831-6), *Forward-Backward Stochastic Differential Equations and their Applications*; [Øksendal 2003](https://doi.org/10.1007/978-3-642-14394-6), *Stochastic Differential Equations*; [Wonham 1968](https://doi.org/10.1137/0306044), *On a Matrix Riccati Equation of Stochastic Control*; [Rami, Moore & Zhou 2002](https://doi.org/10.1137/s0363012900371083), *Indefinite Stochastic Linear Quadratic Control and Generalized Differential Riccati Equation*; [Tang 2003](https://doi.org/10.1137/s0363012901387550), *General Linear Quadratic Optimal Stochastic Control Problems with Random Coefficients: Linear Stochastic Hamilton Systems and Backward Stochastic Riccati Equations*


### Bellman–Kalaba Monotone Policy Iteration for Stochastic Riccati ODEs

`PaperLib.Probability.LinearQuadraticGaussian.StochasticRiccatiBellman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LinearQuadraticGaussian/StochasticRiccatiBellman.lean) · 8 public theorems · 0 definitions · 918 lines

This module provides matrix trace/coercivity bounds and the Bellman–Kalaba monotone policy iteration convergence engine (`exists_stochRiccati_of_uniformHessian`) under standard Lean axioms for continuous-time Carathéodory stochastic Riccati differential equations.

**Main declarations**

- `ProbabilityTheory.abs_entry_le_trace_of_posSemidef`, `ProbabilityTheory.linfty_opNorm_le_of_nonneg_le`, `ProbabilityTheory.posDef_continuousOn_exists_smul_one_le`
- `ProbabilityTheory.closedLoop_data_meas_bdd`
- `ProbabilityTheory.exists_stochRiccati_of_uniformHessian`

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LinearQuadraticGaussian.StochasticRiccatiBellman (Bellman-Kalaba Monotone Policy Iteration for Stochastic Riccati ODEs). (8 declarations; Wonham 1968; Rami, Moore & Zhou 2002; Tang 2003)

**Sources**: [Ma & Yong 2007](https://doi.org/10.1007/978-3-540-48831-6), *Forward-Backward Stochastic Differential Equations and their Applications*; [Øksendal 2003](https://doi.org/10.1007/978-3-642-14394-6), *Stochastic Differential Equations*; [Wonham 1968](https://doi.org/10.1137/0306044), *On a Matrix Riccati Equation of Stochastic Control*; [Rami, Moore & Zhou 2002](https://doi.org/10.1137/s0363012900371083), *Indefinite Stochastic Linear Quadratic Control and Generalized Differential Riccati Equation*; [Tang 2003](https://doi.org/10.1137/s0363012901387550), *General Linear Quadratic Optimal Stochastic Control Problems with Random Coefficients: Linear Stochastic Hamilton Systems and Backward Stochastic Riccati Equations*


### Global Existence, Uniqueness, and Comparison for Continuous-Time Stochastic Riccati ODEs

`PaperLib.Probability.LinearQuadraticGaussian.StochasticRiccatiExistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LinearQuadraticGaussian/StochasticRiccatiExistence.lean) · 8 public theorems · 1 definitions · 1,406 lines

This module establishes global existence, uniqueness, symmetry, Loewner positivity, and open-loop comparison under standard Lean axioms for backward continuous-time Carathéodory stochastic Riccati ODEs on $[a, b]$ via Bellman–Kalaba monotone policy iteration (`StochasticRiccatiBellman`):

1. **Coercive-$R$ global existence and uniqueness** (`existsUnique_stochRiccati_of_uniformlyCoercive`, `existsUnique_stochRiccati_of_posDef_continuousOn`, `existsUnique_stochRiccati_of_uniformlyCoercive_zeroCross`) when $F \succeq 0$, $\begin{pmatrix} Q & M \\ M^\top & R \end{pmatrix} \succeq 0$, and $R(t) \succeq \delta I_q$ ($\delta > 0$).
2. **Singular-$R \succeq 0$ ($D$-elliptic) global existence and uniqueness** (`existsUnique_stochRiccati_of_D_elliptic`) when $R(t) \succeq 0$ is potentially singular, $F \succeq \alpha I_n$ ($\alpha > 0$), and $\sum_{k \in \iota} D_k(t)^\top D_k(t) \succeq c I_q$ ($c > 0$).
3. **Open-loop Lyapunov comparison** (`stochRiccati_le_zeroControlLyap`) and **explicit witnesses** (`exists_singularR_stochRiccati_witness_fin_two`, `exists_finiteTimeBlowup_negR_riccati`, `exists_coupled_fin_two_riccati_and_lyap_comparison`).

**Main declarations**

- `ProbabilityTheory.existsUnique_stochRiccati_of_uniformlyCoercive`, `ProbabilityTheory.existsUnique_stochRiccati_of_posDef_continuousOn`, `ProbabilityTheory.existsUnique_stochRiccati_of_uniformlyCoercive_zeroCross`
- `ProbabilityTheory.existsUnique_stochRiccati_of_D_elliptic`
- `ProbabilityTheory.stochRiccati_le_zeroControlLyap`
- `ProbabilityTheory.exists_singularR_stochRiccati_witness_fin_two`, `ProbabilityTheory.exists_finiteTimeBlowup_negR_riccati`, `ProbabilityTheory.exists_coupled_fin_two_riccati_and_lyap_comparison`

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LinearQuadraticGaussian.StochasticRiccatiExistence (Global Existence, Uniqueness, and Comparison for Continuous-Time Stochastic Riccati ODEs). (8 declarations; Wonham 1968; Rami, Moore & Zhou 2002; Tang 2003)

**Sources**: [Ma & Yong 2007](https://doi.org/10.1007/978-3-540-48831-6), *Forward-Backward Stochastic Differential Equations and their Applications*; [Øksendal 2003](https://doi.org/10.1007/978-3-642-14394-6), *Stochastic Differential Equations*; [Wonham 1968](https://doi.org/10.1137/0306044), *On a Matrix Riccati Equation of Stochastic Control*; [Rami, Moore & Zhou 2002](https://doi.org/10.1137/s0363012900371083), *Indefinite Stochastic Linear Quadratic Control and Generalized Differential Riccati Equation*; [Tang 2003](https://doi.org/10.1137/s0363012901387550), *General Linear Quadratic Optimal Stochastic Control Problems with Random Coefficients: Linear Stochastic Hamilton Systems and Backward Stochastic Riccati Equations*


### AC Time-Varying Matrix Quadratic Itô Formulas

`PaperLib.Probability.LinearQuadraticGaussian.TimeItoQuad` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LinearQuadraticGaussian/TimeItoQuad.lean) · 13 public theorems · 0 definitions · 1,112 lines

This module extends the $C^1$-matrix quadratic Itô expectation theory of `PaperLib.Probability.LinearQuadraticGaussian.LinearItoMoment` under standard Lean axioms to general absolutely continuous (AC / $L^1$-integrable derivative) symmetric matrix curves and linear test curves:

1. **Rectangular matrix-vector `BrownianIntegrable` closure and time-measure integral bridges**: `ProbabilityTheory.brownianIntegrable_mulVec_coord_rect`, `ProbabilityTheory.brownianIntegrable_det_vec_coord`, `ProbabilityTheory.integrable_timeMeasure_of_integrableOn_Icc`, and `ProbabilityTheory.integral_timeMeasure_coe_eq_intervalIntegral`.
2. **AC / $L^1$-derivative time-varying matrix quadratic and linear Itô expectation formulas**: product-measure `(timeMeasure T).prod P` integrability via Doob's maximal $L^2$ bound (`IsVectorMultiItoProcess.memLp_sSup_norm_Icc`), forward and backward integral AC formulas (`IsVectorMultiItoProcess.integral_quadForm_sub_eq_of_eq_add_intervalIntegral`, `IsVectorMultiItoProcess.integral_quadForm_sub_eq_prod_of_eq_add_intervalIntegral`, `IsVectorMultiItoProcess.integral_quadForm_sub_eq_of_eq_sub_intervalIntegral`, `IsVectorMultiItoProcess.integral_quadForm_sub_eq_prod_of_eq_sub_intervalIntegral`), a.e.-differentiable AC forms, $C^1$ product-measure form, and the linear test-curve pairing identity (`IsVectorMultiItoProcess.integral_dotProduct_sub_eq_prod_of_eq_sub_intervalIntegral`).
3. **Domain-authentic AC witness**: a discontinuous-$L^1$-derivative piecewise-affine matrix quadratic Itô witness on `MultiWienerSpace (Fin 1)` where $C^1$ differentiability fails at `t = 1`.

**Main declarations**

- `ProbabilityTheory.brownianIntegrable_mulVec_coord_rect`, `ProbabilityTheory.brownianIntegrable_det_vec_coord`, `ProbabilityTheory.integrable_timeMeasure_of_integrableOn_Icc`, `ProbabilityTheory.integral_timeMeasure_coe_eq_intervalIntegral`
- `IsVectorMultiItoProcess.integrable_quadForm_integrand_prod`, `IsVectorMultiItoProcess.integral_quadForm_sub_eq_of_eq_add_intervalIntegral`, `IsVectorMultiItoProcess.integral_quadForm_sub_eq_prod_of_eq_add_intervalIntegral`, `IsVectorMultiItoProcess.integral_quadForm_sub_eq_of_eq_sub_intervalIntegral`, `IsVectorMultiItoProcess.integral_quadForm_sub_eq_prod_of_eq_sub_intervalIntegral`, `IsVectorMultiItoProcess.integral_quadForm_sub_eq_prod_of_ae_hasDerivAt`, `IsVectorMultiItoProcess.integral_quadForm_sub_eq_of_hasDerivWithinAt_prod`, `IsVectorMultiItoProcess.integral_dotProduct_sub_eq_prod_of_eq_sub_intervalIntegral`
- `ProbabilityTheory.exists_ac_quadForm_ito_witness_fin_one`

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LinearQuadraticGaussian.TimeItoQuad (AC Time-Varying Matrix Quadratic Itô Formulas). (13 declarations; Bismut 1976; Tang 2003)

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Øksendal 2003](https://doi.org/10.1007/978-3-642-14394-6), *Stochastic Differential Equations*; [Bismut 1976](https://doi.org/10.1137/0314028), *Linear Quadratic Optimal Stochastic Control with Random Coefficients*; [Tang 2003](https://doi.org/10.1137/s0363012901387550), *General Linear Quadratic Optimal Stochastic Control Problems with Random Coefficients: Linear Stochastic Hamilton Systems and Backward Stochastic Riccati Equations*


### Time-Varying Observability, Kalman–Riccati Monotonicity, and Bounded Error Covariance

`PaperLib.Probability.LinearQuadraticGaussian.TimeVaryingObservability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LinearQuadraticGaussian/TimeVaryingObservability.lean) · 47 public theorems · 7 definitions · 1,376 lines

Flags: 2 formalization caveats

Discrete-time time-varying observability Gramians, Kalman–Riccati Loewner monotonicity and information-dominance comparisons, finite-window prior-free covariance upper bounds, uniform Euclidean operator-norm (`Matrix.Norms.L2Operator`) error-covariance boundedness, and an unbounded-observation sharpness counterexample over arbitrary finite state and observation index types (valid without nonsingularity assumptions on the state transition matrix $A$ and covering empty index types cleanly):

1. **Positive-definite Loewner inversion antitonicity and operator-norm bounds**: Loewner antitonicity $0 \prec X \preceq Y \implies Y^{-1} \preceq X^{-1}$ (`Matrix.PosDef.posSemidef_inv_sub_inv`), strict scalar trace-shift domination $(\mathrm{tr}(M) + 1) I - M \succ 0$ (`Matrix.PosSemidef.posDef_trace_add_one_smul_one_sub`), uniform eigenvalue lower shift (`Matrix.PosDef.exists_pos_posDef_sub_smul_one`), and Euclidean operator-norm Loewner monotonicity and inverse bounds (`Matrix.PosSemidef.l2_opNorm_le_of_posSemidef_sub`, `Matrix.PosDef.l2_opNorm_inv_le_of_posSemidef_sub_smul_one`).
2. **Time-varying $N$-step observability Gramian and uniform complete observability**: `Matrix.tvObservabilityGramian` over commutative rings and $\mathbb{R}$ (with constant-channel reduction to `Matrix.observabilityGramian`), and `Matrix.IsUniformlyCompletelyObservable` with positive-semidefinite shift equivalence and LTI embedding `Matrix.IsObservable.isUniformlyCompletelyObservable`.
3. **Projected completion of squares, Kalman–Riccati monotonicity, and orthogonal channels**: projected single-step completion of squares (`ProbabilityTheory.projected_kalman_completion_of_squares`) and Loewner bound (`ProbabilityTheory.posSemidef_projected_kalman_sub`), monotonicity of `kalmanCovarianceStep` in state/process covariances, observation-noise covariance, and measurement information $H^\top \Omega_\omega^{-1} H$, and orthogonal-channel domination for `predictorKalmanCovTV` (`ProbabilityTheory.posSemidef_predictorKalmanCovTV_orthogonal_channel_sub`).
4. **Finite-window $N$-step observability propagator and prior-free Loewner bound**: dual window gains `ProbabilityTheory.tvObservabilityGain`, backward propagator `ProbabilityTheory.tvObservabilityPropagator` annihilating the window-initial term at $j = 0$ without inverting $A$, and the telescoping prior-free Loewner upper bound `ProbabilityTheory.posSemidef_sum_tvObservability_sub_predictorKalmanCovTV`.
5. **Uniform spectral-norm boundedness and unbounded-observation sharpness**: uniform operator-norm boundedness of `predictorKalmanCovTV` under uniform complete observability and bounded covariances/observations (`ProbabilityTheory.exists_norm_predictorKalmanCovTV_le_of_isUniformlyCompletelyObservable`), unconditional boundedness under orthogonal time-varying channels above an observable baseline (`ProbabilityTheory.exists_norm_predictorKalmanCovTV_le_of_orthogonal_isObservable`), and a $2$-state scalar-observation counterexample proving that omitting $\sup_t \|H_t\| < \infty$ allows $\|P_t\| \to \infty$ despite uniform complete observability and bounded noise (`ProbabilityTheory.isUniformlyCompletelyObservable_unboundedObsCounterexample`, `ProbabilityTheory.exists_lt_norm_predictorKalmanCovTV_unboundedObsCounterexample`).

**Main declarations**

- `Matrix.PosDef.posSemidef_inv_sub_inv`, `Matrix.PosDef.exists_pos_posDef_sub_smul_one`, `Matrix.PosSemidef.posDef_trace_add_one_smul_one_sub`, `Matrix.PosDef.posSemidef_inv_sub_inv_trace_add_one_smul_one`, `Matrix.PosSemidef.l2_opNorm_le_of_posSemidef_sub`, `Matrix.PosDef.l2_opNorm_inv_le_of_posSemidef_sub_smul_one`.
- `Matrix.tvObservabilityGramian`, `Matrix.tvObservabilityGramian_const`, `Matrix.IsUniformlyCompletelyObservable`, `Matrix.isUniformlyCompletelyObservable_iff_posSemidef`, `Matrix.IsObservable.isUniformlyCompletelyObservable`.
- `ProbabilityTheory.projected_kalman_completion_of_squares`, `ProbabilityTheory.posSemidef_projected_kalman_sub`, `ProbabilityTheory.posSemidef_kalmanCovarianceStep_sub_of_posSemidef`, `ProbabilityTheory.posSemidef_kalmanCovarianceStep_sub_of_obsNoise`, `ProbabilityTheory.posSemidef_kalmanMeasUpdateCov_sub_of_info`, `ProbabilityTheory.posSemidef_kalmanCovarianceStep_sub_of_info`, `ProbabilityTheory.posSemidef_predictorKalmanCovTV_sub_of_info`, `ProbabilityTheory.posSemidef_orthogonal_channel_info_sub`, `ProbabilityTheory.posSemidef_predictorKalmanCovTV_orthogonal_channel_sub`.
- `ProbabilityTheory.tvObservabilityGain`, `ProbabilityTheory.tvObservabilityPropagator`, `ProbabilityTheory.tvObservabilityPropagator_mul_pow_eq`, `ProbabilityTheory.tvObservabilityPropagator_zero_of_isUnit`, `ProbabilityTheory.posSemidef_sum_tvObservability_sub_predictorKalmanCovTV`.
- `ProbabilityTheory.exists_norm_predictorKalmanCovTV_le_of_isUniformlyCompletelyObservable`, `ProbabilityTheory.exists_norm_predictorKalmanCovTV_le_of_orthogonal_isObservable`, `ProbabilityTheory.unboundedObsCounterexampleA`, `ProbabilityTheory.unboundedObsCounterexampleH`, `ProbabilityTheory.isUniformlyCompletelyObservable_unboundedObsCounterexample`, `ProbabilityTheory.exists_lt_norm_predictorKalmanCovTV_unboundedObsCounterexample`.

**Literature-linked results**

- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LinearQuadraticGaussian.TimeVaryingObservability (Time-Varying Observability, Kalman-Riccati Monotonicity, and Bounded Error Covariance). (15 declarations; Bougerol 1993; Wonham 1968)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LinearQuadraticGaussian.TimeVaryingObservability (Time-Varying Observability, Kalman-Riccati Monotonicity, and Bounded Error Covariance). (15 declarations; Bougerol 1993; Wonham 1968)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LinearQuadraticGaussian.TimeVaryingObservability (Time-Varying Observability, Kalman-Riccati Monotonicity, and Bounded Error Covariance). (15 declarations; Bougerol 1993; Wonham 1968)
- *theorem, close match* — Proved probabilistic inequalities, ergodic or stochastic control identities, and asymptotic bounds in LinearQuadraticGaussian.TimeVaryingObservability (Time-Varying Observability, Kalman-Riccati Monotonicity, and Bounded Error Covariance). (2 declarations; Bougerol 1993; Wonham 1968)

**Sources**: [Gibbs 2011](https://doi.org/10.1002/9780470890042), *Advanced Kalman Filtering, Least-Squares and Modeling*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Bougerol 1993](https://doi.org/10.1137/0331041), *Kalman Filtering with Random Coefficients and Contractions*; [Wonham 1968](https://doi.org/10.1137/0306044), *On a Matrix Riccati Equation of Stochastic Control*


