# Affine Weyl

Area `PaperLib.GroupTheory.AffineWeyl` of DeepMind's PaperLib: 6 modules, 404 public theorems, 84 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Action` | 130 | Affine Weyl Group Actions, Pohozaev Invariance, and Nonnegative Matrix Orbits |
| `Cartan` | 53 | Affine Cartan Matrices, Pohozaev Quadratic Forms, and $\mathbf{C}_n^{(1),t}$ Folding |
| `SetChainA` | 61 | Type-$\mathbf{A}_n^{(1)}$ Set Chains, Inverse-Cartan Evaluations, and Permutation Orbit Closure |
| `SetChainCt` | 53 | Type-$\mathbf{C}_n^{(1),t}$ Set Chains, Signed-Permutation Actions, and Orbit Closure |
| `SignedPermC` | 60 | Cyclic Index Shifts, Maximal Consecutive Blocks, and Type-`C` Signed Permutations |
| `TypeDCartan` | 47 | Affine Type $D_n^{(1)}$ Generalized Cartan, Coxeter Matrices, and TauCeti Bridges |

### Affine Weyl Group Actions, Pohozaev Invariance, and Nonnegative Matrix Orbits

`PaperLib.GroupTheory.AffineWeyl.Action` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/AffineWeyl/Action.lean) · 130 public theorems · 22 definitions · 1,465 lines

Simple-reflection actions of the affine Weyl groups of types $\mathbf{A}_n^{(1)}$ and $\mathbf{C}_n^{(1),t}$ on $\mathbb{R}^{n+1}$, Coxeter presentations via `PresentedGroup`, Pohozaev quadratic-form invariance and even-integer parity at $\bm{\mu} = \mathbf{1}$, matrix orbits with Vieta nonnegativity and $\Gamma_N^{\mathbf{A}} = \Gamma_{\mathbf{A}}$, cyclic-shift equivariance, and nontrivial non-vacuity witnesses.

**Main declarations**

- `AffineWeyl.reflA`, `AffineWeyl.reflA_apply_eq_add_cyc`, `AffineWeyl.reflCt`, `AffineWeyl.reflCt_apply_zero`, `AffineWeyl.reflCt_apply_last`, `AffineWeyl.reflCt_apply_mid`: simple reflection permutations on `Fin (n + 1) → ℝ`.
- `AffineWeyl.reflA_comm`, `AffineWeyl.reflA_braid`, `AffineWeyl.reflCt_comm`, `AffineWeyl.reflCt_braid`, `AffineWeyl.reflCt_edge_zero`, `AffineWeyl.reflCt_edge_last`: Coxeter relations for `reflA` and `reflCt` when `2 ≤ n`.
- `AffineWeyl.affineWeylRelsA`, `AffineWeyl.AffineWeylGroupA`, `AffineWeyl.genA`, `AffineWeyl.actionA`, `AffineWeyl.affineWeylRelsCt`, `AffineWeyl.AffineWeylGroupCt`, `AffineWeyl.genCt`, `AffineWeyl.actionCt`: `PresentedGroup` presentations and homomorphisms.
- `AffineWeyl.applyWordA`, `AffineWeyl.orbitA`, `AffineWeyl.IsSimplestChainA`, `AffineWeyl.applyWordCt`, `AffineWeyl.orbitCt`, `AffineWeyl.IsSimplestChainCt`: word evaluation, orbits $\Gamma_{\mathbf{A}}(\bm{\mu})$ and $\Gamma_{\mathbf{C}^t}(\bm{\mu})$, and minimal-length chains.
- `AffineWeyl.satisfiesPohozaevA_of_mem_orbitA`, `AffineWeyl.satisfiesPohozaevCt_of_mem_orbitCt`, `AffineWeyl.exists_even_int_of_mem_orbitA_one`, `AffineWeyl.exists_even_int_of_mem_orbitCt_one`: Pohozaev invariance and even-integer parity.
- `AffineWeyl.matReflA`, `AffineWeyl.matEval`, `AffineWeyl.matOrbitA`, `AffineWeyl.matPohozaevSetA`, `AffineWeyl.matOrbitA_nonneg`, `AffineWeyl.exists_natMatrix_of_mem_orbitA`, `AffineWeyl.matPohozaevSetA_eq_matOrbitA`: integer linear-form matrices, Vieta nonnegativity, and $\Gamma_N^{\mathbf{A}} = \Gamma_{\mathbf{A}}$.
- `AffineWeyl.reflA_comp_cyclicShiftPerm`, `AffineWeyl.comp_cyclicShiftPerm_mem_orbitA_iff`, `AffineWeyl.comp_cyclicShiftPerm_symm_mem_orbitA_iff`: cyclic-shift equivariance.

**Sources**: [Kac 1990](https://doi.org/10.1017/cbo9780511626234), *Infinite-Dimensional Lie Algebras*; Bourbaki 2002, *Lie Groups and Lie Algebras, Chapters 4–6*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Carter 2005](https://doi.org/10.1017/cbo9780511614910), *Lie Algebras of Finite and Affine Type*


### Affine Cartan Matrices, Pohozaev Quadratic Forms, and $\mathbf{C}_n^{(1),t}$ Folding

`PaperLib.GroupTheory.AffineWeyl.Cartan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/AffineWeyl/Cartan.lean) · 53 public theorems · 11 definitions · 916 lines

Generalized Cartan matrices of affine types $\mathbf{A}_n^{(1)}$ and $\mathbf{C}_n^{(1),t}$ (and finite $\mathbf{C}_n$ / reversed $\mathbf{C}_n$-type blocks), boundary and left-inverse identities for `AlgebraicGeometry.invCartanA`, Pohozaev quadratic-form equivalences, and the folding embedding $\mathbf{C}_n^{(1),t} \hookrightarrow \mathbf{A}_{2n-1}^{(1)}$.

**Main declarations**

- `AffineWeyl.cycNext`, `AffineWeyl.cycPrev`, `AffineWeyl.cycNextPerm`: cyclic neighbors and permutation on `Fin (n + 1)`.
- `AffineWeyl.affineCartanA`, `AffineWeyl.affineCartanA_eq_affineDynkinType`, `AffineWeyl.sum_affineCartanA_row`, `AffineWeyl.sum_affineCartanA_col`, `AffineWeyl.affineCartanA_mulVec_apply`: affine $\mathbf{A}_n^{(1)}$ Cartan matrix and API.
- `AffineWeyl.affineCartanCt`, `AffineWeyl.ctWeight`, `AffineWeyl.sum_affineCartanCt_row`, `AffineWeyl.sum_ctWeight_mul_affineCartanCt_col`, `AffineWeyl.affineCartanCt_mulVec_apply`, `AffineWeyl.cartanMatrixCType`, `AffineWeyl.cartanMatrixCType_eq_submatrix_rev`: affine $\mathbf{C}_n^{(1),t}$ Cartan matrix, symmetrizer weights, and finite $\mathbf{C}_n$ / reversed $\mathbf{C}_n$-type matrices.
- `AffineWeyl.invCartanA_apply_zero_add_last`, `AffineWeyl.invCartanA_apply_last_add_zero`, `AffineWeyl.sum_invCartanA_mul_affineCartanA_mulVec`: endpoint sums and left-inversion formula.
- `AffineWeyl.SatisfiesPohozaevA`, `AffineWeyl.satisfiesPohozaevA_iff_cartan`, `AffineWeyl.satisfiesPohozaevA_iff_invCartanA`, `AffineWeyl.SatisfiesPohozaevCt`, `AffineWeyl.satisfiesPohozaevCt_iff_cartan`: Pohozaev quadratic forms and Cartan equivalences.
- `AffineWeyl.foldIdx`, `AffineWeyl.foldCtToA`, `AffineWeyl.sum_foldCtToA`, `AffineWeyl.affineCartanA_mulVec_foldCtToA`, `AffineWeyl.satisfiesPohozaevA_foldCtToA_iff`: folding embedding $\mathbf{C}_n^{(1),t} \hookrightarrow \mathbf{A}_{2n-1}^{(1)}$.
- `AffineWeyl.exists_satisfiesPohozaevA_two`, `AffineWeyl.exists_not_satisfiesPohozaevA_two`, `AffineWeyl.exists_satisfiesPohozaevCt_two`, `AffineWeyl.exists_not_satisfiesPohozaevCt_two`: positive and negative `[Nontrivial]` witnesses.

**Sources**: [Kac 1990](https://doi.org/10.1017/cbo9780511626234), *Infinite-Dimensional Lie Algebras*; [Carter 2005](https://doi.org/10.1017/cbo9780511614910), *Lie Algebras of Finite and Affine Type*; Bourbaki 2002, *Lie Groups and Lie Algebras, Chapters 4–6*


### Type-$\mathbf{A}_n^{(1)}$ Set Chains, Inverse-Cartan Evaluations, and Permutation Orbit Closure

`PaperLib.GroupTheory.AffineWeyl.SetChainA` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/AffineWeyl/SetChainA.lean) · 61 public theorems · 17 definitions · 1,478 lines

Flags: 1 formalization caveat

Set-chain generator words of affine type $\mathbf{A}_n^{(1)}$ on consecutive and wrap-around blocks, closed-form evaluations via `AlgebraicGeometry.invCartanA` and shifted-parameter sums, proper-subset orbit closure on $\Gamma_{\mathbf{A}}(\bm{\mu})$, interior agreement with type $\mathbf{C}_n^{(1),t}$, and permutation-formula orbit closure over `Equiv.Perm (Fin (n + 1))`.

**Main declarations**

- `AffineWeyl.shiftedMuA`, `AffineWeyl.two_mul_shiftedMuA_eq_cyc`, `AffineWeyl.reflA_apply_self_eq_add_shiftedMuA`, `AffineWeyl.shiftedMuA_comp_cyclicShiftPerm`, `AffineWeyl.sum_two_mul_shiftedMuA_range`: shifted parameters and cyclic telescoping sums.
- `AffineWeyl.jChainSweepA`, `AffineWeyl.jChainWordA`, `AffineWeyl.length_jChainWordA`, `AffineWeyl.mem_jChainWordA_bounds`, `AffineWeyl.wrapJChainWordA`: set-chain words and bounds.
- `AffineWeyl.sum_invCartanA_symm_eq_double_sum`, `AffineWeyl.blockUpdateA`, `AffineWeyl.blockChainEvalA`, `AffineWeyl.applyWordA_jChainWordA`, `AffineWeyl.blockChainEvalA_mem_orbitA`: finite-$\mathbf{A}_{l+1}$ inverse-Cartan telescoping and consecutive-block evaluation.
- `AffineWeyl.wrapBlockChainEvalA`, `AffineWeyl.applyWordA_wrapJChainWordA`, `AffineWeyl.consecBlockWordA`, `AffineWeyl.consecBlockShiftA`, `AffineWeyl.linearBlockOf`, `AffineWeyl.properSubsetEvalA`, `AffineWeyl.exists_word_applyWordA_eq_properSubsetEvalA`, `AffineWeyl.properSubsetEvalA_mem_orbitA`: wrap-around, multi-block, and proper-subset closure.
- `AffineWeyl.reflCt_eq_reflA_of_interior`, `AffineWeyl.applyWordCt_eq_applyWordA_of_interior`: interior reflection and word agreement between $\mathbf{C}_n^{(1),t}$ and $\mathbf{A}_n^{(1)}$.
- `AffineWeyl.shiftedMuPrefixSumA`, `AffineWeyl.permOrbitVecA`, `AffineWeyl.permOrbitVecA_one`, `AffineWeyl.permOrbitVecA_last`, `AffineWeyl.permOrbitVecA_mul_adjSwap`, `AffineWeyl.permOrbitVecA_mem_orbitA`, `AffineWeyl.embedBlockPerm`, `AffineWeyl.permOrbitVecA_embedBlockPerm_mem_orbitA`: permutation-formula orbit closure.
- `AffineWeyl.exists_jChainWordA_eval_witness`, `AffineWeyl.exists_permOrbitVecA_witness`: concrete non-vacuity witnesses at $n = 2$.

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Kac 1990](https://doi.org/10.1017/cbo9780511626234), *Infinite-Dimensional Lie Algebras*


### Type-$\mathbf{C}_n^{(1),t}$ Set Chains, Signed-Permutation Actions, and Orbit Closure

`PaperLib.GroupTheory.AffineWeyl.SetChainCt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/AffineWeyl/SetChainCt.lean) · 53 public theorems · 12 definitions · 1,187 lines

Boundary and interior set chains for the affine Weyl group action of type $\mathbf{C}_n^{(1),t}$ on $\mathbb{R}^{n+1}$, `Fin.rev` symmetry, inverse-Cartan and explicit evaluations, signed-permutation and interior block orbit closure, and linear-separation commutation on consecutive blocks.

**Main declarations**

- `AffineWeyl.μStarCt`, `AffineWeyl.affineCartanCt_rev`, `AffineWeyl.μStarCt_comp_rev`, `AffineWeyl.reflCt_comp_rev`, `AffineWeyl.applyWordCt_comp_rev`, `AffineWeyl.comp_rev_mem_orbitCt_iff`: shifted parameters $\mu_s^*$ and `Fin.rev` equivariance.
- `AffineWeyl.betaLeft`, `AffineWeyl.signedPermUpdateCtLeft`, `AffineWeyl.signedPermUpdateCtLeft_mem_orbitCt`, `AffineWeyl.betaRight`, `AffineWeyl.signedPermUpdateCtRight`, `AffineWeyl.signedPermUpdateCtRight_mem_orbitCt`: boundary signed-permutation orbit closure.
- `AffineWeyl.sweepCtLeft`, `AffineWeyl.jChainCtLeft`, `AffineWeyl.sweepCtRight`, `AffineWeyl.jChainCtRight`, `AffineWeyl.applyWordCt_jChainCtLeft`, `AffineWeyl.applyWordCt_jChainCtLeft_explicit`, `AffineWeyl.applyWordCt_jChainCtRight`, `AffineWeyl.applyWordCt_jChainCtRight_explicit`: boundary $J$-chains and exact evaluations.
- `AffineWeyl.permBlockUpdateCtInterior`, `AffineWeyl.permBlockUpdateCtInterior_mem_orbitCt`, `AffineWeyl.jChainCtInterior`, `AffineWeyl.applyWordCt_jChainCtInterior`: interior block orbit closure and $J$-chains.
- `AffineWeyl.applyWordCt_comm_of_areLinearlySeparatedBlocks`, `AffineWeyl.applyWordCt_append_apply_left_of_sep`, `AffineWeyl.applyWordCt_append_apply_right_of_sep`: commutation on separated blocks.

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Kac 1990](https://doi.org/10.1017/cbo9780511626234), *Infinite-Dimensional Lie Algebras*


### Cyclic Index Shifts, Maximal Consecutive Blocks, and Type-`C` Signed Permutations

`PaperLib.GroupTheory.AffineWeyl.SignedPermC` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/AffineWeyl/SignedPermC.lean) · 60 public theorems · 13 definitions · 886 lines

Cyclic shift permutations on `Fin (n + 1)`, maximal consecutive and wrap-around index-block decompositions on `Fin (n + 1)`, adjacent-transposition induction on `Equiv.Perm (Fin (m + 1))`, and generation of the centrosymmetric signed permutation subgroup `AffineWeyl.signedPermC l ≤ Equiv.Perm (Fin (2 * l + 2))` by `AffineWeyl.simpleSignedPermC l`.

**Main declarations**

- `AffineWeyl.cyclicShiftPerm`: cyclic shift `i ↦ (i + r) mod (n + 1)` on `Fin (n + 1)`.
- `AffineWeyl.consecutiveFinset`, `AffineWeyl.IsConsecutiveBlock`, `AffineWeyl.IsWrapAroundBlock`, `AffineWeyl.AreSeparatedBlocks`, `AffineWeyl.AreLinearlySeparatedBlocks`: consecutive and wrap-around index blocks and their linear and cyclic separation relations.
- `AffineWeyl.exists_linear_block_decomp`, `AffineWeyl.exists_cyclic_block_decomp`, `AffineWeyl.exists_ct_block_decomp`: maximal block decomposition theorems.
- `AffineWeyl.adjSwap`, `AffineWeyl.perm_induction_adjSwap`: adjacent transpositions and induction on `Equiv.Perm (Fin (m + 1))`.
- `AffineWeyl.signedPermC`, `AffineWeyl.simpleSignedPermC`, `AffineWeyl.signedPermC_eq_closure_simple`, `AffineWeyl.signedPermC_induction`: the type-`C` signed permutation subgroup of `Equiv.Perm (Fin (2 * l + 2))` and its simple generation.

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*


### Affine Type $D_n^{(1)}$ Generalized Cartan, Coxeter Matrices, and TauCeti Bridges

`PaperLib.GroupTheory.AffineWeyl.TypeDCartan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/AffineWeyl/TypeDCartan.lean) · 47 public theorems · 9 definitions · 584 lines

Flags: 2 formalization caveats

Generalized Cartan matrices and Coxeter matrices of affine type $D_n^{(1)}$ ($n \ge 4$) in Bourbaki node numbering, together with the central-star presentation of $D_4^{(1)}$, the explicit node permutation identifying them, the Kac null-root weights, and explicit bridges to upstream `TauCeti.AffineDynkinType.D` and `TauCeti.starCartanMatrix ![1, 1, 1, 1]`.

**Main declarations**

- `AffineWeyl.affineCartanD`, `AffineWeyl.affineCartanD_diag`, `AffineWeyl.affineCartanD_isSymm`, `AffineWeyl.affineCartanD_offDiag_nonpos`, `AffineWeyl.affineCartanD_isSimplyLaced`, `AffineWeyl.affineCartanD_submatrix_succ`: generalized Cartan matrix of affine type $D_n^{(1)}$ in Bourbaki node numbering (`0` attached to `2`, and `1, \dots, n` forming the $D_n$ diagram).
- `AffineWeyl.starCartanMatrix4`, `AffineWeyl.starEquiv4`, `AffineWeyl.starCartanMatrix4_eq_submatrix_affineCartanD`: central-star Cartan matrix of $D_4^{(1)}$ (central node `0`, outer leaves `1, 2, 3, 4`) and its identification with `AffineWeyl.affineCartanD 4` via `Equiv.swap 0 2`.
- `AffineWeyl.kacLabels4`, `AffineWeyl.kacLabelsD`, `AffineWeyl.starCartanMatrix4_mulVec_kacLabels4`, `AffineWeyl.vecMul_kacLabels4_starCartanMatrix4`, `AffineWeyl.affineCartanD_mulVec_kacLabelsD`, `AffineWeyl.vecMul_kacLabelsD_affineCartanD`: Kac null-root weights (`2` on interior nodes `2, \dots, n - 2` and `1` on the four leaf nodes `0, 1, n - 1, n`) and kernel identities.
- `AffineWeyl.coxeterMatrixD`, `AffineWeyl.starCoxeterMatrix4`, `AffineWeyl.starCoxeterMatrix4_eq_reindex`, `AffineWeyl.starCoxeterMatrix4_apply_self`, `AffineWeyl.starCoxeterMatrix4_apply_zero_succ`, `AffineWeyl.starCoxeterMatrix4_apply_succ_zero`, `AffineWeyl.starCoxeterMatrix4_apply_succ_succ`: affine type $D_n^{(1)}$ and central-star $D_4^{(1)}$ Coxeter matrices.
- `AffineWeyl.bourbakiEquivD`, `AffineWeyl.affineCartanD_eq_submatrix_affineDynkinType`, `AffineWeyl.marks_D_comp_bourbakiEquivD`, `AffineWeyl.starCartanMatrix4_eq_submatrix_affineDynkinType_D4`, `AffineWeyl.starIndexEquivD4`, `AffineWeyl.starCartanMatrix_one_four_eq_submatrix`: explicit relabelling bridges to `TauCeti.AffineDynkinType.D` and `TauCeti.starCartanMatrix`.

**Sources**: [Kac 1990](https://doi.org/10.1017/cbo9780511626234), *Infinite-Dimensional Lie Algebras*; Bourbaki 2002, *Lie Groups and Lie Algebras, Chapters 4–6*; [Carter 2005](https://doi.org/10.1017/cbo9780511614910), *Lie Algebras of Finite and Affine Type*


