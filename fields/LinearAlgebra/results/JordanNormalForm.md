# Jordan Normal Form

Area `PaperLib.LinearAlgebra.JordanNormalForm` of DeepMind's PaperLib: 13 modules, 412 public theorems, 69 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 68 | Upper Jordan Blocks, Matrix Similarity, and Flattened Block-Diagonal Matrices |
| `Block` | 39 | Jordan Block Matrices, Direct Sums, Neumann Inverses, and Nilpotent Partitions |
| `Canonical` | 47 | Canonical Jordan Multisets, Conjugacy Completeness, and Orbit Rigidity |
| `CanonicalData` | 56 | Canonical Jordan Normal Form Data and Shifted-Power Rank Classification |
| `Centralizer` | 19 | Centralizer of Nilpotent Jordan Normal Forms and Turnbull--Aitken Matrices |
| `CentralizerExt` | 64 | Rectangular Jordan--Sylvester Equations and Arnold Sparse Complements |
| `Decomposition` | 22 | Jordan Normal Form Existence, Uniqueness, and Spectral Criteria |
| `Real` | 35 | Real Jordan Normal Form Blocks and Normal Matrices |
| `RealExistence` | 1 | Existence of the Real Jordan Normal Form |
| `RealUniqueness` | 9 | Uniqueness of the Real Jordan Normal Form and Complex Descent |
| `SegreBundle` | 32 | Segre Characteristics and Jordan Matrix Bundles |
| `SquareRoot` | 15 | Matrix Squares, Square Roots, and Jordan Root Classification |
| `SuperdiagonalSimilarity` | 5 | Upper-Triangular Superdiagonal Powers and Single-Block Jordan Similarity |

### Upper Jordan Blocks, Matrix Similarity, and Flattened Block-Diagonal Matrices

`PaperLib.LinearAlgebra.JordanNormalForm.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/JordanNormalForm/Basic.lean) · 68 public theorems · 7 definitions · 1,096 lines

Reusable algebraic infrastructure for Jordan normal forms over arbitrary semirings, rings, and fields:

1. **Upper Jordan blocks** `Matrix.upperJordanBlock r μ` built directly from `Matrix.scalar` (agreeing definitionally with `algebraMap R _ μ` over commutative semirings) and `TauCeti.superdiagonalShift r`: entrywise evaluation, upper triangularity, scalar shift invertibility, exact binomial power formula, and polynomial evaluation (`Polynomial.aeval`) via binomial sums, Hasse derivatives in arbitrary characteristic, and ordinary iterated derivatives in characteristic zero.
2. **Matrix similarity** `Matrix.IsSimilar A B` over arbitrary semirings: equivalence relation structure, preservation under reindexing, powers, scalar shifts, polynomial evaluation, invertibility, determinant, trace, characteristic polynomial, linear-equivalence conjugation of `Matrix.mulVecLin`, kernel dimensions, and eigenvalues.
3. **Flattened block-diagonal matrices** `Matrix.sigmaBlockDiag` and `Matrix.jordanNormalMatrix` via `finSigmaFinEquiv.trans (finCongr hsum)`: block-entry and off-block-entry evaluation, ring/algebra homomorphisms preserving `0`, `1`, `+`, `-`, `•`, `*`, `^`, and `Polynomial.aeval`, upper triangularity, blockwise and permutation similarity, and the single-block (`p = 1`) identification with `Matrix.upperJordanBlock`.

**Main declarations**

- `Matrix.upperJordanBlock`, `Matrix.upperJordanBlock_def`, `Matrix.upperJordanBlock_apply`, `Matrix.upperJordanBlock_isUpperTriangular`, `Matrix.upperJordanBlock_sub_algebraMap`, `Matrix.isUnit_upperJordanBlock_sub_of_ne`, `Matrix.upperJordanBlock_pow_apply`.
- `Matrix.aeval_upperJordanBlock_isUpperTriangular`, `Matrix.aeval_upperJordanBlock_apply_of_gt`, `Matrix.aeval_upperJordanBlock_apply_le`, `Matrix.aeval_upperJordanBlock_apply_hasseDeriv`, `Matrix.aeval_upperJordanBlock_diag`, `Matrix.aeval_upperJordanBlock_superdiag`, `Matrix.aeval_upperJordanBlock_charZero_apply`.
- `Matrix.IsSimilar`, `Matrix.isSimilar_def`, `Matrix.isSimilar_iff`, `Matrix.IsSimilar.refl`, `Matrix.IsSimilar.symm`, `Matrix.IsSimilar.trans`, `Matrix.IsSimilar.add_algebraMap`, `Matrix.IsSimilar.sub_algebraMap`, `Matrix.IsSimilar.pow`, `Matrix.IsSimilar.aeval`, `Matrix.IsSimilar.mem_range_aeval_iff`, `Matrix.IsSimilar.det_eq`, `Matrix.IsSimilar.trace_eq`, `Matrix.IsSimilar.charpoly_eq`, `Matrix.IsSimilar.isUnit_iff`, `Matrix.IsSimilar.linearEquiv_conj`, `Matrix.IsSimilar.finrank_ker_eq`, `Matrix.IsSimilar.finrank_ker_sub_pow_eq`, `Matrix.IsSimilar.hasEigenvalue_iff`.
- `Matrix.sigmaBlockDiag`, `Matrix.sigmaBlockDiag_def`, `Matrix.sigmaBlockDiag_apply`, `Matrix.sigmaBlockDiag_apply_same`, `Matrix.sigmaBlockDiag_apply_ne`, `Matrix.sigmaBlockDiag_zero`, `Matrix.sigmaBlockDiag_one`, `Matrix.sigmaBlockDiag_add`, `Matrix.sigmaBlockDiag_neg`, `Matrix.sigmaBlockDiag_sub`, `Matrix.sigmaBlockDiag_smul`, `Matrix.sigmaBlockDiag_mul`, `Matrix.sigmaBlockDiag_pow`, `Matrix.aeval_sigmaBlockDiag`, `Matrix.isUpperTriangular_sigmaBlockDiag`, `Matrix.isSimilar_sigmaBlockDiag`, `Matrix.isSimilar_sigmaBlockDiag_equiv`, `Matrix.sigmaBlockDiag_fin_one`.
- `Matrix.jordanNormalMatrix`, `Matrix.jordanNormalMatrix_def`, `Matrix.jordanNormalMatrix_apply`, `Matrix.jordanNormalMatrix_apply_same`, `Matrix.jordanNormalMatrix_apply_ne`, `Matrix.isUpperTriangular_jordanNormalMatrix`, `Matrix.isSimilar_jordanNormalMatrix_equiv`, `Matrix.jordanNormalMatrix_fin_one`, `Matrix.isSimilar_jordanNormalMatrix_fin_one`.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Roman 2007](https://doi.org/10.1007/978-0-387-72831-5), *Advanced Linear Algebra*; [Axler 2024](https://doi.org/10.1007/978-3-031-41026-0), *Linear Algebra Done Right*


### Jordan Block Matrices, Direct Sums, Neumann Inverses, and Nilpotent Partitions

`PaperLib.LinearAlgebra.JordanNormalForm.Block` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/JordanNormalForm/Block.lean) · 39 public theorems · 3 definitions · 892 lines

This module builds the reusable matrix-level foundation for Jordan normal form on top of `TauCeti.superdiagonalShift`, `PaperLib.Matrix.superdiagonalShiftInv`, `Matrix.blockDiagonal'`, and `Module.End.jordanPartition`:

1. **Single upper-triangular Jordan blocks**: `Matrix.jordanFormBlock μ m := μ • 1 + TauCeti.superdiagonalShift m` over any semiring `R`, with entrywise formulas, special values at `0`, `1`, and small sizes, entrywise `Matrix.map` / `star` / `antitranspose` laws, upper triangularity, determinant `μ ^ m`, and characteristic polynomial `(X - C μ) ^ m`.
2. **Invertibility, truncated Neumann inverse, and minimal polynomial**: ring-theoretic invertibility criteria (`isUnit_jordanFormBlock_of_isUnit`, `isUnit_jordanFormBlock_iff`), multiplicative shift factorization `μ • (1 + μ⁻¹ • TauCeti.superdiagonalShift m)`, explicit Neumann-series inverse `μ⁻¹ • PaperLib.Matrix.superdiagonalShiftInv m μ⁻¹`, and `minpoly K (jordanFormBlock μ m) = (X - C μ) ^ m` for `0 < m`.
3. **Nilpotent Jordan partitions**: exact kernel dimensions `min k m` and single-part Jordan partitions for both `toLin' (jordanFormBlock μ m - μ • 1)` and `toLin' ((jordanFormBlock μ m)⁻¹ - μ⁻¹ • 1)` (`μ ≠ 0`).
4. **Block-diagonal Jordan direct sums**: concatenation index equivalence `Matrix.jordanListEquiv` and `Matrix.jordanBlockDirectSum blocks`, with entrywise map preservation, singleton specialization, determinant, characteristic polynomial, invertibility criterion, and explicit blockwise Neumann inverse.
5. **Rational witnesses**: explicit `3 × 3` witness for `jordanFormBlock (2 : ℚ) 3` and minimal polynomial separation between `jordanBlockDirectSum [(2, 2), (2, 1)]` and `jordanBlockDirectSum [(2, 3)]`.

**Main declarations**

- `Matrix.jordanFormBlock`, `Matrix.jordanFormBlock_def`, `Matrix.jordanFormBlock_apply`, `Matrix.jordanFormBlock_zero`, `Matrix.jordanFormBlock_one`, `Matrix.jordanFormBlock_sub_smul`, `Matrix.isNilpotent_jordanFormBlock_sub_smul`, `Matrix.jordanFormBlock_map`, `Matrix.jordanFormBlock_map_star`, `Matrix.blockTriangular_jordanFormBlock`, `Matrix.det_jordanFormBlock`, `Matrix.charpoly_jordanFormBlock`.
- `Matrix.isUnit_jordanFormBlock_of_isUnit`, `Matrix.isUnit_jordanFormBlock_iff`, `Matrix.jordanFormBlock_eq_smul_mul`, `Matrix.inv_jordanFormBlock`, `Matrix.inv_jordanFormBlock_apply`, `Matrix.minpoly_jordanFormBlock`.
- `Matrix.finrank_ker_pow_jordanFormBlock_sub_smul`, `Matrix.jordanPartition_toLin'_jordanFormBlock_sub_smul`, `Matrix.isNilpotent_inv_jordanFormBlock_sub_smul_inv`, `Matrix.finrank_ker_pow_inv_jordanFormBlock_sub_smul_inv`, `Matrix.jordanPartition_toLin'_inv_jordanFormBlock_sub_smul_inv`.
- `Matrix.jordanListEquiv`, `Matrix.jordanListEquiv_def`, `Matrix.jordanListEquiv_apply`, `Matrix.jordanBlockDirectSum`, `Matrix.jordanBlockDirectSum_def`, `Matrix.jordanBlockDirectSum_apply`, `Matrix.jordanBlockDirectSum_map`, `Matrix.jordanBlockDirectSum_map_star`, `Matrix.det_jordanBlockDirectSum`, `Matrix.charpoly_jordanBlockDirectSum`, `Matrix.isUnit_jordanBlockDirectSum_iff`, `Matrix.inv_jordanBlockDirectSum`, `Matrix.jordanBlockDirectSum_singleton`.
- `Matrix.jordanFormBlock_fin_three_rat_witness`, `Matrix.jordanBlockDirectSum_rat_minpoly_ne_witness`.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Meyer 2000](https://doi.org/10.1137/1.9780898719512), *Matrix Analysis and Applied Linear Algebra*; [Higham 2008](https://doi.org/10.1137/1.9780898717778), *Functions of Matrices: Theory and Computation*


### Canonical Jordan Multisets, Conjugacy Completeness, and Orbit Rigidity

`PaperLib.LinearAlgebra.JordanNormalForm.Canonical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/JordanNormalForm/Canonical.lean) · 47 public theorems · 3 definitions · 1,457 lines

This module develops the coordinate-free canonical Jordan normal form for split finite-dimensional linear endomorphisms and square matrices over arbitrary fields:

1. Canonical Jordan partition `Module.End.jordanPartitionAt` at each eigenvalue and canonical Jordan block multiset `Module.End.jordanBlocks`, with positivity, dimension sum, and kernel-dimension drop formulas (`count_jordanPartitionAt_succ`).
2. Conjugacy invariance and completeness for split endomorphisms (`exists_linearEquiv_conj_eq_iff_jordanBlocks_eq`).
3. Characteristic polynomial (`charpoly_eq_prod_jordanBlocks`), minimal polynomial (`rootMultiplicity_minpoly_eq_fold_max`, `minpoly_eq_prod_hasEigenvalue`, `minpoly_dvd_iff_of_iSup_maxGenEigenspace_eq_top`), and semisimplicity criteria (`isSemisimple_iff_forall_mem_jordanBlocks_eq_one`, `isSemisimple_tfae_of_iSup_maxGenEigenspace_eq_top`).
4. Block-diagonal additivity (`jordanPartitionAt_lmap`, `jordanBlocks_lmap`, `jordanPartitionAt_blockDiagonal'`, `jordanBlocks_blockDiagonal'`), Jordan block multisets of `jordanFormBlock`, `(jordanFormBlock μ m)⁻¹`, and `jordanBlockDirectSum`, Jordan basis existence, and `GL`-conjugacy (`exists_jordanBlockDirectSum_conj`, `exists_jordanBlockDirectSum_conj_of_isAlgClosed`).
5. Equality of `SL(n, K)`- and `GL(n, K)`-conjugacy orbits over algebraically closed fields (`mem_orbit_sl_iff_mem_orbit_gl`, `exists_sl_conj_eq_iff_jordanBlocks_eq`).
6. Complex conjugate-inverse Jordan block law (`jordanBlocks_toLin'_inv_star_map`).
7. Concrete `Fin 3` rational and `Fin 2` complex witnesses.

**Main declarations**

- `Module.End.jordanPartitionAt`, `Module.End.jordanPartitionAt_def`, `Module.End.jordanPartitionAt_of_not_hasEigenvalue`, `Module.End.jordanPartitionAt_pos`, `Module.End.sum_jordanPartitionAt`, `Module.End.count_jordanPartitionAt_succ`, `Module.End.jordanBlocks`, `Module.End.jordanBlocks_def`, `Module.End.count_jordanBlocks`, `Module.End.mem_jordanBlocks_iff`, `Module.End.pos_of_mem_jordanBlocks`, `Module.End.sum_snd_jordanBlocks_eq_finrank`.
- `Module.End.jordanPartitionAt_conj`, `Module.End.jordanBlocks_conj`, `Module.End.exists_linearEquiv_conj_eq_iff_jordanBlocks_eq`.
- `Module.End.hasEigenvalue_iff_exists_mem_jordanBlocks`, `Module.End.charpoly_eq_prod_jordanBlocks`, `Module.End.rootMultiplicity_minpoly_eq_fold_max`, `Module.End.minpoly_eq_prod_hasEigenvalue`, `Module.End.minpoly_dvd_iff_of_iSup_maxGenEigenspace_eq_top`, `Module.End.isSemisimple_iff_forall_mem_jordanBlocks_eq_one`, `Module.End.isSemisimple_tfae_of_iSup_maxGenEigenspace_eq_top`.
- `Module.End.jordanPartitionAt_lmap`, `Module.End.jordanBlocks_lmap`, `Matrix.jordanPartitionAt_blockDiagonal'`, `Matrix.jordanBlocks_blockDiagonal'`, `Matrix.jordanBlocks_toLin'_jordanFormBlock`, `Matrix.jordanBlocks_toLin'_inv_jordanFormBlock`, `Matrix.jordanBlocks_toLin'_jordanBlockDirectSum`, `Module.End.exists_basis_toMatrix_eq_jordanBlockDirectSum`, `Matrix.exists_jordanBlockDirectSum_conj`, `Matrix.exists_jordanBlockDirectSum_conj_of_isAlgClosed`.
- `Matrix.mem_orbit_gl_iff_jordanBlocks_eq`, `Matrix.mem_orbit_sl_iff_mem_orbit_gl`, `Matrix.mem_orbit_sl_iff_jordanBlocks_eq`, `Matrix.exists_sl_conj_eq_iff_jordanBlocks_eq`.
- `Matrix.jordanBlocks_toLin'_inv_star_map`.
- `Matrix.jordanBlocks_fin_three_rat_witness`, `Matrix.jordanBlocks_inv_star_fin_two_complex_witness`.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Roman 2007](https://doi.org/10.1007/978-0-387-72831-5), *Advanced Linear Algebra*; Bourbaki 1990, *Algebra. II. Chapters 4--7*


### Canonical Jordan Normal Form Data and Shifted-Power Rank Classification

`PaperLib.LinearAlgebra.JordanNormalForm.CanonicalData` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/JordanNormalForm/CanonicalData.lean) · 56 public theorems · 10 definitions · 1,006 lines

This module builds canonical Jordan form data (`Matrix.JordanForm`) and matrix-level similarity classification on top of `PaperLib.LinearAlgebra.JordanNormalForm.{Basic,Decomposition}`:

1. **Upper-block matrix calculus (`Matrix.upperJordanBlock`)**: `μ • 1 + N_k` bridge, low-dimensional (`1 × 1`, `2 × 2`, `3 × 3`) evaluations, trace, characteristic polynomial, shifted-power invertibility off the eigenvalue, and exact shifted-power rank formulas `((J_k(μ) - ν • 1) ^ d).rank` derived from `Matrix.finrank_ker_upperJordanBlock_sub_pow`.
2. **Canonical Jordan normal form data (`Matrix.JordanForm`)**: pairwise distinct eigenvalue tuples, positive antitone block-size profiles summing to `n`, lexicographic flattened index equivalence `JordanForm.idxEquiv : J.BlockIdx ≃ Fin n`, block-indexed and `Fin n`-indexed Jordan matrices `JordanForm.toBlockMatrix` and `JordanForm.toMatrix`, eigenvalue replacement `JordanForm.replaceEigenval`, closed formulas for `trace`, `det`, `charpoly`, and `((J.toMatrix - ν • 1) ^ d).rank`, and concrete benchmarks (`JordanForm.singleBlock`, `JordanForm.scalarTwo`).
3. **Existence, uniqueness, and rank similarity criterion**: bridge `isSimilar_iff_exists_units_conj` between `Matrix.IsSimilar` and `GL` conjugation, reduction of every matrix with split characteristic polynomial (and every matrix over `[IsAlgClosed K]`) to `J.toMatrix`, uniqueness up to eigenvalue permutation (`exists_conj_toMatrix_iff`), and the rank similarity criterion `exists_units_conj_eq_iff_rank_sub_smul_pow_eq{_of_splits}`.

**Main declarations**

- `Matrix.upperJordanBlock_eq_smul_one_add`, `Matrix.upperJordanBlock_zero_left`, `Matrix.upperJordanBlock_one_apply`, `Matrix.upperJordanBlock_two_apply`, `Matrix.upperJordanBlock_three_apply`, `Matrix.trace_upperJordanBlock`, `Matrix.charpoly_upperJordanBlock`, `Matrix.rank_superdiagonalShift_pow`, `Matrix.rank_pow_superdiagonalShift`, `Matrix.isUnit_upperJordanBlock_sub_smul_of_ne`, `Matrix.rank_upperJordanBlock_sub_smul_pow`.
- `Matrix.JordanForm`, `Matrix.JordanForm.BlockIdx`, `Matrix.JordanForm.BlockPair`, `Matrix.JordanForm.pairEquiv`, `Matrix.JordanForm.idxEquiv`, `Matrix.JordanForm.replaceEigenval`, `Matrix.JordanForm.toBlockMatrix`, `Matrix.JordanForm.toMatrix`, `Matrix.JordanForm.isUpperTriangular_toMatrix`, `Matrix.JordanForm.trace_toMatrix`, `Matrix.JordanForm.det_toMatrix`, `Matrix.JordanForm.charpoly_toMatrix`, `Matrix.JordanForm.splits_charpoly_toMatrix`, `Matrix.JordanForm.rank_toMatrix_sub_smul_pow`, `Matrix.JordanForm.singleBlock`, `Matrix.JordanForm.scalarTwo`.
- `Matrix.isSimilar_iff_exists_units_conj`, `Matrix.conj_sub_smul_pow`, `Matrix.rank_conj_sub_smul_pow`, `Matrix.exists_units_conj_jordanForm_of_splits`, `Matrix.exists_units_conj_jordanForm`, `Matrix.exists_conj_toMatrix_iff`, `Matrix.exists_units_conj_eq_iff_rank_sub_smul_pow_eq_of_splits`, `Matrix.exists_units_conj_eq_iff_rank_sub_smul_pow_eq`.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Meyer 2000](https://doi.org/10.1137/1.9780898719512), *Matrix Analysis and Applied Linear Algebra*; [Zhang 2011](https://doi.org/10.1007/978-1-4614-1099-7), *Matrix Theory: Basic Results and Techniques*


### Centralizer of Nilpotent Jordan Normal Forms and Turnbull--Aitken Matrices

`PaperLib.LinearAlgebra.JordanNormalForm.Centralizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/JordanNormalForm/Centralizer.lean) · 19 public theorems · 3 definitions · 498 lines

Reusable algebraic infrastructure for the centralizer of nilpotent Jordan blocks and block-diagonal nilpotent Jordan normal forms over arbitrary semirings and rings, following Turnbull and Aitken (1948):

1. **Arm length and Turnbull--Aitken (TA) matrices** `Matrix.armLength` and `Matrix.IsTAMatrix`: the arm length of an entry `(i, j)` in an `m × n` matrix (`j - i` when `n ≤ m`, and `j - i - (n - m)` when `m < n`), together with the characterization of TA-matrices by diagonal constants supported on nonnegative arm lengths (`Matrix.isTAMatrix_iff_exists_coeff`).
2. **Rectangular intertwining criterion** `Matrix.upperJordanBlock_zero_mul_eq_mul_iff_isTAMatrix`: an `m × n` matrix `M` over a semiring `R` satisfies `upperJordanBlock m 0 * M = M * upperJordanBlock n 0` if and only if `M.IsTAMatrix`, yielding closure of TA-matrices under addition, scaling, multiplication, and nilpotent Jordan blocks.
3. **Centralizer of nilpotent Jordan normal forms** `Matrix.commute_jordanNormalMatrix_zero_iff`: an `N × N` matrix `B` commutes with `jordanNormalMatrix λ (fun _ ↦ 0) hsum` if and only if every `(p, q)` subblock `Matrix.jordanBlockExtract λ hsum B p q` is a TA-matrix of order `λ p × λ q`.

**Main declarations**

- `Matrix.armLength`, `Matrix.armLength_def`, `Matrix.armLength_of_ge`, `Matrix.armLength_of_lt`, `Matrix.armLength_self`.
- `Matrix.IsTAMatrix`, `Matrix.isTAMatrix_def`, `Matrix.isTAMatrix_iff_exists_coeff`, `Matrix.IsTAMatrix.eq_of_armLength_eq`, `Matrix.IsTAMatrix.eq_zero_of_armLength_lt_zero`, `Matrix.IsTAMatrix.zero`, `Matrix.IsTAMatrix.add`, `Matrix.IsTAMatrix.neg`, `Matrix.IsTAMatrix.smul`, `Matrix.IsTAMatrix.mul`, `Matrix.IsTAMatrix.one`, `Matrix.IsTAMatrix.upperJordanBlock_zero`.
- `Matrix.upperJordanBlock_zero_mul_eq_mul_iff_isTAMatrix`.
- `Matrix.jordanBlockExtract`, `Matrix.jordanBlockExtract_def`, `Matrix.jordanBlockExtract_apply`, `Matrix.commute_jordanNormalMatrix_zero_iff`.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [O'Meara, Clark & Vinsonhaler 2011](https://openalex.org/W634790569), *Advanced Topics in Linear Algebra: Weaving Matrix Problems through the Weyr Form*; [Arnold 1971](https://doi.org/10.1070/rm1971v026n02abeh003827), *On matrices depending on parameters*


### Rectangular Jordan--Sylvester Equations and Arnold Sparse Complements

`PaperLib.LinearAlgebra.JordanNormalForm.CentralizerExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/JordanNormalForm/CentralizerExt.lean) · 64 public theorems · 26 definitions · 1,294 lines

This module develops the matrix-level theory of rectangular Jordan--Sylvester operators and Arnold's block-sparse linear complements to the commutator image (similarity-orbit tangent space) of a canonical Jordan matrix:

1. **Rectangular sparse and Toeplitz subspaces** (`Matrix.zeroLeftSubmodule`, `Matrix.zeroDownSubmodule`, `Matrix.upperToeplitzSparseSubmodule`, `Matrix.lowerToeplitzSparseSubmodule`): first-column, last-row, and constant-diagonal upper and lower Toeplitz subspaces of `Matrix (Fin m) (Fin r) R`, with explicit coordinate linear equivalences and `Module.finrank` formulas.
2. **Rectangular Jordan--Sylvester operator** (`Matrix.rectNilpotentSylvester`, `Matrix.rectJordanSylvester`): shift-commutator nilpotency, bijectivity (`Matrix.rectJordanSylvesterEquiv`) for `lam ≠ mu`, intertwiner kernel characterization via `upperToeplitzSparseSubmodule`, diagonal-sum invariants and trace duality, and direct-sum complements `zeroDownSubmodule` (`r ≤ m`), `zeroLeftSubmodule` (`m ≤ r`), and `lowerToeplitzSparseSubmodule` (when `1, …, min m r` are units in `K`, e.g. `[CharZero K]`).
3. **Global Arnold and Toeplitz complements on `J.toMatrix`** (`Matrix.rightCommutator`, `Matrix.JordanForm.extractBlock`, `Matrix.JordanForm.blockDecompEquiv`, `Matrix.JordanForm.arnoldSubmodule`, `Matrix.JordanForm.arnoldToeplitzSubmodule`): conformal block decomposition intertwining `rightCommutator J.toMatrix` with `rectJordanSylvester`, direct-sum decompositions, coordinate parameterizations (`arnoldParamEquiv`, `arnoldToeplitzParamEquiv`), centralizer and codimension identities, and prime-characteristic sharpness witnesses.

**Main declarations**

- `Matrix.zeroLeftSubmodule`, `Matrix.zeroLeftEquiv`, `Matrix.zeroDownSubmodule`, `Matrix.zeroDownEquiv`, `Matrix.upperToeplitzSparseSubmodule`, `Matrix.upperToeplitzEquiv`, `Matrix.lowerToeplitzSparseSubmodule`, `Matrix.lowerToeplitzEquiv`.
- `Matrix.rectNilpotentSylvester`, `Matrix.rectJordanSylvester`, `Matrix.bijective_rectJordanSylvester_of_ne`, `Matrix.rectJordanSylvesterEquiv`, `Matrix.ker_rectJordanSylvester_self`, `Matrix.finrank_ker_rectJordanSylvester_self`, `Matrix.isCompl_range_rectJordanSylvester_zeroDownSubmodule`, `Matrix.isCompl_range_rectJordanSylvester_zeroLeftSubmodule`, `Matrix.isCompl_range_rectJordanSylvester_lowerToeplitzSparseSubmodule_of_isUnit`, `Matrix.isCompl_range_rectJordanSylvester_lowerToeplitzSparseSubmodule`.
- `Matrix.rightCommutator`, `Matrix.JordanForm.extractBlock`, `Matrix.JordanForm.blockDecompEquiv`, `Matrix.JordanForm.arnoldSubmodule`, `Matrix.JordanForm.arnoldToeplitzSubmodule`, `Matrix.JordanForm.isCompl_range_rightCommutator_arnoldSubmodule`, `Matrix.JordanForm.isCompl_range_rightCommutator_arnoldToeplitzSubmodule`, `Matrix.JordanForm.finrank_arnoldSubmodule`, `Matrix.JordanForm.finrank_arnoldSubmodule_eq_finrank_ker_rightCommutator`, `Matrix.JordanForm.arnoldParamEquiv`, `Matrix.JordanForm.arnoldToeplitzParamEquiv`, `Matrix.one_mem_range_rightCommutator_inf_lowerToeplitz_zmod`.

**Sources**: [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [O'Meara, Clark & Vinsonhaler 2011](https://openalex.org/W634790569), *Advanced Topics in Linear Algebra: Weaving Matrix Problems through the Weyr Form*; [Arnold 1971](https://doi.org/10.1070/rm1971v026n02abeh003827), *On matrices depending on parameters*; [Edelman, Elmroth & Kågström 1997](https://doi.org/10.1137/s0895479895284634), *A Geometric Approach to Perturbation Theory of Matrices and Matrix Pencils. Part I: Versal Deformations*


### Jordan Normal Form Existence, Uniqueness, and Spectral Criteria

`PaperLib.LinearAlgebra.JordanNormalForm.Decomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/JordanNormalForm/Decomposition.lean) · 22 public theorems · 1 definitions · 1,085 lines

This module establishes the kernel-dimension calculus, uniqueness up to block permutation, single-block characterizations, upper-triangular superdiagonal criteria (with specialization to `Polynomial.aeval`), and existence of the Jordan normal form over algebraically closed fields:

1. **Kernel dimensions of Jordan blocks and block-diagonal matrices**: exact formula `Matrix.finrank_ker_upperJordanBlock_sub_pow` (`if μ = ν then min m r else 0`), block-additive reduction `Matrix.finrank_ker_sigmaBlockDiag`, and `Matrix.finrank_ker_jordanNormalMatrix_sub_pow` together with `Matrix.finrank_ker_jordanNormalMatrix_sub` and `Matrix.hasEigenvalue_jordanNormalMatrix_iff` when all block sizes are positive.
2. **Uniqueness and single-block characterizations**: `Matrix.isSimilar_jordanNormalMatrix_iff_exists_equiv` (uniqueness up to block permutation via successive differences of kernel dimensions), `Matrix.isSimilar_upperJordanBlock_iff`, and `Matrix.isSimilar_jordanNormalMatrix_upperJordanBlock_iff`.
3. **Upper-triangular superdiagonal criteria**: for any upper-triangular `n × n` matrix `M` with constant diagonal `c` and constant first superdiagonal `d`, vanishing of `d` (for `2 ≤ n`) forces `2 ≤ finrank K (ker (M - c I))` and non-similarity to any single Jordan block, while `d ≠ 0` forces similarity to `Matrix.upperJordanBlock n c` (for all `n : ℕ`, including `n = 0, 1`). Specializing to `Polynomial.aeval (upperJordanBlock n lam) p` (`2 ≤ n`) yields exact `derivative` criteria valid in all characteristics.
4. **Existence of Jordan normal form**: `Matrix.exists_isSimilar_jordanNormalMatrix_of_iSup_maxGenEigenspace_eq_top` for split operators over arbitrary fields and `Matrix.exists_isSimilar_jordanNormalMatrix` over algebraically closed fields.
5. **Nontrivial low-dimensional witnesses**: `Fin 3` nilpotent blocks `[3]` vs `[2, 1]` sharing characteristic polynomial, trace, and determinant yet failing similarity, `Fin 2` polynomial evaluations over `ℚ`, and positive-characteristic `ZMod 2` witnesses separating `X ^ 2` from `X ^ 3`.

**Main declarations**

- `Matrix.finrank_ker_upperJordanBlock_sub_pow`, `Matrix.finrank_ker_sigmaBlockDiag`, `Matrix.finrank_ker_jordanNormalMatrix_sub_pow`, `Matrix.finrank_ker_jordanNormalMatrix_sub`, `Matrix.hasEigenvalue_jordanNormalMatrix_iff`.
- `Matrix.isSimilar_jordanNormalMatrix_iff_exists_equiv`, `Matrix.isSimilar_upperJordanBlock_iff`, `Matrix.isSimilar_jordanNormalMatrix_upperJordanBlock_iff`, `Matrix.not_isSimilar_jordanNormalMatrix_upperJordanBlock_of_two_le`.
- `Matrix.two_le_finrank_ker_sub_of_superdiag_eq_zero`, `Matrix.not_isSimilar_upperJordanBlock_of_superdiag_eq_zero`, `Matrix.finrank_ker_sub_eq_one_of_superdiag_ne_zero`, `Matrix.isSimilar_upperJordanBlock_of_superdiag_ne_zero`, `Matrix.two_le_finrank_ker_aeval_upperJordanBlock_iff`, `Matrix.isSimilar_aeval_upperJordanBlock_iff`.
- `Matrix.exists_isSimilar_jordanNormalMatrix_of_iSup_maxGenEigenspace_eq_top`, `Matrix.exists_isSimilar_jordanNormalMatrix`.
- `Matrix.not_isSimilar_jordanNormalMatrix_fin_three_witness`, `Matrix.isSimilar_aeval_upperJordanBlock_rat_fin_two_witness`, `Matrix.not_isSimilar_aeval_upperJordanBlock_rat_fin_two_witness`, `Matrix.not_isSimilar_aeval_upperJordanBlock_zmod_two_witness`, `Matrix.isSimilar_aeval_upperJordanBlock_zmod_two_witness`.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Roman 2007](https://doi.org/10.1007/978-0-387-72831-5), *Advanced Linear Algebra*; [Axler 2024](https://doi.org/10.1007/978-3-031-41026-0), *Linear Algebra Done Right*; [Halmos 1974](https://doi.org/10.1007/978-1-4612-6387-6), *Finite-Dimensional Vector Spaces*


### Real Jordan Normal Form Blocks and Normal Matrices

`PaperLib.LinearAlgebra.JordanNormalForm.Real` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/JordanNormalForm/Real.lean) · 35 public theorems · 3 definitions · 631 lines

Reusable algebraic and spectral infrastructure for real Jordan blocks and real Jordan normal matrices:

1. **Real `2 × 2` rotation-scaling blocks** `Matrix.complexRealRotationBlock α β` representing the action of `α + i β` on `ℝ²` via `[[α, -β], [β, α]]`: entrywise evaluation, `0`/`1`/addition/ negation/subtraction/scalar-multiplication/multiplication laws, commutativity over commutative rings, trace `2 * α`, determinant `α ^ 2 + β ^ 2`, and invertibility over fields when `α ^ 2 + β ^ 2 ≠ 0`.
2. **Complex-conjugate-pair real Jordan blocks** `Matrix.complexRealJordanBlock r α β` of size `(2 * r) × (2 * r)`: block upper-bidiagonal matrix with `2 × 2` diagonal blocks `Matrix.complexRealRotationBlock α β` and `2 × 2` superdiagonal identity blocks `I₂`, including entrywise evaluation and `r = 1` reindexing.
3. **Real Jordan normal matrices** `Matrix.realJordanNormalMatrix r lam s α β hsum`: flattened block-diagonal matrix combining `p_r` upper Jordan blocks `Matrix.upperJordanBlock (r i) (lam i)` and `p_c` complex-pair real Jordan blocks `Matrix.complexRealJordanBlock (s j) (α j) (β j)`, including blockwise evaluation, pure-real (`p_c = 0`) and single-complex-block (`p_r = 0, p_c = 1`) reductions, and similarity invariance under independent permutations of the real and complex-pair blocks.
4. **Non-vacuity and sharpness witnesses on `Fin 2` over `ℝ`**: the `90°` rotation matrix `Matrix.complexRealRotationBlock 0 1` has no real eigenvalues, is not similar to `1`, equals `Matrix.complexRealJordanBlock 1 0 1` up to reindexing, and admits a `p_r = 0, p_c = 1` real Jordan normal form.

**Main declarations**

- `Matrix.complexRealRotationBlock`, `Matrix.complexRealRotationBlock_def`, `Matrix.complexRealRotationBlock_apply`, `Matrix.complexRealRotationBlock_zero`, `Matrix.complexRealRotationBlock_one_zero`, `Matrix.complexRealRotationBlock_add`, `Matrix.complexRealRotationBlock_neg`, `Matrix.complexRealRotationBlock_sub`, `Matrix.complexRealRotationBlock_smul`, `Matrix.complexRealRotationBlock_mul`, `Matrix.commute_complexRealRotationBlock`, `Matrix.trace_complexRealRotationBlock`, `Matrix.det_complexRealRotationBlock`, `Matrix.isUnit_complexRealRotationBlock_of_ne_zero`.
- `Matrix.complexRealJordanBlock`, `Matrix.complexRealJordanBlock_def`, `Matrix.complexRealJordanBlock_apply`, `Matrix.complexRealJordanBlock_apply_diag_block`, `Matrix.complexRealJordanBlock_apply_superdiag_block`, `Matrix.complexRealJordanBlock_apply_of_ne`, `Matrix.complexRealJordanBlock_one`, `Matrix.isSimilar_complexRealJordanBlock_one`.
- `Matrix.realJordanNormalMatrix`, `Matrix.realJordanNormalMatrix_def`, `Matrix.realJordanNormalMatrix_apply_real`, `Matrix.realJordanNormalMatrix_apply_complex`, `Matrix.realJordanNormalMatrix_apply_real_complex`, `Matrix.realJordanNormalMatrix_apply_complex_real`, `Matrix.realJordanNormalMatrix_p_c_zero`, `Matrix.realJordanNormalMatrix_p_r_zero_p_c_one`, `Matrix.isSimilar_realJordanNormalMatrix_equiv`.
- `Matrix.not_hasEigenvalue_complexRealRotationBlock_zero_one`, `Matrix.not_isSimilar_complexRealRotationBlock_zero_one_one`, `Matrix.exists_isSimilar_realJordanNormalMatrix_fin_two_witness`.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Roman 2007](https://doi.org/10.1007/978-0-387-72831-5), *Advanced Linear Algebra*; [Meyer 2000](https://doi.org/10.1137/1.9780898719512), *Matrix Analysis and Applied Linear Algebra*


### Existence of the Real Jordan Normal Form

`PaperLib.LinearAlgebra.JordanNormalForm.RealExistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/JordanNormalForm/RealExistence.lean) · 1 public theorems · 5 definitions · 1,451 lines

This module proves the existence of the real Jordan normal form for arbitrary square real matrices: every `n × n` matrix `A : Matrix (Fin n) (Fin n) ℝ` is similar over `ℝ` to a `Matrix.realJordanNormalMatrix r lam s α β hsum` with strictly positive block sizes `r i > 0`, `s j > 0` and strictly positive imaginary parts `β j > 0`.

**Main declarations**

- `Matrix.exists_isSimilar_realJordanNormalMatrix`: every `n × n` real matrix is similar over `ℝ` to a real Jordan normal matrix with positive block sizes and positive imaginary parts.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Roman 2007](https://doi.org/10.1007/978-0-387-72831-5), *Advanced Linear Algebra*; [Meyer 2000](https://doi.org/10.1137/1.9780898719512), *Matrix Analysis and Applied Linear Algebra*


### Uniqueness of the Real Jordan Normal Form and Complex Descent

`PaperLib.LinearAlgebra.JordanNormalForm.RealUniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/JordanNormalForm/RealUniqueness.lean) · 9 public theorems · 0 definitions · 1,269 lines

This module establishes the uniqueness theory for real Jordan normal matrices and the descent of similarity from `ℂ` to `ℝ`:

1. **Imaginary-part sign flip**: over any ring `R`, `Matrix.complexRealJordanBlock r α β` is similar to `Matrix.complexRealJordanBlock r α (-β)`.
2. **Complexification and characteristic polynomials**:
- `Matrix.charpoly_complexRealJordanBlock`: over any commutative ring, the characteristic polynomial of `Matrix.complexRealJordanBlock r α β` is `((X - C α) ^ 2 + C (β ^ 2)) ^ r`.
- `Matrix.charpoly_realJordanNormalMatrix`: characteristic polynomial factorization of `Matrix.realJordanNormalMatrix`.
- `Matrix.isSimilar_complexRealJordanBlock_map_complex` and `Matrix.isSimilar_realJordanNormalMatrix_map_complex`: similarity over `ℂ` to explicit complex `Matrix.jordanNormalMatrix` forms.
3. **Complex-to-real similarity descent and real Jordan normal form uniqueness**:
- `Matrix.isSimilar_of_isSimilar_map_ofReal`: two real matrices similar over `ℂ` are similar over `ℝ`, via the real determinant polynomial `det (X + t • Y)`.
- `Matrix.isSimilar_realJordanNormalMatrix_iff_exists_equiv`: two real Jordan normal matrices with positive block sizes and strictly positive `β` are similar over `ℝ` if and only if there exist independent block-index bijections preserving real and complex-pair blocks.
4. **Separation examples**:
- `Matrix.realJordanNormalMatrix_non_similar_witness_fin_two`: separating `Matrix.complexRealRotationBlock 0 1` from `Matrix.upperJordanBlock 2 0`.
- `Matrix.realJordanNormalMatrix_non_similar_witness_fin_four`: two non-similar `4 × 4` real Jordan normal matrices with identical characteristic polynomial `(X ^ 2 + 1) ^ 2`.

**Main declarations**

- `Matrix.isSimilar_complexRealJordanBlock_neg_imag`
- `Matrix.isSimilar_complexRealJordanBlock_map_complex`
- `Matrix.charpoly_complexRealJordanBlock`
- `Matrix.isSimilar_realJordanNormalMatrix_map_complex`
- `Matrix.charpoly_realJordanNormalMatrix`
- `Matrix.isSimilar_of_isSimilar_map_ofReal`
- `Matrix.isSimilar_realJordanNormalMatrix_iff_exists_equiv`
- `Matrix.realJordanNormalMatrix_non_similar_witness_fin_two`
- `Matrix.realJordanNormalMatrix_non_similar_witness_fin_four`

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Roman 2007](https://doi.org/10.1007/978-0-387-72831-5), *Advanced Linear Algebra*


### Segre Characteristics and Jordan Matrix Bundles

`PaperLib.LinearAlgebra.JordanNormalForm.SegreBundle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/JordanNormalForm/SegreBundle.lean) · 32 public theorems · 5 definitions · 459 lines

This module develops spectral Jordan partitions, Segre characteristics, and Jordan bundles over canonical Jordan data `Matrix.JordanForm` and square matrices over fields:

1. **Distinct eigenvalues and per-eigenvalue block partitions**: `Matrix.distinctEigenvalues` (characteristic-polynomial root set), `Matrix.eigenvalueBlockSizes` (non-increasing Jordan partition attached to a scalar via `Module.End.jordanPartition`), invariance under `GL (Fin n) K` conjugation, and explicit evaluations on `J.toMatrix`.
2. **Segre characteristics and Jordan bundles (`Matrix.segreCharacteristic`, `Matrix.jordanBundle`)**: similarity-invariant multiset of non-increasing Jordan partitions across distinct eigenvalues, equivalence-class and orbit-union laws, and matched-Jordan-form characterizations (`exists_replaceEigenval_conj_of_mem_jordanBundle{_of_splits}`, `mem_jordanBundle_toMatrix_iff`, `jordanBundle_toMatrix_eq_iUnion_orbit`).
3. **Low-dimensional bundle witnesses**: uniform bundle membership of `upperJordanBlock k μ`, non-membership separating `upperJordanBlock 2 0` from `0`, and bundle membership without `GL (Fin 2) K` conjugacy in characteristic zero.

**Main declarations**

- `Matrix.distinctEigenvalues`, `Matrix.distinctEigenvalues_eq_toFinset`, `Matrix.mem_distinctEigenvalues_iff_isRoot`, `Matrix.mem_distinctEigenvalues_iff`, `Matrix.mem_distinctEigenvalues_iff_exists_eigenvector`, `Matrix.distinctEigenvalues_conj`, `Matrix.distinctEigenvalues_toMatrix`, `Matrix.card_distinctEigenvalues_toMatrix`.
- `Matrix.eigenvalueBlockSizes`, `Matrix.eigenvalueBlockSizes_eq_of_rank_eq`, `Matrix.eigenvalueBlockSizes_conj`, `Matrix.eigenvalueBlockSizes_toMatrix_eigenval`.
- `Matrix.segreCharacteristic`, `Matrix.segreCharacteristic_def`, `Matrix.card_segreCharacteristic`, `Matrix.segreCharacteristic_conj`, `Matrix.segreCharacteristic_conjAct_smul`, `Matrix.segreCharacteristic_toMatrix`.
- `Matrix.jordanBundle`, `Matrix.jordanBundle_def`, `Matrix.mem_jordanBundle_iff`, `Matrix.self_mem_jordanBundle`, `Matrix.mem_jordanBundle_comm`, `Matrix.jordanBundle_eq_iff_mem`, `Matrix.conj_mem_jordanBundle_iff`, `Matrix.orbit_subset_jordanBundle`, `Matrix.jordanBundle_eq_biUnion_orbit`, `Matrix.card_distinctEigenvalues_of_mem_jordanBundle`, `Matrix.replaceEigenval_toMatrix_mem_jordanBundle`, `Matrix.exists_replaceEigenval_conj_of_mem_jordanBundle_of_splits`, `Matrix.exists_replaceEigenval_conj_of_mem_jordanBundle`, `Matrix.mem_jordanBundle_toMatrix_iff`, `Matrix.jordanBundle_toMatrix_eq_iUnion_orbit`.
- `Matrix.upperJordanBlock_mem_jordanBundle`, `Matrix.upperJordanBlock_two_zero_notMem_jordanBundle_zero`, `Matrix.upperJordanBlock_two_zero_mem_jordanBundle_and_not_conj`.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [O'Meara, Clark & Vinsonhaler 2011](https://openalex.org/W634790569), *Advanced Topics in Linear Algebra: Weaving Matrix Problems through the Weyr Form*; [Edelman, Elmroth & Kågström 1997](https://doi.org/10.1137/s0895479895284634), *A Geometric Approach to Perturbation Theory of Matrices and Matrix Pencils. Part I: Versal Deformations*; [Edelman, Elmroth & Kågström 1999](https://doi.org/10.1137/s0895479896310184), *A Geometric Approach to Perturbation Theory of Matrices and Matrix Pencils. Part II: A Stratification-Enhanced Staircase Algorithm*; [Arnold 1971](https://doi.org/10.1070/rm1971v026n02abeh003827), *On matrices depending on parameters*; [Karcanias & Kalogeropoulos 1986](https://doi.org/10.1080/00207178608933647), *On the Segré, Weyr characteristics of right (left) regular matrix pencils*


### Matrix Squares, Square Roots, and Jordan Root Classification

`PaperLib.LinearAlgebra.JordanNormalForm.SquareRoot` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/JordanNormalForm/SquareRoot.lean) · 15 public theorems · 3 definitions · 549 lines

Flags: 3 formalization caveats

Reusable theory of squares and square roots of invertible matrices via their Jordan normal forms:

1. **Truncated binomial square-root series**: `Matrix.sqrtTruncCoeff` defines the Taylor coefficients of $(1 + X)^{1/2}$ recursively over any field $K$ with `2 ≠ 0` (`[NeZero (2 : K)]`), satisfying $\sum_{i=0}^{k} c_i c_{k-i} = \mathbf{1}_{k \le 1}$.
2. **Jordan block and Jordan normal matrix square roots**: `Matrix.upperJordanBlockSqrt` and `Matrix.jordanNormalMatrixSqrt` construct explicit matrix square roots of invertible Jordan blocks `upperJordanBlock r (lam ^ 2)` and Jordan normal matrices over any field with `2 ≠ 0`, preserving similarity to `upperJordanBlock r lam` and `jordanNormalMatrix r lam hsum`. Over any algebraically closed field with `2 ≠ 0`, `Matrix.exists_sq_eq_of_isUnit` constructs a square root of every invertible square matrix.
3. **Jordan normal form of squares and arbitrary square roots**: `Matrix.isSimilar_upperJordanBlock_sq` and `Matrix.isSimilar_jordanNormalMatrix_sq` show that squaring preserves block sizes and squares eigenvalues whenever all eigenvalues are nonzero and `2 ≠ 0`. Consequently, `Matrix.exists_equiv_of_sq_eq_of_isSimilar_jordanNormalMatrix` classifies the Jordan normal form of any square root of an invertible matrix up to block permutation.
4. **Nontrivial low-dimensional witnesses**: `Fin 2` witnesses over `ℚ` exhibiting explicit block square roots and the obstruction that the nilpotent block `upperJordanBlock 2 0` has no square root.

**Main declarations**

- `Matrix.sqrtTruncCoeff`, `Matrix.sqrtTruncCoeff_zero`, `Matrix.sqrtTruncCoeff_one`, `Matrix.sum_range_sqrtTruncCoeff_mul`: truncated power-series coefficients for $(1 + X)^{1/2}$.
- `Matrix.upperJordanBlockSqrt`, `Matrix.upperJordanBlockSqrt_def`, `Matrix.upperJordanBlockSqrt_sq`, `Matrix.isSimilar_upperJordanBlockSqrt`: explicit square root of `upperJordanBlock r (lam ^ 2)` and its similarity to `upperJordanBlock r lam`.
- `Matrix.jordanNormalMatrixSqrt`, `Matrix.jordanNormalMatrixSqrt_def`, `Matrix.jordanNormalMatrixSqrt_sq`, `Matrix.isSimilar_jordanNormalMatrixSqrt`: blockwise square root of a nonsingular Jordan normal matrix.
- `Matrix.exists_sq_eq_of_isUnit`: every invertible square matrix over an algebraically closed field with `2 ≠ 0` admits an invertible square root.
- `Matrix.isSimilar_upperJordanBlock_sq`, `Matrix.isSimilar_jordanNormalMatrix_sq`, `Matrix.exists_equiv_of_sq_eq_of_isSimilar_jordanNormalMatrix`: Jordan normal form of matrix squares and arbitrary square roots of invertible matrices.
- `Matrix.upperJordanBlockSqrt_rat_fin_two_witness`, `Matrix.not_exists_sq_eq_upperJordanBlock_zero_fin_two`: concrete `Fin 2` witnesses.

**Sources**: [Higham 2008](https://doi.org/10.1137/1.9780898717778), *Functions of Matrices: Theory and Computation*; [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Cross & Lancaster 1974](https://doi.org/10.1080/03081087408817029), *Square roots of complex matrices*


### Upper-Triangular Superdiagonal Powers and Single-Block Jordan Similarity

`PaperLib.LinearAlgebra.JordanNormalForm.SuperdiagonalSimilarity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/JordanNormalForm/SuperdiagonalSimilarity.lean) · 5 public theorems · 0 definitions · 177 lines

This module extends `PaperLib.LinearAlgebra.JordanNormalForm` with two structural results for upper-triangular matrices having a constant first superdiagonal:

1. **Superdiagonal power propagation (`Matrix.upperTriangular_superdiagonal_pow`)**: over an arbitrary semiring `R`, if `A : Matrix (Fin n) (Fin n) R` is strictly upper triangular with constant first superdiagonal `a`, then for `1 ≤ k ≤ n - 1`, diagonals `1, ..., k - 1` of `A ^ k` vanish while the `k`-th superdiagonal of `A ^ k` is constantly `a ^ k`.
2. **Single-block similarity criterion (`Matrix.diag_eq_of_isSimilar_upperJordanBlock`, `Matrix.isSimilar_upperJordanBlock_iff_of_superdiag`)**: over an arbitrary field `K`, any upper-triangular `M : Matrix (Fin n) (Fin n) K` similar to `Matrix.upperJordanBlock n μ` must have all diagonal entries equal to `μ`, and when `2 ≤ n` and `M` has constant first superdiagonal `a`, `Matrix.IsSimilar M (Matrix.upperJordanBlock n μ)` holds if and only if `a ≠ 0` and every diagonal entry of `M` equals `μ`.

**Main declarations**

- `Matrix.upperTriangular_superdiagonal_pow`
- `Matrix.diag_eq_of_isSimilar_upperJordanBlock`
- `Matrix.isSimilar_upperJordanBlock_iff_of_superdiag`
- `Matrix.isSimilar_upperJordanBlock_fin_one_witness`
- `Matrix.not_isSimilar_upperJordanBlock_diag_fin_two_witness`

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Roman 2007](https://doi.org/10.1007/978-0-387-72831-5), *Advanced Linear Algebra*


