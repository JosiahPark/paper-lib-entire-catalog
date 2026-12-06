# Robust Control

Area `PaperLib.Optimization.RobustControl` of DeepMind's PaperLib: 14 modules, 488 public theorems, 122 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BlockSProcedure` | 6 | Full Block S-Procedure and Compact Finsler Lemma |
| `BoundedReal` | 13 | Continuous-Time Bounded Real Lemma and Frequency-Response LMIs |
| `ClosedLoop` | 46 | Infinite-Dimensional Closed-Loop Feedback Realizations and Semigroup Exponential Stability |
| `DiscreteLFT` | 70 | Discrete-Time Multidimensional Linear Fractional Transformations |
| `DiscreteLFTFeedback` | 54 | `ℓ₂` Well-Posedness, Star-Product Expansions, and Sharpness Witnesses for Discrete LFTs |
| `DiscreteLFTRealization` | 40 | Kalman Realization Theory for Discrete-Time Multidimensional LFTs |
| `DiscreteLFTStability` | 26 | Blockwise Quadratic Stability, Kalman Reduction, and `ℓ₂` Well-Posedness for Discrete LFTs |
| `H2Norm` | 38 | Continuous-Time $\mathcal{H}_2$ Norm, Controllability Gramian, and Strict Lyapunov LMIs |
| `HInftyCertificate` | 79 | H∞ Frequency-Grid Certificates, Katz Bounds, and Boyd–Balakrishnan Peak Regularity |
| `InfiniteDimLTI` | 74 | Infinite-Dimensional LTI Realizations, Lower LFTs, Exponential Stability, and Boundary Lifting |
| `PolytopicDissipation` | 19 | Polytopic Vertex LMIs, Quadratic $\mathcal{L}_2$-Gain Dissipation, and Witnesses |
| `Rellich/Branches` | 11 | Gram Singular-Value Rellich Branches and Boyd–Balakrishnan Transfer Consequences |
| `Rellich/Global` | 9 | Local and Global Rellich Hermitian Eigenvalue Perturbation Theorems |
| `Rellich/Puiseux` | 3 | Holomorphic Puiseux Power-Substitution Splitting for Matrix Characteristic Polynomials |

### Full Block S-Procedure and Compact Finsler Lemma

`PaperLib.Optimization.RobustControl.BlockSProcedure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/RobustControl/BlockSProcedure.lean) · 6 public theorems · 0 definitions · 997 lines

This module establishes the finite-dimensional Full Block S-Procedure (Scherer 1999, 2001) and its underlying compact Finsler elimination lemma over `ℝ`, proved constructively under standard Lean axioms without Hahn–Banach separation.

**Main declarations**

- `RobustControl.exists_finsler_compact`: compact Finsler lemma for continuous functions on a compact topological space.
- `RobustControl.fullBlockSProcedure_sufficiency`: sufficiency of a symmetric block multiplier `(Q, S, R)` for strict quadratic negativity on a linear fractional subspace family.
- `RobustControl.fullBlockSProcedure_necessity`: necessity of a symmetric block multiplier `(Q, S, R)` for a nonempty compact uncertainty set `Hset`, proved via kernel–orthogonal decomposition, Schur complement elimination, pseudoinverse projector construction, and the compact Finsler lemma.
- `RobustControl.fullBlockSProcedure`: equivalence between constrained strict quadratic negativity and feasibility of the symmetric full-block multiplier linear matrix inequality.
- `RobustControl.fullBlockSProcedure_empty_sharpness`, `RobustControl.fullBlockSProcedure_noncompact_sharpness`: sharpness counterexamples showing that both nonemptiness and compactness of `Hset` are essential.

**Literature-linked results**

- *theorem, close match* — Compact Finsler elimination lemma, sufficiency and necessity of the finite-dimensional full block S-procedure over R, and sharpness counterexamples. (6 declarations; Pólik & Terlaky 2007)

**Sources**: [Pólik & Terlaky 2007](https://doi.org/10.1137/s003614450444614x), *A Survey of the S-Lemma*; [Derinkuyu & Pınar 2006](https://doi.org/10.1007/s00186-006-0070-8), *On the S-procedure and Some Variants*; [Boyd, El Ghaoui, Feron & Balakrishnan 1994](https://doi.org/10.1137/1.9781611970777), *Linear Matrix Inequalities in System and Control Theory*


### Continuous-Time Bounded Real Lemma and Frequency-Response LMIs

`PaperLib.Optimization.RobustControl.BoundedReal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/RobustControl/BoundedReal.lean) · 13 public theorems · 5 definitions · 1,453 lines

For continuous-time linear time-invariant (LTI) state-space realizations `(A, B, C, D)` over `ℝ`, this module develops the complex transfer function matrix `G(s) = C (s I - A)⁻¹ B + D`, the frequency response `G(i ω)`, the two-block and three-block Bounded Real Lemma (BRL) linear matrix inequalities (LMIs), and the strict Continuous-Time Bounded Real Lemma equivalence between Hurwitz stability with `sup_{ω ∈ ℝ} ‖G(i ω)‖ < γ` and strict BRL LMI feasibility.

**Main declarations**

- **Transfer matrix, frequency response, and BRL LMIs**: `Matrix.transferMatrix`, `Matrix.transferMatrix_def`, `Matrix.transferMatrix_zero_left`, `Matrix.transferMatrix_zero_right`, `Matrix.freqResponseMatrix`, `Matrix.freqResponseMatrix_def`, `Matrix.freqResponseMatrix_zero_left`, `Matrix.freqResponseMatrix_zero_right`, `Matrix.brlMatrix`, `Matrix.brlMatrix_def`, `Matrix.brlThreeBlockMatrix`, `Matrix.brlThreeBlockMatrix_def`, and `Matrix.neg_brlThreeBlockMatrix_posDef_iff`.
- **Strict Continuous-Time Bounded Real Lemma**: `Matrix.isHurwitzStable_and_freqResponse_bound_of_posDef_brlMatrix`, `Matrix.exists_posDef_brlMatrix_of_isHurwitzStable_of_freqResponse_bound`, `Matrix.boundedReal_iff_exists_posDef_brlMatrix`, and `Matrix.boundedReal_iff_exists_posDef_brlThreeBlockMatrix`.

**Literature-linked results**

- *theorem, close match* — Schur equivalence of two- and three-block BRL matrices and the strict continuous-time Bounded Real Lemma characterization of Hurwitz stability and H-infinity norm bounds. (5 declarations; Boyd, El Ghaoui, Feron & Balakrishnan 1994)

**Sources**: [Boyd, El Ghaoui, Feron & Balakrishnan 1994](https://doi.org/10.1137/1.9781611970777), *Linear Matrix Inequalities in System and Control Theory*; [Willems 1972](https://doi.org/10.1007/bf00276494), *Dissipative dynamical systems Part II: Linear systems with quadratic supply rates*


### Infinite-Dimensional Closed-Loop Feedback Realizations and Semigroup Exponential Stability

`PaperLib.Optimization.RobustControl.ClosedLoop` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/RobustControl/ClosedLoop.lean) · 46 public theorems · 17 definitions · 713 lines

Functional-analytic infrastructure for closed-loop feedback interconnections of infinite-dimensional state-space LTI realizations (`StateSpaceLTI`) and generalized four-block plants (`GeneralizedPlant`) on `TauCeti.Semigroups.StronglyContinuousSemigroup`:

1. **Product C₀-semigroups** (`prodSemigroup`): diagonal action `t ↦ (S₁ t).prodMap (S₂ t)` on `X₁ × X₂`, product generator domain `S₁.domain.prod S₂.domain` and coordinatewise generator action, growth-bound inheritance `(max ω₁ ω₂, max M₁ M₂)`, and `isExpStable_prodSemigroup_iff`.
2. **Closed-loop state-space realizations and LFT compatibility** (`closedLoopCoupling`, `openLoopDiagOp`, `closedLoopGenerator`, `GeneralizedPlant.closedLoopLTI`, `IsClosedLoopExpStable`, `staticStateSpaceLTI`): well-posed feedback elimination, scalar restriction compatibility with `+ᵥ`, Laplace/lower-LFT transfer-function identity `GeneralizedPlant.closedLoopLTI_transferFun_eq_lowerLFT`, internal semigroup exponential stability, and static-feedback reduction `isClosedLoopExpStable_staticStateSpaceLTI_iff`.
3. **Bounded-perturbation closed-loop stability and infinite-dimensional stabilization witnesses** (`isClosedLoopExpStable_of_growthBound`, `not_isClosedLoopExpStable_zero_feedback`, `isClosedLoopExpStable_neg_smul_feedback`, `closedLoop_stabilization_witness`): Dyson–Phillips small-coupling certificate and open-loop-unstable vs proportional-feedback-stabilized witnesses on every nontrivial complex Banach space.

**Main declarations**

- `prodSemigroup`, `prodSemigroup_domain`, `prodSemigroup_generator_apply`, `prodSemigroup_hasGrowthBound`, `isExpStable_prodSemigroup_iff`.
- `GeneralizedPlant.transferP11`, `GeneralizedPlant.transferP12`, `GeneralizedPlant.transferP21`, `GeneralizedPlant.transferP22`, `GeneralizedPlant.plantP22_transferFun`.
- `closedLoopMeasMap`, `closedLoopCtrlMap`, `closedLoopCoupling`, `openLoopDiagOp`, `closedLoopGenerator`, `closedLoopGenerator_restrictScalars`, `GeneralizedPlant.closedLoopLTI`, `GeneralizedPlant.closedLoopLTI_transferFun_eq_lowerLFT`.
- `IsClosedLoopExpStable`, `GeneralizedPlant.IsClosedLoopExpStable`, `staticStateSpaceLTI`, `staticClosedLoopCoupling`, `staticClosedLoopGenerator`, `isClosedLoopExpStable_staticStateSpaceLTI_iff`.
- `isClosedLoopExpStable_of_growthBound`, `not_isClosedLoopExpStable_zero_feedback`, `isClosedLoopExpStable_neg_smul_feedback`, `closedLoop_stabilization_witness`.

**Literature-linked results**

- *theorem, close match* — Growth bounds and exponential stability of product semigroups and closed-loop static feedback interconnections of infinite-dimensional LTI systems. (5 declarations; Curtain & Zwart 1995)

**Sources**: [Curtain & Zwart 1995](https://doi.org/10.1007/978-1-4612-4224-6), *An Introduction to Infinite-Dimensional Linear Systems Theory*


### Discrete-Time Multidimensional Linear Fractional Transformations

`PaperLib.Optimization.RobustControl.DiscreteLFT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/RobustControl/DiscreteLFT.lean) · 70 public theorems · 14 definitions · 646 lines

Finite-dimensional discrete-time structured / multidimensional linear fractional transformations (LFTs) over semirings and commutative semirings, following Beck–Doyle–Glover (1996), Beck (1999), and Ball–Groenewald–Malakorn (2005):

1. **Block-structured LFT realizations** (`DiscreteLFT`, `DiscreteLFT.dim`, `blockA`, `blockB`, `blockC`, `blockIn`, `blockOut`, `blockProjMat`): realizations $(A, B, C, D)$ on $\bigoplus_{i \in \iota} R^{S_i}$ with canonical block embeddings, projections, and idempotents.
2. **Word products and formal IO map** (`DiscreteLFT.wordAFull`, `DiscreteLFT.reachWord`, `DiscreteLFT.obsWord`, `DiscreteLFT.formalIO`): noncommutative word evaluations and Hankel factorization $M.\mathrm{formalIO}(w_1 \mathbin{+\!\!+} [m] \mathbin{+\!\!+} w_2) = M.\mathrm{obsWord}\,m\,w_2 \cdot M.\mathrm{reachWord}\,w_1\,m$.
3. **Functoriality** (`DiscreteLFT.reindex`, `DiscreteLFT.kronRight`, `mul_kronecker_one`): state-space reindexing and right Kronecker lifting $M \otimes_r I_W$.

**Public declarations** (extracted from source; the module docstring lists none)

`DiscreteLFT`, `DiscreteLFT.dim`, `DiscreteLFT.dim_def`, `DiscreteLFT.dim_eq_sum_card`, `DiscreteLFT.blockA`, `DiscreteLFT.blockA_def`, `DiscreteLFT.blockB`, `DiscreteLFT.blockB_def`, `DiscreteLFT.blockC`, `DiscreteLFT.blockC_def`, `blockIn`, `blockIn_def`, `blockOut`, `blockOut_def`, `blockIn_mulVec`, `blockProjMat`, `blockProjMat_def`, `blockOut_mul_blockIn_same`, `blockOut_mul_blockIn_ne`, `blockOut_mul_A_mul_blockIn`, `blockOut_mul_B`, `C_mul_blockIn`, `sum_blockProjMat_eq_one`, `blockProjMat_mul_self`, `blockProjMat_mul_ne`, `DiscreteLFT.wordAFull`, `DiscreteLFT.wordAFull_def`, `DiscreteLFT.wordAFull_cons_cons`, `DiscreteLFT.wordAFull_append_singleton`, `DiscreteLFT.wordAFull_append_cons`, `DiscreteLFT.reachWord`, `DiscreteLFT.reachWord_def`, `DiscreteLFT.reachWord_append_singleton`, `DiscreteLFT.obsWord`, `DiscreteLFT.obsWord_def`, `DiscreteLFT.formalIO`, `DiscreteLFT.formalIO_def`, `DiscreteLFT.formalIO_append_cons`, `DiscreteLFT.formalIO_cons_eq_obsWord_mul_blockB`, `DiscreteLFT.formalIO_concat_eq_blockC_mul_reachWord` …

**Literature-linked results**

- *theorem, close match* — Block projection identities and preservation of reachability/observability words and formal input-output series under Kronecker lifting. (5 declarations; Boyd, El Ghaoui, Feron & Balakrishnan 1994)

**Sources**: [Boyd, El Ghaoui, Feron & Balakrishnan 1994](https://doi.org/10.1137/1.9781611970777), *Linear Matrix Inequalities in System and Control Theory*; [Kailath 1980](https://openalex.org/W2798813531), *Linear systems*


### `ℓ₂` Well-Posedness, Star-Product Expansions, and Sharpness Witnesses for Discrete LFTs

`PaperLib.Optimization.RobustControl.DiscreteLFTFeedback` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/RobustControl/DiscreteLFTFeedback.lean) · 54 public theorems · 14 definitions · 1,484 lines

Operator-valued `ℓ₂` signal spaces, lifted scalar uncertainty operators, lifted matrix operators, block-diagonal structured perturbations, `ℓ₂` feedback well-posedness and star-product expansions under blockwise quadratic stability (`DiscreteLFT.IsStable`), together with a Kalman-reduction `ℓ₂` witness and a 4-block Hadamard sharpness witness separating homogeneous degree-series convergence from unordered noncommutative word-series convergence.

**Public declarations** (extracted from source; the module docstring lists none)

`L2Signal`, `ScalarL2`, `L2Signal.coord`, `L2Signal.coord_def`, `L2Signal.norm_coord_le`, `L2Signal.sum_norm_coord_sq`, `L2Signal.single`, `L2Signal.single_def`, `L2Signal.norm_single_apply`, `L2Signal.norm_single_le`, `liftScalarOp`, `liftScalarOp_def`, `liftScalarOp_add`, `liftScalarOp_smul`, `liftScalarOp_comp`, `norm_liftScalarOp_le`, `liftMatrixOp`, `liftMatrixOp_def`, `liftMatrixOp_add`, `liftMatrixOp_smul`, `liftMatrixOp_mul`, `norm_liftMatrixOp_le`, `liftMatrixOp_comp_liftScalarOp`, `blockDiagScalarOp`, `blockDiagScalarOp_def`, `norm_blockDiagScalarOp_le`, `liftMatrixOp_blockDiagonal'_comp_blockDiagScalarOp`, `shiftL2`, `shiftL2_def`, `norm_shiftL2_apply`, `norm_shiftL2_le`, `wordComposeScalarOp`, `wordComposeScalarOp_def`, `wordComposeScalarOp_append_singleton`, `wordComposeScalarOp_cons`, `DiscreteLFT.starProductOp`, `DiscreteLFT.starProductOp_def`, `DiscreteLFT.IsStable.isUnit_one_sub_liftMatrixOp_comp_blockDiagScalarOp`, `DiscreteLFT.IsStable.l2_solution_eq_starProductOp`, `DiscreteLFT.IsStable.existsUnique_l2_solution` …

**Literature-linked results**

- *theorem, close match* — Well-posedness of l_2 feedback interconnections under blockwise quadratic stability, convergent degree and word series expansions of the star product, and equality from matching formal IO series. (5 declarations; Boyd, El Ghaoui, Feron & Balakrishnan 1994)

**Sources**: [Boyd, El Ghaoui, Feron & Balakrishnan 1994](https://doi.org/10.1137/1.9781611970777), *Linear Matrix Inequalities in System and Control Theory*; [Curtain & Zwart 1995](https://doi.org/10.1007/978-1-4612-4224-6), *An Introduction to Infinite-Dimensional Linear Systems Theory*


### Kalman Realization Theory for Discrete-Time Multidimensional LFTs

`PaperLib.Optimization.RobustControl.DiscreteLFTRealization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/RobustControl/DiscreteLFTRealization.lean) · 40 public theorems · 14 definitions · 1,177 lines

Kalman reachability, observability, minimality, reduction, and uniqueness theory for finite-dimensional discrete-time structured / multidimensional linear fractional transformations (`DiscreteLFT`), following Beck (1999) and Ball–Groenewald–Malakorn (2005):

1. **Reachability, observability, and finite-horizon stabilization** (`DiscreteLFT.reachSubmodule`, `DiscreteLFT.reachSubmoduleUpTo`, `DiscreteLFT.IsReachable`, `DiscreteLFT.unobsSubmodule`, `DiscreteLFT.unobsSubmoduleUpTo`, `DiscreteLFT.IsObservable`, `DiscreteLFT.reachSubmoduleUpTo_dim`, `DiscreteLFT.unobsSubmoduleUpTo_dim`, `DiscreteLFT.isReachable_iff_forall_vecMul_eq_zero`, `DiscreteLFT.isObservable_iff_forall_mulVec_eq_zero`).
2. **Blockwise isomorphism, minimality, Kalman reduction, and uniqueness** (`DiscreteLFT.IsIso`, `DiscreteLFT.IsMinimal`, `DiscreteLFT.IsIso.formalIO_eq`, `DiscreteLFT.IsIso.isReachable_iff`, `DiscreteLFT.IsIso.isObservable_iff`, `DiscreteLFT.IsIso.dim_eq`, `DiscreteLFT.isIso_reindex`, `DiscreteLFT.IsIso.kronRight`, `DiscreteLFT.IsReachable.kronRight`, `DiscreteLFT.IsObservable.kronRight`, `DiscreteLFT.IsMinimal.dim_le`, `DiscreteLFT.exists_kalman_reduction`, `DiscreteLFT.card_le_of_isReachable_of_isObservable_of_formalIO_eq`, `DiscreteLFT.isMinimal_iff_isReachable_and_isObservable`, `DiscreteLFT.isIso_of_isMinimal_of_formalIO_eq`).
3. **Concrete 2-block `ℚ` witnesses** (`exists_minimal_twoBlock_witness`, `exists_reducible_twoBlock_witness`).

**Public declarations** (extracted from source; the module docstring lists none)

`DiscreteLFT.reachSubmodule`, `DiscreteLFT.reachSubmodule_def`, `DiscreteLFT.reachSubmoduleUpTo`, `DiscreteLFT.reachSubmoduleUpTo_def`, `DiscreteLFT.IsReachable`, `DiscreteLFT.isReachable_def`, `DiscreteLFT.unobsSubmodule`, `DiscreteLFT.unobsSubmodule_def`, `DiscreteLFT.unobsSubmoduleUpTo`, `DiscreteLFT.unobsSubmoduleUpTo_def`, `DiscreteLFT.IsObservable`, `DiscreteLFT.isObservable_def`, `DiscreteLFT.isObservable_iff_forall_mulVec_eq_zero`, `DiscreteLFT.reachSubmoduleUpTo_dim`, `DiscreteLFT.unobsSubmoduleUpTo_dim`, `DiscreteLFT.isReachable_iff_forall_vecMul_eq_zero`, `DiscreteLFT.IsIso`, `DiscreteLFT.isIso_def`, `DiscreteLFT.isIso_refl`, `DiscreteLFT.isIso_symm`, `DiscreteLFT.isIso_trans`, `DiscreteLFT.isIso_reindex`, `DiscreteLFT.IsIso.kronRight`, `DiscreteLFT.IsIso.dim_eq`, `DiscreteLFT.IsIso.formalIO_eq`, `DiscreteLFT.IsIso.isReachable_iff`, `DiscreteLFT.IsIso.isObservable_iff`, `DiscreteLFT.isReachable_reindex_iff`, `DiscreteLFT.isObservable_reindex_iff`, `DiscreteLFT.IsReachable.kronRight`, `DiscreteLFT.IsObservable.kronRight`, `DiscreteLFT.IsMinimal`, `DiscreteLFT.isMinimal_def`, `DiscreteLFT.IsMinimal.dim_le`, `DiscreteLFT.IsIso.isMinimal_iff`, `DiscreteLFT.exists_kalman_reduction`, `DiscreteLFT.card_le_of_isReachable_of_isObservable_of_formalIO_eq`, `DiscreteLFT.isMinimal_iff_isReachable_and_isObservable`, `DiscreteLFT.isIso_of_isReachable_of_isObservable_of_formalIO_eq`, `DiscreteLFT.isIso_of_isMinimal_of_formalIO_eq` …

**Literature-linked results**

- *theorem, close match* — Existence of blockwise Kalman reduction, equivalence of minimality with joint reachability and observability, and uniqueness of minimal realizations up to structured isomorphism. (5 declarations; Kailath 1980)

**Sources**: [Kailath 1980](https://openalex.org/W2798813531), *Linear systems*; [Boyd, El Ghaoui, Feron & Balakrishnan 1994](https://doi.org/10.1137/1.9781611970777), *Linear Matrix Inequalities in System and Control Theory*


### Blockwise Quadratic Stability, Kalman Reduction, and `ℓ₂` Well-Posedness for Discrete LFTs

`PaperLib.Optimization.RobustControl.DiscreteLFTStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/RobustControl/DiscreteLFTStability.lean) · 26 public theorems · 3 definitions · 1,288 lines

Quadratic stability (`DiscreteLFT.IsStable`), stability preservation under blockwise Kalman reduction, constant-contraction well-posedness and series expansions, and `ℓ₂` operator well-posedness and star-product expansions for discrete-time multidimensional linear fractional transformations (`DiscreteLFT`), following Beck (1999) and Ball–Groenewald–Malakorn (2005).

**Public declarations** (extracted from source; the module docstring lists none)

`DiscreteLFT.IsStable`, `DiscreteLFT.isStable_def`, `DiscreteLFT.isStable_iff_forall_dotProduct_lt`, `DiscreteLFT.IsIso.isStable_iff`, `DiscreteLFT.IsStable.isStable_iff_of_isIso`, `DiscreteLFT.isStable_reindex_iff`, `DiscreteLFT.IsStable.kronRight`, `DiscreteLFT.isStable_of_opNorm_lt_one`, `DiscreteLFT.isStable_scaled_of_norm_lt_one`, `DiscreteLFT.isStable_scaled_of_nonneg_mul_lt_one`, `DiscreteLFT.IsStable.exists_minimal_stable_realization`, `DiscreteLFT.IsStable.isStable_of_isMinimal_of_formalIO_eq`, `deltaConst`, `deltaConst_def`, `deltaConst_eq_diagonal`, `deltaConst_eq_sum_blockProjMat`, `norm_deltaConst_le`, `DiscreteLFT.evalConst`, `DiscreteLFT.evalConst_def`, `DiscreteLFT.evalConst_eq_of_isIso`, `DiscreteLFT.evalConst_reindex`, `DiscreteLFT.IsStable.opNorm_conj_lt_one`, `DiscreteLFT.IsStable.isUnit_one_sub_A_mul_deltaConst`, `DiscreteLFT.C_mul_deltaConst_mul_pow_mul_B`, `DiscreteLFT.IsStable.hasSum_evalConst_degree`, `DiscreteLFT.IsStable.exists_radius_hasSum_evalConst_words`

**Literature-linked results**

- *theorem, close match* — Preservation of blockwise quadratic stability under isomorphism, Kronecker lifting, and minimal Kalman reduction, plus well-posedness and convergent series expansions for constant contractions. (6 declarations; Boyd, El Ghaoui, Feron & Balakrishnan 1994)

**Sources**: [Boyd, El Ghaoui, Feron & Balakrishnan 1994](https://doi.org/10.1137/1.9781611970777), *Linear Matrix Inequalities in System and Control Theory*


### Continuous-Time $\mathcal{H}_2$ Norm, Controllability Gramian, and Strict Lyapunov LMIs

`PaperLib.Optimization.RobustControl.H2Norm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/RobustControl/H2Norm.lean) · 38 public theorems · 7 definitions · 827 lines

For strictly proper continuous-time linear time-invariant (LTI) state-space realizations `(A, B, C)` over `ℝ`, this module develops the impulse-response matrix, the squared $\mathcal{H}_2$ norm, its improper Frobenius-norm representation, its exact trace formula via the infinite-horizon controllability Gramian under Hurwitz stability, converse strict Lyapunov stability and Loewner domination over the controllability Gramian, exact equivalences with strict Lyapunov and two-block Schur-complement linear matrix inequalities (LMIs), and explicit two-state benchmark and sharpness witnesses on `Fin 2`.

**Main declarations**

- `Matrix.impulseResponse`, `Matrix.impulseResponse_def`, `Matrix.impulseResponse_zero`, `Matrix.impulseResponse_apply`, `Matrix.continuous_impulseResponse`, `Matrix.h2NormSq`, `Matrix.h2NormSq_def`, `Matrix.h2NormSq_nonneg`, `Matrix.h2NormSq_eq_integral_frobenius_norm_sq`: continuous-time impulse response `C * exp (t • A) * B` and squared $\mathcal{H}_2$ norm.
- `Matrix.IsHurwitzStable.integrableOn_trace_impulseResponse_mul_transpose`, `Matrix.IsHurwitzStable.integrableOn_frobenius_norm_sq_impulseResponse`, `Matrix.IsHurwitzStable.h2NormSq_eq_trace_infiniteControllabilityGramian`, `Matrix.IsHurwitzStable.h2NormSq_eq_trace_transpose_mul_infiniteControllabilityGramian`: improper integrability and controllability-Gramian trace representations for Hurwitz `A`.
- `Matrix.isHurwitzStable_of_posDef_of_neg_lyapunov_posDef`, `Matrix.isHurwitzStable_of_posDef_of_neg_transpose_lyapunov_posDef`, `Matrix.isHurwitzStable_of_posDef_of_neg_lyapunov_add_mul_transpose_posDef`, `Matrix.posDef_sub_infiniteControllabilityGramian_of_neg_lyapunov_posDef`, `Matrix.trace_infiniteControllabilityGramian_le_of_neg_lyapunov_posDef`, `Matrix.h2NormSq_le_trace_of_posDef_of_neg_lyapunov_posDef`: converse strict Lyapunov Hurwitz stability, strict Gramian domination `P - W_c > 0`, and $\mathcal{H}_2$ trace upper bound.
- `Matrix.h2NormSq_lt_sq_iff_exists_posDef_lyapunov`, `Matrix.exists_posDef_lyapunov_iff_exists_posDef_lmi`, `Matrix.h2NormSq_lt_sq_iff_exists_posDef_lmi`: strict Lyapunov and block-LMI characterizations of `A.IsHurwitzStable ∧ h2NormSq A B C < γ ^ 2` for `γ > 0` without `[Nonempty]` hypotheses.
- `Matrix.h2WitnessA`, `Matrix.h2WitnessB`, `Matrix.h2WitnessC`, `Matrix.h2WitnessGramian`, `Matrix.isHurwitzStable_h2WitnessA`, `Matrix.infiniteControllabilityGramian_h2Witness`, `Matrix.h2NormSq_h2Witness`, `Matrix.exists_posDef_lmi_h2Witness_of_lt`, `Matrix.exists_posDef_lmi_h2Witness_one`, `Matrix.not_exists_posDef_lmi_h2Witness_of_le`, `Matrix.not_exists_posDef_lmi_h2Witness_half`: concrete two-state benchmark and sharpness witnesses on `Fin 2`.

**Literature-linked results**

- *theorem, close match* — Strict Lyapunov LMI characterization of the continuous-time squared H_2 norm and explicit witness evaluation. (5 declarations; Boyd, El Ghaoui, Feron & Balakrishnan 1994)

**Sources**: [Boyd, El Ghaoui, Feron & Balakrishnan 1994](https://doi.org/10.1137/1.9781611970777), *Linear Matrix Inequalities in System and Control Theory*; [Abou-Kandil, Freiling, Ionescu & Jank 2003](https://doi.org/10.1007/978-3-0348-8081-7), *Matrix Riccati Equations in Control and Systems Theory*


### H∞ Frequency-Grid Certificates, Katz Bounds, and Boyd–Balakrishnan Peak Regularity

`PaperLib.Optimization.RobustControl.HInftyCertificate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/RobustControl/HInftyCertificate.lean) · 79 public theorems · 12 definitions · 1,049 lines

Flags: 2 formalization caveats

Frequency-domain $H_\infty$ norm and finite-grid discretization, stacked-channel interchange, stability-barrier optimization equivalence, zero-integrability Katz first-order interval peak certificates, exact two-segment arc-length geometry, unconditional Boyd–Balakrishnan $C^2$ regularity at local maxima of finite maxima of real-analytic functions, certified global grid upper bounds, interval-splitting refinement monotonicity, and approximate local minimality.

**Main declarations**

- `hInftyNorm`, `hInftyGridNorm`, `stackedChannelNorm`, `stackedHInftyNorm`, `stackedHInftyGridNorm`, `stackedHInftyGridNorm_eq_sup_freq`, `stackedHInftyNorm_eq_sSup_channel`, `hInftyBarrierObj`, `isMinOn_hInftyBarrierObj_iff`, `isLocalMin_hInftyBarrierObj_iff`.
- `IsFirstOrderBound`, `katzCertBound`, `katz_peak_le`, `katz_peak_lt`, `katz_interval_cert`, `katz_interval_cert_iff_step_le`, `katz_rule_cert`, `brokenLineLength`, `sqrt_le_brokenLineLength`, `brokenLineLength_minimizer`, `arcLength_integral_le`, `arcLength_chord_le`, `contDiffOn_one_arcLength_bounds`.
- `finMaxFun`, `finite_not_analyticAt_finMaxFun`, `finite_not_analyticAt_sqrt_finMaxFun`, `boydBalakrishnan_contDiffAt_two`, `boydBalakrishnan_sqrt_contDiffAt_two`, `boydBalakrishnan_eventually_contDiffAt_two`, `coalescingPeak`, `isLocalMax_coalescingPeak_zero`, `contDiffAt_two_coalescingPeak_zero`, `not_differentiableAt_second_deriv_coalescingPeak_zero`.
- `certified_grid_upper_bound`, `certified_grid_hInftyNorm_le`, `certified_grid_hInftyNorm_le_gridNorm_add`, `max_katzCertBound_split_le`, `max_katzCertBound_split_lt_iff`, `max_katzCertBound_midpoint_le`, `max_katzCertBound_midpoint_lt_of_eq`, `IsApproxLocalMin`, `approx_local_min_of_certified_grid`, `approx_local_min_of_approx_certified_grid`, `certified_grid_localMin_chain`.
- `[Nontrivial]` witnesses `isFirstOrderBound_linear`, `not_isFirstOrderBound_linear`, `isApproxLocalMin_sq_zero`, `not_isApproxLocalMin_stepDrop`.

**Literature-linked results**

- *theorem, close match* — Basic properties of continuous and grid H-infinity norms and certified approximate local-minimizer guarantees from frequency-grid bounds. (5 declarations; Boyd, El Ghaoui, Feron & Balakrishnan 1994)

**Sources**: [Boyd, El Ghaoui, Feron & Balakrishnan 1994](https://doi.org/10.1137/1.9781611970777), *Linear Matrix Inequalities in System and Control Theory*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*


### Infinite-Dimensional LTI Realizations, Lower LFTs, Exponential Stability, and Boundary Lifting

`PaperLib.Optimization.RobustControl.InfiniteDimLTI` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/RobustControl/InfiniteDimLTI.lean) · 74 public theorems · 29 definitions · 995 lines

Functional-analytic infrastructure for infinite-dimensional LTI control realizations on `LinearPMap` and `TauCeti.Semigroups.StronglyContinuousSemigroup`: bounded- and unbounded-observation realizations, generalized four-block plants, lower LFTs with Woodbury identities, Gang-of-Four sensitivities and modulus margin, controller Fréchet differentiation, exponential stability of C₀-semigroups, and Salamon–Curtain–Zwart boundary control lifting.

**Main declarations**

- `StateSpaceLTI`, `StateSpaceLTI.transferFun`, `StateSpaceLTI.freqResponse`, `StateSpaceLTI.transferFun_sub_transferFun`, `StateSpaceLTI.laplace_output_eq_transferFun`, `StateSpaceLTI.hasDerivAt_transferFun`, `UnboundedObsLTI`, `UnboundedObsLTI.transferFun`, `StateSpaceLTI.toUnboundedObsLTI`.
- `GeneralizedPlant`, `IsWellPosedLFT`, `lowerLFT`, `lowerLFTEquiv`, `lowerLFTMap`, `lowerLFT_elimination_iff`, `IsWellPosedLFT.pushThrough`, `sensitivityOp`, `inputSensitivityOp`, `complementarySensitivityOp`, `controlSensitivityOp`, `loadDisturbanceOp`, `inv_norm_sensitivityOp_le`, `lowerLFT_sub_lowerLFT`, `lowerLFTFDeriv`, `hasFDerivAt_lowerLFT`.
- `IsExpStable`, `IsExpStable.tendsto_norm_atTop`, `isExpStable_id_expShift`, `not_isExpStable_id`.
- `BoundaryLifting`, `BoundaryLifting.homOp`, `BoundaryLifting.hasDerivAt_sub_lift`, `BoundaryLifting.ellipticState`, `BoundaryLifting.transferFun`, `BoundaryLifting.ellipticBVP_iff`, `BoundaryLifting.hasDerivAt_ellipticState`, `BoundaryLifting.hasDerivAt_transferFun`, `BoundaryLifting.diff_ellipticBVP_of_eventually_sol`.
- `scalarLagLTI`, `shiftBoundaryLifting`.

**Literature-linked results**

- *theorem, close match* — Laplace-domain transfer function identities, complex differentiability of resolvent-based transfer functions for bounded and boundary-lifted systems, and LFT ill-posedness witness. (6 declarations; Curtain & Zwart 1995)

**Sources**: [Curtain & Zwart 1995](https://doi.org/10.1007/978-1-4612-4224-6), *An Introduction to Infinite-Dimensional Linear Systems Theory*


### Polytopic Vertex LMIs, Quadratic $\mathcal{L}_2$-Gain Dissipation, and Witnesses

`PaperLib.Optimization.RobustControl.PolytopicDissipation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/RobustControl/PolytopicDissipation.lean) · 19 public theorems · 4 definitions · 365 lines

For affine matrix-valued parameterizations on convex hulls and time-varying continuous-time linear parameter-varying (LPV) state-space realizations `(A(t), B(t), C(t), D(t))` over `ℝ`, this module establishes polytopic vertex sufficiency and necessity for strict negative definiteness and negative semidefiniteness of matrix LMIs, pointwise and finite-horizon integral quadratic $\mathcal{L}_2$-gain dissipation inequalities along differentiable trajectories, and concrete two-state $\mathcal{H}_\infty$ benchmark and sharpness witnesses on `Fin 2`.

**Main declarations**

- **Polytopic LMIs and quadratic dissipation**: `Matrix.forall_mem_convexHull_neg_posDef_iff`, `Matrix.forall_mem_convexHull_le_zero_iff`, `Matrix.lpv_quadratic_dissipation_pointwise`, and `Matrix.lpv_quadratic_dissipation_integral`.
- **Two-state benchmark and sharpness witnesses on `Fin 2`**: `Matrix.brlWitnessA`, `Matrix.brlWitnessB`, `Matrix.brlWitnessC`, `Matrix.brlWitnessD` (with `_def`/`_apply` lemmas), `Matrix.isHurwitzStable_brlWitnessA`, `Matrix.freqResponseMatrix_brlWitness_apply`, `Matrix.l2_opNorm_freqResponseMatrix_brlWitness_zero`, `Matrix.l2_opNorm_freqResponseMatrix_brlWitness_le_one`, `Matrix.exists_posDef_brlThreeBlockMatrix_brlWitness_of_gt`, `Matrix.exists_posDef_brlThreeBlockMatrix_brlWitness_two`, `Matrix.not_exists_posDef_brlThreeBlockMatrix_brlWitness_of_mem_Ioc`, and `Matrix.not_exists_posDef_brlThreeBlockMatrix_brlWitness_one`.

**Literature-linked results**

- *theorem, close match* — Equivalence of strict LMI feasibility over a polytope with vertex feasibility, and pointwise and integral quadratic L_2-gain dissipation for time-varying LPV systems. (5 declarations; Willems 1972)

**Sources**: [Willems 1972](https://doi.org/10.1007/bf00276493), *Dissipative dynamical systems part I: General theory*; [Boyd, El Ghaoui, Feron & Balakrishnan 1994](https://doi.org/10.1137/1.9781611970777), *Linear Matrix Inequalities in System and Control Theory*


### Gram Singular-Value Rellich Branches and Boyd–Balakrishnan Transfer Consequences

`PaperLib.Optimization.RobustControl.Rellich.Branches` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/RobustControl/Rellich/Branches.lean) · 11 public theorems · 1 definitions · 423 lines

Application of Rellich's real-analytic Hermitian eigenvalue perturbation theorem to Gram matrices `G(ω) = T(ω)ᴴ * T(ω)` of entrywise real-analytic transfer matrices `T : ℝ → Matrix (Fin p) (Fin m) ℂ`: existence of global nonnegative real-analytic Gram branches on `[a, b]` and `[0, +∞)`, unconditional `C^2` peak regularity at local maxima of `ω ↦ ‖T ω‖`, global finiteness of positive-norm non-analytic frequencies on `[0, +∞)` under regularity at infinity, and a `2 × 2` transverse Hermitian crossing example with non-differentiable Euclidean operator norm.

**Main declarations**

- `RobustControl.exists_gram_rellich_branches_at`, `RobustControl.exists_gram_rellich_branches_Icc`, `RobustControl.exists_gram_rellich_branches_Ici_zero`: nonnegative real-analytic Gram eigenvalue branches with `‖T ω‖ ^ 2 = max_i λ_i ω` derived directly from entrywise real-analytic `T`.
- `RobustControl.l2_opNorm_contDiffAt_two_of_isLocalMax`, `RobustControl.finite_not_analyticAt_l2_opNorm_Icc`, `RobustControl.finite_not_analyticAt_l2_opNorm_Ici_zero`: unconditional Boyd–Balakrishnan `C^2` peak regularity and finiteness of positive-norm non-analytic frequencies on `[a, b]` and `[0, +∞)`.
- `RobustControl.crossingHermitianMatrix`, `RobustControl.crossingHermitianMatrix_isHermitian`, `RobustControl.crossingHermitianMatrix_analytic`, `RobustControl.crossingHermitianMatrix_charpoly`, `RobustControl.crossingHermitianMatrix_l2_opNorm`, `RobustControl.not_differentiableAt_crossingHermitianMatrix_norm_zero`: explicit `2 × 2` transverse Hermitian crossing witness with entire branches `1 ± ω` and norm `1 + |ω|` non-differentiable at `0`.

**Literature-linked results**

- *theorem, close match* — Local and compact-interval real-analytic Rellich branches of Gram matrices, C^2 regularity of the spectral norm at local maxima, and finiteness of non-analytic points on compact intervals. (4 declarations; Kato 1995)

**Sources**: [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Local and Global Rellich Hermitian Eigenvalue Perturbation Theorems

`PaperLib.Optimization.RobustControl.Rellich.Global` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/RobustControl/Rellich/Global.lean) · 9 public theorems · 2 definitions · 1,067 lines

Proofs (under standard Lean axioms) of Franz Rellich's local real-analytic Hermitian eigenvalue factorization theorem, permutation rigidity on open intervals, and global continuations across compact intervals, open intervals, half-lines `(a, +∞)`, `ℝ`, and `[0, +∞)`.

**Main declarations**

- `RobustControl.exists_nonzero_mulVec_of_charpoly_isRoot`: nonzero eigenvector extraction for roots of the characteristic polynomial.
- `RobustControl.exists_analyticOnNhd_charpoly_eq_prod_of_isHermitian`: local Rellich factorization into real-analytic real eigenvalue branches near any point where an entrywise real-analytic family is Hermitian in a neighborhood.
- `RobustControl.rellich_perm_eq_of_Ioo`: permutation rigidity of real-analytic eigenvalue factorizations on nonempty open intervals.
- `RobustControl.exists_analyticOnNhd_charpoly_eq_prod_Icc_nhd`, `RobustControl.exists_analyticOnNhd_charpoly_eq_prod_Icc`, `RobustControl.exists_analyticOnNhd_charpoly_eq_prod_Ioo`, `RobustControl.exists_analyticOnNhd_charpoly_eq_prod_Ioi`, `RobustControl.exists_analyticOnNhd_charpoly_eq_prod_univ`, `RobustControl.exists_analyticOnNhd_charpoly_eq_prod_Ici_zero`: global Rellich continuations on compact intervals, open intervals, half-lines, `ℝ`, and `[0, +∞)`.

**Literature-linked results**

- *theorem, close match* — Rellich's local real-analytic Hermitian characteristic-polynomial factorization, permutation rigidity on open intervals, and global continuation across compact, open, half-infinite, and full real lines. (6 declarations; Kato 1995)

**Sources**: [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*


### Holomorphic Puiseux Power-Substitution Splitting for Matrix Characteristic Polynomials

`PaperLib.Optimization.RobustControl.Rellich.Puiseux` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/RobustControl/Rellich/Puiseux.lean) · 3 public theorems · 0 definitions · 634 lines

Real-to-complex local matrix complexification, analyticity of characteristic polynomial and subresultant coefficients, and full-disc Puiseux power-substitution splitting for monic holomorphic polynomial families on complex discs via subresultant gcd reduction and Riemann removable singularities.

**Main declarations**

- `RobustControl.exists_matrix_complexification_at`: local holomorphic extension of an entrywise real-analytic matrix family around `ω₀ ∈ ℝ`.
- `RobustControl.analyticAt_coeff_charpoly`: analyticity of characteristic polynomial coefficients for an entrywise holomorphic matrix family.
- `RobustControl.exists_analyticOnNhd_pow_splitting`: any monic degree-`d` holomorphic polynomial family on `ball 0 ρ` splits after a positive power substitution `z = t ^ N` into holomorphic linear factors `∏ i, (X - C (η i t))` on a smaller disc `ball 0 r`.

**Literature-linked results**

- *theorem, close match* — Local complexification of real-analytic matrices, analyticity of characteristic-polynomial coefficients, and holomorphic Puiseux power-substitution splitting on complex discs. (3 declarations; Kato 1995)

**Sources**: [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*


