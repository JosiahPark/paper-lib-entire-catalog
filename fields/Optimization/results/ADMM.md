# ADMM

Area `PaperLib.Optimization.ADMM` of DeepMind's PaperLib: 11 modules, 397 public theorems, 72 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdmmSplitting` | 73 | Quadratic-Composite Variable Splitting, Augmented Lagrangian Saddle Points, and ADMM Convergence |
| `Basic` | 41 | Alternating Direction Method of Multipliers: Foundations |
| `Convergence` | 35 | Alternating Direction Method of Multipliers: Ergodic Convergence |
| `Defs` | 46 | Alternating Direction Method of Multipliers: Primal–Dual Variational Foundations |
| `Dual` | 43 | ADMM Dual and Augmented Dual Objectives, Moreau–Yosida Envelope, and Smoothness |
| `ExtendedErgodic` | 27 | Extended-Real ADMM and Ergodic $O(1/N)$ Convergence |
| `ExtendedPointwise` | 11 | Alternating Direction Method of Multipliers: Extended-Real Pointwise Convergence |
| `Lyapunov` | 23 | Boyd–ADMM Lyapunov Function, Shift Invariance, Monotonicity, and Sharpness Witnesses |
| `Pointwise` | 13 | Alternating Direction Method of Multipliers: Pointwise Convergence |
| `SgsAdmm` | 21 | Multi-Block Symmetric Gauss–Seidel ADMM Convergence and Sharpness Witnesses |
| `SgsDecomposition` | 64 | Symmetric Gauss–Seidel Block Decomposition, Multi-Block KKT Theory, and Rank-One Inversion |

### Quadratic-Composite Variable Splitting, Augmented Lagrangian Saddle Points, and ADMM Convergence

`PaperLib.Optimization.ADMM.AdmmSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ADMM/AdmmSplitting.lean) · 73 public theorems · 14 definitions · 1,073 lines

Flags: 1 formalization caveat

Variable splitting, Augmented Lagrangian saddle points, KKT equivalences, Fenchel–Rockafellar multiplier existence, and ADMM convergence for $\min_{x \in \mathbb{R}^N} \{\frac{\mu}{2}\|A x - b\|_2^2 + G(L x)\}$ ($A \in \mathbb{R}^{n \times N}$, $L \in \mathbb{R}^{M \times N}$, $b \in \mathbb{R}^n$, $G \colon \mathbb{R}^M \to \overline{\mathbb{R}}$, $\mu, \beta > 0$) on plain triples `(N → ℝ) × (M → ℝ) × (M → ℝ)` reusing `TauCeti.subdifferential`, `TauCeti.proximalMap`, `Matrix.vecL2NormSq`, and `TauCeti.HasFenchelQualification.subdifferential_add_comp_eq`.

**Main declarations**

- **Splitting & Augmented Lagrangian**: `dotPairing`, `admmCompositeObj`, `admmSplitObj`, `IsSplitConstrainedMin`, `isSplitConstrainedMin_iff`, `augLagrangian`, `IsAugLagSaddlePoint`.
- **Saddle points, KKT & existence**: `IsAugLagSaddlePoint.eq_mulVec`, `IsAugLagSaddlePoint.augLagrangian_eq_admmCompositeObj`, `IsAugLagSaddlePoint.isSplitConstrainedMin`, `IsAugLagSaddlePoint.admmCompositeObj_le`, `IsAugLagSaddlePoint.normal_eq`, `IsAugLagSaddlePoint.mem_subdifferential`, `isAugLagSaddlePoint_of_kkt`, `isAugLagSaddlePoint_iff_kkt`, `exists_isAugLagSaddlePoint_of_bounded_nhds`, `exists_isAugLagSaddlePoint`.
- **ADMM & fixed points**: `admmAuxV`, `admmAuxQ`, `admmXNormal`, `admmXNormal_isHermitian`, `admmXNormal_posDef`, `admmStepX`, `admmStepT`, `admmStepLam`, `admmStep`, `admmXNormal_mulVec_admmStepX`, `augLagrangian_eq_x_quad_add`, `isMin_augLagrangian_x_iff_eq_admmStepX`, `augLagrangian_eq_t_prox_add`, `isMin_augLagrangian_t_iff_eq_admmStepT`, `admmStepLam_mem_subdifferential`, `admmStep_normal_residual_eq`, `admmStep_eq_self_iff_isAugLagSaddlePoint`, `admmCompositeObj_le_of_admmStep_eq_self`.
- **Fejér convergence & witnesses**: `admmLyapunov`, `admmLyapunov_nonneg`, `admmLyapunov_eq_zero_iff`, `admmLyapunov_admmStep_add_le`, `admmLyapunov_admmStep_add_residuals_le`, `antitone_admmLyapunov_iterate`, `sum_admmStep_residuals_le`, `summable_admmStep_residuals`, `summable_admmStep_residuals_succ`, `tendsto_admmStep_primal_residual_zero`, `tendsto_admmStep_dual_step_zero`, `tendsto_admmStep_fidelity_diff_zero`, `exists_isSplitConstrainedMin_fin2`, `exists_not_isSplitConstrainedMin_fin2`, `exists_isAugLagSaddlePoint_fin2`, `exists_not_isAugLagSaddlePoint_fin2`.

**Sources**: [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Boyd, Parikh, Chu et al. 2011](https://doi.org/10.1561/2200000016), *Distributed Optimization and Statistical Learning via the Alternating Direction Method of Multipliers*; [Gabay & Mercier 1976](https://doi.org/10.1016/0898-1221(76)90003-1), *A dual algorithm for the solution of nonlinear variational problems via finite element approximation*; [He & Yuan 2012](https://doi.org/10.1137/110836936), *On the O(1/n) Convergence Rate of the Douglas–Rachford Alternating Direction Method*


### Alternating Direction Method of Multipliers: Foundations

`PaperLib.Optimization.ADMM.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ADMM/Basic.lean) · 41 public theorems · 7 definitions · 875 lines

Foundational theory of the Alternating Direction Method of Multipliers (ADMM) on real inner product and Hilbert spaces `H₁`, `H₂`, `H₃` with bounded linear operators `A : H₁ →L[ℝ] H₃`, `B : H₂ →L[ℝ] H₃`, shift `c : H₃`, and penalty parameter `ρ : ℝ`:

- **Lagrangian, augmented Lagrangian, and saddle points**: `ADMM.admmLagrangian`, `ADMM.admmAugLagrangian`, `ADMM.IsAdmmSaddlePoint`, `ADMM.IsAdmmSaddlePoint.primal_feasible`, `ADMM.IsAdmmSaddlePoint.primal_optimal`, and `ADMM.IsAdmmSaddlePoint.augLagrangian_saddle`.
- **ADMM subproblems and dual ascent**: `ADMM.IsAdmmXMin`, `ADMM.isAdmmXMin_iff_augLagrangian`, `ADMM.isAdmmXMin_iff_isLinearRegMin`, `ADMM.subgrad_of_isAdmmXMin`, `ADMM.isAdmmXMin_iff_mem_hilbertSubdiff`, `ADMM.IsAdmmZMin`, `ADMM.isAdmmZMin_iff_augLagrangian`, `ADMM.IsInexactZUpdate`, `ADMM.subgrad_of_isAdmmZMin`, `ADMM.isAdmmZMin_of_subgrad`, and `ADMM.admmDualUpdate`.
- **Indicator constraints and nearest-point projections**: `ADMM.isAdmmZMin_charIndicator_iff_nearestPointProj` and `ADMM.existsUnique_isAdmmZMin_charIndicator`.
- **Concrete witnesses and sharpness**: `ADMM.quadIci_isAdmmSaddlePoint`, `ADMM.quadIci_isAdmmXMin_iff`, `ADMM.quadIci_isAdmmZMin_iff`, `ADMM.quadIci_nontrivial_step_witness`, `ADMM.exists_nontrivial_admm_saddle_and_updates`, `ADMM.exists_not_isAdmmSaddlePoint_infeasible`, and `ADMM.exists_isAdmmXMin_not_subgrad_nonconvex`.

**Main declarations**

- `ADMM.admmLagrangian`, `ADMM.admmAugLagrangian`, `ADMM.IsAdmmSaddlePoint`, `ADMM.IsAdmmSaddlePoint.primal_feasible`.
- `ADMM.IsAdmmXMin`, `ADMM.isAdmmXMin_iff_augLagrangian`, `ADMM.subgrad_of_isAdmmXMin`, `ADMM.isAdmmXMin_iff_mem_hilbertSubdiff`.
- `ADMM.IsAdmmZMin`, `ADMM.IsInexactZUpdate`, `ADMM.subgrad_of_isAdmmZMin`, `ADMM.admmDualUpdate`.
- `ADMM.isAdmmZMin_charIndicator_iff_nearestPointProj`, `ADMM.existsUnique_isAdmmZMin_charIndicator`.

**Sources**: [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Boyd, Parikh, Chu et al. 2011](https://doi.org/10.1561/2200000016), *Distributed Optimization and Statistical Learning via the Alternating Direction Method of Multipliers*; [Gabay & Mercier 1976](https://doi.org/10.1016/0898-1221(76)90003-1), *A dual algorithm for the solution of nonlinear variational problems via finite element approximation*


### Alternating Direction Method of Multipliers: Ergodic Convergence

`PaperLib.Optimization.ADMM.Convergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ADMM/Convergence.lean) · 35 public theorems · 3 definitions · 1,263 lines

Flags: 1 formalization caveat

Global ergodic convergence theory and perturbation analysis for the Alternating Direction Method of Multipliers (ADMM) on real inner product and Hilbert spaces `H₁`, `H₂`, `H₃` with bounded linear operators `A : H₁ →L[ℝ] H₃`, `B : H₂ →L[ℝ] H₃`, right-hand side `c : H₃`, and penalty parameter `ρ > 0`:

- **Ergodic averages**: `ADMM.ergodicAvg`, `ADMM.map_ergodicAvg`, `ADMM.ergodicAvg_mem_of_convex`, and `ADMM.convexOn_eval_ergodicAvg`.
- **Inexact ADMM trajectories and telescoping variational bounds**: `ADMM.IsInexactAdmmTraj`, `ADMM.admm_step_variational_le`, and `ADMM.ergodic_telescoping_le`.
- **Exact ADMM $O(1/N)$ ergodic convergence**: `ADMM.exact_admm_ergodic_rate` and `ADMM.exact_admm_admmLagrangian_le`.
- **Bounded-perturbation $O(1/N) + O(\varepsilon)$ ergodic convergence**: `ADMM.inexact_admm_bounded_rate` and `ADMM.inexact_admm_actual_lagrangian_le`.
- **Lyapunov stability and $O(1/N)$ ergodic convergence under summable perturbations**: `ADMM.admmLyapunovEnergy`, `ADMM.sqrt_admmLyapunovEnergy_succ_le`, and `ADMM.summable_inexact_admm_rate`.
- **Concrete witnesses and sharpness**: `ADMM.quadIci_exact_admm_witness`, `ADMM.exists_hilbert_exact_admm_traj`, and `ADMM.const_err_inexact_admm_witness`.

**Main declarations**

- `ADMM.ergodicAvg`, `ADMM.ergodicAvg_zero`, `ADMM.ergodicAvg_one`, `ADMM.map_ergodicAvg`, `ADMM.convexOn_eval_ergodicAvg`.
- `ADMM.IsInexactAdmmTraj`, `ADMM.admm_step_variational_le`, `ADMM.ergodic_telescoping_le`.
- `ADMM.exact_admm_ergodic_rate`, `ADMM.exact_admm_admmLagrangian_le`.
- `ADMM.inexact_admm_bounded_rate`, `ADMM.inexact_admm_actual_lagrangian_le`.
- `ADMM.admmLyapunovEnergy`, `ADMM.sqrt_admmLyapunovEnergy_succ_le`, `ADMM.summable_inexact_admm_rate`.
- `ADMM.quadIci_exact_admm_witness`, `ADMM.exists_hilbert_exact_admm_traj`, `ADMM.const_err_inexact_admm_witness`.

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [He & Yuan 2012](https://doi.org/10.1137/110836936), *On the O(1/n) Convergence Rate of the Douglas–Rachford Alternating Direction Method*; [Boyd, Parikh, Chu et al. 2011](https://doi.org/10.1561/2200000016), *Distributed Optimization and Statistical Learning via the Alternating Direction Method of Multipliers*


### Alternating Direction Method of Multipliers: Primal–Dual Variational Foundations

`PaperLib.Optimization.ADMM.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ADMM/Defs.lean) · 46 public theorems · 14 definitions · 1,150 lines

Flags: 1 formalization caveat

Foundational primal–dual definitions, optimality characterizations, one-step variational inequalities, and Euclidean matrix-operator specializations for the two-block Alternating Direction Method of Multipliers (ADMM) solving `min_{x ∈ X, z ∈ Z} (θ₁ x + θ₂ z)` subject to `A x + B z = c` on real Hilbert spaces `X`, `Z`, and `Y`:

1. **Lagrangians and residuals (`Optimization.ADMM`)**: `primalResidual`, `dualResidual`, `lagrangian`, `augLagrangian`, `scaledPenalty_eq`, `augLagrangian_scaled`, `xSubproblemObj`, and `zSubproblemObj` with `_def` and `@[simp, grind =]` `_apply` APIs.
2. **KKT triples and Lagrangian saddle points**: `IsKKT`, `IsSaddlePoint`, exact two-way equivalence `isKKT_iff_isSaddlePoint` under properness of `θ₁` and `θ₂`, constrained primal optimality `IsKKT.primal_le`, and augmented-Lagrangian saddle-point domination `IsKKT.augLagrangian_saddle` for `0 ≤ ρ`.
3. **General ADMM step, trajectories, variational inequalities, and fixed-point KKT equivalence**: `IsADMMStep`, `isADMMStep_iff_augLagrangian_of_finite`, `IsADMMTrajectory`, `IsADMMStep.neg_adjoint_mem_subdifferential_z`, `IsADMMStep.variational_inequality_z`, `IsADMMStep.neg_adjoint_mem_subdifferential_x`, `IsADMMStep.variational_inequality_x`, `isADMMStep_of_subdifferential`, `isADMMStep_iff_subdifferential`, and `isADMMStep_self_iff_isKKT`.
4. **Euclidean matrix-operator and quadratic-plus-proximal specialization**: `euclideanMatrixCLM`, `euclideanMatrixCLM_adjoint`, `posDef_add_smul_transpose_mul_of_posDef`, `posDef_add_smul_transpose_mul_of_ker`, `euclideanQuadXUpdate`, `isMinOn_euclideanQuadXSubproblem`, `consensusProxZUpdate`, `isMinOn_consensusProxZSubproblem`, `consensusScaledADMMStep`, and `isADMMStep_consensusScaledADMMStep`.
5. **Non-vacuity and non-tautology witnesses**: `exists_nontrivial_kkt_and_admm_fixedPoint` and `exists_feasible_not_isKKT_and_not_admm_fixedPoint` on any nontrivial real Hilbert space.

**Main declarations**

- **Residuals, Lagrangians & block subproblems (`Optimization.ADMM`)**: `primalResidual` (`_def`, `_apply`), `dualResidual` (`_def`, `_apply`), `lagrangian` (`_def`, `_apply`), `augLagrangian` (`_def`, `_apply`), `scaledPenalty_eq`, `augLagrangian_scaled`, `xSubproblemObj` (`_def`, `_apply`), `zSubproblemObj` (`_def`, `_apply`).
- **KKT & saddle-point optimality (`Optimization.ADMM`)**: `IsKKT` (`isKKT_def`, `isKKT_iff`), `IsSaddlePoint` (`isSaddlePoint_def`, `isSaddlePoint_iff`), `isKKT_iff_isSaddlePoint`, `IsKKT.primal_le`, `IsKKT.augLagrangian_saddle`.
- **General ADMM step, trajectories & variational inequalities (`Optimization.ADMM`)**: `IsADMMStep` (`isADMMStep_def`, `isADMMStep_iff`), `isADMMStep_iff_augLagrangian_of_finite`, `IsADMMTrajectory` (`isADMMTrajectory_def`, `isADMMTrajectory_iff`), `IsADMMStep.neg_adjoint_mem_subdifferential_z`, `IsADMMStep.variational_inequality_z`, `IsADMMStep.neg_adjoint_mem_subdifferential_x`, `IsADMMStep.variational_inequality_x`, `isADMMStep_of_subdifferential`, `isADMMStep_iff_subdifferential`, `isADMMStep_self_iff_isKKT`.
- **Euclidean quadratic-plus-proximal specialization (`Optimization.ADMM`)**: `euclideanMatrixCLM` (`_def`, `_apply`, `_adjoint`), `posDef_add_smul_transpose_mul_of_posDef`, `posDef_add_smul_transpose_mul_of_ker`, `euclideanQuadXUpdate` (`_def`), `isMinOn_euclideanQuadXSubproblem`, `consensusProxZUpdate` (`_def`), `isMinOn_consensusProxZSubproblem`, `consensusScaledADMMStep` (`_def`), `isADMMStep_consensusScaledADMMStep`.
- **Nontrivial witnesses (`Optimization.ADMM`)**: `exists_nontrivial_kkt_and_admm_fixedPoint`, `exists_feasible_not_isKKT_and_not_admm_fixedPoint`.

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Boyd, Parikh, Chu et al. 2011](https://doi.org/10.1561/2200000016), *Distributed Optimization and Statistical Learning via the Alternating Direction Method of Multipliers*; [Gabay & Mercier 1976](https://doi.org/10.1016/0898-1221(76)90003-1), *A dual algorithm for the solution of nonlinear variational problems via finite element approximation*


### ADMM Dual and Augmented Dual Objectives, Moreau–Yosida Envelope, and Smoothness

`PaperLib.Optimization.ADMM.Dual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ADMM/Dual.lean) · 43 public theorems · 5 definitions · 1,225 lines

Dual and augmented-dual variational analysis and Moreau–Yosida conjugate smoothness for the two-block Alternating Direction Method of Multipliers solving `min_{x ∈ X, z ∈ Z} (θ₁ x + θ₂ z)` subject to `A x + B z = c` on real Hilbert spaces `X`, `Z`, and `Y`:

1. **Standard and augmented dual objectives (`dualObj`, `augDualObj`)**:
- Infimal Lagrangian and augmented-Lagrangian dual functionals with `_def` and `@[simp, grind =]` `_apply` lemmas, pointwise upper bounds (`dualObj_le_lagrangian`, `augDualObj_le_augLagrangian`), nonnegativity comparison (`dualObj_le_augDualObj`), Fenchel-conjugate decomposition `dualObj_eq_neg_fenchelConjugate`, subdifferential attainment (`dualObj_eq_of_mem_subdifferential`, `toReal_dualObj_eq_of_mem_subdifferential`), weak duality (`dualObj_le_primal_of_feasible`), and KKT strong duality (`IsKKT.dualObj_eq`, `IsKKT.dualObj_ne_bot`, `IsKKT.dualObj_ne_top`, `IsKKT.dualObj_le`, `IsKKT.augDualObj_le`, `IsKKT.augDualObj_eq`).
2. **Dual smoothness under primal strong convexity**:
- When `θ₁` is `μ₁`-strongly convex (`0 < μ₁`) and `θ₂` is `μ₂`-strongly convex (`0 < μ₂`), `dualObj` is finite everywhere (`dualObj_eq_coe_of_stronglyConvex`, `dualObj_ne_bot_of_stronglyConvex`, `dualObj_ne_top_of_stronglyConvex`) and `lam ↦ -(dualObj θ₁ θ₂ A B c lam).toReal` is convex on `Y` and `(‖A‖ ^ 2 / μ₁ + ‖B‖ ^ 2 / μ₂)`-smooth (`TauCeti.HasLipschitzGrad`) with explicit proximal-adjoint Riesz gradient `negDualObjGrad`.
3. **Augmented dual envelope, `(1 / a)`-smoothness under attainment, and optimal-set equivalence**:
- Pointwise subdifferential optimality at tilted multipliers `u_a(lam) = lam + a • r_a(lam)`, Moreau-envelope identities and bounds (`augDualObj_eq_dualObj_sub_half_mul_norm_sq`, `augDualObj_eq_dualObj_sub_div_norm_sq`, `dualObj_sub_div_norm_sq_le_augDualObj`), co-coercivity (`mul_norm_sub_sq_le_inner_of_attainment`) and `(1 / a)`-Lipschitz gradient of `lam ↦ -(augDualObj θ₁ θ₂ A B c a lam).toReal` (`hasLipschitzGrad_neg_toReal_augDualObj_of_attainment`), and exact equivalence of `dualObj = DStar`, `(augDualObj).toReal = DStar`, and `r_a(lam) = 0`.

**Main declarations**

- **Dual & augmented dual objectives (`Optimization.ADMM`)**: `dualObj` (`_def`, `_apply`), `dualObj_le_lagrangian`, `augDualObj` (`_def`, `_apply`), `augDualObj_le_augLagrangian`, `dualObj_le_augDualObj`, `dualObj_le_primal_of_feasible`, `dualObj_sub_div_norm_sq_le_augDualObj`, `dualObj_eq_neg_fenchelConjugate`, `dualObj_eq_of_mem_subdifferential`, `toReal_dualObj_eq_of_mem_subdifferential`, `IsKKT.dualObj_eq`, `IsKKT.dualObj_ne_bot`, `IsKKT.dualObj_ne_top`, `IsKKT.dualObj_le`, `IsKKT.augDualObj_le`, `IsKKT.augDualObj_eq`.
- **Dual smoothness under primal strong convexity (`Optimization.ADMM`)**: `dualPrimalX` (`_def`), `dualPrimalZ` (`_def`), `negDualObjGrad` (`_def`), `neg_adjoint_mem_subdifferential_dualPrimalX`, `neg_adjoint_mem_subdifferential_dualPrimalZ`, `dualObj_eq_coe_of_stronglyConvex`, `dualObj_ne_bot_of_stronglyConvex`, `dualObj_ne_top_of_stronglyConvex`, `convexOn_neg_toReal_dualObj_of_stronglyConvex`, `hasFDerivAt_neg_toReal_dualObj_of_stronglyConvex`, `hasGradientAt_neg_dualObj_of_stronglyConvex`, `lipschitzWith_grad_neg_dualObj_of_stronglyConvex`, `hasLipschitzGrad_neg_dualObj_of_stronglyConvex`.
- **Augmented dual `(1 / a)`-smoothness & optimal-set equivalence (`Optimization.ADMM`)**: `neg_adjoint_mem_subdifferential_of_isMin_augLagrangian`, `augDualObj_eq_dualObj_sub_half_mul_norm_sq`, `augDualObj_eq_dualObj_sub_div_norm_sq`, `augDualObj_ne_bot_of_attainment`, `augDualObj_ne_top_of_attainment`, `mul_norm_sub_sq_le_inner_of_attainment`, `norm_neg_residual_sub_le_of_attainment`, `convexOn_neg_toReal_augDualObj_of_attainment`, `hasFDerivAt_neg_toReal_augDualObj_of_attainment`, `hasLipschitzGrad_neg_toReal_augDualObj_of_attainment`, `dualObj_eq_iff_toReal_augDualObj_eq`, `residual_eq_zero_iff_toReal_augDualObj_eq`.

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Boyd, Parikh, Chu et al. 2011](https://doi.org/10.1561/2200000016), *Distributed Optimization and Statistical Learning via the Alternating Direction Method of Multipliers*; [Gabay & Mercier 1976](https://doi.org/10.1016/0898-1221(76)90003-1), *A dual algorithm for the solution of nonlinear variational problems via finite element approximation*; [Rockafellar 1976](https://doi.org/10.1287/moor.1.2.97), *Augmented Lagrangians and Applications of the Proximal Point Algorithm in Convex Programming*


### Extended-Real ADMM and Ergodic $O(1/N)$ Convergence

`PaperLib.Optimization.ADMM.ExtendedErgodic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ADMM/ExtendedErgodic.lean) · 27 public theorems · 2 definitions · 1,107 lines

Global ergodic convergence and $O(1/\varepsilon)$ iteration-complexity theory (following He and Yuan, 2012) for the Alternating Direction Method of Multipliers (ADMM) when both objective terms `f : H₁ → EReal` and `g : H₂ → EReal` are proper extended-real convex functions on real inner product and Hilbert spaces `H₁`, `H₂`, `H₃`:

- **Extended-real `x`-subproblem optimality**: `ADMM.IsAdmmExtXMin`, `ADMM.isAdmmExtXMin_def`, `ADMM.isAdmmExtXMin_iff`, `ADMM.IsAdmmExtXMin.ne_top_of_ne_top`, `ADMM.isAdmmExtXMin_iff_augLagrangian`, `ADMM.isAdmmExtXMin_coe_iff`, `ADMM.subgrad_of_isAdmmExtXMin`, and `ADMM.isAdmmExtXMin_of_subgrad`.
- **Exact extended-real ADMM trajectories**: `ADMM.IsExactExtAdmmTraj`, `ADMM.isExactExtAdmmTraj_def`, `ADMM.isExactExtAdmmTraj_iff`, domain-finiteness accessors (`.x_ne_top`, `.z_ne_top`, `.ergodicAvg_x_ne_top`, `.ergodicAvg_z_ne_top`), and the real-valued bridge `ADMM.isExactExtAdmmTraj_coe_iff`.
- **Telescoping variational bounds and $O(1/N)$ / $O(1/\varepsilon)$ convergence**: `ADMM.ext_admm_step_variational_le`, `ADMM.ext_admm_ergodic_telescoping_le`, `ADMM.exact_ext_admm_ergodic_rate`, `ADMM.exact_ext_admm_admmLagrangian_le`, `ADMM.exact_ext_admm_eps_optimal`, and `ADMM.exact_ext_admm_exists_eps_optimal`.
- **Concrete witnesses and sharpness**: two-sided box plus half-line indicator ADMM witness (`ADMM.quadIccIci_isAdmmSaddlePoint`, `ADMM.quadIccIci_isAdmmExtXMin_iff`, `ADMM.quadIccIci_exact_ext_admm_witness`) and an extended-real non-convex sharpness counterexample (`ADMM.exists_isAdmmExtXMin_not_subgrad_nonconvex`).

**Main declarations**

- `ADMM.IsAdmmExtXMin`, `ADMM.isAdmmExtXMin_def`, `ADMM.isAdmmExtXMin_iff`, `ADMM.IsAdmmExtXMin.ne_top_of_ne_top`, `ADMM.isAdmmExtXMin_iff_augLagrangian`, `ADMM.isAdmmExtXMin_coe_iff`, `ADMM.subgrad_of_isAdmmExtXMin`, `ADMM.isAdmmExtXMin_of_subgrad`.
- `ADMM.IsExactExtAdmmTraj`, `ADMM.isExactExtAdmmTraj_def`, `ADMM.isExactExtAdmmTraj_iff`, `ADMM.IsExactExtAdmmTraj.isAdmmExtXMin`, `ADMM.IsExactExtAdmmTraj.isAdmmZMin`, `ADMM.IsExactExtAdmmTraj.lam_succ_eq`, `ADMM.IsExactExtAdmmTraj.x_ne_top`, `ADMM.IsExactExtAdmmTraj.z_ne_top`, `ADMM.IsExactExtAdmmTraj.ergodicAvg_x_ne_top`, `ADMM.IsExactExtAdmmTraj.ergodicAvg_z_ne_top`, `ADMM.isExactExtAdmmTraj_coe_iff`.
- `ADMM.ext_admm_step_variational_le`, `ADMM.ext_admm_ergodic_telescoping_le`, `ADMM.exact_ext_admm_ergodic_rate`, `ADMM.exact_ext_admm_admmLagrangian_le`, `ADMM.exact_ext_admm_eps_optimal`, `ADMM.exact_ext_admm_exists_eps_optimal`.
- `ADMM.quadIccIci_isAdmmSaddlePoint`, `ADMM.quadIccIci_isAdmmExtXMin_iff`, `ADMM.quadIccIci_exact_ext_admm_witness`, `ADMM.exists_isAdmmExtXMin_not_subgrad_nonconvex`.

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [He & Yuan 2012](https://doi.org/10.1137/110836936), *On the O(1/n) Convergence Rate of the Douglas–Rachford Alternating Direction Method*; [Boyd, Parikh, Chu et al. 2011](https://doi.org/10.1561/2200000016), *Distributed Optimization and Statistical Learning via the Alternating Direction Method of Multipliers*


### Alternating Direction Method of Multipliers: Extended-Real Pointwise Convergence

`PaperLib.Optimization.ADMM.ExtendedPointwise` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ADMM/ExtendedPointwise.lean) · 11 public theorems · 0 definitions · 1,014 lines

Pointwise residual, objective, and dual multiplier convergence theory for exact two-block ADMM trajectories `ADMM.IsExactExtAdmmTraj` where **both** objective terms `f : H₁ → EReal` and `g : H₂ → EReal` are extended real-valued (in particular allowing hard convex indicator constraints in both primal blocks), extending `PaperLib.Optimization.ADMM.Pointwise` and `PaperLib.Optimization.ADMM.ExtendedErgodic` (`ADMM.IsAdmmExtXMin`, `ADMM.IsExactExtAdmmTraj`, `ADMM.ext_admm_step_variational_le`) to pointwise convergence:

- **Consecutive-step inner-product nonpositivity and Lyapunov descent**: `ADMM.ext_admm_step_residual_inner_nonpos`, `ADMM.admmLyapunovEnergy_ext_step_zero_le`, `ADMM.admmLyapunovEnergy_ext_step_le`, `ADMM.admmLyapunovEnergy_ext_antitone`, and `ADMM.admmLyapunovEnergy_ext_tendsto`.
- **Pointwise residual, objective, and finite-dimensional dual convergence**: `ADMM.ext_admm_residual_tendsto_zero`, `ADMM.ext_admm_objective_tendsto`, `ADMM.isAdmmSaddlePoint_of_ext_lam_subseq`, `ADMM.exists_isAdmmSaddlePoint_tendsto_ext_lam`, and `ADMM.ext_admm_pointwise_convergence`.
- **Concrete two-block constrained witness**: `ADMM.box_ext_admm_pointwise_witness` on `EuclideanSpace ℝ (Fin 2)` with proper `EReal` domains on both `f` and `g`.

**Main declarations**

- `ADMM.ext_admm_step_residual_inner_nonpos`, `ADMM.admmLyapunovEnergy_ext_step_zero_le`, `ADMM.admmLyapunovEnergy_ext_step_le`, `ADMM.admmLyapunovEnergy_ext_antitone`, `ADMM.admmLyapunovEnergy_ext_tendsto`.
- `ADMM.ext_admm_residual_tendsto_zero`, `ADMM.ext_admm_objective_tendsto`.
- `ADMM.isAdmmSaddlePoint_of_ext_lam_subseq`, `ADMM.exists_isAdmmSaddlePoint_tendsto_ext_lam`, `ADMM.ext_admm_pointwise_convergence`.
- `ADMM.box_ext_admm_pointwise_witness`.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Boyd, Parikh, Chu et al. 2011](https://doi.org/10.1561/2200000016), *Distributed Optimization and Statistical Learning via the Alternating Direction Method of Multipliers*; [He & Yuan 2012](https://doi.org/10.1137/110836936), *On the O(1/n) Convergence Rate of the Douglas–Rachford Alternating Direction Method*


### Boyd–ADMM Lyapunov Function, Shift Invariance, Monotonicity, and Sharpness Witnesses

`PaperLib.Optimization.ADMM.Lyapunov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ADMM/Lyapunov.lean) · 23 public theorems · 2 definitions · 779 lines

Primal zero-centering / shift invariance (`shiftPrimalFun`), the Boyd–ADMM Lyapunov functional `admmLyapunov`, its exact one-step Fejér-type monotonicity inequality along any `IsADMMStep`, and nontrivial positive and sharpness witnesses on real Hilbert spaces:

1. **Primal zero-centering / shift invariance (`shiftPrimalFun`)**:
- Recentering `θ₁'(u) = θ₁(u + xStar) - (θ₁ xStar).toReal` and `θ₂'(w) = θ₂(w + zStar) - (θ₂ zStar).toReal` around a KKT triple `(xStar, zStar, lamStar)` maps `c` to `0` and `(xStar, zStar)` to `(0, 0)` with `θ₁' 0 = 0`, `θ₂' 0 = 0`, preserves `IsProper`, `InGamma0`, and `IsOperatorStronglyConvex`, preserves `IsKKT`, `IsADMMStep`, and `IsADMMTrajectory`, and shifts `dualObj` by `(θ₁ xStar).toReal + (θ₂ zStar).toReal` so the dual optimality gap at `lam` reduces to `-(dualObj θ₁' θ₂' A B 0 lam).toReal`.
2. **Boyd–ADMM Lyapunov function and monotonicity (`admmLyapunov`)**:
- `admmLyapunov B ρ zStar lamStar z lam = (1 / (2 * ρ)) * ‖lam - lamStar‖ ^ 2 + (ρ / 2) * ‖B (z - zStar)‖ ^ 2`.
- Unconditional single-step Fejér-type Lyapunov inequality (`IsADMMStep.admmLyapunov_add_sub_le`) from arbitrary `(z, lam)`: `admmLyapunov B ρ zStar lamStar zNext lamNext + (ρ / 2) * ‖(A xNext + B zNext - c) - B (zNext - z)‖ ^ 2 ≤ admmLyapunov B ρ zStar lamStar z lam`, yielding unconditional monotonicity `IsADMMStep.admmLyapunov_le`.
- Boyd Appendix A separated residual dissipation (`IsADMMStep.admmLyapunov_add_le_of_prev_z`, `IsADMMTrajectory.admmLyapunov_add_le_succ`): whenever `-B† lam ∈ ∂θ₂(z)` (which holds automatically at `k + 1` along any `IsADMMTrajectory`), `admmLyapunov B ρ zStar lamStar zNext lamNext + (ρ / 2) * ‖A xNext + B zNext - c‖ ^ 2 + (ρ / 2) * ‖B (zNext - z)‖ ^ 2 ≤ admmLyapunov B ρ zStar lamStar z lam`.
3. **Nontrivial positive and sharpness witnesses**:
- `exists_strict_admmLyapunov_decrease_and_dual_smoothness`: on `[Nontrivial H]`, explicit ADMM instance with `IsKKT`, `IsADMMStep`, strict Lyapunov decrease `V(k + 1) < V(k)`, and global `HasLipschitzGrad` of `-(dualObj ·).toReal`.
- `exists_dualObj_eq_bot_of_not_stronglyConvex`: on `[Nontrivial H]`, convex proper `Γ₀` instance (zero primal objectives without strong convexity) where `dualObj lam = ⊥` for every `lam ≠ 0` and `(0, 0, 0)` is a KKT point, witnessing sharpness of primal strong convexity for global finiteness and smoothness of `dualObj`.

**Main declarations**

- **Primal zero-centering / shift invariance (`Optimization.ADMM`)**: `shiftPrimalFun` (`_def`, `_apply`, `_zero`), `isProper_shiftPrimalFun`, `mem_subdifferential_shiftPrimalFun_iff`, `inGamma0_shiftPrimalFun`, `isOperatorStronglyConvex_shiftPrimalFun`, `IsKKT.shift_to_zero`, `isADMMStep_shift_to_zero_iff`, `IsADMMStep.shift_to_zero`, `IsADMMTrajectory.shift_to_zero`, `dualObj_shift_to_zero`, `dualGap_eq_neg_toReal_shift_to_zero`.
- **Boyd–ADMM Lyapunov monotonicity & witnesses (`Optimization.ADMM`)**: `admmLyapunov` (`_def`, `_apply`), `admmLyapunov_nonneg`, `admmLyapunov_self`, `IsADMMStep.admmLyapunov_add_sub_le`, `IsADMMStep.admmLyapunov_le`, `IsADMMStep.admmLyapunov_add_le_of_prev_z`, `IsADMMTrajectory.admmLyapunov_add_le_succ`, `exists_strict_admmLyapunov_decrease_and_dual_smoothness`, `exists_dualObj_eq_bot_of_not_stronglyConvex`.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Boyd, Parikh, Chu et al. 2011](https://doi.org/10.1561/2200000016), *Distributed Optimization and Statistical Learning via the Alternating Direction Method of Multipliers*; [He & Yuan 2012](https://doi.org/10.1137/110836936), *On the O(1/n) Convergence Rate of the Douglas–Rachford Alternating Direction Method*


### Alternating Direction Method of Multipliers: Pointwise Convergence

`PaperLib.Optimization.ADMM.Pointwise` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ADMM/Pointwise.lean) · 13 public theorems · 0 definitions · 1,005 lines

Pointwise residual, objective, and dual multiplier convergence theory for exact ADMM trajectories (`∀ k, e (k + 1) = 0`) at a saddle point `(xStar, zStar, lamStar)` on real inner product and finite-dimensional Hilbert spaces, following Boyd et al. Section 3.2:

- **Residual--difference inner-product nonpositivity and Lyapunov descent**: `ADMM.admm_exact_step_residual_inner_nonpos`, `ADMM.admmLyapunovEnergy_exact_step_zero_le`, `ADMM.admmLyapunovEnergy_exact_step_le`, `ADMM.admmLyapunovEnergy_exact_antitone`, and `ADMM.admmLyapunovEnergy_exact_tendsto` (valid on arbitrary inner product spaces without finite-dimensionality).
- **Pointwise residual and objective convergence**: `ADMM.exact_admm_residual_tendsto_zero` and `ADMM.exact_admm_objective_tendsto` (showing `A (x k) + B (z k) - c → 0`, `B (z (k + 1) - z k) → 0`, uniform Lyapunov boundedness, convergence of every saddle-point Lyapunov sequence, `∀ k, g (z (k + 1)) ≠ ⊤`, and `f (x k) + (g (z k)).toReal → f xStar + (g zStar).toReal` without `[FiniteDimensional ℝ H₃]`).
- **Dual cluster-point optimality and finite-dimensional dual convergence**: `ADMM.isAdmmSaddlePoint_of_lam_subseq` (without `[FiniteDimensional ℝ H₃]`), `ADMM.exists_isAdmmSaddlePoint_tendsto_lam` (via compactness of closed balls in finite-dimensional `H₃` and Opial difference cancellation `V_k(μ₁) - V_k(μ₂)`), and the unified theorem `ADMM.exact_admm_pointwise_convergence`.
- **Concrete witnesses**: `ADMM.quadIci_saddle_dual_eq`, `ADMM.quadIci_exact_admm_pointwise_witness`, and `ADMM.euclideanTwo_exact_admm_pointwise_witness` (non-scalar witness on `EuclideanSpace ℝ (Fin 2)`).

**Main declarations**

- `ADMM.admm_exact_step_residual_inner_nonpos`, `ADMM.admmLyapunovEnergy_exact_step_zero_le`, `ADMM.admmLyapunovEnergy_exact_step_le`, `ADMM.admmLyapunovEnergy_exact_antitone`, `ADMM.admmLyapunovEnergy_exact_tendsto`.
- `ADMM.exact_admm_residual_tendsto_zero`, `ADMM.exact_admm_objective_tendsto`.
- `ADMM.isAdmmSaddlePoint_of_lam_subseq`, `ADMM.exists_isAdmmSaddlePoint_tendsto_lam`, `ADMM.exact_admm_pointwise_convergence`.
- `ADMM.quadIci_saddle_dual_eq`, `ADMM.quadIci_exact_admm_pointwise_witness`, `ADMM.euclideanTwo_exact_admm_pointwise_witness`.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Boyd, Parikh, Chu et al. 2011](https://doi.org/10.1561/2200000016), *Distributed Optimization and Statistical Learning via the Alternating Direction Method of Multipliers*; [Gabay & Mercier 1976](https://doi.org/10.1016/0898-1221(76)90003-1), *A dual algorithm for the solution of nonlinear variational problems via finite element approximation*


### Multi-Block Symmetric Gauss–Seidel ADMM Convergence and Sharpness Witnesses

`PaperLib.Optimization.ADMM.SgsAdmm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ADMM/SgsAdmm.lean) · 21 public theorems · 8 definitions · 1,390 lines

This module establishes the global convergence theory and domain-authentic witnesses for the symmetric Gauss–Seidel based alternating direction method of multipliers (`sGS-ADMM`), building on the block Schur-complement decomposition and KKT theory in `PaperLib.Analysis.Optimization.SgsDecomposition`:

1. **Multi-Block `sGS-ADMM` Algorithm and Convergence (`τ ∈ (0, (1 + √5) / 2)`)**: fixed-point KKT characterization, unified Lyapunov energy contraction for `0 < τ ≤ 1` and `1 ≤ τ < (1 + √5) / 2`, boundedness, vanishing residuals, and full-sequence convergence.
2. **Non-Vacuity and Sharpness Witnesses**: nontrivial `Fin 2` witnesses (`τ = 3 / 2`, negative KKT, singular `Q` with SPD `Q + S`, singular rank-one matrix, and `τ = 2` divergence).

**Main declarations**

- **`sGS-ADMM` algorithm & convergence**: `Optimization.sgsAdmmStepY`, `Optimization.sgsAdmmStepX`, `Optimization.sgsAdmmStepZ`, `Optimization.sgsAdmmStep`, `Optimization.sgsAdmmIter`, `Optimization.sgsAdmmStepY_mem_subdifferential`, `Optimization.sgsAdmmStep_eq_self_iff_kkt`, `Optimization.sgsAdmmLyapunovCoeff`, `Optimization.sgsAdmmLyapunov`, `Optimization.sgsAdmmLyapunov_step_ineq`, `Optimization.antitone_sgsAdmmLyapunov_iter`, `Optimization.tendsto_sgsAdmmIter`.
- **Witnesses**: `Optimization.exists_sgsAdmm_goldenRatio_witness_fin2`, `Optimization.exists_not_isSgsAdmmKKT_fin2`, `Optimization.exists_singular_blockQuadOp_with_spd_sgs`, `Optimization.exists_not_isUnit_rankOne_singular_fin2`, `Optimization.exists_sgsAdmm_divergent_tau_two_fin2`.

**Sources**: [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Bertsekas 1982](https://doi.org/10.1016/c2013-0-10366-2), *Constrained Optimization and Lagrange Multiplier Methods*; [Li, Sun & Toh 2014](https://doi.org/10.1007/s10107-014-0850-5), *A Schur complement based semi-proximal ADMM for convex quadratic conic programming and extensions*; [Boyd, Parikh, Chu et al. 2011](https://doi.org/10.1561/2200000016), *Distributed Optimization and Statistical Learning via the Alternating Direction Method of Multipliers*


### Symmetric Gauss–Seidel Block Decomposition, Multi-Block KKT Theory, and Rank-One Inversion

`PaperLib.Optimization.ADMM.SgsDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ADMM/SgsDecomposition.lean) · 64 public theorems · 17 definitions · 1,108 lines

Flags: 1 formalization caveat

This module develops the operator-theoretic, variational, and matrix-algebraic foundations of the symmetric Gauss–Seidel based alternating direction method of multipliers (`sGS-ADMM`):

1. **Finite-Dimensional SPD Inversion and Coercivity**: bounded inverse `spdInv` of a symmetric positive definite operator on a finite-dimensional real inner product space, preserving `IsSPD` and guaranteeing quadratic coercivity.
2. **Symmetric Gauss–Seidel (sGS) Block Schur-Complement Decomposition** on finite-dimensional real inner product spaces `X₁, X₂`: given `IsSPD Q₁₁`, `IsSPD Q₂₂`, and `Q₁₂ : X₂ →L[ℝ] X₁`, the 3-step backward–forward sweep `x̂₁ → x₂⁺ → x₁⁺` is equivalent to solving the proximal majorized system `(Q + S) x⁺ = r + S xᵏ` where `S = blockOp 0 0 0 (Q₁₂† Q₁₁⁻¹ Q₁₂)` is self-adjoint positive semidefinite, and `Q + S` admits an exact block Cholesky factorization guaranteeing strict positive definiteness even when `Q` itself is singular.
3. **Multi-Block `sGS-ADMM` Primal–Dual KKT and Saddle-Point Theory**: primal composite objective, augmented Lagrangian, Lagrange dual objective, weak duality, strong duality, primal/dual optimality from KKT, and full equivalence between augmented-Lagrangian saddle points and KKT solutions.
4. **Rank-One Sherman–Morrison–Woodbury Matrix Inverse Formula**: explicit two-sided inverse of `a • 1 + b • vecMulVec v v` over any field, specialized to the Laplacian-Gram system `I + σ (2 n I - 2 e eᵀ)`.

**Main declarations**

- **SPD inversion & coercivity**: `Optimization.spdEquiv`, `Optimization.spdInv`, `Optimization.apply_spdInv`, `Optimization.spdInv_apply`, `Optimization.isSPD_spdInv`, `Optimization.IsSPD.exists_coercive`.
- **Block operators & sGS decomposition**: `Optimization.blockOp`, `Optimization.blockQuadOp`, `Optimization.sgsProxOp`, `Optimization.isSelfAdjoint_sgsProxOp`, `Optimization.inner_sgsProxOp_nonneg`, `Optimization.sgsUpperFactor`, `Optimization.sgsLowerFactor`, `Optimization.sgsDiagFactor`, `Optimization.blockQuadOp_add_sgsProxOp_eq_cholesky`, `Optimization.isSPD_blockQuadOp_add_sgsProxOp`, `Optimization.exists_coercive_blockQuadOp_add_sgsProxOp`, `Optimization.sgsSweepHat`, `Optimization.sgsSweepX₂`, `Optimization.sgsSweepX₁`, `Optimization.sgsSweep`, `Optimization.sgsSweep_decomposition`, `Optimization.isMinOn_sgsMajorizedQuad_iff`, `Optimization.isMinOn_sgsSweepHat_iff`, `Optimization.isMinOn_sgsSweepX₂_iff`, `Optimization.isMinOn_sgsSweepX₁_iff`.
- **Multi-block `sGS-ADMM` KKT & duality**: `Optimization.sgsAdmmPrimalObj`, `Optimization.sgsAdmmAugLag`, `Optimization.sgsAdmmDualObj`, `Optimization.IsSgsAdmmKKT`, `Optimization.IsSgsAdmmSaddlePoint`, `Optimization.sgsAdmmDualObj_le_primalObj`, `Optimization.IsSgsAdmmKKT.primal_optimal`, `Optimization.IsSgsAdmmKKT.dual_optimal`, `Optimization.IsSgsAdmmKKT.strong_duality`, `Optimization.isSgsAdmmSaddlePoint_iff_kkt`.
- **Rank-one Sherman–Morrison–Woodbury inverse**: `Optimization.smul_one_add_smul_vecMulVec_mul_inv`, `Optimization.inv_mul_smul_one_add_smul_vecMulVec`, `Optimization.isUnit_smul_one_add_smul_vecMulVec`, `Optimization.inv_smul_one_add_smul_vecMulVec`, `Optimization.one_add_smul_laplacianGram_eq`, `Optimization.laplacianGram_mul_inv_eq_one`, `Optimization.inv_mul_laplacianGram_eq_one`, `Optimization.isUnit_one_add_smul_laplacianGram`, `Optimization.inv_one_add_smul_laplacianGram`.

**Sources**: [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Li, Sun & Toh 2014](https://doi.org/10.1007/s10107-014-0850-5), *A Schur complement based semi-proximal ADMM for convex quadratic conic programming and extensions*; [Boyd, Parikh, Chu et al. 2011](https://doi.org/10.1561/2200000016), *Distributed Optimization and Statistical Learning via the Alternating Direction Method of Multipliers*


