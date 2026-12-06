# Permanent

Area `PaperLib.LinearAlgebra.Permanent` of DeepMind's PaperLib: 14 modules, 409 public theorems, 66 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BlockDiagonal` | 8 | Permanents of Block Triangular and Block Diagonal Matrices |
| `CarlitzLevine` | 10 | Borchardt's Determinant-Permanent Identity and the Carlitz–Levine Theorem |
| `Glynn` | 21 | Glynn's Formula for the Matrix Permanent, Generic Matrix Polynomials, and Fischer Polarization |
| `Hafnian` | 47 | Matrix Hafnians |
| `Indecomposable` | 45 | Indecomposable Matrices, Tie Points, and Permanental Minors |
| `KroneckerBounds` | 16 | Kronecker Product Permanent Inequalities |
| `Laplace` | 25 | Laplace Expansion and Low-Dimensional Permanent Identities |
| `Multidimensional` | 50 | Structural Theory of `Hypermatrix.permanent`: Laplace Expansion, Slice Linearity, and Minors |
| `Polystochastic` | 33 | Multidimensional Permanents, `k`-Stochastic Hypermatrices, and the Polystochastic Conjecture |
| `QPermanent` | 26 | The $q$-Permanent of a Square Matrix and Inversion Length |
| `RankTwoBlock` | 19 | Block-Repeated Permanents, Exact Low-Rank Identities, and the Rank-Two Conjecture |
| `Repeated` | 44 | Glynn's Formula for Matrices with Repeated Rows and Columns |
| `Tensor` | 31 | Determinant, Permanent, and Weighted Permanent Tensors and Glynn Tensor Rank |
| `TotallyNonneg` | 34 | Permanent Inequalities for Nonnegative and Totally Nonnegative Matrices |

### Permanents of Block Triangular and Block Diagonal Matrices

`PaperLib.LinearAlgebra.Permanent.BlockDiagonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Permanent/BlockDiagonal.lean) · 8 public theorems · 6 definitions · 353 lines

This module develops the multiplicativity of the matrix permanent under block-triangular and block-diagonal decompositions, together with arbitrary bijective submatrix reindexing invariance, non-vacuity evaluations, and non-zero off-diagonal sharpness witnesses.

**Main declarations**

- `Matrix.permanent_fromBlocks_zero₁₂`: `(fromBlocks A 0 C D).permanent = A.permanent * D.permanent` for a block lower-triangular matrix over a commutative semiring.
- `Matrix.permanent_fromBlocks_zero₂₁`: `(fromBlocks A B 0 D).permanent = A.permanent * D.permanent` for a block upper-triangular matrix over a commutative semiring.
- `Matrix.permanent_fromBlocks_zero`: `(fromBlocks A 0 0 D).permanent = A.permanent * D.permanent`.
- `Matrix.permanent_submatrix_equiv_block_diagonal`: `(M.submatrix e₁ e₂).permanent = M.permanent` for any bijections `e₁, e₂ : m ≃ n`.
- `Matrix.permanent_blockDiagonal'`: `(blockDiagonal' M).permanent = ∏ i, (M i).permanent` for heterogeneous square blocks.
- `Matrix.permanent_blockDiagonal`: `(blockDiagonal M).permanent = ∏ i, (M i).permanent` for homogeneous square blocks.
- `Matrix.permanent_fromBlocks_zero_fin_two_witness`: concrete `2 × 2` block-diagonal evaluation witness over `ℕ`.
- `Matrix.permanent_fromBlocks_nonzero_offdiag_sharpness`: sharpness witness over `ℕ` showing that nonzero off-diagonal blocks strictly violate multiplicativity (`2 ≠ 1`).

**Literature-linked results**

- *theorem, exact match* — Block-triangular and block-diagonal multiplicativity per(diag(A, B)) = per(A) per(B) for matrix permanents. (6 declarations; Minc 1984; Brualdi & Ryser 1991)

**Sources**: [Minc 1984](https://doi.org/10.1017/cbo9781107340688), *Permanents*; [Brualdi & Ryser 1991](https://doi.org/10.1017/cbo9781107325708), *Combinatorial Matrix Theory*


### Borchardt's Determinant-Permanent Identity and the Carlitz–Levine Theorem

`PaperLib.LinearAlgebra.Permanent.CarlitzLevine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Permanent/CarlitzLevine.lean) · 10 public theorems · 0 definitions · 654 lines

This module proves row/column scaling and row-zero expansion formulas for `Matrix.permanent`, Borchardt's classical identity (1855) for Cauchy matrices of order two, $$ \det\bigl[(a_i + b_j)^{-2}\bigr] = \det\bigl[(a_i + b_j)^{-1}\bigr]\, \mathrm{per}\bigl[(a_i + b_j)^{-1}\bigr], $$ and the Carlitz–Levine theorem (1960) extending Borchardt's identity to arbitrary matrices of rank at most two with no zero entries over an infinite field: $$ \det[M_{-2}] = \det[M_{-1}]\,\mathrm{per}[M_{-1}], $$ where $M_p(i, j) = M(i, j)^p$ denotes the entrywise $p$-th Hadamard power.

**Main declarations**

- `Matrix.permanent_mul_row`, `Matrix.permanent_mul_column`: row-wise and column-wise diagonal scaling formulas for `Matrix.permanent` over any commutative semiring.
- `Matrix.permanent_succ_row_zero`: row-`0` expansion for `Matrix.permanent`.
- `Matrix.exists_vecMulVec_add_vecMulVec_of_rank_le_two`: explicit two-term outer-product decomposition `M = vecMulVec u v + vecMulVec w x` for any matrix of rank at most `2` over a field.
- `Matrix.det_cauchyNegTwo_eq_det_mul_permanent`: Borchardt's identity over any field.
- `Matrix.det_entrywiseNegTwo_eq_det_mul_permanent_of_rank_le_two`: the Carlitz–Levine theorem over any infinite field.
- Concrete `Fin 2` and `Fin 3` witnesses, plus rank-`3` and zero-entry sharpness counterexamples.

**Literature-linked results**

- *theorem, exact match* — Borchardt's identity det[(a_i + b_j)^{-2}] = det[(a_i + b_j)^{-1}] per[(a_i + b_j)^{-1}], the Carlitz–Levine generalization to rank-≤ 2 matrices, and rank-3 counterexample. (5 declarations; Carlitz & Levine 1960; Minc 1984)

**Sources**: [Minc 1984](https://doi.org/10.1017/cbo9781107340688), *Permanents*; [Brualdi & Ryser 1991](https://doi.org/10.1017/cbo9781107325708), *Combinatorial Matrix Theory*; [Carlitz & Levine 1960](https://doi.org/10.2307/2309180), *An Identity of Cayley*


### Glynn's Formula for the Matrix Permanent, Generic Matrix Polynomials, and Fischer Polarization

`PaperLib.LinearAlgebra.Permanent.Glynn` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Permanent/Glynn.lean) · 21 public theorems · 3 definitions · 538 lines

This module develops Glynn's formula for `Matrix.permanent` over arbitrary commutative rings (in $2^{n-1}$-cleared form) and fields of characteristic not two, together with the generic determinant and permanent polynomials `Matrix.detPoly` and `Matrix.permPoly` in `MvPolynomial (Fin n × Fin n) R` and Fischer's polarization identity.

**Main declarations**

- `Matrix.glynnIndexSet`, `Matrix.glynnIndexSet_def`, `Matrix.mem_glynnIndexSet_iff`, `Matrix.card_glynnIndexSet`: the Glynn sign-vector index set $\mathcal{I}_n = \{\delta \in \{\pm 1\}^n \mid \delta_0 = 1\}$ and its cardinality $2^{n-1}$.
- `Matrix.sum_glynnIndexSet_prod_eq`: characteristic-free character-sum orthogonality over `Matrix.glynnIndexSet n` for any `f : Fin n → Fin n`.
- `Matrix.two_pow_mul_permanent_eq_glynn`: $2^{n-1}$-cleared Glynn's formula for `Matrix.permanent` over any commutative ring.
- `Matrix.permanent_eq_glynn`, `Matrix.permanent_hadamard_eq_glynn`: Glynn's formula for `Matrix.permanent` and its entrywise (Hadamard) product specialization over a field with `2 ≠ 0`.
- `Matrix.detPoly`, `Matrix.permPoly`, `Matrix.detPoly_def`, `Matrix.permPoly_def`, `Matrix.detPoly_eq_sum_perm`, `Matrix.permPoly_eq_sum_perm`, `Matrix.isHomogeneous_detPoly`, `Matrix.isHomogeneous_permPoly`, `Matrix.eval_detPoly`, `Matrix.eval_permPoly`: generic determinant and permanent polynomials and their expansion, homogeneity, and evaluation API.
- `Matrix.two_pow_mul_permPoly_eq_glynn`, `Matrix.permPoly_eq_glynn`: Glynn's formula for the generic permanent polynomial `Matrix.permPoly`.
- `Matrix.sum_glynnIndexSet_pow_eq`: Fischer's polarization identity over any commutative ring.
- `Matrix.glynn_fin_two_rat_witness`, `Matrix.not_mem_glynnIndexSet_fin_two_neg_one`, `Matrix.permanent_fin_two_zmod_two_sharpness`: non-vacuity and characteristic-two sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Glynn's permanent formula per(A) = 2^{1-n} ∑_{δ ∈ {±1}^n, δ_0=1} (∏ δ_i) ∏_j (∑_i δ_i A_{ij}) for matrices and generic permanent polynomials. (6 declarations; Glynn 2010; Barvinok 2016)

**Sources**: [Barvinok 2016](https://doi.org/10.1007/978-3-319-51829-9), *Combinatorics and Complexity of Partition Functions*; [Minc 1984](https://doi.org/10.1017/cbo9781107340688), *Permanents*; [Glynn 2010](https://doi.org/10.1016/j.ejc.2010.01.010), *The permanent of a square matrix*


### Matrix Hafnians

`PaperLib.LinearAlgebra.Permanent.Hafnian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Permanent/Hafnian.lean) · 47 public theorems · 3 definitions · 625 lines

This file defines the pair set `Matrix.matchingPairs` of a perfect matching, the unordered pair weight `Matrix.hafnianPairWeight`, and the matrix hafnian `Matrix.hafnian` over arbitrary commutative semirings using standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Matrix.matchingPairs`: the `Finset (Sym2 α)` of unordered pairs `{a, ν a}` of a perfect matching `ν : TauCeti.PerfectMatching α`.
- `Matrix.hafnianPairWeight`: the entry of `W : Matrix α α R` evaluated at an unordered pair `e : Sym2 α` via `Quot.out e`.
- `Matrix.hafnian`: the hafnian of `W : Matrix α α R`, defined as the sum over all perfect matchings of `α` of the product of `Matrix.hafnianPairWeight W` over `Matrix.matchingPairs ν`.

**Main results**

- `Matrix.matchingPairs_def`, `Matrix.mem_matchingPairs_iff`, `Matrix.card_matchingPairs`, `Matrix.not_isDiag_of_mem_matchingPairs`.
- `Matrix.hafnianPairWeight_def`, `Matrix.hafnianPairWeight_symm_apply`, `Matrix.hafnianPairWeight_smul`, `Matrix.hafnianPairWeight_nonneg`, `Matrix.hafnianPairWeight_le_hafnianPairWeight`, `Matrix.hafnianPairWeight_map`.
- `Matrix.hafnian_def`, `Matrix.hafnian_eq_sum_of_isSymm`, `Matrix.hafnian_isEmpty`, `Matrix.hafnian_of_odd_card`, `Matrix.hafnian_fin_two`, `Matrix.hafnian_smul`, `Matrix.hafnian_transpose`, `Matrix.hafnian_nonneg`, `Matrix.hafnian_mono`, `Matrix.hafnian_submatrix_equiv`, `Matrix.hafnian_reindex`, `Matrix.hafnian_congr`, `Matrix.hafnian_hadamard_transpose`, `Matrix.hafnian_eq_sum_fiber`, `Matrix.hafnian_allOnes_eq_doubleFactorial`, `Matrix.hafnian_fin_four`.

**Literature-linked results**

- *theorem, exact match* — Transpose and permutation invariance, monotonicity, Hadamard-transpose relation, and haf(J_{2k}) = (2k − 1)!!. (6 declarations; Barvinok 2016; Björklund, Gupt & Quesada 2019)

**Sources**: [Barvinok 2016](https://doi.org/10.1007/978-3-319-51829-9), *Combinatorics and Complexity of Partition Functions*; [Minc 1984](https://doi.org/10.1017/cbo9781107340688), *Permanents*; [Björklund, Gupt & Quesada 2019](https://doi.org/10.1145/3325111), *A faster hafnian formula for complex matrices and its benchmarking on a supercomputer*


### Indecomposable Matrices, Tie Points, and Permanental Minors

`PaperLib.LinearAlgebra.Permanent.Indecomposable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Permanent/Indecomposable.lean) · 45 public theorems · 11 definitions · 808 lines

This module develops partly decomposable, fully indecomposable, and nearly decomposable square matrices, Hartfiel's characterization of full indecomposability via bipartite connectivity and total support, single-entry erasure and augmentation-erasure tie points, zero-pattern faces of the Birkhoff polytope, row-indexed permanent formulas and `(n + 1) × (n + 1)` permanental minors, and sharpness and non-vacuity witnesses.

**Main declarations**

- `Matrix.IsPartlyDecomposable`, `Matrix.isPartlyDecomposable_def`, `Matrix.isPartlyDecomposable_fin_iff`, `Matrix.isPartlyDecomposable_congr`, `Matrix.isPartlyDecomposable_transpose_iff`, `Matrix.isPartlyDecomposable_reindex_iff`: partly decomposable square matrices and invariance under zero-pattern equivalence, transposition, and simultaneous reindexing.
- `Matrix.IsFullyIndecomposable`, `Matrix.isFullyIndecomposable_def`, `Matrix.not_isFullyIndecomposable_iff`, `Matrix.isFullyIndecomposable_congr`, `Matrix.isFullyIndecomposable_transpose_iff`, `Matrix.isFullyIndecomposable_reindex_iff`: fully indecomposable square matrices.
- `Matrix.eraseEntry`, `Matrix.eraseEntry_def`, `Matrix.eraseEntry_apply`, `Matrix.eraseEntry_apply_self`, `Matrix.eraseEntry_apply_of_ne`, `Matrix.IsNearlyDecomposable`, `Matrix.isNearlyDecomposable_def`, `Matrix.isNearlyDecomposable_iff_of_nonneg`, `Matrix.isNearlyDecomposable_congr`: single-entry erasure and nearly decomposable square matrices.
- `Matrix.isFullyIndecomposable_iff_connected_and_hasTotalSupport`, `Matrix.isPartlyDecomposable_of_not_hasTotalSupport`, `Matrix.hasTotalSupport_of_finset_perm`, `Matrix.not_hasTotalSupport_eraseEntry_of_witness`: Hartfiel's characterization of full indecomposability via `Matrix.supportGraph` connectivity and `Matrix.HasTotalSupport`, together with finite-permutation total-support criteria and forced-edge erasure obstructions.
- `Matrix.augmentEraseEntry`, `Matrix.augmentEraseEntry_def`, `Matrix.augmentEraseEntry_apply`, `Matrix.entrySupport_augmentEraseEntry`, `Matrix.IsTiePoint`, `Matrix.isTiePoint_def`, `Matrix.isTiePoint_iff_of_nonneg`, `Matrix.not_isTiePoint_iff`, `Matrix.isTiePoint_congr`: augmentation-erasure matrices and Hartfiel tie points.
- `Matrix.doublyStochasticFace`, `Matrix.doublyStochasticFace_def`, `Matrix.mem_doublyStochasticFace_iff`, `Matrix.convex_doublyStochasticFace`, `Matrix.two_le_card_of_mem_doublyStochasticFace`, `Matrix.zeroComplement`, `Matrix.zeroComplement_def`, `Matrix.mem_zeroComplement_iff`, `Matrix.zeroComplement_eq_compl_entrySupport`, `Matrix.submatrixSuccAbove`, `Matrix.submatrixSuccAbove_def`, `Matrix.submatrixSuccAbove_apply`, `Matrix.permanent_eq_sum_prod_row`, `Matrix.permanent_eq_sum_of_support_subset`, `Matrix.permanent_updateRow_single_one`, `Matrix.permanent_succ_row`: zero-pattern faces of `doublyStochastic`, zero complements, `(n + 1) × (n + 1)` row-column deletion submatrices, row-indexed permanent formulas, and Laplace-type permanental expansion.
- `Matrix.fin1_zero_isFullyIndecomposable_and_not_hasTotalSupport`, `Matrix.fin2AllOnes`, `Matrix.isNearlyDecomposable_fin2AllOnes`, `Matrix.fin3BidiagCycle`, `Matrix.isNearlyDecomposable_fin3BidiagCycle`, `Matrix.isTiePoint_fin3BidiagCycle_zero_two`: `Fin 1` sharpness witness for `2 ≤ Fintype.card ι` and `Fin 2` / `Fin 3` nearly decomposable and tie-point witnesses.

**Literature-linked results**

- *theorem, close match* — Convexity of zero-pattern faces of the Birkhoff polytope, support-restricted permanent expansion, and canonical nearly decomposable examples. (5 declarations; Minc 1984; Brualdi & Ryser 1991; Hartfiel 1970)

**Sources**: [Minc 1984](https://doi.org/10.1017/cbo9781107340688), *Permanents*; [Brualdi & Ryser 1991](https://doi.org/10.1017/cbo9781107325708), *Combinatorial Matrix Theory*; [Hartfiel 1970](https://doi.org/10.1090/s0002-9939-1970-0252415-3), *A Simplified Form for Nearly Reducible and Nearly Decomposable Matrices*


### Kronecker Product Permanent Inequalities

`PaperLib.LinearAlgebra.Permanent.KroneckerBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Permanent/KroneckerBounds.lean) · 16 public theorems · 2 definitions · 521 lines

This module establishes Brualdi's two-sided permanent bounds for Kronecker products of matrices with nonnegative entries over a linearly strict-ordered commutative semiring `R`: $$ \mathrm{per}(A)^{n_2}\, \mathrm{per}(B)^{n_1} \le \mathrm{per}(A \otimes B) \le (n_1 n_2)!\, \mathrm{per}(A)^{n_2}\, \mathrm{per}(B)^{n_1}, $$ following R. A. Brualdi, *Permanent of the direct product of matrices*, Pacific J. Math. **16** (1966), 471–482.

**Main declarations**

- `Matrix.exists_permMatrix_sum_eq_of_sum_eq`: Hall–König decomposition of an `n × n` matrix over `ℕ` with constant row and column sums `m` into a sum of `m` permutation matrices.
- `Matrix.kroneckerWreathPerm`, `Matrix.kroneckerWreathPerm_def`, `Matrix.kroneckerWreathPerm_apply`, `Matrix.kroneckerWreathPerm_symm_apply`, `Matrix.kroneckerWreathPerm_injective`, `Matrix.prod_kronecker_kroneckerWreathPerm`: wreath permutation embedding on `Fin n₁ × Fin n₂` and its product-splitting identity.
- `Matrix.pow_permanent_mul_pow_permanent_le_permanent_kronecker`: Brualdi's lower bound `A.permanent ^ n₂ * B.permanent ^ n₁ ≤ (A ⊗ₖ B).permanent`.
- `Matrix.permanent_kronecker_le_factorial_mul`: factorial upper bound `(A ⊗ₖ B).permanent ≤ ((n₁ * n₂).factorial : R) * (A.permanent ^ n₂ * B.permanent ^ n₁)`.
- `Matrix.exists_const_ge_one_permanent_kronecker_between`: bundled two-sided comparison with a constant `K ≥ 1`.
- `Matrix.permanent_reindex`, `Matrix.permanent_kronecker_comm`, `Matrix.permanent_kronecker_fin_one_left`, `Matrix.permanent_kronecker_fin_one_right`, `Matrix.permanent_allOnes`, `Matrix.permanent_kronecker_allOnes`, `Matrix.permanent_kronecker_all_ones_fin_two`: reindexing invariance, equality cases for `n₁ = 1` or `n₂ = 1`, all-ones formulas, and strict `2 × 2` inequality witness.

**Literature-linked results**

- *theorem, exact match* — Brualdi's lower bound per(A)^{n₂} per(B)^{n₁} ≤ per(A ⊗ B), factorial upper bound, and commutativity of Kronecker-product permanents. (4 declarations; Brualdi 1966; Minc 1984)

**Sources**: [Minc 1984](https://doi.org/10.1017/cbo9781107340688), *Permanents*; [Brualdi & Ryser 1991](https://doi.org/10.1017/cbo9781107325708), *Combinatorial Matrix Theory*; [Brualdi 1966](https://doi.org/10.2140/pjm.1966.16.471), *Permanent of the direct product of matrices*


### Laplace Expansion and Low-Dimensional Permanent Identities

`PaperLib.LinearAlgebra.Permanent.Laplace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Permanent/Laplace.lean) · 25 public theorems · 4 definitions · 478 lines

This module develops row and column Laplace expansion formulas for `Matrix.permanent` over an arbitrary commutative semiring, row- and column-linearity (`updateRow` / `updateCol`) identities for the permanent, the `2 × 2` permanent formula, and the `3 × 3` symmetric zero-diagonal determinant and rank criterion together with non-vacuity and characteristic-two sharpness witnesses.

**Main declarations**

- `Matrix.permanent_fin_succ_row_zero`, `Matrix.permanent_succ_row`, `Matrix.permanent_succ_row_last`: row Laplace expansion for `Matrix.permanent` along row `0`, an arbitrary row `i`, and row `Fin.last n`.
- `Matrix.permanent_succ_column_zero`, `Matrix.permanent_succ_column_laplace`, `Matrix.permanent_succ_column_last`: column Laplace expansion for `Matrix.permanent` along column `0`, an arbitrary column `j`, and column `Fin.last n`.
- `Matrix.permanent_updateRow_add`, `Matrix.permanent_updateCol_add`, `Matrix.permanent_updateRow_zero`, `Matrix.permanent_updateCol_zero`, `Matrix.permanent_updateRow_eq_sum_single`, `Matrix.permanent_updateCol_eq_sum_single`, `Matrix.permanent_updateRow_single_eq_sum_filter`, `Matrix.permanent_eq_sum_erase_row`, `Matrix.permanent_eq_sum_erase_col`: additivity, zero annihilation, and `Pi.single` / `Finset.univ.erase` Laplace expansion of `Matrix.permanent` over arbitrary finite index types.
- `Matrix.permanent_updateRow_single`, `Matrix.permanent_updateRow_fin_succ`, `Matrix.permanent_updateCol_single`, `Matrix.permanent_updateCol_fin_succ`: single-entry and `Fin (n + 1)` row/column-replacement formulas for `Matrix.permanent`.
- `Matrix.permanent_fin_two`: explicit `2 × 2` permanent formula `A 0 0 * A 1 1 + A 0 1 * A 1 0`.
- `Matrix.det_fin_three_of_isSymm_diag_zero`, `Matrix.det_ne_zero_of_isSymm_diag_zero_fin_three`, `Matrix.rank_eq_three_of_isSymm_diag_zero_fin_three`: determinant formula `2 * B 0 1 * B 0 2 * B 1 2` and nonvanishing / full-rank `3` criterion for `3 × 3` symmetric zero-diagonal matrices when `(2 : K) ≠ 0` and off-diagonal entries are nonzero.
- `Matrix.zmod_three_symm_diag_zero_rank_three`, `Matrix.zmod_two_symm_diag_zero_det_zero_rank_lt_three`: non-vacuity witness over `ZMod 3` and characteristic-two sharpness witness over `ZMod 2`.

**Literature-linked results**

- *theorem, exact match* — Row/column Laplace expansion and multilinearity of the matrix permanent over arbitrary commutative semirings. (5 declarations; Minc 1984; Brualdi & Ryser 1991)

**Sources**: [Minc 1984](https://doi.org/10.1017/cbo9781107340688), *Permanents*; [Brualdi & Ryser 1991](https://doi.org/10.1017/cbo9781107325708), *Combinatorial Matrix Theory*


### Structural Theory of `Hypermatrix.permanent`: Laplace Expansion, Slice Linearity, and Minors

`PaperLib.LinearAlgebra.Permanent.Multidimensional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Permanent/Multidimensional.lean) · 50 public theorems · 6 definitions · 857 lines

This module extends the canonical multidimensional permanent `Hypermatrix.permanent` (`PaperLib.LinearAlgebra.Permanent.Polystochastic`) on `Hypermatrix d (Fin n) R` with:

- full-permutation clearing identity (`Hypermatrix.sum_perm_prod_eq_factorial_mul_permanent`) for `0 < d`, low-order/all-ones/constant evaluations, functoriality (`Hypermatrix.permanent_map`), entrywise monotonicity (`Hypermatrix.permanent_mono`), and single-axis coordinate-permutation invariance (`Hypermatrix.permanent_comp_update_perm`);
- the slice-agreement predicate `Hypermatrix.AgreeOffSlice` and slice multilinearity of `Hypermatrix.permanent` (`Hypermatrix.permanent_eq_zero_of_slice_zero`, `Hypermatrix.permanent_slice_smul`, `Hypermatrix.permanent_slice_add`, `Hypermatrix.permanent_sub_of_agreeOffSlice`);
- order-`d` minor hypermatrices `Hypermatrix.tensorMinor` of side `m` and generalized Laplace expansion along axis `0` and arbitrary axes `k₀ : Fin d` (`Hypermatrix.permanent_eq_sum_tensorMinor_at`, `Hypermatrix.permanent_succ_eq_sum_cons_tensorMinor`, `Hypermatrix.permanent_eq_sum_tensorMinor_axis`);
- single-slice minor replacement up to an axis permutation (`Hypermatrix.OneSliceStep`, `Hypermatrix.exists_axisPerm_agreeOffSlice_tensorMinor`) and explicit minor-replacement chains of length at most `d - 1` (`Hypermatrix.exists_chain_tensorMinor`, `Hypermatrix.exists_chain_tensorMinor_of_eq`);
- non-vacuity and sharpness witnesses, including `d = 0, n = 2` where `diagonals 0 2 = ∅`.

**Main declarations**

- `Hypermatrix.sum_perm_prod_eq_factorial_mul_permanent`, `Hypermatrix.permanent_fin_zero`, `Hypermatrix.permanent_fin_one`, `Hypermatrix.permanent_subsingleton`, `Hypermatrix.permanent_zero_succ`, `Hypermatrix.permanent_zero`, `Hypermatrix.permanent_const_one`, `Hypermatrix.permanent_allOnesTensor`, `Hypermatrix.permanent_const`, `Hypermatrix.permanent_const_mul`, `Hypermatrix.permanent_map`, `Hypermatrix.permanent_mono`, `Hypermatrix.permanent_fin_two`, `Hypermatrix.permanent_comp_update_perm`, `Hypermatrix.permanent_dim_zero_of_two_le`.
- `Hypermatrix.AgreeOffSlice`, `Hypermatrix.agreeOffSlice_def`, `Hypermatrix.agreeOffSlice_iff`, `Hypermatrix.AgreeOffSlice.refl`, `Hypermatrix.AgreeOffSlice.symm`, `Hypermatrix.AgreeOffSlice.trans`, `Hypermatrix.AgreeOffSlice.comp_axisPerm`, `Hypermatrix.AgreeOffSlice.comp_perm`, `Hypermatrix.permanent_eq_zero_of_slice_zero`, `Hypermatrix.permanent_slice_smul`, `Hypermatrix.permanent_slice_add`, `Hypermatrix.permanent_sub_of_agreeOffSlice`.
- `Hypermatrix.tensorMinor`, `Hypermatrix.tensorMinor_def`, `Hypermatrix.tensorMinor_apply`, `Hypermatrix.tensorMinor_smul`, `Hypermatrix.tensorMinor_add`, `Hypermatrix.tensorMinor_comp_perm`, `Hypermatrix.permanent_eq_sum_tensorMinor_at`, `Hypermatrix.permanent_eq_sum_tensorMinor_zero`, `Hypermatrix.permanent_succ_eq_sum_cons_tensorMinor`, `Hypermatrix.permanent_succ_eq_sum_cons_zero_tensorMinor`, `Hypermatrix.permanent_eq_sum_tensorMinor_axis`.
- `Hypermatrix.exists_axisPerm_agreeOffSlice_tensorMinor`, `Hypermatrix.exists_axisPerm_agreeOffSlice_tensorMinor_of_pos`, `Hypermatrix.OneSliceStep`, `Hypermatrix.oneSliceStep_def`, `Hypermatrix.oneSliceStep_iff`, `Hypermatrix.OneSliceStep.refl`, `Hypermatrix.OneSliceStep.symm`, `Hypermatrix.oneSliceStep_tensorMinor_update`, `Hypermatrix.exists_chain_tensorMinor`, `Hypermatrix.exists_chain_tensorMinor_of_eq`.
- `Hypermatrix.permanent_fin_two_rat_witness`, `Hypermatrix.permanent_fin_three_two_rat_witness`, `Hypermatrix.permanent_fin_zero_zero_sharpness`, `Hypermatrix.permanent_dim_zero_two_sharpness`, `Hypermatrix.minor_slice_chain_witness`.

**Literature-linked results**

- *theorem, exact match* — Laplace expansion of the multidimensional permanent along any axis into tensor minors. (3 declarations; Taranenko 2016; Taranenko 2014)

**Sources**: [Minc 1984](https://doi.org/10.1017/cbo9781107340688), *Permanents*; [Brualdi & Ryser 1991](https://doi.org/10.1017/cbo9781107325708), *Combinatorial Matrix Theory*; [Taranenko 2016](https://doi.org/10.1134/s1990478916040141), *Permanents of multidimensional matrices: Properties and applications*; [Taranenko 2014](https://doi.org/10.1002/jcd.21413), *Multidimensional Permanents and an Upper Bound on the Number of Transversals in Latin Squares*


### Multidimensional Permanents, `k`-Stochastic Hypermatrices, and the Polystochastic Conjecture

`PaperLib.LinearAlgebra.Permanent.Polystochastic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Permanent/Polystochastic.lean) · 33 public theorems · 10 definitions · 832 lines

Foundational theory for permanents of order-`d` cubical hypermatrices, `k`-planes, `k`-stochastic and polystochastic hypermatrices, and the Polystochastic Permanent Conjecture following A. A. Taranenko (*Permanents of multidimensional matrices: properties and applications*, Diskretn. Anal. Issled. Oper. **23** (2016), no. 4, 35–101; transl. J. Appl. Ind. Math. **10** (2016), 567–604), H. J. Ryser (1967), and I. M. Wanless (2011).

**Main declarations**

- `Hypermatrix.IsDiagonal`, `Hypermatrix.diagonals`, `Hypermatrix.permanent`: diagonals of an order-`d`, size-`n` hypermatrix and the multidimensional permanent over a commutative semiring.
- `Hypermatrix.permanent_nonneg`, `Hypermatrix.permanent_smul`, `Hypermatrix.permanent_eq_of_perm_coords`, `Hypermatrix.permanent_eq_of_perm_hyperplanes`, `Hypermatrix.permanent_succ_eq_sum_perm`, `Hypermatrix.permanent_two_eq_matrix_permanent`, `Hypermatrix.permanent_one_eq_prod`, `Hypermatrix.permanent_order_one`: nonnegativity, scaling, coordinate and hyperplane permutation invariances, and reductions to permutations, matrices, one-dimensional products, and order-`1` hypermatrices.
- `Hypermatrix.planeFinset`, `Hypermatrix.card_planeFinset`: `k`-planes formed by fixing `d - k` coordinates of a multi-index.
- `Hypermatrix.IsKStochastic`, `Hypermatrix.IsPolystochastic`, `Hypermatrix.isPolystochastic_two_iff_mem_doublyStochastic`, `Hypermatrix.IsKStochastic.sum_planeFinset`, `Hypermatrix.IsKStochastic.smul_inv_card`, `Hypermatrix.isKStochastic_zero_allOnesTensor`, `Hypermatrix.isPolystochastic_uniform`: `k`-stochastic and polystochastic hypermatrices, identification with doubly stochastic matrices for `d = 2`, plane-sum scaling, and uniform witnesses.
- `Hypermatrix.PolystochasticPermanentConjecture`, `Hypermatrix.permanent_pos_of_isPolystochastic_one_iff`, `Hypermatrix.permanent_pos_of_isPolystochastic_one_of_pos`, `Hypermatrix.exists_isPolystochastic_one_permanent_eq_zero`, `Hypermatrix.permanent_pos_of_isPolystochastic_two`, `Hypermatrix.permanent_pos_of_isPolystochastic_order_one`, `Hypermatrix.exists_isPolystochastic_permanent_eq_zero_fin_three_two`: the Polystochastic Permanent Conjecture (`2 ≤ d`), complete `d = 1` characterization and counterexamples, positivity for `d = 2` via Hall's Marriage Theorem, positivity for `n = 1`, and the `d = 3`, `n = 2` parity zero-permanent sharpness witness.

**Literature-linked results**

- *theorem, exact match* — Identification of order-2 polystochastic matrices with doubly stochastic matrices, permanent positivity in order 2, and order-3 n=2 zero-permanent witness. (3 declarations; Taranenko 2016; Brualdi & Ryser 1991)

**Sources**: [Brualdi & Ryser 1991](https://doi.org/10.1017/cbo9781107325708), *Combinatorial Matrix Theory*; [Minc 1984](https://doi.org/10.1017/cbo9781107340688), *Permanents*; [Taranenko 2016](https://doi.org/10.1134/s1990478916040141), *Permanents of multidimensional matrices: Properties and applications*; [Taranenko 2014](https://doi.org/10.1002/jcd.21413), *Multidimensional Permanents and an Upper Bound on the Number of Transversals in Latin Squares*


### The $q$-Permanent of a Square Matrix and Inversion Length

`PaperLib.LinearAlgebra.Permanent.QPermanent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Permanent/QPermanent.lean) · 26 public theorems · 2 definitions · 784 lines

This module defines the permutation inversion length `Equiv.Perm.invLength` and the $q$-permanent `Matrix.qPermanent` of a square matrix over a commutative semiring, generalizing both the matrix permanent ($q = 1$) and the determinant ($q = -1$).

**Main declarations**

- `Equiv.Perm.invLength`: the number of inversions `#{p : α × α | p.1 < p.2 ∧ σ p.2 < σ p.1}` of a permutation `σ : Equiv.Perm α`.
- `Equiv.Perm.invLength_inv`, `Equiv.Perm.neg_one_pow_invLength`, `Equiv.Perm.invLength_revPerm`, `Equiv.Perm.invLength_mul_revPerm`, `Equiv.Perm.invLength_revPerm_mul`, `Equiv.Perm.invLength_conj_revPerm`: fundamental algebraic identities for inversion length.
- `Matrix.qPermanent`: the $q$-permanent $\mathrm{Per}_q(M) = \sum_{\sigma} q^{\ell(\sigma)} \prod_i M_{i, \sigma(i)}$.
- `Matrix.qPermanent_one_eq_permanent`, `Matrix.qPermanent_neg_one_eq_det`, `Matrix.qPermanent_transpose`, `Matrix.qPermanent_diagonal`, `Matrix.qPermanent_smul`, `Matrix.qPermanent_hadamard_rankOne`, `Matrix.qPermanent_mul_permMatrix_revPerm`, `Matrix.qPermanent_of_upperTriangular`, `Matrix.qPermanent_of_lowerTriangular`, `Matrix.qPermanent_fin_two`: specializations, symmetries, rank-one Hadamard scaling, and $2 \times 2$ explicit expansion.
- `Matrix.IsLowerHessenberg.invLength_eq_card_superdiag`, `Matrix.IsLowerHessenberg.qPermanent_eq_sum`: combinatorial inversion count and reduced sum formula for lower Hessenberg matrices.
- `Matrix.qPermanent_fin_two_witness`, `Matrix.qPermanent_fin_three_witness`, `Matrix.qPermanent_ne_permanent_sharpness`: non-vacuity evaluations and parameter sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Transpose invariance, triangular product formula, specialization qPermanent(−1) = det, and subset-sum expansion for lower-Hessenberg matrices. (5 declarations; Minc 1984)

**Sources**: [Minc 1984](https://doi.org/10.1017/cbo9781107340688), *Permanents*; [Brualdi & Ryser 1991](https://doi.org/10.1017/cbo9781107325708), *Combinatorial Matrix Theory*


### Block-Repeated Permanents, Exact Low-Rank Identities, and the Rank-Two Conjecture

`PaperLib.LinearAlgebra.Permanent.RankTwoBlock` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Permanent/RankTwoBlock.lean) · 19 public theorems · 3 definitions · 432 lines

For a square matrix $T \in M_n(R)$, the $2 \times 2$ block-repeated matrix $$ B(T) = \begin{pmatrix} T & T \\ T & T \end{pmatrix} \in M_{n \oplus n}(R) $$ is simultaneously permutation-equivalent to the Kronecker product $J_2 \otimes T$, where $J_2 \in M_2(R)$ is the $2 \times 2$ all-ones matrix. While general permanents are combinatorially intractable, permanents of matrices of rank at most two enjoy rich determinantal and algebraic structure (cf. A. W. Marcus, *A determinantal identity for the permanent of a rank 2 matrix*, Amer. Math. Monthly **129** (2022), no. 9, 865–871; R. A. Brualdi, *Permanent of the direct product of matrices*, Pacific J. Math. **16** (1966), 471–482).

**Main declarations**

- `Matrix.exists_vecMulVec_of_rank_le_one`: rank-at-most-one outer-product factorization over a field.
- `Matrix.permanent_vecMulVec`: $\mathrm{per}(u v^{\mathsf{T}}) = n! (\prod_i u_i)(\prod_j v_j)$.
- `Matrix.permanent_fromBlocks_eq_permanent_kronecker`: $\mathrm{per}(B(T)) = \mathrm{per}(J_2 \otimes T)$.
- `Matrix.two_pow_mul_permanent_sq_le_permanent_fromBlocks`: $2^n \mathrm{per}(T)^2 \le \mathrm{per}(B(T))$ for entrywise nonnegative $T$.
- `Matrix.permanent_fromBlocks_vecMulVec`, `Matrix.permanent_fromBlocks_eq_choose_mul_sq_of_rank_le_one`: $\mathrm{per}(B(T)) = \binom{2n}{n} \mathrm{per}(T)^2$ for outer products and matrices of rank at most $1$.
- `Matrix.choose_four_two_mul_permanent_sq_sub_fromBlocks_fin_two`, `Matrix.permanent_fromBlocks_le_choose_mul_sq_fin_two`, `Matrix.permanent_fromBlocks_eq_choose_mul_sq_fin_two_iff`, `Matrix.permanent_fromBlocks_lt_choose_mul_sq_fin_two_of_det_ne_zero`: exact $2 \times 2$ identity $6\,\mathrm{per}(T)^2 - \mathrm{per}(B(T)) = 2 \det(T)^2$ and its inequality and equality consequences.
- `Matrix.RankTwoBlockPermanentConjectureAt`, `Matrix.RankTwoBlockPermanentConjecture`, `Matrix.RankTwoBlockPermanentConjecture.bound`: canonical statement and projection API of the rank-two block permanent conjecture.
- `Matrix.rankTwoBlockPermanentConjectureAt_zero`, `Matrix.rankTwoBlockPermanentConjectureAt_one`, `Matrix.rankTwoBlockPermanentConjectureAt_two`: unconditional proofs for $n = 0, 1, 2$.
- `Matrix.exists_rank_three_permanent_fromBlocks_gt`: rank-$3$ sharpness counterexample at $n = 3$.

**Literature-linked results**

- *theorem, close match* — Lower bound 2^n per(T)² ≤ per(J₂ ⊗ T), exact formula C(2n, n) per(T)² for rank-≤ 1 matrices, sharp n = 2 upper bound, and rank-3 counterexample. (4 declarations; Brualdi 1966; Minc 1984)

**Sources**: [Minc 1984](https://doi.org/10.1017/cbo9781107340688), *Permanents*; [Brualdi & Ryser 1991](https://doi.org/10.1017/cbo9781107325708), *Combinatorial Matrix Theory*; [Brualdi 1966](https://doi.org/10.2140/pjm.1966.16.471), *Permanent of the direct product of matrices*


### Glynn's Formula for Matrices with Repeated Rows and Columns

`PaperLib.LinearAlgebra.Permanent.Repeated` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Permanent/Repeated.lean) · 44 public theorems · 6 definitions · 987 lines

This module develops the generalized Glynn (Chin--Huh) permanent formula for matrices obtained by repeating rows and columns of an $m \times m$ matrix $U$ according to unordered $n$-tuples $s, t \in \mathrm{Sym}^n(\mathrm{Fin}\, m)$, in $2^n$-cleared characteristic-free form over any commutative ring and over fields of characteristic not equal to two, in Lean with standard axioms.

**Main declarations**

- `Sym.multiplicity`, `Sym.multiplicity_def`, `Sym.sum_multiplicity`, `Sym.multiplicity_ofFn`, `Sym.multiplicityFactorial_eq_prod_factorial`, `Sym.card_filter_sym_ofFn_eq`: multiplicity vector of an unordered $n$-tuple in `Sym (Fin m) n`, product formula for `Sym.multiplicityFactorial`, and multinomial fiber cardinality.
- `Matrix.repeatedSubmatrix`, `Matrix.permanent_repeatedSubmatrix_eq_of_ofFn_eq`, `Matrix.repeatedPermanent`, `Matrix.repeatedPermanent_ofFn`, `Matrix.repeatedPermanent_transpose`, `Matrix.repeatedPermanent_one`, `Matrix.pairingDual_tprodOfSym_eq_repeatedPermanent`: repeated-row/column submatrices, invariance of the permanent under unordered-tuple equivalence, the repeated permanent API, and identification with `SymmetricPower.pairingDual`.
- `Matrix.glynnBox`, `Matrix.mem_glynnBox_iff`, `Matrix.card_glynnBox`, `Matrix.glynnBoxSupportEquiv`, `Matrix.sum_glynnBox_eq_sum_support`: box index set $\prod_{i \in \mathrm{Fin}\, m} \{0, \ldots, s_i\}$, its cardinality $\prod_i (s_i + 1)$, and its support-restricted equivalence.
- `Matrix.two_pow_mul_repeatedPermanent_eq_glynn`, `Matrix.two_pow_mul_repeatedPermanent_eq_glynn_col`, `Matrix.repeatedPermanent_eq_glynn`, `Matrix.repeatedPermanent_eq_glynn_col`: characteristic-free ($2^n$-cleared) and field forms of the generalized Glynn / Chin--Huh permanent formula for all $n \in \mathbb{N}$ (including $n = 0$).
- `Matrix.repeatedPermanent_fin_two_rat_witness`, `Matrix.repeatedPermanent_fin_three_rat_witness`, `Matrix.repeatedPermanent_zero_rat_witness`, `Matrix.repeatedPermanent_fin_two_zmod_two_sharpness`: concrete `Fin 2`, `Fin 3`, and `n = 0` benchmark evaluations and characteristic-two sharpness witness.

**Literature-linked results**

- *theorem, close match* — Row and column generalized Glynn formulas reducing the permanent of an n × n matrix with m distinct rows/columns to a sum over ∏ (s_i + 1) grid points. (4 declarations; Glynn 2010; Barvinok 2016)

**Sources**: [Barvinok 2016](https://doi.org/10.1007/978-3-319-51829-9), *Combinatorics and Complexity of Partition Functions*; [Minc 1984](https://doi.org/10.1017/cbo9781107340688), *Permanents*; [Glynn 2010](https://doi.org/10.1016/j.ejc.2010.01.010), *The permanent of a square matrix*


### Determinant, Permanent, and Weighted Permanent Tensors and Glynn Tensor Rank

`PaperLib.LinearAlgebra.Permanent.Tensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Permanent/Tensor.lean) · 31 public theorems · 4 definitions · 529 lines

This module develops the canonical determinant, permanent, and weighted permanent tensors inside `⨂[R] _ : Fin n, (Fin n → R)`, their coordinate evaluation API under `PiTensorProduct.piFunEquiv`, their matrix-polynomial evaluation map `PiTensorProduct.evalMatrixPoly` into `MvPolynomial (Fin n × Fin n) R`, diagonal `GL_n` / `SL_n` equivariance and invariance of the determinant tensor, and Glynn's tensor decomposition and $2^{n-1}$ CP tensor-rank upper bound for the weighted and unweighted permanent tensors.

**Main declarations**

- `PiTensorProduct.detTensor`, `PiTensorProduct.permTensor`, `PiTensorProduct.permWeightedTensor`, `PiTensorProduct.detTensor_def`, `PiTensorProduct.permTensor_def`, `PiTensorProduct.permWeightedTensor_def`, `PiTensorProduct.permWeightedTensor_of_const_one`: canonical determinant, permanent, and matrix-weighted permanent tensors in `⨂[R] _ : Fin n, (Fin n → R)`.
- `PiTensorProduct.piFunEquiv_detTensor_apply`, `PiTensorProduct.piFunEquiv_detTensor_perm`, `PiTensorProduct.piFunEquiv_permTensor_apply`, `PiTensorProduct.piFunEquiv_permWeightedTensor_apply`, `PiTensorProduct.piFunEquiv_permWeightedTensor_perm`, `PiTensorProduct.detTensor_ne_zero`, `PiTensorProduct.permTensor_ne_zero`: coordinate evaluations under `PiTensorProduct.piFunEquiv` and nonvanishing over nontrivial rings.
- `PiTensorProduct.evalMatrixPoly`, `PiTensorProduct.evalMatrixPoly_def`, `PiTensorProduct.evalMatrixPoly_tprod`, `PiTensorProduct.isHomogeneous_evalMatrixPoly`, `PiTensorProduct.evalMatrixPoly_detTensor`, `PiTensorProduct.evalMatrixPoly_permTensor`, `PiTensorProduct.evalMatrixPoly_permWeightedTensor`: matrix-polynomial evaluation map and identification with `Matrix.detPoly`, `Matrix.permPoly`, and the weighted permanent polynomial.
- `PiTensorProduct.map_mulVecLin_detTensor`, `PiTensorProduct.map_mulVecLin_detTensor_of_det_eq_one`, `PiTensorProduct.map_sl_detTensor`: diagonal matrix equivariance and `SL_n`-invariance of `PiTensorProduct.detTensor`.
- `PiTensorProduct.two_pow_smul_permWeightedTensor_eq_glynn`, `PiTensorProduct.permWeightedTensor_eq_glynn`, `PiTensorProduct.hasTensorRankAtMost_permWeightedTensor`, `PiTensorProduct.tensorRank_permWeightedTensor_le`, `PiTensorProduct.permWeightedTensor_eq_glynn_of_isSymm`, `PiTensorProduct.two_pow_smul_permTensor_eq_glynn`, `PiTensorProduct.permTensor_eq_glynn`, `PiTensorProduct.hasTensorRankAtMost_permTensor`, `PiTensorProduct.tensorRank_permTensor_le`: Glynn's tensor decomposition and $2^{n-1}$ CP tensor-rank upper bound for weighted and unweighted permanent tensors.
- `PiTensorProduct.exists_nontrivial_detTensor_and_permTensor`, `PiTensorProduct.permWeightedTensor_transpose_sharpness`: non-vacuity and non-symmetric transpose sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — SL_n invariance of the determinant tensor and Glynn's rank-≤ 2^{n-1} explicit pure-tensor decomposition of the permanent tensor. (5 declarations; Glynn 2010; Landsberg 2012)

**Sources**: [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Barvinok 2016](https://doi.org/10.1007/978-3-319-51829-9), *Combinatorics and Complexity of Partition Functions*; [Minc 1984](https://doi.org/10.1017/cbo9781107340688), *Permanents*; [Glynn 2010](https://doi.org/10.1016/j.ejc.2010.01.010), *The permanent of a square matrix*


### Permanent Inequalities for Nonnegative and Totally Nonnegative Matrices

`PaperLib.LinearAlgebra.Permanent.TotallyNonneg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Permanent/TotallyNonneg.lean) · 34 public theorems · 6 definitions · 838 lines

This module develops permanent inequalities on entrywise nonnegative and totally nonnegative square matrices (`Matrix.IsTotallyNonneg`), proves the failure of the naive permanental Koteljanskii inequality on `IsTotallyNonneg ∩ PosSemidef`, and formulates the parity-block permanent conjecture `Matrix.ParityBlockPermanentConjecture` with unconditional proofs for $n \in \{0, 1, 2\}$.

**Main declarations**

- **Diagonal and partition permanent bounds** (Lieb, *J. Math. Mech.* **16** (1966), 127–134): `Matrix.prod_diag_le_permanent_of_nonneg`, `Matrix.IsTotallyNonneg.prod_diag_le_permanent`, `Matrix.permanent_principal_mul_compl_le_of_nonneg`, `Matrix.IsTotallyNonneg.permanent_principal_mul_compl_le`, `Matrix.prod_permanent_principal_le_permanent_of_nonneg`, `Matrix.IsTotallyNonneg.prod_permanent_principal_le_permanent`, `Matrix.prod_diag_le_prod_permanent_principal_of_nonneg`, `Matrix.IsTotallyNonneg.prod_diag_le_prod_permanent_principal`.
- **Counterexample to naive permanental Koteljanskii on `IsTotallyNonneg ∩ PosSemidef`** (Skandera and Soskin, *Electron. J. Combin.* **32**(1) (2025), Paper P1.28, DOI `10.37236/13098`): `Matrix.exists_isTotallyNonneg_posSemidef_not_koteljanskii_permanent_finThree`.
- **Contiguous-half and parity-slot index sets in `Fin (2 * n)`**: `Matrix.firstHalfIndices`, `Matrix.secondHalfIndices`, `Matrix.evenSlotIndices`, `Matrix.oddSlotIndices`, with `_def`, `mem_*`, `card_*`, and `compl_*` lemmas.
- **Parity-block permanent conjecture and small-dimension theorems** (Skandera and Soskin, *Electron. J. Combin.* **32**(1) (2025), Paper P1.28, DOI `10.37236/13098`): `Matrix.ParityBlockPermanentConjectureAt`, `Matrix.ParityBlockPermanentConjecture`, `Matrix.parityBlockPermanent_zero`, `Matrix.parityBlockPermanent_one`, `Matrix.parityBlockPermanent_two_ring`, `Matrix.parityBlockPermanent_two`, and `Matrix.exists_nonneg_not_parityBlockPermanent_two`.

**Literature-linked results**

- *theorem, close match* — Verification of the parity-block permanental inequality for sizes n = 0, 1, 2 on totally nonnegative matrices and entrywise-nonnegative counterexample. (4 declarations; Skandera & Soskin 2025; Fallat & Johnson 2011)

**Sources**: [Fallat & Johnson 2011](https://doi.org/10.23943/princeton/9780691121574.001.0001), *Totally Nonnegative Matrices*; [Minc 1984](https://doi.org/10.1017/cbo9781107340688), *Permanents*; [Skandera & Soskin 2025](https://doi.org/10.37236/13098), *Permanental Inequalities for Totally Positive Matrices*


