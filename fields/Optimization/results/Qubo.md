# Qubo

Area `PaperLib.Optimization.Qubo` of DeepMind's PaperLib: 10 modules, 598 public theorems, 171 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ArrangementSign` | 21 | Multi-Dimensional Hyperplane-Arrangement Sign-Vector Enumeration |
| `Assignment` | 38 | Assignment Penalties, Unary Slack Encodings, and Partition Duality in QUBO |
| `Basic` | 116 | Quadratic Unconstrained Binary Optimization, Slack Reductions, and Ising Expansions |
| `HollowCanonical` | 60 | Hollow Canonical QUBO Forms and Positive-Orientation Bipolar Ising Reductions |
| `HyperplaneSweep` | 21 | One-Dimensional Hyperplane-Arrangement Sweep and Algebraic Program Combinators |
| `NonnegativeCone` | 110 | Cone of Nonnegative Quadratic Pseudo-Boolean Functions and Its Extreme Rays |
| `Posiform` | 93 | Quadratic Multilinear Polynomial Forms, Posiforms, Autarkies, and the Roof-Dual Bound |
| `PosiformPolyTime` | 55 | Polynomial-Time Computation of Roof-Dual-Optimal Posiforms and Maximal Autarkies |
| `RhysLP` | 52 | Rhys LP (McCormick) Relaxation of Quadratic Unconstrained Binary Optimization |
| `RoofDuality` | 32 | Roof Duality, Continuous Posiform Linearization, and Rhys LP Persistency |

### Multi-Dimensional Hyperplane-Arrangement Sign-Vector Enumeration

`PaperLib.Optimization.Qubo.ArrangementSign` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Qubo/ArrangementSign.lean) · 21 public theorems · 16 definitions · 1,312 lines

This module constructs recursive algebraic computation tree programs (`PaperLib.Computability.AlgProg`) enumerating all realizable sign vectors of affine and central homogeneous hyperplane arrangements in `ℝ^r` via projective dimensional reduction from `affineTrichotomyOneDim`:

- `affineSignProg`: enumerates all realizable strict-positivity Boolean sign vectors `affineSignVec a b w` of an `n`-hyperplane affine arrangement in `ℝ^r` in `O(n^r)` output cardinality (`length_eval_affineSignProg_le`) and `O(n^r log n)` tree depth (`hasDepthLe_affineSignProg`), with unconditional division safety (`hasSafeExec_affineSignProg`) and completeness (`mem_eval_affineSignProg`).
- `homogSignProg`: enumerates all realizable strict-positivity Boolean sign vectors `homogSignVec u w` of a central homogeneous hyperplane arrangement in `ℝ^r` in `O(n^{r-1})` output cardinality (`length_eval_homogSignProg_le`) and `O(n^{r-1} log n)` tree depth for `r ≥ 2` (`hasDepthLe_homogSignProg`), with `≤ 3` outputs and depth `≤ 2 * n` at `r = 1`.

**Main declarations**

- `Computability.affineSignProg`, `Computability.mem_eval_affineSignProg`, `Computability.hasSafeExec_affineSignProg`, `Computability.length_eval_affineSignProg_le`, `Computability.hasDepthLe_affineSignProg`: affine hyperplane-arrangement enumeration program and correctness, division safety, output cardinality, and depth bounds.
- `Computability.homogSignProg`, `Computability.mem_eval_homogSignProg`, `Computability.hasSafeExec_homogSignProg`, `Computability.length_eval_homogSignProg_le`, `Computability.hasDepthLe_homogSignProg`: central homogeneous arrangement enumeration program and bounds.

**Sources**: [Edelsbrunner 1987](https://doi.org/10.1007/978-3-642-61568-9), *Algorithms in Combinatorial Geometry*; [Grötschel, Lovász & Schrijver 1993](https://doi.org/10.1007/978-3-642-78240-4), *Geometric Algorithms and Combinatorial Optimization*; [Zaslavsky 1975](https://doi.org/10.1090/memo/0154), *Facing up to arrangements: face-count formulas for partitions of space by hyperplanes*


### Assignment Penalties, Unary Slack Encodings, and Partition Duality in QUBO

`PaperLib.Optimization.Qubo.Assignment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Qubo/Assignment.lean) · 38 public theorems · 7 definitions · 540 lines

Reusable optimization infrastructure for combinatorial Quadratic Unconstrained Binary Optimization (QUBO) encodings, built on `PaperLib.UnitCommitment.IsBinaryVec`, `PaperLib.UnitCommitment.IsBinaryMatrix`, `Optimization.Qubo`, and canonical `Mathlib` carriers (`Matrix`, `Equiv`, `Finset`, `Fintype`, and `IsMinOn`).

**Main declarations**

- **One-hot quadratic penalty**: `oneHotPenalty`, `oneHotPenalty_def`, `oneHotPenalty_apply`, `oneHotPenalty_nonneg`, `oneHotPenalty_eq_zero_iff`, `oneHotPenalty_eq_zero_iff_existsUnique_of_isBinaryVec`, `eq_ite_of_oneHotPenalty_eq_zero`, `one_le_oneHotPenalty_of_isBinaryVec_ne`.
- **Half-hot quadratic penalty**: `halfHotPenalty`, `halfHotPenalty_def`, `halfHotPenalty_apply`, `halfHotPenalty_eq_one_add`, `one_le_halfHotPenalty_of_isBinaryVec`, `halfHotPenalty_eq_one_iff_of_isBinaryVec`, `nine_le_halfHotPenalty_of_isBinaryVec_ne`.
- **Bipartite assignment / permutation matrix penalty**: `bijectionPenalty`, `bijectionPenalty_def`, `bijectionPenalty_apply`, `bijectionPenalty_nonneg`, `bijectionPenalty_eq_zero_iff_exists_equiv`, `even_bijectionPenalty_of_isBinary`, `two_le_bijectionPenalty_of_isBinary_ne`.
- **Unary slack encoding and quadratic penalty**: `unarySlackSum`, `unarySlackSum_def`, `unarySlackSum_apply`, `unarySlackSum_nonneg`, `unarySlackSum_le`, `unarySlackPenalty`, `unarySlackPenalty_def`, `unarySlackPenalty_apply`, `unarySlackPenalty_nonneg`, `unarySlackPenalty_eq_zero_iff`, `exists_isBinaryVec_unarySlackSum_eq_iff`, `exists_isBinaryVec_unarySlackPenalty_eq_zero_iff`.
- **Complement-partition incentive vs. penalty duality**: `partitionIncentive`, `partitionIncentive_def`, `partitionIncentive_apply`, `partitionPenalty`, `partitionPenalty_def`, `partitionPenalty_apply`, `partitionPenalty_sub_partitionIncentive`, `partitionIncentive_eq_partitionPenalty_sub`, `isMinOn_add_partitionIncentive_iff`, `card_filter_lt_card_filter_not`.
- **Two-coordinate witnesses**: `assignment_fin_two_witnesses`.

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Lucas 2014](https://doi.org/10.3389/fphy.2014.00005), *Ising formulations of many NP problems*; [Kochenberger, Hao, Glover et al. 2014](https://doi.org/10.1007/s10878-014-9734-0), *The unconstrained binary quadratic programming problem: a survey*


### Quadratic Unconstrained Binary Optimization, Slack Reductions, and Ising Expansions

`PaperLib.Optimization.Qubo.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Qubo/Basic.lean) · 116 public theorems · 26 definitions · 954 lines

Domain-agnostic optimization infrastructure for Quadratic Unconstrained Binary Optimization (QUBO), Mixed-Binary Optimization (MBO), binary-ancilla integer encodings, inequality-to-equality slack reductions, exact quadratic penalty theory, and the general QUBO-plus-slack Ising spin expansion, built on `PaperLib.UnitCommitment.IsBinaryVec` and canonical `Mathlib` carriers (`Matrix`, `dotProduct`, `Matrix.mulVec`, `Matrix.IsSymm`, `Equiv`, and `Fintype`).

**Main declarations**

- **Binary-vector API** (`PaperLib.UnitCommitment`): `isBinaryVec_zero`, `isBinaryVec_one`, `IsBinaryVec.nonneg`, `IsBinaryVec.le_one`, `IsBinaryVec.sq_eq`, `IsBinaryVec.one_sub`, `isBinaryVec_iff_mul_one_sub_eq_zero`, `isBinaryVec_iff_sq_eq`.
- **Ising spins, binary–Ising bijection, and binary-ancilla encoding** (`Optimization.Qubo`): `IsIsingSpinVec`, `isIsingSpinVec_iff_sq_eq_one`, `isingToBinary`, `binaryToIsing`, `isingBinaryEquiv`, `isBinaryVec_isingToBinary_iff`, `isIsingSpinVec_binaryToIsing_iff`, `binaryAncillaVal`, `binaryAncillaOfNat`, `exists_isBinaryVec_binaryAncillaVal_eq_iff`.
- **QUBO and Mixed-Binary Optimization**: `quboObj`, `quboObj_zero`, `quboObj_eq_sum`, `IsQUBOMinSol`, `exists_isQUBOMinSol`, `mboObj`, `IsMBOMinSol`, `IsMBOMinSol.isQUBOMinSol`, `isMBOMinSol_singleton_iff`.
- **Slack reductions and exact quadratic penalty theory**: `IsThresholdFeasible`, `slackResidual`, `canonicalSlack`, `IsSlackEquality`, `IsUniformSlackEquality`, `isSlackEquality_iff_eq_canonicalSlack`, `existsUnique_isSlackEquality`, `isThresholdFeasible_iff_existsUnique_nonneg_isSlackEquality`, `isThresholdFeasible_iff_exists_nonneg_isSlackEquality`, `exists_nonneg_isUniformSlackEquality_iff`, `cardinalitySlackPenalty`, `directCardinalityPenalty`, `slackPenaltySq`, `scalarSlackPenalty`, `vectorSlackPenalty`, `exists_nonneg_cardinalitySlackPenalty_eq_zero_iff`, `directCardinalityPenalty_eq_zero_iff`, `slackPenaltySq_eq_zero_iff`, `scalarSlackPenalty_eq_zero_iff`, `vectorSlackPenalty_eq_zero_iff`, `sum_max_zero_sub_sq_le_slackPenaltySq`, `slackPenaltySq_max_zero_sub`, `isSlackEquality_of_penalized_le`.
- **QUBO + slack-penalty Ising spin expansion**: `isingZZTerm`, `isingZFieldCoeff`, `isingZFieldTerm`, `isingZSqTerm`, `isingConstTerm`, `isingThreeTermConst`, `quboObj_add_vectorSlackPenalty_isingToBinary`, `quboObj_add_vectorSlackPenalty_isingToBinary_of_isIsingSpinVec`, `quboObj_isingToBinary`, `isQUBOMinSol_isingToBinary_iff`.

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Boros & Hammer 2002](https://doi.org/10.1016/s0166-218x(01)00341-9), *Pseudo-Boolean optimization*; [Kochenberger, Hao, Glover et al. 2014](https://doi.org/10.1007/s10878-014-9734-0), *The unconstrained binary quadratic programming problem: a survey*; [Lucas 2014](https://doi.org/10.3389/fphy.2014.00005), *Ising formulations of many NP problems*


### Hollow Canonical QUBO Forms and Positive-Orientation Bipolar Ising Reductions

`PaperLib.Optimization.Qubo.HollowCanonical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Qubo/HollowCanonical.lean) · 60 public theorems · 12 definitions · 756 lines

Domain-agnostic optimization theory for reducing arbitrary Quadratic Unconstrained Binary Optimization (QUBO) instances to symmetric hollow canonical form (`Mᵀ = M` and `diag(M) = 0`), positive scalar rescaling invariance, and the positive-orientation (`+1 ↦ 1`, `-1 ↦ 0`) bipolar Ising spin transformation and Hamiltonian reduction, proved under standard Lean axioms.

**Main declarations**

- **Diagonal/off-diagonal binary decomposition and hollow matrices**: `dotProduct_mulVec_eq_sum_offDiag_add_diag`, `IsHollowMat`, `isHollowMat_def`, `isHollowMat_iff`, `IsHollowMat.diag_zero`, `isHollowMat_zero`, `IsHollowMat.add`, `IsHollowMat.neg`, `IsHollowMat.smul`.
- **Hollow symmetrization and QUBO canonicalization**: `hollowSymmMat`, `hollowSymmMat_def`, `hollowSymmMat_apply`, `hollowSymmMat_apply_self`, `hollowSymmMat_apply_of_ne`, `hollowLinVec`, `hollowLinVec_def`, `hollowLinVec_apply`, `isSymm_hollowSymmMat`, `isHollowMat_hollowSymmMat`, `hollowSymmMat_eq_self`, `dotProduct_mulVec_sub_eq_hollowSymmMat`, `dotProduct_mulVec_eq_hollowSymmMat_sub_diag`, `quboObj_hollowSymmMat`, `isQUBOMinSol_hollowSymmMat_iff`, `quboObj_smul`, `isQUBOMinSol_smul_iff`.
- **Positive-orientation bipolar Ising bijection, support, and Hamiltonian**: `bipolarToBinary`, `bipolarToBinary_def`, `bipolarToBinary_apply`, `binaryToBipolar`, `binaryToBipolar_def`, `binaryToBipolar_apply`, `binaryToBipolar_bipolarToBinary`, `bipolarToBinary_binaryToBipolar`, `bipolarBinaryEquiv`, `bipolarBinaryEquiv_apply`, `bipolarBinaryEquiv_symm_apply`, `bipolarToBinary_eq_isingToBinary_neg`, `isBinaryVec_bipolarToBinary_iff`, `isIsingSpinVec_binaryToBipolar_iff`, `bipolarSupport`, `bipolarSupport_def`, `mem_bipolarSupport_iff`, `bipolarSupport_eq_filter_bipolarToBinary`, `dotProduct_bipolarToBinary_eq_sum_bipolarSupport`, `isingObj`, `isingObj_def`, `isingObj_apply`, `IsIsingMinSol`, `isIsingMinSol_def`, `isIsingMinSol_iff`, `IsIsingMinSol.isIsingSpinVec`, `IsIsingMinSol.le_of_isIsingSpinVec`, `exists_isIsingMinSol`, `isingObj_eq_hollowSymmMat_add_trace`, `isIsingMinSol_hollowSymmMat_iff`, `isingObj_smul`, `isIsingMinSol_smul_iff`.
- **QUBO-to-Ising reduction and statistical-mechanics Hamiltonian bridge**: `quboToIsingMat`, `quboToIsingMat_def`, `quboToIsingMat_apply`, `quboToIsingVec`, `quboToIsingVec_def`, `quboToIsingVec_apply`, `dotProduct_mulVec_one_comm`, `qubo_bipolarToBinary_eq_isingObj_add_const`, `isIsingMinSol_quboToIsing_iff`, `quboToIsingVec_hollowSymmMat`, `quboToIsingMat_hollowSymmMat`, `isingHamiltonian_eq_isingObj`, `exists_hollowSymmMat_ising_fin_two_witness`.

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Boros & Hammer 2002](https://doi.org/10.1016/s0166-218x(01)00341-9), *Pseudo-Boolean optimization*; [Lucas 2014](https://doi.org/10.3389/fphy.2014.00005), *Ising formulations of many NP problems*; [Padberg 1989](https://doi.org/10.1007/bf01589101), *The boolean quadric polytope: Some characteristics, facets and relatives*


### One-Dimensional Hyperplane-Arrangement Sweep and Algebraic Program Combinators

`PaperLib.Optimization.Qubo.HyperplaneSweep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Qubo/HyperplaneSweep.lean) · 21 public theorems · 21 definitions · 982 lines

This module defines input encodings and sign-vector semantics for affine and central homogeneous hyperplane arrangements in `ℝ^r`, vector-evaluation and operand-substitution combinators for `PaperLib.Computability.AlgProg`, and the exact one-dimensional hyperplane-arrangement trichotomy sweep `affineTrichotomyOneDim`:

- `AffineArrangementInput`, `affineSignVec`, `homogSignVec`: input coordinate packing and sign-vector semantics for affine arrangements `0 < ∑_s w_s a_{s, i} + b_i` and central homogeneous arrangements `0 < ∑_s w_s u_{s, i}`, together with projective dimensional reductions `homogSignVec_succ_of_last_eq_zero`, `homogSignVec_succ_of_last_pos`, and `homogSignVec_succ_of_last_neg`.
- `evalFinVec`, `substOperand`, `retagVar`, `substProg`: vector evaluation and register-operand substitution combinators for `AlgProg`, with exact operational evaluation, division-safety transfer, and worst-case depth preservation.
- `affineTrichotomyOneDim`: exact one-dimensional sweep via `mergeSortProg` emitting both open-cell and boundary-tie trichotomy sign vectors in `≤ 2 * n + 1` outputs and depth `≤ 12 * n * Nat.clog 2 (n + 2) + 6`.

**Main declarations**

- `Computability.AffineArrangementInput`, `Computability.affineSignVec`, `Computability.homogSignVec`: arrangement input encoding and sign-vector functions.
- `Computability.evalFinVec`, `Computability.substOperand`, `Computability.retagVar`, `Computability.substProg`: finite-vector and operand-substitution algebraic program combinators.
- `Computability.affineTrichotomyOneDim`, `Computability.hasDepthLe_affineTrichotomyOneDim`, `Computability.hasSafeExecFrom_affineTrichotomyOneDim`, `Computability.length_runAux_affineTrichotomyOneDim_le`, `Computability.mem_runAux_affineTrichotomyOneDim`: one-dimensional trichotomy sweep and bounds.

**Sources**: [Edelsbrunner 1987](https://doi.org/10.1007/978-3-642-61568-9), *Algorithms in Combinatorial Geometry*; [Grötschel, Lovász & Schrijver 1993](https://doi.org/10.1007/978-3-642-78240-4), *Geometric Algorithms and Combinatorial Optimization*; [Zaslavsky 1975](https://doi.org/10.1090/memo/0154), *Facing up to arrangements: face-count formulas for partitions of space by hyperplanes*


### Cone of Nonnegative Quadratic Pseudo-Boolean Functions and Its Extreme Rays

`PaperLib.Optimization.Qubo.NonnegativeCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Qubo/NonnegativeCone.lean) · 110 public theorems · 21 definitions · 1,483 lines

Pointed polyhedral cone of quadratic multilinear forms nonnegative on $\{0, 1\}^V$, its finite extremal generating basis, De Simone correlation-polytope duality, literal-polarity cone automorphisms, and canonical extremal families $\mathcal{G}^2$, $\mathcal{G}^3$, and Boros–Crama–Hammer binomial literal forms $\mathcal{G}^{|T|}$.

**Main declarations**

- **Indicators and evaluation**: `binaryIndicator`, `isBinaryVec_binaryIndicator`, `eq_binaryIndicator_filter_of_isBinaryVec`, `exists_finset_eq_binaryIndicator_of_isBinaryVec`, `evalQuadFormLinearMap`, `evalQuadForm_binaryIndicator`.
- **Nonnegative cone**: `IsNonnegQuadForm`, `nonnegQuadCone`, `nonnegQuadCone_eq_dual_range`, `salient_nonnegQuadCone`, `fg_nonnegQuadCone`, `finite_face_nonnegQuadCone`.
- **Extreme rays and basis**: `IsExtremeNonnegQuadForm`, `isExtremeNonnegQuadForm_of_zero_locus`, `isExtremeNonnegQuadForm_iff_zero_locus`, `exists_extremeNonnegQuadBasis`, `extremeNonnegQuadBasis`, `hull_extremeNonnegQuadBasis`, `isExtremeNonnegQuadForm_of_mem_extremeNonnegQuadBasis`, `IsExtremeNonnegQuadForm.exists_pos_smul_mem_extremeNonnegQuadBasis`, `forall_isNonnegQuadForm_nonneg_iff_extremeBasis`, `forall_isNonnegQuadForm_nonneg_iff_isExtreme`, `quadPullbackLiteralEquiv`, `isExtremeNonnegQuadForm_quadPullbackLiteralEquiv_iff`.
- **Correlation duality**: `quadIncidenceVec`, `correlationPolytope`, `quadIncidenceVec_mem_correlationPolytope`, `isNonnegQuadForm_iff_forall_mem_correlationPolytope`.
- **Canonical families**: `quadCardDiffSq`, `evalQuadForm_quadCardDiffSq_of_isBinaryVec`, `isNonnegQuadForm_quadCardDiffSq`, `quadFormVar`, `quadFormComplVar`, `quadFormPairPos`, `quadFormPairMix`, `quadFormPairNeg`, `quadFormVar_eq_add`, `not_isExtremeNonnegQuadForm_quadFormVar`, `isExtremeNonnegQuadForm_quadFormVar_of_unique`, `isExtremeNonnegQuadForm_quadFormPairPos`, `isExtremeNonnegQuadForm_quadFormPairMix`, `isExtremeNonnegQuadForm_quadFormPairNeg`, `quadFormTripleSym`, `quadFormTripleAsym`, `isExtremeNonnegQuadForm_quadFormTripleSym`, `isExtremeNonnegQuadForm_quadFormTripleAsym`, `quadFormBinomial`, `evalQuadForm_quadFormBinomial_of_isBinaryVec`, `isNonnegQuadForm_quadFormBinomial`, `isExtremeNonnegQuadForm_quadFormBinomial`.

**Sources**: [Grötschel, Lovász & Schrijver 1993](https://doi.org/10.1007/978-3-642-78240-4), *Geometric Algorithms and Combinatorial Optimization*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Boros & Hammer 2002](https://doi.org/10.1016/s0166-218x(01)00341-9), *Pseudo-Boolean optimization*; [Padberg 1989](https://doi.org/10.1007/bf01589101), *The boolean quadric polytope: Some characteristics, facets and relatives*; [De Simone 1990](https://doi.org/10.1016/0012-365x(90)90056-n), *The cut polytope and the Boolean quadric polytope*


### Quadratic Multilinear Polynomial Forms, Posiforms, Autarkies, and the Roof-Dual Bound

`PaperLib.Optimization.Qubo.Posiform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Qubo/Posiform.lean) · 93 public theorems · 27 definitions · 1,376 lines

Flags: 1 formalization caveat

General optimization infrastructure for quadratic multilinear polynomial forms (`QuadIndex`, `evalQuadForm`), quadratic posiform representations (`PosiformTerm`, `evalLiteral`, `evalPosiform`, `IsPosiformNonneg`, `IsPosiformRep`), exact multilinear expansion (`posiformToQuad`), posiform autarkies (`IsAutarky`, `extendAssign`, `unionAssign`, `maxAutarkyDomain`, `allPosiformAutarkyDomain`), partial optimality (`IsPartiallyOptimal`), and the roof-dual bound (`roofDualBound`, `IsRoofDualOptimal`), built on `Optimization.Qubo.Basic` and canonical `Mathlib` carriers (`Finset`, `Fintype`, `Matrix`, `IsGreatest`, and `sSup`).

**Main declarations**

- **Quadratic multilinear polynomial forms & QUBO**: `QuadIndex`, `QuadIndex.empty`, `QuadIndex.single`, `QuadIndex.pair`, `QuadIndex.pair_comm`, `QuadIndex.eq_empty_or_single_or_pair`, `evalQuadForm`, `evalQuadForm_zero`, `evalQuadForm_eq_split`, `evalQuadForm_eq_on_binary_iff` (Hammer–Rudeanu uniqueness), `IsQuadMinSol`, `exists_isQuadMinSol`, `quadToMatrix`, `quadToMatrix_isSymm`, `evalQuadForm_eq_quboObj`, `isQuadMinSol_iff_isQUBOMinSol`, `IsPartiallyOptimal`.
- **Quadratic posiforms and multilinear expansion**: `PosiformTerm`, `PosiformTerm.empty`, `PosiformTerm.single`, `PosiformTerm.pair`, `PosiformTerm.pair_comm`, `PosiformTerm.single_ne_empty`, `PosiformTerm.pair_ne_empty`, `PosiformTerm.single_ne_pair`, `PosiformTerm.eq_empty_or_single_or_pair`, `evalLiteral`, `evalLiteral_nonneg`, `evalLiteral_le_one`, `evalPosiform`, `evalPosiform_eq_split`, `sum_posiformTerm_pair_fiber`, `evalPosiform_eq_split_pair`, `IsPosiformNonneg`, `IsPosiformRep`, `termQuadCoeff`, `posiformToQuad`, `evalQuadForm_posiformToQuad`, `isPosiformRep_iff_posiformToQuad_eq`, `exists_isPosiformRep`, `posiformConst_le_evalPosiform`, `posiformConst_le_evalQuadForm`, `bddAbove_posiformConst`.
- **Autarkies, maximal autarky domains, and roof-dual bound**: `IsAutarky`, `isAutarky_empty`, `extendAssign`, `isBinaryVec_extendAssign`, `IsAutarky.evalPosiform_extendAssign_le`, `IsAutarky.isPartiallyOptimal` (Boros–Hammer partial optimality), `unionAssign`, `IsAutarky.union`, `IsAutarky.exists_union`, `maxAutarkyDomain`, `mem_maxAutarkyDomain_iff`, `subset_maxAutarkyDomain_of_isAutarky`, `exists_isAutarky_maxAutarkyDomain`, `isGreatest_maxAutarkyDomain`, `allPosiformAutarkyDomain`, `mem_allPosiformAutarkyDomain_iff`, `maxAutarkyDomain_subset_allPosiformAutarkyDomain`, `roofDualBound`, `posiformConst_le_roofDualBound`, `roofDualBound_le_of_isBinaryVec`, `IsRoofDualOptimal`.

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Boros & Hammer 2002](https://doi.org/10.1016/s0166-218x(01)00341-9), *Pseudo-Boolean optimization*; [Hammer, Hansen & Simeone 1984](https://doi.org/10.1007/bf02612354), *Roof duality, complementation and persistency in quadratic 0-1 optimization*; [Boros, Hammer & Tavares 2007](https://doi.org/10.1007/s10732-007-9009-3), *Local search heuristics for Quadratic Unconstrained Binary Optimization (QUBO)*


### Polynomial-Time Computation of Roof-Dual-Optimal Posiforms and Maximal Autarkies

`PaperLib.Optimization.Qubo.PosiformPolyTime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Qubo/PosiformPolyTime.lean) · 55 public theorems · 30 definitions · 1,488 lines

Strongly polynomial-time algorithms for quadratic posiforms and roof duality: implication-graph maximal autarkies, Edmonds–Karp step bounds on `TauCeti.BoundedFlow`, and Boros–Hammer network-flow roof-dual-optimal posiforms.

**Main declarations**

- `IterStep`, `autarkyAdj`, `autarkyReach`, `isAutarky_iff_autarkyAdj`, `autarkyReachIn`, `mem_maxAutarkyDomain_iff_not_autarkyReach`, `autarkyReach_iff_autarkyReachIn_card`, `computeMaxAutarkyDomain`, `computeMaxAutarky`, `isAutarky_computeMaxAutarky`, `exists_shortestAugmentation_chain_le`, `ImplicationVertex`, `canonicalInitPosiform`, `implicationCap`, `IsSymmetricFlow`, `symmetrizeFlow`, `posiformOfSymFlow`, `isRoofDualOptimal_posiformOfSymFlow_of_isMaximum`, `exists_roofDualOptimal_via_shortestAugmentation`, `exists_roofDualOptimal_and_maxAutarky_polySteps`.

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Grötschel, Lovász & Schrijver 1993](https://doi.org/10.1007/978-3-642-78240-4), *Geometric Algorithms and Combinatorial Optimization*; [Boros & Hammer 2002](https://doi.org/10.1016/s0166-218x(01)00341-9), *Pseudo-Boolean optimization*; [Hammer, Hansen & Simeone 1984](https://doi.org/10.1007/bf02612354), *Roof duality, complementation and persistency in quadratic 0-1 optimization*; [Ford & Fulkerson 1956](https://doi.org/10.4153/cjm-1956-045-5), *Maximal Flow Through a Network*


### Rhys LP (McCormick) Relaxation of Quadratic Unconstrained Binary Optimization

`PaperLib.Optimization.Qubo.RhysLP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Qubo/RhysLP.lean) · 52 public theorems · 9 definitions · 671 lines

Flags: 1 formalization caveat

General optimization infrastructure for the Rhys LP (McCormick linearization) relaxation of Quadratic Unconstrained Binary Optimization (QUBO), built directly on canonical `Mathlib` types (`Finset V`, `{S : Finset V // S.card ≤ 2}`, `{S : Finset V // S.card = 2}`, `Convex`, `IsClosed`, `IsCompact`, `Continuous`, `sInf`) and `PaperLib.UnitCommitment.IsBinaryVec`.

**Main declarations**

- **Rhys / McCormick feasible set ($\Lambda_V$)**: `IsRhysFeasible`, `isRhysFeasible_iff`, projection lemmas (`nonneg_x`, `le_one_x`, `ge_sum_sub_one`, `le_of_mem`, `nonneg_y`, `le_one_y`), pairwise specializations (`ge_add_sub_one`, `one_sub_add_nonneg`, `sub_nonneg`), pairwise characterization `isRhysFeasible_iff_pair`, and the integral-endpoint identity `IsRhysFeasible.pair_eq_mul_of_binary`.
- **Product lift**: `rhysProdLift`, `isRhysFeasible_rhysProdLift`, `isRhysFeasible_zero`, `isRhysFeasible_of_isBinaryVec`, and `IsRhysFeasible.eq_rhysProdLift_of_isBinaryVec`.
- **Rhys LP objective, polytope geometry, and optimality**: `rhysObj`, `rhysObj_rhysProdLift`, `rhysObj_eq_of_isBinaryVec`, `continuous_rhysObj`, `rhysPolytope`, `rhysPolytope_nonempty`, `convex_rhysPolytope`, `isClosed_rhysPolytope`, `isCompact_rhysPolytope`, `IsRhysOptimal`, `exists_isRhysOptimal`, `rhysOptVal`, `rhysOptVal_le_of_isRhysFeasible`, `IsRhysOptimal.rhysObj_eq_rhysOptVal`, and `isRhysOptimal_iff_rhysObj_eq_rhysOptVal`.
- **Integral domain and induced Boolean assignment**: `integralDomain`, `mem_integralDomain_iff`, `integralDomain_eq_univ_iff`, `integralAssign`, `integralAssign_eq_true_iff`, `integralAssign_eq_false_iff`, and `ite_integralAssign_eq`.
- **Nontrivial `Fin 2` witnesses**: fractional feasibility, infeasibility, quadratic optimality and non-optimality, and partial integral-domain witnesses on `Fin 2`.

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Padberg 1989](https://doi.org/10.1007/bf01589101), *The boolean quadric polytope: Some characteristics, facets and relatives*; [Boros & Hammer 2002](https://doi.org/10.1016/s0166-218x(01)00341-9), *Pseudo-Boolean optimization*; [Hammer, Hansen & Simeone 1984](https://doi.org/10.1007/bf02612354), *Roof duality, complementation and persistency in quadratic 0-1 optimization*


### Roof Duality, Continuous Posiform Linearization, and Rhys LP Persistency

`PaperLib.Optimization.Qubo.RoofDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Qubo/RoofDuality.lean) · 32 public theorems · 2 definitions · 903 lines

Domain-agnostic Layer 3 optimization infrastructure connecting quadratic posiform representations (`Optimization.Qubo.Posiform`) and the Rhys LP / McCormick relaxation (`Optimization.Qubo.RhysLP`) via affine Farkas duality (`Matrix.farkas_affine`), establishing the Hammer–Hansen–Simeone strong roof duality theorem, complementary slackness, induced autarkies on integral coordinates, and Rhys LP persistency (partial optimality).

**Main declarations**

- **Bridge between `rhysObj` and `evalQuadForm`**: `rhysObj_rhysProdLift_eq_evalQuadForm`, `rhysObj_eq_evalQuadForm_of_isBinaryVec`, `rhysOptVal_le_evalQuadForm`.
- **Linearized posiform terms and continuous posiform expansion**: `evalRhysTerm`, `evalRhysTerm_empty`, `evalRhysTerm_single_false`, `evalRhysTerm_single_true`, `evalRhysTerm_pair_ff`, `evalRhysTerm_pair_ft`, `evalRhysTerm_pair_tf`, `evalRhysTerm_pair_tt`, `evalRhysTerm_rhysProdLift`, `evalRhysTerm_nonneg`, `rhysObj_posiformToQuad`, `rhysObj_eq_sum_evalRhysTerm`, `rhysObj_eq_continuous_posiform`.
- **Weak and strong roof duality & complementary slackness**: `posiformConst_le_rhysObj`, `posiformConst_le_rhysOptVal`, `roofDualBound_le_rhysOptVal`, `exists_isPosiformRep_const_eq_rhysOptVal`, `roofDualBound_eq_rhysOptVal` (Hammer–Hansen–Simeone strong roof duality), `exists_isRoofDualOptimal`, `IsRhysOptimal.rhysObj_eq_roofDualBound`, `IsRhysOptimal.sum_nonempty_evalRhysTerm_eq_zero`, `IsRhysOptimal.mul_evalRhysTerm_eq_zero`, `IsRhysOptimal.evalRhysTerm_eq_zero_of_ne_zero`.
- **Autarky and Rhys LP persistency**: `IsRhysOptimal.isAutarky_integralAssign`, `IsRhysOptimal.integralDomain_subset_maxAutarkyDomain`, `IsRhysOptimal.integralDomain_subset_allPosiformAutarkyDomain`, `IsRhysOptimal.isPartiallyOptimal` (Hammer–Hansen–Simeone Rhys LP persistency).
- **Nontrivial `Fin 2` witnesses**: `roofDualBound_eq_rhysOptVal_fin_two_witness` and `isRhysOptimal_persistency_fin_two_witness`.

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Grötschel, Lovász & Schrijver 1993](https://doi.org/10.1007/978-3-642-78240-4), *Geometric Algorithms and Combinatorial Optimization*; [Hammer, Hansen & Simeone 1984](https://doi.org/10.1007/bf02612354), *Roof duality, complementation and persistency in quadratic 0-1 optimization*; [Boros & Hammer 2002](https://doi.org/10.1016/s0166-218x(01)00341-9), *Pseudo-Boolean optimization*; [Adams & Dearing 1994](https://doi.org/10.1016/0166-218x(92)00119-7), *On the equivalence between roof duality and Lagrangian duality for unconstrained 0-1 quadratic programming problems*


